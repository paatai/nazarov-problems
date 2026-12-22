Curated by Paata Ivanisvili

# Revisions — paper/turan-small-sets-2

## Draft 1 (22 December 2026, 06:31 PT)

`main.tex` 53eac7ab527e50b016cfce41ee4a9eb7, 12 pages. First complete version. Both checks of the target are built in.

**Hostile audit A** (`targets/turan-small-sets-3/audit_hostile_A.md`, version of 05:12 PT). It changes no proof; its fixes concern the text of the sheet.

| Item of the audit | Where in the paper |
|---|---|
| F1: the consequences for Problem Q need a bound for very small sets | Lemma 2.5(ii); factor C n^(7/2) in (1.5), (1.6), (1.8), (1.9); ε_n does not depend on E or m |
| F2: quadratic and Cantor-type frequency sets are covered only for |E| = o((n/Λ)^(1/2)) | paragraph after Theorem 1.7; Section 7.2, problem (1) |
| F3: condition on n in the statement on counterexamples | Theorem 1.7: n ≥ n₀(c₀) |
| F4: central version only for small |X| | Proposition 1.1: B_c is defined on [0, 1]; for |X| ≥ 2x₀ by Lemma 2.5(i) |
| recommended: number of lattice points in the sketch of the proof | Section 1.4, "Windows" |
| recommended: P not identically zero in Corollary C2 | not needed: all inequalities have the form ‖P‖ ≤ factor · ‖P‖ |
| Remark S, O1, O2, O3 | Lemma 2.5(ii); Theorem 1.7; Proposition 4.4 and Remark 6.2; (1.7) |

**Blind reconstruction A** (`targets/turan-small-sets-3/blind_reconstruction_A.md`, version of 06:18 PT). All six statements are valid; no correction is demanded. Used from it:

| Item | Where in the paper |
|---|---|
| Proof of Theorem D with a local bound on two short intervals (its Section 5.1), checked line by line, constants computed again | Section 5 |
| Better exponents |E|^(1/4), τ^(1/6) in Theorem D | Remark 5.1 (proved by this check only; the theorem states the exponents of both checks) |
| Count of the holes without an additive constant (its Section 3.1 (ii)) | Lemma 4.1 |

Not used: its bound for the ends, sup over I at most (2n)^(1/2)e^(8√a n) times the sup over [a, 1−a] (its Section 6, after the preprint of Zhang), and the smaller powers of n. They would change only the power of n in front.
