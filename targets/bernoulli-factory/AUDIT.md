# AUDIT — target bernoulli-factory (P047-Q1, problem N185)

Claim (constructor_A.md, [proved — pending audit]): Theorem A — HNP Conjecture 34 for every integer r ≥ 0 (α = r + 1): for f ∈ C^r[0,1],
δ ≤ f ≤ 1 − δ, with f^{(r)} Zygmund, there are Bernstein-form sandwiches g_n ≤ f ≤ h_n with HNP's conditions (i), (iii), (iv) and (ii′) (fair coin;
rounding cost 2^{1−n}) and h_n − g_n ≤ C Δ_n^{r+1}; hence simulation at the rate Δ_n^{r+1}. Construction: g_n, h_n = f_n ∓ D B_n φ_n with f_n a
quasi-interpolant whose Bernstein coefficients are local functionals at scale Δ_n(k/n) reproducing degree ≤ r+1, and φ_n HNP's barrier.
Interpretation: (ii) read as (ii′) — the literal integrality condition (ii) fails trivially at p = 0. Corollary B: characterisation for integer α
(via HNP Theorem 13).

## Hostile audit (+ literature)
- Launched 2026-12-06 16:18 PT (bc-81d7fe7e…, `audit_hostile.md`). Pending.

## Blind reconstruction (level 2)
- Launched 2026-12-06 16:18 PT; finished 16:39 PT (`blind_reconstruction.md`). Theorem A **VALID WITH FIXES**: independent complete proof for all
  r ≥ 0 (dyadic degrees; gaps filled by elevation, HNP Lemma 9; rounding to (ii′) preserves consistency).
- Discrepancies (with the coordinator's condensed lemma summary): a per-step consistency bound n → n+1 with a fixed D is false (r = 0,
  f = 1/2 + c|y − 1/2|: middle coefficient of f_{n+1} − E f_n is −c/(2n), ratio c√(n+1)); the dyadic bound O(Δ_{2n}^α) holds and suffices —
  constructor_A's proof is dyadic (Proposition 10, Lemma 11). The barrier's lower bound is not needed. Constants: K1 with M/r!, K2 with 2^{j−1} j!.
  The literal (ii) is impossible at p = 0, so (ii′) is the right reading.
