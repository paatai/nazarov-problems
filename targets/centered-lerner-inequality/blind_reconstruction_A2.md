Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): critical exponents of the centered maximal function

Monday 21 December 2026, PT. INTERMEDIATE VERSION: Sections 1–4 are complete, Sections 5–8 are being written (route below).
Level of the reconstruction: 1 (hypotheses and conclusions only). Inputs: `blind_statements_A2.md`, `blind_statements_A.md`, my own first part `blind_reconstruction_A.md` (quoted as [I]), published literature.

## 0. Verdicts

| Statement | Verdict | Proof |
|---|---|---|
| Theorem 1 | **VALID** | Section 2 |
| Proposition 2 | **VALID** | Section 2 |
| Theorem 3 | **VALID** | Sections 4–7 |
| Theorem 4 | **VALID**, for every n ≥ 20000 as stated | Section 8 |
| Proposition 5 | **VALID** | Section 3 |

No statement needs a correction or an additional hypothesis.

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

**1.7 (CP) Comparison.** Let g ≥ 0 be bounded and measurable with A_rg ≤ g everywhere for all r > 0. If c > 0 and g ≥ c1_E a.e., then g ≥ cv_E everywhere. (g ≥ Mg ≥ cM1_E, then g ≥ cM^N1_E by induction.)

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
(iii) M^Nf ≥ λM^N1_{\{f>λ\}} for λ > 0. Hence for every s ∈ (0,1), substituting t = λs,
‖M^Nf‖_p^p = s^p∫_0^∞pλ^{p−1}|{M^Nf > λs}|dλ ≥ ∫_0^∞pλ^{p−1}s^p|{M^N1_{\{f>λ\}} > s}|dλ.
(The integrand is monotone in λ and in s, so it is measurable.) Integrate over s ∈ (η_N,1) with respect to ds/s, which has mass CN, and use (ii) for E = {f > λ}: CN‖M^Nf‖_p^p ≥ ∫_0^∞pλ^{p−1}p^{−1}(R_N(p)−1)|{f > λ}|dλ = p^{−1}(R_N(p)−1)‖f‖_p^p.
(iv) By (iii) there is N with ‖M^Nf‖_p ≥ 2‖f‖_p for all f. Use (T). ∎

**2.2 Theorem 1(a).** If p ∈ P(K) with constant A and 1 < p′ < p, then R_N(p′) ≥ R_N(p) ≥ A^{Np}, so p′ ∈ P(K) by (iv). ∎

**2.3 P(K) is open.** (Used in Theorem 3(c).) Let p ∈ P(K) with constant A and p̃ > p. By (ii) for p,
‖M^N1_E‖_{p̃}^{p̃} ≥ ∫_{η_N}^1p̃s^{p̃−1}|{M^N1_E > s}|ds ≥ η_N^{p̃−p}(R_N(p)−1)|E|, so R_N(p̃) ≥ e^{−CN(p̃−p)}(A^{Np}−1). If C(p̃−p) < p log A, this grows exponentially and p̃ ∈ P(K) by (iv).
So P(K) = (1,p_0(K)); in particular Lerner's inequality fails at p = p_0(K) if p_0(K) < ∞.

**2.4 Theorem 1(b).** By 1.6, v_K is a fixed point and 0 < v_K ≤ 1. If v_K ∈ L^p then p ∈ Q(K). Conversely let 0 ≤ f ∈ L^p, f ≠ 0, Mf = f a.e. Then F = Mf is lsc, F = f a.e., MF = Mf = F everywhere, and F > 0 everywhere. So F ≥ c > 0 on the compact set K, and (CP)
[A_rF ≤ F; boundedness is not needed in its proof] gives F ≥ cv_K. So v_K ∈ L^p. If p′ > p and v_K ∈ L^p, then v_K^{p′} ≤ v_K^p, so p′ ∈ Q(K). ∎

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

**Lemma 4.3.** Let K have covariance I. Then v_B ≥ h_1. If K is a Euclidean ball, v_B = h_1 for |x| ≠ 1.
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

(Sections 5–8 follow.)
