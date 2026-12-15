"""Physical shell preservation, negative controls and genuine native domain tests."""
import copy,unittest  #: Check detached caller state and deliberate source/mesh/field corruption.
from importlib.util import find_spec  #: Keep unavailable compiled FEM execution explicitly optional.
from tools.rectangular_loop import solve_source  #: Use an actual finite closed-current conduction solve for supported source geometry.
from tools.rectangular_domain import shell_frame,check_shell_extension,compare_zero_extension  #: Exercise the delivered exact inner-cell and constant-field domain accounting.
from tools.rectangular_refinement import solve_checked  #: Execute the unchanged native magnetic formulation with complete accepted-result binding.
from tools.loop_domain import fingerprint  #: Bind exact caller/source/field bytes independently of display labels.


class DomainTests(unittest.TestCase):  #: Require physically closed actual source data rather than a fabricated current fixture.
    @classmethod
    def setUpClass(cls):cls.source=solve_source(n=1)  #: Solve one bounded physical DC loop shared only by immutable fixture reads.
    def test_exact_inner_and_source_preservation(self):  #: Verify all original physical conductor/air cells remain present after adding exterior shells.
        before=fingerprint(self.source);a=shell_frame(self.source,[.04]);b=shell_frame(self.source,[.04,.08]);proof=check_shell_extension(a,b)  #: Build both real source-compatible meshes from exactly the same saved current.
        self.assertEqual(fingerprint(self.source),before);self.assertEqual(fingerprint(a['source']),fingerprint(b['source']));self.assertEqual(proof['retained_tetrahedra'],len(a['mesh']['elements']));self.assertGreater(proof['added_air_tetrahedra'],0)  #: Require unchanged caller/current data and genuine added exterior volume.
    def test_controls_and_source_guards(self):  #: Reject unsupported or confounded shell requests without modifying the accepted source.
        for planes in ([],[True],[.02],[.08,.04],[float('nan')],[.04]*6):  #: Cover absent, boolean, source-adjacent, decreasing, nonfinite and oversized plane lists.
            with self.assertRaises(ValueError):shell_frame(self.source,planes)  #: Each invalid physical/mesh control must fail before a native solve.
        a=shell_frame(self.source,[.04]);b=shell_frame(self.source,[.04,.08]);b['source']['input']['voltage_V']*=2  #: Change actual source metadata while retaining physical mesh coordinates.
        with self.assertRaises(ValueError):check_shell_extension(a,b)  #: Reject source normalization changes from a boundary-only comparison.
    def test_mesh_boundary_and_order_guards(self):  #: Reject changed original cells, duplicated volume, moved boundaries and unsupported field order.
        a=shell_frame(self.source,[.04]);good=shell_frame(self.source,[.04,.08])  #: Construct actual valid common-inner-mesh frames for independent negative mutations.
        for mutation in ('vertex','duplicate','boundary'):  #: Distinguish physical interior, topology and declared-boundary defects.
            b=copy.deepcopy(good)  #: Preserve the valid accepted candidate while injecting one named fault.
            if mutation=='vertex':b['mesh']['nodes'][0]=[-.081,-.08,-.08]  #: Break exterior cube geometry and its independent volume check.
            elif mutation=='duplicate':b['mesh']['elements'].append(b['mesh']['elements'][0]);b['mesh']['copper_source_cell'].append(-1)  #: Duplicate one physical volume while retaining finite arrays.
            else:b['input']['air_half_extent_m']=.16  #: Mislabel a physical.08m boundary without changing its vertices.
            with self.assertRaises(ValueError):check_shell_extension(a,b)  #: Refuse every confounded geometric comparison.
        with self.assertRaises(ValueError):compare_zero_extension(a,dict(order=2),good,dict(order=0))  #: Reject higher-order centroid summaries before checking accepted field bindings.
    @unittest.skipUnless(find_spec('ngsolve'),'Optional actual native shell comparison')  #: Label genuine compiled execution separately in reference-only profiles.
    def test_actual_native_zero_extension_identity(self):  #: Solve both physical finite boxes and measure the actual complete-field energy identity.
        a=shell_frame(self.source,[.04]);b=shell_frame(self.source,[.04,.08]);before=fingerprint((a,b));first=solve_checked(a);second=solve_checked(b);result=compare_zero_extension(a,first,b,second)  #: Execute two real native PDEs using the unchanged source and inner partition.
        self.assertEqual(fingerprint((a,b)),before);self.assertGreater(result['energy_increment_J'],0);self.assertLess(result['relative_nested_energy_defect'],1e-7);self.assertGreater(result['outside_field_energy_J'],0)  #: Require physical added field energy and the independent discrete Galerkin identity without an accuracy claim.
        changed=copy.deepcopy(second);changed['B_at_cell_centroids_T'][0][0]+=1  #: Corrupt one actual vector while keeping its accepted-field receipt unchanged.
        with self.assertRaises(ValueError):compare_zero_extension(a,first,b,changed)  #: Reject a stale field before volume or energy reporting.
        changed=copy.deepcopy(second);changed['energy_J']*=2;physical={k:v for k,v in changed.items() if k!='qa_binding'};changed['qa_binding']['solution_sha256']=fingerprint(physical)  #: Refresh an explicitly synthetic integrity receipt after changing only stored energy.
        with self.assertRaises(ValueError):compare_zero_extension(a,first,b,changed)  #: Independently recomputed complete-field energy must still reject a forged success value.


if __name__=='__main__':unittest.main()  #: Support focused Windows/native checks and normal isolated regression discovery.
