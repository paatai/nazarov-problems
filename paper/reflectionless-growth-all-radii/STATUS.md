Curated by Paata Ivanisvili

Status: DRAFT, paper audit pending

- Version 0.1 (non-integer orders), 30 December 2026, 02:18 PT. Pages: 18. md5 of `main.tex`: c70240260dc025c7df3d49090cb7e0a8.
- Title: Growth of reflectionless measures for Riesz transforms at all large radii. Sheet: N055.
- Sources: `targets/riesz-growth-all-radii/constructor_G.md` (md5 as audited b310cdc00297e49d5ea6b9a956a3f375), `blind_reconstruction_G.md` (md5 0650bc46b2c761d5158c961cf5ad502e). Hostile audit: VALID, all corrections are built in. The paper joins the proof of the constructor and that of the blind reconstruction and takes the shorter one for each part, see `AUDIT.md`, Section 4.
- New: Theorem 1.1 (all large radii, non-integer 4/3 < s < 3), Theorem 1.3 (Liouville theorem on R^k with a weak hypothesis at small scales). The remark on larger orders was checked by the hostile auditor and by the integrator only.
- Quoted without proof: `paper/reflectionless-cubic-identity` (final), the facts (F1) to (F4) in Section 2.

Points that a paper auditor should attack:
1. Proposition 3.1 and Corollary 3.2: the cubic estimate at every radius and every centre; the far terms; the constants do not depend on R.
2. Lemma 4.3 (the far field on the support): the null set in step (i), the choice of the scale r, the two integrals in step (iii).
3. Proposition 5.1 (one barrier function): the annulus, the pairs with |y| large, the order of the constants C_1, c_1, C_2.
4. Proposition 6.2 (the form on R^k as a limit from R^(k+1); the factor kappa' in front of the second term) and Proposition 6.3 (the constant does not tend to 0 as kappa' tends to 0; Lemma 6.4).
5. Lemma 6.5 (heat flow, commutator), Lemma 6.7 (absorption; order of the constants kappa_*, gamma_0, kappa_0).
6. Lemma 6.8 (maximum principle) and the verification of its hypotheses: the formula for the product of density and field, the exponent (kappa_* - 1)/2, the error terms O(exp(-c/sigma)).
7. Section 7: the limit measure, the equation (L3), the last computation of exponents.
8. Theorem 1.3 against Proposition 3.3 of Jaye and Nazarov (what is new).
