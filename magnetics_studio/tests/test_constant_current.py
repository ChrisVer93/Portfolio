"""Independent analytical energy identities and optional native known-error qualification."""
import math,unittest  #: Compare independent series, SI scaling, error closure and actual native diagnostics.
from tools.constant_current_reference import energy_reference,error_from_work  #: Import standard-library reference mathematics without importing a native solver.
from engine.backend_process import backend_status  #: Keep missing optional native execution explicit in reference-only discovery.


class ConstantCurrentReferenceTests(unittest.TestCase):  #: Verify a reference derived independently of any FEM mesh or assembly.
    def test_independent_positive_double_series(self):  #: Cross-check the single-series reference against a different eigenfunction sum and an independent positive tail bound.
        reference=energy_reference(1,modes=1001);n=101;partial=64/math.pi**6*math.fsum(1/(m*m*k*k*(m*m+k*k)) for m in range(1,n+1,2) for k in range(1,n+1,2));tail=16/(3*math.pi**4*n**3)  #: Integrate the double sine eigenfunction expansion and bound the omitted union of odd-mode strips conservatively.
        self.assertLessEqual(partial,reference['square_energy_upper']);self.assertGreaterEqual(partial+tail,reference['square_energy_lower']);self.assertLess(reference['square_energy_upper']-reference['square_energy_lower'],2e-14)  #: Require agreement of independent analytical formulas and a stated, narrow reference uncertainty.

    def test_units_polarity_and_reference_cutoff(self):  #: Check current sign, quadratic excitation and fifth-power cubic-length/reciprocal-reluctivity scaling.
        a=energy_reference(2,length_m=1,current_density_Apm2=1);b=energy_reference(4,length_m=.5,current_density_Apm2=-2);self.assertAlmostEqual(b['energy_mid_J']/a['energy_mid_J'],1/16);self.assertEqual(energy_reference(1,current_density_Apm2=0)['energy_mid_J'],0)  #: Require exact physical scaling and zero-excitation behavior independently of FEM coefficients.
        for args in [dict(reluctivity=0),dict(reluctivity=1,length_m=-1),dict(reluctivity=1,current_density_Apm2=float('nan')),dict(reluctivity=1,modes=4),dict(reluctivity=1,modes=True)]:  #: Enumerate concrete invalid material/geometry/source/reference controls.
            with self.assertRaises(ValueError):energy_reference(**args)  #: Invalid reference data cannot silently become a calibration result.

    def test_source_work_error_identity_and_unresolved_rejection(self):  #: Verify the factor-of-two/source-work/gauge-sensitive error identity without using a solver.
        q=dict(energy_lower_J=10.,energy_upper_J=12.,energy_mid_J=11.);r=error_from_work(q,8.,8.5);self.assertEqual(r['error_squared_lower_J'],2.);self.assertEqual(r['error_squared_upper_J'],6.)  #: Independently substitute known energies into ||B-Bexact||nu²=2Wexact+2Wh-4Wsource.
        with self.assertRaises(ValueError):error_from_work(q,8.,20.)  #: Negative or unresolved reference differences must fail instead of being clipped into false zero error.


@unittest.skipUnless(backend_status()['ngsolve'],'Pinned native FEM unavailable')  #: Native absence is a skip, never analytical or physical execution credit.
class ConstantCurrentNativeTests(unittest.TestCase):  #: Exercise the delivered source-only benchmark and real production diagnostics.
    def test_actual_polynomial_source_error_and_diagnostics(self):  #: Compare two actual native approximation orders against a genuine analytic field-error reference.
        from tools.benchmark_constant_current import run_case  #: Use the delivered benchmark CLI implementation, not a separate test solver.
        cases=[run_case(order,.4) for order in (2,3)]  #: Execute real native curl-curl-plus-gauge meshes, solves and existing interpolation/projection/residual metrics.
        self.assertLess(cases[1]['truth']['relative_B_energy_error'],cases[0]['truth']['relative_B_energy_error'])  #: Higher order must actually reduce known field error on this fixed declared problem, not merely its algebraic residual.
        for row in cases:  #: Validate numerical/source/reconstruction and qualification scope for both actual solves.
            self.assertLess(row['source_functional_relative_difference'],1e-9);self.assertLess(row['algebraic_relative_residual'],1e-9);self.assertEqual(row['native_residual']['status'],'computed');self.assertLess(row['native_residual']['representation_relative_mismatch'],1e-12);self.assertFalse(row['native_residual']['used_for_refinement']);self.assertLess(row['effectivity']['projection']['upper'],1);self.assertGreater(row['effectivity']['source_residual']['lower'],1)  #: Retain observed projection underestimation and residual overestimation as case-specific measurements, not general bounds.

    def test_actual_current_material_length_scaling(self):  #: Check physical units and excitation polarity through fresh native solves rather than only a formula.
        from tools.benchmark_constant_current import run_case  #: Execute the same delivered source-only benchmark.
        a=run_case(2,.4);b=run_case(2,.2,length_m=.5,current_density_Apm2=-2,reluctivity=2*a['source']['reluctivity_Apm_per_T'])  #: Remesh a geometrically scaled cube with reversed/doubled current density and doubled reluctivity.
        self.assertAlmostEqual(b['physical_energy_J']/a['physical_energy_J'],1/16,places=8);self.assertAlmostEqual(b['truth']['relative_B_energy_error'],a['truth']['relative_B_energy_error'],places=7)  #: Require actual energy scaling and preserved relative field error on matching dimensionless discretisations.


if __name__=='__main__':unittest.main()  #: Support reproducible pure/reference and optional compiled-native qualification.
