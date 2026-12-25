"""QA-only fixed-current full polynomial h/p and domain difference accounting."""
import math  #: Convert squared signed magnetic vectors to physical energy and compare finite differences.
import numpy as np  #: Evaluate physical tetrahedron quadrature and independent affine containment.
from engine.mesh import tetra_geometry  #: Independently measure actual physical tetrahedron volume and gradients.
from tools.loop_domain import fingerprint,cell_keys  #: Bind complete caller data and physical tetrahedron identities.
from tools.rectangular_refinement import check_binding  #: Reject stale accepted field receipts before replay.
from tools.rectangular_domain import check_shell_extension  #: Require exact retained inner mesh across a domain enlargement.
from tools.probe_air_refinement import box_boundary  #: Independently verify the complete physical exterior and volume.
from tools.polynomial_volume_probe import restore_native  #: Replay full accepted curl polynomials in their owning cells.

MU0=4*math.pi*1e-7  #: SI vacuum permeability in H/m for this homogeneous magnetic study.


def simplex_rule(rule):  #: Construct positive normalized tetrahedral Gauss-Duffy weights.
    if type(rule) is not int or rule not in (4,5):raise ValueError('Use quadrature order4or5')  #: Require degree capacity for squared supported curl polynomials and an independent rule check.
    x,w=np.polynomial.legendre.leggauss(rule);x=(x+1)/2;w=w/2;points=[];mass=[]  #: Transform positive Gaussian nodes and weights to the unit cube.
    for i,u in enumerate(x):  #: First Duffy coordinate contributes the quadratic Jacobian.
        for j,v in enumerate(x):  #: Second Duffy coordinate contributes the linear Jacobian.
            for k,t in enumerate(x):points.append([1-u,u*(1-v),u*v*(1-t),u*v*t]);mass.append(6*w[i]*w[j]*w[k]*u*u*v)  #: Map to four barycentric coordinates with normalized tetrahedral-volume mass.
    if abs(math.fsum(mass)-1)>1e-13:raise ValueError('Invalid simplex rule mass')  #: Fail closed on a rule that does not integrate physical volume.
    return np.asarray(points),np.asarray(mass)  #: Retain exact rule points/weights for every genuine full-cell comparison.


def parent_map(first,second,mode):  #: Prove identical, conformingly refined, or exact enlarged magnetic geometry before comparison.
    if mode not in ('p','h','domain') or fingerprint(first['source'])!=fingerprint(second['source']):raise ValueError('Matched solved current and explicit comparison mode required')  #: Refuse mixed physical source changes or an ambiguous comparison.
    a=box_boundary(first);b=box_boundary(second);old=cell_keys(first['mesh']);new=cell_keys(second['mesh']);lookup={key:i for i,key in enumerate(old)}  #: Recover actual complete domains and all physical cell/owner identities.
    if len(lookup)!=len(old) or len(set(new))!=len(new):raise ValueError('Duplicate physical cells')  #: Reject ambiguous cell ownership even if total volume appears correct.
    if mode=='domain':check_shell_extension(first,second);parents=[lookup.get(k,-1) for k in new]  #: Use exact actual inner cells and mark genuinely added outside air as zero extension.
    elif first['input']!=second['input'] or a['half_extent_m']!=b['half_extent_m']:raise ValueError('Fixed exterior required for h/p comparison')  #: Refuse a boundary change disguised as magnetic discretisation.
    elif mode=='p':  #: Check that the physical partition is unchanged.
        if set(old)!=set(new):raise ValueError('Same physical partition required for p comparison')  #: Require every physical tetrahedron and source owner at both native orders.
        parents=[lookup[k] for k in new]  #: Bind potentially reordered equal cells by full vertices and source owner.
    else:  #: Prove conforming refinement by complete parent containment.
        vertices=np.asarray([key for key,_ in old]);mins,maxs=vertices.min(axis=1),vertices.max(axis=1);grads=np.asarray([tetra_geometry(cell)[1] for cell in vertices]);scale=float(np.max(maxs-mins));parents=[]  #: Prepare independent complete-parent search on physical tetrahedra rather than nearest centroid transfer.
        for key,tag in new:  #: Independently establish the entire fine tetrahedron's original magnetic parent.
            if (key,tag) in lookup:parents.append(lookup[(key,tag)]);continue  #: Preserve exact unchanged cells without fuzzy spatial matching.
            cell=np.asarray(key);center=cell.mean(axis=0);candidates=np.flatnonzero(np.all(center>=mins-1e-10*scale,axis=1)&np.all(center<=maxs+1e-10*scale,axis=1));owners=[]  #: Use broad-phase boxes only to shortlist candidates.
            for i in candidates:  #: Evaluate each possible coarse containing cell.
                bary=1+np.sum(grads[i][None,:,:]*(cell[:,None,:]-vertices[i][None,:,:]),axis=2)  #: Evaluate all four actual coarse barycentric functions at all four fine vertices.
                if np.min(bary)>=-1e-8 and old[i][1]==tag:owners.append(int(i))  #: Require complete containment and identical original source ownership.
            if len(owners)!=1:raise ValueError('Fine cell lacks a unique matching coarse parent')  #: Reject crossing or nonnested geometry before any polynomial comparison.
            parents.append(owners[0])  #: Retain exact parent identities for complete integration.
    covered=np.zeros(len(old));volumes=np.asarray([tetra_geometry(key)[0] for key,_ in old]);fine_volumes=np.asarray([tetra_geometry(key)[0] for key,_ in new])  #: Independently measure all old and new physical cell volumes in m3.
    for i,v in zip(parents,fine_volumes):  #: Accumulate fine volumes under the independently recovered original parent.
        if i>=0:covered[i]+=v  #: Require every old physical volume to be fully covered once.
    defect=float(np.max(np.abs(covered/volumes-1)))  #: Compute worst parent volume coverage discrepancy, independently of aggregate cube volume.
    if defect>1e-9:raise ValueError('Incomplete original magnetic parent coverage')  #: Reject lost or duplicated parent volume.
    return parents,dict(mode=mode,source_sha256=fingerprint(first['source']),first_boundary=a,second_boundary=b,max_relative_parent_volume_error=defect,first_cells=len(old),second_cells=len(new),outside_cells=parents.count(-1))  #: Preserve the actual geometry evidence including exterior-only added cells.


def compare_polynomial(first,one,second,two,mode,rule=4):  #: Integrate the complete interlevel B norm and its Galerkin energy identity diagnostic.
    q,w=simplex_rule(rule);check_binding(first,one);check_binding(second,two);before=fingerprint((first,one,second,two))  #: Validate exact accepted result identities and quadrature before evaluating fields.
    if mode=='p' and one['order']>=two['order'] or mode in ('h','domain') and one['order']!=two['order']:raise ValueError('p requires increasing order; h/domain require the same order')  #: Isolate polynomial enrichment from mesh and boundary changes.
    parents,proof=parent_map(first,second,mode);sa,pa=restore_native(first,one);sb,pb=restore_native(second,two);mesh=second['mesh'];nodes=mesh['nodes'];delta=[];outer=[];energy_a=[];energy_b=[];cross=[]  #: Replay each complete accepted coefficient vector, checking centroids and physical energy independently.
    for j,(cell,i) in enumerate(zip(mesh['elements'],parents,strict=True)):  #: Integrate each genuine second-mesh cell exactly once.
        v=np.asarray([nodes[k] for k in cell]);volume=tetra_geometry(v)[0];points=q@v;fb=sb(j,points);fa=sa(i,points) if i>=0 else np.zeros_like(fb);weight=volume*w/(2*MU0)  #: Evaluate full owning-cell fields; use zero extension only on actual added exterior air.
        if fa.shape!=fb.shape or not np.isfinite(fa).all() or not np.isfinite(fb).all():raise ValueError('Invalid polynomial vector samples')  #: Fail closed on missing, nonfinite or incompatible replay arrays.
        d=float(weight@np.sum((fb-fa)**2,axis=1));delta.append(d if i>=0 else 0.);outer.append(d if i<0 else 0.);energy_a.append(float(weight@np.sum(fa*fa,axis=1)));energy_b.append(float(weight@np.sum(fb*fb,axis=1)));cross.append(float(weight@np.sum(fa*fb,axis=1)))  #: Integrate interior difference, outer field, both absolute physical energies and the bilinear cross term in joules.
    ea,eb=math.fsum(energy_a),math.fsum(energy_b);inside,outside=math.fsum(delta),math.fsum(outer);diff=inside+outside;increment=two['energy_J']-one['energy_J'];scale=max(abs(ea),abs(eb),1e-30)  #: Reduce all actual volume integrals and separate observed squared norm from stored energy change.
    if max(abs(ea-one['energy_J']),abs(eb-two['energy_J']))/scale>1e-8 or fingerprint((first,one,second,two))!=before:raise ValueError('Volume energy or immutable accepted field identity mismatch')  #: Reject incomplete quadrature, invalid coefficient replay or mutated inputs.
    return dict(geometry=proof,rule=rule,first_replay=pa,second_replay=pb,first_integrated_energy_J=ea,second_integrated_energy_J=eb,inner_difference_energy_J=inside,outer_difference_energy_J=outside,difference_energy_J=diff,cross_energy_J=math.fsum(cross),energy_increment_J=increment,relative_nested_identity_defect=abs(diff-increment)/max(diff,abs(increment),1e-30),relative_B_norm_change=math.sqrt(diff/eb) if eb else None,certified_error_bound=False)  #: Export observed full-field interlevel norm and conditional nested Galerkin check, not an absolute continuum error bound.
