"""Portable cell polynomial checks, independent of native FEM availability."""
import math,unittest  #: Compare genuine vector interpolation and explicit malformed/nonpolynomial rejection.
from engine.cell_polynomial import capture,evaluate,indices  #: Exercise actual production capture/reconstruction without a native dependency.


class CellPolynomialTests(unittest.TestCase):  #: Verify every polynomial monomial and affine cell geometry, not a duplicated implementation.
    def test_all_monomials_and_vertex_orders(self):  #: Recover the complete degree2/3 polynomial space on translated anisotropic tetrahedra.
        nodes=[[.1,.3,.8],[1.7,.4,.7],[.2,2.1,.9],[.3,.2,3.2]]  #: Avoid unit-axis symmetry hiding vertex-coordinate errors.
        for degree in (2,3):  #: Cover both qualified native approximation orders.
            for cell in ([0,1,2,3],[3,1,0,2]):  #: Preserve reconstruction under a different local tetrahedron vertex ordering.
                for a in range(degree+1):  #: Test every total-degree monomial in physical SI coordinates.
                    for b in range(degree-a+1):  #: Retain all mixed x/y terms, not just diagonal quadratic examples.
                        for c in range(degree-a-b+1):  #: Include every permitted z exponent through the selected order.
                            sample=lambda p:[p[0]**a*p[1]**b*p[2]**c,2*p[0]**a*p[1]**b*p[2]**c,-.7*p[0]**a*p[1]**b*p[2]**c]  #: Use signed and unequal vector components to expose magnitude-only interpolation.
                            q=capture(degree,[cell],nodes,sample);bary=[.03,.19,.31,.47];point=[sum(nodes[v][k]*bary[j] for j,v in enumerate(cell)) for k in range(3)]  #: Fit interior points and evaluate at an independent point outside the fitting sub-tetrahedron.
                            for got,want in zip(evaluate(degree,q['values_T'][0],bary),sample(point)):self.assertAlmostEqual(got,want,places=10)  #: Compare full physical vectors against the independently defined analytic field.
                            self.assertLess(q['maximum_checked_relative_error'],1e-10)  #: Require the production independent checks to agree to roundoff for representable fields.

    def test_nonpolynomial_and_nonfinite_rejected(self):  #: Do not mislabel unsupported fields or missing data as an exact polynomial export.
        nodes=[[0,0,0],[1,0,0],[0,1,0],[0,0,1]]  #: Use a simple cell for explicit invalid-field injection.
        for fn in (lambda p:[math.sin(7*p[0]),1,0],lambda p:[float('nan'),0,1]):  #: Include a finite nonpolynomial field and a nonfinite native vector.
            with self.assertRaises(ValueError):capture(2,[[0,1,2,3]],nodes,fn)  #: Require failure before a result could be accepted or displayed.
        for degree in (True,1,2.0,4):  #: Bound both data format and degree types explicitly.
            with self.assertRaises(ValueError):indices(degree)  #: Reject ambiguous or unsupported portable polynomial definitions.


from engine.backend_process import backend_status  #: Detect the actual pinned native FEM environment without importing compiled libraries into pure tests.

@unittest.skipUnless(backend_status()['ngsolve'],'Pinned native FEM unavailable')  #: Keep missing compiled execution explicit in reference regression profiles.
class NativeCellPolynomialTests(unittest.TestCase):  #: Compare portable reconstruction with actual independently requested native point evaluations.
    def test_real_native_interior_vectors(self):  #: Run a genuine higher-order field and test saved-data reconstruction away from its fitting nodes.
        import json,numpy as np  #: Use the native environment's independent dense coordinate inversion for point-location checks.
        from pathlib import Path  #: Resolve the exact original sheet-source verification fixture.
        from engine.ngsolve_backend import solve_native  #: Execute real geometry, assembly and higher-order native fields.
        root=Path(__file__).resolve().parents[1];p=json.loads((root/'sample_results/local_field_s005/results.json').read_text())['rows'][0]['project'];points=[[.53,.52,.54],[.13,.24,.36],[.83,.74,.66],[.5,.5,.5]]  #: Keep source/units unchanged and probe both near-source and distant exterior points.
        r=solve_native(p,dict(maxh_m=.2,max_passes=1,hcurl_order=3,probes_m=points),True);q=r['fields']['cell_B_polynomial'];nodes=np.asarray(r['mesh']['nodes']);cells=np.asarray(r['mesh']['elements']);vertices=nodes[cells];inverse=np.linalg.inv((vertices[:,1:]-vertices[:,0,None]).transpose(0,2,1))  #: Solve real production fields and form an independent affine map for every saved tetrahedron.
        for probe in r['probes']:  #: Compare independent native direct evaluations with the portable saved-data representation.
            w=np.einsum('nij,nj->ni',inverse,np.asarray(probe['point_m'])-vertices[:,0]);bary=np.column_stack((1-w.sum(axis=1),w));found=np.flatnonzero(np.min(bary,axis=1)>=-1e-10);self.assertTrue(len(found)>0);i=probe['element_index'];self.assertGreaterEqual(float(np.min(bary[i])),-1e-7)  #: Locate the actual physical point using dense geometry independently of the viewer implementation.
            got=evaluate(q['degree'],q['values_T'][i],bary[i]);self.assertLess(math.dist(got,probe['B_T'])/max(math.dist(probe['B_T'],[0,0,0]),1e-30),1e-10)  #: Require full-vector agreement at requested points outside the fitting lattice.
        self.assertLess(q['maximum_checked_relative_error'],2e-8);self.assertEqual(len(q['values_T']),len(cells));self.assertLess(r['stats']['energy_consistency'],1e-5);self.assertLess(r['stats']['reciprocity'],1e-7)  #: Keep actual local reconstruction, complete-cell coverage and original physical matrix/energy guards separate.


if __name__=='__main__':unittest.main()  #: Expose focused reproducible pure-source qualification.
