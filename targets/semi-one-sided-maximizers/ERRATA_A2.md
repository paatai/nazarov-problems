Curated by Paata Ivanisvili

# Errata to constructor_A2.md (semi-one-sided-maximizers)

Written by the recorder, Tuesday 22 December 2026, 13:03 PT, from `audit_hostile_A2.md`, Section 5. `constructor_A2.md` is frozen (md5 1f855cd8f7175a50efd41a9535328387) and is not changed. No proof is affected.

- **H1 (important). (S-min) for every measure is false.** K = {2,3}, masses 190 at the two points of 𝕋 with real part 1/20: |v|² = 221 395 627.3… at both atoms, Ψ_2(‖v‖²) < 220 304 111 (rational arithmetic; `blind_reconstruction_A2.md`, 2.2; recomputed in `code_audit_A2/smin_exact.py`). Other examples: `audit_hostile_A2.md`, Section 2; `targets/semi-one-sided-5/blind_reconstruction_A.md`, 8.1. It fails for every K = {2,…,n}, n ≥ 3 (`blind_reconstruction_A2.md`, Section 11). Withdrawn: "Numerically (S-min) survived all searches" (status, Section 3; the searches used masses ≤ 24), and (S-min) for all measures as a way to the conjecture for |K| ≥ 2. Proposition 6(a) stays correct as an implication; it can be used for the measures with the largest cost, and for one-element K the inequality is not refuted.
- **H2 (credit).** The inequality (m_k) for one atom, and the conjecture for one atom and K = {k}, were proved before in `targets/semi-one-sided-5` (blind reconstruction A, 8.3(b)(iii); audit A2, Proposition C). New in Proposition 9 is the identity.
- **H3.** Section 3: 10 of the "96 maximizers of the survey" are not maximizers (`ERRATA_A.md`, F4).
- **H4 (credit).** The condition for maximizers in Proposition 6(a) is on the sheet, item (9)(d) (`targets/semi-one-sided-5`).
