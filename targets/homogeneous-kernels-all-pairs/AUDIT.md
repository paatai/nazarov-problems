Curated by Paata Ivanisvili

# AUDIT — target `homogeneous-kernels-all-pairs` (N056; 22 December 2026, PT)

Problem N056, B. Jaye, F. Nazarov, arXiv:1604.02014 (2016), p. 3: "An interesting intermediate problem would be to show that the L²(μ) boundedness of all homogeneous CZOs is enough to conclude that (1.2) holds." Here (1.2) is the Wolff energy condition W₂(μ,Q) ≤ Cμ(Q) for all cubes, s is not an integer, μ is non-atomic and locally finite, and the kernels are odd with |K(x)| ≤ |x|^(−s), |∇K(x)| ≤ |x|^(−s−1).

## Verdict (22 December 2026, 09:05 PT): VERIFIED — N056 is SOLVED, the answer is YES
For every d and every non-integer s ∈ (1,d): if all operators with odd homogeneous kernels of degree −s are bounded on L²(μ), μ non-atomic, then W₂(μ,Q) ≤ Cμ(Q) for every cube Q. Finitely many kernels, depending only on d and s, suffice; so each operator may be bounded with its own constant. The converse is known. (The question was open for 1 < s < d−1; for s < 1 and s > d−1 the answer was known.)

| Statement | Hostile audit A (08:33 PT) | Blind reconstruction A (level 1; 08:29 PT) |
|---|---|---|
| Theorem 1: one constant A for all normalized homogeneous kernels ⟹ W₂(μ,Q) ≤ C(d,s)A²μ(Q) | VALID | VALID, own complete proof |
| Theorem 2: the kernels Y(u/\|u\|)\|u\|^(−s), Y spherical harmonics of odd degree ≤ D(d,s), suffice; equivalence with the Wolff energy condition | VALID | VALID, own complete proof (with the constant C(d,s)A²) |
| Proposition 3: the kernel (2·area)^(σ−s)B^(σ), σ = min(s,3): its sum over the vertices and its positivity | VALID | not in the statements file; the same kernel was found independently and both parts are proved there ((1.2), (1.3), (3.2)) |
| Proposition 4: no dual certificate for the class of all homogeneous kernels, for any 1 < s < d | VALID, given two lemmas of `riesz-null-forms-integer` | VALID, own complete proof, also of the two lemmas |

## Files
| File | md5 | Remarks |
|---|---|---|
| `constructor_A.md` | e4568847a502af42b244fda82aaa574d | audited version c558f84e46bb3db41dce3f78f6366614 (`MAIN_READY.txt`); after that only "Errata after the audit" was added |
| `audit_hostile_A.md` | 88cac0c8d3c3161c974d5a34736d9159 | final |
| `blind_statements_A.md` | 08162e0979b84ae3813785b5e02f1840 | level 1: definitions, statements and imports only |
| `blind_hints_A.md` | 6cca5c561c2d497a94890106d8ffe64b | not opened by the second reader |
| `blind_reconstruction_A.md` | 77a9a5f0cbdfcbbc920cff5fe26f56b5 | final |
| `code_A/`, `code_audit_A/`, `code_blind_A/` | | numerical evidence; no proof depends on it |

*Inputs of the first proof:* the kernel B^(σ) for orders σ ≤ 3 and the step from square functions to the Wolff energy, from `targets/riesz-square-function/` (verified there). *Inputs of the second proof:* only one published theorem, Jaye–Nazarov–Tolsa, Adv. Math. 339 (2018), Theorem 3.1; everything else is proved in the file (its Section 7). No proof uses a computation.

## The checks
- **Hostile audit A.** All points of attack named in the text were derived again: the question in the source; that the import (I5) uses no condition on (s,d) and gives constants that depend only on d and s; the positivity for σ = 3, with an own closed form of the kernel and of its multipliers; the form about a point for signed measures; Lemma 6.1 and Lemma 7.1; the order of the constants; the step to finitely many kernels; Proposition 4. No gap. Own numerics: the sum over the vertices to 46 digits for s up to 64.5; the multipliers of the new kernel; the error term on two random Cantor measures of dimension 3.5 in ℝ⁴.
- **Blind reconstruction A.** The same idea (multiply a positive form of order at most 3 by a power of the area), found from the statements alone; the rest is different and shorter.
- **Third reading** of the blind reconstruction (22 December 2026, 08:49–08:57 PT; the reader is the auditor and the recorder): all sections once. **No gap.** Points looked at: the number C·2^n of partners of a cube and the exponents in Lemma 1; the weights in Lemma 3 (cancellation at the two vertices of the short side, exponent s−b ≥ 1 at the third vertex); the norm in Lemma 4; Lemma 5 for signed measures; the order of the constants in Section 3 (C₃, C₄ before κ, then P and D); Section 5, inversion and permutations; 7.2, the argument of Λ_l and the telescoping sum for σ ≤ 3; 7.5, the mollification. The comparison in the form that is used on the sheet (b = s−2, partial sums of the power series) was also tested numerically: the constant is at most 1.8 for s between 3.5 and 20.5 and does not depend on the degree (`code_audit_A/aud4_third_reading.py`).

## How the two proofs differ
1. *Comparison of the sums over the vertices.* With g(c) = c(1−c²)^(−(s−σ)/2) the sum over the vertices belongs to g, and only polynomials (or smooth functions) of the angle are controlled by the hypothesis. First proof: g is replaced by a smooth cut-off; the difference is positive only on needles and on some nearly collinear triangles, because nearly collinear triangles with comparable sides have a negative vertex sum; μ ≥ 0 is used; then Weierstrass' theorem. Second proof: g is approximated by odd polynomials in a weighted C¹ norm, and the sum over the vertices is bounded by this norm from both sides.
2. *Thin triangles.* Both use the Cauchy–Schwarz inequality over directions. First proof: tubes around a net of directions. Second proof: dyadic cubes.
3. *Square functions.* First proof: a finite family of square functions with vanishing moments. Second proof (its Section 7.5): one square function of degree 1.

The proof in brief on the sheet follows the second proof, with the partial sums of the power series of g as polynomials (all coefficients are positive, so the convergence in the weighted norm is immediate).

## Fixes required by the audit (all wording, all applied)
| No. | Fix | Where it is done |
|---|---|---|
| F1 | "product of the sides at v" | sheet, formula (1) |
| F2 | the range macros are removed, the sentences rewritten | sheet |
| F3 | no uniformity over the kernels is needed | sheet, after Theorem 1 |
| F4 | the step to the Wolff energy holds for every non-integer s, without a condition on (s,d) | sheet, step 2 |
| F5 | the earlier theorem (Riesz kernels alone) stays as Theorem 2 | sheet |

Also in the errata of `constructor_A.md` (items 1–5).

## Known and new
- **Known:** the converse (Mateu–Prat–Verdera 2005; Jaye–Nazarov 2016, Theorem 1.1); the same implication for *all* smooth odd kernels (Jaye–Nazarov 2016) and for the kernels x|x|^(−s−1)ψ(|x|) (Jaye–Nazarov–Tolsa 2018, Theorem 1.3); the Riesz kernels alone for s < 1 (Mateu–Prat–Verdera) and s > d−1 (Jaye–Nazarov–Reguera–Tolsa 2020); the step from a square function to the Wolff energy (Jaye–Nazarov–Tolsa 2018, Theorem 3.1). For non-integer s the Wolff energy is comparable with a square function of density differences (Chousionis–Prat–Tolsa 2016, Theorem 1.1; read again in arXiv:1410.5272v2, p. 2; no singular integrals). Single homogeneous kernels for 0 < s < 1 in the plane: Chousionis–Prat, Math. Z. 282 (2016), Theorem 1.1.
- **New as far as we can tell:** Theorems 1 and 2 for the pairs not settled in N041 (d ≥ 52, s > 13, d−s > 13), and their proof for all pairs; the kernel with a power of the area; the comparison of the sums over the vertices with its error estimate; Proposition 4.
- *Searches:* audit (Section 5), blind reconstruction (Section 9), and an independent priority check, `catalog/recheck/priority_check_1222.md`, Section 2 (08:39 PT, md5 852d625c53fcf2458c48c8b2f3873ee9): no earlier proof found.

## What is not settled (not part of N056)
- Whether the Riesz transform alone suffices for the pairs that are left open in N041. Theorems 1 and 2 use all homogeneous kernels at once and do not decide this.
- The size of D(d,s), and whether fewer kernels suffice. For s < 3, and for all pairs settled in N041, the Riesz kernels (degree 1) suffice.
- Integers s: the implication is false (s-planes). Whether the boundedness of all homogeneous odd operators implies the Jones energy condition for every integer 1 < s < d is not decided here.

**One check only, not on the sheet:** the remarks 12.2–12.4 of `constructor_A.md`; the quantitative form of Proposition 4 (blind reconstruction, Section 5, Remark).

## Record
Recorded on 22 December 2026, 09:05 PT: sheet N056 (solved); one consistent sentence on the sheets N041, N045 and N058 (their statuses and ranges are unchanged); one line in `catalog/openness/B_riesz.md` (block P108-Q2). N050 is about integers, where the theorem says nothing; its sheet is unchanged. The paper `paper/homogeneous-kernels-wolff-energy` was a draft at this time and is not part of the record.
Statement in an earlier paper that is out of date: `paper/riesz-square-function/main.tex`, l. 252 (the intermediate problem of [JN16, p. 3] is named there as open for the pairs that are left). *(Done on 22 December 2026, 19:35 PT: dated note in the paper.)*
