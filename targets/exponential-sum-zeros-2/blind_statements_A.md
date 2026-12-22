Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1): zeros of exponential sums in discs (N125)

Reconstruct complete proofs of the statements below, or refute them. Nothing is said here about the method. Do not open other files of this folder.

**Notation.** D = d/dz. For a monic polynomial Q of degree n ≥ 1 with complex coefficients let V_Q be the space of the entire functions p with Q(D)p = 0. If Q has the simple roots μ_1,…,μ_n, then V_Q consists of the sums Σ_k c_k e^{μ_k z}, c_k ∈ ℂ; in general V_Q is spanned by the functions z^i e^{μz}, μ a root of Q of multiplicity > i. Zeros are counted with multiplicity.

**Theorem 1.** There is an absolute constant C with the following property. Let n ≥ 1, let Q be a monic polynomial of degree n all of whose roots lie in one closed disc of radius Δ ≥ 0, and let p ∈ V_Q, p ≢ 0. Then every closed disc of radius r > 0 contains at most (n−1) + CΔr zeros of p.

**Corollary 2.** There is an absolute constant δ > 0 such that for all n, l ∈ ℕ no sum p(z) = Σ_{k=1}^n c_k e^{iλ_k z} ≢ 0 with λ_k ∈ ℂ, |λ_k| ≤ 1, has l+n−1 zeros in a disc of radius δl.

**Corollary 3.** There is an absolute constant γ > 0 with the following property. Let n ≥ 2 and p̃(z) = Σ_{k=1}^n c_k e^{λ̃_k z} ≢ 0 with λ̃_k ∈ ℂ, |λ̃_k| ≤ n−1. Let z ∈ ℂ, and let z_1, z_2, … be the zeros of p̃, enumerated so that |z−z_j| is nondecreasing. Then |z−z_j| ≥ γ (j−(n−1))/(n−1) for all j.

**Corollary 4.** Let C be as in Theorem 1. (a) Let U ⊂ ℂ be a set of diameter d and let the roots of Q lie in a set of diameter d′. Then every p ∈ V_Q∖{0} has at most (n−1) + Cdd′ zeros in U. (b) Let p, n, Δ be as in Theorem 1, z_0 ∈ ℂ and m(t) = (2π)^{−1}∫_0^{2π} log|p(z_0+te^{iθ})| dθ. Then m(t_2) − m(t_1) ≤ (n−1) log(t_2/t_1) + CΔ(t_2−t_1) for 0 < t_1 < t_2.

**What is known and may be quoted if needed (it is not needed).** Tijdeman (1971): at most 3(n−1)+4Δr zeros in a disc of radius r. Hayman (1973): at most n−1 zeros in a disc of radius 0.025/Δ. Khovanskii and Yakovenko (1996): at most (n−1)+C√n·Δr zeros.

The value of the constants does not matter. The essential point is the coefficient 1 in front of n−1 together with a constant C that does not depend on n.
