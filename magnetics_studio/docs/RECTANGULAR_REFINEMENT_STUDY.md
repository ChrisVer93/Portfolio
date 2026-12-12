# S021 / v0.9.50 — fixed-current rectangular-loop magnetic refinement

Christian Verrecchia · 12 December 2026. Development QA adapter and actual native h-refinement study. Production DC/current/native/meshing/marking/energy algorithms are unchanged. This increment generalises a QA metadata guard and adds explicit accepted-frame/field integrity before using existing residual marking. No new GUI source, higher-order adaptive marker or true-error stopping criterion is delivered.

## Objective and fixed physical model

S020 changed source resolution while measuring magnetic fields. Here solve the n2 rectangular copper source ONCE and retain its entire snapshot, including all raw/conservative current vectors, geometry, terminals, references and solver metadata, across every domain/level/enrichment. Current is11.876715755707258A. The copper occupies [-2L,2L]^2 minus(-L,L)^2, z in[-T/2,T/2], with L=.01m,T=.002m,sigma=58e6S/m,V=.001V,288source tetrahedra, a complete physical return and an exactly coincident impressed voltage-jump cut. All other conductor walls are insulating. Source RT0 trace/circulation checks remain required. Raw-to-conservative centroid correction is about31.23%; fixing the source does not qualify its constitutive accuracy. No source reconstruction is repeated during the magnetic sequence.

Use two separate fixed free-space magnetic boxes[-D,D]^3, D=.08m and.16m. Initial XY planes retain the original source lattice and±D. Initial Z planes are[-D,-L,-T/2,T/2,L,D]. Within EACH sequence, preserve the complete physical boundary, source and material while refining the magnetic mesh. Across the two boxes, outer cells stretch; their difference is not a pure boundary-error estimate. No core, nonlinear law, AC coupling, thermal feedback or loaded circuit is present. The S019 open-terminal models and arbitrary practical terminal/lead integration remain separate pending work.

## Equations, units and existing native algorithm

Original DC source: Jraw=-sigma*grad(phi)[A/m²], weak div(Jraw)=0, prescribed cap potentialsV/0 and insulating walls. Existing conservative RT0 source: J(x)=Jcenter+div(J)*(x-xcenter)/3, with exact shared normal currents, zero physical-wall flux and explicit matched cut circulation. Reconstructed J is not asserted pointwise equal to the original Ohmic gradient; original scalar Joule work is not relabelled reconstructed-current loss.

Native magnetostatics: B=curl(A)[T], curl(mu0^-1 curl(A))=J[A/m²], mu0=4pi*1e-7H/m. Existing mixed weak form integral((curl(A)·curl(v)+grad(p)·v+grad(q)·A)/mu0)dOmega=integral(J·v)dOmega. Apply homogeneous tangential A on the complete finite-box exterior and the existing exact mixed gauge. No artificial gauge mass energy is added. Before solving, independently test J against every supported nodal gradient. Recompute the true free-row residual and compare W=integral(|B|²/(2mu0))dOmega[J] with one-half integral(J·A)dOmega. Lmode=2W/I²[H] remains one fixed source-mode energy quantity, not a magnetising/leakage or general network equivalent.

## Integrity and source-preserving refinement

Canonical finite JSON SHA256 covers the complete frame (input, source and physical mesh), and a second SHA covers the complete actual native output excluding only its QA receipt. These are accidental-change integrity checks, not protection against deliberate forged hashes. Verify them before marking. Changed/stale fields, vectors, metadata, coefficients or geometry are rejected before residual evaluation. A native solve is preceded by independent RT0 trace audit and exact source-parent rebinding; any changed current/air tag is rejected. Recheck caller/frame bytes after solving and refinement. Complete source SHA is identical on every accepted frame.

Use the unchanged order-zero residual and interior tangential-H jump indicator: for constant cell B, etaK_volume=mu0*hK²*integralK(|J|²)dV, plus the existing mu0*hF*integralF(|n cross jump(H)|²)dS term split equally between neighboring cells. This is an uncalibrated squared proxy in joules. Deterministically select the largest contributions until at least30%of total proxy is covered. Existing Netgen performs genuine conforming local refinement. All child vertices must lie in one original source parent; every original copper parent volume must be completely retained. Independently verify complete magnetic-parent coverage in the interlevel comparison.

Run three accepted order-zero levels per fixed box, stopping at pass_limit. This is a declared study cap, not convergence. Original60000tet/30000node candidate,1536source-cell binding and45000mixed-DOF limits remain. Independent interlevel comparison retains its30000cell QA limit. Higher-order residual marking remains forbidden; after the h sequence, try order2 on accepted meshes newest-first and retain every budget rejection. Such enrichment is a separate one-pass solve on its selected older mesh.

## Exact interlevel accounting and metadata change

For fixed current/domain, constant-cell fields are integrated exactly on the actual fine-to-coarse tetrahedral map:

D_B=sum_child(Vchild*|Bfine-Bcoarse|²)/(2mu0)[J], r_B=sqrt(D_B/Wfine).

Independent Galerkin check D_B≈Wfine-Wcoarse uses separately recomputed complete physical energies. Every fine cell must be wholly inside exactly one coarse tetrahedron and every coarse parent volume must be covered once. Reject lost/duplicate/crossing cells, missing/nonfinite vectors, stale energies, changed source/domain or unsupported higher-order centroid-only data. These are interlevel changes, not the unknown continuum error or an accuracy bound.

The existing QA comparator previously required annular radial_air_m/axial_air_m/hole_cells keys. Its new guard requires equality of complete input metadata instead, enabling the rectangular air_half_extent_m schema without invented annular properties. This is a stricter metadata contract; all volume/vector/nesting mathematics and tolerances are unchanged. Existing five comparison tests and new rectangular synthetic tests cover this change.

## Independent local reference and observations

Retain fresh3³/5³ Gauss-Duffy Biot-Savart integration of the SAME fixed affine source. B=mu0/(4pi)*integral(J(x)cross(r-x)/|r-x|³)dV. Evaluate(0,0,0),(0,0,L),(.3L,.2L,.8L), all separated from copper. Rule differences are empirical cubature sensitivity, not certified uncertainty. Native values use the existing incident-cell volume-weighted trace average and1e-7interior approach; they are mesh-sensitive point observations. Report norm(Bnative-BQ5)/norm(BQ5) separately from source, energy and residual consistency.

## Actual fixed-source native h solves

|D[m]|h level|Tetrahedra|Mixed DOFs|W[microjoule]|Lmode[nH]|Three Q5-relative vector differences[%]|
|---|---:|---:|---:|---:|---:|---|
|0.08|0|3000|4851|1.8435476062|26.13916001|12.391163, 47.588614, 55.294318|
|0.08|1|6868|10127|2.0660777982|29.29435507|17.706779, 45.767293, 54.027999|
|0.08|2|13422|19319|2.2326746368|31.65648632|7.315330, 29.311285, 41.137878|
|0.16|0|3000|4851|1.5590392300|22.10519314|23.419530, 68.040139, 72.404314|
|0.16|1|8728|12901|1.8695932504|26.50845411|18.836788, 84.322669, 60.158951|
|0.16|2|20622|29725|2.0899281465|29.63252267|17.553709, 48.684803, 57.228707|

## Exact interlevel changes

|D[m]|Levels|Relative interlevel B norm[%]|Energy-identity relative defect|Maximum parent-volume relative defect|
|---|---|---:|---:|---:|
|0.08|0→1|32.81868201|1.66529e-14|8.88178e-16|
|0.08|1→2|27.31622356|2.07345e-13|1.11022e-15|
|0.16|0→1|40.75632458|3.7503e-15|8.88178e-16|
|0.16|1→2|32.46952722|7.73665e-14|1.22125e-15|

## Actual higher-order enrichment attempts

|D[m]|Attempted h level|Status|Mixed DOFs|W[microjoule]|Three Q5-relative vector differences[%]|
|---|---:|---|---:|---:|---|
|0.08|2|budget_limit|not solved|not solved||
|0.08|1|solved|38399|2.5583039159464014|9.235475, 14.067944, 11.746770|
|0.16|2|budget_limit|not solved|not solved||
|0.16|1|budget_limit|not solved|not solved||
|0.16|0|solved|17651|2.273326530282187|19.317334, 35.877015, 28.650384|

Six order-zero solves, four exact comparisons and two actual order-two enrichments completed. Three higher-order candidates exceeded the unchanged DOF ceiling and are not counted as solved. Both h sequences ended at pass_limit. Complete frames, native coefficients/fields, exact parent maps, marks, source identity and actual stop records are retained.

## Interpretation and unresolved accuracy

Energy increases on each nested sequence and interlevel norms decrease, but they remain large: final changes are about27.3%and32.5%. Point behavior is nonmonotonic. On D=.08m the centre discrepancy first worsens12.39%→17.71%, then improves to7.32%; the other final order-zero probe discrepancies remain29.31%/41.14%. On D=.16m the axial discrepancy worsens68.04%→84.32%before falling to48.68%, with the other final discrepancies17.55%/57.23%. Decreasing residual proxies or increasing energy are insufficient to qualify local fields.

The admitted D=.08m higher-order solve is on h1, not final h2, and has9.24%/14.07%/11.75%point differences. On D=.16m both refined higher-order candidates exceed the ceiling; the admitted order2field is the original h0 with19.32%/35.88%/28.65%differences. No higher-order adaptive accuracy or final-h2 higher-order solve is claimed. Source reconstruction, unresolved sharp corners/thickness, finite boundary, mesh quality, observation operator and cubature effects remain separate. The generic QA metadata guard and integrity receipts do not calibrate a physical estimator.

Full source SHA: cdd061ab6981c7544e853853e1e723d32373e0c76fb1730d8dfe9ed7e0f8a1aa. It covers exactly the same solved source object across every domain/level. It is not asserted identical to S020's fresh full snapshot because /solver/seconds changes between independent runs. No physical current change is hidden within this study. A separate source_continuity.json check confirms every source leaf except solver/seconds is equal to the preceding S020 n2 source.

## Reproduction and execution categories

Use isolated optional numpy2.3.5/scipy1.17.0/ngsolve6.2.2608 development dependencies, OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1. The separate full reference regression contains numpy/scipy/jsonschema4.26.0 and explicitly skips optional native/CAD checks. New QA/reference/report code is not a mandatory runtime dependency.

```
python -m unittest tests.test_rectangular_refinement tests.test_loop_mesh_difference -v
python tools/benchmark_rectangular_refinement.py /absolute/output
python tools/verify_suite.py --output /absolute/profile --timeout 120
python tools/verify_suite.py --output /absolute/profile --audit
python verification/build_s021_report.py --preflight
python verification/build_s021_report.py
```

All10focused methods passed locally, including3methods with actual native field execution; these overlap discovery and are not summed. Actual native lower/higher-order refinement and unchanged annular comparison tests, original JavaScript, original DOM/nativeHTTP and genuine Pyodide execution are recorded separately. Local DOM geometry is synthetic. The exhaustive report embeds actual per-module source-bound logs/receipts, source-specific CI, full new/changed code and per-line explanations. Frozen Windows smoke is DEVELOPMENT evidence, not permitted clean-Windows10/11offline/noPythoninstalled qualification. Native/QA rectangle refinement is not a new browser feature. External FEMM/Maxwell/COMSOL/Flux/hardware comparison, whole-transformer/core/nonlinear/AC/circuit/thermal/capacitance coverage and final release qualification remain pending.

NEXT: improve local/exterior magnetic resolution and the observation operator under a fixed source, establish local-error reliability and separate source/thickness/boundary effects before design accuracy or higher-order marking/stopping claims. Continue practical terminal/lead/rounding geometry and the full stationary programme. Source ZIP_LZMA uses Python extraction; Explorer remains unqualified.
