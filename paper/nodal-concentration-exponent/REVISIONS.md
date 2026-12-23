Curated by Paata Ivanisvili

# REVISIONS: "The optimal exponent in the exponential concentration of the number of nodal domains of random spherical harmonics"

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 = version 1.0 (15 pages) | 9458f8917d99197b66423a1abf834e75 | read completely by both paper auditors: all statements correct, all proofs complete, 0 fatal, 0 major |
| **final = version 1.1** (15 pages) | 8a945c8d748943f3613450640d97bb32 | this version, 22 December 2026 |

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (M1–M4, `code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (findings 1–5, `code_audit2/fixes.diff`). All 9 points are applied.

| Place | Change | A1 | A2 | Text used |
|---|---|---|---|---|
| Section 1.2, after the proof of Corollary 3 | which tails: the optimal power is 1 for two-sided deviations and for the lower tail; for the upper tail alone only "at most 1" is known; it is not known whether (1.1) holds for p = 1 itself | M1 | 1 | A2, with a sentence on p = 1 and a reference to the questions (1) and (2) of Section 1.5 |
| Section 1.5 | label | M1 | 1 | both |
| Section 1.3, first paragraph | concentration for other smooth Gaussian fields: Beliaev, Muirhead and Rivera (2020), McAuley (2026); new references [BMR20], [McA26] | M2 | – | A1; in the next sentence "the same scheme" is now "the scheme of [NS09]" |
| Section 1.3, second paragraph | second-order concentration on the sphere: Bobkov, Chistyakov and Götze (2017); new reference [BCG17] | M3 | – | A1 |
| Proof of Lemma 6.1 | why 2 dist(z,m) = dist(z,z′): dist(z,m) ≤ ¾l < πν/2 | M4 | – | A1 |
| Section 1.4 | "a deviation of size ε to one side" | – | 2(a) | A2 |
| Section 1.4 | the lower bound of Nazarov and Sodin comes from the event that a zonal harmonic dominates the rest of f_n | – | 2(b) | A2 |
| Abstract | Theorem 4: "if η > 0 is small, n ≥ n₁(η)" | – | 3 | A2 |
| Theorems 1 and 4 | ε₀ and η₀ are in (0,1) | – | 4 | A2 |
| Lemma 3.2(c) | 0 < p < 1 | – | 4 | A2 |
| Lemma 4.2 | meaning of u(c_j(t)) for complex t | – | 5 | A2 |

The statements about other papers in the new sentences were compared with the originals: Corollaries 1.6 and 2.18 of arXiv:1811.08169, Corollary 2.5 of arXiv:2601.04002. The data of the new journal references agree with the DOI registry.

## Optional change of audit 2 (checked in `SECOND_CHECK_optional.md`)

- **Included:** the power 3/2 of the logarithm in place of 5/2 in Theorems 1 and 4 and in Remark 5.1. All nodal lines of diameter up to about log(1/η) are put into one functional, and the other ones are cut at the height A/L instead of A log(1/η)/L. Changed places: abstract, Theorems 1 and 4, one half-sentence in Section 1.4, (4.1), Section 4.1, Lemmas 4.2, 4.3 and 4.4(d), Proposition 4.5, Section 5.

Theorem 2, Corollary 3, Proposition 3.3 and Section 6 are those of draft 1. The numbers of all statements and formulas are unchanged.
