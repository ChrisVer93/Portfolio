# S019 / v0.9.48 — finite-terminal conductor corners, 10 December 2026

Completed a fresh bounded physical-source qualification study using the unchanged application solve_tagged_dc. Two real equipotential-terminal conductor models use a sharp270degree bend, full high cap or central-half high contact, constant58MS/m conductivity,1mV drive,10mm scale and2mm thickness. All other surfaces are insulating. Structured3D conductor-only P1 meshes have480/1920/7680/30720tet with exact fitted terminal identities. Complete meshes, boundary tags, potentials, raw constitutive cell J, terminal reactions and Joule work are saved. This open-terminal source has no external return and is explicitly not a closed magnetostatic source. No production PDE, physical source/mesh/gauge/diagnostic/refinement algorithm or new GUI control is changed.

Eight actual application bend solves, six independently assembled planar NGSolve H1order2/3 references and one application bar control completed. Exact bar resistance relative difference5.55e-15. Finest full/partial P1 resistance39.2759031251/40.1359869909microohm; finest planar reference39.2979159642/40.2368429316microohm. Final P1 mesh resistance increments0.093897%/0.308907%; finest P1-versus-planar differences-0.056015%/-0.250656%. Raw global peak J grows to4.774818/5.701080MA/m2; near-bend last-mesh peak exponents0.34670/0.34361 and partial-contact0.55321 are finite-mesh observations. Ideal Laplace exponents J~r^-1/3 at the insulating reentrant corner and J~r^-1/2 at the contact junction explain why a sharp edge has no finite converged point maximum. They are not a certified measured asymptotic rate.

Independent reference h-halving resistance changes are0.005686%/0.035449%, but the closest partial-contact probe at r/L=.04 changes8.288904%. That local reference is NOT converged. Physical rounding/contact resistance and independent thickness-mesh qualification are absent. The3DP1 field has a decreasing but nonzero axial artifact; raw cell J is not conservatively reconstructed here. No nested3Dtet-space/error identity, absolute local error bound, design peak limit or magnetic field result is asserted.

Final source-bound regression:57completed modules,257passed,73optional native/CAD skips,zero failed/error/unverified. Independent working-source audit passed. Five focused native-enabled methods and the repository-style checkout passed, including genuine separate planar-reference/application solves, analyticbar and signed drive/material scaling; these overlap discovery and are not summed. Original105JavaScript+76polynomial assertions passed (transcribed console summary explicitly labelled). Actual original DOM/nativeHTTP and genuine Pyodide2D3D/AC/export/cancel/state-retention passed; local DOM geometry is synthetic. All49production engine Python files except browser version metadata and5657protected preceding files remain byte-identical. Higher-order application solves STILL require one pass.

Publication sourcef98481cdf181580db3e4664aef1c55a5b1006dc6:10matched runtime/build/test/verification blobs,6existing blob guards and current-head lease,zero unrelated Portfolio/LossLab changes. Source-specific Pages48621432682/job149420468673 and Windows48621432650/job149420468195 passed. Windows executed all5new methods without skips, including the independent native planar reference. Original frozen reference/native order3/adviser/cancel/open-save/export/state-retention DEVELOPMENT smoke passed with Python absent from childPATH. DEVELOPMENT https://github.com/ChrisVer93/Portfolio/releases/tag/magnetics-f98481cdf181 targets exactf98481cdf181580db3e4664aef1c55a5b1006dc6. GitHub reports ZIP303095940bytes/sha256:6b0ce3678d3366dcf39184aeca3886cc06188c53d4dfcd928e07c51d53e2605f; the binary was not independently downloaded locally. The frozen metadata reports geometry CAD available with CadQuery2.7.0 but the legacy OpenMagnetics core bridge unavailable because its expected2.6.1 pin differs; no core-bridge availability is inferred from adviser success. Pages remains original reference Python/WebAssembly; native adviser/CAD/Netgen are desktop-only. Hosted preview smoke does not establish permitted clean-Windows10/11offline/noPythoninstalled launch/open/save/solve/cancel/export, physical/commercial/hardware qualification or final feature completion.

Separate docs/reports/Task_S019_Terminal_Corner_Report.html explains all143added/replacement executable/declaration physical lines in10files, full exact source/patches/stable line numbers/SHA256, physical equations/SI/source/boundaries/algorithms, all actual models/conservation/reference observations, raw logs/source-bound receipts and limits. See docs/TERMINAL_CORNER_STUDY.md and sample_results/terminal_s019/. All study/reference/benchmark/test/baseline/report code is development QA. The unfinished9December scratch copy was absent; this source was reconstructed from canonicalv0.9.47 and all credited evidence freshly executed. Canonical identity/version guards and historical evidence are preserved. ZIP_LZMA requires Python extraction; Explorer remains unqualified.

NEXT PHYSICS: conservative finite-terminal current transfer with an explicit return, source-discretisation/local magnetic error qualification on controlled meshes and physical corner/contact rounding before peak-current design claims. Continue p-aware/equilibrated reliability before higher-order marking/stopping; matched whole-transformer/adviser FEM, native nonlinear/AC, losses and circuit/transient/thermal/capacitance workflows. Genuine external FEMM/Maxwell/COMSOL/Flux/hardware benchmarks, full capability inventory, transitive redistribution/data rights and clean-Windows final qualification remain pending. No continuous-execution or parity promise. Historical checkpoints follow.

# S018 / v0.9.47 — exact interlevel magnetic-field changes, 8 December 2026

Added source-only exact nested-cell comparison and a controlled fixed-source magnetic h-refinement study using the existing finite-current application formulation. Full physical coarse/fine tetrahedron containment, complete magnetic parent-volume coverage, complete finite constant B vectors, independently recomputed energies, identical current snapshot and fixed domain metadata are required. Changed source/domain/order, lost/duplicated/crossing cells, stale/nonfinite fields/energies are rejected. Higher-order centroid samples are explicitly rejected. Exact D=sum(V|Bfine-Bcoarse|²)/(2mu0), r=sqrt(D/Wfine) and the independent Galerkin check D≈Wfine−Wcoarse are recorded; no true-error bound, production marker/stopping change or new GUI feature.

One fresh48tet finite closed-loop copper source,13.956675808618982A, is reused unchanged in two fixed polygonal cylindrical domains with radius/half-height0.08m and0.26m. Three genuinely solved order-zero residual-driven native h levels per domain:1848→4066→10511tet and3960→7650→14005tet, respectively. All6solves completed within the existing budgets and stopped at the declared pass limit. Mixed DOFs2775/5913/14704 and5727/10945/19618. Exact relative interlevel B norms34.72497%→29.90738% and34.67862%→29.60085%; all four energy-increment identity defects≤1.25378e-13, magnetic parent-volume error≤1.11023e-15. Physical energies increase2.024632617300→2.302242367756→2.528395051277 and2.030671726030→2.308265293012→2.529941384875microjoule.

Local probe differences are NONMONOTONIC despite increasing energy and decreasing interlevel norms. Axial same-current free-space differences18.83863%→21.09908%→23.77233% on0.08m,13.23179%→15.44948%→18.49484% on0.26m. First-two-level residual proxies fall6.51260→3.72198 and6.50292→3.71730; final proxy is not computed because no further marking is requested. Do not infer unmeasured final proxy, continuum/local-error convergence or an infinite-domain solution. Existing native incident-cell point sampling and finite-boundary effects remain distinct from exact volume interlevel accounting. Same-source free-space Biot-Savart quadrature uncertainty is not freshly certified. No commercial/hardware reference is used.

Full saved source SHA054693e03e70bbda8849577c9c3044ced7d0611d393eea94e0619f1713afaf72 is identical across every S018level/domain. An initial assumption that this entire fresh snapshot would hash identically to S017 was rejected before publication: only /solver/seconds differs; every physical source leaf is identical. No source or physics change was hidden. Complete provenance comparison is saved separately.

Final source-bound regression:56completed modules,253passed,72optional native/CAD skips,zero failed/error/unverified. Independent working-source audit passed. Five focused native-enabled methods passed:4independent synthetic methods plus1method with2actual native solves; these overlap discovery and are not added to counts. Six separately saved study solves completed. Repository-style checkout passed all5newmethods. Actual original DOM/nativeHTTP, genuine Pyodide reference2D/3D/AC/export/cancel/state-retention and105originalJS+76polynomial assertions passed; local DOM geometry is synthetic. All49production engine Python files except browser version metadata and5490protected preceding files remain byte-identical. Higher-order application solves STILL require one pass.

Publication sourcee00ede288795b39498377884a52f710f04220575:10matched runtime/build/test/verification blobs,6existing blob guards and current-head lease,zero unrelated Portfolio/LossLab changes. Source-specific Pages48133999402/job147717446960 and Windows48133999394/job147717446451 passed. Windows ran all5new methods without skips, including the actual two-solve nested-field test, plus the existing analytical/interface/local/mesh/corner/domain checks. Original frozen native/adviser/cancel/open-save/export/state-retention DEVELOPMENT smoke passed with Python absent from childPATH. DEVELOPMENT https://github.com/ChrisVer93/Portfolio/releases/tag/magnetics-e00ede288795 targets exacte00ede288795b39498377884a52f710f04220575. GitHub reports ZIP303086699bytes/sha256:62ee6ab923e4ca0b80b852587c17d6b591f496baed0ce298045d2de8df7f0a51; the binary was not independently downloaded locally. Current-source publication verification is restored; no root cause is inferred for the preceding startup failure and no clean-Windows10/11/full-release or physical/commercial qualification is claimed. The preceding Pages startup-failed run47900337399 had no jobs; an8December failed-jobs retry was refused GitHub403 “This workflow run cannot be retried”. Its startup cause remains undiagnosed. No authentication/security setting was changed or bypassed. Do not attribute older successful Windows smoke to this source. Pages remains original reference Python in WebAssembly; native adviser/CAD/Netgen are desktop-only. No permitted clean-Windows10/11offline/no-Python-installed launch/open/save/solve/cancel/export or physical/commercial/Maxwell qualification is established.

Separate docs/reports/Task_S018_Mesh_Difference_Report.html discloses172added/replacement executable/declaration physical lines in10files, exact full source/patches/stable line numbers/SHA256, equations/SI/source/boundary/gauge/algorithm assumptions, actual6cases/4comparison maps, full logs/source-bound receipts and limits. See docs/LOOP_MESH_STUDY.md, sample_results/mesh_s018/ and verification/s018_baseline/. All comparison/benchmark/reference fixture/report authoring is development QA, not a mandatory runtime dependency or new production refinement algorithm. Canonical archive retains its identity/version guard and ZIP_LZMA format; use Python extraction, Explorer unqualified. Preserve all historical reports/evidence and previous working development release.

NEXT PHYSICS: practical finite-current/terminal singularities and calibrated local-error behaviour on controlled magnetic meshes before higher-order marking/stopping. Continue whole transformer copper/returns/terminals/core, matched adviser/FEM, native nonlinear/AC, losses, circuit/transient/thermal/capacitance stationary workflows. External FEMM/Maxwell/COMSOL/Flux/hardware validation, full capability inventory, transitive redistribution/data rights and clean-Windows qualification remain open. This exact interlevel check does not qualify practical open terminals, full transformer operation or absolute field accuracy. No continuous-execution promise. Historical checkpoints follow.

# S017 / v0.9.46 — fixed-current exterior domains, 7 December 2026

Completed a tested source-only physics qualification increment: guarded expanded-domain study using the existing finite-current application mixed HCurl formulation. One actually solved coarse closed copper source (48 tetrahedra,13.956675808618982A) is reused unchanged. Complete source SHA and exact physical vertex/source-tag guards retain all1848original magnetic tetrahedra across radial/axial boundaries0.08/0.14/0.26/0.50m, with0/960/2112/3456added zero-current air cells. Exact source coverage and detached caller ownership are checked; changed current, moved inner vertices/planes/hole partition and duplicate current ownership are rejected. No new application boundary control, physical formulation or higher-order marking/stopping rule.

Six fresh native domain/order cases passed: order2 on all four domains, order3 only on the two smaller domains within the unchanged45000mixed-DOF ceiling. Tetrahedra1848/2808/3960/5304; order2DOFs10455/15707/21983/29283; order3DOFs27519/41507. Order2energy2.667307614785→2.672325574329→2.673289556672→2.673442494335microjoule. Same-current free-space axial probe differences10.90125%→6.38608%→5.45402%→5.30238%; order3differences7.20821%/2.66709% on0.08/0.14m. Last order2domain-energy change0.005721%, but same-domain order2→3energy changes about3.16%: small domain-energy changes do not qualify physical convergence. Separate current-normalised smooth-annulus quadrature is stable to1.44e-14 at the probes; smooth/faceted source differences remain separate. Exact RT0-current free-space quadrature uncertainty is not freshly certified. Coarse outer shells, finite boundary and source/discretisation effects remain; no infinite-domain error bound or design qualification.

An exploratory order3/0.26m solve correctly rejected the existing DOF budget; no partial result is credited and no budget increased. Initial tuple-mutation test fixture error is retained and corrected by replacing a retained physical vertex. Final focused native-enabled suite4methods passed, including2actual field solves; those overlap discovery and are not summed. Six separately saved study cases completed. Source-bound final regression55completed modules,249passed,71optional native/CAD skips,zero failed/error/unverified. Independent working-source audit passed. Original105JavaScript+76polynomial assertions, actual Pyodide reference2D/3D/AC/export/cancel/state-retention and original DOM/nativeHTTP passed; local DOM layout is synthetic. All49production engine Python files except browser version metadata and5334protected prior files remain byte-identical. Higher orders still require one application pass.

PUBLICATION IS PARTIAL, WINDOWS CORRECTION CI PENDING. Initial source99f6edb4d09cbe336a5aebc311b6c2f888a09bbc passed Pages47898963293/job146909030283, including real Chromium interface checks. Its Windows47898963195/job146909030718 passed the preceding analytical/interface/local/mesh/corner tests, then failed to import the omitted existing tests.test_loop_fem fixture before the new suite/build. No executable was generated/published by that failed run. Correction8757f003460c6b6a89233cf295ed6a799c5b6bc2 synchronises three original fixture files byte-identically and triggers CI on all test changes; isolated repository-style checkout passed all4newmethods including both native solves. Final source2342ff0d2d78d9108f3d8103962706439616d478 also fixes OMP/OpenBLAS to one thread, matching qualified local QA. Initial6existing blob guards, two correction workflow-blob guards and all current-head leases were used;13final affected GitHub paths,zero unrelated Portfolio/LossLab changes. Source/reference browser bytes are unchanged across these correction commits.

No workflow run was observed for either correction commit after repeated actual API/UI checks. The connector has no manual dispatch capability; the Actions browser is signed out and git transport has no available username. No authentication/security was bypassed. Do not rerun the failed old commit as if it included the fix. FIRST publication follow-up: resolve current GitHub head/guards, obtain a permitted run of Pages/Windows on the corrected source, inspect actual new tests/frozen smoke and source-specific release. Prior working DEVELOPMENT release remains https://github.com/ChrisVer93/Portfolio/releases/tag/magnetics-7d7885b5bda3; no newv0.9.46Windows executable or corrected-source Windows pass is claimed. Existing source numerical qualification is complete; packaging qualification remains pending. The prior canonicalv0.9.45working source is retained in version history, and original solver code/historical evidence remains unchanged here.

Separate docs/reports/Task_S017_Loop_Domain_Report.html explains150added/replacement executable/declaration physical lines in10files, complete source/patches/stable line numbers/SHA256, physical equations/units/source/boundary/gauge, exact-current versus smooth-reference conventions, all actual cases/failed probes/raw logs/source-bound receipts/limits. See docs/LOOP_DOMAIN_STUDY.md and sample_results/domain_s017/. The three newly synchronised GitHub fixture modules already existed in the canonical source and are byte-identical, not new physics code. Study/benchmark/test/baseline/report authoring is QA only. Canonical ZIP uses ZIP_LZMA; use Python extraction, Explorer remains unqualified. Development executables are authorised; no permitted clean-Windows10/11offline/no-Python-installed launch/open/save/solve/cancel/export, physical/commercial/Maxwell validation or full feature completion is established.

NEXT PHYSICS: practical finite-current/terminal singularities and controlled magnetic refinement with source/domain effects separated, p-aware/equilibrated reliability before higher-order marking; continue solved copper/returns/terminals/core, matched adviser/FEM, native nonlinear/AC and full stationary workflows. This empirical domain study does not complete practical-source singularities or qualify arbitrary open boundaries. Genuine FEMM/Maxwell/COMSOL/Flux/hardware, transitive redistribution/data rights and clean-Windows final qualification remain pending. Preserve canonical identity/version guards, historical reports/evidence and unrelated portfolio/LossLab work. No continuous-execution promise. Historical checkpoints follow.

# S016 / v0.9.45 — boundary-driven geometric corner singularity,6December2026

Added a source-only singular L-prism reference and genuine full-space HCurl benchmark. Ax=qL*rho^(2/3)*sin(2theta/3) gives B~rho^(-1/3), finite energy and an unbounded edge field. Own smooth angular energy integral and independent Cartesian Green check agree; actual error uses E²=2Wexact+2Wh-2Cfar, retaining the actual interpolated FE trace and gauge-induced field perturbation. No singular-volume quadrature is used as the primary error reference. Exact-reference boundary energy and actual zero end/wedge traces are checked before omitting those boundary contributions. Initial unmasked gradient-suppressed/full-space lifting probes failed zero-trace checks and remain explicitly unqualified; full gradient retention alone was insufficient. Final benchmark explicitly zeros physical zero-boundary DOFs before its free correction. This full-space inhomogeneous-boundary QA configuration is not a new application boundary feature; original zero-boundary source/trialspace and all production algorithms are unchanged.

Four fresh native cases,94/386tet,orders2/3: relative B-energy-norm errors p2 8.64616%→7.13762%, p3 5.50249%→4.53417%. Set effectivity1.83287–3.00290, projection0.907206–1.01793, source residual7.97857–13.36272. Projection underestimates three cases and slightly overestimates one: no general reliability constant or certified bound. Direct singular-volume order48 integrals underestimate the smooth-boundary error reference by0.111–0.370%; those are numerical observations, not certified local intervals. Pure curl/sign/singularity/units/energy tests and actual native zero-trace/error and signed/material/length scaling tests passed (5focused methods, overlapping discovery, not summed). Four separately saved native cases and full mesh/diagnostic arrays are retained. The linear mathematical medium and sharp corner are not a finite-current-source/device or nonlinear material qualification.

Final source-bound regression:54completed modules,246passed,70optional native/CAD skips,zero failed/error/unverified. Independent current-working-source audit passed. Original105JavaScript+76polynomial checks, genuine Pyodide2D3D/AC/export/cancel/state-retention and actual original DOM/nativeHTTP passed; local DOM geometry is synthetic. All49production engine Python files except browser version metadata and5173protected preceding files remain byte-identical. Higher orders STILL require one pass. No new mandatory application dependency or physical/diagnostic/refinement change.

Runtime/build/test/verification commit7d7885b5bda3cc68f9cfaee438bd970fef3fac24 has11matched blobs,6existing blob guards and current-head lease,zero unrelated Portfolio/LossLab changes. Actual source-specific Pages47691113351/job146213563323 and Windows47691113394/job146213563250 passed. Windows executed the existing5constant-current,5layered,5local-error,4mesh-accounting and all5newcorner methods, including both actual native methods, without skips; original frozen native/adviser/cancel/export/state-retention preview smoke passed. DEVELOPMENT https://github.com/ChrisVer93/Portfolio/releases/tag/magnetics-7d7885b5bda3 targets exact7d7885b5bda3cc68f9cfaee438bd970fef3fac24. GitHub reports ZIP303045112bytes/digest99552365b605a6740fca9417b879fe59dd37753e0de9744d860b312224b0f69b; it was not independently downloaded locally.

Separate docs/reports/Task_S016_Corner_Singularity_Report.html explains133added/replacement executable/declaration physical lines in11files, exact full source/patches/line numbers/SHA256, polar/Cartesian/Green/error/gauge/units/boundary/source derivation, all actual models/results/failed probes/full logs/source-bound receipts and limits. See docs/CORNER_SINGULARITY.md and sample_results/corner_s016/. Reference/benchmark/test/baseline/report code is QA only. ZIP_LZMA requires Python extraction; Explorer remains unqualified. Development executables are authorised; hosted CI is not clean permitted Windows10/11offline/noPythoninstalled launch/open/save/solve/cancel/export or physical/commercial/Maxwell qualification.

NEXT: practical finite-current-source/terminal singularities and expanded-domain dependence with the application source/trialspace, p-aware/equilibrated reliability before higher-order marking; continue finite copper/returns/terminals/core, matched adviser/FEM, native nonlinear/AC and full stationary workflows. Geometric boundary-driven corner qualification does not complete the practical-source or domain milestones. Genuine FEMM/Maxwell/COMSOL/Flux/hardware, transitive redistribution/data rights and clean-Windows final qualification remain pending. Preserve all historical reports/evidence, canonical identity/version guards and unrelated portfolio/LossLab work. No parity or continuous-execution promise. Historical checkpoints follow.

# S015 / v0.9.44 — fixed-domain mesh dependence of local error capture,5December2026

Added a source-only matched-mesh comparison tool with finite geometry/cell-array/sum checks, physical source/material/interface/order/gauge matching, actual-cell-count refinement guards, exact input hashes, recomputed offline metric subsets and explicit missing-diagnostic behavior. No production physical/diagnostic/marking algorithm changed; all49engine Python files except browser version metadata and4945protected prior files remain byte-identical. Higher orders STILL require one pass. Numerical reference, source and gauge formulas remain exact S013/S014 code.

Two fresh high-contrast2000 fitted native cases at requestedh=.25m,399tet,orders2/3 passed actual source/energy/algebraic and local-reference consistency checks. Compare with exact reused S014100tet cases, not fresh coarse execution. Relative B-energy-norm errors: p2 17.3274%→7.6636%, p3 4.1439%→1.3512%. Offline50percent-metric projection subsets capture41.1887%→49.3985% and46.4676%→60.1633% of integrated truncated-reference squared error. Set capture39.2321%→42.7289% and36.7152%→52.9329%; residual42.7064%→42.7613% and43.1518%→43.7853%. Finer subsets contain36/41/30 and37/34/17cells for Set/projection/residual. These are two matched fixed-domain mesh observations, not a general reliability ordering, source-singularity/domain-expansion qualification, adaptive-refinement result or certified local error bound. Finer cell-quadrature L1 relative changes.0001811164/.0007947085; spectral tail-norm/true-error-norm sensitivities.0026233481/.0148790985. Keep spectral-only intervals separate from empirical quadrature and uncertified floating arithmetic.

Actual final source-bound regression:53completed modules,243passed,68explicit optional native/CAD skips,zero failed/error/unverified. Four new synthetic-accounting methods overlap discovery and are not FEM evidence. Actual two fresh finer-mesh native solves/integrations, unchanged original DOM/nativeHTTP, genuine Pyodide2D3D/AC/export/cancel/state-retention and105originalJS+76polynomial checks passed. Independent working-source audit passed. Initial forced-pure/inherited-environment profiles were stopped with observed exit130 after budget issues; their untouched incomplete ledgers/logs remain nonpassing evidence. Final profile uses fresh NumPy2.3.5/SciPy1.17.0 with optional native/CAD absent, not forced pure Python. Separate native environment uses NGSolve/Netgen6.2.2608. Fourteen test-written historical fixtures were restored exactly before final preservation checks.

Runtime/build/test/verification commit3a10e3923e3ad013a932e18b9d1ca3c1ac88b157 has9matched blobs,6existing blob guards and a current-head lease,zero unrelated Portfolio/LossLab changes. Actual source-specific Pages47557678722 and Windows47557678626 passed. Windows executed all5constant-current,5layered-interface,5local-error and4new mesh-accounting methods without skips, then built and passed the original frozen native/adviser/cancel/export/state-retention preview checks. DEVELOPMENT release https://github.com/ChrisVer93/Portfolio/releases/tag/magnetics-3a10e3923e3a targets exact3a10e3923e3ad013a932e18b9d1ca3c1ac88b157. GitHub reports Windows ZIP303035294bytes, SHA25654e4e1f0c004a27c04b05864e92e7b4eeb20c67dc97850f24c3f474afa48727b; binary was not independently downloaded locally. Prior-source successful CI remains separately identified in historical checkpoints.

Separate docs/reports/Task_S015_Local_Mesh_Study_Report.html gives99individually explained added/replacement executable/declaration physical lines in9files, exact full code/patches/line numbers/hashes, equations/SI units/source/interface/boundary/gauge/reference assumptions, all actual mesh/cell/reference/diagnostic/selection data and full test logs/receipts. See docs/LOCAL_MESH_STUDY.md and sample_results/local_mesh_s015/. Baseline/reference/comparison/report code is development QA, not a new application mode or mandatory runtime dependency. ZIP_LZMA: extract with Python; Explorer unqualified. Development Windows previews are authorised, with exact source-specific provenance. Hosted CI smoke does not qualify clean Windows10/11offline/noPythoninstalled launch/open/save/solve/cancel/export, physical/commercial coverage or Maxwell comparison.

NEXT: practical source-singularity and expanded-domain dependence, p-aware/equilibrated reliability qualification before higher-order marking; continue finite copper/returns/terminals/core, matched adviser/FEM, native nonlinear/AC and the full stationary programme. Preserve all historical reports/evidence, canonical identity/version guards and unrelated Portfolio/LossLab work. Genuine external FEMM/Maxwell/COMSOL/Flux/hardware, transitive redistribution/data rights and permitted clean-Windows final qualification remain pending. No parity or continuous-execution promise. Historical checkpoints follow.

# S014 / v0.9.43 — offline local-error calibration,4December2026

Added source-only finite-Fourier vector reference and same-cell diagnostic localisation comparison for the fitted S013 constant-current material-interface cube. Balanced native reference/integrand step sequences use cutoffs127/255 and quadrature24/32. Global spectral omission is separately bounded from the S013 positive energy series; per-cell/subset triangle intervals cover spectral omission only, not certified quadrature or floating arithmetic. A failed very-near-interface native point check exposed a concrete material-locator tolerance issue; final point tests assert the intended material at explicit1e-4m one-sided offsets. Element-owned cell integration does not use that global point locator.

Offline50percent metric subsets are compared with integrated truncated-reference error and an equal-count reference ranking. Selected indices stay tied to actual SI tetrahedron vertices/element IDs. Negative/undefined/misaligned metrics fail; zero metrics give no selected cells. No subset is passed to a production mesher. Global effectivity, local error capture, spectral sensitivity and numerical integration stability remain distinct. All49 production engine files except browser version metadata remain byte-identical; source/material/mesh/field/matrix/gauge/acceptance/recovery/residual/refinement algorithms are unchanged. Higher orders STILL require1pass.

Five focused tests passed in the native environment (3pure comparison methods,1actual fitted solve/local integration method,1independent native finite-series vector/material check); these overlap discovery and are not summed. Actual original DOM/native HTTP, genuine Pyodide2D3D/AC/export/cancel/state-retention and105originalJS+76polynomial checks passed. Four actual100-cell cases completed (contrasts20/2000,orders2/3). Across all12diagnostic/case comparisons, offline50percent-metric subsets selected14–19 cells and captured36.7152–46.4676percent of the integrated truncated-reference squared B error. Cell quadrature L1 relative changes at cutoff255 ranged0.000153347–0.000344084; spectral tail-norm/true-error-norm upper sensitivities0.00116026–0.00505436. These are specific numerically checked localisation observations, not certified local error bounds or refined-mesh accuracy. Final source-bound regression:52independently completed modules,270passed,37optional native/CAD skips,zero failed/error/unverified; current working-source audit passed and both new reference/comparison modules are fingerprinted. Five focused native-environment methods overlap discovery and are not added to counts. Actual source-specific Pages run47412190117 and Windows run47412190310 passed. Windows actually executed all5local-error benchmark methods (including1actual solve/integration and1independent native vector/material-point check), the earlier S012/S013 source benchmark suites and original frozen native/adviser/cancel/export/state-retention preview checks. Runtime/build/test/verification commit5dc129081ea67e80ae58400e9031be8e24d201f7 has11 matched blobs,6existing blob guards and a current-head lease,zero unrelated Portfolio/LossLab changes. DEVELOPMENT release: https://github.com/ChrisVer93/Portfolio/releases/tag/magnetics-5dc129081ea6. All4797protected prior files and49production engine files remain byte-identical. Hosted-runner smoke is not clean Windows10/11offline/noPythoninstalled, physical/commercial or Maxwell qualification.

Separate docs/reports/Task_S014_Local_Error_Calibration_Report.html explains every added/replacement executable/declaration line with exact full code, stable delivered line numbers/hashes/patches, physical/interface/boundary/source/gauge assumptions, own finite-series/tail/local-norm derivation, reproducible actual models and full logs/maps/geometry/selection/uncertainty/limits. See docs/LOCAL_ERROR_CALIBRATION.md and sample_results/local_error_s014/. Baseline snapshots/reference/calibration/report code are development QA, not mandatory runtime dependencies. ZIP_LZMA requires Python extraction; Explorer remains unqualified. Preserve canonical archive identity/version guards and unrelated Portfolio/LossLab work and all historical reports/evidence.

NEXT: practical source-singularity, mesh/domain dependence and p-aware/equilibrated reliability qualification before higher-order marking; continue finite copper/returns/terminals/core, matched adviser/FEM, native nonlinear/AC and the full stationary programme. Native point location below its tolerance and general3D curved/interface/thermal/transient/AC/physical/commercial scope are not qualified by these x-independent cube benchmarks. Genuine Maxwell/FEMM/COMSOL/Flux/hardware references, clean permitted Windows10/11offline/noPythoninstalled launch/open/save/solve/cancel/export and transitive redistribution/data rights remain pending. No parity or continuous-execution promise. Historical checkpoints follow.

# S013 / v0.9.42 — fitted material-interface known-error calibration,3December2026

Added source-only layered-current analytical reference and a fitted native HCurl benchmark for permeability ratios20/2000, interface y/L=.37 and zero impressed interface sheet. Positive Fourier transmission modes give mesh-independent global energy with an explicit positive omitted-mode bound and declared floating allowance (not directed-rounding certification). Genuine field error retains2Wexact+2Wh-4Wsource and the gauge correction; source work is independently checked against integral(J0*Ax)/2. All49 production engine files except browser version metadata remain byte-identical; no new application source, GUI mode, physical solve, material/source/mesh/matrix/gauge/acceptance/diagnostic or marking change. Higher orders STILL require1pass.

Eight actual native cases: p2/p3, requestedh.4/.25m,100/399fittedtet. At contrast20, relative B-energy errors p2 16.07945%→7.11692%, p3 3.76955%→1.23754%; at2000 p2 17.32738%→7.66360%, p3 4.14388%→1.35118%. All eight projections underestimate true error (effectivity.627–.665), while source residual norms overestimate it (13.421–22.907); no general reliability or local-error claim. Native signed/current/size/material scaling gives1/16energy and unchanged dimensionless relative error. Five focused methods passed (3pure,2native methods), overlapping discovery; eightcase plusfreshscaledcase generation passed. Actual original DOM/nativeHTTP, genuine Pyodide2D3D/AC/export/cancel/state-retention,105originalJS+76polynomial checks passed. Final source-bound regression:51 independently completed modules,267 passed,35 optional native/CAD skips,zero failed/error/unverified; independent current-source audit passed and both new analytical/benchmark modules are fingerprinted. Focused native-environment methods overlap discovery and are not summed. Actual current-source Pages run47185625105 and Windows run47185625246 succeeded. Windows actually executed all5 fitted-interface source benchmark methods (including2native methods), the prior5 S012 source benchmark methods and the original frozen native/adviser/cancel/export/state-retention preview checks. Runtime/build/test/verification commit2d6b01084e824ca5be8ebdc68428d295443f5b3f has11 matched blobs,6 existing blob guards and current-head lease,zero unrelated Portfolio/Loss Lab changes. DEVELOPMENT release: https://github.com/ChrisVer93/Portfolio/releases/tag/magnetics-2d6b01084e82. All4649 protected prior files and49 production engine files remain byte-identical. Hosted-runner smoke does not qualify clean Windows10/11 offline/noPythoninstalled, physical/commercial or Maxwell scope.

S012 CI reconciliation3December2026: sourcea794ad8077d42a17769d514cffd7a5a906179e28 passed Pages46947291913 and Windows46947291932 (all5source benchmark methods actually executed, frozen native smoke passed), docsPages46947695063 passed. DEVELOPMENT preview https://github.com/ChrisVer93/Portfolio/releases/tag/magnetics-a794ad8077d4 . Prior S012 pending observations/report remain exact historical evidence; use separate current-source S013 CI evidence.

Separate docs/reports/Task_S013_Layered_Interface_Calibration_Report.html includes exact new/modified code, every added/replacement executable/declaration line explanation, stable line numbers/hashes/patches, own reference derivation, units/source/interface/boundary/gauge/algorithm/models/rawlogs/results/limits. See docs/LAYERED_CURRENT_CALIBRATION.md and sample_results/layered_current_s013. Reference/baseline/report code is QA only. ZIP_LZMA requires Python extraction; Explorer remains unqualified. Preserve canonical archive identity/version, current GitHub commit/blob guards, prior reports/evidence and unrelated portfolio/LossLab work.

NEXT: local/interface/source-singularity/domain and p-aware/equilibrated reliability qualification before higher-order marking; finite copper/returns/terminals/core, matched adviser/FEM, native nonlinear/AC and full stationary workflows. No parity, clean-Windows10/11 offline/noPythoninstalled, Maxwell/physical/commercial or redistribution/data-rights qualification is established. No continuous-execution promise. Historical checkpoints follow.

# S012 / v0.9.41 — polynomial-current known-error calibration,2December2026

Added a source-only homogeneous constant-current cube benchmark and independent analytical energy reference. T=(0,0,J0*y) gives exactly polynomial J=(J0,0,0), so the unchanged S009/S010/S011 diagnostics receive representable local H-minus-T. Reference uses an explicit odd Fourier sum/tail plus separately declared floating allowance, independently checked by a positive double-eigenfunction sum. Physical B-energy error follows2Wexact+2Wh-4Wsource, preserving the numerical gauge correction; assembled source work is independently checked against integral(J0*Ax)/2. No application source adapter, GUI/API/executable benchmark mode, physics/mesh/material/gauge/field/matrix/acceptance/recovery/residual/marking change or mandatory dependency is added. All49production engine files except the browser version string remain byte-identical. Higher orders STILL require1pass.

Eight actual order2/3 native cases over80/206/399/648tet show known relative B-energy errors: p2 12.8648%→3.49493%, p3 2.81305%→0.550709%. S011 residual effectivity is approximately12.736–22.550 and order-dependent; seven computed S010 projections underestimate actual error, with the finep3 projection explicitly omitted at its own budget. These are calibration observations for this analytically reducible homogeneous finite-domain body-current model, NOT general reliability/device/CLLC/core/winding or commercial accuracy claims. Fresh reversed-current/material/length native scaling gives1/16energy with matching relative error. Three pure analytical and two native benchmark methods pass in the native environment. Final reference module was moved inside tracked tools and the full suite restarted to close an initial evidence-fingerprint gap. Actual original DOM/nativeHTTP and genuine Pyodide reference2D3D/AC/export/cancel/state-retention checks plus105originalJS/76polynomial checks pass. Final source-bound regression: 50 independently completed modules, 264 passed, 33 optional native/CAD skips, zero failed/error/unverified; independent working-source audit passed and analytical reference fingerprint verified. Five native-environment benchmark methods overlap discovery and are not summed. Source/build/test commit a794ad8077d42a17769d514cffd7a5a906179e28 was published with 11 matched blobs, 6 existing blob guards and current-head lease, zero unrelated portfolio/Loss Lab changes. New Pages/Windows runs have not appeared; current deployment and new development executable remain PENDING. Prior Pages run46724733760 and Windows run46723615440 succeeded for earlier S011 commits only. No clean Windows10/11 offline/no-Python-installed or commercial/Maxwell qualification is claimed. All4507 protected prior files and49 production engine files remain byte-identical. Follow up new-source CI before calling a new executable available.

Separate docs/reports/Task_S012_Known_Error_Calibration_Report.html explains173added/replacement executable/declaration lines across11files with complete code/patch/hash/equation/unit/source/boundary/gauge/model/result/rawlog/limit disclosure. See docs/CONSTANT_CURRENT_CALIBRATION.md and sample_results/constant_current_s012/. Reference snapshots are data only, not runtime code. Source ZIP_LZMA requires Python extraction; Explorer remains unqualified. Development Windows previews are authorised; clean-Windows10/11 offline/noPythoninstalled, genuine external Maxwell/physical/commercial and redistribution/data-rights qualification remain pending. Preserve canonical identity/version, current GitHub commit/blob guards, historical evidence and unrelated portfolio/LossLab work.

NEXT: compatible material/interface/source-oscillation and local/domain calibration, p-aware weighting/reliability/equilibration before higher-order marking, plus finite copper/returns/terminals/core, matched adviser/FEM, native nonlinear/AC and full stationary workflows. No parity or continuous-execution claim. Historical checkpoints follow.

# S011 / v0.9.40 — bounded source-aware curl / face residual,1December2026

Native higher-order3D now adds a separate H-minus-T volume curl plus internal tangential-face-jump metric, including the original gauge term. Exact local VectorL2 reconstruction, explicit cell diameters and symmetric face weighting retain material/source jumps. Volume quadrature8/10 and facet BONUS8/10 are separately recorded. New full per-cell arrays remain in JSON; Studies and compact offline summaries show actual method/status/budget/ratio and limits. Separate45000vectorDOF diagnostic cap omits only this metric before extra field/integration allocation; original solve/interpolation/projection/cell/240second worker budgets remain. No new dependency, physical source/field/material/gauge/matrix/acceptance change; S009/S010 values and old history retained. Higher orders STILL require1pass; no new marking/stopping, error bound or equilibration.

Three new real native methods pass: independent exact curl/geometry and gauge checks, fitted source-jump cancellation/normal-H trace, and actual full-result preservation under a residual-only cap with zero-current undefined normalization. Separate analytical curl-plus-gauge cancellation verifies the sign for both orders. Six actual isolated full-matrix application cases include computed air/core metrics and natural residual-only capacity limits; an actual fixed-field omitted-T comparison distinguishes impressed sheets from numerical jumps. Fresh old/new complete native2D/3D0/2/3 bytes are exact except elapsed time and the new residual, including every S009/S010 value/warning. Six prior recovery/projection native methods pass separately; actual DOM/nativeHTTP/standalone solvedHTML/CLI,105originalJS+76polynomial and genuine Pyodide reference2D3D/AC/export/cancel/state-retention checks pass. Final source-bound regression:49independently completed modules,261passed,31optional native/CAD skips,zero failed/error/unverified; independent current-source audit passed. Separate native/DOM/CLI counts overlap discovery and are not summed. Actual source-specific Pages run46723615436 and Windows run46723615440 passed. Exact frozen Windows order3 executes computed source-aware residual, H-minus-T/no-marking metadata and full volume/facet arrays; original native adviser/cancel/export/invalid-pass/state-retention checks remain. Hosted-runner smoke is not clean Windows10/11 offline/noPythoninstalled qualification. Runtime commit95b58d60e43e363a04bc5ee7aff67be13435bb22 has13matched runtime/build/test blobs,11existing blob guards and current-head lease,zero unrelated portfolio/LossLab changes. Release: https://github.com/ChrisVer93/Portfolio/releases/tag/magnetics-95b58d60e43e. All4349protected prior files remain byte-identical.

The six application ratios are uncalibrated residual metrics, NOT percentages of actual field error. No true-field-error calibration/reliability constant is claimed for this new metric; S010's nonpolynomial manufactured loading is not silently represented as an exact polynomial source. Separate docs/reports/Task_S011_Source_Residual_Report.html explains223added/replacement executable/declaration lines across17files, complete exact code/patch/hash/units/source/boundary/gauge/algorithm/models/rawlogs/limits. See docs/SOURCE_AWARE_RESIDUAL.md and sample_results/source_residual_s011/. Source ZIP_LZMA requires Python extraction; Explorer remains unqualified. Development Windows previews are authorised; clean-Windows10/11 offline/noPythoninstalled, genuine external Maxwell/physical/commercial and redistribution/data-rights qualification remain pending. Preserve canonical identity/version, GitHub commit/blob guards, historical evidence and unrelated portfolio/LossLab work.

NEXT: compatible known-error/source-oscillation/interface/domain calibration and reliability/equilibration before higher-order marking, plus finite copper/returns/terminals/core, matched adviser/FEM, native nonlinear/AC and full stationary workflows. No parity or continuous-execution claim. Historical checkpoints follow.

# S010 / v0.9.39 — bounded weighted HCurl recovery projection,30November2026

Higher-order native3D diagnostics now retain S009 Set interpolation and add an independently bounded weighted mass projection in the same HCurl2/3 space. Mass/load/mismatch share explicit quadrature6/8; actual mass residual and Pythagorean identity are checked. New per-cell arrays remain in JSON, with separate compact offline and Studies summaries. Projection-only cap12000TOTALDOFs is checked before matrix/factor allocation; original interpolation45000, physical-solve/cell/240second budgets remain. Higher orders STILL require1pass; used_for_refinement=false, calibrated_error_bound=false, equilibrated=false. No source/field/material/gauge/matrix/old-history changes or new mandatory dependency.

Eight actual analytical manufactured-curl solves (homogeneous and fittedmu_r2000 contrast,94/343tet,orders2/3) show true B-energy error reduction with size/order but projection effectivity0.650868–0.823723: ALL EIGHT UNDERESTIMATE the known error. Keep this limitation; smaller best-fit mismatch is not improved physical B or an error bound. Three production full-matrix application cases include computed air/core projections and a natural17888DOF projection-only omission retaining solved fields and S009 recovery. Fresh old/new whole-result2D3D0/2/3 bytes are exact except elapsed time and the new nested projection, including every existing S009 diagnostic/warning. Three new real native methods and three old S009 methods pass separately; actual DOM/nativeHTTP/standalone solvedHTML,105originalJS+76polynomial and genuine Pyodide reference2D3D/AC/export/cancel/state-retention checks pass. Final source-bound regression:48independently completed modules,261passed,28optional native/CAD skips,zero failed/error/unverified; independent current-source audit passed. Separate native and DOM counts overlap discovery and are not summed. Actual source-specific Pages run46493408359 and Windows run46493408305 passed. Frozen Windows native order3 executes computed weighted projection with full mesh-aligned arrays, non-equilibrated scope and independently checked mass residual, retaining prior native adviser/cancel/export/invalid-pass/state-retention checks. Hosted-runner smoke is not clean Windows10/11 offline/noPythoninstalled qualification. Runtime commit2ce21d85ae4625b168123d2b527629dfc9278cdc has13matching runtime/build/test blobs,11existing blob guards and current-head lease,zero unrelated portfolio/LossLab changes. Release: https://github.com/ChrisVer93/Portfolio/releases/tag/magnetics-2ce21d85ae46. All4203protected prior files remain byte-identical.

Separate docs/reports/Task_S010_Weighted_Projection_Report.html explains214added/replacement executable/declaration lines across17files with full exact code/patch/hash/equations/units/boundary/source/algorithm/model/result/log evidence. See docs/WEIGHTED_RECOVERY_PROJECTION.md and sample_results/projection_s010/. Source ZIP_LZMA requires Python extraction; Explorer remains unqualified. Native environments/QA dependencies are not bundled. Development Windows previews are authorised; final permitted clean-Windows10/11 offline/noPythoninstalled, external Maxwell, full physical/commercial and redistribution/data-rights qualification remain pending. Preserve canonical identity/version and GitHub commit/blob guards and unrelated portfolio/LossLab work.

NEXT: source/interface-aware residual or equilibrated estimates, mesh/domain and practical-sheet calibration before higher-order marking; continue finite copper/returns/terminals/core, matched adviser/FEM, native nonlinear/AC and full stationary workflows. No parity or continuous-execution claim. Historical checkpoints follow.

# S009 / v0.9.38 — bounded matching-order recovery,29November2026

Higher-order native3D results now compare an additional compatible HCurl order2/3 recovery against order0 at matched explicit quadrature. Exported JSON includes complete per-cell weighted mismatch integrals, actual method/order/DOFs and computed or recovery-only budget status. Studies and offline summaries show the diagnostic. Original field/source/material/mesh/matrix/physical checks and old indicator/history remain unchanged. Higher orders STILL require1pass; used_for_refinement=false and calibrated_error_bound=false. Default order0 and planar results are unchanged.

Actual compatible manufactured fields reproduce to roundoff, but the real linear core/coupled-source example has a LARGER matched ratio2.8129 than order0 1.9987. Retain that result: Set interpolation is not energy-optimal and neither ratio is a certified physical error bound. The1998-tet case requests54,424 recoveryDOFs and correctly omits extra recovery above45,000 while retaining the valid25,990-free-DOF solved field/matrix/polynomial. Six actual production cases, three native test methods, old/new whole-result comparisons in2D/3D0/2/3, genuine DOM/native HTTP Studies and standalone HTML checks pass. Final source-bound regression:47independently completed modules,261passed,25optional native/CAD skips,zero failed/error/unverified; independent current-source audit passed. Three new native methods and six production cases passed separately; overlapping counts are not summed. Runtime GitHub commit6bc54a1537acbcccacc97facd7cfe2c4c2adb77a:13matched runtime/build/test blobs,11existing blob guards and current-head lease,zero unrelated portfolio/LossLab changes. Actual source-specific Pages run46299208216 and Windows run46299208215 passed. The frozen Windows preview executes actual order3 recovery, verifies computed matching-order metadata and full cell arrays with no refinement use, and retains original adviser/cancel/export/invalid-pass/state-retention checks. Hosted-runner smoke is not clean Windows10/11 offline/no-Python-installed qualification. Release: https://github.com/ChrisVer93/Portfolio/releases/tag/magnetics-6bc54a1537ac. Separate S009 report explains208added/replacement executable/declaration lines across17files with exact source/patch/hash/equations/models/rawlogs. All4051protected prior files remain byte-identical; unrelated portfolio/LossLab work is preserved.

See docs/NATIVE_RECOVERY_DIAGNOSTICS.md, sample_results/native_recovery_s009/ and docs/reports/Task_S009_Native_Recovery_Report.html for exact code/every added executable-line explanation, hashes/patches/equations/units/source/boundary/gauge assumptions, real models and complete logs/limits. Higher-order B/H polynomials remain the S008 representation; peaks/regions/slices/ordinaryCSVVTK are still centroid-sampled. Additional recovery is never substituted for physical fields. Source ZIP_LZMA requires Python extraction; Explorer remains unqualified. Development Windows previews are authorised; final clean-Windows10/11 offline/noPythoninstalled, physical/Maxwell/commercial and redistribution/data-rights qualification remain pending. Preserve canonical identity/version and GitHub commit/blob guards and unrelated portfolio/LossLab work.

NEXT: estimator/source/interface/mesh/domain calibration and suitable compatible recovery/residual/equilibrated methods before higher-order adaptation; finite copper/return/terminals/core, matched adviser/FEM, native nonlinear/AC/fullstationary workflows. No commercial parity or continuous execution claim. Historical checkpoints follow.

# S008 / v0.9.37 — portable native cell fields,28November2026

Native higher-order3D JSON and the original volume/offline HTML viewer now retain checked per-cell vector polynomials. Native direct probes identify their actual one-sided cell and local coordinates, including the observed near-vertex native point-location tolerance. No cross-cell averaging or physical formulation/source/material change. Default0 and planar native results remain exact; higher orders2/3 remain single-pass. Peak/region summaries, original slice views and ordinary CSV/VTK remain centroid samples. No curved-cell, higher-order adaptation or physical/Maxwell accuracy qualification is added.

Four fresh isolated native cases,19440 additional cell checks and108 independent direct native probes passed; the actual JavaScript decoder matches all108 vectors with explicit trace handling at five near-interface points. An initially failed geometric-first-cell probe comparison exposed a genuine trace-selection ambiguity and is retained with exact source/logs; new trace metadata resolves reproducibility without altering native probe vectors or loosening solver guards. Pure all-monomial/permuted-cell and76 analytic JavaScript checks, native field/matrix tests, default2D3D whole-result equivalence and actual DOM/native HTTP saved-JSON checks passed. These are same-solution representation checks, not external physical validation. Final source-bound regression:46independently completed modules,261passed,22optional skips,zero failed/error/unverified. Independent current-source audit passed. Runtime GitHub commit1f2199f4d5942273320f9289a15ff09a9f46f86e:14matched runtime/build/test blobs,11existing blob guards and current-head lease,zero unrelated portfolio/LossLab changes. Separate native/DOM/JavaScript counts overlap and are not summed. Actual source-specific Pages run46179843379 and Windows run46179843350 passed. The exact frozen Windows preview completes native order3, requires the full checked polynomial payload and retains original invalid-pass/state-retention/adviser/cancel/export checks. This hosted-runner smoke is not permitted clean Windows10/11 offline/no-Python-installed qualification. Release: https://github.com/ChrisVer93/Portfolio/releases/tag/magnetics-1f2199f4d594. The separate S008 report explains306added/replacement executable/declaration lines across20files/snapshots, including2retained preliminary sources, with exact code/patch/hash/equation/log evidence. All3892protected prior files remain byte-identical. Source/runtime publication preserves unrelated portfolio and LossLab work.

See docs/NATIVE_CELL_FIELDS.md, sample_results/cell_polynomial_s008/ and docs/reports/Task_S008_Native_Cell_Field_Report.html for complete equations/units/source/boundary/gauge assumptions, exact every-line code/patch/hash explanations, real models/vectors/logs and limitations. Native environments and QA dependencies are not bundled into the source ZIP. Development Windows previews are allowed; final permitted clean-Windows10/11 offline/noPythoninstalled and physical/commercial/data-rights qualification remain pending. Keep canonical and GitHub commit/blob guards and unrelated portfolio/LossLab work intact. Source ZIP_LZMA extraction requires Python; Explorer remains unqualified.

NEXT: broader source/mesh/domain/observable verification, high-order recovery/refinement before permitting multiple passes, representation coverage beyond the volume viewer, resolved finite copper/returns/terminals/core, matched adviser/FEM, native nonlinear/AC/fullCLLC. Do not infer commercial parity or continuous execution. Historical checkpoints follow.

# Magnetics Studio0.9.36 — native-order development preview

Actual final source profile:45 independently audited modules,259 Python passed,21 optional native checks skipped,zero failed/error/unverified; independent final-source audit passed. New native focused methods2pass; existing native regression5pass1core-CADskip; final DOM/native HTTP order3, source CLI, exact old/default2D3D comparison,105originalJavaScript and genuine WebAssembly checks pass. Two packaging metadata tests pass. Separate counts overlap discovery and are not summed. Runtime GitHub commits e0654ad2eea74afae048e76ffa4be2af6480997d and 4f0e7afe26de0f88c0e51e31e97648b608d50fa1:13unique matched runtime/build/test blobs, sequential current-head/blob guards,zero unrelated changes.

Actual source-specific Pages run46055946284(attempt2) and frozen Windows run46055946298 passed. The first Windows run correctly blocked release on missing frozen OCCT metadata lookup; exact DLL collection and bundle-relative RECORD fixed it without changing native physics or guards. The Pages first attempt passed browser checks but hit transient deploy artifact visibility and passed on rerun. Windows executes actual native order3, invalid two-pass rejection and accepted field/job retention alongside adviser/cancel/export. This is hosted-runner preview smoke evidence, not permitted clean Windows10/11 offline/no-Python-installed or full physical release qualification. Release: https://github.com/ChrisVer93/Portfolio/releases/tag/magnetics-4f0e7afe26de. Exact source/every added executable line, hashes, equations and full actual logs: S007 report (265lines17files);3551prior files preserved byte-identically.

S007 adds bounded native3D HCurl order0/2/3 selection in Analysis and CLI. Higher orders require a single mesh pass. Direct probes/energy use the actual higher-order field; plots and ordinary exports remain explicitly labeled centroid samples. Illustrated probe disagreement improves but remains unqualified. See [usage and limits](docs/NATIVE_HIGHER_ORDER.md) and [exhaustive technical report](docs/reports/Task_S007_Native_Order_Report.html). Final physical/commercial and clean-Windows10/11 offline qualification remain pending.

# Magnetics Studio v0.9.35 — development preview

The separate S004 report explains all220added/replacement executable/declaration lines across17files. All3402protected prior files, including83prior report HTML/evidence files, remain byte-identical; original PDE/material/source/sparse kernels are unchanged.

Verified publication: Pages45465471831/job138699124831 and Windows45465471823/job138699125137 both SUCCESS on runtime commit93ba15717c15802bf80249b6aa948545d41d2ff3. Actual native Chromium interval-study/download and exact frozen interval-study/adviser/cancel/export checks passed. Windows DEVELOPMENT ZIP: https://github.com/ChrisVer93/Portfolio/releases/download/magnetics-93ba15717c15/MagneticsStudio-Windows-x64.zip (268049991bytes; SHA2561932a27d977e053b3db918717ebb164d92fa688882848e1c747908a273733a57). Final clean-Windows and physical/commercial qualification remain pending.

Actual final qualification:43independently audited modules,256Python passed,20optional native FEM/CAD checks skipped,zero failed/error/unverified. Three new focused methods also passed separately in pure Python (counts overlap discovery); all105existingJavaScript checks and genuine WebAssembly interval-study/field-retention checks passed. Source CLI independently reproduced all4spatial project/mesh hashes and full measurement records. Both tested ordinary2D/3D fixture result bytes match v0.9.34 exactly after excluding both elapsed timings. Runtime GitHub commit93ba15717c15802bf80249b6aa948545d41d2ff3:14exact matched blobs,13existing guards,zero unrelated changes.

S004 adds **Every fitted interval** mesh refinement to Inductance studies, including narrow physical core/winding/gap intervals. The ordinary mesh path is preserved and both tested2D/3D fixture fields remain exact; old API requests preserve target-mode behavior. Actual coarse3D results remain strongly mesh-sensitive and unsuitable for design qualification. See [usage and numerical limits](docs/INTERVAL_REFINEMENT.md) and the separate [full-code/per-line report](docs/reports/Task_S004_Interval_Refinement_Report.html). Online reference preview and source-specific Windows DEVELOPMENT builds continue through guarded GitHub CI. Final physical/commercial and clean-Windows10/11 qualification remain pending.

Earlier release notes follow.

# Current checkpoint — v0.9.34 / S003, 23 November2026

Verified publication: Pages run45250963615/job137960156201 and Windows run45250963995/job137960156169 both passed on runtime commitb20c4a9c22b5ac45ad0548f6ae62182f29900f66. Actual native Chromium study/download and frozen study/adviser/cancel/export checks passed. Windows DEVELOPMENT ZIP: https://github.com/ChrisVer93/Portfolio/releases/download/magnetics-b20c4a9c22b5/MagneticsStudio-Windows-x64.zip (268049013bytes; sha256:fe30a44cc9b64116f1af57902eca7e37715a6c1862cf3645eeb84e1858a80773). Report explains all249added/replacement executable/declaration lines across16files;3194prior files remain byte-identical. Final clean-Windows and physical/commercial qualification remain pending.

Actual final regression:42independently audited modules,253Python passed,20optional native checks skipped,zero failed/error/unverified. Three new focused methods also passed separately in pure Python (overlap discovery). All105existingJavaScript checks and real WebAssembly study/field-retention tests passed. The actual source CLI reproduced all6spatial study project/mesh hashes and full measurement records exactly. Tested runtime commitb20c4a9c22b5ac45ad0548f6ae62182f29900f66 uses15exactly matched GitHub blobs with11existing-file guards and zero unrelated changes.

Inductance now offers a genuine reference linear2D/3D mesh/air study for the explicitly selected input/shorted electrical ports. Every point solves the complete original field/matrix. Rigid source translation expands only exterior air; material/turn/polarity/section order remain fixed and planar depth is unchanged. Integer factors retain nominal physical mesh spacing for air comparisons. Exact generated projects, project/mesh hashes, actual cell counts, matrices and separate sensitivity axes are exported. Identical adjacent fitted meshes are flagged and excluded from refinement evidence. Original project, accepted field and existing workflows are retained. CLI tools/study_ports.py and shared desktop/browser job action use actual fitted preflight budgets and original cancellation.

Actual six-point3D study at air2 changes short input99.587301to133.840929µH on5280to16224tetrahedra (25.593% normalized mesh change). At mesh3, air expansion changes131.482603to133.840929µH (1.762%). Planar h1/h2,a1 are identical286triangle meshes; h3 gives127.910504µH versus119.418337µH coarse (6.639%). These coarse models are NOT converged or design-qualified. Empirical changes are not error bounds; exterior mesh topology also changes during air expansion. No source/p/physical/external accuracy or new PDE/mesh kernel is claimed.

Final source-bound regression/actual CI evidence is in sample_results/port_study/ and docs/reports/Task_S003_Port_Convergence_Report.html; usage/model/units/resources/limits in docs/PORT_STUDY.md. The earlier local profile predates the identical-fitted-mesh guard and is retained as different-source/unqualified evidence. Only the fresh final profile is credited. Separate focused and pure-Python methods overlap discovery; original105JavaScript checks and real WebAssembly study/field retention checks pass. Native Chromium and exact frozen Windows study/adviser/cancel/export CI outcomes, guarded source commits and development-download digests are recorded in publication.json and the report.

Fixed online reference preview remains https://chrisver93.github.io/Portfolio/tools/magnetics-studio/ . Latest user permits development executables and per-increment GitHub sync+CI with current guards, preserving unrelated portfolio/Loss Lab work. Native adviser/CAD/NGSolve remain desktop-only; legacy core-only CadQuery2.6.1 guard is not relaxed. Clean permitted Windows10/11 offline/noPythoninstalled launch/open/save/solve/cancel/export, full feature/physical/commercial qualification and redistribution audit remain pending. SourceZIP remains ZIP_LZMA; use Python standard-library extraction; Explorer extraction remains unqualified.

NEXT: source/p/order/domain/local-field accuracy and larger crossed studies at adequate resolution, actual joined finite winding/return/core, matched adviser/FEM model conventions, native nonlinear/AC and full CLLC. No Maxwell/hardware parity or continuous execution is promised. Always resolve latest canonical/GitHub metadata and retain identity/version/commit/blob guards. Earlier entries are historical.

# Current checkpoint — v0.9.33 / S002, 22 November 2026

Verified publication: Pages run45058050128 on workflow-fix commit0c7a4f9e4692fd09f22849801b695a6a3c7cd9b4 passed actual Wasm/Chromium controls and deployment. Windows run45057624001 on runtime commit968699f880731bf98502efdc3de48defd7ece12c passed exact frozen API/adviser/cancel/export/new reduction checks and published https://github.com/ChrisVer93/Portfolio/releases/download/magnetics-968699f88073/MagneticsStudio-Windows-x64.zip (268037695bytes, SHA256b3e0169218464ad0c7807e11f8f13d091e894a392b1d181f50166671aafb76c2). Earlier Pages attempts passed all application tests but failed absent/duplicate artifact lookup. Unique run/attempt artifact naming, read-only Actions access and bounded metadata checks corrected publication. Full failure logs remain. The S002 report explains all265added/replacement executable/declaration lines across15files and verifies3073prior files unchanged.

Linear 2D/3D matrix results now offer explicit input and simultaneous-shorted-winding selection in Inductance. Canonical electrical IDs define independent ports; equal display names do not connect sources. The shared standard-library reduction retains all short-to-short mutual terms, computes cancellation currents, checks normalized reciprocity/positive energy/independence, and exports the exact supplied matrix/digest, source project and solver metadata. Field/job/source data are retained. Nonlinear/AC results without a real static matrix have no control; dependent ideal modes are rejected without invented pseudoinverses.

The 338-triangle planar test gives open1216.731151958µH / both-short119.418354605µH. The 2940-tetrahedron spatial ideal-sheet test gives open168.095713276µH / both-short131.482603490µH. Independent prescribed-current field re-solves cancel shorted linkage and agree with predicted energy within4.55e-11 relative. These are same-model linear consistency checks, not mesh/domain or physical accuracy, finite-copper qualification or Maxwell validation. Open-input self and cancelled coupling are explicitly not a unique magnetising/leakage T-network split. No PDE, material, source, mesh or sparse kernel changed.

Actual final source profile:41 independently audited modules,250Python passed,20optional native checks skipped,zero failed/error/unverified. Four new methods also pass separately in pure Python; counts overlap discovery. All105existingJSchecks and genuine WebAssembly/DOM integration pass. Real protected HTTP characterization leaves accepted job/field state intact. Complete results and per-line source report: docs/PORT_REDUCTION.md, sample_results/port_reduction/ and docs/reports/Task_S002_Multiwinding_Shorts_Report.html.

Tested runtime source is GitHub commit968699f880731bf98502efdc3de48defd7ece12c in ChrisVer93/Portfolio; fixed online URL remains https://chrisver93.github.io/Portfolio/tools/magnetics-studio/ . CI publication outcomes and exact Windows development-preview URL/hash are recorded in sample_results/port_reduction/publication.json and the separate report. No clean permitted Windows10/11 offline/no-Python-installed qualification is inferred from Server-runner smoke. The latest user authorised development-preview executables; the old final-only restriction is superseded for previews. Final physical/commercial/parity and clean-host release qualification remain pending.

NEXT PHYSICS: independent source/mesh/p/domain/observable accuracy, joined finite winding/return/core coupling, matched adviser-candidate FEM and model conventions, native nonlinear/AC and full CLLC. Genuine independent Maxwell/hardware evidence and complete redistribution/data-rights audit remain open. Preserve original workflow and historical reports/evidence. Resolve latest canonical metadata and GitHub commit/blob guards before every accepted update. Do not promise continuous execution between scheduled runs.

Earlier entries are historical.

# Current checkpoint — v0.9.32 / R002, 22 November 2026

User explicitly authorised building a development executable now and deploying Magnetics Studio in GitHub alongside Loss Lab. This supersedes the earlier no-executable-before-final timing restriction for development previews; final feature completion, physical/commercial parity and clean-Windows release qualification remain pending.

LIVE: https://chrisver93.github.io/Portfolio/tools/magnetics-studio/ . The original interface and exact standard-library reference Python now run in a Pyodide 0.27.7 worker. Genuine reference 2D/3D fields, dedicated linear 2D AC, original builder/B-H/MAS workflows and original field exports are retained. Native adviser/CAD/NGSolve do not run in this browser preview and are explicitly unavailable. Browser initial mesh budget is 24000 cells and actual worker time budget240s. True worker termination/cancellation retains accepted prior field/export data. Original kernels/electrical/material/layer semantics are unchanged.

WINDOWS: https://github.com/ChrisVer93/Portfolio/releases/tag/magnetics-a1a4b5ec3441 . Source commit a1a4b5ec34417b5d4bdebb6bb94a1e15152f5454. Actual Windows Server2025 runner built the one-folder frozen application and passed bundled originalHTML, projectJSON roundtrip, nonzero reference solve, genuine frozen-to-frozen OpenMagnetics adviser (2passing candidates), actual native cancellation, prior field retention and JSON/CSV/VTK/HTML exports. Python was absent from the child PATH; it remains installed on the build host. Proxy variables pointed at a closed loopback port, with loopback HTTP allowed; no OS-wide offline/clean-host claim. Package268026780bytes; SHA256425c85e1b0ea4f39e7058036885e6bbcaaafd0ed6682ffe0c6551a5cf02d448b. Exact upstream notices/metadata collected. New geometry-CAD/NGSolve metadata are enabled, not new Windows numerical qualification. Legacy core-only bridge remains disabled because its existing CadQuery2.6.1 guard is not relaxed for the shared2.7.0 bundle.

Actual final source profile:40independently audited modules,246Python passed,20optional nativeFEM/CAD skips,zero failures/errors/unverified. Four new real adapter tests and five retained actual native-adviser CLI/HTTP methods pass; these overlap discovery. All105existingJSchecks and five pure-PythonDCmethods pass. Actual WebAssembly/DOM checks run original nonzero2D/3D/AC fields, allfieldexports, unavailable-native preflight, worker cancellation and accepted-field retention. Native Chromium151 / Playwright1.62.1 passes original solve controls, real project download/input import, field download and capability state. Live deployed 2D UI separately displayed Bpeak0.29131T, energy0.0056343J,1860triangles/992nodes. These are actual rounded observations, not new physical convergence/Maxwell evidence.

An initial native Chromium fixture checked capability state before its asynchronous reply, blocked publication, and was corrected to await the genuine state. An earlier local profile became source_changed during final UI/report-resource test improvements and is retained as unqualified evidence. Final qualification uses only fresh complete source-bound receipts; no failed/incomplete counts are credited.

See docs/ONLINE_AND_DESKTOP.md, deployment/, sample_results/release_preview/ and docs/reports/Task_R002_Online_Windows_Preview_Report.html for exact source/per-line explanations, CI output, resource/model assumptions, real tests and limits. Existing reports/evidence are preserved. The full Windows ZIP is in the source-specific GitHub prerelease; it is not duplicated into this source archive. Source ZIP_LZMA extraction continues to require documented Python extraction; Explorer remains unqualified for that source ZIP. The Windows build uses a separate ordinary ZIP and complete folder.

FUTURE PUBLICATION: sync each accepted runtime/build/test increment to ChrisVer93/Portfolio/magnetics_studio with current GitHub commit/blob guards. Existing Pages workflow gates publication on real Wasm/DOM and Chromium checks; Windows workflow builds/tests relevant changes and publishes passing main builds as source-commit-specific development prereleases. Fixed online URL stays the same. Preserve unrelated Loss Lab/portfolio work and existing canonical Library identity/version guards. No promise of continuous execution between scheduled runs.

NEXT PHYSICS: independent source/p/order/domain and observable accuracy; actual joined winding/return/core coupling; broader adviser/insulation/manufacturing constraints and matched candidate FEM; native nonlinear/AC and full CLLC. Genuine Maxwell/hardware references, complete redistribution/data-rights audit and final clean permitted Windows10/11 offline checks without Python installed remain pending.

Earlier entries are historical.

# Current checkpoint — v0.9.31 / D001, 21 November 2026

The separate **Design transformer** button beside Builder and source CLI now generate actual two-winding catalogue transformer candidates from primary Lm/optional leakage/turns-ratio bands, both winding voltage/current waveforms at 1–4 operating corners, and explicit B/loss/temperature/core-envelope limits. The pinned full OpenMagnetics adviser uses its installed core/material/bobbin/wire catalogue; no duplicate database is introduced. Studio re-simulates every candidate and separately checks actual turns, nominal fit, both Lm evaluations, primary/secondary leakage referral, all declared per-corner limits and actual core dimensions. Rejected candidates and missing-model errors remain explicit.

The illustrative 50 W sinusoidal 100 kHz / 25 °C case produces two passing RM 6-R / material 97 28:14 component candidates. Lowest-loss direct Lm=193.426981853µH, primary leakage=0.639741510µH, estimated peak B=0.133092900T, estimated total loss=0.947996172W and model maximum temperature=93.653537°C. A third candidate fails leakage/temperature. Adding a hotter second corner rejects all three returned candidates. Changing targets to 400 µH / 3:1 generates different 60:20 / 65:22 windings but all fail the unchanged 100 °C gate. These are bounded searches, not global feasibility/optimality proofs or physical validation.

Actual final verification: 39 independently audited source modules; 245 Python cases passed, 17 optional native FEM/MVB/CAD cases skipped, zero failure/error/unverified. Five focused helper/nativeCLI/HTTP methods pass (overlap discovery), all 105 unchanged JS checks and five pure-Python DC methods pass. Real DOM+rastercanvas+protectedHTTP/native-worker integration passes form/SI mapping, exact requirements/result/MAS downloads, actual cancellation, no-match/rejected-input/stale labels, escaped names and original nonzero FEM field retention. DOM geometry/file delivery are synthetic; no fresh native-browser layout,OSchooser,Windows,commercial or hardware execution is claimed.

Complete models, exact source/per-line explanations, actual logs/receipts and qualification limits: docs/TRANSFORMER_DESIGNER.md, sample_results/transformer_designer/ and docs/reports/Task_D001_Transformer_Designer_Report.html. The core/material/bobbin/wire counts in this installed catalogue are 2107 / 1073 / 525 / 4340; searched subset is standard concentric ferrite, no stock check. Component estimates, functional/P2/OVC-II insulation screening, default thermal assumptions and nominal fit do not qualify safety, manufacturing, user-specific cooling or full-transformer envelope. Candidate MAS remains separate from original project/FEM; no automatic overwrite or matched conversion.

NEXT: broaden adviser/input/search constraints and qualify source-bound generated-candidate conversion, measured geometry/electrical equivalence and actual matched FEM. Continue independent source/p/domain/observable accuracy, joined finite winding/return/core, native nonlinear/AC and full CLLC. Full stationary commercial parity, genuine Maxwell/hardware references, redistribution audit and final clean-Windows qualification remain open. No application executable, installer, frozen bundle or packaging-test executable generated. ZIP_LZMA uses documented Python extraction; Explorer compatibility remains unqualified.

Canonical identity remains libfile_1985842cb14c8191837882ec40817011. Baseline resolved version 43, magnetics_studio_v0_9_30.zip, SHA256 a7d13bc9b3bb1fd807e4bfc2e5cf5fa56b9b14e44c6f1993c96ac2321a457720, 54,201,012 bytes, 2658 entries. Always resolve latest metadata and retain guarded writeback. Desktop plan/roadmap resolved at versions 3 / 5, still B001; no unnecessary duplicate or speculative overwrite.

Earlier entries are historical.

# Current checkpoint — v0.9.30 / P002E10, 21 November 2026

A separate source CLI now controls fixed-source native h refinement using every selected signed pickup flux, explicit relative/absolute tolerances and a consecutive accepted-interval streak. Original residual/energy refinement, all preceding numerical kernels and the original browser-builder workflow remain unchanged. Full accepted meshes, fields, source proofs, per-pickup decisions and resource stops are retained. Existing flux measurement accepts the new final-accepted-frame result format.

Actual strict, deliberately loose and DOF-budget runs passed. The 0.1% case reaches four accepted passes without meeting stability; its remote smooth/current-matched difference is -25.5222%. The deliberately loose 20% case meets two stable intervals after three solves, while its remote physical-reference difference remains -27.2594%. These are empirical stopping semantics, not certified accuracy or commercial parity. The actual 16-angle budget case retains its third matched mesh/field and never credits the rejected candidate as an interval.

Verification: 38 independently audited modules; 240 Python cases passed, 17 optional skipped, zero failed/error/unverified. The separate final native-focused profile passed eight methods (three new helpers, three new native methods and two prior native surface-flux regressions). Five pure-Python DC cases and all 105 existing JavaScript checks passed. Actual source CLI output matches the independently executed benchmark native fields, accepted mesh and complete pickup/stability history exactly.

See docs/FLUX_ADAPTIVE.md, sample_results/flux_adaptive/ and docs/reports/Task_P002E10_Flux_Control_Report.html for the complete physical model, actual measurements, code and per-line explanations.

NEXT: independent source/p/domain convergence and defensible accuracy estimates, then actual joined winding/return/core association and native nonlinear/AC. Requirements-driven adviser/design synthesis for Lm and leakage targets remains needed; current Studio is a forward investigation tool. Full CLLC, commercial/hardware validation and final clean-Windows qualification remain open. No application executable, installer or frozen bundle generated.

Earlier entries are historical.

# Current checkpoint — v0.9.29 / P002E9, 20 November 2026

Optional native finite-loop postprocessing and a separate source CLI now measure signed magnetic flux through oriented triangular pickup surfaces. Each surface is clipped against the actual tetrahedra, completely area-checked and integrated from genuine native polynomial fields. Interior mesh-face traces count one physical area. Pickup flux is not automatically winding linkage or transformer magnetising/leakage inductance. No solver/source/material equation or original browser-builder workflow changed.

Seven actual native h/p/source/domain cases demonstrate why quantity-of-interest checks are needed: the finer 16-angle-source / 260 mm-domain case has signed smooth/current-matched flux differences +1.5744% centrally and -7.3215% at a remote pickup. Coarse h/p comparisons remain nonmonotonic. No calibrated error bound or new observable-driven stopping controller is claimed.

Verification: 37 independently audited modules; 237 reference-profile Python cases passed, 14 optional skipped, zero failed/error/unverified. A separate pinned native run passed 8 focused methods (4 helpers, 2 new native methods and 2 prior native regressions). Five pure-Python DC methods and all 105 existing JavaScript checks passed. The actual order-2 CLI export matches independently computed benchmark fields, energy and flux exactly.

Verification results, all exact code/per-line explanations and actual logs are in docs/reports/Task_P002E9_Surface_Flux_Report.html. See docs/LOOP_SURFACE_FLUX.md and sample_results/surface_flux/ for physical assumptions, SI inputs, complete native fields, independent reference quadrature and reproducible commands.

NEXT: flux-based independent source/mesh/p/domain convergence and observable-driven stopping, then real joined winding/return/core association. Native nonlinear/AC, full CLLC, commercial/hardware validation and final clean-Windows qualification remain open. No application executable, installer or frozen bundle generated.

Earlier entries are historical.

# Current checkpoint — v0.9.28 / P002E8, 19 November 2026

The separate source CLI now performs native residual-driven h refinement on a fixed finite-current loop. Netgen handles local bisection and conformity. Every copper child is contained in its original source tetrahedron; parent-by-parent copper volume and the complete original affine RT0 current are preserved. Magnetic-domain volume is checked separately. Optional p enrichment solves the newest accepted mesh that fits the unchanged 45,000 native DOF ceiling, with explicit budget rejections and a correctly matched field/mesh.

The coarse 4-pass sequence grows from 1,848 to 23,516 tetrahedra while its uncalibrated residual ratio falls from 6.513 to 1.536. Energy grows, but point-field errors do not improve consistently. The indicator is not a certified error bound. The separate 16-angle source / 260 mm outer-domain case has 0.485%, 1.898% and 5.603% current-matched smooth-reference field differences, using 43,943 mixed DOFs. Its higher-order solve fits its initial mesh only. Do not attribute that accuracy improvement to h adaptation alone.

Verification: 36 audited modules, 233 Python cases passed and 12 optional skips in the reference profile. The separate native environment passed all 9 focused cases (3 helpers, 4 new native cases and 2 prior native regressions); actual budget-stop CLI, 5 pure-Python DC cases and 105 existing JavaScript checks also passed.

NEXT: quantity-of-interest and independent source/mesh/p/domain convergence, then a real joined winding with explicit return and core. Native nonlinear/AC, full CLLC, commercial/hardware validation and final clean-Windows qualification remain open. No application executable, installer or frozen bundle generated.

Earlier entries are historical.

# Current checkpoint — v0.9.27 / P002E7, 18 November 2026

A separate source CLI now transfers the closed finite annular copper current onto a conforming full magnetic air mesh. Every original copper tetrahedron and its full affine conservative current are retained exactly. The unchanged reference Nedelec kernel solves a boundary-collapsed tree gauge; optional pinned NGSolve solves the same source with a mixed gauge and higher approximation orders. No magnetic mass penalty is added. Actual volume fields, physical energy, source-mode linkage and energy inductance are exported.

Lowest-order native/reference full-volume B differs by less than 1e-10 relative on the saved fixture. Native order 3 has 27,519 mixed DOFs. Its same-source centre/off-axis/distant-probe differences are 0.958%, 0.751% and 7.208%; the matched-current smooth-annulus differences are 3.091%, 3.102% and 13.337%. This is a coarse faceted verification source, not a converged transformer model. Complete/reduced native gradient gauges agree in volume B within 6.41e-15. Inductance is a single fixed DC current-mode energy measure; it is not transformer magnetising/leakage separation.

Verification: 35 audited modules, 230 Python cases passed and 8 optional skips in the reference profile; 2 new native cases passed separately, along with 5 pure-Python DC cases and 105 existing JavaScript checks. Actual native CLI export matched the independently saved native volume fields and energy exactly.

NEXT: improve independent mesh/p/domain convergence on a finer source, then qualify a real joined winding with explicit return and core through a production native geometry/field adapter. Full CLLC, native nonlinear/AC, commercial/hardware validation and final clean-Windows qualification remain open. No application executable, installer or frozen bundle generated.

Earlier entries are historical.

# Current checkpoint — v0.9.26 / P002E6, 18 November 2026

The new source CLI solves a complete finite annular copper loop, closes its coincident excitation cut with shared conservative face currents, and computes free-space magnetic probes by volume Biot–Savart quadrature. The whole physical return half is included. The exact saved scalar fields, RT0 currents, seam topology, magnetic moment and numerical field are retained. This benchmark is separate from the original transformer builder and H(curl) FEM solver.

Four actual meshes from 96 to 24,576 tetrahedra reduce centre vector-field error from 4.93% to 0.08449%. Finest off-axis error is 0.09300%; resistance differs by -0.069765% from the smooth finite-annulus reference. The maximum cell current defect is 1.31e-15 A. Recovered-current centroid error remains 0.9659% and its centroid Joule estimate is 0.0967% above the original scalar value. Conservation, constitutive accuracy and field accuracy are recorded separately.

Verification: 34 audited modules, 222 Python cases passed, 6 optional native cases skipped, 8 new focused cases, 5 pure-Python DC cases and 105 existing JavaScript checks passed.

NEXT: qualify closed finite-current transfer into the H(curl) magnetic domain with independent source/gauge/field/energy and air-boundary checks, then an actual joined winding plus return and core. Round geometry, native nonlinear/AC, full CLLC, commercial/hardware validation and final clean-Windows qualification remain open. No application executable or installer generated.

Earlier entries are historical.

# Current checkpoint — v0.9.25 / P002E5, 17 November 2026

DC source tools now offer an opt-in conservative current reconstruction. One signed current per shared mesh face is projected to satisfy charge balance in every tetrahedron, zero current through insulated walls and the prescribed terminal reaction. A lowest-order Raviart–Thomas field recovers consistent cell values. Both DC solve CLIs accept `--conserve-current`. A separate CLI can add the reconstruction to a detached copy of an existing result.

The exact bar remains accurate, and projected sector centroid-vector error decreases from 11.24% to 0.872% over four meshes. On the saved foil and round meshes the largest reconstructed cell current defect is below 1.14e-14 A. Independently integrated face fluxes also pass normal-continuity, wall and terminal checks. The weighted correction changes the foil and round centroid fields by 8.37% and 10.76%; this is postprocessing with a declared metric. Its constitutive and energy accuracy require further qualification.

Verification: 33 audited modules, 214 Python cases passed, 6 optional cases skipped, and 105 JavaScript checks passed.

NEXT: construct an explicit physical return and qualify conservative current transfer into the magnetic domain with source, gauge, field and energy checks. Improve the round geometry approximation and validate reconstructed-current dissipation independently. Native nonlinear/AC, full CLLC, matched Maxwell benchmarks and final clean-Windows qualification remain pending.

Earlier entries are historical.

# Current checkpoint — v0.9.24 / P002E4, 17 November 2026

The original four-turn round STEP winding now solves within the existing 90,000-tetrahedron and 30,000-node DC budgets using explicit curvature sizing and an optional SciPy/SuperLU path. Both original terminal IDs remain bound. The regular PCG and Netgen curvature defaults remain available. No new browser or magnetic-source route is introduced.

At target h = 2 mm, curvature settings 1.25, 1.5 and 1.7 produced 42,564, 69,048 and 88,120 tetrahedra. Resistance decreased from 17.42868 to 16.82221 mΩ at 5 mV and 58 MS/m. The finest caps were about 5.4% smaller than the corresponding CAD surfaces and volume was 4.59% smaller. The workflow is demonstrated but exact curved-geometry resistance remains unqualified. On an identical coarse mesh, PCG and SuperLU resistance agreed within 1.75e-10 relative. Finer PCG runs reached the iteration cap.

Verification: 32 audited modules, 208 Python cases passed, 6 optional cases skipped, and 105 JavaScript checks passed.

NEXT: reconstruct a locally conservative normal current flux on the tetrahedral faces, preserve it through magnetic transfer, and model an explicit physical return. Improve round geometry approximation independently of algebraic tolerances. Full CLLC magnetic coupling, Maxwell comparison and Windows qualification remain pending.

Earlier entries are historical.

# Current checkpoint — v0.9.23 / P002E3, 16 November 2026

The standalone source CLI `tools/solve_cad_dc.py` checks the original project and joined STEP archive, passes both measured cap IDs through Netgen/OpenCascade to a first-order tetrahedral mesh, and drives a homogeneous DC conductor through the selected cap. It reports mesh, potentials, element current density, signed currents, Joule loss, resistance and CAD-to-mesh volume and cap area differences. The P002E2 bar and sector use the same scalar kernel.

The archived two-turn foil chain was solved on four actual meshes from 1,407 to 26,479 tetrahedra. At 58 MS/m and 5 mV the finest result was 3.70423 mΩ and 6.74904 mW. The resistance span over the four meshes was 0.1144% of the finest value, with nonmonotonic changes. The four-turn round chain exceeded the mesh budget. This development increment is a conductor-only CLI, without a new browser route or magnetic coupling.

Verification: 31 audited modules, 205 Python cases passed, 6 optional cases skipped, and 105 JavaScript checks passed.

NEXT: qualify the round winding with a practical native mesh and add face-conservative current reconstruction plus a physical external return before coupling into the magnetic solver. Independent Maxwell results and Windows qualification remain pending.

Earlier entries are historical.

# Current checkpoint — v0.9.22 / P002E2, 15 November 2026

The standalone source CLI `tools/solve_dc.py` solves one homogeneous finite 3D conductor driven by two equipotential caps. It exports a conforming, tagged tetrahedral mesh, nodal voltage, element current density, terminal current, Joule loss, resistance and mesh quality. Two supported parametric geometries are a rectangular bar and a faceted annular sector. It reuses Studio's tetrahedron geometry and sparse PCG. The main project and magnetic solver entry points are unchanged.

The analytical bar check gave 86.20689655 µΩ, ±58 A and 0.290 W at 5 mV. Across four sector meshes, resistance error fell from 4.017% to 0.0641% and volume-weighted centroid current-density error fell from 17.78% to 2.19%. See `docs/reports/Task_P002E2_DC_Conduction_Report.html` for the equations, exact code, verification and limitations.

Verification: 30 audited modules, 198 Python cases passed, 11 optional cases skipped, 5 focused standard-library cases passed, and 105 JavaScript checks passed.

NEXT: build a conforming native mesh on the actual P002E1 joined winding, match both STEP cap IDs and qualify geometric and DC convergence. Confirm that the current density transferred to the magnetic domain preserves charge balance and includes a physical return. Full finite-copper CLLC, AC, Maxwell benchmarks and clean Windows checks remain pending.

Earlier entries are historical.

# Current checkpoint — v0.9.21 / P002E1, 14 November 2026

The source CLI `tools/bind_cad_chain.py` takes a checked joined CAD ZIP, a separate original 3D project and a stable winding key. It independently reconstructs the region partition and chain/cut plans, checks the STEP digests, and reimports solids to verify expected box occupancy, joined conductor volume, domain bounds, material separation and both geometric caps.

The round fixture binds six core regions and one complete four-turn primary across two source sections. A separate two-turn foil primary also passed native reimport and cap checks. In each case the independent secondary is outside the selected conductor binding. The reference ideal-sheet model gave identical nonzero results before and after binding on 5,616 tetrahedra. The new report covers the verified scope and exact code.

Verification: 29 audited modules, 198 Python cases passed, 6 optional cases skipped, and 105 JavaScript checks passed.

NEXT: construct a conforming tagged mesh and qualify a DC conduction case with analytical resistance, current and power balance before magnetic coupling. Remaining conductors, physical insulation, external returns, independent Maxwell benchmarks and final Windows qualification remain pending.

Earlier entries are historical.

# Current checkpoint — v0.9.20 / P002D4, 13 November 2026

The additional `native_bobbin_assembly: true` option requires the single-turn option and all three limbs wound. It adds a detached full native coil to `coil_geometry.native_bobbin_assembly`. Global windows follow native centre/right/left column order. The complete saved CLLC assembly passed the pinned native section/layer fit API with this mapping. Setting all sections to window zero failed. These nominal geometry checks leave physical clearances, measured CAD and FEM copper and terminals to separate qualification.

Opt-in native_single_turn_orientation applies the overlapping orientation only to local bobbin layers with exactly one physical turn. The three saved CLLC views now pass the PyOpenMagnetics 1.7.35 fit call with this option. The baseline centre fit still returns false. Complete assembly data, six independent windings, fourteen sections, 36 packed rows and 51 turns retain their original geometry and order. The earlier exchange packet exports byte-identically.

Both builders restore the source exactly. A nonzero planar comparison returned identical field arrays and 4.5529154174823174e-5 J on 3330 triangles. The full native assembly passed the nominal fit check with the explicit global mapping. Physical clearance and terminal-field qualification remain open.

Verification: 28 audited modules, 196 Python cases passed, 6 optional cases skipped, and 105 JavaScript checks passed.

NEXT: match physical CAD and field regions for finite copper with returns and terminals. Maxwell comparison and final clean-Windows qualification remain pending.

Earlier entries are historical.

# Current checkpoint — v0.9.19 / P002D3, 12 November 2026

Optional MAS exchange now emits three separate scalar coil/bobbin fit views for the saved rectangular EE CLLC. The original six independent windings, fourteen sections, 36 packed rows, 51 turns and geometry-only assembly packet retain their order, coordinates and ownership. Each local view uses the original limb datum and conservative two-face bounds that reserve the adjacent sleeve. The new option requires explicit SI wall dimensions for all three limbs and rejects windings distributed across limbs.

Native PyOpenMagnetics 1.7.35 read all section IDs, local coordinates and explicit window indices. Native fit accepted the left and right views but returned false for the eight-section centre view. Studio nominal containment passed for that view. Diagnostic orientation changes and single-winding centre subsets also returned false. The centre discrepancy is still open. These are local coil fit checks, separate from native multi-bobbin assembly fit and physical three-dimensional clearances.

Both builders round-trip the saved CLLC recipe exactly. A fresh two-winding foil spatial run before and after exchange returned identical fields and energy on 5,940 tetrahedra. See docs/MAS_EXCHANGE.md and the separate Task P002D3 report for usage and logged evidence.

Verification: 27 audited Python modules, 191 passed and 6 optional native cases skipped. All five focused tests and 105 existing JavaScript checks passed. Real authenticated HTTP export and restore matched the direct project. An out-of-fit request returned HTTP 400 and preserved analysis state.

NEXT: resolve the centre-limb native fit discrepancy and qualify whole-assembly native bobbin mapping. Then associate matched CAD/core/insulation and finite copper/terminal geometry with actual field regions. Nonlinear and AC native qualification, Maxwell benchmarks and clean-Windows packaging remain pending. No application executable, installer or frozen bundle generated.

Earlier checkpoints below are historical.

# Current checkpoint — v0.9.18 / P002D2, 11 November 2026

Optional MAS exchange for a symmetric rectangular E-core now associates middle-limb sections with the processed bobbin's winding window zero. The caller declares axial and radial wall thicknesses in metres. The exporter derives the nominal clear window from the existing matched EE shape, validates each unchanged section envelope, and includes the core shape, distributed gap and material provenance. Both original builders round-trip exactly. Existing geometry-only packets remain compatible, including the six-winding, 51-turn multi-limb CLLC. The new option rejects outer-limb sections rather than assigning them to the middle window.

On the four-turn foil transformer, PyOpenMagnetics 1.7.35 generated the same 19.5 × 49 mm nominal window and accepted the native section and layer fit. A fresh 5,940-tetrahedron reference comparison returned identical vector fields and energy before and after exchange. CLI and authenticated HTTP accepted valid input, rejected invalid fit and preserved analysis state. See docs/MAS_EXCHANGE.md and the separate Task P002D2 report and logs.

Verification: 26 audited Python modules, 186 passed and 6 optional native cases skipped. All five focused tests and 105 JavaScript checks passed. The supplementary planar comparison used a 1.2 mm axial wall and 0.4 mm radial wall. Native fit passed for the 19.6 × 47.6 mm window. Actual field arrays and energy were identical before/after restore on 374 triangles.

NEXT: verify native multi-column or per-limb bobbin windows for the full CLLC assignment, then associate measured CAD and field regions, tagged finite copper and terminal/return geometry. Nonlinear and AC native qualification, external Maxwell benchmarks and clean-Windows packaging remain pending. No application executable, installer or frozen bundle generated.

Earlier checkpoints below are historical.

# Current checkpoint — v0.9.17 / P002D1, 11 November 2026

Opt-in MAS coil geometry now derives native sections, packed radial layers and turn coordinates/lengths from the existing rounded E-core CAD plan. The saved CLLC recipe retains six independent windings, fourteen Studio sections, 36 packed rows and 51 turns. The 2D and 3D builders project the same native geometry. Studio limb ownership and the SI origin transform travel in the exchange envelope. Existing CLI and authenticated HTTP endpoints accept the option. Default functional-only packets are retained.

PyOpenMagnetics 1.7.35 actually read all six winding layer lists and their exact coordinates. The native DC calculation used the projected lengths in a detached QA copy with explicitly declared copper. Changing one turn length changed only its winding's estimate. These checks exercise the reader and resistance model. Full native bobbin/window fit, curved CAD association, connected finite conductors and FEM terminals remain open. No PDE or source model changes.

Verification: 25 audited Python modules, 181 passed and 6 optional native cases skipped. The five focused tests and 105 existing JavaScript checks passed. All 51 reimported STEP turns matched the MAS projection in centre and volume-derived length. The actual 5,940-tetrahedron foil fixture gave identical vector field arrays and 1.605016075554145e-7 J before and after restore. The larger field trial was stopped for runtime and is excluded from verification.

See docs/MAS_EXCHANGE.md, docs/reports/Task_P002D1_MAS_Coil_Geometry_Report.html and sample_results/mas_coil_geometry/ for usage, actual test logs, data and line-level source provenance. Commercial/hardware comparisons and Windows release qualification remain pending. No application executable, installer or frozen bundle generated.

NEXT: associate the existing section limb identities with matched native core and bobbin winding windows, then qualify tagged curved CAD/field geometry and finite solved copper/returns/terminals. Native nonlinear/AC and independent benchmarks remain separate milestones. Resolve canonical metadata before guarded updates.

Earlier checkpoints below are historical.

# Current checkpoint — v0.9.16 / P002C2C2D, 10 November 2026

Source-bound connection inspection now reports complete declared chains,partial/disconnected components,unlinked turns,untouched independent windings,original ordered section transitions and planned free end IDs. Actual packet link order cannot reorder the source traversal. Inspect chain coverage/Save inspection in Analysis,the protected /api/turn-links-plan endpoint and tools/connection_plan.py share the same validator and preserve accepted job/field state. Editing cuts/routes/drafts or source invalidates displayed inspection. Planned metadata explicitly does not prove native topology or a solved network.

Native joined components now carry verified_chain only after the actual transferred solid passes every existing contact/isolation/volume/bounds/face gate and its measured free terminal IDs match the declared chain ends. Actual fixture:four0.8mm round primary turns across p_a/p_b sections around an interleaved independent two-turn secondary;three explicit external routes,six cap contacts,one valid STEP solid,two expected ends. The source interleaving/material/currents are unchanged. A partial subset and two disconnected components covering all turn nodes remain partial. Full saved-source inspection retains51turns/14layers/6windings;no full saved native joined export is claimed.

Final qualification: one intact24-module182-case profile (177passed5optional native FEM/MKF skipped),6focused methods plus the final UTF-8CLI repeat,105originalJSchecks,new chain and previous foil/round/ports/bobbin/turn/field CAD actual DOM/canvas/protectedHTTP/native checks,and independent read-only audit. Actual5616-tetrahedron ideal-sheet3Dfield has energy1.619895737152456e-6J with exact before/after field and winding arrays. This is same-model preservation,not finite current continuity,mesh/domain convergence or external correlation. All executable changes and actual evidence are in Task_P002C2C2D_Section_Chains_Report.html.

Only engine/turn_links.py changes among29preceding engine files;all23preceding Python test modules and every historical report/evidence file remain exact. Existing native process budgets,cuts,profile restrictions and explicit routes are unchanged;no autorouting,manufacturing bend/clearance approval,2Dconnected-copper solver,FEM current/voltage terminals,loadedCLLC,nonlinear3D/AC3D or commercial/hardware/native-browser/Windows qualification. No executable/installer/frozen/test bundle generated. Earlier failed/damaged evidence stays unchanged;its historical cause remains unestablished.

NEXT:native MAS geometric layer/turn consumption and broader matched component mapping;meaningful bend geometry/litz policy and complete bobbin/curved-core/CAD-to-field association;then finite solved copper/returns/FEM terminals and qualified native nonlinear/AC with physical source/mesh/domain/impedance/loss convergence. P002 and the stationary programme remain incomplete. Always resolve current canonical metadata and preserve version guards. No continuous-execution promise.

An initial intentionally paused12-module profile is retained under sample_results/connection_chains/earlier_before_wrap. Sidebar review then added explicit text wrapping to the new inspection output;final qualification requires a fresh full profile for that final source. No hashes repaired or composite result credited.

Earlier checkpoints below remain historical.

# Current checkpoint — v0.9.15 / P002C2C2C, 9 November 2026

Explicit source/cut-bound connection geometry now supports matching bare rectangular foil as well as the existing bare round profiles. Both original widths/heights/profiles/signed currents must match. Native sketch width begins along globalY and height alongZ at the actual X-normal slit cap. Explicit right-angle miter transport adds no destination twist. Both actual native cap contacts must cover the full original face with opposing normals;equal volume/areas alone do not establish orientation. A real seven-point path rotates its destination and rejects on partial contact. The valid three-segmentXZfixture joins two foil turns in one transferred valid solid with two exposed ends,independent area×length/summed volume and unchanged physical/reference split.

Qualified fixture:0.8×1.2mm bare foil,explicit0.3mm turn insulation,9.8mm lead,expected lead volume9.408e-9m³. Native cap areas and normal-dot/penetration are recorded. Rectangular provenance has width,height,area and circumcircle radius;no circular diameter. Conservative path/domain/separation guards use sqrt(w²+h²);round-only geometry remains field-cad/6,foil requests field-cad/7. Source/cut packet1,owners,interleaving and original current/material data are unchanged. Litz,bobbin/sleeve combinations and manufacturing bend/clearance qualification remain unsupported. No full51-turn joined saved design is claimed.

Final qualification: one complete source-bound23-module176-case profile (171passed5optional native FEM/MKF skipped),14focused foil/round methods,105originalJSchecks,new foil and previous round-connection/port/bobbin/turn/field CAD actual DOM/canvas/protectedHTTP/native checks,and a separate read-only audit. Actual nonzero3Dfield arrays/winding results remain exact around planning;HTTP and CLI retain prior accepted field/user output on the tested failures. No new PDE/mesh/finite-conductor solve,commercial/hardware/native-browser/Windows execution. Report Task_P002C2C2C_Foil_Connections_Report.html includes every new/replacement executable line,exact patches/hashes,actual raw logs and limits.

An early smoke used the wrong profile spelling foil instead of the existing canonical rectangular and rejected valid input. Corrected to canonical spelling before qualification;raw diagnostic retained. The native orientation prototype is retained separately as an intentionally rejected partial-contact example. Older rejected regression evidence remains byte-identical;its historical log-mutation cause stays unestablished. All magnetic kernels and earlier reports are preserved. No executable/installer/frozen/test bundle generated.

NEXT: broader explicit section connections,bend geometry,litz policy and native MAS layer/turn consumption;complete bobbin/curved-core/CAD-to-field association;then finite solved copper/returns/FEM terminals and qualified native nonlinear/AC with physical/source/mesh/domain/impedance/loss convergence. FullP002,independent commercial references and final permitted clean-Windows qualification remain pending. Always resolve canonical metadata and use version guards. No continuous-execution promise.

Earlier checkpoints below remain historical.

# v0.9.14 — Explicit round-turn connection geometry

Explicit source/cut-bound bare-round connection packets now join consecutive same-owner turn segments through deliberately supplied SI axis-aligned right-angle routes. Analysis draft/editor/save, protected API and source CLIs share validation. Actual transferred native leads require independent area×length volume, opposing full-cap contacts and isolation from unrelated physical geometry. Fusion must reimport as one valid solid with summed volume/union bounds, exactly two exposed original end faces and no surviving consumed caps. Physical bodies replace selected turn pieces; exact original input/lead STEP is retained separately as reference geometry.

Qualified example: two opened turns joined in an actual four-turn/two-independent-winding axial fixture. Core-intersecting explicit route rejects natively. The full saved source draft preserves51turns/14layers/6independent windings; it is not a full joined native saved winding. Only equal-diameter bare round consecutive same-owner sources with equal signed current are supported. Foil/litz,branches,loops,skipped turns and combined bobbin/sleeves reject. No autorouting,manufacturing bend/clearance approval or silent interleaving/material/source edits.

Final qualification: one intact22-module170-case profile (165passed5optional native FEM/MKF skipped),8focused methods,105original JavaScript checks,new connection and four prior CAD DOM/canvas + actual protected HTTP/native integrations,plus final/independent read-only audits. Complete actual logs,full code/patches/per-line explanations and hashes are in Task_P002C2C2B_Connection_Geometry_Report.html. An initial focused test expected ValueError instead of the isolated worker's documented RuntimeError for an actual rejected core collision; original failure/source retained,assertion corrected,full focused/profile rerun. No production guard was weakened. Native CQ2.7.0/OCP7.8.1.1.post1;no new native browser/OS dialog/Windows/commercial/hardware execution.

All28preceding engine files and21preceding Python test modules,historical reports/evidence and numerical kernels remain byte-identical. No FEM geometry/current path is changed: actual nonzero linear ideal-sheet3Dfields and winding results remain exact around CAD planning/export. Joined STEP does not establish finite solved copper,FEM terminals,voltage sources,impedance/losses,3DAC or loaded CLLC operation. See [TURN_LINKS.md](docs/TURN_LINKS.md) and the [separate technical report](docs/reports/Task_P002C2C2B_Connection_Geometry_Report.html).

NEXT: broader explicit source-associated connections,foil/litz/bends and native MAS layer/turn consumption;complete bobbin/curved-core association;then finite solved copper/return/terminal sources and qualified native nonlinear/AC with mesh/domain/impedance/loss refinement. P002 and stationary parity remain incomplete. Final Windows packaging stays deferred;no executable/installer/frozen/test bundle before feature completion. Refresh current canonical metadata and preserve guarded replacement;no continuous execution promise.

A first regression profile failed its post-batch audit after test_source_integrity.py output changed from1681recorded bytes to149observed bytes. The exact original ledger,receipt,damaged log and available batch consoles remain in sample_results/turn_links/failed_attempts/full_first_evidence_changed. No matching open file descriptor was observed in a subsequent /proc scan;this does not establish cause. The rejected profile is excluded without repaired hashes;final qualification requires a fresh complete run.

Earlier checkpoints below remain historical.

Source archive uses ZIP_LZMA; extract with `python -m zipfile -e magnetics_studio_v0_9_14.zip extracted`. Windows Explorer support remains unqualified.

# v0.9.13 — P002C2C2A: slit-turn geometric terminal faces

Analysis → Field-model CAD can now remove explicitly specified straight-side gaps from selected individual turns and export two measured planar terminal faces per cut. The source-bound draft/editor/save, protected API and CLI use the same validation and native STEP checks. All surviving turn geometry and original winding identities remain in place.

Actual foil and round-wire cases export two opened turns each. The saved51-turn/14-layer/6-winding design exports one opened litz bundle envelope with73checked parts. Litz remains an envelope. This is CAD terminal geometry,not leads,connected windings or FEM voltage/current boundary conditions. Ideal-sheet sources and solved fields are unchanged.

Final qualification:21-module162-case audited profile,157passed5optional native FEM/MKF skipped;7focused methods;105original JavaScript checks; actual new/prior DOM/canvas + HTTP/native CAD integration. See [TURN_PORTS.md](docs/TURN_PORTS.md) and the separate [full-code report](docs/reports/Task_P002C2C2A_Turn_Ports_Report.html). Failed fixture assumptions/setup are retained and excluded. The final profile uses seven three-module invocations with six intentional audited pauses/resumes.

Next P002C2C2B: explicit lead/inter-turn/section connection paths and joined winding topology. Full MAS geometric consumption,bobbin/curved-core mapping,finite solved copper/terminals,native nonlinear/AC and independent commercial/Windows qualification remain pending. No executable generated. Source ZIP_LZMA extraction: `python -m zipfile -e magnetics_studio_v0_9_13.zip extracted`; Explorer support remains unqualified.

A first paused regression profile failed its resume audit after an inductance log changed from1100recorded bytes to999observed bytes. Cause unestablished;original ledger/receipts/damaged log retained and excluded. Final qualification uses a fresh profile,not repaired or composite evidence.

Earlier release notes below remain historical.

# v0.9.12 — Task P002C2C1: explicit bobbin ring parts

Analysis → Field-model CAD now accepts source-bound sleeve segments and flanges with explicit SI dimensions. Create an empty draft, edit only its parts, select individual closed turns, then export. Each ring is native STEP geometry checked after transfer for topology, declared units, bounds, volume, empty bore and positive-volume interference. Dimensions are never inferred or repositioned. Shared physical owners retain independent electrical identities.

The saved 51-turn / 14-layer / 6-winding design exports with one explicitly local segment (74 checked parts); this is not a complete bobbin. A separate four-turn model exports a segment and shared bottom flange. Deliberate core and turn penetrations are rejected. Actual 3D fields remain unchanged by planning/export; these added solids are export geometry and are not solved dielectric or finite copper.

See [BOBBIN_PARTS.md](docs/BOBBIN_PARTS.md) and the separate [full-code technical report](docs/reports/Task_P002C2C1_Explicit_Bobbin_Report.html). Qualification: one intact 20-module profile,155 cases,150 passed and5 optional native FEM/MKF checks skipped;105 original JS checks and actual new/prior DOM/canvas + HTTP/native CAD integration. Report includes failed development attempts, exact code and every changed executable-line explanation. Native browser/OS dialogs, Windows, Maxwell/commercial and hardware qualification remain pending. No executable generated.

Next P002C2C2: leads/inter-turn/section connections and geometric association; native MAS layer/turn consumption and complete bobbin mapping remain open before finite solved copper/terminals and qualified native nonlinear/AC. P002 and the stationary programme remain incomplete. Source ZIP uses ZIP_LZMA: extract with `python -m zipfile -e magnetics_studio_v0_9_12.zip extracted`; Explorer compatibility remains unqualified.

The final intact profile uses five four-module invocations with four intentional pauses and unchanged-source audited resumes (20 unique attempts). An earlier supervisor stopped without a completion summary; its entire interrupted profile is retained and excluded, with cause unestablished.

Earlier release notes below remain historical.

# v0.9.11 — Task Q002: verification evidence integrity

The source verification runner now captures child output through a parent-owned bounded pipe, requires real EOF/byte accounting, and rechecks all earlier logs/receipts before whole-profile success. Protocol2 rejects silent legacy reuse. `python tools/verify_suite.py --output sample_results/evidence_integrity/profile --audit` checks completed current-source evidence without writing, repairing or rerunning tests.

One intact19-module profile:143passed/5optional native checks skipped (148cases/19attempts); final and independent audits passed.15focused verifier methods and105existing JS checks also passed. Actual2D/3D and finite-square analytical AC fields ran. All magnetic algorithms remain unchanged. Historical truncation cause is unestablished: a concrete inherited-descriptor class is reproduced and mitigated, with late external corruption detected. Old rejected records stay exact. Linux/POSIX scope only; no new browser/Windows/commercial/hardware execution.

Read docs/VERIFICATION_RUNNER.md and docs/reports/Task_Q002_Evidence_Integrity_Report.html for equations, complete code/per-line explanations, actual logs and limits. Next:P002C2C bobbin/leads/connected geometry, then finite copper/native nonlinear/AC qualification. No executable before feature completion. ZIP_LZMA: extract with `python -m zipfile -e magnetics_studio_v0_9_11.zip extracted`; Explorer compatibility remains unqualified.

Earlier release notes below remain historical.

# v0.9.10 — Task P002C2B: source-associated closed turn CAD

Analysis → Field-model CAD can explicitly add individual closed turns for a source-consistent3D builder design. Round/foil solids and litz bundle envelopes are actual checked STEP geometry; current field sources remain ideal sheets. Optional full-height bobbin sleeves are separately requested and rejected on collision. The saved51turn/14layer/6winding source retains all identities; its inferred full-height sleeve layout is not physically accepted. No automatic winding change, connected/finite-copper solve, native MAS winding consumption or new PDE is claimed. The main viewer remains unchanged; inspect the downloaded STEP.

Qualification uses source-identical per-module evidence; two full-run raw-log audits were rejected and retained without repaired hashes. Integrity cause/Q002 remains open; no intact full-profile claim.

Read docs/CLOSED_TURN_CAD.md and the separate docs/reports/Task_P002C2B_Closed_Turn_CAD_Report.html for equations, code/per-line explanations, actual results and remaining qualification. Existing source/reference solvers, builders, digitiser and material workflows remain. No executable generated. Extract the ZIP_LZMA source with `python -m zipfile -e magnetics_studio_v0_9_10.zip extracted`; Explorer support is unqualified.

Earlier release notes below remain historical.

# v0.9.9 — Task P002C2A: editable material points

Material-step Save/Open now exchanges native SI permeability and reversible B-H point subdocuments with the complete retained design and real core-region association. Review the preview before Use model. Linear laws keep stored curves dormant; nonlinear 3D remains unavailable. Temperature is a label; no full MAS catalogue material/loss/thermal law is inferred. Actual edits have separate provenance from retained digitiser metadata.

See docs/MAS_MATERIAL_POINTS.md and docs/reports/Task_P002C2A_Material_Points_Report.html for physical equations, complete code/per-line explanations and actual test evidence. P002 and commercial stationary-FEM coverage remain incomplete; next is coil/closed-turn/bobbin geometry. No executable generated. Complete ZIP_LZMA archive: extract with `python -m zipfile -e magnetics_studio_v0_9_9.zip extracted`; Explorer support is unqualified.

Earlier release notes below remain historical.

# Magnetics Studio 0.9.8 — Task Q001 supervised verification

Added an isolated verification runner with per-module timeouts, explicit failure/incomplete outcomes, atomic receipts, source/environment/log hashes and intentional bounded pause/resume. See [VERIFICATION_RUNNER.md](docs/VERIFICATION_RUNNER.md) and the [separate full-code report](docs/reports/Task_Q001_Verification_Report.html). POSIX QA infrastructure is qualified only in the recorded Linux scope; numerical algorithms and application workflow are unchanged.

No executable generated. Full commercial/Windows qualification remains pending. Extract with `python -m zipfile -e magnetics_studio_v0_9_8.zip extracted` (ZIP_LZMA; Explorer unqualified).

Earlier release notes follow.

# Magnetics Studio 0.9.7 — Task P002C1 editable EE core geometry

Builder Dimensions/Air gaps now offer **Save core exchange** and **Open core design** for supported symmetric rectangular EE geometry. Native MAS nominal dimensions and explicit distributed gap edits rebuild the real core while preserving the retained winding/material/layer design. Review in the builder, then **Use model** to replace the workspace. See [MAS_CORE_GEOMETRY.md](docs/MAS_CORE_GEOMETRY.md) and the [separate exact-code report](docs/reports/Task_P002C1_Core_Geometry_Report.html).

Not full MAS/curved/closed-turn geometry or new solver physics. No executable generated; external references and Windows qualification pending. Extract with `python -m zipfile -e magnetics_studio_v0_9_7.zip extracted` (ZIP_LZMA; Explorer unqualified).

Earlier release notes follow.

# Magnetics Studio 0.9.6 — Task P002B2 faceted planar field CAD

Analysis and `tools/export_field_cad.py` now export the actual 2D polygon boundaries used for individual turns and faceted annular cores, as checked depth-extruded STEP parts. Existing rectangular spatial CAD/source sheets remain available. See [PLANAR_CAD.md](docs/PLANAR_CAD.md) and the [separate full-code report](docs/reports/Task_P002B2_Planar_CAD_Report.html).

Extract with `python -m zipfile -e magnetics_studio_v0_9_6.zip extracted`. Requires the separately documented optional CAD environment for actual STEP export. Full MAS/curved spatial core/closed copper turns, solver parity, external benchmarks and Windows qualification remain pending. No executable was generated.

Previous release notes follow for history.

# Magnetics Studio 0.9.5 — Task P002B1 checked field-model CAD

Adds an Analysis-panel STEP export, isolated geometry worker and source CLI for actual rectangular field regions and ideal winding sheets. Every part is reimported and measured; optional winding envelopes are explicitly display-only, not solved copper. P002 remains incomplete: matched MAS/core/layer/turn geometry and full bobbin/manufacturing CAD are still pending. See [field CAD guide](docs/FIELD_CAD.md) and [complete code/report](docs/reports/Task_P002B1_Field_CAD_Report.html).

Extract with `python -m zipfile -e magnetics_studio_v0_9_5.zip extracted`. No application executable was generated.

# Magnetics Studio 0.9.4 — Task P002A checked MAS exchange

Adds source CLI and HTTP export/restore for native MAS coil, current-signal and optional complete operating-point subdocuments, with an integrity-checked lossless Studio recipe. Preserves six independent windings/fourteen layers through both builders. This is not a full MAS component, matched CAD, a network solve or a new FEM formulation. See [exchange guide](docs/MAS_EXCHANGE.md) and [separate exact-code report](docs/reports/Task_P002A_MAS_Exchange_Report.html).

Extract with `python -m zipfile -e magnetics_studio_v0_9_4.zip extracted`. Start the unchanged browser interface with `python extracted/magnetics_studio/studio.py`; exchange controls are currently API/CLI only. No application executable was generated.

# Magnetics Studio 0.9.3 — source and electrical-port integrity

Task F001 corrects legacy split-primary series grouping and prevents static actions from silently ignoring explicit AC conductor sources. Existing 2D/3D winding/circuit/layer semantics remain intact. Imports migrate the old series_groups map into canonical per-winding metadata; the caller input is not changed. Re-solve historical saved results for corrected grouped measurements. See [Task F001 report](docs/reports/Task_F001_Source_Integrity_Report.html) for exact code, equations, executed tests and limits. Native package checks may be skipped when unavailable; no 3D AC, nonlinear 3D, solved circuit network or Maxwell parity is added.

Extract the complete source ZIP using Python: `python -m zipfile -e magnetics_studio_v0_9_3.zip extracted`, then run `python extracted/magnetics_studio/studio.py`. ZIP_LZMA Explorer extraction and final Windows packaging remain unqualified. No application executable is generated.

# Magnetics Studio 0.9.2 — image digitiser workspace

Task U001 fixes the graph/point-table/settings/footer overlap, gives the digitiser a bounded responsive layout, clearer loading/calibration/validation states and a readable point list. The same CSS/JS powers [Image_BH_Digitiser.html](Image_BH_Digitiser.html), which works offline without Python. Rebuild it with `python tools/build_digitiser.py`. The exact-code technical report is [Task U001](docs/reports/Task_U001_Digitiser_Workspace_Report.html). No magnetic solver equations or material validation mathematics changed.

This source ZIP uses LZMA compression to keep the complete historical reports and solved examples together. Extract it with Python (standard library):

```sh
python -m zipfile -e magnetics_studio_v0_9_2.zip extracted
```

Then run `python extracted/magnetics_studio/studio.py`. Extraction was verified with Python 3.12; Windows Explorer extraction has not been qualified. The separate standalone `Image_BH_Digitiser.html` needs no extraction or server.

# Magnetics Studio 0.9.1 — inductance sweep charts

Task S001 adds actual linkage-derived current-sweep inductance, finite-interval slopes, AC reactance-derived Ls charts and correct latest-study display after a native field solve. The guide is [docs/INDUCTANCE_SWEEPS.md](docs/INDUCTANCE_SWEEPS.md); the exact code/line explanations and evidence are in [Task S001](docs/reports/Task_S001_Inductance_Sweeps_Report.html). Open [Inductance_Sweep_Examples.html](sample_results/inductance/Inductance_Sweep_Examples.html) for actual offline plots. The underlying v0.9 native/reference physics scope and limits below remain in force. No application executable was generated.

# Magnetics Studio 0.9 — source test candidate

Adds optional established Netgen/NGSolve linear 2D/3D FEM and native refinement, isolated cancellable jobs, and an OpenMagnetics core/CAD Analysis panel. Full FEMM/commercial 3D parity is pending. No application executable is generated.

Start: `python studio.py`. Read [the source test guide](docs/NATIVE_BACKEND_SETUP.md) before using optional native actions. Offline solved 2D/3D examples are in sample_results/native/. [Current capability targets](docs/CAPABILITY_TARGETS.md) and [Task B001 technical report](docs/reports/Task_B001_Native_FEM_Report.html) distinguish verified support from remaining work.

## Version 0.8: genuine linear 2D AC / eddy currents

Open **Analysis → AC / eddy currents** or load `ac_square_2d` / `ac_foil_pair_2d`. Set frequency and displayed snapshot phase, then **Solve AC fields and ohmic losses**. Existing electrical winding currents are interpreted as RMS amperes in AC mode, with independent `ac_current_A` RMS overrides and `ac_phase_deg`. Imports generated as sinusoidal snapshots require explicit RMS overrides; instantaneous projected currents cannot silently become AC amplitudes. The plotted B/H/Az are an instantaneous reconstruction; complete real/imaginary RMS phasors and losses are exported separately.

Resolved conductivity is opt-in: select a non-winding region and choose **Assign selected region as solid conductor**. Set conductivity in S/m, net RMS current and source phase. Opposite imposed currents define a forward/return pair; zero net current allows passive induced circulation. Solid groups sharing one id have one axial driving electric gradient and one total-current constraint. A solid cannot also be a stranded winding source. Catalogue conductivity alone never silently enables eddy currents.

Stranded blocks/individual-turn sources retain uniform J and do not receive solved copper/litz loss. Solid voltages and V/I ratios describe the present simultaneously excited field ports, not a general circuit solution or full impedance matrix. This is planar linear magnetoquasistatics with a finite closed boundary; no 3D/nonlinear AC, core-loss law, displacement current or end effects.

Use **Run AC frequency sweep** to recompute fields/losses at 2–12 frequencies. CSV/JSON/VTK/offline HTML preserve RMS phasors, snapshot labels and physical power checks. Refine and compare skin depth, impedance/loss and air-domain sensitivity. AC currently uses a fitted initial mesh with an 8000-node/16000-triangle budget; the existing adaptive loop is still magnetostatic-only.

CLI: `python studio.py --project examples/ac_square_2d.json --ac --frequency-hz 10000 --no-open --output ac.html --json ac.json`

Reproduce evidence: `python tools/benchmark_ac.py`. Read `docs/reports/Task_002_AC_Eddy_Current_Report.html` for equations, models, actual test evidence and line-by-line changed-code explanations. Task 001 and its historical source snapshots are preserved.

## Version 0.7: local adaptive 2D meshing

Open **Analysis → Solve with local adaptive refinement** for a linear 2D model with nonzero prescribed winding current. Set maximum passes, relative residual-indicator target, energy-change target and bulk-marking fraction. Inspect the Studies table and final mesh. A pass/memory stop is explicitly reported as targets not met. Final fields, history and optional inductance matrix export normally.

CLI: `python studio.py --project examples/transformer_2d.json --adaptive --adaptive-passes 6 --no-open --output adaptive.html --json adaptive.json`

Implemented: conforming local midpoint subdivision, longest-edge closure, quality-aware transition diagonals, residual/flux-jump indicator, deterministic bulk marking, actual triangle quality diagnostics and resource limits. The indicator is not a certified error bound. Refinement follows the specified operating point, not every matrix unit excitation. No smoothing/coarsening, 3D adaptation or nonlinear adaptation is implemented. This v0.7 section describes its historical release; v0.8 adds the limited linear 2D AC solver documented above.

See `docs/reports/Task_001_Adaptive_Meshing_Report.html` for the physical model, equations, complete line-by-line new/changed code explanations, tests and convergence evidence. Reproduce benchmark data with `python tools/benchmark_adaptive.py`.

# Magnetics Studio 0.6

A working local magnetic finite-element application with an engineering workspace. It is independently written, uses no Ansys code or assets, and is not affiliated with Ansys.

**This release implements an Ansys-like modelling workflow, not commercial-solver parity.** It solves the magnetic equations using actual 2D triangular and 3D tetrahedral finite elements. Geometry and physics are deliberately limited to the documented cases below. Results have limited numerical validation, not a production qualification or an Ansys correlation campaign.


## Guided workflow: core, circuits, windings and interleaving

Launch `python studio.py`, click **Builder**, and follow:

1. **Core type** — choose 2D/3D, family and part number.
2. **Dimensions** — enter limb/window/yoke dimensions, stack depth, air padding and mesh target.
3. **Material** — select the catalogue, enter linear μr or a 2D reversible B–H curve. **Digitise from graph image…** opens the image digitiser directly. Numeric TXT/CSV import remains available.
4. **Air gaps** — define each limb's gap count and length per gap.
5. **Circuits** — define circuit count, circuit names, winding counts, single/multilayer/interleaved arrangement and radial/axial stacking direction.
6. **Windings** — define each winding's name, total turns, independent current/phase, wound limbs, conductor, packing, material reference, tape and bobbin inputs. Choose 2D full-volume blocks or individual turns.
7. **Interleaving** — generate winding layers, then order them per limb. Layer IDs retain their circuit/winding identity. Odd final layers preserve every turn. P/2–S–P/2 is a packing shortcut.
8. **Nameplate / build** — enter frequency/voltage/current/power ranges per winding, check the model and use it in the workspace. Mesh, solve and save.

A circuit such as **Phase U** contains independent **Primary** and **Secondary** electrical windings. It does not force them to carry the same current or combine their turns. Only physical layers/sections belonging to one electrical winding share a series excitation. This definition is common to 2D and 3D. Sinusoidal snapshot mode optionally evaluates Ipeak × cos(snapshot angle + winding phase); it is still a prescribed magnetostatic point, not an AC or voltage-driven circuit simulation. Phase names do not impose phase angles automatically.

The supplied MATLAB saved state is included as the **Your saved Phase U/V/W** preset: three named circuits, six independent windings, fourteen layers and the decoded interleaving order. Its geometry/material/bundle assumptions and original placeholder nameplate values are flagged for review. All imported field currents start at zero for explicit selection. JSON input is also supplied at `data/user_saved_circuit_workflow.json`. The v0.5 E100 14:16 preset and solved comparison remain available separately.

**2D blocks** distribute each section's ampere-turns over its full rectangle. **Individual turns** generate separate round/litz/foil/rectangular conductor regions, with conforming faceted boundaries for round bundles. Litz strands are homogenized within each bundle. **3D** uses the same hierarchy and packing inputs to position closed ideal-sheet sections; it does not yet solve individual 3D wires or curved toroidal cores. Native section matrices are grouped by electrical winding, and winding-pair results within each named circuit are reported with all other winding currents zero/open.

Standard 3D mesh budget is 44,000 tetrahedra / 10,000 nodes. **Dimensions → Extended 3D budget** explicitly raises it to 120,000 tetrahedra / 24,000 nodes. A preview estimate shows whether the geometry fits the selected budget. The saved fourteen-layer 3D preset needs the extended budget (115,500 tetrahedra at mesh target 4). Its mesh has been generated; a full fourteen-source inductance solve is not claimed. Uncheck **Matrix** beside Solve fields for a field-only solve when appropriate. Pure-Python large 3D solves may be slow.

### Image digitiser

In **Material**, click **Digitise from graph image…**. Load/paste/drop a PNG/JPEG/WebP/BMP screenshot, enter graph limits/scales/units and calibrate three points: A=(Xmin,Ymin), B=(Xmax,Ymin), C=(Xmin,Ymax). Trace one positive monotonic curve. Scroll zooms; Shift/right-drag pans; markers can be dragged, deleted or numerically corrected. Linear and log axes and reversed H/B graph order are supported. Duplicate/non-monotonic/negative/out-of-range points are shown and block application. Explicitly include the (0,0) endpoint when required; this assumption is saved in the source metadata.

Apply the curve directly to a 2D B–H material, export validated SI CSV, or save/reopen an image-bearing session. Images are processed locally in the browser; only numeric curve/source metadata enter the builder recipe. Temperature and frequency are curve labels, not an automatic interpolation or loss model. In 3D, **Store curve · keep linear 3D** retains the data without claiming a nonlinear solve. A perspective photograph must be rectified externally; three-point calibration supports affine rotation/skew, not projective distortion.

`Image_BH_Digitiser.html` is a separate self-contained offline digitiser. It needs neither Python nor the server and exports CSV/JSON for later import. Its example graph is explicitly illustrative, not material data.

Save project JSON and/or the builder recipe. Opening a v0.5 recipe upgrades the hierarchy while preserving its explicit section geometry; regenerating packing switches to the new winding-driven layout. Manual geometry changes after generation are flagged because rebuilding uses the recipe.

## Start on your laptop

1. Extract the entire ZIP to an approved writable folder. Keep the folder structure intact.
2. Open a terminal in that folder and run:

   ```text
   python studio.py
   ```

   On Windows, `py studio.py` is an alternative if that is your approved Python launcher. `START_WINDOWS.bat` runs the same command from its own folder.
3. Python prints a `http://127.0.0.1:PORT/` address and opens your default browser. Keep the terminal open while using the application. If a browser does not open, paste the printed address into your browser.
4. Load **Gapped transformer · 2D** or **Ferrite solenoid · 3D**, click **Generate mesh**, then **Solve fields**.
5. Click geometry to edit its bounds/material, use the Windings and Materials tabs, and save the project JSON before closing.

Requirements: Python 3.9 or newer, a modern browser, and permission under your organisation's rules to run your own Python scripts and a loopback HTTP server. No pip, installer, admin access, executable downloads, licence server or internet connection is required. It listens only on IPv4 loopback, on an available port by default; it is not exposed to the LAN. No telemetry or remote calculation is implemented.

If loopback browser use is restricted, the command-line solver and file reports work without starting a server:

```text
python studio.py --project examples/transformer_2d.json --output transformer_report.html --no-open --pure-python
python studio.py --project examples/solenoid_3d.json --output solenoid_report.html --json solenoid_result.json --vtk solenoid.vtk --csv solenoid.csv --no-open --pure-python
```

You can open the generated reports as ordinary local HTML files. Read-only example reports are already included in `sample_results/`. `START_HERE.html` links them.

## Implemented

| Area | Capabilities |
|---|---|
| Workspace | Project tree, material/winding/geometry inspectors, editable JSON, undo/redo, browser-local draft where permitted, project JSON import/export |
| Geometry | 2D rectangles/convex polygons and 3D cuboids, guided core/winding inputs and dimensions in mm, 2D drawing/movement on a 0.5 mm grid, last-box-wins overlap priority |
| Meshing | Interfaces fitted exactly to box/winding coordinate planes; triangles in 2D, conforming Freudenthal tetrahedra in 3D; mesh overlay and axis-aspect diagnostics |
| 2D physics | Planar Az magnetostatics, linear isotropic permeability, reversible nonlinear tabulated B-H curves, positive/negative stranded conductor sections |
| 3D physics | Linear isotropic magnetostatics, lowest-order first-family Nédélec edge elements, explicit tree gauge, closed rectangular sheet-coil excitations around z |
| Results | Elementwise B/H, 2D Az contours, 3D volume arrows, 3D flux paths, core field surfaces and cutaway, slices, element probes, magnetic energy, region mean/peak B and volume, winding flux linkage |
| Circuit quantities | Linear self/mutual inductance matrix from separate unit solves; coupling and two-winding short-circuit input inductance |
| Studies | Three global mesh levels; up to 12 current sweep values; tables and energy plot |
| Exchange | Self-contained HTML report, full result JSON, CSV, VTK, PNG view with metadata |
| Solver controls | Background worker, status log, cancellation, convergence failure rejection, energy and reciprocity checks |

### Winding definitions matter

**2D:** Each circuit has signed current I and positive/negative conductor regions. Generated regions carry explicit turn weights: a single-turn side has n=1 and a block has its section turns. Jz=±nI/A in each region. The weights on each polarity separately sum to the series circuit turns. Legacy models without explicit weights distribute total ±NI by aggregate side area. The solver requires both sides. Flux linkage and total energy include the model's out-of-plane stack depth. This planar model omits end effects.

**3D:** A winding window describes the area enclosed by ideal rectangular current loops in x/y, with turns distributed uniformly over its z height. It is not the copper volume. The source potential is `T=(0,0,NI/h)` inside the window; `J=curl(T)` produces closed current sheets on its lateral faces. This release does not model finite wire thickness, copper losses, resistance, skin/proximity effects, or general winding paths.

### Material data

Linear materials use relative permeability `mu_r >= 1`. For 2D nonlinear analysis, add `bh: [[B_T, H_A_per_m], ...]` starting at `[0,0]`. Both columns must increase strictly, with differential permeability at least mu0. The data are piecewise linear in H(B). Above the last point, differential permeability is mu0. Energy is integrated as `integral H dB`; it is not assumed to equal `B*H/2`. The included nonlinear ferrite curve is **illustrative**, not vendor data. No hysteresis or core-loss law is included.

### Boundary, geometry and accuracy limits

- Outer boundary is `Az=0` in 2D, or `n × A=0` in 3D: zero normal magnetic flux. It is not an infinite open boundary. Increase the air-domain dimensions and repeat to quantify truncation effects. Geometry coordinates are absolute and are not rescaled when the domain changes.
- Geometry is limited to 2D rectangles/convex polygons and 3D axis-aligned boxes. Curved 2D turns/toroids are faceted. No STEP/DXF/STL import, curved 3D CAD, Boolean solid kernel or general-purpose CAD mesher is implemented.
- Meshing is global and interface-fitted. Linear 2D supports residual-guided local refinement with an uncalibrated indicator; other modes still use global meshing. A fitted narrow gap can still produce poor element aspect ratios. Mesh diagnostics and an energy trend are not an accuracy certificate.
- P1/lowest-order fields are unsmoothed, piecewise constant per element. Corner peaks can be singular and need not converge pointwise.
- 3D is linear only. Linear 2D AC/eddy currents are now available as documented above. No transient, hysteresis/core-loss, permanent magnet, force/torque, motion, axisymmetric, electrostatic or thermal solver is included.
- Input limits protect this standard-library implementation: 1,200 2D regions / 80 3D core boxes, 16 electrical windings / 32 3D sheet sections, up to 240 total individual 2D turns, 46,000 triangles / standard 44,000 or explicitly selected extended 120,000 tetrahedra, plus node limits. Performance depends on mesh/material contrast and your laptop. This is not a large-model HPC solver.
- Native browser layout and the actual OS file picker have not been tested in this execution environment. A DOM/canvas smoke harness exercised the frontend handlers and actual 2D/3D rendering. Native browser verification remains a release limitation.
- Version 0.1 project JSON used direct current-density regions and has a different schema. Use the current examples/schema; there is no automatic migration of arbitrary old models.

## Tests and evidence

```text
python -m unittest discover -s tests -v
```

All tests use Python's standard library. If NumPy/SciPy are already available, an optional sparse matrix-vector multiplication accelerates the same PCG algorithm; the application never installs them. To verify the package-free execution path:

```text
python studio.py --pure-python --project examples/solenoid_3d.json --no-open
```

Set environment variable `MAGNETICS_PURE_PYTHON=1` when running the test suite to force the standard-library path. The delivered validation log records that run. See `docs/VALIDATION.md` for manufactured solutions, the independent Biot-Savart comparison, consistency tests and what they do **not** establish.

## Project map

- `studio.py`: command-line launcher and loopback GUI server.
- `engine/mesh.py`: fitted triangle/tetrahedron mesh generation.
- `engine/planar.py`: linear/nonlinear planar FEM and B-H Newton solve.
- `engine/spatial.py`: 3D edge-element assembly, gauge and sheet sources.
- `engine/sparse.py`: symmetric constrained Jacobi-preconditioned CG.
- `engine/analysis.py`: winding matrix, integral checks, sweeps and refinement.
- `engine/project.py`: project validation.
- `engine/export.py`: HTML/CSV/VTK exports.
- `web/`: local workspace frontend, no CDN dependencies.
- `tests/`: numerical and HTTP integration tests.
- `docs/`: equations, validation and development roadmap.

No background development continues after this delivered session ends. The source and roadmap are provided for further development.

## Version 0.3: 3D solid-model view — 26 October 2026

Select **3D solid model** in the viewport. Rotate by dragging, pan with Shift/right drag, and scroll to zoom. Touch users can drag and pinch in the standalone viewer. Presets provide isometric, front, side and top views. Select a solid to inspect/edit its source properties. Ferrite opacity, a capped Y cutaway, hiding/isolation and separated core halves make internal parts visible. OBJ exports the original assembled display geometry in mm.

The view renders the actual rectangular material occupancy, including last-box-wins air cutouts. It is an original CAD-style display, not a STEP/B-rep CAD kernel. Copper volumes are display envelopes around the existing mean-radius sheet sources; no finite-copper physics, leads, bobbins, strands, fillets or mesh changes are implied. Editing radial display build affects the envelope only. The CLLC example defines 3.5/7/3.5 mm builds from the case specification.

The numerical solver is unchanged. The optional built-in-only Node developer check is `node tests/cad-geometry.test.cjs`. It verifies closed/cut ring volume, box subtraction, picking, depth ordering, visibility, exports and unchanged source coordinates. A DOM/canvas harness also exercises the app handlers. Native browser layout and OS picker verification remain outstanding.

## View the actual 3D transformer field

Open **CLLC_Transformer_3D_Field.html** directly in a browser. It includes the existing 27,540-tetrahedron CLLC nominal-flux solution; Python and a new solve are unnecessary. Default display: transparent transformer context, B-directed paths and volume arrows. Rotate with drag, zoom with scroll/pinch, pan with Shift-drag. Enable **Core field surface** for raw element |B| colours, **Cutaway Y** to see an interior section, or **Core + air** to include surrounding fields. Choose H to colour by |H|; paths always follow B, and in these isotropic models H has the same local direction. Arrow lengths are equal; colour carries magnitude. **Save PNG** captures the current view.

In the editable application, select **3D field volume** after solving. Its **Open solved JSON** control also loads a stored 3D `*_fields.json` result, including mesh, geometry and fields. Editing geometry/materials/windings invalidates the loaded field. The separate **Rotating field slice** explicitly remains one plane.

Paths are approximate normalized midpoint integrations of the unsmoothed tetrahedral B field, terminated at boundaries, weak fields, detected revisits or a finite step budget. They are visualization guides, not flux tubes or an additional solve. In particular, do not infer flux/energy from seed count or a saturation margin from this coarse local mesh. Surface colours are not averaged across interfaces. Winding solids remain display envelopes of ideal current-sheet sources.

## Desktop distribution target · 26 October 2026

The IT-installation constraint has been removed. The next product target is a Windows executable with bundled Python/dependencies and OpenMagnetics adapters; see [the reuse and packaging plan](docs/DESKTOP_OPENMAGNETICS_PLAN.md). This archive remains the v0.8 Python source release; no .exe, native desktop shell or OpenMagnetics integration is included yet. This requirements revision does not change the numerical code or its verification status.

## Optional OpenMagnetics core bridge · Task P001

Real external component calculations and core-only CAD are available through tools/openmagnetics_core.py, using separately installed pinned development dependencies. The primary GUI/FEM solver remains unchanged. See [setup and limitations](docs/OPENMAGNETICS_DEV_SETUP.md), [backend ownership](docs/ARCHITECTURE_OWNERSHIP.md) and [technical report](docs/reports/Task_P001_OpenMagnetics_Bridge_Report.html). This is source-form v0.8 + P001; no application executable is generated.
