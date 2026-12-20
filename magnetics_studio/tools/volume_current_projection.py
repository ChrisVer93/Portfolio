"""QA-only exact volume-L2 RT0 projection with closed-source circulation constraints."""
import copy,math,warnings  #: Preserve accepted source snapshots and reject failed sparse or physical checks.
import numpy as np  #: Assemble complete affine-current metrics and finite signed flux solutions.
from scipy.sparse import coo_matrix,bmat  #: Assemble the actual sparse physical mass and independent conservation constraints.
from scipy.sparse.linalg import spsolve,MatrixRankWarning  #: Solve the constrained quadratic problem without regularisation or discarded constraints.
from engine.mesh import tetra_geometry,cross,dot,sub  #: Measure actual SI tetrahedra and outward face-area vectors.
from engine.closed_loop import _integrate  #: Refresh complete magnetic point/moment diagnostics from the newly projected physical current.
from tools.source_refinement import source_geometry,current_norms  #: Require original physical source/current closure and independently integrate full current norms.
from tools.rectangular_loop import audit_current  #: Recheck every actual affine cell/face/wall/seam trace after projection.
from tools.loop_domain import fingerprint  #: Bind old/new complete sources while preserving all caller-owned data.


def cell_metric(points):  #: Integrate all four outward-unit-flux RT0 basis products exactly on one affine tetrahedron.
    p=np.asarray(points,dtype=float)  #: Interpret physical vertices in metres without changing caller geometry.
    if p.shape!=(4,3) or not np.isfinite(p).all():raise ValueError('Finite tetrahedral coordinates required')  #: Refuse malformed local integration geometry before matrix assembly.
    volume,gradients=tetra_geometry(p.tolist());center=p.mean(axis=0);basis=(center-p)/(3*volume);variance=float(np.sum((p-center)**2))/20;mass=volume*(basis@basis.T+variance/(9*volume**2))  #: Use exact simplex covariance to integrate full affine basis products in1/m, not face-diagonal approximations.
    return volume,center,basis,mass,variance,gradients  #: Retain independently measured physical quantities for assembly, raw-gradient checks and full objective integration.


def difference_squared(source,first,second):  #: Integrate the full quadratic norm of two cell-owned affine RT0 vectors in A2/m.
    terms=[];nodes=source['mesh']['nodes_m']  #: Keep every actual copper cell in the physical comparison.
    for i,c in enumerate(source['mesh']['tetrahedra']):  #: Evaluate exact affine difference rather than centroid-only error.
        volume,center,basis,mass,variance,gradients=cell_metric([nodes[v] for v in c]);a=np.asarray(first['current_density_at_cell_centroid_A_m2'][i])-np.asarray(second['current_density_at_cell_centroid_A_m2'][i]);d=(first['divergence_A_m3'][i]-second['divergence_A_m3'][i])/3;terms.append(volume*(float(a@a)+d*d*variance))  #: Include the complete divergence-dependent covariance term in every cell.
    return math.fsum(terms)  #: Return a physical discrete-field integral, not a continuum error estimate.


def project_volume_current(source):  #: Solve a separate exact-volume physical metric while preserving fixed source geometry and circulation.
    before=fingerprint(source);geometry=source_geometry(source);mesh=source['mesh'];nodes=mesh['nodes_m'];cells=mesh['tetrahedra'];raw=np.asarray(source['current_density_A_m2'],dtype=float);potential=np.asarray(source['potential_V'],dtype=float);sigma=source['input']['conductivity_S_m'];current=source['terminal_current_into_conductor_A']['high']  #: Require an actual complete closed source and retain its original physical DC data.
    if len(cells)>4608 or raw.shape!=(len(cells),3) or potential.shape!=(len(nodes),) or not np.isfinite(raw).all() or not np.isfinite(potential).all() or not math.isfinite(current) or current==0:raise ValueError('Use bounded finite nonzero closed DC source')  #: Retain the source-study cap and reject missing/nonfinite/zero physical input before sparse assembly.
    owners={};local=[];metrics=[];labels={tuple(sorted(f)):name for name,faces in mesh['boundary_triangles'].items() for f in faces}  #: Independently recover physical topology instead of trusting old projection face arrays.
    for i,c in enumerate(cells):  #: Rebuild every local outward face and exact physical RT0 metric.
        metric=cell_metric([nodes[v] for v in c]);metrics.append(metric);row=[];volume,center,basis,mass,variance,gradients=metric  #: Preserve all four local basis identities in source vertex order.
        expected=-sigma*np.asarray([potential[v] for v in c])@np.asarray(gradients)  #: Independently reconstruct the actual P1 potential gradient in A/m2.
        if np.linalg.norm(expected-raw[i])>1e-9*max(float(np.linalg.norm(raw[i])),1e-30):raise ValueError('Raw current is not the declared P1 potential gradient')  #: Reject changed raw current arrays independently of prior success labels.
        for k,v in enumerate(c):face=tuple(sorted(q for q in c if q!=v));owners.setdefault(face,[]).append((i,k));row.append(face)  #: Bind each physical triangular face to its opposite local vertex.
        local.append(row)  #: Preserve complete cell-to-face topology for exact reconstruction.
    if any(len(a)>2 for a in owners.values()) or {f for f,a in owners.items() if len(a)==1}!=set(labels):raise ValueError('Incomplete physical source topology')  #: Refuse nonmanifold or missing exterior geometry before assigning unknowns.
    faces=list(owners);indices={f:i for i,f in enumerate(faces)};mapping=dict(source['conservative_current']['periodic_closure']['node_pairs']);paired={indices[tuple(sorted(f))]:indices[tuple(sorted(mapping[v] for v in f))] for f in mesh['boundary_triangles']['high']};aliases={j:i for i,j in paired.items()};active=[i for i,f in enumerate(faces) if len(owners[f])==2 or i in paired];columns={i:k for k,i in enumerate(active)}  #: Create one independent oriented flux per interior or paired-cut face; insulated walls have exactly zero flux.
    vectors=[];areas=[];left=[];right=[];entries=[];rows=[];cols=[];f=np.zeros(len(active));dr=[];dc=[];dv=[];cell_maps=[]  #: Retain full physical face data, sparse mass entries and independent charge/circulation equations.
    for i,face in enumerate(faces):  #: Recover actual outward first-owner normals and explicit closed seam aliases.
        a,b,c=[nodes[v] for v in face];t,k=owners[face][0];normal=np.asarray(cross(sub(b,a),sub(c,a)))/2  #: Form the true physical triangular area vector in m2.
        if dot(normal,sub(nodes[cells[t][k]],a))>0:normal=-normal  #: Orient every first-side basis by the actual opposite vertex.
        vectors.append(normal.tolist());areas.append(float(np.linalg.norm(normal)));left.append(t);right.append(owners[face][1][0] if len(owners[face])==2 else owners[faces[paired[i]]][0][0] if i in paired else -2 if i in aliases else -1)  #: Preserve explicit interior, periodic and insulated face ownership in the returned representation.
    for t,c in enumerate(cells):  #: Assemble complete coupled physical vector products within each tetrahedron.
        volume,center,basis,mass,variance,gradients=metrics[t];cm=[]  #: Retain local basis signs relative to the independent shared flux unknowns.
        for face in local[t]:  #: Include all four local faces while fixing insulated normal flux to zero.
            i=indices[face];root=aliases.get(i,i);sign=-1 if i in aliases or t!=left[i] else 1;cm.append((columns.get(root),sign))  #: Match opposite interior or seam outward orientations exactly.
        cell_maps.append(cm)  #: Keep the same affine basis identities for final physical reconstruction.
        for k,(col,sign) in enumerate(cm):  #: Accumulate the raw-current linear functional and exact cell balance.
            if col is None:continue  #: Eliminate only the known zero insulated-wall degrees of freedom.
            f[col]+=volume*sign*float(basis[k]@raw[t]);dr.append(t);dc.append(col);dv.append(sign)  #: Integrate the complete constant raw current against each affine basis and impose zero charge production.
            for j,(other,s) in enumerate(cm):  #: Retain all local mass couplings rather than a face-diagonal surrogate.
                if other is not None:rows.append(col);cols.append(other);entries.append(sign*s*mass[k,j])  #: Assemble the exact physical volume-L2 metric in1/m.
    for i in paired:dr.append(len(cells));dc.append(columns[i]);dv.append(1.)  #: Add the complete signed outward cut-circulation row.
    mass=coo_matrix((entries,(rows,cols)),shape=(len(active),len(active))).tocsr();incidence=coo_matrix((dv,(dr,dc)),shape=(len(cells)+1,len(active))).tocsr();target=np.zeros(len(cells)+1);target[-1]=-current;keep=list(range(len(cells)-1))+[len(cells)];reduced=incidence[keep];scale=float(np.max(mass.diagonal()))  #: Drop exactly one dependent cell equation while retaining prescribed circulation and all other balances.
    if not math.isfinite(scale) or scale<=0:raise ValueError('Positive finite physical mass required')  #: Reject invalid physical geometry/metric rather than regularising it.
    matrix=bmat([[mass/scale,reduced.T],[reduced,None]],format='csc');rhs=np.r_[f/scale,target[keep]]  #: Apply one global objective-unit scaling only; preserve the physical minimiser and original constraints.
    with warnings.catch_warnings():  #: Treat rank warnings as actual failed source reconstruction.
        warnings.simplefilter('error',MatrixRankWarning);answer=spsolve(matrix,rhs,use_umfpack=False)  #: Solve the genuine sparse saddle-point problem without a mass penalty or artificial symmetry constraint.
    q=answer[:len(active)];dual=answer[len(active):]*scale;defect=incidence@q-target;stationarity=mass@q+reduced.T@dual-f;balance=float(np.max(np.abs(defect)))/max(abs(current),float(np.max(np.abs(q))),1e-30);optimal=float(np.max(np.abs(stationarity)))/max(float(np.max(np.abs(f))),float(np.max(np.abs(mass@q))),1e-30)  #: Independently recompute full retained/dropped charge equations, cut current and unscaled physical KKT stationarity.
    if not np.isfinite(answer).all() or balance>1e-8 or optimal>1e-9:raise ValueError('Volume projection failed balance or physical stationarity')  #: Refuse a numerically failed solve even if the sparse backend returned coefficients.
    flux=np.zeros(len(faces));flux[active]=q  #: Recover independent physical face currents in amperes.
    for i,j in paired.items():flux[j]=-flux[i]  #: Restore every opposite cut-side outward trace exactly.
    reconstructed=[];divergence=[]  #: Reconstruct actual full affine current fields from the newly solved physical fluxes.
    for t,cm in enumerate(cell_maps):  #: Retain every copper cell without interpolation or source remeshing.
        volume,center,basis,m,variance,gradients=metrics[t];local_q=np.asarray([sign*q[col] if col is not None else 0. for col,sign in cm]);reconstructed.append((local_q@basis).tolist());divergence.append(float(np.sum(local_q))/volume)  #: Rebuild exact RT0 centroid vectors and divergence from all four outward unit-flux bases.
    raw_norm=math.fsum(m[0]*float(v@v) for m,v in zip(metrics,raw));centroid_change=math.fsum(m[0]*float(np.sum((np.asarray(v)-a)**2)) for m,v,a in zip(metrics,reconstructed,raw));rec=dict(format='magnetics-studio.conservative-current/1',method='Exact volume-L2 constrained RT0 projection; QA prototype',faces=faces,first_cell=left,second_cell_or_electrode=right,electrode_graph_rows={},outward_face_current_A=flux.tolist(),face_area_m2=areas,face_area_vectors_m2=vectors,current_density_at_cell_centroid_A_m2=reconstructed,divergence_A_m3=divergence,terminal_current_into_conductor_A=dict(high=current,low=-current),terminal_input_adjustment_A=-current-source['terminal_current_into_conductor_A']['low'],max_cell_current_defect_A=float(np.max(np.abs(defect[:-1]))),max_relative_balance_defect=balance,relative_centroid_field_correction=math.sqrt(centroid_change/raw_norm),periodic_closure=dict(face_pairs=list(paired.items()),node_pairs=copy.deepcopy(source['conservative_current']['periodic_closure']['node_pairs']),cut_outward_current_A=float(math.fsum(flux[i] for i in paired))))  #: Preserve the complete original RT0 interchange schema with independently constructed new physical fields and explicit experimental method identity.
    raw_rec=dict(current_density_at_cell_centroid_A_m2=raw.tolist(),divergence_A_m3=[0.]*len(cells));old_error=difference_squared(source,source['conservative_current'],raw_rec);new_error=difference_squared(source,rec,raw_rec);change=difference_squared(source,rec,source['conservative_current']);identity=abs(old_error-new_error-change)/max(old_error,new_error,change,1e-30)  #: Check exact quadratic improvement and the discrete constrained-projection orthogonality identity against the original feasible current.
    if new_error>old_error*(1+1e-9) or identity>1e-8:raise ValueError('Physical projection objective or orthogonality failed')  #: Require actual physical minimisation evidence rather than a smaller displayed axial component.
    out=copy.deepcopy(source);out['conservative_current']=rec;out['closure_audit']=audit_current(out);field,integrals=_integrate(out,out['input']['probes_m'],None);out.update(magnetic_field=field,source_integrals=integrals);norms=current_norms(out)  #: Refresh complete independently checked traces, magnetic point/moment diagnostics and full current norms while keeping all original DC data.
    if fingerprint(source)!=before:raise ValueError('Projection changed accepted caller source')  #: Preserve every original scalar solution/current/geometry/historical result byte.
    return out,dict(input_source_sha256=before,projected_source_sha256=fingerprint(out),geometry=geometry,relative_balance_defect=balance,relative_physical_stationarity_defect=optimal,old_volume_error_A2_per_m=old_error,new_volume_error_A2_per_m=new_error,field_change_squared_A2_per_m=change,relative_projection_identity_defect=identity,relative_volume_L2_correction=math.sqrt(new_error/raw_norm),current_norms=norms,certified_error_bound=False)  #: Return exact discrete optimality/current evidence separately from unqualified continuum or magnetic accuracy.
