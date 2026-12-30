Curated by Paata Ivanisvili

# N129, measurable sets: the constant 4 is right for sets of small relative measure

Problem sheet: `problems/N129-sharp-constant-in-tur-n-s-lemma/`. Target: (M) of `targets/turan-measurable-sharp/NOTE.md`. Constructor A.
Started 11:05 AM PT, 29 December 2026; ideas and target fixed 4:00 PM PT; first complete version of the proof 4:30 PM PT; final version 4:47 PM PT (all n ≥ 2, exact constant for fixed n; read once more line by line).

**Status: PARTIAL (N129, second half).** PROVED, waiting for audit and blind reconstruction: in the measurable Turán–Nazarov inequality the base constant is 4 + o(1) for sets E of small relative measure, uniformly in n and in all real frequencies (Theorem A): for every η > 0 there is δ_0 > 0 such that sup_I|p| ≤ ((4 + η)|I|/|E|)^{n−1} sup_E|p| for all n ≥ 2, all sums p of n exponentials with real frequencies and all measurable E ⊂ I with 0 < |E| ≤ δ_0|I|. For every fixed n the best constant for |E| = δ|I|, δ → 0, is asymptotically the value for polynomials, ½(4/δ)^{n−1} (Theorem B). Unconditional: only published theorems are used (Nazarov 1993, Halász 1983, Langer 1931, Remez 1936). **Not claimed:** (M) for ratios |E|/|I| that are not small, (X), any bound for A_n^{meas} better than 316 for all sets, N234, an explicit δ_0.

## 0. Claims

Notation: n ≥ 2, N = n − 1; an *n-term sum* is p(t) = Σ_{λ∈Λ} c_λe^{iλt}, Λ ⊂ ℝ, |Λ| = n, c_λ ∈ ℂ; |·| is Lebesgue measure.

> **Theorem A.** For every η > 0 there is δ_0 > 0 such that for all n ≥ 2, all n-term sums p with real frequencies, all bounded intervals I and all measurable E ⊂ I with 0 < |E| ≤ δ_0|I|
>
>   sup_I|p| ≤ ((4 + η)|I|/|E|)^{n−1} sup_E|p|.
>
> The constant 4 is best possible here (Chebyshev polynomials, E an interval, n → ∞).

> **Theorem A′ (level set form).** For every η > 0 there is L_0 such that for all L ≥ L_0, all n ≥ 2, all n-term sums p with real frequencies and all bounded intervals I
>
>   |{t ∈ I : |p(t)| ≤ e^{−L(n−1)} sup_I|p|}| ≤ (4 + η)e^{−L}|I|.

> **Theorem B (fixed n: the polynomial value is asymptotically exact).** For n ≥ 2 and 0 < δ < 1 let G_n(δ) be the supremum of sup_I|p|/sup_E|p| over all n-term sums p ≠ 0 with real frequencies, bounded intervals I and measurable E ⊂ I with |E| = δ|I|. Then for every n
>
>   lim_{δ→0} δ^{n−1}G_n(δ) = 2^{2n−3},
>
> the same limit as for algebraic polynomials of degree n − 1, for which the supremum is T_{n−1}(2/δ − 1) (Remez).

(So, for the constants A_n^{meas} of the sheet N129: if limsup_n A_n^{meas} > 4, then this is caused only by sets E whose relative measure |E|/|I| is bounded below.)

## 1. Claim ledger

| claim | tag |
|---|---|
| Lemma 1 (coarse scales) | [proved], Section 3 |
| Lemmas 2–5 (sums with many zeros near a point) | [proved], Section 4 |
| Lemma 6 (points without many zeros nearby) | [proved], Section 5 |
| Lemma 7 (two centres: folding) | [proved], Section 6 |
| Theorem A′ for bounded normalised spread, n ≥ (log L)^{10} | [proved], Section 7 |
| Lemmas 9–13 (arbitrary spread) | [proved], Section 8 |
| Proposition 14: Theorem A′ for n > (log L)^{10}, nonzero coefficients | [proved], Section 9 |
| Lemmas 15–17, Proposition 18: Theorem A′ for n ≤ (log L)^{10}, exact constant for fixed n | [proved], Section 10 |
| Theorems A, A′, B | [proved], Section 11 |
| (M) for |E|/|I| not small | open, not claimed |
| Section 13 (ideas tried) | as tagged there |

## 2. Conventions and tools

C denotes absolute constants ≥ 1 that may change from line to line. L is a large parameter, ℓ = log L,

  ε = ℓ^{−4}, ε_4 = 8ε, ε_B = 24ε, ϱ = e^{−4εL}, θ = 1/ℓ.

α denotes nonnegative quantities that depend only on L and tend to 0 as L → ∞; P denotes positive quantities bounded by Cℓ^C. Both may change from line to line. Note P = o(ε²L). *In Sections 3–9 all statements are for L ≥ L_0 (absolute) and for sums of order N ≥ ℓ^9* (Lemma 1: N ≥ 1). So factors like N^C and L^C are ≤ e^{αN}, and εN ≥ ℓ^5. The remaining range N < ℓ^{10}, where L is larger than exp(N^{1/10}), is treated in Section 10 by a simpler version of the same argument.

*(F1) Nazarov's lemma* (Algebra i Analiz 5 (1993), Theorem 1.5): if p is a sum with at most m + 1 real frequencies, m ≥ 1, J an interval and F ⊂ J measurable, |F| > 0, then sup_J|p| ≤ (316|J|/|F|)^m sup_F|p|. So |{t ∈ J : |p(t)| ≤ q sup_J|p|}| ≤ 316 q^{1/m}|J| for 0 < q < 1.

*(F2) Halász' theorem* (1983, Theorem 1; statement as on the sheet N129): for real frequencies |p(0)| ≤ 30n²e^{6n√a} max_{[a,a+1]}|p|, 0 < a ≤ 1. So for intervals J ⊂ J′, |J′ ∖ J| ≤ a|J|, 0 < a ≤ 1: sup_{J′}|p| ≤ 30n²e^{6n√a} sup_J|p|.

*(F3) Langer's lemma* (Bull. AMS 37 (1931); Lemma 1.3 of the paper in (F1)): if the frequencies of an n-term sum p (all c_λ ≠ 0) lie in an interval of length S, then p has at most N + Sb/(2π) zeros in every open vertical strip of width b (with multiplicities).

*(F4) Pólya's inequality:* for a monic polynomial Q of degree m ≥ 1, |{t ∈ ℝ : |Q(t)| ≤ q}| ≤ 4(q/2)^{1/m} ≤ 4q^{1/m}. (It follows from Remez' inequality |Q(x)| ≤ T_m(2|J|/a − 1)q, a = |{|Q| ≤ q} ∩ J|, x an end of J, if |J| → ∞.)

*(F5) Bernstein–Walsh:* if Q is a polynomial of degree ≤ m, then |Q(z)| ≤ (|z − a|/r)^m max_{|w−a|=r}|Q| for |z − a| ≥ r, and |Q(z)| ≤ (2|z − a|/h + 1)^m max_σ|Q| if σ is a segment with centre a and length 2h.

*(F6) Divided differences* (Hermite–Genocchi): for real μ_0, …, μ_k and ζ ∈ ℂ, |[μ_0, …, μ_k]e^{iζ·}| ≤ (|ζ|^k/k!) e^{|Im ζ| max|μ_i|}.

*(F7) Growth.* Let f be a sum with at most N + 1 frequencies, all in [−S/2, S/2], J an interval of length r, M = sup_J|f|, R ≥ r. Then |f(z)| ≤ M(CR/r)^N e^{S|Im z|/2} if dist(z, J) ≤ R. *Proof.* For real z this is (F1). f is bounded on ℝ and O(e^{S|Im z|/2}), so by Phragmén–Lindelöf log|f(x + iy)| ≤ S|y|/2 + (|y|/π)∫ log|f(t)| dt/((x − t)² + y²). By (F1) log|f(t)| ≤ log M + N log(316(1 + dist(t, J)/r)), and the Poisson mean of log(1 + dist(t, J)/r) is at most C + log(1 + (dist(x, J) + |y|)/r). ∎

*(F8) Blaschke factors.* Let f be analytic in a neighbourhood of the closed disc D(a, R), |f| ≤ e^U there, |b − a| ≤ R/4, f(b) ≠ 0, Υ = U − log|f(b)|. Let z_k be the zeros of f in D(a, R), β_k(z) = R(z − z_k)/(R² − (z − a)(z̄_k − ā)), and f = F·Πβ_k. Then F has no zeros, |F| ≤ e^U, log|F(z)| ≥ U − CΥ for |z − a| ≤ R/2, and |log|F(z)| − log|F(z′)|| ≤ C(r/R)Υ if |z − a|, |z′ − a| ≤ r ≤ R/4. *Proof.* U − log|F| ≥ 0 is harmonic in D(a, R) and at b at most Υ, because |β_k| ≤ 1. Use Harnack's inequality and the gradient estimate for positive harmonic functions. ∎

## 3. Coarse scales: fewer frequencies per scale give a better tail

**Lemma 1.** There are absolute constants C_1, C_5 with the following property. Let N ≥ 1, Λ ⊂ ℝ, |Λ| = N + 1, p a sum with frequencies in Λ, I a bounded interval, 0 < r ≤ |I|, m ≥ 0, and suppose that every interval of length C_1N/r contains at most m + 1 points of Λ. Let F ⊂ I be a union of intervals of length ≥ r, |F| > 0, a ≥ 0, and |p| ≤ e^{−aN} sup_I|p| on F. If m ≥ 1, then

  |F| ≤ C_5(C_5N²)^{1/m} e^{−aN/m} |I|.

If m = 0, then e^{aN} ≤ C_5N².

(For m = N this is (F1). The point is that m may be smaller than N if F is thick at the scale r.)

*Proof.* Let sup_I|p| = |p(x_0)| = 1 and N_* = N + 10.

*The filter.* Let ψ be the density of the sum of N_* independent random variables with uniform distribution on [−r/4N_*, r/4N_*]. ψ is even, unimodal, supported in [−r/4, r/4], so ψ(0) ≥ 2/r, and ψ̂(s) = ∫ψ(x)e^{−isx}dx = (sin(rs/4N_*)/(rs/4N_*))^{N_*}, |ψ̂(s)| ≤ (4N_*/(r|s|))^{N_*} e^{r|Im s|/4}. Let g = 4π/r. By Poisson's formula Σ_{j∈ℤ}ψ̂(s − jg) = (r/2)Σ_kψ(kr/2)e^{−iksr/2} = (r/2)ψ(0) =: c_0 ≥ 1, because kr/2 lies outside the support for k ≠ 0. Put

  p_j(t) = ∫p(t + x)ψ(x)e^{−ijgx}dx = Σ_λ c_λψ̂(λ − jg)e^{iλt}, j ∈ ℤ; so Σ_jp_j = c_0p and |p_j(t)| ≤ sup_{|x|≤r/4}|p(t + x)|.

*The resolvent.* For t ∈ ℝ let M_t = sup_{|x|≤r/2}|p(t + x)| and p̂_t(s) = Σ_λ c_λe^{iλt}/(s − λ). Let y_0 = K_0N/r, K_0 = 40.

(a) *|p̂_t(s)| ≤ 3M_t/|Im s| if |Im s| ≥ y_0.* Let Im s = −y < 0. Then p̂_t(s) = i∫_0^∞p(t + τ)e^{−isτ}dτ. By (F1) |p(t + τ)| ≤ (632τ/r)^NM_t for τ ≥ r/2, and (632τ/r)^Ne^{−yτ/2} ≤ (632ue^{−20u})^N ≤ 1, u = τ/r ≥ ½. So |p̂_t(s)| ≤ M_t(1/y + 2/y). For Im s > 0 use τ < 0.

(b) *In every interval of length y_0 there is a point ξ with Σ_{λ∈Λ, |λ−ξ|<3y_0} log(3y_0/|λ − ξ|) ≤ 6(N + 1) (a good point); and |p̂_t(ξ + iη)| ≤ C^NM_t/y_0 for good ξ and |η| ≤ y_0.* The first statement follows by averaging over ξ, as ∫log⁺(3y_0/|u|)du = 6y_0. Let ω_l = Π_{|λ−ξ|<3y_0}(s − λ)/(3y_0), ω_f = Π_{|λ−ξ|≥3y_0}(s − λ). Then p̂_tω_l = Q/ω_f with a polynomial Q of degree ≤ N. On D(ξ, 2y_0) the quotient |ω_f(s)/ω_f(s′)| is at most 5^{N+1}, and by (F5) |Q| ≤ 7^N max|Q| over the disc D(ξ + 3iy_0/2, y_0/2), where Im s ≥ y_0, |p̂_t| ≤ 3M_t/y_0 and |ω_l| ≤ 2^{N+1}. So |p̂_tω_l| ≤ C^NM_t/y_0 on D(ξ, 2y_0), and |ω_l(ξ + iη)| ≥ Π|ξ − λ|/(3y_0) ≥ e^{−6(N+1)}.

*Near and far frequencies.* Let K ≥ K_0 be a large absolute constant, C_1 = 44K; so 4KN_*/r ≤ C_1N/r. For j ∈ ℤ let ξ_j^± be good points, ξ_j^+ ∈ jg + [KN_*/r, 2KN_*/r], ξ_j^− ∈ jg − [KN_*/r, 2KN_*/r], Q_j = (ξ_j^−, ξ_j^+), and

  T_j(t) = Σ_{λ∈Λ∖Q_j}c_λψ̂(λ − jg)e^{iλt} = (1/2πi)∫_{Γ_+∪Γ_−}p̂_t(s)ψ̂(s − jg)ds,

Γ_+ the boundary of {Re s > ξ_j^+, |Im s| < y_0}, Γ_− that of {Re s < ξ_j^−, |Im s| < y_0}. By (a), (b) and |s − jg| ≥ KN_*/r on Γ_±,

  |T_j(t)| ≤ C^N(M_t/y_0)∫_{Γ_±}(4N_*/(r|s − jg|))^{N_*}e^{K_0N/4}|ds| ≤ (C_3/√K)^{N_*}M_t. (3.1)

If D_j = dist(jg, Λ) ≥ 3KN_*/r, we can start the contours at good points at distance between D_j/3 and 2D_j/3 from jg; then T_j = p_j, and the same estimate gives |p_j(t)| ≤ C^N(CN_*/(rD_j))^{N_*−1}M_t. Summing over these j (for each λ over the j with nearest point λ) we get Σ|p_j(t)| ≤ N_*²(C_3/√K)^{N_*}M_t (with a larger C_3). At most CKN² indices j remain; let J_0 be their set.

*A large piece.* By (F1) M_{x_0} ≤ 632^N. Fix K with 632C_3/√K ≤ e^{−10}. As c_0 ≥ 1, Σ_{j∈J_0}|p_j(x_0)| ≥ 1 − N_*²e^{−10N_*} ≥ ½. So there is j ∈ J_0 with |p_j(x_0)| ≥ 1/(CKN²), and, if K was chosen large enough, p_j^♮ := p_j − T_j satisfies |p_j^♮(x_0)| ≥ 1/(2CKN²) ≥ 1/(C′N²). p_j^♮ has at most m + 1 terms, because |Q_j| ≤ C_1N/r.

*Conclusion.* The components of F have length ≥ r. Let F^♮ be the set of the points of F at distance ≥ r/4 from the ends of their component; |F^♮| ≥ |F|/2. For t ∈ F^♮, |p_j(t)| ≤ e^{−aN}, and M_t ≤ 632^Ne^{−aN} by (F1), so |T_j(t)| ≤ e^{−aN} by (3.1). So |p_j^♮| ≤ 2e^{−aN} on F^♮. If m = 0, |p_j^♮| is constant, and 1/(C′N²) ≤ 2e^{−aN}. If m ≥ 1, (F1) for p_j^♮ gives 1/(C′N²) ≤ (316|I|/|F^♮|)^m·2e^{−aN}. ∎

## 4. A sum with many zeros near one point

**Setting (S)** for Sections 4–6: f(t) = Σ_{λ∈Λ}c_λe^{iλt}, |Λ| = N + 1, all c_λ ≠ 0, Λ ⊂ [−S/2, S/2], S ≤ κN, 1 ≤ κ ≤ ℓ^5. So the unit of length is chosen such that S/N is bounded by κ; the interval I plays no role yet. Let ω(s) = Π_{λ∈Λ}(s − λ), and for y ∈ ℝ

  B_y(s) = Σ_λ c_λe^{iλy} Π_{μ∈Λ, μ≠λ}(s − μ),

a polynomial of degree ≤ N. Then B_y(λ) = c_λe^{iλy}ω′(λ) ≠ 0 for λ ∈ Λ, and

  (4.1) f(y + τ) = (1/2πi)∮B_y(s)e^{isτ}/ω(s) ds = Σ_λ B_y(λ)e^{iλτ}/ω′(λ) (contour around Λ, τ ∈ ℂ),
  (4.2) B_y(s)/ω(s) = Σ_λc_λe^{iλy}/(s − λ) = i∫_0^∞f(y + τ)e^{−isτ}dτ for Im s < 0, = −i∫_{−∞}^0 f(y + τ)e^{−isτ}dτ for Im s > 0,
  (4.3) B_{y+d}(λ) = e^{iλd}B_y(λ) for λ ∈ Λ, d ∈ ℝ.

A point y ∈ ℝ is called a **centre** (of f) if D(y, ϱ) contains at least (1 − ε_4)N zeros of f. Put

  R_1 = ℓ^6N, R_3 = L^3N, R_4 = ϱ^{−1/2}N, R_5 = N/(4ϱ), M_y = sup_{|τ|≤1}|f(y + τ)|, S_y = max_{|s|≤R_1}|B_y(s)|, b_y = (N!/S_y)^{1/N}.

(If f(t) = (t − y)^N, then B_y is constant, and b_y = 1. In general f behaves near y like ((t − y)/b_y)^N.)

**Lemma 2.** Let y be a centre. Then
(a) |B_y(s)| ≤ M_ye^{PN}N^N(R/N)^{ε_4N} for |s| ≤ R, CκN ≤ R ≤ R_5;
(b) S_y ≥ M_ye^{−PN}N^N; so e^{−P} ≤ b_yM_y^{1/N} ≤ e^P;
(c) B_y has at most ε_BN zeros in |s| < R_4;
(d) |B_y(s)| ≤ S_y(R/R_1)^{ε_BN}e^{8NR/R_4} for |s| ≤ R, R_1 ≤ R ≤ R_4/4; in particular |B_y| ≤ e^{α_1N}S_y on |s| ≤ R_3 with α_1 = Cℓ^{−3}.

*Proof.* (a) By (F7) |f| ≤ M_ye^{PN} on D(y, 4). For a zero z_k ∈ D(y, ϱ) the Blaschke factor of D(y, 4) is at most (|τ| + ϱ)/3 at y + τ, |τ| ≤ 1. So |f(y + τ)| ≤ M_ye^{PN}(|τ| + ϱ)^{(1−ε_4)N} for |τ| ≤ 1, and |f(y + τ)| ≤ (316|τ|)^NM_y for |τ| ≥ 1. Let Im s ≤ −|s|/2, CκN ≤ |s| = R ≤ 2R_5, R′ = |Im s| ≥ R/2. In (4.2)

  ∫_0^1(τ + ϱ)^{(1−ε_4)N}e^{−R′τ}dτ ≤ e^{R′ϱ}Γ((1−ε_4)N + 1)R′^{−(1−ε_4)N−1} ≤ C^N(N/R)^{(1−ε_4)N}/R,

  ∫_1^∞(316τ)^Ne^{−R′τ}dτ ≤ 316^Ne^{−R/4}·4/R ≤ C^N(N/R)^N/R,

because R/N ≥ C. As |ω(s)| ≤ (3R/2)^{N+1}, (4.2) gives |B_y(s)| ≤ M_ye^{PN}N^N(R/N)^{ε_4N} for these s. The disc D(−3iR/2, R/2) consists of such points with R ≤ |s| ≤ 2R, and by (F5) |B_y| ≤ 5^N max|B_y| over this disc for |s| ≤ R.

(b) Let M_y = |f(y + τ)|, |τ| ≤ 1. By (4.1) with |s| = R_1 and |ω| ≥ (R_1/2)^{N+1} there, M_y ≤ R_1S_ye^{R_1}(2/R_1)^{N+1}. This gives the first claim; the second one follows from it and (a) with R = R_1, since (N/e)^N ≤ N! ≤ N^N.

(c) Let |s_1| ≤ R_1, |B_y(s_1)| = S_y. The disc D(s_1, 2R_4) contains {|s| < R_4}, and D(s_1, R_5/2) ⊂ {|s| ≤ R_5}. By Jensen's formula the number k of zeros in |s| < R_4 satisfies k log(R_5/(4R_4)) ≤ log max_{|s|≤R_5}|B_y| − log S_y ≤ PN + ε_4N log(1/ϱ), and R_5/(4R_4) = ϱ^{−1/2}/16. As P = o(ε_4 log(1/ϱ)), k ≤ 3ε_4N = ε_BN.

(d) Write B_y = QV, Q monic with the zeros of B_y in |s| < R_4, deg Q ≤ ε_BN. For |s|, |s′| ≤ R ≤ R_4/4 we have |V(s)/V(s′)| ≤ ((1 + R/R_4)/(1 − R/R_4))^N ≤ e^{4NR/R_4}, and max_{|s|≤R}|Q| ≤ (R/R_1)^{ε_BN}max_{|s|≤R_1}|Q|. Finally ε_B log(R_3/R_1) ≤ 72ℓ^{−3} and R_3/R_4 = L^3ϱ^{1/2} is tiny. ∎

**Lemma 3 (upper bound).** Let y be a centre. For τ ∈ ℂ

  |f(y + τ)| ≤ 4e^{α_1N}e^{S|Im τ|/2} S_y max(|τ|, 4L^{−3})^N/N!.

*Proof.* Let λ_1, …, λ_{N+1} be the points of Λ. Newton's formula gives B_y(s) = Σ_{j=0}^Nγ_jΠ_{i≤j}(s − λ_i) with γ_j = (1/2πi)∮_{|s|=R_3}B_y(s)Π_{i≤j+1}(s − λ_i)^{−1}ds, so |γ_j| ≤ 2(2/R_3)^je^{α_1N}S_y by Lemma 2(d). By (4.1) f(y + τ) = Σ_jγ_jΣ_λΠ_{i≤j}(λ − λ_i)e^{iλτ}/ω′(λ) = Σ_jγ_j[λ_{j+1}, …, λ_{N+1}]e^{iτ·}, and by (F6) the divided difference is at most e^{S|Im τ|/2}|τ|^{N−j}/(N − j)! ≤ e^{S|Im τ|/2}|τ|^{N−j}N^j/N!. If |τ| ≥ 4L^{−3} = 4N/R_3, the sum over j is at most Σ_j2(2N/(R_3|τ|))^j ≤ 4 times e^{α_1N}e^{S|Im τ|/2}S_y|τ|^N/N!. If |τ| is smaller, replace |τ|^{N−j} by (4L^{−3})^{N−j}. ∎

**Lemma 4 (lower bound on each side).** Let y be a centre, τ_0 = L^{−2}. Then sup_{0≤τ≤τ_0}|f(y + τ)| ≥ e^{−2θN}S_yτ_0^N/N!, and the same holds for −τ_0 ≤ τ ≤ 0.

*Proof.* By reflection we consider τ ≥ 0. Suppose |f(y + τ)| < e^{−2θN}S_yτ_0^N/N! on [0, τ_0]. Let R′ ∈ σ := [(N/τ_0)(1 + θ/4), (N/τ_0)(1 + θ/2)] and τ_2 = N/R′; so τ_0/(1 + θ/2) ≤ τ_2 ≤ τ_0/(1 + θ/4). By (4.2) |B_y(−iR′)| ≤ |ω(−iR′)|∫_0^∞|f(y + τ)|e^{−R′τ}dτ. We have τ^Ne^{−R′τ} = (τ_2/e)^Ne^{−Nφ(τ/τ_2)}, φ(x) = x − 1 − log x ≥ 0, φ(x) ≥ (x − 1)²/2 for x ≤ 1, φ(x) ≥ (x − 1)²/6 for 1 ≤ x ≤ 2, φ(x) ≥ (x − 1)/4 for x ≥ 2.
* On [τ_0, ∞) we use Lemma 3; τ/τ_2 ≥ 1 + θ/4, so this part is ≤ C(S_y/N!)(τ_2/e)^Ne^{α_1N−Nθ²/96}.
* On [0, (1 − θ/2)τ_2] we use Lemma 3: for τ ≥ 4L^{−3} the exponent is −Nφ ≤ −Nθ²/8, and for τ < 4L^{−3} we have (4L^{−3})^N ≤ (τ_2/e)^Ne^{−N}. So this part is ≤ C(S_y/N!)(τ_2/e)^Ne^{α_1N−Nθ²/8}.
* On [(1 − θ/2)τ_2, τ_0] the assumption gives |f|e^{−R′τ} ≤ (S_y/N!)e^{−2θN}τ_0^Ne^{−N(1−θ/2)} ≤ (S_y/N!)(τ_2/e)^Ne^{−θN}, as (τ_0/τ_2)^N ≤ e^{θN/2}.

As α_1 = Cℓ^{−3} and θ² = ℓ^{−2}, the integral is ≤ C(S_y/N!)(N/(eR′))^Ne^{−Nθ²/100}. Further |ω(−iR′)| ≤ (R′² + S²/4)^{(N+1)/2} ≤ R′^{N+1}e^{N/L}, because S/R′ ≤ κL^{−2}. So |B_y(−iR′)| ≤ S_ye^{−Nθ²/200} for all R′ ∈ σ. On the other hand let B_y = QV as in the proof of Lemma 2(d). The segment −iσ has length Nθ/(4τ_0) and lies, like {|s| ≤ R_1}, in {|s| ≤ 2N/τ_0}; by (F5) max_{|s|≤R_1}|Q| ≤ (C/θ)^{ε_BN}max_{−iσ}|Q|, and V changes at most by the factor e^{8N/(τ_0R_4/N)} = e^{8L²ϱ^{1/2}N}. So S_y ≤ e^{(Cε_Bℓ′+8L²ϱ^{1/2})N}max_{−iσ}|B_y| with ℓ′ = log(Cℓ). As ε_B = 24ℓ^{−4}, this contradicts the previous bound. ∎

**Lemma 5 (measure near a centre).** Let y be a centre, M_y ≤ e^{PN}, 0 < h ≤ 2L, and let F ⊂ [y − 2ϱ, y + 2ϱ] be measurable with |f| ≤ e^{−hN} on F. Then |F| ≤ 4e^αb_ye^{−h}.

*Proof.* Let τ_0 = L^{−2} and r_2 = L^{−3/2}, and let t_* ∈ [y, y + τ_0], |f(t_*)| ≥ e^{−2θN}S_yτ_0^N/N! (Lemma 4). By Lemma 3 |f| ≤ e^U in D(y, r_2), U = log(S_yr_2^N/N!) + αN. So Υ = U − log|f(t_*)| ≤ ℓN. Let f = F_0Πβ_k be the factorization (F8) for D(y, r_2), z_1, …, z_m the zeros of f in this disc. For t ∈ F, by (F8), |log|F_0(t)| − log|F_0(t_*)|| ≤ C(τ_0/r_2)ℓN ≤ αN, and |β_k(t)/β_k(t_*)| ≥ (1 − 4τ_0/r_2)|t − z_k|/|t_* − z_k|. By (F3) m ≤ N(1 + κr_2), and the number m_1 of zeros in D(y, ϱ^{1/2}) satisfies (1 − ε_4)N ≤ m_1 ≤ N(1 + κϱ^{1/2}). For these zeros |t_* − z_k| ≤ τ_0(1 + L²ϱ^{1/2}); for the other m_2 = m − m_1 zeros |t − z_k|/|t_* − z_k| ≥ ½ϱ^{1/2}/(ϱ^{1/2} + τ_0) ≥ ϱ^{1/2}. So, with Q the monic polynomial of the m_1 zeros in D(y, ϱ^{1/2}),

  −hN ≥ log|f(t)| ≥ log|f(t_*)| − αN + log|Q(t)| − m_1log τ_0 − 2εLm_2 (t ∈ F).

Put m_1 = (1 − ε_a)N, −κϱ^{1/2} ≤ ε_a ≤ ε_4, and β = h − log b_y. Then |m_1 − N||log τ_0| ≤ αN and 2εLm_2 ≤ 2εLκr_2N + 2εLε_aN ≤ αN + 2εLε_aN. So |Q(t)| ≤ exp{−(β − α − 2εLε_a)N} on F, and by (F4)

  |F| ≤ 4exp{−(β − α − 2εLε_a)/(1 − ε_a)}.

If β ≤ 4εL, then |F| ≤ 4ϱ = 4e^{−4εL} ≤ 4e^{−β} trivially. Let β > 4εL. If ε_a ≥ 0, then (β − 2εLε_a)/(1 − ε_a) ≥ β. If ε_a < 0, then (β + 2εL|ε_a|)/(1 + |ε_a|) ≥ β − |ε_a|β ≥ β − α, because β ≤ 2L + P (Lemma 2(b), M_y ≤ e^{PN}) and |ε_a| ≤ κϱ^{1/2}. In both cases |F| ≤ 4e^αe^{−β}. ∎

## 5. Points without many zeros nearby

**Lemma 6.** In the setting (S) let W be an interval of length 1, M = sup_W|f|, 0.9L ≤ h ≤ 2L. Then

  |{t ∈ W : |f(t)| ≤ e^{−hN}M, t is not a centre}| ≤ exp{−(1 + ε_4)h + 4.2εL}.

The set of all centres t ∈ W is contained in the union of at most 2κ + 2 intervals [y − 2ϱ, y + 2ϱ], y ∈ W a centre.

*Proof.* Let a be the midpoint of W. By (F7) |f| ≤ Me^{PN} on D(a, 8). Use (F8) with R = 8 and a point b of the closure of W with |f(b)| = M: f = F_0Πβ_k, |F_0| ≥ Me^{−PN} on W, and |β_k(t)| ≥ |t − z_k|/9 for t ∈ W. By (F3) there are at most 4κN zeros in D(a, 8). Put r_1 = ε_4²/κ. If t ∈ W and |f(t)| ≤ e^{−hN}M, then, since (r_1/9)^{4κN} = e^{−PN},

  (5.1) Σ_{|z_k−t|<r_1} log(|t − z_k|/9) ≤ −(h − P)N.

By (F3) this sum has at most N(1 + κr_1) = N(1 + ε_4²) terms.

Divide W into at most 8/ϱ + 1 ≤ 9/ϱ cells of length ≤ ϱ/4. Let c be the midpoint of a cell that contains a point t_1 as in the lemma, and Z_c the set of the zeros in D(c, ϱ/2) ⊂ D(t_1, ϱ), |Z_c| = νN. As t_1 is not a centre, ν < 1 − ε_4. For every t in the cell all other zeros have distance ≥ ϱ/4 from t. So (5.1) gives, with Λ_ϱ = log(36/ϱ) = 4εL + log 36, for every point t of the cell that belongs to our set

  Σ_{z_k∈Z_c} log|t − z_k| ≤ −N[h − P − (1 + ε_4² − ν)Λ_ϱ].

If ν = 0 this is impossible for large L. By (F4) the measure of the set of these t is at most 4 exp{−[h − P − (1 + ε_4²)Λ_ϱ]/ν − Λ_ϱ}, and this is largest for ν = 1 − ε_4: at most 4 exp{−(1 + ε_4)h + 2P + 2ε_4Λ_ϱ}. Multiply by the number 9/ϱ of the cells and note 2P + 64ε²L + C ≤ 0.2εL.

For the last statement take a maximal set of centres in W with mutual distances ≥ 2ϱ. The discs D(y, ϱ) are disjoint, each has at least (1 − ε_4)N zeros, and together at most N(1 + κ) zeros by (F3). ∎

## 6. Two centres: the folding mechanism

**Lemma 7.** In the setting (S) let y and y + d, d ≥ 2ϱ, be centres.
(a) For every interval J, #(Λ ∩ J) ≤ |J|d/(2π) + 4ε_BN. In particular d ≥ 5/κ.
(b) For every centre y_1 and every real x with |x − y_1| ≤ ℓd: |f(x)| ≤ e^{αN}(d/(πb_{y_1}))^N.

*Proof.* (a) We may assume J ⊂ [−S/2, S/2]. By (4.3) the function Ξ(x) = e^{ixd}B_y(x)/B_{y+d}(x) equals 1 at the points of Λ, and B_y, B_{y+d} do not vanish there. Write B_y = Q_1V_1, B_{y+d} = Q_2V_2 as in the proof of Lemma 2(d). The real zeros of Q_1Q_2 in J, at most 2ε_BN in number, divide J into at most 2ε_BN + 1 intervals, on each of which arg Ξ is continuous; an interval on which arg Ξ has total variation v contains at most 1 + v/2π points with Ξ = 1. The total variation of arg(x − z) over ℝ is π for z ∉ ℝ, and for |z| ≥ R_4, |x| ≤ S/2 its derivative is at most 2/R_4. So the sum of the total variations is at most |J|d + 2πε_BN + 2N|J|·2/R_4 ≤ |J|d + 2πε_BN + N/L. Hence #(Λ ∩ J) ≤ |J|d/2π + 3ε_BN + 1 + N/L. With J = [−S/2, S/2] we get N + 1 ≤ κNd/2π + 4ε_BN.

(b) Let H = N/(ℓ²d); so H ≤ κN/(5ℓ²). Let Γ be the boundary of {|Re s| ≤ S/2 + H, |Im s| ≤ H}. In (4.1), with y_1 for y and τ = x − y_1, we have |e^{isτ}| ≤ e^{Hℓd} = e^{N/ℓ} on Γ, and |B_{y_1}| ≤ S_{y_1}, because Γ ⊂ {|s| ≤ R_1}. For s ∈ Γ and λ ∈ Λ, |s − λ| ≥ max(|Re s − λ|, H). Fix two points λ′ ≠ λ″ of Λ and let ω = (s − λ′)(s − λ″)ω_2. By (a), for given ξ = Re s, at most ud/π + 4ε_BN points of Λ have distance ≤ u from ξ; so the k-th smallest distance u_k satisfies u_k ≥ (k − m_0)π/d, m_0 = ⌈4ε_BN⌉, and

  |ω_2(s)| ≥ H^{m_0}Π_{j=1}^{N−1−m_0}(jπ/d) = H^{m_0}(π/d)^{N−1−m_0}(N − 1 − m_0)!, s ∈ Γ.

Further ∫_Γ|ds|/(|s − λ′||s − λ″|) ≤ C/H by the Cauchy–Schwarz inequality. So

  |f(x)| ≤ e^{N/ℓ}S_{y_1}(C/H)H^{−m_0}(d/π)^{N−1−m_0}/(N − 1 − m_0)! ≤ e^{N/ℓ}C(πN/(Hd))^{m_0+1}·S_{y_1}(d/π)^N/N!,

and πN/(Hd) = πℓ², (m_0 + 1)log(πℓ²) ≤ αN. ∎

(For a progression with step 2π/d and a zero of order N at y the maximum of |f| is exactly S_y(d/π)^N/N!, up to a factor that is polynomial in N.)

## 7. Theorem A′ for bounded normalised spread

**Proposition 8.** Let κ_0 ≥ 1. There are α(L) → 0 and L_0(κ_0) such that for L ≥ L_0(κ_0), N ≥ 2ℓ^{10}: if the frequencies of the n-term sum p lie in an interval of length κ_0N/|I|, then |{t ∈ I : |p(t)| ≤ e^{−LN} sup_I|p|}| ≤ (4 + α(L))e^{−L}|I|.

*Proof.* Let I = [0, 1], sup_I|p| = |p(x_0)| = 1, E the set in question. If p has N′ + 1 nonzero coefficients and N′ < N/2, then |E| ≤ 316e^{−LN/N′} ≤ 316e^{−2L} by (F1) (E = ∅ if N′ = 0). If N/2 ≤ N′ < N, we use E ⊂ {|p| ≤ e^{−LN′}} and replace N by N′ and κ_0 by 2κ_0. So let all coefficients be nonzero. After multiplication by an exponential, p = f satisfies (S) with κ = κ_0 ≤ ℓ. By Lemma 6 (W = I, h = L, M = 1) the points of E that are not centres have measure at most e^{−L−3.8εL} ≤ αe^{−L}. Let 𝒴 be a maximal set of centres in I with mutual distances ≥ 2ϱ; it is finite, and the centres in I are covered by the intervals [y − 2ϱ, y + 2ϱ], y ∈ 𝒴. By Lemma 5 (M_y ≤ C^N by (F1))

  |E| ≤ αe^{−L} + 4e^αe^{−L}Σ_{y∈𝒴}b_y.

*Claim: Σb_y ≤ 1 + α.* If 𝒴 = {y}, Lemma 3 with y + τ = x_0 gives 1 ≤ 4e^{α_1N}(max(|x_0 − y|, 4L^{−3})/b_y)^N, so b_y ≤ e^α. If 𝒴 has at least two points, let d be the smallest distance; then |𝒴| ≤ 1 + 1/d and d ≥ 5/κ_0 by Lemma 7(a), so |x_0 − y| ≤ 1 ≤ ℓd for all y ∈ 𝒴 if L ≥ L_0(κ_0), and Lemma 7(b) with x = x_0 gives b_y ≤ e^αd/π for all y ∈ 𝒴. So Σb_y ≤ e^α(1 + d)/π ≤ (2/π)e^α < 1. ∎

So the constant 4 comes from one centre at the distance |I| from the maximum point; two or more centres give at most 8/π.

## 8. Far frequencies

From here on Λ is arbitrary. Let p = Σ_{λ∈Λ}c_λe^{iλt}, |Λ| = N + 1, all c_λ ≠ 0, I = [0, 1], sup_I|p| = |p(x_0)| = 1, E = {t ∈ I : |p(t)| ≤ e^{−LN}}, and assume

  (8.0) |E| ≥ 4e^{−L}.

**8.1. The scale w and the splitting of Λ.** Let q_* be the smallest length of a closed interval that contains at least (1 − ε)(N + 1) points of Λ, C_1 the constant of Lemma 1, and

  w = min{1, 4C_1N/q_*}, q = 4C_1N/w ≥ q_*, K_7 = ℓ^4.

After multiplication by an exponential the interval of length q_* lies in [−q/2, q/2]; the points of Λ in [−q/2, q/2] are called the core. There are at least (1 − ε)(N + 1) of them. By averaging (∫_{|u|<a/2}log(a/|u|)du ≤ 2a) there are points ξ_+ ∈ [K_7q, 2K_7q] ∖ Λ and ξ_− ∈ [−2K_7q, −K_7q] ∖ Λ with

  (8.1) Σ_{λ∈Λ, |λ−ξ_±|<K_7q/2} log(K_7q/|λ − ξ_±|) ≤ 4ε(N + 1),

because only points outside the core contribute. Let Λ_in = Λ ∩ (ξ_−, ξ_+), Λ_out = Λ ∖ Λ_in, o = |Λ_out| ≤ ε(N + 1), N_1 = |Λ_in| − 1 = N − o, p_in = Σ_{λ∈Λ_in}c_λe^{iλt}, p_out = p − p_in, D = −i d/dt,

  A(s) = Π_{μ∈Λ_out}(1 − s/μ), f = A(D)p = A(D)p_in = Σ_{λ∈Λ_in}c_λA(λ)e^{iλt}.

So f is a sum of order N_1 with nonzero coefficients and with frequencies in an interval of length 4K_7q = 16C_1ℓ^4N/w.

**Lemma 9 (elimination).** There is E′ ⊂ E with |E ∖ E′| ≤ |E|/ℓ and |f| ≤ e^{−(L−α)N_1} on E′.

*Proof.* *Weak type estimate: if g is a sum with at most N + 1 frequencies, all in [−2m, 2m], m ≥ N, then |{t ∈ I : |g′(t)| > sm|g(t)|}| ≤ C/s for s > 0.* Let |g(b)| = sup_I|g| = 1, b ∈ I. By (F7) |g| ≤ e^{Cm} on D(b, 4). With (F8) for D(b, 4), g = F_0Πβ_k; by Jensen's formula (radii 4 and 8 in (F7)) there are at most Cm zeros in D(b, 4), β_k′/β_k = 1/(t − z_k) + O(1) on I, and F_0′/F_0 = O(m) on I by the gradient estimate. So g′/g = Σ_k1/(t − z_k) + O(m). It remains to see that |{t ∈ ℝ : |Σ_{k≤k_0}1/(t − z_k)| > u}| ≤ Ck_0/u. We may assume that all z_k are in the closed upper half-plane. Then G(ζ) = Σ1/(ζ − z_k) maps the lower half-plane into the upper one. Let v(z) be the harmonic measure of {x ∈ ℝ : |x| > u} at z in the upper half-plane; v ≥ ½ for |z| ≥ u, and v(z) = (2/(πu))Im z + O(|z|²) at 0. The function v∘G is positive and harmonic in the lower half-plane and Tv(G(−iT)) → 2k_0/(πu) as T → ∞, because G(−iT) ~ ik_0/T. By the Poisson formula (1/π)∫_ℝv(G(t))dt ≤ 2k_0/(πu), and v(G(t)) ≥ ½ where |G(t)| ≥ u.

*The elimination.* Order Λ_out such that |μ_1| ≥ |μ_2| ≥ …, and let f_0 = p, f_i = (1 − D/μ_i)f_{i−1}; so f_o = f. The frequencies λ of f_{i−1} satisfy |λ| ≤ max(|μ_i|, 2K_7q) ≤ 2|μ_i|, and |μ_i| ≥ K_7q ≥ N. So |f_i/f_{i−1}| ≤ 1 + X_i, |{t ∈ I : X_i > s}| ≤ C/s, and for every measurable F ⊂ I, |F| > 0, the mean of log|f_i/f_{i−1}| over F is at most |F|^{−1}∫_0^{|F|}log(1 + C/u)du ≤ log(C/|F|). Let F be the set of the t ∈ E with log|f(t)/p(t)| > o log(Cℓ/|E|). If |F| > |E|/ℓ, the mean over F of log|f/p| would be at most o log(C/|F|) < o log(Cℓ/|E|), a contradiction. On E′ = E ∖ F we have by (8.0) |f| ≤ e^{−LN}(Cℓe^L)^o = e^{−LN_1+o log(Cℓ)}, and o log(Cℓ) ≤ αN_1. ∎

**Lemma 10 (transfer between p, p_in and f).** Let J_t = [t − w/ℓ², t + w/ℓ²]. For all t ∈ ℝ

  |p_in(t)| ≤ e^{αN}sup_{J_t}|p|, |f(t)| ≤ e^{αN}sup_{J_t}|p_in|, |p_in(t)| ≤ e^{αN}sup_{J_t}|f|, with α ≤ C/ℓ.

*Proof.* Let g be a sum with frequencies in Λ, coefficients g_λ, M_t = sup_{J_t}|g|, ĝ_t(s) = Σg_λe^{iλt}/(s − λ), y_0 = 20ℓ²N/w, ϱ_0 = K_7q/4 = C_1ℓ^4N/w. As in the proof of Lemma 1(a) (with r = 2w/ℓ²), |ĝ_t(s)| ≤ 3M_t/|Im s| if |Im s| ≥ y_0.

*Near the cuts.* Let ξ = ξ_+ or ξ_−. We show |ĝ_t(ξ + iη)| ≤ e^{αN}M_t/y_0 for |η| ≤ y_0. Let ω_l = Π_{λ∈Λ,|λ−ξ|<ϱ_0}(s − λ)/(2ϱ_0). Then Φ = ĝ_tω_l is analytic in D(ξ, ϱ_0), and |ω_l| ≤ 1 there. As in the proof of Lemma 1(b), |Φ| ≤ C^NM_t/y_0 on D(ξ, ϱ_0/2): Φ is the quotient of a polynomial of degree ≤ N and a product of factors s − λ, |λ − ξ| ≥ ϱ_0, each of which varies at most by the factor 3; compare with the disc D(ξ + iϱ_0/4, ϱ_0/8), where Im s ≥ ϱ_0/8 ≥ y_0. Now let s_0 = ξ + iη. On the circle |s − s_0| = ϱ_0/4 the points with |Im s| < y_0 form a set of normalised measure ≤ Cy_0/ϱ_0 ≤ C/ℓ²; at the other points |Φ| ≤ 3M_t/y_0. By subharmonicity log|Φ(s_0)| ≤ log(3M_t/y_0) + CN/ℓ². Finally |ω_l(s_0)| ≥ Π|ξ − λ|/(2ϱ_0) ≥ e^{−4ε(N+1)} by (8.1).

*Conclusion.* Let Π_0 = {ξ_− ≤ Re s ≤ ξ_+, |Im s| ≤ y_0}, and let a(s) be analytic in a neighbourhood of Π_0, |a| ≤ e^{αN} on ∂Π_0. By the residue theorem and the two bounds for ĝ_t, |Σ_{λ∈Λ_in}g_λa(λ)e^{iλt}| = |(1/2πi)∮_{∂Π_0}ĝ_ta ds| ≤ e^{αN}M_t·C|∂Π_0|/y_0, and |∂Π_0|/y_0 ≤ Cℓ². We take g = p, a = 1; g = p_in, a = A; g = f, a = 1/A. On ∂Π_0 we have |s| ≤ 3K_7q, so |1 − s/μ| ≤ 4 for μ ∈ Λ_out and |A| ≤ 4^o. For a lower bound let μ ≥ ξ_+ (the case μ ≤ ξ_− is similar): |s − μ| ≥ μ − ξ_+. If μ − ξ_+ ≥ K_7q/2, then |1 − s/μ| ≥ (μ − ξ_+)/μ ≥ 1/5. If μ − ξ_+ < K_7q/2, then |1 − s/μ| ≥ (μ − ξ_+)/(3K_7q), and the product of these factors is at least 3^{−o}e^{−4ε(N+1)} by (8.1). So |A| ≥ e^{−CεN} on ∂Π_0. ∎

**8.2. Windows.** Divide I into ⌈1/w⌉ equal intervals W (windows) of length w_0 ∈ [w/2, w]. Let a_W = −(1/N)log sup_W|p| ≥ 0, a_0 = ℓ^6, and let 𝒲 be the set of the windows with a_W ≤ a_0 and |E′ ∩ W| ≥ ℓ^{−1}e^{−L}|W|. For W ∈ 𝒲 let W⁺ be the concentric interval of length w_+ = 3w_0 and M_W = sup_{W⁺}|f|.

**Lemma 11.** (a) For a ≥ 0 the union of the windows with a_W ≥ a has measure at most Ce^{−(1+ε)a}. (b) |E| ≤ (1 + α)|E′ ∩ ∪𝒲| + αe^{−L}.

*Proof.* (a) If w = 1, there is one window, and a_W = 0. If w < 1, then q_* = 4C_1N/w, and every interval of length C_1N/(w/2) = q_*/2 contains fewer than (1 − ε)(N + 1) points of Λ, so at most m + 1 points with m = ⌊(1 − ε)N⌋. Lemma 1 with r = w/2 ≤ w_0 gives the bound C_5(C_5N²)^{1/m}e^{−aN/m} ≤ Ce^{−a/(1−ε)}. (b) By (F1) |E ∩ W| ≤ 316e^{−(L−a_W)}|W| for every window. So the windows with a_W > a_0 contain at most

  316e^{−L}Σ_{a_W>a_0}|W|e^{a_W} ≤ Ce^{−L}(e^{−εa_0} + ∫_{a_0}^∞e^{a}e^{−(1+ε)a}da) ≤ Ce^{−L}ε^{−1}e^{−εa_0} = Ce^{−L}ℓ^4e^{−ℓ²}

of E. The windows with |E′ ∩ W| < ℓ^{−1}e^{−L}|W| contain together at most ℓ^{−1}e^{−L} of E′, and |E ∖ E′| ≤ |E|/ℓ. ∎

**Lemma 12.** Let W ∈ 𝒲 and M_W = e^{−bN}. Then
(a) −C ≤ b ≤ a_W + 3εL;
(b) |p_out| ≤ e^{−(a_W+log ℓ)N} on W.

*Proof.* *The unit of length.* We rescale t such that w_+ = 1. Then |W| = 1/3, 1/3 ≤ w ≤ 2/3, q = 4C_1N/w ∈ [6C_1N, 12C_1N], and by 8.1 the sum f (after this scaling) satisfies the assumptions (S) of Section 4 with N_1 in place of N, S = 4K_7q and κ = 100C_1ℓ^4 ≤ ℓ^5. Note N_1 ≥ (1 − 2ε)N.

(a) By Lemma 10 and (F1) |f| ≤ C^N on W⁺; so b ≥ −C. Suppose b > a_W + 3εL. If t ∈ W, then J_t ⊂ W⁺, and Lemma 10 gives |p_in| ≤ e^{−(b−α)N} on W. So |p_out| ≥ ½e^{−a_WN} at some point of W, and |p_out| ≤ e^{−LN} + e^{−(b−α)N} ≤ 2e^{−(a_W+3εL−α)N} on E′ ∩ W (note a_W ≤ a_0 = o(L)). p_out has at most o ≤ ε(N + 1) terms; it is not a single exponential, because then |p_out| would be constant. By (F1) |E′ ∩ W| ≤ 316(4e^{−(3εL−α)N})^{1/o}|W| ≤ e^{−2L}|W|, because the α of Lemma 10 is ≤ C/ℓ = o(εL). This contradicts W ∈ 𝒲.

(b) If Λ_out = ∅ there is nothing to prove.

*Step 1: a centre.* By Lemma 9 |f| ≤ e^{−(L−α)N_1} = e^{−hN_1}M_W on E′ with h = L − α − bN/N_1. By (a) h ≤ 2L and h ≥ L − α − (1 + 3ε)(a_0 + 3εL) ≥ 0.9L. By Lemma 6 (for f and W⁺) the points of E′ ∩ W that are not centres of f have measure at most exp{−(1 + 8ε)h + 4.2εL} ≤ exp{−L − 8εL + 3εL + 4.2εL + O(a_0 + ε²L + 1)} ≤ e^{−L−εL/2}. As |E′ ∩ W| ≥ (3ℓ)^{−1}e^{−L}, there is a centre y ∈ W with |E′ ∩ V| ≥ e^{−L−ℓ}, V = [y − 2ϱ, y + 2ϱ].

*Step 2: a solution of A(D)p_∗ = f that is small near y.* Let B_y, S_y, M_y, R_1, …, R_5 be as in Section 4 for f (with N_1 in place of N; note R_1 = ℓ^6N_1 ≥ K_7q), and ω_in(s) = Π_{λ∈Λ_in}(s − λ). By averaging there is R′ ∈ [R_4/16, R_4/8] with Σ_{μ∈Λ_out,|μ|<R_4}log(R_4/||μ| − R′|) ≤ Co. Let

  p_∗(t) = (1/2πi)∮_{|s|=R′}B_y(s)e^{is(t−y)}/(ω_in(s)A(s)) ds.

The poles in |s| < R′ are the points λ ∈ Λ_in, with residues c_λe^{iλt} (as B_y(λ) = c_λA(λ)e^{iλy}ω_in′(λ)), and the points μ ∈ Λ_out, |μ| < R′. So p_∗ = p_in − u, where u is a sum with frequencies in Λ_out. On |s| = R′ we have |A(s)|^{−1} ≤ e^{Co} (|1 − s/μ| ≥ 7/8 for |μ| ≥ R_4 and ≥ ||μ| − R′|/R_4 for |μ| < R_4), |ω_in(s)| ≥ (R′/2)^{N_1+1}, and |e^{is(t−y)}| ≤ e^{2ϱR_4} ≤ e^N for t ∈ V. By Lemma 2(a) and M_y ≤ C^NM_W

  |p_∗| ≤ M_We^{PN}(N/R′)^{(1−ε_4)N_1} ≤ M_We^{PN}(16ϱ^{1/2})^{(1−ε_4)N_1} ≤ M_We^{−1.9εLN} on V.

By (a) M_We^{−1.9εLN} ≥ e^{−LN}. So |p − p_∗| ≤ 2M_We^{−1.9εLN} on E′ ∩ V. Now p − p_∗ = p_out + u has at most o ≤ ε(N + 1) terms, all with frequencies in Λ_out. Let W⁺⁺ be the interval of length 7 concentric to W⁺. By (F1)

  |p_out + u| ≤ (316·7e^{L+ℓ})^o·2M_We^{−1.9εLN} ≤ M_We^{−0.8εLN} on W⁺⁺. (8.2)

*Step 3: u is small.* First, S_y ≤ C^NN^{N_1}M_W. (8.3) Indeed, for Im s ≤ −|s|/2 and C_7N ≤ |s| ≤ 2C_7N the integral in (4.2) is at most C^NM_y (use (F1) for τ ≥ 1; C_7 is a large absolute constant), and |ω_in(s)| ≤ (CN)^{N_1+1}K_7^{ε(N+1)}, because the core lies in |λ| ≤ 6C_1N. With (F5) as in the proof of Lemma 2(a) we get |B_y| ≤ C^NN^{N_1}M_W on |s| ≤ C_7N, and by Lemma 2(c) (B_y = QV, deg Q ≤ ε_BN) the maximum over |s| ≤ R_1 is larger by the factor (R_1/C_7N)^{ε_BN}e^{αN} ≤ e^{αN} at most.

Let Γ_+ be the boundary of {Re s > ξ_+, |Im s| < N, |s| < R′} and Γ_− the boundary of {Re s < ξ_−, |Im s| < N, |s| < R′}. Then u(t) = −(1/2πi)Σ_±∫_{Γ_±}B_y(s)e^{is(t−y)}/(ω_in(s)A(s))ds. Let t ∈ W⁺⁺, s ∈ Γ_+ and X = |s|/(K_7q) ≥ 1. We have
* |e^{is(t−y)}| ≤ e^{7N}; |B_y(s)| ≤ C^NX^{ε_BN}S_y by Lemma 2(d), because |s| ≤ R′ ≤ R_4/8 and K_7q ≤ R_1;
* |ω_in(s)| ≥ (K_7q/4)^{N_1+1}X^{(1−ε)N}e^{−5εN}: for the at least (1 − ε)(N + 1) points of the core |s − λ| ≥ Re s − q/2 ≥ |s|/4; for the other points of Λ_in |s − λ| ≥ ξ_+ − λ, and the product of these numbers is at least (K_7q/2)^{#}e^{−4ε(N+1)} by (8.1);
* |A(s)|^{−1} ≤ C^N(CK_7X)^{o}: the factors with μ < 0 are ≥ 1; for μ > 0 use the bound in the proof of Lemma 10 on the vertical side, |1 − s/μ| ≥ min(½, N/(2|s|)) on the horizontal sides, and the choice of R′ on |s| = R′.

Since K_7^o ≤ e^{αN}, the integrand is at most C^NS_y(K_7q)^{−N_1−1}X^{−N/2}, and ∫_{Γ_+}X^{−N/2}|ds| ≤ CK_7q. Γ_− is treated in the same way. With (8.3) and q ≥ N,

  |u| ≤ C^NN^{N_1}(K_7q)^{−N_1}M_W ≤ C^NK_7^{−N_1}M_W ≤ K_7^{−3N/4}M_W = e^{−3N log ℓ}M_W on W⁺⁺. (8.4)

*Step 4: conclusion.* By (8.2) and (8.4) |p_out| ≤ 2e^{−3N log ℓ}M_W on W⁺⁺. By Lemma 10 and (F1), M_W ≤ e^{αN}sup_{W⁺⁺}|p_in| ≤ e^{αN}(sup_{W⁺⁺}|p| + 2e^{−3N log ℓ}M_W), so M_W ≤ C^Nsup_W|p| = C^Ne^{−a_WN}. This gives (b). ∎

**Lemma 13.** e^{−CN/ℓ} ≤ sup_I|f| ≤ C^N.

*Proof.* The upper bound follows from Lemma 10 and (F1). For the lower bound we first show sup_I|p_in| ≥ ½. Otherwise |p_out(x_0)| > ½. By Lemma 12(b) |p_out| ≤ e^{−(a+log ℓ)N} on the union F_a of the windows W ∈ 𝒲 with a_W ≥ a (a ≥ 0). If p_out is a single exponential, then 𝒲 = ∅. Otherwise (F1) with at most o ≤ 2εN terms gives |F_a| ≤ 316(2e^{−(a+log ℓ)N})^{1/(2εN)} ≤ Ce^{−(a+log ℓ)/(2ε)}. By (F1) in each window, |E′ ∩ ∪𝒲| ≤ 316e^{−L}Σ_{W∈𝒲}|W|e^{a_W} = 316e^{−L}(|F_0| + ∫_0^∞e^a|F_a|da) ≤ Ce^{−L}e^{−(log ℓ)/(2ε)} ≤ αe^{−L}. By Lemma 11(b) |E| ≤ αe^{−L}, which contradicts (8.0).

So sup_I|p_in| ≥ ½. By (F2) with J = [w/ℓ², 1 − w/ℓ²], J′ = I, a = 3/ℓ², there is t_1 ∈ J with |p_in(t_1)| ≥ e^{−CN/ℓ}, and J_{t_1} ⊂ I. Lemma 10 gives sup_I|f| ≥ e^{−CN/ℓ}. ∎

## 9. Proof of Theorem A′ for N ≥ ℓ^{10}, all coefficients nonzero

**Proposition 14.** There is α(L) → 0 such that for L ≥ L_0, N ≥ ℓ^{10}, every sum p with exactly N + 1 real frequencies and nonzero coefficients and every bounded interval I: |{t ∈ I : |p(t)| ≤ e^{−LN} sup_I|p|}| ≤ (4 + α(L))e^{−L}|I|.

*Proof.* Let I = [0, 1], and let p be as in Section 8; if (8.0) fails there is nothing to prove. We apply Sections 4–6 to f with N_1 in place of N and with w_+ as unit of length: a point y is a centre if D(y, ϱw_+) contains at least (1 − ε_4)N_1 zeros of f. In the original unit b_y is multiplied by w_+, and L^{−3} is replaced by w_+L^{−3}. By Lemma 12(a) and Step 1 of its proof (which used only (a)) the points of E′ ∩ W, W ∈ 𝒲, that are not centres have measure at most e^{−L−εL/2}w_+. Let 𝒴 be a maximal set of centres in E′ ∩ ∪𝒲 with mutual distances ≥ 2ϱw_+. By Lemma 5 with h = L − α, and by Lemma 11(b),

  |E| ≤ (4 + α)e^{−L}Σ_{y∈𝒴}b_y + αe^{−L}.

It remains to show **Σ_{y∈𝒴}b_y ≤ 1 + α**. Let |f(x_1)| = sup_I|f| =: 𝔪, 𝔪 ≥ e^{−CN/ℓ} (Lemma 13).

*One centre.* If 𝒴 = {y}, Lemma 3 gives e^{−CN/ℓ} ≤ 4e^{α_1N_1}(max(|x_1 − y|, 4w_+L^{−3})/b_y)^{N_1}, so b_y ≤ e^α, because |x_1 − y| ≤ 1.

*Several centres.* Let d be the smallest distance of two points of 𝒴; |𝒴| ≤ 1 + 1/d. Write b_y = (d/π)e^{g_y}. By Lemma 7(b), whose α is at most 2/ℓ,

  (9.1) |f(x)| ≤ e^{−(g_y−2/ℓ)N_1} for y ∈ 𝒴, x ∈ ℝ, |x − y| ≤ ℓd.

If ℓd ≥ 1, then x = x_1 gives g_y ≤ C/ℓ for all y, and Σb_y ≤ e^α(1 + d)/π ≤ (2/π)e^α. Let ℓd < 1. For g > 0 let 𝒴_g = {y ∈ 𝒴 : g_y ≥ g} and F_g = ∪_{y∈𝒴_g}([y − ℓd, y + ℓd] ∩ I). F_g is a union of intervals of length ≥ ℓd, and |f| ≤ e^{−(g−C/ℓ)N_1}𝔪 on F_g by (9.1). By Lemma 7(a) every interval of length C_1N_1/(ℓd) contains at most C_1N_1/(2πℓ) + 4ε_BN_1 ≤ νN_1 points of Λ_in, ν = C_1/ℓ. So Lemma 1 (r = ℓd, m = ⌈νN_1⌉) gives |F_g| ≤ Ce^{−(g−C/ℓ)/(2ν)}. The sets (y − d/2, y + d/2) ∩ I, y ∈ 𝒴_g, are disjoint subsets of F_g of measure ≥ d/2; so |𝒴_g| ≤ (C/d)e^{−(g−C/ℓ)/(2ν)}. With g_1 = ℓ^{−1/3},

  Σ_yb_y = (d/π)Σ_ye^{g_y} ≤ (d/π)[e^{g_1}|𝒴| + e^{g_1}|𝒴_{g_1}| + ∫_{g_1}^∞e^g|𝒴_g|dg] ≤ e^{g_1}(1 + d)/π + C e^{−cℓ^{2/3}} ≤ 2/π + α < 1. ∎

## 10. The range 1 ≤ N < ℓ^{10}; every fixed n

Now L > exp(N^{1/10}). In this range a point near which p is very small has *exactly* N zeros nearby, there are no far frequencies, and the proof is simpler and exact. Notation in this section: 1 ≤ N < ℓ^{10}, L ≥ L_0, κ = 12C_1 (C_1 the constant of Lemma 1), ϱ = e^{−L/(25N)}. As L/N ≥ L/ℓ^{10}, all quantities of the form C^N, N^{CN}, ℓ^{CN} are ≤ ϱ^{−1/1000}. α denotes quantities that depend only on L and tend to 0 as L → ∞.

**Setting (S′):** f(t) = Σ_{λ∈Λ}c_λe^{iλt}, |Λ| = N + 1, c_λ ≠ 0, Λ ⊂ [−S/2, S/2], S ≤ κN. B_y, M_y as in Section 4, S_y = |B_y(0)|, b_y = (N!/S_y)^{1/N}. A *centre* is now a point y ∈ ℝ such that D(y, ϱ) contains at least N zeros of f. By (F3) every disc D(y, 1/(κN)), y ∈ ℝ, contains at most N zeros.

**Lemma 15.** Let y be a centre.
(a) |B_y(s) − B_y(0)| ≤ ϱ^{1/3}S_y for |s| ≤ ϱ^{−1/2}; in particular S_y > 0 and B_y has no zeros there.
(b) |f(y + τ)| ≤ (1 + ϱ^{1/4})S_y max(|τ|, ϱ^{1/4})^N/N! for all real τ.
(c) |f(y + τ)| = (1 + O(ϱ^{1/10}))S_y|τ|^N/N! for complex τ with |τ| = ϱ^{1/8}.
(d) If F ⊂ [y − 2ϱ, y + 2ϱ] is measurable, h > 0 and |f| ≤ e^{−hN} on F, then |F| ≤ 4(1 + α)·2^{−1/N}b_ye^{−h}.

*Proof.* (a) As in the proof of Lemma 2(a), |f(y + τ)| ≤ C^NM_y(|τ| + ϱ)^N for |τ| ≤ 1 and ≤ (316|τ|)^NM_y for |τ| ≥ 1; so |B_y(s)| ≤ C^NN^NM_y for CN ≤ |s| ≤ N/(2ϱ), Im s ≤ −|s|/2, and by (F5) for all |s| ≤ N/(4ϱ). As in the proof of Lemma 2(b), M_y ≤ C^NN^{−N}max_{|s|≤CN}|B_y|. So |B_y| ≤ C^Nmax_{|s|≤CN}|B_y| on |s| ≤ N/(4ϱ), and by Cauchy's estimate |B_y(s) − B_y(0)| ≤ C^Nϱ|s| max_{|s′|≤CN}|B_y(s′)| for |s| ≤ N/(8ϱ). With |s| ≤ CN we see that the maximum is at most 2|B_y(0)|, and (a) follows.

(b) We use Newton's formula as in the proof of Lemma 3, with the circle |s| = R = ϱ^{−1/2}: γ_0 = B_y(λ_1), |γ_0| ≤ (1 + ϱ^{1/3})S_y, and for j ≥ 1 we may replace B_y by B_y − B_y(0) in the integral for γ_j, so |γ_j| ≤ 2(2/R)^jϱ^{1/3}S_y. If |τ| ≥ ϱ^{1/4}, then 2N/(R|τ|) ≤ 2Nϱ^{1/4} ≤ ½ and |f(y + τ)| ≤ (1 + 5ϱ^{1/3})S_y|τ|^N/N!. If |τ| < ϱ^{1/4}, replace |τ|^{N−j} by ϱ^{(N−j)/4}.

(c) By (4.1) f(y + τ) = B_y(0)[λ_1, …, λ_{N+1}]e^{iτ·} + (1/2πi)∮_{|s|=R}(B_y(s) − B_y(0))e^{isτ}/ω(s)ds with R = N/|τ|; R ≥ S and R ≤ ϱ^{−1/2}. The integral is at most Rϱ^{1/3}S_ye^N(2/R)^{N+1} ≤ ϱ^{1/4}S_y|τ|^N/N!. By the Hermite–Genocchi formula the divided difference is ((iτ)^N/N!)∫e^{iξτ}dm(ξ) with a probability measure m on [−S/2, S/2], and ∫e^{iξτ}dm = 1 + O(S|τ|).

(d) By (F3) and the definition of a centre the disc D(y, ϱ^{1/8}) contains exactly N zeros z_1, …, z_N of f, and they lie in D(y, ϱ). Let Q(t) = Π(t − z_k). f/Q has no zeros in D(y, ϱ^{1/8}), and by (c) |f/Q| = (1 + O(ϱ^{1/10}))S_y/N! on the boundary circle, because |Q(y + τ)| = |τ|^N(1 + O(Nϱ^{7/8})) there. By the maximum principle for f/Q and Q/f this holds in the whole disc. So |Q| ≤ (1 + O(ϱ^{1/10}))e^{−hN}N!/S_y on F, and (F4) gives (d). ∎

**Lemma 16.** Let W be an interval of length 1, M = sup_W|f|, 0.9L ≤ h ≤ 2L. The set of the t ∈ W with |f(t)| ≤ e^{−hN}M that are not centres has measure at most e^{−h−L/(2N)}; it is empty for N = 1.

*Proof.* As in the proof of Lemma 6, with r_1 = 1/(κN): |f(t)| ≤ e^{−hN}M implies Σ_{|z_k−t|<r_1}log|t − z_k| ≤ −(h − C log(N + 1))N, and this sum has at most N terms. Divide W into at most 9/ϱ cells of length ≤ ϱ/4. Let c be the midpoint of a cell that contains such a t which is not a centre, and k the number of the zeros in D(c, ϱ/2); so k ≤ N − 1. For the points t of the cell in our set the other terms are ≥ log(ϱ/4); so, with Λ_ϱ = log(4/ϱ) = L/(25N) + log 4, Σ_{z_k∈D(c,ϱ/2)}log|t − z_k| ≤ −[(h − C log(N + 1))N − (N − k)Λ_ϱ]. This is impossible for k = 0. By (F4) the measure of the set of these t is at most 4exp{−[(h − C log(N + 1))N − (N − k)Λ_ϱ]/k}, which is largest for k = N − 1: at most 4exp{−(1 + 1/N)h + C log(N + 1) + 2Λ_ϱ/N}. Multiply by 9/ϱ and use h ≥ 0.9L and L/N ≥ ℓ². ∎

**Lemma 17.** Let y and y + d, d ≥ 2ϱ, be centres. Then d ≥ 5/κ, any two consecutive points of Λ have distance ≥ 2π/(d + ϱ^{1/3}), and for every centre y_1 and every x ∈ ℝ

  |f(x)| ≤ (1 + ϱ^{1/5})(d/(πb_{y_1}))^N.

*Proof.* The discs D(y, ϱ), D(y + d, ϱ) are disjoint; so by (F3) 2N ≤ N + S(d + 3ϱ)/(2π), which gives d ≥ 5/κ. By Lemma 15(a) B_y and B_{y+d} have no zeros in |s| < ϱ^{−1/2}; so on [−S/2, S/2] the function Ξ(x) = e^{ixd}B_y(x)/B_{y+d}(x), which is 1 on Λ by (4.3), has a continuous argument with derivative between d − 4Nϱ^{1/2} > 0 and d + 4Nϱ^{1/2} ≤ d + ϱ^{1/3} =: d′. So between two points of Λ the argument increases by at least 2π. Let λ_0 < … < λ_N be the points of Λ. Then |λ_i − λ_j| ≥ 2π|i − j|/d′ and |ω′(λ_i)| ≥ (2π/d′)^Ni!(N − i)!. By (4.1) and Lemma 15(a)

  |f(x)| ≤ Σ_i|B_{y_1}(λ_i)|/|ω′(λ_i)| ≤ (1 + ϱ^{1/3})S_{y_1}(d′/2π)^NΣ_i1/(i!(N − i)!) = (1 + ϱ^{1/3})(d′/d)^N·S_{y_1}(d/π)^N/N!. ∎

**Proposition 18.** There is α(L) → 0 such that for L ≥ L_0, 1 ≤ N < ℓ^{10}, every sum p with exactly N + 1 real frequencies and nonzero coefficients and every bounded interval I

  |{t ∈ I : |p(t)| ≤ e^{−LN} sup_I|p|}| ≤ (4·2^{−1/N} + α(L))e^{−L}|I|.

*Proof.* Let I = [0, 1], sup_I|p| = |p(x_0)| = 1, E the set in question, q_* = max Λ − min Λ, w = min{1, 4C_1N/q_*}. Divide I into equal intervals W (windows) of length w_0 ∈ [w/2, w], a_W = −(1/N)log sup_W|p|, and let a_0 = Nℓ^{1/2}. If w = 1, there is one window, a_W = 0. If w < 1, every interval of length C_1N/(w/2) = q_*/2 contains at most N points of Λ. For N ≥ 2 Lemma 1 (r = w/2, m = N − 1) shows that the windows with a_W ≥ a have total measure ≤ Ce^{−(1+1/N)a}, and as in Lemma 11(b) the windows with a_W > a_0 contain together at most Ce^{−L}(N + 1)e^{−a_0/N} ≤ αe^{−L} of E. For N = 1 Lemma 1 (m = 0) gives a_W ≤ C < a_0 for all windows.

Let W be a window with a_W ≤ a_0, and take the length w_+ = 3w_0 of the concentric interval W⁺ as unit. After multiplication by an exponential p satisfies (S′), because q_*w_+ ≤ 12C_1N. Let M = sup_{W⁺}|p| ∈ [e^{−a_0N}, C^N] and e^{−LN} = e^{−hN}M; so L − a_0 ≤ h ≤ L + C. By Lemma 16 the points of E ∩ W that are not centres have measure at most w_+e^{−L+a_0−L/(2N)} ≤ αw_+e^{−L}. Let 𝒴 be a maximal set of centres in E ∩ ∪{W : a_W ≤ a_0} with mutual distances ≥ 2ϱw_+. By Lemma 15(d) with h = L

  |E| ≤ αe^{−L} + 4(1 + α)2^{−1/N}e^{−L}Σ_{y∈𝒴}b_y (b_y in the original unit of length).

If 𝒴 = {y}, Lemma 15(b) gives 1 = |p(x_0)| ≤ (1 + ϱ^{1/4})(max(|x_0 − y|, ϱ^{1/4}w_+)/b_y)^N, so b_y ≤ 1 + α. If 𝒴 has several points, let d be the smallest distance; then |𝒴| ≤ 1 + 1/d, and by Lemma 17 with x = x_0 we have b_y ≤ (1 + α)d/π for all y ∈ 𝒴, so Σb_y ≤ (1 + α)(1 + d)/π < 1. ∎

## 11. Proof of Theorems A, A′ and B

*Theorem A′.* Let η > 0. By Propositions 14 and 18 there is L_0 such that the set E = {t ∈ I : |p(t)| ≤ e^{−LN}sup_I|p|} satisfies |E| ≤ (4 + η)e^{−L}|I| whenever L ≥ L_0, N ≥ 1 and p has exactly N + 1 frequencies with nonzero coefficients. If p is an (N + 1)-term sum with exactly N′ + 1 nonzero coefficients, 1 ≤ N′ < N, then E ⊂ {|p| ≤ e^{−LN′}sup_I|p|}, and we apply the result with N′ in place of N. If N′ = 0, then E = ∅. ∎

*Theorem A.* Let L_0 be the number of Theorem A′ for η/2, δ_0 = 4e^{−L_0}, |E| = δ|I|, 0 < δ ≤ δ_0, and L = log((4 + η)/δ) > L_0. If p ≠ 0 and sup_E|p| ≤ e^{−L(n−1)}sup_I|p|, then E is contained in the set of Theorem A′ and δ|I| = |E| ≤ (4 + η/2)e^{−L}|I| < δ|I|, a contradiction. So sup_I|p| < e^{L(n−1)}sup_E|p| = ((4 + η)/δ)^{n−1}sup_E|p|.

*Theorem B.* Let n be fixed, N = n − 1, and let p_k ≠ 0 be n-term sums, E_k ⊂ I_k, |E_k| = δ_k|I_k|, δ_k → 0, sup_{I_k}|p_k| = e^{L_kN}sup_{E_k}|p_k|. We have to show limsup δ_k^Ne^{L_kN} ≤ 2^{2N−1}. This is clear along subsequences with bounded L_k. If p_k has fewer than n nonzero coefficients, then e^{L_kN} ≤ (316/δ_k)^{N−1} by (F1), and δ_k^Ne^{L_kN} → 0. Otherwise, and if L_k → ∞, Proposition 18 gives δ_k ≤ (4·2^{−1/N} + o(1))e^{−L_k}, that is δ_k^Ne^{L_kN} ≤ 2^{2N−1} + o(1).

*The lower bounds.* For the polynomial T_N, E = [−1, 1] and I = [−1, 2/δ − 1] we have |E| = δ|I| and sup_I|T_N| = T_N(2/δ − 1) ≥ ½((1 + √(1 − δ))²/δ)^N, and (1 + √(1 − δ))² → 4 as δ → 0. Polynomials of degree N are limits, uniformly on compact sets, of n-term sums with real frequencies. So the constant 4 in Theorem A is best possible, and liminf δ^{n−1}G_n(δ) ≥ 2^{2n−3}. ∎

## 12. Bearing on the questions; what stays open

* *N129.* The sheet asks for A_∞^{meas} = limsup_n A_n^{meas}, A_n^{meas} the best constant A in sup_I|p| ≤ (A|I|/|E|)^{n−1}sup_E|p| for measurable E and real frequencies. Known: 4 ≤ A_∞^{meas} ≤ 316. Theorem A says: if A_∞^{meas} = 4 + 2η, η > 0, then sets E with |E| < δ_0(η)|I| do not contribute; in the regime |E|/|I| → 0, where the polynomials approach their extremal value 4, the constant is 4 for all real frequencies and all n. For polynomials the constant for the ratio δ is (1 + √(1−δ))², which is smaller than 4 for every δ > 0. So the open part of (M) is a range where polynomials do not reach the bound.
* *Several clusters.* The proof shows more. If the set {|p| ≤ e^{−LN}sup|p|} has two or more centres in the sense of Section 4 (resonance, folding), its measure is at most (8/π + α(L))e^{−L}|I|; the value 4 is approached only with one centre at distance ≈ |I| from the maximum point.
* *Open:* (M) for δ ≥ δ_0; (X); N234. The method needs L → ∞: only then a set of measure ≈ e^{−L} forces a zero of almost full multiplicity.

## 13. Ideas tried on the way, and what became of them

1. **Reduction to sums with n − 1 zeros in E** [proved, elementary, not used]. Take t_1, …, t_n ∈ E with |det(e^{iλ_jt_k})| maximal over E^n (E compact). Then p(x) = Σ_kℓ_k(x)p(t_k), |ℓ_k| ≤ 1 on E, and ℓ_k ∈ span{e^{iλ_jt}} has n − 1 real zeros in E. So, up to a factor n, (M) is needed only for sums with n − 1 zeros in E.
2. **Pointwise comparison with the polynomial with the same zeros** [false in general, numerical]. If p has N zeros z_i in (0, T) and |p| < |p(0)| on (0, T], is |p(t)/p(0)| ≥ Π|1 − t/z_i| on (0, T)? True for progressions; with item 1 it would give (M). Random sums (`code_A/pd_sample.py`, n = 3, 4, 5) satisfy it in most cases, but there are clear violations when the spread times T is larger than about 2πN.
3. **One frequency at a time** [numerical]. For φ_n of norm 1 in L²(E), orthogonal to the first n − 1 exponentials, |φ_n(x)|² ≤ (2n − 1)P_{n−1}(2/δ − 1)²/δ at the far end x in all tests (n = 3, 4, `code_A/incr_min.py`), for every removed frequency. This would give (X) by induction on n. No proof found. φ_n has zeros in both half-planes in general (`code_A/zeros_top.py`), so the argument from orthogonal polynomials on the circle does not transfer.
4. **Fixed set, best frequencies** [numerical]. For n = 5 and eight sets E (two or three intervals) the best Λ was each time a progression up to small changes, step 0 allowed (`code_A/optlam.py`).
5. **Closing a gap by a continuous deformation** [obstruction]. Progressions with m = 2, 3, … periods in I are local maxima of the normalised growth with respect to dilations of Λ, with the values 4m/(π(m − ½)) for δ → 0, below 4. So there is no monotone path to coinciding frequencies; the comparison has to be a global one (here: the count of Lemma 7(a)).
6. **Growing the set.** log K_E(x, x) increases by |K_E(x, y)|²/K_E(x, x)dy when dy is removed from E at y. A good choice of y is equivalent to a lower bound for the measure of {e^{−1}c < |g| ≤ c} for extremal functions g; not proved.
7. **N234.** The extremality argument (choose a family with the largest rate) combined with Lemma 1 shows that at each scale the loss is proportional to the number of frequencies that become active at this scale. The accumulation over an unbounded number of scales remains, as in the earlier passes.

## 14. Literature

Read or consulted: the sheets N129 and N234 with their references; `paper/turan-constant` (Langer's lemma, form of the zero count); `targets/turan-exact-l2/constructor_A.md` and `targets/turan-sharp-constant/constructor_A.md` (not used in the proof); O. Friedland, arXiv:2606.24823 (abstract, Theorem 1.2, Corollary 1.3: "No sharpness is claimed for the absolute constant in the algebraic base"); J. Yu, S. Huang, arXiv:2607.17505 (Theorem 1.2: fractal sets, no sharp constant); P. Borwein, T. Erdélyi, Math. Ann. 316 (2000) (real exponents); S. Tikhonov, P. Yuditskii, Constr. Approx. (sharp Remez inequality for trigonometric polynomials with all frequencies in an interval of integers).
Searches on 29 December 2026 (web): Turán–Nazarov inequality for measurable sets with sharp constant, asymptotic constant for sets of small measure, sublevel sets of exponential sums, optimal base constant. No result on the base constant for measurable sets was found. (F1)–(F4) are quoted from the sources through the project's sheets and papers; the original papers of Halász and Langer were not opened by me; (F4) is proved in the text from Remez' inequality.

*Verdict.* Theorems A, A′ and B, Lemmas 1 and 7: NEW AS FAR AS WE CAN TELL. Tools and credit: Nazarov's lemma (1993) is used as a black box several times, and Lemma 9 is his induction step in geometric mean form (also in Friedland's paper); Langer's lemma; Pólya's inequality; the Laplace representation (4.2) and the formulas of Newton and Hermite–Genocchi are classical. The new elements are the functions B_y (interpolation data at a point y) with their few zeros, the count of the solutions of e^{idλ} = B_{y+d}(λ)/B_y(λ) (Lemma 7), and the use of a compactly supported filter with a partition of unity to transfer Nazarov's lemma to fewer terms at coarse scales (Lemma 1). Remark 4 of NOTE.md (rational interpolation of e^{igλ}) points to Lemma 7.

## 15. The steps an auditor should attack hardest

1. Lemma 2(c), (d): that a point with (1 − ε_4)N zeros in a disc of radius ϱ = e^{−4εL} makes B_y almost constant on |s| ≤ L^3N. The error ε_B log(R_3/R_1) = O(ℓ^{−3}) must be small compared with θ² = ℓ^{−2} (used in Lemma 4).
2. Lemma 5: the accounting of the zeros at distances between ϱ^{1/2} and L^{−3/2} (the term 2εLm_2) and the use of the trivial bound |F| ≤ 4ϱ.
3. Lemma 6: the factor (36/ϱ)^{(1+ε_4²−ν)N} and the number of cells; the gain ε_4h must beat 4.2εL.
4. Lemma 7(b): the lower bound for ω on the contour with the count of Lemma 7(a); the range |x − y_1| ≤ ℓd.
5. Lemma 1: the passage from p_j to p_j^♮ (far frequencies) and the good points ξ; uniformity in Λ (frequencies may be arbitrarily close to each other).
6. Lemma 12: Step 2 (the solution p_∗, poles at Λ_out inside |s| < R′ only), the use of (F1) for p_out + u, Step 3 (contour near the cut ξ_+).
7. The order of the parameters in Sections 3–9: everything is a function of L; κ ≤ ℓ^5, P = polylogarithmic in L, εL = L/ℓ^4, N ≥ ℓ^{10}. In Section 10 L > exp(N^{1/10}), and every C^N, N^{CN}, ℓ^{CN} is negligible against powers of ϱ^{−1}.
8. Section 9, several centres in different windows: Lemma 7 is applied to centres at an arbitrary distance d in units of w_+, and Lemma 1 to f with r = ℓd.

## 16. Proposed sheet text (LaTeX)

```latex
\item \emph{Measurable sets of small relative measure: the constant is $4$} (Theorem F). For every $\eta>0$ there is $\delta_0>0$ such that
\[
\sup_I|p|\le\Bigl(\frac{(4+\eta)|I|}{|E|}\Bigr)^{n-1}\sup_E|p|
\]
for all $n\ge2$, all $n$-term sums $p$ with real frequencies and all measurable $E\subset I$ with $0<|E|\le\delta_0|I|$. For every fixed $n$ the best constant
for $|E|=\delta|I|$ is $(\frac12+o(1))(4/\delta)^{n-1}$ as $\delta\to0$, the value for polynomials of degree $n-1$. So $\limsup_nA_n^{\rm meas}>4$ is
possible only because of sets whose relative measure is bounded below; whether $\sup_I|p|\le e^{o(n)}(4|I|/|E|)^{n-1}\sup_E|p|$ holds for all measurable $E$ is open.

\emph{Proof in brief.} Let $N=n-1$, $|p|\le e^{-LN}\sup_I|p|$ on a set of measure about $e^{-L}|I|$, $L$ large. Most of this set lies near points $y$ at which
$p$ has almost $N$ zeros. For such $y$ write $p(y+\tau)=\frac1{2\pi i}\oint B_y(s)e^{is\tau}\prod_\lambda(s-\lambda)^{-1}ds$ with a polynomial $B_y$; it has only $o(N)$ zeros in
$|s|\le C_LN$, so $p$ behaves near $y$ like $((t-y)/b_y)^N$, and $|p(y+\tau)|\le e^{o(N)}(|\tau|/b_y)^N$ for all real $\tau$ (divided differences). P\'olya's inequality
bounds the measure near $y$ by $(4+o(1))b_ye^{-L}$. One point $y$: $b_y\le(1+o(1))|I|$, because $|p|$ attains its maximum somewhere on $I$. Two points at distance $d$:
$e^{id\lambda}=B_{y+d}(\lambda)/B_y(\lambda)$ for all frequencies, so every interval $J$ contains at most $|J|d/2\pi+o(N)$ of them; then $\prod_\lambda|s-\lambda|$ is large near the real
axis, and $b_y\le(1+o(1))d/\pi$ for all these points; this gives $\sum b_y\le(\frac2\pi+o(1))|I|$. For frequencies with large spread the coarse variation of $\log|p|$ is controlled by a
compactly supported filter and Nazarov's lemma for fewer terms, and the few far frequencies are removed by $\prod_\mu(1+\frac i\mu\frac d{dt})$.
```

