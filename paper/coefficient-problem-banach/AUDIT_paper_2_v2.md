Curated by Paata Ivanisvili

# Paper audit 2 of `paper/coefficient-problem-banach`, version 2, draft 1

Audited file: `main.tex`, md5 b9d562d57d2db19f1e43739943978545 (17 pages), unchanged from 10:11 to 10:24 PT, 22 December 2026. The files of auditor 1 on version 2 were not opened.

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 3.** The fixes are in `code_audit2_v2/fixes.diff` (tested: 17 pages, no warnings). No statement, proof or constant changes.

## 1. Statements that did not have two checks

| Statement | Result of my line-by-line check |
|---|---|
| **Theorem 8** (dual constant 1−ε: exponent C√ε; (1.9)) | **proof complete and correct**, both parts |
| Corollary 9, derivation from Theorem 8(b) | complete and correct, real and complex scalars |
| Text after Theorem 8: finitely C₀-large spaces with C₀ ≤ 1+ε; m functionals on a space of infinite dimension; dual condition with every constant < 1 | correct; the reference to Theorem 5.3 of [LS] needs a more exact wording (M2) |
| Section 1.6 (1), sentence on constants close to 1 | correct (Section 3.1(a) uses only part (a) of Theorem 1, so it also holds with Theorem 8(a)) |

*Theorem 8, points that I derived again.*
* (6.1) with η = 2√ε from (2.1) with c₀ = 1−2ε, also if the dual condition holds only with every constant smaller than 1−ε.
* Lemma 6.1. In B: φ = 1 below the level t′ because t−t′ = 6ηt; the indices with |x_j(f)| < ⅔b_j have mass at most 9η²w ≤ w/4. Outside B: g is continuous with the slope −2(6ηta_j)^{−2}l(s), l non-decreasing (jump from t′a_j to ta_j), so g is non-increasing and concave and u ↦ g(|u|) is concave on 𝕂; the loss is at most 9t²wη²/(6ηt)² = w/4. The indices j ∉ B may also lie below t′; this is harmless.
* Lemma 6.2: Φ ≤ 𝓜_t, at most 2ρ^{−1/2} steps, Cauchy–Schwarz. Proposition 6.3: 6Σe^{−k/8} = 51.1 ≤ 54. (6.3): 24/23·6 < 16 ln(3/2).
* Section 6.3 (a): the least n, 54, 108, 29, 29^{1/9} < 3/2, κ′ ≥ 1/6, C ≥ 324. (b): the start F₀ with 𝓜(F₀) ≤ η, the bound (3/2)^{n−1} ≤ ln(em), the case n = 0, and (6.4). Real and complex scalars.
* Section 6.4: both ranges of ln(em); every κ > 0 is possible, as the text says.

## 2. Statements with two checks

* **Proposition 10.** Step 1 (heavy vertices, forest, order of the signs, 4ε^{−2} ≤ n) and Step 2 are correct. The theorem of Erdős and Hajnal was opened: Definition 13.2 (p. 94) is |∪H′| ≥ 1+(k−1)t for all t ≤ s edges, Corollary 13.4 gives finite k-uniform systems with this property and with any chromatic number. The remark that this excludes cycles of length 2, …, s is correct.
* **Proposition 11.** Separation, (7.2), the two conditional means, the stopping rule ({ν > k} is known at time k−1), ‖D_k‖ ≤ 2+2/Λ ≤ 3, the lower bound c²t(k), Step 4 also if L(V) ≤ 2/c. Correct. Pisier's theorem is quoted correctly: his inequality is (1.12), without the initial term (checked in a later paper that states it; the article of 1975 itself is behind a paywall). [CP, Theorem 5] gives the bound that the text mentions.
* **Statements of version 1** (Theorems 1, 2, 6, Corollaries 3–5, Proposition 7, Sections 2–5): read again completely, no error. Only four lines of `main_v1.tex` changed, by added words; all numbers of theorems, equations and sections are the same, except Sections 1.3–1.5, now 1.4–1.6 (compared through the labels).
* The paper claims nothing beyond the sheets N141 and N142, except Theorem 8 and the remarks after it (Section 1 of this report).

## 3. Issues (all MINOR)

**M1 (abstract).** "the signs in the dual condition" cannot be understood without Section 1.3, because the dual condition contains only |x_j(f)|. New: "the signs of the numbers x_j(f) in the dual condition".

**M2 (Section 1.3, after Theorem 8).** Theorem 5.3 of [LS] is stated for subspaces of L² of a *probability* space, and its hypothesis speaks of exact vectors in the closure of the coefficient body. New text: the space of sequences is regarded as a subspace of L²[0,1] by means of an orthonormal sequence, and the hypothesis follows from (6.1) for η → 0 after passing to a subsequence with constant signs. (Checked: with M = 1 the limit has |u_j| = b_j on the support of b and 0 elsewhere.)

**M3 (proof of Lemma 6.1).** Say that a_j > 0 for j ∈ B, so that w > 0; both are used in the first line, and Lemma 2.2 says it in the same situation.

*Remark, no change required.* The abstract has about 2070 characters; the largest preprint server accepts 1920.

## 4. Sources, credit, style

* Opened for this version: Erdős–Hajnal 1966; [LS] Section 5 and its setting; [CP] Theorems 5 and 8; Crossref data of both new references. All 18 references are cited.
* Searches (arXiv, 22 December 2026: coefficient problem, plank problem with cotype, martingale cotype, discrepancy and chromatic number, upper 2-estimates; web): no earlier form of Theorem 8 or of Propositions 10 and 11. "As far as we know" is right.
* Author line, pdfauthor and the acknowledgment sentence are exact; no other names, tools or addresses; no internal jargon; no overfull lines; pages looked at.

## 5. Computations (`code_audit2_v2/check_new_parts.py`; evidence, not part of a proof)

Every constant of Section 6; Lemma 6.1 at about 79 000 random and adversarial configurations, real and complex (the mean is below Φ(F)−w/2 by at least w/4), with two controls (wrong factor, wrong gap) that fail; the iteration of Proposition 6.3 with 3000 indices, shifts and an adversary that keeps indices failing (98 steps in 24 runs, all inequalities hold); the martingale of Proposition 11 for ℓ¹-balls and six random bodies, with b^τ from linear programming; Step 1 of Proposition 10 on 2800 random hypergraphs.

*Note.* My first versions of the iteration test were too weak (one step per run), because the errors that I prescribed were repaired by the next step or by the falling level. The final version forces several steps.

## 6. For the sheets (not part of the paper)

Theorem 8 now has more than one independent line-by-line check. It contains item (x) of the sheet N141 and applies to infinite systems, which (x) does not. It can be named on the sheets.
