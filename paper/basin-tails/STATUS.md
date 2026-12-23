## Version 1.2 (19:35 PT, 22 December 2026): both bounds have been improved since; the paper stays FINAL

The abstract, Section 1.2 and Section 7 now say that e^(−CN^(7/5)) ≤ P{N_z ≥ N} ≤ Ce^(−cN) for all N ≥ 1 (`paper/allocation-tails`, Theorem 2). New: a second note at the beginning of Section 7 and a note at its end, which excludes γ(N) ≍ N² log N. New reference [Iva2].
No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `2c5981ac8a2d2340f6144a05aa16a2cc`, `main.pdf` md5 `e5e887532f6bfc1db9f84a3028a78219`, 14 pages.
The text before (commit 807d3bcb): `main.tex` md5 `389fc87dbae404533fbd8555546e485d`, `main.pdf` md5 `99988a1a3b128f3223f35b314ddeda28`. The record of that text follows.

## Version 1.1 (02:15 PT, 22 December 2026): the upper bound for the probability has been improved; the paper stays FINAL

Theorem 2 has been improved since: P{N_z ≥ N} ≤ Ce^{−cN} (sheet N066, `targets/basin-counts-chains/AUDIT.md`). Changed: a sentence in the abstract, a note in brackets in Section 1.2, a dated note at the beginning of Section 7, the first sentence of Section 7.3; reference [N066] added. The note also says that estimate (M2) holds with α = 1. This is a direct consequence of the theorem on the sheet, noticed by the recorder of N066 and checked again for this version. The order of decay is still open. Theorems 1 and 2 and all other sentences are unchanged; they are true, but Theorem 2 is no longer the best known bound.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
Acknowledgments: standard acknowledgment sentence.
13 pages. `main.tex` md5 `389fc87dbae404533fbd8555546e485d`, `main.pdf` md5 `99988a1a3b128f3223f35b314ddeda28`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `416c53dc6c2fd61199f22e6f277a7dfd`, `main.pdf` md5 `ce8e30484b7962747873db78c9f7bd3e`; its record follows.

# basin-tails (P037-Q4): paper status

**Title.** Tails of the number of neighbouring basins for the gradient flow of the Gaussian entire function potential
**Author.** Curated by Paata Ivanisvili
**Files.** `main.tex` (560 lines), `main.pdf` (13 pages, amsart; pdflatex run three times, no warnings, no undefined
references, no overfull boxes), `code/` (scripts with outputs, every file < 25 KB), `REVISIONS.md` (changes made after the
paper audits).
**Status.** **FINAL** (2026-12-06 10:38 PT): both paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`) returned PASS WITH MINOR REVISIONS; after the revisions (details in `REVISIONS.md`) both re-reviews returned **PASS**.

## Problem addressed
Nazarov, Sodin, Volberg, *Transportation to random zeroes by the gradient flow*, GAFA 17 (2007), Section 12.3
("Statistics of the basins"), Question 12.4 (page 50 of arXiv:math/0510654v3), quoted verbatim in Section 1.1:
"Find the order of decay of P{N_z > N} as N → ∞." The order of decay **remains open**; the paper proves two-sided bounds.

## Results
| | statement | where |
|---|---|---|
| Theorem 1(a) | P(N_0 ≥ N) ≥ exp(−½N² log N − 4N²) for N ≥ 100 | §4 |
| Theorem 1(b) | P(N_0 ≥ N) ≥ e^{−63009} exp(−½N² log N − 4N²) ≥ exp(−22735 N² log N) for N ≥ 2 | §4 |
| Theorem 2 | P(N_0 ≥ N) ≤ C exp(−c √N (log N)^{3/2}) for N ≥ 2 (c = c_0/256, c_0 from NSV Thm 1.4) | §5 |

Novelty is stated as "new as far as we can tell". Theorem 2 is presented as a short consequence of NSV Theorems 1.2 and 1.4.

## Contents
1. Introduction: verbatim quotation of the question with its location, Theorems 1 and 2, the gap (1.2),
   ideas, novelty, Figure 1 (basins of the model flower for N = 12; regions of Section 3 for N = 100).
2. Preliminaries: notation and P_0 from the companion preprint [Iva]; "0 lies in a basin" kept as a separate
   a.s. event (not added to P_0); Lemma NS = [Iva, Lemma 7.3]; deterministic toolkit = [Iva, Lemmas 2.1, 2.2, 8.2, 8.3];
   NSV Theorem 1.2 (partition) and Theorem 1.4 (long gradient curve) quoted verbatim, with NSV's definition of Q(w,s).
3. The robust flower: g(z) = z(z^N − 2^{−N}), ε_N = 2^{−N−1}/(100N); coordinate z = ½e^{v/N}; Lemmas 3.1–3.6
   (coordinate change, perturbation estimates, sign conditions, saddle box, funnel, centre); Proposition 3.7.
4. Lemma 4.1 (probability of the Gaussian ball around λ_N g), proof of Theorem 1, Remark 4.2,
   Remark 4.3 (labelled "conditional on [Kri06]; not part of Theorems 1 and 2").
5. Lemma 5.1 (area: N_0 ≤ 4ρ² − 1 if all basin closures meeting D̄(0,ρ) have diameter ≤ ρ), Lemma 5.2
   (diameter via NSV Thm 1.4 and a union bound over unit-grid squares), proof of Theorem 2, Remark 5.3.
6. Numerical evidence (explicitly not used in proofs): separatrix tracing (Table 1; robustness claim stated for
   N = 100 only), stress test with perturbations normalised by their true sup norm (N = 20, 40, 100), constant checks,
   bound (4.1), figure, Monte Carlo data from [Iva, §11].
7. The remaining gap: limits of the area argument; what a basin with N neighbours contains; estimates (M1)
   saddle overcrowding (with the local repulsion result of [HOR25] as context) and (M2) length version of the long
   gradient curve theorem, with a heuristic
   N^{κα/(κ+α)}; what would close the gap; no conjecture.

## Code (`code/`, run as `python3 name.py > name.txt`)
| script | output | runtime | result |
|---|---|---|---|
| `sim_flower.py` | `sim_flower.txt` | ≈ 3.5 min | 6 runs (N = 30, 60, 100; perturbation scales 1–3000, normalised by Σ_k\|h_k\|): all saddles join o to b_k |
| `stress_flower.py` | `stress_flower.txt` | ≈ 19 min | Part 1: true sup norms of the Table 1 perturbations are 0.23–0.33 sε_N. Part 2 (true sup norm 3000ε_N; constants and Blaschke factors at the saddle, 8 phases each; 3 random polynomials): N = 100 all 19 intact; N = 40: 4 Blaschke factors break it; N = 20: all 8 constants and 5 Blaschke factors break it |
| `check_constants.py` | `check_constants.txt` | ≈ 3 s | Part A: all inequalities of Lemmas 3.2, 3.3, 4.1 and Thm 1(b) hold; Part B: all grid margins positive |
| `margins.py` | `margins.txt` | ≈ 3 s | model (h = 0) margins; model saddle at x = ℓ + 0.0228 for N = 100 |
| `lemmaG_check.py` | `lemmaG_check.txt` | < 1 s | exact (4.1) exceeds ½N² log N by ≤ 1.91N² (100 ≤ N ≤ 2000), 1.232N² at N = 3·10⁴, 1.206N² at N = 10⁶; limit 2 log 2 − ¼ ≈ 1.136 |
| `figure_flower.py` | `fig_flower.pdf`, `fig_flower.txt` | ≈ 15 s | Figure 1; grid basin areas 3.153 (central), 3.140–3.142 (petals) |

Script labels use the paper's notation (ℓ, Δ, m, Λ).

## Fixes and checks relative to the target notes and audits
- NSV numbering checked against `data/src/P037/intro_a.tex` and `data/pdf/P037.txt`: Thm 1.2 partition,
  Thm 1.3 diameter, Thm 1.4 long gradient curve, Thm 1.5 distance to the sink, §6 proof of Thm 1.4, §8.1 length
  and area estimate, §9 lower bounds of Thms 1.3 and 1.5, Lemmas 2.4–2.6 on T_w.
- "0 lies in a basin" is not added to P_0; it is a separate hypothesis where needed (Lemma 5.1 and the proof of
  Theorem 2) and a conclusion in Proposition 3.7 (there D̄(0,¼) ⊂ B(o)).
- "Basin closure" used where needed (Lemmas 5.1, 5.2; (M2)).
- Krishnapur remark: conditional, stated as an upper bound for discs of fixed radius; the two-sided form only
  for radius ≥ 0.51; radii growing with N not covered. The quoted statement of [Kri06, Theorem 1] was compared with
  the arXiv abstract page of math/0510588 (identical); the localised generalisation in Remark 4.3 is not proved.
- Correction to `targets/basin-tails/NOTE.md`: in the heuristic of §7, (M1) and (M2) are needed **together**;
  neither alone improves Theorem 2, and together they improve it only if κ(2α − 1) > α (e.g. κ = 2, α = 1 gives N^{2/3}).
- All constants of Sections 3–4 re-derived by hand and by `check_constants.py`.
- Cross-references to the companion preprint checked against `paper/gef-basins/main.tex`.
- Hygiene: the required acknowledgment sentence is the last line before the bibliography and appears nowhere else; PDF metadata
  contains only title and author (creator and producer empty); figure PDF has no metadata; no third-party sources saved.
- Revisions after the two paper audits (see `REVISIONS.md`): '≈ −0.9n²' corrected to '= −0.9n² + O(n)'; Remark 3.8(i) now
  uses the argument of Lemma 5.1 for the N + 1 basins (diameter ≥ ½√(N+1)); the robustness claim is restricted to N = 100,
  with a new sup-norm stress test showing breakdown for some perturbations at N = 20 and 40; the omitted NSV passage is
  described, including the 'Clearly' sentence corrected by Lemma 2.1; optional items applied except audit 1, item 7, and
  the publisher of [NS10].

## Unresolved
- The order of decay in Question 12.4 (gap √N (log N)^{3/2} versus ½N² log N in the exponent).
- Remark 4.3 (generalised Krishnapur bound) and the estimates (M1), (M2) are unproved and labelled as such.
- Paper audit 1: PASS WITH MINOR REVISIONS (2026-12-06 09:10 PT; l. 122 '≈ −0.9n²' → '= −0.9n² + O(n)'; Remark 3.8(i): cite the proof of
  Lemma 5.1 for the N+1 basins (diameter ≥ ½√(N+1)) instead of Remark 5.3(ii); constants 22735, 63009 match the record). Paper audit 2:
  PASS WITH MINOR REVISIONS (R1 stress-test claim, R2 = Remark 3.8(i), R3 omitted passage). **Revisions applied, awaiting
  confirmation by both auditors.**
- Paper audit 2 re-review: **PASS** (2026-12-06 10:25 PT; its tracer reproduces the new stress test at N = 40, 100). Paper audit 1 re-review: **PASS** (2026-12-06 10:38 PT; both required items fixed, no new errors, clean compile, 13 pages). **Paper FINAL.**
