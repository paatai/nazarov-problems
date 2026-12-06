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
- Agent: fresh subagent, 2026-12-06 02:58 PT. File: `blind_reconstruction.md`.
- Cumulant bound |κ_k| ≤ C_k[h]_α^{k−2}R^{−α(k−2)}σ² proved blind by a different mechanism (cumulant measure of the zero process, charge and
  dipole sum rules from Gaussian decay of log-potential cumulants, second-order Taylor remainders). Q2 VALID (method of moments). Q1 VALID
  (both proofs need a separate argument when Δh ∈ L², where Rσ stays bounded). L^p VALID (bounded h: σ → ∞ suffices; 2 < p < ∞ blind under
  σR^{−2/p} → ∞; the sharper liminf R^{−2/p}σ > 0 via Janson and the weak-L^p sharpness example verified only after reading). Not
  assessed: the weighted Kac–Rice step / Ursell decay (M1, M5–M6) of the constructor's route, and the Besov counterexample (Theorem Z).
- Verdict: **VALID** (cumulant bound, Q2, Q1, L^p).

## Conclusion (so far)
Verified (hostile VALID + blind VALID), 2026-12-06 04:35 PT: Theorem C (cumulant bound), Q2 YES (R^ασ → ∞ ⇒ normality for h ∈ C^α_0,
0 < α ≤ 1), Q1 YES (every compactly supported Lipschitz h ≢ 0 gives asymptotic normality), normality for bounded h with σ → ∞ and for
h ∈ L^p (2 < p < ∞) under σR^{−2/p} → ∞. Q3 items verified next (see below).

## Blind reconstruction of the Q3 items (level 1)
- Agent: fresh subagent, 2026-12-06 04:36 PT. File: `blind_reconstruction_2.md`.
- Z1 (weak-L^p sharpness): VALID — R^{−s} n̄(R,h) → ψ(0)Ξ in L² with Ξ the renormalized sum Σ_a |a|^{−s}; E|Ξ|^{2/s} = ∞, so the limit is not
  Gaussian (matches constructor A's Prop S; the "compound-Poisson" description must be dropped).
- Z2 (Besov B^α_{∞,∞} reading, every α ∈ (−1, 0)): VALID — same construction as Theorem Z (line singularity as variance floor + lacunary
  high-frequency bumps); simpler non-normality route via positive hole probability (an atom at 0) instead of Lemmas Z3–Z4.

## Final conclusion
All claims verified (hostile audit VALID + blind reconstructions VALID), 2026-12-06 04:55 PT: Q1 YES, Q2 YES, Q3 answered according to the
reading of "C^α, −1 < α < 0": L^p — normality holds; weak L^p — holds under R^{−2/p}σ → ∞ and this is sharp; Besov B^α_{∞,∞} — fails.

## Coordinator re-check of the verification scope (2026-12-06 04:45 PT)
On re-reading the two blind reports before the paper audits: three items used by the paper passed the hostile audit but were not
reconstructed blind — Lemma M (paper Theorem 1.5, the mixed cumulant bound; blind 1 proved the cumulant bound by a different route and
did not assess M1, M5–M6), the L^p statement with liminf R^{−2/p}σ > 0 (paper Theorem 1.3(a); blind 1 proved it blind only under
R^{−2/p}σ → ∞ and checked the liminf version after reading), and the positive weak-L^p statement (paper Theorem 1.3(b); blind 2 used it
only conditionally). Until a blind check returns, these three are **hostile-verified only**; the "Final conclusion" above is
qualified accordingly. Blind reconstruction (level 1) of (M), (Lp-a), (Lp-b) launched: `blind_reconstruction_3.md`.
Paper (paper/gef-normality/, 18 pp.) written; two paper audits launched, told to scrutinize these three proofs.

## Blind reconstruction of (M), (Lp-a), (Lp-b) (level 1)
- Agent: fresh subagent, launched 2026-12-06 04:44 PT; file `blind_reconstruction_3.md` (Phase 1 before reading the target files or the paper).
- (M) = paper Theorem 1.6 (PDF numbering) **VALID**: different routes to the log majorant, density comparison and Ursell decay, all correct.
- (Lp-a) = paper Theorem 1.4(a) **VALID** (same truncation height R^{2/p}). (Lp-b) = Theorem 1.4(b) **VALID**; the sharpness example 1.4(c) also checks.
- Fix: paper l. 154 credits "the Hölder argument" to NS CMP Claim 4.4, which only gives C_k‖h‖_∞^k A(spt h); the L^k refinement is the paper's own
  (and essential for (Lp-a)) — reword l. 154 and l. 156 (same as paper audit 1, item 1).

## Conclusion (all claims), 2026-12-06 05:37 PT
The qualification of the coordinator re-check is lifted: Lemma M, Theorem 1.4(a),(b) are now hostile + blind VALID ⇒ every claim of the paper is
**verified (passed hostile audit and blind reconstruction)**.

## Note on numbering (2026-12-06 05:43 PT)
The compiled paper (paper/gef-normality/main.pdf) numbers theorems one higher than this file: Lemma M = Theorem 1.6, the L^p theorem =
Theorem 1.4 (parts (a)–(c)), the Besov counterexample = Theorem 1.5. Paper audits: audit 1 PASS WITH MINOR REVISIONS (3 items), audit 2 PASS
WITH MINOR REVISIONS (2 items: the misattributed Hölder step at l. 154, shared with audit 1 and the blind check; §7.1 is a sketch). Reviser launched.
