"""QA-only fixed-source rectangular-loop refinement with explicit accepted-field binding."""
import math  #: Reject nonfinite marking controls and residual measures before native refinement.
from tools.loop_domain import fingerprint  #: Bind complete physical source/frame/field snapshots with finite canonical JSON hashes.
from tools.rectangular_loop import audit_current  #: Retain the independent physical current-trace closure checks for the explicit rectangular return.
from engine.loop_adaptive import bind_source,residual_indicators,refine_frame  #: Reuse existing exact affine source ownership, residual marking and genuine Netgen conformity refinement.
from engine.loop_native import solve_native_transfer  #: Execute the unchanged native mixed HCurl formulation and original production resource limits.


def check_binding(frame,solution):  #: Refuse a stale accepted field or changed geometry before it can drive refinement.
    proof=solution.get('qa_binding');physical={k:v for k,v in solution.items() if k!='qa_binding'}  #: Separate owned native solution bytes from their explicit QA integrity receipt.
    if not isinstance(proof,dict) or proof.get('frame_sha256')!=fingerprint(frame) or proof.get('solution_sha256')!=fingerprint(physical):raise ValueError('Accepted field/frame binding changed')  #: Reject altered source, mesh, metadata, vectors, coefficients or energies rather than marking with a success label alone.
    return proof  #: Return the exact verified receipt without mutating caller data or asserting numerical accuracy.


def solve_checked(frame,order=0):  #: Solve only a physically closed current whose complete source-cell ownership is independently recovered.
    audit_current(frame['source']);before=fingerprint(frame);tags,proof=bind_source(frame['source'],frame['mesh'])  #: Check actual RT0 closure, freeze caller bytes and independently rebind every copper child to its original affine source parent.
    if tags!=frame['mesh']['copper_source_cell']:raise ValueError('Source ownership tags changed')  #: Refuse a changed current/air assignment before native assembly.
    solution=solve_native_transfer(frame,order)  #: Execute a genuine native solve at the declared order without changing physics or ceilings.
    if fingerprint(frame)!=before:raise ValueError('Native solve changed caller frame')  #: Never accept a solved field whose source or geometry was mutated during execution.
    solution['qa_binding']=dict(frame_sha256=before,solution_sha256=fingerprint(solution),source_sha256=fingerprint(frame['source']),source_binding=proof)  #: Attach explicit complete source/mesh/native-result integrity and parent-volume evidence after the real solve succeeds.
    return solution  #: Preserve all original native coefficients, vector fields, probes and source/energy diagnostics.


def refine_checked(frame,solution,bulk=.3):  #: Mark a verified order-zero field while preserving the entire solved copper current and finite boundary.
    if type(bulk) not in (int,float) or not math.isfinite(bulk) or not .1<=bulk<=.9:raise ValueError('Use finite bulk fraction in[.1,.9]')  #: Reject booleans, nonfinite values and unsupported study controls before importing compiled refinement code.
    if solution.get('order')!=0:raise ValueError('Refinement marking requires native order zero')  #: Keep higher-order fields out of the existing constant-field residual marker.
    check_binding(frame,solution);before=fingerprint(frame);source=fingerprint(frame['source']);indicators=residual_indicators(frame,solution);total=math.fsum(indicators)  #: Compute actual existing residuals only after verifying the complete accepted field/frame identity.
    if not math.isfinite(total) or total<=0 or any(not math.isfinite(x) or x<0 for x in indicators):raise ValueError('Finite nonzero residual required for refinement study')  #: Refuse an invalid or zero residual rather than inventing convergence or a mark set.
    marked=[];mass=0.  #: Retain the exact deterministic bulk selection and its physical residual mass.
    for cell in sorted(range(len(indicators)),key=lambda i:(-indicators[i],i)):  #: Sort actual measured residual contributions rather than predetermined geometry labels.
        marked.append(cell);mass+=indicators[cell]  #: Accumulate the selected squared-indicator mass for the accepted native field.
        if mass>=bulk*total:break  #: Stop only after the declared fraction of measured residual is covered.
    candidate,proof=refine_frame(frame,set(marked))  #: Run the existing detached Netgen refinement and exact child-to-source-parent containment checks.
    if fingerprint(frame)!=before or fingerprint(candidate['source'])!=source or candidate['input']!=frame['input']:raise ValueError('Refinement changed source/domain or caller frame')  #: Keep current reconstruction, physical boundary metadata and caller ownership fixed across every accepted h step.
    return candidate,dict(marked_cells=marked,marked_indicator_fraction=mass/total,relative_residual_indicator=math.sqrt(total/(2*solution['energy_J'])),source_sha256=source,source_binding=proof)  #: Export real marking/source-preservation evidence without claiming a true-error bound or a new production stopping rule.
