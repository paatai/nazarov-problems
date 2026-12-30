Curated by Paata Ivanisvili

# N054, paper "Gluing data, hidden continua and typical solutions": hostile reading of the passages changed in the merge

Started 2026-12-30 05:18 PST, finished 2026-12-30 05:39 PST. Independent reader; the two earlier audits were not opened. No file was changed except this report.
Read: merged paper `/tmp/w54g/merge/main.tex` (md5 `567549b50174477ce40c6fb0fa60c46f`, 16 pages); old paper `/tmp/w54g/main.tex` (md5 `2d98e1c10a2f93b3d4cc850bb43070a7`); merged sheet `/tmp/w54g/merge/sheet/problem.tex` (md5 `085ecf120eb082b7a42f2fbfbbfd2e07`); [Arc]; page images of [AB], pp. 101-105 and 108-112; the sheet before the merge only for a comparison word by word.

**Result.** No fatal and no major issue. The proof of Theorem 1.2(c) is complete, for S and for S(B), given the results that the paper quotes: (1.1) = part (B) of [N054] and (A1), (A2) from [Arc]. I did not check these quoted results; I did check Lemmas 2.1, 2.2 and 2.3, on which (c) rests. Five minor and five cosmetic issues; all have a replacement text below. All replacement texts were tested on private copies: the old text occurs exactly once, both files compile without errors, 16 and 41 pages as before.

## Table

| passage | verdict | what was derived |
|---|---|---|
| 1. Lemma 2.3 (`lem:cut`) | VALID | E \ Y_0 has more than \|Y_0\| components, each with its own horizontal edge. With \|j_h(z)-z\| < s/4: g' has points off the discs of radius s/2, all of them farther than 3s/4 from foreign centres; a point of g' at the distance 5s/8 would contradict this. (Issue 9, cosmetic.) |
| 2. Theorem 1.2(c) and its proof | VALID | Kernel bound with C = log(2k+2); cap <= exp(C-d_n^(-1/2)); area <= pi cap^2; a continuum of diameter >= r has capacity >= r/4; the limit N consists of local minima of the potential of nu', so it lies in one arc shorter than 1/k. Holds for S and S(B). "Dense" in Theorem 1.3(b) and "meager" here are no conflict. (Issue 5, cosmetic.) |
| 3. Section 6.3, second paragraph | VALID | alpha_theta, the injectivity (argument principle) and the limit derived. [AB]: p and q on p. 109, (20) on p. 110, the remark on arbitrary regions, Theorem 6 and footnote 3 on p. 112 say what is quoted. |
| 4. Section 1.6, two sentences after Theorem 1.5 | VALID WITH FIX | The first sentence follows from the proof of (b), if embeddings are compared near infinity. The second is not complete: one interval and two intervals have the same H and the same partners almost everywhere. (Issue 1, minor.) |
| 5. Definition 1.6, paragraph after it, end of Proposition 1.7 | VALID WITH FIX | Definition and paragraph are right. The last sentence of 1.7 is true, but not because of the listed data ("So"): two pairs of intervals have the same data and different trees; the reason is that N must be a point. (Issue 2, minor.) |
| 6. Section 1.8, first paragraph | VALID | By induction along chains the class of a typical nu in S(B) is the set of its images under az+b; a disc has no regular points, so only the mass is left. |
| 7. Section 5.3, Step 1 (first sentence), Step 4 (end) | VALID | A small translation is a motion of small size. The constant is lim m log\|h(z)/z\| = 0. |
| 8. Remark 7.2, last sentence | VALID | h outside of N and a conformal map of the insides, with equal constants there; a circle is not mapped to an ellipse by az+b. |
| 9. Section 1.10, conventions | VALID | Signs tested with the arcsine measure; they fit rho_+, F_±dz = ∓i pi dnu and U+iV = u_0 ∓ i theta. All 14 uses of "analytic arc" fit. (Issue 8, cosmetic.) |
| 10. Sheet, named parts of (M) and "What is open" | VALID WITH FIX | The new sentences agree with the paper. "Lines end" must refer to the complement of the support (issue 3, minor); two older sentences in (M)(b) are false as printed (issue 4, minor); N_n must be bounded (issue 7, cosmetic). |

Other changed places, read for context, no error found: Section 1.2 (range of s), Section 1.4 (text after Theorem 1.2), Theorem 1.3(b) without the constant, Section 1.9 (credit for N_D), Lemma 2.4 Steps 4 and 5 (|x| <= 3; loops gamma_j), Section 3 (g_n in B(w_n,3 delta_n)), Remarks 4.1 and 6.1, Section 6.1 (constant kappa).

## Issues

### Issue 1 (minor). paper, Section 1.6, after Theorem 1.5

The second sentence reads as the description of how "such foldings" differ, and as a description it is not complete. Foldings with the same H and the same partners for almost every v can also differ by the gluing of slits to each other; then the pair (X,u) and the solutions are different. Example: the equilibrium measures of [-2,2] and of [-b,-a] ∪ [a,b] both have H = 0 and v* = -v for almost every v. (For the same reason the comb in Theorem 1 of the sheet has the third function J.) The description is right for foldings with the same embedding near infinity. In the first sentence it has to be said that embeddings on different surfaces are compared near infinity; then it does follow from the proof of (b). No theorem uses these two sentences.

replace

```latex
If we do not distinguish foldings whose functions $H$ and whose partners agree for almost every $v$, up to a rotation of $J$ and an additive constant of $H$, every solution occurs in it only finitely often up to maps $z\mapsto az+b$; this follows from the proof of (b). Such foldings can differ by slits that are glued to themselves and by classes of points that are left out of $\mathcal L_0$.
```

by

```latex
If we do not distinguish two pairs for which, after a rotation of $J$ and after adding a constant to $H$, the functions $H$ and the partners agree for almost every $v$ and the normalized embeddings agree near $\infty$, every solution occurs in it only finitely often up to maps $z\mapsto az+b$; this follows from the proof of (b). The foldings of two such pairs can differ only by slits that are glued to themselves and by classes of points that are left out of $\mathcal L_0$, because the embeddings are injective. (If only $H$ and the partners agree for almost every $v$, the foldings can also differ by the gluing of slits to each other: the equilibrium measures of $[-2,2]$ and of $[-b,-a]\cup[a,b]$, $0<a<b$, both have $H=0$ and $v^*=-v$ for almost every $v$.)
```

### Issue 2 (minor). paper, last sentence of Proposition 1.7; paper, Section 7.1, end of the proof of Proposition 1.7

The statement is true, but it does not follow from the listed data ("So"). The data contain only levels at regular points of the support, not the levels of the zeros of the Cauchy transform off the support, that is, not the lengths of the vertical edges. Two pairs of intervals [-b,-a] ∪ [a,b] with different a/b have the same listed data and different plane trees. The true reason is Lemma 7.1: for these solutions N is always a point. The proof in Section 7.1 stops one step before.

paper, last sentence of Proposition 1.7: replace

```latex
So the combs of the solutions that are carried by finitely many disjoint analytic arcs, the plane trees of the solutions in $\cF$, and the foldings in Theorem~\ref{thm:embedding} up to sets of angles of length $0$, are natural.
```

by

```latex
Moreover, the combs of the solutions that are carried by finitely many disjoint analytic arcs, the plane trees of the solutions in $\cF$, and the foldings in Theorem~\ref{thm:embedding} up to sets of angles of length $0$, are natural.
```

paper, Section 7.1, end of the proof of Proposition 1.7: replace

```latex
If $\nu$ is carried by finitely many disjoint analytic arcs, all points of its support are regular.
```

by

```latex
If $\nu$ is carried by finitely many disjoint analytic arcs, all points of its support are regular. By Lemma~\ref{lem:regular} and $\partial N\subset\supp\nu$ this is impossible if $N$ is a full continuum. So for such $\nu$ the set $N$ is a point, $\nu'$ is the image of $\nu$ under a map $z\mapsto az+b$, and the combs of $\nu$ and $\nu'$ and, for $\nu\in\cF$, their plane trees are the same.
```

### Issue 3 (minor). sheet, (M)(d); sheet, end of "What this excludes, and what it does not exclude"; sheet, (M)(d), first sentence

On the sheet a line of steepest descent may pass through the support and ends at the level H(v) (Theorem 1). With this meaning H is one of the data named in (d), and for a typical solution in S(B) almost every line ends inside the disc, below the level at which it reaches the disc. So the sentence "only the mass and the levels at which the lines from infinity reach the disc are left" is true only if (d) speaks of the lines in the complement of the support, as Proposition 1.7 does. Also "the support of a typical solution is a disc" holds in S(B), not in S; and the paper defines the relation only for compact supports, which the sheet does not say.

sheet, (M)(d): replace

```latex
the levels, up to one additive constant, at which the lines of steepest descent from infinity end;
```

by

```latex
the levels, up to one additive constant, at which the lines of steepest descent from infinity reach the support or end at a zero of $\mathcal C\nu$ off the support;
```

sheet, end of "What this excludes, and what it does not exclude": replace

```latex
This is an abstract statement: the support of a typical solution is a disc, and of the data named in (d) only the mass and the levels at which the lines from infinity reach the disc are left. We do not know explicit natural data that determine a typical solution.
```

by

```latex
This is an abstract statement: the support of a typical solution in $\mathcal S(B)$ is the closed disc, and of the data named in (d) only the mass and the levels at which the lines from infinity reach the disc are left. We do not know explicit natural data that determine a typical solution in $\mathcal S(B)$.
```

sheet, (M)(d), first sentence: replace

```latex
We write $\nu\sim\nu'$ if there are full continua (or points) $N,N'$ without charge,
```

by

```latex
For solutions with compact support we write $\nu\sim\nu'$ if there are full continua (or points) $N,N'$ without charge,
```

### Issue 4 (minor). sheet, (M)(b)

Two older sentences are false as printed: every density is bounded from below by 0, and every smaller domain outside of the disc is free of charge, too. The paper has corrected both, the sheet has not.

sheet, (M)(b): replace

```latex
and again there is no arc with a density bounded from below.
```

by

```latex
and again there are no such $\gamma$ and $c$.
```

sheet, (M)(b): replace

```latex
For a typical solution in $\mathcal S(B)$ no domain is free of charge except the outside of the disc;
```

by

```latex
For a typical solution in $\mathcal S(B)$ every domain that is free of charge lies outside of the disc;
```

### Issue 5 (cosmetic). paper, Section 4, proof of (c), "The potentials"

"Hence" passes over large |w|: there the integral of log^+|z-w| d mu(z) is not bounded, and one needs that the left side is 0 and that log(1/kappa)+C >= 0. The constant C in the definition of E_n has to be the one of the next estimate. The result is right.

paper, Section 4, proof of (c), "The potentials": replace

```latex
hence $\int\log^+\frac1{|z-w|}\,d\mu(z)\le\log\frac1\kappa+C$ for all $w$.
```

by

```latex
hence $\int\log^+\frac1{|z-w|}\,d\mu(z)\le\log\frac1\kappa+C$ for $|w|\le k+2$; for $|w|>k+2$ the left side is $0$, and $\log\frac1\kappa+C\ge0$, because $\kappa\le k+1$.
```

paper, Section 4, proof of (c), "The potentials": replace

```latex
$|\widehat U_{\sigma_n}(z)-\widehat U_{\nu'}(z)|>Cd_n+d_n^{1/2}$. For $|z|\le k+1$
```

by

```latex
$|\widehat U_{\sigma_n}(z)-\widehat U_{\nu'}(z)|>Cd_n+d_n^{1/2}$, with the constant $C$ of the next estimate. For $|z|\le k+1$
```

### Issue 6 (minor). sheet, "Novelty and credit for (M)"

Not one of the named parts, but it contradicts [AB, p. 112, footnote 3] ("Stated in Nevanlinna [6] and proved in Sario [9]") and the new text of Section 1.9 of the paper.

replace

```latex
The relation between removable sets and injective functions in (e) is due to Ahlfors and Beurling \cite{AB50}.
```

by

```latex
The relation between removable sets and injective functions in (e) is \cite[Theorem~6]{AB50}; it was stated by Nevanlinna and proved by Sario, as Ahlfors and Beurling say there on p.~112.
```

### Issue 7 (cosmetic). sheet, "Proofs of (M) in brief", (M)(b)

Without a common bound the sets N_n can leave every disc and have no limit; the paper has N ⊂ {|z| <= k}.

replace

```latex
If solutions $\nu_n$ with such sets $N_n$ of diameter at least $\frac1k$, and with neighbourhoods of the width $\frac1k$, converge to $\nu'$, then the potentials converge off sets whose capacity tends to $0$.
```

by

```latex
If solutions $\nu_n$ with such sets $N_n\subset\{|z|\le k\}$ of diameter at least $\frac1k$, and with neighbourhoods of the width $\frac1k$, converge to $\nu'$, then in $\{|z|\le k+1\}$ the potentials converge, after small motions, off sets whose capacity tends to $0$.
```

### Issue 8 (cosmetic). paper, Section 1.10

"Rectifiable arc" (Theorem 1.2(a), (b)) is not explained. With the rule "an arc without further words is a C^1 arc" one may read "C^1 arc"; the proof works for all Jordan arcs of finite length.

replace

```latex
An \emph{analytic arc} is an arc that is contained in a longer open real-analytic arc.
```

by

```latex
An \emph{analytic arc} is an arc that is contained in a longer open real-analytic arc. A \emph{rectifiable arc} is a Jordan arc of finite length.
```

### Issue 9 (cosmetic). paper, proof of Lemma 2.3, first paragraph; paper, proof of Lemma 2.3, second paragraph

T has to be the tree with the new vertices; otherwise no horizontal edge of T "ends" at a point of Y_0, and the choice of s ("each of them meets only those horizontal edges of T that end at its centre") is impossible. The reason for "more than |Y_0|" is not printed. The proof is right.

paper, proof of Lemma 2.3, first paragraph: replace

```latex
Add the points of $Y_0$ as vertices of degree $2$ with two horizontal edges.
```

by

```latex
Add those points of $Y_0$ that are not vertices as vertices of degree $2$ with two horizontal edges, and call the new tree $T$ again.
```

paper, proof of Lemma 2.3, second paragraph: replace

```latex
There are more than $|Y_0|$ of them, because the closure of every component of $E\setminus Y_0$ contains at least one horizontal edge of $T$.
```

by

```latex
There are more than $|Y_0|$ of them, because $E\setminus Y_0$ has more than $|Y_0|$ components, and the closure of each of them contains at least one horizontal edge of $T$.
```

### Issue 10 (cosmetic). sheet, "Paper with the complete proofs of (M)"

Passages, among them Theorem 1.2(c) with its proof, were added after the two audits; the line should say so. (I have not seen the audits and say nothing about them.)

replace

```latex
version~1.1, 16~pp.; paper final, passed two independent paper audits).
```

by

```latex
version~1.1, 16~pp.; version~1 had two independent paper audits, and the passages changed or added after them, among them Theorem~1.2(c), were read by a third independent reader).
```

# Derivations

## Passage 1. Lemma 2.3

*Number of arcs.* If E has n >= 1 components, E \ Y_0 has n + |Y_0| > |Y_0| components. With the points of Y_0 as vertices, every closed component is a union of closed horizontal edges, and different components have different edges. T_h has as many horizontal edges as T, and every vertex of T_h has at most one horizontal edge, so every horizontal edge is one arc of nu_h. So nu_h fills more than |Y_0| arcs. Correct.

*Position of the arcs.* Lemma 2.2 with s/4 gives |j_h(z)-z| < s/4 off the discs D(y,s/4). For |w-y| > s/2 (all y in Y) the winding number of j_h(boundary of D(y,s/4)) about w is 0, so w is taken once: the complement of the image lies in the discs D(y,s/2). Correct.
A point p of g' outside of the discs D(y,s/2) is j_h(z) with z in e and |p-z| < s/4. Correct, because the identity of the combs respects the horizontal edges.
Such points exist: the discs D(y,s) are disjoint and none contains e, so the connected set e is not contained in the union of the discs of radius 3s/4; a point z_0 of e outside of them has |j_h(z_0)-y| > 3s/4 - s/4 = s/2. Correct.
If y is not an end point of e, then D(y,s) does not meet e, so |z-y| >= s and |p-y| > 3s/4. If g' met D(y,s/2), it would contain a point at the distance 5s/8 from y; this point has a distance >= 2s - 5s/8 > s/2 from the other centres, so it is outside of all discs D(.,s/2), and its distance from y is 5s/8 < 3s/4, a contradiction. Correct.
So g' lies in the s-neighbourhood of e. The case that Y is empty (one arc, no cut) is trivial and gives no trouble.

## Passage 2. Theorem 1.2(c) and its proof

*Basis.* Lemma 2.1 (complete metric): the sets V_s give a separated uniform structure with a countable base; for a Cauchy sequence the composed motions Q_n have sizes at most 2^{-n-3}, and (Q_n)_* nu_n converges in total variation; S is closed in the non-zero measures by (1.1). Correct, given (1.1). So Baire's theorem holds in S and in its closed subset S(B).

*Reduction.* A compact N with a neighbourhood on which the potential is >= u_0 has such a neighbourhood of width 1/k for large k; so every exceptional nu is in some H_k. The good nu' (in F_0, all arcs of diameter < 1/k) are dense in S by Lemma 2.3, and those with arcs in B are dense in S(B) by the first lines of the second paragraph of the proof of (b). If no good nu' is in the closure of H_k, the closures of H_k (in S) and of H_k ∩ S(B) (in S(B)) are nowhere dense. S(B) is closed in S, so Baire's theorem holds in it. Correct for S and for S(B).

*Motions.* From nu_n -> nu' and (2.1) we get motions S_n with sizes s_n -> 0 and ||(S_n)_* nu_n - nu'|| -> 0. |S_n(z)-S_n(w)|/|z-w| lies in [1-s_n,1+s_n]; log^+ is 1-Lipschitz in |w|; so the integrands differ by at most -log(1-s_n)+s_n <= (7/3) s_n, and the potentials by (7/3) s_n (nu'(C)+d_n). Correct (both potentials are -infinity at the same points).

*Bound of the kernel.* For |z| <= k+1: log|z-w|-log^+|w| <= log(k+2). If |w| <= 2k+2, then log^+|w|-log|z-w| <= log(2k+2)+log^+(1/|z-w|); if |w| > 2k+2, then |z-w| >= |w|/2 and the difference is at most log 2. So C = log(2k+2) works. (Also tested on 8 million random pairs.) Correct.

*Capacity.* With the same C in the definition of E_n: int log^+(1/|z-w|) d|sigma_n-nu'|(w) > d_n^{1/2} on E_n. Frostman: the potential of the equilibrium measure mu of K is <= log(1/kappa) everywhere. For |w| <= k+2 we have log^+(1/t) = log(1/t)+log^+ t with t <= 2k+3; for |w| > k+2 the integral of log^+(1/|z-w|) d mu(z) is 0, and log(1/kappa)+C >= 0 because kappa <= k+1. So the bound log(1/kappa)+C holds for all w with C = log(2k+3). Tonelli gives d_n^{1/2} <= d_n (log(1/kappa)+C), so kappa <= exp(C-d_n^{-1/2}) =: kappa_n -> 0. E_n is a Borel set, and area(K) <= pi cap(K)^2; so area(E_n) <= pi kappa_n^2. If d_n = 0, then E_n is empty. Correct; the word "hence" jumps over large |w| (issue 5).

*Values on N.* diam S_n(N_n) >= (1-s_n)/k > 1/(2k) > 2r. The component of S_n(N_n) ∩ closed disc(z_n,r) that contains z_n reaches the circle, so it is a continuum of diameter >= r and of capacity >= r/4 > kappa_n for large n; it lies in |z| <= k+1. So it has a point y_n outside of E_n, where |U_{nu'}(y_n)-u_n| <= C(s_n+d_n)+d_n^{1/2}. The limit argument and the continuity of the potential of nu' give the value u_0 on N. Correct.

*Values near N.* dist(S_n^{-1}(z),N_n) <= s_n+dist(z,N)+d_H(N,N_n) < 1/k for large n; the point z has |z| < k+1/k <= k+1, so E_n covers the right set. The set of points that are in E_n for all large n has area 0. Correct.

*Contradiction.* The complement of finitely many disjoint arcs is connected, the potential of nu' is harmonic there and tends to infinity at infinity, so there is no local minimum off the arcs. N lies in one arc of diameter < 1/k, but diam N >= 1/k. Correct.

*Consistency with Theorem 1.3(b).* No conflict: the exceptional set is the union of the nowhere dense sets H_k and can be dense. Already every nu in F_0 is in it (take for N a compact subarc of an arc), and F_0 is dense. In the construction of Theorem 1.3(b) the continua lie in discs of radius 2s_1 = s/10, so for small s they are too small for a fixed H_k, as they must be.

## Passage 3. Section 6.3, second paragraph (parallel slit maps)

*Formula.* e^{i theta}(cos theta - i sin theta) = 1, so p_theta = z + ... . e^{i theta} cos theta = (e^{2i theta}+1)/2 and i e^{i theta} sin theta = (e^{2i theta}-1)/2, so alpha_theta = (alpha+beta)/2 + e^{2i theta}(alpha-beta)/2 (also checked symbolically). Test: outside of |z| = t we have p = z+t^2/z, q = z-t^2/z and p_theta = z+e^{2i theta}t^2/z, the slit map in the direction theta. Correct.

*Injectivity.* Im(e^{-i theta}p_theta) = cos theta Im p - sin theta Re q, and Im p, Re q are constant on every boundary curve. The curves are analytic, so p, q are analytic up to the boundary. For w off the segments the winding number of the image of the boundary about w is 0, so there are as many w-points as poles, that is one. A value on a segment cannot be taken twice in the open domain, because then values near it and off the segments would be taken twice. Correct.

*Limit.* f(X) contains infinity and has a compact non-empty complement; the normalized injective functions form a normal family, the linear relations pass to the limit, and by Hurwitz the limits are injective. Correct.

*What [AB] says (page images).* p. 109: p = 1/(z-z_0)+a(z-z_0)+..., q = 1/(z-z_0)+b(z-z_0)+... for a region bounded by finitely many analytic curves, horizontal and vertical slits, and D(p-q) = 2 pi (a-b). p. 110, (20): M_D(z_0,Omega) = sqrt((a-b)/2). p. 112: "the relations (20) and (23) remain valid for arbitrary regions Omega if p and q are defined as limits of the corresponding functions for an approximating sequence of regions with analytic boundary"; Theorem 6: "A set E is a null-set of class N_D if and only if every univalent function in the complement of E is linear"; footnote 3: "Stated in Nevanlinna [6] and proved in Sario [9]"; and "The former [N_D] has previously been considered by Nevanlinna [6] and Sario [9]". p. 101: "the transition to z_0 = infinity is always trivial"; p. 105: M vanishes identically as soon as it vanishes at a point. So alpha = beta gives M_D = 0, hence N_D, hence by Theorem 6 only Moebius maps. The quotation is correct, and so is the credit in Section 1.9.

*Conclusion.* If N is not removable, alpha - beta is not 0, the numbers alpha_theta, 0 <= theta < pi, are different, the maps p_theta∘f are normalized and different, and (b) leaves only finitely many of them. Correct.

## Passage 4. Section 1.6, the two sentences after Theorem 1.5

*First sentence.* I repeated the proof of (b) for two foldings F, F' whose functions H and whose partners agree for almost every v (after a rotation and a shift), with normalized f on X and f' on X'. (6.2) holds for both with the same kappa, so |a| = 1 and (f')^{-1}∘A∘f is a rotation v -> v+v_0 near infinity; the argument with H(v) > H'(v+v_0) works with O' in place of O; so v_0 belongs to the finite group Sigma of the common data, and v_0 determines f' near infinity. So there are at most |Sigma| possible germs of f' at infinity. The sentence is true if two pairs are counted as one when their foldings are not distinguished and their embeddings agree near infinity. (This is the only possible meaning, because f and f' live on different surfaces; it should be said.)

*Second sentence.* "Such foldings can differ by slits that are glued to themselves and by classes of points that are left out of L_0" is not a complete description of "such foldings". Counterexample: J = R/2 pi Z. The equilibrium measure of [-2,2] belongs to H = 0 with v* = -v. The equilibrium measure of [-b,-a] ∪ [a,b], 0 < a < b, belongs to H = 0 except H(±pi/2) = h > 0, again with v* = -v; the sides of the slit at pi/2 are glued to the sides of the slit at -pi/2, not to themselves. Both are locally finite foldings with a compact X, nothing is left out of L_0, and H and the partners agree for almost every v. The solutions are not images of each other, and h depends on a/b (h = 0.549 for a/b = 1/2, h = 0.100 for a/b = 1/10; ends of the lines computed from cos 2v = (2x^2-a^2-b^2)/(b^2-a^2)). So "such foldings" can also differ by the way in which slits are glued to each other, and then the pair (X,u) is different.
The description is right for foldings with the *same embedding near infinity*: f is injective on X, so x, y in L_0 are glued if and only if the boundary values of f at x and y agree; hence f near infinity determines the gluing on the common part of L_0 and L_0', and a slit of O' that lies inside of O has equal boundary values of f from both sides, so it is glued to itself (or left out).
In the printed form the next sentence, "The embedding can be omitted exactly if the complement is removable", would be false for the classes of foldings that were just introduced (in the example all complements are empty). Issue 1, minor.

## Passage 5. Definition 1.6, the paragraph after it, last sentence of Proposition 1.7

*Definition and paragraph.* If N = {p}, the injective map h has a removable singularity at p (no essential singularity by Casorati-Weierstrass; no pole, because infinity is already taken at infinity), so h is an injective entire function, h = az+b, and N' = {ap+b}; the same for h^{-1} if N' is a point. Conversely, for p in supp nu the sets {p} and {ap+b} are their own boundaries, lie in the supports, have no charge, and U_{nu'}(az+b) = U_nu(z)+m log|a|; (1.3) is not asked for points. Correct. If (1.3) were asked for points, too, as in the old version, one could take only local minima of U_nu and not "any point"; so the change is needed for the sentence as printed. Theorem 1.8(a) is not touched: by Lemma 5.1 the solutions nu^N satisfy (1.3).

*Last sentence of Proposition 1.7.* The statement is true, but "So" is not. The listed data contain only the levels at which lines end *at regular points of the support*. They do not contain the levels at which lines end at zeros of the Cauchy transform off the support, and these levels determine the lengths of the vertical edges. Example: for the equilibrium measures of [-b,-a] ∪ [a,b] with different a/b all listed data agree (mass 1; level 0 for all v except ±pi/2; pairs v, -v), but the plane trees are different (h = 0.549 for a/b = 1/2, h = 0.100 for a/b = 1/10). So combs and trees do not follow from the listed data. They are natural for another reason: if nu is carried by finitely many disjoint analytic arcs, all points of supp nu are regular, so by Lemma 7.1 and the inclusion ∂N ⊂ supp nu the set N is not a full continuum; so N is a point and nu' is the image of nu under az+b. The proof in Section 7.1 stops one step before this ("all points of its support are regular"). For the foldings in Theorem 1.5 up to angles of length 0 the listed data are enough. Issue 2, minor.

## Passage 6. Section 1.8, first paragraph

For a typical nu in S(B) there is no full continuum with (1.3) by Theorem 1.2(c) (U_nu and the function of Theorem 1.2 differ by a constant; the constant value on N is finite, because a continuum has positive capacity). So nu ~ nu' only with points N, N', that is nu' = image under az+b, and the property is invariant under such maps. By induction along a chain the class of nu for the generated equivalence relation is exactly the set of its images under maps az+b. The map nu -> class is natural by definition, and it separates the typical solutions in S(B) up to these maps. No conflict with Theorem 1.8(a): here only the solutions in a dense G_delta subset of S(B) are separated, there all solutions in an open subset of S are asked for, and these include the solutions nu^N. If supp nu is the closed disc, no point is regular, so of the listed data only the mass is left. In S typical solutions have the support C, so the relation is not defined for them. All sentences are correct.

## Passage 7. Section 5.3

*Step 1, first sentence.* F_0 is dense by Lemma 2.3; take nu_1^0 in F_0 ∩ V_{s'}[nu] with s' < s_1 and translate by a small tau with -tau not on the arcs (they have empty interior); a translation is a motion of size |tau| and s'+|tau|+s'|tau| < s_1. Correct.

*Step 4, last three sentences.* h(z) = f_{N'+c}(f_{N+c}^{-1}(z+c))-c = z+O(1/z). By Lemma 5.1 both potentials are u composed with the inverse maps, up to constants, so the difference is constant. U_nu(z) = m log|z|+O(1/|z|) for compact support, and log|h(z)|-log|z| = O(1/|z|^2), so the constant is 0. Correct; so the new form of Theorem 1.3(b) (without a constant) is proved.

## Passage 8. Remark 7.2, last sentence

C∖supp nu^N is the disjoint union of (C∖N)∖supp nu^N and of the inside of N (∂N lies in the support, the inside of N does not meet it). The map h takes the first set with its potential to the corresponding set for N'; a conformal map takes the inside of the disc to the inside of the ellipse, and there the two potentials are constants, equal by continuity. Both solutions lie in the given open set, all natural data agree, and az+b does not map a circle to an ellipse that is not a circle. An ellipse with the semi-axes A, B has the capacity (A+B)/2 and the conformal centre in its centre. Correct as printed.

## Passage 9. Section 1.10, conventions

Test of the signs with the arcsine measure: [-1,1] from -1 to 1, Q = 1, the left side is above, rho_+(x) = i(1-x^2)^{1/2}, so (i/pi)Q/rho_+ dw = dx/(pi(1-x^2)^{1/2}) > 0. This fits (A1) and [Arc, Section 1.2]. The same signs give F_± dz = ∓ i pi dnu in Lemma 2.4 (orientation from a_j to b_j) and U+iV = u_0 ∓ i theta + const in Section 5.3. The index + in Lemma 2.4, Steps 1, 2, 5, is used in this sense everywhere. I went through all 14 uses of "analytic arc": in (A2), Lemma 2.4 and Proposition 1.7 the arcs are compact and can be continued beyond their ends; in Lemma 5.1, Lemma 7.1 and in "regular" a point may be an end point of the arc, and after an extension of the arc and a smaller disc the arc divides the disc. The convention fits. "Rectifiable arc" in Theorem 1.2 is the only word that is not explained (issue 8, cosmetic).

## Passage 10. Sheet

*(M)(b), "Moreover ...".* Same statement as Theorem 1.2(c), with the same potential for supports that are not compact. "Few in the sense of Baire, although they are dense" agrees with Theorem 1.2(c), Lemma 5.1 and Theorem 1.3(b). Correct. In the same item two older sentences were left as they were although the paper has corrected them: "no domain is free of charge except the outside of the disc" (false as printed: every smaller domain outside of the disc is free of charge, too) and "no arc with a density bounded from below" (every density is bounded from below by 0). Issue 4.

*(M)(d), "unless N and N' are points".* Agrees with Definition 1.6 (which is stated for compact supports; the sheet should say so). Correct. But "the lines of steepest descent from infinity end" is ambiguous on the sheet: in Theorem 1 of the sheet a line may pass through the support and ends at a point e(v), at the level H(v); in the paper the lines are followed only in the complement of the support.

*End of "What this excludes, and what it does not exclude".* "There is no continuum N as in (d)", "is related only to its images under az+b", "natural data, all of them together, separate the typical solutions in S(B)": correct, same as passage 6. "Only the mass and the levels at which the lines from infinity reach the disc are left": correct if the lines are followed only in the complement of the support (for a disc with centre c the function U is strictly increasing in |z-c| outside, so every line reaches the circle). With the meaning of "end" in Theorem 1 it is false: for a typical nu in S(B) we have nu(circle) = 0 (for a solution that fills arcs in the open disc B, a neighbourhood V_s with small s consists of measures with a charge less than s on the circle; so {nu(circle) < eps} contains an open dense set for every eps), hence almost every line ends at an interior point of the disc, at a level H(v) that is lower than the level at which it reaches the disc, and H would be one of "the data named in (d)". Issue 3, minor. (No conflict with the paper, which says "only the total mass": Proposition 1.7 lists only the levels at regular points, the sheet lists all levels. Each sentence is right for its own list.)

*Proof (M)(b) in brief.* Agrees with the proof in the paper, but the sets N_n must stay in a fixed disc; otherwise they need not have a limit. Issue 7, cosmetic.

*"What is open", item "Typical solutions".* The question is open as far as I can see from the paper; "In an abstract sense natural data do so" is passage 6; "They do not separate all solutions" is (M)(d). Correct.

*Outside of the named parts, but in contradiction to the new text of the paper:* "Novelty and credit for (M)" says that the relation between removable sets and injective functions "is due to Ahlfors and Beurling". [AB, p. 112, footnote 3] says "Stated in Nevanlinna [6] and proved in Sario [9]", and Section 1.9 of the paper now says this, too. Issue 6. The line on the paper ("paper final, passed two independent paper audits") does not say that passages, among them Theorem 1.2(c), were added after these audits. Issue 10.
