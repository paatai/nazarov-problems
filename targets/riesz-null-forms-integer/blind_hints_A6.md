Curated by Paata Ivanisvili

# Hints (level 2) for Theorem 13: plan only, no coefficients

Read this only after an attempt at level 1 with `blind_statements_A6.md`. Notation of `blind_hints_A.md` and `blind_statements_A4.md`, Section 1.

1. By the duality it is enough to treat the orders 17, 19, 21, 23, 25, 27 and 31 (or 29) in the one dimension d = 60. The rest of Theorem 13 is bookkeeping with Theorem 3.
2. For each of these orders look for one kernel of the class 𝓛 with K = 2 (K = 0 is not enough). In a fixed dimension d with u+v < d/2+1 the multipliers are a positive Gamma factor times one polynomial 𝒫(X,e), X = (l−1)(l+d−1)/4, e = τ²/4, linear in the coefficients β(u,v).
3. Solve by linear programming on a grid of (l,e): natural weights (the size of the products of Gamma factors), grid spacing at most 6 % in e, and very large e as well (otherwise the leading coefficient comes out negative). Refine where the polynomials have narrow minima.
4. Round to 12–14 digits and verify exactly: Sturm sequences in e for l < 60; for l ≥ 60 all coefficients of 𝒫(X_60+X′,e) are positive (if necessary after multiplication by a power of X′+e+c).
