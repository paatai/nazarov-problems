Curated by Paata Ivanisvili

# gradient-curve-tail (problem N064): paper status

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

Version 3, 22 December 2026, 01:56 PT. The record of versions 1, 2 and 2.1 is kept unchanged in `STATUS_versions_1_2.md`; `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `AUDIT_paper_*_v2.md`, `code_audit*_v2/` belong to those versions.

**Title.** The length of the gradient curve to the sink for the Gaussian entire function: exact order of the tail (25 pages; the old title was "Tails of the length of the gradient curve to the sink for the Gaussian entire function potential").
**Question.** Nazarov, Sodin, Volberg, GAFA 17 (2007), Question 12.2: find the order of decay of P{ℓ_z > R}. Answered as printed; sheet N064: solved, 22 December 2026, 00:45 PT (`targets/gradient-curve-tail-3/AUDIT.md`).
**md5.** `main.tex` 22f335914e7c6b6e69308d297a14248d, `main.pdf` 84b1f5ec206efa42acce81c46cb96032, `code/check_spiral.py` 19c33769c481be406ff7da8917cd35f6, `code/check_spiral.txt` 4e6ac54a94c40adfbc6bb1c9173ab24a.

## Paper audits of version 3
Both audited `main.tex` d6537d533ce24d67ba5a1feead8220f8 (25 pages) and found all statements correct and all proofs complete.
- `AUDIT_paper_1_v3.md` (md5 a0aeffa523b491b84af4e86e97ae5d07): ACCEPT WITH FIXES, 0 fatal, 0 major, 5 minor. Patch `code_audit1_v3/fixes.diff` 1350b3f796c4849f0cb9d8a88fe1ce97.
- `AUDIT_paper_2_v3.md` (md5 e5ba8d69c7cfd88d4f820179109afb2b): ACCEPT WITH FIXES, 0 fatal, 0 major, 4 minor. Patch `code_audit2_v3/fixes.diff` ba8bd3451110d1db266526efdd34f9b0.

**Applied.** Audit 1: M1 (remark after Proposition 4.9: optimality of √(log R) in the class of all K between R^{1/2}/log R and R^{1/2}, and the sentence of Section 1.3 that refers to it), M2 (abstract), M3 (credit for the tools of the proof of [NSV07, Theorem 4.3]), M4 (arXiv version of [KN06]), M5 ("as far as we can tell"). Audit 2: issues 2 (Borel subset), 3 (measurability of ϱ_q), 4 (fraction in Lemma 4.8). No theorem changed; the three changes inside proofs (audit 2) are clarifications.

**Deviation.** Audit 2, issue 1 concerns the same sentence of the abstract as M2 of audit 1; the text of audit 1 is used. The text of audit 2 ("Outside events of smaller probability ...") is not exact for the travel time: the bound for P{τ_0 > T} is exp(−R^{3/2}(log R)^{1/4}/32), of the same order as the bound of the theorem.

**Not changed** (audit 1: "no change necessary"): the letter M in the proof of Lemma 4.8. Both auditors note that `sim_flow.*`, `check_grid.*` and `check_constants.*` in `code/` belong to version 2.1 and should not accompany the paper; since 02:25 PT they are in `code_versions_1_2/`.

## Theorems
   10|
| Paper | Statement | State |
|---|---|---|
| Theorem 1.1 | exp(−26R^{3/2}(log R)^{1/4}) ≤ P{ℓ_z > R} ≤ exp(−cR^{3/2}(log R)^{1/4}), R ≥ R_0 | verified: two proofs, each with a hostile audit and a cross-check |
| Theorem 1.2 | the first inequality for R ≥ 5·10^{11}; limsup Λ(R)/(R^{3/2}(log R)^{1/4}) ≤ 4(6+1/π) | Theorem D of version 2 (two paper audits), proof unchanged |
| Corollary 1.3 | ce^{−Cφ} ≤ P{ℓ_z > R} ≤ Ce^{−cφ}, φ = R^{3/2}(log(R+1))^{1/4}, R ≥ 1; comparison with the distance to the sink | follows from 1.1; on the sheet |
| Theorem 1.4 | P{τ_z > t} = e^{−2t}; τ_0 is independent of the potential seen from the sink | Theorem B of version 2, proof unchanged |
| Proposition 1.5 | mean length π/4 | Proposition C of version 2, proof unchanged |
| Proposition 1.6 | P{ℓ_z > R} ≤ 5·10⁴R³e^{−4R} for R ≥ 1 | new in version 3; checked by both paper audits. It implies item (ii) of the sheet (1.5·10⁶R⁴e^{−4R}, Theorem A of version 2) |

## Source of the proof of the upper bound, and deviations
Section 4 follows the second proof, `targets/gradient-curve-tail-3/exact_order_B.md` (md5 451f73d581b0ae6a60275b39f67a4652), with the lemmas of `blind_reconstruction_A.md` that it uses. Of the two verified proofs it is the shorter one and needs weaker tools. The other proof (`constructor_A_sharp.md`) is sketched in Remark 4.12. The structure is the same as in the source; the following steps are written differently. Both paper audits checked all of them.
   20|
1. *Lemma 3.3* (a long travel time and a long arc at depth s have costs that multiply), by the push-forward identity Lemma 3.2. It gives Proposition 1.6 in half a page, and it replaces Lemma 3 of the source (the very low part of the curve is short).
2. *Lemma 4.4*: one counting lemma for the discs on which (f'/f)' is almost constant, from the Dirichlet integrals of the truncations of log|h_q'| at all integer levels m. It replaces Lemmas B1, B5 and B6 (Caccioppoli's inequality in unit squares; rough discs) and Lemma 2 of `blind_reconstruction_A.md`. Part (b), without a logarithm, uses the level m = 0 only, as in the source.
3. *Lemma 4.5*: the crude length bound that follows. It is used twice: for levels 2^j > (log R)^{10}, and for points with a very small disc.
4. *Vitali's covering lemma* in place of Besicovitch's theorem; so the maxima are found in the disjoint discs D(p_i,ϱ_i/16), and X×Y has side ϱ/16.
5. *Lemma 4.1*: the constants are 16, 32, 96 (source: 42, –, 252), because |∂_xy U| ≤ A/4 is used. The corner of the path is chosen inside the disc (fix W1).
6. *Section 4.5*: area plus number of zeros of a union of unit cells, in place of Σ(1+n_λ).
7. *Proposition 4.11*: only the form with discs of radius 32√(log R) (Proposition B10), for arcs; Proposition 4 of `blind_reconstruction_A.md` is not needed.
8. *The remark after Proposition 4.9* (the factor √(log R) in the packing inequality cannot be improved, because of Theorem 1.2) is new. Audit 1 found it true only if the proposition is used for more general K, and gave the present text (M1). That the proof of Proposition 4.9 works for these K was checked by audit 1 and, line by line, by the merger; audit 2 checked the balance of the costs for the smaller K, but not this extension.

   30|**Fixes demanded by the audits.** W1: Lemma 4.1. W2: not needed any more (if the neighbourhood contains very many zeros, the packing inequality is trivial). W3: Step 3 of Lemma 4.8. W4: end of Step 4. W5: not needed in the form of Corollary 1.3.

## Removed (all of it is in version 2.1, last commit before this version)
- Theorem A with the depth of the sink (cone radius, Palm law of the depth, Kac–Rice formula) and the remarks on the limits of that method: replaced by Proposition 1.6.
- The section with simulations; the scripts `sim_flow.py`, `check_grid.py`, `check_constants.py` and their outputs are not used by version 3. Since 22 December 2026, 02:25 PT, they are in `code_versions_1_2/` (older files of this folder call them `code/...`).
- The section "The remaining gap" and all sentences that call the order open.
- The remark on the "naive spiral lemma" (one sentence at the definition of the strip remains), and two remarks on the travel time.

## Section 5 (lower bound)
The text of Section 6 of version 2.1. A comparison by program shows changes only in: the heading, the references to the theorem, one added sentence (the strip stays away from the ends of the arm), the remark removed, and the last remark rewritten. Numbers: 6.k is now 5.k for k ≤ 11, equations (6.k) are (5.k). `code/check_spiral.py` has the new numbers, without the part for the removed remark; the rerun gives the same values as before.
   40|
## Checks made by the writer (before the audits)
- Every inequality of Sections 3 and 4 was recomputed twice, the second time in the final text.
- Numerics, evidence only, not in the paper: E(time spent in {U ≤ −s}) = ½P{|ξ_0| ≤ e^{−s}} (proof of Lemma 3.3) in 40000 simulated curves, for six values of s: agreement within 1.4 standard errors. The bound (3.3) held in all cases tried. Constants of Lemma 3.3 (7.54 ≤ 8) and Proposition 1.6 (16e⁸+e⁴ = 47750 ≤ 5·10⁴): 30-digit arithmetic.
- New references: data checked in the DOI registry (Khavinson–Neumann, Khavinson–Świątek, D'Acunto–Kurdyka, Carleson–Gamelin, Mattila, Milnor, Ransford). Fatou's theorem: Milnor, 3rd edition, Theorem 8.6, read in the source; Carleson–Gamelin, Theorem III.2.2, from two works that quote it. Khavinson–Neumann, Proposition 1 and Theorem 1: read in arXiv:math/0401188v2.
- Build: pdfTeX, four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.

## Who read what
The fixes were merged by the writer of version 3, who also read the merged version once completely. Nobody else has read the merged version; it differs from the audited one only by the fixes above.

## Outside this folder
- Sheet N064: the two sentences on the paper now describe version 3 (title, pages, contents). Item (ii) there is still the older, weaker bound; it can be replaced by Proposition 1.6.
- `README.md`, `REPORT.md`: title and page number.
