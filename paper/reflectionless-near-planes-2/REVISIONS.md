Curated by Paata Ivanisvili

# REVISIONS: `paper/reflectionless-near-planes-2`

## Version 1.0 (FINAL), 30 December 2026, 12:13 PT

Base: draft of 30 December 2026, 11:12 PT, `main.tex` md5 61d810e54cd24e778b27b1b9a13aa77c. New `main.tex` md5 be2eadb843e47560d1517fa1fea4323b. 21 changes. No number of a theorem, lemma or equation has changed. 16 pages (before: 15), 20 references (before: 12).
Statements that changed: Corollary 1.5 (stronger, complete proof in audit 2, O1) and Theorem 1.4 (weight with the exponent 3s+3 in place of 3s+4, proposed by both audits). Proofs that changed: Theorem 1.1 (one sentence), Corollary 1.5, Theorem 1.4 (one sentence), Lemma 4.1 (one sentence), Lemma 5.1 (the exponent 1).

**1.** Theorem 1.4, the natural weight (audit 1, optional 1, audit 2, optional 2)

Old:
```latex
then $\int f(x)^3(1+|x|)^{-3s-4}dx\le C$, where
```
New:
```latex
then $\int f(x)^3(1+|x|)^{-3s-3}dx\le C$, where
```

**2.** Section 1.2, examples of planar measures (audit 2, 8)

Old:
```latex
For example, the density $\dist(x,\partial)^{(1+s-k)/2}$ on a half-space of $\R^k$ gives a reflectionless measure \cite[Theorem~I]{RP}; we do not know whether it is planar.
```
New:
```latex
For example, Lebesgue measure on $\R^k$ and the density $\dist(x,\partial)^{(1+s-k)/2}$ on a half-space of $\R^k$ are reflectionless, by symmetry and by \cite[Theorem~I]{RP}. These measures are tame in the sense of \cite[Definition~3.1]{I}, and so they are planar in the wider sense of Section~\ref{sec:facts}, for which our theorems hold, too. We do not know whether they are limits of nice measures; if there is no nice reflectionless measure $\nu\ne0$, then they are not.
```

**3.** Section 1.2, for which pairs the random measures can exist (audit 1, 5a)

Old:
```latex
If the Wolff energy of finite measures cannot be bounded by their $s$-Riesz transform, then there is a random reflectionless measure
```
New:
```latex
If the Wolff energy of finite measures cannot be bounded by their $s$-Riesz transform (by \cite[Theorems~1.2 and~1.8(a)]{SQ} this is possible only if $d\ge59$ and $14<s<d-14$), then there is a random reflectionless measure
```

**4.** Corollary 1.5, stronger statement: no hypothesis on the integral, a bound for the probability (audit 2, optional 1, audit 1, 7a)

Old:
```latex
Let $\nu$ be a random measure as in \cite[Section~9]{I}, and suppose that $\int_0^\infty D_\nu(0,t)^2\frac{dt}t<\infty$ almost surely. There is $w>0$, depending only on $s$ and $d$, such that almost surely $\nu$ is not $w$-close to an $m$-plane or to a $k$-plane at $(0,R)$ for all sufficiently large $R$.
\end{corollary}
```
New:
```latex
Let $\nu$ be a random measure as in \cite[Section~9]{I}. There are $w>0$ and $C$, depending only on $s$ and $d$, such that for every $R\ge4$ the probability that $\nu$ is $w$-close to an $m$-plane or to a $k$-plane at $(0,R)$ is at most $CR^{-(k-s)}$. Almost surely there is $R_0<\infty$ such that $\nu$ is not $w$-close to an $m$-plane or to a $k$-plane at $(0,R)$ for any $R\ge R_0$.
\end{corollary}

For recurrent laws this is contained in \cite[Corollaries~1.3 and~9.1]{I}.
```

**5.** Section 1.2, the constants near integers (audit 1, 3)

Old:
```latex
They are not explicit, and they are not bounded as $s$ tends to an integer.
```
New:
```latex
They are not explicit, and the proofs give no bounds that are uniform as $s$ tends to an integer.
```

**6.** Section 1.3, when all points are exceptional (audit 1, 5b)

Old:
```latex
then all points are of this kind \cite[Corollary~1.3]{I}.
```
New:
```latex
then all points are of this kind \cite[Corollary~1.3]{I}; by \cite[Section~1.2]{I} this can happen only if $d\ge59$ and $14<s<d-14$.
```

**7.** Section 1.3, credits; what is new (audit 1, 4, audit 1, optional 2, audit 2, 3, audit 2, optional 4)

Old:
```latex
New, as far as we can tell, are the average of the frequency over the centres, the estimate of the total defect of homogeneity by the differences of $V$, and the count of the balls in which $\lambda$ is not flat.
```
New:
```latex
For local minimizers of interaction energies with these kernels it is known that the density is bounded \cite{CDM16}. Integrals of the defect of homogeneity over the centre, with respect to a measure, were used by Naber and Valtorta \cite{NV17} and, for the equation in $\R^{k+1}$, by Focardi and Spadaro \cite{FS18} to estimate how far a measure is from a plane; there the normalized energy or the frequency is monotone for every single centre. To average an identity over its centres with the density itself as a weight is the idea of the interaction Morawetz estimates for Schr\"odinger equations \cite{CKSTT04}, and in \cite{I} the energy identity was averaged in this way. New, as far as we can tell, are the monotonicity of the averaged frequency for measures that are only stationary, the estimate of the total defect of homogeneity by the differences of $V$, and the count of the balls in which $\lambda$ is not flat.

Other theorems of Liouville type on $\R^k$ are known. As $k-1<s<k$, there is no nice reflectionless measure $\nu\ne0$ on $\R^k$ \cite[Proposition~3.3]{JN19}, and there is none with weaker bounds at small scales, if it decays at large scales and satisfies an energy bound \cite[Theorem~1.2]{G1}. Planar measures need not be nice, and they need not decay. That a measure close to an $m$-plane has no light masses off this plane was proved in \cite[Lemma~10.4]{G2} in another situation; the proof there uses shrinking balls, and the one in Section~\ref{sec:reduction} is different. For the logarithmic kernel in the plane, measures that are stationary in the same sense are studied in \cite{Rod16}. For integers $s$ a nice reflectionless measure that agrees with a flat measure outside of a ball is flat \cite{CLL}.
```

**8.** Section 1.4, where $\lambda$ is flat at all scales (audit 1, 9, audit 2, 7)

Old:
```latex
There are disjoint balls $B(c_i,\rho_i)$, $\rho_i\le2$, outside of which $\lambda$ is flat at all scales. There $V$ has the derivative $0$, because $\alpha>1$.
```
New:
```latex
There are disjoint balls $B(c_i,\rho_i)$, $\rho_i\le2$, such that $\lambda$ is flat at all scales about every point outside of the balls $B(c_i,5\rho_i)$. At these points $V$ has the derivative $0$, because $\alpha>1$.
```

**9.** Section 1.4, the cost of a failing ball (audit 2, 7)

Old:
```latex
Each ball contributes a fixed amount to the integral of $\cQ$.
```
New:
```latex
The $i$-th ball contributes to the integral of $\cQ$ at least $c\,\vartheta_i^3\rho_i^k$, where $\vartheta_i$ is the $k$-dimensional density of $\lambda$ in this ball.
```

**10.** Section 2, the metric is invariant (as in the final version of the first part) (audit 1, 1, audit 2, 2)

Old:
```latex
The states form a compact metric space with the metric $\sfd$.
```
New:
```latex
The states form a compact metric space with the metric $\sfd$, which is invariant under the orthogonal maps of $\R^d$ \cite[Section~3.2]{I}.
```

**11.** preamble, one macro (audit 2, optional 1)

Old:
```latex
\newcommand{\bP}{\mathbb{P}}
```
New:
```latex
\newcommand{\E}{\mathbb{E}}
```

**12.** Section 3.2, Theorem 1.3 for other $k$-planes (audit 1, 1, audit 2, 2)

Old:
```latex
By rotation Theorem~\ref{thm:liouville} holds for every linear $k$-plane in place of $\R^k$. Suppose
```
New:
```latex
The metric $\sfd$ is invariant under rotations. So Theorem~\ref{thm:liouville} holds for every linear $k$-plane in place of $\R^k$, with the same $\omega_1$. Suppose
```

**13.** proof of Corollary 1.5 (audit 2, optional 1, audit 1, 7b)

Old:
```latex
Almost every $\nu$ is tame \cite[proof of Corollary~9.1]{I}. For $m$-planes the claim is \cite[Theorem~1.1(a)]{I}. Since $D_\nu(0,r)\le2^sD_\nu(0,r')$ for $r\le r'\le2r$, the convergence of the integral implies $D_\nu(0,r)\to0$ for $r\to\infty$, and hence $A_\nu(0,R)\le C\sum_{i\ge1}2^{-i}D_\nu(0,2^iR)\to0$ for $R\to\infty$. Let $w$ be the number $w_*$ in Corollary~\ref{cor:decay} for $\eta=\frac{k-s}2$. If $\nu$ is $w$-close to a $k$-plane at $(0,R)$, then this corollary with $z_0=x=0$, $r_0=R$, $r=2$ gives $2^{-s}\le D_\nu(0,2)\le CR^{-\frac{k-s}2}(D_\nu+A_\nu)(0,R)$. This is false for large $R$.
```
New:
```latex
Almost every $\nu$ is tame; the part of the proof of \cite[Corollary~9.1]{I} that shows this does not use that the law is recurrent. Let $w$ be the minimum of the number in \cite[Theorem~1.1]{I} and of the number $w_*$ in Corollary~\ref{cor:decay} for $\eta=\frac{k-s}2$. For $m$-planes the claims follow from \cite[Theorem~1.1(a)]{I}. If $\nu$ is $w$-close to a $k$-plane at $(0,R)$, $R\ge4$, then Corollary~\ref{cor:decay} with $z_0=x=0$, $r_0=R$, $r=2$ gives
\[
2^{-s}\le D_\nu(0,2)\le CR^{-\frac{k-s}2}(D_\nu+A_\nu)(0,R),\qquad\text{so}\quad(D_\nu+A_\nu)(0,R)\ge c\,R^{\frac{k-s}2} .
\]
By \cite[(9.1)]{I} with $G=1$ we have $\E\,\theta_\nu(0,r)^2=1$ for all $r>0$. Since $A_\nu(0,R)\le C\sum_{i\ge1}2^{-i}D_\nu(0,2^iR)$, Minkowski's inequality gives $\E\,(D_\nu+A_\nu)(0,R)^2\le C$, and the first claim follows by Chebyshev's inequality. Again by Chebyshev's inequality and by the Borel--Cantelli lemma, almost surely $\theta_\nu(0,2^i)\le2^{i(k-s)/8}$ for all large $i$. As $D_\nu(0,r)\le2^sD_\nu(0,r')$ for $r\le r'\le2r$, almost surely there is $C_\nu<\infty$ with $(D_\nu+A_\nu)(0,R)\le C_\nu R^{(k-s)/8}$ for all $R\ge1$. For large $R$ this contradicts the lower bound above.
```

**14.** Lemma 4.1, the pairs near the diagonal (audit 1, 8, audit 2, 6)

Old:
```latex
By Lemma~\ref{lem:states}(b) the left side converges. In $\nabla F_j$
```
New:
```latex
By Lemma~\ref{lem:states}(a) and (b) the left side converges; (a) is needed for the pairs near the diagonal, where $(x-x')\cdot(X(x)-X(x'))\,|x-x'|^{-2}$ is bounded, but not continuous. In $\nabla F_j$
```

**15.** Lemma 5.1, invariance under translations for all exponents (audit 1, 2, audit 2, 1)

Old:
```latex
So $e\cdot\nabla U_*$ is a constant. If $\beta\ne1$, it is $0$, because $\nabla U_*$ is homogeneous of degree $\beta-1$. If $\beta=1$, it is $0$, because $\nabla V_*=0$ holds $\lambda_*$-almost everywhere in the weak sense. So $U_*$ and $\lambda_*$ are invariant under the translations in $L=\spn(\supp\lambda_*)$, and $\lambda_*$ lives on $L$.
```
New:
```latex
So $e\cdot\nabla U_*$ is a constant, and for every $t\in\R$ the function $U_*(\cdot+te)-U_*$ is a constant. By \eqref{eq:ext} $\lambda_*$ is invariant under the translation by $te$. So $\lambda_*$ is invariant under the translations in $L=\spn(\supp\lambda_*)$, and it lives on $L$.
```

**16.** proof of Theorem 1.4 with the natural weight (audit 1, optional 1, audit 2, optional 2)

Old:
```latex
$R=1$ and $\varphi(x)=(1+|x|)^{-3s-4}$. We have $m_r(x)\le C(1+r)^{s+1}(1+|x|)^{s+1}$ and $\lambda(B(0,t))\le(1+t)^{s+1}$. As $3s+4>3(s+1)$, the conditions \eqref{eq:weight} hold with a constant $A_0$ that depends on $s$, and
```
New:
```latex
$R=1$ and $\varphi(x)=(1+|x|)^{-3s-3}$. We have $m_r(x)\le(1+r)^{s+1}(1+|x|)^{s+1}$, so $\varphi\,\sq(\cdot,r)^2\le C_r(1+|x|)^{-s-1}$. Hence the conditions \eqref{eq:weight} hold with a constant $A_0$ that depends on $s$, and
```

**17.** Section 8, (ii), the radius in (t3) (audit 2, optional 3)

Old:
```latex
we use $\varphi(x)\le C\varphi(c_i)$ and (t3), for the other $x$
```
New:
```latex
we use $\varphi(x)\le C\varphi(c_i)$ and (t3) with $r=Q_i$, for the other $x$
```

**18.** new reference CDM16, CKSTT04, CLL (audit 1, optional 2, audit 2, optional 4)

Old:
```latex
\bibitem{CS07} L.~Caffarelli
```
New:
```latex
\bibitem{CDM16} J.~A.~Carrillo, M.~G.~Delgadino and A.~Mellet, \emph{Regularity of local minimizers of the interaction energy via obstacle problems}, Comm. Math. Phys. \textbf{343} (2016), no.~3, 747--781.
\bibitem{CKSTT04} J.~Colliander, M.~Keel, G.~Staffilani, H.~Takaoka and T.~Tao, \emph{Global existence and scattering for rough solutions of a nonlinear Schr\"odinger equation on $\R^3$}, Comm. Pure Appl. Math. \textbf{57} (2004), no.~8, 987--1014.
\bibitem{CLL} L.~Chen, H.~Liu and H.~Liu, \emph{Rigidity of reflectionless Riesz measures and Sobolev estimates for Riesz transforms on Lipschitz graphs}, unrefereed preprint, arXiv:2609.32179 (2026).
\bibitem{CS07} L.~Caffarelli
```

**19.** new reference FS18 (audit 1, 4b)

Old:
```latex
\bibitem{JN18} B.~Jaye
```
New:
```latex
\bibitem{FS18} M.~Focardi and E.~Spadaro, \emph{On the measure and the structure of the free boundary of the lower dimensional obstacle problem}, Arch. Ration. Mech. Anal. \textbf{230} (2018), no.~1, 125--184; arXiv:1703.00678.
\bibitem{JN18} B.~Jaye
```

**20.** new reference NV17, Rod16 (audit 1, 4c, audit 2, optional 4)

Old:
```latex
\bibitem{ROS14} X.~Ros-Oton
```
New:
```latex
\bibitem{NV17} A.~Naber and D.~Valtorta, \emph{Rectifiable-Reifenberg and the regularity of stationary and minimizing harmonic maps}, Ann. of Math. (2) \textbf{185} (2017), no.~1, 131--227; arXiv:1504.02043.
\bibitem{Rod16} R.~Rodiac, \emph{Regularity properties of stationary harmonic functions whose Laplacian is a Radon measure}, SIAM J. Math. Anal. \textbf{48} (2016), no.~4, 2495--2531; arXiv:1504.07457.
\bibitem{ROS14} X.~Ros-Oton
```

**21.** new reference G1, G2 (audit 2, 3)

Old:
```latex
\bibitem{I} Curated by Paata Ivanisvili,
```
New:
```latex
\bibitem{G1} Curated by Paata Ivanisvili, \emph{Growth of reflectionless measures for Riesz transforms at all large radii}, companion paper, 2026 (\path{paper/reflectionless-growth-all-radii/main.pdf} in the same repository).
\bibitem{G2} Curated by Paata Ivanisvili, \emph{Growth of reflectionless measures for Riesz transforms at all large radii, II: the remaining orders}, companion paper, 2026 (\path{paper/reflectionless-growth-remaining-orders/main.pdf} in the same repository).
\bibitem{I} Curated by Paata Ivanisvili,
```

