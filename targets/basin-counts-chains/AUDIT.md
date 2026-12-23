Curated by Paata Ivanisvili

# AUDIT — target `basin-counts-chains` (problems N067(b) and N066; follow-up of `maxima-basin-tails` and `basin-tails`; December 2026, PT)

**Claims.** f is the Gaussian entire function, U = log|f| − ½|z|², and the basins are those of the gradient flow of U towards the zeros. N_z is the number of basins that are neighbours of the basin of z; M(p) is the number of basins whose closure contains the local maximum p; P⁰ is the Palm probability of the local maxima. With absolute constants C, c > 0:
1. (N067(b)) e^{−Cm log m} ≤ P⁰{M ≥ m} ≤ Ce^{−cm} for all m ≥ 2. So −log P⁰{M ≥ m} = m^{1+o(1)}.
2. (N066) P{N_z ≥ N} ≤ Ce^{−cN} for all N ≥ 1.
3. (Chains) The outer probability that there is a compact connected set K that meets [0,1]², contains at least N zeros, and has a point o to which every point of K is joined by at most two gradient arcs, is at most Ce^{−cN}.
4. (Deterministic) M(p) ≥ |A(p)|/π, where A(p) is the set of points whose gradient curve starts at p.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 09853ca22d870aa7a89be679b22cfacd (ddfc799fa34a3dc466bced4eaace1ba7 before the errata; this is the audited version) | statements and proofs |
| `audit_hostile_A.md` | 2d85bc09115d97031b2f7f24d5954d9d | hostile audit |
| `blind_reconstruction_A.md` | 7c363f815af71719b1eb6c47b31f4c66 | blind reconstruction, level 1 (final version) |
| `blind_statements_A.md` | d3b641a537f875104674b0962d5be896 | the statements given to the blind reader |
| `code_A/`, `code_audit_A/` | | numerics (evidence only) |

## Verdicts: VERIFIED
- **Hostile audit A** (finished 21 December 2026, 23:48 PT): VALID, no mathematical fix. Two complete readings; every constant recomputed; the file did not change.
- **Blind reconstruction A** (level 1, from `blind_statements_A.md`; final version on file 22 December 2026, 00:00 PT): VALID for all four claims, own complete proofs; no correction of the statements.
- *Third reading.* The recorder (who is the hostile auditor) read the blind reconstruction after his own verdict was on file and checked every lemma of it: no error found.
- *Independence.* The reader discloses (Section 9 of his file) that at about 23:58 PT, 21 December, a web search showed him an excerpt of the project's progress log with older bounds. His complete proofs were on file before that: the recorder read the version of 23:46 PT (md5 340e83d21fbf76d7093f6c2b7e1ab374), which contains all of them. In the final version he found only the changes of wording that the reader lists, and the new Sections 7–9.

**The two proofs are different.** Common: crossing arcs in every large cell, bounded joint densities at separated points, exponential moments of the number of zeros (Jensen), counting of connected sets of cells, Proposition 4.
| | constructor | blind reader |
|---|---|---|
| what is small along an arc | \|∇e^U\| = \|f′ − z̄f\|e^{−\|z\|²/2}: its integral is at most sup e^U, so zeros and deep places need no separate treatment | the change of U itself; cells where U is very low or very high are treated separately ("wild" cells, threshold C log R) |
| large values | exponential moments of Σ9^{−k}\|ξ_k(w)\|², row sums of covariances | exponential moments of ∫_A\|f\|²e^{−\|z\|²}: eigenvalues ≤ 1 and trace \|A\|/π of the concentration operator |
| conclusion | union bound over slow or high cells of side R | every finite set S of blocks is bad with probability ≤ δ^{\|S\|} |
| lower bound in 1 | the crest z^{R²}e^{z/R}, about 200R√log R pinned Taylor coefficients at one centre | e^{αζ²/2}, α = 1 − L^{−2}, on a strip of length L and width √log L; shift of the Gaussian measure, Šidák's inequality |

Both proofs give more than claim 3: the number of unit cells that meet such a set K has an exponential tail, with or without zeros. *Clarifications of the reader, taken over on the sheet N066:* the number two of arcs can be replaced by any fixed number, but not by an arbitrary finite number (then the probability is 1). In claim 4, |·| is Lebesgue (outer) measure, and nothing has to be proved if M(p) = ∞.

## Fixes
W1 (credit for the crest function: Nazarov–Sodin–Volberg, Section 9.2 with δ = 0, and Lemma 9.1) and W2 (time in the header): in `constructor_A.md`, "Errata after the audit"; W1 also on the sheet N067. W3 (the heuristics of Section 8 are not facts): they are not on the sheets.

## Known / new
- *Known:* basins have area π (Nazarov–Sodin–Volberg 2007, Theorem 1.2); a long gradient curve makes the gradient small in many separated squares, which is unlikely (Section 6 there); the crest and the pinning of coefficients (Section 9 there); the second moment of the number of maxima (Gass–Stecconi 2024).
- *New as far as we can tell:* claims 1–4. No tail bound for N_z or M was found (auditor: four web searches and five queries of the DOI registry on 21 December 2026; blind reader: own searches after his proofs were on file, same result; works citing the source were screened on 6 December 2026).
- The two upper bounds were predicted, with a plan of proof that uses cells of constant size, in `catalog/recheck/sweep2_C1.md` (leads 4 and 5).

## Status words and what stays open
Both sheets stay **partial**.
- *N067(b):* open is the factor log m, i.e. whether −log P⁰{M ≥ m} is of order m, of order m log m, or in between. Part (a) is unchanged (`../gef-basins/AUDIT.md`).
- *N066:* open is the order asked for in Question 12.4. Now cN − C ≤ −log P{N_z ≥ N} ≤ ½N² log N + 4N² for N ≥ 100; the lower bound for the probability is that of `../basin-tails/AUDIT.md`. Even the power of N is not known.
- The constants are absolute but not explicit, and extremely small (the constructor's proof needs cells of side about e^{40000}).

Recorded on the sheets N066 and N067, 22 December 2026.

## Remark: an estimate asked for in an earlier paper
`paper/basin-tails/main.tex`, Section "The remaining gap", lists as unproved the estimate (M2): the closure of the basin of the point 0 contains m points at mutual distances ≥ 1 with probability at most C exp(−cm^α), for some α > ½. It holds with α = 1: almost surely every point of the closure is joined to the zero by at most two gradient arcs (a boundary point lies on an ascending separatrix of a saddle, one of whose descending separatrices ends at the zero), so these arcs form a set K as in claim 3 without the condition on zeros, and K meets at least cm unit cells. (Remark of the recorder; not part of the audited files.)

## Outdated sentences in earlier papers (not changed)
- `paper/basin-tails/main.tex`: lines 47–51 (abstract), 101–113 (Theorem 2 and the gap), 122, 513, 522–527 (estimates (M1), (M2): "neither of which we can prove") give or discuss the older upper bound C exp(−c√N(log N)^{3/2}). The statements are true but no longer the best known. *(Done on 22 December 2026, 19:35 PT: dated notes in versions 1.1 and 1.2.)*
- `paper/gef-basins/main.tex`: line 907 ("We have no lower bound"; the conditional upper bound; the suggestion for M). *(Done on 22 December 2026, 19:35 PT: dated notes in versions 1.1 and 1.2.)*

## Update (22 December 2026)
N067(b): the factor log m is removed. P⁰{M ≥ m} ≥ e^{−Cm} for all m ≥ 1 (`../maxima-tail-exponential/AUDIT.md`), so −log P⁰{M ≥ m} is of order m, and the sheet N067 is solved. The upper bound of this target is used there unchanged. The heuristics of Section 8 of `constructor_A.md` for the order m log m are refuted.
