Curated by Paata Ivanisvili

# N055: growth for all large radii for s > 3 under the condition (C); in particular 4 < s <= 5 in every dimension (constructor H, third report)

30 December 2026. It continues `constructor_H2.md` in this folder ([H2]). [G], [G2] = `targets/riesz-growth-all-radii/constructor_G.md`, `constructor_G2.md`; [R2] = `targets/riesz-growth-integers/constructor_R2.md`; [Ref] = `targets/reflectionless-square-function/constructor_A.md`.

**Status: complete; every step was checked while it was written, and the whole text was re-read once by the author. Not audited.**

## 1. Claims

(C) s <= 5, or s >= d-3, or d <= 15.

**Theorem H3.** Let 3 < s < d-1 and let (C) hold. Let μ ≠ 0 be a nice reflectionless measure for the s-Riesz transform in ℝ^d.
(a) If s is not an integer, then lim_{R→∞}R^{-g}μ(B(0,R)) = ∞ for every g < (2s-1)/3.
(b) If s >= 5 is an integer, then lim_{R→∞}R^{-g}μ(B(0,R)) = ∞ for every g < 2(s-1)/3.
Here (2s-1)/3-s/2 = (s-2)/6 > 0 and 2(s-1)/3-s/2 = (s-4)/6 > 0. With [H2] for s = 4: the answer to Question 10.4 is YES for all s in (3,d-1) with (C), in particular for 3 < s <= 5 in every dimension.

(C) is the condition under which the form with one fixed centre is positive ([R2, Lemma 2.1]). So the stronger condition (P) (s <= 3, or s >= d-3, or d <= 11) is not needed for s > 3.

**Theorem H4 (no planes).** Let (C) hold, let s > 3 be not an integer and m = ⌊s⌋. There are δ_1, ω_0 > 0 such that no nice reflectionless measure in ℝ^d is (δ_1,ω_0)-planar at any point and scale (definition in Section 5; roughly: close to a constant multiple of the m-dimensional Hausdorff measure on an m-plane).
*Corollary.* Under the same hypotheses, nice reflectionless measures μ_j (with constants of niceness that may depend on j) with sup_jsup_{R>=1}R^{-m}μ_j(B(0,R)) < ∞ cannot converge weakly to cH^m on an m-plane, c > 0. (Corollary 5.2 and Theorem H4, applied near a point of the plane.)
This is an ε-regularity statement: a nice measure that is close to an m-plane, m < s, at one scale would remain close to m-planes at a sequence of scales tending to 0, and then its density at these scales would tend to infinity.

## 2. Claim ledger

| No. | Statement | Status |
|---|---|---|
| H3.1 | both forms under (C); mean estimate, centre estimate, small gain (Section 3) | [proof written], uses [H2], [R2, 2.1, 2.2], [Ref, Sections 3–5] |
| H3.2 | weak limits (Section 4) | [proof written] |
| H3.3 | planar measures, small masses off the plane (Section 5) | [proof written] |
| H3.4 | the heights improve at uniform scales (Section 6) | [proof written] |
| H3.5 | measures on the plane: most scales are uniform (Section 7) | [proof written], uses [H2, 6.1] |
| H3.6 | Theorem H4 (Section 8) | [proof written] |
| H3.7 | bootstrap across the exponent m (Section 9) | [proof written], uses [H2, 6.1], [Ref, Section 5], [G, 7.1] |
| H3.8 | Theorem H3(a) (Section 10) | [proof written] |
| H3.9 | Theorem H3(b) (Section 11) | [proof written], uses [H2, Section 8], [G2, 13–15] |

## 3. The two forms under (C)

s > 3, d > s+1, (C). Notation and conventions are those of [H2, Sections 3 and 4] (μ, θ, T, M, a, t, q, F, χ_{p,R}, 𝔇_T(p,r), 𝔣, 𝔣_p, 𝔇^e_p, V, Q_{p,R}); k = ⌈s⌉.

**Lemma 3.1.** *There is e_0 = e_0(d,s) ∈ (0,1/4) such that for κ_R = 2-2e, 0 < e <= e_0, the multipliers β_l of [Ref, Theorem 4] for the two exponents s-κ_R and s satisfy β_l(ξ) >= c_l min(ξ²,|ξ|^{-d}), c_l = c_l(d,s,e) > 0, for all l >= 0.* (This is [Ref, (3.6)]; there it is proved under (P).)
*Proof.* Let ξ > 0, η = ξ/2, A_η(u) = Im log Γ(u+iη), T(u) = arg(u+iη) ∈ (0,π). By [Ref, 3.3], β_l is a positive multiple of ξ|k_l(ξ)|sin θ_l, where
 θ_l = A_η(a_l+M)+A_η(a_l+N)-A_η(a_l)-A_η(a_l+M+N), a_l = (l-e)/2, M = (s-1)/2+e, N = (d+1-s)/2,
and θ_l > 0. For e = 0 the number θ_l is the number S_l of [R2, Lemma 2.1], and 0 < S_l < π for all l >= 0, ξ > 0 under (C). We show θ_l < π for small e.
*Large l.* θ_l = ∫_{a_l}^{a_l+N}[A_η'(u)-A_η'(u+M)]du and |A_η''(u)| <= Σ_n((u+n)²+η²)^{-1} <= C/u for u >= 1/4. So θ_l <= CMN/a_l <= π/2 for l >= l_1(d), all η, all e <= 1/4. *Large η.* θ_l = MN/η+O(η^{-2}) uniformly in l <= l_1, e <= 1/4 (Stirling), so θ_l <= π/2 for η >= η_1. *1 <= l <= l_1, small η.* a_l >= 3/8, so θ_l = O(η). *l = 0, small η.* As in [Ref, (3.5)], π-θ_0 = [π-T(-e/2)-T(1-e/2)]+E_0 with |E_0| <= C_1η for η <= 1 (differences of A_η at points of a compact subset of (0,∞)), and the bracket is arctan(2η/e)-arctan(η/(1-e/2)) >= arctan(2η/e)-2η. If e and η_0 are small, arctan(2η/e) >= 2(C_1+2)η for 0 < η <= η_0. So π-θ_0 >= (C_1+2)η there. *l <= l_1, η in a compact subset of (0,∞).* θ_l → S_l uniformly for e → 0 (T(-e/2) → π/2), and max S_l < π. So 0 < θ_l < π for all l, ξ if e is small.
*Lower bounds.* As in [Ref, 3.4]: for ξ → ∞, ξ|k_l|sin θ_l ~ cξ^{s-d-1}; for ξ → 0, |k_l| >= c and sin θ_l >= cη (for l >= 1 by θ_l >= cη, for l = 0 by π-θ_0 >= cη and θ_0 → π). In between use continuity. ∎

**Choice of κ_R.** Fix e ∈ (0,e_0] such that σ_0 := s-κ_R/2 = s-1+e is not an integer and, if s is not an integer, σ_0 < ⌊s⌋. e depends only on d and s. For a finite measure ν put h(ν) = ∬_0^∞θ_ν(x,r)²r^{κ_R}(dr/r)dν(x), h(p,R) = h(χ_{p,R}μ).

**3.2. Mean estimate.** *[H2, 3.2, 3.3, 3.4] hold with r^{κ_R} in place of r^{s-3} and K_{s-κ_R} in place of K_3.* In particular, for |p| <= T/2^{13}, 0 < R <= T^{1-ε'}, T >= T_0(ε'),
(3.1) h(p,R) <= C𝔇^e_p(R)³R^{s+κ_R}, ∫_{B(p,3R)}ĝ_R²dμ <= C𝔇^e_p(R)³R^s, ∫_{B(p,3R)}ĝ_Rdμ <= C𝔇^e_p(R)²R^s,
 ĝ_R(x) = R^{-1}∫_0^{2R}θ(x,τ)dτ+R^{-κ_R}∫_0^{8R}r^{κ_R}θ(x,r)dr/r.
*Changes in the proofs.* In [H2, 3.2] use Lemma 3.1 instead of (P); the exponents are s-κ_R > 1 and s, and σ = σ_0 is not an integer. W = K_{s-κ_R}∗ν is Hölder continuous with every exponent γ' < min(1,κ_R), and |W| <= CR^{κ_R}ĝ_R, e_R <= ĝ_R. The error in the limit ε → 0 is ε^{-κ_R}∫Φ_b(r)ω(r/ε)dr/r with Φ_b(r) <= C_νmin(r^{2κ_R},r^{-2(s-κ_R)}), ω(u) = min(u,u^{-a'}), κ_R < a' < 2κ_R; it tends to 0. (3.6) of [H2] becomes
 ∫_{B(p,3R)}ĝ_R²dμ <= C_eη^{2e}R^{-κ_R}h(p,8R)+C_η𝔇_T(p,R)²μ(B(p,3R)),
because (∫_0^{ηR}θdτ)² <= ∫_0^{ηR}τ^{κ_R}θ²dτ/τ·(ηR)^{2e}/(2e). Here κ_R < 2 is used. The rest is unchanged.

**3.3. Centre estimate, small gain, thinness.** *[H2, Lemma 4.1, Proposition 4.2, Theorem 4.3 and Section 5] hold under (C) for all s > 3, with constants (and β > 0) that depend on d, s, C_𝔣, ε'.* For s <= 5 the proof of [H2, 4.1] applies as it stands (λ = (s-1)/2 <= 2 and h <= 2 is all that is used). In general use [R2, Lemma 2.2]: for finite ν with compact support in ℝ^d∖{p} and finite energy
(3.2) ∫_0^∞(rθ_ν(p,r))²dr/r <= C(d,s)∬K(x-y)·(X_p(x)-X_p(y))dν(x)dν(y), X_p(x) = |x-p|^{1-s}(x-p).
If θ_ν is bounded, the double integral converges absolutely for every p (the pairs with |x-y| <= |x-p|/2 contribute <= C∫|x-p|^{2-s}dν, the others <= C∫|x-p|^{-s}∫_{|y-p|<=|x-p|}|y-p|^{2-s}dν(y)dν(x), up to symmetry), so (3.2) holds for all p, and for ν = χ_{p,R}μ the right side is 2C∫V·X_pdν (cut X_p off near p). Then the proof of [H2, 4.2] works with r_0 = 0, N = |x-p|, Y = X_p. The proofs of 4.2, 4.3 and of Section 5 use s > 2 and (3.1), and nothing else. (In 5.3 for integers s the subspace L has dimension <= s+1.)

**3.4. Global form.** Let 𝓡 be the set of all nice reflectionless measures μ ≠ 0 on ℝ^d (with any constant of niceness). For μ ∈ 𝓡 let 𝔇_p(r) = Σ_{j>=0}2^{-j}θ(p,2^jr) < ∞. *There are β = β(d,s) > 0 and C = C(d,s) such that for all μ ∈ 𝓡, p ∈ ℝ^d, 0 < r <= R*
(3.3) θ(p,r) <= C𝔇_p(R)(R/r)^{1-β}, ∫_{|x-p|<r}|x-p|^{1-s}dμ(x) <= C𝔇_p(R)R(r/R)^β, h(χ_{p,R}μ) <= C𝔇_p(R)³R^{s+κ_R}.
*Proof.* We may assume θ <= 1 and 0 ∈ supp μ. Apply (4.6) of [H2] and (3.1) with the basic example, ε' = 1/2, and let T → ∞: 𝔣_p(R) = Ca max(|p|,R) <= C max(|p|,R)/T → 0 and (R/T)θ(0,T/2) → 0. ∎
𝓡 is invariant under translations, dilations and multiplication by positive constants. For μ ∈ 𝓡 and n_0 > 0 there is Q ∈ ℝ^d with ([G, (5.4)], [R2, (3.1)])
(3.4) ½∬_{B(0,n_0)²}K(x-y)·(X(x)-X(y))dμdμ = -∫(Q+F)·X dμ, F(x) = ∫_{|y|>=n_0}[K(x-y)-K(-y)]dμ(y), for all X ∈ Lip_0(B(0,n_0/2);ℝ^d).

## 4. Weak limits

**Lemma 4.1.** *Let μ_j ∈ 𝓡 and θ_j(x,r) = r^{-s}μ_j(B(x,r)). Suppose that there are a″ > 0, C_1 with limsup_jθ_j(0,R) <= C_1R^{-a″} for every R >= 1, and*
(4.1) lim_{n_0→∞}limsup_j∫_{|y|>=n_0}|y|^{-s-1}dμ_j(y) = 0.
*Then a subsequence converges weakly to a measure ν on ℝ^d. With C = C(d,s,C_1,a″):*
(4.2) ν(B(p,r)) <= Cρ^{-a″}(ρ/r)^{1-β}r^s for |p| <= ρ, 0 < r <= ρ, ρ >= 1; h(χ_ρν) <= Cρ^{s+κ_R-3a″} for ρ >= 1;
(4.3) ½∬K(x-y)·(X(x)-X(y))dν(x)dν(y) = 0 for all X ∈ Lip_0(ℝ^d;ℝ^d).
*Moreover, if ν ≠ 0, the vectors Q = Q_j(n_0) of (3.4) for μ_j satisfy limsup_j|Q_j(n_0)| → 0 for n_0 → ∞.*
*Proof.* For fixed ρ >= 1 and n_0 >= 2ρ, 𝔇_0^{(j)}(ρ) <= Σ_{2^iρ<=n_0}2^{-i}θ_j(0,2^iρ)+Cρ{n_0^{-s-1}μ_j(B(0,n_0))+∫_{|y|>=n_0}|y|^{-s-1}dμ_j}. Let j → ∞, then n_0 → ∞: limsup_j𝔇_0^{(j)}(ρ) <= Cρ^{-a″}. As 𝔇_p(ρ) <= C𝔇_0(ρ) for |p| <= ρ, (3.3) gives the bounds (4.2) for μ_j in the limit, hence for ν (h is lower semicontinuous, since h(ω) = (2s-κ_R)^{-1}∭max(|x-y|,|x-z|)^{-2s+κ_R}dω³).
Let ν ≠ 0 and X ∈ Lip_0, supp X ⊂ B(0,ρ_1). Take n_0 >= 4ρ_1 outside a countable set (so that ν(∂B(0,n_0)) = 0). In (3.4) for μ_j, |F_j(x)| <= C|x|ϵ_j(n_0), ϵ_j(n_0) = ∫_{|y|>=n_0}|y|^{-s-1}dμ_j. By (3.3), ∫_{|x-y|<τ}|x-y|^{1-s}dμ_j(y) <= Cτ^β for |x| <= ρ_1, τ <= 1, and ∫_{1<=|x-y|,|y|<n_0}|x-y|^{-s}dμ_j(y) <= C uniformly in j, n_0 (for large j). So the left sides are bounded, and with X = fe, ∫f dν > 0, we see that the Q_j(n_0) are bounded. For j → ∞ the left side of (3.4) tends to ½∬_{B(0,n_0)²}K·(X(x)-X(y))dνdν, and then, for n_0 → ∞, to the left side of (4.3), which converges absolutely by (4.2). If Q is a limit point of Q_j(n_0) (first j → ∞, then n_0 → ∞), we get (4.3) with the right side -Q·∫X dν. Take X = f_Re, |e| = 1, f_R = 1 on B(0,R), f_R = 0 off B(0,2R), Lipschitz constant 1/R: the left side is <= CR^{-a″}ν(B(0,2R)), and there are arbitrarily large R with 0 < ν(B(0,2R)) <= 2^{s+1}ν(B(0,R)). So Q = 0. ∎

## 5. Planar measures

In Sections 5–9 s is not an integer, m = ⌊s⌋ >= 3, k = m+1. Put γ = s-m ∈ (0,1), α_1 = γ/4, α_2 = γ/2, α_4 = γ/8. ω_m is the volume of the unit ball of ℝ^m. For an m-dimensional subspace P of ℝ^d let H_P be the m-dimensional Hausdorff measure on P; x_⊥ is the component of x orthogonal to P and x_P the one in P. For m < s < m+1 the field of H_P is
(5.1) ∫K(x-y)dH_P(y) = c_s|x_⊥|^{-γ-1}x_⊥ (x ∉ P), c_s > 0; and p.v.∫K(x-y)dH_P(y) = 0 for x ∈ P.
Two measures λ, λ' on ℝ^d are called *δ-close* (0 < δ < 1) if |∫f dλ-∫f dλ'| <= δ for all f with supp f ⊂ B(0,1/δ), |f| <= 1, |f(x)-f(y)| <= |x-y|. If λ_j → λ weakly, then λ_j is δ-close to λ for large j, for every δ (these f form a compact set in the sup norm).

**Definition.** Let A >= 1, δ, ω ∈ (0,1). A measure μ ∈ 𝓡 with 0 ∈ supp μ is *(δ,ω)-planar along P* if
(a) μ is δ-close to H_P;
(b) |x_⊥| <= ω2^{i(1+α_2)} for all x ∈ supp μ with |x| <= 2^i, i = 0, 1, 2, …;
(c) there is I ∈ ℕ with 2^{Iα_2} >= 1/ω such that μ(B(0,2^i)) <= A2^{i(m+α_4)} for 0 <= i <= I, and ∫_{|y|>=2^I}|y|^{-s-1}dμ(y) <= ω².
For x ∈ supp μ and r, c > 0 let μ^{x,r,c}(F) = c^{-1}r^{-m}μ(x+rF); it belongs to 𝓡. The pair (x,r) is (δ,ω)-planar for μ if μ^{x,r,c} is (δ,ω)-planar along P for some c and P. (For i >= I the condition (b) is empty. The second half of (c) admits heavy masses very far away; this is needed for the application in Section 9.)
The constant A will be fixed in 8.1; it depends only on m and γ, and A >= 2^{m+1}(ω_m+1). Constants C, c in Sections 5–8 depend on d, s, A and on parameters that are named.

*Simple consequences.* By (c), for n_0 >= 1
(5.2) θ(0,2^i) <= A2^{-i(γ-α_4)} (0 <= i <= I), ∫_{|y|>=n_0}|y|^{-s-1}dμ <= Cn_0^{-1-γ+α_4}+ω².
If δ <= δ_*(m), then (a) gives
(5.3) c_m <= μ(B(0,1/2)), μ(B(0,3)) <= C_m, with c_m, C_m > 0 depending only on m.
So a sequence μ_j ∈ 𝓡 of (δ_j,ω_j)-planar measures with δ_j <= δ_*, ω_j → 0 satisfies the hypotheses of Lemma 4.1 with a″ = γ-α_4, and its weak limits are not 0.

**Lemma 5.1 (no small masses off the plane).** *Let μ_j ∈ 𝓡 satisfy the hypotheses of Lemma 4.1 and μ_j → cH_P weakly, c > 0. Then for every R > 0: sup{|x_⊥| : x ∈ supp μ_j, |x| <= R} → 0.*
*Proof.* Let c = 1. Otherwise (subsequence) there are y_j ∈ supp μ_j with y_j → y, |y_⊥| = 4ϱ > 0. Put 𝐞 = y_⊥/|y_⊥|. As B(y,2ϱ) has a positive distance from P, m_j^0 := μ_j(B(y,2ϱ)) → 0. Take n_0 > 4(|y|+1) large, and let for x ∈ B(y,ϱ)
 G_j(x) = Q_j(n_0)+F_j(x)+∫_{B(0,n_0)∖B(y,2ϱ)}K(x-z)dμ_j(z)
with Q_j, F_j of (3.4) for μ_j. By Lemma 4.1 and (5.1), lim_{n_0→∞}limsup_jsup_{B(y,ϱ)}|G_j(x)-c_s|x_⊥|^{-γ-1}x_⊥| = 0 (for fixed n_0 the integrals converge uniformly, up to countably many n_0; |F_j| <= C|x|∫_{|z|>=n_0}|z|^{-s-1}dμ_j; ∫_{|z|>=n_0}|z|^{-s}dH_P → 0). So for a suitable n_0 and large j, 𝐞·G_j >= E_0 > 0 on B(y,ϱ), E_0 independent of j.
Let ϱ_i = ϱ(½+2^{-i-1}), i >= 0, M_i = μ_j(B(y,ϱ_i)) (so M_0 <= m_j^0), f_i = 1 on B(y,ϱ_{i+1}), f_i = 0 off B(y,(ϱ_i+ϱ_{i+1})/2), with Lipschitz constant 2^{i+4}/ϱ. (3.4) with X = f_i𝐞 gives, since the pairs with one point outside B(y,2ϱ) contribute ∫f_i𝐞·∫_{B(0,n_0)∖B(y,2ϱ)}K(x-z)dμ_j(z)dμ_j(x),
 E_0M_{i+1} <= ∬_{B(y,2ϱ)²}|x-z|^{-s}|f_i(x)-f_i(z)|dμ_jdμ_j <= 2∫_{|x-y|<(ϱ_i+ϱ_{i+1})/2}∫_{B(y,2ϱ)}|x-z|^{-s}min(1,2^{i+4}|x-z|/ϱ)dμ_j(z)dμ_j(x).
For the points z ∈ B(y,ϱ_i) the inner integral is <= C2^i∫_{B(y,ϱ_i)}|x-z|^{1-s}dμ_j(z) <= C2^iM_i^{β'}, β' = β/(s-1+β), because μ_j(B(x,τ)) <= C min(M_i,τ^{s-1+β}) for the part in B(y,ϱ_i) (C may depend on y, ϱ; (3.3)). The z ∈ B(y,ϱ_{l-1})∖B(y,ϱ_l), 1 <= l <= i, and z ∈ B(y,2ϱ)∖B(y,ϱ_0) have |x-z| >= c2^{-l}ϱ (l = 0 in the last case) and contribute <= C2^{ls}M_{l-1}, M_{-1} := m_j^0. So
 M_{i+1} <= C_yM_i{2^iM_i^{β'}+Σ_{l=0}^i2^{ls}M_{l-1}}.
Let Λ = 1/β'+s. If M_l <= m_j^02^{-Λl} for l <= i, the brace is <= C((m_j^0)^{β'}+m_j^0), so M_{i+1} <= 2^{-Λ}M_i for large j. By induction M_i → 0 for i → ∞, that is, μ_j(B(y,ϱ/2)) = 0, against y_j ∈ supp μ_j, y_j → y. ∎

**Corollary 5.2.** *Let δ_1, ω_0 ∈ (0,1), A_0 >= 1. There are δ_2 ∈ (0,1) and I_0 ∈ ℕ (depending on d, s, A, δ_1, ω_0, A_0) with the following property. Let μ ∈ 𝓡, 0 ∈ supp μ, and suppose that μ is δ_2-close to H_P, and that for some I' >= I_0: μ(B(0,2^i)) <= A_02^{i(m+α_4/2)} for 0 <= i <= I', and ∫_{|y|>=2^{I'}}|y|^{-s-1}dμ <= δ_2. Then μ is (δ_1,ω_0)-planar along P.*
*Proof.* Otherwise there are μ_j with these properties for δ_2 = 1/j, I_0 = j, not (δ_1,ω_0)-planar; rotate so that P is fixed. They satisfy the hypotheses of Lemma 4.1 (a″ = γ-α_4/2), and μ_j → H_P. (a) holds for j > 1/δ_1. (c): if 2^i <= j/2, closeness gives μ_j(B(0,2^i)) <= ω_m(2^i+1)^m+1 <= A2^{im}; if 2^i > j/2 and i <= I', A_02^{i(m+α_4/2)} <= A2^{i(m+α_4)} for large j. Fix I with 2^{Iα_2} >= 1/ω_0 and C A_02^{-I(1+γ-α_4/2)} <= ω_0²/2; then for large j ∫_{|y|>=2^I}|y|^{-s-1}dμ_j <= ω_0²/2+1/j <= ω_0². (b) is trivial if 2^{iα_2} >= 1/ω_0; for the finitely many other i it holds for large j by Lemma 5.1. So μ_j is (δ_1,ω_0)-planar for large j, a contradiction. ∎

## 6. The heights improve at uniform scales

**Lemma 6.1.** *There are δ_0 ∈ (0,δ_*] and ω_1 ∈ (0,1), depending on d, s, A, such that the following holds. Let μ ∈ 𝓡 be (δ_0,ω)-planar along P with 0 < ω <= ω_1. Then there is an m-dimensional subspace P' such that, with ⊥' for P',*
(6.1) |x_{⊥'}| <= ½·2^{-α_1}ω2^{i(1+α_2)} for all x ∈ supp μ with |x| <= 2^{i-1}, i = 0, 1, 2, …,
*and the distance of P' and P (as projections) is <= Cω.* In other words, μ^{0,1/2,c} satisfies (b) along P' with 2^{-α_1}ω in place of ω.

*Proof.* Otherwise there are μ_n ∈ 𝓡, (1/n,ω_n)-planar along the same P (after rotations), ω_n <= 1/n, for which no P' with distance <= C_7ω_n from P works; C_7 is chosen in Step 5. By (a), (5.2) and Section 4: μ_n → H_P weakly, the hypotheses of Lemma 4.1 hold, and Q_n(n_0) → 0 in the sense stated there. Let u_n(x) = x_⊥/ω_n ∈ P^⊥; on supp μ_n, |u_n(x)| <= 2^{i(1+α_2)} for |x| <= 2^i. In the proof C may depend on the radius R and on n_0 when this is indicated.

*Step 1 (energy). For every R = 2^i >= 4: ∬_{B(0,R)²}|u_n(x)-u_n(y)|²|x-y|^{-s-1}dμ_ndμ_n <= C_R, and |Q_n(8R)_⊥| <= C_Rω_n for large n.* Let ψ = 1 on B(0,R), ψ = 0 off B(0,2R), Lipschitz constant 1/R. Use (3.4) with n_0 = 8R, X = ψ²x_⊥. From (a-b)·(p²a-q²b) = |pa-qb|²-(p-q)²a·b with a = x_⊥, b = y_⊥, p = ψ(x), q = ψ(y):
 ½∬_{B(0,8R)²}|x-y|^{-s-1}|ψ(x)x_⊥-ψ(y)y_⊥|² = ½∬_{B(0,8R)²}|x-y|^{-s-1}(ψ(x)-ψ(y))²x_⊥·y_⊥-∫(Q_n+F_n)_⊥·x_⊥ψ²dμ_n.
Call the left side ½𝓔². The first term on the right is <= C_Rω_n²∬_{B(0,8R)²}|x-y|^{1-s}dμ_ndμ_n <= C_Rω_n² by (3.3). For |x| <= 2R
 F_n(x)_⊥ = ∫_{|z|>=8R}{x_⊥|x-z|^{-s-1}-z_⊥(|x-z|^{-s-1}-|z|^{-s-1})}dμ_n(z), |F_n(x)_⊥| <= C∫_{|z|>=8R}(|x_⊥||z|^{-s-1}+|z_⊥||x||z|^{-s-2})dμ_n <= C_Rω_n:
the shells |z| ~ 2^i, i <= I_n, contribute <= C_Rω_nΣ_i2^{i(-s-1+m+α_4)}(1+2^{iα_2}), and -1-γ+α_4+α_2 < 0; the points |z| >= 2^{I_n} contribute <= C_Rω_n² by (c). For the field Q_n test with X = f𝐞, 𝐞 ⊥ P, f = 1 on B(0,1), f = 0 off B(0,2), Lipschitz constant 1: by (5.3) and the Cauchy–Schwarz inequality
 c_m|Q_n·𝐞| <= C_Rω_n+½∬_{B(0,8R)²}|f(x)-f(y)||x_⊥-y_⊥||x-y|^{-s-1}dμ_ndμ_n <= C_R(ω_n+𝓔),
because x_⊥-y_⊥ = ψ(x)x_⊥-ψ(y)y_⊥ if x, y ∈ B(0,R), and otherwise f(x) ≠ f(y) only if |x-y| >= R/2. So 𝓔² <= C_Rω_n²+C_R(ω_n+𝓔)ω_n, hence 𝓔 <= C_Rω_n and |Q_n(8R)_⊥| <= C_Rω_n.

*Step 2 (limit).* Passing to a subsequence, u_nμ_n → u_∞H_P weakly, |u_∞(x)| <= C(1+|x|)^{1+α_2} on P. By Step 1 and lower semicontinuity (first for the pairs |x-y| >= τ, then τ → 0) u_∞ has finite energy ∬_{(P∩B(0,R))²}|u_∞(x)-u_∞(y)|²|x-y|^{-s-1} <= C_R. *Strong convergence:*
(6.2) for every η > 0 and R: μ_n({x ∈ B(0,R): |u_n(x)-ũ(x_P)| > η}) → 0, if ũ is continuous on P and u_∞ = ũ almost everywhere.
Let η_τ(v) = max(0,1-|v|/τ), and let ū_n^τ(x) be the mean of u_n with the weight η_τ(x-·)μ_n. For x ∈ supp μ_n∩B(0,R) and n >= n(τ,R) the mass of the weight is >= cτ^m (Lemma 5.1 and μ_n → H_P). So ∫_{B(0,R)}|u_n-ū_n^τ|²dμ_n <= Cτ^{-m}∬_{|x-y|<τ}|u_n(x)-u_n(y)|²dμ_ndμ_n <= C_Rτ^{s+1-m}. For fixed τ, ū_n^τ → ū_∞^τ uniformly on bounded sets (near P), and ū_∞^τ → ũ locally uniformly for τ → 0. This gives (6.2).

*Step 3 (equation, Liouville). u_∞(x) = Bx with a linear map B: P → P^⊥, |B| <= C.* Let φ ∈ C_c^∞(P), ∫φ = 0, 𝐞 ⊥ P, X(x) = φ(x_P)ϑ(|x_⊥|)𝐞 with a cut-off ϑ, ϑ = 1 near 0. Divide (3.4) by ω_n. The pairs |x-y| < τ contribute <= C(energy)^{1/2}(∬_{|x-y|<τ}|x-y|^{1-s})^{1/2} <= Cτ^{β/2}; in the other pairs we may pass to the limit. Q_n·𝐞/ω_n is bounded (Step 1) and ∫φdμ_n → 0. F_n·𝐞/ω_n converges by the formula in Step 1 (its tail is uniformly small; the masses beyond 2^{I_n} give O(ω_n)). So for large n_0
 ½∬_{(P∩B(0,n_0))²}(u_∞(x)-u_∞(y))·𝐞(φ(x)-φ(y))|x-y|^{-s-1}dxdy = -∫φ(x)∫_{|z|>=n_0}{u_∞(x)|x-z|^{-s-1}-u_∞(z)(|x-z|^{-s-1}-|z|^{-s-1})}·𝐞dzdx.
Let n_0 → ∞: the right side tends to 0. The left side is ∫_{P∩B(0,n_0)}u_∞·𝐞 L_{n_0}φ dx, L_{n_0}φ(x) = ∫_{|y|<n_0}(φ(x)-φ(y))|x-y|^{-s-1}dy (principal value), and L_∞φ(x) = O(|x|^{-s-2}) at infinity since ∫φ = 0; as 1+α_2+m < s+2, ∫_Pu_∞·𝐞 L_∞φ dx = 0. L_∞φ is a constant multiple of (-Δ)^{(s+1-m)/2}φ, s+1-m ∈ (1,2). So the Fourier transform of the tempered function u_∞·𝐞 vanishes on ℝ^m∖{0} (every test function supported away from 0 is |ξ|^{s+1-m}φ^ with φ in the Schwartz class, φ^ = 0 near 0; the identity extends to such φ by approximation). So u_∞·𝐞 is a polynomial, of degree <= 1+α_2 < 2: u_∞(x) = a_0+Bx, and |B|, |a_0| <= C, since |u_∞| <= 1 on B(0,1).
We show in Step 4 that a_0 = 0.

*Step 4 (uniform convergence). For every R: sup{|u_n(x)-a_0-Bx_P| : x ∈ supp μ_n, |x| <= R} → 0.* As 0 ∈ supp μ_n and u_n(0) = 0, this gives a_0 = 0.
Suppose not. Then (subsequence) there are η_2 > 0, a unit vector 𝐞_n ⊥ P and y_n ∈ supp μ_n∩B(0,R) with v_n(y_n) >= η_2, v_n(x) := 𝐞_n·(x_⊥/ω_n-a_0-Bx_P). v_n is an affine function on ℝ^d, and
(6.3) (x-z)·𝐞_n' = ω_n(v_n(x)-v_n(z)), 𝐞_n' := 𝐞_n-ω_nB^T𝐞_n.
Fix n_0 = 8R' with R' >= 2(R+2) a power of 2. On supp μ_n∩B(0,n_0), |v_n| <= C(n_0). Choose C_6 = C_6(n_0) > C(n_0) and put Ψ(x) = v_n(x)-C_6|x-y_n|², g = (Ψ-η_2/2)_+. If z ∈ supp μ_n∩B(0,n_0) and |z-y_n| >= 1, then Ψ(z) < 0. So on supp μ_n∩B(0,n_0) the function g coincides with a Lipschitz function supported in B(y_n,2), and we may use X = g𝐞_n' in (3.4). By (6.3), the left side of (3.4), divided by ω_n, is
 ½∬_{B(0,n_0)²}|x-z|^{-s-1}(Ψ(x)-Ψ(z))(g(x)-g(z))+(C_6/2)∬_{B(0,n_0)²}|x-z|^{-s-1}(|a|²-|b|²)(g(x)-g(z)), a = x-y_n, b = z-y_n.
*Second term.* (|a|²-|b|²)(g(x)-g(z)) = 2(a-b)·(g(x)a-g(z)b)-|a-b|²(g(x)+g(z)). By (3.4) for X = g(x)(x-y_n), ½∬K(x-z)·(g(x)a-g(z)b) = -∫(Q_n+F_n)·(x-y_n)g dμ_n. So the second term is >= -C_6{2|∫(Q_n+F_n)·(x-y_n)g dμ_n|+∫g(x)∫_{B(0,n_0)}|x-z|^{1-s}dμ_n(z)dμ_n(x)} >= -C(n_0)∫g dμ_n, by (3.3).
*First term.* It is >= 0. By (6.2) (with ũ = a_0+Bx) the set {v_n > η_2/8} has a μ_n-mass tending to 0 in B(0,R+4). If g(x) > 0 and v_n(z) <= η_2/8, then Ψ(z) <= η_2/8, g(z) = 0 and (Ψ(x)-Ψ(z))(g(x)-g(z)) >= (3η_2/8)g(x). For fixed τ ∈ (0,1/4), and n >= n(τ), ∫_{τ<|x-z|<1,v_n(z)<=η_2/8}|x-z|^{-s-1}dμ_n(z) >= cτ^{m-s-1} for all x ∈ supp μ_n∩B(y_n,1). So the first term is >= cη_2τ^{-(s+1-m)}∫g dμ_n.
*Right side of (3.4), divided by ω_n:* |(Q_n+F_n)·𝐞_n'|/ω_n <= C(n_0) on B(y_n,2) by Step 1 (Q_n(n_0) and F_n are bounded, 𝐞_n' = 𝐞_n+O(ω_n)). So it is <= C(n_0)∫g dμ_n.
Together cη_2τ^{-(s+1-m)}∫g dμ_n <= C(n_0)∫g dμ_n for all τ and n >= n(τ), with C(n_0) independent of τ. For small τ this gives ∫g dμ_n = 0. But g(y_n) >= η_2/2 and y_n ∈ supp μ_n, a contradiction.

*Step 5 (end).* Let P'_n = {y+ω_nBy : y ∈ P}; its distance from P is <= C_7ω_n, C_7 = C_7(|B|) (this fixes C_7). For x ∈ supp μ_n: |x_{⊥'}| <= |x_⊥-ω_nBx_P|(1+Cω_n). By Step 4 this is o(ω_n), uniformly for |x| <= R, for each R; this is (6.1) for i <= i_1, n large. For i > i_1 and |x| <= 2^{i-1}, (b) gives |x_{⊥'}| <= (1+Cω_n)(ω_n2^{(i-1)(1+α_2)}+Cω_n2^{i-1}) <= ω_n2^{i(1+α_2)}{2^{-1-α_2}+C2^{-iα_2}}(1+Cω_n), which is <= ½2^{-α_1}ω_n2^{i(1+α_2)} if i_1 is large, since α_1 < α_2. So P'_n works for large n, a contradiction. ∎

## 7. Measures on the plane: most scales are uniform

Let P = ℝ^m×{0}. Let 𝓜_A be the set of all weak limits ν of sequences μ_j ∈ 𝓡 such that μ_j is (δ_*,ω_j)-planar along P (with the constant A) and ω_j → 0. By (b), supp ν ⊂ P; we regard ν as a measure on ℝ^m. By Section 5 and Lemma 4.1, ν satisfies (4.2), (4.3) with a″ = γ-α_4, (5.3), and ν(B(0,2^i)) <= A2^{i(m+α_4)} for all i >= 0. C depends on d, s, A.

**Lemma 7.1.** *For every ε ∈ (0,ε_0(d,s)) there is C_ε = C_ε(d,s,A) such that for all ν ∈ 𝓜_A and 0 < r <= 1: ∫_{B(0,3)}(r^{-m}ν(B(y,r)))²dν(y) <= C_εr^{-ε}.*
*Proof.* This is the bootstrap [H2, Lemma 6.1] on ℝ^m instead of ℝ^4, for the exponents κ ∈ I = [-κ_R,-2γ-ε]. We check its hypotheses. For κ ∈ I, σ = s+κ/2 ∈ [σ_0,m-ε/2] ⊂ (m-1,m) is not an integer. We work in ℝ^{m+1}; the larger of the two exponents s, s+κ is s < m+1, the smaller one is >= s-κ_R > 1, and the condition in place of (P) is N = (m+2-s)/2 <= 2, which holds. So (a) of the proof applies. In (b)–(d) take η_1 = e/2: then 2-η_1+κ >= 3e/2, 1+(κ-η_1)/2 >= 3e/4, 1-(κ+η_1)/2 >= 1/2 (as κ < 0), and all the integrals are bounded (constants depend on e). In (c) take b = κ_R; it needs 0 < b < 2-κ, which holds as κ < 0; Θ is integrable because h(χ_{128}ν) <= C by (4.2), and ∫_{100}^∞θ_ν(x,t)dt/t <= C by (4.2). (L3) is (4.3). The starting point H_{-κ_R}(0+) < ∞ is (4.2). So h_κ(χ(·/8)ν) <= C_ε for κ = -2γ-ε, hence ∫_{B(0,3)}θ_ν(y,r)²dν(y) <= C_εr^κ for r <= 1. As r^{-m}ν(B(y,r)) = r^γθ_ν(y,r), the claim follows. ∎

**Heat flow.** p_t(x) = (4πt)^{-m/2}e^{-|x|²/(4t)}, ν_t = p_t∗ν on ℝ^m, t > 0 (smooth and positive, by the polynomial growth of ν).

**Lemma 7.2.** *Let ν ∈ 𝓜_A, 0 < t_0 < 1, and ε as in 7.1. Then ∫_{t_0}^1∫_{B(0,5/4)}|∇ν_t|²ν_t^{-1}dxdt <= C_ε+Cε log(1/t_0).*
*Proof.* Let ζ ∈ C_c^∞(B(0,3/2)), 0 <= ζ <= 1, ζ = 1 on B(0,5/4), and S(t) = ∫ζν_t log ν_t dx. From ∂_tν_t = Δν_t and ∇(ν_t log ν_t) = (1+log ν_t)∇ν_t,
 S'(t) = -∫ζ|∇ν_t|²ν_t^{-1}dx+∫Δζ ν_t log ν_t dx,
so the integral in question is <= S(t_0)-S(1)+C∫_{t_0}^1∫_{B(0,3/2)}|ν_t log ν_t|dxdt. *Bound for Z_2(t) := ∫_{B(0,3/2)}ν_t²dx.* Z_2(t) = ∫dν(y)∫_{B(0,3/2)}p_t(x-y)ν_t(x)dx <= ∫_{B(0,2)}ν_{2t}dν+C (the points |y| >= 2 contribute <= C, by the Gaussian factor), and ν_{2t}(y) <= CΣ_{l>=0}e^{-c4^l}t^{-m/2}ν(B(y,2^l√t)). For 2^l√t <= 1 use 7.1 and the Cauchy–Schwarz inequality, for 2^l√t > 1 the growth of ν: Z_2(t) <= C_εt^{-ε/4} for 0 < t <= 1. By Jensen's inequality for the measure ζν_tdx of mass Z(t) <= C, S(t) <= Z(t)log(Z_2(t)/Z(t)) <= C_ε+Cε log(1/t). Moreover -S(1) <= C, as v log v >= -1/e, and |v log v| <= 1+v² gives ∫_0^1∫_{B(0,3/2)}|ν_t log ν_t|dxdt <= C_ε. ∎

**Lemma 7.3 (a test for uniformity).** *For δ ∈ (0,1), A_1 >= 1 there are K >= 1, η_3 > 0 (depending on m, δ, A_1) such that: if ν is a measure on ℝ^m, y ∈ ℝ^m, r > 0, 0 < ν(B(y,r)), ν(B(y,2^lr)) <= A_12^{l(m+1)}ν(B(y,r)) for all l >= 0, and*
 ∫_{r²/K}^{Kr²}∫_{B(y,Kr)}|∇ν_t|²ν_t^{-1}dxdt <= η_3ν(B(y,r)),
*then ν^{y,r,c} is δ-close to Lebesgue measure on ℝ^m, c = ν(B(y,r))/(ω_mr^m).*
*Proof.* By translation, scaling and multiplication by constants let y = 0, r = 1, ν(B(0,1)) = 1. If the claim fails, there are ν_n that satisfy the hypotheses with K = n, η_3 = 1/n and are such that ω_mν_n is not δ-close to Lebesgue measure. A subsequence converges weakly to λ, λ(closure of B(0,1)) >= 1, and (ν_n)_t → λ_t with first derivatives, locally uniformly on ℝ^m×(0,∞), since the growth is polynomial. So ∇λ_t = 0 for all t > 0, λ is a constant multiple of Lebesgue measure, λ(B(0,1)) = lim ν_n(B(0,1)) = 1, and ω_mν_n converges weakly to Lebesgue measure, a contradiction. ∎

**Lemma 7.4 (most scales are uniform).** *Let η, δ ∈ (0,1). There are A_1 >= 1, λ_0 ∈ (0,1), depending only on m, γ, η, and N_0 = N_0(d,s,A,δ,η), such that for ν ∈ 𝓜_A and N >= N_0: Σ_{i=0}^Nν(B(0,1)∖G_i) <= ηN, where G_i is the set of all y ∈ supp ν∩B(0,1) with*
(G1) ν(closure of B(y,2^{l-i})) <= A_12^{l(m+α_4)}ν(B(y,2^{-i})) for 0 <= l <= i;
(G2) ν(B(y,2^{-i})) >= λ_02^{-im};
(G3) ν^{y,2^{-i},c} is δ-close to Lebesgue measure for c = 2^{im}ν(B(y,2^{-i}))/ω_m.
*Proof.* C_m denotes constants depending only on m; ν(B(0,3)) <= C_m by (5.3). We use the covering lemma [Ref, (5.2)]: ∫_{B(z,M'r)}dν(y)/ν(B(y,r)) <= C_mM'^m.
*(G1).* For 0 <= l <= i, ∫_{B(0,1)}ν(closure of B(y,2^{l-i}))ν(B(y,2^{-i}))^{-1}dν(y) <= ∫_{B(0,3)}∫_{|y-z|<=2^{l-i}}ν(B(y,2^{-i}))^{-1}dν(y)dν(z) <= C_m2^{lm}. By Chebyshev's inequality, (G1) fails on a set of measure <= Σ_lC_m2^{lm}/(A_12^{l(m+α_4)}) <= C_m/(α_4A_1).
*(G2).* Cover B(0,1) by C_m2^{im} balls of radius 2^{-i-1}. One that contains a point y where (G2) fails has mass <= ν(B(y,2^{-i})) < λ_02^{-im}. So (G2) fails on a set of measure <= C_mλ_0.
Choose A_1 and λ_0 so that these two bounds are <= η/8 each.
*(G3).* If (G1), (G2) hold at (y,i), then for l > i
 ν(B(y,2^{l-i})) <= A2^{(l-i+1)(m+α_4)} <= (A2^{m+1}/λ_0)2^{-iα_4}2^{l(m+α_4)}ν(B(y,2^{-i})) <= A_12^{l(m+1)}ν(B(y,2^{-i})), i >= i_1(A,λ_0),
so the growth condition of 7.3 holds with r = 2^{-i}. Let K, η_3 be the numbers of 7.3 for δ, A_1. For i >= i_1 with K2^{-i} <= 1/4, (G3) can fail in addition only if ν(B(y,2^{-i}))^{-1}∫_{4^{-i}/K}^{4^{-i}K}∫_{B(y,K2^{-i})}|∇ν_t|²ν_t^{-1}dxdt > η_3. By Chebyshev's inequality and the covering lemma the measure of this set is <= C_mK^mη_3^{-1}∫_{4^{-i}/K}^{4^{-i}K}∫_{B(0,5/4)}|∇ν_t|²ν_t^{-1}dxdt. Sum over i <= N (each t is counted <= C log(2K) times) and use 7.2 with t_0 = 4^{-N}/K: the sum is <= C(K,η_3)(C_ε+CεN). The finitely many small i (i < i_1 or K2^{-i} > 1/4) contribute <= C(K,A,λ_0). First choose ε with C(K,η_3)Cε <= η/8, then N_0. ∎

## 8. No planar measures: proof of Theorem H4

**8.1. Choice of the constants.** Let c_m be the constant in (5.3), α_1 = γ/4 and η = c_mα_1/64. Let A_1, λ_0 be the numbers of Lemma 7.4 for this η; they depend only on m, γ. Fix A = 2ω_mA_1+2^{m+1}(ω_m+1). Then let δ_0 <= δ_* and ω_1 be the numbers of Lemma 6.1 (for this A), and put δ_1 = δ_0. Let N_0 be the number of Lemma 7.4 for η and δ = δ_1/2.

**Lemma 8.1 (one block of scales).** *There are N ∈ ℕ and ω_0 ∈ (0,1), depending on d, s, such that: if 0 < ω <= ω_0 and μ ∈ 𝓡 is (δ_1,ω)-planar, then there are x ∈ supp μ, |x| <= 1, and 1 <= i <= N such that the pair (x,2^{-i}) is (δ_1,ω)-planar for μ and θ(x,2^{-i}) >= 2θ(0,1).*
*Proof.* i_2 denotes a large integer that depends only on d, s; N >= N_0 is chosen large, depending on i_2. Suppose that the claim is false for this N and every ω_0. Then there are ω_n → 0 and μ_n ∈ 𝓡, (δ_1,ω_n)-planar along P (the same P after rotations), for which there are no such x, i. Passing to a subsequence, μ_n → ν ∈ 𝓜_A.
*Choice of y and i.* By 7.4, Σ_{i=0}^Nν(B(0,1/2)∖G_i) <= ηN, and ν(B(0,1/2)) >= c_m. So there is y ∈ supp ν∩B(0,1/2) with #{0 <= i <= N: y ∉ G_i} <= ηN/c_m = α_1N/64. Hence there is i ∈ [N/2,N] with y ∈ G_i, and the number of i' < i with y ∉ G_{i'} is <= α_1i/32. Take x_n ∈ supp μ_n, x_n → y.
*Good scales.* Call i' ∈ [i_2,i] good if y ∈ G_{i'}; let c_{i'} = 2^{i'm}ν(B(y,2^{-i'}))/ω_m >= λ_0/ω_m, μ_{n,i'} = μ_n^{x_n,2^{-i'},c_{i'}}. *For every good i', every sequence of planes P^{(n)} → P, and all large n: μ_{n,i'} is δ_1-close to H_{P^{(n)}}, and it satisfies (c) for every ω' ∈ [8·2^{-α_1i'}ω_n,1).* The first claim follows from (G3) with δ = δ_1/2, since μ_{n,i'} → ν^{y,2^{-i'},c_{i'}} and H_{P^{(n)}} → H_P weakly. For (c) let I_n be the number I for μ_n and I' = I_n+i'-1.
 - 0 <= l <= i': by (G1), limsup_nμ_{n,i'}(B(0,2^l)) <= ω_mA_12^{l(m+α_4)} < A2^{l(m+α_4)}.
 - i' < l <= I': μ_n(B(x_n,2^{l-i'})) <= μ_n(B(0,2^{l-i'+1})) <= A2^{(l-i'+1)(m+α_4)}, so μ_{n,i'}(B(0,2^l)) <= (ω_m/λ_0)2^{m+1}2^{-i'α_4}A2^{l(m+α_4)} <= A2^{l(m+α_4)}, as i' >= i_2.
 - ∫_{|z|>=2^{I'}}|z|^{-s-1}dμ_{n,i'} = c_{i'}^{-1}2^{-i'(1+γ)}∫_{|w-x_n|>=2^{I_n-1}}|w-x_n|^{-s-1}dμ_n(w) <= (Cω_m/λ_0)2^{-i'(1+γ)}{ω_n²+A2^{-I_n(1+γ-α_4)}} <= C2^{-i'(1+γ)}ω_n², because 2^{-I_n} <= ω_n^{1/α_2} and (1+γ-α_4)/α_2 > 2. As 2α_1 < 1+γ and i' >= i_2, this is <= 64·2^{-2α_1i'}ω_n² <= ω'².
 - 2^{I'α_2} >= 2^{(i'-1)α_2}/ω_n >= 1/ω', since α_1 < α_2.
*Heights.* Let Ω_0 = 8ω_n, and for 0 <= i' < i let Ω_{i'+1} = 2^{-α_1}Ω_{i'} if i' is good, Ω_{i'+1} = 2Ω_{i'} otherwise. *For large n and each i' <= i there is a plane P_{i'}^{(n)}, P_{i'}^{(n)} → P, such that μ_n^{x_n,2^{-i'},1} satisfies (b) along P_{i'}^{(n)} with Ω_{i'}* ((b) does not depend on the factor c). For i' = 0: if z ∈ supp μ_n, |z-x_n| <= 2^l, then |(z-x_n)_⊥| <= ω_n2^{(l+1)(1+α_2)}+ω_n <= 8ω_n2^{l(1+α_2)}. Step from i' to i'+1: if i' is not good, keep the plane; for |x| <= 2^{l-1}, 2|x_⊥| is <= 2Ω_{i'} for l = 0 and <= 2Ω_{i'}2^{(l-1)(1+α_2)} for l >= 1. If i' is good, then Ω_{i'} >= 8·2^{-α_1i'}ω_n, so μ_{n,i'} is (δ_0,Ω_{i'})-planar along P_{i'}^{(n)}, and Ω_{i'} <= 8·2^Nω_n <= ω_1 for large n; Lemma 6.1 gives the step.
Let 𝑏 be the number of i' < i that are not good; 𝑏 <= i_2+α_1i/32. So Ω_i <= 8ω_n2^{𝑏-α_1(i-𝑏)} <= ω_n2^{3+2i_2+α_1i/16-α_1i} <= ω_n, if N (and so i >= N/2) is large.
*End.* i is good, and ω_n >= 8·2^{-α_1i}ω_n. So μ_{n,i} is (δ_1,ω_n)-planar along P_i^{(n)} for large n, that is, (x_n,2^{-i}) is a (δ_1,ω_n)-planar pair of μ_n, and |x_n| <= 1. Finally liminf_nθ_n(x_n,2^{-i}) >= 2^{is}ν(B(y,2^{-i})) >= λ_02^{iγ} by (G2), while θ_n(0,1) = μ_n(B(0,1)) <= C_m; so θ_n(x_n,2^{-i}) >= 2θ_n(0,1) for large n, if N is large. This contradicts the choice of μ_n. ∎

**Proof of Theorem H4.** Let N, ω_0 be as in Lemma 8.1, and suppose that μ ∈ 𝓡 has a (δ_1,ω_0)-planar pair (x_0,r_0). θ for μ^{x,r,c} is θ(x+r·,r·) for μ times a constant. So Lemma 8.1, applied to μ^{x_0,r_0,c}, gives a (δ_1,ω_0)-planar pair (x_1,r_1) of μ with r_1 <= r_0/2 and θ(x_1,r_1) >= 2θ(x_0,r_0). By induction there are pairs with θ(x_l,r_l) >= 2^lθ(x_0,r_0), and θ(x_0,r_0) > 0. This contradicts sup θ < ∞. ∎

## 9. The bootstrap across the exponent m; Liouville theorem for limits

Again s is not an integer, k = m+1 = ⌈s⌉, and δ_1, ω_0, A are the constants of Theorem H4.

*Setting.* Let a' ∈ (0,1), C_1 >= 1, and let μ_j ∈ 𝓡 satisfy limsup_j𝔇_0^{(j)}(ρ) <= C_1ρ^{-a'} for all ρ >= 1 (𝔇^{(j)} belongs to μ_j). Then the hypotheses of Lemma 4.1 hold with a″ = a' (∫_{|y|>=n_0}|y|^{-s-1}dμ_j <= Cn_0^{-1}𝔇_0^{(j)}(n_0)). Let μ_j → ν weakly, ν ≠ 0, and suppose that supp ν lies in a k-dimensional subspace, say ℝ^k×{0}. So
(L1) ν(B(p,r)) <= Cρ^{-a'}(ρ/r)^{1-β}r^s (|p| <= ρ, 0 < r <= ρ, ρ >= 1); (L2⁻) h_{-κ_R}(χ_ρν) <= Cρ^{s+κ_R-3a'} (ρ >= 1); (L3) = (4.3),
where h_κ(ω) = ∬_0^∞θ_ω(x,r)²r^{-κ}(dr/r)dω(x). The measures ν^ρ(F) = ρ^{a'-s}ν(ρF), ρ >= 1, are of the same kind with the same constants (they are the limits of ρ^{a'-s}μ_j(ρ·)).

**Lemma 9.1.** *For every A_0 >= 1 there are δ_3 = δ_3(d,s,A_0) ∈ (0,1) and r_3 = r_3(d,s,A_0,C_1) ∈ (0,1) such that for x ∈ supp ν∩B(0,2), 0 < r <= r_3 and c >= r^{1/2} the following two statements are not both true: (i) ν^{x,r,c} is δ_3-close to H_L for an m-dimensional subspace L of ℝ^k; (ii) ν(B(x,t)) <= A_0cr^m(t/r)^{m+α_4/2} for r <= t <= 2.*
*Proof.* Let δ_2, I_0 be the numbers of Corollary 5.2 for δ_1, ω_0 and 2^{m+1}A_0 in place of A_0, and δ_3 = δ_2/2. Suppose (i) and (ii) hold. Take x_j ∈ supp μ_j, x_j → x. For large j, μ_j^{x_j,r,c} is δ_2-close to H_L. Let I' = ⌊log_2(1/r)⌋ >= I_0. For 0 <= i <= I', limsup_jμ_j^{x_j,r,c}(B(0,2^i)) <= c^{-1}r^{-m}ν(B(x,2^{i+1}r)) <= 2^{m+1/2}A_02^{i(m+α_4/2)}. Finally ∫_{|y|>=2^{I'}}|y|^{-s-1}dμ_j^{x_j,r,c} = c^{-1}r^{1+γ}∫_{|w-x_j|>=2^{I'}r}|w-x_j|^{-s-1}dμ_j(w) <= Cc^{-1}r^{1+γ}𝔇_0^{(j)}(1) <= C(C_1)r^{1/2} <= δ_2 if r_3 is small. By 5.2, (x_j,r) is a (δ_1,ω_0)-planar pair of μ_j, against Theorem H4. ∎

**Lemma 9.2 (bootstrap).** *For every κ with -κ_R < κ < 2(k-s) there is C with h_κ(χ_ρν) <= Cρ^{s-κ-3a'} for all ρ >= 1.*
*Proof.* As in [H2, 6.1] we may take ρ = 1. We use the cut-off χ = ψ_0^{L_0}, ψ_0 ∈ C_c^∞(B(0,2)), 0 <= ψ_0 <= 1, ψ_0 = 1 on B(0,1), |∇ψ_0| <= 2, L_0 = 6 (h_κ is monotone in the measure, so the choice of the cut-off is irrelevant for the result). ω = χν; Φ, H_κ(ε), 𝔴_κ, ω_ε, J_κ are as in [H2, 6.1]. Let I = [-κ_R,κ_e], κ_e < 2(k-s) = 2-2γ, η_1 = min(e/2,(2-κ_e)/2). For κ ∈ I, σ = s+κ/2 ∈ [σ_0,s+κ_e/2] ⊂ (m-1,m+1); the only integer in this interval is m, for κ = κ_m := -2γ. C_0 denotes constants that depend only on d, s, κ_e; C_5 may also depend on C_1, a'. We show
(9.1) H_κ(ε) <= C_0{J_κ(ω_ε)+ε^{-κ}∫_0^∞Φ(r)𝔴_κ(r/ε)dr/r}+C_5 for κ ∈ I, 0 < ε <= 1.
Given (9.1), parts (b)–(d) of the proof of [H2, 6.1] (in ℝ^{k+1}; N = (k+2-s_max)/2 <= 2 for the larger exponent s_max < s+2(k-s) < k+1) apply, with one remark on (c): there one needs a number b ∈ (0,2-κ) with h_{-b}(χ_{128}ν) <= C. For κ <= 0 take b = κ_R. After all κ ∈ I, κ <= 0, have been treated (for all ρ), take b = (2-κ_e)/2 for κ ∈ (0,κ_e].
*Proof of (9.1).* Let c_5 = α_4/16. For |κ-κ_m| >= c_6, c_6 = c_6(d,s) > 0 to be chosen, (9.1) is (6.1) of [H2] (then σ stays away from the integers). Let |κ-κ_m| < c_6. We go through the proofs of [Ref, 5.3 and 5.4].
*(A) Compactness. For A_0 >= 1, δ_4 ∈ (0,1) there are N', η_0, c_6 > 0 (depending on d, s, A_0, δ_4) such that for |κ-κ_m| < c_6 and every measure λ on ℝ^k with (i) λ(B(0,1)) = 1, (ii) λ(B(0,R')) <= A_0R'^{σ+c_5} for R' >= 1, (iii) λ(B(y,t)) <= A_0t^{σ-c_5} for y ∈ G, 1/N' <= t <= 1, where G ⊂ B(0,1), λ(G) >= ½: either Σ_{i<=N'}∫_{B(0,N')}∫_{1/N'}^{N'}|V_t^{ψ_i^κ}λ|²(dt/t)dλ >= η_0, or λ is δ_4-close to c'H^m⌊L' for an affine m-plane L' that meets the closed unit ball, and 1/C <= c' <= C, C = C(m,A_0).* Otherwise there are κ_n → κ_m and λ_n without either property for N' = n, η_0 = 1/n. As in [Ref, 5.3] a subsequence converges weakly to λ ≠ 0 with V_t^{ψ_i}λ = 0 on supp λ for all i, t (exponent σ = m). By [Ref, 5.1], λ is a point mass, which is excluded by (iii) as there, or λ = c'H^m⌊L'. As λ(closed unit ball) >= 1 and λ(B(0,2)) <= C, L' meets the closed unit ball and c' is bounded above and below. So λ_n is δ_4-close to λ for large n, a contradiction.
*(B) Classification of the pairs.* W = H_κ(ε) = ∬_ε^∞θ_ω²r^{-κ}(dr/r)dω. Let x ∈ supp ω, ψ_0(x) > 0, r >= ε. K_1 >= 1 and r_4 ∈ (0,1) are constants to be chosen, K_1 = K_1(d,s), r_4 = r_4(d,s,C_1). The following pairs contribute at most C_5 to W:
 (n1) ψ_0(x) <= K_1r, r <= 1: then χ <= ((K_1+2)r)^{L_0} on B(x,r), and θ_ω(x,r) <= Cr^{L_0-1} by (L1); (n2) r >= r_4; (n3) θ_ω(x,r) <= r^{κ/2+c_5}, r <= 1.
 *Upper bad:* θ_ω(x,t) > ½A_0(t/r)^{κ/2+c_5}θ_ω(x,r) for some t >= r. *Lower bad:* ω({y ∈ B(x,r): θ_ω(y,t) > A_0(t/r)^{κ/2-c_5}θ_ω(x,r) for some t ∈ [ε,r]}) > ½ω(B(x,r)). As in [Ref, 5.4] both kinds contribute <= C(d)c_5^{-1}A_0^{-2}W; fix A_0 = A_0(d,s) so that this is <= W/2.
 *ν-upper bad:* not (n1), and θ_ν(x,t) > A_0(t/r)^{κ/2+c_5}θ_ω(x,r)/χ(x) for some t ∈ [r,6]. If t <= ψ_0(x)/K_1, then χ >= ½χ(x) on B(x,t) (K_1 large), so (x,r) is upper bad. If t > ψ_0(x)/K_1, then by (L1) θ_ω(x,r)²r^{-κ} <= Cχ(x)²r^{2c_5}t^{-κ-2c_5-2} <= C_5χ(x)²ψ_0(x)^{-6}r^{2c_5} <= C_5r^{2c_5}; these pairs contribute <= C_5.
 *Good:* all other pairs. Let (x,r) be good and r >= N'ε, and λ(F) = ω(x+rF)/ω(B(x,r)). Then λ satisfies (i)–(iii) of (A). We claim that the second alternative in (A) does not occur, if δ_4 and 1/K_1 are small (depending on d, s) and r_4 <= r_3 is small. Suppose λ is δ_4-close to c'H^m⌊L'. Let y_0 ∈ L' be a point of the closed unit ball. For small δ_4 there is y ∈ supp λ with |y-y_0| <= ϱ_1, ϱ_1 = ϱ_1(δ_4) → 0 for δ_4 → 0. Put x' = x+ry ∈ supp ω ⊂ supp ν∩B(0,2) (closed ball), L = L'-y_0, c = c'ω(B(x,r))/(χ(x)r^m). For a test function f with supp f ⊂ B(0,1/δ_3)
 ∫f dν^{x',r,c} = (1/c')∫f(z-y)(χ(x)/χ(x+rz))dλ(z),
 and |χ(x)/χ(x+rz)-1| <= C/(δ_3K_1) for |z| <= 2+1/δ_3, because ψ_0(x) > K_1r. So ν^{x',r,c} is δ_3-close to H_L if δ_4 and 1/K_1 are small: this is (i) of Lemma 9.1. As (x,r) is not ν-upper bad, for r <= t <= 2
 ν(B(x',t)) <= ν(B(x,3t)) <= A_0(3t/r)^{σ+c_5}r^sθ_ω(x,r)/χ(x) = A_0(3t/r)^{σ+c_5}cr^m/c' <= A_0'cr^m(t/r)^{m+α_4/2}, A_0' = A_0'(d,s),
 since |σ-m| <= c_6/2 and c_5+c_6/2 <= α_4/2. By (n3), c >= c'r^{γ}θ_ω(x,r) >= c'r^{γ+κ/2+c_5} >= c'r^{c_6/2+c_5} >= r^{1/2} for r <= r_4. So (i), (ii) of Lemma 9.1 hold at x' with A_0' in place of A_0 (δ_3 is chosen for A_0'), a contradiction for r <= r_4 <= r_3. (x' may lie on the boundary of B(0,2); Lemma 9.1 holds for |x'| <= 2 with the same proof.)
*(C) End.* For good pairs with r >= N'ε the first alternative of (A) holds, and as in [Ref, 5.4] these pairs contribute <= C(N',η_0)Σ_{i<=N'}∬_ε^∞|V_t^{ψ_i^κ}ω|²t^{-κ}(dt/t)dω; the good pairs with ε <= r <= N'ε contribute <= C(N')ε^{-κ}∫Φ𝔴_κ(r/ε)dr/r. So W/2 is bounded by these two terms and C_5. The passage from ω to ω_ε and the positivity [Ref, (3.8)] are as in [Ref, 5.4]. The order of the choices is: A_0, A_0', δ_3, then δ_4 and K_1, then N', η_0, c_6 (all depend on d, s only), then r_4. This proves (9.1). ∎

**Proposition 9.3.** *In the setting of this section ν = 0. That is: if μ_j ∈ 𝓡, limsup_j𝔇_0^{(j)}(ρ) <= C_1ρ^{-a'} for all ρ >= 1, μ_j → ν weakly and supp ν is contained in a subspace of dimension k = ⌈s⌉, then ν = 0.*
*Proof.* If ν ≠ 0, then (L1), (L3) and Lemma 9.2 (for κ = κ_0 close to 2(k-s)) are the hypotheses of [G, Proposition 7.1], which gives ν = 0. ∎

## 10. Proof of Theorem H3(a)

s is not an integer, k = ⌈s⌉. Let g < (2s-1)/3 and suppose that μ(B(0,T)) <= C_*T^g for a sequence T → ∞; θ <= 1, 0 ∈ E = supp μ. As (2s-1)/3 < s-1, [H2, Section 5] applies (see 3.3); let ε_0, ε_1, ε_2, ε_3 be as there. We use the basic example 𝔣(r) = Car, 𝔇^e(r) = 𝔇_T(0,r)+Car. So t < T^{1-ε_0}, 𝔇^e(r) <= Cat(t/r)^s for r <= t, h_+ := T^{ε_1+3ε_2-1}t² → ∞, h_+ <= T^{-ε_0/2}t, and there is a subspace L, dim L <= k, with |x_N| <= T^{-ε_2}h_+ for x ∈ E, |x| <= t_+ = T^{ε_2}t.
*Claim: for all a' ∈ (0,1), ε_4 > 0 and all large T of the sequence, 𝔇^e(h_+) <= T^{ε_4}at(t/h_+)^{a'}.* Suppose that this fails for T = T_j → ∞. As in [H2, 7.1] there are r_j ∈ [h_+,t] with 𝔇^e(r)r^{a'} <= 2𝔇^e(r_j)r_j^{a'} for r ∈ [h_+,t], J_j = t/r_j → ∞, and Cat <= T^{-ε_4}·C𝔇^e(r_j). Let μ_j(F) = μ(r_jF)/(r_j^s𝔇^e(r_j)) ∈ 𝓡. For R <= T/16
 𝔇_0(R) <= 𝔇_T(0,R)+Σ_{2^iR>T/4}R(2^iR)^{-s-1}μ(B(0,2^iR)) <= C{𝔇_T(0,R)+(R/T)θ(0,T/2)+R∫_{|y|>=T/8}|y|^{-s-1}dμ} <= C𝔇^e(R),
so 𝔇_0^{(j)}(ρ) = 𝔇_0(ρr_j)/𝔇^e(r_j) <= Cρ^{-a'} for 1 <= ρ <= J_j. By Lemma 4.1 a subsequence converges weakly to a measure ν; ν ≠ 0 as in [H2, 7.1]; and supp ν lies in a k-dimensional subspace, since supp μ_j∩B(0,J_j) lies within T^{-ε_2} of L. This contradicts Proposition 9.3.
*End.* As in [H2, Section 7]: (4.6) of [H2] with p = 0, R = h_+, r = 1 gives c_μ <= C𝔇^e(h_+)h_+ <= CT^{σ_0}at³/T, σ_0 = ε_4+a'+ε_1+3ε_2. So at³ >= cT^{1-σ_0}, and with a <= C/T, M = (at³)^{(s+1)/3}a^{-(s-2)/3} >= cT^{(2s-1)/3-σ_0(s+1)/3}, a contradiction for small σ_0. ∎

## 11. Proof of Theorem H3(b)

Now s = k >= 5 is an integer, d >= k+2, (C).

**Proposition 11.1.** *Let ν be a measure on ℝ^k, s = k, with (L1) for some exponent A < 1 in place of 1-β, (L2⁻) and (L3) of Section 9, a' ∈ (0,1). Then ν = 0.*
*Proof.* For κ ∈ [-κ_R,0) the number σ = s+κ/2 ∈ [s-1+e,s) is not an integer. So the bootstrap [H2, Lemma 6.1] (in ℝ^{k+1}, N = 1; η_1 = e/2 and b = κ_R as in the proof of 7.1) gives h_κ(χ_ρν) <= C_κρ^{s-κ-3a'} for every κ ∈ (-κ_R,0). Now the proof of [H2, 6.2], case s = 4, applies word for word with k in place of 4 ([G2, Proposition 14.1] is stated and proved for all integers k >= 2). ∎

*Two levels.* Let g < 2(s-1)/3, and suppose μ(B(0,T)) <= C_*T^g for a sequence T → ∞. We follow [H2, Section 8] (that is [G2, Sections 13, 15]) with s = k. Let ε_0 be as in [H2, 5.1], ε_* ∈ (0,ε_0/4) with ε_*(s+2)/3 < 2(s-1)/3-g; then ε_1 = ε_2 <= ε_*/(100s), ε_3 = ε_1/3, a', ε_4 > 0 small. The first level is [H2, 5.3]: dim L_1 <= k+1. The effective field, λ, t_2 and the two regimes are defined as in [H2, 8.2] (there only s = k was used).
*Regime D.* t_3 = (MT/a)^{1/(s+2)}, t_3^{s+2} = t^{s+1}T, so (t_3/t)^{s+2} = T/t >= T^{ε_0} and t_3 >= t_+ (ε_2 <= ε_0/(s+2)), t_3 <= T^{1-ε_0(s+1)/(s+2)} <= T^{1-ε_0/2}. As in [H2, 8.3], 𝔇^e(t_3) <= CT^{ε_*}at_3²/T, and (4.6) of [H2] (with 1-β <= 1) gives c_μ <= CT^{ε_*}at_3³/T, at_3³ >= cT^{1-ε_*}. As M = at_3^{s+2}/T and a <= C/T,
 M = (at_3³)^{(s+2)/3}a^{-(s-1)/3}/T >= cT^{(1-ε_*)(s+2)/3+(s-1)/3-1} = cT^{2(s-1)/3-ε_*(s+2)/3},
a contradiction to M <= C_*T^g.
*Regime F.* 8.4 and 8.5 of [H2] hold with s = k: the limits of the measures μ(r_jF)/(r_j^s𝔇^e(r_j)) satisfy (L1) (Theorem 4.3 of [H2] with ε' = ε_*/2), (L2⁻) (by (3.1)) and (L3) (as in [G2, 15.1]), and Proposition 11.1 replaces [H2, 6.2]. (Here one works with 𝔇_T and the effective field, not with the global sums 𝔇_0; Theorem H4 is not needed for integers s.) So 𝔇^e(h_2) <= T^{ε_4}ϖt_2(t_2/h_2)^{a'}, and as in [H2, 8.6] at_2³ >= cT^{1-σ_0}, λ >= T^{ε_*-1}t_2 and
 M = λat_2^{s+1} >= T^{ε_*-1}(at_2³)^{(s+2)/3}a^{-(s-1)/3} >= cT^{2(s-1)/3+ε_*-σ_0(s+2)/3},
a contradiction for small σ_0.
So there is no such sequence, and lim_{R→∞}R^{-g}μ(B(0,R)) = ∞ for every g < 2(s-1)/3. ∎

## 12. Remarks

1. *What is still open for s > 3:* the pairs with s > 5, s < d-3 and d >= 16, where (C) fails (or is not proved: [R2] remarks that d <= 19 seems to be enough numerically). In this text (C) is used only in Section 3: for the form with one fixed centre (exponent s-1) and for the averaged form with two exponents s-κ_R, s, κ_R < 2. If for some pair (d,s) both forms are positive on positive measures, with the coercivity stated in (3.1), (3.2), then Theorems H3 and H4 hold for this pair, with the same proof.
2. Sections 4–8 use only (3.3) and (3.4), that is: the bound with the exponent 1-β < 1, the averaged bound h <= C𝔇³R^{s+κ_R} for one κ_R < 2 with s-κ_R/2 > s-1, and the local equation.
3. For s = 3 the results of Section 3 are true as well (κ_R = 2-2e, s-κ_R = 1+2e > 1), and Section 11 excludes regime F; regime D gives only the exponent 2(s-1)/3 = 4/3 < 3/2.
4. Theorem H4 is false for "measures" that are not nice: H_P itself is a zero of the field. The hypothesis is used only at the very end (sup θ < ∞).
