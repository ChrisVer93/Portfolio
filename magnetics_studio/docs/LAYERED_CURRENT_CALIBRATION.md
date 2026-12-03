# S013 / v0.9.42 — fitted material-interface known-error calibration

Christian Verrecchia · 3 December 2026. This increment adds a source-only analytical reference and real native benchmark. It does not add a GUI source type, change a production solver, enable higher-order adaptive marking, or qualify Maxwell/commercial accuracy. All 49 existing production engine Python files except the browser version string remain byte-identical.

## Objective and physical problem

S012 calibrated homogeneous material. S013 measures the same actual global magnetic-field error with a nontrivial fitted permeability interface, without treating a finer FEM mesh as truth. The cube has SI side length L (m). The plane y=sL, s=0.37, separates constant reluctivities nu1=nu0 and nu2=nu0/c (A/(m T)); c is the right/left permeability ratio. Actual cases use c=20 and 2000. J=(J0,0,0) A/m² is impressed throughout both materials. The continuous impressed T=(0,0,J0*y) A/m satisfies curl T=J. There is no impressed interface sheet current. This is an artificial finite-domain body-current test with essential tangential A=0 on the exterior, not a finite copper winding, return path, open boundary or transformer model.

The ungauged physical target satisfies B=curl A (T), H=nu B (A/m), curl H=J and div B=0. Across the fitted internal interface, normal B and tangential H are continuous. The exact solution is A=(J0 L²/nu0 * u(y/L,z/L),0,0) (T m), independent of x. Thus the reduced square problem is -div(a grad u)=1 with u=0 on its perimeter, a=1 on 0<y/L<s and a=1/c on s<y/L<1. Continuity of u gives continuous normal B; continuity of a*u_y gives continuous tangential H. The transmitted derivative is nonzero: this does not rely on a symmetry plane with zero tangential H.

The actual native weak form retains the existing gauge: integral(nu curl Ah·curl v + gamma nu Ah·v) = integral(T·curl v), gamma=1e-8/L² m^-2, in HCurl with nograds=True and homogeneous exterior tangential trace. This is the original small L2 regularisation, not physical energy. Affine tetrahedra fit the material interface. Approximation orders are 2 and 3; each benchmark is a fresh single-pass sparse-Cholesky solve. Requested maxh values are 0.4 and 0.25 m, not guaranteed actual maximum-edge lengths. No adaptive sequence or stopping bound is claimed.

Official formulation context: NGSolve's magnetostatics tutorial gives the curl-curl weak form, material reluctivity, HCurl space and small mass regularisation: https://docu.ngsolve.org/latest/i-tutorials/wta/maxwell.html and https://docu.ngsolve.org/latest/i-tutorials/unit-2.4-Maxwell/Maxwell.html (read 3 December 2026). The following reference derivation is our own; no external solver result or copied reference code is used.

## Independent transmission reference and truncation

Expand the constant right-hand side in z: 1=sum over positive odd n of 4/(n*pi)*sin(n*pi*z). For k=n*pi, write u=sum 4/(n*pi)*w_k(y)*sin(k*z), where -(a*w_k')'+a*k²*w_k=1 and w_k(0)=w_k(1)=0. Each constant-a interval has particular value ci=1/(ai*k²). Let l1=s, l2=1-s, ti=tanh(k*li/2). Exact continuity of w and a*w' gives the shared interface value

v=(t1+t2) / [k²*(a1*coth(k*l1)+a2*coth(k*l2))].

The interval solution between endpoint values A and B is ci+(A-ci)*sinh(k*(li-x))/sinh(k*li)+(B-ci)*sinh(k*x)/sinh(k*li). Its integral is ci*li+(A+B-2ci)*tanh(k*li/2)/k. Therefore I_k=c1*l1+c2*l2+[(v-2c1)*t1+(v-2c2)*t2]/k, and the positive exact energy integral Q=integral_square u=sum over positive odd n of 8*I_(n*pi)/(n²*pi²).

The code evaluates coth via decaying exponentials to avoid large-mode overflow. Positivity follows from the elliptic maximum principle. The constant 1/(a_min*k²) is a supersolution, so 0<w_k<=1/(a_min*k²). For odd cutoff M, the omitted positive Q tail is bounded conservatively by 8/(a_min*pi^4)*sum_all_integer_n>M n^-4 <=8/(3*a_min*pi^4*M³). The default M=4001 is explicit. The reference additionally declares a floating allowance of 1e-13/a_min. This allowance is supported by numerical cross-checks but is not a formal libm/rounding-error theorem. These are not directed-rounding certified intervals.

Qlower=positive_partial_sum-floating_allowance; Qupper=positive_partial_sum+tail_bound+floating_allowance. Physical reference energy Wexact=J0²*L^5*Q/(2*nu0) J. The c=1 result is independently checked against S012's different closed square-series formula. Tests also check direct hyperbolic derivative continuity, independent composite-Simpson integration of both intervals, material-reflection invariance, cutoff monotonicity and SI/current scaling. Reference mathematics is in tools/layered_current_reference.py and is covered by the existing verification fingerprint.

## Actual error and diagnostic comparison

Define Wh=1/2*integral(nu|Bh|²) J, Wg=1/2*integral(gamma nu|Ah|²) J and Wsource=1/2*f(Ah) J. The exact magnetostatic weak equation gives integral(nu Bexact·Bh)=2Wsource, even across this fitted interface with no sheet. Consequently E²=integral(nu|Bh-Bexact|²)=2Wexact+2Wh-4Wsource. The implemented interval preserves the artificial gauge correction; if numerical closure holds, the same identity is E²=2(Wexact-Wh-2Wg). It is not replaced by 2(Wexact-Wh).

The assembled source work is checked independently against J0/2*integral(Ah_x). The free algebraic residual and physical/source/gauge energy balance must be <1e-8 before recording results. Numerical magnetic/source integrals use explicit order12 tetrahedral quadrature. Nonpositive or unresolved true-error intervals are rejected by the existing error_from_work helper rather than clipped to zero. Relative global field error is sqrt(E²/(2Wexact)). No exact local-error distribution or pointwise field accuracy is computed here.

The benchmark calls unchanged production S009 Set interpolation, S010 weighted HCurl projection, and S011 source-aware curl/internal-face residual with Hh-T. T is globally linear; nu is cellwise constant and fitted. Thus the discontinuous flux is representable by the original local VectorL2 order and the original mismatch guard stays intact. Solve budgets remain 30000 tetrahedra/45000 space DOFs; projection/residual keep their independent original caps. Missing metrics remain explicit, not zero. Diagnostic effectivity is sqrt(metric/E²), with uncertainty endpoints retained. A measured effectivity is not a proven reliability constant or efficiency theorem.

## Reproducible execution and actual evidence

From the source root in the isolated pinned native environment:

    python -m unittest discover -s tests -p test_layered_current.py -v
    python tools/benchmark_layered_current.py result.json --order 3 --maxh-m .25 --contrast 2000
    python verification/calibrate_layered_s013.py

Five focused methods passed: three pure reference methods and two methods with actual fresh native solves; these overlap full discovery and are not added to its counts. Eight calibration cases plus a fresh reversed-current/half-size/double-reluctivity case completed. The 100/399-tetrahedron meshes use 687/2420 DOFs at order2 and 1725/6308 at order3. All eight projections and source residuals computed within their own budgets.

| Permeability ratio | Order | Error at h=.4 | Error at h=.25 |
|---|---|---|---|
| 20 | 2 | 16.079454% | 7.116917% |
| 20 | 3 | 3.769555% | 1.237538% |
| 2000 | 2 | 17.327380% | 7.663599% |
| 2000 | 3 | 4.143880% | 1.351176% |

Source-residual norm effectivity ranges approximately13.421–22.907; projection effectivity0.627–0.665. Every projection underestimates the actual error, and every residual norm overestimates it in these eight cases. Higher order changes the residual scaling substantially. The signed/scaled native case preserves the expected1/16 physical energy and dimensionless relative error. Full source, reference uncertainty, numerical closure and diagnostic arrays are retained in sample_results/layered_current_s013, not replaced by a summary chart.

Final source-bound regression:51 independently completed modules,267 passed,35 optional native/CAD skips,zero failed/error/unverified; independent current-source audit passed and both new analytical/benchmark modules are fingerprinted. Focused native-environment methods overlap discovery and are not summed. Actual current-source Pages run47185625105 and Windows run47185625246 succeeded. Windows actually executed all5 fitted-interface source benchmark methods (including2native methods), the prior5 S012 source benchmark methods and the original frozen native/adviser/cancel/export/state-retention preview checks. Runtime/build/test/verification commit2d6b01084e824ca5be8ebdc68428d295443f5b3f has11 matched blobs,6 existing blob guards and current-head lease,zero unrelated Portfolio/Loss Lab changes. DEVELOPMENT release: https://github.com/ChrisVer93/Portfolio/releases/tag/magnetics-2d6b01084e82. All4649 protected prior files and49 production engine files remain byte-identical. Hosted-runner smoke does not qualify clean Windows10/11 offline/noPythoninstalled, physical/commercial or Maxwell scope.

S012 delayed CI has been reconciled on3December2026: source a794ad8077d42a17769d514cffd7a5a906179e28 passed Pages46947291913 and Windows46947291932, including all5 actual source benchmark methods and the frozen native smoke. The later documentation Pages46947695063 also passed. Its source-specific DEVELOPMENT preview is https://github.com/ChrisVer93/Portfolio/releases/tag/magnetics-a794ad8077d4 . The original S012 pending logs/report remain exact historical observations. S013 has a separate qualification record; prior success is not substituted for its current-source CI.

## Limits and next work

This benchmark closes a global-error calibration gap for two fitted isotropic material contrasts and a constant body-current source. It does not prove contrast-robust reliability, local error localisation, arbitrary interfaces, nonlinear materials, practical winding-sheet singularities, curved geometry, open-domain accuracy or p-aware adaptation. The exact reduction is a 3D cube problem with x-independent target fields, not qualification of general3D topology. Production solver/material/mesh/gauge/source/matrix/history/acceptance/refinement code is unchanged. Higher orders still require one pass.

Next qualify local/source-singularity and interface/domain cases and p-aware or equilibrated bounds before enabling higher-order marking. Continue finite copper/returns/terminals/core, matched adviser/FEM, native nonlinear/AC and the full stationary programme. Clean permitted Windows10/11 offline/no-Python-installed launch/open/save/solve/cancel/export, external Maxwell/FEMM/COMSOL/Flux/hardware, physical/commercial and redistribution/data-rights qualification remain pending. Hosted-runner source/frozen smoke alone cannot establish those claims. No continuous execution is promised.
