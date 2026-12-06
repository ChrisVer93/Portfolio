"""Actual singular-corner calibration cases; no application marking change."""
import json,sys  #: Persist genuine finite native evidence and progress for independently generated meshes.
from pathlib import Path  #: Resolve the exact delivered source and separately numbered case directory.
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))  #: Bind all diagnostic/reference imports to this checkout.
from tools.benchmark_corner import run_case  #: Execute the actual boundary-driven HCurl solve and independent physical-error reference.
D=ROOT/'sample_results/corner_s016';D.mkdir(exist_ok=True);rows=[]  #: Preserve new evidence separately from all historical tasks.
for order in (2,3):  #: Compare both supported higher orders without enabling production adaptation.
    for h in (.55,.35):  #: Independently generate coarse/finer meshes on the same fixed physical L-prism.
        print('actual corner',order,h,flush=True);r=run_case(order,h);name=f'p{order}_h{h}.json';(D/name).write_text(json.dumps(r,indent=2,allow_nan=False)+'\n');rows.append(dict(order=order,maxh_m=h,elements=r['elements'],space_dofs=r['space_dofs'],relative_B_energy_error=r['relative_B_energy_error'],effectivity=r['effectivity'],direct_volume_integrations=r['direct_volume_integrations'],error_squared_J=r['error_squared_J'],result_file=name));(D/'summary.json').write_text(json.dumps(dict(rows=rows,scope='Boundary-driven geometric singularity, not practical current-source/domain/marking/Maxwell qualification'),indent=2)+'\n');print(json.dumps(rows[-1]),flush=True)  #: Save only completed checked cases and retain full numerical/model/diagnostic/mesh evidence.
