Curated by Paata Ivanisvili

# Blind reconstruction A2 (target laguerre-gaps): Statements 4, 5, 7, 9

22 December 2026, times in PT. Start 15:00. First version with all proofs 15:05; after it only the literature search, the disclosure and wording were added.

## 0. Verdicts

| Statement | Verdict | Level | Section |
|---|---|---|---|
| **Statement 4** (a), (b), with the two claims on the best constants | **VALID**, complete proof from (P) | 1 | 2 |
| **Statement 5** | **VALID**, complete proof from (P) | 1 | 3 |
| **Statement 7**, with "moreover" | **VALID**, complete proof; the proof gives it for every ε > 0 and without the factor (n+1)^{1/2} | 1 | 4 |
| **Statement 9** | **VALID**, complete proof, with c_1 = 1+2cβ^{−1/2}/(e(A_1−A)) | 1 | 5 |

No correction of the statements is needed. (P) is used as an input in Statements 4 and 5 only; it is not proved here.

**Files read.** The rules, `blind_statements_A2.md` (md5 62747b817b5e8b0ddbe46987e2b1b329) and the sheet N134 (allowed). No other file of the target folder was opened and the folder was not listed; there are no hints. **Disclosure.** The sheet contains (P) itself (item (12)(a)), the one-atom case of Statement 5 (items (9)(e), (12)(c)), the cases of equality in Statement 5 (item (9)(b)), the differential equation for α and the identification of the point mass with Laguerre polynomials. So Statement 5 is not independent of the sheet. I derive all these facts again below, except (P). Statements 4, 7, 9 are not on the sheet. Earlier I had tasks on N127 and N130, not on N134.

---

## 1. Common facts

⟨·,·⟩ and ‖·‖ are the scalar product and the norm of H²; the functions of z below are polynomials, except v, u ∈ H² and δ. Let μ̄ be a probability measure on 𝕋, c_q = ∫z̄^qdμ̄ (so c_0 = 1, c_{−q} = c̄_q), δ_t = δ_{tμ̄} = Σ_qδ̂_t(q)z^q, C_k(t) = Σ_{i≤k}conj(δ̂_t(k−i))z^i, and let T_t be the linear map on polynomials with T_tz^k = C_k(t). C_k(t) has degree k and leading coefficient 1, T_0 = id, and the coefficients are polynomials in t.

**(1.1)** ⟨v,C_k(t)⟩ is the coefficient of z^k in δ_tv, for every v ∈ H².
**(1.2)** C_k(t) = zC_{k−1}(t)+conj(δ̂_t(k)) for k ≥ 1. So T_t(zg) = zT_tg+(T_t(zg))(0).

**(1.3)** *For polynomials p, r:* d/dt⟨T_tp,T_tr⟩ = 2⟨T_tp,T_tr⟩−2∫T_tp·conj(T_tr)dμ̄; *and for a polynomial g* d/dt(T_t(zg))(0) = −2∫z·T_tg dμ̄.
*Proof.* ∂_tδ_t = −2(Σ_{q≥1}c_qz^q)δ_t. So the i-th coefficients satisfy (T_tp)_i′ = −2Σ_{q≥1}c̄_q(T_tp)_{i+q}. With P = T_tp, R = T_tr, d/dt⟨P,R⟩ = −2Σ_iΣ_{q≥1}(c̄_qP_{i+q}R̄_i+c_qP_iR̄_{i+q}) = −2Σ_{i≠j}c_{j−i}P_iR̄_j, while ∫PR̄dμ̄ = Σ_{i,j}c_{j−i}P_iR̄_j, whose terms with i = j give ⟨P,R⟩. For the second formula take p = zg and i = 0: by (1.2) (T_t(zg))_q = (T_tg)_{q−1} for q ≥ 1, and ∫z·T_tg dμ̄ = Σ_{q≥1}(T_tg)_{q−1}c̄_q. ∎

**Orthonormalization.** Let m_0 < … < m_N be nonnegative integers and let e_i = e_i(t) = Σ_{j≤i}R_{ij}C_{m_j}(t), R_{ii} > 0, be the orthonormalization of C_{m_0}(t),…,C_{m_N}(t). R is lower triangular and smooth in t. Let H_{ij} = ∫e_iē_jdμ̄. If B is the Gram matrix of the C_{m_j}, then RBR* = I, and B′ = 2B−2Γ with Γ_{ij} = ∫C_{m_i}·conj(C_{m_j})dμ̄ by (1.3). So with S = R′R^{−1}, S+S* = −RB′R* = 2H−2I. S is lower triangular with a real diagonal. Hence

**(1.4)** S_{ii} = H_{ii}−1, S_{ij} = 2H_{ij} for i > j, S_{ij} = 0 for i < j.

*Consequence 1.* (log R_{ii})′ = H_{ii}−1.
*Consequence 2.* If T_tg = Σ_jβ_j(t)e_j(t) for a fixed g = Σ_jg_jz^{m_j}, then βᵗ = gᵗR^{−1}, (βᵗ)′ = −βᵗS, that is

**(1.5)** β_j′ = (1−H_{jj})β_j−2Σ_{i>j}H_{ij}β_i.

*Consequence 3 (the input of Statement 7).* Let m_0 = 0, {m_1,…,m_N} = K. By (1.1) the cost is the least norm of a v with ⟨v,C_0⟩ = v_0 = 1, ⟨v,C_k⟩ = 0 for k ∈ K. The minimizer lies in the span of the C_{m_j}, so v = Σα_ie_i, α_i = ⟨v,e_i⟩ = conj(R_{i0}) and cost² = Σ|α_i|². R′ = SR gives α_i′ = (H_{ii}−1)α_i+2Σ_{m<i}conj(H_{im})α_m, α(0) = (1,0,…,0). This is the stated equation with G_{im} = conj(H_{im}).

**Point mass.** Let μ̄ be the unit mass at 1 and a = 2t. Then c_q = 1, δ_t(w) = exp(−aw/(1−w)). From ΣL_k(s)w^k = (1−w)^{−1}exp(−sw/(1−w)) = δ_t(w)·ΣL_i(s−a)w^i we get L_k(s) = Σ_{i≤k}δ̂_t(k−i)L_i(s−a). The functions L_i(s−a) are orthonormal in L²([a,∞),e^{−(s−a)}ds), and L_i(0) = 1. So

**(1.6)** ⟨C_k(t),C_l(t)⟩ = ∫_a^∞L_kL_le^{−(s−a)}ds and C_k(t)(1) = L_k(a).

Hence C_k(t) ↦ L_k is an isometry of the spans, e_i corresponds to the i-th function q_i of the Gram–Schmidt orthonormalization of L_{m_0},…,L_{m_N} for this a, e_i(1) = q_i(a), and H_{ij} = q_i(a)q_j(a). By (P), |H_{ij}| ≤ 1.

**Lemma 1 (comparison).** Let x_i′ = a_{ii}(τ)x_i+Σ_{j}a_{ij}(τ)x_j (j ≠ i) with continuous complex coefficients, Re a_{ii} ≤ 0 and |a_{ij}| ≤ D_{ij}, D ≥ 0 constant and strictly triangular (upper or lower), a_{ij} = 0 where D_{ij} = 0. Then |x_i(τ)| ≤ (exp(τD)|x(0)|)_i for τ ≥ 0.
*Proof.* (|x_i|²)′ ≤ 2|x_i|Σ_jD_{ij}|x_j|, so |x_i(τ)| ≤ |x_i(0)|+Σ_jD_{ij}∫₀^τ|x_j| (differentiate (|x_i|²+η)^{1/2} and let η → 0). The function y = exp(τD)|x(0)| satisfies the same relations with equality. D is strictly triangular, so |x_i| ≤ y_i follows by induction on i in the order in which row i contains only indices that were treated before. ∎

## 2. Statement 4

Here Q = Σy_iL_{k_i} (the coefficients are called y_i, not q_i as in the statement), and q_1,…,q_n is the orthonormalization of L_{k_1},…,L_{k_n} for a given a.

**(a)** Q = Σ_iβ_iq_i, ‖Q‖_a² = Σ|β_i|², and by (P) |Q(a)|² ≤ (Σ|β_i|)² ≤ n‖Q‖_a². If {k_i} = {0,…,n−1}, then Q(s) = Σ_{i<n}L_i(s−a) is in the span, ‖Q‖_a² = n and Q(a) = n. So n is the best constant, for every a.

**(b)** Let g = Σy_iz^{k_i}, and let β_j be as in (1.5) for the point mass at 1, with the indices k_1 < … < k_n. By (1.6), ‖Q‖_s² = Σ_j|β_j|² at a = s, that is t = s/2. With x_j(τ) the value of β_j at the point b−τ, 0 ≤ τ ≤ b−a, (1.5) reads (d/dt = 2d/ds)

 x_j′ = −½(1−q_j²)x_j+Σ_{i>j}q_iq_jx_i, q_i = q_i(b−τ), |q_i| ≤ 1 by (P).

By Lemma 1, |x(b−a)| ≤ exp((b−a)D)|x(0)| entrywise with D_{ji} = 1 for i > j and 0 otherwise. If J is the matrix with J_{j,j+1} = 1 and zeros elsewhere, then D = J+J²+… = J(I−J)^{−1}, and exp(cD) = Σ_lE_l(c)J^l = 𝒯_n(c)ᵗ. So ‖Q‖_a ≤ ‖𝒯_n(b−a)ᵗ‖‖Q‖_b = ‖𝒯_n(b−a)‖‖Q‖_b.
*Second inequality.* 𝒯_n(c), c > 0, has entries ≥ 0, and all sums of a row or of a column are at most σ = Σ_{j<n}E_j(c); so ‖𝒯_n(c)‖ ≤ σ (Schur). Since Σ_nw^nΣ_{j≤n}E_j(c) = (1−w)^{−1}exp(cw/(1−w)), σ = L_{n−1}(−c).
*Best constant.* Let {k_i} = {0,…,n−1}, c = b−a, Q(s) = Σ_{i<n}p_iL_i(s−b). Then ‖Q‖_b = |p|. By the generating function L_i(s−b) = Σ_{m≤i}E_{i−m}(c)L_m(s−a), so ‖Q‖_a = |𝒯_n(c)ᵗp|, and the largest value of ‖Q‖_a/‖Q‖_b is ‖𝒯_n(c)‖. ∎

## 3. Statement 5

*Reduction to one atom.* Let η^N = ζ. The substitution z = ηy multiplies the coefficients of all power series by unimodular factors; so we may assume ζ = 1. Then μ̂(q) = M if N | q and μ̂(q) = 0 otherwise, so δ_μ(z) = δ(z^N) with δ(w) = exp(−2Mw/(1−w)), the function of the point mass M at 1. Write v(z) = Σ_{r<N}z^rv_r(z^N). Then ‖v‖² = Σ_r‖v_r‖², and for k = r+Nl the coefficient of z^k in δ_μv is the coefficient of w^l in δv_r. The conditions for different r are independent, and the normalization v_0 = 1 concerns only r = 0. So the minimizer has v_r = 0 for r ≠ 0, and

 cost_μ(K) = cost_{Mδ_1}(K_0), K_0 = {k/N : k ∈ K, N | k}, n_0 := |K_0| ≤ |K|.

*One atom.* By Section 1, cost² = Σ_{i≤n_0}|α_i(M)|², α_i′ = (q_i²−1)α_i+2Σ_{m<i}q_iq_mα_m, α(0) = (1,0,…,0), where q_i = q_i(2t) belongs to the index set {0}∪K_0. By (P) and Lemma 1, |α_i(M)| ≤ (exp(MD)e_0)_i with D_{im} = 2 for m < i. As in Section 2, exp(MD) is the lower triangular Toeplitz matrix with the entries E_{i−m}(2M). So |α_i(M)| ≤ E_i(2M) and cost_μ(K)² ≤ Σ_{q≤n_0}E_q(2M)² ≤ Σ_{q≤|K|}E_q(2M)². ∎

(So |K| can be replaced by the number of the multiples of N in K.)

## 4. Statement 7

Put g_i = G_{ii} ≥ 0, continuous in t. By the Cauchy–Schwarz inequality in L²(μ̄), |G_{im}| ≤ (g_ig_m)^{1/2}.

**4.1. "Moreover".** By Consequence 1 and R_{ii}(0) = 1, −log R_{ii}(t) = t−∫₀^tg_i. Now R_{ii}^{−1} is the distance of C_{k_i}(t) from the span of the C_{k_j}(t), j < i. These have degrees < k_i, and C_{k_i} has the leading coefficient 1; so the distance is at least 1. Hence ∫₀^tg_i ≤ t. ∎

**4.2. The bound.** Let γ_i = e^tα_i. Then γ_i′ = g_iγ_i+2Σ_{m<i}G_{im}γ_m, γ_i(0) = 1 for i = 0 and 0 for i ≥ 1. Variation of constants, applied repeatedly (at most i times), gives for i ≥ 1

 γ_i(M) = Σ_{p=1}^iΣ_{0=i_0<i_1<…<i_p=i}∫_{0<t_1<…<t_p<M}Π_{j=1}^p2G_{i_ji_{j−1}}(t_j)·e^Φdt_1…dt_p, Φ = Σ_{j=0}^p∫_{t_j}^{t_{j+1}}g_{i_j}, t_0 = 0, t_{p+1} = M,

and γ_0(M) = exp∫₀^Mg_0. Φ = ∫₀^Mg_{i(t)}(t)dt for the nondecreasing step function i(t) = i_j on (t_j,t_{j+1}). So Φ ≤ 𝒫 and e^Φ ≤ e^{(1+ε)𝒫}e^{−εΦ}. The integral for one chain is therefore at most 2^pe^{(1+ε)𝒫}times

 ∫Π_{j=1}^p(g_{i_j}(t_j)g_{i_{j−1}}(t_j))^{1/2}e^{−εΦ} ≤ (I_1I_2)^{1/2}, I_1 = ∫Π_jg_{i_j}(t_j)e^{−εΦ}, I_2 = ∫Π_jg_{i_{j−1}}(t_j)e^{−εΦ}.

*I_1 ≤ ε^{−p}:* omit the part of Φ on (0,t_1) and integrate over t_1 ∈ (0,t_2): ∫₀^{t_2}g_{i_1}(t_1)exp(−ε∫_{t_1}^{t_2}g_{i_1})dt_1 ≤ 1/ε. What remains is the same integral for t_2,…,t_p without the part of Φ on (0,t_2). Continue with t_2 ∈ (0,t_3), …, t_p ∈ (0,M).
*I_2 ≤ ε^{−p}:* omit the part of Φ on (t_p,M) and integrate over t_p ∈ (t_{p−1},M): ∫g_{i_{p−1}}(t_p)exp(−ε∫_{t_{p−1}}^{t_p}g_{i_{p−1}})dt_p ≤ 1/ε. Continue with t_{p−1}, …, t_1.

There are C(i−1,p−1) chains with p steps. With x = 2/ε, for i ≥ 1

 |γ_i(M)| ≤ e^{(1+ε)𝒫}Σ_{p=1}^iC(i−1,p−1)x^p = e^{(1+ε)𝒫}x(1+x)^{i−1} ≤ e^{(1+ε)𝒫}(1+x)^n,

and |γ_0(M)| ≤ e^𝒫 ≤ e^{(1+ε)𝒫}. As cost² = e^{−2M}Σ_{i≤n}|γ_i(M)|², the claim follows. ∎

*Remarks.* (1) ε ≤ 1 was not used. (2) 1+Σ_{i=1}^nx²(1+x)^{2(i−1)} = 1+x((1+x)^{2n}−1)/(x+2) ≤ (1+x)^{2n}. So the factor (n+1)^{1/2} can be omitted: cost_{Mμ̄}(K) ≤ (1+2/ε)^nexp((1+ε)𝒫−M) for all ε > 0. (3) 𝒫 ≥ M always, because e_0 = 1 and g_0 = 1.

## 5. Statement 9

Fix E, M > 0 and K, n = |K| ≥ 1, and let W be the space of the polynomials g with frequencies in {k−1 : k ∈ K}; they have at most n nonzero coefficients.

**5.1.** cost_{Mμ̄}(K)² = 1+max{|(T_M(zg))(0)|²/‖T_Mg‖² : g ∈ W, g ≠ 0}.
*Proof.* Write v = 1+zu, u ∈ H². By (1.1) and (1.2) the condition at k is 0 = ⟨v,C_k⟩ = δ̂_M(k)+⟨u,C_{k−1}⟩. (C_k = C_k(M).) So ‖v‖² = 1+‖u‖², and the least ‖u‖ under the linear conditions ⟨u,C_{k−1}⟩ = −δ̂_M(k), k ∈ K, is attained in the span T_MW of the C_{k−1}, where ‖u‖ = max_{g∈W}|⟨u,T_Mg⟩|/‖T_Mg‖. (T_M is injective.) For g = Σ_{k∈K}g_kz^{k−1}, ⟨u,T_Mg⟩ = −Σ_kḡ_kδ̂_M(k), and (T_M(zg))(0) = Σ_kg_kC_k(0) = Σ_kg_kconj(δ̂_M(k)). ∎

**5.2. Conclusion.** Let g ∈ W. T_0(zg) = zg vanishes at 0, so by (1.3) (T_M(zg))(0) = −2∫₀^M∫z·T_tg dμ̄dt. As μ̄ is a probability measure with dμ̄ ≤ β^{−1}dm, the inner integral is at most (∫|T_tg|²dμ̄)^{1/2} ≤ β^{−1/2}‖T_tg‖. With the hypothesis

 |(T_M(zg))(0)| ≤ 2β^{−1/2}∫₀^M‖T_tg‖dt ≤ 2cβ^{−1/2}Me^{Bn+AM}‖T_Mg‖.

For A_1 > A, M ≤ e^{(A_1−A)M}/(e(A_1−A)). By 5.1 and (1+y²)^{1/2} ≤ 1+y

 cost_{Mμ̄}(K) ≤ 1+(2cβ^{−1/2}/(e(A_1−A)))e^{Bn+A_1M} ≤ c_1e^{B|K|+A_1M}, c_1 = 1+2cβ^{−1/2}/(e(A_1−A)). ∎

*Remarks.* (1) The conditions β ≤ ½ and A_1 < 1/β−1 were not used, and the hypothesis is used only for the given E, M and for n = |K|. (2) If c_1 may depend on B, there is a shorter proof with A_1 = A: cost_{Mμ̄}(K) is the inverse of the distance of C_0 from the span of the C_k, k ∈ K, that is the inverse of min‖T_Mg‖ over the g with g(0) = 1 and frequencies in {0}∪K; the hypothesis for t = 0 and |K|+1 coefficients gives cost ≤ ce^B·e^{B|K|+AM}. The factor e^B is the reason for the argument above.

## 6. Tests (evidence only, `code_blind_A2/check_statements.py`, output `check_statements.txt`)

- *Statement 4:* 300 random sets (n ≤ 6, k_i ≤ 25, a, b ≤ 12): the largest quotients sup|Q(a)|²/(n‖Q‖_a²) and sup(‖Q‖_a/‖Q‖_b)/‖𝒯_n(b−a)‖ were 1.0 up to rounding, attained for full blocks.
- *Statement 5:* 300 random (N,ζ,M,K), half of them with K ⊂ Nℤ: the largest cost²/bound was 1.0 up to rounding.
- *Statement 7:* 11 measures (three with two chosen atoms, five with random atoms, three times Lebesgue measure on random arcs): cost = |α(M)| (Runge–Kutta), t−∫₀^tG_{ii} = log dist_i up to 2·10^{−5}, and the bound without (n+1)^{1/2}. For two atoms, K = {3} and M = 8, 𝒫 = 8.023 > M.
- *Statement 9:* the identity 5.1 and the formula for (T_M(zg))(0) for six pairs (E,K), β ∈ {0.1, 0.5}, up to rounding.

## 7. Literature (searched 15:06–15:07, after the first version was on file; six arXiv queries, one web search; no result came from a copy of this repository)

- *Statement 4.* For all polynomials of degree < n (the full block) (a) is elementary, by the shift s ↦ s−a, and it is a special case of known inequalities on [x,∞) with Laguerre weights (S. Rafalson, J. Approx. Theory 143 (2006), 201–218, Theorem 3, doi:10.1016/j.jat.2006.04.004). There the constant depends on the degree. With the number of terms in place of the degree I found neither (a) nor (b).
- *Statements 5, 7, 9.* They are stated in terms of the cost, which I know only from the sheet; the duality in 5.1 is standard in prediction theory (see the credits on the sheet). No source found.
- *Verdict:* new as far as this very short search can tell; the depth of Statements 4 and 5 lies in (P).

## 8. Where the inputs enter

(P) is used only through |q_i(a)q_j(a)| ≤ 1. Statement 7 needs only |G_{im}|² ≤ G_{ii}G_{mm} and G_{ii} ≥ 0. Statement 9 needs only that μ̄ is a probability measure with density ≤ β^{−1}. The bounds in Statements 4 and 5 are sharp; for Statements 7 and 9 I did not look for the best constants.
