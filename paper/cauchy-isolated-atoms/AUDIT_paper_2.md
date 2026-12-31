Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 6 (images up to null sets in Section 4.2; three places in the proof of Lemma 9.1; credit to Goluzin 1937 for Prop. 10.3; a missing hypothesis in (F3); use of [II] for the non-planar M_c; two sentences of the abstract), cosmetic 5. I found no error in the theorems, propositions and lemmas; the fixes concern proofs, one quoted fact, one credit, the abstract and wording. All fixes are in Section 2 and were compiled together (34 pages, no number changes).
main.tex md5 54105e503672922cfa33724787060087 (draft 0.9, 34 pages). Started 30 December 2026, 23:18 PT, finished 23:45 PT.

# N054, third paper: paper audit number 2

The report of auditor 1 is not read. Order of reading: Sections 3, 4, 5, 6, 10, 11, then the rest.

## 1. Table of statements
| Statement | Verdict | Remark |
|---|---|---|
| Abstract | VALID WITH FIX | issue 11 (two sentences too general) |
| Section 1 (text), Figures 1, 2 | agrees with the statements | issues 5, 6, 10 |
| Quoted facts (F1), (F2), (F4) to (F8) | quoted rightly | issues 7, 9 |
| Quoted fact (F3) | VALID WITH FIX | issue 8 (a hypothesis is missing) |
| Lemma 2.2, (2.6) to (2.8) | VALID | |
| Lemmas 3.1 to 3.4, Propositions 3.5, 3.6 | VALID | |
| Prop. 4.1, Cor. 4.2 | VALID | |
| Lemmas 4.3, 4.4, 4.5, Prop. 4.6; Theorem 1.1 | VALID WITH FIX (convention in the proof) | issue 1 |
| Theorem 1.2, Remark 4.7, Prop. 4.8 | VALID | |
| Theorem 1.3 (a), (b), (c) (Section 5) | VALID | |
| Lemmas 6.2, 6.4, Prop. 6.3 | VALID | |
| Lemma 10.1, Lemma 10.2, Props. 10.3, 10.4; Theorem 1.8 | VALID | issue 2 (proof for d = 0), issue 5 (credit for Prop. 10.3); part (b) uses the form of (G_N) in Section 7 |
| Lemmas 7.1, 7.2, Prop. 7.3; Theorem 1.4 (Section 7.4), Remark 7.4 | VALID | |
| Theorem 11.1, Lemmas 11.2, 11.3, Example 11.4, Prop. 11.5 | VALID | |
| Theorem 1.5 (Section 8.1), Theorem 1.6 (Section 8.3) | VALID | issue 4 (wording of (D1)) |
| Lemma 9.1 | VALID WITH FIX (proof) | issue 3 |
| Lemmas 9.2, 9.3, Prop. 9.4, "What replaces (P)"; Theorem 1.7 | VALID | issue 9 (one sentence is missing) |

## 2. Issues (fatal 0, major 0, minor 6, cosmetic 5)
**1. minor. Section 4.2 (Lemmas 4.3, 4.4): what g(Y) means.** In these proofs g(Y_x), g({psi_t phi_s y}) and "covers" are sets up to null sets: [I, Prop. 3.1(c)] is proved for the image of the measure |g_phi|^2 dmu. The literal image of a null set of the surface can have positive area. With literal images the step "if y is not in Y_x, then zeta(y) is not in zeta(Y_x)" can fail for a set of positive measure. With the convention below all steps are right.
- (1) line 393. Old:
```latex
and because $\zeta\to\infty$ at $x_1$.
\end{proof}
```
  New:
```latex
and because $\zeta\to\infty$ at $x_1$.
\end{proof}

\emph{Images of sets.} For a measurable set $Y\subset\hX$ and a function $g=Z^{-1/2}$, $Z\in\cE$, we write $g(Y)$ for the set, unique up to a null set, with $\int_Yh(g)|g_\phi|^2=\int_{g(Y)}h\,dA$ for all Borel functions $h\ge0$; it is the image of $Y$ without a null set outside of which $g$ is injective. So null sets of $\hX$ do not contribute to $g(Y)$, $\area(g(Y))=\int_Y|g_\phi|^2$, and disjoint sets have images that are disjoint up to null sets. In \cite[Proposition~3.1(c)]{I} ``covers'' has the same meaning.
```

**2. cosmetic. Lemma 10.1.** For d = 0 the expansion (10.1) does not determine the coefficient in (10.2). The lemma is true for d = 0, too (it is contained in the case d = 1), but the proof needs d >= 1.
- (2) line 1034. Old:
```latex
be polynomials with $g_j(0)=1$ and degree $\le d$.
```
  New:
```latex
be polynomials with $g_j(0)=1$ and degree $\le d$, where $d\ge1$.
```

**3. minor. Proof of Lemma 9.1.** (a) For the set of all (u,v,1) with v in A_j the intersection of the phi_{-s}A is the whole set and t_0 = 0; [I, Definition 2.5] asks for a null set and t_0 > 0. (b) On one level there can be infinitely many classes, so the flux of the psi-orbits on the bad levels can be infinite. (S3) needs only that their points have a measure <= C d r, and this is true, since every level has the length 2 pi m. (c) (S2) along the closed orbits of psi needs a bound for delta.
- (3a) line 972. Old:
```latex
so $\{(u,v,1):v\in A_j\}$ is a backward end
```
  New:
```latex
so $\{(u,v,1):v\in A_j,\ u<0\}$ is a backward end
```
- (3b) line 966. Old:
```latex
the orbits of $\psi$ on these levels have a flux $\le Cdr$.
```
  New:
```latex
the points of $M_c$ on these levels form a set of measure $\le Cdr$, and this is what (S3) requires for $B^\psi$. (On one level there can be many classes; so the flux of these orbits need not be small.)
```
- (3c) line 968. Old:
```latex
which have a flux $o(r)$. This gives (S1) to (S4).
```
  New:
```latex
which have a flux $o(r)$. This gives (S1) to (S4), with $\delta=\frac12L(u_0)$ in (S2), since the orbits of $\psi$ are closed.
```

**4. cosmetic. Section 8.3, (D1).** Jumps of the "rest" in (N) can lie in {|q_j| < 1/k}; so C_j must be increased a little.
- (4) line 881. Old:
```latex
whose variation still tends to $0$, since $\sum_{j>i}C_j\to0$.
```
  New:
```latex
whose variation still tends to $0$, since $\sum_{j>i}C_j\to0$. For a subsequence the variation of the rest is $\le2^{-i}$; as jumps of the rest can lie in $\{|q_j|<1/i\}$, $j\le i$, we replace $C_j$ by $C_j+2^{-j}$.
```

**5. minor (credit). Section 1.9 and Prop. 10.3.** I read Section 9 and the German summary of Goluzin's paper of 1937 (text of the original, mathnet.ru). No. 2, formula (80): the values f''(z)/f'(z) fill a disc, by parallel slit maps of the double cover; so the credit in Section 1.9 is right. But no. 3, formula (89), and the summary already contain the disc for |zeta| > 1 with complete elliptic integrals. With z = 1/r and Landen's transformation this is exactly (10.4) (derived, and checked numerically). The paper credits only [Go2] for it.
- (5a) line 1092. Old:
```latex
\begin{proposition}[Goluzin \cite{Go2}]\label{prop:goluzin}
```
  New:
```latex
\begin{proposition}[Goluzin {\cite[Section~9]{Go1}, \cite{Go2}}]\label{prop:goluzin}
```
- (5b) line 272. Old:
```latex
The disc for the unit disc and two points is in \cite{Go2};
```
  New:
```latex
For the exterior of the unit circle Goluzin computes this disc with complete elliptic integrals \cite[Section~9]{Go1}, see also \cite{Go2};
```

**6. cosmetic. Section 1.4.** "The results above" include Theorem 1.6, which is stated for planar surfaces; Section 9.1 claims Theorems 1.1 to 1.5.
- (6) line 219. Old:
```latex
because one of the flows has closed orbits, but the results above hold for it.
```
  New:
```latex
because one of the flows has closed orbits, but Theorems~\ref{thm:disc} to~\ref{thm:all} hold for it.
```

**7. cosmetic. (F4).** The cited lemma of [II] is stated for one special sequence. I read its proof: it needs only (E1) and the bound for the energy.
- (7) line 301. Old:
```latex
converges uniformly on $\Lambda(\bx)$ \cite[Lemma~6.2 and Section~6.2]{II}.
```
  New:
```latex
converges uniformly on $\Lambda(\bx)$ \cite[Lemma~6.2 and Section~6.2]{II}. There $Z_n$ is a special sequence, but the proof uses only (E1) and \eqref{eq:almost}.
```

**8. minor. (F3) without Z o iota = Z is false.** Example: M = C/Lambda, iota(z) = -z, with a lattice without horizontal and vertical periods, and Z(z) = wp(z-a) (Weierstrass function) with 2a not in Lambda. Z satisfies (E1) and (E2) and is not constant, but Z o iota is not Z. In all five uses of (F3) the map is a function on X; so nothing else changes.
- (8) line 296. Old:
```latex
\emph{Constants.} A map $Z:M\to\Sph$ that satisfies (E1) and (E2)
```
  New:
```latex
\emph{Constants.} A map $Z:M\to\Sph$ with $Z\circ\iota=Z$ that satisfies (E1) and (E2)
```

**9. minor. Section 9.1, "What replaces (P)".** (F3), (F4), (F5) and the chain rule are quoted from sections of [II] in which the surface is planar, and M_c is not planar. The text says only that (P) was not used. I read the proofs of [II, Lemmas 2.5, 2.6, 3.3, 4.2, 6.2, 7.3] and of (E3) in [II, Section 6.2]: they use only (S) and connectedness. [I, Section 3] does not assume (P), and [I, Section 4] says that (P) is not used. The reader should be told.
- (9) line 982. Old:
```latex
which is replaced by the explicit coordinates in Lemma~\ref{lem:double}. (F1) holds for $M_c$
```
  New:
```latex
which is replaced by the explicit coordinates in Lemma~\ref{lem:double}. The proofs of (F2), (F7) and (F8) in \cite[Sections~3, 4]{I} do not use (P). In \cite{II} the surfaces are planar, but the proofs of the facts that we quote in (F3), (F4), (F5) and of the chain rule in (F2) use only (S) and connectedness. (F1) holds for $M_c$
```

**10. cosmetic. Section 1.3.** X^o need not be connected (Section 6.1), and for nu = m delta_a it is the whole sphere; so it is not always an "open Riemann surface".
- (10) line 185. Old:
```latex
of the isolated ends is an open Riemann surface.
```
  New:
```latex
of the isolated ends is a Riemann surface; it need not be connected.
```

**11. minor. Abstract.** Theorems 1.4 and 1.6 need that all ends are isolated. If nu(C) is not 0, the point at infinity is an end, and it is isolated only if the support is bounded. For complex measures with an unbounded support and nu(C) not 0 the paper has no finite systems and no Borel condition (Section 9.3 is about combs). So two sentences of the abstract claim too much.
- (11a) line 73. Old:
```latex
For any number of point masses, if the support has area zero, there is such an embedding
```
  New:
```latex
For any number of point masses, if the support is compact and has area zero, there is such an embedding
```
- (11b) line 73. Old:
```latex
For all surfaces the existence is a Borel condition, which is not true
```
  New:
```latex
For compact supports the existence is always a Borel condition, which is not true
```

## 3. What was derived, what was only read, what was not checked
- **Section 2.3, Sections 3 and 4:** every step derived. Section 4.2 (new proof): use of [I, Prop. 3.1] compared with its text (R~, Sigma, N = 10); mu(Y_x) <= 4 l kappa from [I, Lemma 2.7(a)]; the count n times o(r_n), Fatou, the last step with fixed y; Lipschitz map and Rademacher in Prop. 4.6. (4.3): omitted area (pi/2) R (1-|lambda|^2) recomputed.
- **Section 5:** every step derived (normal families, winding numbers for x_0 not isolated, finite intersection property).
- **Section 6:** every step derived: boundary terms in (6.3), (6.4), (6.1) from Re<g,P_A> = pi Re(A|g), symmetry of S_A, (6.2).
- **Section 10:** every step derived: Lemma 10.1 (F = h F_0, cut-off functions with (10.3), orbits stay in compact sets), expansion of p_j c_j up to h^4, -ig(iz), Fekete-Szego with mu = 5/6, both ends of (10.4) (also numerically for r = 0.2, 0.5, 0.8), Tarski step, monodromy of K.
- **Section 7 (new proof):** every step derived: order 2N+1 of the jets is enough, residues in Lemma 7.1 (also for the pole at infinity), representation g_A, antilinearity and symmetry of T, (7.8) to (7.10), identity theorem on every pair of components, f' != 0 and injectivity.
- **Section 11 (no second reader before):** every step derived: injectivity of T for |w-w*| > r/3, the linear system for lambda, U_k and U_i disjoint, both directions of Theorem 11.1, f/(1-f)^2 = r zeta/(1-zeta)^2, Prop. 11.5 with Runge's theorem.
- **(10.4)** tested with 120000 univalent functions (largest |c-c_*|/R = 1.0000); a first test of mine gave ratios above 1, because one family of examples was not univalent.
- **Section 8:** 8.1 every step; 8.3 every step of the argument: list of the ends, (8.1) from the area theorem, density in (D3), negation of (D5), disjointness of P_1 and P_2. That the listed conditions are Borel was followed, not written out in full detail.
- **Section 9:** every step derived: (S1) to (S4) along phi and psi against the text of [I, Definition 2.1], L' = 0, (N) against [I, Definition 2.6], crossing number for every embedding, k(a), Prop. 9.4 with Koebe's constant, 9.2(c) (Kechris 28.8 not opened).
- **Citations:** all numbers cited from [I], [II], [Co] were compared with the texts in the repository by a program and by reading: all exist and say what is quoted.
- **Facts (F1) to (F8):** compared with the statements in [I], [II]. Proofs that were read, too: [II, Lemmas 2.5, 2.6, 3.3, 4.2, 6.2, 7.3] and (E3) in [II, Section 6.2] (issues 7, 8, 9).
- **Abstract and Section 1 (no second reader before):** compared sentence by sentence with the theorems, with [I], [II], [Co] and with the sheet N054 (Theorem 3 there says what is quoted). The sentence on [MPV] agrees with the source; the sentence on [JN] was compared only with the quotation in [I].
- **Theorem 1.1(b) and (10.4), numerically:** the slit maps P, Q of the double cover were computed for five round holes, without elliptic integrals. p-p' is real and positive, and -(p+p'), p-p' agree with (10.4) to about 1e-14, in one case 1e-10. (In the first run three of four cases were not solved, residual about 1, because of bad scaling; they were discarded, and the numbers are from the repaired program.)
- **Program** `check_generating.py`: run, identical output.
- **Not checked:** the other proofs in [I], [II], [Co] and the proof of Theorem 3 of the sheet; that every condition in 8.3 and 9.2(c) is Borel in full detail; Kechris (14.7, 15.1, 17.25, 28.8), [JN], [Go2], Groetzsch, Fekete-Szego, Burbea, Shimorin, Abuzyarova-Hedenmalm in the original; the remark on numerical experiments in Section 4.4.

## 4. Quoted results, credit, formal points
- **Goluzin 1937** (open point in STATUS.md): Section 9 and the German summary read in the original; result in issue 5. The point can be removed from STATUS.md for this paper, not for Groetzsch.
- **Bibliography:** 21 entries, all cited. Compared with Crossref: AH, AhB, BCR, Bu, FS, Gr, JN, Ke, MPV, Ne, ON, Sh agree; [I], [II], [Co], [N054] are own texts; for BeS, Fe, Go1, Go2, Gro Crossref has no matching entry; Go1 agrees with the title page of the original.
- **Novelty:** one short search found nothing that contains the theorems.
- **Formal points:** author line, pdfauthor and the acknowledgment sentence are as required; no other product names, no e-mail; 34 pages, no undefined reference, no overfull box; Figure 2 is correct; in Figure 1 the labels are correct, but the slits are not where the drawn hole gives them (optional improvement 4).

## 5. Optional improvements
1. Lemma 6.2: "If the sign changed at a time s_0" covers only signs with jumps; shorter and complete: "W(Z(phi_s x)) has the derivative 1 or -1 and is injective in s, so it is monotone".
2. (3.1): say once that the coordinate tau is chosen on the cover, so that the sign of the root is fixed for all Z in the class.
3. Section 10.3, last sentence: "limits, but not algebraic functions" could refer to Remark 7.4.
4. Figure 1: the drawn hole lies at the arguments -8 to 48 degrees, so 1/tau sends it to the arguments -24 to 4 degrees and to the opposite sector; the slits are drawn in the first and third quadrant. Computed slits for this hole (tested, the picture is right):
- (P) line 134. Old:
```latex
\draw[very thick] (0.35,0.55)--(1.25,0.55); \draw[very thick] (-0.35,-0.55)--(-1.25,-0.55);
```
  New:
```latex
\draw[very thick] (0.58,-0.19)--(1.65,-0.19); \draw[very thick] (-0.58,0.19)--(-1.65,0.19);
```
- (Q) line 140. Old:
```latex
\draw[very thick] (0.6,0.1)--(0.6,1.0); \draw[very thick] (-0.6,-0.1)--(-0.6,-1.0);
```
  New:
```latex
\draw[very thick] (1.04,-0.75)--(1.04,0.35); \draw[very thick] (-1.04,0.75)--(-1.04,-0.35);
```
5. Remark 4.7, line 598: by (F8) a factor e^{i theta} is needed. Old:
```latex
Let $\nu=\nu_Z$ with $Z\in\cE$, after a dilation.
```
  New:
```latex
Let $\nu=\nu_Z$ with $Z\in\cE$, after a dilation and a multiplication of $\nu$ by a number $e^{i\theta}$, see (F8).
```

## Log
- 23:45 PT: table, Sections 3 to 5 and verdict corrected; report closed.
- Between 23:36 and 23:41 PT (clock not read): report opened again. The first version said that both figures were correct and that every sentence of the introduction had been compared, but Figure 1 had not been looked at and the introduction had only been read through. Both were then done.
- 23:44 PT: second reading of the abstract, Section 1, (F1) to (F8), Lemma 9.1; issues 8 to 11 added, issues 2 and 5 corrected.
- 23:36 PT: Sections 3 to 5 and the verdict written; report closed.
- 23:36 PT: issues written.
- 23:32 PT: Section 9 derived, citations of [I], [II], [Co] compared, saved.
- 23:28 PT: Section 8 derived and saved.
- 23:28 PT: Sections 7, 11 derived and saved.
- 23:25 PT: Section 10 derived and saved.
- 23:23 PT: Sections 5, 6 derived and saved.
- 23:22 PT: Sections 2.3, 3, 4 derived and saved.
- 23:18 PT: skeleton, local copy, md5 compared.
