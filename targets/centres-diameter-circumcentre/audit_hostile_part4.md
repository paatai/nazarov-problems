Curated by Paata Ivanisvili

# N121 – hostile audit of Part 4 (d = 4, contact sets with o in the hull of at most three contact points: Theorem 19; Lemma 27; Lemma 28)

Started 30 December 2026, 11:42 PST. Status: COMPLETE (30 December 2026, 11:58 PST). Programs: `n121_part4_audit_code/`.

Text audited: `n121_part4_audit_version/constructor_A_part4.md` (md5 d01980fad22d52100f82b507ffebc2ab, checked: agrees), with `code/` and `certificates/`.

## 0. Verdicts (one per statement)

| statement | verdict |
|---|---|
| Lemma 20 (reduction to the half ball) | **VALID** |
| Lemma 21 (certificates) | **VALID** |
| Lemma 22 (plane estimates) | **VALID** |
| Lemma 23 (chord below the centre) | **VALID** |
| Lemma 24 (tilted direction, 19 certificates) | **VALID** (verified exactly) |
| Lemma 25 (thin triangles) | **VALID** |
| Proposition 26 (285 cells, 31032 certificates) | **VALID** (all verified exactly with an own program) |
| Theorem 19 | **VALID** |
| Lemma 27 (grouping) | **VALID** |
| Lemma 28 (five -> four contact points) | **VALID** |

## 1. Reduction to a moment problem on the half ball (derived again)

- **Two contact points.** Then diam K = 2R and |g| < c_4R (Theorem (a) of the sheet), so |g| < (c_4/2)diam K. One contact point is impossible (|p| = 1, o = 0). If o is on a side of the contact triangle, the two end points are antipodal: this is the first case. So 0 is in the relative interior of the triangle: it is acute, A < pi/2.
- **(2.1).** The side p_2p_3 is the chord of the arc of length 2A opposite to p_1: angle A at p_1. The arcs p_3p_1 and p_1p_2 have the lengths pi-A+eta and pi-A-eta: A_2 = (pi-A+eta)/2, A_3 = (pi-A-eta)/2. Reflection gives eta >= 0; A_2 <= A is eta <= 3A-pi. |p_2-p_3| = 2 sin A <= diam K, so (2.2) is enough. Only this one side is used. Right.
- **Lemma 20 (a).** V(Q;.) is a supremum of linear functions, so convex and homogeneous; x_3 >= 0 on S gives the monotonicity in nu_3; Q' in conv Q: every admissible S for Q is admissible for Q', so V(Q) <= V(Q'). The direction of this inequality is right (a SMALLER triangle gives a LARGER V). **(b)** Weights: in E + polar coordinates of the plane E^perp the volume element is r dr domega dy, so the density is x_3 >= 0; K_omega is compact and convex, contains the p_j (r = 0) and lies in the half ball; <omega,v> <= |v-v_E| and r >= 0. If K_omega has no interior points, both sides are 0. No rearrangement is used: the inequality holds for every omega separately, then one integrates over omega with the nonnegative weight int r. Right.
- **Lemma 21.** div(x_3 psi (x-q)) = x_3(3psi+<grad psi,x-q>)+psi x_3 = x_3(4psi+<grad psi,x-q>), since q has the third component 0. Flux: x_3 psi >= 0 and <x-q,normal> >= 0. The set S may touch x_3 = 0: the field vanishes there. Right.

## 2. Computer part: certificates and covering

- **What is stored.** `certificates/` contains the 285 cells with their triangles Q, not the Gram matrices. They are produced by `store3.cpp` (floating point) and must be verified after each run. I compiled and ran it on another machine (7 cores, 4 minutes): 285 cells, 31032 certificates, the same numbers as in the text; `verify3.py` and `cover_check.py` accept them.
- **Own verification** (`own_verify_p4.py`; nothing imported from verify3.py). ALL 31032 certificates of my run, in exact arithmetic: (1) every one of the 496512 Gram matrices is positive definite (all leading minors > 0, elimination over Z); (2) the remainder of Lemma 21 is computed exactly and its l1-norm is added, B(d) = rational upper bound of V(Q;d), also for directions d that are not unit vectors; (3) the 3x3 systems of (i) are solved exactly and |w|^2 < T^2 is an inequality between rationals (T = lower ball bound of .68964 sin(a_0 pi/24576)); (4) (ii) is checked against Lemma 23 for ALL shapes of the cell (ball arithmetic in the angle of the normal), not only at the centre. **Result: 285 of 285 cells verified, 47448 cones settled by (i), 4505 by Lemma 23, max |w|/T = .99999993.** Lemma 24: 19 directions verified in the same way, .9999014.
- **Does verify3.py prove the certificates?** Yes, under the usual assumptions on floating point: the shift 2(n+2)u tr A is twice Rump's bound (n <= 20), the error constant 4e4 u is much larger than the number of products per coefficient (at most 120), signs and directions of all inequalities are right, a failed factorization stops the program, a cell with the mark F is not counted. My exact check removes these assumptions.
- **Tests of my verifier.** It rejects: one Gram entry +1e-3, one negative diagonal entry, one missing certificate, a smaller a_0, a wrong cell. The identity was evaluated directly from the Gram matrices at 96 exact rational points (div with dual numbers): deviation <= 1.6e-7, inside the bound. For 12 cells and 168 directions the means over random convex sets S are smaller than B(d) (largest quotient .983).
- **Inclusion of Q.** Each side condition of a fixed point q is F(A,eta) = combination of sin, cos of (A+eta)/2 and (A-eta)/2, so F_AA = -F/4 and F_eta eta = -F/4. On an interval shorter than 2pi such a function is >= 0 if it is >= 0 at the end points. So the four corners of a cell are enough: verified for all cells (the constructor uses a subdivision with derivative bounds).
- **Covering.** Domain: pi/3 <= A <= pi/2, 0 <= eta <= 3A-pi, A+eta <= pi-.04 (A_3 >= .02). *Symmetries:* numbering with A at p_1, reflection eta -> -eta. *Obtuse triangles* do not contain o; *right* triangles have two antipodal contact points (first case); both are correctly absent, the limit A = pi/2 is in the closed cells. *Boundary:* the domain is the closure of its interior, and every open rectangle of the common grid that meets it lies in a closed cell: own check, 0 rectangles missing. The regular triangle (A = 8192 units, eta = 0) is in the first cell. Cells that stick out of the domain do no harm. The two cases A_3 < .02 (Section 5) and A_3 >= .02 (Section 6) fit together.
- **Cones.** The four starting cones cover nu_3 >= 0; V(alpha a+beta b+gamma c) <= alpha B(a)+beta B(b)+gamma B(c) = <w,nu>. In (ii) the normal of p_1p_3 turns by at most 250/4 units = .00799; after the rotation |y|/x <= .0981, nu_3/x <= 1.7013 < tan 62 = 1.8807; the bound c_4 sin A_2 <= c_4 sin A uses A_2 <= A. Right.

## 3. Hand part: Lemmas 22, 23, 25 and the thin triangles (A_3 < 0.02)

All 64 numerical inequalities of Sections 3-5 were recomputed in ball arithmetic (`own_hand_p4.py`): true (two of them, .075/cos 60 = .15 and .702e-4, are equalities).
- **Lemma 22.** S'' is longer than S at the height r by <= 2(1-r)sigma in (a) (both ends), <= (1-r)sigma in (b) (one end, because (-1,0) is in S). c_4|nu|-<nu,x> <= nu_2(z_t-r) uses |a| <= 1. Lower bound of m: one may assume [S,nu]_0 >= c_4|nu|; then nu_2 r_0 >= c_4|nu|-.61|nu_1|, max r >= (5/4)r_0 >= h_t > 0. C, C' increase, because z_t increases and h_t decreases for t <= .2. Right.
- **Lemma 23.** Sign of mu: mu = <m,omega> = -|m|<n,omega>. Range 1 (psi <= .2): angle(n,omega) <= 73.5 degrees, so mu < 0 and theta >= |m|(cos chi cos psi-sin psi) > 0; the balance 1.3974|m|^2 < .0283|m| at |m| = .02 is .02795 < .0283: right, with little room. Range 2: chi+psi <= 90 degrees, mu <= 0, the term -nu_2 theta G is dropped (G > 0). Range 3: both signs of mu, (4.3) for mu >= 0: (1-mu)(1+mu+(1-mu)r') <= 1+r'. Ranges 4, 5: trivial bounds. The five ranges cover 0 <= psi <= 180 degrees, all chi <= 62 degrees and 0 < |m| <= sin .02. v need not be the direction of g. Right.
- **Geometry of Section 5.** p_1 = u(2xi_2), p_2 = u(-2xi_1) in the coordinates (e,f), p_3 = -e; te is on the segment p_1p_2; 1-t = 2 sin xi_1 sin xi_2/cos(xi_2-xi_1). xi_1 > 0, because A < pi/2. Right.
- **Lemma 24.** The plane is span(e,z), z orthogonal to e and v_1; then nu = (0,|v_e|,|v'|) up to the reflection of e. Certificates: see Section 2.
- **Lemma 25.** (5.1) right: C'(s) <= .178+2(s-.075) was verified on 400 intervals. psi >= |chi-chi_0| is the triangle inequality on the sphere of the omega. (5.2) right also for psi > 60 degrees, because E_0-.34 sin^2 >= -.17 > -.29 for |chi-chi_0| <= pi/4. (5.3): the integral is (4/3-(4/45)w^2+...)E_0w. (5.4): line through 1.1xi_2 f and the point (chi_1,rho_1); on the other side 1.1xi_1(-f). rho_1 is the maximum over |chi-chi_0| <= w for the fixed azimuth, so it bounds the positive part; zeta = s+-delta >= 0 because s >= w >= |delta|. (5.5): scaling right; the monotonicity of I in a, X, d, eps is right (x+d >= 0). (5.6): own computation with 25600 boxes, smallest quotient 1.279 (r down to 0: there only the first term is used).
- **Is every case covered?** |v_e| >= .075|v'| (includes v = +-e): Lemma 24, since -e and te with t >= 1-2.001e-4 are in K. |v_e| < .075|v'|: chi_0 in [60.8,119.2]: Lemma 25; chi_0 < 60.8: Lemma 23 for p_2,p_3; chi_0 > 119.2: Lemma 23 for p_1,p_3 (xi_2 <= .02, bound c_4cos xi_2 <= c_4cos xi_1). For the last two |v_{e'}|/length <= .0955 and cos(angle) >= .4848 > cos 62 = .4695. Complete.

## 4. Equality and degenerate cases

- **Strictness.** (i) |w| < T_Z < c_4 sin A (.68964 < c_4), Lemma 23: E(omega) < 0 for every omega, Lemma 24: |w| <= .9999014 T, Lemma 25: the integral is negative, because otherwise f = 0 almost everywhere. Two contact points: Theorem (a) is strict. So "<" in Theorem 19 is right in all cases; g = 0 is trivial.
- **Degenerate triangles.** One contact point: impossible. o on a side: two antipodal contact points. A -> pi/2 with A_3 >= .02: closed cells up to A = pi/2. A_3 -> 0 (p_1 -> p_2): Section 5 is uniform in 0 < A_3 < .02; xi_1 -> 0 with xi_2 fixed is included (r = xi_1/xi_2 -> 0 in (5.6)). xi_1 = 0 is excluded by A < pi/2. v = +-e, v_E = 0, and nu on a common edge of two cones are included (closed cones).
- **K_omega without interior points**, flat or thin bodies: both sides of Lemma 20 (b) are 0 for such omega; since |K| > 0, some omega contributes.
- **Further contact points** do no harm: only three of them are used.
- **Sharpness.** The constant is optimal in the class because of the bodies E5 (two antipodal contact points). For three contact points with 0 in the open triangle the quotient can come close to c_4/2 only for A -> pi/2.
- *Numerical attack* (`attack19.py`): S = hull of the three points and a cap of the sphere, shapes A = 60,...,89.4 degrees, three values of eta, optimized cap: the largest value of |mean|/(c_4 sin A) is .990 (regular triangle; .9955 is the value of the text for the best body), smallest near A = 75 (.918), then increasing (.978 at 89.4 degrees; the limit for A -> 90 is 1). No counterexample.

## 5. Lemmas 27, 28 (derived again)

- **Lemma 27.** For p in group i, q in group j (i != j) with the weights lambda/Lambda_i, lambda/Lambda_j: mean|p-q|^2 = |r_i-r_j|^2+(1-|r_i|^2)+(1-|r_j|^2) = 2-2<r_i,r_j>; so D^2 >= 2-2<r_i,r_j> for every pair. sum Lambda_i r_i = 0 makes r_1, r_2, r_3 linearly dependent, so they lie in a plane E through 0 and Lemma 20 (b) applies with the unit vector nu = (v_E,|v-v_E|). Right. (Needed: three nonempty groups, that is, at least three contact points; o = 0, R = 1.)
- **Lemma 28.** *Face.* H = conv(contact points) is compact, 0 in H, so a exists and a <= 1. If aff F contained the direction v, then -(a+eps)v would be in F for small eps, because -av is in the relative interior of F. So dim F <= 3 (a 4-dimensional affine hull contains every direction). Extreme points of F are extreme points of H, that is contact points; Caratheodory in F: at most four affinely independent points. Right. *Map.* |Phi(x)|^2 = [(1-s^2)(1+a)+(s+a)^2]/(1+a)^2 for |x| = 1, and (1+a)(1-s^2)+(s+a)^2 = (1+a)^2-a(1-s)^2: checked by expansion. So Phi(sphere) and, Phi being affine, Phi(ball) are in the ball. Phi(-av) = 0, hence 0 = sum mu_jp_j'. g' = ((|g|+a)/(1+a))v, so |g| = (1+a)|g'|-a <= |g'|, because |g'| <= 1. |x-y|^2 = (1+a)|x_h'-y_h'|^2+(1+a)^2(x_v'-y_v')^2 >= (1+a)|x'-y'|^2. Right. a = 0 is allowed (then Phi is the identity and 0 is in the hull of at most four contact points).

## 6. Table: step – what was checked – result

| step | what I checked | result |
|---|---|---|
| Section 2, L20, L21 | numbering, weights, monotonicity, divergence | right |
| L22, L23 | derivation, five ranges, 34 numbers | right |
| L24 | plane, interpolation, 19 certificates exactly | verified |
| L25 | (5.1)-(5.6), own computation of (5.6) | right |
| cases for A_3 < .02 | |v_e|, chi_0, angles .1 and 62 degrees | complete |
| P26 | 31032 certificates, cones, inclusion, covering: own exact program | verified |
| verify3.py, cover_check.py | logic, signs, rounding, run again | right |
| L27, L28 | derivation | right |
| attack on T19 | hulls of three points and caps | no counterexample |

## 7. Issues, with complete fixes

No fatal issue and no gap.

- **P4-1 (to be fixed: documentation).** `certificates/` does not contain the matrices, so Proposition 26 depends on a new run of the generator. *Text:* "The Gram matrices are not stored (about 270 MB). They are generated from `cells_part4.txt` by `store3.cpp`, and every generated matrix is verified; the proof is the verified run. The numbers of the matrices can differ from machine to machine, the verification does not depend on this." Add the exact verification of this audit as a second proof of Proposition 26 (`n121_part4_audit_code/own_verify_p4.py`), or store one stream.
- **P4-2 (cosmetic).** Section 6, item 1: say that Rump's criterion is applied to the factorization of the library (LAPACK) under the standard error analysis; or replace items 1 and 2 by exact integer arithmetic (1 minute on 7 cores).
- **P4-3 (cosmetic).** Lemma 25: "f(f) >= ..." uses f for the function and for the unit vector. Write f(omega_f), omega_f = f.
- **P4-4 (cosmetic).** Conclusion of Section 5, chi_0 > 119.2: for xi_2 = .02 the cosine is >= .48489, slightly less than the printed .4849; write ".4848 > cos 62 degrees".
- **P4-5 (cosmetic).** Section 2, first paragraph: add "One contact point is impossible; if o is on a side of the triangle, its end points are antipodal. So o is in the interior and the triangle is acute."
- **P4-6 (cosmetic).** The inclusion of Q can be checked at the four corners only: F_AA = F_eta eta = -F/4 (Section 2 above). This shortens `cover_check.py` to three lines.
- **P4-7 (cosmetic).** Lemma 28: add "a <= 1; if a = 0, then Phi is the identity".

*Points that decide the validity:* the exact verification of Proposition 26; Lemma 23 in the range psi <= .2 (.02795 < .0283); (5.6).

## 8. What the result adds to the sheet; novelty and credit

(1) The entry c(K), o, diam K stays open for d = 4. New: |g-o| < (c_4/2) diam K whenever o is in the hull of at most three contact points; this contains the regular contact triangle (D^2 = 3R^2), up to now the most dangerous case. Together with Parts 2 and 3, Delta_4 > c_4/2 is possible only for a body for which four or five contact points are necessary and 2.8R^2 < D^2 < (2-eps_0)^2R^2. Lemmas 27, 28 are correct tools for the remaining case, not a solution of it. The proposed text for the sheet is correct; mention that it is a computer-assisted proof.
(2) I know no earlier version (search in the audit of Parts 1-3). Credit: Theorem (a) and Lemma B of the project, K. Ball, Rump (criterion); sums of squares with the divergence theorem are a standard method.

**What was not checked:** the numerical statements of Section 7 of the text; Theorem (a) of the sheet (used as quoted).
