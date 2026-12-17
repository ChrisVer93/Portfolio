"""Analytical cubic moments and actual native coefficient-volume observation checks."""
import copy,itertools,math,unittest  #: Integrate independent exact moments and preserve caller-owned source/result data.
from importlib.util import find_spec  #: Label optional compiled field execution explicitly in reference-only profiles.
import numpy as np  #: Define complete analytical polynomial vectors and bounded fixture arrays.
from tools.polynomial_volume_probe import clipped_rule,integrate_owned,average_native,restore_native  #: Test the delivered geometric quadrature and accepted full-field replay evaluator.
from tools.volume_probe import average_bound  #: Retain the old exact constant-cell observer as an independent order-zero comparison.
from tools.loop_domain import fingerprint  #: Define explicitly synthetic integrity receipts and immutable actual source/result checks.


def cube():  #: Construct an independent six-tetrahedron complete unit cube partition.
    nodes=list(itertools.product((0.,1.),repeat=3));lookup={p:i for i,p in enumerate(nodes)};cells=[]  #: Retain all eight physical vertices and a common body diagonal.
    for axes in itertools.permutations(range(3)):  #: Enumerate every monotone axis path for a nonoverlapping cube partition.
        p=[0.,0.,0.];cell=[0]  #: Start each physical tetrahedron at the lower cube corner.
        for axis in axes:p[axis]=1.;cell.append(lookup[tuple(p)])  #: Traverse the exact independent Cartesian vertex set.
        cells.append(cell)  #: Preserve all six complete tetrahedra.
    return nodes,cells  #: Return analytical geometry, not a fabricated native solve.


def polynomial(points):  #: Define a full signed cubic vector with separable analytical rectangular moments.
    x,y,z=np.asarray(points).T;return np.column_stack((x**3+2*y*z,x*x*z-y**3,-x+y*y+3*z**3))  #: Include mixed, quadratic, cubic and signed cancellation terms that centroid averaging cannot reproduce exactly.


class PolynomialProbeTests(unittest.TestCase):  #: Compare geometric field integration with independently known analytical observables.
    def test_full_cubic_rectangular_average(self):  #: Require the actual finite-volume average of a cubic vector across internal tetrahedral faces.
        nodes,cells=cube();box=[[.13,.21,.17],[.83,.78,.94]];centroids=polynomial([np.mean([nodes[v] for v in cell],axis=0) for cell in cells]);moment=lambda d,k:(box[1][d]**(k+1)-box[0][d]**(k+1))/((k+1)*(box[1][d]-box[0][d]));truth=[moment(0,3)+2*moment(1,1)*moment(2,1),moment(0,2)*moment(2,1)-moment(1,3),-moment(0,1)+moment(1,2)+3*moment(2,3)]  #: Compute independent tensor-product rectangular moments in closed form.
        for order in (3,4):  #: Verify both polynomial-exact quadrature rules independently of a native field.
            result=integrate_owned(nodes,cells,centroids,box,lambda i,p:polynomial(p),order)  #: Integrate actual pointwise polynomial values with no centroid substitution.
            for actual,expected in zip(result['B_average_T'],truth):self.assertAlmostEqual(actual,expected,places=10)  #: Require exact analytical signed-vector moments up to floating clipping arithmetic.
            self.assertGreater(math.dist(result['centroid_surrogate_B_T'],truth),1e-3)  #: Demonstrate that the preserved centroid diagnostic is a different approximate observable.
    def test_simplex_clip_moments_and_tangency(self):  #: Check a non-box intersection against independent factorial simplex moments.
        tetra=[[0.,0.,0.],[1.,0.,0.],[0.,1.,0.],[0.,0.,1.]];points,weights=clipped_rule(tetra,[[0.,0.,0.],[.5,.5,.5]],3)  #: Integrate the unit simplex intersected with the half-size positive cube.
        def moment(a,b,c):  #: Subtract the opposite-corner simplex from the independent cube integral.
            h=.5;removed=math.fsum(math.comb(a,i)*math.comb(b,j)*math.comb(c,k)*(-1)**(i+j+k)*h**(a+b+c-i-j-k)*h**(i+j+k+3)*math.factorial(i)*math.factorial(j)*math.factorial(k)/math.factorial(i+j+k+3) for i in range(a+1) for j in range(b+1) for k in range(c+1));return h**(a+b+c+3)/((a+1)*(b+1)*(c+1))-removed  #: Expand x=h-u,y=h-v,z=h-w and integrate each monomial over u+v+w<=h exactly.
        self.assertAlmostEqual(math.fsum(weights),5/48,places=11)  #: Require the independently known complete clipped volume in m3.
        for powers in ((3,0,0),(0,2,1),(1,1,1)):  #: Cover cubic and mixed degree-three physical moments.
            actual=float(np.sum(weights*np.prod(points**np.asarray(powers),axis=1)));self.assertAlmostEqual(actual,moment(*powers),places=11)  #: Compare the actual rule with the separate analytical simplex/cube calculation.
        p,w=clipped_rule(tetra,[[1.,0.,0.],[2.,1.,1.]],3);self.assertEqual(len(w),0)  #: A single touching vertex has no quadrature volume.
    def test_controls_missing_geometry_and_stale_binding(self):  #: Refuse unsupported rules, incomplete physical volumes and stale accepted fields.
        nodes,cells=cube();box=[[.2]*3,[.8]*3];centroids=polynomial([np.mean([nodes[v] for v in cell],axis=0) for cell in cells])  #: Define a valid independent polynomial partition for negative observation checks.
        for order in (True,0,2,5):  #: Restrict the bounded native-polynomial observation contract to rules3or4.
            with self.assertRaises(ValueError):clipped_rule([nodes[v] for v in cells[0]],box,order)  #: Reject invalid rule controls before geometry or field evaluation.
        with self.assertRaises(ValueError):integrate_owned(nodes,cells[:-1],centroids[:-1],box,lambda i,p:polynomial(p))  #: Reject missing physical coverage rather than renormalizing a partial probe.
        with self.assertRaises(ValueError):integrate_owned(nodes,cells,centroids,box,lambda i,p:np.full((len(p),3),float('nan')))  #: Never accept nonfinite field samples as a successful full-polynomial observation.
        frame=dict(identity='synthetic');solution=dict(order=2,full_gradients=False,ngsolve_version='6.2.2608');solution['qa_binding']=dict(frame_sha256=fingerprint(frame),solution_sha256=fingerprint(solution));solution['order']=3  #: Change a labelled synthetic accepted field while retaining its old receipt.
        with self.assertRaises(ValueError):restore_native(frame,solution)  #: Reject stale native data before importing compiled replay code.
    @unittest.skipUnless(find_spec('ngsolve'),'Optional actual native polynomial volume observations')  #: Keep unavailable native execution separate from analytical regression evidence.
    def test_actual_native_orders_and_replay_guards(self):  #: Solve genuine native orders0/2/3and observe their complete accepted fields on one physical source.
        from tools.rectangular_loop import solve_source  #: Use an actual finite closed-loop DC source rather than a synthetic current field.
        from tools.rectangular_domain import shell_frame  #: Preserve a complete source-compatible physical cube and real outer boundary.
        from tools.rectangular_refinement import solve_checked  #: Execute the unchanged native PDE with complete accepted frame/result binding.
        frame=shell_frame(solve_source(n=1),[.04]);boxes=[[[-.001]*3,[.001]*3]]  #: Define a genuine one-turn current and an explicitly finite air-volume observable.
        for order in (0,2,3):  #: Exercise each supported actual native polynomial order independently.
            solution=solve_checked(frame,order);before=fingerprint((frame,solution));a=average_native(frame,solution,boxes,3);b=average_native(frame,solution,boxes,4)  #: Solve a real field, then replay and integrate its full curl polynomial with two independent-order rules.
            self.assertEqual(fingerprint((frame,solution)),before);self.assertLess(a['replay']['relative_energy_defect'],1e-9);self.assertLess(math.dist(a['probes'][0]['B_average_T'],b['probes'][0]['B_average_T']),1e-12)  #: Require immutable callers, true full-field replay energy and polynomial quadrature agreement.
            if order==0:  #: The new full-field integral must recover the prior exact constant-cell observable.
                old=average_bound(frame,solution,boxes[0]);self.assertLess(math.dist(old['B_average_T'],a['probes'][0]['B_average_T']),1e-12)  #: Cross-check independent constant-cell and complete-rule volume integrations on an actual native field.
            else:  #: Preserve old higher-order centroid rejection rather than silently changing its semantics.
                with self.assertRaises(ValueError):average_bound(frame,solution,boxes[0])  #: Require callers to choose the explicit full-polynomial observation API.
            bad=copy.deepcopy(solution);bad['hcurl_coefficients'].pop();physical={k:v for k,v in bad.items() if k!='qa_binding'};bad['qa_binding']['solution_sha256']=fingerprint(physical)  #: Inject an explicitly synthetic coefficient-layout fault after refreshing only its integrity receipt.
            with self.assertRaises(ValueError):restore_native(frame,bad)  #: Native basis dimensions must reject a missing coefficient independently of the hash label.


if __name__=='__main__':unittest.main()  #: Support focused Windows/native execution and isolated regression discovery.
