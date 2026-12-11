# S020 / v0.9.49 — conservative finite rectangular return current

Christian Verrecchia · 11 December 2026. Source-only physics adapter and qualification study. Existing DC, RT0 reconstruction, native HCurl and browser/reference production algorithms are unchanged. This is a separate supported closed-source model, not an implicit return attached to S019's partial-contact conductor.

## Objective and physical source

Solve a complete finite square copper annulus, independently verify every reconstructed current trace and transfer each exact physical copper tetrahedron into a filled magnetic air box. Let L=10mm,T=2mm,sigma=58e6S/m,V=1mV. The copper is [-2L,2L]^2 minus the square hole(-L,L)^2, extruded through z in[-T/2,T/2]. Its volume is12L²T=2.4e-6m³. All four arms and four sharp reentrant bends are finite solved conductor volume. The seam y=0,x in[L,2L] has duplicated but exactly coincident high/low node identities. High potential isV, low0; every remaining physical conductor wall is insulating. The impressed voltage jump represents an ideal zero-thickness EMF cut. It is not a finite battery/terminal/contact-resistance model. The complementary arms provide the complete return, not a filament or display-only envelope. Current flows counterclockwise for positive drive. No core, nonlinear material, AC feedback, external circuit or thermal coupling is included.

The original S019 open full/partial terminal models are unchanged and rejected by this adapter. Joining an arbitrary open terminal source to arbitrary leads is still pending. This rectangle-specific QA adapter adds no general user CAD import or GUI mode.

## Governing equations, SI units and reconstruction

E=-grad(phi)[V/m], Jraw=-sigma*grad(phi)[A/m²], div(Jraw)=0 weakly in the homogeneous conductor. The existing P1 scalar solver uses cap Dirichlet conditions and natural zero normal current on insulated walls. Raw reaction current I[A], R=V/I[ohm], and P=V*I=integral(sigma|grad(phi)|²)dOmega[W] are retained. These are original scalar-solve measurements. The conservative magnetic source is a separate RT0 reconstruction; its local constitutive equality to -sigma*grad(phi) and its Joule loss are not asserted.

Existing face projection minimizes one-half sum_f (q_f-qraw_f)^2/w_f subject to all cell balances, physical wall flux0, matching opposite cut fluxes and prescribed signed circulation. q is face current[A], w=area²/sum(adjacent volume)[m]. One dependent cell balance is removed, not a physical current equation. RT0 J(x)=sum_f q_f*(x-vopposite_f)/(3*cellVolume), with div(J)=sum_f q_f/cellVolume[A/m³]. Projection correction in the saved data is a centroid-volume norm diagnostic, not an error estimator or a claim of constitutive convergence.

The new independent audit reconstructs physical face normals and face centers from original tetrahedra and evaluates the actual affine RT0 vectors there. It does not trust saved face-current arrays or projection success labels. It checks every cell net flux, internal normal jump, insulated-wall flux, opposite cut trace and the signed cut circulation against the solved current. Complete bijective cut coverage and exactly coincident coordinates are required; nonfinite currents/fields and open formats are rejected before native assembly. Corrupt-current and moved-seam tests exercise these guards.

## Exact source-to-field mesh transfer

For n=1,2,4, use the same six Freudenthal tetrahedra per structured prism, giving72n² copper tetrahedra and one copper-thickness layer. No curved geometry/faceting error is introduced; the four corners remain ideally sharp. Unique magnetic vertices weld the coincident source seam. Complete four-vertex sets map each source tetrahedron to exactly one magnetic copper cell. Every remaining cell has zero current. Missing/duplicate ownership, moved source vertices and nonmanifold topology are rejected. Caller source/frame data remain detached and unchanged.

The final finite magnetic box is[-D,D]^3. XY planes retain every original source lattice plane and the two outer planes±D. Z planes are[-D,-max(L,T),-T/2,T/2,max(L,T),D]. This adds near-source axial air planes to the preliminary three-slab mesh. D=.08m for the source/order study and D=.16m only for the fixed n2 source/order2 comparison. The latter stretches the outer cells without adding cells: it mixes boundary and outer-discretisation effects and is NOT a nested-domain error estimate. No quality optimisation or infinite-domain condition is delivered.

## Native magnetic formulation

The unchanged pinned Netgen/NGSolve6.2.2608 mixed solver receives the exact fitted physical cells and elementwise affine RT0 current. In free space, B=curl(A)[T], curl(mu0^-1 curl(A))=J[A/m²], with mu0=4pi*1e-7H/m. On the complete finite-box exterior impose homogeneous tangential A, and use the existing scalar mixed gauge without an artificial magnetic mass energy. Weakly, integral((curl(A)·curl(v)+grad(p)·v+grad(q)·A)/mu0)dOmega=integral(J·v)dOmega. Higher gradients are removed consistently with the existing nograds space; independent source-gradient tests use the full corresponding H1 gradient space. Source compatibility is checked BEFORE solving.

W=integral(|B|²/(2mu0))dOmega[J] is independently compared with one-half integral(J·A)dOmega. Lmode=2W/I²[H] is one linear source-mode energy inductance, not a general multiport, magnetising/leakage or circuit equivalent. True free-row residuals and source/energy identities check assembly/algebra, not physical accuracy. Original45000mixed-DOF and60000tetrahedron/30000node budgets remain unchanged. Higher-order application adaptation remains gated to one pass.

Native point values use the existing volume-weighted incident-cell trace average with a1e-7interior approach. The probe points are(0,0,0),(0,0,L),(.3L,.2L,.8L), all separated from copper. The observation operator can be mesh-sensitive.

## Independent same-source free-space reference

The original four-point volume Biot-Savart helper is used only AFTER explicit closure validation. It evaluates B=mu0/(4pi)*integral(J(x)cross(r-x)/|r-x|³)dOmega. A new independent tensor Gauss-Duffy rule uses3³/5³ points per tetrahedron, barycentric coordinates(1-u,u(1-v),uv(1-t),uvt), and normalized weights6*w_u*w_v*w_t*u²*v. It evaluates the full affine RT0 source, rather than a line/smooth annulus approximation. Q3/Q5 and four-point/Q5 differences are empirical quadrature sensitivity, not certified uncertainty. No singular or near-copper integration is supported. The dipole moment m=one-half integral(xcrossJ)dOmega[A m²] and integral(J)dOmega[A m] independently expose complete-return coverage.

Native stored probe differences use the original four-point source reference. derived_observations.json separately recalculates full-vector differences against independent Q5 as norm(Bnative-BQ5)/norm(BQ5). Current-normalized references B/I separate source current magnitude from spatial source-distribution changes. Source refinement still changes the recovered current shape.

## Actual final source solves

|n|Copper tetrahedra|Current[A]|R[microohm]|RT0 centroid correction ratio|Independent maximum relative closure defect|Q3/Q5 maximum relative probe difference|
|---|---:|---:|---:|---:|---:|---:|
|1|72|12.6795023221|78.867448785|0.54111164|7.4821e-14|0.0002034909|
|2|288|11.8767157557|84.198360942|0.31228178|2.7202e-15|9.491347e-06|
|4|1152|11.5510297083|86.572368460|0.19053838|2.0482e-14|7.828727e-07|

## Actual final native solves

|n|D[m]|Order|Magnetic tetrahedra|Mixed DOFs|W[microjoule]|Lmode[nH]|Q5-relative vector differences at the three probes[%]|
|---|---:|---:|---:|---:|---:|---:|---|
|1|0.08|0|1080|1859|1.826914228|22.72708512|7.26475, 51.67801, 57.48437|
|1|0.08|2|1080|6563|2.913743359|36.24740141|13.16536, 11.88933, 11.38511|
|2|0.08|0|3000|4851|1.843547606|26.13916001|12.39116, 47.58861, 55.29432|
|2|0.08|2|3000|17651|2.523959245|35.78653154|9.12377, 13.25235, 11.75930|
|2|0.16|2|3000|17651|2.273326530|32.23287846|19.31733, 35.87702, 28.65038|
|4|0.08|0|9720|15059|1.799440329|26.97280071|16.08104, 46.27516, 13.38549|

Three fresh conductor solves and six accepted final native field cases completed. The n4/order2 candidate correctly exceeded the unchanged45000mixed-DOF ceiling and is recorded as budget_limit, not solved/converged. Five focused methods pass with native dependencies; one method executes both actual native orders0/2, plus separate genuine source solves and signed/zero-drive numerical checks. Focused counts overlap regression and are not added.

## Preliminary air mesh, change evidence and limits

Seven preliminary native cases with only three axial slabs are retained in preliminary_air/, together with the exact annotated source variant and raw measurements. At n2/order2/D=.08m the preliminary axial-probe disagreement is about83.6%; after adding the near-source air planes it is about13.3%. Full source fields/geometry/current leaves match exactly between those study variants except /solver/seconds, documented with canonical-JSON physical-source hashes in physical_source_comparison.json. No current was changed silently to improve the comparison. An accidental extra preliminary rerun after a failed path-edit attempt was not used as additional evidence; only the saved declared preliminary/final inventories are credited.

Even after the improvement, errors remain large and nonmonotonic: final n2/order2 D=.08m discrepancies are about9.12%,13.25%,11.76%; moving the boundary toD=.16m with stretched outer cells worsens them to19.32%,35.88%,28.65%. Order0 centre disagreement increases across the changing-source refinement sequence. These are concrete reasons to withhold physical field accuracy, mesh/domain convergence and design-use claims. Source closure and tiny residual/energy defects do not resolve those errors.

The reconstructed/raw centroid correction remains54.1%,31.2%,19.1% across n1/2/4. Its decrease does not qualify the recovered source as a converged constitutive solution. Sharp-corner and thickness resolution, recovered-current/Ohmic-loss consistency, local magnetic error, source-fixed magnetic refinement and better exterior quality remain open. No nonlinear/AC/core/loaded-transformer solve, actual connected manufacturing winding, arbitrary terminal/return adapter, matched commercial/hardware reference or clean-Windows10/11qualification is claimed.

## Reproduction and evidence

Use optional development numpy2.3.5/scipy1.17.0/ngsolve6.2.2608, one OpenBLAS/OMP thread. The separate reference profile contains numpy/scipy/jsonschema4.26.0 without native/CAD packages. QA dependencies and numerical fixtures are not new mandatory runtime dependencies.

```
python -m unittest tests.test_rectangular_loop -v
python tools/benchmark_rectangular_loop.py /absolute/output
python tools/verify_suite.py --output /absolute/profile --timeout 120
python tools/verify_suite.py --output /absolute/profile --audit
python verification/build_s020_report.py --preflight
python verification/build_s020_report.py
```

The first focused command was launched from the wrong working directory and failed importing tools; the corrected command ran from the source root. An initial edit command also used the wrong relative path. Neither setup failure is a passed numerical check. The preliminary-source regression is not used to qualify the final source; a detached final-source full profile and independent current-working-source audit are required. The full source-bound logs/receipts and actual Pages/Windows CI are recorded in the exhaustive report. Original reference/Pyodide and native UI checks are preserved; Pages does not execute this optional native QA source model.

NEXT: fixed-current, controlled magnetic-mesh refinement with resolved local/exterior cells and measured source/cubature effects separated. Continue practical physical rounding/terminal returns, matched whole-transformer/adviser FEM, native nonlinear/AC, circuits/transients/loss/capacitance/thermal stationary workflows, independent FEMM/Maxwell/COMSOL/Flux/hardware validation and permitted clean-Windows qualification. Canonical ZIP_LZMA extraction uses Python; Explorer remains unqualified.
