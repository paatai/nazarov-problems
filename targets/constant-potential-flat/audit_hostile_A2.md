Curated by Paata Ivanisvili

# Hostile audit A2: AD-regular reflectionless measures of higher codimension (N051, N052(b))

Audited file: `constructor_A2.md`, md5 500cd5582128afe04ef65a481adc5351 (version of 22 December 2026, 00:32 PT). Used as verified: `constructor_A.md` (md5 1a49dee919d4feaf073ec4914068af4d, with `AUDIT.md`), called [A], and `targets/riesz-square-function/constructor_A.md` (md5 da2cb93c132a3c7750c1d43b8967b98e, positivity theorem verified 22 December 2026, 00:08 PT), called [Q].
Work: 22 December 2026, 01:01–01:30 PT. No `blind_*` file was opened. Two complete readings; every estimate was derived again. Scripts and their output: `code_audit_A2/`.

## 0. Verdicts

**Overall: VALID WITH FIXES.** All fixes are minor and fully specified in Section 9.

| Claim | Verdict |
|---|---|
| Theorem A (support asymptotically contained in (n+1)-planes) | **VALID** (a corollary of the verified Theorems 1 and 2 of [A]) |
| Theorem B (pinching; uniform reflectionless measures are flat) | **VALID WITH FIXES**: statement and proof are correct; the credit for the main identity has to be added (F1) |
| Theorem C (no compact relatively open pieces with small singular set) | **VALID WITH FIXES**: the main statement and the statement on C^1 components are proved; the last example needs the words "pairwise disjoint" (F2) |
| Theorem D (a)–(e) (good pairs) | **VALID**, given Theorem 2' and formula (5.5) of [Q] |
| Lemmas 2.1, 2.2, 5.1, 5.2, 6.1, 6.2, 7.1, 7.2, 8.1, 8.2, 9.1, 9.2, Proposition 8.3 | **VALID** |

No proof has a gap. The fixes are one missing hypothesis in an example (F2), credits, and references. The case 2 <= n <= d-2 of N051 and N052(b) stays open.

## 1. The maximum principle on spanning surfaces (Section 5; the main new idea)

*Subharmonicity.* D^2 g(z) = |z|^{-n-1} I - (n+1) z⊗z |z|^{-n-3}. For a linear p-plane E, tr_E D^2 g(z) = p|z|^{-n-1} - (n+1)|z_E|^2 |z|^{-n-3}. This is >= 0 for all z if and only if p >= n+1; for p = n+1 it equals (n+1)|z^{E perp}|^2 |z|^{-n-3}. So dimension n+1 is right and is the smallest possible one. For n <= d-2 the function |z|^{-n-1} is locally integrable, the sphere terms are O(q^{d-1-n}) -> 0, and D^2 g is the distributional Hessian. For n = d-1 there is a positive point mass. At infinity D^2 g(x-y) = O(|y|^{-n-1}), which is integrable for growth n. So Lemma 5.1 holds **everywhere in R^d, also on the support G**.

*Existence.* A cycle mod 2 of dimension m >= 1 with compact support and finite mass bounds a chain of finite mass with compact support (isoperimetric inequality, Fleming (7.6), a consequence of the deformation theorem). A minimizing sequence can be projected to the convex hull of the cycle (this does not increase mass), it is compact (Fleming (7.5)), and mass is lower semicontinuous. So the minimizer exists and lies in the convex hull. It is rectifiable (Fleming (10.1)) with multiplicity one, and comparison with deformations that fix a neighbourhood of the cycle shows that its varifold is stationary off the support of the cycle.

*Regularity.* No regularity of the minimizer is used. Used are only: stationarity off spt(boundary) (Lemma 5.2), and density >= 1 on the support (in 8.2(c)). The second fact holds because the density of a stationary varifold is upper semicontinuous and is 1 almost everywhere for a multiplicity-one rectifiable set.

*Boundary behaviour.* The test field in Lemma 5.2 is psi(w) grad w with psi = 0 on (-infty,m], m > max_Gamma w; it vanishes in a neighbourhood of Gamma. So nothing about the boundary is needed. Gamma may be any compact set, and T may be non-orientable (chains mod 2).

*The minimizer touches or crosses the support.* This is harmless: the mollified potential u_e is smooth with tr_E D^2 u_e >= 0 everywhere, also on G. The contradiction in Theorem C is taken at points of spt Sigma that are **not** in G. They exist: x_1 lies in spt(d Sigma), so Sigma has positive mass in every ball about x_1; Sigma is rectifiable of dimension n+1 and H^{n+1}(G) = 0, so this mass is not carried by G.

*Strictness.* Lemma 2.2 gives u >= c + p_0 dist(.,G) near a regular point in all normal directions. This strict inequality is essential. Example: for the uniform measure on S^2 in R^3, considered in R^4, u is constant on the 3-ball that spans S^2, so "u <= c on Sigma" alone gives nothing. (That measure is not reflectionless; its normal force is not zero.)

*Theorem C.* H^n(Z cap S) = 0, so Z has a regular point x_1. Z' = Z cap Z_c is relatively open; near its points it is a C^1 manifold without boundary; closure(Z') minus Z' lies in Z cap S, a closed set of H^{n-1}-measure 0. So d[[Z']] is a flat (n-1)-chain supported in an H^{n-1}-null set, and it vanishes (White 1999, Theorem 3.1; for n = 1 the hypothesis says that Z cap S is empty). The rest is as above. **VALID.** A compact C^1 submanifold that is relatively open in G has no singular points, so the statement on components follows. For the unions {0} cup U_j lambda^j T the argument needs that T is relatively open in the union; see F2.

## 2. Potentials and regular points (Section 2)

- **Lemma 2.1.** g(x-y) = g(y) - K(y).x + O(|x|^2|y|^{-n-1}), so the integral converges. (2.1) does not depend on N: the pairs with |x| < N <= |z| < N' add int X.int_{N<=|z|<N'} K(x-z), and F_{N'}-F_N removes the same term. For int f dmu = 0 the left side of (2.1) with X = f e is -e.<R(f mu),1> = 0; so it is A.int X dmu for a vector A. Constants depend only on the class. Convergence of A_k follows by testing with one X with int X dmu != 0. Scaling and rigid motions (also reflections) are correct, since (2.1) fixes the linear part. The flat case is a direct computation.
- **Lemma 2.2.** I checked that A.2.5, A.2.6, A.3.2 of [A] are proved there for every n < d, not only for n = d-1. The excess decays like q^{1/2} at all points of a ball, which gives tangent planes with Hölder exponent 1/2 and a graph of class C^{1,1/2}. A hole would give a blow-up in an n-plane that misses an open half of it, against A.2.5. Constancy of u on the graph: u(y)-u(x) = o(|y-x|) uniformly. The lower bound for u is a compactness statement at the scale dist(y,G), valid in all codimensions, because the limit potential is c a_n dist(.,L). The part of the graph in a ball about a point of the graph is star-shaped in the parameter domain, so it is connected.
- **Consequences.** S is closed; limits of singular points are singular; near regular points of the limit the supports converge in C^1 with multiplicity one. Correct. By the lemma S is exactly the set of points near which G is not an n-dimensional C^1 submanifold; this is the best definition for the sheets.

## 3. Theorem A (Section 3)

If G lies in an (n+1)-plane H, the class condition and the reflectionless condition are intrinsic in H, and mu is a codimension-one measure in H; Theorem 1 of [A] applies. In the asymptotic statement the planes R_k^{-1}H_{k,i} stay at bounded distance from 0 because the supports have points in fixed shells; the limit support lies in a plane H, hence is flat; upper semicontinuity of int_{B_1} dist(.,P)^2 on closed balls contradicts E_k(0,R_k) >= eps/2. The choice of i with R_{k,i} >= R_k' is possible since R_{k,i} -> infty. **VALID**, for all 1 <= n < d; trivial for n = d-1.

## 4. Theorem B (Section 4)

(4.1) is correct (n+1 second derivatives, rho^2 - |(x-y)_T|^2 - s^2 = |(x-y)^{T perp}|^2). On G, d_s U = C_1 because the distribution of |x-y| under mu is c n t^{n-1}dt. So U(.,s) is constant on G near x_0, and the formula Delta_G = tr_T D^2 + H.grad gives (n+1) int |(x_0-y)^{T perp}|^2 rho^{-n-3} dmu = -H.grad_x U(x_0,s). The right side tends to 0: by scaling it is the horizontal gradient at (0,1) for mu_{x_0,s}, which converges to a flat measure. Monotone convergence finishes the proof. The reflectionless condition enters exactly in this limit. The pinching statement follows by compactness and Theorem 2 of [A]; kappa depends only on (d,n) because one may normalize c_0 = 1. **VALID**, for all 1 <= n < d.

*The black box* (Kirchheim–Preiss 2002, Theorem 1.4): the support of a uniformly distributed measure is a real analytic variety. Used only to find one point near which G is a C^2 submanifold. Correct.

*Not vacuous.* For n = 1, 2 all n-uniform measures are flat (Preiss), and Theorem B follows from Theorem 2 of [A]. For n >= 3 there are non-flat n-uniform measures (Kowalski–Preiss cone; Dali Nimer in higher codimension). Test on the cone x_4^2 = x_1^2+x_2^2+x_3^2: d_sU = pi^2 at all tested points, and both sides of the identity agree and are not zero. So this cone has a non-zero normal force and is not reflectionless.

*Credit.* The identity is not new; see F1.

## 5. The monotonicity identity (Section 6)

- (6.0) agrees with (5.2) and 4.4 of [Q]. E_F converges absolutely and is continuous for weak convergence in the class: near the diagonal the integrand is <= C|F'| |x|^{-n-1}|x-z|^{1-n}, and for |t| >= 1 the factor e^{-|t|} gives tails that are uniformly small.
- **Lemma 6.1.** B = 2A - b, b antisymmetric, X = fK. The restriction to D is symmetric. The limits s -> 0, q_0 -> 0 are harmless (f vanishes near 0). For N -> infty: int_{|z|<N}[g(x-z)-g(z)] = u(x)-u(0)-x.V_N+O(1/N), and (2.1) gives -V_N.int X. The two terms with V_N cancel because K(x) = x|x|^{-n-1}. Signs correct.
- **(6.2).** hh' = (h^2+h'^2)/2-(h-h')^2/2 and (6.0) give the error O(sum_j sup|h'|^2) = O(1/L). Correct.
- **Use of the positivity theorem.** It is applied to the finite measure h(log|.-y|)mu, which has growth n and support away from y; this is inside the hypotheses of Theorem 2' and (5.5) of [Q]. Admissible psi: for l != 1 the multiplier vanishes at frequency 0, hence the moment condition. The exceptional case (equality in the criterion) does not occur for integers.
- **Lemma 6.2.** The square function of h mu agrees with that of mu at the scales where h = 1; Fatou at the blow-up scales gives V^psi_r mu'(0) = 0 for all r and all admissible psi; this determines the angular moments: 0 for l = 1, a t^{n-1}dt for l != 1. So mu' is conical. Correct.

## 6. Conical measures; D(a)–(c) (Section 7)

- **Lemma 7.1.** u(lambda x) = lambda u(x) by uniqueness of the potential. The blow-up at w in G, |w| = 1, is invariant under translation and reflection in the direction w, so its potential does not depend on that coordinate; on the other hand its derivative in the direction w is u(w)-u(0). So u = u(0) on G. The logarithmic term in the scaling of u forces int w dsigma = 0. Correct for all pairs.
- **Lemma 7.2.** J converges absolutely (sigma has growth n-1). W_q(x) = q W_1(x/q) and the derivative in q at q = 1 give int_{|z|>1} A(x,z) dmu(z) = (n-1)|x|^{-n-1}k(x); in the same way int_{|x|<1} A(z,x) dmu(x) = -(n-1)|z|^{-n-1}k(z). The sum and the substitution t = 1/s give J = (n-1) int (u(w)-u(0)) dsigma(w). Both shell signs are correct; confirmed numerically on cones for which J is not zero.
- **D(a).** By 7.1 u is constant on G, so the first term of (6.2) vanishes at every y in G. By 6.2 the blow-ups at y are conical, so E_{F_a} -> 0 as a -> -infty by 7.2; the blow-down at y is mu itself, so E_{F^b} -> 0. Hence limsup Q_y <= C/L for every L, the square function at y is 0, and mu is conical about every y in G. So G contains the line through any two of its points; it is an n-plane. **VALID.**
- **(7.1).** The points y', y'' exist by porosity (n < d); the comparison of the kernels is standard. Correct.
- **D(b).** With a near-minimum y of u-l on G: u(x)-u(y) >= b.(x-y)-1. The linear term is controlled by (7.1) (layers of h^2), the constant by int_{|x-y|>=1/e}|x-y|^{-n-1}dmu < infty. So the blow-downs at y are conical, hence flat, and Theorem 2 of [A] applies. **VALID.**
- **D(c).** Second statement: the same at small scales; |x-y|^{1+g-n-1} is integrable at y. First statement: after symmetrization the integrand is <= C|x-y|^{1-n}; Q_y >= 0 and Fatou. **VALID.** (mu(S) = 0 is not new; see F4.)

## 7. Large pieces; D(d), D(e) (Sections 8 and 9)

- **Lemma 8.1.** Uses mu(S) = 0: the mass of Z_i near S is uniformly small, so both inequalities for H^n and the flat convergence hold. Correct.
- **Lemma 8.2.** (a) The slice at some q_2 in (3K/4,K) has mass <= 8k_1K^{n-1}; its filling P has mass <= C k_1^{n/(n-1)}K^n and stays within K/4 of the sphere, by the lower density bound for minimizers; so Gamma = [[Z]] in B_{K/2}. n-1 >= 1 is used. (b) The differential inequality is right (m is nondecreasing, so a singular part of m' has the right sign). If the claim fails at q, then the density jumps to b_1 at 2q, and by iteration to a scale in (K/4,K/2], against the total mass C k_1^{(n+1)/n}K^{n+1}. (c) w = psi(u_e) vanishes near spt Gamma cap B_{K/2}; so the field zeta(y)(y-x)w is admissible in the first variation although Sigma has a boundary there, and rho^{-n-1} int_{B(x,rho)} w d||Sigma|| is nondecreasing. Points of spt Gamma have w = 0, all other points of the support have density >= 1. The factor 1/4 per halving gives sup_{B_2}u^+ <= CM/K. (d) The limit K -> infty is taken with fixed k_1; the contradiction is the one of Theorem C. Correct.
- **Proposition 8.3.** The largest q_1 exists (H^n(Z_c cap B(y,q)) is right-continuous for closed balls). Order of constants: tau, then k_1 <= tau, then K = K(k_1), then eta by compactness, kappa = k_1K^{-n}. The set S_i' is covered by finitely many balls with sum r_j^{n-1} -> 0; cutting them out costs boundary mass C sum r_j^{n-1} and mass C sum r_j^n. So d[[Z]] = 0 in the limit. Correct.
- **Lemma 9.1.** Both compactness steps use mu(S) = 0 or D(c) for the limit measure, which is in the class. In the second step the decay in Lemma 2.2 gives E(x',q) < eps_1 for all small q near a regular point of the limit; this is what is needed when q' = 1/i. Correct.
- **Lemma 9.2.** L > 2M/c_2 makes the levels c_j strictly increasing; the disjoint pieces Z_{c_j} all have measure >= kappa r^n in B(y,r). Correct.
- **D(d).** S is empty: if H^{n-1}(S_{c*}) > 0 for some c*, take a density point y of S_{c*} for the locally finite measure H^{n-1} restricted to S (Mattila, Theorem 6.2(2)); the sets S_c, c < u(y), are disjoint from S_{c*} and have small content near y, against 9.2. Then every level piece has measure >= kappa r^n in large balls, with one kappa; so u takes finitely many values on G, and D(b) with a constant l applies. **VALID.**
- **D(e).** d[[{u < c}]] is supported in S_c, which is H^{n-1}-null for a.e. c (Eilenberg; H^n(S) = 0). Mass limits give d[[Z_c]] = 0 for every c, and this is the only property of S_c that 8.3 uses. **VALID.**

## 8. Black boxes, special cases, numerical checks

| Black box | Checked |
|---|---|
| Theorems 1, 2, Corollary 2.5, Lemmas 2.6, 3.2 of [A] | verified target; 2.5, 2.6, 3.2 and Theorem 2 are stated and proved there for all n < d. Lemma 4.1 of [A] is stated for n = d-1; the parts used in Lemma 2.2 do not depend on this, I checked them for all n |
| Theorem 2', (5.5) of [Q] | verified target; hypotheses fit; the list of good pairs confirmed by an independent computation (below) |
| Kirchheim–Preiss, Theorem 1.4 | statement in the source fits |
| Fleming 1966, (7.5), (7.6), (10.1); White 1999, Theorem 3.1 | statements in the sources fit (coefficients mod 2) |
| Monotonicity formula with a subharmonic weight; Eilenberg; Mattila 6.2(2) | standard; used correctly |

*Trivial and extreme cases.* n = d-1: Theorems A–D are contained in Theorem 1 of [A]. n = 1: outside the two problems. The whole support is never compact, because the lower bound holds for all r; Theorem C concerns compact pieces in the presence of an arbitrary rest of the support. For all pairs the class contains the flat measures, and no statement excludes them: S is empty, u is constant on G, Q_y = 0.

*Numerical checks* (`code_audit_A2/`):
1. `check_identities.py`: trace formula for five pairs; algebra of Lemma 6.1 for random discrete measures, error <= 3e-14.
2. `check_cones.py`: Lemma 7.2 on cones over torus curves in S^3: J/|link| = (n-1)(u(w)-u(0)) to 5 digits for four cones, with values between 2.8 and 14.7, so the signs are tested. The Kowalski–Preiss cone: see Section 4.
3. `check_maxprinciple.py`: u < u(boundary) inside the cone over S^p x S^p (a stationary surface), p = 1, 2, 3; zero mean and nonnegative multiplier for flat measures.
4. `check_good_pairs.py`: the multipliers of the form B computed by quadrature from the kernel, independently of the formulas in [Q]. The sign of the decisive second moment agrees with the list of good pairs for **all** pairs 2 <= n < d <= 17 (no disagreement); for 15 good pairs no negative multiplier was found (l <= 14, frequencies up to 12, error about 10^{-5}); for the pairs (4,16), (6,12), (5,13), which are not good, clearly negative values occur at l = 0.
5. `check_uniform_identity.py`: relation of 4.1 to the identity of Engelstein and Guillén-Mola (F1), exact in s and r for n = 1,...,6, and a numerical test on the Kowalski–Preiss cone.

Section 10 of the audited file contains no claims; items 1–3 are plausible (I checked the second-variation remark in item 2), item 4 was not checked and is not used.

## 9. Required fixes (all minor and fully specified)

- **F1 (credit, Theorem B).** For n-uniform measures the identity of 4.1 is an integrated form of the "key equality" of M. Engelstein and I. Guillén-Mola, *Unique continuation for locally uniformly distributed measures*, J. Geom. Anal. 35 (2025), no. 5, article 141 (DOI 10.1007/s12220-025-01978-6, arXiv:2501.13869), Lemma 3.1: int_{B(x_0,r)} |(y-x_0)^{perp}|^2 dmu = (1/2) H.int_{B(x_0,r)} (r^2-|y-x_0|^2)(y-x_0) dmu. Multiply by (n+3)r(r^2+s^2)^{-(n+5)/2} and integrate over r > 0; the result is 4.1, except that the gradient of the potential is normalized at infinity in a different way. (Both identities hold, so the constant vector that is the difference of the two normalizations is orthogonal to H and does not matter.) Their Theorem 1.1 (a locally uniform measure whose support has mean curvature 0 at one point has a plane as component) has the same mechanism. Cite it, and say that the flatness of uniform reflectionless measures is a short consequence of this identity.
- **F2 (Theorem C, last example).** Add the hypothesis: "if the sets lambda^j T, j in Z, are pairwise disjoint". Then T is compact and relatively open in the union. Without it (for example if T meets lambda T) Theorem C does not apply to T. The examples in Section 10, item 4, lie on spheres and satisfy the hypothesis.
- **F3 (credit, Section 5).** That |x-p|^{1-n} is superharmonic (log|x-p| subharmonic for n = 1) on minimal submanifolds of dimension n+1 is classical: E. F. Beckenbach and T. Radó, Trans. Amer. Math. Soc. 35 (1933), 648–661 (surfaces in R^3); J. Choe, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 17 (1990), 583–593, Lemma 2 (all dimensions, in R^d); J. Choe and R. Gulliver, Manuscripta Math. 77 (1992), 169–189, Lemma 6 (space forms). For functions with nonnegative trace of the Hessian on all p-planes: F. R. Harvey and H. B. Lawson, Indiana Univ. Math. J. 62 (2013), 149–169. New is only the use for reflectionless measures.
- **F4 (D(c), first statement).** mu(S) = 0 is not new. It follows from uniform rectifiability, because the Riesz transform of a reflectionless AD-regular measure is bounded on L^2(mu) (Jaye–Nazarov, arXiv:1409.8556, Lemma 7.1, and the T(1) theorem): for good pairs from Theorem 5(a) of [Q], and for all pairs from the unrefereed preprint DOI 10.83295/x64v-efgw (problem N046) for 2 <= n <= d-2 and from Nazarov–Tolsa–Volberg for n = d-1. The proof in the file is self-contained and may stay.
- **F5 (references for the facts on chains).** (P1), (P3): W. H. Fleming, *Flat chains over a finite coefficient group*, Trans. Amer. Math. Soc. 121 (1966), 160–186, (7.5), (7.6), (10.1). (P2): B. White, *The deformation theorem for flat chains*, Acta Math. 183 (1999), 255–271, Theorem 3.1. Uniform measures: B. Kirchheim and D. Preiss, Math. Scand. 90 (2002), 152–160, Theorem 1.4.
- **F6 (status of Theorem A).** Say that it is a corollary of Theorems 1 and 2 of [A]. Together with the half-space theorem (N052, item (4)) it gives: if mu is not flat, then the closed convex hull of its support is an affine subspace of dimension at least n+2.
- **F7 (range).** Every headline that uses Theorem D must contain "good pairs" (all n if d <= 11; all d if min(n,d-n) <= 3). For the other pairs only Theorems A, B, C are proved.

## 10. Novelty: what exactly is new for N051 and N052(b)

Searched: arXiv (all papers with "reflectionless measure(s)"; Riesz transforms with uniform, symmetric, conical measures; uniform measures and mean curvature; Riesz potentials and minimal submanifolds), the web, and the texts of Jaye–Nazarov I, II, Prat–Tolsa 2015, Tolsa 2025 and 2026 (ICM), Chen–Liu–Liu 2026, the preprint of N046, Tolsa 2015 on uniform measures. No statement of Theorems A–D was found in them. Nazarov, Tolsa and Volberg (arXiv:1212.5229, Section 1) name the missing maximum principle in codimension > 1 as the obstacle for their method; they mean a maximum principle for the vector field R mu. The preprint of N046 quotes this and uses no maximum principle. The one used here is for the scalar potential, on (n+1)-dimensional minimal surfaces.

Compared with the sheets (which have: codimension one; one flat blow-down is enough; the half-space theorem) new for 2 <= n <= d-2 are:
1. **All pairs.** Flatness if the support lies, also only asymptotically along one sequence of scales, in (n+1)-planes. New, but a corollary.
2. **All pairs.** The pinching theorem, and flatness of all n-uniform reflectionless measures. New as far as I can tell; the identity behind it is known (F1).
3. **All pairs.** No nonempty compact relatively open piece Z of the support with H^{n-1}(Z cap S) = 0. New as far as I can tell; I know of no earlier use of a maximum principle for this problem in higher codimension.
4. **Good pairs** (among them all pairs with d <= 11). Conical measures are flat; measures whose potential is bounded below by an affine function on the support are flat; measures with H^{n-1}(S cap B) < infty for all balls B are flat, in particular all C^1 submanifolds. New as far as I can tell. Points where u|_G has a local minimum are regular (D(c), second statement): new.

Neither problem is solved. The status "partial" stays.

## 11. Accepted wording for the sheets N051 and N052

> Let 1 <= n < d, let mu != 0 be an n-AD-regular measure on R^d that is reflectionless for the n-Riesz transform, let G be its support, and let S be the closed set of all points of G near which G is not an n-dimensional C^1 submanifold.
>
> (i) If G lies in an (n+1)-dimensional affine subspace, then mu is flat. More generally there is eps > 0, depending only on d, n and the regularity constants, such that mu is flat if for one x_0 in G, a sequence R_i -> infty and (n+1)-planes H_i: dist(y,H_i) <= eps|y-x_0| for all y in G with eps R_i <= |y-x_0| <= R_i/eps. So for a non-flat mu the closed convex hull of G is an affine subspace of dimension at least n+2.
>
> (ii) There is kappa = kappa(d,n) > 0 such that mu is flat if c_0 r^n <= mu(B(x,r)) <= (1+kappa)c_0 r^n for some c_0 > 0 and all x in G, r > 0. In particular every n-uniform reflectionless measure is flat.
>
> (iii) G has no nonempty compact relatively open subset Z with H^{n-1}(Z cap S) = 0. In particular no compact n-dimensional C^1 submanifold is a relatively open subset of G.
>
> (iv) Let n >= 2, and let d <= 11 or min(n,d-n) <= 3. Then mu is flat in each of the following cases: mu is conical, that is mu(lambda A) = lambda^n mu(A) for all lambda > 0; the potential of mu (the Lipschitz function u on R^d whose gradient off G is the Riesz transform of mu, renormalized at infinity so that it vanishes on G in the weak sense) is bounded below on G by an affine function; H^{n-1}(S cap B) < infty for every ball B, in particular if G is an n-dimensional C^1 submanifold.
>
> *Open:* 2 <= n <= d-2. If d <= 11 or min(n,d-n) <= 3, a measure that is not flat must have H^{n-1}(S cap B) = infty for some ball B. For the other pairs only (i)–(iii) are known.

Suggested sentence on credit: "The proof of (ii) uses, in integrated form, an identity of Engelstein and Guillén-Mola for uniform measures. The proof of (iii) uses that log|x-p| (n = 1) and -|x-p|^{1-n} (n >= 2) are subharmonic on (n+1)-dimensional minimal surfaces, which is classical (Beckenbach–Radó, Choe)."

## 12. Remark of the auditor (optional, not part of the audited claims)

Section 8 uses good pairs only through mu(S) = 0. With F4 this holds for all pairs (for 2 <= n <= d-2 by an unrefereed preprint). So Lemma 8.2 and Proposition 8.3 hold for all pairs, and if S is empty, then u takes only finitely many values on G, for all pairs. Every blow-down then has a potential that is constant on its support. So for the flatness of measures with empty S in pairs that are not good only the following is missing: a reflectionless AD-regular measure whose potential is constant on the support is flat.
