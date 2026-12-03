"""Actual fitted-interface benchmark cases; development evidence generation only."""
import json,sys  #: Save exact source-specific numerical observations without modifying historical results.
from pathlib import Path  #: Resolve the delivered benchmark and a separate numbered evidence directory.
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))  #: Use only this delivered source tree and tracked reference mathematics.
from tools.benchmark_layered_current import run_case  #: Execute actual fitted material meshes and unchanged production diagnostics.
D=ROOT/'sample_results/layered_current_s013';D.mkdir(exist_ok=True);rows=[]  #: Preserve prior task models/reports byte-for-byte.
for contrast in (20.,2000.):  #: Separate moderate and high permeability contrast rather than extrapolating from one material ratio.
    for order,h in [(2,.4),(2,.25),(3,.4),(3,.25)]:  #: Compare two approximation orders on two independently generated fitted meshes.
        result=run_case(order,h,contrast);name=f'contrast_{int(contrast)}_p{order}_h{str(h).replace(".","_")}.json';(D/name).write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');row={k:result[k] for k in ('order','maxh_m','elements','space_dofs','physical_energy_J','truth','effectivity')};row.update(contrast=contrast,result_file=name);rows.append(row);print(json.dumps(row),flush=True)  #: Persist every real field-error/diagnostic observation, including full diagnostic cell arrays, immediately after its actual solve.
scaled=run_case(2,.2,20.,length_m=.5,current_density_Apm2=-2,reluctivity=2*run_case.__defaults__[-1]);(D/'scaled_case.json').write_text(json.dumps(scaled,indent=2,allow_nan=False)+'\n')  #: Independently solve reversed/doubled current, half-size geometry and doubled reluctivity with the same dimensionless fitted partition.
(D/'summary.json').write_text(json.dumps(dict(rows=rows,scope='Known global B-energy error only; no local exact-error map, general reliability, contrast robustness or adaptive qualification'),indent=2)+'\n')  #: Keep finite case-specific calibration separate from production adaptation and physical/commercial claims.
