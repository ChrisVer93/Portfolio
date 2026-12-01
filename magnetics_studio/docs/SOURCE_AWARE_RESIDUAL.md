# S011 / v0.9.40 — bounded source-aware spatial residual diagnostics

Christian Verrecchia · 1 December 2026. This implements an additional native3D order2/3 diagnostic, not a new magnetic formulation, reliability theorem or adaptive-mesh controller. The original reference solvers, native0/planar defaults, S009 interpolation, S010 mass projection, source definitions, gauge, field/matrix extraction and physical acceptance checks remain unchanged. Native libraries remain desktop-only; Pages runs reference Python in WebAssembly.

## Objective and physical/source/boundary equations

S010 showed that a smaller compatible projection mismatch is not a physical error upper bound. This increment exposes a different, source-aware metric: the element curl residual and internal tangential jumps of g=H-T. It deliberately retains every prior recovery value and does not use any new value for marking/stopping. Higher-order solves STILL require exactly one pass.

For the supported linear, isotropic, piecewise-constant material law, B=curl(A) in T and H=nu B in A/m, nu=1/(mu0 mu_r) in A/(m T). The impressed winding vector T in A/m represents ideal closed-sheet currents J=curl(T), including distributional sheet contributions at its jumps. It is the existing native T source, not a new finite-copper/terminal or circuit model. Actual weak loading is

    integral[nu curl(A).curl(v)+gamma nu A.v] dV = integral[T.curl(v)] dV.

A is in HCurl and the finite exterior box has homogeneous tangential A. gamma=epsilon/L² in m^-2 is the ORIGINAL artificial gauge regularisation; its energy remains separately recorded and is not physical energy. Integration by parts gives the interior strong residual

    R_K = curl(g)|K + gamma nu A,        g=nu B-T.

R has units A/m². The compatible internal interface condition is n cross [g]=0, not n cross [H]=0 at an impressed current sheet. A normal H jump at a material interface is allowed; no trace averaging is introduced. Exterior test functions have zero tangential trace, so this essential-boundary problem adds no natural-boundary residual. This omission must not be reused for an unimplemented different boundary condition.

## Discretisation, reconstruction and metric

A separate discontinuous VectorL2(mesh,order=p), p2 or3, reconstructs the actual g inside each affine tetrahedron. Piecewise-constant nu/T and the qualified B polynomial make g locally representable. Set is local here; it does not impose continuity or alter the physical A. An independent weighted integral checks reconstruction mismatch against max(integral|g|²/nu,2W,1e-30); its square-root ratio must be <=1e-8. The method is not qualified for curved cells, arbitrary nonpolynomial source fields or nonlinear/anisotropic laws.

VectorL2 does not expose the direct curl operator in pinned NGSolve6.2.2608. The implementation uses its actual Grad matrix and the antisymmetric components (dFz/dy-dFy/dz,dFx/dz-dFz/dx,dFy/dx-dFx/dy). It adds the original gamma nu A with the correct sign. This is not a difference of cell-centre samples.

h_K is the maximum physical tetrahedral edge length, computed from actual vertices and assigned through the scalar L2 element-DOF map. On an internal face shared by K/L, h_F=(h_K+h_L)/2 and nu_F=max(nu_K,nu_L). These are an explicit diagnostic weighting convention, not a proved contrast-robust estimator. The exported arrays are

    volume_K = h_K² integral_K |R_K|²/nu_K dV,
    face_K   = (1/2) sum_internal_F_of_K h_F/nu_F integral_F |n cross [g]|² dS.

Each is in J as a SQUARED RESIDUAL METRIC, not physical magnetic energy. The one-half assigns half of each face to each cell; the global sum counts an internal face once. We separately export the raw unweighted integral sum_F integral_F |n cross [g]|² dS in A² for source accounting. Cell arrays follow exported mesh iteration using el.nr, not an assumed identity with native DOF numbering. The dimensionless diagnostic ratio is sqrt(sum(volume_K+face_K)/(2W)), where W is original operating-point physical magnetic energy. W=0 gives null; it is not a zero accuracy assertion.

Volume integrals use explicit order2(p+2)=8/10, sufficient for the additional gauge-potential polynomial degree. Facet integrals use the native paired Other trace with dx(element_boundary=True,bonus_intorder=8/10). The facet number is a BONUS order, not an asserted absolute quadrature degree; metadata distinguishes volume_integration_order from facet_bonus_intorder. Pinned-library checks independently verify constant internal jumps integrate once and that exterior contributions vanish for this trace expression. Integrate(dx(skeleton=True)) and GridFunction.Other(bnd=...) were rejected by the pinned API during development; the final implementation uses supported paired element-boundary traces. No undocumented boundary-source term is invented.

## Budgets and result integration

The additional discontinuous space is limited to45000 vector diagnostic DOFs, checked before allocating its GridFunction, size field or integration arrays. No new sparse matrix/factorisation is assembled. It is independent of original45000 solve-space DOFs, S00945000 interpolation DOFs, S01012000 projection DOFs, cell budgets and240-second cancellable isolated worker. A residual cap returns status=dof_budget_limit with null ratio and arrays while preserving the valid field, matrix, polynomials, S009/S010 values and old refinement history. The scalar diameter field adds one DOF per cell and integration arrays are additionally bounded by the admitted vector space; this is a vector-space cap, not a count of all temporary storage. A DOF cap is not a fixed memory/time guarantee; the original worker remains the outer resource bound.

New result.native_residual records source_quantity='H-T', gauge inclusion, boundary/face-size/material conventions, actual capacity and quadrature settings, separate full cell arrays and totals, reconstruction mismatch and energy normalization. The original Studies panel shows the actual method/status/ratio and limits. Standalone HTML summary omits only the large cell arrays; complete embedded/exported JSON retains them. used_for_refinement=false, calibrated_error_bound=false and equilibrated=false. The vector is not equilibrated, no reliability/efficiency constant is known and no new ratio is an accuracy percentage.

## Independent analytical diagnostic tests

Three new native test methods execute real NGSolve gradients and face integration. These are analytical diagnostic fixtures, not full application boundary-value solves or independently validated magnetic designs.

1. g=(0,0,x) A/m on a unit cube has curl(g)=(0,-1,0) A/m² and no internal tangential jump. An independent Python determinant/edge calculation gives sum_K volume(K)*h_K². Both p2/p3 volume integrals match it to11decimal places. A separate g=0, A=(1,0,0), gamma=2, nu=1 fixture gives four times that known metric, verifying gauge magnitude. A separate QA fixture uses g=(0,0,x), A=(0,1,0), gamma=nu=1: curl(g)+gamma nu A cancels, giving a volume metric below1e-22J for both orders and independently detecting an incorrect gauge sign. Continuous fields produce raw jumps below1e-23 A², excluding artificial outer-face contributions.
2. On the exactly fitted x=0.5 interface of area1m², H=(0,0,1) on the left and zero on the right, with T=H, gives g=0 and exactly zero metric. Deliberately omitting T produces a raw internal-jump integral1A² to11decimal places. nu is1/4 on the respective subdomains. The separately tested g=(nu,0,0) has constant normal B and a valid normal H jump: both orders give a ratio below1e-12. No spurious normal-H continuity condition is imposed.
3. A real original air-sheet full-matrix solve with a QA-injected residual-only DOF cap1 preserves the COMPLETE remaining result exactly after excluding only new native_residual and elapsed time, including all field/polynomial/mesh/source/material/probe/matrix/old history/S009/S010 values. A genuine zero-current solve retains nonzero unit inductance with zero metric and null ratio. The injected cap is a test-only patch, not a user control.

Existing three S009 and three S010 native methods also pass separately. Counts overlap reference discovery and are not summed. Fresh paired previous/current native2D/3D0/2/3 complete result bytes are exact after excluding ONLY elapsed time and native_residual. Historical saved solved JSON is not rewritten.

## Actual production-worker source/mesh cases

verification/verify_source_residual_s011.py executes six original production native geometry/field/full-matrix cases through the isolated worker. They use the original S005 ideal-sheet source; independent requested sizes remesh the same finite-domain model, not a nested local-adaptive sequence. Full exact projects/settings/fields/polynomials/meshes/probes/matrices/recovery/history/diagnostics are saved in sample_results/source_residual_s011/.

- Air p3/maxh0.3m:239tet,14340diagnosticDOFs, ratio2.422327087.
- Air p3/maxh0.2m:627tet,37620DOFs, ratio2.412714948.
- Air p3/maxh0.17m:738tet,44280DOFs, ratio2.215002889.
- Air p3/maxh0.14m:1998tet,119880DOFs; residual omitted above45000, valid field/matrix/polynomial retained.
- Core/coupled p2/maxh0.4m:1090tet,32700DOFs, ratio1.717496797.
- Core/coupled p3/maxh0.3m:1208tet,72480DOFs; residual omitted while the physical result remains valid.

The core is the same illustrative linear mu_r2000 bar x/y0.46–0.54,z0.25–0.75m; original1turn1A sheet x/y/z0.4–0.6m and second independent2turn-0.3A sheet x0.65–0.75m, same y/z. Equal display names do not join sources. This is not a closed-core design, finite solved copper, loaded CLLC/resonant network or qualified inductance/loss result. Existing source-work/gauge/residual/reciprocity guards run unchanged.

A separately labelled direct QA observation on the SAME actual air-coil solution compares correct H-T with deliberately incorrect H (omitted T), without changing physical assembly. Correct raw internal jump is0.497539909A²; omitted-T jump is3.597995993A². Weighted face metrics are2.576185070e-7J and1.580197690e-6J respectively; volume metric remains6.875268246e-7J because the supported T is cellwise constant. Correct/incorrect ratios are2.422327087/3.752136560. This exposes the contribution of impressed sheets; it does not prove an error bound, nor does it imply correct subtraction always reduces every arbitrary metric. Wrong-input metadata is explicitly labelled QA-only. Only the correct diagnostic is returned to the physical result.

The original native CLI, actual protected HTTP/DOM/canvas Studies and actual standalone saved-JSON/polynomial viewer checks execute the new diagnostic. DOM layout is synthetic, not native OS dialogs. Original105JavaScript checks plus76analytic polynomial assertions and genuine Pyodide0.27.7 reference2D3D/AC/export/cancel/accepted-field retention checks run. CI separately tests native Chromium and the exact frozen Windows preview; those are development smoke checks, not clean-Windows10/11 offline/no-Python-installed qualification.

## Reproduce, limitations and next work

Use pinned Netgen/NGSolve6.2.2608 in a permitted isolated native development environment. Run python -m unittest discover -s tests -p test_native_residual.py; python verification/verify_source_residual_s011.py; python verification/check_native_defaults_s011.py /absolute/previous/source. Run the full source-bound profile in a detached copy because historical tests regenerate evidence fixtures. Use tools/verify_suite.py --audit to check delivered code/evidence without rerunning tests. Native environments and QA/node dependencies are not source/runtime requirements and are not bundled in the source ZIP.

The primary API reference is https://docu.ngsolve.org/v6.2.2505/i-tutorials/unit-2.8-DG/DG.html for native Other/skeleton/element-boundary concepts. It does not establish a magnetic residual estimator or reliability theorem. The final supported API behavior and trace counting are independently tested in pinned6.2.2608.

NO true-field-error calibration for this NEW strong/facet metric is claimed. S010's eight analytical manufactured-curl cases and underestimating projection effectivities remain protected historical evidence; their nonpolynomial impressed loading is not silently passed through this locally polynomial reconstruction as if exact. Future source-oscillation treatment or a compatible polynomial-source known-solution benchmark is needed, along with mesh/domain/material/interface/singular-source calibration and reliability constants before any higher-order marking/stopping use. Residual size reduction over three requested meshes does not certify field/matrix accuracy.

Continue source-aware/equilibrated error methods, finite copper/return/terminals/core, matched adviser/FEM, native nonlinear/AC and the full stationary programme. Genuine Maxwell/FEMM/COMSOL/Flux/hardware results, full parity, final clean-Windows offline workflows and transitive dependency/dataset redistribution rights remain pending. No source, material, interleaving, electrical-group or solver acceptance condition is relaxed. Development executable publication is authorised; it does not finish the programme.
