# AUDIT — target abn-constant (P005-Q1)

Claims (constructor_A.md): (AB1) for intervals E, Σ with L = |E||Σ| ≥ 4/π: e^{πL}/(5πL) ≤ C(E,Σ) ≤ 39(1+πL/2)e^{πL}; hence Nazarov's
conjectured C ≤ A_δ e^{(π/2+δ)|E||Σ|} is false (also for C′). (AB3, unconditional) if one of the sets is an interval, C ≤ A_δ e^{(2π+δ)|E||Σ|}.

## Blind reconstruction (level 1)
- Agent: fresh subagent, 2026-12-06 00:12 PT. File: `blind_reconstruction.md`.
- Phase 1 (independent): C ≥ e^{πT}/(18T) for intervals (refutes π/2); C′ ≤ e^{πT} hence C ≤ 2e^{πT} + 3/2 for intervals (no (1+T)
  factor); one-interval case with exponent π²/2 + δ by a citation-free proof (better than 2π).
- Phase 2: constructor's constants checked line by line (1/(5π) below, 39(1+πT/2)e^{πT} above), consistent with numerics; the 2π+η proof
  is correct, and its citation (Erdélyi, arXiv:1809.07466, Thm 2.3) matches the source.
- Verdict: **VALID** for C1 (refutation), C2 (interval bounds), C3 (one-interval 2π+η). The reconstructor's own improvements
  (C ≤ 2e^{πT}+3/2; exponent π²/2+δ) are NOT yet audited.

## Hostile audit
- Agent: fresh subagent, 2026-12-06 00:12 PT. File: `audit_hostile.md`.
- AB1: **VALID** (two-projection identity, scaling c = (π/2)|E||Σ|, Kaiser–Bessel bound, harmonic-measure bound all re-derived;
  mpmath numerics confirm all constants for c ∈ [1, 50]; the refuted inequality also appears in the published 1993 paper).
  NOVELTY/FOLKLORE RISK: HIGH — follows from Nazarov's own angle formulas + Fuchs (1964); Kulikov (arXiv:2603.07407) already points out
  the factor-of-two gap. Present as a remark.
- AB3 (unconditional, exponent 2π+η when one set is an interval): **VALID WITH FIXES** (correct whichever set is the interval; Erdélyi's
  theorem quoted exactly). Main fix/observation: the exponent π+η (stated as conditional on an unrefereed preprint) is in fact
  unconditional by Tikhonov–Yuditskii (Constr. Approx. 2020) and sharp. Novelty: nothing below Nazarov's 10.59 found in the literature;
  folklore risk moderate-to-high for 2π, moderate for π.

## Conclusion
- AB1: hostile VALID + blind VALID ⇒ **verified (passed hostile audit and blind reconstruction)**, 2026-12-06 00:55 PT — to be presented
  as a remark (high folklore risk; cf. Kulikov 2026).
- AB3 (2π): hostile VALID WITH FIXES + blind VALID ⇒ **verified**, 2026-12-06 00:55 PT.
- AB3′ (sharp π when one set is an interval, via Tikhonov–Yuditskii 2020): **claimed, audit pending** (separate verification launched).

---

# Claim AB3′ (constructor_A2.md): sharp exponent π when one of the sets is an interval
Statement: if E has finite measure and Σ is an interval (or E an interval, Σ arbitrary), then for every η > 0,
C(E,Σ) ≤ (2π/η + 3/2) e^{(π+η)|E||Σ|} (and C′ ≤ δ^{−1}cosh²(π(1+δ)T/2)); the exponent π is sharp. Uses Tikhonov–Yuditskii, "Sharp
Remez inequality", Constr. Approx. 52 (2020) 233–246, arXiv:1809.09726.

## Blind reconstruction (level 1)
- Agent: fresh subagent, 2026-12-06 01:31 PT. File: `blind_reconstruction_2.md`.
- Phase 1: periodizing TY Thm 1.1 gives a sharp Remez bound for entire functions of exponential type τ (|g| ≤ 1 off a set of measure s ⇒
  sup|g| ≤ cosh(τs/2)); Chebyshev on the level set {|P_Σ f| > t} gives C ≤ 8 + 4e^π x e^{πx} (x = |E||Σ|), A_η = 8 + 4e^{π−1}/η;
  symmetry C(E,Σ) = C(Σ,−E) gives the other case; lower bound C ≥ e^{πx}/(356√x) for intervals (x ≥ 1) via a test function built from
  cos(τ′√(z²−b²)) — sharpness confirmed independently.
- Phase 2: constructor_A2 Theorem 3 uses the same method on the Fourier side with better constants; no gaps; second proof has one harmless
  sign typo. Verdict: **VALID**.

## Hostile audit
- Agent: fresh subagent, 2026-12-06 01:31 PT. File: `audit_hostile_2.md`.
- Theorem 3 (incl. the symmetric case), Lemma 2, Corollary 2a, Theorem 4 with Corollary 4a, the normalizations, and the blind
  reconstructor's Theorems A and D: all **VALID**, no gaps. Tikhonov–Yuditskii Theorems 1.1 and 1.2 quoted exactly and applied only to
  genuine polynomials on the circle. Numerics (unions of intervals both orientations; 40-digit interval cases; inner steps; adversarial
  Remez searches): no violation; computed C, C′ stay below 44% of the bounds.
- LITERATURE FIX: Reznikov (2010) already gives the sharp two-interval asymptotics with exponent π — so AB1 is ESSENTIALLY KNOWN (to be
  credited, not claimed). AB3′ appears unpublished but is a short corollary of Tikhonov–Yuditskii (folklore risk moderate-to-high; high
  for Corollary 2a, the sharp Remez inequality for entire functions).

## Conclusion for AB3′
Hostile VALID + blind VALID ⇒ **verified (passed hostile audit and blind reconstruction)**, 2026-12-06 02:05 PT. Presentation: AB1
credited to Reznikov 2010 / Fuchs 1964 / Slepian 1965 (refutes the π/2 constant conjectured in Nazarov 1993); AB3′ presented as a short
corollary of Tikhonov–Yuditskii 2020 (sharp exponent π when one set is an interval).
