Curated by Paata Ivanisvili

# AUDIT — target `riesz-s2-sequence` (problem N055; 29 December 2026, PT)

**Subject.** Jaye and Nazarov (J. Eur. Math. Soc. 21 (2019), Question 10.4) ask whether a nonzero nice reflectionless measure for the s-Riesz transform, 1 < s < d−1, satisfies μ(B(0,R)) ≥ R^{s/2+ε} for all large R. For a *sequence* of radii the sheet N055 had this for every s except s = 2, d ≥ 4. This target closes the exception.

## Verdict (29 December 2026, 22:18 PT): VERIFIED (hostile audit and blind reconstruction passed)

"Nice" means μ(B(x,r)) ≤ Λr^s for all balls; "reflectionless" is the weak definition of Jaye and Nazarov (Part II, Section 2.3).

**Theorem.** Let 1 < s ≤ 3, d > s, and let μ ≠ 0 be nice and reflectionless. Then limsup_{R→∞} R^{−2s/3}μ(B(0,R)) = ∞. In particular, for s = 2 and every d ≥ 3 there are R_j → ∞ with μ(B(0,R_j)) ≥ R_j^{4/3}.

**Addition B (added 29 December 2026, after 23:13 PT).** Let 1 < s ≤ 3, d > s, and let μ ≠ 0 be nice and reflectionless. Then R^{−g}μ(B(0,R)) → ∞ as R → ∞ for every g < 2s/(s+3); for s = 2 every g < 4/5, for s = 3 every g < 1. Before, for all large R only g < 1/5 and g < 0.0105 were known in these two cases (`paper/reflectionless-growth`, Theorem 1).

*Not claimed:* Question 10.4 as printed (exponent above s/2 for all large R). For s = 2 and s = 3 it stays open. *(Added on 30 December 2026: the answer is yes for all d ≥ 3 and all s ∈ (1, d − 1), integer or not, see `targets/riesz-growth-remaining-orders/AUDIT.md`.)*

## Checks

| Claim | Constructor | Hostile audit (21:58–22:10) | Blind reconstruction, level 1 (21:58–22:18) |
|---|---|---|---|
| g < 2s/3, 1 < s ≤ 3, all d > s | Sections 1, 2 | VALID, every step derived again, own programs | PROVED as stated, own proof |
| end point g = 2s/3 | Section 3 | VALID | PROVED (Addition A; found without knowing Section 3 of the constructor, the statements file did not contain it) |
| s = 2, d ≥ 4 | special case | VALID | PROVED |
| **Addition B:** lim R^{−g}μ(B(0,R)) = ∞ for every g < 2s/(s+3), 1 < s ≤ 3, all d > s, all large R | not there | not there | proved there by the blind reader. **Second reader: VALID, nothing to repair** (22:37–23:13; every step derived again, and also the proof of the key inequality, Proposition 3) |

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_S2.md` | 5ae62542b3a670281adf2bc61db33be4 | the audited text, unchanged |
| `constructor_S2_v2.md` | 61fa850065c6b47d7042b816f4455442 | second version, added 31 December 2026, 13:35 PT. The proof is the same. The status paragraph, the list of quoted results (Q1), (Q2), the order of the choices and the quotation of the convolution formula are different. `../riesz-growth-all-radii/constructor_G2.md` and `../riesz-growth-remaining-orders/constructor_R7.md` quote Steps 4 and 5 from this version; the hostile auditors of these two texts read them there |
| `blind_statements_S2.md` | 4776c7aad609816aadaffc5ee88cca96 | statements given to the blind reader |
| `audit_hostile_S2.md`, `code_audit_S2/` | 22124ee17dbe71e9844bf7eb03d5967d | hostile audit, two programs with outputs |
| `blind_reconstruction_S2.md`, `code_blind_S2/` | fa1e6eb9be38c51a6f76c3971f185c69 | blind reconstruction, three programs; Addition B is near its end |
| `second_reader_addition_B.md` | a3557e5f6dd931fe126a480100e47e1d | second reading of Addition B (final version; it has one closing line more than the state f466526cf98a4e695accee6a1f935964 that was here until 31 December 2026) |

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
| **F3 to F6** four cosmetic additions to the proof (dominated convergence in Step 1; continuity of X_h; the angle Θ_0; the split in Step 5(d)) | not carried out in the constructor's text, which is copied unchanged; not needed in the paper, which uses the other proof |

## Known and new

Known: the theorem for non-integer s < 3 with the larger exponent ⅔⌈s⌉ (s < d−1); for s = 3 all g < 2; the two lemmas of Jaye and Nazarov on which both proofs start (Part I, Lemma 7.1; Part II, Lemma 10.1); the form for equal orders and its positivity for s ≤ 3 (`paper/riesz-square-function`); the scheme with square functions and iteration (`paper/reflectionless-cubic-identity`). New as far as we can tell: the case s = 2, the end point for s = 3, the passage to equal orders, and Addition B for s = 2 and s = 3. (For non-integer s < 3, s < d−1, Theorem 3(a) of `paper/reflectionless-cubic-identity` has the larger exponent 2k/(3s+3−2k), k = ⌈s⌉; at k = s this formula gives 2s/(s+3).) The auditor made three web searches and found no growth theorem for reflectionless measures of order 2; the search was short.

## Independence

Constructor, hostile auditor and blind reader are three different automated readers. The blind reader had read the sheets N052 and N055, as the statements file allows; they describe the method for non-integer s. The blind reader is also the integrator (sheet, this record). The second reader of Addition B is a fourth one. Paper: `paper/reflectionless-growth-small-order` (version 1.1 of 30 December 2026, final, passed two independent paper audits); it contains both theorems, with the audit's fixes F1 and F2 and the second reader's remarks 1 to 3. F3 to F6 concern the constructor's proof, which the paper does not use.
