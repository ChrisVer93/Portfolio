"""Actual orientation/source symmetry, fixed circulation and independent reference comparisons."""
import copy,unittest  #: Preserve genuine source fixtures and test separate geometry/physical failure modes.
import numpy as np  #: Compare complete signed solved current arrays independently of stored status labels.
from tools.oriented_current import solve_oriented_source,fixed_oriented_source,orientation_geometry,reflection_audit  #: Exercise actual new scalar solves, complete boundary proof and full affine reflection checks.
from tools.source_refinement import solve_source_mesh,current_norms  #: Compare against unchanged original source construction and quadratic diagnostics.
from tools.volume_current_projection import project_volume_current,difference_squared  #: Solve the unchanged experimental volume fit and integrate full field differences.
from tools.extruded_current_reference import lift_reference  #: Use the independently solved matched complementary current and energy identities.
from tools.loop_domain import fingerprint  #: Detect any mutation of accepted caller data.


class OrientedCurrentTests(unittest.TestCase):  #: Keep genuine DC fixtures and independent physical/reflection/reference checks separate.
    @classmethod
    def setUpClass(cls):cls.source=fixed_oriented_source(1,2,'mirror',3.)[1]  #: Solve actual pilot and adjusted-voltage mirrored sources once for immutable fixture reads.
    def test_original_uniform_equivalence(self):  #: Require exact original topology and actual current equivalence for the unchanged uniform pattern.
        old=solve_source_mesh(1,2);new=solve_oriented_source(1,2,pattern='uniform');self.assertEqual(old['mesh'],new['mesh']);self.assertEqual(old['potential_V'],new['potential_V']);self.assertEqual(old['current_density_A_m2'],new['current_density_A_m2']);self.assertEqual(old['conservative_current'],new['conservative_current'])  #: Compare full original solved data rather than only matching resistance or cell counts.
    def test_true_reflection_and_unchanged_physical_geometry(self):  #: Require exactly symmetric actual source cells/fields and unchanged surfaces and shape.
        proof=orientation_geometry(self.source);audit=reflection_audit(self.source);self.assertTrue(audit['mesh_invariant']);self.assertLess(audit['relative_raw_current_defect'],1e-9);self.assertLess(audit['relative_conservative_current_defect'],1e-8);self.assertAlmostEqual(proof['boundary_area_m2']['high'],.01*.002,places=14)  #: Check real polar-vector reflection, exact drive area and full current continuity independently.
        uniform=solve_oriented_source(1,2,pattern='uniform');other=orientation_geometry(uniform);self.assertFalse(reflection_audit(uniform)['mesh_invariant']);self.assertAlmostEqual(proof['shape_sum'],other['shape_sum'],places=8);self.assertEqual(proof['copper_tetrahedra'],other['copper_tetrahedra']);self.assertEqual(proof['boundary_area_m2'],other['boundary_area_m2'])  #: Isolate orientation at unchanged cell inventory/shape/surfaces and refuse cross-space nearest-cell symmetry comparisons.
    def test_actual_volume_and_complementary_reference(self):  #: Compare genuinely solved projections/reference currents on the altered physical tetrahedra.
        before=fingerprint(self.source);volume,p=project_volume_current(self.source);reference,q=lift_reference(self.source);self.assertEqual(fingerprint(self.source),before);self.assertLess(p['relative_projection_identity_defect'],1e-8);self.assertLess(q['relative_energy_identity_defect'],1e-8);self.assertLess(reflection_audit(volume)['relative_conservative_current_defect'],1e-8);self.assertEqual(current_norms(reference)['rt0_axial_L2_fraction'],0.);self.assertGreater(difference_squared(self.source,volume['conservative_current'],reference['conservative_current']),0.)  #: Require exact discrete optimality/complementarity and symmetry without presuming improved axial or total accuracy.
    def test_real_signed_current_and_power_response(self):  #: Preserve physical polarity through genuine opposite-drive pilot/accepted solves.
        negative=fixed_oriented_source(1,2,'mirror',-3.)[1];self.assertAlmostEqual(negative['terminal_current_into_conductor_A']['high'],-3.,places=11);self.assertAlmostEqual(negative['joule_power_W'],self.source['joule_power_W'],places=12);self.assertLess(float(np.linalg.norm(np.asarray(negative['conservative_current']['current_density_at_cell_centroid_A_m2'])+np.asarray(self.source['conservative_current']['current_density_at_cell_centroid_A_m2']))),1e-8)  #: Require real reaction-current reversal, even Joule power and odd full reconstructed fields without saved-array scaling.
    def test_pattern_and_geometry_guards(self):  #: Refuse unsupported controls and altered physical sources before comparison.
        for pattern,m in (('bad',2),('mirror',1),('alternating',1)):  #: Keep local-reflection semantics explicit and bounded.
            with self.assertRaises(ValueError):solve_oriented_source(1,m,pattern=pattern)  #: Reject unsupported patterns before sparse solve allocation.
        for kind in ('thickness','seam','nonfinite'):  #: Break distinct physical geometry, closure or current assumptions on detached data.
            bad=copy.deepcopy(self.source)  #: Preserve the accepted physical source across deliberate negative tests.
            if kind=='thickness':bad['input']['thickness_m']*=2  #: Mislabel finite conductor bounds and volume.
            elif kind=='seam':bad['conservative_current']['periodic_closure']['node_pairs'].pop()  #: Remove one required coincident electrical cut pairing.
            else:bad['conservative_current']['current_density_at_cell_centroid_A_m2'][0]=[float('nan'),0.,0.]  #: Supply an explicitly nonfinite conservative current vector.
            with self.assertRaises(ValueError):orientation_geometry(bad)  #: Require an explicit failure rather than a plausible geometric or symmetry result.


if __name__=='__main__':unittest.main()  #: Support focused Windows/source execution and supervised per-module discovery.
