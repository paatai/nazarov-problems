Curated by Paata Ivanisvili

# INTEGRATION — target `trace-reconstruction-window-2` (problem N203), 29 December 2026, 20:14 PT

Base of all texts: commit 7e9db6b9a (sheet `problem.tex` md5 759572b26e286741b5bbc62c468406d6; unchanged at 258eb59da).

## (a) Fields in `problems.yaml`, block N203

`progress`, `result` and `literature_status` stay as they are (partial, partial, PARTIALLY SOLVED). `status_refs` stays as it is: it lists the literature. `target` has one value now (`trace-reconstruction-order`); the upper bound belongs to `trace-reconstruction-window-2`. Add the keywords `upper bound`, `multiscale induction`. Complete new fields:

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial. (1) A better upper bound for T(n), the number of traces needed (29 December 2026): for every fixed deletion probability q in (0,1) and every fixed error probability, log T(n) ≤ C (log n)^{2.55} for all n ≥ 3; before, the power was 3. More precisely, for success probability 2/3, log T(n) ≤ C (1 − q)^{−1} (log n) X^{1.55} with X = 1 + log n/(1 + log(1/q)) and an absolute constant C. Any two different words of length n are separated by the mean of a product of at most C X² letters of the trace at fixed places. The proof combines the methods of the two manuscripts of 5 October 2026 named below (not refereed) and proves everything that it uses from them: the phase test of one of them works inside the induction step of the other one, and the passage from words to traces no longer costs a factor n for each letter. New as far as we can tell. The order of growth of log T(n) stays open; in its present form the method does not give a power below 2. (2) Lower bounds for a restricted class of estimators. For every fixed deletion probability q in (0,1), all large n and all 1 ≤ k ≤ log n/(100 log log n) there are two different words x, y of length n such that |E f(trace of x) − E f(trace of y)| ≤ exp(−n^{1/(7k)}) for every function f with values in [−1,1] that depends on at most k letters of the trace, at arbitrary places; for sums of such functions, with values in [−1,1], the bound is exp(−n^{1/(8k)}). So estimators that use only the letters at k fixed places of each trace need at least a constant times exp(n^{1/(7k)}) traces, and algorithms that use only approximate expectations of functions of k letters (statistical queries) need an accuracy below exp(−n^{1/(7k)}). For k = 2 this proves, in a strong form, a statement that Chen, De, Lee and Servedio (RANDOM 2024) had posed as a goal (accuracy n^{−ω(1)}); the goal itself, but not this bound, also follows from the unrefereed manuscript of 24 September 2026 named below. For k = 1 a stronger bound was known (Nazarov–Peres; De–O''Donnell–Servedio), and for consecutive letters as well (Chen–De–Lee–Servedio); for k ≥ 2 and arbitrary places the result is new as far as we can tell. In a simplified model of the construction behind the best lower bound for T(n), this construction gives nothing beyond C (log n) log log n for log T(n); this is a statement about the model, not about T(n). (3) A verified remark concerns small retention probability p = 1 − q. Let κ(n) be the least k such that different words of length n have different k-decks (multisets of k-letter subsequences). For fixed n the number of traces is of the order p^{−κ(n)} as p → 0, and for p = n^{−a} with fixed a > 0 it grows faster than every power of n. Literature on the question (not refereed; proofs checked twice by this project): T(n) ≥ n^{c log log n} for every fixed q, every c < 1/(4 log 2) and all large n, so T(n) is not bounded by a polynomial (manuscript of 24 September 2026); log T(n) ≤ C_q (log n)³ for fixed q and large n (by the proof in a manuscript of 5 October 2026, with a short change of its last estimate); the first quasipolynomial upper bound is due to Burudgunte–Valiant–Wang (July 2026). Open: the order of growth of log T(n) between (log n) log log n and (log n)^{2.55}; the right accuracy for fixed k ≥ 2; the least k for which statistics of k letters suffice with accuracy exp(−(log n)^A), which lies between log n/log log n and (log n)², up to constants'
  short_title: 'Trace reconstruction: log T(n) ≤ C (log n)^{2.55} for a fixed deletion probability (before: power 3); no bounded function of k letters of the trace separates all pairs of words by more than exp(−n^{1/(7k)}); order of log T(n) open'
  papers:
  - trace-reconstruction-few-letters
  - trace-reconstruction-upper-bound
```

## (b) Line for the block of N203 (P112-Q1) in `catalog/openness/G_prob_comb.md`

```
- 2026-12-29 (20:14 PT): status stays PARTIALLY SOLVED; **progress of this project on the upper bound (verified; `targets/trace-reconstruction-window-2/AUDIT.md`; paper `trace-reconstruction-upper-bound`, draft): log T(n) ≤ C(log n)^{2.55} for fixed q, δ ∈ (0,1) and all n ≥ 3**, more precisely log T(n) ≤ C(1−q)⁻¹(log n)X^{1.55} with X = 1 + log n/(1+log(1/q)) and an absolute constant C (success probability 2/3). Before: power 3. The proof combines two unrefereed manuscripts of 5 October 2026 (DOI 10.83295/argy-99np, 10.83295/wutv-gb4e) and proves everything that it uses from them. Search of 29 December 2026: no better upper bound found. Open: the order of growth of log T(n) between (log n)(log log n) and (log n)^{2.55}.
```

## (c) Notes for older papers and other places

1. `paper/trace-reconstruction-few-letters` (final): two dated notes and one reference, as a tested diff in `targets/trace-reconstruction-window-2/pointer_trace-reconstruction-few-letters.diff` (base: `main.tex` md5 a0c7b90d86521fa138715213c29a9a99; builds with 12 pages, no warnings). No statement of that paper changes. `STATUS.md` and `REVISIONS.md` there need a line, and the PDF a new build.
2. `README.md`, `REPORT.md`, `OPEN_STATUS.md`, `PROGRESS.md`, `STATE.md`: for the coordinator. The row of N203 in `README.md` comes from `short_title`.
3. `targets/trace-reconstruction-window-2/MAIN_READY.txt`: the md5 of `constructor_A.md` there is out of date; see `AUDIT.md`, "Which text was checked".
4. Reports to be copied into the target folder: EX/n203_audit_hostile_A.md → `audit_hostile_A.md`, EX/n203_audit_code/ → `code_audit_A/`, EX/n203_blind_reconstruction.md → `blind_reconstruction_A.md`, EX/n203_blind_code/ → `code_blind_A/`.

## (d) Files in this folder

New:
- `paper/trace-reconstruction-upper-bound/main.tex` (md5 9885b4ad03e8681da67aff95acf13dc2), `main.pdf` (14 pages), `STATUS.md`, `code/constants.py`, `code/constants.txt`, `code/phase_test_on_words.py`, `code/phase_test_on_words.txt`
- `targets/trace-reconstruction-window-2/AUDIT.md`, `INTEGRATION.md`, `pointer_trace-reconstruction-few-letters.diff`

Changed:
- `problems/N203-sample-complexity-of-worst-case-trace-reconstruc/problem.tex` (md5 49f5dd59f254edd80e621e4a51ce2b2e), `problem.pdf` (12 pages)

## (e) Open points

- The paper has had no paper audit. The integrator is the hostile auditor of the target, so both paper auditors should be new readers.
- Lemma 3.2 of the paper has rounder constants than the audited text (`AUDIT.md`, "The paper and the audited texts"); they were checked by the integrator only.
- The sheet names the paper as a draft. After the paper audits this line has to be updated.
