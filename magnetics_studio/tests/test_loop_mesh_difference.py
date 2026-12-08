"""Independent synthetic norm/ownership guards and optional real nested-field checks."""
import copy,math,os,unittest  #: Exercise exact analytic integrals, detached data and explicit optional execution.
from importlib.util import find_spec  #: Keep unavailable compiled solvers labelled as skips.
from tools.loop_mesh_difference import compare_nested  #: Exercise the independent physical interlevel integration and source/domain guards.


def fixture():  #: Construct one unit right tetrahedron split exactly at one edge midpoint.
    nodes=[[0.,0.,0.],[1.,0.,0.],[0.,1.,0.],[0.,0.,1.],[.5,0.,0.]];settings=dict(radial_air_m=[2.],axial_air_m=[2.],hole_cells=1);source=dict(identity='synthetic constant fields, not a solved current')  #: Define explicit metre coordinates and synthetic comparison provenance.
    coarse=dict(source=source,input=settings,mesh=dict(nodes=nodes,elements=[[0,1,2,3]]));fine=copy.deepcopy(coarse);fine['mesh']['elements']=[[0,4,2,3],[4,1,2,3]]  #: Preserve the same complete physical parent with two equal-volume children.
    energy=1/(6*8*math.pi*1e-7);first=dict(order=0,B_at_cell_centroids_T=[[0.,0.,1.]],energy_J=energy);second=dict(order=0,B_at_cell_centroids_T=[[.2,0.,1.],[-.2,0.,1.]],energy_J=1.04*energy)  #: Set a zero-mean child perturbation with independently known squared norm and energy increment.
    return coarse,first,fine,second  #: Return detached synthetic geometry and field data for each negative control.


@unittest.skipUnless(find_spec('numpy'),'NumPy comparison profile required')  #: This QA integration uses bounded NumPy containment arrays.
class MeshDifferenceTests(unittest.TestCase):  #: Test independent expected mathematics rather than repeated solver outputs.
    def test_analytic_full_vector_norm_and_energy(self):  #: Check exact unit-tetrahedron integration and orthogonality accounting.
        c,a,f,b=fixture();before=copy.deepcopy((c,a,f,b));r=compare_nested(c,a,f,b)  #: Run the real comparison on independently prescribed constant vector fields.
        self.assertAlmostEqual(r['difference_energy_J'],.04*a['energy_J']);self.assertAlmostEqual(r['relative_interlevel_B_norm'],math.sqrt(.04/1.04),places=13)  #: Require the analytically derived volume-integrated vector change.
        self.assertLess(r['relative_nested_energy_defect'],1e-12);self.assertLess(r['max_relative_parent_volume_error'],1e-14);self.assertEqual(r['parent_indices'],[0,0])  #: Check full child coverage and the independent Galerkin-like synthetic identity.
        self.assertEqual((c,a,f,b),before);self.assertFalse(r['certified_error_bound']);self.assertFalse(r['used_for_marking'])  #: Preserve caller data and truthful diagnostic-only scope.

    def test_source_domain_and_order_changes_rejected(self):  #: Reject comparisons that confound mesh effects with load, boundary or approximation order.
        for kind in ('source','domain','order'):  #: Exercise each independent physical comparison contract.
            c,a,f,b=fixture()  #: Restore fresh valid geometry and fields before each corruption.
            if kind=='source':f['source']['identity']='different current'  #: Change the complete source snapshot.
            elif kind=='domain':f['input']['radial_air_m']=[3.]  #: Move a declared physical exterior boundary.
            else:b['order']=2  #: Supply a higher-order field represented only by centroid samples.
            with self.assertRaises(ValueError):compare_nested(c,a,f,b)  #: Never promote these incompatible comparisons to exact mesh-only norms.

    def test_lost_duplicate_crossing_and_nonfinite_cells_rejected(self):  #: Catch geometric volume loss and nonnested fine fields independently of aggregate counts.
        for kind in ('lost','duplicate','crossing','nonfinite','missing_B','energy'):  #: Probe incomplete coverage, overlaps, escaped geometry and stale/nonfinite fields.
            c,a,f,b=fixture()  #: Retain one exact valid parent/children decomposition per case.
            if kind=='lost':f['mesh']['elements'].pop();b['B_at_cell_centroids_T'].pop()  #: Remove half the actual physical parent volume.
            elif kind=='duplicate':f['mesh']['elements'][1]=f['mesh']['elements'][0][:]  #: Duplicate a physical child while keeping the array sizes unchanged.
            elif kind=='crossing':f['mesh']['nodes'][4]=[.5,.1,.1]  #: Move a nominal midpoint off the original edge, destroying complete parent coverage.
            elif kind=='nonfinite':b['B_at_cell_centroids_T'][0][0]=float('nan')  #: Poison one actual vector component.
            elif kind=='missing_B':b['B_at_cell_centroids_T'].pop()  #: Leave a fine cell without a matching solved field.
            else:b['energy_J']*=2  #: Corrupt stored energy while preserving all actual physical field vectors.
            with self.assertRaises(ValueError):compare_nested(c,a,f,b)  #: Require explicit rejection instead of silently integrating only available data.

    def test_zero_and_vector_scaling(self):  #: Keep undefined relative zero-field norms separate from real normalized changes.
        c,a,f,b=fixture();r=compare_nested(c,a,f,b)  #: Retain a valid independently known reference norm.
        a['B_at_cell_centroids_T']=[[2*v for v in x] for x in a['B_at_cell_centroids_T']];b['B_at_cell_centroids_T']=[[2*v for v in x] for x in b['B_at_cell_centroids_T']];a['energy_J']*=4;b['energy_J']*=4  #: Scale physical current/field amplitude consistently in this synthetic linear example.
        doubled=compare_nested(c,a,f,b);self.assertAlmostEqual(doubled['difference_energy_J'],4*r['difference_energy_J']);self.assertAlmostEqual(doubled['relative_interlevel_B_norm'],r['relative_interlevel_B_norm'])  #: Require joule norms to scale quadratically and relative norms to stay dimensionless.
        a['B_at_cell_centroids_T']=[[0.,0.,0.]];b['B_at_cell_centroids_T']=[[0.,0.,0.],[0.,0.,0.]];a['energy_J']=b['energy_J']=0.;zero=compare_nested(c,a,f,b)  #: Evaluate the genuine zero-field arithmetic case.
        self.assertEqual(zero['difference_energy_J'],0.);self.assertIsNone(zero['relative_interlevel_B_norm'])  #: Do not manufacture a meaningful relative zero-field error.

    @unittest.skipUnless(find_spec('ngsolve') and os.environ.get('MAGNETICS_PURE_PYTHON')!='1','Optional native refinement profile required')  #: Keep real native evidence separate from pure geometric assertions.
    def test_actual_nested_galerkin_identity(self):  #: Solve genuine fixed-current fields before and after established-mesher refinement.
        from engine.loop_fem import solve_loop_fem  #: Compute one actual closed-current source and conforming reference mesh.
        from engine.loop_native import solve_native_transfer  #: Execute the unchanged mixed native magnetic formulation.
        from engine.loop_adaptive import refine_frame  #: Refine one actual physical tetrahedron with source-preserving conformity closure.
        from tests.test_loop_fem import request  #: Use the original explicit finite annulus and three physical probes.
        coarse=solve_loop_fem(request());a=solve_native_transfer(coarse,0);fine,proof=refine_frame(coarse,{0});b=solve_native_transfer(fine,0);r=compare_nested(coarse,a,fine,b)  #: Run both actual field solves on one retained recovered current and fixed exterior domain.
        self.assertGreater(r['fine_cells'],r['coarse_cells']);self.assertLess(r['max_relative_parent_volume_error'],1e-10);self.assertLess(proof['max_relative_parent_volume_error'],1e-10)  #: Require actual conforming refinement and complete magnetic/current parent coverage.
        self.assertGreater(r['energy_increment_J'],0.);self.assertLess(r['relative_nested_energy_defect'],1e-7)  #: Independently check the nested mixed-field energy-difference identity without claiming a true-error bound.


if __name__=='__main__':unittest.main()  #: Expose focused reproducible pure and optional native case outcomes.
