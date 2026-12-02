# S012 / v0.9.41 — polynomial-current known-error calibration

Christian Verrecchia · 2 December 2026. This increment adds a source-only native benchmark, an independent analytical reference, pure/native regression tests and actual S009/S010/S011 effectivity observations. It does not change any field equation, source adapter, physical guard, mesh, recovery/residual algorithm or higher-order one-pass restriction. All production engine files except the browser session version string remain byte-identical. No new runtime dependency or GUI/project-source/executable benchmark mode is introduced.

## Problem and why it is needed

S011's diagnostic requires a locally polynomial g=H-T. Earlier S010 manufactured trigonometric T was not silently reused as an exactly represented source. This new case supplies T=(0,0,J0*y) A/m on a homogeneous cube [0,L]^3 in metres. Then J=curl(T)=(J0,0,0) A/m² is a constant body current and is exactly polynomial, including the required derivative. Constant scalar reluctivity nu=1/(mu0 mu_r) has units A/(m T). The default is air, nu=1/mu0, L=1m and J0=1A/m².

The current enters/leaves opposite exterior faces. It is a mathematical finite-domain body-current benchmark, NOT a closed winding/copper/return/terminal model or a CLLC device. Homogeneous tangential A=0 is imposed on all outer faces. Motion, nonlinear/AC materials and circuit/thermal/force coupling are not part of this benchmark.

The native QA solve uses the same HCurl order2/3, nograds=True, essential outer trace, sparsecholesky and explicit numerical gauge scaling as the pilot:

    integral[nu curl(Ah).curl(v)+gamma nu Ah.v] dV = integral[T.curl(v)] dV,
    gamma = 1e-8/L² m^-2,
    Bh = curl(Ah) T,        Wh = 1/2 integral nu |Bh|² dV J,
    Wg = 1/2 integral gamma nu |Ah|² dV J,
    Wsource = 1/2 integral T.curl(Ah) dV J.

Field assembly and physical energy integrals are independently overintegrated at explicit tetrahedral order12. The source functional is checked a second way against 1/2 integral J0*Ah_x dV. Their relative difference, the free-equation algebraic residual and Wsource-(Wh+Wg) balance must each be <=1e-8. A small algebraic residual alone is not an accuracy measure. Source-only QA calls do not claim application worker/cancellation qualification; the ordinary production worker behavior is retained and separately covered by existing tests.

## Analytical reference, units and truncation

Let u solve -Delta(u)=1 on the unit square in (Y,Z), u=0 on its four edges. The exact unregularised magnetic potential is

    Aexact=(J0 L²/nu * u(y/L,z/L),0,0) T m.

It is independent of x and has the required tangential trace: Aexact is normal on x faces and zero on y/z faces. Its curl satisfies the constant-current magnetostatic equation and normal B=0 at the exterior. The unit-square sine/hyperbolic series is

    u(Y,Z)=sum_m_odd 4/(m³ pi³) sin(m pi Y)
             * [1-cosh(m pi (Z-1/2))/cosh(m pi/2)].

Integrating over the square gives the dimensionless exact energy functional

    Q = integral u dYdZ = integral |grad u|² dYdZ
      = 1/12 - 16/pi^5 sum_m_odd tanh(m pi/2)/m^5.

Thus Wexact=J0² L^5/(2 nu) * Q J. Excitation polarity cancels in energy, doubling |J0| multiplies energy by4, doubling nu halves it, and cubic geometry scaling L multiplies energy by L^5. These are checked both algebraically and with fresh native solves.

For odd cutoff M, every omitted tanh/m^5 term is nonnegative and bounded by 1/m^5. The omitted sum is <= integral_M^infinity x^-5 dx=1/(4M^4), a conservative bound including even terms. The reference module tools/constant_current_reference.py is inside the runner's tracked tools source set. An initial development run was superseded after the new reference was found outside that fingerprint; final qualification reruns all modules against the relocated, tracked reference. The implementation uses math.fsum for the finite series, retains this analytical tail and adds a separately declared absolute Q allowance1e-15 for floating-point arithmetic. It does NOT use directed-rounding interval arithmetic or prove a libm tanh error bound; do not promote its reference interval to a machine-certified enclosure. At M=1001 the reference reported is

    Q in [0.03514425373878088,0.03514425373879589],
    default Wexact in [2.2081785872329927e-8,2.208178587233936e-8] J.

The independent pure test also derives the positive double-eigenfunction form

    Q = 64/pi^6 sum_m,n_odd 1/[m² n² (m²+n²)].

For finite m,n<=N, a separate union-of-strips bound is 16/(3 pi^4 N³). The positive partial sum plus this tail brackets the single-series reference at N=101. This is an independent analytical identity check, not execution of an external FEM/commercial solver or borrowed benchmark result. No external numerical values are inserted as expected answers.

## Actual field-error identity and the gauge correction

The unregularised exact solution satisfies integral nu Bexact.Bh = integral T.curl(Ah)=2Wsource for every admissible computed Ah. Therefore the actual squared physical B energy-norm error of this benchmark is

    E² = integral nu |Bh-Bexact|² dV
       = 2Wexact + 2Wh - 4Wsource
       = 2(Wexact-Wh-2Wg), when the numerical energy balance closes.

Using only 2(Wexact-Wh) would silently miss the gauge correction. The implementation uses the source-work form and both reference endpoints, never a finer FEM solution as truth. A nonpositive/unresolved lower error endpoint fails explicitly instead of clipping to zero. The relative B-energy error is E/sqrt(2Wexact). The reference interval's floating allowance and residual arithmetic are stated limitations; all observed errors here remain well resolved compared with the reference width.

This measures a GLOBAL physical field norm for this particular benchmark. It is not a certified local B/peak/inductance/matrix error and does not validate a device's material/source/boundary assumptions or an application winding model.

## Production diagnostics compared unchanged

The exact same S009 Set, S010 weighted HCurl mass projection and S011 source-aware volume/facet residual functions receive actual g=nu Bh-T from the native benchmark. Because T is degree1 and nu is constant, g is locally polynomial at the qualified order; S011's representation guard is not relaxed. Existing interpolation45000/projection12000/residual45000-vector-DOF caps remain in force. A missing projection stays unavailable, not a fabricated zero.

For each squared metric eta² in J, reported effectivity is eta/E using the known-error interval. This is distinct from the application display ratio eta/sqrt(2Wh). Neither ratio is an established reliability constant. No empirical scale is fitted, no diagnostic is substituted for Bh and no marking/stopping code is enabled. Higher orders remain one-pass in the application.

## Actual eight native calibration cases

Four independent requested mesh sizes0.4,0.3,0.25,0.2m generate80,206,399,648 tetrahedra for each order on the unit air cube. This is independent remeshing, not nested local adaptation. Each case retains all source/material/size/order/gauge settings, actual space sizes, Wh/Wg/Wsource, independent body-current work check, algebraic/source balances, analytical reference/error interval, diagnostic method/status/quadrature/cap metadata and full residual/recovery cell arrays in sample_results/constant_current_s012/.

Observed relative B-energy errors:

- Order2:12.8647823%,7.0531012%,4.5355367%,3.4949258%.
- Order3:2.8130535%,1.2366207%,0.7465967%,0.5507093%.

These are measured global errors for THIS mathematical benchmark, not accuracy claims for the application CLLC/core/copper models. Field error decreases with the requested mesh size and order here. The S011 residual norm overestimates the known field norm by approximately12.736–14.116 for order2 and21.923–22.550 for order3. It is strongly order-dependent and far from unit effectivity. This finite sample does NOT prove a general upper bound or justify calibrating all future meshes by a fitted constant.

The S010 projection underestimates error in all seven cases where its own budget admits computation. Order3/maxh0.2m exceeds the12000projection-DOF limit; its effectivity is null, while the field/error reference and S011 residual remain valid. The separate native signed/material/length case uses L0.5m,J0=-2A/m²,nu twice default,h0.2m: actual energy scales by1/16 and relative field error is retained on the matching dimensionless discretisation. This is a fresh solve, not a rescaled stored result.

Three pure analytical tests check two independent series, SI/polarity/cutoff validation and the source-work error identity/unresolved rejection. Two native test methods execute real order2/3 known-error comparisons and actual signed/material/size scaling. Native absence is explicitly skipped in the reference-only profile. Counts overlap discovery and are not summed.

## Integration and reproducibility

Run python tools/benchmark_constant_current.py output.json --order 2 --maxh-m .4 in an explicitly native source environment. The default source-only benchmark is not a new desktop GUI/API action and is not bundled as a separate executable mode. python verification/calibrate_constant_current_s012.py runs all eight cases plus the independent scaling case. python -m unittest discover -s tests -p test_constant_current.py -v runs pure tests plus native methods when available. Windows CI runs this source benchmark test before building the existing frozen development preview, retaining all original frozen native/recovery/residual/adviser/cancel/export/state-retention checks.

The pinned native engine remains Netgen/NGSolve6.2.2608. No new package is required; the reference uses Python's math library. Native environments/node QA modules/test browsers are development-only and excluded from the source archive. All existing physics/mesh/source/material/sparse/recovery/residual engine files remain exact; only the browser session version string changes in engine/browser_bridge.py. Version metadata/build recipes and source-only tests/verification are synchronized with current GitHub head/blob guards, preserving portfolio/LossLab work.

Primary mathematical context: Paul J. Atzberger's homogeneous-Dirichlet square eigenfunction notes https://web.atzberger.org/pmwiki_intranet/uploads/AtzbergerHomePage/notes_elliptic_pde_series.pdf and Alex Barnett's square Poisson spectral project https://github.com/ahbarnett/poisson-square-spectral. The present code and current-energy derivation are our own; neither external code nor external numerical results were executed or relabelled as Studio evidence.

## Limits and next work

This closes one compatible-source known-error calibration gap from S011, not the reliability/equilibration programme. Material-interface and permeability-contrast cases, practical sheet-source singularities, source oscillation, air-domain sensitivity, error localisation, p-aware weights and reliability constants remain pending before higher-order marking. The scalar square reduction is an analytically reducible 3D cube problem and does not qualify general 3D topology/curved geometry or a closed return circuit. No Maxwell/FEMM/COMSOL/Flux/hardware comparison is claimed.

Continue finite copper/return/terminals/core, matched adviser/FEM, native nonlinear/AC and full stationary workflows. Full feature parity, transitive dependency/dataset redistribution rights and permitted clean-Windows10/11 offline launch/open/save/solve/cancel/export with no Python installed remain pending. Successful hosted-runner source/frozen smoke checks are development evidence only.
