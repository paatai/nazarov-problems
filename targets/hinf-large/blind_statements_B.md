# Blind reconstruction B — statements only (target hinf-large, problem N140, second pass: the exponent)

Allowed reading: `NOTE.md` §§1–5; the FINAL paper `paper/hinf-large/main.tex` (verified first pass: H^∞ is large in H² with C(β) < 143β^{−4}; you may cite its
lemmas — the partial minimization over the anti-analytic part, the splitting identity, sign maximization, the weak-limit argument — and must say exactly which);
published literature (download to /tmp only). Forbidden: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, NOTE §6, every audit file, `AUDIT.md`,
`blind_reconstruction.md`, `blind_statements.md`.

Notation (as in the paper). ψ_j ∈ H², (B_ℝ) ‖Σ c_j ψ_j‖_2 ≤ (Σ c_j²)^{1/2} for real finitely supported c; ‖ψ‖_* = sup{|⟨f, ψ⟩| : f ∈ H^∞, ‖f‖_∞ ≤ 1}; (N_β) ‖ψ_j‖_* ≥ β.
C_*(β) = the best uniform constant in "for every positive (a_j) with Σ a_j² = 1 there is F ∈ H^∞, ‖F‖_∞ ≤ C, |⟨F, ψ_j⟩| ≥ a_j"; C_*^{Re}(β) the same with
|Re⟨F, ψ_j⟩| ≥ a_j. Known: 1.144/β ≤ C_*(β) ≤ C_*^{Re}(β) < 143 β^{−4}.

## Claims to reconstruct (prove or refute each, with your own proof)

**E1 (exponent 2).** Under (B_ℝ) and (N_β), for every positive (a_j) with Σ a_j² = 1 there is F ∈ H^∞ with |Re⟨F, ψ_j⟩| ≥ a_j for all j and ‖F‖_∞ ≤ K β^{−2},
with an absolute constant K (the claim: K = 27.09, or 24.19 with an optimized parameter). Hence C_*(β) ≤ C_*^{Re}(β) ≲ β^{−2}.
(Orientation only, you may use any method: the claimed proof keeps the paper's scheme — minimize a smooth convex functional ∫φ(g) over the anti-analytic
part, then bound a second-order (Bregman) term from below — but (i) derives a NEW weak-L² tail bound for the partial minimizers by testing their
Euler–Lagrange equation against a suitable bounded analytic function, and (ii) replaces φ′ = arctan by a functional with φ″(r) = (1 + r²/s²)^{−α}, ½ < α < 1,
whose weight is integrable against those tails.)

**E2 (non-uniform version).** Under (B_ℝ) alone, for a_j ≥ 0 with Σ a_j² ≤ 1 there is F ∈ H^∞ with ‖F‖_∞ ≤ K′ (absolute) and |Re⟨F, ψ_j⟩| ≥ c a_j ‖ψ_j‖_*² for every
j (claim: K′ = 13.543 and c = 1/2).

**E3 (the disc algebra).** E1 holds with F in the disc algebra A (any constant larger than the one in E1).

**E4 (sharpness of the real-part form).** For 0 < β ≤ √3/2 and n = ⌊3/(2β²)⌋, the system ψ_j = (2/n)^{1/2}(cos α_j + z sin α_j), α_j = πj/n (1 ≤ j ≤ n),
satisfies (B_ℝ) and (N_β), and for a_j = n^{−1/2} every F ∈ H^∞ with |Re⟨F, ψ_j⟩| ≥ a_j has ‖F‖_∞ ≥ 1/(√2 sin(π/(2n))) ≥ 0.675 β^{−2} − 0.451. Hence
C_*^{Re}(β) ≍ β^{−2}.

Decide each claim. Pay attention to: complex vs real structure; the exact bounded analytic test functions used (are they analytic and bounded, with the
claimed norms?); uniformity in λ → 0 and the weak limits; the constants. If E1 is false, give a counterexample; if you cannot complete a proof, say exactly which
step is missing.

## Output
Write `targets/hinf-large/blind_reconstruction_B.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE per claim, with the key
idea), then complete proofs or counterexamples. Code (if any) in `code_blindB/` (single-threaded, < 1 MB). Numerics are evidence only.
