Curated by Paata Ivanisvili

# N027 (b), exact function: statements for a blind reconstruction (constructor A)

Setting and claims only; no proofs. Try to prove or to disprove each claim.

## Setting

d ≥ 1, I a cube in ℝ^d, 𝒟(I) its dyadic subcubes (every J has 2^d children). Step functions φ, ω > 0; |ε_J| ≤ 1; ψ = x₂+Σ_Jε_JΔ_Jφ, Δ_Jφ = Σ_{J′}(⟨φ⟩_{J′}−⟨φ⟩_J)1_{J′}; [ω] = max_J⟨ω⟩_J/min_Jω. For x ∈ Ω = {x₃ ≥ |x₁|x₅, 0 < x₅ ≤ x₄ ≤ Qx₅}

𝐁^{(d)}_Q(x) = sup{ |I|⁻¹ω{ψ ≥ 0} : ⟨φ⟩ = x₁, ⟨|φ|ω⟩ = x₃, ⟨ω⟩ = x₄, min ω = x₅, [ω] ≤ Q }.

𝐁\*_Q: the same for arbitrary finite trees (a node has finitely many children with arbitrary probabilities; averages are conditional expectations; the A₁ condition is E[ω|J] ≤ Q min_Jω for every node). 𝐁 stands for any of these functions. C^{(d)}(Q), C\*(Q) = sup{|x₂|𝐁(x)/x₃ : x₂ < 0}; C(Q) = C^{(1)}(Q); κ = 1−1/Q.

V(x,y,w,m) = sup{ E[ω1_{ψ≥0}]−E[|φ|ω] : Eφ = x, ψ₀ = y, Eω = w, min ω = m } = mU(x,y,w/m). Coordinates a = −(y+x), b = x−y.

## Claims

**1.** Let β(x) = 1 if x₃+x₂x₅ ≥ 0, β(x) = 1−(x₃/x₅+x₂)²/(x₂²−x₁²) if x₃+x₂x₅ < 0. For all classes:
(a) 𝐁(x) ≤ x₄−x₅(1−β(x)), with equality iff x₄ ≤ x₅(1+(Q−1)β(x)).
(b) 𝐁(x) ≥ Qx₅β(x) if x₄ ≥ x₅(1+(Q−1)β(x)).
(c) If x₃ = |x₁|x₅, then 𝐁(x) = min{x₄−x₅(1−β(x)), Qx₅β(x)}.
(d) If x₃ > |x₁|x₅ and x₄ > x₅(1+(Q−1)β(x)), then 𝐁(x) > Qx₅β(x).

**2.** (Dyadic cubes, Q → 1; the source is d = 1.) (a) For d = 1, Q > 1, n ≥ 1, E = (1+(Q−1)/(2Q))^n−1: C(Q) ≥ 2Q(1+E²/(4(1+E)(1+2^{n−1}E))). So C(Q) > 2Q for all Q > 1.
(b) C(Q) = 2Q+(1/6+o(1))(Q−1)²log₂²(1/(Q−1)) as Q → 1+. For every d ≥ 1 lim_{Q→1+}(C^{(d)}(Q)−2Q)/((Q−1)²log²(1/(Q−1))) = K_d²/6, K_d = (2^d−1)/(d log 2).
(c) Let δ = K_dκlog(1/κ), 0 ≤ u ≤ 1, ν ∈ ℝ, a = 2Q(1−u), b = 2Q(1+δν). As Q → 1+ U^{(d)}(a,b,Q)/Q = −δuν+δ²F\*(u,ν)+o(δ²), where with s = (2ν)^{1/2} for ν ≥ 0: F\* = (u−u⁴)/12−u(1−u)ν for 2ν ≤ u²; F\* = (u/12)(1−s)³(1+3s)−(1−u)ν² for u ≤ s ≤ 1; F\* = −(1−u)ν² for s ≥ 1.
(b), (c) hold for |ε_J| ≤ 1 and for multipliers ±1.

**3.** (Arbitrary trees.) (0) There is a unique continuous nondecreasing r: [0,Q) → [0,∞), r = 0 on [0,1], with ∫₀^m dm′/(r(1+κm)−r(m′)) = ½ for 0 < m < Q; it is bounded. Let c\* = lim_{u→Q}r(u); A = the inverse of r on [1,Q), A(0) = 1; τ = (A−1)/κ; a(t) = r(1+κt); M(b) = τ(b) for 0 < b < c\*, M(b) = Q for b ≥ c\*; ℓ(m) = r(1+κm)−r(m). For 0 ≤ a ≤ b, a < c\*, n = A(a):
S(a,b) = 1−∫₀^n dm′/(b−r(m′)) if n ≤ M(b),  S(a,b) = ½−∫_{M(b)}^n (b−r(m′))dm′/ℓ(m′)² if n ≥ M(b),
h(a,b) = h(b,a) = ∫₀^aS(a′,b)da′. For 0 ≤ t < Q, α = a(t), 0 ≤ a ≤ b: H_t(a,b) = h(a,b) if a ≤ α, H_t(a,b) = h(α,b)+(a−α)S(α,b) if a ≥ α; symmetric; H_Q = lim H_t.
(a) U\*(z,s) = s−|x| if min(a,b) ≤ 0, and U\*(a,b,s) = s−(a+b)/2+min_{0≤t≤Q}[t(1−s/Q)+H_t(a,b)] for a,b > 0, 1 ≤ s ≤ Q; the same for multipliers ±1.
(b) C\*(Q) = c\*.
(c) On the segments in the planes b = const from (α,b,Q), 0 ≤ α < b, to (b,b,1) (if A(α) ≤ M(b)) or to (b,b,Q−(Q−1)(b−α)²/ℓ(A(α))²) (if A(α) ≥ M(b)) U\* is affine.

**4.** (a) 2Q log Q ≤ C\*(Q) ≤ 2Qa²/(a−1) for Q > 1 and every a > 1 with Σ_{n≥1}κ^n/(n−1/a) ≤ a. (b) C\*(Q) = 2Q log Q+o(Q) as Q → ∞. (c) C\*(Q) = 2Q+(2+o(1))(Q−1)log(1/(Q−1)) as Q → 1+.

**5.** 𝐁^{(d)}_Q ≤ 𝐁\*_Q; 𝐁^{(d)}_Q ↑ 𝐁\*_Q for x₃ > |x₁|x₅ and C^{(d)}(Q) ↑ C\*(Q) as d → ∞. For every Q > 1 and every d C^{(d)}(Q) < C\*(Q), and U^{(d)}(a,b,Q) < U\*(a,b,Q) if b > 2, 0 < a ≤ b, a < c\*.

**6.** (d = 1, multipliers ±1, U = U^{(1)}, g = U(·,Q).) Let W_p(z) = max_{1≤s≤Q}(U(z,s)−ps), 0 ≤ p ≤ 1. Then U(z,s) = min_p(W_p(z)+ps); W_p is the least function that is concave in a and in b, equal to Q(1−p)−|x| for min(a,b) ≤ 0, ≥ g−pQ everywhere and ≥ −p on the ray {a = b ≥ 2}; and g is the least function with g = Q−|x| for min(a,b) ≤ 0, concave in a and in b, such that 2g(P) ≥ 2g(P₊)+W_{g(P₊)/Q}(P₋) whenever P = ½(P₊+P₋), P_± lie on a coordinate line and g(P₊) ≥ 0.

**7.** Let U^{loc} be the least function U on ℝ²×[1,Q] (variables z = (a,b), s; x = (b−a)/2, y = −(a+b)/2) such that (i) U is concave on segments whose z-direction satisfies da·db ≤ 0 (also with constant z), (ii) U(z,s)/s does not decrease in s, (iii) U(z,1) ≥ 1_{y≥0}−|x|. Let C^{loc}(Q) = inf{c > 0 : U^{loc}(0,−c,Q) = 0} (here (0,−c) = (x,y)). Then U^{loc} ≤ U^{(d)} ≤ U\*; for every Q > 1 U^{loc}(a,b,Q) < U^{(d)}(a,b,Q) for 0 < 4a < b ≤ 1; 2Q < C^{loc}(Q) ≤ C(Q), lim_{Q→1+}(C^{loc}(Q)−2Q)/((Q−1)²log²(1/(Q−1))) = 1/6 and lim_{Q→∞}C^{loc}(Q)/(Q log Q) = 1/2. So C^{loc}(Q) < C(Q) for Q close to 1 and for large Q. (It may be used that C(Q)/(Q log Q) → 4/(8−e).)

**8.** For d ≥ 2 let θ_d ∈ (1,2) be the root of (θ/2)e^{2/θ−1} = 1/(1−2^{−d}). Then C^{(d)}(Q)/(Q log Q) → θ_d as Q → ∞ (|ε_J| ≤ 1). (The proof for d = 1, where the limit is 4/(8−e), is in `targets/weak-type-supersolution/constructor_A_asymptotics.md`; its general lemmas may be used.)

**9.** Let d ≥ 1, Q > 1, b_n = 2(1−2^{−d})^n, and let q_d be continuous on [0,b₁], affine on every interval [b_{n+1},b_n], q_d(0) = 0, q_d(b_n) = (b_n/16)(1+1/n) for n = 1, 2, 3, …
(a) For a → 0+ the quotient a^{−2}[Q−(a+b)/2+ab/4−U^{(d)}(a,b,Q)] tends to κq_d(b) for 0 < b ≤ b₁ and to ∞ for b₁ < b ≤ 2. (For U\* the limit is κb/16, for U^{loc} it is ∞.)
(b) For 0 < f < 1−2^{−d}, a → 0+: 𝐁^{(d)}_Q(1,−1−a,1+(1−f)a,Q,1) = Q−f²a/(2+a)−κf²q_d(2f)a²+o(a²).
(c) For no d and no Q > 1 the function 𝐁^{(d)}_Q is definable in an o-minimal expansion of the real field (so it is not given by finitely many formulas with algebraic functions, exp, log, real-analytic functions on compact boxes, integrals of such functions, or solutions of first-order ordinary differential equations with such right-hand sides). For every Q > 1 the functions U^{loc}, U^{(1)}, U^{(2)}, …, U\* are pairwise different. (a)–(c) hold for |ε_J| ≤ 1 and for multipliers ±1.
