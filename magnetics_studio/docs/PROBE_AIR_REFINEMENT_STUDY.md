# S024 / v0.9.53 — fixed-source probe-air refinement

Christian Verrecchia, 16 December 2026. Objective: test local field approximation by refining air cells surrounding the same physical observer volumes, with identical solved current and fixed finite boundary. This is a source-only controlled numerical study using the existing Netgen/NGSolve formulation and conformity refinement. Geometry-targeted marking is explicit; no new production error estimator, stopping rule, GUI mode or mandatory dependency is introduced.

## Physical model, governing equations, SI and source assumptions

Reuse the exact S021n2finite rectangular copper current snapshot SHA256cdd061ab6981c7544e853853e1e723d32373e0c76fb1730d8dfe9ed7e0f8a1aa:288source tetrahedra,I=11.876715755707258A,L=.01m,T=.002m,sigma=58e6S/m,1mV voltage jump on a paired coincident right-arm y=0cut. The complete four-arm copper return occupies[-2L,2L]^2minus(-L,L)^2, z=+-T/2. All physical conductor walls are insulating. This is a closed finite source with an ideal voltage-jump seam, not an external lead/load circuit or complete transformer/core model.

Original DC equations: Jraw=-sigma grad(phi)[A/m2], div J=0[A/m3], prescribed cut voltage jump[V] and zero normal wall current. The existing conservative RT0reconstruction is reused: J(x)=Jc+(divJ/3)(x-xc) on each original source tetrahedron, with shared normal flux, wall/seam circulation and complete volume checks. Every refined magnetic copper child is bound to its exact original source parent and uses that same affine current. No new DC solve or reconstruction/normalization is performed for the main study. The prior31.23%raw-to-reconstructed centroid correction remains a separate physical-source issue; it cannot by itself explain a discrepancy between two magnetic evaluations using exactly that same recovered J.

Magnetic model: homogeneous vacuum mu0=4pi1e-7H/m; B=curl A[T], curl(mu0^-1curl A)=J[A/m2]. The unchanged mixed HCurlorder0(nograds)/H1order1gauge formulation has weak form integral[(curl A·curl v)+(grad p·v)+(grad q·A)]/mu0dV=integral J·v dV, tangential A=0and scalar gauge trace0on the physical outer box. There is no physical gauge energy or magnetic mass regularization. Source-gradient compatibility, actual sparse residual and physical energy/source-work checks remain active. Existing45000mixedDOF and adapter limits are retained; this QA measurement additionally caps30000tet.

## Controlled initial meshes, observer and mark selection

Start from exact prior S023D008_fineandD016_coarseframes: two separately fixed.08m/.16mhalf-extent boxes,10584tet/15979mixedDOFs each. Source and initial near-source meshes are retained from the canonical archive. Initial fields are freshly solved, not reused. The two sequences are not relabelled a nested boundary-error estimate: their exterior recipes and subsequent conformity refinements differ.

Keep the three S0222mm cubic air probes centred at(0,0,0),(0,0,.01),(.003,.002,.008)m. The physical observable is vector Bbar=(1/Vp)integral_Vp B dV[T], Vp=8e-9m3. Existing independent tetrahedron-box convex intersection weights integrate every constant-cell signed vector; require complete volume coverage, actual air ownership and accepted frame/field hashes. Cell partitions and weights may change with refinement; the physical box and volume definition do not. Higher-order centroid-only fields remain rejected.

Select every positive-intersection air cell, then one snapshot-based layer of actual face-sharing air neighbours (halo1). Pure edge/vertex contacts do not create adjacency. Explicit marks contain no copper. The existing residual squared-indicator share of this mark set is measured separately as a diagnostic; it does not determine selection and is not a true-error/reliability estimate. These geometric marks are not a new production adaptive strategy or a fair performance ranking against a different historical residual-driven mesh/source.

Run the unchanged Netgen refinement on the actual marked cells, with real conformity closure. Independently rebind every actual copper child to the original affine source with complete parent volumes. Detach the candidate's source ownership before returning it, so mutating a future candidate cannot affect the accepted caller through the existing adapter's shared source reference. Require byte-identical caller/source snapshots and unchanged physical boundary metadata before accepting a candidate. It still needs an actual native field solve before being credited as a result.

## Independent complete physical-boundary checks

Reconstruct all face incidence from actual volume cells. Require all interior faces to have two owners, and the stored exterior to equal exactly the one-owner triangles with no duplicates. Every exterior triangle must lie on exactly one positive-area cube plane x/y/z=+-D. Sum each plane area independently and compare with4D2[m2], and integrate total tetrahedral volume against8D3[m3]. Face tolerance1e-9relative and volume tolerance1e-10relative; coordinate-plane tolerance1e-11relative. These are finite arithmetic checks on a valid nonoverlapping FEM partition, not an arbitrary-mesh overlap certificate. Boundary facet subdivisions may change; the physical tangential-A condition/box does not.

Conformity closure may split unmarked air or copper in general; explicit air marks alone do not prove actual refinement remains confined to the selected region. This study independently accounts for actual coarse parents split using the full verified fine-to-coarse parent maps, and compares physical copper tetrahedron sets. All four actual runs retain exactly the original288copper tetrahedra. The first step in each box also splits42coarse cells with a vertex outside the.04m inner box; local marking is therefore not a claim of an unchanged exterior mesh.

## Exact interlevel checks and independent comparison

For consecutive same-domain conforming fields, W=integral|B|2/(2mu0)dV[J]; deltaWnorm=integral|Bfine-Bcoarse|2/(2mu0)dV. Existing independent comparator requires every fine tetrahedron wholly within one complete original parent and full parent-volume coverage. It integrates all physical signed constant-cell differences and compares deltaWnorm with Wfine-Wcoarse, the discrete Galerkin energy increment. rB=sqrt(deltaWnorm/Wfine) is an interlevel change, not unknown continuum/local error. The exact same source and physical boundary are required. Stored energy is independently recomputed from every complete field. Small identity defects measure consistency, not design accuracy or a production stopping bound.

Reference remains the genuine unchanged S022same-current free-space Q5source/observer3numerical volume average. The benchmark checks its source SHA256before solving. No new reference solve is claimed. Prior source/observer rule sensitivities<=9.482e-6/8.159e-6relative are numerical changes, not certified quadrature uncertainty. Finite native boxes and infinite-space reference have different boundary conditions, so their disagreement still combines discretisation/boundary/reference effects. No Maxwell/FEMM/COMSOL/Flux/hardware comparison is present.

## Actual six fresh native field cases

| Fixed box | h level | Tetrahedra | Mixed DOFs | Energy microJ | Centre diff | Axial diff | Off-axis diff |
|---|---:|---:|---:|---:|---:|---:|---:|
|D008_fine|0|10584|15979|2.174986821088|0.943820%|18.195345%|31.158106%|
|D008_fine|1|12074|18001|2.212235765336|1.384754%|8.410563%|22.787142%|
|D008_fine|2|15652|22857|2.240862449815|3.450071%|4.857200%|6.381276%|
|D016_coarse|0|10584|15979|2.181282527291|0.839230%|17.779448%|30.811550%|
|D016_coarse|1|12074|18001|2.218593170194|1.131737%|7.968778%|22.414462%|
|D016_coarse|2|15691|22910|2.247835935563|3.161333%|4.463722%|6.006142%|

Each sequence completed exactly3accepted solves and stopped at the declared pass_limit. There were no budget rejections in this final study; the largest field has15691tet/22910mixedDOF. A separate focused method freshly solves2native fields after an actual n1DCfixture solve; focused counts overlap discovery and are not added to the main6cases. All main initial source/native field hashes, coefficients, currents, marks, boundaries, volume weights and exact interlevel parent maps are retained.

Centre disagreement worsens across the3levels (about0.94→1.38→3.45%and0.84→1.13→3.16%). Axial/offaxis disagreements fall to4.86%/6.38%and4.46%/6.01%. No uniform local convergence or true-error bound follows. Reduction at two finite-volume observations does not qualify point fields, field maxima, energy/inductance design accuracy or unrelated geometries. Further inner/source/thickness and boundary qualification is required.

D008_fine h0→h1: rB=0.129760132203; difference energy=3.72489442473e-08J; energy increment=3.72489442473e-08J; identity defect=2.24200058098e-13; max parent-volume defect=4.4408920985e-16.

D008_fine h1→h2: rB=0.113025887542; difference energy=2.86266844788e-08J; energy increment=2.86266844788e-08J; identity defect=4.58859569891e-14; max parent-volume defect=6.66133814775e-16.

D016_coarse h0→h1: rB=0.129681352227; difference energy=3.73106429033e-08J; energy increment=3.73106429033e-08J; identity defect=2.26667082758e-13; max parent-volume defect=4.4408920985e-16.

D016_coarse h1→h2: rB=0.114058305413; difference energy=2.92427653688e-08J; energy increment=2.92427653688e-08J; identity defect=1.27629479523e-13; max parent-volume defect=6.66133814775e-16.

## Exact marks, residual diagnostics and conformity accounting

D008_fine h0: positive probe seeds=43, explicit air marks=85, marked residual fraction=0.0113905450912, copper children=288→288, source parent-volume defect=0.0. Actual closure accounting: {'name': 'D008_fine', 'from_level': 0, 'to_level': 1, 'explicit_marked': 85, 'split_coarse_cells': 366, 'explicit_marks_split': 85, 'unmarked_coarse_cells_split': 281, 'split_copper_coarse_cells': 0, 'split_cells_outside_inner_004m': 42, 'exact_copper_cell_sets_unchanged': True}.

D008_fine h1: positive probe seeds=107, explicit air marks=213, marked residual fraction=0.000834464063533, copper children=288→288, source parent-volume defect=0.0. Actual closure accounting: {'name': 'D008_fine', 'from_level': 1, 'to_level': 2, 'explicit_marked': 213, 'split_coarse_cells': 979, 'explicit_marks_split': 213, 'unmarked_coarse_cells_split': 766, 'split_copper_coarse_cells': 0, 'split_cells_outside_inner_004m': 0, 'exact_copper_cell_sets_unchanged': True}.

D016_coarse h0: positive probe seeds=43, explicit air marks=85, marked residual fraction=0.0113794937053, copper children=288→288, source parent-volume defect=0.0. Actual closure accounting: {'name': 'D016_coarse', 'from_level': 0, 'to_level': 1, 'explicit_marked': 85, 'split_coarse_cells': 366, 'explicit_marks_split': 85, 'unmarked_coarse_cells_split': 281, 'split_copper_coarse_cells': 0, 'split_cells_outside_inner_004m': 42, 'exact_copper_cell_sets_unchanged': True}.

D016_coarse h1: positive probe seeds=107, explicit air marks=213, marked residual fraction=0.000825531491507, copper children=288→288, source parent-volume defect=0.0. Actual closure accounting: {'name': 'D016_coarse', 'from_level': 1, 'to_level': 2, 'explicit_marked': 213, 'split_coarse_cells': 995, 'explicit_marks_split': 213, 'unmarked_coarse_cells_split': 782, 'split_copper_coarse_cells': 0, 'split_cells_outside_inner_004m': 0, 'exact_copper_cell_sets_unchanged': True}.

The selected residual fractions (about1.14%then0.083%) are small fractions of the global squared proxy. Their values do not certify local error or establish superiority of this marking strategy. Selection is explicitly geometric. The conformity counts show why claims about where the actual mesh changed must use real parent maps, not the requested mark count alone.

## Reproduction, tests and limitations

Run python -m unittest discover -s tests -p test_probe_air_refinement.py -v. Four focused native-enabled methods passed: strict controls/order; analytical cube volume/face areas plus missing/duplicate/moved exterior rejection; explicitly synthetic constant-Bselection fixture with immutable callers/air halo/stale-field rejection; and two actual native fields plus real refinement, detached source ownership, exact physical source/current/domain and nested-field identities. The synthetic constant field is a geometry fixture, not a solved FEM result. Reference-only regression explicitly skips the one optional native method.

Run python tools/benchmark_probe_air_refinement.py sample_results/probe_air_s024 from the canonical archive (which includes exact prior S023frames and S022reference). It freshly solves all6cases, performs4genuine Netgen refinements and saves exact full arrays/proofs/stop reasons. All source reference and original output data are preserved. Native environment: Python3.12, NumPy2.3.5/SciPy1.17.0, NGSolve/Netgen6.2.2608. Original105JS+76polynomial, actual DOM/nativeHTTP and genuine Pyodide workflows have separate logs; local DOM geometry is synthetic. The supervised full regression and independent source audits remain tied to exact delivered executable bytes. Optional native/CAD skips remain explicit.

Pages still runs original reference Python/WebAssembly; native adviser/CAD/Netgen and this local-air study are desktop/source-only. Windows DEVELOPMENT CI/build/frozen smoke is not permitted clean Windows10/11offline/noPythoninstalled launch/open/save/solve/cancel/export qualification or full physical/commercial validation. The legacy core-screening bridge still expects CadQuery2.6.1, while packaged geometry CAD uses2.7.0; adviser success is not core-bridge availability. No independently downloaded binary or external field/hardware qualification is claimed.

## Next physics

Continue controlled local/source-region and thickness refinement and larger-domain checks with the same current and finite-volume observations, including the worsening centre result. Extend full polynomial-cell volume integration for meaningful higher-order observation; establish p-aware/equilibrated local reliability before higher-order marking/stopping. Practical rounded corner/contact/return/lead integration, matched whole-transformer/adviser FEM, native nonlinear/AC, circuit/transient/loss/capacitance/thermal/force workflows, external commercial/hardware references, inventory, redistribution/data rights and clean-Windows qualification remain open. All historical files/reports and canonical identity/version guards are preserved. ZIP_LZMA requires Python extraction; Explorer remains unqualified.
