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

## Dated notes after version 1 (no theorem, no proof and no number changed)

The notes of 29 December and the first two notes of 30 December 2026 in Section 1.6 are described in `STATUS.md`.

**30 December 2026, 12:24 PT: third note, at the end of Section 1.6.** Question: does the section still call something open that later texts of the repository have settled?

| Point | Result of the comparison | Source |
|---|---|---|
| maximum principle, s = 1 | already in the text since 29 December | `paper/riesz-max-principle`, Theorem F |
| Question 1.2(a) and maximum principle, s slightly larger than n; maximum principle, s = n | already in the second note, but without the exact condition on (n, d); now written out: d ≤ 11, or min(n, d−n) ≤ 3, or min(n, d−n) = 4 and d ≤ 15, or min(n, d−n) = 5 and d = 12 | `paper/reflectionless-near-integers`, Theorems 1, 2; `paper/riesz-max-principle-integers`, Theorem 1 |
| both, s slightly smaller than d − 1 | already in the second note | `paper/reflectionless-below-codimension-one`, Theorems 1, 2 |
| both, d = 3 and s close to 7/5 | **was missing**, now in the third note | `targets/riesz-reflectionless-middle-range/AUDIT.md`, Theorem 1 and Corollary (sheets N052, N047) |
| `reflectionless-near-planes`, `-2`, `riesz-symmetrization-formula` | settle no new pair (s, d); nothing to add | their `STATUS.md` |
| Question 10.4 with ε = s/2 | void for the non-integer s with a positive answer to 1.2(a); now said | the same sources |
| 0 < s < 1, "for measures with bounded Riesz transform" | the restriction is not needed; now said (optional proposal of audit 1, see above) | `paper/reflectionless-near-integers`, Section 1.3 |

`main.tex`: md5 1a0f88aef84fedc259a6aaa9bf21fc13 (before: 499b9d378eb55eb518f6b464f4182a64). Three runs of pdflatex: 25 pages, no warnings.

**30 December 2026, 14:05 PT: third note extended.** The result for d = 3 now covers all 1 < s < 7/5 + ε₀ (text R11; hostile audit VALID, blind reconstruction PROVED at level 1; `targets/riesz-reflectionless-middle-range/AUDIT.md`, Part II).

| Place in Section 1.6 | Before | Now |
|---|---|---|
| heading of the note | "Third note added on 30 December 2026." | "Third note added on 30 December 2026, extended on the same day." |
| Question 1.2(a) and maximum principle, d = 3 | abs(s − 7/5) < ε₀ | all 1 < s < 7/5 + ε₀; ε₀ > 0 is not explicit, as before |
| where the proof is | "This is not yet in a paper", with the path of the audit records | reference [21], `paper/reflectionless-middle-range`, Theorems 1.3 and 1.4 (draft of 30 December 2026, two paper audits pending) |
| list of the open s | no separate statement for d = 3 | added: for d = 3 these are the s with 7/5 + ε₀ ≤ s < 2 that are not slightly smaller than 2 |

The new paper uses Theorems 1 and 5, Proposition 7.3 and Lemma 2.2 of this paper; this paper uses nothing from it. The references [1] to [20] keep their numbers; Prat–Tolsa, Tolsa and Vihtilä are now [22], [23] and [24]. The numbers of theorems, lemmas, sections and equations are unchanged.

`main.tex`: md5 0048a95ea418300841d9b03c01c4a32c (before: 1a0f88aef84fedc259a6aaa9bf21fc13). Three runs of pdflatex: 25 pages, no warnings.

## Note on later results (31 December 2026, 08:25 PT)

1. Section 1.6, after the third note, added: "(\emph{Fourth note, added on 31 December 2026.} Question~1.2(a) has a positive answer, and \eqref{eq:mp} holds, for $1<s\le1.4012$ in every dimension $d\ge3$, and for $d=3$ also for $1.4012<s\le1.471$; for $s>\frac43$ the proofs are computer-assisted. So the list of open cases in the third note is shorter now; see the problem sheets N047 and N052 of this project.)"

No theorem, proof or number changed. The new text was not read by the paper auditors. 25 pages. `main.tex` md5 `7fd2e7c9cc01efdd04c29462c21bab52` (before: `0048a95ea418300841d9b03c01c4a32c`), `main.pdf` md5 `7e72be499e0326a92f0d13dfda461c7b` (before: `d4fc08e59ec6b5023c10d97515e32f4b`).
