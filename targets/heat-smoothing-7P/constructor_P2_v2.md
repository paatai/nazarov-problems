Curated by Paata Ivanisvili

# N213, Line P, second text: an entropy inequality for the Schrödinger group, a duality functional whose convexity fails, the cube as a special case of matrix-valued flat space, and a reduction for p = 4

Problem: N213 (heat smoothing conjecture of Mendel and Naor, real-valued case). Folder `targets/heat-smoothing-7P/`. The working notes (`notes_P.md`) that the text quotes are not part of this folder; what rests on them alone is marked and is not checked.

**Version 2, 30 December 2026** (integrator). Base: the audited text `constructor_P2.md`, md5 c442b7f11aa2d5d975b7b93aef23d64f. The fixes F1 to F6 of the hostile audit are carried out at the places marked [F1] … [F6]; the numbers of the theorems are those of the base. Theorems 1 to 4 are also in the first text (`constructor_P_v2.md`) and, except Theorem 2 and Theorem 4(c), in the paper `heat-smoothing-duality-functional`. New are Proposition 6, Theorems 7 to 9, Proposition 10 and Lemma 11.

**Status.** All theorems, propositions and lemmas are proved below; hostile audit VALID (fixes F1 to F6), blind reconstruction PROVED (S1, S6 at level 2, all others at level 1), see `AUDIT.md`, part P2. **The conjecture of Mendel and Naor is NOT proved.** [F2] Conjecture 5 of the base (convexity of M_f for every real f) is FALSE for every 0 < α < 1, by Proposition 6; so the hypothesis of Theorem 3 does not hold for all f, and the implication gives nothing for the conjecture. Theorems 8 and 9 are implications: whether the functions that they need exist for all levels is open.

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

*Step 1: 𝐇 is subharmonic in Re z > 0.* Let Φ(U) be smooth on [0,∞), Φ(0) = 0, and let Φ and its derivatives up to the order 4 grow at most polynomially [F6]. Let F(z) = ∬Φ(|𝓡|²)γ_σ, q = Σ_j(∂_{ζ_j}𝓡)² (holomorphic). Claim:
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

*Meaning for N213* [F6: heuristic, from the notes, not proved and not checked]. Let f_α = R|R|^{−α} and let 𝒱(α) be the logarithm of the best constant in the duality scheme of the notes (39.4). 𝒱'(0) = ½(S_0−∫S_τdω)+O(σk): so to first order in p−2 there is no logarithmic loss and the constant is the sharp one, k_p ≥ (1−(p−2)+o(p−2))d in flat space (compare Theorem 2).

---------------------------------------------------------------------------------------------------
## 2. Upper bound for the constant in flat space

**Theorem 2.** Let 2 < p < ∞, δ > 0. There are n ≥ 2 [F6] and a real f ∈ 𝒮(ℝ^n), f ≠ 0, with f̂ = 0 on {|ξ| < 1} and
   (p−1)∫|f|^{p−2}|∇f|²dx = ∫|f|^{p−2}f(−Δf)dx ≤ (1/(p−1)+δ)∫|f|^p dx.
(On the cube and in Gauss space the best possible constant is at most 2/p: [Cort26, Theorem 5]. 1/(p−1) < 2/p for p > 2.)

**Lemma 2.1.** Let G ∈ L^{p'}(ℝ^n) have spectrum in {|ξ| ≤ 1}, m = (n−1)/p' > 0, 0 < δ_2 < 1. Then ∫_{|x| ≤ (1−δ_2)m}|G|^{p'} ≤ C_p·m·e^{−p'κm}∫|G|^{p'}, κ = κ(δ_2) > 0.
*Proof.* G extends to an entire function with |G(x+iy)| ≤ C e^{|y|}. For a.e. θ ∈ S^{n−1} put g(z) = G(zθ), z ∈ ℂ, and v(z) = log|g(z)|+m log|z|. v is subharmonic on ℂ, v(z) ≤ |Im z|+m log|z|+C, and M := ∫_ℝe^{p'v(t)}dt = ∫_ℝ|t|^{n−1}|G(tθ)|^{p'}dt < ∞.
[F1] Let w = v−Im z in the upper half plane; w is subharmonic, w ≤ m log⁺|z|+C, and v(t) ≤ m log⁺|t|+C on ℝ. For A > 0 let h_A be the Poisson integral of the continuous function max(v,−A) (it converges, since log(2+|t|)/(1+t²) is integrable); h_A ≥ −A. Then w−h_A is subharmonic, its upper limits at real points are ≤ 0, and w−h_A ≤ m log⁺|z|+C+A = o(|z|). By the Phragmén–Lindelöf principle w ≤ h_A. Let A → ∞: w ≤ P[v], and by Jensen's inequality e^{p'w} ≤ P[e^{p'v}]. So ∫e^{p'v(t+is)}dt ≤ e^{p'|s|}M, and by the mean value property on discs of radius 1, v ≤ C_p+(1/p')log M =: C_2 on ℝ. Again by Phragmén–Lindelöf v(z) ≤ |Im z|+C_2 on ℂ.
Let D = ℂ∖{x ∈ ℝ: |x| ≥ m}, U_m(z) = Re √(m²−z²) − m log|(m+√(m²−z²))/z|, where √(m²−z²) is the branch in D that is positive on (−m,m). U_m is harmonic in D∖{0}, U_m = m log|z|+O(1) at 0, U_m = 0 on ∂D, U_m ≥ |Im z|−C at ∞. So v−C_2−U_m is subharmonic in D∖{0}, bounded above, with boundary values ≤ 0; {0} is removable; hence v ≤ C_2+U_m in D.
On (0,m): U_m(x) = √(m²−x²)−m arccosh(m/x) = −m(arccosh(1/s)−√(1−s²)), s = x/m, which is < 0 and increasing in x. So |x|^{n−1}|G(xθ)|^{p'} ≤ C_pM e^{−p'κm} for |x| ≤ (1−δ_2)m. Integrate over x and θ. ∎

*Proof of Theorem 2.* Let 0 < δ_1 < 1/4, ϱ = (1−2δ_1)m, L = √n, χ ∈ C_c^∞((−1,1)), χ ≥ 0, χ^{p/2} smooth, χ ≠ 0, and F(x) = |x|^{−(n−1)/p}χ((|x|−ϱ)/L). With ω = |S^{n−1}|: ∫|F|^p = ωL∫χ^p and
   (p−1)∫|F|^{p−2}|∇F|² = (p−1)ω∫χ^{p−2}[χ'/L−((n−1)/(pr))χ]²dr,  (n−1)/(pr) = p'/(p(1−2δ_1))+O(n^{−1/2}).
Since p'/p = 1/(p−1), the quotient tends to 1/((p−1)(1−2δ_1)²) as n → ∞. For large n supp F ⊂ {|x| ≤ (1−δ_1)m}.
Let X be the closure in L^p of {h ∈ 𝒮 : ĥ = 0 on |ξ| < 1}. Its annihilator in L^{p'} consists of functions with spectrum in {|ξ| ≤ 1}. By Hahn–Banach and Lemma 2.1 dist_{L^p}(F,X) ≤ ε_n‖F‖_p, ε_n ≤ C_n-polynomial·e^{−κm}. Take h ∈ 𝒮, ĥ = 0 on |ξ| < 1, ‖F−h‖_p ≤ 2ε_n‖F‖_p, and f = Re e^{sΔ}h with s = ε_n.
Then ‖f−F‖_p+‖∇(f−F)‖_p ≤ C_n(1+s^{−1/2})ε_n‖F‖_p+C_ns‖F‖_p with C_n polynomial in n (the derivatives of F of order ≤ 3 are ≤ poly(n)‖F‖_p in L^p). This tends to 0 relative to ‖F‖_p, and the two integrals of the theorem are continuous in W^{1,p}. ∎

*Remarks* [F6: from the notes, not proved here and not checked]. (a) The same lemma applied to ∫_{S^{n−1}}g(θ)G(rθ)dθ, g ⊥ polynomials of degree < l on the sphere (zero of order m+l at r = 0) shows: f_0(r)g(θ) with supp f_0 ⊂ [0,(1−δ)(m+l)] is e^{−cn}-close to X. Combining such functions on spheres, in Gauss space and in flat space never improves the constants 1/(p−1) (flat) and 2/p (Gauss, cube): the recursions are exactly neutral for p > 2 (notes 45.6).
(b) For p < 2 the analogous relations contradict each other; this is the mechanism of [HI26].

---------------------------------------------------------------------------------------------------
## 3. A convexity statement that would imply the conjecture with the best constant, and why it is false [F2]

For a finite set X with a probability measure, a symmetric Markov semigroup P_σ = e^{−σN} on it, a real function f ≠ 0 and 0 ≤ α ≤ 1 put
   M_f(σ) = log sup{E f·(P_σu)^α·P_σv : u ≥ 0, ‖u‖_2 = ‖v‖_2 = 1} = log sup_{u≥0,‖u‖_2=1}‖P_σ(f(P_σu)^α)‖_2.

**Theorem 3.** Let X = {−1,1}^n, N as above, p > 2, α = 1−2/p.
(a) M_f(0) = log‖f‖_p. If f ∈ T_d, then M_f(σ) ≤ −dσ+C(n,f) for σ ≥ σ(n).
(b) Suppose that for some f ∈ T_d the function M_f is convex on [0,∞). Then for R = |f|^{p/2}sgn f
      (SC)  E RNR+α·E|R|N|R| ≥ d·E R²,   and   E|f|^{p−2}fNf ≥ (2/p)d·E|f|^p.
So convexity of M_f for all n and all f ∈ T_d would give ‖P_tf‖_p ≤ e^{−(2/p)dt}‖f‖_p on T_d; the constant 2/p is optimal [Cort26, Theorem 5]. [F2] By Proposition 6 below this convexity does not hold for all f. What remains is the implication (SC) ⇒ E|f|^{p−2}fNf ≥ (2/p)d·E|f|^p. (SC) is true for d = 1 (`targets/heat-smoothing-9`) and open for d ≥ 2.
*Proof.* (a) Hölder gives E f u^αv ≤ ‖f‖_p‖u‖_2^α‖v‖_2, with equality for u = |R|/‖R‖_2, v = R/‖R‖_2 (f = R|R|^{−α}). Let u ≥ 0, ‖u‖_2 = 1, a = E u > 0 (a ≥ 2^{−n/2}), ρ = e^{−σ}. P_σu = a(1+Σ_{S≠∅}ρ^{|S|}c_SW_S), |c_S| ≤ 1. For ρ ≤ r_n the sum is ≤ ½ in absolute value, so (P_σu)^αP_σv is a power series in ρ, convergent for |ρ| ≤ r_n, uniformly bounded there, whose ρ^l-coefficient is a polynomial in x of degree ≤ l. The coefficients with l < d are orthogonal to f. Hence E f(P_σu)^αP_σv = O_{n,f}(ρ^d) uniformly in u, v.
(b) A convex function with M_f(σ) ≤ −dσ+C satisfies M_f(σ) ≤ M_f(0)−dσ. Normalize ‖R‖_2 = 1, so ‖f‖_p = 1, and insert u = |R|, v = R: −dσ ≥ log E f(P_σ|R|)^αP_σR = −σ(α<|R|,N|R|>+<R,NR>)+O(σ²); let σ → 0.
Second inequality: E gNh = ¼ΣE(g(x)−g(x^i))(h(x)−h(x^i)), so it is enough to compare on an edge with values f = a, b. Same sign: (a−b)(a^{p−1}−b^{p−1}) ≥ (4(p−1)/p²)(a^{p/2}−b^{p/2})², and 4(p−1)/p² = (2/p)(1+α). Opposite signs, a, b ≥ 0 moduli, A = a^{p/2}, B = b^{p/2}:
(a+b)(a^{p−1}+b^{p−1}) = A²+B²+ab(a^{p−2}+b^{p−2}) ≥ A²+B²+2AB, while (2/p)[(A+B)²+α(A−B)²] = (4(p−1)/p²)(A²+B²)+(8/p²)AB. The difference is ≥ ((p−2)²/p²)(A²+B²)+(2−8/p²)AB ≥ 0. ∎

### Proposition 6: M_f is not convex in general (0 < α < 1)

**Proposition 6.** Let p > 2, α = 1−2/p. There are n and a real f on {−1,1}^n for which M_f is not convex on [0,∞).
*Proof.* By Theorem 3(a) convexity of M_f for f ∈ T_d gives M_f(T) ≤ log‖f‖_p−dT for all T > 0. By the central limit theorem (f = Σ_k c_kK_k(x), K_k normalised Krawtchouk polynomials in Σx_j/√n, n → ∞, with fixed finitely many coefficients; test functions u(Σx_j/√n); [F6] u = cosh is not bounded, but the exponential moments of Σx_j/√n converge, and this is enough) it is enough to violate this inequality in Gauss space on ℝ, for one T and one polynomial f ∈ T_d; by approximation f may be a function in L^p(γ) with Hermite expansion starting at level d.
Let T > 0, β > 0, b = e^{−T}β, u = c cosh(βx), ‖u‖_2 = 1; P_Tu = c'cosh(bx), c' = c'(β,T) > 0. For ξ > 0 let h_ξ = cos(ξx), f = h_ξ−(part of h_ξ of level < d), d = θξ². The component of level k has L^p norm ≤ C e^{−ξ²/2}ξ^k(p−1)^{k/2}/√k!; so for θ = θ_p small ‖f−h_ξ‖_p ≤ e^{−c_pξ²}.
Hence M_f(T)−log‖f‖_p ≥ log|E f(P_Tu)^α|−O(1) ≥ log|∫cos(ξx)(c'cosh(bx))^αdγ − O(e^{−c_pξ²})|−O(1).
cosh(bz)^α is analytic in |Im z| < π/2b and has branch points ±iπ/2b with a singularity (π/2−b|Im z|)^α, not removable because 0 < α < 1 is not an integer. Shifting the contour to Im z = π/2b+0 except around the cut above iπ/2b (further branch points at 3π/2b, …) gives |∫cos(ξx)cosh(bx)^αdγ| = C_{α,b}ξ^{−1−α}e^{−πξ/2b}(1+o(1)), C_{α,b} ≠ 0 (ξ → ∞).
So M_f(T)−log‖f‖_p ≥ −(π/2b)√(d/θ_p)−O_{T,β}(log d), which is larger than −dT for large d. ∎
*Numbers* (lower bounds for M_f(T)−log‖f‖_p, against −dT): p = 4: d = 16, T = .8: −11.88 (−12.8); d = 40, T = .8: −17.7 (−32); d = 60, T = .8: −20.2 (−48). p = 3: d = 40: −14.3 (−32). p = 2.5: d = 16: −8.74 (−12.8). p = 6: d = 40: −20.8 (−32).
*Consequence.* A functional that contains (P_σu)^α cannot have the decay e^{−cdσ} on T_d at times σ ≍ 1; functionals that are linear in every smoothed factor (dual norms over holomorphic functions, `heat-smoothing-7W/constructor_W.md`; ‖P_σM_fP_{λσ}‖_{q→2}, `heat-smoothing-7V/constructor_V.md`) do not have this defect. The inequality (SC) is not touched. (Shorter examples, with f = x_1⋯x_m: Proposition C in `constructor_P_v2.md`.)
*A weaker statement with errors is false, too* [F2]. In the base it was said to be enough that 2M_f(σ) ≤ M_f(0)+M_f(2σ)+C·2^{i(1−ε)} for σ = 2^ic/k, k = the p-energy of f. Let f be the function above and D(σ) = (M_f(σ)−M_f(0))/σ. As f differs from cos(ξx) by O(e^{−cξ²}), together with its derivative, its p-energy k is comparable with ξ², that is, with d. Take T = 2^ic/k in [1/2,1]. The inequality with errors gives D(σ) ≤ D(2σ)+(Ck/2c)2^{−iε}, and D(σ) tends to a value ≤ −d as σ → ∞ (Theorem 3(a)). Summation over the scales ≥ T gives D(T) ≤ −d+C'''d^{1−ε}. But D(T) ≥ −C_Td^{1/2}. This is a contradiction for large d. ∎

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
So for small σ the maximizer is unique up to scaling, near (r,sr) and smooth in σ, by the implicit function theorem and compactness. [F3] The quotient is invariant under scaling of u and v, so we may assume ⟨ξ⟩ = ⟨ζ⟩ = 0. Put u = r(1+σξ), v = sr(1+σζ), A = Nr/r, B = sN(sr)/r, N_s = sNs, ⟨·⟩ = E r²·. Using E(Nr)² = ⟨A²⟩, E r²·N(rξ)/r = ⟨Aξ⟩ and the same for N_s:
 log[E f(P_σu)^αP_σv/(‖u‖^α‖v‖)] = −σ⟨αA+B⟩+σ²{⟨αA²+B²−(α/2)(ξ+A)²−½(ζ+B)²−(α(1−α)/2)(ξ−A)²+α(ξ−A)(ζ−B)⟩−½⟨αA+B⟩²}+O(σ³).
The mean values of A, B cancel in the braces. Maximizing over ζ and then over ξ gives σ²⟨(𝓔−⟨𝓔⟩)²⟩/(1−α).
(c) If 𝓔 = αA+B ≡ e, the maximizing ξ, ζ of (b) are constants, so u_σ = r+O(σ²), v_σ = sr+O(σ²) after scaling, and M_f(σ) = log E r²(P_σr/r)^α(sP_σ(sr)/r)+O(σ⁴). With A_j = N^jr/r, B_j = N_s^jr/r the logarithm of the product under E r² is
 −σe+½σ²[α(A_2−A²)+(B_2−B²)]+σ³[α(−A_3/6+AA_2/2−A³/3)+(−B_3/6+BB_2/2−B³/3)]+O(σ⁴).
⟨A_2⟩ = ⟨A²⟩, ⟨B_2⟩ = ⟨B²⟩, ⟨A_3⟩ = ⟨AA_2⟩, ⟨B_3⟩ = ⟨BB_2⟩. So the coefficient of σ³ in M_f is ⅓{α(⟨AA_2⟩−⟨A³⟩)+⟨BB_2⟩−⟨B³⟩}. Now ⟨AA_2⟩−⟨A³⟩ = E(rA)(N−Nr/r)(rA) = ½Σπ(x)J(x,y)r(x)r(y)(A(x)−A(y))² (ground state substitution), and for N_s, whose off-diagonal entries are −J(x,y)s(x)s(y), ⟨BB_2⟩−⟨B³⟩ = ½ΣπJ r r s s (B(x)−B(y))².
B = e−αA gives (B(x)−B(y))² = α²(A(x)−A(y))². The sum is (α/6)ΣπJ r r(1+αss)(A(x)−A(y))², times 3! = 6. ∎

*Remark (second order near sign functions).* Let f_0 = ±1, Nf_0 = lf_0, N = 𝖫_s+𝖫_o (jumps between equal and opposite signs). Then M_{f_0}(σ) = −lσ as long as (1,f_0) is the maximizer, and for f = f_0(1+εg), E g = 0, on this branch
M_f(σ) = −lσ+ε²⟨g,(Q(σ)^{−1}−½)g⟩+O(ε³), Q = (1−α)+α tanh σ(𝖫_s+𝖫_o)+tanh σ(𝖫_s−𝖫_o) (notes 48.5). The local branch can be non-convex when Q is nearly singular, also while (1,f_0) is still the global maximizer (first hostile audit, `code_audit_P/chain_p4.py`).

---------------------------------------------------------------------------------------------------
## 5. The former Conjecture 5 [F2]
The base had the conjecture that M_f is convex for every finite X, every generator N of a symmetric Markov semigroup, every real f and 0 ≤ α ≤ 1, with a table of numerical tests. For 0 < α < 1 it is false (Proposition 6); for α = 1 it is false on {−1,1}² (first hostile audit, 1.7; one reader). The tests used at most 6 variables, or symmetric functions near u = 1, and did not see the failure; so the table is left out.
Tests that concern (SC), which is not refuted: on {−1,1}^n, n ≤ 6, all d < n, p = 2.2, 3, 4, 8, minimization over f: the minimum of the quotient is 1.000000 (characters), never less (`code_P/test_SC.py`); symmetric f, n ≤ 64: between 1.04 and 1.74 (`code_P/test_SC_sym.py`). This is numerical evidence only.

## 5b. References
[HI26] S. Heilman, P. Ivanisvili, note of 18 November 2026, as quoted in the sheet. [Cort26] B. Cortooms, preprint, version 2 of 17 December 2026, as quoted in the sheet. Costa, M. H. M.: A new entropy power inequality, IEEE Trans. Inform. Theory 31 (1985), 751–760.
[F6] *Related work named by the hostile audit (its Section 6).* Theorem 1: the density for real z is the Husimi density and its entropy a Wehrl entropy; for means of entropies over rotated quadratures only lower bounds were found (V. I. Man'ko and coauthors, arXiv:1208.5695, after Hirschman and Beckner). Theorem 4(a): log-convexity for positive kernels, J. F. C. Kingman (1961), T. Kato (1982). Theorem 7: the embedding is known, F. Lust-Piquard, J. Funct. Anal. 155 (1998), 263–285, Section 2; L. Ben Efraim and F. Lust-Piquard, Probab. Theory Related Fields 141 (2008), 569–602, Sections 2.1, 2.2; in the language of cocycles M. Junge, T. Mei, J. Parcet, Geom. Funct. Anal. 24 (2014), 1913–1980. Theorems 8, 9: certificates of the form "sum of hermitian squares modulo commutators", compare I. Klep, M. Schweighofer, Adv. Math. 217 (2008), 1816–1837. Lemma in Proposition 10: compare K.-H. Neeb, arXiv:1002.4792. These data were taken from the audit report.

## 5c. Hardest steps for an auditor
1. (1.3): the replacement ¼Δ_η ≡ −Σ∂_{ζ̄_j}² under the integral, and the convergence F_ε → 𝐇.
2. Theorem 1, step 2: lower bound for 𝐄 and the minimum principle in the half plane.
3. Lemma 2.1: the comparison function U_m and the removable singularity at 0; Theorem 2: W^{1,p}-approximation.
4. Theorem 3(a): uniformity in u, v of the power series in ρ.
5. Theorem 4(b), (c): the expansions; 4(a): the sub-mean value argument.

---------------------------------------------------------------------------------------------------
## 6. The cube is a special case of matrix-valued flat space (added 30 December, 13:00 PT)

Notation. M_L = complex L×L matrices, tr = normalised trace, 𝕋 = ℝ/2πℤ. For a trigonometric polynomial F: 𝕋^n → M_L, F(y) = Σ_{ξ∈ℤ^n}F̂(ξ)e^{iξ·y}: ‖F‖_p^p = ∫tr|F(y)|^pdy (normalised Haar measure), spec F = {ξ : F̂(ξ) ≠ 0}, −Δ = −Σ∂_{y_j}².

**Theorem 7.** Let p ≥ 1, X(y) = [[0,e^{iy}],[e^{−iy},0]] and, for f: {−1,1}^n → ℂ, F(y) = Σ_Sf̂(S)⊗_jX(y_j)^{1_{j∈S}} ∈ M_{2^n}. Then
 (a) F is a *-homomorphism in f, F(y) is normal, its eigenvalues are the numbers f(x), x ∈ {−1,1}^n, each once; so tr|F(y)|^p = E|f|^p for every y;
 (b) −ΔF is the function that belongs to Nf, e^{tΔ}F the one that belongs to P_tf;
 (c) if f̂(S) = 0 for |S| < d, then |ξ|² ≥ d on spec F.
Consequently, if for some p > 2 and c > 0 the inequality ‖e^{tΔ}F‖_p ≤ e^{−ctd}‖F‖_p (t ≥ 0) holds for all L, n, d and all F: 𝕋^n → M_L with |ξ|² ≥ d on spec F, then ‖P_tf‖_p ≤ e^{−ctd}‖f‖_p for all f on {−1,1}^n with f̂(S) = 0 for |S| < d, all n.
*Proof.* X(y)² = 1, X(y)* = X(y), so x_j ↦ X(y_j) in the j-th tensor factor (1 elsewhere) are commuting self-adjoint unitaries, and F(y) = f(X(y_1),…,X(y_n)) in the sense of the functional calculus; f ↦ F(y) is a *-homomorphism. X(y) has the eigenvalues 1 and −1 once each, so the joint spectrum is {−1,1}^n with multiplicity one. This is (a). X(y) = e^{iy}e_{12}+e^{−iy}e_{21}, hence ⊗_{j∈S}X(y_j) = Σ_{ε∈{±1}^S}e^{iε·y}(…), all frequencies satisfy |ξ|² = |S|. This gives (b), (c). ∎

*Remarks.* (i) For scalar and for Hilbert space valued F the hypothesis is Line W's theorem, c = 1/(p−1). For matrix values it is open. (ii) [F6] The embedding is not new, see the references in Section 5b. This is the case G = ℤ_2^n of the well known trace preserving embedding λ_g ↦ e^{i⟨b(g),·⟩}⋊λ_g for a cocycle b with |b(g)|² = ψ(g) (used in the theory of Fourier multipliers on group algebras); only the case above is used here. (iii) The literal extension of W's convexity to matrix values is false (notes 56.9; not checked). (iv) Shorter proof of (a): F(y) = D(y)F(0)D(y)* with D(y) = ⊗_jdiag(e^{iy_j},1), and F(0) is the matrix of the multiplication by f in the Walsh basis (hostile audit, D2). Only functions F of this special form are needed for the cube.

---------------------------------------------------------------------------------------------------
## 7. p = 4: two planar channels, and a reduction to two functions of four variables

Let 𝒮 ⊂ (0,∞) (levels). For φ: 𝒮⁴ → ℝ put φ'(s_1,s_2,s_3,s_4) = φ(s_2,s_3,s_4,s_1). A function φ is read as a kernel on pairs, φ(p,q), p = (s_1,s_2), q = (s_4,s_3). σ_p = s_1+s_2, δ_p = (s_1−s_2)/2, δ_q = (s_4−s_3)/2. For u > 0 let 𝒫_u = {(s_1,s_2) ∈ 𝒮² : δ_p² ≤ u(σ_p/2−u/4)}.

**Theorem 8 (flat space, any matrix size).** Let c > 0 and let a, β: 𝒮⁴ → ℝ satisfy, with S = s_1+s_2+s_3+s_4:
 (0) a and β are invariant under (s_1,s_2,s_3,s_4) → (s_4,s_3,s_2,s_1) and (s_2,s_1,s_4,s_3) (so β'' = β, since the double shift is the product of the two [F6]); a+a' = S/2−2c;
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

**What is numerical** [F4: the values of the base were corrected by the hostile auditor with his own programs; 300 bits, solutions tested again with separate code; `code_audit_P2/`]. Optimal c for finite sets 𝒮 of levels:

| Theorem | set 𝒮 | value | value in the base |
|---|---|---|---|
| 8 | {1, 1.5, 2} | c ≤ .525246 | .52553 |
| 8 | {1, 1.25, 1.5, 2} | c ≤ .464714 | .46629 |
| 8 | {1, 1.25, 1.5, 1.75, 2} | c ≤ .440751 | .44313 |
| 8 | {1, 1.5, 2, 3, 4} | c ≤ .510510 | .51053 |
| 9 | {1,…,k} and {2,…,k}, k ≤ 8 | c = d = min 𝒮 (k = 7, 8 in double precision) | the same for {1,…,5}, {1,…,6}, {2,…,5} |
| 9 | {4,…,7} | c/d = .997817 | .99782 |
| 9 | {4,…,8} | c/d = .987693 | .98736 |
| 9 | {8,10,12,14} | c/d = .873031 | .87201 |
| 9 | {8,10,12,14,16} | c/d = .855440 | .85435 |

The four values of the base for Theorem 8 are too large: the hypothesis is required for every u > 0, and the base had sampled u. The explicit β of the base, β = ½+μ(s_1−s_2)(s_4−s_3)/((s_1+s_2)(s_3+s_4)), is not a pattern: it gives c = 1 for {1,…,6} for all tested μ from .5 to 1.0, but it fails for {1,…,10} for all tested μ and gives at most c/d = .896 for {2,…,7}.
*What the numbers say.* c = d is reached for small sets of consecutive levels, but c/d decreases when more levels lie in a fixed ratio, and near s = 1 the local values go down with the order (Section 8). No lower bound that is uniform in the number of levels is known, not even numerically. So one cannot say that the reduction is likely to succeed.
*A stronger form (hostile audit, D1; derived again by the integrator).* In Theorem 8 one may add a third function γ with the symmetries of (0) and γ+γ' = 0, and use G = a+β'u−βv+γuv: replace β by b_u = β−uγ in the part that comes from v, that is, require b_u ⪰ 0 and a+uβ'−½(S−u)b_u+(2/u)b_uδ_pδ_q ⪰ 0 on 𝒫_u for every u > 0, and a−½βS ⪰ 0 on {(s,s)}. The proof is the same, since (γ+γ')uv = 0. The same works in Theorem 9. If two functions do not exist for all levels ≥ 1, this does not refute the matrix inequality: more general polynomials in u and v can be used.
**Open.** Existence of a, β for 𝒮 = [1,∞) with c > 0. (By Theorem 2 necessarily c ≤ 1/3.) This would settle p = 4 on the cube, by Theorem 7.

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

*Numerical upper bounds for ANALYTIC certificates* [F5]. (`code_P2/taylor.py`, `taylor2.py`; multiprecision; reproduced by the hostile auditor for m = 2, 3.) Near s = 1 the conditions of Proposition 10 say that the Taylor matrices of β and of the kernel in (2) are positive semidefinite for all u > 0. Truncation at degree < m in each variable gives the upper bounds c ≤ .3907, .3632, .3110, .2946, .2712 (m = 2, 3, 4, 5, 6; violations ≤ 2e−12). They are valid only for functions a, β that are real-analytic on (s_0,∞)⁴, because only then Proposition 10 gives the conditions for all u > 0.
For functions that are only smooth near s = 1 one has the conditions for 0 < u < 4, and the bounds are .4590, .3988, .3531, .3239 (m = 2, 3, 4, 5; hostile auditor). For arbitrary certificates the proved bound is c ≤ 1/3 (Theorem 2), and the best local value is .3239. Whether the bounds stay positive as m → ∞ is open.
