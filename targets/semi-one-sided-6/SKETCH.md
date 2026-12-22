Curated by Paata Ivanisvili

# Sketch — N134, sixth pass (semi-one-sided-6), second constructor

Tuesday 22 December 2026, started 09:00 PT. **Main problem: N134**, in the form of semi-one-sided-5: show cost_μ(K) ≤ c₀e^{B|K|+Aμ(𝕋)} for all μ and all finite K (then N134 follows by its Theorem 1). Another constructor works on the product inequality (UP); this pass takes other routes. No second problem.

## Reformulations used
- *Gram form.* With C_k = Σ_{m≤k} conj(δ_{k−m}) z^m (the reversed partial sum of δ), cost² = det G(K)/det G({0}∪K), G = Gram matrix. C_{k+1} = zC_k + conj(δ_{k+1}).
- *Model spaces.* For singular μ, δ = e^Mθ with θ inner, cost = 1/dist(θ, K_θ + span{z^k : k∈K}).
- *Sparse negative spectrum.* (L*) says: if φ∈L²(𝕋) has negative frequencies only in −K, ‖φ‖≤1 and φ is ρ-small on F, then |φ̂(0)| ≤ C^nρ^ϑ.

## Ideas tried (10:25 PT)
1. (a) *Rotations and dilations of δ.* Fails: |δ| jumps by the factor e^l at the edge of E, so only rotations by τ ≲ e^{−2l} keep δ small on E, and to kill n frequencies ≤ X with rotations in [0,τ] costs at least (c/(τX))^n. Dilations δ(rz) force 1−r equally small.
2. (d) *Determinantal process.* Negative association gives only the lower bound cost² ≥ 1/P(0∉J), the wrong direction.
3. (e) *Counterexample from many scales.* Heuristic: a head term at position k gains a factor of order M/k, and Π_{k∈K}(1+cM/k) ≤ e^{C(n+M)} for distinct positive k. Independent scales share the mass M, so products over scales stay ≤ e^{CM}. No family with a log loss found.
4. (b) *Block by block, through Gram determinants.* **Survives:** the Gram determinant of the reversed partial sums at the positions x+T (T a fixed pattern) is non-decreasing in x, because one shift adds a positive rank-one matrix. So the block factors of Remark 12.1(b) of the paper telescope over lacunary clusters of bounded width. → Theorem 1.

## Target of this pass
Theorem 1: if K consists of clusters K_j ⊂ [x_j, x_j+w] at lacunary positions, then cost_δ(K) ≤ ‖δ‖₂^{r(w+1)}, with r depending on the lacunarity only, for every δ∈H² with δ(0)=1; no dependence on the number of clusters. For w=0 this is Proposition 11.4 of the paper; for w≥1 it covers heads with consecutive positions in unboundedly many scales, where the product formula of the paper is trivial (its Remark 12.1(a)).
Not achieved: a bound with the coefficient of M independent of w, and general heads.
