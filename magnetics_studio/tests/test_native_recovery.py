"""Actual compatible recovery and bounded omission; optional native execution."""
import copy,json,math,unittest  #: Keep exact physical projects, native diagnostics and explicit optional outcomes separate.
from pathlib import Path  #: Resolve delivered historical source fixtures without rewriting them.
from unittest.mock import patch  #: Inject a deliberately small recovery-only budget to exercise actual bounded omission.
from engine.backend_process import backend_status  #: Detect supported native libraries without importing them into reference-only discovery.
ROOT=Path(__file__).resolve().parents[1]  #: Bind every model and source under test to this checkout.


@unittest.skipUnless(backend_status()['ngsolve'],'Pinned native FEM unavailable')  #: Missing compiled recovery tests are skipped, never credited as executed numerics.
class NativeRecoveryTests(unittest.TestCase):  #: Verify real interpolation, discontinuous material traces and physical-field preservation.
    def test_exact_smooth_field_and_normal_jump(self):  #: A compatible representable field must not inherit spurious lowest-order representation mismatch.
        import ngsolve as ng  #: Execute the real pinned interpolation/integration library in an explicitly native test.
        from netgen.occ import Box,Pnt,Glue,OCCGeometry  #: Construct a fitted two-material unit cube with an exact planar interface.
        from engine.native_recovery import matched_recovery  #: Test the actual production diagnostic, not a parallel implementation.
        left=Box(Pnt(0,0,0),Pnt(.5,1,1));right=Box(Pnt(.5,0,0),Pnt(1,1,1));left.mat('left');right.mat('right');mesh=ng.Mesh(OCCGeometry(Glue([left,right])).GenerateMesh(maxh=.3))  #: Preserve discontinuous material identities on a real conforming tetrahedral mesh.
        for field,nu in [(ng.CoefficientFunction((ng.x,ng.y,-2*ng.z)),ng.CoefficientFunction(1)),(ng.CoefficientFunction((mesh.MaterialCF({'left':1,'right':4}),0,0)),mesh.MaterialCF({'left':1,'right':4}))]:  #: Cover a curl-free/divergence-free smooth vector and a physical normal-H jump with constant normal B.
            legacy=ng.GridFunction(ng.HCurl(mesh,order=0));legacy.Set(field);energy=.5*ng.Integrate(field*field/nu,mesh,order=8)  #: Form actual legacy interpolation and a consistent positive manufactured-field normalization.
            for order in (2,3):  #: Exercise both supported higher-order compatible spaces including required gradient modes.
                q=matched_recovery(ng,mesh,nu,field,energy,order,legacy,0.);self.assertEqual(q['status'],'computed');self.assertLess(q['relative_indicator'],1e-11);self.assertFalse(q['used_for_refinement']);self.assertEqual(q['integration_order'],2*(order+1))  #: Require actual representability to roundoff and explicit separation from refinement control.
                self.assertAlmostEqual(sum(q['weighted_mismatch_J']),q['total_weighted_mismatch_J']);self.assertEqual(len(q['weighted_mismatch_J']),mesh.ne)  #: Bind reported integrals to complete actual cell coverage.

    def test_real_field_and_budget_omission_preserve_solution(self):  #: A recovery-only resource limit must preserve the accepted solved field and original history.
        from engine.ngsolve_backend import solve_native  #: Execute real source geometry, field/matrix assembly and production postprocessing.
        p=json.loads((ROOT/'sample_results/local_field_s005/results.json').read_text())['rows'][0]['project'];before=copy.deepcopy(p);options=dict(maxh_m=.2,max_passes=1,hcurl_order=3);a=solve_native(p,options,True)  #: Solve the actual original ideal-sheet air project with full unit-current matrix.
        with patch('engine.native_recovery.MAX_RECOVERY_DOFS',1):b=solve_native(p,options,True)  #: Exercise the real pre-allocation budget branch through the production solve without changing numerical field controls.
        self.assertEqual(a['native_recovery']['status'],'computed');self.assertEqual(b['native_recovery']['status'],'dof_budget_limit');self.assertIsNone(b['native_recovery']['relative_indicator']);self.assertIsNone(b['native_recovery']['weighted_mismatch_J'])  #: Report omitted recovery as unavailable rather than a false zero or a downgraded result.
        for r in (a,b):r.pop('native_recovery');r['stats'].pop('seconds')  #: Exclude only the deliberately different diagnostic and nondeterministic elapsed time.
        self.assertEqual(a,b);self.assertEqual(p,before)  #: Require complete remaining mesh/field/probe/matrix/physical-history/source identity, not a selected scalar match.


    def test_unexcited_normalization_is_undefined(self):  #: Distinguish an exactly zero recovery mismatch from an undefined energy-normalized quotient.
        from engine.ngsolve_backend import solve_native  #: Execute the actual zero-current physical source rather than a fabricated result.
        p=json.loads((ROOT/'sample_results/local_field_s005/results.json').read_text())['rows'][0]['project'];p['windings'][0]['current']=0;r=solve_native(p,dict(maxh_m=.3,max_passes=1,hcurl_order=3),True);q=r['native_recovery']  #: Preserve real unit-matrix extraction while setting only the operating-point excitation to zero.
        self.assertEqual(r['stats']['energy_J'],0);self.assertGreater(r['inductance_H'][0][0],0);self.assertEqual(q['status'],'computed');self.assertIsNone(q['relative_indicator']);self.assertIsNone(q['comparison_order0_relative_indicator']);self.assertEqual(q['total_weighted_mismatch_J'],0)  #: Require genuine zero-field diagnostics and a valid matrix without inventing a normalized zero-energy accuracy value.


if __name__=='__main__':unittest.main()  #: Support reproducible focused native qualification.
