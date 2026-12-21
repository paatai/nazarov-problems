# Blind reconstruction B — statements only (target leja-complex, problem N162, the separated complex Key Lemma)

Curated by Paata Ivanisvili. Written by the coordinator on 2026-12-20 (Pacific).

**Allowed reading.**
- The N162 sheet: `problems/N162-*/problem.tex`.
- The file `paper/leja-complex/main.tex` of our verified paper. Use only that file from the paper's folder. Its results
  may be used as proved, including:
  - the definition of I_τ;
  - Definition `def:ckl`;
  - Propositions `prop:ckl-P`, `prop:packing` and `prop:ckl-known`;
  - Proposition `prop:sudler` and Corollary `cor:q3`;
  - Lemma `lem:zeck`;
  - the hypothesis (H) and Proposition `prop:unbounded`.
- Published literature, cited with precise references. Download it to /tmp only.

**Forbidden.** `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, `code_audit/`, `code_blind/`,
`audit_hostile.md`, `blind_reconstruction.md`, `blind_statements.md` (the earlier brief), every other audit or blind
file, `AUDIT.md`, and `NOTE.md` in `targets/leja-complex/`.

## Claims to reconstruct

The notation is the paper's. CKL_sep(τ;A,C) is the separated complex Key Lemma of Definition `def:ckl`. Problem
`prob:ckl` asks whether CKL_sep(τ;A_τ,C_τ) holds on C for every τ ∈ (0,1], with some A_τ and C_τ. (H) is the paper's
hypothesis on Sudler products of the golden ratio.

**R1.** Assume (H). Then for every τ ∈ (0,1], every A ≥ 0 and every C > 0, CKL_sep(τ;A,C) fails on the closed unit disc
D̄ = {|z| ≤ 1}, and hence on C. So, under (H), Problem `prob:ckl` has a negative answer.

**R2 (quantitative form).** Assume (H). There are c > 0 and configurations y = (y_0, …, y_q) in D̄ such that:
- y satisfies the hypotheses of Definition `def:ckl` with D/Δ → ∞;
- I_1(y) ≥ exp(c (log(D/Δ))²).

In particular I_1(y) is not bounded by any polynomial in D/Δ.

**R3 (consequence).** Under (H), CKL_sep fails on a regular, uniformly perfect compact set, namely D̄. So the route
"CKL_sep on all uniformly perfect K ⟹ polynomial Lebesgue constants" cannot work. CKL_sep is strictly stronger than
what the question needs: polynomial growth of Leja Lebesgue constants on D̄ holds for sequences started at an interior
point, by the paper.

## What to write

Write `targets/leja-complex/blind_reconstruction_B.md`, with any code in `targets/leja-complex/code_blind_B/`.
- Give each claim a verdict: VALID, VALID WITH FIXES, INVALID (with a counterexample), or NOT RECONSTRUCTED.
- NOT RECONSTRUCTED means you could not find a proof, and you must name the smallest missing step. It is not a verdict
  that the claim is false.
- Each verdict must rest on your own complete proof.
- Say exactly where (H) is used, and whether any part of your argument holds without (H).
- Report any literature that already settles Problem `prob:ckl` or contains a separated configuration with
  super-polynomial I_τ. Cite it precisely.
