Curated by Paata Ivanisvili

# N105, paper `paper/dilation-transport`, version 5: second hostile audit of the new parts

Text audited: `paper/dilation-transport/main.tex`, md5 cbb6b07102099aa45d44afae49049a4a (49 pp.). Only the new parts: Section 13 (pp. 37-48), abstract, end of Section 1.6, Sections 1.8, 1.9, Problem 12.1, four references.
Not read (rule 5): the first auditor's report, `audit_hostile_A.md`, `blind_reconstruction_A.md`, `AUDIT.md`.

## 0. Verdict

**ACCEPT WITH FIXES.** No fatal issue, no major issue. Every statement and every proof of Section 13 is correct as printed (Theorems 13.1, 13.4, Corollaries 13.2, 13.3, 13.5, 13.6, Lemmas 13.7-13.14, Propositions 13.17, 13.18, Remarks 13.15, 13.16, 13.19, 13.20). The fixes are about sentences outside the proofs:

- Issue 1 (minor, must be fixed): two sentences of the abstract lost a qualification that version 4 or the body of the paper has; as they stand they are false if they are read literally.
- Issue 2 (minor): "the strictly convex extremal cases" are three classes of examples, not all cases.
- Issue 3 (minor): the pairs of N are the outer parts of the localization needles, not these needles.
- Issue 4 (minor): two meanings of "needle" in Problem 12.1.
- Issues 5-7 (cosmetic).

## 1. Table: place - what was checked - result

| Place | What was checked | Result |
|---|---|---|
| 13.3, (E+), (E0), (E-) | existence of l, integrability of the densities, kappa-concavity (alpha' = kappa/(1-n kappa), Borell), degenerate cases (p in the interior, p on the boundary, p a corner, unbounded K, n = 2) | correct; but the list is not complete (issue 2), and N consists of the outer parts of the rays (issue 3) |
| Lemma 13.13(a), (b) | convexity and closedness of h; equality in the chord inequality for each of the three cases; j discontinuous at p | correct; own derivation 3.2 |
| Lemma 13.13(c) | bijection, Borel inverse, the ray leaves K after z | correct |
| Lemma 13.13(d), (e) | common formula mu(h <= lambda) = M_kappa(u,1;1-lambda), sigma > 0 on open sets, pi-system argument | correct; own computation in coordinates 3.1, numerical test for kappa = 1/3 with p on the boundary and for kappa = -1/2 |
| Lemma 13.14 | equality only on N; end points; continuity of g on (0,1) | correct; attack with 180,000 pairs (t3_pairs.py) |
| Theorem 13.4(c) | superposition with value 1-b; slackness; uniqueness of nu_0 and m; supp m | correct; own derivation 3.3 |
| Theorem 13.4(a), (b) | closure, use of Theorem 13.1, step from F_gamma to supp gamma for unbounded K | correct; own argument 3.3 |
| Corollaries 13.5, 13.6 | measure of the set, continuity, examples for the three signs of kappa, l > 0 on the ball | correct; K not introduced (issue 5) |
| 13.4 (a)-(e), end of 1.6, 1.8, 1.9 | every claim about proofs | correct and careful; "So" in (a) (issue 7); class of pairs (issue 2) |
| Abstract | all new sentences | two sentences say more than is proved, literally read they are false (issue 1); issues 2, 3 |
| Problem 12.1 | two meanings of "needle"; nothing claimed about proofs | issue 4 |
| Remark 13.15 | compactness argument, boundedness of K without A_0, r_k -> 1-delta, continuity of h at the limit points (E+) | correct; tested on a disc with p on the boundary |
| Remark 13.16(a), (b) | T Borel and measure preserving, support contains N, the inequality for every x in C and all z, t_0 < 1-delta(1-s) | correct; tested; wording issue 6 |
| Proposition 13.17 | all constants, choice of l by continuity, marginals of gamma, zeta <= q mu on F, V(x) in F and in K, disjointness of S_i + a_i, the four closed families, (A), (B1)-(B3), value, density beta, symmetric case | correct; linear program gives k_1 and k_2 exactly; supplement 3.6 |
| Proposition 13.18 | support, varpi' > 0, both bounds, polar coordinates, last formula, remark on smaller kappa | correct |
| Remark 13.19 | needles inside K, Jacobian, monotonicity of g, value | correct (coordinates: optional addition (iv)) |
| Remark 13.20 | T_0 pushes mu_C to mu, triangular, gradient of a convex function, potential, Prop. 11.5(b) (no moment condition needed) | correct |
| Theorem 13.1, Lemma 13.7 | identity (13.5); only C in A and Borel measurability are used | correct |
| Lemma 13.8 | constant 5 sqrt(eps): middle part 2, each side 1/2+1/2+1/2 | correct; own proof with 3.8 (3.5); in 4000 random cases the ratio was at most 0.65 |
| Lemma 13.9 | (b) uniform in tau and J; (c) for atoms and for mass on the boundary | correct |
| Lemma 13.10 | no loss at the diagonal and at infinity | correct |
| Lemma 13.11 | sublinearity, (13.7), sign of the functional, Riesz, total mass | correct; own proof by another method (3.4) |
| Lemma 13.12 | closedness, use of [BN, p. 57] (source opened) | correct |
| Corollaries 13.2, 13.3; text after them | Borel sets against closed sets; needles of Monge's plan on rays; mass (b-mu(C))/(1-delta) | correct |
| Quoted theorems | [AHKM, Section 2] (nu* = tau* from [Kellerer, Cor. 2.18]), [AS, Theorem 1.3], [Tsu24] opened; data of the four references compared with Crossref | correct |
| Changes from version 4 | git diff | only the listed places; no other text changed |

Order of the constants. Theorem 13.1: f, eta, d, then eps (rho_eps <= eta delta d), then tau. Lemma 13.9(b): h, then eps. Theorem 13.4(c): M, then t -> 0. Prop. 13.17: delta; c, k_1, k_2, R; L; l; u, b, q; eta; S_i, F, N_0, V, zeta, xi; gamma. Prop. 13.18: s, eta < arccos s. Remark 13.19: a, then eps. All consistent.

## 2. Issues

No fatal and no major issue. All proofs of Section 13 are correct as printed. Issues 1-3 are about sentences that say more than the theorems prove; issue 4 is about a word with two meanings; issues 5-7 are cosmetic. All replacements below were applied together to a copy of `main.tex` and compiled (49 pages, no errors, no undefined references, no overfull or underfull boxes, all 211 label numbers unchanged, abstract 1916 characters).

**Issue 1 (minor; must be fixed). Abstract: "it is true for Monge's map for the cost |x-y|".** Version 4 had the words "the optimal map for the cost |x-y| that is monotone on transport rays"; version 5 dropped them. The cost |x-y| has many optimal maps, and the abstract does not say that a special one is meant. For other optimal maps the implication is false; an explicit example (derivation 3.8, test t2_other_optimal_map.py) is an optimal map in the pair (E0) for which the information (1.9) holds for all x in C and mu(A) = e^{-delta a - eta} < e^{-delta a} = phi(mu(C)). The body of the paper is correct (Section 1.6 defines the map). In the same abstract the sentence "This does not exclude a proof that never mentions needles; whether there is one for n >= 2 remains open" lost the words "by transference plans" (Section 1.6, Section 13.4(a) and Problem 12.1 have them). Without them it is literally false: Fradelizi's proof of the sharp inequality in R^n ([Fra]; localization by extreme points, without bisection) does not contain the word "needle" at all (checked in the arXiv and in the published version). The open question is about transference plans. Complete new abstract (it contains the fix of issue 2, too):
```latex
For a Borel subset $A$ of a convex set $K$ and $\delta\in(0,1)$, let $A_\delta$ be the set of points $x\in A$ such that $A$ occupies at least the proportion $1-\delta$ of every segment in $K$ that contains $x$. Bobkov and Nazarov proved the sharp dilation inequality $\mu(A)\ge(\delta\mu(A_\delta)^\kappa+1-\delta)^{1/\kappa}$ for $\kappa$-concave probability measures $\mu$, $-\infty<\kappa\le1$, by localization, and remarked that it is unknown whether sharp inequalities can be reached by suitable transference plans, even in dimension one. In such an argument a map $T$ pushes the normalized restriction of $\mu$ to a set $C\subset A_\delta$ forward to $\mu$, and one uses the density of $A$ on the segments between $x\in C$ and $T(x)$. Suppose that $A\supset C$ has density at least $1-\delta$ on all initial pieces $[x,y]$ of these segments. Does this imply the sharp inequality with $\mu(C)$ in place of $\mu(A_\delta)$? In dimension one we prove this for the increasing map. For $n\ge2$ it is false for the Knothe map and for the Brenier map, already for the uniform measure on a cube, but it is true for Monge's map, the optimal map for the cost $|x-y|$ that is monotone on transport rays. The proof decomposes $\mu$ into these rays, which are Klartag's needles, so it is also a localization argument. For families of segments that start in $C$ we prove a duality: a closed family suffices for the sharp bound if and only if it carries a superposition of needles, possibly crossing, of small enough cost. In strictly convex model cases every sufficient family contains, up to closure, the needles of localization. This does not exclude a proof by transference plans that never mentions needles; whether there is one for $n\ge2$ remains open. On the line the density on whole segments, as used by Bobkov, does not suffice. We also give a second proof on the line, by increasing maps from an extremal measure.
```

**Issue 2 (minor). "The strictly convex extremal cases" are three classes of examples and not all cases.** The abstract, Section 1.6, the introduction and the title of Section 13 and Problem 12.1 speak of "the" strictly convex extremal cases. Theorem 13.4 is proved for the classes (E+), (E0), (E-) of Section 13.3. There are other strictly convex pairs with equality in (1.4): for example (E0) with the density c e^{t+chi(y)}, chi concave and not affine, or with D = R^{n-1} and psi = |y|^2 (derivation 3.7). Theorem 13.4 is true for them, with the same proof, but the paper does not say so, and it does not claim or prove a description of all pairs with equality. Fix: abstract as above, and the following texts.

Section 1.6. Replace
```latex
In the extremal pairs $(\mu,C)$ that are strictly convex, the needles are those of localization, and the support of every sufficient plan contains all of them (Theorem~\ref{thm:forced}).
```
by
```latex
We also consider three classes of strictly convex extremal pairs $(\mu,C)$, for $\kappa>0$, $\kappa=0$ and $\kappa<0$ (\S\ref{sec:seg-extremal}). There the needles are the parts outside $C$ of the needles of localization, and the support of every sufficient plan contains all of them (Theorem~\ref{thm:forced}).
```

Title of Section 13. Replace
```latex
A duality, and forced needles in the strictly convex extremal cases}\label{sec:segments}
```
by
```latex
A duality, and forced needles in strictly convex extremal cases}\label{sec:segments}
```

Introduction of Section 13. Replace
```latex
In the strictly convex cases of equality in \eqref{eq:main} every sufficient family contains, up to closure, the needles of the localization method (Theorem~\ref{thm:forced}).
```
by
```latex
For three classes of strictly convex cases of equality in \eqref{eq:main} every sufficient family contains, up to closure, the needles of the localization method (Theorem~\ref{thm:forced}; the exact meaning is explained in \S\ref{sec:seg-extremal}).
```

Title of Section 13.3. Replace
```latex
\subsection{The strictly convex extremal pairs}\label{sec:seg-extremal}
```
by
```latex
\subsection{Three classes of strictly convex extremal pairs}\label{sec:seg-extremal}
```

Section 13.3, after the list: see the text in issue 3 (its second paragraph).

(All texts of issues 1-7 are in `n105_code_audit2/apply_fixes.py`, which applies them to a copy of `main.tex`.)

**Issue 3 (minor). The pairs of N are not the needles of localization, but their parts outside C.** The needles of Section 11 are the whole transport rays (intersections of K with the rays from p, with the vertical lines, with the rays from 0). The pairs of N are the pieces [x_omega, z_omega] from the boundary of C to the end of the ray. Read literally, "every sufficient family contains, up to closure, the needles of localization" (abstract, introduction of Section 13) is false: by Theorem 13.4(a) the family N itself is sufficient, and it does not contain, for example, the pairs (p,e) in (E+) with p in the interior; in (E0) and (E-) the rays are not even pairs of C x K. One sentence in Section 13.3 fixes this for all places. Replace
```latex
These are the transport rays of Monge's map from $\mu_C$ to $\mu$ (Remark~\ref{rem:seg-samemap}), so they are the needles of the localization argument of \S\ref{sec:monge}.
```
by
```latex
The intersections of $K$ with these rays and lines are the transport rays of Monge's map from $\mu_C$ to $\mu$ (Remark~\ref{rem:seg-samemap}), that is, the needles of the localization argument of \S\ref{sec:monge}. So the segments of $\cN$ are the parts of these needles outside $C$, together with their initial points in $C$; for short we call them the needles of localization, too.

The list (E$_+$), (E$_0$), (E$_-$) does not contain all strictly convex pairs with equality in \eqref{eq:main}, and we do not determine all of them. For example, in (E$_0$) the density $c\,e^{t+\chi(y)}$ with a continuous concave function $\chi$ on $D$ is possible as well. Theorem~\ref{thm:forced} and its proof remain true for such a pair, because the density enters only through its concavity and through \eqref{eq:seg-product}.
```

**Issue 4 (minor). Problem 12.1: "needles" in two meanings.** The question asks for a proof "that does not decompose mu into needles" (disjoint needles that carry kappa-concave measures); then "a superposition of needles" and "a proof by needles" have the wider meaning of Section 13.1 (they may cross, no concavity), which is defined only in the next section. Also "up to closure" and "the support of" are missing. Replace
```latex
By Corollary~\ref{cor:seg-plans} the segments of every plan that is sufficient for all closed sets $A$ carry a superposition of needles, so for such a plan there is also a proof by needles; and in the strictly convex extremal pairs the plan contains the needles of localization (Theorem~\ref{thm:forced}).
```
by
```latex
By Corollary~\ref{cor:seg-plans} the segments of every plan that is sufficient for all closed sets $A$ carry, up to closure, a superposition of needles in the wider sense of \S\ref{sec:seg-setting} (they may cross), so for such a plan the bound also follows by integration over these needles; and in the strictly convex extremal pairs of \S\ref{sec:seg-extremal} the support of the plan contains the needles of localization (Theorem~\ref{thm:forced}).
```

**Issue 5 (cosmetic). Corollary 13.6** uses K without introducing it. Replace
```latex
There are a $\kappa$-concave probability measure $\mu$ on $\R^n$ with a density and a closed set $C$ with $\mu(C)=u$ for which the following is true.
```
by
```latex
There are a closed convex set $K\subset\R^n$, a $\kappa$-concave probability measure $\mu$ with a density and with $\mu(K)=1$, and a closed set $C\subset K$ with $\mu(C)=u$ for which the following is true.
```

**Issue 6 (cosmetic). Remark 13.16, first sentence:** "true for closed families only" says more than is shown (for some families that are not closed the equivalence is true, for instance for the family of all pairs (x,z) in C x K with x != z). Replace
```latex
In Theorem~\ref{thm:duality} the equivalence of (i) and (ii) is true for closed families only, and the ``if'' parts
```
by
```latex
In Theorem~\ref{thm:duality} the implication from (i) to (ii) is in general false for families that are not closed, and the ``if'' parts
```

**Issue 7 (cosmetic). Section 13.4(a):** the "So" does not follow from the sentence before it (which is about the plan mu_C x mu and needs supp mu_C = C); the statement is just Corollary 13.3 together with Theorem 1.1. Replace
```latex
So by Corollary~\ref{cor:seg-full} every proof of \eqref{eq:main}, by whatever method, shows that there is such a superposition of needles for every $\kappa$-concave $\mu$ with a density and every closed $C$.
```
by
```latex
By Corollary~\ref{cor:seg-full} every proof of \eqref{eq:main}, by whatever method, shows that for every $\kappa$-concave $\mu$ with a density and every closed $C$ there is a superposition of needles along $C\times K$ that proves the sharp bound.
```

**Optional additions (no fix needed).** (i) Section 1.6, after the definition of Monge's map: "For other optimal maps for the cost $|x-y|$ the implication \eqref{eq:implication} can be false: in the pair (E$_0$) of \S\ref{sec:seg-extremal} one can exchange two thin layers on every transport ray, and the support of the plan of the new map does not contain the extremal needles (Theorem~\ref{thm:forced}(b))." (ii) Proposition 13.17(a): the value 1-b is the smallest one along F_gamma (derivation 3.6). (iii) Theorem 13.4(c): the value of the superposition is equal to 1-b, and theta is unique lambda_m-almost everywhere. (iv) Remark 13.19: the condition 2 eps(1+a) < a also gives 2 eps < 1, so v -> v + (lambda-1+delta) eps zeta(v) is an increasing bijection of [-1,1] for every lambda; this is what makes (v,lambda) coordinates on K \ C.

## 3. Own derivation of the decisive steps

### 3.1 The common formula (Lemma 13.13(d), (e)) in coordinates, also for p on the boundary

(E+). Let q = 1/kappa. Polar coordinates about p: direction v in the unit sphere, R(v) = length of the ray from p in K. The density is c l(v)^{q-n} r^{q-n} (l = 1 if kappa = 1/n), so mu(dw) = c l(v)^{q-n} r^{q-1} dr dv on 0 < r <= R(v). With r = rho R(v): mu = sigma(dv) d(rho^q), sigma(dv) = (c/q) l(v)^{q-n} R(v)^q dv. So rho = j(w) and the direction are independent, mu(j <= rho) = rho^q; u = s^q; with rho = s + lambda(1-s) = (1-lambda)u^kappa + lambda this is Q(lambda). Nothing here needs j to be continuous at p. Positivity of sigma: the set of the v with R(v) > 0 is the whole sphere if p is an interior point, and the open cone of K-p if p is on the boundary (open by (13.13): the midpoint of p and e is an interior point); there l > 0, R > 0, and v -> p + R(v)v is a homeomorphism onto the boundary without p (R is continuous there, because 1/R is the gauge function of K at p, which is finite and convex on the open cone). So sigma has a positive density on the open set of directions. Same result as in the paper.
(E0). s = -psi(y) - t: mu = c e^{-psi(y)}dy . e^{-s}ds, h = 1 - s/a, u = e^{-a}, mu(h <= lambda) = e^{-(1-lambda)a} = Q(lambda).
(E-). H = t alpha(y), dw = t^{n-1}dy dt: mu = c alpha(y)^{-q} dy . H^{q-1} dH on H >= 1, q = 1/kappa < 0; mu(H >= rho) = rho^q; u = S^q, rho = S - lambda(S-1) = (1-lambda)u^kappa + lambda. OK.

### 3.2 Tight pairs (Lemma 13.14, 13.13(b))

g(r) = h((1-r)x + rz) <= (1-r)h(x) + r h(z) <= r. Tightness for A_0 = {h <= 1-delta} means that the convex function g is > 1-delta directly after r = 1-delta, so g(1-delta) = 1-delta, and both inequalities are equalities at r = 1-delta: h(x) = 0, h(z) = 1 and h is affine on [x,z] (a convex function that touches its chord at an interior point). Affine on a segment from {h=0} to {h=1}: (E0) psi is affine between the first coordinates, so they coincide; (E-) equality in the superadditivity of H, so x, z are on one ray; (E+) j is affine on [x,z]: with q = e(x), z = e(z) the point q' (weights (1-r)s and r) has j(q') = 1, so it is a boundary point in the open segment (q,z) unless q = z. So the tight pairs are exactly N. The point p itself is harmless, because h(x) = 0 excludes x = p.

### 3.3 Uniqueness (Theorem 13.4(c)) and the step from F_gamma to supp gamma (Theorem 13.4(b))

For a superposition with value w <= 1-b = mu(B_0): mu(B_0) = nu_0(B_0) + int_{B_0} theta dlambda_m <= nu_0(G) + int (mes(B_0 n [x,z])/|x-z|) dm <= nu_0(G) + delta m(F') = w. So all three inequalities are equalities; this is (13.17). With 3.2, m = N_*(m~). On both sides of the level lambda = 1-delta one compares densities in the coordinates (omega, lambda): theta m~ = Q'(lambda) sigma for lambda <= 1-delta gives m~ >= Q'(lambda) sigma, and nu_0 + m~ = Q'(lambda) sigma for lambda > 1-delta gives m~ <= Q'(lambda) sigma, for almost every lambda; Q' is continuous at 1-delta, so m~ = Q'(1-delta) sigma. This uses only the continuity of Q' at one point; the strict monotonicity of Q' is not needed for the uniqueness, only the monotonicity for the value.
Step to supp gamma: let (x_k,y_k) in supp gamma, z_k in [x_k,y_k], (x_k,z_k) -> (x_0,z_0) in N. If |y_k - z_k| >= eta > 0 for infinitely many k, then the point z_k + eta(z_k-x_k)/|z_k-x_k| is in [z_k,y_k], so in K, and its limit z_0 + eta(z_0-x_0)/|z_0-x_0| is in K, against 13.13(c). So y_k -> z_0. Unbounded K is covered (y_k may be unbounded a priori).

### 3.4 The duality (Lemma 13.11) by another argument (perturbation function)

X = G + F' (disjoint union), J f = (f, delta^{-1} M f) in C_0(X) for f in Phi = {f in C_c(G), f >= 0} (Lemma 13.10). For g in C_0(X), |g| < 1, let p(g) = sup{int f dmu : f in Phi, J f <= 1 + g}. The function p is concave and nondecreasing, and (1-|g|)P <= p(g) <= (1+|g|)P by scaling. So p is finite and continuous near 0, and there is a bounded linear functional L with p(g) <= P + L(g); L >= 0 by monotonicity. (i) If 0 <= g < 1, then f = 0 is admissible for p(-g), so 0 <= P - L(g); hence the measure of L has total mass <= P. (ii) If f_1 is almost optimal for P and f in Phi is small, then J(f_1+f) <= 1 + J f, so P + int f dmu <= p(J f) <= P + L(J f), i.e. int f dmu <= L(J f). With L = (nu, delta m) this is mu|_G <= nu + lambda_m, nu(G) + delta m(F') <= P. This confirms Lemma 13.11 (including that the infimum is attained) independently of the functional Q of the paper. The two places where mass could be lost are covered by Lemma 13.10: pairs with |x-z| -> 0 (M f = 0 for |x-z| < d) and pairs going to infinity (|M f| <= 2R max|f|/(r-R)). Closedness of F is used exactly for the compactness of {|M f| >= eta} in F'.

### 3.5 Rounding (Lemma 13.8) by another argument

On a segment q(r) = ((r-r_0)^2 + c_0)/eps + tau, q'' = 2/eps. Van der Corput's second derivative test: |int_J e^{2 pi i k q} dr| <= 8 (4 pi k/eps)^{-1/2} = (4/sqrt(pi)) sqrt(eps/k). The Fourier coefficients of the indicator of (0,a) mod 1 are at most 1/(pi k) in absolute value, so the discrepancy on J is at most (8/pi^{3/2}) zeta(3/2) sqrt(eps) < 3.8 sqrt(eps), uniformly in J, a and tau. This confirms Lemma 13.8 with an even better constant (in the experiments the ratio was at most 0.65). The bound does not depend on the position or the length of J.
For measures with atoms or with mass on the boundary of K the only part of Lemma 13.9 in which mu occurs is (c), and it follows from an exact identity for the mean over tau; eps is chosen before tau, and rho_eps is a supremum over tau. So the order of the constants is f, eta, d, eps, tau: correct.

### 3.6 The crossing example (Prop. 13.17)

I recomputed every number (k_1 - delta = delta(1-delta) + c^2, k_2 - k_1 = c^2, (13.19), the choice of l), the marginals and the four families. Supplement (not in the paper): 1-b is even the SMALLEST value along F_gamma. Take beta = 1 on [cl,l)^2, beta = 0 on (0,cl)^2, beta = delta/(1-c) = 2 delta/(1+delta) <= 1 on the two arms (cl,l)x(0,cl), (0,cl)x(cl,l), beta = delta on G_2. On a needle (B1) with z_1 > cl: (z_1-cl) delta/(1-c) <= delta z_1 is equivalent to z_1 <= l. So beta is admissible for all segments of F_gamma, and int beta dmu = ((1-c)^2 + 2 delta c)v_1 + delta v_2 = 1-b. The linear programs (t4_lp.py) give k_1 with all needles and k_2 without the long needles of one direction.

### 3.7 Strictly convex extremal pairs outside the list (for issue 2)

(i) (E0) with the density c e^{t+chi(y)}, chi: D -> R concave and continuous. It is log-concave; {h <= lambda} is still the shift of K_M by -(1-lambda)a, so (13.11) holds with sigma(M) = mu(K_M), and Lemmas 13.13, 13.14 and Theorem 13.4 hold with the same proof. If chi is not affine, no affine map transforms the pair into a pair of the list. (ii) (E0) with D = R^{n-1}, psi(y) = |y|^2 (paraboloid, density c e^t). (iii) (E-) with the density c (t beta(y))^{1/kappa-n}, beta > 0 convex on D: the power alpha' < 0 of the density is t beta(y), a convex function. (iv) (E+), kappa < 1/n, p a corner of K (e.g. a lens) and the density c L(w-p)^{1/kappa-n} with L concave and positively homogeneous of degree one, not linear.
In all of them the conclusion of Theorem 13.4 is true, but the paper neither says so nor shows that every strictly convex pair with equality is in the list.

### 3.8 An optimal map for the cost |x-y| for which the implication (1.6) is false (for issue 1)

Pair (E0), any n >= 2, kappa = 0. On the vertical ray over y put s = -psi(y) - t >= 0; there mu has the conditional law e^{-s}ds, C = {s >= a}, A_0 = {s >= delta a}. Let 0 < s_1 < s_2 < a with e^{-s_1} - e^{-s_2} = 1 - e^{-s_1}, and let R: [0,oo) -> [0,oo) preserve e^{-s}ds, map [0,s_1) increasingly onto [s_1,s_2), [s_1,s_2) increasingly onto [0,s_1), and R(tau) = tau for tau >= s_2. Put T(point of height s = a+tau) = point of height R(tau) on the same ray. Then T pushes mu_C forward to mu, R(tau) <= a + tau, so |x-T(x)| = u(x)-u(T(x)) with the 1-Lipschitz function u(y,t) = -t; the first moment is finite; so T is an optimal map for the cost |x-y|. Let eta = min(delta,1-delta) s_1, B = {s < delta a + eta}, A = K \ B. For x at height a+tau and z at height s' in [R(tau), a+tau]: mes(B n [z,x]) = max(delta a + eta - s', 0), and this is <= delta(a+tau-s') if and only if eta <= (1-delta)s' + delta tau (or the left side is 0). For tau < s_1 we have s' >= s_1, so eta <= (1-delta)s_1 is enough; for s_1 <= tau < s_2 eta <= delta s_1 is enough; for tau >= s_2 we have s' >= tau, and eta <= tau. So A is closed, contains C, satisfies (1.9) for every x in C, and mu(A) = e^{-delta a - eta} < e^{-delta a} = phi_{0,delta}(mu(C)). Test: t2_other_optimal_map.py. (This agrees with Theorem 13.4(b): the support of the plan does not contain the pairs (x_omega, z_omega).) So the monotonicity on the rays cannot be dropped from the statement in the abstract.

## 4. Attempts at counterexamples (all failed, except the one against the abstract)

1. *Discrete measures (Theorem 13.1).* mu|_G = sum of atoms: bumps of height 1 with small supports are admissible in (13.6), so P = mu(G); lambda_m has no atoms, so nu_0 = mu|_G in every superposition and w = mu(G). Both sides agree. Atom plus density: the values add (t4_lp.py, part 2).
2. *Singular measures.* If mu|_G lives on a compact set E that every segment meets in a null set, then theta lambda_m(E) = 0 and w = mu(G); on the other side the neighbourhoods E_r satisfy sup_J mes(E_r n J) -> 0 (upper semicontinuous functions that decrease to 0 on a compact set of segments), so P = mu(G). If mu|_G lives on a segment that is parallel to segments of F, the problem on this line is the one-dimensional one, and Lemma 13.9 still works, because |w|^2 oscillates along every line. (Flat stripes would fail here: a segment can lie inside a stripe. This is why the quadratic phase is needed.)
3. *Measures on the boundary.* K = [0,1]^2, C = the lower half, mu|_G uniform on the side {1} x (1/2,1], F = C x K: the needles along this side give w <= delta mu(G), the density beta = delta gives P >= delta mu(G). For a strictly convex K and mu|_G on the boundary: w = mu(G) = P. No contradiction with mu(boundary of K) > 0; K is closed in Section 13 and E is only relatively open in K.
4. *Very short segments.* mu|_G with the density c (y-1/2)^{-1/2} next to C = [0,1/2], F = {(1/2,z)}: the optimal m has the density (c/2)(y-1/2)^{-1/2} near the pairs with x = z, so mass accumulates at the diagonal, but it is finite, and w = delta mu(G) = P (linear program: 0.30000 for delta = 0.3). Families that contain only pairs with |x-z| <= rho: everything at a distance > rho from C can be removed; the superposition needs nu_0 there. Consistent.
5. *Unbounded K.* Pairs (x,z) with |x|, |z| -> infinity whose segments meet the support of f: M f -> 0, so no mass at infinity (Lemma 13.10). In (E0), (E-) the step to supp gamma works although y_k may be unbounded.
6. *F not closed.* Remark 13.16(a) shows that (i) and (ii) then differ; Lemma 13.10 fails, too (F' need not be locally compact). The hypothesis is used and is necessary.
7. *Lemma 13.8:* tangential segments (r_0 inside the segment) are the worst case, ratio about 0.65; far away segments and short segments are harmless.
8. *Lemma 13.14:* pairs with x in the interior of C, z in the interior of K, x or z near p, long chords: no tight pair outside N.
9. *Theorem 13.4(b):* plans whose support contains (x_omega, y) with y beyond z_omega do not exist, because z_omega is the last point of K on the ray; a plan whose family F_gamma contains N but whose support does not is impossible for this reason.
10. *Strict convexity:* Remark 13.19 is a true counterexample for psi = 0; I recomputed it.
11. *Other optimal maps for |x-y|:* counterexample to the literal reading of the abstract (3.8, issue 1).

## 5. The question of the source, novelty

*Does the new part answer the question?* No, and the paper says so. The question of Bobkov and Nazarov is whether sharp dilation inequalities can be reached by transference plans. The paper answers it for n = 1 and, in the literal sense, for all n by Monge's map; Section 13 shows which information on segments is sufficient. It proves that every sufficient plan carries a superposition of (possibly crossing) needles, and that in three classes of extremal pairs the outer parts of the localization needles are forced. It does not show that a proof must use needles, and it does not claim this. Open: a proof by transference plans for n >= 2 without a decomposition into needles, or a theorem that excludes it in a precise sense; which segments have to be added to the plans of Knothe and Brenier; a description of all pairs with equality.

*Novelty and credit.* The duality is linear programming, and the credits (Kellerer; Aharoni, Holzman, Krivelevich, Meshulam; Artstein-Avidan, Slomka) are correct and sufficient. A short search (localization and duality, sufficient families of segments, equality cases of the dilation inequality) found nothing that contains Theorems 13.1 or 13.4 for the dilation inequality. The nearest text is the localization by extreme points of Fradelizi and Guedon, which the paper cites.

## 6. What was not checked

Sections 2-11 of version 4 (only the statements that Section 13 uses: Theorem 1.7(b), Section 11.1, Lemma 11.4, Proposition 11.5); Kellerer's article itself (only through [AHKM]); the published version of [Kla], Section 5.3; the programs in `targets/dilation-needles-forced/`; the sheet was only read for consistency (it already says "in strictly convex extremal cases", without the article; its summary sentence "the needles of the localization method are forced" has the small imprecision of issue 3). The first auditor's report and the earlier audit and reconstruction reports were not opened.

Programs of this audit (`EX/n105_code_audit2/`): t1_formulas.py (Lemma 13.8, 13.13(e), Prop. 13.17, 13.18, Rem. 13.16(b)), t2_other_optimal_map.py (issue 1), t3_pairs.py (Lemma 13.14, Remark 13.15), t4_lp.py (linear programs for Prop. 13.17 and Theorem 13.1). No statement of the paper depends on them.

Finished: 29 December 2026, 05:15 PM PT.
