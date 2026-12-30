Curated by Paata Ivanisvili

# INTEGRATION: target `abn-exponent-3` (problem N131), 30 December 2026

State of the checks: hostile audit passed (fixes built in), blind reconstruction PROVED at level 1. N131 stays **partial**; `literature_status` stays STILL OPEN. The paper is a draft; its two paper audits should be made by readers other than the hostile auditor, who is also the integrator.

Contents: (a) fields for `problems.yaml`; (b) line for `catalog/openness`; (c) line for `PROGRESS.md`; (d) files; (e) deviations from the audited text, open points.

## (a) `problems.yaml`, entry N131 (the same text is in `N131_fields.yaml` in the package)

Unchanged: all fields that are not listed here.

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: the printed inequality (exponent π/2) is false, by the classical asymptotics for two intervals (essentially known: Reznikov 2010); the open question is whether the exponent π is right for all sets E, Σ of finite measure. For two arbitrary sets of finite measure the exponent is at most 8 log 2 = 5.545…: for every δ > 0 there is A_δ with C(E,Σ) ≤ A_δ·exp((8 log 2+δ)|E||Σ|) (29 December 2026; the source has 10.6). The proof is Nazarov''s, with a theorem of Akhtari and Vaaler (2019) on Mahler measures of sparse polynomials in place of his Turán lemma (an earlier theorem of Dobrowolski and Smyth, 2017, would be enough, too); new as far as we can tell. In the same way the constants 66 and 33 in his theorem on the distribution of |f| and |f̂| are replaced by 8 log 2+δ and 4 log 2. If one of the two sets is a union of two intervals of equal length, at any distance, and the other one is an arbitrary set of finite measure, then C(E,Σ) ≤ C(J,I) for intervals with |J| = |E| and |I| = |Σ| (29 December 2026): for these pairs the worst case is one interval on each side, and the exponent is π. This is new as far as we can tell; for one interval in place of two it is the theorem of Abreu and Speckbacher mentioned below, with a different proof. The exponent π also holds, for every set E of finite measure, if Σ is the union of one interval, or of two intervals of equal length, and of boundedly many much shorter intervals at arbitrary positions (30 December 2026): for every q and every η ∈ (0,1] there are ρ and C, depending only on q and η, such that C(E,Σ) ≤ C·exp((π+η)·b·|E|) for every measurable E of finite measure if Σ is contained in an interval of length b and q intervals of length at most ρ·b, and C(E,Σ) ≤ C·exp(2(π+η)·b·|E|) if the interval of length b is replaced by two intervals of length b at any distance. More generally, boundedly many short intervals can be removed from any set Σ of finite measure at the cost of a factor exp(η|E||Σ|) and of a small enlargement of E. For sets with boundedly many components the best exponent is attained by a pair of fixed shapes, so that only fixed shapes and |E||Σ| → ∞ have to be studied. These statements are new as far as we can tell. For further special sets the exponent π is proved: if Σ lies in boundedly many intervals that are far apart compared with their length, then for every q and every η ∈ (0,1] there are K and C, depending only on q and η, such that C(E,Σ) ≤ C·exp((π+η)·b·|E|) for every measurable E of finite measure whenever Σ is contained in at most q intervals of length at most b with mutual distances of at least K·b (the exponent π·b·|E| is best possible if Σ contains an interval of length b; the K of the proof is enormous). For boundedly many intervals at arbitrary positions there is a reduction: if Σ is contained in at most q intervals of length at most b, then every E with 0 < |E| < ∞ can be replaced by a union E* of at most Q₀(q,η,κ) intervals with |E*| ≤ |E|/(1−κ) at the cost of a factor C(q,η,κ)·exp(η·b·|E|). Both statements hold with E and Σ exchanged and are new as far as we can tell. Earlier result: the exponent is π if one of the two sets is an interval (short corollary of Tikhonov–Yuditskii 2020; for these pairs an unrefereed 2026 preprint of Abreu and Speckbacher gives more: two intervals are exactly the worst case). Open: two general sets, where only π ≤ optimal exponent ≤ 8 log 2 is known; already the case that Σ consists of two intervals of different comparable lengths, or of three intervals, at distances comparable to their lengths. Two things are missing for the exponent π: a pointwise bound of Phragmén–Lindelöf type for two general finite unions of intervals (it is proved if one of the two sets is an interval; in general it would give the exponent π for every E if Σ has boundedly many components), and then constants that do not depend on the number of components.'
  papers:
  - abn-constant
  - abn-two-intervals
  - abn-short-intervals
  target: abn-exponent-3
  progress: partial
  result: partial
  short_title: 'Exponent in the Amrein–Berthier–Nazarov uncertainty inequality: the printed value π/2 is false; at most 8 log 2 for all sets; π is right if one set is an interval or two intervals of equal length, also together with a few much shorter intervals anywhere, or a union of few, far apart intervals; open for two general sets'
```

## (b) `catalog/openness/E1_uncertainty.md`, block P005-Q1: one line at the end of the block

- 2026-12-30 (project result, sheet N131; `targets/abn-exponent-3/AUDIT.md`): status word unchanged, STILL OPEN. The exponent π is right for every measurable E of finite measure if Σ is the union of one interval, or of two intervals of equal length, and of boundedly many much shorter intervals at arbitrary positions: C(E,Σ) ≤ C(q,η)·exp((π+η)b|E|) if Σ lies in an interval of length b and q intervals of length at most ρ(q,η)b (factor 2 in the exponent for two intervals of length b). For sets with boundedly many components the best exponent is attained by fixed shapes. New as far as we can tell. The bounds π ≤ κ* ≤ 8 log 2 for two general sets do not change. Missing for κ* = π: the bound κ(E,Σ) ≤ π|E||Σ| for two general finite unions of intervals (a pointwise bound of Phragmén–Lindelöf type would suffice; it is proved if one of the two sets is an interval), and then uniformity in the number of components.

## (c) `PROGRESS.md`, one line (time of publication to be filled in)

- 2026-12-30 __:__ PT — **N131 (stays partial): short intervals at arbitrary positions do not change the exponent, and optimal shapes exist.** In the Amrein–Berthier–Nazarov inequality the exponent π holds for every measurable E if Σ is one interval, or two intervals of equal length, together with boundedly many much shorter intervals anywhere. Boundedly many short intervals can be removed from any Σ of finite measure at the cost of a factor e^{η|E||Σ|}. For boundedly many components the best exponent is attained by a pair of fixed shapes. A pointwise Phragmén–Lindelöf bound is proved if one of the two sets is an interval; for two general finite unions it is open, and it would give the exponent π for all Σ with boundedly many components. Then uniformity in the number of components is missing for κ* = π. Hostile audit VALID (two sentences fixed), blind reconstruction PROVED (with a shorter proof, which is printed). New paper `abn-short-intervals` (13 pages, draft, paper audits pending). `targets/abn-exponent-3/AUDIT.md`. The counts do not change.

## (d) Files (all in the package `integration/n131A3`, with the relative paths of the repository)

| File | State | md5 |
|---|---|---|
| `problems/N131-sharp-exponent-in-the-amrein-berthier-nazarov-in/problem.tex` | changed; base: commit 1d1ec357b, md5 6f2a2384c71d9d19dd12efae3049d8d5 | 17774b4cef9f35d3eefba5283b8bfc9e |
| `problems/N131-sharp-exponent-in-the-amrein-berthier-nazarov-in/problem.pdf` (12 pages) | changed | ee9f9dd94602ff268ad58ef20647e01a |
| `paper/abn-short-intervals/main.tex` | new | 7e258a00d847257efed752cfeba6f0ad |
| `paper/abn-short-intervals/main.pdf` (13 pages) | new | b68bde8b40e38c32c0ccabcdbfc98c18 |
| `paper/abn-short-intervals/STATUS.md`, `code/pw_test.py`, `code/pw_test_output.txt` | new | see `DONE.txt` |
| `targets/abn-exponent-3/`: `AUDIT.md`, `INTEGRATION.md` | new | see `DONE.txt` |
| `targets/abn-exponent-3/`: `constructor_A.md`, `blind_statements_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md`, `code_A/`, `code_audit_A/`, `code_blind_A/` | copies from the shared folder | see `DONE.txt` |

Not copied: `log_A.md` of the constructor (it was still being changed at 01:11 PT). `code_A/` contains also programs that are newer than the audited file (`dettest.py`, `dettest2.py`, `poltest.py`, `polscale.py`, `spec.py`, `pwtest.py` and `thm4check.py` have times from 00:29 to 01:11 PT); nobody has checked them, and nothing depends on them. Why a new paper: the results stand on their own; `abn-constant` and `abn-two-intervals` are final after two paper audits.

## (e) Deviations from the audited text, open points

1. Theorem 1 is printed in the stronger form of the blind reconstruction (Σ′ is not enlarged, E is any measurable set with |E + [−θ|E|, 0]| ≤ 2|E|), with its proof. Theorem 4 has the proof of the blind reconstruction, too.
2. The proof of Theorem 5 is assembled from both reports (see the table in `AUDIT.md`). No second reader has seen this text. It should be the first point of the paper audits.
3. Added by the integrator, without a second reader: Corollary 5.2 (short proof of the exponent π if one set is an interval), Lemma 5.1(b), the general remark after the proof of Theorem 1.1. None of them is on the sheet.
4. On the sheet the proofs for the short intervals and for the weights are complete in all steps; the proof for the fixed shapes is an outline that refers to the paper.
5. Not used, because not audited: the "possible route" (SH), the numerical evidence and the "lines that fail" in Section 8 of the constructor's file. The numerical statement on the sheet and in the paper is based on the integrator's own program.
6. After the two paper audits: change "draft, paper audits pending" on the sheet (last paragraph before the references) and in `STATUS.md`.
