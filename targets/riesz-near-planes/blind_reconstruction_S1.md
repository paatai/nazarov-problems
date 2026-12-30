Curated by Paata Ivanisvili

# N045, constructor S1 (density-maximum-search): blind reconstruction of S1-A, S1-B, S1-C, S1-D

Source: only `blind_inputs/n045_S1_blind_statements.md` (md5 ffa3b7ba462194d15ebc099af8219331) and the hint of the coordinator that 𝕀(ν) is the limit over symmetric truncations. No other file on the subject was read. Level 1.

## Table of verdicts

| claim | verdict | level | remarks |
|---|---|---|---|
| S1-A | PROVED as stated | 1 | the limit exists and is the same for all symmetric truncations; s ≥ 1 suffices |
| S1-B | PROVED as stated | 1 | reduces to P(at most one of M independent events) ≤ 1 |
| S1-C | PROVED as stated | 1 | divergence theorem with a cut-off; the left side is finite |
| S1-D | PROVED as stated | 1 | "reflectionless" is used in the weak sense (definition in 4.0); k ≥ 1 suffices; no L²-boundedness of R is needed |

External facts used: Fubini/Tonelli, Lebesgue differentiation, density of Lipschitz functions in L¹(ν), weak compactness, and the standard identities (4.3) for the Poisson kernel and the conjugate Poisson kernels (Fourier multipliers).

## Main ideas

**S1-A.** Antisymmetrization makes 𝕀(ν) absolutely convergent; insert the Gaussian representation of |z|^{−s−1}; for fixed τ the same-plane part is −p^{−1}τ^{s/2+1}E[f(N)N·∇P_τf(N)], and in different planes |x−y|² = |x|²+|y|², x·(x−y) = |x|².
**S1-B.** Θ(z,t) = Σ_iP_tf(z_i)Π_{j≠i}E_j with E_j = e^{−|z_j|²/2t}.
**S1-C.** div_V of the V-projection of R is the difference of the two inner integrals; test it with ψ_ε ↑ 1_G.
**S1-D.** (1) For a reflectionless measure the truncations R_ε are bounded on supp ν, uniformly in ε, and converge weak-* in L^∞(ν) to a constant; because f > 0 a.e. this can be localized to V. (2) Test functions ∂_tP_t(·−z), ∂_eP_t(·−z) on V turn the kernel of R into derivatives of Poisson kernels: ∫∇_{z,t}P_{h(y)+t}(y′−z)dν(y) = 0. So the Poisson sweep u(z,t) = ∫P_{h(y)+t}(y′−z)dν(y) is a constant A; a comparison of the heights t and T → ∞ gives A ≤ C(k)Λ. (3) t → 0 gives f+∫_{ℝ^d∖V}P_{h(y)}(·−y′)dν(y) = A a.e. on V, hence all three conclusions.

---

# 1. S1-A: PROVED (level 1)

Let φ(x) = e^{−|x|²/2}, let ι_i : ℝ^s → V_i be linear isometries, so ν = (2π)^{−s/2}Σ_i(ι_i)_*(f dx) and μ = φν. The measure ν is finite, has compact support and ν(B(x,r)) ≤ C_0r^s; |μ| = Σ_iE f(N) = Mp = 1. J(τ) := E[f(N)N·∇P_τf(N)].

**(A1) The regularization.** Let K_ε(z) = θ_ε(|z|)K(z), where 0 ≤ θ_ε ≤ 1 is measurable, K_ε is bounded, and θ_ε → 1 pointwise on (0,∞) as ε → 0 (symmetric truncations, for example θ_ε = 1_{(ε,∞)}, or the truncation ∫_ε^∞ in the Gaussian representation of K). K_ε is odd and bounded, so
 𝕀_ε := ∬x⊗K_ε(x−y)φ(x)dν(x)dν(y) = ½∬(xφ(x)−yφ(y))⊗K_ε(x−y)dν(x)dν(y).
The map x ↦ xφ(x) has the derivative φ(x)(I−x⊗x), whose norm is ≤ max{e^{−r²/2},|1−r²|e^{−r²/2}} ≤ 1, r = |x|. So the last integrand is ≤ |x−y|^{1−s} in norm, and ∬|x−y|^{1−s}dνdν < ∞, since ∫_{|x−y|≤1}|x−y|^{1−s}dν(y) ≤ Σ_{j≥0}2^{(j+1)(s−1)}C_02^{−js}. By dominated convergence the limit exists for every choice of θ_ε and does not depend on it:

  (1.1) 𝕀(ν) = ½∬(xφ(x)−yφ(y))⊗K(x−y)dν(x)dν(y) (absolutely convergent).

A change of R by a constant vector a changes 𝕀(ν) = ∫x⊗R(x)dμ(x) by (∫xdμ)⊗a = 0, because ∫xf(x)e^{−|x|²/2}dx = 0. So (1.1) is the value for every regularization of R.

**(A2) Gaussian representation.** In tr 𝕀(ν) = ½∬(xφ(x)−yφ(y))·(x−y)|x−y|^{−s−1}dνdν insert |x−y|^{−s−1} = c∫_0^∞τ^{−(s+3)/2}e^{−|x−y|²/2τ}dτ. The absolute value of the triple integrand is ≤ (c/2)|x−y|²τ^{−(s+3)/2}e^{−|x−y|²/2τ}, whose integral is ½∬|x−y|^{1−s}dνdν < ∞. By Fubini

  (1.2) tr 𝕀(ν)/c = ∫_0^∞τ^{−(s+3)/2}D(τ)dτ, D(τ) = ½∬(xφ(x)−yφ(y))·(x−y)e^{−|x−y|²/2τ}dνdν = ∬x·(x−y)e^{−|x−y|²/2τ}dμ(x)dν(y);

the last equality is allowed because for fixed τ all integrals converge absolutely (ν is finite with compact support). Split D = D_1+D_2 into the parts "x, y in the same plane" and "x, y in different planes" (the planes meet only at 0, a ν-null set).

**(A3) Same plane.** ∇P_τf(ξ) = −τ^{−1}(2πτ)^{−s/2}∫f(η)(ξ−η)e^{−|ξ−η|²/2τ}dη, i.e. (2π)^{−s/2}∫f(η)(ξ−η)e^{−|ξ−η|²/2τ}dη = −τ^{s/2+1}∇P_τf(ξ). Hence D_1(τ) = Σ_iE[f(N)N·(−τ^{s/2+1}∇P_τf(N))] = −Mτ^{s/2+1}J(τ) = −(1/p)τ^{s/2+1}J(τ).

**(A4) Different planes.** For x ∈ V_i, y ∈ V_j, i ≠ j: |x−y|² = |x|²+|y|² and x·(x−y) = |x|². Moreover (2π)^{−s/2}∫f(η)e^{−|η|²/2τ}dη = τ^{s/2}E f(τ^{1/2}N) = τ^{s/2}pρ(τ). For every i there are M−1 indices j, and (M−1)p = 1−p. So D_2(τ) = (1−p)τ^{s/2}ρ(τ)E_μ[|x|²e^{−|x|²/2τ}].

**(A5) Both parts converge separately.** By the antisymmetrized form of D_1 and the Lipschitz bound of (A1), |D_1(τ)| ≤ C∬f(ξ)f(η)|ξ−η|²e^{−|ξ−η|²/2τ}dξdη ≤ C min{τ^{s/2+1},1}, so |J(τ)| ≤ C min{1,τ^{−s/2−1}} and ∫_0^∞τ^{−1/2}|J|dτ < ∞. Next, E_μ[(|x|²/τ)e^{−|x|²/2τ}] = p^{−1}E[f(N)(|N|²/τ)e^{−|N|²/2τ}] ≤ C min{τ^{s/2},τ^{−1}} and 0 ≤ ρ ≤ 1/p, so ∫_0^∞τ^{−1/2}E_μ[(|x|²/τ)e^{−|x|²/2τ}]ρ(τ)dτ < ∞.
Insert (A3), (A4) in (1.2): τ^{−(s+3)/2}τ^{s/2+1} = τ^{−1/2} and τ^{−(s+3)/2}τ^{s/2} = τ^{−3/2} give the formula of S1-A. ∎
(The proof works for every integer s ≥ 1.)
*Numerical check of signs and constants* (not used in the proof): s = 2, M = 2, f = indicator of the disc with p = ½. Left side/c from (1.1) by Monte Carlo: 1.0581+0.7959 = 1.8540 ± 0.0007 (same plane + different planes); right side by quadrature: 1.0579+0.7960 = 1.8539. Program: `n045_S1_blind_code/test_S1A.py`.

---

# 2. S1-B: PROVED (level 1)

Let z = z_1+…+z_M, z_i = the projection of z to V_i (identified with a point of ℝ^s), E_i = e^{−|z_i|²/2t} ∈ (0,1], q = pρ(t) = E f(t^{1/2}N). For x ∈ V_i, |x−z|² = |x−z_i|²+Σ_{j≠i}|z_j|², so

  (2.1) Θ(z,t) = Σ_i(2πt)^{−s/2}∫_{ℝ^s}f(x)e^{−|x−z_i|²/2t}dx·Π_{j≠i}E_j = Σ_iP_tf(z_i)Π_{j≠i}E_j.

In particular Θ(0,1) = M·E f(N) = Mp = 1. The hypothesis is P_tf(z_i) ≤ 1−(1−q)E_i, and ρ ≤ 1 gives q ≤ p = 1/M, i.e. M(1−q) ≥ M−1. Hence, with Π = Π_jE_j,
 Θ(z,t) ≤ Σ_iΠ_{j≠i}E_j−M(1−q)Π ≤ Σ_iΠ_{j≠i}E_j−(M−1)Π = Π+Σ_i(1−E_i)Π_{j≠i}E_j.
The right side is the probability that at most one of M independent events with probabilities 1−E_1,…,1−E_M occurs; so it is ≤ 1. ∎

---

# 3. S1-C: PROVED (level 1)

For x ∈ V: |x−y|² = |x−y′|²+h(y)². Off supp ν the regularized R is smooth: R(x)−R(x_0) = ∫[K(x−y)−K(x_0−y)]dν(y) converges absolutely (|K(x−y)−K(x_0−y)| ≤ C|x−x_0||y|^{−k−1} for large |y|, and ν(B(x,r)) ≤ Λr^k), and one may differentiate under the integral sign, since |∇K(z)| ≤ C|z|^{−k−1}. The set G is open in V and G∩supp ν = ∅. Let R_V be the projection of R to V, a smooth vector field on G. For x ∈ G and an orthonormal basis of V,
 Σ_{j=1}^k∂_{x_j}[(x−y′)_j|x−y|^{−k−1}] = k|x−y|^{−k−1}−(k+1)|x−y′|²|x−y|^{−k−3} = [kh(y)²−|x−y′|²]|x−y|^{−k−3},
hence

  (3.1) div_VR_V(x) = −∫_V|x−y|^{−k−1}dν(y)+∫_{ℝ^d∖V}[kh(y)²−|x−y′|²](h(y)²+|x−y′|²)^{−(k+3)/2}dν(y), x ∈ G.

Let a be the constant value of R_V on ∂G, d(x) = dist(x,∂G) for x ∈ G, and ψ_ε(x) = min{1,(d(x)/ε−1)⁺}. ψ_ε is Lipschitz with constant 1/ε, its support is a compact subset of G, ψ_ε = 1 where d ≥ 2ε, and ψ_ε ↑ 1 on G as ε ↓ 0. Integration by parts gives
 |∫_Gψ_εdiv_VR_Vdx| = |∫_G∇ψ_ε·(R_V−a)dx| ≤ ε^{−1}|{x ∈ G : d(x) < 2ε}|·sup{|R_V(x)−a| : x ∈ G, d(x) < 2ε} → 0 (ε → 0),
because |{x ∈ G : d(x) < 2ε}| ≤ C_Gε for a bounded C¹ domain (∂G is covered by finitely many cylinders in which G is the region above the graph of a Lipschitz function), and the supremum tends to 0 by the uniform continuity of the extension of R_V to the compact closure of G.
For fixed ε the support of ψ_ε has positive distance from supp ν, so all double integrals below converge absolutely, and (3.1) gives
 ∫_Gψ_ε(x)∫_V|x−y|^{−k−1}dν(y)dx = ∫_Gψ_ε(x)∫_{ℝ^d∖V}[kh²−|x−y′|²](h²+|x−y′|²)^{−(k+3)/2}dν(y)dx−∫_Gψ_εdiv_VR_Vdx.
Let ε ↓ 0: the left side converges to ∫_G∫_V|x−y|^{−k−1}dν(y)dx by monotone convergence, the first integral on the right converges by dominated convergence (absolute convergence of the right side of S1-C), the last one tends to 0. This is the claim; in particular the left side is finite. ∎

---

# 4. S1-D: PROVED (level 1)

## 4.0 Definition of "reflectionless" and conventions

Choose the origin in V. For ε > 0 let K_ε(z) = z·max{|z|,ε}^{−k−1}: K_ε is odd, |K_ε(z)| ≤ min{|z|^{−k},ε^{−k}}, K_ε(z) = K(z) for |z| ≥ ε, |∇K_ε(z)| ≤ C(k)max{|z|,ε}^{−k−1}. Let R_ε(x) = ∫[K_ε(x−y)−K_1(−y)]dν(y); the integral converges absolutely for every x ∈ ℝ^d by the growth condition. For a Lipschitz function ψ with compact support put

  (4.1) ⟨R,ψ⟩ := lim_{ε→0}∫ψR_εdν.

The limit exists: let φ be Lipschitz with compact support, φ = 1 on {dist(·,supp ψ) ≤ 1}. Then ∫ψR_εdν = ½∬K_ε(x−y)[ψ(x)φ(y)−ψ(y)φ(x)]dνdν+∬ψ(x)(1−φ(y))[K_ε(x−y)−K_1(−y)]dνdν−(∫ψdν)∫φ(y)K_1(−y)dν(y). In the first integral |ψ(x)φ(y)−ψ(y)φ(x)| ≤ C|x−y|, and |x−y|^{1−k} is locally ν×ν-integrable (growth), so it converges by dominated convergence; the second does not depend on ε < 1. If ∫ψdν = 0, then ⟨R,ψ⟩ does not depend on the regularization at infinity.

**Definition.** ν is reflectionless if ⟨R,ψ⟩ = 0 for all Lipschitz ψ with compact support and ∫ψdν = 0 (R is constant on ν in the weak sense). This is the weakest of the usual definitions; if R is defined as a function in L²_loc(ν) with (4.1) and is constant ν-a.e., then ν is reflectionless in this sense. By linearity there is a ∈ ℝ^d with ⟨R,ψ⟩ = a∫ψdν for all Lipschitz ψ with compact support.

## 4.1 The truncations are uniformly bounded on supp ν

**Lemma 1.** |R_ϱ(x)−a| ≤ C(k)Λ for all x ∈ supp ν and ϱ > 0.
Proof. (i) *Let ν(B(x,2ϱ)) ≤ 2^{k+1}ν(B(x,ϱ)).* Let ψ(y) = m·min{1,(2−|y−x|/ϱ)⁺} with m such that ∫ψdν = 1; m ≤ 1/ν(B(x,ϱ)) < ∞. Let φ(y) = min{1,(5−|y−x|/ϱ)⁺}. Then a−R_ϱ(x) = lim_{ε→0}∬ψ(x′)[K_ε(x′−y)−K_ϱ(x−y)]dν(y)dν(x′) = I_1+I_2+I_3 with
 I_1 = lim ½∬K_ε(x′−y)[ψ(x′)φ(y)−ψ(y)φ(x′)]dνdν, I_2 = −∫φ(y)K_ϱ(x−y)dν(y), I_3 = lim∬ψ(x′)(1−φ(y))[K_ε(x′−y)−K_ϱ(x−y)]dνdν.
The bracket in I_1 is ≤ 2m|x′−y|/ϱ and vanishes unless one of the points x′, y is in B(x,2ϱ) and the other one in B(x,5ϱ); as ∫_{B(x′,7ϱ)}|x′−y|^{1−k}dν(y) ≤ C(k)Λϱ, we get |I_1| ≤ C(k)Λm·ν(B(x,2ϱ)) ≤ C(k)Λ. Next |I_2| ≤ ϱ^{−k}ν(B(x,5ϱ)) ≤ 5^kΛ. In I_3, |x−y| ≥ 4ϱ and |x′−x| ≤ 2ϱ, so for ε < ϱ the bracket is ≤ C(k)ϱ|x−y|^{−k−1}, and |I_3| ≤ C(k)Λ.
 (ii) *General case.* Let j ≥ 0 be the smallest integer with ν(B(x,2^{j+1}ϱ)) ≤ 2^{k+1}ν(B(x,2^jϱ)); it exists, because otherwise ν(B(x,2^iϱ)) > 2^{(k+1)i}ν(B(x,ϱ)) for all i, which contradicts the growth condition (ν(B(x,ϱ)) > 0). For i ≤ j, ν(B(x,2^iϱ)) ≤ 2^{−(k+1)(j−i)}Λ(2^jϱ)^k = 2^{−(j−i)}Λ(2^iϱ)^k. Hence |R_ϱ(x)−R_{2^jϱ}(x)| ≤ ∫_{B(x,2^jϱ)}(|K_ϱ|+|K_{2^jϱ}|)(x−y)dν(y) ≤ C(k)Σ_{i≤j}(2^iϱ)^{−k}ν(B(x,2^iϱ)) ≤ C(k)Λ, and (i) applies to the radius 2^jϱ. ∎

**Corollary 2.** ∫g(R_ε−a)dν → 0 (ε → 0) for all g ∈ L¹(ν). In particular, for all ψ ∈ L¹(V,dx)

  (4.2) ∫_Vψ(x)(R_ε(x)−a)dx → 0, and |R_ε−a| ≤ C(k)Λ on V.

Proof. For Lipschitz g with compact support this is (4.1) and the definition of a; these functions are dense in L¹(ν), and the functions R_ε−a are bounded in L^∞(ν) by Lemma 1. As f > 0 a.e. on V, every ball centred on V has positive measure, so V ⊂ supp ν. For ψ ∈ L¹(V) take g = 1_Vψ/f: ∫|g|dν = ∫_V|ψ|dx < ∞. ∎

## 4.2 Testing with derivatives of Poisson kernels

For a unit vector e ∈ V let Q_t^e(x) = c_k(x·e)(t²+|x|²)^{−(k+1)/2} (conjugate Poisson kernel on V ≅ ℝ^k). With the normalization ∫P_t = 1 (c_k = Γ((k+1)/2)π^{−(k+1)/2}) the Fourier multipliers of P_t and Q_t^e are e^{−2πt|ξ|} and −i(ξ·e/|ξ|)e^{−2πt|ξ|}, also for t = 0 (P_0 = δ_0, Q_0^e = principal value). Hence for h ≥ 0, t > 0 (standard facts)

  (4.3) P_h*P_t = P_{h+t}, Q_h^e*P_t = Q_{h+t}^e; ∂_tQ_t^e = ∂_eP_t, Σ_{i=1}^k∂_{e_i}Q_t^{e_i} = −∂_tP_t (e_1,…,e_k an orthonormal basis of V).

**Lemma 3.** Let ψ ∈ C¹(V), |ψ(x)| ≤ C(1+|x|)^{−k−1}, |∇ψ(x)| ≤ C(1+|x|)^{−k−2}, ∫_Vψdx = 0. Then the function y ↦ (Q^e_{h(y)}*ψ)(y′) is in L¹(ν), and ∫_{ℝ^d}(Q^e_{h(y)}*ψ)(y′)dν(y) = 0.
Proof. Let q_ε(y) = ∫_Vψ(x)K_ε(x−y)·e dx; note that K_ε(x−y)·e = (x−y′)·e·max{|x−y|,ε}^{−k−1} for x ∈ V. For fixed ε the function ∫|K_ε(x−y)−K_1(−y)|dν(y) is O(log(2+|x|)), so by Fubini and ∫ψ = 0, ∫_VψR_ε·e dx = ∫q_εdν. By (4.2) and ∫ψ = 0 this tends to 0. As ε → 0, q_ε(y) → −c_k^{−1}(Q^e_{h(y)}*ψ)(y′) for every y: trivial if h(y) > 0; if h(y) = 0, use that K_ε(·−y)·e is odd about y, so that q_ε(y) = ∫_{|x−y|<1}(ψ(x)−ψ(y))K_ε(x−y)·e dx+∫_{|x−y|≥1}ψ(x)K_ε(x−y)·e dx. It remains to find a ν-integrable majorant. *Claim: |q_ε(y)| ≤ C(1+|y|)^{−k−1}log(2+|y|) for 0 < ε < 1;* by the growth condition this majorant is ν-integrable.
 If |y| ≤ 3, then |q_ε(y)| ≤ C: use the oddness in {|x−y′| < 1}, |ψ(x)−ψ(y′)| ≤ C|x−y′|, |K_ε(x−y)| ≤ |x−y′|^{−k}. Let |y| > 3, L = 1+|y|.
 (α) h(y) ≥ |y|/2. Then |K_ε(x−y)−K_ε(−y)| ≤ C min{|x|L^{−k−1},L^{−k}} for x ∈ V, and by ∫ψ = 0
 |q_ε(y)| ≤ CL^{−k−1}∫_{|x|<L}|x||ψ(x)|dx+CL^{−k}∫_{|x|≥L}|ψ(x)|dx ≤ CL^{−k−1}log(1+L).
 (β) h(y) < |y|/2, so |y′| > |y|/2 (indeed ≥ (√3/2)|y|). In {|x−y′| < L/4} use the oddness: there |∇ψ| ≤ CL^{−k−2}, because |x| ≥ |y|/2−L/4 = (|y|−1)/4, so this part is ≤ C·L^{−k−2}∫_{|x−y′|<L/4}|x−y′|^{1−k}dx ≤ CL^{−k−1}. In {|x−y′| ≥ L/4, |x| ≥ L/8} we have |K_ε(x−y)| ≤ CL^{−k} and ∫_{|x|≥L/8}|ψ| ≤ C/L. The rest is the set {|x| < L/8}, since |x| < L/8 implies |x−y′| ≥ |y|/2−L/8 ≥ L/4 for |y| ≥ 3; there
 |∫_{|x|<L/8}ψ(x)K_ε(x−y)·e dx| ≤ ∫_{|x|<L/8}|ψ(x)||K_ε(x−y)−K_ε(−y)|dx+|K_ε(−y)||∫_{|x|<L/8}ψdx| ≤ CL^{−k−1}∫_{|x|<L/8}|x||ψ(x)|dx+CL^{−k}·C/L ≤ CL^{−k−1}log(1+L). ∎

**Corollary 4.** For all z ∈ V, t > 0 and unit vectors e ∈ V:

  (4.4) ∫_{ℝ^d}(∂_eP_{h(y)+t})(y′−z)dν(y) = 0, ∫_{ℝ^d}(∂_tP_{h(y)+t})(y′−z)dν(y) = 0.

Proof. The functions ψ = ∂_tP_t(·−z) and ψ = ∂_eP_t(·−z) satisfy the hypotheses of Lemma 3 (∫_VP_tdx = 1 for all t). By (4.3), Q_h^e*∂_tP_t = ∂_tQ^e_{h+t} = ∂_eP_{h+t}, which gives the first equation. And Σ_iQ_h^{e_i}*∂_{e_i}P_t = Σ_i∂_{e_i}Q^{e_i}_{h+t} = −∂_tP_{h+t} gives the second one. ∎

## 4.3 The Poisson sweep of ν onto V is constant

For z ∈ V, t > 0 let u(z,t) = ∫_{ℝ^d}P_{h(y)+t}(y′−z)dν(y) ∈ [0,∞].

**Lemma 5.** u is a finite constant A on V×(0,∞), and A ≤ C(k)Λ.
Proof. We have P_s(x) ≤ c_ks^{−k}, ∂_sP_s(x) = c_k(|x|²−ks²)(|x|²+s²)^{−(k+3)/2}, and |∂_sP_s(x)|+|∇P_s(x)| ≤ C(k)(|x|²+s²)^{−(k+1)/2}. With s = h(y)+τ, x = y′−z the last bound is ≤ C(k)(|y−z|²+τ²)^{−(k+1)/2}, which is ν-integrable, locally uniformly in (z,τ) ∈ V×(0,∞). Let 0 < t < T. By Fubini and the second equation in (4.4)
 (4.5) ∫(P_{h(y)+t}−P_{h(y)+T})(y′−z)dν(y) = 0 (absolutely convergent), and |P_{h+t}−P_{h+T}|(y′−z) ≤ C(k)T|y−z|^{−k−1}.
Split at |y−z| = T:
 ∫_{|y−z|≤T}P_{h+t}(y′−z)dν = ∫_{|y−z|≤T}P_{h+T}(y′−z)dν+∫_{|y−z|>T}(P_{h+T}−P_{h+t})(y′−z)dν ≤ c_kT^{−k}·ΛT^k+C(k)T·2^{k+1}Λ/T = C(k)Λ.
Let T → ∞: u(z,t) ≤ C(k)Λ. Now (4.5) says u(z,t) = u(z,T), and integrating the first equation of (4.4) along the segment from z to z′ (Fubini) gives u(z,t) = u(z′,t). ∎

Let F(x) = f(x)+∫_{ℝ^d∖V}P_{h(y)}(x−y′)dν(y) ∈ [0,∞] for x ∈ V. By Tonelli and P_h*P_t = P_{h+t}, (P_t*F)(z) = u(z,t) = A for all z ∈ V, t > 0. So F is locally integrable, ∫_VF(x)(1+|x|)^{−k−1}dx < ∞, and letting t → 0 (P_t*F → F a.e.)

  (4.6) F(x) = A for H^k-almost every x ∈ V.

## 4.4 The three conclusions

**(1) Mean values.** Multiply (4.6) by χ_r^z ≥ 0 and integrate; by Tonelli (P_h is even)
 ∫_Vfχ_r^zdx+∫_{ℝ^d∖V}(P_{h(y)}*χ_r^z)(y′)dν(y) = ∫_VFχ_r^zdx = A∫_Vχ_r^zdx = A,
finite, ≤ C(k)Λ, and independent of r, z (and of χ).

**(2) The integral bound.** Let z ∈ V. For y ∉ V, P_{h(y)+t}(y′−z) → P_{h(y)}(y′−z) = c_kh(y)|y−z|^{−k−1} as t → 0. By Fatou's lemma c_k∫h(y)|y−z|^{−k−1}dν(y) ≤ liminf u(z,t) = A ≤ C(k)Λ (h = 0 on V).

**(3) Blow-down.** Let z ∈ V; by a translation z = 0. Let ν_T(E) = T^{−k}ν(TE); then ν_T(B(x,r)) ≤ Λr^k, so every sequence T_j → ∞ has a subsequence along which ν_{T_j} → ν_∞ weakly (against C_c(ℝ^d)). By scaling and (2)

  (4.7) W_T(M) := ∫_{|y|>M}h(y)|y|^{−k−1}dν_T(y) = ∫_{|y|>MT}h(y)|y|^{−k−1}dν(y) → 0 (T → ∞) for every M > 0.

Hence ∫_{M<|y|<M′}h|y|^{−k−1}dν_∞ = 0 for all 0 < M < M′, i.e. ν_∞ is carried by V; since ν_∞(B(x,r)) ≤ Λr^k, ν_∞ = gH^k|_V with a bounded g ≥ 0. Let ϕ ∈ C_c(V) and Ψ(y) = (P_{h(y)}*ϕ)(y′) (Ψ = ϕ on V), a continuous function on ℝ^d with |Ψ(y)| ≤ C_ϕh(y)|y|^{−k−1} for |y| ≥ M_ϕ. Apply (4.6) to ϕ_T(x) = T^{−k}ϕ(x/T) (as in (1), for the positive and the negative part of ϕ): since (P_h*ϕ_T)(y′) = T^{−k}(P_{h/T}*ϕ)(y′/T),
 ∫_{ℝ^d}Ψdν_T = ∫_Vfϕ_Tdx+∫_{ℝ^d∖V}(P_{h(y)}*ϕ_T)(y′)dν(y) = A∫_Vϕdx for every T > 0.
Let κ ∈ C_c(ℝ^d), 0 ≤ κ ≤ 1, κ = 1 on B(0,M), M ≥ M_ϕ with supp ϕ ⊂ B(0,M). Then |∫Ψ(1−κ)dν_T| ≤ C_ϕW_T(M) → 0, and ∫Ψκdν_{T_j} → ∫Ψκdν_∞ = ∫_Vϕg dx along the subsequence. So ∫_Vϕg dx = A∫_Vϕdx for all ϕ ∈ C_c(V), g = A a.e. Every weak limit of ν_T, T → ∞, is A·H^k|_V; therefore T^{−k}ν(z+T·) → A·H^k|_V weakly. ∎

*Remarks.* (a) The proof works for k ≥ 1. (b) The value A is the density at infinity: ν(B(z,T))/(ω_kT^k) → A, where ω_k is the volume of the unit ball of ℝ^k. (c) From (4.6), f ≤ A ≤ C(k)Λ, and ∫h(y)|y−z|^{−k−1}dν(y) = (A−f(z))/c_k for a.e. z ∈ V; so either ν = A·H^k|_V or f < A a.e. on V.
