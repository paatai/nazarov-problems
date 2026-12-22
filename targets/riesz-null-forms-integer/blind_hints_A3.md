Curated by Paata Ivanisvili

# Hints (level 2) for Theorem 7: plan only, no coefficients, no certificates

Read this only after an attempt at level 1 with `blind_statements_A3.md`. Notation: s = 2H−1, h = d/2.

**Step 1. The forms.** The second statement of Theorem 7 follows from the first one by the black box (Theorem 3). For the pairs of the table (s odd), use the kernel of [I] plus *null forms*: B = VL, V = P∂_P−Q∂_Q+(P−Q)∂_R, L a finite sum Σβ(u,v)(P^{u−H}Q^{v−H}−P^{v−H}Q^{u−H})R^{1−u−v} with integers u > v ≥ 0, u+v ≤ H. The kernel of [I] has two terms. A null form belongs to a triple of integers p < q < r, p ≥ 0, p+q+r = H: L is the antisymmetrization of P^{p−H}Q^{q−H}R^{r−H} (times R); its vertex sum is 0. Use *few* null forms: p ≤ 4 and q in a set that grows geometrically (so about log H different values of q). The unknowns are one real coefficient per triple.

**Step 2. The multipliers** (Funk–Hecke in the angle, Fourier in log(|y|/|z|), Beta integrals, Gauss' formula) are a positive factor times one polynomial 𝒫(X,e), X = (l−1)(l+d−1)/4, e = τ²/4, linear in the coefficients, of degree about H. The positivity of (s,d) follows from 𝒫(X,e) > 0 at X = X_l for all integers l ≥ 0 and all e ≥ 0.

**Step 3. The criterion.** For large H pointwise positivity is hard to certify directly; coefficient positivity works: choose a small l₀ (6 to 8), write X = X_{l₀}+X′ and require that all coefficients of (X′+e+c)^k·𝒫(X_{l₀}+X′,e) are ≥ 0 (k from 0 to about 60, c a positive integer); for the finitely many l < l₀ the same for the polynomials in e alone. These are linear conditions on the unknown coefficients: solve them by linear programming (maximize the smallest coefficient, after scaling every row by its largest entry; the coefficients of 𝒫 differ by hundreds of orders of magnitude, so compute them exactly and scale before converting to floating point), round to about 10 significant digits and check exactly.

**Step 4.** All computations in exact integer or rational arithmetic. Compute 𝒫 by running products of the factors X+e+j(h−j)+iη(h−2j), η² = e, as polynomials in (X′,e) with integer coefficients.
