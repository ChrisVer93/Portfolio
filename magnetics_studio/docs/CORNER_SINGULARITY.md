# S016 — boundary-driven geometric singularity calibration

This source-only benchmark exercises the unchanged recovery/projection/residual diagnostics against a magnetic field with an integrable geometric singularity. It does not implement application boundary editing, practical finite-current-source singularities, domain expansion or higher-order marking.

## Domain, material, boundary and exact physical reference

Extrude the L-shaped cross-section `[-L,L]^2 minus {y>0,z<0}` along x from 0 to L, with L=1 m. Two glued boxes fit the re-entrant edge y=z=0. The artificial box partition carries the same homogeneous reluctivity nu=1 A/(m T), an illustrative mathematical medium rather than a qualified air/ferrite law. There is no impressed volume current J or current potential T. The boundary supplies a nonzero prescribed tangential magnetic vector potential. The model is linear at arbitrarily large B and therefore remains a mathematical idealisation, not a rounded, saturating device corner.

Use rho=sqrt(y²+z²)/L, alpha=2/3 and theta in [0,3pi/2]. The implemented angle is `atan2(-(y+z),z-y)+3pi/4`; its branch cut lies in the excluded quadrant. With q=1 T,

```
Ax = q L rho^alpha sin(alpha theta)                  [T m]
By = q alpha rho^(alpha-1) cos((alpha-1)theta)       [T]
Bz = -q alpha rho^(alpha-1) sin((alpha-1)theta)      [T]
Bx = 0.
```

These follow by differentiating Ax: By=dAx/dz, Bz=-dAx/dy. The polar Laplacian of rho^alpha sin(alpha theta) vanishes away from the edge; curl(H)=0 and div(B)=0 in the physical weak solution. The wedge rays have Ax=0. The x-end potential is normal to the end faces and has zero tangential trace. Far faces receive the interpolated exact tangential trace. B scales as rho^(-1/3), so the field peak is unbounded at the edge. No finite peak or pointwise convergence there is claimed. The energy density is integrable: its radial integral is proportional to rho^(4/3).

Integrate that radial factor analytically. The outer square has dimensionless polar radius R(theta)=1/max(|cos(theta)|,|sin(theta)|). Three occupied quadrants give

```
Wexact = nu q² L³ integral_0^(pi/4) sec(theta)^(4/3) dtheta [J].
```

Composite Simpson at 1024/2048/4096 panels integrates only this smooth angular function. A separately implemented Cartesian Green integral over four far segments independently checks `Cexact=2Wexact`. The final unit reference is Wexact=0.9181133309375814 J. These numerical refinement observations are not directed-rounding certified intervals.

## Actual FEM and independently measured error

Use full NGSolve HCurl orders2/3 with gradient basis retained, sparse Cholesky and the original curl-curl-plus-gauge form:

```
integral[nu curl(Ah).curl(v) + gamma nu Ah.v] dV = 0
gamma = 1e-8/L² [m^-2], free test-function tangential trace zero.
```

Interpolate the boundary lift, explicitly set every end/wedge-associated DOF to zero, then solve the free-DOF correction `a_ff delta=-a A_lift`. Check the actual integrated zero tangential trace afterwards. The application uses zero essential boundaries and its existing gradient-suppressed space remains unchanged. This full-space, boundary-driven source benchmark is a distinct QA solve configuration, not a newly supported application boundary feature.

Measure physical Wh=1/2 integral nu|curl(Ah)|² dV [J] and separately record the artificial gauge energy. Compute free-equation residual against the actual lifted right-hand side. Do not infer physical accuracy from that residual.

Since curl(Hexact)=0, Green's identity gives the actual cross term

```
C = integral_far (n cross Ah).Hexact dS              [J]
E² = integral nu|Bh-Bexact|² dV = 2Wexact+2Wh-2C      [J].
```

The zero end/wedge traces justify omitting those faces. The far-boundary integral is smooth and checked at orders16/24/32. Its last change and the smooth angular energy change must each be below1e-5 of E² before a case is accepted. Independently integrate the exact-reference boundary cross term and require agreement with2Wexact, and require the actual end/wedge trace squared below1e-20 q²L⁴. E² includes the solved field's trace approximation and gauge effects; it does not subtract gauge energy into physical energy or use the invalid zero-boundary source-work identity for this inhomogeneous problem.

Direct singular-volume integrations at orders20/32/48 are retained as separate empirical observations. They are compared with the independent smooth-boundary error, not accepted as certified error bounds. All production Set, weighted mass projection and source-aware volume/facet/gauge residual implementations run unchanged with T=0. Effectivity is diagnostic norm/sqrt(E²). Per-cell metric arrays and actual SI tetrahedron vertices/IDs remain in the full result JSON. No diagnostic is passed to a production mesher.

## Rejected lift probes and correction

An initial gradient-suppressed probe omitted the explicit zero boundary DOF mask. Its integrated end/wedge trace squared was3.187804557821344e-5 and it is not qualified evidence. A new zero-trace check rejected that configuration. Retaining the full gradient basis alone reduced but did not eliminate the mismatch (3.1694654885391537e-9), so that configuration also failed. The final benchmark explicitly zeros the physical zero-boundary DOFs and checks the actual trace; all final cases and native tests pass. Do not infer an application regression or general NGSolve defect from these incomplete lifting probes. The original application has homogeneous tangential boundary conditions and its code is byte-identical.

## Actual cases and limits

Four fresh cases use orders2/3 and requestedh=.55/.35 m, producing94/386 tetrahedra. Relative B-energy-norm errors are p2:8.64616%→7.13762%, p3:5.50249%→4.53417%. Set effectivity1.83287–3.00290, projection0.907206–1.01793 and source residual7.97857–13.36272. Projection underestimates error in three cases and slightly overestimates it in one; no universal reliability statement follows. Final direct-volume order48 integrals remain below independent E² by about0.111–0.370%; refinement of numerical integration is an observation, not certification.

Three pure tests independently verify curl signs, singular exponent, unit/polarity scaling, invalid requests and the Cartesian/angle energy identity. Two real native methods verify actual error/trace closure and matched signed/material/length scaling. The latter requires W scale1.5 and unchanged dimensionless error for nu3,L.5,q-2. They overlap full discovery and are not added to its counts. Four separate fresh calibration cases preserve all actual data.

Reproduce in the optional pinned NGSolve6.2.2608 environment from the delivered source root:

```
python -m unittest discover -s tests -p test_corner_reference.py -v
python verification/calibrate_corner_s016.py
python -m tools.benchmark_corner result.json --order 3 --maxh-m .35
```

The original30000-cell/45000-space-DOF limits and independent diagnostic caps remain. Reference, benchmark, baseline, test and report-authoring code are development QA, not mandatory application dependencies. Keep all prior reports/evidence. Practical current-source/terminal singularities, expanded domains, p-aware/equilibrated reliability, curved/general3D/finite-device fields, nonlinear/AC, external FEMM/Maxwell/COMSOL/Flux/hardware and permitted clean-Windows10/11 offline/no-Python-installed qualification remain pending. Development CI/frozen smoke is not full feature or commercial release qualification.

The unchanged recovery helper also returns an application-history compatibility field. This source-only call has no application history and passes the same unused zero sentinel as the earlier QA benchmarks: `history_order0_relative_indicator=0` is **not a measured error or prior-history observation**. The separate `comparison_order0_weighted_mismatch_J` and `comparison_order0_relative_indicator` are actually integrated from the supplied order0 recovered field. The S016 effectivity table uses only the measured matching-order Set/projection/source-residual metrics and the independent physical-error reference.
