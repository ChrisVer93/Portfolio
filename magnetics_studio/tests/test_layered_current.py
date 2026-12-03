"""Independent layered-reference checks and optional actual native transmission calibration."""
import math,unittest  #: Verify independent homogeneous limits, interface identities, spectral uncertainty and real native refinement.
from tools.layered_current_reference import energy_reference,mode_data  #: Import the standard-library reference without loading compiled solver libraries.
from tools.constant_current_reference import energy_reference as homogeneous_reference  #: Cross-check the no-contrast limit against the independently derived S012 square series.
from engine.backend_process import backend_status  #: Keep optional compiled execution explicit in reference-only test discovery.


class LayeredReferenceTests(unittest.TestCase):  #: Check analytical transmission mathematics independently of any FEM assembly.
    def test_homogeneous_limit_and_cutoff(self):  #: Verify distinct series agree and increasing the positive cutoff retains the true energy interval.
        exact=homogeneous_reference(1);a=energy_reference(1,1,modes=501);b=energy_reference(1,1,modes=4001)  #: Use two separately implemented square reductions and two actual positive spectral cutoffs.
        self.assertLess(a['energy_lower_J'],exact['energy_lower_J']);self.assertGreater(a['energy_upper_J'],exact['energy_upper_J']);self.assertLess(b['energy_lower_J'],exact['energy_lower_J']);self.assertGreater(b['energy_upper_J'],exact['energy_upper_J']);self.assertGreater(b['positive_partial_sum'],a['positive_partial_sum']);self.assertLess(b['positive_tail_bound'],a['positive_tail_bound'])  #: Require compatible intervals, actual partial-sum monotonicity and a tighter proven omitted-mode bound.

    def test_interface_flux_and_independent_interval_quadrature(self):  #: Verify nonzero transmitted flux and the exact interval integral using separate hyperbolic formulas and Simpson quadrature.
        for contrast in (20.,2000.):  #: Exercise moderate and high permeability jumps without an impressed interface sheet.
            for n in (1,3,9):  #: Check multiple independent separation modes where direct hyperbolic arithmetic remains well conditioned.
                k=n*math.pi;s=.37;r=mode_data(k,contrast,s);v=r['interface_value'];c1,c2=r['left_particular'],r['right_particular'];left=k*((v-c1)*math.cosh(k*s)+c1)/math.sinh(k*s);right=k*((c2-v)*math.cosh(k*(1-s))-c2)/math.sinh(k*(1-s))  #: Derive one-sided exact derivatives directly rather than using the reference's stable coth/tanh formula.
                self.assertAlmostEqual(left,right/contrast,places=10);self.assertGreater(abs(left),1e-4)  #: Require actual nonzero a*w' continuity instead of a trivial zero-tangential-field interface.
                total=0.  #: Independently integrate each hyperbolic interval solution.
                for length,a,b,c in [(s,0.,v,c1),(1-s,v,0.,c2)]:  #: Preserve the two material-dependent particular values and shared interface value.
                    count=2000;step=length/count;values=[c+(a-c)*math.sinh(k*(length-i*step))/math.sinh(k*length)+(b-c)*math.sinh(k*i*step)/math.sinh(k*length) for i in range(count+1)]  #: Evaluate the boundary-value solution directly on a fine independent quadrature grid.
                    total+=step/3*(values[0]+values[-1]+4*math.fsum(values[1:-1:2])+2*math.fsum(values[2:-1:2]))  #: Apply composite Simpson integration without the reference's analytical integral formula.
                self.assertAlmostEqual(total/r['integral'],1.,places=9)  #: Verify the reference's mode integral independently across both materials.

    def test_reflection_units_sign_and_invalid_controls(self):  #: Check relabelled-material symmetry and SI/current scaling independently of FEM coefficients.
        a=energy_reference(2,20,.37);mirror=energy_reference(2/20,1/20,.63);scaled=energy_reference(4,20,.37,.5,-2);self.assertAlmostEqual(a['energy_mid_J']/mirror['energy_mid_J'],1.,places=10);self.assertAlmostEqual(scaled['energy_mid_J']/a['energy_mid_J'],1/16);self.assertEqual(energy_reference(1,current_density_Apm2=0)['energy_mid_J'],0)  #: Require reflection invariance, fifth-power length/quadratic-current/inverse-reluctivity scaling and zero-current behavior.
        for args in [dict(reluctivity=0),dict(reluctivity=1,contrast=0),dict(reluctivity=1,split=.001),dict(reluctivity=1,length_m=-1),dict(reluctivity=1,modes=True),dict(reluctivity=1,modes=100),dict(reluctivity=1,current_density_Apm2=float('nan'))]:  #: Enumerate invalid physical/reference controls explicitly.
            with self.assertRaises(ValueError):energy_reference(**args)  #: Invalid references cannot silently become calibrated numerical results.


@unittest.skipUnless(backend_status()['ngsolve'],'Pinned native FEM unavailable')  #: Optional absence is a recorded skip, not interface or physical execution credit.
class LayeredNativeTests(unittest.TestCase):  #: Exercise the delivered CLI's real fitted native solves and unchanged production diagnostics.
    def test_actual_interface_orders_and_refinement(self):  #: Compare two actual native orders and mesh sizes against a genuine material-transmission reference.
        from tools.benchmark_layered_current import run_case  #: Execute the delivered benchmark implementation rather than a separate test solver.
        cases=[run_case(order,h,2000.) for order,h in [(2,.4),(2,.25),(3,.4),(3,.25)]]  #: Generate four fresh fitted meshes, assemble actual material-dependent forms and solve them.
        self.assertLess(cases[1]['truth']['relative_B_energy_error'],cases[0]['truth']['relative_B_energy_error']);self.assertLess(cases[3]['truth']['relative_B_energy_error'],cases[2]['truth']['relative_B_energy_error']);self.assertLess(cases[2]['truth']['relative_B_energy_error'],cases[0]['truth']['relative_B_energy_error'])  #: Require observed improvement with size/order on this declared fixed-interface problem only.
        for r in cases:  #: Check real two-material identity and every computed diagnostic's physical source and qualification scope.
            self.assertEqual(set(r['materials']),{'left','right'});self.assertLess(r['source_functional_relative_difference'],1e-9);self.assertLess(r['algebraic_relative_residual'],1e-8);self.assertEqual(r['native_residual']['status'],'computed');self.assertLess(r['native_residual']['representation_relative_mismatch'],1e-10);self.assertFalse(r['native_residual']['used_for_refinement']);self.assertEqual(r['source']['free_interface_sheet_Apm'],0);self.assertGreater(r['truth']['error_squared_lower_J'],0)  #: Retain exact source/energy/representation guards and resolved known error without claiming a reliability constant.

    def test_actual_signed_length_reluctivity_scaling(self):  #: Verify dimensional scaling with fresh independently meshed material-interface solves.
        from tools.benchmark_layered_current import run_case  #: Reuse the delivered benchmark and analytical reference.
        a=run_case(2,.4,20.);b=run_case(2,.2,20.,length_m=.5,current_density_Apm2=-2,reluctivity=2*a['source']['reluctivity_left_Apm_per_T']);self.assertAlmostEqual(b['physical_energy_J']/a['physical_energy_J'],1/16,places=8);self.assertAlmostEqual(b['truth']['relative_B_energy_error'],a['truth']['relative_B_energy_error'],places=7)  #: Require actual energy and known-error consistency after reversing current and scaling geometry/material.


if __name__=='__main__':unittest.main()  #: Support explicit pure and optional compiled-native layered qualification.
