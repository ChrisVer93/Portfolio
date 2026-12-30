# S036 / v0.9.65 — MAS field association

30 December 2026 checkpoint: MAS coil geometry now carries a versioned Studio association map for sections, radial layers, and turns. Each record preserves source ID, electrical winding ID, canonical series group, limb, and turn/layer identity beside the unchanged MAS geometry arrays. One deterministic regression test passed. This is CAD-to-field traceability metadata only; no PDE, mesh, source, AC, inductance, or circuit equation changed. Report: `docs/reports/Task_S036_MAS_Field_Association_Report.html`.

The next continuation item remains native MAS layer/turn consumption and measured CAD-to-field association, followed by finite solved copper/terminals and qualified native nonlinear/AC with mesh/domain/impedance/loss evidence. Commercial comparison and clean-Windows offline launch/open/save/solve/cancel/export remain pending.

[object Object]