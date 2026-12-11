"""Independent physical closure, exact source binding, scaling and actual native-field checks."""
import copy,math,unittest  #: Preserve detached inputs and test physical scaling/norm identities.
from importlib.util import find_spec  #: Label optional SciPy/native execution explicitly in non-native discovery.
from tools.rectangular_loop import solve_source,fit_frame,audit_current,cubature  #: Exercise the exact delivered finite-return source and checked magnetic adapter.


class InputTests(unittest.TestCase):  #: Keep bounded source and cubature preflight available without native dependencies.
    def test_invalid_and_open_source(self):  #: Refuse unsupported resources and an open terminal source before any magnetic solve.
        for kw in (dict(n=True),dict(n=8),dict(sigma=0),dict(thickness=-1)):  #: Cover ambiguous mesh controls and nonphysical material/dimension inputs.
            with self.assertRaises(ValueError):solve_source(**kw)  #: Require deterministic preflight failure without a partial source result.
        with self.assertRaises(ValueError):fit_frame({'format':'magnetics-studio.dc-conduction/1'})  #: Never promote the S019 open-conductor format into a closed magnetic source.
        with self.assertRaises(ValueError):cubature({},2)  #: Enforce the independent cubature work budget before numerical imports.


@unittest.skipUnless(find_spec('scipy'),'Optional SciPy conduction/current projection')  #: Disclose optional physical numerical execution in the reference-profile environment.
class ReturnTests(unittest.TestCase):  #: Verify complete finite current loops rather than display envelopes or ideal sheets.
    def test_independent_closure_and_complete_binding(self):  #: Check volume, current closure, moment and exact copper ownership in a real solved source.
        source=solve_source();before=copy.deepcopy(source);frame=fit_frame(source);self.assertEqual(source,before);self.assertLess(source['closure_audit']['relative_max_defect'],1e-10)  #: Require a detached transfer and independently evaluated normal-current conservation.
        self.assertAlmostEqual(source['mesh']['volume_m3']/(12*.01**2*.002),1,places=11);self.assertEqual(sorted(t for t in frame['mesh']['copper_source_cell'] if t>=0),list(range(288)))  #: Compare complete physical copper volume and one-to-one tetrahedral coverage against independent geometry/counts.
        integrals=source['source_integrals'];self.assertLess(math.sqrt(sum(v*v for v in integrals['volume_integral_J_A_m']))/(abs(source['terminal_current_into_conductor_A']['high'])*.01),1e-10);self.assertGreater(integrals['magnetic_moment_A_m2'][2],0)  #: Require zero integrated vector current and correctly signed magnetic moment for the explicit complete return.
    def test_corrupt_source_rejected(self):  #: Reject altered current and moved seam/geometry transactionally.
        source=solve_source(n=1);bad=copy.deepcopy(source);bad['conservative_current']['current_density_at_cell_centroid_A_m2'][0][0]+=1e5  #: Deliberately inject a real constitutive current inconsistency into one cell.
        with self.assertRaises(ValueError):fit_frame(bad)  #: Reject a current whose actual RT0 traces fail conservation before native assembly.
        bad=copy.deepcopy(source);bad['terminal_current_into_conductor_A']['high']=float('nan')  #: Inject a nonfinite normalization that must never bypass a comparison through NaN semantics.
        with self.assertRaises(ValueError):fit_frame(bad)  #: Refuse nonfinite physical source current before native imports or assembly.
        bad=copy.deepcopy(source);bad['mesh']['nodes_m'][bad['conservative_current']['periodic_closure']['node_pairs'][0][0]]=(9.,9.,9.)  #: Break exact cut coincidence rather than hiding the physical gap with a nearest-neighbor mapping.
        with self.assertRaises(ValueError):fit_frame(bad)  #: Refuse a changed physical seam without modifying the caller source.
    def test_signed_drive_and_independent_cubature(self):  #: Check actual signed field/source scaling and independent quadrature normalization.
        a=solve_source(n=1);b=solve_source(n=1,voltage=-.002);qa=cubature(a,5);qb=cubature(b,5);self.assertAlmostEqual(qa['weights_sum'],1,places=13)  #: Solve both physical voltage drives and integrate their full closed RT0 sources independently.
        self.assertAlmostEqual(b['terminal_current_into_conductor_A']['high']/a['terminal_current_into_conductor_A']['high'],-2,places=10);self.assertAlmostEqual(b['joule_power_W']/a['joule_power_W'],4,places=10)  #: Require signed current and positive Joule-power scaling under voltage reversal.
        for x,y in zip(qa['B_T'],qb['B_T']):self.assertLess(math.dist(y,[-2*v for v in x])/math.sqrt(sum(v*v for v in x)),1e-10)  #: Verify every independently integrated vector field reverses and doubles with the source.
        zero=solve_source(n=1,voltage=0.);self.assertEqual(cubature(zero,3)['B_T'],[[0.,0.,0.]]*3)  #: Verify a genuinely solved zero-current mode produces exactly zero independently integrated field.
    @unittest.skipUnless(find_spec('ngsolve'),'Optional native mixed magnetic solver')  #: Keep native execution separate from the SciPy-only regression profile.
    def test_actual_native_source_gradient_and_energy(self):  #: Exercise actual order-zero and order-two magnetic solves on a finite-return current.
        from engine.loop_native import solve_native_transfer  #: Import the existing application native transfer only for this explicit compiled test.
        frame=fit_frame(solve_source(n=1));before=copy.deepcopy(frame)  #: Bind a complete genuinely solved copper current to a bounded physical air mesh.
        for order in (0,2):  #: Run two real native spaces without changing the source, domain or production resource limits.
            result=solve_native_transfer(frame,order);self.assertGreater(result['energy_J'],0);self.assertLess(result['source_gradient_compatibility'],1e-9);self.assertLess(result['relative_energy_identity_error'],1e-8);self.assertLess(result['relative_residual'],1e-8)  #: Require nonzero physical field energy, compatible source gradients, independent energy work and true sparse residual checks.
        self.assertEqual(frame,before)  #: Ensure both native solves retain the exact caller current and physical geometry.


if __name__=='__main__':unittest.main()  #: Support normal unittest discovery and direct focused numerical qualification.
