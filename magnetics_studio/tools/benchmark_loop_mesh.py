"""Actual fixed-current, fixed-domain magnetic h-refinement study; development QA."""
import argparse,json,math,sys,time  #: Select an evidence destination and retain real finite measurements and timings.
from pathlib import Path  #: Bind all imports and outputs to the delivered source.
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))  #: Execute the exact delivered solver and QA adapters.
from engine.loop_fem import solve_loop_fem  #: Obtain one actual conductor solution and conforming baseline magnetic model.
from engine.loop_native import solve_native_transfer  #: Reuse the unchanged native mixed-gauge finite-current formulation.
from engine.loop_adaptive import residual_indicators,refine_frame  #: Use existing order-zero residual marking and actual Netgen bisection/source binding.
from tools.loop_domain import extend_domain,fingerprint  #: Build two nested exterior domains from one immutable solved source.
from tools.loop_mesh_difference import compare_nested  #: Independently integrate complete interlevel vector changes on actual parent/child cells.
from tests.test_loop_fem import request  #: Reuse the explicit SI finite-copper loop fixture already synchronised to GitHub.


def save(path,value):  #: Persist complete actual source frames, fields, mesh ownership and measurements.
    path.write_text(json.dumps(value,allow_nan=False)+'\n')  #: Reject nonfinite JSON placeholders instead of labelling partial data valid.


def main():  #: Separate magnetic h-refinement from source changes and outer-boundary movement.
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('output',type=Path);args=parser.parse_args();args.output.mkdir(parents=True,exist_ok=True)  #: Require one explicit source-only evidence directory.
    base=solve_loop_fem(request());save(args.output/'baseline.json',base);rows=[];comparisons=[];stops=[]  #: Solve the source only once and preserve all actual study outcomes.
    for additions in ([],[.14,.26]):  #: Select the original and expanded physical boundaries without altering copper or existing inner planes.
        frame=extend_domain(base,base['input']['radial_air_m']+additions,base['input']['axial_air_m']+additions);radius=frame['input']['radial_air_m'][-1];previous=None  #: Prove the initial domain extension through existing exact source/inner-cell guards.
        for step in range(3):  #: Keep the existing bounded native pilot range while comparing up to three actually solved h levels.
            started=time.perf_counter()  #: Record observed solve time without a cross-platform performance claim.
            try:native=solve_native_transfer(frame,0)  #: Solve the actual fixed-current mixed system on this physical mesh.
            except ValueError as error:  #: Preserve earlier accepted solves only for the explicit production space ceiling.
                if str(error)!='Native mixed loop space exceeds 45000 DOFs':raise  #: Propagate every unexpected geometry, source, dependency or numerical failure.
                stops.append(dict(radius_m=radius,attempted_level=step,status='budget_limit'));break  #: Do not count an oversized candidate as converged or solved.
            if fingerprint(frame['source'])!=fingerprint(base['source']):raise ValueError('Study current changed')  #: Refuse any accidental source mutation before accepting measurements.
            save(args.output/f'frame_R{radius}_h{step}.json',frame);save(args.output/f'native_R{radius}_h{step}.json',native)  #: Save complete matching physical mesh, coefficients and constant curl fields.
            row=dict(radius_m=radius,level=step,cells=len(frame['mesh']['elements']),mixed_dofs=native['mixed_dofs'],energy_J=native['energy_J'],seconds=time.perf_counter()-started,same_source_probe_differences=[p['relative_vector_difference'] for p in native['probes']],source_gradient_compatibility=native['source_gradient_compatibility'],relative_residual=native['relative_residual'],relative_energy_identity_error=native['relative_energy_identity_error'])  #: Keep physical probe comparisons distinct from solver and source identities.
            rows.append(row);print(json.dumps(row),flush=True)  #: Emit actual accepted outcomes, including unfavorable field comparisons.
            if previous is not None:  #: Compare only genuinely solved nested levels on the same physical domain.
                difference=compare_nested(previous[0],previous[1],frame,native);difference.update(radius_m=radius,from_level=step-1,to_level=step);comparisons.append(difference);save(args.output/f'difference_R{radius}_h{step}.json',difference)  #: Retain complete fine-to-coarse cell maps, exact norm accounting and energy-orthogonality defects.
            previous=frame,native  #: Keep the accepted field separate from the subsequent refinement candidate.
            if step==2:stops.append(dict(radius_m=radius,status='pass_limit'));break  #: A completed level cap is not an accuracy/convergence declaration.
            indicators=residual_indicators(frame,native);total=math.fsum(indicators);marked=[];mass=0.  #: Reuse actual measured current residuals and tangential-H jumps without redefining the estimator.
            for i in sorted(range(len(indicators)),key=lambda i:(-indicators[i],i)):  #: Keep deterministic existing bulk marking at fraction0.3.
                marked.append(i);mass+=indicators[i]  #: Accumulate actual marked residual mass in joules.
                if mass>=.3*total:break  #: Stop only when the declared bulk fraction is covered.
            row.update(marked_cells=marked,marked_indicator_fraction=mass/total,relative_residual_indicator=math.sqrt(total/(2*native['energy_J'])))  #: Preserve exact marks/proxy measurements without equating them to field error.
            frame,proof=refine_frame(frame,set(marked));row['source_binding']=proof  #: Run existing native conformity closure and exact parent-affine current preservation.
    save(args.output/'summary.json',dict(rows=rows,comparisons=comparisons,stops=stops,source_sha256=fingerprint(base['source']),current_A=base['source']['terminal_current_into_conductor_A']['high'],scope='Fixed recovered RT0 current; separate fixed exterior domains; native order-zero h refinement; no true-error bound'))  #: Save all actual level changes and resource stops with explicit physical scope.


if __name__=='__main__':main()  #: Run the source-only study only through an explicit command.
