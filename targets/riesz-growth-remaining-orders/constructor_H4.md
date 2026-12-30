Curated by Paata Ivanisvili

# N055, all integers s >= 5 in all dimensions; no concentration of energy in thin clusters (constructor H, fourth report)

30 December 2026. [H2], [H3] = `constructor_H2.md`, `constructor_H3.md` in this folder; [G], [G2] = `targets/riesz-growth-all-radii/constructor_G.md`, `constructor_G2.md`; [R2], [R4], [R4b] = `targets/riesz-growth-integers/constructor_R2.md`, `constructor_R4.md`, `constructor_R4b.md`; [Ref] = `targets/reflectionless-square-function/constructor_A.md`; [V] = `paper/reflectionless-all-dimensions/main.tex`.

The condition (C) of [R2] (s <= 5, or s >= d-3, or d <= 15) is NOT assumed for ℝ^d. It is used only in ℝ^D, D = ⌊s⌋+2, where it always holds.

**Status: complete; the whole text was re-read once by the author. Not audited. It depends on [R4], [R4b] (thinness), which are not audited either.**

## 1. Claims

E_ν(B) = ∬_{B×B}|x-y|^{1-s}dν(x)dν(y); θ_ν(x,r) = r^{-s}ν(B(x,r)); K(x) = x|x|^{-s-1}.

**Theorem H5 (no concentration of energy in thin clusters).** Let s > 3, let n be an integer, s-1 < n <= s+1, n <= d, L an n-dimensional subspace of ℝ^d, N = L^⊥, x = x_L+x_N; C_0, c_0 > 0, Λ_0 >= 1. There are ζ = ζ(n,s,C_0,c_0) ∈ (0,1) and C_1 = C_1(d,s,n,C_0,c_0,Λ_0) with the following property. Let T >= 1 and let ν be a measure on ℝ^d with
(e1) θ_ν(x,r) <= T^{C_0} for x ∈ B(0,4), 0 < r <= 1;
(e2) there is a field G on supp ν∩B(0,2), |G| <= Λ_0(1+ν(B(0,2))^{-1}), such that for all X ∈ Lip_0(B(0,2);ℝ^d)
 ½∬_{B(0,4)²}K(x-y)·(X(x)-X(y))dν(x)dν(y) = -∫G·X dν;
(e3) ν(B(0,4))+E_ν(B(0,4)) <= Λ_0;
(e4) ∬_{B(0,4)²}|x_N-y_N|²|x-y|^{-s-1}dν(x)dν(y) <= Λ_0T^{-c_0}.
Then ∬_{B(0,1)²,|x-y|<=r}|x-y|^{1-s}dν(x)dν(y) <= C_1r^ζ for 0 < r <= 1.

*Meaning.* The constants do not depend on T. (e4) says that the cluster is flat over L in the sense of the energy; it follows from the virial identity in the directions N if the cluster lies in a thin neighbourhood of L, and it contains ALL small scales. So the energy cannot sit on scales below the thickness of the cluster, although nothing is known pointwise there and no positivity is available in ℝ^d.

**Theorem H6.** Let s >= 5 be an integer, d >= s+2, and let μ ≠ 0 be a nice reflectionless measure for the s-Riesz transform in ℝ^d. Then lim_{R→∞}R^{-g}μ(B(0,R)) = ∞ for every g < s/2+3/(s²-7).
So the answer to Question 10.4 of Jaye and Nazarov is YES for all integers s >= 5 in all dimensions (with [H2] also for s = 4). (For s = 5 the bound is 2(s-1)/3 = 8/3, as in [H3].)

## 2. Claim ledger

| No. | Statement | Status |
|---|---|---|
| H4.1 | measures on ℝ^n, n <= s+1, with finite energy and a constant field: small gain (Section 3) | [proof written], uses [H2, 3.3, 4.2, 4.3, 6.1], [H3, 3.1], [R2, 2.2] |
| H4.2 | Theorem H5 (Section 4) | [proof written], uses only Proposition 3.1 |
| H4.3 | growth on flat scales (Section 5) | [proof written], uses 3.1, H5, [H3, 11.1] |
| H4.4 | growth below the flat scales; the case t >= T^{1-ε_0} (Section 6) | [proof written], uses [V, Thm 1.3(a), Cor. 3.6], [R4, 4.2, Section 5] |
| H4.5 | Theorem H6 (Section 7) | [proof written], uses [R4, Theorem B], [R4b, Theorem C], [H2, 8.2-8.4], [H3] for s = 5 |

## 3. Measures on ℝ^n, n <= s+1, with finite energy and a constant field

s > 3; n is an integer, s-1 < n <= s+1. Let D = ⌊s⌋+2. Then s < D-1, s >= D-3 (so (C) holds for the pair (s,D)), and n <= D-1. We regard ℝ^n as a subspace of ℝ^D; all forms are used in ℝ^D. Let e = e(s) ∈ (0,1/8) be such that [H3, Lemma 3.1] holds in ℝ^D for κ_R = 2-2e', 0 < e' <= 2e, and such that [s-1,s-1+2e] contains no integer except possibly s-1. κ_R := 2-2e. χ is the cut-off of [H2] (χ = 1 on B(0,1), supp χ ⊂ B(0,2)), χ_{p,R} = χ((·-p)/R), χ_R = χ_{0,R}; h_κ(ω) = ∬_0^∞θ_ω(x,r)²r^{-κ}(dr/r)dω(x), h = h_{-κ_R}.

**The class 𝓛_n.** It consists of all measures ν on ℝ^n for which there are Q ∈ ℝ^n, C_ν >= 1, a_1 ∈ (0,1], ζ ∈ (0,1) with
(3.1) ν(B(0,R)) <= C_νR^{s-a_1} (R >= 1);
(3.2) ∬_{B(0,R)²,|x-y|<=r}|x-y|^{1-s}dνdν <= C_νR^{s+1}(r/R)^ζ (R >= 1, 0 < r <= 2R);
(3.3) ½∬K(x-y)·(X(x)-X(y))dν(x)dν(y) = -Q·∫X dν for all X ∈ Lip_0(ℝ^n;ℝ^n).
(The left side of (3.3) converges absolutely by (3.1), (3.2).) Let 𝔇_p(R) = Σ_{j>=0}2^{-j}θ_ν(p,2^jR) < ∞. If ν ∈ 𝓛_n and R >= 1, then ν^R(F) := R^{-s}ν(RF) belongs to 𝓛_n with the same Q, C_ν, a_1, ζ.

**Proposition 3.1.** *There are β = β(n,s) ∈ (0,1/4] and C = C(n,s) such that for all ν ∈ 𝓛_n, p ∈ ℝ^n, 0 < r <= R*
(3.4) θ_ν(p,r) <= C𝔇_p(R)(R/r)^{1-β}, h(χ_{p,R}ν) <= C𝔇_p(R)³R^{s+κ_R}.
*In particular: if liminf_{R→∞}R^{1-β}𝔇_0(R) = 0, then ν = 0. Moreover Q = 0 if ν ≠ 0.*

The point is that β and C do not depend on C_ν, a_1, ζ. In the proof C' denotes constants that may depend on ν (through C_ν, |Q|, a_1, ζ), and C constants that depend only on n, s.

*Step 0 (finiteness at every centre). For R >= 1, |p| <= R/4, 0 < r <= R/2: rθ_ν(p,r) <= C'R.*
Let ψ = χ_R, 0 < r_0 < R/8, N(x) = (|x-p|²+r_0²)^{1/2}, Y(x) = N(x)^{1-s}(x-p), so |Y| <= N^{2-s}. Let 𝐮 ∈ ℝ^D be a unit vector orthogonal to ℝ^n and p' = p+r_0𝐮. For x, y ∈ ℝ^n we have |x-p'| = N(x), and the 𝐮-component of the field |z-p'|^{1-s}(z-p') does not contribute to K(x-y)·(…), since x-y is orthogonal to 𝐮. So [R2, Lemma 2.2] in ℝ^D, for the measure ψν and the centre p' ∉ supp(ψν), gives
 S² := ∫_0^∞(rθ_{ψν}(p',r))²dr/r <= C∬K(x-y)·(Y(x)-Y(y))ψ(x)ψ(y)dνdν.
As ψ(x)²Y(x)-ψ(y)²Y(y) = ψ(x)ψ(y)(Y(x)-Y(y))+(ψ(x)-ψ(y))(ψ(x)Y(x)+ψ(y)Y(y)), (3.3) with X = ψ²Y gives
 S² <= C{|Q|∫ψ²N^{2-s}dν+∬|ψ(x)-ψ(y)||x-y|^{-s}ψ(x)N(x)^{2-s}dνdν}.
*Points |x| >= R/2.* There N^{2-s} <= CR^{2-s}. The pairs with |x-y| <= R/2 contribute <= CR^{2-s}R^{-1}E_ν(B(0,3R)) <= C'R² by (3.2), the pairs with |x-y| > R/2 contribute <= CR^{2-s}ν(B(0,2R))sup_x∫_{|x-y|>R/2}|x-y|^{-s}dν(y) <= C'R² by (3.1). *Points |x| < R/2.* Then ψ(x) = 1, and ψ(y) ≠ 1 only for |y| > R; contribution <= C'∫_{B(0,R/2)}N^{2-s}dν. Since |x-p'|² = |x-p|²+r_0², θ_{ψν}(p',r) >= r^{-s}ν(B(p,r/2)∩B(0,R)) for r >= 2r_0; so ϱ^{1-s}ν(B(p,ϱ)∩B(0,R)) <= CS for ϱ >= r_0, and with ϱ_i = 2^ir_0
 ∫_{B(0,R/2)}N^{2-s}dν <= CΣ_{i>=0,ϱ_i<=2R}ϱ_i^{2-s}ν(B(p,ϱ_i)∩B(0,R)) <= CΣ_iϱ_iS <= CRS.
The term with |Q| is treated in the same way. Together S² <= C'(R²+RS), so S <= C'R with C' independent of r_0. Let r_0 → 0. ∎

*Step 1 (a first averaged bound). Let e_1 = min(ζ/4,e), κ_s = -(2-2e_1). Then h_{κ_s}(χ_Rν) <= C'R^{s-κ_s} for R >= 1.*
By the invariance of 𝓛_n (h_κ(χν^R) = R^{κ-s}h_κ(χ_Rν)) let R = 1, ω = χν. For x ∈ supp ω and r <= 4, rθ_ω(x,r) <= C' by Step 0, and
 ∫dω(x)∫_{2^{-l-1}}^{2^{-l}}rθ_ω(x,r)dr/r <= C∬_{B(0,2)²,|x-y|<=2^{-l}}|x-y|^{1-s}dνdν <= C'2^{-lζ} (l >= -2).
So ∫dω∫_0^4(rθ_ω)²r^{-2e_1}dr/r <= C'Σ_{l>=-2}2^{2e_1l-ζl} <= C'. For r > 4, θ_ω(x,r) = r^{-s}ω(ℝ^n). ∎

*Step 2 (bootstrap). For κ_s <= κ <= -(2-4e) and R >= 1: h_κ(χ_Rν) <= C'R^{s-κ}.*
Again R = 1. This is the proof of [H2, Lemma 6.1] in ℝ^D (instead of ℝ^5), for the exponents κ ∈ [κ_s,-(2-4e)], with η_1 = e_1. We go through it. Write κ = -(2-2e'), e_1 <= e' <= 2e. *(a)* The two exponents are s and s+κ = s-(2-2e') > 1; the multipliers are positive by [H3, Lemma 3.1] in ℝ^D, locally uniformly in e' > 0; σ = s+κ/2 = s-1+e' is not an integer, by the choice of e. *(b)* α = κ+η_1; the numbers that have to be positive are 1-α/2 >= 1, 1+κ-α/2 = e'-e_1/2 >= e_1/2, 1+κ-α = 1-e_1, 2+κ-η_1 = 2e'-e_1 >= e_1. *(c)* As the field of ν is the constant vector -Q, one has J^0 = ∫F·V^χdω with V^χ(x) = ∫K(x-y)(χ(y)-χ(x))dν(y)-χ(x)Q (use (3.3) with X = χ²F); so in (6.3) of [H2] the bracket gets the additional term C|Q|, which is harmless. Take b = 2-2e_1; 2-κ-b > 0 as κ < 0; ∫Θdω <= h_{κ_s}(χ_{128}ν) <= C' by Step 1; ∫_{100}^∞θ_ν(x,t)dt/t <= C' by (3.1). *(d)* is unchanged; the induction starts with Step 1. ∎

*Step 3 (mean estimate with constants that depend only on n, s).* Let p ∈ ℝ^n, R > 0, ν' = χ_{p,R}ν, W = K_{s-κ_R}∗ν' and V(x) = ∫K(x-y)(χ_{p,R}(y)-χ_{p,R}(x))dν(y)-χ_{p,R}(x)Q. *Then h(ν') <= C∫V·W dν'.* By Step 2 (for a large ball) h_κ(ν') < ∞ for κ = -κ_R and for κ slightly larger. By (a)–(c) in the proof of [H2, 6.1] with κ = -κ_R, η_1 = e,
 H_{-κ_R}(ε) <= C{∫F_ε·V dν'+ε^{κ_R}∫_0^∞Φ(r)𝔴(r/ε)dr/r}, F_ε = K_{s-κ_R}∗φ_ε∗φ_ε∗ν'.
As ∫_0^∞ε^{κ_R}𝔴(r/ε)dε/ε = (2/e)r^{κ_R} and h(ν') < ∞, the last term tends to 0 along a sequence ε → 0. |F_ε| <= CŴ, Ŵ(x) = ∫|x-y|^{-(s-κ_R)}dν'(y) <= C∫_0^∞r^{κ_R}θ_{ν'}(x,r)dr/r, and Ŵ, V ∈ L²(ν'), because (∫_0^ϱθ dτ)² <= (2e)^{-1}ϱ^{2e}∫_0^ϱθ²τ^{κ_R}dτ/τ. So ∫F_ε·V dν' → ∫W·V dν' by dominated convergence. This is (3.3) of [H2] (with r^{κ_R} for r^{s-3}).
Now the proof of [H2, Proposition 3.3] applies with T = ∞, with the change [H3, 3.2] for κ_R, and with Q_{p,R} = Q+∫_{|y-p|>=4R}K(p-y)dν(y): for every Λ >= 4s, with C = C(n,s,Λ),
(3.5) h(χ_{p,R}ν) <= CΣ_{i>=0}8^{-Λi}(8^iR)^{κ_R}𝔇_p(8^iR)²ν(B(p,2·8^iR)).
(The sums that are absorbed are finite, because h(χ_{p,8^iR}ν) <= C'(|p|+8^iR+1)^{s+2} by Step 2 and Λ > s+2; the index j in part (ii) of that proof exists because ν(B(p,8^jR)) = O(8^{js}).) As 𝔇_p(λR) <= Cλ𝔇_p(R), (3.5) gives the second inequality in (3.4) and the other bounds in [H3, (3.1)] with 𝔇_p in place of 𝔇^e_p.

*Step 4 (centre estimate).* ∫_0^R(rθ_ν(p,r))²dr/r <= C(R𝔇_p(R))². This is the proof of [H2, Proposition 4.2] with T = ∞; only Case 1 occurs, since 8^{-Λ_1i}ν(B(p,2·8^iR)) → 0 for i → ∞. The form is the one of Step 0 in ℝ^D.

*Step 5 (small gain).* The proof of [H2, Theorem 4.3] applies, if there the supremum Y_* is taken over r_{min} <= r <= R, with an arbitrary r_{min} ∈ (0,R): then Y_* < ∞, only radii >= r_* >= r_{min} are used, and the constants β, C_2 do not depend on r_{min}. This proves (3.4).

*Step 6.* If liminf R^{1-β}𝔇_0(R) = 0, then (3.4) with p = 0 and fixed r gives ν(B(0,r)) = 0 for every r. Let ν ≠ 0. Take X = f_R𝐞, |𝐞| = 1, f_R = 1 on B(0,R), f_R = 0 off B(0,2R), with Lipschitz constant 1/R. For |x| <= 2R, by (3.4) and (3.1)
 R^{-1}∫_{|x-y|<R}|x-y|^{1-s}dν(y)+∫_{|x-y|>=R}|x-y|^{-s}dν(y) <= C𝔇_x(R)+CΣ_{i>=0}θ_ν(x,2^iR) <= C'R^{-a_1}.
So (3.3) gives |Q|ν(B(0,R)) <= C'R^{-a_1}ν(B(0,2R)). By (3.1) there are arbitrarily large R with 0 < ν(B(0,2R)) <= 2^{s+1}ν(B(0,R)). So Q = 0. ∎

## 4. Proof of Theorem H5

Let β = β(n,s) be the number of Proposition 3.1 and put
 ζ = min{β/8, 1/16, c_0/(8(C_0+1))}.
Suppose that the theorem is false for this ζ (and some Λ_0). Then there are T_j >= 1 and measures ν_j with (e1)–(e4) such that sup_{0<r<=1}r^{-ζ}∬_{B(0,1)²,|x-y|<=r}|x-y|^{1-s}dν_jdν_j → ∞. C, c denote constants that do not depend on j. Let
 Ψ(x) = (2-|x|)_+, λ_j = Ψν_j, G_j(r) = ∬_{|x-y|<=r}|x-y|^{1-s}dλ_jdλ_j, S_j = sup_{0<r<=1}r^{-ζ}G_j(r).
As Ψ >= 1 on B(0,1), S_j → ∞. By (e3) G_j(r) <= 4Λ_0 for all r.

**4.1. The extremal scale.** By (e1), ∫_{|x-y|<=r}|x-y|^{1-s}dν_j(y) <= CT_j^{C_0}r for x ∈ B(0,2), r <= 1, so
(4.1) r^{-ζ}G_j(r) <= CT_j^{C_0}r^{1-ζ}, 0 < r <= 1.
So S_j <= CT_j^{C_0}, and T_j → ∞. Choose r_j ∈ (0,1] with r_j^{-ζ}G_j(r_j) >= ½S_j, and put g_j = G_j(r_j). Then r_j^{-ζ} >= S_j/(8Λ_0), so r_j → 0; g_j >= ½S_jr_j^ζ >= r_j^ζ for large j; and by (4.1) r_j^{1-ζ} >= cS_jT_j^{-C_0} >= T_j^{-C_0} for large j, so
(4.2) r_j >= T_j^{-2C_0}.
Moreover, for large j,
(4.3) G_j(Rr_j) <= 2R^ζg_j for all R > 0:
for Rr_j <= 1 this is the choice of r_j, and for Rr_j > 1, G_j <= 4Λ_0 <= 8Λ_0S_j^{-1}r_j^{-ζ}g_j <= R^ζg_j.

**4.2. Typical points.** Let U_r(x) = ∫_{|x-y|<=r}|x-y|^{1-s}dλ_j(y), u(x) = U_{r_j}(x), N_j(x) = ∫|x_N-y_N|²|x-y|^{-s-1}dλ_j(y), and Ū_j(x) = ∫_{B(0,4)}|x-y|^{1-s}dν_j(y). dm_j = g_j^{-1}u dλ_j is a probability measure. *There are Λ = Λ(d,ζ) and, for large j, points x_j ∈ supp λ_j with 0 < u_j := u(x_j) < ∞ and*
(T0) Ψ(x_j) >= r_j^{2ζ};
(T1) U_{Rr_j}(x_j) <= Λmax(R^{2ζ},R^{ζ/2})u_j for R = 2^i, i ∈ ℤ;
(T2) ∫_{B(x_j,Rr_j)}U_{ϱr_j}dλ_j <= ΛR^{2ζ}(ϱ/R)^{ζ/2}u_jλ_j(B(x_j,Rr_j)) for R = 2^i, i >= 0, ϱ = 2^l, l <= i+1;
(T3) ∫_{B(x_j,Rr_j)}N_jdλ_j <= RT_j^{-c_0/4}u_jλ_j(B(x_j,Rr_j)) for R = 2^i, i >= 0;
(T4) Ū_j(x_j) <= r_j^{-2ζ}u_j; (T5) u_j >= r_j^{2ζ}/ν_j(B(0,2)).
*Proof.* We show that the m_j-measure of the set where (T1) or (T2) fails is <= 1/2 for a suitable Λ, and that it tends to 0 for the others. We use the covering inequality ∫_{B(y,ϱ)}λ(B(x,ϱ))^{-1}dλ(x) <= C_d for every measure λ and every ϱ.
(T0): the measure is g_j^{-1}∫_{Ψ<r_j^{2ζ}}Ψu dν_j <= r_j^{2ζ}·2Λ_0/r_j^ζ → 0.
(T1): ∫(U_{Rr_j}/u)dm_j = G_j(Rr_j)/g_j <= 2R^ζ. By Chebyshev's inequality the measure is <= Σ_i2R^ζ/(Λmax(R^{2ζ},R^{ζ/2})) <= C_ζ/Λ.
(T2): by the covering inequality and (4.3)
 ∫[u(x)λ_j(B(x,Rr_j))]^{-1}∫_{B(x,Rr_j)}U_{ϱr_j}dλ_jdm_j(x) <= C_dG_j(ϱr_j)/g_j <= 2C_dϱ^ζ,
so the measure is <= Λ^{-1}Σ_{i>=0}Σ_{l<=i+1}2C_dϱ^{ζ/2}R^{-3ζ/2} <= C_{d,ζ}Λ^{-1}Σ_i2^{-iζ} <= C_{d,ζ}/Λ.
(T3): in the same way, with ∫N_jdλ_j <= 4Λ_0T_j^{-c_0} (this is (e4)), the measure is <= CΣ_{i>=0}2^{-i}T_j^{c_0/4-c_0}/g_j <= CT_j^{-3c_0/4}r_j^{-ζ} <= CT_j^{-3c_0/4+2C_0ζ} → 0, because 2C_0ζ <= c_0/4.
(T4): the measure is <= r_j^{2ζ}g_j^{-1}∫Ū_jdλ_j <= 2Λ_0r_j^ζ → 0. (T5): the measure is <= g_j^{-1}r_j^{2ζ}ν_j(B(0,2))^{-1}λ_j(ℝ^d) <= 2r_j^ζ → 0. ∎

**4.3. Blow-up.** Put
 λ̃_j(F) = (u_jr_j^{s-1})^{-1}λ_j(x_j+r_jF), ν̃_j(F) = (u_jr_j^{s-1})^{-1}Ψ(x_j)ν_j(x_j+r_jF).
As |Ψ(x)-Ψ(x_j)| <= |x-x_j| and Ψ(x_j) >= r_j^{2ζ}, for fixed R the ball B(x_j,Rr_j) lies in B(0,2) for large j, and ν̃_j = (1+O(Rr_j^{1-2ζ}))λ̃_j on B(0,R). With Ũ_R(y) = ∫_{|y-z|<=R}|y-z|^{1-s}dλ̃_j(z) = U_{Rr_j}(x_j+r_jy)/u_j, (T1)–(T3) give for R = 2^i >= 1 and dyadic ϱ
(4.4) Ũ_1(0) = 1, Ũ_ϱ(0) <= Λϱ^{ζ/2} (ϱ <= 1), λ̃_j(B(0,R)) <= R^{s-1}Ũ_R(0) <= ΛR^{s-1+2ζ};
(4.5) ∫_{B(0,R)}Ũ_ϱdλ̃_j <= ΛR^{2ζ}(ϱ/R)^{ζ/2}λ̃_j(B(0,R)) <= Λ²R^{s-1+4ζ}(ϱ/R)^{ζ/2} (ϱ <= 2R);
(4.6) ∬_{B(0,R)²}|y_N-z_N|²|y-z|^{-s-1}dλ̃_jdλ̃_j <= RT_j^{-c_0/4}λ̃_j(B(0,R)) → 0.
*The equation.* Let X̃ ∈ Lip_0(B(0,R);ℝ^d) and R' = 2^{i'} >= 2R. Use (e2) with X(x) = X̃((x-x_j)/r_j) and multiply by r_j^s(Ψ(x_j)/(u_jr_j^{s-1}))²:
 ½∬_{B(0,R')²}K(y-z)·(X̃(y)-X̃(z))dν̃_jdν̃_j = -∫G̃_j·X̃dν̃_j,
 G̃_j(y) = (Ψ(x_j)r_j/u_j){G_j^*(x)+∫_{B(0,4)∖B(x_j,R'r_j)}K(x-z)dν_j(z)}, x = x_j+r_jy, |y| <= R,
G_j^* the field of (e2) for ν_j. We claim limsup_jsup_{B(0,R)}|G̃_j| <= CR'^{2ζ-1}.
- By (e3) |G_j^*| <= 2Λ_0²/ν_j(B(0,2)) <= 2Λ_0²r_j^{-2ζ}u_j ((T5)); this part of G̃_j is <= Cr_j^{1-2ζ}.
- |K(x-z)| <= 2^s|x_j-z|^{-s} for the points z in the integral. If |z-x_j| <= ½Ψ(x_j), then Ψ(z) >= ½Ψ(x_j), so dν_j <= 2Ψ(x_j)^{-1}dλ_j there, and by (T1) ∫_{|z-x_j|>=R'r_j}|x_j-z|^{-s}dλ_j <= Σ_{i>=0}(2^iR'r_j)^{-1}U_{2^{i+1}R'r_j}(x_j) <= CR'^{2ζ-1}u_j/r_j. This part of G̃_j is <= CR'^{2ζ-1}.
- If |z-x_j| > ½Ψ(x_j) >= ½r_j^{2ζ}, then |x_j-z|^{-s} <= 2r_j^{-2ζ}|x_j-z|^{1-s}, and by (T4) the integral is <= Cr_j^{-4ζ}u_j. This part of G̃_j is <= Cr_j^{1-4ζ} → 0.

**4.4. The limit.** By (4.4) a subsequence of λ̃_j, and the same subsequence of ν̃_j, converges weakly to a measure λ on ℝ^d.
*λ ≠ 0.* For dyadic ϱ < 1, 1 = Ũ_1(0) <= Λϱ^{ζ/2}+ϱ^{1-s}λ̃_j(closure of B(0,1)). Take ϱ with Λϱ^{ζ/2} <= ½. So λ(closure of B(0,1)) >= c > 0.
*Support.* By (4.6) and lower semicontinuity (first for the pairs |y-z| > τ) y_N = z_N for λ×λ-almost all (y,z). So λ is carried by an affine plane 𝐛+L, |𝐛| <= 1, 𝐛 ∈ N. We regard it as a measure on ℝ^n with the origin 𝐛.
*Bounds.* (4.4), (4.5) give for R >= 1, 0 < ϱ <= 2R, with another C: λ(B(𝐛,R)) <= CR^{s-1+2ζ} and ∬_{B(𝐛,R)²,|y-z|<=ϱ}|y-z|^{1-s}dλdλ <= CR^{s-1+4ζ}(ϱ/R)^{ζ/2}.
*Zero field.* Let X̃ ∈ Lip_0(B(0,R);ℝ^d). By (4.5) the pairs with |y-z| < ϱ contribute <= C_{X̃}ϱ^{ζ/2} to the left side of the equation, uniformly in j; for the other pairs we can pass to the limit (for all R' outside a countable set; the claim on G̃_j holds for all R' >= 2R with another C). So |½∬_{B(0,R')²}K(y-z)·(X̃(y)-X̃(z))dλdλ| <= CR'^{2ζ-1}∫|X̃|dλ. Let R' → ∞: ½∬K(y-z)·(X̃(y)-X̃(z))dλdλ = 0.
So λ ∈ 𝓛_n with Q = 0, a_1 = 1-2ζ, and ζ/2 in place of ζ. Its density satisfies 𝔇_𝐛(R) <= CR^{-1+2ζ} for R >= 1, so R^{1-β}𝔇_𝐛(R) <= CR^{2ζ-β} → 0, as ζ <= β/8. By Proposition 3.1 λ = 0, a contradiction. ∎

*Remark.* If the cluster is flat over a subspace of dimension <= s-1, enlarge this subspace: (e4) becomes weaker, and there is always an integer n with s-1 < n <= s+1.

## 5. Growth on flat scales

**5.1. Setting.** μ ≠ 0 is a nice reflectionless measure, θ <= 1, 0 ∈ E = supp μ, T is large; M, a, t, q, F, 𝔇_T(p,r), (q',𝔣), 𝔇^e(r) = 𝔇^e_0(r) are as in [H2, 3.0]; the effective field (q',𝔣) is any one that is admissible there with a constant C_𝔣. Constants C depend on d, s, C_𝔣 and on named parameters. Put
 E(r) = E_μ(B(0,r)), 𝐅(r) = 𝔇^e(r)+(r^{-s-1}E(r))^{1/2}.
*Elementary:* 𝔣 <= C𝐅; θ(0,r) <= 𝐅(r); there is C_6 = C_6(s) with 𝐅(r) <= C(ϱ/r)^{C_6}𝐅(ϱ) for r <= ϱ <= T/64 (because 𝔇_T(0,r) <= C𝔇_T(0,8r), 𝔣 is non-decreasing and E too).
For ρ' <= T/64 the local equation [G, (5.4)] can be written as follows (separate the pairs with one point in {4ρ' <= |y| < T/8}): for X ∈ Lip_0(B(0,2ρ');ℝ^d)
(5.1) ½∬_{B(0,4ρ')²}K(x-y)·(X(x)-X(y))dμdμ = -∫(Q_{ρ'}+F_{ρ'})·X dμ, Q_{ρ'} = q'+∫_{4ρ'<=|y|<T/8}K(-y)dμ(y),
 |F_{ρ'}(x)| <= 𝔣(ρ')+C|x|∫_{4ρ'<=|y|<T/8}|y|^{-s-1}dμ(y) <= C{𝔣(ρ')+(|x|/ρ')𝔇_T(0,ρ')} for x ∈ E, |x| <= 2ρ'.
*Flat scales.* Let 0 < ε <= 1/10. The scale r is called *ε-flat over L* (L a subspace, N = L^⊥) if there is b_0 ∈ N with |x_N-b_0| <= T^{-ε}r for all x ∈ E with |x| <= T^{ε/4}r.

**Proposition 5.1.** *Let n be an integer with s-1 < n <= s+1, β = β(n,s) the number of 3.1, ε, ε_4 > 0, and b ∈ (1-β,1); if n = s is an integer, let b ∈ (0,1) be arbitrary. Let T run through a sequence tending to ∞, and let 1 <= h_* <= t_* <= T^{1-ε} and L, dim L <= n, be such that all scales r ∈ [h_*,t_*] are ε-flat over L (h_*, t_*, L, q', 𝔣 may depend on T; ε, C_𝔣 do not; 5.1 is used for T of this sequence). Then for all large T of the sequence*
 𝐅(h_*) <= T^{ε_4}𝐅(t_*)(t_*/h_*)^b.

*Proof.* We may assume dim L = n (enlarge L). Suppose that the claim fails for T = T_j → ∞. All quantities depend on j; rotate the coordinates so that L does not depend on j. Choose r_j ∈ [h_*,t_*] with
(5.2) 𝐅(r)r^b <= 2𝐅(r_j)r_j^b for r ∈ [h_*,t_*], 𝐅(r_j)r_j^b >= 𝐅(h_*)h_*^b > T^{ε_4}𝐅(t_*)t_*^b.
Put 𝐅_j = 𝐅(r_j), J_j = t_*/r_j. Then 𝐅_j >= T^{ε_4}𝐅(t_*), and 𝐅_j <= CJ_j^{C_6}𝐅(t_*); so J_j → ∞. Also 𝔣(r) <= 𝔣(t_*) <= CT^{-ε_4}𝐅_j for r <= t_*. Let μ_j(A) = μ(r_jA)/(r_j^s𝐅_j). By (5.2), for 1 <= ρ <= J_j
(5.3) μ_j(B(0,ρ)) <= 2ρ^{s-b}, E_{μ_j}(B(0,ρ)) = r_j^{-s-1}𝐅_j^{-2}E(ρr_j) <= 4ρ^{s+1-2b}.
(5.1) with ρ' = ρr_j becomes, for X ∈ Lip_0(B(0,2ρ);ℝ^d), 1 <= ρ <= J_j,
(5.4) ½∬_{B(0,4ρ)²}K(x-y)·(X(x)-X(y))dμ_jdμ_j = -∫(Q_j^ρ+F_j^ρ)·X dμ_j, |F_j^ρ(x)| <= C{T^{-ε_4}+|x|ρ^{-1-b}},
Q_j^ρ = Q_{ρr_j}/𝐅_j. In the rest of the proof ρ, ρ' are dyadic numbers >= 1, "large j" means j >= j(ρ), and C does not depend on ρ, j.
*(a) The vectors Q_j^ρ.* For ρ <= ρ' <= J_j/16, |Q_j^ρ-Q_j^{ρ'}| <= CΣ_{ρ<=2^i<=4ρ'}2^{-is}μ_j(B(0,2^{i+1})) <= C_bρ^{-b}. Use (5.4) with 2ρ in place of ρ and X = f𝐞, |𝐞| = 1, f = 1 on B(0,2ρ), f = 0 off B(0,4ρ), Lipschitz constant 1/ρ: |Q_j^{2ρ}|μ_j(B(0,2ρ)) <= C{ρ^{-1}E_{μ_j}(B(0,8ρ))+(T^{-ε_4}+ρ^{-b})μ_j(B(0,4ρ))} <= Cρ^{s-2b} for large j. Hence
(5.5) |Q_j^ρ|μ_j(B(0,2ρ)) <= Cρ^{s-2b} for large j.
*(b) The N-energy.* Let η(x) = x_N-b_0/r_j, with b_0 for the scale r_j. For large j, |η| <= T^{-ε} on supp μ_j∩B(0,16ρ). Let ψ = 1 on B(0,ρ), ψ = 0 off B(0,2ρ), Lipschitz constant 1/ρ, and X = ψ²η. As (x-y)·v = (η(x)-η(y))·v for v ∈ N,
 K(x-y)·(X(x)-X(y)) = |x-y|^{-s-1}{|ψ(x)η(x)-ψ(y)η(y)|²-(ψ(x)-ψ(y))²η(x)·η(y)}.
So (5.4) gives
 ½∬_{B(0,ρ)²}|x_N-y_N|²|x-y|^{-s-1}dμ_jdμ_j <= Cρ^{-2}T^{-2ε}E_{μ_j}(B(0,4ρ))+T^{-ε}{|Q_j^ρ|+C}μ_j(B(0,2ρ)) <= C_ρT^{-ε} <= T^{-ε/2} for large j.
*(c) No concentration.* For fixed ρ put ν(A) = ρ^{b-s}μ_j(ρA). For large j the hypotheses of Theorem H5 hold with C_0 = s+3, c_0 = ε/2 and a Λ_0 that does not depend on ρ, j: (e1) θ_ν(x,r) <= ρ^b/𝐅_j, and 𝐅_j >= 𝔇_T(0,r_j) >= c_μ(r_j/T)(T/2)^{-s} >= T^{-s-2}; (e2) by (5.4) the field is ρ^b(Q_j^ρ+F_j^ρ)(ρ·), and |ρ^bF_j^ρ| <= C on B(0,2ρ) for large j, ρ^b|Q_j^ρ| <= Cρ^{s-b}/μ_j(B(0,2ρ)) = C/ν(B(0,2)) by (5.5); (e3) by (5.3), as E_ν(B(0,4)) = ρ^{2b-s-1}E_{μ_j}(B(0,4ρ)); (e4) by (b) with 4ρ in place of ρ, since ρ^{2b-s-1} <= 1. So with ζ, C_1 independent of ρ, j
(5.6) ∬_{B(0,ρ)²,|x-y|<=r}|x-y|^{1-s}dμ_jdμ_j <= C_1ρ^{s+1-2b}(r/ρ)^ζ for 0 < r <= ρ and large j.
*(d) The limit belongs to 𝓛_n.* By (5.3) a subsequence of μ_j converges weakly to a measure ν on ℝ^d. As 0 ∈ supp μ_j, |x_N| <= 2T^{-ε} on supp μ_j∩B(0,16ρ) for large j; so supp ν ⊂ L ≅ ℝ^n. (3.1) holds with a_1 = b, (3.2) by (5.6). *ν ≠ 0:* we have 𝐅_j^{-1}𝔇^e(r_j)+E_{μ_j}(B(0,1))^{1/2} = 1. If E_{μ_j}(B(0,1)) >= 1/16 for infinitely many j, then by (5.6) with ρ = 1 the pairs with |x-y| > r contribute at least 1/16-C_1r^ζ >= 1/32 for a fixed small r, so μ_j(B(0,1))² >= r^{s-1}/32, and ν ≠ 0. Otherwise 𝔇^e(r_j) >= ¾𝐅_j, so 𝔇_T(0,r_j) >= ½𝐅_j for large j; since 𝔇_T(0,r_j) = Σ_{i<i_0}2^{-i}θ(0,2^ir_j)+2^{-i_0}𝔇_T(0,2^{i_0}r_j), and the last term is <= 2·2^{-i_0}𝐅_j <= ¼𝐅_j for i_0 = 3, μ_j(B(0,8)) >= c, and ν ≠ 0. *(3.3):* for dyadic ρ with ν(B(0,ρ)) > 0 the Q_j^ρ are bounded by (5.5). Passing to a subsequence, Q_j^ρ → Q^ρ for all these ρ, and by (a) Q^ρ → Q for ρ → ∞. Let X ∈ Lip_0(ℝ^d;ℝ^d). By (5.6) the pairs with |x-y| < r contribute O(r^ζ) to the left side of (5.4), uniformly in j. Let j → ∞ (for ρ outside a countable set, after a small change of ρ) and then ρ → ∞: |F_j^ρ| <= C(T^{-ε_4}+|x|ρ^{-1-b}) does not contribute, and we get (3.3). So ν ∈ 𝓛_n, and by (5.3) its density satisfies 𝔇_0(R) <= CR^{-b} for R >= 1.
*(e) Contradiction.* If b > 1-β, then R^{1-β}𝔇_0(R) → 0, so ν = 0 by Proposition 3.1. If n = s is an integer, then by 3.1, for |p| <= ρ, 0 < r <= ρ, ρ >= 1, ν(B(p,r)) <= C𝔇_p(ρ)(ρ/r)^{1-β}r^s <= Cρ^{-b}(ρ/r)^{1-β}r^s, h_{-κ_R}(χ_ρν) <= Cρ^{s+κ_R-3b}, and Q = 0. These are the hypotheses (L1) (with A = 1-β), (L2⁻), (L3) of [H3, Proposition 11.1] (a' = b, k = n; the proof there uses only the positivity of the forms in ℝ^{k+1} and works for our e(n,s)). So ν = 0. In both cases this contradicts ν ≠ 0. ∎

**Lemma 5.2 (mean potential and constant field at one flat scale).** *Let ε, ε' > 0. There is C = C(d,s,C_𝔣,ε,ε') such that for large T: if t_* <= T^{1-ε-ε'}, t_* >= 1, and all scales in [t_*,T^{ε'}t_*] are ε-flat over a subspace of dimension <= s+1, then there is R ∈ [t_*,T^{ε'}t_*] with*
(5.7) E(R) <= CRμ(B(0,2R))𝔇^e(R), |Q_R| <= C𝔇^e(R).
*Consequently 𝐅(t_*) <= T^{C_7ε'}𝔇^e(t_*), and |Q_{R'}| <= CT^{C_7ε'}𝔇^e(t_*)+C(log T)sup_{R'<=r<=t_*}θ(0,4r) for 1 <= R' <= t_*, C_7 = C_7(s).*
*Proof.* Let R_i = 8^it_*, 0 <= i <= I, where I is the largest integer with 8^{I+2} <= T^{ε'}. As 0 ∈ E and θ <= 1, c_μ <= μ(B(0,R_i)) <= CR_i^s and (2R_i)^{1-s}μ(B(0,R_i))² <= E(R_i) <= CR_iμ(B(0,R_i)); all these numbers lie in [T^{-C},T^C]. So the number of i <= I with E(64R_i) > AE(R_i), or with μ(B(0,64R_i)) > Aμ(B(0,R_i)), is <= C log T/log A < I for a suitable A = A(ε',s). Hence there is R = R_i with
(5.8) E(64R) <= AE(R), μ(B(0,64R)) <= Aμ(B(0,R)). Put 𝔪 = μ(B(0,2R)).
*The constant vectors.* For R' ∈ {R,2R,4R}: |Q_{R'}|μ(B(0,2R')) <= C{R^{-1}E(16R')+𝔇^e(R)μ(B(0,4R'))}. (Use (5.1) for 2R' with X = f𝐞, f = 1 on B(0,2R'), f = 0 off B(0,4R'), and |Q_{R'}-Q_{2R'}| <= C𝔇^e(R).) With (5.8)
(5.9) |Q_{R'}|μ(B(0,2R')) <= CA{R^{-1}E(R)+𝔇^e(R)𝔪}, R' ∈ {R,2R,4R}.
*First claim.* If E(R) <= R𝔪𝔇^e(R), there is nothing to prove. Let E(R) > R𝔪𝔇^e(R), and let ν(B) = 𝔠μ(RB) with 𝔠² = R^{1-s}/E(R). Then E_ν(B(0,1)) = 𝔠²R^{s-1}E(R) = 1. We check the hypotheses of Theorem H5 with C_0 = s+1, c_0 = ε/2, Λ_0 = Λ_0(A). (e1): 𝔠² <= CR^{1-s}R^{s-1}c_μ^{-2}, so θ_ν <= 𝔠R^s <= T^{s+1}. (e3): E_ν(B(0,4)) <= A and ν(B(0,4))² <= 8^{s-1}E_ν(B(0,4)). (e2): by (5.1) with ρ' = R the field is G = 𝔠R^s(Q_R+F_R)(R·), |F_R| <= C𝔇^e(R), and by (5.9)
 |G|ν(B(0,2)) <= 𝔠²R^s{|Q_R|+C𝔇^e(R)}𝔪 <= CA𝔠²R^{s-1}{E(R)+R𝔪𝔇^e(R)} <= 2CA.
(e4): as in part (b) of the last proof, now with (5.1) for ρ' = 4R and ψ = 1 on B(0,4R), ψ = 0 off B(0,8R): since |x_N-b_0| <= T^{-ε}R on E∩B(0,8R),
 ½∬_{B(0,4R)²}|x_N-y_N|²|x-y|^{-s-1}dμdμ <= CT^{-2ε}E(16R)+T^{-ε}R{|Q_{4R}|+C𝔇^e(R)}μ(B(0,8R)) <= C_AT^{-ε}{E(R)+R𝔪𝔇^e(R)},
and this has to be multiplied by 𝔠²R^{s-1}. So for large T Theorem H5 gives: the pairs with |x-y| <= r contribute at most C_1r^ζ <= ½ to E_ν(B(0,1)) = 1, for a fixed r = r(d,s,C_𝔣,ε,ε') ∈ (0,1). So ½ <= r^{1-s}ν(B(0,1))², that is, E(R) <= CR^{1-s}𝔪² <= CR𝔪𝔇^e(R), because R^{-s}𝔪 <= Cθ(0,2R) <= C𝔇^e(R).
*Second claim.* By (5.9) for R' = R and the first claim, |Q_R|𝔪 <= C𝔇^e(R)𝔪.
*Consequences.* E(t_*) <= E(R) <= CR^{s+1}𝔇^e(R)², and 𝔇^e(R) <= C(R/t_*)²𝔇^e(t_*) ([H2, (3.0)]). Moreover Q_{R'}-Q_R = ∫_{4R'<=|y|<4R}K(-y)dμ, and θ(0,r) <= 𝔇^e(r) <= C(r/t_*)²𝔇^e(t_*) for t_* <= r <= 8R. ∎

## 6. Growth below the flat scales, and the case t >= T^{1-ε_0}

**Lemma 6.1.** *Let s > 5. In the setting of 5.1 there is C = C(d,s,C_𝔣) such that for 1 <= R <= T/2^{10}*
(6.1) 𝔠_μ := (∬_{B(0,1)²}|x-y|^{1-s}dμdμ)^{1/2} <= CR^{(s-3)/2}{𝐅(4R)+|Q_R|}.
*Proof.* N(x) = (|x|²+1)^{1/2}, Y(x) = N(x)^{-4}x, |Y| <= N^{-3}, ψ = χ(·/R). By [V, Theorem 1.3(a) and Corollary 3.6] with κ = 4 < s-1, for the positive measure ψμ, with η = η(s) > 0,
 η𝓔 <= ∬K(x-y)·(Y(x)-Y(y))ψ(x)ψ(y)dμdμ, 𝓔 := ∬(N(x)N(y))^{-2}|x-y|^{1-s}ψ(x)ψ(y)dμdμ.
As in Step 0 of Section 3, (5.1) with ρ' = R and X = ψ²Y gives
 η𝓔 <= 2{|Q_R|+C𝔇^e(R)}∫ψ²|Y|dμ+2∬_{B(0,4R)²}|ψ(x)-ψ(y)||x-y|^{-s}ψ(x)|Y(x)|dμdμ.
In the last integral the points |x| >= R/2 contribute <= CR^{-1}R^{-3}E(4R) <= CR^{s-3}𝐅(4R)², and the points |x| < R/2 (then |y| >= R, |x-y| >= R/2) contribute <= CR^{-s}μ(B(0,4R))∫ψ|Y|dμ <= C𝐅(4R)∫ψ|Y|dμ. Let m_i = ∫_{2^i<=N<2^{i+1}}ψ dμ. Then 𝓔 >= cΣ_i2^{-4i}2^{i(1-s)}m_i², so m_i <= C2^{i(s+3)/2}𝓔^{1/2} and, as s > 3,
 ∫ψ|Y|dμ <= Σ_{i>=0,2^i<=3R}2^{-3i}m_i <= CR^{(s-3)/2}𝓔^{1/2}.
So 𝓔 <= C{|Q_R|+𝐅(4R)}R^{(s-3)/2}𝓔^{1/2}+CR^{s-3}𝐅(4R)², hence 𝓔 <= CR^{s-3}{|Q_R|+𝐅(4R)}². Finally 𝓔 >= ¼𝔠_μ². ∎

**Lemma 6.2.** *Let s > 5 and 0 < ε_0 <= 1/(s+4). There is no sequence T → ∞ with μ(B(0,T)) <= C_*T^{s/2+1/2} and t >= T^{1-ε_0} (or a = 0).*
*Proof.* Suppose there is one. Let r_0 = T^{1-ε_0}/8 <= t. For r <= r_0 we have ar² <= Mr^{1-s}, since a = Mt^{-s-1}. We use the basic example q' = q, 𝔣(r) = Car; if a = 0, then μ lives on the closed ball of radius T/8, F = 0, and we take 𝔣(r) = MT^{-s-1}r instead. We need a bound of the mean potential, and we get it from [R4, Proposition 4.2] by the recursion of [R4, Section 5]; that proposition holds for all d, s, without flatness, and does not contain t. Notation of [R4]: p(x) = ∫_{|x-x'|<T/8}|x-x'|^{1-s}dμ(x'), u, en, U, Z; f_{x_0,ϱ}(x) = (1-|x-x_0|²/ϱ²)_+^{Lam}. Let ε > 0 be small, and for r <= r_0 let P(r) be the supremum of ∫fp dμ/∫f dμ over f = f_{x_0,ϱ}, |x_0| <= 2r, T^{-ε/8}r <= ϱ <= r, μ(B(x_0,ϱ/2)) >= T^{-C_3}.
*q.* As in [R4, 5.1], with ρ ∈ [T^{-ε/16}r,T^{-ε/32}r] such that μ(B(0,4ρ)) <= T^{ε/32}μ(B(0,ρ)): |q| <= CT^{ε/32}{T^{ε/16}P(r)/r+Mρ^{-s}+aρ}, and aρ <= Mρ^{-s} <= T^{sε/16}Mr^{-s}.
*Recursion.* Take R_* = T^{-ε/4}r, ρ_{min} = T^{-2s} in [R4, 4.2]. For y ∈ G, |y| <= 3r: en(y,64R_*) <= CMR_*^{1-s}P(8r); U(y,R_*) <= CMR_*^{1-s} <= CT^{sε/4}Mr^{1-s}; (a|y|+aR_*)R_* <= Car² <= CMr^{1-s}; |q|R_* <= CT^{-ε/8}P(r)+CT^{sε}Mr^{1-s}. By ab <= T^{-ε/4}a²+T^{ε/4}b² for the first term, Z(y)^{1/2} <= CT^{-ε/8}{P(r)+P(8r)}+CT^{sε}Mr^{1-s}. With del ≪ ε this gives, as in [R4, 5.2] (Mr^{1-s} >= cT^{1-s} for r <= T), for r <= r_0/8
 P(r) <= T^{-ε/11}P(8r)+T^{2sε}Mr^{1-s}.
As P <= CT, J = J(s,ε) steps give P(r) <= T^{3sε}Mr^{1-s} for r <= T^{-ε}r_0.
*End.* Let r = T^{-ε}r_0 and R = r/2^7. Then E(4R) <= ∫_{B(0,4R)}p dμ <= C∫f_{0,r}p dμ <= CT^{3sε}M²r^{1-s}, 𝔇^e(4R) <= C(MR^{-s}+aR) <= CMR^{-s}, |Q_R| <= |q|+∫_{4R<=|y|<T/8}|y|^{-s}dμ <= T^{Cε}MR^{-s}, so 𝐅(4R)+|Q_R| <= T^{Cε}MR^{-s}. By (6.1), M >= cT^{-Cε}R^{(s+3)/2} >= cT^{(1-ε_0)(s+3)/2-C'ε}. Since (s+3)ε_0/2 < 1/2, the exponent is > s/2+1 for small ε, a contradiction. ∎

## 7. Proof of Theorem H6

For s = 5 the condition (C) holds in every dimension, and the theorem is [H3, Theorem H3(b)] (2(s-1)/3 = 8/3 = 5/2+3/18). Let s = k >= 6 be an integer, d >= s+2, g < s/2+3/(s²-7), and suppose that μ(B(0,T)) <= C_*T^g for a sequence T → ∞; θ <= 1, 0 ∈ E. T always belongs to this sequence. By Lemma 6.2 a > 0 and t < T^{1-ε_0}, ε_0 = 1/(s+4), for large T. σ denotes small positive numbers, which may change from line to line; they can be made as small as we like by the choice of the parameters ε_* ≫ ε_1 > 0, ε', ε_4, ε_6 (ε_* first, then ε_1, then the others). t_+ = T^{ε_1}t.

**7.1. First level.** By [R4, Theorem B] there are orthogonal subspaces L_1, N_1 = L_1^⊥, dim L_1 <= s+1, and b_1 ∈ N_1 with
(7.1) |x_{N_1}-b_1| <= CT^{ε_1-1}r² for x ∈ E, |x| <= r, t_+ <= r <= T^{1-ε_1}.
Put h_1 = max(1,T^{7ε_1-1}t²). *All scales r ∈ [h_1,T^{1-3ε_1}] are ε_1-flat over L_1:* for |x| <= T^{ε_1/4}r, (7.1) gives |x_{N_1}-b_1| <= CT^{ε_1-1}max(T^{ε_1/2}r²,t_+²) <= T^{-ε_1}r, because T^{3ε_1-1}t² <= T^{-4ε_1}h_1.
The effective field, λ, t_2, and the regimes D and F are those of [H2, 8.2] = [G2, 13.2] (only s = k is used there):
(A) if dim L_1 <= s: λ = 1, t_2 = t, q' = q, 𝔣(r) = C_0ar;
(B) if dim L_1 = s+1: λ ∈ [0,1) is the largest eigenvalue of **A**|_{L_1} divided by a, t_2 = (M/(λa))^{1/(s+1)} >= t, q' = q_{L_1}, 𝔣(r) = C_0a{λr+max(min(r,T^{2ε_1-1}r²),T^{2ε_1-1}t_+²)}.
𝔇_T(0,r) <= CMr^{-s} for r <= T/4. Regime D: (B) and λT < T^{ε_*}t_2. Regime F: all other cases; then λT >= T^{ε_*}t_2 (in case (A) by t < T^{1-ε_0}, if ε_* <= ε_0).

**7.2. Regime D.** Let t_3 = (MT/a)^{1/(s+2)} and α = Mt_3^{-s} = at_3²/T. So t_3^{s+2} = t^{s+1}T; hence t_3 >= T^{ε_0/(s+2)}t >= t_+ and t_3 <= T^{1-ε_0/2}. As in [H2, 8.3], 𝔇^e(t_3) <= CT^{ε_*}α. (If λ > 0, then λT = t_3^{s+2}/t_2^{s+1}, so (t_3/t_2)^{s+2} < T^{ε_*} and λat_3 = α(t_3/t_2)^{s+1} <= T^{ε_*}α.) By Lemma 5.2 (t_* = t_3, flatness over L_1)
 𝐅(t_3) <= T^σα, |Q_{R'}| <= T^σα+C(log T)sup_{R'<=r<=t_3}θ(0,4r) (1 <= R' <= t_3).
Fix b ∈ (1-β(s+1,s),1). By Proposition 5.1 with n = s+1, for all r ∈ [h_1,t_3] and large T, 𝐅(r) <= T^σα(t_3/r)^b <= T^σαt_3/r. (Choose for each T an r for which the quotient of the two sides is maximal up to a factor 2.) Let R = max(1,h_1/4). Then 4R <= 4h_1, 𝐅(4R)+|Q_R| <= T^σαt_3/h_1, and Lemma 6.1 gives
(7.2) αt_3h_1^{(s-5)/2} >= cT^{-σ}.
*h_1 = T^{7ε_1-1}t².* Otherwise t² <= T, t_3^{s+2} = t^{s+1}T <= T^{(s+3)/2}, so t_3 <= T^{(s+3)/(2(s+2))} <= T^{9/16}, while (7.2) and α <= Ct_3²/T² give t_3³ >= cT^{2-σ}; this is false.
*End.* Insert α = at_3²/T and t² = (t_3^{s+2}/T)^{2/(s+1)} in (7.2): at_3³T^{-1}(t²/T)^{(s-5)/2} >= T^{-σ}, that is
 at_3^A >= T^{B-σ}, A = 3+(s+2)(s-5)/(s+1) = (s²-7)/(s+1), B = 1+(s-5)/2+(s-5)/(s+1) = (s²-13)/(2(s+1)).
So M = at_3^{s+2}/T >= a^{1-(s+2)/A}T^{(s+2)B/A-1-σ}. Here 1-(s+2)/A = -(3s+9)/(s²-7) < 0 and a <= C/T, so M >= T^{G-σ} with
 G = (3s+9)/(s²-7)+(s+2)(s²-13)/(2(s²-7))-1 = (s³-7s+6)/(2(s²-7)) = s/2+3/(s²-7).
For small σ this contradicts M <= C_*T^g.

**7.3. Regime F.** Put ϖ = λa, so M = ϖt_2^{s+1}, t <= t_2 <= T^{-ε_*}λT. By [R4b, Theorem C] in case (B), and by (7.1) in case (A), there is a subspace L_2, dim L_2 <= s, such that every x ∈ E with |x| <= T^{σ}t_2 has a distance <= w_2 := T^{ε_5}t_2²/(λT) from a translate of L_2; here ε_5 is small compared with ε_* (and σ small compared with ε_5). Put h_2 = T^{2ε_5}t_2²/(λT). Then h_2 <= T^{-ε_*/2}t_2, and the scales r ∈ [max(1,h_2),t_2] are ε-flat over L_2 for a small ε > 0. We take 2ε_5 >= 7ε_1; so T^{7ε_1-1}t² <= h_2. By [H2, 8.4(a)] 𝔇^e(t_2) <= Cϖt_2. By Lemma 5.2 (t_* = t_2, flatness over L_1)
 𝐅(t_2) <= T^σϖt_2, |Q_{R'}| <= T^σϖt_2+C(log T)sup_{R'<=r<=t_2}θ(0,4r) (1 <= R' <= t_2).
By Proposition 5.1 with n = s (an integer) and b = ε_6 small, 𝐅(r) <= T^σϖt_2 for r ∈ [max(1,h_2),t_2].
*h_2 >= 1.* Otherwise Lemma 6.1 with R = 1 gives ϖt_2 >= cT^{-σ}; as ϖ <= a <= C/T, t_2 >= T^{1-σ}, while h_2 < 1 gives t_2² <= λT <= T, a contradiction.
So h_1 <= h_2. By Proposition 5.1 with n = s+1 on [h_1,h_2] (flatness over L_1), 𝐅(r) <= T^σϖt_2h_2/r for r ∈ [h_1,h_2]. With R = max(1,h_1/4) we get 𝐅(4R)+|Q_R| <= T^σϖt_2h_2/h_1, and Lemma 6.1 gives
(7.3) ϖt_2h_2h_1^{(s-5)/2} >= cT^{-σ}, that is at_2³h_1^{(s-5)/2} >= cT^{1-σ}, because ϖt_2h_2 = T^{2ε_5}at_2³/T.
As t^{s+1} = λt_2^{s+1}, we have t² = λ^{2/(s+1)}t_2². Write a = T^{-1-x}, λ = T^{-ℓ}, t_2 = T^τ; x >= -σ, 0 <= ℓ <= 1-τ.
*h_1 = T^{7ε_1-1}t².* Otherwise t² <= T, that is 2τ-2ℓ/(s+1) <= 1; (7.3) gives 3τ >= 2-σ, so ℓ >= (s+1)(2τ-1)/2 >= (s+1)/6-σ > 1/3+σ >= 1-τ, a contradiction.
*End.* (7.3) reads -1-x+3τ+((s-5)/2)(2τ-2ℓ/(s+1)-1) >= 1-σ, that is
 (s-2)τ >= (s-1)/2+x+ℓ(s-5)/(s+1)-σ.
So log M/log T = (s+1)τ-ℓ-1-x >= s/2+3/(2(s-2))+3x/(s-2)-3ℓ/(s-2)-σ. Moreover ℓ <= 1-τ and the last inequality give ℓ{(s-2)+(s-5)/(s+1)} <= (s-3)/2+σ, that is ℓ <= (s-3)(s+1)/(2(s²-7))+σ. Hence
 log M/log T >= s/2+(3/(2(s-2))){1-(s-3)(s+1)/(s²-7)}-σ = s/2+(3/(2(s-2)))(2s-4)/(s²-7)-σ = s/2+3/(s²-7)-σ.
This contradicts M <= C_*T^g for small σ. So there is no sequence T → ∞ with μ(B(0,T)) <= C_*T^g, and Theorem H6 is proved. ∎

## 8. Remarks

1. *Where the dimension d is used.* No positivity condition on (d,s) is used in ℝ^d, except [V, Theorem 1.3(a)] (field |x|^{-4}x), which holds for all d. The forms with the exponents s-1 (one centre) and s-κ_R, s (averaged) are used only for the limit measures λ (Section 4) and ν (Section 5), which live on ℝ^n, n <= s+1. Theorem H5 says that no energy is lost in the limit.
2. *The count in regime D.* The cluster is flat over the (s+1)-plane L_1 on all scales >= t²/T, where t = (M/a)^{1/(s+1)} is the radius of the first level; this is much less than t_3²/T. Therefore the rate 1 on the flat scales is enough, and no small gain in codimension one is needed in the end (b < 1 is used only for convenience). For s = 3 the same count needs only the exclusion of growth rates >= 7/9 in ℝ⁴ (note `targets/riesz-growth-codim-one/NOTE_H_to_S3.md`).
3. *Non-integer s > 5.* Sections 3–6 hold for all s > 5. For non-integer s Proposition 5.1 gives only b > 1-β, because the limit measure may contain pieces of planes of dimension ⌊s⌋; under (C) they are excluded by [H3, Theorem H4]. This is the subject of the next report.

## 9. Steps an auditor should attack

1. Section 3: that C, β in (3.4) do not depend on the constants of ν; Step 0 (centre p' off ℝ^n); Step 3 (limit ε → 0 for a measure that is not nice).
2. Section 4: (4.2), the choice of ζ against c_0 and C_0; (T2), (T3) (covering inequality); the bound of the field of the points outside B(x_j,R'r_j), where ν_j is not bounded by λ_j; the uniform smallness of the energy at small distances in the limit.
3. Section 5: (5.5) and the use of (e2) with the constant vectors Q_j^ρ; that Λ_0, ζ, C_1 in (5.6) do not depend on ρ; ν ≠ 0. Lemma 5.2: the dichotomy, and that the variation of the field is controlled if E(R) > R𝔪𝔇^e(R).
4. Lemma 6.2: the recursion for P(r) without the assumption t < T^{1-ε_0}.
5. Section 7: flatness over L_1 on [h_1,t_3]; the elementary computations of the exponents.
