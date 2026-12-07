"""Independent source, gauge, energy and optional native finite-loop FEM checks."""
import copy  #: Isolate malformed-source and caller-mutation cases.
from importlib.util import find_spec  #: Keep optional compiled-profile skips explicit.
import json  #: Exercise actual CLI serialization and source preservation.
import math  #: Evaluate physical energy and complete vector differences independently.
import os  #: Select explicit pure-Python profile rejection in a separate process.
from pathlib import Path  #: Resolve delivered source and temporary command inputs.
import subprocess  #: Run the actual standalone magnetic source CLI.
import sys  #: Preserve the selected numerical interpreter in child checks.
import tempfile  #: Avoid writes to historical delivered fixtures.
import unittest  #: Record actual distinct numerical and interface case outcomes.
from unittest.mock import patch  #: Inject a physically incompatible current as a negative control.
from engine.loop_fem import solve_loop_fem  #: Exercise actual scalar-source and magnetic coupling.
from engine.loop_native import solve_native_transfer  #: Exercise the optional established mixed formulation.
from engine.mesh import dot,sub,tetra_geometry  #: Independently integrate actual physical cells and vector differences.
from engine.sparse import Cancelled  #: Require the existing cooperative cancellation contract.
from tests.test_closed_loop import model  #: Use the explicit independently qualified annular source geometry.
ROOT = Path(__file__).resolve().parents[1]  #: Bind tests to the exact delivered CLI and engine.


def request(gauge='forward'):  #: Define a complete bounded source and magnetic domain with explicit SI air planes.
    return dict(source=model([8,1,1]),radial_air_m=[.022,.04,.08],axial_air_m=[.01,.03,.08],hole_cells=2,gauge=gauge)  #: Keep this coarse matched fixture separate from geometric-convergence qualification.


@unittest.skipUnless(find_spec('scipy') and os.environ.get('MAGNETICS_PURE_PYTHON')!='1','SciPy-enabled magnetic transfer profile required')
class LoopFEMTests(unittest.TestCase):  #: Verify the reference transfer without requiring installed native FEM libraries.
    def test_exact_source_coverage_and_actual_exterior(self):  #: Preserve every original copper tetrahedron and the intended physical boundary.
        solved = solve_loop_fem(request());source = solved['source'];mesh = solved['mesh']  #: Run an actual closed-current magnetic field solve.
        tags = mesh['copper_source_cell']  #: Inspect the explicit current ownership rather than display envelopes.
        self.assertEqual(sorted(t for t in tags if t>=0),list(range(len(source['mesh']['tetrahedra']))))  #: Require exactly one matched magnetic cell per original source cell.
        for cell,tag in zip(mesh['elements'],tags):  #: Verify exact copper geometry through complete physical vertex sets.
            if tag>=0:self.assertEqual(sorted(tuple(mesh['nodes'][n]) for n in cell),sorted(tuple(source['mesh']['nodes_m'][n]) for n in source['mesh']['tetrahedra'][tag]))  #: Forbid an approximate nearest-cell or centroid transfer.
        for face in mesh['boundary_faces']:  #: Check all actual exterior triangles independently of the solver gauge code.
            p = [mesh['nodes'][n] for n in face]  #: Recover their physical vertices.
            self.assertTrue(all(abs(math.hypot(*x[:2])-.08)<1e-12 for x in p) or all(abs(x[2]-.08)<1e-12 for x in p) or all(abs(x[2]+.08)<1e-12 for x in p))  #: Reject interior cracks masquerading as exterior boundary conditions.
        self.assertLess(solved['source_gradient_compatibility'],1e-12)  #: Require weak charge compatibility independently of algebraic field residuals.

    def test_independent_magnetic_energy_linkage_and_scaling(self):  #: Test field energy and signed one-mode quantities against actual volume data.
        solved = solve_loop_fem(request());mesh = solved['mesh']  #: Run the physical coupled source and field problem.
        energy = math.fsum(tetra_geometry([mesh['nodes'][n] for n in c])[0]*dot(b,b)/(8*math.pi*1e-7) for c,b in zip(mesh['elements'],solved['B_T']))  #: Integrate the exported B field independently of the solver postprocessor.
        self.assertAlmostEqual(energy,solved['energy_J'],delta=energy*1e-12)  #: Require physical energy to match actual exported volume fields.
        self.assertAlmostEqual(energy,solved['half_source_work_J'],delta=energy*1e-10)  #: Check the separate source-work identity.
        current = solved['source']['terminal_current_into_conductor_A']['high']  #: Use the actual solved signed cut circulation.
        self.assertAlmostEqual(solved['source_mode_linkage_Wb']/current,solved['energy_inductance_H'],delta=1e-18)  #: Cross-check normalized linkage and energy inductance for this single linear current mode.
        changed = request();changed['source']['voltage_V']=-.002;negative = solve_loop_fem(changed)  #: Resolve a reversed, doubled excitation rather than rescale saved fields.
        self.assertAlmostEqual(negative['energy_J']/energy,4.,delta=1e-9)  #: Preserve magnetic energy's quadratic drive scaling.
        self.assertAlmostEqual(negative['energy_inductance_H'],solved['energy_inductance_H'],delta=1e-18)  #: Keep linear normalized inductance invariant under drive reversal and magnitude.
        self.assertLess(negative['source_mode_linkage_Wb'],0)  #: Retain physically signed source-mode linkage.

    def test_two_spanning_trees_preserve_field_and_energy(self):  #: Exercise genuinely different gradient gauges on the same physical system.
        first,second = solve_loop_fem(request()),solve_loop_fem(request('reverse'))  #: Assemble and solve both explicit tree choices.
        self.assertNotEqual(first['gauge_tree_edges'],second['gauge_tree_edges'])  #: Require distinct constraints rather than comparing a solve with itself.
        difference = math.fsum(dot(sub(a,b),sub(a,b)) for a,b in zip(first['B_T'],second['B_T']))  #: Measure the complete volume-field difference.
        scale = math.fsum(dot(b,b) for b in first['B_T'])  #: Normalize using actual nonzero magnetic data.
        self.assertLess(math.sqrt(difference/scale),1e-10)  #: Require physical curl fields to be gauge independent.
        self.assertAlmostEqual(first['energy_J'],second['energy_J'],delta=first['energy_J']*1e-10)  #: Require gauge-independent physical energy.
        self.assertLess(max(first['omitted_gauge_residual'],second['omitted_gauge_residual']),1e-9)  #: Verify every omitted interior gauge equation after the solve.

    def test_charge_defect_is_rejected_before_field_solve(self):  #: Confirm that gauge fixing cannot hide an incompatible finite current.
        good = solve_loop_fem(request())['source'];bad = copy.deepcopy(good)  #: Retain a genuinely solved and closed source as the negative-control baseline.
        bad['conservative_current']['current_density_at_cell_centroid_A_m2'][0][0]+=1e4  #: Introduce a localized current defect without changing any geometry.
        with patch('engine.loop_fem.solve_loop',return_value=bad):  #: Feed the defect into the actual magnetic load assembly.
            with self.assertRaisesRegex(RuntimeError,'discrete gradients'):solve_loop_fem(request())  #: Require rejection before an incompatible curl-curl solution is published.

    def test_nested_domain_sensitivity_and_zero_drive(self):  #: Separate finite-boundary behavior from source-current conservation.
        coarse = solve_loop_fem(request());larger = request();larger['radial_air_m'].append(.14);larger['axial_air_m'].append(.14)  #: Extend only the outer domain while retaining every existing inner plane.
        expanded = solve_loop_fem(larger)  #: Actually solve the larger magnetic air domain.
        self.assertGreater(expanded['energy_J'],coarse['energy_J'])  #: A nested zero-tangential-A domain releases the original boundary restriction.
        self.assertNotAlmostEqual(expanded['probes'][2]['B_T'][2],coarse['probes'][2]['B_T'][2],delta=1e-12)  #: Demonstrate actual boundary sensitivity rather than certify an infinite-domain limit.
        zero = request();zero['source']['voltage_V']=0.;result = solve_loop_fem(zero)  #: Solve the genuine no-current state.
        self.assertEqual(result['energy_J'],0.);self.assertIsNone(result['energy_inductance_H'])  #: Leave zero-current normalization explicitly undefined.
        self.assertIsNone(result['probes'][0]['relative_vector_difference'])  #: Preserve a truthful undefined relative field comparison.

    def test_preflight_cancellation_and_detached_provenance(self):  #: Guard explicit dimensions, bounded topology, sources and observation metadata.
        for change in ({'gauge':'automatic'},{'hole_cells':True},{'radial_air_m':[.04,.02]},{'axial_air_m':[.01]},{'source':{}}):  #: Exercise unknown gauge, boolean counts, reversed planes, outside probes and invalid source schema.
            with self.assertRaises((ValueError,KeyError)):solve_loop_fem(dict(request(),**change))  #: Require fail-closed request handling.
        with self.assertRaises(Cancelled):solve_loop_fem(request(),cancel=lambda:True)  #: Honor cancellation before the physical source solve.
        original = request();snapshot = copy.deepcopy(original);result = solve_loop_fem(original)  #: Run on caller-owned nested data.
        original['source']['probes_m'][0][0]=1.;original['radial_air_m'][0]=1.  #: Simulate later edits to source and domain arrays.
        self.assertEqual(result['input'],snapshot);self.assertEqual(result['probes'][0]['point_m'],[0.,0.,0.])  #: Keep saved source/domain and field coordinates independent of caller mutations.

    def test_actual_cli_and_input_preservation(self):  #: Verify real command output and overwrite protection.
        with tempfile.TemporaryDirectory() as folder:  #: Keep actual interface outputs outside historical evidence fixtures.
            source,output = Path(folder)/'model.json',Path(folder)/'result.json';text = json.dumps(request());source.write_text(text)  #: Save explicit reproducible SI input bytes.
            command = [sys.executable,str(ROOT/'tools/solve_loop_fem.py'),str(source)]  #: Select the delivered source CLI and current interpreter.
            run = subprocess.run(command+[str(output)],capture_output=True,text=True,timeout=60)  #: Execute the complete actual conductor/magnetic solve.
            self.assertEqual(run.returncode,0,run.stderr);self.assertGreater(json.loads(output.read_text())['energy_J'],0)  #: Require a genuine nonzero physical field result.
            refused = subprocess.run(command+[str(source)],capture_output=True,text=True,timeout=30)  #: Attempt an in-place overwrite through the actual command.
            self.assertNotEqual(refused.returncode,0);self.assertEqual(source.read_text(),text)  #: Verify rejection preserves the exact original model.

    def test_explicit_pure_python_profile_is_rejected(self):  #: Keep optional numerical requirements explicit and leave no partial result.
        with tempfile.TemporaryDirectory() as folder:  #: Isolate dependency-boundary test files.
            source,output = Path(folder)/'model.json',Path(folder)/'result.json';source.write_text(json.dumps(request()))  #: Use valid physics so only profile selection causes failure.
            run = subprocess.run([sys.executable,str(ROOT/'tools/solve_loop_fem.py'),str(source),str(output)],env={**os.environ,'MAGNETICS_PURE_PYTHON':'1'},capture_output=True,text=True,timeout=30)  #: Run under the explicitly selected standard-library profile.
            self.assertNotEqual(run.returncode,0);self.assertIn('SciPy-enabled',run.stderr);self.assertFalse(output.exists())  #: Reject optional compiled numerical work without publishing an unqualified field.


@unittest.skipUnless(find_spec('ngsolve') and os.environ.get('MAGNETICS_PURE_PYTHON')!='1','Pinned optional NGSolve profile required')
class NativeLoopFEMTests(unittest.TestCase):  #: Qualify actual established-backend execution separately from reference-profile skips.
    def test_lowest_order_independent_native_assembly_matches_reference(self):  #: Compare two independent basis implementations and physical gauges on identical source and geometry.
        reference = solve_loop_fem(request());native = solve_native_transfer(reference,order=0)  #: Run actual reference tree and native mixed-gauge solves.
        self.assertAlmostEqual(native['energy_J']/reference['energy_J'],1.,delta=1e-10)  #: Require independently assembled magnetic energies to agree.
        error = math.fsum(dot(sub(a,b),sub(a,b)) for a,b in zip(reference['B_T'],native['B_at_cell_centroids_T']))  #: Compare every actual volume-field vector, not selected pictures.
        norm = math.fsum(dot(b,b) for b in reference['B_T']);self.assertLess(math.sqrt(error/norm),1e-10)  #: Require the same lowest-order physical solution across implementations and gauges.
        self.assertLess(native['source_gradient_compatibility'],1e-12);self.assertLess(native['relative_energy_identity_error'],1e-10)  #: Independently check native high-order charge compatibility and physical energy balance.

    def test_actual_higher_orders_and_two_native_gradient_gauges(self):  #: Exercise p refinement and physically equivalent complete/reduced gradient representations.
        reference = solve_loop_fem(request());second = solve_native_transfer(reference,2);full = solve_native_transfer(reference,2,True);third = solve_native_transfer(reference,3)  #: Execute all actual selected native formulations.
        self.assertAlmostEqual(second['energy_J']/full['energy_J'],1.,delta=1e-10)  #: Removing only gradient modes must preserve physical energy.
        error = math.fsum(dot(sub(a,b),sub(a,b)) for a,b in zip(second['B_at_cell_centroids_T'],full['B_at_cell_centroids_T']));norm = math.fsum(dot(b,b) for b in second['B_at_cell_centroids_T'])  #: Measure physical gauge invariance over every exported cell.
        self.assertLess(math.sqrt(error/norm),1e-10)  #: Require equivalent complete/reduced native gradient gauges.
        self.assertGreater(third['energy_J'],second['energy_J'])  #: Verify the observed nested curl-space energy refinement.
        self.assertLess(abs(third['energy_J']/second['energy_J']-1),.05)  #: Bound this actual last p-step change without calling it an accuracy certificate.
        self.assertTrue(all(b['relative_vector_difference']<a['relative_vector_difference'] for a,b in zip(second['probes'],third['probes'])))  #: Require all three actual same-source field comparisons to improve under p refinement.
        self.assertLess(max(p['relative_vector_difference'] for p in third['probes']),.08)  #: Record the genuinely limited accuracy of this coarse matched fixture.
