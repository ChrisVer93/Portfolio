"""Independent affine geometry, complementary-energy and actual extruded-source/native checks."""
import copy,math,unittest  #: Preserve real solved fixtures and check physical sign, energy and refusal behavior.
from importlib.util import find_spec  #: Keep unavailable compiled magnetic execution an explicit optional skip.
import numpy as np  #: Compare exact vectors and independent analytical shape-gradient values.
from tools.extruded_current_reference import triangle_metric,solve_planar,lift_reference  #: Exercise the distinct planar variational solve and full matched conservative-current lift.
from tools.source_refinement import fixed_current_source  #: Generate genuine original DCpotential/RT0fixtures with fixed solved circulation.
from tools.loop_domain import fingerprint  #: Verify complete immutable caller-owned physical input.


class ExtrudedReferenceTests(unittest.TestCase):  #: Separate independently known analytical fixtures from numerical source and field comparisons.
    @classmethod
    def setUpClass(cls):cls.source=fixed_current_source(1,1,3.)[1]  #: Genuinely solve original pilot and adjusted-voltage DCsources once for immutable fixture reads.
    def test_independent_triangle_gradient_and_exact_coarse_resistance(self):  #: Verify affine geometry and a separately derived coarse annular streamfunction energy.
        area,g=triangle_metric([[0.,0.],[2.,0.],[0.,3.]]);self.assertAlmostEqual(area,3.,places=14);self.assertLess(float(np.linalg.norm(g-[[-.5,-1/3],[.5,0.],[0.,1/3]])),1e-14);self.assertLess(float(np.linalg.norm(np.asarray([1.,5.,10.])@g-[2.,3.])),1e-14)  #: Compare independent shape functions and the exact gradient of1+2x+3y.
        p=solve_planar(1,.01,.002,58e6,3.);self.assertEqual(len(p['triangles']),24);self.assertAlmostEqual(p['resistance_upper_ohm']*58e6*.002,12.,places=12)  #: The coarse ring has twelve independently counted unit-gradient triangle-pair contributions, giving R=12/(sigma T).
    def test_actual_lift_closure_primal_dual_gap_and_preservation(self):  #: Require real physical conservation and independent complete complementary-energy identities.
        before=fingerprint(self.source);out,p=lift_reference(self.source);self.assertEqual(fingerprint(self.source),before);self.assertLess(out['closure_audit']['relative_max_defect'],1e-9);self.assertGreater(p['resistance_upper_ohm'],p['resistance_lower_ohm']);self.assertLess(p['relative_energy_identity_defect'],1e-9);self.assertLess(p['relative_cross_defect'],1e-9);self.assertEqual(p['current_norms']['rt0_axial_L2_fraction'],0.)  #: Check the actual solved source, exact discrete gap and physically reduced axial component without treating zero axial current as total accuracy.
        for name in self.source:  #: Preserve original scalar DCcurrent/resistance/power/potential/geometry and input byte values separately from the new reference current.
            if name not in ('conservative_current','closure_audit','magnetic_field','source_integrals'):self.assertEqual(out[name],self.source[name])  #: Only the explicit new conservative representation and its derived diagnostics may change.
        self.assertAlmostEqual(p['difference_dissipation_W'],p['planar']['dissipation_W']-p['raw_primal_dissipation_W'],places=12);self.assertAlmostEqual(out['closure_audit']['cut_current_A'],3.,places=11)  #: Verify exact signed circulation and full-volume primal-dual gap independently of stored success labels.
    def test_nested_planar_refinement_and_actual_axial_invariance(self):  #: Check nested energy decrease and independence from actual3D thickness subdivision.
        values=[solve_planar(n,.01,.002,58e6,3.)['resistance_upper_ohm'] for n in (1,2,4,8)];self.assertTrue(all(b<a for a,b in zip(values,values[1:])))  #: Nested conforming streamfunction spaces must reduce the complementary resistance upper value.
        a,p=lift_reference(self.source);b,q=lift_reference(fixed_current_source(1,2,3.)[1]);self.assertAlmostEqual(p['planar']['resistance_upper_ohm'],q['planar']['resistance_upper_ohm'],places=14);self.assertEqual(len(b['mesh']['tetrahedra']),2*len(a['mesh']['tetrahedra']));self.assertEqual(q['current_norms']['rt0_axial_L2_fraction'],0.)  #: Use an actual separately solved thickness-refined source and require the same physical reduced current energy.
    def test_actual_signed_response_and_invalid_sources(self):  #: Preserve physical polarity and reject mismatched input rather than returning plausible fields.
        a,p=lift_reference(self.source);b,q=lift_reference(fixed_current_source(1,1,-3.)[1]);self.assertLess(float(np.linalg.norm(np.asarray(a['conservative_current']['current_density_at_cell_centroid_A_m2'])+np.asarray(b['conservative_current']['current_density_at_cell_centroid_A_m2']))),1e-8);self.assertAlmostEqual(p['planar']['dissipation_W'],q['planar']['dissipation_W'],places=12)  #: Genuinely solve the negative drive and verify odd current response and even dissipation.
        for kind in ('gradient','nonfinite','seam','geometry','voltage'):  #: Deliberately break distinct physical source/closure/energy assumptions.
            bad=copy.deepcopy(self.source)  #: Keep the accepted actual source intact across deliberate faults.
            if kind=='gradient':bad['potential_V'][0]+=.1  #: Break the original potential/current constitutive relation.
            elif kind=='nonfinite':bad['current_density_A_m2'][0]=[float('nan'),0.,0.]  #: Reject nonfinite raw primal data before complementary claims.
            elif kind=='seam':bad['conservative_current']['periodic_closure']['node_pairs'].pop()  #: Remove one real coincident-cut closure identity.
            elif kind=='geometry':bad['input']['thickness_m']*=2  #: Misdeclare physical thickness without moving the copper.
            else:bad['input']['voltage_V']*=2  #: Break the actual terminal-power identity while keeping saved raw fields unchanged.
            with self.assertRaises(ValueError):lift_reference(bad)  #: Require explicit physical refusal rather than a success label.
        for n in (True,0,3,32):  #: Bound genuine planar refinement and reject booleans masquerading as mesh integers.
            with self.assertRaises(ValueError):solve_planar(n,.01,.002,58e6,3.)  #: Refuse unsupported discretisation controls before sparse allocation.
    @unittest.skipUnless(find_spec('ngsolve'),'Optional actual native extruded-reference source transfer')  #: Keep absent compiled magnetic execution distinct from a passing source-only test.
    def test_actual_native_source_transfer(self):  #: Solve and replay a genuine native magnetic field driven by the matched reference current.
        from tools.rectangular_domain import shell_frame  #: Bind each actual new finite-current tetrahedron to the original supported magnetic frame.
        from tools.rectangular_refinement import solve_checked  #: Execute the unchanged mixed HCurlphysical PDE and source binding.
        from tools.polynomial_volume_probe import average_native  #: Observe the actual accepted full polynomial magnetic field over a finite air volume.
        source,p=lift_reference(self.source);frame=shell_frame(source,[.04]);field=solve_checked(frame,2);observed=average_native(frame,field,[[[-.001]*3,[.001]*3]]);self.assertGreater(field['energy_J'],0);self.assertLess(observed['replay']['relative_energy_defect'],1e-9);self.assertLess(observed['probes'][0]['relative_coverage_defect'],1e-7)  #: Require actual positive magnetic energy, complete source transfer and owning-polynomial replay without claiming field accuracy.


if __name__=='__main__':unittest.main()  #: Support focused native/Windows execution and isolated supervised regression discovery.
