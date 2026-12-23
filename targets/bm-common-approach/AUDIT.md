Curated by Paata Ivanisvili

# AUDIT — target `bm-common-approach` (N150; 22 December 2026, PT)

**Question.** As in `../beurling-malliavin-common-method/AUDIT.md`: an approach to the admissibility problem that suits both the positive majorants of Theorem BM1 and the majorants χ_{ℝ∖Λ} of Theorem BM2 (J. Mashreghi, F. L. Nazarov, V. P. Havin, St. Petersburg Math. J. 17 (2006), §3.3).

## Verdict (22 December 2026, 03:35 PT): VERIFIED — N150 SOLVED (answer: yes)
Hostile audit and blind reconstruction (level 1): all statements VALID.
Notation: dP = dx/(π(1+x²)); Λ is a locally finite multiset of real numbers; D*(Λ) is the exterior Beurling–Malliavin density, D*(ℤ) = 1.
1. **Theorem A (both classes at once).** Ω ≥ 0 Lipschitz, ∫Ω dP < ∞, D*(Λ) < σ < ∞, M ≥ 1: there is a non-zero f ∈ L² with spectrum in [0,σ] that vanishes on Λ and satisfies |f| ≤ (1+|x|)^{−M}e^{−Ω}. One formula: u(x) = ∫k((x−t)/L(t))(Σ_Λδ_λ+dt) with an explicit kernel k and an explicit scale function L. Neither BM1 nor the multiplier theorem is used.
2. **Theorem B** (easy half of BM2; classical): f ≠ 0 with spectrum in an interval of length σ and f|_Λ = 0 implies D*(Λ) ≤ σ.
3. **Theorem H** (multiplier theorem with prescribed zeros): for F of exponential type with ∫log⁺|F| dP < ∞ and σ > D*(Λ) there is f as above with |f|max(1,|F|) ≤ (1+|x|)^{−M}.
4. **Theorem C:** the hard half of BM2 (for all Λ and all σ > D*(Λ)) implies BM1 by elementary arguments.
5. **Theorem D:** ω: ℝ → [0,1] is admissible for all spectral intervals longer than σ if and only if for every σ′ > σ it is bounded below by c·e^{−ℓ}∏_{|x−λ|<ℓ(x)}|x−λ|/ℓ(x) with a Lipschitz ℓ ≥ 1, ∫ℓ dP < ∞, and D*(Λ) ≤ σ′.
6. **Theorem E:** the common criterion for majorants on ℤ (exceptional set Z with D*(Z) ≤ σ′, convergent logarithmic sum off Z), with a direct proof.
7. **Theorem F** (finite energy and prescribed zeros) and **Theorem G** (criterion by heavy cells): these are Theorems 2(b) and 3 of the parallel target, where both checks are complete.

*Is the question answered?* The question asks for a method, so this is a judgement; reasons in Section 4 of the audit report. Theorem D adds a description of all admissible majorants, up to an arbitrarily small increase of the spectrum, by products of a positive majorant of the first class and an explicit factor that vanishes on Λ (not the indicator function of ℝ∖Λ, but a factor that tends to 0 at the points of Λ).
*Not claimed:* novelty of the statements of A, B, H; anything for σ = D*(Λ).

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | ca55d539436cbf6f8b97245ffa05ea06 (audited, 00:14 PT); d3bf150fa4f1064f016aeb75ddeba596 (one line on provenance added, 00:21 PT); dfbf782761fa37ebcff0c9869532c0cf (now) | complete proofs; since 00:21 PT only the last section, "Errata after the checks", was added |
| `audit_hostile_A.md` | 5349b0e7cc3d3ec7991eb2df4a546aa2 | hostile audit |
| `blind_statements_A.md` | 2172e8e77527e940d04586d658ee81cd | statements for the second reader (A, H, B, C, D, E) |
| `blind_reconstruction_A.md` | ac53179703e1b8d4bf0cfbf986d9b41c | blind reconstruction, level 1 |

`code_A/`, `code_audit_A/`: numerical tests; no proof depends on them.

## Checks
- **Hostile audit A** (00:20 PT – 00:40 PT). All claims VALID, every step re-derived. The points of the task: no hidden use of BM1, BM2 or a multiplier theorem; the lemma on the scale function (growth estimate, order of the choices B, A′, ϑ) is correct; the exact type σ and the sharp condition σ > D*(Λ) come from ∫b = π; D* is the usual exterior density; Theorems F and G are the statements of the parallel target. Tests: the kernel identity (error ≤ 2·10⁻⁹), the scale lemma on 300 random families and on up to 28 geometric scales, the bracket for multisets of density 1 with multiplicities up to 10³.
- **Blind reconstruction A** (level 1, statements only; complete proofs of all statements on file at 03:19 PT, before the literature search; version recorded here: 03:26 PT). All six statements VALID, no correction; in E the hypothesis σ < 1 can be dropped, in D(ii) one can take c = 1. The proof of A is different: compactly supported subharmonic functions in the plane replace the points of Λ locally, the weight is treated by an averaged supremum of peaks with power tails of exponent 2 (the same idea as the scale function of the constructor, found independently of it), and the function is obtained by rounding the Riesz measure and a Weierstrass product. An appendix has a second proof of the main step by quadratic minimization. Disclosed there: the explicit construction was written after the first search results were on the screen (statement of Theorem 2 of the source); the appendix was written before.
- **Comparison of the statements** (word by word): the statements of the file `blind_statements_A.md` are Theorems A, H, B, C, D, E of the constructor; same definitions, hypotheses and conclusions. In C the hypothesis is for multisets; the constructor uses it only for sets.
- **Third reading** by the recorder (author of the audit; the audit report was finished before the reconstruction was opened): the reconstruction was read line by line, no gap. Its proofs of C, D (ii)⇒(i) and E are shorter than those of the constructor and are printed in the paper.
- **Provenance.** The author of the constructor's report wrote the blind reconstruction of the parallel target; the route of Theorem A was fixed in `SKETCH.md` before that. Statements F and G are taken from the parallel target, their proofs are the author's.

## Fixes of the audit
| Fix | Content | Status |
|---|---|---|
| F1 | for Ω = 0 "no multiplier at all", "no function of small type", "no auxiliary zeros" is too strong: an elementary factor of small type gives the polynomial decay, and f has further zeros | sheet, paper, errata |
| F2 | the implication of Theorem C is stated without proof by Khabibullin (2011, pp. 40–41) | sheet, paper, errata |
| F3 | Redheffer's doubt and Khabibullin's statement on the known proofs | sheet, paper, errata |
| F4 | the test is a one-sided form of [MNH, Theorem 1]; see N151 | sheet, paper, errata |
| F5 | "little multiplier theorem"; dual criterion with a majorant and zeros | sheet, paper, errata |
| F6 | description of Koosis 1994 | sheet, paper, errata |
| F7 | Theorem F: M occurs only in the hypotheses | the paper has the factor (1+\|x\|)^{−M}; errata |
| E8 | §10, Step 2: 1+c² in place of c² in one sum (noticed at the merge; no effect on the result) | errata; the paper uses another scale function |

## Known and new
- *Known:* the statements of Theorems A (from BM1 and BM2 by multiplying two functions), B and H, and of Theorem F (from the energy theorem and BM2 in the same way); the implication of Theorem C (stated by Khabibullin "with some reductions"); the statement of Theorem E (from Poltoratski's solution of the type problem).
- *New as far as we can tell:* the proof of Theorem A, in particular a proof of the hard half of BM2 without the multiplier theorem (jointly with the parallel target); Theorem G (likewise); Theorem D; the proofs of Theorems C, E and H.

## What stays open
Nothing of the question. Further questions: σ = D*(Λ) (for Ω = 0 the dual criterion of Khabibullin, Talipova and Khabibullin includes this case, up to one point of Λ); a criterion in terms of an arbitrary ω itself (Theorem D contains the existence of Λ and ℓ); model spaces and several variables (several variables, positive majorants only: Cohen 2025, Vasilyev 2025).

## Record
Sheet N150 (status solved; the printed proof of Theorem A is the one of this target; Theorems H, C, D, E were added on 22 December, 03:35 PT, as Theorems 4–7), openness file (P038-Q1), index entry N150. Paper: `paper/bm-common-approach` (final, 22 December 2026, 04:41 PT; two paper audits, no error in a statement or a proof). The credit corrections of the paper audits are on the sheet and in this file: Redheffer had posed the problem of a direct proof of BM2 without the multiplier theorem (Khabibullin 2011, p. 41); the source is quoted from pp. 728–729.
