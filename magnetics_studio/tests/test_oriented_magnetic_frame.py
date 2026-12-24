"""Actual matching orientation/source/domain and native field transfer checks."""
import copy,math,unittest  #: Retain detached negative fixtures and compare complete physical signed vectors.
from importlib.util import find_spec  #: Explicitly distinguish reference-only checks from optional compiled native execution.
from tools.oriented_current import solve_oriented_source  #: Genuinely solve finite DC/RT0 currents in supported orientations.
from tools.source_refinement import solve_source_mesh  #: Compare the unchanged original uniform source builder.
from tools.oriented_magnetic_frame import oriented_frame  #: Exercise actual exact multi-slab source-compatible air/copper transfer.
from tools.rectangular_domain import shell_frame,check_shell_extension  #: Compare original uniform geometry and exact retained inner domains.
from tools.rectangular_refinement import solve_checked  #: Execute an actual source-bound native order2 field.
from tools.polynomial_volume_probe import average_native  #: Integrate the complete accepted curl polynomial rather than centroid surrogates.
from tools.volume_probe import reference_average  #: Use an independently evaluated same-current nonsingular free-space volume reference.
from tools.loop_domain import fingerprint,cell_keys  #: Verify exact source/cell/field identity independent of metadata labels.
from tools.extruded_current_reference import lift_reference  #: Genuinely solve the separate matched complementary current.


class OrientedMagneticFrameTests(unittest.TestCase):  #: Keep source geometry, invalid controls, source representation and native field checks distinct.
    @classmethod  #: Genuinely solve once per fixture rather than import a success summary.
    def setUpClass(cls):cls.sources={pattern:solve_oriented_source(1,2,pattern=pattern) for pattern in ('uniform','reverse','mirror','alternating')}  #: Solve four actual orientation-specific scalar current and RT0 fields.
    def test_exact_all_oriented_source_owners_and_boundary(self):  #: Require full exact source-cell ownership and complete invariant physical boundary across all supported patterns.
        for pattern,source in self.sources.items():  #: Exercise each local slab orientation with genuinely solved currents.
            before=fingerprint(source);frame,proof=oriented_frame(source,[.04]);keys=cell_keys(frame['mesh']);actual={tag:key for key,tag in keys if tag>=0};nodes=source['mesh']['nodes_m'];expected={i:tuple(sorted(tuple(nodes[v]) for v in cell)) for i,cell in enumerate(source['mesh']['tetrahedra'])}  #: Independently reconstruct every physical source vertex set and original parent index.
            self.assertEqual(actual,expected);self.assertEqual(len(keys),len(set(keys)));self.assertEqual(fingerprint(source),before);self.assertAlmostEqual(proof['boundary']['volume_m3'],.08**3,places=13);self.assertLess(proof['source_binding']['max_relative_parent_volume_error'],1e-9)  #: Require exact ownership and independent cube/source-volume evidence before accepting the frame.
    def test_legacy_uniform_and_exact_nested_mirror(self):  #: Prove the old single-slab layout remains exactly preserved and new mirror frames retain inner cells on expansion.
        source=solve_source_mesh(1,1);old=shell_frame(source,[.04]);new,_=oriented_frame(source,[.04]);self.assertEqual(old,new)  #: Demand complete original uniform frame equality without changing legacy code.
        a,_=oriented_frame(self.sources['mirror'],[.04]);b,_=oriented_frame(self.sources['mirror'],[.04,.08]);proof=check_shell_extension(a,b);self.assertEqual(proof['retained_tetrahedra'],len(a['mesh']['elements']));self.assertGreater(proof['added_air_tetrahedra'],0)  #: Require every original physical cell and source owner to survive, with only new exterior air.
    def test_reject_invalid_controls_and_moved_source_recipe(self):  #: Keep malformed domains and misleading orientation metadata out of native transfer.
        source=self.sources['mirror'];before=fingerprint(source)  #: Preserve all accepted source arrays through deliberate failure tests.
        for planes in ([],[True],[.02],[.04,.04],[float('nan')],[.08,.04],'.04'):  #: Challenge empty, ambiguous, too-small, repeated, nonfinite and invalid order controls.
            with self.assertRaises(ValueError):oriented_frame(source,planes)  #: Require explicit rejection before a field solve.
        for name,value in (('axial_pattern','uniform'),('axial_pattern','invalid'),('axial_cells',4),('n',2)):  #: Supply a deliberately incompatible actual source recipe without modifying its physical cells.
            bad=copy.deepcopy(source);bad['input'][name]=value  #: Detach the negative fixture from all accepted source data.
            with self.assertRaises(ValueError):oriented_frame(bad,[.04])  #: Refuse source metadata that cannot reproduce exact physical geometry and ownership.
        self.assertEqual(fingerprint(source),before)  #: Verify the caller source is unchanged even on rejected requests.
    def test_exact_matched_complementary_current_geometry(self):  #: Isolate two genuinely distinct current representations on exactly the same magnetic cells.
        source=self.sources['mirror'];before=fingerprint(source);other,_=lift_reference(source);a,_=oriented_frame(source,[.04]);b,_=oriented_frame(other,[.04]);self.assertEqual(cell_keys(a['mesh']),cell_keys(b['mesh']));self.assertNotEqual(fingerprint(a['source']),fingerprint(b['source']));self.assertEqual(fingerprint(source),before)  #: Require identical physical cell ownership and distinct real conservative fields, without current-array substitution.
    @unittest.skipUnless(find_spec('ngsolve'),'Optional actual native oriented finite-current transfer')  #: Keep unavailable compiled execution a genuine skip in the reference profile.
    def test_actual_native_field_and_same_current_reference(self):  #: Observe a fresh native order2 field and independent free-space reference for the same mirrored source.
        source=self.sources['mirror'];before=fingerprint(source);frame,proof=oriented_frame(source,[.04]);field=solve_checked(frame,2);box=[[-.001,-.001,-.001],[.001,.001,.001]];observation=average_native(frame,field,[box],3);reference=reference_average(source,box,5,3);native=observation['probes'][0]['B_average_T'];expected=reference['B_average_T']  #: Solve real HCurl equations and independently average the full accepted curl polynomial and same physical source's Biot-Savart field.
        self.assertEqual(proof['source_sha256'],reference['source_sha256']);self.assertGreater(field['energy_J'],0.);self.assertGreater(abs(expected[2]),1e-8);self.assertLess(math.dist(native,expected)/math.sqrt(sum(v*v for v in expected)),.3);self.assertEqual(fingerprint(source),before)  #: Require correct nonzero scale and bounded coarse vector agreement; this loose smoke tolerance does not certify local or commercial accuracy.


if __name__=='__main__':unittest.main()  #: Support focused native CI and supervised reference discovery.
