# S026 / v0.9.55 — matched full-polynomial domain observations

Christian Verrecchia, 18 December 2026. Objective: measure finite-domain/exterior-mesh sensitivity at fixed polynomial order while preserving the exact solved current, complete original inner mesh and physical volume-probe partition. All eight main fields are freshly solved; historical source/reference and original kernels are reused. This source-only QA comparison is not a new production PDE, GUI, adaptive marking or stopping rule.

## Unchanged physical model, source, units and boundaries

Main current is the exact S021n2closed rectangular finite-copper source, SHA256cdd061ab6981c7544e853853e1e723d32373e0c76fb1730d8dfe9ed7e0f8a1aa,288original source tetrahedra and I=11.876715755707258A. L=.01m,T=.002m,sigma=58e6S/m,1mVvoltage jump across the exactly paired right-arm y=0seam. Copper occupies[-2L,2L]^2minus(-L,L)^2,z=+-T/2, with all four finite return arms and insulating walls. Original DC laws are Jraw=-sigma grad phi[A/m2],div J=0[A/m3], fixed cut voltage jump[V] and zero normal wall current. Existing conservative RT0fields J(x)=Jc+(divJ/3)(x-xc) are held exactly; no main-study conduction solve, reconstruction or current normalization is repeated. The earlier31.23%raw-to-reconstructed centroid-current correction remains a separate physical-source qualification issue, not itself an explanation for disagreement between two magnetic evaluations using that same recovered J.

Magnetic medium is homogeneous vacuum,mu0=4pi1e-7H/m. B=curl A[T],curl(mu0^-1curl A)=J[A/m2]. Existing mixed HCurlnograds/H1order1gauge solve has weak form integral[(curl A·curl v)+(grad p·v)+(grad q·A)]/mu0dV=integral J·v dV. Tangential A=0and scalar gauge trace0on the exact finite outer box; no magnetic mass penalty or physical gauge energy. Native orders0and2are solved on each matched mesh; focused tests additionally execute order3. All actual tetrahedra are straight affine cells. Source-gradient compatibility, true algebraic residual, physical energy/source-work and45000mixed-DOF ceilings remain unchanged.

Two initial S023frames,D004andD008_coarse, have separately fixed half-extents.04/.08m,3000/6048tet. Each gets one actual existing probe-air Netgen refinement driven by the accepted order-zero field; each resulting frame is solved independently at orders0and2with the same complete solved current. Order-two fields do not drive refinement. Exact source/current and physical boundary checks are inherited from the existing adapter. This does not add higher-order adaptive marking or a reliability/stopping claim.


## Complete comparison contract and actual discretisation

Use the actual S021 n2 source, SHA256 cdd061ab6981c7544e853853e1e723d32373e0c76fb1730d8dfe9ed7e0f8a1aa, 288 copper tetrahedra and 11.876715755707258 A. No DC solve, current reconstruction or excitation renormalisation is repeated for the main study. The physical closed rectangular current has a full finite return. Vacuum permeability is mu0=4*pi*1e-7 H/m. Linear static magnetic solves use the original mixed HCurl/scalar gauge: integral [curl(A).curl(v)+grad(p).v+grad(q).A]/mu0 dV = integral J.v dV, with tangential A=0 and scalar gauge test zero on the finite exterior. With nograds=True, scalar order1 and native vector orders0/2, original sparse solve/compatibility/source-work/residual checks and the 45000 mixed-DOF ceiling are unchanged. Physical W=integral |B|^2/(2mu0)dV [J], B=curl(A) [T]; no gauge term is counted as magnetic energy.

Four cube half-extents are D=.04/.08/.12/.16 m (full side 2D). Original inner planes at +/-.04 m remain fixed. Larger boxes add only the single exterior plane pair +/-D in each coordinate. Thus all three larger meshes have the same topology/cell counts but progressively stretched outer cells. All3000physical tetrahedra of the complete .04m inner cube, including every source owner, remain exactly once in each larger mesh. Each old-to-new anchor comparison proves full current SHA, exact physical cell/source-owner keys, complete source coverage and independent analytical cube-volume agreement. Complete actual boundary incidence, each of six plane-face areas and total volume are checked separately. Between .08/.12/.16 boxes the outer meshes are not retained tetrahedral extensions of each other, and no nested-space or higher-order zero-extension energy identity is asserted.

The three 2mm cubic air probes are centred at (0,0,0), (0,0,.01) and (.003,.002,.008) m. Probe observation is Bbar=(1/Vp)sum_K integral_(K intersect probe) B_K(x)dV [T]. Every positive physical cell/intersection volume is matched across all domains independently of global numbering. Complete finite source-free coverage is required; no lost volume is renormalised. S025 pinned owning-element coefficient replay and positive convex-fan Gauss-Duffy rules3/4 evaluate the full signed polynomial field. Rule agreement and saved centroid/energy replay are consistency checks, not continuum accuracy or certified floating-arithmetic bounds. Native dependencies remain necessary; no portable loop-polynomial export is added.

After full signed-vector integration, adjacent sensitivity is ||Bbar_b-Bbar_a||/||Bbar_b||, with null for zero denominator. Signed energy sensitivity is (Wb-Wa)/|Wb|. Neither quantity is an unknown true field error or a production stopping estimate. Reference difference is ||Bbar_native-Bbar_free||/||Bbar_free||, using unchanged S022 same-current numerical Q5-source/observer3 free-space volume averages. The finite tangential-A boundary and infinite-space reference have different boundary conditions. Existing source/observer cubature sensitivities are numerical observations, not certified uncertainty or independently solved Maxwell data.

## Eight genuine main-study solves

| Half extent m | Order | Tet | Mixed DOFs | Physical energy microJ | Centre reference difference | Axial difference | Off-axis difference |
|---:|---:|---:|---:|---:|---:|---:|---:|
|0.04|0|3000|4851|2.076768285145|4.496941%|24.769971%|36.580512%|
|0.08|0|6048|9375|2.170110268226|1.061273%|18.539288%|31.437390%|
|0.12|0|6048|9375|2.169011654151|1.093022%|18.630140%|31.506310%|
|0.16|0|6048|9375|2.161846940098|1.305888%|19.121374%|31.908240%|
|0.04|2|3000|17651|2.584385902517|5.264124%|8.354307%|7.731609%|
|0.08|2|6048|34815|2.676659210597|1.619150%|2.434042%|2.619833%|
|0.12|2|6048|34815|2.683437413907|1.342262%|1.998369%|2.235845%|
|0.16|2|6048|34815|2.682355012955|1.382863%|2.051959%|2.290247%|

All eight declared fields genuinely solved, with no budget rejection. Source, original inner cells and all physical positive probe weights are fixed. There is no actual magnetic h refinement in this increment; polynomial order changes and domain/exterior stretching are explicit. No new reference solve or hardware/commercial execution is claimed. Complete frame/current/native coefficient arrays, full replay/geometry/observer proofs and signed averages accompany summary.json.

## Adjacent finite-domain/exterior-mesh sensitivities

| Order | D pair m | Centre vector change | Axial vector change | Off-axis vector change | Signed energy change |
|---:|---|---:|---:|---:|---:|
|0|0.04 to 0.08|3.756094%|7.695014%|7.698838%|4.301255%|
|0|0.08 to 0.12|0.045813%|0.115123%|0.105486%|-0.050650%|
|0|0.12 to 0.16|0.291753%|0.613233%|0.608936%|-0.331416%|
|2|0.04 to 0.08|3.706587%|6.200138%|5.308067%|3.447331%|
|2|0.08 to 0.12|0.281330%|0.487275%|0.410943%|0.252594%|
|2|0.12 to 0.16|0.041178%|0.065632%|0.057504%|-0.040353%|

Maximum Q3-to-Q4 relative vector difference: 5.9910208558212722e-16. Maximum full replay physical-energy defect: 0. These small internal defects do not bound physical field error.

The order2 D=.12 to .16 probe changes are only about .041%/.066%/.058%, yet the largest-box same-current reference differences remain1.38%/2.05%/2.29%. At order0, the largest-box axial/offaxis differences remain about19.1%/31.9%, and centre/reference disagreement is nonmonotonic. The largest order2 domains also show a small reversal rather than strict monotonic reference agreement. Progressively stretched exterior cells can mix boundary and mesh effects: a small adjacent change could include cancellation. No boundary convergence, true error bound, field maximum, full-mesh energy/matrix/inductance or design qualification follows from three volume probes.

The S024 worsening order0 centre trend remains unresolved. This new fixed-inner study measures a different explicit sequence and does not retrofit an explanation or validation onto historical solved fields. The separate raw-to-reconstructed-current correction remains a physical-source issue; it does not by itself explain differences between two magnetic calculations using the same recovered current. Local/source-region/thickness refinement, outer mesh-quality and domain checks remain necessary.

## Tests, reproduction and platform limits

Four focused methods test common-inner/source/boundary proof and immutable caller state; reject mixed/boolean/unsupported orders, incomplete order lists, shrinking domains, changed source voltage and false boundary metadata; and check explicit synthetic physical intersection signatures. Synthetic weights test the comparison key only and are never claimed as solved observations. One optional native method freshly solves two actual order2 n1 fields, checks complete probe coverage, native replay energy, nonzero measured sensitivity, unchanged callers and stale accepted coefficients. Focused counts overlap discovery, not summed. The eight main fields are separate executions. Test/benchmark/comparison/report code is QA only, with no new mandatory runtime dependency.

Run python -m unittest discover -s tests -p test_polynomial_domains.py -v with the optional native libraries. Run python tools/benchmark_polynomial_domains.py sample_results/polynomial_domains_s026 from the canonical source containing the unchanged S021 current and S022 reference. Local Python3.12.16, NumPy2.3.5, SciPy1.17.0 and NGSolve/Netgen6.2.2608 were used. Exact source-bound supervised regression receipts and original JavaScript/Wasm/HTTP evidence record actual outcomes separately. Local DOM layout is synthetic, without native browser layout qualification. Initial HTTP harness attempts lacked native or legacy core CAD dependencies; their failures are retained and are not passing test evidence. The final dependency-qualified result is recorded separately if run.

Pages runs original reference Python in WebAssembly; native adviser/CAD/Netgen and these QA studies require desktop/source dependencies. Source-specific Windows DEVELOPMENT CI is verified separately. A Python-free child PATH on a hosted runner does not establish permitted clean Windows10/11 offline launch/open/save/solve/cancel/export with no Python installed. Preview geometry CAD uses2.7.0; the legacy core-screening bridge expects2.6.1 and remains unavailable in that preview. Adviser success is not core-bridge qualification. Redistribution/data rights, complete inventory and independent commercial/hardware/Maxwell benchmarks remain pending.

Next: controlled inner/source/thickness refinement and better outer discretisation using the fixed-current full-volume observable; reliable p-aware/equilibrated local estimates before higher-order marking/stopping. Continue practical contacts/rounding/returns/leads, whole-transformer/adviser FEM, native nonlinear/AC and circuit/transient/loss/capacitance/thermal/force workflows. All prior source/evidence/reports and canonical identity/version guards remain preserved. ZIP_LZMA uses Python extraction; Windows Explorer remains unqualified.
