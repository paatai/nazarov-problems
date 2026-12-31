Curated by Paata Ivanisvili

# Strict re-reading, reader 9: N058 and N019 (31 December 2026)

STATUS: FINAL, 05:26 PT (started 05:17 PT). Branch commit 2b6ecec6b. No other strict_*.md was opened.
Read: sheets, `problems.yaml`, openness entries, both sources around the printed sentence, the votes of 22 and 29 December. Proofs were not checked again, except the short one of N019 (f); I noticed no error.

| problem | vote | confidence | class or part that is not covered (quotation) | wording to change |
|---|---|---|---|---|
| N058 | **BACK TO HALF** | 65:35 | "without going through (iv)" (source): for non-integer s > 15 with d-s > 15 (d >= 63) the only proof (Theorem 5) goes through a quantity that is comparable to the Wolff energy, that is, to (iv) | status line, new text below |
| N019 | **STAYS GREEN** | 70:30 | none | two old lines in `A1_bellman.md` (minor) |

## N058: BACK TO HALF

**(a), (b) Classes.** Named: (iii)=>(ii) or (ii)=>(i); all 0 < s < d; all non-atomic locally finite measures; "without going through (iv)".
- Integers s, every d: covered by Theorem 5. Its quantity is not the Jones energy, and the deep step (iv)=>(i) is avoided. I would defend this.
- Non-integer s with d <= 62, s <= 15 or s >= d-15: covered by Theorems 1-3. The averages (for s < 1 the density of the Wolff energy) occur there, too, but an algebraic argument on triangles bounds them, not the argument of the source. I would defend this.
- The other non-integer s: only Theorem 5. Covered in words, not in substance.

**(c) The main objection of A, B and C was outvoted, not removed (rule 9).** For these s the first half (E) "is (iii)=>(iv) in other words, proved by compactness as in the source" (A). The sheet answers with arguments, not with a theorem. Moreover:
1. *New, in no earlier vote:* for non-integer s the differences of the densities at the scales r and 2r (the simplest averages with cancellation, with sharp cut-off) are comparable to the Wolff energy by a published theorem: Chousionis, Prat, Tolsa, arXiv:1410.5272, Theorem 1.1. It "answers a question of F. Nazarov (private communication)". So two authors of our source know such averages as a form of the Wolff energy. (The sheet quotes the theorem under "Other square functions", but not where it discusses the objection.)
2. The sheet does not count Theorem 4, because it goes through the Wolff energy. For non-integer s, (E) bounds the same quantity up to constants.

**For green speaks:** (iv) is used nowhere; and comparability alone is no veto, because by Theorem 3.1 of the source the square function itself is comparable to the Wolff energy for non-integer s. But before one of the authors my defence for these s would be "we left out your last, easy step". By rules 3 and 10 this is half.

**(f) New status line.** "Partial. (iii)=>(i), hence (iii)=>(ii), and (ii)=>(i) are proved without the energies (iv) for every integer s, and for non-integer s if d <= 62, s <= 15 or s >= d-15 (and for some further pairs). For the other non-integer s our proof does not use (iv) either, but it goes through averages that are comparable to the Wolff energy (compare Chousionis, Prat and Tolsa 2016) and bounds them by compactness, as the source proves (iii)=>(iv); we do not count it. Missing: a proof of another kind for these s." If the disk stays green against this vote: cite that paper where the sheet compares (E) with the energies, and take "direct" out of the title, because the sheet itself keeps "direct proofs" for Theorems 1-3.

## N019: STAYS GREEN

**(a), (b) Classes.** Named: "general measures, not necessarily absolutely continuous, they even can be purely singular"; T_mu for Calderon-Zygmund operators; L^p in the setting. All are covered: parts (a), (d) for all locally finite measures and all operators (p = 2), the supplement for 1 < p < infinity with the exact condition on theta. Our restatement and the catalogue entry are covered by (a) and (b).

**(c) Earlier reasons for "partial".**
- Singular pairs whose A_2 product does not tend to 0 (panels 7, 8): removed by theorem (f); no condition that is sufficient for all operators can admit them.
- An exact one-cube bump (note of 22 December): removed by theorem (e); there is none.
- No true replacement of the Orlicz norms (panel 9): removed for the class in the question. "General measures" include point masses, and there a bump with the invariances of these norms is infinite (g). For every single singular measure this is not claimed.
- The restatement is not demanding (panels 7-9): true, but the label no longer rests on it. The bump was known for sparse operators: true, a matter of credit, printed.

**(d) Target.** The source gives none beyond the use of the word: larger numbers in place of the averages, so that the condition on cubes is sufficient for all operators, now for measures without densities. This is reached, with the condition of the source on Phi(t) = t theta(t). A half disk must name what is missing; from the source, the sheet and the catalogue I can name nothing. In N058 the source sets a condition, here it does not.

**Strongest doubt (the 30).** A specialist may say: a way, but a cheap one, nearly known, and blind to how the mass lies in the cube. This concerns the weight of the answer, not a missing part. "Open-ended question", the credits and "not claimed: the only or the best choice" must stay in the first lines.

**(f) Wording (minor).** `catalog/openness/A1_bellman.md`, line 21, lists P077-Q3 among the questions that "no paper can settle ... as stated", and its block says "no bump theory for singular measures". Add to both: "(state of 6 December 2026; answered on 29 December, see the last line of the block)".
