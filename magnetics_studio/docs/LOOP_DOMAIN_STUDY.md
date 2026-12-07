# Task S017 / v0.9.46 — fixed-current exterior-domain sensitivity

7 December 2026. This is a source-only qualification increment using the existing finite-current application formulation. It adds a guarded development study and negative-control tests. It adds no application boundary editor, new magnetic formulation, native AC feature, reliability bound or higher-order marking rule.

## Physical problem and explicit assumptions

A homogeneous isotropic copper annulus has inner radius 0.010 m, outer radius 0.014 m, axial thickness 0.004 m, conductivity 58e6 S/m and an imposed 0.001 V circulation. The angular faceting has eight sectors and one radial/axial conductor subdivision (48 source tetrahedra). These are deliberately coarse polygonal copper cells, not a smooth curved conductor, a winding envelope or an open terminal-driven application. The existing scalar conduction/cut-seam closure solves the current once. The saved conservative RT0 reconstruction is reused unchanged in all magnetic domains: total cut current 13.956675808618982 A. The source has an explicit full return path, not a single straight current filament. Practical terminal/source singularity qualification remains pending.

The conductor equations are J = -sigma grad(phi) (A/m²), div J = 0 (A/m³), with the existing cut voltage and periodic seam closure, insulating physical walls and conservative shared normal fluxes. The source implementation, current recovery and all engine equations remain byte-identical to S016. Domain frames contain the entire solved source snapshot, including source geometry, reconstructed current, excitation and stored free-space references. SHA256 of canonical sorted finite JSON is e083aaaef02ba402f4bafbac70d8f326c52b975f26ca619279d36f162edb91df for this actual run.

The magnetic material is vacuum everywhere, nu = 1/mu0, mu0 = 4 pi 1e-7 H/m; copper has no magnetic permeability contrast in this static benchmark. B = curl A (T); curl(nu curl A) = J. Each bounded polygonal cylindrical domain has homogeneous tangential A on its complete outer boundary, including end caps. No infinite elements/open-boundary exact condition is used. The physical energy W = integral |B|²/(2 mu0) dV (J), source work = integral J dot A/2 dV (J), and source-mode energy inductance L = 2W/I² (H) refer to this prescribed circulating finite-current mode, not an isolated wire's inductance or a transformer magnetising/leakage decomposition.

The unchanged native engine transfers the exact tetrahedral topology to Netgen and uses NGSolve HCurl order 2 or 3 with reduced gradients, H1 order 1 gauge multiplier, and mixed weak form:

integral [curl A dot curl v + grad p dot v + grad q dot A]/mu0 dV = integral J dot v dV.

The multiplier enforces a gradient gauge; no artificial gauge energy is added. With A and v in T m, p and q have units T in this mu0-scaled form, so grad p has units T/m and both mixed cross terms have the same integrated joule units as the curl term. The multiplier is a mathematical gauge variable; only B-energy and J dot A are physical energy. The native load uses each original source cell's exact RT0 affine vector, J(x)=J_centroid+div(J)(x-centroid)/3, with zero air current. Complete higher-order gradient compatibility, free mixed-row residual and physical energy identity are independently recomputed by the existing solver. Small residuals/identities do not measure physical field accuracy.

## Domain-only construction and acceptance checks

The original radial air planes [0.022,0.040,0.080] m and axial half-height planes [0.010,0.030,0.080] m are retained. Two central-hole cells and every original physical tetrahedron are retained. Append [0.14], then [0.14,0.26], then [0.14,0.26,0.50] m to both plane lists. The resulting radial-boundary/axial-half-height pairs are (0.08,0.08), (0.14,0.14), (0.26,0.26), (0.50,0.50) m. Angular faceting stays eight sectors; new large exterior shells are coarse. Their aspect ratios are not independently optimised in this increment.

`tools/loop_domain.py` uses the established `fit_mesh` builder and never resolves/rescales the source. Detached copies prevent caller edits from changing the baseline. The acceptance guard requires identical complete source hashes, increasing retained plane prefixes, identical inner-hole count, every original tetrahedron exactly once with identical physical vertex coordinates and source tag, no duplicate physical cell, no new current-carrying cell, and exact once-only coverage of all 48 source cells. Vertex-coordinate sets are used because adding axial shells reindexes nodes. The saved proofs retain all 1848 baseline magnetic cells, with 0/960/2112/3456 added air cells. This is an exact common-inner-mesh/current identity check, not a floating nearest-centroid match.

This helper validates study frames made by the established mesh builder; it is not a new arbitrary untrusted mesh importer or an independent mesh-quality certification. The production mesh builder already checks source coverage/exterior faces and budgets. The domain guard is separately corrupted in tests for a changed reconstructed current, moved inner vertex, duplicated current ownership, moved original radial/axial plane and altered hole partition. All are rejected. Source/request ownership is tested by subsequent nested mutations.

## Independent references and actual results

Probe coordinates in metres: centre [0,0,0], off-axis [0.004,0.002,0.003], axial [0,0,0.030]. The native solver evaluates incident-cell interior traces (fraction 1e-7) and volume-weights multiple incident cells; this is the existing application policy, not exact pointwise singular-field recovery.

The same-source free-space reference is the existing full-volume Biot-Savart integration of the **same saved conservative RT0 source**, B(x)=mu0/(4pi) integral J(y) cross (x-y)/|x-y|³ dV. Its source-quadrature uncertainty is not freshly certified here. A separate independent cylindrical Gauss-Legendre integral uses the smooth annulus J_theta=C/r, C=sigma V/(2pi), with its voltage scaled by actual cut current / smooth analytic cut current. Thus both have the same circulation, but different current distributions/faceted geometry. Smooth quadrature orders 16 and 24 differ by at most 1.44e-14 in relative probe-vector norm. This demonstrates quadrature stability for that smooth reference, not RT0/current-source equality or physical experimental accuracy.

| Boundary radius = half height (m) | HCurl order | Tetrahedra | Mixed DOFs | W (microjoule) | Same-source free-space relative vector differences: centre / off-axis / axial |
| --- | --- | --- | --- | --- | --- |
| 0.08 | 2 | 1848 | 10455 | 2.667307614785 | 1.05747% / 2.24490% / 10.90125% |
| 0.08 | 3 | 1848 | 27519 | 2.751621792264 | 0.95793% / 0.75055% / 7.20821% |
| 0.14 | 2 | 2808 | 15707 | 2.672325574329 | 0.83011% / 2.07933% / 6.38608% |
| 0.14 | 3 | 2808 | 41507 | 2.756659980763 | 0.72957% / 0.52626% / 2.66709% |
| 0.26 | 2 | 3960 | 21983 | 2.673289556672 | 0.78814% / 2.04884% / 5.45402% |
| 0.50 | 2 | 5304 | 29283 | 2.673442494335 | 0.78000% / 2.04405% / 5.30238% |

Order-2 successive energy increases are 0.188128%, 0.036073%, 0.005721%. On the same 0.08/0.14 m domains, order 3 changes energy by about +3.1610%/+3.1558%. Therefore a small final domain-energy change does not qualify the remaining discretisation/source error. The off-axis/axial differences remain materially nonzero. The exact-current smooth-annulus comparisons are saved separately, not substituted for boundary-only error. No maximum-domain result is declared the true infinite-domain solution; no converged design/matrix/energy/error bound is claimed. The final shell is coarser than inner cells, so this is empirical fixed-inner-mesh boundary sensitivity, not independent control of outer-shell discretisation.

An exploratory full order-3 matrix requested the 0.26 m case and correctly stopped at the existing 45000 mixed-DOF budget. Its earlier completed rows and rejection traceback are preserved in `rejected_budget_probe.log`; it is not a passing case. The accepted plan explicitly uses order 3 only at 0.08/0.14 m and order 2 on all four domains (six complete cases). No budget was raised and no partial result is counted as completed. An initial negative test incorrectly attempted in-place mutation of an immutable vertex tuple; it was corrected to replace an actual retained conductor vertex. That initial test error is preserved, and the corrected four-method suite passes. This was a test-fixture error, not a production solver defect.

The first Windows publication failed before running the new suite because the existing `tests.test_loop_fem` fixture and its two existing transitive fixture modules had not been synchronised to the smaller GitHub checkout. The failure log is retained, no executable was built/published by that failed run, and the previous canonical working release was retained. All three original fixture files were then synchronised byte-identically, an isolated repository-style checkout passed all four new methods, and the workflow trigger was expanded to include all test changes. The Windows job now fixes OMP/OpenBLAS thread counts to one, matching the qualified isolated numerical execution profile. Final source-specific CI results are recorded separately after that correction; the failed run is never credited as a pass.

## Reproduction and evidence

Run from this source root in an isolated development environment with NumPy2.3.5, SciPy1.17.0 and pinned NGSolve/Netgen6.2.2608/netgen-occt7.8.1:

```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python tools/benchmark_loop_domain.py output-directory
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m unittest tests.test_loop_domain -v
python tools/verify_suite.py --output separate-profile-directory --timeout 120
python tools/verify_suite.py --output separate-profile-directory --audit
```

`sample_results/domain_s017/` contains complete baseline/current/frames, all six native volume fields/coefficients/probes, JSON summary, raw successful/rejected logs, exact source-bound regression receipts, JS/browser/native HTTP evidence and publication receipts. `verification/s017_baseline/` preserves exact preceding source hashes and changed-file baselines. The separate numbered HTML report gives all added/replacement executable/declaration lines, exact patches and per-line explanations including tests, workflow, version metadata and report authoring. These are development QA; no mandatory runtime dependency is introduced.

The native-enabled focused suite runs four methods including two actual mixed field solves. Full reference discovery uses a detached source copy because historical fixture-generating tests can write results; the delivered historical evidence remains protected. Optional compiled/CAD methods skipped there are labelled. Existing actual Pyodide reference2D/3D/AC/export/cancel/state-retention, original DOM/native HTTP and JavaScript checks are rerun. Pages uses the original reference solver in WebAssembly; native adviser/CAD/Netgen remain desktop-only. The initial source Pages run passed. Initial Windows publication failed before the new suite/build due to an omitted existing fixture; the corrected isolated checkout passes, but GitHub has not started a corrected-source run. Corrected-source Windows development smoke/new Release therefore remain pending; the previous executable release is preserved. See publication.json for exact commits, runs, guards and the dispatch blocker.

## Continuing scope and limitations

All 49 production engine Python files except browser version metadata remain unchanged. Higher-order application refinement still permits only one pass; no marker/stopping bound follows from this study. No open-terminal singularity, local h/p/refinement-domain interaction, curved source refinement, nonlinear/AC native application, Maxwell/FEMM/COMSOL/Flux/hardware comparison or clean permitted Windows10/11 offline launch/open/save/solve/cancel/export without Python installed is qualified here. Broader matched core/material/gap/winding/layer/MAS, solved copper/terminals, AC/loss/thermal/transient stationary coverage and redistribution review remain pending. Next: practical finite-current/terminal singularities and controlled magnetic refinement with domain/source effects separated, then p-aware/equilibrated reliability before higher-order marking. Programme completion is not implied by packaging or publication.
