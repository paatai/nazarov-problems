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
Status: blind passed (with the β > 0 fix for Prop. 8); hostile audit (bc-41c45f01…) running.

