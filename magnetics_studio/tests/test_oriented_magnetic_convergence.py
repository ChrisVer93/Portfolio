"""S032 exact quadrature, matched geometry, and genuine native-field checks."""
import copy,math,unittest  #: Detach deliberately invalid fixtures and compare analytic moments.
from importlib.util import find_spec  #: Distinguish optional native execution from reference-profile checks.
from tools.oriented_current import solve_oriented_source  #: Actually solve the mirrored finite-current fixture.
from tools.oriented_magnetic_frame import oriented_frame  #: Construct exact matched source-compatible physical domains.
from tools.oriented_magnetic_convergence import simplex_rule,parent_map,compare_polynomial  #: Test actual full-cell integration and geometric comparisons.
from tools.rectangular_refinement import solve_checked  #: Solve and bind genuine native HCurl fields.
from tools.loop_domain import fingerprint  #: Prove rejected operations do not alter caller data.
from engine.loop_adaptive import refine_frame  #: Exercise actual native conforming refinement.

class MagneticConvergenceTests(unittest.TestCase):  #: Separate independent quadrature and physical geometry proofs from compiled solve checks.
    @classmethod  #: Share one actual source fixture without substituting historical field arrays.
    def setUpClass(cls):  #: Construct immutable current and both nested physical domains.
        cls.source=solve_oriented_source(1,2,pattern='mirror');cls.a=oriented_frame(cls.source,[.04])[0];cls.b=oriented_frame(cls.source,[.04,.08])[0]  #: Obtain a genuine conservative current and exact common inner mesh.
    def test_positive_rule_analytic_moments(self):  #: Independently verify all four barycentric coordinate moments through each rule’s exact degree.
        for order in (4,5):  #: Exercise both comparison rules independently.
            points,weights=simplex_rule(order);self.assertTrue((weights>0).all());self.assertTrue((points>=0).all())  #: Require positive interior quadrature weights and coordinates.
            for i in range(4):  #: Check symmetry in each barycentric coordinate rather than only the Duffy leading coordinate.
                for k in range(2*order-2):  #: The Duffy u-Jacobian adds two degrees, so Gaussian order4/5 integrates total degree5/7 exactly.
                    self.assertAlmostEqual(float(weights@(points[:,i]**k)),6*math.factorial(k)/math.factorial(k+3),places=13)  #: Verify exact physical normalized polynomial moments independently.
            self.assertAlmostEqual(float(weights@(points[:,0]**2*points[:,1]*points[:,2]*points[:,3])),6*2/math.factorial(8),places=13)  #: Include a mixed fifth-degree moment within both exactness ranges.
        for bad in (True,3,6,4.0):  #: Reject insufficient degree or ambiguous quadrature controls.
            with self.assertRaises(ValueError):simplex_rule(bad)  #: Fail closed instead of silently changing integration order.
    def test_exact_p_and_domain_geometry(self):  #: Validate physical nested identity and actual cube coverage independently of field data.
        same,proof=parent_map(self.a,self.a,'p');self.assertEqual(same,list(range(len(self.a['mesh']['elements']))));self.assertEqual(proof['outside_cells'],0)  #: Require exactly matching complete physical owners.
        mapping,proof=parent_map(self.a,self.b,'domain');self.assertEqual(len(set(i for i in mapping if i>=0)),len(same));self.assertGreater(proof['outside_cells'],0);self.assertLess(proof['max_relative_parent_volume_error'],1e-9)  #: Retain every inner cell and account separately for exterior air.
    def test_reject_unmatched_geometry_and_source(self):  #: Challenge geometry/source mismatches even if data shape and old labels stay plausible.
        before=fingerprint((self.a,self.b));bad=copy.deepcopy(self.a);bad['source']['input']['n']=999  #: Alter an exact source receipt on a detached fixture.
        with self.assertRaises(ValueError):parent_map(self.a,bad,'p')  #: Reject changed source ownership before comparison.
        with self.assertRaises(ValueError):parent_map(self.a,self.b,'h')  #: Reject an enlarged domain disguised as h refinement.
        with self.assertRaises(ValueError):parent_map(self.a,self.b,'p')  #: Reject an enlarged domain disguised as p enrichment.
        with self.assertRaises(ValueError):parent_map(self.b,self.a,'domain')  #: Reject shrinking or inconsistent exterior extension.
        self.assertEqual(fingerprint((self.a,self.b)),before)  #: Require no mutation from any failed check.
    @unittest.skipUnless(find_spec('ngsolve'),'Optional genuine native magnetic convergence')  #: Leave unavailable compiled execution explicitly skipped.
    def test_native_p_full_polynomial_and_stale_binding(self):  #: Actually compare order0/order2 fields and verify full-cell energy.
        one=solve_checked(self.a,0);two=solve_checked(self.a,2);q=compare_polynomial(self.a,one,self.a,two,'p',4);r=compare_polynomial(self.a,one,self.a,two,'p',5)  #: Execute two native magnetic solves and independent quadrature rules on accepted complete coefficients.
        self.assertGreater(q['difference_energy_J'],0);self.assertEqual(q['outer_difference_energy_J'],0);self.assertLess(abs(q['difference_energy_J']/r['difference_energy_J']-1),1e-9);self.assertLess(q['relative_nested_identity_defect'],1e-5)  #: Require measured positive inner change, rule consistency and conditional discrete identity.
        with self.assertRaises(ValueError):compare_polynomial(self.a,two,self.a,one,'p')  #: Refuse decreasing polynomial order as enrichment.
        bad=copy.deepcopy(two);bad['energy_J']*=1.1  #: Deliberately corrupt an accepted field record.
        with self.assertRaises(ValueError):compare_polynomial(self.a,one,self.a,bad,'p')  #: Reject the stale accepted result before replay.
    @unittest.skipUnless(find_spec('ngsolve'),'Optional genuine native magnetic convergence')  #: Require real native execution for h and exterior field evidence.
    def test_native_h_and_domain_polynomial_comparison(self):  #: Prove exact h parent coverage and zero-extension exterior accounting with actual solves.
        one=solve_checked(self.a,0);fine,_=refine_frame(self.a,{self.a['mesh']['copper_source_cell'].index(-1)});two=solve_checked(fine,0);outer=solve_checked(self.b,0)  #: Refine an explicit air seed and solve both the refined and separately enlarged physical domains at fixed order.
        h=compare_polynomial(self.a,one,fine,two,'h');d=compare_polynomial(self.a,one,self.b,outer,'domain')  #: Compare full genuine native fields on conformingly refined and nested expanded meshes.
        self.assertGreater(h['geometry']['second_cells'],h['geometry']['first_cells']);self.assertEqual(h['outer_difference_energy_J'],0);self.assertLess(h['geometry']['max_relative_parent_volume_error'],1e-9);self.assertGreater(d['outer_difference_energy_J'],0);self.assertLess(d['relative_nested_identity_defect'],1e-5)  #: Keep h and exterior contributions distinct and verify actual nested discrete energy consistency.
        with self.assertRaises(ValueError):compare_polynomial(self.a,one,self.a,one,'p')  #: Reject equal order under the enrichment label.

if __name__=='__main__':unittest.main()  #: Support focused native CI and supervised reference discovery.
