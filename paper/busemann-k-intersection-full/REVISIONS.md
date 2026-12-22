Curated by Paata Ivanisvili

# REVISIONS: `paper/busemann-k-intersection-full`

## Draft 1 → version of 22 December 2026, 09:31 PT

Input: `AUDIT_paper_1.md` (ACCEPT WITH FIXES: 0 fatal, 1 major, 18 minor), `AUDIT_paper_2.md` (ACCEPT WITH FIXES: 0 fatal, 1 major, 9 minor), both for draft 1, `main.tex` md5 `62d63a03b7229bed42e7a0de28627910`; and the credits F1–F4 that the hostile audit of part 2 asks for (`targets/busemann-k-intersection-52/audit_hostile_A2.md`; its F5 concerns the sheet only). In all, 30 changes.

Compared by program with draft 1: all theorems, corollaries, lemmas and propositions and all numbered formulas are identical, and so are their numbers. Three of the 52 other displayed formulas differ, only by the renaming of V to U (last but one item below). Remark 5.2 was made more exact. No report has a gap in a proof. Three clauses were added to proofs (Lemma 5.1, twice; equality cases of Theorem 5); they were checked line by line at the merge.

**Not applied: no. 6 of audit 1** ("Yaskin's Question 1 has no absolute values in the integrals"). The question has them: arXiv:2208.03882v1, formulas (6), (7) on p. 3 and (11) on p. 5, seen in the PDF; extraction of the text drops the bars. So the paper quotes the question correctly, and no sentence was added.

Where the audits propose different texts for the same point, the more exact one was taken: Theorem 4 for n = 2 follows audit 1 (Carlen states his theorem only for dimensions at least 3; the theorem of Chen, Frank and Weth has all dimensions).

**Changed against the optional patch of audit 1: the sentence on complex L_p-intersection bodies.** Its proof (two lines, Section 9 of that report) is correct. But the ratio printed in Corollary E of arXiv:2304.00794v3, V(I_{C,p}K)/V(K)^{2n+p}, is invariant under dilations only for p = −1; with the definition (6) of that paper the exponent has to be −(2n+p)/p. (The same holds for n+p in its Theorem 1.4. The journal version was not opened.) Therefore the paper states the inequality for bodies of given volume, where the exponent plays no role.

Result: `main.tex` md5 `3833b2b58c979d03fa1cfe116936e742`, 16 pages, 32 references (before: 24). Every old text below occurs exactly once in draft 1. It was tested that draft 1 can be restored from this list.

1. **Abstract, last sentence** (audit 1, no. 14): for k < 1 the operators R_k are fractional integrals.
   - Old: `and a sharp endpoint inequality for fractional derivatives of the Radon transform.`
   - New: `and a sharp endpoint inequality for fractional integrals and derivatives of the Radon transform.`
2. **Section 1.1, Busemann's inequality** (audit 1, no. 5; audit 2, m1): for n = 2 there is equality for every K.
   - Old: `says that $|I_1K|\le|I_1B_K|$, with equality`
   - New: `says that $|I_1K|\le|I_1B_K|$ for $n\ge3$, with equality`
3. **Section 1.2, after Corollary 2** (audit 1, no. 7): the answer to the question of Koldobsky, Paouris and Zymonopoulou is stated.
   - Old: `Neither $K$ nor $I_kK$ is assumed to be convex. By`
   - New: `So the answer to the question of \cite{KPZ11} is yes for $k\le n/2$ and no for $k>n/2$: in the second case every body $K$ that is not an ellipsoid and for which $I_kK$ exists is a counterexample, and there are such bodies \cite[Remark~1.1]{Ivk1}. Neither $K$ nor $I_kK$ is assumed to be convex. By`
4. **Section 1.2, after Theorem 4** (audit 1, no. 1 (major, with the addition for n = 2 in its patch of 09:26 PT); audit 2, M1 (major); hostile audit of part 2, F1): known cases of Theorem 4: near the ellipsoids, k = 1, n = 2.
   - Old: `The exponent $2$ is optimal \cite[Theorem~4(a)]{Ivk2}.`
   - New: `If $d(K)$ is smaller than a constant that depends only on $n$ and $k$, this is \cite[Theorem~4(a)]{Ivk2}; the exponent $2$ is optimal, as shown there. In two cases the theorem follows from known results for all $K$. For $k=1$ and $n\ge3$ a central projection (see Section~\ref{ss:radon}) transforms it into Drouot's quantitative form of the endpoint inequality for the Radon transform \cite[Theorem~2]{Dro15}. For $n=2$ the same projection leads to the sharp Hardy--Littlewood--Sobolev inequality on the line \cite{Lie83}; a quadratic remainder term for it follows from a theorem of Chen, Frank and Weth \cite[Theorem~1]{CFW13} by the duality argument of Carlen \cite[Theorem~1.1]{Car17}, who states the result for dimensions at least $3$.`
5. **Section 1.3, first paragraph after Theorem 5** (audit 1, no. 12): no equality cases in [APPS24].
   - Old: `For $p\ge1$ this is a theorem of Lutwak and Zhang \cite[Theorem~B]{LZ97}. For $0\le p<1$, and for $-1<p<0$ if $n/|p|$ is an integer, the inequality is due to`
   - New: `For $p\ge1$ this is a theorem of Lutwak and Zhang \cite[Theorem~B]{LZ97}. For $0\le p<1$, and for $-1<p<0$ if $n/|p|$ is an integer, the inequality (without the equality cases) is due to`
6. **Section 1.3, the same paragraph and the next one** (audit 1 (patch of 09:26 PT); hostile audit of part 2, F2; audit 2, m4; audit 1, Section 9 (optional, in a shorter form)): relation to Corollary 3 (noted by Yaskin); n = 2; the remark of Adamczak et al. on non-integer n/|p|; the complex analogue.
   - Old: `\cite[Theorems~2.2 and~2.3]{APPS24}; for $-1<p<0$ and symmetric bodies it was also known if $n$ is a power of $2$ (Section~\ref{ss:known}). Langharst, Manui and Zvavitch \cite[Section~1.4]{LMZ26} ask whether their affine inequality for the polar mean zonoids of convex bodies holds for all $p>-1$, and they note that this would follow from the inequality of Theorem~\ref{thm:centroid} for the same~$p$. So this question has a positive answer.`
   - New: `\cite[Theorems~2.2 and~2.3]{APPS24}. For $-1<p<0$ and symmetric bodies the theorem is Corollary~\ref{cor:yaskin}(a) with $k=-p$, because $\widehat{F_K}(\theta)$ is then a positive multiple of $\int_K|x\cdot\theta|^{-k}\,dx$, as noted in \cite[Section~1]{Yas24}; here the inequality was also known if $n$ is a power of $2$ (Section~\ref{ss:known}). For $n=2$ and symmetric bodies the substitution $\theta\mapsto2\theta$ leads to the sharp Hardy--Littlewood--Sobolev inequality on the circle: for $p<0$ this is Lieb's theorem \cite{Lie83}, for $p>0$ the reversed inequality of Dou and Zhu \cite[Theorem~1.2]{DZ15}, both with the equality cases, and for $p=0$ the logarithmic form \cite{CL92,Bec93}. ⏎⏎ The remaining exponents were asked for in two papers. About the condition that $n/|p|$ is an integer the authors of \cite{APPS24} write on p.~9 of the published version: ``we make no claim that it is a necessary condition and hope our work attracts interest in resolving the non-integer values.'' By Theorem~\ref{thm:centroid} this condition is not necessary. With \cite[Theorem~D]{EH23} it can also be dropped in an inequality of Ellmeyer and Hofst\"atter \cite[Corollary~E]{EH23}: among the star bodies $K\subset\mathbb C^n$ of given volume, the volume of the complex $L_p$-intersection body $I_{C,p}K$ is largest for centred Hermitian ellipsoids, for every origin-symmetric convex body $C\subset\mathbb C$ with interior points. Langharst, Manui and Zvavitch \cite[Section~1.4]{LMZ26} ask whether their affine inequality for the polar mean zonoids of convex bodies holds for all $p>-1$, and they note that this would follow from the inequality of Theorem~\ref{thm:centroid} for the same~$p$. So the answer is yes.`
7. **Section 1.3, after (1.5)** (audit 1 (patch of 09:26 PT); hostile audit of part 2, F2): references for the bodies with p < 1.
   - Old: `For $p\ge1$ this is a dilate of the polar $L_p$ centroid body of $K$.`
   - New: `For $p\ge1$ this is a dilate of the polar $L_p$ centroid body of $K$; for $-1<p<1$ see \cite{YY06} and \cite[Section~1]{APPS24}.`
8. **Section 1.3, after Corollary 7** (audit 1 (patch of 09:26 PT); hostile audit of part 2, F4): known case of the best constant.
   - Old: `and the best constant and the extremizers were found by Christ \cite{Chr14}.`
   - New: `and the best constant and the extremizers were found by Christ \cite{Chr14}. For $0<k<1$ and integers $\frac{d+1}k$ the best constant (without the extremizers) follows from \cite[Theorem~2.3]{APPS24} by the central projection of Section~\ref{ss:radon}, because the kernel of $R_k$ is then positive.`
9. **Section 1.4, properties of J** (audit 1, no. 4; audit 2, m7 (R1 of the hostile audit of part 1)): J has no derivative at G; what is used is a supporting functional.
   - Old: `with two properties: its derivative at $G$ is this linear functional, and its integral over all rays can be compared with the value for the ball.`
   - New: `with two properties: this linear functional is a supporting functional of $J$ at $G$, and the integral of $J$ over all rays can be compared with the value for the ball.`
10. **Section 1.5, integers n/k** (audit 1, no. 8; audit 2, m3): for even n/k no sign condition is needed.
   - Old: `integers $n/k\ge3$ if $\widehat{F_K}\ge0$ \cite{Ivk1}, where`
   - New: `integers $n/k\ge3$ if $n/k$ is even or $\widehat{F_K}\ge0$ (\cite[Theorem~3.1]{Ivk1}, see \cite[Section~1.3]{Ivk2}), where`
11. **Section 1.5, novelty** (audit 1 (patch of 09:26 PT)): clearer wording.
   - Old: `As far as we know, the best constant in Theorem~\ref{thm:main} and its equality cases are new, and so are the results of Sections~\ref{ss:results} and~\ref{ss:neighbours} beyond the cases that are quoted there and here.`
   - New: `As far as we know, the best constant in Theorem~\ref{thm:main}, its equality cases and the results of Sections~\ref{ss:results} and~\ref{ss:neighbours} are new, except for the cases that are quoted there and here.`
12. **Section 1.5, last paragraph, second sentence** (audit 2, m8): state of the companion papers.
   - Old: `it contains Theorem~1 of \cite{Ivk2}. The following results`
   - New: `it contains Theorem~1 of \cite{Ivk2}. (Both papers were written before the present one; there the inequality of Corollary~\ref{cor:kpz} is still called open for the integers $k<n/2$ that do not divide $n$.) The following results`
13. **Section 1.5, last paragraph, several bodies** (audit 1, no. 9): for k_i = n/2 Parseval's formula is needed.
   - Old: `it follows from Theorem~\ref{thm:main} and H\"older's inequality if all $k_i\le n/2$, but not if one of them is larger.`
   - New: `if all $k_i\le n/2$, it follows from Theorem~\ref{thm:main}, H\"older's inequality and, for $k_i=n/2$, Parseval's formula, but it does not follow if one of the $k_i$ is larger.`
14. **Section 1.5, last paragraph, iterates** (audit 1, no. 9): hypothesis of Theorem 6(b) of [Ivk2].
   - Old: `and if $K$ is close to an ellipsoid, then $d(I_k^jK)\to0$.`
   - New: `and if $K$ is close to an ellipsoid and all iterates exist, then $d(I_k^jK)\to0$.`
15. **Section 1.6, (2)** (audit 1, no. 15): k is an integer.
   - Old: `(2) Let $1<k<n/2$ and suppose`
   - New: `(2) Let $1<k<n/2$ be an integer and suppose`
16. **Section 1.6, (3)** (hostile audit of part 2 (optional)): no uniformity in k.
   - Old: `(3) The constant in Theorem~\ref{thm:stab} is not explicit.`
   - New: `(3) The constant in Theorem~\ref{thm:stab} is not explicit. It cannot be uniform in $k$, because for $k=n/2$ there is equality for every $K$.`
17. **Section 5, proof of Lemma 5.1, (a)** (audit 1, no. 2; audit 2, m5 (R2 of the hostile audit of part 1)): identity of distributions on R^n.
   - Old: `We show that $\widehat\Phi$ is continuous on $\R^n\setminus\{0\}$ and that for every`
   - New: `We show that the distribution $\widehat\Phi$ is a locally integrable function, continuous on $\R^n\setminus\{0\}$, and that for every`
18. **Section 5, proof of Lemma 5.1, (c)** (audit 1, no. 2; audit 2, m5 (R2)): the same.
   - Old: `By (b), $\widehat{(F_K)_\eta}=\frac{n-k}k(\|\cdot\|_L^{-k})_\eta$. If`
   - New: `By (b), $\widehat{(F_K)_\eta}=\frac{n-k}k(\|\cdot\|_L^{-k})_\eta$ on $\sph$. Both sides are homogeneous of degree $-k>-n$ and locally integrable, the left side by (a); so they are equal as distributions on $\R^n$. If`
19. **Section 5, Remark 5.2** (audit 1, no. 3; audit 2, m6 (R3 of the hostile audit of part 1)): extension from smooth functions.
   - Old: `says that $\mathcal S_k$ is a contraction from $L^{n/(n-k)}$ to $L^{n/k}$, with respect to the normalized measure on $\sph$; compare \cite[Section~4, formula~(6)]{ANRY23}.`
   - New: `says that $\mathcal S_k$ extends to a contraction from the space of even functions in $L^{n/(n-k)}$ to $L^{n/k}$, with respect to the normalized measure on $\sph$; compare \cite[Section~4, formula~(6)]{ANRY23}. By approximation, the relation between the mean values holds for all even $f\in L^{n/(n-k)}(\sph)$ and almost every $H$.`
20. **Section 7, equality cases** (audit 1, no. 13): hypotheses of Step 3 of Lemma 4.2.
   - Old: `If equality holds, then $g(r\theta)=e^{-\pi r^2/\lambda(\theta)^2}$ for almost every $\theta$ and all $r>0$. Since $f$ has a Gaussian bound and $g(0)=1$,`
   - New: `If equality holds, then $g(r\theta)=e^{-\pi r^2/\lambda(\theta)^2}$ for almost every $\theta$ and all $r>0$, and hence for all $\theta$, because $g$ and $\lambda$ are continuous; moreover $\int_{\R^n}|g|\,d\xi=\frac1{|\sph|}\int_{\sph}\lambda^n\,d\theta=1$. Since $f$ has a Gaussian bound and $g(0)=1$,`
21. **Section 8.1, before (8.1)** (audit 1, no. 11; audit 2, m2; hostile audit of part 2, F3): (8.1) is known for all sets of finite measure.
   - Old: `For convex bodies the following inequality is due to Haddad and Ludwig, see \cite{HL25} and \cite[Section~1.4]{LMZ26}. We include the proof, because we need it for all measurable sets:`
   - New: `The following inequality is contained in a lemma of Haddad and Ludwig \cite[Lemma~10]{HL25}; for convex bodies they also determined the equality cases, see \cite[Section~1.4]{LMZ26}. We include the proof, because we need the equality cases for all measurable sets:`
22. **Section 8.2, heading** ((label)): label for the references in Section 1.
   - Old: `\subsection{Proof of Corollary~\ref{cor:radon}}`
   - New: `\subsection{Proof of Corollary~\ref{cor:radon}}\label{ss:radon}`
23. **References, [HL25]** (audit 1, no. 11; audit 2, m2): numbering.
   - Old: `arXiv:2212.12194 (theorem number of the arXiv version)`
   - New: `arXiv:2212.12194 (theorem and lemma numbers of the arXiv version)`
24. **References, [LMZ26]** (audit 1, no. 10): accepted (list of publications on the home page of an author, opened at the merge).
   - Old: `unrefereed preprint, arXiv:2601.20117 (2026; version~3).`
   - New: `to appear in Math. Ann.; arXiv:2601.20117 (theorem and section numbers of version~3, 2026).`
25. **References, new [Bec93]** (hostile audit of part 2, F2): new entry.
   - Old: `\bibitem[Bur96]{Bur96}`
   - New: `\bibitem[Bec93]{Bec93} W.~Beckner, \emph{Sharp Sobolev inequalities on the sphere and the Moser--Trudinger inequality}, Ann. of Math. (2) \textbf{138} (1993), no.~1, 213--242, \href{https://doi.org/10.2307/2946638}{doi:10.2307/2946638}. ⏎⏎ \bibitem[Bur96]{Bur96}`
26. **References, new [Car17], [CL92], [CFW13]** (hostile audit of part 2, F1, F2; audit 1 (patch of 09:26 PT)): new entries.
   - Old: `\bibitem[Chr14]{Chr14}`
   - New: `\bibitem[Car17]{Car17} E.~A.~Carlen, \emph{Duality and stability for functional inequalities}, Ann. Fac. Sci. Toulouse Math. (6) \textbf{26} (2017), no.~2, 319--350, \href{https://doi.org/10.5802/afst.1535}{doi:10.5802/afst.1535}; arXiv:1609.00936 (theorem number of the arXiv version). ⏎⏎ \bibitem[CL92]{CL92} E.~A.~Carlen and M.~Loss, \emph{Competing symmetries, the logarithmic HLS inequality and Onofri's inequality on $S^n$}, Geom. Funct. Anal. \textbf{2} (1992), no.~1, 90--104, \href{https://doi.org/10.1007/BF01895706}{doi:10.1007/BF01895706}. ⏎⏎ \bibitem[CFW13]{CFW13} S.~Chen, R.~L.~Frank and T.~Weth, \emph{Remainder terms in the fractional Sobolev inequality}, Indiana Univ. Math. J. \textbf{62} (2013), no.~4, 1381--1397, \href{https://doi.org/10.1512/iumj.2013.62.5065}{doi:10.1512/iumj.2013.62.5065}; arXiv:1205.5666 (theorem number of the arXiv version). ⏎⏎ \bibitem[Chr14]{Chr14}`
27. **References, new [Dro15], [DZ15], [EH23]** (audits 1 and 2; hostile audit of part 2, F2; audit 1, Section 9): new entries.
   - Old: `\bibitem[Gar06]{Gar06}`
   - New: `\bibitem[Dro15]{Dro15} A.~Drouot, \emph{Quantitative form of certain $k$-plane transform inequalities}, J. Funct. Anal. \textbf{268} (2015), no.~5, 1241--1276, \href{https://doi.org/10.1016/j.jfa.2014.11.014}{doi:10.1016/j.jfa.2014.11.014}; arXiv:1205.3251 (theorem number of the arXiv version). ⏎⏎ \bibitem[DZ15]{DZ15} J.~Dou and M.~Zhu, \emph{Reversed Hardy--Littlewood--Sobolev inequality}, Int. Math. Res. Not. IMRN \textbf{2015}, no.~19, 9696--9726, \href{https://doi.org/10.1093/imrn/rnu241}{doi:10.1093/imrn/rnu241}; arXiv:1309.1974 (theorem number of the arXiv version). ⏎⏎ \bibitem[EH23]{EH23} S.~Ellmeyer and G.~C.~Hofst\"atter, \emph{Complex $L_p$-intersection bodies}, Adv. Math. \textbf{431} (2023), 109247, \href{https://doi.org/10.1016/j.aim.2023.109247}{doi:10.1016/j.aim.2023.109247}; arXiv:2304.00794 (theorem numbers of the arXiv version). ⏎⏎ \bibitem[Gar06]{Gar06}`
28. **References, new [YY06]** (audit 1 (patch of 09:26 PT); hostile audit of part 2, F2): new entry.
   - Old: `\end{thebibliography}`
   - New: `\bibitem[YY06]{YY06} V.~Yaskin and M.~Yaskina, \emph{Centroid bodies and comparison of volumes}, Indiana Univ. Math. J. \textbf{55} (2006), no.~3, 1175--1194, \href{https://doi.org/10.1512/iumj.2006.55.2761}{doi:10.1512/iumj.2006.55.2761}. ⏎⏎ \end{thebibliography}`
29. **Section 6** (audit 1, no. 16; audit 2, m9): the sets V_i, V of the draft are now called U_i, U, because V_k(K) is the functional of Theorem 4. Nothing else changes in these formulas.
30. **First line** (audit 1, no. 17): comment `% Curated by Paata Ivanisvili`.

(⏎⏎ stands for an empty line in the source.)
