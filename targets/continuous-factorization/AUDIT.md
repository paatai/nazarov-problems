# AUDIT — continuous-factorization (P131-Q2 / N215)

## Claims under audit (constructor A, finished 2026-12-08 09:38 PT; `constructor_A.md`)
Model (W): white-in-time Gaussian noise mollified in space, d ≥ 3, whole open L² region. Theorem 1 (tilted factorization for every endpoint, error
C_F(t−s)^{−(d−2)/(d+2)}, via shear invariance); Theorem 2 (HKLN form for every σ < 1 with rate θ(σ) = min{(d−2)/(d+2), (1−σ)(d−2)/(2(d−1))}, and the full
sub-ballistic statement); Proposition 8 (sharpness along ballistic rays). Supporting: Lemmas 1–5, Cor. 5′, Props 6–7. Open: model (C) with time correlations
(shear invariance fails; annealed kernel needed); weak disorder beyond L².

## Launched (2026-12-08 09:40 PT)
- Hostile audit (all claims + scope + literature): bc-41c45f01… → `audit_hostile.md`.
- Blind reconstruction, level 1 (M1 = Thm 1, M2 = Thm 2, M3 = Prop. 8): bc-96fad223… → `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-96fad223…, `blind_reconstruction.md`), finished 2026-12-08 09:59 PT — recorded by the coordinator
M1 (Theorem 1) **VALID** (exponent (d−2)/(d+2); uniform in x, y; for all t−s ≥ 1 with a larger constant). M2 (Theorem 2) **VALID with a better exponent**:
⟨|δ|⟩ ≤ C_F(t−s)^{−(d−2)/(d+2)} + C(|y−x|/(t−s))^{(d−2)/d} (R even removes the first-order Girsanov term), hence θ(σ) = min{(d−2)/(d+2), (1−σ)(d−2)/d}; the
claimed exponent also follows; the ε-limit statement holds. M3 (Proposition 8) **VALID for β ≠ 0** (at β = 0, δ ≡ 0: add β > 0 to the statement); along each
ray ⟨|δ|⟩ → c_∞(v) > 0 at rate (t−s)^{−(d−2)/(d+2)}, uniformly in v. Numerics (d = 3) agree (evidence only).
Status: blind passed (with the β > 0 fix for Prop. 8).

## Hostile audit (bc-41c45f01…, `audit_hostile.md`), finished 2026-12-08 10:03 PT — recorded by the coordinator
**Overall VALID WITH FIXES** (one trivial fix). Proposition 6, Theorems 1 and 2 VALID (every chaos computation, interchange, L²/L¹ step and the choice
τ = (t−s)^{4/(d+2)} checked); Proposition 8 VALID WITH FIXES (needs β ≠ 0); all lemmas, Corollary 5′, Proposition 7 VALID. Scope: faithful — model (W) is Kifer's
continuous setting; this answers the question for white-in-time Gaussian fields in the open L² region; time-correlated fields, non-Gaussian fields and weak
disorder beyond L² remain open. Novelty: INCREMENTAL — Cosco–Nakajima–Nakashima (SPA 2022, arXiv:2005.12689, Thm B.1, Rem. B.2) already give the factorization with
a rate for σ < 3/4 in model (W) (the constructor's and the openness block's novelty statements were wrong on this point); shear invariance known (Comets–Cosco
survey; CNN (4.16)); Shmalo (Dec 2026 preprint) uses the same shear + Cameron–Martin route for the Poisson environment without rates. New as far as we can tell:
rates for 3/4 ≤ σ < 1 and the full sub-ballistic statement in model (W), the Prop. 6 exponent, Proposition 8.

## Coordinator's verdict (2026-12-08 10:03 PT)
**VERIFIED (hostile audit + blind reconstruction): Theorem 1** (tilted factorization, every endpoint, error C(t−s)^{−(d−2)/(d+2)}), **Theorem 2** (HKLN form for every
σ < 1 with a polynomial rate — the blind reconstruction even gives θ(σ) = min{(d−2)/(d+2), (1−σ)(d−2)/d}; the full sub-ballistic statement), **Proposition 8**
(β > 0: sharpness along ballistic rays), Propositions 6, 7, Lemmas 1–5. Credits: Cosco–Nakajima–Nakashima 2022 for σ < 3/4; shear invariance known; Shmalo 2026
(Poisson, no rates). The literature status of N215 is corrected to PARTIALLY SOLVED. **N215 PARTIAL (modest)**: for white-in-time Gaussian fields in the L² region the
question is now answered for every σ < 1; time-correlated fields and the region beyond L² remain open.

