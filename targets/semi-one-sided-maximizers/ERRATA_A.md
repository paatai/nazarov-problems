Curated by Paata Ivanisvili

# Errata to constructor_A.md (semi-one-sided-maximizers)

Written by the recorder, Tuesday 22 December 2026, 13:03 PT, from `audit_hostile_A.md`, Section 6. `constructor_A.md` is frozen (md5 294025f1d9096a32c4ebd4f546150f43) and is not changed. No statement and no proof is affected.

- **F1. (Z′) is false for general measures.** `targets/semi-one-sided-5/ERRATA_A2.md`: K = {600}, M = 4 and an explicit measure with 588 atoms. The status paragraph and Corollary 3(i) read as if it were open. So the restriction to maximizers is necessary.
- **F2. Credits.** Already in the record of `targets/semi-one-sided-5`: it is enough to look at maximizers (audit A, Proposition 4′; blind reconstruction A, Proposition 8; audit A2, Proposition 6′); at most max K atoms (audit A, Section 4(d); blind reconstruction A, 8.3(c)); the largest cost² is at least 1+4M² (blind reconstruction A, 8.2). Literature: J. A. Hummel, S. Scheinberg, L. Zalcman, J. Anal. Math. 31 (1977), 169–190 (at most n atoms for the n-th coefficient of zero-free bounded functions); J. Franke, Z. Wahrsch. verw. Gebiete 68 (1985), 337–364 (least favourable spectral densities).
- **F3. Ledger, last line.** For K = {k} the value 1+4M² of the largest cost² is proved for k ≤ 2 (`targets/semi-one-sided-5`); for k ≤ 7 there is one proof with one reader (audit A there, Proposition A).
- **F4. Section 5 (numerics).** In 10 of the 96 cases of the survey a measure with larger cost exists: {2,3,4,5}, M = 4; {5,6,7,8}, M = ½, 1, 2, 4; {1,12}, M = 2; {1,3,5,9,10}, M = 4; {5,16,20,21}, M = 4; {2,6,7,8,9}, M = 2; {2,7,9}, M = 4 (three of them verified with 40 digits, `code_audit_A/witness_check.py`). The values of U and V in these lines do not belong to maximizers; the bounds quoted there hold for the better measures as well. "A warning": the points with large U are not critical points; |v| is far from constant on their support.
