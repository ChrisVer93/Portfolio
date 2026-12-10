"""Numerical and transactional guards for the bounded terminal singularity study."""
import importlib.util,math,unittest  #: Discover optional numerical backends and compare independent physical invariants.
from tools.terminal_corner import solve_corner,reference_2d  #: Test the exact delivered study implementation and native reference preflight.


class TerminalInputTests(unittest.TestCase):  #: Validate missing/unsupported physical controls without optional native dependencies.
    def test_invalid_geometry_and_resource_controls(self):  #: Reject unsupported input before allocating a native mesh.
        for kw in (dict(n=True),dict(n=5),dict(shape='disk'),dict(partial=1),dict(sigma=-1),dict(thickness=0)):  #: Cover ambiguous integers, unsupported geometry and nonphysical material/dimension values.
            with self.assertRaises(ValueError):solve_corner(**kw)  #: Require deterministic application-study preflight failure.
        for kw in (dict(order=True),dict(order=4),dict(h=1e-8),dict(sigma=0)):  #: Exercise independent reference limits before optional imports.
            with self.assertRaises(ValueError):reference_2d(**kw)  #: Keep reference preflight available in the non-native regression profile.


@unittest.skipUnless(importlib.util.find_spec('scipy'),'Optional SciPy direct DC backend')  #: Separate optional numerical execution from input-only coverage honestly.
class TerminalConductionTests(unittest.TestCase):  #: Verify actual fields, terminal currents, geometry and drive/material scaling.
    def test_uniform_bar_analytic_field_and_resistance(self):  #: Match a genuinely solved3Dbar against its exact uniform analytical solution.
        r=solve_corner(shape='bar');j=58e6*.001/.03;self.assertLess(abs(r['resistance_ohm']/(.03/(58e6*.01*.002))-1),1e-10)  #: Require actual terminal resistance to agree with length divided by conductivity times area.
        self.assertLess(max(math.sqrt((v[0]-j)**2+v[1]**2+v[2]**2)/j for v in r['current_density_A_m2']),1e-9);self.assertGreater(r['terminal_current_into_conductor_A']['high'],0);self.assertLess(r['terminal_current_into_conductor_A']['low'],0)  #: Check the complete signed vector field and opposite terminal reactions.
    def test_fitted_contacts_volume_and_mesh_dependence(self):  #: Exercise a real sharp bend with a fitted partial terminal at two resolutions.
        a=solve_corner(n=4,partial=True);b=solve_corner(n=8,partial=True)  #: Execute both application PDE solves rather than comparing a stored fixture.
        for n,r in ((4,a),(8,b)):  #: Check each complete mesh against independent geometry and conservation identities.
            self.assertEqual(len(r['mesh']['tetrahedra']),30*n*n);self.assertAlmostEqual(r['mesh']['volume_m3']/(5*.01**2*.002),1,places=11);self.assertLess(max(r['relative_current_imbalance'],r['relative_power_error']),1e-9);self.assertFalse(r['source_is_magnetically_closed'])  #: Require exact domain volume/cell inventory, conservation and explicit magnetic-return limitation.
        self.assertGreater(b['metrics']['max_bend_J_A_m2'],a['metrics']['max_bend_J_A_m2']);self.assertGreater(b['metrics']['max_contact_J_A_m2'],a['metrics']['max_contact_J_A_m2'])  #: Confirm observed local peak growth without treating a mesh-dependent maximum as converged.
    def test_signed_drive_and_material_scaling(self):  #: Verify signed current, positive Joule work and inverse-conductivity resistance on the same physical mesh.
        a=solve_corner(n=4,partial=True);b=solve_corner(n=4,partial=True,sigma=116e6,voltage=-.003)  #: Double conductivity and reverse/triple the imposed terminal voltage.
        self.assertAlmostEqual(b['resistance_ohm']/a['resistance_ohm'],.5,places=10);self.assertAlmostEqual(b['terminal_current_into_conductor_A']['high']/a['terminal_current_into_conductor_A']['high'],-6,places=10);self.assertAlmostEqual(b['joule_power_W']/a['joule_power_W'],18,places=10)  #: Require the physical R/I/P scaling laws independently of local mesh convergence.
    @unittest.skipUnless(importlib.util.find_spec('ngsolve'),'Optional independent native planar reference')  #: Label the actual native numerical reference as optional in the reference profile.
    def test_native_reference_and_application_agreement(self):  #: Cross-check two separate finite-element discretisations plus an exact bar control.
        bar=reference_2d(shape='bar',order=2,h=.01/8);self.assertLess(abs(bar['resistance_ohm']/(.03/(58e6*.01*.002))-1),1e-9)  #: Require independent planar reaction assembly to reproduce exact straight-bar resistance.
        ref=reference_2d(partial=True,order=2,h=.01/8);r=solve_corner(n=8,partial=True);self.assertLess(abs(r['resistance_ohm']/ref['resistance_ohm']-1),.02);self.assertLess(max(ref['relative_current_imbalance'],ref['relative_power_error']),1e-9)  #: Check actual bent-conductor global resistance and native conservation with a declared coarse tolerance.


if __name__=='__main__':unittest.main()  #: Support a standalone focused test invocation and normal unittest discovery.
