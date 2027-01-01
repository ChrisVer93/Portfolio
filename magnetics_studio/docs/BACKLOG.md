# S039 / v0.9.68 — MAS section turn conservation

Completed 1 January 2027: MAS consumption now checks section-level turn conservation, so exported layer rows must sum to each Studio section's declared turns as well as matching per-winding totals. Windows preview is running the source commit. This is a discrete metadata guard only; it does not create native MAS geometry, finite copper, circuit topology, or a field solve.

Immediate next work remains native MAS layer/turn consumption and measured CAD-to-field association, then finite solved copper/terminals and qualified native nonlinear/AC. Maxwell/commercial parity and clean-Windows qualification remain unclaimed.

[object Object]