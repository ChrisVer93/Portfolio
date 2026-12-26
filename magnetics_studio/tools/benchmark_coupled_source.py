"""Actual common-frame coupled n/m source refinement and complementary current study."""
import argparse,json,sys  #: Save exact genuine source, frame, field and observations.
from pathlib import Path  #: Require an explicit detached output destination.
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))  #: Use the delivered checkout's own original kernels.
from tools.oriented_current import fixed_oriented_source  #: Execute fresh voltage-pilot and fixed-current DC solves.
from tools.oriented_magnetic_frame import oriented_frame  #: Build exact finite copper/current-compatible magnetic partitions.
from tools.extruded_current_reference import lift_reference  #: Actually solve the matched independent planar complementary current.
from tools.coupled_source_comparison import rebind_common,compare_common  #: Isolate source changes on an exactly identical ordered magnetic mesh.
from tools.rectangular_refinement import solve_checked  #: Solve actual native fields under unchanged budgets.
from tools.polynomial_volume_probe import average_native  #: Integrate signed complete curl-polynomial air observations.
from tools.volume_probe import reference_average  #: Independently observe each actual current in free space.
from tools.benchmark_oriented_transfer import save,relative  #: Retain exact JSON and signed-vector relative differences.
from tools.loop_domain import fingerprint  #: Bind complete source and solution identity.

def main():  #: Execute the fixed-current study with actual separate source and magnetic solves.
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();out=a.output;out.mkdir(parents=True,exist_ok=True);root=Path(__file__).resolve().parents[1]  #: Require a detached destination and bind previous probe geometry.
    prior=json.loads((root/'sample_results/oriented_convergence_s032/summary.json').read_text());boxes=prior['boxes_m'];target=prior['drive']['actual_current_A']  #: Carry forward the same physical circulation and finite air probe locations, not the old current or field arrays.
    sources={};drives={};references={};frames={};results={};rows={}  #: Retain actual separate source solves, free-space references and native fields.
    for name,n,m in [('coarse',1,1),('fine',2,2)]:  #: Double both in-plane and through-thickness subdivisions using nested uniform diagonal orientation.
        pilot,source,drive=fixed_oriented_source(n,m,'uniform',target);save(out/('pilot_'+name+'.json'),pilot);save(out/('source_'+name+'.json'),source);sources[name]=source;drives[name]=drive  #: Execute two genuine voltage solves per source and retain full raw and conservative fields.
    sources['complement'],complement=lift_reference(sources['fine']);save(out/'source_complement.json',sources['complement'])  #: Solve independent planar minimum-dissipation current and lift it on the exact fine copper topology.
    frames['coarse_own']=oriented_frame(sources['coarse'],[.04])[0];frames['fine']=oriented_frame(sources['fine'],[.04])[0]  #: Construct both true magnetic meshes on the same physical cube and retain the fine one as common partition.
    frames['coarse'],rebind=rebind_common(frames['fine'],sources['coarse']);frames['complement'],rebind_complement=rebind_common(frames['fine'],sources['complement'])  #: Keep identical native mesh/order with exact independently recovered source owners.
    for name,source in sources.items():  #: Calculate separate independent free-space observations for each actual conservative current.
        high=[reference_average(source,b,5,3) for b in boxes];low=[reference_average(source,b,3,3) for b in boxes];references[name]=dict(observations=high,relative_source_rule_change=[relative(a['B_average_T'],b['B_average_T']) for a,b in zip(low,high)])  #: Record source quadrature sensitivity separately from finite-domain/native discrepancies.
    for name,order in [('coarse_own',2),('coarse',0),('fine',0),('coarse',2),('fine',2),('complement',2)]:  #: Solve six genuine cases; compare order0/2 source effects, own vs common mesh, and fine vs independent complement.
        key=name+'_p'+str(order);frame=frames[name];field=solve_checked(frame,order);ob=average_native(frame,field,boxes,3);ob4=average_native(frame,field,boxes,4);results[key]=(frame,field);ref=references['coarse' if name=='coarse_own' else name]['observations']  #: Replay actual accepted fields at two observation orders and use each source's own independent reference.
        rows[key]=dict(cells=len(frame['mesh']['elements']),dofs=field['mixed_dofs'],order=order,energy_J=field['energy_J'],B_average_T=[x['B_average_T'] for x in ob['probes']],relative_own_free_space_difference=[relative(x['B_average_T'],y['B_average_T']) for x,y in zip(ob['probes'],ref)],relative_observer_rule_change=[relative(x['B_average_T'],y['B_average_T']) for x,y in zip(ob['probes'],ob4['probes'])],observation=ob)  #: Record measured finite-domain field discrepancy, genuine energies and separately measured observer quadrature effects.
        save(out/('frame_'+key+'.json'),frame);save(out/('field_'+key+'.json'),field);print(key,rows[key]['cells'],rows[key]['dofs'],rows[key]['energy_J'],rows[key]['relative_own_free_space_difference'],flush=True)  #: Retain complete actual accepted data and progress.
    comparisons={}  #: Use only exactly matched magnetic order and geometry in full-cell changed-current comparisons.
    for first,second in [('coarse_p0','fine_p0'),('coarse_p2','fine_p2'),('fine_p2','complement_p2'),('coarse_p2','complement_p2')]:  #: Distinguish coupled source refinement and independent complementary representation.
        q=compare_common(*results[first],*results[second],4);q5=compare_common(*results[first],*results[second],5);q['relative_rule_change_B']=abs(q['difference_energy_J']-q5['difference_energy_J'])/max(q5['difference_energy_J'],1e-30);q['relative_rule_change_J']=abs(q['current_difference_norm_squared_A2_per_m']-q5['current_difference_norm_squared_A2_per_m'])/max(q5['current_difference_norm_squared_A2_per_m'],1e-30);comparisons[first+'__'+second]=q;print(first,second,q['relative_J_norm_change'],q['relative_B_norm_change'],flush=True)  #: Compare full squared current and field differences at two independently evaluated positive quadrature rules.
    signed={}  #: Keep signed vector changes rather than subtract apparent scalar error magnitudes.
    for first,second in [('coarse_own_p2','coarse_p2'),('coarse_p0','fine_p0'),('coarse_p2','fine_p2'),('fine_p2','complement_p2')]:  #: Report coarse-source magnetic mesh change distinctly from fixed-mesh current effects.
        signed[first+'__'+second]=[[b-a for a,b in zip(x,y)] for x,y in zip(rows[first]['B_average_T'],rows[second]['B_average_T'])]  #: Store each actual signed component change in tesla at each finite probe.
    save(out/'summary.json',dict(actual_DC_passes=4,actual_planar_solves=1,actual_native_magnetic_solves=len(rows),target_current_A=target,boxes_m=boxes,drives=drives,complement=complement,common_binding=rebind,complement_binding=rebind_complement,source_sha256={k:fingerprint(v) for k,v in sources.items()},references=references,rows=rows,comparisons=comparisons,signed_changes_T=signed,certified_error_bound=False))  #: Publish explicit solved evidence and model-limited sensitivities, not a continuum error certificate.

if __name__=='__main__':main()  #: Enable exact reproducibility from this source checkout.
