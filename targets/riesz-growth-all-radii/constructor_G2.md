Curated by Paata Ivanisvili

# N055, all large radii, Part II: s = 2 (constructor G). Continuation of `constructor_G.md`

**[Note of the integrator, 30 December 2026.]** Text as audited (md5 9fc37ad2fd35cfe27cd51574486eba4e) with six dated notes, marked like this one. They contain the corrections F1 to F7 of the hostile audit of this part (F5 and F6 need no note). The text itself is unchanged; "Not audited" in the next lines is out of date, see `AUDIT.md`. The version with all corrections built in is Part II of the paper `paper/reflectionless-growth-all-radii`.


Started: 30 December 2026, 12:53 AM PT. **Status: complete text; every step was checked while it was written, and the whole text was re-read once by the author. Not audited.** Section numbers continue those of `constructor_G.md` (= Part I). A claim counts only when its proof is written (ledger).

## 10. Claim

**Theorem G2.** Let d ≥ 4. There is ε = ε(d) > 0 such that for every non-zero nice reflectionless measure μ for the 2-Riesz transform in ℝ^d: lim_{R→∞}R^{-1-ε}μ(B(0,R)) = ∞. So for s = 2 the answer to Question 10.4 is YES.

| No. | Statement | Status |
|---|---|---|
| P5 | cubic estimate with an effective far field (Section 11) | [proof written], uses [S2] |
| P6 | small gain (Section 12), after H7 of `constructor_H.md` | [proof written] |
| P7 | two levels; regime D impossible; thinness in regime F (Section 13) | [proof written] |
| P8 | Liouville theorem on ℝ^k for s = k (Section 14) | [proof written], uses Section 7, [Ref (3.6), (3.7)], Calderón's commutator theorem |
| P9 | compactness and end (Section 15) | [proof written] |

**Conventions.** s = k = 2 and d ≥ 4 in the whole Part II. We keep the letters s and k, so that the formulas can be compared with those of Part I (there k-1 < s < k). A_1 := 5/6; what matters is s/3 < A_1 < 1. μ is 1-nice, reflectionless, μ ≠ 0, 0 ∈ E := supp μ. K, K_{s,δ}(v) = v max(|v|,δ)^{-s-1}, θ, χ_R as in Part I. Fix Φ ∈ C_c^∞((½,4)), 0 ≤ Φ ≤ 1, Φ = 1 on [1,2], φ(t) = sΦ(t)+tΦ'(t), so ∫φ(t)t^{s-1}dt = 0. For a measure ν
 F_r[ν](x) = r^{-s}∫Φ(|y-x|/r)dν(y), U_r[ν](x) = -r∂_rF_r[ν](x) = r^{-s}∫φ(|y-x|/r)dν(y); F_r = F_r[μ], U_r = U_r[μ].
 𝔽(R) = ∬_0^∞|U_r[χ_Rμ](x)|²(dr/r)χ_R(x)dμ(x).

*Quoted.* [S2] = `targets/riesz-s2-sequence/constructor_S2_v2.md` (md5 61fa8500…).
(Q6) [S2, Steps 4 and 5] *Let ν be a finite measure with compact support and ν(B(x,r)) ≤ r^s, and let K_{s,δ}∗ν be bounded on supp ν uniformly in δ ∈ (0,1) and converge weakly in L²(ν) to V as δ → 0. Then ∬_0^∞|U_r[ν]|²(dr/r)dν ≤ C(d,s)∫|V|²dν.* (There ν = χ_Rμ; Steps 4 and 5 use only the properties stated here.)

**[Note of the integrator, 30 December 2026, F7.]** For δ ≥ 1 use |K_{s,δ}∗ν| ≤ δ^{-s}ν(ℝ^d). The inequality is also Theorem 1.3 of the paper `reflectionless-growth-small-order` (final), where the hypothesis is the weak equation ½∬K(x-y)·(f(x)-f(y))dνdν = ∫V·f dν for all Lipschitz maps f, with a bounded function V.

From Part I we use 5.2 and the facts (F1)–(F3) of [Ref, 4.1] (valid for every s), and the arguments of Sections 4–8.
*We may assume 𝔽(R) ≥ c_μ > 0 for R ≥ R_μ.* Indeed, for fixed x, r we have U_r[χ_Rμ](x) = U_r(x) for large R. If U_r(x) = 0 for μ-almost all x and almost all r > 0, then F_r(x) = c(x) does not depend on r; c(x) > 0 for some x ∈ E, so μ(B(x,4r)) ≥ c(x)r^s for all r > 0, and the theorem is trivial for this μ.

## 11. The cubic estimate with an effective far field

T, M, a, t, q, F, 𝐀 are as in 5.1 and 5.2 of Part I (T runs through a sequence with μ(B(0,T)) ≤ C_*T^g); there the condition "s not an integer" was not used. For 0 < r ≤ T/4 put 𝔇_T(r) = Σ_{j≥0,2^jr≤T/4}2^{-j}θ(0,2^jr)+(r/T)θ(0,T/2). Then θ(0,r) ≤ 𝔇_T(r), 𝔇_T(r) ≤ C𝔇_T(8r), and 𝔇_T(λr) ≤ Cλ𝔇_T(r) if λ ≥ 1, λr ≤ T/4.

**[Note of the integrator, 30 December 2026, F1.]** This is not right for the statement a > 0: Part I proves it with 4.2(c), which needs an exponent 0 < κ_0 < 2(k-s). For s = 2 we have a > 0, because μ(ℝ^d) = ∞ by the theorem of [S2] (limsup R^{-4/3}μ(B(0,R)) = ∞).


**Lemma 11.1.** Let R ≤ T/64, ν = χ_Rμ. Then ν satisfies the hypotheses of (Q6), with
 V(x) = ∫_{|y|<T/8}K(x-y)(χ_R(y)-χ_R(x))dμ(y)-χ_R(x)(q+F(x)), ∫V dν = 0, |V| ≤ C on supp ν,
C independent of R and T. For every q' ∈ ℝ^d,
(11.1) V = V^{00}-χ_R(Q_R+(q+F-q')), Q_R = q'+∫_{4R≤|y|<T/8}K(-y)dμ(y), |V^{00}(x)| ≤ C{e_R(x)+𝔇_T(R)}, e_R(x) = R^{-1}∫_0^{2R}θ(x,τ)dτ.
*Proof.* Let G_δ(x) = ∫_{|y|<T/8}K_{s,δ}(x-y)dμ(y), |x| ≤ T/16. By (F2), G_δ = S_δ-F-q_δ with q_δ = S_δ(0)-G_δ(0) (δ < T/16). For f ∈ Lip_0(B(0,T/16)), ∫S_δf dμ → 0 by (F3), and ∫G_δf dμ = ½∬_{B(0,T/8)²}K_{s,δ}(x-y)(f(x)-f(y))dμdμ → -∫(q+F)f dμ by (5.4). So q_δ → q. By (F1) G_δ is bounded uniformly in δ, and G_δ → -(q+F) weakly in L²(ν). Since K_{s,δ}∗ν(x) = ∫_{|y|<T/8}K_{s,δ}(x-y)(χ_R(y)-χ_R(x))dμ(y)+χ_R(x)G_δ(x) and the first term converges uniformly, the first claim follows; ∫V dν = 0 by oddness. In the first term of V the points |y| < 4R give ≤ C(e_R(x)+θ(0,8R)); for 4R ≤ |y| < T/8 replace K(x-y) by K(-y), with an error ≤ CR∫_{4R≤|y|<T/8}|y|^{-s-1}dμ ≤ C𝔇_T(R). This is (11.1). Finally (F2) with δ' = 4R gives q+∫_{4R≤|y|<T/8}K(-y)dμ = lim_δ{S_δ(0)-∫_{|y|<4R}K_{s,δ}(-y)dμ} = S_{4R}(0)-∫_{|y|<4R}K_{s,4R}(-y)dμ, which is ≤ C; so |V| ≤ C (take q' = q in (11.1); |F| ≤ C on B(0,2R)). ∎

**Effective field.** Let 𝔣: (0,T/16] → (0,C_𝔣] be non-decreasing, 𝔣(λr) ≤ C_𝔣λ²𝔣(r) for λ ≥ 1, and let q' ∈ ℝ^d be such that
(11.2) |q+F(x)-q'| ≤ 𝔣(R) for all x ∈ E∩B(0,2R), R ≤ T/32.
Put 𝔇^e(r) = 𝔇_T(r)+𝔣(r). Then θ(0,r) ≤ 𝔇^e(r), and 𝔇^e(λr) ≤ Cλ²𝔇^e(r) for λ ≥ 1, λr ≤ T/16. *Basic example:* q' = q, 𝔣(r) = Car.

**Proposition 11.2.** For every Λ ≥ 2s there is C = C(d,s,C_𝔣,Λ) such that for R ≤ T/64
 𝔽(R) ≤ C{Σ_{i≥0,8^iR≤T/64}8^{-Λi}𝔇^e(8^iR)²μ(B(0,2·8^iR))+(R/T)^ΛT^s}.
*Proof.* The proof is that of Proposition 4.1. 𝔽(R) ≤ C∫|V|²dν ≤ Cμ(B(0,2R)), so we may assume R ≤ T/4096 (otherwise the last term dominates).
(i) *e_R.* For |x| ≤ 3R and τ ≤ R, U_τ(x) = U_τ[χ_{8R}μ](x). Since θ(x,τ) ≤ Σ_{l≥1}2^{-ls}F_{2^{-l}τ}(x) and F_τ(x) = F_R(x)+∫_τ^RU_{τ'}(x)dτ'/τ', F_R(x) ≤ C𝔇_T(R), we get e_R(x) ≤ C𝔇_T(R)+C∫_0^R(τ/R)|U_τ(x)|dτ/τ. For τ ≥ ηR, |U_τ(x)| ≤ C_η𝔇_T(R). With the Cauchy–Schwarz inequality for τ < ηR,
(11.3) ∫_{B(0,3R)}e_R²dμ ≤ Cη²𝔽(8R)+C_η𝔇^e(R)²μ(B(0,3R)).
(ii) *Q_R.* Let Q ≥ 8^{s+1}, m_i = ∫χ_{8^iR}²dμ, and let j be the first index with μ(B(0,8^{j+1}R)) ≤ Qm_j. As in Part I, m_i ≤ Q^{-(i'-i)}m_{i'} for i ≤ i' ≤ j, and μ(B(0,2R)) ≤ Q^{1-j}m_j. If 8^{j+1}R > T/64, then μ(B(0,2R)) ≤ C_QQ^{-J}T^s with 8^J ≥ cT/R, and 𝔽(R) ≤ Cμ(B(0,2R)) is bounded by the last term of the proposition if log_8Q ≥ Λ. Otherwise put R_j = 8^jR. ∫V d(χ_{R_j}μ) = 0 and (11.1), (11.2) give |Q_{R_j}|m_j ≤ C∫_{B(0,2R_j)}(e_{R_j}+𝔇^e(R_j))dμ, so |Q_{R_j}|² ≤ C_Q{m_j^{-1}∫_{B(0,2R_j)}e_{R_j}²dμ+𝔇^e(R_j)²}; and |Q_R-Q_{R_j}| ≤ C∫_R^{8R_j}θ(0,τ)dτ/τ ≤ C_Q𝔇^e(R_j), as in Part I. With (11.3)
 |Q_R|²μ(B(0,2R)) ≤ C_QQ^{-j}{η²𝔽(8R_j)+C_η𝔇^e(R_j)²m_j}.
(iii) By (Q6), (11.1), (11.2), 𝔽(R) ≤ C{∫_{B(0,2R)}e_R²dμ+(𝔇^e(R)²+|Q_R|²)μ(B(0,2R))}. Insert (i), (ii), multiply by 8^{-Λi} at the radii 8^iR and sum over 8^iR ≤ T/64 as in Step 3 of 4.1 (for T/4096 < 8^iR ≤ T/64 use 𝔽(8^iR) ≤ CT^s); take Q with log_8Q ≥ 2Λ and then η small. All sums are finite, since 𝔽(R) ≤ CR^s for R ≤ T/64. ∎

**Corollary 11.3.** (a) For every ε' > 0 there is C = C(d,s,C_𝔣,ε') with 𝔽(R) ≤ C𝔇^e(R)³R^s for all 0 < R ≤ T^{1-ε'}, if T is large. (b) For |p| ≤ R ≤ T/1024, 0 < r ≤ R:
(11.4) θ(p,r) ≤ C{θ(0,8R)+(log(4R/r)𝔽(8R)r^{-s})^{1/3}}.
*Proof.* (a) The i-th term is ≤ C8^{-Λi+4i+i(s+2)}𝔇^e(R)³R^s. As 𝔇^e(R) ≥ (R/T)θ(0,T/2) ≥ c_μRT^{-1-s}, the last term is smaller if Λ = Λ(ε',s) is large. (b) Let x ∈ B(p,r), G(x)² = ∫_0^R|U_τ(x)|²dτ/τ. As in (i), θ(p,r) ≤ 2^sθ(x,2r) ≤ CΣ_{l≥1}2^{-ls}F_{2^{1-l}r}(x) ≤ Cθ(0,8R)+C(log(4R/r))^{1/2}G(x). Square and integrate over B(p,r) with respect to μ; ∫_{B(p,r)}G²dμ ≤ 𝔽(8R). ∎

## 12. A small gain

The following is an adaptation of Theorem H7 of `constructor_H.md` (its author found it) to an effective far field. It is important that β does not depend on the small parameters chosen later.

**Theorem 12.1.** There are β ∈ (0,s/6] and C, depending only on d, s, C_𝔣, such that for all large T and 1 ≤ ρ ≤ T^{9/10}
(12.1) θ(0,r) ≤ C𝔇^e(ρ)(ρ/r)^{s/3-β} for 0 < r ≤ ρ.
*Proof.* Let 0 < β ≤ s/6, A_2 = s/3-β ≥ s/6. The constants c_i, K_i, J_0, C below depend only on d, s, C_𝔣, not on β. Suppose that Y_* := sup_{0<r≤ρ}θ(0,r)(r/ρ)^{A_2} > C_2𝔇^e(ρ), with C_2 to be chosen large. Take r_* ≤ ρ with D_*(r_*/ρ)^{A_2} ≥ Y_*/2, D_* := θ(0,r_*). Then
(12.2) θ(0,τ) ≤ 2D_*(r_*/τ)^{A_2} (0 < τ ≤ ρ), 𝔇^e(ρ) ≤ (2/C_2)D_*(r_*/ρ)^{A_2}.
Corollary 11.3(a) with ε' = 1/10 holds for R ≤ ρ with a constant that depends only on d, s, C_𝔣. For every K, r_* < ρ/K if C_2 ≥ C_2(K), because θ(0,r) ≤ K^s𝔇^e(ρ) for ρ/K ≤ r ≤ ρ. For r_* ≤ r' ≤ ρ,
(12.3) 𝔇^e(r') ≤ CD_*(r_*/r')^{A_2}:
the terms 2^{-j}θ(0,2^jr') with 2^jr' ≤ ρ are estimated by (12.2); the others sum up to ≤ C(r'/ρ)𝔇^e(ρ), 𝔣(r') ≤ 𝔣(ρ) ≤ 𝔇^e(ρ), and 𝔇^e(ρ) ≤ (2/C_2)D_*(r_*/r')^{A_2}.
(a) *Heavy radii.* Let r_* ≤ τ, θ(0,τ) ≥ c_2D_*(r_*/τ)^{A_2}. There are K_2, c_3 > 0 depending on c_2 such that, if K_2τ ≤ ρ, ∫_0^{K_2τ/8}|U_{τ'}(x)|²dτ'/τ' ≥ c_3θ(0,τ)² for all |x| < τ. Indeed 2^{-s}θ(0,τ) ≤ θ(x,2τ) ≤ CΣ_{l≥1}2^{-ls}F_{2^{1-l}τ}(x), so F_{2^{1-l}τ}(x) ≥ c2^lθ(0,τ) for some l ≥ 1 (s > 1); on the other hand F_{K_2τ/8}(x) ≤ Cθ(0,K_2τ) ≤ CK_2^{-s/6}D_*(r_*/τ)^{A_2} ≤ (C/c_2)K_2^{-s/6}θ(0,τ), which is less than half of the lower bound if K_2 is large. The difference is ∫U_{τ'}dτ'/τ' over (2^{1-l}τ,K_2τ/8); use the Cauchy–Schwarz inequality.

**[Note of the integrator, 30 December 2026, F3.]** Step (a) is used twice: with the constant 1 in (b), and with c_2/e, c_2 = c_4/4, in (e). First take K_2, c_3 for the constant 1; they determine c_4, J_0 and c_2 = c_4/4. Then take a larger K_2 and a smaller c_3 for the constant c_2/e, and use them in (e).

(b) τ = r_* is heavy. So 𝔽(r') ≥ cD_*²μ(B(0,r_*)) = cD_*³r_*^s for r' ≥ K_2r_*, and by 11.3(a)
(12.4) 𝔇^e(r') ≥ c_4D_*(r_*/r')^{s/3} for K_2r_* ≤ r' ≤ ρ.
(c) Let 𝖫 = e^{1/β}; for r' ≤ 𝖫r_* we have (r_*/r')^{A_2} ≤ e(r_*/r')^{s/3}. If ρ ≤ 𝖫r_*, (12.4) with r' = ρ gives 𝔇^e(ρ) ≥ (c_4/e)D_*(r_*/ρ)^{A_2} ≥ (c_4/2e)Y_*, a contradiction if C_2 > 2e/c_4. So let ρ > 𝖫r_*.
(d) *There is J_0 such that for K_2r_* ≤ r' ≤ 2^{-J_0}𝖫r_* one of the radii τ = 2^jr', 0 ≤ j < J_0, satisfies θ(0,τ) ≥ c_2D_*(r_*/τ)^{s/3}, c_2 = c_4/4.* In 𝔇^e(r') the terms with j ≥ J_0 sum up to ≤ 2^{-J_0}𝔇^e(2^{J_0}r') ≤ C2^{-J_0}D_*(r_*/r')^{A_2} ≤ (c_4/4)D_*(r_*/r')^{s/3} for a suitable J_0, and 𝔣(r') ≤ 𝔇^e(ρ) ≤ (2e/C_2)D_*(r_*/r')^{s/3} ≤ (c_4/4)D_*(r_*/r')^{s/3} if C_2 is large. With (12.4), Σ_{j<J_0}2^{-j}θ(0,2^jr') ≥ (c_4/2)D_*(r_*/r')^{s/3}, and the claim follows.
(e) Such a τ is heavy (with c_2/e). By (12.2) there is K_1 with μ(B(0,τ/K_1)) ≤ 2D_*(K_1r_*/τ)^{A_2}(τ/K_1)^s ≤ (2e/c_2)K_1^{-2s/3}μ(B(0,τ)) ≤ ½μ(B(0,τ)). So the annulus τ/K_1 ≤ |x| < τ contributes at least ½c_3θ(0,τ)³τ^s ≥ c_5D_*³r_*^s to 𝔽(r'') for every r'' ≥ K_2τ. Apply this to r' = K_3^ir_*, i = 1, 2, …, with a large K_3: the annuli are disjoint, and there are at least c_6/β of them with K_2τ ≤ 𝖫r_*, if β is small. So with r'' = 𝖫r_* and (12.3), 11.3(a)
 (c_6/β)c_5D_*³r_*^s ≤ 𝔽(r'') ≤ C𝔇^e(r'')³r''^s ≤ CD_*³r_*^s(r''/r_*)^{3β} = Ce³D_*³r_*^s.
This is impossible for β < c_7. So (12.1) holds for β = min(c_7/2,s/6), with C = C_2. ∎

## 13. Two levels

**13.1. Parameters and the first level.** Let C_𝔣 = C_𝔣(d,s) be the constant for the functions 𝔣 in 13.2, and β = β(d) ∈ (0,1/3] the number of Theorem 12.1 for this C_𝔣. Put ε_* = β/4, and suppose that μ(B(0,T)) ≤ C_*T^g with g = 1+β/12 for a sequence T → ∞. T always belongs to this sequence and is large. Further parameters, chosen after β: ε_1 ≤ ε_*/100, a', ε_4 > 0, all small; ε_2 = ε_1, ε_3 = ε_1/2. Constants C, c may depend on μ and on all parameters, unless said otherwise.
*Case I: t ≥ T^{5/6}.* For ρ = T^{5/6}/8, 𝔇_T(ρ)+aρ ≤ CMρ^{-s} (aρ ≤ at^{s+1}ρ^{-s}), so 11.3(a) with the basic example gives c_μ ≤ 𝔽(ρ) ≤ C(Mρ^{-s})³ρ^s and M ≥ cT^{(5/6)(2s/3)} = cT^{10/9}: impossible. From now on t < T^{5/6}.
*First level.* Let t ≤ ρ ≤ T^{1-ε_1/2}. 11.2 (basic example, Λ large depending on ε_1) gives 𝔽(ρ) ≤ C(aρ)²M = C(aρ)³(t/ρ)^{s+1}ρ^s, exactly as in the proof of 5.1; with (11.4) and s/3 < A_1 we get (5.2) and (5.3) with A_1 instead of A. For ρ = t: c_μ ≤ C(at)³t^s and a ≤ C/T, so

**[Note of the integrator, 30 December 2026, F2.]** The bounds (5.2), (5.3) are obtained for t ≤ ρ ≤ cT^{1-ε_1/2} with a small numerical constant c, because (11.4) with R = 16ρ contains 𝔽(128ρ). They are used only for ρ ≤ T^{1-ε_1}.

(13.1) t^{3+s} ≥ cT³, t²/T ≥ cT^{1/5}.
Now 5.2, 6.1, 6.2, 6.3 of Part I hold with ε_0 = 1/6 and the present ε_1, ε_2, ε_3 (their proofs use s > 1, (5.2), (5.3), ε_3 < ε_2, ε_1+ε_2 ≤ ε_0, sε_1 ≤ (s-1)ε_0), with one change: tr_P𝐀 ≥ (p-s-1)a is now used with p = k+2 ≤ d; so α_{k+2} ≥ a/(k+2), c_s := 1/(k+2), and **dim L_0 ≤ k+1**. We write L_1, N_1, b_1, Y_1 for L_0, N, b, Y. So Y_1(r) ≤ CT^{ε_1-1}r² for t_+ ≤ r ≤ T^{1-ε_1}, t_+ = T^{ε_1}t, |b_1| ≤ min(Y_1(t_+),CT^{ε_3}t).

**13.2. The effective field.** *(A) dim L_1 ≤ k.* Put λ = 1, t_2 = t, L_2 = L_1, q' = q, 𝔣(r) = C_0ar. *(B) dim L_1 = k+1.* Then A_0 := 𝐀|_{L_1} has the eigenvalues α_1 ≤ … ≤ α_{k+1} < a with α_1+…+α_{k+1} ≥ (k-s)a = 0. So λ := α_{k+1}/a ∈ [0,1), and α_1 ≥ -kλa. Put t_2 = (M/(λa))^{1/(s+1)} ≥ t (t_2 = ∞ if λ = 0), q' = q_{L_1} and
 𝔣(r) = C_0a{λr+max(min(r,T^{2ε_1-1}r²),T^{2ε_1-1}t_+²)}.
*(11.2) holds with C_0 = C_0(d,s), and 𝔣 is as required with C_𝔣 = C_𝔣(d,s).* In case (B): q+F(x)-q_{L_1} = 𝐀(x_{N_1}-b_1)+A_0x_{L_1}+(F-𝐀x), |A_0x_{L_1}| ≤ kλa|x|, |F-𝐀x| ≤ C(a/T)|x|². For x ∈ E, |x| ≤ 2R ≤ T^{1-ε_1}, |x_{N_1}-b_1| ≤ CT^{ε_1-1}max(2R,t_+)², and also ≤ 3R if R ≥ t_+; for large T, T^{ε_1} absorbs the C. For 2R > T^{1-ε_1} use |q_{N_1}| ≤ sa|b_1| ≤ aR and |F| ≤ CaR. The other properties are clear (a ≤ C(d,s)/T). In all cases
(13.2) 𝔇_T(r) ≤ CMr^{-s} (0 < r ≤ T/4).
*Regime D:* case (B) and λT < T^{ε_*}t_2. *Regime F:* λT ≥ T^{ε_*}t_2, or case (A) (where the inequality is also true).

**13.3. Regime D is impossible.** Let t_3 = (MT/a)^{1/(s+2)}. Then t_3^{s+2} = t^{s+1}T, so (t_3/t)^4 = T/t ≥ T^{1/6}, t_3 ≥ t_+, and t_3 ≤ T^{(5/2+1)/4} = T^{7/8}. Mt_3^{-s} = at_3²/T. If λ > 0, λT = t_3^{s+2}/t_2^{s+1}, so (t_3/t_2)^{s+2} < T^{ε_*} and λt_3 = (t_3²/T)(t_3/t_2)^{s+1} ≤ T^{ε_*}t_3²/T. With (13.2) and the formula for 𝔣, 𝔇^e(t_3) ≤ CT^{ε_*}at_3²/T. Theorem 12.1 with ρ = t_3, r = 1 gives (0 ∈ E)
 0 < c_μ = μ(B(0,1)) ≤ CT^{ε_*}at_3^{2+s/3-β}/T.
With a ≤ C/T, t_3^{8/3-β} ≥ cT^{2-ε_*}, and M = at_3^4/T ≥ cT^{-ε_*}t_3^{4/3+β} ≥ cT^{-ε_*+(2-ε_*)(4/3+β)/(8/3-β)}. Since 2(4/3+β)/(8/3-β) = 1+3β/(8/3-β) ≥ 1+9β/8 and (4/3+β)/(8/3-β) < 1, M ≥ cT^{1+9β/8-2ε_*} = cT^{1+5β/8}, a contradiction.

**13.4. Regime F, second level.** Put ϖ = λa, T_2 = λT^{1-3ε_1}. So M = ϖt_2^{s+1}, t ≤ t_2 ≤ T^{-ε_*}λT.

**Lemma 13.1.** (a) 𝔇^e(ρ) ≤ Cϖρ for t_2 ≤ ρ ≤ 4T_2; 𝔣(ρ) ≤ Cϖt_2 and 𝔇^e(ρ) ≤ Cϖt_2(t_2/ρ)^s for ρ ≤ t_2. (b) For t_2 ≤ ρ ≤ 4T_2, p, x ∈ B(0,2ρ), 0 < r ≤ 8ρ: θ(p,r) ≤ Cϖρ(t_2/ρ)^{(s+1)/3}(ρ/r)^{A_1} and ∫_{|x-y|<4ρ}|x-y|^{1-s}dμ(y) ≤ Cϖρ²(t_2/ρ)^{(s+1)/3}. (c) In case (B) |q_{L_1}| ≤ CT^{ε_3}ϖt_2.
*Proof.* (a) By (13.2) 𝔇_T(ρ) ≤ Cϖρ(t_2/ρ)^{s+1}. If t_2 ≤ ρ ≤ 4T_2, T^{2ε_1-1}ρ² ≤ λρ and T^{2ε_1-1}t_+² ≤ T^{4ε_1-1}t_2² ≤ λt_2. For ρ ≤ t_2 use 𝔣(ρ) ≤ 𝔣(t_2). (b) Let t_2 ≤ R ≤ 2^9T_2. In 11.2, 𝔇^e(8^iR)² ≤ C8^{4i}(ϖR)², the masses are ≤ M, and (R/T)^ΛT^s ≤ (ϖR)²M for large Λ, as ϖR ≥ ϖt_2 = Mt_2^{-s} ≥ cT^{-s}. So 𝔽(R) ≤ C(ϖR)²M = C(ϖR)³(t_2/R)^{s+1}R^s. Insert this in (11.4) with R = 16ρ, and use A_1 < 1. (c) As in Lemma 5.2, with t_2, ϖ, (b) and with X = fe, e ∈ L_1, |e| = 1: (q+F)·e = q_{L_1}·e+O(ϖt_2), since |A_0| ≤ kϖ and at_2²/T ≤ ϖt_2. ∎

**Proposition 13.2 (thinness).** In regime F there is a subspace L_2 with dim L_2 ≤ k such that every x ∈ E with |x| ≤ T^{ε_1}t_2 has a distance ≤ w_2 := T^{6ε_1}t_2²/(λT) from L_2.
*Proof.* In case (A) this is 6.3. In case (B) we repeat Section 6 inside L_1. As in 6.1 choose η ≤ η_* such that [η²ϖ,ηϖ) contains no eigenvalue of A_0. Let N_2 ⊂ L_1 be the span of the eigenvectors with α ≥ ηϖ, and L_2 = L_1⊖N_2. As α_{k+1} = ϖ, N_2 ≠ {0} and dim L_2 ≤ k. Let b_2 ∈ N_2, A_0b_2 = -q_{N_2}, so |b_2| ≤ CT^{ε_3}t_2. On N_2 the eigenvalues lie in [ηϖ,ϖ].
*Lemma 6.2 for x_{N_2}-b_2, T^{ε_1}t_2 ≤ r ≤ T_2:* the proof is the same with a, t replaced by ϖ, t_2; n ∈ N_2, so n·(q+𝐀x) = n·A_0(x_{N_2}-b_2); |F-𝐀x| ≤ Car²/T ≤ CT^{-3ε_1}ϖr is small compared with ϖr; (b) replaces (5.2), (5.3); and ϖr ≥ ϖt_2 ≥ cT^{-s}.
*Proposition 6.3:* let Y(r) = sup{|x_{N_2}-b_2|: x ∈ E, |x| ≤ r}, Ψ(x) = |x_{N_2}-b_2|²-ℓ|x_{L_2}|^6, and replace a, t, T_1 by ϖ, t_2, T_2. For x ∈ E, r ≤ |x| ≤ 2r we have |x_{N_1}| ≤ 2Y_1(2r) ≤ CT^{ε_1-1}r² ≤ r/4 and |x_{N_2}| ≤ r/4, hence |x_{L_2}| ≥ r/2. ∇Ψ ∈ L_1, so (q+𝐀x)·∇Ψ = 2(x_{N_2}-b_2)·A_0(x_{N_2}-b_2)-6ℓ|x_{L_2}|⁴x_{L_2}·(q+A_0x_{L_2}) ≥ 2ηϖ|x_{N_2}-b_2|²-C_2Y_2²(η²ϖ+|q_{L_1}|/r), Y_2 := Y(2r). The points |y| ≥ T_2/2 in (ii) give ≤ CY_2MT_2^{-s} = CY_2ϖt_2^{s+1}T_2^{-s} ≤ CY_2at_2²/T, because (t_2/(λT))^{s-1} ≤ T^{-(s-1)ε_*} ≤ T^{-3sε_1}. After division by ϖ the error terms with r²/T become r²/(λT). So Y(r') ≤ θ_0Ȳ+Cr²/(λT), and since Z(ρ) ≤ 2/ρ ≤ C/T_2 for ρ near T_2, Y(r) ≤ CT^{3ε_1}r²/(λT) for T^{ε_1}t_2 ≤ r ≤ T_2. With r = T^{ε_1}t_2: |x_{N_2}| ≤ 2Y(r) ≤ CT^{5ε_1}t_2²/(λT), |x_{N_1}| ≤ 2Y_1(r) ≤ CT^{3ε_1}t_2²/T. ∎

## 14. The Liouville theorem for s = k

In this section k ≥ 2 is any integer, s = k, and all measures live on ℝ^k; U_r[·] is defined in Section 10.

**Proposition 14.1.** Let 0 < A_1 < 1, a' > 0, and let ν be a measure on ℝ^k with
(L1) ν(B(p,r)) ≤ C_1ρ^{-a'}(ρ/r)^{A_1}r^k for |p| ≤ ρ, 0 < r ≤ ρ, ρ ≥ 1; (L2') ∬_0^∞|U_r[χ_ρν]|²(dr/r)d(χ_ρν) ≤ C_1ρ^{k-3a'} for ρ ≥ 1;
(L3) ½∬K(x-y)·(X(x)-X(y))dν(x)dν(y) = 0 for all X ∈ Lip_0(ℝ^k;ℝ^k).
Then ν = 0.

*Proof.* We follow Section 7 with α = k+1-s = 1, 2(k-s) = 0, κ' = κ. The exponent κ runs through (0,κ_*] with a fixed κ_* ∈ (0,1); κ_* is chosen in 14.6 and depends only on k. The constants C, c do not depend on κ. The new points are the logarithmic a priori bound (14.3), the commutator estimate (Lemma 14.2 and (14.1)), which must be uniform for κ → 0, and the bound for ∇V^χ (14.4), because K = K_k is now a kernel of a singular integral on ℝ^k.

**14.1. Notation (7.1).** Let R_j = ∂_j(-Δ)^{-1/2} (bounded on L^p(ℝ^k), 1 < p < ∞, R_j* = -R_j), R = (R_j). For smooth, rapidly decreasing q
 V[q] := K_k∗q = -c_RR q (principal value), W[q] := K_{k+κ}∗q = -c_4∫_0^∞v^{(1-κ)/2-1}∇q_vdv, c_R, c_4 > 0 (c_4 bounded above and below).
g(σ) = ‖∇ω_σ‖_3 is non-increasing; b(σ) = σ^{1/2}g(σ), a_κ(σ) = σ^{-κ/6}b(σ), I_κ(τ) = ∫_τ^∞a_κ³dσ/σ, as in 7.1.

**14.2. Positivity and coercivity (7.2, 7.3).** *The statements 7.2, 7.3 and Lemma 7.2 hold for s = k and κ' = κ ∈ (0,κ_*].* Changes in 7.2: near y = x the bracket in Q_x is (κ/2)(y-x)·∇w(x)+O(|y-x|²), so Q_x and I_x are principal values (limits of the integrals over |y-x| > ϵ; q is smooth); the exchange of the integrations for ∫Q_xq dx is done for |x-y| > ϵ, and the truncated singular integrals converge in L². The partial integration for I_x reads ∫_0^∞[rw̄'-(1-κ/2)w̄]r^{-2}dr = (κ/2)∫_0^∞w̄r^{-2}dr, as w̄/r → 0 at 0 and ∞; the last integral is a negative multiple of (-Δ)^{1/2}w(x), w is a negative multiple of (-Δ)^{-(1-κ)/2}q, so again I_x = c_6κ(-Δ)^{κ/2}q(x). Q̃_x converges absolutely, since q̃_x(x) = 0. In the proof of (7.3) one needs in ℝ^{k+1}: k+κ_* < k+1; (P), which holds as k+κ ≥ (k+1)-3; s' = k+κ > k; the integrability of the majorants near 0 (2k+2-(s+s') = 2-κ > 0), at ∞ (2k-(s+s') = -κ < 0; in the region |y| ≤ |z|/2 the integral over 1 < |y| < |z|/2 gives log|z|, and ∫_{|z|>1}|z|^{-k-κ}log|z|dz < ∞) and on the diagonal (s'-1 < k). The constants in [Ref, (3.6), (3.7)] are uniform for κ ∈ (0,κ_*], and s may be an integer there. 7.3 and Lemma 7.2 are statements about the exponent κ' on ℝ^k; their proofs do not change.

**14.3. The commutator (7.4), uniformly in κ.** Let ω be a finite measure with compact support on ℝ^k and ω(B(x,r)) ≤ Cr^{k-A_1} for r ≤ 1. For 0 < u ≤ v let B(u,v) = ∫∂_iω_u(∂_iR_jω_u)∂_jω_vdx (sum over i, j).

**Lemma 14.2.** |B(u,v)| ≤ C{u^{-1/2}b(u)+v^{-1/2}b(v/2)}v^{-1}b(v/2)[b(v/2)+∫_{u/2}^vb(y)dy/y].
*Proof.* Put X_j = ∂_jω_v, ω_u = ω_v+f, f = -∫_u^vΔω_ydy. Since ‖D^{m+1}ω_y‖_3 ≤ Cy^{-m/2}g(y/2): ‖f‖_3 ≤ C∫_{u/2}^vb(y)dy/y, ‖∇f‖_3 ≤ 2g(u), ‖X‖_3 ≤ g(v/2) ≤ Cv^{-1/2}b(v/2), ‖∇X‖_3+‖D²ω_v‖_3 ≤ Cv^{-1}b(v/2). The term without f is ≤ C(v^{-1/2}b(v/2))³. In the two terms with one f move ∂_i (and R_j) away from f by partial integration: they are ≤ C‖f‖_3v^{-1}b(v/2)v^{-1/2}b(v/2). Finally, with G_i = ∂_if and R_j* = -R_j,
 ∫G_i(R_jG_i)X_jdx = -½∫G_i[R_j,X_j]∂_if dx, [R_j,X_j]∂_if = [R_j∂_i,X_j]f-R_j((∂_iX_j)f),
and by Calderón's commutator theorem (A. P. Calderón, *Commutators of singular integral operators*, Proc. Nat. Acad. Sci. 53 (1965)) ‖[R_j∂_i,X_j]f‖_{3/2} ≤ C‖∇X‖_3‖f‖_3. So this term is ≤ Cg(u)·v^{-1}b(v/2)·‖f‖_3, and g(u) = u^{-1/2}b(u). ∎

**[Note of the integrator, 30 December 2026, F4.]** Exact reference: Proc. Nat. Acad. Sci. U.S.A. 53 (1965), 1092-1099, Theorem 2, for the even kernel h = ∂_i(x_j|x|^{-k-1}), with r = p = 3, q = 3/2. The theorem is not needed: X is smooth at the scale √v, and a Taylor expansion of X gives the bound; see Lemma 11.2 of the paper.


*For τ > 0 and κ ∈ (0,κ_*]:* 
(14.1) T_κ(ω_τ) ≤ ⟨𝒱,W[ω_{2τ}]⟩+C_8Θ_κ(τ), Θ_κ(τ) = ∫_0^∞ϖ(σ/τ)a_κ(σ)³dσ/σ, ϖ(u) = min(u,1/u)^{1/3}.
*Proof.* (7.6) holds as before, if its last term is read as lim_{δ→0}∫_δ^τ(∫…dx)du; the limit exists, because the other terms converge. With X = W[ω_τ], e^{(τ-u)Δ}X = W[ω_{2τ-u}], the last term in (7.6) is at most C∫_0^τ∫_{2τ-u}^∞(v-2τ+u)^{-(1+κ)/2}|B(u,v)|dvdu. As g is non-increasing, b(y) ≤ C∫_{y/2}^yb(z)dz/z. Let β_l = ∫_{2^{l-3}τ}^{2^{l+1}τ}b(z)dz/z, l ∈ ℤ. For u ∈ [2^{-i-1}τ,2^{-i}τ], v ∈ [2^jτ,2^{j+1}τ], i, j ≥ 0, Lemma 14.2 gives |B(u,v)| ≤ C{(2^{-i}τ)^{-1/2}β_{-i}+(2^jτ)^{-1/2}β_j}(2^jτ)^{-1}β_jΣ_{-i-1≤l≤j+1}β_l. The integral of (v-2τ+u)^{-(1+κ)/2} over the v-interval is ≤ C(2^jτ)^{(1-κ)/2}, uniformly for κ ≤ κ_* < 1. By Hölder's inequality β_l ≤ C(2^lτ)^{κ/6}A_l, A_l³ = ∫_{2^{l-3}τ}^{2^{l+1}τ}a_κ³dz/z. The powers of τ cancel, 2^{lκ/6} ≤ C2^{jκ/6}, and the sum is at most
 CΣ_{i,j≥0}2^{-i/2-j/2}(A_{-i}+A_j)A_jΣ_{-i-1≤l≤j+1}A_l ≤ CΣ_{i,j≥0}2^{-i/2-j/2}Σ_{-i-1≤l≤j+1}(A_{-i}³+A_j³+A_l³) ≤ CΣ_{l∈ℤ}2^{-|l|/3}A_l³ ≤ CΘ_κ(τ). ∎

**14.4. The boundary term (7.5).** Let ν be as in 14.1, ω = χν, V^χ(x) = ∫K(x-y)(χ(y)-χ(x))dν(y). *Then |⟨𝒱,W[ω_{2τ}]⟩| ≤ C_{10} for 0 < τ ≤ 1, κ ∈ (0,κ_*]; here C_{10} may depend on κ_*, a', A_1, C_1.*
*Proof.* (a) ⟨𝒱,X⟩ = ∫X·V^χdω, as in 7.5(a); V^χ is bounded and continuous on ℝ^k (A_1 < 1, a' > 0).
(b) *Logarithmic bounds.* For ω and for ν' := χ_{16}ν, and 0 < σ ≤ 1:
(14.3) ‖ω_σ‖_3+‖ν'_σ‖_3+σ^{1/2}(‖∇ω_σ‖_3+‖∇ν'_σ‖_3) ≤ C(1+log(1/σ))^{1/3}.
Let F_r, U_r belong to ω. As in 11.2(i), r^{-k}ω(B(y,r)) ≤ CΣ_{l≥1}2^{-lk}F_{2^{-l}r}(y) and F_{r'}(y) ≤ F_1(y)+∫_{r'}^1|U_τ(y)|dτ/τ. So for r ≤ 1, r^{-k}ω(B(y,r)) ≤ C+C(1+log(1/r))^{1/2}(∫_0^1|U_τ(y)|²dτ/τ)^{1/2}, and by (L2') (ρ = 1) ∫(r^{-k}ω(B(y,r)))²dω(y) ≤ C(1+log(1/r)). As in 7.5(b), ∫ω_σ³dx ≤ CΣ_le^{-c4^l}∫(σ^{-k/2}ω(B(y,2^l√σ)))²dω(y) ≤ C(1+log(1/σ)). For ν' use ρ = 16. The gradients: ‖∇ω_σ‖_3 ≤ Cσ^{-1/2}‖ω_{σ/2}‖_3.
(c) *The gradient of V^χ.* For 0 < u ≤ 1
(14.4) ‖∇V^χ_u‖_3 ≤ C(1+log(1/u))^{1/3}.
Let ν'' = ν-ν' (it lives on |y| ≥ 16) and V^χ = V'+V'' accordingly. V''(x) = -χ(x)∫K(x-y)dν''(y) has bounded first derivatives and compact support. V' = -c_R(R(χν')-χRν') in the sense of distributions (approximate ν' by smooth densities; |x-y|^{1-k} is uniformly integrable). For a distribution g let J_u(g) = e^{uΔ}(χg)-χg_u = ∫_0^ue^{(u-u')Δ}(2∇χ·∇g_{u'}+(Δχ)g_{u'})du' (differentiate e^{(u-u')Δ}(χg_{u'}) in u'). Then V'_u = -c_R{[R,χ]ν'_u+RJ_u(ν')-J_u(Rν')}. As χ is smooth, ∇[R,χ] is bounded on L³; and ‖∇J_u(g)‖_3 ≤ C∫_0^u(u-u')^{-1/2}(‖∇g_{u'}‖_3+‖g_{u'}‖_3)du'. For g = ν' and g = Rν' the integrand is ≤ C(u-u')^{-1/2}u'^{-1/2}(1+log(1/u'))^{1/3} by (14.3). This gives (14.4).
(d) *|∫V^χ·∇ω_{2σ}dω| ≤ C(1+log(1/σ)) for σ ≤ 1:* by the formula in 7.5(c) the integral is
 -½∫(div V^χ_σ)ω_σ²dx+2∫_0^σ∫(∂_iV^χ_u∂_iω_u)·∇ω_{2σ-u}dxdu ≤ C‖∇V^χ_σ‖_3‖ω_σ‖_3²+2g(σ)∫_0^σ‖∇V^χ_u‖_3g(u)du;
use (14.3), (14.4). For σ ≥ 1 it is ≤ Cσ^{-(k+1)/2}. Hence |⟨𝒱,W[ω_{2τ}]⟩| ≤ C∫_0^∞v^{(1-κ)/2-1}|∫V^χ·∇ω_{2τ+v}dω|dv ≤ C. ∎

**14.5. Regularity (7.6).** *I_{κ_*}(0) ≤ C for ω = χν.* From 14.2, (14.1), 14.4: I_κ(2τ) ≤ C_{11}Θ_κ(τ)+C_{12} for 0 < τ ≤ 1 and all κ ∈ (0,κ_*], where C_{11} depends only on k, κ_*. The absorption argument in 7.6 gives γ_0 = γ_0(k,κ_*) ∈ (0,1/6] such that ∫_0^1σ^{γ_0}a_κ³dσ/σ < ∞ implies I_κ(0) ≤ C_{12}. By (14.3) σ^{γ_0}a_κ³ ≤ Cσ^{γ_0-κ/2}(1+log(1/σ)), so this holds for κ = min(γ_0,κ_*); then go on in steps ≤ 2γ_0 up to κ_*, as in 7.6. ∎ (Here the uniformity of (14.1) for κ → 0 is needed: a bound with C_8 ~ 1/κ would only give γ_0 ~ κ with a small factor.)
*Consequence.* By scaling (ν^ρ(F) = ρ^{a'-k}ν(ρF) satisfies (L1), (L2'), (L3) with the same constants) this is also true for ν'. So g(σ) ≤ Cσ^{-1/2+κ_*/6} for σ ≤ 1, and the same for ν'; ω and ν' have densities in L³, ‖ω_σ‖_3+‖ν'_σ‖_3 ≤ C, and the proof of (14.4) now gives ‖∇V^χ_u‖_3 ≤ C for u ≤ 1, so ∇V^χ ∈ L³. Moreover for |z| ≤ 1, uniformly in τ ∈ [0,1],
(14.5) ‖ω_τ(·+z)-ω_τ‖_3 ≤ C|z|^{κ_*/3}: compare with ω_{τ+|z|²}, ‖Δω_σ‖_3 ≤ Cσ^{-1/2}g(σ/2).

**14.6. The end point (7.7).** Now 2β = s+1-k = 1, a_e(σ) = σ^{1/3}g(σ), I_e, Θ_e as in 7.7. *If κ_* is close enough to 1 (depending only on k), I_e(0) < ∞.* As in 7.7, X = ∇ω_τ in (7.6), and div V[q](x) = ∫(q(x)-q(y))|x-y|^{-k-1}dy (principal value) give
 cI_e(2τ) ≤ ½∫ω_τ²div V_τdx = -⟨𝒱,∇ω_{2τ}⟩+2∫_0^τ∫(∂_iω_u∂_iV_u)·∇ω_{2τ-u}dxdu.
Since ‖∇V_u‖_3 ≤ Cg(u), the last term is ≤ Cg(τ)∫_0^τg(u)²du = C∫_0^τ(u/τ)^{1/3}a_e(u)²a_e(τ)du/u ≤ CΘ_e(τ) (g(τ) ≤ Cτ^{-1}∫_{τ/2}^τg du). By 14.4(a), (d) with the bounds of 14.5, |⟨𝒱,∇ω_{2τ}⟩| ≤ C. So I_e(2τ) ≤ C_{13}Θ_e(τ)+C with C_{13} = C_{13}(k), and we conclude as in 7.7: there is γ_1(k) > 0, and κ_* ≥ 1-2γ_1 is enough. ∎

**14.7. The density is subharmonic (7.8, 7.9).** ν has a density 0 ≤ n ∈ L³_loc. *For 0 ≤ φ ∈ C_c^∞(ℝ^k): ∫n𝓛φ dy ≤ 0, 𝓛φ(y) = ∫(φ(y)-φ(x))|x-y|^{-k-1}dx (principal value).* The proof in 7.8 works with the following changes. V = V[ω] = -c_RRn_1 ∈ L³. With X = φ∇Γ_δ(ω_τ), |X| ≤ C_δ|∇ω_τ|, the commutator is ≤ C_δg(τ)∫_0^τg(u)²du ≤ C_δΘ_e(τ), as in 14.6; the error in the formula for ⟨𝒱,e^{τΔ}X⟩ is O_δ(g(τ)∫_0^τg(u)du) = O_δ(τ^{κ_*/3}). div V^χ_τ → div V^χ in L³ by 14.5. The second part of the integrand is now ≤ C min(1,|x-y|)|ω_τ(x)-ω_τ(y)||x-y|^{-k-1}, for x or y in supp φ; for |x-y| ≤ 1 its integral over |x-y| ≤ ϵ is ≤ C∫_{|z|≤ϵ}|z|^{-k+κ_*/3}dz by (14.5), so it converges in L¹ as τ_j → 0, and the same bound allows δ → 0. Everything else is literally as in 7.8.
Finally 7.9 with (-Δ)^{1/2} (β = 1/2 is allowed in the mean value inequality, and ∫_{R_0}^{2R_0}R(|y|²-R²)_+^{-1/2}dR ≤ CR_0²|y|^{-1}): n_ε(p) ≤ CR_0^{-a'} for R_0 ≥ 1+|p|, so ν = 0. ∎

## 15. Compactness and end of the proof of Theorem G2

Regime F, notation of 13.4 (ϖ = λa, M = ϖt_2^{s+1}, w_2 = T^{6ε_1}t_2²/(λT)). Put h_2 = T^{ε_1}w_2 = T^{7ε_1}t_2²/(λT). As t_2 ≤ T^{-ε_*}λT, h_2 ≤ T^{-ε_*/2}t_2; as t_2 ≥ t and λ ≤ 1, h_2 ≥ t²/T → ∞ by (13.1).

**Proposition 15.1.** For every ε_4 > 0 and all large T: 𝔇^e(h_2) ≤ T^{ε_4}ϖt_2(t_2/h_2)^{a'}.
*Proof.* Suppose that this fails for T = T_j → ∞. Let r_j ∈ [h_2,t_2] be such that 𝔇^e(r)r^{a'} ≤ 2𝔇^e(r_j)r_j^{a'} for all r ∈ [h_2,t_2]. So 2𝔇^e(r_j)r_j^{a'} ≥ T^{ε_4}ϖt_2^{1+a'}. With 13.1(a), 𝔇^e(r_j) ≤ Cϖt_2(t_2/r_j)^s, we get J_j := t_2/r_j → ∞; and
(15.1) 𝔣(r) ≤ 𝔣(t_2) ≤ Cϖt_2 ≤ CT^{-ε_4}𝔇^e(r_j) for all r ≤ t_2.
Let ν_j(F) = μ(r_jF)/(r_j^s𝔇^e(r_j)). For 1 ≤ ρ ≤ J_j, 𝔇^e(ρr_j) ≤ 2ρ^{-a'}𝔇^e(r_j). So for fixed ρ ≥ 1 and large j, 11.3(a) (the radii are ≤ t_2 ≤ T^{1-ε_*}) and (11.4) give, with C independent of ρ, j,
(15.2) ν_j(B(p,r)) ≤ Cρ^{-a'}(ρ/r)^{A_1}r^s (|p| ≤ ρ, 0 < r ≤ ρ), ∬_0^∞|U_r[χ_ρν_j]|²(dr/r)d(χ_ρν_j) = 𝔽(ρr_j)/(r_j^s𝔇^e(r_j)³) ≤ Cρ^{s-3a'}.
*Non-triviality.* By (15.1) 𝔇_T(r_j) ≥ ½𝔇^e(r_j). For fixed i_0, 𝔇_T(r_j) = Σ_{i<i_0}2^{-i}θ(0,2^ir_j)+2^{-i_0}𝔇_T(2^{i_0}r_j), and the last term is ≤ 2^{1-i_0(1+a')}𝔇^e(r_j) ≤ ¼𝔇^e(r_j) for a suitable i_0. So ν_j(B(0,2^{i_0})) ≥ c > 0.
*Support.* By 13.2 and r_j ≥ h_2, all points of supp ν_j∩B(0,T^{ε_1}J_j) have a distance ≤ w_2/h_2 = T^{-ε_1} from L_2. Rotate so that L_2 ⊂ ℝ^k×{0}. A subsequence of ν_j converges weakly to a measure ν ≠ 0 on ℝ^k. (L1) follows from (15.2). (L2') also: x ↦ U_r[χ_ρν_j](x) converges to U_r[χ_ρν](x) locally uniformly in (x,r) ∈ ℝ^d×(0,∞); restrict r to [ϵ,1/ϵ], let j → ∞ and then ϵ → 0.
*(L3).* Let X ∈ Lip_0(ℝ^k;ℝ^k), supp X ⊂ B(0,ρ_1), X̂(x',x'') = X(x')χ(x''), and n ≥ 4ρ_1+8. In (5.4) (with X̂(·/r_j)) let us separate the pairs with one point in {nr_j ≤ |y| < T/8}. For x ∈ supp X̂(·/r_j), ∫_{nr_j≤|y|<T/8}[K(x-y)-K(-y)]dμ(y) is ≤ C(ρ_1+2)r_j∫_{nr_j≤|y|<T/8}|y|^{-s-1}dμ ≤ C(ρ_1+2)n^{-1}𝔇_T(nr_j) ≤ C(ρ_1+2)n^{-1-a'}𝔇^e(r_j); and |q+F(x)-q'| ≤ 𝔣((ρ_1+2)r_j) ≤ CT^{-ε_4}𝔇^e(r_j) on E by (11.2), (15.1). So, after scaling,
 ½∬_{B(0,n)²}K(x-y)·(X̂(x)-X̂(y))dν_jdν_j = -∫(q_j^n+F_j^n)·X̂dν_j, |F_j^n| ≤ C(ρ_1+2)(n^{-1-a'}+T^{-ε_4}),
with constant vectors q_j^n. From here on the proof of (L3) is the one in 8.1: the left sides are bounded, hence also the q_j^n; j → ∞ and n → ∞ give ½∬K(x-y)·(X(x)-X(y))dνdν = -q·∫X dν, and q = 0 by the test fields X = f_Re.
By Proposition 14.1 ν = 0, a contradiction. ∎

**15.2. Regime F is impossible.** By 11.3(a) at h_2 (→ ∞) and 15.1, c_μ ≤ 𝔽(h_2) ≤ C𝔇^e(h_2)³h_2^s ≤ CT^{3ε_4+3a'}(ϖt_2)³h_2^s. Let σ_0 = ε_4+a'+7sε_1/3. Then ϖt_2 ≥ cT^{-σ_0}(λT/t_2²)^{s/3}, and M = (ϖt_2)t_2^s ≥ cT^{-σ_0}(λTt_2)^{s/3}. With s = 2:
(15.3) M^{3/2} ≥ cT^{-3σ_0/2}λTt_2.
We have λT ≥ T^{ε_*}t_2, and M = λat_2³ ≤ Cλt_2³/T, i.e. λT ≥ cMT²t_2^{-3}. Insert both lower bounds in (15.3): M^{3/2} ≥ cT^{ε_*-3σ_0/2}t_2² and M^{1/2} ≥ cT^{2-3σ_0/2}t_2^{-2}. The product is M² ≥ cT^{2+ε_*-3σ_0}, that is M ≥ cT^{1+ε_*/2-3σ_0/2} = cT^{1+β/8-3σ_0/2}. For small a', ε_4, ε_1 this contradicts M ≤ C_*T^{1+β/12}.
By 13.1 (Case I), 13.3 (regime D) and 15.2 (regime F) there is no sequence T → ∞ with μ(B(0,T)) ≤ C_*T^{1+β/12}. So lim_{R→∞}R^{-1-β/12}μ(B(0,R)) = ∞, and Theorem G2 holds with ε(d) = β(d)/12. ∎

## 16. Remarks

1. *What is new compared with Part I.* For s = 2 the matrix 𝐀 may have k+1 = 3 non-positive or very small eigenvalues (trace condition: the sum of the 3 smallest ones is only ≥ 0), so E∩B(0,t) may be spread along a 3-plane, where the Liouville theorem for ℝ^k is not available. If the smallness λ of α_3 is moderate (regime F), the inner cluster is still thin around a 2-plane, on a slightly larger scale t_2; if λ is extremely small (regime D), the cubic estimate at the scale t_3 gives exactly the exponent s/2 = 1, and the small gain of Section 12 decides.
2. *Where s = 2 is used.* Sections 11 and 14 work for s = k ∈ {2,3} (14 for all k), Section 12 for 1 < s ≤ 3. Without the small gain, 13.3 gives the exponent 4s/(s+6), which is ≥ s/2 only for s ≤ 2 (it is 1 for s = 2 and 4/3 < 3/2 for s = 3); so s = 3 stays open. Also (11.4) has the exponent s/3 = 1 for s = 3.
3. ε(d) = β(d)/12 with β from Theorem 12.1. β could be computed from the constants there, but no value is claimed.
