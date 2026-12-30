Curated by Paata Ivanisvili

# Blind statements (setting and claims only, no proofs)

**Inequalities.** 0 < δ < 1. For a convex set K and a Borel set A ⊂ K let A_δ be the set of all x ∈ A with |A∩Δ| ≥ (1−δ)|Δ| for every segment Δ ⊂ K that contains x. Known (Nazarov–Sodin–Volberg, Bobkov–Nazarov):
(1.1) |A| ≥ |A_δ|^δ|K|^{1−δ} (Lebesgue measure); (1.2) μ(A) ≥ μ(A_δ)^δ for every log-concave probability measure μ on K; (1.3) |A|^{1/n} ≥ δ|A_δ|^{1/n}+(1−δ)|K|^{1/n} in ℝⁿ.

**The pair.** 0 < s < 1, u := 1−δ+δs, 0 < θ₀ < π/2, K := {x ∈ ℝⁿ: |x| ≤ 1, x₁ ≥ |x|cos θ₀}, C := {x ∈ K: |x| ≤ s}, A₀ := {x ∈ K: |x| < u}, B₀ := K∖A₀, Ω := {x ∈ int K: s < |x| < u}. 𝒜 := all Borel sets A with C ⊂ A ⊂ K and |[x,y]∖A| ≤ δ|x−y| for all x ∈ C, y ∈ K. (A₀ ∈ 𝒜, and (1.3) says |K∖A| ≤ |B₀| for all A ∈ 𝒜.)

**Instances.** An instance consists of: N ≥ 1; an open convex K′ ⊂ ℝ^N; a log-concave probability measure μ′ with μ′(K′) = 1; an affine map P: ℝ^N → ℝⁿ; a Borel set D′ ⊂ K′ that does not meet P^{−1}(K∖C); δ′ ∈ (0,1); a Borel set C′ ⊂ K′ with C′ ⊂ (A′)_{δ′} (computed in K′) for every A ∈ 𝒜, where A′ := (K′∩P^{−1}(A))∪D′. Let ν := P_*μ′, M′ := K′∖(P^{−1}(K)∪D′), β := 1−μ′(C′)^{δ′}−μ′(M′). By (1.2), ν(K∖A) ≤ β for all A ∈ 𝒜. The instance is *full* if M′ = ∅.
Let T ⊂ Ω be a closed ball, w > 0. An instance is *w-degenerate on T* if ν(T∖L^w) < wν(T) for some line L ⊂ ℝⁿ (L^w = open w-neighbourhood); instances that are not full are also called w-degenerate if δ′ < w.

**Instances with several copies.** As above, but with affine maps P₁,…,P_m: ℝ^N → ℝⁿ and a relatively closed set M′ ⊂ K′: Q(B) := M′∪⋃_j(K′∩P_j^{−1}(B)), A′ := K′∖Q(K∖A), C′ ⊂ (A′)_{δ′} for every A ∈ 𝒜. By (1.2), μ′(Q(K∖A)) ≤ β° := 1−μ′(C′)^{δ′} for all A ∈ 𝒜.

**Claim 1.** Let n ≥ 2. For every closed ball T ⊂ Ω and every w > 0 there is ε > 0 such that for every x ∈ T the set A₁ := A₀∖(T∩B(x,ε)) satisfies ν(K∖A₁) ≤ β for all instances that are not w-degenerate on T. (Of course |K∖A₁| > |B₀|.)

**Claim 2.** Let n ≥ 2. For every finite family of instances with several copies (any N, m, μ′, δ′) and almost every x ∈ Ω there is ε > 0 such that A₁ := A₀∖B(x,ε) satisfies μ′(Q(K∖A₁)) ≤ β° for all members of the family.

**Claim 3.** The instances N = 1, K′ = (−R,1), μ′ uniform, P(t) = tω (ω ∈ K, |ω| = 1), δ′ = δ, with suitable D′, C′, give |K∖A| ≤ |B₀| for all A ∈ 𝒜 in the limit R → ∞. For n = 1 (K = [0,1]) there is one instance with ν(B₀) = β and ν(E) > 0 for every set E ⊂ K of positive measure; so Claim 2 is false for n = 1.
