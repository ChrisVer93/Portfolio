"""Synthetic accounting tests for matched-mesh studies; not numerical FEM evidence."""
import copy,unittest  #: Exercise detached inputs and intentionally corrupt evidence without native dependencies.
from tools.local_mesh_study import compare_meshes,summarize_case  #: Test the actual delivered offline comparison and validation functions.


def fixture(n=2,h=.4,error=.2):  #: Construct a deliberately synthetic accounting fixture, never a solved numerical benchmark.
    integration=lambda q:dict(quadrature_order=q,cell_error_squared_J=[1.]*n,total_error_squared_J=float(n))  #: Supply exact toy cell sums at both required integration labels.
    levels=[dict(cutoff=k,integrations=[integration(24),integration(32)],cell_quadrature_l1_relative_change=0.,tail_norm_squared_upper_J=0.,tail_norm_relative_to_true_error=0.) for k in (127,255)]  #: Make truncation and quadrature bookkeeping explicit while exercising neither a Fourier field nor FEM solve.
    return dict(problem='localization on fitted two-material constant-current cube',order=2,maxh_m=h,elements=n,space_dofs=n*10,source=dict(contrast=2000.,split=.37),truth=dict(error_squared_lower_J=float(n),error_squared_upper_J=float(n),relative_B_energy_error=error),mesh=dict(nodes_m=[[0.,0.,0.],[1.,0.,0.],[0.,1.,0.],[0.,0.,1.]],cells=[dict(id=i,vertices=[0,1,2,3]) for i in range(n)]),local_reference_levels=levels,metric_cell_values_J=dict(Set=[1.]*n,projection=None))  #: Retain complete toy arrays and an explicitly unavailable diagnostic for deterministic accounting assertions.


class LocalMeshStudyTests(unittest.TestCase):  #: Verify comparisons refuse unmatched physics and malformed mesh-bound evidence.
    def test_matched_rows_capture_and_detached_inputs(self):  #: Check actual arithmetic and ordering against independent toy expectations.
        coarse,fine=fixture(),fixture(4,.25,.1);before=copy.deepcopy([fine,coarse]);r=compare_meshes([fine,coarse]);self.assertEqual(r['changes'][0]['relative_error_ratio'],.5);self.assertEqual(r['changes'][0]['capture_change']['Set'],0.);self.assertIsNone(r['changes'][0]['capture_change']['projection']);self.assertEqual([fine,coarse],before);self.assertFalse(r['used_for_refinement']);self.assertFalse(r['certified_error_bound'])  #: Require exact ratios, missing-metric handling, input preservation and no production marking claim.

    def test_physics_order_and_actual_mesh_guards(self):  #: Refuse nominal mesh changes that alter the physical case or do not increase actual cells.
        for key,value in [('source',dict(contrast=20.,split=.37)),('order',3),('maxh_m',.4),('elements',2)]:  #: Exercise changes to material, approximation and both requested/actual mesh evidence.
            fine=fixture(4,.25,.1);fine[key]=value  #: Corrupt one independent case property at a time.
            with self.assertRaises(ValueError):compare_meshes([fixture(),fine])  #: Reject mismatched cases before emitting a study.

    def test_geometry_array_and_integral_guards(self):  #: Refuse corrupted mesh identity, same-cell errors and integration evidence.
        for mutation in [lambda r:r['mesh']['cells'][1].update(id=0),lambda r:r['mesh']['cells'][0].update(vertices=[0,1,2,9]),lambda r:r['local_reference_levels'][0]['integrations'][0].update(cell_error_squared_J=[1.]),lambda r:r['local_reference_levels'][1]['integrations'][1].update(total_error_squared_J=7.),lambda r:r['local_reference_levels'][1].update(cell_quadrature_l1_relative_change=.03)]:  #: Keep deliberate corruption cases separate from real numerical qualification.
            r=fixture();mutation(r)  #: Detach and damage only the intended synthetic record.
            with self.assertRaises(ValueError):summarize_case(r)  #: Refuse duplicate IDs, invalid connectivity, misaligned arrays, inconsistent sums and unresolved quadrature.

    def test_undefined_reference_and_empty_study(self):  #: Reject comparisons without a resolved physical-error denominator or distinct actual meshes.
        for cases in [[],[fixture()],[fixture(),fixture()], [fixture(),fixture(4,.25,0.)]]:  #: Cover empty, singleton, duplicate and zero-error records explicitly.
            with self.assertRaises(ValueError):compare_meshes(cases)  #: Keep undefined ratios out of finite saved evidence.


if __name__=='__main__':unittest.main()  #: Expose reproducible arithmetic/validation tests without presenting fixtures as FEM output.
