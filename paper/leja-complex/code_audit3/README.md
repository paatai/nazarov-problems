# Code for paper audit 3 (`paper/leja-complex`, revision 2, Section 8)

Run `bash run_all.sh` (Python 3 with `mpmath`, `numpy`, `python-flint`; single-threaded, `nice -n 10`,
about 1.5 minutes). Each script ends with a line `RESULT <name>: PASS|FAIL`; outputs are in `*.out`.

| script | checks |
|---|---|
| `common.py` | exact arithmetic in Q(√2), DP and brute force for I_τ on squared distances, stacks |
| `check_b65.py` | Remark 8.5: b = 6/5 example, exact over all 2^8 switching sequences |
| `check_binary.py` | (B1), (B2), Lemma 8.1, Lemma 8.2, Remark 8.3 (exact for q ≤ 8, numerical beyond) |
| `check_stacks.py` | Corollary 8.6 (exact p ≤ 3, ball arithmetic p ≤ 8), Theorems 8.7, 8.8, the log q remark |
| `check_lemma84.py` | Lemma 8.4(a), (b), (8.2), Steps 2–3 per switching sequence, exact random configurations |
| `check_golden.py` | ingredients of the proof sketch proposed in required change R5 of `AUDIT_paper_3.md` |
| `required_changes.py` | required changes R1–R6: each old text occurs once in `main.tex`; builds a patched copy in /tmp (the repository's `main.tex` is not modified) |

`run_all.sh` is the round-2 runner for revision 2; on later revisions `required_changes.py` fails by design, because
the old texts have been replaced.

Round 3.2 (revision 3.2, Remark 8.9(4)): `nice -n 10 python3 -B check_remark89_4.py > check_remark89_4.out`
(`numpy`, `mpmath`; about 7 seconds). It builds the set K and the sequence of Remark 8.9(4) for L ≤ 4, N ≤ 8 and
four scales, and bounds every ratio in (1.1) from below (sampled maximum on each boundary circle, inflated by
Bernstein's inequality). Evidence only.
