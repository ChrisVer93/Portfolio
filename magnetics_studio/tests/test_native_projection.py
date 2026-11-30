"""Optional real native mass projection, consistency and accepted-field preservation."""
import copy,json,unittest  #: Keep real physical projects separate from explicitly injected diagnostic budgets.
from pathlib import Path  #: Locate the exact unchanged spatial source fixture.
from unittest.mock import patch  #: Exercise only the recovery-factorisation budget without modifying physical controls.
from engine.backend_process import backend_status  #: Skip unavailable compiled methods explicitly in reference-only discovery.
ROOT=Path(__file__).resolve().parents[1]  #: Bind every numerical test to this delivered checkout.


@unittest.skipUnless(backend_status()['ngsolve'],'Pinned native FEM unavailable')  #: Missing native execution is a skip rather than credited numerical evidence.
class NativeProjectionTests(unittest.TestCase):  #: Test the actual production weighted projection and complete-result preservation.
    def test_weighted_jump_metric_and_best_fit(self):  #: Verify nontrivial metric minimisation across a fitted material interface.
        import ngsolve as ng  #: Execute the pinned compiled assembly, interpolation and integration library.
        from netgen.occ import Box,Pnt,Glue,OCCGeometry  #: Fit both material subdomains exactly on a conforming tetrahedral mesh.
        from engine.native_recovery import matched_recovery  #: Exercise production interpolation plus its new bounded projection.
        left=Box(Pnt(0,0,0),Pnt(.5,1,1));right=Box(Pnt(.5,0,0),Pnt(1,1,1));left.mat('left');right.mat('right');mesh=ng.Mesh(OCCGeometry(Glue([left,right])).GenerateMesh(maxh=.4));nu=mesh.MaterialCF({'left':1,'right':4})  #: Declare a scalar reluctivity jump without smoothing material traces.
        field=ng.CoefficientFunction((ng.sin(3*ng.y),ng.cos(2*ng.x),ng.z*ng.z));legacy=ng.GridFunction(ng.HCurl(mesh,order=0));legacy.Set(field);energy=.5*ng.Integrate(field*field/nu,mesh,order=10)  #: Use a nonrepresentable smooth vector so the best-fit comparison is substantive rather than roundoff only.
        for order in (2,3):  #: Require consistent metric assembly at both supported higher orders.
            q=matched_recovery(ng,mesh,nu,field,energy,order,legacy,0.);p=q['projection'];self.assertEqual(p['status'],'computed');self.assertLess(p['relative_indicator'],q['relative_indicator']);self.assertLess(p['algebraic_relative_residual'],1e-10);self.assertLess(p['pythagorean_relative_defect'],1e-10)  #: Confirm a real metric improvement and independent mass-equation/Pythagorean consistency without physical-error claims.
            self.assertFalse(p['equilibrated']);self.assertFalse(p['used_for_refinement']);self.assertFalse(p['calibrated_error_bound']);self.assertEqual(len(p['weighted_mismatch_J']),mesh.ne)  #: Preserve exact physical scope and full per-cell coverage.

    def test_projection_budget_retains_every_original_result_byte(self):  #: A projection-only resource limit must leave all accepted physical and S009 outputs intact.
        from engine.ngsolve_backend import solve_native  #: Run actual geometry, magnetic field, unit-current matrix and recovery paths.
        p=json.loads((ROOT/'sample_results/local_field_s005/results.json').read_text())['rows'][0]['project'];before=copy.deepcopy(p);options=dict(maxh_m=.3,max_passes=1,hcurl_order=3);a=solve_native(p,options,True)  #: Solve the original independent ideal-sheet air fixture with the unchanged one-pass restriction.
        with patch('engine.native_projection.MAX_PROJECTION_DOFS',1):b=solve_native(p,options,True)  #: Inject a deliberately tiny diagnostic-only cap before sparse mass allocation.
        self.assertEqual(a['native_recovery']['projection']['status'],'computed');q=b['native_recovery']['projection'];self.assertEqual(q['status'],'dof_budget_limit');self.assertIsNone(q['relative_indicator']);self.assertIsNone(q['weighted_mismatch_J'])  #: Omitted projection must be unavailable rather than a false zero or order downgrade.
        for r in (a,b):r['stats'].pop('seconds');r['native_recovery'].pop('projection')  #: Exclude only nondeterministic time and the intentionally different new diagnostic.
        self.assertEqual(a,b);self.assertEqual(p,before)  #: Require exact complete remaining field/mesh/source/material/matrix/probe/history/interpolation identity and detached inputs.

    def test_zero_current_has_undefined_projection_ratio(self):  #: Keep zero physical excitation distinct from a normalized accuracy assertion.
        from engine.ngsolve_backend import solve_native  #: Solve a genuine unexcited operating point while retaining a real unit-excitation matrix.
        p=json.loads((ROOT/'sample_results/local_field_s005/results.json').read_text())['rows'][0]['project'];p['windings'][0]['current']=0;r=solve_native(p,dict(maxh_m=.3,max_passes=1,hcurl_order=3),True);q=r['native_recovery']['projection']  #: Exercise the complete production zero-field projection rather than a fabricated array.
        self.assertEqual(q['status'],'computed');self.assertIsNone(q['relative_indicator']);self.assertEqual(q['total_weighted_mismatch_J'],0);self.assertEqual(q['algebraic_relative_residual'],0);self.assertGreater(r['inductance_H'][0][0],0)  #: Preserve valid inductance and explicit undefined normalization with exact zero mismatch.


if __name__=='__main__':unittest.main()  #: Support a reproducible focused compiled-native qualification run.
