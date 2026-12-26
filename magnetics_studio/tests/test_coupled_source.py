"""S033 common-frame source and field sensitivity checks."""
import copy,unittest  #: Construct detached mismatch fixtures and require fail-closed comparisons.
from importlib.util import find_spec  #: Distinguish actual optional native execution from reference-profile tests.
from tools.oriented_current import fixed_oriented_source  #: Execute actual independently normalized coarse/fine DC cases.
from tools.oriented_magnetic_frame import oriented_frame  #: Construct the exact actual fine magnetic mesh.
from tools.extruded_current_reference import lift_reference  #: Execute independent finite complementary source.
from tools.coupled_source_comparison import physical_mesh,rebind_common,compare_common  #: Verify exact mesh substitution and complete matched norms.
from tools.rectangular_refinement import solve_checked  #: Actually solve and bind native magnetic fields.
from tools.oriented_magnetic_convergence import parent_map  #: Preserve the previous same-source-only guard.
from tools.loop_domain import fingerprint  #: Prove immutable caller geometry and current data.

class CoupledSourceTests(unittest.TestCase):  #: Test the common-frame QA path separately from production solvers.
    @classmethod  #: Share actual DC fixtures across tests; do not rely on historical saved solutions.
    def setUpClass(cls):  #: Build two nested uniform source spaces and one complete fixed magnetic frame.
        cls.coarse=fixed_oriented_source(1,1,'uniform',12.)[1];cls.fine=fixed_oriented_source(2,2,'uniform',12.)[1];cls.frame=oriented_frame(cls.fine,[.04])[0];cls.bound,cls.proof=rebind_common(cls.frame,cls.coarse)  #: Solve both physical currents and independently verify the exact common geometry.
    def test_exact_copper_parent_coverage(self):  #: Require every fine current tetrahedron to cover one original coarse parent without crossing.
        self.assertEqual(self.proof['source_binding']['source_cells'],72);self.assertEqual(self.proof['source_binding']['copper_children'],576);self.assertLess(self.proof['source_binding']['max_relative_parent_volume_error'],1e-9)  #: Check independent per-parent volume closure, not aggregate copper volume alone.
        self.assertEqual(fingerprint(physical_mesh(self.frame)),fingerprint(physical_mesh(self.bound)));self.assertEqual([t>=0 for t in self.frame['mesh']['copper_source_cell']],[t>=0 for t in self.bound['mesh']['copper_source_cell']])  #: Require exact ordered shared geometry and every occupied physical copper cell.
        self.assertEqual(fingerprint(self.bound['source']),fingerprint(self.coarse));self.assertNotEqual(fingerprint(self.frame['source']),fingerprint(self.bound['source']))  #: Require original source arrays preserved, with no nearest-cell replacement.
    def test_reject_nonnested_and_incompatible_excitation(self):  #: Reject actual nonnested triangulations and same-geometry mismatched drive.
        before=fingerprint((self.frame,self.coarse));reverse=fixed_oriented_source(1,1,'reverse',12.)[1];wrong=fixed_oriented_source(1,1,'uniform',-12.)[1]  #: Solve real incompatible source fixtures rather than only mock a tag.
        with self.assertRaises(ValueError):rebind_common(self.frame,reverse)  #: Reject a crossing source interface despite matching copper and actual current.
        with self.assertRaises(ValueError):rebind_common(self.frame,wrong)  #: Reject reversed signed circulation rather than silently normalise.
        bad=copy.deepcopy(self.frame);bad['mesh']['copper_source_cell'][next(i for i,t in enumerate(bad['mesh']['copper_source_cell']) if t>=0)]=-1  #: Corrupt one actual ownership label without changing physical coordinates.
        with self.assertRaises(ValueError):rebind_common(bad,self.coarse)  #: Require original accepted owner tags as well as new containment.
        with self.assertRaises(ValueError):parent_map(self.frame,self.bound,'p')  #: Do not weaken S032's same-load-only h/p/domain contract.
        self.assertEqual(fingerprint((self.frame,self.coarse)),before)  #: Verify failed operations never mutate caller data.
    def test_complement_preserves_geometry(self):  #: Solve and rebind the genuinely independent planar conservative source.
        reference,proof=lift_reference(self.fine);frame,binding=rebind_common(self.frame,reference)  #: Preserve the complete exact fine mesh and original scalar source metadata.
        self.assertEqual(frame['mesh'],self.frame['mesh']);self.assertNotEqual(fingerprint(frame['source']),fingerprint(self.fine));self.assertLess(proof['relative_energy_identity_defect'],1e-8);self.assertEqual(binding['source_binding']['copper_children'],576)  #: Require actual complementary identity and unchanged full source-owner topology.
    @unittest.skipUnless(find_spec('ngsolve'),'Optional genuine native current sensitivity')  #: Explicitly skip only the compiled field integration when unavailable.
    def test_actual_native_full_field_and_current_difference(self):  #: Exercise real matched native order2 solves and independent physical quadrature.
        a=solve_checked(self.bound,2);b=solve_checked(self.frame,2);before=fingerprint((self.bound,a,self.frame,b));r=compare_common(self.bound,a,self.frame,b,4);s=compare_common(self.bound,a,self.frame,b,5)  #: Integrate complete actual fields using independently evaluated positive rules.
        self.assertGreater(r['relative_J_norm_change'],0.01);self.assertGreater(r['relative_B_norm_change'],0.001);self.assertLess(r['magnetic_polarization_or_replay_defect'],1e-8);self.assertLess(r['current_polarization_or_replay_defect'],1e-8)  #: Verify nontrivial sensitivity and independent full-volume energy/norm checks, without asserting accuracy.
        self.assertAlmostEqual(r['relative_B_norm_change'],s['relative_B_norm_change'],places=10);self.assertAlmostEqual(r['relative_J_norm_change'],s['relative_J_norm_change'],places=10);self.assertFalse(r['certified_error_bound'])  #: Require rule agreement and the explicit lack of an absolute bound.
        zero=compare_common(self.frame,b,self.frame,b);self.assertEqual(zero['difference_energy_J'],0.);self.assertEqual(zero['current_difference_norm_squared_A2_per_m'],0.)  #: An identical actual accepted field/current pair must give exact zero squared difference.
        bad=copy.deepcopy(b);bad['energy_J']*=2  #: Challenge a stale physical result with unchanged original receipt.
        with self.assertRaises(ValueError):compare_common(self.bound,a,self.frame,bad)  #: Reject stale output before native coefficient replay.
        self.assertEqual(fingerprint((self.bound,a,self.frame,b)),before)  #: Verify caller-owned field arrays remain unchanged.
