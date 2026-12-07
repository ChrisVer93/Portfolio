"""Actual fixed-source native mixed-gauge exterior-domain study; development QA."""
import argparse,json,math,platform,sys,time  #: Select an evidence directory and record finite numerical results with actual platform/timing provenance.
from pathlib import Path  #: Locate delivered source and preserve complete frame/native outputs.
from importlib import metadata  #: Record the exact native numerical package versions actually used.
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))  #: Bind execution to this source checkout.
from engine.loop_fem import solve_loop_fem  #: Solve the conductor and baseline conforming magnetic model exactly once.
from engine.loop_native import solve_native_transfer  #: Execute the production finite-current mixed-gauge HCurl solver unchanged.
from tools.loop_domain import extend_domain,check_extension  #: Establish exact fixed-current/common-inner-mesh evidence for every domain.
from tests.test_loop_fem import request  #: Use the original explicit finite-copper loop benchmark in SI units.
from tests.test_closed_loop import independent_field  #: Compute independent smooth-annulus Biot-Savart reference vectors.


def save(path,value):  #: Preserve complete inputs, fields and coefficients without nonfinite JSON placeholders.
    path.write_text(json.dumps(value,allow_nan=False)+'\n')  #: Write actual reproducible evidence into the selected directory.


def main():  #: Separate exterior-boundary sensitivity from approximation-order and smooth-source differences.
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('output',type=Path);args=parser.parse_args()  #: Require an explicit development evidence destination.
    args.output.mkdir(parents=True,exist_ok=True);base=solve_loop_fem(request());save(args.output/'baseline.json',base)  #: Run one actual conductor solution and retain the complete reference magnetic solve.
    source=base['source'];ratio=source['terminal_current_into_conductor_A']['high']/source['analytic_cut_current_A']  #: Match the independent smooth-annulus reference to the same actual circulation in amperes.
    smooth=[[v*ratio for v in independent_field(source['input'],p,24)] for p in source['input']['probes_m']]  #: Integrate the separate smooth geometry rather than calling the recovered-current reference exact for another source.
    smooth16=[[v*ratio for v in independent_field(source['input'],p,16)] for p in source['input']['probes_m']]  #: Independently check cylindrical reference quadrature stability at every probe.
    rows=[]  #: Retain every actual domain/order result, including nonmonotone physical comparisons.
    for additions in ([],[.14],[.14,.26],[.14,.26,.5]):  #: Retain the full original radial and axial plane prefixes while moving only exterior boundaries.
        frame=extend_domain(base,base['input']['radial_air_m']+additions,base['input']['axial_air_m']+additions);proof=check_extension(base,frame);radius=frame['input']['radial_air_m'][-1]  #: Build from the same saved current and prove exact common-inner-cell retention.
        save(args.output/f'frame_{radius}.json',frame)  #: Preserve every physical mesh and current snapshot independently of native coefficient numbering.
        for order in ((2,3) if radius<=.14 else (2,)):  #: Keep order-3 comparisons on the two smaller domains within the existing 45000-DOF production budget.
            started=time.perf_counter();native=solve_native_transfer(frame,order);save(args.output/f'native_{radius}_p{order}.json',native)  #: Execute and save the actual production mixed-gauge solve on the transferred source.
            row=dict(radius_m=radius,axial_half_height_m=frame['input']['axial_air_m'][-1],order=order,tetrahedra=len(frame['mesh']['elements']),proof=proof,seconds=time.perf_counter()-started,mixed_dofs=native['mixed_dofs'],energy_J=native['energy_J'],energy_inductance_H=native['energy_inductance_H'],source_gradient_compatibility=native['source_gradient_compatibility'],relative_residual=native['relative_residual'],relative_energy_identity_error=native['relative_energy_identity_error'],probes=native['probes'],matched_current_smooth_relative_differences=[math.dist(p['B_T'],b)/math.sqrt(sum(v*v for v in b)) for p,b in zip(native['probes'],smooth)])  #: Keep solver identities, exact-current free-space comparisons and smooth-geometry comparisons distinct.
            rows.append(row);print(json.dumps(row),flush=True)  #: Emit genuine raw numerical outcomes after each completed solve.
    summary=dict(rows=rows,current_A=source['terminal_current_into_conductor_A']['high'],matched_current_smooth_B_T=smooth,smooth_reference_quadrature_relative_changes=[math.dist(a,b)/math.sqrt(sum(v*v for v in a)) for a,b in zip(smooth,smooth16)],versions={n:metadata.version(n) for n in ('numpy','scipy','ngsolve','netgen-mesher','netgen-occt')},python=sys.version,platform=platform.platform())  #: Record the actual physical normalization, independent reference stability and dependency provenance.
    save(args.output/'summary.json',summary)  #: Publish completed finite evidence without interpreting empirical differences as error bounds.


if __name__=='__main__':  #: Keep importing the benchmark free of solves or native dependencies.
    main()  #: Execute only through the explicit development command.
