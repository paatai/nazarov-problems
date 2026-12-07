# Hostile audit (with literature duty) — target `bellman-bump` (N022 / P087-Q3)

Auditor: hostile auditor. Audited version: `constructor_A.md` v2 (Theorem A, Proposition C, Theorem B, Propositions D, E),
`NOTE.md` (interpretation (W)), `code_A/chain_check.py`, `code_A/cycle_check.py`. Source: arXiv:1306.2653 v4, TeX
`data/src/P087/main.tex`.

Status: IN PROGRESS (interim notes, saved early).

## Interim notes (to be replaced by the final text)
- TeX §9 (lines 1049–1079) matches NOTE §1 verbatim; (27) = display `hypoB`; (d) is required "in the whole of Ω̂".
- Theorem 6.1 proof (lines 841–934): the second case uses a_I((B_2)'_A + uv(B_2)'_L) ≥ c a_I u_I L_I "by the property of
  B_2"; with (27) this is (c − δ_1). So δ_1 < c is what the scheme needs. Confirmed.
- Theorem A: Steps 1–4 re-derived by hand; all membership claims, midpoint relations, the charged step and the telescoping
  are correct. `code_A/chain_check.py` reruns as reported (negative bounds for m ≤ 3 only because δ_1 = 1.9c needs m ≥ 5).
- Gap found (minor): Lemma 1.1 claims every segment used has relative interior in int Ω̂; false for the (d)-segment at j = M
  (it lies in the face A = 0). Also (c) is used up to the face A = 1. Fix planned: interior (θ-perturbed) chain.
- Theorem B: relations (R1)–(R3), membership, cycle inequality, iteration, limit 3K/(K+1/2)^2 re-derived; correct.
- Prop. D: correct; the Hessian criterion omits the case F_s = 0 (then ∇F = 0 is needed). Minor.
- Prop. E: correct.
- Prop. C: the reading of Theorem 6.1 is right; B_1 as written (N/A in the upper limit) is not nonnegative near A = 0 unless
  Ψ is extended suitably (inherited from the paper's §8). Fix planned.
