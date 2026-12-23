Curated by Paata Ivanisvili

# Blind reconstruction A3: Problem 8 of Busemann and Petty in ℝ⁶

Input: `blind_statements_A3.md` (md5 975f542dce901d0f6e6e12ff398e7fc3), opened 22 December 2026, 15:20 PT. Work on the statement of Theorem A₆ (which was in the task) began at 15:00 PT. **Level 1:** the hints were not opened; the certificate was verified completely at 15:34 PT. First version of this report: 15:34 PT; final version: 15:53 PT.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Proposition 3 (master inequality, all n ≥ 3) | **PROVED** (VALID as stated, for Borel functions M, P, γ) | Section 1 |
| Theorem A₆ (n = 6) | **PROVED** | Sections 2–9; Section 8 is a computation in rigorous arithmetic |

All proofs are complete. Theorem A₆ rests on a certificate of 105 cells with inequalities between explicit functions of one variable. They cover all λ and N, including the neighbourhood of the ball. All of them are certified by my own program in ball arithmetic, and again by a second program with another arithmetic and other methods. No correction of the statements is needed.

*Route.* It is **not** the route suggested by Proposition 3. I use a criterion with the test function 1/h (the L₂ form, known from `targets/busemann-petty-8-dim-n/constructor_A.md`, which I was allowed to read; proof in Section 2): for a solution in isotropic position

V₂/N^{2/3} − 1 ≤ 𝔼Γ(a,h/N^{1/6}), V₂ = 𝔼ρ⁴ + ¼𝔼|∇ρ²|²,

where the left side is exactly a Dirichlet energy. In isotropic position the opposite strict inequality is proved for every body that is not a ball. Everything is reduced to the law of ρ. Compared with n = 5 four things are combined: (1) the moment bounds of `constructor_A2.md`, Lemma 8, which use the mean of the central sections; (2) the part of degree 2 of ρ² and of ρ⁵ is estimated after the far values of ρ have been split off (for a function f ≥ 0 which lives on a small set, ‖f₂‖² ≤ 20(𝔼f)² is much better than ‖f₂‖² ≤ 𝔼f²); (3) a set where ρ is large makes h large in a whole neighbourhood of this set, and Lévy's isoperimetric inequality gives a lower bound for the measure of the neighbourhood; so Γ is very negative on a definite set; (4) a parabola in a as upper bound of Γ. For n = 6 all functions of ρ are polynomials on finitely many intervals. The computation has only 105 cells.

---

## 1. Proposition 3 (all n ≥ 3)

Let K be as in Proposition 3. Put C' = Cκ_{n−1}^{n+1}. As A_K = κ_{n−1}a and du = nκ_nσ, the measure S_K/(nκ_n) has the density C'a^{n+1} with respect to σ. We use the following facts.

(a) *Integration over the boundary.* For every bounded Borel function f on S^{n−1}, (1/(nκ_n))∫f dS_K = 𝔼[ρ^{n−1} sec α · f(ν)], where ν(w) is the outer normal at ρ(w)w; ρ is Lipschitz, the part of ∂K over dw has the area ρ^{n−1}sec α dw, and h(ν(w)) = ρ(w)cos α(w).

(b) *Volume.* n|K| = ∫h dS_K, so N = C'𝔼[h a^{n+1}], and with x = h/N^{1/n}: v = N^{1−1/n} = C'𝔼[x a^{n+1}].

(c) *C' ≤ v.* By the Blaschke–Santaló inequality 𝔼h^{−n} = |K°|/κ_n ≤ κ_n/|K| = 1/N, that is 𝔼x^{−n} ≤ 1. By Hölder's inequality 1 = 𝔼a ≤ (𝔼[x a^{n+1}])^{1/(n+1)}(𝔼x^{−1/n})^{n/(n+1)}, and 𝔼x^{−1/n} ≤ (𝔼x^{−n})^{1/n²} ≤ 1. So 𝔼[x a^{n+1}] ≥ 1 and v ≥ C'.

*Proof of Proposition 3.* By (a) with f = 1 and f = P(x), and 𝔼ρ^{n−1} = 1, the left side of the claim is

𝔼[ρ^{n−1}sec α] + 𝔼[ρ^{n−1}sec α·P(ρcos α/N^{1/n})] = C'𝔼[a^{n+1}(1+P(x))].

Let e = 𝔼M(a) − 𝔼γ(x). The mean of the hypothesis is 𝔼[a^{n+1}(1−x+P(x))] + (1−𝔼x^{−n})/n ≤ e; so by (c) 𝔼[a^{n+1}(1−x+P(x))] ≤ e. Multiply by C' and use (b): the left side of the claim is ≤ v + C'e. Finally e ≥ 0: V := 𝔼[ρ^{n−1}sec α] = S(K)/(nκ_n) = C'𝔼a^{n+1} ≥ v by the isoperimetric inequality, so 𝔼[a^{n+1}(1−x+P)] ≥ (V−v)/C' ≥ 0. As C' ≤ v, the left side is ≤ v + ve. ∎

*Remarks.* The hypothesis P ≥ 0 is used only for e ≥ 0. With P = 0 and M − γ replaced by Γ(a,x) this is Proposition 2 of part A2. Numerical check with ellipsoids: Section 10.

## 2. The criterion with 1/h

For a, x > 0 let Γ(a,x) = sup_{y≥x}[a^{n+1}(1/y − y) + (2/n)(1−y^{−n})], and

V₂ := 𝔼[ρ^{n−2}sec²α] = 𝔼ρ^{n−2} + 𝔼[ρ^{n−4}|∇ρ|²] (as sec²α = 1+|∇ρ|²/ρ²).

**Lemma 1.** (a) Let K be normalised and dS_K = C A_K^{n+1}du. Then V₂/N^{(n−2)/n} − 1 ≤ 𝔼Γ(a,h/N^{1/n}).
(b) Γ(a,·) is nonincreasing. Let y_*(a) be the solution of a^{n+1}(y^{n−1}+y^{n+1}) = 2. Then Γ(a,x) is the value of the bracket at y = max(x,y_*(a)); Γ₀(a) := sup_{x>0}Γ(a,x) is a convex function of b = a^{n+1}.
(c) (n = 6) If a ≥ a₁, a₁ ≤ 1, then Γ₀(a) ≤ ½G(y_*(a₁))(a⁷−1)² with G(y) = y⁴(1+y²)³/(2(5+7y²)).

*Proof.* (a) By (a) of Section 1 with f = 1/h: V₂ = C'𝔼[a^{n+1}/h] = C'N^{−1/n}𝔼[a^{n+1}/x]. Since 1/n + (n−2)/n = (n−1)/n and by (b) of Section 1, V₂/N^{(n−2)/n} = (C'/v)𝔼[a^{n+1}/x] and 1 = (C'/v)𝔼[a^{n+1}x]. So V₂/N^{(n−2)/n} − 1 = (C'/v)·E, E = 𝔼[a^{n+1}(1/x−x)]. By the definition of Γ, a^{n+1}(1/x−x) ≤ Γ(a,x) − (2/n)(1−x^{−n}), hence E ≤ 𝔼Γ(a,x) by 𝔼x^{−n} ≤ 1. By the Cauchy–Schwarz inequality for h dS_K and h^{−1}dS_K, V₂N ≥ V², and V ≥ N^{(n−1)/n}; so V₂ ≥ N^{(n−2)/n} and E ≥ 0. As 0 < C'/v ≤ 1, the left side is ≤ E ≤ 𝔼Γ. (b) The derivative of the bracket in y is y^{−n−1}[2 − a^{n+1}(y^{n−1}+y^{n+1})]. For fixed x the function is a supremum of affine functions of b. (c) Let g(b) = Γ₀(a). By the envelope theorem g'(b) = 1/y_*−y_*, and differentiation of b(y⁵+y⁷) = 2 gives g''(b) = G(y_*). G increases, because (log G)' = 4/y + 6y/(1+y²) − 14y/(5+7y²) > 0; y_* decreases in b; g(1) = g'(1) = 0 because y_*(1) = 1. Integrate twice. ∎

From now on n = 6. F := ρ², so V₂ = 𝔼F² + ¼𝔼|∇F|².

## 3. Isotropic position

Let K be isotropic, 𝔼ρ⁵ = 1, λ = 𝔼ρ⁸/𝔼ρ⁶, N = 𝔼ρ⁶, s = λ^{1/2}/N, q² = |K|^{−1}∫_K⟨x,u⟩²dx. For a function f on S⁵ let f_k be its part of degree k in spherical harmonics. For u ∈ S⁵ let f_u(τ) = |K∩{⟨x,u⟩ = τ}|/|K|, an even probability density on [−h(u),h(u)] with second moment q²; f_u^{1/5} is concave there by the Brunn–Minkowski theorem. φ_B := κ₅/(κ₆·8^{1/2}).

**Lemma 2.** (a) (ρ⁸)₂ = 0 and q² = λ/8. (b) (3λ/8)^{1/2} ≤ h and (3λ/8)^{1/2} ≤ ρ ≤ (7λ/2)^{1/2}. (c) 1 ≤ λ ≤ 8/3 and 1 ≤ N ≤ λ^{1/2}. (d) f_u(0)q = a(u)·s·φ_B, and 12^{−1/2} ≤ f_u(0)q ≤ 6/112^{1/2}.
(e) For t ∈ [0,1] let m₀ = (1+t+t²+t³+t⁴+t⁵)/6, m₂ = (1+3t+6t²+10t³+15t⁴+21t⁵)/168, b = m₂^{1/2}/(2m₀^{3/2}φ_B), H = (m₀/m₂)^{1/2}. b and H are decreasing functions of t. For every u there is t = t(u) ∈ [0,1] with a(u) = b(t)/s and h(u)/N^{1/6} ≥ (λ/8)^{1/2}H(t)N^{−1/6}.

*Proof.* (a) In polar coordinates q² = (6/(8N))𝔼_w[ρ(w)⁸⟨w,u⟩²] for all u. So ρ⁸ is orthogonal to the harmonics of degree 2, and the mean over u gives q² = λ/8. (b) f_u is nonincreasing on [0,h], so q² ≤ h²/3. Compare f_u with the cone g(τ) = (3/H₀)(1−|τ|/H₀)₊⁵, H₀² = 28q², which has the second moment q² (∫₀¹τ²(1−τ)⁵dτ = 1/168, ∫₀¹(1−τ)⁵dτ = 1/6): if h > H₀, then f_u^{1/5}−g^{1/5} is concave on [0,H₀] and ≥ 0 at H₀, and f_u ≥ 0 = g beyond; so f_u−g changes its sign at most once on [0,∞), from − to +, and ∫τ²(f_u−g) > 0, a contradiction. So ρ ≤ h ≤ (28λ/8)^{1/2}. Finally min ρ = min h. (c) log 𝔼ρ^p is convex in p and vanishes for p = 0, 5; so N ≥ 1 and λ ≥ 1. N³ ≤ (𝔼ρ⁵)²𝔼ρ⁸ = λN. By (b) (3λ/8)^{1/2} ≤ min ρ ≤ 1. (d) f_u(0) = κ₅a(u)/(κ₆N). If f(0) = A, then f ≤ A and q² is at least the second moment 1/(12A²) of the uniform density of height A. If f_u(0) > g(0) = 3/H₀ for the cone g of (b), then f_u^{1/5}−g^{1/5} is concave on [0,min(h,H₀)] and positive at 0, so f_u−g changes its sign at most once, from + to −, and the second moment of f_u would be smaller than q². (e) With c = 1−t we have m₀ = ∫₀¹(1−cτ)⁵dτ and m₂ = ∫₀¹τ²(1−cτ)⁵dτ. *Monotonicity:* let c' > c. On [0,1] the quotient of the densities proportional to (1−c'τ)⁵ and (1−cτ)⁵ decreases in τ, so the mean m₂/m₀ of τ² decreases in c, and H increases in c. Let f_c(τ) = (1−c|τ|/L_c)₊⁵ on [−L_c,L_c], L_c = 1/(2m₀); f_c is a probability density with f_c(0) = 1 and the second moment L_c²m₂/m₀ = (φ_Bb)². L_c increases in c, and c/L_c = 2cm₀ = (1−(1−c)⁶)/3 increases, so f_{c'}−f_c changes its sign on [0,∞) once, from − to +, and b increases in c. *Existence and the bound for h:* let A = f_u(0), h = h(u). As f_u ≤ A and f_u^{1/5}(τ) ≥ A^{1/5}(1−|τ|/h), we have 1 ≤ 2Ah and 1 ≥ 2Ah/6; so there is c₁ ∈ [0,1] with 2Ah·m₀(c₁) = 1, and f̃(τ) = A(1−c₁|τ|/h)⁵ is a probability density on [−h,h]. f_u^{1/5}−f̃^{1/5} is concave on [0,h] and vanishes at 0, so f_u−f̃ changes its sign at most once, from + to −, and q² ≤ h²m₂(c₁)/m₀(c₁), that is h ≥ qH(c₁). Hence Aq = q/(2h·m₀(c₁)) ≤ 1/(2H(c₁)m₀(c₁)) = φ_Bb(c₁). By (d) Aq ≥ 12^{−1/2}, the value of φ_Bb at c = 0. So Aq = φ_Bb(c) for some c ≤ c₁, that is a(u)s = b(c), and h ≥ qH(c₁) ≥ qH(c). ∎

**Lemma 3 (moments; `constructor_A2.md`, Lemma 8).** For β ∈ [0,1] let k_β = 1 on [0,β], k_β(x) = (1−x)/(1−β) on [β,1], J_p(β) = ∫₀¹x^pk_β⁵dx, Φ = (J₂/J₀)^{1/2}/(2J₀), e_p = 𝔼|⟨w,u⟩|^p, b_p = e_p·6·8^{p/2}/(6+p), C_p(β) = (J_p/J₀)(J₀/J₂)^{p/2}/b_p. If p > 2, l ≥ 0 and C_p ≤ A + lΦ/φ_B on [0,1], then 𝔼ρ^{6+p} ≤ (A+ls)λ^{p/2}𝔼ρ⁶. If 0 < p < 2, l ≥ 0 and C_p ≥ A − lΦ/φ_B on [0,1], then 𝔼ρ^{6+p} ≥ (A−ls)λ^{p/2}𝔼ρ⁶.

*Proof.* Let p > 2 and f = f_u. Φ is continuous, Φ(0) = 6/112^{1/2}, Φ(1) = 12^{−1/2}; by Lemma 2(d) there is β with Φ(β) = f(0)q. The function g(τ) = f(0)k_β(|τ|/H')⁵ with H' = q(J₀/J₂)^{1/2} has the mass 2f(0)H'J₀ = 1, the second moment q², and g(0) = f(0). Let f ≠ g. On [0,βH'] f ≤ f(0) = g. On [βH',H'] g^{1/5} is linear. If h ≥ H', then f^{1/5}−g^{1/5} is concave on [βH',H'], ≤ 0 at the left and ≥ 0 at the right end point, and f ≥ g = 0 beyond H': one change of sign, from − to +, which contradicts the equality of the masses and of the second moments. So h < H', and f−g is ≤ 0, ≥ 0, ≤ 0 on three consecutive intervals with the end points τ₁ ≤ τ₂ (concavity of f^{1/5}−g^{1/5} on [βH',h]; f = 0 beyond h). Let α+α'τ² agree with τ^p at τ₁, τ₂. As τ^p is a convex function of τ², (τ^p−α−α'τ²)(f−g) ≤ 0, so ∫|τ|^pf ≤ ∫|τ|^pg = q^pb_pC_p(β) ≤ q^pb_p(A+l·a(u)s). The mean of the left side over u is e_p|K|^{−1}∫_K|x|^pdx = e_p(6/(6+p))𝔼ρ^{6+p}/N. Take the mean and use 𝔼a = 1, q^p = (λ/8)^{p/2}. For p < 2 the function τ^p is concave in τ² and the inequalities are reversed. ∎

## 4. A lower bound for V₂

Let X = x⁸−1, y = x⁵−1, F = x² (functions of x = ρ). By Lemma 2(a) X₂ = 0, and 𝔼y = 0.

**Lemma 4.** Let f be a bounded function on S⁵. Then ‖f₂‖² ≤ 20(𝔼|f|)².

*Proof.* ‖f₂‖² = 𝔼_w𝔼_{w'}f(w)f(w')Z(⟨w,w'⟩), Z the reproducing kernel of the harmonics of degree 2, and |Z| ≤ Z(1) = 20, the dimension of this space. ∎

**Lemma 5.** Let x₁ > 0, X̂ = min(X,X(x₁)), X_f = X − X̂, 𝔼X_f(ρ) ≤ B_X, and |𝔼F(ρ) − w₀| ≤ η. For ε > 0 and real k, k₀

V₂ ≥ 𝔼[x⁴ + 8(F−w₀)² − 8η² − 5(1+ε)(F−kX̂−k₀)² − 100(1+1/ε)k²B_X·X_f] at x = ρ.

*Proof.* F(ρ) is even and Lipschitz, and k(k+4) = 12 for k = 2 and ≥ 32 for even k ≥ 4. So 𝔼|∇F|² ≥ 32 Var F − 20‖F₂‖², and V₂ ≥ 𝔼F² + 8 Var F − 5‖F₂‖². Var F = 𝔼(F−w₀)² − (𝔼F−w₀)² ≥ 𝔼(F−w₀)² − η². Since X₂ = 0, F₂ = (F−kX−k₀)₂ = (F−kX̂−k₀)₂ − k(X_f)₂, so ‖F₂‖² ≤ (1+ε)𝔼(F−kX̂−k₀)² + (1+1/ε)k²‖(X_f)₂‖², and ‖(X_f)₂‖² ≤ 20(𝔼X_f)² ≤ 20B_X𝔼X_f by Lemma 4. ∎

## 5. An upper bound for 𝔼Γ

**Lemma 6.** Let x₂ > 0, d, d₀ real, ε' > 0, Y = y − dX, Y_n(x) = Y(min(x,x₂)), Y_f = Y − Y_n, and 𝔼|Y_f(ρ)| ≤ B_Y. Then

𝔼(a−1)² ≤ 𝔼U(ρ), U = (9/1225)y² + (1/25−9/1225)[(1+ε')(Y_n−d₀)² + 20(1+1/ε')B_Y|Y_f|].

*Proof.* a − 1 = 𝓡y, 𝓡 = the mean over the great sphere orthogonal to u. By the Funk–Hecke formula 𝓡 multiplies the harmonics of degree 2, 4, 6, … by −1/5, 3/35, −1/21, …, with decreasing moduli. So 𝔼(a−1)² ≤ (3/35)²𝔼y² + ((1/5)²−(3/35)²)‖y₂‖², and y₂ = Y₂ = (Y_n−d₀)₂ + (Y_f)₂; use Lemma 4 for Y_f. ∎

Now let λ ∈ [λ₁,λ₂], N ∈ [N₁,N₂]. Put θ₁ = N₁λ₂^{−1/2}, θ₂ = min(1,N₂λ₁^{−1/2}), and for t ∈ [0,1] A(t) = θ₂b(t), Ĥ(t) = (λ₁/8)^{1/2}H(t)N₂^{−1/6}.

**Lemma 7.** Let 0 = z₀ < z₁ < … < z_m, 0 = g₀ ≤ g₁ ≤ … ≤ g_m, and φ(a) = δ + α(a−1) + γ(a−1)² with δ, γ ≥ 0 such that for i = 0,…,m

(5.1) Γ(A(t),max(Ĥ(t),z_i)) ≤ φ(A(t)) − g_i for 0 ≤ t ≤ 1, and Γ(a,z_i) ≤ φ(a) − g_i for θ₁b(1) ≤ a ≤ θ₂b(1) (for i = 0 with Γ₀(a) in place of Γ(a,z₀)).

Let g be the step function with g = g_i on [z_i,z_{i+1}), g = g_m on [z_m,∞). Then 𝔼Γ(a,h/N^{1/6}) ≤ δ + γ𝔼(a−1)² − 𝔼g(h/N^{1/6}).

*Proof.* By Lemma 2(c) 1/s ∈ [θ₁,θ₂]. Let x = h(u)/N^{1/6} ∈ [z_i,z_{i+1}). If a = a(u) < θ₂b(1), then a ≥ b(1)/s ≥ θ₁b(1), as b is smallest at t = 1, and Γ(a,x) ≤ Γ(a,z_i) ≤ φ(a) − g_i. Otherwise a = A(t') for some t' ∈ [0,1]; b(t') = a/θ₂ ≤ as = b(t), so t' ≥ t and x ≥ (λ/8)^{1/2}H(t)N^{−1/6} ≥ Ĥ(t'). So x ≥ max(Ĥ(t'),z_i), and Γ(a,x) ≤ φ(a) − g_i because Γ(a,·) is nonincreasing. Take the mean; 𝔼(a−1) = 0. ∎

**Lemma 8 (large values of ρ make h large on a neighbourhood).** Let c(r) be the measure of a cap of radius r in S⁵, c(r) = 1 for r ≥ π. Let x_j > 0 and σ{ρ > x_j} ≤ M_j ≤ 1, c(β_j) = M_j,

B_j := Σ_{i≥1, z_iN₂^{1/6} < x_j}(g_i−g_{i−1})·c(β_j + arccos(z_iN₂^{1/6}/x_j)).

If ω_j ≥ 0, Σω_j ≤ 1, then 𝔼g(h/N^{1/6}) ≥ Σ_jω_j(B_j/M_j)·σ{ρ > x_j}.

*Proof.* Let μ = σ(W), W = {ρ > x_j}, ζ = z_iN₂^{1/6} < x_j and ϑ = arccos(ζ/x_j). If the angle between u and some w ∈ W is less than ϑ, then h(u) ≥ ρ(w)⟨w,u⟩ > ζ, so h(u)/N^{1/6} ≥ z_i. By Lévy's isoperimetric inequality the ϑ-neighbourhood of W has at least the measure c(β+ϑ), where c(β) = μ (if μ > 0). The function μ ↦ c(β(μ)+ϑ) is concave, because its derivative (sin(β+ϑ)/sin β)⁴ = (cos ϑ + cot β sin ϑ)⁴ decreases in β for β+ϑ < π (and it is 0 afterwards); its limit at μ = 0 is ≥ 0, so c(β(μ)+ϑ) ≥ (μ/M_j)c(β_j+ϑ) for μ ≤ M_j. Hence 𝔼g(h/N^{1/6}) = Σ_i(g_i−g_{i−1})σ{h/N^{1/6} ≥ z_i} ≥ (μ/M_j)B_j for every j. Take the convex combination. ∎

## 6. The inequality for one cell

Let λ ∈ [λ₁,λ₂], N ∈ [N₁,N₂]. By Lemma 2, ρ has its values in I = [(3λ₁/8)^{1/2},(7λ₂/2)^{1/2}]. Put s̄ = λ₂^{1/2}/N₁ ≥ s. The following functions of x have 𝔼G_i(ρ) ≤ 0:

x⁸−λ₂x⁶, λ₁x⁶−x⁸, x⁶−N₂, N₁−x⁶, x^{6+p}−(A_p+l_ps̄)λ₂^{p/2}x⁶ (p = 3, 4, 6, 8, 12, 20), (A₁−l₁s̄)λ₁^{1/2}x⁶−x⁷,

where (A_p,l_p) satisfies the hypothesis of Lemma 3. *A certificate* for 𝔼f(ρ) ≤ m₀ is an inequality m₀ + m₁y + Σβ_iG_i − f > 0 on I with β_i ≥ 0.

*Empty cells.* If m₁y + Σβ_iG_i > 0 on I with β_i ≥ 0, then no K belongs to the cell.

*Cells of the second kind.* Suppose there are certificates for 𝔼F ≤ w₀+η, −𝔼F ≤ −w₀+η, 𝔼X_f ≤ B_X, 𝔼|Y_f| ≤ B_Y, σ{ρ > x_j} ≤ M_j, numbers φ, z_i, g_i with (5.1), and N̂ > 0, k, k₀, d, d₀, μ, ε, ε' > 0, β_i ≥ 0, ω_j ≥ 0, Σω_j ≤ 1 such that on I

(6.1) 𝓕(x) := x⁴ + 8(F−w₀)² − 8η² − 5(1+ε)(F−kX̂−k₀)² − 100(1+1/ε)k²B_XX_f − N̂^{2/3} − (2/3)N̂^{−1/3}(x⁶−N̂) − N₂^{2/3}(δ+γU(x)) + N₁^{2/3}Σ_jω_j(B_j/M_j)1_{x>x_j} − μy + Σβ_iG_i > 0.

*Then no K in the cell satisfies* V₂/N^{2/3} − 1 ≤ 𝔼Γ(a,h/N^{1/6}). Indeed N^{2/3} ≤ N̂^{2/3}+(2/3)N̂^{−1/3}(𝔼ρ⁶−N̂) by concavity, and by Lemmas 6, 7, 8 N^{2/3}𝔼Γ ≤ N₂^{2/3}(δ+γ𝔼U) − N₁^{2/3}Σω_j(B_j/M_j)σ{ρ>x_j}. With Lemma 5, V₂ − N^{2/3} − N^{2/3}𝔼Γ ≥ 𝔼𝓕(ρ) > 0.

## 7. Cells of the first kind (near the ball)

Let λ ∈ [λ₁,λ₂], N ∈ [N₁,N₂] as before. Let B₁ ≤ 𝔼F(ρ) by a certificate, B₁ ≤ 1. Take φ(a) = C(a−1)², x₁, x₂, x_j > 1, k₀ = 1, d₀ = 0, μ = 16(1−B₁)/5 and

(7.1) 𝓕(x) := x⁴ + 8[x⁴−(1+B₁)x²+B₁] − 5(1+ε)(F−kX̂−1)² − 100(1+1/ε)k²B_XX_f − 1 − (2/3)(x⁶−1) − N₂^{2/3}CU(x) + N₁^{2/3}Σω_j(B_j/M_j)1_{x>x_j} − μy.

𝓕 and 𝓕' vanish at x = 1. *If 𝓕(x) ≥ t₀(x−1)² on I with t₀ > 0, then a body K in the cell with V₂/N^{2/3} − 1 ≤ 𝔼Γ is the unit ball.* Indeed 𝔼ρ² ≤ (𝔼ρ⁵)^{2/5} = 1, so (𝔼F−B₁)(1−𝔼F) ≥ 0, that is (𝔼F)² ≤ (1+B₁)𝔼F − B₁, and Var F ≥ 𝔼[F²−(1+B₁)F+B₁]; N^{2/3} ≤ 1+(2/3)(𝔼ρ⁶−1). As in Section 6, 0 ≥ V₂−N^{2/3}−N^{2/3}𝔼Γ ≥ 𝔼𝓕(ρ) ≥ t₀𝔼(ρ−1)², so ρ ≡ 1.

*The condition (5.1) for i = 0 near a = 1.* Both sides vanish at a = 1. For 0.97 ≤ a ≤ 1.03 Lemma 1(c) gives Γ₀(a) ≤ ½G(y_*(0.97))(Σ_{j=0}^6 1.03^j)²(a−1)², and C is larger than this constant.

## 8. The computation

**Lemma 9 (computation).** The file `code_blind_A3/certificate6.json` contains

* 44 intervals [λ₁,λ₂] which cover [1,8/3], and for each of them certificates N₋ < 𝔼ρ⁶ < N₊ (with N₁ = 1, N₂ = λ₂^{1/2} in the functions G_i, by Lemma 2(c));
* 105 cells which cover, for each of these intervals, all N ∈ [max(1,N₋),N₊]: 2 cells of the first kind (they cover 1 ≤ λ ≤ 1.03), 102 cells of the second kind and 1 empty cell;
* 85 pairs (A_p,l_p), p = 1, 3, 4, 6, 8, 12, 20.

All inequalities in Lemma 3 (for these pairs), (5.1), (6.1), (7.1) with t₀ = ½, all certificates, the signs of the parameters, Σω_j ≤ 1, the inclusion of the two bounds for 𝔼F in [w₀−η,w₀+η], the size of C near a = 1 (Section 7), and the two covering statements are proved by the program `verify6.py`.

*How it is proved.* On the intervals between the break points x₁, x₂, x_j all functions of x are polynomials with coefficients that are balls (|Y_f| is replaced by Y_f and by −Y_f). P > 0 on [m−r,m+r] follows from c₀ > |c₁|+|c₂|+… for P(m+rt) = Σc_kt^k; otherwise the interval is halved. For the cells of the first kind the double zero at x = 1 is divided out: P(1+u) = Σc_ku^k with c₀ = c₁ = 0 by Section 7. In (5.1) Γ(a,x) is the value at y = x if a⁷(x⁵+x⁷) ≥ 2 on the whole interval, and otherwise it is replaced by Γ₀(a), which is at most its chord in the variable a⁷ (Lemma 1(b)); functions of t are treated with Taylor polynomials of degree 3 and an interval bound of the remainder. β_j is bounded from below by bisection. The arithmetic is ball arithmetic with 200 bits (python-flint); the parameters are read as exact decimal numbers. Number of boxes: 74236 + 250761; time about 40 seconds on one core. Output `verify6_output.txt`: ALL VERIFIED.

*How it was found.* `search6.py`, `ball6.py`, `make6.py`: for fixed γ, x₁, x₂, d, ε, ε' the inequality (6.1) with maximal minimum is a second order cone program in k, k₀, d₀, μ, β_i, ω_j; a few steps of a coordinate search improve the other parameters. The whole search takes about 3 minutes. The search accepts a cell when the minimum of 𝓕 is at least 5·10^{−4}; the smallest minimum in the certificate is 1.2e-03. The range in which the parameters must be chosen with care is 1.03 ≤ λ ≤ 1.13. The table `certificate6_table.txt` lists the intervals.

*Names in the file:* l1, l2, N1, N2 = λ₁, λ₂, N₁, N₂; ki = numbers of the pairs (A_p,l_p) in the table K; Nh = N̂; g = [δ,α,γ]; z, gl = z_i, g_i; x1, ep = x₁, ε; x2, dd, ey = x₂, d, ε'; F = [k,k₀,d₀,μ]; b = β_i; lev, om = x_j, ω_j; w0, hh = w₀, η; cu, cd, cX, cY, cM = the certificates [m₀,m₁,β₁,…,β₁₁] for 𝔼F, −𝔼F, 𝔼X_f, 𝔼|Y_f|, σ{ρ > x_j}; for the first kind C, k, t0 and B₁ = −cd[0]; lo, hi = the certificates for N₋, N₊.

## 9. End of the proof of Theorem A₆

**Theorem B₆.** Let K ⊂ ℝ⁶ be isotropic and normalised, not the unit ball. Then V₂/N^{2/3} − 1 > 𝔼Γ(a,h/N^{1/6}).

*Proof.* By Lemma 2(c) λ ∈ [1,8/3], and N ∈ [max(1,N₋),N₊] for the interval which contains λ. So (λ,N) lies in one of the cells of Lemma 9, and the claim follows from Section 6 or Section 7. ∎

*Proof of Theorem A₆.* Let K be as in Theorem A₆. By `blind_statements_A.md`, Proposition 1 (proved in my part A report, Section 1), every linear image TK satisfies the hypothesis with the constant C|det T|^{−5}; the same is true for dilates. Let TK be isotropic and normalised (a dilation does not change isotropy). By Lemma 1(a) TK satisfies V₂/N^{2/3} − 1 ≤ 𝔼Γ(a,h/N^{1/6}); by Theorem B₆ it is the unit ball. So K is an ellipsoid. ∎

## 10. Further checks

1. *Second verification program* (`verify6.cpp`, output `verify6_cpp_output.txt`, about 10 seconds). It shares no code with `verify6.py` and uses other methods: own interval arithmetic (long double end points, every result moved outward by 2^{−62}|x| + 10^{−4900}), mean value forms with automatic differentiation and bisection; Γ₀ by the mean value form in a with an enclosure of y_*; near x = 1 a lower bound for the second derivative of 𝓕; π, sine, cosine, arccosine and roots from series or bracketing. It proves all inequalities of Lemma 9 and both covering statements again: ALL VERIFIED. Both programs implement the same formulas of this report; they do not check the derivation of these formulas.
2. *Negative controls* (`negative_control6.py`, output `.txt`): eighteen wrong changes of the certificate (a multiplier, δ, γ, g, Σω_j > 1, one of the a-priori bounds or η a few per cent smaller, a deleted cell, a shortened interval, a moment constant, …) are rejected by both programs; the unchanged certificate is accepted.
3. *Proposition 3 and Lemma 1(a) on ellipsoids* (`ellipsoids6.py`, output `.txt`; floating point): ellipsoids of revolution with the ratios of axes 0.3 to 3 in ℝ³, ℝ⁴, ℝ⁵, ℝ⁶, ℝ⁸, not in isotropic position, with 60 random pairs P, γ for each and the smallest admissible M. Both inequalities hold; for the ball there is equality.
4. *Every step on concrete bodies* (`check_bodies6.py`, output `.txt`; floating point, evidence only): 30 polytopes in ℝ⁶ in isotropic position (cube, cross-polytope, root polytope, cones, cylinder, balls with spikes, random polytopes). For each of them the cell with (λ,N) was taken from the certificate and Lemmas 2(b), 2(e), 3, 5, 6, 7, 8, the a-priori bounds and V₂ − N^{2/3} − N^{2/3}𝔼Γ ≥ 𝔼𝓕(ρ) > 0 were tested; all of them hold up to the error of the quadrature (for the cube and the cylinder there is equality in (3λ/8)^{1/2} ≤ ρ). The smallest value of V₂/N^{2/3} − 1 − 𝔼Γ is 0.43.
5. *Attempt to refute Theorem B₆* (`refute_revolution6.py`, output `.txt`): maximization of 𝔼Γ/(V₂/N^{2/3}−1) over isotropic bodies of revolution with piecewise linear profile, 40 runs from random starts, and small perturbations of the ball. In all these cases 𝔼Γ < 0; the largest quotients are −0.03 in the 40 runs and −0.005 for small dents of the ball (the theorem says < 1). So the true margin seems to be large; the loss is in the reduction to the law of ρ.
6. *Dimension 7 (nothing is claimed).* A floating-point look at n = 7 with the same functions gives a positive slack for λ = 1.8 and for N well above its minimum, and a negative slack between −0.005 and −0.07 for 1.05 ≤ λ ≤ 1.4 and N near its minimum. So the method does not close for n = 7 in this form.

## 11. Literature

Searched after the proofs had been written down (22 December 2026, 15:38 PT, one query on global results for Problem 8; two queries at 14:06 PT for n = 5). M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, *A solution to the fifth and the eighth Busemann–Petty problems in a small neighborhood of the Euclidean ball*, arXiv:2101.08384 (Adv. Math. 390 (2021)), prove the statement of Theorem A₆ for bodies close to the ball, for all n ≥ 3. I found no global result for n = 6 or for any other n ≥ 3. No public copy of this repository appeared in the results.

## 12. What was used, disclosures

* Black boxes: the Blaschke–Santaló inequality for symmetric bodies, the isoperimetric inequality, the Brunn–Minkowski theorem, Lévy's isoperimetric inequality on the sphere, the spectrum of the Laplacian on S⁵, the Funk–Hecke formula. The Faber–Krahn inequality is not used.
* *Taken from files which I was allowed to read* (opened at 15:00 PT): the criterion with 1/h (Section 2) from `targets/busemann-petty-8-dim-n/constructor_A.md`; Lemma 3 from `constructor_A2.md`, Lemma 8; the splitting of far values in the part of degree 2 (Lemma 4) from `constructor_A2.md`, Section 6(a); the observation behind Lemma 8, that large values of ρ make h large in a neighbourhood, is mentioned in `constructor_A2.md`, Section 8. All of them are proved here again. Lemma 2(e) and the parabola in Lemma 7 are from my part A2.
* *Not opened:* `blind_hints_A3.md`, `constructor_A3.md`, `code_A3/`, `SKETCH*.md`, audit files on A3, `/tmp/coord` files. The level is 1.
* *Disclosure:* `MAIN_READY_A3.txt` was read completely at 15:20 PT, because the first message of the task named it as the place of the md5 values; the instruction to use only the names in it came later. Besides names and md5 values it says that the constructor uses a master inequality with free functions M, P, γ, 55 intervals and 313 cells for 1.003 ≤ λ ≤ 8/3 and a separate region 1 ≤ λ ≤ 1.003. It contains no formula. At that time my route, the lemmas and the search program were fixed, and the search was already running; nothing was taken from this file.
* The certificate depends on floating-point optimization only for its discovery. The complete search was run twice. The two runs gave the same 103 cells of the second kind and empty cells; the two cells of the first kind and the first interval differ slightly, because the program had been refined in between. The file contains the result of the second run, and all verifications and controls named here were made with it (the tests of item 4 use only cells which are the same in both runs).
* Files in `code_blind_A3/`: `search6.py`, `ball6.py`, `make6.py`, `merge6.py` (search), `certificate6.json` (the certificate), `certificate6_table.txt` (overview), `verify6.py`, `verify6_output.txt` (first verification), `to_text6.py`, `verify6.cpp`, `verify6_cpp_output.txt` (second verification), `negative_control6.py`, `ellipsoids6.py`, `check_bodies6.py`, `refute_revolution6.py` with their outputs.
