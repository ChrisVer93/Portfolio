"""Independent domain geometry guards and genuine higher-order volume sensitivity checks."""
import copy,math,unittest  #: Preserve accepted fixtures and compare actual signed-vector observations.
from importlib.util import find_spec  #: Keep optional compiled native execution separate from reference-only discovery.
from tools.rectangular_loop import solve_source  #: Solve a genuine bounded closed conductor for supported source geometry.
from tools.rectangular_domain import shell_frame  #: Build complete actual physical cubes with an exactly retained inner partition.
from tools.polynomial_domain_study import validate_domains,probe_signature,observe_domains  #: Exercise the full delivered geometric and observation comparison contract.
from tools.loop_domain import fingerprint  #: Verify exact caller immutability and deliberately labelled stale fixture changes.


class PolynomialDomainTests(unittest.TestCase):  #: Separate physical geometry evidence from actual optional native field execution.
    @classmethod
    def setUpClass(cls):cls.source=solve_source(n=1);cls.frames=[shell_frame(cls.source,[.04]),shell_frame(cls.source,[.04,.08])]  #: Solve one real closed DC source and retain two physically complete supported domains.
    def test_common_inner_source_and_boundary(self):  #: Prove exact source and every original inner tetrahedron survive the domain extension.
        before=fingerprint(self.frames);proof=validate_domains(self.frames,[2,2]);self.assertEqual(fingerprint(self.frames),before);self.assertEqual(proof[1]['common_inner']['retained_tetrahedra'],len(self.frames[0]['mesh']['elements']));self.assertLess(proof[1]['boundary']['relative_volume_defect'],1e-10)  #: Require actual complete physical coverage and immutable caller state without a fabricated magnetic solve.
    def test_order_source_boundary_and_sequence_guards(self):  #: Refuse changed source/boundary/order and non-expanding domain comparisons before native replay.
        for orders in ([0,2],[2,3],[True,True],[1,1],[2]):  #: Reject mismatched, boolean, unsupported and incomplete native-order controls.
            with self.assertRaises(ValueError):validate_domains(self.frames,orders)  #: Each invalid comparison must fail rather than acquire a successful observation label.
        with self.assertRaises(ValueError):validate_domains(list(reversed(self.frames)),[2,2])  #: A shrinking domain sequence is not an enlargement comparison.
        for name in ('source','boundary'):  #: Inject one physical model fault independently into detached valid geometry.
            frames=copy.deepcopy(self.frames)  #: Preserve the valid source and original physical mesh for subsequent checks.
            if name=='source':frames[1]['source']['input']['voltage_V']*=2  #: Change source normalization without changing nominal probe or outer-domain labels.
            else:frames[1]['input']['air_half_extent_m']=.16  #: Mislabel the actual.08m physical boundary as a larger cube.
            with self.assertRaises(ValueError):validate_domains(frames,[2,2])  #: Require source and actual cube-boundary rejection independently of magnetic coefficients.
    def test_probe_signature_tracks_physical_weights(self):  #: Check that global cell/node numbering cannot replace exact physical intersection identity.
        frame=self.frames[0];probe=dict(cell_indices=[0],intersection_volumes_m3=[1e-9]);a=probe_signature(frame,probe);changed=copy.deepcopy(probe);changed['intersection_volumes_m3'][0]*=2;self.assertNotEqual(a,probe_signature(frame,changed));self.assertEqual(a[0][0],tuple(sorted(tuple(frame['mesh']['nodes'][v]) for v in frame['mesh']['elements'][0])))  #: Explicit synthetic weights test the partition guard only and are never represented as solved physical observations.
    @unittest.skipUnless(find_spec('ngsolve'),'Optional actual higher-order domain fields')  #: Keep unavailable compiled execution as a real skip in reference-only regression.
    def test_actual_native_polynomial_domain_observations(self):  #: Solve two real order-two fields and compare complete matched-volume observations.
        from tools.rectangular_refinement import solve_checked  #: Use the unchanged native mixed HCurlsolve and accepted-result integrity binding.
        solutions=[solve_checked(f,2) for f in self.frames];boxes=[[[-.001]*3,[.001]*3]];before=fingerprint((self.frames,solutions));result=observe_domains(self.frames,solutions,boxes);change=result['adjacent_sensitivities'][0];self.assertFalse(result['certified_error_bound']);self.assertEqual(fingerprint((self.frames,solutions)),before);self.assertGreater(change['absolute_vector_change_T'][0],0)  #: Require genuinely nonzero measured sensitivity and immutable complete source/frame/field data.
        for row in result['rows']:self.assertLess(row['observation']['replay']['relative_energy_defect'],1e-9);self.assertLess(row['observation']['probes'][0]['relative_coverage_defect'],1e-7)  #: Verify actual full coefficient replay energy and complete physical probe coverage.
        stale=copy.deepcopy(solutions);stale[1]['hcurl_coefficients'][0]+=1  #: Change accepted native data while retaining its previous integrity receipt.
        with self.assertRaises(ValueError):observe_domains(self.frames,stale,boxes)  #: Reject stale higher-order fields rather than publish a plausible domain comparison.


if __name__=='__main__':unittest.main()  #: Support focused Windows/native execution and isolated supervised regression.
