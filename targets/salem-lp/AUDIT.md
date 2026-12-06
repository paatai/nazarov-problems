# AUDIT — target salem-lp (W001-Q4)

Constructor A reports that the question as posed (NOTE.md) has a negative answer that is ALREADY KNOWN: Bonami–Révész, arXiv:0707.3023
(Amer. J. Math. 131 (2009)), Proposition 9 and Remark 15. Possibly new partial results: (N1) failure persists with all consecutive gaps in
[N − r, N + r]; (N2) m-term arc-concentration bounds between π(2/π)^p m^{−(2−p)/2} and C_p m^{−α_p}.

## Hostile audit (+ literature)
- Launched 2026-12-06 09:39 PT (`audit_hostile.md`): first priority is to confirm whether Bonami–Révész solves W001-Q4 as posed. Pending.
- If confirmed, the openness record (catalog/openness/W001_unsolved_page.md, OPEN_STATUS.md, problems.yaml) must be corrected to SOLVED.

## Hostile audit (+ literature) — result (2026-12-06 10:17 PT)
- `audit_hostile.md`: W001-Q4 is SOLVED (negative answer) by A. Bonami, Sz. Gy. Révész, Amer. J. Math. 131 (2009), no. 4, 1065–1108,
  DOI 10.1353/ajm.0.0065, arXiv:0707.3023 (Theorem 7, Propositions 9–10, Remark 15): for 0 < p < 2, every arc length, every gap N and every
  c < 1 there is an idempotent with gaps > N putting a fraction ≥ c of ∫|f|^p on an arc. The constructor's construction is a rediscovery.
- (N1) VALID WITH FIXES but known in substance (follows from the known example); the auditor's own complementary bound for fixed r
  (∫_J|f|^p ≤ 2^{p+1} r(|J| + 2π/N)∫_T|f|^p) is unaudited. (N2) VALID (α₁ ≈ 6.5·10⁻⁴), new as far as we can tell, but weak; no blind
  reconstruction was run and it is not pursued.
- Records corrected: openness block W001-Q4 → SOLVED (with correction note), OPEN_STATUS.md regenerated, problems.yaml N232 → SOLVED with
  verified links (doi.org → Project MUSE 200; arXiv abs 200).
