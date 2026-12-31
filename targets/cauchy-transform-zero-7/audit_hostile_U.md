Curated by Paata Ivanisvili

# N054, target cauchy-transform-zero-7: hostile audit of Theorem U (canonical embeddings, span)

Hostile auditor, Wednesday 30 December 2026, started 06:06 PT. Audited text: `exchange/n054_7U_audit_version.md` (md5 2db7f37428c0de86423eee2b5e29aeee, checked). Definitions: `exchange/n054_7_DEFINITIONS_V2.md`. For the quoted statements I opened [A2] = constructor_A2.md (3.1, 3.2, Lemma B, Lemma 2', Proposition 4'), [B2] = constructor_B2.md (Lemma 13', Theorem B2') and [D] = constructor_D.md (items 1.1 and 2.1). Not opened: the report of the blind reader.

*Finished 06:41 PT, 30 December 2026: two passes over the whole text, every step recomputed; own tests in Section 6.*

## 1. Verdict

| part | verdict |
|---|---|
| (a) canonical embeddings P^t: existence, (E1)-(E5'), area 0, uniqueness, formula in t | **VALID** |
| (b) extremal property (0.2) | **VALID** |
| (c) equivalence of (i)-(v), s = (1/2pi)D(P-Q) | **VALID** |
| (d) solutions: s = 0 one class, s > 0 uncountably many | **VALID**, given [A2], Theorem A' and Proposition 4', and [B2], Theorem B2' (used as stated) |
| (e) sufficient condition for unbounded J | **VALID WITH FIXES**: the statement and the argument are right; one lemma is quoted outside of its hypotheses and must be replaced by a short proof (issue 1, full text given) |

No issue is fatal, and nothing has to be changed in the statement of the theorem. (a)-(d) do not depend on issue 1. Issue 1 is to be fixed, the others are wordings; for all of them the complete text is in Section 7.

## 2. Sections 1 and 2 of the text: the space WW, the minimizer, contours

| step | what I checked | result |
|---|---|---|
| 1.1 (i)-(iv) | (i): if l(tau(v)) and l(v) differ, {v,tau(v)} separates two subsets of C of positive length, so (G4) can be used for a typical pair a, b in C. (ii): the same with (G5); u >= u_0 is needed and used. (iii): a density point v1 of C is alone in its fibre of l_C; so every fibre lies in [v1,v2] or outside, fibres are invariant under tau off C and A by (i), and every A_j not in C lies in one fibre by (ii). (iv): differentiate k(tau(v)) = k(v) with [A2], 3.1 | correct |
| 1.2 (t1)-(t4) | (W2) and (W4) for each of the four families, D < oo. (t3): if H(v) is in supp eta, then H(v) > u_0, so v is not in C. (t4): over [v1,v2] minus C the integral of k' is 0, by measure preservation of tau and (iv); on A k' = 0 | correct |
| 1.2, chain rule, cutting | max, min, f(w_1,...,w_n) and w 1_{u<u_0, v in C} keep (W1)-(W4); at the level u_0 the values fit because w(u_0,.) = 0 on C | correct |
| 1.3 | WW^1 is complete, see 5.1 below | correct |
| 2, Riesz | Lap x^0 is smooth with integral 0, so w -> int int w Lap x^0 does not depend on constants and is bounded on WW^1; (0.1) for w in WW_0 | correct |
| 2.1 | w_0 is harmonic near q = 0 with finite Dirichlet integral, so q = 0 is removable; no term in log\|q\| (its Dirichlet integral is infinite) | correct |
| 2.2 | (x-K)^+ is in WW_0, D = 0, so it is constant on a.e. line and 0 at the upper end | correct |
| 2.3 | f is constant on (-oo,u_0) and f^2 <= M int x_u^2 dv is integrable; the passage from rational levels to a.e. level needs \|{J(v,.) = u}\| = 0 for a.e. v, true for a.e. u | correct |
| 2.4 | (0.1) with eta(u)k_h(l_C(v)); limit h -> 0 at Lebesgue points of v -> int x_v ds; the other classes of level s lie on one side by 1.1(ii) and have flux 0 | correct |

## 3. Sections 3 and 4: the conjugate function, P^t is an embedding

| step | what I checked | result |
|---|---|---|
| 3, (W2) for p | (2.2) with s_1 = u, s_2 = c_0 gives p(u,v2)-p(u,v1) = integral of x_u over [v1,v2] n C, for a.e. pair in C, C not S, gaps included; so p_v = x_u in the sense of (W2) | correct |
| 3, (W4) for p | own derivation, see 5.3 below | correct |
| (3.3) | P_v = iP_u; the constant in p is free; expansion at q = 0 | correct |
| 4.1 | P is approximately differentiable a.e. (in u by (W1), in v at density points of the classes by (W2), and by (T0) the classes of level u cover {H < u}); Jacobian \|P_u\|^2; area formula with multiplicity; N = 1, see 5.2 | correct |
| 4.2, first bound | on {u < c, \|P\| > R_c} P_u = 0 a.e. (N = 1 is used up by {u >= c}); a component of an open set of a line on which P is constant with \|P\| > R_c would have an end point with \|P\| <= R_c | correct |
| 4.2, second bound | w = f(P)1_{u<u_0, v in C} is in WW_0 because f(P) = 0 on the level curve; N_C does not depend on x in the horizontal segments outside of G; x is in the range of x(u_0,.) on C by 2.2(b), p then too; box of side <= e/2, so 2e is enough | correct |
| 4.3, (E4') | e(u)^2 <= M int \|P_u\|^2 dv is integrable up to -oo, so e(u_n) -> 0, and P has one limit on a.e. line of A_j | correct |
| 4.3, (E5') | u = m log\|P\|+o(1) for large u, and u <= c elsewhere | correct |
| (E2) | the integral of \|P_v\| over a class is finite for a.e. level by (W3) and Schwarz | correct |
| other t | the argument is used for P_1 = e^{-it}P^t (simple pole with the coefficient e^{-it}); (E1)-(E5') do not change under rotation of the plane | correct |
| uniqueness | D(y) = lim int int grad y . grad(y z_n) = 0; the error is int int y y_u z_n', which tends to 0 because y = O(e^{-u/m}) | correct |
| formula for P^t | cos t Re P+sin t Im Q has the singularity Re(e^{-it}/q) and satisfies (0.1); e^{it}(cos t P-i sin t Q) = (P+Q)/2+e^{2it}(P-Q)/2 | correct |

## 4. Section 5: proofs of (b)-(e)

| step | what I checked | result |
|---|---|---|
| 5.1, boundary form | for w in WW take w' = chi(u)w, chi = 0 near u = B, 1 near u >= c; (0.1) for w-w', Green in the cylinder for w' | correct (issue 2) |
| 5.1, signs | grad x_t . grad g = g_u((x_t)_u+i(x_t)_v) = conj((P_1)_u)g_u; the integral of a q(1/m)Re(e^{-it}/q) over S is pi a e^{-it}; the factor e^{-it} from conj(P_1) gives (5.1). Areas: pi(e^{2c/m}-sum n\|a_n\|^2e^{-2nc/m}). Then (0.2) with the right sign | correct |
| (0.2), examples | disc of radius rho hidden by hairs: P^t = Z+e^{2it}rho^2/Z, left side 2 pi rho^2, right side pi rho^2+pi rho^2. Another check: (0.2) for t = 0 and pi/2 add up to 2 pi s = D(P-Z)+D(Q-Z)+2 area >= pi s+2 area, so area(C\Z(Omega)) <= pi s/2, which is Schiffer's classical bound. With Z = P^{t'} (0.2) reads pi(Re(d)(1-cos 2(t'-t))+Im(d)sin 2(t'-t)) = 2 pi s sin^2(t'-t), d = a_1(P)-a_1(Q); so Im(d) = 0, and s = a_1(P)-a_1(Q) without the real part | correct |
| (i) => (ii) | P, Q normalized embeddings; s = D(P-Q)/2pi is (0.2) with t = 0, Z = Q, area 0 | correct |
| (ii) => (iii) | w_u+iw_v = 2g (dbar f)(Z)conj(Z_u) recomputed; N = 1 gives int G dbar f dA = 0; G is locally bounded; Weyl's lemma. g = E(Z) a.e. on Omega needs Z_u not 0 a.e., that is (N) | correct |
| (iii) => (iv) => (i) | Z(Omega) contains a neighbourhood of oo; the poles of two normalized embeddings cancel, bounded on {u < c} by [A2], Lemma B | correct |
| (ii) => (v) | w k(Z) in WW_0 for bounded w; dbar W = V, \|V(Z)\|^2\|Z_u\|^2 = (w_u^2+w_v^2)/4; W real, so grad W is in L^2_loc; truncation with Poincare | correct |
| (v) => (iii) | w = f(Z) in WW_0: f = 0 outside of a bounded set; the exceptional family of Fuglede's theorem gives a null set of lines and of levels, because int int rho(Z)\|Z_u\| over bounded sets is finite for rho in L^2; int dbar f = 0; area 0 is used | correct |
| (c), logic | (i) => (ii) => (iii) => (iv) => (i) and (ii) => (v) => (iii): all five are equivalent | correct |
| 5.3 | see 5.4 below | correct |
| 5.4 | Z'f(Z) is in WW_b, if the points with \|Z\| < R lie in one class below one level; E'(Z)Z_u = Z'_u and (E3) for Z' give injectivity of E, so E = az+b | correct after issue 1 |

## 5. The points named for the attack, with own derivations

**5.1. Existence of the minimizer in a non-regular comb.** The danger: Omega = {u > H(v)} is only a measurable set, so there is no Poincare inequality "inside" and no compactness. It is not needed. *Every* line {v} x (H(v),oo) reaches the cylinder u > B, where S is the only class. There (W2) makes w(u,.) absolutely continuous on the whole circle, so for w with mean 0 on {u = u_1} the integral of w(u_1,v)^2 is at most C D(w). On one line |w(u,v)-w(u_1,v)|^2 <= |u-u_1| int w_u(s,v)^2ds. This controls w in L^2({-L < u < c}), whatever H is. Let w_n be a Cauchy sequence, with sum D(w_{n+1}-w_n)^{1/2} < oo after passing to a subsequence. For a.e. v w_n(u_1,v) converges and (w_n)_u(.,v) converges in L^2(H(v),oo); so w_n(.,v) converges uniformly on [max(H(v),-L),c], the end value w_n*(v) included if H(v) > -oo. This gives (W1) and (W4) for the limit. For a.e. u w_n(u,.) and (w_n)_v(u,.) converge in L^2({H < u}); there are only countably many classes of level u, and in each of them both sides of the formula in (W2) converge for a.e. pair. So WW^1 is complete. The right side w -> int int w Lap x^0 is bounded, because Lap x^0 is bounded with support in B+1 <= u <= B+2. Hence w_0 exists by Riesz' theorem, with atoms, without semicontinuity of H and without any condition on tau besides measurability. **Correct.**

**5.2. Injectivity, (E3), area 0.** Let N be the multiplicity of P (t = 0) on Omega minus a null set. For f in C^1_c(C) w = f(P) is an admissible test function. This is the only place where (W4) for p and (W2) for p are used, and without Section 3 it would fail. grad p = (-x_v,x_u) is orthogonal to grad x and has the same length, and this length squared is the Jacobian. So 0 = int int grad x . grad f(P) = int int f_x(P)|P_u|^2 = int_C f_x N dA, and N does not depend on x. I looked for a way in which N could be wrong on lines: N is in L^1_loc because int_{|z|<R}N <= D_c(x) for large c; the points with |Re z| > K_c and |z| > R_c have no preimage in {u < c} by the maximum principle 2.2 and exactly one in {u >= c}; every horizontal line has a half-line of such points. So N = 1 a.e. in C: N <= 1 is (E3), N >= 1 is "area of the complement 0". Hidden parts of the boundary cannot spoil this, since they are not seen by WW: this is the reason why P^t is a slit map. **Correct.** [In a comb in which one deletes the condition (W4) on a set of positive measure the theorem stays formally true with "free" lines; the discs with hairs in Section 6 are of this kind and confirm N = 1 there, P = Z+rho^2/Z.]

**5.3. (W4) for the conjugate function p.** Fix a typical v_0 not in A, v_1 = tau(v_0), -L < H(v_0), and I = [v_0,v_1]. Let k_h = min(1,d_L(.,v_0)/h) on I and 0 outside. (1) k_h is Lipschitz: d_L(v_1,v_0) = 0, because by (G3) almost no pair {y,tau(y)} separates v_0 from v_1. (2) k_h o tau = k_h a.e.: I is invariant under tau by (G3), and d_L(tau(v),w) = d_L(v,w). (3) k_h' = 0 a.e. on {H <= -L}, A included; so (t4) applies, and f_h(u) = int x_u k_h dv is constant for u < -L and square integrable, hence 0 there. This is the point where atoms could send flux into the loop, and they do not. (4) Integration of f_h' over (-L,u_2) and Fubini give f_h(u_2) = int Y k_h' dv. (5) The derivative of d_L(.,v_0) has only the values 0, 1, -1; near v_0 it is 1 up to a set of density 0, because tau(y) is near v_1 for most y near v_0; so d_L(v_0+r,v_0) = r-o(r), and |k_h'-1/h| lives in (v_0,v_0+h+o(h)) on a set of measure o(h), where it is at most 2/h. At a Lebesgue point of Y and Y^2 the error is at most (2/h)(o(h))^{1/2}(O(h))^{1/2} -> 0. So f_h(u_2) -> Y(v_0)-Y(v_1). (6) By (G4) a class of level u_2 without v_0 lies in I or outside of I, and its flux is 0 by 2.3; v_1 is in the class of v_0 by (G2). So the limit of f_h(u_2) is p(u_2,v_1)-p(u_2,v_0), and with p(u_2,v) = p*(v)-Y(v) we get p*(v_1) = p*(v_0). **Correct.** I also checked that the pair (v_0,tau(v_0)), which is a null set of pairs, is legitimate: p(u_2,.) = k o l_C a.e. on C with k absolutely continuous, and tau preserves null sets.

**5.4. "Uncountably many" in (d).** Let s > 0. (1) P^t, 0 <= t < pi, are pairwise different, because P-Q is not 0. (2) If the measures of P^t and P^{t'} are affine images of each other, [A2], Proposition 4', gives P^{t'}(u+k,v+r) = aP^t(u,v)+b. Then e_{t'}(v+r) = a e_t(v)+b, and since tau(v) is the only other line with the end e_t(v), also tau(v+r) = tau(v)+r; so the rotation preserves H, J and tau. (3) k = 0: H o (rotation) = H+k forces k = 0 if S\A has positive measure; if A = S, the same holds for J, unless J = -oo a.e., and then there is one atom and s = 0. (4) The group R of the rotations that preserve (H,tau,J) is closed. If R = S, then A is S or empty by ergodicity. A = S: a small rotation moves every A_j to a set that meets it in positive measure, so it fixes A_j; then A_j = S, one atom, s = 0. A empty: tau commutes with all rotations, tau(v) = v+r_0, 2r_0 = 0, r_0 = pi m, and two such pairs separate each other, against (G3). So R is finite. (5) For given t and r the condition (2) fixes a = e^{ir/m}, b = 0 and P^{t'}. So every class contains finitely many P^t, and there are uncountably many classes (as many as real numbers). **Correct.**

**5.5. Normalization at infinity.** For u > B an embedding is holomorphic in q and injective a.e., hence injective; (E5') gives |Z| -> oo as q -> 0. So the singularity is a simple pole and aZ+b can be normalized in exactly one way. For P^t: w_0 has finite Dirichlet integral near q = 0, so x = Re(e^{-it}/q+b_0+b_1q+...), and the constants of x and p are free. No logarithmic term can appear, also because of 2.3. **Correct.**

## 6. Tests (own programs, folder `n054_7U_audit_hostile_code`, output in `output.txt`)

Method for H = J = 0, m = 1, tau = reflections of intervals of the circle: with the trace phi of x_t on {u = 0} (0.1) says <Lambda phi,w> = 2<c_t,w> for all w in V = {phi in H^{1/2} : phi o tau = phi}, Lambda = |n|, c_t = cos(v-t). So Re a_1(P) = (2/pi)E_0-1, Re a_1(Q) = 1-(2/pi)E_1, E = max of <phi,c>^2/<Lambda phi,phi> over V, c = cos, sin. A subspace of V gives a *lower* bound for s, a larger space an *upper* bound.

| test | expected | computed |
|---|---|---|
| finite trees: segment; star with 4 equal legs; tripod .5, .3, .2; 5 unequal legs | s = 0 | -1.3e-4, -5.4e-5, -1.3e-5, -2.6e-4 with 80 nodes per interval, tending to 0 from below |
| comb with two atoms, H = -oo on A_1, A_2, classes with gaps: nu = c(delta_1+delta_{-1})+density on [-b,b], b = .3, .6, .9 | a_1(P) = a_1(Q) = (1-b^2/2)/2 (scaled: 0.59454, 0.78550, 0.97768) | 0.59453/0.59454, 0.78550/0.78550, 0.97767/0.97768 |
| hidden disc, no condition at all | P = b+1/b, Q = b-1/b, s = 2 | 1.99999 |
| disc of radius rho with N equal hairs, the mass om on the circle left free (7 cases) | own formula: P^t = Z+e^{2it}rho^2/Z, s = 2rho^2 = 2 sin(pi om/2)^{4/N} | agreement to 0.4 percent or better |
| hidden continuum: Cantor set E of length 0 and positive capacity, tau = reflections of its gaps, ratio 1/4 | s > 0 | 0.2317 <= s <= 0.2370 |
| the same, ratio 1/3 and 0.4 | s > 0 | 0.7965 <= s <= 0.8066; 1.4237 <= s <= 1.4362 |
| ratio 0.4: both sides of s = (1/2pi)D(P-Q); area 0 (sum n\|a_n\|^2 = 1) | equal; 1 | 1.4175, 1.4172; 1.0006, 1.0006 |
| ratio 0.4: winding numbers of P^t(0.01,.), t = 0, pi/4, pi/2, at 3000 random points | only 0 and 1 | only 0 and 1 |

The upper bounds contain a discretization error of about 0.3 percent, the lower bounds use functions that really lie in V (multiples of the Cantor measure on the arcs of level n, bumps in the gaps; only their energies are computed by quadrature). *Why s > 0 for these Cantor combs (proof):* if s = 0, then by (v) all w_1, w_2 in V satisfy <w_1',w_2> = 0, because the integral of dw_1 ^ dw_2 over {0 < u < c} is the integral of df_1 ^ df_2 over the inside of the curve Z(c,.), so the two boundary terms on {u = c} cancel. But E carries measures w_1' of finite logarithmic energy with total mass 0, and w_1 is then constant on every gap, so it lies in V; with w_1' = mu_2-mu_4, w_2' = mu_1-mu_3, mu_i probability measures of finite energy on parts E_1 < E_2 < E_3 < E_4 of E, <w_1',w_2> = 1. So Theorem U gives the right answer on both test families.

## 7. Issues (none is fatal)

**Issue 1 (to be fixed; a quotation, part (e)).** 5.4 quotes [D], 2.1 for "all points with |Z(u,v)| < R lie in {v in C, u < c}". [D], 2.1 is written for solutions off their atoms, but (e) assumes only (T0). The statement is true for every embedding of a comb with (T0). Complete text to be put there:
"Let nu = e_*(dv/2pi) for Z and U(z) = int(log|z-w|-log^+|w|)dnu(w). By [B2], Lemma 13', and [A2], Lemma 2', which use only (T0), there is a constant k_0 with U(Z(u,v)) = u+k_0 for a.e. v and all u > H(v), and for a.e. (v,v') and every typical c > max(H(v),H(v')) J(v,v') < c holds if and only if e(v), e(v') lie in one component of {U < c+k_0}. Since |z-w| <= (1+|z|)max(1,|w|), U(z) <= m log(1+|z|). Let c > m log(1+R)-k_0 be typical. Then B(0,R) lies in one component D of {U < c+k_0}. If |Z(u,v)| < R, then u+k_0 = U(Z(u,v)) < c+k_0, so u < c, and the curve Z(.,v) below the height u stays in {U < c+k_0} and ends at e(v); so e(v) is in D. Hence almost all such v lie in one class C of level c, and by [A2], Lemma B, Z' is bounded on {v in C, u < c}."

**Issue 2 (wording, 5.1).** For a general w in WW the function w' is not C^1, since w is only in W^{1,2}_loc of the cylinder. Write: "let w' = chi(u)w with chi smooth, chi = 0 near u = B, chi = 1 near u >= c". For w = g, the only case that is used, everything is smooth there.

**Issue 3 (wording, 1.1(iii)).** "If v1, v2 are in C" should be "if v1, v2 are points of density of C"; only a.e. pairs are used.

**Issue 4 (wording, Section 3).** (2.2) is proved for a.e. s_2, but it is used for the fixed number c_0. Add after (3.1): "(2.2) holds also for s_2 = c_0, because x is harmonic for u > B, so both sides are continuous in s_2 > B."

**Issue 5 (wording, Z(Omega)).** A null set of lines can be mapped anywhere, so Z(Omega) has no meaning up to area 0 as it stands. Add in Section 0: "In Z(Omega) the set Omega stands for a subset Omega' of full measure that is a countable union of measurable sets on which Z is Lipschitz (it exists, since Z is approximately differentiable a.e.). On Omega' null sets go to null sets; so Z(Omega) is well defined up to a set of area 0."

**Issue 6 (wording, 5.2).** "So g = E(Z)" and "w = f(Z)" hold first only where Z_u is not 0; that this is a.e. is (N), [B2], Lemma 13'. Quote it. In (v) => (iii) add why the exceptional family of Fuglede's theorem does not matter: "for rho in L^2(C) with bounded support the integral of rho(Z)|Z_u| over {-L < u < c} is at most ||rho||_2(M(c+L))^{1/2}; so rho has a finite integral over almost every line and over all classes of almost every level."

**Issue 7 (wording, 5.3).** "tau would commute with all rotations" needs that the rotation preserves tau, not only H and J. Add: "from P^{t'}(u,v+r) = aP^t(u,v)+b we get e_{t'}(v+r) = ae_t(v)+b, hence tau(v+r) = tau(v)+r a.e." (see 5.4 above).

**Issue 8 (wording, 1.1: exclude a circle).** 1.1 quotes [A2], 3.1 and 3.2. Section 3 of [A2] begins with "In this section Z is an embedding of the comb", and Theorem U(a) proves that an embedding exists. So a reader must know that these two facts do not use Z. They do not; I proved them again from (G1), (G3) and measurability alone. Complete text: "3.1 and 3.2(i) of [A2] are statements on (H,tau,J) only. *3.1:* let v and tau(v) be points of density of S\A at which tau is approximately continuous. For most w = v+s, s > 0 small, tau(w) is near tau(v), and by (G3) tau(w) = tau(v)-s' with s' > 0, and (v,w) u (tau(w),tau(v)) is invariant under tau. Most points of (v,w) go to a neighbourhood of tau(v), hence into (tau(w),tau(v)); so s' >= s-o(s). The same argument at tau(v) gives s >= s'-o(s'). *3.2(i):* if {y,tau(y)} separates v, w but not v', w, then it separates v and v', so y or tau(y) lies between them; this gives |d_L(v,w)-d_L(v',w)| <= |{y between v and v' : H(y) > -L}|, hence the Lipschitz bound and the derivative 0 a.e. on {H <= -L}. d_L(v,tau(v)) = 0 is (G3), and so d_L(tau(v),w) = d_L(v,w)."
*Lemma B is not needed for bounded J:* the first bound of 4.2 holds for every embedding Z, since by (E3) the set {|z| > R_c}, which is already covered by {u >= c}, forces Z_u = 0 a.e. on {u < c, |Z| > R_c}. So "every embedding is in HH" has a proof of three lines. Lemma B is needed only in (e).
(N) and [A2], Lemma B, are used only for embeddings that are already there: in the uniqueness, in (b), (c), (e), not in the existence. So there is no circle, and (a) is a second proof of (B1') for bounded J.

## 8. What it answers, novelty, what was not checked

**What it answers.** For combs with bounded J (solutions with compact support) the question "does the comb alone determine the solution?" has now an exact answer: if and only if s = 0, and s comes from two linear minimum problems on the comb. In every case the comb has a canonical circle of embeddings P^t, all of area 0 in the complement, and by (0.2) every normalized embedding Z satisfies Re a_1(Q) <= Re a_1(Z) <= Re a_1(P) and area(C\Z(Omega)) <= pi s/2 (one line, see Section 4; it may be added to the text). So with Theorems A', B', D the classification of the compactly supported solutions is complete in this sense: data (H,tau,J) with (T), plus an embedding, which is unique up to az+b exactly when s = 0. *Still open:* a criterion for s = 0 in terms of tau, H, J alone; a description of all embeddings if s > 0; necessary and sufficient conditions for unbounded J. For H = J = 0 and tau = reflections of the gaps of a closed set E of length 0, positive capacity of E implies s > 0 (proof in Section 6); capacity 0 is not enough for s = 0: Remark 6 of the text says this with a heuristic reason, and Section 9 below contains a proof for lengths like k^{-p}.

**Novelty and credit (two short searches).** The scheme is classical for plane domains and planar Riemann surfaces: parallel slit maps (Koebe, Groetzsch, de Possel), the span and the bound pi s/2 for the omitted area (Schiffer 1943), the equivalence of (i)-(iv) (Ahlfors and Beurling, Acta Math. 83 (1950); principal functions of Sario), (v) as removability for W^{1,2} (Vodopyanov and Goldshtein 1977). Remark 1 of the text says this; I would add Schiffer's area bound and, for foldings of the circle, Lin and Rohde, Conformal welding of dendrites (existence by moduli, uniqueness by the removability theorem of Jones and Smirnov), and Ivrii, Lin, Rohde and Sygal, Shapes of infinite conformally balanced trees (Invent. Math. 2025; arXiv 2310.20627). I found no version for merely measurable foldings with levels H, J and atoms, and none that gets the embedding of a folded circle directly from Dirichlet's principle. So the statement seems to be new in this generality, the idea is classical.

**Not checked.** [A2], Theorem A' and Proposition 4' (read; used in (d) as stated); [B2], Theorem B2' and Lemma 13' (these were the subject of my report on 7B); [A2], Lemma B and Lemma 2' (read, no error seen, not audited line by line); Section 6 of the text: Remark 4 (balance), and Remark 5 (relation to [D], Theorem D(b)) were read only. Section 9 is my own and was checked by nobody else. A numerical confirmation of it failed: at a common end point of n intervals one must resolve scales r with r^{1/n} small, and neither the constructor's mesh nor mine does this; so the numbers for 1/k^2 and k^{-1.5} in Remark 8 say nothing, as the text itself states.

## 9. Appendix: Remark 6 is right for lengths like k^{-p} (by-product, not part of the verdict; checked by nobody else)

*Claim.* Let H = J = 0, p > 1, and tau = the reflections of I_k = (x_{k+1},x_k), k >= 1, |I_k| = l_k = c k^{-p}, x_k -> 0, and of the remaining arc I_0 = (x_1,2pi). Then s > 0, although E = {0,x_1,x_2,...} is countable. (For l_k = 2^{-k} s = 0.)
*Reduction.* The disc |q| < 1 with the open arcs folded is a simply connected surface X, so X is the sphere minus a point or minus a closed disc |b| <= rho. In the first case there are eta in V, 0 <= eta <= 1, eta = 1 near E, eta = 0 on a fixed arc in I_0, with arbitrarily small energy D. In the second case b+rho^2/b and b-rho^2/b are embeddings and s = 2rho^2 > 0. So it is enough to bound D from below.
*Lattice.* For i >= i_k = log(1/l_k)+O(1) let u(i,k) be the mean of eta over the points of I_k at distance e^{-i-1} to e^{-i} from an end point (both ends give the same, by symmetry). I_k and I_{k-1} have a common end point, so
 (1) sum |u(i,k)-u(i,k-1)|^2+|u(i+1,k)-u(i,k)|^2 <= CD.
Let b(i) = u(i,0); it is also the mean of eta over (-e^{-i},-e^{-i-1}). Let K_n be the set of the k with I_k in (e^{-n-1},e^{-n}); it has about K = K(n) = e^{n/(p-1)} elements, all of size about K, and i_k = O(log K). Let A_n be the mean of u(i_k,k) over K_n, with the weights l_k. Comparing both sides of the point 0 at the scale e^{-n} we get
 (2) |b(n)-A_n|^2 <= C e(n), sum_n e(n) <= CD.
For k in K_n and K <= i <= 2K go from (i_k,k) down the column k to (i,k) and along the row i to (i,0). Schwarz' inequality gives |u(i_k,k)-b(i)|^2 <= CK(energy of the column k+energy of the row i). The mean over k and i is at most C(energy of these K columns and K rows), so
 (3) (1/K) sum_{K<=i<=2K}|b(i)-A_n|^2 <= C e'(n), sum_n e'(n) <= CD, since the columns are disjoint and the rows overlap boundedly for different n.
*Chain.* Fix a large N_0. If D is small, b <= 1/4 on [N_0,2N_0]. Suppose b <= b_j on at least half of the integers in [N_j,2N_j]. One of these integers n has e(n)+e'(n) <= CD/N_j. Put N_{j+1} = K(n). By (2) and (3) b <= b_j+C(D/N_j)^{1/2} =: b_{j+1} on at least half of [N_{j+1},2N_{j+1}]. N_j grows like an iterated exponential, so sum N_j^{-1/2} is finite, and b <= 1/2 on half of [N_j,2N_j] for all j if D is small. But b(i) = 1 for large i. So D >= d(p) > 0. QED
*For l_k = 2^{-k}* K(n) = O(1), k <= Ci in the lattice, and eta = min(1,log i/log R) has energy O(1/log R); so X is the sphere minus a point and s = 0.
*Consequence.* For H = J = 0 condition (T) is trivially true; so by (d) there are uncountably many solutions with this comb, no two of them affine images of each other, although only one point of the circle is a point of accumulation of the end points: the common vertex of the infinitely many legs hides a continuum. So s = 0 is not a condition on the capacity of the exceptional set, as Remark 6 says.
