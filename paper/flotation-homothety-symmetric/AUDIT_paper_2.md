Curated by Paata Ivanisvili

# Referee report 2: `paper/flotation-homothety-symmetric/main.tex` (N123)

21 December 2026, Pacific time. Started 17:19; this file: final version, 17:36.

- First version read (17:19): md5 `24f89835946f074d403d25c012845fc9`.
- Audited version, frozen at 17:22: md5 `a62faf677aa763cea1bb422a3d2e1957`. The diff to the first version (10 places: Theorem 2.1, the arcs with the ends E_+ and E_-, Lemma 4.2, Section 6.2, "sign changes", Lemma 7.2) was read line by line; all changes are correct and make the text more precise.
- `main.tex` when this file was written: md5 `a62faf677aa763cea1bb422a3d2e1957`.

## Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 11

All numbered statements are correct as printed, and all proofs are complete. The eleven minor points concern credits, exact hypotheses of quoted results, one missing full stop, and two clarifications. The replacements are in Section 5 and in `code_audit2/fixes.diff` (md5 `4c52aa9a780486af3a8a4adccf4f16be`). All of them together were tested on a copy: `patch -p1` applies to the frozen version, and the result compiles with no warning, no overfull box and no undefined reference (16 pages, before 15).

## 1. Proofs, statement by statement (re-derived by me)

| Statement | Result | What was checked |
|---|---|---|
| Thm 2.1 (Meyer, Reisner) | OK | **Source opened** (statement and proof read). Hypotheses of Theorem 3 of the 1991 paper: K is a 0-symmetric convex body in R^n and 0 < delta < \|K\|/2, nothing else. Its parts: (a) a 0-symmetric convex body K_delta in K with \|H^+ n K\| = delta for every support hyperplane H; (b) K_delta is strictly convex; (c) K_delta is of class C^2 if K is smooth and strictly convex (not used); (d) every boundary point x is the centroid of H n K for every support hyperplane H at x. n = 2 is included. The proof treats the general case by a decreasing approximation. The paper quotes (a), (b), (d) correctly. The remarks on Ball and Dupin are correct. |
| Lemma 2.2 | OK | h_L = t_delta by (a), so L = K_delta; 0 < lambda < 1 from 0 < t_delta < h_K. |
| Lemma 2.3 | OK | signs of both derivatives; the remainder is uniform in tau; only two points of the line are boundary points, because the line meets the interior. |
| Lemma 3.1 | OK | (i) c = 0 and c != 0; (ii) dim V = 4 by (i); (iii) at most two forms for each rational interval; uncountably many disjoint arcs. (i) and (iii) hold without symmetry; used so in Section 6. |
| Prop. 3.2 | OK | the start form is strictly unimodal and not in Z; open and closed along the path; a unimodal function that is constant on no interval is strictly unimodal; density of the complement of Z. |
| Lemma 4.1 | OK | the chord length is strictly concave, so at most two chords parallel to v have length \|v\|; both ends of the chord with the midpoint lambda p belong to the intersection of the boundary with its translate by 2 lambda p. |
| Lemma 4.2, (4.1) | OK | orientation (left and right) checked; injectivity modulo 2 pi, then on R; alpha_+ - alpha_- < pi needs lambda > 0. |
| Lemma 4.3, Thm 1.1 | OK | Step 1: the representative with (I) or (II) exists because of 0 < alpha_+ - alpha_- < pi; both sets are open intervals; at most one zero of each kind, at least two in total. Step 2: phi_1 = M, phi_2 = m. Step 3: sign on four compact arcs and off U_1, U_2 is stable; exactly one zero in each U_i. |
| Remark 4.4 | OK | hexagon: h(theta) rho(theta+pi/2) = 3^{1/2}/2 on [-30, 30] degrees, so it is a solution of the limiting equation. |
| Cor. 1 | OK | (a)<=>(b) with the inverse map; (b)=>(c) by Lemma 2.3 (V' = 0); it is Lemma 7 of the 1989 paper (opened; it needs B strictly convex, 0 in int B: satisfied); (c)=>(d)=>(b). |
| Section 6.1, (6.1), Cor. 2 | OK | bathtub argument, strict convexity, the sign in the complement formula, centre of symmetry = centroid; the case delta = \|K\|/2. |
| Lemma 6.1, (6.2) | OK | t' is the mean of tau; delta g' = (2/3) l^3 e'. |
| Lemma 6.2 | OK | sign in the divergence theorem; end points of A; derivative of max(w,0). Numerically for a body without symmetry, densities 0.2, 0.5, 0.8: both identities hold with 6 to 8 digits, and the integrals of L dQ over the whole boundary vanish. |
| Lemma 6.3 | OK | no node, one node, two nodes in A and in A*; the affine function through p_1, p_2 is negative at both ends of the chord, hence at c; signs on all three parts. |
| Section 6.4, Thm 1.2 | OK | four simple zeros at the start; the limit has at most four sign changes, then Lemma 6.3; G' = r d - h a - h' b; a continuous map of the circle into a countable set is constant. |
| Lemma 7.1 | OK | difference of the squared R^p-components 4 s sigma sin cos > 0; equality case. For p = 1 or q = 1 the component w_p or w_q is missing, nothing changes. Numerically (p,q) = (1,2), (2,1), (2,2): the sign is right, and for ellipsoids the mean is lambda h'. |
| Lemma 7.2 | OK | rho'/rho = tan(beta-phi); (b) also at the end points of J. |
| Lemma 7.3 | OK | (i): the distance d is uniform for tau' >= tau_0; only here strict convexity is needed. (ii) and both bounds; for p = 1 or q = 1 the exchange of the factors is still allowed. The exit point argument on the lines u + R eta is correct in all dimensions n >= 2. |
| (N1), (N2) | OK | h_mu' = mu^{-1} sin(phi) x_1(psi) (g(psi) - mu^2); cos(psi)/cos(phi) <= max(1, mu); the hypotheses pass to T_mu K with the same lambda. |
| Lemma 7.4 | OK | factor 1/n; a.e. convergence after passing to a subsequence; (b^- + b^+)(2a + b^- - b^+) >= 2 a b^-; both ends 0 and pi/2; for n = 3 the sphere Omega is a circle and the argument is the same; corners of the boundary do no harm (upper semicontinuity of the normals). |
| Lemmas 7.5, 7.6 | OK | \|phi-gamma\| < min(phi+gamma, pi-phi-gamma); largest element of U and smallest of V exist because C is closed in (0, pi/2) and misses pi/4. Exhaustive check on grids with 2 to 39 steps: no violation. |
| End of Section 7.5 | OK | r_phi = r on I (open, closed, connected). Cases: a > 0 with gamma_0 <= b; b < gamma_0 with a + gamma_0 <= pi/2 or > pi/2; a = 0, b < pi/2. In each case the points a, b used in (7.11) are in I. Exhaustive check on grids up to 40 steps with half steps: only [0, pi/2]. |
| Section 8, Thm 1.4 | OK | reduction to delta <= \|K\|/2 changes only the positive factor; the function Lambda; Y is compact and f is continuous on it; the levels [s_1, s_2] stay away from 0, also for t = 0; r_s is constant in s; gamma(phi) = pi/2 is allowed; the set of critical points is open and closed with a uniform step. |
| p = q = 1 | OK | excluded in Theorem 1.3 (n >= 3), contained in Theorems 1.1 and 1.2 as stated. The proofs of Sections 7 and 8 work for it, too. |

Consistency test: at the disc the linearized equations have no kernel for the body of buoyancy in the modes 3 to 59 for all half-angles in (0, pi), with or without symmetry, and none for the body of flotation in even modes; in the odd mode 5 there is one density in (0, 1/2) with a kernel. This agrees with Theorems 1.1 and 1.2 and with the known counterexamples without symmetry.

## 2. Literature

**Nothing is claimed as new that I found to be known.** Searches (arXiv, web, 21 December 2026): homothety conjecture; homothetic floating bodies; bodies of flotation and of buoyancy; outer (dual) billiards with a homothetic invariant curve; centroid bodies. The state of the conjecture is described correctly: the 2026 manuscript of Rodriguez Marcondes and Stancu says (Section 2.1) "In its larger generality, the conjecture remains open for centrally-symmetric convex bodies", and the report of the Banff workshop 26w5574 (April 2026) names only the theorem near the disc.

| Source | Opened | Result |
|---|---|---|
| ANRSY | full text | quotation on p. 94 word for word; [5] is Schuett, Werner 1994; Theorems 1.1, 1.2 as described |
| Meyer, Reisner 1991; 1989 | full text | see above; 1989, Lemma 3 (cap volume D(t,u) = f(t), 0 in int K) and Lemma 7 as described |
| Schuett, Werner 1994 | review, abstract | sequence delta_k -> 0, same centre of homothety: as described |
| Stancu 2006, 2009 | abstract; full text | 2006: class C^4; 2009, Corollary 3.2: class C^2_+; both "with respect to the same center of homothety" (Fix 4) |
| Werner, Ye 2011 | arXiv version | Theorems 1, 2 as described; the paper assumes that the centre is the centroid (Fix 4) |
| Petty 1955 | p. 278, 279 | (5.5): the curve of constant curvature is the dilated centroid curve; p. 279: the statement needed is announced, "this will be shown elsewhere" (Fix 6) |
| Balestro, Martini, Shonoda | arXiv version | Theorem 6.2: constant Minkowski curvature of the unit circle implies Euclidean |
| Reuter | arXiv version | Theorem 1 as described |
| Chen (two preprints) | full text, statements | Corollary 10.3 as described, but much more is claimed there (Fix 2) |
| Shaw | abstract, workshop report | the report states the result as Theorem 18, in a stronger form (Fix 3) |
| Zawalski | arXiv version | Question 2 word for word; Sections 2.3 and 3.3 as described |
| Fish, Ryabogin, Sun, Yaskin | arXiv version | Theorems 5.1, 5.2 as described |
| Rodriguez Marcondes, Stancu | full text | the statement is in Section 2.1, not in Section 1 (Fix 5) |
| Outer billiards: Tabachnikov 1994, 2008; Bialy 2024; Bialy, Mironov 2025; Berezovik, Bialy; Bialy, Mironov, Shalom; Arnold, Tabachnikov; Jeronimo-Castro | review; full texts | as described; two credits are missing (Fixes 7, 11), one question can be answered (Fix 8) |

Bibliographic data of all entries were compared with the DOI registration or with zbMATH: no error. Not opened: Day 1947, Martini and Swanepoel, Barany and Larman, Schuett and Werner 1990, Busemann and Petty 1956, Tabachnikov 1995, Bialy and Tsodikovich, Schneider's book (used for standard facts or quoted through the survey).

## 3. The abstract of A. Stancu, "On the planar homothety conjecture" (Szeged, May 2025)

**It is the published theorem near the disc, [ANRSY, Theorem 1.1]. It does not have to be cited separately**, and no fix is needed.

1. Text: "We will present a positive partial result on the planar homothety conjecture stating that the curve of flotation is homothetic to the boundary of the convex body K for some arbitrary density of the body in (0,|K|/2) if and only if the convex body is an ellipse." Read literally, without further hypotheses, this contradicts Theorem 1.2 of the same five authors (non-elliptic solutions without symmetry). So the abstract omits hypotheses.
2. Dates and earlier texts: the Oberwolfach report 58/2024 (December 2024) contains an extended abstract of the same five authors (Yaskin, "Two results on the homothety conjecture for convex bodies of flotation on the plane") with "Theorem 1. For every D in (0,1/2), there is gamma > 0 such that if K_delta = lambda K, ... K is origin symmetric, and (1-gamma)B in K in (1+gamma)B, then K is an ellipse"; the introduction of that report calls it "a partial positive answer" in "the planar and symmetric case". The paper was received on 24 December 2024, accepted on 7 January 2025 and online from 14 January 2025. The talk in Szeged was on 31 May 2025 (file of the abstract: 16 May 2025). The negative half of the paper was presented by Ryabogin on 22 July 2025 (Mathematical Congress of the Americas, "On a homothety conjecture for floating bodies, a counterexample"); that abstract also omits "close to the disc".
3. Later texts of the same authors know no stronger result: Rodriguez Marcondes and Stancu, 11 February 2026 (Section 2.1: true "if K is centrally-symmetric and close to a Euclidean ball", open for centrally-symmetric bodies in general); the report of the workshop 26w5574, organized by Ryabogin, Yaskin and others, April 2026 ("origin-symmetric and sufficiently close to the unit ball"); Yaskin, lecture at Tongji University, 4 June 2026 ("for symmetric convex bodies close to the disk"); Fish, Ryabogin, Sun, Yaskin, October 2026 (only the published paper is cited).

## 4. Issues (all MINOR)

1. **F1**, Section 7.4, display before "By (N2) this is": the full stop is missing.
2. **F2**, Section 1.3 and Section 9: for centroid bodies (delta = |K|/2) the first preprint of Chen claims the theorem for all convex bodies if 3 <= n <= 25 or n is large (Theorem 1.1 there), and the second one for all n. The text mentions only unconditional bodies; the rest is hidden in the bibliography. The first open problem contains this case without a remark.
3. **F3**, Section 1.3: there is a written source for Shaw's theorem (Theorem 18 of the workshop report), and the neighbourhood is uniform for delta in compact subintervals.
4. **F4**, Sections 1.3 and 9: hypotheses of Stancu (C^4 in 2006, C^2_+ in 2009) and the prescribed centre of homothety in all three papers. In Werner and Ye it is the centroid ("homothetic to K_delta is meant with 0 as the center of homothety", 0 the centre of gravity), so their theorem does not cover an arbitrary centre.
5. **F5**, Section 1.1: wrong section number for Rodriguez Marcondes and Stancu.
6. **F6**, Section 1.3: Petty states the planar theorem on centroid bodies without proof; the relation to "constant Minkowski curvature" in the cited Theorem 6.2 is not explained.
7. **F7**, Section 1.3: the characterization of Radon curves by 4-periodic orbits is credited by Berezovik and Bialy to Bialy, Bor and Tabachnikov (2022).
8. **F8**, Section 1.3: the question of Jeronimo-Castro has an answer, which should be said: yes by [ANRSY, Theorem 1.2], not among origin-symmetric bodies by Corollary 1. (By Lemmas 1 and 2 of Werner and Ye every solution of K_delta = lambda K is strictly convex and of class C^1, so every support line of K_delta cuts off exactly delta and is bisected.) The sentence before it repeats Section 1.2 and can go.
9. **F9**, Section 1.1: for delta < |K|/2 the set K_delta is not always a convex body (triangle, delta > (4/9)|K|: it is empty).
10. **F10**, Section 7.1: the standing assumption n = p + q >= 3 of Sections 7 and 8 is not stated there.
11. **F11**, Section 1.3: for algebraically integrable outer billiards the final result is that of Glutsyuk and Shustin (2018).

Writing: author line, acknowledgment, PDF data and the ban on other names are respected. No undefined symbol, no unused macro, no unused reference, no overfull line. Title and abstract are accurate and claim nothing beyond the theorems.

Files: `main.pdf` belongs to the frozen `main.tex` (same text as my own compilation).

Outside this paper: the abstract of the companion paper `paper/flotation-homothety` still lists "the symmetric case for a single density without closeness to an ellipse" as open; this has to be changed when this paper appears.

## 5. Exact replacements (each old text occurs exactly once in the frozen version)

**F1** OLD

```tex
\omega_1\bigl((\varrho^-)^n-(\varrho^+)^n\bigr)\,d\omega
\end{equation}
```

NEW

```tex
\omega_1\bigl((\varrho^-)^n-(\varrho^+)^n\bigr)\,d\omega .
\end{equation}
```


**F2a** OLD

```tex
it is positive near the ball by Reuter \cite[Theorem~1]{Reu}, and Chen (unrefereed preprint \cite[Corollary~10.3]{Che}) proves it for all bodies with an unconditional linear image, a class that contains the bodies of Theorem~\ref{thm:buoy}.
```

NEW

```tex
it is positive near the ball by Reuter \cite[Theorem~1]{Reu}. Two unrefereed preprints of Chen claim it for all bodies with an unconditional linear image \cite[Corollary~10.3]{Che}, a class that contains the bodies of Theorem~\ref{thm:buoy}, for all convex bodies if $3\le n\le25$ or $n$ is large \cite[Theorem~1.1]{Che}, and for all convex bodies in all dimensions \cite{Che2}.
```

**F2b** OLD

```tex
\bibitem[Ch]{Che}
S. Chen, \emph{Rigidity and iteration of centroid bodies}, unrefereed preprint, 2026, \href{https://doi.org/10.5281/zenodo.23903157}{doi:10.5281/zenodo.23903157}. For all convex bodies the statement is claimed in another unrefereed preprint of the same author, \href{https://doi.org/10.5281/zenodo.23913896}{doi:10.5281/zenodo.23913896}.
```

NEW

```tex
\bibitem[Ch1]{Che}
S. Chen, \emph{Rigidity and iteration of centroid bodies}, unrefereed preprint, 2026, \href{https://doi.org/10.5281/zenodo.23903157}{doi:10.5281/zenodo.23903157}.

\bibitem[Ch2]{Che2}
S. Chen, \emph{Classification of fixed points of the centroid body operator}, unrefereed preprint, 2026, \href{https://doi.org/10.5281/zenodo.23913896}{doi:10.5281/zenodo.23913896}.
```

**F2c** OLD

```tex
near the ball its answer is positive \cite{ANRY21}.
```

NEW

```tex
near the ball its answer is positive \cite{ANRY21}. For $\delta=\frac12|K|$ the second question is the one on centroid bodies in Section~\ref{ss:known}, for which \cite{Che2} claims a positive answer.
```


**F3a** OLD

```tex
For the other values of $\delta$ we know only one result: in a lecture \cite{Sh} V.~Shaw announced that for every $\delta\in(0,\frac12|K|)$ a planar convex body $K$, symmetric or not, is an ellipse if it is homothetic to $B_\delta(K)$ and close enough to the disc, depending on $\delta$.
```

NEW

```tex
For the other values of $\delta$ we know only one result, which V.~Shaw presented in a lecture \cite{Sh} and which is stated in the workshop report \cite[Theorem~18]{BIRS}: a planar convex body $K$, symmetric or not, is an ellipse if $B_\delta(K)=\lambda K$ with $\lambda>0$ and $K$ is close enough to the disc, uniformly for $\delta$ in compact subintervals of $(0,\frac12|K|)$.
```

**F3b** OLD

```tex
\bibitem[MS]{MS06}
```

NEW

```tex
\bibitem[KRTYZ]{BIRS}
A. Koldobsky, D. Ryabogin, K. Tatarko, V. Yaskin, and A. Zvavitch, \emph{Applications of harmonic analysis to convex geometry}, report of the workshop 26w5574, Banff International Research Station, 26 April to 1 May 2026, \url{https://www2.birs.ca/workshops/2026/26w5574/report26w5574.pdf}.

\bibitem[MS]{MS06}
```


**F4a** OLD

```tex
Stancu \cite{Sta06,Sta09}, for bodies with a boundary of class $C^2_+$, and Werner and Ye \cite[Theorem~2]{WY11}, for all convex bodies, proved that there is $\delta(K)>0$ such that $K$ is an ellipsoid if $K_\delta$ is homothetic to $K$ for some $\delta\le\delta(K)$.
```

NEW

```tex
Stancu, for bodies with a boundary of class $C^4$ \cite{Sta06} and of class $C^2_+$ \cite[Corollary~3.2]{Sta09}, and Werner and Ye \cite[Theorem~2]{WY11}, for all convex bodies, proved that there is $\delta(K)>0$ such that $K$ is an ellipsoid if $K_\delta$ is homothetic to $K$ for some $\delta\le\delta(K)$; here the centre of homothety is prescribed (in \cite{WY11} it is the centroid of $K$).
```

**F4b** OLD

```tex
By \cite{WY11} this is true if $D_0$ is allowed to depend on $K$.
```

NEW

```tex
By \cite{WY11} this is true if $D_0$ is allowed to depend on $K$ and the centre of homothety is the centroid.
```


**F5** OLD

```tex
see also \cite[Section~1]{RMS}
```

NEW

```tex
see also \cite[Section~2.1]{RMS}
```


**F6** OLD

```tex
For $n=2$ the answer is positive; this goes back to Petty \cite{Pet55}, and a proof is in \cite[Theorem~6.2]{BMS19}.
```

NEW

```tex
For $n=2$ the answer is positive; this was stated without proof by Petty \cite[p.~279]{Pet55}, and a proof is in \cite[Theorem~6.2]{BMS19}. (There the condition is that the unit circle of a normed plane has constant Minkowski curvature; this is the same by \cite[(5.5)]{Pet55}.)
```


**F7a** OLD

```tex
if and only if it has an invariant curve of $4$-periodic orbits \cite{BB26}, and
```

NEW

```tex
if and only if it has an invariant curve of $4$-periodic orbits (\cite[Section~3.3]{BBT}; see \cite[Section~1]{BB26}), and
```

**F7b** OLD

```tex
\bibitem[BM]{BM25}
```

NEW

```tex
\bibitem[BBT]{BBT}
M. Bialy, G. Bor, and S. Tabachnikov, \emph{Self-B\"acklund curves in centroaffine geometry and Lam\'e's equation}, Comm. Amer. Math. Soc. \textbf{2} (2022), 232--282, \href{https://doi.org/10.1090/cams/9}{doi:10.1090/cams/9}.

\bibitem[BM]{BM25}
```


**F8a** OLD

```tex
asked whether there are convex bodies other than ellipses with the property in Corollary~\ref{cor:billiard}(b), and he proved an analogous theorem on illumination bodies, for all $\delta$ at once.
```

NEW

```tex
asked whether there are convex bodies other than ellipses with the property in Corollary~\ref{cor:billiard}(b), and he proved an analogous theorem on illumination bodies, for all $\delta$ at once. By \cite[Theorem~1.2]{ANRSY} there are such bodies; by Corollary~\ref{cor:billiard} none of them is origin-symmetric.
```

**F8b** OLD

```tex
By Corollary~\ref{cor:billiard}, an invariant curve about an origin-symmetric table is a multiple of its boundary only if the table is an ellipse. Jer\'onimo-Castro
```

NEW

```tex
Jer\'onimo-Castro
```


**F9** OLD

```tex
is called the \emph{convex body of flotation}, or the convex floating body, of $K$; see \cite{BL88,SW90}.
```

NEW

```tex
is called the \emph{convex body of flotation}, or the convex floating body, of $K$; see \cite{BL88,SW90}. (If $K\ne-K$, it can be empty for $\delta$ close to $\frac12|K|$.)
```


**F10** OLD

```tex
In this section and in the next one $K\subset\R^n=\R^p\times\R^q$ is a convex body that is invariant under $\OO(p)\times\OO(q)$.
```

NEW

```tex
In this section and in the next one $p,q\ge1$, $n=p+q\ge3$, and $K\subset\R^n=\R^p\times\R^q$ is a convex body that is invariant under $\OO(p)\times\OO(q)$.
```


**F11a** OLD

```tex
in an algebraic and non-degenerate way \cite{Tab08}, or,
```

NEW

```tex
in an algebraic and non-degenerate way \cite{Tab08} (for polynomial integrals in general see \cite{GS18}), or,
```

**F11b** OLD

```tex
\bibitem[HSW]{HSW}
```

NEW

```tex
\bibitem[GS]{GS18}
A. Glutsyuk and E. Shustin, \emph{On polynomially integrable planar outer billiards and curves with symmetry property}, Math. Ann. \textbf{372} (2018), 1481--1501, \href{https://doi.org/10.1007/s00208-018-1726-4}{doi:10.1007/s00208-018-1726-4}.

\bibitem[HSW]{HSW}
```

