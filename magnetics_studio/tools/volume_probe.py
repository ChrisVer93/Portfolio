"""QA-only rectangular volume averages of accepted constant-cell native B fields."""
import copy,itertools,math  #: Detach observer-only reference requests and enumerate independent convex-polyhedron vertices.
import numpy as np  #: Evaluate bounded affine halfspaces, physical vector integrals and finite-array checks.
from scipy.spatial import ConvexHull,QhullError  #: Integrate the convex intersection hull independently of tetrahedron point-location rules.
from tools.rectangular_refinement import check_binding  #: Require unchanged complete accepted native field/frame snapshots.
from tools.rectangular_loop import cubature  #: Reuse independently implemented same-current Gauss-Duffy free-space integration.
from tools.loop_domain import fingerprint  #: Bind observer definitions and source/frame/field identities without changing saved evidence.


def bounds(box):  #: Validate SI rectangular probe dimensions before any geometry work.
    b=np.asarray(box,dtype=float)  #: Interpret two opposite axis-aligned corners in metres.
    if b.shape!=(2,3) or not np.isfinite(b).all() or np.any(b[1]<=b[0]):raise ValueError('Finite positive-width probe box required')  #: Reject missing, nonfinite, reversed or zero-volume probes.
    return b  #: Return a detached numeric view without modifying caller values.


def intersection_volume(tetra,box):  #: Integrate the convex intersection of a tetrahedron and an axis-aligned box.
    b=bounds(box);width=b[1]-b[0];p=(np.asarray(tetra,dtype=float)-b[0])/width  #: Scale to the unit probe cube to avoid physical-unit-dependent halfspace tolerances.
    if p.shape!=(4,3) or not np.isfinite(p).all():raise ValueError('Finite tetrahedron required')  #: Refuse malformed coordinates before linear algebra.
    m=np.column_stack((p,np.ones(4)));det=float(np.linalg.det(m))  #: Represent the four affine barycentric coordinates on the scaled physical tetrahedron.
    if not math.isfinite(det) or abs(det)<1e-14:raise ValueError('Degenerate or unsupported ill-conditioned tetrahedron')  #: Bound geometry conditioning rather than silently accepting a zero-volume cell.
    inv=np.linalg.inv(m);a=np.vstack((-inv[:3,:].T,np.eye(3),-np.eye(3)));d=np.r_[inv[3,:],np.ones(3),np.zeros(3)];norm=np.linalg.norm(a,axis=1);a=a/norm[:,None];d=d/norm  #: Express barycentric positivity and six cube faces as normalized inequalities a dot x<=d.
    triples=np.asarray(list(itertools.combinations(range(10),3)));mat=a[triples];good=np.abs(np.linalg.det(mat))>1e-12  #: Enumerate every possible convex-intersection vertex while excluding parallel plane triples.
    if not np.any(good):return 0.  #: An empty full-dimensional vertex inventory has zero intersection volume.
    vertices=np.linalg.solve(mat[good],d[triples[good]][:,:,None])[:,:,0];vertices=vertices[np.all(vertices@a.T<=d+1e-10,axis=1)]  #: Retain only triple-plane intersections satisfying all ten physical halfspaces.
    vertices=np.unique(np.round(vertices,12),axis=0)  #: Weld numerically coincident vertices in dimensionless probe coordinates.
    if len(vertices)<4 or np.linalg.matrix_rank(vertices[1:]-vertices[0],tol=1e-10)<3:return 0.  #: Tangential face/edge/point contacts contribute exactly zero integration volume.
    try:volume=float(ConvexHull(vertices).volume)*float(np.prod(width))  #: Convert the finite convex hull volume back to cubic metres without stochastic sampling.
    except QhullError as error:raise ValueError('Intersection hull could not be resolved') from error  #: Refuse uncertain geometry instead of dropping an intersected cell.
    if not math.isfinite(volume) or volume<0:raise ValueError('Invalid physical intersection volume')  #: Keep all integration weights finite and nonnegative.
    return volume  #: Return a floating geometric integral, not a certified exact-arithmetic error interval.


def average_cells(nodes,cells,vectors,box):  #: Integrate a complete nonoverlapping constant-cell vector partition over one finite probe.
    b=bounds(box);nodes=np.asarray(nodes,dtype=float);vectors=np.asarray(vectors,dtype=float)  #: Validate complete physical geometry and signed B vectors in tesla.
    if nodes.ndim!=2 or nodes.shape[1]!=3 or not np.isfinite(nodes).all() or vectors.shape!=(len(cells),3) or not np.isfinite(vectors).all() or not 1<=len(cells)<=30000:raise ValueError('Finite complete field and bounded mesh required')  #: Reject absent/nonfinite arrays and work beyond the existing30000cell QA limit.
    if any(len(c)!=4 or any(type(i) is not int or not 0<=i<len(nodes) for i in c) or len(set(c))!=4 for c in cells):raise ValueError('Invalid tetrahedral indices')  #: Reject invalid topology before geometry indexing.
    p=nodes[np.asarray(cells)];keys=[tuple(sorted(tuple(q) for q in t)) for t in p]  #: Identify physical tetrahedra independently of reordered or duplicated node labels.
    if len(set(keys))!=len(keys):raise ValueError('Duplicate physical tetrahedron')  #: Refuse duplicated integration volumes before a coverage total can conceal them.
    candidates=np.flatnonzero(np.all(p.max(axis=1)>b[0],axis=1)&np.all(p.min(axis=1)<b[1],axis=1));indices=[];volumes=[]  #: Use bounding boxes only to shortlist cells with positive potential overlap.
    for i in candidates:  #: Compute physical volume weights without evaluating any selected point or native trace.
        v=intersection_volume(p[i],b)  #: Resolve the complete tetrahedron-box intersection rather than selecting its centroid.
        if v>0:indices.append(int(i));volumes.append(v)  #: Preserve every positive intersection and its original cell identity.
    expected=float(np.prod(b[1]-b[0]));covered=math.fsum(volumes);defect=abs(covered/expected-1)  #: Compare integrated coverage with the independently known probe volume.
    if defect>1e-7:raise ValueError('Probe lacks complete nonoverlapping volume coverage')  #: Reject clipped/outside/overlapping inventories instead of renormalizing incomplete coverage.
    mean=[math.fsum(v*float(vectors[i,k]) for i,v in zip(indices,volumes))/expected for k in range(3)]  #: Integrate all three signed components in T m3 and divide by the declared physical probe volume.
    return dict(box_m=b.tolist(),volume_m3=expected,covered_volume_m3=covered,relative_coverage_defect=defect,cell_indices=indices,intersection_volumes_m3=volumes,B_average_T=mean)  #: Retain reproducible physical weights and units, not just a scalar magnitude or success label.


def average_bound(frame,solution,box):  #: Evaluate an air-volume observable on one unchanged accepted native order-zero field.
    if solution.get('order')!=0:raise ValueError('Volume probe requires native order zero')  #: Never relabel higher-order centroid samples as complete polynomial-cell integrals.
    proof=check_binding(frame,solution);mesh=frame['mesh'];result=average_cells(mesh['nodes'],mesh['elements'],solution['B_at_cell_centroids_T'],box)  #: Verify exact source/mesh/field identity before independent geometric integration.
    if any(mesh['copper_source_cell'][i]>=0 for i in result['cell_indices']):raise ValueError('Probe must remain wholly in zero-current air')  #: Keep the nonsingular free-space comparison away from finite current and conductor interfaces.
    result.update(frame_sha256=proof['frame_sha256'],solution_sha256=proof['solution_sha256'],source_sha256=fingerprint(frame['source']),observation='axis-aligned volume average',certified_error_bound=False)  #: Bind the measured observable to its exact physical source and accepted field without an accuracy claim.
    return result  #: Preserve caller source, geometry, field coefficients and historical point observations.


def reference_average(source,box,source_order=5,observer_order=3):  #: Independently average the same physical current's free-space Biot-Savart field over the probe.
    b=bounds(box)  #: Validate finite SI observer geometry independently of the native result.
    if type(observer_order) is not int or observer_order not in (2,3):raise ValueError('Use observer quadrature order2 or3')  #: Bound nonsingular observer cubature and keep quadrature refinement explicit.
    x,w=np.polynomial.legendre.leggauss(observer_order);positions=[];weights=[]  #: Use tensor Gauss observation nodes independently of cell-volume clipping.
    for ijk in itertools.product(range(observer_order),repeat=3):  #: Cover the full finite rectangular observer with positive normalized quadrature weights.
        positions.append((b[0]+(x[list(ijk)]+1)*(b[1]-b[0])/2).tolist());weights.append(float(np.prod(w[list(ijk)])/8))  #: Map each node into physical metres and normalize the average by probe volume.
    detached=copy.deepcopy(source);detached['input']['probes_m']=positions;reference=cubature(detached,source_order)  #: Change observer metadata only on a detached request; preserve all physical current/geometry/terminal/solver data.
    mean=[math.fsum(q*v[k] for q,v in zip(weights,reference['B_T'])) for k in range(3)]  #: Integrate the full signed vector before taking any relative norm.
    return dict(source_sha256=fingerprint(source),box_m=b.tolist(),source_order=source_order,observer_order=observer_order,B_average_T=mean,scope='Same-current free-space numerical volume average; finite-box boundary mismatch remains; no certified quadrature bound')  #: Distinguish the independently averaged reference from point fields and the bounded native PDE.
