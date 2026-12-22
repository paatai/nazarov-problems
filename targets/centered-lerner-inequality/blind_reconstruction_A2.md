Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): critical exponents of the centered maximal function

Monday 21 December 2026, PT. First draft (verdicts and route) saved 22:27, final version 22:58.
**Level of the reconstruction: 1** (hypotheses and conclusions only). Inputs: `blind_statements_A2.md`, `blind_statements_A.md`, my own first part `blind_reconstruction_A.md` (quoted as [I]), published literature.

## 0. Verdicts

| Statement | Verdict | Proof |
|---|---|---|
| Theorem 1 | **VALID** | Section 2 |
| Proposition 2 | **VALID** | Section 2 |
| Theorem 3 | **VALID** | Sections 4–7 |
| Theorem 4 | **VALID**, for every n ≥ 20000 as stated | Section 8 |
| Proposition 5 | **VALID** | Section 3 |

No statement needs a correction or an additional hypothesis. Some lower bound on n seems to be necessary in Theorem 4: numerically (n−1)/(n−3) < q_0(K) holds for all tested n ≥ 13 and fails for all tested n ≤ 11 (Section 10, B and E; not proved).
Theorem 4 does not depend on the two harder parts of Theorem 3(b) (Harnack inequality, improved local estimate); see 9.4.

**Route.**
1. *Indicators suffice up to a factor N.* ‖M_0^Nf‖_p^p ≥ (R_N(p)−1)/(CN)·‖f‖_p^p, by the layer cake formula averaged in ds/s over levels s ∈ (e^{−CN},1). Lerner's inequality at p gives R_N(p) ≥ A^{Np}, which beats the factor N.
   This gives Theorem 1(a), shows that P(K) is open, and, with a weak-type iteration, Proposition 2.
2. *Products.* Test with f(x)1_{TK_2}(y), T → ∞. Outside TK_2 only radii r ≥ dist are active, and they contribute o(T^m).
3. *Superharmonicity.* In isotropic position every bounded fixed point is superharmonic. a_K(RS) ≥ a_K(R)a_K(S) gives α(K).
4. *Harnack inequality* v_K(x) ≤ C a_K(2‖x‖_K). The radius at which the supremum is attained is not controlled, so this is an equation of Krylov–Safonov type; proved by sliding paraboloids. It gives q_0 = n/α.
5. *Improved local estimate.* If E has density δ in a ball B, then M_0^J1_E ≥ cδ^γ on B for every γ > α/(α+2), where α = α(K). By [I] this gives p_0 ≥ 1 + 2/α.
6. *Cylinder.* In isotropic position one step of M_0 multiplies |x|^{2−n} by at least 1.2 on the cone |x_n| ≈ 1.2|x|/√n. One average over a sphere carries a gain factor 1.002 to all points of the sphere |x| = 2n.
   The needed factor is only (2n)^{2/(n−1)} = 1 + O(log n/n). Hence α(K) < n−2−2/(n−1), which is q_0(K) > (n−1)/(n−3).

## 1. Conventions and facts from the first part

M = M_0^{(K)}. A "ball" is a set z+ρK, ρ > 0; ‖·‖_K is the norm with unit ball K; |x| is the Euclidean norm. B denotes the closed Euclidean unit ball, h(x) = |x|^{2−n}, h_1 = min(1,h). U is a random vector uniform in K, so A_rf(x) = E f(x+rU).

**1.1.** M is monotone and sublinear, Mf is lower semicontinuous (lsc), f ≤ Mf a.e., ‖Mf‖_p ≤ C_p‖f‖_p with C_p = C(n,p) ≥ 1 for 1 < p < ∞ [I, (F1), (F3), (F4)]. If f is lsc then f ≤ Mf everywhere, since liminf_{r→0}A_rf(x) ≥ f(x). So M^Nf ≤ M^{N+1}f
everywhere for N ≥ 1. If f_k ↑ f then Mf_k ↑ Mf (monotone convergence, exchange of suprema).

**1.2 (T).** If for some N one has ‖M^Nf‖_p ≥ 2‖f‖_p for all 0 ≤ f ∈ L^p, then p ∈ P(K) [I, 5.2 and 5.3].

**1.3 (H) Hitting lemma** [I, Lemma 2.1]. If ψ = 1_{sK}/|sK|, 0 < |E| < ∞ and S_J = 1_E + Σ_{j=1}^Jψ^{∗j}∗1_E, then M^J1_E ≥ S_J/‖S_J‖_∞ a.e.

**1.4 (LC).** Let K have covariance I, i.e. E U_iU_k = δ_{ik}, and φ = 1_K/|K|. There are a_n, b_n, β_n, β'_n > 0 depending only on n with {|x| < a_n} ⊂ K ⊂ {|x| ≤ b_n}, β_n ≤ 1/|K| ≤ β'_n, φ^{∗j} ≤ β'_nj^{−n/2}, and φ^{∗j}(y) ≥ e^{−1}β_nj^{−n/2} for |y| < a_n√j [I, Lemma 6.2].
Moreover, with constants depending only on n,

    φ^{∗j}(x) ≤ C_n j^{−n/2} exp(−c_n‖x‖_K/√j),   j ≥ 1.        (1.1)

*Proof of (1.1).* Let g = φ^{∗j}, σ = √j. By [I, proof of Lemma 6.1] g ≤ g(0)e^{1−q}, where q is the gauge of the convex set L = {g ≥ e^{−1}g(0)}, g(0)|L| ≤ e and L ⊃ {|y| < a_nσ}. If 0 ≠ x ∈ L, then L contains the cone with apex x over {y ⊥ x, |y| < a_nσ}, so
ω_{n−1}(a_nσ)^{n−1}|x|/n ≤ |L| ≤ e/g(0) ≤ eσⁿ/β_n, i.e. |x| ≤ b''_nσ. Hence q(x) ≥ |x|/(b''_nσ), and |x| ≥ (a_n/2)‖x‖_K. ∎

**1.5 (LE) From a local estimate to Lerner's inequality.** Let 0 ≤ γ < 1. Suppose there are c_1 > 0 and integers J(δ), 0 < δ ≤ 1, such that |E| < ∞ and |E∩B'| ≥ δ|B'| for a ball B' imply M^{J(δ)}1_E ≥ c_1δ^γ a.e. on B'. Then (1,1/γ) ⊂ P(K) (1/0 = ∞).
*Proof.* This is [I, Sections 4 and 5.1] with (n−2)/n replaced by γ: for L ≥ 1, δ = 1/(2L), N = J(δ), the covering argument [I, (4.1)] gives |{M^N1_E ≥ c_0L^{−γ}}| ≥ c_0L|E|, c_0 = min(c_1/2,3^{−n}). For E = {f > λ}, integration in λ gives
‖M^Nf‖_p^p ≥ c_0^{p+1}L^{1−pγ}‖f‖_p^p, which is ≥ 2^p‖f‖_p^p for large L if pγ < 1. Use (T). ∎

**1.6 Notation v_E, invariance.** For bounded measurable E with |E| > 0 let v_E = sup_{N≥1}M^N1_E. By 1.1, M^N1_E ↑ v_E, v_E is lsc, 0 < v_E ≤ 1, and Mv_E = sup_NM^{N+1}1_E = v_E everywhere. If E has nonempty interior, v_E = 1 there. M commutes with translations and dilations:
v_{z+ρE}(z+ρx) = v_E(x). For linear T, M^{(TK)}(f∘T^{−1}) = (M^{(K)}f)∘T^{−1}, so v_{TK} (formed with TK) satisfies v_{TK}(Tx) = v_K(x). P, Q, p_0, q_0 are invariant under K → TK.

**1.7 (CP) Comparison.** Let g ≥ 0 be measurable with A_rg ≤ g everywhere for all r > 0. If c > 0 and g ≥ c1_E a.e., then g ≥ cv_E everywhere. (g ≥ Mg ≥ cM1_E, then g ≥ cM^N1_E by induction.)

## 2. Theorem 1 and Proposition 2

R_N(p) is nondecreasing in N and, since 0 ≤ M^N1_E ≤ 1, nonincreasing in p; 1 ≤ R_N(p) < ∞.

**Lemma 2.1.** Let 1 < p < ∞.
(i) If ‖Mf‖_p ≥ A‖f‖_p for all 0 ≤ f ∈ L^p, then R_N(p) ≥ A^{Np} for all N.
(ii) There is C = C(n,p) ≥ 1 such that, with η_N = e^{−CN}: ∫_{η_N}^1 ps^{p−1}|{M^N1_E > s}|ds ≥ (R_N(p)−1)|E| for all N ≥ 1, 0 < |E| < ∞.
(iii) ‖M^Nf‖_p^p ≥ (R_N(p)−1)/(pCN)·‖f‖_p^p for all N ≥ 1 and 0 ≤ f ∈ L^p.
(iv) If sup_NR_N(p)/N = ∞, then p ∈ P(K).

*Proof.* (i) Iterate and put f = 1_E.
(ii) Let q = (1+p)/2. Then |{M^N1_E > s}| ≤ s^{−q}‖M^N1_E‖_q^q ≤ C_q^{Nq}s^{−q}|E|, so ∫_0^ηps^{p−1}|{M^N1_E > s}|ds ≤ p(p−q)^{−1}C_q^{Nq}η^{p−q}|E|. The right side equals |E| for some η = η'_N with log(1/η'_N) = (Nq log C_q + log(p/(p−q)))/(p−q) ≤ CN.
So the integral over (0,η_N) is at most |E|, while the integral over (0,1) is ‖M^N1_E‖_p^p ≥ R_N(p)|E|.
(iii) M^Nf ≥ λM^N1_{f>λ} for λ > 0. Hence for every s ∈ (0,1), substituting t = λs,
‖M^Nf‖_p^p = s^p∫_0^∞pλ^{p−1}|{M^Nf > λs}|dλ ≥ ∫_0^∞pλ^{p−1}s^p|{M^N1_{f>λ} > s}|dλ.
(The integrand is monotone in λ and in s, so it is measurable.) Integrate over s ∈ (η_N,1) with respect to ds/s, which has mass CN, and use (ii) for E = {f > λ}: CN‖M^Nf‖_p^p ≥ ∫_0^∞pλ^{p−1}p^{−1}(R_N(p)−1)|{f > λ}|dλ = p^{−1}(R_N(p)−1)‖f‖_p^p.
(iv) By (iii) there is N with ‖M^Nf‖_p ≥ 2‖f‖_p for all f. Use (T). ∎

**2.2 Theorem 1(a).** If p ∈ P(K) with constant A and 1 < p′ < p, then R_N(p′) ≥ R_N(p) ≥ A^{Np}, so p′ ∈ P(K) by (iv). ∎

**2.3 P(K) is open.** (Used in Theorem 3(c).) Let p ∈ P(K) with constant A and p̃ > p. By (ii) for p,
‖M^N1_E‖_{p̃}^{p̃} ≥ ∫_{η_N}^1p̃s^{p̃−1}|{M^N1_E > s}|ds ≥ η_N^{p̃−p}(R_N(p)−1)|E|, so R_N(p̃) ≥ e^{−CN(p̃−p)}(A^{Np}−1). If C(p̃−p) < p log A, this grows exponentially and p̃ ∈ P(K) by (iv).
So P(K) = (1,p_0(K)); in particular Lerner's inequality fails at p = p_0(K) if p_0(K) < ∞.

**2.4 Theorem 1(b).** By 1.6, v_K is a fixed point and 0 < v_K ≤ 1. If v_K ∈ L^p then p ∈ Q(K). Conversely let 0 ≤ f ∈ L^p, f ≠ 0, Mf = f a.e. Then F = Mf is lsc, F = f a.e., MF = Mf = F everywhere, and F > 0 everywhere. So F ≥ c > 0 on the compact set K, and (CP)
(A_rF ≤ MF = F) gives F ≥ cv_K. So v_K ∈ L^p. If p′ > p and v_K ∈ L^p, then v_K^{p′} ≤ v_K^p, so p′ ∈ Q(K). ∎

**2.5 Theorem 1(c).** P(K) ≠ ∅ by [I]. A fixed point in L^p contradicts Lerner's inequality, so P(K)∩Q(K) = ∅. If p ∈ P(K), q ∈ Q(K), then q ≤ p is impossible, since it would give p ∈ Q(K) by (b). So p < q, and p_0(K) ≤ q_0(K). For n ≥ 3, (1,n/(n−2)) ⊂ P(K) by [I].
For balls and n ≥ 3, P(K) = (1,n/(n−2)) by [I], and for p > n/(n−2) h_1 is a fixed point in L^p [I, 5.4], so q_0 ≤ n/(n−2). For n ≤ 2, P(K) = (1,∞) by [I], so p_0 = q_0 = ∞. ∎

**2.6 Proposition 2.** Let p* = sup{p > 1 : R_N(p) → ∞}. By (i) P(K) ⊂ {p : R_N(p) → ∞}, so p_0(K) ≤ p*. Conversely let R_N(p) → ∞ and 1 < p′ < p. Choose N with L' := R_N(p)(p−p′)/p ≥ 2. For every E with 0 < |E| < ∞ there is s ∈ (0,1) with
s^{p′}|{M^N1_E > s}| ≥ L'|E|; otherwise ‖M^N1_E‖_p^p < L'|E|∫_0^1ps^{p−1−p′}ds = R_N(p)|E|. Put E_0 = E and, inductively, E_k = {M^N1_{E_{k−1}} > s_k}, 0 < |E_k| < ∞, s_k^{p′}|E_k| ≥ L'|E_{k−1}|. Since M^N1_{E_{k−1}} ≥ s_k1_{E_k}, we get
M^{kN}1_E ≥ s_1⋯s_{k−1}M^N1_{E_{k−1}} > s_1⋯s_k on E_k, so ‖M^{kN}1_E‖_{p′}^{p′} ≥ (s_1⋯s_k)^{p′}|E_k| ≥ L'^k|E|. Thus R_{kN}(p′) ≥ 2^k for all k, and p′ ∈ P(K) by (iv). So p_0(K) ≥ p*. (The set of such p is never empty, because P(K) ≠ ∅.) ∎

## 3. Proposition 5

Let 0 ≤ f ∈ L^p(ℝ^d), f ≠ 0, T > 0 and F_T(x,y) = f(x)1_{TK_2}(y) on ℝ^d×ℝ^m. Averages over (x,y)+r(K_1×K_2) of products factor: A_rF_T(x,y) = A_r^{(K_1)}f(x)·A_r^{(K_2)}1_{TK_2}(y). The second factor is ≤ min(1,(T/r)^m), and it vanishes if r < D(y) := (‖y‖_{K_2}−T)_+. With
f*_D := sup_{r≥D}A_r^{(K_1)}f (f*_0 = M^{(K_1)}f) this gives M^{(K)}F_T(x,y) ≤ min(1,(T/D(y))^m)f*_{D(y)}(x). Integrate; since |{‖y‖_{K_2} ≤ ϱ}| = |K_2|ϱ^m,

    ‖M^{(K)}F_T‖_p^p / (|K_2|T^m) ≤ ‖M^{(K_1)}f‖_p^p + ∫_0^∞ m(1+σ)^{m−1} min(1,σ^{−mp}) ‖f*_{Tσ}‖_p^p dσ.

Here ‖f*_{Tσ}‖_p ≤ ‖M^{(K_1)}f‖_p < ∞, and ‖f*_D‖_p → 0 as D → ∞ by dominated convergence, because f*_D ≤ M^{(K_1)}f ∈ L^p and f*_D ≤ |DK_1|^{−1/p}‖f‖_p → 0. As p > 1, (1+σ)^{m−1}min(1,σ^{−mp}) is integrable, so the last integral tends to 0 as T → ∞. Since ‖F_T‖_p^p = |K_2|T^m‖f‖_p^p,
limsup_{T→∞}‖M^{(K)}F_T‖_p/‖F_T‖_p ≤ ‖M^{(K_1)}f‖_p/‖f‖_p. If Lerner's inequality fails for (p,K_1), the right side can be made as close to 1 as we like, so it fails for (p,K). Hence P(K) ⊂ P(K_1), and by symmetry P(K) ⊂ P(K_2), so p_0(K) ≤ min(p_0(K_1),p_0(K_2)). ∎

## 4. Superharmonicity and the exponent α(K): Theorem 3(a)

From now on n ≥ 3. A *supersolution* is a bounded lsc function g: ℝⁿ → [0,∞) with A_rg ≤ g everywhere for all r > 0; every v_E is one.

**Lemma 4.1.** Let K have covariance I and let g be a supersolution. Then g is superharmonic: g(x) is at least the average of g over every Euclidean ball and every Euclidean sphere centred at x.
*Proof.* Let g_ε = g∗η_ε with a smooth even mollifier. g_ε has bounded derivatives, A_rg_ε = (A_rg)∗η_ε ≤ g_ε, and Taylor's formula gives A_rg_ε(x) = g_ε(x) + (r²/2)Δg_ε(x) + O(r³). So Δg_ε ≤ 0, and the average of g_ε over the Euclidean ball B(x,ρ) is ≤ g_ε(x).
Let ε → 0 along a sequence with g_ε → g a.e.: G(x) := avg_{B(x,ρ)}g ≤ g(x) for a.e. x. G is continuous, so for every x, G(x) = lim_{r→0}A_rG(x) ≤ liminf_{r→0}A_rg(x) ≤ g(x). So g is lsc with the super-mean-value property on all balls, i.e. superharmonic. For spheres: take continuous u_k ↑ g on
∂B(x,ρ) and their Poisson extensions H_k; g − H_k is lsc on the closed ball, ≥ 0 on the boundary, and has the super-mean-value property inside, so g ≥ H_k by the minimum principle; at the centre g(x) ≥ avg_{∂B(x,ρ)}u_k → avg_{∂B(x,ρ)}g. ∎

**Lemma 4.2 (weak Harnack).** Let K have covariance I. There is C_1 = C_1(n) with avg_{B'}g ≤ C_1 inf_{B'}g for every ball B' = z+ρK and every supersolution g.
*Proof.* For y ∈ B', B' ⊂ B(y,2b_nρ), so g(y) ≥ avg_{B(y,2b_nρ)}g ≥ |ρK|/(ω_n(2b_nρ)ⁿ)·avg_{B'}g. Take C_1 = ω_n(2b_n)ⁿβ'_n. ∎

**Lemma 4.3.** Let K have covariance I. Then v_B ≥ h_1. If K is a Euclidean ball, v_B = h_1.
*Proof.* v_B = 1 for |x| < 1. For 0 < ε < 1 the function v_B − ((1−ε)/|x|)^{n−2} is superharmonic in |x| > 1−ε, lsc, ≥ 0 on |x| = 1−ε, and its liminf at ∞ is ≥ 0. By the minimum principle it is ≥ 0. Let ε → 0; for |x| = 1 use v_B ≥ avg_{B(x,ρ)}v_B, ρ → 0, and continuity of h_1.
If K is a Euclidean ball, A_rh_1 ≤ h_1 [I, 5.4] and (CP) gives v_B ≤ h_1. ∎

**4.4 Definition of α.** Let E = K, or E = B when K has covariance I (v_B is always formed with averages over K). Put a_E(R) = inf_{x∈RE}v_E(x). It is nonincreasing in R, a_E ≤ 1, and a_E(R) > 0 because v_E is lsc and positive. By (CP) with g = v_E ≥ a_E(R)1_{RE} and v_{RE}(x) = v_E(x/R),

    v_E(x) ≥ a_E(R) v_E(x/R),   hence   a_E(RS) ≥ a_E(R)a_E(S)   (R, S ≥ 1).        (4.1)

So ϕ(t) = −log a_E(e^t), t ≥ 0, is nonnegative, nondecreasing and subadditive. For s, t > 0: ϕ(t) ≤ ϕ(⌈t/s⌉s) ≤ ⌈t/s⌉ϕ(s), so limsup_{t→∞}ϕ(t)/t ≤ ϕ(s)/s for every s. Hence the limit α_E = lim_{R→∞}−log a_E(R)/log R exists, is finite, and equals inf_{R>1}−log a_E(R)/log R. In particular

    a_E(R) ≤ R^{−α_E} for all R ≥ 1;   for every α' > α_E there is c > 0 with a_E(R) ≥ cR^{−α'} for all R ≥ 1.        (4.2)

α(K) := α_K. By 1.6, a_{TK} = a_K for linear T, so α(TK) = α(K). If K has covariance I and c'B ⊂ K ⊂ c''B, then v_B(x/c') ≤ v_K(x) ≤ v_B(x/c''), so a_B(c''R/c') ≤ a_K(R) ≤ a_B(c'R/c''), and α_B = α(K). Therefore, for K with covariance I,

    α(K) ≤ −log a_B(R)/log R   for every single R > 1,   and   a_B(R) = inf_{|x|=R}v_B(x).        (4.3)

(The second part: for 0 < λ < 1, v_B(λx) ≥ v_{λB}(λx) = v_B(x).)

**4.5 Theorem 3(a).** α(K) ≥ 0 is clear. By invariance let K have covariance I. By Lemma 4.3 a_B(R) ≥ R^{2−n}, so α(K) ≤ n−2 by (4.3). If K is a ball, then a_B(R) ≤ R^{2−n} for R > 1, so α(K) = n−2. ∎

## 5. Harnack inequality and q_0(K) = n/α(K)

**Proposition 5.1.** There is C_4 = C_4(n) such that for every body K ⊂ ℝⁿ, n ≥ 3:   v_K(x) ≤ C_4 a_K(2‖x‖_K) for ‖x‖_K ≥ 2.

By 1.6 we may assume that K has covariance I. Write v = v_K. The difficulty: v(x) = sup_rA_rv(x), and there is no control on the radius at which the supremum is (almost) attained; it may even be "r → 0", where the equation v = Mv says nothing. The second point is removed by truncation (5.2),
the first one by sliding paraboloids (5.4).

**5.2 Truncated iterates.** Fix r_0 > 0 and put T_0f = sup_{r≥r_0}A_rf, u_0 = 1_K, u_N = max(1_K,T_0u_{N−1}). By induction u_{N−1} ≤ u_N, 0 ≤ u_N ≤ 1, u_N ∈ L², and u_N ≤ v a.e. For 0 ≤ f ∈ L²∩L^∞, f ≠ 0: A_rf(x) is continuous in r, A_rf(x) ≤ |rK|^{−1/2}‖f‖_2 → 0 as r → ∞, and
|A_rf(x) − A_rf(x′)| ≤ ‖f‖_∞|(x+rK)△(x′+rK)|/|rK| → 0 as x′ → x, uniformly in r ≥ r_0. So T_0f is continuous and its supremum is attained at every point. Since u_N = T_0u_{N−1} off K and u_{N−1} ≤ u_N:

(5.1) *u_N (N ≥ 1) is continuous on ℝⁿ∖K, u_N ≤ v there, and for every x ∉ K there is r(x) ≥ r_0 with u_N(x) ≤ A_{r(x)}u_N(x).*

(5.2) *sup_{N,r_0}u_N = v on ℝⁿ∖K.* Indeed let w_k be u_k formed with r_0 = 1/k. Then w_k ↑ u* (u_N increases with N and when r_0 decreases), and A_rw_k ≤ w_{k+1} if k ≥ 1/r. So A_ru* ≤ u* for all r > 0, u* ≥ 1_K, and u* ≥ v by (CP).

So it suffices to prove u_N(x) ≤ C_4a_K(2‖x‖_K) with C_4 independent of N and r_0.

**5.3 Averages of v.** Let R ≥ 2 and A = a_K(2R) = inf_{2RK}v. If ‖x‖_K ≤ 5R/4 and r > 0, then

    A_rv(x) ≤ C_2 max(1,(R/r)ⁿ) A,   C_2 = 4ⁿC_1.        (5.3)

For r ≤ R/2: x+rK ⊂ 2RK, so A_rv(x) ≤ (2R/r)ⁿavg_{2RK}v ≤ (2R/r)ⁿC_1A (Lemma 4.2). For r > R/2: x+rK ⊂ 4rK and 2RK ⊂ 4rK, so A_rv(x) ≤ 4ⁿavg_{4rK}v ≤ 4ⁿC_1inf_{4rK}v ≤ 4ⁿC_1A.

**Lemma 5.4 (sliding paraboloids).** There are κ, η ∈ (0,1/2], depending only on n, with the following property. Let K have covariance I, Ω = x_0+ρK, s > 0, and let w: Ω → [0,∞) be bounded and lsc. Suppose that for every x ∈ Ω with w(x) < s there is r ∈ (0,κρ) such that
A_rw(x) ≤ w(x) provided that x+rK ⊂ Ω. If |{x ∈ Ω : w(x) < s}| < η|Ω|, then w(x_0) ≥ s/4.

*Proof.* Put a = a_n/2, so {|z| ≤ a} ⊂ K and ‖z‖_K ≤ |z|/a; Λ = 16/a²; T = max(2·10ⁿ, 2·8ⁿ/(β_nω_naⁿ)); κ = min(1/2,(2TnΛ)^{−1/2}); C_5 = 2Tn/a; η = (1/4)(a/(80C_5))ⁿ. Suppose w(x_0) < s/4. We show |{w < s}| ≥ 2η|Ω|.

*Contact points.* Let Y = {y : |y−x_0| ≤ aρ/8}. For y ∈ Y the function Q_y(x) = w(x) + (Λs/ρ²)|x−y|² is lsc on the compact set Ω; let x(y) be a minimum point and m_y = Q_y(x(y)). Then m_y ≤ Q_y(x_0) < s/4 + (16/a²)(a²/64)s = s/2. So w(x(y)) < s/2,
|x(y)−y|² < ρ²/(2Λ) = a²ρ²/32, hence |x(y)−x_0| < (0.177+0.125)aρ and ‖x(y)−x_0‖_K < 0.31ρ. Let r(y) < κρ ≤ ρ/2 be the radius given by the hypothesis at x(y). Then x(y)+r(y)K ⊂ Ω and A_{r(y)}w(x(y)) ≤ w(x(y)).

*Measure estimate.* Let g_y = Q_y − m_y ≥ 0 on Ω, x = x(y), r = r(y). Since E|x+rU−y|² = |x−y|² + nr²,

    A_rg_y(x) = A_rw(x) + (Λs/ρ²)(|x−y|²+nr²) − m_y ≤ nΛsr²/ρ².

Let F_y = {z ∈ x+rK : g_y(z) ≤ TnΛsr²/ρ²}. By Chebyshev |(x+rK)∖F_y| ≤ |rK|/T. On F_y, w ≤ g_y + m_y < TnΛκ²s + s/2 ≤ s. So F_y ⊂ {w < s}.

*Selection.* By the Vitali covering lemma (closed balls of a norm with bounded radii: there is a countable disjoint subfamily whose 5-fold enlargements cover the union) applied to the balls x(y)+(r(y)/10)K, y ∈ Y, there are y_1,y_2,… ∈ Y such that, with x_i = x(y_i), r_i = r(y_i), the balls x_i+(r_i/10)K are
disjoint and {x(y) : y ∈ Y} ⊂ ⋃(x_i+(r_i/2)K).

*Claim: if x(y) ∈ x_i+(r_i/2)K, then |y−y_i| ≤ C_5r_i.* Let e = y−y_i ≠ 0 and x′ = x(y). g_y − g_{y_i} is affine with gradient −(2Λs/ρ²)e, and g_y(x′) = 0. So for z ∈ Ω
0 ≤ g_y(z) = g_{y_i}(z) − g_{y_i}(x′) − (2Λs/ρ²)⟨z−x′,e⟩, hence (2Λs/ρ²)⟨z−x′,e⟩ ≤ g_{y_i}(z).
The Euclidean ball B_e with centre x′+(3ar_i/8)e/|e| and radius ar_i/8 lies in x′+(r_i/2)K ⊂ x_i+r_iK, and ⟨z−x′,e⟩ ≥ (ar_i/4)|e| on B_e. Since |K| ≤ 1/β_n and T ≥ 2·8ⁿ/(β_nω_naⁿ), |B_e| = ω_n(ar_i/8)ⁿ ≥ 2|r_iK|/T > |(x_i+r_iK)∖F_{y_i}|, so B_e contains a point z ∈ F_{y_i}. For it
(2Λs/ρ²)(ar_i/4)|e| ≤ TnΛsr_i²/ρ², i.e. |e| ≤ C_5r_i.

*Conclusion.* Y is covered by the Euclidean balls with centres y_i and radii C_5r_i, so (aρ/8)ⁿ ≤ Σ(C_5r_i)ⁿ. The sets F_{y_i}∩(x_i+(r_i/10)K) are disjoint, contained in {w < s}, and have measure at least |(r_i/10)K| − |r_iK|/T ≥ ½|(r_i/10)K|. So
|{w < s}| ≥ ½10^{−n}|K|Σr_iⁿ ≥ ½10^{−n}|K|(aρ/(8C_5))ⁿ = 2η|Ω|. ∎

(Lower semicontinuity of w cannot be dropped: w = s·1_{|x−x_0|≥ϵ} would be a counterexample. This is why the continuous functions u_N are used.)

**5.5 Proof of Proposition 5.1.** Let u = u_N, ‖x_0‖_K = R ≥ 2, A = a_K(2R), L = u(x_0). Put θ = 1/16, S = Σ_{k≥0}(1+θ)^{−k/n}, C_3 = 1+max(2^{n+1}C_1/η, 2C_2κ^{−n}), C_4 = C_3(4S)ⁿ. Suppose L ≥ C_4A. Let L_k = (1+θ)^kL and ρ_kⁿ = C_3RⁿA/L_k. Then
Σ_kρ_k = R(C_3A/L)^{1/n}S ≤ R/4. I construct x_k with u(x_k) ≥ L_k and ‖x_{k+1}−x_k‖_K ≤ ρ_k for all k ≥ 0. This contradicts u ≤ 1, so L < C_4A.

Given x_k, let Ω = x_k+ρ_kK. Since Σρ_j ≤ R/4, Ω ⊂ {3R/4 ≤ ‖x‖_K ≤ 5R/4}, so Ω∩K = ∅ and Ω ⊂ 2RK. Suppose u < (1+θ)L_k on Ω. Then w = (1+θ)L_k − u is positive and continuous on Ω. Let s = L_k/2 and check the hypotheses of Lemma 5.4.

* If w(x) < s, then u(x) > L_k/2. With r = r(x) from (5.1): L_k/2 < A_ru(x) ≤ A_rv(x) ≤ C_2max(1,(R/r)ⁿ)A. If r ≥ κρ_k, the right side is ≤ C_2(R/(κρ_k))ⁿA = C_2κ^{−n}L_k/C_3 ≤ L_k/2, a contradiction. So r < κρ_k. If x+rK ⊂ Ω, then A_rw(x) = (1+θ)L_k − A_ru(x) ≤ w(x).
* |{x ∈ Ω : w(x) < s}| ≤ |{x ∈ Ω : v(x) > L_k/2}| ≤ (2/L_k)∫_{2RK}v ≤ (2/L_k)C_1|2RK|A = (2^{n+1}C_1/C_3)|Ω| < η|Ω|.

So w(x_k) ≥ s/4 = L_k/8, i.e. u(x_k) ≤ (1+1/16−1/8)L_k < L_k, a contradiction. Hence there is x_{k+1} ∈ Ω with u(x_{k+1}) ≥ (1+θ)L_k = L_{k+1}. ∎

**5.6 Theorem 3(b), first part: q_0(K) = n/α(K).** Let α = α(K).
*q_0 ≥ n/α.* Let 1 < p < n/α (any p > 1 if α = 0). Choose α′ > α with pα′ < n. By (4.2) v_K(x) ≥ a_K(‖x‖_K) ≥ c‖x‖_K^{−α′} for ‖x‖_K ≥ 1, so v_K ∉ L^p and p ∉ Q(K) by Theorem 1(b). (This half does not use Proposition 5.1.)
*q_0 ≤ n/α.* Let α > 0 and p > n/α (then p > 1, as α ≤ n−2). By Proposition 5.1 and (4.2) v_K(x) ≤ C_4a_K(2‖x‖_K) ≤ C_4‖x‖_K^{−α} for ‖x‖_K ≥ 2, so v_K ∈ L^p and p ∈ Q(K). ∎

## 6. Improved local estimate: p_0(K) ≥ 1 + 2/α(K)

**Proposition 6.1.** Let n ≥ 3, K a body, α′ > α(K), 0 < ε < 1 and γ = α′/(α′+2−ε) ∈ (0,1). There are c > 0 and integers J(δ), 0 < δ ≤ 1, depending on K, α′, ε, such that |E| < ∞ and |E∩B′| ≥ δ|B′| for a ball B′ = z+ρK imply M^{J(δ)}1_E ≥ cδ^γ a.e. on B′.

By (LE), (1,1/γ) ⊂ P(K), and 1/γ = 1+(2−ε)/α′. Letting α′ ↓ α(K), ε ↓ 0 gives (1,1+2/α(K)) ⊂ P(K), so **p_0(K) ≥ 1+2/α(K)**, which equals 1+(2/n)q_0(K) by 5.6. This is the second part of Theorem 3(b). (For α(K) = n−2 the exponent γ → (n−2)/n is that of [I].)

For E ⊂ ℝⁿ let D(y,t) = |E∩(y+tK)|/|tK|, y ∈ ℝⁿ, t > 0.

**Lemma 6.2.** Let K have covariance I and 0 < ε < 1. There are c, C > 0 depending only on n, ε such that: if E ⊂ K, |E| > 0, 0 < Φ ≤ 1 and D(y,t) ≤ Φt^{−(2−ε)} for all y ∈ ℝⁿ, 0 < t ≤ 1, then M^J1_E ≥ c|E|/(|K|Φ) a.e. on K for all integers J ≥ C/Φ.

*Proof.* Random walk with step s = √Φ ≤ 1: ψ = 1_{sK}/|sK|, ψ^{∗j}(x) = s^{−n}φ^{∗j}(x/s), t_j = s√j.
*Upper bound.* By (1.1), splitting E into the shells kt_j ≤ ‖y−x‖_K < (k+1)t_j,

    ψ^{∗j}∗1_E(y) ≤ C_nt_j^{−n}Σ_{k≥0}e^{−c_nk}|E∩(y+(k+1)t_jK)| = C_n|K|Σ_{k≥0}e^{−c_nk}(k+1)ⁿD(y,(k+1)t_j).

For t ≤ 1, D(y,t) ≤ Φt^{−(2−ε)}. For t > 1, D(y,t) ≤ |E|/|tK| = D(0,1)t^{−n} ≤ Φt^{−n} ≤ Φt^{−(2−ε)}. So D(y,(k+1)t_j) ≤ Φt_j^{−(2−ε)} for all k ≥ 0, and with |K| ≤ 1/β_n
ψ^{∗j}∗1_E ≤ C′_nΦt_j^{−(2−ε)} = C′_nΦ^{ε/2}j^{−1+ε/2}. Since Σ_{j≤J}j^{−1+ε/2} ≤ (2/ε)J^{ε/2}, ‖S_J‖_∞ ≤ 1+(2C′_n/ε)(ΦJ)^{ε/2}.
*Lower bound.* Let m = 1+⌈4b_n²/(a_n²Φ)⌉ and J = 2m; then 4/Φ ≤ m ≤ C″_n/Φ. If x ∈ K, y ∈ E, then |x−y| ≤ 2b_n < a_ns√j for j ≥ m, so ψ^{∗j}∗1_E(x) ≥ e^{−1}β_n(s√j)^{−n}|E| ≥ e^{−1}β_n(2mΦ)^{−n/2}|E| for m ≤ j ≤ 2m. As mΦ ≤ C″_n, S_J ≥ c_nm|E| ≥ c′_n|E|/(|K|Φ) on K.
By (H), M^J1_E ≥ S_J/‖S_J‖_∞ ≥ c|E|/(|K|Φ) a.e. on K, because ΦJ ≤ 2C″_n. For larger J use 1.1. ∎

**6.3 Proof of Proposition 6.1.** By linear invariance, dilation, translation and monotonicity assume that K has covariance I, B′ = K, E ⊂ K, |E| = δ|K|. Put Φ_0 = sup{D(y,t)t^{2−ε} : y ∈ ℝⁿ, 0 < t ≤ 1}. Then Φ_0 ≥ D(0,1) = δ. Since D ≤ 1, only t ≥ t_δ := δ^{1/(2−ε)} matter, and
D(y,t) = 0 for ‖y‖_K > 1+t. So by continuity of D the supremum is attained at some (y_0,t_0) with t_δ ≤ t_0 ≤ 1, ‖y_0‖_K ≤ 2. Let D_0 = D(y_0,t_0), so Φ_0 = D_0t_0^{2−ε}, δ ≤ Φ_0 ≤ D_0 ≤ 1 and Φ_0 ≤ t_0^{2−ε}. Let J = ⌈C/δ⌉ with C from Lemma 6.2.

(a) Lemma 6.2 for E and Φ = Φ_0:   M^J1_E ≥ cδ/Φ_0 ≥ cδt_0^{−(2−ε)}   a.e. on K.

(b) Lemma 6.2 for E′ = t_0^{−1}((E∩(y_0+t_0K))−y_0) ⊂ K. For 0 < t ≤ 1, |E′∩(y+tK)|/|tK| ≤ D(y_0+t_0y,t_0t) ≤ Φ_0(t_0t)^{−(2−ε)} = D_0t^{−(2−ε)}, and |E′|/|K| = D_0. So the lemma applies with Φ = D_0 and gives M^J1_{E′} ≥ c a.e. on K, i.e. M^J1_E ≥ c a.e. on y_0+t_0K.

(c) By (4.2) a_K(R) ≥ c_2R^{−α′} for R ≥ 1. Let 2^I ≥ 3/t_δ. For i = 0,…,I the open sets {M^k1_K > a_K(2^i)/2} increase with k and cover the compact set 2^iK. So there is N = N(δ) with M^N1_K ≥ a_K(2^i)/2 on 2^iK for all i ≤ I, hence M^N1_K ≥ c_3R^{−α′} on RK for all 1 ≤ R ≤ 3/t_δ, c_3 = c_22^{−α′−1}.
Since K ⊂ y_0+3K = y_0+t_0(3/t_0)K, (b) gives M^{J+N}1_E ≥ cM^N1_{y_0+t_0K} ≥ cc_3(3/t_0)^{−α′} on K.

Altogether M^{J+N}1_E ≥ c′max(δt_0^{−(2−ε)},t_0^{α′}) a.e. on K. If t_0^{α′+2−ε} ≥ δ, the second term is ≥ δ^γ; otherwise the first one is ≥ δ·δ^{−(2−ε)/(α′+2−ε)} = δ^γ. ∎

## 7. Theorem 3(c)

By invariance let K = K′ have covariance I (condition (5) does not depend on the choice of K′: two isotropic linear images differ by an orthogonal map and a dilation, h is radial, and all r > 0 are allowed). I prove (1) ⇔ (2) ⇒ (3) ⇒ (5) ⇒ (4) ⇒ (2). (Proposition 5.1 is not used.)

*(1) ⇔ (2).* 2.3: P(K) = (1,p_0(K)) is open, so n/(n−2) ∈ P(K) if and only if p_0(K) > n/(n−2).
*(2) ⇒ (3).* p_0(K) ≤ q_0(K).
*(3) ⇒ (5).* Suppose (5) fails: A_rh ≤ h on ℝⁿ∖{0} for all r > 0. Then A_rh_1 ≤ min(1,A_rh) ≤ h_1 everywhere, and h_1 ≥ 1_B, so v_B ≤ h_1 by (CP). As K ⊂ c″B, v_K ≤ v_{c″B} = v_B(·/c″) ∈ L^p for every p > n/(n−2). So q_0(K) ≤ n/(n−2).
*(5) ⇒ (4).* Let A_rh(x_0) > h(x_0), x_0 ≠ 0, r > 0. A_rh is continuous (h ∈ L¹_loc), so there are ε > 0 and a closed Euclidean ball G ∌ 0 with centre x_0 and A_rh ≥ (1+2ε)h on G. For λ > 0, A_{λr}h(λx) = λ^{2−n}A_rh(x), so A_{λr}h ≥ (1+2ε)h on λG. Moreover A_{λr}(h−h_1) ≤ |λrK|^{−1}∫_Bh = C′λ^{−n},
while h ≥ c′λ^{2−n} on λG. So for λ large, λG∩B = ∅ and v_B ≥ A_{λr}v_B ≥ A_{λr}h_1 ≥ (1+ε)h on λG (Lemma 4.3). The function w = v_B−h is lsc and superharmonic in the domain {|x| > 1}, w ≥ 0, and w > 0 on λG. By the strong minimum principle w > 0 in {|x| > 1}. By lower semicontinuity
min_{|x|=2}w > 0, so a_B(2) > 2^{2−n} and α(K) ≤ −log a_B(2)/log 2 < n−2 by (4.3).
*(4) ⇒ (2).* p_0(K) ≥ 1+2/α(K) > 1+2/(n−2) = n/(n−2). ∎ (By 5.6, (3) and (4) are also directly equivalent.)

**Cube and cross-polytope.** Both are invariant under permutations and sign changes of the coordinates, so they are in isotropic position. Let μ_4 = E U_1⁴, μ_{22} = E U_1²U_2². For fixed x ≠ 0 and small r, Taylor's formula and Δh = 0 give

    A_rh(x) = h(x) + (r⁴/24)E(U·∇)⁴h(x) + O(r⁶),   E(U·∇)⁴h = (μ_4−3μ_{22})Σ_i∂_i⁴h + 3μ_{22}Δ²h = (μ_4−3μ_{22})H,   H := Σ_i∂_i⁴h.

For the cube [−1,1]ⁿ, μ_4−3μ_{22} = 1/5−1/3 < 0. For {Σ|x_i| ≤ 1}, E Π|U_i|^{k_i} = n!Πk_i!/(n+Σk_i)!, so μ_4−3μ_{22} = (24−12)n!/(n+4)! > 0. H(e_1) = (n−2)(n−1)n(n+1) + (n−1)·3n(n−2) = n(n−1)(n−2)(n+4) > 0. So (5) holds for the cross-polytope with x = e_1 and small r.
The integral of ∂_e⁴h over S^{n−1} is the same for all unit vectors e, because h is radial, and its mean over e is a multiple of ∫Δ²h = 0. So ∫_{S^{n−1}}H = 0, and since H(e_1) > 0 there is x ∈ S^{n−1} with H(x) < 0. So (5) holds for the cube with this x and small r. ∎

## 8. Theorem 4

Let n ≥ 20000, m = n−1, K = B^{n−1}×[−1,1]. *Upper bound for p_0.* By [I] Lerner's inequality fails for the ball B^{n−1} ⊂ ℝ^{n−1} (n−1 ≥ 3) for all p ≥ (n−1)/(n−3). By Proposition 5 it fails for (p,K) for the same p. So p_0(K) ≤ (n−1)/(n−3), and the failure holds on the whole range stated, endpoint included.

*Lower bound for q_0.* By the easy half of 5.6, q_0(K) ≥ n/α(K), and n/β = (n−1)/(n−3) for β = n(n−3)/(n−1) = n−2−2/(n−1). So everything follows from

    α(K) < n−2−2/(n−1).        (8.1)

**Isotropic position.** K′ = B^m(√(n+1))×[−√3,√3] ⊂ ℝ^m×ℝ is a linear image of K with covariance I (a coordinate of a uniform vector in B^m(ϱ) has variance ϱ²/(m+2)). All averages are now over K′; v = v_B; points are x = (y,t). v is a supersolution, superharmonic, and v ≥ h_1.
Put q = √0.9975, ζ_* = √(1−q²) = 0.05, τ(ϱ) = qϱ√(3/(n+1)).

**8.2 One step of M gains a factor 1.2.** *v ≥ 1.2h on G := {(y,t) : |y| ≥ 100, 0.6τ(|y|) ≤ |t| ≤ 0.8τ(|y|)}.*

Let (y,t) ∈ G, ϱ = |y|, τ = τ(ϱ), r = qϱ/√(n+1). Then x+rK′ = (y+B^m(qϱ))×[t−τ,t+τ] and [−0.2τ,0.2τ] ⊂ [t−τ,t+τ]. Let I(w) = ∫_{−w}^w(1+σ²)^{−(n−2)/2}dσ. For ϱ/100 ≤ |z| ≤ ϱ/10 we have |z| ≥ 1, so h_1(z,·) = h(z,·) and

    ∫_{t−τ}^{t+τ}h_1(z,σ)dσ ≥ ∫_{−0.2τ}^{0.2τ}(|z|²+σ²)^{−(n−2)/2}dσ = |z|^{−(n−3)}I(0.2τ/|z|) ≥ |z|^{−(n−3)}I(w_0),   w_0 = 2q√(3/(n+1)).

|z|^{−(n−3)} = |z|^{−(m−2)} is harmonic in ℝ^m∖{0} and q < 1, so its average over y+B^m(qϱ) is ϱ^{−(n−3)}. Let Π′ be the law of ζ = |z|/ϱ under the probability measure with density proportional to |z|^{−(m−2)} on y+B^m(qϱ). Then

    v(x) ≥ A_rh_1(x) ≥ (I(w_0)/2τ) ϱ^{−(n−3)} Π′(0.01 ≤ ζ ≤ 0.1).        (8.2)

(i) *Π′(0.01 ≤ ζ ≤ 0.1) ≥ 1−10^{−6}.* The points of y+B^m(qϱ) with |z| = ζϱ form a spherical cap of angular radius χ, cos χ = (1+ζ²−q²)/(2ζ) = (ζ²+ζ_*²)/(2ζ) > 0. Its measure on S^{m−1} is (m−1)ω_{m−1}∫_0^χsin^{m−2} ≤ ω_{m−1}sin^{m−1}χ/cos χ. So the density of ζ is at most
ζω_{m−1}sin^{m−1}χ/(ω_mq^mcos χ). Here ζ/cos χ ≤ 2, sin²χ/q² = 1−(ζ−ζ_*²/ζ)²/(4q²), and ω_{m−1}/ω_m = π^{−1/2}Γ(m/2+1)/Γ((m+1)/2) ≤ ((m+1)/(2π))^{1/2} (log-convexity of Γ). So the density is at most
(2/q)(n/2π)^{1/2}exp(−(n−2)(ζ−ζ_*²/ζ)²/(8q²)) ≤ 0.8√n·exp(−(n−2)(ζ−ζ_*²/ζ)²/8).
For ζ ≥ 0.1, ζ−ζ_*²/ζ ≥ ζ−0.025 ≥ 0.075, so Π′(ζ > 0.1) ≤ 0.8√n·4/(0.075(n−2))·e^{−(n−2)0.075²/8} ≤ 3·10^{−7}. For ζ ≤ 0.01, ζ_*²/ζ−ζ ≥ 0.24, so Π′(ζ < 0.01) ≤ 0.008√n·e^{−(n−2)0.24²/8} < 10^{−50}. (Both bounds decrease in n and are evaluated at n = 20000.)

(ii) *I(w_0) ≥ 0.999(2π/(n−3))^{1/2}.* I(∞) = √πΓ((n−3)/2)/Γ((n−2)/2) ≥ (2π/(n−3))^{1/2}. The tail is I(∞)−I(w_0) ≤ (2/w_0)∫_{w_0}^∞σ(1+σ²)^{−(n−2)/2}dσ = 2(1+w_0²)^{−(n−4)/2}/((n−4)w_0). Since w_0² = 11.97/(n+1), (1+w_0²)^{−(n−4)/2} ≤ e^{−5.98} ≤ 0.00254, and
2/((n−4)w_0) ≤ 0.231(2π/(n−3))^{1/2}. So the tail is at most 0.0006(2π/(n−3))^{1/2}.

(iii) *Conclusion.* h(x) = ϱ^{−(n−2)}(1+t²/ϱ²)^{−(n−2)/2} and ϱ/(2τ) = ((n+1)/3)^{1/2}/(2q). So
v(x)/h(x) ≥ 0.998·½(2π/3)^{1/2}·(1+t²/ϱ²)^{(n−2)/2} ≥ 0.722(1+t²/ϱ²)^{(n−2)/2}. As t²/ϱ² ≥ 0.36·3q²/(n+1) = 1.0773/(n+1) and log(1+z) ≥ z−z²/2, the last factor is ≥ exp(0.5386·0.9998) ≥ 1.713. The product is ≥ 1.236. ∎

**8.3 One average over a sphere.** *v ≥ 1.002h on {|x| = R_0}, R_0 = 2n.*

Let |x| = R_0, x̂ = x/|x|, s_* = 1.1/√n, ρ̂ = √(1−s_*²), ρ = ρ̂R_0. Then R_0−ρ ≥ R_0s_*²/2 = 1.21 > 1. So the closed ball B(x,ρ) does not meet B, h is harmonic near it, and v ≥ h there. By Lemma 4.1 and 8.2

    v(x) ≥ avg_{∂B(x,ρ)}v ≥ h(x)(1+0.2Π(G)),   Π = the probability measure h(z)σ(dz)/h(x), σ = normalized surface measure on ∂B(x,ρ).        (8.3)

*The law Π.* Write z = |z|(cos χ·x̂+sin χ·ω), ω ∈ S^{n−2} ⊂ x̂^⊥, |z| = ζR_0, and let φ be the angle at x between −x and z−x. Under σ, φ has density c_nsin^{n−2}φ, c_n = 1/∫_0^πsin^{n−2}, and ω is uniform and independent of φ. ζ² = 1+ρ̂²−2ρ̂cos φ gives ζdζ = ρ̂sin φdφ, and the law of sines gives
sin φ/ζ = sin χ/ρ̂. So under Π, ζ has density (c_n/ρ̂)(sin χ/ρ̂)^{n−3}. Moreover 2cos χ = ζ+s_*²/ζ, so (sin χ/ρ̂)² = 1−(ζ−s_*²/ζ)²/(4ρ̂²). With ζ = s_*e^λ: cos χ = s_*cosh λ, and under Π

    λ has density (c_ns_*/ρ̂)(1−s_*²sinh²λ/ρ̂²)^{(n−3)/2}e^λ,   ω is uniform on S^{n−2} and independent of λ.        (8.4)

(iv) *Π(0 ≤ λ ≤ ½) ≥ 0.24.* c_n ≥ ((n−2)/2π)^{1/2} (log-convexity of Γ), so c_ns_*/ρ̂ ≥ 0.4388. For 0 ≤ λ ≤ ½, sinh²λ ≤ 0.2716, so (1−s_*²sinh²λ/ρ̂²)^{(n−3)/2} ≥ e^{−0.1645} ≥ 0.848. ∫_0^{1/2}e^λdλ ≥ 0.6487. The product is ≥ 0.241.

(v) *For every λ ∈ [0,½], Π(z ∈ G | λ) ≥ 0.052.* Now |z| = R_0s_*e^λ ≥ 2.2√n ≥ 311. By symmetry of G and h under t → −t let c = ⟨x̂,e_n⟩ ∈ [0,1]. Put 𝒯 = √n cos χ = 1.1cosh λ ∈ [1.1,1.2404], 𝒮 = √(1−c²)sin χ, W = √n⟨ω,e′⟩, where e′ is the unit vector in the direction of the projection of e_n to x̂^⊥
(any e′ if c = 1). Then k := √n z_n/|z| = c𝒯+𝒮W.
If 1.04 ≤ k ≤ 1.38, then z ∈ G: its ℝ^m-part has norm |z|(1−k²/n)^{1/2} ≥ 100, and the ratio of |t| to τ is k((n+1)/n)^{1/2}/(√3q(1−k²/n)^{1/2}) with √3q = 1.72988…, which lies between 1.04/1.7299 > 0.601 and 1.0001·1.38/1.7298 < 0.798.
If 𝒮 = 0 then k = 𝒯 ∈ [1.1,1.2404]. Let 𝒮 > 0. The condition is W ∈ [l,u], l = (1.04−c𝒯)/𝒮, u = (1.38−c𝒯)/𝒮 > 0, u−l = 0.34/𝒮 ≥ 0.34. W has the even density f_W(w) = c_{n−1}n^{−1/2}(1−w²/n)^{(n−4)/2}, which is nonincreasing in |w|, so the probability of an interval of length 0.34 is a nonincreasing function of the
modulus of its midpoint.
 – l ≤ 1.0401: this is clear if c𝒯 ≥ 1.04; otherwise l ≤ (1.04−1.1c)/(√(1−c²)sin χ) ≤ 1.04/sin χ, because 1.04√(1−c²) ≥ 1.04(1−c) ≥ 1.04−1.1c, and sin χ ≥ (1−1.54/n)^{1/2} ≥ 0.99996.
 – If l ≥ −0.17, then [l,l+0.34] ⊂ [l,u] has its midpoint in [0,1.2101], so the probability is at least P(1.0401 ≤ W ≤ 1.3801).
 – If l < −0.17, then c𝒯 > 1.04, so c > 0.838, 𝒮 < 0.546, u ≥ 0.1396/0.546 > 0.25, and [−0.17,0.17] ⊂ [l,u]. The same lower bound holds.
Finally P(1.0401 ≤ W ≤ 1.3801) ≥ 0.34f_W(1.3801) ≥ 0.34((n−3)/(2πn))^{1/2}exp(−(1.3801²/2)/(1−1.3801²/n)) ≥ 0.34·0.3989·0.3857 ≥ 0.0523.

By (iv), (v), Π(G) ≥ 0.24·0.052 ≥ 0.0124, and (8.3) gives v(x) ≥ 1.00248h(x). ∎

**8.4 End of the proof.** By 8.3 a_B(2n) ≥ 1.002(2n)^{2−n}, so (4.3) gives α(K) = α(K′) ≤ n−2−log(1.002)/log(2n). Now (n−1)log 1.002 > 2log(2n) for n ≥ 20000: at n = 20000 the two sides are > 39.9 and < 21.2, and when n increases by 1 the left side grows by more than 0.0019, the right side by less than 2/n ≤ 0.0001. So (8.1) holds.
This proves p_0(K) ≤ (n−1)/(n−3) < q_0(K). For (n−1)/(n−3) ≤ p < q_0(K) there is no nonzero fixed point in L^p by the definition of q_0(K), and Lerner's inequality fails for (p,K). ∎

**Which part of "n ≥ 20000" is confirmed.** All of it, with explicit constants. The factor needed at n = 20000 is (2n)^{2/(n−1)} = 1.00106; proved is 1.00248; evaluating the same two steps numerically instead of estimating them gives 1.0085 (Section 10).

## 9. Complements, special cases, dependencies

**9.1 Two-sided bound (not claimed in the statements).** With α = α(K) and C = C(n):   C^{−1}(1+‖x‖_K)^{−α} ≤ v_K(x) ≤ C(1+‖x‖_K)^{−α}. So Q(K) = (q_0(K),∞) (empty if α(K) = 0), while P(K) = (1,p_0(K)) by 2.3.
*Proof.* The upper bound is in 5.6 (trivial for ‖x‖_K ≤ 2). For the lower bound let R ≥ 8. v_K(λx) ≥ v_{λK}(λx) = v_K(x) for 0 < λ < 1, so by Proposition 5.1 v_K ≤ C_4a_K(R/2) ≤ C′a_K(R) outside (R/4)K, C′ = C_4/a_K(2) (use (4.1)). Let C_6 = max(C′,4ⁿC_1), g = v_K on RK and
g = min(v_K,C_6a_K(R)v_{RK}) off RK. Then A_rg ≤ g: this is clear at points where g = v_K. If x ∉ RK and g(x) = C_6a_K(R)v_{RK}(x), it suffices that the average of v_K over V = (x+rK)∩RK is ≤ C_6a_K(R), because then A_rg(x) ≤ C_6a_K(R)A_rv_{RK}(x) ≤ g(x). If V∩(R/4)K = ∅ this holds by the
choice of C′. Otherwise take y ∈ V, ‖y‖_K ≤ R/4; then r > 3R/4, and with μ = R/(4r), y+μ(x−y)+(R/4)K = (1−μ)y+μ(x+rK) ⊂ x+rK lies in (3R/4)K. So |V| ≥ 4^{−n}|RK| and the average is ≤ 4ⁿavg_{RK}v_K ≤ 4ⁿC_1a_K(R). By (CP) v_K ≤ g, so v_K(x) ≤ C_6a_K(R)v_K(x/R) off RK and
a_K(RS) ≤ C_6a_K(R)a_K(S) for S > 1. Iterating, −log a_K(R) − log C_6 ≤ α log R, i.e. a_K(R) ≥ C_6^{−1}R^{−α} for R ≥ 8. For R ≤ 8, a_K(R) ≥ a_K(8) ≥ c(n) by Lemma 4.3 and 4.4. Finally v_K(x) ≥ a_K(max(1,‖x‖_K)). ∎

**9.2 The cylinder.** min(1,|y|^{3−n}) is a supersolution for K = B^{n−1}×[−1,1] and is ≥ 1_K, so v_K(y,t) ≤ min(1,|y|^{3−n}) and α(K) ≥ n−3. Together with Theorem 4:

    1+2/α(K) ≤ p_0(K) ≤ (n−1)/(n−3) < q_0(K) ≤ n/(n−3).

So the window of exponents in Theorem 4 has length at most 1/(n−3). The lower bound for p_0 in Theorem 3(b) is consistent with the upper bound exactly because α(K) ≥ n−3.
*Mechanism.* Let x = (y,t), τ = √n t/|x|, and let r correspond to κ = q²/(1−q²). As n → ∞, A_rh(x)/h(x) → (1+κ)^{1/2}e^{τ²/2}E exp(−(√(1+κ)τ+√κV)²/2), where V has the law of the last coordinate of K′, i.e. V is uniform on [−√3,√3]. If V were a standard Gaussian, the limit would be 1 for all τ, κ (harmonicity of h).
For uniform V it is ½(2π/3)^{1/2}e^{τ²/2} for κ → ∞ and |τ| < √3, which exceeds 1 for 0.81 < |τ| < √3 and tends to 3.24 as |τ| → √3.

**9.3 Special cases.** (a) Balls: α = n−2, and both relations in Theorem 3(b) are equalities. (b) 1+(2/n)q ≤ q if and only if q ≥ n/(n−2), so 3(b) is compatible with p_0 ≤ q_0. (c) n ≤ 2: v_K ≡ 1, P(K) = (1,∞), and Theorem 1 and Proposition 2 are consistent. (d) If K_1 has dimension ≤ 2, Proposition 5 gives no
information, as it should. For balls K_1, K_2 of dimensions d, m ≥ 3: (d+m)/(d+m−2) ≤ p_0(K_1×K_2) ≤ min(d/(d−2),m/(m−2)). (e) I do not know whether α(K) = 0 can occur for n ≥ 3; the statements remain true with the stated conventions.

**9.4 Dependencies.** Theorem 4 uses only Theorem 1(b), Proposition 5, Lemmas 4.1–4.3, (4.1)–(4.3) and the easy half of 5.6. It uses neither the Harnack inequality nor Section 6. Theorem 3(c) uses Section 6 but not the Harnack inequality. The Harnack inequality is needed only for q_0(K) ≤ n/α(K) (and 9.1).

## 10. Numerics (floating point, sanity only; `code_blind_A2/checks2.py`)

* A. Section 8 with the exact laws of ζ and λ, n = 20000, 50000, 400000: both laws have mass 1.000000. Smallest gain on G 1.2416 (used 1.2). Π(0 ≤ λ ≤ ½) = 0.2685 (used 0.24). min over x̂ of Π(z ∈ G, 0 ≤ λ ≤ ½) = 0.0351 (used 0.0124). Combined factor 1.0085; needed at n = 20000: 1.00106.
* B, E. Numerical estimate of c*(n) = n−2−α(K) for the cylinder, by value iteration for functions |y|^{−(n−2)+c}Ψ(√n t/|y|); (8.1) is c*(n) > 2/(n−1). c* ≈ 0.244 in the limit n → ∞ and for n = 20000, 0.240 (n = 1000), 0.229 (100), 0.209 (30), 0.197 (20), 0.192 (16), 0.188 (14), 0.184 (13), 0.182 (12), 0.178 (11), 0.173 (10). Needed: 0.0001 (20000), 0.069 (30), 0.105 (20), 0.133 (16), 0.154 (14), 0.167 (13), 0.182 (12), 0.200 (11), 0.222 (10).
  So the inequality in Theorem 4 seems to be true for n ≥ 13, borderline at n = 12, and false for n ≤ 11 (tested downwards at n = 11, 10, 8, 6). Some lower bound on n is needed, but 20000 is far from optimal. (Discretized, no error bounds; E uses a wider grid and also radii with q ≥ 1.)
* C. Theorem 3(c) in ℝ³: for the cube A_rh−h is positive at (1,1,1)/√3 and negative at e_1 for r = 0.1, 0.2, 0.3; for the cross-polytope the signs are reversed, as predicted by the sign of μ_4−3μ_{22}.
* D. The laws of ζ and λ in Section 8 and the formula for A_rh agree with direct quadrature for n = 6 and n = 9 to 8 digits.

## 11. Points where I am least sure

1. *Lemma 5.4 and its use in 5.5* (needed only for q_0 ≤ n/α(K) and 9.1). It is the most technical step. Delicate points: only the radius r(x) chosen at the contact point is available; w must be lsc, which is why truncated iterates replace v_K; the Vitali balls have radius r/10 while the gradient estimate uses the ball of radius r.
   I re-derived it twice with all constants and tested it on w = s·1_{|x−x_0|>ϵ}, but an independent reading of this lemma is the most useful one.
2. *Section 6*: the choice of the maximal ball (y_0,t_0) and the upper bound for ‖S_J‖_∞, which uses the exponential decay (1.1). The second half of 3(b) and (4) ⇒ (2) in 3(c) depend on it.
3. *Constants in Section 8*: checked by hand and in floating point, not in interval arithmetic. The proved gain 0.00248 is more than twice the needed 0.00106, and none of the individual estimates is tight.
4. *Input from the first part*: failure of Lerner's inequality for balls at the endpoint p = n/(n−2) [I, 5.4] is used for p = (n−1)/(n−3) in Theorem 4. By 2.3 it also follows from failure for all larger p.

## 12. Literature and disclosures

* The exponents p_0(K), q_0(K) are from S. Zbarsky, J. Geom. Anal. 31 (2021), 817–824 (arXiv:1908.08487, read for the first part). There: absence of fixed points in L^p for p ≤ n/(n−2), and up to some q > n/(n−2) under a fourth moment condition, checked for the cube and the cross-polytope. This agrees with Theorem 3(c).
  On the relation of p_0 and q_0 it only remarks that absence of fixed points does not imply Lerner's inequality. I found no published statement of Theorem 1, Propositions 2 and 5, Theorems 3(a), (b) or 4 (searches for the first part, and arXiv listings on 21 December 2026).
* Lemma 5.4 is of the type used for fully nonlinear and nonlocal equations and for dynamic programming equations with bounded measurable increments (for example Arroyo–Blanc–Parviainen, arXiv:2109.01027 and arXiv:2207.01655; only abstracts and introductions were seen). It is proved here in full and nothing is imported from there.
* Imported theorems: Brunn–Minkowski (through [I, Lemma 6.2]), the Vitali covering lemma, Fekete's lemma (proved in one line in 4.4), minimum principles for superharmonic functions.
* Files of the repository opened in this part: `blind_statements_A2.md`, `blind_reconstruction_A.md`, my own report and code. No other file or folder was opened, listed or searched; no git command was used. One general web search was made in this part (on discrete dynamic programming equations); it returned nothing from this project.
  The disclosure in [I, Section 9] (three lines of a progress log on another problem, seen in a web search for the first part) contains nothing about the present statements.
