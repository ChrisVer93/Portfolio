"""QA-only exact multi-slab finite-current to native rectangular magnetic frame."""
import copy,itertools,math  #: Preserve caller-owned source and construct a complete finite air/copper partition.
from collections import Counter  #: Derive actual incidence instead of trusting a nominal boundary label.
from tools.oriented_current import orientation_geometry  #: Require actual physical source surfaces, volume, traces and shape.
from tools.loop_domain import fingerprint,cell_keys  #: Bind complete solved currents and physical tetrahedral cell/owner identities.
from tools.probe_air_refinement import box_boundary  #: Check all six actual outer faces, topology and SI cube volume independently.
from engine.loop_adaptive import bind_source  #: Recover each full physical transfer cell's source parent without nearest-cell interpolation.


def oriented_frame(source,planes):  #: Construct an exact native transfer mesh for every supported axial source orientation.
    geometry=orientation_geometry(source);before=fingerprint(source);spec=source['input'];length=spec['length_m'];thickness=spec['thickness_m'];m=spec['axial_cells'];n=spec['n'];pattern=spec.get('axial_pattern','uniform')  #: Validate the solved finite closed current before interpreting explicit mesh controls.
    if type(n) is not int or n not in (1,2,4) or type(m) is not int or m not in (1,2,4) or pattern not in ('uniform','reverse','mirror','alternating') or (m==1 and pattern in ('mirror','alternating')):raise ValueError('Unsupported oriented source recipe')  #: Refuse unsupported/ambiguous labels rather than silently choose another physical mesh.
    if not isinstance(planes,(list,tuple)) or not 1<=len(planes)<=5 or any(type(x) not in (int,float) or not math.isfinite(x) or not 3*max(length,thickness)<=x<=2 for x in planes) or any(b<=a for a,b in zip(planes,planes[1:])):raise ValueError('Use1..5finite strictly increasing exterior planes outside3max(L,T)')  #: Preserve existing shell and resource bounds before allocating any native mesh.
    xy_source=[length*i/n for i in range(-2*n,2*n+1)];z_source=[thickness*(k/m-.5) for k in range(m+1)];nodes_s=source['mesh']['nodes_m']  #: Reconstruct the exact source's physical Cartesian planes from its declared SI recipe.
    if any(sorted({p[d] for p in nodes_s})!=xy_source for d in (0,1)) or sorted({p[2] for p in nodes_s})!=z_source:raise ValueError('Actual source planes differ from recipe')  #: Check every actual coordinate plane, rather than trusting metadata or stretching source cells.
    xy=sorted(set(xy_source)|{s*x for x in planes for s in (-1,1)});zs=sorted(set(z_source)|{-length,length}|{s*x for x in planes for s in (-1,1)});nx,nz=len(xy),len(zs)  #: Preserve all actual source thickness and surrounding fixed near-air planes.
    if thickness>=2*length or len(source['mesh']['tetrahedra'])>1536 or 6*(nx-1)**2*(nz-1)>30000:raise ValueError('Unsupported near-air planes,1536source or30000tet QA budget')  #: Keep near-air planes outside copper and enforce the original independent binding and native mesh budgets before construction.
    slab_index={(a,b):k for k,(a,b) in enumerate(zip(z_source,z_source[1:]))}  #: Identify source slabs by exact physical bounding plane pairs instead of fuzzy midpoint decisions.
    nodes=[(x,y,z) for z in zs for y in xy for x in xy];lookup={tuple(p):i for i,p in enumerate(nodes)};source_keys={};cells=[];tags=[];faces=Counter()  #: Weld coincident electrical seam nodes only in the magnetostatic geometry and allocate a detached partition.
    for t,cell in enumerate(source['mesh']['tetrahedra']):  #: Bind all original current tetrahedra without reconstructing or transferring the current arrays.
        key=tuple(sorted(tuple(nodes_s[v]) for v in cell))  #: Compare complete physical vertices independent of source node numbering.
        if key in source_keys:raise ValueError('Duplicate physical source tetrahedron')  #: Reject ambiguous source ownership.
        source_keys[key]=t  #: Retain exact original parent identity.
    for k in range(nz-1):  #: Choose one conforming diagonal orientation for each whole physical axial layer, including its surrounding air.
        slab=slab_index.get((zs[k],zs[k+1]));direction=-1 if slab is not None and (pattern=='reverse' or (pattern=='mirror' and slab>=m//2) or (pattern=='alternating' and slab%2)) else 1  #: Reflect only the declared original physical slabs; outside layers retain original orientation.
        for j in range(nx-1):  #: Fill the entire y extent including air hole and return arms.
            for i in range(nx-1):  #: Fill the entire x extent at the same exact source planes.
                for order in itertools.permutations(range(3)):  #: Cover each rectangular brick with six complete Freudenthal tetrahedra.
                    q=[i,j,k if direction==1 else k+1];cell=[lookup[(xy[q[0]],xy[q[1]],zs[q[2]])]]  #: Start each reflected or ordinary cell at the corresponding corner.
                    for axis in order:q[axis]+=direction if axis==2 else 1;cell.append(lookup[(xy[q[0]],xy[q[1]],zs[q[2]])])  #: Match every physical source tetrahedron using the source slab's exact diagonal.
                    key=tuple(sorted(nodes[v] for v in cell));cells.append(cell);tags.append(source_keys.get(key,-1));faces.update(tuple(sorted(f)) for f in itertools.combinations(cell,3))  #: Preserve complete source owner and independently recover genuine face incidence.
    if sorted(t for t in tags if t>=0)!=list(range(len(source_keys))) or any(v>2 for v in faces.values()) or fingerprint(source)!=before:raise ValueError('Physical source coverage, topology or caller identity changed')  #: Reject missing/duplicate source cells, nonmanifold faces and mutation.
    frame=dict(format='magnetics-studio.loop-transfer/1',input=dict(air_half_extent_m=planes[-1]),qa_shell_planes_m=list(planes),source=copy.deepcopy(source),mesh=dict(nodes=nodes,elements=cells,copper_source_cell=tags,boundary_faces=[f for f,v in faces.items() if v==1]))  #: Preserve exact source and mesh in the original native transfer schema.
    boundary=box_boundary(frame);recovered,binding=bind_source(source,frame['mesh'])  #: Independently verify physical cube boundary/volume and complete source-parent geometry before native assembly.
    if recovered!=tags or len(set(cell_keys(frame['mesh'])))!=len(cells) or fingerprint(source)!=before:raise ValueError('Independent source ownership or cell inventory changed')  #: Reject inconsistent geometric transfer or duplicate volume even if nominal cell counts agree.
    return frame,dict(source_sha256=before,source_geometry=geometry,boundary=boundary,source_binding=binding,exact_copper_cells=len(source_keys),pattern=pattern)  #: Return explicit geometry/ownership proof, not a statement of magnetic accuracy.
