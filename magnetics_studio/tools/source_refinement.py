"""QA-only independently subdivided rectangular current sources at a fixed solved circulation."""
import math  #: Measure finite physical geometry and actual signed current normalisation defects.
from itertools import permutations  #: Preserve the original complete six-tetrahedron Cartesian brick partition.
from engine.dc_conduction import solve_tagged_dc  #: Reuse the unchanged physical P1 Ohmic PDE and terminal reactions.
from engine.current_flux import reconstruct_current  #: Reuse the unchanged conservative shared-face/periodic-cut RT0 projection.
from engine.closed_loop import _integrate  #: Retain original full-volume magnetic moments and point-field diagnostics.
from engine.mesh import tetra_geometry  #: Independently measure every complete physical copper tetrahedron in SI units.
from engine.project import number  #: Apply original strict finite signed-number controls without accepting booleans.
from tools.rectangular_loop import controls,audit_current  #: Preserve existing in-plane/source parameter bounds and independent affine-current closure checks.
from tools.loop_domain import fingerprint  #: Bind complete independently solved pilot and accepted current snapshots.


def source_geometry(source):  #: Prove the declared rectangular source geometry and actual conservative-current closure.
    spec=source['input'];n=spec['n'];axial=spec['axial_cells'];length,thickness,sigma,voltage=controls(n,spec['length_m'],spec['thickness_m'],spec['conductivity_S_m'],spec['voltage_V'])  #: Validate all physical metadata through the existing bounded benchmark controls.
    if type(axial) is not int or axial not in (1,2,4):raise ValueError('Use1,2,4axial source cells')  #: Keep the separate axial mesh work bounded without changing production limits.
    nodes=source['mesh']['nodes_m'];cells=source['mesh']['tetrahedra'];keys=[tuple(sorted(tuple(nodes[v]) for v in c)) for c in cells];volume=math.fsum(tetra_geometry([nodes[v] for v in c])[0] for c in cells)  #: Integrate the complete finite source and identify physical duplicate cells independently of node labels.
    if len(cells)!=72*n*n*axial or len(set(keys))!=len(cells) or abs(volume/(12*length*length*thickness)-1)>1e-10:raise ValueError('Source cell inventory or physical volume changed')  #: Refuse missing/duplicated copper and inconsistent geometry before magnetic observation.
    if any(min(p[d] for p in nodes)!=-extent or max(p[d] for p in nodes)!=extent for d,extent in enumerate((2*length,2*length,thickness/2))):raise ValueError('Source physical bounds changed')  #: Preserve declared complete square return and finite axial thickness.
    return dict(copper_tetrahedra=len(cells),volume_m3=volume,relative_volume_defect=abs(volume/(12*length*length*thickness)-1),independent_current_audit=audit_current(source))  #: Keep geometric and actual affine-current conservation evidence separate from field accuracy.


def solve_source_mesh(n=2,axial=1,voltage=.001,*,length=.01,thickness=.002,sigma=58e6):  #: Solve the complete same physical rectangular loop with independent thickness subdivision.
    length,thickness,sigma,voltage=controls(n,length,thickness,sigma,voltage)  #: Preserve signed physical SI controls and original1/2/4in-plane mesh bounds.
    if type(axial) is not int or axial not in (1,2,4):raise ValueError('Use1,2,4axial source cells')  #: Bound this QA source mesh to at most4608tetrahedra without raising native magnetic budgets.
    nodes=[];lookup={};cells=[]  #: Build detached actual source topology rather than rescaling old saved currents.
    def node(q,side):  #: Keep two electrical labels only across the actual coincident right-arm voltage-jump seam.
        key=(*q,side if q[1]==0 and q[0]>=n else 0)  #: Weld every other shared physical source vertex.
        if key not in lookup:lookup[key]=len(nodes);nodes.append((length*q[0]/n,length*q[1]/n,thickness*(q[2]/axial-.5)))  #: Add genuinely resolved axial copper coordinates in metres.
        return lookup[key]  #: Preserve exact shared node identities on each cut side.
    for i in range(-2*n,2*n):  #: Include all four physical return arms and their sharp bends.
        for j in range(-2*n,2*n):  #: Retain the same finite outer square and open inner square.
            if -n<=i<n and -n<=j<n:continue  #: Exclude only the physical air hole.
            for k in range(axial):  #: Subdivide physical thickness independently of the in-plane source grid.
                for order in permutations(range(3)):  #: Cover each complete physical brick by the original Freudenthal tetrahedra.
                    q=[i,j,k];cell=[node(tuple(q),1 if j>=0 else -1)]  #: Start the physical cell with explicit upper/lower seam identity.
                    for axis in order:q[axis]+=1;cell.append(node(tuple(q),1 if j>=0 else -1))  #: Preserve conforming shared faces and complete source volume.
                    cells.append(cell)  #: Retain every actual current-carrying tetrahedron.
    high={v for q,v in lookup.items() if q[3]==1};low={v for q,v in lookup.items() if q[3]==-1};pairs=[[v,lookup[(*q[:3],-1)]] for q,v in lookup.items() if q[3]==1]  #: Pair every exactly coincident terminal-cut node through the full refined thickness.
    source=solve_tagged_dc(nodes,cells,high,low,sigma,voltage,linear_solver='scipy-direct');source['conservative_current']=reconstruct_current(source,periodic_pairs=pairs)  #: Genuinely solve Ohmic conduction and reconstruct the physical closed circulation with unchanged kernels.
    source.update(format='magnetics-studio.rectangular-loop-source/1',input=dict(n=n,axial_cells=axial,length_m=length,thickness_m=thickness,conductivity_S_m=sigma,voltage_V=voltage,probes_m=[[0.,0.,0.],[0.,0.,length],[.3*length,.2*length,.8*length]]),excitation='Voltage jump on an exactly coincident seam; complete finite rectangular copper return')  #: Record the independently resolved axial source mesh without advertising a matched native magnetic frame.
    source['closure_audit']=audit_current(source);field,integrals=_integrate(source,source['input']['probes_m'],None);source.update(magnetic_field=field,source_integrals=integrals);source_geometry(source)  #: Verify actual affine face/cell/seam fluxes and retain complete original point/moment diagnostics.
    return source  #: Return a new physically solved source, not a rewritten historical or manually scaled result.


def current_norms(source):  #: Integrate exact raw/affine reconstructed current norms and their axial components independently.
    cells=source['mesh']['tetrahedra'];nodes=source['mesh']['nodes_m'];raw=source['current_density_A_m2'];rec=source['conservative_current'];vectors=rec['current_density_at_cell_centroid_A_m2'];div=rec['divergence_A_m3'];raw_terms=[[],[],[]];rt0_terms=[[],[],[]]  #: Keep every physical current component and its complete squared-volume integral in A2/m.
    if len(raw)!=len(cells) or len(vectors)!=len(cells) or len(div)!=len(cells) or any(len(v)!=3 or any(not math.isfinite(x) for x in v) for v in list(raw)+list(vectors)) or any(not math.isfinite(x) for x in div):raise ValueError('Complete finite current arrays required')  #: Reject missing/nonfinite current data rather than report plausible current fractions.
    for cell,a,b,d in zip(cells,raw,vectors,div):  #: Integrate each actual constant P1-gradient and affine RT0 current separately.
        points=[nodes[v] for v in cell];volume=tetra_geometry(points)[0];center=[math.fsum(p[k] for p in points)/4 for k in range(3)]  #: Recover physical tetrahedral volume and centroid independently of stored current values.
        for k in range(3):raw_terms[k].append(volume*a[k]**2);rt0_terms[k].append(volume*(b[k]**2+(d/3)**2*math.fsum((p[k]-center[k])**2 for p in points)/20))  #: Use exact simplex covariance E[(xk-xbar)^2]=sum_vertex_offsets_squared/20 for the full affine-field square.
    raw_q=[math.fsum(t) for t in raw_terms];rt0_q=[math.fsum(t) for t in rt0_terms];raw_total=math.fsum(raw_q);rt0_total=math.fsum(rt0_q);sigma=source['input']['conductivity_S_m']  #: Sum complete signed-independent squared components and retain physical conductivity.
    if min(raw_total,rt0_total)<=0 or not all(math.isfinite(x) for x in raw_q+rt0_q):raise ValueError('Nonzero finite current norm required')  #: Keep zero-current/overflow fractions explicitly undefined rather than normalising invalid data.
    return dict(raw_component_integrals_A2_per_m=raw_q,rt0_component_integrals_A2_per_m=rt0_q,raw_axial_L2_fraction=math.sqrt(raw_q[2]/raw_total),rt0_axial_L2_fraction=math.sqrt(rt0_q[2]/rt0_total),raw_recomputed_joule_W=raw_total/sigma,rt0_dissipation_W=rt0_total/sigma,scope='For this homogeneous extruded source the exact continuum Jz is zero; numerical axial fractions are source diagnostics, not a full current-error bound')  #: Distinguish known-zero axial current from unknown in-plane/source/magnetic accuracy and preserve both physical dissipation measures.


def fixed_current_source(n,axial,target_current_A):  #: Hold solved cut current fixed through a genuine second voltage-driven conduction solve.
    target=number(target_current_A,'Target cut current [A]',-1e4,1e4)  #: Retain signed finite physical circulation with the existing strict scalar validation.
    if target==0:raise ValueError('Use a nonzero fixed cut current')  #: Avoid undefined voltage/current resistance and relative normalisation.
    pilot=solve_source_mesh(n,axial);current=pilot['terminal_current_into_conductor_A']['high'];voltage=pilot['input']['voltage_V']*target/current;accepted=solve_source_mesh(n,axial,voltage);actual=accepted['terminal_current_into_conductor_A']['high'];defect=abs(actual-target)/abs(target)  #: Use linear conductivity only to choose a new drive, then actually solve all potential/current/reconstruction arrays again.
    if not math.isfinite(defect) or defect>1e-9 or abs(accepted['resistance_ohm']/pilot['resistance_ohm']-1)>1e-9:raise ValueError('Actual fixed-current solve failed linear normalisation')  #: Reject failed solved current or a changed physical resistance rather than silently rescaling fields.
    return pilot,accepted,dict(target_current_A=target,actual_current_A=actual,relative_current_defect=defect,pilot_source_sha256=fingerprint(pilot),accepted_source_sha256=fingerprint(accepted),pilot_voltage_V=pilot['input']['voltage_V'],accepted_voltage_V=voltage,geometry=source_geometry(accepted),current_norms=current_norms(accepted),method='Two genuine DC/RT0 solves; adjusted physical voltage, no saved-array rescaling')  #: Bind exact complete sources, actual excitation and independent geometry/current/norm checks to the normalised observation.
