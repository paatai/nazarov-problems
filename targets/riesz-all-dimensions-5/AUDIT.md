Curated by Paata Ivanisvili

# AUDIT: target `riesz-all-dimensions-5` (problems N041, N045, N050, N052(a); 30 December 2026, PT)

**Subject.** Let 1 < s < d, s not an integer. Mateu, Prat and Verdera conjectured that a measure without atoms whose s-Riesz transform is bounded on L²(μ) satisfies the Wolff energy bound (N041). For all measures this is known if d ≤ 58 or min(s, d−s) ≤ 14. This target treats one class of measures for every d and s: measures with *comparable balls*, that is, μ(B(x,r)) ≤ C₀ μ(B(y,r)) for all x, y in the support and all r > 0. Nothing else is assumed; the density may be very small on long ranges of scales. Part 1: s not an integer (N041, N045, N052(a)). Part 2: s = n an integer, with an additional condition (L) (N050). A third part, which removes (L), is in its checks and is not recorded here.

# Part 1: s not an integer (text D)

## Verdict

**VERIFIED: hostile audit VALID, blind reconstruction PROVED at level 1, for all statements.** A paper is in preparation (`paper/riesz-comparable-balls`); the column "Where" below refers to it.

| Statement | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| Theorem 1: a reflectionless measure with growth μ(B(x,r)) ≤ Λr^s and comparable balls is 0 | VALID | PROVED, other proof (shorter) |
| Theorem 2: for finite μ with growth and comparable balls ∫∫(μ(B(x,r))/r^s)² dr/r dμ ≤ C(liminf ∫\|R_εμ\|²dμ + Λ²μ(ℝ^d)), C = C(s,d,C₀) | VALID | PROVED, stronger: without the term Λ²μ(ℝ^d) |
| Corollary: bounded Riesz transform implies density → 0 uniformly, and μ(E) = 0 if ℋ^s(E) < ∞ | VALID | PROVED |
| Proposition 3: local dimensions of a reflectionless measure with comparable balls lie in [s−1+k, s+1−k] | VALID | PROVED, under the weaker assumption (G1′) |
| Theorem 4: local form for all finite measures with growth | VALID (the auditor: growth is not needed) | PROVED, with any constant A in place of 2 in (Z2) |
| Text 5.2 of the auditor (Theorem 2 without the additional term; pointwise bound for locally finite measures) | the auditor's own text | first part: contained in the blind report. Second part (statement (i) of the theorem on sheet N041 for infinite measures): the auditor's proof was read by the integrator and is correct; a second proof is given in the next paragraph |

**Statement (i) on the sheet N041, for infinite measures.** Let ‖R_μ‖ = N < ∞, μ without atoms, with comparable balls. Then μ(B(x,r)) ≤ 2^s N r^s. Call r good if Θ(t) ≤ 2 max(t/r, r/t)^ς Θ(r) for all t (Section 4 of the blind report). Fix a compact interval [a,b] of radii, x₀ in the support and R large, and let μ′ be the restriction of μ to B(x₀,R). For x in B(x₀,R/2) and good r in [a,b] the pair (x,r) belongs to the set Z of μ′, because the balls in (Z1) lie in B(x₀,R) and μ′ ≤ μ. So Proposition 3.3 of the blind report for μ′ gives μ(B(x₀,R/2)) ∫_{good r in [a,b]} Θ² dr/r ≤ C N² μ(B(x₀,R)), and μ(B(x₀,R)) ≤ C μ(B(x₀,R/2)). Let a → 0, b → ∞; the good radii control all radii. The upper bound is the theorem of Mateu, Prat and Verdera. For finite measures (i) is contained in Theorem 2.

The integrator took no part in the checks. He read the constructor's text, the audit and the blind report, and derived every step of the blind reader's proof again. He found no error.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_D.md` | 7c08f44964dbf8061d12b28e6c381050 | the audited text (second version, 30 December, 03:16 PT and later) |
| `blind_statements_D.md` | 006c6f0f272ad3ab7fb517a4a8679f2c | statements given to the blind reader |
| `audit_hostile_D.md` | 1342e651dea3842f79d5bb0515137f5f | hostile audit, 30 December, 03:23–03:55 PT |
| `blind_reconstruction_D.md` | 9b39e108fd276dc68b9bf80bbe5246d0 | blind reconstruction, 30 December, 03:23–03:54 PT |
| `code_audit_D/` | | three programs of the auditor with their outputs (hierarchical measures; evidence only, no proof depends on them) |

## Fixes and additions asked for by the audit (Section 5 of the report)

| Item | What | Where |
|---|---|---|
| C1 | Z is measurable for the completed measure | paper, beginning of Section 6 |
| C2, C4, C9 | additions to the constructor's proof | not needed: the paper follows the other proof |
| C3, C5 | additions to the constructor's Section 5 | not needed, for the same reason |
| C6 | a finite measure with comparable balls has compact support | not used |
| C7 | "non-atomic" missing in Remark 8.1 | paper, Theorem 1.1 and Corollary 1.3 |
| C8 | Theorem 4 without growth; any constant in (Z2) | any constant: paper, Theorem 1.6. Growth is kept as a hypothesis there: the blind reader's proof uses it (qualitatively) in formula (6.1) |
| C10 | credits: Ambrosio–Soner; Caffarelli–Roquejoffre–Savin; Kirchheim–Preiss | the first and the third in the paper; the second concerns a lemma that the paper does not use |
| C11 | Mateu–Tolsa 2004 treats all 0 < s < d | paper, Section 1.3; the sheet N041 says this already |
| 5.2 | optional stronger form of Theorem 2 | paper, Theorems 1.1 and 1.2 |

## Known and new

- *Known for all measures:* sufficiency of the Wolff condition, all 0 < s < d (Mateu, Prat, Verdera); necessity for s < 1 (the same), d−1 < s < d (Jaye, Nazarov, Reguera, Tolsa), and, in this project, d ≤ 58 or min(s, d−s) ≤ 14 (paper `square-function-riesz-all-odd-kernels`). For these pairs Theorem 2 with the term Λ²μ(ℝ^d) is contained in the known theorem.
- *Known for special measures, all s:* Vihtilä (unboundedness if the lower density is positive on a set of positive measure); Mateu–Tolsa, Tolsa, Eiderman–Volberg (natural measures of symmetric Cantor sets, two-sided estimates; these measures have comparable balls); in this project balanced measures on Cantor-type sets with large branching (`targets/riesz-wolff-separated`).
- *New as far as we can tell:* (1) for d ≥ 59, s > 14, d−s > 14: N041(b) and N045 for all measures with comparable balls, and the local form for all measures; (2) for all pairs: the estimate without the term Λ²μ(ℝ^d) for this class (for the known pairs the rest of Theorem 1.1 of the paper follows from the known theorem in a few lines); (3) Theorem 1 for all non-integer s ∈ (1, d−1), also for d ≤ 58, except where N052(a) was known (s ≤ 4/3 and a little above, s slightly above some integers, s slightly below d−1).
- *Credit that neither the text nor the reports contain:* compact supports of measures with comparable balls are the h-sets of M. Bricchi (Georgian Math. J. 9 (2002); Function Spaces, Differential Operators and Nonlinear Analysis, Birkhäuser 2003). He described all functions h that occur. Found by the integrator in a search on 30 December 2026; the first source opened, the statement of the second one read in arXiv:1501.02796, Section 1.2, which quotes it.
- *Searches of the integrator, 30 December 2026* (Riesz transforms and gauge-regular measures, h-sets, comparable ball masses): no earlier result of this kind for 1 < s < d−1.

## What the theorem does not give

N041 stays open for general measures if d ≥ 59, s > 14, d−s > 14 (some of these pairs are settled): nothing is said about places where light and heavy balls of the same radius lie close together. The capacity form (N041, form (c) on the sheet) does not follow, not even for h-sets. The constants are not explicit and tend to infinity if s tends to an integer.


# Part 2: s = n an integer, 2 ≤ n < d (text D2)

**Subject.** N050 asks whether a set E ⊂ ℝ^d with 0 < ℋ^n(E) < ∞ is n-rectifiable if the n-Riesz transform is bounded on L²(ℋ^n|_E). Here: the case that ℋ^n|_E has comparable balls up to some radius (mass h(r)) and satisfies (L): h(r′) ≥ c₁(r′/r)^{n−1+k₁}h(r) for r < r′ ≤ r₀, with k₁ > 0.

**Verdict. VERIFIED: hostile audit VALID, blind reconstruction PROVED at level 1.**

| Statement | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| Lemma 1.1: a reflectionless measure with growth n, comparable balls and (L) satisfies h(r′) ≤ C(r′/r)^{n+1−k₂}h(r) | VALID | PROVED |
| Theorem 6: such a measure (r₀ = ∞) is AD-regular, c_* sup D ≤ D(r), D(r) = h(r)r^{−n} | VALID | PROVED, other proof (limits of translates, rigidity in a half-space); c_* depends only on n, d, C₀ |
| Theorem 5: finite μ with comparable balls and (L) up to r₀, bounded R_μ, limsup D > 0 ⇒ liminf D > 0 and μ is n-rectifiable; in particular μ = ℋ^n\|_E | VALID | PROVED |

Both proofs of Theorem 5 use two published theorems: Edelen, Naber and Valtorta (arXiv:1612.08052, Corollary 2.13) and Azzam and Tolsa (GAFA 25 (2015), Theorem 1.1). The auditor compared the quotations with the sources.

**AD-regular sets: nothing new is claimed.** For h(r) = r^n Theorem 5 is the qualitative form of the theorem of the unrefereed preprint DOI 10.83295/x64v-efgw (N046). The mechanism, a flat ball stays flat at all smaller scales unless the Riesz transform oscillates, is that of this preprint (Lemma 4.1, Proposition 6.3 and Theorem 6.4 there; compared by the auditor); see also Jaye, Nazarov and Tolsa, Adv. Math. 339 (2018), Section 11, and Theorem S on the sheet N051. The theorem of the preprint is not used. New as far as we can tell: the sets whose density has dips, Theorem 6, Lemma 1.1, and the summable error in a norm of order −1/2.

| File | md5 | Content |
|---|---|---|
| `constructor_D2.md` | 0d10ebc386c87b3f55457e4f242b2dd5 | the audited text |
| `blind_statements_D2.md` | a308d9cac818da15f9522105f61f7ae4 | statements given to the blind reader |
| `audit_hostile_D2.md` | 9f3e646c1c362db2cb1c9e0fb9ffed60 | hostile audit, 30 December, 03:55–04:13 PT |
| `blind_reconstruction_D2.md` | 52ee4d617792d1a35826d4999d36f739 | blind reconstruction, 30 December, 03:55–04:21 PT |
| `code_audit_D2/` | | two programs of the auditor with outputs (evidence only) |

**Points of the audit (C1–C10).** C1 (one incomplete sentence in Lemma 2.1(b)), C2 to C6 (cosmetic) concern the constructor's text; the complete replacements are in the report. C7: boundedness of R_μ is used only for the growth bound and for R_μ1 ∈ L². C8, C9 (credits): on the sheet N050, and in the planned paper. C10: n = 1 is not treated.

**What it does not give.** N050 stays open for sets with light and heavy parts at the same scale and for sets without (L), if d ≥ 60 and min(n, d−n) ≥ 15 (some of these pairs are settled).

**Labels: N041, N045 and N050 stay partial.** All checks were made by automated readers.

## Recorded

30 December 2026, 04:46 PT. Published in commit 3f5d1a7df (04:36 PT). Entered: `problems.yaml` (N041, N045, N050; one sentence for N052), `catalog/openness/B_riesz.md` (P053-Q1, P075-Q1, P086-Q1, P092-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. The sentence for the sheet N052 (`INTEGRATION.md`, part (d)) is left for version 3 of that sheet. N041, N045, N050 and N052 stay **partial**; no count changed.
