Curated by Paata Ivanisvili

# N233, few terms: supplement to `constructor_A.md` (constructor A)

22 December 2026, 12:24 PT. This file changes no claim of `constructor_A.md` (md5 f7b546aac0751df8bc239f31e650fcd4); notation as there. It contains (1) a better range of s in Theorems 1, 3 and 4(a), and (2) a proof that the hereditary rank modulo the short relations of S, on which Theorem 1, the partition by Horn's theorem and the lifting are based, **fails** for |S| ≥ C log n. So step 1 of the outline, in the form that Rado–Horn needs, is false for |S| = n^{o(1)}, and the reduction of Theorem 4 cannot be extended beyond s ≍ log n with the same lattice.

## Statements

**Proposition 6.** Let 0 < α < 1 − p, γ = 1 − p − α, and let s ≥ 2, L ≥ 1 be integers with 2Ls log(3s) ≤ γ log n. With probability ≥ 1 − n^{−γ}, (1.1) holds for all S ⊂ A_n with 1 ≤ |S| ≤ s: r_L^S(S') ≥ α|S'| for all S' ⊂ S.
Consequently Theorem 3 holds with s_n = ⌊γ log n/(9 log log n)⌋, γ = 1 − p − 1/k(p), n ≥ n₀(p), and probability ≥ 1 − n^{−γ}. In Theorem 4(a) one can take s_n = ⌊(γ/4)^{1/2}(log n/log log n)^{1/2}⌋ (with L_n = ⌈s_n log s_n⌉ in the proof; this uses only Theorem 1).

**Proposition 7.** Let 1/2 < p < 1 and L ≥ 8. With probability tending to 1 as n → ∞ the following holds for every k ∈ N with k ≤ n^{(2p−1)/2}: if τ, τ+1 ∈ A_n and x_1, …, x_k ∈ A_n are different, x_i ≥ τ + 2, then with X = {τ, τ+1, x_1, …, x_k} there is S with X ⊂ S ⊂ A_n, |S| ≤ (k+2)(2 log₂ n + 1), such that W_L(S) contains the vectors
 (e_{x_i} − e_τ) − (x_i − τ)(e_{τ+1} − e_τ), i = 1, …, k. (7.1)
Hence r_L^S(X) ≤ 2. Such X exist (with probability → 1, for every such k). In particular, for every α ∈ (0,1), the condition (1.1) fails with probability → 1 for some S ⊂ A_n with |S| ≤ (2/α + 2)(2 log₂ n + 1).

**Consequence for the lifted model.** For S as in Proposition 7 the lifted exponents (Lemma 3.1 with this L) satisfy M_{x_i} = M_τ + (x_i − τ)w, w = M_{τ+1} − M_τ ≠ 0. So the part of Q with exponents in X is e(⟨M_τ,y⟩)q(⟨w,y⟩) with q(z) = c_τ + c_{τ+1}e(z) + Σ_i c_{x_i}e((x_i−τ)z), an arbitrary trigonometric polynomial in one variable with the frequencies of X − τ: on X the lifting gives back the original problem. In particular (t, {M_a}) ∉ 𝒞_β for β > 2/(k+2). Since Lemma 3.2 needs L ≥ 64|S|/η² ≥ 8, no choice of L avoids this.

## Proof of Proposition 6

Suppose that r_L^S(S') < α|S'| for some S' ⊂ S ⊂ A_n, |S| = s₀ ≤ s. Put σ = |S'|, V = W_L(S) ∩ Q^{S'} and v = dim V; as in the proof of Theorem 1, (1−α)σ < v ≤ σ − 1, so σ ≥ 2. Enumerate S = {x_1, …, x_{s₀}} so that S' = {x_1, …, x_σ}. W_L(S) has a basis R_1, …, R_D of vectors in Z^{s₀} with ‖R_i‖₁ ≤ L and D < s₀; each R_i is a sum of L elements of {0, ±e_1, …, ±e_{s₀}}. So the data (s₀, σ, R_1, …, R_D) take at most s³(2s+1)^{Ls} values. They determine V ⊂ Q^σ, and V has dimension v > (1−α)σ. For given data the event requires that (x_1, …, x_σ) consists of different elements of A_n and is orthogonal to V (we do not use the other elements of S). By Lemma 1.2 and P({x_1,…,x_σ} ⊂ A_n) ≤ δ^σ the probability is at most n^{σ−v}δ^σ ≤ n^{pσ−v} ≤ n^{−γσ} ≤ n^{−2γ}. As 3 log s ≤ s log(3s) for s ≥ 2, the number of data is at most exp(2Ls log(3s)) ≤ n^γ. So the probability of the event is at most n^{−γ}. ∎

*Consequences.* Theorem 3: with L = 4 and s ≤ γ log n/(9 log log n), 8s log(3s) ≤ (8/9)γ log n for large n, because log(3s) ≤ log log n. The rest of the proof is unchanged. Theorem 4(a): with s_n = ⌊(γ/4)^{1/2}(log n/log log n)^{1/2}⌋ and L_n = ⌈s_n log s_n⌉ we have log(3s_nL_n) = (1+o(1)) log log n, so s_n² log(3s_nL_n) ≤ (γ/4 + o(1)) log n and Theorem 1 applies; in the definition of G_n the second condition becomes log s_n ≥ 64/η(m)² (up to rounding), which holds for every m ∈ (0,1] and all large n. ∎

## Proof of Proposition 7

*Popular differences.* Let δ = N/n. We claim: with probability → 1, for every integer 1 ≤ D ≤ n/2 the set A_n contains at least n^{2p−1}/200 pairwise disjoint pairs {t, t+D}. The property is monotone (it is preserved when A_n is enlarged). Let B be a random subset of {1,…,n} which contains each element independently with probability δ/2. |B| has mean N/2, so P(|B| > N) ≤ e^{−N/6} by Chernoff's inequality. Given |B| = b ≤ N, add to B a uniformly random (N−b)-element subset of the complement; the result is a uniformly random N-element set. So A_n can be realized with B ⊂ A_n up to an event of probability e^{−N/6}, and it suffices to prove the claim for B.

For 1 ≤ D ≤ n/2 there are at least n/4 − 1 pairwise disjoint pairs {t, t+D} ⊂ {1,…,n}: for D ≤ n/4 take all t ∈ (2jD, (2j+1)D] with (2j+2)D ≤ n (at least n/2 − D of them), and for D > n/4 take t = 1, …, min(D, n−D). Different pairs of this family are contained in B independently of each other, each with probability δ²/4 ≥ n^{2p−2}/16 for large n. So the number of pairs contained in B has a binomial distribution with mean at least n^{2p−1}/100 (large n), and by Chernoff's inequality it is less than n^{2p−1}/200 with probability at most exp(−n^{2p−1}/800). Summing over D ≤ n/2 proves the claim.

*Existence of X.* By the claim with D = 1 applied to the pairs in {1,…,⌊n/2⌋} there are τ, τ+1 ∈ A_n with τ+1 ≤ n/2 (probability → 1), and |A_n ∩ (n/2, n]| ≥ N/3 ≥ k with probability → 1.

*Chains.* On the event of the claim let X be as in the proposition, and fix i. Put m = x_i − τ ≥ 2, J = ⌊log₂ m⌋ ≥ 1 and D_j = ⌊m/2^{J−j}⌋, 0 ≤ j ≤ J. Then D_0 = 1, D_J = m, and D_{j+1} = 2D_j + ε_{j+1} with ε_{j+1} ∈ {0,1}. Let (t_0,y_0) = (τ,τ+1), (t_J,y_J) = (τ,x_i), and for 1 ≤ j ≤ J−1 choose a pair {t_j, y_j} ⊂ A_n, y_j − t_j = D_j ≤ m/2 ≤ n/2, disjoint from X and from all pairs chosen before (also for other i). This is possible: at most |X| + 2k log₂ n elements have been used, each of them lies in at most one pair of the disjoint family for D_j, and this family has at least n^{2p−1}/200 > |X| + 2k log₂ n members for large n. Consider
 R_j = e_{y_{j+1}} − e_{t_{j+1}} − 2e_{y_j} + 2e_{t_j} − ε_{j+1}(e_{τ+1} − e_τ), 0 ≤ j ≤ J−1.
Then Σ_a(R_j)_a a = D_{j+1} − 2D_j − ε_{j+1} = 0 and ‖R_j‖₁ ≤ 1+1+2+2+1+1 = 8 (coinciding elements only decrease the norm). So R_j ∈ W_L(S), where S consists of X and all chosen pairs. Since Σ_{j=0}^{J−1}2^{J−1−j}(u_{j+1} − 2u_j) = u_J − 2^Ju_0 for u_j = e_{y_j} − e_{t_j}, and Σ_{j=0}^{J−1}2^{J−1−j}ε_{j+1} = m − 2^J (binary expansion of m),
 Σ_{j=0}^{J−1}2^{J−1−j}R_j = (e_{x_i} − e_τ) − m(e_{τ+1} − e_τ),
which is (7.1). The k vectors (7.1) are linearly independent, because only the i-th one contains e_{x_i}, and they are supported in X. So dim(W_L(S) ∩ Q^X) ≥ k and r_L^S(X) ≤ 2. Finally |S| ≤ k + 2 + 2kJ_max ≤ (k+2)(2log₂n + 1). For given α ∈ (0,1) take k = ⌈2/α⌉ − 1 ≥ 1; then α|X| = α(⌈2/α⌉ + 1) > 2 ≥ r_L^S(X), and |S| ≤ (⌈2/α⌉ + 1)(2log₂n + 1) ≤ (2/α + 2)(2log₂n + 1). ∎

**Remark (sketch only, not claimed).** For p > 3/4 the statement should hold with L = 4 (and |S| ≤ C(k+2)log n), by the same proof with chain steps {t, t+D, t+2D, t+2D+ε} ⊂ A_n, whose expected number for each D is of order n^{4p−3}; choose x_i ≤ τ + n/2 and end each chain with a pair of difference x_i − τ, which is tied to (τ, x_i) by one relation of length 4. So for p > 3/4 also the partition of Theorem 3 (L = 4) cannot be obtained in this way for |S| ≥ C log n.

## What this means

* Remark 1.3 of `constructor_A.md` asked whether Theorem 1 holds for s = n^{o(1)}. For L ≥ 8 the answer is no: it holds for s ≤ c(α) log n/(L log log n) (Proposition 6) and fails for s ≥ C(α) log n (Proposition 7).
* This is an obstruction to the method (hereditary rank, then Rado–Horn or the lifting), not to N233: it does not produce a polynomial that is small on a large set. Whether every S ⊂ A_n with |S| = n^{o(1)} is a union of boundedly many sets with R ≤ R₀ (which would extend Theorem 3 to n^{o(1)} terms), I do not know.
* For more than C log n terms the few-term regime cannot be reduced to a statement about exponent sets of positive hereditary rank through the lattice of short relations. A new idea is needed already for (log n)^{1+ε} terms.

## Points to check

1. Proposition 6: the data determine V; only the elements of S' are counted; the number of data; σ ≥ 2 and n^{pσ−v} ≤ n^{−2γ}.
2. Proposition 7: the coupling with B; disjoint families for all D ≤ n/2; the greedy choice of disjoint pairs; ‖R_j‖₁ ≤ 8 also for j = 0 and j = J−1; the telescoping sum.
