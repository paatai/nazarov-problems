Curated by Paata Ivanisvili

# Forward audit 15: N071, N072, N073, N077, N081, N083, N107

22 December 2026 (PT). Started 15:26, first version 15:40. None of the seven is own work of this auditor.
The questions were compared with the arXiv sources (1003.4251, Sections 1.3–1.6; 1003.4237, Sections 1.3.3, 1.4.2, 1.4.4, 2.1; math/0402412, Theorem 1.4 with footnote, Sections 7.1, 7.2; 1003.4056, Section 1). All quotations on the sheets are correct.

| problem | verdict | question fully answered? | audit / blind files | own attack | text changes |
|---|---|---|---|---|---|
| N071 | **KEEP** | yes: 0 < α ≤ 1 here, α > 1 known (source, Corollary 1.3), α = 0 also covered | `targets/gef-normality/`: `audit_hostile.md` VALID; `blind_reconstruction.md` (level 1, other route) VALID | cumulant bound re-derived from the L^k bound and the variance formula; the example \|x\|^α ψ sits exactly at the border | none |
| N072 | **KEEP, TEXT** | yes, in three readings of C^α (the source does not define it; checked in the whole text); the standard reading gives "false" | same audit; `blind_reconstruction_2.md` (counterexample, weak L^p example), `blind_reconstruction_3.md` (L^p, weak L^p) all VALID | exponents of the counterexample re-derived for every α in (−1,0); L^p and weak L^p proofs re-derived | short title sounds like a pure "yes"; header of the sheet says "sharp" also for L^p |
| N073 | **KEEP** | Section 2.1: yes, for two explicit notions of weak correlation; not the word "Gaussian" in Section 1.4.2, and the JLM law only in part. All this is said on the sheet and in `our_status` | `targets/weakly-correlated-lattice/`: `audit_hostile_A.md` VALID; `blind_reconstruction_A.md` (level 1) VALID for all claims in the final form | exact equivariance of F/σ, integrality and divergence of the flow, exchange of zeros between blocks, infinite B against the rigidity of the zeros: all correct | none |
| N077 | **KEEP** | yes: both tails, every t = t(r) with t/r → 0, every real h ≠ 0 in C²₀ | `targets/tsirelson-moderate/`: `audit_hostile.md` no fix; `blind_reconstruction.md` (level 1) VALID | error budget of blocks, corridors and Hölder exponents recomputed, also for λ < r^{−2}; constants of the variance and of 8πκ²/(ζ(3)‖Δh‖²) recomputed | none |
| N081 | **KEEP** | yes: every closed smooth surface, every λ ≥ 3, every disc | `targets/local-asymmetry-sharp/`: `audit_hostile_A.md` VALID; `blind_reconstruction_A.md` (level 1, second proof) VALID; measurable coefficients: `audit_hostile_B.md`, `blind_reconstruction_B.md` | the ∂̄-equation, \|s\| ≤ 1/2 and π/3 + 1/2 < π/2 recomputed; thin channels under quasiconformal maps are no counterexample to the extension | none |
| N083 | **KEEP, TEXT** | yes: (a) on every closed smooth surface, "if and only if" on the round sphere; (b) for every c > 0 | (b): `targets/quasisymmetry-scale/` `audit_hostile.md`, `audit_hostile_B.md`, `blind_reconstruction.md`, `blind_reconstruction_B.md`; (a): the two pairs in `targets/local-asymmetry-sharp/` | counting step for (a) recomputed (number of cells and budget); lower bound (log K)² against upper bound K: consistent | one unreadable phrase in `our_status`; an old "PARTIAL" at the end of an audit record |
| N107 | **KEEP, TEXT** | yes: every period and every T in GL(d), d ≥ 3, exactly the action modulo GL(d) that is asked | `targets/intersection-twisted/`: `audit_hostile.md` VALID; `blind_reconstruction.md` (level 1) VALID | proof re-derived in full (three lines, plus the published theorem of 2025); invariant tested on 300 random star bodies in R³ | "answer yes" to "Do there exist any other …?" says the opposite |

No DOUBT. Exact old and new text: `/tmp/coord/forward/15.md`.

## Remarks
- **N071.** Low frequencies: κ_k ≤ C_k R^{2−2k}‖Δh_low‖_∞^{k−2}‖Δh_low‖₂² with ‖Δh_low‖_∞ ≤ C[h]_α R^{2−α} gives exactly C_k([h]_α R^{−α})^{k−2}σ²; high frequencies in the same way. No hypothesis is missing.
- **N072.** Counterexample: |x₂|^β with max(α, −1/2) < β < α + 1/2, bumps of width 1/R_k and frequency R_k^γ with (1/2 − β)/|α| < γ < 1/|α|; this interval is never empty and γ > 1. The class {∂f : f ∈ C^{1+α}} is the same Besov class, so no other standard reading escapes.
- **N073.** Youngest result of the seven (21 December): one audit and one blind reconstruction, with different proofs of the total variation bound.
- **N083.** Question (a) rests on `targets/local-asymmetry-sharp/`, not on the older folder, whose record still ends with "stays PARTIAL".
- **N107.** The main input is the theorem of Milman, Shabelman and Yehudayoff; the case of scalar T follows from Lin (18 November 2026) and that theorem. Own part: the twisted case. Sheet and `our_status` say so; the final report should not present it as more.
