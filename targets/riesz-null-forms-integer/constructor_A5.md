Curated by Paata Ivanisvili

# Order and codimension 14: every pair (s,d) with min(s,d−s) ≤ 14 is positive (N037, N041, N045, N046, N050, N056)

Constructor A. Tuesday 22 December 2026. New results after `constructor_A4.md`. [A] = `constructor_A.md` (with its errata), [A3] = `constructor_A3.md`, [A4] = `constructor_A4.md` of this folder; [I] = `targets/riesz-square-function/constructor_A.md`; [D] = `targets/square-function-sio-direct/constructor_A4.md`. Notation of [A].

**Status: PROVED** (to be audited): Theorem 12, by the proof below and a finite exact computation (`code_A5/verify_order14.py`, rational arithmetic, standard library, about 3 seconds). It uses [A] (Lemmas 2.1–2.4, 3.1–3.3, Theorems 1(a) and 3) and, for the codimension d−s, Theorem 8(a) and Lemmas 4, 6, 7 of [A4].

**What is new.** Known before, for all dimensions: min(s,d−s) ≤ 13 ([A], [D], [A4]). For n = 14 only d ≤ 115 was known ([A4], from [A3]). Now the integers n = 14 and n = d−14, and all real s with 13 < s ≤ 14 or 13 < d−s ≤ 14, are settled in **every** dimension.
**The idea.** A form of order 15 that is positive in all dimensions was not found (and probably does not exist in the class of [A]). But for order 14 one does not need it: integrate a form B₀ of order 15 over one additional variable. The multipliers of I_1B₀ are weighted sums of the multipliers of B₀, and these sums can be positive although some of the terms are negative. There is an explicit B₀ for which all the sums are positive, in all dimensions; the infinitely many sums reduce to finitely many polynomials.

---

# 1. Claims

> **Notation** as in [A]: H, K, V, Π(x,e) (2.7), x_n = (n−1)/2, η = τ/2, e = η², A_{l,l+2k} = 2π^{d/2}(l+2k)!/(k!Γ(l+k+d/2)), I_j (integration over fibres, j ≥ 1 real), (a)_i = Γ(a+i)/Γ(a). Put
>  D(x,e) = ∏_{r=−K}^{H−1}((x+r)²+e), T(x,e) = Π(x,e)/D(x,e).
>
> **Theorem 12.** Let s > 1 be real and d > s an integer. If s ≤ 14 or d−s ≤ 14, then (s,d) is positive. For all these pairs the consequences of Theorem 2 of [A] hold.
>
> **Proposition 5.1 (exact computation).** There is L of the form (2.1) of [A] with H = 8 (order 15), rational coefficients, (K1) with c_B = 28, and (K2) with K = 3, such that
>  (i) for n = 0,1,…,12 the finite sum P_n(e) = Σ_{i≥0, x_n+i≤12}((½)_i/i!)·T(x_n+i,e), written over the least common multiple of the denominators D(x_n+i,e), has a numerator that is > 0 for all e ≥ 0;
>  (ii) Π(x_n,e) > 0 for n = 13,…,321 and all e ≥ 0;
>  (iii) Π(160+X,e)·[(9X+1440+e)(3X²+960X+76800+10e)]^{40} is a polynomial in X, e with non-negative coefficients and positive constant term.

**Corollary (the problems).** Everything that is proved in [A], Theorem 2, for positive pairs holds for all integers n with 1 < n < d and min(n,d−n) ≤ 14, and for all real s with 1 < s < d and min(s,d−s) ≤ 14, in every dimension d. In particular:
 – (N050) 0 < H^n(E) < ∞, E ⊂ ℝ^d, R^n bounded on L²(H^n|_E) ⟹ E is n-rectifiable, if n ≤ 14 or d−n ≤ 14 (or d ≤ 53, by [D]). – (N046) the same for n-AD-regular measures and uniform rectifiability (known for all pairs by the preprint quoted on the sheet). – (N037) both criteria of [I], Theorems 5(c) and 6, for these n. – (N041, N045, N056) for non-integer s with min(s,d−s) ≤ 14 (or d ≤ 51).

**Claim ledger**

| Item | Content | Tag |
|---|---|---|
| Proposition 2.1 | multipliers of I_jB₀ in all dimensions d > 2s | [proved] |
| Lemma 3.1 | from j = 1 to all real j ≥ 1 | [proved] |
| Proposition 5.1 | the form of order 15 | [proved], exact computation `code_A5/verify_order14.py` |
| Proposition 4.1 | order s ∈ [13,14], all dimensions | [proved] |
| Theorem 12 | | [proved], from 4.1, [A] and [A4, Theorem 8(a)] |
| Section 7 | tests; what linear programming says for order 15 | [numerical], not used |

---

# 2. Multipliers of I_jB₀

Let L satisfy (K1), (K2) of [A] with H and K, s₀ = 2H−1, B₀ = VL. Let 1 ≤ j < 2(H−K) be real, s := s₀−j > 1. By Lemma 3.3 of [A], I_jB₀ is a kernel of order s with (A1) and (A2). For an integer d > s let b̂_l^{(d)} denote its multipliers (2.5) of [A] in dimension d.

**Proposition 2.1.** *Let d be an integer, d > 2s, l ≥ 0 and τ ≠ 0. Then, with absolutely convergent series,*
  b̂_l^{(d)}[I_jB₀](τ) = Σ_{k≥0}A_{l,l+2k}μ_{l+2k}(τ), (2.1)
  μ_n(τ) = [π^jτη/(n!Γ(H−1))]·|Γ((s+n)/2+iη)|²·F_n^{(j)}(e), F_n^{(j)}(e) = Σ_{i≥0}[(j/2)_i/i!]·T(x_n+i,e). (2.2)

*Proof.* Let m_N(τ) be the numbers of [A], 2.3, for B₀: the Fourier transforms of the coefficients β_N(t) in β(t,C) = B₀(e^t,e^{−t},2cosh t−C) = Σ_NC^Nβ_N(t).

*Step 1: a regularized kernel.* For 0 < θ < 1 let B₀^θ(P,Q,R) = B₀(P,Q,P+Q−θ(P+Q−R)); on the cylinder this is β(t,θC). By Lemma 2.2 of [A] (used with √θ), Σ_N(2θ)^N|β_N(t)| ≤ C_θe^{−|t|}. For (P′,Q′,R′) ∈ 𝒯, C′ := P′+Q′−R′ satisfies |C′| ≤ 2(P′Q′)^{1/2}, and by homogeneity
  B₀^θ(P′,Q′,R′) = Σ_Nθ^NC′^N(P′Q′)^{−(s₀+N)/2}β_N(½log(P′/Q′)). (2.3)
Let (P′,Q′,R′) = (e^t,e^{−t},2cosh t−C)+(a,b,g), |C| ≤ 2, with a = ϱ², b = ϱ′², g = ϱ²+ϱ′²−2ϱϱ′ξ as in (3.2) of [A]. Then C′ = C+2ϱϱ′ξ. By the Cauchy–Schwarz inequality |C|+2ϱϱ′|ξ| ≤ 2(1+ϱϱ′) ≤ 2[(e^t+ϱ²)(e^{−t}+ϱ′²)]^{1/2} = 2(P′Q′)^{1/2}. So even after expanding (C+2ϱϱ′ξ)^N by the binomial formula and taking absolute values, the double series (2.3) is at most
  C_θ(P′Q′)^{−s₀/2}min(P′/Q′,Q′/P′)^{1/2}. (2.4)
This is integrable with respect to dt dσ(ω) and the fibre measure of I_j: put ϱ = e^{t/2}r, ϱ′ = e^{−t/2}r′; then P′ = e^t(1+r²), Q′ = e^{−t}(1+r′²), (ϱϱ′)^{j−1}dϱdϱ′ = (rr′)^{j−1}drdr′, ∫min(P′/Q′,Q′/P′)^{1/2}dt = 2, and ∫∫(rr′)^{j−1}[(1+r²)(1+r′²)]^{−s₀/2}drdr′ < ∞ because s₀ > j.

*Step 2: termwise integration.* So b̂_l^{(d)}[I_jB₀^θ](τ) may be computed term by term. Odd powers of ξ give 0. For N = n+2i the term with C^n(2ϱϱ′ξ)^{2i} gives: the factor binom(N,2i)θ^N; the Funk–Hecke factor ∫_S(2ω·e)^nP_l(ω·e)dσ = A_{l,n} (0 unless n = l+2k); the t-integral ∫β_N(t+½log((1+r²)/(1+r′²)))e^{−iτt}dt = m_N(τ)((1+r²)/(1+r′²))^{iη}; and, for j > 1, with κ_j = 2^jπ^{j−1}/Γ(j−1),
  κ_j4^i∫_{−1}^1ξ^{2i}(1−ξ²)^{(j−3)/2}dξ·|∫_0^∞r^{j−1+2i}(1+r²)^{−(s₀+N)/2+iη}dr|² = κ_j4^i·[Γ(i+½)Γ((j−1)/2)/Γ(i+j/2)]·¼Γ(i+j/2)²|Γ((s+n)/2+iη)|²/|Γ((s₀+N)/2+iη)|²,
because (s₀+N)/2−i−j/2 = (s+n)/2. As binom(N,2i)4^iΓ(i+½) = √πN!/(n!i!) and κ_j(√π/4)Γ((j−1)/2)Γ(j/2) = π^j, the product of all constants is
  w_{n,i}(τ) = π^j[(n+2i)!/(n!i!)](j/2)_i·|Γ((s+n)/2+iη)|²/|Γ((s₀+n)/2+i+iη)|². (2.5)
For j = 1 the fibre measure is dϱdϱ′ on ℝ×ℝ with C′ = C+2ϱϱ′, and the same computation gives (2.5) with j = 1. (This proves Remark 3.6 of [A].) Hence, absolutely convergent for θ < 1,
  b̂_l^{(d)}[I_jB₀^θ](τ) = Σ_kA_{l,l+2k}Σ_iw_{l+2k,i}(τ)θ^{l+2k+2i}m_{l+2k+2i}(τ). (2.6)

*Step 3: θ → 1 on the left.* For (P,Q,R) ∈ 𝒯 and R_θ = P+Q−θ(P+Q−R) the triple (P,Q,R_θ) is in 𝒯, its largest distance M_θ satisfies M_θ² ≥ max(P,Q) ≥ M²/4, and R_θ ≥ R/2 (if P+Q ≥ R, then R_θ ≥ R; otherwise R_θ ≥ P+Q ≥ R/2). So |B₀^θ| ≤ CM^{−s₀−1}μ^{1−s₀} with C independent of θ, by (A2) for B₀. By Lemma 3.2 of [A], I_j[M^{−s₀−1}μ^{1−s₀}] ≤ CM^{−s−1}μ^{1−s}, which is integrable on the cylinder ((2.4) of [A]). By dominated convergence the left side of (2.6) tends to b̂_l^{(d)}[I_jB₀](τ).

*Step 4: θ → 1 on the right.* Fix τ ≠ 0; C denotes constants that depend on τ and l. |Γ(a+iη)| ≤ Γ(a), and |Γ(a+iη)| ≥ cΓ(a) for a ≥ ½. By (2.6) of [A], for N ≥ 2K+2, N!|m_N| ≤ CΣ_{(u,v)}|β(u,v)|Γ(x_N+u)Γ(x_N+v), u+v ≤ H+K. As (s₀+N)/2 = x_N+H, we get N!|m_N|/|Γ((s₀+N)/2+iη)|² ≤ C(N+1)^{K−H} (for N ≤ 2K+1 the numbers m_N are finite). So the double series (2.6) with θ = 1 and absolute values is at most
  CΣ_k[Γ((s+l)/2+k)²/(k!Γ(l+k+d/2))]·Σ_i(i+1)^{j/2−1}(l+2k+2i+1)^{K−H}.
The inner sum is bounded, because j/2−1+K−H < −1. The bracket is O(k^{s−1−d/2}), which is summable because d > 2s. So the right side of (2.6) tends to the same double series with θ = 1.

*Step 5: the form (2.2).* By (2.7) of [A], m_N = τη|Γ(x_N−K+iη)|²Π(x_N,e)/(N!Γ(H−1)), and for N = n+2i: x_N = x_n+i, (s₀+n)/2+i = x_n+i+H, |Γ(x+H+iη)|² = |Γ(x−K+iη)|²D(x,e). Insert this in Σ_iw_{n,i}m_{n+2i}. ∎

---

# 3. From j = 1 to all j ≥ 1

**Lemma 3.1.** *Let 1 ≤ j < 2(H−K) and e > 0. Then F_n^{(j)}(e) = Σ_{k≥0}[((j−1)/2)_k/k!]·F_{n+2k}^{(1)}(e). So if F_n^{(1)}(e) > 0 for all n ≥ 0, then F_n^{(j)}(e) ≥ F_n^{(1)}(e) > 0 for all n ≥ 0.*
*Proof.* (1−z)^{−j/2} = (1−z)^{−(j−1)/2}(1−z)^{−1/2} gives (j/2)_N/N! = Σ_{k+i=N}[((j−1)/2)_k/k!][(½)_i/i!], all numbers ≥ 0. Since x_n+k+i = x_{n+2k}+i, the statement is a rearrangement of a double series, which converges absolutely because Σ_N[(j/2)_N/N!]|T(x_n+N,e)| < ∞ (T(x,e) = O(x^{K−H−1}) as x → ∞; compare Step 4). The term k = 0 is F_n^{(1)}(e). ∎

---

# 4. Order s ∈ [13,14] in all dimensions

**Proposition 4.1.** *Let B₀ = VL with the form L of Proposition 5.1, let 1 ≤ j ≤ 2 and s = 15−j. Then I_jB₀ satisfies (A3)_d for every integer d > 2s. So (s,d) is positive for every real s ∈ [13,14] and every integer d > s.*

*Proof.* Here H = 8, K = 3, 2(H−K) = 10. *Signs.* Let e > 0. If n ≥ 13, then x_n+i ≥ 6 for all i ≥ 0, and by (ii), (iii) of Proposition 5.1 all terms of F_n^{(1)}(e) are > 0. (Every number x_n ≥ 6 is x_{n′} with 13 ≤ n′ ≤ 321 or is ≥ 160.) If n ≤ 12, the terms of F_n^{(1)}(e) that are not in P_n(e) have x_n+i > 12, so they are > 0, and F_n^{(1)}(e) > P_n(e) > 0. With Lemma 3.1, F_n^{(j)}(e) > 0 for all n and all e > 0. By (2.2) all μ_n(τ) are > 0 for τ ≠ 0, and by (2.1)
  b̂_l^{(d)}[I_jB₀](τ) ≥ A_{l,l+2k}μ_{l+2k}(τ) > 0 for all l, k ≥ 0, τ ≠ 0, d > 2s. (4.1)
*Lower bound for |τ| ≤ 1.* Put G_n = P_n for n ≤ 12 and G_n(e) = T(x_n,e) for n ≥ 13. Then F_n^{(j)} ≥ F_n^{(1)} ≥ G_n. G_n is a quotient of a polynomial that is > 0 on [0,∞) and a product of factors a²+e; so G_n(e) ≥ c_n > 0 for 0 < e ≤ ¼. With k = 0 in (4.1), b̂_l(τ) ≥ c_lτη = 2c_lη². For l = 1 we have x_1 = 0, so D(0,e) contains the factor e, the denominator of P_1 contains this factor, and P_1(e) ≥ c/e; so b̂_1(τ) ≥ c > 0 for 0 < |τ| ≤ 1, and also at τ = 0 because b̂_1 is continuous.
*Lower bound for |τ| ≥ 1.* Let k be the integer with η²+7 ≤ k < η²+8 and n = l+2k ≥ 14. By (4.1), (2.2) and F_n^{(j)} ≥ T(x_n,e),
  b̂_l(τ) ≥ c·[|Γ((s+l)/2+k+iη)|²/(k!Γ(l+k+d/2))]·T(x_n,e).
For a := (s+l)/2+k > η², a ≥ 1, |Γ(a+iη)|² = Γ(a)²∏_{q≥0}(1+η²/(a+q)²)^{−1} ≥ Γ(a)²exp(−η²(a^{−2}+a^{−1})) ≥ e^{−2}Γ(a)². By Stirling's formula Γ(a)²/(k!Γ(l+k+d/2)) ≥ c(1+k)^{−N}. D(x_n,e) ≤ C(1+x_n+e)^{22}. Finally Π(x_n,e) ≥ c(1+x_n+e)^{−N}: for n ≤ 321 by (ii) (finitely many polynomials in e that are positive on [0,∞)), for x_n ≥ 160 by (iii), because the product in (iii) is at least its constant term. Since k ≤ η²+8, all this gives b̂_l(τ) ≥ c_l|τ|^{−N_l}.
So (A3)_d holds, and (s,d) is positive for d > 2s. For s < d ≤ 2s use Lemma 3.1 of [A] (restriction from a dimension d′ > 2s to d). ∎

---

# 5. The form of order 15

**Proof of Proposition 5.1.** The 79 coefficients β(u,v), and W_0,…,W_3, are in `code_A5/form15.json`. `code_A5/verify_order14.py` checks in exact rational arithmetic (output `verify_order14.out`): the vertex sum of VL is 28p_{15} (identity of Laurent polynomials); the structure (2.2) of [A] with K = 3 and W_k(1,0,1) = 0; it computes Π from (2.7) of [A] (degree 13 in x, 8 in e, 75 terms); (i) by Sturm sequences for 13 polynomials in e of degree at most 20; (ii) by Sturm sequences for 309 polynomials of degree at most 8; (iii) by multiplying out. A second program, `code_A5/crosscheck.py`, reads only the β(u,v), uses its own formulas and isolates all complex roots with rigorous error bounds instead of Sturm sequences; it confirms (i), (ii) and the vertex sum. ∎

*How the form was found (not part of the proof).* The L with (K1), (K2), K = 3, form an affine space of dimension 33. The conditions P_n(e) ≥ t·weight and Π(x,e) ≥ t·weight for x ≥ 6 are linear; a linear programme on a grid of (n,e) with cutting planes gave t > 0. A weight that contains the leading terms of Π makes Π strictly positive also at infinity. The solution was rounded to 8 digits.

---

# 6. Proof of Theorem 12

**s ≤ 14.** For s ≤ 13 this is Theorem 1(a) of [A], for 13 ≤ s ≤ 14 Proposition 4.1.

**d−s ≤ 14.** For d−s ≤ 13 this is Theorem 9 of [A4] (first proved in [D]). Let κ := d−s ∈ (13,14] and j = 15−κ ∈ [1,2). We need one more fact.
*Semigroup property: for real a,b ≥ 1 and measurable G with I_{a+b}|G| < ∞, I_aI_bG = I_{a+b}G.* Indeed I_jG(p) = ∫G(p+w)dm_j(w) with a positive measure m_j on [0,∞)³, and ∫e^{−αw₁−βw₂−γw₃}dm_j(w) = π^j(αβ+βγ+γα)^{−j/2} for α,β,γ > 0 ([A4], Lemma 4(i)). So m_a∗m_b and m_{a+b} have the same finite Laplace transform and are equal; use Fubini's theorem.
Let N be an integer with N > d and N ≥ 2κ+1. Put σ = N−κ and J = σ−κ = N−2κ ≥ 1. Choose an integer n ≥ 0 with a := 15+2n−σ ≥ 1, and let B∗ = π^{−2n}I_a(□^nB₀), B₀ as in Proposition 5.1. □^nB₀ is a kernel of order 15+2n with (A1), (A2) ([A4], Lemma 6(ii)), so B∗ is a kernel of order σ with (A1), (A2) ([A], Lemma 3.3). Since J+a = 15−κ+2n = j+2n,
  I_JB∗ = π^{−2n}I_{j+2n}□^nB₀ = π^{−2n}I_jI_{2n}□^nB₀ = I_jB₀,
by the semigroup property and I_{2n}□^nB₀ = π^{2n}B₀ ([A4], Lemmas 6(iii) and 7). (I_{j+2n}|□^nB₀| < ∞ by Lemma 3.2 of [A], because 15+2n−1 > j+2n.)
Now apply Theorem 8(a) of [A4] to B∗ in dimension N: its order is σ, σ+κ = N, σ−κ = J ≥ 1, κ > 1. It says b̂_l^{(N)}[I_JB∗](τ) = π^J|Γ((κ+l)/2+iη)/Γ((σ+l)/2+iη)|²·b̂_l^{(N)}[B∗](τ). By Proposition 4.1 and N > 2κ the left side satisfies the lower bounds of (A3); the Gamma factor is continuous, positive and at most C_l(1+|τ|)^{N_l}. So B∗ satisfies (A3)_N, and (σ,N) is positive.
Finally (s,d) = (σ−j′,d) with j′ = σ−s = N−d ≥ 1. By Theorem 3(ii) of [A] ((σ,N) positive, d < N, 1 ≤ j′ ≤ N−d, 1 < s < d), (s,d) is positive. ∎

---

# 7. Checks and remarks

1. *Test of Proposition 2.1 and of Theorem 8(a) of [A4] against each other* (`code_A5/check_series.py`, 40 digits). In dimension d = 29 = 15+14 the multipliers of I_1B₀ are, by Theorem 8(a) of [A4], π|Γ((14+l)/2+iη)/Γ((15+l)/2+iη)|² times those of B₀, and these are given by the closed formula (2.9) of [A]. For the form of Proposition 5.1 and (l,τ) = (0,1), (1,1), (2,3), (5,3), (3,8) the partial sums of (2.1) increase to these numbers; with 256 terms the relative difference is less than 10⁻⁸. So both formulas, with all constants, are confirmed by independent computations.
2. *B₀ itself is not positive in all dimensions*: Π(x_n,e) < 0 for some n ≤ 12 and e; this is allowed, because only the sums F_n enter.
3. *Order 15 in all dimensions* [numerical, not a proof]. With kernels I_jB₀ of order 15, B₀ of order 15, 17, 19 and K up to 7, 6, 5, the best margin of the linear programme is negative: about −4·10⁻³, −3.4·10⁻³ and −5·10⁻³ (in a normalization in which the margin is +13·10⁻³ for order 13 with K = 1 and +11·10⁻³ for order 14 with K = 3). It changes slowly with K.
 For order 14.5 (B₀ of order 17, K = 3) it is −1.5·10⁻³. So in this class of kernels 14 is probably the largest integer order that works in all dimensions; by duality ([A4], [D]) the same is then true for the codimension d−s. For all kernels it is known only that the supremum s₀ of the orders that are positive in all dimensions satisfies 14 ≤ s₀ ≤ 31 ((31,d) is not positive for d ≥ 91, [A2] = `constructor_A2.md`, Theorems 5 and 6).
4. *Edge cases.* e → 0 for odd n ≤ 7: D(x_n+i,e) has a factor e for the terms with x_n+i ≤ 3; F_n(e) behaves like c/e, c > 0. This is allowed (b̂_l(0) > 0 for l = 1,3,5,7 is not excluded; for even l always b̂_l(0) = 0, as it must be for kernels of integer order that vanish on planes).
5. *Is something hidden in the condition d > 2s?* No; it is only used for the absolute convergence in Step 4, and smaller dimensions follow by restriction.

---

# 8. Match with the sheets

"Proved range" now: **min(s,d−s) ≤ 14 in every dimension; all real s for d ≤ 51 and all integers s for d ≤ 53 ([D]); the rectangles of [A], [A3], [A4].** Open: s > 14, d−s > 14, d ≥ 52 (d ≥ 54 for integers, the first open ones are (20,54),…,(34,54)), minus the rectangles.

| Sheet | New |
|---|---|
| N050, N037 (integers n) | n = 14 for all d ≥ 58 (before: d ≤ 57 on the sheets), and n = d−14 |
| N041, N045, N056 (s not an integer) | 13 < s < 14 and 13 < d−s < 14, in every dimension |

---

# 9. Novelty and credit

The null forms and the criterion with Π are from [A]; the duality is from [D] and [A4]. New: that a form that is not positive in all dimensions becomes positive after integration over one variable; the formula (2.2) with proof (stated without proof as Remark 3.6 in [A]); the form of order 15; Theorem 12 for 13 < min(s,d−s) ≤ 14. No literature search was made for this file.

---

# 10. What an auditor should attack hardest

1. Proposition 2.1: Step 1 (the bound |C|+2ϱϱ′|ξ| ≤ 2(P′Q′)^{1/2} and the majorant (2.4)), the constants in Step 2, and Step 4 (this is where d > 2s and j < 2(H−K) are used).
2. Proposition 4.1: that the terms omitted in P_n have x_n+i > 12 and are therefore covered by (ii) and (iii); the lower bound for |τ| ≥ 1.
3. The program: write an independent program that reads only the numbers β(u,v) from `form15.json`, computes Π from (2.7) of [A] and tests (i)–(iii). The verification is small (seconds).
4. Section 6: that a and J have the right values, and that Theorem 8(a) of [A4] is used for a kernel that need not be a sum of monomials (it is proved there for every kernel with (A1), (A2)).

---

# 11. Proposed text for the sheets (LaTeX)

```latex
% N050, N037: replace \provedrange, \openrange
\newcommand{\provedrange}{if $d\le53$, and for $d\ge54$ if $n\le14$ or $d-n\le14$ (and for some further pairs)}
\newcommand{\openrange}{$d\ge54$, $n\ge15$ and $d-n\ge15$ (some of these pairs are also settled; the first open ones are $d=54$, $20\le n\le34$)}
% N041, N045, N056: replace \provedrange
\newcommand{\provedrange}{if $\min(s,d-s)\le14$, in every dimension $d$, and if $d\le51$}

\smallskip\noindent\emph{Order $14$.} A kernel of order $15$ that is positive in all dimensions was not found. For order $14$ it is not needed: if $B$ is a kernel of order $15$ of the type above, then
$\iint_{\mathbb R\times\mathbb R}B\bigl(|x-y|^2+t^2,\,|x-z|^2+t'^2,\,|y-z|^2+(t-t')^2\bigr)\,dt\,dt'$
is a kernel of order $14$, and its multipliers are weighted sums, with positive weights, of the multipliers of $B$. There is an explicit $B$ for which all these sums are positive in every dimension, although some multipliers of $B$ itself are negative; this is a finite computation in exact arithmetic. With the duality $s\leftrightarrow d-s$ the theorem follows for all pairs with $\min(s,d-s)\le14$.
```

No new entries in the bibliography are needed.

---

# Errata after the audit (22 December 2026, 09:29 PT)

From `audit_hostile_A5.md`, Section 6, and `blind_reconstruction_A5.md`. No proof changes.
1. *Section 7, item 3, last sentence.* Read "14 ≤ s₀ ≤ 32". [A2, Theorems 5, 6] excludes s = 31 (d ≥ 91) and s ≥ 32 (d−s ≥ 60), but no s with 31 < s < 32. For integer orders: the largest one lies between 14 and 30.
2. *Section 7, item 3.* The remark that 14 is probably the largest integer order concerns integer exponents u, v only. With exponents in ¼ℤ the second reader reports a very small positive margin for s = 15 on a grid [numerical, not verified]. So this question is open also numerically.
3. *Title, Corollary, Section 8.* Add N058 (direct proofs; range as for N041, integers included). N056 is settled for all non-integer s by `targets/homogeneous-kernels-all-pairs`; there Theorem 12 only enlarges the range in which the Riesz transform alone suffices.
4. *Section 11, second paragraph.* Not "weighted sums of the multipliers of B", but: the multipliers in dimension d are combinations, with non-negative coefficients, of the multipliers of B in dimension d+1 with the degrees l, l+2, l+4, … (`audit_hostile_A5.md`, formula (2.a)).
5. *Section 11, macros.* The sheets keep their form of the range, with "(and for some further pairs)".
6. *Header.* `code_A5/verify_order14.py` imports `code_A/verify_alldim.py`.
7. *Second proof* (`blind_reconstruction_A5.md`). There is an explicit kernel VL of order 14 with integers and half-integers u, v that is positive in every dimension d ≥ 15. It is a finite sum of monomials. So for d−s ≤ 14 the duality on record (`targets/square-function-sio-direct/AUDIT.md`, Part 3, Theorem 1) can be used in place of Theorem 8(a) of [A4].
