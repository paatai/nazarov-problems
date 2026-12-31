Curated by Paata Ivanisvili

# Paper audit 1 (hostile, independent): N054, Paper II, "Embeddings of planar flat surfaces, and when the surface determines the measure"

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 7 (F1 to F7), cosmetic 8 (C1 to C8). All theorems are true as printed, and I found no gap in the chain of the proofs. Lemma 3.3 is false as printed (a hypothesis on sigma is missing; the paper uses only the case in which it holds), one easy case is missing in Lemma 2.6, and the definition of a Jordan polygon is too wide.

- Text read: `EX/n054_paperII_audit_version/main.tex`, md5 a30441a485c0dd813080bf3e1c716a7c (1375 lines), and `main.pdf`, md5 05a6f5555deb1ed656d0d3104de80d53 (33 pages). Time: 15:13 to 15:41 PT, 30 December 2026.
- The report of the other auditor was not opened. The proofs were derived from the text of the paper; the constructor files and the earlier checks of B1, B2, B3 were looked at only afterwards.
- Compared with: Paper I (`EX/targets/cauchy-transform-zero-8/paper_I/main.tex`, md5 4ddee485b9c42e20d076bf1998c74278) and the final versions of the papers [C], [Glue], [Arc], [S], [Z] in the repository.

## 1. The parts that nobody else had read

- **Lemma 2.8 (weakly holomorphic maps).** VALID. Recomputed: f_a = -eps f x f_b, Lap f = -2 eps f_a x f_b = -|grad f|^2 f; the product rule holds for f in W^{1,2} with |f| = 1 by approximation; Helein's theorem applies.
- **Lemma 3.3 (joining points with one random sequence).** The proof is correct in all four parts, but the lemma is **false as printed**: sigma may lie on an exceptional orbit. *Example.* Let M be two copies of R^2 with the usual flows, and let N be the union of all lines b = rational. On the null set N we may define phi anew by a Borel bijection from R onto N; (S), (P) and connectedness remain true. Choose the bijection so that one segment sigma of the new orbit is the union of all lines b = rational, b not 0. Then almost every orbit of psi meets sigma in a dense set of times, J(y) is empty for almost every y, and (a), (b) fail. If sigma lies on typical orbits, everything is right, and the paper uses only this case (the plates of a typical pair). See F2.
- **Short proof of (b) => (a) in 7.4.** VALID. Used: (d) for Z_1, |f| = 1, the vectors (Z_1)_phi and i(Z_1)_phi span the tangent plane, so df commutes with i; Lemma 2.8; f is injective almost everywhere, so its degree is 1. The new proof of (c) => (b) (E-perp is a closed subspace of *E, so *E = E-perp + (*E n E)) is right, too.
- **Sections 10 and 11, three spaces together.** VALID. The atoms do no harm: h vanishes near them, finite sets are removable at the end. ||(nu_n - nu_0)_c|| <= ||nu_n - nu_0||. Density in S_0: the function h_c, last term -> |m| (also checked numerically), total 3d. The slit at c keeps the total mass, because h(oo) = 1. d(nu) is a supremum over all theta, all embeddings and all invariant sets, so the G_delta set does not depend on theta.
- **1.4 and Figure 1.** The figure agrees with the definitions: at the crossing the path goes east and Lambda goes south, sign +1; flux +-c; |q| = exp(2 pi u/c). One sentence of 1.4 says more than is proved (F6).

## 2. Statements

| Statement | Result |
|---|---|
| Theorems 1.1, 1.2, 1.3(a), 1.3(b) | VALID |
| Definitions 2.1, 2.2, 2.3 | word for word as in Paper I (compared by a program) |
| Lemma 2.5, (2.2), Lemmas 2.7, 2.8 | VALID |
| Lemma 2.6 | VALID WITH FIX (F1, F2) |
| Lemma 3.2 | VALID |
| Lemma 3.3 | VALID WITH FIX (F2) |
| Lemma 3.4 | (a), (b) VALID; (c) VALID WITH FIX (F3, definition of Jordan polygon) |
| Proposition 3.5 | VALID (all signs recomputed) |
| Lemmas 4.2, 4.3, 4.5, 4.6, 4.7 | VALID |
| Lemmas 5.1, 5.2, Proposition 5.3, (5.8) | VALID |
| Theorem 6.1, Lemma 6.2, Remark 6.3, Example 6.4 | VALID |
| Lemmas 7.3, 7.4, (7.3), (7.4), the proofs in 7.4 | VALID |
| (8.1), Lemmas 8.1 to 8.5 | VALID |
| Propositions 9.1, 9.2, Corollary 9.3, Example 9.4, Remarks 9.5, 9.6 | VALID (one sentence before Corollary 9.3: F4) |
| Lemmas 10.1 to 10.4, Proposition 10.5 | VALID |
| Lemmas 11.1 to 11.3, Remark 11.4 | VALID |
| Lemmas 12.2, 12.3, 12.4, Remark 12.6 | VALID |
| Proposition 12.5 | VALID WITH FIX (F7, reason for the uniform constant in (beta)) |
| Abstract | one sentence to be corrected (F5) |

## 3. The points to attack in PAPER_STATE.md

1. *Lemma 3.4(b), third point z:* fine; (x,y_0,y,z) and (x,y_0,phi_s y,z) are typical, each for itself, by Lemma 2.5(c).
2. *Proposition 3.5, signs:* east against north is -1, north against east is +1; the terms with iota have the opposite sign. (3.4) agrees with Green's formula in the plane.
3. *Traces, Lemma 4.6:* fine. The set of the bad psi-orbits is invariant, so its preimage is (null set) x R.
4. *Proposition 5.3:* both tests are right; at the plates K(U)-w_0 tends to 0 from both sides; the increment of V is -2 pi k, and k cancels.
5. *Z is not constant (6.1):* right; the polygons of the fixed family do not meet the plates, and V_n has the increment -2 pi k on each of them.
6. *Example 6.4:* checked completely (flows, (S1), (S2) in all four cases, (P), boundary values, Jordan curve). Only the line a = 0 is not mentioned in the times (C5).
7. *Lemma 7.4:* right. 8. *Lemmas 8.1, 8.2:* right; 2 sqrt 2 + 3e < 4, 1.1 sqrt 2 + 5e < 2 and 5e <= 1/4 for e <= 1/20.
9. *Lemma 8.5:* weak convergence and convergence of the norms; a_n -> oo and m_n - a_n -> oo follow from full area. Right.
10. *Proposition 9.2:* right; only "not a null set" is used, and preimages of null sets are null sets.
11. *Lemma 10.1, Step 4 of 10.5:* right; Egorov on sets that lie in Gamma_n for all large n; exponents 1/(10/3)+1/2 = 4/5.
12. *Lemma 12.4:* right: (a-c_1/q)^2+(a+c_1/q)^2 = 2a^2 gives c_1 = 0. *(alpha):* right; a_zeta is a linear function plus a small Lipschitz function, Cauchy's estimate in zeta gives C s_n.

## 4. Minor issues, with the complete texts

### F1. Lemma 2.6: the case z = iota y is missing
A corner of a polygon in X can be a common point of the images of the two orbits through ONE point x_i with phi_s x_i = iota psi_t x_i. This is the pair (iota x_i, x_i), and the lemma speaks only of z = y. The lemma is used for the continuity of Z and of exp(iV) at all corners (Proposition 5.3, Theorem 6.1, Lemma 8.1). The case is true with the same proof; Paper I, Lemma 2.7(c), has it.

Line 238. OLD:
```latex
and for almost every $y\in M$ with $z=y$, no common point
```
NEW:
```latex
and for almost every $y\in M$ with $z=y$ and with $z=\iota y$, no common point
```

Line 239. OLD:
```latex
and for almost every $y\in M$ with $z=y$, the continuous versions
```
NEW:
```latex
and for almost every $y\in M$ with $z=y$ and with $z=\iota y$, the continuous versions
```

Line 244. OLD:
```latex
As $\mu$ is invariant, the claim follows.
```
NEW:
```latex
As $\mu$ is invariant, the claim follows. For $z=\iota y$ the proof is the same: with $x=\phi_{-a}y$ we have $\phi_a\iota y=\iota x$ and $\psi_by=\psi_b\phi_ax$, and $\iota$ preserves $\mu$. [This case is needed for the common points in $X$ of the two orbits through one point: $\phi_sx=\iota\psi_tx$ means that $\phi_sx=\psi_{-t}\iota x$.]
```

### F2. Lemma 3.3 and Lemma 2.6(b): sigma has to belong to typical orbits
See Section 1 for the example. The step that fails is "only finitely many common points with sigma in bounded times, by (2.2)".

Line 239. OLD:
```latex
If $\sigma\subset X$ is a finite union of segments of orbits of $\phi$, and if $f$
```
NEW:
```latex
If $\sigma\subset X$ is a finite union of segments of orbits of $\phi$ through points for which Lemma~\ref{lem:areas} holds, and if $f$
```

Line 246. OLD:
```latex
which in the second case is defined near $t=0$.
```
NEW:
```latex
which in the second case is defined near $t=0$ for almost every $p$, because by Lemma~\ref{lem:areas}(b) almost every orbit of $\psi$ has only finitely many common points with $\sigma$ in bounded times.
```

Line 311. OLD:
```latex
Let $\sigma\subset X$ be the empty set or a finite union of segments of orbits of $\phi$. Let $z_1,z_2,\dots$
```
NEW:
```latex
Let $\sigma\subset X$ be the empty set or a finite union of segments of orbits of $\phi$ through typical points, that is, through points for which Lemma~\ref{lem:areas} holds. Let $z_1,z_2,\dots$
```

### F3. Section 3.1: definition of a Jordan polygon
An edge that is run through forth and back (a, b, a) is a closed polygon that passes through every vertex at most once. For it n = 0, against Lemma 3.4(c), last sentence. The proof of Lemma 4.5 ("no edge is used twice") shows what is meant.

Line 283. OLD:
```latex
a \emph{Jordan polygon} is a closed polygon that passes through every vertex at most once.
```
NEW:
```latex
a \emph{Jordan polygon} is a closed polygon with at least one edge that passes through every vertex and along every edge at most once (the first vertex, which is also the last one, is counted once).
```

### F4. Section 9.3: Lemma 4.4 of Paper I assumes that the surface is connected

Line 973. OLD:
```latex
By \cite[Lemma~4.4]{I} (N) does not depend on the embedding; so every other embedding of the surface of an item gives again an item with the same branch.
```
NEW:
```latex
If the surface is connected, (N) does not depend on the embedding, by \cite[Lemma~4.4]{I}; so in this case every other embedding of the surface of an item gives again an item with the same branch.
```

### F5. Abstract: "determine the measure"
The image of nu under z -> 2z has the same surface and the same sign (Theorem 1.2 of Paper I, Corollary 9.3 here).

Line 59. OLD:
```latex
For typical measures, in the sense of Baire, the embedding is unique; so the surface and the sign determine the measure.
```
NEW:
```latex
For typical measures, in the sense of Baire, the embedding is unique up to M\"obius maps; so the surface and the sign determine the measure up to a M\"obius map.
```

### F6. Sections 1.4 and 8: "with its zero and its pole at the images of x_1 and x_2"
Z_{x_1x_2} is defined only almost everywhere and depends on the pair, so its values at x_1 and x_2 have no meaning without an explanation. Lemma 8.4 proves the statement for a fixed embedding Z_0 to which Z_{x_1x_2} is equivalent. Only this is used. (Better: optional change O1, which proves the general statement.)

Line 154. OLD:
```latex
the construction above gives an embedding with its zero and its pole at the images of $x_1$ and $x_2$; for this we show that
```
NEW:
```latex
the construction above gives an embedding. If it is $L\circ Z_0$ with a given embedding $Z_0$ and a M\"obius map $L$, then $L$ has its zero and its pole at $Z_0(x_1)$ and $Z_0(x_2)$ (Lemma~\ref{lem:pole}); for this we show that
```

Line 785. OLD:
```latex
that the embedding obtained has its zero and its pole at the images of $x_1$ and $x_2$, and
```
NEW:
```latex
that the embedding obtained has its zero and its pole at the images of $x_1$ and $x_2$ in the sense of Lemma~\ref{lem:pole}, and
```

### F7. (T2) for Lipschitz arcs is not in [MM]
Mattila and Melnikov prove the weak type inequality for Lipschitz graphs, with a constant that depends only on the Lipschitz constant, and the existence of the principal values on all rectifiable curves. For arcs that are images of intervals under arbitrary bi-Lipschitz maps the statement (T2) needs another source (Ahlfors regular curves, David), and so does (T3), since [CMM] treats Lipschitz graphs, too. The curves S_n(Gamma) in Proposition 12.5 are covered for large n, because Gamma consists of C^1 arcs; Lemma 12.4 needs only (T1).

Line 1053. OLD:
```latex
on such a set; see \cite{MM} for (T1), (T2) and \cite{CMM} for (T3).
```
NEW:
```latex
on such a set; see \cite{MM} for (T1), (T2) and \cite{CMM} for (T3). [(T1) holds on all rectifiable curves. For (T2) and (T3) one uses that $\Gamma$ is a finite union of Lipschitz graphs. This is true for $C^1$ arcs, and in Section~\ref{s:combs} we use (T2) and (T3) only for arcs with this property.]
```

Line 1277. OLD:
```latex
The facts (T1)--(T4) and Lemma~\ref{lem:onesided} hold for Lipschitz arcs;
```
NEW:
```latex
The fact (T1) and Lemma~\ref{lem:onesided} hold for Lipschitz arcs;
```

Line 1318. OLD:
```latex
whose constant can be chosen uniformly for the curves $\Gamma^n$, because they are images of $\Gamma$ under maps with uniform bi-Lipschitz constants.
```
NEW:
```latex
whose constant can be chosen uniformly for the curves $\Gamma^n$ with large $n$: the arcs of $\Gamma$ are $C^1$ arcs and the Lipschitz constant of $S_n-\mathrm{id}$ tends to $0$; so every $\Gamma^n$ is a union of a fixed number of graphs, over lines in suitable directions, of functions with the Lipschitz constant $1$, and the constant in \cite{MM} depends only on the Lipschitz constant.
```

## 5. Cosmetic changes

**C1** (Section 12, first lines: a comma is missing, the sentence is hard to read). **C2** (6.3: for the proofs with Dirichlet's integral 1.5 names only Hilbert and Courant, and 6.3 should say the same; the second test fixes the argument of q and averages over |q|). **C3** (2.1: no rotation is needed for the existence of almost all orbits). **C4** (head of Section 10: only a subsequence converges). **C5** (Example 6.4: the times on the line a = 0). **C6** ("Paper I" is not defined as a name). **C7** (after Lemma 5.1: "in general"). **C8** (7.4: the preimages of a small disc are not discs in general).

Line 1221. OLD:
```latex
on positive measures on Section~\ref{ss:onesided}, and on the proofs
```
NEW:
```latex
on positive measures, on Section~\ref{ss:onesided}, and on the proofs
```

Line 654. OLD:
```latex
(Hilbert, Koebe, Courant) also starts
```
NEW:
```latex
(Hilbert, Courant) also starts
```

Line 654. OLD:
```latex
and the second test says that its mean over a circle is $1$.
```
NEW:
```latex
and the second test says that for almost every argument of $q$ its mean over $|q|$ is $1$.
```

Line 187. OLD:
```latex
are the flows with $dW=ds$ and $dW=i\,dt$ (after a rotation of $dW$, so that almost all orbits exist for all times).
```
NEW:
```latex
are the flows with $dW=ds$ and $dW=i\,dt$; on the finitely many orbits that run into the points that have been left out one replaces the flow by the identity.
```

Line 1007. OLD:
```latex
then bounded sequences of Dirichlet functions on their surfaces, regarded as functions in the plane, converge to functions in $W^{1,2}(\Sph)$.
```
NEW:
```latex
then every bounded sequence of Dirichlet functions on their surfaces, regarded as functions in the plane, has a subsequence that converges to a function in $W^{1,2}(\Sph)$.
```

Line 659. OLD:
```latex
\phi:&\quad s=a\ \text{ for }a<0;
```
NEW:
```latex
\phi:&\quad s=a\ \text{ for }a\le0;
```

Line 660. OLD:
```latex
\psi:&\quad t=b+\tau(b)\ \text{ for }a<0;
```
NEW:
```latex
\psi:&\quad t=b+\tau(b)\ \text{ for }a\le0;
```

Line 683. OLD:
```latex
\subsection{Two results of Paper~I}
```
NEW:
```latex
\subsection{Two results of the companion paper}
```

Line 521. OLD:
```latex
on a surface of higher genus the fluxes of $u$ through closed polygons are not multiples of one number.
```
NEW:
```latex
on a surface of higher genus the fluxes of $u$ through closed polygons are in general not multiples of one number.
```

Line 778. OLD:
```latex
maps two disjoint small discs onto the same disc
```
NEW:
```latex
maps two disjoint small open sets onto the same disc
```

## 6. Own programs

- *Crossing numbers.* Flat sphere X = torus/(-1) with an irrational direction of phi, Z = Weierstrass function: 4000 random pairs (closed polygon in the graph of 3 points, path in the graph of 3 other points). The crossing number, computed with the table of 3.2, is equal to the winding number of the images in all cases; it is different from 0 in 591 cases. This tests Lemmas 3.2, 3.4, 8.1 and the crossings with iota.
- *(10.4)* on a curved arc with a complex density: signs right, error O(h log h). *Lemma 11.2(b):* last term 0.397, 0.364, 0.361 for c = 10, 100, 1000, limit |m| = 0.3606. *Proposition 9.1:* 1/5 + 6/25 = 0.44 <= 1/2.
- *Definitions and references:* word by word comparison with Paper I; every OLD text above occurs exactly once; the paper with F1 to F7, C1 to C8, and with the optional changes, compiles without errors, undefined references and overfull lines (33 pages).

## 7. Quoted theorems, literature, formal points

- *Paper I:* Definitions 2.1 to 2.6, Lemmas 2.7, 2.9, 4.4, 6.1, Propositions 3.1, 3.2, 5.1, Theorems 1.2, 1.3, 1.4: the statements fit, except for F4. [C]: Definitions 1.2, 1.3, Theorems 1.4, 1.6, 13.2, Lemma 3.4, Propositions 1.8, 3.6 and the open question 13.9(5); [Glue]: Lemma 2.1, Theorem 1.3; [Arc]: Theorem 1.1: opened, quoted correctly.
- *References:* the data agree with Crossref, arXiv, zbMATH and EuDML, also for Hersch 1970 and Hilbert 1909, which were open in PAPER_STATE.md. [HL]: the abstract says "either one Moebius class or continuum many", as quoted. Not opened: Ahlfors-Beurling, Ahlfors-Sario, Vodopyanov-Goldshtein, Helein, Courant, Rajala (abstract read), [CMM]; of [MM] I read the abstract and a part of the introduction. Two searches for older literature on Theorems 1.1 and 1.2 found nothing beyond what 1.5 names.
- *Formal points:* first page, pdfauthor and acknowledgments sentence right; no other product or company names, no e-mail addresses, no undefined or uncited references, no overfull lines. The sheet N054 does not yet contain these theorems, so there was nothing to compare.

## 8. Optional improvements

**O1. Lemma 8.4 in a stronger form.** For every typical pair the index of Z(Lambda) between 0 and oo is n_Lambda(x_1,x_2). By (8.2) this is the exact meaning of "zero at x_1, pole at x_2". It also gives the order: L(Z_0(x_1)) = 0, L(Z_0(x_2)) = oo. With O1 the sentences in F6 can stay as they are, with the words "in the sense of winding numbers".

Line 860. OLD:
```latex
\begin{lemma}[zero and pole]\label{lem:pole}
Let $Z_0$ be an embedding of $(M,\iota)$. For almost every $(x_1,x_2)$ the following holds: if $Z_{x_1x_2}=L\circ Z_0$ almost everywhere with a M\"obius map $L$, then $L$ maps the two points $Z_0(x_1)$ and $Z_0(x_2)$ to $0$ and $\infty$, in one of the two orders.
\end{lemma}
```
NEW:
```latex
\begin{lemma}[zero and pole]\label{lem:pole}
\begin{enumerate}
\item[(a)] For almost every $(x_1,x_2)$ the embedding $Z=Z_{x_1x_2}$ has the following property. For all $n$ and $l$, almost every $\bx\in M^n$ and every closed polygon $\Lambda$ in $G^l(\bx)$ the curve $Z(\Lambda)$ does not contain $0$ and $\infty$, and $\ind_{Z(\Lambda)}(0,\infty)=n_\Lambda(x_1,x_2)$.
\item[(b)] Let $Z_0$ be an embedding of $(M,\iota)$. For almost every $(x_1,x_2)$ the following holds: if $Z_{x_1x_2}=L\circ Z_0$ almost everywhere with a M\"obius map $L$, then $L(Z_0(x_1))=0$ and $L(Z_0(x_2))=\infty$.
\end{enumerate}
\end{lemma}

Compare (a) with \eqref{eq:winding}: in the sense of winding numbers $x_1$ is the zero and $x_2$ is the pole of $Z_{x_1x_2}$.
```

Line 865. OLD:
```latex
Let $(x_1,x_2)$ be typical, $Z=Z_{x_1x_2}=L\circ Z_0$, $p=L^{-1}(0)$ and $p'=L^{-1}(\infty)$. Let $0<d<|Z_0(x_1)-Z_0(x_2)|$, and let $(\Pi,\Lambda)$ be the family of Lemma~\ref{lem:small} for $Z_0$, $x_1$ and $d$. As in \eqref{eq:minusone} $n_{\Lambda(\bx)}(x_1,x_2)=-1$ for almost every $\bx\in\Pi$. So by (i) the increment of $\arg Z_n$ along $\Lambda(\bx)$ is $2\pi$ for large $n$. As in the proof of Theorem~\ref{thm:canonical}, by \eqref{eq:energy} and Fatou's lemma, for almost every $\bx\in\Pi$ a subsequence of $Z_n$ converges to $Z$ uniformly on $\Lambda(\bx)$. By Proposition~\ref{prop:windows} $Z$ does not take the values $0$ and $\infty$ on $\Lambda(\bx)$. So $\arg Z$ has the increment $2\pi$ along $\Lambda(\bx)$. Since $\arg L(z)=\arg\frac{z-p}{z-p'}+\mathrm{const}$, this means that $\ind_\alpha(p',p)=1$ for the curve $\alpha=Z_0(\Lambda(\bx))$. This curve lies in the disc $B(Z_0(x_1),d)$. If $p$ and $p'$ were both outside of this disc, the number would be $0$. So for every small $d$ one of the points $p,p'$ is in $B(Z_0(x_1),d)$, that is, $Z_0(x_1)\in\{p,p'\}$. In the same way, with polygons about $x_2$ and $n_{\Lambda(\bx)}(x_1,x_2)=1$, we get $Z_0(x_2)\in\{p,p'\}$. As $Z_0(x_1)\ne Z_0(x_2)$, the lemma follows.
```
NEW:
```latex
(a) As in the proof of Theorem~\ref{thm:canonical}, by \eqref{eq:energy} and Fatou's lemma, for almost every $\bx$ and every closed polygon $\Lambda$ in $G^l(\bx)$ a subsequence of $Z_n$ converges to $Z$ uniformly on $\Lambda$. By Proposition~\ref{prop:windows} $Z$ does not take the values $0$ and $\infty$ on $\Lambda$. So by (i) the increment of $\arg Z$ along $\Lambda$ is $-2\pi n_\Lambda(x_1,x_2)$, and by the definition of the index it is $-2\pi\ind_{Z(\Lambda)}(0,\infty)$.

(b) Let $(x_1,x_2)$ be typical, $Z_{x_1x_2}=L\circ Z_0$, $p=L^{-1}(0)$ and $p'=L^{-1}(\infty)$. Let $0<d<|Z_0(x_1)-Z_0(x_2)|$, let $(\Pi,\Lambda)$ be the family of Lemma~\ref{lem:small} for $Z_0$, $x_1$ and $d$, and let $\alpha=Z_0(\Lambda(\bx))$ for a typical $\bx\in\Pi$. The index does not change under M\"obius maps; so by (a) and as in \eqref{eq:minusone} $\ind_\alpha(p,p')=n_{\Lambda(\bx)}(x_1,x_2)=-1$. On the other hand, $\ind_\alpha(q,Z_0(x_1))=1$ for all $q$ outside of $B(Z_0(x_1),d)$. If $p$ and $p'$ were both outside of this disc, $\ind_\alpha(p,p')$ would be $0$. So $Z_0(x_1)\in\{p,p'\}$, because $d$ can be as small as we like. If $Z_0(x_1)=p'$, then $p$ is outside of the disc for small $d$, and $\ind_\alpha(p,p')=1$, a contradiction. So $p=Z_0(x_1)$. In the same way, with polygons about $x_2$, for which $n_{\Lambda(\bx)}(x_1,x_2)=1$, we get $p'=Z_0(x_2)$.
```

Line 952. OLD:
```latex
By Lemma~\ref{lem:pole} $\log|Z_{x_1x_2}|$ is equal to $\ell_A\circ Z_0+\mathrm{const}$ or to $-\ell_A\circ Z_0+\mathrm{const}$.
```
NEW:
```latex
By Lemma~\ref{lem:pole}(b) $\log|Z_{x_1x_2}|$ is equal to $\ell_A\circ Z_0+\mathrm{const}$.
```

**O2, O3. Section 1.4.** More exact words.

Line 118. OLD:
```latex
For planar surfaces every closed polygon that consists of pieces of orbits has two sides.
```
NEW:
```latex
For planar surfaces every simple closed polygon that consists of pieces of orbits has two sides.
```

Line 156. OLD:
```latex
and the principal value of this transform is $0$ on every arc.
```
NEW:
```latex
and on every arc the principal value of this transform is $0$ almost everywhere with respect to the measure.
```
