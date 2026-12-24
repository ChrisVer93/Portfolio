"""Actual QA native solves and same-current free-space observations for matched axial orientations."""
import argparse,json,math,sys  #: Preserve exact observed fields, independent references and signed vector comparisons.
from pathlib import Path  #: Resolve the unchanged source evidence and new output path.
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))  #: Use this exact checkout's source kernels and QA integrations.
from tools.oriented_magnetic_frame import oriented_frame  #: Construct exact matching physical multi-slab air and copper frames.
from tools.rectangular_refinement import solve_checked  #: Execute actual existing native order2 magnetostatics and bind each complete result.
from tools.polynomial_volume_probe import average_native  #: Observe full accepted curl-polynomial fields over finite physical air boxes.
from tools.polynomial_domain_study import observe_domains  #: Prove identical current, inner cells and observer partition before comparing domains.
from tools.volume_probe import reference_average  #: Independently integrate the same current's free-space Biot-Savart field.
from tools.loop_domain import fingerprint,cell_keys  #: Bind complete source bytes and actual matching physical mesh identities.


def relative(a,b):  #: Compare signed vectors rather than scalar magnitudes.
    norm=math.sqrt(sum(x*x for x in b));return math.dist(a,b)/norm if norm else None  #: Normalise by the nonzero reference norm and leave zero denominators undefined.


def save(path,value):  #: Retain complete exact field/frame data and compact evidence summaries.
    path.write_text(json.dumps(value,allow_nan=False)+'\n',encoding='utf-8')  #: Refuse nonfinite evidence rather than silently serialise invalid output.


def main():  #: Run five genuine magnetic fields on three previously solved physical current representations.
    parser=argparse.ArgumentParser();parser.add_argument('output',type=Path);args=parser.parse_args();root=Path(__file__).resolve().parents[1];args.output.mkdir(parents=True,exist_ok=True)  #: Require an explicit, detached output location.
    inputs={'uniform':'sample_results/source_refinement_s027/source_n2_m2.json','mirror':'sample_results/oriented_current_s030/source_n2_m2_mirror.json','mirror_reference':'sample_results/oriented_current_s030/reference_n2_m2_mirror.json'};sources={k:json.loads((root/p).read_text()) for k,p in inputs.items()};boxes=json.loads((root/'sample_results/source_refinement_s027/summary.json').read_text())['reference_boxes_m']  #: Reuse genuine prior DC/complementary fields and the exact same three finite2mm air observers explicitly.
    current=[s['terminal_current_into_conductor_A']['high'] for s in sources.values()];physical=[tuple(s['input'][k] for k in ('length_m','thickness_m','conductivity_S_m','n','axial_cells')) for s in sources.values()]  #: Compare actual solved circulation and complete model dimensions rather than a nominal voltage or label.
    if len(set(physical))!=1 or max(abs(i/current[0]-1) for i in current)>1e-9:raise ValueError('Physical conductor or actual drive differs')  #: Refuse a confounded source comparison before any native solve.
    rows={};domains={};frames={};solutions={};references={}  #: Separate actual native fields, unchanged current references, matched-domain proofs and cross-source changes.
    for key,source in sources.items():  #: Measure each current's independent signed-vector reference, not another representation's field.
        ref=[]  #: Retain each observer's free-space quadrature observations.
        for box in boxes:  #: Preserve three physical finite-volume air boxes across every source/domain.
            fine=reference_average(source,box,5,3);coarse=reference_average(source,box,3,3);observer=reference_average(source,box,5,2);ref.append(dict(fine=fine,source_coarse=coarse,observer_coarse=observer,relative_source_rule_change=relative(coarse['B_average_T'],fine['B_average_T']),relative_observer_rule_change=relative(observer['B_average_T'],fine['B_average_T'])))  #: Quantify source and observer quadrature sensitivity separately without a certified error bound.
        references[key]=ref;rows[key]=[];frames[key]=[];solutions[key]=[]  #: Retain the full physical reference independent of native boundary and mesh.
        for i,planes in enumerate(([.04],[.04,.08]) if key!='mirror_reference' else ([.04],)):  #: Compare fixed source and fixed inner mesh at two exterior extents, plus one exact matched-reference field.
            frame,proof=oriented_frame(source,planes);field=solve_checked(frame,2);observation=average_native(frame,field,boxes,3);other=average_native(frame,field,boxes,4)  #: Actually solve the native HCurl field and independently integrate accepted order2 polynomials using two rules.
            comparisons=[dict(relative_native_vs_own_free_space=relative(p['B_average_T'],r['fine']['B_average_T']),relative_native_rule_change=relative(p['B_average_T'],q['B_average_T'])) for p,q,r in zip(observation['probes'],other['probes'],ref)]  #: Keep finite-boundary/discretisation discrepancy distinct from observation-rule sensitivity.
            row=dict(half_extent_m=planes[-1],cells=len(frame['mesh']['elements']),mixed_dofs=field['mixed_dofs'],energy_J=field['energy_J'],proof=proof,observation=observation,comparisons=comparisons);rows[key].append(row);frames[key].append(frame);solutions[key].append(field)  #: Retain real field energies, geometry and signed volume vectors with complete proofs.
            save(args.output/f'frame_{key}_{i}.json',frame);save(args.output/f'field_{key}_{i}.json',field);print(json.dumps(dict(source=key,extent=planes[-1],cells=row['cells'],dofs=row['mixed_dofs'],energy_J=row['energy_J'],differences=[v['relative_native_vs_own_free_space'] for v in comparisons])),flush=True)  #: Record exact reproducible source/mesh/coefficients and actual progress.
        if len(frames[key])==2:domains[key]=observe_domains(frames[key],solutions[key],boxes,3)  #: Require exact fixed inner/observer geometry and current for finite-domain comparison.
    if cell_keys(frames['mirror'][0]['mesh'])!=cell_keys(frames['mirror_reference'][0]['mesh']):raise ValueError('Matched current-representation frame changed')  #: Isolate the old versus complementary current at exactly the same native magnetic mesh.
    pairings=[('uniform','mirror',0),('uniform','mirror',1),('mirror','mirror_reference',0)];pairs=[]  #: Compare orientations at each domain and current representations on the same mirror frame.
    for a,b,i in pairings:  #: Retain actual physical signed vector changes separately from each source's native-reference difference.
        x,y=rows[a][i],rows[b][i];pairs.append(dict(first=a,second=b,half_extent_m=x['half_extent_m'],native_relative_change=[relative(p['B_average_T'],q['B_average_T']) for p,q in zip(x['observation']['probes'],y['observation']['probes'])],free_space_relative_change=[relative(p['fine']['B_average_T'],q['fine']['B_average_T']) for p,q in zip(references[a],references[b])],relative_energy_change=(y['energy_J']-x['energy_J'])/y['energy_J'],same_magnetic_cell_partition=cell_keys(frames[a][i]['mesh'])==cell_keys(frames[b][i]['mesh'])))  #: Distinguish the controlled same-frame source change from joint source/mesh orientation changes.
    save(args.output/'summary.json',dict(inputs=inputs,source_sha256={k:fingerprint(s) for k,s in sources.items()},actual_native_magnetic_solves=sum(map(len,solutions.values())),actual_new_DC_solves=0,actual_new_planar_solves=0,cut_current_A=current,boxes_m=boxes,references=references,rows=rows,domains=domains,pairs=pairs,certified_error_bound=False))  #: Publish only actual complete solved comparisons and explicitly reused source fields.


if __name__=='__main__':main()  #: Enable an explicit standalone reproducible QA execution.
