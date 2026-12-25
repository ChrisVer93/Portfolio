# S032 — fixed-source native magnetic h/p and exterior sensitivity

**Scope:** QA study only, stationary three-dimensional homogeneous vacuum-permeability magnetostatics around a finite, ideal-cut, extruded square copper loop. No new production PDE, working UI, current reconstruction, adaptive marking rule or FEM capability. The purpose is to disentangle three discrete effects in S031 before coupling source-space refinement to magnetic refinement. The complete native result and reproducible QA source are delivered; none of these results bounds continuum magnetic error.

## Physical model and independently held source

Use the same ideal-cut square-annulus model as S031 (L=10 mm, thickness T=2 mm, sigma=58 MS/m; exact geometry and cut faces in source.json; 144 original copper tetrahedra with n=1/m=2 mirror slab diagonals). Solve -div(sigma grad V)=0 (A/m3), J=-sigma grad V (A/m2), high/low equipotential terminal faces, insulated walls, V in volts. The conservative affine RT0 current is J(x)=Jc+div(J)(x-xc)/3, conserving cell flux, interior and periodic seam normal traces and wall insulation. Close across the ideal cut for magnetics; this is not a model of practical external leads or contact spreading. A new 1 mV pilot and adjusted 0.9362482892980444 mV solve yield actual 11.87671575570726 A (target 11.876715755707258 A, relative defect 1.50e-16), without scaling a saved field. Exact source SHA256 cde7b3e4a5a771f116ab56499563f24d4d443d2e1b1c7738417afe3be6d61795. All six magnetic solves use this *same* current (and actual exact original parent-cell tags). Copper volume 2.4e-6 m3; current closure max relative defect 7.72e-14. Raw and recovered Joule quantities are separate; no AC losses inferred.

Let mu0=4*pi*1e-7 H/m, A in Wb/m, B=curl A in tesla, H=B/mu0 A/m. Solve curl(mu0^-1 curl A)=J on each finite cubic domain, n cross A=0 at its complete exterior (zero tangential potential), with mixed scalar gauge. Actual discrete bilinear form:
    (curl A,curl v)/mu0 + (grad p,v)/mu0 + (grad q,A)/mu0 = (J,v).
The second scalar constraint fixes the gradient kernel; no gauge mass penalty is added to physical energy. Native NGSolve HCurl order 0/2/3; default removes higher gradient modes and uses scalar H1 order 1; source affine discontinuous L2 order1 reconstructed exactly in each owning cell. Native source compatibility against all higher-order gradients, assembled residual and source-work check must pass existing solver checks. Energy W=integral |B|^2/(2mu0) dV=integral J·A/2 dV [J]. Original 45,000 mixed DOF limit stays fixed.

## Matched meshes and full polynomial measurement

p comparison: exact same vertices and source owner for every physical tetrahedron; increase native order without any cell change. h comparison: use actual Netgen conforming refinement from 60 explicit air-probe intersection seeds on d40 order2 mesh, no new source solving. Verify every fine tetrahedron's four vertices inside a unique original physical magnetic parent using original affine barycentric functions with tolerance 1e-8 and unchanged source owner. Independently require sum of measured fine volumes per original cell to match within 1e-9 relative. This is a geometric nesting/coverage check under a valid nonoverlapping conforming FEM mesh assumption, not arbitrary malicious mesh validation. Native source binding additionally checks original copper-parent coverage (480 copper children). Fixed exterior is independently measured via faces and volume; no geometry movement. Domain comparison: retain every exact inner cell at unchanged order and add only outer zero-current air, expanding the cube half extent from 40 to 80 mm. The larger exterior is a different discretisation, so domain motion plus exterior discretisation remain coupled.

Full field comparison uses actual accepted coefficient/frame hashes and restores genuine complete HCurl polynomials (native coefficients, centroid consistency, native integrated energy). At each tetrahedron of the second field, evaluate both owning-cell polynomials at physical quadrature points; for the truly new shell alone extend B1 by zero (the zero tangential A condition allows conforming zero extension under the nested geometry assumption). For Gauss nodes u,v,t on [0,1] use barycentric (1-u,u(1-v),uv(1-t),uvt), normalized mass 6*u^2*v du dv dt, multiply by physical tetrahedral volume. Positive rule4 and rule5 integrate degree <=5 and <=7 respectively (two Jacobian powers of u); rule5 covers squared cubic curl polynomials (degree 6), whereas rule4 is a lower comparison rule and is not asserted exact for every possible cubic square. The observed rule4/5 agreement is measured, not assumed. A separate analytic moment test uses normalized integral of lambda_i^k=6k!/(k+3)! and mixed degree-five moment. Initial test incorrectly demanded degree-six accuracy of rule4: actual test failed as expected; corrected the test to the mathematical exactness range and reran all five methods successfully. No quadrature kernel change was needed.

Compute D=integral |B2-B1|^2/(2mu0) dV [J], splitting inner and exterior contributions, C=integral B1·B2/(2mu0) dV [J], W1/W2 by independent volume integrals; report sqrt(D/W2) (dimensionless). For genuinely nested curl spaces, identical current functional and boundary conditions (zero extension for larger box), Galerkin orthogonality gives C=W1, D=W2-W1. The numerical defect |D-(W2-W1)|/max(D,|W2-W1|) is an internal discrete check, not a continuum error estimate or calibrated marking indicator. Verify energies against stored genuine physical energy, no gauge energy, caller bytes unchanged. Verify independent rule4/5 difference. Evaluate actual signed full B volume averages in three 2 mm cubes (centre, axial z=10 mm, and off-axis x=3 mm/y=2 mm/z=8 mm) with real cell intersections, rules3/4; independently integrate same actual affine source with Biot–Savart B(x)=mu0/(4pi) integral J(y) cross (x-y)/|x-y|^3 dV_y using source rules3/5, observer rule3. This is a numerically independent reference for the prescribed current in free space, not exact finite-box solution or true physical current reference. Record signed factorial interaction [B80,2-B80,0]-[B40,2-B40,0] and equivalent domain-change difference; not two independent additive error corrections.

## Actual accepted numerical study: six fields and two new DC passes

| Case | Tetrahedra | Mixed DOF | W (microjoule) | Centre discrepancy (%) | Axial (%) | Off-axis (%) |
|---|---:|---:|---:|---:|---:|---:|
| d40 p0 |1296|2197|1.896054585|9.44389|23.03780|45.05008|
| d40 p2 |1296|7813|2.647217422|13.03664|12.90268|7.19701|
| d80 p0 |3072|4913|1.996051806|13.36779|16.66190|39.57374|
| d80 p2 |3072|17969|2.745485700|9.24581|7.22960|1.84673|
| d40 p3 |1296|20125|2.754001572|3.39413|5.46712|6.03791|
| d40 h p2 |2534|14488|2.678410296|6.57934|8.68264|6.13906|

Percentages are relative signed-vector norm differences from own-current free-space volume averages. The centre is nonmonotonic: p0→p2 initially increases discrepancy; p3 then improves it. A larger p3 run genuinely hit the existing 45000 mixed DOF cap after three successful exploratory solves. Its failure is retained, not credited in the final six cases; the changed experiment uses p0/p2 on both domains, p3 only small domain, and fixed-order h on small domain. No cap increase or new exterior-order-3 result.

| Matched change | sqrt(D/W2) % | D (J) | Exterior D (J) | Identity defect |
|---|---:|---:|---:|---:|
| d40 p0→p2 |53.2687175|7.511628377e-7|0|1.356e-13|
| d80 p0→p2 |52.2464844|7.494338945e-7|0|1.300e-13|
| d40 p2→p3 |19.6911602|1.067841494e-7|0|7.821e-14|
| p0 d40→d80 |22.3824726|9.999722130e-8|4.230960344e-8|7.399e-14|
| p2 d40→d80 |18.9189522|9.826827813e-8|3.921381230e-8|2.963e-15|
| d40 p2 h |10.7916821|3.119287393e-8|0|2.576e-12|

All rule4/5 relative D differences <=6.3644e-16; complete original-parent volume coverage max defect 4.441e-16. Centre factorial interaction z=-0.603373 microtesla, axial -0.751620 microtesla, off-axis -0.457378 microtesla; nonzero, not independently additive. Free-space source quadrature sensitivity max 2.1512e-4. Observer rule sensitivity tiny (check exact saved summary); no certified source quadrature bound. Source and magnetic discretisation in this intentionally coarse n1 study do not establish any production target. h marked actual observation geometry, not an error-driven magnetic estimator; reliable p-aware equilibrated marking and repeat refinement remain pending.

Reproduce with isolated pinned native dependencies: from source root run:
    python tools/benchmark_oriented_convergence.py detached_output_directory
    python -m unittest discover -s tests -p test_oriented_magnetic_convergence.py -v
    python tools/verify_suite.py --output detached_profile_directory --timeout 120
Full actual frame/field JSON, source, observations and logs: sample_results/oriented_convergence_s032/. Reference profile runs optional native skips explicitly; separate actual native tests cover h/p/domain, analytic quadrature, negative stale binding/current/geometry/mode and immutable inputs. Exact delivered code and per-line report are under docs/reports/.

## Limits and next

This increment does not solve new nonlinear/AC fields, use a complete transformer, increase production coverage, or establish Maxwell, FEMM, COMSOL, Flux or measured hardware agreement. Next: coupled n/m/conservative-current-space refinement at controlled matched native magnetic h/p/domain, compare full local fields and complementary current (not just remote observations), retain actual error budget/limits; practical contact/rounding/returns/leads; whole-transformer matched geometry/adviser, native nonlinear AC, circuit/transient/loss/capacitance/thermal/forces, actual independent commercial and hardware checks. Windows CI development packaging is not final clean Windows10/11 offline/no-Python-installed qualification.
