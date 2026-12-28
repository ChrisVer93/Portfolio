# S034 / v0.9.63 — explicit bobbin collision guard

Completed 28 December 2026: explicit bobbin segment/flange parts now undergo conservative SI AABB validation and positive-volume overlaps are rejected with both user part IDs; touching faces/edges are allowed. Regression fixture: 2 passed, 0 failed. This does not certify manufacturing creepage, curved-CAD interference, dielectric strength, or solved-field quality.

Immediate next work remains P002C2C: leads/inter-turn/section connections, native MAS layer/turn consumption and measured CAD-to-field association; then finite solved copper/terminals and qualified native nonlinear/AC. Do not claim Maxwell/commercial parity or clean-Windows qualification from this geometry-only increment.

[object Object]