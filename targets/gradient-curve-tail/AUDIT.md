# AUDIT — target gradient-curve-tail (P037-Q2)

Claims (constructor_A.md): [proved] P(τ_z > t) = e^{−2t}; Palm formula and sink-depth tail ≤ 14620 e^{−2K}; Theorem 1 P(ℓ_z > R) ≤ C R e^{−2R}
(window 2R − log R − C ≤ Λ(R) ≤ C R^{8/5}); reduction and tentacle lemma. [conditional on Lemma RS] Λ(R) ≤ C R^{3/2}(log R)^{1/4}.
Conjecture Λ(R) = R^{3/2+o(1)}. Exact order open.

## Hostile audit (+ literature)
- Launched 2026-12-06 10:00 PT (`audit_hostile.md`). Pending.

## Blind reconstruction (level 1)
- Agent: fresh subagent; file `blind_reconstruction.md` (Phase 1 before reading constructor_A.md).
- (T) **VALID**: P(τ_z > t) = e^{−2t} exactly for the flow Ż = −∇U (NSV's and our paper's convention; e^{−2κt} for Ż = −κ∇U), via Liouville
  (backward-flow Jacobian e^{−2t}) and the Z[i] mass-transport lemma of our gef-basins paper; the constructor's proof (different transport,
  uses area π) also correct.
- (L) **VALID**: own proof with C = 1 + e + 4e² < 34 (different route); the constructor's C ≤ 1.1·10⁵ checks step by step; far from sharp.
- Numerics (2·10⁶ samples): τ ~ Exp(2), E ℓ = π/4, P(ℓ > 3) ≈ 6·10⁻⁶ (vs the bound 3e^{−6} ≈ 7·10⁻³).

## Hostile audit (+ literature) — finished 2026-12-06 10:32 PT (`audit_hostile.md`)
- No fatal error. (T) Lemmas 2.1–2.2, P(τ_z > t) = e^{−2t}: VALID, KNOWN (NSV §12.2 state it). Lemmas 2.3–2.5, Cor 2.6: VALID (KNOWN
  ingredients). Lemma 2.7 (P(Dep(a_0) > K) ≤ 14620 e^{−2K}): VALID. **Theorem 1 (P(ℓ_z > R) ≤ C R e^{−2R}): VALID WITH FIXES F1–F3**;
  window 2R − log R − C ≤ Λ(R) ≤ C R^{8/5} VALID (lower side new as far as we can tell). Proposition 3, Lemma 5.1, Proposition 5.2: VALID WITH
  minor FIXES. Remark (b) of Theorem 1 is FALSE: the auditor proves Lemma I (τ_0 ~ Exp(2) independent of the environment seen from the sink)
  and **Theorem 1′: P(ℓ_z > R) ≤ C R⁴ e^{−4R}**, hence Λ(R) ≥ 4R − 4 log R − C; also E ℓ_0 = π/4 (KNOWN by analogy, HPZ).
## Verdict (2026-12-06 10:58 PT)
- **VERIFIED (hostile + blind):** (T) and Theorem 1 (L) with fixes F1–F3, and the window 2R − log R − C ≤ Λ(R).
- **Auditor's own claims (Lemma I, Theorem 1′, E ℓ_0 = π/4): need an independent blind check** — launched 10:58 PT.

## Second blind reconstruction (level 2) — finished 2026-12-06 11:21 PT (`blind_reconstruction_2.md`)
- (I) Lemma I (τ_0 ~ Exp(2) independent of the environment seen from the sink): VALID (in fact, given the sink environment, the origin is uniform
  in its basin).
- (L4) Theorem 1′ (P(ℓ_z > R) ≤ C R⁴ e^{−4R}): VALID WITH FIXES, conditional on a Palm depth tail of type (2.7); the reconstructor used its own
  depth functional because NOTE.md does not define Dep. With the constructor's Dep (cone-radius definition, constructor_A §2), the energy bound
  is Lemma 2.4(iv) and the depth tail is Lemma 2.7, both VALID in the hostile audit and checked step by step in blind reconstruction 1.
  (The reconstructor's sharper C R^{3/2} e^{−4R} is its own claim, not verified.)
- (E) E ℓ_0 = π/4: VALID (KNOWN by analogy, HPZ).
## Verdict update (2026-12-06 11:25 PT)
- **VERIFIED (hostile + blind):** Theorem 1′ — P(ℓ_z > R) ≤ C R⁴ e^{−4R}, so 4R − 4 log R − C ≤ Λ(R) ≤ C R^{8/5}; Lemma I; E ℓ_0 = π/4 (known by
  analogy). Required fix: define Dep explicitly (constructor's cone-radius definition) wherever Theorem 1′ is stated.
## Lemma 4.7 of the paper (depth lower bound) — blind check (level 1), finished 2026-12-06 14:51 PT (`blind_reconstruction_3.md`)
- P{Dep(a_0) > K} ≥ e^{−2K}/600 for K ≥ 9: **VALID** (independent proof: |g| ≤ 1.605 s² on |z| = ρ(0), so Dep ≥ 2 log(1/s) − 0.473, giving
  ≥ e^{−2K}/347; its own upper bound ≤ 1010 e^{−2K} is consistent with 14620; Monte Carlo ≈ 5.3 e^{−2K}). With paper audit 1's full check: VERIFIED.
