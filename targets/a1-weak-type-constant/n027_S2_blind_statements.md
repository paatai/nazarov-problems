Curated by Paata Ivanisvili

# N027: statements for a blind check (constructor A, 30 December 2026, version 2: every d ≥ 1)

**Setting.** Q > 1, κ = 1−1/Q, d ≥ 1, ϖ = 2^{−d}. For dyadic step functions φ on a cube in ℝ^d, ψ = y+Σε_JΔ_Jφ, |ε_J| ≤ 1 (means x, y), and dyadic A₁ weights ω (⟨ω⟩_J ≤ Q·min_Jω for all J, mean w, minimum m) let V(x,y,w,m) = sup{E[ω1_{ψ≥0}]−E[|φ|ω]} = m·U(a,b,w/m), a = −(y+x), b = x−y, |x| = |a−b|/2. g(a,b) = U(a,b,Q), E(a,b) = Q−|a−b|/2. *Admissible:* a segment with da·db ≤ 0. Known: g is symmetric, continuous, concave on admissible segments, g = E if min(a,b) ≤ 0, g(b,b) ≥ 0 for b > 0; C(Q) = inf{c > 0: g(c,c) = 0}, 2Q < C(Q) < ∞.
For a function f, concave on admissible segments, with f = E for min(a,b) ≤ 0 let X_p[f], 0 ≤ p ≤ 1, be the least function that is concave on admissible segments, ≥ f, equal to E for min(a,b) ≤ 0, and ≥ p(Q−1) at (b,b), b > 0. Known: g is the least function f that is concave on admissible segments, equal to E for min(a,b) ≤ 0, ≥ 0 at (b,b), b > 0, with f(z) ≥ ϖy+(1−ϖ)X_{y/Q}[f](z₋), y = f(z₊), whenever z = ϖz₊+(1−ϖ)z₋, z₊−z₋ is admissible and y ≥ 0. (For d = 1 one may take ε_J = ±1; then "admissible" means horizontal or vertical.)

**Definition.** g₀: the least function that is concave on admissible segments, equal to E for min(a,b) ≤ 0, ≥ 0 at (b,b), b > 0. For n ≥ 1 g_n: the least f with these three properties, f ≥ g_{n−1}, and f(z) ≥ ϖy+(1−ϖ)X_{y/Q}[f](z₋) with y = g_{n−1}(z₊) for all z, z_± as above with y ≥ 0. C_n = inf{c > 0: g_n(c,c) = 0}, C_{−1} = 0.

**Statement 1.** C₀ = 2Q, C_n → C(Q), and C_{n+1}−C_n > (κ²/486)(C_n−C_{n−1}) for all n ≥ 0. So C_n < C(Q) for every n, and C(Q)−C_n > 2Q(κ²/486)^{n+1}.

**Statement 2.** For every n ≥ 0 there is k_n > 0 with g_n(a,C_n) = 0 for C_{n−1} < a < C_n and k_n(C_n−b)(b−a) ≤ g_n(a,b) ≤ k_n(C_n−a)(C_n−b) for C_{n−1} < a ≤ b ≤ C_n.

**Statement 3.** For every Q > 1 there are 1 < γ₁ ≤ γ₂ < 2 and c₁,c₂ > 0 with c₁(C(Q)−c)^{γ₂} ≤ g(c,c) ≤ c₂(C(Q)−c)^{γ₁} for 0 ≤ c ≤ C(Q).

**Statement 4.** Let d = 1. Let φ be concave and nonincreasing on [0,C], C = C(Q), φ(0) = √Q, φ(C) = 0, ∫₀^Cφ′² = ½, σ(a) = ∫_a^Cφ′², with g(a,b) ≤ φ(a)²−(b−a)σ(a) for 0 ≤ a ≤ b ≤ C, and equality for some b ∈ [a,C] whenever φ is not affine near a ∈ (0,C). (There is exactly one such φ.) Then |φ′(a)| → ∞ as a → C, and with ψ(u) = −g(C−u,C): ψ(u) = uσ(C−u)−φ(C−u)² and φ(C−u) = u[√Q/C+∫_u^C s^{−1}√((ψ(s)/s)′)ds] for 0 < u ≤ C.
