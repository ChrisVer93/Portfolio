"""Actual optional native source-aware curl/facet residual and budget qualification."""
import copy,json,math,unittest  #: Compare complete physical output and independent exact integral identities.
from pathlib import Path  #: Resolve the unchanged physical source fixture.
from unittest.mock import patch  #: Inject only a diagnostic storage cap for transactional result preservation.
from engine.backend_process import backend_status  #: Missing native execution is explicitly skipped in the reference profile.
ROOT=Path(__file__).resolve().parents[1]  #: Bind fixtures and numerical methods to the delivered source.


@unittest.skipUnless(backend_status()['ngsolve'],'Pinned native FEM unavailable')  #: Never count a missing compiled test as executed physics.
class NativeResidualTests(unittest.TestCase):  #: Qualify actual differentiation, face/source cancellation and retained outputs.
    def test_exact_curl_gauge_and_no_outer_jump(self):  #: Verify nonzero volume residual and explicit gauge sign against independent cell geometry.
        import ngsolve as ng  #: Execute the real pinned gradient and trace integration engine.
        from netgen.occ import Box,Pnt,OCCGeometry  #: Generate a real conforming affine tetrahedral unit cube.
        from engine.native_residual import source_residual  #: Exercise the exact production diagnostic.
        mesh=ng.Mesh(OCCGeometry(Box(Pnt(0,0,0),Pnt(1,1,1))).GenerateMesh(maxh=.4));nodes=[tuple(v.point) for v in mesh.vertices];exact=0  #: Keep independent SI geometry outside the diagnostic's own size field.
        for el in mesh.Elements():  #: Compute actual tetrahedral volumes and maximum edge lengths independently.
            points=[nodes[v.nr] for v in el.vertices];a,b,c=[[points[j][k]-points[0][k] for k in range(3)] for j in (1,2,3)];det=a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]);exact+=abs(det)/6*max(math.dist(x,y)**2 for i,x in enumerate(points) for y in points[i+1:])  #: Integrate hK² times the exact unit curl norm using only vertex geometry and the determinant formula.
        zero=ng.CoefficientFunction((0,0,0));one=ng.CoefficientFunction(1)  #: Declare exact material and zero gauge/potential data.
        for order in (2,3):  #: Exercise both actual higher-order discontinuous spaces and integration conventions.
            q=source_residual(ng,mesh,one,ng.CoefficientFunction((0,0,ng.x)),zero,0,1,order);self.assertAlmostEqual(q['total_volume_weighted_J'],exact,places=11);self.assertLess(q['unweighted_internal_jump_A2'],1e-23)  #: Require correct curl orientation/magnitude and no artificial outer-boundary jump for a continuous field.
            q=source_residual(ng,mesh,one,zero,ng.CoefficientFunction((1,0,0)),2,1,order);self.assertAlmostEqual(q['total_volume_weighted_J'],4*exact,places=11);self.assertFalse(q['used_for_refinement']);self.assertFalse(q['calibrated_error_bound'])  #: Check the explicit numerical gauge contribution independently without calling the residual a physical error bound.

    def test_source_jump_cancellation_and_normal_trace(self):  #: Distinguish impressed sheet jumps from a spurious source-free H-continuity condition.
        import ngsolve as ng  #: Execute real discontinuous field reconstruction and paired facet quadrature.
        from netgen.occ import Box,Pnt,Glue,OCCGeometry  #: Fit the source/material interface at x=0.5 exactly.
        from engine.native_residual import source_residual  #: Use the production H-minus-T residual algorithm.
        left=Box(Pnt(0,0,0),Pnt(.5,1,1));right=Box(Pnt(.5,0,0),Pnt(1,1,1));left.mat('left');right.mat('right');mesh=ng.Mesh(OCCGeometry(Glue([left,right])).GenerateMesh(maxh=.4));nu=mesh.MaterialCF({'left':1,'right':4});h=mesh.MaterialCF({'left':ng.CoefficientFunction((0,0,1)),'right':ng.CoefficientFunction((0,0,0))});zero=ng.CoefficientFunction((0,0,0))  #: Declare a unit tangential H jump and the equal impressed T jump over a known one-square-metre internal face.
        for order in (2,3):  #: Require both supported residual spaces to retain the same physical interface semantics.
            wrong=source_residual(ng,mesh,nu,h,zero,0,1,order);right=source_residual(ng,mesh,nu,h-h,zero,0,1,order);normal=source_residual(ng,mesh,nu,ng.CoefficientFunction((nu,0,0)),zero,0,1,order)  #: Compare omitted-source H with correct H-minus-T and a permissible normal-H jump at constant normal B.
            self.assertAlmostEqual(wrong['unweighted_internal_jump_A2'],1,places=11);self.assertEqual(right['total_weighted_J'],0);self.assertLess(normal['relative_indicator'],1e-12)  #: Verify exact once-only face counting, source cancellation and normal-trace preservation, including exclusion of exterior faces.

    def test_real_solve_budget_and_zero_current(self):  #: A residual-only cap must preserve all original physical/recovery outputs and undefined zero-energy normalization.
        from engine.ngsolve_backend import solve_native  #: Run the actual application geometry, field and full unit-current matrix.
        p=json.loads((ROOT/'sample_results/local_field_s005/results.json').read_text())['rows'][0]['project'];before=copy.deepcopy(p);options=dict(maxh_m=.3,max_passes=1,hcurl_order=3);a=solve_native(p,options,True)  #: Solve the same independent ideal-sheet project without changing physical options.
        with patch('engine.native_residual.MAX_RESIDUAL_DOFS',1):b=solve_native(p,options,True)  #: Exercise pre-allocation diagnostic omission without relaxing the physical solve or recovery budgets.
        self.assertEqual(a['native_residual']['status'],'computed');self.assertEqual(b['native_residual']['status'],'dof_budget_limit');self.assertIsNone(b['native_residual']['relative_indicator'])  #: Omitted residuals must be explicit unavailable diagnostics, never false zeros.
        for r in (a,b):r.pop('native_residual');r['stats'].pop('seconds')  #: Exclude only the deliberately different new diagnostic and elapsed time.
        self.assertEqual(a,b);self.assertEqual(p,before)  #: Require complete remaining field/matrix/mesh/source/material/probe/history/S009/S010 byte-equivalent values and detached input preservation.
        p['windings'][0]['current']=0;r=solve_native(p,options,True);self.assertEqual(r['native_residual']['total_weighted_J'],0);self.assertIsNone(r['native_residual']['relative_indicator']);self.assertGreater(r['inductance_H'][0][0],0)  #: Execute a genuine zero-current solve with valid unit inductance and no invented normalized accuracy percentage.


if __name__=='__main__':unittest.main()  #: Support reproducible focused qualification in an explicitly native environment.
