# S022 / v0.9.51 — finite-volume magnetic observations

Christian Verrecchia, 14 December 2026. Objective: remove cell-trace point-location ambiguity from one explicitly defined finite-volume observable. This source-only QA adapter does not change a production FEM solve, source, material law, mesh, marker, GUI or accepted historical result. A volume average is a different physical observable from a point field; it is not a corrected point sample.

## Physical model and unchanged evidence

Reuse the six genuine S021 order-zero native linear magnetostatic solutions. Each has the identical complete n2 rectangular finite-copper RT0 current snapshot (288 conductor tetrahedra, I=11.876715755707258 A), fixed geometry L=10 mm, thickness=2 mm, sigma=58 MS/m and 1 mV voltage jump across the paired coincident right-arm seam. The four arms provide an explicit finite return. All physical conductor walls are insulating; currents satisfy the independently audited RT0 cell/face/wall/seam balances. This recovered current retains the prior31.23% raw-to-reconstructed centroid correction; conservation is not constitutive/source accuracy.

The native magnetic medium is vacuum (mu0=4 pi 1e-7 H/m), in a finite box with air half-extent D=.08 or .16 m, original tangential A=0 outer boundary and the existing mixed HCurl/gauge constraint. Equations: B=curl A [T], curl(mu0^-1 curl A)=J [A/m2], with the original source-gradient compatibility and gauge formulation. Lowest-order tetrahedral A gives constant cell B. Every complete source/frame/native field hash is checked before observation; stored coefficients, energy, point samples and current data are unchanged. Integrity hashes detect accidental stale data, not maliciously forged receipts.

The main study has ZERO new FEM solves: it reobserves six saved genuine native fields. A separate focused test freshly solves one n1 closed-loop native case and measures it; analytical fixtures are not counted as solved fields. Exact reused file SHA256 values are in sample_results/volume_s022/reused_fields.json. Historical meshes/fields remain in sample_results/refinement_s021/ unchanged.

## Observable, algorithm, SI units and assumptions

Define three axis-aligned2mm cubes centred at (0,0,0), (0,0,.01), (.003,.002,.008) m. All are wholly in zero-current air. The observable is vector Bbar=(1/Vp) integral_Vp B dV [T], with Vp=8e-9 m3. For constant-cell fields, Bbar=sum_t V(tet_t intersect probe)*B_t / Vp. Integrate signed components before taking a norm. Retain every positive physical weight and original cell ID; no centroid or nearest-cell selection, interpolation or trace tie convention is used.

Scale coordinates by the probe widths to a unit cube. Obtain four barycentric-positivity halfspaces from the tetrahedron affine inverse and add the six unit-cube planes. Normalize plane normals; enumerate all120triples of ten planes, solve nonparallel triples, and retain vertices satisfying every halfspace. Weld rounded dimensionless coincident vertices, discard lower-dimensional contacts and use a convex hull volume, rescaled to m3. AABB checks only shortlist possible overlaps. Determinant/plane thresholds and12decimal welding are floating geometry tolerances, not exact arithmetic or certified uncertainty. Ill-resolved hulls fail rather than silently omit cells. This bounded QA implementation uses NumPy/SciPy, not a new mandatory application dependency.

Require finite complete arrays, valid four-node indices, at most30000tet, no duplicate physical tetrahedra, and summed intersection volume equal to the declared probe volume within1e-7relative. Never renormalize incomplete coverage. The input is assumed to be a valid nonoverlapping accepted FEM partition; global equal covered volume alone cannot prove arbitrary meshes lack cancelling overlap/gap errors. Accepted whole-frame integrity preserves the original native mesh. Positive conductor overlap is rejected. Order1/2/3centroid summaries are rejected; full polynomial integration is future work. Caller data stays unchanged.

## Independent numerical comparison

Free-space Biot-Savart: B(x)=mu0/(4pi) integral J(y) cross (x-y)/|x-y|^3 dV_y. Use the exact same saved affine RT0 J [A/m2] and finite copper geometry. Independently volume-average this field using tensor Gauss observer rules2^3/3^3 and source tetrahedral Gauss-Duffy rules3^3/5^3. Only probe metadata changes on a detached reference request; all original physical source arrays and caller bytes remain unchanged. Observation nodes are nonsingular and outside the conductor for these cases. The reference helper is limited to caller-verified nonsingular air probes; it is not a near-copper singular quadrature method.

The comparison norm is ||Bbar_native-Bbar_Q5,obs3||2/||Bbar_Q5,obs3||2. Finite-box native boundaries differ from the reference's infinite domain. Differences include boundary and discretisation effects; they are not absolute accuracy or an exact bounded-PDE error. Separate domains use stretched exterior cells and do not isolate boundary truncation. Source- and observer-rule changes are numerical sensitivity observations, not certified quadrature uncertainty.

## Actual six-field results

| Air half-extent m | h level | Centre | Axial | Off-axis |
|---|---|---|---|---|
|0.08|0|13.304344%|40.964490%|50.854895%|
|0.08|1|18.675996%|39.779647%|49.883068%|
|0.08|2|8.942355%|24.459250%|36.690937%|
|0.16|0|24.344953%|60.937857%|67.886027%|
|0.16|1|20.341228%|46.015371%|55.449587%|
|0.16|2|16.056485%|42.300747%|52.301663%|

The smaller-box centre is still nonmonotonic across h levels (13.30→18.68→8.94%). Averaging reduces some differences from the prior point samples, but changing the observable does not prove the point field or volume average is accurate. No continuum/local-error bound, convergence certification or new stopping rule follows.

Maximum relative probe-volume closure defect: 2.220446049250313e-16. Intersected cell counts per observation: [[18, 24, 3], [18, 24, 3], [18, 48, 14], [18, 24, 3], [18, 48, 14], [18, 48, 14]].

Probe0: Q5/obs3 Bbar[T]=[-1.3882824434247569e-07, -1.388378022456404e-07, 0.00047527590105100046]; source-rule relative change=9.48192326816e-06; observer-rule relative change=8.15872329631e-06.

Probe1: Q5/obs3 Bbar[T]=[-7.732496693936234e-08, -7.71761368301974e-08, 0.0002776714852694322]; source-rule relative change=4.77280172587e-06; observer-rule relative change=3.61054405328e-06.

Probe2: Q5/obs3 Bbar[T]=[4.015600537797407e-05, 2.5957778780469304e-05, 0.00032596970216196817]; source-rule relative change=6.01372775473e-06; observer-rule relative change=5.51360754405e-06.

## Reproducible checks and acceptance

Run python -m unittest discover -s tests -p test_volume_probe.py -v with NumPy/SciPy and optional NGSolve6.2.2608. Five focused methods passed with native installed, including one genuine fresh native solve and signed-current reference reversal. Analytical tests independently check the unit simplex clipped by a half cube (volume5/48m3), zero-measure tangency, constant-vector invariance under translation/scale/vertex reversal, and a discontinuous signed two-region field with exact rectangular volume fractions. Negative checks cover missing/duplicate cells, NaN, zero-volume/outside probes, stale field binding, source-copper overlap and unsupported higher order. Synthetic bound fields are labelled analytical fixtures.

Run python tools/benchmark_volume_probe.py sample_results/volume_s022 to reobserve the unchanged canonical S021fields and regenerate complete weights/reference arrays. Python3.12, NumPy2.3.5/SciPy1.17.0 were used for clipping/reference QA. Optional native focused checks used NGSolve/Netgen6.2.2608. Raw focused, numerical study, regression, original JS, actual DOM/nativeHTTP and genuine Pyodide logs accompany the final report; local DOM layout is synthetic. Native/CAD optional skips in the reference-only regression remain explicit, and focused counts overlap discovery.

Original reference Python/WebAssembly remains the Pages backend; native adviser/CAD/Netgen and this observation QA are desktop/source-only. Windows DEVELOPMENT CI/build/smoke does not establish permitted clean Windows10/11offline launch/open/save/solve/cancel/export without Python installed. Frozen geometry CAD and adviser availability do not qualify the legacy core-screening bridge, which still expects a different CadQuery version. No independently downloaded binary, external FEMM/Maxwell/COMSOL/Flux/hardware result or solver parity is claimed.

## Remaining work

Qualify local/exterior resolution, source reconstruction/thickness and physical corner/contact/lead effects separately. Extend full polynomial-cell observation integration before higher-order volume claims; establish p-aware/equilibrated local-error reliability before higher-order adaptive marking/stopping. Continue matched whole-transformer/adviser FEM, native nonlinear/AC, circuit/transient/loss/capacitance/thermal/force workflows, independent validation, capability inventory, redistribution/data-rights audit and permitted clean-Windows final qualification. Historical reports/results and canonical identity/version guards are preserved. Source ZIP uses ZIP_LZMA and stdlib extraction; Explorer remains unqualified.
