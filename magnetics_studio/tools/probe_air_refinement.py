"""QA-only geometry-targeted air refinement with fixed source, boundary and observer."""
import copy,itertools,math  #: Preserve detached source snapshots and evaluate physical boundary and mesh measures.
from collections import Counter  #: Recover complete tetrahedral face incidence independently of stored exterior labels.
from engine.mesh import tetra_geometry,cross,dot,sub  #: Use exact affine SI tetrahedra and triangular physical areas.
from engine.loop_adaptive import refine_frame,residual_indicators  #: Reuse genuine Netgen conformity refinement and the existing uncalibrated residual diagnostic.
from tools.volume_probe import average_bound  #: Require complete zero-current-air volume probes on the actual accepted native field.
from tools.rectangular_refinement import check_binding  #: Reject stale source/mesh/field snapshots before selecting refinement cells.
from tools.loop_domain import fingerprint  #: Bind complete caller-owned source, mesh and result data without changing saved evidence.


def box_boundary(frame):  #: Independently verify the actual complete fixed rectangular exterior and domain volume.
    mesh=frame['mesh'];nodes=mesh['nodes'];cells=mesh['elements'];extent=frame['input']['air_half_extent_m'];owners=Counter();areas=[[] for _ in range(6)]  #: Recover physical geometry and the declared finite-box half extent in metres.
    if type(extent) not in (int,float) or not math.isfinite(extent) or extent<=0 or not 1<=len(cells)<=30000:raise ValueError('Finite bounded probe-study box required')  #: Bound geometry work and reject ambiguous/nonfinite/invalid domains.
    if any(len(p)!=3 or any(not math.isfinite(x) or abs(x)>extent*(1+1e-11) for x in p) for p in nodes):raise ValueError('Mesh escaped finite physical box')  #: Reject moved/nonfinite vertices before physical volume integration.
    if any(len(c)!=4 or len(set(c))!=4 or any(type(v) is not int or not 0<=v<len(nodes) for v in c) for c in cells):raise ValueError('Invalid tetrahedral topology')  #: Require finite four-vertex cells with valid explicit node identities.
    for cell in cells:owners.update(tuple(sorted(f)) for f in itertools.combinations(cell,3))  #: Recover every actual interior and exterior face from the complete volume inventory.
    boundary=[tuple(sorted(f)) for f in mesh['boundary_faces']]  #: Interpret stored exterior labels independently of native traversal order.
    if any(n>2 for n in owners.values()) or len(set(boundary))!=len(boundary) or set(boundary)!={f for f,n in owners.items() if n==1}:raise ValueError('Physical exterior topology changed')  #: Reject cracks, missing/duplicate boundary triangles and nonmanifold volume adjacency.
    for face in boundary:  #: Verify that each genuine exterior triangle occupies exactly one declared physical cube plane.
        points=[nodes[v] for v in face];planes=[2*d+s for d in range(3) for s,sign in enumerate((-1,1)) if all(abs(p[d]-sign*extent)<=extent*1e-11 for p in points)];normal=cross(sub(points[1],points[0]),sub(points[2],points[0]));area=math.sqrt(dot(normal,normal))/2  #: Measure the actual triangular area in m2 and its possible cube-face ownership.
        if len(planes)!=1 or not math.isfinite(area) or area<=0:raise ValueError('Exterior face is not one positive cube-plane triangle')  #: Reject degenerate triangles and hidden interior boundaries or boundary movement.
        areas[planes[0]].append(area)  #: Retain all six physical face-area sums independently of orientation.
    sums=[math.fsum(a) for a in areas];area_defect=max(abs(a/(4*extent**2)-1) for a in sums);volume=math.fsum(tetra_geometry([nodes[v] for v in c])[0] for c in cells);volume_defect=abs(volume/(8*extent**3)-1)  #: Independently compare every physical cube face and total volume with their analytical SI measures.
    if area_defect>1e-9 or volume_defect>1e-10:raise ValueError('Physical box face area or volume changed')  #: Do not conceal an incomplete or overlapping inventory with a boundary success label.
    return dict(half_extent_m=extent,face_areas_m2=sums,volume_m3=volume,max_relative_face_area_defect=area_defect,relative_volume_defect=volume_defect)  #: Record actual fixed-boundary evidence under the valid nonoverlapping FEM-mesh assumption.


def probe_air_plan(frame,solution,boxes,halo=1):  #: Select positive probe-intersection cells and explicit face-neighbour air layers.
    if type(halo) is not int or not 0<=halo<=2 or not isinstance(boxes,list) or not 1<=len(boxes)<=3:raise ValueError('Use1..3probe boxes and integer halo0..2')  #: Reject ambiguous controls before field binding, geometry clipping or compiled refinement.
    if solution.get('order')!=0:raise ValueError('Probe-air refinement requires native order zero')  #: Keep higher-order centroid summaries outside the complete constant-field observation/diagnostic contract.
    binding=check_binding(frame,solution);boundary=box_boundary(frame);probes=[average_bound(frame,solution,b) for b in boxes];mesh=frame['mesh'];seed={i for p in probes for i in p['cell_indices']};marked=set(seed);faces={}  #: Validate exact accepted-result identity, fixed cube and wholly-air complete physical observations.
    for i,cell in enumerate(mesh['elements']):  #: Recover face adjacency without nearest-centroid geometric guesses.
        for face in itertools.combinations(cell,3):faces.setdefault(tuple(sorted(face)),[]).append(i)  #: Retain the actual neighbours across each complete physical triangular face.
    neighbours=[set() for _ in mesh['elements']]  #: Build bounded cell-to-cell adjacency for explicit local halo expansion.
    for owners in faces.values():  #: Use only genuine shared faces, not edge or vertex contact.
        if len(owners)==2:a,b=owners;neighbours[a].add(b);neighbours[b].add(a)  #: Connect the two actual cells sharing one interior triangle.
    for _ in range(halo):marked.update(i for j in tuple(marked) for i in neighbours[j] if mesh['copper_source_cell'][i]<0)  #: Add one snapshot-based air layer per declared halo step, excluding source copper from explicit marks.
    if any(mesh['copper_source_cell'][i]>=0 for i in marked):raise ValueError('Explicit probe-air marks include copper')  #: Require a genuinely air-only prescribed mark set before native conformity closure.
    residual=residual_indicators(frame,solution);total=math.fsum(residual);selected=math.fsum(residual[i] for i in marked)  #: Measure the existing actual residual share only as a diagnostic, not as this geometric selection criterion.
    if any(not math.isfinite(x) or x<0 for x in residual):raise ValueError('Finite nonnegative residual diagnostic required')  #: Reject invalid diagnostics instead of reporting a plausible residual fraction.
    return dict(frame_sha256=binding['frame_sha256'],solution_sha256=binding['solution_sha256'],source_sha256=fingerprint(frame['source']),boxes_m=copy.deepcopy(boxes),halo=halo,probe_seed_cells=sorted(seed),marked_cells=sorted(marked),marked_copper_cells=0,marked_residual_fraction=selected/total if total else None,boundary=boundary,selection='Geometric probe cells plus face-adjacent air halo; no reliability/stopping claim')  #: Retain exact physically selected cells, observer controls and diagnostic scope for reproducibility.


def refine_probe_air(frame,solution,boxes,halo=1):  #: Refine an accepted local-air plan using the unchanged established mesher and current transfer.
    before=fingerprint((frame,solution));plan=probe_air_plan(frame,solution,boxes,halo);candidate,source_proof=refine_frame(frame,set(plan['marked_cells']))  #: Use a detached real Netgen refinement and independent original-source-parent volume/affine binding.
    if len(candidate['mesh']['elements'])>30000:raise ValueError('Probe study exceeds30000tet measurement budget')  #: Refuse an oversized unsolved candidate without increasing observation or production solve ceilings.
    candidate=copy.deepcopy(candidate);boundary=box_boundary(candidate)  #: Detach the existing adapter's shared source reference and recheck the entire genuine refined exterior.
    if fingerprint((frame,solution))!=before or fingerprint(candidate['source'])!=plan['source_sha256'] or candidate['input']!=frame['input'] or boundary['half_extent_m']!=plan['boundary']['half_extent_m']:raise ValueError('Refinement changed caller, solved current or physical boundary')  #: Preserve the complete source/discretisation snapshot, physical boundary metadata and caller-owned accepted data.
    plan.update(source_binding=source_proof,refined_boundary=boundary,copper_children_before=sum(i>=0 for i in frame['mesh']['copper_source_cell']),copper_children_after=sum(i>=0 for i in candidate['mesh']['copper_source_cell']))  #: Disclose actual copper child counts, including conformity-induced splits despite air-only explicit marks.
    return candidate,plan  #: Return only checked geometry and mark evidence; the candidate still requires a genuine native solve before acceptance.
