Curated by Paata Ivanisvili

# N055: growth of reflectionless measures for ALL large radii (constructor G)

**[Note of the integrator, 30 December 2026.]** Text as audited (md5 b310cdc00297e49d5ea6b9a956a3f375) with six dated notes, marked like this one. They contain the corrections F1 to F5 of the hostile audit. The text itself is unchanged. The version with all corrections built in is the paper `paper/reflectionless-growth-all-radii`.


Started: 29 December 2026, 10:20 PM PT. **Status: complete proof of Theorem G below; read once more completely by its author, no second reader yet. The integer cases s = 2, 3 are not claimed here.**

## 1. Claims

d ≥ 3, 1 < s < d-1, k = ⌈s⌉, "nice" and "reflectionless" as on the sheet of N055.

**Theorem G.** Let 3/2 ≤ s < 3, s ≠ 2, and d > s+1. Let μ ≠ 0 be nice and reflectionless for the s-Riesz transform in ℝ^d. Then for every g < g_1(s)

**[Note of the integrator, 30 December 2026, F3.]** The proof works for 4/3 ≤ s < 3; the only conditions used are 2(k-s) ≤ s and g_1 ≤ 2k/3. For 1 < s ≤ 4/3 there is no such μ at all ([Ref]).


  lim_{R→∞} R^{-g}μ(B(0,R)) = ∞, where g_1(s) = (3s²-4s+4)/(6s-5) for s < 2 and g_1(s) = (s²-2s+2)/(2s-3) for 2 < s < 3.

g_1(s) > s/2 for all these s: 2g_1(s)-s = (8-3s)/(6s-5), respectively (4-s)/(2s-3). Together with the interval 1 < s < 1.808 of the sheet: **the answer to Question 10.4 is YES for all non-integer s in (1,3), in every dimension d > s+1.** (Before: 1 < s < 1.808 and 2 < s < 2.561.)

*Extension (same proof, Remark 9.1):* non-integer s with s < 1+2⌈s⌉/3, that is also 3 < s < 11/3 and 4 < s < 13/3, if d ≤ 11 or s ≥ d-3.

## 2. Claim ledger

| No. | Statement | Status |
|---|---|---|
| P1 | cubic estimate at every scale (Section 4) | [proof written], uses [Ref] |
| P2 | thinness of the inner cluster (Sections 5, 6) | [proof written] |
| P3 | Liouville theorem on ℝ^k, k-1 < s < k (Section 7) | [proof written], uses [Ref, (3.7), 5.1, (5.2)] and the mean value inequality for (-Δ)^β |
| P4 | compactness and end of the proof (Section 8) | [proof written] |

## 3. Conventions and what is quoted

[Ref] = `targets/reflectionless-square-function/constructor_A.md` (part 1, verified). K_σ(v) = v|v|^{-σ-1}, K = K_s, B(x,r) open balls, θ(x,r) = μ(B(x,r))r^{-s}. Multiply μ by a constant so that it is 1-nice, θ ≤ 1. We may translate so that 0 ∈ supp μ (this changes μ(B(0,R)) only by a bounded shift of R). s is not an integer, so k-1 < s < k, k ∈ {2,3}, k ≤ d-1.
χ ∈ C_c^∞(B(0,2)) is radial, 0 ≤ χ ≤ 1, χ = 1 on B(0,1), χ_R = χ(·/R). Fix κ_0 with 0 < κ_0 < 2(k-s); it will be close to 2(k-s). Put A = (s-κ_0)/3. As κ_0 → 2(k-s), A → s-2k/3 < 1 (because s < k ≤ 3), so we may and do assume 0 < A < 1. For a measure ν let
 h(ν) = ∬_0^∞ (ν(B(x,r))r^{-s})² r^{-κ_0}(dr/r)dν(x), h(R) = h(χ_Rμ).
Quoted from [Ref] (its condition (P) holds since s < 3, and (NI) holds for κ_1 = κ_0):
- (Q1) [Lemmas 6.1, 6.2] h(R) < ∞. If 𝔅 > 0 and |J^0(κ_0,ε,R)| ≤ A_1{(H_{κ_0}(ε)𝔅)^{1/2}+𝔅} for all 0 < ε ≤ R, then h(R) ≤ C(d,s,κ_0,A_1)𝔅.
- (Q2) [Proposition 6.3(a)] h(R) ≤ CR^{s-κ_0} for all R > 0. (Q3) [(7.1)] h(R) ≥ c_μ > 0 for R ≥ R_μ.
- (Q4) [4.1, 4.3: (F1)–(F3), (4.4), (4.5)] the functions S_δ, |S_δ| ≤ C, and with ϱ = |x-z| ≥ δ, x, z ∈ B(0,2R)
 J^0 = lim_{δ→0}½∬K^{εε}(x-z)·[V_δ(x)-V_δ(z)]dνdν, |V_δ(x)-V_δ(z)| ≤ C(ϱ/R)[N(x,ϱ)+N(z,ϱ)+|S_ϱ(z)|],
 N(x,ϱ) = ∫_ϱ^∞θ(x,t)min(1,R/t)dt/t+ϱ^{-1}∫_0^{6ϱ}θ(x,t)dt, |K^{εε}(u)| ≤ C(ε+|u|)^{-s-κ_0}.
- (Q5) [Theorem 4, (3.6), (3.7)] the cubic identity and the positivity of its multipliers.
C, c denote constants that may change; dependence is said where it matters.

## 4. The cubic estimate at every scale

𝔇(ρ) := Σ_{j≥0}2^{-j}θ(0,2^jρ), ρ > 0. Elementary facts:
(4.1) θ(0,ρ) ≤ 𝔇(ρ) ≤ 2; 𝔇(λρ) ≤ Cλ𝔇(ρ) for λ ≥ 1; ρ∫_{|y|≥ρ}|y|^{-s-1}dμ(y) ≤ C𝔇(ρ); θ(x,t) ≤ 3^sθ(0,3t) if |x| ≤ 2ρ ≤ 2t; μ(B(0,2^jρ)) ≤ 2^{j(s+1)}𝔇(ρ)ρ^s.

**Proposition 4.1.** For every λ ≥ s there is C = C(d,s,κ_0,λ) such that for all R > 0
 h(R) ≤ C Σ_{i≥0} 4^{-λi} 𝔇(4^iR)² μ(B(0,2·4^iR)) (4^iR)^{-κ_0}.

*Proof.* Let κ = κ_0, ν = χ_Rμ, m = ν(ℝ^d) > 0.
*Step 1.* For 0 < η ≤ 1:
(4.2) h(R) ≤ C{η²h(4R)+C_η𝔇(R)²mR^{-κ}+|S_R(0)|²mR^{-κ}}.
Let x, z ∈ B(0,2R), ϱ = |x-z| < 4R. By (F2), |S_ϱ(z)-S_R(z)| ≤ C∫_ϱ^{2R}θ(z,t)dt/t+C𝔇(R) and |S_R(z)-S_R(0)| ≤ CR∫max(|y|,R)^{-s-1}dμ(y) ≤ C𝔇(R). The part t ≥ R of N(x,ϱ) is ≤ C𝔇(R) by (4.1). So the bracket in (Q4) is at most C{N_0(x,ϱ)+N_0(z,ϱ)+𝔇(R)+|S_R(0)|}, N_0(x,ϱ) = ∫_ϱ^{2R}θ(x,t)dt/t+ϱ^{-1}∫_0^{6ϱ}θ(x,t)dt. Now argue as in [Ref, 4.5(ii)]: sum over dyadic shells of |x-z|, use the symmetry between x and z, the Cauchy–Schwarz inequality and Hardy's inequalities with the weights r^{2-κ}, r^{-κ}. This gives |J^0| ≤ C(H_κ(ε)𝔅)^{1/2} for 0 < ε ≤ R with
 𝔅 = R^{-2}∫∫_0^{100R}θ(x,t)²t^{2-κ}(dt/t)dν(x)+(𝔇(R)²+|S_R(0)|²)mR^{-κ},
and h(R) ≤ C𝔅 by (Q1). For x ∈ B(0,2R) and t ≤ R, θ(x,t) is also the density of χ_{4R}μ, and R^{-2}t^{2-κ} ≤ η²t^{-κ} for t ≤ ηR; for ηR ≤ t ≤ 100R, θ(x,t) ≤ (ηR)^{-s}μ(B(0,128R)) ≤ C_η𝔇(R). This is (4.2).
*Step 2.* Let Q ≥ 4^{s+1}, m_i = ∫χ_{4^iR}dμ, and let j ≥ 0 be the first index with μ(B(0,4^{j+1}R)) ≤ Qm_j. It exists: otherwise m_{i+1} ≥ μ(B(0,4^{i+1}R)) > Qm_i for all i, against m_i ≤ (2·4^iR)^s. So m_i ≤ Q^{-(j-i)}m_j for i ≤ j. Put R_j = 4^jR, e(x) = R_j^{-1}∫_0^{2R_j}θ(x,t)dt. By (F3), (F2) and the oddness of the kernels, as in [Ref, 4.5(i)],
 |∫S_{R_j}χ_{R_j}dμ| = |lim_{δ→0}½∬[K_{R_j}-K_δ](x-y)(χ_{R_j}(x)-χ_{R_j}(y))dμdμ| ≤ (C/R_j)∫_{B(0,3R_j)}∫_{|x-y|<R_j}|x-y|^{1-s}dμ(y)dμ(x) ≤ C∫_{B(0,3R_j)}e dμ.
Since |S_{R_j}(x)-S_{R_j}(0)| ≤ C𝔇(R_j) on B(0,2R_j), |S_{R_j}(0)|m_j ≤ C𝔇(R_j)m_j+C∫_{B(0,3R_j)}e dμ. By Cauchy–Schwarz and μ(B(0,3R_j)) ≤ Qm_j, |S_{R_j}(0)|² ≤ C𝔇(R_j)²+CQm_j^{-1}∫_{B(0,3R_j)}e²dμ. In e use Cauchy–Schwarz for t < ηR_j and θ ≤ C_η𝔇(R_j) for t ≥ ηR_j: ∫_{B(0,3R_j)}e²dμ ≤ Cη²R_j^κh(4R_j)+C_η𝔇(R_j)²Qm_j.
Next, |S_R(0)-S_{R_j}(0)| ≤ C∫_R^{2R_j}θ(0,t)dt/t+C1_{j=0}𝔇(R) ≤ C𝔇(R_j), because θ(0,t) ≤ 4^sm_{i+1}(4^{i+1}R)^{-s} ≤ C(4^s/Q)^{j-i-1}m_jR_j^{-s} for 4^iR ≤ t ≤ 4^{i+1}R, i < j. Since m ≤ Q^{-j}m_j,
(4.3) |S_R(0)|²mR^{-κ} ≤ (4^κ/Q)^j{CQη²h(4R_j)+C_{Q,η}𝔇(R_j)²m_jR_j^{-κ}}.
*Step 3.* So for all R > 0
 h(R) ≤ CQη²Σ_{j≥0}(4^κ/Q)^jh(4^{j+1}R)+C_{Q,η}Σ_{j≥0}(4^κ/Q)^j𝔇(4^jR)²m_j(4^jR)^{-κ}.
Take Q with 4^κ/Q ≤ 4^{-2λ}. G := Σ_i4^{-λi}h(4^iR) is finite by (Q2), as λ ≥ s. Write the inequality for 4^iR, multiply by 4^{-λi} and sum. The first terms give at most CQη²·2·4^λG ≤ G/2 if η is small (depending on λ, Q). So h(R) ≤ G ≤ CΣ_l4^{-λl}𝔇(4^lR)²m_l(4^lR)^{-κ}, and m_l ≤ μ(B(0,2·4^lR)). ∎

**Corollary 4.2.** (a) h(R) ≤ C𝔇(R)³R^{s-κ_0} for all R > 0. (b) θ(p,r)³r^{s-κ_0} ≤ Ch(2R), hence θ(p,r) ≤ C𝔇(R)(R/r)^A, for all p ∈ B(0,R), 0 < r ≤ R. (c) 𝔇(R)³R^{s-κ_0} ≥ c > 0 for R ≥ R_μ.
*Proof.* (a) λ = s+4 and (4.1). (b) If x ∈ B(p,r) and 2r ≤ t ≤ 4r, then B(x,t) ⊃ B(p,r), and χ_{2R} = 1 on B(p,r) ⊂ B(0,2R). So h(2R) ≥ c∫_{B(p,r)}θ(p,r)²r^{-κ_0}dμ. Use (a) and (4.1). (c) (a) and (Q3). ∎

## 5. The inner cluster and the far field

**5.1. Scales.** Let g < g_1(s), and suppose that μ(B(0,T)) ≤ C_*T^g for a sequence of radii T → ∞. We derive a contradiction. T always denotes a large radius of this sequence; constants C, c do not depend on T (they may depend on μ, g and on the parameters κ_0, ε_0, … chosen below). Put
 M = μ(B(0,T)), a = ∫_{|y|≥T/8}|y|^{-s-1}dμ(y) ≤ C/T, t = (M/a)^{1/(s+1)}.
a > 0, since otherwise μ is finite with compact support, 𝔇(R) = O(R^{-s}), against 4.2(c). For large T, M ≥ c, so t^{s+1} ≥ cT and t → ∞.
(5.1) 𝔇(ρ) ≤ C(Mρ^{-s}+aρ) for 0 < ρ ≤ T/8; so 𝔇(ρ) ≤ Caρ if t ≤ ρ ≤ T/8, and 𝔇(ρ) ≤ CMρ^{-s} if ρ ≤ min(t,T/8).
(The terms with 2^jρ ≤ T are ≤ 2^{-j}M(2^jρ)^{-s}; the others sum up to ≤ Cρ(a+MT^{-s-1}).)
Let 0 < ε_0 < 1/4. *The case t ≥ T^{1-ε_0}.* With ρ = T^{1-ε_0}/8, 4.2(c) and (5.1) give c ≤ (Mρ^{-s})³ρ^{s-κ_0}, so M ≥ cT^{(1-ε_0)(2s+κ_0)/3}. Now g < g_1(s) ≤ 2k/3 (for k = 2 this is 9s²-36s+32 ≤ 0, true on [4/3,8/3]; for k = 3 it is (s-2)(s-4) ≤ 0), and (2s+κ_0)/3 → 2k/3 as κ_0 → 2(k-s). So this case is impossible if ε_0 is small and κ_0 is close to 2(k-s). From now on t < T^{1-ε_0}, and
 ε_1 = ε_0(s-1)/(2s) < ε_0/3, T_1 = T^{1-ε_1}, ε_2 = ε_0/12, ε_3 = ε_2/2, t_+ = T^{ε_2}t.

**Lemma 5.1.** For t ≤ ρ ≤ T^{1-ε_1/2}/16, p, x ∈ B(0,2ρ) and 0 < r ≤ 8ρ:
(5.2) θ(p,r) ≤ Caρ(t/ρ)^{(s+1)/3}(ρ/r)^A; (5.3) ∫_{|x-y|<4ρ}|x-y|^{1-s}dμ(y) ≤ Caρ²(t/ρ)^{(s+1)/3}.
*Proof.* Let t ≤ ρ' ≤ T^{1-ε_1/2}. In 4.1 (R = ρ') the terms with 2·4^iρ' ≤ T/8 are ≤ C4^{-λi}(a4^iρ')²Mρ'^{-κ_0}. The others are ≤ C4^{-λi}(4^iρ')^{s} and sum up to ≤ C(ρ'/T)^{λ-s}T^s ≤ CT^{s-ε_1(λ-s)/2}. As aρ' ≥ at^{s+1}T^{-s} = MT^{-s} ≥ cT^{-s} and ρ'^{-κ_0} ≥ T^{-2}, we may fix λ (depending on ε_1, s) such that this is ≤ C(aρ')²Mρ'^{-κ_0}. So h(ρ') ≤ C(aρ')²Mρ'^{-κ_0} = C(aρ')³(t/ρ')^{s+1}ρ'^{s-κ_0}. With ρ' = 16ρ and 4.2(b) we get (5.2). (5.3) follows from ∫_{|x-y|<4ρ}|x-y|^{1-s}dμ ≤ C∫_0^{8ρ}θ(x,r)dr and A < 1. ∎

**5.2. The local equation.** *There is q ∈ ℝ^d (depending on T) such that for all X ∈ Lip_0(ℝ^d;ℝ^d) with supp X ⊂ B(0,T/16)*
(5.4) ½∬_{B(0,T/8)²}K(x-y)·(X(x)-X(y))dμ(x)dμ(y) = -∫(q+F)·X dμ, F(x) = ∫_{|y|≥T/8}[K(x-y)-K(-y)]dμ(y).
*Moreover |F(x)-𝐀x| ≤ C(a/T)|x|² for |x| ≤ T/16, where 𝐀 = ∫_{|y|≥T/8}|y|^{-s-1}(I-(s+1)ŷŷᵀ)dμ(y), ŷ = y/|y|.*
*Proof.* Let f ∈ Lip_0 be real, supp f ⊂ B(0,T/16), ∫f dμ = 0. In the definition of "reflectionless" let the cut-offs ψ increase to the indicator of B(0,T/8). As ∫f dμ = 0, K(x-y) may be replaced by K(x-y)-K(x) for |x| ≥ T/8, which is O(|x|^{-s-1}); K is odd, and the limit is ½∬_{B(0,T/8)²}K(x-y)(f(x)-f(y))dμdμ+∫fF dμ = 0. For general f the left side is therefore -q∫f dμ with a fixed vector q. Apply this to the components of X and add. The expansion of F is Taylor's formula: DK(-y) = |y|^{-s-1}(I-(s+1)ŷŷᵀ) and |D²K(v)| ≤ C|v|^{-s-2}. ∎

**Lemma 5.2.** |q| ≤ CT^{ε_3}at.
*Proof.* Let ρ_i = 2^it, and let i ≥ 0 be the first index with μ(B(0,2ρ_i)) ≤ T^{ε_3}μ(B(0,ρ_i)). Since c ≤ μ(B(0,t)) and M ≤ CT^s, i ≤ C(s/ε_3). Take X = fe, |e| = 1, f = 1 on B(0,ρ_i), f = 0 off B(0,2ρ_i), with Lipschitz constant 1/ρ_i. The left side of (5.4) is at most ∫_{B(0,2ρ_i)}{ρ_i^{-1}∫_{|x-y|<4ρ_i}|x-y|^{1-s}dμ(y)+∫_{|x-y|≥4ρ_i,|y|<T/8}|x-y|^{-s}dμ(y)}dμ(x) ≤ C(at+Mρ_i^{-s})μ(B(0,2ρ_i)) ≤ Cat·μ(B(0,2ρ_i)), by (5.3); and |F| ≤ Cat on B(0,2ρ_i). So |q|μ(B(0,ρ_i)) ≤ Cat·μ(B(0,2ρ_i)) ≤ CT^{ε_3}at·μ(B(0,ρ_i)). ∎

## 6. The inner cluster is thin

**6.1. Splitting.** For a p-dimensional subspace P, tr_P𝐀 = ∫_{|y|≥T/8}(p-(s+1)|Pŷ|²)|y|^{-s-1}dμ ≥ (p-s-1)a. So the sum of the k+1 smallest eigenvalues α_1 ≤ … ≤ α_d of 𝐀 is ≥ (k-s)a, and α_{k+1} ≥ c_sa, c_s = (k-s)/(k+1) (note k+1 ≤ d). Also |𝐀| ≤ sa. Let η_* ∈ (0,c_s) be a small constant to be fixed in 6.3 (depending on d, s only). Among the d+1 disjoint intervals [η²a,ηa), η = η_*^{2^i}, 0 ≤ i ≤ d, there is one that contains no eigenvalue. Fix this η; it is bounded below by a constant. Let N be the span of the eigenvectors with α ≥ ηa and L_0 = N^⊥ the span of those with α < η²a. Since η²a < c_sa, **dim L_0 ≤ k.** Write x = x_L+x_N. Let b ∈ N with 𝐀b = -q_N; by 5.2
(6.1) (q+𝐀x)_N = 𝐀(x_N-b), |b| ≤ CT^{ε_3}t.

**Lemma 6.1 (small mass in a strong field).** Let B(p,ϱ) ⊂ B(0,T/16), |n| = 1, E_0 > 0, and n·(q+F(x)+∫_{B(0,T/8)∖B(p,ϱ)}K(x-y)dμ(y)) ≥ E_0 for all x ∈ B(p,ϱ/2). There is c_1 = c_1(d,s) > 0 such that δ_0 := μ(B(p,ϱ)) ≤ c_1min{(ϱE_0)^s, ϱ^sE_0} implies μ(B(p,ϱ/4)) = 0.
*Proof.* ϱ_{-1} = ϱ, ϱ_i = ϱ(1/4+2^{-i-2}) for i ≥ 0, m_i = μ(B(p,ϱ_i)). Use X = f_in in (5.4), f_i = 1 on B(p,ϱ_{i+1}), f_i = 0 off B(p,(ϱ_i+ϱ_{i+1})/2), with Lipschitz constant 2^{i+4}/ϱ. The pairs with one point outside B(p,ϱ) give ∫f_in·∫_{B(0,T/8)∖B(p,ϱ)}K(x-y)dμ(y)dμ(x). Hence
 E_0m_{i+1} ≤ ∬|x-y|^{-s}min(1,2^{i+4}|x-y|/ϱ)dμ(y)dμ(x) (|x-p| < (ϱ_i+ϱ_{i+1})/2, y ∈ B(p,ϱ)).
The points y ∈ B(p,ϱ_i) contribute ≤ C2^iϱ^{-1}m_i^{1/s} for each x (as θ ≤ 1); those in B(p,ϱ_l)∖B(p,ϱ_{l+1}), -1 ≤ l < i, have |x-y| ≥ c2^{-l}ϱ and contribute ≤ C2^{ls}ϱ^{-s}m_l. So
 E_0m_{i+1} ≤ Cm_i{2^iϱ^{-1}m_i^{1/s}+ϱ^{-s}Σ_{l<i}2^{ls}m_l}.
If m_l ≤ δ_02^{-2s(l+1)} for l ≤ i, the bracket is ≤ C(ϱ^{-1}δ_0^{1/s}+ϱ^{-s}δ_0) ≤ C(c_1^{1/s}+c_1)E_0, so m_{i+1} ≤ 2^{-2s}m_i if c_1 is small. By induction m_i → 0. ∎ (This is Lemma H1 of `constructor_H.md`, found there independently.)

**[Note of the integrator, 30 December 2026, F1.]** At the start only m_{-1} = δ_0 and m_0 ≤ δ_0 are known, so the hypothesis m_l ≤ δ_02^{-2s(l+1)} fails for l = 0. Read the last two sentences as follows. If m_{-1} = δ_0 and m_l ≤ δ_02^{-2sl} for 0 ≤ l ≤ i, the bracket is ≤ C(ϱ^{-1}δ_0^{1/s}+ϱ^{-s}δ_0) ≤ C(c_1^{1/s}+c_1)E_0, so m_{i+1} ≤ 2^{-2s}m_i if c_1 is small. As m_0 ≤ δ_0, induction gives m_i → 0.


**Lemma 6.2 (rough localization).** For every η' ∈ (0,1) and all large T: |x_N-b| ≤ η'r for all x ∈ supp μ with |x| ≤ r, if t_+ ≤ r ≤ T_1.
*Proof.* Let p ∈ supp μ, |p| ≤ r, |p_N-b| > η'r, n = (p_N-b)/|p_N-b|, ϱ = ηη'r/8. In this proof c, C may depend on η, η'. The eigenvalues of 𝐀 on N lie in [ηa,a]. So on B(p,ϱ), by (6.1), n·(q+𝐀x) = n·𝐀(p_N-b)+n·𝐀(x-p)_N ≥ ηη'ar-aϱ ≥ ηη'ar/2 =: 2E_0, and |F-𝐀x| ≤ Car²/T ≤ E_0 for large T, as r ≤ T_1. So n·(q+F) ≥ E_0 = ηη'ar/4 on B(p,ϱ).
(i) Let I ≥ 1 and ϱ_i = ϱ(1-i/(2I)), 0 ≤ i ≤ I. (5.4) with X = fn, f = 1 on B(p,ϱ_{i+1}), f = 0 off B(p,ϱ_i), Lipschitz constant 2I/ϱ, gives E_0μ(B(p,ϱ_{i+1})) ≤ C_I∫_{B(p,ϱ_i)}{ϱ^{-1}∫_{|x-y|<4r}|x-y|^{1-s}dμ(y)+∫_{|x-y|≥4r,|y|<T/8}|x-y|^{-s}dμ(y)}dμ(x) ≤ C_Iar(t/r)^{(s+1)/3}μ(B(p,ϱ_i)), by (5.3) and Mr^{-s} = ar(t/r)^{s+1}. As t/r ≤ T^{-ε_2}, μ(B(p,ϱ/2)) ≤ (C_IT^{-ε_2(s+1)/3})^IM. So for every Λ_0, μ(B(p,ϱ/2)) ≤ T^{-Λ_0} for large T.
(ii) Apply 6.1 to B(p,ϱ/2). By (5.2), (5.3) and Mr^{-s} ≤ ar(t/r)^{s+1} the field of the charges in B(0,T/8)∖B(p,ϱ/2) is at most Car(t/r)^{(s+1)/3} ≤ E_0/2 on B(p,ϱ/4), and T^{-Λ_0} is smaller than the bound in 6.1 if Λ_0 is large (ar ≥ cT^{-s}, see the proof of 5.1). So μ(B(p,ϱ/8)) = 0, against p ∈ supp μ. ∎

**Proposition 6.3 (thinness).** Let Y(r) = sup{|x_N-b|: x ∈ supp μ, |x| ≤ r}, 0 < r ≤ T/8. Then Y(r) ≤ CT^{ε_1-1}r² for t_+ ≤ r ≤ T_1. In particular supp μ∩B(0,t_+) ⊂ {|x_N| ≤ w}, w = CT^{ε_1+2ε_2-1}t².

*Proof.* Let t_+ ≤ r ≤ T_1/2, Y_2 = Y(2r), Ȳ = sup_{2r≤ρ≤T_1}(2r/ρ)²Y(ρ) ≥ Y_2, S = supp μ∩{|x| ≤ 2r}, m = 8, r' = 2^{-m}r, θ_0 = ½4^{-(m+1)} = 2^{-19}. We show
(6.2) Y(r') ≤ θ_0Ȳ+Cr²/T.
By 6.2 and (6.1), Y_2 ≤ r/8 and |b| ≤ r/8 for large T. Let Y_2 > 0, ℓ = 2^7Y_2²r^{-6}, Ψ(x) = |x_N-b|²-ℓ|x_L|^6. If x ∈ S and |x| ≥ r, then |x_L| ≥ r/2 and Ψ(x) ≤ Y_2²-2Y_2² < 0. Let x_1 ∈ S, |x_1| ≤ r', |x_{1,N}-b| = Y(r'). Then Ψ(x_1) ≥ Y(r')²-2^{7-6m}Y_2², and 2^{7-6m} = 2^{-41} = θ_0²/8. If Ψ(x_1) ≤ 0, (6.2) holds. Otherwise m_Ψ = max_SΨ > 0 is attained only in {|x| < r}. For 0 < c < m_Ψ let f = (Ψ-c)_+ and X = ζf∇Ψ with ζ ∈ C_c^∞(B(0,3r/2)), ζ = 1 on B(0,r). On supp μ, X = f∇Ψ in {|x| ≤ 2r}, and X = 0 for |x| ≥ r. We use (5.4).
(i) *Pairs in B(0,2r)².* Ψ = g_1-g_2 with convex g_1, g_2 and |D²g_2| ≤ 30ℓ(2r)⁴ = CY_2²r^{-2} on B(0,2r). Hence (x-y)·∇Ψ(x) ≥ Ψ(x)-Ψ(y)-CY_2²r^{-2}|x-y|² and (x-y)·∇Ψ(y) ≤ Ψ(x)-Ψ(y)+CY_2²r^{-2}|x-y|². Since f ≥ 0 is a non-decreasing function of Ψ,
 (x-y)·(f(x)∇Ψ(x)-f(y)∇Ψ(y)) ≥ -CY_2²r^{-2}|x-y|²(f(x)+f(y)), x, y ∈ S.
So these pairs contribute ≥ -CY_2²r^{-2}∫f(x)∫_{|x-y|<4r}|x-y|^{1-s}dμ(y)dμ(x) ≥ -CaY_2²(t/r)^{(s+1)/3}∫f dμ to the left side of (5.4), by (5.3).
(ii) *Pairs |x| < r, 2r ≤ |y| < T/8.* ∇Ψ = 2(x_N-b)-6ℓ|x_L|⁴x_L, (x_N-b)·(x-y)_N ≥ -|x_N-b||y_N-b|, 6ℓ|x_L|⁵ ≤ CY_2²/r. So the contribution is ≥ -C∫f(x)∫{Y_2|y_N-b||x-y|^{-s-1}+Y_2²r^{-1}|x-y|^{-s}}dμ(y)dμ(x). If 2^ir ≤ |y| < 2^{i+1}r ≤ T_1, then |y_N-b| ≤ 4^iȲ; as s > 1 these y give ≤ CY_2ȲMr^{-s-1} = CaY_2Ȳ(t/r)^{s+1}. If |y| ≥ T_1/2, |y_N-b| ≤ 2|y| and we get ≤ CY_2MT_1^{-s} = CY_2at^{s+1}T_1^{-s} ≤ CY_2at²/T, because t^{s-1}T^{1-s+sε_1} ≤ T^{-(s-1)ε_0+sε_1} ≤ 1. The last term gives ≤ CY_2²r^{-1}Mr^{-s} = CaY_2²(t/r)^{s+1}.
(iii) *The field.* (q+𝐀x)·∇Ψ = 2(x_N-b)·𝐀(x_N-b)-6ℓ|x_L|⁴x_L·(q+𝐀x_L) ≥ 2ηa|x_N-b|²-C_2Y_2²(η²a+|q|/r) with C_2 = C_2(d,s), since x_L·𝐀x_L ≤ η²a|x_L|²; and |F-𝐀x||∇Ψ| ≤ CaY_2r²/T.
By (5.4) and (i)–(iii), ∫f(x){2ηa|x_N-b|²-C_2Y_2²(η²a+|q|/r)-Ca[Ȳ²(t/r)^{(s+1)/3}+Y_2r²/T]}dμ(x) ≤ 0. So the brace is ≤ 0 at some x_c ∈ S with Ψ(x_c) ≥ c; let c → m_Ψ: it is ≤ 0 at some x_0 ∈ S with Ψ(x_0) = m_Ψ. Since |q|/(ar) ≤ CT^{ε_3}t/r ≤ CT^{-ε_2/2} (5.2),
 Y(r')² ≤ m_Ψ+θ_0²Y_2²/8 ≤ |x_{0,N}-b|²+θ_0²Y_2²/8 ≤ [C_2η/2+C_ηT^{-cε_2}+θ_0²/8]Ȳ²+C_ηȲr²/T.
Now η_* is fixed so small that C_2η_* ≤ θ_0²/4 (η ≤ η_*). For large T the bracket is ≤ 3θ_0²/8, and C_ηȲr²/T ≤ θ_0²Ȳ²/8+Cr⁴/T². This proves (6.2).
(iv) *Iteration.* Let Z(ρ) = Y(ρ)ρ^{-2}, Z̄(ρ) = sup_{ρ≤ρ'≤T_1}Z(ρ'). (6.2) says Z(2^{-m}r) ≤ 4^{m+1}θ_0Z̄(2r)+C/T = ½Z̄(2r)+C/T for t_+ ≤ r ≤ T_1/2. For T_12^{-m-1} ≤ ρ ≤ T_1, Z(ρ) ≤ 2ρ^{-1} ≤ C/T_1. By induction (downwards in ρ) Z̄(ρ) ≤ C/T_1+C/T ≤ CT^{ε_1-1} for ρ ≥ 2^{-m}t_+. This is the first claim. Since 0 ∈ supp μ, |b| ≤ Y(t_+), so |x_N| ≤ 2Y(t_+) for x ∈ supp μ, |x| ≤ t_+. ∎

## 7. A Liouville theorem on ℝ^k

Here k ≥ 2 is an integer, k-1 < s < k, all measures live on ℝ^k, α := k+1-s ∈ (1,2). For 2(k-s) < κ < α put κ' = κ-2(k-s) ∈ (0,2-α). h(·) is defined in Section 3 (with this s and with κ_0 < 2(k-s)).

**Proposition 7.1.** There is κ_0^* < 2(k-s), depending only on k and s, such that the following holds if κ_0^* ≤ κ_0 < 2(k-s), 0 < A < 1 and a' > 0. Let ν be a measure on ℝ^k with
(L1) ν(B(p,r)) ≤ C_1ρ^{-a'}(ρ/r)^Ar^s for |p| ≤ ρ, 0 < r ≤ ρ, ρ ≥ 1; (L2) h(χ_ρν) ≤ C_1ρ^{s-κ_0-3a'} for ρ ≥ 1;
(L3) ½∬K(x-y)·(X(x)-X(y))dν(x)dν(y) = 0 for all X ∈ Lip_0(ℝ^k;ℝ^k).
Then ν = 0. (By (L1) the integral in (L3) converges absolutely.)

*Idea.* On the support the field V = K∗ν vanishes; for smooth densities this means that (-Δ)^{(s+1-k)/2}n = 0 where the density n is positive, and ≤ 0 where n = 0. So n is subharmonic for a fractional Laplacian, and it cannot decay. The work is to prove enough regularity (7.2–7.7) to justify this (7.8). In 7.2–7.6 κ_* ∈ (2(k-s),α) is fixed; it is chosen in 7.7 and depends only on k, s.

**7.1. Notation.** p_σ(x) = (4πσ)^{-k/2}e^{-|x|²/(4σ)}; q_σ = p_σ∗q, also for finite measures. For a finite measure ω with compact support let g(σ) = ‖∇ω_σ‖_{L³(ℝ^k)}, a non-increasing function, and
 a_κ(σ) = σ^{(1-κ'/3)/2}g(σ), I_κ(τ) = ∫_τ^∞a_κ(σ)³dσ/σ, I_κ[q] = ∫_0^∞σ^{(3-κ')/2}‖∇q_σ‖_3³dσ/σ for functions q.
|x|^{1-s} and |x|^{1-s-κ} are positive multiples of the Riesz kernels of orders α and α-κ on ℝ^k, and ∇|x|^{1-σ'} = -(σ'-1)K_{σ'}. So for smooth, rapidly decreasing q, with c_3, c_4 > 0 (K_{s+κ}∗q is a principal value; c_4 is bounded above and below for κ ≤ κ_*),
(7.1) V[q] := K_s∗q = -c_3∫_0^∞v^{α/2-1}∇q_vdv, W[q] := K_{s+κ}∗q = -c_4∫_0^∞v^{(α-κ)/2-1}∇q_vdv.
Let T_κ(q) = ∫_{ℝ^k}V[q]·W[q]q dx.

**7.2. The renormalized positivity.** *Let q ≥ 0 be smooth and rapidly decreasing with its derivatives, κ ∈ (2(k-s),κ_*], and q̃_x(y) = q(y)-q(x). Then*
(7.2) T_κ(q) = ∫Q̃_xq(x)dx+c_6κ'𝓔(q), 𝓔(q) = c(k,κ')∬(q²(x)-q²(y))(q(x)-q(y))|x-y|^{-k-κ'}dxdy ≥ 0,
*where c_6 > 0 and c(k,κ')/κ' > 0 are bounded below for κ ≤ κ_*, and Q̃_x ≥ 0 has the following property: if φ ∈ C_c^∞(0,∞), ∫φ(t)t^{k+κ'/2-1}dt = 0, and Y is a spherical harmonic on S^{k-1}, then*
(7.3) ∫_0^∞|r^{-k}∫φ(|y-x|/r)Y((y-x)/|y-x|)q̃_x(y)dy|²r^{-κ'}dr/r ≤ C(φ,Y)Q̃_x,
*with C(φ,Y) independent of κ ∈ (2(k-s),κ_*] (it depends on φ only through its support and finitely many derivatives).*
*Proof.* Let s' = s+κ, w = (1-s')^{-1}|·|^{1-s'}∗q, so ∇w = W[q], and Q_x = ∫[(y-x)·∇w(y)-(1-κ/2)(w(y)-w(x))]|y-x|^{-s-1}q(y)dy; this converges absolutely, as s < k. As in [Ref, 3.1], ∫Q_xq(x)dx = T_κ(q), because ∫(y-x)|y-x|^{-s-1}q(x)dx = V[q](y) and the second term is antisymmetric. Split q(y) = q̃_x(y)+q(x) in Q_x: Q_x = Q̃_x+q(x)I_x, I_x = ∫[(y-x)·∇w(y)-(1-κ/2)(w(y)-w(x))]|y-x|^{-s-1}dy.
Let w̄(r) be the mean of w(y)-w(x) over |y-x| = r. In polar coordinates and by partial integration (w̄ = O(r²) at 0, w̄ bounded, k-1 < s < k),
 I_x = |S^{k-1}|∫_0^∞[rw̄'-(1-κ/2)w̄]r^{k-s-2}dr = |S^{k-1}|(κ'/2)∫_0^∞w̄(r)r^{k-s-2}dr = (κ'/2)∫(w(y)-w(x))|y-x|^{-s-1}dy.
The last integral is a negative multiple of (-Δ)^{(s+1-k)/2}w(x) (0 < s+1-k < 1), and w is a negative multiple of (-Δ)^{-(α-κ)/2}q. As (s+1-k)-(α-κ) = κ', I_x = c_6κ'(-Δ)^{κ'/2}q(x), c_6 > 0. Multiply by q² and symmetrize: this is the second term in (7.2).
*Proof of (7.3).* Since s' > s+2(k-s) > k, ∫_{|z-x|<R'}(|y-z|^{1-s'}-|x-z|^{1-s'})dz → 0 and the same holds for the gradients; so in w(y)-w(x) and ∇w(y) we may replace q by q̃_x. So Q̃_x is the quadratic form of [Ref, Theorem 4] at the point x for the signed density q̃_x on the plane ℝ^k = ℝ^k×{0} ⊂ ℝ^{k+1}. In ℝ^{k+1} the condition (P) holds (s+κ ≥ (k+1)-3) and s+κ_* < k+1. So [Ref, (3.7)] holds there for the bounded densities ρ_ε(y,y_{k+1}) = q̃_x(y)χ((y-x)/R')ε^{-1}η(y_{k+1}/ε) (η an even bump function with integral 1), with constants that do not depend on κ. Let ε → 0 and R' → ∞. On the left side of (3.7) use Fatou's lemma (|V_r^ψ|²r^{-κ} becomes the integrand of (7.3)). On the right side the forms converge to Q̃_x by dominated convergence: the kernel of the form, symmetrized in y, z (coordinates centred at x), is bounded by
 C|y|^{-s}|z|^{-s'} (|y| ≤ |z|/2), C|y|^{-s-1}|z|^{1-s'} (|z| ≤ |y|/2), C|y|^{-s-1}|y-z|^{1-s'} (otherwise);
|q̃_x(y)| ≤ C min(1,|y-x|); and on ℝ^k×ℝ^k these majorants, multiplied by min(1,|y|)min(1,|z|), are integrable: near the origin because 2k+2-(s+s') = 2-κ' > 0, at infinity because 2k-(s+s') = -κ' < 0, s' > k and s+1 > k, and on the diagonal because s'-1 < k. The majorants decrease with the distances, so the thickening by ε does no harm. ∎

**7.3. Coercivity.** *There is c_7 = c_7(k,s,κ_*) > 0 such that T_κ(q) ≥ c_7I_κ[q] for all κ ∈ (2(k-s),κ_*] and all q as in 7.2.* (The point is the uniformity as κ' → 0.)

For κ' ≥ κ'_1 > 0 this follows from (7.2): (q²(x)-q²(y))(q(x)-q(y)) ≥ |q(x)-q(y)|³, and |∇q_σ(x)|³σ^{3/2} ≤ C∫p_{2σ}(z)|q(x-z)-q(x)|³dz, so I_κ[q] ≤ C𝓔(q)/c(k,κ'). Let now 0 < κ' ≤ 1/4. We use a simplified version of [Ref, 7B, Lemma B]. Let H be Lebesgue measure on ℝ^k, ν^{x,r}(F) = r^{-k}ν(x+rF), 𝓕 the set of f ∈ C²(ℝ^k) with |∂^βf(y)| ≤ (1+|y|)^{-2k-4} for |β| ≤ 2, ‖T‖_* = sup_{f∈𝓕}|∫f dT|, N_ν(x,r) = ∫(1+|y|)^{-2k-4}dν^{x,r}, δ_ν(x,r) = inf_{c≥0}‖ν^{x,r}-cH‖_*. Let ψ_i(u) = φ_i(|u|)Y_i(u/|u|), i ≥ 1, be the functions of [Ref, 5.2] on ℝ^k for the exponent σ = k: ∫φ_i(t)t^{k-1}dt = 0, Y_i runs through an orthonormal basis of spherical harmonics on S^{k-1}, and the φ_i are dense (in C²) among such functions. U_i(x,r) = r^{-k}∫ψ_i((y-x)/r)dν(y).

**Lemma 7.2.** There are N, C such that for 0 ≤ κ' ≤ 1/4 and every measure ν with 𝒲 := ∬_0^∞δ_ν(x,r)²r^{-κ'}(dr/r)dν(x) < ∞: 𝒲 ≤ CΣ_{i≤N}∬_0^∞|U_i(x,r)|²r^{-κ'}(dr/r)dν(x).

*Proof.* Elementary facts: δ_ν(x,λr) ≤ Cδ_ν(x,r) for ½ ≤ λ ≤ 2; if c_i is nearly optimal for (x,2^ir), then |c_i-c_{i+1}| ≤ C[δ_ν(x,2^ir)+δ_ν(x,2^{i+1}r)]; N_ν(x,r) ≤ C(c+‖ν^{x,r}-cH‖_*).
*Good pairs.* (x,r) is good if for all i, j ≥ 0: (g1) δ_ν(x,2^jr) ≤ A_02^{j/2}δ_ν(x,r); (g2) ⨍_{B(x,2^jr)}δ_ν(y,2^{-i}r)²dν(y) ≤ A_0²2^{j+i/2}δ_ν(x,r)². If (g1) fails, δ_ν(x,r)²r^{-κ'} ≤ A_0^{-2}Σ_j2^{-j(1-κ')}δ_ν(x,2^jr)²(2^jr)^{-κ'}; if (g2) fails, δ_ν(x,r)²r^{-κ'} ≤ A_0^{-2}Σ_{i,j}2^{-j-i/2}⨍_{B(x,2^jr)}δ_ν(y,2^{-i}r)²(2^{-i}r)^{-κ'}dν(y). Integrate and use [Ref, (5.2)] (∫_{B(y,r)}dν(x)/ν(B(x,r)) ≤ C): the pairs that are not good contribute ≤ CA_0^{-2}𝒲 ≤ 𝒲/2 if A_0 is fixed large. So it is enough to find N, η_0 with
(7.4) η_0δ_ν(x,r)² ≤ Σ_{i≤N}∫_{1/N}^N{|U_i(x,tr)|²+⨍_{B(x,Nr)}|U_i(y,tr)|²dν(y)}dt/t for all good pairs of all ν.
*Contradiction.* If this fails, then after translation, dilation and multiplication by constants there are ν_n such that (0,1) is good, N_{ν_n}(0,1) = 1 and (7.4) fails with N = n, η_0 = n^{-k-3}. Let δ_n = δ_{ν_n}(0,1) > 0, c_n nearly optimal. By (g1), for T' = 2^j ≥ 1: ‖(ν_n)^{0,T'}-c_nH‖_* ≤ CT'^{1/2}δ_n and ν_n(B(0,T')) ≤ CT'^{k+1/2}. So for fixed i, R': ∫_{B(0,R')}∫_{1/n}^n|U_i(y,t)|²(dt/t)dν_n(y) = o(δ_n²); and by (g2) ∫_{B(0,R')}δ_{ν_n}(y,2^{-i})²dν_n(y) ≤ C_{R'}2^{i/2}δ_n².
*δ_n → 0.* Otherwise (subsequence) δ_n ≥ c and ν_n → λ weakly, N_λ(0,1) = 1. λ has no atoms: ∫_{B(0,R')}N_{ν_n}(y,2^{-i})dν_n(y) ≤ C_{R'}2^{i/4}·(1+i), while an atom of mass a_0 would make this ≥ c2^{ki}a_0² for large n. All U_i of λ vanish on supp λ×(0,∞). By [Ref, 5.1] with σ = k, λ = cH. As the tails are uniformly small and 𝓕 is equicontinuous, δ_{ν_n}(0,1) → 0, a contradiction.
*Linearization.* So δ_n → 0 and c_n → c_∞ > 0. Let T_n = δ_n^{-1}(ν_n-c_nH), ‖T_n‖_* ≤ 2; T_n → T_∞ in the sense of distributions, uniformly on bounded subsets of C³ with fixed support. U_i(y,t) = δ_nt^{-k}⟨T_n,ψ_i((·-y)/t)⟩ for ν_n, since ∫ψ_i dH = 0. As ν_n → c_∞H, we get ⟨T_∞,ψ_i((·-y)/t)⟩ = 0 for all y ∈ ℝ^k, t > 0, i. By density this holds for all ψ = φ(|u|)Y(u/|u|) with ∫φt^{k-1}dt = 0. With Y = 1: T_∞∗Φ is the same for all radial Φ ∈ C_c^∞(ℝ^k∖0) with integral 1; so T_∞ is smooth. With Y of degree 1: the first moments of T_∞ on the spheres |z-y| = r do not depend on r, so they vanish, and ∇T_∞(y) = 0. So T_∞ = ϱ_0 is constant.
*Conclusion.* We show sup_{f∈𝓕}|⟨T_n-ϱ_0,f⟩| → 0; then δ_n ≤ ‖ν_n-(c_n+δ_nϱ_0)H‖_* = o(δ_n), a contradiction. The part of f in {|y| ~ T' = 2^j} contributes ≤ CT'^{k-(2k+4)+2+1/2}, a small tail. So let f have support in B(0,R'), and let f^t be its mollification at a small scale t = 2^{-n_0}. For fixed t, ⟨T_n-ϱ_0,f^t⟩ → 0 uniformly. The rest e = f-f^t satisfies |∂^βe| ≤ C_{R'}t^{2-|β|}, |β| ≤ 2. Split e = Σe_p with supp e_p ⊂ B(p,t), p in a lattice of mesh ct. For y ∈ B(p,8t)∩supp ν_n, |⟨ν_n-c_nH,e_p⟩| ≤ C_{R'}t^{k+2}‖(ν_n)^{y,t}-c_nH‖_* ≤ C_{R'}t^{k+2}{Σ_{i≤n_0}δ_{ν_n}(y,2^{-i})+δ_n}. Take the mean over y ∈ B(p,8t) with respect to ν_n (its mass is ≥ c c_∞t^k for large n) and sum over p: |⟨T_n,e⟩| ≤ C_{R'}t²δ_n^{-1}∫_{B(0,2R')}{Σ_{i≤n_0}δ_{ν_n}(y,2^{-i})+δ_n}dν_n(y) ≤ C_{R'}t²·t^{-1/4} for large n. Let n → ∞, then t → 0. ∎

*Proof of 7.3 for 0 < κ' ≤ 1/4.* Let ν = q dx. 𝒲 < ∞, because δ_ν(x,r) ≤ C(q)min(r,r^{-k}) and κ' < 2. Fix φ_0 ∈ C_c^∞((½,2)), φ_0 ≥ 0, φ_0 ≠ 0, and let φ_i^κ = φ_i-λ_iφ_0 with ∫φ_i^κ(t)t^{k+κ'/2-1}dt = 0; then |λ_i| ≤ C_iκ'. As ∫ψ_i dH = 0, U_i(x,r) = r^{-k}∫ψ_i((y-x)/r)q̃_x(y)dy, so by (7.3) for φ_i^κ, Y_i
 Σ_{i≤N}∬_0^∞|U_i(x,r)|²r^{-κ'}(dr/r)q(x)dx ≤ C∫Q̃_xq(x)dx+Cκ'²∫q(x)∫_0^∞(r^{-k}∫_{|y-x|<2r}|q̃_x(y)|dy)²r^{-κ'}(dr/r)dx.
By the Cauchy–Schwarz inequality the last term is ≤ Cκ'²∬q(x)|q(y)-q(x)|²|x-y|^{-k-κ'}dxdy ≤ Cκ'𝓔(q) (recall c(k,κ') ≥ cκ'). So by (7.2) and Lemma 7.2, 𝒲 ≤ CT_κ(q) with C independent of κ.
Finally I_κ[q] ≤ C𝒲: for all x, y, σ, √σ∇q_σ(x) = ∫√σ∇p_σ(x-z)(q(z)-c)dz for every c, and the function u ↦ (∇p_1)((x-y)/√σ-u) is in C(1+|x-y|/√σ)^{2k+4}𝓕; so √σ|∇q_σ(x)| ≤ C(1+|x-y|/√σ)^{2k+4}δ_ν(y,√σ). Also √σ|∇q_σ| ≤ Cq_{2σ}. Hence
 σ^{3/2}∫|∇q_σ|³dx ≤ C∬p_{2σ}(x-y)σ|∇q_σ(x)|²dx q(y)dy ≤ C∫δ_ν(y,√σ)²q(y)dy.
Multiply by σ^{-κ'/2} and integrate with respect to dσ/σ. ∎

**7.4. The commutator.** Let ω be a finite measure with compact support on ℝ^k and ω(B(x,r)) ≤ Cr^{s-A} for r ≤ 1, A < 1. Then ⟨𝒱,X⟩ := ½∬K(x-y)·(X(x)-X(y))dω(x)dω(y) converges absolutely for Lipschitz X. *For τ > 0 and κ ∈ (2(k-s),κ_*]*
(7.5) T_κ(ω_τ) ≤ ⟨𝒱,W[ω_{2τ}]⟩+C_8∫_0^∞ϖ(σ/τ)a_κ(σ)³dσ/σ, ϖ(u) = min(u,1/u)^{c_9},
*where C_8, c_9 > 0 depend only on k, s, κ_*.*
*Proof.* Put V_σ = V[ω_σ] = e^{σΔ}V[ω]. For a bounded smooth field X with bounded derivatives and 0 < δ < τ, d/du e^{(τ-u)Δ}(ω_uV_u) = -2e^{(τ-u)Δ}(∂_iω_u∂_iV_u). Integrate over (δ,τ) and pair with X. As δ → 0, ∫ω_δV_δ·e^{(τ-δ)Δ}X dx → ⟨𝒱,e^{τΔ}X⟩ (write the left side as a symmetrized double integral; |x-y|^{1-s} is uniformly integrable for ω_δ⊗ω_δ near the diagonal since A < 1). So
(7.6) ∫ω_τV_τ·X dx = ⟨𝒱,e^{τΔ}X⟩-2∫_0^τ∫(∂_iω_u∂_iV_u)·e^{(τ-u)Δ}X dxdu.
Take X = W[ω_τ]; then e^{(τ-u)Δ}X = W[ω_{2τ-u}]. By (7.1), ‖D²ω_{2v}‖_3 ≤ Cv^{-1/2}g(v) and the monotonicity of g,
 ‖∇V_u‖_3 ≤ C∫_{u/4}^∞v^{(α-1)/2}g(v)dv/v, ‖W[ω_{2τ-u}]‖_3 ≤ C∫_{τ/2}^∞v^{(α-κ)/2}g(v)dv/v (0 < u < τ).
Now g(v) = v^{-m_2}a_κ(v), v^{(α-1)/2}g(v) = v^{-m_1}a_κ(v), v^{(α-κ)/2}g(v) = v^{-m_3}a_κ(v) with m_2 = ½-κ'/6, m_1 = (2-α)/2-κ'/6 ≥ (2-α)/3 > 0 and m_3 = (α-1)/2+κ'/3 > 0 (use α-κ = 2-α-κ'), and m_1+m_2+m_3 = 1. So the last term in (7.6) is at most
 C∫_0^τ∫_{u/4}^∞∫_{τ/2}^∞(u/v)^{m_1}(u/v')^{m_3}a_κ(u)a_κ(v)a_κ(v')(dv'/v')(dv/v)(du/u).
Since v' ≥ τ/2 ≥ u/2, the weight is ≤ C(u/τ)^{m_3/2}(u/v)^{m_1}(τ/v')^{m_3/2}. Use a_κ(u)a_κ(v)a_κ(v') ≤ a_κ(u)³+a_κ(v)³+a_κ(v')³ and integrate over the two other variables. ∎

**7.5. The boundary term.** From now on ν is as in Proposition 7.1, ω = χν, ζ := (2(k-s)-κ_0)/6, and we assume ζ < min{(α-κ_*)/8,(k-s)/4,1/8}. C may depend on k, s, κ_*, κ_0, a', A, C_1. *Then |⟨𝒱,W[ω_{2τ}]⟩| ≤ C_{10} for 0 < τ ≤ 1 and κ ∈ (2(k-s),κ_*].*
*Proof.* (a) *⟨𝒱,X⟩ = ∫X·V^χdω with V^χ(x) = ∫K(x-y)(χ(y)-χ(x))dν(y).* Subtract (L3) for χ²X from ⟨𝒱,X⟩ and use χ(x)χ(y)(X(x)-X(y))-(χ²X)(x)+(χ²X)(y) = -(χ(x)-χ(y))(χ(x)X(x)+χ(y)X(y)) and the oddness of K.
(b) *Bounds.* By (L1), V^χ is bounded and continuous on ℝ^k (near part ∫_{|x-y|<1}|x-y|^{1-s}dν, far part Σ_i2^{-is}ν(B(0,2^{i+3})) ≤ CΣ2^{-ia'}). Next, ‖ω_σ‖_3 ≤ Cσ^{-ζ} for σ ≤ 1, and the same holds for χ_{16}ν: ∫ω_σ³dx = ∬p_σ(x-y)ω_σ(x)²dxdω(y) ≤ CΣ_le^{-c4^l}∫(σ^{-k/2}ω(B(y,2^l√σ)))²dω(y), and by (L2) ∫(r^{-s}ω(B(y,r)))²dω(y) ≤ Cr^{κ_0}; so the sum is ≤ Cσ^{s-k+κ_0/2} = Cσ^{-3ζ}. Hence g(σ) ≤ Cσ^{-1/2-ζ} for σ ≤ 1. Finally ‖∇V^χ‖_{L³(ℝ^k)} ≤ C: for |x| ≥ 4, |∇V^χ(x)| ≤ C|x|^{-s-1}; for |x| ≤ 4, |∇V^χ(x)| ≤ C+C∫_{|x-y|≤12}|x-y|^{-s}dν(y), and |v|^{-s}1_{|v|≤12} ≤ C∫_0^Cσ^{(k-s)/2}p_σ(v)dσ/σ, so the L³-norm of the last integral on B(0,4) is ≤ C∫_0^Cσ^{(k-s)/2}‖(χ_{16}ν)_σ‖_3dσ/σ ≤ C, as ζ < (k-s)/2.
(c) *|∫V^χ·∇ω_{2σ}dω| ≤ Cσ^{-2ζ} for σ ≤ 1.* Let Z = V^χω. As in (7.6), Z_σ = V^χ_σω_σ+2∫_0^σe^{(σ-u)Δ}(∂_iV^χ_u∂_iω_u)du. So
 ∫V^χ·∇ω_{2σ}dω = ∫Z_σ·∇ω_σdx = -½∫(div V^χ_σ)ω_σ²dx+2∫_0^σ∫(∂_iV^χ_u∂_iω_u)·∇ω_{2σ-u}dxdu,
which is ≤ C‖∇V^χ‖_3(‖ω_σ‖_3²+g(σ)∫_0^σg(u)du) ≤ Cσ^{-2ζ}. For σ ≥ 1 the integral is ≤ C‖∇ω_{2σ}‖_∞ ≤ Cσ^{-(k+1)/2}.
(d) By (a) and (7.1), ⟨𝒱,W[ω_{2τ}]⟩ = -c_4∫_0^∞v^{(α-κ)/2-1}(∫V^χ·∇ω_{2τ+v}dω)dv, and 2ζ < (α-κ)/2 < (k+1)/2. ∎

**7.6. Regularity.** *If in addition ζ < γ_0/6, where γ_0 = γ_0(k,s,κ_*) > 0 is defined below, then I_{κ_*}(0) ≤ C for ω = χν.*
*Proof.* I_κ[ω_τ] = ∫_0^∞σ^{(3-κ')/2}g(σ+τ)³dσ/σ ≥ cI_κ(2τ). So 7.3, (7.5) and 7.5 give for κ ∈ (2(k-s),κ_*], 0 < τ ≤ 1:
(7.7) I_κ(2τ) ≤ C_{11}Θ_κ(τ)+C_{12}, Θ_κ(τ) = ∫_0^∞ϖ(σ/τ)a_κ(σ)³dσ/σ, where C_{11} depends only on k, s, κ_*.
*Absorption. There is γ_0 ∈ (0,c_9/2], depending only on k, s, κ_*, such that ∫_0^1σ^{γ_0}a_κ(σ)³dσ/σ < ∞ implies I_κ(0) ≤ C_{12}.* First, a_κ(σ)³ = O(σ^{-k-κ'/2}) for σ → ∞, so I_κ(τ) < ∞ for τ > 0. Suppose I_κ(0) = ∞. Then there is τ_2 ∈ (0,1) with I_κ(2τ) ≥ 2C_{12}, hence I_κ(2τ) ≤ 2C_{11}Θ_κ(τ), for τ ≤ τ_2. Multiply by τ^{γ_0} and integrate over (0,τ_2) with respect to dτ/τ. The left side becomes γ_0^{-1}𝒳, 𝒳 = ∫_0^∞min(σ/2,τ_2)^{γ_0}a_κ(σ)³dσ/σ ∈ (0,∞), and the right side is ≤ 2C_{11}C(c_9)𝒳, since ∫_0^{τ_2}τ^{γ_0}ϖ(σ/τ)dτ/τ ≤ C(c_9)min(σ/2,τ_2)^{γ_0}. This is impossible if γ_0 is small. So I_κ(0) < ∞. Then ∫_0^1Θ_κ(τ)dτ/τ ≤ CI_κ(0) < ∞, so Θ_κ(τ_j) → 0 for some τ_j → 0, and (7.7) gives I_κ(0) ≤ C_{12}.
*Induction.* By 7.5(b), σ^{γ_0}a_κ(σ)³ ≤ Cσ^{γ_0-κ'/2-3ζ}, which is integrable at 0 for dσ/σ if κ' ≤ γ_0. So I_κ(0) < ∞ for κ' ≤ min(γ_0,κ_*'), κ_*' = κ_*-2(k-s). If I_κ(0) < ∞ and κ' < κ̄' ≤ κ'+2γ_0, then σ^{γ_0}a_{κ̄}(σ)³ ≤ a_κ(σ)³ for σ ≤ 1, so I_{κ̄}(0) < ∞. After finitely many steps κ_* is reached, and I_{κ_*}(0) ≤ C_{12}. ∎

**7.7. The end point.** Put 2β = 2-α = s+1-k ∈ (0,1), a_e(σ) = σ^{(1-2β/3)/2}g(σ), I_e(τ) = ∫_τ^∞a_e(σ)³dσ/σ, Θ_e(τ) = ∫_0^∞ϖ(σ/τ)a_e(σ)³dσ/σ (with a suitable exponent in ϖ). *If κ_* is close enough to α and κ_0 close enough to 2(k-s) (both depending only on k, s), then I_e(0) < ∞ for ω = χν.*
*Proof.* Since I_{κ_*}(0) < ∞ (7.6), for σ ≤ 1: g(σ) ≤ Cσ^{-1/2+κ_*'/6}, hence ‖ω_σ‖_3 ≤ ‖ω_1‖_3+C∫_σ^1u^{-1/2}g(u/2)du ≤ C; so ω has a density in L³. From (7.1), div V[q] = c_1(-Δ)^βq with c_1 > 0; explicitly, for smooth q,
(7.8) div V[q](x) = (s+1-k)∫(q(x)-q(y))|x-y|^{-s-1}dy (note s+1 = k+2β).
Take X = ∇ω_τ in (7.6). The left side is ½∫V_τ·∇(ω_τ²) = -½∫ω_τ²div V_τ. So
 ½∫ω_τ²div V_τdx = -⟨𝒱,∇ω_{2τ}⟩+2∫_0^τ∫(∂_iω_u∂_iV_u)·∇ω_{2τ-u}dxdu.
By (7.8) the left side is a positive multiple of ∬(ω_τ²(x)-ω_τ²(y))(ω_τ(x)-ω_τ(y))|x-y|^{-s-1}dxdy ≥ ∬|ω_τ(x)-ω_τ(y)|³|x-y|^{-k-2β}dxdy ≥ cI_e(2τ) (as at the beginning of 7.3). The last term is ≤ CΘ_e(τ): this is the computation of 7.4 with κ' = 2β, m_1 = 2β/3, m_2 = ½-β/3 and ‖∇ω_{2τ-u}‖_3 ≤ g(τ) in place of the bound for W; the weight is (u/v)^{m_1}(u/τ)^{m_2}, 1-m_1-2m_2 = 0. By 7.5(a), (c) and the better bounds for g and ‖ω_σ‖_3, |⟨𝒱,∇ω_{2τ}⟩| = |∫V^χ·∇ω_{2τ}dω| ≤ C for τ ≤ 1. So I_e(2τ) ≤ C_{13}Θ_e(τ)+C, C_{13} = C_{13}(k,s), and the absorption argument of 7.6 gives γ_1 = γ_1(k,s) > 0 such that ∫_0^1σ^{γ_1}a_e(σ)³dσ/σ < ∞ implies I_e(0) < ∞. Choose κ_* with 2β-κ_*' ≤ 2γ_1; then σ^{γ_1}a_e(σ)³ ≤ a_{κ_*}(σ)³ for σ ≤ 1, and I_{κ_*}(0) < ∞. This fixes κ_*, then κ_0^* by 7.5 and 7.6. ∎

**7.8. The density is subharmonic.** By 7.7 (applied to ν^ρ(F) = ρ^{a'-s}ν(ρF), ρ ≥ 1, which satisfies (L1)–(L3) with the same constants) ν has a density n ∈ L³_loc(ℝ^k), n ≥ 0. *For all 0 ≤ φ ∈ C_c^∞(ℝ^k):*
(7.9) ∫n(y)𝓛φ(y)dy ≤ 0, 𝓛φ(y) = ∫(φ(y)-φ(x))|x-y|^{-s-1}dx.
*Proof.* By scaling let supp φ ⊂ B(0,1). ω = χν has the density n_1 = χn. V := V[ω] = K_s∗n_1 ∈ L³_loc, and ⟨𝒱,X⟩ = ∫X·V n_1dx; so by 7.5(a) V = V^χ almost everywhere on {n_1 > 0}. Let G ∈ C^∞(ℝ) be non-decreasing, G = 0 on (-∞,½], G = 1 on [1,∞), G_δ(q) = G(q/δ), Γ_δ'(q) = G_δ'(q)/q. Use X = φ∇Γ_δ(ω_τ) in (7.6); so ω_τX = φ∇G_δ(ω_τ) and |X| ≤ C_δ|∇ω_τ|. The left side is -∫G_δ(ω_τ)(φdiv V_τ+∇φ·V_τ)dx. The commutator is ≤ C_δΘ_e(τ), as in 7.7. By 7.5(a) and the formula for Z_σ in 7.5(c), ⟨𝒱,e^{τΔ}X⟩ = ∫(V^χω)_τ·X dx = -∫G_δ(ω_τ)(φdiv V^χ_τ+∇φ·V^χ_τ)dx+O_δ(g(τ)∫_0^τg(u)du). Since I_e(0) < ∞, there are τ_j → 0 with Θ_e(τ_j) → 0; also g(τ)∫_0^τg du → 0. As ω_τ → n_1 a.e. and in L³, V_τ → V in L³_loc, V^χ_τ → V^χ uniformly, div V^χ_τ → div V^χ in L³, and V = V^χ where G_δ(n_1) ≠ 0,
 lim_j∫φG_δ(ω_{τ_j})div V_{τ_j}dx = ∫φG_δ(n_1)div V^χdx.
By (7.8) the integral on the left is ½(s+1-k)∬{φ(x)[G_δ(ω_τ(x))-G_δ(ω_τ(y))]+(φ(x)-φ(y))G_δ(ω_τ(y))}(ω_τ(x)-ω_τ(y))|x-y|^{-s-1}dxdy. The first part of the integrand is ≥ 0 (Fatou), the second is ≤ C min(1,|x-y|)|ω_τ(x)-ω_τ(y)||x-y|^{-k-2β}, 2β < 1, and converges in L¹. On supp φ, div V^χ(x) = (s+1-k)∫|x-y|^{-s-1}(1-χ(y))n(y)dy ≥ 0. So we may let τ_j → 0 and then δ → 0 (again Fatou for the first part), G_δ → 1_{(0,∞)}:
 ½∬[φ(x)1_{n_1(x)>0}-φ(y)1_{n_1(y)>0}](n_1(x)-n_1(y))|x-y|^{-s-1}dxdy ≤ ∫φ(x)∫|x-y|^{-s-1}(1-χ(y))n(y)dydx.
The bracket times (n_1(x)-n_1(y)) is ≥ (φ(x)-φ(y))(n_1(x)-n_1(y)): this is clear if both values of n_1 are positive or both are 0, and if n_1(x) > 0 = n_1(y) it says φ(x) ≥ φ(x)-φ(y). So ∫n_1𝓛φ ≤ ∫φ(x)∫|x-y|^{-s-1}(1-χ(y))n(y)dydx = -∫(1-χ)n𝓛φ, since φ = 0 on {χ < 1}. This is (7.9). ∎

**7.9. End of the proof of Proposition 7.1.** Let n_ε = n∗φ_ε be a mollification. By (7.9) 𝓛n_ε ≤ 0 on ℝ^k, that is, (-Δ)^βn_ε ≤ 0, 0 < β < 1/2; and ∫n_ε(y)(1+|y|)^{-k-2β}dy < ∞. By the mean value inequality for such functions (N. S. Landkof, *Foundations of Modern Potential Theory*, Chapter I, § 6) n_ε(p) ≤ ∫P_R(y)n_ε(p+y)dy with P_R(y) = c R^{2β}(|y|²-R²)^{-β}|y|^{-k}1_{|y|>R}. Take the mean over R ∈ [R_0,2R_0]: n_ε(p) ≤ C∫_{|y|>R_0}R_0^{2β}|y|^{-k-2β}n_ε(p+y)dy ≤ CΣ_i2^{-2βi}(2^iR_0)^{-k}ν(B(0,2^{i+2}R_0)) ≤ CR_0^{s-a'-k} for R_0 ≥ 1+|p|, by (L1). Let R_0 → ∞: n_ε = 0. So ν = 0. ∎

## 8. Compactness and end of the proof of Theorem G

**8.1. Choice of the parameters.** Let g < g_1(s). Choose a' > 0 small, κ_0 ∈ [κ_0^*(k,s),2(k-s)) close to 2(k-s), so that also A < 1, and ε_0 > 0 small. In Sections 4–6 κ_0 was arbitrary. Put h_+ = T^{ε_1+3ε_2-1}t². As t < T^{1-ε_0}, h_+ ≤ T^{-ε_0/4}t. By 4.2(c) and (5.1) at ρ = t, c ≤ C(at)³t^{s-κ_0} ≤ CT^{-3}t^{3+s-κ_0}; as s < 3 this gives t²/T ≥ T^c, so h_+ → ∞.

**Proposition 8.1.** For every ε_4 > 0 and all large T (of the sequence in 5.1): 𝔇(h_+) ≤ T^{ε_4}at(t/h_+)^{a'}.
*Proof.* Suppose that this fails for T = T_j → ∞ (all quantities depend on j). Let r_j ∈ [h_+,t] be such that 𝔇(r)r^{a'} ≤ 2𝔇(r_j)r_j^{a'} for all r ∈ [h_+,t]. Then 2𝔇(r_j)r_j^{a'} ≥ T^{ε_4}at^{1+a'}, while 𝔇(r_j) ≤ CMr_j^{-s} = Cat(t/r_j)^s by (5.1). So J_j := t/r_j → ∞. Let ν_j(F) = μ(r_jF)/(r_j^s𝔇(r_j)). For 1 ≤ ρ ≤ J_j we have 𝔇(ρr_j) ≤ 2ρ^{-a'}𝔇(r_j), hence by 4.2(b), 4.2(a), (4.1):
(8.1) ν_j(B(p,r)) ≤ Cρ^{-a'}(ρ/r)^Ar^s (|p| ≤ ρ, 0 < r ≤ ρ); h(χ_ρν_j) ≤ Cρ^{s-κ_0-3a'}; ∫_{|y|≥ρ}|y|^{-s-1}dν_j ≤ Cρ^{-1-a'}.

**[Note of the integrator, 30 December 2026, F5.]** For |p| = ρ use 4.2(b) at the radius 2ρr_j.

There is a fixed ρ_0 with ν_j(B(0,ρ_0)) ≥ c > 0: Σ_{i≥i_0}2^{-i}θ(0,2^ir_j) = 2^{-i_0}𝔇(2^{i_0}r_j) ≤ 2^{1-i_0(1+a')}𝔇(r_j) ≤ ½𝔇(r_j) for a suitable fixed i_0, so θ(0,2^ir_j) ≥ c𝔇(r_j) for some i < i_0.
By 6.3 and 6.1, after a rotation supp ν_j∩B(0,J_j) ⊂ {|x''| ≤ w/r_j}, x = (x',x'') ∈ ℝ^k×ℝ^{d-k}, and w/r_j ≤ w/h_+ ≤ CT^{-ε_2} → 0. (L_0 is contained in a k-dimensional subspace, which we rotate to ℝ^k×{0}; rotations preserve the reflectionless property.) So a subsequence of ν_j converges weakly to a measure ν on ℝ^k, ν(closure of B(0,ρ_0)) ≥ c. (L1) follows from (8.1). (L2) also, because h(ν) = (2s+κ_0)^{-1}∭max(|x-y|,|x-z|)^{-2s-κ_0}dν³ is lower semicontinuous.
(L3): Let X ∈ Lip_0(ℝ^k;ℝ^k), supp X ⊂ B(0,ρ_1), and X̂(x',x'') = X(x')χ(x''). The derivation of (5.4) works for every radius instead of T/8. With the radius nr_j, 4ρ_1+8 ≤ n ≤ J_j, it gives after scaling

**[Note of the integrator, 30 December 2026, F4.]** Here χ is the cut-off function on ℝ^{d-k}.

 ½∬_{B(0,n)²}K(x-y)·(X̂(x)-X̂(y))dν_jdν_j = -∫(q_j^n+F_j^n)·X̂dν_j, |F_j^n| ≤ Cρ_1n^{-1-a'} on supp X̂∩supp ν_j.
By (8.1), ∫_{|x-y|<τ}|x-y|^{1-s}dν_j(y) ≤ Cτ^{1-A} (τ ≤ 1, |x| ≤ ρ_1) and Σ_i2^{-is}ν_j(B(0,2^i)) ≤ C. So the left side is bounded uniformly in j, n, and the q_j^n are bounded (take X = fe with ∫f dν > 0). Let j → ∞ (n outside a countable set), then n → ∞: there is q ∈ ℝ^k with ½∬K(x-y)·(X(x)-X(y))dνdν = -q·∫X dν for all X. Take X = f_Re, f_R = 1 on B(0,R), f_R = 0 off B(0,2R), with Lipschitz constant 1/R, R ≥ 1. By (L1) the left side is ≤ CR^{-a'}ν(B(0,2R)). There are arbitrarily large R with 0 < ν(B(0,2R)) ≤ 2^{s+1}ν(B(0,R)). So |q| ≤ CR^{-a'} for these R, and q = 0.
By Proposition 7.1 ν = 0, a contradiction. ∎

**8.2. End.** By 4.2(c) at the radius h_+ and 8.1, c ≤ C𝔇(h_+)³h_+^{s-κ_0} ≤ CT^{3ε_4}(at)³(t/h_+)^{3a'}h_+^{s-κ_0}. Here s-κ_0 > 0 (as 2(k-s) ≤ s for the s of the theorem), t/h_+ ≤ T/t and h_+ ≤ T^{ε_0}t²/T. So
(8.2) (at)³(T/t)^{3a'}(t²/T)^{s-κ_0} ≥ cT^{-C(ε_0+ε_4)}.
Write M = T^{g'}, t = T^τ, a = Mt^{-s-1}. Then g' ≤ g+o(1), and a ≤ C/T means τ ≥ (g'+1)/(s+1)-o(1). (8.2) says E(τ) := 3(g'-sτ)+3a'(1-τ)+(s-κ_0)(2τ-1) ≥ -C(ε_0+ε_4)-o(1). E is decreasing in τ, so E((g'+1)/(s+1)) ≥ -C(ε_0+ε_4)-o(1), that is
 (2g'+1-s)(s-κ_0)-3(1-a')(s-g') ≥ -C(ε_0+ε_4)-o(1), g' ≥ [3(1-a')s+(s-κ_0)(s-1)]/[3(1-a')+2(s-κ_0)]-C(ε_0+ε_4)-o(1).
As a' → 0 and κ_0 → 2(k-s) the fraction tends to [3s+(3s-2k)(s-1)]/[3+2(3s-2k)], which is g_1(s) for k = 2, 3. So for a suitable choice of the parameters g' > g+c for large T, a contradiction. This proves lim R^{-g}μ(B(0,R)) = ∞ for every g < g_1(s). ∎

## 9. Remarks

**9.1. Extension.** The hypothesis s < 3 was used only for: condition (P) of [Ref]; A < 1, that is s-2k/3 < 1; t²/T → ∞ in 8.1 (3-s+2(k-s) > 0, the same condition); and 2(k-s) ≤ s. Section 7 holds for all k-1 < s < k (in ℝ^{k+1} the condition (P) is always satisfied). So the theorem holds, with g_1(s) = [3s+(3s-2k)(s-1)]/[3+2(3s-2k)] and 2g_1(s)-s = (4k-3s)/(3+6s-4k) > 0, for all non-integer s ≥ 3/2 with s < 1+2k/3 for which (P) holds.

**9.2. What is new and what is known.** The cubic identity and its positivity are from [Ref] (Theorem 4), as is the method of removing small scales. New: the estimate at every scale with the far field (4.1), the thinness of the inner cluster (6.3; the algebraic part, k+1 smallest eigenvalues, goes back to item (3) of the sheet), the renormalized positivity inside a k-plane (7.2), and the Liouville theorem (7.1). The hint that the cluster is nearly flat, so that a problem of codimension ≤ 1 remains, came from the author of `constructor_H.md` in this folder.

**[Note of the integrator, 30 December 2026, F2.]** For nice measures, that is A = 0 in (L1), Proposition 7.1 is known: B. Jaye, F. Nazarov, J. Eur. Math. Soc. 21 (2019), Proposition 3.3 (s ∈ (k-1,k) in ℝ^k). New is that only the weaker bound (ρ/r)^Ar^s at small scales is assumed.

