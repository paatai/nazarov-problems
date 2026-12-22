Curated by Paata Ivanisvili

# Blind statements A — target `neighbour-tail-lower` (problem N066)

Level 1: hypotheses and claims only. Prove or refute each claim from this file alone.

## Setting
f(z) = Σ_{k≥0} ξ_k z^k/√(k!), ξ_k independent standard complex Gaussian (density π^{−1}e^{−|u|²} on ℂ); U = U_f = log|f| − ½|z|². *Gradient curves* are the maximal non-constant solutions of dZ/dτ = −∇U(Z) in ℂ minus the zeros of f. For a zero a, the basin B(a) consists of a and of all points whose gradient curve ends at a. Two basins are *neighbours* if they have a common gradient curve on their boundaries. N_z is the number of basins that are neighbours of the basin that contains z; its law does not depend on z. For a saddle s of U the two *descending separatrices* are the two gradient curves that start at s.

## Claims

**Theorem 1.** For every ε > 0 there is N_ε such that P{N_z ≥ N} ≥ exp(−N^{7/5+ε}) for all N ≥ N_ε and all z ∈ ℂ.

(Known before: exp(−½N² log N − 4N²) ≤ P{N_z ≥ N} ≤ C e^{−cN}.) So the exponent of N in −log P{N_z ≥ N} lies in [1, 7/5].

**Theorem 2 (deterministic).** For every ε > 0 there is n_ε such that for every integer n ≥ n_ε, with N = 2^n − 1, there are an entire function F, finitely many compact sets S_1,…,S_r and numbers ε_1,…,ε_r ∈ (0,1) with the following properties.
(i) (1/π)∫_ℂ|F(z)|²e^{−|z|²}dA(z) ≤ N^{7/5+ε}.
(ii) Each S_j can be covered by q_j discs of radius ϱ_j ≥ 1 with ϱ_j² ≥ log(1/ε_j), and Σ_j q_jϱ_j⁴ ≤ N^{7/5+ε}.
(iii) If f is an entire function with |f(z)−F(z)|e^{−|z|²/2} ≤ ε_j for all z ∈ S_j and all j ≤ r, then f has a zero a whose basin contains the point 0, and U_f has N different saddles s_1,…,s_N such that one descending separatrix of s_k ends at a and the other one at a zero b_k, and b_1,…,b_N are pairwise different and different from a.

**Proposition 3 (vertex model).** Let 0.9 ≤ r ≤ 1, λ ∈ ℝ and M(ω) = e^ω(1+2e^{3ω}cos(rω+iλ)), V = log|M|. For λ = 0: on the real axis V has, to the left of its first singularity x_b, exactly one critical point x_s; arctan(4/r) < r·x_s < π/2 < r·x_b < π; x_s is a nondegenerate saddle, V_yy(x_s) ∈ [7,17], V_x > 0 on (−∞,x_s), V_x < 0 on (x_s,x_b), M has a simple zero at x_b; and the solution of ω' = ∇V(ω) that leaves x_s into the upper half-plane stays in {Re ω > x_s, Im ω > 0}, and Im ω increases to +∞ along it. For small |λ| the saddle continues to s(λ), its descending separatrix that goes to Re ω → −∞ has a limit height y(λ) = lim Im ω, and y(0) = 0, y'(0) = −(1+8E)/(r(1+2E)) with E = e^{3x_s}cos(r x_s) > 0; so −4/r ≤ y'(0) ≤ −1/r.

## Facts that may be used without proof
1. ([NSV] = F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, Geom. Funct. Anal. 17 (2007), 887–935, and the project's verified paper on neighbouring basins.) Almost surely all zeros are simple, all critical points of U are nondegenerate and do not accumulate, and the basins cover ℂ up to a null set; two different basins B(a), B(b) are neighbours if and only if there is a saddle one of whose descending separatrices ends at a and the other one at b.
2. Translation: for w ∈ ℂ, f(z+w)e^{−zw̄−|w|²/2} has the law of f, and its U-function is U_f(z+w).
3. Shift inequality: if F = Σa_kz^k/√k! with Σ|a_k|² < ∞ and ℬ = −ℬ is a Borel set of entire functions, then P{f ∈ F+ℬ} ≥ e^{−Σ|a_k|²}P{f ∈ ℬ}.
4. Šidák's inequality: for a centred real Gaussian vector (X_i) and c_i > 0, P{|X_i| ≤ c_i for all i} ≥ Π_iP{|X_i| ≤ c_i}.
5. The theorem of Poincaré–Miranda: if g_1,…,g_m are continuous on [−1,1]^m and g_i > 0 on the face x_i = 1, g_i < 0 on the face x_i = −1, then they have a common zero.
6. Any standard theorem of analysis, geometry or probability, with a precise citation.

## Not claimed
No improvement of the upper bound; no statement that 7/5 is the correct exponent (this is only suggested by a heuristic computation); no rate for ε → 0.

## Question on the sheet (for the match)
Nazarov–Sodin–Volberg (2007), Question 12.4: "Find the order of decay of P{N_z > N} as N → ∞." The sheet: "Determine the order of decay of P{N_z > N}; … Even the power of N in the exponent is not known." Say how far Theorem 1 answers this.
