# Blind statements B — dilation-transport (N105)

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_B.md` or any
audit of it. (You may read `NOTE.md` for definitions and the first-pass results that are already verified: `AUDIT.md` first pass.)

**Setting (n = 1).** μ is a κ-concave probability measure (−∞ < κ ≤ 1) with supporting open interval K ⊂ ℝ and density p > 0;
F(x) = μ((inf K, x)). δ ∈ (0,1), φ(u) = (δu^κ + 1 − δ)^{1/κ} (φ(u) = u^δ for κ = 0), χ(w) = 1 − φ(1 − w). For a Borel A ⊂ K,
A_δ = {x ∈ A : |A ∩ Δ| ≥ (1−δ)|Δ| for every interval Δ ⊂ K containing x}. Bobkov–Nazarov: μ(A) ≥ φ(μ(A_δ)).
For a relatively closed C ⊂ K with s = μ(C) ∈ (0,1) let F_C(x) = μ(C ∩ (inf K, x))/s and T(x) = F^{−1}(F_C(x)) for x ∈ C: the monotone
(Bourgain–Bobkov) transport plan pushing μ_C = μ(·∩C)/s to μ. Ray information (I2) for a set A ⊃ C, B = K∖A: for every x ∈ C and every
y ∈ K on the closed segment between x and T(x), y ≠ x, |B ∩ (min(x,y), max(x,y))| ≤ δ|x − y|.

**R1 (single-plan theorem).** If (I2) holds, then μ(A) ≥ φ(s).

**R2.** Consequently, for every κ-concave μ on an interval, every Borel A with μ(A_δ) > 0: μ(A) ≥ φ(μ(A_δ)), with the information used
coming only from the rays of the single plan T for C = the closed core of A (closure-type modification of A_δ of the same measure up to
null sets). (State precisely which core you use.)

**R3 (equality structure).** For κ < 1, if μ(A) = φ(s) in R1 then K∖C has at most two components.

**R4 (n = 2, Knothe plan).** Let K ⊂ ℝ² be convex with vertical fibres (b(x₁), t(x₁)), x₁ ∈ I, μ κ-concave on K (κ ≤ 1/2) with
continuous density p > 0, C = {x ∈ K : x₂ ≥ h(x₁)} with b < h < t, h locally Lipschitz, s = μ(C) ∈ (0,1), and T = (T₁(x₁), T₂(x₁,x₂)) the
Knothe map μ_C → μ. Let Φ(x₁,λ) = (1−λ)(x₁,h(x₁)) + λ T(x₁,h(x₁)), λ ∈ [0,1] (the boundary rays). Assume (a) Φ is a C¹ diffeomorphism of
I × (0,1) onto K∖C up to a null set and λ∘Φ^{−1} decreases in x₂ along every vertical segment of K∖C; (b) for a.e. x₁ the density
ρ_{x₁}(λ) = p(Φ(x₁,λ))|det DΦ(x₁,λ)| is nondecreasing in λ. If B ⊂ K∖C is measurable and |B ∩ [x,T(x)]|₁ ≤ δ|x − T(x)| for every boundary
point x = (x₁,h(x₁)), then μ(B) ≤ 1 − φ(s).

**R5 (ℝ^n via the L¹-optimal plan).** Let μ be κ-concave on ℝ^n with smooth positive density on an open convex support and finite first
moment (state precisely the hypotheses you need for Klartag's needle decomposition, Mem. AMS 2017, Thm 1.2). Let C be closed with
μ(C) = s ∈ (0,1), and T a Monge (cost |x−y|) optimal plan from μ_C to μ, monotone along each transport ray. If the analogue of (I2) holds
along the transport segments of T, then μ(A) ≥ φ(s). Decide whether this yields the sharp Bobkov–Nazarov inequality in ℝ^n for general
κ-concave μ and Borel A (which approximation steps are needed, and do they go through?).

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis.
