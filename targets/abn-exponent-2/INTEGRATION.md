Curated by Paata Ivanisvili

# INTEGRATION: target `abn-exponent-2` (problem N131), 29 December 2026

State of the checks: hostile audit of Theorem M2 passed. Blind reconstruction finished on 29 December 2026, 22:45 PT: PROVED at level 1. The paper is a draft; its two paper audits are pending and should be made by readers other than the hostile auditor, who is also the integrator.

Contents: (a) fields for `problems.yaml`; (b) line for `catalog/openness`; (c) files; (d) the CHECKS places; (e) open points.

## (a) `problems.yaml`, entry N131

Unchanged: all fields that are not listed here, also `literature_status: STILL OPEN`, `status_refs`, `keywords`. New texts (complete fields; `papers` and `target` changed, too):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: the printed inequality (exponent π/2) is false, by the classical asymptotics for two intervals (essentially known: Reznikov 2010); the open question is whether the exponent π is right for all sets E, Σ of finite measure. For two arbitrary sets of finite measure the exponent is at most 8 log 2 = 5.545…: for every δ > 0 there is A_δ with C(E,Σ) ≤ A_δ·exp((8 log 2+δ)|E||Σ|) (29 December 2026; the source has 10.6). The proof is Nazarov''s, with a theorem of Akhtari and Vaaler (2019) on Mahler measures of sparse polynomials in place of his Turán lemma (an earlier theorem of Dobrowolski and Smyth, 2017, would be enough, too); new as far as we can tell. In the same way the constants 66 and 33 in his theorem on the distribution of |f| and |f̂| are replaced by 8 log 2+δ and 4 log 2. If one of the two sets is a union of two intervals of equal length, at any distance, and the other one is an arbitrary set of finite measure, then C(E,Σ) ≤ C(J,I) for intervals with |J| = |E| and |I| = |Σ| (29 December 2026): for these pairs the worst case is one interval on each side, and the exponent is π. This is new as far as we can tell; for one interval in place of two it is the theorem of Abreu and Speckbacher mentioned below, with a different proof. For further special sets the exponent π is proved: if Σ lies in boundedly many intervals that are far apart compared with their length, then for every q and every η ∈ (0,1] there are K and C, depending only on q and η, such that C(E,Σ) ≤ C·exp((π+η)·b·|E|) for every measurable E of finite measure whenever Σ is contained in at most q intervals of length at most b with mutual distances of at least K·b (the exponent π·b·|E| is best possible if Σ contains an interval of length b; the K of the proof is enormous). For boundedly many intervals at arbitrary positions there is a reduction: if Σ is contained in at most q intervals of length at most b, then every E with 0 < |E| < ∞ can be replaced by a union E* of at most Q₀(q,η,κ) intervals with |E*| ≤ |E|/(1−κ) at the cost of a factor C(q,η,κ)·exp(η·b·|E|). Both statements hold with E and Σ exchanged and are new as far as we can tell. Earlier result: the exponent is π if one of the two sets is an interval (short corollary of Tikhonov–Yuditskii 2020; for these pairs an unrefereed 2026 preprint of Abreu and Speckbacher gives more: two intervals are exactly the worst case). Open: two general sets, where only π ≤ optimal exponent ≤ 8 log 2 is known; already the case that Σ consists of two intervals of different lengths, or of three intervals, at distances comparable to their lengths'
  papers:
  - abn-constant
  - abn-two-intervals
  target: abn-exponent-2
  progress: partial
  result: partial
  short_title: 'Exponent in the Amrein–Berthier–Nazarov uncertainty inequality: the printed value π/2 is false; at most 8 log 2 for all sets; π is right if one set is an interval, two intervals of equal length, or a union of few, far apart intervals; open for two general sets'
```

## (b) `catalog/openness/E1_uncertainty.md`, block P005-Q1: one line at the end of the block

- 2026-12-29 (project result, `targets/abn-exponent-2/AUDIT.md`): status word unchanged, STILL OPEN. If one of the two sets is a union of two intervals of equal length, at any distance, and the other one is an arbitrary set of finite positive measure, then ‖P_ΣP_E‖ ≤ ‖P_IP_J‖ for intervals with |J| = |E|, |I| = |Σ|; so C(E,Σ) ≤ C(J,I), and the exponent π is right for these pairs. New as far as we can tell; for one interval in place of two this is Theorem 1.1 of Abreu and Speckbacher (arXiv:2607.19192), with a different proof. The bounds π ≤ κ* ≤ 8 log 2 for two general sets do not change. Open already: two intervals of different lengths, or three intervals, at distances comparable to their lengths, against an arbitrary set.

## (c) Files (all in `EX/integration/n131/`, with the relative paths of the repository)

| File | State | md5 |
|---|---|---|
| `problems/N131-sharp-exponent-in-the-amrein-berthier-nazarov-in/problem.tex`, `problem.pdf` (9 pages) | changed; base: commit e23ed82f7, md5 e8378fd6c9df16029ea00358f6fced00 | ec033a9c84c53f70b4ca9f19ee4b0fcc |
| `paper/abn-two-intervals/main.tex`, `main.pdf` (9 pages) | new | 8b5df6964de0cbac3d70254f1446f25d |
| `paper/abn-two-intervals/STATUS.md`, `code/check_formulas.py`, `code/check_formulas_output.txt` | new | |
| `targets/abn-exponent-2/AUDIT.md`, `INTEGRATION.md` | new | |

To be copied by the coordinator into `targets/abn-exponent-2/`: `constructor_A.md`, `A/section_M2.md`, `C/NOTE_C.md`, the hostile audit `n131_M2_audit_hostile.md` as `audit_hostile_M2.md`, and the blind reconstruction with its statements file.

Why a new paper and not a new section of `paper/abn-constant`: that paper is final after two paper audits; the new proof is self-contained, uses other methods and nothing from it.

## (d) CHECKS: what to do when the blind reconstruction is finished

- *Positive:* delete the comments with the word CHECKS (sheet: lines 28, 79, 141; `main.tex`: lines 2, 3), and enter its verdict and md5 in `AUDIT.md` (two tables) and `STATUS.md` (two tables). The printed text of the sheet need not change.
- *If it corrects the statement or finds a gap:* do not use the sheet. The affected places are the header sentence, the fourth item, its proof, the paragraph "What remains open", two sentences in Section 2, and the paper.

## (e) Open points

1. Theorem 1.2 of the paper (equality only for intervals) was added by the integrator. No second reader has checked it. It is not on the sheet and not in the texts above. The paper auditors should attack it first; it can be deleted without other changes (see `STATUS.md`).
2. The remarks on two general sets on the sheet (reduction to optimal pairs, flows along Boole's maps, false shortcuts) were checked by the integrator only; the sheet says so.
3. Not used, because not audited: `constructor_B.md` (the inequality with arbitrary inner functions is false for unequal lengths) and the statement in `constructor_A.md`, 1.13, that the constants in the theorem on separated pieces must depend on the number of pieces. The second one would sharpen "What remains open" on the sheet; it needs a short check.
