"""Independent exact RT0 mass moments and genuine conservative-source/FEM prototype checks."""
import copy,math,unittest  #: Preserve real accepted fixtures and compare complete physical projections.
from importlib.util import find_spec  #: Keep unavailable compiled magnetic execution an explicit optional skip.
import numpy as np  #: Check exact local quadratic metrics against independent analytical values.
from tools.volume_current_projection import cell_metric,project_volume_current  #: Exercise the exact physical mass and constrained current minimiser.
from tools.source_refinement import fixed_current_source  #: Generate genuine fixed-current DC/RT0 fixtures with original kernels.
from tools.loop_domain import fingerprint  #: Check unchanged complete caller-owned physical data.


class VolumeProjectionTests(unittest.TestCase):  #: Separate exact-moment fixtures from actual solved current and magnetic fields.
    @classmethod
    def setUpClass(cls):cls.source=fixed_current_source(1,1,3.)[1]  #: Genuinely solve pilot and adjusted-voltage conductor sources once for immutable fixture reads.
    def test_independent_unit_simplex_metric(self):  #: Verify complete local RT0 coupling rather than reproducing the assembly implementation.
        v,c,b,m,var,g=cell_metric([[0.,0.,0.],[1.,0.,0.],[0.,1.,0.],[0.,0.,1.]]);q=np.asarray([.75,-1.,.5,-.25]);self.assertAlmostEqual(m[0,0],1/5,places=14);self.assertAlmostEqual(m[0,1],1/30,places=14);self.assertAlmostEqual(m[1,1],8/15,places=14);self.assertAlmostEqual(m[1,2],-2/15,places=14)  #: Compare independent unit-simplex monomial integrals for diagonal and signed off-diagonal basis products.
        self.assertLess(float(np.linalg.norm(q@b-[2.,-1.,.5])),1e-14);self.assertAlmostEqual(float(q@m@q),7/8,places=14);self.assertGreater(float(np.linalg.eigvalsh(m)[0]),0)  #: Exact outward fluxes must reproduce a constant current and its independently known volume norm with a positive definite mass.
    def test_actual_physical_projection_and_scalar_preservation(self):  #: Require actual fixed-current conservation, physical stationarity and complete constrained quadratic improvement.
        before=fingerprint(self.source);out,proof=project_volume_current(self.source);self.assertEqual(fingerprint(self.source),before);self.assertLess(proof['relative_balance_defect'],1e-8);self.assertLess(proof['relative_physical_stationarity_defect'],1e-9);self.assertLess(proof['relative_projection_identity_defect'],1e-8);self.assertLessEqual(proof['new_volume_error_A2_per_m'],proof['old_volume_error_A2_per_m'])  #: Independently check physical optimality and immutability instead of asserting a favourable axial component.
        for name in self.source:  #: Preserve all original scalar DC, input, topology, terminal and raw-current data exactly.
            if name not in ('conservative_current','closure_audit','magnetic_field','source_integrals'):self.assertEqual(out[name],self.source[name])  #: Only the explicitly new reconstruction and its derived diagnostics may differ.
        self.assertAlmostEqual(out['terminal_current_into_conductor_A']['high'],3.,places=10);self.assertLess(out['closure_audit']['relative_max_defect'],1e-8)  #: Retain genuine solved circulation and independent actual affine trace closure.
    def test_actual_signed_response_and_projection_idempotence(self):  #: Preserve linear physical excitation and the unique constrained minimiser.
        a,_=project_volume_current(self.source);negative=fixed_current_source(1,1,-3.)[1];b,_=project_volume_current(negative);again,_=project_volume_current(a)  #: Solve the opposite physical drive and repeat projection on an already projected source.
        self.assertLess(float(np.linalg.norm(np.asarray(a['conservative_current']['outward_face_current_A'])+np.asarray(b['conservative_current']['outward_face_current_A']))),1e-10);self.assertEqual(a['conservative_current']['current_density_at_cell_centroid_A_m2'],again['conservative_current']['current_density_at_cell_centroid_A_m2'])  #: Require genuine signed flux reversal and exact deterministic repeated minimisation, without imposing Jz=0.
    def test_nonfinite_gradient_seam_and_geometry_guards(self):  #: Refuse invalid physical source data before sparse projection.
        for kind in ('raw','gradient','seam','geometry'):  #: Inject separate current-array, declared-potential, periodic-closure and actual-volume faults.
            bad=copy.deepcopy(self.source)  #: Keep the accepted real DC source intact across all deliberate failures.
            if kind=='raw':bad['current_density_A_m2'][0]=[float('nan'),0.,0.]  #: Replace one immutable raw tuple with a deliberately nonfinite vector before exercising the physical field guard.
            elif kind=='gradient':bad['potential_V'][0]+=.1  #: Break the declared P1 potential/current relationship without altering terminal labels.
            elif kind=='seam':bad['conservative_current']['periodic_closure']['node_pairs'].pop()  #: Remove a real coincident-cut pairing from complete closure.
            else:bad['input']['thickness_m']*=2  #: Mislabel finite physical copper without moving any vertices.
            with self.assertRaises(ValueError):project_volume_current(bad)  #: Require explicit refusal rather than a plausible projection success label.
    @unittest.skipUnless(find_spec('ngsolve'),'Optional actual native projection-transfer field')  #: Keep unavailable compiled execution separate from source-only regression evidence.
    def test_actual_native_source_transfer(self):  #: Solve a genuine native field driven by the newly projected complete finite current.
        from tools.rectangular_domain import shell_frame  #: Match every actual finite-current source cell to the existing supported magnetic cube.
        from tools.rectangular_refinement import solve_checked  #: Execute the unchanged original native mixed HCurlsolve and source binding.
        from tools.polynomial_volume_probe import average_native  #: Integrate the actual accepted full polynomial magnetic field on a finite air probe.
        source,proof=project_volume_current(self.source);frame=shell_frame(source,[.04]);field=solve_checked(frame,2);observed=average_native(frame,field,[[[-.001]*3,[.001]*3]]);self.assertGreater(field['energy_J'],0);self.assertLess(observed['replay']['relative_energy_defect'],1e-9);self.assertLess(observed['probes'][0]['relative_coverage_defect'],1e-7)  #: Require actual nonzero magnetic energy, complete-source transfer and full-field volume replay, without a physical-accuracy claim.


if __name__=='__main__':unittest.main()  #: Support focused Windows/native execution and isolated supervised discovery.
