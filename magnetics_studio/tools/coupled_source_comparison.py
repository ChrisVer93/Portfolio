"""QA-only fixed magnetic partition comparison of actually solved conservative currents."""
import copy,math  #: Keep caller-owned frames intact and compute physical squared norms.
import numpy as np  #: Evaluate complete affine source fields and native curl polynomials.
from engine.loop_adaptive import bind_source  #: Independently recover exact source parent containment and volume.
from engine.mesh import tetra_geometry  #: Measure each physical cell volume in SI units.
from tools.loop_domain import fingerprint  #: Bind every caller input and physical mesh byte.
from tools.oriented_current import orientation_geometry  #: Audit full source geometry, cut, walls and closure.
from tools.oriented_magnetic_convergence import simplex_rule,MU0  #: Use the independently verified positive physical tetrahedron rule.
from tools.polynomial_volume_probe import restore_native  #: Replay the full accepted native coefficient field.
from tools.probe_air_refinement import box_boundary  #: Check actual finite exterior and volume.
from tools.rectangular_refinement import check_binding  #: Reject stale native fields before comparison.
from tools.source_refinement import current_norms  #: Independently check full affine source energies.

def physical_mesh(frame):  #: Identify the exact ordered native geometry while allowing source parent labels to differ.
    box_boundary(frame)  #: Verify complete outer boundary rather than relying on the nominal cube dimension.
    return {k:v for k,v in frame['mesh'].items() if k!='copper_source_cell'}  #: Do not remove any other mesh information, including orientation/order and exterior faces.

def rebind_common(frame,source):  #: Substitute a genuinely solved, physically matched current on precisely the same magnetic partition.
    original=frame['source'];before=fingerprint((frame,source));geometry=orientation_geometry(source);orientation_geometry(original)  #: Verify each actual source's complete copper boundary and finite current closure.
    if any(source['input'][k]!=original['input'][k] for k in ('length_m','thickness_m','conductivity_S_m')):raise ValueError('Physical conductor changed')  #: Require equal material and physical return geometry; n/m and voltage may change.
    a,b=[s['terminal_current_into_conductor_A']['high'] for s in (original,source)]  #: Compare actual independently solved signed terminal circulation, not nominal input voltage.
    if not math.isfinite(a) or not math.isfinite(b) or a==0 or abs(a-b)>1e-9*abs(a):raise ValueError('Matched nonzero signed cut current required')  #: Reject excitation changes, including reversal, rather than silently renormalise.
    original_tags,old_proof=bind_source(original,frame['mesh']);tags,new_proof=bind_source(source,frame['mesh'])  #: Require complete containment and original parent-by-parent volume coverage for both source spaces.
    if original_tags!=frame['mesh']['copper_source_cell'] or [t>=0 for t in tags]!=[t>=0 for t in original_tags]:raise ValueError('Physical copper/air partition changed')  #: Require identical occupied copper cells even when original affine parents differ.
    candidate=copy.deepcopy(frame);candidate['source']=copy.deepcopy(source);candidate['mesh']['copper_source_cell']=tags  #: Preserve all physical mesh coordinates and topology; only the actual source and its ownership may change.
    mesh_sha=fingerprint(physical_mesh(frame))  #: Record exact ordered geometry suitable for matching native coefficient spaces.
    if fingerprint(physical_mesh(candidate))!=mesh_sha or fingerprint((frame,source))!=before:raise ValueError('Common geometry or caller data changed')  #: Enforce detached construction and immutable original data.
    return candidate,dict(geometry_sha256=mesh_sha,original_source_sha256=fingerprint(original),source_sha256=fingerprint(source),original_binding=old_proof,source_binding=new_proof,source_geometry=geometry,actual_current_A=b)  #: Persist explicit physical correspondence and independent source coverage.

def compare_common(first,one,second,two,rule=4):  #: Integrate fixed-mesh magnetic and current differences for different loads.
    check_binding(first,one);check_binding(second,two);before=fingerprint((first,one,second,two))  #: Require genuine bound native coefficient results with immutable inputs.
    candidate,proof=rebind_common(first,second['source'])  #: Independently reconstruct the second physical source assignment on the first ordered mesh.
    if fingerprint(candidate)!=fingerprint(second) or one['order']!=two['order'] or one['mixed_dofs']!=two['mixed_dofs']:raise ValueError('Same ordered magnetic mesh and order required')  #: Reject remeshing, order changes or unrelated metadata even with identical physical domain sizes.
    q,w=simplex_rule(rule);sa,ra=restore_native(first,one);sb,rb=restore_native(second,two);mesh=first['mesh']  #: Replay both full owning-cell curl fields on the same physical quadrature points.
    sources=(first['source'],second['source']);centers=[np.asarray([[s['mesh']['nodes_m'][v] for v in c] for c in s['mesh']['tetrahedra']]).mean(axis=1) for s in sources]  #: Retain actual source centroids of the original affine representations.
    rec=[s['conservative_current'] for s in sources];terms=[];currents=[]  #: Accumulate magnetic energies and exact complete physical current norm integrals separately.
    for i,c in enumerate(mesh['elements']):  #: Integrate every cell of the identical bounded physical domain exactly once.
        vertices=np.asarray([mesh['nodes'][v] for v in c]);volume=tetra_geometry(vertices)[0];points=q@vertices;fa=sa(i,points);fb=sb(i,points);weight=volume*w/(2*MU0)  #: Evaluate both real full curl polynomials at shared physical integration points with joule scaling.
        if fa.shape!=fb.shape or not np.isfinite(fa).all() or not np.isfinite(fb).all():raise ValueError('Nonfinite or incompatible native vector samples')  #: Reject incomplete field integration.
        terms.append([float(weight@np.sum(x,axis=1)) for x in (fa*fa,fb*fb,fa*fb,(fb-fa)**2)])  #: Retain independent first, second, cross and squared-difference magnetic energies.
        if mesh['copper_source_cell'][i]<0:continue  #: Integrate J only within actual copper, which was independently required identical in both frames.
        js=[]  #: Evaluate the two original piecewise-affine conservative fields, not a reconstructed nearest-cell current.
        for frame,r,center in zip((first,second),rec,centers):  #: Retrieve each exact original copper source owner independently.
            tag=frame['mesh']['copper_source_cell'][i];j=np.asarray(r['current_density_at_cell_centroid_A_m2'][tag])+r['divergence_A_m3'][tag]*(points-center[tag])/3  #: Use J=Jc+(div J)(x-xc)/3 in A/m² at every physical quadrature point.
            if not np.isfinite(j).all():raise ValueError('Nonfinite affine current samples')  #: Reject any invalid original source polynomial.
            js.append(j)  #: Preserve both actual source representations for the same physical child cell.
        a,b=js;currents.append([float(volume*w@np.sum(x,axis=1)) for x in (a*a,b*b,a*b,(b-a)**2)])  #: Integrate exact current squares, cross and differences in A²/m.
    ea,eb,ec,ed=[math.fsum(row[k] for row in terms) for k in range(4)];ja,jb,jc,jd=[math.fsum(row[k] for row in currents) for k in range(4)]  #: Combine complete cell integrals with stable scalar summation.
    expected=[math.fsum(current_norms(s)['rt0_component_integrals_A2_per_m']) for s in sources];scale=max(ea,eb,1e-30);jscale=max(ja,jb,1e-30)  #: Independently obtain original source norm and native physical energy for replay validation.
    magnetic_defect=max(abs(ea-one['energy_J']),abs(eb-two['energy_J']),abs(ed-ea-eb+2*ec))/scale;current_defect=max(abs(ja-expected[0]),abs(jb-expected[1]),abs(jd-ja-jb+2*jc))/jscale  #: Validate both absolute integrals and polarization identities, not a same-load Galerkin energy increment.
    if max(magnetic_defect,current_defect)>1e-8 or eb<=0 or jb<=0 or fingerprint((first,one,second,two))!=before:raise ValueError('Full-volume norm or immutable field verification failed')  #: Fail closed on invalid normalization, missing volume or modified accepted data.
    return dict(geometry=proof,order=one['order'],rule=rule,first_replay=ra,second_replay=rb,first_energy_J=ea,second_energy_J=eb,cross_energy_J=ec,difference_energy_J=ed,relative_B_norm_change=math.sqrt(ed/eb),first_current_norm_A2_per_m=ja,second_current_norm_A2_per_m=jb,cross_current_norm_A2_per_m=jc,current_difference_norm_squared_A2_per_m=jd,relative_J_norm_change=math.sqrt(jd/jb),magnetic_polarization_or_replay_defect=magnetic_defect,current_polarization_or_replay_defect=current_defect,certified_error_bound=False)  #: Report actual changed-load field/current sensitivity; no nested same-load or absolute error claim.
