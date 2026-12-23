Curated by Paata Ivanisvili

# Blind reconstruction A — target `barker-larman-analytic` (problem N116)

## 0. Verdict

| Claim | Verdict | Level used |
|---|---|---|
| Theorem A (all even N ≥ 4, all p coprime to N; in particular N = 4, p = 1) | **VALID**, own complete proof | level 1 |
| Corollary B | **VALID** | level 1 |
| Addendum C | **VALID** (with δ = ε, the size of the perturbation in Theorem E) | level 1 |

*Statements (short form).* Theorem A: for N ≥ 4 even, (p,N) = 1, 1 ≤ p < N/2, β = πp/N, k ≥ 2 and every ε there is a convex body K with 1. ∂K real-analytic with positive curvature, Rot²K = K, and K = −K if 4 | N; 2. ‖ρ_K−sec β‖_{C^k} < ε, B ⊂ int K; 3. ℓ_K(θ+2π/N) = ℓ_K(θ), i.e. ℓ_K = ℓ_{Rot K}; 4. Rot K ≠ K. (Rot = rotation by 2π/N, ℓ_K(θ) = length(K∩L_θ).) Corollary B: for every r ≥ 1 there are two different such bodies K_i = −K_i, C^k-close to the disc of radius r, with ℓ_{K₁} = ℓ_{K₂}, one a rotation of the other. Addendum C: a family K_δ, 0 < δ ≤ δ₀, with ρ_{K_δ} holomorphic in a fixed strip, |ρ_{K_δ}−sec β| ≤ Cδ there, and max|ρ_{K_δ}−ρ_{Rot K_δ}| ≥ cδ.

Read from the repository: `blind_statements_A.md` of this target and my own earlier report `barker-larman-planar-2/blind_reconstruction_A.md`; the hints file was not opened.

*Disclosure.* I know a proof of the C^∞ version for N = 4: it is the earlier report. Taken over from it (and proved again here, for all N, p): the translation of the chord condition into a condition on a circle map (Section 1) and the idea to look at the two families of orbits belonging to e and e\* (Section 3). The C^∞ construction itself (corrections localized near a fixed point) cannot give analytic bodies and is not used. New here: Sections 2–7.

**Idea.** One looks for a real-analytic circle map σ = id + ε sin ϑ + O(ε²) such that 𝓔[σ] = e(σ−id) − e(id−σ^{−1}) has the period π although σ has only the period 2π. For symmetric σ this can be solved formally to all orders in ε (Section 2). To get an exact solution, write the two orbit families (from the fixed point 0 to the fixed point π, and back) as S₁(x), S₂(x) with S_i(x+1) the next point; they satisfy two second order difference equations with **one** unknown π-periodic function w. A Newton iteration in shrinking complex strips |Im x| < H, H ~ 1/ε, converges if the linearized problem has a right inverse with polynomial losses. This linear problem asks for one π-periodic analytic function z with two prescribed 1-periodic orbit sums. It is solved by Cauchy integrals whose poles lie on two short arcs at different places. Because e''(0) ≠ 0, the time coordinates of the two families differ by about c₁ϑ, so a pole which is near the boundary of the strip of one family is outside the strip of the other family by a fixed amount; the 2×2 system is diagonally dominant for all Fourier modes, and there are no small divisors.

## 1. From bodies to circle maps

**Theorem E.** Let e be holomorphic near 0, real on ℝ, e'(0) = 1 and κ := e''(0)/2 > 0. There are ε₀, ρ₁, C > 0 and for every 0 < ε ≤ ε₀ a function q, holomorphic in |Im ϑ| < ρ₁, real on ℝ, 2π-periodic, with |q(ϑ) − ε sin ϑ| ≤ Cε² in this strip, such that for the diffeomorphism σ = id+q of ℝ the function

(1.1) 𝓔[σ](ϑ) = e(σ(ϑ)−ϑ) − e(ϑ−σ^{−1}(ϑ)) (ϑ ∈ ℝ)

has the period π.

The proof is in Sections 2–6.

**Lemma 1.** Let N ≥ 4 be even, 1 ≤ p < N/2, (p,N) = 1, β = πp/N, P = 2π/N. Let e_N(x) = N cos²β tan(β+x/N); then e_N'(0) = 1 and e_N''(0) = 2tan β/N > 0. Let σ = id+q be as in Theorem E for e = e_N, and σ̂(θ) = (2/N)σ(Nθ/2) = θ + (2/N)q(Nθ/2). If ε is small, the points

(1.2) x(θ) = (cos(β+d(θ)/2))^{−1} e_{φ(θ)}, φ(θ) = β+(θ+σ̂(θ))/2, d = σ̂−id,

run through the boundary of a convex body K, and K has the properties 1, 3, 4 of Theorem A and B ⊂ int K. Moreover ρ_K extends holomorphically to |Im φ| < ρ₁/N, with |ρ_K − sec β| ≤ C'ε there, and

(1.3) ρ_K(φ) − ρ_{Rot K}(φ) = (2ε/N) sec β tan β sin(N(φ−β)/2) + O(ε²), φ ∈ ℝ.

*Proof.* σ̂ commutes with the shift by 2P = 4π/N, hence with the shift by 2π (N/2 is an integer). The tangents L_θ and L_{θ+2α}, 0 < α < π/2, meet at the point with polar angle θ+α at distance 1/cos α from 0; it lies on L_θ at distance tan α from e_θ, on the side of larger angles, and on L_{θ+2α} at distance tan α from e_{θ+2α} on the other side. So x(θ) is the intersection of L_θ and L_{τ(θ)}, τ(θ) = σ̂(θ)+2β (here 2α = 2β+d(θ)). φ is an analytic diffeomorphism of ℝ which commutes with the shift by 2P. Therefore (1.2) is a closed analytic curve with non-vanishing derivative and polar equation ρ = R∘d∘φ^{−1}, R(t) = 1/cos(β+t/2), and ρ(φ+2P) = ρ(φ). We have φ(θ) = β+θ+q(Nθ/2)/N, and |q| ≤ Cε in |Im ϑ| < ρ₁; so for small ε the inverse of φ is defined and holomorphic in |Im φ| < ρ₁/N, with values in |Im θ| < 2ρ₁/N, and |ρ−sec β| ≤ C'ε there. By Cauchy's estimates ρ is C^k-close to the constant sec β for every k; for small ε the curvature (ρ²+2ρ'²−ρρ'')(ρ²+ρ'²)^{−3/2} is positive, and the curve bounds a convex body K with ρ_K = ρ > 1. So B ⊂ int K and Rot²K = K. If 4 | N, then π = (N/2)P is a multiple of 2P, so K = −K.

*The chord function.* x(θ) and x(θ₋) with τ(θ₋) = θ, i.e. θ₋ = σ̂^{−1}(θ−2β), lie on L_θ∩∂K on different sides of e_θ ∈ int K, so K∩L_θ is the segment between them. With ê(x) = tan(β+x/2),

 ℓ_K(θ) = ê(σ̂(θ)−θ) + ê((θ−2β)−σ̂^{−1}(θ−2β)),

because θ−θ₋ = 2β+(θ−2β)−σ̂^{−1}(θ−2β). As N is even and (p,N) = 1, p is odd, so 2β = pP ≡ P modulo 2P. The functions A(θ) = ê(σ̂(θ)−θ) and A₋(θ) = ê(θ−σ̂^{−1}(θ)) have the period 2P. So ℓ_K(θ) = A(θ)+A₋(θ+P), and

 ℓ_K(θ+P)−ℓ_K(θ) = [A(θ+P)−A₋(θ+P)] − [A(θ)−A₋(θ)].

Now A(θ)−A₋(θ) = 𝓔[σ](Nθ/2)/(N cos²β), since ê(σ̂(θ)−θ) = tan(β+q(Nθ/2)/N), and 𝓔[σ] has the period π = NP/2. So ℓ_K(θ+P) = ℓ_K(θ).

*(1.3).* ρ_K(φ) = sec β + ½ sec β tan β·d(θ)+O(ε²), where θ is the parameter of the point with polar angle φ, so θ = φ−β+O(ε) and d(θ) = (2ε/N) sin(Nθ/2)+O(ε²); and ρ_{Rot K}(φ) = ρ_K(φ−P), where N P/2 = π. In particular Rot K ≠ K for small ε. ∎

**Proof of Theorem A.** Take K from Lemma 1 with ε small; property 2 follows from |ρ_K−sec β| ≤ C'ε in |Im φ| < ρ₁/N and Cauchy's estimates. ∎

**Proof of Corollary B.** The numbers p/N with 4 | N, p odd, (p,N) = 1, 1 ≤ p < N/2 are dense in (0,½) (for instance N = 2^j). So there are such N, p with |sec(πp/N) − r| < ε/2 and sec(πp/N) > 1. Take K from Theorem A with ε/2 and K₁ = K, K₂ = Rot K ≠ K. Since 4 | N, K_i = −K_i. ∎

**Proof of Addendum C.** Take K_δ from Lemma 1 with ε = δ; use (1.3). ∎

It remains to prove Theorem E.

## 2. Formal solutions

From now on e is as in Theorem E, κ = e''(0)/2 > 0. For a vector field V(ϑ)d/dϑ let σ_V be the time-one map of its flow.

**Lemma 2.** There are real trigonometric polynomials X₁ = sin ϑ, X₂ = −(2κ/3) sin²ϑ, X₃, X₄, … with X_i(0) = X_i(π) = 0 and X_i(π−ϑ) = X_i(ϑ), such that for every M ≥ 1 and V = Σ_{i≤M} ε^iX_i

 𝓔[σ_V](ϑ) = ½ε² sin 2ϑ + O(ε^{M+2}) uniformly in |Im ϑ| ≤ Y, for every Y.

*Proof.* If V = O(ε) is a polynomial in ε with trigonometric polynomials as coefficients, then σ_V^{±1} = ϑ ± V + ½VV' + O(ε³), everything is holomorphic in (ϑ,ε), the Taylor coefficients in ε are trigonometric polynomials, and

(2.1) 𝓔[σ_V] = VV' + 2κV²V' + O(ε⁴) (V = O(ε)).

If V(π−ϑ) = V(ϑ), then the reflection ρ(ϑ) = π−ϑ gives ρσ_Vρ = σ_V^{−1}, so σ_V(ϑ)−ϑ = (π−ϑ)−σ_V^{−1}(π−ϑ), and therefore

(2.2) 𝓔[σ_V](π−ϑ) = −𝓔[σ_V](ϑ).

Let V_M = Σ_{i≤M}ε^iX_i be constructed, 𝓔[σ_{V_M}] = ½ε² sin 2ϑ + ε^{M+2}Ф + O(ε^{M+3}). (For M = 1 this is (2.1), with Ф = 2κ sin²ϑ cos ϑ.) By (2.2), Ф(π−ϑ) = −Ф(ϑ), so ∫_0^πФ = ∫_π^{2π}Ф = 0; and Ф(0) = Ф(π) = 0, because σ fixes 0 and π. Adding ε^{M+1}X to V_M changes 𝓔 by ε^{M+2}(X₁X)' + O(ε^{M+3}). Put X_{M+1} = −(1/sin ϑ)∫_0^ϑФ. The integral is a trigonometric polynomial with zeros of order ≥ 2 at 0 and π, so X_{M+1} is a trigonometric polynomial vanishing at 0 and π; it has the required symmetry. ∎

## 3. The two orbit families

*Notation.* M is a large integer, fixed at the end of Section 5; V = Σ_{i≤M}ε^iX_i, ν := V'(0) = ε+O(ε²). By symmetry V'(π) = −ν. We use ν as the small parameter; C, c > 0 are constants that do not depend on ε, on the step n of the iteration, and on x; they may depend on e, on M and on the numbers η₀, ξ₁ fixed below. K_0, K_1, K_4 are positive integers which do not depend on ε, n and M. "ε small" may depend on all of them. Let e₁ = e and e₂(x) = e\*(x) = −e(−x); so e_i'(0) = 1, e₂''(0) = −2κ. For functions S on a strip put

 𝓛_i[S](x) = e_i(S(x+1)−S(x)) − e_i(S(x)−S(x−1)).

**The system.** We look for a π-periodic, odd, real-analytic function w and for increasing real-analytic S₁, S₂ : ℝ → (0,π) with S_i(−x) = π−S_i(x), S_i(x) → 0 as x → −∞, such that

(3.1) 𝓛_i[S_i] = w∘S_i, i = 1, 2.

Then S₁(x+1) as a function of S₁(x) will be σ on (0,π), and −S₂(x+1) as a function of −S₂(x) will be σ on (−π,0); see Section 6.

**The approximate solution.** V₁ = V, V₂(ϑ) = −V(−ϑ), and S_i⁰ is the solution of S' = V_i(S), S(0) = π/2. As V_i(π−ϑ) = V_i(ϑ), S_i⁰(−x) = π−S_i⁰(x). Let

 w⁰(ϑ) = ½(𝓔[σ_V](ϑ)+𝓔[σ_V](ϑ+π)), u(ϑ) = ½(𝓔[σ_V](ϑ)−𝓔[σ_V](ϑ+π)).

w⁰ is π-periodic and by (2.2) odd. −S₂⁰ solves S' = V(S). So 𝓛₁[S₁⁰] = 𝓔[σ_V]∘S₁⁰ = (w⁰+u)∘S₁⁰, and 𝓛₂[S₂⁰] = −𝓛₁[−S₂⁰] = −𝓔[σ_V](−S₂⁰) = 𝓔[σ_V](π+S₂⁰) = (w⁰−u)∘S₂⁰. By Lemma 2, u = O(ε^{M+2}). The derivative of 𝓔[σ_V] at a fixed point with multiplier λ is λ+λ^{−1}−2, and the multipliers at 0 and π are e^ν and e^{−ν}; so u has zeros of order ≥ 2 at 0 and π. By the maximum principle for u/sin²ϑ

(3.2) |u(ϑ)| ≤ Cε^{M+2}|sin²ϑ| in |Im ϑ| ≤ Y.

**Coordinates.** Let Θ(ξ) = 2 arctan e^ξ, |Im ξ| < π/2. Then sin Θ = Θ' = 1/cosh ξ, cos Θ = −tanh ξ, Θ(−ξ) = π−Θ(ξ), and

(3.3) sin(Θ(ξ)−Θ(ξ')) = 2 cosh((ξ+ξ')/2) sinh((ξ−ξ')/2) / (cosh ξ cosh ξ'),

(3.4) Im Θ(r−iη) = −artanh(sin η/cosh r) (r ∈ ℝ, 0 ≤ η < π/2).

((3.4): tanh Im ϑ = 2 Im X/(1+|X|²) for X = tan(ϑ/2).) Fix, once for all, c₁ = 4κ/3 and η₀ ∈ (0,π/2), ξ₁ > 0 such that

(3.5) c₁[artanh(sin η₀) − artanh(sin η₀/cosh ξ₁)] ≥ 10;

this is possible, because artanh(sin η₀) → ∞ as η₀ → π/2. Let c₀ = (π/2−η₀)/4 and Y = 1+sup{|Im Θ(ξ)| : |Im ξ| ≤ η₀+3c₀}. Write ch(x) = |cosh νx|, Π_H = {|Im x| < H}. In |Im νx| ≤ η₀+2c₀ we have ch(x) ~ e^{ν|Re x|} (both inequalities with constants C). Functions S will be written as

 S(x) = Θ(νx+ζ(x)); S(−x) = π−S(x) means that ζ is odd.

(3.6) Let H ≤ (η₀+2c₀)/ν and |ζ| ≤ c₀/2, |ζ'| ≤ ν/4 in Π_H. Then S' = (ν+ζ')Θ'(νx+ζ), cν/ch ≤ |S'| ≤ Cν/ch, c/ch ≤ |sin S| ≤ C/ch, and for ξ = νx+ζ(x), |Im ξ'| ≤ η₀+3c₀

 |sin(S(x)−Θ(ξ'))| ≥ c min(1,|ξ−ξ'|)/min(|cosh ξ|,|cosh ξ'|); also |ξ(x)−ξ(x')| ≥ ½ν|x−x'|.

(By (3.3) and |sinh v| ≥ c min(1,|v|)e^{|Re v|}, |cosh v| ≥ ce^{|Re v|} for |Im v| ≤ η₀+3c₀.) In particular S is injective modulo π.

**Lemma 3.** For |Im νx| ≤ η₀+2c₀ we have S_i⁰(x) = Θ(νx+ζ_i⁰(x)) with ζ_i⁰ holomorphic, odd, real on ℝ, |ζ_i⁰| ≤ Cε and |∂^jζ_i⁰(x)| ≤ C_jε²/ch(x) for j ≥ 1. Let x_i(ϑ) be the inverse function of S_i⁰. Then

(3.7) x₁(ϑ) − x₂(ϑ) = c₁(ϑ−π/2) + O(ε) for ϑ ∈ Θ({|Im ξ| ≤ η₀+c₀}).

*Proof.* V_i is a trigonometric polynomial with simple zeros at 0 and π and derivatives ±ν there, so V_i = ν sin ϑ(1+ε sin ϑ·r_i(ϑ)) with trigonometric polynomials r_i, bounded in |Im ϑ| ≤ Y. So ν/V_i − 1/sin ϑ = −εr_i/(1+ε sin ϑ r_i) is holomorphic and O(ε); let G_i be its primitive with G_i(π/2) = 0. As dξ = dϑ/sin ϑ for ϑ = Θ(ξ), the equation νx = ∫_{π/2}^ϑ ν/V_i reads νx = ξ+G_i(Θ(ξ)). So ζ = ξ−νx is the solution of ζ = −G_i(Θ(νx+ζ)), which exists and is unique by contraction; differentiation gives |ζ'| ≤ Cεν/ch, and similarly for higher derivatives (or use Cauchy's estimates). For (3.7) note V₂−V₁ = −(V(ϑ)+V(−ϑ)) is an even trigonometric polynomial which vanishes at 0 and π, hence divisible by sin²ϑ; by Lemma 2, V₂−V₁ = c₁ε² sin²ϑ(1+O(ε)). So x₁−x₂ = ∫_{π/2}^ϑ (V₂−V₁)/(V₁V₂) = c₁(ϑ−π/2)+O(ε). ∎

**Widths of the strips.** Let H₁\* = η₀/ν, H₂\* = H₁\*−Δ, Δ = (c₁/2)[artanh(sin η₀)+artanh(sin η₀/cosh ξ₁)]. From (3.4), (3.5), (3.7) we get for small ε, all t ∈ [0,1] and all H with |H−H_i\*| ≤ 2:

(3.8) if ϑ = S₁⁰(ξ₁/ν+t−iH), |H−H₁\*| ≤ 2, then −Im x₂(ϑ) ≥ H₂\*+2; if ϑ = S₂⁰(t−iH), |H−H₂\*| ≤ 2, then −Im x₁(ϑ) ≥ H₁\*+2.

Indeed in the first case Im ϑ = −artanh(sin η₀/cosh ξ₁)+O(ε), so −Im x₂ = H+Im(x₁−x₂) = H−c₁artanh(sin η₀/cosh ξ₁)+O(ε) ≥ H₁\*−2+(5−Δ)+O(ε) = H₂\*+3+O(ε); in the second case Im ϑ = −artanh(sin η₀)+O(ε) and −Im x₁ = H+c₁artanh(sin η₀)+O(ε) ≥ H₂\*−2+Δ+5+O(ε). So a point near the boundary of the strip of one family is outside the strip of the other family by at least 2, in the natural time unit.

## 4. The linear problem

**Standing assumption** on the current approximation:

(4.1) H₁ ∈ [H₁\*−1, H₁\*], H₂ = H₁−Δ; S_i = Θ(νx+ζ_i), ζ_i = ζ_i⁰+χ_i, with χ_i holomorphic in Π_{H_i}, odd, real on ℝ, and there |∂^jχ_i| ≤ τ for j ≤ 6, ch(x)|∂^j[χ_i(x+1)−χ_i(x)]| ≤ τ for j ≤ 1, where τ = ν^{K_0}.

Then (3.6) applies to S_i in Π_{H_i}, and S_i = S_i⁰∘Y_i with Y_i = id+υ_i, |∂^jυ_i| ≤ Cν^{−1}τ (j ≤ 6): solve ν(x+υ)+ζ_i⁰(x+υ) = νx+ζ_i⁰(x)+χ_i(x) and use |∂ζ_i⁰| ≤ Cε².

For a function z on the images of S_l let per_l[z](x) = Σ_{k∈ℤ} S_l'(x+k) z(S_l(x+k)). Let E_j(x) = e^{2πijx},

 𝒞(ϑ,ϑ_*) = (sin²ϑ/sin²ϑ_*) cot(ϑ−ϑ_*).

As a function of ϑ, 𝒞 is π-periodic, has a double zero at ϑ = 0 and simple poles with residue 1 at ϑ_*+πℤ. Let 0 < ϱ ≤ ½ and for 0 ≤ t ≤ 1

 p₁(t) = ξ₁/ν+t−i(H₁−ϱ/2), p₂(t) = t−i(H₂−ϱ/2), ϑ_i(t) = S_i(p_i(t)).

For a = (a₁,a₂), a_i = Σ_{j≥1}a_{ij}E_j, let ‖a‖ = max_i Σ_{j≥1}|a_{ij}|e^{2πj(H_i−ϱ/4)}; so |a_i(p_i(t))| ≤ ‖a‖. Put

(4.2) z_a(ϑ) = (i/2π) Σ_{i=1,2} ∫_0^1 a_i(p_i(t)) 𝒞(ϑ,ϑ_i(t)) dt.

**Lemma 4.** There is an integer K_1 such that for K_0 > K_1 and small ε, for all H_i, χ_i as in (4.1), all ϱ ∈ (0,½], and |Im x| < H_l−ϱ/2

 per_l[z_a](x) = a_l(x) + Σ_{j∈ℤ} ρ_{lj}E_j(x), Σ_{j≠0}|ρ_{lj}|e^{2π|j|H_l} ≤ ‖a‖/10 (l = 1,2).

*Proof.* per_l[z_a] = (i/2π)Σ_i∫_0^1a_i(p_i(t))f_{li}(x,t)dt with f_{li}(x,t) = Σ_kS_l'(x+k)𝒞(S_l(x+k),ϑ_i(t)); by (3.6) the terms are O(ch(x+k)^{−3}).

*(i) χ₁ = χ₂ = 0.* The j-th Fourier coefficient of f_{li}(·,t) is ∫(S_l⁰)'(x)𝒞(S_l⁰(x),ϑ_i(t))e^{−2πijx}dx over a line Im x = y, |y| < H_l−ϱ/2. The integrand is meromorphic in |Im νx| ≤ η₀+2c₀, and since S_l⁰ is injective modulo π there is exactly one pole x_\*, with residue e^{−2πijx_\*}: x_\* = p_l(t) if i = l, and x_\* = x_l(ϑ_i(t)), −Im x_\* ≥ H_l\*+2, if i ≠ l, by (3.8) (and −Im x_\* ≤ H_l\*+C). For j < 0 move the line to Im νx = η₀+c₀, for j > 0 to Im νx = −(η₀+c₀). On these lines the integrand without the exponential is O(ch^{−3}). So for j ≠ 0

 f̂_{li}(j) = −2πi e^{−2πijx_\*}·1_{j>0} + O(ν^{−1}e^{−2π|j|(η₀+c₀)/ν}).

For i = l the first term contributes ∫_0^1a_l(p_l(t))e^{−2πijp_l(t)}dt = a_{lj} to the j-th coefficient of per_l[z_a], which is the main term. For i ≠ l its contribution is at most ‖a‖e^{−2πj(H_l\*+2)}, and Σ_{j≥1}e^{2πjH_l}e^{−2πj(H_l\*+2)} ≤ 1/(e^{4π}−1) < 10^{−4}. The error terms give at most Cν^{−1}Σ_{j≥1}e^{2πj(H_l−(η₀+c₀)/ν)}‖a‖ ≤ Cν^{−1}e^{−2πc₀/ν}‖a‖.

*(ii) General case.* Let f⁰_{li} be the functions from (i) and D_{li} = f_{li}−f⁰_{li}. For i = l both have simple poles with residue 1 at p_l(t)+ℤ; for i ≠ l there are no poles in Π_{H_l} (see below). So D_{li} is holomorphic and 1-periodic in Π_{H_l}. We show

(4.3) |∂_x²D_{li}| ≤ ν^{−K_1}τ in Π_{H_l}.

Then |D̂_{li}(j)| ≤ ν^{−K_1}τ(2πj)^{−2}e^{−2π|j|H_l}, so Σ_{j≠0}|D̂_{li}(j)|e^{2π|j|H_l} ≤ ν^{K_0−K_1} is small, and the lemma follows. Let k(x,x') = (S_l⁰)'(x)𝒞(S_l⁰(x),S_l⁰(x')) for x, x' in |Im νx| ≤ η₀+3c₀/2, |Re x'| ≤ C/ν. By (3.6)

 |k(x,x')| ≤ C ch(x)^{−3}(ν+|x−x'|^{−1}),

and k(x,x')−1/(x−x') is holomorphic and bounded for |x−x'| ≤ 3; by Cauchy's estimates the derivatives of k (for |x−x'| ≥ 1) and of k−1/(x−x') (for |x−x'| ≤ 2) satisfy similar bounds. Since S_l = S_l⁰∘Y_l,

 f_{ll}(x,t) = Σ_kY_l'(x+k)k(Y_l(x+k),Y_l(p)), p = p_l(t); f⁰_{ll}(x,t) = Σ_kk(x+k,p).

The terms with |x+k−p| ≥ 2 differ, together with two x-derivatives, by at most Cν^{−1}τch(x+k)^{−3}; the sum over k is ≤ Cν^{−2}τ. In the at most 5 other terms the difference of the bounded parts is O(ν^{−1}τ), and the polar parts give, with x instead of x+k,

 Y_l'(x)/(Y_l(x)−Y_l(p)) − 1/(x−p) = ∫_0^1sυ_l''(p+s(x−p))ds / (1+∫_0^1υ_l'(p+s(x−p))ds),

which is O(ν^{−1}τ) together with two derivatives. For i ≠ l write ϑ_i(t) = S_i⁰(Y_i(p_i(t))) = S_l⁰(x''), x'' = x_l(ϑ_i(t)). Since x_l∘S_i⁰ − id = O(1) is holomorphic in a strip of width ~1/ν, |x''−x_\*| ≤ Cν^{−1}τ, so −Im x'' ≥ H_l\*+3/2, there are no poles in Π_{H_l}, and f_{li}−f⁰_{li} = Σ_k[Y_l'(x+k)k(Y_l(x+k),x'')−k(x+k,x_\*)] is estimated as above, without polar parts. ∎

**Lemma 5 (right inverse).** Let K_0 > K_1, ε small, (4.1), 0 < ϱ ≤ ½. Let F_i be holomorphic in Π_{H_i}, odd, real on ℝ, |F_i| ≤ δ ch^{−2}. There is a π-periodic odd function z, real on ℝ, holomorphic outside finitely many compact arcs modulo π, such that

(4.4) Σ_kS_i'(x+k)[z(S_i(x+k))−F_i(x+k)] = 0 for |Im x| < H_i−ϱ/2, i = 1, 2,

(4.5) |z(S_i(x))| ≤ Z ch(x)^{−2} for |Im x| ≤ H_i−⅞ϱ, |z(ϑ)| ≤ Z|sin²ϑ| for |ϑ| ≤ r₁, Z := Cν^{−1}ϱ^{−2}δ,

where r₁ > 0 does not depend on ε, ϱ, F_i, χ_i.

*Proof.* α_i(x) = Σ_kS_i'(x+k)F_i(x+k) is 1-periodic, holomorphic in Π_{H_i}, real on ℝ and odd (S_i' is even), and |α_i| ≤ CνδΣ_kch(x+k)^{−3} ≤ Cδ. So α_i = Σ_{j≠0}α_{ij}E_j, |α_{ij}| ≤ Cδe^{−2π|j|H_i}, α_{i,−j} = \overline{α_{ij}}. Let α_i⁺ = Σ_{j≥1}α_{ij}E_j, α⁺ = (α₁⁺,α₂⁺); then ‖α⁺‖ ≤ CδΣ_je^{−πjϱ/2} ≤ Cδ/ϱ. Write f†(ϑ) = \overline{f(ϑ̄)}. For z = z_a+z_a†, Lemma 4 gives per_l[z] = a_l+a_l†+c_l+Σ_{j≠0}(ρ_{lj}+\overline{ρ_{l,−j}})E_j with c_l ∈ ℝ. The map 𝓡 : a ↦ (Σ_{j≥1}(ρ_{lj}+\overline{ρ_{l,−j}})E_j)_{l=1,2} is real-linear and ‖𝓡a‖ ≤ ‖a‖/5. So a = (1+𝓡)^{−1}α⁺ exists, ‖a‖ ≤ Cδ/ϱ, and per_l[z] = α_l+c_l. Since z(−S_l(x+k)) = z(π−S_l(x+k)) = z(S_l(−x−k)), per_l[z(−·)](x) = per_l[z](−x) = −α_l(x)+c_l. Hence ½(z(ϑ)−z(−ϑ)), which we call z again, is odd and per_l[z] = α_l for l = 1, 2. This is (4.4). The poles of the kernels in z are the points ±ϑ_i(t), ±\overline{ϑ_i(t)} modulo π. In terms of S_l they are S_l(x') with |Im x'| = H_l−ϱ/2 (for i = l, since −S_l(x) ≡ S_l(−x)) or with |Im x'| ≥ H_l\*+3/2 (for i ≠ l; here S_l⁰ instead of S_l), and |Re x'| ≤ C/ν. So for |Im x| ≤ H_l−⅞ϱ we have |x−x'| ≥ 3ϱ/8, and (3.6) gives |𝒞(S_l(x),·)| ≤ C ch(x)^{−2}/(νϱ). This is the first part of (4.5). As ε → 0 the arcs converge to the points Θ(±ξ₁±iη₀), Θ(±iη₀) modulo π, which are not in πℤ; so they keep a distance ≥ 2r₁ from πℤ, and the second part follows. ∎

## 5. The iteration

**Lemma 6 (one step).** Let K_0 > K_1, ε small, (4.1), 0 < ϱ ≤ ½. Let w be π-periodic, odd, real on ℝ, with w∘S_i holomorphic in Π_{H_i}, and let F_i = 𝓛_i[S_i]−w∘S_i satisfy |F_i| ≤ δch^{−2} in Π_{H_i}, where δ ≤ ν⁸ϱ³. Let z be the function of Lemma 5 for F_i. There are odd functions Υ_i, holomorphic in Π_{H_i−⅞ϱ}, real on ℝ, with

(5.1) |Υ_i| + ch(x)|Υ_i(x+1)−Υ_i(x)| ≤ ν^{−5}ϱ^{−2}δ,

such that for Ŝ_i = Θ(νx+ζ_i+Υ_i), ŵ = w+z the function ŵ∘Ŝ_i is holomorphic in Π_{H_i−ϱ} and |𝓛_i[Ŝ_i]−ŵ∘Ŝ_i| ≤ ν^{−15}ϱ^{−6}δ² ch^{−2} there.

*Proof.* We omit the index i. F is real on ℝ and odd: S(−x) = π−S(x) gives 𝓛[S](−x) = −𝓛[S](x), and w(S(−x)) = w(−S(x)) = −w(S(x)). So Lemma 5 applies. In |Im x| < H−⅞ϱ let

 g = S'(z∘S−F), N(x) = Σ_{k≥0}g(x−k) = −Σ_{k≥1}g(x+k), b(x) = e_i'(S(x+1)−S(x)), B(x) = b(x)S'(x)S'(x+1), h = N/B,

 y(x) = ½[Σ_{k≥1}h(x−k)−Σ_{k≥0}h(x+k)], Υ = (ν+ζ')y.

The two expressions for N agree by (4.4). By (4.5), |g| ≤ CνZch^{−3}; using the first expression for Re x ≤ 0 and the second for Re x ≥ 0, |N| ≤ CZch^{−3}. By (3.6) |B| ≥ cν²ch^{−2}. So |h| ≤ CZν^{−2}ch^{−1}, |y| ≤ CZν^{−3}, |Υ| ≤ CZν^{−2}. Moreover y(x+1)−y(x) = h(x), and |ζ'(x+1)−ζ'(x)| ≤ Cε²/ch(x) by Lemma 3 and (4.1), so |Υ(x+1)−Υ(x)| ≤ CZν^{−1}/ch(x). This gives (5.1). g is odd, so N(−x−1) = N(x); also B(−x−1) = B(x), h(−x−1) = h(x), and y is odd; ζ' is even, so Υ is odd.

*The linearized equation.* Let D𝓛[φ](x) = b(x)(φ(x+1)−φ(x))−b(x−1)(φ(x)−φ(x−1)). Differentiating F = 𝓛[S]−w∘S we get D𝓛[S']−w'(S)S' = F'. Therefore

 S'·{D𝓛[S'y]−w'(S)S'y} = B(x)(y(x+1)−y(x))−B(x−1)(y(x)−y(x−1))+S'F'y = N(x)−N(x−1)+S'F'y = g+S'F'y,

that is

(5.2) D𝓛[S'y]−w'(S)S'y−z∘S = −F+F'y.

*The remainder.* For complex s, |s| ≤ R := ν⁷ϱ³/δ, let S_s = Θ(νx+ζ+sΥ) in Π_{H−ϱ}. By (5.1), |sΥ|+ch|s(Υ(x+1)−Υ(x))| ≤ ν²ϱ. So there is a unique small τ_s(x) with S_s(x) = S(x̃), x̃ = x+τ_s(x), i.e. νx̃+ζ(x̃) = νx+ζ(x)+sΥ(x); |τ_s| ≤ 2νϱ ≤ ϱ/16, and x̃ ∈ Π_{H−⅞ϱ}. In particular (w+sz)∘S_s is defined and holomorphic in x and s. Put

 F(s) = 𝓛[S_s]−(w+sz)∘S_s = {𝓛[S_s](x)−𝓛[S](x̃)} + F(x̃) − s z(S(x̃)).

Subtracting the equations for τ_s(x+1) and τ_s(x),

 ν(τ_s(x+1)−τ_s(x)) + [ζ(x+1+τ_s(x+1))−ζ(x+1+τ_s(x))] = s(Υ(x+1)−Υ(x)) − [ζ₁(x+τ_s(x))−ζ₁(x)], ζ₁(x) := ζ(x+1)−ζ(x),

and |ζ₁'| ≤ Cε²/ch, |ζ'| ≤ Cε², so |τ_s(x±1)−τ_s(x)| ≤ C/ch(x). As S_s(x±1) = S(x±1+τ_s(x±1)) and |S'| ≤ Cν/ch, the bracket {…} is at most Cν/ch². Also |F(x̃)| ≤ Cδ/ch² and |s z(S(x̃))| ≤ CRZ/ch² ≤ ν⁵/ch². So |F(s)| ≤ ch(x)^{−2} for |s| ≤ R, and F(s) is holomorphic in s. As R ≥ 2, Cauchy's estimates give |F(1)−F(0)−∂_sF(0)| ≤ 2R^{−2}ch^{−2}. Since ∂_sS_s = Θ'(νx+ζ)Υ = S'y at s = 0, (5.2) shows F(0)+∂_sF(0) = F'y, and |F'y| ≤ Cϱ^{−1}δch^{−2}·CZν^{−3} by Cauchy's estimate. Altogether |F(1)| ≤ (2ν^{−14}ϱ^{−6}+Cν^{−4}ϱ^{−3})δ²ch^{−2}. ∎

**Proposition 7.** For small ε there are S_i = Θ(νx+ζ_i^∞), ζ_i^∞ holomorphic in Π_{H_i\*−1}, odd, real on ℝ, and a π-periodic odd function w, holomorphic in a neighbourhood of ℝ which contains S₁(Π_{H₁\*−1}), S₂(Π_{H₂\*−1}) and the disc |ϑ| < r₁, real on ℝ, such that (3.1) holds, and

(5.3) |ζ_i^∞−ζ_i⁰| ≤ ν⁹, |w−w⁰| ≤ ν⁹|sin²ϑ| for |ϑ| < r₁.

*Proof.* Let K_0 = K_1+10, K_4 = K_0+30, M = K_4. (K_1 does not depend on M.) Let H_i^{(n)} = H_i\*−1+2^{−n}, ϱ_n = H_i^{(n)}−H_i^{(n+1)} = 2^{−n−1}. Start with S_i⁰, w⁰; by Section 3 the errors are ±u∘S_i⁰, so by (3.2), (3.6) they are bounded by δ_0ch^{−2} with δ_0 = Cε^{M+2} ≤ ν^{K_4}. Apply Lemma 6 successively with ϱ = ϱ_n. We claim that (4.1) holds at every step and

(5.4) δ_n ≤ ν^{K_4}2^{−20n}.

If this is true up to n, then δ_{n+1} ≤ ν^{−15}2^{6n+6}ν^{2K_4}2^{−40n} ≤ ν^{K_4}2^{−20(n+1)}. The increments Υ^{(n)} are bounded by ν^{−5}2^{2n+2}δ_n in the strip of width H_i^{(n+1)}+ϱ_n/8, so by Cauchy's estimates their derivatives of order ≤ 6 in Π_{H_i^{(n+1)}} are ≤ Cν^{K_4−5}2^{−12n}, and the same holds for ch·∂^j[Υ^{(n)}(x+1)−Υ^{(n)}(x)], j ≤ 1. The sum over n is ≤ ν^{K_4−6} ≤ τ. So (4.1) holds for n+1. The condition δ_n ≤ ν⁸ϱ_n³ is satisfied.

Hence ζ_i^{(n)} → ζ_i^∞ uniformly in Π_{H_i\*−1}. Let S_i = Θ(νx+ζ_i^∞). As in the proof of Lemma 6, for x ∈ Π_{H_i\*−1} we have S_i(x) = S_i^{(n)}(x̃) with |x̃−x| ≤ Cν^{−1}Σ_{m≥n}sup|Υ^{(m)}| ≤ ϱ_n/8. So by (4.5) |z^{(n)}(S_i(x))| ≤ Cν^{−1}ϱ_n^{−2}δ_nch^{−2} for all n and x ∈ Π_{H_i\*−1}, and |z^{(n)}(ϑ)| ≤ Cν^{−1}ϱ_n^{−2}δ_n|sin²ϑ| for |ϑ| < r₁. Therefore w = w⁰+Σ_nz^{(n)} converges uniformly on the sets mentioned (which are open; all z^{(n)} are single-valued modulo π), w^{(n)} → w and w^{(n)}∘S_i^{(n)} → w∘S_i locally uniformly in Π_{H_i\*−1}, and (3.1) follows by passing to the limit in 𝓛_i[S_i^{(n)}]−w^{(n)}∘S_i^{(n)} = O(δ_n). ∎

## 6. The fixed points; proof of Theorem E

Let S₁, S₂, w be as in Proposition 7. The functions S_i : ℝ → (0,π) are increasing bijections. Define

(6.1) σ(S₁(x)) = S₁(x+1) on (0,π), σ(−S₂(x)) = −S₂(x+1) on (−π,0), σ(0) = 0, σ(π) = π,

and σ(ϑ+2π) = σ(ϑ)+2π. By (3.1), 𝓔[σ] = w on (0,π). On (−π,0) we have 𝓛₁[−S₂] = −𝓛₂[S₂] = −w∘S₂ = w∘(−S₂), so 𝓔[σ] = w there too. At the points of πℤ both sides vanish. Hence 𝓔[σ] = w on ℝ, and w is π-periodic. σ is real-analytic on (0,π) and (−π,0). It remains to study it near 0 and π.

**Lemma 8.** After decreasing r₁ (independently of ε), for small ε there is a holomorphic function q⁰ in 𝔻 = {|ϑ| < r₁}, |q⁰−q_V| ≤ ν⁵|ϑ|², q_V := σ_V−id, such that σ(ϑ) = ϑ+q⁰(ϑ) for −r₁ < ϑ < r₁.

*Proof.* q_V = ε sin ϑ+O(ε²), so for small r₁ and ε we have |q_V'−ν| ≤ ν/10 in |ϑ| ≤ 2r₁. Let 𝒬 be the set of holomorphic q in 𝔻 with |q−q_V| ≤ ν⁵|ϑ|². For q ∈ 𝒬, |q(ϑ)/ϑ−ν| ≤ ν/5, and |q'−ν| ≤ ν/5 in |ϑ| ≤ e^{−ν/2}r₁ (Cauchy). So σ_q = id+q has an inverse on 𝔻, with |σ_q^{−1}(ϑ)| ≤ |ϑ|/(1+0.8ν). For ϑ ∈ 𝔻 put

 𝒯(q)(ϑ) = e^{−1}( w(ϑ)+e(ϑ−σ_q^{−1}(ϑ)) );

𝒯(q) = q means that 𝓔[σ_q] = w in 𝔻. Let q, q̂ ∈ 𝒬, η = σ_q^{−1}(ϑ), η̂ = σ_{q̂}^{−1}(ϑ). From η+q(η) = η̂+q̂(η̂) we get (η̂−η)(1+∫_0^1q̂'(η+s(η̂−η))ds) = (q−q̂)(η), so |η̂−η| ≤ |(q−q̂)(η)|/(1+0.7ν). Since |w| ≤ Cν²|ϑ| in 𝔻, the numbers 𝒯(q)(ϑ) and ϑ−η differ by O(ν²), so the quotients of values of e' which occur are 1+O(ν²), and

(6.2) |𝒯(q)−𝒯(q̂)|(ϑ) ≤ (1+Cν²)(1+0.7ν)^{−1}|(q−q̂)(η)|, |η| ≤ |ϑ|/(1+0.8ν).

So 𝒯 is a contraction with the factor 1−ν in the norm sup|q(ϑ)|/|ϑ|², and also in the norm sup|q(ϑ)|/|ϑ|. With w^♯ := 𝓔[σ_V] in place of w the function q_V is a fixed point, and |w−w^♯| ≤ |w−w⁰|+|u| ≤ 2ν⁹|ϑ|² by (5.3), (3.2); so |𝒯(q_V)−q_V| ≤ 3ν⁹|ϑ|², and 𝒯 maps 𝒬 into itself. Let q⁰ be the fixed point; it is real on ℝ.

Let q₁(ϑ) = σ(ϑ)−ϑ for 0 < ϑ < r₁. By (3.1) it satisfies e(q₁(ϑ))−e(ϑ−σ^{−1}(ϑ)) = w(ϑ). Since tan(S₁(x+1)/2)/tan(S₁(x)/2) = exp(ν+ζ₁^∞(x+1)−ζ₁^∞(x)) and |ζ₁^∞(x+1)−ζ₁^∞(x)| ≤ Cε², we have |q₁(ϑ)/ϑ−ν| ≤ ν/5 if r₁ and ε are small. So s := sup_{0<ϑ<r₁}|q₁−q⁰|/ϑ is finite. The derivation of (6.2) uses only the derivative of q̂; applied to q = q₁, q̂ = q⁰ it gives s ≤ (1−ν)s, so s = 0. The same argument works on (−r₁,0), where σ satisfies the same equation. ∎

*Near π.* Let ρ(ϑ) = π−ϑ. From S_i(−x) = π−S_i(x) and (6.1), ρσρ = σ^{−1} modulo 2π. So near π, σ = ρσ^{−1}ρ is holomorphic by Lemma 8.

*End of the proof of Theorem E.* So σ is a real-analytic diffeomorphism of ℝ which commutes with the shift by 2π, and 𝓔[σ] = w has the period π. It extends holomorphically to S₁(Π_{H₁\*−3/2}) and −S₂(Π_{H₂\*−3/2}) by (6.1), and to discs of a fixed radius about 0 and π. For small ε these sets contain Θ({|Im ξ| < η₀/2}), −Θ({|Im ξ| < η₀/2}) and the discs of radius r₁/2 about 0 and π, whose union (modulo 2π) contains a strip |Im ϑ| < ρ₁ with ρ₁ independent of ε. (The extensions agree on overlaps: cover the strip by small discs about 0 and π and by rectangles symmetric to ℝ inside the lens domains; the overlaps are connected and meet ℝ.) In the discs |σ−σ_V| ≤ Cν⁵ (near π by symmetry). On S₁(Π_{H₁\*−3/2}) write S₁ = S₁⁰∘(id+υ); then σ(S₁(x)) = S₁⁰(x+1+υ(x+1)) and σ_V(S₁(x)) = S₁⁰(x+1+υ(x)), so |σ−σ_V| ≤ Cν|υ(x+1)−υ(x)| ≤ Cν⁵; the same for S₂. Hence q = σ−id = q_V+O(ν⁵) = ε sin ϑ+O(ε²) in |Im ϑ| < ρ₁. ∎

## 7. Remarks and checks

* *Where N, p enter.* Only through e_N(x) = N cos²β tan(β+x/N), i.e. through κ = tan β/N. The parity of p is used in Lemma 1 (2β ≡ P modulo 2P), the condition κ ≠ 0 in (3.5) and (3.7). For κ = 0 the two time coordinates coincide to first order and the 2×2 system of Section 4 degenerates, so this method needs κ ≠ 0. (If e is odd up to a constant, Theorem E is trivial: σ = time-one map of ε sin ϑ.) By (3.5) the admissible ε are extremely small; no attempt was made to get a realistic ε₀. No uniformity in N, p is obtained, in agreement with the "not claimed" list.
* *The trivial solutions.* σ with period π give Rot K = K. The solution above has σ−id = ε sin ϑ+O(ε²), whose leading term changes sign under ϑ → ϑ+π, so it is not of this kind; (1.3) gives the size of the difference.
* *Degenerate directions.* At the N directions θ with sin(Nθ/2) = 0 the tangent orbit closes after N steps: K contains in its boundary the vertices of a regular (star-)polygon circumscribed about B (for N = 4: a square). These are the fixed points 0, π of σ; near them σ is analytic by Lemma 8, not only smooth.
* *Constants are not lost.* ν is kept fixed during the iteration: all corrections z have double zeros at 0 and π, so w'(0) = 2cosh ν−2 does not change, and the errors F_i stay O(ch^{−2}). The mean value of the orbit sums α_i (the mode j = 0, which cannot be corrected) is zero because all functions are odd.
* *Loss of domain.* The strips shrink from H_i\* to H_i\*−1 in the time unit of the map, i.e. by O(ε) in the ϑ-plane; the losses 2^{6n} in Lemma 6 are absorbed by the quadratic convergence. The powers ν^{−15} are absorbed by the order M of the formal solution.

*Numerical evidence* (`code_blind_A/newton_analytic.py`; nothing in the proof depends on it). A Gauss–Newton iteration for trigonometric polynomials q of degree 60, started from the formal solution with M = 2, converges for (N,p,ε) = (4,1,0.3), (4,1,0.6), (6,1,0.5), (8,3,0.15) to functions q with exponentially decreasing Fourier coefficients for which the π-antiperiodic part of 𝓔[σ] is ≤ 2·10^{−15} on a finer grid (the periodic part is 10^{−2}–10^{−1}). For ε = 0.6 the exponentially small effects e^{−π²/ε} ≈ 7·10^{−8} are far above this error, so they are really compensated. The corresponding bodies are convex (minimal curvature 0.53, 0.22, 0.49, 0.10). Their chord lengths, computed directly from ρ_K by root finding, satisfy max|ℓ_K(θ+2π/N)−ℓ_K(θ)| ≤ 5·10^{−15}, while max|ρ_K−ρ_{Rot K}| = 0.21, 0.43, 0.11, 0.24, and ℓ_K is not constant.

## 8. Literature and what was used

The literature was searched only after the proofs had been written (about 03:00 PT, 22 December 2026; the search for the planar problem in general had been made at 02:00 PT for the earlier report). No result came from a copy of this repository.

* I found no planar pair of different bodies with equal tangent chords in print, neither smooth nor analytic; arXiv:2610.10229 (October 2026) calls the problem open even in the plane. Theorem A and Corollary B answer Problem 5 of the survey of Alfonseca, Nazarov, Ryabogin and Yaskin, and disprove the planar case (inner body a disc) of Conjecture 2 of Barker and Larman, also for real-analytic boundaries.
* No contradiction with known results: if ℓ_K is constant, K is a disc (Santaló; Barker–Larman, Theorem 1), and here ℓ_K is not constant because K is not a disc; by Barker–Larman, Lemma 2, for two different bodies with equal tangent chords the number of steps of a closed tangent polygon is even, and here it is N.
* A related but different situation is the equichordal point problem (M. Rychlik, Electron. Res. Announc. Amer. Math. Soc. 2 (1996), 108–123): there a curve would have to be a heteroclinic connection of a *given* algebraic map, and it does not exist. Here the map is not given: the function w (the chord function) is free, and it is used to close both connections.

Used without proof: Cauchy's estimates, the maximum principle, Fourier series of periodic holomorphic functions, the residue theorem, the contraction principle, and the fact that a closed curve with positive curvature and total curvature 2π bounds a strictly convex body. No published theorem beyond textbooks is needed (no KAM or Nash–Moser theorem is quoted; the iteration is carried out in Section 5).
