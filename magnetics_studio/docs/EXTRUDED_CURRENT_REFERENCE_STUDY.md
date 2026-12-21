# S029 — matched extruded current reference and complementary energy

Christian Verrecchia · 21 December 2026 · v0.9.58. This is a separate source-development/QA reference. The original production DC reconstruction, native magnetic equations, GUI and dependency choices are unchanged. All 49 preceding engine Python files except browser version metadata and 7466 protected preceding archive files remain byte-identical.

## Objective and physical scope

S027 found spurious axial current in tetrahedral reconstructions of an exactly extruded homogeneous conductor. S028 improved the full physical volume fitting objective but increased the axial norm fraction in five of six cases. This increment independently solves the reduced physical current problem. It does not zero the axial component of an existing three-dimensional solution or fit the new current to previous arrays.

Copper occupies the square annulus [-2L,2L]^2 excluding the inner square [-L,L]^2, extruded through -T/2 <= z <= T/2, with L=0.01 m, T=0.002 m and constant scalar sigma=58e6 S/m. The right arm is electrically cut at y=0, L<=x<=2L, with two coincident boundary identities. The original DC problem imposes constant ideal high/low potentials with voltage jump V; all other surfaces are insulating. Reactions determine signed total current I. The saved S027 meshes genuinely solved adjusted voltage for I=11.876715755707258 A. These ideal cut electrodes are a mathematical drive, not practical contacts, leads, loaded circuits, loss-qualified windings or a physical air gap. The complete copper return is retained.

The geometry, conductivity and electrical data are invariant in z; uniqueness of the scalar conduction problem gives a z-independent exact solution and Jz=0. A streamfunction psi(x,y) [A] defines J=(psi_y,-psi_x,0)/T [A/m2]. Set psi=I on the complete inner boundary and psi=0 on the complete outer boundary. These boundary values give exact net cut current I and zero wall flux. Positive I flows +Y at the right-arm cut. The planar problem minimizes P[psi]=integral_Omega |grad psi|^2/(sigma T) dA [W]. Its Euler equation is integral grad psi dot grad v/(sigma T) dA=0 for zero-boundary v. This is an independent minimum-dissipation formulation, not the old RT0 face fitting or S028 volume projection.

## Discretisation, lift and independent checks

Construct 12 n^2 complete in-plane copper squares, split along the same physical lower-left/upper-right Freudenthal diagonal into 24 n^2 triangles. Continuous P1 psi uses welded physical vertices even at the old voltage-cut seam. Integrate all signed stiffness entries area*(grad Ni dot grad Nj)/(sigma T) exactly. Eliminate only inner/outer Dirichlet nodes, solve the actual sparse reduced system with SciPy direct solve and no regularisation, and recompute physical reduced stationarity. Bounds allow n=1,2,4,8,16 for the planar reference; existing three-dimensional sources retain their original n=1,2,4 and m=1,2,4 limits.

The rotated planar gradient is constant on each triangle. Tangential derivatives of a continuous psi agree on shared edges, so J has continuous normal trace and zero divergence. Constant psi on each boundary gives zero insulating-wall current. Lift each actual source tetrahedron to its exact projected physical triangle; require every declared axial plane and exactly 3m tetrahedra per triangle, complete cell count, unique physical cells, correct finite volume/bounds and prior current closure. No nearest-cell mapping or source remesh occurs. Rebuild every full face current from J dot outward area, preserve cut aliases, then independently evaluate every cell/interior/wall/seam/cut trace using audit_current. Refresh original full finite-source point/moment integration. Original top-level DC potential, raw J, voltage/reaction current, resistance and Joule power remain the original scalar solution; new reference dissipation/resistance are separately labelled in the proof/planar object. Caller data are not mutated.

## Complementary energy: what is and is not bounded

Let Jp=-sigma grad phi_h be the original genuinely solved conforming P1 potential field at Vh and reaction current I. Independently rederive every raw gradient and integrate Pp=integral |Jp|^2/sigma dV. Check Pp=Vh I. Let Js be the new divergence-free, wall-insulated, fixed-I lifted streamfunction field and Ps=integral |Js|^2/sigma dV. Integration by parts with constant ideal terminal potentials gives integral Jp dot Js/sigma dV=Vh I=Pp. Consequently integral |Js-Jp|^2/sigma dV=Ps-Pp. Both full cross and difference integrals are independently computed and checked, along with lifted power versus planar power. These identities detect an incorrect voltage, primal gradient, source geometry, sign or current normalization.

For this exact ideal-cut homogeneous continuum problem, Cauchy-Schwarz applied to any admissible fixed-I current gives Pexact>=Pp; the minimum-dissipation principle gives Pexact<=Ps. Thus Rlower=Pp/I^2 <= Rexact <= Ps/I^2=Rupper. Orthogonality to fixed-I divergence-free variations gives ||Js-Jexact||^2_(1/sigma)=Ps-Pexact <= Ps-Pp. The reported square root of (Ps-Pp)/Ps bounds the global current error divided by the reference current's own weighted norm under these stated variational hypotheses. It is not a pointwise, corner, field, inductance, impedance or real-device error bound. Discrete residual checks are floating-point numerical checks, not interval-arithmetic certification. Zero Jz alone says nothing about remaining in-plane error. This conclusion is specific to the homogeneous idealized conductor; it does not qualify arbitrary production sources, materials, CAD contacts or AC currents.

The sharp inner reentrant corners have current singularities. Continuous planar reference refinement reduces complementary energy in nested spaces, but does not certify local maxima. The six saved primal meshes have different trial spaces and need not be monotone with m; compatible lower bounds can be combined by their maximum. Nested planar upper bounds can be combined by their minimum. Exact geometry and the same sigma/T/drive model are essential to these statements.

## Actual main study

Eight genuine planar sparse solves: six same-n solves/lifts for the genuine saved S027 sources and two finer independent n=8,16 planar solves. There are zero new main-study DC potential solves, zero new S028 projections and two fresh native magnetic solves. Historical source/projection/field evidence is reused explicitly and never rewritten. Every new full source, planar coefficient, original/native mesh, native coefficient, physical proof and observer value is saved in sample_results/extruded_current_s029/.

| n | m | copper tetrahedra | primal lower R (microohm) | planar upper R (microohm) | global complementary gap/reference norm | old current/reference L2 difference | S028 volume current/reference L2 difference |
|---|---|---|---|---|---|---|---|
|1|1|72|78.867448785|103.448275862|48.745734352%|3.234869477%|24.439856372%|
|2|1|288|84.198360942|93.486590038|31.520405791%|6.391618609%|14.056297508%|
|4|1|1152|86.572368460|90.191709322|20.032328534%|7.319678412%|7.880127317%|
|2|2|576|84.162709961|93.486590038|31.580840193%|4.101003113%|14.429779468%|
|2|4|1152|84.153086331|93.486590038|31.597134050%|3.585222142%|14.527271694%|
|4|2|2304|86.538408209|90.191709322|20.126090707%|4.205571571%|8.574059412%|

The last two columns are differences from this finite-resolution reference, using its own full volume norm. They are not true errors. The old face fit is closer to this reference than the S028 volume projection in all six cases, despite the latter's improved fit to raw P1 current; this supports retaining the production choice while investigating source spaces/anisotropy. It does not establish production accuracy. Exact planar resistance/current energy is independent of m at fixed n; all lifted axial components are zero because of the reduced physical formulation. The actual repeated same-n solves and full3D trace/power checks test that invariance rather than merely comparing labels.

| planar n | triangles | upper R (microohm) |
|---|---|---|
|1|24|103.448275862|
|2|96|93.486590038|
|4|384|90.191709322|
|8|1536|88.982253773|
|16|6144|88.520443441|

Combining compatible values gives **86.572368460 <= R <= 88.520443441 microohm**, a 2.200706% width relative to the upper value, for this idealized continuum energy problem subject to the stated floating-point checks. The refined n16 bound does not certify the coarser n2/n4 local source field. Maximum six-case full energy-identity defect is 9.8899e-12; maximum independent trace defect is 1.7991e-13 for the original sources. New lifted trace checks are saved in every reference source. These small defects demonstrate discrete consistency only.

## Magnetic consequences and limits

Three unchanged2mm air cubes are centred at (0,0,0), (0,0,.01), (.003,.002,.008) m. For each new current, recompute independent source Gauss-Duffy order5 / observer tensor order3 Biot-Savart averages. Source3->5 and observer2->3 sensitivities remain separate. These are finite-source free-space numerical observations, not exact quadrature certificates or a matched finite-boundary PDE solution. Old-to-reference full vector changes across six sources/probes are 0.018641% to 0.112196%. Largest source-rule and observer-rule sensitivities are 0.020347% and 0.000821%, respectively. Small remote changes do not qualify local currents or magnetic fields.

Two actual native order2 pilots use n2/m1 current, the exact same complete6048tetrahedron/34815mixedDOF source/air mesh, half-extent .08m and SHA256 8fc72ccaccfe3e70f5602f1a870ffd825cb1ba4521ab3fae8e7213926c76f3f3. Existing unchanged native formulation is (curl A dot curl v + grad p dot v + grad q dot A)/mu0 integrated over the physical domain, with rhs integral J dot v. HCurl order2 uses nograds=True and H1 order1; tangential A and scalar multiplier vanish on the finite outer cube. No gauge mass penalty is added. B=curl A [T], physical magnetic energy=integral |B|^2/(2mu0) dV [J]. Original source-owner matching, complete accepted coefficient replay and owning-element polynomial curl integration are retained.

| source | energy (microjoule) | centre native/own free-space vector difference | axial | offaxis |
|---|---|---|---|---|
|old|2.676659210597|1.619150230%|2.434041938%|2.619832931%|
|reference|2.683653354958|1.617709357%|2.425571150%|2.614324924%|

Differences remain around1.6-2.6%; replacing this current alone does not resolve magnetic discretisation and finite/infinite-boundary mismatch. Do not subtract away source disagreement to infer native error. No Maxwell/FEMM/COMSOL/Flux/hardware result was obtained. No true magnetic error estimate, local maximum, inductance/matrix, boundary convergence or error-reliable stopping claim follows.

## Reproduction and verification scope

Use an isolated Python3.12 development environment. Numerical source QA uses numpy2.3.5/scipy1.17.0 and existing jsonschema4.26.0 tests. Optional actual native magnetic execution requires NGSolve/Netgen6.2.2608. Legacy local core-CAD UI verification separately uses PyOpenMagnetics1.7.35/MVB0.6.12/CadQuery2.6.1. These local dependencies are not silently substituted for the Windows preview's different CAD package combination.

Run from the source root:

```text
python -m unittest discover -s tests -p test_extruded_current_reference.py -v
python tools/benchmark_extruded_current.py NEW_EMPTY_OUTPUT_DIRECTORY
python tools/verify_suite.py --output EXTERNAL_PROFILE_DIRECTORY --timeout 120
python tools/verify_suite.py --output EXTERNAL_PROFILE_DIRECTORY --audit
python verification/build_s029_report.py --preflight
python verification/build_s029_report.py
```

Five focused methods test independently derived triangle area/gradients, the n1 exact discrete R=12/(sigma T), actual primal-dual/trace/energy identities, immutable scalar/caller snapshots, nested planar decrease, actual separately solved thickness invariance, true opposite-drive response and rejected gradient/nonfinite/seam/thickness/voltage/control faults. The optional native method genuinely solves and replays a field; it is a separate execution from the two main-study pilots. Focused counts overlap supervised discovery and are not summed. Full profile is run on a detached copy because some historical tests write evidence fixtures; only its source-bound profile is copied into this new numbered evidence folder. Existing historical evidence remains unchanged.

Original105JavaScript checks and76portable polynomial analytic/guard assertions passed. Genuine Pyodide0.27.7 original reference2D/3D/AC/nonzeroJoule/export/cancel/accepted-state retention passed. Actual DOM/canvas plus HTTP/native2D/refinement/3D/coreCAD/projection/download/preserved-FEM-state integration passed; jsdom layout is synthetic, not a native Windows file-picker or browser layout test. Exact logs and completed profile/audit, plus source-specific Pages/Windows CI/publication receipts, are embedded in the numbered report after actual completion.

The GitHub Windows package is a DEVELOPMENT preview. Its existing frozen smoke excludes Python from the child PATH on a host that has Python installed; that is not permitted clean Windows10/11 offline/noPythoninstalled full workflow qualification. Pages runs original reference Python/WebAssembly; native adviser/CAD/Netgen and this QA reference remain desktop/source-only. Preview CAD uses2.7.0; legacy core-screening requires2.6.1 and remains unavailable in that preview. Local legacy CAD and adviser success do not qualify that missing preview path. Transitive dependencies/datasets and redistribution rights remain under audit.

## Next work

Use the complementary reference to evaluate controlled tetrahedron orientations/aspect ratios and more suitable conservative current spaces. Improve local/current/field qualification rather than promoting a metric on remote probes alone. Broader practical contacts/rounding/returns/leads, reliable p-aware/equilibrated marking/stopping, native-independent field export, complete transformer/adviser FEM, native nonlinear/AC, field/circuit/transient/loss/capacitance/thermal/force workflows, independent commercial/hardware references, full inventory and permitted clean-Windows final qualification remain open. No parity, final release or continuous-execution claim.
