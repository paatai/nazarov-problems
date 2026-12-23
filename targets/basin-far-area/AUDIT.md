Curated by Paata Ivanisvili

# AUDIT — target `basin-far-area` (complement to problem N066, with one sentence on N063; December 2026, PT)

**Claims.** f is the Gaussian entire function, U = log|f| − ½|z|², B_z the basin of the gradient flow of U that contains z, a_z its zero, |·| the area.
1. (Theorem 1) For R ≥ 2 and 1 ≤ T ≤ R²/log R: c·exp(−CR⁴T^{−3/2}) ≤ P{|B_z∖D(a_z,R)| ≥ e^{−T}} ≤ C·exp(−cR⁴T^{−3/2}).
2. (Theorem 2) Put one uniformly distributed random point into each unit square of the lattice ℤ², all independent and independent of f, and let X_z be the number of these points in B_z. Then c·exp(−CN^{7/5}) ≤ P{X_z ≥ N} ≤ C·exp(−cN^{7/5}) for N ≥ 1.
3. (Lemma 3) For R ≥ 2, D ≥ C_0 log R, √D ≤ L ≤ 2R: P{there is a compact connected set of diameter ≥ L in D(0,R) on which U ≤ −D} ≤ C·exp(−cLD^{3/2}).
4. (Complement of the two checkers) For T ≥ R²/log R the exponent in 1 stays of the order R(log R)^{3/2}.

Nothing is claimed about N_z, the number of neighbours of B_z.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 5b7966012c06cd648f2e79a2575d89cb | statements and proofs; errata at the end (without them 7f8f379f4f0c817bf736f7080bab99cd, the audited version) |
| `audit_hostile_A.md` | 1cbde41477360e766fe606e5f7f928ad | hostile audit |
| `blind_reconstruction_A.md` | 41dfc32084278793b9a98097097f5b33 | blind reconstruction, level 1 |
| `blind_statements_A.md` | 6659d2caa0baaf578940460f0406fd58 | the statements given to the blind reader |
| `code_audit_A/`, `code_blind_A/` | | numerics (evidence only; the constructor made none) |

## Verdicts: VERIFIED
- **Hostile audit A** (final 22 December 2026, 05:42 PT): Lemma 3, both bounds of Theorem 1 and both bounds of Theorem 2 VALID; no mathematical fix; two fixes of credit (K1, K2) and one in the claim ledger (K3). It checked that the lower bound of Theorem 2 is not conditional any more: "Fact 5" of the blind sheet follows from Section 9 of the verified target `neighbour-tail-lower`.
- **Blind reconstruction A** (level 1, from `blind_statements_A.md`; first version 05:45 PT, final 05:59 PT): all claims VALID with complete own proofs, no correction of the statements; the lower bound of Theorem 2 under the hypothesis Fact 5. Before the final version the blind reader knew the verdict of the hostile audit and that it asks for credit to the source, but not its text.
- *Third reading.* The recorder (who is the blind reader) opened the constructor's report and the audit after his own report was final, and read both completely: no error found. He also derived Fact 5 from Section 9 of `../neighbour-tail-lower/constructor_A.md`: the ascending curves with |θ−θ_v| ≤ 3·2^{−n−3} arrive at the fork v at times ≤ 2E with speed ≤ 2g_j; their last pieces, of duration 1/(2g_j), lie in D(P_v,2) and cover an area ≥ ¾·2^{−n}(2g_j)^{−1}e^{−4E} ≥ e^{−5E}, E ≤ CN^{2/5}.

**The two proofs.** They have the same plan, which is that of Nazarov, Sodin and Volberg; the details are different.
| | constructor | blind reader |
|---|---|---|
| Lemma 3, from a curve to a disc | harmonic measure (Beurling's projection theorem) | equilibrium potential, capacity ≥ diameter/4 |
| lower bound of Theorem 1 | crest e^{ζ²/2+gζ}·ζ with slope 10R/T, all ascending curves from the zero | the same type of function with slope 8R/T; backward flow through a short section next to the zero, area by the flux |
| localization | diam B_z ≤ R⁴T^{−3/2} | diam B_z ≤ R⁴ |

*Numerics.* Auditor: the crest for 18 pairs (R,T), the covariances of the Taylor coefficients at different centres. Blind reader: the channel for 49 pairs (R,T) with random perturbations; 1223 simulated basins (mean area 0.9998π; P{|z−a_z| > R} = π^{−1}E|B_z∖D(a_z,R)| within the errors for R = 1.25, 1.5, 1.75, 2).

## Fixes (all applied: errata in `constructor_A.md`, sheet N066)
- K1: Theorem 4.3 and Sections 8.2 and 9.2 of the source named as the closest known results. K2: precedent for Poisson points in dimension d ≥ 3. K3: claim ledger.

## Known / new
- *Known in substance:* F. Nazarov, M. Sodin, A. Volberg, Geom. Funct. Anal. 17 (2007), 887–935 (numbers of arXiv v3): Lemma 3 for D ≥ log²R (Theorem 4.3); the upper bound of Theorem 1 for T ≤ R²/log²R (Section 8.2, T = R^{2−δ}); the lower bound for T = R^{2−δ}, 0 < δ < 1 (Section 9.2) and for fixed T (Theorem 1.6). The analogue of Theorem 1 for the gravitational allocation to Poisson points, d ≥ 3, with explicit exponents up to R^{o(1)}: S. Chatterjee, R. Peled, Y. Peres, D. Romik, Geom. Funct. Anal. 20 (2010), 870–917, Theorem 1.2.
- *New as far as we can tell:* Theorem 1 as one uniform statement with sharp order, in substance the lower bound for 1 < T ≤ R and the range of T close to R²/log R; Theorem 2. Searches of 22 December 2026: arXiv (six queries of the auditor, seven of the blind reader), the 75 works citing the source in OpenAlex, one web search. Both results are modest.

## Status word and what stays open
N066 stays **partial**, N063 stays solved in the literature. Question 12.4 (the order of decay of P{N_z > N}) is not touched: 1 ≤ power of N ≤ 7/5. Theorem 2 only shows that the lower bound exp(−CN^{7/5}) for N_z has the exact order for the sampled variable X_z. Missing for N_z: an estimate for the probability that N saddles are joined to one zero which replaces the independence of the sample points.

Recorded on the sheets N066 (remark at the end of "Our progress"; Theorem 1.6 of the source added to "Previous results") and N063 (one sentence in "Previous results", item "Gradient transportation"), 22 December 2026, 06:05 PT.

## Outdated sentences in earlier texts
None. `paper/gradient-curve-tail`, `paper/basin-tails` and `paper/gef-basins` quote the theorems of the source on the tails of the basins; these statements stay true and are not called best possible in T.
