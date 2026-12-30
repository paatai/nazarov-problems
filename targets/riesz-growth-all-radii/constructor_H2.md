Curated by Paata Ivanisvili

> **Note after the checks (30 December 2026).** Hostile audit: VALID (`audit_hostile_H2.md`), seven small points C1-C7 (six cosmetic, one credit) with complete texts in Section 4 of the audit. Blind reconstruction: PROVED, all three statements (`blind_reconstruction_H2.md`). The text below is the audited text, unchanged (md5 32bfd8e0f1022b0103bcebbffcda5de7). The paper `paper/reflectionless-growth-all-radii` contains the proof with all fixes.

# N055: growth for all large radii, 3 < s <= 4, in every dimension (constructor H, second report)

30 December 2026. It continues `targets/riesz-growth-all-radii/constructor_G.md` ([G], md5 b310cdc0…, audited) and `constructor_G2.md` ([G2], md5 9fc37ad2…). [Ref] = `targets/reflectionless-square-function/constructor_A.md`; [V] = `paper/reflectionless-all-dimensions/main.tex`; [H] = `targets/riesz-growth-all-radii/constructor_H.md`.

**Status: complete; every step was checked while it was written, and the whole text was re-read once by the author. Not audited.**

## 1. Claims

K(x) = x|x|^{-s-1}, θ(x,r) = r^{-s}μ(B(x,r)). "Nice" and "reflectionless" as on the sheet of N055 and in [G].

**Theorem H2.** Let 3 < s <= 4 and let d > s+1 be any integer. Let μ ≠ 0 be a nice reflectionless measure for the s-Riesz transform in ℝ^d.
(a) If 3 < s < 4, then lim_{R→∞}R^{-g}μ(B(0,R)) = ∞ for every g < (2s-1)/3. Note (2s-1)/3 - s/2 = (s-2)/6 > 0.
(b) If s = 4, there is ε = ε(d) > 0 with lim_{R→∞}R^{-2-ε}μ(B(0,R)) = ∞.
So the answer to Question 10.4 is YES for 3 < s <= 4 in every dimension.

What is new compared with [G], [G2]: the condition (P) of [Ref] (s <= 3, or s >= d-3, or d <= 11) is not used in ℝ^d. It is replaced by two other forms that are positive for 3 < s <= 4 (even for 3 < s < 5) in every dimension: the form with ONE fixed centre and the field |x-p|^{1-s}(x-p) (Section 4), and the cubic form ∫(K_s∗ν)·(K_3∗ν)dν, which is the form of [Ref, Theorem 4] with the smaller exponent 3 (Section 3). On the k-planes, k = 4, which carry the blow-up limits, (P) holds automatically; there the a-priori information that is lost is regained by a bootstrap (Section 6).

The estimate with one fixed centre was found independently, at about the same time, by constructor R (`targets/riesz-growth-integers/constructor_R2.md`); his version is valid for more pairs (s,d). The uniform small gain (Theorem 4.3) and Section 6 are not in his text.

## 2. Claim ledger

| No. | Statement | Status |
|---|---|---|
| H2.1 | mean estimate, every centre, all d (Section 3) | [proof written] |
| H2.2 | centre estimate and small gain, every centre, all d (Section 4) | [proof written] |
| H2.3 | potential bound and thinness (Section 5) | [proof written], uses [G, Section 6] |
| H2.4 | bootstrap on ℝ^4; Liouville theorem with the weak a-priori bound (Section 6) | [proof written], uses [G, 7.1], [G2, 14.1], [Ref, Sections 3–5] |
| H2.5 | proof of Theorem H2(a) (Section 7) | [proof written] |
| H2.6 | proof of Theorem H2(b): two levels (Section 8) | [proof written], uses [G2, 13.2, 15.1] |

## 3. The mean estimate

**3.0. Conventions.** 3 < s <= 4, d > s+1, k = 4. μ is 1-nice (θ <= 1), reflectionless, μ ≠ 0, 0 ∈ E := supp μ; so c_μ := μ(B(0,1)) > 0. T is a large radius of a sequence with μ(B(0,T)) <= C_*T^g; M, a, t, q, F, **A** are as in [G, 5.1, 5.2]: M = μ(B(0,T)), a = ∫_{|y|>=T/8}|y|^{-s-1}dμ <= C/T, t = (M/a)^{1/(s+1)}, and (5.4) of [G] holds. (These parts of [G] do not use that s is not an integer, nor (P); a > 0 is shown in 5.1.) Sections 3 and 4 do not use the growth of μ(B(0,T)); they hold for all large T. χ is the cut-off of [G] (χ = 1 on B(0,1), supp χ ⊂ B(0,2)), χ_{p,R}(x) = χ((x-p)/R). For |p| <= T/2^{13} and 0 < r <= T/4 put
 𝔇_T(p,r) = Σ_{j>=0, 2^jr<=T/4}2^{-j}θ(p,2^jr)+(r/T)θ(0,T/2).
Then 𝔇_T(p,λr) <= Cλ𝔇_T(p,r) for λ >= 1, 𝔇_T(p,r) <= C𝔇_T(p,8r), 𝔇_T(p,r) >= c_μ(r/T)(T/2)^{-s}, and 𝔇_T(p,r) <= C𝔇_T(0,r) if |p| <= r.
*Effective field.* As in [G2, (11.2)] let q' ∈ ℝ^d and let 𝔣: (0,T/16] → (0,C_𝔣] be non-decreasing with 𝔣(λr) <= C_𝔣λ²𝔣(r) for λ >= 1 and |q+F(x)-q'| <= 𝔣(r) for x ∈ E∩B(0,2r), r <= T/32. *Basic example:* q' = q, 𝔣(r) = C(d,s)ar. Put
 𝔣_p(r) = C_𝔣'𝔣(max(|p|,r)), 𝔇^e_p(r) = 𝔇_T(p,r)+𝔣_p(r), 𝔇^e = 𝔇^e_0.
With C_𝔣' = C_𝔣'(C_𝔣) we have |q+F(x)-q'| <= 𝔣_p(r) on E∩B(p,2r) (there |x| <= 3max(|p|,r)). Moreover
(3.0) 𝔇^e_p(λr) <= Cλ²𝔇^e_p(r) (λ >= 1), θ(p,r) <= 𝔇^e_p(r), 𝔇^e_p(r) <= C𝔇^e(r) if |p| <= r.
Constants C, c depend on d, s, C_𝔣 and on parameters that are named; they do not depend on p, R, T.

**3.1. The field of ν = χ_{p,R}μ, R <= T/64.** By [G2, Lemma 11.1] (its proof is translation invariant: use S_δ(p) instead of S_δ(0)) the fields K_{s,δ}∗ν are bounded on supp ν uniformly in δ and converge weakly in L²(ν) to a function V with |V| <= C, ∫V dν = 0 and
(3.1) V = V^{00}-χ_{p,R}(Q_{p,R}+(q+F-q')), Q_{p,R} = q'+∫_{|y-p|>=4R,|y|<T/8}K(p-y)dμ(y), |V^{00}(x)| <= C{e_R(x)+𝔇_T(p,R)}, e_R(x) = R^{-1}∫_0^{2R}θ(x,τ)dτ; for |x-p| <= R/2 even |V^{00}(x)| <= C𝔇_T(p,R),
because then χ_{p,R}(y) ≠ χ_{p,R}(x) = 1 only for |y-p| > R. Also |Q_{p,R}| <= C. For every bounded Lipschitz field X
(3.2) ½∬K(x-y)·(X(x)-X(y))dν(x)dν(y) = ∫V·X dν,
since the left side is lim_δ∫(K_{s,δ}∗ν)·X dν (dominated convergence, ∬|x-y|^{1-s}dνdν < ∞).
(3.2) also holds for W := K_3∗ν, K_3(x) = x|x|^{-4}: as θ <= 1 and s > 3, W is bounded and Hölder continuous with every exponent γ' < s-3, and ∬|x-y|^{γ'-s}dνdν < ∞.

**3.2. Lemma (positivity).** *Let h(ν) = ∬_0^∞θ_ν(x,r)²r^{s-3}(dr/r)dν(x). Then for ν = χ_{p,R}μ, with C = C(d,s),*
(3.3) h(ν) <= C∫V·W dν.
*Proof.* We use [Ref, Theorem 4 and Sections 3.4–5.4] with the exponents 3 and 3+κ_R = s, κ_R = s-3 ∈ (0,1]; the exponent there called s is 3, so (P) holds in every dimension; 3+κ_R = s < d; σ = 3+κ_R/2 = (s+3)/2 ∈ (3,7/2] is not an integer. (κ_R is fixed. For one fixed κ the proofs of [Ref, 5.3, 5.4] use (NI) only for this κ, and the hypothesis θ_ν <= 1 there only for the finiteness of the integrals.) In terms of our θ the weight there is (r^{-3}ν(B(x,r)))²r^{-κ_R} = θ_ν(x,r)²r^{s-3}. Let ν_ε = ν∗φ_ε. By [Ref, 5.4 and (3.8)]
 ∫∫_ε^∞θ_ν²r^{s-3}(dr/r)dν <= C∫(K_3∗ν_ε)·(K_s∗ν_ε)dν_ε+Cε^{-κ_R}∫_0^∞Φ_3(r)ω(r/ε)dr/r, Φ_3(r) = ∫(r^{-3}ν(B(x,r)))²dν(x),
with ω(u) = min(u,u^{-a'}), a' > κ_R. Since Φ_3(r) <= C_ν min(r^{2κ_R},r^{-6}), the last term tends to 0 as ε → 0. The first term is C·½∬K_s(x-y)·(W_ε(x)-W_ε(y))dν_εdν_ε, W_ε = K_3∗ν_ε. The measures ν_ε are C-nice uniformly in ε, so W_ε → W uniformly with uniform Hölder bounds, and ∬_{|x-y|<τ}|x-y|^{γ'-s}dν_εdν_ε <= C_ντ^{γ'}. So the limit is C·½∬K(x-y)·(W(x)-W(y))dνdν = C∫V·W dν. ∎

**Proposition 3.3 (mean estimate).** Put h(p,R) = h(χ_{p,R}μ). For every Λ >= 4s there is C = C(d,s,C_𝔣,Λ) such that for |p| <= T/2^{13}, R <= T/64
(3.4) h(p,R) <= C{Σ_{i>=0,8^iR<=T/64}8^{-Λi}(8^iR)^{s-3}𝔇^e_p(8^iR)²μ(B(p,2·8^iR))+(R/T)^ΛT^{2s-3}}.
*Proof.* It is the proof of [G2, 11.2], with h instead of 𝔽. Let g_R(x) = R^{-(s-3)}∫_0^{8R}r^{s-3}θ(x,r)dr/r. Then e_R <= Cg_R (as s-3 <= 1) and |W| <= CR^{s-3}g_R on supp ν. By (3.3), (3.1)
(3.5) h(p,R) <= CR^{s-3}{∫_{B(p,2R)}g_R²dμ+(𝔇^e_p(R)²+|Q_{p,R}|²)μ(B(p,2R))}.
(i) If |x-p| <= 3R and r <= R, then θ(x,r) is computed with χ_{p,8R}μ; for ηR <= r <= 8R, θ(x,r) <= C_η𝔇_T(p,R). By the Cauchy–Schwarz inequality on (0,ηR)
(3.6) ∫_{B(p,3R)}g_R²dμ <= Cη^{s-3}R^{-(s-3)}h(p,8R)+C_η𝔇_T(p,R)²μ(B(p,3R)), 0 < η <= 1.
(ii) Let Q >= 8^{s+1}, m_i = ∫χ_{p,8^iR}²dμ, R_j = 8^jR, where j is the first index with μ(B(p,8^{j+1}R)) <= Qm_j. As in [G2, 11.2(ii)]: μ(B(p,2R)) <= Q^{1-j}m_j; ∫V dν = 0 at the radius R_j gives |Q_{p,R_j}|² <= C_Q{m_j^{-1}∫_{B(p,2R_j)}g_{R_j}²dμ+𝔇^e_p(R_j)²}, and |Q_{p,R}-Q_{p,R_j}| <= C_Q𝔇_T(p,R_j). With (3.6)
 |Q_{p,R}|²μ(B(p,2R)) <= C_QQ^{-j}{η^{s-3}R_j^{-(s-3)}h(p,8R_j)+C_η𝔇^e_p(R_j)²m_j}.
If 8^{j+1}R > T/64 for this j, then μ(B(p,2R)) <= C_Q(R/T)^{log_8Q}T^s, and h(p,R) <= CT^{s-3}μ(B(p,2R)) is bounded by the last term of (3.4) if log_8Q >= Λ.
(iii) Insert (i), (ii) in (3.5), multiply by 8^{-Λi} at the radii 8^iR and sum over i, as in [G2, 11.2(iii)] (note R^{s-3} <= R_j^{s-3}); take log_8Q >= 2Λ and then η small. All sums are finite, since h(p,R) <= CR^{2s-3}. ∎

**Corollary 3.4.** Let ε' > 0. For T >= T_0(ε'), |p| <= T/2^{13} and all 0 < R <= T^{1-ε'}, with C = C(d,s,C_𝔣,ε'):
(3.7) h(p,R) <= C𝔇^e_p(R)³R^{2s-3}, ∫_{B(p,3R)}g_R²dμ <= C𝔇^e_p(R)³R^s, ∫_{B(p,3R)}g_Rdμ <= C𝔇^e_p(R)²R^s.
*Proof.* By (3.0) the i-th term of (3.4) is <= C8^{-Λi+(4+s-3+s+2)i}𝔇^e_p(R)³R^{2s-3}. As 𝔇^e_p(R) >= c_μ'(R/T)T^{-s}, the last term of (3.4) is <= 𝔇^e_p(R)³R^{2s-3} if Λ = Λ(ε',s) is large and T is large. The other two bounds follow from (3.6) with η = 1 and the Cauchy–Schwarz inequality. ∎

## 4. The centre estimate and the small gain

**4.1. The form with one fixed centre.** Let λ = (s-1)/2 ∈ (1,3/2]. For p ∈ ℝ^d and r_0 > 0 let N(x) = (|x-p|²+r_0²)^{1/2}, Y(x) = N(x)^{1-s}(x-p); Y is Lipschitz and |Y| <= N^{2-s}.

**Lemma 4.1.** *There is C = C(s) such that for every finite positive measure ν with compact support and ∬|x-y|^{1-s}dνdν < ∞*
(4.1) ∫_{r_0}^∞(rθ_ν(p,r))²dr/r <= C∬K(x-y)·(Y(x)-Y(y))dν(x)dν(y).
*Proof.* Embed ℝ^d in ℝ^{d+1}, p' = (p,r_0): N(x) = |(x,0)-p'|, and the last component of the field |z-p'|^{1-s}(z-p') does not contribute. We use [V, Section 3] in ℝ^{d+1} for the fields |z-p'|^{-κ}(z-p'), κ < s-1, κ → s-1; there h = κ/2 < λ, h <= 2, γ = λ-h = 2a_0 with a_0 → 0+. In logarithmic coordinates N = e^u, dm = N^{-(κ+s-1)/2}dν, the form is ∬k dm dm, k = Σ_nt^nk_n(u-u') (in the sense of limits of ρ^n), with k^_n = r_nφ^_n, r_n >= 0, φ^_n > 0, φ_0(w) = (2cosh w)^{-λ}, and
 r_0(τ) = (2/λ)Re[Γ(a_0+h+iy)Γ(a_0+1-iy)]/|Γ(a_0+h/2+iy)|², y = τ/2
(this is the formula for r_n in [V, 3.3] for n = 0, with (γ-iτ)Γ(a_0-iy) = 2Γ(a_0+1-iy)). For a_0 small, 1 <= h <= 2. The argument of the bracket is ∫_{a_0+1}^{a_0+h}Im Ψ(v+iy)dv, which lies between 0 and arg(a_0+1+iy) (its value for h = 2), y >= 0; so the cosine of the argument is >= (a_0+1)/|a_0+1+iy|, and by Stirling's formula the quotient of the moduli is ~ |y| for y → ∞, uniformly in a_0. Hence r_0(τ) >= c_0(s) > 0 for all τ and all small a_0 >= 0. So k-c_0φ_0 is positive in the sense of [V, Lemma 3.2] and
 ∬k dm dm >= c_0∬(2cosh(u-u'))^{-λ}dm dm >= cΣ_{i∈ℤ}m({2^i <= N/r_0 < 2^{i+1}})².
(The last step uses ν >= 0.) Let κ → s-1 for fixed ν: with b_i = ∫_{2^i<=N/r_0<2^{i+1}}N^{1-s}dν we get Σ_{i>=0}b_i² <= C∬K(x-y)·(Y(x)-Y(y))dνdν. Since |x-p| < 2^ir_0 implies r_0 <= N < 2^{i+1}r_0, for r_i = 2^ir_0
 r_iθ_ν(p,r_i) = r_i^{1-s}ν(B(p,r_i)) <= CΣ_{0<=l<=i}2^{-(i-l)(s-1)}b_l,
so Σ_i(r_iθ_ν(p,r_i))² <= CΣb_i². ∎ (Numerical check: r_0 >= 0.63 for 3 <= s <= 5, h from λ-0.4 to λ.)

**Proposition 4.2 (centre estimate).** Let ε' > 0, T >= T_0. There is C = C(d,s,C_𝔣,ε') with
(4.2) S_p(R)² := ∫_0^R(rθ(p,r))²dr/r <= C(R𝔇^e_p(R))² for |p| <= T/2^{13}, 0 < R <= T^{1-ε'}.
*Moreover, if ϖ, t_* > 0 satisfy M = ϖt_*^{s+1}, t_* <= R, 𝔇^e_p(R) <= C_1ϖR and ϖt_*² >= T^{-C_1}, then S_p(R) <= C(C_1)ϖt_*R.*
*Proof.* Put D = 𝔇^e_p(R), m_1 = ∫_{B(p,2R)}N^{2-s}dμ. Apply (4.1) and (3.2) to ν = χ_{p,R}μ, X = Y. By (3.1), with S² = ∫_{r_0}^R(rθ(p,r))²dr/r,
(4.3) S² <= C∫|V||Y|dν <= C(D+|Q_{p,R}|)m_1+CR^{2-s}∫_{B(p,2R)}g_Rdμ.
(For |x-p| <= R/2 the function e_R does not occur, and for |x-p| > R/2 we have |Y| <= CR^{2-s}, e_R <= Cg_R.) For 0 < r_1 <= R, as s > 2,
(4.4) m_1 <= C{∫_{r_0}^{2R}r²θ(p,r)dr/r+r_0²} <= C{r_1S+μ(B(p,2R))r_1^{2-s}+r_0²}.
*The vector Q_{p,R}.* Let Λ_1 = Λ_1(s,ε') >= 3s+1 be large, and let j be an index which maximizes 8^{-Λ_1i}μ(B(p,2·8^iR)) over all i >= 0 with 8^iR <= T/2^{10}. Put R_j = 8^jR. Then μ(B(p,2R)) <= 8^{-Λ_1j}μ(B(p,2R_j)).
*Case 1: R_j <= T^{1-ε'/2}.* Then μ(B(p,2·8^iR_j)) <= 8^{Λ_1i}μ(B(p,2R_j)) as long as 8^iR_j <= T/2^{10}, and μ(B(p,2R_j)) >= c_μ(R_j/T)^{Λ_1}, since the largest ball contains B(0,1). So (3.4) with Λ = Λ(Λ_1,ε',s) large gives h(p,16R_j) <= CR_j^{s-3}𝔇^e_p(R_j)²μ(B(p,2R_j)), and by (3.6) ∫_{B(p,4R_j)}g_{2R_j}²dμ <= C𝔇^e_p(R_j)²μ(B(p,2R_j)). Now ∫V dν = 0 at the radius 2R_j gives |Q_{p,2R_j}|∫χ_{p,2R_j}²dμ <= C∫_{B(p,4R_j)}(g_{2R_j}+𝔇^e_p(2R_j))dμ, hence |Q_{p,2R_j}| <= C𝔇^e_p(R_j). Further |Q_{p,R}-Q_{p,2R_j}| <= C∫_R^{16R_j}θ(p,τ)dτ/τ <= C𝔇_T(p,R_j), because for i <= j (8^iR)^{-s}μ(B(p,2·8^iR)) <= C8^{-(Λ_1-s)(j-i)}θ(p,2R_j). So
(4.5) |Q_{p,R}| <= C𝔇^e_p(R_j) <= C8^{2j}D.
Take r_1 = 8^{-2j}R in (4.4). As μ(B(p,2R)) <= 8^{-Λ_1j}CR_j^s𝔇^e_p(R_j) <= C8^{-(Λ_1-s-2)j}R^sD,
 |Q_{p,R}|m_1 <= C8^{2j}D{8^{-2j}RS+8^{-(Λ_1-s-2)j+2(s-2)j}R²D+r_0²} <= C{RDS+R²D²+8^{2j}Dr_0²},
since Λ_1 >= 3s. With r_1 = R, D m_1 <= C{RDS+R²D²+Dr_0²}. By (3.7) the last term of (4.3) is <= CR²D². So S² <= C{RDS+R²D²+o(1)} as r_0 → 0, which gives (4.2).
*Case 2: R_j > T^{1-ε'/2}.* Then 8^{-j} = R/R_j <= (R/T)^{1/2}, as R <= T^{1-ε'}. So μ(B(p,2R)) <= C(R/T)^{Λ_1/2}T^s, while |Q_{p,R}| <= C and D >= c(R/T)T^{-s}. With r_1 = cR(R/T)T^{-s}, |Q_{p,R}|m_1 <= RDS+(RD)²+o(1) if Λ_1 is large; the rest is as before.
*The second statement.* Let D <= C_1ϖR. Then D m_1 <= CϖR{t_*S+Mt_*^{2-s}+r_0²} by (4.4) with r_1 = t_*, and Mt_*^{2-s} = ϖt_*³. In Case 1 use r_1 = 8^{-2j}t_* and μ(B(p,2R)) <= 8^{-Λ_1j}M: |Q_{p,R}|m_1 <= C8^{2j}ϖR{8^{-2j}t_*S+8^{-Λ_1j+2(s-2)j}ϖt_*³+r_0²} <= CϖR{t_*S+ϖt_*³}+o(1). In Case 2, |Q_{p,R}|m_1 <= C{r_1S+T^{-Λ_1ε'/2+s}r_1^{2-s}} with r_1 = T^{-C_1}; this is <= ϖt_*RS+(ϖt_*R)². Finally, by (3.4) (all masses are <= M, and 𝔇^e_p(8^iR) <= C8^{2i}ϖR) and (3.6), ∫_{B(p,2R)}g_R²dμ <= C(ϖR)²M, so R^{2-s}∫_{B(p,2R)}g_Rdμ <= CR^{2-s}ϖRM = C(ϖt_*R)²(t_*/R)^{s-1}. Altogether S² <= C{ϖt_*RS+ϖ²t_*³R+(ϖt_*R)²}+o(1), and t_* <= R. ∎

**Theorem 4.3 (small gain).** Let ε' > 0. There are β ∈ (0,1/4] and C, depending only on d, s, C_𝔣, ε', such that for T >= T_0, |p| <= T/2^{13}, 0 < r <= R <= T^{1-ε'}
(4.6) θ(p,r) <= C𝔇^e_p(R)(R/r)^{1-β}; consequently ∫_{|x-p|<R}|x-p|^{1-s}dμ(x) <= (C/β)R𝔇^e_p(R).
*Proof.* (Hole filling as in [H, Theorem H7] and [G2, Theorem 12.1].) Constants c_i, K, J_0, C do not depend on β. Write D(r) = θ(p,r). Suppose Y_* := sup_{0<r<=R}D(r)(r/R)^{1-β} > C_2𝔇^e_p(R), and choose r_* <= R with D_*(r_*/R)^{1-β} >= Y_*/2, D_* = D(r_*). Then D(τ) <= 2D_*(r_*/τ)^{1-β} for τ <= R and 𝔇^e_p(R) <= (2/C_2)D_*(r_*/R)^{1-β}; so for r_* <= r' <= R
(4.7) 𝔇^e_p(r') <= CD_*(r_*/r')^{1-β}
(terms with 2^jr' <= R; the others give <= C(r'/R)𝔇^e_p(R); 𝔣_p(r') <= 𝔣_p(R)). Given K, r_* < R/K if C_2 >= C_2(K). As S_p(r') >= cr_*D_* for r' >= 2r_*, (4.2) gives
(4.8) 𝔇^e_p(r') >= c_4D_*r_*/r' for 2r_* <= r' <= R.
Let 𝖫 = e^{1/β}; for r' <= 𝖫r_* we have (r_*/r')^{1-β} <= e r_*/r'. If R <= 𝖫r_*, then (4.8) for r' = R contradicts 𝔇^e_p(R) <= (2/C_2)D_*(r_*/R)^{1-β}, if C_2 > 2e/c_4. So R > 𝖫r_*. For 2r_* <= r' <= 2^{-J_0}𝖫r_* the terms of 𝔇_T(p,r') with j >= J_0 are, by (4.7), <= C2^{-J_0}D_*r_*/r', and 𝔣_p(r') <= 𝔇^e_p(R) <= (2e/C_2)D_*r_*/r'. So for suitable J_0, C_2 one of the radii τ = 2^jr', 0 <= j < J_0, satisfies τD(τ) >= c_2r_*D_*, and then ∫_τ^{2τ}(rD(r))²dr/r >= c_5(r_*D_*)². Apply this to r' = 2^{1+J_0i}r_*, i = 0, 1, …: there are at least c_6/β such radii with 2^{J_0}·2r' <= 𝖫r_*, and the intervals [τ,2τ] overlap at most twice. With r'' = 𝖫r_* <= R, (4.2) and (4.7)
 (c_7/β)(r_*D_*)² <= S_p(r'')² <= C(r''𝔇^e_p(r''))² <= C(r_*D_*)²(r''/r_*)^{2β} = Ce²(r_*D_*)².
This is false for β < c_8. The second claim follows by integration of θ(p,r)dr over (0,2R). ∎

*Remark.* (4.2) alone would only give the exponent 1. The gain comes from the mean estimate (3.7), which bounds the last term of (4.3) without a logarithm. This is where s < 5 is used (κ_R = s-3 < 2).

## 5. The first level: potential bound and thinness

**5.1. The cluster is not too large.** Let g < s-1 and choose ε_0 ∈ (0,1/5] with (1-ε_0)(s-1) > g. *There is no sequence T → ∞ with μ(B(0,T)) <= C_*T^g and t >= T^{1-ε_0}.* Indeed, for the basic example and R = T^{1-ε_0}/8 <= t, 𝔇^e(R) <= CMR^{-s}: the masses in B(0,2^jR), 2^jR <= T/4, are <= M, and aR <= at^{s+1}R^{-s}. (4.6) with p = 0, r = 1 gives c_μ <= θ(0,1) <= CMR^{1-s}, so M >= cT^{(1-ε_0)(s-1)}. (In particular a > 0. If a = 0, then μ lives on the closed ball of radius T/8, so M = μ(ℝ^d) < ∞, F = 0, and we may take 𝔣(r) = MT^{-s-1}r, R = T^{1/2}: then 𝔇^e(R) <= CMR^{-s}, and c_μ <= CMR^{1-s} is false for large T; compare fix F1 in the audit of [G2].) From now on μ(B(0,T)) <= C_*T^g for the radii T of our sequence, and t < T^{1-ε_0}. In (4.6) with p = 0, R = t we have 𝔇^e(t) <= Cat; so with β = β(d,s,ε_0) for the basic example and ε' = ε_0/2
(5.1) c_μ <= Cat·t^{1-β}, hence t >= cT^{1/(2-β)}, t²/T >= cT^{β/2}.

**5.2. Potential bound.** *For every ε' ∈ (0,ε_0/2] and large T: if t <= ρ <= T^{1-ε'} and x ∈ B(0,2ρ), then*
(5.2) θ(x,r) <= Caρ(t/ρ)(ρ/r) (0 < r <= 8ρ), ∫_{|x-y|<4ρ}|x-y|^{1-s}dμ(y) <= C(log T)aρ²(t/ρ).
*Proof.* Let p = x, R = 32ρ (and ε'/2 instead of ε'). For 2^jR <= T/4 the masses in B(x,2^jR) are <= M, so for the basic example 𝔇^e_x(R) <= C(MR^{-s}+aR) <= CaR, as R >= t. By the second part of 4.2 with ϖ = a, t_* = t (at² >= cT^{-s-1}, as at^{s+1} >= c_μ), S_x(R) <= CatR. As θ(x,r) <= Cr^{-1}S_x(2r), the first claim follows. For the second one, the integral is <= C∫_0^{8ρ}θ(x,r)dr <= C(∫_{r_0}^{8ρ}dr/r)^{1/2}S_x(8ρ)+Cr_0; take r_0 = T^{-2s-2}. ∎

(5.2) replaces (5.2), (5.3) of [G]; there the factor was (t/ρ)^{(s+1)/3} instead of (log T)(t/ρ), and the first bound contained (ρ/r)^A.

**5.3. Thinness.** Let ε_1, ε_2, ε_3 > 0 be small with ε_3 < ε_2/2, ε_1+ε_2 <= ε_0, sε_1 <= (s-1)ε_0, T_1 = T^{1-ε_1}, t_+ = T^{ε_2}t. *There are a subspace L of ℝ^d, N = L^⊥, and b ∈ N, |b| <= CT^{ε_3}t, such that*
(5.3) |x_N-b| <= CT^{ε_1-1}r² for all x ∈ E with |x| <= r, t_+ <= r <= T_1, *and dim L <= ⌈s⌉ if s is not an integer, dim L <= s+1 if s is an integer.*
*Proof.* This is [G, 5.2 (Lemma 5.2), 6.1, 6.2, 6.3]. We go through the places where (5.2), (5.3) of [G], the number A or the condition s < 3 are used.
- [G, Lemma 5.2] (|q| <= CT^{ε_3}at): the potential at the radii ρ_i = 2^it, i <= C(ε_3), is now <= C(log T)atρ_i; the factor log T is absorbed in T^{ε_3}.
- [G, 6.1], splitting. If s is not an integer: unchanged, k+1 = ⌈s⌉+1 <= d. If s = k is an integer: tr_P**A** >= (p-s-1)a for dim P = p = k+2 <= d gives α_{k+2} >= a/(k+2); so with c_s = 1/(k+2) the span L of the eigenvectors with α < η²a has dimension <= k+1. [G, Lemma 6.1] is unchanged.
- [G, 6.2]: in (i) the bound becomes C_I(log T)ar(t/r) <= C_IT^{-ε_2/2}ar, so again μ(B(p,ϱ/2)) <= T^{-Λ_0} for every Λ_0. In (ii) the charges in B(0,T/8)∖B(p,ϱ/2) have distance >= ϱ/4 >= cr from B(p,ϱ/4), so their field there is <= C{θ(p,Cr)+Mr^{-s}} <= Car(t/r), by (5.2).
- [G, 6.3]: in (i) the error term is CaY_2²(log T)(t/r) <= CaY_2²T^{-ε_2/2}. (ii)–(iv) are unchanged; they use s > 1 and t < T^{1-ε_0} only. ∎
As 0 ∈ E, (5.3) for r = t_+ gives |b| <= CT^{ε_1-1}t_+², so |x_N| <= w := CT^{ε_1+2ε_2-1}t² for x ∈ E, |x| <= t_+.

## 6. The Liouville theorem with the weak a-priori bound

k = 4, 3 < s <= 4. All measures live on ℝ^4. For a finite measure ω and κ ∈ (-2,2) put h_κ(ω) = ∬_0^∞θ_ω(x,r)²r^{-κ}(dr/r)dω(x). So h of Section 3 is h_{-(s-3)}. Let ν be a measure on ℝ^4 with
(L1) ν(B(p,r)) <= C_1ρ^{-a'}(ρ/r)^Ar^s for |p| <= ρ, 0 < r <= ρ, ρ >= 1, with 0 < A < 1, a' > 0;
(L2⁻) h_{-(s-3)}(χ_ρν) <= C_1ρ^{2s-3-3a'} for ρ >= 1;
(L3) ½∬K(x-y)·(X(x)-X(y))dν(x)dν(y) = 0 for all X ∈ Lip_0(ℝ^4;ℝ^4).
In [G, 7.1] the hypothesis (L2) is h_{κ_0}(χ_ρν) <= C_1ρ^{s-κ_0-3a'} with κ_0 close to 2(4-s) > 0. It is much stronger than (L2⁻), and in ℝ^d it was only available under (P).

**Lemma 6.1 (bootstrap).** *For every κ with -(s-3) < κ < 2(4-s) there is C with h_κ(χ_ρν) <= Cρ^{s-κ-3a'} for all ρ >= 1.*
*Proof.* The measures ν^ρ(F) = ρ^{a'-s}ν(ρF), ρ >= 1, satisfy (L1), (L2⁻), (L3) with the same constants (up to a factor), and h_κ(χν^ρ) = ρ^{3a'-s+κ}h_κ(χ_ρν). So let ρ = 1, ω = χν. Put Φ(r) = ∫θ_ω(x,r)²dω(x), H_κ(ε) = ∫_ε^∞Φ(r)r^{-κ}dr/r (finite for ε > 0), κ_s = -(s-3) ∈ [-1,0). Fix κ_e < 2(4-s), I = [κ_s,κ_e], η_1 = min(1/2,(2-κ_e)/2) and
 𝔴_κ(u) = u^{2-η_1} (u <= 1), 𝔴_κ(u) = u^{-κ-η_1} (u >= 1).
For κ ∈ I the number σ = s+κ/2 lies in [(s+3)/2,s+κ_e/2] ⊂ (3,4), so it is never an integer. C_0 denotes constants that depend only on s and κ_e. We regard ω as a measure on ℝ^4×{0} ⊂ ℝ^5 and mollify in ℝ^5: ω_ε = ω∗φ_ε.
(a) *Positivity and coercivity.* For κ ∈ I, 0 < ε <= 1, J_κ(ω_ε) = ∫(K_s∗ω_ε)·(K_{s+κ}∗ω_ε)dω_ε:
(6.1) H_κ(ε) <= C_0{J_κ(ω_ε)+ε^{-κ}∫_0^∞Φ(r)𝔴_κ(r/ε)dr/r}.
This is [Ref, (3.8) and 5.4] in ℝ^5 for the two exponents s, s+κ: the smaller one is >= 3, the larger one, s_max, is < 8-s < 5; the condition used in place of (P) is N = (6-s_max)/2 <= 2 and holds. (If κ < 0, the exponent called s in [Ref] is s+κ and the one called κ there is |κ|; the weight θ²r^{-κ} is the same in both normalizations. The constants are uniform for κ ∈ I, because the multipliers b(κ,ξ) of [Ref, 3.4] are continuous and positive and the two asymptotic regimes are uniform for exponents in compact sets, and because σ stays away from the integers. In [Ref, 5.3] the bound (iii) becomes At^{σ-1/4}, σ-1/4 > 0. The errors in 5.4 are ε^{-κ}∫_ε^∞Φ(r)(ε/r)^{2+κ}dr/r and ε^{-κ}∫_ε^{Nε}Φ(r)dr/r. κ = 0 is obtained as a limit.)
(b) *Removal of the mollification.* Let F = K_{s+κ}∗φ_ε∗φ_ε∗ω and J^0 = ½∬K_s(x-y)·(F(x)-F(y))dωdω. Then
(6.2) |J_κ(ω_ε)-J^0| <= C_0ε^{-κ}∫_0^∞Φ(r)𝔴_κ(r/ε)dr/r.
This is [Ref, (4.3)], whose proof does not use κ > 0 except for the weights. In part (i) there one has to bound ∬_{t,r>=ε}(ε/t)(ε/r)^κmin(1,t/r)θ_tθ_r(dr/r)(dt/t) by C∫_ε^∞θ_r²(ε/r)^α dr/r; now α = κ+η_1. With X = log(t/ε), Y = log(r/ε) >= 0 the kernel, after multiplication by e^{α(X+Y)/2}, is exp(-(1-α/2)X-(κ-α/2)Y) for Y <= X and exp((α/2)X-(1+κ-α/2)Y) for Y >= X. Here 1-α/2 >= η_1/2, 1+κ-α/2 = 1+(κ-η_1)/2 >= 1/4 and 1+κ-α = 1-η_1 >= 1/2. So all four integrals in Schur's test are bounded (for instance ∫_0^Xe^{(α/2-κ)Y}dY·e^{-(1-α/2)X} <= X max(1,e^{(α/2-κ)X})e^{-(1-α/2)X}). In (ii), (iii) use (∫_ε^∞θ_r(ε/r)^{1+κ}dr/r)² <= C∫_ε^∞θ_r²(ε/r)^αdr/r (since 2+2κ-α = 2+κ-η_1 >= 1/2) and (∫_0^{8ε}θ_r(r/ε)dr/r)² <= C∫_0^{8ε}θ_r²(r/ε)^{2-η_1}dr/r.
(c) *The zero field.* There is C_4, depending on s, κ_e, A, a', C_1, with |J^0| <= C_4(H_κ(ε)^{1/2}+1). Indeed, F is Lipschitz, so by [G, 7.5(a)] J^0 = ∫F·V^χdω, V^χ(x) = ∫K(x-y)(χ(y)-χ(x))dν(y). As the kernel of F is odd, with K^{εε} = K_{s+κ}∗φ_ε∗φ_ε, |K^{εε}(u)| <= C(ε+|u|)^{-s-κ}, J^0 = ½∬K^{εε}(x-z)·(V^χ(x)-V^χ(z))dω(x)dω(z). For ϱ = |x-z| > 0, x, z ∈ B(0,2),
(6.3) |V^χ(x)-V^χ(z)| <= Cϱ[N_0(x,ϱ)+N_0(z,ϱ)], N_0(x,ϱ) = ∫_ϱ^∞θ_ν(x,t)dt/t+ϱ^{-1}∫_0^{6ϱ}θ_ν(x,t)dt:
for |y-x| < 2ϱ both integrands are <= C|x-y|^{1-s}, C|z-y|^{1-s}; for |y-x| >= 2ϱ their difference is [K(x-y)-K(z-y)](χ(y)-χ(x))+K(z-y)(χ(z)-χ(x)) = O(ϱ|x-y|^{-s-1}min(1,|x-y|)+ϱ|z-y|^{-s}). Let N_1(x,r) = ∫_{r/4}^∞θ_ν(x,t)dt/t+r^{-1}∫_0^{6r}θ_ν(x,t)dt. Then ϱN_0(x,ϱ) <= CrN_1(x,r) for r/2 <= ϱ <= r and for ϱ <= ε <= r <= 2ε, and
 |J^0| <= C∫dω(x)∫_ε^{16}θ_ω(x,r)r^{1-κ}N_1(x,r)dr/r <= CH_κ(ε)^{1/2}(∫dω(x)∫_0^{16}r^{2-κ}N_1(x,r)²dr/r)^{1/2}.
Let b = s-3 ∈ (0,1] and Θ(x) = ∫_0^{100}θ_ν(x,t)²t^bdt/t. By the Cauchy–Schwarz inequality (∫_{r/4}^{100}θ_ν(x,t)dt/t)² <= Cr^{-b}Θ(x), (∫_0^{6r}θ_ν(x,t)dt)² <= Cr^{2-b}Θ(x), and by (L1) ∫_{100}^∞θ_ν(x,t)dt/t <= C for |x| <= 2. Since 2-κ-b > 0 (κ < 8-2s <= 5-s), the inner integral is <= C(Θ(x)+1); and ∫Θdω <= h_{-(s-3)}(χ_{128}ν) <= C by (L2⁻).
(d) *Induction.* By (a)–(c), for κ ∈ I and 0 < ε <= 1, with new constants,
(6.4) H_κ(ε) <= C_0ε^{-κ}∫_0^∞Φ(r)𝔴_κ(r/ε)dr/r+C_4.
*There is γ_0 ∈ (0,1/4], depending only on C_0 and η_1, such that ∫_0^1Φ(r)r^{γ_0-κ}dr/r < ∞ implies H_κ(0+) <= C_4.* Suppose H_κ(0+) = ∞. Then H_κ(ε) >= 2C_4, hence H_κ(ε) <= 2C_0ε^{-κ}∫Φ𝔴_κ(r/ε)dr/r, for 0 < ε <= ε_2, with some ε_2 <= 1. Multiply by ε^{γ_0} and integrate over (0,ε_2) with respect to dε/ε. The left side becomes γ_0^{-1}𝒳, 𝒳 = ∫_0^∞Φ(r)r^{-κ}min(r,ε_2)^{γ_0}dr/r ∈ (0,∞). On the right side, for r < ε_2: ∫_0^∞ε^{γ_0-κ}𝔴_κ(r/ε)dε/ε = r^{γ_0-κ}{(2-η_1+κ-γ_0)^{-1}+(η_1+γ_0)^{-1}} <= r^{γ_0-κ}(4+1/η_1); for r >= ε_2: ∫_0^{ε_2}ε^{γ_0-κ}(r/ε)^{-κ-η_1}dε/ε <= η_1^{-1}ε_2^{γ_0}r^{-κ}. So γ_0^{-1}𝒳 <= 2C_0(4+1/η_1)𝒳, which is false if γ_0 is small. So H_κ(0+) < ∞. Then ε^{-κ}∫Φ𝔴_κ(r/ε)dr/r is integrable over (0,∞) with respect to dε/ε, so it tends to 0 along a sequence ε_j → 0, and (6.4) gives the claim.
Now H_{κ_s}(0+) = h_{-(s-3)}(ω) < ∞ by (L2⁻). If H_κ(0+) < ∞ and κ < κ″ <= min(κ+γ_0,κ_e), then r^{γ_0-κ″} <= r^{-κ} for r <= 1, so H_{κ″}(0+) <= C_4. After finitely many steps κ_e is reached. ∎

**Proposition 6.2.** *Let ν satisfy (L1), (L2⁻), (L3). Then ν = 0.*
*Proof.* *3 < s < 4.* By Lemma 6.1, (L2) of [G, 7.1] holds for every κ_0 < 2(4-s). So ν = 0 by [G, Proposition 7.1].
*s = 4.* By Lemma 6.1, for every ζ ∈ (0,1/6)
(6.5) h_{-6ζ}(χ_ρν) <= C_ζρ^{4+6ζ-3a'} (ρ >= 1), hence ∫(r^{-4}ω(B(y,r)))²dω(y) <= C_ζr^{-6ζ} (0 < r <= 1), ω = χν, and the same for ν' = χ_{16}ν.
We use the proof of [G2, Proposition 14.1] (k = 4), where (L2') was used only in 14.4(b). Its constants κ_* < 1, γ_0 depend only on k. Fix ζ < min{(1-κ_*)/12,γ_0/12}. As in 14.4(b), (6.5) gives, in place of (14.3), ‖ω_σ‖_3+‖ν'_σ‖_3+σ^{1/2}(‖∇ω_σ‖_3+‖∇ν'_σ‖_3) <= Cσ^{-ζ} for 0 < σ <= 1. The proof of (14.4) then gives ‖∇V^χ_u‖_3 <= Cu^{-ζ} (∫_0^u(u-u')^{-1/2}u'^{-1/2-ζ}du' <= Cu^{-ζ}), and 14.4(d) becomes |∫V^χ·∇ω_{2σ}dω| <= C{σ^{-3ζ}+σ^{-1/2-ζ}∫_0^σu^{-1/2-2ζ}du} <= Cσ^{-3ζ} for σ <= 1; so |⟨𝒱,W[ω_{2τ}]⟩| <= C∫_0^1v^{(1-κ)/2-1-3ζ}dv+C <= C for κ <= κ_*. In 14.5 the induction starts with σ^{γ_0}a_κ(σ)³ <= Cσ^{γ_0-κ/2-3ζ}, which is integrable at 0 for κ = min(γ_0,κ_*). Everything else in 14.5–14.7 is unchanged. ∎

## 7. Proof of Theorem H2(a): 3 < s < 4

Let g < (2s-1)/3 and suppose μ(B(0,T)) <= C_*T^g for a sequence T → ∞. As (2s-1)/3 < s-1, Section 5 applies; fix ε_0 as in 5.1. We use the basic example 𝔣(r) = Car, so 𝔇^e(r) = 𝔇_T(0,r)+Car and, as in [G, (5.1)],
(7.1) 𝔇^e(r) <= CMr^{-s} = Cat(t/r)^s for 0 < r <= t, 𝔇^e(r) <= Car for t <= r <= T/4.
Let ε_1, ε_2, ε_3 be as in 5.3, so small that h_+ := T^{ε_1+3ε_2-1}t² <= T^{-ε_0/2}t. By (5.1) h_+ → ∞. By 5.3 there is a subspace L of dimension <= 4 with |x_N| <= T^{-ε_2}h_+ for x ∈ E, |x| <= t_+ (T large).

**Proposition 7.1.** *For all a' ∈ (0,1), ε_4 > 0 and all large T of the sequence, 𝔇^e(h_+) <= T^{ε_4}at(t/h_+)^{a'}.*
*Proof.* (As [G, 8.1], [G2, 15.1].) Suppose that this fails for T = T_j → ∞. Let r_j ∈ [h_+,t] be such that 𝔇^e(r)r^{a'} <= 2𝔇^e(r_j)r_j^{a'} for all r ∈ [h_+,t]. Then 2𝔇^e(r_j)r_j^{a'} >= T^{ε_4}at^{1+a'}, so J_j := t/r_j → ∞ by (7.1), and
(7.2) 𝔣(r) <= Cat <= CT^{-ε_4}𝔇^e(r_j) for r <= t.
Let ν_j(F) = μ(r_jF)/(r_j^s𝔇^e(r_j)). For 1 <= ρ <= J_j we have 𝔇^e(ρr_j) <= 2ρ^{-a'}𝔇^e(r_j). All radii are <= t < T^{1-ε_0}. By Theorem 4.3 (centre r_jp, radius ρr_j; 𝔇^e_{r_jp}(ρr_j) <= C𝔇^e(ρr_j) by (3.0)) and by (3.7) (p = 0), with β = β(d,s,ε_0) and with C independent of ρ and j,
 ν_j(B(p,r)) <= Cρ^{-a'}(ρ/r)^{1-β}r^s (|p| <= ρ, 0 < r <= ρ), h_{-(s-3)}(χ_ρν_j) = h(0,ρr_j)/(r_j^{2s-3}𝔇^e(r_j)³) <= Cρ^{2s-3-3a'}.
*Non-triviality:* 𝔇_T(0,r_j) >= ½𝔇^e(r_j) by (7.2), and 𝔇_T(0,r_j) = Σ_{i<i_0}2^{-i}θ(0,2^ir_j)+2^{-i_0}𝔇_T(0,2^{i_0}r_j), where the last term is <= 2^{1-i_0(1+a')}𝔇^e(r_j) <= ¼𝔇^e(r_j) for a fixed i_0. So ν_j(B(0,2^{i_0})) >= c > 0. *Support:* supp ν_j∩B(0,J_j) lies within T^{-ε_2} of L; rotate so that L ⊂ ℝ^4×{0}. So a subsequence converges weakly to a measure ν ≠ 0 on ℝ^4. (L1) holds with A = 1-β. (L2⁻) holds, because h_{-(s-3)}(ω) = (s+3)^{-1}∭max(|x-y|,|x-z|)^{-s-3}dω³ is lower semicontinuous. (L3) is proved exactly as in [G2, 15.1] (it uses (5.4), the bound for ν_j(B(p,r)) with an exponent A < 1, and (7.2)). By Proposition 6.2, ν = 0, a contradiction. ∎

**End of the proof.** By (4.6) with p = 0, R = h_+, r = 1, by 7.1 and t/h_+ <= T,
 c_μ <= C𝔇^e(h_+)h_+ <= CT^{ε_4+a'}at h_+ = CT^{σ_0}at³/T, σ_0 = ε_4+a'+ε_1+3ε_2.
So at³ >= cT^{1-σ_0}. As a <= C/T and s > 2,
 M = at^{s+1} = (at³)^{(s+1)/3}a^{-(s-2)/3} >= cT^{(1-σ_0)(s+1)/3+(s-2)/3} = cT^{(2s-1)/3-σ_0(s+1)/3}.
For small a', ε_1, ε_2, ε_4 this contradicts M <= C_*T^g. ∎

## 8. Proof of Theorem H2(b): s = 4

Now s = k = 4 and d >= 6. We follow [G2, Sections 13 and 15]. The two changes are: the pointwise rate is 1-β (Theorem 4.3) instead of s/3-β, and (5.2) replaces the potential bound there.

**8.1. Parameters.** Let C_𝔣 = C_𝔣(d) be a constant that is good for the functions 𝔣 below and for the basic example, and β = β(d) ∈ (0,1/4] the number of Theorem 4.3 for this C_𝔣 and ε' = 1/10. Put ε_* = β/4, g = 2+β/12, ε_0 = 1/5 (so (1-ε_0)(s-1) = 12/5 > g). Suppose μ(B(0,T)) <= C_*T^g for a sequence T → ∞. ε_1 <= ε_*/100, ε_2 = ε_1, ε_3 = ε_1/3, a', ε_4 > 0 are small and chosen after β. By 5.1, t < T^{4/5} and t²/T >= cT^{β/2}. By 5.3 there are L_1, N_1, b_1 with dim L_1 <= k+1 = 5 and |x_{N_1}-b_1| <= CT^{ε_1-1}r² for x ∈ E, |x| <= r, t_+ <= r <= T^{1-ε_1}.

**8.2. The effective field** is that of [G2, 13.2] (the argument there uses only s = k). *(A)* If dim L_1 <= k, put λ = 1, t_2 = t, L_2 = L_1, 𝔣(r) = C_0ar. *(B)* If dim L_1 = k+1, the eigenvalues α_1 <= … <= α_{k+1} < a of **A**|_{L_1} have a sum >= (k-s)a = 0; put λ = α_{k+1}/a ∈ [0,1), t_2 = (M/(λa))^{1/(s+1)} >= t (= ∞ if λ = 0) and
 𝔣(r) = C_0a{λr+max(min(r,T^{2ε_1-1}r²),T^{2ε_1-1}t_+²)}.
Again 𝔇_T(0,r) <= CMr^{-s} for 0 < r <= T/4. *Regime D:* case (B) and λT < T^{ε_*}t_2. *Regime F:* all other cases; then λT >= T^{ε_*}t_2 (in case (A) because t < T^{4/5}).

**8.3. Regime D is impossible.** Let t_3 = (MT/a)^{1/(s+2)}, so t_3^{s+2} = t^{s+1}T. Then (t_3/t)^6 = T/t >= T^{1/5}, so t_3 >= t_+; and t_3 <= T^{5/6} <= T^{9/10}. We have Mt_3^{-s} = at_3²/T. If λ > 0, then λT = t_3^{s+2}/t_2^{s+1}, so (t_3/t_2)^{s+2} < T^{ε_*} and λt_3 = (t_3²/T)(t_3/t_2)^{s+1} <= T^{ε_*}t_3²/T. So 𝔇^e(t_3) <= CT^{ε_*}at_3²/T, and Theorem 4.3 (p = 0, R = t_3, r = 1) gives
 c_μ <= CT^{ε_*}at_3^{3-β}/T.
As a <= C/T, t_3^{3-β} >= cT^{2-ε_*}, and M = at_3^6/T >= cT^{-ε_*}t_3^{3+β} >= cT^{-ε_*+(2-ε_*)(3+β)/(3-β)}. Here (3+β)/(3-β) >= 1+2β/3 and (3+β)/(3-β) <= 13/11, so the exponent is >= 2+4β/3-(24/11)ε_* = 2+4β/3-6β/11 > 2+β/2 > g, a contradiction.

**8.4. Regime F: the second level.** Put ϖ = λa, T_2 = λT^{1-3ε_1}. So M = ϖt_2^{s+1} and t <= t_2 <= T^{-ε_*}λT.
(a) 𝔣(ρ) <= Cϖρ for t_2 <= ρ <= 2^7T_2 and 𝔣(ρ) <= Cϖt_2 for ρ <= t_2, since T^{2ε_1-1}ρ² <= CλρT^{-ε_1} for ρ <= 2^7T_2 and T^{2ε_1-1}t_+² <= T^{4ε_1-1}t_2² <= λt_2. Hence 𝔇^e(ρ) <= Cϖρ for t_2 <= ρ <= 2^7T_2 and 𝔇^e(ρ) <= Cϖt_2(t_2/ρ)^s for ρ <= t_2.
(b) *For t_2 <= ρ <= 4T_2, x ∈ B(0,2ρ): θ(x,r) <= Cϖt_2ρ/r (0 < r <= 8ρ), ∫_{|x-y|<4ρ}|x-y|^{1-s}dμ(y) <= C(log T)ϖt_2ρ.* This is the proof of 5.2: the second part of 4.2 with p = x, R = 32ρ <= T^{1-2ε_1}, t_* = t_2; the masses in the balls B(x,2^jR), 2^jR <= T/4, are <= M, 𝔣_x(R) <= C𝔣(R), and ϖt_2² = Mt_2^{1-s} >= cT^{1-s}.
(c) |q_{L_1}| <= CT^{ε_3}ϖt_2 in case (B): as [G2, 13.1(c)], with (b).
(d) *Thinness: there is a subspace L_2 with dim L_2 <= k = 4 such that every x ∈ E with |x| <= T^{ε_1}t_2 has a distance <= w_2 := T^{6ε_1}t_2²/(λT) from L_2.* This is [G2, 13.2]. In its proof the factor (t_2/ρ)^{(s+1)/3} is replaced by (log T)(t_2/ρ), as in 5.3 above; the number s occurs there only in the bound ϖt_2^{s+1}T_2^{-s} = (at_2²/T)(t_2/(λT))^{s-1}T^{3sε_1} <= at_2²/T, which holds since (s-1)ε_* >= 3sε_1, and in ϖt_2 = Mt_2^{-s} >= cT^{-s}.

**8.5. Compactness.** Put h_2 = T^{ε_1}w_2 = T^{7ε_1}t_2²/(λT). Then h_2 <= T^{-ε_*/2}t_2 and h_2 >= t²/T → ∞. *For all large T, 𝔇^e(h_2) <= T^{ε_4}ϖt_2(t_2/h_2)^{a'}.* The proof is that of 7.1 with h_+, a, t replaced by h_2, ϖ, t_2: (7.1), (7.2) follow from 8.4(a); the radii are <= t_2 <= T^{1-ε_*}, so Theorem 4.3 and (3.7) are used with ε' = ε_*/2 (this gives another β' > 0 in place of β, which does no harm); the supports are thin by 8.4(d); (L3) is proved as in [G2, 15.1]; and Proposition 6.2 for s = 4 gives the contradiction.

**8.6. Regime F is impossible.** By (4.6) (p = 0, R = h_2, r = 1, ε' = ε_*/2) and 8.5
 c_μ <= C𝔇^e(h_2)h_2 <= CT^{ε_4+a'}ϖt_2h_2 = CT^{σ_0}at_2³/T, σ_0 = ε_4+a'+7ε_1.
So at_2³ >= cT^{1-σ_0}. With λ >= T^{ε_*-1}t_2 and a <= C/T,
 M = λat_2^5 >= T^{ε_*-1}at_2^6 = T^{ε_*-1}(at_2³)²a^{-1} >= cT^{2+ε_*-2σ_0}.
For small σ_0 this contradicts M <= C_*T^{2+β/12} (ε_* = β/4). So there is no sequence T → ∞ with μ(B(0,T)) <= C_*T^{2+β/12}, and Theorem H2(b) holds with ε(d) = β(d)/12. ∎
