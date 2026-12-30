Curated by Paata Ivanisvili

# N129, fifth text of constructor C (closing gaps without symmetry, capacity of E, Bessel mixtures): hostile audit

**VERDICT: VALID WITH FIXES (all fixes are small; no statement becomes false).** No gap and no counterexample. Object: EX/n129_C5_audit_version.md, md5 ce032afa81901361b7ae4e87e68d09f5 (checked). Start: Wednesday 30 December 2026, 11:10 PT. Own programs: `code_n129_C5_hostile/`. Automated reader. The results with (Z_c) use Theorem Q of line P ([P2]), which is audited separately; it was read, not audited again.

## 1. Verdict per claim

| Claim | Verdict |
|---|---|
| Theorem 1.1 (closing gaps, lists that are not symmetric) | VALID for n >= 2 (F1: write n >= 2) |
| Lemma 1.2 (from Goluzin's inequality) | VALID |
| Theorem 1.4 (constant 4 for S abs(I) <= .64 cm) | VALID for n >= 2 (F1, F2: which branch of the logarithm) |
| Theorem 2.1 (interpolatory quotients of a symmetric list) | VALID WITH FIXES (F3: condition (i) in the last part) |
| Theorem 3.1 (Bessel mixtures) | VALID ("sharp for two atoms": n even) |
| Corollary 3.2 | VALID (F4: say which measure w_E is) |
| Lemma 5.2 (all zeros at one point) | VALID |
| Lemma 5.3 | VALID |
| **Theorem 5.1 (capacity of E in place of its measure)** | **VALID**; C depends on c only. The factor n can be deleted, and the logarithmic mean can stand on the right (Section 4, Addition 1) |
| Remarks after Theorem 5.1 | (1): one correction (F5); (2) numerical, agrees with own tests, and its last claim is true (see Section 5, (5)); (3) VALID, proof in Section 5, (4) |
| Section 4 (numerical) | not claimed as proved; 4.2, 4.3 agree with own tests; 4.1, 4.4, 4.5 not checked |

## 2. Table: step, what I checked, result

| Step | What I checked | Result |
|---|---|---|
| Notation, HCIZ | det/Vandermonde; equal nodes and equal lambda by continuity and derivatives; I(X) = 0 iff q != 0 in H_Lambda has the zeros X with multiplicity; I(X+t) = e^{it sum lambda}I(X), so Theta does not change under translations | OK |
| 1.1 (a) | [x,y] = C(y-x)P(x)P(y)I(x,y,T') by antisymmetry; Pluecker relation; sign of (1.1); also numerically (`phase5.py`, error 5e-60) | OK |
| 1.1 (b) | Fekete points for complex functions, n points of F, det not 0 by (A1) | OK |
| 1.1 (c) | F_+: zeros s < x move right; F_-: x fixed, x* and the zeros of F_+ move left, contribution +Re(q'/q)(x*) <= 0; zeros in E only, so none in the gap at the start of a step; Danskin; continuity when the gap closes; T stays in F^m; multiple zeros | OK |
| 1.1 (d) | side of x_0 with density >= abs(E)/abs(I); compact subset, then neighbourhoods in (x_0,x_0+L_1]; reflection changes Lambda into -Lambda and keeps (A2) | OK |
| 1.2 | exact form (Duren, Univalent functions, 4.3; Pommerenke, 3.1) has the factors z_jz_k/(f(z_j)f(z_k)); they and Moebius maps of w drop out because sum gamma = 0; polarisation by Takagi's factorisation; H(delta_s-delta_x) = -log(1-rho^2) <= 2 log((1+R^2)/(1-R^2)) | OK; 20 000 random cases with explicit univalent functions |
| 1.3 | Theorem Q with sigma = abs(tau)S/2 gives c = min(1,4 kappa_0); by scaling and rotation (Z_c) for all tau is (Z_c) for tau = 1, as in statements_C5.md | OK |
| 1.4 | disc of radius rho = l/R for abs(tau) <= R/r: 2 rho abs(tau)S <= cm; w univalent (space of n functions, m zeros: the right space); Theta = Theta_w; Q(-conj tau) = conj Q(tau); linear term 0; Schwarz: B(.82)/.82^3 = 5.9134, times .642^3 = 1.5647 < 1.5708 | OK (F2) |
| 2.1 | conjugation, W_k = span(p~_k, conj p~_k) by (ii); polar form on the set where (i) holds; residue; sum omega = S/2; T is unisolvent for H_{Lambda-lambda} by (i), (ii); m = 1 | OK (F3) |
| 3.1 | residues in w = z^2 for n even and odd; Hermite-Genocchi; duplication formula: nu+1 = N+1/2 in both cases; Watson 15.3; N >= m/2 | OK; numerically 3e-16 |
| 3.2 | L <= m/S < j/mu, phi decreasing | OK (F4) |
| 5.2 (a) saddle point | second derivative 2(alpha^2-u^2)/(alpha^2+u^2)^2 >= 0 for abs(u) <= S <= alpha; Y(S/.6) >= .6n/(1.36 S) = .4411 n/S > y because y <= L <= .44 cm/S; uniqueness by Noshiro-Warschawski in Re eta > S; d log F/dy = alpha-n/y; 1.36 r^2 = .2633 < .27 | OK |
| 5.2 (b) size | contour Re z = alpha > 0; sum d_j/(1+d_j^2) = 0; .28/(1.36*2.44) = .0844 >= .08; integrable tail for n >= 2; Re a >= .346, abs(a) <= 1; error O(1/n) because the cubic term is odd at first order; n < n_0: compact set of lists y Lambda (translation, scaling), phi(y) != 0 by (Z_c) for lists of n numbers (m zeros at 0 and one at y, disc of radius slightly larger than L/2 <= .22 cm/S < cm/(2S)): the right space | OK; own test (n <= 31): log of abs(phi)/(m! n^{1/2}F) lies in [-.960,-.897], abs(phi) decreasing |
| 5.3 | .0240, .1660, .1390, .5312; affine in a; symmetry | OK; also on a grid |
| 5.1 (a) | disc with centre L/2 and radius L/(2r) <= cm/(2S); the factors P/q_2 cancel in the four terms of (5.2); H <= B(r); (5.3): 2rB^{1/2}/(1-r^2) = .9664 < 1 | OK |
| 5.1 (b) | log(1/u) >= 1-u with u = abs(t_k-x*)/abs(e_k-x*); no singularity when a moving zero passes x (I_Lambda is not 0 for all nodes in D); both ways to T_0, both signs of x-x*; y_1 = 0 by continuity; sum of the two contributions gives log(L/abs(t_k-x*)) exactly | OK |
| 5.1 (c) | Frostman: potential of w_E >= log cap E at EVERY point (needed at the t_k in E); compact E directly, no approximation by intervals is needed | OK |
| 5.1 (d) | cap E > 0, so E is infinite; Fekete points; T_i in E^m; x* in T_i trivial | OK; the factor n is superfluous (Addition 1) |
| 5.1, dependence of C | n >= n_0 (absolute): absolute constants; n < n_0: maximum of finitely many C(n,c); so C = C(c). (Z_c) is used only for lists of n numbers | OK |
| 5.1 contains (T4) | cap E >= abs(E)/4 for compact E, inner regularity for measurable E | OK |

## 3. Issues with complete texts

None is fatal. F1-F5 should be done.

**F1 (Theorems 1.1, 1.4).** For n = 1 the factor (49/60)^{1/2} is smaller than 1 and the inequality is false (|p| constant). *Write in both theorems* "n >= 2" (it is in statements_C5.md).

**F2 (Theorem 1.4, proof).** Lemma 1.2 bounds "a branch" of log Theta, Q(tau) is the branch with Q(0) = 0. *Add after "|Q| <= B(R) by Lemma 1.2 with z/rho in place of z":* "(The two branches agree: both are continuous in s for fixed tau, x, x*, T', and both are 0 for s = x, where Theta = 1; for Q this follows from continuity in tau, since Q(tau) in 2 pi i Z and Q(0) = 0.)"

**F3 (Theorem 2.1, last part).** (i) speaks about zeros on R, but T varies in J in the proof, and for another T in J (i) may fail outside of J. It is needed on J only, and there it follows from the assumption. *Add before "Let J be as in the last part":* "In the last part zeros are counted with multiplicity, and (i), (ii) are needed on J only. There they hold for EVERY T in J: a common zero of W_k in J other than the simple zeros T minus t_k, or dim W_k >= 3, would give a real function not 0 in W_k with m+1 zeros in J (W_k is invariant under conjugation); and if f in H_{Lambda''} vanishes on T minus t_k, then Re f, Im f are real functions in H_{Lambda''} with m-1 zeros in J, so f = 0. So theta_k is defined on J for every T in J, and omega_k(T) is continuous."

**F4 (Corollary 3.2).** w_E is not defined in Sections 1-4. In [C2] it is the canonical measure, in Section 5 the equilibrium measure. The Corollary is true for both. *Write in the proof:* "the first integral is log cap E >= log(|E|/4) if w_E is the equilibrium measure, and >= log(|E|/4) by [C2], (0.1), if w_E is the canonical measure".

**F5 (Remark (1) after Theorem 5.1).** "Not the exact interval theorem" is not quite right: the proof of Theorem Q uses it as a growth bound ([P2], 2.2 (b)). *Write:* "and the exact interval theorem only as a crude growth bound in Theorem Q, where Turan's lemma with any absolute constant is enough".

**F6 (cosmetic).** (a) statements_C5.md, "It improves the range of P's Theorem S": add "with the additional factor n" (Theorem S has no factor). (b) Theorem 3.1: "sharp for the two atoms +-mu" needs n even. (c) Definition 1.3 may be stated for tau = 1 only (scaling and rotation).

**F7 (credit).** (a) Theorem 5.1, *add:* "For polynomials (5.1) is a consequence of the Bernstein-Walsh inequality; sharper forms with the capacity: V. V. Andrievskii, doi 10.1080/17476930108815367 (2001) and doi 10.1006/jath.2002.3678 (2002); survey arXiv:math/0601680, Section 3.1. The comparison of a function with the polynomial that has the same zeros is used by Y. Yomdin, arXiv:1102.2580, and O. Friedland, Y. Yomdin, (s,p)-valent functions, LNM 2169 (2017); there the base is 6e and the set is measured by Cartan's measure. For exponential sums O. Friedland, Y. Yomdin, Studia Math. 218 (2013), 27-39, replace the measure by a metric span, with the absolute constant of Nazarov's theorem." (b) Theorem 3.1: the first zero j_{nu,1} for the list (+-mu, N times each) is in J. M. Carnicer, E. Mainar, J. M. Pena, Spherical Bessel functions and critical lengths, doi 10.1007/s13398-022-01365-8. They conjecture that this is the critical length; that is (A1) for two equal atoms up to |J| < j_{nu,1}/mu. It is open in general (partial results: O. Kounchev, H. Render, arXiv:2505.09964). So for two equal atoms (A1) with S|J| < m(1-o(1)) is the asymptotic form of this conjecture; this should be said in Remark (2) after Theorem 1.4.

## 4. Additions (own, complete proofs, not audited by others)

**Addition 1. Theorem 5.1 without the factor n and with a mean on the right.** *Under the hypotheses of Theorem 5.1, for every compact E in I with cap E > 0 and every p != 0 in H_Lambda*
   sup_I|p| <= C (|I|/cap E)^{n-1} exp( int log|p| dw_E ),   C = C(c), w_E the equilibrium measure.
*Proof.* First let E be a finite union of disjoint compact intervals of positive length, x* in I. The potential of w_E is continuous, and this is the only property of the measure that is used in the proof of [P2], Lemma 3.6. So the maximum of D_E(q;x*) over all q in H_Lambda with q(x*) != 0 is attained by some q with at least m zeros in E; by (Z_c) it has exactly m zeros T, T in E^m, x* not in T. By (5.5) D_E(p;x*) <= D_E(q;x*) <= m log(|I|/cap E)+log C for all p.
For compact E let E_j = {x in I : dist(x,E) <= 1/j}. These are finite unions of such intervals that decrease to E, so cap E_j -> cap E and w_{E_j} -> w_E weakly; log|p| is upper semicontinuous, so limsup int log|p|dw_{E_j} <= int log|p|dw_E. QED

**Addition 2. Constant 1 for very small spread, all base points.** *Let S|I| <= kappa_1m, kappa_1 the constant of [P2], Theorem S, I = [0,1]. If q != 0 in H_Lambda has m zeros t_1..t_m in I, then |q(x)| >= |q(x*)| prod_k|x-t_k| for ALL x, x* in I. So for all compact E in I, cap E > 0, and p in H_Lambda:  sup_I|p| <= (|I|/cap E)^{n-1} exp( int log|p| dw_E ).* ([P2], Theorem S (ii), is the case x* = 0.)
*Proof.* Let q(x*) != 0. By [P2], Lemma 3.3 (a), and its reflection z -> 1-z, log|q(x)/q(x*)|-sum log|x-t_k| does not increase if a zero t_k > x* moves to 1 or a zero t_k < x* moves to 0. So let T = (0^a,1^b), a+b = m; by reflection x* <= 1/2. With G(T;z) = log|I_Lambda(z,T)| we have to show  G(T;x)-G(T;x*)+a log(1/x*)+b log(1/(1-x*)) >= 0.
For T = 1^m G = log|phi_Lambda(1-z)|, and by [P2], Lemma 3.4, |phi_Lambda(r)| does not increase and |d/dr log|phi_Lambda(r)|| <= (9/32)kappa_1^2m <= 3*10^{-5}m; so G(1^m;x)-G(1^m;x*) >= -3*10^{-5}mx*. Replacing one node 1 by 0 changes G(T;x)-G(T;x*) by a double integral of B(a,b) over a rectangle of area <= 1, so by at most 2*10^{-4} ([P2], Lemma 3.2). Together G(T;x)-G(T;x*) >= -3*10^{-5}(a+b)x*-2*10^{-4}a >= -(a log 2+bx*) >= -(a log(1/x*)+b log(1/(1-x*))). The second statement follows as in Addition 1 from Frostman's theorem. QED

**Addition 3. Small gaps, every spread.** *If all gaps of Lambda are <= .65/|I|, then the inequality of Addition 2 holds, without any condition on S|I|.* Proof: [C3], Theorem 1 (i), is the pointwise inequality of Addition 2 for these lists and all base points; at most m zeros in I by the zero count for strips; then as in Additions 1 and 2. QED

So the capacity form is known now with the constant 1 for S|I| <= kappa_1m and for gaps <= .65/|I|, and with a constant C(c) for S|I| <= .44 cm. For fixed n and S -> infinity it is false (n = 2, p = e^{2 pi iNx}-1, E = N intervals of length e^{-N^{1/2}}/N around the zeros in [0,1]: cap E stays bounded from below, because x -> e^{2 pi ix} maps E onto a set of capacity tending to 1 and has the Lipschitz constant 2 pi; max_E|p| -> 0).

## 5. Points that decide the validity (own derivation)

**(1) Goluzin.** For w analytic and univalent in the disc put L(a,b) = log((w(a)-w(b))/(a-b)). On the space {gamma : sum gamma_j = 0} the symmetric form b(gamma,gamma) = sum gamma_j gamma_k L(z_j,z_k) does not change under w -> (Aw+B)/(Cw+D), so meromorphic w are admitted, and |b(gamma,gamma)| <= H(gamma) = sum_p |sum_j gamma_jz_j^p|^2/p. In coordinates in which H is the norm, b is a complex symmetric matrix with |v^Tbv| <= |v|^2, so its norm is <= 1 (Takagi) and |b(gamma,gamma')|^2 <= H(gamma)H(gamma'). All vectors that are used (delta_s-delta_x, delta_s-delta_{x*}, delta_{x*}-delta_x, delta_s-delta_{s'}) have sum 0. This is why neither the normalisation of w nor its pole matters.

**(2) The right space.** I_Lambda has n arguments and belongs to H_Lambda, dim = n. All univalence statements concern quotients of two functions of H_Lambda with m-1 = n-2 common zeros; one more double value would give n zeros. So only "at most n-1 zeros for lists of n numbers" is used, also in Lemma 5.2 (m zeros at 0 and one at y). Lists with n-1 or n+1 numbers do not occur in Sections 1 and 5. In Section 2 they occur (H_{Lambda-lambda}, H_{Lambda''}), and there the hypotheses are stated separately.

**(3) Why the loss in Theorem 5.1 is only a constant.** Moving t_k to the end point e_k costs <= |t_k-e_k|/L by (5.3), and the gain in the product is log(|e_k-x*|/|t_k-x*|) >= |t_k-e_k|/|e_k-x*| >= |t_k-e_k|/L. So there is no loss for any single zero. At the end the zeros sit at 0 and L; the interaction of the two groups costs min(a,b)B at most, and the profile e^{Kmx*/L} of the all-in-one-point function is paid by x*^a(L-x*)^b (Lemma 5.3). The only lossy step is Lemma 5.2 (monotonicity of |phi| up to a factor), used once.

**(4) Remark (3) after Theorem 5.1 (exact formula).** q_T for tau Lambda at x is q_{tau T} for Lambda at tau x. Differentiate log|q_T(x)/q_T(x*)| at tau = 1: x Re(q'/q)(x)-x* Re(q'/q)(x*)+sum_k t_k d/dt_k. As q'/q-i lambda = sum R_k and d/dt_k log(q_T(x)/q_T(x*)) = -(R_k(x)-R_k(x*)) (both sides are in the span of q and p~_k divided by q, with residue -1 at t_k), the formula follows, for each lambda.

**(5) (CAP) is false for S|I| >= 2 pi m** (last claim of Remark (2)). Progression with step h, d = 2 pi/h <= |I|, S = hm, q = (e^{ihx}-1)^m (all zeros at 0), E = [0,eta] u [d-eta,d]. For eta -> 0: cap E = (d eta/4)^{1/2}(1+o(1)), so m log(|I|/cap E) = (m/2)log(1/eta)+O(1); but |q| <= (h eta)^m on both parts of E, so D_E(q;d/2) = m log(1/eta)+O(1).

## 6. Attempts to refute (`code_n129_C5_hostile/`, output in `results5.txt`; numerical, no proofs)

- **(5.4), (5.5)** (`capa5.py`, Arb, 2600 bits; 6 types of lists, m <= 9, E = polynomial preimages with 1-4 components, zeros in E, 15 base points). Largest values WITHOUT log C: S|I| = .44m (7500 cases): (5.4) -.0005, (5.5)/m -.0062; S|I| = m: -.0003, -.022; 2m: -.0005, -.077; 4.5m: (5.4) fails (+3.9), (5.5)/m = -.109. So C = 1 seems to be possible up to 2m, and (CAP) agrees with the text.
- **Factor n** (`nofactor.py`, hill climbing over all p, m <= 6): D_E(p;x*)-m log(1/cap E) <= -.009. (A first run showed +.18 for m = 1: the zero of p had moved to a node of the coarse quadrature; with 6000 nodes the value is -.009.)
- **Lemma 5.2** (`lem52.py`, n <= 31): |phi| decreasing in all cases, also for S = m; |phi|/(m! n^{1/2}F) in [e^{-.960}, e^{-.897}] for S = .44m, so C is about 1.07 there.
- **(1.1), (A2), (5.2), Lemma 1.2** (`phase5.py`): (1.1) with error 5e-60; largest |arg Theta|: .0072 (S|J| = .44m), .022 (.64m), .067 (m), allowed pi/2; |(5.2)| <= .033 against B = .784; Lemma 1.2 for Koebe, power and Joukowski type functions: no violation in 20 000 cases.
- **Closing gaps** (`close5.py`, not symmetric, m <= 5): 602 steps with Phi > 1, S|I| = .64m and m: Phi never decreased.
- **Theorem 2.1** (`sec23.py`): Im R_k constant, sum omega_k = S/2; omega_k > 0 and theta_k increasing in all 791 cases with S <= 2m; 4 of 278 negative for S = 3.5m (the zero count fails there). **Theorem 3.1**: difference <= 3e-16.
- Constants: `consts5.py`. Largest r in Theorem 1.4: .6428; in (5.3): .4460.

## 7. Question, novelty, not checked

**Sheet N129.** The text does not enlarge the class of lists for which (T4) is known in a new direction: small spread is Theorem S of line P (small constant, no loss); new are the range, S|I| <= .64 cm with c from Theorem Q, and the proof without symmetry. The capacity statement is a new kind of result on the sheet: it covers sets of measure 0. (T4) for all lists stays open.

**Is Theorem 5.1 new?** As far as a short search shows: yes. I found no inequality for exponential sums with the logarithmic capacity of E and the base |I|/cap E, and none in which E enters through its logarithmic capacity at all. Known are: polynomials (Bernstein-Walsh, Andrievskii), (s,p)-valent functions with another set function and base 6e (Yomdin; Friedland, Yomdin), metric span with an unspecified constant (Friedland, Yomdin 2013), Hausdorff content with a constant that depends on the spread (arXiv:2607.17505). From the theory of (s,p)-valent functions and Theorem Q one would get (5.1) with a larger base; the base |I|/cap E is the point. Goluzin's inequality for moving zeros of exponential sums is from [C], Section 6.

**Not checked:** Theorem Q ([P2]) and Lemmas 3.2-3.4, 3.6 there were read, not audited; Sections 4.1, 4.4, 4.5; the values c = .849 and "close to 1"; the constructor's programs were not run; the papers in F7 were seen as abstracts or arXiv texts only.

## 8. Log

11:10 start (marker file); text, statements, [P2] read, all proofs derived again, skeleton and interim notes; programs written 11:14-11:21 (file times), literature search in between; report written after that and finished at 11:27 PT.
