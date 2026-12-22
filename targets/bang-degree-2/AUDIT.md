Curated by Paata Ivanisvili

# AUDIT — target `bang-degree-2` (N144, N145; 21–22 December 2026, PT)

Calculus of the Bang degree, and its behaviour under real-analytic changes of variables. Continues target `bang-degree` (partial results recorded on 21 December 2026, 00:48–01:30 PT).

## Files
- `constructor_A.md` (md5 8ff32f05178d4c7f34315c42a5600132 when audited, the version of `MAIN_READY.txt`; the version 14fcf61551502bb235ccda064d22062f named in the task differs only in one time of day). After the errata (Section 14): md5 064554c254443dbc1f6c4e9d0fbf19cc.
- `blind_statements_A.md` (md5 d534f8cff7ddb033e17d16250bc00a37): Theorems 1–11, statements only.
- `audit_hostile_A.md` (md5 8693ef2dfe87da5a6c1bd3b709118b57), `code_audit_A/` (4 scripts, `results.txt`).
- `blind_reconstruction_A.md` (md5 1d13cbfbf776e6cb8809ef429e0b54f2).

## Hostile audit A (22 December 2026, 00:02 PT)
- VALID: Lemmas 1–7, 9, Theorems 1–10, Proposition 8. VALID WITH FIXES: Theorem 11 (the "converse" inequality is not a converse; the main inequality is correct). No proof has to be changed.
- Fixes, all applied in Section 14 of `constructor_A.md` and on the sheets: E1 (Theorem 11), E2 (finite bound only if the enlarged class is quasianalytic), E3 (scope of the quotient rule), E4 (credits: Rainer's inequality of Markov type; Novikov–Yakovenko), E5 (wording). E6 and E7 record the two improvements that both readers have checked (stronger constants; a bound in every quasianalytic class).
- Status recommended: both "solved in the natural reading", because the source formulates directions and no statements; the open remainders are on the sheets.
- Additions of the auditor that need a second reader and are NOT on the sheets: F1 (a true converse in terms of the Wronskian), F3 (quotients with cancelling zeros), F6 (Theorem 10 (b) for a regular weight). Addition F7 (for every quasianalytic class the class with K·max(A(j),j) is admissible and quasianalytic, so the Bang degree of f∘φ is always bounded in terms of that of f) is item (9) on the sheet N145: the admissibility is proved independently in the blind reconstruction, Section 8.1, and the rest is Cauchy's condensation test.

## Blind reconstruction A (level 1)
- `blind_reconstruction_A.md`, level 1 (statements and [NSV] only), finished 22 December 2026, 00:18 PT: Theorems 1–11 all VALID, with complete own proofs; no correction of the statements.
- Different proofs: Theorem 8, first part, by Riesz's theory of compact operators instead of iteration; Theorem 8 (+) by Chebyshev's theorem, with the better constant 2(κ/2)^j; Theorem 9 (a) by the duality between polynomials and measures instead of Jensen's formula; Theorem 10 with simpler explicit weights and a general admissible weight A′(j) = Bj·m_j/m_{j−1}, m_j = max_{k≤j} M_k/k! (its Section 8.1).
- Used on the sheets from there: the constant 2(κ/2)^j in (8), the condition κ > 2+2/(ec) in (6), and the explicit weight in (7) of N145; all three were checked line by line by the auditor.

## Known and new
- Known: [NSV], Theorems A and B and their proofs; the class part of the quotient rule (Malliavin, Rudin, Bruna, Siddiqi), norm-controlled inversion (Gröchenig–Klotz 2014); the shift rule and an inequality of Markov type (Rainer 2026); the corresponding rules for the Bernstein degree (Novikov–Yakovenko 1997); the first part of Theorem 8 for algebra weights (Feinstein–Kamowitz 2004, by scaling).
- New as far as we can tell: the sharper form of Bang's lemma, the product rule with the unrounded degree, the quotient, derivative and Wronskian rules for Bang degrees; the lower bounds for compositions for all weights, the criterion for algebra weights, and the two constructions that show that there is no dichotomy for general logarithmically convex weights.

## Open
- N144: constants; products with constants independent of the regularity constant; classes not closed under division; quotients with cancelling zeros. (Theorem A of [NSV] for an interior maximum: proved on the sheet N143, checked by a second reader, `catalog/recheck/second_check_N143_repair.md`.)
- N145: a criterion for weights with sup A(j)/j = ∞ and liminf A(j)/j < C₁(φ).

## Record
Recorded on the sheets N144 and N145 (both: solved in the natural reading) at 00:20 PT, 22 December 2026.

**Note (22 December 2026, 15:52 PT).** The list "Open" is outdated for N144: products with absolute constants in every class were settled later (`paper/bang-degree/SECOND_CHECK_optional.md`; derived again in forward audit 9), and so were quotients with cancelling zeros if A(j)/j is nondecreasing (Remark 5.2 of the paper). Still open: constants; quotients in classes not closed under division.
