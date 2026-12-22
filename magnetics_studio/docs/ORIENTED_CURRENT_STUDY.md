# S030 — controlled axial current-source mesh orientation

Christian Verrecchia · 22 December 2026 · v0.9.59. Source-development/QA study only. Original production source construction, both current reconstructions, native magnetic PDE, frontend workflow and all49engine Python files other than browser version metadata remain unchanged. No new native magnetic fields are solved in the main orientation study; the original native application regressions execute separately.

## Objective and physical model

S029 provided a matched extruded complementary current reference. This task isolates an orientation effect at unchanged physical dimensions, source resolution and tetrahedron shapes, instead of interpreting a smaller axial component as complete current accuracy. The complete copper conductor is [-2L,2L]^2 minus the inner square [-L,L]^2, extruded through -T/2<=z<=T/2. L=.01m, T=.002m, scalar uniform sigma=58e6S/m. The right-arm y=0 cut has separate exactly coincident high/low node identities and physical area L*T on each side. All other physical surfaces are insulating. The complete finite return is retained. This is an ideal voltage-cut drive, not realistic electrodes/leads, a loaded circuit, AC/litz loss or a qualified transformer winding.

The original scalar problem is Jp=-sigma grad(phi), div(Jp)=0 with phi=V on high, phi=0 on low and Jp dot n=0 elsewhere. Potential [V], J [A/m2], sigma [S/m], terminal reaction I [A], Joule power P=integral |Jp|^2/sigma dV [W]. Each new mesh genuinely solves a1mVpilot, chooses the new voltage for the actual historical target I=11.876715755707258A, then genuinely resolves potential/reactions/raw current/conservative current. No saved current array is manually rescaled. In this homogeneous extruded continuum model, uniqueness and z-independent geometry/boundaries imply exact Jz=0. A numerical axial norm fraction is still a diagnostic, not a total-error denominator.

## Controlled mesh construction and geometric proof

Keep the original n in-plane subdivisions and m axial slabs, with12n^2m copper bricks and72n^2m tetrahedra. Every brick retains all six Freudenthal permutations. Uniform uses the original local +z traversal. Reverse uses -z in every slab. Mirror uses +z in the lower half and -z in the upper half. Alternating uses +z/-z on successive slabs. Mirror and alternating require m=2or4. Reflection is applied to the local brick coordinates before solving; source vectors/potentials are not reflected from a prior result.

Within each slab all bricks use the same axial direction. Neighbouring vertical faces therefore share the same diagonal; the top/bottom horizontal diagonal remains the original xy diagonal across adjacent slabs. This gives a conforming full tetrahedral complex, not independent nonconforming brick meshes. Independent checks require original unique physical cell inventory, exact source volume12L^2T and bounds, complete current closure, and every actual tagged exterior face on its genuine outer/inner wall, thickness cap or right-arm cut. An internal crack cannot be accepted merely because the total cell volume is unchanged.

Actual areas must equal A_high=A_low=L*T and A_insulated=24L*T+24L^2. The latter independently counts outer16L plus inner8L perimeters times thickness, and two12L^2 annular caps. For each tetrahedron calculate hmax^3/volume, where hmax is its longest edge [m]. Every local reflection preserves all edge lengths and volume; fixed-n/m comparisons require identical cell count, physical volume/surfaces and min/max/sum shape diagnostics. This dimensionless geometry measure is not an error estimator. The main study changes orientation, not aspect ratio; aspect-ratio and broader source-space work remain open.

## Current reconstruction, independent reference and symmetry

The unchanged original weighted face-flux reconstruction solves a constrained fit to raw P1current traces, with shared oriented face currents, zero insulating flux, cell balance and prescribed total cut circulation. Opposite cut aliases carry opposite outward flux. The resulting RT0field in each tetrahedron is J(x)=Jbar+(div J/3)(x-xbar). Its full squared norm includes the exact simplex covariance; centroid-only norms would miss an affine term.

The unchanged S028alternative instead minimizes full integral |J-Jp|^2 dV over the same conservative fixed-current RT0space. Its physical4x4local basis mass includes signed off-diagonal products. Each genuine new volume projection must pass full cell/cut balance, physical KKTstationarity and the exact constrained orthogonality identity against the original feasible current. Smaller fitting error to raw P1J does not guarantee a smaller axial component or a closer continuum source.

For each new source, independently solve the unchanged S029planar P1streamfunction problem: minimize integral |grad psi|^2/(sigma T)dA with psi=I on the inner square and0 on the outer square. Then Js=(psi_y,-psi_x,0)/T. Exact projected-triangle ownership lifts Js onto every actual new tetrahedron without interpolation or remeshing. Continuous psi gives continuous normal current and zero divergence. Check the original primal gradient, terminal/cross/difference/lifted-power identities, including integral |Js-Jp|^2/sigma=Ps-Pp. Under the stated homogeneous ideal-cut variational hypotheses Pp<=Pexact<=Ps. This task does not claim a new narrower continuum resistance bracket or local/current-field certificate; floating-point residual checks are not interval arithmetic.

For reflection audit, map every complete physical tetrahedron under R=diag(1,1,-1). If the exact reflected cell is absent, report mesh_invariant=false and leave reflection-error values undefined. No nearest-cell interpolation compares incompatible spaces. On invariant meshes integrate full physical differences J(Rx)-R J(x), treating electric current as a polar vector; divergence is invariant and its full affine covariance is included. Normalise by that numerical field's own complete L2norm. A small reflection defect means discrete equivariance. It does not mean Jz=0: an odd axial field can satisfy reflection perfectly and still be nonzero.

## Actual main study and results

Four changed-orientation cases use8fresh DCpasses (pilot+accepted),4fresh exact-volume projections and4fresh independent planar reference solves. There are ZERO new native magnetic FEMsolves. Three unique historical uniform n/m baselines and their real S028/S029projection/reference data are reused explicitly; none is rewritten. All new full pilot/accepted/volume/reference arrays, coefficients, hashes, geometry/reflection proofs and finite-source observations are saved in sample_results/oriented_current_s030/.

| n | m | pattern | copper tet | face axial norm fraction | uniform face axial fraction | volume axial fraction | face/reference full L2difference | uniform face/reference difference |
|---|---|---|---|---|---|---|---|---|
|2|2|mirror|576|0.320602704%|0.755272550%|1.962803268%|3.789723242%|4.101003113%|
|2|4|mirror|1152|0.137999338%|0.372994768%|0.993550579%|3.478157297%|3.585222142%|
|2|4|alternating|1152|0.046268761%|0.372994768%|0.999793491%|3.419092659%|3.585222142%|
|4|2|mirror|2304|1.023187094%|1.606595376%|2.175196110%|4.099692319%|4.205571571%|

At n2/m4, alternating slab diagonals reduce original face-fit axial fraction from .372994768%to .046268761%, about87.6%relative reduction. Yet the full difference from the finite planar reference changes only3.585222142%to3.419092659%. This is a finite-reference difference, not a true-current error. The unchanged volume-fit prototype's axial fraction instead increases from .972258436%to .999793491%; its full reference difference remains near14.53%. The original face fit is closer to the finite reference in all four new cases. Production defaults remain unchanged; the best orientation is not promoted on an axial component or remote-field criterion alone.

Maximum original-face reflection defect is1.40376e-13; maximum volume-field reflection defect is5.05464e-15. These near-roundoff symmetry checks coexist with nonzero axial fractions, confirming that whole-field symmetry alone does not eliminate the artifact.

## Finite-source fields and remaining physical limits

For each new face-fit, volume-fit and planar-reference current, recompute independent Gauss-Duffy source order5 / observer tensor order3 Biot-Savart averages over the original three2mm air cubes centred at(0,0,0),(0,0,.01),(.003,.002,.008)m. The kernel is mu0/(4pi) integral J(x) cross (r-x)/|r-x|^3 dV, with B in T and mu0/(4pi)=1e-7H/m. Source3->5sensitivity for the face-fit field remains separately recorded. The independently lifted planar current has the same physical cross-section field for fixed n, but its numerical tetrahedral cubature can still change with orientation. Do not interpret those integration changes as current physics.

Maximum source3->5relative vector sensitivity is0.001238%. Face/own-reference vector differences span0.016424%to0.090141%. These are nonsingular numerical free-space observations, not native finite-box PDEerror, local field maxima, design-qualified magnetic results or certified quadrature bounds.

The independent commercial Maxwell/FEMM/COMSOL/Flux/hardware comparisons remain pending, including genuine matched Task001/002Maxwell results. There is no new native magnetic mesh-to-field transfer for these altered slab meshes, no native AC/nonlinear extension and no source/backend promotion. The earlier native/free-space discrepancies and magnetic inner/domain refinement issues remain unresolved.

## Reproduction, actual checks and publication boundary

Use an isolated Python3.12development environment with numpy2.3.5/scipy1.17.0 and existing jsonschema4.26.0. All new source tests require actual scalar solves and both current reconstructions; they do not require optional NGSolve/CAD. Native application integration separately uses the original dependencies. No new mandatory application dependency is introduced.

```text
python -m unittest discover -s tests -p test_oriented_current.py -v
python tools/benchmark_oriented_current.py NEW_EMPTY_OUTPUT_DIRECTORY
python tools/verify_suite.py --output EXTERNAL_PROFILE_DIRECTORY --timeout 120
python tools/verify_suite.py --output EXTERNAL_PROFILE_DIRECTORY --audit
python verification/build_s030_report.py --preflight
python verification/build_s030_report.py
```

Five new focused methods verify exact full original uniform topology/potential/raw/conservative equivalence, true reflected-cell/field invariance and unchanged shape/surfaces, actual volume/complementary identities and caller preservation, genuinely solved opposite-drive current/power response, and rejected pattern/thickness/seam/nonfinite faults. Focused counts overlap supervised discovery. The full suite runs on a detached copy because historical tests write fixtures. A temporary scratch-space shortage interrupted preparation of the first detached copy before its suite could execute; obsolete temporary extracted copies were removed, then a complete fresh qualification copy was made. No incomplete run is credited as a passing profile. Final logs/profile/audit are included only after actual completion; historical source/evidence stay unchanged.

Original105JavaScript+76portable polynomial assertions and genuine Pyodide2D3D/AC/export/cancel/retained-state tests are separately recorded. Actual DOM/canvas+HTTP/native2D/3D/legacy coreCAD/projection/download/state preservation is tested in the existing isolated native environment; jsdom layout is synthetic. Source-specific Pages and Windows CI/frozen DEVELOPMENT smoke receipts appear in the report after completion. Windows smoke removes Python from child PATH on a host with Python installed; this is not clean Windows10/11offline/noPythoninstalled full workflow qualification. Preview CAD uses2.7.0; legacy core screening expects2.6.1and remains unavailable there. Pages runs original reference Python/WebAssembly; native adviser/CAD/Netgen and this QA study remain desktop/source-only. Preserve dependency/dataset redistribution audits and licences.

## Next physics

Qualify how orientation effects change under coupled in-plane/thickness refinement and alternative conservative current spaces, using the same physical global complementary gap and local/source observations. Native-independent portable field export, practical contacts/rounding/returns/leads, whole-transformer/adviser FEM, reliable p-aware/equilibrated marking/stopping, native nonlinear/AC, circuit/transient/loss/capacitance/thermal/force, external references, full inventory/rights audit and permitted clean-Windows final qualification remain open. No parity or continuous-execution claim.
