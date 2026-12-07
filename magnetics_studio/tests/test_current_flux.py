"""Independent conservation, exact-field and convergence checks for DC fluxes."""
import copy
from importlib.util import find_spec
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from engine.current_flux import reconstruct_current
from engine.dc_conduction import solve_dc
from engine.mesh import cross, dot, sub, tetra_geometry
from engine.sparse import Cancelled


ROOT = Path(__file__).resolve().parents[1]


def coupon(name):
    return json.loads((ROOT/f'sample_results/dc_conduction/{name}.json').read_text())


def independent_flux_errors(result, recovered):
    mesh = result['mesh']
    owners = {}
    for t, cell in enumerate(mesh['tetrahedra']):
        for omitted in cell:
            face = tuple(sorted(i for i in cell if i != omitted))
            owners.setdefault(face, []).append((t, omitted))
    maximum_cell, maximum_jump, wall, terminal = 0., 0., 0., {}
    tags = {tuple(sorted(f)): k for k, faces in mesh['boundary_triangles'].items() for f in faces}
    sums = [0.]*len(mesh['tetrahedra'])
    for face, adjacent in owners.items():
        a, b, c = (mesh['nodes_m'][i] for i in face)
        n = tuple(x/2 for x in cross(sub(b, a), sub(c, a)))
        evaluated = []
        for t, omitted in adjacent:
            outward = n if dot(n, sub(mesh['nodes_m'][omitted], a)) < 0 else tuple(-x for x in n)
            center = [sum(mesh['nodes_m'][i][d] for i in mesh['tetrahedra'][t])/4 for d in range(3)]
            face_center = [sum(mesh['nodes_m'][i][d] for i in face)/3 for d in range(3)]
            field = [j + recovered['divergence_A_m3'][t]*(x-y)/3 for j,x,y in
                     zip(recovered['current_density_at_cell_centroid_A_m2'][t], face_center, center)]
            current = dot(field, outward)
            evaluated.append(current)
            sums[t] += current
        if len(evaluated) == 2:
            maximum_jump = max(maximum_jump, abs(sum(evaluated)))
        elif tags[face] == 'insulated':
            wall = max(wall, abs(evaluated[0]))
        else:
            key = tags[face]
            terminal[key] = terminal.get(key, 0.) - evaluated[0]
    maximum_cell = max(map(abs, sums))
    return maximum_cell, maximum_jump, wall, terminal


@unittest.skipUnless(find_spec('scipy') and os.environ.get('MAGNETICS_PURE_PYTHON') != '1',
                     'SciPy-enabled reconstruction profile required')
class CurrentFluxTests(unittest.TestCase):
    def test_exact_uniform_bar_and_independent_surface_integrals(self):
        source = solve_dc(coupon('bar'))
        original = copy.deepcopy(source)
        recovered = reconstruct_current(source)
        self.assertEqual(source, original)
        for vector in recovered['current_density_at_cell_centroid_A_m2']:
            self.assertAlmostEqual(vector[0], 58e6*.005/.06, delta=1e-5)
            self.assertLess(math.hypot(*vector[1:]), 1e-5)
        cell, jump, wall, terminal = independent_flux_errors(source, recovered)
        self.assertLess(max(cell, jump, wall), 1e-9)
        self.assertAlmostEqual(terminal['high'], 58., delta=1e-8)
        self.assertAlmostEqual(terminal['low'], -58., delta=1e-8)

    def test_curved_current_field_converges_to_analytical_solution(self):
        errors = []
        for n in (4, 8, 16, 32):
            source = solve_dc(dict(coupon('sector'), cells=[n,n//2,2]))
            recovered = reconstruct_current(source)
            numerator, denominator = [], []
            for t, j in zip(source['mesh']['tetrahedra'], recovered['current_density_at_cell_centroid_A_m2']):
                points = [source['mesh']['nodes_m'][i] for i in t]
                x, y = (sum(p[d] for p in points)/4 for d in (0,1))
                scale = 58e6*.005/(math.pi/2)
                exact = (-scale*y/(x*x+y*y), scale*x/(x*x+y*y), 0.)
                volume, _ = tetra_geometry(points)
                numerator.append(volume*dot(sub(j, exact), sub(j, exact)))
                denominator.append(volume*dot(exact, exact))
            errors.append(math.sqrt(math.fsum(numerator)/math.fsum(denominator)))
            cell, jump, wall, _ = independent_flux_errors(source, recovered)
            self.assertLess(max(cell,jump,wall), 1e-8)
        self.assertTrue(all(a>b for a,b in zip(errors,errors[1:])))
        self.assertLess(errors[-1], .05)

    def test_real_round_and_foil_saved_fields_conserve_locally(self):
        for folder, name in (('round_dc','round_result'),('cad_dc','foil_result')):
            with self.subTest(folder=folder):
                source = json.loads((ROOT/f'sample_results/{folder}/{name}.json').read_text())
                recovered = reconstruct_current(source)
                cell, jump, wall, terminal = independent_flux_errors(source,recovered)
                scale = max(map(abs,source['terminal_current_into_conductor_A'].values()))
                self.assertLess(max(cell,jump,wall)/scale, 1e-8)
                for key, current in terminal.items():
                    self.assertAlmostEqual(current,source['terminal_current_into_conductor_A'][key],delta=scale*1e-7)

    def test_zero_current_and_cell_orientation(self):
        source = solve_dc(dict(coupon('bar'),voltage_V=0))
        source['mesh']['tetrahedra'] = [list(reversed(t)) for t in source['mesh']['tetrahedra']]
        recovered = reconstruct_current(source)
        self.assertEqual(set(recovered['outward_face_current_A']),{0.})
        self.assertEqual(recovered['relative_centroid_field_correction'],0.)
        self.assertEqual(recovered['max_relative_balance_defect'],0.)

    def test_invalid_topology_boundary_balance_and_cancellation(self):
        source = solve_dc(coupon('bar'))
        for changes in ('duplicate_cell','missing_face','unbalanced'):
            bad = copy.deepcopy(source)
            if changes == 'duplicate_cell':
                bad['mesh']['tetrahedra'].append(bad['mesh']['tetrahedra'][0])
                bad['current_density_A_m2'].append(bad['current_density_A_m2'][0])
            elif changes == 'missing_face':
                bad['mesh']['boundary_triangles']['insulated'].pop()
            else:
                bad['terminal_current_into_conductor_A']['low'] = 0.
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                reconstruct_current(bad)
        bad = copy.deepcopy(source)
        count = len(bad['mesh']['nodes_m'])
        bad['mesh']['nodes_m'].extend([[x+.2,y,z] for x,y,z in source['mesh']['nodes_m']])
        bad['mesh']['tetrahedra'].extend([[i+count for i in t] for t in source['mesh']['tetrahedra']])
        bad['current_density_A_m2'].extend(source['current_density_A_m2'])
        for name, faces in source['mesh']['boundary_triangles'].items():
            bad['mesh']['boundary_triangles'][name].extend([[i+count for i in f] for f in faces])
        with self.assertRaisesRegex(ValueError, 'face-connected'):
            reconstruct_current(bad)
        with self.assertRaises(Cancelled):
            reconstruct_current(source,cancel=lambda:True)

    def test_existing_cli_opt_in_and_saved_result_entry_point(self):
        with tempfile.TemporaryDirectory() as directory:
            model = Path(directory)/'input.json'
            model.write_text(json.dumps(coupon('bar')))
            output = Path(directory)/'result.json'
            subprocess.run([sys.executable,str(ROOT/'tools/solve_dc.py'),str(model),str(output),
                            '--conserve-current'],check=True,timeout=30)
            saved = output.read_bytes()
            self.assertIn('conservative_current',json.loads(saved))
            subprocess.run([sys.executable,str(ROOT/'tools/reconstruct_current.py'),str(output),str(output)],
                           capture_output=True,timeout=30)
            self.assertEqual(output.read_bytes(),saved)
