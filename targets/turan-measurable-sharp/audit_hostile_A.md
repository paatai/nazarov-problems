Curated by Paata Ivanisvili

# Hostile audit A: "N129, measurable sets: the constant 4 is right for sets of small relative measure"

Target: `targets/turan-measurable-sharp/constructor_A.md` (md5 93b863017dfc0849b373cdb651638b1a). Auditor A.
Started 29 December 2026, 16:59 Pacific time; finished 29 December 2026, 17:53 Pacific time.
Programs: `n129_measurable_code_audit/`. Not read: blind reconstructions and other audits of this target.
Numbers of lemmas, sections and formulas are those of the target. N = n − 1, ℓ = log L.

## 0. Verdicts

| claim | verdict |
|---|---|
| **Theorem A** (constant 4 + η for |E| ≤ δ_0|I|, uniformly in n and in all real frequencies) | **VALID WITH FIXES** |
| **Theorem A′** (level set form) | **VALID WITH FIXES** (the same one; and p ≢ 0 has to be assumed) |
| **Theorem B** (fixed n: δ^{n−1}G_n(δ) → 2^{2n−3}) | **VALID** as written (Section 10 does not use the faulty step) |

There is **one real gap**: the proof of Lemma 7(a). The sentence "an interval on which arg Ξ has total variation v contains at most 1 + v/2π points with Ξ = 1" is false: arg Ξ can come back to
the same multiple of 2π after an arbitrarily small variation. It is true where arg Ξ is monotone, but in Sections 4–9 arg Ξ is not monotone (the o(N) zeros of B_y and B_{y+d} near the real axis
contribute to (arg Ξ)′ with both signs). I give an explicit exponential sum with two centres for which the sentence fails, and a complete repair (Section 3, Issue 1; about fifteen lines): by Jensen's formula
arg Ξ has at most Cε_BN critical points on the spectral interval, so J splits into O(ε_BN) intervals of strict monotonicity, and Lemma 7(a) holds with the error 35ε_BN in place of 4ε_BN.
All later uses of Lemma 7(a) (7(b), Proposition 8, Section 9) go through with this error; no other constant changes. The gap is not fatal; after the replacement I found no other gap in the proofs of Theorems A and A′.

Everything else was checked line by line and found correct: Lemma 1, Lemmas 2–6, 7(b), 9–13, Propositions 14 and 18, Lemmas 15–17, the deductions in Section 11. The other issues are cosmetic.

## 1. Table: step – what I checked – result

| step | what I checked | result |
|---|---|---|
| (F1), (F3) | originals (Nazarov 1993, Theorem 1.5, Lemma 1.3) | quoted correctly |
| (F2) | original (Halász 1983, p. 259); real frequencies: usable on both sides; monotone in a | correct |
| (F4) | limit |J| → ∞ in Remez' inequality: 1 ≤ 2^{2m−1}q/a^m | correct |
| (F5)–(F8) | Bernstein–Walsh for disc and segment; simplex volume 1/k!; Poisson mean of log(1 + dist/r); zeros on the circle |z − a| = R; Harnack and gradient bound | correct |
| Lemma 1, filter | ψ̂, Poisson's formula, c_0 = rψ(0)/2 ≥ 1 (unimodality), Σp_j = c_0p | correct |
| Lemma 1, resolvent (a), (b) | 632ue^{−20u} < 1 for u ≥ ½; mean 6(N + 1) of the logarithmic sums; factors 7^N, 5^{N+1}, 2^{N+1} | correct |
| Lemma 1, T_j | residues in the half-strips; e^{K_0N/4}·C^N·K·(4/K)^{N_*} ≤ (C_3/√K)^{N_*} with C_3 independent of K; sum over the j with D_j large; number CKN² of the others | correct; no separation of frequencies is used |
| Lemma 1, end | choice of K after C_3 (N_* ≥ 11 makes K^{−N_*/2} beat CKN²); at most m + 1 terms in p_j^♮; F^♮; cases m = 0, m ≥ 1 | correct |
| (4.1)–(4.3) | signs, convergence for Im s < 0 and > 0 | correct |
| Lemma 2(a) | Blaschke factor (|τ| + ϱ)/3 < 1; Laplace integral on [0,1] and [1,∞); e^{R′ϱ} ≤ e^{N/2} for |s| ≤ 2R_5; disc D(−3iR/2, R/2) | correct |
| Lemma 2(b), (c) | S_y ≥ M_ye^{−PN}N^N; Jensen from R_4 to R_5: number of zeros ≤ (2PN + 32ε²LN)/(2εL − log 16) ≤ 24εN | correct, needs P = o(ε²L): true |
| Lemma 2(d) | ε_B log(R_3/R_1) ≤ 72ℓ^{−3}, 8R_3/R_4 tiny | correct |
| Lemma 3 | Newton + Hermite–Genocchi; valid for all τ ∈ ℂ, no upper limit for |τ| (needed in Section 9) | correct |
| Lemma 4 | the three parts of the integral; inequalities for φ; (F5) on −iσ; loss (C/θ)^{ε_BN}; α_1 = O(ℓ^{−3}) and ε_B log(C/θ) against θ²/200 = ℓ^{−2}/200 | correct |
| Lemma 5 | radii τ_0 < r_2, Harnack loss L^{−1/2}ℓ; zeros between ϱ^{1/2} and r_2 cost 2εL each, m_2 ≤ κr_2N + ε_aN; ε_a of both signs; β ≤ 4εL trivial by |F| ≤ 4ϱ | correct |
| Lemma 6 | 4κN zeros in D(a,8) cost e^{PN}; at most N(1 + ε_4²) near zeros; worst case ν = 1 − ε_4; number of cells; exponent 4.2ε | correct |
| **Lemma 7(a)** | count of the solutions of Ξ = 1 | **gap; repaired (Issue 1)** |
| Lemma 7(b) | |s − λ| ≥ max(H, |Re s − λ|) on Γ; k-th smallest distance ≥ (k − m_0)π/d; two factors kept for ∫_Γ|ds|; (πℓ²)^{m_0+1} = e^{αN}; no upper limit for d | correct with m_0 = ⌈35ε_BN⌉ |
| Section 7 | one centre: b_y ≤ e^α; several: |𝒴| ≤ 1 + 1/d, Σb_y ≤ e^α(1 + d)/π ≤ (2/π)e^α | correct |
| 8.1 | averaging for ξ_±: only points outside the core contribute; mean 2ε(N + 1) | correct |
| Lemma 9 | weak type bound (harmonic measure argument, zeros in both half-planes); order |μ_1| ≥ |μ_2| ≥ …, frequencies of f_{i−1} in [−2|μ_i|, 2|μ_i|]; geometric mean over F; (8.0) used for |E|^{−o} ≤ e^{Lo} | correct |
| Lemma 10 | y_0 = 20ℓ²N/w ≪ ϱ_0 = C_1ℓ⁴N/w; share C/ℓ² of the circle; lower bound of A on ∂Π_0 (cases μ − ξ_+ ≥ or < K_7q/2) | correct |
| Lemma 11 | minimality of q_* gives at most ⌊(1 − ε)N⌋ + 1 points in intervals of length q_*/2; Σ over a_W > a_0: εa_0 = ℓ² | correct |
| Lemma 12(a) | p_out is not a single exponential; (3εL − α)N/o ≥ 3L − o(L) | correct |
| Lemma 12(b), Step 1 | exponent −L + (−8 + 3 + 4.2)εL + O(ℓ⁶ + ε²L) = −L − 0.8εL + … | correct (margin 0.8 > 0.5) |
| Lemma 12(b), Step 2 | residues of p_∗; |A|^{−1} ≤ e^{Co} on |s| = R′; |p_∗| ≤ M_We^{−1.9εLN} near y; M_We^{−1.9εLN} ≥ e^{−LN}; (F1) costs e^{o(L+ℓ+C)} ≤ e^{1.05εLN} | correct (1.9 > 1.05) |
| Lemma 12(b), Step 3 | (8.3) with an absolute constant (this is where the core is needed); contour Γ_±, vertical side at the cut by (8.1), horizontal sides N/(2|s|), arc |s| = R′; X^{−N/2} integrable; K_7^{−3N/4} = e^{−3N log ℓ} | correct |
| Lemma 13 | |F_a| ≤ Ce^{−(a+log ℓ)/(2ε)}; case p_out = one exponential; Halász with a = 3/ℓ², J_{t_1} ⊂ I | correct |
| Section 9 | units (b_y scales with w_+); one centre; ℓd ≥ 1; ℓd < 1: F_g ⊃ disjoint half-cells of length ≥ d/2, Lemma 1 with r = ℓd, m = ⌈νN_1⌉, ν = C_1/ℓ, g_1 = ℓ^{−1/3} | correct with 35ε_BN in place of 4ε_BN |
| Lemma 15 | near-constancy of B_y by Cauchy; (c) with R = N/|τ|; maximum principle for f/Q and Q/f; factor 2^{−1/N} from (F4) | correct |
| Lemma 16 | at most N zeros in D(t,1/(κN)); k ≤ N − 1; exponent −h − 0.82L/N + C log(N + 1); N = 1 | correct |
| Lemma 17 | here B_y, B_{y+d} have no zeros in |s| < ϱ^{−1/2}, so (arg Ξ)′ ≥ d − 4Nϱ^{1/2} > 0: arg Ξ is strictly increasing and the count is right; Σ1/(i!(N−i)!) = 2^N/N! | correct |
| Proposition 18 | a_0 = Nℓ^{1/2} ≪ L/N; N = 1 by the case m = 0 of Lemma 1; two or more centres: (1 + d)/π < 1 | correct |
| Section 11 | sums with zero coefficients; choice L = log((4 + η)/δ); bounded L_k; lower bound by T_N | correct (p ≢ 0 in A′) |

## 2. Order of the constants

1. *Absolute:* 316, 30, 6 (quoted); K_0 = 40; C_3; then K = K(C_3); C_1 = 44K; C_5; C_7; the constants of (F7), (F8), Lemma 9. None depends on n, Λ, p, L.
2. *Given η:* L_0(η) from α(L) < η/2 and L ≥ L_0 (absolute). Then δ_0 = 4e^{−L_0}.
3. *Functions of L only:* ℓ = log L; ε = ℓ^{−4}, ε_4 = 8ε, ε_B = 24ε, ϱ = e^{−4εL}, θ = 1/ℓ, κ ≤ ℓ⁵, K_7 = ℓ⁴, a_0 = ℓ⁶, P ≤ Cℓ^C, τ_0 = L^{−2}, r_2 = L^{−3/2}, ν = C_1/ℓ, g_1 = ℓ^{−1/3}.
4. *N:* N ≥ ℓ^{10} (Sections 8, 9; there N_1 ≥ (1 − 2ε)N ≥ ℓ⁹) or 1 ≤ N < ℓ^{10} (Section 10, ϱ = e^{−L/(25N)}, κ = 12C_1). R_1 = ℓ⁶N, R_3 = L³N, R_4 = ϱ^{−1/2}N, R_5 = N/(4ϱ).
5. *Then arbitrary p, Λ, I;* from them q_*, w, q, ξ_±, Λ_in, Λ_out, f, E′, the windows, R′, the centres, d.

Inequalities that must hold for large L, all true and all independent of N, Λ, p: P ≪ ε²L (2(c), 6); 72ℓ^{−3} + ε_B log(Cℓ) ≪ θ² (4); κr_2εL → 0, ε_4ℓ → 0 (5); ε²L + ℓ⁶ ≪ εL (12); 8 − 3 − 4.2 > 0 and 1.9 > 1.05 (12);
CεN log ℓ ≪ N and K_7^{1/4} = ℓ ≥ C (12, Step 3); (log ℓ)/ε → ∞ (13); m_0 log ℓ/N = O(ℓ^{−4}log ℓ) → 0 (7(b)); ε_B ≪ 1/ℓ and g_1/ν = ℓ^{2/3}/C_1 → ∞ (Section 9); N² , L^C ≤ e^{αN} for N ≥ ℓ⁹.
There is no circularity. Remark for the sheet: Lemma 4 as written needs 72ℓ^{−3} ≤ ℓ^{−2}(1/96 − 1/100), that is ℓ > 10⁵, and Step 3 needs ℓ ≥ C with C the constant of C^N; so the δ_0 of this proof is smaller than exp(−exp(10⁵)). The theorem is purely asymptotic.

## 3. Issues

### Issue 1 (TO BE FIXED, essential): Lemma 7(a)

*What is wrong.* With Ξ(x) = e^{ixd}B_y(x)/B_{y+d}(x) the text bounds the number of points of Λ in an interval by 1 + v/2π, v the total variation of arg Ξ. Two consecutive points with Ξ = 1 need not differ in arg Ξ by a
nonzero multiple of 2π. (arg Ξ)′ is d plus the Poisson kernels of the zeros of B_y in the upper and B_{y+d} in the lower half-plane minus those of the other zeros, and a zero at distance < 1/d from ℝ can make it negative.

*Explicit example* (`lemma7a_false_step.py`). d = 2π, h = 10^{−6}, B_0(s) = s + ih, B_d(s) = e^{−iγ}(s − ih), γ = 0.01, so arg Ξ = 2πx + 2arg(x + ih) + γ. Let Λ be N + 1 = 9 consecutive solutions of Ξ = 1 and
f(t) = Σ_{λ∈Λ}B_0(λ)e^{iλt}/ω′(λ). Then f has zeros of multiplicity N − 1 at 0 and at 2π (checked: |f^{(k)}| < 10^{−58} for k ≤ 6), and Λ contains the points −0.0013570 and −0.0002346, between which arg Ξ has the total variation 0.0058: two points with Ξ = 1, while 1 + v/2π = 1.0009.
The same construction works for every N (checked for N = 60, 200: `lemma7a_false_step_largeN.py`): the pair of close frequencies stays, the zeros at 0 and 2π have multiplicity N − 1 ≥ (1 − ε_4)N, the spread is ≤ N. So the false step fails also in the asymptotic range, in the setting (S) with κ = 1 and two true centres.

*The final inequality of 7(a) is not refuted by this* (for B_y, B_{y+d} with only the K near zeros the count |J|d/2π + K + 1 is classical), but it is not proved: the N far zeros perturb (arg Ξ)′ and could a priori create many oscillations where it is nearly 0.

**Replacement of Lemma 7(a) and of its proof (complete text).**

> **(a)** d ≥ 5/κ, and #(Λ ∩ J) ≤ |J|d/(2π) + 35ε_BN for every interval J.
>
> *Proof.* The discs D(y, ϱ), D(y + d, ϱ) are disjoint and lie in an open strip of width d + 2ϱ. By (F3) 2(1 − ε_4)N ≤ N + κN(d + 2ϱ)/(2π), so d ≥ 2π(1 − 2ε_4)/κ − 2ϱ ≥ 5/κ.
>
> We may assume J ⊂ [−S/2, S/2]. By (4.3) Ξ(x) = e^{ixd}B_y(x)/B_{y+d}(x) equals 1 at the points of Λ, and B_y, B_{y+d} do not vanish there. Let 𝒵 be the family of the zeros (with multiplicity) of B_y and of B_{y+d} in |s| < R_4, K = |𝒵| ≤ 2ε_BN (Lemma 2(c)); put σ_z = 1 for the zeros of B_y and σ_z = −1 for those of B_{y+d}. On ℝ, away from the real zeros, (arg Ξ)′ = D with
>
>  D(s) = d + h(s) + Σ_{z∈𝒵∖ℝ} σ_z (1/2i)(1/(s − z) − 1/(s − z̄)),
>
> where h is the corresponding sum over the at most 2N zeros with |z| ≥ R_4; h is analytic in |s| < R_4 and |h| ≤ 4N/R_4 = 4ϱ^{1/2} for |s| ≤ R_4/2. Let q(s) = Π_{z∈𝒵∖ℝ}(s − z)(s − z̄) and P = Dq; P is analytic in |s| < R_4.
>
> *P has at most 15K + 2 zeros in [−S/2, S/2].* The means over s_0 ∈ [κN, 2κN] of Σ_{𝒵}|Im z|/|s_0 − z|² and of Σ_{𝒵}log⁺(κN/|s_0 − z|) are at most πK/(κN) and 2K. So there is s_0 ∈ [κN, 2κN] with
>
>  (i) Σ_{𝒵}|Im z|/|s_0 − z|² ≤ 3πK/(κN), (ii) Σ_{𝒵}log⁺(κN/|s_0 − z|) ≤ 6K.
>
> By (i), K ≤ 2ε_BN and d ≥ 5/κ we have |D(s_0)| ≥ d − 4ϱ^{1/2} − 6πε_B/κ ≥ d/2, that is |P(s_0)| ≥ (d/2)q(s_0). Let |s − s_0| ≤ 8κN. Then |s| ≤ 10κN ≤ R_4/2, and |s − z|, |s − z̄| ≤ 8κN + |s_0 − z| ≤ 9 max(1, κN/|s_0 − z|)|s_0 − z| for z ∈ 𝒵. Expanding P = (d + h)q + Σσ_z Im z · q/((s − z)(s − z̄)) we get from (i), (ii)
>
>  |P(s)| ≤ (d + 4ϱ^{1/2} + 3πK/(κN))·81^Ke^{12K}q(s_0) ≤ 2d e^{17K}q(s_0).
>
> By Jensen's formula P has at most (17K + log 4)/log(8/2.5) ≤ 15K + 2 zeros in |s − s_0| ≤ 2.5κN, and this disc contains [−S/2, S/2].
>
> *Count.* The zeros of D and the real points of 𝒵 divide J into at most 16K + 3 intervals, on each of which arg Ξ is continuous and strictly monotone. An interval of this kind contains at most 1 + v/2π points with Ξ = 1, v the variation of arg Ξ on it. The variation of arg(x − z) over ℝ is π for z ∉ ℝ, so the sum of the v is at most |J|d + πK + 4ϱ^{1/2}|J| ≤ |J|d + πK + N/L. Hence #(Λ ∩ J) ≤ |J|d/2π + K/2 + N/L + 16K + 3 ≤ |J|d/2π + 35ε_BN. ∎

*Changes elsewhere.* In 7(b): "at most ud/π + 35ε_BN points", m_0 = ⌈35ε_BN⌉; (m_0 + 1)log(πℓ²) = O(ℓ^{−4}log ℓ)N, so the α of 7(b) is still ≤ 2/ℓ. In Section 9: C_1N_1/(2πℓ) + 35ε_BN_1 ≤ νN_1, ν = C_1/ℓ, for L large.
Section 7 uses only d ≥ 5/κ_0 and 7(b). The last sentence of the old proof ("With J = [−S/2, S/2] we get …") is not needed any more.

### Issue 2 (cosmetic): p ≢ 0
Theorem A′ and Propositions 8, 14, 18 are false for p = 0 (the set is then all of I), and the definition of an n-term sum in Section 0 admits it. Write "all n-term sums p ≢ 0". Theorem A is trivially true for p = 0.

### Issue 3 (cosmetic): Lemma 12, Step 1
"there is a centre y ∈ W": Lemma 6 is applied to W⁺ and its covering uses centres of W⁺. Take a maximal set of centres in W with mutual distances ≥ 2ϱ; the proof of the last statement of Lemma 6 gives again at most 2κ + 2 of them.
The same is done (correctly) in Section 9 with E′ ∩ ∪𝒲.

### Issue 4 (cosmetic): places outside the proof
Section 13, item 5: for a progression with m ≥ 2 zeros of p^{1/N} in I the normalised growth as δ → 0 is 4md/π with (m − 1)d ≤ |I| = 1, so its local maxima are 4m/(π(m − 1)) (d = 1/(m − 1), zeros at both ends of I; m = 2: 8/π), not 4m/(π(m − ½)); the latter value belongs to
the restricted problem in which |p| is measured at an end of I. This agrees with "two or more centres give at most 8/π".

### Addition that I recommend
E may be an interval J. So Theorem A also says something about the first half of N129: sup_I|p| ≤ ((4 + η)|I|/|J|)^{n−1} sup_J|p| whenever |J| ≤ δ_0(η)|I|. See Section 7.

## 4. The decisive points, own derivation

**4.1. Lemmas 2–5: why B_y is almost constant, and why the rates fit.** Exact model: deg B_y = N − mult_y(f), because B_y/ω = Σ_k f^{(k)}(y)·i/(is)^{k+1} near s = ∞; Lemma 2 is the stable form of this. Let y = 0 be a centre, M_0 = 1. (1) The (1 − ε_4)N zeros in D(0, ϱ) and Blaschke factors of D(0, 4) give |f(τ)| ≤ e^{PN}(|τ| + ϱ)^{(1−ε_4)N} for |τ| ≤ 1, and Nazarov's lemma gives (316|τ|)^N for |τ| ≥ 1.
(2) B_0/ω is the one-sided Laplace transform of f. So on |s| = R, CκN ≤ R ≤ N/(4ϱ): log max|B_0| ≤ N log N + PN + ε_4N log(R/N), first for |Im s| ≥ |s|/2, then everywhere by Bernstein–Walsh.
(3) f(τ) = (1/2πi)∮_{|s|=R_1}B_0e^{isτ}/ω ds gives log S_0 ≥ N log N − PN. (4) So log max|B_0| grows between R_1 = ℓ⁶N and N/(4ϱ) by at most 2PN + ε_4·4εL·N = (32 + o(1))ε²LN, while log((R_5/2)/(2R_4)) = 2εL − log 16.
Jensen: at most (16 + o(1))εN zeros in |s| < R_4 = e^{2εL}N. (5) Hence on |s| ≤ L³N the polynomial B_0 grows like one of degree 24εN: by e^{72εℓN} = e^{72ℓ^{−3}N}. *This is the point where ε = ℓ^{−4} is needed:*
the Laplace integral ∫τ^Ne^{−R′τ}dτ detects a deficiency of f on [0, τ_0] by a factor e^{−2θN} only with the gain e^{−cθ²N} (the phase φ(x) = x − 1 − log x is quadratic at x = 1, and R′ has to be moved by the relative amount θ off the saddle), so 72ℓ^{−3} and the
Bernstein–Walsh loss ε_B log(C/θ) have to be ≪ θ² = ℓ^{−2}. Both are. (6) Upper bound: Newton's formula with |γ_j| ≤ 2(2/R_3)^je^{α_1N}S_0 and divided differences of e^{iτ·} (Hermite–Genocchi: |·| ≤ |τ|^k/k! for real τ, *without any restriction on the spread or on |τ|*) give |f(τ)| ≤ 4e^{α_1N}(|τ|/b_0)^N for |τ| ≥ 4L^{−3}.
So one centre alone gives b_0 ≤ e^α|x_1 − y| ≤ e^α, for every Λ. (7) Measure: Q = Π(t − z_k) over the m_1 = (1 − ε_a)N zeros in D(0, ϱ^{1/2}); f/Q varies on D(0, τ_0) by e^{αN} plus 2εL for each of the m_2 ≤ (α/(εL) + ε_a)N zeros between ϱ^{1/2} and L^{−3/2}. Pólya:
|F| ≤ 4 exp{−(β − α − 2εLε_a)/(1 − ε_a)}, β = h − log b_0. A missing zero changes the exponent by β − 2εL ≥ 2εL > 0 if β > 4εL, and for β ≤ 4εL the bound 4e^{−β} ≥ 4ϱ is trivial. So |F| ≤ 4e^αb_0e^{−h} in all cases.

**4.2. Two centres: the count and the folding.** The count is proved in Issue 1. Given #(Λ ∩ [ξ − u, ξ + u]) ≤ ud/π + m_0 for all ξ, u, the N + 1 distances |ξ − λ| dominate, after omission of m_0 of them, the numbers kπ/d; at the height H = N/(ℓ²d) the omitted factors cost at most
(N/(Hd))^{m_0+1} = ℓ^{O(m_0)} = e^{αN}. So |ω(s)| ≥ e^{−αN}(π/d)^NN! on the contour, and (4.1) gives |f(x)| ≤ e^{αN}(d/π)^NS_{y_1}/N! = e^{αN}(d/(πb_{y_1}))^N as long as |Im s||x − y_1| ≤ N/ℓ. Equality (up to e^{o(N)}) for sin^N(πt/d). All centres have mutual distance ≥ d, so there are at most 1 + 1/d of them, and
Σb_y ≤ e^α(1 + d)/π ≤ (2/π)e^α.
*Robustness (sketch, not needed for the proof).* (4.2), (4.3) give the identity e^{isd}B_y(s) − B_{y+d}(s) = iω(s)∫_0^df(y + τ)e^{is(d−τ)}dτ. By Lemma 3 from both ends |f(y + τ)| ≤ e^{αN}(d/(b_y + b_{y+d}))^N on [0, d]; so at the points where the two terms on the left do not cancel,
|ω(s)| ≥ e^{−αN}N!(2/d)^N. This gives ½ in place of 1/π, hence Σb_y ≤ e^α(1 + d)/2 ≤ e^α, which is still enough for the constant 4. So the theorem does not hang on the sharp density d/2π.

**4.3. Far frequencies (Section 8).** Let p = p_in + p_out, o = |Λ_out| ≤ ε(N + 1), f = A(D)p = A(D)p_in. *Structure.* p_∗(t) = (1/2πi)∮_{|s|=R′}B_y(s)e^{is(t−y)}/(ω_in(s)A(s))ds satisfies A(D)p_∗ = (1/2πi)∮B_ye^{is(t−y)}/ω_in ds = f, so p − p_∗ lies in ker A(D),
a space of exponential sums with only o ≤ ε(N + 1) terms (this confirms p − p_∗ = p_out + u). *Sizes.* At a centre y ∈ W: |p_∗| ≤ M_W(N/R′)^{(1−ε_4)N_1}e^{PN} = M_We^{−(2−o(1))εLN} on V = [y − 2ϱ, y + 2ϱ], because R′ ≈ ϱ^{−1/2}N; |p| ≤ e^{−LN} on E′, and |E′ ∩ V| ≥ e^{−L−ℓ}.
Nazarov's lemma for p − p_∗ costs (C e^{L+ℓ})^{o} ≤ e^{(1+o(1))εLN} only. So |p_out + u| ≤ M_We^{−0.8εLN} in a neighbourhood of W⁺: the smallness of p_∗ (exponent 2ε: radius ϱ^{1/2} = e^{−2εL}) beats the number of far frequencies (exponent ε). This is why ϱ = e^{−4εL} is coupled with 1 − ε in the definition of q_∗.
*u is small by itself:* its frequencies have distance ≥ K_7q − q/2 from the core, |u| ≤ C^N(N/(K_7q))^{N_1}M_W ≤ e^{−3N log ℓ}M_W. The residues at single points μ close to ξ_± or to each other may be large; the contour Γ_± avoids them: on its vertical side all small factors |ξ_± − λ|, |ξ_± − μ| are controlled together by (8.1), on the horizontal
sides |Im s| = N. The estimate needs S_y ≤ C^NN^{N_1}M_W with an *absolute* C (not e^{PN}), and this is true because (1 − ε)N of the frequencies are in the core of length q ≤ 12C_1N and the others cost only K_7^{ε(N+1)} = e^{αN}. I recomputed all exponents: X^{−(1−ε)N+ε_BN+o} ≤ X^{−N/2}, K_7^{o} ≤ e^{αN}, C^NK_7^{−N_1} ≤ K_7^{−3N/4} for ℓ ≥ C.
*The sign of the balance in Step 1:* points of E′ that are not centres lose the factor e^{−(ε_4h − 4.2εL)}, M_W may be as small as e^{−(a_W+3εL)N}; 8 − 3 − 4.2 = 0.8 > 0. *No circle in the logic:* 12(a) uses only 9, 10; Step 1 uses 12(a); 12(b) uses Step 1; 13 uses 12(b) and 11(b).

**4.4. Lemma 1 in one line.** Cut p into the pieces p_j = p∗(ψe^{−ijg·}) with frequencies near jg, g = 4π/r. A frequency at distance ≥ KN/r from jg is damped by (4N_*/(r·KN/r))^{N_*} = (4/K)^{N_*}, which beats every loss C^N *because the kernel ψ has N_* > N factors and a compact support of length r/2* (so the smallness of p on an interval
of length r is inherited by p_j and, through the resolvent, by T_j). Close or coinciding frequencies do not matter, because the sums over groups of frequencies are written as contour integrals of p̂_t through good points ξ, where Σlog(3y_0/|λ − ξ|) = O(N). So the lemma is uniform in Λ. At most CN² pieces are not negligible at x_0; one of them has size ≥ c/N²,
and (F1) with m + 1 terms is applied to it.

**4.5. Uniformity in n and in the frequencies.** Every estimate in Sections 3–9 has the form e^{αN} with α = α(L) or e^{PN} with P ≤ Cℓ^C, and P appears only against ε²LN or εLN. Frequencies enter only through S ≤ κN, through the minimal length q_∗, and through logarithmic averages (points ξ, ξ_±, R′, s_0) for which the number of the frequencies is enough. No separation is used anywhere.
For N < ℓ^{10} the losses N^{CN}, ℓ^{CN} are ≤ ϱ^{−1/1000}, since L/(25N) ≥ L/(25ℓ^{10}) ≫ N log N. For a given L every N ≥ 1 belongs to exactly one of the two ranges N ≥ ℓ^{10}, N < ℓ^{10}, and L_0 does not depend on N; so no n is left out.

## 5. Quoted theorems

* **Nazarov 1993, Theorem 1.5** (Algebra i Analiz 5, no. 4; read in the author's version): "Let p(t) = Σ_{k=1}^n c_ke^{iλ_kt}, c_k ∈ ℂ, λ_1 < … < λ_n ∈ ℝ. If E is a measurable subset of I = [−½, ½], then sup_I|p| ≤ (316/μ(E))^{n−1} sup_E|p|." (F1) is this statement. The case of fewer than m + 1 terms follows as 316|J|/|F| ≥ 1.
* **Langer's lemma = Lemma 1.3 there:** at most (n − 1) + λΔ/2π zeros in an open vertical strip of width Δ, λ the spread; zeros with multiplicity (argument principle). (F3) is correct; the open discs used in the target lie in open strips.
* **Halász 1983, Theorem 1** (p. 259, original seen): |f(0)| ≤ 30n²e^{6n√a} max_{a≤x≤a+1}|f(x)| for Re λ_j ≥ 0, 0 < a ≤ 1. (F2) is correct. It is used once (Lemma 13), only in the form e^{CN/ℓ}; Theorem 2 of L. Lorch and D. Russell (Sofia 1988, p. 301; read with its proof) gives the same with k = ⌈a^{−1/2}⌉.
* **Remez/Pólya:** (F4) follows from Remez as in the text; it holds for complex zeros because |t − z| ≥ |t − Re z|.

## 6. Numerical tests (programs and outputs in `n129_measurable_code_audit/`)

They cannot reach the asymptotic range of the proof (ℓ > 10⁵); they test the statements and the mechanism.

1. `lemma7a_false_step.py`: the example of Issue 1 (60 digits).
2. `two_centres_family.py`: 36 exact families with two centres at distance d (N = 20, 30, 40; B_y of degree K = 0–4 with zeros near ℝ, B_{y+d} its reflection, Λ = N + 1 consecutive solutions of Ξ = 1). arg Ξ has up to 2K critical points, so it is really not monotone; always #(Λ ∩ J) − |J|d/2π ≤ 2K + 1;
 the folding bound holds with sup|f|^{1/N}/(d/(πb_y)) ≤ 1.0000 (equality for K = 0, the progression).
3. `attack_small_n.cpp` (quadruple precision): maximisation of F(p) = δ^N sup_I|p|/q_δ(p), q_δ(p) the level with |{|p| ≤ q_δ}| = δ, over the frequencies and N complex zeros; N = 2, 3, 4, 5, δ = 0.2, 0.05, 0.02; start families: small spread, progressions, two clusters, two scales, random; optionally spread ≥ 12 or ≥ 40.
 In no run F exceeded the Remez value δ^NT_N(2/δ − 1) (best ratio 0.9994); without a constraint all climbs run to coinciding frequencies. With spread ≥ 12: N = 2 gives two centres and the constant 1.73 at δ = 0.02 (predicted limit (8/π)2^{−1/2} = 1.80); N ≥ 3 gives one cluster of N frequencies and one far frequency
 (constants 2.01, 2.55, 2.91 for N = 3, 4, 5, below 4·2^{−1/N}): one far frequency (at a fixed distance) costs only a factor 1 − O(1/N) in the constant, so the elimination of far frequencies in Section 8 is really needed.
4. `attack_kernel.py` (ball arithmetic, 700 bits for N = 6, 2000 bits for the sharpest cases with N ≥ 10): the quantity |E| sup_I|p|²/∫_E|p|², maximised over Λ and over E = union of 1–3 intervals; N = 6, 10, 16, δ = 0.05, 0.01, four start families, spread ≥ 0, 8, 25, 80. The maximum was always the polynomial value for one interval at the end of I (ratio 1.0000, frequencies running together, the intervals of E merging);
 with spread ≥ 8, 25, 80 the ratio is 0.58–0.91, 0.06–0.43, 0.006–0.04. No sign of a constant above 4.
 (A first version of this program gave values far above the polynomial ones; the cause was a rounding error in my code, cross-checked with a second program, and not a counterexample.)
5. `lemma3_5_test.py` (4000 bits): Lemmas 2–5 directly, for 22 sums with N = 24, 40, 60, random frequencies in an interval of length κN (κ = 1, 2, 4; about a third of them at distances 10^{−6}–10^{−2} from another one), N − K zeros in [−r, r], r = 10^{−3}–10^{−6}, and K ≤ 6 other zeros. The number of zeros of B_0 in |s| < N/(4r)^{1/2} was exactly K in 18 cases, and 0 in the 4 cases
 in which the K other zeros are closer to 0 than about (4r)^{1/2} (at this resolution they are near zeros). For K = 0: sup|f(τ)|^{1/N}b_0/|τ| ≤ 0.99996 (Lemma 3), and the measure of the sublevel set at the cluster is 2^{−1/N}·4b_0e^{−h} up to 2·10^{−4} (Lemma 15(d)). For K > 0: the first ratio is at most 1.21 for K/N ≤ 0.05 and 1.46 for K/N = 0.1 (this is the factor e^{α_1} of Lemma 3; K/N is not small here),
 and the measure was always smaller than 4b_0e^{−h} (ratio 0.32–0.78), as the last step of Lemma 5 predicts.

## 7. Relation to the question of the sheet

The sheet asks for A_n^{meas} and A_∞^{meas} (best constant A in sup_I|p| ≤ (A|I|/|E|)^{n−1} sup_E|p| over *all* ratios |E|/|I|) and for A_n, A_∞ (E an interval), in particular whether A_∞ = 4. The theorem does **not** answer this. It proves the value 4 in the limit |E|/|I| → 0, uniformly in n and in the
real frequencies, and it is sharp there. What it gives for the sheet: (1) if A_∞^{meas} (or A_∞) is larger than 4, this comes only from sets with |E| ≥ δ_0|I|, δ_0 depending on the excess. (2) For intervals this is new information too: up to now the constant 4 was known only for |I| ≤ 2|J| (classical) and for small spread, and 2e for the other ratios;
now, for each η, the range where 4 + η is not known is 2 < |I|/|J| < 1/δ_0(η). It also sharpens a remark of Halász (1983, p. 259), who noted that Chebyshev polynomials show Turán's constant 2e(a + 1) (E = [a, a + 1], point 0) to be "rather sharp as a → +∞": for purely imaginary exponents the best base is (4 + o(1))(a + 1), a → ∞.
(3) For fixed n the extremal value for δ → 0 is known exactly. *Still open:* everything for |E|/|I| bounded below, hence A_n^{meas}, A_∞^{meas}, A_∞; bounds with e^{o(n)} for a fixed ratio; complex exponents; an explicit δ_0 (the proof gives less than exp(−exp(10⁵))).
The sentence proposed for the sheet (Section 16 of the target) is correct; I would add "in particular for E = J an interval" and "p ≢ 0" where the level set form is used, and in the proof in brief nothing has to be changed (it says "at most |J|d/2π + o(N)", which is what Issue 1 proves).

## 8. Novelty and credit

Short search on 29 December 2026 (web, and the papers quoted on the sheet): Nazarov 1993 (constants 316, 154, 14), Friedland–Yomdin (Studia Math. 218, 2013; metric span), Brudnyi–Yomdin (norming sets, arXiv:1312.6050), Borwein–Erdélyi (real exponents), Tikhonov–Yuditskii (trigonometric polynomials with an interval of frequencies),
Friedland (arXiv:2606.24823: "No sharpness is claimed for the absolute constant in the algebraic base"), R. Zhang (arXiv:2607.10501), Yu–Huang (arXiv:2607.17505). No statement about the base constant for sets of small relative measure, for measurable sets or for intervals, was found. Verdict: Theorems A, A′, B and Lemmas 1 and 7 are new as far as a short search shows.
Credit to be given: Nazarov (black box (F1), Langer's lemma in the form Lemma 1.3, and the elimination of one frequency by the logarithmic derivative, his Section 1.4, which is the model of Lemma 9; in geometric mean form also Friedland), Halász, Langer, Remez, Pólya. The Laplace/Newton/Hermite–Genocchi representation is classical in Turán's theory; its use through the
polynomials B_y and the equation e^{idλ} = B_{y+d}(λ)/B_y(λ) seems to be new.

## 9. Not checked

* Section 13 of the target (ideas tried, numerical remarks) except item 5; the programs `code_A/`.
* Whether Lemma 7(a) holds with the original error 4ε_BN (not needed).
* No formal verification; the constants C of (F7), (F8), Lemma 9 were followed only as "absolute".
