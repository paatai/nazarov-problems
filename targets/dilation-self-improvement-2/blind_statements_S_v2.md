Curated by Paata Ivanisvili

# N104, statements for a blind reader, version 2 (statements only; replaces (S2), (S3) of version 1 by stronger ones)

**Setting.** As in version 1: 0 < δ < 1; for a convex set K and a Borel set A ⊂ K, A_δ is the set of all x ∈ A with |A∩Δ| ≥ (1−δ)|Δ| for every segment Δ ⊂ K that contains x. (1.1) |A| ≥ |A_δ|^δ|K|^{1−δ}; (1.2) μ(A) ≥ μ(A_δ)^δ for log-concave probability measures μ on K; (1.3) |A|^{1/n} ≥ δ|A_δ|^{1/n}+(1−δ)|K|^{1/n}.

**The pair.** n ≥ 1, 0 < s < 1, u := 1−δ+δs, 0 < θ₀ < π/2, K := {x ∈ ℝⁿ: |x| ≤ 1, x₁ ≥ |x|cos θ₀} (K = [0,1] for n = 1), C := {x ∈ K: |x| ≤ s}, A₀ := {x ∈ K: |x| < u}, B₀ := K∖A₀. 𝒜 := the family of all Borel sets A with C ⊂ A ⊂ K and |[x,y]∖A| ≤ δ|x−y| for all x ∈ C, y ∈ K. For this pair (1.3) says: (0.2) |K∖A| ≤ |B₀| for all A ∈ 𝒜.

**Instances.** N ≥ 1, an open convex set K′ ⊂ ℝ^N, a log-concave probability measure μ′ with μ′(K′) = 1; an affine map P: ℝ^N → ℝⁿ; a Borel set D′ ⊂ K′ that does not meet P^{−1}(K∖C); A′ := (K′∩P^{−1}(A))∪D′ for A ∈ 𝒜; δ′ ∈ (0,1) and a Borel set C′ ⊂ K′ with C′ ⊂ (A′)_{δ′} (core in K′) for every A ∈ 𝒜. Put ν := P_*μ′, M′ := K′∖(P^{−1}(K)∪D′), β := 1−μ′(C′)^{δ′}−μ′(M′). Then (1.2) says
(0.3) ν(K∖A) ≤ β for all A ∈ 𝒜.
T is a closed ball in Ω := {x ∈ int K: s < |x| < u}; L^w is the open w-neighbourhood of a line L. An instance is *w-degenerate on T* if ν(T∖L^w) < wν(T) for some line L ⊂ ℝⁿ, or if δ′ < w.

**Several copies of A.** P₁,…,P_m: ℝ^N → ℝⁿ affine, M′ ⊂ K′ relatively closed; for B ⊂ K put Q(B) := M′∪⋃_j(K′∩P_j^{−1}(B)); for A ∈ 𝒜 let A′ := K′∖Q(K∖A), and let C′ ⊂ (A′)_{δ′} for every A ∈ 𝒜. Then (1.2) says
(0.4) μ′(Q(K∖A)) ≤ β° := 1−μ′(C′)^{δ′} for all A ∈ 𝒜.

**Statements (prove or refute).**
(U1) The instances with N = 1 and uniform measures on intervals give (0.2), for every n ≥ 1.
(U2) Let n ≥ 2. For every w > 0 there is ε > 0 such that for every x ∈ T the set A₁ := A₀∖(T∩B(x,ε)) satisfies ν(K∖A₁) ≤ β for ALL instances that are not w-degenerate on T. (But |K∖A₁| > |B₀|.)
(U3) Let n ≥ 2. For every finite family of instances with several copies (any N, m, μ′, δ′) and almost every x ∈ Ω there is ε > 0 such that A₁ := A₀∖B(x,ε) satisfies μ′(Q(K∖A₁)) ≤ β° for all members of the family. (But |K∖A₁| > |B₀|.)
(U4) For n = 1 there is ONE instance whose inequality (0.3) excludes all sets A₁ = A₀∖(a set of positive measure).
