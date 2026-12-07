"""Fixed-current exterior-domain identity, negative controls and actual native field checks."""
import math,os,unittest  #: Exercise detached ownership, independently measured field changes and explicit optional-profile outcomes.
from importlib.util import find_spec  #: Avoid claiming native execution in the reference dependency profile.
from engine.loop_fem import solve_loop_fem  #: Obtain a genuinely solved current and reference magnetic frame.
from engine.loop_native import solve_native_transfer  #: Exercise the established application finite-current formulation.
from tools.loop_domain import extend_domain,check_extension,fingerprint  #: Test the new boundary-study guards against physical source and geometry corruption.
from tests.test_loop_fem import request  #: Use the explicit bounded finite-copper loop model in metres and amperes.


@unittest.skipUnless(find_spec('scipy') and os.environ.get('MAGNETICS_PURE_PYTHON')!='1','SciPy source profile required')  #: Require actual SciPy source solves for this class.
class LoopDomainTests(unittest.TestCase):  #: Keep actual source solves distinct from skipped optional dependencies.
    @classmethod  #: Share one genuine solved source between independent guarded cases.
    def setUpClass(cls):  #: Solve the source once for all read-only checks in this test class.
        cls.base=solve_loop_fem(request())  #: Retain the actual conservative finite-current solution and inner air mesh.

    def expanded(self):  #: Build a real larger frame from the exact original solved current.
        return extend_domain(self.base,[.022,.04,.08,.14],[.01,.03,.08,.14])  #: Append only exterior shell planes.

    def test_exact_common_mesh_and_detached_current(self):  #: Verify physical nesting and caller ownership without relying on node-index coincidence.
        frame=self.expanded();proof=check_extension(self.base,frame)  #: Generate the larger physical mesh and independently invoke its acceptance guard.
        self.assertEqual(proof['retained_tetrahedra'],1848);self.assertEqual(proof['added_air_tetrahedra'],960)  #: Check the complete expected geometric cell inventory for this explicit fixture.
        self.assertEqual(proof['source_cells'],48);self.assertEqual(fingerprint(frame['source']),fingerprint(self.base['source']))  #: Require all recovered current cells and the exact entire source solution.
        frame['source']['input']['voltage_V']=2.;frame['input']['radial_air_m'][0]=9.  #: Simulate later nested caller edits after frame construction.
        self.assertEqual(self.base['source']['input']['voltage_V'],.001);self.assertEqual(self.base['input']['radial_air_m'][0],.022)  #: Require detached ownership of excitation and domain lists.

    def test_changed_current_and_inner_geometry_rejected(self):  #: Reject boundary comparisons contaminated by source or inner mesh changes.
        frame=self.expanded();frame['source']['conservative_current']['current_density_at_cell_centroid_A_m2'][0][0]+=1.  #: Introduce a localized real current-field change without touching mesh coordinates.
        with self.assertRaisesRegex(ValueError,'Solved source changed'):check_extension(self.base,frame)  #: Forbid a boundary-only label when the load changed.
        frame=self.expanded();i=next(i for i,s in enumerate(frame['mesh']['copper_source_cell']) if s>=0);n=frame['mesh']['elements'][i][0];x,y,z=frame['mesh']['nodes'][n];frame['mesh']['nodes'][n]=(x+1e-8,y,z)  #: Move an original physical vertex while retaining its index.
        with self.assertRaisesRegex(ValueError,'Inner mesh changed'):check_extension(self.base,frame)  #: Require exact inner physical geometry rather than merely matching cell counts.
        frame=self.expanded();i=next(i for i,s in enumerate(frame['mesh']['copper_source_cell']) if s==-1);frame['mesh']['copper_source_cell'][i]=0  #: Assign a duplicated current cell to an air tetrahedron.
        with self.assertRaises(ValueError):check_extension(self.base,frame)  #: Reject duplicated or misplaced finite-current ownership.

    def test_moved_planes_and_inner_partition_rejected(self):  #: Reject accidental mesh or boundary changes that violate nested-domain assumptions.
        for radial,axial in (([.022,.041,.08,.14],[.01,.03,.08,.14]),([.022,.04,.08],[.01,.03,.07,.14])):  #: Move an existing interior radial or axial plane independently.
            with self.assertRaisesRegex(ValueError,'prefix'):extend_domain(self.base,radial,axial)  #: Require the original complete increasing plane prefix.
        frame=self.expanded();frame['input']['hole_cells']=3  #: Change the declared central-hole partition after generation.
        with self.assertRaisesRegex(ValueError,'Inner-hole'):check_extension(self.base,frame)  #: Refuse inconsistent source-adjacent partition metadata.

    @unittest.skipUnless(find_spec('ngsolve'),'Optional native finite-current domain profile required')  #: Keep optional compiled execution explicit.
    def test_actual_boundary_changes_with_fixed_load(self):  #: Solve two actual native domains and verify physical sensitivity separately from solver identities.
        small=solve_native_transfer(self.base,2);large=solve_native_transfer(self.expanded(),2)  #: Run the unchanged mixed HCurl/gradient formulation twice on one saved current.
        self.assertGreater(large['energy_J'],small['energy_J'])  #: Check release of the smaller homogeneous tangential-A boundary restriction on the nested conforming space.
        self.assertGreater(math.dist(large['probes'][2]['B_T'],small['probes'][2]['B_T']),1e-9)  #: Require a genuinely measurable axial field change instead of a repeated result.
        for result in (small,large):  #: Verify numerical compatibility and physical energy identity independently for both solves.
            self.assertLess(result['source_gradient_compatibility'],1e-9);self.assertLess(result['relative_residual'],1e-8);self.assertLess(result['relative_energy_identity_error'],1e-8)  #: Small algebraic errors qualify execution only and are not physical boundary-error bounds.


if __name__=='__main__':  #: Permit explicit focused execution without changing discovery behavior.
    unittest.main()  #: Report actual passed, failed and optional skipped methods.
