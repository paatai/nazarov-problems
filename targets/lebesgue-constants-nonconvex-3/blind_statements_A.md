Curated by Paata Ivanisvili

# N223, blind statements A (folder lebesgue-constants-nonconvex-3)

Setting. e(t) = e^{2πit}. For a finite set A ⊂ Z² let D_A(t) = Σ_{k∈A} e(k·t), t ∈ T² = [0,1)², and ‖A‖ = ∫_{T²}|D_A(t)|dt. For y ∈ Z let A_y = {x ∈ Z : (x,y) ∈ A} (the row at height y). log is the natural logarithm. Known facts may be used with exact citations, for example the theorem of McGehee, Pigno and Smith (Ann. of Math. 113 (1981)).

**Claim 1.** There is an absolute constant c > 0, and for every ε ∈ (0,1) there is s₀(ε), such that the following holds. Let A ⊂ Z² be finite, s ≥ s₀(ε), E = {y : |A_y| > s^{1−ε}}, H = {y : |A_y| ≥ s}, r = |H|, h₁ > h₂ > … > h_r the elements of H. Suppose L := min(log r, log s) ≥ 1, and that for some Λ ≥ 1
 #{y ∈ E : y ≥ h_k} ≤ Λk for all k = 1, …, r.
Then ‖A‖ ≥ c ε^{3/2} log s · ( L / log(e²LΛ) )^{1/2}.
(There is no condition on the number or the position of the rows with at most s^{1−ε} points. By reflection the same holds if the elements of H and E are counted from below.)

**Claim 2.** Let C ≥ 1, c₀ ∈ (0,1), ε ∈ (0,1). There are c > 0 and N₀ such that the following holds for N ≥ N₀. Let R ⊂ Z² with {0,…,N−1}² ⊂ R ⊂ [−CN,CN]², let e = (p,q) ∈ Z² be primitive with |e|_∞ = max(|p|,|q|) ≤ N^{1−c₀}, let ℓ_j = {k ∈ Z² : −q k₁+p k₂ = j} (j ∈ Z), s = ⌊N/(4|e|_∞)⌋, E = {j : |R∩ℓ_j| > s^{1−ε}}, H = {j : |R∩ℓ_j| ≥ s}, h₁ > h₂ > … the elements of H, and suppose #{j ∈ E : j ≥ h_k} ≤ Λk for all k ≤ |H|, with some Λ ≥ 1. Then
 ‖R‖ ≥ c log N · ( log N / (loglog N + log Λ) )^{1/2}.
In particular, if no line ℓ_j contains more than s^{1−ε} and fewer than s points of R, then ‖R‖ ≥ c (log N)^{3/2}(loglog N)^{−1/2}.

**Claim 3.** Let C ≥ 1, c₀ ∈ (0,1), ε ∈ (0,1), K > 0. There are κ > 0 and N₀ such that for N ≥ N₀, every R with {0,…,N−1}² ⊂ R ⊂ [−CN,CN]² and ‖R‖ ≤ K log N, and every primitive e with |e|_∞ ≤ N^{1−c₀}, the following holds, with ℓ_j, s, E, H as in Claim 2: there is k ≤ |H| with #{j ∈ E : j ≥ h_k} > N^κ k, and the same is true for the reversed order (h'₁ < h'₂ < … the elements of H, #{j ∈ E : j ≤ h'_k} > N^κ k for some k).

**Claim 4 (main claim).** Let ε, δ, κ ∈ (0,1]. There are c > 0 and X₀, depending only on ε, δ, κ, such that for all integers X, Y ≥ X₀: let A ⊂ Z × {0,…,Y−1} be such that every row A_y is contained in some interval of X consecutive integers (which may depend on y), let H = {y : |A_y| ≥ δX}, and suppose that |H| ≥ κY and that at most (XY)^{1−ε} points of A lie on rows y ∉ H. Then ‖A‖ ≥ c log X log Y.

**Claim 5 (main claim).** Let C ≥ 1, c₀, ε ∈ (0,1), δ ∈ (0,1]. There are c > 0 and N₀ such that for N ≥ N₀: if {0,…,N−1}² ⊂ R ⊂ [−CN,CN]² and if for some primitive e ∈ Z², m = |e|_∞ ≤ N^{1−c₀}, at most N²(N/m)^{−ε} points of R lie on lattice lines parallel to e that contain fewer than δN/m points of R, then ‖R‖ ≥ c log²N.

**Claim 6.** Let {0,…,N−1}² ⊂ R_N ⊂ [−CN,CN]² for a sequence N → ∞ with ‖R_N‖/log²N → 0. Then for all c₀, ε, δ ∈ (0,1) and all large N of the sequence, for every primitive e with m = |e|_∞ ≤ N^{1−c₀}, more than ½N²(N/m)^{−ε} points of R_N lie on lattice lines parallel to e that contain more than (N/m)^{1−2ε} and fewer than δN/m points of R_N.
