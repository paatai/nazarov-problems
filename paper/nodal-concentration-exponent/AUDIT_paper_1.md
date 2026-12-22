Curated by Paata Ivanisvili

# Paper audit 1 — `paper/nodal-concentration-exponent`, draft 1

*The optimal exponent in the exponential concentration of the number of nodal domains of random spherical harmonics* (15 pages). Tuesday 22 December 2026, Pacific time; started 03:44, first version 04:08, final 04:09.

Audited file: `main.tex` md5 `9458f8917d99197b66423a1abf834e75` (draft 1, state of 03:37; the order named the earlier md5 `423606b7…` "or later"). The file was the same at the end of the audit. The report of the second auditor was not opened.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 4.** All statements are correct as printed, and all proofs are complete, up to one missing half-sentence (M4). The four fixes are in `code_audit1/fixes.diff` (md5 `511506e2ae4f1d84e76abcca32798cf2`). It applies with `patch -p1`. The result compiles without warnings and without overfull lines (15 pages).

| Statement | Verdict |
|---|---|
| Theorem 1 (upper bound), Theorem 2 (lower bound), Corollary 3 (p_* = 1), Theorem 4 (change of the law) | correct, proof complete |
| Lemmas 2.1, 2.2, 3.1, 3.2, Proposition 3.3, Remark 3.4 | correct, proof complete |
| Lemmas 4.1–4.4, Proposition 4.5, Remark 5.1 | correct, proof complete |
| Lemmas 6.2–6.4, Remark 6.5 | correct, proof complete |
| Lemma 6.1 | correct; one inequality to be added (M4) |

## 2. The questions of the order

**Upper bound.** For 0 < ε ≤ ε₀ and n ≥ n₀(ε): P{|N/n² − a| > ε} ≤ 2 exp(−cεn/log^{5/2}(1/ε)). The exponent is 1 up to the factor log^{5/2}(1/ε); c and ε₀ are absolute. The factor is ℓ (height of the truncation) times ℓ (number of dyadic scales) times ℓ^{1/2} (time integral), ℓ = log(1/η). I counted it again.
Range of n: Theorem 1 gives no explicit n₀(ε), because no rate is known for E N/n² → a. If a is replaced by the mean, n ≥ ε^{−13} is enough (Remark 5.1, checked). The paper says clearly that nothing is claimed for smaller n, and that the older bound with ε^{3+κ}, uniform in n, is not contained in the new one.

**Lower bound; the event and its probability.** There is no explicit event. The law of f is changed: the variance of the modes |m| ≥ n cos ϱ about a fixed pole (concentrated in the band of half-width ϱ = 16ε/a around the equator) is multiplied by 1 + A²/ϱ. Under the new law γ′ the mean of N is at most (a − 2ε)n². Markov's inequality gives γ′{N < (a − ε)n²} ≥ ε/a. The explicit density of γ with respect to γ′ on the set where a χ² variable with about ϱ²n degrees of freedom is at most four times its mean (plus a constant) gives γ{N < (a − ε)n²} ≥ (ε/2a) exp(−2b(𝔡 + log(2a/ε))) ≥ exp(−48A²εn/a). All steps and constants are right.

**The deterministic lemma.** Lemma 4.1: if |u| + |∇u| ≥ β and |v| + |∇v| ≤ β⁴ on a disc of radius 3L + 2, then the local count of nodal lines of diameter about L at the centre changes by at most Cβ³/L. It is proved by a flow that moves the zero set of u to that of u + v by at most 2β³, in both directions in time; at most CL² lines are involved. Correct. It is used only outside an event of small probability (Lemma 4.4(b)), and not for a comparison of two laws; that comparison is Proposition 3.3.

**"The optimal power of ε".** It is p_*, the infimum of all p for which P{|N/n² − a| > ε} ≤ C(ε)e^{−c₀ε^p n} holds for 0 < ε < 1, n ≥ 1, with an arbitrary function C(ε). This is the definition on the sheet, and the statement p_* = 1 means: every p > 1 is admissible, no p < 1 is, p = 1 is open. It is a statement on two-sided deviations. The upper bound covers both tails; the lower bound is for the lower tail only. So the optimal power is 1 also for the lower tail alone. For the upper tail alone it is not known. The paper says this only in question (2) of Section 1.5; I propose one sentence after Corollary 3 (M1).

**The printed question.** Nazarov and Sodin (2009), Remark 1.2: "it would be nice to reduce the power 15 of ε to something more reasonable"; repeated in their survey of 2010, Section 5.4. The quotation in the paper agrees with the original word by word, including the italics. The answer is complete in the sense of the sheet N087: the best power is found. The paper claims nothing beyond the sheet; Remarks 3.4, 5.1 and 6.5 are not on the sheet and have complete proofs.

## 3. Statements that were not checked twice before (list in STATUS.md)

1. **Lemma 2.3** (new proof). Correct. The shift φ = x ∓ 10i gives the factor e^{−10|k|}; |sin(φ/2)| ≤ e⁵; |arcsin ζ| ≤ 2|ζ| for |ζ| ≤ ½; so λ_k(r)² ≤ e^{−9|k|} for |k| ≥ 16e⁵R, r ≤ 4R. The interior estimate for the gradient needs B(z,3) ⊂ B(x,4R), true for R ≥ 1.
2. **Lemma 2.4** (Erdélyi–Magnus–Nevai). Correct. |d^n_{kl}|² = (2/D)w p_m² with orthonormal Jacobi polynomials (also checked numerically, error 2·10^{−14}). The theorem is quoted correctly: I compared with its quotation in arXiv:1602.08626, p. 3 (bound C max(1, (α²+β²)^{1/4}) for the square root of the expression, all degrees, α, β ≥ −½). (2K+1)² entries of size CK/(n sin θ); ∫(sin θ)^{−1/2}dθ < ∞.
3. **Lemma 6.1** (new proof). Correct with M4.
4. **Lemma 6.2.** Correct, both cases (closure of the domain inside the disc, or reaching its boundary).
5. **Remark 5.1.** Correct: with η = c₂ε log^{−5/2}(1/ε) one has η^{−12} ≤ ε^{−13} for small ε, and every condition on n in Section 4 (n ≥ 100, K ≤ n, 3L + 4 ≤ c₁ν, Dτ ≤ η) follows from n ≥ η^{−12}.
6. **Remarks 3.4 and 6.5.** Correct. In 3.4 the trace of ∇²F₀(0) is ∫F̄(z)(|z|² − d)dγ_d because the covariance at t = 0 is (1 + s₀)I; y₂(0) = ϖ²/D and the additional term is C√η|ϖ|.

## 4. Main steps, re-derived

- **Proposition 3.3.** ‖∇^jF_t‖ ≤ (j!)^{1/2}σ_t^{−j/2}M. Lemma 3.1 is used twice for the second and third derivative in a direction, which gives (d/D)². The full third derivative is bounded by 6M²σ_t^{−3}τ. The first two derivatives vanish at the start: F₀ is even; ∇²Φ₀(0) commutes with the irreducible action and has trace zero by homogeneity. The comparison lemma for y′ ≤ α + 2β√y is proved correctly (the function ϱ − √y stays positive). Only ∫E|b_t|²dt ≤ 2ηD is used. The singularity at the end of the path costs √log(2/s₀) only, so the very small s₀ = η^{90} is harmless, and no condition links s₀ and n.
- **Lemma 3.2.** (c) with θ = ½ log(1/p); (d) with θ = ¼. Correct. The converse inequality of Lehec (his Proposition 1) holds for any filtration, which is needed for Π_xW.
- **Lemma 4.2.** Zeros on 2 · 25 geodesics; |k_t|² = P_n(cos((t − t̄)/ν)) ≤ e^{2|Im t|}; e^{−32L} compensates exactly. Correct.
- **Lemma 4.3.** max of 2J terms; ∫_{|z|≤δ}|z|^{−1/2}dγ₁ ≤ 2δ^{1/2}. Correct.
- **Lemma 4.4.** (b): net of CL²(βη)^{−2} points, probability Cβ³ at each, total Cη⁶. (c): β⁸/s₀ = β^{−1}. (d): the factor 1/ℓ of Lemma 3.2(c) cancels ℓ in M = Aℓ/L. Correct. The order of the constants (A, then C₃, then η₀) is consistent.
- **Theorem 4.** N_> ≤ length/(2L₁). The sum over L gives ℓ^{3/2}(Cℓ + 2ℓ)η.
- **Theorem 1.** Each tail is treated with its own conditional law; relative entropy log(1/γ(𝒜)). Correct.
- **Lemma 6.3.** Weak convergence of the measures μ_n^{z,z′} through their Fourier transform K(z_t, z′); no atoms at ±cos ϱ; tightness by the gradient bound; F^R is continuous at almost every sample of the limit. Correct.
- **Lemma 6.4.** α ≥ (2/π)√κ ϱ; E|Z|² = 4bα/π; |h| + |∇h| ≤ 3/80; the rectangle of area 2R₀ lies in the domain of 0. The order κ, R₀, T, A, ϱ₀ is consistent. Correct.
- **Section 6.3.** The bound a(1 − sin ϱ) + 4πκϱ(1 + 1/c₀) + ε ≤ a − 3ε for ϱ = 16ε/a. Correct.

## 5. Issues (all MINOR; exact text in `fixes.diff`)

- **M1 (Section 1.2).** After the proof of Corollary 3 say for which tails the power 1 is optimal. New sentences, and a label for Section 1.5.
- **M2 (Section 1.3).** Later literature on the concentration of component counts is missing: D. Beliaev, S. Muirhead, A. Rivera, Ann. Probab. 48 (2020), 2845–2893, Corollaries 1.6 and 2.18 (lower tail, rates from the decay of the covariance), and M. McAuley, arXiv:2601.04002, Corollary 2.5 (both tails). Neither gives a dependence on ε, and neither covers monochromatic fields; one sentence is enough.
- **M3 (Section 1.3).** The inequality closest in spirit is missing: S. Bobkov, G. Chistyakov, F. Götze, *Second-order concentration on the sphere*, Commun. Contemp. Math. 19 (2017), 1650058 (smooth functions on the sphere orthogonal to affine functions). N is a function on the sphere of the space of harmonics whose components of degree 1 and 2 vanish.
- **M4 (proof of Lemma 6.1).** 2 dist(z,m) = dist(z,z′) for the rotation by π about m holds only if dist(z,m) ≤ πν/2. This is true here, since dist(z,m) ≤ l/2 + l/4 < ¾ν. Add it.

No optional diff: I found no stronger statement. (A lower bound for the upper tail does not follow in the same way: a strong plane wave in the band only lowers the count, and beams that cross in a small cap lower it along the rest of their paths.)

## 6. Citations, novelty, style

- Opened and compared: Nazarov–Sodin (arXiv:0706.2409: Theorem 1.1, Remark 1.2, Claims 2.2–2.4, Sections 5 and 6), Rozenshein (arXiv:1604.00638: Theorem 1.3, exponent (d+2)² − 1), Priya (arXiv:2012.10302: Theorems 1.6, 1.9, 1.10, exponent 16), Lehec (arXiv:1006.3028: Proposition 1, Theorem 2), Gass et al. (arXiv:2512.17076: Corollaries 2.18, 2.19), Eldan (arXiv:1612.04346, Section 1.5), the companion paper (its Theorem 1.1 gives (1.2)). All quoted correctly, with the right numbers. Bibliographic data agree with Crossref and, for Rozenshein (vol. 2017, no. 22, 6990–7027), with the page of the journal. Not accessible: the text of Erdélyi–Magnus–Nevai (see Section 3).
- *Novelty.* Theorems 1, 2, 4 and Proposition 3.3 are new as far as I can tell (web and arXiv searches of 22 December 2026: nothing better than the exponent 15, apart from the companion paper). Before this work the exponent was 15 in the literature and 3 + κ in the companion paper; no non-trivial lower bound for p_* was known (lower bounds e^{−C(κ)n} for P{N < κn²} without a rate for κ → a: Nazarov–Sodin, Section 6; Priya, Theorem 1.8, for the plane). The credit for the tools is fair after M2 and M3.
- *Style.* Author line and pdfauthor "Curated by Paata Ivanisvili"; one unnumbered Acknowledgments subsection with exactly the required sentence, once; no other names of products, companies, models or assistants, no e-mail address, no internal jargon. Abstract and introduction claim nothing beyond the theorems. Section 1.4 is a correct summary of the proofs.

## 7. Numerical checks (evidence only; `code_audit1/`)

- `checks.py`, `checks.txt`: modes of high order for n = 3000 (|Y_k| ≤ 8^{−|k|} from |k| ≈ 11r on); sup of n sin θ|d^n_{kl}|²/(1 + |k−l| + |k+l|) ≈ 0.64 for n = 50, 200, 800; Dτ n^{1/2} bounded; for Gaussian changes of the law and rotation invariant functionals with K = 1 the change of the mean divided by η is constant (0.02–0.04) for η from 10^{−4} to 0.4, so it is linear in η and not of order √η; the covariances of Lemma 6.3 for n = 100, 400, 1600 converge to the stated limit; the exponents of Section 6.3.
- `sim_band.py`, `sim_band.txt`: n = 80, 100 samples per law. E N/n² = 0.0623 ± 0.0004. Under the law of Theorem 2 with ϱ = 0.2, 0.3, 0.4 the mean drops by 20%, 26%, 34% (A² = 20) and 24%, 33%, 39% (A² = 60), sin ϱ = 0.20, 0.30, 0.39; the relative entropy divided by ϱn is nearly constant for fixed A².
