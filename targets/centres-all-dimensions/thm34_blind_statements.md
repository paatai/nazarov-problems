Curated by Paata Ivanisvili

# N121, centres of convex bodies: Theorems 3 and 4, statements for a blind reconstruction (level 1)

Do not open: `targets/centres-*` in the exchange folder, any `n121*` report there, `catalog/recheck/sweep_2026_12_29_older/`. You may read the sheet `problems/N121-*/problem.tex`.

## Setting

K is a convex body in R^d (compact, convex, interior points), d >= 3, h_K its support function, sigma the invariant probability measure on the unit sphere, D = diam K, R the circumradius, o the circumcentre (centre of the smallest ball that contains K), W = 2 int h_K dsigma the mean width, gamma_d the mean width of a segment of length 1,
- s = d int h_K(u) u dsigma(u), the Steiner point (it is also the mean over u of the support point of K in the direction u);
- g, the centroid of K; b, the centroid of the boundary with respect to the surface measure;
- i, the centre of a ball of maximal radius contained in K (any one of them, if there are several).

For m >= 2 let c_m = 1/int_0^pi sin^{m-2} and
 E_m = max over 0 <= a <= pi/2 of 1 + c_m [ int_0^a cos t sin^{m-2} t dt + cos a int_a^{(pi+a)/2} sin^{m-2} t dt - int_{(pi+a)/2}^pi sin^{m-2} t dt ],
 E'_m = max over 0 <= a <= pi/6 of c_m [ int_0^a cos t sin^{m-2} t dt + cos a int_a^{a+pi/2} sin^{m-2} t dt ].
Known inequalities that may be quoted: R <= j_d D with j_d = sqrt(d/(2(d+1))) (Jung); R <= W/(2 gamma_d) (Linhart).

## Statements

**Theorem 3.** (a) For every convex body K in R^d and every Y in K: |s - Y| <= E_d R and |s - Y| <= E'_d D, with E_d < 2 and E'_d < 1.
(b) E_{d-1} <= sup |s - i|/R and E'_{d-1} <= sup |s - i|/D (suprema over all convex bodies in R^d).
(c) For 3 <= d <= 7: |s - i| < E_{d-1} R and |s - i| < E'_{d-1} D for every convex body in R^d, and both constants are best possible. (The known proof uses Steinhagen's theorem on width and inradius and ends with an inequality in one variable that is checked by a computer.)

**Theorem 4.** Let sigma_d = 1/2 + (1/2) E sqrt(1 - u_1^2), u uniformly distributed on the unit sphere of R^d (so sigma_d < 1).
(a) |s - o| <= sigma_d R, |s - o| <= sigma_d j_d D, |s - o| <= sigma_d W/(2 gamma_d); moreover |s - o| <= 0.91 W/(2 gamma_d) for all d >= 3.
(b) |b - o| <= (1 - 1/(2d)) R and |b - o| <= (1 - 1/(2d)) j_d D.
(c) For the supremum Lambda_d(X,Y; size) of |X - Y|/size over all convex bodies in R^d, as d tends to infinity: Lambda_d(s,Y;R) -> 2 and Lambda_d(s,Y;D) -> 1 for Y = g, b, i; Lambda_d(X,o;R) -> 1 and Lambda_d(X,o;D) -> 1/sqrt(2) for X = s, b, g.

## Task

Prove or refute each statement; give the level (1 = from the statements only). Rigorous computations are allowed; then write down the finite statement that the program proves. Order: Theorem 4 (b), (a), (c), then Theorem 3 (a), (b), (c).
