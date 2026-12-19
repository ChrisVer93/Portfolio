"""Physical source equivalence, actual fixed-current linearity and independent thickness controls."""
import copy,math,unittest  #: Compare real source fields and deliberately corrupted detached physical fixtures.
from tools.source_refinement import source_geometry,solve_source_mesh,fixed_current_source,current_norms  #: Exercise actual subdivided sources, re-solved fixed circulation and independent full quadratic current integration.
from tools.rectangular_loop import solve_source  #: Keep the original single-thickness-cell source as an independent unchanged equivalence check.
from tools.loop_domain import fingerprint  #: Verify that physical audit and observation preserve accepted caller-owned data.


class SourceRefinementTests(unittest.TestCase):  #: Require meaningful DC/current geometry evidence rather than fabricated magnetic fields.
    def test_independent_exact_quadratic_current_moments(self):  #: Check the complete affine-current square against independently known unit-simplex monomial moments.
        fixture=dict(mesh=dict(nodes_m=[[0.,0.,0.],[1.,0.,0.],[0.,1.,0.],[0.,0.,1.]],tetrahedra=[[0,1,2,3]]),current_density_A_m2=[[1.,2.,3.]],conservative_current=dict(current_density_at_cell_centroid_A_m2=[[.25,.25,.25]],divergence_A_m3=[3.]),input=dict(conductivity_S_m=2.));result=current_norms(fixture)  #: Explicit synthetic integration-only fixture gives RT0 J=(x,y,z), not a claimed physical DC solution.
        for value in result['rt0_component_integrals_A2_per_m']:self.assertAlmostEqual(value,1/60,places=14)  #: Require the independent exact simplex integral of x2,y2,z2, each1/60in the stated SI fixture.
        self.assertAlmostEqual(result['rt0_axial_L2_fraction'],1/math.sqrt(3),places=14);self.assertAlmostEqual(result['raw_axial_L2_fraction'],3/math.sqrt(14),places=14);self.assertAlmostEqual(result['rt0_dissipation_W'],1/40,places=14)  #: Check full-component norm fractions and physical conductivity scaling against separate closed forms.
    def test_original_single_layer_equivalence(self):  #: Reproduce the unchanged original physical source exactly when axial subdivision equals one.
        original=solve_source(n=1);refined=solve_source_mesh(1,1);self.assertEqual(original['mesh'],refined['mesh']);self.assertEqual(original['potential_V'],refined['potential_V']);self.assertEqual(original['conservative_current'],refined['conservative_current']);self.assertEqual(original['source_integrals'],refined['source_integrals'])  #: Check complete physical mesh, potential, projected currents and full-volume moments independently of solver timing or added metadata.
    def test_fixed_current_resolve_and_linearity(self):  #: Prove that actual re-solved potential and RT0 arrays follow the selected linear physical excitation.
        pilot,source,proof=fixed_current_source(1,2,3.);scale=source['input']['voltage_V']/pilot['input']['voltage_V'];self.assertLess(proof['relative_current_defect'],1e-9);self.assertAlmostEqual(source['terminal_current_into_conductor_A']['high'],3.,places=9);self.assertAlmostEqual(source['joule_power_W'],source['input']['voltage_V']*3.,places=11);self.assertEqual(proof['geometry']['copper_tetrahedra'],144)  #: Verify genuine solved current/power and actual two-layer copper inventory.
        for a,b in zip(pilot['conservative_current']['current_density_at_cell_centroid_A_m2'],source['conservative_current']['current_density_at_cell_centroid_A_m2']):self.assertLess(math.dist([scale*x for x in a],b),1e-6)  #: Check actual full reconstructed current response, not only one scalar current label.
        before=fingerprint(source);source_geometry(source);self.assertEqual(before,fingerprint(source))  #: Require geometry/trace audit to preserve the entire accepted solved source.
    def test_signed_current_and_thickness_geometry(self):  #: Retain full physical thickness and reverse the actual solved circulation consistently.
        _,a,_=fixed_current_source(1,2,2.);_,b,_=fixed_current_source(1,2,-2.);self.assertEqual(a['mesh'],b['mesh']);self.assertAlmostEqual(a['joule_power_W'],b['joule_power_W'],places=12);self.assertAlmostEqual(a['terminal_current_into_conductor_A']['high'],-b['terminal_current_into_conductor_A']['high'],places=10)  #: Opposite physical voltage jumps must reverse current while preserving geometry and dissipated power.
        for p,q in zip(a['magnetic_field'],b['magnetic_field']):self.assertLess(math.dist(p['B_T'],[-x for x in q['B_T']]),1e-12)  #: Independently verify signed free-space field reversal from the genuinely solved finite current.
        z={p[2] for p in a['mesh']['nodes_m']};self.assertEqual(z,{-.001,0.,.001});self.assertAlmostEqual(source_geometry(a)['volume_m3'],12*.01**2*.002,places=17)  #: Confirm a real interior thickness plane and the exact unchanged physical copper volume.
    def test_controls_and_physical_corruption(self):  #: Reject unsupported meshes/drives and corrupted physical current inventories.
        for n,m,current in ((True,1,1),(3,1,1),(1,True,1),(1,0,1),(1,8,1),(1,1,0),(1,1,True),(1,1,float('nan'))):  #: Bound every new source/current control without expanding production budgets.
            with self.assertRaises(ValueError):fixed_current_source(n,m,current)  #: Invalid requests must fail rather than receive a successful source receipt.
        source=solve_source_mesh(1,1)  #: Use a genuinely solved valid physical current for independent negative mutations.
        for kind in ('inventory','bounds','current'):  #: Separate incomplete copper, false physical dimensions and broken affine trace continuity.
            bad=copy.deepcopy(source)  #: Preserve the original accepted source between fault injections.
            if kind=='inventory':bad['mesh']['tetrahedra'].pop()  #: Remove a real copper tetrahedron from the complete physical inventory.
            elif kind=='bounds':bad['input']['thickness_m']*=2  #: Mislabel physical copper thickness without moving any vertices.
            else:bad['conservative_current']['current_density_at_cell_centroid_A_m2'][0][0]+=1e6  #: Break actual face/cell current conservation independently of stored success flags.
            with self.assertRaises(ValueError):source_geometry(bad)  #: Require actual volume/bounds/trace checks to reject each altered source.


if __name__=='__main__':unittest.main()  #: Support focused Windows/source execution and isolated supervised regression.
