Curated by Paata Ivanisvili

# Blind reconstruction A: large nodal components of random spherical harmonics (N091)

**State of this file: final version, 22 December 2026, 08:05 PT.** Statements: `blind_statements_A.md`, md5 72336147b41758fe34811d7a1d7090f5 (version of 07:56 PT; the first version of this report, 07:54 PT, was written for the earlier version, md5 801a704a6c880378e185895da4f93bfe).

| statement | verdict | where |
|---|---|---|
| **Theorem 1** (circuits at one scale) | **VALID**, complete proof; also with $\frac{\eta r}{C}$ in place of $\frac{\eta r}{CK}$ and for all $K>1$ | Section 6 |
| **Theorem 2** (four arms at one scale) | **VALID**, complete proof | Section 7 |
| **Theorem 3** (a), (b) with the remark on even $n$, (c), (d) | **VALID**, complete proof | Section 5 |
| **Corollary 4** (a), (b) | **VALID** | Section 8 |
| **Proposition 5** (diameters up to $\log n/n$) | **VALID**, complete proof | Section 9 |
| **Proposition 6** (a), (b) (decorrelation) | **VALID**, complete proof | Section 3a |
| *Addition:* the error terms $\frac C\lambda$, $Cr$, $\frac C\eta Kr$ can be replaced by exponentially small ones, and $\frac{\eta r}{CK}$ by $\frac r{C\log(2/\eta)}$ | proved here, not in the statements | Section 10 |

*Level:* 1. Only the statements file and the rules were used; the hints were not opened. *Corrections to the statements:* none. *Remark:* for odd $n$ Theorem 3(b) is trivial, since there is always a nodal component of diameter $\pi$ (Section 5).

*Route.* (1) A functional of $f_n$ that depends only on a disc of radius $\rho$ depends, up to an exponentially small error, on about $n\rho$ Fourier modes. Averages of such functionals over many discs have small variance, because the projections onto these modes add up to a small multiple of the identity (Lemmas 1–3).
(2) If all nodal components that meet a disc of radius $\lambda r$ have diameter less than $r$, then one sign dominates in the whole disc. By the symmetry $f\sim-f$ and (1) this has probability $O(1/\lambda)$: Theorem 3. (3) Theorem 1 follows: inside a circuit there is a large component, and the circuit keeps it bounded. (4) Theorem 2 is planar topology. (5) Proposition 5: a Cameron–Martin shift by a zonal function. (6) Proposition 6 follows from the same bounds for the modes; in (b) the invariance allows one to average over the circle through $z$.

## 0. What was read, and when

- 07:40 PT: the rules and `blind_statements_A.md` (first version). 08:00 PT: the changed version of the same file. Nothing else in the target folder was opened or listed.
- *Disclosure.* Earlier today, in another task, I read the sheet of problem N225 and one paragraph on N091 in `catalog/recheck/reverse_audit_1.md`. The paragraph contains no proofs (it says that no lower bound for the number of large components was known and that a bound for the one-arm probability would give one). The sheet N225 describes, for another theorem on the random plane wave, the idea that a disc of radius $\rho$ sees about $n\rho$ modes and that the corresponding projections are small on average. So this idea was known to me.
- At 08:04 PT, after the final version, a status command for my own files also printed the names of a few programs in `code_audit_A/`. I did not open them.
- Literature: read only after the proofs were on file, see Section 12.

## 1. Conventions

$C,c>0$ are absolute constants that may change from line to line. $N=n+\frac12$. $\mathcal H_n$ is the space of real spherical harmonics of degree $n$, $\dim\mathcal H_n=2n+1$, with the norm $\|u\|^2=\frac{2n+1}{4\pi}\int_{\mathbb S^2}u^2$. By the addition theorem $z_x=P_n(\cos d(x,\cdot))$ is its reproducing kernel, $\langle u,z_x\rangle=u(x)$. So $\|z_x\|=1$, and $f=f_n$ is the standard Gaussian vector in the Euclidean space $\mathcal H_n$.

*Derivatives.* Since $P_n^{(j)}(1)\le n^{2j}$, $j=1,2$, the covariant derivatives of $f$ of order $j\le2$ at a point have variances $\le Cn^{2j}$. $f(z)$ and $\nabla f(z)$ are independent, $\operatorname{Var}f(z)=1$, $\operatorname{Cov}\nabla f(z)=\frac{n(n+1)}2I$. For $x\in\mathbb S^2$ let $\partial_T$ be the derivative with respect to arc length along the circles with centre $x$.

*Regularity.* By Bulinskaya's lemma, for a given $x$ and $0<\rho<\pi$, almost surely there is no $z$ with $f(z)=0$, $\nabla f(z)=0$, and no $z\in\partial B(x,\rho)$ with $f(z)=\partial_Tf(z)=0$. We always exclude the null sets on which this fails for one of the finitely many circles in question. Then $\{f=0\}$ is a finite union of disjoint smooth simple closed curves. The components of $\{f>0\}\cap A$, $A$ a closed annulus, are relatively open in $A$ and therefore path-connected.

*The remark on four arcs in the definition of $a_n$ is right.* If $0$ is a regular value of $f$ and of $f|_{\partial A}$, then $\{f=0\}\cap A$ consists of finitely many arcs with end points on $\partial A$ and of closed curves. If $q\ge1$ arcs join the two boundary circles, they cut $A$ into $q$ topological discs; in each of them exactly one component of $\{f\ne0\}\cap A$ meets both circles (the components next to the two bounding arcs coincide, otherwise another arc would cross between them), and the signs alternate. So $q$ is even, and there are $\frac q2$ positive components of this kind.

## 2. Few modes in a small disc

Let $x\in\mathbb S^2$ with polar coordinates $(\theta,\phi)$ about $x$. $\mathcal H_n=\bigoplus_{k=0}^n\mathcal H^x_{(k)}$, where $\mathcal H^x_{(k)}$ is spanned by $P_n^k(\cos\theta)\cos k\phi$, $P_n^k(\cos\theta)\sin k\phi$. Let $u_k$ be the multiple of $P_n^k(\cos\theta)$ with $2\pi\int_0^\pi u_k^2\sin\theta\,d\theta=1$, and $\mu_k(R)=2\pi\int_0^Ru_k^2\sin\theta\,d\theta$. So $\int_{B(x,R)}w^2=\mu_k(R)\int_{\mathbb S^2}w^2$ for $w\in\mathcal H^x_{(k)}$.

> **Lemma 1.** For $0\le k\le n$: (a) $\mu_k(R)\le600R$, $0<R\le\pi$. (b) $\mu_k(R)\ge\frac R{16}$ if $\frac{20(k+1)}N\le R\le1$. (c) $\frac1Nu_k(\theta)^2\le\frac4ke^{-3k}$ if $k\ge1$ and $0\le\theta\le\frac k{150N}$. (d) $u_k(\theta)^2\le\frac1{2\sin\theta}$ if $k\le\frac N4$, $0<\theta\le\frac\pi2$ and $\sin\theta\ge\frac{2k}N$.

*Proof.* Let $v=(\sin\theta)^{1/2}u_k$. Then $v''+Qv=0$ on $(0,\pi)$ with $Q=N^2-\frac{k^2-1/4}{\sin^2\theta}$, and $2\pi\int_0^\pi v^2=1$. As $v(\pi-\theta)=\pm v(\theta)$, $vv'(\frac\pi2)=0$ and $\int_0^{\pi/2}v^2=\frac1{4\pi}$. Put $W=v'^2+Qv^2$, $W_0=W(\frac\pi2)$. We use
$$W'=Q'v^2,\qquad\Bigl(\frac WQ\Bigr)'=-\frac{Q'v'^2}{Q^2},\qquad(vv')'=W-2Qv^2,\qquad|vv'|\le\frac W{2\sqrt Q},\tag{2.1}$$
the second and the fourth where $Q>0$.

*Case $1\le k\le\frac N4$.* Let $\kappa^2=k^2-\frac14$, so $\frac{\sqrt3}2k\le\kappa\le k$. On $(0,\frac\pi2]$ $Q'=2\kappa^2\cos\theta\sin^{-3}\theta\ge0$, and $W(0+)=0$, since $v\sim\mathrm{const}\cdot\theta^{k+1/2}$. So $0\le W\le W_0$, and $W\ge W_0\frac Q{Q(\pi/2)}\ge W_0\frac Q{N^2}$ where $Q>0$. For $0<\theta\le1$ we have $2\theta\cot\theta\ge2\cot1>1$, hence
$$(\theta W)'=v'^2+\Bigl(N^2+\frac{\kappa^2}{\sin^2\theta}(2\theta\cot\theta-1)\Bigr)v^2\ge N^2v^2,\qquad\int_0^Rv^2\le\frac{RW_0}{N^2}\quad(0<R\le1).\tag{2.2}$$
Let $\theta_1\in(0,\frac\pi6]$, $\sin\theta_1=\frac{2\kappa}N$. On $[\theta_1,\frac\pi2]$: $Q\ge\frac34N^2$, $W\ge\frac34W_0$, $v^2\le\frac WQ\le\frac{4W_0}{3N^2}$, $|vv'|\le\frac{W_0}{\sqrt3N}$. So $\frac1{4\pi}\le\int_0^1v^2+\int_1^{\pi/2}v^2\le\frac{2W_0}{N^2}$. Integrate the third formula of (2.1) over $[\frac\pi6,\frac\pi2]$: $\frac\pi4W_0\le2N^2\frac1{4\pi}+\frac{W_0}{\sqrt3N}$; here $N\ge4$. Together
$$\frac{N^2}{8\pi}\le W_0\le\frac{N^2}4.\tag{2.3}$$
(2.2), (2.3) give (a) for $R\le1$; for $R>1$ (a) is trivial, since $\mu_k\le1$. (d) holds because $v^2\le\frac{4W_0}{3N^2}\le\frac13$ on $[\theta_1,\frac\pi2]$. (b): the hypothesis implies $k\le\frac N{20}$. We have $\theta_1\le\frac\pi2\sin\theta_1\le\frac{\pi k}N\le\frac{\pi R}{20}$ and $\frac1N\le\frac R{40}$. Integrate over $[\theta_1,R]$: $\frac34W_0(R-\theta_1)\le2N^2\int_0^Rv^2+\frac{2W_0}{\sqrt3N}$. So $2N^2\int_0^Rv^2\ge\frac12W_0R$ and $\mu_k(R)\ge2\pi\frac{W_0R}{4N^2}\ge\frac R{16}$.

*(c) for $1\le k\le n$.* Let $\theta_*,\theta_k\in(0,\frac\pi2)$ with $\sin\theta_*=\frac\kappa{2N}$, $\sin\theta_k=\frac\kappa N$. As $\sin2\theta_*\le2\sin\theta_*$, $2\theta_*\le\theta_k$. On $(0,\theta_k)$ $Q<0$ and $v''=|Q|v$; so, if $v>0$ near $0$, $v$ is positive, increasing and convex there. On $(0,\theta_*]$ $|Q|\ge\frac{3\kappa^2}{4\sin^2\theta}\ge\frac{3\kappa^2}{4\theta^2}$. Let $s>1$, $s(s-1)=\frac34\kappa^2$; so $s\ge\frac{\sqrt3}2\kappa\ge\frac34k$. The function $v'\theta^s-v(\theta^s)'$ has the derivative $v''\theta^s-v(\theta^s)''\ge0$ and vanishes at $0+$. So $v\theta^{-s}$ is nondecreasing, and $v(\theta)\le v(\theta_*)(\theta/\theta_*)^s$ for $\theta\le\theta_*$. Moreover $\frac{\theta_k}2v(\theta_*)^2\le\int_{\theta_*}^{\theta_k}v^2$. If $k\le\frac N4$, this is at most $\frac{\theta_k}4$ by (2.2), (2.3); if $k>\frac N4$, it is at most $\frac1{4\pi}$, and $\theta_k\ge\frac\kappa N\ge\frac{\sqrt3}8$. In both cases $v(\theta_*)^2\le1$. Therefore, for $0<\theta\le\theta_*$,
$$\frac1Nu_k(\theta)^2=\frac{v^2}{N\sin\theta}\le\frac\pi{2N\theta}\Bigl(\frac\theta{\theta_*}\Bigr)^{2s}=\frac\pi{2N\theta_*}\Bigl(\frac\theta{\theta_*}\Bigr)^{2s-1}\le\frac4k\Bigl(\frac\theta{\theta_*}\Bigr)^{3k/4},$$
because $\theta_*\ge\frac\kappa{2N}\ge\frac{\sqrt3k}{4N}$ and $2s-1\ge s$. If $\theta\le\frac k{150N}$, then $\frac\theta{\theta_*}\le\frac4{150\sqrt3}<e^{-4}$. This is (c).

*(a) for $k>\frac N4$.* If $R\le\frac1{600}$, then $R\le\frac k{150N}$ and $\mu_k(R)\le\pi R^2\sup_{\theta\le R}u_k^2\le\pi R^2\frac{4N}k\le16\pi R^2\le R$. If $R>\frac1{600}$, use $\mu_k\le1$.

*Case $k=0$.* Now $Q=N^2+\frac1{4\sin^2\theta}$ and $Q'\le0$ on $(0,\frac\pi2]$. So $W$ is nonincreasing and $Z=\frac WQ=v^2+\frac{v'^2}Q$ is nondecreasing there; $v^2\le Z\le Z(\frac\pi2)\le\frac{W_0}{N^2}$, $W\ge W_0$, and $|vv'|\le\frac12\sqrt Q\,Z$. From $\frac1{4\pi}\le\frac\pi2\frac{W_0}{N^2}$ we get $W_0\ge\frac{N^2}{2\pi^2}$. On $[\frac\pi6,\frac\pi2]$ $Q\le N^2+1\le\frac{13}9N^2$, and (2.1) gives $\frac\pi3W_0\le2\cdot\frac{13}9N^2\cdot\frac1{4\pi}+0.41W_0$; so $W_0\le\frac{N^2}2$, $v^2\le\frac12$ and $\mu_0(R)\le\pi R$ for $R\le\frac\pi2$. This is (a) and (d). (b): on $[\frac1N,1]$ $\sin\theta\ge\frac{2\theta}\pi$, so $Q\le1.62N^2$ and $|vv'|\le\frac{0.64W_0}N$. Integrate over $[\frac1N,R]$: $W_0(R-\frac1N)\le3.24N^2\int_0^Rv^2+\frac{1.28W_0}N$, and $\frac1N\le\frac R{20}$; so $\int_0^Rv^2\ge0.27\frac{W_0R}{N^2}\ge\frac{0.27}{2\pi^2}R$ and $\mu_0(R)\ge\frac R{16}$. $\square$

For $1\le m\le n$ let $\Pi_x=\Pi_{x,m}$ be the orthogonal projection of $\mathcal H_n$ onto $\bigoplus_{k\le m}\mathcal H^x_{(k)}$.

> **Lemma 2.** (a) $\int_{B(y,R)}u^2\le600R\int_{\mathbb S^2}u^2$ for $u\in\mathcal H_n$, $y\in\mathbb S^2$, $0<R\le\pi$. If $\frac{20(m+1)}N\le\rho'\le1$, then $\|\Pi_xu\|^2\le\frac{16}{\rho'}\cdot\frac{2n+1}{4\pi}\int_{B(x,\rho')}u^2$ for $u\in\mathcal H_n$.
> (b) If $m\ge450$, then $\mathbb E\sup_{B(x,m/(300N))}(f-\Pi_xf)^2\le Ce^{-2m}$.
> (c) Let $\rho'=\frac{20(m+1)}N\le1$, and let $X\subset B(y,S)$, $0<S\le\pi$, be a finite set with mutual distances at least $s>0$. Then $\bigl\|\sum_{x\in X}\Pi_x\bigr\|\le\frac C{\rho'}\bigl(1+\frac{\rho'}s\bigr)^2(S+\rho')$.

*Proof.* (a) Different $\mathcal H^y_{(k)}$ are orthogonal in $L^2(\mathbb S^2)$ and in $L^2(B(y,R))$. So $\int_{B(y,R)}u^2=\sum_k\mu_k(R)\int u_{(k)}^2$ with the components $u_{(k)}$ of $u$. Use Lemma 1(a), and Lemma 1(b) for $k\le m$.
(b) Let $g=f-\Pi_xf$. For $d(x,z)\le\frac m{150N}$ the variance of $g(z)$ is $\sum_{k>m}\frac{4\pi}Nu_k(d(x,z))^2\le\sum_{k>m}\frac{16\pi}ke^{-3k}\le2e^{-3m}$ by Lemma 1(c). For $u\in\mathcal H_n$ the function $U(y)=|y|^nu(y/|y|)$ is harmonic in $\mathbb R^3$. The mean value property on the ball of radius $\frac1{2n}$ about $z\in\mathbb S^2$ gives $u(z)^2\le Cn^3\int U^2\le Cn^2\int_{B(z,1/n)}u^2$, since $|y|^{2n}\le(1+\frac1{2n})^{2n}\le e$ on this ball. So with $\rho_0=\frac m{300N}$, and since $\frac1n\le\rho_0$ for $m\ge450$, $\sup_{B(x,\rho_0)}g^2\le Cn^2\int_{B(x,2\rho_0)}g^2$. The expectation is at most $Cn^2\rho_0^2e^{-3m}\le Ce^{-2m}$.
(c) Every point is in at most $C(1+\frac{\rho'}s)^2$ of the discs $B(x,\rho')$, $x\in X$. By (a) $\sum_x\|\Pi_xu\|^2\le\frac{16}{\rho'}C(1+\frac{\rho'}s)^2\frac{2n+1}{4\pi}\int_{B(y,S+\rho')}u^2\le\frac C{\rho'}(1+\frac{\rho'}s)^2(S+\rho')\|u\|^2$. $\square$

> **Lemma 3 (variance of averages).** Let $\xi$ be the standard Gaussian vector in a finite-dimensional Euclidean space $H$, $\Pi_1,\dots,\Pi_M$ orthogonal projections, $w_i\ge0$, and $\Phi_i\in L^2$ a function of $\Pi_i\xi$. Then
> $$\operatorname{Var}\Bigl(\sum_iw_i\Phi_i\Bigr)\le\Bigl\|\sum_iw_i\Pi_i\Bigr\|\,\sum_iw_i\operatorname{Var}\Phi_i .$$

*Proof.* Let $Z=\sum_{q\ge0}I_q(h_q)$ be the chaos expansion of $Z\in L^2$, $h_q\in H^{\odot q}$. Then $\mathbb E[Z|\Pi_i\xi]=\sum_qI_q(\Pi_i^{\otimes q}h_q)$. For $q\ge1$ $\Pi_i^{\otimes q}\le\Pi_i\otimes I^{\otimes(q-1)}$ as operators on $H^{\otimes q}$. With $T=\sum_iw_i\Pi_i$ this gives
$$\sum_iw_i\operatorname{Var}\mathbb E[Z|\Pi_i\xi]=\sum_{q\ge1}q!\sum_iw_i\langle\Pi_i^{\otimes q}h_q,h_q\rangle\le\sum_{q\ge1}q!\,\langle(T\otimes I^{\otimes(q-1)})h_q,h_q\rangle\le\|T\|\operatorname{Var}Z .$$
For $Z=\sum_iw_i\Phi_i$ we have $\operatorname{Var}Z=\sum_iw_i\operatorname{Cov}(\Phi_i,\mathbb E[Z|\Pi_i\xi])\le(\sum_iw_i\operatorname{Var}\Phi_i)^{1/2}(\|T\|\operatorname{Var}Z)^{1/2}$. $\square$

## 3. Crossings

For a closed annulus $A$ and a continuous function $g$ on $A$ let $\chi_A(g)=1$ if $\{g>0\}$ crosses $A$, and $\chi_A(g)=0$ otherwise.

> **Lemma 4 (duality).** Let $A=A(x;\rho_1,\rho_2)$, and let $g\in C^1(\mathbb S^2)$ have no zero in $A$ with $\nabla g=0$ and no zero on $\partial A$ with $\partial_Tg=0$. Then $\{g>0\}$ has a circuit in $A$ if and only if $\{g<0\}$ does not cross $A$.

*Proof.* Let $\beta$ be a circuit of $\{g>0\}$ and $\Gamma\subset\{g<0\}\cap A$ connected with points on both circles. Then $B(x,\rho_1)\cup\Gamma\cup(\mathbb S^2\setminus\bar B(x,\rho_2))$ is connected and disjoint from $\beta$. This contradicts the separation.
Suppose now that $\{g<0\}$ does not cross. By the hypothesis every zero $z\in A$ of $g$ has arbitrarily small neighbourhoods $O$ in $A$ such that $O\cap\{g<0\}$ is connected and not empty, its closure contains $O\cap\{g=0\}$, and it meets the boundary circle of $z$ if $z\in\partial A$ (there $\{g=0\}$ crosses the circle transversally). So $\{g<0\}\cap A$ has finitely many components $\Gamma_i$; their closures are pairwise disjoint and cover $\{g\le0\}\cap A$; and if $\bar\Gamma_i$ meets a boundary circle, then $\Gamma_i$ meets it. Let $M=\bar B(x,\rho_1)\cup(\{g\le0\}\cap A)$, and let $K_0$ be the component of $M$ that contains $\bar B(x,\rho_1)$. It is the union of $\bar B(x,\rho_1)$ and of those $\bar\Gamma_i$ that meet $\partial B(x,\rho_1)$. For these $\Gamma_i$ meets $\partial B(x,\rho_1)$, hence not $\partial B(x,\rho_2)$; so $K_0\subset B(x,\rho_2)$. By Zoretti's theorem (Whyburn, *Analytic Topology*, p. 109: if $K_0$ is a component of a compact plane set $M$ and $\epsilon>0$, there is a simple closed curve $\beta$ that encloses $K_0$, does not meet $M$, and lies in the $\epsilon$-neighbourhood of $K_0$) there is such a $\beta\subset B(x,\rho_2)$. It lies in $\{g>0\}\cap A$ and encloses $\bar B(x,\rho_1)$. $\square$

> **Lemma 5 (stability).** Let $A=A(x;\rho_1,\rho_2)$, $\frac1n\le\rho_1<\rho_2\le\frac\pi2$, $0<\tau\le1$, and let $\tilde f$ be a random continuous function. Then $\mathbb P(\chi_A(f)\ne\chi_A(\tilde f))\le C(n\rho_2)^2\tau+\mathbb P(\sup_A|f-\tilde f|\ge\tau)$. The same holds for $-f$, $-\tilde f$.

*Proof.* If $\sup_A|f-\tilde f|<\tau$, then $\chi_A(f)$ and $\chi_A(\tilde f)$ both lie between $\chi_A(f-\tau)$ and $\chi_A(f+\tau)$. So it suffices that $\mathbb P(\chi_A(f-\tau)\ne\chi_A(f+\tau))\le C(n\rho_2)^2\tau$.
*(i)* Suppose that $f$ has no critical point in $A$ with a value in $[-\tau,\tau]$, and that $f|_{\partial A}$ has no critical point with a value in $[-\tau,\tau]$. We show that then $\chi_A(f-\tau)=\chi_A(f+\tau)$. The compact set $F=\{|f|\le\tau\}\cap A$ has a neighbourhood in $A$ with a $C^1$ vector field $X_0$ that is tangent to $\partial A$ on $\partial A$ and satisfies $X_0f=1$: near an interior point take $\nabla f/|\nabla f|^2$, near a point of $\partial A$ take $\partial_T/\partial_Tf$, and glue with a partition of unity. Let $X=\beta X_0$ with a $C^1$ function $0\le\beta\le1$ supported in this neighbourhood, $\beta=1$ on $F$. The flow $\psi_t$ of $X$ maps $A$ and each of its boundary circles onto itself; $f$ does not decrease along the flow and grows with speed one while $|f|\le\tau$. So $\psi_{2\tau}$ maps $\{f>-\tau\}\cap A$ into $\{f>\tau\}\cap A$, and a connected set that meets both circles goes to such a set.
*(ii)* By the Kac–Rice formula (Azaïs–Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Theorem 6.4 and Proposition 6.5) the mean number of critical points of $f$ in $A$ with a value in $[-\tau,\tau]$ is
$$\int_A\int_{-\tau}^\tau\mathbb E\bigl[|\det\nabla^2f(z)|\,\big|\,f(z)=t,\nabla f(z)=0\bigr]\,p_z(t,0)\,dt\,dz\le C(n\rho_2)^2\tau,$$
since the density $p_z(t,0)$ of $(f(z),\nabla f(z))$ is at most $Cn^{-2}$, and the conditional mean is at most $Cn^4$: conditional variances are not larger than variances, and the conditional mean of $\nabla^2f(z)$ is $t\,\mathbb E[f\nabla^2f](z)$, of size $\le Cn^2$. On a circle of radius $\rho_i\ge\frac1n$, $\partial_T^2f$ is a second derivative plus the geodesic curvature $\cot\rho_i\le n$ times a first derivative, so its variance is $\le Cn^4$; the density of $(f,\partial_Tf)$ at $(t,0)$ is $\le Cn^{-1}$. So the mean number of critical points of $f|_{\partial A}$ with a value in $[-\tau,\tau]$ is at most $C\rho_2n\tau$. $\square$

> **Proposition L (local functionals).** There is an absolute constant $C_0$ with the following property. Let $C_0\le n\rho$, $\rho\le\frac1{C_0}$, $m=\lceil450n\rho\rceil$, $\Pi_x=\Pi_{x,m}$. For $x\in\mathbb S^2$ let $\Psi_x\in[-1,1]$ be a function of $q$ indicators $\chi_{A_i}(\pm f)$, where the annuli $A_i$ (with any centres) lie in $\bar B(x,\rho)$ and have inner radii at least $\frac1n$. Let $\tilde\Psi_x$ be the same function of the indicators $\chi_{A_i}(\pm\Pi_xf)$. Then
> (a) $\mathbb P(\Psi_x\ne\tilde\Psi_x)\le C_0\,q\,e^{-n\rho}$;
> (b) if $X\subset B(y,S)$ is finite with mutual distances at least $\frac\rho3$ and $\rho\le S\le\pi$, then $\bigl\|\frac1{|X|}\sum_{x\in X}\Pi_x\bigr\|\le\frac{C_0S}{\rho|X|}$ and
> $$\operatorname{Var}\Bigl(\frac1{|X|}\sum_{x\in X}\tilde\Psi_x\Bigr)\le\frac{C_0S}{\rho|X|}\max_{x\in X}\operatorname{Var}\tilde\Psi_x .$$

*Proof.* If $C_0$ is large, then $450\le m\le n$, and $\rho\le\frac m{300N}$ because $\frac nN\ge\frac23$. (a) Lemma 5 with $\tau=e^{-m/2}$ and $\tilde f=\Pi_xf$, and $\mathbb P(\sup_{B(x,\rho)}|f-\Pi_xf|\ge\tau)\le Ce^{-m}$ (Lemma 2(b)); the outer radii of the $A_i$ are at most $\rho$, and $(n\rho)^2e^{-m/2}\le Ce^{-n\rho}$. (b) $\tilde\Psi_x$ is a function of $\Pi_xf$. Use Lemma 3 and Lemma 2(c) with $\rho'=\frac{20(m+1)}N$; here $\rho\le\rho'\le C\rho\le1$. $\square$

## 3a. Proposition 6

Write $\Pi_z=P_M^z$ and $\Pi_z'=P_{M'}^z$. The remark before (a) is Lemma 2(b): if $M\ge450$, then $f_n-P_M^of_n$ is $O(e^{-M/2})$ on $B(o,\frac M{300N})$ with probability at least $1-Ce^{-M}$.

**(a)** Let $T=\frac1{4\pi}\int\Pi_z\,dz$. The first part of the proof of Lemma 3, with the measure $\frac{dz}{4\pi}$ in place of the weights, gives $\frac1{4\pi}\int\operatorname{Var}\mathbb E[\mathcal O|\Pi_zf]\,dz\le\|T\|\operatorname{Var}\mathcal O$. $T$ is symmetric and commutes with all rotations, so its eigenspaces are invariant; as $\mathcal H_n$ is irreducible, $T=\tau I$. The trace gives $\tau=\frac{2M+1}{2n+1}$. $\square$

**(b)** Let $g_\alpha$ be the rotation about $o$ by the angle $\alpha$. It acts on $\mathcal H_n$ as an isometry $U_\alpha$; $U_\alpha f\sim f$, $\Pi'_{g_\alpha z}=U_\alpha\Pi_z'U_\alpha^{-1}$ and $\mathcal G(U_\alpha f)=\mathcal G(f)$. So $V:=\operatorname{Var}\mathbb E[\mathcal G|\Pi'_{g_\alpha z}f]$ does not depend on $\alpha$. Let $\mathcal G=\sum_qI_q(h_q)$ be the chaos expansion. Since $\mathcal G$ is a function of $\Pi_of$, $h_q\in(\Pi_o\mathcal H_n)^{\otimes q}$. As in Lemma 3, with $\bar T=\frac1{2\pi}\int_0^{2\pi}\Pi'_{g_\alpha z}\,d\alpha$,
$$V=\frac1{2\pi}\int_0^{2\pi}\operatorname{Var}\mathbb E[\mathcal G|\Pi'_{g_\alpha z}f]\,d\alpha\le\sum_{q\ge1}q!\,\langle(\bar T\otimes I^{\otimes(q-1)})h_q,h_q\rangle .$$
$\bar T$ is symmetric and commutes with the rotations about $o$. The spaces $\mathcal H^o_{(k)}$ are pairwise inequivalent representations of the group of these rotations, and a symmetric operator on the plane $\mathcal H^o_{(k)}$, $k\ge1$, that commutes with the rotations of this plane is a multiple of the identity. So $\bar T=\tau_kI$ on $\mathcal H^o_{(k)}$, and $V\le\max_{k\le M}\tau_k\operatorname{Var}\mathcal G$.
*Bound for $\tau_k$, $k\le M$.* Let $e\in\mathcal H^o_{(k)}$, $\|e\|=1$. Then $\frac{2n+1}{4\pi}e^2\le2u_k^2$, with $u_k$ as in Section 2 for the pole $o$. Let $\rho'=\frac{20(M'+1)}N$. If the constant $C$ in the hypothesis is large, then $\rho'\le\frac d2\le1$, and on every disc $B(g_\alpha z,\rho')$ the distance $\theta$ from $o$ lies in $[\frac d2,\frac32]$, so $\sin\theta\ge\frac d\pi\ge\frac{2M}N$; also $M\le\frac N4$. By Lemma 1(d) $u_k^2\le\frac\pi{2d}$ there. With Lemma 2(a)
$$\tau_k=\langle\bar Te,e\rangle=\frac1{2\pi}\int_0^{2\pi}\|\Pi'_{g_\alpha z}e\|^2d\alpha\le\max_\alpha\frac{16}{\rho'}\int_{B(g_\alpha z,\rho')}2u_k^2\le\frac{16}{\rho'}\cdot\frac\pi d\cdot\pi\rho'^2\le C\frac{M'}{nd}.$$
This proves the first inequality. If $\mathcal H$ is a function of $\Pi_z'f$, then $\operatorname{Cov}(\mathcal G,\mathcal H)=\operatorname{Cov}(\mathbb E[\mathcal G|\Pi_z'f],\mathcal H)$, and the second one follows from the Cauchy–Schwarz inequality. $\square$

*The invariance matters:* without it $\|\Pi_z'\Pi_o\|^2$ takes the place of $\max\tau_k$, and this is close to $1$ if $MM'$ is a large multiple of $nd$ (a beam through both discs; not proved here, see the test in Section 11).

## 4. If all components are small, one sign dominates

> **Lemma 7.** Let $\lambda\ge10$, $\lambda r\le1$, and let $g\in C^1(\mathbb S^2)$ have the regular value $0$. Suppose that all components of $\{g=0\}$ that meet $V=B(y,\lambda r)$ have diameter less than $r$. Then there is a sign $\sigma_0=\pm1$ such that for every $x\in B(y,\frac\lambda2r)$ the set $\{\sigma_0g>0\}$ crosses $A(x;r,3r)$ and $\{\sigma_0g<0\}$ does not.

*Proof.* *The discs.* Let $\gamma$ be a component of $\{g=0\}$ that meets $V$. For $z\in\gamma$ the set $\mathbb S^2\setminus B(z,r)$ is connected and disjoint from $\gamma$, so it lies in one component of $\mathbb S^2\setminus\gamma$; this component is the same for all $z\in\gamma$, since any two of these sets intersect. Let $D_\gamma$ be the complement of this component. It is a closed topological disc with boundary $\gamma$, and $D_\gamma\subset B(z,r)$ for all $z\in\gamma$. If $w\in D_\gamma$, then $\gamma\subset B(w,r)$; the connected set $\mathbb S^2\setminus B(w,r)$ is disjoint from $\gamma$ and contains points outside $D_\gamma$ (the antipode of a point of $\gamma$), so $D_\gamma\subset B(w,r)$. Hence
$$D_\gamma\subset B(w,r)\ \text{ for every }w\in D_\gamma,\qquad\operatorname{diam}D_\gamma<r .\tag{4.1}$$
Two such discs have disjoint boundaries, and they do not cover the sphere; so they are disjoint or one contains the other. Let $D_1,\dots,D_q$ be the maximal ones. They are pairwise disjoint, and $\{g=0\}\cap V\subset\bigcup D_j$.
*Paths.* Let $p_1,p_2\in B(y,(\lambda-1)r)\setminus\bigcup D_j$. *There is a path from $p_1$ to $p_2$ in $V\setminus\bigcup D_j$.* The geodesic segment $G$ from $p_1$ to $p_2$ lies in the convex disc $B(y,(\lambda-1)r)$. By (4.1) every $D_j$ that meets $G$ lies in $V$. Follow $G$; when it enters some $D_j$, go along $\partial D_j$ to the last point of $G$ in $D_j$ and continue from there. After finitely many steps we reach $p_2$. The path lies in $V$ and avoids the interiors of all $D_j$; push it slightly off the curves $\partial D_j$.
So $g$ has the same sign $\sigma_0$ at all points of $B(y,(\lambda-1)r)\setminus\bigcup D_j$ and along these paths.
*Crossings.* Let $x\in B(y,\frac\lambda2r)$. Then $\bar B(x,3r)\subset B(y,(\lambda-1)r)$. A connected set that is covered by the disjoint closed sets $D_j$ lies in one of them and has diameter less than $r$. The circles $\partial B(x,r)$, $\partial B(x,3r)$ have diameter at least $2r$, so each of them contains a point outside $\bigcup D_j$. A path as above between these points lies in $\{\sigma_0g>0\}$ and contains a crossing of $A(x;r,3r)$. A component of $\{\sigma_0g<0\}\cap A(x;r,3r)$ that meets both circles would be connected, contained in $\bigcup D_j$, and of diameter at least $2r$; so there is none. $\square$

## 5. Theorem 3

For $r>0$ and $x\in\mathbb S^2$ let
$$\sigma_r(x)=\chi_{A(x;r,3r)}(f)-\chi_{A(x;r,3r)}(-f)\in\{-1,0,1\}.$$
As $f\sim-f$, $\mathbb E\sigma_r(x)=0$. Let $\lambda\ge10$, $nr\ge C$, $\lambda r\le\frac1C$, and let $X$ be a maximal subset of $B(y,\frac\lambda2r)$ with mutual distances at least $r$. The discs $\bar B(x,r)$, $x\in X$, cover $B(y,\frac\lambda2r)$, so $|X|\ge c\lambda^2$. Put $\bar\sigma=\frac1{|X|}\sum_{x\in X}\sigma_r(x)$. Apply Proposition L with $\rho=3r$, $S=\frac\lambda2r$, $q=2$. The corresponding average $\bar{\tilde\sigma}$ for $\Pi_xf$ also has mean $0$, $\operatorname{Var}\bar{\tilde\sigma}\le\frac{C\lambda r}{r\lambda^2}=\frac C\lambda$, and $\mathbb E|\bar\sigma-\bar{\tilde\sigma}|^2\le\max_x\mathbb E|\sigma_r(x)-\tilde\sigma_r(x)|^2\le Ce^{-3nr}$. So
$$\mathbb E\bar\sigma^2\le C\Bigl(\frac1\lambda+e^{-nr}\Bigr).\tag{5.1}$$

**(a)** For $\lambda<10$ there is nothing to prove. For $\lambda\ge10$: if $B(y,\lambda r)$ meets no nodal component of diameter at least $r$, then $|\bar\sigma|=1$ by Lemma 7. By (5.1) and Chebyshev's inequality this has probability at most $C(\frac1\lambda+e^{-nr})$.

**(b)** Take $\lambda=\frac1{Cr}$ in (a).
*Even $n$.* Then $f(-z)=f(z)$, and with $\gamma$ also $-\gamma$ is a nodal component, of the same diameter. We show $-\gamma\ne\gamma$. Suppose $-\gamma=\gamma$. The antipodal map permutes the two components of $\mathbb S^2\setminus\gamma$. It cannot map one of them onto itself, because then it would have a fixed point in its closure, a closed disc (Brouwer). So it exchanges them. But $f$ has opposite signs on the two sides of $\gamma$, which contradicts $f(-z)=f(z)$. So $N_n[r,\infty)$ is even, and it is at least $2$ if it is not $0$.
*Odd $n$.* Then $f(-z)=-f(z)$, and there is always a nodal component $\gamma=-\gamma$; its diameter is $\pi$. (The nodal domains and the nodal components are the vertices and edges of a finite tree. The antipodal map acts on it and fixes no vertex, since it changes the sign of $f$; so it exchanges the ends of an edge.) So for odd $n$ (b) says nothing new.

**(d)** Let $\lambda_0\ge10$ be an absolute constant, fix a maximal subset $X_0$ of $B(x_0,\frac{\lambda_0}2r)$ with mutual distances at least $r$, and let $X_x$ be a rotated copy of $X_0$ in $B(x,\frac{\lambda_0}2r)$. Let $J(x)=1$ if $|\sum_{z\in X_x}\sigma_r(z)|<|X_x|$, and $J(x)=0$ otherwise. By (5.1) $\mathbb P(J(x)=0)\le\frac14$ if $\lambda_0$ and $nr$ are large.
*If $J(x)=1$, there is an arc of a nodal component of diameter at least $r$ that lies in $B(x,(\lambda_0+1)r)$ and whose end points have distance $r$.* By Lemma 7 $B(x,\lambda_0r)$ contains a point $w$ of a nodal component $\gamma$ with $\operatorname{diam}\gamma\ge r$. If $\gamma\subset B(x,(\lambda_0+1)r)$, take $a,b\in\gamma$ with $d(a,b)\ge r$ and follow $\gamma$ from $a$ towards $b$ up to the first point at distance $r$ from $a$. Otherwise follow $\gamma$ from $w$ up to the first point at distance $r$ from $w$; it exists, since $\gamma$ leaves $B(x,(\lambda_0+1)r)\supset\bar B(w,r)$.
Let $x_1,\dots,x_M$ be a maximal set with mutual distances at least $2(\lambda_0+1)r$; so $M\ge cr^{-2}$, and the discs $B(x_i,(\lambda_0+1)r)$ are disjoint. Hence the nodal components of diameter at least $r$ contain at least $\sum_iJ(x_i)$ disjoint arcs of this kind. $J(x)$ is a function of a bounded number of crossing indicators for annuli in $\bar B(x,(\frac{\lambda_0}2+3)r)$. Proposition L with $\rho=(\frac{\lambda_0}2+3)r$, $S=\pi$ gives $\operatorname{Var}(\frac1M\sum_iJ(x_i))\le C(\frac1{rM}+e^{-nr})\le C(r+e^{-nr})$. The mean is at least $\frac34$. So $\sum_iJ(x_i)\ge\frac M2\ge cr^{-2}$ with probability at least $1-C(r+e^{-nr})$.

**(c)** An arc whose end points have distance $r$ has length at least $r$. So (d) gives $\mathcal L_n(r)\ge\frac cr$ with probability at least $1-C(r+e^{-nr})$, and this probability is at least $\frac12$ if $r\le\frac1C$, $nr\ge C$; so $\mathbb E\mathcal L_n(r)\ge\frac c{2r}$. The last sentence of (c) is the case $r=n^{-\alpha}$. $\square$

## 6. Theorem 1

We prove a little more: *$K>1$ is enough, and $\frac{\eta r}{CK}$ can be replaced by $\frac{\eta r}C$ if $nr\ge\frac C\eta\log\frac2\eta$.*

Let $p_n(r,Kr)\ge\eta$, $\rho_0=\frac{\eta r}{C_1}$ and $\lambda=\frac r{\rho_0}=\frac{C_1}\eta$ with a large absolute $C_1$. For $x\in\mathbb S^2$ let $X_x\subset B(x,\frac r2)$ be a maximal set with mutual distances at least $\rho_0$ (rotated copies of one set), so $|X_x|\le C\eta^{-2}$, and let
- $I(x)=1$ if $\{f>0\}$ has a circuit in $A(x;r,Kr)$; almost surely $I(x)=1-\chi_{A(x;r,Kr)}(-f)$ (Lemma 4);
- $J(x)=1$ if $|\sum_{z\in X_x}\sigma_{\rho_0}(z)|<|X_x|$;
- $G(x)=I(x)J(x)$.

By (5.1), for the scale $\rho_0$, $\mathbb P(J(x)=0)\le C(\frac\eta{C_1}+e^{-n\rho_0})\le\frac\eta8$, if $C_1$ is large and $n\rho_0\ge C\log\frac2\eta$. So
$$\mathbb P(G(x)=1)\ge\tfrac78\eta .\tag{6.1}$$
*If $G(x)=1$, there is a nodal component in $B(x,Kr)$ with a diameter in $[\rho_0,2Kr]$.* By Lemma 7, applied with $\rho_0$ in place of $r$, $B(x,r)$ meets a nodal component $\gamma$ with $\operatorname{diam}\gamma\ge\rho_0$. It does not meet the circuit $\beta\subset\{f>0\}$, and $\beta$ separates $B(x,r)$ from $\mathbb S^2\setminus\bar B(x,Kr)$; so $\gamma$ lies in the component of $\mathbb S^2\setminus\beta$ that contains $B(x,r)$, and this component is contained in $B(x,Kr)$ (its closure is a disc in $\bar B(x,Kr)$, and it is open).

Let $x_1,\dots,x_M$ be a maximal set with mutual distances at least $2Kr$. The discs $B(x_i,2Kr)$ cover the sphere, and their areas are at most $\pi(2Kr)^2$; so $M\ge\frac1{K^2r^2}$. The discs $B(x_i,Kr)$ are disjoint. Hence
$$N_n[\rho_0,2Kr]\ge\sum_iG(x_i),\qquad\mathbb E\,N_n[\rho_0,2Kr]\ge\tfrac78\eta M\ge\frac{7\eta}{8K^2}r^{-2}.\tag{6.2}$$

*Probability.* $G(x)$ is a function of $q\le C\eta^{-2}$ crossing indicators for annuli in $\bar B(x,Kr)$. Let $\tilde G(x)$ be the same function for $\Pi_xf$ (Proposition L, $\rho=Kr$). As $\eta^{-1}\le nr$, $\mathbb P(G(x)\ne\tilde G(x))\le C\eta^{-2}e^{-nKr}\le Ce^{-nKr/2}$. By rotation invariance $\tilde p=\mathbb P(\tilde G(x)=1)$ does not depend on $x$, and $\tilde p\ge\frac{13}{16}\eta$ by (6.1), since $Ce^{-nKr/2}\le\frac\eta{16}$. By Proposition L(b) with $S=\pi$, $\operatorname{Var}(\frac1M\sum_i\tilde G(x_i))\le\frac C{KrM}\tilde p\le CKr\tilde p$. So by Chebyshev's inequality
$$\mathbb P\Bigl(\frac1M\sum_i\tilde G(x_i)<\tfrac{12}{13}\tilde p\Bigr)\le\frac{CKr}{\tilde p}\le\frac{CKr}\eta,\qquad\mathbb P\Bigl(\frac1M\sum_i|G(x_i)-\tilde G(x_i)|>\tfrac\eta4\Bigr)\le\frac C\eta e^{-nKr/2}.$$
Outside these events $\frac1M\sum_iG(x_i)\ge\frac{12}{13}\cdot\frac{13}{16}\eta-\frac14\eta=\frac12\eta$, and $N_n[\rho_0,2Kr]\ge\frac12\eta M\ge\frac\eta{2K^2}r^{-2}$. As $[\rho_0,2Kr]\subset[\frac{\eta r}{CK},2Kr]$, this is Theorem 1. $\square$

## 7. Theorem 2

Let $x_1,\dots,x_m$ be equally spaced points of the circle $\partial B(x,(K+1)r)$, $x_{m+1}=x_1$. Its length is at most $2\pi(K+1)r$, so $d(x_j,x_{j+1})\le r$. Moreover $\bar B(x_j,Kr)\subset\mathbb A:=A(x;r,(2K+1)r)$.

> **Claim.** Almost surely at least one of the following $1+2m$ events occurs: (i) $\{f>0\}$ has a circuit in $\mathbb A$; (ii$_j$) $\{f<0\}$ has a circuit in $A(x_j;r,Kr)$; (iii$_j$) at least two components of $\{f>0\}\cap A(x_j;2r,(K-1)r)$ meet both boundary circles, $1\le j\le m$.

*The theorem follows.* The probability of (i) is $p:=p_n(r,(2K+1)r)$. A circuit in $A(x_j;r,Kr)$ is a circuit in $A(x_j;r,(2K+1)r)$; so (ii$_j$) has probability at most $p$. (iii$_j$) has probability $a:=a_n(2r,(K-1)r)$. So $1\le p+mp+ma$.

*Proof of the claim.* Suppose that no (ii$_j$) and no (iii$_j$) occurs. By Lemma 4 (for $-f$) $\{f>0\}$ crosses $A(x_j;r,Kr)$. Let $\beta_j$ be a path in $\{f>0\}\cap A(x_j;r,Kr)$ from $\partial B(x_j,r)$ to $\partial B(x_j,Kr)$. Both $\beta_j$ and $\beta_{j+1}$ cross $A_j':=A(x_j;2r,(K-1)r)$: the end points of $\beta_{j+1}$ have the distances $r$ and $Kr$ from $x_{j+1}$, hence distances at most $2r$ and at least $(K-1)r$ from $x_j$, and $2r<(K-1)r$. Since (iii$_j$) does not occur, the two crossings belong to the same component of $\{f>0\}\cap A_j'$. Fix $q_j\in\beta_j$. So there is a path $\pi_j$ from $q_j$ to $q_{j+1}$ in $\{f>0\}\cap Y_j$, $Y_j=\bar B(x_j,Kr)\cup\bar B(x_{j+1},Kr)$. The closed path $\pi=\pi_1\pi_2\cdots\pi_m$ lies in $\{f>0\}\cap\mathbb A$.
*Winding number.* $Y_j$ is a union of two convex discs with a common point, so it is simply connected; it contains neither $x$ nor $-x$. So in $\mathbb S^2\setminus\{x,-x\}$ the path $\pi_j$ is homotopic, with fixed end points, to the path $q_j\to x_j\to x_{j+1}\to q_{j+1}$ along geodesic segments. Hence $\pi$ is freely homotopic to the closed polygon $x_1x_2\cdots x_mx_1$, whose winding number about $x$ is one.
*From $\pi$ to a circuit.* A small radial contraction towards $\partial B(x,(K+1)r)$ moves $\pi$ into the open set $O=\{f>0\}\cap\operatorname{int}\mathbb A$. Replace it by a closed polygonal path in $O$ with finitely many simple self-intersections and the same winding number. It is a union of finitely many simple closed polygons, and their winding numbers add up to one. So one of them separates $x$ from $-x$; it is contained in $\operatorname{int}\mathbb A$, so it is a circuit of $\{f>0\}$ in $\mathbb A$. This is (i). $\square$

*Second part.* If $a\le\frac{1-\delta}m$, then $p\ge\eta:=\frac\delta{1+m}\ge\frac\delta{CK}$. Apply Theorem 1 with $K'=2K+1$ and this $\eta$. Its hypotheses hold, since $\frac{K'}\eta\log\frac2\eta\le C\frac{K^2}\delta\log\frac{2K}\delta$. Its conclusion is $\mathbb E\,N_n[\frac{\eta r}{CK'},2K'r]\ge\frac\eta{2K'^2}r^{-2}$, and $\frac\eta{K'}\ge\frac\delta{CK^2}$, $2K'\le CK$, $\frac\eta{K'^2}\ge\frac\delta{CK^3}$. $\square$

## 8. Corollary 4

**(a)** Let $\delta>0$, and let $\varepsilon>0$ be small in terms of $\delta$ and $\alpha$. *First alternative:* Theorem 1 with $r=n^{-\alpha}$, $K=n^\varepsilon$, $\eta=n^{-\varepsilon}$. The hypotheses are $n^{-\alpha+\varepsilon}\le\frac1C$ and $n^{1-\alpha}\ge Cn^{2\varepsilon}\log(2n^\varepsilon)$; they hold for large $n$ if $\varepsilon<\alpha$, $2\varepsilon<1-\alpha$. The conclusion is $\mathbb E\,N_n[\frac1Cn^{-\alpha-2\varepsilon},2n^{-\alpha+\varepsilon}]\ge\frac12n^{2\alpha-3\varepsilon}$. *Second alternative:* Theorem 2 with $n^{-\varepsilon}$ in place of $\delta$ and $3<K\le n^\varepsilon$. The hypotheses hold if $\varepsilon<\alpha$, $3\varepsilon<1-\alpha$, and the conclusion is $\mathbb E\,N_n[\frac1Cn^{-\alpha-3\varepsilon},Cn^{-\alpha+\varepsilon}]\ge\frac1Cn^{2\alpha-4\varepsilon}$. Take $\varepsilon<\frac\delta4$. The statement for fixed $K$, $\eta$ is Theorem 1. (For $1<K<2$ use the remark at the beginning of Section 6.)

**(b)** Let $C_2$ be the constant of Theorem 1, $\eta=p_n(r,Kr)$, and suppose that $\eta>CK\frac{n^{-\alpha}}r$ with $C\ge C_2$. Then $\frac{\eta r}{C_2K}\ge n^{-\alpha}$, $\frac K\eta<\frac{rn^\alpha}C$ and $\frac2\eta\le n^\alpha$. So $C_2\frac K\eta\log\frac2\eta\le rn^\alpha\log n\le nr$ for $n\ge n_0(\alpha)$, and Theorem 1 gives $B\ge\mathbb E\,N_n[n^{-\alpha},\infty)\ge\frac\eta{2K^2}r^{-2}$, that is, $\eta\le2BK^2r^2$. This is the claim.
If $\mathbb E\,N_n[n^{-\alpha},\infty)$ does not tend to infinity, it is at most some $B$ along a sequence of degrees. For $r\in[n^{-\alpha+\varepsilon},n^{-\varepsilon}]$ the bound is $CK\max(BKn^{-2\varepsilon},n^{-\varepsilon})=O(n^{-\varepsilon})$. By Lemma 4 $\{f_n>0\}$ does not cross $A(x;r,Kr)$ exactly if $\{f_n<0\}$ has a circuit there, up to a null set; this has probability $p_n(r,Kr)$. The bound for $a_n$ is the first part of Theorem 2, $m\,a_n(2r,(K-1)r)\ge1-(1+m)\,p_n(r,(2K+1)r)$, with the bound just proved for $2K+1$ in place of $K$. $\square$

## 9. Proposition 5

It suffices to prove the bound for $R_0\le R\le c_0n$ with absolute constants $R_0$, $c_0$. For $1\le R<R_0$ use $N_n[\frac Rn,\infty)\ge N_n[\frac{R_0}n,\infty)$ and change the constants; take $c\le c_0/R_0$ in the statement.

*The zonal function.* Let $z_x=P_n(\cos d(x,\cdot))$ and let $v=(\frac N{2\pi}\sin\theta)^{1/2}P_n(\cos\theta)$, that is, the function $v$ in the proof of Lemma 1 for $k=0$. As $Q>N^2$, by Sturm's comparison theorem $v$ has a zero in every open interval of length $\frac\pi N$ in $(0,\frac\pi2)$. So $[\frac RN,\frac{R+4\pi}N]$ contains at least four zeros. Between two consecutive zeros $|v|$ has a maximum; there $v'=0$ and $v^2=\frac WQ\ge\frac{W_0}Q\ge\frac{N^2}{2\pi^2\cdot1.62N^2}\ge\frac1{40}$, and the signs alternate. So there are $t_1<t_2$ in $[\frac RN,\frac{R+4\pi}N]$ with $v(t_1)\ge\frac17$, $v(t_2)\le-\frac17$. Since $Nt_i\le2R$ for $R\ge R_0$, $P_n(\cos t_1)\ge\frac{c_1}{\sqrt R}$ and $P_n(\cos t_2)\le-\frac{c_1}{\sqrt R}$.

*Shift.* Let $A\ge1$ be a large absolute constant, $h=A\sqrt R\,z_x$, so $\|h\|^2=A^2R$, and let $S=\{u\in\mathcal H_n:|u|<c_1A\text{ on }\partial B(x,t_1)\cup\partial B(x,t_2)\}$. As $S=-S$, the Cameron–Martin formula gives
$$\mathbb P(f\in h+S)=e^{-\|h\|^2/2}\,\mathbb E\bigl[e^{-\langle h,f\rangle}\mathbf 1_S(f)\bigr]=e^{-\|h\|^2/2}\,\mathbb E\bigl[\cosh\langle h,f\rangle\,\mathbf 1_S(f)\bigr]\ge e^{-A^2R/2}\,\mathbb P(f\in S).$$
If $f\in h+S$, then $f>0$ on $\partial B(x,t_1)$ and $f<0$ on $\partial B(x,t_2)$. Let $\Omega$ be the component of $\{f>0\}$ that contains $\partial B(x,t_1)$; so $\bar\Omega\subset B(x,t_2)$. The boundary of the component of $\mathbb S^2\setminus\bar\Omega$ that contains $\partial B(x,t_2)$ is one nodal component $\gamma$ (almost surely $0$ is a regular value). It separates $\partial B(x,t_1)$ from $\partial B(x,t_2)$ and does not meet them; so $\gamma\subset A(x;t_1,t_2)$. Each of the two halves, from $x$ to $-x$, of a great circle through $x$ meets $\gamma$. So $\operatorname{diam}\gamma\ge2t_1\ge\frac{2R}N\ge\frac Rn$.

*Probability of $S$.* Let $m=\lceil900R\rceil$ and $\Pi=\Pi_{x,m}$; $m\le n$ if $c_0$ is small. Then $t_2\le\frac{2R}N<\frac m{300N}$. $\Pi f$ and $f-\Pi f$ are independent, and by Lemma 2(b) $|f-\Pi f|\le\frac{c_1A}2$ on the two circles with probability at least $\frac12$, if $A$ is large. On a circle $\partial B(x,t_i)$ $\Pi f$ is a trigonometric polynomial $T(\phi)$ of degree at most $m$. By Bernstein's inequality $\|T'\|_\infty\le m\|T\|_\infty$, so $\|T\|_\infty\le2\max_j|T(\phi_j)|$ for points $\phi_j$ with distances at most $\frac1m$; $\lceil2\pi m\rceil$ points are enough. The variance of $\Pi f$ at a point is at most one. By the inequality of Šidák (1967), $\mathbb P(\max_j|\zeta_j|<a)\ge\prod_j\mathbb P(|\zeta_j|<a)$ for every centred Gaussian vector $(\zeta_j)$. So
$$\mathbb P(f\in S)\ge\tfrac12\,\mathbb P\bigl(\max_j|\Pi f(y_j)|<\tfrac{c_1A}4\bigr)\ge\tfrac12\bigl(1-2e^{-c_1^2A^2/32}\bigr)^{CR}\ge e^{-CR}.$$

*Conclusion.* The annulus $A(x;t_1,t_2)$ contains a nodal component of diameter at least $\frac Rn$ with probability at least $e^{-CR}$. Take a maximal set of points with mutual distances at least $2t_2+\frac1n$; it has at least $c(\frac nR)^2$ elements, and the annuli are disjoint. This gives $\mathbb E\,N_n[\frac Rn,\infty)\ge c(\frac nR)^2e^{-CR}$. For $R=c_\varepsilon\log n$ the right side is at least $n^{2-\varepsilon}$ if $Cc_\varepsilon<\varepsilon$ and $n$ is large. $\square$

## 10. Addition: exponential bounds

In place of Lemma 3 one can use exponential moments. This gives better error terms in Theorems 1 and 3 and a better bound in Corollary 4(b).

> **Lemma 8.** Let $\xi$ be the standard Gaussian vector in a finite-dimensional Euclidean space $H$, $\Pi_1,\dots,\Pi_M$ orthogonal projections, $\Lambda>0$, $\Lambda\ge\|\sum_i\Pi_i\|$, and let $\varphi_i\ge0$ be Borel functions of $\Pi_i\xi$. Then $\mathbb E\prod_i\varphi_i^{1/\Lambda}\le\prod_i(\mathbb E\varphi_i)^{1/\Lambda}$.

This is a case of the geometric Brascamp–Lieb inequality; here is the usual short proof. *Proof.* By truncation and convolution with a small Gaussian we may assume that $\varphi_i$ is smooth with bounded derivatives and lies between two positive constants. Let $B_t$, $0\le t\le1$, be the Brownian motion in $H$, $u_i(t,x)=\log\mathbb E\varphi_i(\Pi_i(x+B_{1-t}))$, $w=\frac1\Lambda$. Then $\partial_tu_i+\frac12\Delta u_i+\frac12|\nabla u_i|^2=0$ and $\nabla u_i=\Pi_i\nabla u_i$. By Itô's formula $D_t=\exp(w\sum_iu_i(t,B_t))$ satisfies
$$dD_t=D_t\Bigl(a\cdot dB_t+\tfrac12\bigl(|a|^2-w\sum_i|\nabla u_i|^2\bigr)dt\Bigr),\qquad a=w\sum_i\nabla u_i .$$
For every $b\in H$ $\langle a,b\rangle=w\sum_i\langle\nabla u_i,\Pi_ib\rangle\le(w\sum_i|\nabla u_i|^2)^{1/2}(w\sum_i|\Pi_ib|^2)^{1/2}\le(w\sum_i|\nabla u_i|^2)^{1/2}|b|$. So $|a|^2\le w\sum_i|\nabla u_i|^2$, $D_t$ is a bounded supermartingale, and $\mathbb ED_1\le D_0$. $\square$

So $\sum_i\Phi_i$, with $\Phi_i$ a function of $\Pi_i\xi$, has exponential moments like a sum of $M/\Lambda$ independent variables. If $\Phi_i\in[-1,1]$ and $\mathbb E\Phi_i=\bar\Phi$ for all $i$, then by Hoeffding's lemma and by $1+x\le e^x$
$$\mathbb P\Bigl(\frac1M\sum_i\Phi_i\ge\bar\Phi+t\Bigr)\le e^{-t^2M/(2\Lambda)}\ (t>0),\qquad\mathbb P\Bigl(\frac1M\sum_i\Phi_i\le(1-t)\bar\Phi\Bigr)\le e^{-t^2\bar\Phi M/(2\Lambda)}\ \text{ if }\Phi_i\in[0,1],\ 0<t<1 .\tag{10.1}$$
(The usual proofs of the two Chernoff bounds apply, with $M/\Lambda$ in place of the number of variables.) In Proposition L(b) $\frac M\Lambda\ge\frac{\rho|X|}{C_0S}$.

**Theorem 3⁺.** *Under the hypotheses of Theorem 3 the error terms $\frac1\lambda$ in (a) and $r$ in (b), (c), (d) can be replaced by $e^{-\lambda/C}$ and $e^{-1/(Cr)}$. So the nodal components of diameter at least $n^{-\alpha}$ have total length at least $c\,n^\alpha$ with probability at least $1-C\exp(-n^{\min(\alpha,1-\alpha)}/C)$.*
*Proof.* In Section 5 let $|\bar\sigma|=1$. Then $|\bar{\tilde\sigma}|\ge\frac12$ or $|\bar\sigma-\bar{\tilde\sigma}|\ge\frac12$. The first event has probability at most $2e^{-c\lambda}$ by (10.1), since $\mathbb E\tilde\sigma_r(x)=0$ and $\frac M\Lambda\ge c\lambda$. The second one has probability at most $2\max_x\mathbb E|\sigma_r(x)-\tilde\sigma_r(x)|\le Ce^{-3nr}$. This gives (a), and (b) follows. For (d) apply (10.1) to $1-\tilde J(x_i)$, whose mean is at most $\frac13$; here $\frac M\Lambda\ge\frac cr$. (c) follows from (d). $\square$

**Theorem 1⁺.** *Let $K>1$, $0<\eta\le1$, $r\le\frac1{CK}$, $nr\ge C(\log\frac2\eta)^2$, $p_n(r,Kr)\ge\eta$ and $\rho_0=\frac r{C\log(2/\eta)}$. Then*
$$\mathbb E\,N_n[\rho_0,2Kr]\ge\frac{7\eta}{8K^2}r^{-2},\qquad\mathbb P\Bigl(N_n[\rho_0,2Kr]\ge\frac\eta{2K^2}r^{-2}\Bigr)\ge1-e^{-\eta/(CKr)}-Ce^{-nr/C}.$$
*Proof.* Repeat Section 6 with $\lambda=C_1\log\frac2\eta$, $\rho_0=\frac r\lambda$. By Theorem 3⁺ (its proof gives the bound for $\mathbb P(J(x)=0)$) $\mathbb P(J(x)=0)\le C(e^{-\lambda/C}+e^{-n\rho_0/C})\le\frac\eta8$, since $n\rho_0\ge\frac C{C_1}\log\frac2\eta$. The number of indicators is $q\le C\lambda^2$, and $\frac1\eta\le e^{\sqrt{nr}}$; so $\frac4\eta C_0qe^{-nKr}\le Ce^{-nr/2}$. In place of Chebyshev's inequality use the second bound (10.1) with $t=\frac1{13}$, $\bar\Phi=\tilde p\ge\frac{13}{16}\eta$ and $\frac M\Lambda\ge\frac c{Kr}$. $\square$

**Corollary 4⁺.** *Let $0<\alpha<1$, $n\ge n_0(\alpha)$, $B\ge1$. If $\mathbb E\,N_n[n^{-\alpha},\infty)\le B$, then $p_n(r,Kr)\le2BK^2r^2$ for all $K>1$ and $Cn^{-\alpha}\log n\le r\le\frac1{CK}$.* Without any assumption, for $K>1$ and $\frac{C\log^2n}n\le r\le\frac1{CK}$,
$$\mathbb E\,N_n\Bigl[\frac r{C\log n},2Kr\Bigr]\ge\frac7{8K^2r^2}\bigl(p_n(r,Kr)-n^{-10}\bigr).$$
*Proof.* Let $\eta=p_n(r,Kr)$. If $\eta\le n^{-10}$, both claims are trivial ($n^{-10}\le r^2$). Otherwise $\log\frac2\eta\le11\log n$ for $n\ge2$, and Theorem 1⁺ applies; for the first claim note that $\frac r{C\log(2/\eta)}\ge n^{-\alpha}$. $\square$

So, up to a logarithm in the range of the diameters, the mean number of components at scale $r$ is at least $r^{-2}$ times the probability of a circuit, however small this probability is. If the mean number of components of diameter at least $n^{-\alpha}$ stays bounded, then the probability of a circuit at the scales $r\ge Cn^{-\alpha}\log n$ is $O(r^2)$, and not only polynomially small.

## 11. Tests (evidence only; no proof uses them)

Folder `code_blind_A/`.

| program | what is tested | result |
|---|---|---|
| `modes.py` | Lemma 1 for ten degrees $n\le400$ and up to sixteen orders $k$ each | $\mu_k(R)/R\le0.60$; $\ge0.31$ in the range of (b); (c) with a large margin |
| `prop6_check.py` | Proposition 6(a): the average of the projections; (b): $\tau_k$ for $n=40,120,300$ | (a) equality up to $4\cdot10^{-15}$; (b) $\tau_k\le1.45\frac{M'}{nd}$ in all cases. Without the invariance: $\|\Pi'_z\Pi_o\|^2=0.98$ for $n=300$, $M=M'=20$, $d=\frac12$, while $\max\tau_k=0.09$ |
| `plane_wave_tests.py`, `run_A2.py` | the claim in Section 7 on random plane waves (twelve choices of $nr$ and $K$, 11 100 realisations) | in 314 realisations none of the events (ii$_j$), (iii$_j$) occurs; in all of them (i) occurs |
| `plane_wave_tests.py`, `run_B2.py` | (5.1) for $nr=1,1.5,2.5,6,12$, $\lambda\le16$ | $\lambda\,\mathbb E\bar\sigma^2\le0.2$ in all cases, and at most $0.03$ for $\lambda\ge12$; $|\bar\sigma|=1$ once in 1500 realisations for $nr=1$, $\lambda=2$, and never otherwise |

*Special cases.* For $nr\to0$ the function has a constant sign in $\mathbb A$ with probability close to one, so $p_n\to\frac12$ and $a_n\to0$; Theorem 2 then gives $\frac1{1+m}$, which is true and far from sharp. For $K\downarrow3$ the annulus $A(x;2r,(K-1)r)$ is thin, $a_n$ is close to one if $nr$ is large, and Theorem 2 is empty. For large $nr$ the hypothesis $a_n\le\frac{1-\delta}m$ is strong, since $m\ge26$. Theorem 1 is a conditional statement: nothing here shows that its hypothesis holds with an $\eta$ that does not tend to zero.

## 12. Literature

Searched on 22 December 2026, 08:00–08:04 PT. The first batch was started at 08:00, after the first version, and read at 08:02, when the proofs of Theorem 3(d) and Proposition 6 were on file as well. Nineteen queries at arXiv (nodal components or domains together with diameter, large, giant, unbounded, one-arm, percolation; papers by Muirhead, Vanneuville, Priya, Sartori). No text of this project appeared in the results.

- *The statements.* I found no lower bound for the number, the length or the probability of large nodal components of random spherical harmonics or of the random plane wave, and nothing that contains Theorems 1–3, Corollary 4, Proposition 5 or Proposition 6(b). In Nazarov–Sodin (Amer. J. Math. 131 (2009); arXiv:0706.2409), Remark 1.4, there is the opposite bound: the total length of the nodal set is at most $Cn$, so most components have diameters comparable to $\frac1n$.
- *Neighbours.* Beffara–Gayet (arXiv:1605.08605), Rivera–Vanneuville (1711.05009) and later papers prove crossing estimates at the level zero for positively correlated planar fields; there the analogue of the hypothesis of Theorem 1 holds with a constant $\eta$. Beliaev–Muirhead–Wigman (1709.08961) treat the Kostlan ensemble in the same way. Muirhead–Rivera–Vanneuville (2010.11770) treat fields without positive association, also the random plane wave; their bounds for components are for levels different from zero. Vernotte (2410.01453, abstract) bounds the length of macroscopic nodal lines of positively associated fields from below. None of this applies to spherical harmonics of one degree at the level zero.
- *Known tools.* $\int_{B(y,R)}u^2\le CR\int u^2$ for eigenfunctions, $R\ge\frac1n$, is well known (Agmon–Hörmander in $\mathbb R^d$; Sogge, Adv. Math. 289 (2016), 384–396, on manifolds). Lemma 8 is a case of the geometric Brascamp–Lieb inequality (Ball; Barthe, Invent. Math. 134 (1998), 335–361). Proposition 6(a) and Lemma 3 are elementary; I have not looked for a source. The inequality used in Section 9: Z. Šidák, J. Amer. Statist. Assoc. 62 (1967), 626–633.

## 13. Time line (22 December 2026, Pacific time)

07:40 task and statements; 07:54 first version with complete proofs of Theorems 1–3(a)–(c), Corollary 4, Proposition 5; 07:58 Section 10; 08:00 changed statements read; 08:02 Theorem 3(b) for even $n$, 3(d), Proposition 6; 08:00–08:04 literature; 08:05 final version. The hints were not opened.
