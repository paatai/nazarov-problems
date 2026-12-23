Curated by Paata Ivanisvili

# Hostile audit C: the general planar theorem on bodies of buoyancy (any centre of homothety)

Monday 21 December 2026, 17:56 to 18:11 Pacific time. Audited file: `blind_reconstruction_A.md`, md5 `c3ba58c93c4911c38060e651d582b208`, Sections 1 to 5 (Sections 7 and 8 were read, too).

**Theorem.** K convex body in R^2, 0 < delta < |K|, B_delta(K) = lambda K + a with lambda != 0 real and a any vector. Then K is an ellipse, and its centre is the fixed point of x -> lambda x + a.

## Verdict

| Step | Verdict |
|---|---|
| 1.1 metacentre formula, h_B in C^2, h_B + h_B'' = l^3/(12 delta) > 0, every convex body | VALID WITH FIXES (wording, fix 1) |
| 1.2 origin at the fixed point z, z in int K, both signs of lambda | VALID |
| 1.3 area parameter, x' = n, n' = -kx, A[n] = 0 | VALID |
| 1.4 coordinates (m,s), C^1 chord ends, degree one of v_q and v_p, formula (1) | VALID |
| 1.5 formulas (2), (3), dMom/ddelta = r | VALID |
| 1.6 formulas (4), (5) | VALID WITH FIXES (one missing reason, fix 2) |
| Lemma 1 | VALID |
| Lemma 2 (also for r <= 0 and delta > the area of the half cut off through 0) | VALID |
| Lemma 3 (Minkowski's inequality in the plane) | VALID (optional fix 3) |
| Inequality (6) | VALID |
| Proposition I | VALID |
| Proposition II, with the case of equality | VALID |
| Section 5, reduction to delta <= \|K\|/2 | VALID |
| Section 5, lambda > 0 | VALID |
| Section 5, lambda < 0, parts (a) and (b) | VALID |
| Section 8, credits | VALID WITH FIXES (fix 4: a lecture, not a thesis) |
| **Theorem** | **VALID.** It answers Question 2 of Zawalski for n = 2: yes, for every convex body, every delta and every centre |

**No gap was found.** All fixes are fixes of wording. No imported theorem is used in Sections 1 to 5. Blaschke-Santalo is not used and not needed.

## 1. Line by line

**1.1.** Re-derived. The line {<y,e> = t} meets int K, since 0 < delta < |K|. So its two ends depend continuously on phi, also if they are corners or lie on segments. For small eps the caps for phi and phi+eps overlap and do not cover K. If the two lines did not cross in int K, one cap would contain the other; equal areas would then force equal chords, which is impossible for lines that are not parallel.
Let c_eps be the crossing point, a and b its distances to the ends of the chord. The points c_eps + s e'(phi+sigma), 0 < sigma < eps, s > 0, are added; the points c_eps - s e'(phi+sigma) are removed. The lengths of these rays are a + o(1), b + o(1), uniformly in sigma. So a - b -> 0, a + b = l, and
G(phi+eps) - G(phi) = c_eps * 0 + eps e'(phi)(a^3 + b^3)/3 + o(eps) = eps (l^3/12) e'(phi) + o(eps).
So G is C^1. The centroid g(phi) maximizes <.,e(phi)> among all sets of area delta, so h_B = <g,e>, h_B' = <g,e'>, h_B'' = l^3/(12 delta) - h_B. Correct. (This is the third theorem of Dupin in the plane; formula (eq:29) in Zawalski's source gives the same constant 12 delta.)

**1.2.** B_delta(K) is a compact subset of the open set int K, so lambda^2 |K| < |K|. The contraction f maps K into B_delta(K), so its fixed point is in B_delta(K), hence in int K. B_delta(K - z) = B_delta(K) - z = lambda (K - z). For lambda < 0, h_B(phi) = |lambda| h(phi+pi). So h is C^2 and h + h'' > 0 in both cases. Correct. No condition on z is used later except z in int K.

**1.3.** [x,dx] = h R dphi. x' = R e'/(hR) = e'/h. n' = -(e + e' h'/h)/(h^2 R) = -k x with k = 1/(h^3 R). k dv = h^{-2} dphi. All correct. A[n] is the integral of x' over a closed curve, so it is 0 for every origin.

**1.4.** [y,n_0] = m and [x_0,y] = s, dy = dm ds. The function v -> [x(v),n(v_0)] has the derivative [n(v),n(v_0)], which is 0 only at x_0 and at the opposite support point; a line through int K contains neither. So the implicit function theorem gives q, p in C^1. m < 1 on the line, so q != x_0 for every v_0; hence v_q - v_0 is a continuous function with values in (0,Pi) and the period Pi. This is the degree-one statement. It does not use m >= 0. So (1) holds for every level m(v_0) for which the line meets int K, also if 0 is not in the cap, and also if the level is negative. Correct.

**1.5.** d delta = -w dr, dMom = -r w dr. (3) holds for every real rho. Correct.

**1.6.** (4): t' = <midpoint,e'> by 1.1, r = t/h; differentiation gives r' = k (s_p+s_q)/2. This agrees with (4) and shows r in C^1 (the file does not give this reason, fix 2). (5): from 1.1, dG/dv = (l^3/12) e'/(hR), l = w/h, e' = h n, so dG/dv = (k w^3/12) n. The n-component of (Mom x + S n)' is Mom + S'. S = [x,G] is C^1 and periodic. Correct, for every delta and every sign of r.
A second derivation of (5), without S: int Mom h R dphi = delta int h_B (h + h'') dphi = delta int h (h_B + h_B'') dphi = (1/12) int h l^3 dphi, and l = w/h gives (5). So (5) is the symmetry of the mixed area together with the metacentre formula.

**Lemma 1.** [q,q'] = m^2 + m s_q' + k s_q^2. The mean of s_q' is 0. Result (1 - m^2) Pi/Pi° = (1-m^2)/kappa. Correct. It needs 0 <= m < 1 only to know that the line meets int K for every v_0; this holds because 0 is in int K.

**Lemma 2.** [q,q'] = r^2 + r s_q' - r' s_q + k s_q^2. Partial integration, half-sum and (4) give the integrand r^2 - k s_q s_p, and -s_q s_p = w^2/4 - (r'/k)^2. Correct. The signs of s_p, s_q and r play no role.

**Lemma 3.** Re-derived in two ways. (i) With u = f h: int f'^2/k dv = int h^2 (df/dphi)^2 dphi, and int (u^2 - u_phi^2) dphi = int f^2 h R dphi - int h^2 f_phi^2 dphi. So the lemma is V(u,h)^2 >= V(u,u) V(h,h), Minkowski's inequality in the plane, with V(h,h) = |K|. There is no hidden normalisation: both sides scale in the same way, and the origin is free as long as h > 0. (ii) The proof in the file: f(v) - f(v^) is odd under v -> v^ (since v^^ = v), so it has a zero; (eta'/k)' = -eta; the identity f'^2/k - (f-c)^2 = eta^2 g'^2/k + (eta eta' g^2/k)' is correct; the boundary terms are O(dist), because eta' != 0 at both zeros of eta. f in C^1 is enough. r is C^1 by 1.6.

**(6).** 1 = A[r^2] + A[k w^2]/4 - A[r'^2/k] <= A[r]^2 + A[k w^2]/4. Hoelder with the exponents 3/2 and 3 for (k w^3)^{2/3} k^{1/3}, then (5). The constant c is correct, and the disc gives equality: c M_*^{2/3} = sin^2 th, M_*' = cos th.

**Proposition I.** M' = A[r], and r is strictly decreasing in delta for every v_0, so M is strictly concave. M(0+) = 0. M(|K|-) = [int_K y dy, A[n]] = 0 for every origin. If M(delta) < y_*, then M'(delta) != 0 by (6). For M'(delta) > 0 one integrates (P(M))' >= 1 from 0 to delta; for M'(delta) < 0 one integrates (P(M))' <= -1 from delta to |K|. In both cases M stays below y_* on the interval that is used. So P(M(delta)) >= min(delta,|K|-delta) >= d, and P(M_*(d)) = d because d <= |E|/2. The case M(delta) >= y_* is trivial, since M_* <= y_*. Correct. The number d takes care of |E| < |K|, which does occur for origins far from the Santalo point (in the tests |K|/|E| reached 2.8).

**Proposition II.** If delta < |E|/2, then d = delta. If delta >= |E|/2, then r_* = 0 and delta r_* = d r_* = 0. So (3) with rho = r_* gives the bound with d in both cases. The chords at the constant levels m in [r_*,1) are nonnegative levels, so Lemma 1 applies. A°[s_q] - A°[s_p] <= A°[s_q^2]^{1/2} + A°[s_p^2]^{1/2} holds without any assumption on the signs of s_q and s_p.
Equality: the weight m - r_* is positive on (r_*,1) and W is continuous, so W = W_* there. Equality in Cauchy-Schwarz makes s_q and s_p constant in v_0 for each m; so s_q = -s_p = ((1-m^2)/kappa)^{1/2} for **every** v_0 (by continuity) and every m in (r_*,1). So near **every** boundary point x_0 the curve is m^2 + kappa s^2 = 1 in the coordinates of x_0. This gives k_0 = kappa, since k is a local affine quantity (x'' = -k x). Then x'' = -kappa x on the whole circle, and K is an ellipse with centre 0. Correct. (For delta > |E|/2 equality is in fact impossible; the statement "only if" is still true.)

**Section 5.** The caps C_delta(phi) and C_{|K|-delta}(phi+pi) are complementary, so B_{|K|-delta}(K) = -(delta/(|K|-delta)) B_delta(K) + const. The hypothesis is kept, with another lambda' != 0. After the reduction the origin is chosen anew by 1.2. For delta <= |K|/2 the numbers d of Proposition I for delta, of Proposition I for |K|-delta and of Proposition II for delta are the same. This is the point where the reduction is needed; it is used correctly.
* lambda > 0: M_*(d) <= A[Mom] = delta lambda = A°[Mom] <= M_*(d).
* lambda < 0, (a): Hoelder with J = int h^{-2}, I = int h(phi+pi) h(phi)^{-3}: J <= I^{2/3} J^{1/3}, so I >= J. Correct. So delta|lambda| <= A°[Mom(.,delta)] <= M_*(d).
* lambda < 0, (b): <y,e(phi)> = -<y,e(phi+pi)>, and h_B(phi+pi) = |lambda| h(phi). So Mom(phi,|K|-delta) = [int_K y dy,n] + delta|lambda|, and the mean over the cone measure is exactly delta|lambda|. Proposition I for |K|-delta gives delta|lambda| >= M_*(d). Correct. The first moment of K about z need not vanish, and it is not assumed to vanish.
* The centre: K = 2z - K gives the same for B_delta(K); the centre of symmetry of lambda K + a is lambda z + a; so lambda z + a = z. The fixed point is unique, since |lambda| < 1.

## 2. Attempts to break the theorem
* *Hidden use of the centroid.* I looked for a place where int_K y dy = 0 is needed. There is none. The first moment enters only as [int_K y dy, n], and its mean over the cone measure is 0.
* *Origin near the boundary of K.* The theorem needs only 0 in int K. The propositions were tested with origins up to 97 per cent of the way from the centroid to the boundary.
* *delta near 0, |K|/2, |K|.* delta -> 0: (I) and (II) become A[k^{1/3}] <= A[k]^{1/3} <= A°[k^{1/3}]; correct. delta -> |K|: the reduction in Section 5. delta = |K|/2: d is the same for both propositions; for bodies with |E| < |K| one has d = |E|/2, and both propositions still hold.
* *Bifurcation at the disc.* The linearization of h_B at the disc has the multipliers P_n(th) with P_2 = 1, P_3 = cos th, and P_n = C^{(2)}_{n-2}(cos th)/C^{(2)}_{n-2}(1) (checked by hand for n = 2, 3 and numerically for n <= 11, from P_n = 3 int_{-th}^{th} (cos u - cos th) cos(nu) du/(2 sin^3 th)). |P_n| < 1 for n >= 3 and 0 < th < pi. So neither lambda > 0 (P_n = 1) nor lambda < 0 (P_n = (-1)^n) gives a bifurcation. This agrees with the theorem and explains why the asymmetric examples for bodies of flotation have no analogue here.
* *Polygons, segments, corners.* Excluded by 1.1 alone.

## 3. Numerical tests (evidence only), folder `code_audit_C/`
* `test_props.py` (own code; exact cap moments by Green's formula; random trigonometric support functions of degree 8 with h + h'' > 0; half of the origins at the centroid, the others at random interior points). For each body 7 values of delta: 4 random, one in (10^-4,10^-1)|K|, one within (10^-4,10^-1)|K| of |K|, and |K|/2.
  `test_props.py 7 200`: 200 bodies, 1400 cases. **No violation** of Lemma 3, (6), (I), (II). The smallest relative gaps in (I) and (II) are 2.2 10^-6 and 4.5 10^-6 (bodies near ellipses). Lemma 1, Lemma 2 and (5) hold as identities: the error is at most 10^-5 for 190 bodies (down to 10^-16), and at most 6 10^-5 for the other 10, whose curvature radius is small at some point (min R/max R <= 0.2). With 720 instead of 180 points the errors of the five worst bodies fall (Lemma 2: 6 10^-8, (5): 7 10^-7, Lemma 1: 7 10^-6). A run with other random numbers (220 bodies, 1540 cases, |K|/|E| up to at least 2.8) also gave no violation; there the identities hold up to 10^-3 in the worst case.
* `adversary.py`: Nelder-Mead minimization of (relative gap)/(non-ellipticity)^2 for (I) and for (II) over the shape, the origin and delta, 12 random starts. Every minimum was positive. The smallest values (about 0.003 and 0.009) belong to delta/|K| near 0.003 and 0.01, where the gaps are small for every body (order delta^{2/3}).
* `solve_homothety.py 5 60`: Levenberg-Marquardt iteration for B_delta(K) = lambda K + a (best a; 20 starts for each sign of lambda; delta/|K| random in (0.03,0.97)) from random non-symmetric bodies with non-ellipticity 0.017 to 0.083. The time limit stopped the run after 40 starts. **All 40 converged to an ellipse:** at the end the non-ellipticity is at most 2 10^-5, and it is 2 to 4 times the residual. The residual stops at 10^-6 to 10^-9, the truncation error of the Fourier series of the ellipse (degree 6). No other solution was seen.

## 4. Fixes (exact replacement texts for `blind_reconstruction_A.md`)

**Fix 1 (1.1, "for small eps", uniformity).**
OLD: `The chords for phi and phi+eps cut off the same area, so they cross inside K. The two wedges between them have the areas eps a^2/2 + o(eps) and eps b^2/2 + o(eps), a + b = l + o(1), so the crossing point tends to the midpoint of the chord.`
NEW: `For small eps != 0 the chords for phi and phi+eps cut off the same area, so they cross at a point c_eps of int K. Let a and b be the distances of c_eps to the ends of the chord for phi, a + b = l. The lines through c_eps with normals between phi and phi+eps are close to this chord, so the distances of c_eps to their ends are a + o(1) and b + o(1), uniformly. So the two wedges have the areas eps (a^2/2 + o(1)) and eps (b^2/2 + o(1)). These are equal, so the crossing point tends to the midpoint of the chord.`

**Fix 2 (1.6, why r and S are C^1).**
OLD: `The area of the cap is constant, so r is C^1 and int_{s_p}^{s_q} (k_0 s - r') ds = 0, that is`
NEW: `By 1.1 neighbouring chords cross near the midpoint of the chord, so t is C^1 with t' = <midpoint,e'>; so r = t/h is C^1. By 1.1 int_C y dy is C^1, too, and so are Mom and S below. The area of the cap is constant, so int_{s_p}^{s_q} (k_0 s - r') ds = 0, that is`

**Fix 3 (Lemma 3, optional).**
OLD: `because f - c = O(dist) and eta ~ dist.`
NEW: `because f - c = O(dist) and eta ~ dist; 1/k is bounded.`

**Fix 4 (Section 8, wrong type of source).**
OLD: `* Near the disc: thesis of V. Shaw (2026), DOI 10.14288/1.0452427. By its abstract:`
NEW: `* Near the disc: recorded lecture of V. Shaw (Banff International Research Station, 30 April 2026), DOI 10.14288/1.0452427. By its abstract:`

## 5. Novelty and credits
**Question 2, in the words of the source** (arXiv:2507.11850, file paper.tex, read by me): "Let $K\subset\mathbb R^n$ be a convex body, and let $\delta\in(0,\Vol_n(K))$ be such that the body of buoyancy $B_\delta(K)$ and $K$ are homothetic. Is $K$ an ellipsoid?" Homothetic means there: "two sets are homothetic if there exists a point and a dilation with center at this point that maps one set to the other". So the centre is arbitrary, and the Theorem answers the question completely for n = 2. (A translation cannot occur, since |lambda| < 1.)
After the questions Zawalski writes: "we learned from personal communication with V. Shaw that, unlike [Question 1], the answer to [Question 2] is positive for any $K$ in this regime", that is, for K close to the ball.

**Searches** (21 December 2026): arXiv ("body of buoyancy", "bodies of buoyancy": only 2507.11850; "homothety conjecture": 2610.10229, 2507.11850, 0911.0642), OpenAlex ("body of buoyancy" with homothety: 7 works, none with a global planar theorem), web (body of buoyancy and homothety; surface or curve of buoyancy; locus of the centroids of segments of constant area; metronoids and Ulam floating bodies; follow-ups to Question 2), the source of arXiv:1803.08224 (no result on homothety).
Found:
* V. Shaw: lecture of 30 April 2026, and Theorem 18 in the report of the workshop 26w5574 (text read through a web search): for every compact interval I in (0,|K|/2) there is eps > 0 such that B_delta(K) = lambda K, delta in I, lambda > 0 and (1-eps)B in K in (1+eps)B imply that K is an ellipse. No symmetry. The centre of the homothety is the origin; it need not be the centroid. So this is a local theorem for an arbitrary centre. The same local form is announced for a seminar on 5 November 2026. The workshop report names only the extension to higher dimensions as a next step.
* delta = |K|/2: Petty 1955 (announced), Balestro, Martini and Shonoda 2019, Theorem 6.2. (Alfonseca, Nazarov, Ryabogin and Yaskin, arXiv:2101.08384, Section 1, cite Theorem 5.6 of Petty's paper of 1955 for this case. I have not seen Petty's paper.)
* J. Rodriguez Marcondes and A. Stancu (manuscript, 2026), Proposition 2.1: K_delta homothetic to B_delta(K) for a small delta, K smooth. This is Question 3 for small delta, not Question 2.
* This project: the theorem for homotheties centred at the centroid (sheet N123), by another proof.

**Verdict: NEW AS FAR AS I CAN TELL**, for every delta != |K|/2, with or without symmetry. For delta = |K|/2 the statement is known: then B_delta(K) is centrally symmetric, so K is centrally symmetric.

**Credits that must be given:** Zawalski (the question); Petty, and Balestro, Martini and Shonoda (delta = |K|/2); Shaw (near the disc, any centre; the only earlier result for other delta); Dupin (metacentre formula); Minkowski's inequality in the plane (Lemma 3). The present sheet names all of them except the last one; the new text names it.

**Status.** This file is the hostile audit of the general theorem. By the rules of the project the theorem also needs an independent blind reconstruction before the sheet may say "verified". I have seen the statement files C and D for such reconstructions, but no reconstruction of the general theorem.

## 6. Texts
* `code_audit_C/n123_text_C.tex` (md5 b988ada7359bb0f1d74f96322df4c61e): four OLD/NEW blocks for the sheet N123 (18 new lines). Checked against the version of the sheet of 18:01 (md5 5d1478edc9915a03cd77c8a25c62e329): each OLD text occurs exactly once, and the sheet with the NEW texts compiles without warnings on references.
* `code_audit_C/paper_item_C.tex` (md5 be579711c8e1d9e1a29bbf7768e0adfd): one OLD/NEW block for Section 9 of `paper/flotation-homothety-symmetric/main.tex` (md5 55de7aaa7304175e9055eaabc38eaf39). The OLD text occurs exactly once; the paper with the NEW text compiles.
* The phrase on the sheet "A second proof, by two sharp inequalities ... and the planar Blaschke-Santalo inequality" is out of date: the present proof does not use that inequality. Block 4 removes it.
* Optional remark for the sheet: for n >= 3 its sentence "Still open" speaks only of origin-symmetric bodies. Question 2 for n >= 3 is open for bodies without a centre of symmetry, too (apart from the bodies with enough reflections treated there). I did not change this.
* Other places that may be updated later: the abstract, Theorem 1.2 (`thm:buoyplane`) and its corollary in the paper stay correct, but they are now special cases for bodies of buoyancy in the plane.
