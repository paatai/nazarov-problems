# AUDIT — target gef-normality (P064-Q1, P064-Q2, P064-Q3)

Claims (constructor_A.md): Lemma M (joint cumulants of log|F*| and the zero counting measure bounded by L^k norms); Theorem C
(|κ_k(n(R,h))| ≤ C_k [h]_α^{k−2} R^{−α(k−2)} σ², h ∈ C^α_0, 0 < α ≤ 1) ⇒ Q2 YES (R^ασ → ∞ ⇒ asymptotic normality), Q1 YES (every compactly
supported Lipschitz h ≢ 0 is normal); Q3 by reading: L^p (true, ε = 0), weak L^p (true iff-type sharp condition R^{−2/p}σ → ∞; |x|^{−s}ψ
not normal), Besov B^α_{∞,∞} (false; oscillating bumps + line singularity).

## Hostile audit (+ literature)
- Agent: fresh subagent, 2026-12-06 02:58 PT. File: `audit_hostile.md`.
- (a) Kac–Rice with logarithmic weights: the weighted Rice theorem applies after truncating the weights; limit by dominated convergence;
  closed-form check (one potential point, one zero) matches the known two-point function to 40 digits.
- (b) Nazarov–Sodin CMP 2012 Claim 3.3 holds for arbitrary points and coefficients, so mixed potential/zero configurations are a special
  case.
- Theorem C exponents, moment and Janson steps, variance formula, Prop S, Besov counterexample: all check; Theorem Z refutes only the
  Hölder–Zygmund reading of Q3.
- Verdict: **VALID** (all claims; no fixes needed).
- Literature: Q1, Q2, Q3 (all three readings) and Lemma M NEW AS FAR AS WE CAN TELL (closest: Krishnapur–Yogeshwaran 2026, which still
  needs NS's power margin).

## Blind reconstruction (level 1)
- Pending (`blind_reconstruction.md`).
