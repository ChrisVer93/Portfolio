"""QA-only minimum-dissipation streamfunction reference for the homogeneous extruded square annulus."""
import copy,math,warnings  #: Preserve accepted scalar snapshots and reject failed finite physical solves.
from collections import Counter  #: Verify complete planar-to-tetrahedron coverage independently of cell order.
import numpy as np  #: Integrate physical triangular gradients and signed current norms.
from scipy.sparse import coo_matrix  #: Assemble the genuine conforming planar Dirichlet energy operator.
from scipy.sparse.linalg import spsolve,MatrixRankWarning  #: Solve the actual reduced sparse streamfunction problem without regularisation.
from engine.mesh import tetra_geometry,cross,dot,sub  #: Reconstruct actual physical outward face fluxes and raw potential gradients.
from engine.closed_loop import _integrate  #: Refresh magnetic point and moment diagnostics from the complete new current.
from tools.source_refinement import source_geometry,current_norms  #: Require the original bounded extruded geometry and independently measure quadratic current norms.
from tools.rectangular_loop import controls,audit_current  #: Preserve finite SI controls and independently check every cell, wall, interior and cut trace.
from tools.loop_domain import fingerprint  #: Bind complete immutable input and derived current snapshots.


def triangle_metric(points):  #: Return exact physical area and P1 shape gradients for one planar triangle.
    p=np.asarray(points,dtype=float)  #: Interpret physical planar coordinates in metres.
    if p.shape!=(3,2) or not np.isfinite(p).all():raise ValueError('Finite planar triangle required')  #: Reject malformed or nonfinite geometry before inversion.
    matrix=np.column_stack((np.ones(3),p));area=abs(float(np.linalg.det(matrix)))/2  #: Measure true physical area independently of vertex orientation.
    if not math.isfinite(area) or area<=0:raise ValueError('Positive triangle area required')  #: Refuse a degenerate discretisation rather than perturbing it.
    return area,np.linalg.inv(matrix)[1:,:].T  #: Return gradients in1/m with the same local vertex identity.


def solve_planar(n,length,thickness,sigma,current):  #: Solve the independent fixed-current minimum-dissipation problem on the square-annulus cross section.
    if type(n) is not int or n not in (1,2,4,8,16):raise ValueError('Use planar n=1,2,4,8,16')  #: Bound genuine reference refinement without raising the existing3D source limits.
    length,thickness,sigma,current=controls(1,length,thickness,sigma,current)  #: Apply original positive physical dimensions/conductivity and finite signed excitation controls.
    if current==0:raise ValueError('Nonzero circulation required')  #: Avoid undefined relative current and resistance quantities.
    nodes=[];lookup={};triangles=[]  #: Construct a continuous planar streamfunction with no artificial voltage-cut duplication.
    def node(q):  #: Weld all physical cross-section vertices including the coincident3D drive seam.
        if q not in lookup:lookup[q]=len(nodes);nodes.append((length*q[0]/n,length*q[1]/n))  #: Preserve exact square-annulus SI coordinates.
        return lookup[q]  #: Reuse one conforming scalar degree of freedom at each physical point.
    for i in range(-2*n,2*n):  #: Cover every complete return arm and sharp inside corner.
        for j in range(-2*n,2*n):  #: Retain the declared inner hole without changing conductor dimensions.
            if -n<=i<n and -n<=j<n:continue  #: Exclude only the actual square air hole.
            a,b,c,d=[node(q) for q in ((i,j),(i+1,j),(i+1,j+1),(i,j+1))];triangles.extend(((a,b,c),(a,d,c)))  #: Match the physical Freudenthal prism diagonal while solving a distinct planar variational problem.
    rows=[];cols=[];values=[];metrics=[]  #: Retain the complete physical resistance bilinear form and exact gradients.
    for cell in triangles:  #: Assemble all triangle contributions without mass lumping or a fitted3D current target.
        area,g=triangle_metric([nodes[v] for v in cell]);local=area*(g@g.T)/(sigma*thickness);metrics.append((area,g))  #: Use integral grad(psi)dotgrad(v)/(sigma T), with psi in A and energy in W.
        for i,v in enumerate(cell):  #: Keep each nodal test function in its actual physical triangle.
            for j,w in enumerate(cell):rows.append(v);cols.append(w);values.append(local[i,j])  #: Preserve all signed stiffness couplings in ohms.
    matrix=coo_matrix((values,(rows,cols)),shape=(len(nodes),len(nodes))).tocsr();fixed={v:current if max(abs(q[0]),abs(q[1]))==n else 0. for q,v in lookup.items() if max(abs(q[0]),abs(q[1])) in (n,2*n) and (max(abs(q[0]),abs(q[1]))==2*n or min(abs(q[0]),abs(q[1]))<=n)}  #: Set psi=I on the complete inner boundary and psi=0 on the complete outer boundary, enforcing circulation and insulating walls.
    boundary=np.asarray(sorted(fixed));free=np.asarray([v for v in range(len(nodes)) if v not in fixed],dtype=int);psi=np.zeros(len(nodes));psi[boundary]=[fixed[v] for v in boundary]  #: Eliminate only prescribed physical boundary streamfunction values.
    with warnings.catch_warnings():  #: Treat singular sparse solves as actual failed reference fields.
        warnings.simplefilter('error',MatrixRankWarning);psi[free]=spsolve(matrix[free][:,free],-(matrix[free][:,boundary]@psi[boundary]),use_umfpack=False)  #: Solve the genuine conforming planar minimiser without a Jz penalty or projection of previous currents.
    residual=matrix@psi;defect=float(np.max(np.abs(residual[free]),initial=0))/max(float(np.max(np.abs(residual))),1e-30);vectors=[];power=0.  #: Recompute reduced physical stationarity and full dissipation from actual coefficients.
    for cell,(area,g) in zip(triangles,metrics):gradient=psi[list(cell)]@g;vectors.append([float(gradient[1]/thickness),float(-gradient[0]/thickness),0.]);power+=area*float(gradient@gradient)/(sigma*thickness)  #: Derive J=(psi_y,-psi_x,0)/T from the extruded model reduction, not by editing a3D current's axial component.
    if not np.isfinite(psi).all() or not math.isfinite(power) or power<=0 or defect>1e-9:raise ValueError('Planar physical solve failed')  #: Refuse nonfinite, nonpositive or nonstationary results before lifting them to a source.
    return dict(format='magnetics-studio.extruded-streamfunction/1',n=n,nodes_m=nodes,triangles=triangles,streamfunction_A=psi.tolist(),current_density_A_m2=vectors,dissipation_W=power,resistance_upper_ohm=power/current**2,relative_stationarity_defect=defect,current_A=current,length_m=length,thickness_m=thickness,conductivity_S_m=sigma)  #: Keep independently solved coefficients, exact physical units and model-specific complementary resistance evidence.


def lift_reference(source):  #: Lift the matched independent planar current onto every existing physical tetrahedron without changing the original scalar solve.
    before=fingerprint(source);geometry=source_geometry(source);spec=source['input'];n=spec['n'];axial=spec['axial_cells'];length=spec['length_m'];thickness=spec['thickness_m'];sigma=spec['conductivity_S_m'];current=source['terminal_current_into_conductor_A']['high'];mesh=source['mesh'];nodes=mesh['nodes_m'];cells=mesh['tetrahedra'];raw=np.asarray(source['current_density_A_m2']);potential=np.asarray(source['potential_V'])  #: Require the actual complete bounded extruded source and retain original physical DC data.
    if raw.shape!=(len(cells),3) or potential.shape!=(len(nodes),) or not np.isfinite(raw).all() or not np.isfinite(potential).all():raise ValueError('Complete finite scalar source required')  #: Reject incomplete or nonfinite primal data before claiming complementary checks.
    planar=solve_planar(n,length,thickness,sigma,current);planar_keys={tuple(sorted(tuple(planar['nodes_m'][v]) for v in cell)):i for i,cell in enumerate(planar['triangles'])};owners={};fields=[];counts=Counter();raw_power=0.;cross_power=0.;difference_power=0.  #: Solve a separate model and establish exact cross-section ownership and primal-dual energy diagnostics.
    planes={thickness*(k/axial-.5) for k in range(axial+1)}  #: Require every declared physical thickness plane rather than trusting a volume total alone.
    for t,cell in enumerate(cells):  #: Verify and lift every full finite source tetrahedron.
        points=np.asarray([nodes[v] for v in cell]);key=tuple(sorted(set(tuple(p[:2]) for p in points)));index=planar_keys.get(key)  #: Map physical vertices to exactly one planar triangle with no nearest-cell interpolation.
        if index is None or any(p[2] not in planes for p in points):raise ValueError('Source does not match the declared extruded triangulation')  #: Refuse moved cross-section vertices or unsupported axial planes.
        volume,g=tetra_geometry(points.tolist());expected=-sigma*potential[cell]@np.asarray(g);j=np.asarray(planar['current_density_A_m2'][index]);fields.append(j.tolist());counts[index]+=1  #: Evaluate the original P1 gradient independently and lift the new constant planar current to its exact prism tetrahedron.
        if np.linalg.norm(expected-raw[t])>1e-9*max(float(np.linalg.norm(raw[t])),1e-30):raise ValueError('Raw current differs from its declared potential gradient')  #: Prevent stale or edited raw fields from supporting a false complementary bound.
        raw_power+=volume*float(raw[t]@raw[t])/sigma;cross_power+=volume*float(raw[t]@j)/sigma;difference_power+=volume*float((raw[t]-j)@(raw[t]-j))/sigma  #: Integrate full physical primal, cross and difference energies exactly, not using centroid-only affine estimates.
        for omitted in cell:owners.setdefault(tuple(sorted(v for v in cell if v!=omitted)),[]).append((t,omitted))  #: Recover every actual3D face and its opposite vertex independently of stored flux arrays.
    if set(counts)!=set(range(len(planar['triangles']))) or any(k!=3*axial for k in counts.values()):raise ValueError('Incomplete planar prism coverage')  #: Require the complete3tetrahedra per triangle per axial slab inventory.
    faces=list(owners);indices={f:i for i,f in enumerate(faces)};mapping=dict(source['conservative_current']['periodic_closure']['node_pairs']);paired={indices[tuple(sorted(f))]:indices[tuple(sorted(mapping[v] for v in f))] for f in mesh['boundary_triangles']['high']};aliases={j:i for i,j in paired.items()};flux=[];vectors=[];areas=[];left=[];right=[]  #: Preserve the full conservative-current interchange topology including opposite cut aliases.
    for i,face in enumerate(faces):  #: Derive actual oriented physical face currents from the newly solved vector field.
        a,b,c=[nodes[v] for v in face];t,v=owners[face][0];normal=np.asarray(cross(sub(b,a),sub(c,a)))/2  #: Compute the true triangular area vector in m2.
        if dot(normal,sub(nodes[v],a))>0:normal=-normal  #: Orient the first-cell flux outward with respect to its actual opposite vertex.
        flux.append(float(np.asarray(fields[t])@normal));vectors.append(normal.tolist());areas.append(float(np.linalg.norm(normal)));left.append(t);right.append(owners[face][1][0] if len(owners[face])==2 else owners[faces[paired[i]]][0][0] if i in paired else -2 if i in aliases else -1)  #: Retain independent face currents, normals, areas and explicit interior/seam/wall ownership.
    rec=dict(format='magnetics-studio.conservative-current/1',method='Independent extruded2D minimum-dissipation streamfunction; QA reference',faces=faces,first_cell=left,second_cell_or_electrode=right,electrode_graph_rows={},outward_face_current_A=flux,face_area_m2=areas,face_area_vectors_m2=vectors,current_density_at_cell_centroid_A_m2=fields,divergence_A_m3=[0.]*len(cells),terminal_current_into_conductor_A=dict(high=current,low=-current),periodic_closure=dict(face_pairs=list(paired.items()),node_pairs=copy.deepcopy(source['conservative_current']['periodic_closure']['node_pairs']),cut_outward_current_A=math.fsum(flux[i] for i in paired)))  #: Describe the distinct conservative constant-cell field explicitly while retaining original scalar metadata separately.
    out=copy.deepcopy(source);out['conservative_current']=rec;out['closure_audit']=audit_current(out);field,integrals=_integrate(out,out['input']['probes_m'],None);out.update(magnetic_field=field,source_integrals=integrals);norms=current_norms(out);power=planar['dissipation_W'];voltage=spec['voltage_V'];primal=voltage*current;scale=max(power,raw_power,1e-30);identity=abs(difference_power-(power-raw_power))/scale;cross_defect=abs(cross_power-raw_power)/scale;primal_defect=abs(primal-raw_power)/scale;lift_defect=abs(norms['rt0_dissipation_W']-power)/scale  #: Independently audit full3D closure, refreshed fields and exact primal/complementary/lifting energy identities.
    if max(identity,cross_defect,primal_defect,lift_defect)>1e-8 or power<raw_power*(1-1e-9) or fingerprint(source)!=before:raise ValueError('Matched primal-dual identity or immutable source failed')  #: Refuse mismatched excitation, geometry, energy or caller mutation instead of publishing an unsupported resistance bracket.
    return out,dict(input_source_sha256=before,reference_source_sha256=fingerprint(out),geometry=geometry,planar=planar,current_norms=norms,raw_primal_dissipation_W=raw_power,cross_power_W=cross_power,difference_dissipation_W=difference_power,resistance_lower_ohm=raw_power/current**2,resistance_upper_ohm=power/current**2,relative_energy_identity_defect=identity,relative_cross_defect=cross_defect,relative_primal_power_defect=primal_defect,relative_lift_power_defect=lift_defect,global_current_error_bound_over_reference_norm=math.sqrt(max(0.,power-raw_power)/power),bound_scope='Variational energy enclosure for this homogeneous ideal-cut extruded conductor, subject to floating-point checks; no local or magnetic error bound')  #: Return the model-specific global complementary gap with exact solved coefficients, not a general current-source or design qualification.
