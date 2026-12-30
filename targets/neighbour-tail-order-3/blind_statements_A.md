Curated by Paata Ivanisvili

# Blind statements, target `neighbour-tail-order-3` (N066), constructor A
Only the setting and the claims. No proofs, no hints.

## Setting
f(z) = Σ_{k>=0} ξ_k z^k/√(k!), ξ_k independent standard complex Gaussian variables. U = log|f| - |z|²/2, X = -∇U. Gradient curves are the trajectories of X off the zeros. B(e) = {e} ∪ {points whose trajectory ends at the zero e}; T(w) is the time from w in B(e)\{e} to e. A saddle s of U has two descending separatrices (trajectories that start at s) and two ascending ones (trajectories that end at s, followed upwards). Almost surely each descending separatrix ends at a zero, and there are no trajectories from saddle to saddle. a_z is the zero with z in B(a_z); N_z is the number of basins B(b), b ≠ a_z, such that some saddle has one descending separatrix that ends at a_z and one that ends at b. P* is the outer probability. The flux of an arc J of a level curve of U is ∫_J|∇U||dz|.

*May be used without proof:* the almost sure facts above; all basins have area π; |{w in B(e): T(w) >= t}| = πe^{-2t}; the results of Nazarov-Sodin-Volberg (arXiv:math/0510654); and
**(U)** There are absolute constants C_0 >= 1, c_0 in (0,1) such that for N >= C_0, 1 <= Y <= c_0N, T = c_0N^{2/3}Y^{-2/3}, outside an event of outer probability <= C_0e^{-NY}: if N_z >= N, and s_1,...,s_N are saddles such that s_k has one descending separatrix that ends at a_z and one that ends at b_k (b_k different from each other and from a_z), then all s_k lie within distance N² of z, and for at least 3N/4 of the k there is e_k in {a_z,b_k} with T(w) > T for all w in B(e_k)∩D(s_k,1).
**(V)** For every A there is an odd R_1 such that outside an event of outer probability C(A)e^{-AN} (N >= 50) the union of the closed curves from z to a_z, from s_k to a_z and from s_k to b_k (k <= N, for any choice of the s_k) meets fewer than N of the squares R_1(u+[-1/2,1/2)²), u in Z[i] (coordinates centred at z).

## Definitions
S_w = w+[-1/2,1/2)², w in Z[i]; f_w(ζ) = f(w+ζ)exp(-ζ conj(w)-|w|²/2).
*Regular cells.* For D, K >= 2 the cell S_w is (D,K)-regular if F = f_w satisfies |F| <= K for |ζ| < 4D, and for |ζ| <= 3D: |F|+|F'| >= 1/K and max(|G|,|J|) >= 1/K, with G = F'-conj(ζ)F, J = |F''-conj(ζ)F'|²-|F|².
*Strongly thin.* Let s be a saddle, δ a descending separatrix of s, e the zero at which δ ends. (s,e) is strongly T-thin if T(w) >= T for all w in B(e)∩D(s,1).
*Short.* An admissible arc for (s,e) is an arc J in D(s,1) of a level curve of U, without critical points, with a point y of δ in its interior, such that both components of J\{y} contain points outside B(e). The component of J∩B(e) that contains y has two ends; they lie on ascending separatrices σ^± of saddles p^± with U(p^±) < U(y) (part of the claims, easy). (s,e) is D-short if for every admissible J at least one of the two parts of σ^± from J down to p^± is contained in D(s,D).

## Claims
**Theorem A.** For D, K >= 2 there are C, c > 0 and R such that for all T >= 1, m >= 1 and w_1,...,w_m in Z[i] with mutual distances >= R: P*{for every j the cell S_{w_j} is (D,K)-regular and contains a saddle s with a zero e such that (s,e) is strongly T-thin and D-short} <= (Ce^{-cT})^m.

**Lemma (irregular cells).** For D >= 2 there are C_D, c_D > 0 such that for all K >= 2 and different w_1,...,w_m in Z[i]: P{no S_{w_j} is (D,K)-regular} <= (C_DK^{-c_D})^m.

**Lemma (critical points).** Let ν_w be the number of critical points of U in S_w. For every β > 0 there is C_β with E exp(βΣ_{j<=m}ν_{w_j}) <= C_β^m for all m and different w_1,...,w_m in Z[i].

**Theorem B.** Let N_z^{D,K} be the largest n for which there are different zeros b_1,...,b_n ≠ a_z and saddles s_1,...,s_n in (D,K)-regular cells such that s_k has one descending separatrix that ends at a_z and one that ends at b_k, and (s_k,a_z), (s_k,b_k) are D-short. Then P*{N_z^{D,K} >= N} <= C exp(-cN^{7/5}) for N >= 1, with C, c > 0 depending on D, K.

**Theorem C.** For D >= 2, A >= 1, θ in (0,1] there is C such that for all N >= 1, with T = c_0N^{2/3}A^{-2/3}: P*{N_z >= N, and for some choice of s_1,...,s_N as in (U) at least θN of the k have an e in {a_z,b_k} such that (s_k,e) is strongly T-thin and D-short} <= Ce^{-AN}.

*Not claimed:* any improvement of P{N_z >= N} <= Ce^{-cN}.
