"""Reproducible S032 fixed-source p/domain factorial and h sensitivity."""
import argparse,json,math,sys  #: Retain full solved evidence and explicit signed physical differences.
from pathlib import Path  #: Resolve an explicit output path and the exact prior study.
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))  #: Bind imports to the delivered checkout.
from tools.oriented_current import fixed_oriented_source  #: Actually solve a new mirrored coarse finite-current source at the prior solved circulation.
from tools.oriented_magnetic_frame import oriented_frame  #: Construct the same exact source-compatible inner magnetic partition.
from tools.rectangular_refinement import solve_checked  #: Execute actual source-bound native fields under unchanged resource ceilings.
from tools.oriented_magnetic_convergence import compare_polynomial  #: Integrate actual full-polynomial interlevel magnetic differences.
from tools.polynomial_volume_probe import average_native  #: Observe complete signed curl polynomials over finite air volumes.
from tools.volume_probe import reference_average  #: Compute independent same-current free-space Biot–Savart averages.
from tools.loop_domain import fingerprint  #: Record exact complete source and frame provenance.
from engine.loop_adaptive import refine_frame  #: Perform genuine conforming local magnetic refinement with fixed original source.
from tools.benchmark_oriented_transfer import save,relative  #: Retain finite exact JSON and nonzero-reference signed-vector comparisons.


def main():  #: Execute two DC passes and six actual native magnetic fields with one immutable current.
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();out=a.output;out.mkdir(parents=True,exist_ok=True);root=Path(__file__).resolve().parents[1]  #: Require a detached explicit output directory.
    reference=json.loads((root/'sample_results/oriented_transfer_s031/summary.json').read_text());target=reference['cut_current_A'][1];boxes=reference['boxes_m']  #: Use the prior actual circulation and exactly the same three finite physical observation volumes.
    pilot,source,drive=fixed_oriented_source(1,2,'mirror',target);save(out/'pilot_source.json',pilot);save(out/'source.json',source)  #: Solve both a pilot and adjusted drive; do not rescale old current arrays.
    frames={k:oriented_frame(source,planes)[0] for k,planes in [('d40',[.04]),('d80',[.04,.08])]}  #: Keep common inner cells and actual finite source identical across the exterior extension.
    refs=[reference_average(source,b,5,3) for b in boxes];refs_q=[reference_average(source,b,3,3) for b in boxes]  #: Independently calculate each current's own free-space volume average and source quadrature sensitivity.
    solutions={};rows={}  #: Store complete native fields and observation rows by physically explicit domain/order.
    def solve(key,frame,order):  #: Solve the actual native PDE, replay all accepted coefficients and retain physical vectors and energies.
        f=solve_checked(frame,order);ob=average_native(frame,f,boxes,3);ob4=average_native(frame,f,boxes,4);solutions[key]=(frame,f);rows[key]=dict(cells=len(frame['mesh']['elements']),order=order,dofs=f['mixed_dofs'],energy_J=f['energy_J'],B_average_T=[v['B_average_T'] for v in ob['probes']],relative_own_free_space_difference=[relative(v['B_average_T'],r['B_average_T']) for v,r in zip(ob['probes'],refs)],relative_observer_rule_change=[relative(v['B_average_T'],w['B_average_T']) for v,w in zip(ob['probes'],ob4['probes'])],observation=ob)  #: Preserve actual vector observables, full field replay and quadrature sensitivity independently of boundary discrepancies.
        save(out/('frame_'+key+'.json'),frame);save(out/('field_'+key+'.json'),f);print(key,rows[key]['cells'],rows[key]['dofs'],rows[key]['energy_J'],rows[key]['relative_own_free_space_difference'],flush=True)  #: Record exact reproducible geometry, coefficients and genuine solver progress.
    for k in frames:  #: Iterate over both exact nested physical domains.
        for order in (0,2):solve(k+'_p'+str(order),frames[k],order)  #: Execute the full matched two-by-two order/domain experiment.
    solve('d40_p3',frames['d40'],3)  #: Add higher-order enrichment on the smaller domain without exceeding the unchanged DOF ceiling.
    base,field=solutions['d40_p2'];marks=sorted({i for probe in rows['d40_p2']['observation']['probes'] for i in probe['cell_indices']});fine,h_proof=refine_frame(base,set(marks));solve('d40_h_p2',fine,2)  #: Refine only explicit air-probe intersection seeds with actual native conformity closure; retain unchanged physical current and exterior.
    pairs=[('d40_p0','d40_p2','p'),('d80_p0','d80_p2','p'),('d40_p2','d40_p3','p'),('d40_p0','d80_p0','domain'),('d40_p2','d80_p2','domain'),('d40_p2','d40_h_p2','h')];comparisons={}  #: Isolate each matched comparison rather than treating combined changes as one error estimate.
    for first,second,mode in pairs:  #: Execute each explicit matched field comparison.
        x,y=solutions[first],solutions[second];q=compare_polynomial(*x,*y,mode,4);q5=compare_polynomial(*x,*y,mode,5);q['relative_quadrature_change']=abs(q['difference_energy_J']-q5['difference_energy_J'])/max(q5['difference_energy_J'],1e-30);comparisons[first+'__'+second]=q;print(first,second,q['relative_B_norm_change'],q['relative_nested_identity_defect'],q['relative_quadrature_change'],flush=True)  #: Independently integrate the complete difference at two positive quadrature orders and record observed Galerkin identity discrepancy.
    interaction=[]  #: Retain the signed order/domain interaction for each actual physical probe.
    for i in range(len(boxes)):  #: Evaluate the signed factorial interaction independently at each physical probe.
        a,b,c,d=[rows[k]['B_average_T'][i] for k in ('d40_p0','d40_p2','d80_p0','d80_p2')];p40=[b[j]-a[j] for j in range(3)];p80=[d[j]-c[j] for j in range(3)];d0=[c[j]-a[j] for j in range(3)];d2=[d[j]-b[j] for j in range(3)];interaction.append(dict(p40_T=p40,p80_T=p80,domain_p0_T=d0,domain_p2_T=d2,interaction_T=[p80[j]-p40[j] for j in range(3)],closure_T=[p80[j]-p40[j]-d2[j]+d0[j] for j in range(3)]))  #: Difference-in-differences is a signed sensitivity, not independent additive true errors.
    save(out/'summary.json',dict(actual_DC_passes=2,actual_native_magnetic_solves=len(rows),drive=drive,source_sha256=fingerprint(source),boxes_m=boxes,reference=refs,relative_reference_source_rule_change=[relative(x['B_average_T'],y['B_average_T']) for x,y in zip(refs_q,refs)],rows=rows,comparisons=comparisons,h_marked_cells=marks,h_source_binding=h_proof,interaction=interaction,certified_error_bound=False))  #: Publish only actual solved comparisons and explicit model/normalisation limitations.


if __name__=='__main__':main()  #: Enable reproducibility from the exact delivered source.
