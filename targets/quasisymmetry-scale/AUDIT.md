# AUDIT — target quasisymmetry-scale (P034-Q3, problem N083)

## Claims under audit (constructor A, finished 2026-12-07 15:07 PT; `constructor_A.md`)
- Theorem A: question (b) YES — for every c < j_{0,1} ≈ 2.405 and large n, a spherical harmonic u_n vanishing at the north pole with positive set
  covering at most 17/log n ≤ 35/log λ_n of the cap of radius c/n (NPS's transplanted example; new estimate via an exact transmutation formula with
  polynomial kernel and a contour avoiding the region where the NPS function is huge).
- Proposition B, Corollary B′: no harmonic is ≤ 0 on a cap of radius > ϑ_{n,1} (≤ j_{0,1}λ^{−1/2}); thin-vein sign patterns impossible beyond 2ϑ_{n,1} + w/2.
- Lemma 6.1: beyond the wavelength the centring at a zero costs a factor 2 in radius and 4 in the constant.
- Open: question (a) for c ≥ j_{0,1} and r√λ → ∞ (missing lemma V / L_K: NPS-type entire functions approximating a function holomorphic on a slit disc
  outside a thin half-strip — would give every c < π).

## Launched (2026-12-07 15:07 PT)
- Hostile audit (all claims + literature): bc-4a01d76d… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: Q1 = Theorem A, Q2 = Prop. B + Cor. B′, Q3 = Lemma 6.1): bc-b7b870e6… → `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-b7b870e6…, `blind_reconstruction.md`), finished 2026-12-07 15:46 PT — recorded by the coordinator
From `blind_statements.md`, `NOTE.md` §§1–3 and the NPS source only, own proofs. **Q1, Q2 VALID WITH FIXES; Q3 INVALID as written, corrected version VALID**:
- Q1 (Theorem A): as written in the blind statement, vacuous (u_n ≡ 0) or, with u_n ≢ 0, false for ALL r ≤ c/n at once (ratio → ½ as r → 0 at a regular
  zero). Proved instead: for each r ≤ c/n there is a nonzero u_{n,r} vanishing exactly at 𝐧 with ratio ≤ 3/log n; one u covers [c/(8n), c/n] within
  17/log n. Hence **question (b) is YES for every c < j_{0,1}** (bending the path of a polynomial-kernel transplantation formula; c < j_{0,1} keeps the
  background −P_n below −J_0(c)/2).
- Q2 (Proposition B, Corollary B′): both assertions hold, in fact ϑ_{n,1} < j_{0,1}/(n + ½); the strip consequence needs r ≤ π/2 (fails for caps larger
  than a hemisphere).
- Q3 (Lemma 6.1): the blind statement had the radii swapped and is false (zonal counterexample for every n); the corrected version — ratio on B(x, 2s)
  ≤ ε ⇒ some zero y with ratio(B(y, s)) ≤ 4ε — is proved.
Coordinator's check: the Q1 and Q3 problems are transcription errors of the blind statements. `constructor_A.md` Lemma 6.1 is exactly the corrected
version (ratio(f, B(x, 2s)) ≤ δ < ¼ ⇒ a zero y ∈ B(x, s) with ratio(f, B(y, s)) ≤ 4δ), and the constructor's ledger (`NOTE.md` C2) states Theorem A with
"u_n depending on r". The genuine fix to the constructor's text: Corollary B′ needs r ≤ π/2.
Status: Q1–Q3 blind-verified in the constructor's (corrected) form; hostile audit (bc-4a01d76d…) running.

