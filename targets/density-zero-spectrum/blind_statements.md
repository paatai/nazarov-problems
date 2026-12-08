# Blind reconstruction — statements only (target density-zero-spectrum, problem N161)

Allowed reading: `NOTE.md` §§1–5 (source, precise statement, known results, case split, false routes — NOT §6, the claim ledger); the published literature
(download to /tmp only; e.g. Nazarov–Olevskii, Olevskii–Ulanovskii, Amit–Olevskii, Benedicks, Nazarov's Turán-type inequality for exponential sums).
Forbidden: `constructor_A.md`, `code_A/`, NOTE §6, every audit file, `AUDIT.md`.

Notation. F̂(ξ) = ∫ F(x) e^{−2πixξ} dx; spec F = supp F̂. Uniform density D*(Q) = lim_{R→∞} sup_x |Q ∩ (x − R, x + R)|/(2R). The question (Nazarov–Olevskii):
is there F ∈ L²(ℝ), F ≠ 0, vanishing a.e. off a set S with |S| < ∞, whose spectrum has uniform density zero?
Riesz skeleton: W > 0, A_j ∈ ℕ, k_j > 0; Λ = {Σ_j m_j k_j : m finitely supported, |m_j| ≤ A_j}; r_J = Σ_{j<J} A_j k_j; C_J = ∏_{j<J}(2A_j + 1);
(S1) k_J > 4(r_J + W) for all J ≥ 1; (S2) C_J/k_J → 0. H_{Λ,W} := {F ∈ L²(ℝ): spec F ⊂ Λ + [−W, W]}.

## Claims to reconstruct (prove or refute each, with your own proof)

**D1 (indicators on separated skeletons).** Let W > 0 and Λ ⊂ ℝ with Λ ∪ (Λ + Λ) 4W-separated. If S ⊂ ℝ is measurable, |S| < ∞ and spec 1_S ⊂ Λ + [−W, W], then
|S| = 0. Moreover (with (S1)–(S2)) such Q = Λ + [−W, W] can have D*(Q) = 0, so indicators cannot answer the question with spectra of this form.

**D2 (fast lacunary spectra, all functions).** Let W > 0 and 0 = k_0 < k_1 < … with (L1) k_{j+1} ≥ 32(Σ_{i≤j} k_i + W) for all j ≥ 0, and
(L2) sup_J (k_J/(k_{J−1} + W)) e^{−TJ²} = ∞ for every T > 0 (e.g. k_J ≥ e^{J³} k_{J−1}). Let Λ = {0} ∪ {±k_j}. Then D*(Λ + [−W, W]) = 0, and no F ∈ L² ∖ {0}
vanishing a.e. off a set of finite measure has spec F ⊂ Λ + [−W, W].

**D3 (bounded total degree).** Fix d ≥ 1 and Λ^{[d]} = {Σ m_j k_j : Σ|m_j| ≤ d}. If k_{j+1} ≥ 32d(Σ_{i≤j} k_i + W) and sup_J (k_J/W_J) e^{−TJ^{2d}} = ∞ for every T > 0,
with W_J = d Σ_{i<J} k_i + W, then D*(Λ^{[d]} + [−W, W]) = 0 and no nonzero F ∈ L² vanishing off a set of finite measure has spectrum in Λ^{[d]} + [−W, W].

**D4 (no zero divisors; recurrence).** For a Riesz skeleton with (S1) and Q-independent k_j (so representations are unique and Λ + Λ is 4W-separated): if
F, G ∈ H_{Λ,W} and FG = 0 a.e., then F = 0 or G = 0. Consequently, if F ∈ H_{Λ,W} ∖ {0} vanishes a.e. off S, then |S ∩ (S − s)| > 0 and |S ∩ (s − S)| > 0 for
every s ∈ ℝ.

Decide each claim. Pay attention to: the passage between F̂ * F̂ (the spectrum of |F|² or of 1_S = 1_S²) and the separation hypotheses; the quantitative
Turán/Nazarov-type inequality you use for D2–D3 (state it exactly) and the role of (L2); measure-theoretic details (L² versus measures, convergence of
truncations); and whether "F vanishes off a set of finite measure" is used correctly.

## Output
Write `targets/density-zero-spectrum/blind_reconstruction.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE per claim,
with the key idea), then complete proofs or counterexamples. Code (if any) in `code_blind/` (single-threaded, < 1 MB). Numerics are evidence only.
