## Version 1.1 (03:09 PT, 22 December 2026): a later manuscript with the same theorem (Z. He); the paper stays FINAL

The paragraph "Novelty" mentions an unrefereed manuscript of Z. He of 10 December 2026, later than the first version of this paper (6 December 2026), which states Conjecture 34 for every integer order; its proof was not checked. One reference added; the acknowledgment is the sentence prescribed for new versions. No theorem, proof or number of a statement changed. **The new sentences were not read by the paper auditors.** Exact text: `REVISIONS.md`, section "Version 1.1". 14 pages. `main.tex` md5 `f345aa5d72266b4d59d91bfe0b150246`, `main.pdf` md5 `112d679c8609f5b6758057dedb4cd047`.

# Paper status: bernoulli-factory (P047-Q1, problem N185)

**Status: FINAL** (passed two independent paper audits; both round-2 confirmations PASS on main.tex md5 9a815943…, main.pdf md5 62d6b9b7…).

- Title: *New coins from old at integer smoothness: a conjecture of Holtz, Nazarov and Peres*
- Author line: Curated by Paata Ivanisvili (amsart; PDF author set, empty Creator/Producer)
- `main.pdf`: 14 pages, compiled with pdflatex (three passes after the last edit); the log has no
  warnings, no undefined references or citations and no overfull boxes.
- Problem: Holtz, Nazarov and Peres, *New coins from old, smoothly*, Constr. Approx. 33 (2011),
  Conjecture 34 (p. 28 of arXiv:0808.1936v3), quoted verbatim with Definition 31 in Section 1.

## Results

- **Theorem 1.1.** For every integer r >= 0 and alpha = r + 1: if f is r times differentiable,
  f^(r) satisfies the Zygmund condition (O(h) as h -> 0) and 0 < f < 1 on [0,1], then f is in
  C^r[0,1], M = ||f||_{C^alpha*} < infinity, and there are polynomials g_n, h_n satisfying
  (i), (ii'), (iii), (iv) of Result 3 with 0 <= h_n - g_n <= C Delta_n^alpha on [0,1], where C
  depends only on r, delta = min(f, 1 - f) and M. Hence f can be simulated at the rate
  Delta_n(p)^alpha with a p-coin and a fair coin.
- **Corollary 1.2.** For f: [0,1] -> (0,1) and integer alpha, membership in C^alpha*[0,1], the
  polynomial condition, and simulability at the rate Delta_n^alpha are equivalent (necessity is
  HNP Theorem 13).
- Section 1 explains why the literal condition (ii) (integer coefficients) makes the conjecture
  fail at p = 0 for every f; the conjecture is read with the fair-coin condition (ii'), as in
  HNP Theorems 8 and 13.

## Contents

1. Introduction: verbatim quote, conditions (i)-(iv), (ii'), the literal statement, Theorem 1.1,
   Corollary 1.2, method, novelty ("new as far as we can tell"), organization.
2. Preliminaries: degree elevation (Lemma 2.1), Delta_n (Lemma 2.2), binomial and hypergeometric
   moments (Lemma 2.3), fair-coin form of Result 3 with both directions proved (Proposition 2.4).
3. Zygmund derivatives: boundedness and continuity from the literal hypothesis, via Baire
   (Lemma 3.1); chord slopes (Lemma 3.2); log-free local approximation with constant M/r!
   (Lemma 3.3); derivative bounds (Lemma 3.4).
4. Bernstein coefficients of powers (Lemma 4.1: |mu_{n,j}| <= 2^(j-1) j! Delta^j for j >= 1).
5. The local quasi-interpolant (Definition 5.1, Lemma 5.2) and the estimates (A), (B), (C)
   (Proposition 5.3), with explicit constants.
6. The barrier of HNP with explicit constants (Lemma 6.1 = HNP (49), Lemma 6.2).
7. Proofs: dyadic family (Proposition 7.1), filling (Lemma 7.2), rounding (Lemma 7.3), proofs of
   Theorem 1.1 and Corollary 1.2; Remark 7.4 (consistency between consecutive degrees fails with
   any fixed D; hence dyadic-only consistency).
8. Remarks and computations: Remark 8.1 (for r = 1 the Bernstein operator itself loses a
   factor log n, proved by an explicit example; nothing is claimed about other positive
   operators), constants, exact computations (Table 1).

## Code (`code/`, exact rational arithmetic; evidence only, not used in the proofs)

- `bfexact.py`: shared exact routines.
- `check_lemmas.py` -> `check_lemmas.txt` (about 17 s): Lemmas 2.1, 4.1, 5.2, 3.3, 6.1,
  Remark 7.4 (including an exact scan of the dyadic defect for all m <= 512) and Remark 8.1.
- `check_factory.py r` -> `check_factory_r{0,1,2}.txt` (about 90 s each): the full construction
  of Section 7 for test functions with r = 0, 1, 2 up to degree 1024, about 1.6 million exact
  inequalities per r, all passing. Rerunning the scripts reproduces the shipped outputs
  (apart from timing lines).

## Points for the auditors

- The reading of Conjecture 34 with (ii') instead of (ii) (Section 1, "The literal statement").
- External results used: HNP Theorem 13 (necessity, used for Corollary 1.2), Hoeffding's
  comparison of sampling with and without replacement (Lemma 2.3), the moment bound of
  Lorentz / HNP Lemma 17 (a proof sketch is included), Markov's inequality for polynomials,
  Newton's identities.
- Constants are explicit but far from optimal (for instance theta_0(1) is about 1.5e4); the
  computations use theta = 1 and data-driven D, and are labelled as evidence only.
- Novelty statement is based on a literature search up to December 2026 (cited: a 2025
  preprint, revised in 2026, on debiased factories, online notes on open questions, an
  unrefereed 2026 preprint on uniform query tails).

## Audits
- 2026-12-06 17:47 PT: paper audit 1 (bc-bdffee1d…) and paper audit 2 (bc-a6678679…) launched. Statements beyond the verified list get blind checks:
  audit 1 re-derives Lemma 3.1 (boundedness and continuity from the literal hypothesis) and Proposition 2.4 (fair-coin Result 3, converse direction)
  before reading the proofs; audit 2 re-derives Remark 8.1 (log n loss of B_n for r = 1) and Remark 7.4 (no fixed-D consistency n → n+1).
- 2026-12-06 18:14 PT: paper audit 1 finished (`AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS**. No mathematical error; constants depend only on r, δ, M;
  external results used within their hypotheses; all four fixes of the target audit applied; the auditor's own derivations of Lemma 3.1 and
  Proposition 2.4 (blind, before reading the proofs) match the paper; quotations verbatim; references, build, PDF and code reruns fine. Required:
  R1 (l. 84) 'second sentence of Conjecture 34' → 'last sentence'; R2 (l. 108) HNP's sufficiency proof is in Sections 4–5, not 4–6 (Section 6 is
  the Lorentz counterexample); R3 (l. 621) Λ₄ = 26779651/3 ≈ 8.93·10⁶, not the integer 8926550. Revisions wait for paper audit 2.
- 2026-12-06 18:24 PT: paper audit 2 finished (`AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS**. Every proof re-derived; constants uniform in n and p,
  depending only on r, δ, M; Remarks 7.4 and 8.1 correct (blind check; the true order in 8.1 is Δ_n² log n); quotations, references, build, metadata and
  the `check_factory.py 1` rerun fine. Required: R1, R2, R4 = audit 1's R1, R2, R3; R3 (l. 333, 348) restrict the 2^{j−1} j! bound to j ≥ 1 (false at
  j = 0; only j ≥ 2 is used); R5 (l. 624) the dyadic defect exceeds 0.2 for every odd m ≤ 235 — state the computed values instead.
- 2026-12-06 18:41 PT: revisions applied (`REVISIONS.md`): all required changes (audit 1 R1–R3, audit 2 R1–R5) after checks against arXiv:0808.1936v3 and
  exact recomputation (Λ₄ = 26779651/3; dyadic defect 0.190, 0.197, 0.199, 0.199 at m = 8, 32, 128, 512, and in [1/6, 1/4] for all m ≤ 512, via a new exact
  scan in `check_lemmas.py`, output regenerated); most optional suggestions applied, audit 2 O1 (new claim) and O6 (metadata) declined; main.tex md5
  7bb4bb3d… (672 lines), main.pdf md5 3e910bc8… (14 pp.). Awaiting confirmation by both auditors.
- 2026-12-06 18:57 PT: paper audit 1 re-review (round 1, md5 7bb4bb3d…): **PASS WITH MINOR REVISIONS** — all required changes of both audits applied correctly (Λ₄ = 26779651/3; dyadic-defect values confirmed by rerunning `check_lemmas.py` and an independent exact scan); optional edits correct, no new claims; clean build. One remaining change RR1 (l. 620): the Lemma 4.1 formula was checked for n ∈ {1–64, 100, 127, 128, 255, 256}, not 'for n ≤ 256' (replacement text in `AUDIT_paper_1.md`). To be applied after paper audit 2's re-review returns.
- 2026-12-06 18:58 PT: paper audit 2 re-review (round 1, md5 7bb4bb3d…): **PASS** — R1–R5 applied correctly (R1, R2 against arXiv:0808.1936v3; (4.4) used only for j ≥ 2; Λ₄ = 26779651/3; dyadic-defect values confirmed by its own scan); audit 1's items and the optional edits correct, no new claims; clean build. RR1 of audit 1 then applied (round 2, `REVISIONS.md`): main.tex md5 9a815943…, main.pdf md5 62d6b9b7…, 14 pp.; confirmations of the round-2 version requested from both auditors.
- 2026-12-06 18:59 PT: paper audit 1 re-review (round 2, md5 9a815943…): **PASS** — RR1 is the only change and is exactly as specified; clean rebuild; PDF current; metadata unchanged. Paper audit 2's round-2 confirmation pending.
- 2026-12-06 18:59 PT: paper audit 2 re-review (round 2, md5 9a815943…): **PASS** — line 620 is the only change and matches `check_lemmas.py` l. 63 and `check_lemmas.txt` (20804 cases recounted); clean rebuild; PDF current; metadata unchanged. Status: **FINAL** (passed two independent paper audits).
