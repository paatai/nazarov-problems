Curated by Paata Ivanisvili

# N055-G2: second blind reconstruction (s = 2, all large radii, d >= 4)

Started: 30 December 2026, 03:36 AM PT. Input: EX/blind_inputs/n055_G2_blind_statements.md (md5 056985e919b7f4d04d6b27ebf1706e0e; level 2: steps stated without proofs). Used: my reports EX/n055_R_blind_reconstruction.md ([B1]), EX/n055_R2_blind_reconstruction.md ([B2]), EX/n055_R3_blind_reconstruction.md ([B3]), constructor_G.md ([G]), reflectionless-square-function/constructor_A.md ([Ref]), the source named in the input (targets/riesz-s2-sequence), the sheet of N055. None of the files excluded by the task was opened.

| Statement | Verdict | Level |
|---|---|---|
| Theorem G2 | **PROVED** (Section 7) | 2 |
| Step 1 (cubic estimate, effective field) | **PROVED** (Section 2), all R <= T^{1-ε'} | 2 |
| Step 2 (small gain) | **PROVED** (Section 3) | 2 |
| Step 3 (two levels) | **PROVED** (Section 4), for ε_* < 1/10, ε_1 <= ε_*/20 | 2 |
| Step 4 (Liouville theorem, k >= 2) | **PROVED** (Section 5); A_1 < 1 needed only to exclude atoms | 2 |
| Step 5 (end) | **PROVED** (Section 6) | 2 |

## 1. Conventions

s = 2, K(v) = v|v|^{-3} on R^d, d >= 4; K_δ(v) = v max(|v|,δ)^{-3}. After multiplication by a constant μ is 1-nice: θ <= 1. 0 in supp μ. χ_R(y) = min{1,max{0,2-|y|/R}}. T is a large radius (T >= T_0, T_0 may depend on μ and on the small parameters). [S2] = targets/riesz-s2-sequence/constructor_S2.md. The local equation ([G, 5.2], [B1, (4.1)]): there is q in R^d such that for X in Lip_0(R^d;R^d), supp X ⊂ B(0,T/16),
(1.1) ½∬_{B(0,T/8)²}K(x-y)·(X(x)-X(y))dμdμ = -∫(q+F)·X dμ, F(x) = ∫_{|y|>=T/8}[K(x-y)-K(-y)]dμ(y), F(0) = 0, |F| <= C.
q+F is "the field of the charges in {|y| >= T/8}". As 0 in supp μ and F(0) = 0, the hypothesis of Step 1 says (with 2𝔣 for 𝔣)
(1.2) |F(x)| <= 𝔣(R) for x in supp μ∩B(0,2R), R <= T/32; 𝔣 non-decreasing, 𝔣(λr) <= Cλ²𝔣(r) for λ >= 1.
𝔇^e(r) = Σ_{j>=0,2^jr<=T/4}2^{-j}θ(0,2^jr)+(r/T)θ(0,T/2)+𝔣(r). Elementary: for λ >= 1, λr <= T/8: 𝔇^e(λr) <= Cλ²𝔇^e(r), θ(0,λr) <= Cλ𝔇^e(r), μ(B(0,λr)) <= Cλ³𝔇^e(r)r².
F_r[ν], U_r[ν], 𝔽(R) as in the statement; F_r = F_r[μ], U_r = U_r[μ]. Let also 𝔽^*(R) = ∫_{B(0,2R)}∫_0^R|U_τ(x)|²(dτ/τ)dμ(x); it is non-decreasing in R. For x in B(0,2R), τ <= R, U_τ(x) depends only on μ|_{B(0,6R)}, where χ_{6R} = 1; so 𝔽^*(R) <= 𝔽(6R).

## 2. Step 1: the cubic estimate with the effective field — PROVED

**Proposition 2.1.** *Let 0 < ε' < 1/4 and (1.2). For T >= T_0 and all 0 < R <= T^{1-ε'}: 𝔽(R) <= C𝔇^e(R)³R², C = C(d,ε').*

**Lemma 2.2.** *Let R <= T/128, ν = χ_Rμ, V^χ(x) = ∫_{|y|<T/8}K(x-y)(χ_R(y)-χ_R(x))dμ(y), V = V^χ-χ_R(q+F) on supp ν. Then 𝔽(R) <= C(d)∫|V|²dν and ∫V dν = 0.*
*Proof.* Let 𝒯_δ(x) = ∫_{|y|<T/8}K_δ(x-y)dμ(y). By (1.1) and dominated convergence ∫f𝒯_δdμ = ½∬_{B(0,T/8)²}K_δ(x-y)(f(x)-f(y))dμdμ → -∫f(q+F)dμ (δ → 0) for f in Lip_0(B(0,T/16)).
*sup_δsup_{supp μ∩B(0,T/32)}|𝒯_δ| < ∞.* This is [S2, Step 2] with -∫f(q+F)dμ instead of 0: call r <= T/128 good for x if μ(B(x,4r)) <= 4³μ(B(x,r)). For a good r and a cut-off f between B(x,r) and B(x,2r), |∫f𝒯_rdμ+∫f(q+F)dμ| <= r^{-1}∫_{B(x,3r)}∫_{|u-y|<r}|u-y|^{-1}dμdμ <= C∫f dμ, and |𝒯_r(u)-𝒯_r(x)| <= C on B(x,2r); so |𝒯_r(x)| <= C+sup|q+F|. For any δ, up to the first good radius 2^jδ (or up to T/128, if there is none) the densities θ(x,2^iδ) increase geometrically, so 𝒯_δ(x) changes by at most C.
So K_δ∗ν = V^χ_δ+χ_R𝒯_δ (V^χ_δ: V^χ with K_δ; |V^χ_δ-V^χ| <= Cδ/R) is bounded on supp ν uniformly in δ and tends to V weakly in L²(ν). These are the only properties of ν used in [S2, Steps 4 and 5] (besides niceness and compact support). [S2, (6)] with φ(t) = 2Φ(t)+tΦ'(t), for which ∫φ(t)t dt = 0 and r^{-2}∫φ(|y-x|/r)dν(y) = U_r[ν](x), gives the inequality; it holds in every dimension, because s = 2 <= 3. Since K_δ is odd, ∫K_δ∗ν dν = 0; hence ∫V dν = 0. ∎

**Lemma 2.3.** *Let R <= T/128, c_R := q+∫_{8R<=|y|<T/8}K(-y)dμ(y). Then V = W_R-χ_Rc_R on supp ν with |W_R| <= C, and for 0 < η <= 1, m_R = χ_Rμ(R^d),*
(2.1) ∫|W_R|²dν <= C_η𝔇^e(R)²m_R+Cη^{1/2}𝔽^*(R).
*Proof.* W_R(x) = ∫_{|y|<8R}K(x-y)(χ_R(y)-χ_R(x))dμ(y)-χ_R(x){∫_{8R<=|y|<T/8}[K(x-y)-K(-y)]dμ(y)+F(x)}. The bracket {·} is <= C|x|∫_{8R<=|y|<T/8}|y|^{-3}dμ+𝔣(R) <= CΣ_{2^jR<=T/4}2^{-j}θ(0,2^jR)+𝔣(R) <= C𝔇^e(R); it is also <= C. The first integral is <= CΣ_{i>=0}2^{-i}θ(x,2^{-i}·10R) <= C. As μ has no atoms, θ(x,t) <= Σ_{j>=1}2^{-2j}F_{2^{-j}t}(x) (dyadic shells), F_t(x) = F_R(x)+∫_t^RU_τ(x)dτ/τ for t <= R, and F_R(x), θ(x,10R) <= Cθ(0,16R) <= C𝔇^e(R). Summation over i gives
 |W_R(x)| <= C𝔇^e(R)+C∫_0^R(τ/R)|U_τ(x)|dτ/τ <= C𝔇^e(R)+C(∫_0^R(τ/R)^{1/2}|U_τ(x)|²dτ/τ)^{1/2}.
For ηR <= τ <= R, |U_τ(x)| <= C_ηθ(0,6R) <= C_η𝔇^e(R); for τ <= ηR use (τ/R)^{1/2} <= η^{1/2} and ν <= μ|_{B(0,2R)}. ∎

**Lemma 2.4 (the constant part).** *Let R_max = T^{1-ε'/2}, λ_1 >= 3, 0 < R <= T^{1-3ε'/4}. Then for 0 < η <= 1*
(2.2) |c_R|²m_R <= Σ_{j>=0,4^jR<=R_max}4^{-λ_1j}{C_η𝔇^e(4^jR)²μ(B(0,4^jR))+Cη^{1/2}𝔽^*(4^jR)}+C(R/R_max)^{λ_1-1}T^9, C, C_η depending on λ_1.
*Proof.* Let i_max be the largest i with 4^iR <= R_max, and let j in [0,i_max] maximize 4^{-λ_1i}μ(B(0,4^iR)); R_j = 4^jR, M_j = μ(B(0,R_j)). So m_R <= C4^{-λ_1j}M_j.
*j < i_max.* Then μ(B(0,2R_j)) <= 4^{λ_1}M_j. From ∫V dν = 0 for the radius R_j: |c_{R_j}|M_j <= |c_{R_j}|∫χ_{R_j}²dμ = |∫W_{R_j}dν_{R_j}| <= (m_{R_j}∫|W_{R_j}|²dν_{R_j})^{1/2}, so by (2.1) |c_{R_j}|² <= C_η𝔇^e(R_j)²+Cη^{1/2}𝔽^*(R_j)/M_j. Moreover |c_R-c_{R_j}| <= Σ_{0<=i<j}C(4^iR)^{-2}μ(B(0,4^{i+3}R)); for i+3 <= j the term is <= CR_j^{-2}M_j4^{(2-λ_1)(j-i)}, for the others <= C𝔇^e(R_j); the sum is <= C𝔇^e(R_j). Multiply by m_R <= C4^{-λ_1j}M_j.
*j = i_max.* Then m_R <= C(R/R_max)^{λ_1}T². The same identity ∫V dν = 0 at the radius R_max, with |W| <= C and μ(B(0,2R_max))/μ(B(0,R_max)) <= T³ (T >= T_0), gives |c_{R_max}| <= CT³; and |c_R-c_{R_max}| <= C log(T/R). So |c_R|²m_R <= CT^8(R/R_max)^{λ_1}(1+log(T/R))² <= CT^9(R/R_max)^{λ_1-1}. ∎

*Proof of Proposition 2.1.* By 2.2–2.4, with 𝔽^*(R') <= 𝔽(6R'), for R' <= T^{1-3ε'/4}
(2.3) 𝔽(R')+𝔽^*(R'/6) <= Σ_{j>=0,4^jR'<=R_max}4^{-λ_1j}{C_η𝔇^e(4^jR')²μ(B(0,2·4^jR'))+Cη^{1/2}𝔽^*(4^jR')}+C(R'/R_max)^{λ_1-1}T^9.
Let λ = 8+80/ε', λ_1 = λ+2, R_mid = T^{1-3ε'/4}/6, R <= T^{1-ε'} and 𝒢 = Σ_{i>=0,4^iR<=R_max}4^{-λi}𝔽^*(4^iR). For 4^iR <= R_mid estimate 𝔽^*(4^iR) by (2.3) with R' = 6·4^iR; for the other i use the trivial bound 𝔽^* <= CT^9 (Lemmas 2.2, 2.3 and |c| <= CT³ as above). Since Σ_{i+j=l}4^{-λi-λ_1j} <= C4^{-λl} and 𝔽^*(6·4^lR) <= 𝔽^*(4^{l+2}R),
 𝒢 <= C_ηΣ_l4^{-λl}𝔇^e(4^lR)²μ(B(0,4^{l+2}R))+C_λη^{1/2}𝒢+C_λ(R/R_mid)^λT^9 (4^lR <= R_max).
𝒢 is finite; fix η = η(λ) with C_λη^{1/2} <= ½. By the elementary bounds in Section 1 the sum is <= CΣ_l4^{(7-λ)l}𝔇^e(R)³R² <= C𝔇^e(R)³R². The last term is negligible: for R <= T^{1-ε'} it is <= C_λR^5T^{(1-ε')(λ-5)-(1-3ε'/4)λ+9} = C_λR^5T^{-ε'λ/4-5(1-ε')+9} <= R^5T^{-12} (as ε'λ/4 >= 20), while 𝔇^e(R) >= (R/T)θ(0,T/2) >= RT^{-10/3}, so 𝔇^e(R)³R² >= R^5T^{-10}. So 𝒢 <= C𝔇^e(R)³R², and (2.3) with R' = R gives the same bound for 𝔽(R). ∎

*Remark.* The constant C(d,ε') does not depend on μ. 𝔣 enters only through (1.2). With 𝔣(r) = Cr∫_{|y|>=T/8}|y|^{-3}dμ (always admissible) one gets the cubic estimate with the full far field.

## 3. Step 2: the small gain — PROVED

**Proposition 3.1.** *Assume (1.2). There are β = β(d) in (0,2/3) and C = C(d) such that for T >= T_0 and 0 < r <= ρ <= T^{9/10}*
(3.1) θ(0,r) <= 𝔇^e(r) <= C𝔇^e(ρ)(ρ/r)^{2/3-β}.
*Proof.* Let G(r) = 𝔇^e(r)³r², G_0(r) = θ(0,r)³r² = θ(0,r)²μ(B(0,r)). Step 1 with ε' = 1/11 says 𝔽(R) <= C(d)G(R) for R <= T^{10/11}.
(a) *A dichotomy.* Let 5Λ = 2^L, L >= 3 an integer to be fixed. For x in B(0,R), as in the proof of 2.3, θ(0,R) <= 4θ(x,2R) <= CΣ_{j>=1}2^{-2j}F_{2^{1-j}R}(x), F_t(x) = F_{ΛR}(x)+∫_t^{ΛR}U_τ(x)dτ/τ, and F_{ΛR}(x) <= 25θ(0,5ΛR). So
 θ(0,R) <= C_3θ(0,2^LR)+C_3∫_0^{ΛR}min{(τ/R)²,1}|U_τ(x)|dτ/τ, x in B(0,R), C_3 = C_3(d).
If the first term is >= ½θ(0,R), then G_0(R) <= 8C_3³2^{-2L}G_0(2^LR). Otherwise θ(0,R)² <= C_L∫_0^{ΛR}min{(τ/R)²,1}|U_τ(x)|²dτ/τ for all x in B(0,R); integrate over B(0,R). In both cases
(3.2) G_0(R) <= 8C_3³4^{-L}G_0(2^LR)+C_LH(R), H(R) = ∫_{B(0,R)}∫_0^{ΛR}min{(τ/R)²,1}|U_τ(x)|²(dτ/τ)dμ(x).
Fix L with 8C_3³4^{-L} <= ½.
(b) *Summation.* Let ρ <= T^{9/10}, R_i = 2^{-i}ρ, i >= 0. For fixed τ, Σ_{i: ΛR_i>=τ}min{(τ/R_i)²,1} <= C_L, so by Step 1 Σ_iH(R_i) <= C_L𝔽^*(Λρ) <= C_L𝔽(6Λρ) <= C_LG(6Λρ) <= C_LG(ρ). Also Σ_iG_0(2^LR_i) <= Σ_iG_0(R_i)+Σ_{1<=l<=L}G_0(2^lρ) <= Σ_iG_0(R_i)+C_LG(ρ). The sum Σ_iG_0(R_i) <= ΣR_i² is finite. So (3.2) gives Σ_iG_0(R_i) <= CG(ρ).
(c) *From G_0 to G.* For r = R_i: the terms with 2^jr > ρ of 𝔇^e(r), and (r/T)θ(0,T/2), are together <= 2(r/ρ)𝔇^e(ρ); 𝔣(r) <= 𝔣(ρ) <= 𝔇^e(ρ). So
 G(R_i)^{1/3} <= Σ_{0<=j<=i}2^{-5j/3}G_0(R_{i-j})^{1/3}+3·2^{-2i/3}G(ρ)^{1/3}, hence G(R_i) <= CΣ_{0<=j<=i}2^{-5j/3}G_0(R_{i-j})+C2^{-2i}G(ρ).
With (b): Σ_{i>=0}G(2^{-i}ρ) <= C_4G(ρ) for all ρ <= T^{9/10}, with C_4 = C_4(d) > 1.
(d) *Decay.* Let S(ρ) = Σ_{i>=0}G(2^{-i}ρ). Then S(ρ/2) = S(ρ)-G(ρ) <= (1-1/C_4)S(ρ). So G(2^{-i}ρ) <= S(2^{-i}ρ) <= (1-1/C_4)^iC_4G(ρ). Put 2^{-3β} = 1-1/C_4 (and decrease β if necessary to have β < 2/3). As 𝔇^e(r) <= C𝔇^e(r') for r <= r' <= 2r, G(r) <= C(r/ρ)^{3β}G(ρ) for all r <= ρ. This is (3.1). ∎

*Remark.* The gain comes from the scale invariance of 𝔽 (exponent 2/3 = s/3, no weight): every dyadic scale at which θ(0,R)³R² is not much smaller than at larger scales costs a fixed part of 𝔽. β does not depend on μ, T or 𝔣.

## 4. Step 3: two levels — PROVED

**4.1. [B3, Section 3] for s = 2.** That section is written for integers s >= 3. I went through 3.1–3.6 again for s = 2; they hold with the following changes.
- *Cubic estimate with the weight r^b* ([B3, 3.1]): take b = 1/2, so that s-b = 3/2 > 1; the phases are in (0,π) in every dimension, because M = (s-b+1)/2 = 5/4 <= 2 ([Ref, 3.3]). It is used only for energies: E(R) <= C[μ(B(0,R))h(4R)]^{1/2}R^{3/4}.
- *One-centre form* ([B2, 2.6], s = 2 <= 5, every d): X_p(x) = (x-p)/|x-p| is bounded, so J = ∫_{B(p,2ρ)}|x-p|^{2-s}dμ = μ(B(p,2ρ)) and the optimization in η is not needed. In [B3, Lemma 3.2] (not needed below) and [B3, (3.9)] the terms ηX, η^{2-s}δ are replaced by δ; the recursion is X(ρ)² <= C{δ(log T)^{1/2}X(4ρ)+δ}, and X(ρ) <= T^{ε_8/6}δ^{1/2} <= T^{-ε_8/2} for ρ >= T^{ε_8}t_1, as δ <= (t_1/ρ)³.
- *Parameters.* The hypothesis is t = (M/a)^{1/3} < T^{5/6}, i.e. ε_0 = 1/6. In [B1], [B3] the numbers ε_1, ε_2 were fixed fractions of ε_0; the proofs only use that they are positive and 2ε_1 <= ε_0. So here ε_1 = ε_2 = ε may be as small as we like (T >= T_0(ε)).

*Result.* Let 𝐀 have the eigenvalues α_1 <= … <= α_d with eigenvectors e_i. For a p-dimensional P, tr_P𝐀 = ∫(p-3|Pŷ|²)|y|^{-3}dμ >= (p-3)a. So α_1+α_2+α_3 >= 0 and α_4 >= a/4 (d >= 4). Put a_1 = α_3 = λa, 0 <= λ <= 1, L' = span(e_1,e_2,e_3), N' = L'^⊥; |α_i| <= 2a_1 for i <= 3. Let t_+ = T^εt and
 f(r) = a_1r+aT^{ε-1}r², r_0 the root of Mr^{-2} = f(r), t_1 = max(t_+,r_0) <= T^{7/8+ε} (r_0^4 <= t³T).
(4.1) |x_{N'}| <= 16T^{ε-1}max(r,t_+)² for x in supp μ, |x| <= r <= T^{1-ε};
(4.2) Mr^{-2} <= f(r)(t_1/r)³ for r >= t_1, f(t_1) <= 2T^{3ε}Mt_1^{-2};
(4.3) for 0 < ε_8 < 1/200, t_2' := T^{2ε_8}t_1: |q_{L'}| <= Cf(t_2'), and ∫_{|x-y|<4ρ}|x-y|^{-1}dμ(y) <= T^{-ε_8/5}ρf(ρ) for x in supp μ∩B(0,2ρ), t_2' <= ρ <= 4^{-n_0}T^{1-ε}.
(These are [B3, (3.4), (3.6), (3.7)].)

**4.2. The effective field for Steps 1 and 2.** By (4.1), F(x) = 𝐀x+O((a/T)|x|²) and |α_i| <= 2a_1 (i <= 3), α_i <= a, (1.2) holds with
(4.4) 𝔣(R) = C_0{a_1R+aT^{ε-1}max(R,t_+)²}
(for T^{1-ε}/2 <= R <= T/32 use |F(x)| <= C aR <= CaT^{ε-1}R²). 𝔣 is non-decreasing and 𝔣(λr) <= λ²𝔣(r). As θ(0,r) <= Mr^{-2} for r <= T,
(4.5) 𝔇^e(ρ) <= C{Mρ^{-2}+f(ρ)} for t_+ <= ρ <= T/8, so 𝔇^e(t_1) <= Cf(t_1).
Step 2 with ρ = t_1 <= T^{9/10}, r = 1, θ(0,1) = c_μ > 0, and (4.2) give
(4.6) f(t_1)t_1^{2/3-β} >= c, M >= cT^{-3ε}t_1²f(t_1) >= cT^{-3ε}t_1^{4/3+β}.

**4.3. The second case.** *If λT < T^{ε_*}t_2, t_2 = (M/(λa))^{1/3} (t_2 = ∞ if λ = 0), then M >= cT^{1+9β/8-2ε_*} for ε <= ε_*/6.*
*Proof.* First f(t_1) <= CT^{ε_*-1}at_1². If a_1t_1 <= aT^{ε-1}t_1², this is clear (ε <= ε_*). Otherwise a_1r > aT^{ε-1}r² for r <= t_1, so Mr_0^{-2} = f(r_0) <= 2a_1r_0, that is t_2³ = M/a_1 <= 2r_0³, t_2 <= 2t_1; hence a_1 = λa < aT^{ε_*-1}t_2 <= 2aT^{ε_*-1}t_1 and f(t_1) <= 2a_1t_1 <= 4aT^{ε_*-1}t_1². With a <= C/T, (4.6) gives c <= CT^{ε_*-2}t_1^{8/3-β}, so t_1 >= cT^{(2-ε_*)/(8/3-β)}, and
 M >= cT^{-3ε}t_1^{4/3+β} >= cT^{e}, e = (2-ε_*)(4/3+β)/(8/3-β)-3ε.
Now 2(4/3+β)/(8/3-β) = (1+3β/4)/(1-3β/8) >= 1+9β/8, because (1+9β/8)(1-3β/8) = 1+3β/4-27β²/64. So e >= (1+9β/8)(1-ε_*/2)-3ε >= 1+9β/8-(7/8)ε_*-ε_*/2 >= 1+9β/8-2ε_* (β < 2/3). ∎
If α_3 is not small and one puts λ = 1 instead of λ = α_3/a, nothing changes up to constants (the hypothesis is then t_2 = t > T^{1-ε_*}, which is impossible for ε_* < 1/6).

**4.4. The first case.** *Let 0 < ε_1 <= ε_*/20, ε_* < 1/10. If λT >= T^{ε_*}t_2, then supp μ∩B(0,T^{ε_1}t_2) lies in the T^{6ε_1}t_2²/(λT)-neighbourhood of a plane of dimension 2.*
*Proof.* Use 4.1 with ε_8 = ε_1, ε = ε_1/2. Since aT^{ε-1}r² <= a_1r for r <= λT^{1-ε}, and λT^{1-ε} >= T^{ε_*-ε}t_2 > t_2, we have a_1r_0 <= Mr_0^{-2} <= 2a_1r_0, so t_2/2 <= r_0 <= t_2; also t_+ = T^εt <= T^εt_2 (a_1 <= a). So t_2/2 <= t_1 <= T^εt_2. Hence
(4.7) a_1 > T^{ε_*-2ε}aT^{ε-1}t_1,
which is Case I of [B3, 3.5] with ε_9 = ε_*-2ε >= 10ε_8. [B3, Proposition 3.4] applies. For s = 2 its proof uses: the potential bound (4.3); the field of the direction e_3, e_3·(q+𝐀x) = a_1z_1(x), z_1(x) = x·e_3-b_1; the errors (a/T)r² <= T^{-ε}a_1r²/R_* with R_* = 4^{-n_0}λT^{1-ε}; and for the far charges Mr^{-3} <= 2a_1(t_1/r)³, MR_*^{-2} <= 2a_1(r²/R_*)(t_1/R_*)(t_1/r)², both <= T^{-ε_8}a_1Y_* resp. T^{-ε_8}a_1 for r >= t_2'. The result is |z_1(x)| <= 8r²/R_* for x in supp μ, |x| <= r, t_2' <= r <= R_*. With r = t_2' = T^{2ε_1}t_1 >= T^{ε_1}t_2, |b_1| = |z_1(0)|, and (4.1) for the directions of N' (T^{ε-1} <= 1/R_*), supp μ∩B(0,t_2') lies within
 C t_2'²/R_* <= C4^{n_0}T^{4ε_1+2ε+ε}t_2²/(λT) <= T^{6ε_1}t_2²/(λT) of the plane span(e_1,e_2). ∎
*Remark (what is not claimed):* the dimension 2 of the plane comes from α_4 >= a/4 and the size of α_3; if α_3 is much smaller than a, the thinness in the direction e_3 is worse by the factor 1/λ, as stated.

## 5. Step 4: the Liouville theorem — PROVED (in a stronger form)

For k >= 2 let F_r[ν](x) = r^{-k}∫Φ(|y-x|/r)dν(y), U_r = -r∂_rF_r on R^k.

**Theorem 5.1.** *Let k >= 2 and let ν >= 0 be a measure on R^k without atoms such that*
(L1) ν(B(0,ρ)) <= Cρ^{k-a'} for ρ >= 1, a' > 0; (L2) ∬_0^∞|U_r[χ_ρν]|²(dr/r)d(χ_ρν) < ∞ for every ρ >= 1; (L3) ½∬(x-y)|x-y|^{-k-1}·(X(x)-X(y))dνdν = 0 for all Lipschitz fields X with compact support. *Then ν = 0.*
In Step 4 the bound with 0 < A_1 < 1 gives (L1) (p = 0, r = ρ) and excludes atoms. So Step 4 is true; A_1 < 1 is used for nothing else (any A_1 < k would do). Without any such condition the statement is false: ν = δ_0 satisfies (L1)–(L3) (the integrand of (L3) is 0 on the diagonal by convention, and U_r[δ_0](0) = 0).
*Proof.* Let ω = χ_ρν with fixed ρ.
(a) For t <= 1: F_t[ω](x) = F_1[ω](x)+∫_t^1U_τ[ω](x)dτ/τ, F_1 <= C, so ∫F_t[ω]²dω <= C(1+log(1/t)) by the Cauchy–Schwarz inequality and (L2). As there are no atoms, θ_ω(x,r) := r^{-k}ω(B(x,r)) <= Σ_{j>=1}2^{-kj}F_{2^{-j}r}[ω](x), and
(5.1) ∫θ_ω(x,r)²dω(x) <= C(1+log(1/r)), 0 < r <= 1.
So ∬_0^∞θ_ω²r^{b'}(dr/r)dω < ∞ for **every** b' in (0,2) (for r >= 1 use θ_ω <= Cr^{-k}).
(b) This is the conclusion of the first step ([B3, 2.2]) in the proof of [B3, Theorem 2]. The restriction k >= 3 is used only in that step (one needs k-b' > 1 there). The other steps, [B3, 2.1 and 2.3–2.10], hold for k >= 2; I checked them for k = 2: the energies ∬|x-y|^{1-k}dωdω are finite by (5.1); 2.3 (L³-bounds ‖ω_σ‖_3 <= C_ζσ^{-ζ}) is (5.1); 2.4 uses [Ref, Theorem 4] in R^{k+1} = R^3 for the orders (2,2+κ), 1 < 2 < 2+κ < 3, and [G, Lemma 7.2] for k >= 2; 2.5 (commutator) and 2.6 (boundary term) use only the boundedness of the Riesz transforms on L³(R^k) and kernel bounds; 2.7 (I_κ(0) < ∞ for κ < 1), 2.8 (n in B^{1/3}_{3,3} locally), 2.9 ((-Δ)^{1/2}n <= 0) and 2.10 (mean value inequality and (L1)) do not contain k in an essential way. ∎
*In short:* the cubic form with the orders (k,k+κ), 0 < κ < 1, controls I_κ = ∫σ^{(3-κ)/2}‖∇ω_σ‖_3³dσ/σ; the commutator that arises when ω is replaced by ω_τ = p_τ∗ω is estimated, uniformly for κ → 0, with the antisymmetry of the kernel; absorption gives regularity up to κ = 1, and then the equation says n = 0 or K∗ν = 0 at almost every point, hence (-Δ)^{1/2}n = div(K∗ν)·const <= 0. A decaying n >= 0 with this property is 0.

## 6. Step 5: compactness and end of the first case — PROVED

Assume the first case of Step 3: λT >= T^{ε_*}t_2, ε_* < 1/10. Fix 0 < ε_1 <= ε_*/20, ε = ε_1/2, ε_8 = ε_1 as in 4.4, t_2' = T^{2ε_1}t_1, so t_2/2 <= t_1 <= T^εt_2; a' = ε_4 = ε_1. By 4.4 supp μ∩B(0,t_2') lies in the w-neighbourhood of a 2-plane L ⊂ L', w = T^{6ε_1}t_2²/(λT). Let h_* = max(1,T^{ε_1}w); h_* < T^{-ε_1}t_2' (w <= T^{6ε_1-ε_*}t_2). 𝔇^e is taken with 𝔣 of (4.4); by (4.5) 𝔇^e(t_2') <= Cf(t_2') <= CT^{5ε_1}a_1t_2.

**Proposition 6.1.** *For T >= T_0: 𝔇^e(r) <= T^{ε_4}𝔇^e(t_2')(t_2'/r)^{a'} for all r in [h_*,t_2'].*
*Proof.* Suppose that this fails for T = T_j → ∞. Choose r_j in [h_*,t_2'] with 𝔇^e(r)r^{a'} <= 2𝔇^e(r_j)r_j^{a'} on [h_*,t_2']; then 2𝔇^e(r_j) >= T^{ε_4}𝔇^e(t_2')(t_2'/r_j)^{a'}. As 𝔇^e(r) <= C(t_2'/r)²𝔇^e(t_2') for r <= t_2', J_j := t_2'/r_j >= cT^{ε_4/2} → ∞. Let ν_j(E) = μ(r_jE)/(r_j²𝔇^e(r_j)).
*Growth.* For 1 <= ρ <= J_j: ν_j(B(0,ρ)) = ρ²θ(0,ρr_j)/𝔇^e(r_j) <= 2ρ^{2-a'}. *ν_j does not tend to 0:* the terms with i >= 3 of 𝔇^e(r_j) and (r_j/T)θ(0,T/2) are together <= 2^{-3}𝔇^e(8r_j) <= ¼𝔇^e(r_j), and 𝔣(r_j) <= 𝔣(t_2') <= 2T^{-ε_4}𝔇^e(r_j); so ν_j(B(0,8)) >= c > 0.
*Square functions.* (1.2) holds with (4.4), so Step 1 gives for fixed ρ >= 1
 ∬|U_r[χ_ρν_j]|²(dr/r)d(χ_ρν_j) = 𝔽(ρr_j)/(𝔇^e(r_j)³r_j²) <= C(𝔇^e(ρr_j)/𝔇^e(r_j))³ρ² <= Cρ^{2-3a'}.
(This is where the effective field is needed: with the full far field ~ ar the right side would not be bounded.) As in (5.1), ∫θ_{χ_ρν_j}(x,τ)²dν_j <= C_ρ(1+log(1/τ)) for τ <= 1, uniformly in j; so ∬_{B(0,ρ)²}|x-y|^{-1}1_{|x-y|<τ}dν_jdν_j <= C_ρτ^{1/2}.
*The limit.* After rotations that take L to R²×{0}, supp ν_j∩B(0,J_j) ⊂ {|x''| <= w/r_j}, w/r_j <= T^{-ε_1} → 0. A subsequence converges weakly to a measure ν ≠ 0 on R². ν has no atoms (an atom of mass m_0 would give ∫θ_{χ_ρν}(x,τ)²dν >= m_0³τ^{-4}), and satisfies (L1) and, by Fatou's lemma, (L2) of Theorem 5.1. (L3): let X in Lip_0(R²;R²), X̂(x',x'') = X(x')χ(x''), χ a cut-off, and move the charges with nr_j <= |y| < T/8 in (1.1) to the right side:
 ½∬_{B(0,n)²}K(x-y)·(X̂(x)-X̂(y))dν_jdν_j = -∫𝖥_j·X̂dν_j, 𝖥_j(x) = 𝔇^e(r_j)^{-1}{q+F(r_jx)+∫_{nr_j<=|y|<T/8}K(r_jx-y)dμ(y)}.
X̂ has values in L ⊂ L'. The L'-component of q+F is <= |q_{L'}|+Cf(t_2') <= C𝔇^e(t_2') <= CT^{-ε_4}𝔇^e(r_j) on supp μ∩B(0,t_2') (4.3); the integral is <= CΣ_{l>=0,2^lnr_j<=t_2'}θ(0,2^{l+1}nr_j)+CM(t_2')^{-2} <= C(n^{-a'}+T^{-ε_4})𝔇^e(r_j). Let j → ∞ (the pairs near the diagonal are uniformly small), then n → ∞: (L3) holds. By Theorem 5.1 with k = 2, ν = 0, a contradiction. ∎

**6.2. The exponent in the first case.** *M >= cT^{1+ε_*/2-Cε_1}, C an absolute constant.*
*Proof.* Step 2 (or Step 1 alone, with a logarithm) with ρ = h_* >= 1, r = 1, and Proposition 6.1:
(6.1) c_μ = θ(0,1) <= C𝔇^e(h_*)h_*^{2/3-β} <= CT^{ε_4}𝔇^e(t_2')(t_2'/h_*)^{a'}h_*^{2/3}.
*h_* = 1:* 𝔇^e(t_2') <= Cf(t_2') <= Cat_2' <= CT^{-1+7/8+5ε_1}, so the right side of (6.1) tends to 0, a contradiction for large T.
*h_* = T^{ε_1}w = T^{7ε_1}t_2²/(λT):* here 𝔇^e(t_2') <= CT^{5ε_1}λa t_2 = CT^{5ε_1}M/t_2² (M = λa t_2³). Below κ denotes multiples of ε_1 with absolute factors. (6.1) gives (M/t_2²)(t_2²/(λT))^{2/3} >= cT^{-κ}, that is
(6.2) M³ >= cT^{-3κ}λ²t_2²T².
With λ >= T^{ε_*-1}t_2: M³ >= cT^{2ε_*-3κ}t_2⁴, so M >= cT^{2ε_*/3-κ}t_2^{4/3}. With λ = M/(at_2³) and a <= C/T in (6.2): M >= cT^{2-3κ}a^{-2}t_2^{-4} >= cT^{4-3κ}t_2^{-4}. Hence
 M = M^{3/4}M^{1/4} >= c(T^{2ε_*/3-κ}t_2^{4/3})^{3/4}(T^{4-3κ}t_2^{-4})^{1/4} = cT^{1+ε_*/2-3κ/2}. ∎
*(The powers of t_2 cancel. The worst case is t_2 ~ T^{3/4-ε_*/8}.)*

## 7. Theorem G2 — PROVED

*Proof.* Let β = β(d) from Step 2 and ε_* = min(β/4,1/20). Let ε_1 <= ε_*/20 be so small that 3κ/2 <= ε_*/4 in 6.2 (ε_1 is an absolute multiple of ε_*). Let T >= T_0(μ).
(a) *t = (M/a)^{1/3} >= T^{5/6}.* Take 𝔣(r) = C a r, which is always admissible in (1.2). For ρ = T^{5/6}/8 <= min(t,T/8), 𝔇^e(ρ) <= C(Mρ^{-2}+aρ) <= CMρ^{-2}. Step 2 with r = 1: c_μ <= CMρ^{-2+2/3-β}, so M >= cT^{(5/6)(4/3+β)} >= cT^{10/9}. (a > 0: otherwise μ is finite with compact support, 𝔇^e(ρ) = O(ρ^{-2}) as T → ∞, and Step 2 gives c_μ = 0.)
(b) *t < T^{5/6}, second case of Step 3:* M >= cT^{1+9β/8-2ε_*} >= cT^{1+5β/8}.
(c) *t < T^{5/6}, first case of Step 3:* M >= cT^{1+ε_*/4}.
So μ(B(0,T)) >= cT^{1+ε_2} for all T >= T_0(μ) with ε_2 = min{1/9,5β/8,ε_*/4} = ε_2(d) > 0, and R^{-1-ε}μ(B(0,R)) → ∞ for every ε < ε_2. ∎

*Remarks.*
1. d >= 4 is used in Step 3 (α_4 >= a/4). For d = 3 the order s = 2 = d-1 is outside the range 1 < s < d-1 of Question 10.4.
2. ε depends only on d (through β(d), which comes from the constants in Steps 1 and 2). It is not explicit.
3. So Question 10.4 has the answer yes for s = 2 and every d >= 4.

## 8. Self-check

**Used without a new proof.** [S2]: Steps 4 and 5 (the inequality 𝔽(ν) <= C∫|V|²dν for s <= 3 in every dimension) and the idea of Step 2 there. [G]: 5.2 (local equation). [B1]: Lemmas 2 and 5, Proposition 6. [B2]: Theorem 1, 2.6, Proposition 3 (case s <= 2). [B3]: 3.1, 3.3, 3.4, 3.6 for s = 2 with the changes in 4.1; 2.1, 2.3–2.10 for k = 2. [Ref]: through these. New here: Sections 2, 3, 4.2, 4.3, 5(a), 6, 7. My reports [B1]–[B3] are used as sources; an error there would affect Steps 3 and 4 (not Steps 1 and 2).

**Points to attack.**
1. 2.2: the weak limit of K_δ∗ν is V^χ-χ_R(q+F). The constant in 𝔽(R) <= C∫|V|²dν does not depend on the bound for |𝒯_δ|, which is only qualitative.
2. 2.4: the constant vector c_R is not small. It is controlled by ∫V dν = 0 at a doubling radius R_j and paid by m_R <= C4^{-λ_1j}M_j. The radii stop at R_max = T^{1-ε'/2}; this is why C depends on ε'.
3. 3.1: β depends only on C(d,1/11), hence only on d. The effective field enters only by 𝔣(r) <= 𝔣(ρ).
4. (4.4): transversally to L' the field is large (~ a per unit length), but supp μ is thin there. So (1.2) holds with the small 𝔣 on supp μ, not on the whole ball. Step 1 uses the field on supp μ only.
5. 4.3: a_1 = λa is replaced by its upper bound aT^{ε_*-1}t_2 with t_2 <= 2t_1.
6. 6.1: Step 1 with the effective field gives the uniform bound for the square functions of the blow-ups; no weight r^b is needed.
7. 6.2: a <= C/T is used once, in the second bound for M; a itself may be much smaller than 1/T.

**Comments on the statements.**
- Step 3: the parameter ε_1 has to be small compared with ε_* (here ε_1 <= ε_*/20), and ε_* < 1/10. The dimension of the plane is exactly 2.
- Step 4 holds without 0 < A_1 < 1 if ν has no atoms.
- Step 5: "small" is an absolute multiple of ε_1.
- The value of β is not explicit. Any β > 0 is enough; with β = 0 the second case of Step 3 gives only M >= cT^{1-2ε_*}, so the small gain is essential exactly there.

**Numerical checks (evidence only; EX/code_n055_G2_blind_2/check_G2.py).** The phases for the orders (3/2,2) lie in (0,π) for 4 <= d <= 60, l <= 13; the exponents 1+ε_*/2 and 1+9β/8-2ε_* are confirmed for β = 0.02, 0.1, 0.3.

**Together with [B2], [B3]:** for d <= 11 Question 10.4 is then open only for s = 3 and s = 4.

Finished: 30 December 2026, 03:47 AM PT.
