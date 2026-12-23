Curated by Paata Ivanisvili

# Forward audit 6: N078, N080, N087, N095

22 December 2026, Pacific time. Started 15:26, final version 15:37. I had not worked on any of the four problems before.

**Result: all four entries stay. No DOUBT.** N080 and N095 need changes of the text, because the short titles claim more than is proved. No status, progress or result field changes. The exact replacements are in `/tmp/coord/forward/6.md`; the numbers 1–10 below refer to that file. Items 1–7 are needed, items 8–10 are optional.

| Problem | Verdict | Question fully answered? | Audit / blind files (in `targets/`) | Own attack, one line | Text changes |
|---|---|---|---|---|---|
| N078 | **KEEP** | Yes, to first order in log P, for all t except one boundary case. The source asks no precise question; the sheet says so | `gef-linear-statistics-critical/`: `audit_hostile_A`, `_A3`, `_A4`; `blind_reconstruction_A` (level 1, all statements). t = cr³: `gef-linear-statistics-2/`, both checks. Other regimes: `gef-deviations/`, both checks; t ≪ r: N077 | Critical point s = −2/π, slope 4/A_±, p″(0) and p(−2/π) recomputed; they agree, and neighbouring regimes fit together | optional: 10 |
| N080 | **KEEP, TEXT** | Yes: the best exponent is 2, and it is attained | `rademacher-exponent-2/`: `audit_hostile_A`, `audit_hostile_S`; `blind_reconstruction_A` (level 1, other method). Hadamard gaps: `hadamard-log-power/`: `audit_hostile_A`, `blind_reconstruction_B` (level 2) | Steps 1, 2, 3, 7 and the example derived again; product sets and lacunary sums do not break the bound | needed: 7 |
| N087 | **KEEP** | Yes: every power p > 1 is possible and no power p < 1. Open is p = 1 itself (a logarithm); all texts say it | `nodal-concentration-exponent/`: `audit_hostile_A`; `blind_reconstruction_A` (level 1) | Error budget of the upper bound and cost of the lower bound derived again; a small simulation of 7 tilted laws is consistent with the linear bound | optional: 8 |
| N095 | **KEEP, TEXT** | Yes for the two ensembles that the source treats as examples. Not for every field or ensemble in the source; there the statement is false | `nodal-upper-tail-high-dimension/`: `audit_hostile_A`; `blind_reconstruction_A` (level 2 for the core estimate). Lower tails: `kostlan-lower-tail/`, `trig-lower-tail/`, both checks each | Main lemma and the selection of points derived again line by line: correct; the three bounds for many components agree with each other | needed: 1–6; optional: 9 |

The quoted questions were compared with the arXiv sources, the words by a script; they are exact. For the main targets, the md5 of every audit and reconstruction file is the one in its `AUDIT.md`, so nothing was changed after the verdicts. The papers with these main theorems have two paper audits each, all "accept with fixes" without fatal or major points.

## N078
- The source says only that "there have been no results" for t comparable to r or much larger. So "solved" rests on the reading of the sheet: first-order asymptotics of log P. The excluded case (±h ≤ 0, t/r³ → ‖h‖₁/π) and the missing closed formula for p are named on the sheet, in `our_status` and in the short title.
- p″(0) = πζ(3)/4 gives exactly Tsirelson's σ² = ζ(3)/(16π). For p(−2/π) I evaluated the partition function up to N = 102400: extrapolated 0.40131, claimed (log 2π − γ)/π = 0.40128. This uses the same density of the zeros as the project's proof, so it tests the calculation and not the method.
- Item 10 (optional): `our_status` names a large deviation principle from an unpublished thesis as a tool. The two bounds that are needed have direct proofs by now.

## N080
- The source has a remark, not a question ("The power 6 … is not the best possible"). The variant in which an event of small probability is discarded is named as open.
- `audit_hostile_S` is by the author of the weaker theorem. The fully independent check of the final theorem is the reconstruction; `AUDIT.md` says so.
- Item 7: the short title says "and 2 is optimal" for both classes. For Hadamard gaps this is proved only for the frequencies 2^k. `hadamard-log-power/AUDIT.md` forbids the wording "optimal for every Hadamard spectrum".

## N087
- The theorem of the source has an arbitrary C(ε). So the restriction n ≥ n₀(ε) loses nothing for the question, and the texts say that no variance bound follows.
- The power 3/2 of the logarithm in the paper (5/2 on the sheet) has one independent check; the sheet says so.
- Simulation: n = 40, 60 samples per law. The mean changed by at most about 0.06·η·n² for relative entropy η(2n+1). This is weak evidence: n is small, and the smaller effects are of the size of the noise.

## N095
- The source says "other ensembles considered here" and names none in the question. Its Section 2 treats exactly two, trigonometric polynomials with frequencies in a cube and Kostlan's ensemble. So "the ensembles that the question names" is not right (items 2, 4, 5, 6). Question 7 in Sodin's lecture notes of 2016, whether the result extends to functions that do not solve the Helmholtz equation, is answered too: yes.
- Item 1: the short title says "band-limited ensembles" without restriction. The upper tail at the natural speed is proved on the torus ℝ^m/2πℤ^m and on round spheres only; on other manifolds it is open.
- Item 3: `our_status` begins with "passed hostile audit and blind reconstruction" but contains statements without a blind reconstruction. The sheet says it, `our_status` does not. `status_audit_3.md` proposed this at 07:52; it was not applied.
- Item 9 (optional): the restatement on the sheet asks for "the tame parametric ensembles" in general. That is false by item (23)(c) of the sheet, applied to f_L(x) = F(Lx). This one-line consequence is mine and was read by nobody else.

## Not done
I did not check the proofs line by line, except for the steps named above. I relied on the audits for the rest, in particular for Sections 4–10 of the main proof of N095. New literature searches were short (arXiv and web, N087 and N095; arXiv only, N078 and N080); no earlier solution was found.
