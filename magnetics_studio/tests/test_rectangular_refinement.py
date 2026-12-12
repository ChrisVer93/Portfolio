"""Metadata/binding negative controls and real fixed-source native refinement checks."""
import copy,math,unittest  #: Compare independently known field integrals and preserve detached caller objects.
from importlib.util import find_spec  #: Label optional compiled FEM execution rather than counting unavailable checks as passes.
from tools.rectangular_refinement import check_binding,solve_checked,refine_checked  #: Test the exact delivered accepted-field integrity and current-preserving refinement adapter.
from tools.loop_mesh_difference import compare_nested  #: Verify complete metadata support without geometry-specific annular assumptions.
from tools.loop_domain import fingerprint  #: Define explicit synthetic integrity receipts and compare complete actual solved current snapshots.


class BindingTests(unittest.TestCase):  #: Keep integrity/preflight coverage independent of optional native libraries.
    def test_controls_and_order(self):  #: Reject ambiguous controls and higher-order fields before marking or compiled allocation.
        for bulk in (True,0.,1.,float('nan')):  #: Cover booleans, unsupported ranges and nonfinite fractions.
            with self.assertRaises(ValueError):refine_checked({},dict(order=0),bulk)  #: Require deterministic preflight failure for each invalid refinement request.
        with self.assertRaises(ValueError):refine_checked({},dict(order=2))  #: Keep higher-order centroid samples outside the existing constant-field marker.
    def test_stale_field_or_frame(self):  #: Check exact integrity semantics using an explicitly synthetic field rather than claiming a FEM solve.
        frame=dict(input=dict(air_half_extent_m=.08),source=dict(identity='synthetic'),mesh=dict(identity=1));solution=dict(order=0,energy_J=1.,B_at_cell_centroids_T=[[0.,0.,1.]])  #: Construct independent finite byte inventories solely for integrity negative controls.
        solution['qa_binding']=dict(frame_sha256=fingerprint(frame),solution_sha256=fingerprint(solution));before=copy.deepcopy((frame,solution));check_binding(frame,solution);self.assertEqual((frame,solution),before)  #: Accept only the bound unchanged snapshots without modifying the caller.
        frame['input']['air_half_extent_m']=.16  #: Change the finite-domain metadata while retaining the old field receipt.
        with self.assertRaises(ValueError):check_binding(frame,solution)  #: Reject a stale field before residual computation or source transfer.
        frame,solution=copy.deepcopy(before);solution['B_at_cell_centroids_T'][0][2]=2.  #: Change one actual vector while keeping the original success receipt.
        with self.assertRaises(ValueError):check_binding(frame,solution)  #: Require exact solved-field integrity rather than trusting an order or status label.
    @unittest.skipUnless(find_spec('numpy'),'Optional NumPy exact comparison')  #: Disclose the bounded independent geometric integration dependency.
    def test_rectangular_metadata_and_analytic_nested_norm(self):  #: Check general domain metadata with an analytically known synthetic tetrahedral vector change.
        nodes=[[0.,0.,0.],[1.,0.,0.],[0.,1.,0.],[0.,0.,1.],[.5,0.,0.]];c=dict(input=dict(air_half_extent_m=.08),source=dict(identity='synthetic'),mesh=dict(nodes=nodes,elements=[[0,1,2,3]]));f=copy.deepcopy(c);f['mesh']['elements']=[[0,4,2,3],[4,1,2,3]]  #: Define one exact unit-tetrahedron split without any invented annular settings.
        energy=1/(6*8*math.pi*1e-7);a=dict(order=0,energy_J=energy,B_at_cell_centroids_T=[[0.,0.,1.]]);b=dict(order=0,energy_J=1.04*energy,B_at_cell_centroids_T=[[.2,0.,1.],[-.2,0.,1.]])  #: Prescribe an independent zero-mean child perturbation with known joule norm.
        result=compare_nested(c,a,f,b);self.assertAlmostEqual(result['difference_energy_J'],.04*energy);self.assertLess(result['relative_nested_energy_defect'],1e-12)  #: Require the exact physical-volume vector integral and its independent energy increment.
        f['input']['air_half_extent_m']=.16  #: Move rectangular domain metadata while retaining the original field data.
        with self.assertRaises(ValueError):compare_nested(c,a,f,b)  #: Reject confounded boundary and mesh changes without requiring obsolete geometry-specific keys.


@unittest.skipUnless(find_spec('ngsolve'),'Optional native magnetic refinement profile')  #: Keep genuine compiled field execution separate from non-native regression evidence.
class NativeTests(unittest.TestCase):  #: Solve actual finite closed-current fields before testing source-preserving refinement.
    def test_actual_fixed_source_refinement(self):  #: Execute both real order-zero levels with the original recovered current unchanged.
        from tools.rectangular_loop import solve_source,fit_frame  #: Use the existing complete finite square-copper return geometry and Ohmic source.
        frame=fit_frame(solve_source(n=1));source=fingerprint(frame['source']);before=copy.deepcopy(frame);a=solve_checked(frame);fine,proof=refine_checked(frame,a);b=solve_checked(fine);delta=compare_nested(frame,a,fine,b)  #: Run actual native PDEs and established-mesher refinement, then integrate the complete interlevel field change independently.
        self.assertEqual(frame,before);self.assertEqual(fingerprint(fine['source']),source);self.assertGreater(len(fine['mesh']['elements']),len(frame['mesh']['elements']))  #: Require immutable caller/current data and genuine magnetic refinement.
        self.assertLess(proof['source_binding']['max_relative_parent_volume_error'],1e-9);self.assertLess(delta['relative_nested_energy_defect'],1e-7);self.assertGreater(delta['energy_increment_J'],0)  #: Check complete source-volume coverage and the exact fixed-source Galerkin energy identity without an absolute-error claim.
        bad=copy.deepcopy(frame);cell=next(i for i,t in enumerate(bad['mesh']['copper_source_cell']) if t>=0);bad['mesh']['copper_source_cell'][cell]=-1  #: Deliberately erase one physical copper-current assignment.
        with self.assertRaises(ValueError):solve_checked(bad)  #: Reject altered source ownership before native assembly.
    def test_actual_higher_order_not_marked(self):  #: Solve a genuine higher-order field while retaining the existing one-pass marking restriction.
        from tools.rectangular_loop import solve_source,fit_frame  #: Construct a fresh complete physical current and magnetic box for this independent check.
        frame=fit_frame(solve_source(n=1));native=solve_checked(frame,2);self.assertGreater(native['energy_J'],0);check_binding(frame,native)  #: Require actual nonzero higher-order physical energy and intact source/frame/result binding.
        with self.assertRaises(ValueError):refine_checked(frame,native)  #: Never use the higher-order centroid field as an order-zero refinement indicator.


if __name__=='__main__':unittest.main()  #: Support direct focused numerical checks and normal regression discovery.
