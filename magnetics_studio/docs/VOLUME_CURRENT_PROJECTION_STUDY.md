# S028 / v0.9.57 — exact volume current projection prototype

Christian Verrecchia, 20 December 2026. Objective: investigate whether the original face-diagonal current-fitting metric explains S027's artificial axial-current content. Implement a separate sparse RT0 projection that minimises the complete physical volume-L2 current difference under the same cell, insulation, periodic-cut and circulation constraints. Six actual projection solves and two fresh matched native magnetic fields are executed. Six genuine S027 DC sources are explicitly reused; there are ZERO new main-study DC solves. Original production DC/current projection/native kernels and GUI remain unchanged. The prototype is not promoted to a generally qualified source backend.

## Physical source, units, constraints and source preservation

Reuse the complete finite rectangular square annulus [-2L,2L]^2 minus the open hole [-L,L]^2, -T/2<=z<=T/2, L=.01m,T=.002m,sigma58e6S/m. The exactly coincident full-thickness right-arm cut has paired high/low electrical node identities, constant terminal potentials and an impressed voltage jump. All other faces are insulated. The saved physical sources were genuinely solved in S027 by div(sigma grad(phi))=0, Jraw=-sigma grad(phi), phi[V], J[A/m2], with actual target cut current11.876715755707258A. Six source meshes (n,m)=(1,1),(2,1),(4,1),(2,2),(2,4),(4,2) contain72–2304tetrahedra. No physical copper coordinates, scalar DC potential, terminal reaction, raw current, conductivity, voltage, P1Joule power or resistance is changed by this prototype.

Independently check original complete cell inventory/bounds/volume and physical affine-current closure before assembly. Recover all actual physical faces and their opposite vertices; do not trust old face arrays as a mass definition. Independently verify raw J against the declared P1 potential gradient. Use one signed integrated face flux q[A] per interior face and per paired-cut face. Insulated faces are exactly zero; low-cut outward flux is minus its matched high-cut flux. Cell incidence D imposes sum outward q=0 in each tetrahedron and one additional complete cut row imposes outward current=-I. Drop exactly one dependent cell equation, retain circulation and all remaining cell equations, and subsequently recheck EVERY full constraint including the dropped row. The same old scalar source/circulation and the same feasible physical flux class are retained.

## Exact physical RT0 volume metric and sparse KKT algorithm

For tetrahedron K with volume V[m3] and face opposite vertex vi, the outward-unit-integrated-flux RT0 basis is psi_i(x)=(x-vi)/(3V)[1/m2]. Its outward normal face integral is1. With signs s_Ki connecting shared fluxes to local outward orientation, J_K(x)=sum_i s_Ki*q_i*psi_i(x). Let c=mean vertices, b_i=(c-vi)/(3V), Ctrace=sum_vertex |vi-c|^2/20. Then the complete local physical mass is Mij=V*[b_i dot b_j+Ctrace/(9V^2)] [1/m], and the raw-current linear term is fi=V*b_i dot Jraw [A/m]. Include ALL signed off-diagonal couplings; replacing M by a face diagonal is a different objective.

Minimise E(q)=integral |J(q)-Jraw|^2 dV=q^T*M*q-2*f^T*q+constant [A2/m], subject to Dq=t[A]. The constrained sparse system is [M Dred^T;Dred 0]*[q,lambda]=[f,tred]. One global positive mass scale only normalises units for the sparse solve: M and f are divided by max(diag(M)); the multiplier is converted back before checking physical stationarity. No diagonal regularisation, gauge-energy penalty, Jz=0 condition or symmetry constraint is introduced. SciPy/SuperLU solves the actual indefinite sparse system; rank warnings are failures. Finite solution, all full current constraints (<1e-8relative) and unscaled Mq+Dred^T lambda-f stationarity (<1e-9relative) must pass before accepting a source.

For homogeneous conductivity and continuous P1phi with constant potentials on the full cut, integration by parts makes integral Jraw dot deltaJ a fixed boundary functional for any feasible divergence-free perturbation with zero added circulation. Thus minimising this physical vector metric is consistent with minimising reconstructed dissipation within the supported RT0feasible space. This does not make its finite-dimensional field the exact continuum current. Raw P1power and reconstructed dissipation remain separately labelled. No certified numerical resistance bracket or continuum-error bound is claimed.

Reconstruct complete RT0centroid vectors, divergence, physical face fluxes/areas/vectors/owners and periodic aliases from the solved q. Independently re-evaluate every physical face/cell/wall/seam trace, then refresh original full-source magnetic point and moment diagnostics. Preserve every other scalar/input/mesh field exactly on a detached copy. Return hashes of both complete sources and verify the original caller remains unchanged.

Let Jold be the original feasible reconstruction and Jnew the new projection. Exact discrete constrained quadratic optimality implies Eold-Enew=integral |Jold-Jnew|^2 dV when both satisfy the same constraints. Independently integrate all three quantities using full affine-cell covariance, not centroid-only samples. Require non-increasing complete E and identity defect<1e-8. This checks the discrete algorithm; it is not Galerkin continuum error, local reliability or a stopping estimate.

## Independent analytical and genuine numerical tests

On the unit tetrahedron (0,0,0),(1,0,0),(0,1,0),(0,0,1), independent monomial moments give M00=1/5,M01=1/30,M11=8/15,M12=-2/15. Exact constant J=(2,-1,.5) has outward fluxes(.75,-1,.5,-.25), reproduces that vector and q^T*M*q=7/8. These closed forms do not reuse the assembly formula. Check local positive definiteness independently through eigenvalues.

Actual solved source tests verify immutable caller and complete scalar DC data, genuine target current, independently audited affine closure, physical stationarity, objective/orthogonality, signed current reversal and deterministic projection idempotence. Negative controls reject raw nonfinite vectors, a changed declared potential, missing seam pairs and false physical thickness. One optional native method actually solves a supported order2field driven by a newly projected complete current, checking positive physical energy, exact source binding and full-volume polynomial replay/coverage. Five methods passed with native enabled; counts overlap discovery. The first test-harness execution had a tuple-mutation error in a deliberate negative fixture; it was corrected before final qualification and is retained separately, not counted as a pass. No physical projection kernel was changed to conceal that fixture error.

## Six final physical projection comparisons

| n | m | Old squared fitting error, A2/m | New error, A2/m | Objective reduction | Old axial L2 fraction | New axial L2 fraction | Old RT0 dissipation W | New RT0 dissipation W |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|1|188926.229981786|150550.038767338|20.312792%|0.477445%|3.441938%|0.014382105393|0.013720446924|
|2|1|67176.540738211|60877.857751819|9.376313%|1.681250%|3.658720%|0.013034931975|0.012926333993|
|4|1|25713.721744006|25028.817860019|2.663574%|3.520478%|3.430731%|0.012654924686|0.012643115998|
|2|2|73674.681734086|60355.813065914|18.077945%|0.755273%|1.920883%|0.013141940091|0.012912304424|
|2|4|76288.238914915|60218.625834376|21.064339%|0.372995%|0.972258%|0.013185643947|0.012908581653|
|4|2|27604.164139761|24464.134840262|11.375202%|1.606595%|2.063391%|0.012682728210|0.012628589774|

Maximum final full balance defect: 2.2808865984551505e-15. Maximum unscaled physical stationarity defect: 1.359171662055747e-14. Maximum complete constrained projection-identity defect: 1.6840692663414678e-13. These are actual internal discrete checks, not accuracy certificates.

The physical squared fitting objective decreases in every case, by about2.66–21.06%, yet axial-current fraction increases in five of six cases. For n2/m1,1.68125%becomes3.65872%; for n2/m4,.372995%becomes.972258%. For n4/m1 it decreases only slightly,3.52048%to3.43073%. Each fraction uses the numerical current's own L2norm; it is not a relative error against the unknown exact-current norm. In the homogeneous extruded continuum source, Jz=0 follows from z-independent geometry/data and uniqueness. Consequently smaller total fitting objective, lower reconstructed dissipation and exact conservation do not establish correct individual current components. The old face metric alone does not explain or remove S027's axial artifact. Flux-space/anisotropic tetrahedral representation and a matched extruded2Dreference remain open investigations. No arbitrary suppression of Jz or hidden source symmetry constraint was applied.

## Free-space source sensitivities and two genuinely matched native magnetic fields

Every projected current is independently integrated over the unchanged three2mm cubic air probes centred at (0,0,0),(0,0,.01),(.003,.002,.008)m. Use Bbar=(1/Vp)integral_probe [mu0/(4pi)*integral_copper J(x') cross (x-x')/|x-x'|^3 dV']dV, B[T], mu0=4pi*1e-7H/m. Existing nonsingular Gauss-Duffy source5/tensor observer3rules are reused independently of the new physical mass assembly; source3-to5sensitivity is recorded separately. Full signed vectors are averaged before relative norms. Neither reconstruction is treated as exact current truth.

| n | m | Centre free-space vector change | Axial-probe change | Off-axis change | Max new-source rule3-to5 change |
|---:|---:|---:|---:|---:|---:|
|1|1|0.526841%|0.233533%|0.282352%|0.020100%|
|2|1|0.161895%|0.081596%|0.099100%|0.000937%|
|4|1|0.025131%|0.020918%|0.049525%|0.000078%|
|2|2|0.184346%|0.059938%|0.093601%|0.001153%|
|2|4|0.185752%|0.041603%|0.085814%|0.001219%|
|4|2|0.055690%|0.023068%|0.057049%|0.000066%|

The final native pilot selects actual n2/m1old and volume-projected currents on exactly the same complete source/air/source-owner mesh: .04/.08m shell planes, cube half-extent.08m,6048tetrahedra,34815mixedDOFs, vector order2,nograds=True and scalar order1. Explicit complete mesh SHA equality is checked before comparison. Reuse the original static mixed HCurl/scalar formulation integral [curl(A).curl(v)+grad(p).v+grad(q).A]/mu0 dV=integral J.v dV, with tangential A=0and scalar gauge test zero at the finite exterior. Physical W=integral |B|^2/(2mu0)dV[J], B=curl(A)[T]; no gauge term is magnetic energy. Original source/weak-gradient compatibility, sparse/energy/source-work checks and45000DOFceilings are unchanged. Full accepted native coefficients, current frames and polynomial owning-element volume observations are retained.

Each native result is compared ONLY with the free-space volume integral of its own complete recovered current. Finite native and infinite-space reference boundaries differ, so discrepancy mixes boundary and magnetic discretisation effects. There is no matched Maxwell/FEMM/COMSOL/Flux/hardware result.

| Current method | Tet | Mixed DOFs | Physical W microJ | Centre native-vs-own-free-space difference | Axial difference | Off-axis difference |
|---|---:|---:|---:|---:|---:|---:|
|old|6048|34815|2.676659210597|1.619150%|2.434042%|2.619833%|
|volume|6048|34815|2.666562377000|1.615759%|2.447618%|2.626380%|

The matched new-source pilot still has about1.62%/2.45%/2.63%same-source reference discrepancies, close to the original method. A better total current-fitting metric does not eliminate the existing magnetic comparison gap. This single finite mesh/domain pair does not establish source, local-field, maxima, matrix/inductance or design accuracy, convergence or adaptive error bounds. The prototype therefore remains QA-only; the working production projection and all historical solved results are preserved.

## Reproduction, provenance, platform and remaining programme

Run python -m unittest discover -s tests -p test_volume_current_projection.py -v with optional exact native dependencies for the genuine field method. Run python tools/benchmark_volume_projection.py sample_results/volume_projection_s028 from the canonical source containing the unchanged S027 solved sources. This regenerates six actual constrained projections and two actual native magnetic fields, with zero new main-study DC solves. A preliminary execution before the explicit matched-mesh fingerprint guard is saved separately in volume_projection_s028_preliminary/ and is not added to final counts. The final study was freshly rerun with that guard. Main native fields and focused native fixture are separate executions; focused counts overlap discovery.

Python3.12.16/NumPy2.3.5/SciPy1.17.0and NGSolve/Netgen6.2.2608are used. New projection/study/test/report code is QA only, without a new mandatory application dependency or automatic GUI mode. All49production engine Python files except browser version metadata and7269protected preceding files remain byte-identical. Exact source-bound full regression/JS/genuine Pyodide/actual DOM-nativeHTTP logs state actual scope; local DOM layout is synthetic. Compiled native/CAD skips are explicit, not credited as executed passes.

Pages runs original reference Python/WebAssembly; native adviser/CAD/Netgen remain desktop-only. Source-specific Windows DEVELOPMENT build/frozen checks are recorded separately; a child PATH without Python on a hosted runner does not qualify permitted clean Windows10/11offline/noPythoninstalled launch/open/save/solve/cancel/export. Preview CAD uses2.7.0; legacy core screening expects2.6.1and remains unavailable there. Local2.6.1/adviser success does not change preview availability. Full inventory, dependency/data redistribution rights, genuine external validation and final physical/commercial/clean-Windows qualification remain pending.

Next: a physically matched extruded2D/mixed-current reference and controlled tetrahedron orientation/aspect-ratio comparisons to investigate axial-current representation, then broader qualified source-to-field transfer and reliable higher-order estimates/marking/stopping. Practical contacts/rounding/returns/leads, matched whole-transformer/adviser FEM, native nonlinear/AC and circuit/transient/loss/capacitance/thermal/force workflows remain open. Preserve original reference/production solvers, all source/report/evidence history and canonical identity/version guards. ZIP_LZMA uses Python extraction; Explorer remains unqualified.
