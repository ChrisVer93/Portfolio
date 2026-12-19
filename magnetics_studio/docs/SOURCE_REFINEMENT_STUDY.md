# S027 / v0.9.56 — fixed-current source and thickness refinement

Christian Verrecchia, 19 December 2026. Objective: isolate numerical current-source discretisation effects at identical physical copper dimensions and identical solved cut circulation. A separate QA builder now resolves thickness independently of the in-plane rectangular source grid. Existing physical P1 DC, conservative RT0, sparse and magnetic integration kernels are unchanged. This increment has twelve final actual DC solves on six source meshes, independently integrated free-space volume observations, and ZERO new native magnetic FEM solves. No production GUI or new mandatory application dependency is added.

## Physical model, units and complete boundary/source conditions

Copper occupies the complete square annulus [-2L,2L]^2 minus the open square hole [-L,L]^2, extruded over -T/2<=z<=T/2. L=.01m, T=.002m, conductivity sigma=58e6 S/m. All four finite return arms and sharp internal/external corners are retained. Copper volume=12L^2*T=2.4e-6m3. A coincident right-arm y=0 cut has distinct electrical high/low node identities at exactly equal physical positions; every cut node is paired bijectively through the complete thickness. Dirichlet potentials prescribe a voltage jump V[V] on this full cut. Every remaining physical wall, including top/bottom, is electrically insulated. The cut represents an ideal impressed electromotive drive, not practical contacts/leads or a loaded transformer network.

Solve div(sigma*grad(phi))=0 with J_raw=-sigma*grad(phi), phi[V], J[A/m2], and weak equation integral sigma*grad(phi).grad(v)dV=0 for homogeneous-terminal test functions. Original conforming P1 tetrahedra and actual terminal reactions give signed cut current I[A], R=V/I[ohm], P_raw=integral |J_raw|^2/sigma dV=V*I[W]. The unchanged DC kernel verifies current and power balances. Then reuse the unchanged constrained shared-face current projection/RT0 reconstruction: each cell carries J_rec(x)=a_K+(d_K/3)*(x-xbar_K), a[A/m2], d=div(J)[A/m3]. Shared normal traces, insulated walls, cell balance, complete paired-cut normal continuity and solved circulation are independently recomputed on actual physical triangular faces. Small defects establish discrete conservation, not current approximation accuracy.

In-plane n=1/2/4 subdivides x/y intervals without moving L,T or the conductor boundary. Independent axial m=1/2/4 creates genuine z=-T/2+k*T/m planes. Use the original six Freudenthal tetrahedra per brick: copper count=72*n^2*m, with a QA cap4608. Main cases reach2304tet. Original source/magnetic limits are unchanged. Complete physical cell keys, exact declared bounds, expected cell inventory and integrated copper volume are checked before observations. All original49engine Python files except browser version metadata and7070protected preceding files are preserved byte-identically.

The target is the actual historical S021n2m1 cut current Istar=11.876715755707258A. For EACH new mesh, first genuinely solve at Vpilot=.001V; choose Vnew=Vpilot*Istar/Ipilot; then genuinely solve the complete DC potential/reaction/RT0 problem again at Vnew. Confirm solved Inew matches Istar within1e-9relative and resistance is unchanged by linear excitation. No saved potential/current/field arrays are manually rescaled. Negative-target tests actually reverse the drive and solve again. The target magnitude and physical dimensions stay fixed; full reconstructed current fields and source hashes change with discretisation. Historical S021 source and S022 reference are never rewritten.

## Independent full current-norm and known-zero axial diagnostics

For this homogeneous extruded geometry with z-independent full-terminal data and insulated top/bottom, the z-independent2D potential extended through thickness satisfies the full3D PDE/boundaries. Uniqueness of the positive-conductivity Dirichlet/Neumann problem implies exact continuum Jz=0. Nonzero numerical axial current therefore diagnoses this benchmark's source discretisation/projection. This property does not provide the unknown complete in-plane current or magnetic field.

For every tetrahedron, covariance E[(xk-xbar_k)^2]=sum_vertices(pk-xbar_k)^2/20. Therefore integral_K J_rec,k^2 dV=VK*[a_k^2+(d_K/3)^2*sum_vertex_offsets_k^2/20]. Cross terms integrate to zero. Raw P1-gradient current is cell-constant: integral_K J_raw,k^2 dV=VK*J_raw,k^2. These component integrals have units A2/m. Define axial fraction sqrt(Qz/(Qx+Qy+Qz)); its denominator is the numerical field's own norm, so it is NOT a certified relative error against the unknown exact-current norm. Compute raw and reconstructed dissipation sum(Qk)/sigma[W] separately. Reconstructed dissipation is not relabelled the original accepted P1 Joule power or loss qualification; no resistance bracketing/certified complementary bound is claimed here.

An independent synthetic integration-only unit-simplex test sets RT0 J=(x,y,z), using centroid(.25,.25,.25), div3. Exact integrals of x2,y2,z2 are each1/60, giving axial norm1/sqrt(3) and dissipation1/40W at sigma2. Raw constant J=(1,2,3) independently gives axial3/sqrt(14). This fixture is explicitly not a physical conservative source solve. Actual physical tests separately reproduce the unchanged original n1/m1 full mesh/potential/RT0/moment data, solve actual fixed-current linear response/power and signed field reversal, verify true interior thickness planes/volume and unchanged callers, and reject invalid controls/missing copper/false thickness/broken actual current traces.

## Free-space finite-volume field observable

Use the unchanged three2mm cubic air probes centred at (0,0,0),(0,0,.01),(.003,.002,.008)m. Bbar=(1/Vp)integral_probe [mu0/(4pi)*integral_copper J_rec(x') cross (x-x')/|x-x'|^3 dV']dV, with mu0=4pi*1e-7H/m and B[T]. Existing independent tensor Gauss-Duffy source cubature orders3/5 and observer tensor orders2/3 are used. Source/observer rule sensitivities are recorded separately. These are nonsingular numerical free-space integrals: no magnetic air mesh, finite tangential-A boundary, core, AC/eddy feedback, force, thermal or circuit/transient model is solved. Full signed vectors are averaged before taking differences. The old n2m1 source is a comparison baseline, not an exact reference.

## Six final source meshes and actual normalisation

| n | Axial m | Copper tet | Adjusted V, mV | R, micro-ohm | Raw P1 power, W | RT0 dissipation, W | Raw axial L2 fraction | RT0 axial L2 fraction | Existing centroid correction |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|1|72|0.936686271593|78.867448785|0.011124756600|0.014382105393|2.456890%|0.477445%|54.111164%|
|2|1|288|1.000000000000|84.198360942|0.011876715756|0.013034931975|2.254595%|1.681250%|31.228178%|
|4|1|1152|1.028195412499|86.572368460|0.012211584656|0.012654924686|1.937024%|3.520478%|19.053838%|
|2|2|576|0.999576583437|84.162709961|0.011871686958|0.013141940091|1.197094%|0.755273%|32.710631%|
|2|4|1152|0.999462286325|84.153086332|0.011870329483|0.013185643947|0.608502%|0.372995%|33.287671%|
|4|2|2304|1.027792076253|86.538408209|0.012206794346|0.012682728210|1.151902%|1.606595%|19.745698%|

All six accepted sources and all six pilots genuinely solved with unchanged kernels. No source-mesh budget rejection occurred. A preliminary six-case/twelve-DC pass before adding the full quadratic axial-current diagnostic is retained separately in sample_results/source_refinement_s027_preliminary/; it is not added to final-study counts. The final study was freshly rerun after the diagnostic code and analytical test were added. Complete pilot/accepted geometry, scalar potential, raw/reconstructed current/face fluxes, terminal reactions, original point fields/moments and exact source fingerprints are retained. Test fixture solves are separate and focused counts overlap discovery.

## Actual finite-volume sensitivities at fixed solved current

| n | m | Centre vector change from n2/m1 | Axial-probe change | Off-axis change | Max source rule3-to5 change | Max observer rule2-to3 change |
|---:|---:|---:|---:|---:|---:|---:|
|1|1|1.284730%|0.299194%|0.892031%|0.020327%|0.000801%|
|2|1|0.000000%|0.000000%|0.000000%|0.000948%|0.000816%|
|4|1|0.543005%|0.097624%|0.290627%|0.000078%|0.000822%|
|2|2|0.052149%|0.032707%|0.040139%|0.001170%|0.000816%|
|2|4|0.061594%|0.038804%|0.047785%|0.001238%|0.000816%|
|4|2|0.496645%|0.094476%|0.292770%|0.000067%|0.000821%|

Maximum final actual target-current relative defect: 1.4956633432492789e-16. Maximum independent current-face/cell/seam defect: 1.7990952307440335e-13. Maximum independently recomputed raw P1 Joule-power relative defect: 2.2204460492503131e-16. These are internal current/power consistency checks, not physical accuracy bounds.

At fixed n2, thickness refinement m1→m4 reduces reconstructed axial-current fraction1.68125%→.372995%, while the existing raw-to-RT0 centroid correction increases31.23%→33.29%. At fixed m1, in-plane refinement n2→n4 instead increases the reconstructed axial-current fraction1.68125%→3.52048%, despite a smaller raw axial fraction and a smaller centroid correction. Thus low conservation defects or smaller projection corrections do not establish physical source accuracy, and in-plane refinement alone does not qualify this source family. The interaction of anisotropic tetrahedra, sharp corners and projection weighting needs investigation. This increment does not change that production projection or suppress Jz artificially.

At n2/m4, full-volume vector changes from n2/m1 are about.0616%/.0388%/.0478%; at n4/m2 they are about.4966%/.0945%/.2928%. These are six sampled source-discretisation sensitivities, not certified uncertainty, convergence or maxima/design-field qualification. They do not explain away or correct the historical S024centre trend or S026native-versus-free-space discrepancies: those calculations fixed one particular recovered source, whereas this study changes its numerical representation while retaining only physical dimensions and solved total current. No matched commercial/hardware/Maxwell comparison was performed.

## Reproduction, validation and remaining programme

Run python -m unittest discover -s tests -p test_source_refinement.py -v. Five focused methods passed with actual DC/RT0 sources and independent closed-form quadratic moments. Run python tools/benchmark_source_refinement.py sample_results/source_refinement_s027 to reproduce all twelve final conduction solves and finite-volume current-source comparisons. Python3.12.16/NumPy2.3.5/SciPy1.17.0 were used; no compiled magnetic FEM dependency is required for this new source-only study. Actual source-bound full regression, original JavaScript, genuine Pyodide and DOM/nativeHTTP evidence are retained with their real scope. Local DOM geometry is synthetic. Optional native/CAD skips remain explicit and are not passing execution.

New axial source meshes are not automatically matched to the legacy native rectangular magnetic frame builder; no production field/copper workflow or application GUI integration is claimed here. Pages continues to run original reference Python/WebAssembly; native adviser/CAD/Netgen remain desktop-only. Source-specific Windows DEVELOPMENT CI is recorded separately. Frozen child PATH tests do not establish permitted clean Windows10/11 offline full workflow with Python not installed. Preview geometry CAD uses2.7.0 while legacy core screening expects2.6.1and remains unavailable there; local2.6.1core-CAD tests do not change preview availability. Full inventory, redistribution/dependency/dataset rights and clean-Windows final qualification remain pending. Native test dependencies are isolated development tools, not newly bundled runtime dependencies.

Next: investigate increasing reconstructed axial-current content under in-plane-only refinement, projection/source anisotropy and controlled thickness/combined refinement; then bind qualified sources to matched native magnetic meshes and continue inner/exterior field refinement and reliable higher-order error/stopping estimates. Practical rounded corners/contacts/returns/leads, whole-transformer/adviser FEM, native nonlinear/AC and circuit/transient/loss/capacitance/thermal/force workflows remain open. Preserve every prior source/report/evidence file and canonical identity/version guards. ZIP_LZMA uses Python extraction; Explorer remains unqualified.
