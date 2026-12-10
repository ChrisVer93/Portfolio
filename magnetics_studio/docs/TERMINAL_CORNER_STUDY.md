# S019 / v0.9.48 — finite-terminal conductor corners

Christian Verrecchia · 10 December 2026. Development QA study using the existing application DC solver; no new application PDE, magnetic source, GUI control or adaptive stopping rule.

## Objective and model

Quantify the difference between global terminal resistance and local current-density behavior for a finite homogeneous conductor with a sharp bend and real voltage terminals. The preceding S016 magnetic corner benchmark was boundary driven; this increment uses an actual conduction source with fitted equipotential contacts. This source has open terminals and no external return. It must not be fed alone into a magnetostatic solver as a closed physical current.

Let L=0.01m, T=0.002m, conductivity sigma=58e6 S/m and high-minus-low voltage V=0.001V. Extrude the counterclockwise polygon (-2L,-L),(L,-L),(L,2L),(0,2L),(0,0),(-2L,0) through z in [0,T]. The conductor volume is5L²T=1e-6m³. The interior angle at (0,0) is270degrees. The full high cap is x=-2L,y in[-L,0]; the partial high contact is y in[-0.75L,-0.25L]. The low cap is y=2L,x in[0,L]. High phi=V, low phi=0. All other exterior surfaces have zero normal current. No contact resistance, fillet, insulation conduction, heterogeneous conductivity, heating, AC displacement/eddy currents, core or external circuit is modeled.

The straight-bar control occupies x in[-2L,L],y in[-L,0],z in[0,T], with full left/right voltage caps. Its exact resistance is R=3/(sigma*T)=2.586206896551724e-5ohm and Jx=sigma*V/(3L)=1933333.3333333335A/m², Jy=Jz=0.

## Governing equations and measurement conventions

E=-grad(phi) [V/m], J=-sigma*grad(phi) [A/m²], div(J)=0 [A/m³]. On free test functions v with zero cap traces, integral(sigma*grad(phi)·grad(v))dOmega=0. The application solves a unit-voltage Laplace problem and applies signed sigma,V scaling. Terminal reaction currents count positive INTO the conductor. R=V/Ihigh=1/G remains positive for reversed drive. P=integral(|J|²/sigma)dOmega=V*Ihigh [W]. Independent tests require Ihigh+Ilow≈0 and consistent terminal/volume power. These checks measure algebraic/conservation consistency, not continuum accuracy.

Near an ideal reentrant insulating corner, separation phi~r^lambda gives lambda=pi/omega=2/3 and |J|~r^(-1/3). At a flat180degree Dirichlet/Neumann contact junction, lambda=pi/(2omega)=1/2 and |J|~r^(-1/2). These are local ideal Laplace exponents. Finite contact geometry and finite cell/probe distances are not the asymptotic limit. Sharp ideal geometry has no finite converged pointwise edge maximum, although its energy is integrable. Rounded metal/contact physics needs a separate model.

## Discretisation and algorithm

The application uses the unchanged engine.dc_conduction.solve_tagged_dc. A conductor-only integer lattice with n=4,8,16,32 subdivides every prism into six conforming Freudenthal tetrahedra. No air/isolated nodes enter the scalar solve. Each bend has30n² tetrahedra. One extrusion layer is retained. Fit high/low terminal vertices exactly; all remaining boundary triangles are insulated. Use original P1 scalar stiffness, original SciPy/SuperLU free-DOF correction and true-residual/current/power checks. Save every physical node, tetrahedron, boundary triangle, potential and raw constitutive cell J vector. Cell J need not have continuous normal traces; conservative RT0 projection is deliberately not introduced by this study.

Raw cell maxima use the full domain, a fixed r<L/4 neighborhood of the bend, and fixed r<L/4 neighborhoods of each partial-contact junction. These are empirical mesh-dependent observables, not pointwise error estimators. Axial-J norm is a cell-sample norm; all cells have equal volume. The continuum extrusion is z invariant but the3D tetrahedral P1 discretisation can introduce axial artifacts. Observed axial-J reduction is not independent thickness-mesh qualification. The refined tetrahedral spaces are not asserted nested, so no exact energy-increment identity or rigorous monotonic-error interpretation is claimed.

## Independent numerical reference

Optional Netgen/NGSolve6.2.2608 constructs a separate2D SplineGeometry mesh of the same polygon and exactly split partial contacts. Independent H1 orders2/3, high/low Dirichlet lifts and free sparse-Cholesky correction solve the planar extrusion. Thickness-scaled reaction tests yield G=sigma*T*integral(grad(phi)·grad(highlift))dA; an independent low lift checks return reaction and G=sigma*T*integral(|grad(phi)|²)dA checks unit power. The separate QA scalar budget is60000DOFs, with L/32<=h<=L; production45000mixed-DOF limits are unchanged. This is a numerical FEM reference, not an analytical exact solution or independent commercial result.

For each contact configuration, run order2,h=L/16; order3,h=L/16; order3,h=L/32. Probe finite interior rays at rho=r/L=.04,.08,.16: bend point(r/sqrt2,-r/sqrt2); partial-contact point(-2L+r,-.75L). Retain actual signed vectors. These local evaluations are mesh-sensitive and do not qualify an exact edge field. Native meshes can vary across environments; reported values belong to the actual saved runs.

## Actual fresh application solves

|Contact|n|Tetrahedra|R [microohm]|Global max J [MA/m²]|Near-bend max J [MA/m²]|Near-contact max J [MA/m²]|Axial J norm ratio|
|---|---:|---:|---:|---:|---:|---:|---:|
|full|4|480|38.897605699|2.2444025|2.2444025|undefined|0.01940329|
|full|8|1920|39.143044272|2.9139804|2.9139804|undefined|0.01292024|
|full|16|7680|39.239058946|3.7548190|3.7548190|undefined|0.00686557|
|full|32|30720|39.275903125|4.7748181|4.7748181|undefined|0.00334452|
|partial|4|480|39.253541609|2.2240334|2.2240334|1.6559008734650082|0.02389249|
|partial|8|1920|39.756832972|2.8689840|2.8689840|2.5762232644443133|0.01595392|
|partial|16|7680|40.012385984|3.8853053|3.6822423|3.885305328882451|0.00899299|
|partial|32|30720|40.135986991|5.7010804|4.6724900|5.7010804026217805|0.00485245|

## Actual independent planar solves

|Contact|Order|h [m]|Scalar DOFs|R [microohm]|
|---|---:|---:|---:|---:|
|full|2|0.000625|6005|39.290044934|
|full|3|0.000625|13366|39.295681629|
|full|3|0.0003125|53074|39.297915964|
|partial|2|0.000625|6005|40.193389035|
|partial|3|0.000625|13366|40.222584627|
|partial|3|0.0003125|53101|40.236842932|

## Interpretation and limits

Full cap: last P1 resistance increase 0.093897%; finest P1 versus finest planar R difference -0.056015%; cubic reference h-halving R change 0.005686%. Near-bend cell-peak growth exponent from n16→32 is0.346702. These are finite-mesh observations, not certified rates or error bounds.

Partial contact: last P1 resistance increase 0.308907%; finest P1 versus finest planar R difference -0.250656%; cubic reference h-halving R change 0.035449%. Near-bend cell-peak growth exponent from n16→32 is0.343607. Near-contact exponent is0.553207. These are finite-mesh observations, not certified rates or error bounds.

The closest partial-contact reference magnitude changes by8.288904% under cubic h halving. It is explicitly NOT locally converged. Straight-bar actual relative R error is5.55112e-15. Eight application bend solves, six independent planar solves and one application bar control completed. Focused five-method native-enabled tests include additional genuine bar/bend solves and signed drive/material checks; these overlap regression discovery and are not added to its counts.

## Reproduction and execution evidence

Use isolated development environments with numpy2.3.5, scipy1.17.0 and optional ngsolve6.2.2608. The reference regression profile contains numpy/scipy/jsonschema4.26.0 and skips optional native/CAD checks. Dependencies are not bundled by this study. Run with OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1:

```
python -m unittest tests.test_terminal_corner -v
python tools/benchmark_terminal_corner.py /absolute/output
python tools/verify_suite.py --output /absolute/profile --timeout 120
python tools/verify_suite.py --output /absolute/profile --audit
python verification/build_s019_report.py --preflight
python verification/build_s019_report.py
```

All actual commands and logs are retained in sample_results/terminal_s019. The exhaustive report embeds source-bound per-module logs/receipts, focused logs, study summaries, publication outcomes and full changed/new code with per-line explanations. CI runs all new focused tests before building the exact Windows DEVELOPMENT package; skip status and source identity must be inspected. Pages remains original reference Python/Pyodide and does not execute optional native conductor/CAD/adviser backends.

The unfinished9December scratch work was absent on10December. This increment was reconstructed from canonicalv0.9.47 and all credited study/test outcomes freshly executed. An initial workflow insertion matched no heading and an initial regression launch used the wrong working directory; both were corrected before the final workflow/profile. Those setup failures are not passed numerical checks. Historical reports/results and production engine equations remain byte-identical except browser version metadata. No Maxwell/FEMM/COMSOL/Flux/hardware comparison or clean-Windows10/11offline/noPythoninstalled qualification was performed. No general physical error bound, peak-current design limit, full transformer/AC solution or new higher-order marker/stopping rule is delivered.

NEXT: establish conservative finite-terminal current transfer with an explicit return, qualify source discretisation and local magnetic error on controlled meshes, and model physical corner/contact rounding before design peak claims. Continue matched whole-transformer/adviser FEM, native nonlinear/AC and the remaining stationary programme. ZIP_LZMA uses Python standard-library extraction; Explorer remains unqualified.
