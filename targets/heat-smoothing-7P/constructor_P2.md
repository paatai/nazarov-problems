Curated by Paata Ivanisvili

# N213, Line P: sharp constants, an entropy inequality for the Schrödinger group, and a convexity statement that implies heat smoothing for all p > 2

Problem: N213 (heat smoothing conjecture of Mendel and Naor, real-valued case). Folder `targets/heat-smoothing-7P/`. Working notes: `notes_P.md`, sections 39, 44–49.

**Added 13:55 PT: section 8** (Proposition 10, proved: a certificate of Theorem 8 with c > 0 must have singularities between 3c and 1; Lemma 11: an exact identity; local upper bounds, numerical).
**Added 13:00 PT: sections 6 and 7** (Theorems 7–9 proved: the cube as a special case of matrix-valued flat space; for p = 4 a reduction of the full rate to one positivity problem for two functions of four variables, with high-precision numerics).
**Status (corrected 10:27 PT, 30 December).** Theorems 1–4 are proved below (not audited). The conjecture itself is NOT proved. **Conjecture 5 (convexity of M_f) is FALSE for every 0 < α < 1**: it holds in all small cubes that were tested (n ≤ 6), but it fails for large n and tail levels d ≥ 10–16; see section 5a at the end and `code/refute_CVXM3.py`. Theorem 3 remains correct, but its hypothesis cannot hold for all f.

Notation. p > 2, 1/p+1/p' = 1, α = 1−2/p ∈ (0,1), so 1/p' = (1+α)/2 and 1/p+α/2+1/2 = 1. On {−1,1}^n: E mean, W_S Walsh functions, NW_S = |S|W_S (N = Δ of the sheet), P_σ = e^{−σN}, T_d = real functions with f̂(S) = 0 for |S| < d. On ℝ^n: Δ = Σ∂_j², e^{zΔ} for Re z ≥ 0.

---------------------------------------------------------------------------------------------------
## 1. Entropy inequality for the Schrödinger group

**Theorem 1.** Let R ∈ 𝒮(ℝ^n), ‖R‖_2 = 1, and S_τ = −∫|e^{iτΔ}R|² log|e^{iτΔ}R|² dx. For every σ > 0
   ∫_ℝ S_τ · σ/(π(σ²+τ²)) dτ ≤ S_0 + n log(1+4σ‖∇R‖_2²/n) ≤ S_0 + 4σ‖∇R‖_2².
Equality in the first inequality for R = c·e^{−|x|²/4v}. In particular the constant 4 is best possible and does not depend on n.

*Proof.* By approximation (S_τ is continuous under convergence in 𝒮, locally uniformly in τ, and S_τ ≤ (n/2)log(2πe E|x|²/n) = O(log(2+|τ|)), S_τ ≥ −2log‖R̂‖_1−C_n) let R̂ ∈ C_c^∞. For Re z = σ > 0, ζ = y+iη ∈ ℂ^n put
   𝓡(z,ζ) = (2π)^{−n/2}∫R̂(ξ)e^{iξ·ζ−z|ξ|²}dξ,  ∂_z𝓡 = Σ_j∂_{ζ_j}²𝓡,  γ_σ(η) = (2πσ)^{−n/2}e^{−|η|²/2σ},  ρ_z(y,η) = |𝓡(z,y+iη)|²γ_σ(η).
𝓡 is holomorphic in (z,ζ), and |𝓡(z,y+iη)| ≤ C_M(1+|y|)^{−M}e^{C|η|} for z in compact sets of {Re z ≥ 0}, the same for derivatives. By Plancherel in y and ∫e^{−2ξ·η}γ_σdη = e^{2σ|ξ|²}:
   (1.1) ∬ρ_z = 1,  ∬|η|²ρ_z = nσ+4σ²‖∇R‖².
Let 𝐄(z) = −∬ρ_z log ρ_z − (n/2)log(2πeσ). Inserting log γ_σ and (1.1):  (1.2) 𝐄(z) = −𝐇(z)+2σ‖∇R‖², 𝐇(z) = ∬|𝓡|²log|𝓡|² γ_σ dy dη.

*Step 1: 𝐇 is subharmonic in Re z > 0.* Let Φ(U) be smooth on [0,∞), Φ(0) = 0, F(z) = ∬Φ(|𝓡|²)γ_σ, q = Σ_j(∂_{ζ_j}𝓡)² (holomorphic). Claim:
   (1.3) ∂_z∂_z̄F = ∬|q|²·(U²Φ''(U))''|_{U = |𝓡|²} γ_σ dy dη.
Write Φ_{𝓡̄} etc. for the Wirtinger derivatives of 𝓡 ↦ Φ(|𝓡|²). ∂_z̄ acts on Φ by Φ_{𝓡̄}·conj(Σ∂_j²𝓡) and on γ_σ by ½∂_σγ_σ = ¼Δ_ηγ_σ. After integration by parts in η, and because ∫∂_{y_j}(…)dy = 0 (γ_σ does not depend on y), ∂_{ζ_j} ≡ −∂_{ζ̄_j} under the integral, so ¼Δ_η ≡ −Σ_j∂_{ζ̄_j}² ≡ −Σ_j∂_{ζ_j}². Hence
   ∂_z̄F = ∬[Φ_{𝓡̄}conj(Σ∂_j²𝓡) − Σ_j∂_{ζ̄_j}²Φ]γ_σ = −∬Φ_{𝓡̄𝓡̄} q̄ γ_σ.
q̄ is antiholomorphic in (z,ζ); in the same way, with ¼Δ_η ≡ −Σ∂_{ζ_j}²,
   ∂_z∂_z̄F = −∬[Φ_{𝓡̄𝓡̄𝓡}Σ∂_j²𝓡 − Φ_{𝓡̄𝓡̄𝓡𝓡}q − Φ_{𝓡̄𝓡̄𝓡}Σ∂_j²𝓡]q̄γ_σ = ∬Φ_{𝓡𝓡𝓡̄𝓡̄}|q|²γ_σ,
and ∂_𝓡²∂_𝓡̄²Φ(|𝓡|²) = (U²Φ'')''. This is (1.3).
For Φ_ε(U) = (U+ε)log(U+ε)−ε log ε: U²Φ_ε'' = U²/(U+ε) = U−ε+ε²/(U+ε), second derivative 2ε²/(U+ε)³ ≥ 0. So F_ε is subharmonic. As ε → 0, F_ε → 𝐇 locally uniformly (|Φ_ε(U)−U log U| ≤ C ε^{1/2}(U^{1/2}+U²) for ε ≤ 1). So 𝐇 is subharmonic, and by (1.2) 𝐄 is superharmonic.

*Step 2: boundary values and lower bound.* As z → iτ_0, substitute η = σ^{1/2}η'; dominated convergence gives 𝐄(z) → S_{τ_0}, so 𝐄 is continuous on {Re z ≥ 0} with 𝐄(iτ) = S_τ. Since |ξ||η|−σ|ξ|² ≤ |η|²/4σ, |𝓡|² ≤ C_R e^{|η|²/2σ}, hence by (1.1) 𝐇 ≤ log C_R+n/2+2σ‖∇R‖² and 𝐄 ≥ −log C_R−n/2.
A superharmonic function on the half plane that is bounded below and continuous up to the boundary dominates the Poisson integral of its boundary values (minimum principle for 𝐄−P[min(S,M)]+δ log|z+1|, then δ → 0, M → ∞). So ∫S_τσ/(π(σ²+τ²))dτ ≤ 𝐄(σ).

*Step 3: upper bound for 𝐄(σ), σ real.* Entropy is subadditive: −∬ρ log ρ ≤ h(Y)+h(H) (marginals in y and η). By (1.1) and the Gaussian maximum of entropy h(H) ≤ (n/2)log(2πeσ)+(n/2)log(1+4σ‖∇R‖²/n).
The y-marginal is |R|²*N(0,σI): in ∫|𝓡(σ,y+iη)|²γ_σ(η)dη, written with the heat kernel, the factors e^{±|η|²/2σ} cancel and ∫e^{−iη·(x'−x)/2σ}dη = (4πσ)^nδ(x−x').
By the concavity of the entropy power (Costa 1985) and de Bruijn's identity h(Y) ≤ S_0+(n/2)log(1+σI/n), I = ∫|∇|R|²|²/|R|² = 4‖∇|R|‖² ≤ 4‖∇R‖². (Without Costa: h(Y) ≤ S_0+½σI, enough for the second inequality.)
Adding: 𝐄(σ) ≤ S_0+n log(1+4σ‖∇R‖²/n). ∎
For |R|² = N(0,vI): S_τ = S_0+(n/2)log(1+τ²/v²), ∫log(1+τ²/v²)·σdτ/(π(σ²+τ²)) = 2log(1+σ/v), ‖∇R‖² = n/4v: equality. ∎

*Meaning for N213.* Let f_α = R|R|^{−α} and let 𝒱(α) be the logarithm of the best constant in the duality scheme of the notes (39.4). 𝒱'(0) = ½(S_0−∫S_τdω)+O(σk): so to first order in p−2 there is no logarithmic loss and the constant is the sharp one, k_p ≥ (1−(p−2)+o(p−2))d in flat space (compare Theorem 2).

---------------------------------------------------------------------------------------------------
## 2. Upper bound for the constant in flat space

**Theorem 2.** Let 2 < p < ∞, δ > 0. There are n and a real f ∈ 𝒮(ℝ^n), f ≠ 0, with f̂ = 0 on {|ξ| < 1} and
   (p−1)∫|f|^{p−2}|∇f|²dx = ∫|f|^{p−2}f(−Δf)dx ≤ (1/(p−1)+δ)∫|f|^p dx.
(On the cube and in Gauss space the best possible constant is at most 2/p: [Cort26, Theorem 5]. 1/(p−1) < 2/p for p > 2.)

**Lemma 2.1.** Let G ∈ L^{p'}(ℝ^n) have spectrum in {|ξ| ≤ 1}, m = (n−1)/p' > 0, 0 < δ_2 < 1. Then ∫_{|x| ≤ (1−δ_2)m}|G|^{p'} ≤ C_p·m·e^{−p'κm}∫|G|^{p'}, κ = κ(δ_2) > 0.
*Proof.* G extends to an entire function with |G(x+iy)| ≤ C e^{|y|}. For a.e. θ ∈ S^{n−1} put g(z) = G(zθ), z ∈ ℂ, and v(z) = log|g(z)|+m log|z|. v is subharmonic on ℂ, v(z) ≤ |Im z|+m log|z|+C, and M := ∫_ℝe^{p'v(t)}dt = ∫_ℝ|t|^{n−1}|G(tθ)|^{p'}dt < ∞.
In the upper half plane e^{p'(v(z)−Im z)} is subharmonic of polynomial growth, hence ≤ the Poisson integral of e^{p'v}|_ℝ (Phragmén–Lindelöf); so ∫e^{p'v(t+is)}dt ≤ e^{p'|s|}M, and by the mean value property on discs of radius 1, v ≤ C_p+(1/p')log M =: C_2 on ℝ. Again by Phragmén–Lindelöf v(z) ≤ |Im z|+C_2 on ℂ.
Let D = ℂ∖{x ∈ ℝ: |x| ≥ m}, U_m(z) = Re √(m²−z²) − m log|(m+√(m²−z²))/z|, where √(m²−z²) is the branch in D that is positive on (−m,m). U_m is harmonic in D∖{0}, U_m = m log|z|+O(1) at 0, U_m = 0 on ∂D, U_m ≥ |Im z|−C at ∞. So v−C_2−U_m is subharmonic in D∖{0}, bounded above, with boundary values ≤ 0; {0} is removable; hence v ≤ C_2+U_m in D.
On (0,m): U_m(x) = √(m²−x²)−m arccosh(m/x) = −m(arccosh(1/s)−√(1−s²)), s = x/m, which is < 0 and increasing in x. So |x|^{n−1}|G(xθ)|^{p'} ≤ C_pM e^{−p'κm} for |x| ≤ (1−δ_2)m. Integrate over x and θ. ∎

*Proof of Theorem 2.* Let 0 < δ_1 < 1/4, ϱ = (1−2δ_1)m, L = √n, χ ∈ C_c^∞((−1,1)), χ ≥ 0, χ^{p/2} smooth, χ ≠ 0, and F(x) = |x|^{−(n−1)/p}χ((|x|−ϱ)/L). With ω = |S^{n−1}|: ∫|F|^p = ωL∫χ^p and
   (p−1)∫|F|^{p−2}|∇F|² = (p−1)ω∫χ^{p−2}[χ'/L−((n−1)/(pr))χ]²dr,  (n−1)/(pr) = p'/(p(1−2δ_1))+O(n^{−1/2}).
Since p'/p = 1/(p−1), the quotient tends to 1/((p−1)(1−2δ_1)²) as n → ∞. For large n supp F ⊂ {|x| ≤ (1−δ_1)m}.
Let X be the closure in L^p of {h ∈ 𝒮 : ĥ = 0 on |ξ| < 1}. Its annihilator in L^{p'} consists of functions with spectrum in {|ξ| ≤ 1}. By Hahn–Banach and Lemma 2.1 dist_{L^p}(F,X) ≤ ε_n‖F‖_p, ε_n ≤ C_n-polynomial·e^{−κm}. Take h ∈ 𝒮, ĥ = 0 on |ξ| < 1, ‖F−h‖_p ≤ 2ε_n‖F‖_p, and f = Re e^{sΔ}h with s = ε_n.
Then ‖f−F‖_p+‖∇(f−F)‖_p ≤ C_n(1+s^{−1/2})ε_n‖F‖_p+C_ns‖F‖_p with C_n polynomial in n (the derivatives of F of order ≤ 3 are ≤ poly(n)‖F‖_p in L^p). This tends to 0 relative to ‖F‖_p, and the two integrals of the theorem are continuous in W^{1,p}. ∎

*Remarks.* (a) The same lemma applied to ∫_{S^{n−1}}g(θ)G(rθ)dθ, g ⊥ polynomials of degree < l on the sphere (zero of order m+l at r = 0) shows: f_0(r)g(θ) with supp f_0 ⊂ [0,(1−δ)(m+l)] is e^{−cn}-close to X. Combining such functions on spheres, in Gauss space and in flat space never improves the constants 1/(p−1) (flat) and 2/p (Gauss, cube): the recursions are exactly neutral for p > 2 (notes 45.6).
(b) For p < 2 the analogous relations contradict each other; this is the mechanism of [HI26].

---------------------------------------------------------------------------------------------------
## 3. A convexity statement that implies the conjecture with the best constant

For a finite set X with a probability measure, a symmetric Markov semigroup P_σ = e^{−σN} on it, a real function f ≠ 0 and 0 ≤ α ≤ 1 put
   M_f(σ) = log sup{E f·(P_σu)^α·P_σv : u ≥ 0, ‖u‖_2 = ‖v‖_2 = 1} = log sup_{u≥0,‖u‖_2=1}‖P_σ(f(P_σu)^α)‖_2.

**Theorem 3.** Let X = {−1,1}^n, N as above, p > 2, α = 1−2/p.
(a) M_f(0) = log‖f‖_p. If f ∈ T_d, then M_f(σ) ≤ −dσ+C(n,f) for σ ≥ σ(n).
(b) Suppose that for some f ∈ T_d the function M_f is convex on [0,∞). Then for R = |f|^{p/2}sgn f
      (SC)  E RNR+α·E|R|N|R| ≥ d·E R²,   and   E|f|^{p−2}fNf ≥ (2/p)d·E|f|^p.
So convexity of M_f for all f, n gives ‖P_tf‖_p ≤ e^{−(2/p)dt}‖f‖_p on T_d; the constant 2/p is optimal [Cort26, Theorem 5].
*Proof.* (a) Hölder gives E f u^αv ≤ ‖f‖_p‖u‖_2^α‖v‖_2, with equality for u = |R|/‖R‖_2, v = R/‖R‖_2 (f = R|R|^{−α}). Let u ≥ 0, ‖u‖_2 = 1, a = E u > 0 (a ≥ 2^{−n/2}), ρ = e^{−σ}. P_σu = a(1+Σ_{S≠∅}ρ^{|S|}c_SW_S), |c_S| ≤ 1. For ρ ≤ r_n the sum is ≤ ½ in absolute value, so (P_σu)^αP_σv is a power series in ρ, convergent for |ρ| ≤ r_n, uniformly bounded there, whose ρ^l-coefficient is a polynomial in x of degree ≤ l. The coefficients with l < d are orthogonal to f. Hence E f(P_σu)^αP_σv = O_{n,f}(ρ^d) uniformly in u, v.
(b) A convex function with M_f(σ) ≤ −dσ+C satisfies M_f(σ) ≤ M_f(0)−dσ. Normalize ‖R‖_2 = 1, so ‖f‖_p = 1, and insert u = |R|, v = R: −dσ ≥ log E f(P_σ|R|)^αP_σR = −σ(α<|R|,N|R|>+<R,NR>)+O(σ²); let σ → 0.
Second inequality: E gNh = ¼ΣE(g(x)−g(x^i))(h(x)−h(x^i)), so it is enough to compare on an edge with values f = a, b. Same sign: (a−b)(a^{p−1}−b^{p−1}) ≥ (4(p−1)/p²)(a^{p/2}−b^{p/2})², and 4(p−1)/p² = (2/p)(1+α). Opposite signs, a, b ≥ 0 moduli, A = a^{p/2}, B = b^{p/2}:
(a+b)(a^{p−1}+b^{p−1}) = A²+B²+ab(a^{p−2}+b^{p−2}) ≥ A²+B²+2AB, while (2/p)[(A+B)²+α(A−B)²] = (4(p−1)/p²)(A²+B²)+(8/p²)AB. The difference is ≥ ((p−2)²/p²)(A²+B²)+(2−8/p²)AB ≥ 0. ∎

---------------------------------------------------------------------------------------------------
## 4. What is proved about convexity

In this section X is any finite probability space with full support, N any generator of a symmetric Markov semigroup on X.

**Theorem 4.** (a) If f ≥ 0 and 0 ≤ α ≤ 1, then M_f is convex on [0,∞). (For α = 0 this holds for every real f: M_f = log‖P_σf‖_2.)
(b) Let 0 ≤ α < 1, f real without zeros, r = |f|^{p/2}, s = sgn f, E r² = 1, 2/p = 1−α. Then M_f is smooth on some [0,σ_f), and with the local energy 𝓔 = (αNr+sN(sr))/r and the probability measure r²:
   M_f'(0) = −E r²𝓔,   M_f''(0) = (2/(1−α))·Var_{r²}(𝓔) ≥ 0.
(c) If in (b) 𝓔 is constant (so M_f''(0) = 0), then with A = Nr/r and jump rates J(x,y) ≥ 0 of N (Nh(x) = Σ_yJ(x,y)(h(x)−h(y)), measure π)
   M_f'''(0) = α·Σ_{x,y}π(x)J(x,y)r(x)r(y)(1+αs(x)s(y))(A(x)−A(y))² ≥ 0.

*Proof.* (a) Let σ_0 > 0 and let (u,v) be maximizers at σ_0; u, v ≥ 0 because f ≥ 0. We assume that N is irreducible, so P_{σ_0}u > 0 (in general exp(pM_f) = Σ_i w_i exp(pM_{f_i}) over the components of N with positive weights w_i, for α = 1 a maximum, and convexity is preserved). For complex z near σ_0 let φ(z) = E f(P_zu)^αP_zv; it is holomorphic near σ_0 because P_{σ_0}u > 0.
For z = σ+iτ: |P_zu| = |P_σe^{−iτN}u| ≤ P_σu_τ with u_τ = |e^{−iτN}u| ≥ 0, ‖u_τ‖_2 = 1, and the same for v. As f ≥ 0, |φ(z)| ≤ E f(P_σu_τ)^αP_σv_τ ≤ e^{M_f(σ)}, with equality at z = σ_0. log|φ| is harmonic near σ_0, so z ↦ M_f(Re z) satisfies the sub-mean value inequality on small circles around σ_0.
M_f is continuous; hence M_f(Re z) is subharmonic and M_f is convex. For α = 0 the same argument works for every real f, since |P_zv| is not needed: |E fP_zv| ≤ ‖P_σf‖_2.
(b) At σ = 0 equality in Hölder's inequality holds only for (u,v) = (r,sr) up to factors, and the second variation there is negative definite modulo scaling: for u = r(1+ξ), v = sr(1+η), E r²ξ = E r²η = 0 it is −½E r²[α(2−α)ξ²−2αξη+η²], and α(2−α)−α² = 2α(1−α) > 0 (for α = 0 the variable u is absent).
So for small σ the maximizer is unique up to scaling, near (r,sr) and smooth in σ, by the implicit function theorem and compactness. Put u = r(1+σξ), v = sr(1+σζ), A = Nr/r, B = sN(sr)/r, N_s = sNs, ⟨·⟩ = E r²·. Using E(Nr)² = ⟨A²⟩, E r²·N(rξ)/r = ⟨Aξ⟩ and the same for N_s:
 log[E f(P_σu)^αP_σv/(‖u‖^α‖v‖)] = −σ⟨αA+B⟩+σ²{⟨αA²+B²−(α/2)(ξ+A)²−½(ζ+B)²−(α(1−α)/2)(ξ−A)²+α(ξ−A)(ζ−B)⟩−½⟨αA+B⟩²}+O(σ³).
The mean values of A, B cancel in the braces. Maximizing over ζ and then over ξ gives σ²⟨(𝓔−⟨𝓔⟩)²⟩/(1−α).
(c) If 𝓔 = αA+B ≡ e, the maximizing ξ, ζ of (b) are constants, so u_σ = r+O(σ²), v_σ = sr+O(σ²) after scaling, and M_f(σ) = log E r²(P_σr/r)^α(sP_σ(sr)/r)+O(σ⁴). With A_j = N^jr/r, B_j = N_s^jr/r the logarithm of the product under E r² is
 −σe+½σ²[α(A_2−A²)+(B_2−B²)]+σ³[α(−A_3/6+AA_2/2−A³/3)+(−B_3/6+BB_2/2−B³/3)]+O(σ⁴).
⟨A_2⟩ = ⟨A²⟩, ⟨B_2⟩ = ⟨B²⟩, ⟨A_3⟩ = ⟨AA_2⟩, ⟨B_3⟩ = ⟨BB_2⟩. So the coefficient of σ³ in M_f is ⅓{α(⟨AA_2⟩−⟨A³⟩)+⟨BB_2⟩−⟨B³⟩}. Now ⟨AA_2⟩−⟨A³⟩ = E(rA)(N−Nr/r)(rA) = ½Σπ(x)J(x,y)r(x)r(y)(A(x)−A(y))² (ground state substitution), and for N_s, whose off-diagonal entries are −J(x,y)s(x)s(y), ⟨BB_2⟩−⟨B³⟩ = ½ΣπJ r r s s (B(x)−B(y))².
B = e−αA gives (B(x)−B(y))² = α²(A(x)−A(y))². The sum is (α/6)ΣπJ r r(1+αss)(A(x)−A(y))², times 3! = 6. ∎

*Remark (second order near sign functions).* Let f_0 = ±1, Nf_0 = lf_0, N = 𝖫_s+𝖫_o (jumps between equal and opposite signs). Then M_{f_0}(σ) = −lσ as long as (1,f_0) is the maximizer, and for f = f_0(1+εg), E g = 0, on this branch
M_f(σ) = −lσ+ε²⟨g,(Q(σ)^{−1}−½)g⟩+O(ε³), Q = (1−α)+α tanh σ(𝖫_s+𝖫_o)+tanh σ(𝖫_s−𝖫_o) (notes 48.5). The local branch can be non-convex when Q is nearly singular, but in all examples found (1,f_0) had stopped being the global maximizer before that.

---------------------------------------------------------------------------------------------------
## 5. Conjecture and numerical evidence

**Conjecture 5 (CVX-M).** For every finite X, every generator N of a symmetric Markov semigroup, every real f and 0 ≤ α ≤ 1 the function M_f is convex on [0,∞).
By Theorem 3 it is enough to have this on {−1,1}^n for f ∈ T_d; then heat smoothing holds for all p > 2 with the optimal constant 2/p. For p < 2 (α < 0) the statement fails, as it must [HI26].
Limit case α = 1, a linear statement with a cone constraint: (POS) σ ↦ log sup_{u≥0}‖P_σ(fP_σu)‖_2/‖u‖_2 is convex. Discrete form: (DISC) for every symmetric doubly stochastic matrix P and |f| ≤ 1: sup_{u≥0}‖PfPu‖²/‖u‖² ≤ sup_{w≥0}‖P²fP²w‖/‖w‖ (without the cone: spectral radius argument; with a factor √2: trivial).
Errors are allowed in Conjecture 5: it is enough that 2M_f(σ) ≤ M_f(0)+M_f(2σ)+C·2^{i(1−ε)} for σ = 2^i c/k, k = p-energy of f; then d ≤ C'k (notes 49.7).

Numerical tests (all programs in `code/`, one core; global maxima by multistart, for K = 3 by a grid, for α = 1 exact by enumeration of supports):

| test | program | result |
|---|---|---|
| (SC) on {−1,1}^n, n ≤ 6, all d < n, p = 2.2, 3, 4, 8, minimization over f | test_SC.py | minimum of the quotient = 1.000000 (characters), never < 1 |
| (SC) for symmetric f, n ≤ 64 | test_SC_sym.py | quotient between 1.04 and 1.74 |
| decay E f(P_ρu)^αP_ρv ≤ ρ^d‖f‖_p‖u‖^α‖v‖, f ∈ T_d, u ≥ 0; n ≤ 6 and symmetric n ≤ 40 | test_C1prime(_sym).py | log of the maximal quotient = 0 up to 1e−14; < 0 for symmetric functions |
| M_f'' on cubes n ≤ 4 (232 f), chains with 2–4 states, products, larger chains | test_CVX.py, test_markov.py, test_prod.py, test_bd.py | no negative value; minimization ends at ≥ 0 |
| K = 3 with active constraint, α = .3, .6, .9 | test_active.py | 5 700 cases, none negative |
| α = 1 exact, active constraint | test_pos1.py, test_pos_opt.py | 19 000 random cases, 531 minimizations: M''/M'² ≥ 1.4e−4 |
| (DISC), active constraint, f random, ±1, {1,−c} | test_disc.py, test_disc4.py | 88 000 cases, none violated |
| full Hessian in (log p_j), P = Vdiag(p)V^T entrywise positive | test_phi.py, test_multi.py | 31 000 cases, positive semidefinite |

Variants that are FALSE (verified examples): sign-changing u with |P_σu|^α; an arbitrary symmetric matrix instead of the multiplication by f; P not entrywise positive; two different times P_{s_2}(f(P_{s_1}u)^α) (K = 3, α = .6, s_1 = .969, s_2 = 2.654); fixed non-maximal u; complex rotation of all u ≥ 0; the local branch near f_0 = ±1. So a proof has to use the global maximality of (u,v), the positivity of P and u, the locality of f and the equality of the two times.
Warning: small cubes do not see the phenomenon of [HI26]; the weighted inequality ‖P_ρ((P_ρu)^αf)‖² ≤ ρ^{2d}E f²(P_ρu²)^α, f ∈ T_d, α ≤ ½, has optimal constant exactly 1 in all tests with n ≤ 5, but it is false in high dimension (notes 47.14).

## 6. References
[HI26] S. Heilman, P. Ivanisvili, note of 18 November 2026, as quoted in the sheet. [Cort26] B. Cortooms, preprint, version 2 of 17 December 2026, as quoted in the sheet. Costa, M. H. M.: A new entropy power inequality, IEEE Trans. Inform. Theory 31 (1985), 751–760.
No separate literature search was made for Theorems 1–4.

## 7. Hardest steps for an auditor
1. (1.3): the replacement ¼Δ_η ≡ −Σ∂_{ζ̄_j}² under the integral, and the convergence F_ε → 𝐇.
2. Theorem 1, step 2: lower bound for 𝐄 and the minimum principle in the half plane.
3. Lemma 2.1: the comparison function U_m and the removable singularity at 0; Theorem 2: W^{1,p}-approximation.
4. Theorem 3(a): uniformity in u, v of the power series in ρ.
5. Theorem 4(b), (c): the expansions; 4(a): the sub-mean value argument.

---------------------------------------------------------------------------------------------------
## 5a. Refutation of Conjecture 5 for 0 < α < 1 (10:27 PT)

**Proposition 6.** Let p > 2, α = 1−2/p. There are n and a real f on {−1,1}^n for which M_f is not convex on [0,∞).
*Proof.* By Theorem 3(a) convexity of M_f for f ∈ T_d gives M_f(T) ≤ log‖f‖_p−dT for all T > 0. By the central limit theorem (f = Σ_k c_kK_k(x), K_k normalised Krawtchouk polynomials in Σx_j/√n, n → ∞, with fixed finitely many coefficients; test functions u(Σx_j/√n), u continuous and bounded) it is enough to violate this inequality in Gauss space on ℝ, for one T and one polynomial f ∈ T_d; by approximation f may be a function in L^p(γ) with Hermite expansion starting at level d.
Let T > 0, β > 0, b = e^{−T}β, u = c cosh(βx), ‖u‖_2 = 1; P_Tu = c'cosh(bx), c' = c'(β,T) > 0. For ξ > 0 let h_ξ = cos(ξx), f = h_ξ−(part of h_ξ of level < d), d = θξ². The component of level k has L^p norm ≤ C e^{−ξ²/2}ξ^k(p−1)^{k/2}/√k!; so for θ = θ_p small ‖f−h_ξ‖_p ≤ e^{−c_pξ²}.
Hence M_f(T)−log‖f‖_p ≥ log|E f(P_Tu)^α|−O(1) ≥ log|∫cos(ξx)(c'cosh(bx))^αdγ − O(e^{−c_pξ²})|−O(1).
cosh(bz)^α is analytic in |Im z| < π/2b and has branch points ±iπ/2b with a singularity (π/2−b|Im z|)^α, not removable because 0 < α < 1 is not an integer. Shifting the contour to Im z = π/2b+0 except around the cut above iπ/2b (further branch points at 3π/2b, …) gives |∫cos(ξx)cosh(bx)^αdγ| = C_{α,b}ξ^{−1−α}e^{−πξ/2b}(1+o(1)), C_{α,b} ≠ 0 (ξ → ∞).
So M_f(T)−log‖f‖_p ≥ −(π/2b)√(d/θ_p)−O_{T,β}(log d), which is larger than −dT for large d. ∎
*Numbers* (lower bounds for M_f(T)−log‖f‖_p, against −dT): p = 4: d = 16, T = .8: −11.88 (−12.8); d = 40, T = .8: −17.7 (−32); d = 60, T = .8: −20.2 (−48). p = 3: d = 40: −14.3 (−32). p = 2.5: d = 16: −8.74 (−12.8). p = 6: d = 40: −20.8 (−32).
*Consequence.* A functional that contains (P_σu)^α cannot have the decay e^{−cdσ} on T_d at times σ ≍ 1; functionals that are linear in every smoothed factor (dual norms over holomorphic functions, `heat-smoothing-7W/constructor_W.md`; ‖P_σM_fP_{λσ}‖_{q→2}, `heat-smoothing-7V/constructor_V.md`) do not have this defect. The case α = 1 and the inequality (SC) are not touched.

---------------------------------------------------------------------------------------------------
## 6. The cube is a special case of matrix-valued flat space (added 30 December, 13:00 PT)

Notation. M_L = complex L×L matrices, tr = normalised trace, 𝕋 = ℝ/2πℤ. For a trigonometric polynomial F: 𝕋^n → M_L, F(y) = Σ_{ξ∈ℤ^n}F̂(ξ)e^{iξ·y}: ‖F‖_p^p = ∫tr|F(y)|^pdy (normalised Haar measure), spec F = {ξ : F̂(ξ) ≠ 0}, −Δ = −Σ∂_{y_j}².

**Theorem 7.** Let p ≥ 1, X(y) = [[0,e^{iy}],[e^{−iy},0]] and, for f: {−1,1}^n → ℂ, F(y) = Σ_Sf̂(S)⊗_jX(y_j)^{1_{j∈S}} ∈ M_{2^n}. Then
 (a) F is a *-homomorphism in f, F(y) is normal, its eigenvalues are the numbers f(x), x ∈ {−1,1}^n, each once; so tr|F(y)|^p = E|f|^p for every y;
 (b) −ΔF is the function that belongs to Nf, e^{tΔ}F the one that belongs to P_tf;
 (c) if f̂(S) = 0 for |S| < d, then |ξ|² ≥ d on spec F.
Consequently, if for some p > 2 and c > 0 the inequality ‖e^{tΔ}F‖_p ≤ e^{−ctd}‖F‖_p (t ≥ 0) holds for all L, n, d and all F: 𝕋^n → M_L with |ξ|² ≥ d on spec F, then ‖P_tf‖_p ≤ e^{−ctd}‖f‖_p for all f on {−1,1}^n with f̂(S) = 0 for |S| < d, all n.
*Proof.* X(y)² = 1, X(y)* = X(y), so x_j ↦ X(y_j) in the j-th tensor factor (1 elsewhere) are commuting self-adjoint unitaries, and F(y) = f(X(y_1),…,X(y_n)) in the sense of the functional calculus; f ↦ F(y) is a *-homomorphism. X(y) has the eigenvalues 1 and −1 once each, so the joint spectrum is {−1,1}^n with multiplicity one. This is (a). X(y) = e^{iy}e_{12}+e^{−iy}e_{21}, hence ⊗_{j∈S}X(y_j) = Σ_{ε∈{±1}^S}e^{iε·y}(…), all frequencies satisfy |ξ|² = |S|. This gives (b), (c). ∎

*Remarks.* (i) For scalar and for Hilbert space valued F the hypothesis is Line W's theorem, c = 1/(p−1). For matrix values it is open. (ii) This is the case G = ℤ_2^n of the well known trace preserving embedding λ_g ↦ e^{i⟨b(g),·⟩}⋊λ_g for a cocycle b with |b(g)|² = ψ(g) (used in the theory of Fourier multipliers on group algebras); only the case above is used here. (iii) The literal extension of W's convexity to matrix values is false (notes 56.9).

---------------------------------------------------------------------------------------------------
## 7. p = 4: two planar channels, and a reduction to two functions of four variables

Let 𝒮 ⊂ (0,∞) (levels). For φ: 𝒮⁴ → ℝ put φ'(s_1,s_2,s_3,s_4) = φ(s_2,s_3,s_4,s_1). A function φ is read as a kernel on pairs, φ(p,q), p = (s_1,s_2), q = (s_4,s_3). σ_p = s_1+s_2, δ_p = (s_1−s_2)/2, δ_q = (s_4−s_3)/2. For u > 0 let 𝒫_u = {(s_1,s_2) ∈ 𝒮² : δ_p² ≤ u(σ_p/2−u/4)}.

**Theorem 8 (flat space, any matrix size).** Let c > 0 and let a, β: 𝒮⁴ → ℝ satisfy, with S = s_1+s_2+s_3+s_4:
 (0) a and β are invariant under (s_1,s_2,s_3,s_4) → (s_4,s_3,s_2,s_1) and (s_2,s_1,s_4,s_3); β'' = β; a+a' = S/2−2c;
 (1) for every u > 0 the kernel β is positive semidefinite on 𝒫_u;
 (2) for every u > 0 the kernel a+(β'+½β)u−½βS+2βδ_pδ_q/u is positive semidefinite on 𝒫_u; a−½βS is positive semidefinite on {(s,s)}.
Then for all n, L and all trigonometric polynomials F: 𝕋^n → M_L with |ξ|² ∈ 𝒮 on spec F:  Re∫tr|F|²F*(−ΔF) ≥ c∫tr|F|⁴.
*Proof.* ∫tr F*FF*F = Σtr F̂_1*F̂_2F̂_3*F̂_4, F̂_i = F̂(ξ_i), over ξ_1−ξ_2+ξ_3−ξ_4 = 0. With s_i = |ξ_i|², cyclicity and complex conjugation, Re∫tr|F|²F*(−ΔF) = Σ(S/4)tr F̂_1*F̂_2F̂_3*F̂_4. Put u = |ξ_1−ξ_2|² = |ξ_4−ξ_3|², v = |ξ_2−ξ_3|² = |ξ_1−ξ_4|² and
   G(s_1,…,s_4;u,v) = a+β'u−βv.   By (0): G(s_1,s_2,s_3,s_4;u,v)+G(s_2,s_3,s_4,s_1;v,u) = a+a' = S/2−2c.
So 2[Re∫tr|F|²F*(−ΔF)−c∫tr|F|⁴] = Σ G·tr F̂_1*F̂_2F̂_3*F̂_4+Σ G(s_2,s_3,s_4,s_1;v,u)·tr F̂_1*F̂_2F̂_3*F̂_4.
First sum: fix η = ξ_1−ξ_2 = ξ_4−ξ_3; tr F̂_1*F̂_2F̂_3*F̂_4 = tr(F̂(ξ_1)*F̂(ξ_1−η))(F̂(ξ_4)*F̂(ξ_4−η))*; so the sum over ξ_1, ξ_4 is ≥ 0 if G is a positive semidefinite kernel in (ξ_1,ξ_4). Second sum: the same with tr(F̂_2F̂_3*)(F̂_1F̂_4*)*, for fixed ξ_2−ξ_3 = ξ_1−ξ_4.
Positivity of G for fixed η ≠ 0, u = |η|²: let ζ = ξ_1−η/2, ζ̃ = ξ_4−η/2. Then s_1+s_2 = 2|ζ|²+u/2, δ_p = ζ·η, the same for ζ̃; hence p, q ∈ 𝒫_u, v = |ζ−ζ̃|² = S/2−u/2−2ζ·ζ̃ and ζ·ζ̃ = δ_pδ_q/u+ζ_⊥·ζ̃_⊥ (components orthogonal to η). So
   G = [a+(β'+½β)u−½βS+2βδ_pδ_q/u]+2β ζ_⊥·ζ̃_⊥,
the first kernel is ≥ 0 by (2), the second by (1) and Schur's lemma. For η = 0: s_1 = s_2, s_3 = s_4, G = [a−½βS]+2βξ_1·ξ_4. ∎

**Corollary.** If such a, β exist for 𝒮 = [1,∞) with some c > 0, then ‖P_tf‖_4 ≤ e^{−ctd}‖f‖_4 on {−1,1}^n for all f with f̂(S) = 0 for |S| < d, all n and d. (If (a,β) works for [1,∞) with c, then (d·a(·/d), β(·/d)) works for [d,∞) with cd. Apply Theorem 8 to e^{tΔ}F, F from Theorem 7, and Gronwall's lemma.)

**Theorem 9 (the cube, Line A's inequality (★)).** Let 𝒮 ⊂ {1,2,…}, c > 0, and let a, β, γ: 𝒮⁴ → ℝ have the symmetries of (0), with a+a' = S−2c, γ+γ' = 0, and for every integer t ≥ 0, on the pairs with |s_1−s_2| ≤ t ≤ s_1+s_2, s_1+s_2−t even:
 (A1) β ⪰ 0 (t ≥ 1); (A2) 2β+γ−1 ⪰ 0 on the pairs with s_1+s_2 ≥ t+2; (A3) a+(β'+½β)t−½βS+2βδ_pδ_q/t ⪰ 0 (last term absent for t = 0).
Then for all n, L and all f: {−1,1}^n → M_L with |S| ∈ 𝒮 whenever f̂(S) ≠ 0:  Σ_jE tr|E_jf|⁴ ≤ (n−c)E tr|f|⁴, and Re E tr|f|²f*Nf ≥ (c/2)E tr|f|⁴.
*Proof.* E tr|E_jf|⁴ = Σtr f̂_1*f̂_2f̂_3*f̂_4 over quadruples with S_1△S_2△S_3△S_4 = ∅ and j ∉ ∪S_i. So n E tr|f|⁴−ΣE tr|E_jf|⁴ = Σ|∪S_i|tr f̂_1*f̂_2f̂_3*f̂_4. Let k = |∩S_i|, T = S_1△S_2, T' = S_2△S_3; then |∪S_i| = ½Σ|S_i|−k. Put M = a+β'|T|−β|T'|+(γ−1)k, s_i = |S_i|. M+M(shifted) = a+a'−2k = 2(|∪S_i|−c). As before it is enough that M is a positive semidefinite kernel in (S_1,S_4) for fixed T (S_2 = S_1△T, S_3 = S_4△T).
Let A = S_1∖T, B = S_4∖T, χ_i(S) = 1 for i ∈ S, −1 for i ∉ S. Then k = |A∩B|, |A|+|B| = ½S−t (t = |T|), |T'| = |S_1△S_4| = |A|+|B|−2|A∩B|+½t−½Σ_{i∈T}χ_i(S_1)χ_i(S_4), Σ_{i∈T}χ_i(S_1) = 2δ_p, Σ_{i∈T}χ_i(S_4) = 2δ_q, so
   Σ_Tχ_iχ_i' = 4δ_pδ_q/t+Σ_T(χ_i−2δ_p/t)(χ_i'−2δ_q/t),
   M = [a+(β'+½β)t−½βS+2βδ_pδ_q/t]+½βΣ_T(χ_i−2δ_p/t)(χ_i'−2δ_q/t)+(2β+γ−1)Σ_{j∉T}1_{j∈A}1_{j∈B}.
The three kernels are ≥ 0 by (A3), (A1), (A2) and Schur's lemma (in the last one only pairs with A, B ≠ ∅ occur, i.e. s_1+s_2 ≥ t+2). The last claim: ½Σ|S_i|−|∪S_i| = k, and Σk·tr f̂_1*f̂_2f̂_3*f̂_4 = Σ_jE tr|∂_jf|⁴ ≥ 0, so 2Re E tr|f|²f*Nf = Σ½Σ|S_i|·tr(…) ≥ Σ|∪S_i|tr(…) ≥ cE tr|f|⁴. ∎

**What is numerical.** (sdpa-multiprecision, 260 bits, tolerance 1e−14, violations ≤ 1e−13.) Theorem 9, sizes restricted to a finite set: c = d = min 𝒮 exactly (8 digits) for {1,…,5}, {2,…,5}, and even with the explicit β = ½+μ(s_1−s_2)(s_4−s_3)/((s_1+s_2)(s_3+s_4)) for {1,…,6} (μ ≈ .72–.83); c/d = .99782 {4,…,7}, .98736 {4,…,8}, .87201 {8,10,12,14}, .85435 {8,10,12,14,16}. Theorem 8: c = .52553 {1,1.5,2}, .46629 {1,1.25,1.5,2}, .44313 {1,1.25,1.5,1.75,2}, .51053 {1,1.5,2,3,4} (min 𝒮 = 1). Full two-channel certificates for given (n,d): exact constant d in (★) for all n ≤ 7 and n = 8, d ≥ 3 (double precision).
**Open.** Existence of a, β for 𝒮 = [1,∞) with c > 0. (By Theorem 2 necessarily c ≤ 1/3.) This would settle p = 4 on the cube.

---------------------------------------------------------------------------------------------------
## 8. Certificates of Theorem 8 cannot be analytic up to s = 0 (added 30 December, 13:55 PT)

**Proposition 10.** Let 0 ≤ s_0 < 1, c > 0, and let a, β: (s_0,∞)⁴ → ℝ be real-analytic and satisfy the hypotheses of Theorem 8 for 𝒮 = [1,∞) and c. Then they satisfy them for 𝒮 = (s_0,∞) with the same c, and (1), (2) hold for every u > 0 on ALL pairs (s_1,s_2) ∈ (s_0,∞)². Consequently c ≤ s_0/3. In particular no functions a, β that are real-analytic on (0,∞)⁴ (for instance rational functions whose denominators are products of sums Σm_is_i, m_i ≥ 0) satisfy the hypotheses for 𝒮 = [1,∞) with some c > 0.

**Lemma.** Let D ⊂ ℝ^m be open and connected, K: D×D → ℝ real-analytic and symmetric, W ⊂ D open, W ≠ ∅, K positive semidefinite on W. Then K is positive semidefinite on D.
*Proof.* Let z ∈ W and k_{αβ} = ∂_p^α∂_q^βK(z,z)/(α!β!). Limits of difference quotients show that the matrix (k_{αβ}) is positive semidefinite, so there are vectors h_α in a Hilbert space H with <h_α,h_β> = k_{αβ}. Let Γ ⊂ D be compact. There are r, M > 0 such that for every z' ∈ Γ the function K is holomorphic and bounded by M on the polydisc of radius 2r around (z',z') in ℂ^{2m}. So |h_α| ≤ M^{1/2}(2r)^{−|α|} (if z ∈ Γ), κ(p) = Σh_α(p−z)^α converges for |p−z|_∞ < r, and <κ(p),κ(q)> = K(p,q) there. At any z' in this cube the coefficients h'_α = ∂^ακ(z')/α! satisfy <h'_α,h'_β> = ∂_p^α∂_q^βK(z',z')/(α!β!), hence the same bound if z' ∈ Γ; so κ has an analytic continuation (with values in H) along every path in Γ, by steps shorter than r. If κ_γ(p) is the continuation along a path γ from z to p, then <κ_γ(p),κ_γ'(q)> = K(p,q) for all paths, because both sides continue analytically, first in p along γ, then in q along γ', from the identity near z, and K is single-valued. So ΣΣc_ic_jK(p_i,p_j) = |Σc_iκ_{γ_i}(p_i)|² ≥ 0 for all p_i ∈ D. ∎

*Proof of Proposition 10.* The identities (0) extend by analyticity; the first one makes β and the kernel in (2) symmetric. For fixed u > 0 the set 𝒫_u ∩ (1,∞)² contains a neighbourhood of (s,s) for s > max(1,u/4). The Lemma with D = (s_0,∞)² gives (1), (2) on all pairs, and with D = (s_0,∞) the condition for a−½βS. By Theorem 8 (on tori of arbitrary period; the proof is the same) Re∫tr|F|²F*(−ΔF) ≥ c∫tr|F|⁴ whenever |ξ|² > s_0 on spec F. By scaling and Theorem 2 (p = 4) c ≤ s_0/3; already F = e^{iξ·x} gives c ≤ s_0. ∎

**Lemma 11 (exact identity).** For pairs (s_1,s_2), (s_4,s_3) of positive numbers let σ = s_1+s_2, δ = (s_1−s_2)/2, τ = 2δ/σ and σ', δ', τ' the same for (s_4,s_3). For ε, u > 0, 0 ≤ θ < 1 and E = εττ'/(1−θττ'):
   ½uE+2Eδδ'/u−½E(σ+σ')+(2ε/u)δδ' = (1/2u)E(σ−u)(σ'−u)+(ε(1−θ)/2u)·σσ'τ²τ'²/(1−θττ').
Both terms on the right are positive semidefinite kernels on all pairs.
*Proof.* 2δδ' = ½σσ'ττ', so the left side is (1/2u)E(σ−u)(σ'−u)−(1/2u)σσ'(1−ττ')E+(ε/2u)σσ'ττ', and (1−ττ')E = εττ'−ε(1−θ)(ττ')²/(1−θττ'). E and (1−θττ')^{-1} are positive semidefinite (geometric series, |τ| < 1), and products of positive semidefinite kernels are positive semidefinite. ∎

*Numerical upper bounds.* (code/taylor.py, taylor2.py; multiprecision.) Near s = 1 the conditions of Proposition 10 say that the Taylor matrices of β and of the kernel in (2) are positive semidefinite for all u > 0. Truncation at degree < m in each variable gives the upper bounds c ≤ .3907, .3632, .3110, .2946, .2712 (m = 2, 3, 4, 5, 6; violations ≤ 2e−12). The steps from m to m+2 are .080, .069, .040; whether the bounds stay positive as m → ∞ is open.

