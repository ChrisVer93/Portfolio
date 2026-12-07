"""Closed-source geometry, conservation and independent finite-copper field checks."""
import copy  #: Check detached source behavior and malformed requests without mutating fixtures.
from importlib.util import find_spec  #: Mark the optional numerical profile explicitly.
import json  #: Test the real source CLI request and solved output.
import math  #: Derive independent annulus current and magnetic moment references.
import os  #: Exercise the explicit standard-library-only environment guard.
from pathlib import Path  #: Resolve delivered source tools and isolated temporary results.
import subprocess  #: Run the actual CLI with the selected interpreter.
import sys  #: Preserve the current numerical interpreter in subprocess checks.
import tempfile  #: Keep CLI test files outside the delivered evidence tree.
import unittest  #: Record actual distinct verification outcomes.

from engine.closed_loop import solve_loop  #: Exercise the complete closed finite-copper source and field operation.
from engine.current_flux import reconstruct_current  #: Exercise guarded seam closure independently.
from engine.mesh import dot, sub, tetra_geometry  #: Evaluate recovered currents directly on physical tetrahedra.
from engine.sparse import Cancelled  #: Require the declared cancellation exception.
from tests.test_current_flux import independent_flux_errors  #: Independently integrate recovered RT0 vectors on every face.

ROOT = Path(__file__).resolve().parents[1]  #: Bind tests to the exact delivered checkout.


def model(cells=None):  #: Supply explicit homogeneous finite-copper benchmark dimensions in SI.
    return dict(inner_radius_m=.01, outer_radius_m=.014, thickness_m=.004, conductivity_S_m=58e6,
                voltage_V=.001, cells=cells or [16,2,2], probes_m=[[0.,0.,0.],[.004,.002,.003],[0.,0.,.03]])  #: Include centre, off-axis and axial observations of the complete loop.


def independent_field(spec, probe, order=20):  #: Integrate the analytical smooth-annulus current in independent cylindrical coordinates.
    import numpy as np  #: Use Gauss-Legendre quadrature without the source mesh or RT0 reconstruction.
    x, w = np.polynomial.legendre.leggauss(order)  #: Resolve radial and axial integrals independently of tetrahedral quadrature.
    xt, wt = np.polynomial.legendre.leggauss(4*order)  #: Resolve the complete circular angular integral separately.
    a, b, h = spec['inner_radius_m'], spec['outer_radius_m'], spec['thickness_m']  #: Read exact smooth conductor dimensions.
    r, theta, z = (a+b)/2+(b-a)*x/2, math.pi*(xt+1), h*x/2  #: Map independent quadrature points into cylindrical coordinates.
    rr, tt, zz = np.meshgrid(r,theta,z,indexing='ij')  #: Cover the full finite conductor volume, including its return half.
    positions = np.stack((rr*np.cos(tt),rr*np.sin(tt),zz),axis=-1)  #: Construct smooth-annulus source locations in metres.
    tangent = np.stack((-np.sin(tt),np.cos(tt),np.zeros_like(tt)),axis=-1)  #: Use the exact azimuthal unit current direction.
    delta = np.asarray(probe)-positions  #: Form source-to-observer displacement independently of the runtime integrator.
    weights = w[:,None,None]*wt[None,:,None]*w[None,None,:]*(b-a)*math.pi*h/4  #: Include the radial/angle/axial coordinate measures.
    coefficient = spec['conductivity_S_m']*spec['voltage_V']/(2*math.pi)  #: Cancel the exact J_theta=C/r with the cylindrical Jacobian r.
    return (1e-7*coefficient*np.sum(np.cross(tangent,delta)*weights[:,:,:,None]/np.linalg.norm(delta,axis=-1)[:,:,:,None]**3,axis=(0,1,2))).tolist()  #: Return an independently computed smooth-geometry B vector in tesla.


@unittest.skipUnless(find_spec('scipy') and os.environ.get('MAGNETICS_PURE_PYTHON') != '1', 'SciPy-enabled closed-loop profile required')
class ClosedLoopTests(unittest.TestCase):  #: Keep supported-profile solves distinct from optional skips.
    def test_source_and_probe_provenance_are_detached(self):  #: Preserve solved coordinates when the caller edits its original request later.
        spec = model([8,1,1]);original = copy.deepcopy(spec)  #: Retain exact caller data before solving.
        solved = solve_loop(spec)  #: Run the actual source and magnetic computation.
        self.assertEqual(spec,original)  #: Confirm the operation leaves caller input unchanged.
        expected = copy.deepcopy(solved['magnetic_field'])  #: Retain the actual solved probe values and coordinates.
        spec['probes_m'][0][0] = .5;spec['cells'][0] = 128  #: Simulate later caller edits to both nested source lists.
        self.assertEqual(solved['input'],original)  #: Require the saved source snapshot to remain exact.
        self.assertEqual(solved['magnetic_field'],expected)  #: Require reported probe coordinates and fields to stay tied together.

    def test_resistance_and_full_vector_fields_converge(self):  #: Verify mesh-dependent error against exact resistance and independent smooth-current integration.
        import numpy as np  #: Measure vector errors without dropping small transverse components.
        spec = model()  #: Use one fixed physical geometry and voltage through the refinement sequence.
        references = [independent_field(spec,p,24) for p in spec['probes_m']]  #: Derive separate references at every probe.
        for p, value in zip(spec['probes_m'],references):  #: Establish reference quadrature stability rather than assuming an exact numerical integral.
            self.assertLess(np.linalg.norm(np.asarray(independent_field(spec,p,16))-value)/np.linalg.norm(value), 1e-10)  #: Require independent quadrature changes below the test reference tolerance.
        errors, resistance = [], []  #: Collect actual physical discretisation errors across three meshes.
        for cells in ([16,1,1],[32,2,2],[64,4,4]):  #: Refine angular faceting and finite conductor cross-section together.
            solved = solve_loop(dict(spec,cells=cells))  #: Run actual conduction, closure and magnetic source integration.
            errors.append(max(np.linalg.norm(np.asarray(f['B_T'])-ref)/np.linalg.norm(ref) for f,ref in zip(solved['magnetic_field'],references)))  #: Check all vector-field samples, not just the centre component.
            resistance.append(abs(solved['resistance_ohm']/solved['analytic_resistance_ohm']-1))  #: Compare against the separately derived full-loop resistance.
        self.assertTrue(all(a>b for a,b in zip(errors,errors[1:])))  #: Require improving field error across the actual sequence.
        self.assertTrue(all(a>b for a,b in zip(resistance,resistance[1:])))  #: Require improving geometric resistance error independently.
        self.assertLess(errors[-1], .005)  #: Qualify the stated finite-loop probe accuracy on this mesh and geometry.
        self.assertLess(resistance[-1], .003)  #: Bound the finest tested smooth-annulus resistance difference.
        self.assertAlmostEqual(references[0][2],solved['analytic_center_Bz_T'],delta=abs(references[0][2])*1e-12)  #: Cross-check the analytical centre expression against cylindrical volume integration.

    def test_every_face_seam_return_and_global_moment(self):  #: Independently test local continuity, physical return coverage and a global magnetic observable.
        solved = solve_loop(model([32,2,2]))  #: Generate an actual closed finite-copper field source.
        recovered = solved['conservative_current']  #: Read the field representation used by Biot-Savart.
        cell, jump, wall, cut = independent_flux_errors(solved,recovered)  #: Recompute all fluxes from RT0 vectors and physical face geometry.
        self.assertLess(max(cell,jump,wall), 1e-10)  #: Require cell balance, shared normal continuity and insulated-wall conservation.
        self.assertAlmostEqual(cut['high'],-cut['low'],delta=1e-10)  #: Check the total two-sided cut current independently of stored face currents.
        observed = {}  #: Re-evaluate normal currents on each seam side from the actual reconstructed fields.
        for index in {i for pair in recovered['periodic_closure']['face_pairs'] for i in pair}:  #: Visit every coincident cap triangle.
            t = recovered['first_cell'][index]  #: Locate the physical owner on this side of the seam.
            face = recovered['faces'][index]  #: Read only the topological triangle identity.
            center = [sum(solved['mesh']['nodes_m'][n][d] for n in solved['mesh']['tetrahedra'][t])/4 for d in range(3)]  #: Recover the tetrahedron centre from mesh vertices.
            midpoint = [sum(solved['mesh']['nodes_m'][n][d] for n in face)/3 for d in range(3)]  #: Recover the triangular integration point independently.
            vector = [j+recovered['divergence_A_m3'][t]*(x-y)/3 for j,x,y in zip(recovered['current_density_at_cell_centroid_A_m2'][t],midpoint,center)]  #: Evaluate the complete RT0 current rather than the stored flux value.
            observed[index] = dot(vector,recovered['face_area_vectors_m2'][index])  #: Integrate the recovered normal current through this cap.
        self.assertLess(max(abs(observed[i]+observed[j]) for i,j in recovered['periodic_closure']['face_pairs']),1e-10)  #: Require pointwise equal-and-opposite seam fluxes.
        center = solved['magnetic_field'][0]  #: Inspect the field where both physical half-loops have equal analytical contributions.
        self.assertAlmostEqual(center['return_half_B_T'][2]/center['B_T'][2],.5,delta=1e-5)  #: Demonstrate that the explicit return half contributes to the solved field.
        self.assertLess(math.dist(solved['source_integrals']['volume_integral_J_A_m'],[0.,0.,0.]),1e-12)  #: A closed insulating source must have zero integrated vector current.
        spec = solved['input']  #: Use independent smooth-annulus geometry for the moment comparison.
        exact = spec['conductivity_S_m']*spec['voltage_V']*spec['thickness_m']*(spec['outer_radius_m']**2-spec['inner_radius_m']**2)/4  #: Derive m_z=one-half integral r J_theta dV in A m².
        self.assertLess(abs(solved['source_integrals']['magnetic_moment_A_m2'][2]/exact-1),.01)  #: Check a volume observable independent of local current balance.

    def test_drive_sign_conductivity_and_zero(self):  #: Preserve physical scaling without changing the source topology.
        import numpy as np  #: Compare complete vectors under changed drive.
        spec = model([8,1,1])  #: Use a bounded coarse mesh for scaling identities.
        positive = solve_loop(spec)  #: Compute the actual positive-drive reference source.
        for voltage, sigma, factor in ((-.002,58e6,-2.),(.001,29e6,.5),(0.,58e6,0.)):  #: Exercise reversal, conductivity scaling and the no-current state.
            solved = solve_loop(dict(spec,voltage_V=voltage,conductivity_S_m=sigma))  #: Resolve the source and field rather than rescaling saved output.
            self.assertTrue(np.allclose(solved['magnetic_field'][0]['B_T'],factor*np.asarray(positive['magnetic_field'][0]['B_T']),rtol=1e-10,atol=1e-15))  #: Require signed source-field linearity.
            self.assertAlmostEqual(solved['joule_power_W'],positive['joule_power_W']*(voltage/.001)**2*(sigma/58e6),delta=1e-12)  #: Check independent scalar energy scaling.

    def test_closure_requires_complete_coincident_geometry(self):  #: Reject implicit returns, partial cuts and malformed pairing.
        solved = solve_loop(model([8,1,1]))  #: Obtain valid actual seam topology.
        source = dict(solved,format='magnetics-studio.dc-conduction/1')  #: Present its unmodified scalar fields to the public reconstruction API.
        pairs = solved['conservative_current']['periodic_closure']['node_pairs']  #: Start from the complete declared cut mapping.
        for invalid in (pairs[:-1],pairs+[pairs[0]],[[True,pairs[0][1]]],[[p[1],p[0]] for p in pairs]):  #: Exercise missing, duplicate, boolean and reversed identity mappings.
            with self.assertRaises(ValueError):  #: Require fail-closed topology validation.
                reconstruct_current(source,periodic_pairs=invalid)  #: Never repair a caller's electrical closure silently.
        displaced = copy.deepcopy(source)  #: Isolate a physically separated cut case.
        displaced['mesh']['nodes_m'][pairs[0][1]] = tuple(v+.0001 for v in displaced['mesh']['nodes_m'][pairs[0][1]])  #: Move one second-cap point away from its declared partner.
        with self.assertRaises(ValueError):  #: Require a geometric discontinuity to remain an error.
            reconstruct_current(displaced,periodic_pairs=pairs)  #: Do not bridge the gap by electrical metadata alone.

    def test_preflight_and_cancellation(self):  #: Protect explicit SI, bounded mesh and nonsingular field scope.
        for change in ({'cells':[4,1,1]},{'cells':[128,128,128]},{'voltage_V':True}, {'probes_m':[[.012,0.,0.]]}, {'probes_m':[[0.,0.,float('nan')]]}, {'probes_m':[]}):  #: Exercise topology budgets, bad units and unsupported probe requests.
            with self.assertRaises(ValueError):  #: Fail before publishing a source or field result.
                solve_loop(dict(model(),**change))  #: Run the actual request boundary.
        with self.assertRaises(Cancelled):  #: Preserve the existing cancellation contract.
            solve_loop(model(),cancel=lambda:True)  #: Stop before the expensive source solve.

    def test_actual_cli_and_input_preservation(self):  #: Verify finite source output and detached file handling through the real command.
        with tempfile.TemporaryDirectory() as folder:  #: Keep outputs reproducible and independent of delivered historical fixtures.
            source, output = Path(folder)/'model.json', Path(folder)/'result.json'  #: Use distinct explicit input and result paths.
            text = json.dumps(model([8,1,1]))  #: Save an explicit complete SI request.
            source.write_text(text)  #: Retain original bytes for overwrite checks.
            command = [sys.executable,str(ROOT/'tools/solve_loop.py'),str(source)]  #: Select the delivered CLI and current interpreter.
            run = subprocess.run(command+[str(output)],capture_output=True,text=True,timeout=30)  #: Execute the real end-to-end solve.
            self.assertEqual(run.returncode,0,run.stderr)  #: Require successful numerical and serialization completion.
            self.assertGreater(json.loads(output.read_text())['magnetic_field'][0]['B_T'][2],0)  #: Check that the output contains an actual nonzero magnetic field.
            refused = subprocess.run(command+[str(source)],capture_output=True,text=True,timeout=30)  #: Attempt the prohibited input-path overwrite.
            self.assertNotEqual(refused.returncode,0)  #: Require path protection to reject the request.
            self.assertEqual(source.read_text(),text)  #: Verify exact input bytes remain unchanged.

    def test_explicit_optional_dependency_profile(self):  #: Ensure the pure-Python environment never silently enables this SciPy operation.
        with tempfile.TemporaryDirectory() as folder:  #: Use an isolated request and uncreated result path.
            source, output = Path(folder)/'model.json', Path(folder)/'result.json'  #: Set explicit test file destinations.
            source.write_text(json.dumps(model([8,1,1])))  #: Use a valid request so only the profile boundary causes rejection.
            run = subprocess.run([sys.executable,str(ROOT/'tools/solve_loop.py'),str(source),str(output)],env={**os.environ,'MAGNETICS_PURE_PYTHON':'1'},capture_output=True,text=True,timeout=30)  #: Execute the actual standard-library-only profile.
            self.assertNotEqual(run.returncode,0)  #: Refuse unsupported numerical dependencies rather than produce partial output.
            self.assertIn('SciPy-enabled',run.stderr)  #: Preserve an actionable explanation of the selected environment.
            self.assertFalse(output.exists())  #: Leave no unqualified solved artifact.
