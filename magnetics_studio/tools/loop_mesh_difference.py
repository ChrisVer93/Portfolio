"""QA-only exact interlevel B norm for nested, order-zero finite-current meshes."""
import math  #: Sum physical integrals stably and report finite normalized field differences.
from engine.mesh import tetra_geometry  #: Recover physical SI volumes and affine barycentric gradients independently of native coefficient numbering.
from tools.loop_domain import fingerprint  #: Require an identical complete solved-current snapshot across both magnetic solves.


def compare_nested(coarse,first,fine,second):  #: Measure an interlevel field change without claiming the unknown infinite-mesh error.
    import numpy as np  #: Perform bounded physical containment searches over complete tetrahedra.
    if first.get('order')!=0 or second.get('order')!=0:raise ValueError('Exact constant-field comparison requires native order zero')  #: Prevent higher-order centroid samples from being mislabelled as an exact volume norm.
    if fingerprint(coarse['source'])!=fingerprint(fine['source']):raise ValueError('Solved current changed')  #: Exclude source reconstruction, excitation and faceting changes from a mesh-only comparison.
    for key in ('radial_air_m','axial_air_m','hole_cells'):  #: Fix every physical exterior plane and central-hole partition setting.
        if coarse['input'][key]!=fine['input'][key]:raise ValueError('Magnetic domain changed')  #: Keep boundary movement separate from refinement effects.
    points=[];fields=[];geometries=[]  #: Validate complete physical cell and field inventories before integrating.
    for frame,solution in ((coarse,first),(fine,second)):  #: Inspect both accepted solves independently.
        mesh=frame['mesh'];nodes=np.asarray(mesh['nodes'],dtype=float);cells=mesh['elements'];vectors=np.asarray(solution['B_at_cell_centroids_T'],dtype=float)  #: Read actual physical vertices and complete constant curl fields in tesla.
        if nodes.ndim!=2 or nodes.shape[1]!=3 or not np.isfinite(nodes).all() or vectors.shape!=(len(cells),3) or not np.isfinite(vectors).all():raise ValueError('Finite complete geometry and B vectors required')  #: Reject stale, missing and nonfinite fields or coordinates.
        if len(cells)>30000:raise ValueError('Comparison exceeds 30000-cell QA budget')  #: Bound the independent all-parent containment search without raising production solve budgets.
        if any(len(c)!=4 or any(type(i) is not int or not 0<=i<len(nodes) for i in c) or len(set(c))!=4 for c in cells):raise ValueError('Invalid tetrahedral indices')  #: Reject invalid physical topology before indexing arrays.
        p=nodes[np.asarray(cells)];keys=[tuple(sorted(tuple(v) for v in cell)) for cell in p]  #: Identify complete tetrahedra through physical coordinates rather than reordered node IDs.
        if len(set(keys))!=len(keys):raise ValueError('Duplicate physical tetrahedron')  #: Do not let duplicated cells masquerade as conserved volume coverage.
        geometry=[tetra_geometry(cell) for cell in p];points.append(p);fields.append(vectors);geometries.append(geometry)  #: Independently evaluate positive physical volumes and barycentric gradients.
        energy=solution.get('energy_J');integral=math.fsum(v*float(np.dot(b,b)) for (v,_),b in zip(geometry,vectors))/(8*math.pi*1e-7)  #: Recompute each accepted constant-field physical energy independently of stored solver labels.
        if type(energy) not in (int,float) or not math.isfinite(energy) or energy<0 or abs(energy-integral)>1e-9*max(integral,1e-30):raise ValueError('Stored energy does not match the complete constant field')  #: Reject stale, negative or nonfinite energy values before the nested Galerkin check.
    old,new=points;mins,maxs=old.min(axis=1),old.max(axis=1);grads=np.asarray([g for _,g in geometries[0]]);scale=float(np.max(maxs-mins));covered=np.zeros(len(old));parents=[];differences=[];norms=[]  #: Prepare bounded broad-phase tests and exact child-volume accounting for every coarse parent.
    for cell,vector,(volume,_) in zip(new,fields[1],geometries[1],strict=True):  #: Integrate every genuine fine magnetic cell exactly once.
        center=cell.mean(axis=0);candidates=np.flatnonzero(np.all(center>=mins-1e-10*scale,axis=1)&np.all(center<=maxs+1e-10*scale,axis=1));owners=[]  #: Use boxes only to shortlist possible parent tetrahedra.
        for i in candidates:  #: Require full fine-cell containment in one original affine parent.
            bary=1+np.sum(grads[i][None,:,:]*(cell[:,None,:]-old[i][None,:,:]),axis=2)  #: Evaluate all four coarse barycentric coordinates at all four fine vertices.
            if np.min(bary)>=-1e-8:owners.append(int(i))  #: Accept only a wholly contained child, never nearest-centroid transfer.
        if len(owners)!=1:raise ValueError('Fine cell lacks one complete coarse parent')  #: Reject crossing, overlapping, escaped or nonnested physical meshes.
        i=owners[0];covered[i]+=volume;parents.append(i);differences.append(volume*float(np.dot(vector-fields[0][i],vector-fields[0][i])));norms.append(volume*float(np.dot(vector,vector)))  #: Integrate exact piecewise-constant vector differences and the fine-field norm in T²m³.
    volumes=np.asarray([v for v,_ in geometries[0]]);coverage=float(np.max(np.abs(covered/volumes-1)))  #: Check complete volume coverage independently for every original magnetic cell.
    if coverage>1e-9:raise ValueError('Coarse magnetic volume coverage changed')  #: Reject lost air or conductor volume even if total domain volume happens to match.
    delta=math.fsum(differences)/(8*math.pi*1e-7);norm=math.fsum(norms)/(8*math.pi*1e-7)  #: Convert half squared B norms to joules using the unchanged vacuum permeability.
    energy_change=second['energy_J']-first['energy_J'];denominator=max(abs(delta),abs(energy_change),1e-30)  #: Separate a physical interlevel change from the two stored physical energy integrals.
    return dict(source_sha256=fingerprint(coarse['source']),coarse_cells=len(old),fine_cells=len(new),parent_indices=parents,max_relative_parent_volume_error=coverage,difference_energy_J=delta,fine_field_energy_J=norm,relative_interlevel_B_norm=math.sqrt(delta/norm) if norm else None,energy_increment_J=energy_change,relative_nested_energy_defect=abs(delta-energy_change)/denominator,certified_error_bound=False,used_for_marking=False)  #: Export exact order-zero accounting and an empirical Galerkin identity check without a true-error or adaptive stopping claim.
