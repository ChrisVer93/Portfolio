# S023 / v0.9.52 — fixed-interior rectangular exterior domains

Christian Verrecchia, 15 December 2026. Objective: improve the interpretation of finite-boundary sensitivity by retaining every tetrahedron of an inner physical box, then independently varying the outer air mesh and the finite boundary. This bounded source-only QA study uses the unchanged production DC/current/native PDE and original S022volume probe. No new application GUI, production marker/stopping rule or native nonlinear/AC capability is added.

## Physical model, source and boundary conditions

Reuse the exact genuine S021n2closed rectangular copper source, SHA256cdd061ab6981c7544e853853e1e723d32373e0c76fb1730d8dfe9ed7e0f8a1aa. The complete snapshot includes288source tetrahedra, finite scalar/DC/current/terminal/reference data and I=11.876715755707258A. L=.01m, thickness=.002m, sigma=58e6S/m, voltage jump=.001V. Copper occupies[-2L,2L]^2minus the square hole(-L,L)^2, z=+-T/2. A paired coincident right-arm y=0voltage-jump seam excites all four finite return arms; all physical walls are insulating. This is a complete finite-current source with an ideal cut, not a practical external lead/load circuit. The prior31.23%raw-to-reconstructed centroid-current correction remains; current conservation does not qualify constitutive/source accuracy or corner peaks.

Magnetic medium: homogeneous vacuum, mu0=4pi1e-7H/m. B=curl A[T], curl(mu0^-1curl A)=J[A/m2]. Weak curl energy plus the unchanged mixed scalar gauge constraint are assembled by existing NGSolve/Netgen6.2.2608, using HCurlorder0(nograds) and H1order1. Tangential A=0on the complete actual finite outer box, with no physical gauge energy or added magnetic mass penalty. Original source-gradient compatibility, full sparse residual, physical energy/source-work and45000mixed-DOF ceilings remain active. B is genuinely constant per order-zero tetrahedron. No new native formulation or budget increase.

## Controlled mesh construction and checks

New shell_frame keeps every actual source coordinate, both near-source axial air planes z=+-L, and the source surfaces z=+-T/2. Explicit half-plane lists add symmetric Cartesian exterior coordinates. Six source-compatible Freudenthal tetrahedra fill each brick. Source membership is matched by all four exact physical vertices with explicit zero-current air, not centroid or nearest-cell interpolation. Recovered current is copied without re-solving or normalizing it. Limit5shell half-planes and30000tet; no native resource ceiling is raised.

D004uses[.04]; D008coarse[.04,.08], D008fine[.04,.06,.08], D016coarse[.04,.08,.16], D016fine[.04,.06,.08,.12,.16]m. All3000tetrahedra of the originalD004box, including every conductor and inner air cell, remain exactly once in every larger case. Source SHA256, physical coordinates and source ownership are checked. Added cells are air. Complete physical cube volumes are independently summed and compared with(2D)^3; changed/duplicated cells, boundary labels, source data and unsupported order fail closed. Hash binding protects accidental stale results, not maliciously recomputed provenance. These checks apply to valid supported builder partitions; equal total volume alone cannot establish nonoverlap for arbitrary imported meshes.

The same-boundary coarse/fine variants refine only the exterior to the.04m inner box. They are NOT claimed globally nested tetrahedral FE spaces: nonuniform Cartesian interval splitting can cross an older exterior tetrahedron. Their energy/probe sensitivities are measured directly. Each actual smaller-to-larger comparison listed below DOES retain every complete tetrahedron of its smaller box, permitting a distinct exact zero-extension check.

## Exact discrete zero-extension accounting

W=integral |B|^2/(2mu0)dV[J]. Extend the smaller solved A by zero outside its tangential-zero finite boundary; its B is Bsmall inside and zero in added air. Because the entire old tetrahedral partition is retained, the extended HCurlfield is in the larger trial space (up to gauge representation, with compatible source). The discrete Galerkin identity is Wlarge-Wsmall=integral |Blarge-Bsmall_extended|^2/(2mu0)dV. The adapter independently integrates the inner vector difference and the actual added-shell field norm, then compares their sum with the stored energy increment. It first recomputes each complete constant-cell energy and requires unchanged accepted frame/field bindings.

This is an exact algebraic/discrete relationship subject to floating arithmetic and the stated space/source conditions; it does not bound the unknown continuum, local, source or infinite-domain error. An energy-increment identity is not an accuracy certificate or a new stopping rule. Relative rB=sqrt(difference_energy/Wlarge) is an inter-domain discrete change, not true error. All vector terms are in tesla, cell volumes in m3, energy in joules. No gauge energy is included.

## Fixed physical observations and independent reference

Use exactly the three S0222mm cubic air probes, centred at(0,0,0),(0,0,.01),(.003,.002,.008)m. Bbar=sum(intersection_volume*Bcell)/8e-9m3, integrating signed vector components before norms. The final benchmark explicitly checks identical positive-intersection physical tetrahedron keys and weights across all five meshes; only native node/cell numbering may change. Every actual source/frame/field is fully bound before observation, and source-copper overlap is rejected. This is a finite-volume observable, not a point sample.

Reference is the unchanged, independently integrated same-current free-space Biot-Savart Q5source/observer3volume average saved by S022. There is no new independent/commercial reference solve in this increment. The earlier source-rule and observer-rule changes<=9.482e-6and8.159e-6relative are numerical sensitivity observations, not certified quadrature bounds. Finite-box native versus infinite-space reference still differs in boundary condition. Geometry/current source, inner mesh and observer are controlled here; continuum boundary convergence and source/inner-mesh accuracy remain unproved.

## Actual final native cases

| Case | Shell half-planes m | Tetrahedra | Mixed DOFs | Energy microJ | Centre diff | Axial diff | Off-axis diff |
|---|---|---:|---:|---:|---:|---:|---:|
|D004|[0.04]|3000|4851|2.076768285145|4.496941%|24.769971%|36.580512%|
|D008_coarse|[0.04, 0.08]|6048|9375|2.170110268226|1.061273%|18.539288%|31.437390%|
|D008_fine|[0.04, 0.06, 0.08]|10584|15979|2.174986821088|0.943820%|18.195345%|31.158106%|
|D016_coarse|[0.04, 0.08, 0.16]|10584|15979|2.181282527291|0.839230%|17.779448%|30.811550%|
|D016_fine|[0.04, 0.06, 0.08, 0.12, 0.16]|25272|36963|2.186300755547|0.805290%|17.426956%|30.525085%|

The final benchmark freshly solved all5cases at order0; largest25272tet/36963mixedDOF fits unchanged limits. Main source is reused, not freshly re-solved. Separate focused execution includes an actual n1DCsource and2native fields in one method. A preliminary five-case execution occurred before adding the explicit probe-weight equality assertion; its complete arrays/log and exact prior source text/hash are retained in sample_results/domain_s023_preliminary/. The final5cases were freshly reexecuted after that guard. Preliminary cases are not added to final study counts.

D004 -> D008_coarse: rB=0.207394679465; inner difference energy=5.38624100763e-08J; added-shell energy=3.94795730042e-08J; relative energy-increment identity defect=9.68420579428e-14.

D008_coarse -> D016_coarse: rB=0.071567284436; inner difference energy=6.30860453115e-09J; added-shell energy=4.86365453422e-09J; relative energy-increment identity defect=8.37674940731e-13.

D004 -> D008_fine: rB=0.212504638034; inner difference energy=5.92578430355e-08J; added-shell energy=3.89606929077e-08J; relative energy-increment identity defect=1.0510454005e-13.

D008_fine -> D016_fine: rB=0.0719369261971; inner difference energy=6.60681952982e-09J; added-shell energy=4.70711492908e-09J; relative energy-increment identity defect=1.14931541071e-13.

## Measured exterior-mesh and domain sensitivity

For each pair below, relative vector change=||Bbar_second-Bbar_first||/||Bbar_second||; relative energy change=Wsecond/Wfirst-1. These are observed changes with signed vectors, not bounds. Same-boundary coarse/fine pairs hold the full.04m inner partition fixed. Domain pairs retain the full smaller-domain partition.

{'first': 'D008_coarse', 'second': 'D008_fine', 'relative_energy_change': 0.002247145195358291, 'relative_probe_change': [0.0019898885371940167, 0.004251704192365925, 0.004188912448654808]}

{'first': 'D016_coarse', 'second': 'D016_fine', 'relative_energy_change': 0.002300586097112589, 'relative_probe_change': [0.0020360241075464626, 0.004318244515031866, 0.004258442420938339]}

{'first': 'D008_coarse', 'second': 'D016_coarse', 'relative_energy_change': 0.005148244874447538, 'relative_probe_change': [0.004529002501401836, 0.009326414082888142, 0.009334181089555159]}

{'first': 'D008_fine', 'second': 'D016_fine', 'relative_energy_change': 0.005201840465974161, 'relative_probe_change': [0.004575020070204821, 0.009392830183772068, 0.009403390479213396]}

The outer-mesh-only vector changes are about0.20–0.43%, versus final larger-domain axial/offaxis reference differences17.43%/30.53%. The centre reference difference is0.805%, but that isolated observation does not qualify the other probes or design accuracy. These limited coarse/fine and.08/.16m comparisons do not certify boundary convergence; further exterior resolution and larger domains could change the response. Large remaining disagreement cannot be assigned uniquely to one source/inner-mesh defect without additional controlled refinement. The earlier stretched-domain comparison mixed changed old air cells with boundary movement; the new retained-interior study removes that particular confound.

Because both magnetic comparisons use exactly the same recovered current, its raw-to-reconstructed31.23%correction is a separate physical-source qualification issue; it does not by itself explain a same-current FEM-versus-Biot-Savart disagreement.

## Tests, reproduction and evidence limits

Run python -m unittest discover -s tests -p test_rectangular_domain.py -v. Four focused methods passed with native installed: exact inner/source preservation; bad plane/source controls; changed geometry/duplicate volume/boundary/order guards; and2genuine native fields with independent positive shell energy, zero-extension identity, stale-vector and changed-energy rejection. Focused counts overlap normal discovery, not summed. Reference-only regression skips the one optional native method explicitly. Actual source and fields are solved; synthetic integrity-receipt mutation is only a negative control, not numerical evidence.

Run python tools/benchmark_rectangular_domain.py sample_results/domain_s023 from the canonical source archive, which contains the required exact prior S021source/S022references. This freshly regenerates all5nativefields, complete meshes/current/coefficients/energies/probes/weights and4zero-extension comparisons. Native environment: Python3.12, NumPy2.3.5/SciPy1.17.0, NGSolve/Netgen6.2.2608; independent geometry/accounting is source-only QA. Original JS, DOM/nativeHTTP and genuine Pyodide workflows remain separately checked; DOM geometry is synthetic. Full supervised source-bound regression and current-source publication receipts accompany the report. Optional native/CAD profile skips remain explicit.

The original browser reference Python runs in WebAssembly on Pages; native adviser/CAD/Netgen and this shell study remain desktop/source-only. Successful Windows DEVELOPMENT build/smoke does not establish permitted clean Windows10/11offline/noPythoninstalled launch/open/save/solve/cancel/export, full physical/commercial validation or final feature completion. Geometry CAD availability and adviser success do not qualify the legacy core-screening bridge's CadQuery version mismatch. No independently downloaded binary, FEMM/Maxwell/COMSOL/Flux/hardware field result or commercial parity is claimed.

## Next physics and programme limits

Continue controlled inner-air/source and thickness refinement, source reconstruction and practical rounded corner/contact/return/lead effects. Keep the observer fixed while separating those errors. Extend full polynomial-cell volume integration and establish p-aware/equilibrated reliability before higher-order marking/stopping. Matched whole-transformer/adviser FEM, native nonlinear/AC, circuit/transient/loss/capacitance/thermal/force workflows, independent external validation, full inventory, redistribution/data rights and clean-Windows qualification remain pending. Historical source/evidence/reports and canonical version guards are preserved. ZIP_LZMA requires Python extraction; Explorer remains unqualified.
