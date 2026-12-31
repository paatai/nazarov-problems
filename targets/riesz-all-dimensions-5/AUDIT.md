Curated by Paata Ivanisvili

# AUDIT: target `riesz-all-dimensions-5` (problems N041, N045, N050, N052(a); 30 December 2026, PT; Part 3 added at 05:05 PT, Part 4 at 06:30 PT, Parts 5 and 6 at 06:47 PT)

**Subject.** Let 1 < s < d, s not an integer. Mateu, Prat and Verdera conjectured that a measure without atoms whose s-Riesz transform is bounded on L²(μ) satisfies the Wolff energy bound (N041). For all measures this is known if d ≤ 58 or min(s, d−s) ≤ 14. This target treats one class of measures for every d and s: measures with *comparable balls*, that is, μ(B(x,r)) ≤ C₀ μ(B(y,r)) for all x, y in the support and all r > 0. Nothing else is assumed; the density may be very small on long ranges of scales. Part 1: s not an integer (N041, N045, N052(a)). Part 2: s = n an integer, with an additional condition (L) (N050). Part 3: s = n an integer without (L); this is the final form for N050. Parts 4 to 6: results for measures without comparable balls (no new pair): Part 4 energy at small distances and other kernels; Part 5 density peaks, light points, half-spaces; Part 6 tangent measures and flat balls. For s < 1 the results are known for all measures (Mateu, Prat, Verdera). So for this class the question whether a bounded Riesz transform implies finite Wolff energy (s not an integer) or rectifiability (s an integer) is answered for all 0 < s < d.

# Part 1: s not an integer (text D)

## Verdict

**VERIFIED: hostile audit VALID, blind reconstruction PROVED at level 1, for all statements.** The paper `paper/riesz-comparable-balls` (final, version 1.1, two independent paper audits) contains complete proofs of all three parts; the column "Where" below refers to its version 1.0, whose numbers of sections, statements and formulas are the same in version 1.1, and a table for all statements is at the end of this file.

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
| C1 | Z is measurable for the completed measure | paper, beginning of Section 7 |
| C2, C4, C9 | additions to the constructor's proof | not needed: the paper follows the other proof |
| C3, C5 | additions to the constructor's Section 5 | not needed, for the same reason |
| C6 | a finite measure with comparable balls has compact support | not used |
| C7 | "non-atomic" missing in Remark 8.1 | paper, Theorem 1.2 and Corollary 1.4 |
| C8 | Theorem 4 without growth; any constant in (Z2) | any constant: paper, Theorem 1.6. Growth is kept as a hypothesis there: the blind reader's proof uses it (qualitatively) in formula (7.1) |
| C10 | credits: Ambrosio–Soner; Caffarelli–Roquejoffre–Savin; Kirchheim–Preiss | the first and the third in the paper; the second concerns a lemma that the paper does not use |
| C11 | Mateu–Tolsa 2004 treats all 0 < s < d | paper, Section 1.5; the sheet N041 says this already |
| 5.2 | optional stronger form of Theorem 2 | paper, Theorems 1.2 and 1.3 |

## Known and new

- *Known for all measures:* sufficiency of the Wolff condition, all 0 < s < d (Mateu, Prat, Verdera); necessity for s < 1 (the same), d−1 < s < d (Jaye, Nazarov, Reguera, Tolsa), and, in this project, d ≤ 58 or min(s, d−s) ≤ 14 (paper `square-function-riesz-all-odd-kernels`). For these pairs Theorem 2 with the term Λ²μ(ℝ^d) is contained in the known theorem.
- *Known for special measures, all s:* Vihtilä (unboundedness if the lower density is positive on a set of positive measure); Mateu–Tolsa, Tolsa, Eiderman–Volberg (natural measures of symmetric Cantor sets, two-sided estimates; these measures have comparable balls); in this project balanced measures on Cantor-type sets with large branching (`targets/riesz-wolff-separated`).
- *New as far as we can tell:* (1) for d ≥ 59, s > 14, d−s > 14: N041(b) and N045 for all measures with comparable balls, and the local form for all measures; (2) for all pairs: the estimate without the term Λ²μ(ℝ^d) for this class (for the known pairs the rest of Theorem 1.2 of the paper follows from the known theorem in a few lines); (3) Theorem 1 for all non-integer s ∈ (1, d−1), also for d ≤ 58, except where N052(a) was known (s ≤ 4/3 and a little above, s slightly above some integers, s slightly below d−1).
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

**Points of the audit (C1–C10).** C1 (one incomplete sentence in Lemma 2.1(b)), C2 to C6 (cosmetic) concern the constructor's text; the complete replacements are in the report. C7: boundedness of R_μ is used only for the growth bound and for R_μ1 ∈ L². C8, C9 (credits): on the sheet N050, and in Section 1.5 of the paper. C10: n = 1 is not treated.

**What it does not give.** See Part 3: the condition (L) is not needed.


# Part 3: s = n an integer, 2 ≤ n < d, without the condition (L) (text D3)

**Subject.** The same as in Part 2, without (L): μ may look (n−1)-dimensional on long ranges of scales, that is, h(r′) ≈ (r′/r)^{n−1}h(r) there. This is the final form for N050: the only hypothesis on μ = ℋ^n|_E, besides the bounded Riesz transform, is that balls of the same small radius with centres in the support have comparable masses.

**Verdict. VERIFIED: hostile audit VALID, blind reconstruction PROVED at level 1.**

| Statement | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| Main new step (Proposition 7.2; Theorem A of the blind report): P(r) ≤ A₀ max(h(r)r^{1−n}, r²T(r)), P(r) = ∫₀^r h(t)t^{−n}dt, T(r) = ∫_r^∞ h(t)t^{−n−2}dt | VALID | PROVED, other proof |
| Theorem 7: C^{−1}(r′/r)^{n−1+k} ≤ h(r′)/h(r) ≤ C(r′/r)^{n+1−k} for a reflectionless measure with comparable balls and a weak growth bound | VALID | PROVED, also with P(1) + T(1) < ∞ in place of the growth bound |
| Theorem 6*: a reflectionless measure with growth n and comparable balls is AD-regular, with constants depending only on n, d, C₀ | VALID | PROVED |
| Theorem 5*: μ finite, no atoms, comparable balls up to some radius, R_μ bounded, limsup h(r)r^{−n} > 0 ⇒ liminf h(r)r^{−n} > 0 and μ is n-rectifiable; in particular μ = ℋ^n\|_E, 0 < ℋ^n(E) < ∞ | VALID | PROVED |

*Two proofs of the main step.* Constructor: a long (n−1)-dimensional range has a large energy A of the small scales, like a membrane with the tension A; at a place where the energy density is almost minimal it is a single sheet; the coordinates normal to the sheet have an approximate mean value property at every point of the support, so the heights fall below A^{−3/4}; but the normal stress of the small scale structure is of order 1 and needs heights ≥ cA^{−1/2}. Blind reader: a Gaussian monotonicity formula shows that a decrease of h(r)r^{1−n} towards small scales costs normal energy; on ranges without such a decrease flatness improves by compactness until this is impossible. The bound from above without (L) is also proved in two ways. The rest follows from Part 2; the blind report lists every place where (L) was used there, and its replacement.

*The integrator* took no part in the checks. He derived every step of Sections 1–7 of the text D3 again, and Sections 1 and 5–7 of the blind report, and found no error.

| File | md5 | Content |
|---|---|---|
| `constructor_D3.md` | f540c1c5dab9e4a0c4333381aa7f780e | the audited text |
| `blind_statements_D3.md` | 64ca7dedb1b162fcfa0d46bc108dde07 | statements given to the blind reader |
| `audit_hostile_D3.md` | 32e9c748b3a81dcb8641488418ecdcb7 | hostile audit, 30 December, 04:25–04:41 PT |
| `blind_reconstruction_D3.md` | 43ddfdb0c653a139bb4c7a6bdb5c9d93 | blind reconstruction, 30 December, 04:25–05:01 PT (final version; see the note below) |
| `code_audit_D3/` | | two programs of the auditor with outputs (evidence only, no proof depends on them); in one line blanks were added around the matrix product |

**Points of the audit (Section 6 of the report).** C1: one line on the smallest scales is missing in the proof of Lemma 5.1; its text is in the report. C2, C3 (one half-sentence each in 1.3 and Lemma 4.2), C4 (wording), C5 (notation) are cosmetic. C6: the case n = 1 follows from n = 2 by a product with a line; not used here, for sets it is the theorem of Léger. C7: it is enough that μ has growth and liminf ∫|R_εμ|²dμ < ∞. C8: credit to Ambrosio and Soner (matrix-valued stationary measures) and, for the choice of a place with almost constant density, to Naber and Valtorta.

**AD-regular sets: nothing new is claimed** (see Part 2). New as far as we can tell: Theorems 7, 6*, 5* for densities with dips of any kind.

**Version of the blind report.** Until 31 December 2026 this folder had the state of 04:55 PT (md5 3d7064526af1ee2a37ff234a001b12d0). The final version corrects one normalization in Section 4.1 (p_j is the old p_j divided by G_j, so that the quantity ê_j does not change), and the remark that Lemma 1.1 is sharp, which no proof uses, has now a computation for all n. Statements, steps and verdicts are the same.

**What is left of N050.** Sets E for which light and heavy balls of the same radius occur in every unrectifiable part: Theorem 5* can be applied to every measurable subset E′ of E with ℋ^n(E′) > 0, because boundedness passes to subsets. So if E is a counterexample, then no subset of positive measure of its purely unrectifiable part has comparable balls up to some radius. The same remark holds for N045. For general sets N050 stays open if d ≥ 60 and min(n, d−n) ≥ 15 (some of these pairs are settled). The auditor's example E4 shows where the method needs comparable balls: a light sheet that splits off is not seen.


# Part 4: facts without comparable balls (Theorem N, Theorem E1; 30 December 2026)

**Subject.** Two results of constructor E for measures *without* the hypothesis of comparable balls. Neither answers N041, N045 or N050 for a new pair (s,d). They are tools for the general case.

**Theorem N** (1 < s < d, s not an integer; final text `theorem_N.md`). If the s-Riesz transform of ν vanishes in the weak sense in an open set, then the energy of the pairs at distance ≤ r is at most C r^{z₀} times the local energy at distance 1 (with the natural error terms N₀); z₀ > 0 and C depend only on s and d. No upper bound for the density, no doubling, no flatness is assumed. Consequence for reflectionless measures (Lemma A, Corollary C there): weak limits of reflectionless measures are reflectionless and the energies converge, if the energies on balls are bounded and the tails ∫_{|y|>R}|y|^{−s−1}dν are uniformly small for R → ∞.

**Theorem E1** (`theorem_E1.md`). For s not an integer and the kernels z|z|^{−s−a} with a near 0 or near 2 (how near depends on s, d and on the quotient Λ of the maximal and the mean density) there is no random measure with growth s whose law is invariant under dilations and under change of the base point and which is almost surely reflectionless (and nonzero). For integers s the weak limits a → 0, a → 2 of such laws are laws of random flat measures cℋ^s|_V. The s-Riesz transform is a = 1 and is not covered. **Lemma P:** averages over K scales of the matrices A_r = −r∇²D_r are ≥ −CΛ((1+log K)/K)^{1/2} for every measurable choice of base points.

| Statement | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| Theorem N | VALID; every line derived again | PROVED, other proof (errors summed over all scales, decay of one quantity 𝒬_j) |
| "Meaning": compactness | VALID ONLY WITH Fix 1: the tails must be uniformly small at infinity; bounded tails are not enough (explicit example) | not among the statements |
| Lemma A, Corollary C, the example | texts of the auditor | not among the statements; derived again by the integrator, no error |
| Theorem E1 (i), (ii) | VALID, seven small fixes, none changes a statement | PROVED, other proof (without Lemma P) |
| Lemma P | VALID | PROVED |

**Fixes of the audits and where they are.** *Theorem N:* Fix 1 (compactness sentence), Fix 2 (the example for integers was not a proof: an (s−1)-plane has infinite energy; the sentence now says only that the proof does not work), Fix 3 (hypothesis (n2) in the application: Lemma A), Fix 4 (name of the field), Fix 5 (three precisions): all built into `theorem_N.md`. *Theorem E1:* Fix 1 ((S2) is closed under weak limits), Fixes 2–6 (closed ball, signed functions, a further subsequence, Fubini, choice of r₀), Fix 7 (credit to U. Zähle, Mecke, Mörters–Preiss): all built into `theorem_E1.md`. The constructor's files are kept unchanged; in `constructor_N.md` the last sentence of the first paragraph of "Meaning" and the last sentence of the second one are superseded.

**What it gives for the problems.** N041, N045 (s not an integer): Jaye and Nazarov proved that weak limits of reflectionless measures are reflectionless if the sequence is uniformly diffuse and has uniformly restricted growth. By Theorem N the first condition is automatic if energies and tails are bounded. For the rescaled measures r^{−s}μ(x+r·) of a measure with growth this is clear anyway; the theorem matters if one divides by the mass of a light ball, because then the growth bound is lost. The growth bound at large distances is still needed, or the smallness of the tails has to come from the choice of the scale. **No new pair (s,d) is settled.** N050 (integers): Theorem N does not apply; Theorem E1(ii) concerns other kernels. The status of the three problems does not change.

**Literature.** B. Jaye, F. Nazarov, Reflectionless measures I, J. Anal. Math. 135 (2018), Section 8 of arXiv:1409.8556 (opened by the auditor). Short searches of the auditors, 30 December 2026: no earlier result that derives uniform diffuseness from the equation; nothing on reflectionless laws for the kernels with a ≠ 1.

| File | md5 | Content |
|---|---|---|
| `theorem_N.md`, `theorem_E1.md` | e6361fa1d629eb1eae1ae018f9d1e927, 5f3319e9bbd112097319ee7655c37191 | final texts with all fixes |
| `constructor_N.md`, `constructor_E1.md` | 563a855e3ac2169b0ae6e2dd58f685a2, e14ab9ae779d5750901c5206e248fa5d | the audited texts |
| `blind_statements_N.md`, `blind_statements_E1.md` | 61acf9752397f271e1d81539387f53bd, 9efe58078d88d8bf0e6725077ac1ce35 | statements given to the blind readers |
| `audit_hostile_N.md`, `audit_hostile_E1.md` | a8c3265f309e9d3dbd5da7b45a52c1e6, e0b8783085ba300e4bd3c7b920794062 | hostile audits, 05:42–05:53 PT and 04:56–05:00 PT |
| `blind_reconstruction_N.md`, `blind_reconstruction_E1.md` | 3862e76cd81eae1a4622121123085030, 64f578a5f3ccf83424548cb4646a7180 | blind reconstructions, 05:42–05:58 PT and 04:58–05:06 PT |
| `code_audit_N/`, `code_audit_E1/` | | programs of the auditors with outputs (evidence only; blanks added around matrix products) |

**Labels: N041, N045 and N050 stay partial.** All checks were made by automated readers.

# Part 5: density peaks, light points, half-spaces (text D4; 30 December 2026)

**Subject.** Measures without comparable balls. The main statement is **Theorem 14\*** (final text: `theorem_14star.md`; s not an integer, all d): the Wolff energy of a finite measure μ with growth is at most C·(liminf ∫|R_εμ|²dμ + Λ²μ(ℝ^d) + the Wolff energy of the local density peaks that are not almost homogeneous). A local peak is a radius r at which the density at x is much larger than at some radius in [r/L, r) and at some radius in (r, Lr]; it is almost homogeneous if the points near x that are much lighter than a neighbour have small total mass. So dips, long monotone ranges and light dust are harmless. **No new pair (s,d) is settled.**

| Statement | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| Lemma 1.1: the force of the outer masses at a point y is ≤ CΛ^{1−a}θ(y,2σ)^a | VALID (a = 1/(2s+1)) | PROVED with a = 1/(2s) |
| Theorem 9: a reflectionless measure with growth, support in a closed half-space and a contact point lies in the boundary hyperplane (all real 1 < s < d) | VALID under a hypothesis on dimension n−1 | **PROVED without this hypothesis** |
| Corollary 10 (contact points of holes have density 0) | VALID under the hypothesis; unconditional for n ≤ ⌈s⌉+1 | not among the statements |
| Theorem 11(b) (masses comparable up to a small power) | VALID | PROVED |
| Theorems 11(a), 12 (inequality; absolutely continuous measures) | VALID | not among the statements |
| Theorems 13, 14 (peaks in the printed sense) | VALID as printed; **F1: the words around them claim too much** (for a finite measure one smaller radius with small density is enough for a "peak") | PROVED, for every C₁ ≥ 1 and without Λ²μ(ℝ^d) |
| **Theorem 14\*** (repair of F1, stronger) | text of the auditor | not among the statements |

**Theorem 14\* has two proofs.** Proof 1 is by the auditor; the constructor derived it again, and so did the integrator. Proof 2: the integrator checked that the blind reader's proof of Theorem 14 gives Theorem 14\*, too. One lemma has to be changed (Lemma 4.1\*, written out in `theorem_14star.md`); then (1) holds for every C₁ ≥ 1 and without the term Λ²μ(ℝ^d). This stronger form has been read by the integrator only; the sheets use the form of Proof 1.

**Fixes and where they are.** F1 (peaks in a finite window): Theorem 14\* replaces Theorems 13 and 14; the false sentences of `constructor_D4.md` (Section 4 "In words", Section 5 "Meaning", 6.1) are listed in `constructor_D4_fixes.md`, F2, and are superseded. R1 (cases in which the hypothesis of Theorem 9 is known): not needed for Theorem 9, because of the blind proof; still needed for Corollary 10. R2 (a reference that could not be followed): Theorem X is in `targets/reflectionless-codimension-one-growth`. R3, C1–C4: small; accepted by the constructor.

**Credit.** Lemma 1.1 is a quantitative form of B. Jaye, F. Nazarov, Reflectionless measures I (J. Anal. Math. 135 (2018); arXiv:1409.8556), Lemma 6.4; it is not presented as new. The invariant laws: `targets/riesz-all-dimensions-3`. The contact argument: Vihtilä. New as far as we can tell: Theorem 14\*, Theorem 9 without a lower density bound, Theorem 12.

**What it gives.** N041: the inequality of `theorem_14star.md` for all finite measures with growth; what is not controlled is the energy of inhomogeneous local peaks. N045: a consequence, and Theorem 12. N052: Theorem 9 for all reflectionless measures with growth. N050 (integers): only Theorem 9.

| File | md5 | Content |
|---|---|---|
| `theorem_14star.md` | 7ba055dac65948bd4d7b75e794e2fa67 | Theorem 14\*: statement, two proofs |
| `constructor_D4.md`, `constructor_D4_fixes.md` | 641e873559c6c8fd0a58def0786ed642, c74a7e15c4cf6fcc2d6c237886483539 | audited text; corrections |
| `blind_statements_D4.md` | ea583893ae74e812b66a09945e40649e | statements given to the blind reader |
| `audit_hostile_D4.md` | be56076fd7633f8dc875212b2a705bc3 | hostile audit, 06:06–06:21 PT |
| `blind_reconstruction_D4.md` | 58822a961bf56e5e27dba024ffeb89fa | blind reconstruction, 06:06–06:24 PT |

# Part 6: tangent measures and flat balls (text D5; 30 December 2026)

**Subject.** In Parts 1–3 balls had to be comparable at all small scales. Now one sequence of scales at almost every point is enough. For x let Tan_s(μ,x) be the set of the weak limits of r_j^{−s}μ(x+r_j·), r_j → 0. Let μ be a finite measure without atoms with R_μ bounded on L²(μ).

| Statement | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| **Theorem 15** (s > 1 not an integer): at μ-almost every x no nonzero measure in Tan_s(μ,x) has comparable balls. So if at μ-almost every x with positive upper density there is one, then μ(E) = 0 for all E with ℋ^s(E) < ∞ | VALID (short consequence of Part 1) | PROVED |
| **Theorem 16** (s = n, 2 ≤ n < d; flat balls): if μ is close to a multiple of ℋ^n on an n-plane in a large neighbourhood of a ball B and a weak limit g of R_εμ is almost constant there in L², then a subset of B of mass ≥ (1−ϑ)μ(B) is n-rectifiable and has density ≥ ε₀ at all smaller scales. No lower bound for the density, no comparability, all codimensions; boundedness of R_μ is not needed | VALID, small fixes | PROVED |
| **Theorem 17** (s = n): at μ-almost every point of the purely unrectifiable part of {limsup r^{−n}μ(B(x,r)) > 0} no nonzero measure in Tan_n(μ,x) has comparable balls. So if at almost every x ∈ E there is one, and R is bounded for μ = ℋ^n\|_E, then E is n-rectifiable | VALID | PROVED |
| Lemma 5.1, Corollary 5.2 (a condition on μ itself, with exceptional sets of small mass) | VALID | not among the statements |
| Theorem 16′ (Section 9-5 of the audit): in Theorem 16 the closeness to a plane measure may be replaced by μ(B) ≥ c₁r₀ⁿ and small β at the scales from r₀ to r₀/ε; for d = n+1 by μ(B) ≥ c₁r₀ⁿ alone | statement and proof by the auditor | not among the statements. One proof; the integrator checked every step (compactness, then Theorem X, which needs only the growth bound, then Theorem 16). Not on the sheets |
| Theorem 18 | withdrawn by its author; superseded by Theorem 14\* | left out |

The first sentences on Theorems 15 and 17 are the sharper form of Fix 5 of the audit; the same proofs give them. **No new pair (s,d) or (n,d) is settled.** Theorems 15 and 17 depend on Parts 1 and 3; Theorem 16 depends on Theorem X (`targets/reflectionless-codimension-one-growth`) and on the two published theorems used in Part 2.

**Fixes (Section 6 of the audit; the complete texts are there).** Fix 1: the test functions in Section 1 have compact support in the open ball (measurable choice). Fix 2: Theorem 16, Step 5, density of μ|_A. Fix 3: two half-sentences in Lemma 2.1. Fix 4: "n-rectifiable" includes μ ≪ ℋ^n. Fix 5: the sharper form above. Fix 6: Theorem 18, void. `constructor_D5.md` has to be read together with these fixes.

**Credit.** Codimension one: D. Girela-Sarrión, X. Tolsa, Calc. Var. PDE 57 (2018), arXiv:1601.08079, Theorem 1.1, is a theorem of the same kind as Theorem 16, with weaker hypotheses on the ball (R_μ bounded on it; only β₁ small) and a uniformly rectifiable set in the conclusion. The decay of flatness by the energy of the normal heights is the mechanism of the preprint DOI 10.83295/x64v-efgw (AD-regular measures). Codimension one without flat balls: D. Dąbrowski, X. Tolsa, arXiv:2106.00303 (with an energy condition), X. Tolsa, arXiv:2106.00680 and arXiv:2512.14534 (Theorem 1.5: a density condition instead of flatness). **What is new, as far as we can tell** (Section 9-4 of the audit): in codimension > 1 all of Theorem 16, and Theorem 17 for the open pairs. In codimension one the rectifiability in Theorems 16 and 17 is known; new there are only the proportion 1−ϑ, the lower bound ε₀, and that no operator norm enters. For the pairs that are already settled on N050, the rectifiability in Theorem 17 is known, too.

**What it gives.** N045: a counterexample is inhomogeneous at almost every point and at every sequence of small scales on which its density does not tend to 0. This contains the case of Theorem 12 of Part 5 in which the balls of the measures σ_i are comparable: at a density point the tangent measures of μ are multiples of those of σ_i. N050: the same for the purely unrectifiable part, and in addition no tangent measure there is flat. Both problems stay open for general sets.

| File | md5 | Content |
|---|---|---|
| `constructor_D5.md`, `constructor_D5_fixes.md` | c55ab3ad49fed3441c811f9da82dd078, df68fc5862fe762c109c07dec7e1bd7d | audited text; corrections |
| `blind_statements_D5.md` | 60599a1e21e90f7d7099beab220dd838 | statements given to the blind reader |
| `audit_hostile_D5.md` | 088e99755ea8036d408fafc84d982559 | hostile audit: first round 06:23–06:33 PT, second round (new attempts to refute, comparison, Theorem 16′) final 06:41 PT |
| `blind_reconstruction_D5.md` | 696197d533e439fd127b7c832b30b018 | blind reconstruction, 06:23–06:39 PT |

**Labels: N041, N045 and N050 stay partial.** All checks were made by automated readers.


# The paper `paper/riesz-comparable-balls` (final, version 1.1)

*The Riesz transform of a measure whose balls have comparable masses*, 34 pages. It contains complete proofs of Parts 1–3 and combines the texts: one proof for all s in Sections 2–6, the best of the constructor's and the blind reader's arguments in the other sections. **It passed two independent paper audits on 30 December 2026** (both ACCEPT WITH FIXES; no error in a proof; all fixes applied in version 1.1); its STATUS.md lists the fixes, what differs from the sources, and the points to attack that both auditors went through.

| Paper | This target |
|---|---|
| Theorem 1.1 (summary for all 0 < s < d) | Parts 1 and 3; for s ≤ 1 Mateu–Prat–Verdera and Léger (Remark 12.1) |
| Theorem 1.2, Corollaries 1.4, 1.5 | Part 1: statement (i) on the sheet N041, Corollary; 1.4(ii) and 1.5 are written by the integrator |
| Theorem 1.3 | Part 1, Theorem 2 without the term Λ²μ(ℝ^d) |
| Theorem 1.6 | Part 1, Theorem 4 |
| Theorem 1.7 | Part 3, Theorem 5* |
| Theorem 1.8 | Part 1, Theorem 1 (s not an integer); Part 3, Theorem 6* (integers) |
| Theorem 1.9 | Part 1, Proposition 3; Part 3, Theorem 7 |
| Proposition 3.1 | Part 1 (blind report, Section 1); for integers Part 3, Proposition 7.2: Section 11 of the paper |
| Proposition 4.1 | Part 1 (blind report, 1.3); for integers Part 2, Lemma 1.1, here without (L) with a proof of the integrator |
| Sections 9, 10 | Part 2 (blind report, Sections 3–5) with the changes of Part 3 |

**Labels: N041, N045 and N050 stay partial.** All checks were made by automated readers.

## Recorded

30 December 2026, 04:46 PT. Published in commit 3f5d1a7df (04:36 PT). Entered: `problems.yaml` (N041, N045, N050; one sentence for N052), `catalog/openness/B_riesz.md` (P053-Q1, P075-Q1, P086-Q1, P092-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. The sentence for the sheet N052 (`INTEGRATION.md`, part (d)) is left for version 3 of that sheet. N041, N045, N050 and N052 stay **partial**; no count changed.

30 December 2026, 05:10 PT. Part 3 was published in commit 45fe10a68 (05:06 PT). Entered in the same files: the final form for N041, N045 and N050 (without the condition (L)), and two sentences for N052 in `problems.yaml`. Version 3 of the sheet N052 (commit 6c9f31e88) does not have the text of part (d) of `INTEGRATION.md` yet. N041, N045, N050 and N052 stay **partial**; no count changed.

30 December 2026, 05:51 PT. The text of part (d) of `INTEGRATION.md` is on the sheet N052 now (paragraph "Measures with comparable balls").

30 December 2026, 06:15 PT. The paper `riesz-comparable-balls` (draft) and the present form of this file were published in commit f9727f728 (05:55 PT). Entered: `papers` of N041, N045, N050 and N052 in `problems.yaml`, `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`.

30 December 2026, 06:41 PT. Part 4 was published in commit 4d5353cdb (06:34 PT). Entered: `catalog/openness/B_riesz.md` (P053-Q1, P075-Q1, P086-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. `problems.yaml` does not change.

30 December 2026, 07:06 PT. Parts 5 and 6 were published in commit 38b2fbab4 (06:58 PT). Entered: `problems.yaml` (one sentence each for N041, N045, N050 and N052), `catalog/openness/B_riesz.md` (P053-Q1, P075-Q1, P086-Q1, P092-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and the paragraph on half-spaces on the sheet N052. N041, N045, N050 and N052 stay **partial**; no count changed.

30 December 2026, 08:18 PT. The paper `riesz-comparable-balls` is final (version 1.1, 34 pages, md5 of main.tex bccf262344f75fa17ff6b31ec819015c; commit 1d7ab2485, 08:14 PT): two independent paper audits, both ACCEPT WITH FIXES, no error in a proof, all fixes applied; no number of a statement or formula changed. It contains complete proofs of Parts 1 to 3. Parts 4 to 6 are not in the paper. The sheets N041, N045 and N050 name the final paper. N041, N045, N050 and N052 stay **partial**; no count changed.
