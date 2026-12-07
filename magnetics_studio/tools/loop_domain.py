"""QA-only nested exterior-domain frames with an immutable solved current."""
import copy,hashlib,json,math  #: Detach requests, fingerprint complete solved current data and validate finite exterior coordinates.
from engine.loop_fem import fit_mesh  #: Reuse the actual source-conforming tetrahedral air-domain builder.


def fingerprint(value):  #: Identify complete solved source data with stable JSON encoding.
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()  #: Include source geometry, reconstructed currents, excitation and saved references in the identity.


def cell_keys(mesh):  #: Identify physical tetrahedra independently of domain-dependent node numbering.
    return [(tuple(sorted(tuple(mesh['nodes'][i]) for i in t)),s) for t,s in zip(mesh['elements'],mesh['copper_source_cell'],strict=True)]  #: Preserve exact coordinates and original conductor-cell ownership together.


def check_extension(base,frame):  #: Reject changed currents, removed inner cells and added source-bearing cells before accepting boundary sensitivity.
    if fingerprint(base['source'])!=fingerprint(frame['source']):raise ValueError('Solved source changed')  #: Prevent source normalization or faceting changes from entering a boundary-only comparison.
    for key in ('radial_air_m','axial_air_m'):  #: Require nested exterior planes in both physical directions.
        a,b=base['input'][key],frame['input'][key]  #: Inspect actual builder input rather than display geometry.
        if b[:len(a)]!=a or any(not math.isfinite(v) for v in b) or any(y<=x for x,y in zip(b,b[1:])):raise ValueError('Exterior planes must retain the original increasing prefix')  #: Reject shrinking, moved or invalid shell planes.
    if base['input']['hole_cells']!=frame['input']['hole_cells']:raise ValueError('Inner-hole mesh changed')  #: Keep the source-adjacent interior partition identical.
    old,new=cell_keys(base['mesh']),cell_keys(frame['mesh'])  #: Compare each tetrahedron by physical vertices and its exact source index.
    if len(set(old))!=len(old) or len(set(new))!=len(new) or not set(old)<=set(new):raise ValueError('Inner mesh changed or duplicated')  #: Require every old air and conductor cell exactly once in the expanded domain.
    added=set(new)-set(old)  #: Isolate only newly appended physical cells.
    if any(s!=-1 for _,s in added):raise ValueError('New exterior cell carries current')  #: Enforce zero impressed current throughout every added exterior shell.
    expected=list(range(len(base['source']['mesh']['tetrahedra'])))  #: Enumerate every original recovered-current cell.
    if sorted(s for _,s in new if s>=0)!=expected:raise ValueError('Source coverage changed')  #: Reject lost, repeated or unmapped current cells even if the complete source snapshot is unchanged.
    return dict(source_sha256=fingerprint(frame['source']),retained_tetrahedra=len(old),added_air_tetrahedra=len(added),source_cells=len(expected),exact_inner_geometry=True)  #: Record the explicit common-mesh/current proof alongside actual numerical measurements.


def extend_domain(base,radial,axial):  #: Build a detached magnetic frame from one already solved current without solving that current again.
    spec=copy.deepcopy(base['input']);spec['radial_air_m']=list(radial);spec['axial_air_m']=list(axial)  #: Preserve every excitation and inner-hole setting while selecting exterior shell coordinates.
    source=copy.deepcopy(base['source'])  #: Keep the complete current solution detached from caller mutations.
    frame=dict(format='magnetics-studio.loop-transfer/1',input=spec,source=source,mesh=fit_mesh(source,spec['radial_air_m'],spec['axial_air_m'],spec['hole_cells']))  #: Use the established conforming physical mesh with the original RT0 current.
    check_extension(base,frame)  #: Refuse a candidate whose source or inner magnetic partition differs before native assembly.
    return frame  #: Return complete reproducible source, physical mesh and boundary provenance.
