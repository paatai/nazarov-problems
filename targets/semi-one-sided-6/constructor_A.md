Curated by Paata Ivanisvili

# N134: heads made of clusters at lacunary positions (semi-one-sided-6)

Second constructor of the wave of 22 December 2026, PT. Started 09:00 PT; times of the versions at the end. "[SOS, …]" is the paper `paper/semi-one-sided/main.tex` (version 4) with its printed numbers; "[S5, …]" is `targets/semi-one-sided-5/constructor_A.md`.

**Status: PARTIAL.** Nazarov's question (N134) and Statement (L\*) of [SOS] stay open. Proved: the inequality of (L\*) for every head that consists of clusters of bounded width at lacunary distances from the target, for all sets $F$ of measure close to $1$, with a bound that does not depend on the number of clusters. Inside a cluster the positions are arbitrary, for example consecutive. Before, this was known only for clusters of one position ([SOS, Theorem H and Proposition 11.4]); for heads with many pairs of consecutive positions at large distances the product bound of [SOS] is trivial [SOS, Remark 12.1(a)]. The bound depends on the width $w$ of the clusters through the factor $w+1$ in the exponent. For this reason it gives no new case of the question itself, apart from a better constant in [SOS, Theorem I]. A bound in which the coefficient of the mass does not depend on $w$ is the natural next step and is open.

## 1. Claims

**Notation.** $\mathbb T$ carries normalized Lebesgue measure, $H^2$ is the Hardy space of the disc, $\hat f(k)$ are Taylor coefficients, $\|\cdot\|$ is the norm of $L^2(\mathbb T)$, $\langle f,g\rangle=\sum_k\hat f(k)\overline{\hat g(k)}$. Let $\delta\in H^2$ with $\hat\delta(0)=1$. For a finite set $K\subset\{1,2,\dots\}$ let
$$\mathrm{cost}_\delta(K)=\min\{\|v\|:\ v\in H^2,\ v(0)=1,\ \widehat{\delta v}(k)=0\ \text{for all }k\in K\},\qquad\mathrm{cost}_\delta(\emptyset)=1 .$$
For $\delta=\delta_\mu$ this is $\mathrm{cost}_\mu(K)$ of [S5]; there $\|\delta_\mu\|\le e^{\mu(\mathbb T)}$, because $\log|\delta_\mu|\le\mu(\mathbb T)$ almost everywhere on $\mathbb T$. For $k\ge0$ let
$$C_k=\sum_{m=0}^k\overline{\hat\delta(k-m)}\,z^m ,$$
the reversed partial sum of $\delta$. For a finite set $S$ of nonnegative integers let $G(S)=(\langle C_s,C_t\rangle)_{s,t\in S}$ and $D(S)=\det G(S)$, $D(\emptyset)=1$. We write $y+S=\{y+s:s\in S\}$ and $[a,b]$ for the integers $a,\dots,b$.

> **Theorem 1.** Let $L\ge0$, $w\ge0$, $r\ge1$ and $q\ge1$ be integers, and let $K_1,\dots,K_q$ be nonempty finite sets of positive integers with $x_j=\min K_j$ and $K_j\subset[x_j,x_j+w]$. Suppose that $x_1>L$, that $\max K_{j-1}<x_j$ for $2\le j\le q$, and that
> $$x_j-\max K_{j-1}-1\ \ge\ x_{j-r}\qquad\text{for all }j\text{ with }r<j\le q.\tag{1.1}$$
> Let $s=\min(q,r)$. Then
> $$\mathrm{cost}_\delta\bigl([1,L]\cup K_1\cup\dots\cup K_q\bigr)^2\ \le\ \mathrm{cost}_\delta([1,L])^2\prod_{j=q-s+1}^q D([x_j,x_j+w])\ \le\ \mathrm{cost}_\delta([1,L])^2\,\|\delta\|^{2s(w+1)} .$$

> **Corollary 2 (lacunary clusters).** Let $0<\eta<1$, and let $R(\eta)$ be the least integer $r\ge1$ with $\eta^r<1-\eta$. If $K_j\subset[x_j,x_j+w]$, $x_j=\min K_j$, and $\max K_{j-1}\le\eta x_j$ for $2\le j\le q$, then $\mathrm{cost}_\delta(K_1\cup\dots\cup K_q)\le\|\delta\|^{R(\eta)(w+1)}$. The bound does not depend on $q$ or on the number of elements.

> **Corollary 3 (the inequality of (L\*) for cluster heads).** Let $0<\nu<1$, let $F\subset\mathbb T$ be measurable with $|F|\ge\nu$, $0<\rho\le1$, $h\in H^2$, $\|h\|\le1$, $\int_F|h|^2\le\rho^2$. Let $N\ge1$, and let $L,w,r,q,K_1,\dots,K_q$ satisfy the hypotheses of Theorem 1, with $\max K_q\le N$. Suppose that $\hat h(N-k)=0$ for every integer $k$ with $L<k\le N$ and $k\notin K_1\cup\dots\cup K_q$. With $s=\min(q,r)$,
> $$|\hat h(N)|\le\sqrt2\,\rho^{\,\nu-s(w+1)(1-\nu)}\ \ (L=0),\qquad|\hat h(N)|\le\sqrt2\,2^L\rho^{\,\nu-(s(w+1)+2)(1-\nu)}\ \ (L\ge1).$$
> If in addition $\max K_{j-1}\le\eta x_j$ for $2\le j\le q$, this holds with $r=R(\eta)$. So for $L=0$ and $|F|\ge\nu>\frac{R(\eta)(w+1)}{R(\eta)(w+1)+1}$ the inequality of (L\*) holds for all these heads with $C=\sqrt2$ and $\vartheta=\nu-R(\eta)(w+1)(1-\nu)>0$.

The tools are two elementary facts on Gram determinants of reversed partial sums, which may be useful for other heads.

> **Lemma 2.2 (monotonicity in the shift).** For every nonempty finite $T\subset\{0,1,\dots\}$ the function $y\mapsto D(y+T)$, $y=0,1,2,\dots$, is non-decreasing.

> **Lemma 2.3 (nesting).** If $T\subset W$ are nonempty finite sets of nonnegative integers and $0\le y'\le y$, then $D(y+T)/D(y'+T)\le D(y+W)/D(y'+W)$.

*Relation to earlier results.* For $w=0$, Theorem 1 is [SOS, Proposition 11.4] (for $L\ge1$ with the same factor), and Corollary 2 contains [SOS, Theorem H]. For $w\ge1$ all this is new as far as I can tell. *What is not claimed:* (L\*) or N134; any bound for heads with clusters of unbounded width; sharpness of the exponent $s(w+1)$ (it is not sharp in general, Remark 3.3).

## 2. Ledger and proofs

| # | Claim | Tag |
|---|---|---|
| C1 | Lemmas 2.1–2.4, Theorem 1, Corollaries 2 and 3 | [proved], §2 |
| C2 | Remarks 3.1–3.4 | [proved], short proofs in §3 |
| C3 | Numerical test of Lemmas 2.2, 2.3 and Theorem 1 | [numerical], `code_A/check_clusters.py` (400 random cases, no violation) |
| C4 | §4: why other routes stop | discussion |

**Lemma 2.1.** (a) $C_{k+1}=zC_k+\overline{\hat\delta(k+1)}$ for $k\ge0$. (b) For $k>\kappa\ge0$ the part of $C_k$ with frequencies $>\kappa$ is $z^{\kappa+1}C_{k-\kappa-1}$. (c) $C_k$ has degree $k$ and leading coefficient $1$, and $\|C_k\|\le\|\delta\|$; so for every finite nonempty $S$ the matrix $G(S)$ is positive definite, and $D([0,k])=1$. (d) $\widehat{\delta v}(k)=\langle v,C_k\rangle$ for $v\in H^2$, and $\mathrm{cost}_\delta(K)^2=D(K)/D(\{0\}\cup K)$.

*Proof.* (a) and (b) follow from the definition by a change of the summation index. (c) The coefficient of $z^k$ in $C_k$ is $\overline{\hat\delta(0)}=1$, and $\|C_k\|^2=\sum_{i\le k}|\hat\delta(i)|^2$. So $C_0,\dots,C_k$ is a basis of the space $\mathcal P_k$ of polynomials of degree at most $k$, and in the Gram–Schmidt process the residual of $C_j$ with respect to $\mathcal P_{j-1}$ is $z^j$, of norm $1$. (d) $\widehat{\delta v}(k)=\sum_{m\le k}\hat\delta(k-m)\hat v(m)=\langle v,C_k\rangle$; in particular $v(0)=\langle v,C_0\rangle$, since $C_0=1$. The minimum of $\|v\|$ under the conditions $\langle v,C_0\rangle=1$ and $\langle v,C_k\rangle=0$, $k\in K$, is $1/\mathrm{dist}(C_0,\mathrm{span}\{C_k:k\in K\})$, and the square of this distance is $D(\{0\}\cup K)/D(K)$. ∎

**Lemma 2.2.** *Proof.* Let $y\ge0$ and $\lambda=(\overline{\hat\delta(y+1+t)})_{t\in T}$. By Lemma 2.1(a), $C_{y+1+t}=zC_{y+t}+\lambda_t$ with constants $\lambda_t$, and constants are orthogonal to $zH^2$. Hence $\langle C_{y+1+s},C_{y+1+t}\rangle=\langle C_{y+s},C_{y+t}\rangle+\lambda_s\overline{\lambda_t}$, that is
$$G(y+1+T)=G(y+T)+\lambda\lambda^* .\tag{2.1}$$
Since $G(y+T)$ is positive definite, $D(y+1+T)=D(y+T)(1+\lambda^*G(y+T)^{-1}\lambda)\ge D(y+T)$. ∎

**Lemma 2.3.** *Proof.* If $T=W$, there is nothing to prove. Otherwise let $S(y)$ be the Schur complement of the block $G(y+T)$ in $G(y+W)$, so that $D(y+W)=D(y+T)\det S(y)$, and
$$v^*S(y)v=\min_u\,(u,v)^*G(y+W)(u,v)\qquad(v\in\mathbb C^{W\setminus T}),$$
where $u$ runs over $\mathbb C^T$. By (2.1) for $W$, $G(y+1+W)-G(y+W)$ is positive semidefinite. So $S(y+1)-S(y)$ is positive semidefinite, and $\det S(y+1)\ge\det S(y)>0$. Hence $\det S(y')\le\det S(y)$ for $y'\le y$, and
$$\frac{D(y+T)}{D(y'+T)}=\frac{D(y+W)}{D(y'+W)}\cdot\frac{\det S(y')}{\det S(y)}\le\frac{D(y+W)}{D(y'+W)} .\qquad∎$$

**Lemma 2.4 (decoupling).** Let $L\ge0$, let $K_1,\dots,K_q$ be nonempty finite sets of integers with $\min K_1>L$ and $\min K_j>\max K_{j-1}$ for $j\ge2$, and put $\kappa_0=L$, $\kappa_j=\max K_j$, $K=K_1\cup\dots\cup K_q$. Then
$$\mathrm{cost}_\delta([1,L]\cup K)^2\le\mathrm{cost}_\delta([1,L])^2\prod_{j=1}^q\frac{D(K_j)}{D(K_j-\kappa_{j-1}-1)} .$$

*Proof.* By Fischer's inequality for the positive definite matrix $G([1,L]\cup K)$, $D([1,L]\cup K)\le D([1,L])\prod_jD(K_j)$. For the other determinant we use the Gram–Schmidt process in groups. For finite sets $A,B$, $D(A\cup B)=D(A)\det\mathrm{Gram}(P_AC_b:b\in B)$, where $P_A$ is the orthogonal projection onto the orthogonal complement of $\mathrm{span}\{C_a:a\in A\}$. We apply this with $A_{j-1}=[0,L]\cup K_1\cup\dots\cup K_{j-1}$ and $B=K_j$ for $j=1,\dots,q$:
$$D([0,L]\cup K)=D([0,L])\prod_{j=1}^q\det\mathrm{Gram}(P_{A_{j-1}}C_k:k\in K_j).$$
By Lemma 2.1(c) the span of the $C_a$, $a\in A_{j-1}$, is contained in $\mathcal P_{\kappa_{j-1}}$. Let $Q$ be the orthogonal projection onto the orthogonal complement of $\mathcal P_{\kappa_{j-1}}$, that is, $Q$ keeps the frequencies $>\kappa_{j-1}$. Then $Q=QP_{A_{j-1}}$. For any orthogonal projection $Q$ and vectors $u_i$, $\mathrm{Gram}(u_i)-\mathrm{Gram}(Qu_i)=\mathrm{Gram}((1-Q)u_i)$ is positive semidefinite, so $\det\mathrm{Gram}(P_{A_{j-1}}C_k)\ge\det\mathrm{Gram}(QC_k)$, $k\in K_j$. By Lemma 2.1(b), $QC_k=z^{\kappa_{j-1}+1}C_{k-\kappa_{j-1}-1}$, and multiplication by a power of $z$ is an isometry. So $\det\mathrm{Gram}(QC_k:k\in K_j)=D(K_j-\kappa_{j-1}-1)$. Finally $D([1,L])/D([0,L])=\mathrm{cost}_\delta([1,L])^2$ by Lemma 2.1(d) (both sides are $1$ if $L=0$). Divide. ∎

*Proof of Theorem 1.* Let $W=[0,w]$ and $E(y)=D(y+W)$ for $y\ge0$. By Lemma 2.2, $E$ is non-decreasing; by Lemma 2.1(c), $E(0)=1$ and $E(y)\le\prod_{t=0}^w\|C_{y+t}\|^2\le\|\delta\|^{2(w+1)}$ (Hadamard's inequality). Let $K_j=x_j+T_j$; so $T_j\subset W$. With $\kappa_{j-1}$ as in Lemma 2.4 we have $y'_j:=x_j-\kappa_{j-1}-1\ge0$. By Lemma 2.3,
$$\frac{D(K_j)}{D(K_j-\kappa_{j-1}-1)}=\frac{D(x_j+T_j)}{D(y'_j+T_j)}\le\frac{E(x_j)}{E(y'_j)} .$$
For $j\le r$ we use $E(y'_j)\ge E(0)=1$. For $r<j\le q$ we have $y'_j\ge x_{j-r}$ by (1.1), so $E(y'_j)\ge E(x_{j-r})$. Hence
$$\prod_{j=1}^q\frac{D(K_j)}{D(K_j-\kappa_{j-1}-1)}\le\prod_{j\le s}E(x_j)\prod_{r<j\le q}\frac{E(x_j)}{E(x_{j-r})}=\prod_{j=q-s+1}^qE(x_j),$$
because all other factors cancel. Lemma 2.4 and $E(x_j)=D([x_j,x_j+w])\le\|\delta\|^{2(w+1)}$ finish the proof. ∎

*Proof of Corollary 2.* Let $r=R(\eta)$ and $r<j\le q$. By hypothesis $x_{j-i}\le\max K_{j-i}\le\eta\,x_{j-i+1}$ for $1\le i\le r$, so $x_{j-r}\le\eta^rx_j$. Hence $x_j-\max K_{j-1}\ge(1-\eta)x_j>\eta^rx_j\ge x_{j-r}$. These are integers, so $x_j-\max K_{j-1}\ge x_{j-r}+1$, which is (1.1). Apply Theorem 1 with $L=0$. ∎

*Proof of Corollary 3.* The hypotheses remain true if $F$ is replaced by a subset, so let $|F|=\nu$. Let $\Omega$ be the outer function with $|\Omega|=\rho^{-1}$ on $F$, $|\Omega|=1$ on $\mathbb T\setminus F$ and $\Omega(0)>0$; then $\Omega(0)=\rho^{-\nu}$. Put $\psi=\Omega/\Omega(0)$. Then $\hat\psi(0)=1$, $\|\psi\|^2=\nu\rho^{2\nu-2}+(1-\nu)\rho^{2\nu}\le\rho^{-2(1-\nu)}$, and $\psi$ has no zeros in $\mathbb D$. Let $K'=[1,L]\cup K_1\cup\dots\cup K_q$, and let $v$ be a polynomial with $v(0)=1$ and $\widehat{\psi v}(k)=0$ for $k\in K'$. Since $\hat h(N-k)\widehat{\psi v}(k)=0$ for $1\le k\le N$,
$$\hat h(N)=\sum_{k=0}^N\widehat{\psi v}(k)\hat h(N-k)=\int_{\mathbb T}\bar z^Nh\,\psi v,\qquad|\hat h(N)|\le\frac1{\Omega(0)}\Bigl(\int_{\mathbb T}|h|^2|\Omega|^2\Bigr)^{1/2}\|v\|\le\sqrt2\,\rho^\nu\|v\| ,$$
because $\int|h|^2|\Omega|^2\le\rho^{-2}\int_F|h|^2+\int|h|^2\le2$. The minimizer in the definition of $\mathrm{cost}_\psi(K')$ lies in the span of $C_0$ and the $C_k$, $k\in K'$ (proof of Lemma 2.1(d)), so it is a polynomial, and $|\hat h(N)|\le\sqrt2\,\rho^\nu\mathrm{cost}_\psi(K')$. If $L\ge1$, then for $|z|\le\frac12$ the Poisson kernel is at most $3$, so $\log|\psi(z)|=(\int_FP_z-\nu)\log\frac1\rho=((1-\nu)-\int_{\mathbb T\setminus F}P_z)\log\frac1\rho\ge-2(1-\nu)\log\frac1\rho$. By Parseval's identity on $|z|=\frac12$, $\sum_{k\le L}|\widehat{1/\psi}(k)|^2\le4^L\rho^{-4(1-\nu)}$. The polynomial $v=\sum_{k\le L}\widehat{1/\psi}(k)z^k$ has $v(0)=1$ and $\widehat{\psi v}(k)=0$ for $1\le k\le L$, so $\mathrm{cost}_\psi([1,L])\le2^L\rho^{-2(1-\nu)}$. Theorem 1 with $\delta=\psi$ gives $\mathrm{cost}_\psi(K')\le\mathrm{cost}_\psi([1,L])\rho^{-s(w+1)(1-\nu)}$, and the two bounds follow. If the clusters are lacunary, the proof of Corollary 2 gives (1.1) with $r=R(\eta)$. ∎

## 3. Remarks (with proofs)

**3.1. A probabilistic form of the cost.** Let $\varepsilon_0,\varepsilon_1,\dots$ be independent complex Gaussian variables with $\mathbb E\varepsilon_i=0$, $\mathbb E|\varepsilon_i|^2=1$, $\mathbb E\varepsilon_i^2=0$, and $X_k=\sum_{i=0}^k\hat\delta(i)\varepsilon_{k-i}$: a moving average process that starts at time $0$. Then $\mathbb E\overline{X_s}X_t=\langle C_s,C_t\rangle$, up to conjugation, so $D(S)$ is the determinant of the covariance matrix of $(X_s)_{s\in S}$. As $X_0=\varepsilon_0$, Lemma 2.1(d) says
$$\mathrm{cost}_\delta(K)^{-2}=\mathrm{Var}(\varepsilon_0\mid X_k,\ k\in K),\qquad\log\mathrm{cost}_\delta(K)^2=I(\varepsilon_0;(X_k)_{k\in K}),$$
the mutual information in nats. So the conjectured bound $\mathrm{cost}\le c_0e^{B|K|+AM}$ says that $n$ observations of the process carry at most $O(n+M)$ nats of information on the first innovation. Lemma 2.2 says that a block of observations of the process is less uncertain if it is taken later, and Lemma 2.4 is the chain rule combined with the fact that conditioning on all innovations up to time $\kappa_{j-1}$ reduces the uncertainty at least as much as conditioning on the observations up to that time.

**3.2. One innovation gains at most the growth of the partial sums.** For one element, $\mathrm{cost}_\delta(\{k\})=\Gamma(k)/\Gamma(k-1)$ with $\Gamma(x)^2=\sum_{i\le x}|\hat\delta(i)|^2$. For a set $K=\{k_1\}\cup K'$ with $k_1<\min K'$,
$$\mathrm{cost}_\delta(K)\le\mathrm{cost}_\delta(K')\bigl(1+\Gamma(k_1)\,\mathrm{cost}_\delta(K'-k_1)\bigr).$$
Indeed, let $v'$ and $u$ be the minimizers for $K'$ and for $K'-k_1$, and $v=v'-c\,z^{k_1}u$ with $c=\widehat{\delta v'}(k_1)$. Then $v(0)=1$, $\widehat{\delta v}(k_1)=c-c\,\hat\delta(0)u(0)=0$ and $\widehat{\delta v}(k)=-c\,\widehat{\delta u}(k-k_1)=0$ for $k\in K'$; and $|c|=|\langle v',C_{k_1}\rangle|\le\|v'\|\Gamma(k_1)$.

**3.3. The factor $w+1$ is not sharp in general.** Let $m>w\ge1$ and $\delta(z)=g(z^m)$ with $g\in H^2$, $g(0)=1$. Then $\mathrm{cost}_\delta(K)=\mathrm{cost}_g(\{k/m:k\in K,\ m\mid k\})$: $H^2$ is the orthogonal sum of the spaces $z^\varrho H^2(z^m)$, $0\le\varrho<m$, multiplication by $\delta$ maps each of them into itself, and the minimizer has only the component with $\varrho=0$. So for clusters $[mj,mj+w]$ with $j$ in a lacunary set $J$, the cost is $\mathrm{cost}_g(J)\le\|g\|^{R(\eta)}$, while Theorem 1 gives $\|\delta\|^{R(\eta)(w+1)}=\|g\|^{R(\eta)(w+1)}$. The loss comes from Lemma 2.4: there the span of the earlier $C_a$ is replaced by all polynomials of degree at most $\kappa_{j-1}$. On the other hand, the potential $E$ in the proof of Theorem 1 can grow by the full factor $\|\delta\|^{2(w+1)}$: for a singular measure $\mu$ of mass $M$ we have $|\delta_\mu|=e^M$ almost everywhere, and as $y\to\infty$ the matrix $G([y,y+w])$ tends to the Toeplitz matrix of $|\delta_\mu|^2$, that is, to $e^{2M}$ times the unit matrix, so $E(y)\to e^{2(w+1)M}$. So the telescoping argument cannot give a better exponent without a better lower bound for the residuals.

**3.4. Model spaces.** Let $\mu$ be singular with mass $M$ and $\theta=e^{-M}\delta_\mu$, a singular inner function. With $K_\theta=H^2\ominus\theta H^2$,
$$\mathrm{cost}_\mu(K)^{-1}=\mathrm{dist}\bigl(\theta,\ K_\theta+\mathrm{span}\{z^k:k\in K\}\bigr).$$
Proof: $C_k=e^MT_\theta^*z^k$ and $C_0=1=T_\theta^*\theta$, where $T_\theta^*f=P_+(\bar\theta f)$; and $\|T_\theta^*f\|=\mathrm{dist}(f,K_\theta)$, since $T_\theta$ is an isometry with range $\theta H^2$. So the question is how well a singular inner function can be approximated by functions in its own model space plus a sparse polynomial without constant term.

**3.5. What Corollary 3 gives for N134.** In the reduction of [SOS, Lemma 2.7] an interval of length $\ell$ of the spectral set produces head positions in an interval of length at most $4a\ell$, where $a\ge a_k$ depends on how close $|F|$ is to $1$. If one follows the proof of [SOS, Theorem I] with Corollary 3 in place of [SOS, Proposition 11.4], intervals of length at most $c/a_k$ are admissible for every $c<\frac1{4R(\eta)}$, instead of $c<\frac1{4(R(\eta)+3)}$ (choose $w$ large, and $a=(R(\eta)(w+1)+3)a_k$), with a constant $C$ in the exponent that depends on $c$. This is only a better constant, so it is not listed among the claims. If the coefficient of $\log\frac1\rho$ in Corollary 3 did not depend on $w$, one would get N134 for spectral sets that consist of a window next to the origin and intervals of length $c/a$ at lacunary distances, for every constant $c$.

## 4. Other routes and where they stop
The assignment suggested several routes. Here is where each one stops, as precisely as I could find it.

(a) *Rotations and dilations of $\delta$* (Nazarov's proof of Turán's lemma). A combination $\sum_jc_j\delta(e^{i\tau_j}z)$ has the coefficients $\hat\delta(k)\sum_jc_je^{ik\tau_j}$, and one chooses the $c_j$ such that they vanish for $k\in K$. For $\mu=l\chi_E\,dm$, $|\delta|$ changes by the factor $e^l$ at an end point of an interval of $E$. So $|\delta(e^{i\tau}z)|\le e^{C(n+M)}|\delta(z)|$ on most of $E$ only if $\tau$ is smaller than the measure of the set where this fails, times $e^{-2l}$. If all $\tau_j$ lie in $[0,\tau]$ and $\max K\cdot\tau\ll1$, then by Turán's lemma $\sum|c_j|\ge(c/(\tau\max K))^n$. With $\tau\approx e^{-2l}$ this is $e^{2ln}$. Dilations $\delta(r_jz)$ fail in the same way: on $E$, $|\delta(rz)/\delta(z)|=e^{l-P_r[\mu]}$, so $1-r$ must be small enough that $P_r[\mu]\ge l-O(n+M)$ on $E$.

(b) *Removal of one frequency.* The highest one costs $\Gamma(k_n)/\Gamma(k_n-k_{n-1}-1)$ [SOS, proof of Proposition 11.2]; this is $\Gamma(k_n)$ for a consecutive position. The lowest one costs $1+\Gamma(k_1)\mathrm{cost}(K'-k_1)$ (Remark 3.2), which moves the problem to $K'-k_1$, a head that begins near $0$ again.

(c) *A Turán lemma for model spaces.* Remark 3.4 is an equivalent form. For one point mass it becomes a statement on sums of Laguerre functions; there the Bessel asymptotics suggest $e^{Cn}$, but I have no proof, and for measures with many scales no such picture.

(d) *Determinantal processes.* For inner $\theta$, $\mathrm{cost}^2=1/\mathbb P(0\notin J\mid J\cap(-\infty,0)=\emptyset)$ for the projection process $J$ of $\bar\theta\,\mathrm{span}\{z^k:k\in K\}$. Negative association gives $\mathbb P(J\cap(-\infty,0]=\emptyset)\le\mathbb P(J\cap(-\infty,0)=\emptyset)\,\mathbb P(0\notin J)$, that is $\mathrm{cost}^2\ge1/\mathbb P(0\notin J)$, which is the wrong direction.

(e) *A counterexample from many scales.* If the mass $M$ is distributed over scales, the scales share it, and I found no family in which the products over the scales exceed $e^{C(n+M)}$. A heuristic reason: near $0$ a head term at position $k$ gains a factor of order $M/k$, and $\prod_{k\in K}(1+M/k)\le\prod_{k=1}^n(1+M/k)=\binom{n+M}n\le2^{n+M}$ for integers $M$.

## 5. Literature
*Read:* [SOS] (Sections 1.6, 4, 5, 6, 8, 11, 12), [S5, §§1–5]. The facts used here are textbook facts: Fischer's and Hadamard's inequalities, Schur complements, the Gram–Schmidt process. The determinant formula of Lemma 2.1(d) is the formula of Pourahmadi and Bondon for prediction with missing observations, for a process that starts at time $0$ (compare [SOS, Remark 11.3]). *Search* (22 December 2026): two web searches for "Gram determinant" with "partial sums", "monotone", "moving average", "missing observations". Nothing that contains Theorem 1 was found. *Verdict:* Theorem 1 and Corollaries 2 and 3 are new as far as I can tell; Lemma 2.2 is an elementary observation that may be known in the theory of moving average processes.

## 6. Steps to attack first
1. Lemma 2.4: the direction of the inequality for the residuals ($Q=QP_{A}$, so projecting further reduces the Gram matrix), and the identity $QC_k=z^{\kappa+1}C_{k-\kappa-1}$.
2. Lemma 2.3: monotonicity of Schur complements when also the block $G(y+T)$ changes.
3. The telescoping for $q<r$, $r<q<2r$, and with a near block $[1,L]$.
4. Corollary 2: integers, and $x_{j-r}\le\eta^rx_j$ from $\max K_{j-1}\le\eta x_j$.
5. Corollary 3: $\hat h(N-k)\widehat{\psi v}(k)=0$ for all $1\le k\le N$, also for $k\le L$.

## 7. Proposed text for the sheet (after the audit; as a new item (9) in the section "Our progress")

```latex
\item[(9)] \emph{Clusters of low coefficients} (sixth pass). Let $h$, $N$, $\rho$ be as in (4), $\int_F|h|^2\le\rho^2$, $|F|\ge\nu$ with $0<\nu<1$, and let $\eta$, $R(\eta)$ be as in (8). Suppose that
the head is contained in $\{N-k:k\in K_1\cup\dots\cup K_q\}$, where every $K_j$ lies in an interval of length $w$ and $\max K_{j-1}\le\eta\min K_j$ for $2\le j\le q$. Then
$|\hat h(N)|\le\sqrt2\,\rho^{\nu-R(\eta)(w+1)(1-\nu)}$, with no dependence on $q$ or on the number of coefficients. So the inequality in (4) holds for all heads of this kind when
$|F|>\frac{R(\eta)(w+1)}{R(\eta)(w+1)+1}$; inside the clusters the positions are arbitrary, for example consecutive. For $w=0$ this is (8)(a). \emph{Proof.} With the notation in the proof of (8), let
$C_k=\sum_{q\le k}\bar\delta_{k-q}z^q$; the least norm of $v$ is $(D(K)/D(\{0\}\cup K))^{1/2}$, where $D$ is the Gram determinant of the $C_k$. As $C_{k+1}=zC_k+\bar\delta_{k+1}$, a shift of all indices adds a
positive matrix of rank one to the Gram matrix; so $D(y+T)$ is non-decreasing in $y$, and for $T\subset W$ the growth of $D(y+T)$ is at most that of $D(y+W)$. By Fischer's inequality for the numerator, and by
projection to the frequencies above the last cluster in the denominator, the quotient is at most a product over the clusters of quotients $D(x_j+T_j)/D(y_j+T_j)$, where $x_j=\min K_j$ and $y_j\ge x_{j-R(\eta)}$. With $W=\{0,\dots,w\}$ these
quotients telescope, and Hadamard's inequality bounds what is left by $\|\delta\|_2^{2R(\eta)(w+1)}\le\rho^{-2R(\eta)(w+1)(1-\nu)}$.
```
