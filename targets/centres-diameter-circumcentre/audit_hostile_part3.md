Curated by Paata Ivanisvili

# N121 – hostile audit of DO3 (d = 4, bodies of diameter close to 2R: Theorem 13, Corollary 14, Lemmas 15-18)

Started 30 December 2026, 08:58 PST. Status: COMPLETE (30 December 2026, 09:18 PST). Programs: `n121_T10_DO2_code/do3/`.

Text audited: `n121_DO3_audit_version.md`, md5 73a9fb1945dfcd4520b16bb270935b67 (checked: agrees).

## 0. Verdicts

| claim | verdict |
|---|---|
| Lemma 15 (stability of |g-o| < c_4R) | **VALID** |
| Lemma 16 (plane lemma) | **VALID** |
| Lemma 17 (half-planes through a chord) | **VALID** |
| Lemma 18 (K. Ball) | **VALID** |
| Theorem 13 | **VALID** |
| Corollary 14 | **VALID** |

## 1. Lemma 15 (derived again, with the quoted parts of [A3])

- **(2.1).** x_n+(rho/4)(K_n-x_n) is in K_n (convexity) and in B(x,rho) for large n (diam <= 2). Volume fraction (rho/4)^4. So a closed set near which the uniform measures concentrate contains all limit points. Right.
- **Step 1.** 5|g_n| = <y_n,v>+4E<z,v> (s = |x-y|/|z-y| has the density 4s^3, independent of z). 5c_4 = 4-eps and <z,v> <= 1 force <y_n,v> -> -eps, E<z,v> -> 1, so z -> v in measure, and K_n -> [y,v]. The unit sphere meets [y,v] in v and at most one more point; 0 in the hull of the limits of the contact points (at most 5 points by Caratheodory, convergent weights) would need -v, but <y,v> = -eps > -1. Right.
- **Step 2 (i).** Lemma B with (0,0) gives x_n <= 4/5, with (1,0) and the direction -e_1 gives x_n >= -3/5. For s >= 0: s x_n <= (4/5)kappa^{-1/2} < (4/5)h = gamma (kappa = 1.8437, kappa^{-1/2} = .7365, h = .8621); for s < 0: s x_n <= (3/5)eps < gamma. Right.
- **Step 2 (ii), condition (C) in the limit.** If some direction of M has l > h, then {l > h} meets the open interval of directions of M in a nonempty open interval; such directions are directions of M_n with l_n >= h for large n, so the closed condition passes to the limit; every direction of M with l >= h lies in the closure of this interval. So (C) holds for M. If no direction has l > h, (5.1) of [A3] gives Phi(M) < 0. Right.
- **M n {y = 0} may be larger than [0,1] x {0} in the limit.** I went through the proof of Proposition 11: (i) the direction chi = pi has l = -s < eps < h; Lemma H uses only that 0 and (1,0) are in M and that all points of M_gamma have y > 0; the latter needs |s| < gamma, which is true for d = 4, because s < s_max = .572 and -s < eps = .552 are < gamma = .690. The value s = kappa^{-1/2} is covered by (5.2), which does not use 1-kappa s^2 > 0. Right. (For d = 3 eps = .612 > gamma = .597, so the remark "the proof works for every d >= 3" needs an extra word for d = 3; see issue C-4.)
- **Equality for (s,tau) = (0,1).** (C) says chi <= pi/2 for all directions of M. Equality in Lemma H: M = M° = M''. The triangle case is impossible: (d+1)Phi <= z^3(z/4-h/3) < 0. So M = N(chi_1,chi_m); if sin chi_m < h, lowering chi_2 increases V strictly, impossible; so chi_2 = chi_m, sin chi_m >= h. V <= W_1(X_1;0) with equality only for X_2 = 0, because z(X) > z(X_2) >= h on (0,X_2). w' = cos^2 psi(1-sin psi)(cos psi-h), so w has exactly one maximum on [0,pi/2), at cos psi = h, with the value E(0) = 0. Hence M = N_*. **The extremal slice is unique.** Right.
- **Step 3.** All Phi <= 0, so the volume in slices that are not eta-good is <= o(1)/c(eta) |K_n|. a_j(k) decreases in k and sum_j a_j(k) = 1; since there are at most 5 indices, the limits add up to 1, so the indices with limit 0 have a_j(k) = 0 for every k. For the others s_j -> 0, N(p) is in K_0, and K_0 is in the union of the N(p). K_0 n v^perp = union of finitely many segments [0,p] is convex, so Q = {e} or {e,-e}; Q = {e} contradicts 0 in the hull of the contact points, because <x,e+v> > 0 for all unit vectors x of N(e). Right. Caratheodory in Lemma G (both cases) gives at most 5 points. Right.

- *Numerical attack on Step 2* (`own_lemma15.py`): the largest value of Phi/m over the extremal sets N(chi_1,chi_2) of Lemma H with (C), for each (s,tau). It is 0 only at (0,1), attained at chi_1 = arcsin h, chi_2 = pi/2. For tau = (1-s^2)^{1/2} it is about -.10s^2 (s < 0) and -.12s^2 (s > 0), for s = 0 it is -.69(1-tau). So the claim is confirmed.

**So all near-extremal bodies are close to one body E(e,v), unique up to rotation. Lemma 15: VALID.** It is a compactness statement; no rate is given and none is claimed.

## 2. Lemmas 16-18 (derived again)

- **Lemma 16 (0).** K' is a convex body in R^4 with the profile S and the density pi eps^2 r^2; R'^2 >= 1+|o'|^2 because of e, -e; so |o'| <= eps and Theorem (a) of the sheet gives |(mean a, mean r)| <= c_4 in the limit. Second claim: Lemma B with p = e. Right.
- **(a).** eta <= 1/20: mean of +-a <= (3+sigma)/5 <= .604, r <= .07; right. eta > 1/20: all three changes (hull with (+-1,0), cut at r = 0, density) are O(|mu|+sigma), the denominators are >= (1-sigma)eta^3/6. Right; C_1 is absolute.
- **(b).** The map: 1-r^2 = (1+theta)(1-r')(1+r'-theta(1-r')) <= (1+theta)(1-r'^2). sigma' <= sigma+theta/2. (3.1) and both cases recomputed. Numbers (ball arithmetic): zero of the bracket .69813 (text .6982, rounded up), integral .011446, 2(.011446)/.098 = .2336 <= .235, m >= .09858; the coefficient of theta is .1175+.005-.2925 = -.170. Right. *Attack:* own maximization over hulls of the base and an arc (`own_lemma16.py`): the true slope in |mu| is .285, in sigma .053; the bound of (b) holds with a reserve >= 1.8e-5 at |mu| = 1e-4 and .0037 at |mu| = .02; in (a) the largest slope found is .22.
- **(c).** Right.
- **Lemma 17.** a^2+(r+mu)^2 <= 1-|m|^2+mu^2 <= 1; <m,v>-mu<omega,v> = |v'|<m,v_1-cos psi omega>, |v_1-cos psi omega| = sin psi; |nu|^2 = 1-|v'|^2 sin^2 psi; .49c_4 = .338 > .3. (ii): |v'|cos(1/20) >= .9987. (iii): at most 3/200. Right.
- **Lemma 18.** f(omega) = int L(r omega)r^2dr, L concave on its support. With 1/t = 1/r+1/s: t(x+y) = (t/r)(rx)+(t/s)(sy), t/r+t/s = 1; so Ball's one-dimensional lemma applies and evenness is never used. Right.

## 3. Theorem 13

**Order of the constants:** C_1 (Lemma 16) -> K_1 -> m_0 (Case 1) -> r_0 -> C_2, C_3 -> then n -> infinity. All are absolute and are fixed before the sequence; n must be large (i) for the classification of the contact points in A, B, F, (ii) so that b_n is small. Consistent. So "eps_0 exists, not explicit" is a correct conclusion of the proof by contradiction.

- **Start.** |g_n| >= (c_4/2)D_n, |g_n| < c_4: D_n < 2, |g_n| -> c_4. Lemma 15, rotation about v. Unit vectors in E(e,v) are e, -e and those with <x,v> >= h; so A, B, F cover the contact points for large n, and those in A, B converge to e, -e. Right.
- **Case 1.** p-q is orthogonal to p+q, so m = (p+q)/2, sigma = 1-(1-|m|^2)^{1/2} <= |m|^2, <m,v> = <p+q,v>/2 <= -K_1|m|^2; m = 0 would give D = 2. All four ranges of psi checked: the sum is <= (1.21/1.2+2-.09K_1)|m|^2 <= -9.5|m|^2; for mu >= 0 |m| <= sin psi/(.9K_1), the bracket is <= -.24; psi > 1/20: defines m_0. psi = 0 has mu = -H < 0. Right.
- **Case 2, masses.** Lambda_F <= 1.25r_0, Lambda_A, Lambda_B in (.45,.55); b^2 = sum of the two variances. (5.2): |P+Q| <= (2Lambda_F+b^2)/.45; -.8/.55+.05 < -1.4. Averaging over p and q (independent) is allowed, because the assumption of Case 2 holds for all pairs. 1.39Lambda_F <= (.06+K_1/2)b^2. (5.3) right. b = 0 would give P = -Q, |P| = 1, D = 2.
- **Vertical spread.** z_p >= -K_1|p-P|^2-(.6K_1+.05)b^2; mean 0, so IE|z_p| <= 4K_1b^2, IE z_p^2 <= 8K_1r_0b^2 <= 8e-4 b^2. Right. *Horizontal point:* Var(F(y)) <= Lip^2 Var(y) with Lip <= 3.1r_0; IE beta^2 <= .002b^2; IE|h|^2-IE beta^2 >= .49b^2. Right.
- **(5.4), (5.5).** |m| <= 3K_1b^2, sigma = 2b^2, D^2 >= mean|p-q|^2 = 4-b^2-|P+Q|^2 >= 4-2b^2, M >= c_4-b^2. .3(2/pi)^2 = .1216. Right.
- **(5.6), (5.7), the logarithm.** The arc of W on a meridian from w has length <= 2C_3b; F(y) <= 1; the same azimuth y is used in both formulas. Line through w_0 and F^{1/3}omega_y in polar coordinates: 1/rho = [sin(chi_y-zeta)F^{-1/3}+sin zeta/|w_0|]/sin chi_y; (.7/5)^3 = .0027 >= 10^{-3}; sin(chi_y-zeta) >= 1/2 needs C_3b <= .0118. Total: 0 <= (2C_2C_3-8e-6 log(1/(8C_3b)))b^3 int F-..., so F = 0 almost everywhere, then f = 0 on W and, by (5.5), on Omega. Right.

*Numerical attack* (`attack13.py`): bodies in R^4 thin in one direction, contact points (+-cos b,0,+-sin b), optimized part of the sphere, .001 <= b <= .6: |g|/D is always smaller than c_4/2; the deficit is about .09 b^{2/3} (one side) and .13 b^{2/3} (both sides), much more than the possible gain O(b^2). No counterexample.

**Lemmas 16, 17, 18 and Theorem 13: VALID.**

## 4. Corollary 14

K_n with R = 1, o = 0, |g_n|/D_n -> Delta_4 > c_4/2. For large n the quotient is > c_4/2, so D_n^2 > 2.8 (Theorem 12) and D_n < 2-eps_0 (Theorem 13). Blaschke and weak compactness give (K_0,m_0); R, o, D are continuous for the Hausdorff metric, the barycentre for weak convergence on a bounded set. So |g(m_0)|/D(K_0) = Delta_4 and 2.8 <= D(K_0)^2 <= (2-eps_0)^2. The maximizer may be flat; this is what "generalized body" allows. **VALID.** (For the statement "Delta_4 = c_4/2 unless some body with 2.8R^2 < D^2 < (2-eps_0)^2R^2 has a larger quotient" the corollary is not even needed.)

*Uniqueness of the extremal body, answer to the question in the task.* Yes: by Lemma 15 the limit set is E(e,v), unique up to rotation. The limit of the uniform measures is unique, too: the good slices carry the density y^2 on N(e) and N(-e) with weights a and 1-a, and since the barycentre is c_4 v, a = 1/2.

## 5. Table: step – what was checked – result

| step | what I checked | result |
|---|---|---|
| L15, Step 1, (2.1) | cone measure, limits of contact points | right |
| L15, Step 2 | flat limits; (C) in the limit; M n {y=0} larger than [0,1]; equality only for N_* | right |
| L15, Step 3 | at most 5 points, a_j(k), K_0 lies in one plane | right |
| L16 | affine map, constants (ball arithmetic), own maximization | right |
| L17, L18 | algebra; no evenness in Ball's theorem | right |
| T13, Case 1 | four ranges of psi, order of the constants | right |
| T13, Case 2 | (5.2)-(5.7), azimuth, logarithm | right |
| C14 | compactness, continuity | right |
| attack on L15, Step 2 | largest Phi/m for given (s,tau) | 0 only at (0,1,N_*) |
| attack on T13 | families with spread b, .001 <= b <= .6 | no counterexample |

## 6. Issues, with complete fixes

No fatal issue, no gap in the claims T13, C14, L15-L18.

**C-1 (to be fixed: wording of the proposed sheet text).** "so the known extremal bodies are isolated maxima" is more than Theorem 13 says: for a generalized (flat) body with (2-eps_0)R <= D < 2R Theorem 13 gives only a quotient <= c_4/2. The wording is nevertheless justified by the following stronger form, which has almost the same proof; add it (or write "near D = 2R the quotient stays below c_4/2").

> **Theorem 13'.** There is eps_0 > 0 such that |g-o| <= (c_4/2) diam K-(4R^2-(diam K)^2)/(4R) for every convex body K in R^4 with diam K >= (2-eps_0)R.

*Proof.* Otherwise there are K_n with R = 1, D_n -> 2, |g_n| > (c_4/2)D_n-(4-D_n^2)/4. By Theorem (a) D_n < 2 and |g_n| < c_4, so |g_n| -> c_4 and everything in Section 5 up to the two cases holds. Let delta = M-|g|; then int_Omega fE = -delta|K|.
*Case 1.* The four estimates give E <= -|m|^2 for all omega (after decreasing m_0): -9.5|m|^2; -(1/5)sin^2 psi <= -(1/5)(.9K_1)^2|m|^2; -(3/10)sin^2(1/20)+(1+2C_1)|m|+(1+C_1)|m|^2; -1/2. So delta >= |m|^2 = 1-|p-q|^2/4 >= (4-D^2)/4.
*Case 2.* By (S) and (5.7') below, with L = 8C_3, half of int_{Omega\W} f|E| is >= 2.9C_2C_3b^3 int F; the other half is >= C_2b^2 int_{Omega\W} f, because |E| >= .08psi^2 >= 2C_2b^2 for C_3b <= psi <= pi/2 and |E| >= 1/2 beyond. By (5.6) C_2b^2 int_W f <= 2C_2C_3b^3 int F. So -delta|K| <= -.9C_2C_3b^3 int F-C_2b^2 int_{Omega\W} f <= -.45C_2b^2 int_W f-C_2b^2 int_{Omega\W} f <= -b^2|K|, and b^2 >= (4-D^2)/2 by D^2 >= 4-2b^2. So delta >= (4-D^2)/2. In both cases a contradiction. []

Consequence: a generalized body with (2-eps_0)R <= D < 2R has a quotient < c_4/2; for D = 2R equality holds only for E(e,v) (Lemma 15). This is what "isolated maxima" means.

**C-2 (improvement; important if eps_0 is ever to be explicit).** The logarithm is not necessary. Remark 2 of Section 6 ("an explicit eps_0 could be extracted") is true, but with (5.7) one needs log(1/(8C_3b)) > 2C_2C_3/(8e-6) >= 3e10 even for C_1 = 1, that is b < exp(-3e10). The following two steps replace (5.7) and allow b <= 6e-9 for the same constants.

*(S) Small slices.* In Section 4 let M >= c_4-1/200. If 0 < f(omega) <= 1/50, then E(omega) <= -1/4. *Proof.* Let psi <= pi/2, S = K_omega+(0,mu), eta = max_S(r-mu). S contains a triangle with the base 2(1-sigma) and the height eta, so f(omega) >= (1-sigma)eta^3/6 and eta <= .495. By Lemma B with a point of the base the mean of r-mu is at most (4/5)eta. So E(omega) <= |m|+|v_e|+|mu|+(4/5)eta-M <= 3/200+.396-c_4+1/200 < -1/4. For psi > pi/2 use Lemma 17 (iii). []

*(5.7').* Let L >= 6C_3, b^2 <= 1/(51.2L^5). For F(y) > 0 and Lb <= zeta <= 2Lb let omega be as in the text; f(omega) >= 10^{-3}F(y)b^3/zeta^3, psi >= zeta/2. If f(omega) <= 1/50, then f|E| >= f/4 >= F(y)/(32000L^3) >= F(y)zeta^2/2500. If f(omega) > 1/50, then f|E| >= .08psi^2/50 >= zeta^2/2500 >= F(y)zeta^2/2500. Hence
 int_{Omega\W} f|E| >= int F(y) int_{Lb}^{2Lb}(zeta^2/2500)(1/2) d zeta dy = (7/15000)L^3b^3 int F(y)dy.
For L = 6C_3 this is >= 2.5C_2C_3b^3 int F (C_3^2 = 25C_2), more than the gain 2C_2C_3b^3 int F of (5.6); for L = 8C_3 it is >= 5.9C_2C_3b^3 int F. []

*Route to an explicit eps_0 (suggestion, only tested numerically in `own_lemma15.py`, not proved):* for d = 4 and all M in Proposition 11
 Phi(M) <= -min{s^2/12+((1-s^2)^{1/2}-tau)/2, 1/200} m(M).
The second number is necessary: for s near kappa^{-1/2} and |(s,tau)| near h the largest value of Phi/m is only about -.0067. The proof of Proposition 11 is a computation in one variable, so an inequality of this kind could be verified in the same way; it would replace the compactness in Step 2 of Lemma 15 by an explicit bound for the volume fraction of the bad slices. (One also needs an explicit bound for d_H(M,N_*).)

**C-3 (to be fixed: Remark 1 of Section 6).** "it gives nothing for d >= 5" is not right: with (S) (constants depending on d) the loss at zeta ~ Lb is of the order L^3b^3 int F in every dimension, because small slices have E <= -c_d and the others f >= f_d; only f(omega) >= c_dF(y)(b/zeta)^{d-1} > 0 is used. *Replacement:* "With the density r^{d-2} and G = {r omega: r^{d-1} <= f(omega)} the same argument works for every d >= 3 for which Lemma 16 (b) holds. For its proof one needs 1-c_d > K_d/2, K_d = 2 int_0^{c_d}(1-r)(c_d-r)r^{d-2}dr / int r^{d-2} (the last integral over the extremal figure); numerically the difference is .362, .279, .226, .190 for d = 3, 4, 5, 6 and positive for all d <= 100 that were tried. For d >= 5 the result is not needed for Delta_d, because Delta_d >= h*_d > c_d/2." (No theorem of the text depends on this remark.)

**C-4 (cosmetic).** "(The proof works for every d >= 3 ...)" in Section 2: for d = 3 eps = .612 is larger than c_3 = .597. Then in the limit M_gamma may contain points (-a,0), and Lemma H must be read with chi_m <= pi. Add this, or write d >= 4 (eps_d < c_d for d >= 4).

**C-5 (cosmetic).** Lemma 16 (b): the zero is .6981 (not .6982); the numbers after it are right.

**C-6 (cosmetic).** Lemma 18: Ball states the theorem for even functions in the applications; add the line "for 1/t = 1/r+1/s we have t(x+y) = (t/r)(rx)+(t/s)(sy) with t/r+t/s = 1, so L(t(x+y)) >= L(rx)^{t/r}L(sy)^{t/s}, and Ball's one-dimensional lemma gives the triangle inequality; no symmetry is used", or cite a source for log-concave functions with f(0) > 0.

*Points that decide the validity:* (1) equality in Step 2 only for N_* and the finiteness of Q in Step 3 (Section 1); (2) the weights Lambda_F = O(b^2) and a contact point with |h_p| > |beta_p| (Section 3); (3) that loss and gain are compared on the same azimuth y with the same F(y), so that no information on the shape of K inside W is necessary.

## 7. What the result adds to the sheet; novelty and credit

(1) The entry c(K), o, diam K stays open for d = 4. Known now: |g-o| < (c_4/2) diam K if (diam K)^2 <= 2.8R^2 (Part 2) and if diam K >= (2-eps_0)R (this part, eps_0 not explicit). So the extremal bodies for the circumradius are strict local maxima of |g-o|/diam K (with Theorem 13' of C-1), and Delta_4 = c_4/2 is a question about bodies in the open window 2.8R^2 < (diam K)^2 < (2-eps_0)^2R^2. The stability statement (Lemma 15: near-extremal bodies for |g-o| < c_4R are close to one planar body, unique up to rotation) is of independent interest for the sheet; it settles for d = 4 what R3 of the errata in [A3] had left as a remark without proof. As long as eps_0 is not explicit, the window is in practice 2.8R^2 < (diam K)^2 < 4R^2.
(2) I know no earlier version of these statements; the search made for Parts 1 and 2 (Eggleston 1969, Dutkevich 1976, arXiv:2305.15646, arXiv:2611.11635) shows nothing on stability or on d >= 3. Credit: K. Ball (convexity of the bodies G), Minkowski-Radon (Lemma B), the project's own Theorem (a) with its rigorous computation (F0)-(F7), on which Lemma 15 and Lemma 16 rest.

**What was not checked:** the facts (F0)-(F7) of [A3] for d = 4 (audited before with independent programs); I used them as quoted.
