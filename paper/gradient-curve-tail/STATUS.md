Curated by Paata Ivanisvili

# gradient-curve-tail (problem N064): paper status

**Status: draft, waiting for the audit.** Version 3, draft 1, before the paper audits; 22 December 2026, 01:02 PT. Nobody except the writer has read the new text.
The record of versions 1, 2 and 2.1 is kept unchanged in `STATUS_versions_1_2.md`; `AUDIT_paper_*.md`, `code_audit*_v2/` belong to those versions.

**Title.** The length of the gradient curve to the sink for the Gaussian entire function: exact order of the tail (25 pages; the old title was "Tails of the length of the gradient curve to the sink for the Gaussian entire function potential").
**Question.** Nazarov, Sodin, Volberg, GAFA 17 (2007), Question 12.2: find the order of decay of P{ℓ_z > R}. Answered as printed; sheet N064: solved, 22 December 2026, 00:45 PT (`targets/gradient-curve-tail-3/AUDIT.md`).
**md5.** `main.tex` d6537d533ce24d67ba5a1feead8220f8, `main.pdf` 7f2428cacfe07baa4300817b4c5b7974, `code/check_spiral.py` 19c33769c481be406ff7da8917cd35f6, `code/check_spiral.txt` 4e6ac54a94c40adfbc6bb1c9173ab24a.

## Theorems
   10|
| Paper | Statement | State |
|---|---|---|
| Theorem 1.1 | exp(−26R^{3/2}(log R)^{1/4}) ≤ P{ℓ_z > R} ≤ exp(−cR^{3/2}(log R)^{1/4}), R ≥ R_0 | verified: two proofs, each with a hostile audit and a cross-check |
| Theorem 1.2 | the first inequality for R ≥ 5·10^{11}; limsup Λ(R)/(R^{3/2}(log R)^{1/4}) ≤ 4(6+1/π) | Theorem D of version 2 (two paper audits), proof unchanged |
| Corollary 1.3 | ce^{−Cφ} ≤ P{ℓ_z > R} ≤ Ce^{−cφ}, φ = R^{3/2}(log(R+1))^{1/4}, R ≥ 1; comparison with the distance to the sink | follows from 1.1; on the sheet |
| Theorem 1.4 | P{τ_z > t} = e^{−2t}; τ_0 is independent of the potential seen from the sink | Theorem B of version 2, proof unchanged |
| Proposition 1.5 | mean length π/4 | Proposition C of version 2, proof unchanged |
| Proposition 1.6 | P{ℓ_z > R} ≤ 5·10⁴R³e^{−4R} for R ≥ 1 | **new proof and new constants, checked only by the writer.** It implies item (ii) of the sheet (1.5·10⁶R⁴e^{−4R}, Theorem A of version 2) |

## Source of the proof of the upper bound, and deviations
Section 4 follows the second proof, `targets/gradient-curve-tail-3/exact_order_B.md` (md5 451f73d581b0ae6a60275b39f67a4652), with the lemmas of `blind_reconstruction_A.md` that it uses. Of the two verified proofs it is the shorter one and needs weaker tools. The other proof (`constructor_A_sharp.md`) is sketched in Remark 4.12. The structure is the same as in the source; the following steps are written differently and **should be checked first**.
   20|
1. *Lemma 3.3* (a long travel time and a long arc at depth s have costs that multiply), by the push-forward identity Lemma 3.2. It gives Proposition 1.6 in half a page, and it replaces Lemma 3 of the source (the very low part of the curve is short).
2. *Lemma 4.4*: one counting lemma for the discs on which (f'/f)' is almost constant, from the Dirichlet integrals of the truncations of log|h_q'| at all integer levels m. It replaces Lemmas B1, B5 and B6 (Caccioppoli's inequality in unit squares; rough discs) and Lemma 2 of `blind_reconstruction_A.md`. Part (b), without a logarithm, uses the level m = 0 only, as in the source.
3. *Lemma 4.5*: the crude length bound that follows. It is used twice: for levels 2^j > (log R)^{10}, and for points with a very small disc.
4. *Vitali's covering lemma* in place of Besicovitch's theorem; so the maxima are found in the disjoint discs D(p_i,ϱ_i/16), and X×Y has side ϱ/16.
5. *Lemma 4.1*: the constants are 16, 32, 96 (source: 42, –, 252), because |∂_xy U| ≤ A/4 is used. The corner of the path is chosen inside the disc (fix W1).
6. *Section 4.5*: area plus number of zeros of a union of unit cells, in place of Σ(1+n_λ).
7. *Proposition 4.11*: only the form with discs of radius 32√(log R) (Proposition B10), for arcs; Proposition 4 of `blind_reconstruction_A.md` is not needed.
8. *The remark after Proposition 4.9* (the factor √(log R) in the packing inequality cannot be improved, because of Theorem 1.2) is new.

   30|**Fixes demanded by the audits.** W1: Lemma 4.1. W2: not needed any more (if the neighbourhood contains very many zeros, the packing inequality is trivial). W3: Step 3 of Lemma 4.8. W4: end of Step 4. W5: not needed in the form of Corollary 1.3.

## Removed (all of it is in version 2.1, last commit before this version)
- Theorem A with the depth of the sink (cone radius, Palm law of the depth, Kac–Rice formula) and the remarks on the limits of that method: replaced by Proposition 1.6.
- The section with simulations; the scripts `code/sim_flow.py`, `check_grid.py`, `check_constants.py` and their outputs are not used by version 3.
- The section "The remaining gap" and all sentences that call the order open.
- The remark on the "naive spiral lemma" (one sentence at the definition of the strip remains), and two remarks on the travel time.

## Section 5 (lower bound)
The text of Section 6 of version 2.1. A comparison by program shows changes only in: the heading, the references to the theorem, one added sentence (the strip stays away from the ends of the arm), the remark removed, and the last remark rewritten. Numbers: 6.k is now 5.k for k ≤ 11, equations (6.k) are (5.k). `code/check_spiral.py` has the new numbers, without the part for the removed remark; the rerun gives the same values as before.
   40|
## Checks made by the writer
- Every inequality of Sections 3 and 4 was recomputed twice, the second time in the final text.
- Numerics, evidence only, not in the paper: E(time spent in {U ≤ −s}) = ½P{|ξ_0| ≤ e^{−s}} (proof of Lemma 3.3) in 40000 simulated curves, for six values of s: agreement within 1.4 standard errors. The bound (3.3) held in all cases tried. Constants of Lemma 3.3 (7.54 ≤ 8) and Proposition 1.6 (16e⁸+e⁴ = 47750 ≤ 5·10⁴): 30-digit arithmetic.
- New references: data checked in the DOI registry (Khavinson–Neumann, Khavinson–Świątek, D'Acunto–Kurdyka, Carleson–Gamelin, Mattila, Milnor, Ransford). Fatou's theorem: Milnor, 3rd edition, Theorem 8.6, read in the source; Carleson–Gamelin, Theorem III.2.2, from two works that quote it. Khavinson–Neumann, Proposition 1 and Theorem 1: read in arXiv:math/0401188v2.
- Build: pdfTeX, four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.

## Outside this folder, not changed
- Sheet N064: title and version of the paper; "Theorem D" is now Theorem 1.2; item (ii) can be replaced by Proposition 1.6 after the audit.
- `README.md`, `REPORT.md`: title and page number.
