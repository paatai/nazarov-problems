Curated by Paata Ivanisvili

# Paper audit 1: `paper/ball-chords-brightness`

Audited: `main.tex`, md5 c1174dfedaac8f312f9aaa8522ca4f62 (15 pages; compiles without warnings; the text of `main.pdf` is the text of this source). Tuesday 22 December 2026, PT: start 09:22, first version 09:55, FINAL 10:05. The files of the other auditor were not opened.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 7.** Every proof was checked line by line; I found no gap. All identities were recomputed symbolically and all numbers in interval arithmetic (`code_audit1/`). `code_audit1/fixes.diff` contains the seven fixes; the result compiles without warnings (16 pages).
Beyond the audit there are two **optional** strengthenings by me (one author, checked by nobody else; Section 5):
(O1) `code_audit1/optional.diff` (apply it after `fixes.diff`): Theorem 1.2 for d = 7 without the additional hypothesis, by hand, and Theorem 1.4 also for k = (d−1)/2.
(O2) `code_audit1/extension_d20.md`: Theorem 1.2 for all 3 ≤ d ≤ 20 without the additional hypothesis; the final inequality is checked by a short program in interval arithmetic.
Neither is needed for the acceptance of the paper, and neither may be used before a second check.

| Statement | Proof in the text | Agrees with the record (`AUDIT.md`) |
|---|---|---|
| Theorem 1.1 (chords, ℝ³) | complete and correct | (A1), same statement |
| Theorem 1.2 (hyperplane sections; (a) 3 ≤ d ≤ 6, (b) d ≥ 7 with the inner ball) | complete and correct | (A2), same statement and same constant 2/d |
| Corollary 1.3 | correct; follows from Theorem 1.1 and from Makai–Martini, Theorem 3 (also from Theorem 1.2) | errata E1 respected |
| Theorem 1.4 (dimension k, near the ball) | complete and correct; one sentence on the order of the limits (F3) | (A3), same statement |
| Theorem 1.5 (infinitesimal version) | complete and correct | (A4), same statement |
| Remark 7.1 (k = (d−1)/2, d odd) — *not in the record* | **complete and correct** (Section 3) | new, one check now done |
| Remark at the end of Section 8 (even functions) — *not in the record* | **complete and correct** | new, one check now done |
| Section 9: "numerically … a small margin for d = 7" — *not in the record* | confirmed: min over η of (lower − upper bound)/η² is −0.006 for d = 7, −0.42 for d = 8, −0.76 for d = 9 | numerical statement, called so |

## 2. The proofs, line by line

* **Lemma 2.1.** (a) The chain rule for c^{−p} with convex Lipschitz c is right; semiconcave and semiconvex gives C^{1,1}. (b) Cauchy's formula and injectivity of the cosine transform on even measures. (c) (2.7) is the definition of the surface area measure; null sets have null preimages because g is bounded below; Lipschitz images of null sets are null, so s_K > 0 almost everywhere. (d) The multiplicity in the area formula is 1 almost everywhere because h_K is differentiable almost everywhere. Both fundamental forms recomputed; (2.8) checked at a point of an explicit surface to 30 digits.
* **Lemma 2.2.** Recomputed; also tested by finite differences on bodies without symmetry for p = 1, 2.
* **Lemma 2.3.** The inequality s_K(N(θ)) ≤ Q h_K(N(θ))^n needs N(θ) ∈ U and null preimages; both are there. Maximum over x recomputed. The weak maximum principle for F ∈ W^{2,∞} is enough.
* **Lemma 3.1.** Coarea formula, perimeter and Cauchy–Schwarz are used in the right directions; a possible singular part of the derivative of σ(E_τ) has the good sign. (3.3), and (b) through the length of {t ∈ [1,2]: 2c log t > τ}, are correct. γ_2,…,γ_5 and (3.2) confirmed.
* **Lemma 3.2.** Correct (values at θ and −θ, Ψ, spectral gap for the odd extension, Jensen with σ(Ω) ≤ ω/2).
* **Lemma 4.1.** The choice of θ is legitimate: Ñ^{−1}(E) has positive measure, and the exceptional sets at θ, N(θ), Ñ(θ) are null. (4.1) uses A < 1 when ε′ is moved to the left. (4.2) is h_K ≥ r_0.
* **Lemma 5.1** (named first in STATUS.md). The exponents of t in the tangent plane inequality, (1+κ)W, the cancellation of the terms without δ and x, m^nκ² − m^{n+1}κ(κ+η) = −m^{n+1}ηκ(1−kκ), the identity for M, and the last step were verified symbolically for n = 2,…,7. Only (4.2) is used to get α ≥ D. Random test of Φ ≥ g(α) with 2·10⁵ points for each of n = 2, 3, 4, 5, 6, 9: no violation.
* **Lemma 5.2.** Case 1: factorization and the bound of χ′ correct, equality at k = 1/3 is harmless. Case 2: all numbers confirmed. The conclusion (5.2) was also tested directly on a grid of (η, κ) for n = 2,…,7, 10, 20.
* **Section 5.3.** Coefficients on the left exact, on the right upper bounds; for n = 5 the four negative differences and both subcases confirmed in rational arithmetic. In case (b) D ≥ 2/(n+1) is the hypothesis, since V = β_n after the normalization.
* **Section 5.4.** Lemma 5.3 and the table confirmed in interval arithmetic; f_n is unimodal; M ≥ Q.
* **Section 6.** Lemma 6.1 (a)–(d), (6.2), (6.3), the polynomial of degree 6 and the cubic (Sturm sequence: no positive root), Lemma 6.2 and the facts (i)–(iv) are correct; in (i) one word is missing (F2). All 32 entries of the table are valid bounds on the correct side.
* **Section 7.** Second-order terms of ρ_K^n + ρ_L^n and of ∂_xΦ recomputed for general n, p. The bound ∂_xΦ > 0 is uniform in Q, because 2(2−q)^{−n−1} ≥ 2^{−n}.
* **Section 8.** (8.1), div div T, Bochner's formula with Ric = n−1, and the parity of Y are correct; (8.1) tested numerically for an explicit function. φ ∈ C³ is what is needed for T ∈ C².

## 3. The two remarks that nobody had checked

* **Remark 7.1.** ψ solves −Δψ = n since V′ψ′ = −nV. λ_n ≤ 1 follows from n∫ψ² ≤ ∫|∇ψ|² = n∫ψ; equality is impossible. (3.3) gives σ(E_τ) ≤ σ({ηψ > τ}), hence ∫_ΩF ≤ ½λ_nηω, and both terms in (7.2) get the factor λ_n. In the lower bound m = 2 is allowed (a² + b² = 2 + 2α², m < 3, 1+p ≤ n). So 2ϱ ≥ 2 + (n(1+p) − Cε)η² and 2ϱ ≤ 2 + (1+Cε)λ_n n(1+p)η²: contradiction. Values: λ_2 = 4 log 2 − 2 = 0.773, λ_4 = 0.737, λ_6 = 0.724. The last sentence is also right: for chords in ℝ⁴ the coefficients are 6.6 (upper) and 6 (lower).
* **Even functions.** T and Y are even, the hypothesis does not change if a constant is subtracted, and the maximum argument needs only ∫φ = 0. Correct.

## 4. Quotations, credit, literature

* *Quotations.* Questions 10 and 13 and the sentence before Question 13 agree word for word with the authors' file of the survey. Question 13 stands at the end of Section 7. The description of Question 11 is right. Problem 1 and "even in a small neighborhood of the unit ball" agree with the file of the second survey (Section 7 there; ℝ³).
* *Cited theorems, opened:* Makai–Martini, Theorem 3; Petty–Crotty, Theorem 4; Ryabogin–Yaskin, Corollary 2.3 (number confirmed); Hug, Corollary 1.2; the companion paper (mirror hyperplanes; P_K − M_K = ½V_φ up to third order). All say what the paper says. All DOIs and page numbers were compared with the publisher's data; no error.
* *Missing credit (F5).* The theorem that is dual to the subject of the paper is known: a star body whose sections through the origin of dimension i and of dimension j ≠ i have constant volumes is a ball centred at the origin (Gardner–Volčič 1994, Theorem 5.9; Gardner's book, Section 7.2). Gardner, who asked Question 13, states it in his lectures and in a joint paper, so an expert will expect it. I know the number 5.9 and the section of the book (first edition) from Gardner–Soranzo–Volčič, Discrete Comput. Geom. 21 (1999), 69–85, Introduction; I did not open the paper of 1994 or the book. The reduction to (2.1) is in the same section of the book.
* *Recent preprint (F6).* A. Zvavitch, arXiv:2608.29505 (30 August 2026), compares two bodies by all central sections and all projections at the same time. No overlap with the theorems here.
* *Novelty.* Searches (preprint server, publishers' data base, works that cite the survey, general web) gave no answer to Question 13 and no earlier version of Theorems 1.2, 1.4, 1.5. "As far as we know, these results are new" is justified. A paper of Haab (J. Differential Geom. 52 (1999)) announces more on two projection functions in the smooth case, but Howard and Hug point out errors in it; the paper is right not to rely on it.
* *Style.* Author line, metadata and Acknowledgments follow the house rules; no claim goes beyond the theorems.

## 5. Issues and fixes

| No. | Class | Place | Issue | Fix (in `fixes.diff`) |
|---|---|---|---|---|
| F1 | MINOR | Theorem 1.4, Sections 2.1, 5.4, 6.1 | B is the unit ball and also the map I + v⊗v − ∇²f | the ball is written 𝔹 (five places) |
| F2 | MINOR | Section 6.3 (i) | "R is increasing, because q and a_Q are non-increasing" also needs J(Q,a_Q) > 0 | one sentence: J(Q,a_Q) increases and is positive for Q = 4.9 (value 0.318…) |
| F3 | MINOR | Section 7, last display | "for ε′→0" is used while α still depends on ε′ | ε′ is kept on the left and removed after the minimization in α |
| F4 | MINOR | Section 5.3, table, n = 4 | 273.4, 348, 369 are upper bounds, but not the values "rounded up" | 273.3, 347.9, 368.9 |
| F5 | MINOR | Section 1.3; Section 2.1 | missing credit for two section functions | sentence and reference [GV94]; Section 7.2 of the book added in 2.1 |
| F6 | MINOR | Section 1.3, "Two bodies" | recent related preprint | one sentence and reference |
| F7 | MINOR | preamble | unused environment `question` | removed |

**(O1) `code_audit1/optional.diff`; needs a second check.** The estimate (3.3) is stronger than the spectral gap: ∫_ΩΨ(F) ≤ ∫_{S₊}Ψ(ηψ) ≤ ½ωΨ(λ_nη). So Lemma 3.2 becomes 2ϱ − 2 ≤ η log(2 − e^{−nλ_nη}). Consequences, with complete proofs in the diff:
1. *Theorem 1.2 for d = 7 without the additional hypothesis.* New parts: (5.2) for n = 6 with k_1 = k_0; the inequality (1−η)^{−6} − 1 − 6η > η e^{6γ_6η} log(2 − e^{−6λ_6η}), proved by hand in two cases (η ≤ 0.4 by coefficients, η ≥ 0.4 by two monotone functions); r_0 > 1/10 and one more line in the table for Q > 7⁶. The smallest relative margin is about 5 %. Numbers: `check_extension.py`. If the diff is used, copy `constants_n6.py` to `code/`.
2. *Theorem 1.4 for (d−1)/2 ≤ k ≤ d−1*; this absorbs Remark 7.1. The proof gives all k with λ_{d−1}(d−k) < k+1, for instance d = 6, k = 2 (λ_5 = 35/48).

**(O2) `code_audit1/extension_d20.md`; needs its own audit.** The proof of Lemma 2.3 gives more than (2.12), namely −ΔF + ((n+1)q−1)|∇F|² ≤ nη. The paper drops the gradient term. If it is kept, symmetrization and an explicit supersolution on the half-sphere give max F ≤ h(ηζ)/(2ζ), ζ = 1−η−η/n, where h(e_1e_2) is the entropy −Σe_i log e_i. This is much better than ηγ_n for moderate η, and with (O1) the two bounds contradict each other for all n ≤ 19. So the question in Section 9 would be open only for d ≥ 21. For large d the method fails; I have neither a proof nor an example there.

The record mentions a computer-assisted proof for d = 7 in the blind reconstruction, not audited. (O1) and (O2) are independent of it: I know only the sentence in `AUDIT.md`, Section 6. If (O1) or (O2) is used, the sheet and the record have to be changed first.

## 6. Files

`code_audit1/`: `check_identities.py` (symbolic), `check_numbers.py` (interval arithmetic, all numbers), `check_section9_and_bodies.py` (numerical statement of Section 9, tests of the lemmas), `fixes.diff`; for the optional parts `optional.diff`, `check_extension.py`, `constants_n6.py`, `extension_d20.md`, `check_d20.py`, `check_d20_radial.py`; outputs `*_output.txt`. Both scripts of the paper were run: all lines "ok".
