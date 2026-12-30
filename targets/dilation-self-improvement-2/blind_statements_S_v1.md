Curated by Paata Ivanisvili

# N104, statements for a blind reader (statements only)

**Setting.** 0 < δ < 1. For a convex set K and a Borel set A ⊂ K let A_δ be the set of all x ∈ A with |A∩Δ| ≥ (1−δ)|Δ| for every segment Δ ⊂ K that contains x. Known (Nazarov, Sodin, Volberg; Bobkov, Nazarov):
(1.1) |A| ≥ |A_δ|^δ|K|^{1−δ}; (1.2) μ(A) ≥ μ(A_δ)^δ for log-concave probability measures μ on K; (1.3) |A|^{1/n} ≥ δ|A_δ|^{1/n}+(1−δ)|K|^{1/n}.
Question of the source: can (1.3) be deduced from (1.1), in the way the additive Brunn–Minkowski inequality follows from its multiplicative form by homogeneity?

**The pair.** n ≥ 2, 0 < s < 1, u := 1−δ+δs, 0 < θ₀ < π/2,
K := {x ∈ ℝⁿ: |x| ≤ 1, x₁ ≥ |x|cos θ₀}, C := {x ∈ K: |x| ≤ s}, A₀ := {x ∈ K: |x| < u}, B₀ := K∖A₀.
𝒜 is the family of all Borel sets A with C ⊂ A ⊂ K and |[x,y]∖A| ≤ δ|x−y| for all x ∈ C, y ∈ K. (So A₀ ∈ 𝒜, and by (1.3) |K∖A| ≤ |B₀| for all A ∈ 𝒜, which is sharp.)

**Instances.** An *instance* i consists of
* a dimension N ≥ 1, an open convex set K′ ⊂ ℝ^N and a log-concave probability measure μ′ with μ′(K′) = 1;
* an affine map P: ℝ^N → ℝⁿ and a Borel set D′ ⊂ K′ that does not meet P^{−1}(K∖C); for A ∈ 𝒜 put A′ := (K′∩P^{−1}(A))∪D′;
* a number δ′ ∈ (0,1) and a Borel set C′ ⊂ K′ with C′ ⊂ (A′)_{δ′} (core in K′) for every A ∈ 𝒜.
(1.2) with δ′ gives μ′(A′) ≥ μ′(C′)^{δ′}. With ν_i := P_*μ′ and β_i := 1−μ′(C′)^{δ′} this implies ν_i(K∖A) ≤ β_i for all A ∈ 𝒜.

**Derivations.** Let 𝓘 be a family of instances. Suppose that on K∖C: dx ≤ ∫ν_i dϑ(i)+τ, ϑ ≥ 0 a measure on 𝓘, τ ≥ 0 a measure with density. Then |K∖A| ≤ ∫β_i dϑ(i)+τ(K∖C) for all A ∈ 𝒜. M(𝓘) := the infimum of these bounds.

**Degenerate instances.** Fix a closed ball T in the interior of {x ∈ K: s < |x| < u}. For a line L let L^w be the open w-neighbourhood of L. The instance i is *w-degenerate on T* if ν_i(T∖L^w) < wν_i(T) for some line L ⊂ ℝⁿ, or if δ′ ∉ [w,1−w].

**Statements (prove or refute).**
(S1) M(all instances) = |B₀|, and the bound is reached with N = 1 and uniform measures on intervals.
(S2) For every w > 0 there is η > 0 such that every family 𝓘 of instances, each of which has ν_i(T) = 0 or is not w-degenerate on T, satisfies M(𝓘) ≥ |B₀|+η|T|.
(S3) If 𝓘 is finite, then M(𝓘) > |B₀|; moreover there is a Borel set A₁ with C ⊂ A₁ ⊂ K and |A₁| < |A₀| such that ν_i(K∖A₁) ≤ β_i for all i ∈ 𝓘.
(Question, not a statement) What do (S1)–(S3) mean for the question of the source? Give your own judgment in at most ten lines.
