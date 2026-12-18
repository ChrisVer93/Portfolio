"""QA-only matched-inner-domain sensitivities of complete native polynomial observations."""
import math  #: Compare signed finite-volume vectors without treating observed changes as true errors.
from tools.loop_domain import fingerprint  #: Bind unchanged complete source, mesh, accepted coefficients and caller data.
from tools.rectangular_domain import check_shell_extension  #: Require every original inner tetrahedron and source owner exactly once.
from tools.probe_air_refinement import box_boundary  #: Independently verify actual cube faces, topology and physical volume.
from tools.polynomial_volume_probe import average_native  #: Observe genuine accepted full curl polynomials, not centroid surrogates.


def validate_domains(frames,orders):  #: Validate the complete geometric comparison contract before native coefficient replay.
    if not isinstance(frames,list) or not 2<=len(frames)<=8 or len(orders)!=len(frames) or any(type(p) is not int or p not in (0,2,3) for p in orders) or len(set(orders))!=1:raise ValueError('Use2..8domains at one supported native order')  #: Refuse mixed-order or unbounded domain sensitivity sequences.
    proofs=[];previous=0.  #: Retain independently checked full boundaries and common-inner proofs.
    for i,frame in enumerate(frames):  #: Check each real domain against the same smallest complete physical mesh.
        boundary=box_boundary(frame);extent=boundary['half_extent_m']  #: Recover actual six-face areas and complete SI cube volume.
        if extent<=previous:raise ValueError('Domain half extents must strictly increase')  #: Refuse duplicate or reversed boundaries as purported enlargement steps.
        proof=check_shell_extension(frames[0],frame) if i else None;proofs.append(dict(boundary=boundary,common_inner=proof));previous=extent  #: Preserve exact anchor cells/current while allowing distinct exterior triangulations between larger boxes.
    return proofs  #: These are physical geometry proofs, not field-accuracy or nested-space assertions between successive outer meshes.


def probe_signature(frame,probe):  #: Identify a physical finite-volume partition independently of global node/cell numbering.
    nodes=frame['mesh']['nodes'];cells=frame['mesh']['elements']  #: Read exact physical vertices from the accepted source-bound frame.
    return sorted((tuple(sorted(tuple(nodes[v]) for v in cells[i])),weight) for i,weight in zip(probe['cell_indices'],probe['intersection_volumes_m3']))  #: Match every positive cell intersection and its actual cubic-metre weight, not only total probe volume.


def observe_domains(frames,solutions,boxes,rule=3):  #: Measure one fixed-order domain sequence with exact common inner and observer geometry.
    if not isinstance(solutions,list) or len(solutions)!=len(frames):raise ValueError('One accepted field per domain required')  #: Never replace a missing solve with an observation label.
    before=fingerprint((frames,solutions));proofs=validate_domains(frames,[s.get('order') for s in solutions]);rows=[];signatures=None  #: Validate source/geometry/order before replay and preserve all caller-owned accepted data.
    for frame,solution,proof in zip(frames,solutions,proofs):  #: Integrate each genuine full accepted field independently.
        observation=average_native(frame,solution,boxes,rule);signature=[probe_signature(frame,p) for p in observation['probes']]  #: Recover full-field volume vectors and exact physical cell/weight ownership.
        if signatures is not None and signature!=signatures:raise ValueError('Physical probe partition or weights changed')  #: Refuse a confounded observer even when nominal box coordinates agree.
        signatures=signature;rows.append(dict(half_extent_m=proof['boundary']['half_extent_m'],cells=len(frame['mesh']['elements']),order=solution['order'],mixed_dofs=solution['mixed_dofs'],energy_J=solution['energy_J'],geometry=proof,observation=observation))  #: Preserve actual field, source, energy, replay, boundary and observer evidence for every domain.
    changes=[]  #: Keep finite-volume sensitivity separate from reference disagreement and unknown continuum error.
    for a,b in zip(rows,rows[1:]):  #: Report adjacent domain/outer-mesh changes without assuming their trial spaces are nested.
        vectors=[math.dist(p['B_average_T'],q['B_average_T']) for p,q in zip(a['observation']['probes'],b['observation']['probes'])];norms=[math.sqrt(sum(x*x for x in q['B_average_T'])) for q in b['observation']['probes']]  #: Compute norms only after subtracting complete signed physical vector averages.
        changes.append(dict(first_half_extent_m=a['half_extent_m'],second_half_extent_m=b['half_extent_m'],absolute_vector_change_T=vectors,relative_vector_change=[d/n if n else None for d,n in zip(vectors,norms)],relative_energy_change=(b['energy_J']-a['energy_J'])/abs(b['energy_J']) if b['energy_J'] else None))  #: Record signed physical energy sensitivity and explicitly undefined zero-denominator observables.
    if fingerprint((frames,solutions))!=before:raise ValueError('Domain observation changed accepted caller data')  #: Preserve every original coefficient, field, current, geometry and historical result.
    return dict(source_sha256=fingerprint(frames[0]['source']),rows=rows,adjacent_sensitivities=changes,certified_error_bound=False,scope='Fixed inner/current/probe partition; boundary and exterior discretisation change together')  #: Do not infer continuum accuracy, a Galerkin energy identity or adaptive stopping from finite domain sensitivities.
