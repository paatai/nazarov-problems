# Blind reconstruction — statements only (target dilation-lifting, problem N104)

Setting, notation and definitions: `NOTE.md` §§1–5 only — in particular §2: the core A_δ (Bobkov–Nazarov), κ-concave measures and Borell's
characterization, φ_κ(u) = (δu^κ + 1 − δ)^{1/κ} (φ₀(u) = u^δ), the theorems (LC) μ(A) ≥ μ(A_δ)^δ for log-concave μ and (K_κ) μ(A) ≥ φ_κ(μ(A_δ)) for
κ-concave μ, the model measures ν_κ, and the classes of derivations (Cyl), (Lin), (Push), (1D+). Do not read `NOTE.md` §§6–7, `constructor_A.md`,
any audit file or `code_A/`. Sources: Bobkov–Nazarov (`data/pdf/P051.txt`, `data/pdf/P051_bobkov.txt`); other literature with precise references
(download to /tmp, never into the repository).

## Claims to reconstruct (prove or refute each, with your own proof)

**C1 (cylinder liftings are exact).** Let P : ℝ^{n+m} → ℝⁿ be linear and surjective, K̃ ⊂ ℝ^{n+m} convex with P(K̃) = K, A ⊂ K Borel and
Ã = K̃ ∩ P^{−1}(A). Then Ã_δ = K̃ ∩ P^{−1}(A_δ), the core of Ã being computed in K̃.

**C2 (reduction across dimensions).** (a) For every log-concave ν with supporting convex set K̃ and its marginal μ = P_#ν, (LC) for (ν, Ã) is
literally the statement μ(A) ≥ μ(A_δ)^δ. (b) The sharp dimensional inequality (1.3), |A|^{1/N} ≥ δ|A_δ|^{1/N} + (1 − δ)|K|^{1/N} for all convex bodies
K ⊂ ℝ^N and every N, is equivalent to (K_{1/N}) for every 1/N-concave probability measure on ℝⁿ, for every n ≤ N.

**C3 (Jensen barrier for linear derivations).** Every derivation in the class (Lin) outputs a bound μ(A) ≥ L with L ≤ μ(A_δ)^δ (with equality
iff θ ↦ μ_θ(A_δ) is a.e. constant). Consequently, for κ ∈ (0,1] and every configuration with 0 < μ(A_δ) < 1 the output is strictly smaller than
φ_κ(μ(A_δ)); in particular no (Lin) derivation gives (1.3), and at the extremal configurations of (1.3) the output is strictly smaller than |A|/|K|.

**C4 (the gamma mixture is lossless at the model, κ < 0).** Let m > 0, κ = −1/m. Write V^{−(m+1)} = Γ(m+1)^{−1}∫₀^∞ s^m e^{−sV} ds. For the model ν_κ
(K = (0,∞), density ∝ V^{−(m+1)} with V(ξ) = 1 + ξ/m) the mixing measure is π = Gamma(m, 1), each instance of (LC) for the log-concave measures
∝ e^{−sV} applied to A = (a, ∞) is an equality, and the mixing step is an equality, so the mixture reproduces ν_κ(A) = φ_κ(ν_κ(A_δ)) exactly.

**C5 (the naive mixture lemma is false).** With m = 1 (κ = −1), V(x) = 1 + |x| on K = ℝ, δ = ½ and b = −2, in the notation of "Lemma M" in
`NOTE.md` §2 (ν_s ∝ e^{−sV}, G_s(b) = ν_s((b, ∞)), π(ds) ∝ s^m Z(s) ds with Z(s) = ∫ e^{−sV}, G(b) = ∫ G_s(b) π(ds)), one has
∫ G_s(b)^δ π(ds) = √2(π + 2)/8 < 10/11 = φ_κ(G(b)) (compute both sides exactly).
