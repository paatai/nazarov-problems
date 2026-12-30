Curated by Paata Ivanisvili

# Blind statements, constructor F (N027, d = 1, multipliers ±1). No proofs, no hints.

Definitions as on the sheet N027: z = (a,b), x = (b−a)/2, y = −(a+b)/2, U(z,s) for 1 ≤ s ≤ Q, g = U(·,Q), C(Q) = min{c > 0 : g(c,c) = 0}. X_p(z) = max_{1≤s≤Q}[U(z,s)+p(Q−s)]. The paper's Proposition "A recursion for the dyadic function" may be used.
For a,b > 0 let S(z) = sup{½g(z₊)+½X_p(z₋)} over all z₊, z₋ on a horizontal or vertical line with z = ½(z₊+z₋), g(z₊) > 0, p = g(z₊)/Q.

Let 0 = t₀ < t₁ < … < t_n = c and 0 < q₁ < … < q_n; let φ be continuous on [0,c], φ' = −q_i on (t_{i−1},t_i), φ(c) = 0, φ(0)² = Q, ∫₀^c φ'² = ½. Put φ_i = φ(t_i), σ(a) = ∫_a^c φ'², σ_i = σ(t_i), c_i = t_i+φ_i/q_i (1 ≤ i ≤ n), c₀ = ∞.

**Claim 0.** c₁ > c₂ > … > c_n = c, and c = 2Q+2c²Var(φ'), where Var is taken for the uniform distribution on [0,c].

Define F on ℝ² by F(b,a) = F(a,b); F = Q−|x| if min(a,b) ≤ 0; and for 0 ≤ a ≤ b:
F = φ(a)²−(b−a)σ(a) if t_{i−1} ≤ a ≤ t_i, b ≤ c_i; F = −(σ_i−φ_i²/(b−t_i))(b−a) if c_{i+1} ≤ b ≤ c_i, a ≥ t_i, 0 ≤ i ≤ n−1.

**Claim 1.** F is well defined, continuous, concave in a and concave in b on ℝ²; F(b,b) = φ(b)² for 0 ≤ b ≤ c, F(b,b) = 0 for b ≥ c.

**Claim 2.** If F ≥ S at all points with a,b > 0, then g ≤ F on ℝ², and C(Q) ≤ c.

**Claim 3.** If for every i = 1,…,n−1 there is β_i ∈ [0,c_{i+1}] with g(t_i,β_i) ≥ φ_i²−(β_i−t_i)σ_i, then C(Q) ≥ c.

**Claim 4.** g(a,b) ≤ −½(1−C(Q)/b)(b−a) for 0 ≤ a ≤ b, b ≥ C(Q).
