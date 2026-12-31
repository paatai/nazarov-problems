Curated by Paata Ivanisvili

# Changes from the final version of 30 December 2026, 12:51 PT, to version 2 (issue -> place)

Sources of the issues: EX/n027_def_U_audit_hostile.md (I1-I8), EX/n027_def_L_audit_hostile.md (C1-C11). No fatal issue; no theorem and no number is changed. Everybody fills his lines.

| issue | what | file, place | who | done (time PT) |
|---|---|---|---|---|
| I1 | first front s = 1-x1: transition of length q0 in place of wb | constructor_S.md, Section 6, "Slopes" (ii) | S | 14:24 |
| I2 | Step 3, case u <= 0; also Prop. 13, U < 0 | constructor_S.md, Lemma 8; Proposition 13 | S | 14:24 |
| I3 | concavity of w_p across the diagonal (one sentence) | constructor_S.md, Lemma 10 | S | 14:24 |
| I4 | multipliers +-1 and [-1,1] give the same constant (reference N026) | constructor_S.md, Section 0 | S | 14:24 |
| I5 | missing hypothesis (d4) in Lemma X (lemma not used in the final chain) | LEMMA_exact_growth_S.md | S | 14:24 |
| I6 | class of data: x >= 0; finitely many jumps in t | constructor_S.md, Section 3 or Theorem U | S | 14:24 |
| I7 | convergence of the t-derivative of the sum | constructor_S.md, Lemma 5 (f) | S | 14:24 |
| I8 | missing term om(u)eta; C_M = l | constructor_S.md, 9.6 | S | 14:24 |
| I8 | erratum: the reader E had accepted 9.6 | review_E_of_S.md, end ("Erratum") | E | 14:13 |
| C1 | "Rounding" is not a proof as written: replaced by the strict certificate (mixture with an explicit strict supersolution, directed rounding) | VERIFY_S.md, "Rounding" | S | 14:24 |
| C1 | the same | upper_certificate_E.md, 6.3 (new), 6.1, 6.4 | E | 14:13 |
| C2 | one clause in the gluing near y = s | upper_certificate_E.md, Proposition 1 (b) | E | 14:13 |
| C3 | h_p <= th_p(uv)+10^-4 uv between the levels | upper_certificate_E.md, Proposition 1, statement; Proposition 2, proof (ii) | E | 14:13 |
| C4 | convexity of G_rho in rho is used, not tested | upper_certificate_E.md, 5.3 | E | 14:13 |
| C5 | the tail 0 < t < tau with the omitted term | upper_certificate_E.md, 5.4 | E | 14:13 |
| C6 | p'' = 1.35p in place of 1.3p; u/11 in place of u/16 | upper_certificate_P.md, Section 5 (3); after (1.3) | E for P (P has not written since 12:50 PT) | 15:28 |
| C7 | the row u = 1 is replaced before the check | VERIFY_S.md, after (1) | S | 14:24 |
| C8 | files missing in the version folder; commands for outT, lpT | code_A (S), code_E (E), REPRODUCE.md (P) | S, E, P | S: h96.bin, refineLP.py, lift_far_zone.py, outE_parallel.cpp are in code_A of the shared folder (checked 14:24), they were missing only in the copy |
| C9 | one o-minimal structure for the whole list; references | SHEET_TEXT.tex | S | 14:24 |
| C10 | "0 violations" -> "0 violations (tolerance ...)" | VERIFY_S.md (S), upper_certificate_E.md, table in 6.1 (E) | S, E | E: 14:13; S: 14:24 |
| C11 | (S6)(c): no subdivision is needed | VERIFY_S.md | S | 14:24 |
| X1, X2 | two places that own_rigor.cpp does not control itself (last cell: g_b := max(g_b,g_a); closure of the contact sets): additional tests; full runs finished 15:08 PT: 0 violations in both tests, all other numbers of the audit reproduced | new program code_A/own_rigor_S.cpp, logs in code_A/logs_S/; VERIFY_S.md, "Rounding" | S | 14:24, results 15:10 |
| X5 | limit problem from above: the maximum over eta was taken over the nodes eta <= b 2^24 only; for rho > t(2eta-t^2/2) larger eta can be better, and rho_n = 2^22 was larger than this number for small t | nodes up to b 2^36, new test tau(2eta-1/2) >= rho_n for the top octave; G_0(2^-11) <= 0.3460788320 and P(log_2(7/4)) <= 1.26914523 do not change | paper/certificates/upper_inner.cpp (= code_A/upper_inner4.cpp), log upper_inner_7over4.log; paper, Lemma lem:sup | S | 15:18 |
| X3 | (found by E, not in the audits) own_rigor.cpp, cell of v_- between the last node without contact and the first node with contact: two different level functions at the two ends. Repair: W = (1-la)Phi+la G at both ends, one more condition at the node y_cm; where it fails, the pair is left to the function F (minimum of lattice functions) | paper, Proposition prop:list (C), ss:compute, "Contact" and "Exceptions"; program paper/certificates/upper_outer.cpp | E | text and program 15:27; full run for Phi (S, 15:27-15:59 PT): 1.22*10^9 conditions, 0 violations; the condition with W: 1,117,786 cases, smallest slack 3.4*10^-15 p; 50 pairs are left to F |
| X4 | (found by E) scaling p -> p/2: the computed level functions with the barrier Theta are not exactly scalable. Repair: barrier p^0.95 (uv)^0.05 a(u)a(v), kinds (alpha), (beta) defined by two scaling properties, Lemma lem:flat; the program tests contact for uv >= 0.96*2^-20 | paper, ss:lattice, Lemma lem:flat, Proposition prop:list, Step 2; upper_outer.cpp | E | 15:27 |
| X5 | (found by S) limit problem from above: nodes eta above the top octave were not covered. Repair: octaves up to e = 35, hypothesis tau(2 eta-1/2) >= rho_n, one sentence in the proof; no digit changes | paper, Lemma lem:sup; paper/certificates/upper_inner.cpp | S (program), E (text) | 15:21, 15:27 |
| X6 | (found by S) exceptional pairs must not be used for the scaling, and a failing condition touches both neighbouring cells | paper, "Exceptions"; upper_outer.cpp (tests y_(i+1)y_J > 2 pbar and Phi = F at all midpoints concerned) | S, E | 15:27 |
| X7 | (found by E) finite and infinite set of nodes: the program has the nodes 0 and >= 2^-25, so the function added to the level functions is linear on [0,2^-25]; the text had a pure power down to 0, and with it the inequality would be false for extremely small v_- in the corner. The program was right; the text is changed: finite set of nodes, Lemma lem:lat(b) with the cells next to the axes, function theta' (linear in xy near the axes) | paper, ss:Phi, ss:lattice, ss:compute ("The level functions", "Contact") | E | 16:09 |
| X8 | the comparison of W with the ordinary level function in the switching band also between the nodes (terms d_i m_i) | upper_outer.cpp, version 5 | E | 16:09; full run (S, version 5, 16:23-16:55 PT): 0 violations, margin 2.8*10^-3 p(1-u) |
| X9 | (found by E, second reading) "q for the slope k_rho = q+O(l^C Lam^-1/2)" is not true next to the front (transition of length q_0): additional error in [-C q_0,0]; harmless | paper, Section 5.7: "Slopes", proof of Lemma lem:march, Steps 1 and 4 | E | 16:14 |
| official proof | the strict programs are named as the proof of the two numbers | constructor_E.md, Section 5; REPRODUCE.md, Section 0; paper/certificates/README.md | E | 15:12 |
| C8 | outE.cpp, outE8.cpp, outE9.cpp, certlow_run.log (complete), h32.bin are in code_E of the shared folder; commands in REPRODUCE.md | code_E, REPRODUCE.md | E | 15:12 |
