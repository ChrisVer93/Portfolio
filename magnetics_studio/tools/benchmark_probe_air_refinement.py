"""Actual fixed-source/fixed-box probe-air refinement on two independent exterior domains."""
import argparse,json,math,sys  #: Select explicit evidence paths and compute full signed-vector observable differences.
from pathlib import Path  #: Locate this exact source and its canonical prior current/reference evidence.
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))  #: Import delivered QA adapters and unchanged production kernels from this checkout.
from tools.probe_air_refinement import refine_probe_air,box_boundary  #: Select actual probe-air cells, run Netgen conformity refinement and check the physical cube.
from tools.rectangular_refinement import solve_checked  #: Accept only genuinely solved native fields bound to their complete source/mesh snapshots.
from tools.volume_probe import average_bound  #: Keep the exact S022physical finite-volume observation definition across changing cell partitions.
from tools.loop_mesh_difference import compare_nested  #: Independently integrate complete exact constant-field changes and parent volumes on real nested meshes.
from tools.loop_domain import fingerprint  #: Require one byte-identical complete solved current throughout both fixed-domain sequences.
parser=argparse.ArgumentParser();parser.add_argument('output',type=Path);args=parser.parse_args();args.output.mkdir(parents=True,exist_ok=True);root=Path(__file__).resolve().parents[1];reference=json.loads((root/'sample_results/volume_s022/summary.json').read_text());rows=[];changes=[];plans=[];stops=[]  #: Preserve all accepted fields, actual mark sets and explicitly bounded study stops.
for name in ('D008_fine','D016_coarse'):  #: Refine separately fixed.08m and.16m boxes; do not relabel them a nested domain-error bound.
    frame=json.loads((root/f'sample_results/domain_s023/frame_{name}.json').read_text());source_sha=fingerprint(frame['source']);previous=None  #: Reuse the checked physical shell geometry and genuine original current, not the previously saved field solve.
    if source_sha!=reference['source_sha256']:raise ValueError('Independent reference current changed')  #: Reject a stale same-current free-space comparison before a native solve is executed.
    for level in range(3):  #: Limit each actual local-air sequence to three complete accepted native solves.
        try:solution=solve_checked(frame)  #: Execute the unchanged native order-zero magnetic PDE on the current accepted physical mesh.
        except ValueError as error:  #: Retain an earlier solved field only for the explicit existing native size ceiling.
            if str(error)!='Native mixed loop space exceeds 45000 DOFs':raise  #: Propagate unexpected source/geometry/solver failures instead of hiding them as resource limits.
            stops.append(dict(name=name,level=level,status='budget_limit'));break  #: Credit neither an unsolved candidate nor a size rejection as convergence.
        probes=[average_bound(frame,solution,b) for b in reference['boxes_m']];differences=[math.dist(p['B_average_T'],r['values'][-1]['B_average_T'])/math.sqrt(sum(x*x for x in r['values'][-1]['B_average_T'])) for p,r in zip(probes,reference['references'])]  #: Integrate the same physical observer volumes and compare full signed vectors with unchanged free-space numerical averages.
        if fingerprint(frame['source'])!=source_sha:raise ValueError('Current snapshot changed during study')  #: Exclude hidden source reconstruction, excitation changes or normalization across h levels.
        row=dict(name=name,level=level,cells=len(frame['mesh']['elements']),mixed_dofs=solution['mixed_dofs'],energy_J=solution['energy_J'],source_sha256=source_sha,boundary=box_boundary(frame),probes=probes,native_vs_free_space_volume_relative=differences);rows.append(row);(args.output/f'frame_{name}_h{level}.json').write_text(json.dumps(frame)+'\n');(args.output/f'native_{name}_h{level}.json').write_text(json.dumps(solution)+'\n');print(json.dumps({k:v for k,v in row.items() if k not in ('probes','boundary')}),flush=True)  #: Save every genuinely solved complete field/current/mesh and actual numerical observation.
        if previous is not None:  #: Compare only completed same-domain native fields after genuine conforming refinement.
            change=compare_nested(previous[0],previous[1],frame,solution);change.update(name=name,from_level=level-1,to_level=level);changes.append(change);(args.output/f'difference_{name}_h{level}.json').write_text(json.dumps(change)+'\n')  #: Retain exact fine-child/coarse-parent maps and independently measured vector norm and energy identity.
        previous=frame,solution  #: Keep accepted solved evidence intact while a separate candidate is constructed.
        if level==2:stops.append(dict(name=name,status='pass_limit'));break  #: Report the declared pass cap without an accuracy/stopping-target claim.
        try:frame,plan=refine_probe_air(frame,solution,reference['boxes_m'],halo=1)  #: Mark actual probe-overlap air plus one air face-neighbour layer and use established Netgen refinement.
        except ValueError as error:  #: Preserve the last accepted result only for the explicitly bounded observation mesh budget.
            if str(error)!='Probe study exceeds30000tet measurement budget' and not str(error).startswith('Adaptive source binding exceeds'):raise  #: Do not disguise failed physical boundary, source or integrity checks as resource exhaustion.
            stops.append(dict(name=name,level=level+1,status='budget_limit'));break  #: Record a real unsolved refinement rejection separately from accepted numerical evidence.
        plan.update(name=name,from_level=level);plans.append(plan)  #: Retain actual source conformity, copper child counts, boundary proof and residual diagnostic share for every performed refinement.
(args.output/'summary.json').write_text(json.dumps(dict(source_sha256=source_sha,rows=rows,changes=changes,plans=plans,stops=stops,reference_source='Unchanged S022Q5/observer3 same-current free-space volume averages',certified_error_bound=False),indent=2)+'\n')  #: Persist complete real local-air/refinement/current/reference/stop evidence without a new production stopping rule.
