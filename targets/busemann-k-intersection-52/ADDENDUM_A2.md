Curated by Paata Ivanisvili

# Addendum to constructor_A2.md (credit; no statement or proof is changed). 08:32 PT, 22 December 2026

1. **Corollary 5 (Radon transform).** Section 4 of `constructor_A2.md` says that no source was found for exponents k other than 1. A search after the freeze found B. Rubin, *Fractional integrals associated with Radon transforms*, Forum Math. (2023), DOI 10.1515/forum-2023-0188, arXiv:2208.09080. Theorem 6.1 there gives the boundedness, with exactly these exponents
   (p = (d+1)/(d+alpha), q = (d+1)/(1-alpha), alpha = 1-k), for the one-sided fractional integrals and derivatives of the Radon transform; the author notes that the two-sided operators (our R_k is his R_0^{1-k}) can be treated in the same way. Constants are not computed there. So only the best constant for k different from 1 and the equality cases remain as new claims.
   For k = 1 the best constant is due to Christ (and Drouot, Flock for k-plane transforms); our constant agrees with theirs (checked for d = 2,...,8 with 30 digits, and by hand for all d).
2. **Item (2) of the sheet.** Section 5 of `constructor_A.md` lists it as additional information. This is right only if one of the k_i is larger than n/2; if all k_i <= n/2, item (2) follows from Corollary 2 and Hoelder's inequality (`constructor_A2.md`, Section 6).
