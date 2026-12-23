Curated by Paata Ivanisvili

# Addendum to `constructor_A2.md` (22 December 2026, 06:45 PT): towards certificates for all degrees (p = 4, Gauss space)

Not part of the reviewed statements. Lemmas 1 and 2 are proved here; items marked [numerical] are evidence only. Notation of `constructor_A2.md`, Section 3: patterns k = (k_ij) of four vertices with row sums n_i = Σ_j k_ij > 0, K = Σ_{i<j} k_ij; the three channels are the pairings (12|34), (13|24), (14|23).
For the channel (12|34) with halves I = (1,2), J = (3,4): L = k_13 + k_14 + k_23 + k_24 = n_1 + n_2 − 2k_12 (the level of f² in this channel) and X = k_13 + k_24 − k_14 − k_23. "Pair function" = a sum over the six pairs {i,j} of a function of (n_i, n_j, k_ij).

## 1. Reformulation
Divide the coefficient of each labelled pattern by N(k). By (3.4) a certificate for λ is a kernel P(k) in the channel (12|34), positive semidefinite in the indices I and J (including all Young channels), with
P(12|34) + P(13|24) + P(14|23) = 3(K/2 − λ) for all patterns with all n_i in [d, D].   (1)
For λ = 0, P = (3/4)L works: this is E f³Lf = (3/4)E|∇(f²)|².

## 2. The first-order term is explicit
**Lemma 1.** For every function ψ on (0,∞) put g_ψ(n,m,k) = −(3/4)k(1/n + 1/m) + ψ(n) + ψ(m) − 3k(ψ(n)/n + ψ(m)/m). Then Σ_{i<j} g_ψ(n_i, n_j, k_ij) = −3 for every pattern.
*Proof.* Σ_{i<j}k_ij(1/n_i + 1/n_j) = Σ_i(1/n_i)Σ_jk_ij = 4. Σ_{i<j}(ψ(n_i) + ψ(n_j)) = 3Σ_iψ(n_i), and Σ_{i<j}k_ij(ψ(n_i)/n_i + ψ(n_j)/n_j) = Σ_iψ(n_i). ∎
So P = (3/4)L + λ(g_ψ(I) + g_ψ(J)) satisfies (1) exactly, for every λ, d and D. In terms of functions the case ψ = 0 is the integration by parts E f⁴ = 3E f²∇f·∇u with u = L^{−1}f (f of mean 0).
For ψ ≡ −3/8: g = −(3/16)[L(1/n_1 + 1/n_2) − (n_1 − n_2)²/(n_1n_2)]. As |n_1 − n_2| ≤ L ≤ n_1 + n_2, |g| ≤ (3/8)L(1/n_1 + 1/n_2) ≤ (3/(4d))L for tails of level d; so the correction is small compared with (3/4)L also for small L.
This P is not positive semidefinite: (3/4)L(1 + g'(I))(1 + g'(J)) with g' = 4λg/(3L) differs from it by the negative term −(3/4)L g'(I)g'(J), of second order in λ/d.

## 3. A relation between channel kernels
**Lemma 2.** Let ψ be any function on (0,∞), ψ_i = ψ(n_i). The sums over the three channels of L(ψ_1 + ψ_2)(ψ_3 + ψ_4) and of X(ψ_1 − ψ_2)(ψ_3 − ψ_4) are both equal to 2Σ_{i<j}k_{kl}ψ_iψ_j ({k,l} the complement of {i,j}) plus pair functions.
*Proof.* Consider the coefficient of ψ_1ψ_3; the other pairs are similar. In the first sum it is L(12|34) + L(14|23) = (K − k_12 − k_34) + (K − k_14 − k_23) = K + k_13 + k_24. In the second sum it is X(12|34) − X(14|23) = 3(k_13 + k_24) − K (X(14|23) = k_12 + k_34 − k_13 − k_24).
Since n_1 + n_3 = K + k_13 − k_24, we have K = n_1 + n_3 − k_13 + k_24; so both coefficients are functions of (n_1, n_3, k_13) plus 2k_24. The terms ψ_iψ_j within one half do not occur. ∎
Both kernels are positive semidefinite (the first has rank one for each L, the second is a Gram kernel, X = Σ_r χ_S(r)χ_{S'}(r) with χ = ±1). So Lemma 2 allows one to exchange a square in the symmetric channel for one in the antisymmetric channel, with an explicit pair function.

## 4. What is missing, and numerical evidence [numerical]
A uniform certificate needs a kernel with zero channel sum up to pair functions that dominates the second-order term of Section 2 in the directions orthogonal to constants, with constants that do not depend on d and D. Within one function family (polynomials in 1/n_1 + 1/n_2, 1/(n_1n_2), n_1 + n_2, (n_1 − n_2)²/(n_1n_2), and L) no such positive kernel exists; numerically every kernel of this family that has zero channel sum up to pair functions is a multiple of one relation (`code_A/zero_sum.py`, `zero_psd.py`).
On fixed windows such kernels do exist: with |Z| ≤ L and da = d(1/n_1 + 1/n_2), the largest t with Z ≥ tL(da)(da) (orthogonally to constants) is 2.09, 0.87, 0.55 for (d,D) = (2,4), (2,6), (2,8), 2.09 for (4,8), 3.39 for (3,6), and 1.88, 1.78, 1.46, 1.42 for d = 1, D = 3, 4, 5, 6 (`code_A/zkernel.py`). For d ≥ 2 the values decrease with D/d, so this perturbative route may need a different base certificate for D/d → ∞.
Simple certificates found numerically (`code_A/lowrank.py`, `residual.py`) have the following shape: on index pairs with equal levels the first-order part of Section 2 up to a small negative correction; positive corrections of second order on pairs with n_1 ≠ n_2; and a small positive term in the antisymmetric channel j = 1. Channels j ≤ 1 suffice for λ = 0.6d in all windows tested (d ≤ 8).

## 5. Partial goal that may be reachable
For each fixed ratio K, a certificate for windows [d, Kd], uniform in d, would give E f³Lf ≥ c(K)d·E f⁴ in Gauss space in every dimension for all f with degrees in [d, Kd], with c(K) independent of d. As far as we know this is not known (for a fixed ratio the known bound for narrow spectra has a constant exponential in (K−1)d). A proof by a certificate for the scaling limit d → ∞ (kernels in the variables k_ij/d) with some room, plus the finite checks of `constructor_A2.md` for small d, looks possible but was not attempted here.
