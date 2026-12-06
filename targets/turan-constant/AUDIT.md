# AUDIT — target turan-constant (P004-Q5)

Claims (constructor_A.md; question open in general, 4 ≤ A_∞ ≤ 2e): A_2 = 2; Theorem A (sharp constant 4 when Λ|I| = o(n), with explicit
error factor, uniform in r; sharp growth rate 2r − 1 + 2√(r² − r) for fixed r); Theorem B (exact conjecture M_n(r) = T_{n−1}(2r−1) near the
polynomial limit, with second-order deficit); a single far frequency costs nothing extra.

## Hostile audit (+ literature)
- Launched 2026-12-06 09:44 PT (`audit_hostile.md`). Pending.

## Blind reconstruction (level 1)
- Launched 2026-12-06 09:44 PT (`blind_reconstruction.md`). Pending.

## Hostile audit (+ literature) — finished 2026-12-06 10:33 PT (`audit_hostile.md`)
- VALID: TC1 (M_2(r) = 2r − 1, A_2 = 2), Theorem A and Corollary A1 (lim_{κ→0} A_∞(κ) = 4), Theorem A′ (sharp growth rate ρ(r)), Proposition 6.1.
  VALID WITH FIXES (minor): Theorem B (F1 lower-bound argument or [numerical] tag; F2 explicit). All NEW AS FAR AS WE CAN TELL.
- **INVALID: the exact conjecture S3 (EC), M_n(r) = T_{n−1}(2r − 1), is false for every n ≥ 3** (certified counterexample n = 3, r = 1.025;
  n = 4, 5; analytic Proposition H for 1 < r < 1 + 0.08(n − 1)^{-6}). S3 was only conjectural ("open, supported") in the ledger, so no claimed
  result is affected; Proposition H is the auditor's own claim and needs an independent check before it is claimed.
- Blind reconstruction: running.

## Blind reconstruction (level 1) — finished 2026-12-06 12:39 PT (`blind_reconstruction.md`)
- (A2) TC1, M_2(r) = 2r − 1 (approached only as Λ|I| → 0 with J at an end of I; strictly smaller for every Λ > 0): **VALID**.
- (TA) Theorem A: **VALID** (stronger bound by a different route). Fix: the constructor's self-contained proof covers θ ≤ 1/2 only; θ ∈ (1/2, 1]
  needs a one-line appeal to Turán's lemma.
- Consequence: lim_{κ→0} A_∞(κ) = 4, optimal: **VALID**; for fixed r the limit is (1 + √(1 − 1/r))² < 4 (this is Theorem A′ normalised by r).
- Citation to fix: 'Turán's 2e' — the classical statement gives 4e for every n; A_∞ ≤ 2e is the asymptotic consequence of the first form of
  Turán's discrete inequality (n^{1/(n−1)} → 1). State it that way.
## Verdict (2026-12-06 12:40 PT)
- **VERIFIED (hostile + blind):** TC1 (A_2 = 2), Theorem A and Corollary A1 (lim_{κ→0} A_∞(κ) = 4 in the polynomial-like regime Λ|I| ≤ κ(n−1)),
  Theorem A′ (sharp growth rate for each fixed ratio).
- Hostile only, blind check launched 12:41 PT: Theorem B (local exactness), Proposition 6.1 (far outlier), and the auditor's Proposition H
  (EC fails for every n ≥ 3 near r = 1).
- 2026-12-06 12:52 PT: constructor applied the audit fixes (EC marked FALSE; Theorem B with lower bound F1, active-frequency ε_0 F2, O(σ⁴) remainder
  F3; Theorem A Turán remark for θ ∈ (1/2, 1]; Turán sources: Nazarov 1993 §1.1, Turán 1953 Satz VII (exponent n) — the asymptotic A_∞ ≤ 2e needs
  the (n−1)-exponent forms, book pages unverified, so the README states the classical 4 ≤ A_∞ ≤ 4e).

## Blind check 2 (level 1) of Theorem B, Proposition 6.1, Proposition H — finished 2026-12-06 13:14 PT (`blind_reconstruction_2.md`)
- (B) Theorem B (V(λ;x) ≤ T_{n−1}(x) − γ_n(x)σ² + O(σ³), γ_n(x) = x(x²−1)U_{n−2}(x)/(2n(n+1)); EC near the polynomial limit): **VALID**
  (both directions; numerics n = 3, 4, 5 match γ_n; the error is in fact O(σ⁴)).
- (H) Proposition H: **VALID WITH FIXES** — sup_{[−1,1]}|p_h| ≤ 1 is proved for all h ≤ 10⁻², but 1 + (3/4)h^{2/3} > T_2(1+h) holds only for
  h < 0.0065277 (fails at h = 10⁻²): restrict h accordingly. The linear term must be read as a limit of the frequencies 0, ε. The range
  1 < r < 1 + 0.08(n−1)^{−6} for n ≥ 3 is correct. So EC is false for every n ≥ 3.
- (P61) Proposition 6.1: **VALID WITH FIXES** — the correct statement is sup_I|p| ≤ B·sup_J|p| + (B+1)|c| (B the (n−1)-term bound; attained in an
  explicit example); 'costs nothing' taken literally is false; |c| ≤ sup_J|p| already holds once ω|J| ≥ 2(n−1)π.
- Disclosure: the reconstructor glimpsed lines past NOTE §3 once (claim statements only, which the prompt gave anyway) and did not use them;
  blindness judged intact.
## Verdict (2026-12-06 13:15 PT): all turan-constant statements VERIFIED (Theorem B; Proposition 6.1 in the corrected form; Proposition H with the
   corrected range of h — EC false for every n ≥ 3), in addition to TC1, Theorem A, Corollary A1, Theorem A′.
- 2026-12-06 14:59 PT (paper audits): the classical sharp power-sum constant (Dancs 1958; Makai, de Bruijn 1959–60) gives A_n < 2e for all n,
  A_3 = 2√2, and e(4r)^{n−1} for |I| ≤ 2|J|; so the classical range is 4 ≤ A_∞ ≤ 2e and the constant 4 is classical for ratios ≤ 2. Our verified
  results stand; the novelty statements are being adjusted in the paper (n = 2 may follow from the classical constant).
