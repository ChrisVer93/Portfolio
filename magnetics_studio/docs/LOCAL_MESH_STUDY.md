# S015 — fixed-domain mesh dependence of local error capture

This source-only study extends S014's actual same-cell localisation observations from 100 to a finer fitted tetrahedral mesh, at permeability contrast 2000 and native HCurl orders 2 and 3. It does not enable higher-order adaptive marking. Each mesh is independently generated: cell-array indices are local to one result and are never paired between meshes. Historical S014 coarse cases are reused with their exact hashes; the two finer cases are newly solved and integrated.

## Physical model and unchanged algorithms

The domain is the unit cube, SI length L=1 m. The fitted interface is y/L=0.37. Reluctivity is nu_left=1/mu0 and nu_right=nu_left/2000 (A/(m T)). Global T=(0,0,J0 y), J0=1 A/m², gives J=curl(T)=(J0,0,0) with no impressed sheet at the interface. The outer tangential vector potential is zero. Material traces obey continuity of normal B and tangential H in the exact transmission problem. This remains an x-independent mathematical reference rather than a finite solved winding/core/device.

The unchanged native form is integral[nu curl(Ah).curl(v) + gamma nu Ah.v] dV = integral[T.curl(v)] dV, with gamma=1e-8/L² (m^-2), gradient suppression and sparse Cholesky. Actual free-equation residual, source work and energy balance are checked. Physical energy Wh=1/2 integral nu|Bh|² dV (J) excludes the artificial gauge energy. The true squared B-energy norm error is E²=2Wexact+2Wh-4Wsource (J), retaining the original gauge correction through measured source work. Small algebraic residual is not field accuracy.

The independent finite Fourier field and positive-series global norm reference are unchanged from S013/S014; see LOCAL_ERROR_CALIBRATION.md for the complete mode/transmission derivative equations. Cell errors eK,N²=integral_K nu|Bh-BN|² dV use element-owned integration points at cutoffs N=127/255 and quadrature orders 24/32. The norm triangle interval [max(0,sqrt(eN²)-Ttail)²,(sqrt(eN²)+Ttail)²] accounts for spectral omission only, assuming the supplied integral is exact. It does not certify quadrature or floating arithmetic. Empirical L1 cell-integral change must remain <=0.02 and the known global error must lie in the spectral-only interval before a fresh case is saved.

## Mesh comparison

For each diagnostic, sort actual squared-metric entries descending with original-index ties. Select the smallest prefix carrying at least theta=0.5 of that diagnostic. Report its integrated truncated-reference squared-error fraction, selected count and separately labelled equal-count reference ranking. These are recalculated from complete arrays rather than trusting saved summary values. Null diagnostics remain unavailable. The tool validates geometry/connectivity, unique element IDs, cell-array lengths, finite nonnegative sums, both spectral levels and both quadratures.

Compare only cases with exactly matched source/material/interface/length/gauge settings and approximation order, strictly decreasing requested maxh and increasing actual tetrahedron count. Record the ratio of global relative B-energy errors and the signed change in captured squared-error fraction. Do not interpret a changed requested mesh control as actual refinement, compare unrelated cell indices, fit a universal reliability constant, or infer domain convergence from fixed-domain cases.

Reproduce from the delivered source root with the pinned optional NGSolve environment:

```
python -m tools.benchmark_local_current sample_results/local_mesh_s015/fine_p2.json --order 2 --maxh-m .25 --contrast 2000
python -m tools.benchmark_local_current sample_results/local_mesh_s015/fine_p3.json --order 3 --maxh-m .25 --contrast 2000
python -m tools.local_mesh_study sample_results/local_mesh_s015/study_p2.json sample_results/local_error_s014/contrast_2000_p2.json sample_results/local_mesh_s015/fine_p2.json
python -m tools.local_mesh_study sample_results/local_mesh_s015/study_p3.json sample_results/local_error_s014/contrast_2000_p3.json sample_results/local_mesh_s015/fine_p3.json
python -m unittest discover -s tests -p test_local_mesh_study.py -v
```

The four new unit methods use explicitly synthetic accounting/corruption fixtures. They are not FEM evidence. Numerical credit comes from the two actual fresh native solves, complete cell/reference arrays, original source/energy checks and actual case logs. Baseline hashes, report generator, logs and numerical study scripts are QA only and introduce no mandatory application dependency.

## Limits and next work

This is an empirical mesh-dependence check in one fitted high-contrast fixed-domain geometry. It does not qualify source singularities, expanded domains, arbitrary curved/device geometry, estimator equilibration, local reliability constants, error bounds or higher-order marking. All production engine/diagnostic/refinement algorithms remain byte-identical. Higher orders still require one pass. Continue source-singularity/domain and p-aware/equilibrated reliability qualification, finite copper/returns/terminals/core, matched adviser/FEM, native nonlinear/AC and the full stationary programme. Genuine commercial/hardware and permitted clean-Windows10/11 offline/no-Python-installed qualification remain pending. Development CI is separately observed; it is not final release qualification.

## Actual S015 observations

Both fresh finer cases passed source/energy/algebraic closure and the original local-reference quadrature/global-error consistency checks. The 100-cell rows below are exact reused S014 evidence, not fresh solves. The 399-cell rows are fresh S015 native solves and integrations. Capture values are fractions of integrated truncated-reference squared error, expressed as percentages.

| Order | Tetrahedra | Relative B-energy-norm error | Set capture | Projection capture | Residual capture |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 100 | 17.3274% | 39.2321% | 41.1887% | 42.7064% |
| 2 | 399 | 7.6636% | 42.7289% | 49.3985% | 42.7613% |
| 3 | 100 | 4.1439% | 36.7152% | 46.4676% | 43.1518% |
| 3 | 399 | 1.3512% | 52.9329% | 60.1633% | 43.7853% |

The finer order-2 subsets contain 36/41/30 cells for Set/projection/residual; order-3 subsets contain 37/34/17. The corresponding finer-cell quadrature L1 relative changes are 0.0001811164 and 0.0007947085. The spectral tail-norm/true-error-norm upper sensitivities are 0.0026233481 and 0.0148790985. Full spectral-only subset intervals, reference rankings, actual selected indices, both integration levels, SI tetrahedra and source/diagnostic arrays remain in the result JSON and separate exhaustive report. No general ordering, adaptive refinement improvement or certified local error bound is inferred from these two matched mesh pairs.

Final source-bound reference profile: 53 completed modules, 243 passes, 68 explicit optional native/CAD skips, no failure/error/unverified outcomes. All four new synthetic-accounting methods passed; they overlap discovery and are not added to its counts. Actual native qualification comes from the two fresh finer solves and unchanged original DOM/native HTTP test. Original105JavaScript+76polynomial checks and genuine Pyodide reference2D3D/AC/export/cancel/state-retention checks passed. Initial forced-pure/inherited-environment attempts were stopped with actual exit130 after budget issues and are retained without passing credit; 14 historical fixture files were restored exactly before final preservation checks. The fresh final reference environment uses NumPy2.3.5/SciPy1.17.0 without optional CAD/native packages or forced pure-Python mode. Separate native environment uses NGSolve/Netgen6.2.2608. None of these Linux checks establishes clean Windows release qualification.
