Curated by Paata Ivanisvili

# N134: heads made of clusters at lacunary positions (semi-one-sided-6)

Second constructor of the wave of 22 December 2026 (times in PT). Started 09:00, finished 10:56. "[SOS, …]" is `paper/semi-one-sided/main.tex`, version 4, with its printed numbers. "[S5, …]" is `targets/semi-one-sided-5/constructor_A.md`.

**Status: PARTIAL.** Nazarov's question (N134) and Statement (L\*) of [SOS] stay open. Proved: the inequality of (L\*) for every head that consists of clusters of bounded width $w$ at lacunary distances from the target, for all sets $F$ of measure close to $1$ (how close depends on $w$ and on the ratio), with a bound that does not depend on the number of clusters. Inside a cluster the positions are arbitrary, for example consecutive. A bounded number of clusters of arbitrary width can be added; each of them costs a factor $2^{\text{width}}\rho^{-3(1-\nu)}$ (Corollary 5). Before, this was known only for clusters of one position ([SOS, Theorem H, Proposition 11.4]). For heads with many pairs of consecutive positions at large distances the product bound of [SOS] is trivial [SOS, Remark 12.1(a)]. The exponent contains the factor $w+1$. For this reason the result gives no new case of the question itself except better constants in [SOS, Theorem I]. A bound in which the coefficient of the mass does not depend on $w$ is the natural next step and is open.

## 1. Claims

**Notation.** $\mathbb T$ carries normalized Lebesgue measure, $\hat f(k)$ are Taylor or Fourier coefficients, $\|\cdot\|$ is the norm of $L^2(\mathbb T)$, $\langle f,g\rangle=\sum_k\hat f(k)\overline{\hat g(k)}$, $P_+$ is the orthogonal projection of $L^2(\mathbb T)$ onto $H^2$. Let $\delta\in H^2$, $\hat\delta(0)=1$. For a finite set $K\subset\{1,2,\dots\}$ let
$$\mathrm{cost}_\delta(K)=\min\{\|v\|:\ v\in H^2,\ v(0)=1,\ \widehat{\delta v}(k)=0\text{ for all }k\in K\},\qquad\mathrm{cost}_\delta(\emptyset)=1 .$$
For $\delta=\delta_\mu$ this is $\mathrm{cost}_\mu(K)$ of [S5]; there $\|\delta_\mu\|\le\|\delta_\mu\|_\infty\le e^{\mu(\mathbb T)}$. For $k\ge0$ let $C_k=\sum_{m=0}^k\overline{\hat\delta(k-m)}\,z^m$, the reversed partial sum of $\delta$; if $\delta\in H^\infty$, then $C_k=P_+(\bar\delta z^k)$. For a finite set $S$ of nonnegative integers let $G(S)=(\langle C_s,C_t\rangle)_{s,t\in S}$ and $D(S)=\det G(S)$, $D(\emptyset)=1$. We write $y+S=\{y+s:s\in S\}$, and $[a,b]$ for the set of integers $a,\dots,b$ (empty if $a>b$).

> **Theorem 1.** Let $L\ge0$, $w\ge0$, $r\ge1$, $q\ge1$ be integers, and let $K_1,\dots,K_q$ be nonempty finite sets of positive integers with $x_j=\min K_j$, $K_j\subset[x_j,x_j+w]$, $x_1>L$, and $\max K_{j-1}<x_j$ for $2\le j\le q$. Suppose that
> $$x_j-\max K_{j-1}-1\ \ge\ x_{j-r}\qquad\text{for all $j$ with }r<j\le q.\tag{1.1}$$
> Let $s=\min(q,r)$. Then
> $$\mathrm{cost}_\delta\bigl([1,L]\cup K_1\cup\dots\cup K_q\bigr)^2\le\mathrm{cost}_\delta([1,L])^2\prod_{j=q-s+1}^qD([x_j,x_j+w])\le\mathrm{cost}_\delta([1,L])^2\,\|\delta\|^{2s(w+1)} .$$

> **Corollary 2 (lacunary clusters).** Let $0<\eta<1$, and let $R(\eta)$ be the least integer $r\ge1$ with $\eta^r<1-\eta$. If $K_1,\dots,K_q$ are nonempty finite sets of positive integers, $x_j=\min K_j$, $K_j\subset[x_j,x_j+w]$, and $\max K_{j-1}\le\eta x_j$ for $2\le j\le q$, then $\mathrm{cost}_\delta(K_1\cup\dots\cup K_q)\le\|\delta\|^{R(\eta)(w+1)}$. The bound does not depend on $q$ or on the number of elements.

> **Corollary 3 (the inequality of (L\*) for cluster heads).** Let $0<\nu<1$, let $F\subset\mathbb T$ be measurable with $|F|\ge\nu$, $0<\rho\le1$, $h\in H^2$, $\|h\|\le1$, $\int_F|h|^2\le\rho^2$. Let $N\ge1$, let $L,w,r,q,K_1,\dots,K_q$ satisfy the hypotheses of Theorem 1, and let $\max K_q\le N$. Suppose that $\hat h(N-k)=0$ for every integer $k$ with $L<k\le N$ and $k\notin K_1\cup\dots\cup K_q$. Let $s=\min(q,r)$. Then
> $$|\hat h(N)|\le\sqrt2\,\rho^{\,\nu-s(w+1)(1-\nu)}\ \ (L=0),\qquad|\hat h(N)|\le\sqrt2\,2^L\rho^{\,\nu-(s(w+1)+2)(1-\nu)}\ \ (L\ge1).$$
> If $\max K_{j-1}\le\eta x_j$ for $2\le j\le q$, then (1.1) holds with $r=R(\eta)$. So for these heads with $L=0$, and for $|F|\ge\nu>\frac{R(\eta)(w+1)}{R(\eta)(w+1)+1}$, the inequality of (L\*) holds with $C=\sqrt2$ and $\vartheta=\nu-R(\eta)(w+1)(1-\nu)>0$.

> **Theorem 4 (a few long clusters).** Let $\delta\in H^\infty$, $\delta(0)=1$, have no zeros in $\{|z|\le\frac12\}$, and put $a=\|\delta\|_\infty$, $b=\max_{|z|=1/2}|1/\delta(z)|$. Let $L\ge0$, $w\ge0$, $r\ge1$ be integers, let $K_1,\dots,K_q$ be nonempty finite sets of positive integers, $x_j=\min K_j$, $x_1>L$, $\max K_{j-1}<x_j$ for $2\le j\le q$, and let $\{1,\dots,q\}=P\sqcup\{j_1<\dots<j_m\}$ (long and short clusters). Suppose that $K_{j_i}\subset[x_{j_i},x_{j_i}+w]$ for $i\le m$, and $x_{j_i}-\max K_{j_i-1}-1\ge x_{j_{i-r}}$ for $r<i\le m$. Then, with $s_j=\max K_j-x_j+1$,
> $$\mathrm{cost}_\delta([1,L]\cup K_1\cup\dots\cup K_q)\ \le\ \mathrm{cost}_\delta([1,L])\ \Bigl(\prod_{j\in P}2^{s_j-1}ab\Bigr)\ \|\delta\|^{\min(m,r)(w+1)} .$$
> If $\max K_{j-1}\le\eta x_j$ for all $j$ with $2\le j\le q$, the condition on the short clusters holds with $r=R(\eta)$. For $\delta=\delta_\mu$, $\mu(\mathbb T)=M$: $a\le e^M$ and $b\le e^{2M}$.

> **Corollary 5.** In the situation of Corollary 3, with the assumptions on $L$ and the $K_j$ replaced by those of Theorem 4 (for $\max K_q\le N$), and with $p=\#P$,
> $$|\hat h(N)|\le\sqrt2\;2^{\,L+\sum_{j\in P}(s_j-1)}\ \rho^{\,\nu-(2\epsilon_L+3p+\min(m,r)(w+1))(1-\nu)},\qquad\epsilon_0=0,\ \epsilon_L=1\text{ for }L\ge1 .$$

The tools are two elementary facts on the determinants $D(S)$ that may be useful for other heads.

> **Lemma 2.2 (shift).** For finite $T$ the function $y\mapsto D(y+T)$ is non-decreasing on $\{0,1,2,\dots\}$.

> **Lemma 2.3 (nesting).** If $T\subset W$ are finite and $0\le y'\le y$, then $D(y+T)/D(y'+T)\le D(y+W)/D(y'+W)$.

*Relation to earlier results.* For $w=0$, (1.1) is the condition of [SOS, Proposition 11.4], and Corollary 3 is that proposition; Corollary 3 with $w=0$, $L=0$ contains [SOS, Theorem H]. For $w\ge1$ Corollary 3 is new as far as I can tell. The factor in [SOS, (12.1)] is the square root of the second bound in Lemma 2.4. As $G(B)\succeq G(B-\kappa-1)$ by (2.1), all eigenvalues of this pencil of matrices are at least $1$, so this factor is at most $(D(B)/D(B-\kappa-1))^{1/2}$. Hence, for blocks of length at most $w+1$ at lacunary distances, the product of the factors [SOS, (12.1)] is at most $\rho^{-R(\eta)(w+1)(1-\nu)}$. This answers the question at the end of [SOS, Remark 12.1(b)] for blocks of bounded length, with $\tau=R(\eta)(w+1)$. By [SOS, Remark 12.1(c)] a bound that depends only on $\rho$, as in Corollary 3, cannot hold uniformly in $w$; for unbounded lengths a factor $C^n$ or a dependence on the lengths is necessary. [SOS, Theorem C] allows any structure inside each scale, but only boundedly many scales; Theorem 4 combines boundedly many long blocks with any number of short clusters. *Not claimed:* (L\*), N134, any bound for unboundedly many clusters of unbounded width, sharpness of $s(w+1)$.

## 2. Ledger and proofs

| # | Claim | Tag |
|---|---|---|
| C1 | Lemmas 2.1–2.5, Theorems 1 and 4, Corollaries 2, 3 and 5 | [proved], §2 |
| C2 | Remarks 3.1–3.4 and the implication in Remark 3.5 | [proved], §3 |
| C3 | Checks of Lemmas 2.2–2.5 and of the bounds in Theorem 1 ($L=0$, $r=1$) and Theorem 4 ($r=1$) | [numerical], `code_A/`, 800 random cases, no violation; also the numbers in Remark 3.5. No proof uses them |
| C4 | Remark 3.6 and §4 | [discussion], not claims |

**Lemma 2.1.** (a) $C_{k+1}=zC_k+\overline{\hat\delta(k+1)}$. (b) For $k>\kappa\ge0$ the part of $C_k$ with frequencies $>\kappa$ is $z^{\kappa+1}C_{k-\kappa-1}$. (c) $C_k$ has degree $k$, leading coefficient $1$, and $\|C_k\|\le\|\delta\|$. So $C_0,\dots,C_k$ is a basis of the space $\mathcal P_k$ of polynomials of degree at most $k$, $G(S)$ is positive definite for every nonempty $S$, and $D([0,k])=1$. (d) $\widehat{\delta v}(k)=\langle v,C_k\rangle$ for $v\in H^2$, and $\mathrm{cost}_\delta(K)^2=D(K)/D(\{0\}\cup K)$; the minimizer is a polynomial.

*Proof.* (a), (b): change of the summation index. (c) The coefficient of $z^k$ in $C_k$ is $\overline{\hat\delta(0)}=1$, and $\|C_k\|^2=\sum_{i\le k}|\hat\delta(i)|^2$. In the Gram–Schmidt process the residual of $C_j$ with respect to $\mathrm{span}\{C_0,\dots,C_{j-1}\}=\mathcal P_{j-1}$ is $z^j$, so all residuals have norm $1$. (d) $\widehat{\delta v}(k)=\sum_{m\le k}\hat\delta(k-m)\hat v(m)=\langle v,C_k\rangle$; in particular $v(0)=\langle v,C_0\rangle$, $C_0=1$. The vector of least norm with $\langle v,C_0\rangle=1$ and $\langle v,C_k\rangle=0$ $(k\in K)$ lies in the span of these vectors and has norm $1/\mathrm{dist}(C_0,\mathrm{span}\{C_k:k\in K\})$; the square of the distance is $D(\{0\}\cup K)/D(K)$. ∎

*Proof of Lemma 2.2.* Let $T\ne\emptyset$ and $\lambda_t=\overline{\hat\delta(y+1+t)}$. By Lemma 2.1(a), $C_{y+1+t}=zC_{y+t}+\lambda_t$, and constants are orthogonal to $zH^2$. Hence
$$G(y+1+T)=G(y+T)+(\lambda_s\overline{\lambda_t})_{s,t\in T}.\tag{2.1}$$
The added matrix is positive semidefinite, so the determinant does not decrease. ∎

*Proof of Lemma 2.3.* Let $T\ne\emptyset$, $T\ne W$ (otherwise the claim is trivial or Lemma 2.2). Let $S(y)$ be the Schur complement of the block $G(y+T)$ in $G(y+W)$. Then $D(y+W)=D(y+T)\det S(y)$, and $v^*S(y)v$ is the minimum over $u\in\mathbb C^T$ of the quadratic form of $G(y+W)$ at $(u,v)$. By (2.1) for $W$ these minima do not decrease with $y$. So $S(y+1)-S(y)$ is positive semidefinite, and $0<\det S(y')\le\det S(y)$ for $y'\le y$. Hence
$$\frac{D(y+T)}{D(y'+T)}=\frac{D(y+W)}{D(y'+W)}\cdot\frac{\det S(y')}{\det S(y)}\le\frac{D(y+W)}{D(y'+W)} .\qquad∎$$

**Lemma 2.4 (one step).** Let $A\subset\{1,2,\dots\}$ be finite, $\kappa\ge0$ an integer with $\kappa\ge\max A$, and $B$ a nonempty finite set of integers $>\kappa$. Then
$$\frac{\mathrm{cost}_\delta(A\cup B)^2}{\mathrm{cost}_\delta(A)^2}\le\min\Bigl\{\frac{D(B)}{D(B-\kappa-1)},\ \sup_{c\ne0}\frac{\|\sum_{k\in B}c_kC_k\|^2}{\|\sum_{k\in B}c_kC_{k-\kappa-1}\|^2}\Bigr\}.$$

*Proof.* For a finite set $S$ let $P_S$ be the orthogonal projection onto the orthogonal complement of $\mathrm{span}\{C_a:a\in S\}$. For disjoint $S,B$, $D(S\cup B)=D(S)\det\mathrm{Gram}(P_SC_k:k\in B)$. By Lemma 2.1(d) the left side is $\det U/\det V$ with $U=\mathrm{Gram}(P_AC_k)_{k\in B}$ and $V=\mathrm{Gram}(P_{A\cup\{0\}}C_k)_{k\in B}$. For all $c$,
$$c^*Uc\le\Bigl\|\sum\bar c_kC_k\Bigr\|^2,\qquad c^*Vc\ge\Bigl\|Q\sum\bar c_kC_k\Bigr\|^2=\Bigl\|\sum\bar c_kC_{k-\kappa-1}\Bigr\|^2,\tag{2.2}$$
where $Q$ is the projection onto the frequencies $>\kappa$. Indeed $\mathrm{span}\{C_a:a\in A\cup\{0\}\}\subset\mathcal P_\kappa$, so $Q=QP_{A\cup\{0\}}$; and $QC_k=z^{\kappa+1}C_{k-\kappa-1}$ by Lemma 2.1(b). By (2.2), $U\preceq G(B)$ and $V\succeq G(B-\kappa-1)\succ0$, and the first bound follows. Moreover $U-V$ is the Gram matrix of the vectors $(P_A-P_{A\cup\{0\}})C_k$; it is positive semidefinite of rank at most $1$. So $V^{-1/2}UV^{-1/2}$ is the unit matrix plus a positive semidefinite matrix of rank at most $1$, and its determinant is its largest eigenvalue, $\sup_c(c^*Uc)/(c^*Vc)$. With (2.2) this gives the second bound. ∎

*Proof of Theorem 1.* Let $\kappa_0=L$, $\kappa_j=\max K_j$, $W=[0,w]$ and $E(y)=D(y+W)$. By Lemma 2.2, $E$ is non-decreasing; $E(0)=1$ by Lemma 2.1(c); and $E(y)\le\prod_{t\le w}\|C_{y+t}\|^2\le\|\delta\|^{2(w+1)}$ by Hadamard's inequality. We apply Lemma 2.4 for $j=1,\dots,q$ with $A=[1,L]\cup K_1\cup\dots\cup K_{j-1}$, $\kappa=\kappa_{j-1}$, $B=K_j$. Write $K_j=x_j+T_j$ with $T_j\subset W$ and $y_j=x_j-\kappa_{j-1}-1\ge0$. By Lemma 2.3 the $j$-th factor is at most
$$\frac{D(x_j+T_j)}{D(y_j+T_j)}\le\frac{E(x_j)}{E(y_j)}\le\begin{cases}E(x_j),&j\le r,\\E(x_j)/E(x_{j-r}),&j>r,\end{cases}$$
since $E(y_j)\ge E(0)=1$, and $y_j\ge x_{j-r}$ for $j>r$ by (1.1). The product of these bounds over $j=1,\dots,q$ is $\prod_{j=q-s+1}^qE(x_j)$. ∎

*Proof of Corollary 2.* Let $r=R(\eta)$ and $r<j\le q$. As $x_{i-1}\le\max K_{i-1}\le\eta x_i$ for $2\le i\le q$, we get $x_{j-r}\le\eta^rx_j$, and $x_j-\max K_{j-1}\ge(1-\eta)x_j>\eta^rx_j\ge x_{j-r}$. These are integers, so (1.1) holds. Also $\max K_{j-1}<x_j$. Apply Theorem 1 with $L=0$ and use $\|\delta\|\ge|\hat\delta(0)|=1$. ∎

*Proof of Corollary 3.* We may replace $F$ by a subset of measure $\nu$. Let $\Omega$ be the outer function with $|\Omega|=\rho^{-1}$ on $F$, $|\Omega|=1$ on $\mathbb T\setminus F$, $\Omega(0)>0$. Then $\Omega(0)=\rho^{-\nu}$. Put $\psi=\Omega/\Omega(0)$. So $\psi\in H^\infty$, $\psi(0)=1$, $\psi$ has no zeros in $\mathbb D$, $\|\psi\|\le\|\psi\|_\infty=\rho^{-(1-\nu)}$. Let $K'=[1,L]\cup K_1\cup\dots\cup K_q$, and let $v$ be the minimizer for $\mathrm{cost}_\psi(K')$, a polynomial. For $1\le k\le N$ we have $\widehat{\psi v}(k)\hat h(N-k)=0$: the first factor vanishes if $k\in K'$, the second if $k\notin K'$. As $\widehat{\psi v}(0)=1$,
$$\hat h(N)=\sum_{k=0}^N\widehat{\psi v}(k)\hat h(N-k)=\int_{\mathbb T}\bar z^Nh\psi v,\qquad|\hat h(N)|\le\frac1{\Omega(0)}\Bigl(\int_{\mathbb T}|h|^2|\Omega|^2\Bigr)^{1/2}\|v\|\le\sqrt2\,\rho^\nu\,\mathrm{cost}_\psi(K'),\tag{2.3}$$
because $\int|h|^2|\Omega|^2\le\rho^{-2}\int_F|h|^2+\int|h|^2\le2$. If $L\ge1$: for $|z|\le\frac12$ the Poisson kernel is at most $3$, so
$$\log|\psi(z)|=\Bigl((1-\nu)-\int_{\mathbb T\setminus F}P_z\,dm\Bigr)\log\tfrac1\rho\ \ge\ -2(1-\nu)\log\tfrac1\rho,\qquad|1/\psi(z)|\le\rho^{-2(1-\nu)} .\tag{2.4}$$
By Parseval's identity on $|z|=\frac12$, the polynomial $v_L=\sum_{k\le L}\widehat{1/\psi}(k)z^k$ has norm at most $2^L\rho^{-2(1-\nu)}$; it satisfies $v_L(0)=1$ and $\widehat{\psi v_L}(k)=0$ for $1\le k\le L$. So $\mathrm{cost}_\psi([1,L])\le2^L\rho^{-2(1-\nu)}$. Theorem 1 with $\delta=\psi$ gives $\mathrm{cost}_\psi(K')\le\mathrm{cost}_\psi([1,L])\,\rho^{-s(w+1)(1-\nu)}$, and both bounds follow from (2.3). The statement about lacunary clusters is the first part of the proof of Corollary 2. ∎

**Lemma 2.5 (one long cluster).** Let $\delta$, $a$, $b$ be as in Theorem 4, let $B\subset[x,x+\sigma-1]$ be nonempty, $\sigma\ge1$, and let $0\le\kappa<x$. Then for all $c\ne0$
$$\Bigl\|\sum_{k\in B}c_kC_k\Bigr\|\le a\|c\|,\qquad\Bigl\|\sum_{k\in B}c_kC_{k-\kappa-1}\Bigr\|\ge\frac{\|c\|}{2^{\sigma-1}b} .$$

*Proof.* The first sum is $P_+(\bar\delta p)$ with $p=\sum c_kz^k$, which gives the first bound. For the second let $y=x-\kappa-1\ge0$. Extend $c$ by $0$ to $[x,x+\sigma-1]$. By (2.1), used $y$ times with $T=[0,\sigma-1]$, the square of the second norm is at least $\|\sum_{t<\sigma}c_{x+t}C_t\|^2$. The map $\sum_{t<\sigma}c_{x+t}z^t\mapsto\sum_{t<\sigma}c_{x+t}C_t$ of $\mathcal P_{\sigma-1}$ into itself is the adjoint of the matrix $T_\sigma(\delta)=(\hat\delta(i-j))_{0\le i,j<\sigma}$. Lower triangular Toeplitz matrices multiply like power series, so $T_\sigma(\delta)^{-1}=T_\sigma(1/\delta)$. With $\Delta=\mathrm{diag}(2^{-j})_{j<\sigma}$ and $g(z)=1/\delta(z/2)$ we have $T_\sigma(1/\delta)=\Delta^{-1}T_\sigma(g)\Delta$, so $\|T_\sigma(1/\delta)\|\le2^{\sigma-1}\|g\|_\infty=2^{\sigma-1}b$. Hence $\|\sum c_{x+t}C_t\|\ge\|c\|/(2^{\sigma-1}b)$. ∎

*Proof of Theorem 4.* We add the clusters one after another, as in the proof of Theorem 1. For $j\in P$ we use the second bound of Lemma 2.4 and Lemma 2.5 with $\sigma=s_j$: the $j$-th factor is at most $(2^{s_j-1}ab)^2$. For $j=j_i$ we use the first bound and Lemma 2.3, as before: the factor is at most $E(x_{j_i})$ if $i\le r$, and at most $E(x_{j_i})/E(x_{j_{i-r}})$ if $i>r$. The product over the short clusters telescopes to at most $\|\delta\|^{2\min(m,r)(w+1)}$. In the lacunary case let $r=R(\eta)$, $i>r$ and $j=j_i$. Then $j_{i-r}\le j-r$, and as in the proof of Corollary 2, $x_j-\max K_{j-1}>x_{j-r}\ge x_{j_{i-r}}$. Finally $|\delta_\mu|=e^{M-P[\mu]}\le e^M$, and $P[\mu]\le3M$ on $|z|=\frac12$. ∎

*Proof of Corollary 5.* By (2.3) and Theorem 4 for $\delta=\psi$, with $a\le\rho^{-(1-\nu)}$ and, by (2.4), $b\le\rho^{-2(1-\nu)}$; for $L\ge1$ we use $\mathrm{cost}_\psi([1,L])\le2^L\rho^{-2(1-\nu)}$. ∎

## 3. Remarks

**3.1 (a probabilistic form).** Let $\varepsilon_0,\varepsilon_1,\dots$ be independent standard circular complex Gaussian variables and $X_k=\sum_{i=0}^k\hat\delta(i)\varepsilon_{k-i}$, a moving average process that starts at time $0$. Then $\mathbb E X_s\overline{X_t}=\overline{\langle C_s,C_t\rangle}$, so $D(S)$ is the determinant of the covariance matrix of $(X_s)_{s\in S}$, and $X_0=\varepsilon_0$. By Lemma 2.1(d),
$$\mathrm{cost}_\delta(K)^{-2}=\mathrm{Var}(\varepsilon_0\mid X_k,\,k\in K),\qquad\log\mathrm{cost}_\delta(K)^2=I\bigl(\varepsilon_0;(X_k)_{k\in K}\bigr),$$
the mutual information in nats. So the hypothesis of [S5, Theorem 1] says that $n$ observations of this process carry at most $O(n+M)$ nats about the first innovation. Lemma 2.4 is the chain rule together with the fact that knowledge of all innovations up to time $\kappa$ is worth more than knowledge of observations up to time $\kappa$.

**3.2 (removing the lowest frequency).** If $k_1<\min K'$ and $\Gamma(k)=\|C_k\|$, then
$$\mathrm{cost}_\delta(\{k_1\}\cup K')\le\mathrm{cost}_\delta(K')\bigl(1+\Gamma(k_1)\,\mathrm{cost}_\delta(K'-k_1)\bigr).$$
Proof: let $v'$ and $u$ be the minimizers for $K'$ and $K'-k_1$, and $c=\widehat{\delta v'}(k_1)$. The function $v'-cz^{k_1}u$ is admissible, and $|c|=|\langle v',C_{k_1}\rangle|\le\|v'\|\Gamma(k_1)$.

**3.3 (the factor $w+1$).** (i) It is not sharp in general. Let $m>w\ge1$, $\delta(z)=g(z^m)$, $g\in H^2$, $g(0)=1$. Then $\mathrm{cost}_\delta(K)=\mathrm{cost}_g(\{k/m:k\in K,\,m\mid k\})$, because $H^2$ is the orthogonal sum of the spaces $z^\varrho H^2(z^m)$, $0\le\varrho<m$, multiplication by $\delta$ preserves each of them, and the minimizer has only the component with $\varrho=0$. So if the clusters $[mj,mj+w]$, $j\in J$, satisfy the hypothesis of Corollary 2, the cost is $\mathrm{cost}_g(J)\le\|g\|^{R(\eta)}$ (then $J$ satisfies it with $w=0$), while Corollary 2 for $\delta$ gives $\|g\|^{R(\eta)(w+1)}$. The loss comes from the second inequality in (2.2), where the span of the earlier $C_a$ is replaced by all polynomials of degree at most $\kappa$. (ii) The potential $E$ does grow by the full factor. If $\mu$ is singular with mass $M$, then $|\delta_\mu|=e^M$ almost everywhere, and as $y\to\infty$, $G([y,y+w])$ tends to the Toeplitz matrix of $|\delta_\mu|^2$, that is, to $e^{2M}$ times the unit matrix; so $E(y)\to e^{2(w+1)M}$. So the telescoping argument alone cannot give a better exponent.

**3.4 (model spaces).** If $\mu$ is singular with mass $M$ and $\theta=e^{-M}\delta_\mu$ (an inner function), then
$$\mathrm{cost}_\mu(K)^{-1}=\mathrm{dist}\bigl(\theta,\ (H^2\ominus\theta H^2)+\mathrm{span}\{z^k:k\in K\}\bigr).$$
Proof: $C_k=e^MP_+(\bar\theta z^k)$, $C_0=1=P_+(\bar\theta\theta)$, and $\|P_+(\bar\theta f)\|=\mathrm{dist}(f,H^2\ominus\theta H^2)$ for $f\in H^2$. So the question is how well a singular inner function can be approximated by its own model space plus a sparse polynomial without constant term.

**3.5 (what would remove the factor $w+1$).** Suppose that for some $\beta\in(0,1]$
$$\|P_+(\bar\delta z^yp)\|\ \ge\ \beta\,\|p\|\,\Gamma(y)\qquad\text{for all }y\ge0\text{ and all polynomials }p\text{ of degree}\le w .\tag{3.1}$$
Then in the situation of Corollary 2, $\mathrm{cost}_\delta(K_1\cup\dots\cup K_q)\le(\sqrt{w+1}/\beta)^q\,\|\delta\|^{R(\eta)}$.
*Proof.* In the second bound of Lemma 2.4 for $B=K_j$, $\|\sum_{k\in B}c_kC_k\|\le\sum|c_k|\Gamma(k)\le\sqrt{w+1}\,\|c\|\,\Gamma(\max K_j)$. The denominator is $\|P_+(\bar\delta z^{y_j}p)\|$ with $y_j=x_j-\kappa_{j-1}-1$ and $p=\sum c_kz^{k-x_j}$, so it is at least $\beta\|c\|\Gamma(y_j)$. For $j\le r=R(\eta)$ we use $\Gamma(y_j)\ge1$. For $j>r$, $\max K_{j-r}\le\eta x_{j-r+1}\le\eta^rx_j<(1-\eta)x_j\le x_j-\max K_{j-1}$, so $y_j\ge\max K_{j-r}$. The quotients of the $\Gamma(\max K_j)$ telescope. ∎
For full blocks the number of head terms is $n=q(w+1)$. So (3.1) for $\delta=\psi$ with $\beta=C^{-(w+1)}$ would prove the inequality of (L\*) for blocks of any common length at lacunary positions. For $\delta_\mu$ this seems to be false in general: for a point mass $M$ and $y=\lfloor M/4\rfloor$, where the coefficients of $\delta_\mu$ near $y$ form a nearly geometric sequence, the best $\beta^2$ for this $y$ behaves numerically (`code_A/flat_point_mass.py`) like $M^{-2w}$ for $w=1,2$ ($M=20,40,80,160$). A bound $\beta\ge(1+M/w)^{-C(w+1)}$ would give the loss $\log(1+M/w)$ per term instead of $\log l$ in Nazarov's lemma. Whether it holds is open.

**3.6 (discussion, not a claim: what this gives for N134).** Suppose one follows the proof of [SOS, Theorem I] with Corollaries 3 and 5 in place of [SOS, Proposition 11.4]. In the reduction [SOS, Lemma 2.6] an interval of length $\ell$ of the spectral set gives head positions in an integer interval of width at most $4a\ell$, where $a=M_0a_k$ and $|F|\ge1-\frac1{2M_0}$. So one gets [SOS, Theorem I] also when the far part consists of intervals of length at most $c/a_k$, for every $c<\frac1{4R(\eta)}$ (instead of $c<\frac1{4(R(\eta)+3)}$; take $w$ large), together with boundedly many intervals of length $O(\Lambda_k)$, all at lacunary distances, with a constant $C$ in the exponent that depends on these data. I have not written out the details. With a coefficient of $\log\frac1\rho$ in Corollary 3 that does not depend on $w$ one would get intervals of length $c/a_k$ for every constant $c$.

## 4. Other routes and where they stop (discussion)

(a) *Rotations and dilations of $\delta$* (Nazarov's proof of Turán's lemma). For $\mu=l\chi_E\,dm$ the function $|\delta_\mu|$ jumps by the factor $e^l$ at the end points of the intervals of $E$. A rotation by $\tau$ makes $|\delta|$ larger by $e^l$ on a set of measure about $\tau$ near each end point. In the $L^2$ sense this is acceptable only if $\tau$ is at most about $e^{-2l}$, up to factors $e^{O(n+M)}$. A combination of rotations by angles in $[0,\tau]$ that annihilates the frequencies of $K$ and not the frequency $0$ needs coefficients of size about $(\tau\max K)^{-n}$ when $\tau\max K\ll1$. So the route loses a factor $e^{cln}$ for heads with $\max K\ll e^{2l}$. Dilations fail in the same way.

(b) *Removing one frequency.* The highest frequency costs the factor $\Gamma(k_n)/\Gamma(k_n-k_{n-1}-1)$ ([SOS, proof of Proposition 11.2]), which is $\Gamma(k_n)$ for consecutive positions. The lowest one costs $1+\Gamma(k_1)\mathrm{cost}(K'-k_1)$ (Remark 3.2), and $K'-k_1$ begins near $0$ again.

(c) *Model spaces and determinantal processes.* Remark 3.4 is an equivalent form of the problem; I have no tool for it. For singular $\mu$, $D(S)=e^{2M\#S}\,\mathbb P(J_S\cap\{-1,-2,\dots\}=\emptyset)$, where $J_S$ is the determinantal process on $\mathbb Z$ whose kernel is the projection onto the span of $\bar\theta z^k$, $k\in S$. So $\mathrm{cost}^2$ is $e^{-2M}$ times the quotient of these probabilities for $S=K$ and $S=\{0\}\cup K$. These are different processes, and I found no inequality between the two probabilities in the right direction.

(d) *Counterexamples from many scales.* For a product $\delta=\prod_i g_i(z^{T_i})$ with masses $M_i$ on well separated scales $T_i$, the scale $i$ uses only the mass $M_i$. A head with $n_i$ terms on scale $i$ then seems to lose about $(CM_i/n_i)^{n_i}$, and $\sum_in_i\log(CM_i/n_i)=O(n+M)$ by concavity. So I found no family with $\log\mathrm{cost}/(n+M)$ unbounded. This is the reason to expect that the truth is $O(n+M)$, as in Conjecture X of [S5].

## 5. Literature
The tools are textbook facts (Hadamard's inequality, Schur complements, Gram–Schmidt, triangular Toeplitz matrices). The formula of Lemma 2.1(d) is the formula of Pourahmadi and Bondon for prediction with missing observations, for a process that starts at time $0$ (see [SOS, Remark 11.3]). Two web searches on 22 December 2026 (Gram determinants of partial sums, moving average processes, prediction with missing observations at lacunary times, sparse Taylor coefficients) found nothing that contains Theorem 1. (For stationary processes the normalized determinants of $T$ consecutive observations are known to be non-decreasing in $T$, by Grenander and Szegő; this is a different statement.) *Verdict:* Theorems 1 and 4 and their corollaries are new as far as I can tell; Lemma 2.2 is elementary and may be known.

## 6. Steps to attack first
1. Lemma 2.4: $Q=QP_{A\cup\{0\}}$, the identity $QC_k=z^{\kappa+1}C_{k-\kappa-1}$, and that the determinant equals the largest eigenvalue (rank one).
2. Lemma 2.3: monotonicity of the Schur complement although the block $G(y+T)$ also changes.
3. Telescoping in Theorem 1 for $q\le r$ and $q>r$, with a near block, and in Theorem 4 over the short clusters only.
4. Corollary 2: integers, and $x_{j-r}\le\eta^rx_j$ from $\max K_{j-1}\le\eta x_j$.
5. Corollary 3: $\widehat{\psi v}(k)\hat h(N-k)=0$ for all $1\le k\le N$, also for $k\le L$; and (2.4).
6. Lemma 2.5: the scaling $T_\sigma(1/\delta)=\Delta^{-1}T_\sigma(g)\Delta$ and the lower bound for shifted blocks.

## 7. Proposed text for the sheet (after the audit; new item (10) in "Our progress")

```latex
\item[(10)] \emph{Clusters of low coefficients} (sixth pass). Let $h$, $N$ and $\rho$ be as in (4), $\int_F|h|^2\le\rho^2$, $|F|\ge\nu$ with $0<\nu<1$, and let $\theta>1$ and $R=R(\theta)$ be as in (8).
Suppose that the head is contained in $\{N-k:k\in K_1\cup\dots\cup K_q\}$, where each $K_j$ is a set of positive integers in an interval of length $w$ and $\min K_{j+1}\ge\theta\max K_j$ for $j<q$. Then
$|\hat h(N)|\le\sqrt2\,\rho^{\nu-R(w+1)(1-\nu)}$, with no dependence on $q$ or on the number of terms. So the inequality in (4) holds for these heads when $|F|>\frac{R(w+1)}{R(w+1)+1}$. Inside a cluster the
positions are arbitrary, for example consecutive; for $w=0$ this is (8)(a). A bounded number of clusters of any length can be added at such positions, each with a further factor $2^{\text{length}}\rho^{-3(1-\nu)}$.
\emph{Proof} (first part). We may assume that $|F|=\nu$. Let $\psi$ be the outer function with $|\psi|=\rho^{\nu-1}$ on $F$, $|\psi|=\rho^\nu$ on $\mathbb T\setminus F$. Then
$\psi(0)=1$, $\|\psi\|_2\le\rho^{\nu-1}$, and $|\hat h(N)|=|\int\bar z^Nh\psi v|\le\sqrt2\,\rho^\nu\|v\|_2$ for all $v\in H^2$ with $v(0)=1$ and $\widehat{\psi v}(k)=0$ for $k\in K=K_1\cup\dots\cup K_q$. Let $C_k=\sum_{m\le k}\overline{\hat\psi(k-m)}z^m$.
The least norm of $v$ is $(D(K)/D(\{0\}\cup K))^{1/2}$, where $D(S)$ is the Gram determinant of the $C_k$, $k\in S$. As $C_{k+1}=zC_k+\overline{\hat\psi(k+1)}$, a shift of all indices by $1$ adds a positive semidefinite matrix to the Gram matrix. So $D(y+T)$ is
non-decreasing in $y$, and, by Schur complements, $D(y+T)/D(y'+T)\le D(y+W)/D(y'+W)$ for $T\subset W$, $y'\le y$. When the cluster $K_j=x_j+T_j$, $x_j=\min K_j$, is added, the square of the least norm grows at most by the factor
$D(x_j+T_j)/D(y_j+T_j)$, where $y_j=x_j-\max K_{j-1}-1$ (and $\max K_0:=0$); for the denominator one projects onto the frequencies above $\max K_{j-1}$. With $W=\{0,\dots,w\}$ and $E(y)=D(y+W)$ this is at most $E(x_j)/E(y_j)$, and $y_j\ge x_{j-R}$ for
$j>R$. The product telescopes, $E\ge1$, and $E\le\|\psi\|_2^{2(w+1)}\le\rho^{-2(w+1)(1-\nu)}$ by Hadamard's inequality.
```

## Errata after the audit

Added by the recorder, 22 December 2026, 11:50 PT. The text above is unchanged (md5 before this section: 000826e7c8e72aac94b7b3f943bedc51). Numbers as in `audit_hostile_A.md`, Section 4. No statement and no proof of Sections 1 and 2 is affected.

- **F1 (Remark 3.3(i)).** The last sentence is not exact: both inequalities in (2.2) lose. Read: "The loss comes from (2.2), where the earlier $C_a$ are ignored in the first inequality and replaced by all polynomials of degree at most $\kappa$ in the second one."
- **F2 (Section 1, "Relation to earlier results").** "[SOS, Theorem C] allows any structure inside each scale, but only boundedly many scales": the reference is [SOS, Theorem D and Corollary D.2]. Theorem C is about one scale.
- **F3 (Remark 3.6).** The range $c<\frac1{4R(\eta)}$ can be replaced by $c<\frac1{R(\eta)}$, if the random scale $\omega$ itself is used in both estimates ($|F|\ge1-\omega a_k$, width at most $c/(a_k\omega)$).
- **F4 (Remark 3.5).** By `audit_hostile_A.md`, Section 8.5(b), the last question has a negative answer for the functions $\psi$ of Corollary 3 (one reader so far).
- **F5 (Section 1).** "This answers the question at the end of [SOS, Remark 12.1(b)] for blocks of bounded length" is correct. For blocks of arbitrary length the answer is negative by `audit_hostile_A.md`, Section 8.5(a) (one reader so far).
- **F6 (summary).** "No new case of the question itself except better constants in [SOS, Theorem I]" does not agree with Remark 3.6, which also adds boundedly many long intervals. See `audit_hostile_A.md`, Section 8.3.
- *Wording.* In Lemmas 2.2 and 2.3, $T$ and $W$ are finite sets of nonnegative integers.
- *Addition with two independent proofs* (`audit_hostile_A.md`, Section 8.1; `blind_reconstruction_A.md`, Remark A): in Theorem 1, Theorem 4 and Corollaries 2, 3, 5 the number $w+1$ can be replaced by $\#W$ if $K_j-x_j\subset W$ for all (short) clusters, $W$ a finite set of nonnegative integers with $0\in W$.
