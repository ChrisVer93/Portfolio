"""Independent singular-reference arithmetic and optional actual native corner solves."""
import math,unittest  #: Verify analytical derivatives, physical scaling and real native boundary/error evidence.
from tools.corner_reference import point,energy_reference,boundary_cross_reference,simpson  #: Exercise delivered reference mathematics independently of native FEM.
from engine.backend_process import backend_status  #: Keep unavailable compiled qualification explicitly skipped.


class CornerReferenceTests(unittest.TestCase):  #: Test physical reference identities using distinct numerical constructions.
    def test_energy_from_independent_boundary_identity(self):  #: Compare analytically radial energy with four smooth Cartesian Green boundary integrals.
        r=energy_reference();self.assertAlmostEqual(2*r['energy_J'],boundary_cross_reference(),places=11);self.assertLess(r['relative_last_change'],1e-12);self.assertFalse(r['certified_interval'])  #: Require independent reference agreement without declaring a rigorous finite-precision interval.

    def test_curl_signs_and_singular_scaling(self):  #: Check analytical B against finite differences of Ax at separated regular physical points.
        for y,z in [(.6,.3),(-.7,.2),(-.4,-.6)]:  #: Exercise all three occupied quadrants away from the angular cut and singular edge.
            a,by,bz=point(y,z);h=1e-5;self.assertAlmostEqual(by,(point(y,z+h)[0]-point(y,z-h)[0])/(2*h),places=8);self.assertAlmostEqual(bz,-(point(y+h,z)[0]-point(y-h,z)[0])/(2*h),places=8)  #: Independently differentiate the scalar potential and require physical curl orientation.
        near=math.hypot(*point(-.1,.1)[1:]);far=math.hypot(*point(-.2,.2)[1:]);self.assertAlmostEqual(near/far,2**(1/3),places=12)  #: Verify the unbounded r^(-1/3) field rather than inventing a finite corner peak.

    def test_units_sign_and_invalid_reference_controls(self):  #: Validate signed field scaling and positive quadratic SI energy scaling.
        self.assertAlmostEqual(energy_reference(3.,.5,-2.)['energy_J']/energy_reference()['energy_J'],1.5,places=12);a=point(-.4,.2);b=point(-.2,.1,.5,-2.);self.assertAlmostEqual(b[0],-a[0]);self.assertAlmostEqual(b[1],-2*a[1]);self.assertAlmostEqual(b[2],-2*a[2])  #: Require W~nu*q²*L³, Ax~qL and B~q with preserved polarity.
        for args in [(0.,0.),(.3,-.2),(float('nan'),.1)]:  #: Enumerate singular, excluded-domain and nonfinite evaluation requests.
            with self.assertRaises(ValueError):point(*args)  #: Fail clearly instead of returning a finite-looking singular or invalid field.
        with self.assertRaises(ValueError):energy_reference(-1.)  #: Refuse a negative physical reluctivity.
        with self.assertRaises(ValueError):simpson(lambda x:x,0.,1.,3)  #: Reject an invalid Simpson panel count.


@unittest.skipUnless(backend_status()['ngsolve'],'Pinned native FEM unavailable')  #: Record absent native execution as optional skips rather than fabricated qualification.
class CornerNativeTests(unittest.TestCase):  #: Execute genuine boundary-driven solves and inspect independent error identities.
    def test_actual_error_and_explicit_zero_trace(self):  #: Solve the singular L-prism with a checked compatible inhomogeneous trace.
        from tools.benchmark_corner import run_case  #: Use the actual delivered native solver/diagnostic benchmark.
        r=run_case(2,.55);self.assertLess(r['algebraic_relative_residual'],1e-8);self.assertLess(r['reference']['zero_boundary_trace_squared'],1e-20);self.assertAlmostEqual(r['reference']['exact_boundary_cross_J'],2*r['reference']['energy_J'],places=10);self.assertLess(abs(r['direct_volume_integrations'][-1]['error_squared_J']/r['error_squared_J']-1),.02)  #: Require free-equation closure, genuinely zero essential traces and direct singular-volume consistency with the independent smooth-boundary error.
        for name,value in r['effectivity'].items():self.assertIsNotNone(value);self.assertGreater(value,0.)  #: Preserve real finite diagnostic comparisons without fitting a reliability constant.

    def test_actual_signed_material_length_scaling(self):  #: Run matched native geometries at reversed field amplitude and scaled SI material/length.
        from tools.benchmark_corner import run_case  #: Compare actual assembled fields rather than only dimensional formulas.
        a=run_case(2,.55);b=run_case(2,.275,.5,-2.,3.);self.assertEqual(a['elements'],b['elements']);self.assertAlmostEqual(b['physical_energy_J']/a['physical_energy_J'],1.5,places=6);self.assertAlmostEqual(a['relative_B_energy_error'],b['relative_B_energy_error'],places=6)  #: Require the actual native solution to retain quadratic energy scaling and dimensionless field error.


if __name__=='__main__':unittest.main()  #: Expose reproducible pure and real optional native reference qualification.
