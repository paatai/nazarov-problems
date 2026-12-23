Curated by Paata Ivanisvili

# N028. What one family of singular integrals knows about sparse operators on one weight: a dichotomy

Problem: N028 (what information is lost when Calderón–Zygmund operators are replaced by sparse operators). Role: constructor A, folder `targets/sparse-information-loss-2`.
Started 22 December 2026, 03:55 PT; this version: see the last line of the file.

**Status: PROVED** (complete proofs in Sections 1–5; cited theorems are listed with their places in Section 7).
For one weight, every exponent 1 < p < ∞ and every finite family 𝒯 of homogeneous singular integrals with smooth kernels that have no common zero we determine the power of [w]_{A_p} and the power of the norm that are lost when
the norms of 𝒯 are replaced by the norms of sparse operators (if (J) below fails, the power of [w]_{A_p} for every family that is not degenerate). The answer has two values, and the condition of Janson and Uchiyama decides between them: is H¹(ℝⁿ) characterized by 1 and 𝒯, or not?
For p = 2 the loss is exactly [w]^{1/4} if it is, and exactly [w]^{1/2} if it is not. In terms of the norm N of the family, sparse operators can be as large as N^{3/2} in the first case and N² in the second one; for one Riesz
transform N² is the right power up to one logarithm. This settles two items that the sheet lists as open: *one operator other than H on one weight, for instance one Riesz
transform for n ≥ 2* (the loss is [w]^{1/2}, more than for H), and *the theorem on H for p ≠ 2*.
*Not claimed:* two weights, matrix weights, kernels that are not homogeneous or not smooth; for families that satisfy (J) but have a common zero of all Ω_j at ±u, the exponent of [w] (for p = 2 it lies in
[1/4, 3/8]); whether the logarithm for one Riesz transform is needed; the best power of the *norm* for
other operators whose Ω vanishes at ±u (for p = 2 it lies in [2, 3]).

---

## Claims

**Definitions.** n ≥ 1, 1 < p < ∞, p′ = p/(p−1). Cubes have sides parallel to the axes, ℓ(Q) is the side of Q, tQ the concentric cube with side tℓ(Q), ⟨f⟩_Q the Lebesgue mean, ⟨f⟩_Q^μ = μ(Q)^{−1}∫_Q f dμ.
A weight is a locally integrable w > 0; σ = w^{1−p′}; [w]_{A_p} = sup_Q ⟨w⟩_Q⟨σ⟩_Q^{p−1}. A family 𝒮 of cubes of a dyadic lattice 𝒟 is Λ-Carleson if Σ_{R∈𝒮, R⊂Q}|R| ≤ Λ|Q| for all Q ∈ 𝒟;
A_𝒮 f = Σ_{R∈𝒮}⟨f⟩_R 1_R.
𝒯 = (T_1,…,T_M), T_j f = p.v. K_j∗f, K_j(x) = Ω_j(x/|x|)|x|^{−n}, Ω_j ∈ C^∞(S^{n−1};ℂ) with mean zero, not all of them ≡ 0; m_j is the multiplier of T_j (smooth off 0, homogeneous of degree 0);
N_p(w) = max_j‖T_j‖_{L^p(w)→L^p(w)}.

* (E) for every u ∈ S^{n−1} there is j with Ω_j(u) ≠ 0.
* (ND) there are u_0 ∈ S^{n−1}, j, k with Ω_j(u_0) ≠ 0 and Ω_k(−u_0) ≠ 0.
* (J) for every ξ ∈ S^{n−1} there is j with m_j(ξ) ≠ m_j(−ξ).

By Janson and Uchiyama, (J) ⟺ c‖f‖_{H¹} ≤ ‖f‖_1 + Σ_j‖T_jf‖_1 ≤ C‖f‖_{H¹}. Put λ_p = 1/(p+2) for p ≥ 2, λ_p = 1/(3p−2) for p ≤ 2, and θ_p = ½max(1, 1/(p−1)).
C, c > 0 depend only on n, p, 𝒯, Λ.

> **Theorem 1.** For all w ∈ A_p and all Λ-Carleson 𝒮:
> (a) (ND) ⟹ ‖A_𝒮‖_{L^p(w)} ≤ C[w]_{A_p}^{θ_p} N_p(w);
> (b) (E) ⟹ ‖A_𝒮‖_{L^p(w)} ≤ C N_p(w)²;
> (c) (E) and (J) ⟹ ‖A_𝒮‖_{L^p(w)} ≤ C N_p(w)^{3/2} and ‖A_𝒮‖_{L^p(w)} ≤ C[w]_{A_p}^{λ_p}N_p(w).
>
> **Theorem 2.** (a) If (J) fails, the exponents in (a) and (b) are best possible for every p: there are w_i ∈ A_p, [w_i]_{A_p} → ∞, and C_n-Carleson 𝒮_i with
> ‖A_{𝒮_i}‖ ≥ c[w_i]^{θ_p}N_p(w_i) and ‖A_{𝒮_i}‖ ≥ cN_p(w_i)².
> (b) For every family 𝒯 and every p there are w_i ∈ A_p, bounded and bounded away from 0, [w_i]_{A_p} → ∞, and 8/7-Carleson 𝒮_i with
> ‖A_{𝒮_i}‖ ≥ c[w_i]^{λ_p}N_p(w_i) and ‖A_{𝒮_i}‖ ≥ cN_p(w_i)^{3/2}. So the exponents in (c) are best possible.
>
> **Corollary 3.** (a) n = 1: ‖A_𝒮‖_{L^p(w)} ≤ C‖H‖_{L^p(w)}^{3/2} and ≤ C[w]_{A_p}^{λ_p}‖H‖_{L^p(w)} for all 1 < p < ∞, both sharp.
> (b) n ≥ 2: for a single operator with a real kernel, in particular one Riesz transform R_1, (J) fails; for n ≥ 3 it fails for every single operator. So R_1 loses exactly [w]_{A_p}^{θ_p}; [w]^{1/2} for p = 2.
> (c) All Riesz transforms together lose exactly [w]_{A_p}^{λ_p}, in every dimension; [w]^{1/4} for p = 2.
> (d) A family with real kernels that satisfies (J) has at least n members.
>
> **Theorem 4** (p = 2). (a) (ND) ⟹ [w]_{A_2} ≤ CN_2(w)⁴. (b) If n ≥ 2, (ND) holds and Ω_j(u) = Ω_j(−u) = 0 for all j and some unit vector u, then there are w_i ∈ A_2, N_2(w_i) → ∞, with
> [w_i]_{A_2} ≥ cN_2(w_i)⁴/(log N_2(w_i))². So [w]_{A_2} ≤ C‖R_1‖²_{L²(w)} is false for n ≥ 2. (c) Under the hypotheses of (b) there are single cubes R_i with ‖A_{{R_i}}‖_{L²(w_i)} ≥ cN_2(w_i)²/log N_2(w_i). So the first inequality
> of (1c) is false without (E); families with (J), (ND) and without (E) exist for n = 2.
>
> **Theorem 5.** n ≥ 2, 1 < p < ∞, one Riesz transform: ‖A_𝒮‖_{L^p(w)} ≤ C N² log(e+N), N = ‖R_1‖_{L^p(w)}, for all w ∈ A_p and all Λ-Carleson 𝒮. The power 2 is best possible by (2a).

(If (ND) holds and N_p(w) < ∞, then w ∈ A_p by a theorem of Stein; so (b) and the first inequality of (c) hold for every weight w.)
(Adding multiples of the identity to the T_j changes nothing: N_p(w) ≥ c by Lemma 5, whose proof uses only the kernel off the diagonal, and m_j(ξ) − m_j(−ξ) does not change.)

**Ledger.** Theorems 1, 2, 4, 5, Corollary 3 [proved]. All cited results are theorems from the literature, none is used outside its hypotheses [proved, not conditional]. A numerical check of the example for (2b) (Section 8) is
only a sanity check [numerical]. Failed: extrapolation or the scaling of the case p = 2 for the example with p ≠ 2 [failed, see Remark 3.6]; the exponent of [w] for (J) without (E), and the logarithm in Theorem 5 [open].

---

## 1. Tools

**1.0 Conventions.** Transposes: ∫(T_jf)g = ∫f T_j^t g; T_j^t has the kernel K_j(−x) and the multiplier m_j(−ξ), and ‖T_j^t‖_{L^{p′}(σ)} = ‖T_j‖_{L^p(w)}. The conditions (E), (ND), (J) hold for
𝒯^t if and only if they hold for 𝒯. Also ‖A_𝒮‖_{L^p(w)} = ‖A_𝒮‖_{L^{p′}(σ)} and [σ]_{A_{p′}} = [w]_{A_p}^{p′−1}. So every statement for (p, w, 𝒯) has a dual one for (p′, σ, 𝒯^t); "by duality" refers to this.
In the proofs of upper bounds 𝒮 is finite (monotone convergence). By Coifman–Fefferman T_j is bounded on L^p(w), w ∈ A_p; for f ∈ L^p(w) with compact support, T_jf(x) = ∫K_j(x−y)f(y)dy off supp f.

**1.1 Lemma 1 (thinning).** *Let 𝒮 be Λ-Carleson and finite and 0 < η < 1. Then 𝒮 is a union of m ≤ Λ/η + 1 families 𝒮′ such that for every R ∈ 𝒮′ the cubes R′ ∈ 𝒮′ with R′ ⊊ R cover at most η|R|.* (1.1)
Proof. Sort the cubes R by the number g(R) of cubes of 𝒮 that strictly contain R, modulo m, m ≥ Λ/η. If R′ ⊊ R are in one class then g(R′) ≥ g(R)+m, so each point of R′ lies in at least m cubes of 𝒮 that are strictly
contained in R. So the union of these R′ has measure at most m^{−1}Σ_{P∈𝒮,P⊂R}|P| ≤ η|R|. ∎

**1.2 Testing theorem** [Tre15, Theorem 2.1] with μ = σdx, ν = w dx, α_R = |R|^{−1} for R ∈ 𝒮:
‖A_𝒮‖_{L^p(w)} ≤ C_p(τ_1+τ_2), where (sup over Q ∈ 𝒟)
 τ_1(𝒮)^p = sup_Q σ(Q)^{−1}∫(Σ_{R∈𝒮,R⊂Q}⟨σ⟩_R1_R)^p w, τ_2(𝒮)^{p′} = sup_Q w(Q)^{−1}∫(Σ_{R∈𝒮,R⊂Q}⟨w⟩_R1_R)^{p′}σ.
τ_2 is the dual quantity of τ_1. If all cubes of 𝒮 have side ≤ 2^L, it is enough to take Q with ℓ(Q) ≤ 2^L (a larger Q is a disjoint union of such cubes, and the sums split accordingly).

**1.3 Packing constants.** m_σ(𝒮) = max(1, sup_Q σ(Q)^{−1}Σ_{R∈𝒮,R⊂Q}σ(R)), and m_w(𝒮) in the same way; again ℓ(Q) ≤ 2^L is enough. They do not increase if 𝒮 is made smaller.

**1.4 Principal cubes.** Let 𝒮 be finite and satisfy (1.1). Fix Q ∈ 𝒟, 𝒮_Q = {R ∈ 𝒮: R ⊂ Q}, a_R = ⟨σ⟩_R. Let ℱ ⊂ 𝒮_Q be the smallest family that contains the maximal cubes of 𝒮_Q and, with F, also the maximal
R ∈ 𝒮_Q with R ⊂ F, a_R > 2a_F. For R ∈ 𝒮_Q let π(R) be the smallest F ∈ ℱ with R ⊂ F. Then a_R ≤ 2a_{π(R)}, and F′ ⊊ F in ℱ implies a_{F′} > 2a_F. For i = 0, 1, … let
𝒮^i = {R ∈ 𝒮_Q: 2^{−i}a_{π(R)} < a_R ≤ 2^{1−i}a_{π(R)}}, and for R ∈ 𝒮^i let h(R) be the number of R′ ∈ 𝒮^i with π(R′) = π(R), R′ ⊋ R.

**Lemma 2.** (i) *Let 0 < δ ≤ 1, 𝒮′ ⊂ 𝒮^i and e(R) ⊂ R for R ∈ 𝒮′. Then for every x*
 Σ_{R∈𝒮′}a_R1_{e(R)}(x) ≤ C_δ sup{2^{δh(R)}a_R: R ∈ 𝒮′, x ∈ e(R)}.
(ii) *For 1 ≤ r < ∞ there are κ = κ(r) ∈ (0,1] (κ(1) = 1) and C = C(r) such that, if s ≥ 0 and 2^sη^κ ≤ ½,*
 ‖Σ_{R∈𝒮^i}2^{sh(R)}1_R‖_{L^r(σ)} ≤ C2^{−κi}m_σ(𝒮)σ(Q)^{1/r}.

Proof. (i) Let F_1 ⊋ F_2 ⊋ … be the cubes of ℱ that contain x, and N_j = #{R ∈ 𝒮′: x ∈ e(R), π(R) = F_j}. Let J be the largest j with N_j ≥ 1 and A_j = 2^{−i}a_{F_j}2^{δN_j}. If N_j ≥ 1, the smallest of the N_j nested
cubes, R_j, has h(R_j) ≥ N_j−1 and a_{R_j} > 2^{−i}a_{F_j}; so A_j ≤ 2·2^{δh(R_j)}a_{R_j}. The left side is at most 2Σ_{j≤J}2^{−i}a_{F_j}N_j. Let d = J−j ≥ 0; a_{F_j} ≤ 2^{−d}a_{F_J}. If N_j ≤ 2^{d/2}, then
2^{−i}a_{F_j}N_j ≤ 2^{−d/2}A_J. If N_j > 2^{d/2}, then N_j ≤ C_δ2^{δN_j/2} and 2^{−i}a_{F_j}N_j ≤ C_δ2^{−δN_j/2}A_j ≤ C_δ2^{−δ2^{d/2}/2}A_j. Both bounds are summable in d, so the left side is ≤ C_δ max{A_j: N_j ≥ 1}.
(ii) For F ∈ ℱ and h ≥ 0 let U_{F,h} be the union of the R ∈ 𝒮^i with π(R) = F, h(R) = h. These R are disjoint, and each R with h(R) = h+1 is strictly contained in one with h(R) = h. So |U_{F,h}| ≤ η^h|F| by (1.1), and
σ(U_{F,h}) = Σa_R|R| ≤ 2^{1−i}a_Fη^h|F| = 2^{1−i}η^hσ(F). For r = 1 sum over h and over F ∈ ℱ ⊂ 𝒮_Q. For r > 1 let g ≥ 0, ‖g‖_{L^{r′}(σ)} = 1, fix t ∈ (1,r′), κ = 1/t′. By Hölder
 Σ_FΣ_h2^{sh}∫_{U_{F,h}}gσ ≤ Σ_FΣ_h2^{sh}σ(U_{F,h})^{κ}(∫_Fg^tσ)^{1/t} ≤ CΣ_FΣ_h(2^sη^κ)^h2^{−κi}σ(F)(⟨g^t⟩_F^σ)^{1/t} ≤ C2^{−κi}Σ_{F∈ℱ}σ(F)inf_FG,
G = (M_σ(g^t))^{1/t}, M_σ the dyadic maximal function of the measure σ. Since {F: inf_FG > λ} is a subfamily of 𝒮_Q, its σ-masses add up to at most m_σσ({G > λ}∩Q); integrate in λ:
Σ_Fσ(F)inf_FG ≤ m_σ∫_QGσ ≤ m_σσ(Q)^{1/r}‖G‖_{L^{r′}(σ)} ≤ Cm_σσ(Q)^{1/r}, because r′/t > 1. ∎

**1.5 Lemma 3 (the known mixed bound).** *For every w ∈ A_p and Λ-Carleson 𝒮:* ‖A_𝒮‖_{L^p(w)} ≤ C(p,Λ)[w]_{A_p}^{1/p}(m_σ(𝒮)^{1/p}+m_w(𝒮)^{1/p′}).
Proof. By Lemma 1 assume (1.1) with η = ¼. By Lemma 2(i) with e(R) = R, δ = 1/p: (Σ_{R∈𝒮^i}a_R1_R)^p ≤ CΣ_{R∈𝒮^i}2^{h(R)}a_R^p1_R. Since a_R^pw(R) = ⟨σ⟩_R^{p−1}⟨w⟩_Rσ(R) ≤ [w]_{A_p}σ(R), Lemma 2(ii) with r = 1, s = 1 gives
∫(Σ_{R∈𝒮^i}a_R1_R)^pw ≤ C[w]_{A_p}2^{−i}m_σσ(Q). Take p-th roots and sum over i: τ_1 ≤ C([w]_{A_p}m_σ)^{1/p}. Dually τ_2 ≤ C([σ]_{A_{p′}}m_w)^{1/p′} = C[w]_{A_p}^{1/p}m_w^{1/p′}. Use 1.2. ∎

---

## 2. Upper bounds: proof of Theorem 1

**2.1 Lemma 4 (what one operator sees off the diagonal).** (i) *Let (E) hold. There are A ≥ 1, c > 0 (depending on 𝒯, n) such that for cubes q, q′ of side t with d = dist(q,q′) ≥ At there is j with*
|T_jf(x)| ≥ c(d+t)^{−n}∫f *for all x ∈ q and all 0 ≤ f ∈ L¹ supported in q′.*
(ii) *Let (ND) hold with u_0 = e_1. There are γ = 2^{−s_0}, c > 0 and indices j_+, j_− such that the following holds for every cube R of side ℓ and every cube q of the grid of γ^{−n} cubes of side γℓ in R. Let
q\* = q+(ℓ/2)e_1, j(q) = j_− if q lies in the left half of R (with respect to x_1), and q\* = q−(ℓ/2)e_1, j(q) = j_+ otherwise. Then q\* is again a cube of the grid, and |T_{j(q)}f(x)| ≥ cℓ^{−n}∫f for x ∈ q and 0 ≤ f ∈ L¹
supported in q\*.*
Proof. (i) Let x_0, y_0 be the centres of q, q′ and κ_0 = min_{|u|=1}max_j|Ω_j(u)| > 0. Choose j with |K_j(x_0−y_0)| ≥ κ_0|x_0−y_0|^{−n}. For x ∈ q, y ∈ q′ we have |K_j(x−y)−K_j(x_0−y_0)| ≤ Ct|x_0−y_0|^{−n−1} ≤ (κ_0/2)|x_0−y_0|^{−n}
if A is large. Integrate against f(y)dy. (ii) Here x−y = ∓(ℓ/2)e_1+O(γℓ), and |K_{j_∓}(∓(ℓ/2)e_1)| ≥ cℓ^{−n} for suitable j_−, j_+ by (ND); take γ small. ∎

**2.2 Lemma 5.** *If (E) or (ND) holds, then N_p(w) ≥ c.* Proof. By Lemma 4 there are two cubes q, q′ of equal size and j, j′ with |T_j1_{q′}| ≥ c on q, |T_{j′}1_q| ≥ c on q′. So c^pw(q) ≤ N^pw(q′) and c^pw(q′) ≤ N^pw(q). Multiply. ∎

**2.3 Rotation.** In the proof of (1a) we may assume u_0 = e_1. Let O be a rotation with Oe_1 = u_0. There are 3ⁿ dyadic lattices 𝒟^α such that every cube is contained in a cube of some 𝒟^α with side at most 6 times larger. The set
O^{−1}R, R ∈ 𝒮, lies in a cube of side √n ℓ(R), hence R ⊂ OR° with R° ∈ 𝒟^{α(R)}, ℓ(R°) ≤ 6√n ℓ(R). A set OP is obtained from at most C_n cubes R. So A_𝒮f ≤ C_nΣ_αA_{𝒮^α}f for f ≥ 0, where 𝒮^α = {OR°: α(R) = α} consists of
rotated cubes and is C_nΛ-Carleson in O𝒟^α. The change of variables x = Oy turns w into w∘O, whose A_p constant is at most C[w]_{A_p}, and 𝒯 into a family that satisfies (ND) with u_0 = e_1.

**2.4 Lemma 6 (packing, one operator).** *Let (ND) hold with u_0 = e_1, w ∈ A_p, N = N_p(w), 𝒮 finite and Λ-Carleson. Then m_w(𝒮) ≤ CN² for p ≥ 2, m_w(𝒮) ≤ CN^p for p ≤ 2, and m_w(𝒮) ≤ C[w]_{A_p} for all p. Dually
m_σ(𝒮) ≤ CN^{p′} for p ≥ 2, m_σ(𝒮) ≤ CN² for p ≤ 2, and m_σ(𝒮) ≤ C[w]_{A_p}^{1/(p−1)}. In particular m_w, m_σ ≤ CN².*
Proof. By Lemma 1 assume (1.1) with η = ½γⁿ. For R ∈ 𝒮 let E_R = R∖∪{R′ ∈ 𝒮: R′ ⊊ R}. The sets E_R are pairwise disjoint, and |q\*∩E_R| ≥ |q\*|−η|R| = ½|q\*| for every cube q\* of the grid of R. Fix Q.
*The bound N^p (all p).* By Lemma 4(ii) with f = 1_{q\*∩E_R}, |T_{j(q)}f| ≥ c on q, so w(q) ≤ CN^pw(q\*∩E_R). The map q → q\* permutes the grid. So w(R) ≤ CN^pw(E_R), and Σ_{R⊂Q}w(R) ≤ CN^pw(Q).
*The bound N² for p ≥ 2.* Let ε_{R,q} be independent signs and f_ε = Σ_{R∈𝒮,R⊂Q}Σ_qε_{R,q}1_{q\*∩E_R}. Then |f_ε| ≤ 1_Q. For x ∈ R ⊂ Q let q be the cube of the grid of R that contains x; then
|T_{j(q)}1_{q\*∩E_R}(x)| ≥ c. By Khinchine's inequality, for x ∈ Q,
 Σ_{j=j_±}𝔼|T_jf_ε(x)|^p ≥ cΣ_{j=j_±}(Σ_{R,q}|T_j1_{q\*∩E_R}(x)|²)^{p/2} ≥ c(#{R ∈ 𝒮: x ∈ R ⊂ Q})^{p/2}.
Integrate against w: ∫_Q(Σ_{R⊂Q}1_R)^{p/2}w ≤ CN^pw(Q). Since p/2 ≥ 1, Hölder's inequality gives Σ_{R⊂Q}w(R) ≤ CN²w(Q).
*The bound [w]_{A_p}.* |E_R| ≥ ½|R| and |E_R|^p ≤ w(E_R)σ(R)^{p−1}, so w(R) ≤ 2^pw(E_R)w(R)σ(R)^{p−1}|R|^{−p} ≤ 2^p[w]_{A_p}w(E_R). Sum over R.
The statements for σ are the dual ones; the last statement uses N ≥ c. ∎

**2.5 Proof of Theorem 1(a).** Let p ≥ 2; the case p ≤ 2 follows by duality, since [σ]_{A_{p′}}^{1/2} = [w]_{A_p}^{1/(2(p−1))}. By 2.3 assume u_0 = e_1. By Lemma 6, and since 1/p′ ≥ ½,
m_w^{1/p′} = m_w^{1/p′−1/2}m_w^{1/2} ≤ C[w]_{A_p}^{1/p′−1/2}N, so [w]_{A_p}^{1/p}m_w^{1/p′} ≤ C[w]_{A_p}^{1/2}N. Also [w]_{A_p}^{1/p}m_σ^{1/p} ≤ C[w]_{A_p}^{1/p}N^{p′/p} ≤ C[w]_{A_p}^{1/2}N, because p′/p = 1/(p−1) ≤ 1, N ≥ c and [w]_{A_p} ≥ 1.
Lemma 3 gives the claim. ∎

**2.6 Lemma 7 (the main inequality).** *Let (E) hold, w ∈ A_p, N = N_p(w), 𝒮 finite and Λ-Carleson. Then τ_1(𝒮) ≤ CN m_σ(𝒮)^{1/2}. Hence* ‖A_𝒮‖_{L^p(w)} ≤ CN(m_σ(𝒮)^{1/2}+m_w(𝒮)^{1/2}).
Proof. The second statement follows from the first one, its dual and 1.2. Let A be as in Lemma 4(i), γ = 2^{−s_1} with (4A+8)γ ≤ ¼, and θ = γⁿ/4.
*Step 1 (cubes that split).* We say that a cube R of side ℓ splits if two cubes q, q′ of its grid of side γℓ satisfy dist(q,q′) ≥ Aγℓ, σ(q′) ≥ θσ(R), w(q) ≥ θw(R). Suppose that R does not split. Let q_1, q_2 be cubes of the grid with the
largest value of σ and of w. As σ(q_1) ≥ γⁿσ(R) and w(q_2) ≥ γⁿw(R), we have dist(q_1,q_2) < Aγℓ; every q with dist(q,q_1) ≥ Aγℓ has w(q) < θw(R), and every q with dist(q,q_2) ≥ Aγℓ has
σ(q) < θσ(R). The cubes of the grid at distance < Aγℓ from q_1 or from q_2 lie in the cube concentric with q_1 of side (4A+8)γℓ ≤ ℓ/4. So there is a cube R_1 ⊂ R of side ℓ/4 that contains them all, and
w(R_1) ≥ (1−γ^{−n}θ)w(R) = ¾w(R), σ(R_1) ≥ ¾σ(R). Repeat this with R_1, and so on. After k steps the product ⟨w⟩⟨σ⟩^{p−1} has grown at least by
the factor (4ⁿ·¾)^{kp} ≥ 3^{kp}; since it is at most [w]_{A_p}, the process stops. So for every cube R there are k = k(R) ≥ 0, a cube R^♯ ⊂ R that splits, with ℓ(R^♯) = 4^{−k}ℓ(R), and cubes q(R), q′(R) of the grid of R^♯ such that
 w(q(R)) ≥ θ(¾)^kw(R), σ(q′(R)) ≥ θσ(R^♯), ⟨σ⟩_{R^♯} ≥ 3^k⟨σ⟩_R,
and by Lemma 4(i) an index j(R) with
 |T_{j(R)}(σ1_{q′(R)})| ≥ c⟨σ⟩_{R^♯} ≥ c3^k⟨σ⟩_R on q(R). (2.1)
*Step 2 (from R to q(R)).* By Lemma 1 assume (1.1) with η so small that η^κ ≤ ¼, where κ = κ(max(1,p/2)) is from Lemma 2(ii). Fix Q ∈ 𝒟 and use the notation of 1.4. For i, k ≥ 0 and j ≤ M let 𝒮^{i,k,j} be the set of all R ∈ 𝒮^i with k(R) = k,
j(R) = j, and X = Σ_{R∈𝒮^{i,k,j}}a_R1_R, X′ = Σ_{R∈𝒮^{i,k,j}}a_R1_{q(R)}. For g ≥ 0
 ∫Xgw = Σa_Rw(R)⟨g⟩_R^w ≤ θ^{−1}(4/3)^kΣa_Rw(q(R))⟨g⟩_R^w ≤ θ^{−1}(4/3)^k∫X′(M_wg)w,
M_w the dyadic maximal function of the measure w, which is bounded on L^{p′}(w) with a constant that depends only on p. So ‖X‖_{L^p(w)} ≤ C(4/3)^k‖X′‖_{L^p(w)}.
*Step 3 (random signs).* By Lemma 2(i) with δ = ½ and by (2.1),
 X′ ≤ C sup_R2^{h(R)/2}a_R1_{q(R)} ≤ C3^{−k}(Σ_{R∈𝒮^{i,k,j}}2^{h(R)}|T_j(σ1_{q′(R)})|²)^{1/2}.
By Khinchine's inequality, the definition of N and σ^pw = σ, and again by Khinchine's inequality,
 ‖X′‖^p_{L^p(w)} ≤ C3^{−kp}𝔼∫|T_j(σΣ_Rε_R2^{h(R)/2}1_{q′(R)})|^pw ≤ C3^{−kp}N^p𝔼∫|Σ_Rε_R2^{h(R)/2}1_{q′(R)}|^pσ ≤ C3^{−kp}N^p∫(Σ_{R∈𝒮^i}2^{h(R)}1_R)^{p/2}σ.
*Step 4 (the side of σ).* Let Y = Σ_{R∈𝒮^i}2^{h(R)}1_R, a function that vanishes outside Q. For p ≤ 2, ∫Y^{p/2}σ ≤ σ(Q)^{1−p/2}(∫Yσ)^{p/2}, and Lemma 2(ii) with r = 1, s = 1 (2η ≤ ½) gives ∫Yσ ≤ C2^{−i}m_σσ(Q). For p > 2 use
Lemma 2(ii) with r = p/2, s = 1 (2η^κ ≤ ½). In both cases (∫Y^{p/2}σ)^{1/p} ≤ C2^{−κi/2}m_σ^{1/2}σ(Q)^{1/p}. Together, ‖X‖_{L^p(w)} ≤ C(4/9)^k2^{−κi/2}N m_σ^{1/2}σ(Q)^{1/p}. Sum over j, k, i. ∎

**2.7 Proof of Theorem 1(b).** (E) implies (ND) with u_0 = e_1. By Lemmas 6 and 7, ‖A_𝒮‖_{L^p(w)} ≤ CN(CN²)^{1/2}·2. ∎

**2.8 Lemma 8 (here (J) is used).** *Let (J) hold, w ∈ A_p, N = N_p(w), and let 𝒮 be a finite Λ-Carleson family in a dyadic lattice 𝒟. Then for every W ∈ 𝒟*
 Σ_{P∈𝒮,P⊂W}w(P) ≤ CΛ(1+N)w(2W).
Proof. Let ℓ = ℓ(W). Take φ ∈ C_c^∞(ℝⁿ), 0 ≤ φ ≤ 1, φ = 1 on W, φ = 0 off 2W, |∇φ| ≤ C/ℓ, and ψ ≥ 0 smooth, supported in W, with ∫ψ = 1, ψ ≤ Cℓ^{−n}. For s > 0 let f = φ min(w,s) and g = f−(∫f)ψ. Then g is bounded with compact
support and ∫g = 0; so g ∈ H¹(ℝⁿ). The family 𝒯^t satisfies (J). By Uchiyama's theorem [Uch82, Corollary 2] (for n = 1: by the classical characterization of H¹(ℝ) by the Hilbert transform)
 ‖g‖_{H¹} ≤ C(‖g‖_1+Σ_j‖T_j^tg‖_1). (2.2)
We estimate the right side by C(1+N)w(2W). First ‖g‖_1 ≤ 2∫f ≤ 2w(2W). Let x ∉ 4W. Since ∫g = 0, |T_j^tg(x)| ≤ Cℓ|x−c_W|^{−n−1}‖g‖_1, and the integral of this over the complement of 4W is ≤ C‖g‖_1. Next,
(∫f)∫_{4W}|T_j^tψ| ≤ w(2W)|4W|^{1/2}‖T_j^tψ‖_2 ≤ Cw(2W). For f and x ∈ 4W∖2W we use absolute values:
 ∫_{4W∖2W}|T_j^tf| ≤ C∫_{2W}f(y)∫_{4W∖2W}|x−y|^{−n}dx dy ≤ C∫_{2W}min(w,s)φ(y)(1+log(4ℓ/d(y)))dy ≤ Cw(2W), d(y) = dist(y,ℝⁿ∖2W),
because φ(y) ≤ Cd(y)/ℓ. Finally f^{p′}σ ≤ w^{p′}w^{1−p′}1_{2W} = w1_{2W} and σ^{1/p′}w^{1/p} = 1, so by Hölder's inequality
 ∫_{2W}|T_j^tf| ≤ ‖T_j^tf‖_{L^{p′}(σ)}w(2W)^{1/p} ≤ N‖f‖_{L^{p′}(σ)}w(2W)^{1/p} ≤ Nw(2W).
So ‖g‖_{H¹} ≤ C(1+N)w(2W). Let Φ ∈ C_c^∞(ℝⁿ), Φ ≥ 0, Φ ≥ 1 on [−1,1]ⁿ, Φ_r = r^{−n}Φ(·/r). If x ∈ P ⊂ W, P ∈ 𝒟, r = ℓ(P), then ⟨f⟩_P ≤ f∗Φ_r(x) ≤ |g∗Φ_r(x)|+Cℓ^{−n}w(2W). By the maximal characterization of H¹,
f^∗(x) := sup{⟨f⟩_P: x ∈ P ⊂ W, P ∈ 𝒟} satisfies ∫_Wf^∗ ≤ C‖g‖_{H¹}+Cw(2W) ≤ C(1+N)w(2W). By the Carleson condition
Σ_{P∈𝒮,P⊂W}∫_Pf = ∫_0^∞Σ{|P|: P ∈ 𝒮, P ⊂ W, ⟨f⟩_P > λ}dλ ≤ Λ∫_0^∞|{x ∈ W: f^∗(x) > λ}|dλ = Λ∫_Wf^∗. On W we have f = min(w,s); let s → ∞. ∎

**2.9 Lemma 9 (good cubes).** *There are integers r_0, i_0 depending on n such that for every finite Λ-Carleson family 𝒮 ⊂ 𝒟 there are a dyadic lattice 𝒟′, a number L and a finite C_nΛ-Carleson family 𝒮′ ⊂ 𝒟′ of cubes of side ≤ 2^L with
‖A_𝒮‖_{L^p(w)} ≤ C_n‖A_{𝒮′}‖_{L^p(w)}, and with the property*
 P ∈ 𝒮′, Q ∈ 𝒟′, P ⊂ Q, ℓ(P) ≤ 2^{−i_0}ℓ(Q), ℓ(Q) ≤ 2^L ⟹ 3P ⊂ Q̄. (2.3)
Proof. (The random lattices of Nazarov, Treil and Volberg.) We may assume that the sides of the cubes of 𝒟 are the powers of 2. Let r_0 satisfy 11n2^{−r_0/2} ≤ ½ and let 2^{L−r_0} be larger than the sides of all cubes of 𝒮. Let τ be uniformly
distributed in [0,2^L)ⁿ and 𝒟^τ = 𝒟+τ. Call R ∈ 𝒮 good if for every integer k ≥ r_0 with 2^kℓ(R) ≤ 2^L the cube R lies in a cube Q ∈ 𝒟^τ of side 2^kℓ(R) with dist_∞(R,ℝⁿ∖Q) ≥ 2^{k/2}ℓ(R). In each coordinate the position of R relative to the grid of side
2^kℓ(R) is uniformly distributed. So the condition fails for a given k with probability at most n(2·2^{k/2}+1)2^{−k} ≤ 3n2^{−k/2}, and R is good with probability ≥ 1−Σ_{k≥r_0}3n2^{−k/2} ≥ ½. For good R let R^τ ∈ 𝒟^τ be the cube of side
2^{r_0}ℓ(R) that contains R, and 𝒮^τ = {R^τ: R ∈ 𝒮 good}. For f, g ≥ 0
 ∫(A_𝒮f)g = Σ_R|R|^{−1}∫_Rf∫_Rg ≤ 2𝔼Σ_{R good}|R|^{−1}∫_Rf∫_Rg ≤ C_n𝔼Σ_{R good}|R^τ|^{−1}∫_{R^τ}f∫_{R^τ}g ≤ C_n𝔼∫(A_{𝒮^τ}f)g,
because a cube is R^τ for at most 2^{nr_0} cubes R. So ‖A_𝒮‖_{L^p(w)} ≤ C_nsup_τ‖A_{𝒮^τ}‖_{L^p(w)}; choose τ for which the norm is at least half of the supremum, and 𝒟′ = 𝒟^τ, 𝒮′ = 𝒮^τ. A cube Q ∈ 𝒟^τ is covered by 2ⁿ cubes of 𝒟 with
the same side, and R^τ ⊂ Q implies R ⊂ Q; so 𝒮^τ is C_nΛ-Carleson. Finally let P = R^τ ⊂ Q ∈ 𝒟^τ, ℓ(Q) = 2^iℓ(P) ≤ 2^L. As R is good (k = i+r_0), dist_∞(P,ℝⁿ∖Q) ≥ 2^{(i+r_0)/2}ℓ(R)−2^{r_0}ℓ(R) ≥ 2^{r_0}ℓ(R) = ℓ(P) if i ≥ r_0+2 =: i_0. This is (2.3). ∎

**2.10 Lemma 10.** *Let (J) hold and N_p(w) ≥ c. For the family 𝒮′ of Lemma 9, m_w(𝒮′) ≤ CN_p(w) and m_σ(𝒮′) ≤ CN_p(w).*
Proof. Let Q ∈ 𝒟′, ℓ(Q) ≤ 2^L. At most C_n cubes P ∈ 𝒮′, P ⊂ Q, have ℓ(P) > 2^{−i_0}ℓ(Q); together they contribute at most C_nw(Q). All other P satisfy 3P ⊂ Q̄. Let 𝒲 be the set of the maximal W ∈ 𝒟′ with W ⊂ Q, 3W ⊂ Q̄. Each of these P lies
in some W ∈ 𝒲, and Lemma 8 gives Σ_Pw(P) ≤ C(1+N)Σ_{W∈𝒲}w(2W). If W ∈ 𝒲, its parent Ŵ ⊂ Q does not satisfy 3Ŵ ⊂ Q̄; so ℓ(W) ≤ dist_∞(W,ℝⁿ∖Q) ≤ 3ℓ(W), and ½ℓ(W) ≤ dist_∞(x,ℝⁿ∖Q) ≤ 5ℓ(W) for x ∈ 2W. Hence each x lies in at most C_n of the
cubes 2W ⊂ Q̄, and Σ_Ww(2W) ≤ C_nw(Q). Since N ≥ c, m_w(𝒮′) ≤ CN. The statement for σ is the dual one. ∎

**2.11 Proof of Theorem 1(c).** Let N = N_p(w); N ≥ c by Lemma 5. Replace 𝒮 by the family 𝒮′ of Lemma 9. By Lemmas 7 and 10, ‖A_{𝒮′}‖_{L^p(w)} ≤ CN·N^{1/2}. This is the first inequality. For the second one let p ≥ 2. By Lemmas 3 and 10,
‖A_{𝒮′}‖ ≤ C[w]_{A_p}^{1/p}(N^{1/p}+N^{1/p′}) ≤ C[w]_{A_p}^{1/p}N^{1/p′}. So B := ‖A_𝒮‖/N ≤ C min(N^{1/2}, [w]_{A_p}^{1/p}N^{−1/p}) and
 B ≤ C(N^{1/2})^{2/(p+2)}([w]_{A_p}^{1/p}N^{−1/p})^{p/(p+2)} = C[w]_{A_p}^{1/(p+2)}.
For p ≤ 2 apply this to (p′, σ, 𝒯^t): B ≤ C[σ]_{A_{p′}}^{1/(p′+2)} = C[w]_{A_p}^{(p′−1)/(p′+2)}, and (p′−1)/(p′+2) = 1/(3p−2). ∎

**2.12 Proof of Corollary 3, first part.** Let ψ_j(ξ) = m_j(ξ)−m_j(−ξ), a continuous odd function on S^{n−1}. (J) fails if and only if (ψ_1,…,ψ_M) has a zero. If all K_j are real, then m_j(−ξ) is the complex conjugate of m_j(ξ), so ψ_j ∈ iℝ, and by the
Borsuk–Ulam theorem an odd continuous map S^{n−1} → ℝ^M has a zero if M ≤ n−1. This is (d) and, with M = 1, the first part of (b). A single complex operator gives an odd map S^{n−1} → ℂ = ℝ², which has a zero if n ≥ 3. A real kernel K with
Ω odd or even, Ω ≢ 0, satisfies (ND), so (1a), (2a) apply to R_1. The family of all Riesz transforms has Ω_j(u) = c_nu_j and m_j(ξ) = −iξ_j/|ξ|, so it satisfies (E) and (J). For n = 1, 𝒯 consists of multiples of H, Ω = (c,−c), m = −ic′ sgn; (E) and (J) hold. ∎

---

## 3. Examples: proof of Theorem 2

**3.1 Weights of one variable.** For a weight v on ℝ let B_p(v) be the best constant in
 ‖(Σ_{i∈ℤ}(β_{2^i}h_i)²)^{1/2}‖_{L^p(v)} ≤ B‖(Σ_ih_i²)^{1/2}‖_{L^p(v)}, h_i ≥ 0, β_rh(t) = r^{−1}∫_{|s−t|≤r}h(s)ds. (3.1)

**Lemma 11.** *Let e be a unit vector, v ∈ A_p(ℝ), w(x) = v(x·e), and let T = p.v. K∗ be an operator of the type considered here, with multiplier m. Then*
 ‖T‖_{L^p(w)} ≤ C(1+|m(e)−m(−e)|·‖H‖_{L^p(v)}+B_p(v)), C = C(K,p,n).
Proof. For n = 1, T is a multiple of H and |m(1)−m(−1)| is a multiple of the modulus of the factor. Let n ≥ 2. Rotate so that e = e_1, x = (t,x′), ξ = (τ,ξ′); w = v(t). Let χ ∈ C_c^∞(ℝ^{n−1}∖0) with Σ_iχ(2^{−i}ξ′) = 1 for ξ′ ≠ 0, χ̃ ∈ C_c^∞(ℝ^{n−1}∖0),
χ̃ = 1 on supp χ, and let P_i, P̃_i be the operators in the variable x′ with the multipliers χ(2^{−i}ξ′), χ̃(2^{−i}ξ′). For each fixed t the Littlewood–Paley inequalities hold in L^p(ℝ^{n−1}); we integrate them against v(t)dt:
 ‖Σ_iP̃_ig_i‖_{L^p(w)} ≤ C‖(Σ_i|g_i|²)^{1/2}‖_{L^p(w)}, ‖(Σ_i|P̃_if|²)^{1/2}‖_{L^p(w)} ≤ C‖f‖_{L^p(w)}. (3.2)
Finite sums of products f_1(t)f_2(x′), f_1 ∈ C_c^∞(ℝ), f̂_2 ∈ C_c^∞(ℝ^{n−1}∖0), are dense in L^p(w). For such f put f_i = P̃_if. Then Tf = Σ_iP̃_i(TP_if_i), a finite sum. So by (3.2) it is enough to show
 ‖(Σ_i|TP_if_i|²)^{1/2}‖_{L^p(w)} ≤ C(1+|m(e_1)−m(−e_1)|‖H‖_{L^p(v)}+B_p(v))‖f‖_{L^p(w)}. (3.3)
By homogeneity TP_i has the multiplier M(2^{−i}τ,2^{−i}ξ′), M(τ,ξ′) = m(τ,ξ′)χ(ξ′). Fix an even φ ∈ C_c^∞(ℝ), φ = 1 near 0, and let b = ½(m(e_1)+m(−e_1)), c = ½(m(e_1)−m(−e_1)). Write
 M(τ,ξ′) = bχ(ξ′)+c sgn(τ)(1−φ(τ))χ(ξ′)+G(τ,ξ′).
*The part G.* G is smooth and vanishes for ξ′ ∉ supp χ. For large |τ|, m(τ,ξ′)−m(±e_1) = m(±1,ξ′/|τ|)−m(±1,0) is a smooth function of ξ′/|τ| that vanishes at 0. So |∂_τ^a∂_{ξ′}^αG| ≤ C(1+|τ|)^{−1−a}. Integration by parts gives for the kernel g of G
 |g(t,x′)| ≤ C(1+|x′|)^{−n}Φ(t), Φ(t) = (1+log⁺(1/|t|))(1+|t|)^{−2}
(for |t| ≤ 1 integrate by parts only over |τ| > 1/|t|).
*The part with sgn.* The kernel of sgn(τ)(1−φ(τ)) is k(t) = c_0χ_1(t)/t+k_1(t), where χ_1 ∈ C_c^∞(ℝ), χ_1 = 1 near 0, and |k_1(t)| ≤ C(1+|t|)^{−2}: indeed k(t)−c_0/t is smooth, and k(t) = O(t^{−2}) at infinity because the derivatives of
sgn(τ)(1−φ(τ)) belong to C_c^∞. With χ_1(s) = ∫ρ(θ)e^{iθs}dθ, ρ ∈ 𝒮(ℝ), the convolution with χ_1(2^it)/t is an average of modulated Hilbert transforms:
 H_ih(t) := p.v.∫χ_1(2^i(t−s))(t−s)^{−1}h(s)ds = ∫ρ(θ)e^{iθ2^it}H(e^{−iθ2^i·}h)(t)dθ.
A bounded linear operator on L^p(v) extends to ℓ²-valued functions with the same norm (Marcinkiewicz–Zygmund). So ‖(Σ_i|H_ih_i|²)^{1/2}‖_{L^p(v)} ≤ ‖ρ‖_1‖H‖_{L^p(v)}‖(Σ_i|h_i|²)^{1/2}‖_{L^p(v)}.
*Averages.* As Φ(t) ≤ CΣ_{l∈ℤ}2^{−|l|/2}2^{−l}1_{|t|≤2^l}, the parts of TP_if_i that come from g and k_1 are at most
 CΣ_{l∈ℤ}2^{−|l|/2}β_{2^{l−i}}[(M′f_i)(·,x′)](t), M′ the maximal function in x′ (applied for fixed t).
By (3.1) for fixed x′ and l, the ℓ²-norm in i of this is bounded in L^p(w) by CB_p(v)‖(Σ_i|M′f_i|²)^{1/2}‖_{L^p(w)}. The first two parts are bounded with |f_i| ≤ CM′f_i in the same way: P_if_i contributes C, the part with H_i contributes C|c|‖H‖_{L^p(v)}.
Finally ‖(Σ_i|M′f_i|²)^{1/2}‖_{L^p(w)} ≤ C‖(Σ_i|f_i|²)^{1/2}‖_{L^p(w)} ≤ C‖f‖_{L^p(w)} by the Fefferman–Stein inequality in ℝ^{n−1} and (3.2). This is (3.3). ∎

**3.2 Averages.** *For v ∈ A_p(ℝ), B_p(v) ≤ C_p[v]_{A_p}^{θ_p}, θ_p = ½max(1,1/(p−1)).* (3.4)
Proof. Let p = 2. For an interval I of length r, β_rh ≤ r^{−1}∫_{3I}h on I. So ∫_I(β_rh)²v ≤ r^{−2}v(3I)v^{−1}(3I)∫_{3I}h²v ≤ 9[v]_{A_2}∫_{3I}h²v. Sum over a partition into such I, and then over the scales:
∫Σ_i(β_{2^i}h_i)²v ≤ 27[v]_{A_2}∫Σ_ih_i²v. The sharp extrapolation theorem for pairs of functions ([DGPP05, Theorem 1], [Duo11, Theorem 3.1]), applied to the pairs ((Σ(β_{2^i}h_i)²)^{1/2},(Σh_i²)^{1/2}) with p_0 = 2 and the
function [v]_{A_2}^{1/2}, gives (3.4). ∎

**3.3 Proof of Theorem 2(a).** Let m_j(e) = m_j(−e) for all j, |e| = 1. (So n ≥ 2: for n = 1, m_j(1)−m_j(−1) ≠ 0 for some j.)
*p ≥ 2.* Let 0 < ε < ½, v_ε(t) = |t|^{−1+ε}. If I is an interval with dist(0,I) ≥ |I|, v_ε is comparable to a constant on I; otherwise ⟨v_ε⟩_I ≤ Cε^{−1}|I|^{−1+ε} and ⟨v_ε^{1−p′}⟩_I^{p−1} ≤ C|I|^{1−ε}. So [v_ε]_{A_p} ≤ C/ε. Let 𝒟 be a dyadic lattice,
Q_0 ∈ 𝒟 with ℓ(Q_0) = 1 and centre x_0, and w_ε(x) = v_ε((x−x_0)·e). Then [w_ε]_{A_p} ≤ C/ε (project the cube to the line ℝe), and by Lemma 11 (translations do not matter) and (3.4)
 N_p(w_ε) ≤ C(1+B_p(v_ε)) ≤ Cε^{−1/2}.
Let 𝒮 be the family of all cubes R ∈ 𝒟, R ⊂ Q_0, with dist(R,Π) ≤ ℓ(R), Π = {x: (x−x_0)·e = 0}. A cube of side s contains at most C_n(s/r)^{n−1} cubes of 𝒮 of side r; so 𝒮 is C_n-Carleson. If x ∈ Q_0 and d(x) = |(x−x_0)·e| ∈ (0,1), then all cubes R ∈ 𝒟 with
x ∈ R ⊂ Q_0, ℓ(R) ≥ d(x), belong to 𝒮. So A_𝒮1_{Q_0}(x) ≥ log₂(1/d(x)), and
 ∫(A_𝒮1_{Q_0})^pw_ε ≥ c∫_0^{1/4}(log(1/t))^pt^{−1+ε}dt ≥ cε^{−p−1}, ∫1_{Q_0}^pw_ε ≤ C∫_0^{n}t^{−1+ε}dt ≤ Cε^{−1}.
So ‖A_𝒮‖_{L^p(w_ε)} ≥ c/ε. (Finite subfamilies suffice.) Hence ‖A_𝒮‖ ≥ cε^{−1/2}N_p(w_ε) ≥ c[w_ε]_{A_p}^{1/2}N_p(w_ε) and ‖A_𝒮‖ ≥ cN_p(w_ε)². Moreover [w_ε]_{A_p} ≥ c/ε (cube Q_0).
*p < 2.* Then p′ > 2, and 𝒯^t violates (J) at the same e. Take w_ε as above for the exponent p′ and w = w_ε^{1−p}, the dual weight. Then ‖A_𝒮‖_{L^p(w)} = ‖A_𝒮‖_{L^{p′}(w_ε)} ≥ c/ε, N_p(w) ≤ Cε^{−1/2}, and
[w]_{A_p} = [w_ε]_{A_{p′}}^{p−1} ≤ Cε^{−(p−1)}; so ‖A_𝒮‖ ≥ c[w]_{A_p}^{1/(2(p−1))}N_p(w) and ‖A_𝒮‖ ≥ cN_p(w)². ∎

**3.4 The example for Theorem 2(b).** Let 1 < q ≤ 2, q′ = q/(q−1).

**Proposition 12.** *There is C = C(q) such that for every integer N ≥ 1 there are a weight u on ℝ, bounded and bounded away from 0, and an 8/7-Carleson family 𝒮 of dyadic subintervals of [0,1) with*
(i) [u]_{A_q} ≤ CN^{3q/2−1}; (ii) ‖H‖_{L^q(u)} ≤ CN; (iii) B_q(u) ≤ CN; (iv) ‖A_𝒮f_0‖_{L^q(u)} ≥ C^{−1}N^{3/2}‖f_0‖_{L^q(u)} > 0 *for some f_0 ≥ 0 supported in [0,1).*

*Proof of Theorem 2(b) from Proposition 12.* Let first p = q ≤ 2. Put w(x) = u(x_1) on ℝⁿ. Then [w]_{A_q} ≤ C[u]_{A_q} ≤ CN^{3q/2−1} = CN^{1/(2λ_q)}, and N_q(w) ≤ CN by Lemma 11. Let 𝒮_n be the family of all cubes I×Q′, I ∈ 𝒮, Q′ ⊂ [0,1)^{n−1} dyadic with side |I|
(𝒮_1 = 𝒮); it is 8/7-Carleson. For f(x) = f_0(x_1)1_{[0,1)^{n−1}}(x′) we have A_{𝒮_n}f(x) = (A_𝒮f_0)(x_1)1_{[0,1)^{n−1}}(x′). So ‖A_{𝒮_n}‖_{L^q(w)} ≥ cN^{3/2}, which is ≥ cN_q(w)^{3/2} and ≥ cN^{1/2}N_q(w) ≥ c[w]_{A_q}^{λ_q}N_q(w).
For p > 2 let q = p′, take this weight for the family 𝒯^t, and let w̃ = w^{1−q′} be its dual weight. Then the norms on L^p(w̃) are those of the transposed operators on L^q(w), and [w̃]_{A_p} = [w]_{A_q}^{p−1} ≤ CN^{(3q/2−1)(p−1)} = CN^{(p+2)/2}. So
‖A_{𝒮_n}‖_{L^p(w̃)} ≥ cN^{1/2}N_p(w̃) ≥ c[w̃]_{A_p}^{1/(p+2)}N_p(w̃), and ≥ cN_p(w̃)^{3/2}. The characteristics are unbounded as N → ∞, because by (1a) for the family of all Riesz transforms (or H), whose norms are ≤ CN too,
cN^{3/2} ≤ ‖A_{𝒮_n}‖ ≤ C[·]^{θ}N. ∎

**3.5 Construction.** C, c > 0 now depend only on q. For A = [a,a+ℓ) let A^− = [a+ℓ/4, a+5ℓ/16), A^+ = [a+3ℓ/4, a+13ℓ/16) ("children"). 𝒞_0 = {[0,1)}, 𝒞_{k+1} = {I^±: I ∈ 𝒞_k}; |I| = 16^{−k} for I ∈ 𝒞_k. "Tree interval" means an element of 𝒞_0∪…∪𝒞_N.
𝒮 = 𝒞_0∪…∪𝒞_{N−1} consists of dyadic intervals and is 8/7-Carleson, since Σ_{m≥0}2^m16^{−m} = 8/7. Let γ be the measure with density 8^N on ∪𝒞_N; γ(I) = 2^{−k} for I ∈ 𝒞_k. For I ∈ 𝒞_k, k < N, let Z_I = I∖(I^−∪I^+).
*The zeros.* Let G_I be the gap between I^− and I^+; |G_I| = 7|I|/16. On G_I, Hγ(x) = ∫(x−y)^{−1}dγ(y) (we omit constants in H) is strictly decreasing. For x ∈ G_I at distance s|I| from I^−, the part of γ in I^± contributes at least
½8^k[(1/16+s)^{−1}−(7/16−s)^{−1}]; the rest of γ lies at distance ≥ 7·16^{−j}/16 from I in the other child of the ancestor in 𝒞_j, j < k, and contributes at most Σ_{j<k}2^{−j−1}16^{j}·16/7 ≤ 8^k·8/49. So Hγ > 0 for s ≤ 0.17, and, by symmetry,
Hγ < 0 at distance ≤ 0.17|I| from I^+. Hence Hγ has exactly one zero ζ_I in G_I, and its distance to I^± is ≥ |I|/8. Put r_I(x) = |x−ζ_I|/|I|,
 η = N^{−1/2}/16, κ = N^{3q/2−1}, b = 2−q ∈ [0,1), β = b/(q−1), J_I = {x: r_I(x) ≤ η/2}, J = ∪_IJ_I.
J_I ⊂ G_I has length η|I|, distance ≥ |I|/16 from I^± and ≥ |I|/4 from ℝ∖I. More generally, dist(J_I,ℝ∖I′) ≥ |I′|/8 for every tree interval I′ ⊃ I. (3.5)
*The weights.* Let σ° = 8^N on ∪𝒞_N; σ° = (8^k/N)max(r_I,η/2)^β on Z_I, I ∈ 𝒞_k, k < N; σ° = 1/N off [0,1); u° = (σ°)^{1−q}. Let u = u° off J, u = (κ/η)8^{k(1−q)} on J_I, I ∈ 𝒞_k, k < N, and σ = u^{1−q′} = u^{−1/(q−1)}. On J_I
 u/u° = (κ/η)(η/2)^bN^{1−q} =: Θ, Θ = c_qκη^{1−q}N^{1−q} = c_q′N^{q−1/2}, (3.6)
the same number for all I. So u° ≤ Cu and σ ≤ Cσ°. We shall use, for I ∈ 𝒞_k:
 u(J_I) = κ2^{−k}8^{−kq} (k < N), u(J∩I) ≤ Cκ2^{−k}8^{−kq}, σ°(I) ≤ C2^{−k}, u°(I) ≤ CN^{q−1}8^{k(1−q)}16^{−k}. (3.7)
(For the last two sum over the generations in I: σ°(Z_{I′}) ≤ 2^{−k′}/N for I′ ∈ 𝒞_{k′}, and ∫_{Z_{I′}}max(r,η/2)^{−b} ≤ C|I′| because b < 1.) Finally
 |Hγ| ≤ C8^kη on J_I, (3.8)
since |(Hγ)′| ≤ ∫(x−y)^{−2}dγ ≤ CΣ_{j≤k}2^{−j}16^{2j} ≤ C8^k16^k on J_I and Hγ(ζ_I) = 0.

*Proof of (iv).* f_0 = σ1_{[0,1)}, ∫f_0^qu = σ([0,1)) ≤ C. For I ∈ 𝒞_k, k < N, ⟨f_0⟩_I ≥ ⟨γ⟩_I = 8^k. So A_𝒮f_0 ≥ 8^k on J_I and ∫(A_𝒮f_0)^qu ≥ Σ_{k<N}2^k8^{kq}κ2^{−k}8^{−kq} = κN = N^{3q/2}. ∎

*Proof of (i).* For an interval L put P°(L) = ⟨u°⟩_L⟨σ°⟩_L^{q−1}. If s_1 ≤ σ° ≤ s_2 on L, then P°(L) ≤ (s_2/s_1)^{q−1}.
**Claim 1:** [u°]_{A_q} ≤ CN^{q−1}. If |L| ≥ 1/100, then ⟨u°⟩_L ≤ CN^{q−1} and ⟨σ°⟩_L ≤ C by (3.7) for I = [0,1). If |L| < 1/100 and L ⊄ [0,1), then σ° is between c/N and 1/N on L. Let |L| < 1/100, L ⊂ [0,1), and let A ∈ 𝒞_a be the smallest tree interval that
contains L. If a = N, P°(L) = 1. If L ⊂ Z_A, then u° is on L a multiple of max(r_A,η/2)^{−b}, and max(|t|,η/2)^{−b} is an A_1 weight on ℝ with a constant that depends only on b; so P°(L) ≤ C. Otherwise L meets a child A′ of A and is not contained in it.
If |L| ≥ |A|/100, (3.7) gives P°(L) ≤ CN^{q−1}8^{a(1−q)}8^{a(q−1)} = CN^{q−1}. If |L| < |A|/100, then L lies within |A|/100 < 3|A′|/16 of an endpoint of A′. So L∩A′ ⊂ Z_{A′} if a+1 < N, r_{A′} ≥ c on L∩A′ and r_A ≥ c on L∖A′; hence σ° lies between
c8^a/N and C8^a/N on L if a+1 < N, and between c8^a/N and 8^{a+1} if a+1 = N. So P°(L) ≤ CN^{q−1}.
**Claim 2:** [u]_{A_q} ≤ Cκ. As u ≤ u°+u1_J, σ ≤ Cσ° and N^{q−1} ≤ κ, it is enough to bound P^J(L) = ⟨u1_J⟩_L⟨σ⟩_L^{q−1} for L∩J ≠ ∅. If |L| ≥ 1/100, then P^J(L) ≤ C u(J) ≤ Cκ by (3.7). Let |L| < 1/100; then L ⊂ [0,1), because J ⊂ [5/16,3/4]. Let A ∈ 𝒞_a be
the smallest tree interval with L ⊂ A. If L ⊂ J_A, then P^J(L) = 1. If L ⊂ Z_A and L ⊄ J_A, let ϱ = |L|/|A|. Then ⟨u1_J⟩_L ≤ (κ/η)8^{a(1−q)}min(1,η/ϱ) = κ8^{a(1−q)}/max(η,ϱ), and σ ≤ Cσ° ≤ C(8^a/N)max(η,ϱ)^β on L. So
P^J(L) ≤ CκN^{1−q}max(η,ϱ)^{b−1} ≤ CκN^{1−q}η^{1−q} = CκN^{(1−q)/2} ≤ Cκ. In the remaining case L meets a child of A and is not contained in it, and L meets J_A or some J_I with I contained in a child A′ of A. By (3.5) and the choice of J_A, |L| ≥ c|A|, and (3.7) gives
P^J(L) ≤ C|A|^{−1}u(J∩A)(|A|^{−1}σ°(A))^{q−1} ≤ Cκ8^{a(1−q)}8^{a(q−1)} = Cκ. ∎

*Proof of (ii).* For A ∈ 𝒞_a and a function ν ≥ 0 on tree intervals put ν^∗_A = ν_A+Σ_{i≥1}32^{−i}Σ_{A′⊂A,A′∈𝒞_{a+i}}ν_{A′} (A′ runs over the at most 2^i tree intervals of 𝒞_{a+i} in A). For I ∈ 𝒞_k let I_j ∈ 𝒞_j, j ≤ k, be its ancestors, I_k = I. Then
 Σ_{k<N}Σ_{I∈𝒞_k}∫_{J_I}(Σ_{j≤k}8^jν^∗_{I_j})^qu ≤ CκΣ_Aγ(A)ν_A^q, sum over all tree intervals. (3.9)
Indeed u(J_I) = κγ(I)8^{−kq}. By Jensen's inequality (Σ_{j≤k}8^{−(k−j)}ν^∗_{I_j})^q ≤ CΣ_j8^{−(k−j)}(ν^∗_{I_j})^q; as Σ_{I⊂A,I∈𝒞_k}γ(I) = γ(A), the left side of (3.9) is ≤ CκΣ_Aγ(A)(ν_A^∗)^q. Again by Jensen
(ν_A^∗)^q ≤ C(ν_A^q+Σ_{i≥1}16^{−i}2^{−i}Σ_{A′}ν_{A′}^q), and γ(A)2^{−i} = γ(A′).

**Lemma 13.** ∫_J|H(Φγ)|^qu ≤ CN^q∫|Φ|^qdγ for Φ ∈ L^q(γ).
Proof. Let ⟨Φ⟩_A = γ(A)^{−1}∫_AΦdγ. For A ∈ 𝒞_a put Δ_A = ½|⟨Φ⟩_{A^+}−⟨Φ⟩_{A^−}| if a < N, and Δ_A = ⟨|Φ−⟨Φ⟩_A|⟩_A if a = N. Let I ∈ 𝒞_k, k < N, x ∈ J_I. Then H(Φγ)(x) = ⟨Φ⟩_IHγ(x)+Σ_B∫_B(Φ−⟨Φ⟩_I)(x−y)^{−1}dγ(y), where B runs over the
children of I (put j(B) = k) and, for j < k, over the child of I_j that does not contain I (j(B) = j). In all cases B ∈ 𝒞_{j+1} and dist(x,B) ≥ c16^{−j}, j = j(B). Write Φ−⟨Φ⟩_I = (⟨Φ⟩_B−⟨Φ⟩_I)+(Φ−⟨Φ⟩_B) on B. Here
|⟨Φ⟩_B−⟨Φ⟩_I| ≤ 2Σ_{l=j}^{max(j,k−1)}Δ_{I_l}, and ∫_B|x−y|^{−1}dγ ≤ C2^{−j}16^j = C8^j. On B, Φ−⟨Φ⟩_B is the sum of its martingale differences, one function D_A for each tree interval A ⊂ B, A ∈ 𝒞_{j+i}, i ≥ 1; D_A is supported in A,
∫D_Adγ = 0, ∫|D_A|dγ = Δ_Aγ(A). So |∫D_A(x−y)^{−1}dγ| ≤ C|A|(16^{−j})^{−2}Δ_Aγ(A) = C16^{−j−i}16^{2j}2^{−j−i}Δ_A = C8^j32^{−i}Δ_A. Since Σ_{j≤l}8^j ≤ C8^l,
 |H(Φγ)(x)−⟨Φ⟩_IHγ(x)| ≤ CΣ_{j≤k}8^jΔ^∗_{I_j}. (3.10)
By (3.9), and because |Δ_A| is the modulus on A of the martingale difference of Φ of generation a < N,
 Σ_I∫_{J_I}|H(Φγ)−⟨Φ⟩_IHγ|^qu ≤ CκΣ_Aγ(A)Δ_A^q ≤ Cκ(∫Σ_{a<N}|D_a|^qdγ+∫|Φ|^qdγ), D_a = Σ_{A∈𝒞_a}D_A,
and by Hölder's inequality (q ≤ 2) and Burkholder's square function inequality ∫Σ_{a<N}|D_a|^qdγ ≤ N^{1−q/2}∫(Σ_a|D_a|²)^{q/2}dγ ≤ CN^{1−q/2}∫|Φ|^qdγ. As κN^{1−q/2} = N^q, this part is ≤ CN^q∫|Φ|^qdγ. Finally by (3.8)
 Σ_I|⟨Φ⟩_I|^q∫_{J_I}|Hγ|^qu ≤ Cη^qκΣ_{k<N}Σ_{I∈𝒞_k}|⟨Φ⟩_I|^qγ(I) ≤ Cη^qκN∫|Φ|^qdγ = CN^{−q/2+3q/2−1+1}∫|Φ|^qdγ = CN^q∫|Φ|^qdγ. ∎

Let now f ∈ L^q(u) have compact support. *(α) Outside J.* By Petermichl's theorem [Pet07] and Claim 1, ‖H‖_{L^q(u°)} ≤ C[u°]_{A_q}^{1/(q−1)} ≤ CN. So ∫_{J^c}|Hf|^qu = ∫_{J^c}|Hf|^qu° ≤ CN^q∫|f|^qu° ≤ CN^q∫|f|^qu.
*(β) From J to J.* u = Θu° on J. So ∫_J|H(f1_J)|^qu ≤ ΘCN^q∫_J|f|^qu° = CN^q∫_J|f|^qu.
*(γ) From J^c to J.* On J^c, f = Fσ° and ∫_{J^c}|f|^qu = ∫_{J^c}|F|^qσ° =: ‖F‖^q; let F = 0 on J. Write f1_{J^c} = Fγ+f_Z+f_∞, f_Z = Σ_IFσ°1_{Z_I}, f_∞ = N^{−1}F1_{[0,1)^c}. Lemma 13 gives ∫_J|H(Fγ)|^qu ≤ CN^q‖F‖^q.
*f_∞:* for x ∈ J, |Hf_∞(x)| ≤ CN^{−1}∫_{[0,1)^c}|F(y)|(1+|y|)^{−1}dy ≤ CN^{−1}(N‖F‖^q)^{1/q}, so ∫_J|Hf_∞|^qu ≤ CN^{1−q}κ‖F‖^q = CN^{q/2}‖F‖^q.
*f_Z:* for I ∈ 𝒞_k, k < N, let μ_I = γ(I)^{−1}∫_{Z_I}Fσ° and ν_I = γ(I)^{−1}∫_{Z_I}|F|σ° (and ν_I = μ_I = 0 for I ∈ 𝒞_N). By Hölder and σ°(Z_I) ≤ γ(I)/N,
 Σ_Iγ(I)|μ_I|^q ≤ Σ_Iγ(I)ν_I^q ≤ N^{1−q}‖F‖^q. (3.11)
Let Φ = Σ_Iμ_I1_I on supp γ. Each point lies in N of the intervals, so ∫|Φ|^qdγ ≤ N^{q−1}Σ_Iγ(I)|μ_I|^q ≤ ‖F‖^q, and ∫_J|H(Φγ)|^qu ≤ CN^q‖F‖^q by Lemma 13. We compare Hf_Z with H(Φγ) = Σ_Iμ_IH(γ1_I) at x ∈ J_I, I ∈ 𝒞_k:
 – the tree intervals I′ that do not contain I. Let I_j be the smallest ancestor of I (j ≤ k) that contains I′; I′ ∈ 𝒞_{j+i}, i ≥ 1. Then dist(x,I′) ≥ c16^{−j}. The measures Fσ°1_{Z_{I′}}dx and μ_{I′}γ1_{I′} live on I′, have the same total mass, and
 variations ≤ ν_{I′}γ(I′). So their potentials at x differ by at most C|I′|16^{2j}ν_{I′}γ(I′) = C8^j32^{−i}ν_{I′};
 – I′ = I_j, j < k. By (3.5) dist(x,Z_{I_j}) ≥ c16^{−j}, so |H(Fσ°1_{Z_{I_j}})(x)| ≤ C16^jν_{I_j}γ(I_j) = C8^jν_{I_j}. Also |H(γ1_{I_j})(x)| ≤ |Hγ(x)|+|H(γ1_{ℝ∖I_j})(x)| ≤ C8^kη+C8^j;
 – I′ = I. |H(γ1_I)(x)| ≤ C8^k. The term H(Fσ°1_{Z_I})(x) is kept.
Together, for x ∈ J_I,
 |Hf_Z(x)−H(Φγ)(x)−H(Fσ°1_{Z_I})(x)| ≤ CΣ_{j≤k}8^jν^∗_{I_j}+C8^kηΣ_{j<k}|μ_{I_j}|.
By (3.9) and (3.11) the first sum contributes at most CκN^{1−q}‖F‖^q = CN^{q/2}‖F‖^q. By Hölder and (3.11) the second one contributes at most
 Cη^qκΣ_Iγ(I)N^{q−1}Σ_{j<k}|μ_{I_j}|^q ≤ Cη^qκN^{q−1}·NΣ_Aγ(A)|μ_A|^q ≤ Cη^qκN‖F‖^q = CN^q‖F‖^q.
*The local term.* Fix I ∈ 𝒞_k, and let E_l = {y ∈ Z_I: 2^{l−1}η < r_I(y) ≤ 2^lη}, l = 0, 1, … (2^lη ≤ 2). For l ≥ 2 and x ∈ J_I, by Hölder and σ°(E_l) ≤ C(8^k/N)(2^lη)^{β+1}|I|,
 |H(Fσ°1_{E_l})(x)|^q ≤ C(2^lη|I|)^{−q}σ°(E_l)^{q−1}∫_{E_l}|F|^qσ°. Since (β+1)(q−1) = b+q−1, u(J_I) = κ8^{k(1−q)}|I| and b−1 = 1−q,
 ∫_{J_I}|H(Fσ°1_{E_l})|^qu ≤ CκN^{1−q}(2^lη)^{b−1}∫_{E_l}|F|^qσ° = CκN^{1−q}η^{1−q}2^{−l(q−1)}∫_{E_l}|F|^qσ°. (3.12)
For l ≤ 1 the weight σ° is comparable to s = (8^k/N)η^β on E_0∪E_1; by the boundedness of H on L^q(ℝ) the left side of (3.12) is at most C(κ/η)8^{k(1−q)}s^{q−1}∫_{E_l}|F|^qσ° = CκN^{1−q}η^{b−1}∫_{E_l}|F|^qσ°, so (3.12) holds as well. The
factors 2^{−l(q−1)/q} are summable, and κN^{1−q}η^{1−q} = CN^{q−1/2}. So ∫_{J_I}|H(Fσ°1_{Z_I})|^qu ≤ CN^{q−1/2}∫_{Z_I}|F|^qσ°; sum over I. This proves (ii). ∎

*Proof of (iii).* Let h_i ≥ 0, h = (Σ_ih_i²)^{1/2}, ∫h^qu = 1, and Σ′ = (Σ_i(β_{2^i}h_i)²)^{1/2}. *Outside J:* by (3.4) and Claim 1, B_q(u°) ≤ C[u°]_{A_q}^{1/(2(q−1))} ≤ CN^{1/2}; so ∫_{J^c}Σ′^qu ≤ CN^{q/2}∫h^qu° ≤ CN^{q/2}. *On J_I*, I ∈ 𝒞_k, we split h_i and the scales.
(1) h_i1_{J_I}, all scales: u is constant on J_I; the Fefferman–Stein inequality on L^q(ℝ;ℓ²) gives the bound C∫_{J_I}h^qu.
(2) h_i1_{Z_I∖J_I}, 2^i ≤ 2η|I|: only points with r_I ≤ 3η matter, there u ≥ cu°|_{J_I} = cΘ^{−1}u|_{J_I}. As in (1) the bound is CΘ∫_{Z_I}h^qu ≤ CN^{q−1/2}∫_{Z_I}h^qu.
(3) h_i1_{Z_I∖J_I}, 2η|I| < r = 2^i ≤ |I|/16: β_rh_i ≤ r^{−1}∫_Eh_i, E = {y ∈ Z_I∖J_I: r_I(y) ≤ 2r/|I|}. By Hölder and σ(E) = σ°(E) ≤ C(8^k/N)(r/|I|)^{β+1}|I|, as in (3.12), ∫_{J_I}(β_r(h_i1_{Z_I∖J_I}))^qu ≤ CκN^{1−q}(r/|I|)^{1−q}∫_{Z_I}h_i^qu. Since q ≤ 2
and h_i ≤ h, the sum over these i is at most CκN^{1−q}η^{1−q}∫_{Z_I}h^qu ≤ CN^{q−1/2}∫_{Z_I}h^qu.
For 2^i ≤ |I|/16 other parts of h_i do not matter, since dist(J_I,ℝ∖Z_I) ≥ |I|/16. (4) |I|/16 < r = 2^i ≤ 1/8, all of h_i. Let j ≤ k be the largest index with r ≤ |I_j|/8. Then r > 16^{−j}/128, and x+[−r,r] ⊂ I_j for x ∈ J_I by (3.5). With G_i = h_i/σ and
⟨G⟩_A^σ = σ(A)^{−1}∫_AGσ we get β_rh_i(x) ≤ r^{−1}σ(I_j)⟨G_i⟩^σ_{I_j} ≤ C8^j⟨G_i⟩^σ_{I_j}. Let 𝒢_a = {i: 16^{−a}/128 < 2^i ≤ 16^{−a}/8} (four values; these sets are disjoint) and Y_A² = Σ_{i∈𝒢_a}(⟨G_i⟩_A^σ)² for A ∈ 𝒞_a, a < N. Then
 Σ_I∫_{J_I}(Σ_{i: |I|/16<2^i≤1/8}(β_{2^i}h_i)²)^{q/2}u ≤ CΣ_Iu(J_I)Σ_{j≤k}8^{jq}Y_{I_j}^q ≤ CκΣ_{a<N}Σ_{A∈𝒞_a}γ(A)Y_A^q.
Since γ(A) ≤ σ(A) and q ≤ 2, this is at most Cκ∫Σ_{a<N}(Σ_{A∈𝒞_a}1_AY_A)^qσ ≤ CκN^{1−q/2}∫_{[0,1)}(Σ_{a<N}Σ_{i∈𝒢_a}(𝔼_aG_i)²)^{q/2}σ, 𝔼_a the conditional expectation on ([0,1),σdx) with respect to the σ-algebra generated by 𝒞_0,…,𝒞_a. By Stein's inequality
[St70, Theorem 8, p. 103] the integral is ≤ C∫(ΣG_i²)^{q/2}σ = C∫h^qu. So the bound is CκN^{1−q/2} = CN^q. (5) r = 2^i > 1/8: for x ∈ J, β_rh_i(x) ≤ r^{−1}(∫h_i^qu)^{1/q}σ([−r,1+r])^{1/q′}, σ([−r,1+r]) ≤ C(1+r). So the contribution to ∫_JΣ′^qu is
at most u(J)Σ_iC2^{−iq}(1+2^i)^{q−1}∫h_i^qu ≤ Cκ ≤ CN^q. All bounds are ≤ CN^q after summation over I. ∎

**Remark 3.6 (what fails).** With the mass u(J_I) = N^q2^{−k}8^{−kq}, which is the obvious analogue of the case q = 2, ‖H‖_{L^q(u)} is not O(N) for q < 2: the function Φ = N^{−1/2}Σ_{a<N}r_a, r_a = ±1 on A^±, A ∈ 𝒞_a, has norm ≈ 1 in L^q(γ), and
one finds |H(Φγ)| ≥ c8^kN^{−1/2} on a large part of J, which gives ‖H‖ ≥ cN^{1/q+1/2} (this remark is not used). The factor N^{q/2−1} in κ repairs this. The power max(r_I,η/2)^β is needed only for q < 3/2: with β = 0 the characteristic would be of order N^{(q+1)/2} > κ.

---

## 4. The characteristic against the norm: proof of Theorem 4 (p = 2, σ = w^{−1})

(a) As in 2.3 let u_0 = e_1. Given a cube q let R be a cube of side ℓ(q)/γ that has q in its grid (Lemma 4(ii)). With f = σ1_{q\*}: c⟨σ⟩_{q\*}² w(q) ≤ N²σ(q\*), so ⟨σ⟩_{q\*}⟨w⟩_q ≤ CN². The dual operator with f = 1_{q\*} gives σ(q) ≤ CN²σ(q\*).
So ⟨w⟩_q⟨σ⟩_q ≤ CN²⟨w⟩_q⟨σ⟩_{q\*} ≤ CN⁴. ∎

(b) *The weight.* Rotate so that u = e_n; the A_2 characteristics with respect to rotated cubes are comparable. Write x = (x′,x_n), L_− = {x′ = 0, x_n ≤ 0}, L_+ = {x′ = 0, x_n ≥ 4}, d_± = dist(x,L_±), and for 0 < δ < 1/10
 w_− = min(1,δ+d_−)ⁿ, w_+ = min(1,δ+d_+)^{−n}, w = w_−w_+.
Since d_−+d_+ ≥ 4, w_+ = 1 where x_n ≤ 2 and w_− = 1 where x_n ≥ 2.
*One half.* Let v = min(1,δ+d)ⁿ, d the distance to a half-line. We claim
 [v]_{A_2} ≤ C/δ and ‖T_j‖_{L²(v)}, ‖T_j‖_{L²(v^{−1})} ≤ CB, B² := δ^{−1}log(1/δ). (4.1)
Let Q be a cube of side ℓ. If dist(Q,L) ≥ ℓ or ℓ ≤ δ, then v is comparable to a constant on Q. Otherwise d ≤ Cℓ on Q and |Q∩{d ≤ r}| ≤ Cr^{n−1}ℓ for r ≤ ℓ, so ∫_Qv^{−1} ≤ |Q|+CΣ_{δ≤2^i≤Cℓ}2^{−in}2^{i(n−1)}ℓ ≤ |Q|+Cℓ/δ, while ⟨v⟩_Q ≤ C min(1,ℓ)ⁿ. For
ℓ ≤ 1 the product ⟨v⟩_Q⟨v^{−1}⟩_Q is ≤ C+Cℓⁿℓ^{1−n}/δ ≤ C/δ, for ℓ ≥ 1 it is ≤ 1+Cℓ^{1−n}/δ ≤ C/δ. Next, δⁿ ≤ v ≤ 1. For any weight μ, ∫_QM(μ1_Q) ≤ C∫_Qμ log(e+μ/⟨μ⟩_Q). For μ = v and μ = v^{−1} we have μ/⟨μ⟩_Q ≤ δ^{−n}, so the Fujii–Wilson
constants of v and v^{−1} are at most C log(1/δ), and (4.1) follows from ‖T‖_{L²(μ)} ≤ C[μ]_{A_2}^{1/2}([μ]′_{A_∞}+[μ^{−1}]′_{A_∞})^{1/2} [HP13, Theorem 1.3].
*The characteristic of w.* On the cube of side 10 with centre 2e_n, w^{−1} = (δ+|x′|)^{−n} for |x′| < ½, −2 < x_n < −1, and w = (δ+|x′|)^{−n} for |x′| < ½, 5 < x_n < 6. As ∫_{|x′|<1/2}(δ+|x′|)^{−n}dx′ ≥ c/δ in ℝ^{n−1}, [w]_{A_2} ≥ cδ^{−2}.
*The norm.* Let T = T_j, Π_− = {x_n ≤ 2}, Π_+ = {x_n > 2}, f ∈ L²(w).
– From Π_± to Π_±: ∫_{Π_−}|T(f1_{Π_−})|²w ≤ ∫|T(f1_{Π_−})|²w_− ≤ CB²∫_{Π_−}|f|²w, and in the same way for Π_+ with w_+.
– From Π_− to Π_+: let f_1 = f1_{Π_−∩{d_−≥1}}, f_2 = f1_{Π_−∩{d_−<1}}. On supp f_1, w = 1 = w_+, so ∫_{Π_+}|Tf_1|²w ≤ ∫|Tf_1|²w_+ ≤ CB²∫|f_1|²w. On Π_+∩{d_+ ≥ 1}, w = 1 = w_−, so there ∫|Tf_2|²w ≤ ∫|Tf_2|²w_− ≤ CB²∫|f_2|²w. There remains f_2 on
{d_+ < 1}. For d_+(x) < 1, d_−(y) < 1 we have x_n > 3, y_n < 1. Since Ω_j is smooth and vanishes at ±e_n, |K_j(z)| ≤ C|z′||z|^{−n−1}. So |K_j(x−y)| ≤ C(|x′|+|y′|)(x_n−y_n)^{−n−1}, and with w_−^{−1}(y) ≤ C(δ+|y′|)^{−n}, w_+(x) ≤ C(δ+|x′|)^{−n}
 ∫∫|K_j(x−y)|²w_−(y)^{−1}w_+(x)dydx ≤ C∫∫_{|x′|,|y′|<1}(|x′|²+|y′|²)(δ+|x′|)^{−n}(δ+|y′|)^{−n}dx′dy′ ≤ C/δ,
because ∫_{|x′|<1}|x′|²(δ+|x′|)^{−n}dx′ ≤ C in ℝ^{n−1}. By the Cauchy–Schwarz inequality ∫_{d_+<1}|Tf_2|²w ≤ (C/δ)∫|f_2|²w.
– From Π_+ to Π_−: the same with the parts d_+ ≥ 1 and d_+ < 1 of f; in the last step w_+^{−1} ≤ 1 and w_− ≤ 1, and the double integral is ≤ C.
So N_2(w)² ≤ Cδ^{−1}log(1/δ), hence [w]_{A_2} ≥ cδ^{−2} ≥ cN_2(w)⁴/log²(1/δ). By (a), N_2(w)⁴ ≥ c[w]_{A_2} ≥ cδ^{−2}; so N_2(w) → ∞ as δ → 0 and log(1/δ) ≤ C log N_2(w). For R_1 take u ⊥ e_1. ∎

(c) *If n ≥ 2, (ND) holds and all Ω_j vanish at ±u for some u, then ‖A_{{R}}‖_{L²(w)} ≥ cN_2(w)²/log N_2(w) for the weights in (b) and one suitable cube R.* Indeed ‖A_{{R}}‖_{L²(w)} = (⟨w⟩_R⟨σ⟩_R)^{1/2} for one cube, and the cube of side 10 in the proof of (b)
gives ≥ cδ^{−1} (the cube is parallel to the rotated axes; it lies in a cube R of the original lattice, after a translation of w, with side ≤ 40√n, and ⟨w⟩_R⟨σ⟩_R is at least c_n times the product for the smaller cube). So the first inequality of (1c) is false without (E), even if (J)
holds. Example: n = 2, Ω_1(x) = x_1³, Ω_2(x) = x_1²x_2 on S¹. With x_1 = cos φ we have cos³φ = ¾cos φ+¼cos 3φ, cos²φ sin φ = ¼sin φ+¼sin 3φ. For odd k the multiplier of the kernel with Ω = cos kφ or sin kφ is c(−1)^{(k−1)/2}k^{−1}
times the same harmonic, with one constant c ≠ 0. So (m_1,m_2) = c(¾cos φ−(1/12)cos 3φ, ¼sin φ−(1/12)sin 3φ). The first entry equals c cos φ(1−⅓cos²φ); it vanishes only for cos φ = 0, and there the second one is ±c/3. As m_1, m_2 are odd, (J) holds.
(ND) is clear, and Ω_1 = Ω_2 = 0 at ±e_2.

---

## 5. One Riesz transform: the power of the norm

> **Theorem 5.** Let n ≥ 2, 1 < p < ∞ and let R_1 be the first Riesz transform. For all w ∈ A_p and all Λ-Carleson 𝒮
> ‖A_𝒮‖_{L^p(w)} ≤ C N² log(e+N), N = ‖R_1‖_{L^p(w)}, C = C(n,p,Λ).

By Theorem 2(a) the power 2 cannot be lowered. (By rotation, as in 2.3, the same holds for a_1R_1+…+a_nR_n, a ∈ ℝⁿ∖0. For p = 2 the bound [w]_{A_2} ≤ CN², which together with (1a) would give
N² at once, is false by Theorem 4(b). We do not know whether the logarithm is needed.)

**5.1 Reduction.** The kernel of R_1 is K(x) = c_nx_1|x|^{−n−1}, c_n > 0. Let 𝔸 be the supremum of ‖A_𝒮‖_{L^p(w)} over all dyadic lattices and all finite families 𝒮 that satisfy (1.1) with η = ½. It is finite because w ∈ A_p, and ‖A_𝒮‖_{L^p(w)} ≤ (2Λ+1)𝔸 for Λ-Carleson 𝒮 by
Lemma 1. We shall prove, for every K_0 ≥ 1 and all such 𝒮,
 τ_1(𝒮) ≤ C(K_0)N²log(e+N)+(C_1/K_0)𝔸, C_1 = C_1(n,p) independent of K_0. (5.1)
Since R_1^t = −R_1 and 𝔸 is the same number for (p′,σ), the dual statement holds for τ_2. By 1.2, 𝔸 ≤ 2C_p(C(K_0)N²log(e+N)+(C_1/K_0)𝔸), and K_0 = 4C_pC_1 gives the theorem.
We use Lemma 6 (m_σ ≤ CN²), N ≥ c, and [w]_{A_p} ≤ CN^{2p}; the last inequality is proved as Theorem 4(a): ⟨σ⟩_{q\*}^{p−1}⟨w⟩_q ≤ CN^p and σ(q) ≤ CN^{p′}σ(q\*).

**5.2 Bad cubes.** Fix 𝒮 ⊂ 𝒟 with (1.1), η = ½. For R ∈ 𝒮 let P_R be a cube of one of the 3ⁿ lattices 𝒟^α with 3R ⊂ P_R, ℓ(P_R) ≤ 18ℓ(R). Splitting 𝒮 into 3ⁿ parts we assume that α is the same for all R. Fix Q ∈ 𝒟, let σ′ = σ1_Q, a_R = ⟨σ⟩_R for R ∈ 𝒮_Q. Call R ∈ 𝒮_Q bad if
⟨σ′⟩_{2^kP_R} > K_02^{k/2}a_R for some k ≥ 0. As 2^kP_R ⊂ 2^{k+6}R, ⟨σ′⟩_{2^kP_R} ≤ C_n⟨σ′⟩_{2^{k+6}R}. Lerner [Ler13, Section 3] proved for every Banach function space X, every m ≥ 1 and every family as here
 ‖Σ_{R∈𝒮}⟨f⟩_{2^mR}1_R‖_X ≤ c_nm sup‖A_{𝒮′}f‖_X, f ≥ 0, the supremum over all lattices and all families with (1.1), η = ½.
For X = L^p(w), f = σ′, ‖σ′‖_{L^p(w)}^p = σ(Q), we get
 ‖Σ_{R bad}a_R1_R‖_{L^p(w)} ≤ K_0^{−1}Σ_{k≥0}2^{−k/2}‖Σ_{R∈𝒮}C_n⟨σ′⟩_{2^{k+6}R}1_R‖_{L^p(w)} ≤ (C_1/K_0)𝔸σ(Q)^{1/p}.
It remains to bound the sum over the cubes R that are not bad by C(K_0)N²log(e+N)σ(Q)^{1/p}. From now on constants may depend on K_0. We choose in this order: c_1 = 2^{−s_1}, ε = c_1/100, γ = 2^{−s_2} ≤ ε/4, θ, η, each small enough depending on the previous ones, on n, p and K_0.
The family {P_R} is C_n-Carleson. By Lemma 1, applied to it and then to 𝒮, we may assume (for the price of a constant) that (1.1) holds with η for the family 𝒮 and for the family {P_R}.
For R not bad let ℓ = ℓ(P_R), let q_0 = q_0(R) be the cube of the grid of side γℓ(R) in R with the largest value of w, so w(q_0) ≥ γⁿw(R), and let t be the first coordinate of its centre. *Type 1:* there is a cube q′ = q′(R) of the grid of side γℓ in P_R with
|x_1−y_1| ≥ εℓ for x ∈ q_0, y ∈ q′ and σ′(q′) ≥ θσ(R). *Type 2:* there is no such q′.

**5.3 Type 1.** On q_0(R), |R_1(σ′1_{q′(R)})| ≥ c a_R, because K has a constant sign there. We repeat Steps 2–4 of Lemma 7 with q_0(R), q′(R) (and k = 0). The only change: q′(R) ⊂ P_R, not ⊂ R. So the function Y = Σ_{R∈𝒮^i}2^{h(R)}1_R is replaced by Y′ = Σ_{R∈𝒮^i}2^{h(R)}1_{P_R}, and the
measure σ by σ′. Since R is not bad, σ′(P_R) ≤ Cσ(R). For g ≥ 0 let g^∗ be the maximal function of g with respect to σ′ and the lattice 𝒟^α. Then ∫_{P_R}gσ′ ≤ σ′(P_R)inf_{P_R}g^∗ ≤ C∫_Rg^∗σ, and ∫Y′gσ′ ≤ C∫Yg^∗σ′. With g = 1 for r = 1, and by duality for r > 1,
‖Y′‖_{L^r(σ′)} ≤ C‖Y‖_{L^r(σ)}. So Step 4 works as before and
 ‖Σ_{R of type 1}a_R1_R‖_{L^p(w)} ≤ CN m_σ^{1/2}σ(Q)^{1/p} ≤ CN²σ(Q)^{1/p}.

**5.4 Type 2: R_1σ′ is large near R.** *Claim. For R of type 2 there is F(R) ⊂ P_R, disjoint from all P_{R′} ⊊ P_R, with*
 |R_1σ′| ≥ ½a_R on F(R) and w(R) ≤ CN^pw(F(R)). (5.2)
Proof. Let P = P_R, S = {y ∈ P: |y_1−t| < 2εℓ}. A cube of the grid of P that meets P∖S has first coordinates at distance ≥ εℓ from those of q_0. So σ′(P∖S) ≤ γ^{−n}θσ(R) ≤ ½σ(R), and σ(S∩R) ≥ ½σ(R). Let r = c_1ℓ. As 4εℓ < r, the set S∩R is covered by C(ℓ/r)^{n−1} cubes of side r; so
there is a cube q_1 of side r with σ(q_1∩S∩R) ≥ c(r/ℓ)^{n−1}σ(R). Take z ∈ q_1∩S∩R and
 G^± = {y: 4r ≤ ±(y_1−t) ≤ 5r, |y_i−z_i| ≤ r for i ≥ 2}.
Since z ∈ R and 3R ⊂ P, the convex hull of G^+∪G^− lies in P at distance ≥ ℓ/36 from ℝⁿ∖P (c_1 is small). Now split σ′ = σ′1_S+σ′1_{P∖S}+σ′1_{ℝⁿ∖P}.
*The slab.* For y ∈ G^+ and x ∈ S we have y_1−x_1 ≥ 3r. All contributions are positive, and those of q_1∩S∩R give R_1(σ′1_S)(y) ≥ c r·r^{−n−1}(r/ℓ)^{n−1}σ(R) ≥ (c_2/c_1)a_R, c_2 = c_2(n) > 0. For y ∈ G^−, R_1(σ′1_S)(y) ≤ −(c_2/c_1)a_R.
*The far part.* V = R_1(σ′1_{ℝⁿ∖P}) satisfies for y, y\* ∈ G^+∪G^−, because R is not bad,
 |V(y)−V(y\*)| ≤ CΣ_{k≥0}r(2^kℓ)^{−n−1}σ′(2^{k+1}P) ≤ Cc_1Σ_k2^{−k}K_02^{(k+1)/2}a_R ≤ ¼a_R if c_1 is small.
If V ≥ 0 at some point of G^+∪G^−, then V ≥ −¼a_R on G^+ and R_1(σ′1_{S∪(ℝⁿ∖P)}) ≥ (c_2/c_1−¼)a_R ≥ a_R on G^+. Otherwise V < 0, and this function is ≤ −a_R on G^−. Let G be the corresponding one of G^±.
*The rest.* By the weak type (1,1) of R_1, |{|R_1(σ′1_{P∖S})| > ½a_R}| ≤ Cγ^{−n}θσ(R)/a_R ≤ ¼|G| if θ is small. The cubes P_{R′} ⊊ P cover at most ηℓⁿ ≤ ¼|G|. Remove both sets from G; the remaining set F(R) has measure ≥ ½|G| = cℓⁿ, and |R_1σ′| ≥ ½a_R on it.
*The weight.* For x ∈ q_0 and y ∈ F(R), y_1−x_1 has a constant sign and |y_1−x_1| ≥ 3r. So |R_11_{F(R)}(x)| ≥ cℓ^{−n}|F(R)| ≥ c, hence w(q_0) ≤ CN^pw(F(R)), and w(R) ≤ γ^{−n}w(q_0). ∎
The sets F(R) with different P_R are disjoint, and P_R = P for at most C_n cubes R. By (5.2)
 Σ_{R of type 2}a_R^pw(R) ≤ CN^pΣ_R∫_{F(R)}|R_1σ′|^pw ≤ CN^p∫|R_1σ′|^pw ≤ CN^{2p}∫(σ′)^pw = CN^{2p}σ(Q). (5.3)

**5.5 Type 2: the sum over chains.** Let 𝒮_2 be the set of the cubes of type 2, 𝒮_2^{[l]} = {R ∈ 𝒮_2: 2^l < a_R ≤ 2^{l+1}}, l ∈ ℤ, and for R ∈ 𝒮_2^{[l]} let g(R) be the number of R′ ∈ 𝒮_2^{[l]} with R′ ⊋ R. For each x and l and each number g there is at most one R ∈ 𝒮_2^{[l]} with x ∈ R, g(R) = g. So
for H ≥ 1 and for each g
 Σ_{R∈𝒮_2,g(R)<H}a_R1_R ≤ 4H sup_{R∈𝒮_2}a_R1_R, Σ_{R∈𝒮_2,g(R)=g}a_R1_R ≤ 4sup{a_R1_R: R ∈ 𝒮_2, g(R) = g}.
By (5.3) the first function has L^p(w) norm ≤ CHN²σ(Q)^{1/p}. For the second one, a_R^pw(R) ≤ [w]_{A_p}σ(R); inside a maximal cube R_0 of 𝒮_2^{[l]} the cubes with g(R) = g cover at most 2^{−g}|R_0| and have σ-mass ≤ 2^{l+1}2^{−g}|R_0| ≤ 2^{1−g}σ(R_0). So
 ∫(Σ_{R∈𝒮_2,g(R)=g}a_R1_R)^pw ≤ C[w]_{A_p}2^{−g}Σ_{R∈𝒮_2}σ(R) ≤ C[w]_{A_p}m_σ2^{−g}σ(Q) ≤ CN^{2p+2}2^{−g}σ(Q).
The p-th roots, summed over g ≥ H, give ≤ C(N^{2p+2}2^{−H})^{1/p}σ(Q)^{1/p} ≤ Cσ(Q)^{1/p} if H is the smallest integer ≥ (2p+2)log₂(e+N). Altogether ‖Σ_{R of type 2}a_R1_R‖_{L^p(w)} ≤ CN²log(e+N)σ(Q)^{1/p}. With 5.2 and 5.3 this proves (5.1). ∎

**Remark 5.1.** Besides smoothness and homogeneity only one property of the kernel was used: Ω(x)x_1 > 0 for x_1 ≠ 0. So Theorem 5 holds for all such operators.

---

## 6. Bearing on the question of the sheet, and what stays open

The sheet asks what information is lost when singular integrals are replaced by sparse operators. For *all* operators together nothing is lost, for all martingale transforms one logarithm, for H alone (p = 2) the factor [w]^{1/4}. Listed as open
there: "One operator other than H on one weight, for instance one Riesz transform for n ≥ 2, and Theorems … and t:H for p ≠ 2". Theorems 1, 2 and Corollary 3 answer the first item for homogeneous operators with smooth kernels that are not
degenerate (the only exception are complex kernels in the plane with (J) and Ω(u) = Ω(−u) = 0 for some u, see 1. below), and the part "t:H for p ≠ 2" of the second item, both with sharp exponents. In words: *what is lost is the cancellation between the averages of w (or σ)
over long chains of nested cubes that keep most of the mass. A family controls the length of such chains by CN if together with 1 it characterizes H¹, and only by CN² if it does not; if (E) holds, the passage to sparse operators costs the square root of
this length.* (Lemmas 6, 7, 10.)
Not settled:
1. (J) and (ND) without (E). For p = 2, Lemmas 3, 10 and Theorem 4(a) give ‖A_𝒮‖ ≤ C([w]N)^{1/2} ≤ C[w]^{3/8}N; the best power of [w] is in [1/4, 3/8].
2. The logarithm in Theorem 5. For other operators with zeros of Ω at ±u (no sign condition as in Remark 5.1), p = 2: ‖A_𝒮‖ ≤ C[w]^{1/2}N ≤ CN³ by (1a) and Theorem 4(a), and the power is at least 2 by (2a) or (4c).
3. The theorem on martingale transforms (one logarithm) for p ≠ 2; degenerate kernels; matrix weights; the pairs of weights for which all T with T1 = T*1 = 0 are bounded.

## 7. Literature

*Read for this report (22 December 2026):* the sheet N028; Uchiyama's paper (introduction, Theorem 1, Corollaries 1, 2); [Nie] (arXiv:2405.20907, source of September 2025: Theorem A, its proof, the proposition on non-degenerate operators); [Tre15] (arXiv:1201.1455v3,
Theorem 2.1); [HP13] (arXiv:1103.5562, introduction); [Duo11] (Section 3); Tsutsui 2014, Remark 2.3; the abstracts of arXiv:2612.32143 (Honzík, Lerner), 2612.24322 (Wu), 2612.03762 and 2609.14008 (Lerner), 2612.24981 (Limani, Pott), 2612.30214 (Pang, Wang), 2611.29784
(Domelevo, Petermichl), 2605.19637 (Domelevo, Kakaroumpas, Petermichl and others), 2603.08446 (Conde Alonso, Lorist, Rey) and of the 2026 paper of Gonçalves and Lorist on mixed A_p–A_∞ bounds for sparse operators. None of them compares one operator or a finite family with sparse operators on one weight.
*Searched:* arXiv (22 queries: A_2 characteristic, lower bounds for the norm of one operator, one Riesz transform, sparse domination with converse, necessity or sharpness, rank condition, weights of one variable, Fujii–Wilson constants and operator norms, several authors);
titles and abstracts of 11 722 arXiv postings of December 2026, those in math.CA and math.FA filtered by keywords; zbMATH (title and abstract fields, 15 queries, among them all titles of 2025–2026 with "sparse operators" or "sparse domination"); DataCite, in particular Zenodo 2025–2026
(13 queries); the index of World Research State (12 195 titles; four on Muckenhoupt weights, none on this question); web searches. The author filter of arXiv returned incomplete lists for some names. We did not read the full texts of the postings of 2026.

*Cited results.*
[Tre15] S. Treil, A remark on two weight estimates for positive dyadic operators, Abel Symp. 9 (2015), 185–195, Theorem 2.1 (all 1 < p < ∞, all dyadic lattices, constant C(p)); first proof for all p: Lacey, Sawyer, Uriarte-Tuero, arXiv:0911.3437, Theorem 1.26.
[Uch82] A. Uchiyama, A constructive proof of the Fefferman–Stein decomposition of BMO(ℝⁿ), Acta Math. 148 (1982), 215–241, Corollary 2, p. 218: if Σ_j|θ_j(ξ)−θ_j(−ξ)| ≠ 0 on S^{n−1}, θ_j ∈ C^∞(S^{n−1}), then c‖h‖_{H¹} ≤ ‖h‖_1+Σ‖K_jh‖_1 ≤ C‖h‖_{H¹}. Necessity:
S. Janson, Math. Scand. 41 (1977), 140–152.
[Ler13] A. K. Lerner, A simple proof of the A_2 conjecture, Int. Math. Res. Not. IMRN 2013, no. 14, 3159–3170 (source of arXiv:1202.2824 read): Section 3, the inequality ‖Σ_{Q∈𝒮}f_{2^mQ}1_Q‖_X ≤ c(n)m sup_{𝒟,𝒮}‖A_{𝒟,𝒮}f‖_X, f ≥ 0, X a Banach function space.
[HP13] T. Hytönen, C. Pérez, Sharp weighted bounds involving A_∞, Anal. PDE 6 (2013), 777–818, Theorem 1.3. [Pet07] S. Petermichl, Amer. J. Math. 129 (2007), 1355–1375 (‖H‖_{L^p(w)} ≤ C_p[w]_{A_p}^{max(1,1/(p−1))}).
[DGPP05] O. Dragičević, L. Grafakos, M. C. Pereyra, S. Petermichl, Publ. Mat. 49 (2005), 73–91, Theorem 1. [Duo11] J. Duoandikoetxea, J. Funct. Anal. 260 (2011), 1886–1901, Theorem 3.1 (for pairs of functions).
[St70] E. M. Stein, Topics in harmonic analysis related to the Littlewood–Paley theory, Ann. of Math. Studies 63 (1970), Theorem 8, p. 103 (vector-valued inequality for conditional expectations; cited from memory, the page was not opened).
Standard: Coifman–Fefferman 1974; Fefferman–Stein 1971 (vector-valued maximal inequality), 1972 (maximal characterization of H¹); Khinchine; Burkholder; Marcinkiewicz–Zygmund; Littlewood–Paley; Borsuk–Ulam; ∫_QM(μ1_Q) ≤ C∫_Qμ log(e+μ/⟨μ⟩_Q) (Stein).

*Verdicts.*
– Lemma 3: KNOWN (Hytönen–Lacey, Indiana Univ. Math. J. 61 (2012), 2041–2052, for singular integrals; Hytönen–Pérez for p = 2; for sparse operators see also Gonçalves–Lorist, arXiv:2609.20531, and the literature there). Our proof by Lemma 2(i) is short.
– That one non-degenerate operator forces w ∈ A_p, with [w]_{A_2} ≤ CN⁴: KNOWN (Stein 1993, p. 210; [Nie, Proposition on non-degenerate operators]).
– The bound of the A_∞ constant by the norms of all Riesz transforms (or H): essentially Fujii 1977/78 (‖w‖_{A_∞} ≈ sup_Q w(Q)^{−1}∫_{2Q}Σ_j|R_j(w1_Q)|; quoted by Tsutsui 2014, Remark 2.3, with |R_j(w1_Q)| "where j = 1,…,n", which we read as the sum over j. Fujii's paper itself was not available to us). For general families with (J) and with w(Q) on the right, Lemmas 8–10: NEW AS FAR AS WE CAN TELL.
– Lemma 7 (‖A_𝒮‖ ≤ CN·(packing)^{1/2} for all p), Theorem 1, Theorem 2, Corollary 3, Theorem 4(b), (c), Theorem 5: NEW AS FAR AS WE CAN TELL. The case n = 1, p = 2 of (1c), (2b) is Theorem t:H of the sheet; the idea to put mass at the zeros of Hγ for a Cantor measure γ comes from
 Lacey–Sawyer–Uriarte-Tuero and Reguera–Scurry (credit as in the sheet).
– *Relation to* [Nie, Theorem A]: Z. Nieraeth, The Muckenhoupt condition, J. Funct. Anal. 290 (2026), 111209, states sup_𝒮‖A_𝒮‖_{X→X} ≤ C‖T‖²_{X→X} for every order-continuous Banach function space X with the Fatou property and every non-degenerate linear T. For
 X = L^p(w) and (E) this is (1b), and (1c) improves it. In the proof (arXiv version of September 2025) the inequality [v]_2 ≤ C‖T‖ on L²(v²) is used ([v]_2² = [v²]_{A_2}), whereas the proposition quoted there gives [v]_2 ≤ C‖T‖². By Theorem 4(b) the first inequality is
 false for one Riesz transform, n ≥ 2. So for operators whose Ω has zeros the quantitative part of that theorem needs another argument. For X = L^p(w) and one Riesz transform Theorem 5 gives it with an additional logarithm. The qualitative statement is not affected.

---

## 8. Numerical sanity checks (not used in the proofs)

`code_A/one_variable_weight.py`: n = 2, R_1 and w = |x_2|^{−1+ε}; at frequency λ in x_1 the operator is, up to a unimodular factor, the convolution with λK_0(λ|t|)/π in x_2. The largest norm found over λ ∈ {1, 10, 10³, 10⁶}, times ε^{1/2}, is 0.67, 0.56, 0.50, 0.47 for
ε = 0.4, 0.2, 0.1, 0.05; so ‖R_1‖ is of order ε^{−1/2}, as the proof of (2a) says. `code_A/dual_example.py`: the weight of 3.5 (with max(r_I,η) in place of max(r_I,η/2)) for N ≤ 5 and q = 2, 1.5, 1.2, piecewise constant on up to 1052 cells. [u]_{A_q}/κ lies between 6.4 and 11.5; the value found for ‖H‖/N (H without the
factor 1/π, power iteration, so a lower bound for the discretized operator) decreases in N for q = 2, 1.5 and is at most 10.8, and it is at most 20.8 for q = 1.2; the lower bound for ‖A_𝒮‖/N^{3/2} is at least 1.35.

## 9. The steps an auditor should attack first

1. Lemma 2(i): the pointwise bound by a supremum with the factor 2^{δh(R)}; h(R) counts only cubes of the same class 𝒮^i and the same principal cube.
2. Lemma 7, Step 1 (cubes that do not split; R^♯ is not dyadic) and Step 3 (random signs with the coefficients 2^{h(R)/2}, supports q′(R) that overlap). For p > 2 the side of σ uses Lemma 2(ii) with r = p/2.
3. Lemma 8: the only place where (J) enters. Check that the operator that acts on wφ is T_j^t on L^{p′}(σ), and that no power of the doubling constant of w is lost: on the right stands w(2W), and Lemmas 9, 10 remove the 2.
4. Lemma 9: goodness is needed only for cubes Q with side ≤ 2^L; that this suffices is said in 1.2, 1.3.
5. Theorem 2(b): the exponents in κ = N^{3q/2−1} and η; the estimate of Σγ(A)Δ_A^q with N^{1−q/2}; the comparison of Hf_Z with H(Φγ); the bound for B_q(u) (it is needed only for n ≥ 2).
6. Lemma 11: the part c sgn(τ)(1−φ(τ)) has to be treated as a truncated Hilbert transform (modulations), not by subtracting c sgn(τ), which would leave a kernel with the tail 1/t.
7. Theorem 4(b): the cross terms, and the remark on [Nie, Theorem A].
8. Theorem 5: the absorption (the bad cubes are removed before the thinning, so C_1 does not depend on K_0); the order of the constants c_1, ε, γ, θ, η; the claim (5.2); the logarithm in 5.5.

## 10. Proposed text for the sheet

```latex
\begin{theorem}[one family of singular integrals: a dichotomy]\label{t:dich}
Let $1<p<\infty$ and let $T_1,\dots,T_M$ be the operators with kernels $\Omega_j(x/|x|)|x|^{-n}$ on $\R^n$, where the $\Omega_j\in C^\infty(\mathbb S^{n-1})$ have mean zero and no common zero. Let
$m_j$ be the multiplier of $T_j$ and $N_p(w)=\max_j\|T_j\|_{L^p(w)}$. The constants $C$ below depend only on $n,p,\Lambda$ and the $\Omega_j$.

$($a$)$ If for every unit vector $\xi$ there is $j$ with $m_j(\xi)\ne m_j(-\xi)$, that is, if $1,T_1,\dots,T_M$ characterize $H^1(\R^n)$, then for all $w\in A_p$ and all $\Lambda$-Carleson families $\mathcal S$
\[
\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le C\,N_p(w)^{3/2},\qquad \|\mathcal A_{\mathcal S}\|_{L^p(w)}\le C\,[w]_{A_p}^{\lambda_p}N_p(w),\qquad
\lambda_p=\tfrac1{p+2}\ (p\ge2),\quad\lambda_p=\tfrac1{3p-2}\ (p\le2).
\]
$($b$)$ Otherwise
$\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le C\,N_p(w)^2$ and $\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le C\,[w]_{A_p}^{\theta_p}N_p(w)$ with $\theta_p=\frac12\max(1,\frac1{p-1})$.

$($c$)$ In both cases, for every $p$, no exponent can be lowered. In $($b$)$ the bound with $\theta_p$, and its sharpness, need instead of ``no common zero'' only that for some unit vector $u$ neither all
$\Omega_j(u)$ nor all $\Omega_j(-u)$ vanish.
\end{theorem}

\noindent For $p=2$ the loss is $[w]_{A_2}^{1/4}$ in (a) and $[w]_{A_2}^{1/2}$ in (b). Case (a) contains the Hilbert transform for every $p$ (Theorem~\ref{t:H} is the case $p=2$) and the family of all Riesz
transforms. One Riesz transform for $n\ge2$, and more generally one operator with a real kernel for $n\ge2$ or with a complex kernel for $n\ge3$, belongs to (b), by the Borsuk--Ulam theorem.

\medskip\noindent\emph{Proof of Theorem~\ref{t:dich} (main steps).}
Let $m_w=\sup_Qw(Q)^{-1}\sum_{R\in\mathcal S,R\subset Q}w(R)$, and let $m_\sigma$ be the same number for $\sigma=w^{1-p'}$.
\emph{Step 1.} $\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le CN_p(w)(m_w^{1/2}+m_\sigma^{1/2})$ if the $\Omega_j$ have no common zero. One tests on $\sum_R\varepsilon_R2^{h(R)/2}\sigma\mathbf 1_{q'(R)}$ with random signs. Here $q'(R)$ is a part of
$R$ that carries a fixed part of $\sigma(R)$, and $h(R)$ counts the larger cubes with the same principal cube and an average of $\sigma$ of the same size. In such a group the $\sigma$-mass decays geometrically with $h$, so
the coefficients cost nothing on the side of $\sigma$, and on the side of $w$ they dominate the number of cubes that contain a point. \emph{Step 2.} Random signs give $m_w,m_\sigma\le CN_p(w)^2$. \emph{Step 3.} In case (a)
$m_w,m_\sigma\le CN_p(w)$: for a cube $W$ and a bump $\varphi$ on $2W$ the $H^1$-norm of $w\varphi$ minus its mean is at most $CN_p(w)w(2W)$ by Uchiyama's theorem \cite{Uch82}; so $\sum_{P\in\mathcal S,P\subset W}w(P)\le CN_p(w)w(2W)$, and
random dyadic lattices replace $2W$ by $W$. \emph{Step 4.} The bounds with $[w]_{A_p}$ follow from Steps 2, 3 and the mixed bound $\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le C[w]_{A_p}^{1/p}(m_\sigma^{1/p}+m_w^{1/p'})$ \cite{HL12}.
\emph{Sharpness.} In case (b) let $m_j(e)=m_j(-e)$ for all $j$ and $w(x)=|x\cdot e|^{-1+\varepsilon}$, $p\ge2$. In the variable $x\cdot e$ and at a fixed frequency in the other variables, $T_j$ is a multiple of the identity plus averages. So
$N_p(w)\le C\varepsilon^{-1/2}$, while $[w]_{A_p}\approx\varepsilon^{-1}$ and $\|\mathcal A_{\mathcal S}\|_{L^p(w)}\ge c\,\varepsilon^{-1}$. In case (a) the weight depends on one variable and is a modification of the weight of Theorem~\ref{t:H}(b). $\square$

\begin{proposition}[operators with zeros of $\Omega$]\label{p:four}
Let $T$ have the kernel $\Omega(x/|x|)|x|^{-n}$, $\Omega\in C^\infty(\mathbb S^{n-1})$ with mean zero, and let $\Omega(u_0)\Omega(-u_0)\ne0$ for some $u_0$. $($a$)$ Then $[w]_{A_2}\le C\|T\|_{L^2(w)}^4$. If $n\ge2$ and $\Omega(u)=\Omega(-u)=0$ for some
$u$, for instance for one Riesz transform, the exponent $4$ cannot be lowered. $($b$)$ Let $n\ge2$. For one Riesz transform $R$, all $1<p<\infty$, $w\in A_p$ and all $\Lambda$-Carleson families $\mathcal S$
\[
\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le C\,\|R\|_{L^p(w)}^2\log(e+\|R\|_{L^p(w)}),
\]
and the exponent $2$ cannot be lowered.
\end{proposition}

\noindent\emph{Idea for \textup{(b)}.} If in a cube the masses of $w$ and $\sigma$ are separated in the direction $x_1$, Step~1 applies. Otherwise $\sigma$ sits in a thin slab orthogonal to $e_1$, and the kernel of $R$ has one sign on each side of it.
So $|R(\sigma\mathbf 1_Q)|\ge\frac12\langle\sigma\rangle_P$ on a part $F(P)$ of the cube $P$ on one side of the slab, with $w(P)\le C\|R\|^pw(F(P))$, and the sets $F(P)$ can be chosen disjoint. Cubes with much larger averages of $\sigma$ around them are absorbed by a lemma
of Lerner \cite{Ler13b}. The sum over chains of cubes costs the logarithm.

\noindent\emph{Credit.} The $H^1$ condition is due to Janson \cite{Jan77} and Uchiyama \cite{Uch82}; the bound of the $A_\infty$ constant by all Riesz transforms is essentially due to Fujii \cite{Fu78}. Theorem~\ref{t:dich} and
Proposition~\ref{p:four}, except the first sentence of (a), are new as far as we can tell. For $X=L^p(w)$ Theorem~\ref{t:dich} proves, for operators without zeros of $\Omega$, the bound $\|\mathcal A_{\mathcal S}\|\le C\|T\|^2$ stated in
\cite[Theorem~A]{Nie}, and improves it in case (a). The proof given there uses $[w]_{A_2}\le C\|T\|^2_{L^2(w)}$, which fails for one Riesz transform; for that operator Proposition~\ref{p:four}(b) is a substitute.
\emph{Open:} the best power of $[w]_{A_p}$ in case (a) if the $\Omega_j$ have a common zero (for $p=2$ it lies between $\frac14$ and $\frac38$; the first inequality of (a) is then false); the logarithm in Proposition~\ref{p:four}(b).

\bibitem{Uch82} A.~Uchiyama, \emph{A constructive proof of the Fefferman--Stein decomposition of $\mathrm{BMO}(\mathbf R^n)$}, Acta Math.\ \textbf{148} (1982), 215--241; DOI 10.1007/BF02392729.
\bibitem{Jan77} S.~Janson, \emph{Characterizations of $H^1$ by singular integral transforms on martingales and $\mathbf R^n$}, Math.\ Scand.\ \textbf{41} (1977), 140--152; DOI 10.7146/math.scand.a-11708.
\bibitem{Ler13b} A.~K. Lerner, \emph{A simple proof of the $A_2$ conjecture}, Int.\ Math.\ Res.\ Not.\ IMRN \textbf{2013}, no.~14, 3159--3170; DOI 10.1093/imrn/rns145.
\bibitem{HL12} T.~Hyt\"onen and M.~T. Lacey, \emph{The $A_p$--$A_\infty$ inequality for general Calder\'on--Zygmund operators}, Indiana Univ.\ Math.\ J.\ \textbf{61} (2012), no.~6, 2041--2052; DOI 10.1512/iumj.2012.61.4777.
```

Version of 22 December 2026, 05:18 PT.

---

## Errata after the audit (22 December 2026; added by the recorder, the text above is unchanged)

No proof needs a correction. The points below concern credit, wording, one slip, and statements that are now known in a stronger form.

1. *Corollary 3(d)* is due to Janson [Jan77, Corollary 4] (for real multipliers; the argument is the same for real kernels). His paper is also the source for the necessity of (J).
2. *Theorem 1(b)* for one operator without zeros of Ω is contained in [Nie, Theorem A] with X = L^p(w); new is the direct proof. (E) implies [w]_{A_p} ≤ CN_p(w)^p (`audit_hostile_A.md`, F2).
3. *Section 7 and Section 10, remark on [Nie, Theorem A]:* the inequality [w]_{A_2} ≤ C‖T‖²_{L²(w)} is used in the proof printed in the arXiv version of 15 September 2025. It is true if Ω has no zeros and false for one Riesz transform, n ≥ 2. The equivalences in that theorem are not affected, and the bound stated there is true for one Riesz transform and X = L^p(w) (item 5). So one must not write that the theorem is false.
4. *Theorem 4(b), (c)* hold without the logarithms, and it is enough that all Ω_j vanish at one unit vector u; the zero at −u is not needed. Two independent proofs: `audit_hostile_A.md`, A2; `blind_reconstruction_A.md`, Section 9.
5. *Theorem 5* holds without the logarithm: ‖A_𝒮‖_{L^p(w)} ≤ C‖R_1‖²_{L^p(w)}. Two independent proofs: `audit_hostile_A.md`, A3; `blind_reconstruction_A.md`, 10.4. So the sentences "We do not know whether the logarithm is needed" are out of date.
6. *Theorem 1(a)* holds without (ND), for every family (part 3, Theorem 1; blind reconstruction, Sections 1, 2 and 5). There one passes first to a family of good cubes.
7. *Section 6, item 1:* the exponent for (J) without (E) is now known if the common zeros have measure zero, in particular for real-analytic kernels (part 3, Theorem 2); for p = 2 it is 1/3. *Item 3:* the theorem on martingale transforms for p ≠ 2 is Theorem 7 of `paper/sparse-information-loss`; it is not open.
8. *Slip in 3.5, proof of (i), Claim 2:* J ⊂ [1/4, 13/16], not [5/16, 3/4]. The conclusion L ⊂ [0,1) does not change.
9. *5.3:* the sum in Y′ runs over the cubes that are not bad.
