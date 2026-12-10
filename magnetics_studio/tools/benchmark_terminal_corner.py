"""Reproducible finite-terminal conduction study; optional development dependencies."""
import argparse,json,sys  #: Parse a deliberate output destination and persist complete reproducible numerical results.
from pathlib import Path  #: Resolve this checkout and separate generated evidence from runtime code.
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))  #: Support direct CLI execution using the exact delivered application engine.
from tools.terminal_corner import solve_corner,reference_2d  #: Exercise original3D conduction and independently assembled planar references.
parser=argparse.ArgumentParser();parser.add_argument('output',type=Path);args=parser.parse_args();args.output.mkdir(parents=True,exist_ok=True);rows=[];references=[]  #: Require an explicit evidence directory and initialise complete case inventories.
for partial in (False,True):  #: Compare full-cap and partial-contact models under identical physical dimensions and drive.
    for n in (4,8,16,32):  #: Refine the physical xy mesh while retaining one extrusion layer.
        result=solve_corner(n=n,partial=partial);name=f'conductor_{int(partial)}_{n}.json';(args.output/name).write_text(json.dumps(result,separators=(',',':'))+'\n')  #: Save complete actual mesh, potentials, raw current vectors and terminal/power evidence for each solve.
        row=dict(partial=partial,n=n,file=name,cells=len(result['mesh']['tetrahedra']),resistance_ohm=result['resistance_ohm'],relative_current_imbalance=result['relative_current_imbalance'],relative_power_error=result['relative_power_error'],**result['metrics']);rows.append(row);print(json.dumps(row),flush=True)  #: Record inspectable physical observations and real execution progress.
    for order,divisor in ((2,16),(3,16),(3,32)):  #: Separate polynomial-order and mesh-size dependence of the independent planar reference.
        reference=reference_2d(partial=partial,order=order,h=.01/divisor);reference['partial']=partial;references.append(reference);print(json.dumps(reference),flush=True)  #: Retain all actual native reference DOFs, conservation checks and finite-radius vectors.
bar=solve_corner(shape='bar');analytic=.03/(58e6*.01*.002);summary=dict(rows=rows,references=references,bar=dict(resistance_ohm=bar['resistance_ohm'],analytic_resistance_ohm=analytic,relative_error=abs(bar['resistance_ohm']/analytic-1)))  #: Include a genuinely solved analytic straight-bar control with exact SI resistance.
(args.output/'summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary['bar']),flush=True)  #: Persist the complete bounded study inventory without bundling optional native libraries.
