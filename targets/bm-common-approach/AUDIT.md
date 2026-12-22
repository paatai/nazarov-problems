Curated by Paata Ivanisvili

# AUDIT — target `bm-common-approach` (N150; 22 December 2026, PT)

**Question.** As in `../beurling-malliavin-common-method/AUDIT.md`: an approach to the admissibility problem that suits both the positive majorants of Theorem BM1 and the majorants χ_{ℝ∖Λ} of Theorem BM2 (J. Mashreghi, F. L. Nazarov, V. P. Havin, St. Petersburg Math. J. 17 (2006), §3.3).

## State (22 December 2026, 00:50 PT)
**Hostile audit: passed, all claims VALID. Blind reconstruction by a second reader: PENDING.**
Notation: dP = dx/(π(1+x²)); D*(Λ) is the exterior Beurling–Malliavin density, D*(ℤ) = 1.

*Recorded now* (these statements are Theorems 2(a), 2(b) and 3 of the parallel target, where both checks are complete; so each has two different proofs, and both proofs passed a hostile audit):
1. **Theorem A (both classes at once).** Λ a locally finite real multiset, Ω ≥ 0 Lipschitz, ∫Ω dP < ∞, D*(Λ) < σ < ∞, M ≥ 1: there is a non-zero f ∈ L² with spectrum in [0,σ] that vanishes on Λ and satisfies |f| ≤ (1+|x|)^{−M}e^{−Ω}. One formula: u(x) = ∫k((x−t)/L(t))(Σ_Λδ_λ+dt) with an explicit kernel k and an explicit scale function L.
2. **Theorem F** (finite energy and prescribed zeros) and **Theorem G** (criterion by heavy cells).

*Not yet recorded* (they wait for the second reader):
3. **Theorem B** (easy half of BM2; classical): f ≠ 0 with spectrum in an interval of length σ and f|_Λ = 0 implies D*(Λ) ≤ σ.
4. **Theorem H** (multiplier theorem with prescribed zeros): for F of exponential type with ∫log⁺|F| dP < ∞ and σ > D*(Λ) there is f as above with |f|max(1,|F|) ≤ (1+|x|)^{−M}.
5. **Theorem C:** the hard half of BM2 implies BM1 by Jensen's formula and covering arguments.
6. **Theorem D:** ω: ℝ → [0,1] is admissible for all spectral intervals longer than σ if and only if for every σ′ > σ it is bounded below by c·e^{−ℓ}∏_{|x−λ|<ℓ(x)}|x−λ|/ℓ(x) with a Lipschitz ℓ ≥ 1, ∫ℓ dP < ∞, and D*(Λ) ≤ σ′.
7. **Theorem E:** the common criterion for majorants on ℤ with a direct proof.

**Status word for N150: SOLVED (answer: yes).** It rests on Theorem A alone. The question asks for a method, so this is a judgement; reasons in Section 4 of the audit report.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | ca55d539436cbf6f8b97245ffa05ea06 (audited, 00:14 PT); d3bf150fa4f1064f016aeb75ddeba596 (now, 00:21 PT) | complete proofs; the two versions differ by one added line on provenance (line 19) |
| `audit_hostile_A.md` | 5349b0e7cc3d3ec7991eb2df4a546aa2 | hostile audit |
| `blind_statements_A.md` | 2172e8e77527e940d04586d658ee81cd | statements for the second reader |

`code_A/`, `code_audit_A/`: numerical tests; no proof depends on them.

## Checks
- **Hostile audit A** (00:20 PT – 00:40 PT). All claims VALID, every step re-derived. The points of the task: no hidden use of BM1, BM2 or a multiplier theorem; the lemma on the scale function (growth estimate, order of the choices B, A′, ϑ) is correct; the exact type σ and the sharp condition σ > D*(Λ) come from ∫b = π; D* is the usual exterior density; Theorems F and G are the statements of the parallel target. Tests: the kernel identity (error ≤ 2·10⁻⁹), the scale lemma on 300 random families and on up to 28 geometric scales, the bracket for multisets of density 1 with multiplicities up to 10³.
- **Provenance.** The author wrote the blind reconstruction of the parallel target; the route of Theorem A was fixed in `SKETCH.md` before that. Statements F and G are taken from the parallel target, their proofs are the author's.

## Fixes of the audit
| Fix | Content | Status |
|---|---|---|
| F1 | for Ω = 0 "no multiplier at all", "no function of small type", "no auxiliary zeros" is too strong: an elementary factor of small type gives the polynomial decay, and f has further zeros | sheet worded correctly; errata pending |
| F2 | the implication of Theorem C is stated without proof by Khabibullin (2011, p. 41) | errata pending |
| F3 | Redheffer's doubt and Khabibullin's statement on the known proofs | on the sheet; errata pending |
| F4 | the test is a one-sided form of [MNH, Theorem 1]; see N151 | on the sheet; errata pending |
| F5 | "little multiplier theorem"; dual criterion with a majorant and zeros | on the sheet; errata pending |
| F6 | description of Koosis 1994 in the sheet text | on the sheet; errata pending |
| F7 | Theorem F: M occurs only in the hypotheses | sheet states it without M; errata pending |

The errata are appended to `constructor_A.md` together with those of the second reader, so that the file stays fixed while it is being checked.

## Known and new
- *Known:* the statements of Theorems A (from BM1 and BM2 by multiplying two functions), B and H; the implication of Theorem C; the statement of Theorem E (from Poltoratski's solution of the type problem).
- *New as far as we can tell:* the proof of Theorem A, in particular a proof of the hard half of BM2 without the multiplier theorem (jointly with the parallel target); Theorem G (likewise); the complete proof of Theorem C, Theorem D, and the direct proof of Theorem E (audited once).

## What stays open
Nothing of the question. Further questions: σ = D*(Λ); a criterion in terms of an arbitrary ω without smoothing (Theorem D contains an existence statement); model spaces and several variables.

## Record
Sheet N150 (the printed proof is the one of this target), openness file (P038-Q1), index entry N150 (its field `target` names the parallel target, whose checks are complete). After the second check: add Theorems C, D, E, H to the sheet, complete this file, append the errata.
