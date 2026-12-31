Curated by Paata Ivanisvili

# N054, positive measures with atoms: hostile audit 2 (Parts 4, 5, 7, 8, 9) of `n054_C2_audit_version/constructor_C2.md`

Started: 2026-12-30 16:24 PST. Hostile auditor 2 (before: audit 2 of the text on complex measures, Theorems C1, C2 there). Not opened: the other hostile report, the blind reports.

## 0. Verdicts

| part | verdict |
|---|---|
| **Part 4** (functions in annuli, slopes) | **VALID** |
| **Part 5** (a balanced embedding gives an infinite branch; all embeddings) | **VALID** |
| **Part 7** (explicit functions, equations, fixed point) | **VALID** |
| **Part 8** (sharp limit at the atoms, all radii) | **VALID** |
| **Part 9** (Borel map, end of the proof) | **VALID WITH FIX F1** (intervals of the atoms in 9.1; two sentences) |
| Parts 0 to 3, 6 | read for the logic only; they fit to my half; no error found |
| **Theorem C2 (positive measures)** | **my half carries it: VALID WITH FIX F1**, given Parts 0 to 3 and 6 |

No fatal point, no gap. The six points of attack: (1) sharp limit: correct, the mirror intervals replace the symmetry, rate r^(1/8) confirmed by an own computation; (2) absolute summability: correct; (3) fixed point and identifications: correct; (4) arbitrary embeddings: covered; (5) accumulation of holes at an atom: correct; (6) Borel map: correct with F1. **Opinion (Section 5): together with the text on complex measures this settles the atoms in the negative sense for both classes.**

## 1. Table: step - what I checked - result

### 1.0 Logic of the other half (Parts 0-3, 6), read quickly

| place | what I need from it | result |
|---|---|---|
| [Co], Definition 1.2 | (E5) forces Z -> oo as u -> oo; "balanced" is the sharp limit over all r for every atom | quoted correctly |
| (1.1)-(1.5) | recomputed: rho_t^2 = 4L_u r_t^3, L_t = rho_t^2/(4d_t^3); r_t = (...)^1000, so r_t^(1/8) beats 100 factors of the earlier nodes and K_t | correct |
| P_t even about x_u | P_I(2x_u-z) = P^(I')(z), because the root is odd at infinity | correct |
| 2.2, 2.3, 2.5 | contribution of Q_s to b_s is (95/63-1/q_s)/e_s; b_* = 5/3-2/3 up to small terms; in 2.5 b_u = 0 kills the linear term | correct |
| 3.4 (b), (c) | every embedding is phi o Z_0 with phi in UD, phi(oo) = oo; formula (3.1) | the logic fits to Parts 5 and 8 |
| 6.3 | the L^2 bound int |N^I|^2 = 2 int v_0^2 <= C om^3 rho^3 gives |N^I| <= om^(1/2) rho off a set of measure C om^2 rho | as used in 8.2 |

### 1.1 Part 4 (functions in annuli)

| step | what I checked | result |
|---|---|---|
| 4.1 | normal families; a pole at 0 of the limit is impossible for positively oriented images; area formula with the terms -n|a_n|^2 s^(-2n), s -> rho gives |a_n| <= C|A|rho^(n+1); derivatives for |z-h| >= 2rho | correct |
| orientation | a circle in an annulus of D_T: the part of D_T u {oo} outside of it is connected and contains oo = phi^-1(oo); so it is mapped outside, and phi cannot turn an annulus inside out | correct, for every phi in UD |
| annuli of 4.2 | free of points of E_T: siblings and x_u have a distance >= r_t from x_t, children lie in |z-x_t| < e_t/100; for t = o outer radius oo; quotients of the radii >= K_t/2, r_t/(6d_t), 1/16 r_(t_j)/r_(t_(j+1)) | correct |
| (4.1) | decomposition; P^(j+1) = P^(j)+N_(t_(j+1)) | correct |
| 4.3 | three equations with coefficients O(d/r), O(1/K^2), O(r_(t_1)^2/d_t^2); steps between generations O(d_q^2/r_q^2), O(r_q/R_j), O(r_(t_(j+2))^2/r_q^2), all <= eps_q/10 | correct; the limit a_t exists and is not 0 without any assumption on the sum of the y |

### 1.2 Part 5 (a balanced embedding gives a branch)

| step | what I checked | result |
|---|---|---|
| which phi are treated | every embedding of c_T is phi o Z_0 with phi in UD (3.4 (b): f of [Co], Theorem 1.6 (c), is holomorphic across the intervals that are not holes; end points and isolated atoms are removable or poles; f(oo) = oo by (E5)). y_t is complex in general, the proof uses only absolute values | correct; arbitrary embeddings are covered |
| (5.1), terms (i)-(iv) | own atom: c_H/d_t^3 = -A_t L_t y_t; parent: c_H/(-r_q)^3 = +A_q L_t y_q because rho_q^2 = 4L_t r_q^3; W_t enters with 1/K_t^2 only, for every phi | correct |
| **absolute summability** | the errors of the child q are C 2^(-n(q)-C_0) in each of the four sources (slope eps_q, rho_q/r_q, 1/K_q^2, r_(q1)^2/rho_q^2), because abs(y_q) <= C; the only place where a partial sum of the y is multiplied is eps_(t_(j+1)) abs(sum_(i<=j) y) <= C j eps_(t_(j+1)), small because j <= n(t_(j+1)) | correct; no assumption on the sum of the y |
| 5.2, isolated atoms | P_(t_i) even about x_u, so they do not change the linear coefficient | correct |
| 5.2, limits of holes | on abs(zeta) = s_j: all terms of kap/s_j and kap_1/s_j recomputed: (r_(j+1)/r_j^3)^(1/2), K^2 L r_(j+1)/r_j, K^2 L (r_(j+1)/r_j)^(3/2), L^(1/2) r_(j+1)^(1/2)/r_j, L^(1/2) r_(j+1)/r_j^(3/2), s_j/e_u^2 -> 0; cross terms s_j/r_j, s_j/r_j^2 -> 0; phi(x_u) = lim P^(k)(x_u); no charge between {abs(zeta) = s_j} and the preimage of the circle, also no mirror interval | correct |
| 5.3 | equations at x_t: limsup over j of abs(y_t - partial sum) <= C del_t; induction on the rank; at *: abs(y_o-1) <= 2^(-5)+C 2^(-C_0) | correct |

### 1.3 Part 7 (the solution of the equations)

| step | what I checked | result |
|---|---|---|
| 7.1 | v_I is the transform of a semicircle of mass rr_I^2/4; on G_I Re f' >= 1-lam_I/2, Im f = (lam_I/2)(rr^2-..)^(1/2) >= 0; lam_I = 2 as a limit (Hurwitz) | correct |
| **f o g and the identifications** | g is injective and holomorphic on all of X_T, that is, with the identifications on all holes at once; the inner points of the folded pieces are mapped into Hp or -Hp, where f is holomorphic; f never touches the holes themselves. So phi = f o g is in UX, whatever the numbers lam_I are | correct |
| 7.2 | contour with radius K^(1/2) rho_I; contributions of g: C om rho^2; of v_I(g): eta_I rho_I^2/4 (1+O(K^(-1/2))); of the other v_J: C om rho^2 | correct |
| (7.2) | signs: H_s left of x_s gives +y_s, W_s right gives -beta_s, H_(t_i) right gives -y_(t_i); holes outside of D_s: C n(s)^2 L_u <= 2^(-C_0/2) beta_s L_s by (1.3) | correct |
| **7.4** | Y convex and compact (product topology), Phi(Y) in Y: (i) off the branch Phi_t in [beta_t/2,2beta_t]; (ii) Phi_(tau_(n+1)) = eta_(tau_n)+O(K^(-1/2)), the widths w_n absorb the errors; (iii) abs(Phi_o-1) <= 1/32+O(2^(-C_0/2)) <= 1/16; continuity: contour integrals and tails uniform on Y; every equation is used exactly once | correct |

*Numerical test of the signs (my own code; explicit functions of 7.1 with g = identity; exponent 4 instead of 1000 in r_t; up to 90000 digits).* Chains of 1, 2, 3 nodes: the hole H_t acts at its own atom with -1.0000 (in units L_t), at the parent's atom with +1.0000 (in units L_u), W_t at the own atom with +beta_t (factor 1.0). With y = 1 on a chain: B_* = 1.0000, B_t/L_t = -9e-5, -2e-5 at all nodes but the last, -1.0000 at the last one. This is the mechanism of Parts 5 and 7.

### 1.4 Part 8 (the sharp limit)

| step | what I checked | result |
|---|---|---|
| 8.1 | phi''/(2phi') = b_s is E_s = 0; so C_r = 0 for small r | correct |
| (8.1) | algebra of the expansion; the term zeta^2 vanishes because of E_s = 0 | correct |
| middle radii | denominators >= c max; sum L_s y_(t_i)/r_i converges because y <= 4 r_i^(5/4); at most one child is on the branch; error C_s s_j^2 | correct |
| which charges are between the circles | only D_t u D'_t, t = t_j; j large, so t is not on the branch | correct |
| lower bound r_j/2 | (8.1) on abs(zeta) = 3r_j/4 (no hole there), phi(oo) = oo | correct |
| (i) | mass <= C mu_s e_t/r_t, divided by r_t: r_t^8 | correct |
| (8.2) | X'(x) = a zeta_0+O(C_s r_t^3); O(x)-phi(x_s) = a zeta_0+O(sig(I)/r_t)+O(sig(D_t)/d_t)+O(C_s r_t^3); sig(D_t)/d_t <= C beta_t rho_t = C_s r_t^(11/4); inner part n: outer part of phi-O_1 by Cauchy on abs(z-h_I) = d_t/4; abs(v_I) <= rr_I/2; lam_H rho_H <= 4beta_t rho_t, lam_W rho_W <= 2beta_t K_t rho_t; exceptional set by Chebyshev from (6.3) | correct |
| **the cut hole** | for one r the conditions abs(phi(p)-phi(x_s)) > r and X'(x) > r differ only on a set of length <= 4l_t (X' has a derivative in [1,2]); its mass is <= C(mu_s/r_t)(rho_t l_t)^(1/2), worst at an end of the hole; divided by r_t: C_s K_t^(1/2) r_t^(3/4+11/8-2) = C_s K_t^(1/2) r_t^(1/8) | correct, exponent recomputed |
| densities at x and x' | 2.5: equal up to 1+O(r_t^2); contributes r_t^2 nu(I)/r_t | correct |
| I* | C mu_s rho_t om^(1/2)/r_t^2, om <= beta_t^20 | correct |

*Attack (1), my question from the complex case.* There the mass in the hole region was imaginary and f real, so a symmetry about R killed the integral. Here the mass is positive and the pull of one hole alone is of size L_s^(1/2)r_t^(-1/2) -> oo. The replacement is a *second charge*: the mirror interval has the same density at the mirror point, and because phi moves I by only l_t << r_t, the images of I and I' are symmetric about phi(x_s) up to l_t. So the two pulls cancel for every radius, up to the strip of width l_t. This needs that the holes near x_s are deformed very little (y = O(beta_t)); the one child on the branch is deformed strongly, but it is only one. *The argument is correct.*

*Numerical test (my own code, thresholds solved exactly, K = 8, L = 1).* One hole with its mirror interval, maximum over the radii: abs(D) = 3.82 r^(1/8) for H_t (r = 1e-4 ... 1e-12), 2.69 r^(1/8) for W_t (1e-6 ... 1e-16), l_t = 4 r^(11/4) and 16 r^(11/4) = 2K r^(11/4). So the rate r^(1/8) is attained; it is not only a bound. (For still smaller r my grid of radii misses the critical strip; these values say nothing.) One interval alone would give 4e2 at r = 1e-4 and 4e4 at r = 1e-8. With a strong deformation (lam = 1) the maximum is 1.9e3 at 1e-6 and 1.9e4 at 1e-8, it grows like r^(-1/2): infinitely many strongly deformed children would destroy the sharp limit, and the choice beta_t = r_t^(5/4) is needed.

### 1.5 Part 9 (the Borel map) and the end of the proof

| step | what I checked | result |
|---|---|---|
| topology | convergence in measure on K (Polish); a function that is Borel in (T,v), resp. (T,v,w), gives a Borel map into K; the topology is natural, and only its Borel sets matter | correct |
| weak continuity of T -> nu0_T | q_t(T) continuous (2.2), products uniform in T, masses 1, supports in [-3,3] | correct |
| possible intervals and atoms do not depend on T | E_t = [x_t+7e_t/4,x_t+9e_t/4], holes, mirror intervals: yes; only the zeros x_t+q_t(T)e_t move | correct |
| U_T(x) continuous in T | x has a neighbourhood that meets at most one possible interval; densities there are bounded uniformly | correct |
| H_0, tau_T | constant on S_I; C_I is an affine image of a fixed set | correct |
| **J_0, and the ends of the intervals of the atoms** | the text treats only v in S_I, w in S_(I'); the v that belong to atoms have positive measure, too; and for an atom that is a limit of holes weak convergence alone does not give the continuity of nu0_T((x_s,oo)) | true; F1 |
| 9.2 | complete analytic set; c_T in K_T; "comb of a solution" = "has a balanced embedding" ([Co], Theorems 1.4, 1.5) | correct |

## 2. Issues and exact fixes

**F1 (9.1; to be fixed, not fatal).** After "and so are the ends of the intervals of the atoms" add: "[for an atom x_s let y_k -> x_s, y_k > x_s, be points between the discs D_t of the possible children t of s; nu0_T((x_s,oo)) is the limit of nu0_T((y_k,oo)), uniformly in T by (2.3); from the left the same with the mirror images D'_t]". After "For the points x of this set U_T(x) is continuous in T as above." add: "If v or w belongs to the interval of an atom x_s, the same is true with x_s in the place of I or I'; if both belong to the same atom, J_0 = -oo. By the convention in Section 0 tau_T(v) := v on the intervals of the atoms."

**Cosmetic.** (a) 7.3: "the L's increase along a branch" is (1.3), quote it. (b) 8.2: say that C_s may depend on T and on the fixed point eta, but not on j. (c) 9.3 (4) can now refer to the text on complex measures. (d) 9.1, J_0 as a supremum over a countable dense set: at the points p_sig U_T need not be continuous; add the reason: "a segment is not thin at its points, so U_T(p_sig) is the limes superior of U_T along the real line".

No other issue in Parts 4, 5, 7, 8. I found no error in the logic of Parts 0 to 3 and 6 as far as they are used, but I did not audit them.

## 3. The points that decide the validity (own derivation)

1. *Two demands on the size of the deformations that seem to exclude each other.* For the explicit functions all y are >= 0 (sig is a positive measure). The equation at x_t is y_t = sum of the y of the children + terms of both signs of the size L_u/L_t; so without W_t the right side could be negative and there would be no solution. W_t adds the positive amount beta_t, and then y_t is about beta_t at the nodes off the branch. On the other hand the sharp limit at the atom of the parent needs y_t so small that infinitely many holes there do not spoil it. With l = y_t rho_t the mass in the strip is (mu/r)(rho l)^(1/2) and its pull (rho l)^(1/2)/r^2 = y_t^(1/2) rho_t/r_t^2 ~ y_t^(1/2) r_t^(-1/2). So exactly y_t = o(r_t) is needed. beta_t = r_t^(5/4) satisfies this, and beta_t is still much larger than the influence L_u/L_t ~ r_t^(3/2) of all holes outside of D_t, (1.3). The window between r_t and r_t^(3/2) is what makes the positive case possible.
2. *Why W_t does not help an unwanted embedding.* W_t has the half-length rho_t/K_t, so by Lemma 4.1 its coefficient is at most C rho_t^2/K_t^2 for every phi in UD: its effect at x_t is O(L_t/K_t^2), at the parent O(L_u/K_t^2). In Part 7 it is used only for the tiny amount beta_t. So it gives the necessary positive push in one direction of the proof and is invisible in the other one.
3. *Direction "balanced => branch" for all embeddings.* Only three facts on phi are used: injective, holomorphic on D_T, phi(oo) = oo. The last one is (E5); in the complex case it is missing, and two copies are needed; here one copy is enough.

## 4. Attempts to refute

* *T = {o}:* two atoms. x_* asks y_o = 1+O(2^(-5)), x_o asks y_o = O(2^(-C_0)): not balanced, for every embedding.
* *An atom with infinitely many children with y of size 1:* excluded by 5.3 only in the sum; the constructed solution has one such child. Embeddings with oscillating complex y_(t_i) are covered by the limsup.
* *Radii that cut a mirror interval or a hole at its end:* worst case computed, r^(1/8).
* *phi that turns an annulus around a hole inside out:* impossible, because oo is outside of every circle in D_T and phi(oo) = oo.
* *Dependence of N_I or of the possible intervals on T:* none; only q_t(T) and v_I^(+-)(T) depend on T.
* *A Borel condition that also uses the masses of the atoms, H on level sets, J, or countably many limits:* all are Borel functions of the comb.

## 5. Opinion: solutions with atoms

Yes: with both texts the part "solutions with atoms" is settled in the negative sense for both classes of the sheet. For positive measures, the class of the source, no Borel condition on the comb decides whether a comb with atoms is the comb of a solution (this text); for complex measures no Borel condition on the surface and the sign does (the other text). Off the atoms the lists are complete; so the answer has its final form: a comb or a surface with a sign, an embedding, and one equation at every atom, and the words "there is an embedding" cannot be removed. The objection of my last report (positive measures with atoms) is no longer valid. What remains open is narrower: (a) combs and surfaces with finitely many atoms, or with isolated atoms only; both examples need atoms that are limits of other atoms, and for isolated atoms I expect a Borel condition by compactness (sketch in my report on the complex text), but an explicit criterion is known only for combs of finitely many intervals, where the embedding is unique; (b) a list by free data: the theorems exclude a test on the comb or surface, not a parametrization that produces it together with a balanced embedding; (c) complex measures that consist only of atoms, for which the list is the equation itself; (d) not a question of atoms: all embeddings of a given comb or surface, and which surfaces have a sign of finite variation. On this basis I would support "solved, as an open-ended question" for both classes, with (a) and (b) named on the sheet as limits, after the other half of this text and a blind reconstruction have come back without a gap. The label is a judgment for the panel.

## 6. Not checked

Parts 0 to 3 and 6 in detail (other auditor); I used from them (1.1)-(1.5), (2.1)-(2.4), 2.5, 3.4, (6.1), (6.3), (6.4). [Co] beyond the statements of Definitions 1.1, 1.2 and Theorems 1.4 to 1.6, which I compared with the paper. F1 and the numerical models are mine and have not been read by anybody else.
