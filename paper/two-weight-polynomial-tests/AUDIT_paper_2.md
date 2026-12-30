Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Read: n017_paper_PT_audit_version/main.tex, md5 9f81508944641ad7a35aa5f49ea7a895, and main.pdf, 8 pages (the same main.tex is on the branch, commit e2b602d21). Auditor 2. Started 2026-12-30 12:13 PT, finished 2026-12-30 12:30 PT. The report of auditor 1 was not opened.

All theorems, corollaries, lemmas and remarks are true as printed, and the proofs are complete. Fatal 0, major 0, minor 2 (a missing credit; one sentence on open questions), cosmetic 3. All new texts were compiled together: 8 pages, no number changes.

# N017, paper PT, audit 2 of 2: "Two-weight inequalities for homogeneous kernels: when tests on polynomials are not enough"

## 1. Statements

| statement | verdict | what I derived |
|---|---|---|
| Lemma 2.1 | VALID | recursion with last coefficient not 0; constants independent of the interval by shifts; intervals with at most d elements |
| Lemma 2.2 (block) | VALID | (1-p')p = -p', (1-p)p' = -p; powers of K for p >= 2: K_2^(1/p) K^(-1/2) <= 2^(1/p); p < 2 by exchange; norm >= c_2 K^(1/2) |
| Lemma 2.3 (superposition), Remark 2.4 | VALID | off-diagonal part by Hoelder and (2.4); one pair of measures for all D |
| Theorem 1.3 (flat zeros), Lemma 4.1 | VALID | also if no z with z + kappa g(z) < eta exists; f(arctan z) is concave near 0; c_2 depends on C_1 and n only |
| Theorem 1.4 (zeros of order m) | VALID | reduction to m/(p-1) not an integer; exponents m(p'-1)-l are not 0, (n+m)(p-1)+l > 0 |
| **Corollary 1.5 (Riesz transforms of every order)** | VALID | see Section 2 |
| Proposition 1.6 | VALID | c = (17/16)^(-(n+1)/2); tests on all q for T, on indicators for T*; norm >= c K^(1/2) |
| Corollary 1.7 | VALID | (a) division by the product of the L_i^(m_i); (b) integer order m >= 1 along a great circle, m(p-1) irrational |
| **Lemma 5.1** and the remark after it | VALID (one word, issue 3) | see Section 2 |

## 2. The points of the task

**Corollary 1.5.** Y takes both signs on the sphere (mean value 0), so the open cone U = (Y > 0) has a boundary point zeta that is not 0. The largest ball in U around z touches the boundary of U in x_0 with abs(x_0 - zeta) < abs(zeta)/2, so x_0 is not 0, and Y(x_0) = 0. Hopf's lemma applies: Y is smooth, harmonic, positive in the ball, not constant. Euler's identity makes theta_0 and e orthogonal; the derivative of Y(cos t theta_0 + sin t e) at t = 0 is abs(x_0)^(1-m) abs(grad Y(x_0)) > 0. So the order is 1, also if zeta is a singular point of the nodal set. For p = 2: [IT, Corollary 1.6] with Omega' = 1, D = n+2m, as quoted. I also ran the construction from singular zeros (x_1x_2x_3 and two other polynomials, n = 3, 4): order 1 (`hopf.py`).

**Lemma 5.1.** The zero set is a finite union of points and arcs; a zero that is not isolated lies in an arc; at its end point all derivatives vanish because Omega is smooth. f'' has one sign near 0; f'' >= 0 would make f bounded from below. So f is concave, and f/log(1/t) tends to minus infinity. The remark on the Pfaffian closure is right: the graphs of exp and arctan are Rolle leaves; sine and cosine on bounded intervals come from arctan.

**Examples for p not 2, own test of one block** (`block_test.py`, output in the folder; evidence only). One Riesz transform in the plane, points of Section 3, p = 3 and p = 1.4, K = 4, 16, 64, 256: the norm is 2.0, 4.0, 8.0, 16.0. The largest ratios that I found in the tests with D = 0, 1, 3 (one function on one interval, and families of up to eight functions; gradient ascent) stay below 3.6 for T and T*; for K = 256 they are at most 3.13. For the flat zero exp(-1/t) and K = 4, 16 the picture is the same.

## 3. Issues

**Issue 1 (minor, credit). (P1) in Section 1.1.** For the vector of the Riesz transforms the theorem is due to Li, Shen, Volberg and Wick (p = 2) and to Li, Sawyer, Shen and Wick (all p); [IT] says so, this paper does not. I opened both preprints; they do not treat tests on polynomials for one Riesz transform and p not 2, so nothing in the results is affected.

Old (PT1a):

```latex
This is also true for vector-valued $\Omega$, for example for the vector of the Riesz transforms.
```

New (PT1a):

```latex
This is also true for vector-valued $\Omega$, for example for the vector of the Riesz transforms, where it is due to Li, Shen, Volberg and Wick \cite{LSVW} for $p=2$ and to Li, Sawyer, Shen and Wick \cite{LSSW} for all $p$.
```

Old (PT1b):

```latex
\bibitem[RSW]{RSW}
```

New (PT1b):

```latex
\bibitem[LSSW]{LSSW} J.~Li, E.~T. Sawyer, C.-Y. Shen, and B.~D. Wick, \emph{Quadratic testing for the Hilbert transform and the Riesz transforms}, preprint (2026), arXiv:2612.37913.
\bibitem[LSVW]{LSVW} J.~Li, C.-Y. Shen, A.~Volberg, and B.~D. Wick, \emph{Two-weight $T1$ theorem for the Riesz transform}, preprint (2026), arXiv:2612.32079.
\bibitem[RSW]{RSW}
```

**Issue 2 (minor). Section 1.5.** "for T, and by the corresponding functions for T*" is not true if both are meant. In Section 3 the points x_j = 2^j theta_0 go to infinity: a cube Q with y_0 not in 2Q contains only a bounded number of them, so for T* such functions do not see the norm; only those for T do. In Proposition 1.6 it is the other way round.

Old (PT2):

```latex
In all examples the norm is seen by the functions $\one_Q(y)|k(x_0,y)|^{p'-2}k(x_0,y)$, $x_0\notin2Q$, for $T$, and by the corresponding functions for $T^*$.
```

New (PT2):

```latex
In each of our examples the norm is seen by functions $\one_Q(y)|k(x_0,y)|^{p'-2}k(x_0,y)$, $x_0\notin2Q$, for $T$, or by the corresponding functions for $T^*$.
```

**Issue 3 (cosmetic). Proof of Lemma 5.1.**

Old (PT3):

```latex
otherwise it belongs to an arc of zeros, and $\theta_0$ is an end point of this arc.
```

New (PT3):

```latex
otherwise it belongs to a maximal arc of zeros of positive length, and $\theta_0$ is an end point of this arc.
```

**Issue 4 (cosmetic). Section 1.1.** The measures may have common point masses (Definition 1.1, and (P1), (P2) hold for them), so the kernel needs a value for x = y; [IT] puts 0.

Old (PT4):

```latex
$k_{a,b}(x,y)=\chi(\frac{|x-y|}a)\chi(\frac b{|x-y|})k(x,y)$ and
```

New (PT4):

```latex
$k_{a,b}(x,y)=\chi(\frac{|x-y|}a)\chi(\frac b{|x-y|})k(x,y)$ for $x\ne y$, $k_{a,b}(x,x)=0$, and
```

**Issue 5 (cosmetic). After Corollary 1.7.** The orders are integers, so p not 2 follows from the other condition.

Old (PT5):

```latex
it is enough that $p\ne2$ and that some zero of $\Omega$ has on some great circle an order $m$
```

New (PT5):

```latex
it is enough that some zero of $\Omega$ has on some great circle an order $m$
```

## 4. Quotations and formal points

[IT, Theorems 1.1, 1.2, Section 1.2, Corollaries 1.5, 1.6, Proposition 12.4], [GK, Theorem 1.4], [DC, Corollary 1.2]: compared, right. The example of the two half-lines (Section 1.4) is right. Bibliographic data compared with Crossref: right. Not opened: van den Dries and Miller, Speissegger, Vuorinen, Rahm-Sawyer-Wick, Sawyer 2019.
Build: three runs, 8 pages, no undefined references, no overfull boxes; no label twice, all entries cited. First line, author line, pdfauthor, acknowledgment in order; no other names of products, no e-mail address. Note for the merger: with the T1 encoding a machine without the cm-super fonts produces bitmap fonts; the main.pdf of the draft has Type 1 fonts only.

## 5. Optional

**O1.** The proof of Corollary 1.5 shows: for every Omega of class C^1 that has a zero with a nonzero gradient along the sphere, tests on polynomials do not decide for any p other than 2 (Theorem 1.4 with m = 1).
**O2.** Sheet N017 (md5 e995d98b), Theorem on tests on polynomials, (iii): it can be stated for the Riesz transforms of every order, as in Corollary 1.5. Otherwise sheet and paper agree.

## Log
- 12:13 PT: skeleton; reading started. Report 1 is not opened.
- 12:14 PT: lines 1-246: Definitions 1.1, 1.2, Lemmas 2.1, 2.2, 2.3, Remark 2.4, Theorem 1.4, Corollary 1.5 (Hopf's lemma, x_0 is not 0, orthonormal vectors), Lemma 4.1 (also the case that no z with z + kappa g(z) < eta exists) derived: correct.
- 12:16 PT: lines 250-300: Theorem 1.3, Corollary 1.7, Lemma 5.1 and the remark after it, Proposition 1.6 derived: correct. Wording to propose: "maximal" arc in Lemma 5.1. Next: companion papers, numerical test of one block.
- 12:20 PT: numerical test of one block (block_test.py): one Riesz transform, p = 3 and p = 1.4, K = 4, 16, 64, 256: norm 2, 4, 8, 16; the largest ratios found in the tests with D = 0, 1, 3 (one function and families) stay bounded. Flat zero exp(-1/t): the same for K = 4, 16. [IT, Theorems 1.1, 1.2, Corollaries 1.5, 1.6, Proposition 12.4], [GK, Theorem 1.4], [DC, Corollary 1.2] compared: right.
- 12:26 PT: Section 1.5 read again against the examples: "and by the corresponding functions for T*" is not right if both are meant (issue). Bibliography compared with Crossref. Build in order.
- 12:28 PT: credit missing in (P1): vector of the Riesz transforms, arXiv:2612.32079 (p = 2) and arXiv:2612.37913 (all p); both opened. Neither treats tests on polynomials for one Riesz transform and p not 2.
- 12:30 PT: texts compiled, report final.
