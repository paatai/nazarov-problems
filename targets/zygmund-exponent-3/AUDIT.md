Curated by Paata Ivanisvili

# AUDIT — target `zygmund-exponent-3` (N133; 22 December 2026, PT)

## Object

β* is the infimum of the β for which log C(E,Λ) ≤ B(R,β)|E|^{−β} holds for all Λ ⊂ ℤ with R(Λ) ≤ R and all measurable E, |E| > 0; known 1 ≤ β* ≤ 2. A gap g of a finite union of closed arcs is θ-thin if |g| ≤ θ(|c|+|c′|), where c, c′ are the components next to it (0 < θ ≤ 1/16); cl_θ(F) is F with all θ-thin gaps filled, repeatedly.

- **Lemma 1 (recorded; the new content).** A finite union of arcs G ≠ 𝕋 without θ-thin gaps lies in a finite union of arcs G₁, which depends only on G and θ, with |G₁| ≥ (1+θ/2)|G| and ∫_{G₁}|f|² ≤ exp(CR(Λ)/|G|)∫_G|f|² for all f ∈ L²_Λ, C absolute.
- **Corollary 3 (recorded, as a list of known cases).** Filling the thin gaps of F costs at most exp(CR²/|F|²); at most exp(C(R/|F|)log 2K) for unions of K arcs; at most exp(C(R/|F|)log(2R/|F|)) for periodic Swiss-cheese sets with the hypotheses named in fix F4.
- **Theorem 2, Proposition 4 (one remark on the sheet).** β* is the optimal exponent in the inequality ∫_{cl_θ(F)}|f|² ≤ exp(A_R|F|^{−β})∫_F|f|² for all finite unions of arcs F; the same with |H∖F| ≤ ε|F|, F ⊂ H ⊂ cl_θ(F). True, but only other forms of the original inequality.

| File | md5 |
|---|---|
| `constructor_A.md`, audited version | f2ae08215dd116bb0e21ab52291aaee9 |
| `constructor_A.md` with the errata at the end | a75c2afb3c58799415d6b849553071e2 |
| `audit_hostile_A.md`, final | 2b68a7bd2c524ea073725dbe2b9ee03d |
| `blind_statements_A.md` | ea783d5f4ff1e4650f89413341491e4f |
| `blind_reconstruction_A.md` | 7a2e0f17776dbe69572681004f032842 |

## Checks

| Check | Time | Result |
|---|---|---|
| Blind reconstruction, level 1 (`blind_reconstruction_A.md`) | 06:25 PT | closure, Lemma 1, Theorem 2, Proposition 4 VALID, own complete proofs, no correction; Lemma 1 with the better factor 1+θ/2 in place of 1+θ/16. The three facts taken from the sheet (Steps 1 and 4, sublevel sets) were used as given. |
| Hostile audit A (`audit_hostile_A.md`) | first version 06:45 PT, final 07:09 PT | Lemma 1 VALID. Theorem 2 and Proposition 4 correct, but trivial as stated. Corollary 3 VALID with the hypotheses named. The sentence that the periodic case is open for L ≫ n levels is wrong. |
| Recorder's reading of the proof printed on the sheet, together with Steps 1 and 4 there | 07:12 PT | no gap |

The recorder is also the author of the hostile audit; he opened the blind report only after the final version of the audit. The proof on the sheet is that of the blind reconstruction (Section 4 there).

**Why Theorem 2 and Proposition 4 are not advertised.** There are finite unions of arcs D of arbitrarily small measure with cl_θ(D) = 𝕋 (audit, Section 3). So the inequality for all F contains the original inequality at once, without Lemma 1. The blind report has the same example (its Section 7, item 3) but still calls the statements a reduction and new; this is an assessment, not a claim about their truth, and it was not adopted.

## Fixes

| Fix (audit, Section 6) | State |
|---|---|
| F1 withdraw the interpretation of Theorem 2 and Proposition 4 | done, erratum E1; on the sheet one remark that says "only another form" |
| F2 withdraw "open even for periodic positions" | done, erratum E2; not on the sheet |
| F3 precise relation to the doubling lemma | done, E3 |
| F4 hypotheses of the periodic case | done, E4; on the sheet in full |
| F5 where thickness is used | done, E5 |
| F6 numerics for S₂₃ | done, E6 |

The errata stand at the end of `constructor_A.md`; its text was not changed. `MAIN_READY.txt` and `SKETCH.md` were not changed either and still contain the withdrawn interpretation.

## Known and new

- New as far as we can tell: Lemma 1. It is a short consequence of Steps 1 and 4 of the proof of the power 2 on the sheet and of growth at the median length of the components. Relatives: Nazarov's growth step (1993; gain of order |E|/R for arbitrary sets), Kovrizhkin (2003), the spreading lemma of Nazarov, Nishry and Sodin (arXiv:1301.0529, Lemma 2.3).
- Not new: Corollary 3 (it repeats bounds for C(F,Λ) that were on the sheet), Theorem 2 and Proposition 4 (other forms of the problem).

## What stays open

- β* ∈ [1,2] is unchanged; no bound for C(E,Λ) is improved by the recorded results.
- How to fill thin gaps at many scales with an exponent below 2.

## Propositions A and B of the audit

STATEAB
