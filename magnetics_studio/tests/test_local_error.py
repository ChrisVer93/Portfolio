"""Offline subset accounting and optional actual local-reference field qualification."""
import math,unittest  #: Check numerical subset invariants, spectral sensitivity and actual native same-cell comparisons.
from tools.local_error_metrics import select_bulk,spectral_enclosure,compare_selection  #: Keep pure comparison logic testable without optional compiled dependencies.
from engine.backend_process import backend_status  #: Record absent native execution as a skip rather than physical qualification.


class LocalMetricTests(unittest.TestCase):  #: Validate independent reference arithmetic and stable offline subset semantics.
    def test_bulk_threshold_ties_and_input_preservation(self):  #: Exercise deterministic index ties, genuine metric fractions and zero-metric behavior.
        values=[4.,4.,1.,1.];self.assertEqual(select_bulk(values,.5),[0,1]);self.assertEqual(values,[4.,4.,1.,1.]);self.assertEqual(select_bulk([0.,0.]),[]);self.assertEqual(select_bulk(values,1),[0,1,2,3])  #: Require complete threshold accounting without mutating saved result arrays.
        for values,theta in [([-1.],.5),([float('nan')],.5),([1.],0),([1.],True)]:  #: Enumerate malformed metrics and control values that must not become a comparison.
            with self.assertRaises(ValueError):select_bulk(values,theta)  #: Fail closed on undefined or physically negative metric inputs.

    def test_spectral_triangle_inequality(self):  #: Verify explicit squared-norm endpoints independently of FEM quadrature.
        r=spectral_enclosure(9.,1.);self.assertEqual(r['lower'],4.);self.assertEqual(r['upper'],16.);self.assertEqual(spectral_enclosure(.25,1.)['lower'],0.)  #: Apply ||eN||±||tail|| with a mathematically zero lower endpoint when the omission norm dominates.
        with self.assertRaises(ValueError):spectral_enclosure(-1.,1.)  #: Reject corrupt negative integrals rather than clipping physical errors into zero.

    def test_selection_capture_and_alignment(self):  #: Check a diagnostic subset against a separately ordered synthetic reference error map.
        truth=dict(error_squared_lower_J=10.,error_squared_upper_J=10.);r=compare_selection([4.,1.,1.],[1.,4.,5.],truth,0.);self.assertEqual(r['selected_indices'],[0]);self.assertAlmostEqual(r['truncated_error_fraction'],.1);self.assertAlmostEqual(r['equal_count_truncated_reference_fraction'],.5);self.assertFalse(r['used_for_refinement']);self.assertFalse(r['certified_local_bound'])  #: Distinguish actual diagnostic capture from equal-count reference ranking and preserve the offline-only scope.
        with self.assertRaises(ValueError):compare_selection([1.],[1.,2.],truth,0.)  #: Refuse cell-map misalignment instead of comparing unrelated mesh entries.


@unittest.skipUnless(backend_status()['ngsolve'],'Pinned native FEM unavailable')  #: Native absence remains an explicit optional skip in reference-only profiles.
class LocalNativeTests(unittest.TestCase):  #: Exercise actual native reference evaluation and FEM/local-error integration.
    def test_actual_cell_errors_and_selection(self):  #: Solve the declared fitted high-contrast case and compare complete real cell arrays at two spectral/integration resolutions.
        from tools.benchmark_local_current import run_case  #: Use the delivered source-only numerical benchmark, not a separate mock solver.
        r=run_case(2,.4,2000.);coarse,fine=r['local_reference_levels'];self.assertLess(fine['tail_norm_squared_upper_J'],coarse['tail_norm_squared_upper_J']);self.assertLess(fine['cell_quadrature_l1_relative_change'],.02);self.assertEqual(len(r['mesh']['cells']),r['elements'])  #: Require actual tightened omission sensitivity, checked quadrature and mesh-bound identity.
        for level in r['local_reference_levels']:self.assertLessEqual(level['global_spectral_interval']['lower'],r['truth']['error_squared_mid_J']);self.assertGreaterEqual(level['global_spectral_interval']['upper'],r['truth']['error_squared_mid_J'])  #: Cross-check independently known global error without treating local numerical integration as certified interval arithmetic.
        for name,row in r['comparisons'].items():self.assertIsNotNone(row);self.assertGreaterEqual(row['selected_metric_fraction'],.5);self.assertLessEqual(row['spectral_capture_lower'],row['spectral_capture_upper']);self.assertFalse(row['used_for_refinement']);self.assertEqual(len(r['metric_cell_values_J'][name]),r['elements'])  #: Preserve exact same-cell diagnostic/selection alignment and offline-only behavior.

    def test_native_reference_against_independent_hyperbolic_values(self):  #: Verify analytical derivatives, signs, material routing and units at real mapped native points independently of cell integration.
        import ngsolve as ng  #: Use actual native coefficient-function evaluation rather than a replacement field renderer.
        from netgen.occ import Box,Pnt,Glue,OCCGeometry  #: Fit the exact two-material reference interface before evaluating real mapped points.
        from tools.benchmark_local_current import reference_field  #: Check the delivered balanced native Fourier field construction.
        from tools.layered_current_reference import mode_data  #: Obtain independently tested mode coefficients while evaluating their point formula separately.
        left=Box(Pnt(0,0,0),Pnt(1,.37,1));right=Box(Pnt(0,.37,0),Pnt(1,1,1));left.mat('left');right.mat('right');mesh=ng.Mesh(OCCGeometry(Glue([left,right])).GenerateMesh(maxh=.5));target=reference_field(ng,mesh,20.,.37,1.,1.,1.,127)  #: Evaluate a real fitted-domain reference at unit SI current/length/reluctivity.
        for y,z in [(.21,.29),(.65,.71),(.37-1e-4,.43),(.37+1e-4,.43)]:  #: Check both sides and distinct one-sided near-interface values without assuming an ambiguous shared trace.
            by=[];bz=[]  #: Accumulate an independent scalar hyperbolic reference rather than reusing native expression helpers.
            for n in range(1,128,2):  #: Match the exact declared finite reference cutoff for a pointwise implementation comparison.
                k=n*math.pi;v=mode_data(k,20.,.37);length=.37 if y<.37 else .63;t=y if y<.37 else y-.37;a=0. if y<.37 else v['interface_value'];b=v['interface_value'] if y<.37 else 0.;c=v['left_particular'] if y<.37 else v['right_particular'];w=c+(a-c)*math.sinh(k*(length-t))/math.sinh(k*length)+(b-c)*math.sinh(k*t)/math.sinh(k*length);derivative=k*(-(a-c)*math.cosh(k*(length-t))+(b-c)*math.cosh(k*t))/math.sinh(k*length);by.append(4*w*math.cos(k*z));bz.append(-4*derivative*math.sin(k*z)/(n*math.pi))  #: Differentiate direct sinh/cosh endpoint formulas, independently of the stable exponential native construction.
            point=mesh(.51,y,z);region=mesh.MaterialCF({'left':1,'right':2});self.assertEqual(region(point),1 if y<.37 else 2)  #: Require the native point locator to select the intended one-sided material before crediting a field comparison.
            actual=target(point);self.assertAlmostEqual(actual[0],0.);self.assertAlmostEqual(actual[1],math.fsum(by),places=10);self.assertAlmostEqual(actual[2],math.fsum(bz),places=10)  #: Require true native field evaluation to reproduce the independent finite-series vector and physical curl signs.


if __name__=='__main__':unittest.main()  #: Expose reproducible pure and optional native local-reference qualification.
