# S035 / v0.9.64 — source-bound turn connections

Completed 29 December 2026: added source-bound validation for explicit lead, inter-turn, and section-transition connection intent. It preserves exact turn IDs and independent series groups, requires finite SI wire lengths, prevents endpoint reuse, and keeps external leads as placeholders. Regression fixture: 2 passed, 0 failed. It does not add solved copper, connected circuit topology, FEM voltage/current terminals, or dielectric/manufacturing certification.

Immediate next work is native MAS geometric layer/turn consumption and measured CAD-to-field association; then finite solved copper/terminals and qualified native nonlinear/AC. Maxwell/commercial parity and clean-Windows qualification remain unclaimed.

[object Object]