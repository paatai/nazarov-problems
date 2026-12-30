Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES** (three minor changes in the text; no fatal, no major point; all proofs are correct). Read: `paper/reflectionless-symmetry/main.tex`, md5 4b4a66f6d194510c1899e9e903b394da, commit 896aada30, 24 pages. Audit from 02:49 to 03:17 PT, 30 December 2026.

# Paper audit 1 of "Reflectionless measures with and without symmetry" (N060)

The second report was not opened. Every line of main.tex was read, every step was derived again. Sections 3–10 were read a second time, with the 11 places of STATUS.md in mind. **Theorem 1.10 can stay** (Section 2 below).

## 1. Table of statements

| Statement | Verdict | What was checked |
|---|---|---|
| (2.1), (2.2), Lemmas 3.1, 3.2 | VALID | constants, signs, P(r,r) = U(r,r)/2, coefficients f_j, averaging over O(d) |
| Lemma 3.3 (cut identity) | VALID | both ramps, a_j not tending to 0, choice of the subsequence, Fubini in (b); numerical test, Section 3 |
| Lemmas 4.1, 4.2 | VALID | each constant depends on d, s only; case of a bounded Q; regular cuts |
| Lemma 5.1, Theorem 1.1(b), existence | VALID | minimizer, no merging (gain of order eps^{1-beta} against loss of order eps), first variation, uniform integrability at small labels, no merging in the limit |
| Lemma 6.1, Lemma 6.2 (a), (b) | VALID | (6.1) pair by pair, no crossing of the singularity, (6.3) in all cases, (6.4), X(kappa) -> 0 with one sharp cut-off, X' in (b) |
| Lemma 6.3 (a), (b) | VALID | choice of lambda_i, (6.5), signs for r_j > 2R, T^+, T^-, monotonicity of the barriers |
| Theorem 1.1(a), (b), uniqueness; Corollary 1.2 | VALID | order of the constants: first k, then eps; Step 2 with one of G^+, G^- |
| Proposition 1.3 and the remark after it | VALID | (6.6), both sides of an atom, limits of Phi at the ends of a gap |
| Lemmas 7.1, 7.2, Theorem 1.4 | VALID | exponents, closure of the group, use of Levi-Civita/Segre, disjointness; class (P) rests on [OM, Corollary 1.4], compared |
| Proposition 1.5, Lemma 8.1 | VALID | sign, far pairs, separation of the cone, case lambda = 0 |
| Section 8.3 (convexity), Lemma 8.2 | VALID | continuity principle, test functions in (1), (2), (4), growth o(R^2) from restricted growth alone, powers of R, bounded density |
| Theorem 1.7 | VALID | rests on [RP, Theorem I, Lemmas 25.2, 25.4–25.6]; statements and hypotheses compared, they fit |
| Lemmas 9.1–9.6 | VALID | 0.3535 >= 1/3; symbol of degree p uniformly in delta; linear parts; local gradient; criterion; no group |
| Lemmas 10.1–10.5 | VALID | F^(0) is summable because the sum of omega is -w_*; 0.45/3 = 0.15; sqrt2 · 0.95 = 1.3435 > 1.3; Schur complement; transversality |
| Theorem 1.8 (a), (b), (c) | VALID | implicit function theorem, shift by pi, reversed order excluded |
| Corollary 1.9 (a), (b) | VALID | uniform boundedness, weights gamma_m, Baire; claim and quotient topology in (b) |
| Theorem 1.10 | VALID | Section 2 |
| Remark 11.1 | VALID WITH FIX | list of the known measures is incomplete (F3) |
| Remarks 11.2, 11.3 | VALID | Theorem CF and its condition (G) compared |

## 2. Theorem 1.10 (equal layers in every dimension)

Derived again twice: the two symmetries of the configuration; h has only frequencies with odd sum of the M_i, sigma only with even sum; no mixed terms; the second multiplier is comparable to r^{beta-1}; for |M| > 1 the first one is at least E(sqrt2 k_*) > 0; Crandall–Rabinowitz; N_0 = 0 implies T_0 = 0; the field on the other layers (the two ways of summation differ by O(I^{-beta})); Lemma 9.6. No error.

The only facts taken from outside are E' > 0, E(0+) < 0, E -> infinity ([UL, Proposition 4.2(ii)]). They fit. I also have an independent proof by Poisson summation (O1 below), so the theorem does not depend on [UL]. Numerical test: for beta = 0.2, 0.5, 0.8 the ratio of E for n = 3 to E for n = 1 does not depend on r (2.855993, 2.513274, 2.243995), E increases, and the values at small r agree with E(0+) = -6.5258, -8.0828, -9.1652.

## 3. Own numerical test of the first part

d = 3, s = 2.2, 2.5, 2.8, closed form of the sphere kernels, 12 spheres with random masses and a confining force: the cut identity (3.7) holds with relative error below 1e-15. With 10, 20, 40, 80 equal spheres the ratios of the first radii converge. Masses 2^j give radii with a constant ratio in the middle (1.2589, 1.2543, 1.2378); this agrees with [RP, Theorems N, P] and with F1.

## 4. Necessary changes of main.tex

Fatal: none. Major: none. Every old text occurs exactly once in main.tex (checked by a script), and the file compiles after all changes of this report (25 pages, no undefined reference, no overfull line).

**F1** (minor, wrong direction of a quoted result). Section 1.5, line 184

[RP, Theorem N(ii)] says: for every ratio lambda > 1 of the RADII there is exactly one exponent kappa, that is, exactly one ratio of the MASSES. That different lambda give different ratios of the masses is not proved there (Remark 9.10(b) of [RP]: "Numerically, kappa_* is strictly increasing; we do not prove this"). The printed sentence claims exactly this converse. It is true, but it is new: it follows from Theorem 1.1. If mu has the masses q^j, then q mu has the same mass structure, so it is a dilate of mu.

Old:

```latex
For one special family of concentric spheres, with masses that form a geometric sequence in both directions, it was known that there is exactly one ratio of the radii for each ratio of the masses \cite{RP}.
```

New:

```latex
For one special family of concentric spheres, with radii and masses that form geometric sequences in both directions, it was known that for each ratio of the radii there is exactly one ratio of the masses \cite[Theorem~N]{RP}. Theorem~\ref{thm:radial} gives the converse: if the masses are $q^j$, $j\in\Z$, with $q>1$, then the radii form a geometric sequence, and its ratio is determined by $q$, because $\mu$ and $q\mu$ have the same mass structure.
```

**F2** (minor, credit). Section 1.5, line 184

I read the arXiv version of [BCLR]. It treats one sphere: its equilibrium radius, its stability and instability, and the fact that splitting it into two spheres can lower the energy. There is no result on equilibria of several concentric spheres.

Old:

```latex
For finitely many shells and forces that are repulsive at short and attractive at long distances, equilibria on concentric spheres were studied by Balagu\'e, Carrillo, Laurent and Raoul \cite{BCLR}.
```

New:

```latex
For forces that are repulsive at short and attractive at long distances, the equilibrium on one sphere and its stability were studied by Balagu\'e, Carrillo, Laurent and Raoul \cite{BCLR}.
```

**F3** (minor, incomplete list). Remark 11.1, line 992

For d = 2 the undulated layers with periodic masses w_j of [UL, Theorem 1.1] are neither in Theorem 1.8 (one light layer) nor in Theorem 1.10 (equal masses), and the printed list omits them.

Old:

```latex
one knows measures on finitely many hyperplanes through a common $(d-2)$-plane and, for $d\ge3$, products of $m_{d-2}$ with plane measures \cite{UL}.
```

New:

```latex
one knows measures on finitely many hyperplanes through a common $(d-2)$-plane, undulated layers in the plane with periodic masses and, for $d\ge3$, the products of $m_{d-2}$ with these plane measures \cite{UL}.
```

## 5. References, quotations, credits

- **[JNRT]** (arXiv:1602.02821) opened. Definition in Section 3.5, the three examples and the quotation "remains an interesting open problem" in Section 5: correct, word for word.
- **[OM]**, **[RP]** (version 18), **[UL]** opened; every citation in main.tex compared: [OM, Theorem 1.3, Corollary 1.4], [RP, Theorem I, Theorem CF, Lemmas 25.2, 25.4, 25.5, 25.6], [UL, Theorem 1.1, Proposition 4.2(ii), Section 6]. All fit, except F1. Titles and version number are correct.
- **[CRS]** (Theorem 4.1), **[BKK]** (Theorem 1), **[CDM]**, **[CFSW]**, **[MNT]**, **[HWe]**, **[BCLR]**, **[Ce]** opened in the arXiv versions. The descriptions in Section 1.5 are correct, except F2; for [CRS] see O3.
- Data of all journal articles compared with Crossref: volume, year, pages are correct. [LC] and [Se] agree with nos. 75 and 129 in the list of [Ce].
- **Not opened:** [CSS], [CS], [FKS], [CR], [La], [HW], [LC], [Se]. They are used for standard facts. The chapters given for [La] and [HW] are right by secondary sources: the continuity principle is [La, Theorem 1.7]; "the Hilbert cube is not the countable sum of finite-dimensional spaces" is statement A) in [HW, Chapter IV, Section 6]; Chapter VII of [HW] is "Dimension and Measure" (see O7).
- History of the isoparametric hypersurfaces: see O5.

## 6. The sheet N060 (`problems/N060-full-description-of-reflectionless-measures-for/problem.tex`)

I compared the head of the sheet, items (38), (39), (40), "Still open", the state of the checks and the list of papers with main.tex, sentence by sentence. The theorems in (38), (39), (40) and the consequences (a), (b), (c) of (40) agree with Theorems 1.1, 1.4, 1.7, 1.8, Propositions 1.3, 1.5 and Corollary 1.9. "All data depend smoothly" in (40) is justified by the proof (see O2). The following changes are necessary; each old text occurs exactly once, and the sheet compiles with all of them.

**S1.** Head, line 39. The sentence is about all three classes (P), (S), (C). That the part of the measure without atoms has a density is known only in case (P) ([OM, Proposition 2.1(ii)], from [RP]). For spheres and cylinders the paper does not prove it, and the proof for the line does not carry over directly, because it uses convexity along monotone rearrangements.

Old:

```latex
which masses sit on single hyperplanes, spheres or cylinders, in which order, and how much mass with a density lies between them.
```

New:

```latex
which masses sit on single hyperplanes, spheres or cylinders, in which order, and how much other mass lies between them (in case (P) the other mass has a density).
```

**S2.** Item (38), line 198, same reason.

Old:

```latex
and mass with a density between them is allowed; for $S=\emptyset$
```

New:

```latex
and other mass between them is allowed; for $S=\emptyset$
```

**S3.** Item (38), line 198. The sentence before is about sequences w_0, w_1, ...; the measures of (11) have spheres for all j in Z.

Old:

```latex
and then the radii are unique up to a common factor; (11) is the case of a geometric sequence.
```

New:

```latex
and then the radii are unique up to a common factor. The same holds for masses $w_j$, $j\in\Z$, with $\sum_{j<0}w_j<\infty$, where the spheres accumulate at the centre; (11) is the case of a geometric sequence, and the uniqueness shows that there is exactly one ratio of the radii for each ratio of the masses.
```

**S4.** Item (38), outline, line 200. Same as F2.

Old:

```latex
Equilibria of finitely many shells for attractive-repulsive forces were studied by Balagu\'e, Carrillo, Laurent and Raoul \cite{BCLR13}.
```

New:

```latex
For attractive-repulsive forces the equilibrium on one sphere and its stability were studied by Balagu\'e, Carrillo, Laurent and Raoul \cite{BCLR13}.
```

**S5.** Item (39), outline, line 204. Theorem 4.1 of that paper assumes that the gradient is at most R^{s+alpha} on the ball of radius R with s+alpha < 1. In our situation only o(R) is known, so the theorem cannot be applied directly.

Old:

```latex
(One can also use the classification of convex global solutions by Caffarelli, Ros-Oton and Serra \cite{CRS17}.)
```

New:

```latex
(Convex global solutions whose gradient is $O(|x|^\gamma)$ with $\gamma<1$ were classified by Caffarelli, Ros-Oton and Serra \cite{CRS17}; here one knows only $o(|x|)$.)
```

**S6.** Item (40): addition. Theorem 1.10 is not on the sheet.

Old:

```latex
contains a closed subset homeomorphic to the Hilbert cube; so it is not a countable union of finite-dimensional sets.
```

New:

```latex
contains a closed subset homeomorphic to the Hilbert cube; so it is not a countable union of finite-dimensional sets.

\emph{Equal layers in every dimension.} For $d\ge2$, $s\in(d-1,d)$ and all small $\alpha\ne0$ there are $k>0$ and continuous functions $h=\alpha(\sum_i\cos\theta_i+o(1))$ and $\sigma=o(\alpha)$, $2\pi$-periodic in all $d-1$ variables and with mean $0$, such that the sum over $j\in\Z$ of the measures $(1+\sigma(kx'))\,dx'$ on the layers $y=j+(-1)^jh(kx')$ is reflectionless, and it is invariant under no nontrivial one-parameter group of rigid motions. For $d=2$ this is (37)(a); for $d\ge3$ the measures in (37)(a) are products with $m_{d-2}$, and these are not.
```

**S7.** State of the checks, line 236. Only after both audits and the merge.

Old:

```latex
(38)--(40): the paper with the proofs has not been audited yet.
```

New:

```latex
The statement on equal layers in (40) comes from the blind reader of (40); its proof was checked line by line by the auditors of the paper. (38)--(40): in addition two independent audits of the paper.
```

**S8.** List of papers, line 239, only after the merge: replace "draft, not yet audited as a paper" by the version, the number of pages and "paper final, passed two independent paper audits".

## 7. Optional improvements (not necessary)

**O1.** Theorem 1.10, line 984 (recommended). A direct proof of the facts taken from [UL]. Then Theorem 1.10 is proved completely in this paper, up to standard theorems. Derived and checked: q(r,.) has the Fourier transform -C(r^2+eta^2)^{-1+beta/2}; g_r is continuous with exponential decay and an integrable transform (it is O(eta^{beta-2})), so Poisson summation is allowed; the alternating sign moves the frequencies to the odd multiples of pi, where the transform is positive.

Old:

```latex
According to that proposition, $E$ is real-analytic on $(0,\infty)$ with $E'>0$, $E(0+)<0$ and $E(r)\to\infty$ as $r\to\infty$. Let $k_*$ be its zero.
```

New:

```latex
According to that proposition, $E$ is real-analytic on $(0,\infty)$ with $E'>0$, $E(0+)<0$ and $E(r)\to\infty$ as $r\to\infty$. This can also be seen directly. The function $g_r=-\partial_r\partial_t^2q(r,\cdot)$ is continuous on $\R$ with $g_r(0)=c_1(1+\beta)r^\beta$, and by the formula in Lemma~\ref{lem:q} its Fourier transform is $C(2-\beta)\,r\,\eta^2(r^2+\eta^2)^{-2+\beta/2}\ge0$ with $C>0$. So Poisson's summation formula gives $E'(r)=\sum_{i\in\Z}(-1)^ig_r(i)>0$. We have $|\partial_t^2q(r,i)|\le\int|\partial_tK_v(z,i)|\,dz\le C|i|^{-1-\beta}$. Hence $E(r)-c_1r^{1+\beta}$ is bounded, and $E(r)\to2\sum_i\phi'(i)<0$ as $r\to0$, where $i$ runs over the positive and negative odd integers. Let $k_*$ be the zero of $E$.
```

**O2.** Theorem 1.8(a), line 158. The proof gives more than continuity (Lemma 10.3(b), Lemma 10.4, implicit function theorem), and the sheet says "smoothly".

Old:

```latex
All data depend continuously on $(\omega,\alpha)$.
```

New:

```latex
All data depend smoothly on $(\omega,\alpha)$, in the norms of Section~\ref{sec:light}.
```

**O3.** Section 1.5, line 186. The hypothesis in [CRS, (1.7), (4.2)] is a power bound with an exponent below 1 for the gradient. The change explains why the version in [RP, Section 25] is needed.

Old:

```latex
Convex global solutions of the obstacle problem with less than quadratic growth were classified by Caffarelli, Ros-Oton and Serra \cite{CRS}.
```

New:

```latex
Convex global solutions $v$ of the obstacle problem with $|\nabla v|\le C(1+|x|)^\gamma$, $\gamma<1$, were classified by Caffarelli, Ros-Oton and Serra \cite{CRS}; here we know only $\nabla v=o(|x|)$.
```

**O4.** Proof of Theorem 1.7, line 707. Lemma 8.2 is used here, but it is cited nowhere.

Old:

```latex
Choose linearly independent vectors $e_1,\dots,e_d$ in the interior of $\Sigma$, and let
```

New:

```latex
By Lemma~\ref{lem:cone} there are linearly independent vectors $e_1,\dots,e_d$ in the interior of $\Sigma$. Let
```

**O5.** Proof of Lemma 7.2, line 594. By the survey [Ce] the case d = 3 is due to Somigliana (1919); see also Levi-Civita and Segre.

Old:

```latex
By the theorem of Levi-Civita \cite{LC} ($d=3$) and Segre \cite{Se}
```

New:

```latex
By the theorem of Somigliana and Levi-Civita \cite{LC} ($d=3$) and Segre \cite{Se}
```

**O6.** Section 1.2, line 85. It prevents the misreading that occurred on the sheet (S1).

Old:

```latex
The atoms may accumulate, also at $0$, and $\nu$ may have a non-atomic part.
```

New:

```latex
The atoms may accumulate, also at $0$, and $\nu$ may have a non-atomic part. (On the line the non-atomic part has a density \cite{RP}; for concentric spheres we do not prove this.)
```

**O7.** Section 8.3, line 635: exact place.

Old:

```latex
\cite[Chapter~I]{La}
```

New:

```latex
\cite[Theorem~1.7]{La}
```

**O8.** Proof of Corollary 1.9(b), line 967: exact place.

Old:

```latex
\cite[Chapter~IV]{HW}
```

New:

```latex
\cite[Chapter~IV, \S6]{HW}
```

## 8. Formal points

- First page and author field of the PDF: "Curated by Paata Ivanisvili". The acknowledgments sentence is there, word for word. No other product or company name, no e-mail address, no "??" in the PDF.
- main.pdf belongs to main.tex: a test build gives the same text and 24 pages. No undefined reference, no uncited entry, no overfull line; three harmless warnings about formulas in bookmarks.
- STATUS.md: after the merge, point 11 of its list ("Theorem 1.10 has had no hostile audit") and the line "Status: DRAFT" must be changed.

## 9. Limits of this audit

The companion papers [OM], [RP], [UL] were not audited again; I compared the quoted statements and their hypotheses. The numerical tests are only checks of constants and signs. The outside sources listed as "not opened" in Section 5 were not read.
