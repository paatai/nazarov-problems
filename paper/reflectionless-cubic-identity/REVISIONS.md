Curated by Paata Ivanisvili

# Revisions — paper/reflectionless-cubic-identity

## Version 1 (22 December 2026): answers to the two paper audits of draft 1

Draft 1: `main.tex` md5 fba249c8b6e8bc3d7c32f597df70a1bf, `main.pdf` md5 30eaba0d2cfba5f195b807fb43681371, 24 pages. Audit 1: `AUDIT_paper_1.md` (0 fatal, 0 major, 9 minor), audit 2: `AUDIT_paper_2.md` (0 fatal, 0 major, 4 minor); both ACCEPT WITH FIXES. No theorem was changed. Two places in Section 10 were made precise (1-M1, 1-M2). The numbers of theorems and equations are unchanged; the bibliography has one new entry.

Version 1: `main.tex` md5 107fe127537c5083588be3ae9446a34d, `main.pdf` md5 cd907697d80a686aefc5099acfe9bdaa, 25 pages, 18 references.

| Item | Place | Change |
|---|---|---|
| 1-M1 | Section 10.1 | The norm ‖f‖_M is defined with the norms of the multilinear forms D^j f, j ≤ 2, in place of the partial derivatives; so it is invariant under rotations, as the proof needs ("compatible with rotations", and the rotation of λ_i in Section 10.5). The norm of Theorem 6 is compared with it: δ⁰ ≤ dδ in place of δ⁰ ≤ δ; only the constant in Theorem 6 changes. |
| 1-M2 | Section 10.10, after (10.19) | The formula for T_∞ is extended to all f with finite norm by approximation with χ_{2^P}(f∗ϖ_ϱ) and Lemmas 10.5(b), 10.6; functions with compact support alone are not dense. |
| 1-M3 | Section 1.5 | Credit for the method of Section 10: Jaye–Nazarov–Tolsa, Theorem 3.2 (β-coefficients, no lower bound for the measure) and Section 11 (blow-up at a plane with stretched distances, limits are graphs of harmonic functions). The source was compared. |
| 1-M4 | Section 1.5, bibliography | New reference: Jaye, Nazarov, Reguera and Tolsa, Mem. Amer. Math. Soc. 266 (2020), for the absorption of the dominated scales. |
| 1-M5, 2-M3 (same point) | Section 1.5 | Maximum principle for d−1 < s < d: credit to Eiderman, Nazarov and Volberg. Wording of audit 2 (shorter). |
| 1-M6, 2-M2 (same point) | Section 1.5 | Vihtilä, Theorem 5; the truncated transforms are bounded after a renormalization at infinity. Wording of audit 2. |
| 1-M7 | Section 1.6 | "Let d ≥ 3" added. |
| 1-M8, 2-M1 (same point) | Section 1.1 | The definition of reflectionless measures is given for all 0 < s < d (the condition s > 1 is deleted); no extra sentence in Section 1.5 is needed. |
| 1-M9 | Section 1.2 | (1+√17)/2 ≈ 2.562. |
| 2-M4 (also noted in audit 1) | source | Three comment lines about a planned section are deleted. |

**The two changed steps were checked again line by line.** 1-M1: |D^j(f∘O)(y)| = |D^jf(Oy)| for rotations O; if all partial derivatives up to order 2 are at most (1+|y|)^{−M}, then |∇f| ≤ √d (1+|y|)^{−M} and the norm of D²f is at most d(1+|y|)^{−M}, so ‖f‖_M ≤ d; every other estimate of Section 10 holds for the new norm with the same proof. 1-M2: f − χ_{2^P}(f∗ϖ_ϱ) = (1−χ_{2^P})f + χ_{2^P}(f−f∗ϖ_ϱ); by the two lemmas T_i is at most C2^{−P} + C_P t^{2−τ/2} on this function (ϱ = t²), by (10.14) the same holds for T_∞; the right side of (10.19) converges by dominated convergence, since M > k+1.

### Optional proposal that was not used

Audit 1, `code_audit1/optional.diff`: for all 0 < s < d the s-Riesz transform of a nice reflectionless measure is bounded on L²(μ), by [JN18, (3.16) and Lemma 7.1] and Tolsa's T(1) theorem (Adv. Math. 164 (2001)); so the theorem of Prat and Tolsa holds for all nice reflectionless measures with 0 < s < 1, and the restriction in Sections 1.5 and 1.6 is not needed. At the merge the argument and the theorem of Tolsa (growth condition with any real exponent n, 0 < n ≤ d) were checked: correct. It stays out, because the task was to apply the required fixes only.
