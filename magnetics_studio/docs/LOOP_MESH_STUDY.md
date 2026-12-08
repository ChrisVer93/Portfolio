# Task S018 / v0.9.47 — exact interlevel magnetic-field changes

8 December 2026. Source-only numerical qualification using the existing finite-current application formulation. This increment adds an independent nested-cell field comparison, a controlled residual-driven h study and negative-control tests. It adds no production PDE, estimator, marking, stopping, boundary, source or frontend-control algorithm. All production engine Python files except browser version metadata remain byte-identical. Practical open-terminal singularities and reliable higher-order adaptation remain pending.

## Physical problem, units and boundaries

The existing closed finite copper annulus has inner/outer radii0.010/0.014m, thickness0.004m, conductivity58e6S/m, voltage circulation0.001V, angular/radial/axial cells[8,1,1] and48conductor tetrahedra. Solve this conduction source once: actual cut current13.956675808618982A. Governing conduction laws J=-sigma grad(phi) in A/m² and div J=0 in A/m³ use the existing voltage-cut seam closure and insulating physical walls. The actual recovered conservative RT0 affine current, explicit full return path, voltage/current normalization, source geometry and stored free-space reference vectors are retained unchanged across every magnetic solve. The sharp polygonal closed-loop source is not a smooth circle, a complete transformer, an open terminal-connected application or a new terminal singularity qualification.

The magnetic domain is homogeneous vacuum, mu0=4pi1e-7H/m; B=curl A in T and curl(B/mu0)=J. The unchanged native engine transfers actual tetrahedral vertices/topology and uses order-zero HCurl and the existing reduced-gradient mixed gauge, with H1 order1 multiplier. Weak form:

integral [curl A dot curl v + grad p dot v + grad q dot A]/mu0 dV = integral J dot v dV.

With A,v in Tm, p,q in T, all integrated terms have joule units. The multiplier is mathematical gauge enforcement; physical W=integral |B|²/(2mu0)dV, and half source work=integral J dot A/2dV. No artificial gauge energy is included. The source load is exactly the saved parent-affine RT0 current J(x)=J_centroid+div(J)(x-centroid)/3 on source-owned cells and zero in air. Original complete-gradient source compatibility, free-row algebraic residual and source-work/physical-energy checks remain in the engine, unchanged.

Homogeneous tangential A is imposed on the complete finite polygonal cylindrical boundary. Two separate fixed domains have radius/axial half-height pairs(0.08,0.08)m and(0.26,0.26)m. Original radial air planes[.022,.04,.08]m and axial planes[.01,.03,.08]m are retained; the larger domain appends[.14,.26]m in both directions. Two central-hole subdivisions remain. The existing S017 exact source/inner-cell guard builds the larger domain without re-solving copper. Source canonical JSON SHA256 is 054693e03e70bbda8849577c9c3044ced7d0611d393eea94e0619f1713afaf72 in both fixed-domain sequences. This is one fresh source solve, not a bit-identical reuse of the historical S017 source; the saved prior_source_comparison.json shows that only solver/seconds differs, while every physical source leaf is identical. An initial QA assumption that the entire historical snapshot hash would match was rejected before publication because the fingerprint intentionally includes that timing metadata. No load is changed within this S018 study.

## Actual h-refinement and exact comparison

At each fixed boundary, the established order-zero residual and interior tangential-H jump proxy is evaluated on the accepted field. Existing deterministic largest-first bulk marking selects at least30percent of its squared-indicator mass. Existing Netgen bisection/conformity closure refines a detached candidate. The existing source binder requires every copper child wholly contained in an original source parent and complete original parent volume coverage, retaining the exact affine current. Existing domain-volume and exterior-face checks guard the candidate. Three levels are actually solved on each domain; both sequences stop at the declared pass limit, not a convergence target. There is no higher-order enrichment/fallback in this new study, and no increased production budget.

The new `tools/loop_mesh_difference.py` compares only native order-zero fields, whose curls are piecewise constant. Higher-order centroid samples are explicitly rejected. It requires identical complete source snapshots and domain plane/hole metadata, finite complete coordinates/field vectors, valid tetrahedral indices, no duplicate physical tetrahedron, and at most30000cells per comparison. It independently recomputes each stored energy from complete B vectors and physical volumes. It finds every fine tetrahedron's unique coarse parent through physical AABB shortlist followed by all16vertex/barycentric tests. No node-index identity or nearest-centroid interpolation is used. Complete child volumes must reproduce each coarse magnetic cell within1e-9relative tolerance. This separately checks magnetic-domain coverage, in addition to the production source-parent coverage.

For fine child k with volume V_k, vector B_h,k and coarse-parent vector B_H,parent(k), the comparison integrates exactly for these constant fields:

D = sum_k V_k |B_h,k-B_H,parent(k)|²/(2mu0) [J],
W_h = sum_k V_k |B_h,k|²/(2mu0) [J],
r = sqrt(D/W_h) [dimensionless],
d = |D-(W_h-W_H)|/max(|D|,|W_h-W_H|,1e-30J).

For nested conforming spaces, unchanged compatible source and exact solves, Galerkin orthogonality gives D=W_h-W_H. Here d is a numerical interlevel consistency check. “Exact” refers to analytic integration of the represented constant fields without quadrature approximation; floating geometry and linear solves are not certified interval arithmetic. It is **not** the unknown true continuum error, a calibrated estimator, a reliability constant or a stopping rule. Zero fields have D=0 and undefined relative r=null. The helper does not import/revalidate arbitrary conductor meshes: actual source-tag containment comes from the established builder/refiner proofs saved with every refinement. Unchanged source metadata alone would not establish that an unrelated mesh carried the same current.

## Actual six-case results

| Fixed domain radius/half-height m | Level | Tetrahedra | Mixed DOFs | Physical energy microjoule | Same-source free-space vector differences: centre / off-axis / axial |
| --- | --- | --- | --- | --- | --- |
| .08 | 0 | 1848 | 2775 | 2.024632617300 | 8.93528% / 8.39634% / 18.83863% |
| .08 | 1 | 4066 | 5913 | 2.302242367756 | 5.45125% / 6.72496% / 21.09908% |
| .08 | 2 | 10511 | 14704 | 2.528395051277 | 8.61909% / 7.89319% / 23.77233% |
| .26 | 0 | 3960 | 5727 | 2.030671726030 | 8.65771% / 8.19622% / 13.23179% |
| .26 | 1 | 7650 | 10945 | 2.308265293012 | 4.87281% / 6.62434% / 15.44948% |
| .26 | 2 | 14005 | 19618 | 2.529941384875 | 8.61811% / 7.90747% / 18.49484% |

| Domain m | Comparison | Exact D microjoule | Relative interlevel B norm | Relative nested-energy defect |
| --- | --- | --- | --- | --- |
| .08 | 0→1 | .277609750455 | 34.72497% | 2.49814e-14 |
| .08 | 1→2 | .226152683521 | 29.90738% | 7.11627e-14 |
| .26 | 0→1 | .277593566982 | 34.67862% | 3.81418e-16 |
| .26 | 1→2 | .221676091863 | 29.60085% | 1.25378e-13 |

All coarse magnetic-cell child-volume errors are at most1.11023e-15. Both domains retain the identical complete source SHA and actual current. Physical energies rise, and interlevel norms decrease over these two comparisons, but local probe differences are nonmonotonic. The first two residual-proxy values also fall6.51260→3.72198 on the small domain and6.50292→3.71730 on the larger domain; the last level proxy is not computed because no further marking is requested. Do not infer the unmeasured final proxy or a true-error decrease. These results do not certify convergence, monotone point accuracy, a full transformer or a refined-source limit.

Probe coordinates are[0,0,0],[.004,.002,.003],[0,0,.03]m. Reference vectors are the existing nonsingular free-space Biot-Savart integration of the identical saved RT0 current, not Maxwell output. Their quadrature uncertainty is not freshly certified. Native probes use the unchanged incident-cell interior fraction1e-7 and volume-weighted trace averages. As cells change, point sampling changes; point differences combine discretisation, finite-boundary and sampling effects. No exact free-space-reference spatial energy norm is available in this increment. Comparisons between the two domains at a given level are separate outcomes, not a common-mesh boundary-only estimate after independently driven adaptation.

## Tests and reproduction

```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python tools/benchmark_loop_mesh.py output-directory
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m unittest tests.test_loop_mesh_difference -v
python tools/verify_suite.py --output separate-profile-directory --timeout 120
python tools/verify_suite.py --output separate-profile-directory --audit
```

Development NumPy2.3.5/SciPy1.17.0 and pinned NGSolve/Netgen6.2.2608 are used; no new mandatory runtime dependency is added. Four independent synthetic methods check the exact unit-tetrahedron vector integral, zero-mean child perturbation and energy identity, amplitude/zero scaling, caller preservation, and corrupt source/domain/order/geometry/field/energy rejection. One separate actual native method solves before/after a single marked-cell refinement and checks full-domain parent coverage and the Galerkin identity. These five methods overlap discovery and are not summed into full regression counts. Six separately saved study solves provide the tabulated observations; synthetic fixtures are labelled and are not FEM/hardware evidence.

Full regression uses a detached checkout to preserve historical fixture-writing outputs. `sample_results/mesh_s018/` contains all six matching frames/native fields/coefficients, all four exact child-parent comparison maps, summary and raw logs, focused/native/interface/browser evidence, full source-bound regression receipts and publication status. The standalone numbered report gives every added/replacement executable/declaration line, complete code, exact patches/line numbers/hashes, equations/source/boundary/gauge/model conditions, raw logs and limits. Baseline hashes and changed-file snapshots are under `verification/s018_baseline/`; benchmark/comparison/tests/report authoring are QA only.

## Publication and remaining scope

The prior S017 Windows failure was a missing existing test fixture, already synchronised and locally checked. The later Pages run47900337399 ended startup_failure without jobs. On8December the permitted failed-jobs retry returned GitHub403 “This workflow run cannot be retried”; its underlying startup cause is not diagnosed. No authentication/security setting is changed. New-source CI and any development executable are recorded only if actually observed; older successful Windows smoke is not attributed to this source. Pages runs original reference Python in WebAssembly; native adviser/CAD/Netgen remain desktop-only. No permitted clean-Windows10/11offline/no-Python-installed launch/open/save/solve/cancel/export qualification is inferred.

This remains a limited linear homogeneous closed-source pilot. Practical open-terminal singularities, whole transformer conductor/core coupling, curved/current-source refinement, reliable higher-order error-driven refinement, native nonlinear/AC, resolved losses, circuit/transient/thermal/capacitance, genuine FEMM/Maxwell/COMSOL/Flux/hardware comparison and complete dependency/data redistribution audit remain open. Higher-order application solves still require one pass. Next: practical source/terminal singularities and calibrated local-error behaviour on controlled magnetic meshes before higher-order marking or stopping claims.
