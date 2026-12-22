Curated by Paata Ivanisvili

# Lead for N223 (NOT CHECKED): almost every superlevel set satisfies the conjecture, in every dimension

Written by the recorder of `quasiperiodic-halos`, 21–22 December 2026 (PT), after reading `blind_reconstruction_A.md`. **Status: a claim with a proof that nobody else has read.** No audit, no blind reconstruction, no literature search for this statement. Nothing of it is on the sheet. A blind reader must not see this file.

## Claim

L_N(W) is the Lebesgue constant of ℤ^n ∩ NW (norm on the torus normalized to mass 1).

> **Theorem L.** Let n ≥ 1, let F: ℝ^n → [0,∞) be Hölder continuous with exponent a ∈ (0,1] and compact support, F ≢ 0, and W_u = {F > u}. For almost every u ∈ (0, max F) there is N_0(F,u) with L_N(W_u) ≥ c(n,a) ln^nN for all real N ≥ N_0(F,u). The constant c(n,a) > 0 depends only on n and a.

*Why it matters.* These are fixed sets W, and the order is the conjectured one for every n. Every bounded open set is {F > 0} with F = dist(·,W^c); so it is an increasing union of sets W_u that satisfy the conjecture. For every bounded set W, almost every neighbourhood {x : dist(x,W) < t}, t > 0, satisfies it. The level u = 0 itself is not covered (for example cusps, for which the fibre argument loses).

## Proof

|F(x)−F(x')| ≤ Λ|x−x'|^a, F = 0 for |x| ≥ A. For finite S ⊂ ℤ^i let ‖S‖ be its norm on 𝕋^i, ‖∅‖ = 0. c_1 is the absolute constant in ∫_0^1|Σ_ja_je(k_jt)|dt ≥ c_1Σ_j|a_j|/(j+1), k_1 < k_2 < … integers (McGehee–Pigno–Smith). Applied in the last variable it gives (Hanson)
 (1) ‖S‖ ≥ c_1Σ_j‖S_{k_j}‖/(j+1), where k_1 < k_2 < … are the last coordinates k for which the section S_k ⊂ ℤ^{i−1} is not empty.
If J sections are not empty and at most J_b of them have a norm below m, then ‖S‖ ≥ c_1 m ln((J+2)/(J_b+2)).

**Notation.** f_i(x_{i+1},…,x_n) = max of F over x_1,…,x_i, 1 ≤ i ≤ n; f_i has the same Hölder constant. R = ℤ^n ∩ NW_u. For k' ∈ ℤ^{n−i} let R(k') ⊂ ℤ^i be the section of R over k' = (k_{i+1},…,k_n); for i = n it is R. Exponents: β_1 = a/4, β_i = β_{i−1}/(1+4/a). Let M = 2^ν ≤ N < 2M.
A section R(k'), k' ∈ ℤ^{n−i}, that is not empty has f_i(k'/N) > u. Call it *thin* if f_i(k'/N) ≤ u+M^{−β_i}.

**Step 1 (thin sections are rare for almost every u).** Let 1 ≤ i ≤ n−1. If R(k') is thin, then f_i(y) ∈ (u−M^{−β_i}, u+2M^{−β_i}] on the cube k'/N+[0,1/N)^{n−i} for large M, because β_i < a. So the number of thin R(k') is at most N^{n−i}|{y ∈ [−A−1,A+1]^{n−i} : f_i(y) ∈ (u−M^{−β_i},u+2M^{−β_i}]}|. The integral of the last measure over u ∈ ℝ is ≤ CM^{−β_i}. By Chebyshev it is ≤ M^{−β_i/2} for all u outside a set of measure CM^{−β_i/2}, which does not depend on N ∈ [M,2M). Sum over M = 2^ν and use Borel–Cantelli: for almost every u and all N ≥ N_0(u), the number of thin sections over ℤ^{n−i} is ≤ N^{n−i}M^{−β_i/2}, i = 1,…,n−1. For i = n the section R is not thin for large N, as max F > u. Fix such a u.

**Step 2 (sections that are not thin are large).** Let R(k') be neither empty nor thin. Then F > u+M^{−β_i} at some point over k'/N, hence F > u in a ball of radius r_i = c(Λ)M^{−β_i/a} of the i-plane over k'/N. As Nr_i → ∞, at least cM^{1−β_i/a} values of k_i give a non-empty section R(k_i,k') ⊂ ℤ^{i−1}; for i = 1, R(k') has at least cM^{1−β_1/a} points.

**Step 3 (bad sections).** Let T_1 be the set of k' ∈ ℤ^{n−1} with thin R(k'). For i ≥ 2 let T_i be the set of k' ∈ ℤ^{n−i} for which R(k') is not empty and is thin, or #{k_i : (k_i,k') ∈ T_{i−1}} > M^{1−2β_i/a}. Then |T_i| ≤ C_iN^{n−i}M^{−β_i/2} by induction: the second kind has at most |T_{i−1}|M^{−1+2β_i/a} ≤ CN^{n−i}M^{−β_{i−1}/2+2β_i/a} elements, and β_{i−1}/2−2β_i/a = β_i/2. For i = n this is < 1 for large N, so T_n is empty: R is not bad.

**Step 4 (lower bound).** Let m_i be the least norm of R(k') over the k' ∈ ℤ^{n−i} with R(k') not empty and k' ∉ T_i. By Step 2, m_1 ≥ c_1 ln(cM^{1−β_1/a}/2) ≥ ½c_1 ln M for large M. For i ≥ 2 at least J = cM^{1−β_i/a} sections R(k_i,k') are not empty and at most J_b = M^{1−2β_i/a} of them are in T_{i−1}; so m_i ≥ c_1m_{i−1}((β_i/a) ln M − C) ≥ c_1m_{i−1}(β_i/2a) ln M. (If more than J sections are not empty, the bound only improves.) Hence ‖R‖ ≥ m_n ≥ ½c_1^nΠ_{i=2}^n(β_i/2a)·ln^nM. ∎

## What to check first

1. Step 1: the exceptional set of levels must serve all N ∈ [M,2M) at once; Borel–Cantelli over dyadic M.
2. Step 3: the recursion of the exponents, and that T_n is empty.
3. Step 4: bad sections may stand first in the order; only their number is used.
4. Whether the statement is known. The case n = 2 needs only rows: a row with fewer than N^{1/2} points forces u < f_1(j/N) ≤ u+CN^{−a/2}.

## Possible continuation

The same scheme should give ‖{k ∈ ℤ^n : {k·θ} < F(k/N)}‖ ≥ c ln^nN for Diophantine θ and every n (choose n independent vectors w_i ∈ ℤ^n of length about N^{1−κ} with w_i·θ close to integers; on each coset of the lattice they generate, the set is a superlevel set of a Lipschitz function at the level {a·θ}, and the levels are equidistributed over the cosets a). Not worked out.
