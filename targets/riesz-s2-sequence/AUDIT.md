Curated by Paata Ivanisvili

# AUDIT — target `riesz-s2-sequence` (problem N055; 29 December 2026, PT)

**Subject.** Jaye and Nazarov (J. Eur. Math. Soc. 21 (2019), Question 10.4) ask whether a nonzero nice reflectionless measure for the s-Riesz transform, 1 < s < d−1, satisfies μ(B(0,R)) ≥ R^{s/2+ε} for all large R. For a *sequence* of radii the sheet N055 had this for every s except s = 2, d ≥ 4. This target closes the exception.

## Verdict (29 December 2026, 22:18 PT): VERIFIED (hostile audit and blind reconstruction passed)

"Nice" means μ(B(x,r)) ≤ Λr^s for all balls; "reflectionless" is the weak definition of Jaye and Nazarov (Part II, Section 2.3).

**Theorem.** Let 1 < s ≤ 3, d > s, and let μ ≠ 0 be nice and reflectionless. Then limsup_{R→∞} R^{−2s/3}μ(B(0,R)) = ∞. In particular, for s = 2 and every d ≥ 3 there are R_j → ∞ with μ(B(0,R_j)) ≥ R_j^{4/3}.

*Not claimed:* Question 10.4 as printed (all large R). For s = 2 it stays open.

## Checks

| Claim | Constructor | Hostile audit (21:58–22:10) | Blind reconstruction, level 1 (21:58–22:18) |
|---|---|---|---|
| g < 2s/3, 1 < s ≤ 3, all d > s | Sections 1, 2 | VALID, every step derived again, own programs | PROVED as stated, own proof |
| end point g = 2s/3 | Section 3 | VALID | PROVED (Addition A; found without knowing Section 3 of the constructor, the statements file did not contain it) |
| s = 2, d ≥ 4 | special case | VALID | PROVED |
| **Addition B:** lim R^{−g}μ(B(0,R)) = ∞ for every g < 2s/(s+3), all large R | not there | not there | proved there by the blind reader. **Second reading not finished** (`EX/n055_additionB_second_reader.md`). Not used on the sheet |

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_S2.md` | 5ae62542b3a670281adf2bc61db33be4 | the audited text, unchanged |
| `blind_statements_S2.md` | 4776c7aad609816aadaffc5ee88cca96 | statements given to the blind reader |
| `audit_hostile_S2.md`, `code_audit_S2/` | 22124ee17dbe71e9844bf7eb03d5967d | hostile audit, two programs with outputs |
| `blind_reconstruction_S2.md`, `code_blind_S2/` | fa1e6eb9be38c51a6f76c3971f185c69 | blind reconstruction, three programs |

In the exchange folder the last two reports have the names `n055_s2_audit_hostile.md` and `n055_s2_blind_reconstruction.md`.

## The two proofs

Both test the reflectionless equation for ν = χ_Rμ with a field that is a Riesz transform of ν of slightly smaller order, use a quadratic form that is diagonal in spherical harmonics and in log|y−x| and is non-negative for s ≤ 3, and iterate in R. They differ in the middle.
- *Constructor:* fields K_{s−a}∗ν and K_{s−b}∗ν with a, b > 0. An estimate for thin triangles compares ⟨X_a,X_b⟩ with ‖X_{(a+b)/2}‖². So only the form with two equal orders is needed.
- *Blind reader:* the pair of orders s and s−|κ|. The form has one more term and the factor 1+κ/2; then κ → 0 needs only weak convergence, and no estimate for triangles. This is shorter. The sheet follows this proof.
- Absorption: the constructor bounds |V|² by an integral of |U_τ|² with the weight (τ/R)^{1/2}, the blind reader by G² with the factor η²(1+log 1/η). Both work although the density need not tend to 0 at small scales.

## Fixes of the audit

| Fix | Where |
|---|---|
| **F1** credit and exact novelty: larger exponents ⅔⌈s⌉ are known for non-integer s < 3; for s = 3 all g < 2 are known; the method is that of `paper/reflectionless-cubic-identity` and `paper/riesz-square-function` | sheet, after the Theorem and in "Novelty and credit"; below |
| **F2** state the end point together with g < 2s/3 | sheet, statement of the Theorem |
| **F3 to F6** four cosmetic additions to the proof (dominated convergence in Step 1; continuity of X_h; the angle Θ_0; the split in Step 5(d)) | not carried out in the constructor's text, which is copied unchanged; to be done in the paper |

## Known and new

Known: the theorem for non-integer s < 3 with the larger exponent ⅔⌈s⌉ (s < d−1); for s = 3 all g < 2; the two lemmas of Jaye and Nazarov on which both proofs start (Part I, Lemma 7.1; Part II, Lemma 10.1); the form for equal orders and its positivity for s ≤ 3 (`paper/riesz-square-function`); the scheme with square functions and iteration (`paper/reflectionless-cubic-identity`). New as far as we can tell: the case s = 2, the end point for s = 3, and the passage to equal orders. The auditor made three web searches and found no growth theorem for reflectionless measures of order 2; the search was short.

## Independence

Constructor, hostile auditor and blind reader are three different automated readers. The blind reader had read the sheets N052 and N055, as the statements file allows; they describe the method for non-integer s. The blind reader is also the integrator (sheet, this record). There is no paper yet; see `PROPOSAL_paper.md` in the exchange folder.
