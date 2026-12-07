# AUDIT — target bernoulli-factory (P047-Q1, problem N185)

Claim (constructor_A.md, [proved — pending audit]): Theorem A — HNP Conjecture 34 for every integer r ≥ 0 (α = r + 1): for f ∈ C^r[0,1],
δ ≤ f ≤ 1 − δ, with f^{(r)} Zygmund, there are Bernstein-form sandwiches g_n ≤ f ≤ h_n with HNP's conditions (i), (iii), (iv) and (ii′) (fair coin;
rounding cost 2^{1−n}) and h_n − g_n ≤ C Δ_n^{r+1}; hence simulation at the rate Δ_n^{r+1}. Construction: g_n, h_n = f_n ∓ D B_n φ_n with f_n a
quasi-interpolant whose Bernstein coefficients are local functionals at scale Δ_n(k/n) reproducing degree ≤ r+1, and φ_n HNP's barrier.
Interpretation: (ii) read as (ii′) — the literal integrality condition (ii) fails trivially at p = 0. Corollary B: characterisation for integer α
(via HNP Theorem 13).

## Hostile audit (+ literature)
- Launched 2026-12-06 16:18 PT; finished 16:48 PT (`audit_hostile.md`). Theorem A **VALID WITH FIXES**; Corollary B **VALID**; Lemmas 1–12 and
  Propositions 7, 10 VALID. Exact integer check of (i), (ii′), (iv) for every degree up to 512 on nine Zygmund test cases (r = 0, 1, 2).
- Novelty: NEW AS FAR AS WE CAN TELL (none of HNP's 12 citing works proves it; two 2026 sources still call it open; an October 2026 preprint proves
  only a weaker uniform-tail bound).
- Required fixes (minor): add Lemma 0 (bounded Zygmund ⇒ continuous) so Theorem A covers HNP's literal 'r times differentiable'; state what C depends
  on; cite or add the fair-coin converse of Result 3 (sketch in the report); reword Remark 3 ('positivity is impossible' only for B_n).

## Blind reconstruction (level 2)
- Launched 2026-12-06 16:18 PT; finished 16:39 PT (`blind_reconstruction.md`). Theorem A **VALID WITH FIXES**: independent complete proof for all
  r ≥ 0 (dyadic degrees; gaps filled by elevation, HNP Lemma 9; rounding to (ii′) preserves consistency).
- Discrepancies (with the coordinator's condensed lemma summary): a per-step consistency bound n → n+1 with a fixed D is false (r = 0,
  f = 1/2 + c|y − 1/2|: middle coefficient of f_{n+1} − E f_n is −c/(2n), ratio c√(n+1)); the dyadic bound O(Δ_{2n}^α) holds and suffices —
  constructor_A's proof is dyadic (Proposition 10, Lemma 11). The barrier's lower bound is not needed. Constants: K1 with M/r!, K2 with 2^{j−1} j!.
  The literal (ii) is impossible at p = 0, so (ii′) is the right reading.

## Verdict (2026-12-06 16:50 PT)
- **VERIFIED (hostile + blind): Theorem A — Holtz–Nazarov–Peres Conjecture 34 holds for every integer α = r + 1 (with the fair-coin condition (ii′),
  the only reading under which the conjecture is not trivially false): functions with f^{(r)} in the Zygmund class can be simulated at the rate Δ_n^{r+1};
  Corollary B — the corresponding characterisation for integer α.**
