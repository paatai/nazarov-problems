# Blind reconstruction B — statements only (target semi-one-sided, problem N134, second pass)

Allowed reading: `NOTE.md` §§1–5, the FINAL paper `paper/semi-one-sided/main.tex` (verified first-pass results: you may cite them, in particular the reduction
"(L*) ⇒ Q5" and its mechanism, Proposition 8.1 there), Nazarov's 1994 paper (source under `data/src/P005/` or `data/pdf/`), published literature (download to /tmp
only). Forbidden: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, NOTE §6, every audit file, `AUDIT.md`, `blind_reconstruction.md`.

Notation. H² = H²(𝔻), 𝕋 = ℝ/ℤ with normalized measure m. For n ≥ 1: h = Σ_{j=1}^n a_j z^{k_j} + z^N B ∈ H², ‖h‖_2 ≤ 1, 0 ≤ k_1 < … < k_n < N, B ∈ H² ("head" of n
terms below N; c_N(h) = B(0)). Comb: for M ∈ ℕ, α ∈ ℝ, A_{M,α} := {e^{2πis}: cos 2π(Ms − α) > 0} (M arcs of length 1/(2M); for M = 1 an arc of length 1/2).
For f ∈ L²(ℝ): β_f(b) := min_{Σ⊂ℝ_−, |Σ|≤b} ∫_{ℝ_−∖Σ} |f̂|²; α^{(q)}_f(a) := inf{∫_{ℝ∖E} |f|² : E a union of at most q intervals, |E| ≤ a}.
Q5 (Nazarov): is there an absolute C with liminf e^{Cab}(α_f(a) + β_f(b)) = 0 ⇒ f ≡ 0, where α_f is α^{(q)}_f with no restriction on E?

## Claims to reconstruct (prove or refute each, with your own proof)

**S1 (combs).** If F ⊂ 𝕋 is measurable, |A_{M,α} ∖ F| = 0 for some M ≥ 1, α ∈ ℝ, and ∫_F |h|² dm ≤ ρ² ≤ 1, then |B(0)| ≤ √2 · 51200^n · ρ^{1/32} — for EVERY head
pattern (lacunary heads such as k_j = N − 2^j included), with constants independent of M.

**S2 (arcs of any length).** If F contains an arc of length ℓ ∈ (0, 1], then |B(0)| ≤ √2 (100 · 8^{m²})^n ρ^{1/(8m)} with m = ⌈6/ℓ²⌉.

**S3 (Q5 for interval concentration sets).** If f ∈ L²(ℝ), q ≥ 1, and e^{C a_k b_k}(α^{(q)}_f(a_k) + β_f(b_k)) → 0 along some a_k, b_k → ∞, with
C > 1024 log 51200 (≈ 1.11·10⁴) for q = 1, or C > 6144 q² log(100 · 8^{576 q⁴}) for general q, then f ≡ 0.

**S4 (radially decreasing majorant of |f|).** If |f(x)| ≤ Φ(|x − x_0|) a.e. for some x_0 and some non-increasing Φ ≥ 0 on [0, ∞), and
liminf_{a,b→∞} e^{Cab}(2∫_{a/2}^∞ Φ² + β_f(b)) = 0 with C > 1.12·10⁴, then f ≡ 0.

**S5 (limits of the weight method).** Let F ⊂ 𝕋 be such that the interior of 𝕋 ∖ F is dense. Fix n, N, the head positions and ρ, and let Φ be continuous on the closed
disc and holomorphic inside, the same for all admissible h. Then sup_h e^{sup_{|z|≤r_0} Re Φ} ‖e^{−Φ}h‖_2 ≥ 1 for every r_0 (sup over h admissible in (L*)).

Decide each claim; state every classical tool exactly (subharmonicity / weights e^{−Φ} with Re Φ controlled on F; Fejér kernels; Cauchy estimates; the
reduction (L*) ⇒ Q5 of the final paper and why it only needs (L*) for the sets F that actually occur). Also say whether S3 for q = 1 / S4 follows from classical
results (e.g. Paley–Wiener plus a Remez-type inequality) — give the argument or the reference if so.

## Output
Write `targets/semi-one-sided/blind_reconstruction_B.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE per claim, with the key
idea), then complete proofs or counterexamples. Code (if any) in `code_blindB/` (single-threaded, < 1 MB). Numerics are evidence only.
