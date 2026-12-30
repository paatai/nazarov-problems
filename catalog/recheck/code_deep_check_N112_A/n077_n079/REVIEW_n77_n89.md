Curated by Paata Ivanisvili

# Second reading of the additions for 77<=n<=89 (SYSTEM.md, code/)

29 December 2026, 23:45 Pacific. Supplement to `../n124_up/REVIEW_n90.md`, which covers the parts common to all n (rows of the model, residual estimate, cover, rounding).
"der" = every step derived again by hand and compared with the program. Two small floating point tests: (3.2) and (3.6) for 20,000 random discrete laws of z and eight radii r (no violation); boundary measures
of all tubes, k=1,...,n-2, at 60 volumes between C_0(.8) and .20 for n=77 and 79 (at least 1.024 times the boundary measure of the pair of caps).

| section, program | content | how |
|---|---|---|
| 2.2, 2.3, 15, 17; entry.interior, lemmas L2, L3, L5 | h(n), q_h, L from a_n/n, range t<=3.2, pairs (xi,lam) from m_0=n-1 on | der, right |
| 3.3, 3.5; caps.transport_rows, gain_rows; steps tr, pl, py, ps | truncated transport inequality; slices y_1<=p/a<=u with the larger c_* | der, right. An excluded slice gives p/a<=y_1; no step uses a bound before it is proved |
| 3.4; vlemma.py (L6), prove.Phi | V<=alpha Delta+beta n, score (0.1+), monotone in a and u | der, right, with the ranges x<=.001 and x>=2000 |
| 3.6; marker g2 | rows with r near 1, (3.6), (3.7) | der, right; every r>0 is allowed |
| 5.8, (R6'); model.fourth2, L7 | second fourth-cumulant inequality (n<=83) | der, right. L7 is checked by the program for t>=.0001; the rest is trivial (one line added in Section 15) |
| 13, 13.1; steps osf, ose | depth lam, finer list of radii; v_-<0 excludes the interval | der, right |
| 13.2; even.py, caps.cap_bounds_even | tubes about great spheres, comparison of the boundary measures, differential inequality for the volume of the neighbourhoods | der, right, given the theorem F7 |
| 13.3; step cb | better delta_+ and V_max from the model | der, right: both are bounds for all solutions with a in [Q,P] |
| 13.4; caps.suffix2, markers g3, g4 | finer grids | der, right: the same sums, all roundings on the safe side |
| 14.2; step in | bounds that hold only inside a slice | der, right: they are used only inside that slice and forgotten afterwards |
| 11.3; model.gapz | not used for n>=76 | not read |

One wrong sentence, in the text only, is corrected: the threshold u_* is at most .8011 for n=80, not below .80. No proof uses it.
