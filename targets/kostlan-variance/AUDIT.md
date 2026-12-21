# AUDIT — target `kostlan-variance` (problem N094)

Curated by Paata Ivanisvili.

## Constructor A (2026-12-20 23:16 PT)
`constructor_A.md` (md5 6030a210…, 682 lines) and `code_A/`.

**Claims:**
- **Theorem 1:** Var N(f_n) ≤ C_m n^{m/2} for Kostlan's ensemble on S^m, every m ≥ 2 and n ≥ 1, with an effective C_m. This is
  the volume order, the natural guess named on the sheet; before, only the trivial bound n^{2m} was known.
- **Corollary 2:** the same bound for nodal domains.
- **Method:** a transplant of the verified N096 BV / heat-flow identity. New ingredients:
  - a jump bound |J| ≤ 2 in every dimension and Morse index (an antipodal pair of events);
  - a null singular discriminant set;
  - a new near-diagonal time-integral lemma, since N096's Minkowski step fails for m ≥ 3;
  - explicit Kostlan two-point non-degeneracy, uniform in n ≥ 3.
- **Numerics:** Monte Carlo on S² gives Var N / n ≈ 0.35–0.40, flat for n = 16 … 1024.
- **Novelty, by the constructor:** new as far as it can tell. The closest results are Beliaev–McAuley–Muirhead (Euclidean)
  and Beliaev–Muirhead–Rivera.
- **Stretch:** a lower bound on S² is open; Nazarov–Sodin 2020 does not apply as stated.

**Next:** a fresh hostile audit (`audit_hostile_A.md`) and a fresh blind reconstruction A from the statements-only brief
`blind_statements_A.md` (claims K1–K4).

## Hostile audit A (2026-12-21 00:08 PT)
`audit_hostile_A.md` (md5 ee698c15…, 528 lines) and `code_hostile_A/`, by bc-bb6f7c14, on constructor_A.md md5 6030a210….
The auditor did not open the blind file. **No mathematical error found.**

**Verdicts:**
- **Theorem 1** (Var N(f_n) ≤ C_m n^{m/2}, all m ≥ 2, n ≥ 1, effective C_m): **VALID WITH FIXES.** The fixes are credit and
  prior-work wording only.
- **Corollary 2** (nodal domains): VALID.
- **Theorem B** (the pivotal identity): VALID.
- **Lemma 3.5′** (jump |J| ≤ 2 in every dimension and Morse index): VALID.
- **Lemma 3.4′** (the singular discriminant is null): VALID, with a shorter proof available.
- **Proposition 5.2 and Lemmas 5.1, 5.3′, 5.4′** with Remark 5.5: VALID.
- **Lemmas 6.1–6.4** (Kostlan two-point non-degeneracy): VALID.
  - They were checked by hand and at 40 digits for 40 values of n in [3, 10⁶], plus the Bargmann–Fock limit, for m = 2, 3.
  - The minimum of σ²/ρ² near the diagonal is 0.616 (claimed ≥ 1/6); the minimum of σ² in the middle range is 0.176
    (claimed ≥ 0.0014).
- **§7** (small n, effectiveness of C_m): VALID.
- **Numerics:** the constructor's scripts reproduce. An independent Monte Carlo (exact monomial sampler, cube-sphere counter)
  gives Var N/n = 0.360(9), 0.377(9), 0.362(9), 0.384(14) at n = 16, 32, 64, 128.

**Fixes for the records:**
- **K-F1 (required).** "Before this, only the trivial n^{2m} bound" is wrong.
  - Diatta–Lerario (FoCM 22 (2022), arXiv:1812.10137) plus Milnor's bound give Var N = O((n log n)^m).
  - Adding Nazarov–Sodin 2016 Theorem 3 gives o(n^m (log n)^{m/2}).
  - Cite [DL22]; the improvement is from about n^m to n^{m/2}.
- **K-F2 (optional).** Z_n = ∅ for n ≥ 3 (two double points impose independent conditions on forms of degree ≥ 3).
- **K-F3 (required credit).** Lemmas 5.3′ and 5.4′ (with Lemmas 6.2–6.3) are the spherical counterparts of
  Beliaev–McAuley–Muirhead 2025, Lemmas 6–7 and Proposition 2, which already work in every dimension.
- **K-F4 (minor).** Complete [BMR20]: no. 6, pp. 2845–2893.

**Novelty:** new as far as we can tell (arXiv search and 193 citing works on OpenAlex). Euler-characteristic and Betti-number
results give only expectations or local functionals, and none implies the component-count bound. A suggested sheet wording is
in §"Suggested sheet wording" of the audit file.

**Verdict pending** the blind reconstruction A (bc-319b9f16, running).
