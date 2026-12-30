Curated by Paata Ivanisvili

# N213, paper audit 1: "The heat smoothing conjecture in Gauss space for exponents at least two"

**Verdict: ACCEPT WITH FIXES.** No fatal issue, no major issue, 11 minor ones (five of them are missing credits), 4 cosmetic ones, 5 points on the sheet.
main.tex read: md5 1aee0571cd15b8e3e5694af460f46137 (whole text, line by line, tex and pdf). Report finished 2026-12-30 09:59 PT, started 2026-12-30 08:46 PT.
Not opened: n213_AUDIT_paper_2.md, n213_W2_blind_reconstruction.md and its copy, AUDIT.md of the target.

The four theorems and the corollary are true as printed, with the printed constants, and the proofs are complete. The statements that only the writer had read are correct, too.

## Statement table
| Statement | Verdict | Remark |
|---|---|---|
| Theorem 1.1(a), (b) | VALID | rate 2d/p, all n, p >= 2, values in H |
| Theorem 1.1(c) | VALID | 2/p for all d together, n = 1 |
| Theorem 1.2(a), (b) | VALID | |
| Theorem 1.2(c) | VALID | for all n together |
| Corollary 1.3 | VALID WITH FIX | "best possible" needs "for all d together" (issue 6) |
| Section 1.4 (i), (1.2); (ii); (iii) | VALID | credits missing (issue 11) |
| Theorem 1.4 = 2.1 | VALID | |
| (2.1)-(2.4), Lemma 2.2 | VALID | |
| Lemmas 3.1, 3.2 | VALID | |
| Lemma 3.3 | VALID | case G is a special case of a theorem of Janson (issue 1) |
| Section 4 (4.1-4.4) | VALID | |
| Lemma 5.1 | VALID | |
| Lemma 5.2, Steps 1-6; Remark 5.3 | VALID | C = nC_1 depends on n (issue 7) |
| Lemma 6.1, Section 6.2 | VALID | positivity can be said at once (issue 12) |
| Lemma 7.1, Lemma 7.2 | VALID | constants independent of n in 7.2 |
| Remark 8.1 | VALID | |
| Remark 8.2 | VALID WITH FIX | one of the two "failures" can be repaired (issue 5) |
| Section 1.6, last paragraph | FALSE as printed for a fixed dimension in Gauss space | issue 4 |
| Sheet, version S2 | VALID WITH FIXES | see below |

**Issues 1 to 4 of the hostile audit of W2 are carried out:** 1 (bound for m^q and density: Lemma 7.1, second paragraph; Section 4.2), 2 (Theorem 1.1(c); not yet in Corollary 1.3, issue 6), 3 (positivity and continuity of F_R: Sections 6.1, 6.2), 4 (Fejér means and full functional on the torus: Lemma 6.1, Section 6.1). Its issue 7 (Janson's theorem "should be quoted") is not carried out: issue 1 below.

**Is it known?** I found no earlier proof of Theorem 1.1 or of Corollary 1.3 for n >= 2, p > 2 (1 < q < 2), and none with the constant 2/p for n = 1. Newest outside result: Cortooms, 17 December 2026, d/(log d)^2. Searches: arXiv (about 45 queries), OpenAlex citation lists of EI23, HMO17, CGR10, Li13, Planchon, zbMATH Open, the server and the repository of Cort26, the authors' public notes. MathSciNet was not reachable. So "new as far as we can tell" is justified for Theorems 1.1(a), (b), 1.2, 1.4 and Corollary 1.3.

## Issues
Classes: minor = to be fixed before publication, no theorem or proof changes; cosmetic = short. All replacements were applied to a scratch copy: every old text occurs exactly once, the result compiles (14 pages) without undefined references. The same list as a program: `n213_AUDIT_paper_1_code/fixes.py`.

**1 (minor, credit). Section 1.5, the first inequality in (1.6) = Lemma 3.3.** "is related to" is too weak. In case G the lemma is a special case of Janson 1997, Theorem 2 (opened): take the linear map x_j -> e^{-p tau/2} zeta_j; the condition there becomes A+(p-1)B <= e^{p tau}, that is 1+(p/2)(e^{2tau}-1) <= e^{p tau}. The proof by differentiation in tau is the heat flow proof; Ivanisvili and Nazarov (arXiv:1907.11359, Section 1.2) say that Janson's argument was rewritten in terms of heat flows by Hu, in his book, Section 7.1 (I saw only the first lines of that section). Issue 7 of the W2 audit asked for this.
Line 140. Replace
```
The first inequality in \eqref{eq:sandwich} is related to the complex hypercontractivity of Weissler \cite{Wei79} and Janson \cite{Jan97}.
```
by
```
The first inequality in \eqref{eq:sandwich} is a case of complex hypercontractivity, which goes back to Weissler \cite{Wei79}. It is contained in a theorem of Janson on linear maps between complexified Gaussian Hilbert spaces \cite[Theorem~2]{Jan97}, see also Lieb \cite{Lie90}: for the map $x_j\mapsto e^{-\frac p2\tau}\zeta_j$ the condition of Janson is $A+(p-1)B\le e^{p\tau}$, and this is Bernoulli's inequality $1+\frac p2(e^{2\tau}-1)\le e^{p\tau}$. We give a direct proof, which includes the torus. It is a computation along the heat flow, like Hu's version of Janson's proof \cite[Section~7.1]{Hu16}.
```

**2 (minor, credit). Sections 1.5, 3: the measures w_tau.** The orthogonality of the Hermite polynomials in L^2(w_tau) is the theorem of van Eijndhoven and Meyers (1990; zbMATH review read, same family after scaling). The same measures, as laws of X cosh s + iY sinh s with e^{2tau} = cosh 2s, are the tool of Chen, Chewi, Lu and Zhang (arXiv:2609.32851, Section 4.1, Lemma 4.2), and a close variant is used in the note [Iva26], for the opposite inequality (degrees at most d, p >= 2). A reader who knows these texts will miss the reference.
Line 130. Replace
```
because in $L^2(w_\tau)$ the functions $H_\alpha(\zeta)$ are orthogonal with norms $(\alpha!)^{1/2}e^{|\alpha|\tau}$.
```
by
```
because in $L^2(w_\tau)$ the functions $H_\alpha(\zeta)$ are orthogonal with norms $(\alpha!)^{1/2}e^{|\alpha|\tau}$; this is a theorem of van Eijndhoven and Meyers \cite{EM90}.
```
Line 140. Replace
```
The use of the central limit theorem in Remark~\ref{rem:transfer} is as in \cite{EI23,HI26}.
```
by
```
The measure $w_\tau$ is the law of $X\cosh s+iY\sinh s$, where $X$, $Y$ are independent with law $\gamma$ and $e^{2\tau}=\cosh 2s$. Complex Gaussian vectors of this kind were used recently for the opposite question, in the proofs of the Bernstein--Markov inequalities for polynomials of degree at most $d$ and $p\ge2$, see \cite{Iva26} and Chen, Chewi, Lu and Zhang \cite[Section~4]{CCLZ26}. The use of the central limit theorem in Remark~\ref{rem:transfer} is as in \cite{EI23,HI26}.
```

**3 (minor, credit). Sections 1.1, 1.3: the source of the problem is not cited.** N213 comes from Ivanisvili-Nazarov, IMRN 2022, Section 1.3. That paper (Corollary 1.1), with Eskenazis-Ivanisvili 2020 (Theorem 11), also gives a better bound than Meyer for 2 < p < 4+2 sqrt 2, so the list "What was known" is incomplete.
Line 54. Replace
```
in \cite[Conjecture~1.1]{HMO17} it is stated for all $1<p<\infty$.
```
by
```
in \cite[Conjecture~1.1]{HMO17} it is stated for all $1<p<\infty$; see also Ivanisvili and Nazarov \cite[Section~1.3]{IN22}.
```
Line 84. Replace
```
in place of $t$, see \cite[Lemma~5.4]{MN14}. Cortooms
```
by
```
in place of $t$, see \cite[Lemma~5.4]{MN14}. For $2<p<4+2\sqrt2$ complex hypercontractivity gives more, namely $\min\{t,t^{1/\beta_p}\}$ in place of $t$ with $\beta_p=\frac2\pi\arcsin\frac{2\sqrt{p-1}}p>\frac12$, see Eskenazis and Ivanisvili \cite[Theorem~11]{EI20} and Ivanisvili and Nazarov \cite[Corollary~1.1]{IN22}. Cortooms
```

**4 (minor, wrong sentence). Section 1.6, last paragraph.** "It is also open which constants are best for a fixed dimension" is false for Theorem 1.1: functions of one variable are functions on R^n, so (a) and (c) give the best constant 2/p, for all d together, in every fixed dimension. It is open only in flat space. Also Theorem 1.2 of [HMO17] improves (a), and Theorem 1.6 there improves (b), not only the bound for |Nf|_p.
Line 147. Replace
```
It is also open which constants are best for a fixed dimension or a fixed $d$. For $d=1$ better constants than $\frac2p$ are known: \cite[Theorem~1.2]{HMO17} gives $\frac{2(p-1)}{p^2-2p+2}$ in place of $\frac{2d}p$ in the lower bound for $\|Nf\|_p$.
```
by
```
It is also open which constant is best in Theorem~\ref{thm:gauss} for a fixed $d$, and in Theorem~\ref{thm:flat} for a fixed dimension. (In Gauss space the constant $\frac2p$ is best possible for all $d$ together in every fixed dimension, by Theorem~\ref{thm:gauss}(a), (c).) For $d=1$ better constants than $\frac2p$ are known: \cite[Theorems~1.2 and~1.6]{HMO17} give $\frac{2(p-1)}{p^2-2p+2}$ in place of $\frac{2d}p$ in Theorem~\ref{thm:gauss}(a), (b).
```

**5 (minor, wrong sentence). Remark 8.2.** "the proof fails at two places ... this cannot be repaired" is right only for the second place. For r > 2 Lemma 3.3 holds with e^{-(r/2) tau N}: the coefficient of |K|^2 is then -r(r-2)(Lambda-1)/4 and that of eps is (1-r/2)Lambda, both <= 0 (checked by algebra and numerically; also Janson, Theorem 2). So [HI26] gives more than the remark says: Theorem 1.4 itself is false for every r > 2 in some dimension.
Line 577. Replace
```
\emph{Exponents below $2$.} For $1<p<2$ we have $r=p'>2$, and the proof fails at two places. In the proof of Lemma~\ref{lem:lower} the bound for $J'$ has the wrong sign, and in Lemma~\ref{lem:key} the function $(1-\frac r2)\log(|K_0|^2+\eps)$ is no longer plurisubharmonic. By \cite{HI26} this cannot be repaired. For $p=2$, that is $r=2$, the same formulas hold with equality, and $\cN_\tau^*(f)=\|e^{-\tau N}f\|_2$ in both cases. For these exponents what remains true is the dual statement in Corollary~\ref{cor:dual}.
```
by
```
\emph{Exponents below $2$.} Let $1<p<2$, so $r=p'>2$. Lemmas~\ref{lem:upper} and~\ref{lem:decay} hold without change, and Lemma~\ref{lem:lower} holds with $e^{-\frac r2\tau N}$ in place of $e^{-\frac p2\tau N}$, by the same computation. But in Lemma~\ref{lem:key} the function $(1-\frac r2)\log(|K_0|^2+\eps)$ is no longer plurisubharmonic, and this cannot be repaired. Indeed, if Theorem~\ref{thm:conv} were true in all dimensions for some $r>2$, then we would get \eqref{eq:HS} in Gauss space for $p=r'$ with $c_p=\frac2r$, as in Section~\ref{ss:scalar}, and this is false by \cite{HI26}. So for every $r>2$ Theorem~\ref{thm:conv} is false in some dimension. For $1<p<2$ what remains true is the dual statement in Corollary~\ref{cor:dual}. For $p=r=2$ the formulas hold with equality, and $\cN_\tau^*(f)=\|e^{-\tau N}f\|_2$ in both cases.
```

**6 (minor). Corollary 1.3.** For a fixed d the constant is not best possible in general (d = 1, [HMO17]). Theorem 1.1(c) says it precisely, the corollary does not.
Line 96. Replace
```
The constant $\frac2{q'}=\frac{2(q-1)}q$ is best possible, already for $n=1$. If
```
by
```
The constant $\frac2{q'}=\frac{2(q-1)}q$ is best possible for all $d$ together, already for $n=1$. If
```

**7 (minor). Section 1.1, last sentence of the first paragraph.** The announcement is wrong for the auxiliary constants: C = nC_1 in Lemma 5.2, C after (2.2) and in (6.1), C in Section 6 depend on n (this is harmless, because m_R -> 0 for fixed n).
Line 48. Replace
```
Constants never depend on $n$ or on $\cH$, unless we say so.
```
by
```
The constants in the theorems do not depend on $n$ or on $\cH$. In the proofs in Sections~\ref{sec:notation}--\ref{sec:conv} the dimension $n$ is fixed, and auxiliary constants may depend on it.
```

**8 (minor). Section 1.4, second sentence.** (1.1) is true for q = 2.
Line 89. Replace
```
By duality Theorem~\ref{thm:gauss} is a statement on exponents $q\le2$, where \eqref{eq:HS} is false.
```
by
```
By duality Theorem~\ref{thm:gauss} is also a statement on the exponents $q\le2$, although \eqref{eq:HS} is false for $q<2$.
```

**9 (minor). Section 2, first sentence.** Section 4 lies between Sections 2 and 6 and treats values in H, p = 2 and q <= 2.
Line 150. Replace
```
In Sections~\ref{sec:notation}--\ref{sec:conv} all functions are scalar, $1<r<2$ and $p=\frac r{r-1}$.
```
by
```
In Sections~\ref{sec:notation}, \ref{sec:ends}, \ref{ss:scalar}, \ref{sec:second} and~\ref{sec:conv} all functions are scalar, $1<r<2$ and $p=\frac r{r-1}$.
```

**10 (minor, credit). Section 1.3, flat space.** The comparison with Li is fair: (1.5) is proved in Remark 1.4 there by interpolation on the functions with a spectral gap, and with the spectrum outside a ball this argument would give 2d/p, which (c) refutes. But Li himself points out the difficulty in a later paper with Sire (Trans. AMS 376 (2023), Remark 4.2) and proves bounds with constants that depend on the dimension (Theorems 4.1, 4.2 there). Danchin's lemma is for an annulus (after Li's description).
Line 86. Replace
```
Bounds as in Theorem~\ref{thm:flat}(b), with a constant that may depend on $n$, are due to Planchon \cite{Pla00} for $p>2$ and to Danchin \cite[Lemma~A.5]{Dan01} for $1<p<2$; see Li \cite{Li13} for further results and references.
```
by
```
Bounds as in Theorem~\ref{thm:flat}(b), with a constant that may depend on $n$, are due to Planchon \cite{Pla00} for $p>2$ and, for frequencies in an annulus, to Danchin \cite[Lemma~A.5]{Dan01} for $1<p<2$; see Li \cite{Li13} for further results and references.
```
Line 86. Replace
```
On a proper subspace such an interpolation is not available in general.
```
by
```
On a proper subspace such an interpolation is not available in general; Li and Sire \cite[Remark~4.2]{LS23} discuss this difficulty and prove such bounds on the torus with constants that depend on the dimension.
```

**11 (minor, credit). Section 1.4 (ii), (iii).** The equivalence of a lower bound for |Nf|_p with a second order Jackson inequality is stated in [HI26, Section 1]. The failure of the gradient bound for exponents below 2, hence of (1.3) for q > 2, is Theorem 1 of the note of Heilman and Ivanisvili of 18 November 2026.
Line 108. Replace
```
This is the last line of Corollary~\ref{cor:dual}. (iii)
```
by
```
This is the last line of Corollary~\ref{cor:dual}. That an inequality of this kind is equivalent to a lower bound for $\|Nf\|_{q'}$ is noted in \cite[Section~1]{HI26}. (iii)
```
Line 113. Replace
```
For $2<q<\infty$ no such constant exists. Indeed, for the exponent
```
by
```
For $2<q<\infty$ no such constant exists, see \cite[Theorem~1]{HI26a}. This also follows from \cite{HI26}: for the exponent
```

**12 (cosmetic). Sections 6.1, 6.2.** "this will also follow" announces a second argument that is not given. A direct one works for all R >= 2.
Line 433. Replace
```
For large $R$ and all $\tau\in I$ it is positive; this will also follow from \eqref{eq:limit}.
```
by
```
It is positive for all $R\ge2$ and $\tau\in I$: the function $K(\zeta)=\overline{f(\bar\zeta)}$ is holomorphic and equal to $\overline f$ on $M$, so $\ell_R(K)>0$.
```
Line 463. Replace
```
Let $R$ be so large that $\cN^*_{\tau,R}(f)>0$ on $I$, and let
```
by
```
Let $R\ge2$ and
```
Line 445. Replace
```
There is a polynomial $K$ with $\ell(K)\ne0$, so $\cN_\tau^*(f)>0$.
```
by
```
For $K(\zeta)=\overline{f(\bar\zeta)}$ we have $\ell(K)=\int_M|f|^2d\mu>0$, so $\cN_\tau^*(f)>0$.
```

**13 (cosmetic). Bibliography, [Pla00].** Title after Crossref and zbMATH.
Line 621. Replace
```
\emph{Sur un in\'egalit\'e de type Poincar\'e}
```
by
```
\emph{Sur une in\'egalit\'e de type Poincar\'e}
```

**14 (cosmetic). Section 1.1.** Mendel and Naor treat "the classical scalar case X = C". The text of Problems 2.3, 2.4 on the list has Lin{x^k, k >= d}; only the remarks there replace x^k by Hermite polynomials. The paper claims an answer to these problems, so it should say which version is meant.
Line 50. Replace
```
asked, for real functions on the Hamming cube
```
by
```
asked, for scalar functions on the Hamming cube
```
Line 54. Replace
```
is its weaker form $\|Nf\|_p\ge c_pd\|f\|_p$. We prove
```
by
```
is its weaker form $\|Nf\|_p\ge c_pd\|f\|_p$. (The list has the powers $x^k$ in place of the Hermite polynomials; this is corrected in the remarks there.) We prove
```

**15 (cosmetic). After Theorem 1.1.** Theorem 5 of [Cort26] is stated for the cube.
Line 65. Replace
```
in a more precise form with an error term for each $d$. We give
```
by
```
in a more precise form with an error term for each $d$ (the theorem there is on the cube, and its proof starts on the Gaussian line). We give
```

**New entries of the bibliography** (for issues 1, 2, 3, 10, 11; data from Crossref, zbMATH and arXiv)
```
\bibitem[CCLZ26]{CCLZ26} F.~Chen, S.~Chewi, J.~Lu, M.~S.~Zhang, \emph{Sharp Gaussian divergence and Bernstein--Markov inequalities}, preprint, 26~September 2026, arXiv:2609.32851.
\bibitem[EI20]{EI20} A.~Eskenazis, P.~Ivanisvili, \emph{Polynomial inequalities on the Hamming cube}, Probab.\ Theory Related Fields \textbf{178} (2020), no.~1--2, 235--287; arXiv:1902.02406 (numbers of the arXiv version).
\bibitem[EM90]{EM90} S.~J.~L.~van Eijndhoven, J.~L.~H.~Meyers, \emph{New orthogonality relations for the Hermite polynomials and related Hilbert spaces}, J.\ Math.\ Anal.\ Appl.\ \textbf{146} (1990), no.~1, 89--98.
\bibitem[HI26a]{HI26a} S.~Heilman, P.~Ivanisvili (curators), \emph{Markov--Bernstein inequalities and heat smoothing below $L^2$}, online note, 18~November 2026, \url{https://paatai.github.io/ai-proofs/markov-bernstein-heat-smoothing-below-L2/markov-bernstein-heat-smoothing-below-L2.pdf}.
\bibitem[Hu16]{Hu16} Y.~Hu, \emph{Analysis on Gaussian spaces}, World Scientific, Hackensack, NJ, 2016.
\bibitem[IN22]{IN22} P.~Ivanisvili, F.~Nazarov, \emph{On Weissler's conjecture on the Hamming cube I}, Int.\ Math.\ Res.\ Not.\ IMRN \textbf{2022}, no.~9, 6991--7020; arXiv:1907.11359.
\bibitem[Iva26]{Iva26} P.~Ivanisvili (curator), \emph{A covariance proof of Gaussian Markov--Bernstein inequalities for $p\ge2$}, online note, 18~September 2026, \url{https://paatai.github.io/sharp-markov-bernstein-gauss.pdf}.
\bibitem[Lie90]{Lie90} E.~H.~Lieb, \emph{Gaussian kernels have only Gaussian maximizers}, Invent.\ Math.\ \textbf{102} (1990), no.~1, 179--208.
\bibitem[LS23]{LS23} D.~Li, Y.~Sire, \emph{Remarks on the Bernstein inequality for higher order operators and related results}, Trans.\ Amer.\ Math.\ Soc.\ \textbf{376} (2023), no.~2, 945--967; arXiv:2109.07952 (numbers of the arXiv version).
```

## Sheet (EX/integration/n213W/S2/problems/N213-.../problem.tex, md5 57c6d3cf787373bb7f8f9017b35cf8a6)
Item (xii), the head and the list "Still open" agree with the paper; formulas, constants and the proof in brief are correct. Points:
- **S1 (minor).** "Li" is listed under "constants that may depend on the dimension"; he states absolute constants (his Theorem 1.1, (1.5), Theorem 1.10, (1.14)), with a proof that has the gap described in the paper.
Line 255. Replace
```
In flat space bounds of this kind were known with constants that may depend on the dimension: Planchon \cite{Pla00}, Danchin \cite[Lemma~A.5]{Dan01}, Li \cite{Li13}.
```
by
```
In flat space bounds of this kind were known with constants that may depend on the dimension: Planchon \cite{Pla00} and, for frequencies in an annulus, Danchin \cite[Lemma~A.5]{Dan01}. Li \cite[(1.5), (1.14)]{Li13} states bounds with absolute constants for frequencies in a dyadic annulus and for functions with mean zero on the torus; his argument interpolates on a proper subspace, which is not justified in general.
```
- **S2 (minor, credit).** As issue 1. Better with a \bibitem for Hu's book.
Line 269. Replace
```
The step (2) is a relative of complex hypercontractivity, see Janson \cite{Jan97}.
```
by
```
The step (2) is a case of complex hypercontractivity: in Gauss space it is contained in \cite[Theorem~2]{Jan97} (Janson; in terms of heat flows Hu, \emph{Analysis on Gaussian spaces}, 2016, Section~7.1).
```
- **S3 (minor).** As issue 6, two places.
Line 249. Replace
```
The constant $\frac2p$ is best possible, already for $m=1$ \cite[Theorem~5]{Cort26}.
```
by
```
The constant $\frac2p$ is best possible for all $d$ together, already for $m=1$ \cite[Theorem~5]{Cort26}; for $d=1$ better constants are known \cite[Theorem~1.2]{HMO}.
```
Line 253. Replace
```
and the constant $\frac2{q'}$ is best possible.
```
by
```
and the constant $\frac2{q'}$ is best possible for all $d$ together.
```
- **S4 (cosmetic).** The short proof in brackets (functions H_d(x/sqrt a) e^{(1-1/a)x^2/2}) is not the one in the paper with md5 1aee0571; it is the one of the planned text for Section 7.1. Keep it only if that text goes in.
- **S5 (cosmetic).** The paragraph "How it was checked" still has the mark CHECKS (S2).

## Planned texts for version 1.0 (paper/planned_v1_section71.tex, planned_v1_remark81.tex)
Read after my own check of Section 7. The new proof of Theorem 1.1(c) is correct (exponent -p kappa u^2/2 with kappa = 1-a/r, exact action of e^{-tN}, Cauchy bound for H_d, d-th roots, derivative at t = 0: lambda <= 2(r-1)/r = 2/p) and shorter than Lemma 7.1. If it goes in, three places must change: the first paragraph of Section 7 ("Both proofs use duality" is then wrong); in Section 7.2 the words "as in the proof for Gauss space" need the omitted argument: "Let $S$ be as above and let $P\in\cP^q$ be radial. By Lemma~\ref{lem:inside} $\|P\|_{L^q(S)}\le o(1)\|P\|_q\le o(1)(\|G_{s'}-P\|_q+\|G_{s'}\|_q)$, so $\|G_{s'}-P\|_q\ge(1-o(1))\|G_{s'}\|_q$."; and (7.2), which is used nowhere else. In the text for Remark 8.1 the variances of sqrt2 cos(theta+i eta) are right; the convergence of the dual norms is announced without proof, which the text says.

## Optional improvements
1. The constants in |Nf|_p >= (2d/p)|f|_p and in the last line of Corollary 1.3 are also best possible for all d together. One line: |N e_b|_q = (1+o(1))(q-1)b^2 |e_b|_q and dist_q(e_b, P_{<d}) >= (1-o(1))|e_b|_q, with b^2 = (1+delta)^4 2d/q. My numbers for the functions of Cortooms (n = 1, p = 4): |Nf|_p/((2d/p)|f|_p) = 1.171, 1.079, 1.037, 1.023 for d = 64, 256, 1024, 2500.
2. The constant in (1.2) seems to be asymptotically best possible, too (same functions: 1.101, 1.044, 1.020, 1.012); this follows from Lemma 6 of [Cort26] and Meyer's inequality.
3. Theorem 1.1 implies Theorem 1.2 with its sharp constant (audit of W2, 3.5); one sentence would explain why 1/(p-1) and 2/p fit together.
4. The notes added in the papers [HSG] and [IA] still give the rate d/(p-1) in Gauss space; change them to 2d/p and cite this paper when it is final.

## Formal points
Title page, pdfauthor, sentence in the acknowledgments: correct. No e-mail address, no other product names. 13 pages, no undefined references, my compilation gives the same text as main.pdf. Data of the bibliography compared with Crossref for nine entries: correct except [Pla00].

## Sources
Opened: arXiv 2612.36345, 2011.01359, 1902.02406, 1907.11359, 1406.7855, 1207.4705, 1003.0784, 1212.0183, 2109.07952, math/0703344, 2609.32851, 2607.19769; Cort26 v2; AIM list; Janson 1997 (author's preprint); Janson-Peetre-Rochberg (scan, Section 9: Theorem 9.3 is what is needed); the two online notes; HSG, IA. **Not opened:** Chen-Shaw (4.3.1, 4.3.2 checked by my own derivation of the formula, not in the book), Hörmander, Berndtsson 2009, Danchin, Planchon (only the zbMATH review: spectrum outside the unit ball, q >= 2), Meyer, Weissler, Lieb, van Eijndhoven-Meyers (only the zbMATH review), Hu's book (only the heading and first lines of Section 7.1).


## Step log
**08:46–09:15 PT, Sections 2, 3 (read line by line, everything recomputed by hand; identities also by computer algebra, cases G and T, n = 1, 2).**
- (2.1), (2.3), (2.4), Lemma 2.2: all identities exact in both cases. VALID.
- (2.2): VALID; the constants after (2.2) depend on n and tau (see issue on "Constants never depend on n").
- Lemma 3.1: A = 1+B, sub-mean value property, Hölder. VALID.
- Lemma 3.2, case G: signs of A d_y - iB d_eta on F and on conj(G), A-B = 1, (3.1) and e^{-2|a|tau}·e^{|a|tau}: correct. Case T: E e^{-r m.eta} = e^{r^2|m|^2 tau/2}: correct, theta = r/2. VALID.
- Lemma 3.3: D_j (both cases), cancellation of the drift term, D_jQ, the lower bound for the real part, coefficient of |K|^2 = -(p-r)(Lambda-1)/4, of eps = (1-p/2)Lambda: correct. For exponent a in place of p/2 the coefficient at Lambda = 1 is (p-2a)/(2(p-1)), so a = p/2 is needed. VALID.
- Section 4.1: F+theta d tau convex, bounded above on (0,inf), hence non-increasing; 2theta/p = 2/p (G), r/p = 1/(p-1) (T). VALID given Theorem 2.1.
**Sources opened so far (own copies):** HI26, Cort26 v2, EI23, HMO17, MN14, CGR10, Li13, BP08, AIM list Sections 0 and 2.
PDF: own compilation gives the same text; 13 pages, no undefined references, pdfauthor correct.
**09:15–09:50 PT, literature and credits (first round).** Searches: arXiv API (about 25 queries on heat smoothing, tail spaces, Hermite tails, Jackson/Bernstein inequalities in Gauss space, frequency localized Bernstein inequalities, complex hypercontractivity), OpenAlex lists of all papers citing EI23, HMO17, CGR10, Li13, Planchon, zbMATH Open, the server of Cort26 and its repository, the public list of notes of the authors of EI23/HI26. **No earlier proof of Theorem 1.1 or Corollary 1.3 for n >= 2, p > 2 found; the newest outside result is Cort26 (17 Dec 2026), rate d/(log d)^2.** MathSciNet not reachable.
- Checked in the sources, correct as quoted: MN14 Lemma 5.4 and Remark 5.5; HMO17 Conj. 1.1, Thm 1.2, Prop. 5.5; CGR10 Thm 1.4 (constant 1 in front); EI23 Thm 1, Cor. 2, Thm 3, Section 1.1; HI26 Thms 1.1, 1.2; Cort26 Thms 1, 5; Li13 (1.5) and its proof (Remark 1.4 there: interpolation); Planchon (zbMATH review: spectrum outside the unit ball, q >= 2); BP08 (weight |u|^{2/m-2}); JPR87 Section 9 (Theorem 9.3); HSG, IA.
- Janson 1997, Theorem 2 (opened): Lemma 3.3 in case G is a special case (take A x_j = e^{-p tau/2} zeta_j; the condition is A+(p-1)B <= Lambda^{p/2}, Bernoulli). The paper says only "is related to".
- Li-Sire (arXiv:2109.07952, Trans. AMS), Remark 4.2, state themselves that the interpolation on the space with a side condition is not justified; not cited in the paper.
**until 09:41 PT, Sections 4, 5, 6 (line by line, own derivation of every step).**
- Section 4.2: Gaussian averaging, density, periodisation (Fourier coefficients (2 pi L)^{-n} f^(m/L), e^{tL^{-2}Delta} f_L = (e^{t Delta}f)_L, norms), mollification: correct. 4.3: derivative at t = 0, Hölder: correct. 4.4: annihilator, (4.1), integral over t: correct; also the version on R^n (annihilator of the closed ball = functions with spectrum outside the open ball, by dilation). VALID.
- Lemma 5.1: second order terms, |(r/2)q - phi'/2|^2 - phi''/4, majorant C rho^2(1+|q|^2) after removal of the first order terms, uses 1 < r < 2. VALID.
- Lemma 5.2: Step 1 (u in the closure of the range of dbar^*, removal of the part orthogonal to ker dbar, density lemma; the functional is continuous in the graph norm; case T: partition of unity on the flat quotient) OK; Step 2 (sign and index order of the curvature term, Levi form >= 0) OK; Step 3 (completion of the square, Cauchy-Schwarz with weights 1, c) OK; Step 4 (commutator, delta_j(eps), bound by |d_jK_0|^2|K_0|^{r-2}w, integrable by (3.2) since eps >= (r/2)eps) OK; Step 5 (a^2/(2ca+9m) >= a/2c-9m/4c^2, C_1 = kappa^2/2c^2+9kappa^2/4c^3; C = nC_1 depends on n, not on R, K_0) OK; Step 6 (diagonal sequence, weak lower semicontinuity, monotone convergence) OK. VALID.
- Lemma 6.1: majorant (6.1) uniform for R >= 2 because |x|+1 <= R; dilations with the Gaussian margin s^2/A < 1/A'; Fejér means in case T (dilations do not exist there, issue 4 of the W2 audit: done); loss of mass excluded by N*_tau(f) > 0. VALID. Section 6.2: Jensen, mean value inequality, convexity criterion, F_R continuous. VALID.
- **Numerics (own programs in n213_AUDIT_paper_1_code/).** Quotient of Theorem 1.1(b), n = 1, p = 2.5, 3, 4, 6, 12, d up to 400: always above 2/p, decreasing to it (p = 4: 0.7618, 0.6566, 0.5728, 0.5312, 0.5152 for d = 2, 8, 32, 128, 400); n = 2, real and complex f, d = 1, 3, 6: 0.75 to 0.95. A first run gave 0.166 < 1/3 for p = 6, d = 32: artefact of a basis with condition number 3e15 (the same function has quotient 1.416 with 70 digits). Lemma 5.2 on the whole space, n = 1, 2, cases G and T, p = 2 to 12: all ratios <= 1 (= 1 for p = 2); one value 1.014 disappears after refinement (0.9915).
**until 09:44 PT, Sections 7, 8, credits (second round).**
- Lemma 7.1: potential g (zero real part of the root on the slit, D = a^2/2q, maximum principle at infinity), tail integral, m attained in [-a,a], |Im sqrt(zeta^2-a^2)|^2 <= a^2+eta^2 (elliptic coordinates), Cauchy on |zeta-x| = D^{-1/2}, m^q <= C D^{1/2} int: all correct; issue 1 of the W2 audit is done. Theorem 1.1(c): constants (qb)^2 = (1+delta)^4 2qd, lambda <= (q-1)(b^2/d)(e^{2t}-1)/2t + log2/(dt), order of limits: correct. VALID.
- Lemma 7.2: Step 1 (Poisson majorant, disc of radius 1, (1-1/x)^{-(n-1)} <= e^4), Step 2 (V harmonic off E, V = |Im z|-nu log|z|+O(1), two half planes, W' = sqrt(nu^2-x^2)/x): correct, constants independent of n. Theorem 1.2(c): (7.4), s'/n -> (1-delta)^4/2q, order of limits n, t, delta: correct. VALID.
- Remark 8.2: the first of the two "failures" can be repaired, see issue 5 below (own computation).
- Credits: Janson 1997 Theorem 2 and Hu, Analysis on Gaussian Spaces (2016), Section 7.1 "Complex Hypercontractivity" (table of contents and first lines seen) contain Lemma 3.3 in case G; Huang-Ivanisvili (arXiv:2607.19769) describe Hu's proof as a heat flow proof, Lieb and Janson as the first complete proofs in Gauss space (gap in Epperson). Hu and Lieb are not cited.
- Independence: I read the two planned text pieces paper/planned_v1_*.tex (they contain an argument of the blind reader) only after my own check of Sections 7 and 8; I did not open the blind reconstruction.
