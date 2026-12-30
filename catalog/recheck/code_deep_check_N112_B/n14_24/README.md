Curated by Paata Ivanisvili

# Problem N112, own certificates in two positions for the dimensions n of the table below

**Result.** K = -K in R^n convex, h_K(u) vol(K cap u^perp) constant => K is an ellipsoid, for every n in the table. Computer-assisted; every inequality in interval or ball arithmetic.
External input: none for n = 14-18; the entropy bound (snbox) of the text, line 2014, with the constant 1.2296, for n >= 19; the quadratic variance theorem (letwin), line 1407, only where the table says so.
Not used for any n: (trsign), B >= 1-.35e, C < 1.39 / 1.35 / 1.32.
Run `bash verify.sh n [outdir]` for any n of the table (default outdir: recheck). Certificates: certs/*.txt. Results of the final checks: results/ (res_cover_n*.txt: date and conclusion).

**Notation.** m = n-1, <rho^m> = 1, x = 1/rho, f = rho^m, g = rho^(n+2), z = Rf = c/h, d = z-1, t = Laplacian z, w = cx-z, Y = Pi_2 f, A = <rho^n>, C = c/A, r <= min h, R >= max h.

**Plan.** Balanced position (Pi_2 f = 0): solutions with 1 <= c <= theta are balls. Covariance position (Pi_2 g = 0, <g> = A s^2): no solution with c >= theta. c_bal <= c_cov finishes. theta depends on n: table, params.txt.

**Inequalities used** (proof idea in brackets; details in METHOD.md, for the items marked (*) in METHOD4.md)
1. c grad x.grad z >= zw >= 0, |grad x|^2 <= r^-2-x^2, t <= (n-3+2R^2x^2)z. [support points; convexity of h; text Lemma 3.1]
2. z >= c/J(x), J = r^2x+((R^2-r^2)(1-r^2x^2))^(1/2). [K inside ball cut by the supporting half-space]
3. Pointwise variables of the quadratic form: v = M_xi f - 1 (mean of f over {u.e = xi}), v >= low(x)-1 [K contains conv(rB, +-rho(e)e)]; v = M_xi z - 1, c/R <= 1+v <= cx/xi [h(u) >= xi rho(e)].
   They are zonal images of f, so all their quadratic pairings are exact spectral sums with P_l(xi), P_l(xi) r_l.
4. Directional moments T_k = K_k rho^(n+2k), kernel (e.w)^(2k) (n >= 16). T_k = A s^(2k) Phi_2k(e) is a moment of the marginal in direction e; T_k <= a c + b z for finitely many lines (a,b).
   [Among marginals with given mass, height, width and second moment the profile "plateau, then affine (n-1)st root" has the largest higher moments; then an inequality in two variables, programs vl3, vl4.]
   n = 16-18: T_4 is a variable of the form. (*) n >= 19: T_k is multiplied by a radial weight of arbitrary sign (N5).
5. Gradient matrix: <grad phi_i.grad phi_j> = sum_l lambda_l <Pi_l phi_i, Pi_l phi_j> for powers phi of rho, with a positive matrix T1. [Green]
6. Convexity of x: <m x F - grad x.grad F> >= 0, F = b(x)w+y0(x) >= 0. [Laplacian x + m x >= 0]
7. <psi(x)t+psi'(x)grad x.grad z> = 0, <dt+|grad z|^2> = 0; <gY> = 0, <gY^2> <= <g>(n+2)<Y^2>/2. [Green; position]
8. Parameter region, all n. Covariance: s L0(C) <= h <= s H0(C) [marginals, extremal profiles], 1 <= A <= s, C <= c <= Cs, s L0(C) < 1 for a nonball. Balanced: s_e^2 >= 1/A [Jensen], so r >= L0(1/al)/(al c)^(1/2) for A <= al c;
   max rho <= c/b0 [averages of z over latitudes around a longest axis, own LP certificate certs/axial_n*.txt].
   n = 14-18: nothing else is used; the balanced certificates cover all A/c up to 1/b0.
   (*) n >= 19: in addition the entropy bound: s <= S_n and A >= s^n e^(-E_n) in the covariance position, and A/c <= S_n in the balanced position, because c/A is affine invariant (N6).
9. Near the ball (balanced, c in [1,c_1]): at c = 1 the form vanishes to second order at x = 1; the factor (x-1)^2 is divided out exactly.
10. (*) n >= 19 only: t z <= m z^2+2|grad z|^2 (N1); |grad z|^2 <= z^2(R^2x^2-1) (N2); two-sided bounds of Y(e), affine in c (N4); the quadratic variance inequality for rho^(n+4)(aY+b)^2 (N3), only where the table says (letwin).

**Certificate => exclusion.** A quadratic form in (1,d,t,Y,v) (and T_4 for n = 16-18) with coefficients depending on x, affine in c, has mean >= 0 by the mean relations and the spectral condition (S), and is < 0 pointwise by the pointwise inequalities and (P). Contradiction. (METHOD.md, Propositions 1 and 2; METHOD4.md, Proposition 1'.)

**Programs.** (P): vp3.cpp, vp4.cpp (directed rounding, all x). (S) all even degrees with tail, moment inequalities: vs3.py, vs4.py (256-bit balls). (L) the lines in 4: vl3.cpp, vl4.cpp. Cover of the region and b0: cover3.py, cover4.py.
Suffix 3: covariance certificates for n <= 18 and all balanced certificates; suffix 4 (with fmt4.h): covariance certificates for n >= 19.
check_direct.py, check_direct4.py, check_ineq4.py: independent floating-point tests from the definitions, not part of the proof. search4/: programs that found the certificates (heuristic, not part of the proof; some of them contain paths of the working folder).

| n | theta | b0 | balanced certificates | covariance certificates | rectangular cells in the coordinates (each with all c) | external input |
|---|---|---|---|---|---|---|
| 14 | 1.1 | 0.693 | 9 | 60 | (C, s) | none |
| 15 | 1.09 | 0.69 | 12 | 77 | (C, s) | none |
| 16 | 1.08 | 0.687 | 15 | 89 | (C, s) | none |
| 17 | 1.07 | 0.6842 | 15 | 45 | (C, s L0(C)) | none |
| 18 | 1.055 | 0.682 | 15 | 33 | (C, s L0(C)) | none |
| 19 | 1.04 | 0.68 | 8 | 17 | (C, s L0(C)) | (snbox) |
| 20 | 1.03 | 0.678 | 10 | 21 | (C, s L0(C)) | (snbox) |
| 21 | 1.03 | 0.6765 | 10 | 37 | (C, s L0(C)) | (snbox) |
| 22 | 1.03 | 0.675 | 10 | 38 | (C, s L0(C)) | (snbox) |
| 23 | 1.03 | 0.673 | 6 | 71 | (C, s L0(C)) | (snbox) |
| 24 | 1.03 | 0.672 | 7 | 46 | (C, s L0(C)) | (snbox); (letwin) in 46 of the 46 covariance certificates |
