Curated by Paata Ivanisvili

# Second hostile audit of paper/centres-circumcentre-high-dimensions (N121, high dimensions)

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 9 (7 paper, 2 sheet), cosmetic 3. All five theorems are true and their proofs are complete; one statement (Theorem 3(a)) has to be corrected in its wording. Read: main.tex md5 40d86333bbaf6ce66f8358b6258b800a (version 0.2, 16 pages), main.pdf md5 3165105e213d550409a946e8043edc97, sheet problem.tex md5 f92965451b0de1d2fce4c73d54236231. Started Wednesday 30 December 2026, 08:46 PT, finished 09:38 PT. The report of auditor 1 was not opened. Theorem, equation and page numbers are those of the PDF; "l." is a line of main.tex.
(An older report with this file name, on paper/centres-planar-table, is in the repository as paper/centres-planar-table/AUDIT_paper_2.md, md5 f4628e2d3b471c85af297610977774c2, same content.)

## 1. Table of statements

| statement | verdict | what was checked |
|---|---|---|
| Theorem 5(a), Section 6.1 | VALID | (6.1); partition by the nearest-point map; <p,omega> >= 0 because 0 is in P (also for faces without 0); m = 0; k = 1; directions with <omega,v> < 0; scaling between T_omega and h_{m,d} |
| Theorem 5(b), Section 6.2 | VALID | upper semicontinuous version, convexity, o = 0, R = 1, diam = D_m (both mean values), centroid, k = 1 |
| Theorem 5(c), bounds | VALID | E w_iw_j, moments, strictness, max q_m; h_{2,3} <= .28868 < c_3/2 = .29854; the lower bounds of [Five, Theorem 4] follow (m = 1, 2, about d/2) |
| Theorem 5(c), h_{1,d} = c_d/2 | VALID | every step derived again; a second, shorter proof found (Section 3); ascent over concave F for d = 2, 3, 4, 6, 10 never exceeds c_d |
| Theorem 3(a), (b), Lemma 4.1 | VALID WITH FIX | issue 1; f superadditive, rho nonincreasing, sign change of u, psi_0 = pi/2, rho(psi_0) = 0, d = 2; Q_2 = 4 kappa_0/pi; 104340 half-circles for random K: no negative integral |
| Theorem 4, Section 5 | VALID WITH FIX | issue 2; limits of g, b, s; (5.3) again; own exact arithmetic for both polygons, all p <= 399 |
| Section 2.1, Lemma 2.1 | VALID | (2.1)-(2.3), the function F, z = 0, q in K, the field u(x-pbar) |
| Proposition 2.2 | VALID | reflection, Psi', rank one, both systems of weights, s_3 >= theta(y-t), Schur complement, Jensen, t = 0; 509 random bodies (d = 3, 4, 8): worst value -1.4 standard errors |
| Section 2.3, Lemma 2.3 | VALID WITH FIX | issue 6; derivative of N_d^2 in d; program read line by line, run again (81593 and 42782 boxes); own minimiser: smallest excess .0069 |
| Lemma 2.4 | VALID | (2.14) from [High, 6.4-6.6]; .85, .6, 1.57 >= 1; .0581 sqrt(eps) >= eps/2 up to eps = .0134 |
| Section 2.5; Theorem 1 | VALID WITH FIX | issue 7; (2.18)-(2.22); change of variables for [High, Lemma 6.11]; monotonicity in d |
| Theorem 2, Sections 3.1, 3.2 | VALID | expansion of c_n (n^{4/3}(1-1/n-c_n) = 1.0388 for n = 10^8, limit 1.0400); (3.3)-(3.6); see issue 3 |
| Lemma 3.1, Section 3.4 | VALID | second differences, symmetric derivative, last sum; tr(TB), order of the limits, both cases of varsigma; 40 random cases |
| Introduction, abstract | VALID WITH FIX | issues 3, 4, 5, 12 |
| Section 7 | VALID | d = 7: -.023; alpha_3: own body .4061; best m confirmed for d = 4 to 8, 10, 11 (and, for the sheet, 12, 13) by lower bounds |
| Sheet: F(b), J, K, Tables 2, 3, lists | VALID WITH FIX | issues 8, 9; tables, all numbers for d = 3 and the counts 10, 11, 10 are right |

## 2. Issues

**1. minor. Theorem 3(a), l. 86; proof, l. 563.** The condition tan(phi) < (d int sin^d)^{-1} is true for every obtuse angle phi. So the printed statement says that an extremal body contains the lower half of the sphere, which is false (d = 2: half-discs). Replace the end of l. 86 by
```latex
for which the angle $\varphi$ between $x-o$ and $s-o$ satisfies $\varphi<\frac\pi2$ and $\tan\varphi<\bigl(d\int_0^{\pi/2}\sin^d\psi\dd\psi\bigr)^{-1}$.
```
and in l. 563 "satisfies $\tan\varphi<\frac1{dI_d}$" by "satisfies $\varphi<\frac\pi2$ and $\tan\varphi<\frac1{dI_d}$".

**2. minor. Section 5, l. 570-573.** There is no largest function with lower bounds; the function that is used is the smallest one. Replace "and let $f$ be the largest function on $L$ such that \[...\]" by
```latex
and for $x\in L$ let
\[
f(x)=\max\bigl\{1-t:\ 0\le t\le1,\ x\in(1-t)E+tL\bigr\} .
\]
```

**3. minor. Abstract, l. 45, against Section 3.2, l. 411.** "The other proofs do not use a computer" is not correct for Theorem 2 as it is written. The maximizer in l. 411 is taken from [Two, Theorem 2]; its existence rests on [Two, Lemma 3.2], which uses |g-o| <= c_nR in dimension d-1, and for n >= 3 this is [Five, Theorem 2], whose proof ends with a computation in ball arithmetic. The maximizer is not needed. Replace the first two sentences of l. 411 by
```latex
Let $K\subset\R^d$ be a convex body with $o=0$, $R=1$ and $|b|\ge\beta_d-d^{-2}$. We write $\beta=|b|$; then $\beta>c_{d-1}-d^{-2}$ by \cite[Theorem~2]{Two}.
```
and in l. 524 "we have $\beta_d\le1-\frac1d-(\varkappa-o(1))\,d^{-4/3}$" by
```latex
we have $\beta\le1-\frac1d-(\varkappa-o(1))\,d^{-4/3}$, and $\beta_d\le\beta+d^{-2}$
```
Nothing else changes: maximality is used only through the lower bound for beta before (3.4). (The inequalities c_{d-1} < beta_d and [Five, Section 6.1] are proved by hand.)

**4. minor. l. 92.** [Five, Theorem 7] is only the mean width. Replace the first sentence by
```latex
For $d=2$ the values $\alpha_2=\frac1\pi$ and $\frac1{2\pi}$ are from \cite[Proposition~5.3]{Five}, and $\varkappa_0$ is from \cite[Theorem~7]{Five}.
```

**5. minor. l. 72.** The bound c_{d-1} < beta_d of [Two, Theorem 2] comes from wedges ([Two, Section 4.2]), not from thin cylinders, and for d-1 >= 3 there are no extremal bodies for c_{d-1} (it is not attained). Replace "\cite[Theorem~2]{Two}, where the lower bound comes from thin cylinders over the extremal bodies for $c_{d-1}$." by
```latex
\cite[Theorem~2]{Two}. Thin cylinders over convex bodies in $\R^{d-1}$ give values that are arbitrarily close to $c_{d-1}$ \cite[Section~10]{Five}.
```

**6. minor. Proposition 2.2, l. 213, and Lemma 2.3, l. 298 (also l. 322).** The lemma contains the case y = 0, t > 0, in which "the second term in D is omitted". The program bounds this term from below on closed boxes with y_0 = 0 by its values for y > 0; so for y = 0 it does not prove the lemma as printed. (By my numbers it is true there, excess >= .018.) The case is not needed, because t > 0 implies theta > 0. In l. 213 replace the bracket by
```latex
\textup{(}If $t>0$, then $\theta>0$, because $\theta=0$ means that all $\tau_j$ are $0$.\textup{)}
```
in l. 298 "$0\le y\le1$" by "$0\le y\le1$, where $y>0$ if $t>0$", and in l. 322 "all $y,h\in[0,1]$" by "all $y\in(0,1]$, $h\in[0,1]$".

**7. minor. Section 2.5, Step 3, l. 381.** [High, Lemma 6.11] stands under the assumptions of [High, Section 6.4]: d >= 12, the direction u = -b/|b|, and a body for which the inequality fails. Here it is used for d >= 8 and for the direction e. This is correct, because its proof uses only that K lies between two supporting hyperplanes and contains a point of each of them (I went through it for this case: bottom at the height H, W = 1+H, y = a-(1-H), so W-y = 2-a). But it has to be said. Replace "Hence \cite[Lemma~6.11]{High} gives" by
```latex
If $a_0\le1-H$, then $f=1$, and the next inequality is trivial. Otherwise it follows from \cite[Lemma~6.11]{High}, whose proof is valid for every direction, every convex body and every $d\ge3$:
```

**8. minor. Sheet, problem.tex l. 514.** "for $d\ge5$ and in Theorem~\ref{t:hi}(b) only elementary numbers occur" is no longer true: for 8 <= d <= 11 the proof of F(b) contains the computation in four variables. Replace the sentence by
```latex
Rigorous computations are a part of the proofs of Theorem~\ref{t:hi}(a) for $d=3$, $4$, of Theorem~\ref{t:hi}(b) for $8\le d\le11$ (see below) and of Theorem~\ref{t:go}(b) for $d=3$; in the proof of Theorem~\ref{t:hi}(a) for $d\ge5$ and in the first proof of Theorem~\ref{t:hi}(b), which is for $d\ge12$, only elementary numbers occur.
```

**9. minor. Sheet, l. 543.** "h*_d is the best constant for bodies for which c(K)-o is orthogonal to contact points": Theorem K(b) gives this only for a component of c(K)-o. The sentence is true, but it needs a maximizer T that is symmetric in w_0,...,w_m. This is Lemma S of `targets/centres-diameter-circumcentre/audit_hostile_A.md`; it is neither in the paper nor on the sheet. Either add the remark O2 below to the paper and quote it, or write
```latex
By Theorem~\ref{t:orth} $C\ge h^*_d$, and $|c(K)-o|\le h^*_d\diam K$ if $c(K)-o$ is orthogonal to contact points with $o$ in their convex hull; it is open whether other bodies are better.
```

**10. cosmetic. l. 8.** pdftitle is not the title of the paper. Use "The centroids, the Steiner point and the circumcentre of a convex body in high dimensions".

**11. cosmetic. code/four_variables.cpp, l. 2.** "Section 2.5" should be "Sections 2.3 and 2.4".

**12. cosmetic. Abstract, (5).** "we find the best constant" promises a number; for m >= 2 h*_d is only the value of an extremal problem. Suggested:
```latex
(5) For every $d\ge2$ we describe, by an extremal problem for concave functions on simplices, the best constant, relative to the diameter, for the component of $g-o$ that is orthogonal to contact points of $K$ with its circumscribed sphere, if $o$ is in the convex hull of these points.
```

## 3. h_{1,d} = c_d/2: own derivation

(a) The proof in the paper was derived again line by line; every step is correct (Phi_theta > 0 iff r sin(theta) > eta; Phi_theta increases for r sin(theta) >= gamma; exit heights tan(theta), sin(2 theta); int_0^eta (y-gamma)y^{d-1} = 0; int_0^eta (y-gamma)y^{d-2} = -eta^d/((d-1)d(d+1))).

(b) A shorter proof, without symmetrization and polar coordinates (optional replacement O1). It uses only the lengths of the horizontal sections of Q_F.
```latex
Let $h=\max F$, and for $0\le y\le h$ let $\ell(y)$ be the length of the interval $\{F\ge y\}$. Then $\ell$ is concave, $\ell(0)=2$, $\ell(y)\le2\sqrt{1-y^2}$, and $\mathcal J(F)=\int_0^h(y-\gamma)\,y^{d-2}\,\ell(y)\dd y$. As $\gamma=\frac{d\,\eta}{d+1}$,
\[
\int_0^\eta(y-\gamma)\,y^{d-1}\dd y=0,\qquad\int_0^\eta(y-\gamma)\,y^{d-2}\dd y=-\frac{\eta^d}{(d-1)d(d+1)} .
\]
\emph{Let $h>\eta$.} The function $(\ell(y)-2)/y$ does not increase, and $y-\gamma$ changes its sign at $\gamma\in(0,\eta)$ from $-$ to $+$. So $\int_0^\eta(y-\gamma)\,y^{d-2}(\ell(y)-2)\dd y\le\frac{\ell(\gamma)-2}\gamma\int_0^\eta(y-\gamma)\,y^{d-1}\dd y=0$. For $y\ge\eta$ we use $\ell(y)\le2\sqrt{1-y^2}$. Hence
\[
\tfrac12\mathcal J(F)\le\int_\eta^1(y-\gamma)\,y^{d-2}\sqrt{1-y^2}\dd y-\frac{\eta^d}{(d-1)d(d+1)}=0
\]
by \eqref{e:cn} for $n=d$. There is equality if $\ell$ is affine on $[0,\eta]$ and $\ell(y)=2\sqrt{1-y^2}$ for $y\ge\eta$, that is, if $Q_F$ is the convex hull of $[-1,1]\times\{0\}$ and $\{x^2+y^2\le1,\ y\ge\eta\}$.
\emph{Let $h\le\eta$.} The function $\ell(y)/y$ does not increase. If $h>\gamma$, then $\mathcal J(F)\le\frac{\ell(\gamma)}\gamma\int_0^h(y-\gamma)\,y^{d-1}\dd y=\frac{\ell(\gamma)}\gamma\,h^d\bigl(\frac h{d+1}-\frac\gamma d\bigr)\le0$; if $h\le\gamma$, the integrand is nonpositive.
```
Remark (numbers, no proof): for m = 2, d = 4 the same relaxation (V(tau)^{1/2} concave, V(tau) at most the full section) gives about .3455 for functions "chord, then full section"; this is only .0007 above c_4/2 = .3448, while the best T that I found gives h_{2,4} >= .34325.

## 4. Quoted results

Opened and compared (statement, hypotheses, number in the PDF): [Five] Theorems 2, 4, 6, 7, Proposition 5.3, Section 6.1, Remark 9.4, Section 10; [High] Theorems 1, 3, 4, 6, Lemmas 6.4, 6.5, 6.6, 6.9, 6.10, 6.11, 9.1, Sections 6.8, 6.11, 6.12, Table 2; [Two] Theorem 2, Lemmas 3.1, 3.2, Sections 4.1, 4.2. All are used correctly, up to issues 3, 4, 5 and 7. Lemmas 6.9, 6.10 and Section 6.8 of [High] stand under the same assumptions as Lemma 6.11; they are used with "as in", and I derived them again for the present case. Bibliographic data of [2, 3, 10, 12, 14] agree with Crossref, titles of [11, 12] with arXiv. Not opened: [1], [4], [13] (books, Eggleston) and the full texts of [2, 3, 10, 11, 12, 14].

## 5. Own programs (folder n121_AUDIT_paper_2_code, floating point except thm4, no part of a proof)

`thm5_h1d.py` (c_d, ascent over concave F), `thm5_width_proof.py` (Section 3(b)), `thm5_hmd_close.py`, `thm5_family_Tc.py` (best m; lower bounds only: d = 9: .49031 and .49022 for m = 3, 4; d = 11: .52011 and .51971 for m = 4, 5), `thm3_steiner.py`, `alpha3_search.py`, `thm4_polygons.py` (exact fractions), `thm1_min.cpp` (minimum of the four-variable excess; d = 6 to 9; y = 0), `thm12_tests.py` (Proposition 2.2, Lemma 3.1, c_n). Outputs: files *.txt. The certificate of the paper was compiled and run again: same output. All replacement texts of Section 2 (except issue 11, a comment in a program), O1 and O2 were inserted into scratch copies with `apply_fixes.py` and compiled: no LaTeX errors, no undefined references, 16 pages (paper) and 24 pages (sheet).

## 6. Optional improvements

- **O1.** The shorter proof in Section 3(b).
- **O2.** A remark after the proof of Theorem 5(b), which also settles issue 9:
```latex
\begin{remark}\label{r:sym}
The supremum in \eqref{e:h} is attained by a function $T$ that is invariant under all permutations of the coordinates. Indeed, the quotient of the integrals is at most $\max T$; so by Blaschke's theorem a subsequence of the convex sets $\{(w,\tau):0\le\tau\le T(w)\}$ of a maximizing sequence converges to a set of this kind with $T\in\mathcal T_m$, and there are maximizers. Take one for which the second moment of this set about the axis over the centre of $W_m$ is as small as possible. On every line in the direction $e_i-e_j$ the function $q_m$ is concave and symmetric about $\{w_i=w_j\}$. So Steiner symmetrization in this direction leads to a function in $\mathcal T_m$ with the same integrals of powers and with a smaller second moment, unless $T$ is symmetric about $\{w_i=w_j\}$. For a symmetric $T$ the centroid of $K_\eps$ is a multiple of $(0,e)$. Hence $h_d^*$ is also the best constant in $|g-o|\le h_d^*\diam K$ for the bodies for which $g-o$ is orthogonal to contact points with $o$ in their convex hull.
\end{remark}
```
- **O3.** Section 1.3 says that sqrt(3) in Lemma 3.1 is sharp, without a reason. Add after the lemma: "For $p_1=-p_2$ and the uniform distribution on the segment $[-\sqrt3\sigma p_1,\sqrt3\sigma p_1]$ the probability is $\frac c{\sqrt3\sigma}$ for all $c\le\sqrt3\sigma$; so $\sqrt3$ cannot be replaced by a smaller number."
- **O4.** l. 149: cite \cite{Lin} and \cite[Lemma~6.6]{High} for M > 1 (strict for bodies with interior points).
- **O5.** Section 2.5: for d = 8 we have k = 8/5 exactly (l. 365, 393).
- **O6.** Section 2.5 uses the letter rho-variant for d|b|/(d-2) and for the radius of a section; another letter for the second one would help.

## 7. Formal points

First page and pdfauthor "Curated by Paata Ivanisvili": yes. Sentence in the acknowledgments: yes, and no other name of a company or product in main.tex and code. No e-mail addresses, no undefined references (paper and sheet). The date line still says "Draft, version 0.2"; the sheet calls P6 a draft (to be changed at the end). STATUS.md: add [Five] Proposition 5.3 and Section 10 to the list of quotations.
