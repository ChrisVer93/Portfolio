# S025 / v0.9.54 — full native-polynomial volume observations

Christian Verrecchia, 17 December 2026. Objective: evaluate the actual signed finite-volume average of accepted higher-order native fields, preserving discontinuous cell traces and avoiding centroid-only approximations. This source-only QA evaluator reconstructs the accepted pinned coefficient field and integrates it through its explicitly owning native element. It does not change the native PDE, accepted field, production GUI, original constant-cell observer, marking rule or stopping criteria. Compiled native libraries remain necessary for coefficient replay; this is not a new native-independent portable polynomial export.

## Unchanged physical model, source, units and boundaries

Main current is the exact S021n2closed rectangular finite-copper source, SHA256cdd061ab6981c7544e853853e1e723d32373e0c76fb1730d8dfe9ed7e0f8a1aa,288original source tetrahedra and I=11.876715755707258A. L=.01m,T=.002m,sigma=58e6S/m,1mVvoltage jump across the exactly paired right-arm y=0seam. Copper occupies[-2L,2L]^2minus(-L,L)^2,z=+-T/2, with all four finite return arms and insulating walls. Original DC laws are Jraw=-sigma grad phi[A/m2],div J=0[A/m3], fixed cut voltage jump[V] and zero normal wall current. Existing conservative RT0fields J(x)=Jc+(divJ/3)(x-xc) are held exactly; no main-study conduction solve, reconstruction or current normalization is repeated. The earlier31.23%raw-to-reconstructed centroid-current correction remains a separate physical-source qualification issue, not itself an explanation for disagreement between two magnetic evaluations using that same recovered J.

Magnetic medium is homogeneous vacuum,mu0=4pi1e-7H/m. B=curl A[T],curl(mu0^-1curl A)=J[A/m2]. Existing mixed HCurlnograds/H1order1gauge solve has weak form integral[(curl A·curl v)+(grad p·v)+(grad q·A)]/mu0dV=integral J·v dV. Tangential A=0and scalar gauge trace0on the exact finite outer box; no magnetic mass penalty or physical gauge energy. Native orders0and2are solved on each matched mesh; focused tests additionally execute order3. All actual tetrahedra are straight affine cells. Source-gradient compatibility, true algebraic residual, physical energy/source-work and45000mixed-DOF ceilings remain unchanged.

Two initial S023frames,D004andD008_coarse, have separately fixed half-extents.04/.08m,3000/6048tet. Each gets one actual existing probe-air Netgen refinement driven by the accepted order-zero field; each resulting frame is solved independently at orders0and2with the same complete solved current. Order-two fields do not drive refinement. Exact source/current and physical boundary checks are inherited from the existing adapter. This does not add higher-order adaptive marking or a reliability/stopping claim.

## Accepted native coefficient replay and ownership

Require complete accepted frame/result hash binding, supported native-loop format, order0/2/3,nograds/full_gradients=False and exact NGSolve/Netgen6.2.2608/netgen-occt7.8.1. Reconstruct exactly the same physical node insertion order, tetrahedron orientation convention, materialmu0, exterior triangle labels, HCurlorder and H1order1layout. Validate unchanged native coordinates, complete element identities, finite full HCurl/gauge vector lengths and the saved mixed-DOF count before assigning coefficients. No PDE/load assembly or solve occurs during replay.

Replay validation independently recomputes every saved cell centroid from its owning element and the complete high-order energy W=integral|B|2/(2mu0)dV[J] using the original native integration order2p+4. Require centroid discrepancy<=2e-8relative to the global saved-centroid vector scale and energy defect<=1e-9relative. These are numerical layout/consistency checks, not mathematical uniqueness proof against forged provenance or qualification of arbitrary basis numbering across versions. Unsupported versions, full-gradient gauges, formats or coefficient layouts are refused. The complete source, mesh, coefficients, energy and historical point data remain unchanged.

Every field sample uses the actual owning native element identified by all four global node IDs. Its actual affine transformation is measured by mapping reference anchors(0,0,0),(1,0,0),(0,1,0),(0,0,1)through the native coordinate CF. Invert that measured physical map for each quadrature point, validate reference containment and evaluate curl A through GetTrafo(element)(IntegrationRule). This avoids assumptions about native vertex order and all global mesh point-finder tie breaking. It samples the full original polynomial; it does not fit a polynomial to centroid summaries or average neighbouring traces.

## Physical volume observable, clipping and exactness

Keep the three S0222mm cubic air probes centred at(0,0,0),(0,0,.01),(.003,.002,.008)m. Bbar=(1/Vp)integral_Vp B dV[T],Vp=8e-9m3. Integrate all signed components before computing norms. Original average_bound remains restricted to order-zero constant fields. The new output explicitly separates B_average_Tfrom centroid_surrogate_B_T; the latter is only the old per-cell centroid vector weighted by intersection volume and is not accepted as the higher-order field average.

Compute tetrahedron/box intersections through four barycentric and six normalized box halfspaces in dimensionless probe coordinates. Enumerate feasible nonparallel triples, weld vertices at12decimal dimensionless precision and reject lower-dimensional contacts. Construct a convex hull and fan every boundary triangle to the mean of all clipped vertices, a strictly interior point for a full-dimensional convex intersection. The resulting sub-tetrahedra cover the clipped polyhedron once. Sum positive physical sub-volumes and compare with the separately computed scalar hull volume (1e-9relative), and each cell's quadrature mass with the existing clipping-volume calculation (1e-8relative). Complete physical probe coverage must agree within1e-7; missing coverage is never renormalized. Valid nonoverlapping accepted mesh topology is assumed; these floating tests are not certified geometric intervals or an arbitrary-overlap certificate.

On each fan tetrahedron use tensor Gauss-Duffy coordinates lambda=(1-u,u(1-v),uv(1-t),uvt),0<u,v,t<1. Physical quadrature weights are6V*w_u*w_v*w_t*u2*v[m3]. A degree-p Cartesian polynomial becomes at most degreep+2in u,p+1in v and pin t including the Jacobian. For the supported affine-cell curl degrees through3, the3point Gauss rule is algebraically exact (through degree5in each tensor coordinate). The separately constructed4point rule is an additional numerical consistency check. Roundoff, hull tolerances and supported native polynomial degree assumptions remain explicit; agreement is not a certified physical or quadrature uncertainty bound. Lower-dimensional tangency has zero weight.

Use the existing complete finite geometry/inventory/duplicate/30000tetcoverage checks to select positive intersections. Its centroid-weighted vector is retained only as the labelled surrogate. Reject any positive-volume source-copper intersection; all current probes remain wholly in nonsingular air. Native replay and observation retain the original45000mixed-DOF limit. This scoped implementation does not qualify curved/isoparametric cells, material interfaces, native AC/nonlinear fields or arbitrary saved native formats.

## Independent analytical and actual native checks

Analytical tests integrate a complete signed cubic vector over a cut rectangular observer crossing multiple tetrahedra: (x3+2yz,x2z-y3,-x+y2+3z3). Exact reference uses independent separable rectangular monomial moments. A second test clips the positive unit simplex with[0,.5]^3and checks volume5/48m3and cubic/mixed moments by subtracting the opposite-corner simplex from the cube. For that simplex, integral u^i v^j w^k=h^(i+j+k+3)i!j!k!/(i+j+k+3)!,with binomial expansion for x=h-u,etc. These calculations do not reuse the convex fan or native integration. Tangency, bad rules, incomplete coverage, nonfinite samples and stale bindings are rejected.

The focused native method genuinely solves orders0/2/3on one actual n1closed DC source in a.04mbox. It checks immutable callers, full replay energy, two quadrature rules, agreement with the old exact constant-cell API only for order0,and preservation of that API's higher-order rejection. A deliberately altered coefficient length with a refreshed synthetic hash receipt is still rejected by actual basis dimensions. Four focused methods passed; the one native method is explicitly optional in reference-only discovery. Focused counts overlap the regression and are not added. Order3is tested in this focused case only, not a main-study accuracy qualification or saved full order3design case.

## Actual eight fresh matched-order field cases

| Fixed box | h level | Native order | Tet | Mixed DOFs | Energy microJ | Centre diff | Axial diff | Off-axis diff |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|D004|0|0|3000|4851|2.076768285145|4.496941%|24.769971%|36.580512%|
|D004|0|2|3000|17651|2.584385902517|5.264124%|8.354307%|7.731609%|
|D004|1|0|4362|6728|2.113822291844|5.304979%|15.021072%|28.375382%|
|D004|1|2|4362|25006|2.588302616199|4.893993%|6.787688%|6.255294%|
|D008_coarse|0|0|6048|9375|2.170110268226|1.061273%|18.539288%|31.437390%|
|D008_coarse|0|2|6048|34815|2.676659210597|1.619150%|2.434042%|2.619833%|
|D008_coarse|1|0|7538|11397|2.207412738276|1.576944%|8.739910%|23.064030%|
|D008_coarse|1|2|7538|42797|2.680651777899|1.239854%|0.691547%|1.191892%|

All8declared fields genuinely solved; no budget rejection occurred. Largest42797mixedDOFfits the unchanged45000limit. Two existing geometric probe-air refinements were performed; each order2field uses exactly the same complete mesh/current/boundary as its order0counterpart. Main study does not reuse historical field solves; only current, initial geometry and independent S022reference data are reused. Full native coefficients, meshes/current, observations, checks and actual mark plans are saved.

Maximum main-study Q3→Q4relative vector change: 6.022091961205077e-16. Maximum replay relative energy defect: 0.0. Maximum owning-centroid discrepancy relative to global centroid scale: 2.8030660706390116e-15. Maximum old-order0-versus-new full-rule absolute vector difference: 5.448359604459645e-19T.

## Full-field versus centroid surrogate

Relative surrogate difference is||Bbar_full-Bbar_centroid||/||Bbar_full||,not the external/reference error.

D004h0p2: centre/axial/offaxis surrogate differences=[3.986820431675433, 8.824760256440834, 5.7702013496864035]percent.

D004h1p2: centre/axial/offaxis surrogate differences=[1.1693465694115979, 7.073215065012857, 5.601992602122206]percent.

D008_coarseh0p2: centre/axial/offaxis surrogate differences=[3.845172283812411, 8.317142692469256, 5.480530665897728]percent.

D008_coarseh1p2: centre/axial/offaxis surrogate differences=[1.127690130388564, 6.695291692542589, 5.325318084993012]percent.

The largest main-study centroid-surrogate discrepancy is about8.82%,despite a bound accepted coefficient field and tiny replay/quad defects. Thus a higher-order centroid array alone cannot establish the intended finite-volume observable. The original S024centre worsening, however, used order0constant-cell fields and is NOT explained by this higher-order approximation issue: the new full-rule observer reproduces the original order0operator. S025larger-box p2/h1comparisons about1.24%/.69%/1.19%do not retroactively qualify all S024meshes or establish local convergence. Smaller-box p2comparisons remain4.9–8.4%depending on observer/level; higher order alone does not remove finite-boundary or source/mesh issues.

Reference remains the unchanged S022same-current numerical free-space Q5source/observer3volume average; its source hash is checked before solving. No new independent reference calculation is claimed. Prior source/observer rule sensitivities<=9.482e-6/8.159e-6relative are numerical observations, not certified uncertainty. Finite native boxes and infinite-space reference have different boundary conditions. This is no matched Maxwell/FEMM/COMSOL/Flux/hardware comparison or true bounded-PDE error certificate. A small discrepancy at a few fixed volume probes is not a field maximum, point-field, matrix/inductance or design-accuracy qualification.

## Reproduction, platform and remaining programme

Run python -m unittest discover -s tests -p test_polynomial_volume_probe.py -v with optional exact native dependencies for the genuine3order method. Run python tools/benchmark_polynomial_volume_probe.py sample_results/polynomial_volume_s025 from the canonical archive containing the exact prior S023frames/S022reference. This regenerates all8nativefields and matched observations. Python3.12,NumPy2.3.5,SciPy1.17.0and NGSolve/Netgen6.2.2608were used; all new code remains QA/source-only, without a new mandatory application dependency. Raw focused/repository/profile/JS/actual DOM/nativeHTTP/genuine Pyodide and source-specific CI evidence accompany the report. Local DOM geometry is synthetic. Optional native/CAD skips stay explicit, and actual supervised completion/source audits bind the final executable bytes.

Pages runs original reference Python/WebAssembly. Native adviser/CAD/Netgen and this coefficient-replay observer require desktop/source native libraries. Windows DEVELOPMENT CI/build/frozen smoke does not qualify a permitted clean Windows10/11offline/noPythoninstalled launch/open/save/solve/cancel/export, physical/commercial validation or final feature completion. Geometry CAD uses2.7.0; legacy core-screening expects2.6.1and remains unavailable in the preview. Adviser success is not core-bridge qualification. No independent binary download or external field/hardware validation is claimed.

Continue matched h/p/source/thickness and larger-domain qualification using the same physical current and full-volume observable, including the centre trend. Native-independent portable loop-field export, reliable p-aware/equilibrated marking/stopping, practical rounded corners/terminals/leads, matched whole-transformer/adviser FEM, native nonlinear/AC, circuit/transient/loss/capacitance/thermal/force workflows, full inventory, redistribution/data rights and clean-Windows qualification remain open. All previous source/evidence/reports and canonical identity/version guards are preserved. ZIP_LZMA requires Python extraction; Explorer remains unqualified.
