Curated by Paata Ivanisvili

# Blind statements A — target `maxima-tail-exponential` (problem N067, part (b))

Level 1: hypotheses and claims only. Prove or refute each claim from this file alone.

## Setting
f(z) = Σ_{k≥0} ξ_k z^k/√(k!), ξ_k independent standard complex Gaussian (density π^{−1}e^{−|u|²} on ℂ); U = U_f = log|f| − ½|z|². A *gradient curve* is a maximal non-constant solution of dZ/dτ = −∇U(Z) in ℂ minus the zeros of f. It *starts* at p if Z → p backwards in time and *terminates* at p if Z → p forwards. For a zero a, the basin B(a) consists of a and of all points whose gradient curve terminates at a. For a local maximum p of U: M(p) is the number of basins whose closure contains p, and A(p) is the set of points whose gradient curve starts at p; |·| is area. The local maxima of U form a stationary point process of intensity 1/(3π); P⁰ is its Palm probability, that is, for every bounded Borel set Q of positive area and every property 𝒫 of local maxima that is defined in a translation-invariant way, P⁰{p has 𝒫} = (3π/|Q|)·E #{p ∈ Q : p local maximum with 𝒫}.

## Claims

**Theorem 1.** There is an absolute constant C such that P⁰{M ≥ m} ≥ e^{−Cm} for all integers m ≥ 1.

Together with the known upper bound P⁰{M ≥ m} ≤ C e^{−cm} (fact 1 below) this gives the order of decay: there are absolute constants 0 < c < C with cm − C ≤ −log P⁰{M ≥ m} ≤ Cm for all m ≥ 1.

**Theorem 2.** There are absolute constants C, c > 0 such that e^{−Ca} ≤ P⁰{|A(p)| ≥ a} ≤ C e^{−ca} for all real a ≥ 1.

**Theorem 3 (deterministic).** There is an absolute constant C such that for every a ≥ 1 there are an entire function F, finitely many compact sets S_1,…,S_r ⊂ ℂ and numbers ε_1,…,ε_r ∈ (0,1) with the following properties. Let S = S_1 ∪ … ∪ S_r and let S_j⁺ be the closed ¼-neighbourhood of S_j.
(i) (1/π)∫_ℂ|F(z)|²e^{−|z|²}dA(z) ≤ Ca.
(ii) Each S_j⁺ can be covered by q_j discs of radius ϱ_j ≥ 1 with ϱ_j² ≥ log(1/ε_j) and Σ_j q_jϱ_j⁴ ≤ Ca.
(iii) |S| ≥ a, and S is connected.
(iv) If f is an entire function with |f(z)−F(z)|e^{−|z|²/2} ≤ ε_j for all z ∈ S_j⁺ and all j ≤ r, then f has no zeros in S, U_f has exactly one critical point p in S, p is a nondegenerate local maximum, |p| ≤ C, and the gradient curve through every point of S∖{p} starts at p.

## Facts that may be used without proof
1. (Verified in the project, target `basin-counts-chains`, Theorem 2.) P⁰{M ≥ m} ≤ C e^{−cm} for all m ≥ 1.
2. ([NSV] = F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, Geom. Funct. Anal. 17 (2007), 887–935.) Almost surely all zeros of f are simple, all critical points of U are nondegenerate and do not accumulate, every basin is bounded by finitely many gradient curves and has area π, and the basins cover ℂ up to a null set.
3. (Same target, Proposition 4.) Under the almost sure properties in 2, M(p) ≥ |A(p)|/π for every local maximum p. (Reason: almost every point of A(p) lies in a basin whose closure contains p.)
4. Translation: for w ∈ ℂ, f_w(z) = f(z+w)e^{−zw̄−|w|²/2} has the law of f and U_{f_w}(z) = U_f(z+w).
5. Shift inequality: if F = Σa_kz^k/√k! with Σ|a_k|² < ∞ and ℬ is a Borel set of entire functions with ℬ = −ℬ, then P{f ∈ F+ℬ} ≥ e^{−Σ|a_k|²}P{f ∈ ℬ}.
6. Šidák's inequality: for a centred real Gaussian vector (X_1,…,X_n) and c_i > 0, P{|X_i| ≤ c_i for all i} ≥ Π_iP{|X_i| ≤ c_i}.
7. Any standard theorem of analysis, geometry or probability, with a precise citation.

## Not claimed
No explicit constants (the constant C that comes out is enormous); no asymptotics of m^{−1}log P⁰{M ≥ m}; nothing about the number N_z of neighbours of a basin (problem N066); nothing new about the mean of M.

## Question on the sheet (for the match)
Nazarov–Sodin–Volberg (2007), Section 12.3: "Another characteristic of the random partition is the number M of basins that meet at the same local maximum. Taking into account the result from [DSZ04], we expect that its average equals 8. It is also interesting to look at the decay of the tails of M." The sheet restates part (b) as: "Determine the order of decay of P⁰{M > m} as m → ∞." Known before: e^{−Cm log m} ≤ P⁰{M ≥ m} ≤ C e^{−cm}. Say whether Theorem 1 answers part (b).
