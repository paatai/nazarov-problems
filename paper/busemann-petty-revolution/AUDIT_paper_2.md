Curated by Paata Ivanisvili

# Paper audit 2 of `paper/busemann-petty-revolution/main.tex` (problems N112, N113, N108)

Audited `main.tex`: md5 `e8bacca3f96f329899794f1d5bd47236` (at the start, 16:26 PT, and at the end, 16:49 PT, 21 December 2026; the file did not change).
Numbers of equations and statements are those of the PDF. The other audit was not opened. `main.tex` was not edited. The replacements of Section 2 are in `code_audit2/fixes.diff` (md5 `dad1567f6274463ef49483b5f5f2e516`; `patch -p1` in the
paper folder). They were tested together on a copy: three runs, no error, no warning, no overfull or underfull box, 14 pages.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 14. Every proof was re-derived by hand (Section 3). I found no gap that needs an idea; the only addition to a proof is one half sentence (F6). None of the fixes touches a theorem. F1, F2, F5 and F6 are the ones that matter most: two credits, a sentence that is false as printed, and the half sentence in a proof.

| Statement | Verdict |
|---|---|
| Theorem 1 (Problem 8, all types (p,q), p+q >= 3) | correct as printed, proof complete |
| Theorem 2 (Problem 5, all types (p,q), p+q >= 3) | correct as printed, proof complete |
| Theorem 3 (Pi^2 K = cK and Pi K = TK, bodies of revolution, n >= 3) | correct as printed, proof complete |
| Proposition 4 (volume products, n >= 2) | correct as printed, proof complete |
| Lemmas 2.1, 2.2, 2.3 | correct |
| Lemma 3.1; Remark 3.2 | correct; F10 (wording for n = 2) |
| Lemmas 4.1, 4.2, 4.3; Remark 4.4 | correct; F7 (delta < 1 is used) |
| Lemmas 5.1, 5.2, 5.3, 5.4, 5.5; Remark 5.6 | correct; F6 (end of the proof of Lemma 5.5), F9 |
| Abstract, introduction | nothing is claimed beyond the theorems; F1 to F5 concern credit and the account of earlier work |
| Bibliography | all data correct (Section 5); F12, F14 are improvements |

## 2. Issues (all MINOR) and exact replacements

Every old text occurs exactly once in `main.tex`.

### F1 (MINOR). Credit for the planar case of Problem 8 (Sections 1.2 and 1.4)

The paper gives the planar theorem to Petty (1955, Theorem 5.6), quoted from [ANRY21]. Balestro, Martini and Shonoda write about exactly this statement (a Minkowski circle of constant Minkowski curvature; for K = -K in the plane this curvature is a constant times rho_K(tangent direction)^3 / f_K, so it is (P8) for n = 2): "Petty did not present a proof for the second result, and so we do it now", and prove it as their Theorem 6.2. The sheet N113 already records this source; the paper omits it.

Old text (F1a):

```latex
In the plane the only solutions of \eqref{P8} are the ellipses (Petty).
```

New text:

```latex
In the plane the only solutions of \eqref{P8} are the ellipses (see Section~\ref{ss:earlier}).
```

Old text (F1b):

```latex
The planar case of \eqref{P8} is due to Petty \cite[Theorem~5.6]{Pet55}, as quoted in \cite{ANRY21}; for Radon curves see \cite{Day47}.
```

New text:

```latex
That the solutions of \eqref{P8} in the plane are ellipses was stated by Petty \cite[Theorem~5.6]{Pet55}, as quoted in \cite{ANRY21}; a proof is given by Balestro, Martini and Shonoda \cite[Theorem~6.2]{BMS19}, who note that Petty gave none. For Radon curves see \cite{Day47}.
```

Old text (F1c):

```latex
\bibitem[BP56]{BP56}
```

New text:

```latex
\bibitem[BMS19]{BMS19} V.~Balestro, H.~Martini and E.~Shonoda, \emph{Concepts of curvatures in normed planes}, Expo. Math. \textbf{37} (2019), no.~4, 347--381; arXiv:1702.01449.

\bibitem[BP56]{BP56}
```

### F2 (MINOR). Status of Petty's conjectured inequality (Section 1.4)

(i) "Petty's projection inequality" is the name of a classical theorem on the polar projection body; here the conjectured inequality for |Pi K| |K|^(1-n) is meant. (ii) The account is out of date. Besides the preprint on bodies of revolution [MS26] there are unrefereed preprints of 2026 that prove the inequality with its equality cases for n = 3 (Chen, Feng, Li, Xi, Xu; mentioned on the sheet N108) and for all n >= 4 (24 September 2026; opened). I read the introductions and searched both texts for statements on Pi^2 K = cK: they contain only the known reduction to minimizers and no classification of solutions, so the novelty claim for Theorem 3 is not affected. The last preprint is described by its title because of the house rules on names.

Old text (F2a):

```latex
Petty's projection inequality for bodies of revolution, with its cases of equality, is the subject of the unrefereed preprint \cite{MS26}. It determines the minimizers of $|\Pi K||K|^{1-n}$ in this class, but not the solutions of \eqref{PP}: the cylinder is a solution and not a minimizer.
```

New text:

```latex
Proofs of Petty's conjectured inequality, which says that only ellipsoids minimize $|\Pi K||K|^{1-n}$, are given in unrefereed preprints of 2026: for $n=3$ in \cite{CFLXX26}, for bodies of revolution in \cite{MS26}, and for all $n\ge4$ in a preprint of September 2026 with the title ``Petty's projection-volume conjecture in dimensions at least four''. These results determine the minimizers, but not the solutions of \eqref{PP}: the cylinder is a solution and not a minimizer.
```

Old text (F2b):

```latex
\bibitem[Che26]{Che26}
```

New text:

```latex
\bibitem[CFLXX26]{CFLXX26} S.~Chen, Y.~Feng, Y.~Li, D.~Xi and L.~Xu, \emph{Petty's conjectured projection inequality in dimension three}, preprint, 2026, doi:10.5281/zenodo.21828434.

\bibitem[Che26]{Che26}
```

Old text (F2c):

```latex
\begin{thebibliography}{ANRY21}
```

New text:

```latex
\begin{thebibliography}{CFLXX26}
```

### F3 (MINOR). What the companion paper [Iv2] settles (Section 1.4)

Theorem F and Lemma S of [Iv2] are about Pi Z = TZ, not about (P Pi). The sentence in the paper suggests that Theorem F treats (P Pi).

Old text (F3):

```latex
The strictly convex case was settled there only under additional assumptions on the generating measure \cite[Theorem~F]{PB} and was left open in general \cite[Lemma~S in \S8]{PB}.
```

New text:

```latex
For strictly convex bodies only the equation $\Pi K=TK$ was treated there, under additional assumptions on the generating measure \cite[Theorem~F]{PB}; in general the question was left open \cite[Lemma~S in \S8]{PB}.
```

### F4 (MINOR). Earlier work that the paper misses (Section 1.4)

(a) Ortega-Moreno and Schuster (2021) extend the local theorem of Ivaki; on the sheet N108. (b) Saroglou (2015) proves sharp inequalities between K and Pi^2 K, one of them for bodies of revolution (his Lemma 5.6: h_{Pi^2 K}/h_K in the direction of the axis is at least c_d |K|^{d-2}, with equality only for double cones). This is the earlier result on Pi^2 for bodies of revolution. (c) Martini and Mustafaev (2012), Theorem 8: no double cone solves Problem 5 (stated as: the unit ball and its isoperimetrix for the Busemann area, a multiple of (IB)°, are not homothetic). This is the only earlier result I found on Problem 5 for special bodies of revolution, apart from the companion paper; on the sheet N112.

Old text (F4a):

```latex
by theorems of Saroglou and Zvavitch \cite{SZ17} and of Ivaki \cite{Iva18}. For $n=3$
```

New text:

```latex
by theorems of Saroglou and Zvavitch \cite{SZ17} and of Ivaki \cite{Iva18}; similar local results for other Minkowski valuations are due to Ortega-Moreno and Schuster \cite{OMS21}. Sharp inequalities between $K$ and $\Pi^2K$, one of them for bodies of revolution, were proved by Saroglou \cite{Sar15}. For $n=3$
```

Old text (F4b):

```latex
For bodies of revolution in even dimensions $n\ge4$, Theorem~\ref{thm:5} was proved in \cite[Theorem~H]{BP5}.
```

New text:

```latex
Double cones were excluded as solutions of \eqref{P5} by Martini and Mustafaev \cite[Theorem~8]{MM12}. For bodies of revolution in even dimensions $n\ge4$, Theorem~\ref{thm:5} was proved in \cite[Theorem~H]{BP5}.
```

Old text (F4c):

```latex
\bibitem[MS26]{MS26}
```

New text:

```latex
\bibitem[MM12]{MM12} H.~Martini and Z.~Mustafaev, \emph{On unit balls and isoperimetrices in normed spaces}, Colloq. Math. \textbf{127} (2012), no.~1, 133--142.

\bibitem[MS26]{MS26}
```

Old text (F4d):

```latex
\bibitem[Pet55]{Pet55}
```

New text:

```latex
\bibitem[OMS21]{OMS21} O.~Ortega-Moreno and F.~E.~Schuster, \emph{Fixed points of Minkowski valuations}, Adv. Math. \textbf{392} (2021), Paper No.~108017; arXiv:2104.11552.

\bibitem[Pet55]{Pet55}
```

Old text (F4e):

```latex
\bibitem[Sch14]{Sch14}
```

New text:

```latex
\bibitem[Sar15]{Sar15} C.~Saroglou, \emph{On the shape of a convex body with respect to its second projection body}, Adv. in Appl. Math. \textbf{67} (2015), 55--74; arXiv:1409.4347.

\bibitem[Sch14]{Sch14}
```

### F5 (MINOR). A sentence that is false as printed (Section 1.4, volume product)

"a convex body with curvature function c h_N^{-n-1} is an ellipsoid": the body with this curvature function is a dilate of Lambda N, which is an ellipsoid only if N is one. Meant is: N itself has the curvature function c h_N^{-n-1}. The use in Section 6 is correct.

Old text (F5):

```latex
The latter uses that a convex body with curvature function $c\,h_N^{-n-1}$ is an ellipsoid; Petty
```

New text:

```latex
The latter uses that $N$ is an ellipsoid if its own curvature function is $c\,h_N^{-n-1}$ with a constant $c$; Petty
```

### F6 (MINOR). Last step of Lemma 5.5

That r^2 + zeta(r)^2 is constant on [0,R_L] shows only that M_L is the part |x| <= R_L of a disc; a truncated disc has the same property. One needs zeta(R_L) = 0, that is, e_L = 0, which holds because L is strictly convex. (For the second case of the lemma the same remark applies with K in place of L.)

Old text (F6):

```latex
locally Lipschitz on $(0,R_L)$, hence constant. So $L$ is a ball, and $K=c^{-1}\Pi L$ is a ball.
```

New text:

```latex
locally Lipschitz on $(0,R_L)$, hence constant, and $\zeta(R_L)=0$ because $L$ is strictly convex. So $M_L$ is the disc of radius $R_L$, $L$ is a ball, and $K=c^{-1}\Pi L$ is a ball.
```

### F7 (MINOR). delta < 1 in Lemma 4.2

The proof of Lemma 4.3 divides by 1 - delta. The proof of Lemma 4.2 gives 1/kappa >= 1 + c', so delta = c'/(1+c') is in (0,1).

Old text (F7a):

```latex
Then there is $\delta>0$ such that $\kappa(\beta,\phi)\le1-\delta$
```

New text:

```latex
Then there is $\delta\in(0,1)$ such that $\kappa(\beta,\phi)\le1-\delta$
```

Old text (F7b):

```latex
By Lemma~\ref{lem:gap} there is $\delta>0$ with
```

New text:

```latex
By Lemma~\ref{lem:gap} there is $\delta\in(0,1)$ with
```

### F8 (MINOR). "Body of revolution" is not defined (Section 1.2)

For n >= 4 the definition should be given: invariance under all rotations that fix the axis pointwise. This is what Section 2.2 uses.

Old text (F8):

```latex
Then $K=-K$. The bodies of type $(n-1,1)$ are exactly
```

New text:

```latex
Then $K=-K$. A \emph{body of revolution} is a body that is invariant under all rotations that fix every point of some line, its axis. The bodies of type $(n-1,1)$ are exactly
```

### F9 (MINOR). Opening of Section 5

"In this section all bodies are of type (n-1,1)" contradicts Lemma 5.1, which is for arbitrary convex bodies in R^n, n >= 2.

Old text (F9):

```latex
Let $n\ge3$. In this section all bodies are of type $(n-1,1)$, that is, we take $p=n-1$ and $q=1$,
```

New text:

```latex
Let $n\ge3$. In this section, except in Lemma~\ref{lem:FP}, all bodies are of type $(n-1,1)$, that is, we take $p=n-1$ and $q=1$,
```

### F10 (MINOR). Remark 3.2, planar case

The remark applies the proof with p = q = 1, but Lemma 2.3 is stated for n >= 3 and its density for S makes no sense for n = 2. One needs S^2 = 1, which is said only later, in Remark 4.4.

Old text (F10):

```latex
for $p=q=1$ it shows that a planar convex body
```

New text:

```latex
for $p=q=1$, where $S^2=1$ in \eqref{eq:sec}, it shows that a planar convex body
```

### F11 (MINOR). Unused convention (Section 2.1)

omega_0 does not occur: the indices are n-1, n-2 >= 1 and p-1 >= 1 (in Section 4, where p >= 2).

Old text (F11):

```latex
and $\om_m=|B^m|$, with $\om_0=1$.
```

New text:

```latex
and $\om_m=|B^m|$.
```

### F12 (MINOR). Address of [Che26]

The identifier is correct but the preprint server is new; a resolvable address helps the reader (checked, it answers).

Old text (F12):

```latex
preprint, hexagon:2611.00401, 2026.
```

New text:

```latex
preprint, hexagon:2611.00401, 2026; \url{https://hexagonmath.org/2611.00401}.
```

### F13 (MINOR). Wording (Section 2.2)

"do not vanish both".

Old text (F13):

```latex
The numerator and the denominator of the last fraction do not vanish both:
```

New text:

```latex
The numerator and the denominator of the last fraction do not both vanish:
```

### F14 (MINOR). Number of the cited theorem (Lemma 2.1)

Pi(TK) = |det T| T^{-t} Pi K is Theorem 4.1.5 of Gardner's book (2nd edition), as cited in the paper of Ivaki on the local uniqueness theorem. I did not open the book.

Old text (F14):

```latex
The last claim follows from $\Pi(TK)=|\det T|\,T^{-t}\Pi K$ \cite[Section~4.1]{Gar06}, applied twice.
```

New text:

```latex
The last claim follows from $\Pi(TK)=|\det T|\,T^{-t}\Pi K$ \cite[Theorem~4.1.5]{Gar06}, applied twice.
```

## 3. What was re-derived

**Section 2.**
* *Lemma 2.1.* `A_{TK}(x) = |det T| A_K(T^t x)` by substitution; `h_{TK} A_{TK} = |det T| C`. For (P8): the formula for `V_1(TK,L)`, density of differences of support functions, and the change of variables for functions of degree -n (the integral over `{1 <= N(x) <= e}` equals the integral over the sphere for every norm N, since the radial integral of 1/r over `[1/N, e/N]` is 1) give `C |det T|^{2-(n+1)}`. For Pi^2: `|det T|^{n-1} |det T|^{-1} = |det T|^{n-2}`.
* *Section 2.2.* For every beta there is a normal in the closed quadrant and for every phi a support point (reflections). (2.2) is the first-order condition for the maximum of `rho(b) cos(b - phi)`. (2.3): the cone `{<D,e(phi)> <= 0 <= <D,e(phi')>}` is spanned by the two printed vectors, also for `phi' - phi = pi/2`. (2.4): numerator and denominator are not both 0; kappa = infinity occurs exactly for phi = 0 < beta or z = 0, phi < pi/2. `kappa^* > 0`; (2.5) from `diag(1,lambda)` on points and `diag(1,1/lambda)` on normals.
* *Lemma 2.2* covers the pairs with phi = 0 (then kappa <= 1 forces beta = 0) and beta = pi/2.
* *Lemma 2.3.* `|v_q|^2 = s^2 sin^2 phi + (1-s^2)|zeta_2|^2`; densities: `(1-s^2)^{(n-4)/2}` and Beta((q-1)/2,(p-1)/2); `E S^2 = 1/(n-1)`. For n = 3 the sphere of `(zeta_1,zeta_2)` is two points, B is 0 or 1, and the density of S is the integrable function `(1-s^2)^{-1/2}`.

**Section 3 (Problem 8).**
* *Lemma 3.1.* The two product formulas for the surface measures have the same constant `|S^{p-1}||S^{q-1}|`, so (3.4) holds with factor 1; the set with x = 0 or z = 0 is a null set, also for p = 1 or q = 1. No atoms gives: no edges, no facet at the pole, no vertical edge. Positivity of f gives: no corners, also none at the pole and at the equator (take phi_1 = 0 or phi_2 = pi/2). (3.1), (3.2): `dx = cos dH^1`, `dz = -sin dH^1`. (3.3): both limits re-derived; the exponents `1-q-p` and `1-p-q` are right.
* *Theorem 1.* After the normalization f is nondecreasing. (3.5) compares K with the ball of radius `r = rho(phi_0)`. In (i) and (ii) the substitutions `x = r sin s`, `z = r cos s` give exactly the integrals on the left; both chains have the right direction; equality forces `f = f(phi_0)` on the respective interval by continuity.
* *Touching angle 0.* r = Z, (i) is empty, (3.3) with kappa(0) = 1 gives `f(0) = Z^{n-1}`, and this is equality in (ii) with phi_0 = 0; so f is constant on `[0,pi/2]`. *Touching angle pi/2:* the same with (i) and `f(pi/2) = R^{n-1}`. Both cases are complete; the max over the closed interval is attained because kappa extends continuously. For the exponents p-1 = 0 or q-1 = 0 one of the two inequalities in (i) or (ii) is an identity; nothing is lost.

**Section 4 (Problem 5).**
* *Assumption p >= 2* is no restriction: the statement is symmetric in the two factors and p+q >= 3.
* *Lemma 4.1, Step 1 (equator).* (4.2) is the volume of the graph projection of `theta^perp` with Jacobian sin phi. On `|Y| <= delta` one has `chi^2 - w` in `[3R^2/16, R^2]`, so the derivative in w is at most -c for every p >= 2, in particular for p = 2 (exponent 1/2, derivative of order (·)^{-1/2}) and for p = 3 (derivative constant). The remaining Y contribute with the right sign. `V <= V(0)` turns this into `H(u) - H(u') >= c(u^2-u'^2)`, and the support inequality gives `z >= c(u+u')`. So the equator is not a ridge, and a vertical edge is allowed. This is where the plane (p = q = 1) fails: the exponent is 0 and the integrand is an indicator function, which does not depend on u for `|Y| <= delta`.
* *Step 2.* If phi >= pi/4: `tan(beta-phi) <= 1/tan phi = kappa cot beta <= C cos beta`. If phi < pi/4, also phi = 0 (facet at the pole): z >= c. Only one-sided bounds for rho' are used, so corners do no harm.
* *Step 3 (pole).* `G(tau) + C tau` is nondecreasing, hence `a(phi) - a(phi') <= C E S^2 (sin^2 phi' - sin^2 phi)`; the support inequality at phi' -> phi gives `x cos phi - z sin phi <= 2C sin phi cos phi`. So there is no facet at the pole. Step 1 does not use Steps 2, 3: no circularity. The conclusion covers all contact pairs.
* *Lemma 4.2.* `1/kappa >= 1 + 2c sin phi / x`, and `sin phi / x` is bounded below on both halves. Correct with F7.
* *Lemma 4.3, q >= 2.* For `s^2 <= s_0^2` the value b stays in a compact subset of (0,1), uniformly in y in (0,1); `db >= d tau`. So `I >= c (G(tau_2) - G(tau_1))` everywhere.
* *Lemma 4.3, q = 1.* Near the equator normal (y >= y_1 > tau_2) the substitution `tau = s^2 y` is right (`s^2 ds = tau^{1/2} d tau / (2 y^{3/2})`), and w is bounded below on `[0,(tau_2/y_1)^{1/2}]`, also for n = 3, where w is unbounded at 1. Lemma 4.2 then gives kappa <= 1 - delta for phi >= phi_1, hence `G' >= c` on `(0,1-y_1)` (normals phi >= beta > phi_1; also right if phi = pi/2), and a second use of (4.4) gives (4.3) on the whole interval. G is absolutely continuous on [0,1] because it is monotone and continuous.
* *Theorem 2.* The contradiction is with `kappa^*(K) = 1`, a supremum over all contact pairs, so it does not matter whether it is attained.

**Section 5 (projection bodies).**
* *Lemma 5.1.* `V_1(K,Pi N) = V_1(N,Pi K)`; with N = Pi K Minkowski's inequality is an equality if Pi K = TK.
* *Lemma 5.2(a), support points of the sections.* The support line of N_r misses int N, so it lies in a support hyperplane; its normal nu has the component `mu (u,1)`, mu > 0, in the plane of the section, and `nu' = |nu'|(s xi + y)/x` by the rotational symmetry (this holds at corners and edges too). So `|nu'| s/x = mu u`, `nu_n = mu`, `v = s/(ux) < 1/u`. Uniqueness: two support points share nu, and the component along y (y != 0, n >= 3) gives x_1 = x_2.
* *(b), support points of Pi N.* `h_{Pi N}(xi,u) = |N'|` with the Jacobian `(1+u^2)^{-1/2}`; the fibres have length 2F_{|y|}(u). F_r is differentiable for 0 < r < R_N because the maximizer is unique, with derivative in (0,R_N]; dominated convergence gives differentiability of h, hence a unique support point with `z^ = h'`, `x^ = h - u h'`.
* *(c), (d).* Monotone limits u -> 0 and u -> infinity; `2 int_{|y|<d} (d^2-|y|^2)^{1/2} dy = omega_{n-1} d^{n-1}`; the face statement follows from (b).
* *Lemma 5.3 (cylinders).* `R_L = 2 omega_{n-2} d_K^{n-2} Z_K` re-derived. The inscribed cylinder has a shadow of the same volume, so the shadows coincide, and for n >= 3 the shadow determines the meridian. The case d_K = 0 < e_K leads to `d_L > 0`, L a cylinder (by (5.4) L is a solution), `e_L > 0`, `d_K > 0`: contradiction. Products such as B^p x B^q are not bodies of revolution for p, q >= 2, so there is no conflict with the known solutions.
* *Mean value identities.* `kappa_N(v) = s/(ut)` from (5.1); (5.8) and (5.9) are (5.2) for N = L and N = K. So `1/kappa_K(u)` is the mean of `kappa_L(v)`, 0 < v < 1/u, with the weights `t_L dy > 0`, and the same with K and L exchanged. `x_N, z_N > 0` on (0,infinity) is justified in the right order (first z, then x).
* *Lemma 5.4.* Step 1: both cases v >= v_1 and v < v_1 give `s_L >= c'u` for u <= 1. Step 2: `C_1` depends only on n, R_L, c, so r_0 may be chosen after it; Theta(eps) is finite for each eps, so the absorption is legitimate; `n - 2 >= 1` is used, for n = 3 the gain is r_0. No smoothness, no Gronwall argument.
* *Lemma 5.5.* The left side of (5.8) divided by u_j equals `c x_K(u_j)(1/kappa_K(u_j) - 1)` and tends to 0. The L^1 convergence gives convergence for a.e. r along a subsequence (for n = 3, y is in an interval and r = |y|). Passing to the limit in the normal `(1,v_j)` at the point with abscissa x_j -> r gives `zeta'(r) = -r/zeta(r)` for a.e. r. With F6 the body is a ball. The second case is the same with signs reversed.
* *Theorem 3, cases at the end.* (i) is Lemma 5.5. (ii) the nonnegative continuous integrand vanishes for every r in (0,R_L); for r -> R_L one has s -> 0, x >= r, so v -> 0 with kappa_L(v) = 1. (iii) the left side of (5.8) is `c z_K(1-kappa_K) -> 0` because z_K <= Z_K; for a.e. r both s_L and u_j t_L have the limit `(R_L^2-r^2)^{1/2} > 0` (here e_L = 0 is used), so kappa_L(v_j) -> 1 with v_j <= 1/u_j. All three cases end in Lemma 5.5. The hypotheses kappa_K <= 1, kappa_L >= 1 hold for the normalized body and *its* projection body. The sup over (0,infinity) is `kappa^*(K)` because a strictly convex body has no other contact pairs.
* *Converse.* `Pi Q` for the cylinder: radius `2 omega_{n-2} a^{n-2} b`, half height `omega_{n-1} a^{n-1}`, confirmed.

**Section 6.** `V_1(K,(IK)°) = C|IK|`; Hoelder with the exponents (n+1)/n and n+1; both inequalities multiply to the claim. Equality gives `h_K rho_IK` constant and so exactly the hypothesis of Theorem 1.1 of [MdP14] (positive continuous curvature function `c h_K^{-n-1}`).

## 4. The special points named in the task

* *Non-smooth bodies.* Theorem 1: regularity is derived (Lemma 3.1), not assumed. Theorem 2: contact pairs at corners, edges, facets and a possible ridge or vertical edge at the equator are covered; rho' and G' are used only almost everywhere, with rho Lipschitz and G absolutely continuous. Theorem 3: facets and vertical edges are exactly the cylinder case; strictly convex bodies with corners or with a singular surface area measure are covered, since only support points and continuity are used.
* *n = 3.* Density of S, the ball in R^{n-2} = R^1, `omega_1 = 2`, the factor r_0^{n-2} = r_0 and the exponent (p-1)/2 = 1/2 were followed through every step; no step needs n >= 4.
* *The planar case fails where it must.* Problem 5: Step 1 of Lemma 4.1 needs p >= 2, and in Lemma 4.3 the average is the single value G'(y); Radon curves are consistent with this. Pi^2: `kappa_{Pi N}(u) kappa_N(1/u) = 1` for n = 2, there is no average (and no absorption, r_0^0 = 1). Problem 8: the proof does work for p = q = 1, in agreement with the planar theorem.

## 5. Citations

Data compared with Crossref, arXiv or the preprint server for all entries except the two books and the two companion papers (Petty 1955: with the reference lists of two later papers): all volumes, years and pages are right.

| Source | Checked |
|---|---|
| ANRY21 (arXiv version) | both problems are quoted verbatim (only the labels are changed); Theorem in Section 1; weak form of (P8) and invariance in Section 2; planar remark citing Petty, Theorem 5.6, and Day |
| FNRZ11 (arXiv:1003.4056) | quotation in Section 1: exact |
| MSY25, Section 9.2 | "very interesting", "remains open for n >= 3. We do not see how to extend our results in this direction": exact; Theorem 1.1 for star bodies; the observation of Schneider, pp. 570-571 |
| Iva20, Section 1 | curvature image with the factor V(K)/V(K*), the inequality, strictness unless K is a centred ellipsoid, credit to Lutwak 1986 and Petty 1985: as in the paper |
| MdP14 | Theorem 1.1 (curvature function: positive and continuous; nothing else assumed); the introduction states Petty's cases n = 2, C^2, bodies of revolution |
| SZ17 | Weil's theorem as quoted; local theorem in L^infinity for the curvature function |
| Iva18 | local theorem in C^2 for the support function |
| MS26, Che26, Zha26 | exist with these data; contents as described; Che26 also treats the square of the polar projection body operator |
| Sch14 | Theorem 7.2.1 (Minkowski) and Theorem 8.1.1 (uniqueness): numbers confirmed through papers that cite the 2nd edition |
| [Iv1] | Theorems H and E(d), Conjecture S and its consequence for Problem 5: as described |
| [Iv2] | Theorem C, Proposition 3.1, Corollary 3.5, Lemma S in Section 8: as described; Theorem F: see F3 |
| Not opened | Petty 1955 and 1985, Busemann 1949, Lutwak 1986, Weil 1971, Day 1947, Busemann-Petty 1956 (quoted from the later sources above), the books of Gardner and Schneider |

The paper omits four sources that its own problem sheets already name: Balestro-Martini-Shonoda (N113), Martini-Mustafaev (N112), Ortega-Moreno-Schuster and the preprint for n = 3 (N108).

## 6. Search for earlier work (21 December 2026)

arXiv (abstracts: Busemann-Petty with fifth, eighth, revolution, ellipsoid; projection bodies and intersection bodies with revolution; second projection body; fixed points; isoperimetrix; curvature image; bodies of revolution and ellipsoids), DataCite (Busemann and Petty in titles; Busemann-Petty, projection body, intersection body, ellipsoids for 2026, including deposits outside arXiv up to 21 December), a new preprint server for mathematics, the works citing [ANRY21] and [Iva18], and more than fifteen web searches, among them the formulations by the isoperimetrix and by floating bodies.

* **Problems 5 and 8 for n >= 3:** only the local theorem of [ANRY21]; special solutions excluded: polytopes, double cones [MM12, Theorem 8], cylinders. A note deposited on 4 December 2026 (signatures of centroid sections) states that Problem 5 is open globally. I found no claim of a global solution of either problem and no result on bodies of revolution or on O(p) x O(q)-invariant bodies besides the companion paper. The sentences on what is new and what is open are justified. The nearest recent result is an unrefereed preprint of 15 December 2026 on the *sixth* Busemann-Petty problem in dimension three (`|K|^2 |(IK)°| <= 64/27`, equality only for ellipsoids). For a solution of Problem 5 it gives only `C >= 3|K|/4`; it does not touch the results of this paper and need not be cited.
* **Different equations that must not be confused:** `f_K = c h_K^{-n-1}` for bodies of revolution (Petty 1985; cited), `Pi K = cK°` (cited), and the centroid body equation, which coincides with Problem 8 only for n = 2.
* **Pi^2 K = cK:** Weil, the local theorems, Saroglou 2015 (inequalities, bodies of revolution), and the companion paper. The 2026 preprints on Petty's inequality (n = 3, bodies of revolution, n >= 4) determine minimizers only. No classification of the solutions of revolution was found. Theorem 3 does not follow from them, since a solution need not be a minimizer.

## 7. Numerical checks (evidence only; own programs, one core, kept in /tmp)

* (2.7) against (4.2) for (p,q) = (2,1), (3,1), (4,1), (2,2), (3,2), (2,3), polygonal meridians with and without facets and edges: relative deviation at most 1e-5.
* (5.3) and (5.2) against Cauchy's formula for n = 3, 4, 5, 6 and polygonal meridians: 1e-6 or better; `(1,v)` is a normal at `(x,t)` up to 3e-15. Lemma 5.2(c), (d) for a body with facet and vertical edge, n = 3, 4, 5: confirmed.
* (3.1), (3.2), (3.3) for smooth bodies, six types (p,q): 3e-10 or better.
* Mean value property for Pi: 40 bodies each for n = 3, 4, 6 whose meridians consist of circular arcs (curvature radii between e^-2 and e^2): the range of `1/kappa_{Pi N}` lies inside the range of `kappa_N` in all cases. (A first run with interpolated tables showed an excess, largest for n = 3 and n = 6; with exact arcs and no interpolation it disappears, so it was a discretization error.)
* Problem 5: 40 bodies each for n = 3, 5: if sup kappa = 1 (inf kappa = 1), then the body with support function 1/a has kappa <= 1 (>= 1), without exception.
* n = 2: `kappa_{Pi N}(u) kappa_N(1/u) = 1` to 2e-13.

## 8. Writing

Clear and self-contained; title and abstract are accurate; notation is defined before use except for F8. The author line and the PDF metadata are as required. There is one Acknowledgments subsection with exactly the prescribed sentence, and there is no other mention of tools, companies or addresses. No overfull lines. No repeated parts; the only unused convention is F11.

Optional, not in the diff: (O1) in the proof of Lemma 5.5 the bound for `z_K(u_j)` can be dropped, because the left side of (5.8) divided by u_j is `c x_K(u_j)(1/kappa_K(u_j) - 1)`. (O2) The labels [Iv1], [Iv2] are easily confused with [Iva18], [Iva20].
