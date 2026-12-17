"""QA-only full native-polynomial volume observations from bound accepted coefficients."""
import itertools,math  #: Enumerate convex intersection vertices and integrate positive physical simplex weights.
from importlib import metadata  #: Require the exact compiled basis/mesh implementation used by the accepted native solution.
import numpy as np  #: Evaluate finite affine maps, convex intersection geometry and complete signed-vector integrals.
from scipy.spatial import ConvexHull,QhullError  #: Triangulate the actual convex tetrahedron-box intersection without stochastic sampling.
from tools.volume_probe import bounds,average_cells  #: Reuse independently checked constant-cell geometry coverage and clearly label centroid-surrogate values.
from tools.rectangular_refinement import check_binding  #: Require exact accepted source/frame/result identities before replaying any field coefficients.
from tools.loop_domain import fingerprint  #: Preserve caller data and bind each observation to its complete accepted result.
from engine.mesh import cross,dot,sub  #: Preserve the original native tetrahedron orientation convention without changing physical vertices.


def clipped_rule(tetra,box,order=3):  #: Integrate one convex cell-probe intersection with full polynomial-exact simplex quadrature.
    if type(order) is not int or order not in (3,4):raise ValueError('Use clipped volume quadrature order3or4')  #: Bound the rule and retain exactness through cubic fields under the Gauss-Duffy map.
    b=bounds(box);width=b[1]-b[0];p=(np.asarray(tetra,dtype=float)-b[0])/width  #: Normalize geometry to the physical probe cube for unit-independent clipping tolerances.
    if p.shape!=(4,3) or not np.isfinite(p).all():raise ValueError('Finite tetrahedron required')  #: Reject malformed physical cells before affine inversion.
    m=np.column_stack((p,np.ones(4)));det=float(np.linalg.det(m))  #: Recover all four affine barycentric halfspaces of the physical tetrahedron.
    if not math.isfinite(det) or abs(det)<1e-14:raise ValueError('Degenerate or unsupported ill-conditioned tetrahedron')  #: Refuse geometrically unresolved input rather than silently losing a physical integration cell.
    inv=np.linalg.inv(m);a=np.vstack((-inv[:3,:].T,np.eye(3),-np.eye(3)));d=np.r_[inv[3,:],np.ones(3),np.zeros(3)];norm=np.linalg.norm(a,axis=1);a=a/norm[:,None];d=d/norm  #: Intersect barycentric positivity with all six unit-probe planes using normalized inequalities.
    triples=np.asarray(list(itertools.combinations(range(10),3)));mat=a[triples];good=np.abs(np.linalg.det(mat))>1e-12  #: Enumerate every nonparallel triple-plane candidate vertex.
    if not np.any(good):return np.empty((0,3)),np.empty(0)  #: Return no quadrature mass for an empty full-dimensional intersection.
    vertices=np.linalg.solve(mat[good],d[triples[good]][:,:,None])[:,:,0];vertices=vertices[np.all(vertices@a.T<=d+1e-10,axis=1)];vertices=np.unique(np.round(vertices,12),axis=0)  #: Retain only feasible intersection vertices and weld dimensionless numerical duplicates.
    if len(vertices)<4 or np.linalg.matrix_rank(vertices[1:]-vertices[0],tol=1e-10)<3:return np.empty((0,3)),np.empty(0)  #: Tangential faces/edges/vertices have zero volume and contribute no field weight.
    try:hull=ConvexHull(vertices)  #: Obtain a complete triangular surface of the convex clipped polyhedron.
    except QhullError as error:raise ValueError('Unresolved clipped volume hull') from error  #: Reject uncertain clipping instead of publishing incomplete measurements.
    physical=b[0]+vertices*width;center=physical.mean(axis=0);x,w=np.polynomial.legendre.leggauss(order);x=(x+1)/2;w=w/2;rule=[];weights=[]  #: Form a strictly interior hull centre and positive tensor Gauss-Duffy nodes on each fan tetrahedron.
    for i,u in enumerate(x):  #: Include the quadratic first Duffy Jacobian in physical simplex integration.
        for j,v in enumerate(x):  #: Include the linear second Duffy Jacobian.
            for k,t in enumerate(x):rule.append([1-u,u*(1-v),u*v*(1-t),u*v*t]);weights.append(6*w[i]*w[j]*w[k]*u*u*v)  #: Map the unit cube to four barycentric simplex coordinates with normalized volume weights.
    points=[];mass=[]  #: Preserve every true physical quadrature point and its m3integration weight.
    for face in hull.simplices:  #: Fan each boundary triangle to the strictly interior polyhedron centre without overlap.
        cell=np.vstack((center,physical[face]));volume=abs(float(np.linalg.det((cell[1:]-cell[0]).T)))/6  #: Measure this physical sub-tetrahedron independently of hull orientation.
        if volume>0:points.extend(np.asarray(rule)@cell);mass.extend(volume*np.asarray(weights))  #: Retain complete signed-field quadrature nodes with positive physical volume weights.
    if abs(math.fsum(mass)/(hull.volume*float(np.prod(width)))-1)>1e-9:raise ValueError('Clipped fan volume differs from hull')  #: Reject a failed tessellation before evaluating any field values.
    return np.asarray(points),np.asarray(mass)  #: Return complete physical quadrature, not a centroid approximation or certified arithmetic interval.


def integrate_owned(nodes,cells,centroids,box,sample,order=3):  #: Average a full cell-owned vector polynomial across one complete physical probe volume.
    geometry=average_cells(nodes,cells,centroids,box);totals=[];count=0;mass=[]  #: Reuse independently measured clipping coverage; centroid-weighted vectors are retained only as a labelled surrogate diagnostic.
    for i,expected in zip(geometry['cell_indices'],geometry['intersection_volumes_m3']):  #: Integrate each positive physical cell-probe intersection on its own field trace.
        points,weights=clipped_rule([nodes[v] for v in cells[i]],box,order);volume=math.fsum(weights)  #: Evaluate a complete convex fan rule without native point-location tie breaking.
        if abs(volume/expected-1)>1e-8:raise ValueError('Polynomial quadrature and independent intersection volume differ')  #: Check the actual rule mass against the independent existing clipping-volume calculation.
        values=np.asarray(sample(i,points),dtype=float)  #: Request full field vectors from the explicitly owning cell, never its centroid or a neighbouring trace.
        if values.shape!=(len(points),3) or not np.isfinite(values).all():raise ValueError('Finite complete owned field samples required')  #: Reject absent/nonfinite/mismatched evaluations before integration.
        totals.append([math.fsum(float(v)*float(q) for v,q in zip(values[:,k],weights)) for k in range(3)]);mass.append(volume);count+=len(points)  #: Integrate all three signed components in Tm3before any norm is calculated.
    if abs(math.fsum(mass)/geometry['volume_m3']-1)>1e-7:raise ValueError('Polynomial probe quadrature lacks complete coverage')  #: Never renormalize missing geometry or quadrature mass.
    return dict(box_m=geometry['box_m'],volume_m3=geometry['volume_m3'],cell_indices=geometry['cell_indices'],intersection_volumes_m3=geometry['intersection_volumes_m3'],relative_coverage_defect=geometry['relative_coverage_defect'],quadrature_order=order,quadrature_points=count,B_average_T=[math.fsum(v[k] for v in totals)/geometry['volume_m3'] for k in range(3)],centroid_surrogate_B_T=geometry['B_average_T'])  #: Keep the full physical average separate from the deliberately labelled centroid-only approximation.


def restore_native(frame,solution):  #: Replay the exact pinned native basis from one complete accepted magnetic coefficient vector.
    check_binding(frame,solution);order=solution.get('order')  #: Verify every accepted source/mesh/result byte before reading native order or coefficients.
    if frame.get('format') not in ('magnetics-studio.loop-transfer/1','magnetics-studio.closed-loop-fem/1') or solution.get('format')!='magnetics-studio.native-loop-transfer/1' or type(order) is not int or order not in (0,2,3) or solution.get('full_gradients') is not False or solution.get('ngsolve_version')!='6.2.2608':raise ValueError('Use bound native order0/2/3nograds fields from6.2.2608')  #: Refuse unsupported basis/gauge/version contracts rather than guessing coefficient numbering.
    for name,version in [('ngsolve','6.2.2608'),('netgen-mesher','6.2.2608'),('netgen-occt','7.8.1')]:  #: Preserve the exact compiled mesh and local basis combination used by the saved solve.
        if metadata.version(name)!=version:raise ValueError('Native coefficient replay requires '+name+'=='+version)  #: Reject an unqualified compiled implementation change.
    import ngsolve as ng  #: Reconstruct the actual native HCurlfield rather than fitting a polynomial to centroid summaries.
    from netgen.meshing import Mesh,MeshPoint,Element3D,Element2D,FaceDescriptor  #: Restore the same explicitly transferred physical topology and exterior labels.
    from netgen.csg import Pnt  #: Preserve SI coordinates exactly in the replay mesh.
    data=frame['mesh'];nodes=data['nodes'];cells=data['elements'];ng.SetNumThreads(1)  #: Use the original deterministic single-threaded native transfer convention.
    if not 1<=len(cells)<=30000 or solution['mixed_dofs']>45000:raise ValueError('Native observation replay exceeds existing budgets')  #: Retain measurement/native resource ceilings without creating a new solve path.
    raw=Mesh(dim=3);vertices=[raw.Add(MeshPoint(Pnt(*p))) for p in nodes]  #: Restore exact global physical vertex identities.
    for cell in cells:  #: Reproduce the original native element orientation and insertion order.
        c=list(cell);p=[nodes[i] for i in c]  #: Retain every physical vertex while matching the saved transfer convention.
        if dot(sub(p[1],p[0]),cross(sub(p[2],p[0]),sub(p[3],p[0])))>0:c[0],c[1]=c[1],c[0]  #: Apply the exact same Netgen orientation correction as the original solver.
        raw.Add(Element3D(index=1,vertices=[vertices[i] for i in c]))  #: Preserve each complete straight tetrahedron without remeshing.
    raw.SetMaterial(1,'mu0');fd=raw.Add(FaceDescriptor(surfnr=1,domin=1,bc=1));raw.SetBCName(0,'outer')  #: Preserve the same material and essential tangential-A boundary identities.
    for face in data['boundary_faces']:raw.Add(Element2D(index=fd,vertices=[vertices[i] for i in face]))  #: Restore every saved exterior triangle exactly once.
    mesh=ng.Mesh(raw);space=ng.HCurl(mesh,order=order,nograds=True,dirichlet='outer');scalar=ng.H1(mesh,order=1,dirichlet='outer');coeff=np.asarray(solution['hcurl_coefficients'],dtype=float);gauge=np.asarray(solution['gauge_coefficients'],dtype=float)  #: Reconstruct the identical HCurl/scalar layout and read full accepted native vectors.
    if [tuple(v.point) for v in mesh.vertices]!=[tuple(p) for p in nodes] or coeff.shape!=(space.ndof,) or gauge.shape!=(scalar.ndof,) or space.ndof+scalar.ndof!=solution['mixed_dofs'] or not np.isfinite(coeff).all() or not np.isfinite(gauge).all():raise ValueError('Native coefficient layout or physical mesh changed')  #: Refuse changed geometry, missing/nonfinite coefficients or mismatched native basis dimensions.
    potential=ng.GridFunction(space);potential.vec.FV().NumPy()[:]=coeff;field=ng.curl(potential);elements={tuple(sorted(v.nr for v in e.vertices)):e for e in mesh.Elements(ng.VOL)};anchors=ng.IntegrationRule(points=[(0,0,0),(1,0,0),(0,1,0),(0,0,1)],weights=[1]*4);coordinate=ng.CF((ng.x,ng.y,ng.z))  #: Restore the full field and map actual native owning elements independently of point-finder conventions.
    if len(elements)!=len(cells) or set(elements)!={tuple(sorted(c)) for c in cells}:raise ValueError('Native replay element identity changed')  #: Require complete physical element coverage without duplicates.
    def sample(index,points):  #: Evaluate all supplied physical points through their explicitly owning native element transformation.
        element=elements[tuple(sorted(cells[index]))];trafo=mesh.GetTrafo(element);physical=np.asarray(coordinate(trafo(anchors)));reference=np.linalg.solve((physical[1:]-physical[0]).T,(np.asarray(points)-physical[0]).T).T  #: Derive the actual native affine map from reference anchor evaluations, avoiding assumptions about native vertex ordering.
        if not np.isfinite(reference).all() or np.min(reference)<-1e-8 or np.max(reference.sum(axis=1))>1+1e-8:raise ValueError('Observation left its owning native cell')  #: Refuse global extrapolation or an incorrect physical-to-reference transformation.
        rule=ng.IntegrationRule(points=reference.tolist(),weights=[1.]*len(reference));return np.asarray(field(trafo(rule)))  #: Evaluate the genuine complete curl polynomial on the owning cell, with no global point search.
    expected=np.asarray(solution['B_at_cell_centroids_T'],dtype=float)  #: Read the saved summaries solely as an independent replay-layout check.
    if expected.shape!=(len(cells),3) or not np.isfinite(expected).all():raise ValueError('Complete finite centroid replay checks required')  #: Reject stale or incomplete layout-check arrays before observation.
    reconstructed=np.asarray([sample(i,[np.mean([nodes[v] for v in cell],axis=0)])[0] for i,cell in enumerate(cells)]);scale=max(float(np.max(np.linalg.norm(expected,axis=1))),1e-30);centroid_defect=float(np.max(np.linalg.norm(reconstructed-expected,axis=1)))/scale;energy=float(ng.Integrate(field*field/(8*math.pi*1e-7),mesh,order=2*order+4));energy_defect=abs(energy-solution['energy_J'])/max(abs(energy),1e-30)  #: Recompute every saved centroid and the full high-order physical energy independently of success labels.
    if not math.isfinite(centroid_defect) or centroid_defect>2e-8 or not math.isfinite(energy_defect) or energy_defect>1e-9:raise ValueError('Native field replay energy or centroid checks failed')  #: Fail closed on an incorrect coefficient layout or inconsistent accepted field.
    return sample,dict(order=order,replayed_cells=len(cells),relative_centroid_global_scale_defect=centroid_defect,recomputed_energy_J=energy,relative_energy_defect=energy_defect,scope='Pinned native coefficient replay; sampled layout/energy checks, not external field accuracy')  #: Keep full-field observation available without re-solving or changing any accepted native data.


def average_native(frame,solution,boxes,order=3):  #: Observe complete accepted native fields over explicitly defined finite air volumes.
    if not isinstance(boxes,list) or not 1<=len(boxes)<=3:raise ValueError('Use1..3physical volume probes')  #: Bound observer geometry work independently of the native solve.
    before=fingerprint((frame,solution));sample,proof=restore_native(frame,solution);out=[]  #: Reconstruct only after exact accepted-result binding, retaining the complete caller identity.
    for box in boxes:  #: Integrate every physical probe through the full owning-cell polynomial.
        result=integrate_owned(frame['mesh']['nodes'],frame['mesh']['elements'],solution['B_at_cell_centroids_T'],box,sample,order)  #: Use full polynomial quadrature while preserving independently checked physical intersection weights.
        if any(frame['mesh']['copper_source_cell'][i]>=0 for i in result['cell_indices']):raise ValueError('Native volume observations require wholly current-free air')  #: Keep the same nonsingular air-observer contract as the independent free-space reference.
        result.update(source_sha256=fingerprint(frame['source']),frame_sha256=solution['qa_binding']['frame_sha256'],solution_sha256=solution['qa_binding']['solution_sha256']);out.append(result)  #: Bind actual vector averages to the exact complete source and accepted coefficient result.
    if fingerprint((frame,solution))!=before:raise ValueError('Native volume observation changed caller data')  #: Preserve historical source, mesh, coefficients, energies and point observations byte-for-byte.
    return dict(replay=proof,probes=out,certified_error_bound=False)  #: Export actual full-field observations separately from centroid surrogates and unqualified physical accuracy.
