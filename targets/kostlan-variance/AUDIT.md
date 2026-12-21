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

## Blind reconstruction A (2026-12-21 00:20 PT)
`blind_reconstruction_A.md` (md5 c931aae6…, 637 lines) and `code_blind_A/`, by bc-319b9f16, from the statements-only brief.
Its reading was within the brief: the N094 sheet, the N096 paper, `targets/nodal-variance/` and the literature.

**Verdicts:**
- **K1: VALID** (Var N ≤ C_m n^{m/2} for all n ≥ 1 and m ≥ 2; Theorem 4.3 and §4.4).
  - For n ≤ 2, N is bounded.
  - For n ≥ 3: the K3(d) identity, a two-point Kac–Rice bound with Hessian moments, and the time-integral Lemma 2.5 with
    Proposition 2.4.
- **K2: VALID.** Almost surely #nodal domains = N + 1, by Alexander and Poincaré duality.
- **K3(a)–(d): VALID.**
  - On the regular part of the discriminant, the singular zeros are exactly one antipodal pair, of any Morse index 0..m.
  - N jumps by at most 2 (Morse surgery and a partition argument), and N is BV_loc by the divergence theorem.
  - Var N = ∫_0^1 Φ′(t) dt follows from the heat equation for the Gaussian density.
- **K4: VALID for n ≥ 3** in a precise form:
  - non-degeneracy for v ≠ ±u;
  - λ₂(S) ≥ (1/20)·min(ρ, π√n − ρ, 1)², uniformly in n ≥ 3, with the antipodal range handled through f(−u) = (−1)^n f(u);
  - the time-integral bound, and det S ≍ ρ^{2m+6} near the diagonal.

  K4 fails for n ∈ {1, 2} (rank deficiency) and at v = −u; neither case is needed.
- **The N096 near-diagonal (Minkowski) route works only for m = 2.** It diverges logarithmically for m = 3 and like a power
  for m ≥ 4. The replacement time-integral lemma needs only λ₂, which gives an integrable ρ^{−(m−1)} singularity in every
  dimension. This agrees with the hostile audit.
- **Literature:** no variance bound of order n^{m/2}, and none better than the trivial one, is stated in print. The closest
  results are BMR20 (mixing between separated sets, lower tail), Diatta–Lerario (upper tail), NS20 (which excludes Kostlan),
  and BMM24/25 and McAuley 2026 (Euclidean).
- **Numerics** (evidence only): on S², Var N/n ∈ [0.35, 0.40] for n = 16–1600. On S³ (exact Hopf-coordinate synthesis),
  Var N/n^{3/2} ∈ [0.013, 0.015] for n = 16–400, with a 10–20% grid sensitivity at n = 64.

## Coordinator verdict (2026-12-21 00:20 PT): VERIFIED — N094 red → half
Both checks pass. The hostile audit A found no mathematical error, and blind A proved K1–K4 independently.

**Recorded on the sheet:**
- Theorem 1 (Var N ≤ C_m n^{m/2} for Kostlan on S^m, all m ≥ 2, n ≥ 1, effective C_m) and Corollary 2 (nodal domains).
- Credit (K-F3): the spherical counterpart of the Euclidean volume-order bound of Beliaev–McAuley–Muirhead [BMM25], along
  their route.
  - Their near-diagonal estimates [BMM25, Lemmas 6–7, Prop. 2] already work in every dimension.
  - The pivotal identity is N096's finite-dimensional BV/heat-flow identity.
  - The new ingredients are the jump bound in every dimension and Morse index, the null singular discriminant, and the
    explicit two-point non-degeneracy, uniform in n.
- Prior bounds (K-F1): none is stated in print. Bounds of order n^m up to logarithms follow from Diatta–Lerario (FoCM 2022)
  with Milnor's bound and NS16 Theorem 3. The constructor's "only the trivial n^{2m}" is not used.
- [BMR20] is completed (K-F4). K-F2 (Z_n = ∅ for n ≥ 3) is not needed.
- Open: the matching lower bound (NS20 does not apply as stated), an asymptotic formula, and the other ensembles.
