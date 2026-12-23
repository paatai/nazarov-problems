Curated by Paata Ivanisvili

# Blind reconstruction A2: Problem 8 of Busemann and Petty in ℝ⁵

Input: `blind_statements_A2.md` (md5 4cd1620964c36154a53a09f23c1eb2f3), opened 22 December 2026, 13:32 PT, and my own reconstruction of part A (`blind_reconstruction_A.md`, `code_blind_A/`). **Level 1:** the hints were not opened. First version of this report: 14:01 PT; final version: 14:18 PT.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Proposition 2 (all n ≥ 3) | **PROVED** | Section 1 |
| Theorem B₅ (n = 5), with "equality only for the unit ball" | **PROVED** (with a computation in rigorous interval arithmetic) | Sections 2–8 |
| Theorem A₅ (n = 5) | **PROVED** | Section 9, from Proposition 2 and Theorem B₅ |

All proofs are complete. Theorem B₅ rests on a certificate of 464 cells, each with a few inequalities between explicit functions of one variable; they cover the whole range of (λ,N) and all values of the inradius, including the neighbourhood of the ball, and they are verified by my own program with outward rounding, and once more by a second program with another method and another arithmetic.

No correction of the statements is needed. The Faber–Krahn inequality, which is in the list of black boxes, is **not** used.

*Route.* As for n = 4 everything is reduced to the law of the radial function ρ. Three things are different. (1) The function Γ(a,h/N^{1/5}) decreases in h, and a direction u with a large section a(u) must have a large h(u): comparison with truncated cones gives the sharp lower bound of h(u) for given a(u) and given second moment. This makes Γ less than 0.5, and strongly negative for the largest sections. (2) Two parameters, λ = 𝔼ρ⁷/𝔼ρ⁵ and N = 𝔼ρ⁵, are fixed up to small intervals. (3) The true inradius r₀ = min ρ is a third parameter: a large r₀ improves the lower bound of the surface area, and a small r₀ puts K into a slab, which forces a definite deviation of ρ from 1. The remaining inequalities are pointwise inequalities in one variable, one for each cell of (λ,N,r₀); they are checked with rigorous rounding. A special cell contains the ball.

---

## 1. Proposition 2 (all n ≥ 3)

Let K be normalised, 𝔼ρ^{n−1} = 1, and dS_K = C A_K^{n+1}du. Put C' = Cκ_{n−1}^{n+1} and x = h/N^{1/n}. Since A_K = κ_{n−1}a, S(K) = C∫A_K^{n+1}du and n|K| = ∫h dS_K, we have

V = C'𝔼a^{n+1}, N = C'𝔼[h a^{n+1}], so v = N^{1−1/n} = C'𝔼[x a^{n+1}].

By the Blaschke–Santaló inequality 𝔼h^{−n} = |K°|/κ_n ≤ κ_n/|K| = 1/N, that is 𝔼x^{−n} ≤ 1.

*C' ≤ v.* As 𝔼a = 1, Hölder's inequality with the exponents n+1 and (n+1)/n gives 1 = 𝔼[(x a^{n+1})^{1/(n+1)}x^{−1/(n+1)}] ≤ (𝔼[x a^{n+1}])^{1/(n+1)}(𝔼x^{−1/n})^{n/(n+1)}, and 𝔼x^{−1/n} ≤ (𝔼x^{−n})^{1/n²} ≤ 1. So 𝔼[x a^{n+1}] ≥ 1, and v = C'𝔼[x a^{n+1}] ≥ C'.

*Conclusion.* With y = x in the definition of Γ: Γ(a,x) ≥ a^{n+1}(1−x) + (1−x^{−n})/n. Hence 𝔼Γ(a,x) ≥ 𝔼a^{n+1} − 𝔼[x a^{n+1}] = (V−v)/C'. By the isoperimetric inequality V ≥ v; so (V−v)/C' ≥ (V−v)/v = V/v − 1. ∎

*Two properties of Γ.* The function y ↦ a^{n+1}(1−y) + (1−y^{−n})/n is concave on (0,∞) with its maximum at y = 1/a. So

**(1.1)** Γ(a,·) is nonincreasing; Γ(a,x) ≤ Γ₀(a) := a^{n+1} − ((n+1)/n)a^n + 1/n, with equality if x ≤ 1/a; and Γ(a,x) = a^{n+1}(1−x) + (1−x^{−n})/n if x ≥ 1/a.

For n = 5: Γ₀(a) = (a−1)²j(a), j(a) = a⁴ + (4/5)a³ + (3/5)a² + (2/5)a + 1/5; j is increasing for a > 0 and j(1) = 3.

## 2. Notation and plan for Theorem B₅

From now on n = 5, K is isotropic and 𝔼ρ⁴ = 1. 𝔼 is the mean over S⁴, g_k the part of g of degree k, 𝓡g(u) the mean of g over the great sphere S⁴∩u^⊥. Then a = 𝓡(ρ⁴), N = 𝔼ρ⁵, V = S(K)/(5κ₅), v = N^{4/5}. For the unit ball both sides of Theorem B₅ are 0. We assume

**(2.1)** V/v − 1 ≤ 𝔼Γ(a,h/N^{1/5})

and show ρ ≡ 1. Put λ = 𝔼ρ⁷/𝔼ρ⁵, θ = N/λ^{1/2}, r₀ = min ρ = min h.

## 3. Isotropic position; the relation of a(u) and h(u)

**Lemma 1.** Let f be an even probability density on [−H,H] such that f^{1/4} is concave on [−H,H], q² = ∫s²f. (a) 3q² ≤ H² ≤ 21q². (b) For c ∈ [0,1] let m₀(c) = ∫₀¹(1−cτ)⁴dτ = 1−2c+2c²−c³+c⁴/5, m₂(c) = ∫₀¹τ²(1−cτ)⁴dτ = 1/3−c+(6/5)c²−(2/3)c³+c⁴/7, g(c) = m₂(c)^{1/2}m₀(c)^{−3/2}, H(c) = (m₀(c)/m₂(c))^{1/2}. The functions g and H are increasing on [0,1], g(0) = 3^{−1/2}, H(0) = 3^{1/2}. There is c ∈ [0,1] with 2q f(0) = g(c), and H ≥ q·H(c).

*Proof.* k = f^{1/4} is even and concave, hence nonincreasing on [0,H]. (a) As for n = 4 (part A, Lemma 1): f − 1/(2H) changes its sign at most once on [0,H], from + to −; and f/(H−s)⁴ is nondecreasing, so f − (5/(2H⁵))(H−s)⁴ changes its sign at most once, from − to +; the second moment of the last density is H²/21.
(b) *Monotonicity.* On [0,1] consider the density proportional to (1−cτ)⁴; for c' > c the quotient of the two densities is decreasing in τ, so the mean of τ², which is m₂/m₀, decreases in c, and H(c) increases. For g let f_c be the even density with f_c(s) = (1−c|s|/L_c)⁴ on [−L_c,L_c], L_c = 1/(2m₀(c)); it has f_c(0) = 1 and the second moment L_c²m₂/m₀, so g(c) = 2(∫s²f_c)^{1/2}. For c' > c we have L_{c'} > L_c and c'/L_{c'} > c/L_c, because 2c·m₀(c) = 2(1−(1−c)⁵)/5 is increasing; so f_{c'} − f_c changes its sign on [0,∞) once, from − to +, and ∫s²f_{c'} > ∫s²f_c.
*Existence of c and the bound for H.* Let A = f(0). Since f ≤ A, 1 ≤ 2AH; since k(s) ≥ A^{1/4}(1−s/H), 1 ≥ 2AH/5. So there is c₁ ∈ [0,1] with 2AH m₀(c₁) = 1. Let f̃(s) = A(1−c₁|s|/H)⁴ on [−H,H], a probability density. k − f̃^{1/4} is concave on [0,H] and vanishes at 0, and ∫₀^H(f−f̃) = 0; so f − f̃ changes its sign at most once, from + to −, and q² ≤ ∫s²f̃ = H²m₂(c₁)/m₀(c₁), that is H ≥ q H(c₁). Then 2qA = q/(H m₀(c₁)) ≤ 1/(H(c₁)m₀(c₁)) = g(c₁). Moreover 2qA ≥ 3^{−1/2} = g(0), because q² is at least the second moment 1/(12A²) of the uniform density of height A. So 2qA = g(c) for some c ≤ c₁, and H ≥ q H(c₁) ≥ q H(c). ∎

**Lemma 2.** (a) (ρ⁷)₂ = 0, and |K|^{−1}∫_K⟨x,u⟩²dx = q² with q² = λ/7. (b) (3λ/7)^{1/2} ≤ h and (3λ/7)^{1/2} ≤ ρ ≤ (3λ)^{1/2}. (c) 1 ≤ λ ≤ λ_max < 2.2193, where λ_max^{−2} = 9/49 + (9−9/49)A/(A+B), A = (3/7)^{5/2} − (3/7)^{7/2}, B = 3^{7/2} − 3^{5/2}; N ≥ 1 and θ ≤ 1. (d) For every u there is c = c(u) ∈ [0,1] with

a(u) = θ·b(c), b(c) := (8·7^{1/2}/15)g(c), and h(u)/N^{1/5} ≥ (λ/7)^{1/2}H(c)N^{−1/5}.

*Proof.* (a) ∫_K⟨x,u⟩²dx = (5κ₅/7)𝔼_w[ρ(w)⁷⟨w,u⟩²]; as for n = 4 this gives (ρ⁷)₂ = 0, and the trace gives 5q²κ₅N = (5κ₅/7)𝔼ρ⁷. (b) Lemma 1(a) for the densities f_u(s) = |K∩{⟨x,u⟩ = s}|/|K| (Brunn–Minkowski theorem), H = h(u). (c) log 𝔼ρ^p is convex in p and vanishes at 0 and 4, so λ ≥ 1 and N ≥ 1. Let ζ = (ρ²/λ)². Then ζ ∈ [9/49,9], 𝔼ζ = λ^{−2} and 𝔼(ζ^{7/4} − ζ^{5/4}) = 0. The function ζ^{7/4} − ζ^{5/4} is convex for 21ζ^{1/2} ≥ 5, in particular on this interval, and has the values −A and B at its end points; so the chord gives 𝔼ζ ≥ λ_max^{−2}. By Hölder's inequality N³ ≤ (𝔼ρ⁴)²𝔼ρ⁷ = λN, so θ ≤ 1. (d) Lemma 1(b) for f_u: f_u(0) = A_K(u)/|K| = κ₄a(u)/(κ₅N) and κ₅/κ₄ = 16/15, so a(u) = (16/15)N f_u(0) = (16/15)N g(c)/(2q), and q = (λ/7)^{1/2}. ∎

**Lemma 3 (slab).** Let r₀ ≤ b < 1. Then 𝔼(1−ρ)₊² ≥ c₀(b) := (3/2)[2/3 + b − 2b² + b³/3 + 2b log b].

*Proof.* Let h(u₀) = r₀. K lies in {|⟨x,u₀⟩| ≤ r₀}, so ρ(w) ≤ r₀/|⟨w,u₀⟩| ≤ b/|⟨w,u₀⟩|, and (1−ρ)₊ ≥ (1−b/|t|)₊ with t = ⟨w,u₀⟩. The law of t has the density (3/4)(1−t²) on [−1,1], and (3/2)∫_b¹(1−b/t)²(1−t²)dt = c₀(b). ∎

## 4. The surface area

**Lemma 4.** Let r_a ≤ r₀ and W(x) = ∫₁^x t(r_a/(r_a+t))^{1/2}dt = r_a^{1/2}[(2/3)(r_a+t)^{3/2} − 2r_a(r_a+t)^{1/2}]_{t=1}^{t=x}. Then V ≥ 1 + 𝔼|∇W(ρ)|², and for all real k, k₀, with X = ρ⁷ − 1,

V ≥ 1 + 28 Var W(ρ) − 18 𝔼(W(ρ) − kX − k₀)².

*Proof.* V = 𝔼[ρ³(ρ²+|∇ρ|²)^{1/2}], so V − 1 = 𝔼[ρ³|∇ρ|²/((ρ²+|∇ρ|²)^{1/2}+ρ)]. If ν is the outer normal at ρ(w)w, then r₀ ≤ h(ν) = ρ⟨w,ν⟩ = ρ²/(ρ²+|∇ρ|²)^{1/2}; so (ρ²+|∇ρ|²)^{1/2} ≤ ρ²/r₀ and V − 1 ≥ 𝔼[ρ²|∇ρ|² r₀/(ρ+r₀)] ≥ 𝔼|∇W(ρ)|², because r/(ρ+r) increases with r. On S⁴ the even functions of degree k have the eigenvalues k(k+3) ≥ 28 for k ≥ 4, and 10 for k = 2: 𝔼|∇W|² ≥ 28 Var W − 18 𝔼W₂². By Lemma 2(a) W₂ = (W − kX − k₀)₂, and the projection onto degree 2 is a contraction. ∎

Let y = ρ⁴ − 1, so 𝔼y = 0, a₁ = W'(1) = (r_a/(1+r_a))^{1/2} and Q(x) = (a₁/4)(x⁴−1) − W(x). As a function of x⁴, W has the derivative (r_a/(r_a+x))^{1/2}/(4x²), which decreases; so W is a concave function of x⁴, Q ≥ 0, and 𝔼W = −𝔼Q ≤ 0. If numbers Q̄, P̄ satisfy 𝔼Q ≤ Q̄ and 𝔼Q ≥ −P̄, and [−Q̄,P̄] ⊂ [w₀−η,w₀+η], then |𝔼W − w₀| ≤ η and

**(4.1)** Var W = 𝔼(W−w₀)² − (𝔼W−w₀)² ≥ 𝔼(W−w₀)² − η².

## 5. The sections

**Lemma 5.** 𝔼(a−1)² ≤ (1/64)𝔼y² + (3/64)𝔼(y − dX − d₀)² for all real d, d₀.

*Proof.* a − 1 = 𝓡y, and 𝓡 acts on the degrees 2, 4, 6, … by −1/4, 1/8, −5/64, …, with decreasing moduli. So 𝔼(a−1)² ≤ (1/16)𝔼y₂² + (1/64)Σ_{k≥4}𝔼y_k² = (1/64)𝔼y² + (3/64)𝔼y₂², and y₂ = (y − dX − d₀)₂. ∎

**Lemma 6 (bound of Γ in a cell).** Let λ ∈ [λ₁,λ₂], N ∈ [N₁,N₂], θ₁ = N₁λ₂^{−1/2}, θ₂ = min(1,N₂λ₁^{−1/2}), and let φ(a) = δ + α(a−1) + γ(a−1)² satisfy

(i) Γ(θ₂b(c), (λ₁/7)^{1/2}H(c)N₂^{−1/5}) ≤ φ(θ₂b(c)) for 0 ≤ c ≤ 1, and (ii) Γ₀(a) ≤ φ(a) for θ₁b(0) ≤ a ≤ θ₂b(0).

Then Γ(a(u),h(u)/N^{1/5}) ≤ φ(a(u)) for every u; so 𝔼Γ(a,h/N^{1/5}) ≤ δ + γ𝔼(a−1)².

*Proof.* θ₁ ≤ θ ≤ θ₂ by Lemma 2(c), and a(u) = θb(c), c = c(u). If a(u) < θ₂b(0), then a(u) ≥ θb(0) ≥ θ₁b(0), and Γ ≤ Γ₀ together with (ii) gives the claim. Otherwise a(u) = θ₂b(c') with some c' ∈ [0,1] (a(u) ≤ θb(1) ≤ θ₂b(1)), and b(c') ≤ b(c) gives c' ≤ c. So h(u)/N^{1/5} ≥ (λ/7)^{1/2}H(c)N^{−1/5} ≥ (λ₁/7)^{1/2}H(c')N₂^{−1/5}; Γ(a,·) is nonincreasing, and (i) gives the claim. The last statement follows from 𝔼a = 1. ∎

## 6. The pointwise inequality for one cell

A *cell* is a set of values λ ∈ [λ₁,λ₂], N ∈ [N₁,N₂], r₀ ∈ [r_a,r_b] (or r₀ ≥ r_a, written r_b = ∞). By Lemma 2, ρ takes its values in I = [r_a,(3λ₂)^{1/2}]. Put

G₁ = x⁵ − N₂, G₂ = N₁ − x⁵, G₃ = x⁷ − λ₂x⁵, G₄ = λ₁x⁵ − x⁷, G₅ = c₀(r_b) − (1−x)₊² (G₅ = 0 if r_b = ∞).

Then 𝔼G_i(ρ) ≤ 0 for all i (Lemma 3 for G₅). In the following the letters β_i, β'_i, b_i denote numbers ≥ 0.

*Empty cells.* If αy(x) + Σb_iG_i(x) > 0 on I for some α ∈ ℝ, then no K belongs to the cell.

*Other cells.* Let N̂ > 0 (in the certificate N̂ is (N₁+N₂)/2, rounded to 9 digits). Concavity of N^{4/5} gives v ≤ N̂^{4/5} + (4/5)N̂^{−1/5}(𝔼ρ⁵ − N̂), and v ≤ v₂ := N₂^{4/5}. Suppose that there are numbers with the following properties.

* (Q) On I: Q̄ + α₁y(x) + Σβ_iG_i(x) − Q(x) > 0 and P̄ + α₂y(x) + Σβ'_iG_i(x) + Q(x) > 0; and [−Q̄,P̄] ⊂ [w₀−η,w₀+η].
* (Γ) φ(a) = δ + α(a−1) + γ(a−1)² with δ, γ ≥ 0 satisfies (i) and (ii) of Lemma 6.
* (F) On I, with real k, k₀, d, d₀, μ,

F(x) := 1 + 28(W−w₀)² − 28η² − 18(W−kX−k₀)² − N̂^{4/5} − (4/5)N̂^{−1/5}(x⁵−N̂) − v₂{δ + (γ/64)[y² + 3(y−dX−d₀)²]} − μy + Σb_iG_i > 0.

Then no K in the cell satisfies (2.1). Indeed (Q) gives 𝔼Q ≤ Q̄ and 𝔼Q ≥ −P̄, so by Lemma 4 and (4.1) V ≥ 1 + 𝔼[28(W−w₀)² − 18(W−kX−k₀)²] − 28η²; by Lemmas 5 and 6 v𝔼Γ ≤ v₂𝔼{…}; so (2.1) would give 0 ≥ V − v − v𝔼Γ ≥ 𝔼F(ρ) > 0.

## 7. The cell of the ball

Let 1 ≤ λ ≤ Λ := 1.004. *Step 1.* N < N* := 1.0016574, because N* − x⁵ + α₂y + β'₁G₃ + β'₂G₄ > 0 for all possible values x of ρ (Lemma 7 below). *Step 2.* The cell λ ∈ [1,Λ], N ∈ [1,N*], r₀ ≤ 0.72 is empty (Lemma 7). *Step 3.* Let r₀ ≥ r_a := 0.72. The estimate Γ ≤ C(a−1)² holds with C = 5.53788765: for a ≤ b(0) because j(a) ≤ j(1) = 3 ≤ C; for a = b(c) with x = 7^{−1/2}H(c)N*^{−1/5} as in Lemma 6(i) with θ₂ = 1, checked for 0 ≤ c ≤ 1. So 𝔼Γ ≤ (C/64)𝔼[y² + 3(y−dX)²]. Next, (𝔼W)² = (𝔼Q)² ≤ Q̄𝔼Q with Q̄ = 0.000653079063, and

v − 1 ≤ (4/5)𝔼(ρ⁵−1) = 𝔼[(4/5)(ρ⁵−1) − (ρ⁴−1)] = 𝔼[(ρ−1)²((4/5)ρ³+(3/5)ρ²+(2/5)ρ+1/5)].

Hence V − v − v𝔼Γ ≥ 𝔼[(ρ−1)²F₁(ρ)] with, for S = W/(x−1), q = Q/(x−1)², P = X/(x−1), Y = y/(x−1),

F₁ = 28S² − 28Q̄q − 18(S−kP)² − ((4/5)x³+(3/5)x²+(2/5)x+1/5) − (N*^{4/5}C/64)[Y² + 3(Y−dP)²].

F₁ ≥ 0.1 on [r_a,(3Λ)^{1/2}] with k = 0.0131117681, d = 0.176412322. So (2.1) gives 𝔼(ρ−1)² ≤ 0, that is ρ ≡ 1. (For the verification: S and q are increasing, since W'' > 0 and since Q'' = 3a₁x² − W'' is increasing, W'' = r_a^{1/2}(2r_a+x)/(2(r_a+x)^{3/2}) being decreasing. So on an interval S is enclosed by its values at the end points, and 0 ≤ q ≤ q(right end point).)

## 8. The certificate and the end of the proof of Theorem B₅

**Lemma 7 (computation).** The file `code_blind_A2/certificate5.json` contains

* 46 intervals of λ which cover [1, 2.2193], 2.2193 > λ_max, and for each of them numbers N₋ < N₊ and multipliers with x⁵ − N₋ + α₁y + β₁G₃ + β₂G₄ > 0 and N₊ − x⁵ + α₂y + β'₁G₃ + β'₂G₄ > 0 on [(3λ₁/7)^{1/2},(3λ₂)^{1/2}]; so N₋ < N < N₊ for all λ in the interval (N₋ = 1 for the first one);
* 464 cells which cover, for each of these intervals, the product [N₋,N₊] × [(3λ₁/7)^{1/2},∞) in the parameters N and r₀: the cell of the ball (Section 7), 5 empty cells and 458 cells with data as in Section 6.

All inequalities (Q), (Γ), (F), those for empty cells, those for the ball, the signs of the multipliers, the covering and 2.2193 > λ_max are proved by the program `verify5.cpp`.

*Remarks on the program.* `verify5.cpp` uses its own interval arithmetic: long double end points (64 bit mantissa, operations correctly rounded), and after every operation the lower end is decreased and the upper end increased by 2^{−62}|x| + 10^{−4900}, which is more than the rounding error. The logarithm in c₀ and the fifth roots are not taken from a library (series with remainder; bracketing by fifth powers). The decimal numbers of the certificate are read as intervals. An inequality g > 0 on an interval is proved by bisection with the mean value form g(m) + g'([u,v])([u,v]−m), where g' comes from automatic differentiation. Number of boxes: 577718; running time about 6 seconds; output `verify5_output.txt`: ALL VERIFIED. A second program with another method and another arithmetic confirms everything (Section 10).

*Size of the margins.* The certificate was found by floating-point linear and second order cone programming (`search5.py`, `make5.py`, 8 minutes). The difficult cells are those with small N for λ between 1.03 and 1.35; there the smallest value of F is between 5·10^{−5} and 3·10^{−4}, and always at least 0.004(N₁−1). For λ ≥ 1.52 two cells per interval of length 0.12 are enough. The table `certificate5_table.txt` lists the intervals of λ, the ranges of N, the number of cells, γ and min F.

*Proof of Theorem B₅.* If (2.1) holds for K, then (λ,N,r₀) lies in one of the cells by Lemma 2 and Lemma 7. By Section 6 this can only be the cell of the ball, and by Section 7 ρ ≡ 1. So V/v − 1 > 𝔼Γ(a,h/N^{1/5}) for every isotropic normalised K other than the unit ball. For the unit ball a = h = N = V = 1, Γ(1,1) = 0, and both sides are 0. ∎

## 9. Proof of Theorem A₅

Let K be as in Theorem A₅. By the invariance under linear maps (`blind_statements_A.md`, Proposition 1; part A, Section 1) every linear image TK satisfies the hypothesis with the constant C|det T|^{−4}. Let TK be isotropic and normalised (a dilation does not change isotropy). Proposition 2 (n = 5) gives V/v − 1 ≤ 𝔼Γ(a,h/N^{1/5}) for TK, Theorem B₅ gives the opposite inequality with equality only for the unit ball. So TK is the unit ball, and K is an ellipsoid. ∎

## 10. Further checks

1. *Second verification program* (`verify5.py`, output `verify5_py_output.txt`; 9 seconds). It shares no code with `verify5.cpp` and uses another method. In the variable s = (r_a+x)^{1/2} one has x = s² − r_a and W = r_a^{1/2}[(2/3)s³ − 2r_a s] − const, so that all functions of x in Sections 6 and 7 are polynomials in s of degree at most 28 (in the cell of the ball the factor (x−1)² is cancelled algebraically). Positivity of a polynomial P on [m−r,m+r] follows from c₀ > |c₁| + |c₂| + … for P(m+rt) = Σc_kt^k. The inequalities for the sections are proved with Taylor polynomials of degree 4 with remainder, in the variable t = 1 − c, where 5m₀ = 1+t+t²+t³+t⁴ and 105m₂ = 1+3t+6t²+10t³+15t⁴. The arithmetic is ball arithmetic with 160 bits (the library python-flint); the covering is checked with exact rational numbers. Result: ALL VERIFIED.
2. *Negative controls* (`negative_control5.py`, output `.txt`): eleven small wrong changes of the certificate (one multiplier, one constant, one cell deleted, end of the λ-range 2.2190 instead of 2.2193, …) are all rejected by both programs.
3. *Every step on concrete bodies* (`check_bodies5.py`, output `.txt`; floating point, evidence only): 33 polytopes in ℝ⁵ in isotropic position (cube, cross-polytope, root polytope, cones, cylinders, products, balls with spikes, random polytopes). All inequalities of Lemmas 2, 4, 5 hold up to the error of the quadrature (for cylinders there is equality in (3λ/7)^{1/2} ≤ r₀), and (ρ⁷)₂ = 0. For each of these bodies the cell containing (λ,N,r₀) was taken from the certificate, and 𝔼Q ≤ Q̄, 𝔼Q ≥ −P̄ and V − v − v𝔼Γ ≥ 𝔼F(ρ) > 0 were found to hold with the numbers and the function F of this cell, as the proof says. The smallest value of V/v − 1 − 𝔼Γ is 0.095.
4. *Attempt to refute Theorem B₅* (`refute_revolution5.py`, output `.txt`): maximization of 𝔼Γ/(V/v−1) over isotropic bodies of revolution with piecewise linear profile, 40 runs from random starts, and small perturbations of the ball of degree 4 and 6. In all these cases 𝔼Γ < 0. *Remark.* 𝔼Γ ≤ 0 is not true in general: for ρ = 1 + εf, f even without parts of degree 0 and 2, and α = 4𝓡f one finds 𝔼Γ = 3ε²(𝔼α² − 𝔼(f+α)₊²) + o(ε²), and this is positive if f describes a small dent; but then 𝔼Γ is less than 0.001·(V/v−1) in the examples which I computed. So the true margin in Theorem B₅ seems to be large, and the loss is in the reduction to the law of ρ.

## 11. Literature

Searched after the proofs had been written down (22 December 2026, 14:06 PT; two queries on Problem 8 and on newer global results). M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, *A solution to the fifth and the eighth Busemann–Petty problems in a small neighborhood of the Euclidean ball*, arXiv:2101.08384 (Adv. Math. 390 (2021)), prove the statement of Theorem A₅ for bodies close to the ball, for all n ≥ 3. I found no global result for n = 5 or for any other n ≥ 3; a paper of 2024 on related inequalities (Aequationes Math. 99, 1143–1152) says that only Problem 1 of the list of Busemann and Petty has been solved completely. No public copy of this repository appeared in the results.

## 12. What was used, disclosures

* Black boxes: the Blaschke–Santaló inequality for symmetric bodies, the isoperimetric inequality (both only for Proposition 2), the Brunn–Minkowski theorem, the spectrum of the Laplacian on S⁴, the Funk–Hecke formula. The Faber–Krahn inequality is not used.
* Read in the target folder: `blind_statements_A2.md` and the files of part A (my own report and programs, and `blind_statements_A.md`). Not opened: `blind_hints_A2.md`, `constructor_A2.md`, `code_A2/`, `audit_hostile_A2.md`, `code_audit_A2/`. The level is 1.
* The certificate depends on floating-point optimization only for its discovery. The complete search was run twice: apart from the last four cells (λ ≥ 1.999, another starting value for γ) both runs gave the same certificate.
* Files in `code_blind_A2/`: `search5.py`, `make5.py` (search), `certificate5.json` (the certificate), `to_text5.py`, `verify5.cpp`, `verify5_output.txt` (first verification), `verify5.py`, `verify5_py_output.txt` (second verification), `certificate5_table.txt` (overview), `negative_control5.py`, `check_bodies5.py`, `refute_revolution5.py` with their outputs.
