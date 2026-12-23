Curated by Paata Ivanisvili

# Hints (level 2) for Theorem 1 and Theorem 3: plan only, no coefficients, no certificates

Read this only after an attempt at level 1 with `blind_statements_A.md`. Notation of that file; H = (s+1)/2, C = P+Q−R, D = C²−4PQ.

**Step 1. Ansatz.** Let V = P∂_P − Q∂_Q + (P−Q)∂_R. V kills PQ and C, and it is d/dt on the curve P = e^t, Q = e^{−t}, R = 2cosh t − C. For odd s (H an integer) look for B = VL, with L a finite sum with *real unknown coefficients* β(u,v), u > v integers,
 L = Σ β(u,v) (P^{u−H}Q^{v−H} − P^{v−H}Q^{u−H}) R^{1−u−v}.
Two pairs (u,v) already give one kernel with (A1). The rest of the family are *null forms*: combinations for which the sum of VL over the three vertices is 0. (A1) is a system of linear equations for the β(u,v).
For (A2) require L = (P−Q)(PQ)^{−H}R^{1−H}·(polynomial in D/(PQR) with coefficients W_k(P,Q,R), symmetric in P and Q, that vanish at (1,0,1)). Then the most singular part of L at x = y depends only on PQ and C, and V kills it. If 0 ≤ v and u+v ≤ H, no positive power of D/(PQR) occurs, and one linear condition on the β(u,0) is enough.

**Step 2. Shape of the multipliers.** Put p = |y−x|, q = |z−x|, t = log(p/q): B_x is (pq)^{−s} times a function of t and of the angle. Funk–Hecke in the angle, Fourier transform in t.
(a) *All dimensions at once:* expand in powers of C. The coefficient of C^n has as Fourier transform in t (Beta integrals and analytic continuation; the derivative d/dt gives a factor τ) a positive Gamma factor times a **polynomial Π(n,τ²)**. The functions C^n have non-negative Gegenbauer coefficients in every dimension, so Π(n,·) > 0 for all n gives (A3) for all large d.
(b) *One dimension d:* sum over n with Gauss' formula for ₂F₁(1). Then b_l(τ) is a positive factor times a **polynomial 𝒫 in X = (l−1)(l+d−1)/4 and e = τ²/4**; its coefficients are linear in β.
In both cases (A3) is the positivity of one explicit polynomial in two variables; the unknown β are found by linear programming on a grid and then rounded to rational numbers.

**Step 3. Change of dimension and of order (this is Theorem 3).**
(i) d′ → d < d′ with the same s: test the form on functions that concentrate near ℝ^d ⊂ ℝ^{d′}; compare the multipliers for the same l.
(ii) (s′,d′) → (s′−j,d): integrate B(P+|t|², Q+|t′|², R+|t−t′|²) over t, t′ ∈ ℝ^j. In polar coordinates, with the angle between t and t′, this makes sense for real j ≥ 1; the weight that appears relative to an integer number d′−d ≥ j of extra variables is a power series with non-negative coefficients in the cosine of that angle, hence a positive definite kernel. (A1) and (A2) are inherited.
(iii) For 0 < j < 1 one integration by parts (in the angle) continues the formula of (ii) analytically; the additional term is again positive if all the coefficients in Step 2(a) are.

**Step 4. The order of the argument for Theorem 1.**
1. d−s ≤ 3: the simplest kernel (two pairs (u,v), no null forms) is enough; look at the sign of its multiplier.
2. One form of order 13 with Π(n,·) > 0 for all n: use 0 ≤ k ≤ 1 in the power of D/(PQR). For small n apply Sturm's theorem in e; for the rest a sum-of-squares identity in two variables. With Step 3 all s ≤ 13 follow, integer or not.
3. d ≤ 50: finitely many odd s₁ between 15 and 49 in dimensions d₁ between 53 and 57, chosen such that the rectangles {s ≤ s₁−1, d−s ≤ d₁−s₁} cover what is left; no power of D/(PQR) is needed. Positivity of 𝒫: multiply by a power of (X+e+const) until all coefficients are positive, treat a few small l separately.
All computations in exact rational arithmetic.
