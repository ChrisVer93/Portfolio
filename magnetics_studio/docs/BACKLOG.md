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

# Current checkpoint — v0.9.36 / S007, 27 November2026

Actual final source profile:45 independently audited modules,259 Python passed,21 optional native checks skipped,zero failed/error/unverified; independent final-source audit passed. New native focused methods2pass; existing native regression5pass1core-CADskip; final DOM/native HTTP order3, source CLI, exact old/default2D3D comparison,105originalJavaScript and genuine WebAssembly checks pass. Two packaging metadata tests pass. Separate counts overlap discovery and are not summed. Runtime GitHub commits e0654ad2eea74afae048e76ffa4be2af6480997d and 4f0e7afe26de0f88c0e51e31e97648b608d50fa1:13unique matched runtime/build/test blobs, sequential current-head/blob guards,zero unrelated changes.

Actual source-specific Pages run46055946284(attempt2) and frozen Windows run46055946298 passed. The first Windows run correctly blocked release on missing frozen OCCT metadata lookup; exact DLL collection and bundle-relative RECORD fixed it without changing native physics or guards. The Pages first attempt passed browser checks but hit transient deploy artifact visibility and passed on rerun. Windows executes actual native order3, invalid two-pass rejection and accepted field/job retention alongside adviser/cancel/export. This is hosted-runner preview smoke evidence, not permitted clean Windows10/11 offline/no-Python-installed or full physical release qualification. Release: https://github.com/ChrisVer93/Portfolio/releases/tag/magnetics-4f0e7afe26de. Exact source/every added executable line, hashes, equations and full actual logs: S007 report (265lines17files);3551prior files preserved byte-identically.

Bounded native higher-order linear3D magnetostatics is now selectable in original Analysis controls, protected HTTP/API and source CLI --hcurl-order0/2/3. Default0/planarH1 are unchanged. Orders2/3 require exactly1mesh pass; invalid orders/pass combinations reject in pure server preflight without replacing accepted job/field. Actual45000space-DOF/cell/240sworker limits remain. Native energy/matrices/direct API probes use the real selected space; original viewer/peak/region/field exports retain centroid samples, explicitly labeled in GUI/warnings/machine-readable fields.representation. Higher-order adaptation/continuous high-order export are not qualified. Browser reference remains WebAssembly-only; native orders require desktop compiled libraries.

Nine real production worker cases preserve exact unit air-sheet geometry/probes and actual mesh SHA within each order triplet. On627tets, maximum three-probe free-space discrepancy48.686%→3.524% for order0→3; on1998tets order3worst2.354%; enlarged2331tet case2.237%. These are unqualified illustrative air/ideal-sheet cases, not a full transformer or Maxwell benchmark. One coarse probe agrees better than its finer value; do not infer monotonic point convergence or an accuracy bound. Different-air cases also change exterior topology/size. Same-current electrical keys/materials/source/boundary/regularization and physical guards are preserved. No finite copper/core/terminals, loadedCLLC or nonlinear/AC is added.

Actual real native default-order2D/3D complete-result bytes match the preceding source after excluding only elapsed time and newly added descriptive order metadata. New source-only transactional guards and native field/matrix tests passed, as did genuine DOM/native HTTP control and actual source CLI reproduction. An initial --target native install failed import before solving(KeyError:tkernel); a normal isolated native environment corrected library discovery without weakening pins/guards. Earlier source-profile evidence predates centroid representation/metric labeling and is not credited to final source. Final complete source-bound regression and successful Pages/Windows outcomes are recorded above and in the separate S007 report.

See docs/NATIVE_HIGHER_ORDER.md, sample_results/native_order_s007/ and docs/reports/Task_S007_Native_Order_Report.html for exact code/every new executable-line explanation, equations/units/models/limits and actual logs. All historical reports/evidence are retained. Latest user permits source-specific DEVELOPMENT executables; final clean permitted Windows10/11 offline/noPythoninstalled, complete redistribution/data-rights and physical/commercial qualification remain pending. Canonical identity/version and GitHub commit/blob guards remain mandatory; preserve unrelated portfolio/LossLab. SourceZIP remains ZIP_LZMA, use Python extraction; Explorer remains unqualified.

NEXT: broader native source/p/mesh/domain/observable qualification and high-order recovery/display/export before adaptation, joined finite winding/return/core, matched adviser/FEM, native nonlinear/AC/fullCLLC. No commercial parity or continuous execution promise. Earlier checkpoints follow.

# S006 verification checkpoint — 26 November2026; runtime remains0.9.35

Added independent point-versus-cell reference decomposition and actual nested-mesh repeat. Three final750/6000/48000tetrahedron solves at fixed1m exterior show centre11.159→3.210% and off-axis32.886→6.672% disagreement from factor2→4. Fine cell residuals2.712%/5.891–5.898% remain after comparison with the matched free-space cell mean; sampling differences1.606%/1.348–1.367% are vector components, not additive scalar error percentages. Fine volume-cubature change<=0.043924%; empirical only. Fine expanded-domain comparison remains pending. No unique source/assembly-defect attribution or physical accuracy certification. Direct48kQA explicitly uses existing extended mesh budget, not the GUI24kstudy limit. No runtime/test/build/PDE/material/mesh/source changes; no new app/executableversion. Previous256pass20skipprofile is historical, independently audited unchanged bytes, not rerun today. Preliminary coarse-cubature runs/code/logs remain labeled separately. Full exact code and every added line, equations/units/source/boundary/gauge assumptions, actual vectors/logs and limitations: docs/reports/Task_S006_Cell_Field_Verification_Report.html, verification/verify_cell_projection_s006.py, sample_results/cell_projection_s006/.

NEXT: matched higher-order/native field and source/observable studies with expanded-domain repeat before a production correction; preserve all physical/Maxwell/hardware/clean-Windows qualification limits. Earlier entries follow.

# S005 verification checkpoint — 25 November2026; runtime remains v0.9.35

Independent free-space Biot–Savart sheet-current local-field verification now records four actual reference3D solves (750/6000/4374/34992tetrahedra). Fine-mesh centre discrepancies11.16–11.23%, off-axis32.89–33.09%; maximum independent quadrature refinement change0.004758%, with a separately evaluated centre expression check passed. No design/accuracy qualification is inferred. Direct34992-cell QA exceeds GUI port-study24k ceiling; no production budget changed. No runtime/build/test/physics files changed; previous256passed20skipped profile remains historical, not rerun today. See verification/verify_sheet_field_s005.py, sample_results/local_field_s005/ and docs/reports/Task_S005_Local_Field_Verification_Report.html for every added executable line, exact models, actual vectors/logs, equations/units/boundaries and limitations.

NEXT: isolate persistent local-field discretization/source representation errors via further mesh/order and independently sampled field studies; retain prior working runtime and all existing physical/Windows qualification limits. Earlier entries follow.

# Current checkpoint — v0.9.35 / S004, 24 November2026

The separate S004 report explains all220added/replacement executable/declaration lines across17files. All3402protected prior files, including83prior report HTML/evidence files, remain byte-identical; original PDE/material/source/sparse kernels are unchanged.

Verified publication: Pages45465471831/job138699124831 and Windows45465471823/job138699125137 both SUCCESS on runtime commit93ba15717c15802bf80249b6aa948545d41d2ff3. Actual native Chromium interval-study/download and exact frozen interval-study/adviser/cancel/export checks passed. Windows DEVELOPMENT ZIP: https://github.com/ChrisVer93/Portfolio/releases/download/magnetics-93ba15717c15/MagneticsStudio-Windows-x64.zip (268049991bytes; SHA2561932a27d977e053b3db918717ebb164d92fa688882848e1c747908a273733a57). Final clean-Windows and physical/commercial qualification remain pending.

Actual final qualification:43independently audited modules,256Python passed,20optional native FEM/CAD checks skipped,zero failed/error/unverified. Three new focused methods also passed separately in pure Python (counts overlap discovery); all105existingJavaScript checks and genuine WebAssembly interval-study/field-retention checks passed. Source CLI independently reproduced all4spatial project/mesh hashes and full measurement records. Both tested ordinary2D/3D fixture result bytes match v0.9.34 exactly after excluding both elapsed timings. Runtime GitHub commit93ba15717c15802bf80249b6aa948545d41d2ff3:14exact matched blobs,13existing guards,zero unrelated changes.

The original Inductance port study now offers **Every fitted interval**: explicit dyadic1/2/4 subdivision of every fitted core, gap, winding and exterior interval. Fine simplices remain inside coarse simplices; every original plane, material-tag area/volume and physical source is preserved. The ordinary mesh path is preserved; both tested2D/3D fixture fields are exact against v0.9.34 after excluding only both elapsed timings. Shared mesh-mode/factor metadata and full mesh-hash checks reproduce the actual refined solve. Old API requests without mode retain target behavior; UI/CLI default to interval. UI, source CLI and genuine browser/frozen tests use the same reference physics. No new runtime dependency.

Actual planar air1:286→1144→4576triangles, Lshort119.418337→134.337963→138.564143µH (last3.050%change). Spatial air2:1350→10800tetrahedra,67.703977→127.613812µH (46.946%change). Fine spatial air1→2 changes128.143505→127.613812µH (0.413%). These remain coarse unqualified models; air sensitivity does not bound mesh error. Uniform refinement keeps aspect ratios and does not complete adaptive refinement/quality optimization or physical/Maxwell validation. Same ideal planar paired currents/spatial sheets, linear materials and closed exterior boundary. No finite transformer copper, loaded resonant network or native nonlinear/AC is added.

Exact algorithm, PDE/source/boundary/units/assumptions, reproducible real crossed cases and exhaustive source/per-line report: docs/INTERVAL_REFINEMENT.md, sample_results/interval_refinement/, docs/reports/Task_S004_Interval_Refinement_Report.html. All historical reports/evidence are preserved. The first focused command lacked source PYTHONPATH and failed import; the first whole-result equivalence comparison omitted nested solver timing and failed on timing only. Both failures remain explicit; only corrected complete/source-bound evidence is credited.

Latest22November override permits DEVELOPMENT executables and GitHub publication; final clean permitted Windows10/11 offline/noPythoninstalled and complete physical/commercial qualification remain pending. Fixed app https://chrisver93.github.io/Portfolio/tools/magnetics-studio/ ; preserve unrelated portfolio/LossLab work, current canonical identity/version and GitHub commit/blob guards. SourceZIP remains ZIP_LZMA with Python standard-library extraction; Explorer extraction remains unqualified.

NEXT: adequate source/p/order/domain/local-field accuracy, measured joined finite winding/return/core, matched adviser/FEM model conventions, native nonlinear/AC and full CLLC; genuine Maxwell/hardware references and complete redistribution/data-rights audit remain open. No claim of commercial parity or continuous execution. Earlier entries below are historical.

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

NEXT: construct a conforming tagged mesh and qualify a DC conduction case with analytical resistance, current and power balance before magnetic coupling. Remaining conductors, physical insulation, external returns, independent Maxwell benchmarks and final Windows qualification remain pending.

Earlier entries are historical.

# Current checkpoint — v0.9.20 / P002D4, 13 November 2026

The additional `native_bobbin_assembly: true` option requires the single-turn option and all three limbs wound. It adds a detached full native coil to `coil_geometry.native_bobbin_assembly`. Global windows follow native centre/right/left column order. The complete saved CLLC assembly passed the pinned native section/layer fit API with this mapping. Setting all sections to window zero failed. These nominal geometry checks leave physical clearances, measured CAD and FEM copper and terminals to separate qualification.

Opt-in native_single_turn_orientation applies the overlapping orientation only to local bobbin layers with exactly one physical turn. The three saved CLLC views now pass the PyOpenMagnetics 1.7.35 fit call with this option. The baseline centre fit still returns false. Complete assembly data, six independent windings, fourteen sections, 36 packed rows and 51 turns retain their original geometry and order. The earlier exchange packet exports byte-identically.

Both builders restore the source exactly. A nonzero planar comparison returned identical field arrays and 4.5529154174823174e-5 J on 3330 triangles. The full native assembly passed the nominal fit check with the explicit global mapping. Physical clearance and terminal-field qualification remain open.

NEXT: match physical CAD and field regions for finite copper with returns and terminals. Maxwell comparison and final clean-Windows qualification remain pending.

Earlier entries are historical.

# Current increment — P002D3 / v0.9.19

Delivered optional local MAS coil and bobbin fit views for each wound limb of the saved CLLC. Native readback preserves all assignments and accepts both outer views. The centre view has a native fit discrepancy against Studio's nominal bounds check. Original assembly geometry and winding order are retained.

Next acceptance: reconcile the native centre fit and qualify whole-assembly window handling, including matched physical CAD/core/insulation and conductor geometry. Finite copper, terminals, native nonlinear/AC, commercial benchmarks and Windows remain open.

Earlier entries below are historical.

# Current increment — P002D2 / v0.9.18

Delivered optional processed MAS bobbin geometry and validated winding-window zero association for symmetric rectangular E-core middle-limb sections. Native nominal-window calculations and fit on the four-turn foil model, both-builder restoration and preserved 51-turn CLLC geometry-only exchange passed.

Next acceptance: qualify the native multi-limb bobbin/window association and match those windows with measured CAD/core/insulation geometry before solving finite copper with returns and terminals. Nonlinear/AC, commercial benchmarks and final Windows packaging remain open.

Earlier entries below are historical.

# Current increment — P002D1 / v0.9.17

Delivered limited source-bound MAS section, layer and turn projection for rectangular E-core recipes. The existing CLI and HTTP routes accept the opt-in. Both builders preserve winding identities and interleaving. Actual native layer reading and resistance consumption of turn lengths were checked on the six-winding fixture.

Next acceptance: map the Studio section limbs to measured native core and bobbin winding windows. Verify both-dimensional cuts, geometry, clearances and materials against the exact CAD bodies. Then mesh tagged finite copper with returns and terminal faces. Native nonlinear/AC, commercial benchmarks and final clean-Windows qualification remain pending.

Earlier entries below are historical.

# Current increment — P002C2C2D / v0.9.16

Delivered limited:source-bound planned chain inspection and actual native verified end binding;complete four-primary-turn/two-section STEP around an independent interleaved secondary. Partial/disconnected subsets and all untouched windings remain explicit. UI/API/CLI preserve source/job/field state. Planned connectivity and native contact are separate;neither is a FEM/network solve.

NEXT:native MAS geometric layer/turn consumption,matched component mapping,bend/litz policy,bobbin/curved-core and CAD-to-field association;then finite solved copper/returns/FEM terminals and qualified native nonlinear/AC. Existing51turn/14layer/6independent winding identity and workflows remain authoritative. FullP002,independent references and final Windows packaging are pending. No executable before feature completion.

Earlier entries below remain historical.

# Current increment — P002C2C2C / v0.9.15

Delivered limited rectangular-foil joined CAD with exact source/cut association,profile-aware circumcircle bounds and actual full-cap orientation rejection. Native/CLI/API/UI and retained fields qualified per separate report. Round behavior retained. Broader section/bend/litz/MAS and finite solved copper/FEM terminals remain NEXT;P002 and the stationary programme are incomplete. No executable before final feature completion.

Earlier entries below remain historical.

# Current increment — P002C2C2B / v0.9.14

Delivered limited: explicit same-owner consecutive bare-round joined STEP geometry; exact source/cut binding, graph/path guards, actual transferred cap contact/fusion/exposed-face/volume/bounds/isolation checks; UI/API/CLI and preserved ideal-sheet fields. The physical assembly replaces original selected pieces and keeps them separately as reference inputs. No FEM terminal or finite-current solve. See TURN_LINKS.md and the separate P002C2C2B report.

NEXT: broader explicit section connections,foil/litz and qualified bend geometry;native MAS layer/turn consumption;complete bobbin/curved-core/CAD-to-field association. Then finite solved copper/return/terminal sources and qualified native nonlinear/AC. Preserve51turns/14layers/6independent windings and original material/digitiser/gap/container/interleaving workflow. P002,independent commercial references and final Windows packaging remain pending. No executable before feature completion.

Earlier backlog entries below retain historical scope/status.

# Durable development backlog — v0.9.13 checkpoint

This source candidate is internally tested for the scopes below. Full FEMM/commercial stationary capability coverage is unfinished. No native Windows or commercial-reference test is claimed. Keep all historical task reports and refresh canonical file metadata before the next guarded update.

| Work item | State | Next acceptance evidence |
|---|---|---|
| 001: custom adaptive linear 2D | Delivered limited | Matched independent reference; nonlinear/matrix adaptation remains open |
| 002: planar linear AC/eddy current | Delivered limited | Existing finite-domain analytical benchmark; skin-depth/impedance refinement and commercial correlation open |
| P001: OpenMagnetics core bridge | Delivered limited | Actual Lm/DC/core STEP-STL checks; full component mapping not delivered |
| B001: established FEM/mesher adapter | Delivered linear pilot | Real Netgen/NGSolve 2D/3D, local refinement, physical consistency and GUI checks; all saved examples still pass/budget limited; no native AC/nonlinear capability yet |
| S001: inductance sweep curves | Delivered limited | Actual 2D/3D current/AC postprocessing and UI checks; tangent matrices, native sweeps, isolated AC multiports and magnetising/leakage separation remain open |
| F001: source and electrical-port integrity | Delivered limited | Legacy series migration, independent stable IDs, same-current checks, static/AC guards and real 2D/3D/HTTP regressions. Native integration not rerun without pinned packages; no new physics or P002 completion. |
| U001: material digitiser workspace | Delivered | Real browser responsive/file/calibration/edit/session/export/material checks; other browsers/Windows and OS clipboard/drop delivery remain unverified |
| P002A: checked MAS functional/signal exchange | Delivered limited | Native coil/optional operating-point subdocuments, strict restore, both builders and real field consistency. API/CLI only; no matched CAD or arbitrary MAS import. |
| P002B1: checked rectangular field-model STEP export | Delivered limited | Native reimport/topology/units/volume/gap/source checks; Analysis/CLI, real HTTP/DOM/cancellation. Not full MAS/manufacturing CAD or new field solve. |
| P002B2: checked faceted planar field CAD | Delivered limited | Actual individual-turn/annular-facet STEP, source-basis/mesh/material/holes/units checks and native UI/CLI; not closed-turn or general curved 3D CAD. |
| P002C1: editable MAS EE shape/gaps | Delivered limited | Actual native shape/gap edits rebuild both dimensional models; preserved six windings/fourteen layers; fields/matrix, schema, MVB nominal CAD, UI/API/CLI checks. Not full native core assembly/material/coil geometry. |
| **P002C2C2B: leads/connections and common OpenMagnetics geometry** | **Next; P002 incomplete** | Same core/material/gap geometry and winding identities, units, turns, polarity, layer/interleaving order, insulation and operating waveforms round-trip through MAS/OpenMagnetics and both dimensional builders. CAD/field geometry must measurably match. Preserve six independent electrical windings/fourteen layers. |
| P002C2A: editable material points | Delivered limited | Actual MAS point schemas, real linear 2D/3D and reversible nonlinear 2D response, source/region/provenance binding and Material-step/API/CLI preview. No full MAS material, catalogue, loss/thermal interpolation or nonlinear 3D. |
| P002C2B: closed-turn CAD association | Delivered limited | Real round/foil and litz-envelope STEP solids, original51turn/14layer/6winding identity, conditional sleeves, reimport/volume/bore and collision checks. Not connected/solved copper, full bobbin, leads, native MAS winding geometry or manufacturing qualification. Saved full-height sleeve inference is rejected on overlap. |
| P002C2C1: explicit bobbin ring segments/flanges | Delivered limited | Actual user-dimensioned source-bound SI packets, empty draft/editor/save, checked native STEP, small segment/shared flange and saved51-turn local segment. Native core/turn collision rejection; no inferred complete bobbin, electrical connection, manufacturing clearance or solved dielectric/copper.155-case intact profile150passed5skipped,105JS and actual DOM/HTTP/native checks. |
| P002C2C2A: slit-turn geometric terminal faces | Delivered limited | Actual source-bound SI cuts and transferred native one-solid/bounds/volume/face/occupancy checks; foil,round and saved litz-envelope cases. UI/API/CLI and exact field retention. Not leads,connected winding,FEM terminals or finite solved copper.162-case audited profile157passed5skipped;105JS and actual new/prior DOM/HTTP/native checks. |
| Q001: supervised verification evidence | Delivered limited mitigation; root cause open | Isolated module receipts/exit codes, source/log/profile hashes, pause/resume, POSIX writer locking and actual failure injection; full isolated suite executed. Earlier long-run cause, monolithic native profile, Windows and hard-parent-death cleanup remain unqualified. |
| Q002: verification-file integrity investigation | Mitigations delivered; historical cause open | Protocol2 parent-owned pipe/EOF/byte cap, file fsync, final/resume/read-only evidence audit. One intact19-module profile143passed5skipped; actual descriptor/late-corruption and field tests. Old rejected records exact; broader native-tree/Windows/power-loss and historical-cause investigation remain open. Programme next P002C2C. |
| B002: solved CAD and source terminals | Pending P002 | General curved core/bobbin/turn solids, CAD repair/mesh association, finite copper/return/terminal sources, local physical-field and air-domain convergence; explicit source validity limits |
| 003: native 2D nonlinear/AC and adaptive impedance | Pending | Newton/material energy checks; explicit conductor-current constraints; skin-depth/impedance/Joule-loss refinement; multiport/passivity/current/power/analytical checks |
| F2D: full FEMM magnetic coverage inventory | Pending | Release-specific planar/RZ, material/magnet/anisotropy, boundary, winding/circuit, meshing, force, scripting/postprocessor matrix; matched reproducible references |
| B003: nonlinear 3D | Pending | Reversible B-H curl formulation, gauges, Newton robustness, energy and local-field/refinement benchmarks |
| B004: AC/eddy-current 3D | Pending B002 | Conduction/field potentials, terminals, multiply connected conductors, complex impedance/loss, skin-depth adaptation and current/power checks |
| C001: actual field/circuit transients | Pending | Shared independent winding network, voltage/load-driven sources, time-step/energy/power convergence; stationary geometry only |
| L001: core/litz/material losses | Pending | Explicit assumptions and waveform/temperature data; separate OpenMagnetics estimates and FEM-resolved losses; independent checks |
| E001: electrostatics/capacitance | Pending | Defined electrode terminals, dielectric laws, capacitance conservation/symmetry and field benchmarks |
| T001: thermal coupling and stationary forces | Pending | Conservative EM-to-thermal source transfer, temperature iteration, thermal/force benchmarks; no motion |
| V001: independent FEMM/Maxwell/COMSOL/Flux correlation | Pending actual reference files/executables | Identical geometry/material/source/boundary conventions, independent mesh/domain convergence, real recorded results; never fill reference slots with invented outputs |
| D001: final Windows executable | Deferred by user | Only after final feature completion; build and qualify the exact package on a clean supported Windows host, offline, without Python on PATH; licence/data audit complete |

Continue in concrete tested increments. Local recovery indicators, exact current scaling, small residuals, power identities and attractive plots do not establish mesh accuracy or solver parity. Preserve prior working releases on verification failure.
