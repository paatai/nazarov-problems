Curated by Paata Ivanisvili

# REVISIONS — paper/busemann-k-intersection-local

## From draft 1 to the final version (22 December 2026, 06:38 PT)

Draft 1: `main.tex` md5 a7473b997ab2f9a40f497d79e80703d6. Final: `main.tex` md5 f13bda29499191f064e7698a262c300b. Reason: paper audits 1 and 2, both ACCEPT WITH FIXES. No theorem, lemma or proof was found wrong. No statement of a theorem changed, except that a superfluous hypothesis (β < n) was removed in Theorem 1, the equality case in Theorem 4(a) is stated for V_k(K) = V_k(B_K), and in Theorem 7.3 the hypotheses and the dependence of δ₀ on n and k are written out.

### Points of the audits

| Point | Where | What was done |
|---|---|---|
| Audit 1, M1 = audit 2, minor 4 | abstract | "k sufficiently close to n/m for an even integer m ≥ 4" in place of "n/k close to an even integer" |
| Audit 1, M2 | abstract; after Theorem 4; Section 1.4 (two places); bibliography | Theorem 4 is known for k = 1: A. Drouot, J. Funct. Anal. 268 (2015), Theorem 2 (checked in arXiv:1205.3251v3 while merging: for the hyperplane Radon transform, all f in L^p). Theorem 4 is called new only for n ≥ 3 and k ≠ 1 |
| Audit 1, M3; audit 2, minor 10, 11 | after Theorems 5 and 6; bibliography | plan of the proof of Theorem 5: Christ, arXiv:1506.00153, Theorem 2.6; class reduction of Schneider and Lutwak for Theorem 6(a) (Lutwak–Zhang, Proposition 2.7, and Ortega-Moreno–Schuster, Proposition 1.1, both checked while merging); the introduction says that Theorem 5 uses an unrefereed preprint of Christ (arXiv:1506.00157) |
| Audit 2, major 1 | after Theorem 5; Section 1.4 | the claim "first real k with n/k not an integer" is restricted: for n a power of 2 and 0 < k < 1 the inequality was known (companion paper, Remark 7.3) |
| Audit 1, m1, m6; audit 2, minor 1, 2 | Section 1.1 | range 0 < k < n/2; the question for real k is Yaskin's Question 1; the negative answer for k > n/2 follows from his theorem |
| Audit 1, m2; audit 2, minor 3 | abstract | wording of three sentences |
| Audit 1, m3; audit 2, minor 7 | before Theorem 4 | example: ball and long thin ellipsoid |
| Audit 1, m4; audit 2, minor 8 | Theorem 4(a) | equality case |
| Audit 1, m5; audit 2, minor 9 | Section 1.3 | integers n/k ≥ 3, even and odd; credit for k < 1 |
| Audit 1, m7; audit 2, minor 11 | after Theorem 6 | statement about T^j(f_K), since iterates need not exist as bodies |
| Audit 1, m8; audit 2, minor 12 | Section 1.4 | reference Bianchi–Egnell; "a multiple of 1+φ"; sentence on Theorem 3 |
| Audit 1, m9 | proof of Theorem 1 | signs near εx₊ and εx₋ |
| Audit 1, m10 | proof of Theorem 6.1 | reason for the uniformity in k |
| Audit 1, m11 | proof of Lemma 7.1 | modulus; closed neighbourhood |
| Audit 1, m12; audit 2, minor 15 | proof of Lemma 7.2 | reference for the Brascamp–Lieb–Luttinger inequality |
| Audit 1, m13; audit 2, minor 16, 17 | Theorem 7.3 and its proof | hypotheses; the letter Ψ; "if ‖h‖_p is small"; Step 5 without the regularity argument |
| Audit 1, m14 | Remark 7.4 | reference Spektor, Theorem 1.2 (checked while merging) |
| Audit 1, m15 | Remark 7.5 | first sentence |
| Audit 1, m16; audit 2, minor 18 | bibliography; source | alphabetical order; the switch for Section 7 is removed |
| Audit 2, minor 5, 6, 13, 14; audit 1, m17 | Theorem 1; Section 1.2; Section 1.4; proof of Lemma 2.1 | β < n superfluous; n ≥ 4; "would imply (1.4)"; exceptions for Theorems 1 and 3; wording |

### All replacements (⏎ = line break)

1. Source, line 8: switch for Section 7 removed (audit 2, minor 18)
   - Old: `% Section 7 (Theorems 5 and 6) can be removed as a whole: replace \partthreetrue by \partthreefalse.⏎\newif\ifpartthree⏎\partthreetrue⏎⏎`
   - New: `(deleted)`
2. Abstract, first sentences (audit 1, m2)
   - Old: `whose section by every $k$-dimensional subspace $H$ has the $k$-dimensional volume of the section of $K$ by $H^\perp$. Koldobsky, Paouris and Zymonopoulou asked whether $|I_kK|\le|I_kB_K|$ for $k<n/2$, where $B_K$ is the centred ball of the same volume as $K$. This is known if $k$ divides $n$; the first open case is $(n,k)=(5,2)$.`
   - New: `whose section by every $k$-dimensional subspace $H$ has the same volume as the section of $K$ by $H^\perp$. Koldobsky, Paouris and Zymonopoulou asked whether $|I_kK|\le|I_kB_K|$, where $B_K$ is the centred ball of the same volume as $K$. This is conjectured for $k<n/2$, and it is known if $k$ divides $n$; the first open case is $(n,k)=(5,2)$.`
3. Abstract, Theorem 3 (audit 1, m2; audit 2, minor 3)
   - Old: `and the intersection body of $I_kK$ has volume at most that of $I_kB_K$; both are necessary conditions for the conjecture.`
   - New: `and the volume of the intersection body of $I_kK$ is at most that of the intersection body of $I_kB_K$; both inequalities would follow from the conjecture.`
4. Abstract, Theorem 4 (audit 1, M2; audit 2, minor 4)
   - Old: `whose symmetric difference with some ellipsoid has small volume, with a quadratic deficit; here $K$ need not be close to an ellipsoid in the Banach--Mazur distance.`
   - New: `whose symmetric difference with some ellipsoid has small volume relative to $|K|$, with a quadratic deficit; here $K$ need not be close to an ellipsoid in the Banach--Mazur distance. (For $k=1$ this is known, for all star bodies, by a theorem of Drouot on the Radon transform.)`
5. Abstract, Theorems 5 and 6 (audit 1, M1, m2; audit 2, minor 4)
   - Old: `\ifpartthree{} Finally, with a real parameter $k$ in place of the integer, the inequality holds for all star bodies if $n/k$ is close to an even integer, and we show that the ellipsoids attract nearby bodies under the iteration $K\mapsto I_kK$.\fi`
   - New: ` Finally, with a real parameter $k$ in place of the integer, the inequality holds for all star bodies if $k$ is sufficiently close to $n/m$ for an even integer $m\ge4$, and the ellipsoids attract nearby bodies under the iteration $K\mapsto I_kK$, if all iterates exist.`
6. Section 1.1, the case k>n/2 (audit 2, minor 2)
   - Old: `For $n/2<k<n$ the answer is negative \cite[Section~1.1]{Ivk};`
   - New: `For $n/2<k<n$ the answer is negative, by the theorem of Yaskin that is quoted below, see \cite[Section~1.1]{Ivk};`
7. Section 1.1, range of k (audit 1, m1; audit 2, minor 1)
   - Old: `For a real number $0<k<n$ the Fourier transform of $\|x\|_K^{-n+k}$ is a function on $\R^n\setminus\{0\}$, homogeneous of degree $-k$ (see Section~\ref{s:prelim}), and we put`
   - New: `For a real number $0<k<n/2$ the Fourier transform of $\|x\|_K^{-n+k}$ is a function on $\R^n\setminus\{0\}$, homogeneous of degree $-k$ (Lemma~\ref{lem:Lp}), and we put`
8. Section 1.1, credit for real k (audit 1, m1, m6; audit 2, minor 2)
   - Old: `We state most results for $V_k(K)$, which is defined for every $K$ and every real $k$. No sign of the Fourier transform is assumed.`
   - New: `Yaskin \cite[Question~1]{Yas24} asked whether $V_k(K)\le V_k(B_K)$ for all star bodies $K$ and all real $0<k<n/2$. We state most results for $V_k(K)$, which is defined for every $K$ and all these $k$. No sign of the Fourier transform is assumed.`
9. Theorem 1, superfluous hypothesis (audit 2, minor 5)
   - Old: `Let $0<\beta<2$, $\beta<n$ and $k=(n-\beta)/2$. For every`
   - New: `Let $0<\beta<2$ and $k=(n-\beta)/2$. For every`
10. After Corollary 1 (audit 2, minor 6)
   - Old: `the inequality $V_k(K)\le V_k(B_K)$ would imply Theorem~\ref{thm:1}.`
   - New: `the inequality $V_k(K)\le V_k(B_K)$ would imply \eqref{eq:thm1}.`
11. Before Corollary 2 (audit 2, minor 5)
   - Old: `If $n$ is even and $k=\frac n2-1$, then $n-2k=2$`
   - New: `If $n\ge4$ is even and $k=\frac n2-1$, then $n-2k=2$`
12. Example for d(K) (audit 1, m3; audit 2, minor 7)
   - Old: `For example, if $K$ is the union of a ball and a cone of small angle around a line, then $d(K)$ is small, but $\rho_K$ is large on a small part of $\sph$.`
   - New: `For example, if $K$ is the union of a centred ball and a long thin centred ellipsoid of small volume, then $d(K)$ is small, but $\rho_K$ is large on a small part of $\sph$.`
13. Theorem 4(a), equality (audit 1, m4; audit 2, minor 8)
   - Old: `with equality if and only if $K$ is a centred ellipsoid. In particular, \eqref{eq:conj} holds if $I_kK$ exists. The exponent $2$ is optimal.`
   - New: `and $V_k(K)=V_k(B_K)$ if and only if $K$ is a centred ellipsoid. In particular, \eqref{eq:conj} holds if $I_kK$ exists. The exponent $2$ is optimal.`
14. After Theorem 4, credit for k=1 (audit 1, M2)
   - Old: `of order $|\rho_K^{n-k}/\rho_E^{n-k}-1|^{n/(n-k)}$ where it is not.`
   - New: `of order $|\rho_K^{n-k}/\rho_E^{n-k}-1|^{n/(n-k)}$ where it is not. For $k=1$ the inequality in (a) is known for all star bodies $K$, without the condition $d(K)\le\delta$: a central projection transforms it into an inequality for the Radon transform on $\R^{n-1}$ (see Remark~\ref{rem:radon}), and for this inequality a quadratic remainder is due to Drouot \cite[Theorem~2]{Dro15}.`
15. Section 1.3, heading of the switch
   - Old: `\ifpartthree⏎\subsection{Real`
   - New: `\subsection{Real`
16. Section 1.3, integers n/k (audit 1, m5; audit 2, minor 9)
   - Old: `If $n/k$ is an integer, then $V_k(K)\le V_k(B_K)$ holds for all star bodies $K$, also for real $k$, if the Fourier transform in \eqref{eq:Vk} is nonnegative or if $n/k$ is even; this follows from \cite[Theorem~3.1]{Ivk}. The following theorem gives open intervals of real $k$.`
   - New: `Let $k$ be real and let $n/k\ge3$ be an integer. If $n/k$ is even, then $V_k(K)\le V_k(B_K)$ holds for all star bodies $K$, and if $n/k$ is odd, it holds for all $K$ for which the Fourier transform in \eqref{eq:Vk} is nonnegative; this follows from \cite[Theorem~3.1]{Ivk}. For $0<k<1$ this Fourier transform is always positive, and in this case the result is due to Adamczak, Paouris, Pivovarov and Simanjuntak \cite[Theorem~2.3]{APPS24}. The following theorem gives open intervals of real $k$.`
17. After Theorem 5 (audit 1, M3; audit 2, major 1 and minor 10)
   - Old: `For $n\ge3$ these seem to be the first real $k$ with $n/k\notin\mathbb Z$ for which the inequality is known for all star bodies. For $n=2$ it holds for all $0<k<1$ by Lieb's inequality on the circle \cite{Lie83}. Since $\eps$ is not explicit, Theorem~\ref{thm:5} does not reach a pair of integers $(n,k)$ with $k\nmid n$.`
   - New: `If $n$ is a power of $2$, the inequality is known for all $0<k<1$: for $n=2$ by Lieb's inequality on the circle \cite{Lie83}, and for the other powers by \cite[Remark~7.3]{Ivk}. In all other cases the numbers $k$ in Theorem~\ref{thm:5} with $n/k\notin\mathbb Z$ seem to be the first ones for which it is known for all star bodies. Since $\eps$ is not explicit, Theorem~\ref{thm:5} does not reach a pair of integers $(n,k)$ with $k\nmid n$. The plan of the proof is that of a theorem of Christ \cite[Theorem~2.6]{Chr15b}: for exponents $q$ close to an even integer $m\ge4$, only ellipsoids maximize $\|\widehat{\one_A}\|_{L^q(\R^n)}$ among the sets $A$ of given volume. The proof also uses his theorem on near equality in the Riesz--Sobolev inequality \cite[Theorem~1.1]{Chr15a}, which is available only as an unrefereed preprint.`
18. After Theorem 6, credit (audit 1, M3; audit 2, minor 11)
   - Old: `For $k=1$ all iterates exist. In this case Fish,`
   - New: `Part (a) is an instance of the class reduction of Schneider and Lutwak; see \cite[Proposition~2.7]{LZ97} for polar centroid bodies, with the same proof, and \cite[Proposition~1.1]{OS21} for projection bodies. For $k=1$ all iterates exist. In this case Fish,`
19. After Theorem 6, last sentence (audit 1, m7; audit 2, minor 11)
   - Old: `If all bodies were attracted by the ellipsoids, the conjecture would follow from Theorem~\ref{thm:6}(a).⏎\fi⏎`
   - New: `In the notation of Section~\ref{s:part3}, if $\dist(T^j(f_K))\to0$ as $j\to\infty$ held for all star bodies $K$, then the conjecture would follow from Theorem~\ref{thm:iter}(a).⏎`
20. Section 1.4, Theorem 3 (audit 1, m8; audit 2, minor 12)
   - Old: `with itself, and the choice of $\{\|\cdot\|_K^{-n+k}*\|\cdot\|_K^{-n+k}>1\}$ as the second set.`
   - New: `with itself, tested against the indicator function of $\{\|\cdot\|_K^{-n+k}*\|\cdot\|_K^{-n+k}>1\}$.`
21. Section 1.4, scheme of the proof (audit 1, M2, m8; audit 2, minor 12)
   - Old: `follows the scheme of Bianchi and Egnell for the stability of sharp inequalities, as it was used by Christ \cite{Chr14} for the Hausdorff--Young inequality.`
   - New: `follows the scheme of Bianchi and Egnell \cite{BE91} for the stability of sharp inequalities, as it was used by Christ \cite{Chr14} for the Hausdorff--Young inequality and by Drouot \cite{Dro15} for the Radon transform.`
22. Section 1.4, normal form (audit 1, m8)
   - Old: `the function $\rho_K^{n-k}$ is $1+\ph$ with $\ph$ orthogonal`
   - New: `the function $\rho_K^{n-k}$ is a multiple of $1+\ph$ with $\ph$ orthogonal`
23. Section 1.4, what is new (audit 1, M2; audit 2, major 1 and minor 13)
   - Old: `As far as we know, Theorems~\ref{thm:1}, \ref{thm:3} and \ref{thm:4}\ifpartthree{} and Theorems~\ref{thm:5} and~\ref{thm:6}(b) (for $k\ge2$, or in the volume metric)\fi{} are new.`
   - New: `As far as we know, the following is new: Theorem~\ref{thm:1}, except for $n=2$ and for $n=3$, $k\in\{1,\frac34,\frac35\}$, where it follows from known cases of $V_k(K)\le V_k(B_K)$; Theorem~\ref{thm:3} for $k\ge2$; Theorem~\ref{thm:4} for $n\ge3$ and $k\ne1$; Theorem~\ref{thm:5} for $n\ge3$, except for $k<1$ if $n$ is a power of $2$; and Theorem~\ref{thm:6}(b), for $k=1$ only in the volume metric.`
24. Proof of Lemma 2.1 (audit 2, minor 14; audit 1, m17)
   - Old: `since the kernel $|x-y|^{-\mu}$ on $\sph$ with $\mu=2(k-s)$ is mapped to the exponent $\frac{2N}{2N-\mu}=p$ and has the eigenvalues $\gamma_l$ times the eigenvalue on $\cH_0$.`
   - New: `since the kernel $|x-y|^{-\mu}$ on $\sph$ with $\mu=2(k-s)$ corresponds to the exponent $\frac{2N}{2N-\mu}=p$, and its eigenvalue on $\cH_l$ is $\gamma_l$ times its eigenvalue on $\cH_0$.`
25. Section 4, first line (audit 2, minor 5)
   - Old: `Let $0<\beta<2$, $\beta<n$ and $k=(n-\beta)/2$, so that`
   - New: `Let $0<\beta<2$ and $k=(n-\beta)/2$, so that`
26. Proof of Theorem 1, sign argument (audit 1, m9)
   - Old: `is in the interior of $\Gamma$, and $u$ takes both signs on sets of positive measure near $\eps x_+$ and $\eps x_-$.`
   - New: `is in the interior of $\Gamma$, $u>0$ on a set of positive measure near $\eps x_+$, and $u<0$ on a set of positive measure near $\eps x_-$.`
27. Proof of Theorem 6.1, uniformity in k (audit 1, m10)
   - Old: `The constants in Lemmas~\ref{lem:Lp}, \ref{lem:normal} and~\ref{lem:local} depend continuously on $k$, in particular through $p$, $q$, $\lambda_k$, $m_1$ and $m_2$; so for $k$ in a compact subset of $(0,n/2)$ the constants can be chosen independently of $k$.`
   - New: `Let $k$ vary in a compact subset of $(0,n/2)$. Then $p$ and $q$ stay in compact subsets of $(1,2)$ and $(2,\infty)$, $\vartheta$ stays away from $1$, and the kernels in \eqref{eq:kernel} are smooth functions of $(k,X,\omega)$. So the constants in Lemmas~\ref{lem:Lp}, \ref{lem:normal} and~\ref{lem:local} can be chosen independently of $k$.`
28. Section 7, heading of the switch
   - Old: `\ifpartthree⏎\section{Real`
   - New: `\section{Real`
29. Proof of Lemma 7.1, modulus (audit 1, m11)
   - Old: `This function has the same modulus as for $y=0$.`
   - New: `The function $|\cdot|^{-n+z}g(\cdot/|\cdot|)$ has the same modulus as for $y=0$.`
30. Proof of Lemma 7.1, neighbourhood (audit 1, m11)
   - Old: `Let $r>0$ be such that the $r$-neighbourhood of $J$ lies in $(0,n/2)$.`
   - New: `Let $r>0$ be such that the closed $r$-neighbourhood of $J$ lies in $(0,n/2)$.`
31. Proof of Lemma 7.2, reference (audit 1, m12; audit 2, minor 15)
   - Old: `By the Brascamp--Lieb--Luttinger inequality $Q_K\le Q_{B_K}$.`
   - New: `By the Brascamp--Lieb--Luttinger inequality \cite[Theorem~3.8]{LL01}, $Q_K\le Q_{B_K}$.`
32. Proof of Lemma 7.2, label
   - Old: `\cite[Theorem~1.1]{Chr15} gives ellipsoids`
   - New: `\cite[Theorem~1.1]{Chr15a} gives ellipsoids`
33. Theorem 7.3, hypotheses (audit 2, minor 16)
   - Old: `\begin{theorem}\label{thm:iter}⏎\begin{enumerate}`
   - New: `\begin{theorem}\label{thm:iter}⏎Let $0<k<n/2$ and $f\in L^p(\sph)$, $f\ne0$.⏎\begin{enumerate}`
34. Theorem 7.3(b), dependence of the constant (audit 2, minor 16)
   - Old: `\item[(b)] There is $\delta_0>0$ such that $\dist(f)\le\delta_0$ implies`
   - New: `\item[(b)] There is $\delta_0>0$, depending only on $n$ and $k$, such that $\dist(f)\le\delta_0$ implies`
35. Proof of Theorem 7.3, Step 1 (audit 1, m13; audit 2, minor 17)
   - Old: `For real $u$ we have $|T(1+u)-1|\le C(|u|+|u|^{q-1})$, where $T(1+u):=|1+u|^{q-2}(1+u)$, and $T(1+u)=1+(q-1)u+\varrho(u)$ with`
   - New: `Let $\Psi(t)=|t|^{q-2}t$, so that $T(1+h)=\Psi(1+\Lambda h)$. For real $u$ we have $|\Psi(1+u)-1|\le C(|u|+|u|^{q-1})$ and $\Psi(1+u)=1+(q-1)u+\varrho(u)$ with`
36. Proof of Theorem 7.3, (7.3) (audit 2, minor 17)
   - Old: `because $(1+s)p\le q$ and $1+s\le q-1$. Applying this twice,`
   - New: `because $(1+s)p\le q$ and $1+s\le q-1$. If $\|h\|_p$ is small, we can apply this twice, and we get`
37. Proof of Theorem 7.3, Step 5 (audit 2, minor 17)
   - Old: `If $Mh=h$ and $h\in Y$, then $h\in H^s(\sph)$ for all $s$, as $\Lambda$ gains $\frac n2-k$ derivatives; so $h$ is a sum of components in spaces $\cH_{2j}$ with $(q-1)^2m_j^2=1$. As $(q-1)|m_1|=1$ and $|m_j|<|m_1|$ for $j\ge2$, $h=0$.`
   - New: `Let $Mh=h$ and $h\in Y$. Then the component of $h$ in $\cH_{2j}$ is $0$ unless $(q-1)^2m_j^2=1$. As $(q-1)|m_1|=1$ and $|m_j|<|m_1|$ for $j\ge2$, all components of $h$ are $0$, so $h=0$.`
38. Remark 7.4, k=1 (audit 1, m14)
   - Old: `and at most $(\frac{2+k}{2+n-k})^2<1$ on the higher harmonics.`
   - New: `and at most $(\frac{2+k}{2+n-k})^2<1$ on the higher harmonics. For $k=1$ these numbers were computed in \cite[Theorem~1.2]{Spe26}.`
39. Remark 7.5, first sentence (audit 1, m15); label
   - Old: `\begin{remark}⏎For $k\ge1$ the conjecture is a sharp endpoint estimate for the Radon transform on $\R^{n-1}$.`
   - New: `\begin{remark}\label{rem:radon}⏎For $k\ge1$ the inequality $R(f)\le1$ for all $f\in L^p(\sph)$, which would imply the conjecture, is a sharp endpoint estimate for the Radon transform on $\R^{n-1}$.`
40. Remark 7.5, end of the switch
   - Old: `found by Christ \cite{Chr11}.⏎\end{remark}⏎\fi⏎`
   - New: `found by Christ \cite{Chr11}.⏎\end{remark}⏎`
41. Bibliography, new entry BE91
   - Old: `\bibitem[Bur96]{Bur96}`
   - New: `\bibitem[BE91]{BE91} G.~Bianchi and H.~Egnell, \emph{A note on the Sobolev inequality}, J. Funct. Anal. \textbf{100} (1991), no.~1, 18--24, \href{https://doi.org/10.1016/0022-1236(91)90099-Q}{doi:10.1016/0022-1236(91)90099-Q}.⏎⏎\bibitem[Bur96]{Bur96}`
42. Bibliography, switch
   - Old: `\ifpartthree⏎\bibitem[Chr11]`
   - New: `\bibitem[Chr11]`
43. Bibliography, switch
   - Old: `arXiv:1106.0719.⏎\fi⏎`
   - New: `arXiv:1106.0719.⏎`
44. Bibliography, Chr15 split into Chr15a and Chr15b; new entry Dro15; FLZ26 moved (audit 1, M2, M3, m16; audit 2, minors 10, 18)
   - Old: `\ifpartthree⏎\bibitem[Chr15]{Chr15} M.~Christ, \emph{Near equality in the Riesz--Sobolev inequality in higher dimensions}, unrefereed preprint, arXiv:1506.00157 (2015).⏎\fi⏎⏎\bibitem[FZ22]`
   - New: `\bibitem[Chr15a]{Chr15a} M.~Christ, \emph{Near equality in the Riesz--Sobolev inequality in higher dimensions}, unrefereed preprint, arXiv:1506.00157 (2015).⏎⏎\bibitem[Chr15b]{Chr15b} M.~Christ, \emph{On an extremization problem concerning Fourier coefficients}, unrefereed preprint, arXiv:1506.00153 (2015; theorem number of version~2 of 2017).⏎⏎\bibitem[Dro15]{Dro15} A.~Drouot, \emph{Quantitative form of certain $k$-plane transform inequalities}, J. Funct. Anal. \textbf{268} (2015), no.~5, 1241--1276, \href{https://doi.org/10.1016/j.jfa.2014.11.014}{doi:10.1016/j.jfa.2014.11.014}; arXiv:1205.3251 (theorem number of the arXiv version).⏎⏎\bibitem[FLZ26]{FLZ26} S.~Fan, G.-D. Li and J.~Zhang, \emph{Sharp stability for the affine fractional Sobolev inequality}, unrefereed preprint, arXiv:2605.03732 (2026).⏎⏎\bibitem[FZ22]`
45. Bibliography, switch
   - Old: `\ifpartthree⏎\bibitem[FNRZ11]`
   - New: `\bibitem[FNRZ11]`
46. Bibliography, FLZ26 moved (audit 1, m16; audit 2, minor 18)
   - Old: `arXiv:1003.4056.⏎\fi⏎⏎\bibitem[FLZ26]{FLZ26} S.~Fan, G.-D. Li and J.~Zhang, \emph{Sharp stability for the affine fractional Sobolev inequality}, unrefereed preprint, arXiv:2605.03732 (2026).⏎`
   - New: `arXiv:1003.4056.⏎`
47. Bibliography, switch
   - Old: `\ifpartthree⏎\bibitem[MSY25]`
   - New: `\bibitem[MSY25]`
48. Bibliography, new entries OS21 and Spe26 (audit 1, M3, m14)
   - Old: `\bibitem[OS82]{OS82}`
   - New: `\bibitem[OS21]{OS21} O.~Ortega-Moreno and F.~E. Schuster, \emph{Fixed points of Minkowski valuations}, Adv. Math. \textbf{392} (2021), 108017, \href{https://doi.org/10.1016/j.aim.2021.108017}{doi:10.1016/j.aim.2021.108017}; arXiv:2104.11552 (number of the arXiv version).⏎⏎\bibitem[OS82]{OS82}`
49. Bibliography, new entry Spe26 (audit 1, m14); end of the switch
   - Old: `{doi:10.1512/iumj.1982.31.31046}.⏎\fi⏎`
   - New: `{doi:10.1512/iumj.1982.31.31046}.⏎⏎\bibitem[Spe26]{Spe26} S.~Spektor, \emph{Quantitative stability of the intersection body operator near the ball, and the dynamical origin of the two-dimensional degeneracy}, unrefereed preprint, arXiv:2607.09412 (2026).⏎`

### Not applied

Both audits have an optional patch (`optional_theorem5.diff`) with a self-contained proof of Lemma 7.2, which would remove the use of the unrefereed preprint, and with the remainder exp(−c·d(K)²) in Theorem 5 that is on the sheet N118. Optional changes were not ordered. `code_audit2/optional_theorem5_final.diff` is the text of audit 1, adapted to the final version (tested: 13 pages, no warnings); after the merge auditor 2 read this text line by line against the conventions of the paper and found no error (06:38 PT). So statement and proof have two checks.

## Note of 22 December 2026, 19:35 PT: outdated status sentences corrected

1. `main.tex`, line 41
   - Old:
```
… as $K$. This is conjectured for $k<n/2$, and it is known if $k$ divides $n$; the first open case is $(n,k)=(5,2)$. We prove sharp inequalities …
```
   - New:
```
… as $K$. This is conjectured for $k<n/2$; when this paper was written it was known if $k$ divides $n$, and the first open case was $(n,k)=(5,2)$. (Note added on 22 December 2026: a companion paper proves it for all $k<n/2$.) We prove sharp inequalities …
```
2. `main.tex`, line 57
   - Old:
```
… in the Banach--Mazur distance (Yaskin \cite[Theorem~5]{Yas24}). The first open case is $n=5$, $k=2$.
```
   - New:
```
… in the Banach--Mazur distance (Yaskin \cite[Theorem~5]{Yas24}). When this paper was written, the first open case was $n=5$, $k=2$.

\emph{Note added on 22 December 2026.} The conjecture is now proved for all $k<n/2$, with equality only for centred ellipsoids \cite[Corollary~2]{Iva26}. Section~1.5 of \cite{Iva26} says which results of the present paper follow from this and which of them give more.
```
3. `main.tex`, line 186
   - Old:
```
… Beckner. The conjecture for $k\nmid n$ remains open.
```
   - New:
```
… Beckner. The conjecture for $k\nmid n$ was open when this paper was written; it is proved now for all $k<n/2$ \cite[Corollary~2]{Iva26}.
```
4. `main.tex`, line 559 (inserted)
```
\bibitem[Iva26]{Iva26} Curated by Paata Ivanisvili, \emph{A sharp Hausdorff--Young inequality for homogeneous functions and Busemann's inequality for $k$-intersection bodies}, companion preprint, 2026.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `b503394e94c192195825d532418a21f0`, `main.pdf` md5 `589852a0e3713ea3f53eb68924906227`, 13 pages.

## Note of 22 December 2026, 21:47 PT: one credit

1. Section 7.2, after Theorem 7.3: credit for part (a).
   - Old: `Theorem~\ref{thm:6}(a) is Theorem~\ref{thm:iter}(a) for $f=f_K$, by \eqref{eq:VR}.`
   - New: `Part (a) is the monotonicity in Boyd's power method for the norm of a matrix as an operator from $\ell^p$ to $\ell^r$ \cite{Boy74}, with the same proof by H\"older's inequality: one step of that method for $\Lambda\colon L^p(\sph)\to L^q(\sph)$ is $T\circ T$, up to a scalar factor. Theorem~\ref{thm:6}(a) is Theorem~\ref{thm:iter}(a) for $f=f_K$, by \eqref{eq:VR}.`
2. Bibliography: new entry [Boy74].
   - Old: `\bibitem[Bur96]{Bur96} A.~Burchard,`
   - New: `\bibitem[Boy74]{Boy74} D.~W.~Boyd, \emph{The power method for $\ell^p$ norms}, Linear Algebra Appl. \textbf{9} (1974), 95--101, \href{https://doi.org/10.1016/0024-3795(74)90029-9}{doi:10.1016/0024-3795(74)90029-9}. \bibitem[Bur96]{Bur96} A.~Burchard,`

No theorem, proof or number of a statement changed. `main.tex` md5 `8ce3375b14f5428d033802784a5193a8`, `main.pdf` md5 `922788c8f185f921f80e555878c0fd2e`, 13 pages.
