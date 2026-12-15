"""QA-only fixed-interior rectangular exterior shells and zero-extension field accounting."""
import copy,itertools,math  #: Preserve caller-owned solved currents and construct explicit physical exterior shells.
from collections import Counter  #: Recover every exterior face from actual tetrahedral incidence.
from engine.mesh import tetra_geometry  #: Independently measure SI cell volumes and constant-field energies.
from tools.rectangular_loop import audit_current  #: Reject open or physically incompatible finite rectangular current sources.
from tools.rectangular_refinement import check_binding  #: Require the actual accepted field to match its complete source/mesh snapshot.
from tools.loop_domain import fingerprint,cell_keys  #: Compare complete solved currents and exact physical tetrahedral identities.


def shell_frame(source,planes):  #: Add explicit Cartesian air planes while retaining the original finite-current cells exactly.
    audit_current(source);before=fingerprint(source);planes=list(planes);spec=source['input'];length=spec['length_m'];thickness=spec['thickness_m']  #: Validate closure and retain the entire previously solved current without a new conduction solve.
    if not 1<=len(planes)<=5 or any(type(x) not in (int,float) or not math.isfinite(x) or not 3*max(length,thickness)<=x<=2 for x in planes) or any(b<=a for a,b in zip(planes,planes[1:])):raise ValueError('Use1..5finite strictly increasing exterior planes outside3max(L,T)')  #: Reject booleans, moved/ambiguous shell controls and unsupported domain budgets before mesh allocation.
    xy=sorted({float(p[0]) for p in source['mesh']['nodes_m']}|{s*x for x in planes for s in (-1,1)});zs=sorted({-thickness/2,thickness/2,-length,length}|{s*x for x in planes for s in (-1,1)});nx,nz=len(xy),len(zs)  #: Preserve every source coordinate and both existing near-source axial air planes.
    if 6*(nx-1)**2*(nz-1)>30000:raise ValueError('Shell mesh exceeds30000tet QA budget')  #: Retain existing physical study limits rather than raising native solve ceilings.
    nodes=[(x,y,z) for z in zs for y in xy for x in xy];lookup={tuple(p):i for i,p in enumerate(nodes)};source_keys={};cells=[];tags=[];faces=Counter()  #: Build a complete filled box with one physical identity for coincident seam coordinates.
    for t,cell in enumerate(source['mesh']['tetrahedra']):  #: Bind each exact original finite-current tetrahedron without centroid or nearest-cell interpolation.
        key=tuple(sorted(tuple(source['mesh']['nodes_m'][i]) for i in cell))  #: Preserve every physical vertex despite distinct high/low electrical seam labels.
        if key in source_keys:raise ValueError('Duplicate physical current cell')  #: Refuse multiple source owners for the same physical volume.
        source_keys[key]=t  #: Retain the exact conservative-current parent index.
    for k in range(nz-1):  #: Fill axial conductor and air slabs without stretching or replacing inner cells.
        for j in range(nx-1):  #: Retain every Cartesian y interval, including the complete finite return and central hole.
            for i in range(nx-1):  #: Add only explicitly declared exterior x intervals around the unchanged inner grid.
                for order in itertools.permutations(range(3)):  #: Preserve the same six-tetrahedron Freudenthal partition on every physical brick.
                    q=[i,j,k];cell=[lookup[(xy[q[0]],xy[q[1]],zs[q[2]])]]  #: Begin a complete source-compatible physical tetrahedron.
                    for axis in order:q[axis]+=1;cell.append(lookup[(xy[q[0]],xy[q[1]],zs[q[2]])])  #: Traverse physical vertices using the same orientation-independent cell set.
                    key=tuple(sorted(nodes[v] for v in cell));cells.append(cell);tags.append(source_keys.get(key,-1));faces.update(tuple(sorted(f)) for f in itertools.combinations(cell,3))  #: Assign exact source ownership and derive genuine internal/exterior faces from topology.
    if sorted(t for t in tags if t>=0)!=list(range(len(source_keys))) or any(v>2 for v in faces.values()) or fingerprint(source)!=before:raise ValueError('Source coverage, topology or caller identity changed')  #: Reject lost/duplicated source cells and caller mutations before returning a frame.
    return dict(format='magnetics-studio.loop-transfer/1',input=dict(air_half_extent_m=planes[-1]),qa_shell_planes_m=planes,source=copy.deepcopy(source),mesh=dict(nodes=nodes,elements=cells,copper_source_cell=tags,boundary_faces=[f for f,v in faces.items() if v==1]))  #: Separate physical boundary metadata from the explicit mesh-only exterior-plane recipe.


def check_shell_extension(base,outer):  #: Prove unchanged current and every complete original inner tetrahedron before comparing domains.
    if fingerprint(base['source'])!=fingerprint(outer['source']):raise ValueError('Solved current changed')  #: Exclude excitation/reconstruction/geometry/reference changes from discrete domain sensitivity.
    a,b=base.get('qa_shell_planes_m'),outer.get('qa_shell_planes_m')  #: Require explicit reproducible nested plane recipes for these supported structured frames.
    if not isinstance(a,list) or not isinstance(b,list) or len(b)<=len(a) or b[:len(a)]!=a or base['input']['air_half_extent_m']!=a[-1] or outer['input']['air_half_extent_m']!=b[-1] or any(type(x) not in (int,float) or not math.isfinite(x) for x in b) or any(y<=x for x,y in zip(b,b[1:])):raise ValueError('Require an increasing retained shell prefix and larger outer boundary')  #: Refuse stretched/moved old planes, false boundary labels and non-expanding comparisons.
    old,new=cell_keys(base['mesh']),cell_keys(outer['mesh'])  #: Include source ownership as well as all four physical vertices in every identity.
    if len(set(old))!=len(old) or len(set(new))!=len(new) or not set(old)<=set(new):raise ValueError('Inner tetrahedron changed or duplicated')  #: Require every old conductor and air cell exactly once, not merely equal total volume.
    added=set(new)-set(old);limit=a[-1]  #: Isolate all new shell tetrahedra from the unchanged original inner box.
    if any(tag!=-1 or all(-limit<x<limit for point in key for x in point) for key,tag in added):raise ValueError('Added cell carries current or lies in original interior')  #: Keep new cells as zero-current exterior air rather than changing the original physical partition.
    old_volume=math.fsum(tetra_geometry(key)[0] for key,_ in old);new_volume=math.fsum(tetra_geometry(key)[0] for key,_ in new)  #: Independently integrate both actual complete physical domains in cubic metres.
    if abs(old_volume/(2*a[-1])**3-1)>1e-10 or abs(new_volume/(2*b[-1])**3-1)>1e-10:raise ValueError('Physical cube volume does not match boundary metadata')  #: Reject missing shell volume and misleading declared finite boundaries.
    expected=list(range(len(base['source']['mesh']['tetrahedra'])))  #: Enumerate every original finite-current cell for exact ownership coverage.
    if sorted(tag for _,tag in new if tag>=0)!=expected:raise ValueError('Source coverage changed')  #: Refuse omitted or repeated copper even if its source snapshot remains intact.
    return dict(source_sha256=fingerprint(base['source']),retained_tetrahedra=len(old),added_air_tetrahedra=len(added),old_volume_m3=old_volume,new_volume_m3=new_volume,unchanged_inner_geometry=True)  #: Export explicit discrete common-mesh evidence without claiming continuum boundary convergence.


def compare_zero_extension(base,first,outer,second):  #: Integrate the exact constant-field difference after zero-extending the smaller-box field.
    if first.get('order')!=0 or second.get('order')!=0:raise ValueError('Zero-extension accounting requires native order zero')  #: Refuse higher-order centroid samples as a complete volume field.
    check_binding(base,first);check_binding(outer,second);proof=check_shell_extension(base,outer)  #: Require accepted-result identity and full physical source/interior preservation before any energy comparison.
    inventories=[]  #: Validate full finite signed cell fields and independently recompute their physical magnetic energies.
    for frame,result in ((base,first),(outer,second)):  #: Check both actual field inventories independently of their success labels.
        keys=cell_keys(frame['mesh']);vectors=result['B_at_cell_centroids_T']  #: Match each full constant-cell vector to its exact physical tetrahedron and source owner.
        if len(vectors)!=len(keys) or any(len(v)!=3 or any(not math.isfinite(x) for x in v) for v in vectors):raise ValueError('Complete finite cell fields required')  #: Refuse stale/nonfinite/missing field arrays before integration.
        cells={key:(tetra_geometry(key[0])[0],vector) for key,vector in zip(keys,vectors)};energy=math.fsum(v*sum(x*x for x in b) for v,b in cells.values())/(8*math.pi*1e-7)  #: Integrate B squared/(2mu0) over every genuine physical cell, without a gauge-energy term.
        if not math.isfinite(result['energy_J']) or abs(result['energy_J']-energy)>1e-9*max(energy,1e-30):raise ValueError('Stored energy differs from complete field integral')  #: Reject an altered physical energy even if a synthetic integrity receipt was updated.
        inventories.append(cells)  #: Retain independently validated physical volumes and signed vectors.
    old,new=inventories;inside=math.fsum(v*sum((b[d]-old[key][1][d])**2 for d in range(3)) for key,(v,b) in new.items() if key in old);outside=math.fsum(v*sum(x*x for x in b) for key,(v,b) in new.items() if key not in old)  #: Integrate exact inner vector change and actual outer-shell field energy separately.
    delta=(inside+outside)/(8*math.pi*1e-7);change=second['energy_J']-first['energy_J'];defect=abs(delta-change)/max(abs(delta),abs(change),1e-30)  #: Compare the zero-extension squared norm with the actual nested-discrete-space energy increment.
    return dict(proof=proof,inside_difference_energy_J=inside/(8*math.pi*1e-7),outside_field_energy_J=outside/(8*math.pi*1e-7),zero_extension_difference_energy_J=delta,energy_increment_J=change,relative_nested_energy_defect=defect,relative_zero_extension_B_norm=math.sqrt(delta/second['energy_J']) if second['energy_J'] else None,certified_error_bound=False)  #: Separate exact discrete accounting from unknown infinite-domain/local/source accuracy.
