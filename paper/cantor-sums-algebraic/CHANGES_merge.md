Curated by Paata Ivanisvili

# CHANGES — merge of the two paper audits of `paper/cantor-sums-algebraic` (N189, N190)

Start: branch `cursor/nazarov-48h-hunt-3ca5`, commit 6803ee8d2. All fixes of both audits are applied; no proof, no number of a statement, section or equation is changed. "1.n" / "2.n" = issue n of audit 1 / audit 2.

## Files (relative repository paths)

| File | new or changed |
|---|---|
| `paper/cantor-sums-algebraic/main.tex`, `main.pdf` | changed (version 1.0, 27 pages) |
| `paper/cantor-sums-algebraic/STATUS.md` | changed (FINAL) |
| `paper/cantor-sums-algebraic/AUDIT_paper_1.md`, `AUDIT_paper_2.md` | new (no older files with these names) |
| `paper/cantor-sums-algebraic/code_audit1/` (4 files), `code_audit2/` (9 files) | new |
| `problems/N189-is-a-b-absolutely-continuous-when-d-a-d-b-1-and/problem.tex`, `problem.pdf` | changed (12 pages) |
| `problems/N190-lebesgue-measure-of-c-a-c-b-peres-shmerkin-quest/problem.tex`, `problem.pdf` | changed (13 pages) |

`paper/cantor-sums-algebraic/code/` is unchanged and is not repeated here.

## Changed sentences of the paper (all outside proofs; new line numbers)

1. Line 86 (1.1): [PS] "call it natural to conjecture that |C_a+C_b| > 0" (before: "they asked whether").
2. Line 86 (1.1): the question of [NPS] on μ_a ∗ μ_b at λ = 1 as a verbatim quotation.
3. Line 86 (1.1): the question on C_a + C_b as a verbatim quotation of [NPS, Section 5].
4. Line 88 (2.2a, 1.2): E is the set constructed in the proof of [Sh, Theorem 1.3]; it contains the reciprocals of all integers ≥ 2, of all Pisot and Salem numbers.
5. Line 101 (2.5): the answer is yes for every pair of algebraic numbers "with d_a+d_b > 1 and log b/log a ∉ Q".
6. Line 101 (2.3a): for |C_a+C_b| only the pairs with (1/a−2)(1/b−2) > 1 outside a neighbourhood of a pair of Pourbarat are open.
7. Line 103 (1.3): the null sets for (1/3, 1/4) are also proved in [H1, Section 1.3] and [H4, Theorem 1.6].
8. Line 123, Remark 1.3 (1.5): also [H3, Section 4.2] uses a second place at which θ is greater than 1.
9. Lines 136, 137, table (1.8, 2.4): "2+√3 is a Pisot number"; "q ∈ Z, 1+√2 is a Pisot number".
10. Line 146 (1.4): [H1] treats sets of at least two ordinary digits with positive weights.
11. Line 150 (2.1a): for one series the device of the recurrence is due to Bufetov–Solomyak and Varjú–Yu; new is its use for two different bases.
12. Line 151 (1.4): "arbitrary sets of ordinary digits and arbitrary weights are allowed" in [H1].
13. Line 152 (2.1b): new parenthesis on [BS, Proposition 5.5] (growth at a second conjugate).
14. Line 155 (1.6): almost every λ by the classical projection theorem; [ShS] proved that the exceptional set has dimension 0.
15. Line 365, before Lemma 3.4 (2.1c): parts (i), (ii) correspond to [VY, Lemma 3.1], the idea of (iv) to [BS, Proposition 5.5].
16. Line 1204, open question 1 (2.3b): the answer for |C_a+C_b| is also known in a neighbourhood of Pourbarat's pair.
17. Lines 1217, 1271 (2.1d, 2.1e): new references [BS], [VY].

## Changed sentences of the sheet N189

1. Line 69 (1.7): the general theorem of [Hok] is for sets of at least two ordinary digits with positive weights.
2. Line 72 (1.9, 2.2a): E contains the reciprocals of all integers ≥ 2, of all Pisot numbers and of all Salem numbers.
3. Line 122 (1.7): "arbitrary sets of ordinary digits".
4. Line 124 (2.1f): new sentence: for one series the use of the minimal polynomial and of a further conjugate is older ([BS14], [VY22]).
5. Line 266 (2.2b): "(the set defined in subsection A)".
6. Line 282: "27 pp.; paper final, passed two independent paper audits" (before: draft, audits pending).
7. Lines 298, 299 (2.1g): new references BS14, VY22.

## Changed sentences of the sheet N190

1. Line 307 (2.3c): E is the set in the proof of [Shm14, Theorem 1.3]; the pairs in Pourbarat's open set U and in the rectangle Q of part B are named as settled.
2. Line 311 (2.3d): the remaining question is asked for (a,b) ∉ U ∪ Q.
3. Line 340: "27 pp.; paper final, passed two independent paper audits".

## For the coordinator (files that are not in this folder)

`targets/cantor-sums-algebraic/INTEGRATION.md`, part (c), if these lines are used:
- line for N190 (line 49): old "Open: (a) for pairs in E × E below the thickness line of which at least one number is transcendental;" new "Open: (a) for pairs in E × E below the thickness line, outside Pourbarat's open set U and the rectangle Q of part B (sheet N190), of which at least one number is transcendental;"
- line for N189 (line 45): old "paper `paper/cantor-sums-algebraic`, draft" new "paper `paper/cantor-sums-algebraic`, final, passed two independent paper audits".
