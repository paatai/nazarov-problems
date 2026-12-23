Curated by Paata Ivanisvili

# Forward audit 19: N205, N209, N211, N216, N217, N228

22 December 2026, 15:26 PT to 15:39 PT. None of the six is own work of this reader. All six quotations were compared with the sources (Comptes Rendus page for N205, arXiv for N209, N211, N216, N217, archived web page for N228): correct and complete.
**No doubt about any label or theorem.** Four sheets need a changed sentence. Exact old and new text: `/tmp/coord/forward/19.md`.

| Problem | Verdict | Question fully answered? | Hostile audit / blind reconstruction | Own attack | Text changes |
|---|---|---|---|---|---|
| N205 | KEEP, TEXT | yes: s_{p'} is not sharp for any p in (1,2). The value of the constant for 1 < p < 4/3 is open, but the source does not ask for it | `cube-poincare-duality`: `audit_hostile_A.md`, `blind_reconstruction_A.md` (level 2); lower bound for p < 4/3: `cube-poincare-even-exponents`, same file names (level 1) | search for functions that violate the inequality at p = 4/3, 3/2, 9/5: none | question on the sheet; title |
| N209 | KEEP, TEXT | yes, both parts (necessity: no; extremal problem identified) | `two-point-bellman`: `audit_hostile.md`, `blind_reconstruction.md` (level 1) | least supersolution computed: infinite, as claimed | condition on Λ |
| N211 | KEEP, TEXT | yes for purely atomic integrable laws, with the exponential rate | `lpp-weights`: `audit_hostile.md`, `audit_hostile_B.md`, `blind_reconstruction.md`, `blind_reconstruction_B.md` (level 1) | proof of the second pass read; exact path counts for awkward laws | list of what is not covered |
| N216 | KEEP, TEXT | in one reading (tail probabilities, logarithmic scale, L² region, which is the regime of the source). Sheet, index and README say so | `polymer-tails`: `audit_hostile.md`, `blind_reconstruction_A.md`, `blind_reconstruction_B.md` (level 1) | upper bound read line by line; search for a cheaper unfavourable environment | known earlier bounds |
| N217 | KEEP | yes, also for fixed p₁, p₂, ε | `lp-consensus`: `audit_hostile.md`, `blind_reconstruction.md` (level 1) | own simulation of both examples | optional: later preprint in the index |
| N228 | KEEP | yes; rotations are excepted, and this is said | `wat-conjecture`: `audit_hostile.md`, `blind_reconstruction.md` (level 1) | proof derived again; automorphisms as test case | none |

No main theorem was changed after its checks. In N209 (i) the printed bound 2(Ef)₊² is the sharper one of the blind reconstruction; the hostile audit saw a weaker bound, which is enough for the answer. The sharper one is proved in the paper (two paper audits).

## Notes

**N205.** The question on the sheet begins with "Determine κ_p for 1 < p < 2". This is not in the source, it is the question of N207 (recorded as partial), and it is open for p < 4/3. Next to the label "solved" it must go.
Numerics: general functions for n ≤ 8, symmetric ones for n ≤ 300; the smallest ratio is 1, at the coordinate functions. The same search finds 0.975 at p = 1.05, where the sheet predicts a value below 1. The quartic inequality behind the proof: no violation for n ≤ 7. Duality, interpolation and the step κ_p > s_{p'} for p < 4/3 rechecked by hand.

**N209.** The head line and the index say that the cube inequality holds for the obstacle |x| − Λy, without a condition on Λ. For small Λ this is false; item (ii) of the sheet has Λ = π/2.
Value iteration: divergence for p = 1 and Λ = 1.6, 2.5, 4; for p = 3/2 divergence at Λ = 1.05 and convergence at 1.4, in agreement with the thresholds 1.189 and 1.293 of the sheet. In item (i) the best constant found is 4/3 (needed: 5/4).

**N211.** "Exactly under an exponential upper tail" is proved for the statement with the rate e^{−δn}. Whether there are typically still exponentially many maximal paths under weaker upper moments is open (the sheet says this under "Still open", the head line and the index do not). Exact counts for P(ω ≥ k) = e^{−√k} still grow exponentially, so the reader should not infer the opposite.
Second pass: number of long chords, disjoint families, and the union bound with a rate that does not depend on κ are correct.

**N216.** The sheet says that Gaussian-type upper bounds are known "for Gaussian environments". They are also known for bounded ones: Moreno 2010, Proposition 1; Junk–Nakajima 2025, Theorem 1.2, also beyond the L² region. The exponent there is 2, so the exponent 1 + d of this project stays new; the paper cites both correctly.
The quoted remark on "lower tail estimates" by Junk and Lacoin refers to their paper on the upper tail; I found no lower-tail bound in it. Two searches found no bound with an exponent above 2. A weaker tilt of the environment in a larger region does not beat u^{1+d} for d ≥ 3, which agrees with the theorem.

**N217.** Star with up to 100 000 leaves: ratio divided by ln n between 0.36 and 0.63 (claimed: at least 0.1). Star with a path: ratio about 6 to 22 for n = 1600 and 36 for n = 6400.

**N228.** Same theorem as N166 (case k = 0). Both entries are correct, but they are two of the 100 entries counted as solved here and rest on one proof; the final report should say so.
