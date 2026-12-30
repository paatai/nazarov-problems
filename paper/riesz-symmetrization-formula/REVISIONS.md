Curated by Paata Ivanisvili

# REVISIONS: paper/riesz-symmetrization-formula

## Version 1.1 (30 December 2026), after two paper audits
Ten changes against version 1.0 (md5 d0051a2b2f09796137b5931abc5628b3), all outside of the proofs. Every old text occurs exactly once in version 1.0. A1, A2: the two audits.

**1.** Abstract, second to fourth sentence (A2-C1a (major), request of the coordinator; major, credit): the formula is known in another notation; what is new.

Old:
```latex
as an integral over an ideal triangle in the hyperbolic plane. The integrand is
```
New:
```latex
as an integral over an ideal triangle in the hyperbolic plane. In another notation this formula is known: it is the relation of Davydychev and Tausk (1996), also given by Tarasov (1996), between two-loop vacuum Feynman integrals in two different dimensions, with the sides of the triangle as masses. What we add is only the connection with the symmetrization of Riesz kernels, which we have not found in the literature, a short direct proof, and some consequences. The integrand is
```

**2.** Abstract (A1-2, A2-C3; cosmetic): for s < 1 the integrand is a sum, not a difference; for collinear points the first function is zero.

Old:
```latex
the difference of two explicit positive functions.
```
New:
```latex
a combination of two explicit non-negative functions, with the coefficients $4(s+1)$ and $1-s$.
```

**3.** Abstract (A1-1b; minor, credit): the constants of Prat do not follow.

Old:
```latex
the known positivity and the two-sided bounds of Prat follow.
```
New:
```latex
the known positivity and the two-sided bounds of Prat follow, the latter with other constants.
```

**4.** Section 1, second paragraph (A1-1a, A2-C2; minor, credit): Prat's explicit constants and her statement on the change of sign; Farag's theorems: all constant coefficients, any number of points, and all real s > 1 (second paper).

Old:
```latex
For $0<s<1$ Prat \cite{Pra04} proved that $p_s$ is positive and comparable to $L^{-2s}$, where $L$ is the largest side. This is the basis of the results for $0<s<1$ in \cite{Pra04,MPV05}. For $s>1$ the sum changes its sign \cite{MPV05}, and for integers $s\ge2$ Farag \cite{Far99} showed that there are no non-negative analogues of Melnikov's formula.
```
New:
```latex
For $0<s<1$ Prat \cite[Lemma~4.2]{Pra04} proved that $(2-2^s)L^{-2s}\le p_s\le2^{1+s}L^{-2s}$, where $L$ is the largest side. This is the basis of the results for $0<s<1$ in \cite{Pra04,MPV05}. For $s>1$ the sum changes its sign \cite[Section~4.2]{Pra04}, \cite[Section~2.1]{MPV05}, and Farag showed that there are no non-negative analogues of Melnikov's formula, even if one admits other constant coefficients and more than three points: for integers $s\ge2$ in \cite[Theorem~2]{Far99}, and for all real $s>1$ in \cite[Theorem~12]{Far00}.
```

**5.** Section 1, end of the second paragraph (new paragraph) (A2-C1b, request of the coordinator; major, credit): the formula is not new; what the note adds.

Old:
```latex
 We give an exact formula for all $s$.
```
New:
```latex
Theorem~\ref{thm:main} is an exact formula for all $s>0$. The formula itself is not new. In another notation it is the relation \cite[(42)]{DT96} of Davydychev and Tausk between two-loop vacuum Feynman integrals in the dimensions $3-s$ and $1-s$, whose masses are the sides of the triangle; see also Tarasov \cite[(32)]{Tar96}. The translation is given at the end of this section. What we add is only the connection with the symmetrization of the Riesz kernels, a short proof by Green's formula, and the consequences: for $0<s<1$ the comparison of $p_s$ with a positive integral, which gives another proof of the bounds of Prat up to the constants (Corollary~\ref{cor:signs}(b)), and for $s>1$ an identity for measures (Corollary~\ref{cor:measures}).
```

**6.** Section 1, end (new part without number) (A2-C1c, with the bijection of A1-O1; major, credit): translation into the notation of Feynman integrals.

Old:
```latex
\section{Proofs}
```
New:
```latex
\subsection*{The formula in the theory of Feynman integrals}
For $w\in\cD$ the numbers $\xi_1=\frac{u^2-u+v^2}v$, $\xi_2=\frac{1-u}v$ and $\xi_3=\frac uv$ are positive, and
\[
\xi_1\xi_2+\xi_1\xi_3+\xi_2\xi_3=1,\qquad N_w=\xi_1|x|^2+\xi_2|y|^2+\xi_3|x-y|^2,\qquad d\sigma=\frac{d\xi_2\,d\xi_3}{\xi_2+\xi_3} .
\]
So $N_w$ contains only the sides of the triangle. The map $w\mapsto(\xi_1,\xi_2,\xi_3)$ is a bijection of $\cD$ onto the set of all triples of positive numbers with the first property; its inverse is $v=\frac1{\xi_2+\xi_3}$, $u=\frac{\xi_3}{\xi_2+\xi_3}$. With $(\alpha_1,\alpha_2,\alpha_3)=\rho\,(\xi_1,\xi_2,\xi_3)$, $\rho>0$, we have $d\alpha=2\rho^2d\rho\,d\sigma$, and so for all real $n<3$
\[
J^{(n)}:=\int_{(0,\infty)^3}\frac{e^{-\alpha_1|x|^2-\alpha_2|y|^2-\alpha_3|x-y|^2}}{(\alpha_1\alpha_2+\alpha_1\alpha_3+\alpha_2\alpha_3)^{n/2}}\,d\alpha=2\,\Gamma(3-n)\int_\cD N_w^{\,n-3}\,d\sigma(w) .
\]
This is the parametric form of the two-loop vacuum integral in dimension $n$ with three propagators, whose masses are the sides $|x|$, $|y|$, $|x-y|$ of the triangle (for $n\le0$ in the sense of analytic continuation). Hence \eqref{eq:main} is the same as
\[
2\,\Gamma\bigl(\tfrac{s+1}2\bigr)^2p_s(x,y)=4\area^2J^{(1-s)}-s(s-1)J^{(3-s)} .
\]
This is the relation between the integrals in the dimensions $n=3-s$ and $n-2$ that was found by Davydychev and Tausk \cite[(42)]{DT96}; Tarasov \cite[(32)]{Tar96} derives it by integration by parts. For such integrals the domain $\cD$ appears in \cite[(4.19)]{GKV00}. We have not found in the literature that the symmetrization of the Riesz kernels is a term of this relation. The proof below does not use these papers. The equation numbers of \cite{DT96,Tar96,GKV00} are those of the arXiv versions.

\section{Proofs}
```

**7.** References (A2-C1d; major, credit): new entry [DT96].

Old:
```latex
\bibitem{Far99} H.~M.~Farag,
```
New:
```latex
\bibitem{DT96} A.~I.~Davydychev and J.~B.~Tausk, \emph{Connection between certain massive and massless diagrams}, Phys. Rev. D \textbf{53} (1996), no.~12, 7381--7384; arXiv:hep-ph/9504431.
\bibitem{Far99} H.~M.~Farag,
```

**8.** References (A2-C1e, A2-C2; major/minor, credit): new entries [Far00], [GKV00].

Old:
```latex
\bibitem{MPV05} J.~Mateu,
```
New:
```latex
\bibitem{Far00} H.~M.~Farag, \emph{Curvatures of the Melnikov type, Hausdorff dimension, rectifiability, and singular integrals on $\R^n$}, Pacific J. Math. \textbf{196} (2000), no.~2, 317--339.
\bibitem{GKV00} M.~B.~Green, H.~Kwon and P.~Vanhove, \emph{Two loops in eleven dimensions}, Phys. Rev. D \textbf{61} (2000), no.~10, 104010; arXiv:hep-th/9910055.
\bibitem{MPV05} J.~Mateu,
```

**9.** References, [Mel95] (A2-C4; cosmetic): English title as printed by the publisher.

Old:
```latex
\emph{Analytic capacity: a discrete approach and the curvature of measure}
```
New:
```latex
\emph{Analytic capacity: discrete approach and curvature of measure}
```

**10.** References (A2-C1f; major, credit): new entry [Tar96].

Old:
```latex
Int. Math. Res. Not. \textbf{2004}, no.~19, 937--981.
```
New:
```latex
Int. Math. Res. Not. \textbf{2004}, no.~19, 937--981.
\bibitem{Tar96} O.~V.~Tarasov, \emph{Connection between Feynman integrals having different values of the space-time dimension}, Phys. Rev. D \textbf{54} (1996), no.~10, 6479--6490; arXiv:hep-th/9606018.
```

## Version 1.0 (30 December 2026, 10:34 PT)
First version, 3 pages, 5 references.
