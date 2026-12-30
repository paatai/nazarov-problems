Curated by Paata Ivanisvili

# INTEGRATION — target `heat-smoothing-7` (N213)

Proposals for the coordinator, 30 December 2026, 01:15 PT. None of the central files was edited. N213 keeps `literature_status: PARTIALLY SOLVED`, `progress: partial`, `result: partial`; the counts do not change.

**Form of the paper.** A new paper, `paper/heat-smoothing-one-logarithm/` ("Heat smoothing on the Hamming cube for exponents between two and four", 8 pages, draft), because the method and the result stand on their own. The papers `heat-smoothing-real` and `heat-smoothing-l4` are final and are not changed; their statements stay true.
**Places for a stronger theorem** (three helpers work on the full rate c_p d for 2 < p < 4): comment lines "PLACE" in `main.tex` (after Theorem 1.1, Section 1.4, after Remark 8.2) and in item (ix) of the sheet. The title of the paper fits both versions.

## (a) `problems.yaml`, N213

**`our_status`** (complete new field):

> verified (passed hostile audit and blind reconstruction) — partial (modest): equivalent forms, special levels, for p > 2 a reduction to one inequality for nonnegative functions and a special class of functions, for 2 < p ≤ 4 the rate c·d/log(ed) with an absolute constant (one logarithm better than the best known rate), and for p = 4 in Gauss space explicit rates in all dimensions on eight finite windows of Hermite degrees. Let f be a real function on {−1,1}ⁿ with Walsh spectrum in {|S| ≥ d} (a tail function of level d). For each fixed p the weak form ‖Δf‖_p ≥ c′d‖f‖_p implies the conjecture ‖e^{−tΔ}f‖_p ≤ Ce^{−cdt}‖f‖_p (known in substance); together with tensor powers this makes the weak form, the conjecture and its form with C = 1 equivalent. For levels d ≥ θn they are equivalent to the dimension-dependent Bernstein inequality ‖Δg‖_p ≤ (1−c)n‖g‖_p for polynomials g of degree at most (1−θ)n; this holds for p = 6, 10, 14, … and θ > 1 − 2/p, because Σ_i‖D_ig‖_p^p ≤ (p/2)k‖g‖_p^p if deg g ≤ k and p/2 is odd, and the inequality at an exponent q implies it at every odd multiple of q. Near the top level the conjecture holds with the sharp rate (constant K_p^{n−d}) and with C = 1 for n − d ≤ (n/20)^{1/α_p}, in every Banach space for n − d ≤ √(n/2); functions with narrow spectrum satisfy it in every Banach space; for p = 6 the best constant in the weak form is at most 0.3673 (exact arithmetic). For every p > 2: (a) let H = sgn(f)|f|^{p/2}, let 𝒫_j be the space of functions of degree at most j, and for R ≥ 0 let 𝔇_s(R) = Σ_{j<n} dist(R, R^s𝒫_j)², with distances in L²; then E HΔH + 𝔇_{2/p}(|H|) ≥ d·E H², so the conjecture for p follows from the inequality 𝔇_{2/p}(R) ≤ C·E RΔR for all R ≥ 0, in which the signs of f play no role; this inequality is open; (b) ‖Δf‖_p ≥ (2(p−1)/(p²−2p+2))·d‖f‖_p if |f| is a product of functions of one variable, with arbitrary signs of f; if |f| is such a product on every leaf of a decision tree of depth D < d, the same holds with d−D in place of d; (c) the conjecture for p is equivalent to an approximation property: for g of degree at most k with ‖g‖₂ ≤ 1 the function sgn(g)|g|^{2−2/p} is close in L^{p′} to functions of degree O(k); (d) the spaces of tail functions of level d are not K-closed in (L², L^∞) uniformly in d, so this usual sufficient condition for interpolation between L² and L^∞ is not available; (e) the conjecture for p is equivalent to a norming form: there are c > 0 and C such that for all g of degree at most k and all D ≥ max(1, Ck) the function sgn(g)|g|^{2/p} has L^p distance at least c‖g‖₂^{2/p} from the tail functions of level D (explicit constants in both directions). For 2 ≤ p ≤ 4 and all tail functions f of level d: ‖e^{−tΔ}f‖_p ≤ exp(−c·d·t/log(ed))‖f‖_p for all t ≥ 0, ‖e^{−tΔ}f‖_p ≤ exp(−c·d·t/log(e/t))‖f‖_p for 0 < t ≤ 1, ‖Δf‖_p ≥ c(d/log(ed))‖f‖_p and E|f|^{p−2}fΔf ≥ c(d/log(ed))E|f|^p, with an absolute constant c > 0, also for functions with values in a Hilbert space and in Gauss space in all dimensions; the proof uses a function of two times, E(e^{−TΔ}((e^{−tΔ}f)²))^{p/2}, whose logarithm is almost convex along lines (new as far as we can tell; it removes one of the two logarithms of Cortooms' rate for these p, nothing new for p > 4). Gauss space ℝ^m, L = −Δ + x·∇, p > 2: the analogue ‖e^{−tL}f‖_p ≤ e^{−cdt}‖f‖_p for polynomials f whose Hermite expansion has only degrees between d and D, for all m, d, D, follows from the conjecture on the cube and is open for m ≥ 2 (for 2 < p ≤ 4 it holds with c·d/log(ed) in place of cd). It is equivalent to a comparison with functions of one variable at a slower time εt. At the same time t this comparison is false for every p > 2, so functions of one variable are not extremal: for p = 4 the function 248 − 272|x|² + 43|x|⁴ − |x|⁶ on ℝ² has only degrees 4 and 6 and E f³Lf/E f⁴ = 3.4033…, while this quotient is larger than 3.41 for every function of one variable with degrees 4, 5, 6. For p = 4 there is a criterion for E f³Lf ≥ λE f⁴ that does not depend on m (a finite semidefinite program for each pair d, D), and with exact rational certificates the inequality is proved in every dimension for (d, D; λ) = (1,3; 0.92), (1,5; 0.89), (2,4; 1.76), (2,6; 1.68), (3,5; 2.57), (3,7; 2.43), (4,6; 3.36), (5,7; 4.10); these constants are within 4% of the best ones, which are not the same in all dimensions. Nothing follows for tails without an upper bound for the degree, and nothing for the cube. New as far as we can tell; elementary, except for the computer-assisted certificates. Settled in the literature: for 1 < p < 2 the conjecture is false, also in the weak form (Heilman–Ivanisvili, note of 18 Nov 2026 and arXiv:2612.36345 of 22 Dec 2026, unrefereed, automated assistance disclosed by the authors; the curator of this collection is a co-author; in the examples d/n → 0); for p ≥ 2 one has ‖e^{−tΔ}f‖_p ≤ e^{−λt}‖f‖_p with λ = ((p−1)/(256p²))·d/(1+⌊log₂ d⌋)² (Cortooms, preprint of 17 Dec 2026, unrefereed, automated assistance disclosed by the author; also for E|f|^{p−2}fΔf and for values in a Hilbert space). Both proofs were checked independently twice by this project. Open: the conjecture for every p > 2 (for 2 < p ≤ 4 the last factor log(ed), for p > 4 the factor (log d)²), also in Gauss space for m ≥ 2; for 1 < p < 2 the best power of d and the levels d ≥ θn

**`short_title`:** `Heat smoothing for functions on the Hamming cube with spectrum above level d: false for 1 < p < 2, open for p > 2 (rate d/log(ed) for 2 < p ≤ 4); equivalent forms, special classes, and p = 4 in Gauss space on windows of degrees`

**`papers`:** `heat-smoothing-real`, `heat-smoothing-l4`, `heat-smoothing-one-logarithm` (draft). **`target`:** keep `heat-smoothing-real` (first target) or set `heat-smoothing-7` (newest); the coordinator decides.

**`status_refs`:** keep all present entries. In the entry of B. Cortooms replace "rate c_p d/(log d)² for p ≥ 2" by "rate c_p d/(log d)² for p ≥ 2, also for E|f|^{p−2}fΔf and for functions with values in a Hilbert space".

**`keywords`:** add `parabolic frequency function`, `log-convexity`, `Ornstein–Uhlenbeck semigroup`.

## (b) Lines for the central files (the time is set by the coordinator)

**`catalog/openness/G_prob_comb.md`**, block of P125-Q2, after the line of 2026-12-22 (07:15 PT):

> - 2026-12-30 (hh:mm PT): **further partial result of this project for 2 < p ≤ 4** (sheet N213, item (ix); hostile audit and blind reconstruction VALID, `targets/heat-smoothing-7/AUDIT.md`). For 2 ≤ p ≤ 4, all n ≥ d ≥ 1 and all tail functions f of level d: ‖e^{−tΔ}f‖_p ≤ exp(−c d t/log(ed))‖f‖_p for t ≥ 0, ‖e^{−tΔ}f‖_p ≤ exp(−c d t/log(e/t))‖f‖_p for 0 < t ≤ 1, and E|f|^{p−2}fΔf ≥ c(d/log(ed))E|f|^p, with an absolute constant c > 0; also for values in a Hilbert space and in Gauss space in all dimensions. So for these p one of the two logarithms in Cortooms' rate d/(log d)² is removed. Literature status unchanged: PARTIALLY SOLVED; a search of 2026-12-30 found no better rate for p > 2. Open: the conjecture for every p > 2 (for 2 < p ≤ 4 the last factor log(ed)), also in Gauss space for m ≥ 2; for 1 < p < 2 as above.

**`catalog/recheck/LOG.md`**:

> - 2026-12-30, hh:mm PT: **sheet N213: new item (ix), stays partial.** For 2 < p ≤ 4 the heat smoothing rate c·d/log(ed) with an absolute constant (before: Cortooms, c_p·d/(log d)²), also for values in a Hilbert space and in Gauss space. Hostile audit VALID with small fixes, blind reconstruction of level 1 VALID with absolute constants. New paper `heat-smoothing-one-logarithm` (8 pages), draft. No label and no count changed.
>   *Files changed:* `problems.yaml` (N213), `catalog/openness/G_prob_comb.md` (P125-Q2), `problems/N213-…/problem.tex`, `targets/heat-smoothing-7/`, `paper/heat-smoothing-one-logarithm/`, `PROGRESS.md`, `STATE.md`.

**`PROGRESS.md`**:

> - 2026-12-30 hh:mm PT — **N213 (stays partial): heat smoothing with one logarithm for 2 < p ≤ 4.** The conjecture of Mendel and Naor asks for ‖e^{−tΔ}f‖_p ≤ e^{−c_p d t}‖f‖_p for functions f on the Hamming cube without Fourier terms of degree less than d. For 2 ≤ p ≤ 4 it holds with the rate c·d/log(ed), c absolute (before: c_p·d/(log d)², Cortooms), and for 0 < t ≤ 1 with the rate c·d/log(e/t); also for the weak form, for values in a Hilbert space and in Gauss space. The proof uses a function of two times, E(e^{−TΔ}((e^{−tΔ}f)²))^{p/2}, whose logarithm is almost convex along lines; it needs p ≤ 4. Open: the last logarithm for 2 < p ≤ 4, and everything for p > 4. `targets/heat-smoothing-7/AUDIT.md`. New paper `heat-smoothing-one-logarithm` (8 pages), draft. The counts do not change.

**`STATE.md`** (current run):

> - 2026-12-30 hh:mm PT: N213, target heat-smoothing-7 (Theorems A, B, C) recorded: sheet item (ix), paper `heat-smoothing-one-logarithm` (draft; two paper audits to be assigned, not to the integrator, who was the hostile auditor). Three helpers work on the full rate c_p d for 2 < p < 4; the places for it are marked "PLACE" in the paper and on the sheet.

## (c) Files created or changed (all paths relative to `integration/n213A/`)

| File | md5 | State |
|---|---|---|
| `problems/N213-heat-smoothing-conjecture-mendel-naor-real-value/problem.tex` | 87bebb1def0190533c77cc8529f5e21c | changed; base md5 7fdd80e3ee4f584be30fb557ebe5aebc (branch at c817dcbb8) |
| `problems/N213-heat-smoothing-conjecture-mendel-naor-real-value/problem.pdf` | 3a9316f6e9b3cda264317f6e8578987b | changed (12 pages, no warnings) |
| `paper/heat-smoothing-one-logarithm/main.tex` | 26d4e72d5eb3bd6fe191150226564202 | new |
| `paper/heat-smoothing-one-logarithm/main.pdf` | 2445d928b44bd4fcaaa3a6bfdc9e4dd5 | new |
| `paper/heat-smoothing-one-logarithm/STATUS.md` | 501d3c06022622a661f39044a0c40c4a | new |
| `paper/heat-smoothing-one-logarithm/code/check_formulas.py` | 23273d9a01854d275ace2c6b69e9b91c | new |
| `paper/heat-smoothing-one-logarithm/code/check_formulas_output.txt` | 92412726d0632f0f627403f4a33fa8b7 | new |
| `targets/heat-smoothing-7/AUDIT.md` | 8f0a7d20c09a9fa393f1daa5b8ee124e | new |
| `targets/heat-smoothing-7/constructor_A.md` | b2bf1cf2ccb2adfe1698e4ca880d9e5f | audited text with dated notes |
| `targets/heat-smoothing-7/blind_statements_A.md` | fb683ae2093522afe539dcb5dbc025d8 | copy of the record, unchanged |
| `targets/heat-smoothing-7/audit_hostile_A.md` | 2c1fa7975548facf0862819b34194e55 | copy of the record, unchanged |
| `targets/heat-smoothing-7/blind_reconstruction_A.md` | d8f5f39ec719f3aa4ad3b0d023d67b7c | copy of the record, unchanged |
| `targets/heat-smoothing-7/MAIN_READY.txt` | bb5c101151373461609b1b34214beaa4 | copy of the record, unchanged |
| `targets/heat-smoothing-7/code_A/`, `code_audit_A/` | – | copies; from `code_A` only the five programs that the constructor text names |
| `targets/heat-smoothing-7/INTEGRATION.md` | – | new (this file) |

Not included: `notes_A.md` (work in progress on the full rate, sections 1.30–1.49) and the other programs of `code_A`, which belong to it.

## (d) Changes on the sheet N213

Header (literature status, our progress); Cortooms item (one sentence); "What remains open"; statement (G) in (viii); new item (ix) with the main ideas and how it was checked; "Still open"; Credits (Cortooms, Poon); audit records; paper on (ix); one reference (Poon). All other text is unchanged (compared with `diff`).

## (e) Open points

1. The paper needs two audits by readers who did not take part. The integrator was the hostile auditor of the target. Section 7.2 (Theorem 1.2 in Gauss space) and the density argument at the end of Section 7.2 are new and were not checked by anybody else.
2. The sheet states the result in Gauss space for the bounds only; it was checked by the hostile auditor, not by the blind reader.
3. If the full rate c_p d for 2 < p < 4 is proved, change the places marked "PLACE" in the paper and on the sheet, the header of the sheet, `our_status` and `short_title`.
4. Not opened: Meyer 1984 (cited through Mendel–Naor, Lemma 5.4), and the articles of Eskenazis–Ivanisvili and Ivanisvili–Nazarov (data taken from the sheet).
