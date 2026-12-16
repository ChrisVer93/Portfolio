"""Boundary, actual geometry, local mark and genuine native refinement checks."""
import copy,unittest  #: Preserve caller data while injecting explicit invalid geometry or stale field receipts.
from importlib.util import find_spec  #: Keep actual compiled solve/refinement execution optional in the reference-only profile.
from tools.rectangular_loop import solve_source  #: Construct one actual physically closed finite-current source for fixture geometry.
from tools.rectangular_domain import shell_frame  #: Use a checked complete cube with explicit source and zero-current air ownership.
from tools.probe_air_refinement import box_boundary,probe_air_plan,refine_probe_air  #: Test complete physical exterior checks and the exact delivered local-air mark/refinement adapter.
from tools.rectangular_refinement import solve_checked  #: Execute real accepted-result-bound native magnetic fields.
from tools.loop_mesh_difference import compare_nested  #: Independently integrate complete genuine nested order-zero field differences.
from tools.loop_domain import fingerprint  #: Check exact caller/source/result identity and label analytical synthetic field receipts explicitly.


class ProbeAirTests(unittest.TestCase):  #: Separate physical mesh/control checks from optional compiled field execution.
    @classmethod  #: Solve one immutable physical source fixture per test class, rather than fabricating a current field.
    def setUpClass(cls):cls.source=solve_source(n=1);cls.boxes=[[[-.001]*3,[.001]*3]]  #: Retain a real closed DC source and an explicitly defined2mm cubic air observer.
    def test_invalid_controls_and_order(self):  #: Reject unsupported controls before geometry work or native allocation.
        for halo in (True,-1,3,float('nan')):  #: Cover boolean, negative, oversized and nonfinite halo requests.
            with self.assertRaises(ValueError):probe_air_plan({},dict(order=0),self.boxes,halo)  #: Require deterministic preflight rejection for every invalid control.
        with self.assertRaises(ValueError):probe_air_plan({},dict(order=2),self.boxes)  #: Refuse higher-order centroid-only fields before binding or residual computation.
        with self.assertRaises(ValueError):probe_air_plan({},dict(order=0),[])  #: Require at least one explicit finite observer volume.
    def test_complete_physical_boundary(self):  #: Check exact cube areas/volume and reject independently corrupted boundary geometry.
        frame=shell_frame(self.source,[.04]);proof=box_boundary(frame);self.assertAlmostEqual(proof['volume_m3'],.08**3);self.assertLess(proof['max_relative_face_area_defect'],1e-12)  #: Compare actual tetrahedral geometry with analytical cube measures in SI units.
        for defect in ('missing','duplicate','moved'):  #: Exercise complete labels, duplicate triangles and escaped physical coordinates separately.
            bad=copy.deepcopy(frame)  #: Preserve the accepted physical source/mesh fixture.
            if defect=='missing':bad['mesh']['boundary_faces'].pop()  #: Remove one real exterior triangle without changing volume cells.
            elif defect=='duplicate':bad['mesh']['boundary_faces'].append(bad['mesh']['boundary_faces'][0])  #: Duplicate one positive exterior area contribution.
            else:bad['mesh']['nodes'][0]=[-.041,-.04,-.04]  #: Move an actual cube corner beyond its declared physical boundary.
            with self.assertRaises(ValueError):box_boundary(bad)  #: Refuse each malformed physical boundary before refinement or field comparison.
    def test_geometric_air_halo_and_stale_field(self):  #: Verify deterministic air marks on an explicitly synthetic constant-vector analytical fixture.
        frame=shell_frame(self.source,[.04]);solution=dict(order=0,B_at_cell_centroids_T=[[0.,0.,1e-5] for _ in frame['mesh']['elements']]);solution['qa_binding']=dict(frame_sha256=fingerprint(frame),solution_sha256=fingerprint(solution));before=fingerprint((frame,solution));a=probe_air_plan(frame,solution,self.boxes,0);b=probe_air_plan(frame,solution,self.boxes,1)  #: Bind a labelled synthetic B field only for geometry/selection accounting, not as a FEM solve.
        self.assertEqual(fingerprint((frame,solution)),before);self.assertTrue(set(a['marked_cells'])<=set(b['marked_cells']));self.assertTrue(set(b['probe_seed_cells'])<=set(b['marked_cells']));self.assertTrue(all(frame['mesh']['copper_source_cell'][i]<0 for i in b['marked_cells']));self.assertEqual(b['marked_copper_cells'],0)  #: Require immutable callers, complete seed retention and exclusively air explicit marks.
        solution['B_at_cell_centroids_T'][0][0]=1.  #: Deliberately alter one synthetic field value without updating its integrity receipt.
        with self.assertRaises(ValueError):probe_air_plan(frame,solution,self.boxes)  #: Reject a stale accepted field before geometric marking or diagnostics.
    @unittest.skipUnless(find_spec('ngsolve'),'Optional actual native local-air refinement')  #: Label unavailable compiled fields/refinement explicitly in reference-only discovery.
    def test_actual_native_refinement_and_source_detachment(self):  #: Execute two real fields and native local refinement before evaluating exact source/domain/norm evidence.
        frame=shell_frame(self.source,[.04,.08]);first=solve_checked(frame);before=fingerprint((frame,first));fine,proof=refine_probe_air(frame,first,self.boxes,1);second=solve_checked(fine);change=compare_nested(frame,first,fine,second)  #: Solve actual accepted fields on the old and genuine refined meshes with an identical complete solved current.
        self.assertEqual(fingerprint((frame,first)),before);self.assertIsNot(fine['source'],frame['source']);self.assertEqual(fingerprint(fine['source']),fingerprint(frame['source']));self.assertGreater(len(fine['mesh']['elements']),len(frame['mesh']['elements']))  #: Require unchanged caller/current data, detached source ownership and real refinement.
        self.assertEqual(proof['marked_copper_cells'],0);self.assertLess(proof['source_binding']['max_relative_parent_volume_error'],1e-9);self.assertLess(change['relative_nested_energy_defect'],1e-7);self.assertGreater(change['energy_increment_J'],0)  #: Check actual air marks, complete source coverage and the exact same-domain discrete energy identity without an accuracy claim.


if __name__=='__main__':unittest.main()  #: Support focused Windows/native execution and isolated regression discovery.
