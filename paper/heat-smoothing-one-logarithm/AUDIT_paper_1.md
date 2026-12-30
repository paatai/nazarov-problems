Curated by Paata Ivanisvili

# Audit 1 of paper/heat-smoothing-one-logarithm (N213)

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue; 4 minor and 3 cosmetic changes (numbered list below). None of them concerns a proof or a constant.
md5 of the main.tex that was read: 26d4e72d5eb3bd6fe191150226564202 (commit 4a882a8ac).
Time: 30 December 2026, 01:23 to 01:32 PT. The report of the other auditor was not opened; the audit files of the target were not used.

## Table of statements
| Statement | Result |
|---|---|
| (2.1), (2.2), (2.3), notation | VALID |
| Lemma 3.1 (four points), Lemma 3.2 (noise) | VALID |
| Theorem 1.2, (4.1)–(4.6) | VALID |
| Lemma 5.1, (5.2), Theorem 1.1(a) (27), (b) (1/28) | VALID |
| Lemma 6.1 (3/4 and 2), Theorem 1.1(c) (1/75), p = 2 | VALID |
| Theorem 1.3(i), Hilbert space | VALID |
| Theorem 1.3(ii), Theorem 1.1 in Gauss space | VALID |
| Theorem 1.3(ii), Theorem 1.2 in Gauss space (new, not checked before) | VALID |
| Theorem 1.3, last sentence, all f in L^p (new, not checked before) | VALID |
| Section 1.3: log-convexity fails for p > 2 (new) | VALID (convexity would give rate d, against [Cort26, Theorem 5]) |
| Remarks 8.1, 8.2 | VALID |
| Section 1.1, credits | one sentence not supported by the source (change 1), one addition (change 3) |
| Section 1.2, Gauss space | true, credit missing (change 2) |
| Section 1.3, comparison with Poon | inexact (change 4) |

## Necessary changes (old text → new text; line numbers of main.tex)

**1. minor (attribution). Section 1.1, line 54.** The words "heat smoothing" do not occur in [MN14] (arXiv v3, the version that the paper cites; I did not see the journal version); the name is in [HMO17, Conjecture 1.1 (Heat Smoothing)].
Old: `They call this heat smoothing; the first statement implies the second by integration in $t$.`
New: `This is known as the heat smoothing conjecture, see \cite{HMO17}. The first statement implies the second by integration in $t$.`

**2. minor (missing credit). Section 1.2, line 105, and the entry [EI23], line 387.** [EI23] is cited only for the passage from the cube to Gauss space, but its main result is the Gaussian form of the weaker statement in dimension one, without a loss.
Old: `gives the Gaussian form of the conjecture with the additional factor $\log(ed)$ in all dimensions.`
New: `gives the Gaussian form of the conjecture with the additional factor $\log(ed)$ in all dimensions. For polynomials of one Gaussian variable the inequality $\|Nf\|_p\ge c_pd\|f\|_p$ is known without this factor, for all $1<p<\infty$ \cite[Corollary~2]{EI23}; for analytic polynomials on $\C^m$ it is known in all dimensions \cite[Theorem~3]{EI23}.`
Old: `(section number of the arXiv version)`
New: `(numbers of the arXiv version)`

**3. minor (missing credit). Section 1.1, end of line 60, and Section 1.2, line 75.** The project that accompanies [Cort26] contains a form for small times, with m² = min(1+⌊log₂d⌋, 1+max(0, log₂(1/t)))² (theorem `smallTimeBound`; announced in [Cort26, Section 8]). It is what Theorem 1.1(a) has to be compared with.
Old: `is possible as $d\to\infty$ \cite[Theorem~5]{Cort26}.`
New: `is possible as $d\to\infty$ \cite[Theorem~5]{Cort26}. The formal project that accompanies \cite{Cort26} (see Section~8 there) also contains, for real functions and $0<t\le1$, the bound for $\|P_tf\|_p$ with $1+\log_2\frac1t$ in place of $1+\lfloor\log_2d\rfloor$ and with a smaller constant.`
Old: `For $2<p\le4$ this improves the rate of \eqref{eq:Cort} by one factor $\log d$.`
New: `For $2<p\le4$ part (c) improves the rate of \eqref{eq:Cort} by one factor $\log d$, and part (a) improves the form for small times by one factor $\log(e/t)$.`

**4. minor. Section 1.3, line 108.** Poon's theorem is about the heat equation in R^n with the backward heat kernel as weight. The log-convexity of ‖P_tf‖₂² on the cube is not a case of it.
Old: `This is the simplest case of the monotonicity of the parabolic frequency function of Poon \cite{Poon96}.`
New: `This is an analogue of the monotonicity of the parabolic frequency function of Poon \cite{Poon96} for the heat equation in $\R^n$.`

**5. cosmetic. Section 7.2, line 359.** The fact is not in the last paragraph, but in the one with the definition of f_M.
Old: `where the polynomials $V_M$ converge to $v$ by the last paragraph.`
New: `where the polynomials $V_M$ converge to $v$, because $P_tf_M=(e^{-tN}f)_M$.`

**6. cosmetic. Proof of Lemma 3.1, line 168.** The letter d is the level in the rest of the paper.
Old: `(new meaning of $a$, $b$)`
New: `(new meaning of $a$, $b$ and $d$)`

**7. cosmetic. Comment lines 27–31, 73, 118, 376 ("PLACE …") of main.tex.** They are notes for the project; delete them before the source is given away.

## Optional improvements
1. Section 1.1: "as a weaker statement". For fixed p the two statements are equivalent up to the value of c_p (sheet N213, Section "Precise restatement" and item (i); companion paper heat-smoothing-real). Half a sentence would help.
2. After Lemma 3.1: it says that log E(P_tu)^q is convex in t for every function u > 0 and 1 < q ≤ 2 (the case g = k = 0, α = 1 of Section 4). This explains the lemma and the bound p ≤ 4.
3. The passage to the limit in Section 7.2 also carries (1.2) to Gauss space for all p ≥ 2; one sentence.
4. Title page: a date with the version, as in the companion papers.
5. Bibliography: [HMO17] is cited in Section 1.1 without the numbers of its results (Theorem 1.2 for d = 1, Theorem 1.3 for values in {−1,0,1}, numbers of the arXiv version); add them.
6. Sheet N213, item (ix), "Main ideas": "for L = log(e/T) the right side is at least 2qd/e" needs "for 0 < T ≤ 1" (for T ≥ 1 one takes L = 1).

## Sheet N213, item (ix)
Agrees with the paper: both heat bounds, the form E|f|^{p−2}fΔf, ‖Δf‖_p, Hilbert space, Gauss space, statement (G) of (viii) with the factor log(ed), p > 4 excluded, the conjecture open. The sheet already has the credit to [EI23, Corollary 2, Theorem 3] that is missing in the paper. No necessary change; after the audits the last sentence of "How it was checked" has to be updated.

## Sources
Opened and compared: [MN14] (arXiv:1207.4705v3: Lemma 5.4, Remark 5.5), [HMO17] (arXiv:1406.7855v3), [EI20] (arXiv:1902.02406, Theorem 11), [EI23] (arXiv:2011.01359v2), [IN22] (arXiv:1907.11359, Corollary 1.1), [HI26] (arXiv:2612.36345v1), [Cort26] (version 2, Theorems 1 and 5, Section 8, and the small-time file of the formal project), [HSL4]. Bibliographic data checked with DOI records, [EI23] with two web pages. Only abstract and secondary sources: [Poon96]. Not opened: [Mey84] (cited through [MN14]), the note of 18 November 2026 named in [HI26].

## Formal points
Title page and pdfauthor "Curated by Paata Ivanisvili"; acknowledgments sentence as prescribed; no other company or product names; no e-mail addresses; no undefined references, every entry of the bibliography is cited. Compiled in a temporary folder: the original and a copy with all seven changes give 8 pages each, without warnings.

---
# Working record

## Sections 1.5, 2, 3 (derived again line by line)
| statement | result |
|---|---|
| Notation: ∂_jw_S, Δ = ½Σ(u−u_j), kernel of P_t, positivity | VALID |
| (2.1), (2.2), (2.3) | VALID (∂_jΔ = (Δ+1)∂_j; the sum over i of (∂_i∂_ju)² gives Γ_2 over ordered pairs) |
| Lemma 3.1 | VALID. Recomputed: E(a−b)(βa+b) = 𝒦; R_jk expanded; first term antisymmetric under x → x^j; S; the sum over the four points of a face is 2(ad^β+a^βd)(1−β+βλ−λ^β)+2(bc^β+b^βc)(1−β+β/λ−λ^{−β}) ≥ 0 |
| Lemma 3.2 | VALID (variance of y_j is 1−e^{−2T}; σg = Σ|S|π_S, σ²k = Σ|S|(|S|−1)π_S) |

## Section 4 (Theorem 1.2), derived again
| step | result |
|---|---|
| (4.1), (4.2), (4.3), (4.4) | VALID: D²u = α²Δ²u + 2αΔg + 2αΔg + 4g + 4k |
| (4.5) | VALID |
| E u^{q/2}Y = −F'/2, (F')² ≤ 4F E Y² | VALID: (α/2)(β+1) = αq/2 |
| F''−4E Y²: α², α, 1 | VALID: qβ−β² = β, q−2β = 1−β, −1; the α-terms are equal; β−q = −1 |
| (4.6) and the last step with (4.5) | VALID: sign right, because 1/σ−1 ≥ 0; result 2(1/σ−1)F' |
| Gronwall, integral of χ along the line | VALID |

## Sections 5, 6 (Theorem 1.1), derived again
| step | result |
|---|---|
| Lemma 5.1 | VALID |
| (5.2) | VALID: 1−e^{−2} = 0.8647 ≥ 6/7; log(7/6) ≤ 1; L(T) = 1 for T ≥ 1 |
| (5.3), constant 27 | VALID: 4e(1+log 4) = 25.95 |
| Part (b), (5.4), 1/28 | VALID: 1−e^{−1/27} = 0.03636 ≥ 0.03571 |
| Lemma 6.1 (3/4, 2) and the sentence on 4(p−1)/p² | VALID: 3p²−16p+16 = (p−4)(3p−4) |
| (6.2), 8/3, 3/224 ≥ 1/75, p = 2 | VALID |

## Quotations and credits (sources opened: arXiv:1207.4705v3, 1406.7855v3, 2011.01359v2, 1902.02406, 1907.11359, 2612.36345v1, Cortooms v2 from hexagonmath.org)
* [MN14, Remark 5.5 (2), (3)] = (106), (107): the two questions are as in the paper. The words "heat smoothing" do NOT occur in [MN14] (arXiv v3); the name is from [HMO17, Conjecture 1.1 (Heat Smoothing)]. The sentence "They call this heat smoothing" is not supported by this version.
* [MN14, Lemma 5.4]: right (Meyer; min{t,t²}).
* [HMO17, Theorems 1.2, 1.3]: right.
* [Cort26, Theorem 1]: right (λ, L(d) = 1+⌊log₂d⌋, Hilbert space, constant 1). [Cort26, Theorem 5]: A_p(d) ≤ 2/p + O(√(log(d+1)/d)): right.
* [EI23, Corollary 2] proves d‖f‖_p ≤ T_p‖Nf‖_p for all 1 < p < ∞ in Gauss space of dimension one, and [EI23, Theorem 3] for analytic polynomials in all dimensions. The paper cites [EI23] only for the passage from the cube to Gauss space. This has to be mentioned after Theorem 1.3.
* [EI20, Theorem 11], [IN22, Corollary 1.1]: right ("bounds with other powers of t and d"; [EI20] for the exponents outside (3/2, 3) at first, the published version for all p).
* [Poon96]: bibliographic data right (DOI record). His theorem is about the heat equation on R^n with the backward heat kernel as weight; the log-convexity of ‖P_tf‖₂² on the cube is an analogue, not "the simplest case".
* Bibliographic data of [HMO17], [EI20], [IN22], [MN14], [Mey84] agree with the DOI records.
* [HSL4], the theorem on eight windows: λ between 0.81d and 0.92d, all dimensions, p = 4: the sentence in Section 1.2 is right.
* [Cort26, Section 8] says that his computer-checked project "proves a time-dependent refinement". I opened it (theorem smallTimeBound in SmallTime.lean, its statement SmallTimeBound in ExpectedHeat.lean): for p ≥ 2 and real d-tails E|P_tf|^p ≤ exp(−(p−1)dt/(65536 p m²)) E|f|^p with m = min(1+⌊log₂d⌋, 1+max(0, log₂(1/t))). So a bound with (log(e/t))² is known; Theorem 1.1(a) improves it by one logarithm for p ≤ 4. The paper should say so.
* No version of [Cort26] later than v2 (17 December 2026) and no better rate for p > 2 found on 30 December 2026.
* Own numerical test (n ≤ 7, random functions, random p in (2,4], t, T, L): Lemma 3.1, Lemma 3.2, (log F)'' ≥ χ(log F)', Lemma 5.1 and part (c): no violation.

## Section 7 (Theorem 1.3), derived again
| step | result |
|---|---|
| 7.1: (4.1) for sums over coordinates, Lemma 3.2 with vectors, |P_Th|² ≤ P_T|h|² | VALID |
| 7.1: (6.1) for vectors (affine in c = cos, endpoints c = ±1; cases a = 0 or b = 0) | VALID |
| 7.2: generating function of the elementary symmetric polynomials, degree and convergence of the coefficients, P_tf_M = (e^{−tN}f)_M, level | VALID |
| 7.2: (7.1) and Theorem 1.1 for polynomials | VALID |
| 7.2: all f ∈ L^p(γ_m;H), also dim H = ∞ (new, not checked before) | VALID: polynomials are dense, the projections π_k are bounded on L^p, e^{−tN} is a contraction |
| 7.2: Theorem 1.2 for polynomials (new, not checked before) | VALID: the law of S' given ε depends on S only; mean ρs, variance 1−ρ² > 0; by Berry–Esseen the convergence is uniform in s; moments ≤ C(1+|s|)^r; e^{−X}(log F_M)' nondecreasing is convexity in z; a pointwise limit of convex functions is convex; F ∈ C¹ |

## Section 8
Remark 8.1 VALID (for β > 1, n = 1 every R_11 < 0 if r ≠ 1). Remark 8.2 VALID (𝒬 = d for w_S).
