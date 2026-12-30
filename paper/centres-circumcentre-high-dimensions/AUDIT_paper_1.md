Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES** (no fatal and no major issue; paper: 8 minor, 4 cosmetic; sheet: 3 minor, 1 cosmetic; all with exact text). All five theorems are correct; Theorem 3(a) needs the words "phi < pi/2". The computation for Theorem 1 was repeated with an own program with outward rounding (no box open).
Paper: `paper/centres-circumcentre-high-dimensions/main.tex`, md5 40d86333bbaf6ce66f8358b6258b800a, version 0.2, 16 pages. Sheet: `problems/N121-*/problem.tex` (new version of 30 December 2026).
Paper audit 1 of N121 (high dimensions), 30 December 2026, begun 08:46 PT; finished 09:31 PT. The report of the other auditor was not opened.
(The older file with this name, the audit of `centres-planar-table`, md5 34cbda0531331372cddef3e65a65a2bd, is kept in the repository as `paper/centres-planar-table/AUDIT_paper_1.md`.)

# "The centroids, the Steiner point and the circumcentre of a convex body in high dimensions": paper audit 1

## Statements

| Statement | Verdict | Remark |
|---|---|---|
| Section 2.1: (2.1), (2.2), (2.3), point q | VALID | derived |
| Lemma 2.1 (second bound for b) | VALID | derived |
| Proposition 2.2 (lower bound for M) | VALID | derived |
| Section 2.3: reduction to d = 8 | VALID | derived |
| Lemma 2.3 (computation, t <= 0.9) | VALID | own program with outward rounding; true with margin 0.0044; issue 6 (slice y = 0) |
| Lemma 2.4 (gain, t >= 0.9), (2.13) by computation | VALID | own program; margin 0.01 |
| Section 2.5 (tip) | VALID | derived, numbers recomputed |
| **Theorem 1** (b, o; mean width; d >= 8) | VALID | |
| Section 3.1 (expansion of c_n) | VALID | derived |
| Section 3.2, (3.1)-(3.6) | VALID | derived |
| Lemma 3.1 (random vectors) | VALID | derived; sharpness of sqrt3 is claimed, not proved |
| Section 3.4, **Theorem 2** (second term of beta_d) | VALID | derived |
| Lemma 4.1 (cap) | VALID | derived |
| **Theorem 3** (s, o) | VALID WITH FIX | (a) as printed is false for obtuse angles: add phi < pi/2 |
| **Theorem 4** (thin cones not optimal) | VALID WITH FIX | "largest" must be "smallest" in the definition of f |
| **Theorem 5** (a), (b), (c) | VALID | derived |
| h_{1,d} = c_d/2 | VALID | own, shorter derivation; the proof of the paper is also correct |
| Introduction, abstract, credits | VALID WITH FIX | issues 3, 4, 5, 8 |
| Section 7 (open questions) | VALID | numerical remarks recomputed |
| Sheet: Theorem F(b), second term in I(a), J, K, H(d) | VALID | |
| Sheet: Tables 2 and 3, status, ranges for d = 3, counts of open entries | VALID | |
| Sheet: "How it was checked", "What remains open" | VALID WITH FIX | S1, S2, S3 |

## Issues

### Paper (line numbers of main.tex)

**1 (minor; the statement is false as printed). Theorem 3(a), line 86, and its proof, line 563.** For obtuse angles tan(phi) <= 0, so "tan(phi) < ..." would put the whole lower half of the sphere into K; then <s-o,e> <= 0, which is impossible. The proof (Lemma 4.1 with q = 0) gives the claim for phi < pi/2 only. Line 86, read
```latex
for which the angle $\varphi$ between $x-o$ and $s-o$ satisfies $\varphi<\frac\pi2$ and $\tan\varphi<\bigl(d\int_0^{\pi/2}\sin^d\psi\dd\psi\bigr)^{-1}$.
```
Line 563, read
```latex
whose angle $\varphi$ with $e$ satisfies $\varphi<\frac\pi2$ and $\tan\varphi<\frac1{dI_d}$.
```

**2 (minor). Section 5, line 570.** There is no largest function with f >= 1 - t on (1-t)E + tL. The smallest one is meant (then {f >= 1-t} = (1-t)E + tL, as used for (5.3)). Read
```latex
let $f$ be the smallest function on $L$ such that
```

**3 (minor). Introduction, line 72.** Thin cylinders give only beta_d >= c_{d-1} ([Five, Section 10]); the strict inequality of [Two, Section 4.2] comes from other bodies (wedges); and for d-1 >= 3 there are no extremal bodies for c_{d-1} ([Five, Theorem 2]: |g-o| < c_n R). Read
```latex
For $d\ge3$ it is known that $c_{d-1}<\beta_d<\frac d{d+1}$ \cite[Theorem~2]{Two}. Thin cylinders over bodies of $\R^{d-1}$ for which $|g-o|/R$ is close to $c_{d-1}$ give the lower bound $\beta_d\ge c_{d-1}$ \cite[Section~10]{Five}.
```

**4 (minor). Introduction, line 92.** [Five, Theorem 7] contains only kappa_0. Read
```latex
For $d=2$ the values $\alpha_2=\frac1\pi$ and $\frac1{2\pi}$ are from \cite[Proposition~5.3]{Five}, and $\varkappa_0$ is from \cite[Theorem~7]{Five}.
```

**5 (minor). Section 1.3, idea of Theorem 2: "whose constant sqrt3 is sharp".** True, but not proved in the paper. Add after the proof of Lemma 3.1
```latex
\begin{remark}
The constant $\sqrt3$ in Lemma~\ref{l:proj} is sharp. Let $e$ and $-e$ be the contact points, and let $z=te$, where $t$ is uniformly distributed in $[-\sqrt3\,\sigma,\sqrt3\,\sigma]$. Then $\E|z|^2=\sigma^2$. For $0<c<\sqrt3\,\sigma$ the condition $\E\,\pi_c(z-x_0)=0$ holds only for $x_0=0$, and $\operatorname{Prob}(z\in D_c)=c/(\sqrt3\,\sigma)$.
\end{remark}
```

**6 (minor). Lemma 2.3 and (2.13), lines 278, 298, 322: the slice y = 0 < t.** There theta = 0, and D is defined without its second term. The program of the paper uses the lower bound of the second term in all boxes that touch y = 0, so it does not prove the lemma for y = 0 < t. This is not needed, because theta > 0 if t > 0. (The lemma and (2.13) are true for y = 0, too: my program uses D without the second term there.) Line 278, after "For $y=1$ let $h=0$.", add
```latex
If $t>0$, then $\tau_j=-t$ for some $j$, so $\theta>0$ and $y>0$.
```
Line 298: replace `$0\le y\le1$` by `$0\le y\le1$ (and $y>0$ if $t>0$)`. Line 322: replace `all $y,h\in[0,1]$` by `all $y\in(0,1]$, $h\in[0,1]$`.

**7 (minor). Section 2.5, lines 356, 361, 369, 381: quotations from [High, Sections 6.4-6.10].** These lemmas stand there under standing assumptions (d >= 12, a counterexample K, the direction u = -b/|b|). Here they are used for 8 <= d and for the direction e. This is allowed (I checked: the proofs of [High, Lemmas 6.9, 6.10, 6.11 and Section 6.8] use only that K is a convex body), but it has to be said. After line 355, before "As in [High, Section 6.8]", add
```latex
(We use some facts from \cite[Sections~6.4--6.10]{High}. Their proofs do not use the standing assumptions made there, $d\ge12$ and the special direction; they hold for every convex body, every direction and every $d\ge3$. If $K_a=\emptyset$, that is, $a<1-h_K(e)$, we put $v(a)=p(a)=\varrho(a)=0$.)
```

**8 (minor, tone). Abstract, line 45, result (5): "we find the best constant".** The constant h_d^* is given by extremal problems for concave functions on simplices; only h_{1,d} is computed. Read
```latex
(5) For every $d\ge2$ we express the best constant, relative to the diameter, for the component of $g-o$ that is orthogonal to contact points of $K$ with its circumscribed sphere, if $o$ is in the convex hull of these points, by extremal problems for concave functions on simplices.
```

**9 (cosmetic). Line 8.** The pdftitle is the title of an older version. Read
```latex
pdftitle={The centroids, the Steiner point and the circumcentre of a convex body in high dimensions}
```
**10 (cosmetic). Lines 365 and 393.** For d = 8 the number k is exactly 8/5. Read `$k=\frac85$` for `$k=1.6000\ldots$` (twice).

**11 (cosmetic). `code/four_variables.cpp`, line 2.** "in Section 2.5" should be "in Lemma 2.3 and Lemma 2.4 (Sections 2.3 and 2.4)".

**12 (cosmetic). Line 39.** `\today` has to be replaced by a fixed date in the final version.

### Sheet (problems/N121-*/problem.tex, md5 f92965451b0de1d2fce4c73d54236231)

**S1 (minor; false since Theorem F(b) is stated for d >= 8). Line 514.** "for d >= 5 and in Theorem F(b) only elementary numbers occur": the proof for 8 <= d <= 11 contains a computation in interval arithmetic. Read
```latex
for $d\ge5$ and in Theorem~\ref{t:hi}(b) for $d\ge12$ only elementary numbers occur; for $8\le d\le11$ see below.
```
**S2 (minor). Line 513** speaks about the check of F(b) for d >= 12 only (the later checks are described in the last paragraphs). Read "For Theorem~\ref{t:hi}(a), for Theorem~\ref{t:hi}(b) with $d\ge12$ and for Theorem~\ref{t:go}(b), $d=3$, one reader ..." and "proved Theorem~\ref{t:hi}(a), Theorem~\ref{t:hi}(b) for $d\ge12$, and Theorem~\ref{t:go}(b) for $d=3$".

**S3 (minor). Line 543.** "h*_d is the best constant for bodies for which c(K)-o is orthogonal to contact points" says more than Theorem K: for the bodies in the proof of (b) only the component of g in the direction e is computed. (The claim is true, see O2.) Read
```latex
By Theorem~\ref{t:orth} $C\ge h^*_d$, and $h^*_d$ is the best constant for the component of $c(K)-o$ that is orthogonal to contact points with $o$ in their convex hull; it is open whether $C>h^*_d$ is possible.
```
**S4 (cosmetic). Line 48.** After "(Theorem~\ref{t:orth})" add ", as the value of an extremal problem for concave functions on simplices".

### Optional improvements (not needed for acceptance)

**O1. A shorter proof of h_(1,d) = c_d/2** (Section 6.3, lines 664-683; no symmetrization, no polar coordinates; proves the same F_0 optimal). After (6.3) and the definition of J(F) one can write:
```latex
For $y\ge0$ let $w(y)$ be the length of the interval $\{x:F(x)\ge y\}$, and let $a=\max F$. Then $\mathcal J(F)=\int_0^a(y-\gamma)\,y^{d-2}\,w(y)\dd y$. The function $w$ is concave on $[0,a]$, $w(0)=2$, and $w(y)\le2\sqrt{1-y^2}$. As $\gamma=\frac{d\,\eta}{d+1}$,
\[
\int_0^\eta(y-\gamma)\,y^{d-1}\dd y=0,\qquad\int_0^\eta(y-\gamma)\,y^{d-2}\dd y=-\frac{\eta^d}{(d-1)d(d+1)} .
\]
Let $\gamma<a'\le\eta$, and let $\phi\ge0$ be a concave function on $[0,a']$. Then $\phi(y)/y$ does not increase, so $(y-\gamma)\bigl(\frac{\phi(y)}y-\frac{\phi(\gamma)}\gamma\bigr)\le0$, and
\begin{equation}\label{e:phiy}
\int_0^{a'}(y-\gamma)\,y^{d-2}\phi(y)\dd y\le\frac{\phi(\gamma)}\gamma\int_0^{a'}(y-\gamma)\,y^{d-1}\dd y\le0 .
\end{equation}
If $a\le\gamma$, then $\mathcal J(F)\le0$ is clear; if $\gamma<a\le\eta$, it is \eqref{e:phiy} for $\phi=w$, $a'=a$. Let $a>\eta$, and let $\ell$ be the affine function with $\ell(0)=2$, $\ell(\eta)=w(\eta)$. By \eqref{e:phiy} for $\phi=w-\ell$, $a'=\eta$,
\[
\int_0^\eta(y-\gamma)\,y^{d-2}w(y)\dd y\le\int_0^\eta(y-\gamma)\,y^{d-2}\ell(y)\dd y=-\frac{2\,\eta^d}{(d-1)d(d+1)} ,
\]
whatever $w(\eta)$ is. For $y\ge\eta$ we use $w(y)\le2\sqrt{1-y^2}$. By \eqref{e:cn} for $n=d$ we get $\mathcal J(F)\le0$. There is equality for the function $F_0$ for which $Q_{F_0}$ is the convex hull of $[-1,1]\times\{0\}$ and $\{x^2+y^2\le1,\ y\ge\eta\}$.\qed
```
**O2. h_d^* is also the best constant in |g-o| <= h_d^* diam K for the bodies with g-o orthogonal to contact points.** The supremum in (1.2) is attained by a T that is invariant under all permutations of the w_j: Steiner symmetrization of {(w,t): 0 <= t <= T(w)} in the direction e_i - e_j (about w_i = w_j) changes neither the integrals nor convexity nor T^2 <= q_m = (1-|w|^2)/2, and it decreases the integral of |w|^2 strictly if T is not symmetric; take a maximizer with the smallest integral. For symmetric T the centroid of K_eps lies on the axis R(0,e).

**O3.** Lemma 2.3 holds with the margin 0.0044 and (2.13) with the margin 0.01 (my program); one could say so, it shows that the computation is not delicate.
**O4.** Section 7, last item: for d = 9 the values for m = 3 and m = 4 are nearly equal (0.4904 and 0.4905 on the families that I tried); this explains the gap in the list.
**O5.** Section 2.1: cite \cite{Lin} (or [High, Lemma 6.6]) at "By Linhart's inequality M > 1".
**O6.** Proof of Lemma 4.1: "u <= 0 on (psi_0, pi/2]" (if u > 0 on [0,pi/2], then psi_0 = pi/2 and rho(psi_0) = f^+(pi/2) = 0).
**O7.** Proposition 2.2: the bracket "(If theta = 0, the second term in D is omitted.)" can be deleted, since theta > 0 for t > 0.

## Sections (log)

### 08:53 PT. Section 2, first reading (every step derived by hand; numbers and programs still to be recomputed)

* 2.1. (2.1)-(2.3) derived again. F is convex with gradient d b - e_p, so the first-order condition at the minimum gives <p_j - pbar, z> >= 0; all p_j that carry pbar have tau_j = -t. z = 0 is excluded correctly. c = ((d-2)zeta + t)/n. Correct.
* Lemma 2.1: derived again, correct (uses 0 in K, |x| <= 1, <x - pbar, nu> >= 0).
* Proposition 2.2: reflection identity (2.4), polar coordinates (factor 1/2), Psi' and concavity, extreme points of {C >= 0, tr C = const}, both systems of weights, s_3 >= theta(y - t), Schur complement for D, Jensen for the part orthogonal to u_1, sign of the term with pbar': all correct. For t > 0 automatically theta > 0.
* 2.3 Reduction to d = 8: the formula for dN^2/dd is correct (bracket = 1/2 + 3/(2(d+1)^2)); domain in c for d > 8 is contained in the domain for d = 8. Correct.
* Lemma 2.4, t >= 0.9875: correct; tight places: 0.85 sqrt2/2 * (1 - 0.1^2/6) = 0.60004 >= 0.6; 0.0621/(1+0.6 sqrt(0.0125)) = 0.05819 >= 0.058; 0.058 sqrt(eps) >= eps/2 for eps <= 0.01345.
* 2.5: correct; [High, Lemma 6.11] with bottom at height H (y = a - (1 - H), W - y = 2 - a); trivial if a_0 <= 1 - H. For d = 8 the number k is exactly 8/5.

### Found so far (exact text will follow in the list of issues)
* Theorem 3(a) as printed: "tan phi < ..." is also satisfied by all obtuse angles phi (tan phi <= 0), so the statement is literally false; phi < pi/2 has to be added (statement and proof).
* Section 5, first paragraph: f must be the SMALLEST (not the largest) function with f >= 1 - t on (1-t)E + tL.

### 08:59 PT. Section 2, computations

* Own program `own_four_variables.cpp` (written before the program of the paper was opened; other method: all functions under the maxima are concave where positive, so trapezoids give lower bounds; 160 cells; one chosen mu_0 for rho^+; rounding mode down, nodes from ball arithmetic). Lemma 2.3: 19 573 boxes, none open; it holds even with the margin 0.0044 (115 792 boxes, none open; the numerical minimum is 0.00448 at t = 0.9, c = 1, y = 0.827, h = 0.614). Inequality (2.13): 3 684 boxes, none open; with the margin 0.01: 15 146 boxes, none open. The box bounds were tested against numerical integration at 9 000 random points: no violation.
* Program of the paper: read line by line against the formulas, compiled and run: same output as in `four_variables.txt`. One remark: for y = 0 < t the paper omits the second term of D, but the program uses its lower bound also in the boxes that touch y = 0. The slice y = 0 < t is not covered by the program. This is harmless (theta > 0 if t > 0), and my program treats the slice in the form printed; Lemma 2.3 is true there.
* All other numbers of Section 2 (`numbers_sec2.py`, ball arithmetic; Steps 1-4 for d = 8,...,199, and monotone in d): correct. Smallest reserves: 0.60004 >= 0.6, 0.058196 >= 0.058, 0.82258 >= 0.82, 0.694331 <= 0.695, 0.071786 <= 0.072, 1.06376 >= 1.06.
* **Theorem 1: VALID.**

### 09:09 PT. Section 3 (Theorem 2)

* Sources opened: [Two] = `paper/centres-two-distances` (Theorem 2, Lemma 3.1, Section 4.1), [Five] = `paper/centres-of-convex-bodies` (Section 6.1, Theorems 1, 2, 4, 6, 7, Remark 9.4, Section 10). Statements and hypotheses agree with the use (Lipschitz weights, points of K; beta_d is attained for d >= 3; sign of (LHS - RHS) of (1.1)).
* 3.1: derived again; (2 sqrt2/3) omega^(3/2) = 1 gives omega^3 = 9/8. Numerically (1 - 1/n - c_n) n^(4/3) = 0.976, 1.012, 1.027, 1.034, 1.0388 for n = 10^3, 10^4, 10^5, 10^6, 10^8 (limit 1.04004). Correct.
* (3.1)-(3.6): derived again, correct.
* Lemma 3.1: derived again (coercivity, second differences, symmetric derivative and concavity, m(eps a) >= eps a m'(eps a +), final algebra (1-eps)^2 (1+2 eps) = 1 - 3 eps^2 + 2 eps^3). Correct; 60 random laws in R^1 and R^2: no violation. The sharpness of sqrt3, claimed in the introduction, is true (uniform law on a segment, p = +-1), but it is proved nowhere in the paper.
* 3.4: derived again: (3.10), (3.11), choice of w, symmetric derivative B, phi, comparison of pi_c and pi_c', the minimum 3^(2/3) theta^(2/3), both cases for varsigma, order kappa -> 0, then eps -> 0. The constants C do not depend on eps, kappa where this is used. Correct.
* **Theorem 2: VALID.** Proposition 2.2 was also tested on 4 800 random contact sets (d = 2 exactly, d = 3, 8 by simulation): no violation.
* Introduction, sentence after (1.1): "the lower bound comes from thin cylinders over the extremal bodies for c_{d-1}" does not describe the source: thin cylinders give only beta_d >= c_{d-1} ([Five, Section 10]); the strict inequality of [Two] comes from wedges; and for d-1 >= 3 there are no extremal bodies for c_{d-1} ([Five, Theorem 2]: strict inequality).

### 09:19 PT. Sections 4, 5, 6 (Theorems 3, 4, 5)

* **Lemma 4.1:** derived again: f superadditive, f^+(psi)/sin psi nonincreasing, c I_(d-1) = pi q/2, u(0) > 0, one change of sign, case rho(psi_0) = 0 (also psi_0 = pi/2, where f^+ = 0), d = 2 (two vectors v). Correct. **Theorem 3:** proof correct; s and M do not depend on the dimension of the space; Q_2 = 2 gamma_2 kappa_0 = 4 kappa_0/pi. The statement (a) needs "phi < pi/2" (see issues). A crude search for d = 3 gives |s-o|/R = 0.4054 (antipodal pair and an elliptic part of the sphere), so the number 0.406 of Section 7 is plausible.
* **Theorem 4:** formula (5.3) derived again (Beta integrals) and compared with direct integration; both polygons recomputed in ball arithmetic: s_L = 0.5474221, g_5 = 765/4558, reserve 0.004585; s_L = 1.0651024, g_7 = 0.2634969, reserve 0.001606; (5.1) for p = 5,...,59 and (5.2) for p = 7,...,59 also directly. Correct, except for the word "largest" in the definition of f. A numerical search over polygons with up to 8 vertices found nothing better than thin cones for p = 3, 4 (diameter) and p = 5, 6 (R), in agreement with the text after Theorem 4.
* **Theorem 5 (a), (b), bounds in (c):** derived again, correct (faces of dimension 0; k = 1; T_omega = 0; upper semicontinuity; <p,p'> >= -1/m; E w_i w_j = 1/((m+1)(m+2))). The remarks after Theorem 5 are correct: m = 2 gives (d-2)/(2(d-1)); d^3 (d+3)^2 - (d+2)^2 (d-1)^2 (d+4) = 4d^3 + 16d^2 + 12d - 16 > 0 gives (d-1)/(sqrt2 (d+3)) for even d, the case of odd d is similar; h_(2,3) <= 0.28868 < 0.29854 = c_3/2.
* **h_(1,d) = c_d/2, own derivation** (no symmetrization, no polar coordinates). Let w(y) = |{x : F(x) >= y}|, a = max F. Then J(F) = int_0^a (y-gamma) y^(d-2) w(y) dy, w is concave on [0,a], w(0) = 2, and w(y) <= 2 sqrt(1-y^2). If a <= eta: w(y)/y is nonincreasing, so J(F) <= (w(gamma)/gamma) int_0^a (y-gamma) y^(d-1) dy <= 0 (trivial if a <= gamma). If a > eta: let l be the affine function with l(0) = 2, l(eta) = w(eta), and phi = w - l on [0,eta]; phi is concave with phi(0) = phi(eta) = 0, so phi(y)/y is nonincreasing and int_0^eta (y-gamma) y^(d-2) phi dy <= (phi(gamma)/gamma) int_0^eta (y-gamma) y^(d-1) dy = 0. Since the last integral is 0, int_0^eta (y-gamma) y^(d-2) l dy = 2 int_0^eta (y-gamma) y^(d-2) dy = -2 eta^d/((d-1)d(d+1)), whatever w(eta) is. On [eta,a] use w <= 2 sqrt(1-y^2). The sum is 2 [LHS - RHS of (1.1)] = 0. Equality for F_0. So the statement is true, by a second proof. The proof in the paper was also checked line by line: correct.
* Numerical remark in Section 7 on the best m: recomputed with two families (`h_family1.py`, `h_family2.py`): m = 1 (d <= 4), 2 (5, 6), 3 (7, 8), 4 (10, 11), 5 (12, 13); for d = 9 the values for m = 3 and m = 4 are 0.49041 and 0.49047. The remark agrees.

### 09:20 PT. Compiled PDF, introduction, Section 7

* PDF: 16 pages, no undefined references, no e-mail address; author field correct; the pdftitle is the title of an older version ("The circumcentre, the boundary centroid and the Steiner point ...").
* h_(1,d) = c_d/2: 20 000 random concave functions for each d = 2, 3, 4, 5, 8, 12: none above c_d; F_0 gives c_d (`test_h1d.py`).
* Section 7, "for d = 7 the bounds are too weak by about 0.02": recomputed, -0.0217 at t = 0, c = 1. Correct. The value (3+sqrt5)/8 is [High, Theorem 6(a)]. Correct.
* Quotations in the introduction compared with the sources: [High, Theorems 1, 3, 4, 6(a), 6(c), Section 6.12, Table 2], [Five, Theorems 2, 4, 6, Remark 9.4], [Two, Theorem 2]: correct. "[Five, Theorem 7]" is right for kappa_0 only: alpha_2 = 1/pi and 1/(2 pi) are in [Five, Theorem 1 (Table 1)] and in its Section 5 (proposition on the half-disc).

### 09:31 PT. Sheet, sources, test of the corrections

* Sheet, new parts: Theorem F(b) (d >= 8), Theorem I(a) (second term), Theorem J, Theorem K, Theorem H(d) agree with the paper and are correct (in Theorem J(a) the wording "a neighbourhood" avoids the error of issue 1). Outlines of the proofs of F(b), H(d), I(a), J, K: correct; ½(1-beta^2) >= 1/(d+1) + ½ varsigma^2 + (1-o(1))/(sqrt3 varsigma d^2) and its minimum recomputed.
* Table 2: the entries for c(dK), o (mean width; d >= 8 and 3 <= d <= 7), s, o and c(K), o are correct, with the right theorem numbers of P4, P5, P6. Table 3 and the counts 10, 11, 10 of open entries: recounted, correct. Numerical ranges for d = 3 recomputed: 0.247660, 0.547637 (mean width), 0.159155, 0.400803 (diameter), 0.2625, 0.459279 (beta'_3), 3/4: correct.
* The verbatim quotations of [NRY25] were compared with arXiv:2305.15646: correct. arXiv:2611.11635 (Theorem 1.1, D_n) and the abstract of Durocher-Kirkpatrick (1.1153) opened: correct. Opened in the repository: [Five], [High], [Two] (all quoted items). Not opened: the books of Croft-Falconer-Guy and Schneider, Eggleston, Dutkevich, Scott, Linhart (used only for classical facts or through [Five], [High]).
* Theorem 1 was also tested on bodies of revolution with piecewise linear profile, d = 3,...,9 (`rev_test.py`): the largest quotient found is 1.0074 for d = 3 (false there) and 1.00000 (thin cones, limit) for 4 <= d <= 9.
* All replacement texts (issues 1-10 and O1) were put into a copy of main.tex with `apply_fixes.py` and compiled: 16 pages, no undefined references.
