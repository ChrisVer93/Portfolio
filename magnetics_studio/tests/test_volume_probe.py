"""Analytical geometry, signed-volume accounting and actual native observation checks."""
import copy,itertools,unittest  #: Build independently known partitions and check caller ownership.
from importlib.util import find_spec  #: Disclose optional actual native execution separately from analytical tests.
from tools.volume_probe import intersection_volume,average_cells,average_bound,reference_average  #: Test delivered geometric integration, binding guards and independent reference observation.
from tools.loop_domain import fingerprint  #: Define explicit synthetic bindings without claiming a synthetic field was solved.


def cube(x0=0.,x1=1.):  #: Generate a conforming six-tetrahedron rectangular partition with known physical volume.
    nodes=list(itertools.product((x0,x1),(0.,1.),(0.,1.)));lookup={p:i for i,p in enumerate(nodes)};cells=[]  #: Define all eight physical vertices and a shared body diagonal.
    for order in itertools.permutations(range(3)):  #: Partition the cube using every monotone axis order.
        q=[0,0,0];cell=[0]  #: Start each tetrahedron at the common lower corner.
        for axis in order:q[axis]=1;cell.append(lookup[(x0+(x1-x0)*q[0],float(q[1]),float(q[2]))])  #: Traverse exact physical edge vertices to the upper corner.
        cells.append(cell)  #: Preserve a complete nonoverlapping partition for analytical volume tests.
    return nodes,cells  #: Return independent fixture geometry, not native execution evidence.


class ProbeTests(unittest.TestCase):  #: Check actual integration rules against analytical geometric values.
    def test_tetra_cut_and_contact(self):  #: Compare a non-box simplex intersection against a hand-integrated rational volume.
        t=[[0.,0.,0.],[1.,0.,0.],[0.,1.,0.],[0.,0.,1.]]  #: Define x+y+z<=1 in the positive octant, volume1/6m3.
        self.assertAlmostEqual(intersection_volume(t,[[0.,0.,0.],[.5,.5,.5]]),5/48,places=11)  #: Cube1/8 minus the excluded opposite corner simplex1/48 equals5/48.
        self.assertEqual(intersection_volume(t,[[1.,0.,0.],[2.,1.,1.]]),0.)  #: A single touching vertex has no physical integration volume.
    def test_uniform_translation_scaling_and_permutation(self):  #: Require exact constant-vector invariance under units, origin and tetrahedral orientation changes.
        nodes,cells=cube();box=[[.13,.21,.17],[.83,.78,.94]];field=[[2.,-3.,4.]]*6  #: Use a probe crossing multiple internal faces and all signed vector components.
        for scale,offset in ((1.,0.),(.001,.2),(100.,-20.)):  #: Exercise millimetre-sized and enlarged physical geometry without changing the observable.
            n=[[scale*x+offset for x in p] for p in nodes];b=[[scale*x+offset for x in p] for p in box];r=average_cells(n,[list(reversed(c)) for c in cells],field,b)  #: Reorder local vertices to reject orientation-dependent integration.
            for actual,expected in zip(r['B_average_T'],[2.,-3.,4.]):self.assertAlmostEqual(actual,expected,places=7)  #: Compare with the analytically exact uniform volume average.
    def test_discontinuous_signed_partition(self):  #: Integrate a genuine vector discontinuity by geometric fractions rather than magnitude averages.
        a,ca=cube(0.,.5);b,cb=cube(.5,1.);nodes=a+b;cells=ca+[[i+8 for i in c] for c in cb];vectors=[[2.,-1.,0.]]*6+[[-4.,3.,2.]]*6;box=[[.25,.2,.3],[.9,.8,.7]]  #: Place a finite observer across x=.5 with known left/right widths.25/.4.
        r=average_cells(nodes,cells,vectors,box);expected=[(.25*u+.4*v)/.65 for u,v in zip(vectors[0],vectors[-1])]  #: Independently integrate the two constant rectangular subvolumes.
        for actual,want in zip(r['B_average_T'],expected):self.assertAlmostEqual(actual,want,places=8)  #: Require signed component cancellation and the exact physical volume fractions.
    def test_rejections_and_caller_integrity(self):  #: Refuse incomplete volume, duplicate cells, stale fields, copper observations and unsupported order.
        n,c=cube();box=[[.2,.2,.2],[.8,.8,.8]];f=dict(source=dict(identity='synthetic'),mesh=dict(nodes=n,elements=c,copper_source_cell=[-1]*6));s=dict(order=0,B_at_cell_centroids_T=[[0.,0.,1.]]*6);s['qa_binding']=dict(frame_sha256=fingerprint(f),solution_sha256=fingerprint(s));before=copy.deepcopy((f,s));average_bound(f,s,box);self.assertEqual((f,s),before)  #: Accept a labelled analytical fixture without changing its caller-owned snapshots.
        for cells,values,b in ((c[:-1],s['B_at_cell_centroids_T'][:-1],box),(c+c,s['B_at_cell_centroids_T']*2,box),(c,[[0.,0.,float('nan')]]*6,box),(c,s['B_at_cell_centroids_T'],[[0.,0.,0.],[0.,1.,1.]]),(c,s['B_at_cell_centroids_T'],[[-1.,0.,0.],[1.,1.,1.]])):  #: Cover missing, duplicated, nonfinite, degenerate and partly outside physical observations.
            with self.assertRaises(ValueError):average_cells(n,cells,values,b)  #: Every invalid measurement must fail before a plausible normalized average is returned.
        for order in (1,2,3):  #: Higher-order fields require integration of their full polynomial representation.
            with self.assertRaises(ValueError):average_bound(f,dict(s,order=order),box)  #: Reject centroid-only approximations at every supported higher native order.
        s['B_at_cell_centroids_T'][0][2]=2.  #: Deliberately stale one vector while retaining the old accepted-field binding.
        with self.assertRaises(ValueError):average_bound(f,s,box)  #: Require exact field/frame integrity before geometry work.
        f,s=copy.deepcopy(before);f['mesh']['copper_source_cell']=[0]*6;s['qa_binding']['frame_sha256']=fingerprint(f)  #: Give an analytically bound mesh actual positive conductor ownership for this guard test.
        with self.assertRaises(ValueError):average_bound(f,s,box)  #: Refuse a probe entering source copper even when the volume coverage is complete.
    @unittest.skipUnless(find_spec('ngsolve'),'Optional native field observation')  #: Keep genuine compiled execution explicit in reference-only profiles.
    def test_actual_native_and_signed_reference(self):  #: Solve a fresh physical closed current and integrate an actual native air field.
        from tools.rectangular_loop import solve_source,fit_frame  #: Use the existing complete finite copper return with an explicit voltage-jump seam.
        from tools.rectangular_refinement import solve_checked  #: Execute the unchanged native magnetic formulation with accepted-result binding.
        source=solve_source(n=1);f=fit_frame(source);s=solve_checked(f);box=[[-.001]*3,[.001]*3];before=fingerprint((f,s));r=average_bound(f,s,box);a=reference_average(source,box,3,2)  #: Measure the genuine field and an independently volume-averaged same-current free-space reference.
        self.assertEqual(fingerprint((f,s)),before);self.assertLess(r['relative_coverage_defect'],1e-7);self.assertGreater(a['B_average_T'][2],0.)  #: Check immutable caller data, complete physical integration and the expected current orientation.
        negative=copy.deepcopy(source);rec=negative['conservative_current'];rec['current_density_at_cell_centroid_A_m2']=[[-x for x in v] for v in rec['current_density_at_cell_centroid_A_m2']];rec['divergence_A_m3']=[-x for x in rec['divergence_A_m3']];negative['terminal_current_into_conductor_A']={k:-v for k,v in negative['terminal_current_into_conductor_A'].items()};b=reference_average(negative,box,3,2)  #: Reverse every actual affine current and signed circulation on a detached reference-only source.
        for u,v in zip(a['B_average_T'],b['B_average_T']):self.assertAlmostEqual(u,-v,places=13)  #: Require physical vector polarity through both source and observer integration.


if __name__=='__main__':unittest.main()  #: Support focused CI and normal isolated regression discovery.
