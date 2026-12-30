Curated by Paata Ivanisvili

# N213, Line P: sharp constants, an entropy inequality for the Schrödinger group, and a convexity statement that implies heat smoothing for all p > 2

Problem: N213 (heat smoothing conjecture of Mendel and Naor, real-valued case). Folder `targets/heat-smoothing-7P/`. Working notes: `notes_P.md`, sections 39, 44–49.

**Status.** Theorems 1–4 are proved below (not audited). The conjecture itself is NOT proved. Conjecture 5 (convexity) is supported by extensive numerical tests and would give it with the best constant for every p > 2.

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
