Curated by Paata Ivanisvili

# N027 (b): the exact Bellman function 𝐁_Q of the weighted weak-type (1,1) problem (constructor A)

**Status (final version, 29 December 2026, 7:35 PM PT).** The function 𝐁_Q of the source (dyadic intervals) is **not** found on its whole domain. PROVED:

* **Theorem 3.** The same extremal problem with *arbitrary* finite filtrations in place of the dyadic one is solved completely, for every Q > 1: explicit formulas in terms of one function r of one variable (given by an explicit recursive integral equation), the foliation by straight lines, the exact constant C\*(Q) = lim_{m→Q} r(m), and its size (C\*(Q) ~ 2Q log Q for Q → ∞, C\*(Q)−2Q ~ 2(Q−1)log(1/(Q−1)) for Q → 1). This function is also the limit of the functions 𝐁^{(d)}_Q for dyadic cubes in ℝ^d as d → ∞; so it is the exact dimension-free function, and an explicit upper bound for 𝐁_Q (d = 1) for every Q. For the constants 2Q < C(Q) < C\*(Q) for every Q > 1 (Theorem 2, Corollary 5).
* **Theorem 1.** For every d, in particular for the source: the exact value of 𝐁_Q on an explicit part of the domain, with an exact description of the set where the formula holds, and the exact values on the boundary x₃ = |x₁|x₅.
* **Theorem 2.** For the source (d = 1): C(Q) > 2Q for every Q > 1, and the sharp asymptotics **C(Q) = 2Q+(1/6+o(1))(Q−1)²log₂²(1/(Q−1))** as Q → 1+, together with the explicit second-order limit of the function itself near the corner that determines C(Q) (with its foliation). So C is not twice differentiable at Q = 1: no formula that is smooth at Q = 1 can give C(Q). The same for dyadic cubes in ℝ^d, with 1/6 and log₂ replaced by K_d²/6 and log, K_d = (2^d−1)/(d log 2).
* **Theorem 9.** For the source and **every Q > 1** (and for every d): the exact second-order behaviour of 𝐁_Q at the boundary {x₂ = −|x₁|, x₄ = Qx₅}. It has infinitely many corners. So 𝐁_Q has infinitely many pieces and is not definable in any o-minimal structure: no finite set of formulas with elementary functions, integrals and first-order ordinary differential equations gives 𝐁_Q, for any Q > 1. In this sense the question for a closed formula has a negative answer for dyadic martingales.
* **Theorem 7.** The least function with the infinitesimal properties of 𝐁_Q (concavity for fixed x₅, monotonicity in x₅, boundary values) is different from 𝐁_Q for every Q > 1; its constant C^{loc}(Q) satisfies C^{loc}(Q)−2Q ~ (1/6)(Q−1)²log²(1/(Q−1)) for Q → 1 (natural logarithm) and C^{loc}(Q) ~ ½Q log Q for Q → ∞, so C^{loc}(Q) < C(Q) for Q near 1 and for large Q. So the boundary value problem for the Monge–Ampère equation in differential form, as suggested in the source, does not give 𝐁_Q; the finite jumps over x₄ = Qx₅ have to be taken into account.

* **Theorem 8.** For dyadic cubes in ℝ^d, d ≥ 2: the limit of C^{(d)}(Q)/(Q log Q). Together with Theorems 2, 4, 7 and the known case d = 1 this gives the leading behaviour of the constant for Q → 1 and Q → ∞ in all classes (table after Theorem 8).

OPEN: 𝐁_Q for d = 1 away from the sets in Theorems 1 and 9 (by Theorem 9 only an infinite, recursive description is possible), and the exact C(Q) for d = 1 and fixed Q (Section 10).

Marks: PROVED / NUMERICAL / CONJECTURE.

---

## 1. Setting

**Classes.** Let d ≥ 1, let I be a cube in ℝ^d and 𝒟(I) the family of its dyadic subcubes; every J has 2^d children. As in the source all sums are finite (step functions). For step functions φ, ω > 0 on I and numbers |ε_J| ≤ 1 let ψ = x₂+Σ_J ε_JΔ_Jφ, Δ_Jφ = Σ_{J′ child of J}(⟨φ⟩_{J′}−⟨φ⟩_J)1_{J′}, and [ω] = max_J ⟨ω⟩_J/min_Jω. For x ∈ Ω = {x₃ ≥ |x₁|x₅, 0 < x₅ ≤ x₄ ≤ Qx₅}

𝐁^{(d)}_Q(x) = sup{ |I|⁻¹ω{ψ ≥ 0} : ⟨φ⟩_I = x₁, ⟨|φ|ω⟩_I = x₃, ⟨ω⟩_I = x₄, min ω = x₅, [ω] ≤ Q, |ε_J| ≤ 1 }.

𝐁_Q = 𝐁^{(1)}_Q is the function of the source (differential subordination; for d = 1 this is the same as |ε_J| ≤ 1). **𝐁\*_Q** is defined in the same way for an arbitrary finite tree: a node J has finitely many children J′ with arbitrary probabilities P(J′|J) > 0, averages are conditional expectations, and the A₁ condition is ω_J := E[ω|J] ≤ Q min_Jω for all nodes, i.e. sup_nE[ω|ℱ_n] ≤ Qω. Trivially 𝐁^{(d)} ≤ 𝐁\*. In statements that hold for all these classes we write 𝐁. Let

C^{(d)}(Q), C\*(Q) = sup{ |x₂|𝐁(x)/x₃ : x ∈ Ω, x₂ < 0 };  C(Q) = C^{(1)}(Q).

**Reduction to three variables.** For x,y ∈ ℝ, 0 < m ≤ w ≤ Qm let

V(x,y,w,m) = sup{ E[ω1_{ψ≥0}] − E[|φ|ω] : Eφ = x, ψ₀ = y, Eω = w, min ω = m }.  (1.1)

By homogeneity V(x,y,w,m) = m U(x,y,w/m), U(x,y,s) := V(x,y,s,1), 1 ≤ s ≤ Q; and V with the cost K E|φ|ω is V(Kx,Ky,w,m). 𝐁 is concave and nondecreasing in x₃ (Lemma 1), so

𝐁(x) = inf_{K>0}[ x₅U(Kx₁,Kx₂,x₄/x₅) + Kx₃ ],  x₃ > |x₁|x₅;   C = inf{ c > 0 : U(0,−c,Q) = 0 }.  (1.2)

**Coordinates.** a = −(y+x), b = x−y, z = (a,b); so y = −(a+b)/2, x = (b−a)/2, and {y ≥ −|x|} = {min(a,b) ≤ 0}. The reflection x → −x exchanges a and b; all functions are symmetric. A step with multiplier ±1 changes only one of the numbers a, b; for |ε| ≤ 1 a step has Δa·Δb ≤ 0. Lines with da·db ≤ 0 are called *admissible*. Put

g(z) = U(z,Q),  t(z) = Q−g(z),  h(z) = (a+b)/2−t(z) for a,b ≥ 0,  κ = 1−1/Q.  (1.3)

(g/Q is the value per unit of weight at the points with w = Qm; t is the "loss"; h measures g from Q−|y|.)

## 2. Claims

**Theorem 1 (explicit part of the domain; all classes). PROVED.** For x ∈ Ω let β(x) = 1 if x₃+x₂x₅ ≥ 0 and β(x) = 1−(x₃/x₅+x₂)²/(x₂²−x₁²) if x₃+x₂x₅ < 0 (the unweighted function (2.8) of the source at (x₁,x₂,x₃/x₅)). Then

(a) 𝐁(x) ≤ x₄−x₅(1−β(x)), with equality if and only if x₄ ≤ x₅(1+(Q−1)β(x));
(b) 𝐁(x) ≥ Q x₅β(x) if x₄ ≥ x₅(1+(Q−1)β(x));
(c) if x₃ = |x₁|x₅, then 𝐁(x) = min{ x₄−x₅(1−β(x)), Q x₅β(x) }, and β = 2|x₁|/(|x₁|+|x₂|) for x₂ < −|x₁|.

(d) if x₃ > |x₁|x₅ and x₄ > x₅(1+(Q−1)β(x)), then 𝐁(x) > Q x₅β(x).

So 𝐁 = min{ x₄−x₅(1−β), Qx₅β } exactly on the set {x₄ ≤ x₅(1+(Q−1)β)} ∪ {x₃ = |x₁|x₅}. This minimum is the exact function for the weights with x₅ ≤ ω ≤ Qx₅; so off this set the A₁ condition admits better weights. In particular C(Q) ≥ 2Q.

**Theorem 2 (behaviour for Q → 1; the source is d = 1). PROVED.** (a) Let d = 1, Q > 1, n ≥ 1, E = (1+(Q−1)/(2Q))^n−1. Then

C(Q) ≥ 2Q( 1 + E²/(4(1+E)(1+2^{n−1}E)) ).

Hence C^{(d)}(Q) ≥ C(Q) > 2Q for all d ≥ 1 and all Q > 1.
(b) lim_{Q→1+} (C(Q)−2Q)/((Q−1)²log₂²(1/(Q−1))) = 1/6. More generally, for every d ≥ 1

lim_{Q→1+} (C^{(d)}(Q)−2Q)/((Q−1)²log²(1/(Q−1))) = K_d²/6,  K_d = (2^d−1)/(d log 2).

(c) Let κ = 1−1/Q, δ = K_dκlog(1/κ) (for d = 1 δ = κlog₂(1/κ)), 0 ≤ u ≤ 1, ν ∈ ℝ. As Q → 1+

U^{(d)}(z,Q)/Q = −δuν+δ²F\*(u,ν)+o(δ²) at the point z: a = 2Q(1−u), b = 2Q(1+δν),

where, with s = (2ν)^{1/2} for ν ≥ 0,
F\*(u,ν) = (u−u⁴)/12−u(1−u)ν for 2ν ≤ u²;  F\*(u,ν) = (u/12)(1−s)³(1+3s)−(1−u)ν² for u ≤ s ≤ 1;  F\*(u,ν) = −(1−u)ν² for s ≥ 1.

(b) and (c) hold for |ε_J| ≤ 1 and for multipliers ±1.

By (b) C(Q) = 2Q+O((Q−1)^{2−ϵ}) for all ϵ > 0, but (C(Q)−2Q)/(Q−1)² → ∞ as Q → 1+: C has the right derivative 2 at Q = 1, but it has no expansion C(Q) = 2+2(Q−1)+c(Q−1)²+o((Q−1)²). In particular C(Q) is not given near Q = 1 by a formula that is twice differentiable at Q = 1. (c) gives, to second order, the function near the corner a = b = 2Q, which determines the constant. F\* is C¹, concave in u and in ν; it is linear in ν for 2ν < u² and linear in u for 2ν > u²: these are the limits of the two families of extremal lines (b resp. a moves), and 2ν = u² is the limit of the curve that separates them.

**The function r.** There is a unique continuous nondecreasing r: [0,Q) → [0,∞) with r = 0 on [0,1] and

∫₀^m dm′/( r(1+κm)−r(m′) ) = ½ for 0 < m < Q.  (2.1)

(As 1+κm > m, this is a recursion: r on [0,m] determines r(1+κm). First step: r(u) = 2(u−1)/κ for 1 ≤ u ≤ 1+κ.) It is bounded. Let c\* = lim_{u→Q}r(u), and
* A(a) for 0 ≤ a < c\*: the inverse of r on [1,Q); A(0) = 1; τ(a) = (A(a)−1)/κ ∈ [0,Q); a(t) = r(1+κt) is the inverse of τ;
* M(b) = τ(b) for 0 < b < c\*, M(b) = Q for b ≥ c\*; ℓ(m) = r(1+κm)−r(m);
* for 0 ≤ a ≤ b, a < c\*, n = A(a):
 S(a,b) = 1−∫₀^n dm′/(b−r(m′)) if n ≤ M(b),  S(a,b) = ½−∫_{M(b)}^n (b−r(m′))dm′/ℓ(m′)² if n ≥ M(b);  (2.2)
* h(a,b) = ∫₀^a S(a′,b)da′, h(b,a) = h(a,b).

(Think of the measure μ with a unit mass at 0 and distribution function A. By (2.1) M(b) is the amount of mass, counted from 0, whose potential ∫dμ/(b−·) at b is ½; and A(b) = 1+κM(b).)

**Theorem 3 (arbitrary filtrations). PROVED.** Let Q > 1. For 0 ≤ t < Q let α = a(t), and for 0 ≤ a ≤ b

H_t(a,b) = h(a,b) if a ≤ α,  H_t(a,b) = h(α,b)+(a−α)S(α,b) if a ≥ α;  H_Q = lim_{t→Q}H_t;  H_t(b,a) = H_t(a,b).

(a) The function U = U\* of (1.1) for the class \* is U\*(z,s) = s−|x| if min(a,b) ≤ 0, and for a,b > 0

U\*(a,b,s) = s−(a+b)/2 + min_{0≤t≤Q}[ t(1−s/Q)+H_t(a,b) ].  (2.3)

𝐁\* is given by (1.2) (and by Theorem 1(c) for x₃ = |x₁|x₅). It is the same for multipliers ±1 and for |ε| ≤ 1.
(b) C\*(Q) = c\* = lim_{m→Q}r(m).
(c) Foliation: U\* is affine on the following segments in the planes b = const, 0 ≤ a ≤ b: from a point (α,b,Q) of the top, 0 ≤ α < min(b,c\*), to (b,b,1) if A(α) ≤ M(b), and to (b,b,s′), s′ = Q−(Q−1)(b−α)²/ℓ(A(α))², if A(α) ≥ M(b). Below the segments with α = 0 lies the set of Theorem 1, where U\* = U\*(·,1)+s−1; if b > c\*, then above the segment with α = c\* U\* does not depend on s and is affine in a. These sets fill {0 < a < b}.

*Example (first step of the recursion).* For 0 ≤ a ≤ 2 we have A(a) = 1+κa/2, and in the region 1/b+(κ/2)log(b/(b−a)) ≤ ½, 0 ≤ a ≤ 2,

U\*(a,b,Q) = Q−(b−a)/2−a/b−(κ/2)[ a+(b−a)log(1−a/b) ];

for s < Q the value on the segment from (α,b,Q) to (b,b,1) is given by (c). For κ = 0 this is the unweighted function.

**Theorem 4 (size of C\*). PROVED.** (a) For all Q > 1 and every a > 1 with Σ_{n≥1}κ^n/(n−1/a) ≤ a

2Q log Q ≤ C\*(Q) ≤ 2Qa²/(a−1).

(b) C\*(Q) = 2Q log Q+o(Q) as Q → ∞. (For d = 1 C(Q)/(Q log Q) → 4/(8−e) = 0.757…, `targets/weak-type-supersolution`.)
(c) C\*(Q) = 2Q+(2+o(1))(Q−1)log(1/(Q−1)) as Q → 1+. (So C\* has an infinite derivative at Q = 1, while C^{(d)} has the derivative 2 for every d; K_d → ∞ as d → ∞.)

**Corollary 5. PROVED.** For all d: 𝐁^{(d)}_Q ≤ 𝐁\*_Q, C^{(d)}(Q) ≤ C\*(Q); and 𝐁^{(d)}_Q ↑ 𝐁\*_Q (x₃ > |x₁|x₅), C^{(d)}(Q) ↑ C\*(Q) as d → ∞. But for every Q > 1 and every d **C^{(d)}(Q) < C\*(Q)**, and U^{(d)}(a,b,Q) < U\*(a,b,Q) if b > 2, 0 < a ≤ b, a < c\*. So for the source 2Q < C(Q) < C\*(Q) for every Q > 1.

**Proposition 6 (d = 1, reduction to two variables). PROVED.** Let U = U^{(1)} for multipliers ±1, g = U(·,Q), W_p(z) = max_{1≤s≤Q}(U(z,s)−ps), 0 ≤ p ≤ 1. Then U(z,s) = min_p(W_p(z)+ps); W_p is the least function that is concave in a and in b, equal to Q(1−p)−|x| for min(a,b) ≤ 0, ≥ g−pQ everywhere and ≥ −p on the ray {a = b ≥ 2}; and g is the least function with g = Q−|x| for min(a,b) ≤ 0, concave in a and in b, such that

2g(P) ≥ 2g(P₊)+W_{g(P₊)/Q}(P₋) if P = ½(P₊+P₋), P_± on a coordinate line, g(P₊) ≥ 0.  (2.4)

**Theorem 7 (the boundary value problem in differential form is not enough). PROVED.** Let U^{loc} be the least function U on ℝ²×[1,Q] such that (i) U is concave on segments with admissible z-direction (also with constant z), (ii) U(z,s)/s does not decrease in s, (iii) U(z,1) ≥ 1_{y≥0}−|x|. (For 𝐁 this means: concavity for fixed x₅ in the directions |dx₂| ≤ |dx₁|, monotonicity in x₅ and the boundary values at x₄ = x₅. This is the differential form of the main inequality; the main inequality of the source is, as remarked there, "a partial differential inequality in discrete form". Remark, not used: U^{loc} is the function for martingales with continuous paths, and where it is smooth it solves the homogeneous Monge–Ampère equation in the planes a = const or b = const, with ∂𝐁/∂x₅ ≤ 0 on x₄ = Qx₅.) Let C^{loc}(Q) = inf{c > 0 : U^{loc}(0,−c,Q) = 0}. Then U^{loc} ≤ U^{(d)} ≤ U\*, and **for every Q > 1**

U^{loc}(a,b,Q) < U^{(d)}(a,b,Q) for 0 < 4a < b ≤ 1.

Further 2Q < C^{loc}(Q) ≤ C(Q), and

lim_{Q→1+} (C^{loc}(Q)−2Q)/((Q−1)²log²(1/(Q−1))) = 1/6,  lim_{Q→∞} C^{loc}(Q)/(Q log Q) = 1/2.

For C(Q) the limits are 1/(6 log²2) (Theorem 2) and 4/(8−e) = 0.757… So for no Q > 1 the solution of the boundary value problem in differential form is 𝐁_Q (U is determined by 𝐁, Section 1), and **C^{loc}(Q) < C(Q) for all Q close to 1 and for all large Q**.

(The proof also gives explicit two-sided bounds for 𝐁_Q for every Q > 1: at a = 2Q(1−u), b = 2Q(1−v), 0 ≤ u,v ≤ 1,

Q·u v^{1−κ(1−u)} ≤ U^{loc}(z,Q) ≤ U^{(d)}(z,Q) ≤ U\*(z,Q), κ = 1−1/Q,

and the same with u, v exchanged; U\* is explicit by Theorem 3. The lower bound is better than Theorem 1(b), which is Quv here.)

**Theorem 8 (dyadic cubes in dimension d ≥ 2, Q → ∞; |ε_J| ≤ 1). PROVED.** For d ≥ 2 let θ_d ∈ (1,2) be the root of (θ/2)e^{2/θ−1} = 1/(1−2^{−d}) (the left side decreases from e/2 to 1 on [1,2]). Then C^{(d)}(Q)/(Q log Q) → θ_d as Q → ∞. (θ₂ ≈ 1.02, θ₃ ≈ 1.24, θ_d → 2; for d = 1 the limit is θ₁ = 4/(8−e), `targets/weak-type-supersolution/constructor_A_asymptotics.md`.)

**Theorem 9 (for every Q > 1 and every d the dyadic function has infinitely many pieces). PROVED.** Let d ≥ 1, Q > 1, b_n = 2(1−2^{−d})^n (for d = 1: b_n = 2^{1−n}), and let q_d be the continuous function on [0,b₁] that is affine on all intervals [b_{n+1},b_n], with q_d(0) = 0 and

q_d(b_n) = (b_n/16)(1+1/n), n = 1, 2, 3, …

(a) For a → 0+: a^{−2}[Q−(a+b)/2+ab/4−U^{(d)}(a,b,Q)] tends to κq_d(b) if 0 < b ≤ b₁, and to ∞ if b₁ < b ≤ 2. (For U\* the limit is κb/16, for U^{loc} it is ∞, 0 < b ≤ 2.)
(b) For 0 < f < 1−2^{−d} and a → 0+

𝐁^{(d)}_Q(1, −1−a, 1+(1−f)a, Q, 1) = Q−f²a/(2+a)−κf²q_d(2f)a²+o(a²),

and the coefficient κf²q_d(2f) has a corner at each point f = (1−2^{−d})^n, n = 2, 3, … (Here f²a/(2+a) = 1−β, the term of Theorem 1.)
(c) So 𝐁^{(d)}_Q is not definable in any o-minimal expansion of the real field. In particular, **for no Q > 1 the function 𝐁_Q of the source is given by finitely many cases with formulas composed of algebraic functions, powers, exp, log and real-analytic functions on compact boxes, even if integrals and solutions of first-order differential equations y′ = F(t,y) with F of this kind are allowed.** Moreover, for every Q > 1 the functions U^{loc}, U^{(1)}, U^{(2)}, …, U\* are pairwise different.
(a)–(c) hold for |ε_J| ≤ 1 and for multipliers ±1.

(The mechanism: near a = 0 the best jump over w = Qm goes from (a,b) to (a,0) with probability 2^{−d} and to (a,b/(1−2^{−d})) with probability 1−2^{−d}. So the point b_{n+1} takes its value from b_n, and the first of these points comes from b = 2, where the unweighted function U₁ changes its form.)

*Summary of the constants* (𝓁 = log(1/(Q−1))): the constant depends on the jumps over x₄ = Qx₅ that the filtration allows.

| class | C−2Q for Q → 1 | C/(Q log Q) for Q → ∞ |
|---|---|---|
| no jumps (Theorem 7) | ~ (1/6)(Q−1)²𝓁² | 1/2 |
| dyadic intervals (the source) | ~ (1/(6 log²2))(Q−1)²𝓁² | 4/(8−e) |
| dyadic cubes in ℝ^d, d ≥ 2 | ~ (K_d²/6)(Q−1)²𝓁² | θ_d |
| arbitrary filtrations | ~ 2(Q−1)𝓁 | 2 |

---

## 3. Basic properties

"Class" means one of the classes d = 1, 2, … or \*; U, V, 𝐁 belong to one fixed class. By homogeneity let m = 1 where convenient.

**Lemma 1.** (a) *(splitting)* If (z,w) = Σλ_i(z_i,w_i), all z_i−z lie on one admissible line, m = min m_i, w ≤ Qm, m_i ≤ w_i ≤ Qm_i, then V(z,w,m) ≥ Σλ_iV(z_i,w_i,m_i); here λ_i > 0, Σλ_i = 1 are arbitrary for the class \*, and λ_i ∈ 2^{−d}ℕ for the class d. The same holds for 𝐁 (with x₃ = Σλ_ix_{3,i}).
(b) −|x| ≤ U(z,s) ≤ s−|x|, and U(z,s) = s−|x| if min(a,b) ≤ 0. If x₂ ≥ 0, or x₃ = |x₁|x₅ and x₂+|x₁| ≥ 0, then 𝐁(x) = x₄. Always 0 ≤ 𝐁(x) ≤ x₄.
(c) For fixed m, V and 𝐁 are concave on every segment whose projection to the z-plane lies on an admissible line (the coordinates w = x₄ and x₃ may move in any way). They are continuous in the interior of the domain.
(d) V(z,w,m) and 𝐁 do not increase in m (other variables fixed). So U(z,s)/s does not decrease in s. Also U(z,s) does not decrease in s.
(e) (1.2) holds.

*Proof.* (a) Put near-optimal data on the children (for the class d: on groups of 2^dλ_i children). If z_i−z = ρ_i(da,db), da·db ≤ 0, then the increments of φ and ψ are ρ_i(db−da)/2 and −ρ_i(da+db)/2, and |da+db| ≤ |da−db|; so one multiplier |ε| ≤ 1 serves all children. The A₁ condition at the new root is w ≤ Qm.
(b) E|φ|ω ≥ |x| (as ω ≥ 1) gives the upper bound for U; 𝐁 ≤ x₄ is trivial. Let ω = 1 on a set E of small probability η (a small dyadic cube; a leaf) and constant off E with Eω = s; let φ = x/η on E, φ = 0 off E. Averages of ω over cubes that contain E are ≤ s ≤ Q. Here E|φ|ω = |x|; this gives the lower bound. If y+|x| ≥ 0, take all ε_J = −1 if x ≥ 0 and all ε_J = 1 if x < 0: off E we have ψ = y+|x| ≥ 0, so the gain is ≥ s−η; let η → 0. This proves the claims on U and those on 𝐁 for x₃ = |x₁|x₅; for x₂ ≥ 0 take ε = 0. (For larger x₃ change φ on E by a mean zero function with ε = 0 there.)
(c) By (a) with m_1 = m_2 = 1 and λ = ½ the functions are midpoint concave on such segments, and they are locally bounded. A locally bounded function that is concave in a, in b and in the other variables separately is locally Lipschitz.
(d) (a) with z_1 = z_2 = z, w_1 = w_2 = w, m_1 = m ≤ m_2, λ = ½ gives V(m_1) ≥ ½V(m_1)+½V(m_2). Now U(z,s)/s = V(z,1,1/s). Last claim: let a tree with data for (z,s) be given. On a leaf J (ω = m_J, φ = x_J, ψ = ψ_J constant) the mean of ω over J can be raised to any value in [m_J,Qm_J] without lowering the gain on J, by (b): let ω = m_J only on a small part of J, which carries φ (with ε = 0 if ψ_J < 0). Going up the tree one sees that the mean over a node K can be raised to any value up to Q min_Kω: if this is true for the children K′, whose minima are ≥ min_Kω, then it is true for K. So the mean over the root can be raised from s to any s′ ≤ Q.
(e) By (c) 𝐁 is concave in x₃ ≥ |x₁|x₅ and ≥ 0, so it is nondecreasing in x₃. By scaling of (φ,ψ), x₅U(Kx₁,Kx₂,x₄/x₅) = sup_{x₃}[𝐁(x)−Kx₃]; so the first formula is the duality of concave functions at an interior point (if the slope there is 0, let K → 0). Next, 𝐁(x) ≤ c x₃/|x₂| for all x with x₂ < 0 means U(cx₁/|x₂|,−c,s) ≤ 0 for all x₁, s. U is even and concave in x, so x₁ = 0 is the worst case; and 0 ≤ U(0,−c,s) ≤ (s/Q)U(0,−c,Q) by (b), (d). So the condition is U(0,−c,Q) = 0. As U does not decrease in y, the set of these c is an interval [C,∞). ∎

**Lemma 2 (verification).** Let U: ℝ²×[1,Q] → ℝ, G(z) = U(z,Q)/Q, Ḡ(z) = sup G(z′) over all z′ such that z′−z is admissible. Consider

(i) U is concave on segments in ℝ²×[1,Q] with admissible z-direction (also with constant z);
(ii) U(z,1) ≥ 1_{y≥0}−|x|;
(iii) U(z,s′)−U(z,s) ≥ (s′−s)Ḡ(z) for 1 ≤ s < s′ ≤ Q.

If (i)–(iii) hold, then U\* ≤ U. Conversely U = U\* satisfies (i)–(iii) ((iii) for s > 1). The same is true for multipliers ±1 if "admissible" is replaced by "da = 0 or db = 0" in (i) and in the definition of Ḡ.

*Proof.* Let (i)–(iii) hold, V = mU(z,w/m). First, U(z,s) ≤ QG(z)−(Q−s)Ḡ(z) ≤ sḠ(z), so for s < s′ U(z,s′) ≥ U(z,s)+(s′−s)U(z,s)/s = (s′/s)U(z,s): V does not increase in m. We prove the inequality of Lemma 1(a) for V. Let m = 1, Ũ(z,s) = U(z,s) for s ≤ Q, Ũ(z,s) = sG(z) for s ≥ Q. As m_i ≥ max(1,w_i/Q), V(z_i,w_i,m_i) ≤ Ũ(z_i,w_i). Let w_i′ = min(w_i,Q), s′ = Σλ_iw_i′ ≤ s = w. By (i) (Jensen) U(z,s′) ≥ Σλ_iU(z_i,w_i′), and by (iii) U(z,s)−U(z,s′) ≥ (s−s′)Ḡ(z) ≥ Σλ_i(w_i−w_i′)G(z_i). The sum is U(z,s) ≥ Σλ_iŨ(z_i,w_i). Going down the tree from the root to the leaves, where ω = m_J, φ and ψ are constant and V = m_JU(z_J,1) ≥ ω_J(1_{ψ≥0}−|φ|), we get V(z,w,m) ≥ E[ω1_{ψ≥0}]−E|φ|ω.
Conversely, (i) is Lemma 1(c), (ii) is trivial. For (iii) let z′−z be admissible, 0 < ε < s′−1, W large, λ = ε/W, and split (z,s′) into (z′,W) with m₁ = W/Q (probability λ) and (z₂,w₂) with m₂ = 1, z₂ = z−λ(z′−z)/(1−λ), w₂ = (s′−ε)/(1−λ). By Lemma 1(a) U(z,s′) ≥ λ(W/Q)U(z′,Q)+(1−λ)U(z₂,w₂). For W → ∞ this is U(z,s′) ≥ εG(z′)+U(z,s′−ε). ∎

## 4. Proof of Theorem 1 (except "only if" in (a), which follows from Theorem 3 at the end of Section 5)

Let m = x₅ = 1, s = x₄, F = x₃, x₁ ≥ 0 (symmetry), x = x₁, y = x₂, a = −y−x ≤ b = x−y.

**4.1. The unweighted function.** Let U₁(z) = 1−|x| if min(a,b) ≤ 0; U₁ = (2−a)(2−b)/4 on [0,2]²; U₁ = (b−a)(2−b)/(2b) if b ≥ 2, 0 ≤ a ≤ b, and symmetrically. *U₁ is continuous and concave on admissible segments:* on [0,2]² it is bilinear with ∂_a∂_bU₁ = ¼ ≥ 0 (and da·db ≤ 0); for b > max(a,2) it is 1−b/2−a/b+a/2 with second derivative 2da·db/b²−2a db²/b³ ≤ 0; the derivatives agree at b = 2; at a = 0 the derivative in a jumps from ½ down to −(2−b)/4 or ½−1/b; at a = b > 2 the gradient changes from (½−1/b, −½+1/b) to (−½+1/b, ½−1/b), which for da > 0 ≥ db is a decrease by (1−2/b)(da−db). Also U₁(z) ≥ 1_{y≥0}−|x|: for 0 ≤ a ≤ b, b fixed, U₁ is concave in a, −|x| = −(b−a)/2 is linear, and the inequality U₁ ≥ −|x| holds at a = 0 and at a = b. So for any tree and any probabilities (Jensen along the tree)

E1_{ψ≥0}−E|φ| ≤ U₁(z).  (4.1)

Conversely U(z,1) ≥ U₁(z) for every class, also with multipliers ±1: by Lemma 1(b), (c), U(·,1) is ≥ the linear interpolation in a between (0,b), where it is 1−b/2, and (b,b), where it is ≥ 0 (for b ≥ 2); for a,b ≤ 2 first interpolate on a = 2 between b = 0 (value 0) and b = 2 (value ≥ 0), then in a between 0 and 2. So U(·,1) = U₁.

**4.2. Upper bound in (a).** For admissible data ω ≥ 1, so E ω1_{ψ≥0} ≤ E(ω−1)+E1_{ψ≥0} and E|φ|ω ≥ E|φ|. By (4.1) and scaling, for all K ≥ 0

U(z,s) ≤ U₁(z)+s−1,  𝐁(x) ≤ s−1+U₁(Kz)+KF.  (4.2)

If F+y ≥ 0, this is just 𝐁 ≤ s. If F+y < 0, then |x| ≤ F < |y| and ab = y²−x² > 0; take K₀ = 2(|y|−F)/(ab). As |y|−F ≤ |y|−|x| = a we have K₀b ≤ 2, and U₁(K₀z)+K₀F = 1−K₀(|y|−F)+K₀²ab/4 = 1−(|y|−F)²/(ab) = β(x). So 𝐁 ≤ s−1+β.

**4.3. Lower bounds.** Let first F+y < 0. In the plane b = const consider the line F(a′) = b/2+ka′ through our point (a,F); (b−a)/2 ≤ F < (a+b)/2 means −½ ≤ k < ½. It starts at P₀ = (0,b), F = b/2 = |x|, and it meets F = |x| again at P₁ = (a₁,b), a₁ = 2b/(1−2k) ≥ b. At P₀ we have 𝐁 = s₀ for every s₀ ∈ [1,Q] (Lemma 1(b)). At P₁ (larger coordinate a₁): on the line a = a₁ from (a₁,0) with F = a₁/2, 𝐁 = s′, to (a₁,a₁) with F = 0, 𝐁 ≥ 0, the function F = |x| is linear, so by Lemma 1(c)

𝐁(P₁,s₁) ≥ (1−b/a₁)s′ if s₁ = (1−b/a₁)s′+(b/a₁)s″, 1 ≤ s′,s″ ≤ Q.  (4.3)

With s″ = 1: 𝐁(P₁,s₁) ≥ s₁−b/a₁ for 1 ≤ s₁ ≤ Q−(Q−1)b/a₁. Our point is (1−θ)P₀+θP₁, θ = a/a₁, and |y|−F = a(½−k) = ab/a₁, so 1−β = ab/a₁² = θb/a₁. By Lemma 1(c), with s = (1−θ)s₀+θs₁, 𝐁(x) ≥ (1−θ)s₀+θ(s₁−b/a₁) = s−(1−β); here s takes all values from 1 to Q−θ(Q−1)b/a₁ = 1+(Q−1)β. This is "if" in (a). With s₀ = s′ = s″ = Q we get 𝐁 ≥ Q(1−θb/a₁) = Qβ at s = Q; at s = 1+(Q−1)β the bound is Qβ too; by concavity in s this proves (b).
If F+y ≥ 0 > y, then β = 1 and the claim is 𝐁 = s: for F = |y| go from P₀ along (a′,b), F = (a′+b)/2, a′ → ∞, with s fixed; a concave function on a half-line that is ≥ 0 does not decrease, so it is ≥ s (if a ≤ 0, use Lemma 1(b) at F = |x|); for larger F use that 𝐁 does not decrease in F.

**4.4. (c), upper bound.** Let F = x ≥ 0 (= |x₁|x₅), a > 0. Then E|φ|ω ≥ E|φ| ≥ Eφ = x = F, so φ ≥ 0 and φ = 0 on {ω > 1}. Define v(z,s) = min{ s−a₊/b, Q(1−a₊/b) } for b > 0, a ≤ b, 1 ≤ s ≤ Q, and v = s for a ≤ b ≤ 0. v is concave on admissible segments in {a ≤ b}×[1,Q] (the second derivative of −a/b is 2da·db/b²−2a db²/b³ ≤ 0 for a > 0, at a = 0 the slope decreases, and v = s for a ≤ 0; an admissible segment in {a ≤ b} does not pass through z = 0 from {a > 0}), it does not decrease in s, 0 ≤ v ≤ s, v(z,s) = s for a ≤ 0, and v = 0 for a = b > 0. We claim Eω1_{ψ≥0} ≤ v(z,s). At a node J with min_Jω = 1 use v(z_J,ω_J); at a node J with min_Jω > 1 we have φ = 0 on J, z_J is on the diagonal, ψ is constant on J and the gain is ω_J1_{y_J≥0}. If a node J with min 1 has a child J′ with min > 1 and y_{J′} ≥ 0, then x_{J′} = 0 and |y_{J′}−y_J| ≤ |x_J| give a_J ≤ 0, and v(z_J,·) = ω_J is an upper bound. Otherwise all children with min > 1 have gain 0 ≤ v(z_{J′},min(ω_{J′},Q)) = 0, and v(z_J,ω_J) ≥ v(z_J,Σλ_i min(ω_i,Q)) ≥ Σλ_iv(z_i,min(ω_i,Q)). At the leaves with ω = 1: v(z,1) ≥ 1_{y≥0}, since v ≥ 0 and v(z,1) = 1 for a ≤ 0. So the claim follows by going down the tree, and v = min{s−(1−β),Qβ}, β = 1−a/b. With (a), (b) this proves (c).

**4.5. (d).** Let F > |x|, s > s_β := 1+(Q−1)β(x) (so β < 1, F+y < 0). For z = (a,b) ∈ (0,2Q)² put M(z) = (2Q−a)(2Q−b)/(4Q) = Q−|y|+ab/(4Q). By (b), with |y|−F = ab/(2Q) (then F ≥ |x| and β = 1−ab/(4Q²)),

U(z,s) ≥ Qβ−F = M(z) if Q−(Q−1)ab/(4Q²) ≤ s ≤ Q.  (4.4)

At s = Q the inequality is strict: split only the weight, w_± = Q±D, m₊ = 1+D/Q, m₋ = 1, with a small D > 0; by Lemma 1(a) and (4.4) U(z,Q) ≥ ½(1+D/Q)U(z,Q)+½U(z,Q−D) ≥ (1+D/(2Q))M(z) > M(z). By concavity in s, U(z,s) > M(z) for Q−(Q−1)ab/(4Q²) < s ≤ Q. Now 𝐁(x) = inf_{K>0}[U(Kz,s)+KF] with z = (a,b) of x. By 4.3 for all points the function 𝐁⁰ = min{s−1+β,Qβ} is ≤ 𝐁, and by duality U(Kz,s)+KF ≥ U⁰(Kz,s)+KF, where U⁰ is its transform, U⁰(Kz,s) = M(Kz) near K₁ = 2Q(|y|−F)/(ab) (K₁b < 2Q as F > |x|, and s > s_β = Q−(Q−1)K₁²ab/(4Q²)). The convex function K ↦ U⁰(Kz,s)+KF has the minimum Qβ at K₁, and only there, since M(Kz)+KF is strictly convex; and at K₁ U(K₁z,s) > U⁰(K₁z,s). K ↦ U(Kz,s)+KF is convex and continuous, it tends to s > Qβ for K → 0 and to ∞ for K → ∞ (U(Kz,s) ≥ −K|x| and F > |x|); so its infimum is attained or is s, and it is > Qβ. ∎

By (b) at x = (0,−1,F,Q,1), 0 < F < 1: 𝐁 ≥ Q(1−(1−F)²), so C(Q) ≥ 2Q. Finally, for weights with 1 ≤ ω ≤ Q: Eω1_{ψ≥0} ≤ Q E1_{ψ≥0} ≤ Qβ, and the data used in 4.3 have values of ω in [1,Q] up to small changes; so min{s−1+β,Qβ} is exact for them.

## 5. Proof of Theorem 3

**5.1. The function r.** Suppose that r is continuous and nondecreasing on [0,u₀], 1 ≤ u₀ < Q, r = 0 on [0,1], and r is Lipschitz. For 0 < m ≤ u₀ the function b ↦ ∫₀^m dm′/(b−r(m′)) decreases on (r(m),∞) from +∞ (r is Lipschitz) to 0; let r(1+κm) be the point where it equals ½. For 1+κm ≤ u₀ this is the old value (uniqueness), so r is extended to [0,1+κu₀], and 1+κu₀ > u₀. By the implicit function theorem r is C¹ on (1,1+κu₀] with

r′(1+κm) = 1/( κ ℓ(m) m₂(m) ) > 0,  m₂(m) = ∫₀^m dm′/(r(1+κm)−r(m′))²;  (5.1)

for m ≤ 1 this is r(1+κm) = 2m, so r is again Lipschitz. Starting with u₀ = 1 and iterating u₀ → 1+κu₀ → … → Q we get the unique r on [0,Q).

*r is bounded.* Let m_j = Q(1−κ^j), so m₀ = 0, m₁ = 1, m_{j+1} = 1+κm_j, m_{k+1}−m_k = κ^k, x_j = r(m_j), x₀ = x₁ = 0. For j ≥ 1 (2.1) with m = m_j gives ½ ≤ Σ_{k=0}^{j−1} κ^k/(x_{j+1}−x_{k+1}). As Σ_k ½(1−√κ)κ^{k/2} ≤ ½, there is k ≤ j−1 with x_{j+1}−x_{k+1} ≤ 2κ^{k/2}/(1−√κ). Repeat this with x_{k+1}, until x₁ = 0 is reached; the numbers k are different, so x_{j+1} ≤ 2/(1−√κ)² ≤ 8Q². So c\* < ∞; and c\* > r(1+κ) = 2.

**5.2. Derivatives and three identities.** By the definitions b = r(1+κM(b)) and A(b) = 1+κM(b) for 0 < b < c\*, and

∫₀^{M(b)} dm′/(b−r(m′)) = ½ (0 < b < c\*),  ∫₀^Q dm′/(b−r(m′)) ≤ ½ (b ≥ c\*; Fatou).  (5.2)

Put r_b = r(M(b)) < b; r_b = 0 for b ≤ 2. For b < c\*: b−r_b = ℓ(M(b)), and M′(b) = ℓ(M(b))·m₂(M(b)) by (5.1). If A(a) ≤ M(b), then b ≥ r(1+κA(a)), so b−a ≥ ℓ(A(a)); if A(a) ≥ M(b), then b−a ≤ ℓ(A(a)). From (2.2) (note r(A(a)) = a):

S_a = −A′(a)/(b−a) if A(a) ≤ M(b),  S_a = −(b−a)A′(a)/ℓ(A(a))² if A(a) ≥ M(b);  (5.3)
S_b = ∫₀^{A(a)}dm′/(b−r)² if A(a) ≤ M(b),  S_b = m₂(M(b))−∫_{M(b)}^{A(a)}dm′/ℓ² if A(a) ≥ M(b).  (5.4)

Both are continuous. S ≤ 1, S decreases in a; S ≥ ½ if and only if A(a) ≤ M(b). S(0,b) = b/4 for b ≤ 2 (then M(b) = b/2, ℓ(m) = 2m for m ≤ 1) and S(0,b) = 1−1/b for b ≥ 2.

(I1) *If A(a) ≤ M(b), then h(a,b)+(b−a)S(a,b) = b−A(a).* For a = 0 (then b ≥ 2) this is b(1−1/b) = b−1; the derivative in a of h+(b−a)S+A is (b−a)S_a+A′ = 0.

(I2) *If b < c\* and A(a) ≥ M(b), then (b−a)S_b(a,b) = S(a,b)−h_b(a,b). So Δ := h+(b−a)S satisfies ∂_bΔ = 2S.* The derivative in a of (b−a)S_b−S+h_b is (b−a)S_{ab}−S_a, and it is 0, because S_{ab} = −A′(a)/ℓ(A(a))². For b ≥ 2 and a = r_b we differentiate (I1) in b (one-sided): h_b+S+(b−a)S_b = 1, and S = ½. For b < 2 and a = 0: bS_b = b(1/(2b)−∫_{b/2}^1dm′/(4m′²)) = b/4 = S and h_b = 0.

(I3) *If 0 ≤ a ≤ a′ ≤ b, a < c\*, then h_bb(a,b)+(a′−a)S_bb(a,b) ≤ 0* (one-sided second derivatives). If A(a) < M(b), then S_bb = −2∫₀^{A(a)}dm′/(b−r)³ < 0, and h_bb(a,b) = ∫₀^aS_bb(a″,b)da″ ≤ 0. Let A(a) > M = M(b), m₃ = ∫₀^M dm′/(b−r)³, ℓ = ℓ(M) = b−r_b. By (5.4) S_bb = d m₂/db+M′(b)/ℓ² = 2(M′(b)/ℓ²−m₃) = 2(m₂/ℓ−m₃) =: k_b, which does not depend on a, and k_b ≥ 0 since b−r(m′) ≥ ℓ. Hence

h_bb(a,b)+(a′−a)S_bb = −2∫₀^{r_b}∫₀^{A(a″)}dm′/(b−r(m′))³ da″+(a′−r_b)k_b = −2∫₀^M (r_b−r(m′))dm′/(b−r(m′))³+(a′−r_b)k_b,

and (b−r_b)k_b = 2(m₂−ℓm₃) = 2∫₀^M (b−r(m′)−ℓ)dm′/(b−r(m′))³ = 2∫₀^M (r_b−r(m′))dm′/(b−r(m′))³. So the sum is 0 for a′ = b and ≤ 0 for a′ ≤ b. ∎

**5.3. The functions W_p.** For p = 1−t/Q ∈ [0,1] let W_p(z) = t−|x| if min(a,b) ≤ 0 and W_p(z) = t−(a+b)/2+H_t(a,b) for a,b > 0. For t < Q put α = a(t), so A(α) = 1+κt = t+p. All statements for t = Q (α = c\*) follow by the limit t → Q; the limits exist, and by (I1) H_Q(b,b) = b−Q for b ≥ c\*.

(W1) *W_p is continuous, and concave in a and in b separately.* By symmetry fix b and move a. If b ≤ 0, W_p = t−|a−b|/2. Let b > 0. The slope in a is ½ for a < 0; −½+S(a,b) for 0 < a < min(α,b); −½+S(α,b) for α < a < b. It does not increase, since S ≤ 1 and S_a ≤ 0. For a > b the smaller coordinate is b, and W_p = t−(a+b)/2+h(b′,a)+(b−b′)S(b′,a), b′ = min(b,α); by (I3) this is concave in a. At a = b: if b ≤ α, the slopes are −½+S(b,b) and −½+h_b(b,b), and they are equal by (I2) (A(b) ≥ M(b)). If b > α, they are −½+S(α,b) and −½+h_b(α,b)+(b−α)S_b(α,b); the second one is −½+S by (I2) if A(α) ≥ M(b), and it is −½+1−S ≤ −½+S by (I1), differentiated in b, if A(α) ≤ M(b) (then S ≥ ½).

(W2) *W_p(z)+p ≥ 1_{y≥0}−|x|.* If min(a,b) ≤ 0, then W_p+p = 1+κt−|x|. Let a,b > 0, so y < 0. First let a = b ≥ α, and Δ(b) = h(α,b)+(b−α)S(α,b). If A(α) ≤ M(b), then Δ(b) = b−A(α), so W_p(b,b) = t−A(α) = −p. If A(α) > M(b), let b₁ = r(1+κA(α)), i.e. M(b₁) = A(α); then Δ(b₁) = b₁−A(α), and by (I2) ∂_bΔ = 2S ≤ 1 on [α,b₁], so Δ(b)−b ≥ −A(α) and W_p(b,b) ≥ −p. For a = b < α we use this with α = b: h(b,b) ≥ b−A(b) ≥ b−A(α), again W_p(b,b) ≥ −p. Finally for 0 < a < b: W_p is concave in a on [0,b], −p−(b−a)/2 is linear in a, and W_p ≥ −p−(b−a)/2 holds at a = 0 (t−b/2) and at a = b.

(W3) *H_t(z) does not increase in t, and H_t(z) = h(z) if a(t) ≥ min(a,b).* For α < a ≤ b: ∂_α[h(α,b)+(a−α)S(α,b)] = (a−α)S_a(α,b) ≤ 0.

Now let U(z,s) = min_{0≤p≤1}[W_p(z)+ps]; this is s−|x| for min(a,b) ≤ 0 and (2.3) for a,b > 0. Extend h by h := H_Q to {a,b ≥ c\*}. By (W3)

U(z,Q) = g(z) := Q−(a+b)/2+h(z),  t(z) := Q−g(z) = (a+b)/2−h(z)  (a,b > 0).  (5.5)

(W4) *Let a > 0 and τ̄(a) = τ(a) if a < c\*, τ̄(a) = Q if a ≥ c\*. Then t(a,b′) ≥ τ̄(a) for all b′ ∈ ℝ* (t = |x| if b′ ≤ 0). By (5.2) τ̄(a)/a ≤ ½, which gives the claim for b′ ≤ 0, where t = (a−b′)/2. By (W1) t(a,b′) is convex in b′. If a < 2, its slope at b′ = 0+ is ½−S(0,a) = ½−a/4 ≥ 0, so t(a,b′) ≥ t(a,0) = a/2 = τ(a). If 2 ≤ a < c\*, its slope at b′ = r_a is ½−S(r_a,a) = 0, so by (I1) t(a,b′) ≥ t(a,r_a) = (a+r_a)/2−[a−M(a)−(a−r_a)/2] = M(a) = τ(a). If a ≥ c\*, the slope ½−S(b′,a) is ≤ 0 for b′ < c\*, and by (I1) t(a,b′) = A(b′)+(a−b′)(S(b′,a)−½) → Q+(a−c\*)(S(c\*,a)−½) ≥ Q for b′ → c\*. So t(a,b′) ≥ Q for b′ ≤ c\*. For b′ > c\* we have Q−t(a,b′) = W_0(a,b′), which is linear in the smaller coordinate on [c\*, larger coordinate], ≤ 0 at c\* (just proved) and 0 on the diagonal; so t(a,b′) ≥ Q. ∎

**5.4. Upper bound for multipliers ±1.** Let U\*_± ≤ U\* be the functions (1.1) of the class \* for multipliers ±1 and for |ε| ≤ 1. We check the assumptions of Lemma 2 (coordinate directions) for U.
(i) W_p(z)+ps is concave on segments with da = 0 or db = 0 by (W1); a minimum of concave functions is concave. (ii) is (W2).
(iii) Taking p = 1 (t = 0) we see U(z,s) ≤ s−|x| (H₀(a,b) = aS(0,b) ≤ a for a ≤ b), so G ≤ 1; this settles z with min(a,b) ≤ 0, where U_s = 1. Let 0 < a ≤ b and p₀ = 1−τ̄(a)/Q. By (W3) W_{p₀}(z) = g(z)−p₀Q, so U(z,s) ≤ g(z)−p₀(Q−s). As U(z,·) is concave and U(z,Q) = g(z), U(z,s′)−U(z,s) ≥ (s′−s)p₀. If z′ is on a coordinate line through z, then t(z′) ≥ τ̄(a) or t(z′) ≥ τ̄(b) ≥ τ̄(a) by (W4), i.e. G(z′) = 1−t(z′)/Q ≤ p₀. So Ḡ(z) ≤ p₀. Lemma 2 gives **U\*_± ≤ U**.

**5.5. Lower bound: U\*_± ≥ U.** Let g\*(z) = U\*_±(z,Q), t\* = Q−g\*, h\* = (a+b)/2−t\* (a,b ≥ 0), τ\*(a) = inf_{b′}t\*(a,b′), W\*_p(z) = sup_{1≤s≤Q}(U\*_±(z,s)−ps). We know:
(L1) W\*_p is symmetric, concave in a and in b, and W\*_p(b,b) ≥ U\*_±((b,b),1)−p ≥ −p.
(L2) If p ≤ 1−τ\*(a)/Q, then W\*_p(a,b) = g\*(a,b)−pQ for all b (Lemma 2(iii); s = 1 by concavity in s).
(L3) h\* ≤ h, and h−h\* ≤ Q on {0 ≤ a ≤ b, a < c\*} (h ≤ a; and g\* ≥ (1−a/b)(Q−b/2) by concavity in a between a = 0, where g\* = Q−b/2, and a = b, where g\* ≥ 0; this is h\* ≥ a−Qa/b); h(0,b) = h\*(0,b) = 0.
Let 0 < T < Q, α_T = a(T), and Ē(a) = sup{ h(a′,b)−h\*(a′,b) : 0 ≤ a′ ≤ a, b ≥ a′ } ∈ [0,Q]; Ē(0) = 0. Let K₁ = max A′ on (0,α_T], ℓ₁ = min ℓ on [1,1+κT] > 0.

*Claim: if 0 ≤ a₁ < a ≤ α_T, a−a₁ ≤ ℓ₁ and t₁ := τ(a)+Ē(a₁) ≤ Q, then h(a,b)−h\*(a,b) ≤ Ē(a₁)+(K₁/ℓ₁)(a−a₁)² for all b ≥ a.*

*Proof.* We have r_a ≤ a₁ (r_a = 0 if a ≤ 2, and a−r_a = ℓ(M(a)) ≥ ℓ₁ if a > 2), so by the proof of (W4) τ\*(a) ≤ t\*(a,r_a) ≤ t(a,r_a)+Ē(a₁) = t₁, and in the same way τ\*(a₁) ≤ τ(a₁)+Ē(a₁) ≤ t₁. Let p = 1−t₁/Q and H\* = W\*_p−t₁+(a′+b)/2 as a function of (a′,b), a′,b ≥ 0. By (L2) H\*(a,b) = h\*(a,b) and H\*(a₁,b) = h\*(a₁,b) for all b; and H\*(b,b) ≥ b−t₁−p = b−1−κt₁ = b−A(a)−κĒ(a₁). Let θ = (a−a₁)/(b−a₁) ∈ (0,1], b₁ = r(1+κA(a₁)), so b₁−a₁ = ℓ(A(a₁)) ≥ ℓ₁ and M(b₁) = A(a₁). By concavity in the first variable

h\*(a,b) ≥ (1−θ)h\*(a₁,b)+θH\*(b,b).  (5.6)

*Case b ≥ b₁.* Then A(a₁) ≤ M(b), and by (I1) (1−θ)h(a₁,b)+θ(b−A(a₁)) = h(a₁,b)+(a−a₁)S(a₁,b) ≥ h(a,b). So h\*(a,b) ≥ h(a,b)−(1−θ)Ē(a₁)−θ(A(a)−A(a₁))−θκĒ(a₁), and θ ≤ (a−a₁)/ℓ₁.
*Case a ≤ b < b₁.* Put Δ\*(β) = H\*(β,β), and let a₁ < β′ < β. By concavity of H\*(·,β) and of H\*(·,β′) the slopes over [β′,β] are at most the slopes over [a₁,β] and [a₁,β′], respectively; with the symmetry H\*(β′,β) = H\*(β,β′)

Δ\*(β)−Δ\*(β′) = [H\*(β,β)−H\*(β′,β)]+[H\*(β,β′)−H\*(β′,β′)] ≤ (β−β′)[ (Δ\*(β)−h\*(a₁,β))/(β−a₁)+(Δ\*(β′)−h\*(a₁,β′))/(β′−a₁) ].

Δ\* is locally Lipschitz (H\* is separately concave), so (Δ\*(β)/(β−a₁)²)′ ≤ −2h\*(a₁,β)/(β−a₁)³ a.e. For Δ(β) = h(a₁,β)+(β−a₁)S(a₁,β) and h there is equality on [a₁,b₁] by (I2), and Δ(b₁) = b₁−A(a₁) by (I1). Integrating from b to b₁, with ϱ = (b−a₁)/(b₁−a₁) ≤ 1,

Δ(b)−Δ\*(b) ≤ ϱ²[A(a)−A(a₁)+κĒ(a₁)]+Ē(a₁)(b−a₁)²∫_b^{b₁}2dβ/(β−a₁)³ ≤ Ē(a₁)+ϱ²(A(a)−A(a₁)).

By (5.6) h\*(a,b) ≥ (1−θ)h(a₁,b)+θΔ(b)−Ē(a₁)−θϱ²(A(a)−A(a₁)); here (1−θ)h(a₁,b)+θΔ(b) = h(a₁,b)+(a−a₁)S(a₁,b) ≥ h(a,b) and θϱ² = (a−a₁)(b−a₁)/(b₁−a₁)² ≤ (a−a₁)/ℓ₁. ∎(Claim)

Divide [0,α_T] into N equal parts. By induction Ē(a) ≤ (K₁/ℓ₁)α_T²/N at the points of the partition; for large N this is < Q−T, so t₁ ≤ Q at every step. N → ∞ gives Ē(α_T) = 0. As T < Q is arbitrary, **h\* = h for 0 ≤ a < c\*, b ≥ a.**

**5.6. End of the proof.** *All p and s.* Let p = 1−t/Q, t < Q, α = a(t). If 0 ≤ min(a,b) ≤ α, then W\*_p(z) ≥ g\*(z)−pQ = g(z)−pQ = W_p(z). If α ≤ a ≤ b, put H\* = W\*_p−t+(a+b)/2; then H\*(α,b) ≥ h(α,b), H\*(b,b) ≥ b−1−κt = b−A(α), and the two cases above (now with a₁ = α and without errors) give H\*(b,b) ≥ h(α,b)+(b−α)S(α,b), so H\* ≥ H_t on [α,b] by concavity. So W\*_p ≥ W_p for 0 < p ≤ 1, and W\*₀ ≥ W\*_p ≥ W_p → W₀ (p → 0).
The function U\*_±(z,·) is concave and nondecreasing on [1,Q] (Lemma 1(c), (d)). At s = Q: g\* = g if min(a,b) < c\*, and otherwise g\*(z) = W\*₀(z) ≥ W₀(z) = g(z). For 1 < s < Q: U\*_±(z,s) = inf_{p≥0}(W\*_p+ps); by (4.2) and Theorem 1(a) for s = 1 we have W\*₁+1 ≤ U₁ = U\*_±(·,1), so for p ≥ 1 W\*_p+ps ≥ U₁−p+ps ≥ U₁−1+s ≥ W\*₁+s, and p ≤ 1 is enough. So U\*_± ≥ U for s > 1. At s = 1 both are U₁: U(z,1) ≤ 1−(a+b)/2+H₀ = U₁ (t = 0). Together with 5.4: **U\*_± = U.**

*Multipliers |ε| ≤ 1.* By scaling (φ = −yφ′), U\*_±(0,−b,Q) = g(b,b) is a supremum of functions A′−bB′ of b > 0, so it is convex in b. Hence D(b) = h(b,b) is convex on (0,c\*). By (I2) with a = b, D′ = S(b,b)+h_b(b,b) = 2S(b,b), and S_a(b,b) = 0 by (5.3); so D″ = 2S_b(b,b) ≥ 0. For A(a) ≥ M(b) S_{ab} = −A′(a)/ℓ² ≤ 0, so S_b(a,b) ≥ S_b(b,b) ≥ 0; for A(a) ≤ M(b) S_b ≥ 0 by (5.4). So **S_b ≥ 0 everywhere**. In {0 < a < b} H_t is C¹ and piecewise C² with ∂_a∂_bH_t = S_b(min(a,α),b) ≥ 0. So for da·db ≤ 0 its second derivative is ≤ 0 by (W1). On the diagonal beyond α the gradient (∂_a,∂_b)H_t is (S,1−S) or (S,S) (S = S(α,b), see (W1)) on the side a < b; for da > 0 ≥ db the derivative changes by (1−2S)(da−db) ≤ 0 or by 0. At a = 0 < b only ∂_aW_p jumps, from ½ to −½+S(0,b) ≤ ½. For min(a,b) ≤ 0 W_p = t−|x|. So W_p is concave on all admissible segments, and U satisfies (i). For (iii) let 0 < a ≤ b and (a′−a)(b′−b) ≤ 0; then b′ ≥ b or a′ ≥ a, and by (W4) t(a′,b′) ≥ τ̄(b′) ≥ τ̄(a) or t(a′,b′) ≥ τ̄(a′) ≥ τ̄(a). So Lemma 2 applies to U for |ε| ≤ 1: U\* ≤ U = U\*_± ≤ U\*. This proves (a).

*(b).* For b < c\*: g(b,b) = Q−b+h(b,b) ≥ Q−A(b) > 0 (see the proof of (W2)). For b ≥ c\*: g(b,b) = W₀(b,b) = 0. By (1.2) C\*(Q) = c\*.

*(c).* The minimum in (2.3) is attained where s = Q(1+∂_tH_t(a,b)). For α = a(t) < a: ∂_tH_t = (a−α)S_a(α,b)a′(t), A′(α)a′(t) = κ, so by (5.3) s = Q−(Q−1)(a−α)/(b−α) if A(α) ≤ M(b), and s = Q−(Q−1)(a−α)(b−α)/ℓ(A(α))² if A(α) ≥ M(b). For fixed b and α this is the segment described in (c), and on it U\* = s−(a+b)/2+t(1−s/Q)+H_t(a,b) is affine. For b ≥ c\* the points above the segment with α = c\* have t = Q: there U\* does not depend on s and is affine in a ∈ [c\*,b]. ∎

**5.7. "Only if" in Theorem 1(a).** Let F+y < 0, s > 1+(Q−1)β, K₀ as in 4.2, z₀ = K₀(a,b) = (a₀,b₀) ∈ (0,2]², a₀b₀/4 = 1−β. In (2.3) the bracket at z₀ is a₀b₀/4 for t = 0, and its derivative at t = 0+ is 1−s/Q−κa₀b₀/4 (use (5.3) with A(0) = 1 ≥ M(b₀) = b₀/2, ℓ(1) = 2, A′(0+)a′(0) = κ). This is (Q−s−(Q−1)(1−β))/Q < 0. So U\*(z₀,s) < s−(a₀+b₀)/2+a₀b₀/4 = U₁(z₀)+s−1, and 𝐁(x) ≤ 𝐁\*(x) ≤ U\*(z₀,s)+K₀F < s−1+β. ∎

## 6. Proofs of Theorem 4 and Corollary 5

**Theorem 4.** Put R(u) = r(Q(1−u)), 0 < u ≤ 1. Then R = 0 on [κ,1], 1+κQ(1−u) = Q(1−κu), and (2.1) becomes

Q∫_u^1 du′/(R(κu)−R(u′)) = ½, 0 < u < 1;  C\*(Q) = lim_{u→0}R(u).  (6.1)

*Comparison.* Let R̄ be continuous on (0,1], R̄ ≥ 0 on [κ,1], R̄(κu) > R̄(u′) for u′ ≥ u, and Q∫_u^1du′/(R̄(κu)−R̄(u′)) ≤ ½ for 0 < u < 1. Then R̄ ≥ R: if this is true on [u,1] and R̄(κu) < R(κu), then R̄(κu)−R̄(u′) < R(κu)−R(u′) for u′ ≥ u and the integral for R̄ is > ½, a contradiction; so it passes from [κ^j,1] to [κ^{j+1},1]. In the same way R̲ ≤ R if R̲ ≤ 0 on [κ,1], R̲(κu) > R̲(u′) for u′ ≥ u, and the integral for R̲ is ≥ ½.

*Lower bound in (a).* Let ϱ(v) = 2Q log((Q−1)(1−v)/v) for 0 < v ≤ κ; ϱ decreases and ϱ(κ) = 0. Let R̲(u) = ∫_u^κϱ for u ≤ κ, R̲ = 0 on [κ,1]. For u′ ≥ u 0 < R̲(κu)−R̲(u′) ≤ (u′−κu)ϱ(κu), so the integral is ≥ (Q/ϱ(κu)) log((1−κu)/((1−κ)u)) = (Q/ϱ(κu)) log(Q(1−κu)/u) = ½, because (Q−1)/κ = Q. So C\*(Q) ≥ ∫₀^κϱ = 2Q∫₀^κ dv/(1−v) = 2Q log Q (integrate by parts).

*Upper bound in (a).* We take R̄(u) = 2Q∫_u^1q with a decreasing q > 0 on (0,1). Then R̄(κu)−R̄(u′) ≥ 2Q(u′−κu)q(u′), so it is enough that

I(u) := ∫_u^1 du′/((u′−κu)q(u′)) ≤ 1 for 0 < u < 1;  then C\*(Q) ≤ 2Q∫₀¹q.  (6.2)

Let q(v) = av^{−1/a}. With u′ = us and s/(s−κ) = 1+κ/(s−κ)

I(u) = (u^{1/a}/a)∫_1^{1/u}s^{1/a}ds/(s−κ) = 1−u^{1/a}+(κu^{1/a}/a)∫_1^{1/u}s^{1/a−1}ds/(s−κ).

With s = 1/t we have κ∫_1^∞s^{1/a−1}ds/(s−κ) = κ∫₀¹t^{−1/a}dt/(1−κt) = Σ_{n≥1}κ^n/(n−1/a) ≤ a, hence

I(u) ≤ 1−(κu^{1/a}/a)∫₀^ut^{−1/a}dt/(1−κt) ≤ 1−(1/a)log(1/(1−κu)) ≤ 1.  (6.3)

So C\*(Q) ≤ 2Qa/(1−1/a).

*(b)* Let Λ = log Q → ∞. For a ≥ 2 Σκ^n/(n−1/a)−Λ = Σκ^n/(n(an−1)) ≤ 3/a; so we may take a = Λ+3/a, and (a) gives C\*(Q) ≤ 2Q(Λ+1+O(1/Λ)). To remove the 1, let M ≥ 1, 0 < ε < ½, θ(v) = (1−ε)min{log(1/(1−v)),M} and q(v) = (a+C₁/a)v^{−1/a}−θ(v). C₁, C₂, … depend only on M, ε. θ is nondecreasing and Lipschitz, 0 ≤ θ(v) ≤ C₂v; so q is positive and decreasing for large Q. Let A(v) = (a+C₁/a)v^{−1/a} ≥ a. As θ ≤ A/2, 1/q ≤ 1/A+θ/a²+2θ²/a³. Further ∫_u^1du′/(u′−κu) = log((1−κu)/((1−κ)u)) ≤ Λ+log(1/u), so ∫_u^1u′du′/(u′−κu) ≤ 1+u(Λ+log(1/u)) ≤ Λ+2 and ∫_u^1θ(u′)du′/(u′−κu) ≤ θ(u)(Λ+log(1/u))+C₃ ≤ θ(u)Λ+C₄. With (6.3), y := (1/a)log(1/(1−κu)) and Λ ≤ a

I(u) ≤ (1−y)/(1+C₁/a²)+θ(u)/a+C₅/a²,

where C₅ does not depend on C₁. For large Q we have θ(u) ≤ (1−ε/2)log(1/(1−κu)) = (1−ε/2)ay on (0,1) (κ → 1; for u ≥ 1−e^{−M} the left side is constant). So I(u) ≤ 1−(ε/2)y−(C₁/(2a²))(1−y)+C₅/a². Take C₁ = 4C₅. If y ≤ ½, then I(u) ≤ 1; if y ≥ ½, then I(u) ≤ 1−ε/4+C₅/a² ≤ 1 for large Q. By (6.2) C\*(Q)/(2Q) ≤ (a+C₁/a)/(1−1/a)−∫₀¹θ = Λ+1−(1−ε)(1−e^{−M})+O(1/Λ). Let Q → ∞, then M → ∞, ε → 0; with (a) we get C\*(Q)/(2Q)−log Q → 0.

*(c)* Put R = 2QR₁ and 𝓁 = log(1/κ); then ∫_u^1du′/(R₁(κu)−R₁(u′)) = 1 for 0 < u < 1, and R₁(κu) = 1−u for κ ≤ u < 1. We show C\*(Q)/(2Q) = R₁(0+) = 1+(1+o(1))κ𝓁; since 2Qκ = 2(Q−1), this is the claim.
Lower bound: let R₁(κ³) = 1+ρ. The equation at u = κ² is (1−κ)/(1+ρ)+κ log((1+ρ)/(κ+ρ)) = 1. If ρ ≤ 2κ𝓁, then the logarithm is ≥ 𝓁−log(1+2𝓁), so 1+ρ ≥ (1−κ)(1+κ(𝓁−log(1+2𝓁))) and ρ ≥ (1−o(1))κ𝓁; and R₁(0+) ≥ 1+ρ.
Upper bound: let 0 < ε < 1, η = (1+3ε)κ𝓁, v₁ = κ^{2+ε}, ϱ(v) = (1+η)/κ for v₁ ≤ v ≤ κ, ϱ(v) = ((1+η)/κ)(v₁/v)^{1/2} for 0 < v < v₁, ϱ = 0 for v > κ, and R̄(u) = ∫_u^1ϱ. As ϱ ≥ (1+η)/κ on (0,κ], R̄(κu) ≥ (1+η)(1−u), and R̄(κu)−R̄(u′) ≥ (1+η)(u′−κu)/κ for u ≤ u′ ≤ κ. For u ≥ κ the integral ∫_u^1du′/(R̄(κu)−R̄(u′)) is ≤ 1/(1+η). For v₁ ≤ u < κ it is ≤ (1+η)^{−1}[1+κ log(κ/(u(1−κ)))] ≤ (1+η)^{−1}[1+(1+ε)κ𝓁+O(κ²)]. For u < v₁ the parts over [κ,1], [v₁,κ], [u,v₁] are ≤ (1+η)^{−1} times 1, (1+ε)κ𝓁+O(κ²) and 2κ/(1−κ), respectively; for the last one use R̄(κu)−R̄(u′) ≥ (1−κ)u′ϱ(u′). So the integral is ≤ 1 for small κ, and by the comparison C\*(Q)/(2Q) ≤ R̄(0+) = (1+η)(1+v₁/κ) = 1+(1+3ε+o(1))κ𝓁. ∎

**Corollary 5.** The first claims are trivial. *Monotonicity in d:* divide the 2^{d+1} children of a cube in ℝ^{d+1} into 2^d pairs, and give both cubes of a pair the data of the corresponding child in ℝ^d; by induction on the depth of the tree every strategy for d is realized for d+1. Let U^∞ = sup_dU^{(d)}, a limit of an increasing sequence of functions that are concave on admissible segments; so U^∞ is concave on them. It satisfies Lemma 1(b), (4.2) and U^∞(·,1) = U₁. It satisfies (iii) of Lemma 2 for s > 1: in the proof there take W = 2^jε, so λ = 2^{−j}, use Lemma 1(a) for d ≥ j, and let first d → ∞ and then j → ∞. Section 5.5–5.6 used only these properties of U\*_±. So U^∞ ≥ U\*, i.e. U^{(d)} ↑ U\*. sup_d𝐁^{(d)} is concave in x₃, and by (1.2) it has the same Legendre transform in x₃ as 𝐁\*; so they agree for x₃ > |x₁|x₅. If c < C\*(Q), then U\*(0,−c,Q) > 0, so U^{(d)}(0,−c,Q) > 0 and C^{(d)}(Q) ≥ c for large d. The strict inequalities are proved in 8.9. ∎

## 7. Proof of Theorem 2(a) and of the lower bounds in (b), (c)

Let d = 1, U = U^{(1)}, g = U(·,Q) (multipliers ±1 are enough). We use only Lemma 1 for steps with probabilities ½, ½, and g(0,b) = Q−b/2, g(b,b) ≥ 0. For 0 ≤ a ≤ b concavity in a gives

g(a,b) ≥ (1−a/b)(Q−b/2).  (7.1)

**Step 1 (jumps over w = Qm).** Let q = (Q−1)/(2Q). *For n ≥ 0: g(2Q(1−2^{−n}),Q) ≥ 2^{−n}(1+q)^nQ/2.* For n = 0 this is g(0,Q) = Q/2. Let ε = 2^{−n}, n ≥ 1, z = (2Q(1−ε),Q), z₊ = (2Q(1−2ε),Q), z₋ = (2Q,Q), D = (Q−1)/2. Split (z,w = Q,m = 1) into (z₊,w₊ = Q+D,m₊ = 1+D/Q = 1+q) and (z₋,w₋ = Q−D,m₋ = 1). Then V(z₊,w₊,m₊) = (1+q)g(z₊), and U(2Q,Q,(Q+1)/2) ≥ 0, because (2Q,Q,(Q+1)/2) is the midpoint of (2Q,0,Q), where U = Q−Q = 0, and of (2Q,2Q,1), where U ≥ 0. So g(z) ≥ ½(1+q)g(z₊).

**Step 2.** Fix n ≥ 1, ε = 2^{−n}, E = (1+q)^n−1, ξ = E/2. Consider ζ ↦ g(2Q(1+ζ),Q) on [−ε,ξ]. At ζ = −ε it is ≥ ε(1+E)Q/2 (Step 1), at ζ = ξ it is ≥ −(Qξ/2)(1+ξ/(1+ξ)) by (7.1). The linear interpolation has at ζ = 0 the value (Qεξ/(2(ε+ξ)))(E−ξ/(1+ξ)) ≥ QεξE/(4(ε+ξ)) = QE²/(8(1+2^{n−1}E)) =: v₀, and the slope −(Q/2)(1+λ) with λ = (εE+ξ²/(1+ξ))/(ε+ξ) ≤ E. By concavity

g(2Q(1+ζ),Q) ≥ v₀−(Q/2)(1+E)ζ for 0 ≤ ζ ≤ ξ.  (7.2)

The right side is positive for ζ < x₀ := 2v₀/(Q(1+E)) = E²/(4(1+E)(1+2^{n−1}E)), and x₀ ≤ E/2 = ξ.

**Step 3 (the corner).** Let 0 < x < ν < x₀. On the line b = 2Q(1+ν) g is ≥ 0 at a = b and > 0 at a = Q by (7.2); so g(2Q(1+x),2Q(1+ν)) > 0. On the line a = 2Q(1+x) g is > 0 at b = 2Q(1+ν) (just proved) and at b = Q by (7.2); so g(2Q(1+x),2Q(1+x)) > 0. By (1.2) C(Q) > 2Q(1+x). Let x → x₀.

This proves (a). For Q → 1 (δ′ = Q−1, n = ⌊log₂(1/(δ′log₂²(1/δ′)))⌋) it gives C(Q)−2Q ≥ (1/8+o(1))δ′²log₂²(1/δ′). The sharp constant 1/6 needs one more idea.

**7.2. The lower bounds in (b), (c).** Let d ≥ 1, N = 2^d, K_d = (N−1)/log N, κ = 1−1/Q → 0, 𝓁 = log(1/κ), δ = K_dκ𝓁 (for d = 1 this is κlog₂(1/κ)), and y(u,v) = U^{(d)}(z,Q)/Q at the point z: a = 2Q(1−u), b = 2Q(1−v), u,v ≤ 1. (All splittings below are along coordinate lines, so the proof works for multipliers ±1.) y is symmetric, concave in u and in v, y(u,u) ≥ 0, y(1,v) = v. (7.1) holds for every class and is y(u,v) ≥ v(u−v)/(1−v) for v ≤ u ≤ 1. Let 0 ≤ u ≤ 1, D = (Q−1)(1−u). By Lemma 1(a) we may split the point (u,v) with w = Q, m = 1 into (u,Nv), w₊ = Q+(N−1)D, m₊ = w₊/Q with probability 1/N and (u,0), w₋ = Q−D, m₋ = 1 with probability 1−1/N. The second point lies on the segment from (a,b,s) = (0,2Q,Q), where U = 0, to (2Q,2Q,1), where U ≥ 0; so U ≥ 0 there. Hence y(u,v) ≥ N^{−1}(1+(N−1)κ(1−u))y(u,Nv), and since y(u,1) = u,

y(u,N^{−n}) ≥ N^{−n}u(1+n(N−1)κ(1−u)), 0 ≤ u ≤ 1, n ≥ 0.  (7.3)

Let F_κ(u,ν) = [y(u,−δν)+δuν]/δ² for 0 ≤ u ≤ 1 and ν ≥ −1/δ, and F = liminf_{κ→0}F_κ (values in (−∞,∞]). Then

(P1) F is concave in u and in ν (a liminf of concave functions is concave);
(P2) F(u,ν) ≥ −(1−u)ν² for ν ≥ 0 (by (7.1): v(u−v)/(1−v)−uv = −v²(1−u)/(1−v));
(P3) F(u,ν) ≥ F(u,ν′)+u(1−u)(ν′−ν) for ν < ν′. *Proof:* take n = ⌊log(1/(κ𝓁²))/log N⌋ and ν_n = −N^{−n}/δ; then |ν_n| is between 𝓁/K_d and N𝓁/K_d. By (7.3) F_κ(u,ν_n) ≥ u(1−u)|ν_n|·n(N−1)κ/δ = u(1−u)|ν_n|·(n log N)/𝓁, and (n log N)/𝓁 → 1. By concavity F_κ(u,ν) ≥ [(ν′−ν)F_κ(u,ν_n)+(ν−ν_n)F_κ(u,ν′)]/(ν′−ν_n); let κ → 0.

**Lemma 4.** *(P1)–(P3) imply F ≥ F\* on [0,1]×ℝ, F\* as in Theorem 2(c).*

*Proof.* For ν ≥ ½ this is (P2). Let 0 ≤ ν ≤ ½. For u² ≤ 2ν ≤ 1 we have F\*(u,ν) = −ν²+uς(ν), ς(ν) = 1/12−ν+(2/3)(2ν)^{3/2}. One checks that F\* is C¹ (at ν = u²/2 both formulas give u/12−u³/2+5u⁴/12 and the u-derivative 1/12−u²/2+2u³/3) and that F\*(u,½) = −(1−u)/4. Also ∂_uuF\* = 2ν−u² for ν < u²/2 and 0 for ν > u²/2. Let e(ν) = sup_u(F\*−F)₊(u,ν); by (P2) e(½) = 0, and e(ν) < ∞. Let 0 < h < ν ≤ ½, ν′ = ν−h, and u\* = (2ν)^{1/2}. For u ≥ u\* F\*(u,ν′) = F\*(u,ν)+u(1−u)h, so by (P3) F(u,ν′) ≥ F\*(u,ν′)−e(ν). For 0 ≤ u ≤ u\* we use concavity of F(·,ν′) between u = 0, where F ≥ −ν′² = F\*, and u\*: F(·,ν′) is ≥ the chord of F\*(·,ν′) over [0,u\*] minus e(ν), and the chord is ≥ F\*(·,ν′)−4h², because −∂_uuF\*(·,ν′) = u²−2ν′ ≤ 2h on [(2ν′)^{1/2},u\*] and 0 to the left of it: the distance from the chord is at most u\*·2h·(u\*−(2ν′)^{1/2}) ≤ u\*·2h·(2h/u\*). So e(ν−h) ≤ e(ν)+4h², and with h → 0 we get e = 0 on (0,½]. For ν ≤ 0 use (P3) with ν′ > 0 and let ν′ → 0. ∎

*End of the proof.* Fix u₁ ∈ (0,1) and ϵ > 0, f₁ = (u₁−u₁⁴)/12−ϵ > 0. By Lemma 4, for small κ F_κ(u₁,0) ≥ f₁ and F_κ(u₁,ν₁) ≥ −C with ν₁ = u₁²/2, so by concavity F_κ(u₁,ν) ≥ f₁−C₁ν on [0,ν₁], C₁ = C₁(u₁). So y(u₁,−ζ) ≥ δ²f₁−(u₁+C₁δ)ζ for 0 ≤ ζ ≤ δν₁; this is > 0 for ζ < x₀ := δ²f₁/(u₁+C₁δ). As in Step 3 (with a = 2Q(1−u₁) in place of a = Q) we get y(−x,−x) > 0 for 0 < x < x₀, and C^{(d)}(Q) ≥ 2Q(1+x₀). So liminf (C^{(d)}(Q)−2Q)/δ² ≥ 2f₁/u₁ → (1−u₁³)/6 (ϵ → 0) → 1/6 (u₁ → 0). Since δ/((Q−1)log(1/(Q−1))) → K_d, this is "≥" in Theorem 2(b); Lemma 4 is "≥" in (c). ∎

*Remark.* The mechanism: at a = 2Q the unweighted-type bound (2Q−a)(2Q−b)/(4Q) vanishes; every jump over w = Qm that doubles 2Q−a multiplies the value by (1+q)/2 instead of ½, so the slope at a = 2Q is larger by a factor 1+O(δ log(1/δ)), and the graph crosses 0 at a distance of the order δ log(1/δ) behind 2Q. The resulting gain at b = 2Q is of second order.

## 8. Proof of Theorem 2(b), (c) (upper bounds by an explicit supersolution) and of Theorems 7, 8

d ≥ 1 and |ε_J| ≤ 1. N = 2^d, K_d = (N−1)/log N, κ = 1−1/Q, 𝓁 = log(1/κ), δ = K_dκ𝓁. (For the source: N = 2, K_d = 1/log 2, δ = κlog₂(1/κ).)

**8.1. A criterion.** Let T > 1 and use the coordinates u = 1−a/(2QT), v = 1−b/(2QT); so |x|/Q = T|u−v|, the region min(a,b) ≤ 0 is max(u,v) ≥ 1, and u = v = 0 is the point x = 0, −y = 2QT. We write ζ = (u,v); admissible lines have du·dv ≤ 0.

**Lemma 3.** Let y_p(u,v), 0 ≤ p ≤ 1, be continuous symmetric functions on (−∞,1]² such that
(A) y_p is concave on admissible segments and does not decrease in p;
(B) y_p(t,t) ≥ κp for t < 1, and y_p(1,v) > 1−T(1−v) for v < 1;
(C) with ȳ_p = min{y_p, 1−T|u−v|} for u,v < 1 and ȳ_p = 1−T|u−v| otherwise: if ζ₊−ζ₋ is admissible, ζ = ζ₊/N+(1−1/N)ζ₋ and p₊ := ȳ₀(ζ₊) > 0, then ȳ₀(ζ) ≥ (1/N)ȳ₀(ζ₊)+(1−1/N)ȳ_{p₊}(ζ₋).
*Then U^{(d)}(z,Q) ≤ Qȳ₀(ζ). If y₀(0,0) ≤ 0, then C^{(d)}(Q) ≤ 2QT.*

*Proof.* By (B) ȳ_p = 1−T|u−v| near the points of {u = 1, v < 1} and {v = 1, u < 1}, and an admissible segment through (1,1) does not meet {u,v < 1} near this point; so ȳ_p is concave on all admissible segments in ℝ². Let Ū(z,s) = Q min_{0≤p≤1}[ȳ_p−p(1−s/Q)], 1 ≤ s ≤ Q. It is concave on segments with admissible z-direction, it does not decrease in s, and Ū(z,Q) = Qȳ₀.
*Obstacle:* Ū(z,1) ≥ 1_{y≥0}−|x|. For max(u,v) ≥ 1: Q−|x|−(Q−1)p ≥ 1−|x|. For v ≤ u < 1 (so y < 0) we need ȳ_p ≥ κp−T|u−v|; this holds for y_p at u = v and at u = 1 by (B), hence between by concavity.
*Monotonicity:* (C) with ζ₊ = ζ₋ gives ȳ_p = ȳ₀ at a point where p = ȳ₀ > 0, so Ū(z,s) ≤ sȳ₀ there; where ȳ₀ ≤ 0, Ū(z,s) ≤ Qȳ₀ ≤ sȳ₀ (p = 0). As Ū is concave in s, Ū(z,s)/s does not decrease in s. So V̄ = mŪ(z,w/m) does not increase in m, and V̄(z,w,m) ≤ wȳ₀ always.
*One step:* let (z,w) = N^{−1}Σ(z_i,w_i) be a splitting into N children along an admissible line, min m_i = 1, w ≤ Q. We show N^{−1}ΣV̄(z_i,w_i,m_i) ≤ Ū(z,w), i.e. ≤ Qȳ_p(ζ)−p(Q−w) for every p ∈ [0,1]. If w_i ≤ Q, then V̄(z_i,w_i,m_i) ≤ Ū(z_i,w_i) ≤ Qȳ_q(ζ_i)−q(Q−w_i) for every q ∈ [0,1]. If w_i > Q, then V̄(z_i,w_i,m_i) ≤ w_ip_i = Qp_i+p_i(w_i−Q), p_i = ȳ₀(ζ_i) ≤ 1, and this is ≤ Qȳ_q(ζ_i)−q(Q−w_i) for every q ≥ p_i. So if p_i ≤ p for all i with w_i > Q, take q = p and use the concavity of ȳ_p. Otherwise let j be an index with w_j > Q and the largest p_j; p_j > p ≥ 0. Take q = p_j for i ≠ j and use the concavity of ȳ_{p_j} (the points ζ_i, i ≠ j, have a mean ζ₋ with ζ = ζ_j/N+(1−1/N)ζ₋) and (C): the mean is ≤ Q[(1/N)ȳ₀(ζ_j)+(1−1/N)ȳ_{p_j}(ζ₋)]−p_j(Q−w) ≤ Qȳ₀(ζ)−p_j(Q−w) ≤ Qȳ_p(ζ)−p(Q−w).
Going down the tree we get U^{(d)} ≤ Ū; if y₀(0,0) ≤ 0, then U^{(d)}(0,−2QT,Q) ≤ 0, and C^{(d)}(Q) ≤ 2QT by (1.2). ∎

**8.2. The function.** Fix 0 < ε ≤ 1/10. "κ small" means: κ ≤ κ(ε,d). Notation u₊ = max(u,0).

*Constants.* K = (1+ε)K_d, so κK𝓁 = (1+ε)δ. Let σ be a fixed C¹ function, piecewise C², with σ = 1 on (−∞,0], σ(1) = 0, σ concave, σ(u) ≤ (1+ε)(1−u) on [0,1] (for example, with e = ε/(2+2ε): σ = 1−u²/(4e(1−e)) on [0,2e], σ = (1−u)/(1−e) on [2e,1]). Let C_σ = 4max|σ′|+6max|σ″|, θ = ε/(2C_σ), **r = θδ**. Let λ = (1+ε)⁶/(1−ε), μ = (1+ε)³/(1−ε), c = λ/12, u₀ = ε²/8, **T = 1+(c+3ε)δ²**.

*The function G.* Let G\*(u,ν) = F\*(u,ν)+(1−u)ν² for 0 ≤ u ≤ 1, ν ≥ 0, i.e. with s = (2ν)^{1/2}

G\* = (u−u⁴)/12−u(1−u)ν+(1−u)ν² if s ≤ u,  G\* = (u/12)(1−s)³(1+3s) if u ≤ s ≤ 1,  G\* = 0 if s ≥ 1.

G\* is C¹; −G\*_ν = (1−u)(u−2ν) resp. u(1−s)², G\*_νν = 2(1−u) resp. 2u(1/s−1) ≤ 2(1−u), G\*_uu = 2ν−u² ≤ 0 resp. 0. Put ψ(u) = (2/ε)min(u,u₀) and

G(u,ν) = λG\*(u,ν/μ)+(ε/2)(1−u)(ψ(u)−ν)₊².

(G1) G ≥ 0; G = 0 for ν ≥ 1, for u = 1 and for u = 0; G_ν ≤ 0; G_νν ≤ (2−ε)(1−u) (since λ/μ² = 1−ε).
(G2) G_uu ≤ (4/ε)1_{u<u₀} (at u₀ the slope of ψ jumps down); G_u(0+,ν) ≤ λ/12 = c.
(G3) If κ is small, then −G_ν(u,0) ≥ (1+ε)σ(u)u[2−log(1+u/r)/𝓁] for 0 ≤ u ≤ 1.
*Proof of (G3).* −G_ν(u,0) = (λ/μ)u(1−u)+2(1−u)min(u,u₀), λ/μ = (1+ε)³. For u ≤ u₀ this is ≥ 3u(1−u) ≥ 2(1+ε)²u(1−u). For u ≥ u₀ we have log(1+u/r) ≥ log(u₀/(θK_dκ𝓁)) ≥ (1−ε)𝓁 for small κ, so the right side is ≤ (1+ε)³u(1−u). ∎

*The function R.* Let h₂ on [0,1] be given by h₂(0) = h₂′(0) = 0, h₂″ = ε+(4/ε)1_{u<u₀}; so 0 ≤ h₂ ≤ ε. Let h₃(u) = h₂(u)−(ε/2)(1−u)ψ(u)²; by (G2) h₃(0) = h₃′(0) = 0, h₃ is convex, h₃″ ≥ ε, and 0 ≤ h₃ ≤ h₂. Put

R(u,v) = G(u,−v/δ)−cu−h₂(u) for v ≤ 0 ≤ u;  R(u,v) = −max(cu⁴,cv⁴)−h₃(u)−h₃(v) for u,v ≥ 0;  R = 0 for u,v ≤ 0,

and symmetrically for u ≤ 0 ≤ v. As G(u,0)−cu−h₂(u) = −cu⁴−h₃(u), R is continuous. By (G1) R ≤ 0.

*The entropy.* Let φ(x) = x log x−x+1+A(x−1−log x), x ≥ 1, where A = A(d) ≥ 0 is the number from Lemma 5 below (for d = 1 one can take A = 0), and φ\*(ω) = (ω−1)φ′(ω)−φ(ω) = ω−1−log ω+A(log ω−1+1/ω). φ is convex, φ(1) = φ′(1) = 0, 1/x ≤ φ″(x) ≤ (1+A)/x, and φ\* increases from 0 to ∞ ((φ\*)′ = (ω−1)φ″(ω)). For ω ≥ 1 let

Φ_ω(π) = r²φ(π/r²) for π ≥ r²ω,  Φ_ω(π) = r²[φ(ω)+φ′(ω)(π/r²−ω)] for r² ≤ π ≤ r²ω;  Φ = Φ₁.

Φ_ω is C¹, convex and nondecreasing in π, nonincreasing in ω, Φ ≥ 0, Φ_ω(r²) = −r²φ\*(ω). Let ω = ω(p) be defined by p = (1−C₁κ)Kr²φ\*(ω), with a constant C₁ = C₁(d) chosen in 8.4.

*Definition.* B(u,v) = Tuv for u,v ≥ 0, B(u,v) = T(u−v)v/(1−v) for v ≤ 0, v ≤ u, B symmetric; and

**y_p = B+δ²R+κKσ(u)σ(v)[2𝓁u₊v₊−Φ_{ω(p)}(π)],  π = (u₊+r)(v₊+r).**  (8.1)

y_p is continuous and symmetric, it does not decrease in p, and y₀(0,0) = −κKΦ(r²) = 0. We prove (A)–(C) for small κ. Then C^{(d)}(Q) ≤ 2QT = 2Q(1+(c+3ε)δ²). Since c → 1/12 as ε → 0 and δ/((Q−1)log(1/(Q−1))) → K_d as Q → 1, this and 7.2 prove Theorem 2(b).

(Meaning: Tuv, (u−v)v/(1−v) are the unweighted-type functions. The term with K is the gain of the jumps over w = Qm; it is of the size κK_dlog(1/v)·uv(1−u) for small v, and the coefficient K_d is sharp by Lemma 5. R is the second-order correction: for v < 0 the slope of the gain at v = 0 is bent back to 0 with the least loss, and this is the function G\*.)

**8.3. (A).** Let κ be small, Λ\* = log((1+r)²/r²)+A and m = 2𝓁−Λ\* = 2log(θK_d𝓁/(1+r))−A; so 2m ≥ 1+A. For p ≤ 1 we have ω−1−log ω ≤ φ\*(ω) ≤ 0.7r^{−2} (as K > 1/log 2), hence ω ≤ r^{−2}. As φ′(x) ≤ log x+A and φ(x) ≤ xφ′(x), we get for r² ≤ π ≤ (1+r)²

0 ≤ Φ′_ω(π) ≤ Λ\* = 2𝓁−m,  Φ_ω(π) ≤ πΛ\*.  (8.2)

*Concavity in v.* By symmetry this is enough for the coordinate directions. Fix u < 1.

*0 ≤ u < 1, 0 < v < 1.* Here π = (u+r)(v+r), π−uv ≤ 3r. By (8.2) 2𝓁uv−Φ_ω ≥ mπ−6𝓁r and 2𝓁u−(u+r)Φ′_ω ≥ m(u+r)−2𝓁r. As σ′ ≤ 0, σ″ ≤ 0,

∂_vv{σ(v)[2𝓁uv−Φ_ω(π)]} = σ″[2𝓁uv−Φ_ω]+2σ′[2𝓁u−(u+r)Φ′_ω]−σ(u+r)²Φ″_ω ≤ −σ(v)(u+r)²Φ″_ω(π)−2m|σ′(v)|(u+r)+C_σ𝓁r.

Since κK𝓁rC_σ = (1+ε)δ·θδC_σ ≤ εδ² and R_vv ≤ −h₃″ ≤ −ε, B_vv = 0, we get

∂_vv y_p ≤ −κKσ(u)[σ(v)(u+r)²Φ″_ω(π)+2m|σ′(v)|(u+r)] ≤ 0.  (8.3)

For p = 0: (u+r)²Φ″(π) ≤ (1+A)(u+r)²/π = (1+A)(u+r)/(v+r), and 1−σ(v) ≤ v|σ′(v)| since σ is concave, σ(0) = 1; so (1−σ(v))(u+r)²Φ″ ≤ (1+A)|σ′(v)|(u+r) ≤ 2m|σ′(v)|(u+r). Hence

**−∂_vv y₀(u,v) ≥ κKσ(u)(u+r)²Φ″(π) = κKσ(u)∂_vv[Φ((u+r)(v+r))] for 0 ≤ u < 1, 0 < v < 1.**  (8.4)

(The term −δ²max(cu⁴,cv⁴) of δ²R was only estimated by ≤ 0 in the second derivative; so (8.3), (8.4) hold also without this term.)

*0 ≤ u < 1, v < 0.* The term with Φ_ω does not depend on v, (u−v)v/(1−v) = 1+v−u−(1−u)/(1−v), and by (G1) G_νν = 0 for v < −δ. So ∂_vv y_p = −2T(1−u)/(1−v)³+G_νν(u,−v/δ) ≤ 0 for small κ.
*0 ≤ u < 1, v = 0.* The slope of y_p from the left is Tu−δG_ν(u,0). The slope from the right is Tu+κKσ(u)[2𝓁u−(u+r)Φ′_ω(r(u+r))], because σ′(0) = 0, h₃′(0) = 0 and max(cu⁴,cv⁴) has the derivative 0 at v = 0. As Φ′_ω(π) ≥ φ′(π/r²) ≥ log(π/r²), it is ≤ Tu+κKσ(u)u[2𝓁−log(1+u/r)], and κK𝓁 = (1+ε)δ; so by (G3) the slope does not increase at v = 0.
*u < 0, v < 0.* y_p = B+κKr²φ\*(ω); B is concave in v for v ≤ u and linear in v for u ≤ v ≤ 0; at v = u its slope jumps from −Tu/(1−u) > 0 to Tu/(1−u) < 0.
*u < 0, 0 < v < 1.* y_p = T(v−u)u/(1−u)+δ²[G(v,−u/δ)−cv−h₂(v)]−κKσ(v)Φ_ω(r(v+r)). The first term is linear in v. By (G2) the second one has the second derivative ≤ −εδ² (at v = u₀ the slope jumps down). The third one contributes at most κK[|σ″|(Φ_ω)₊+2|σ′|rΦ′_ω] ≤ κK𝓁rC_σ ≤ εδ² (by (8.2) Φ_ω ≤ 2r·2𝓁).
*u < 0, v = 0.* The slope from the left is Tu/(1−u), the slope from the right is Tu/(1−u)+δ²[G_u(0+,−u/δ)−c]−κKrΦ′_ω(r²), which is not larger, by (G2).

*Admissible directions.* The lines u = 0, v = 0, u = u₀, v = u₀ and the diagonal divide {u,v < 1} into pieces, on which y_p is C¹ with piecewise continuous second derivatives. On them ∂_u∂_v y_p ≥ 0 for small κ: for u,v > 0 it is T+O(δ) (constants depending on ε, d; note πΦ″_ω ≤ 1+A and (8.2)); for v < 0 < u it is T/(1−v)²−δG_uν(u,−v/δ), and the last term is O(δ) and vanishes for v < −δ; for v < u < 0 it is T/(1−v)². With the concavity in u and in v we get second derivatives ≤ 0 in the directions with du·dv ≤ 0. On the four lines only one first derivative jumps, and by the concavity in u and in v it jumps in the right direction. On the diagonal, for u,v > 0 the function −max(cu⁴,cv⁴) is concave on every segment, and for u,v < 0 the derivative of B in the direction (du,dv), du > 0 ≥ dv, changes from T(du−dv)|v|/(1−v) to −T(du−dv)|v|/(1−v). This proves (A).

**8.4. (B).** *u = 1.* σ(1) = 0, B(1,v) = Tv, and R(1,v) ≥ −c−2ε by the definitions (G(1,·) = 0, h₃ ≤ h₂ ≤ ε). So y_p(1,v) ≥ Tv−(c+2ε)δ² > Tv−(T−1) = 1−T(1−v).
*Diagonal.* Let ω = ω(p), Λ = φ′(ω). By (8.2) Λ ≤ 2𝓁, and Λ² ≤ C₂φ\*(ω) with C₂ = C₂(A) (φ′(ω) ≤ (1+A)(ω−1), φ\*(ω) ≥ (ω−1)²/2−O((ω−1)³) near ω = 1, and φ′(ω)² = O(log²ω), φ\*(ω) ≥ ω−1−log ω for large ω). Let C₁ = 3C₂K_d. For t ≤ 0: y_p(t,t) = κKr²φ\*(ω) ≥ κp. Let 0 < t < 1, π = (t+r)². For small κ δ²|R(t,t)| ≤ 0.01t² (R(t,t) = O(t²)).
If π ≤ r²ω, then −Φ_ω(π) = r²φ\*(ω)−(2rt+t²)Λ. Here κKt²Λ ≤ 0.01t², 1−σ(t)² ≤ C(ε)t² and κKr²φ\*(ω) ≤ 1.1κ. So

y_p(t,t) ≥ 0.9t²−2κKrΛt+κKr²φ\*(ω) ≥ κKr²φ\*(ω)−(κKrΛ)²/0.9 ≥ κKr²φ\*(ω)(1−κKC₂/0.9) ≥ κp.

If π = r²x₁, x₁ > ω, then κp ≤ κKr²φ\*(x₁) and Φ_ω(π) = r²φ(x₁). For t ≤ r we have x₁−1 ≤ 3t/r, and φ(x₁), φ\*(x₁) ≤ (1+A)(x₁−1)²/2 ≤ 4.5(1+A)t²/r²; for t ≥ r we have Φ_ω(π) ≤ 2𝓁π ≤ 8𝓁t² and φ\*(x₁) ≤ (1+A)x₁ ≤ 4(1+A)t²/r². Since κK𝓁 is small, y_p(t,t) ≥ 0.9t² ≥ κp.

**8.5. (C).** **Lemma 5.** There is A = A(d) ≥ 0 such that for all x ≥ 1, ω ≥ 1 with K_dφ\*(ω) ≤ (√x−1)² and all ξ ∈ [1,ω]

(1/N)φ(x)+(1−1/N)φ(ξ)−φ(x/N+(1−1/N)ξ) ≥ (1−1/N)[φ(ξ)−φ(ω)−φ′(ω)(ξ−ω)].  (8.5)

*Proof.* The left side minus the right side is (1/N)φ(x)+(1−1/N)[φ(ω)+φ′(ω)(ξ−ω)]−φ(x/N+(1−1/N)ξ), a concave function of ξ. At ξ = ω it is ≥ 0, because φ is convex. At ξ = 1 it is (1/N)φ(x)−φ(1+(x−1)/N)−(1−1/N)φ\*(ω) ≥ J(√x), where, since (1−1/N)/K_d = (log N)/N,

J(s) = (1/N)φ(s²)−φ(1+(s²−1)/N)−((log N)/N)(s−1)².

The terms of J without A are ((log N)/N)(2s−1)−O(log s) for s → ∞, so they are positive for s ≥ s₀(d). The coefficient of A in J is log(1+(s²−1)/N)−(1/N)log s² ≥ 0, and it is ≥ c₀(s−1)² on [1,s₀] with some c₀ = c₀(d) > 0 (strict concavity of log). So J ≥ 0 for s ≥ 1 if A is large enough. ∎

(For d = 1 A = 0 is enough: then J(1) = 0 and J′(s) = log 2−s log(1+s^{−2}) ≥ 0 for s ≥ 1, since s log(1+s^{−2}) decreases from log 2. The leading terms at ∞ cancel exactly for the constant K_d; with a smaller constant (8.5) is false for large x.)

*Reductions.* Let ζ₊ = (u₊,v₊), ζ₋ = (u₋,v₋), ζ = (u,v) = ζ₊/N+(1−1/N)ζ₋ as in (C), p₊ = ȳ₀(ζ₊) > 0. By symmetry let u₊ ≥ u₋, v₊ ≤ v₋. If ȳ₀(ζ) = 1−T|u−v|, (C) follows from ȳ_p ≤ 1−T|u−v| and concavity; if max(u₋,v₋) ≥ 1, then ȳ_{p₊}(ζ₋) = ȳ₀(ζ₋) and (C) is concavity of ȳ₀. So let u,v,u₋,v₋ < 1 and ȳ₀(ζ) = y₀(ζ). If u₊ < 1, then y₀(ζ₊) > 0 and so u₊,v₊ > 0, because all three terms in (8.1) are ≤ 0 for min(u₊,v₊) ≤ 0. If u₊ ≥ 1, then p₊ = 1−T(u₊−v₊) > 0 gives v₊ > 0. So **u₊ > 0 and 0 < v₊ ≤ v₋ < 1.** Let F(τ) be the function y₀ at the point ζ₋+τ(ζ₊−ζ₋), continued linearly beyond the point with u = 1 (if u₊ > 1). F is concave, and F(1) ≥ ȳ₀(ζ₊): for u₊ > 1 note that at u = 1 y₀(1,v) > 1−T(1−v) and that the slope of F there is not smaller than the slope of 1−T(u−v), because ∂_uy₀(1−,v) ≥ −1 and ∂_vy₀(1,v) ≤ T for small κ. So it is enough to prove 𝒟 ≥ (1−1/N)Γ, where

𝒟 = F(1/N)−(1/N)F(1)−(1−1/N)F(0),  Γ = y_{p₊}(ζ₋)−y₀(ζ₋) = κKσ(u₋)σ(v₋)[Φ−Φ_ω](π₋),

ω = ω(p₊), π₋ = (max(u₋,0)+r)(v₋+r). By concavity 𝒟 does not increase if ζ₊ or ζ₋ is moved along the line towards the other point.
*(i)* If u₊ > 1, we replace ζ₊ by the point (1,v′) of the line, v₊ ≤ v′ ≤ v₋ (F is not changed on [0,1/N], as u < 1). With this new ζ₊ (or the old one, if u₊ ≤ 1)

p₊ ≤ (T+2κK𝓁)u₊v₊  (8.6)

(by (8.1), since R ≤ 0 and Φ ≥ 0; for the old u₊ > 1 p₊ ≤ 1−T+Tv₊ ≤ Tv′).
*(ii)* If u₋ < 0, we replace ζ₋ by the point (0,v″) of the line, v″ ≤ v₋. This does not decrease Γ: σ(u₋) = σ(0) = 1, σ(v″) ≥ σ(v₋), and Φ−Φ_ω is nonincreasing in π. (Also v₊ ≤ v″, because u₊ > 0.)
So let **0 ≤ u₋ ≤ u₊ ≤ 1, 0 < v₊ ≤ v₋ < 1** and (8.6). As the term −δ²max(cu⁴,cv⁴) is concave on the line, we may also omit it in y₀; let y♭ be the rest. y♭ has bounded second derivatives in the square, and by the end of 8.3 y♭_uv = T+O(δ).

*Decomposition.* Let f(s,t) = y♭(u₋+s(u₊−u₋), v₋+t(v₊−v₋)), ϖ = 1/N. Then f(ϖ,ϖ)−ϖf(1,1)−(1−ϖ)f(0,0) = 𝒟_u+𝒟_v+X with 𝒟_u = f(ϖ,0)−ϖf(1,0)−(1−ϖ)f(0,0), 𝒟_v = f(0,ϖ)−ϖf(0,1)−(1−ϖ)f(0,0) and

X = ∫∫_{[0,ϖ]²}f_st−ϖ∫∫_{[0,1]²}f_st = (u₊−u₋)(v₋−v₊)[ϖ(T+O(δ))−ϖ²(T+O(δ))] ≥ 0 for small κ.

By concavity 𝒟_v ≥ 0. So it remains to show 𝒟_u ≥ (1−ϖ)Γ; here v = v₋ =: v is fixed.

*The inequality.* Put π₊ = (u₊+r)(v+r), x = π₊/r², ξ = π₋/r² ≥ 1. By (8.6), v₊ ≤ v, the definition of ω and K = (1+ε)K_d we have for small κ

K_dφ\*(ω) ≤ u₊v/r² ≤ (√x−1)²,

because x = (1+u₊/r)(1+v/r) ≥ (1+(u₊v)^{1/2}/r)². As K_d > 1 and (√x−1)² ≤ x−1−log x ≤ φ\*(x), we have ω ≤ x. If ξ ≥ ω (in particular if u₋ = u₊), then Γ = 0 ≤ 𝒟_u. Let ξ < ω. By (8.4) (with u and v exchanged; it holds for y♭) −∂_uu y♭(·,v) ≥ κKσ(v)∂_uu[Φ((u+r)(v+r))] on (0,1), and 𝒟_u is an integral of −∂_uu y♭(·,v) with a nonnegative kernel. So

𝒟_u ≥ κKσ(v)[ϖΦ(π₊)+(1−ϖ)Φ(π₋)−Φ(ϖπ₊+(1−ϖ)π₋)],

while Γ ≤ κKσ(v)[Φ(π₋)−Φ_ω(π₋)] = κKσ(v)r²[φ(ξ)−φ(ω)−φ′(ω)(ξ−ω)]. So 𝒟_u ≥ (1−ϖ)Γ by Lemma 5, and (C) holds. **This proves Theorem 2(b).** ∎

If C^{(d)}(Q) = 2+2(Q−1)+c₂(Q−1)²+o((Q−1)²) were true, then (C^{(d)}(Q)−2Q)/(Q−1)² would be bounded, which contradicts (b).

**8.6. Proof of Theorem 2(c).** Let 0 ≤ u ≤ 1 and ν ∈ ℝ be fixed, y, F_κ as in 7.2, v = −δν. By Lemma 4 liminf F_κ(u,ν) ≥ F\*(u,ν). For u = 1 we have y(1,v) = v, so F_κ(1,ν) = 0 = F\*(1,ν). Let u < 1. By Lemma 3 y(u,v) ≤ y₀(û,v̂) with 1−û = (1−u)/T, 1−v̂ = (1−v)/T, so û = u+O(δ²), v̂ = v+(c+3ε)δ²+O(δ³). O and o are for κ → 0 with fixed ε, d, u, ν.
*ν > 0.* Then v̂ < 0 for small κ, and as Φ ≥ 0

y₀(û,v̂) ≤ T(û−v̂)v̂/(1−v̂)+δ²R(û,v̂) = uv+δ²[(c+3ε)u−(1−u)ν²]+δ²[G(u,ν)−cu−h₂(u)]+o(δ²).

So limsup F_κ ≤ G(u,ν)−(1−u)ν²+3ε; for ε → 0 the right side tends to G\*(u,ν)−(1−u)ν² = F\*(u,ν).
*ν ≤ 0.* Then v̂ > 0, R(û,v̂) ≤ −cû⁴, and Tûv̂ = uv+(c+3ε)uδ²+o(δ²). If u = 0 or ν = 0, then ûv̂ = O(δ²), so κK·2𝓁ûv̂ = O(δ³). If u > 0 > ν, then with π = (û+r)(v̂+r) ≥ ûv̂ ≥ const·δ we have log(π/r²) ≥ 𝓁−o(𝓁) and Φ(π) ≥ π(log(π/r²)−1), so 2𝓁ûv̂−Φ(π) ≤ ûv̂(2𝓁−log(π/r²)+1) ≤ uv(𝓁+o(𝓁)), and κK𝓁σ(u)uv = (1+ε)δ²σ(u)u|ν| ≤ (1+ε)²δ²u(1−u)|ν|. So in all cases limsup F_κ ≤ (c+3ε)u−cu⁴+(1+ε)²u(1−u)|ν|, which tends to (u−u⁴)/12−u(1−u)ν = F\*(u,ν) for ε → 0. ∎

**8.7. Proof of Theorem 7.** U^{loc} exists: the infimum of all functions with (i)–(iii) has these properties. By Lemma 1(c), (d) all functions U^{(d)}, U\* have them, so U^{loc} ≤ U^{(d)} ≤ U\*. Let V^{loc}(z,w,m) = mU^{loc}(z,w/m). By (i), (ii) V^{loc} is concave for fixed m on the segments considered in Lemma 1(c), and it does not increase in m. By minimality U^{loc} is symmetric in a, b and does not decrease in y.

*Boundary values.* U^{loc}(z,s) ≥ −|x|, and U^{loc}(z,s) = s−|x| if min(a,b) ≤ 0. "≤" is Lemma 1(b). "≥": let x > 0 (x < 0 is symmetric) and s < Q. By (iii), (ii) U^{loc}(0,y′,s₀) ≥ s₀1_{y′≥0}. Use concavity on the line x+y = const between (0,x+y,s₀) and (X,y+x−X,1), where U^{loc} ≥ −X, with X → ∞, s₀ = (s−x/X)/(1−x/X) ≤ Q: U^{loc}(z,s) ≥ (1−x/X)s₀1_{x+y≥0}−x → s1_{x+y≥0}−x. For s = Q use (ii) and let s → Q. In particular (7.1) holds for U^{loc}.

*U^{loc} ≠ U^{(d)} for every Q > 1.* We show for d ≥ 1

U^{loc}(a,b,Q) ≤ Q−(a+b)/2+ab/4−κab²/32 for 0 ≤ a ≤ b ≤ 2,  (8.7a)
U^{(d)}(a,b,Q) ≥ Q−(a+b)/2+ab/4−κa²b/8 for 0 ≤ a ≤ 2, 0 ≤ b ≤ 1.  (8.7b)

So U^{(d)}−U^{loc} ≥ (κab/32)(b−4a) > 0 for 0 < 4a < b ≤ 1.
*Proof of (8.7b).* By 4.3 (with K = 1, i.e. |y|−F = ab′/2) U(a,b′,s) ≥ s−(a+b′)/2+ab′/4 for a,b′ ≤ 2, s ≤ Q−(Q−1)ab′/4. Let D = (Q−1)ab/2 and split (a,b,Q) with probabilities ½ into ((a,0),w₊ = Q+D,m₊ = 1+D/Q) and ((a,2b),w₋ = Q−D,m₋ = 1). Then U(a,b,Q) ≥ ½(1+D/Q)(Q−a/2)+½[Q−D−(a+2b)/2+ab/2] = Q−(a+b)/2+ab/4−aD/(4Q).
*Proof of (8.7a).* Let ϵ = κ/32 and let S̃ be the following concave increasing function on [0,∞): S₂(b) = b/4−ϵb² on [0,2], S₂(b) = ½−4ϵ+(¼−4ϵ)(b−2) for b ≥ 2; S̃ = S₂ on [0,2] and S̃ = min{S₂(b),1−1/b} for b ≥ 2. For p = 1−t/Q let A_t = t+p = 1+κt and

ω_p = S̃−½ if t ≥ 1;  ω_p = S̃−½ on [0,2t], ω_p = min{½, tangent of S̃−½ at 2t} on [2t,∞) if 0 ≤ t < 1.

ω_p is concave and nondecreasing, ω_p(0) = −½, S̃−½ ≤ ω_p ≤ ½. Moreover

ω_p(b) ≥ ½−A_t/b for b > 0.  (8.7c)

For t ≥ 1 it is enough that S̃(b) ≥ 1−(1+κ)/b. For b ≤ 2: S̃(b)−1+(1+κ)/b = (b−2)²/(4b)+κ/b−ϵb² ≥ κ/2−κ/8 > 0. For b ≥ 2: 1−1/b is clear, and b(S₂(b)−1+(1+κ)/b) = κ+(b−2)²/4−(κ/8)b(b−1), a quadratic polynomial in b with the discriminant −¾κ+(33/64)κ² < 0. For t < 1 and b ≤ 2t we have S̃(b) ≥ 1−1/b−ϵb² ≥ 1−A_t/b, since κt/b ≥ κ/2 ≥ ϵb². For t < 1, b₀ = 2t, the tangent is ≥ ½−A_t/b for all b > 0 if and only if S̃(b₀)−b₀S̃′(b₀) ≥ 1−2(A_tS̃′(b₀))^{1/2}; here the left side is ϵb₀² ≥ 0 and 4A_tS̃′(b₀) = (1+κb₀/2)(1−κb₀/4) ≥ 1, as b₀ ≤ 2.
Now let W_p(z) = t−|x| for min(a,b) ≤ 0, W_p(a,b) = W_p(b,a) = t−b/2+aω_p(b) for 0 ≤ a ≤ b, and T(z,s) = min_{0≤p≤1}[W_p(z)+ps]. We check (i)–(iii) of Theorem 7 for T; then U^{loc} ≤ T, and T(a,b,Q) = Q−b/2+a(S̃(b)−½) for a ≤ b, which is (8.7a).
(i) For 0 < a < b we have ∂_aaW_p = 0, ∂_bbW_p = aω_p″ ≤ 0, ∂_abW_p = ω_p′ ≥ 0. At a = 0 < b the slope in a changes from ½ to ω_p(b) ≤ ½. On the diagonal a = b the gradient changes from (ω_p,−½+aω_p′) to (−½+aω_p′,ω_p), so for da > 0 ≥ db the derivative changes by −(ω_p+½−aω_p′)(da−db) ≤ 0, since ω_p(a)−aω_p′(a) ≥ ω_p(0) = −½. So W_p is concave on admissible segments, and T satisfies (i).
(iii) For 0 < a ≤ b W_p+p+|x| = A_t−a(½−ω_p(b)) ≥ A_t(1−a/b) ≥ 0 by (8.7c). For min(a,b) ≤ 0 W_p+p = A_t−|x| ≥ 1−|x|.
(ii) As T is concave in s, it is enough that T(z,s) ≤ (s/Q)T(z,Q). For min(a,b) ≤ 0 T = s−|x|. Let 0 < a ≤ b, G₀ = T(z,Q)/Q, t(z) = Q−T(z,Q) = b/2+a(½−S̃(b)), p₀ = max(G₀,0). If W_{p₀}(z) = T(z,Q)−p₀Q, then T(z,s) ≤ T(z,Q)−p₀(Q−s) ≤ (s/Q)T(z,Q), as required. This condition means ω_{p₀}(b) = S̃(b)−½. It holds if p₀ = 0 (t = Q), and if t(z) ≥ 1. If b > 2, then t(z), which is affine in a, is ≥ min{b/2,b(1−S̃(b))} ≥ 1, because S̃(b) ≤ 1−1/b. If b ≤ 2, then S̃(b) ≤ ½ and b ≤ 2t(z), so the condition holds also for t(z) < 1.

*Lower bound for C^{loc}.* Let y(u,v) = U^{loc}(z,Q)/Q in the notation of 7.2. We show

y(u,v) ≥ u v^{1−κ(1−u)} ≥ uv(1+κ(1−u)log(1/v)), 0 ≤ u ≤ 1, 0 < v ≤ 1.  (8.7)

Let h > 0, v(1+h) ≤ 1, k = κ(1−u), η = kh/(1+h). V^{loc}((u,v),Q,1) ≥ V^{loc}((u,v),Q,1+η), and with m = 1+η fixed the point ((u,v),Q) is the mean of ((u,v(1+h)),Q(1+η)) and ((u,0),Q(1−η/h)) with the weights 1/(1+h), h/(1+h). The first value is (1+η)Qy(u,v(1+h)). The second one is ≥ 0: as in 7.2 U^{loc} ≥ 0 at (u,0) for s = Q(1−k), hence by (ii) for all larger s, and Q(1−η/h) ≥ (1+η)Q(1−k), because (1−k/(1+h))−(1+kh/(1+h))(1−k) = k²h/(1+h) ≥ 0. So y(u,v) ≥ ((1+η)/(1+h))y(u,v(1+h)). Take (1+h)^n = 1/v and let n → ∞; since y(u,1) = u, this gives (8.7).
Now the proof in 7.2 works with K_d replaced by 1, i.e. δ = κ𝓁: in (P3) take v_n = κ𝓁², ν_n = −𝓁; (8.7) replaces (7.3), and log(1/v_n)/𝓁 → 1. We get liminf (C^{loc}(Q)−2Q)/δ² ≥ 1/6. For every Q > 1 the same argument as in 7.1 with (8.7) in place of Step 1 gives C^{loc}(Q) > 2Q: by (8.7) y(½,v)/v → ∞ as v → 0+; since y(½,·) is concave and finite on both sides of 0, this excludes y(½,0) = 0, so y(½,−ζ) > 0 for small ζ ≥ 0, and Step 3 (with a = Q) applies.

*Upper bound for C^{loc}.* Take the function (8.1) with K = 1+ε, A = 0, δ = κ𝓁, C₁ = 3C₂. 8.3 and 8.4 hold without change (in 8.3 φ\*(ω) ≤ (1−ε/2)r^{−2} is enough for ω ≤ r^{−2}). Define Ū as in the proof of Lemma 3. Ū satisfies (i) and (iii) by that proof. For (ii) we need (C) only for ζ₊ = ζ₋: if p = ȳ₀(ζ) > 0, then ȳ_p(ζ) = ȳ₀(ζ). This is clear if ȳ₀(ζ) = 1−T|u−v|. Otherwise p = y₀(u,v) > 0, so u,v ∈ (0,1) and p ≤ (T+2κK𝓁)uv, hence φ\*(ω(p)) ≤ uv/r² ≤ (√x−1)² ≤ φ\*(x), x = (1+u/r)(1+v/r), for small κ. So ω(p) ≤ x, i.e. π ≥ r²ω and Φ_ω(π) = Φ(π), y_p(u,v) = y₀(u,v). By minimality U^{loc} ≤ Ū, so U^{loc}(0,−2QT,Q) ≤ Qy₀(0,0) = 0 and C^{loc}(Q) ≤ 2QT = 2Q(1+(c+3ε)δ²). Let ε → 0.

*Q → ∞.* We use `targets/weak-type-supersolution/constructor_A_asymptotics.md`, called [As] here (there the level is 1 and the cost is K⟨|φ|ω⟩_I with K = C(Q); so our U corresponds to V(x,y,w,m) = mU(Kx,K(y−1),w/m)).
Lower bound: Section 3 of [As] applies to V^{loc} with K = C^{loc}(Q), if one omits Lemma 1(d), Lemma 2(b), Lemma 3(b) and (5), the only places where steps with w₊ > Qm are used. Indeed (V1) with m₊ = m₋ is (i); (V2), (V3), (V6) follow from the boundary values, homogeneity and concavity; (V4) is (ii); (V5) is the definition of C^{loc}(Q); k ≤ C₀log Q holds because C^{loc} ≤ C; and the convexity of α in Lemma 1(a) follows from minimality, since for c₁, c₂ > 0, c = (c₁+c₂)/2 the function ½[U^{loc}(c₁z/c,s)+U^{loc}(c₂z/c,s)] has the properties (i)–(iii) and hence is ≥ U^{loc}(z,s). We get a concave G on (0,1) and a number θ ≤ liminf C^{loc}(Q)/(Q log Q) with (4) of [As]. By the proof of Lemma 4 there θ > 0, N_± = e^{(G±σ)/θ} are concave, and if θ < 1, then 0 < N_−(σ) ≤ (2−σ/θ)N_−(θ) for θ ≤ σ < 1. So θ ≥ ½.
Upper bound: let ½ < θ′ < θ < 1. Take B₁ from (9) of [As] with the parameters chosen there, but without (P2) and without the last condition in (P3) (the one with μ); these are used only for (C5), the jumps far over w = Qm. By 4.6 (i)–(iii) there B₁ is, for fixed m, concave on admissible segments, it does not increase in m, 0 ≤ B₁ ≤ w, B₁ = w for λ ≤ 0 and B₁ ≤ KF for λ = 1, K = θQ log Q+O(Q). So Ṽ(x,y,w,m) = sup_{F≥|x|m}[B₁(F,x,1−y,w,m)−KF] has the properties that correspond to (i)–(iii), and by minimality it is ≥ the function that corresponds to U^{loc}; at y = 0 it is ≤ 0. Hence C^{loc}(Q) ≤ K. ∎

**8.8. Proof of Theorem 8.** Let d ≥ 2, ϖ = 2^{−d} ≤ ¼, q = 1/(1−ϖ) ≤ 4/3. [As] and its normalization as in 8.7: V(x,y,w,m) = sup{E[ω1_{ψ≥1}]−KE[|φ|ω]} = mU^{(d)}(Kx,K(y−1),w/m); numbers (1)–(16), (C0)–(C5) without a further reference are those of [As].

*Lower bound.* Let K = C^{(d)}(Q). Section 3 of [As] holds for the class d with the following changes. In Lemma 1(d) take |Y| ≤ |x| and the splitting with probability ϖ to (0,y+Y,σ+(1−ϖ)D/ϖ) and with probability 1−ϖ to (x/(1−ϖ),y−ϖY/(1−ϖ),σ−D); the result is

u(x,y,σ) ≥ (1−ϖ)u(x/(1−ϖ),y−ϖY/(1−ϖ),σ−D)+(1−ϖ)D[α(y+Y)−α(y−ϖY/(1−ϖ))]−1/Q.

The two arguments of α differ by Y/(1−ϖ); so after the averaging in y and multiplication by e^L Lemma 3(b) becomes h(L,σ) ≥ h(L−log q,σ−D)+(1−2ϵ)D−O(ϵ), and (5) becomes G(σ) ≥ G(σ′)−θ log q+σ−σ′, i.e. N_−(σ′) ≤ qN_−(σ) for 0 < σ′ ≤ σ < 1. (4) is unchanged. So we get θ ≤ liminf C^{(d)}(Q)/(Q log Q), θ > 0, with concave positive N_±, N_+ = e^{2σ/θ}N_−, on (0,1). Suppose θ < 1. As in Lemma 4 there N_−(θ/2) ≥ (e/2)N_−(θ) and N_−(1−) ≤ (2−1/θ)N_−(θ) < N_−(θ), so q > e/2, but q ≤ 4/3 < e/2. So θ ≥ 1; let θ < 2. By concavity N_+(θ/2) ≥ (θ/2)N_+(1−), i.e. N_−(θ/2) ≥ (θ/2)e^{2/θ−1}N_−(1−). Since N_−(θ/2) ≤ qN_−(1−) and N_−(1−) > 0, (θ/2)e^{2/θ−1} ≤ q, so θ ≥ θ_d.

*Upper bound: the function.* Let θ_d < θ′ < θ < 2. For small ω₀, τ, ϵ₁ ∈ (0,¼] we have 1+ω₀+τ < θ′, (1+ϵ₁)²θ′ < θ. Let G(σ) = θ′log(σ+τ)−(σ+τ)+const on [0,1+ω₀], min G = 0. Then G′ = θ′/(σ+τ)−1 ≥ 0 and −θ′G″ = (1+G′)². Let G_\* = max G and

μ = θ log q−max_{0≤D≤1}[(1+ϵ₁)D+G(1−D)−G(1)].  (8.8)

μ > 0 for small τ, ϵ₁: D+G(1−D)−G(1) = θ′log(n(1−D+τ)/n(1+τ)), n(s) = se^{−2s/θ′}, and max n/n(1) = n(θ′/2)/n(1) = (θ′/2)e^{2/θ′−1} < q, because θ′ > θ_d.
Let α, ρ, Ψ, a(σ) = σ−(c+bσ²)/Q and v = α(y)a(σ)+ρ(x)G(σ)−Ψ(x) be as in 4.2 of [As] with these G, θ, θ′, with c = ϵ₁/8, b = ½cϖω₀, K = Qk, k = θ log Q+κ₁+C₂+2/x₀. The parameters are chosen in the order r, x₀, η (small), κ₁, C₂ (large), Q (large), such that (P1), κ₁ ≥ max{G_\*,G₁}, C₂ ≥ max{2,16M₁,8M₁/b,32/r,8G_\*/r} and the conditions (8.9)–(8.11) below hold. Then (10)–(14), (C0)–(C4) of [As] hold with the same proofs (in the case |x| < 1/Q of (C4) use G′² ≤ (1+G′)² = θ′|G″| ≤ 2|G″|, hence 32/r in place of 16/r); and v does not decrease in σ, since a′ ≥ 0, G′ ≥ 0. Put

v̂(x,y,σ) = min{σ−k|x|, v(x,y,σ)}, 1/Q ≤ σ ≤ 1+ω₀;  V̄(x,y,w,m) = Qm v̂(x,y,w/(Qm)).

By (C1) v̂ = σ−k|x| if |y| ≥ 1 or |x| ≥ x₀. v̂ is concave on admissible segments: for |x| ≤ x₀ it is a minimum of concave functions, for |x| ≥ x₀ it is σ−k|x|, and at |x| = x₀ the slopes fit, because v̂ ≤ σ−k|x| with equality there. By (C3) v̂/σ does not decrease in σ, so V̄ does not increase in m. By (C0), (C1) V̄(x,y,m,m) ≥ m1_{y≥1}−K|x|m, and v̂(x,0,σ) ≤ 0 by (C2).

*Upper bound: reduction to one inequality.* Let ȳ_p(ζ) = max_{1/Q≤σ≤1}[v̂(ζ,σ)+p(1−σ)], p ≥ 0, ζ = (x,y). ȳ_p is concave on admissible segments, ȳ₀ = v̂(·,1), and v̂(ζ,σ) = inf_{p≥0}[ȳ_p(ζ)−p(1−σ)]. Assume

(C)_d if ζ = ϖζ₊+(1−ϖ)ζ₋, ζ₊−ζ₋ admissible and p₊ = v̂(ζ₊,1) > 0, then v̂(ζ,1) ≥ ϖp₊+(1−ϖ)ȳ_{p₊}(ζ₋).

Then the argument "one step" in the proof of Lemma 3 (with σ_i = w_i/Q in place of s/Q, all p ∈ [0,∞)) shows that V̄ satisfies the splitting inequality for the class d. So V ≤ V̄ for K = Qk, V(0,0,Q,1) ≤ Qv̂(0,0,1) ≤ 0, i.e. C^{(d)}(Q) ≤ K = θQ log Q+O(Q).
To prove (C)_d let σ′ ∈ [1/Q,1] and σ₊ = (1−(1−ϖ)σ′)/ϖ ≥ 1. We have to show ϖσ₊v̂(ζ₊,1)+(1−ϖ)v̂(ζ₋,σ′) ≤ v̂(ζ,1). If σ₊ ≤ 1+ω₀, then σ₊v̂(ζ₊,1) ≤ v̂(ζ₊,σ₊), and the claim is concavity of v̂. Let σ₊ > 1+ω₀. If v̂(ζ,1) = 1−k|x|, use v̂ ≤ σ−k|x|. Otherwise |x| < x₀ and v̂(ζ,1) = v(ζ,1), and it is enough to show Δ ≤ 0, where

Δ = ϖσ₊v(ζ₊,1)+(1−ϖ)v(ζ₋,σ′)−v(ζ,1).

*Upper bound: Δ ≤ 0.* Let x ≥ 0, ζ₊ = (z,y+Y), X = z−x, |Y| ≤ |X|, x₋ = (x−ϖz)/(1−ϖ), y₋ = y−ϖY/(1−ϖ), σ′ = 1−D. So ϖσ₊ = ϖ+(1−ϖ)D ≤ 1 and ϖω₀ ≤ ϖ(σ₊−1) = (1−ϖ)D ≤ 1. Write Δ = Δ_α+Δ_x (terms with α; the others).
*Terms with α.* Let A = ϖα(y+Y)+(1−ϖ)α(y₋)−α(y) and A′ = |α(y+Y)−α(y₋)|; by (10) 0 ≤ A ≤ min(½M₁Y²,(1+ϵ₁)|Y|), (1−ϖ)A′ ≤ min((1+ϵ₁)|Y|,|α′(y)Y|+M₁Y²). By convexity ϖσ₊α(y+Y)+(1−ϖ)α(y₋) ≥ (1+ϖ(σ₊−1))α(y)+ϖ(σ₊−1)α′(y)Y ≥ (1+ϖω₀)α(y)−|α′(y)Y|. So, as cϖω₀−b = b,

Δ_α ≤ A+(1−ϖ)DA′+(1/Q)(−bα(y)+c|α′(y)Y|).

*Case 1: |z| ≥ ηx.* |Y| ≤ |X| ≤ (1+1/η)|z|, so Δ_α ≤ 3(1+1/η)|z|. As Ψ is convex and Ψ(z) ≥ κ₁|z|, Ψ(x)−ϖσ₊Ψ(z)−(1−ϖ)Ψ(x₋) ≤ −ϖ(σ₊−1)Ψ(z) ≤ −ϖω₀κ₁|z|; the terms with ρ are ≤ G_\*(|z|+x+ϖ|z|). So Δ ≤ 0 if

ϖω₀κ₁ ≥ 3(1+1/η)+G_\*(2+1/η).  (8.9)

*Case 2: |z| < ηx, 1/Q ≤ x < x₀.* Then |Y| ≤ (1+η)x and x ≤ x₋ ≤ 2x ≤ 3x₀. So Δ_α ≤ x[(1+ϵ₁)D+M₁x₀+2η+2c/Q]. The terms with ρ are ≤ x[G(1−D)−G(1)+G_\*(2η+r/2)]. By (12), with z = tx, |t| < η, and since |z| ≥ z and Qx ≥ 1, C₂ ≥ θ,

Ψ(x)−ϖΨ(z)−(1−ϖ)Ψ(x₋) ≤ −θx[ϖ|t|log|t|+(1−ϖt)log((1−ϖt)/(1−ϖ))] ≤ −θx log q+2θxη log(1/η).

So Δ ≤ x(−μ+μ) = 0 by (8.8), if

M₁x₀+2η+2c/Q+G_\*(2η+r/2)+2θη log(1/η) ≤ μ, η ≤ e^{−2}.  (8.10)

*Case 3: |z| < ηx, 0 < x < 1/Q.* Then ½x ≤ |X| ≤ 2^{1/2}x, x₋ ≤ 2x. By α′² ≤ 2M₁α and 2|α′(y)Y| ≤ 4(M₁α(y))^{1/2}x ≤ (b/Q)α(y)+(4M₁/b)Qx² we get Δ_α ≤ (4M₁+4M₁/b)Qx². The terms with ρ are ≤ G_\*(ρ(z)+ρ(x₋)) ≤ (3G_\*/r)Qx² by (11). κ₁|x| contributes ≤ 0, and since Ψ₀″ = C₂Q on (z,x), Ψ₀(x)−ϖΨ₀(z)−(1−ϖ)Ψ₀(x₋) ≤ −½ϖC₂QX² ≤ −(ϖ/8)C₂Qx². So Δ ≤ 0 if

ϖC₂/8 ≥ 4M₁+4M₁/b+3G_\*/r.  (8.11)

This proves C^{(d)}(Q) ≤ θQ log Q+O(Q) for every θ > θ_d. ∎

**8.9. Perturbations of U\*. Strict inequalities in Corollary 5 and proof of Theorem 9.** Let ϖ = 2^{−d}, ϱ = 1/(1−ϖ); h, S, H_t, A, M, a(t), τ̄ are as in Section 5, g\* = U\*(·,Q), t\* = Q−g\*. For min(a,b) ≤ 0 we put h = H_t = min(a,b). So g\* = Q−(a+b)/2+h, and t−(a+b)/2+H_t is the function W_p of 5.3, p = 1−t/Q; by 5.6 h and H_t are concave on admissible segments.

**Lemma 6.** Let e ≥ 0 be continuous, bounded and symmetric, e = 0 for min(a,b) ≤ 0, e(b,b) ≤ g\*(b,b) for b > 0, and let h̃ = h−e be concave on admissible segments. For 0 ≤ t ≤ Q let H̃_t be the least function that is concave on admissible segments, ≥ h̃, ≥ b−1−κt at the points (b,b), b > 0, and = min(a,b) for min(a,b) ≤ 0. Let W^{(d)}_p(z) = max_{1≤s≤Q}(U^{(d)}(z,s)−ps).
(i) H̃_t ≤ H_t, and H̃_t does not increase in t. If t < Q, e = 0 for min(a,b) > a(t)−ϵ with some ϵ > 0, and e(b,b) ≤ H_t(b,b)−b+1+κt for b > 0, then H̃_t ≤ H_t−e.
(ii) If ζ₊−ζ₋ is admissible and t\*(ζ₊) ≤ t ≤ Q, then H_t(ζ₋) = h(ζ₋).
(iii) Suppose that for all ζ = ϖζ₊+(1−ϖ)ζ₋ with ζ₊−ζ₋ admissible, e(ζ) > 0 and t₊ := t\*(ζ₊)+e(ζ₊) < Q

h̃(ζ) ≥ ϖh̃(ζ₊)+(1−ϖ)H̃_{t₊}(ζ₋).  (8.12)

Then W^{(d)}_p ≤ t−(a+b)/2+H̃_t for all p = 1−t/Q ∈ [0,1]; in particular (t = Q) U^{(d)}(·,Q) ≤ g\*−e.

*Proof.* (i) H_t has the required properties (for the diagonal see (W2)), and for larger t the conditions are weaker. In the second case H_t = h near the support of e by (W3), so H_t−e is concave on admissible segments, and it is ≥ h̃. (ii) This is clear if min ζ₋ ≤ 0. Otherwise t ≥ t\*(ζ₊) ≥ τ̄(min ζ₋) by the end of 5.6, so t = Q or min ζ₋ ≤ a(t), and (W3) applies. (iii) If e(ζ) = 0, then (8.12) holds too: by (i), (ii) the right side is ≤ ϖh(ζ₊)+(1−ϖ)h(ζ₋) ≤ h(ζ). Now repeat the proof of Lemma 3 with Qȳ_p := Q−(a+b)/2+H̃_t, p = 1−t/Q. As h̃(b,b) = h(b,b)−e(b,b) ≥ b−Q, we have H̃_Q = h̃ and Qȳ₀ = g\*−e; (8.12) is (C). The obstacle condition is 1+κt−(a+b)/2+H̃_t ≥ 1_{y≥0}−|x|: for min(a,b) ≤ 0 the left side is 1+κt−|x|; for 0 < a ≤ b H̃_t(a,b) ≥ (a/b)(b−1−κt) by concavity in a, so the left side is ≥ (1+κt)(1−a/b)−|x|. We get U^{(d)}(z,s) ≤ Qȳ_p−p(Q−s) = t−(a+b)/2+H̃_t+ps for all p and s. ∎

*Strict inequalities in Corollary 5. Step 1: local perturbations.* Let z₀ = (a₀,b₀), 0 < a₀ ≤ b₀, b₀ > 2, a₀ < c\*. We construct e with e(z₀) > 0 and small support near z₀ and its reflection. Near z₀ h_ab ≥ 0 and h_aa, h_bb ≤ −c|a−b| with c > 0: for a < b this follows from (5.3), (5.4) if A(a) ≤ M(b), and for A(a) > M(b) h_bb = (a−b)k_b by the proof of (I3), with k_b > 0 because r_b > 0. For a₀ < b₀ let e = εχ with a smooth bump χ, χ(z₀) = 1 = max χ. For a₀ = b₀ = m let

e(a,b) = εχ(a−b)(ρ²−(a−m)(b−m))₊,

ρ small, χ ≥ 0 smooth and even, χ = 1 near 0, χ = 0 outside (−ρ,ρ). For small ε h̃ is concave on admissible segments; in the second case note that ρ²−(a−m)(b−m) is convex on them, and that |a−b| ≥ c where χ(a−b) ≠ 1. We check (8.12) for e(ζ) > 0. By (i), (ii) the right side is ≤ ϖh(ζ₊)+(1−ϖ)h(ζ₋). If |ζ₊−ζ₋| ≥ ρ₁, this is ≤ h(ζ)−c(ρ₁) ≤ h̃(ζ) for small ε. By the proof of (W4) t\*(a₀,·) has its minimum τ(a₀) only at r_{a₀} < a₀ (S(·,a₀) is strictly decreasing); so t\*(z₀) > τ(a₀). Hence, if ρ₁ and the support of e are small and |ζ₊−ζ₋| < ρ₁, then t₊ ≥ t\*(ζ₊) ≥ τ(a₀)+c, and (i), (ii) give H̃_{t₊}(ζ₋) ≤ h̃(ζ₋) for small ε (if a₀ = b₀, note that H_{t₊}(b,b) = h(b,b) ≥ b−A(b) near z₀ and 1+κt₊ ≥ A(a₀)+κc). So (8.12) is the concavity of h̃.

*Step 2: b → ∞.* Let 0 < a₀ < c\* and e(a,b) = e(b,a) = εχ(a)ψ(b) for a < b; χ is a smooth bump near a₀, χ(a₀) = 1, ψ ≥ 0 is smooth, ψ = 0 for b ≤ B, ψ = 1/b for b ≥ 2B, |ψ′| ≤ Cb^{−2}, |ψ″| ≤ Cb^{−3}. For large b and a near a₀ (5.3), (5.4) (with M(b) = Q) give h_aa ≤ −c/b, h_bb ≤ −c/b³, h_ab ≥ 1/b²; so h̃ is concave on admissible segments for small ε. Let ζ = (a,b), a < b, e(ζ) > 0, t₊ < Q. Then g\*(ζ₊) > 0, so a₊, b₊ < c\* by (W4). Let B > c\*; then b₊ < b, so a₊ ≥ a ≥ a₋. As h(ζ₊) ≤ (1−1/c\*)a₊ and h(ζ₋) ≤ a₋, the right side of (8.12) is ≤ a−ϖa₊/c\* ≤ a−ϖa/c\*. For large B this is less than h̃(ζ) = a−O(1/b). So (8.12) holds.

*Step 3.* By compactness Steps 1, 2 and Lemma 6 give the following. (Put a(Q) = c\*.)

(S) For every compact J ⊂ (0,c\*), b̲ > 2 and ϵ > 0 there is c > 0 such that W^{(d)}_p(z) ≤ W_p(z)−c/(1+max z) if min z ∈ J, max z ≥ b̲, p = 1−t/Q, t ∈ [0,Q], a(t) ≥ min z+ϵ.

For t = Q this is g^{(d)} := U^{(d)}(·,Q) ≤ g\*−c/(1+max z), and the second claim is proved.

*Step 4: C^{(d)}(Q) < C\*(Q).* Fix a₁, ϵ > 0 with 2 < a₁−2ϵ, a₁+2ϵ < c\*. For σ > 0 and a function F let F^σ(a,b) = F(a+σ,b+σ). Then W^σ_p and g^σ = (g\*)^σ are concave on admissible segments, W^σ_p ≥ −p on the diagonal, W^σ_p ≥ g^σ−pQ. Let N = {a₁−2ϵ ≤ min(a,b) ≤ a₁+ϵ}. For z ∈ N, t ≥ τ(a₁) and σ ≤ ϵ we have W_p−W^σ_p ≤ Cσ/(1+max z), since for a ≤ b ∂_bH_t ≥ 0 and ∂_aH_t = S(min(a,a(t)),b) ≥ 1−C/(1+b). So by (S), for small σ,

W^{(d)}_p ≤ W^σ_p at z ∈ N if t ∈ [τ(a₁),Q], min z ≤ a(t)−ϵ;  g^{(d)} ≤ g^σ on N.  (8.12a)

Let g̃ = min(g^{(d)},g^σ) for min(a,b) ≥ a₁ and g̃ = g^{(d)} for min(a,b) ≤ a₁; g̃ is concave on admissible segments. *We claim that g^{(d)} ≤ g̃.* Then g^{(d)}(b,b) ≤ g\*(b+σ,b+σ) = 0 for b = c\*−σ, i.e. C^{(d)}(Q) ≤ c\*−σ.
Let W̃_p be the least function that is concave on admissible segments, ≥ g̃−pQ, ≥ −p at (b,b), b > 0, and = t−|x| for min(a,b) ≤ 0. As in Lemma 6: W̃_p ≤ W^{(d)}_p, W̃₀ = g̃, W̃_p+pQ does not decrease in p, W̃_p+p ≥ 1_{y≥0}−|x|. By the proof of Lemma 3 the claim follows if for P = ϖP₊+(1−ϖ)P₋, P₊−P₋ admissible, p₊ = g̃(P₊)/Q > 0

g̃(P) ≥ ϖg̃(P₊)+(1−ϖ)[W̃_{p₊}(P₋)+p₊Q].  (8.12b)

Let g̃(P) = g^{(d)}(P) and p′ = g^{(d)}(P₊)/Q ≥ p₊. The right side is ≤ ϖp′Q+(1−ϖ)[W^{(d)}_{p′}(P₋)+p′Q], and this is ≤ g^{(d)}(P) by Lemma 1(a) with w₋ = Q−D, m₋ = 1, w₊ = Q+(1−ϖ)D/ϖ, m₊ = w₊/Q, 0 ≤ D ≤ Q−1.
Let g̃(P) = g^σ(P) < g^{(d)}(P), so min P > a₁. By concavity of W̃_{p₊} and W̃_{p₊}(P₊) ≥ 0 the right side of (8.12b) is ≤ W̃_{p₊}(P)+p₊Q. So we need W̃_{p₊}(P) ≤ g^σ(P)−p₊Q. Let t₊ = Q−g̃(P₊) < Q.
*(α) t₊ ≥ τ̄(min P+σ).* If min P₊ ≥ a₁, then t₊ ≥ t\*(P₊+(σ,σ)) ≥ τ̄(min P+σ) by the end of 5.6. Let u = min P₊ < a₁, v = max P₊; then v ≥ min P > a₁. The function Q−g^{(d)}(u,v)−τ̄(v) is continuous and positive for u ≤ a₁ ≤ v ≤ c\*: it is ≥ t\*(u,v)−τ̄(v) ≥ 0; for v < c\* t\*(u,v) = τ(v) only at u = r_v > 0, and there g^{(d)} < g\*; for v = c\* t\*(·,c\*) decreases strictly to Q on (−∞,c\*]. It tends to ∞ for u → −∞. So it is ≥ c₁ > 0, and for v ≤ c\* and small σ t₊ ≥ τ̄(v)+c₁ ≥ τ̄(v+σ) ≥ τ̄(min P+σ). For v > c\* we would have t₊ ≥ τ̄(v) = Q.
*(β)* By (α) a(t₊) ≥ min P+σ > a₁. Let a₂ = min(a₁,a(t₊)−2ϵ) ∈ [a₁−2ϵ,a₁], X = min(W^{(d)}_{p₊},W^σ_{p₊}) for min(a,b) ≥ a₂, X = W^{(d)}_{p₊} for min(a,b) ≤ a₂. By (8.12a) W^{(d)}_{p₊} ≤ W^σ_{p₊} for a₂ ≤ min(a,b) ≤ a₂+ϵ, so X is concave on admissible segments. X ≥ g̃−p₊Q (for a₂ ≤ min(a,b) ≤ a₁ use g^{(d)} ≤ g^σ), X ≥ −p₊ on the diagonal. So W̃_{p₊} ≤ X, and W̃_{p₊}(P) ≤ W^σ_{p₊}(P) = g^σ(P)−p₊Q by (W3). ∎

*Theorem 9(a): lower bound for U^{(d)}.* Let h^d(a,b) = U^{(d)}(a,b,Q)−Q+(a+b)/2. For 0 ≤ α < a ≤ b′ ≤ 2, θ = (a−α)/(b′−α), b = (1−ϖ)b′

h^d(a,b) ≥ (1−ϖ)[(1−θ)h^d(α,b′)+θb′²/4−κθab′²/8].  (8.13)

*Proof.* Let D = θ(Q−1)b′²/4. Split (a,b,w = Q,m = 1) into ((a,0), w₊ = Q+(1−ϖ)D/ϖ, m₊ = w₊/Q) with probability ϖ and ((a,b′), Q−D, 1) with probability 1−ϖ. At the first point V = w₊(1−a/(2Q)). The second point is (1−θ)(α,b′,Q)+θ(b′,b′,s′), s′ = Q−(Q−1)b′²/4, and U(b′,b′,s′) ≥ s′−b′+b′²/4 by 4.3 (as in the proof of (8.7b)). Adding up we get (8.13). ∎
For α = 0, b′ = 2 this is h^d(a,b₁) ≥ ab₁/4−κa²b₁/8, and b₁/8 = q_d(b₁). Let λ_n = limsup_{a→0}a^{−2}[ab_n/4−h^d(a,b_n)]; so λ₁ ≤ κq_d(b₁). If λ_n ≤ κq_d(b_n), use (8.13) with b′ = b_n, α = na/(n+1). As (1−θ)α+θb_n = a and θ = a/((n+1)b_n)+O(a²), we get

λ_{n+1} ≤ (1−ϖ)κ[ (n/(n+1))²(b_n/16)(1+1/n)+b_n/(8(n+1)) ] = κ(b_{n+1}/16)(n+2)/(n+1) = κq_d(b_{n+1}).

Since h^d(a,·) is concave, limsup_{a→0}a^{−2}[ab/4−h^d(a,b)] ≤ κq_d(b) for all b ∈ (0,b₁].

*Upper bound for U^{(d)}: auxiliary functions.* Let c_b = b/16 for 0 < b ≤ 2, c_b = 1/(4b) for b ≥ 2, and 𝒴[φ] = c_bφ/(c_b+φ) for φ ≥ 0; so 𝒴[φ] ≤ min(c_b,φ), 0 ≤ ∂𝒴/∂φ ≤ 1. Let φ(b) = q_d(b)−b/16 on [0,b₁], i.e. φ(b_n) = b_n/(16n), and let y° be the continuous function on [0,2] that is affine on the intervals [b_{n+1},b_n], n ≥ 0 (b₀ = 2), with y°(0) = 0, y°(b_n) = b_n/(16(n+1)). Then φ(b) = (1−ϖ)y°(ϱb) on [0,b₁] and 𝒴[φ](b_n) = y°(b_n), n ≥ 1. The slope of y° on [b_{n+1},b_n] is (ϱ/(n+1)−1/(n+2))/(16(ϱ−1)), and this decreases in n; so y° and φ are convex. On intervals in (0,2] where φ is affine, 𝒴[φ] = b/16−(b²/16)/(16φ+b) is concave. Hence 𝒴[φ] ≥ y° on (0,b₁].
Let 0 < ε < y°(b₁), let K be large, x₁ > 0 small, and

φ₂ = (φ−ε)₊ on [0,b₁], φ₂ = φ(b₁)−ε+K(b−b₁) on [b₁,2+x₁];  y₃ = (y°−ε)₊ on [0,2], y₃ affine on [b₁,2+x₁],

with K so large that φ₂(2) ≥ 1/(64ε). φ₂ and y₃ are convex on [0,2+x₁] and vanish on [0,b_\*], where φ(b_\*) = ε.
(Y1) y₃ ≤ 𝒴[φ₂] on (0,2]. On (0,b₁] this holds, since 𝒴[φ−ε] ≥ 𝒴[φ]−ε if φ ≥ ε, and y° ≤ φ. On [b₁,2] 𝒴[φ₂] is concave and y₃ is affine, and at b = 2 𝒴[φ₂] = 1/(8+1/φ₂) ≥ 1/8−1/(64φ₂) ≥ y₃.
(Y2) (1−ϖ)y₃(ϱb) = φ(b)−(1−ϖ)ε = φ₂(b)+ϖε for b_\* ≤ b ≤ b₁.
Let 0 < η ≤ ϖε. By (Y1) at b = 2, if x₁ is small, we can continue φ₂, y₃ to b ≥ 2+x₁ as C¹, piecewise C² functions ≥ 0 such that φ₂ ≥ φ₂(2) on [2,2+2x₁], φ₂ = 0 for b ≥ 3, y₃ ≤ 1/8, y₃ = 0 for b ≥ 2+2x₁ and
(Y3) (1−η)y₃ ≤ (1−η/2)𝒴[φ₂] for all b > 0.
Let w(a) = (1−(a/a₃)^δ)₊² and

**e(a,b) = e(b,a) = κa²w(a)φ₂(b) for 0 ≤ a ≤ b,** e = 0 for min(a,b) ≤ 0.

The numbers δ, ε₂, then a₄, then a₃ are chosen small in this order; C, c > 0 are constants that depend only on d, Q and the choice of ε, K, η, x₁, φ₂, y₃. Let a₃ ≤ ηa₄, a₄ ≤ b_\*/8. One computes (a²w)″ ≥ −8δ², |(a²w)′| ≤ 4a.

*Facts on h.* For 0 ≤ a ≤ 2 A(a) = 1+κa/2, and a(t) = 2t for t ≤ 1. From (2.2), (5.3), (5.4) we get for 0 ≤ a ≤ 2a₄, b_\*/2 ≤ b ≤ 7
(F1) −S_a = 2κc_b(1+O(a₄)), S_b ≥ c, S = min(b/4,1−1/b)+O(a);
(F2) for a ≤ b ≤ 2 h(a,·) and S(a,·) are affine. For b ≥ 2 and 0 ≤ a′ ≤ b the number N = h_bb(a,b)+(a′−a)S_bb(a,b) is ≤ 0 or ≤ −2a′/b³+Ca²; for b ≥ 2+x₁ the second is true.
(For (F1) note that b ≥ 2 and A(a) > M(b) are possible together only for b ≤ 2+O(a). For (F2): if A(a) > M(b), then N = (a′−b)k_b by the proof of (I3); if A(a) ≤ M(b), then N = −2a′∫₀^{A(a)}dm′/(b−r)³+2∫₀^a∫_{A(a″)}^{A(a)}dm′/(b−r)³da″.)

*h̃ = h−e is concave on admissible segments* if δ, a₄, a₃ are small. On the support of e, for a < b: h̃_aa ≤ −κ(c−Cδ²) < 0, h̃_ab ≥ c−Ca₃ > 0, and h̃_bb ≤ 0, because h_bb ≤ 0, φ₂ is convex on [0,2+x₁], and for b ≥ 2+x₁ h_bb ≤ −ca (by (F2) with a′ = a) and |e_bb| ≤ Ca².

*A majorant of H̃_{a/2}.* Let 0 < a ≤ a₃, τ = a/2, so a(τ) = a; let w = w(a) and L(a′,b) = h(a,b)+(a′−a)S(a,b). Then H_τ = L for a ≤ a′ ≤ b and H_τ = h ≤ L for 0 ≤ a′ ≤ a. *Claim:* for 0 ≤ a′ ≤ a, b ≥ b_\*/2

H̃_{a/2}(a′,b) ≤ L(a′,b)−(1−η)κa²w y₃(b)(1−a′/a₄).  (8.14)

*Proof.* Let G₁ be the right side of (8.14) on R = {0 ≤ a′ ≤ 2a₄, b_\*/2 ≤ b ≤ 3}, G = min(H_τ,G₁) on R and on its reflection, and G = H_τ elsewhere. We show that G has the properties in the definition of H̃_τ.
*G ≥ h̃.* H_τ ≥ h ≥ h̃, and for a′ ≥ a₄ G₁ ≥ L ≥ h. Let a′ ≤ a₄. By (F1) L−h ≥ κ(1−Ca₄)c_b(a−a′)². If a′ ≤ a, then w(a′) ≥ w, so

L−h+e ≥ (1−Ca₄)κ[c_b(a−a′)²+φ₂wa′²] ≥ (1−Ca₄)κa²·c_bφ₂w/(c_b+φ₂w) ≥ (1−Ca₄)κa²w𝒴[φ₂](b).

If a ≤ a′ ≤ a₄, then w(a′)^{1/2} ≥ w^{1/2}−δlog(a′/a) ≥ w^{1/2}−δ(a′−a)/a, so a′²w(a′) ≥ a²w−2w^{1/2}δa(a′−a), and

L−h+e ≥ κφ₂a²w+κ[½c_b(a′−a)²−2φ₂w^{1/2}δa(a′−a)] ≥ κa²wφ₂(1−Cδ²) ≥ (1−Cδ²)κa²w𝒴[φ₂](b).

For small δ, a₄ both are ≥ (1−η/2)κa²w𝒴[φ₂] ≥ (1−η)κa²wy₃ by (Y3), and so G₁ ≥ h̃.
*Concavity.* If G₁ ≤ H_τ at a point of R with a′ ≤ a, then L−h ≤ (1−η)κa²y₃ ≤ (1−η/2)κa²c_b, so (1−a′/a)² ≤ 1−η/4 and a′ ≥ ηa/8. For a′ ≥ ηa/16 G₁ is concave on admissible segments: ∂²G₁/∂a′² = 0, ∂²G₁/∂a′∂b = S_b(a,b)+(1−η)κa²wy₃′/a₄ ≥ c−Ca₃²/a₄ > 0, and ∂²G₁/∂b² ≤ 0 by (F2), because y₃ is convex on [0,2+x₁], while for b ≥ 2+x₁ ∂²L/∂b² ≤ −cηa+Ca² and |κa²wy₃″| ≤ Ca². Near the boundary of R we have G = H_τ: at a′ = 0 G₁ > H_τ (just shown), for a′ ≥ a₄ G₁ ≥ L = H_τ, and where y₃ = 0 we have G₁ = L ≥ H_τ. So G is concave on admissible segments. R does not meet the diagonal, so G = H_τ there. ∎

*Proof of (8.12).* Let ζ = (a,b), a < b, e(ζ) > 0; so 0 < a < a₃, b_\* < b < 3. If t₊ ≥ a₃, then a(t₊) ≥ 2a₃, and (i), (ii) give H̃_{t₊}(ζ₋) ≤ h(ζ₋)−e(ζ₋); so (8.12) is the concavity of h̃. Let t₊ < a₃ and ζ_± = (a_±,b_±). Since t\*(ζ₊) ≤ t₊ < a₃ < 1, (W4) gives a₊/2, b₊/2 ≤ t\*(ζ₊), so a₊,b₊ < 2a₃ < b. Hence b₋ > b > b₊, a₊ ≥ a ≥ a₋ (admissible direction), t₊ ≥ a/2, H̃_{t₊} ≤ H̃_{a/2}. Also (a₊−b₊)/2 ≤ |x₊| ≤ t\*(ζ₊) < a₃ gives b₊ > −2a₃; so b₋ = ϱ(b−ϖb₊) = ϱb+O(a₃).
*a₋ < 0.* Then H̃_{t₊}(ζ₋) = a₋, h(ζ₊) ≤ max(0,a₊b₊/4) ≤ a₊a₃/2 and ϖa₊ = a+(1−ϖ)|a₋|. So the right side of (8.12) is ≤ (a+(1−ϖ)|a₋|)a₃/2−(1−ϖ)|a₋| ≤ aa₃/2 ≤ ca ≤ h̃(ζ).
*a₋ ≥ 0.* Here L(a₋,b₋) = h(a,b₋)−(a−a₋)S(a,b₋) and (1−ϖ)(a−a₋) = ϖ(a₊−a). By (8.14)

h(ζ)−ϖh(ζ₊)−(1−ϖ)H̃_{t₊}(ζ₋) ≥ J+ϖ[(a₊−a)S(a,b₋)−h(a₊,b₊)+h(a,b₊)]+(1−ϖ)(1−η)(1−a₃/a₄)κa²wy₃(b₋),

J = h(a,b)−ϖh(a,b₊)−(1−ϖ)h(a,b₋) ≥ 0. The bracket is ≥ 0, since the slope of h(·,b₊) on [a,a₊] is ≤ a₃/2 and S(a,b₋) ≥ c. So (8.12) follows from

J+(1−ϖ)(1−η)(1−a₃/a₄)κa²wy₃(b₋) ≥ κa²wφ₂(b).  (8.15)

*b ≤ b₁+ε₂.* By (Y2) and since y₃ is a Lipschitz function, (1−ϖ)y₃(b₋) ≥ φ₂(b)+ϖε−C(a₃+ε₂) ≥ φ₂(b)+ϖε/2 for small ε₂, a₃; and y₃ ≤ 1/8, η+a₃/a₄ ≤ 2ϖε. This gives (8.15).
*b ≥ b₁+ε₂.* S₀(b) = min(b/4,1−1/b) is concave, S₀(0) = 0 and S₀ is not linear on [0,ϱb]; so S₀(b)−(1−ϖ)S₀(ϱb) ≥ c(ε₂) > 0 for b₁+ε₂ ≤ b ≤ 3. Since h(a,·) = aS₀+O(a²) and h(a,b₊) ≤ aa₃/2 for b₊ ≥ 0, we get J ≥ c(ε₂)a/2 for small a₃. (If b₊ < 0, then −ϖh(a,b₊) = ϖ|b₊|, and this is larger than (1−ϖ)[h(a,b₋)−h(a,ϱb)] ≤ aϖ|b₊|/4.) The right side of (8.15) is ≤ Ca² ≤ Ca₃a. So (8.15) holds. ∎

By Lemma 6 U^{(d)}(·,Q) ≤ g\*−e. As h = ab/4−κa²b/16+O(a³) for b ≤ 2 and w(a) → 1 for a → 0, we get

liminf_{a→0}a^{−2}[ab/4−h^d(a,b)] ≥ κ(b/16+φ₂(b)) for b_\* ≤ b ≤ 2.

Let ε → 0: then b_\* → 0, φ₂ → φ on (0,b₁], and φ₂(b) → ∞ for b₁ < b ≤ 2 (K → ∞). With the lower bound this proves (a), also for multipliers ±1 (the lower bound uses only steps along coordinate lines). The values for U\* and U^{loc} follow from the expansion of h and from (8.7a).

*Theorem 9(b).* Let I be a compact interval in (0,1−ϖ) with f in its interior. By (1.2) 𝐁^{(d)}_Q(1,−1−a,1+(1−f)a,Q,1) = inf_{K>0}Ψ_a(K), Ψ_a(K) = Q−Kfa+h^d(Ka,K(2+a)), and Ψ_a is convex (U(Kz,s) is a supremum of affine functions of K). The functions b ↦ a^{−2}[ab/4−h^d(a,b)] are convex, so the convergence in (a) is locally uniform on (0,b₁). With K₀ = 2f/(2+a) → f we get, uniformly on I,

Ψ_a(K) = Q−f²a/(2+a)+(a(2+a)/4)(K−K₀)²−κK²a²(q_d(2K)+o(1)).

So the minimum over I is attained at a point K = f+O(a^{1/2}) in the interior of I; by convexity it is the minimum over all K, and (b) follows. The slopes of q_d on the intervals [b_{n+1},b_n] are different (φ is convex with strictly monotone slopes).

*Theorem 9(c).* Let 𝐁^{(d)}_Q be definable in an o-minimal expansion of the real field. Then so is the function f ↦ lim_{a→0+}a^{−2}[Q−f²a/(2+a)−𝐁^{(d)}_Q(1,−1−a,1+(1−f)a,Q,1)] = κf²q_d(2f) on (0,1−ϖ); so it is C¹ outside a finite set (monotonicity theorem). This contradicts (b). The structure generated by exp and the real-analytic functions on compact boxes is o-minimal (L. van den Dries, C. Miller, Israel J. Math. 85 (1994)), and every o-minimal expansion of the real field has an o-minimal expansion that is closed under solving y′ = F(t,y) with definable C¹ functions F, in particular under integration (P. Speissegger, *The Pfaffian closure of an o-minimal structure*, J. reine angew. Math. 508 (1999)). The last claim of (c): for d < d′ and b₁(d) < b ≤ b₁(d′) the limit in (a) is ∞ for d and finite for d′; for b small it is finite for all d, larger than κb/16, and it is ∞ for U^{loc}. ∎

## 9. Numerical results (NUMERICAL; not used in the proofs)

Programs and logs: `code_A/` (see its README).

**9.1. C\*(Q)** (`general_solution.py`; r on a grid that is geometric in 1−m/Q; errors a few units of the last digit given):

| Q | 1.01 | 1.1 | 1.25 | 1.5 | 2 |
|---|---|---|---|---|---|
| C\*(Q) | 2.077 | 2.540 | 3.225 | 4.364 | 6.767 |

The convergence in Theorem 4(c) is slow: the ratio (C\*(Q)−2Q)/(2(Q−1)log(1/(Q−1))) is about 0.62 for 0.001 ≤ Q−1 ≤ 0.01. This agrees with the proof, where R₁(κ³) = 1+κ(𝓁−log 𝓁−1+o(1)). For Q = 8, 16, 32 the difference C\*(Q)/(2Q)−log Q is 0.71, 0.59, 0.49 (it tends to 0 by Theorem 4(b)).

**9.2. Check of Theorem 3.** (a) `check_general.py`: U\* from (2.2), (2.3) and random splittings with arbitrary probabilities (large and small steps, steps far over w = Qm): no violation beyond the discretization error; min S_b > 0; U\*(z,1) = U₁. (b) `grid_general.c`: an independent monotone iteration on a grid (concave envelopes in a and in b for each level p, contact set {t̄ ≤ t}); it gives lower bounds of h. For Q = 1.5 and Q = 2 they are below (2.2) by 3·10⁻⁴ … 10⁻² at all test points, as expected for the mesh.

**9.3. The dyadic function (d = 1): proof of Proposition 6 and computations.**
*Proof.* U(z,s) is concave in s with slopes in [0,1] (Lemma 1(d); (4.2) and U(·,1) = U₁), which gives the formula for U. For given boundary values U(·,1) = U₁ and U(·,Q) = g the least function that is concave on coordinate segments in ℝ²×[1,Q] is min_p(ps+Ŵ_p), Ŵ_p = the least separately concave majorant of max(U₁−p, g−pQ): "≥" holds since U−ps is concave on the segments, so W_p ≥ Ŵ_p; and min_p(ps+Ŵ_p) is concave on them. The condition ≥ U₁−p follows from the values at min(a,b) ≤ 0 and on the ray by concavity, first on a = 2, then in the other variable. The remaining condition is the splitting with w₊ > Q; by the argument "one step" in the proof of Lemma 3 (with W_p+pQ in place of Qȳ_p) it follows for all w ≤ Q from the condition for w = Q, w₊ = Q+D, 0 ≤ D ≤ Q−1: 2g(P) ≥ sup_D[(1+D/Q)g(P₊)+min_p(W_p(P₋)+p(Q−D))]. The expression is affine in D and convex in p, so sup and min may be exchanged; sup_D gives W_p(P₋)+pQ+(Q−1)(g(P₊)/Q−p)₊+g(P₊). As W_p+pQ does not decrease and W_p+p does not increase in p, the minimum is at p = g(P₊)/Q, and (2.4) follows. For g(P₊) < 0 the best D is 0. ∎

`grid_dyadic.c` iterates (2.4) from below on a nonuniform grid; the zero of g(b,b) gives C(Q) (values from below up to extrapolation; for Q ≤ 2 two runs with different grids differ by at most 0.02, for Q = 4 by 0.03). Earlier three-dimensional lattice computations (`targets/weak-type-supersolution`) agree. For comparison C\*(Q) from 9.1:

| Q | 1.001 | 1.01 | 1.1 | 1.25 | 1.5 | 2 | 4 |
|---|---|---|---|---|---|---|---|
| C(Q), d = 1 | 2.0020 | 2.0206 | 2.222 | 2.58 | 3.21 | 4.56 | 10.6 |
| C\*(Q) | 2.0105 | 2.077 | 2.540 | 3.225 | 4.364 | 6.767 | 17.89 |

**9.4. The limit F\* and the supersolution (8.1).** `second_order_problem.c`: the least function with (P1)–(P3), computed on a grid, agrees with F\* (differences ≤ 2·10⁻⁶). `check_near_one.py` tests (A), (B), (C) and Lemma 5 at random points on all scales in multiprecision arithmetic (d = 1, 2, 3; κ = 2^{−1000} and smaller, because "κ small" in Section 8 is really small): no violation. If K is multiplied by 0.7, (C) fails at many points.

**9.5. The local problem (Theorem 7).** `grid_general.c` with the option "local": C^{loc}(2) ≈ 4.25 (C(2) ≈ 4.56, C\*(2) ≈ 6.77), C^{loc}(4) ≈ 9.4 (C(4) ≈ 10.6, C\*(4) ≈ 17.9); these values are from below. Comparison with an explicit formula for Q = 1.02: Section 10, item 3.

**9.6. The supersolution in 8.8 (Theorem 8).** `check_dimension.py`: concavity of v̂, monotonicity of v̂/σ and the splitting inequality over w = Qm at random points on all scales (Q = 10⁴⁰, 110 digits, d = 2, 3, parameters chosen by (8.8)–(8.11)): no violation. For d = 2 and jumps with probability 2^{−6} instead of ¼ violations appear, as they should.

**9.7. The boundary behaviour (Theorem 9).** `boundary_trace.c`: iteration from below for the class d on a grid that is fine near a = 0. The numbers [ab/4−h^d(a,b)]/(κa²) for small a agree with q_d(b). For d = 1, Q = 2:

| b | 1 | 3/4 | 1/2 | 3/8 | 1/4 | 3/16 |
|---|---|---|---|---|---|---|
| a = 0.0156 | 0.1245 | 0.0857 | 0.0468 | 0.0338 | 0.0208 | 0.0153 |
| q₁(b) | 0.1250 | 0.0859 | 0.0469 | 0.0339 | 0.0208 | 0.0153 |
| b/16 (class \*) | 0.0625 | 0.0469 | 0.0313 | 0.0234 | 0.0156 | 0.0117 |

The agreement is the same for Q = 1.1 and Q = 10, and for d = 2, 3.

## 10. What is missing

1. **𝐁_Q for d = 1.** Off the set of Theorem 1 we have only Qx₅β < 𝐁_Q ≤ 𝐁\*_Q, the reduction (2.4) to two variables, and the boundary behaviour in Theorem 9, which shows that a finite description does not exist. The difference to the class \* is the following. If jumps over w = Qm with small probabilities are allowed, the part that stays does not move, and the best jump from (a,b) goes to the best point of the line a = const; therefore the levels {W_p = g−pQ} are the strips {min(a,b) ≤ a(t)}, and everything depends on one function of one variable. For d = 1 both halves of a jump have probability ½, so the part with w₋ < Q moves by the same distance as the part with w₊ > Q. The best jumps then satisfy g_b(P₊)(1+D/Q) = g_b(P) = ∂_bW_p(P₋) (NUMERICAL: in all computations for a < b the jumps keep a, i.e. the smaller coordinate, fixed), and on each line a = const curved pieces, produced by such jumps from pieces with smaller b, alternate with affine pieces. So the exact function is given by a functional equation with a doubling b₋−b₊ = 2(b−b₊) and not by an ordinary differential equation. Already the first-order term for Q → 1 is complicated (NUMERICAL, `first_order.c`): at fixed points u,v ∈ (0,1) (notation of 7.2) one gets y(u,v) = uv+κE(u,v)+o(κ), where E is the least function, concave in u and in v, with E = 0 for u = 1 and for v = 1, such that 2E(P) ≥ E(P₊)+E_p(P₋) for P = ½(P₊+P₋), p = u₊v₊; here E_p is the least separately concave function ≥ E with E_p(u,0) ≥ p(1−u), E_p(0,v) ≥ p(1−v). In the computation E(u,v/2) = ½E(u,v)+½u(1−u)v for small v, and E has kinks on the lines v = 2^{−n}; so the function consists of infinitely many pieces, and E is not a simple function even on [½,1]² (E(½,½) ≈ 0.1306).
2. **C(Q) for d = 1.** Both ends are known: Theorem 2(b) for Q → 1 and C(Q)/(Q log Q) → 4/(8−e) for Q → ∞ (`targets/weak-type-supersolution/constructor_A_asymptotics.md`). For fixed Q we have only bounds (2Q < C(Q) < C\*(Q), and the supersolutions) and computations. By Theorem 2 there is no formula that is C² at Q = 1 (Theorem 9 says nothing about C(Q)). The convergence in Theorem 2(b) is slow: for 0.001 ≤ Q−1 ≤ 0.1 the computations in 9.3 give (6(C(Q)−2Q))^{1/2}/(Q−1) ≈ L−log₂L+1.9 with L = log₂(1/(Q−1)) (NUMERICAL, a fit in this range only). Heuristic reason: a doubling of v = 1−b/(2Q) (jump from (u,v) to (u,2v) and (u,0), notation of 7.2) gains about κuv(1−u), and it is useful only if this is not smaller than the second-order gain, which is of the size δ²(u−u⁴)/12; so only L−O(log L) doublings are effective. CONJECTURE (heuristic): because of these doublings the lower-order terms of C(Q) as Q → 1 contain log-periodic functions of Q−1; then C(Q) would not be definable in an o-minimal structure either.
3. **The local problem of Theorem 7.** It is much closer to a classical boundary value problem than the problem of the source, but we do not have a closed formula for it either. FORMAL (derived under smoothness assumptions; the consequences for Q = 1.02 agree with the grid computation, `compare_local.py`; not proved): for 0 < a < b put p = g(a,b)/Q, D = −(Q/p)∂_b(g/Q), C² = 1+(b−a)D, and use a and s = log(1/p) as variables. Then

∂_aD = −(∂_aC)²,  ∂_s(C²)−(C²−1)∂_s log D = Q,  C² = Qe^s−(Q−1), D = e^s/2 for a = 0,  ∂_aC = −D where C = 1 (i.e. b = a),

a hyperbolic system with characteristics a = const, s = const. Equivalently, ℓ = b−a as a function of (a,s) satisfies Q(ℓℓ_{as}−ℓ_aℓ_s)² = 4ℓ_sℓ_{as}(ℓ_s+Qℓ). The first Laplace invariants of this equation (four in each direction, computed along power series solutions, `laplace_invariants.py`, NUMERICAL) are not zero; so it does not have an explicit general solution of a simple type (as the Liouville equation has), and we do not expect a simple formula. The first-order term for Q → 1 is explicit: y(u,v) = uv+κE^{loc}(u,v)+o(κ), E^{loc}(u,v) = uv[(1−u)log(1/v)+(1+u)log(1/u)−2(1−u)] for v ≤ u (notation of 7.2).
4. **Known and new.** Known: the order Q log Q (Lerner–Ombrosi–Pérez; for general martingale transforms by predictable multipliers with special functions for the dual problem: Osękowski 2017), the unweighted function (2.8) of arXiv:1612.03958, and for d = 1 the limit 4/(8−e) (this project). A search (29 December 2026; web, 2 queries, and the citation lists checked in `targets/weak-type-supersolution`) found no exact weighted function and no result on C(Q) near Q = 1. Two more web queries on 29 December (exact weighted weak-type functions for general or continuous-path martingales) gave only results on the order of growth (Osękowski, *Weighted inequalities for martingale transforms and stochastic integrals*: c[w](1+log[w]) for continuous paths). Two further queries (follow-ups of the source; Bellman functions with infinitely many pieces) found nothing on this problem; for other dyadic problems exact Bellman functions of fractal type are known (for example of Takagi type in arXiv:2607.11069). Theorems 1(d), 2, 3, 4, 7, 8, 9, Corollary 5: new as far as we can tell. Theorem 1(a)–(c) is elementary; (c) appears without proof in a commented-out lemma of the source file of arXiv:1612.03958.

## 11. Proposed text for the sheet (LaTeX)

```latex
\textbf{Our progress on the exact function.} For dyadic intervals $\mathbf B_Q$ is still not known on its whole domain. Proved:

\begin{theorem*}[arbitrary filtrations]
Let $\mathbf B^*_Q$ be defined as $\mathbf B_Q$, with arbitrary finite filtrations in place of the dyadic one, and let $C^*(Q)$ be its constant.
Put $\kappa=1-\frac1Q$. There is a unique continuous nondecreasing $r\colon[0,Q)\to[0,\infty)$ with $r=0$ on $[0,1]$ and
$\int_0^m\frac{dm'}{r(1+\kappa m)-r(m')}=\frac12$ for $0<m<Q$. The function $\mathbf B^*_Q$ is given by explicit formulas in terms of $r$
(with its foliation by straight lines), and $C^*(Q)=\lim_{m\to Q}r(m)$. Moreover $C^*(Q)=2Q\log Q+o(Q)$ as $Q\to\infty$,
$C^*(Q)=2Q+(2+o(1))(Q-1)\log\frac1{Q-1}$ as $Q\to1$, and the functions for dyadic cubes in $\mathbb R^d$ increase to $\mathbf B^*_Q$ as $d\to\infty$.
For dyadic intervals $2Q<C(Q)<C^*(Q)$ for every $Q>1$.
\end{theorem*}

\begin{theorem*}[dyadic intervals]
\textup{(a)} Let $\beta(x)=1$ if $x_3+x_2x_5\ge0$ and $\beta(x)=1-\frac{(x_3/x_5+x_2)^2}{x_2^2-x_1^2}$ otherwise. Then
$\mathbf B_Q(x)\le x_4-x_5(1-\beta(x))$ with equality if and only if $x_4\le x_5(1+(Q-1)\beta(x))$; and
$\mathbf B_Q=\min\{x_4-x_5(1-\beta),Qx_5\beta\}$ on the boundary $x_3=|x_1|x_5$.\\
\textup{(b)} For every $Q>1$ the function $\mathbf B_Q$ has infinitely many pieces: for $0<f<\frac12$ and $a\to0+$
\[\mathbf B_Q(1,-1-a,1+(1-f)a,Q,1)=Q-\frac{f^2a}{2+a}-\Bigl(1-\frac1Q\Bigr)\frac{f^2\lambda(f)}8\,a^2+o(a^2),\]
where $\lambda$ is continuous, affine on $[2^{-n-1},2^{-n}]$ and $\lambda(2^{-n})=2^{-n}(1+\frac1n)$, $n\ge1$. Hence $\mathbf B_Q$ is not definable in any
o-minimal expansion of the real field. In particular it is not given by finitely many formulas with algebraic functions, $\exp$, $\log$, integrals
of such functions, or solutions of first-order ordinary differential equations with such right-hand sides.\\
\textup{(c)} $C(Q)=2Q+\bigl(\tfrac16+o(1)\bigr)(Q-1)^2\log_2^2\frac1{Q-1}$ as $Q\to1$. In particular no formula that is
twice differentiable at $Q=1$ gives $C(Q)$.\\
\textup{(d)} Let $\mathbf B^{\mathrm{loc}}_Q$ be the least function that is concave in $(x_1,\dots,x_4)$ in the directions $|dx_2|\le|dx_1|$ for fixed $x_5$,
nonincreasing in $x_5$, and has the right values for $x_4=x_5$ (the Monge--Amp\`ere boundary value problem in differential form). Then
$\mathbf B^{\mathrm{loc}}_Q\ne\mathbf B_Q$ for every $Q>1$: the finite jumps over $x_4=Qx_5$ cannot be neglected. Its constant satisfies
$C^{\mathrm{loc}}(Q)=2Q+(\frac16+o(1))(Q-1)^2\log^2\frac1{Q-1}$ as $Q\to1$ and $C^{\mathrm{loc}}(Q)=(\frac12+o(1))Q\log Q$ as $Q\to\infty$. So
$C^{\mathrm{loc}}(Q)<C(Q)$ for $Q$ near $1$ and for large $Q$.
\end{theorem*}
\textbf{What remains.} A description of $\mathbf B_Q$ for dyadic intervals off the set in \textup{(a)} (by \textup{(b)} only an infinite, recursive one is possible), and $C(Q)$ for fixed $Q$.
```
