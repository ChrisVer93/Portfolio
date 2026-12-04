# S014 / v0.9.43 — offline cell-error and diagnostic localisation

Christian Verrecchia · 4 December 2026. This is source-only numerical qualification. No production solver, field/source/material/mesh/gauge/matrix/acceptance/recovery/residual/marking algorithm is changed. Higher native orders still require one pass. The new offline subsets never reach an application mesher, stopping rule, GUI or project-source adapter.

## Objective and physical model

S013 measured global error across a fitted material interface. S014 asks where that error lies and how much of it is captured by an offline subset carrying50percent of a diagnostic's squared metric. A globally large residual norm need not have poor ranking, and a50percent diagnostic subset need not contain50percent physical error. The comparison therefore retains actual selected indices, cell geometry and independently evaluated reference errors.

The exact same S013 physical target is used: a cube [0,L]^3 in metres with interface y=sL, s=.37; reluctivity nu1=nu0 and nu2=nu0/c in A/(m T), with c=20 or2000; impressed constant J=(J0,0,0) A/m² and continuous T=(0,0,J0*y) A/m. There is no impressed interface sheet. B=curl A (T), H=nu B (A/m), curl H=J and div B=0; tangential H and normal B are continuous at the interface. Essential exterior tangential A=0 gives a bounded artificial body-current model, not a finite copper winding, return, open-air device or CLLC operating network. Exact target fields are x-independent, so this3D tetrahedral test does not qualify general3D topology.

Actual native solves use the original HCurl2/3 formulation with nograds=True: integral[nu curl Ah·curl v + gamma nu Ah·v] = integral[T·curl v], gamma=1e-8/L² m^-2. Material boundaries are fitted before meshing. Native sparse-Cholesky, explicit polynomial quadrature12,30000cell/45000space-DOF budgets and existing independent diagnostic caps remain. Physical/source/gauge energies and free-equation/source-functional guards are unchanged. No frozen executable benchmark mode or mandatory runtime dependency is added.

## Finite Fourier vector reference

S013 supplies the independent transmission reduction: Aexact=(J0 L²/nu0*u(y/L,z/L),0,0), where -div(a grad u)=1, u=0 on the square boundary, a1=1 and a2=1/c. Let k=n*pi for positive odd n, b_n=4/(n*pi), and u_N=sum_(odd n<=N) b_n*w_n(y)*sin(k*z). Each mode satisfies -(a*w')'+a*k²*w=1, w(0)=w(1)=0, continuous w and continuous a*w' at s. Its interface value and exact integral I_n are the unchanged, independently tested tools/layered_current_reference.py formulas.

On an interval of dimensionless length l with particular value C=1/(a*k²) and endpoint values A,B,

w(t)=C+(A-C)*sinh(k*(l-t))/sinh(k*l)+(B-C)*sinh(k*t)/sinh(k*l),
w'(t)=k*[-(A-C)*cosh(k*(l-t))+(B-C)*cosh(k*t)]/sinh(k*l).

The native reference construction uses stable exponential ratios R(t)=[exp(-k*(l-t))-exp(-k*(l+t))]/[1-exp(-2*k*l)] and R'(t)=k*[exp(-k*(l-t))+exp(-k*(l+t))]/[1-exp(-2*k*l)]. Only the active fitted-material expression is evaluated. Balanced sums and Compile(maxderiv=0) retain the same function while avoiding unnecessary expression depth/derivative work; the whole repeated error/reference integrands are compiled as step sequences too. No external C++ compiler is requested.

Reference By=(J0 L/nu0)*sum b_n*k*w_n*cos(k*z), Bz=-(J0 L/nu0)*sum b_n*w_n'*sin(k*z), Bx=0. Actual cutoffs are127 and255; controls outside those two explicit cutoffs are rejected before native expression allocation. Independent direct scalar sinh/cosh sums check vector signs, units and material routing at real mapped points on both sides.

NGSolve's primary documentation describes native coefficient expressions, integration order and step-sequence compilation: https://docu.ngsolve.org/latest/i-tutorials/unit-1.2-coefficient/coefficientfunction.html (read4December2026). The physical/reference derivation is our own and the unchanged S013 analytical helper; no commercial solver result is used.

## Spectral omission and numerical integration are separate

Q_N=sum_(odd n<=N)8*I_n/(n²*pi²). Orthogonality in z and each mode's transmission weak equation give ||B_N||nu²=J0² L^5/nu0*Q_N. The omitted-mode norm is ||Bexact-B_N||nu²=J0² L^5/nu0*(Q-Q_N). The positive S013 reference uses M=4001, an analytical omitted-tail bound8/(3*a_min*pi^4*M³) and declared floating allowance1e-13/a_min. The implemented upper tail sensitivity is T_N²=J0² L^5/nu0*(Q_M_upper-Q_N_partial+floating_allowance_N).

For a cell or a union S of selected cells, let e_N,S²=integral_S nu|Bh-B_N|² J. Restriction cannot increase a norm, so the spectral-omission-only triangle interval is [max(0,sqrt(e_N,S²)-T_N)^2,(sqrt(e_N,S²)+T_N)^2]. The global tail is deliberately reused for each cell/subset; local intervals may be conservative or have zero lower endpoints. They are not fitted reliability constants.

This interval assumes the numerical e_N,S integral is exact. Actual integration is not interval arithmetic. Each cutoff is independently integrated at tetrahedral orders24 and32. Both complete cell arrays, sum of absolute cell differences divided by the higher-order total, integrated reference norm and its analytical finite-series value are retained. The benchmark rejects >2percent cell-array L1 relative quadrature change or a global spectral interval that excludes the independently known global-error midpoint. A small observed quadrature change is evidence of stability, not a proof of integration error. Declared scalar floating allowances do not prove libm/native-expression rounding bounds. All outputs and charts therefore state certified_local_bound=false.

The physical global error remains the independent S013 identity E²=2Wexact+2Wh-4Wsource, where Wh=1/2*integral nu|Bh|², Wg=1/2*integral gamma nu|Ah|² and Wsource=1/2*f(Ah) are in joules. With source/energy closure, E²=2(Wexact-Wh-2Wg); the artificial gauge term is not discarded or counted as physical magnetic energy. Assembled curl-T work is independently checked against J0/2*integral Ah_x. No finer FEM mesh is substituted for the reference.

## Offline selection and capture

The exact existing per-cell squared metric arrays are compared: S009 Set interpolation, S010 weighted HCurl projection, and S011 volume plus internal-face residual. Hh-T remains representable by the original local polynomial order; no source-representation guard is weakened. Arrays stay aligned with original mesh element iteration and separately retained actual element IDs and SI tetrahedron vertices.

For theta=.5, sort metric cells descending, breaking ties by original array index, and retain the smallest prefix whose cumulative metric reaches theta*total. Zero metrics give an empty selection. Negative, undefined or misaligned arrays are rejected. F_N=selected integrated truncated-reference error / total integrated truncated-reference error. Spectral-only capture endpoints divide the selected norm interval by the independent global E² upper/lower endpoints and intersect with the mathematical fraction range[0,1]. Numerical quadrature is still uncertified. The equal-count truncated-reference ranking is shown separately; it is not called an exact optimal-error oracle. No selected cell is refined.

## Actual checks, invocation corrections and reproducibility

From the delivered source root in the optional pinned native environment:

    python -m unittest discover -s tests -p test_local_error.py -v
    python tools/benchmark_local_current.py result.json --order 2 --maxh-m .4 --contrast 2000
    python verification/calibrate_local_s014.py

Pure tests cover deterministic bulk thresholds/ties/zero inputs, input preservation, norm triangle endpoints and independently ordered synthetic capture/alignment rejection. Native tests perform a genuine high-contrast solve with complete two-cutoff/two-quadrature cell maps, and independent finite-series vector evaluation on a real fitted material mesh. These overlap discovery; counts are not added together.

Initial probes included a call before optional native installation completed, and an attempted suite launch before its detached copy finished. Both failed before qualification and were restarted after the dependency completed; their raw invocation logs remain. An early native point check used y=.37±1e-7 m. In this concrete Netgen mesh, the locator assigned the point at y=.3700001 to the left material, although the requested coordinate was retained. An explicit material-CF observation reproduces it. The final independent point checks use offsets1e-4 m and assert material identity before comparing vectors at the same strict precision. Element-wise integration uses element-owned mapped points and does not invoke this global point locator. No general sub-tolerance point-location or application point-sampling qualification is claimed. Initial failed point/native logs remain; they are not relabelled passes.

The step-sequence compilation optimisation was independently compared with the initial successful coarse probe: the maximum absolute same-cell squared-error change was approximately5.3e-23 J. The execution service later disconnected during final audit preparation, leaving three extended case files complete and no complete fourth case file. The unchanged final source reran only that missing fourth case; partial and recovery logs remain, and no interrupted computation receives pass credit. Final qualification uses the final fingerprinted source. Actual native environment and all raw logs/maps/geometry/selection/uncertainty records are in sample_results/local_error_s014. Development helpers and optional native QA packages are not bundled runtime dependencies.

Four actual100-cell cases completed (contrasts20/2000,orders2/3). Across all12diagnostic/case comparisons, offline50percent-metric subsets selected14–19 cells and captured36.7152–46.4676percent of the integrated truncated-reference squared B error. Cell quadrature L1 relative changes at cutoff255 ranged0.000153347–0.000344084; spectral tail-norm/true-error-norm upper sensitivities0.00116026–0.00505436. These are specific numerically checked localisation observations, not certified local error bounds or refined-mesh accuracy.

Final source-bound regression:52independently completed modules,270passed,37optional native/CAD skips,zero failed/error/unverified; current working-source audit passed and both new reference/comparison modules are fingerprinted. Five focused native-environment methods overlap discovery and are not added to counts. Actual source-specific Pages run47412190117 and Windows run47412190310 passed. Windows actually executed all5local-error benchmark methods (including1actual solve/integration and1independent native vector/material-point check), the earlier S012/S013 source benchmark suites and original frozen native/adviser/cancel/export/state-retention preview checks. Runtime/build/test/verification commit5dc129081ea67e80ae58400e9031be8e24d201f7 has11 matched blobs,6existing blob guards and a current-head lease,zero unrelated Portfolio/LossLab changes. DEVELOPMENT release: https://github.com/ChrisVer93/Portfolio/releases/tag/magnetics-5dc129081ea6. All4797protected prior files and49production engine files remain byte-identical. Hosted-runner smoke is not clean Windows10/11offline/noPythoninstalled, physical/commercial or Maxwell qualification.

## Limits and next work

These are numerical localisation comparisons on a smooth, finite-domain, fitted isotropic two-material body-current model. They do not qualify practical winding-sheet singularities, arbitrary curved interfaces, open-domain tails, nonlinear materials, general3D topology, p-aware or equilibrated reliability, local certified error bounds, stopping rules or production adaptive marking. A50percent metric subset need not contain50percent error; the measured capture and equal-count reference ranking are distinct from global estimator effectivity.

Next qualify source singularities, mesh/domain dependence and p-aware/equilibrated estimates before enabling higher-order marking. Keep finite copper/return/terminal/core, matched adviser/FEM, native nonlinear/AC and full stationary workflows in scope. Genuine Maxwell/FEMM/COMSOL/Flux/hardware references, permitted clean-Windows10/11 offline/no-Python-installed launch/open/save/solve/cancel/export, physical/commercial qualification and transitive redistribution/data rights remain pending. Successful source/frozen hosted-runner tests establish development-preview scope only. No continuous execution or feature parity is promised.
