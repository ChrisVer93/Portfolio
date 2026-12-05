"""Compare local-error localisation across independently solved meshes; QA only."""
import argparse,hashlib,json,math  #: Parse explicit saved cases and bind finite offline comparisons to their exact bytes.
from pathlib import Path  #: Resolve source evidence without modifying an application project.
from tools.local_error_metrics import compare_selection  #: Recompute bulk capture with the existing spectral-only uncertainty semantics.


def summarize_case(case):  #: Validate a complete local-reference result before accepting mesh-dependent observations.
    n=case['elements'];cells=case['mesh']['cells'];nodes=case['mesh']['nodes_m'];levels=case['local_reference_levels'];truth=case['truth']  #: Keep physical geometry and reference evidence associated with their original solved mesh.
    if case['problem']!='localization on fitted two-material constant-current cube' or case['order'] not in (2,3) or not math.isfinite(truth['relative_B_energy_error']) or truth['relative_B_energy_error']<=0:raise ValueError('Unsupported or unresolved physical reference')  #: Limit comparisons to the unchanged fitted cube benchmark with resolved positive global error.
    if type(n) is not int or n<=0 or len(cells)!=n or len({c['id'] for c in cells})!=n:raise ValueError('Missing or duplicate mesh cell identity')  #: Reject incomplete or duplicate cell maps rather than comparing mismatched arrays.
    if any(len(p)!=3 or any(not math.isfinite(v) for v in p) for p in nodes) or any(len(c['vertices'])!=4 or len(set(c['vertices']))!=4 or any(type(i) is not int or not 0<=i<len(nodes) for i in c['vertices']) for c in cells):raise ValueError('Invalid SI tetrahedral geometry')  #: Verify real three-dimensional vertices and valid four-node cell connectivity.
    if [v['cutoff'] for v in levels]!=[127,255]:raise ValueError('Expected both declared spectral levels')  #: Require the existing independent truncation sensitivity evidence.
    for level in levels:  #: Check each actual spectral and quadrature observation without certifying numerical integration.
        if [v['quadrature_order'] for v in level['integrations']]!=[24,32]:raise ValueError('Expected both declared quadratures')  #: Reject missing integration-resolution comparisons.
        for integration in level['integrations']:  #: Validate every same-cell reference array used in the study.
            values=integration['cell_error_squared_J']  #: Preserve the result's own cell ordering rather than matching indices between different meshes.
            if len(values)!=n or any(not math.isfinite(v) or v<0 for v in values) or not math.isclose(math.fsum(values),integration['total_error_squared_J'],rel_tol=1e-12,abs_tol=0.):raise ValueError('Cell error array or sum mismatch')  #: Refuse corrupt, negative, undefined or misaligned local errors.
        if not math.isfinite(level['cell_quadrature_l1_relative_change']) or not 0<=level['cell_quadrature_l1_relative_change']<=.02:raise ValueError('Unresolved cell quadrature sensitivity')  #: Retain the original empirical two-percent integration acceptance condition.
    last=levels[-1];errors=last['integrations'][-1]['cell_error_squared_J'];comparisons={}  #: Use the finest retained spectral/quadrature observation for every offline comparison.
    for name,metric in case['metric_cell_values_J'].items():  #: Recompute each actual diagnostic independently of previously saved summary values.
        comparisons[name]=None if metric is None else compare_selection(metric,errors,truth,last['tail_norm_squared_upper_J'])  #: Preserve genuinely unavailable diagnostics without inventing an empty or zero metric.
    return dict(order=case['order'],maxh_m=case['maxh_m'],elements=n,space_dofs=case['space_dofs'],source=case['source'],relative_B_energy_error=truth['relative_B_energy_error'],quadrature_l1_relative_change=last['cell_quadrature_l1_relative_change'],tail_norm_relative_to_true_error=last['tail_norm_relative_to_true_error'],comparisons=comparisons)  #: Keep global field error, local capture and two distinct uncertainty observations separate.


def compare_meshes(cases):  #: Compare a matched physical problem over independently generated meshes without cross-mesh cell pairing.
    rows=sorted((summarize_case(c) for c in cases),key=lambda r:-r['maxh_m'])  #: Order actual observations by decreasing requested mesh size.
    if len(rows)<2 or any(r['source']!=rows[0]['source'] or r['order']!=rows[0]['order'] for r in rows):raise ValueError('Mesh study needs at least two matched source/material/boundary/order cases')  #: Refuse silent changes to current, length, material, interface, gauge or approximation order.
    if any(not math.isfinite(r['maxh_m']) or r['maxh_m']<=0 for r in rows) or any(b['maxh_m']>=a['maxh_m'] or b['elements']<=a['elements'] for a,b in zip(rows,rows[1:])):raise ValueError('Study requires distinct successively finer actual meshes')  #: A changed requested control alone is insufficient evidence of mesh refinement.
    changes=[dict(coarse_elements=a['elements'],fine_elements=b['elements'],relative_error_ratio=b['relative_B_energy_error']/a['relative_B_energy_error'],capture_change={name:None if a['comparisons'][name] is None or b['comparisons'].get(name) is None else b['comparisons'][name]['truncated_error_fraction']-a['comparisons'][name]['truncated_error_fraction'] for name in a['comparisons']}) for a,b in zip(rows,rows[1:])]  #: Measure observed global error ratios and percentage-point capture changes without inferring monotone reliability.
    return dict(rows=rows,changes=changes,used_for_refinement=False,certified_error_bound=False,scope='Specific fixed-domain matched mesh observations; no cross-mesh cell correspondence, adaptive refinement, source-singularity/domain-expansion or general reliability qualification')  #: State the exact empirical scope and preserve the production refinement gate.


if __name__=='__main__':  #: Keep all saved-case comparison explicit and outside application solve actions.
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('output',type=Path);p.add_argument('cases',type=Path,nargs='+');a=p.parse_args();r=compare_meshes([json.loads(f.read_text()) for f in a.cases]);r['inputs']=[dict(path=str(f),sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in a.cases];a.output.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n')  #: Persist finite source-bound observations without rewriting any supplied solved case.
