Curated by Paata Ivanisvili

# AUDIT — target `beurling-malliavin-common-method` (N150; 21–22 December 2026, PT)

**Question.** J. Mashreghi, F. L. Nazarov, V. P. Havin, *Beurling–Malliavin multiplier theorem: the seventh proof* [MNH], §3.3 (p. 729 of the translation): "It would be interesting to find an approach to the admissibility problem suitable for the two classes of majorants, either positive as in Theorem BM1, or vanishing on a discrete set as in Theorem BM2." The sheet makes this precise: one method for both classes, in particular a proof of the hard half of BM2 that does not pass through BM1 or the multiplier theorem.

## Verdict (22 December 2026, 00:50 PT): VERIFIED — N150 SOLVED (answer: yes)
Notation: dP = dx/(π(1+x²)); h is the Hilbert transform of [MNH]; Λ is a locally finite multiset of real numbers, n_Λ its counting function; D*(Λ) is the exterior Beurling–Malliavin density, D*(ℤ) = 1; a family of disjoint intervals is short if Σ|I|²/(1+dist(0,I)²) < ∞.
1. **Theorem 1 (hard half of BM2).** If D*(Λ) < σ < ∞ and M ≥ 1, there is a non-zero f ∈ L² with spectrum in [0,σ] and |f| ≤ C(1+|x|)^{−M} that vanishes on Λ.
2. **Theorem 2 (both classes together).** (a) If in addition Ω ≥ 0 is Lipschitz with ∫Ω dP < ∞, one can have |f| ≤ (1+|x|)^{−M}e^{−Ω}. (b) If Ω ≥ 0 has ∫Ω dP < ∞ and Ω/x has finite energy, one can have ∫|f|^pe^{pΩ} < ∞ for 1 ≤ p ≤ q and |f| ≤ C_εe^{−P_ε*Ω} for every ε > 0.
3. **Theorem 3 (criterion).** For Ω ≥ 0 with ∫Ω dP < ∞ the weight e^{−P_ε*Ω} is fully admissible for one (equivalently, for every) ε > 0 if and only if for every δ > 0 the maximal dyadic cells of length ≥ 1 that are δ-heavy for the logarithmic capacity-type quantity m_c form a short family. Under Koosis' local regularity condition the same holds for e^{−Ω} itself.
4. **Theorem 4 (test).** If u ≥ 0 and hu+ηx−πn_Λ is nondecreasing, then for σ > η/π there is f with spectrum in [0,σ] that vanishes on Λ and is bounded by C_ε(1+|x|)^{−M}e^{−P_ε*u}.
5. **Theorem 5 (majorant).** For D*(Λ) < σ′ there is an explicit u ≥ 0 with ∫u dP < ∞ such that hu+πσ′x−πn_Λ is nondecreasing.

*Is the question answered?* The question is programmatic ("find an approach"), so this is a judgement; the auditor and the recorder (the same reader) accept "yes". Reasons: the two classes and their products e^{−Ω}χ_{ℝ∖Λ} are treated by the same two steps, with the sharp condition σ > D*(Λ), and neither BM1 nor the multiplier theorem is used. The literature status stays UNCLEAR, as before; nothing in the literature answers the question.

*Not claimed:* novelty of the statements of Theorems 1 and 2 (Beurling and Malliavin); anything for σ = D*(Λ).

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 79b88e7bccd9a26f580f83c854483ab9 (audited); b9e3dfefbc00fbc48cdcdf012f134abf (now) | complete proofs, with Section 3 and formulas of Section 4 of `../beurling-malliavin-real-variable/constructor_A.md`; since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 032a0a6a2422cc0250c534c4c13472c6 | hostile audit |
| `blind_statements_A.md`, `blind_reconstruction_A.md` | c2b73b3f4d4bd9d692c94f8f5e298617, db71d4206eb644e1898d27541929f37f | blind reconstruction, level 1; its complete proofs are the file `../bm-common-approach/constructor_A.md` |

`code_A/`, `code_audit_A/`: numerical tests; no proof depends on them.

## Checks
- **Hostile audit A** (21 December, 23:40 PT – 22 December, 00:20 PT). All claims VALID, every step re-derived, including the parts of the N151 file that are used. No hidden use of BM1 or of a multiplier theorem. Six fixes of credit and wording (below). Tests: the test theorem in a periodic model with zeros of multiplicity up to 5; the scale lemma on 160 random families; the density estimate with the true parameters; Theorem 3 on the two published examples of Koosis (1981: no multipliers; 1983: multipliers): right answer in both cases.
- **Blind reconstruction A** (level 1, statements only; first version 00:11 PT, final 00:21 PT). All five statements VALID, no correction, with own complete proofs. The route was fixed in a sketch before the statements were opened. Disclosed there: the list of claims (`MAIN_READY.txt`, one line each) and an older note on N151 were seen before; for S4(b) and S5 the statements themselves (heavy cells, m_c) were a hint. The proofs are different: one formula with a scale function L(t) in place of regularized cells, exact neutrality of the kernel (∫b = π), the rising sun lemma for Λ, and duality for the finite-energy case.
- **Comparison of the statements** (word by word): S1 = Theorem 4, S2 = Theorem 5, S3 = Theorem 1, S4 = Theorem 2, S5 = Theorem 3; same definitions, hypotheses and conclusions. The only difference: "explicit" in Theorem 5 is not in S2; both majorants are explicit.
- **Third reading** by the recorder (author of the audit; the audit report was finished before the reconstruction was opened): the reconstruction was read completely; its proofs were read line by line in the audit of `bm-common-approach`. No gap. One remark there is worded too strongly ("no auxiliary zeros occur" for Ω = 0): f has further zeros at the jumps of the integer part, and an elementary factor of small type gives the polynomial decay. The sheet does not repeat it.

## Fixes of the audit
| Fix | Content | Status |
|---|---|---|
| F1 | Redheffer (1977) doubted that an elementary proof exists; Khabibullin (2011): no proof without the multiplier theorem known, Redheffer had posed the problem | on the sheet, errata |
| F2 | dual criteria of Khabibullin and coauthors; "always" → "in all proofs that we found" | on the sheet, errata |
| F3 | "little multiplier theorem" as closest known step; neutral intervals of Kahane | on the sheet, errata |
| F4 | Koosis' regularity condition and his criterion of 1983; superharmonic majorants (1983, 1992) | condition and criterion on the sheet; all in the errata |
| F5 | regularized cells: Nazarov in [MNH], Vasilyev | on the sheet, errata |
| F6 | wording; definition of the cells | on the sheet, errata |

The sheet prints the proof of Theorem 2(a) from the reconstruction (one formula), complete up to routine computations, and Theorems 2(b) and 3 in brief.

## Known and new
- *Known:* the statements of Theorems 1 and 2; full admissibility in terms of one-sided or superharmonic majorants (Koosis); abstract dual criteria for zeros (Khabibullin).
- *New as far as we can tell:* a common proof for both classes; a proof of the hard half of BM2 that does not use the multiplier theorem; the explicit one-sided majorant for prescribed zeros; the criterion of Theorem 3 directly in terms of Ω.

## What stays open
Nothing of the question. Natural further questions: the critical value σ = D*(Λ); a criterion for arbitrary majorants without smoothing or regularity; model spaces and several variables.

## Record
Sheet N150 (`problems/N150-*/problem.tex`: status solved, previous results corrected, new section), openness file `catalog/openness/E2_approx_fourier.md` (P038-Q1), index entry N150. Parallel target with the second proof: `../bm-common-approach/AUDIT.md`.
*Outdated sentences elsewhere* (not changed): `../beurling-malliavin-real-variable/AUDIT.md`, "What stays open" (N150 is named there as a further question). No paper of the project makes a statement about N150.
