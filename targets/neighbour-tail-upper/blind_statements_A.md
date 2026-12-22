Curated by Paata Ivanisvili

# Blind statements, target `neighbour-tail-upper` (problem N066, upper bound for the probability)

Definitions, hypotheses and conclusions only.

**Setting.** Let ξ_0, ξ_1, … be independent standard complex Gaussian variables (density π^{−1}e^{−|u|²} on ℂ), f(z) = Σ_{k≥0}ξ_kz^k/√k!, 𝒵_f its zero set, U = log|f| − ½|z|², X = −∇U. A gradient curve is a maximal trajectory of dZ/dt = X(Z) in ℂ∖𝒵_f. For a zero e let B(e) be the set consisting of e and of all points whose gradient curve ends at e; for w ∈ B(e)∖{e} let T(w) be the time in which the curve goes from w to e. A descending (ascending) separatrix of a saddle s of U is a gradient curve that starts (ends) at s. Two basins are neighbours if they share a boundary gradient curve; a_z is the zero with z ∈ B(a_z), and N_z is the number of neighbours of B(a_z). |E| is the area of E, P* the outer probability, D(w,r) a disc.

A saddle s is *T-thin* if one of its descending separatrices ends at a zero e with |B(e)∩D(s,1)| ≤ πe^{−2T}.

*Known facts that may be used:* the results of Nazarov–Sodin–Volberg, Geom. Funct. Anal. 17 (2007) (numbers of arXiv:math/0510654v3), Theorems 1.2, 1.4, 4.3, Lemmas 4.1, 4.2, 7.2; stationarity of U. Almost surely: all zeros are simple; critical points are nondegenerate and do not accumulate; gradient curves are bounded; no gradient curve joins two saddles; basins are open and bounded and have area π; every descending separatrix ends at a zero; a point that is neither a zero nor critical and lies in no basin lies on an ascending separatrix of a saddle s, and near this point the two sides of the separatrix lie in the two basins at the ends of the descending separatrices of s; two different basins B(a), B(b) are neighbours if and only if some saddle has one descending separatrix ending at a and the other one at b.

**Statement 1.** There are absolute constants C_0 ≥ 1, c_0 ∈ (0,1) such that for all z ∈ ℂ, N ≥ C_0 and 1 ≤ Y ≤ c_0N, with T = c_0N^{2/3}Y^{−2/3}, the following holds outside an event of outer probability at most C_0e^{−NY}. If N_z ≥ N and s_1,…,s_N are saddles such that s_k has one descending separatrix ending at a_z and one ending at b_k, where b_1,…,b_N are different from each other and from a_z, then at least 3N/4 of the s_k are T-thin.

**Statement 2.** Let 𝒯(m,T) be the event that at least m saddles are T-thin and have one descending separatrix that ends at a_0 and one that ends at another zero. Suppose that γ ∈ (0,1], c_1, C_1 > 0 and P*(𝒯(m,T)) ≤ C_1exp(−c_1mT^γ) for all m ≥ C_1, C_1 ≤ T ≤ m. Then there are C, c > 0 with P{N_z ≥ N} ≤ C exp(−cN^p) for all N ≥ 1, p = 1+2γ/(3+2γ).

**Statement 3 (deterministic).** Let f have the almost sure properties listed above, and let a be a zero. The flux of an arc J of a level curve of U is ∫_J|∇U|dl. Let s_1,…,s_K be different saddles, δ_k a descending separatrix of s_k that ends at a. Let J_1,…,J_K be pairwise disjoint compact arcs of level curves {U = u_k} without critical points, such that δ_k meets J_k at an interior point p_k, the part of δ_k between s_k and p_k does not meet J_j for j ≠ k, T ≥ T_0 on J_k∩B(a), and both components of J_k∖{p_k} have flux > 2πe^{−2T_0}. Let I_k be the component of J_k∩B(a) that contains p_k. Then:

(a) I_k has flux ≤ 2πe^{−2T_0}; its two ends are interior points of J_k and lie on ascending separatrices σ_k^+, σ_k^- of saddles s_k^+, s_k^- with U(s_k^±) < u_k, and each of s_k^+, s_k^- has a descending separatrix that ends at a.

(b) Let s'(k) be the one of s_k^+, s_k^- with the larger value of U. Every saddle is s'(k) for at most four indices k.
