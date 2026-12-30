Curated by Paata Ivanisvili

# Erratum to `targets/sparse-information-loss-5/constructor_A4.md` (n = m = 2; md5 2f073ecb34863606d61ea7bc2b927392)

30 December 2026. The file itself is not changed, because later texts quote its md5.

1. **Section 9, last sentence.** The linear programmes with sampled data for m = 2, n = 3, 4, 5, 7 are not reliable: they rest on random samples only. With multipliers of degree at most 3 no certificate was found for (n,m) = (4,2), (5,2), (2,3), see `constructor_A6.md`, Section 5, item 3. For n = 3, m = 2 a certificate exists (`constructor_A6.md`, Lemma 4), but of a more general form. The sentence is not used in any proof.
2. **Section 10, credit.** For m = 1 a local form of the theorem of Stein with all Riesz transforms is Lemma 2.4 of A. K. Lerner, *A characterization of the weighted weak type Coifman–Fefferman and Fefferman–Stein inequalities*, Math. Ann. 378 (2020), 425–446, arXiv:1910.07245.
3. **Status.** Hostile audit (30 December 2026, `audit_hostile.md` of this folder): Theorem 5, Corollary 2, Theorem 6 and Proposition 5 VALID; the certificate of Lemma 4 was verified again in exact arithmetic with another program. There is no blind reconstruction. The Theorems 5 and 6 and Corollary 2 also follow from the case n = 3, m = 2 (`constructor_A6.md`), without the certificate of A4: see `note_descent.md`, half a page, not yet read by a second reader.
