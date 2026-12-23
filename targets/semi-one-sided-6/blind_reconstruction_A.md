Curated by Paata Ivanisvili

# Blind reconstruction A of `targets/semi-one-sided-6/blind_statements_A.md` (level 1)

Statements file: md5 `7928ac87dc7b48cab6676015fb8fb365`. Started 10:59 PT, 22 December 2026; all proofs written by 11:04 PT; final version 11:09 PT.

## 0. What was read

Before the proofs were written: only the statements file and the rules. After 11:05 PT, for Section 12: `paper/semi-one-sided` and `targets/semi-one-sided-5`. Not opened at any time: `constructor_A.md`, `SKETCH.md`, `blind_hints_A.md`, audit files and code of the folder `semi-one-sided-6`. Level 2 was not needed. The proofs in Sections 2–9 were not changed after 11:05 PT, except that a superfluous hypothesis ($g_i\le y_i$) was deleted in Lemma 3.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| 1 (Lemma 2.2), 2 (Lemma 2.3) | **VALID**, Section 3 |
| 3 (Theorem 1) | **VALID**, Section 5 |
| 4 (Corollary 2) | **VALID**, Section 6 |
| 5 (Corollary 3) | **VALID**, Section 7 |
| 6 (Theorem 4) | **VALID**, Section 8 |
| 7 (Corollary 5) | **VALID**, Section 9 |

No correction of the statements is needed.

## 2. Gram determinants

All index sets are finite. For vectors $U=(u_1,\dots,u_n)$ of a Hilbert space let $\Gamma(U)$ be the determinant of the Gram matrix; $\Gamma(\emptyset)=1$. $P_U$ is the orthogonal projection onto the span of $U$. For Hermitian matrices $A\le B$ means that $B-A$ is positive semidefinite.

**(G1)** $\Gamma$ does not change if a linear combination of the other vectors is added to one of the vectors.

**(G2)** $\Gamma(U\cup V)=\Gamma(U)\,\Gamma((1-P_U)V)$. The Gram matrix of $(1-P_U)V$ is at most that of $V$, so $\Gamma(U\cup V)\le\Gamma(U)\Gamma(V)$. If $Q$ is an orthogonal projection with $QU=0$, then $Q(1-P_U)V=QV$, so the Gram matrix of $(1-P_U)V$ is at least that of $QV$, and $\Gamma(U\cup V)\ge\Gamma(U)\Gamma(QV)$.

**(G3)** Let $0<A\le B$ be Hermitian matrices, and let $A_T,B_T$ be the principal submatrices with the index set $T$. Then $\det A\le\det B$ and $\dfrac{\det A}{\det A_T}\le\dfrac{\det B}{\det B_T}$.
*Proof.* $\det B=\det A\,\det(1+A^{-1/2}(B-A)A^{-1/2})\ge\det A$. We have $\det A=\det A_T\det(A/A_T)$ with the Schur complement $A/A_T$, and $x^*(A/A_T)x=\min_u\binom ux^{\!*}A\binom ux$. So $0<A/A_T\le B/B_T$, and the first part gives the second one. (For $T=\emptyset$ it is the first part.) $\square$

## 3. Statements 1 and 2

For $v\in H^2$ we have $\widehat{\delta v}(k)=\sum_{m=0}^k\hat\delta(k-m)\hat v(m)=\langle v,C_k\rangle$. $C_k$ is a polynomial of degree $k$ with leading coefficient $\overline{\hat\delta(0)}=1$, and $C_0=1$. So finitely many of the $C_k$ are linearly independent, and $D(S)>0$ for all $S$.

Let $Q_n$ be the orthogonal projection of $H^2$ onto $z^nH^2$. For $n,t\ge0$ the coefficient of $z^{n+m}$ in $C_{n+t}$ is $\overline{\hat\delta(t-m)}$, $0\le m\le t$. Hence
$$Q_nC_{n+t}=z^nC_t .\tag{3.1}$$
For a set $T$ of nonnegative integers let $G_y(T)=(\langle C_{y+s},C_{y+t}\rangle)_{s,t\in T}$, so $D(y+T)=\det G_y(T)$. Let $0\le y'\le y$. By (3.1) with $n=y-y'$ and $y'+t$ in place of $t$, $G_{y'}(T)$ is the Gram matrix of the projections $Q_{y-y'}C_{y+t}$. So
$$0<G_{y'}(T)\le G_y(T).\tag{3.2}$$

*Statement 1* is (3.2) with the first part of (G3). *Statement 2:* let $A=G_{y'}(W)$ and $B=G_y(W)$. By (3.2) $0<A\le B$, and the second part of (G3) is $\frac{D(y'+W)}{D(y'+T)}\le\frac{D(y+W)}{D(y+T)}$. $\square$

## 4. The cost

**Lemma 1.** (a) For a nonempty finite set $K$ of positive integers
$$\mathrm{cost}_\delta(K)^2=\frac{D(K)}{D(K-1)},\qquad K-1=\{k-1:k\in K\}.$$
The minimum is attained by one function $v_K$. It is a linear combination of $C_0$ and the $C_k$, $k\in K$, so it is a polynomial of degree at most $\max K$. For $K=\emptyset$ let $v_\emptyset=1$.
(b) $D([0,n])=1$ for $n\ge0$.
(c) If $U,V$ are nonempty sets of nonnegative integers and $n=\max U<\min V$, then $D(U)\,D(V-n-1)\le D(U\cup V)\le D(U)\,D(V)$.
(d) $1\le D(S)\le\|\delta\|^{2\#S}$, and $\|\delta\|\ge1$.

*Proof.* (a) The conditions are $\langle v,C_0\rangle=1$ and $\langle v,C_k\rangle=0$, $k\in K$. The solution with the least norm is $v_K=u/\|u\|^2$, where $u$ is the component of $C_0$ orthogonal to $\{C_k\}_{k\in K}$; its norm is $1/\|u\|$. By (G2) $\|u\|^2=D(\{0\}\cup K)/D(K)$. By (3.1) with $n=1$ we have $C_k=zC_{k-1}+\text{const}$ for $k\ge1$. We subtract the constants, which are multiples of $C_0=1$ (G1). Since $1\perp zC_{k-1}$, we get $D(\{0\}\cup K)=D(K-1)$.
(b) $C_0,\dots,C_n$ arise from $1,z,\dots,z^n$ by a triangular matrix with ones on the diagonal.
(c) The upper bound is in (G2). For the lower bound use (G2) with $Q=Q_{n+1}$: $Q$ annihilates polynomials of degree $\le n$, and $Q_{n+1}C_v=z^{n+1}C_{v-n-1}$ by (3.1).
(d) $\|C_k\|^2=\sum_{m\le k}|\hat\delta(m)|^2$ is between $1$ and $\|\delta\|^2$. The upper bound follows from (c) (Hadamard), the lower one from the lower bound in (c), by induction on $\#S$. $\square$

**Lemma 2 (one more cluster).** Let $A$ be a finite set of positive integers and $n=\max A$ ($n=0$ if $A=\emptyset$). Let $K$ be a nonempty finite set of integers, $x=\min K>n$, $T=K-x$, $g=x-n-1\ge0$. Then
$$\frac{\mathrm{cost}_\delta(A\cup K)^2}{\mathrm{cost}_\delta(A)^2}\le\frac{D(x+T)}{D(g+T)} .$$

*Proof.* If $A=\emptyset$, this is Lemma 1(a) (with equality), since $K-1=g+T$. Let $A\ne\emptyset$. Then $\mathrm{cost}_\delta(A\cup K)^2=D(A\cup K)/D((A-1)\cup(K-1))$. By Lemma 1(c) the numerator is at most $D(A)D(K)$. The denominator is at least $D(A-1)\,D\bigl((K-1)-(n-1)-1\bigr)=D(A-1)\,D(K-n-1)$, and $K-n-1=g+T$. $\square$

**Lemma 3 (the product telescopes).** Let $m\ge0$, $w\ge0$, $r\ge1$, let $0<y_1<\dots<y_m$ and $g_1,\dots,g_m\ge0$ be integers, and let $T_1,\dots,T_m$ be nonempty subsets of $[0,w]$. Suppose that $g_i\ge y_{i-r}$ for $r<i\le m$. Then, with $\sigma=\min(m,r)$,
$$\prod_{i=1}^m\frac{D(y_i+T_i)}{D(g_i+T_i)}\ \le\ \prod_{i=m-\sigma+1}^mD([y_i,y_i+w])\ \le\ \|\delta\|^{2\sigma(w+1)} .$$

*Proof.* Let $E_i=D([y_i,y_i+w])$. Let $y_i'=0$ for $i\le r$ and $y_i'=y_{i-r}$ for $i>r$. Then $y_i'\le g_i$ and $y_i'\le y_i$. By Statement 1, and by Statement 2 for $T_i\subset[0,w]$,
$$\frac{D(y_i+T_i)}{D(g_i+T_i)}\le\frac{D(y_i+T_i)}{D(y_i'+T_i)}\le\frac{D([y_i,y_i+w])}{D([y'_i,y'_i+w])}=\begin{cases}E_i,&i\le r,\\E_i/E_{i-r},&i>r;\end{cases}$$
here $D([0,w])=1$ was used. If $m\le r$, the product is at most $\prod_{i\le m}E_i$. If $m>r$, it is at most $\prod_{i\le m}E_i\big/\prod_{i\le m-r}E_i=\prod_{i>m-r}E_i$. The last inequality is Lemma 1(d). $\square$

## 5. Statement 3

Let $A_0=[1,L]$ and $A_j=A_0\cup K_1\cup\dots\cup K_j$. Let $n_0=L$ and $n_j=\max K_j$, so $n_{j-1}=\max A_{j-1}$ (or $0$ if $A_{j-1}=\emptyset$) and $n_{j-1}<x_j$. Put $T_j=K_j-x_j\subset[0,w]$ and $g_j=x_j-n_{j-1}-1\in[0,x_j]$. By Lemma 2, used for $j=1,\dots,q$,
$$\mathrm{cost}_\delta(A_q)^2\le\mathrm{cost}_\delta([1,L])^2\prod_{j=1}^q\frac{D(x_j+T_j)}{D(g_j+T_j)} .$$
By hypothesis $g_j\ge x_{j-r}$ for $r<j\le q$. So Lemma 3 with $m=q$, $y_j=x_j$ gives both inequalities. $\square$

## 6. Statement 4

*The condition on the distances.* Let $\max K_{j-1}\le\eta x_j$ for $2\le j\le q$ and $r=R(\eta)$. As $\eta<1$, $\max K_{j-1}<x_j$. Since $x_{j-1}\le\max K_{j-1}\le\eta x_j$, we have $x_i\le\eta^{j-i}x_j$ for $i\le j$. Let $r<j\le q$, or more generally let $j\ge2$ and $1\le i\le j-r$. Then
$$x_i\le\eta^{j-i}x_j\le\eta^rx_j<(1-\eta)x_j\le x_j-\max K_{j-1} .\tag{6.1}$$
These are integers, so $x_i\le x_j-\max K_{j-1}-1$. With $i=j-r$ this is the condition of Statement 3.

Statement 3 with $L=0$ gives $\mathrm{cost}_\delta(K_1\cup\dots\cup K_q)\le\|\delta\|^{s(w+1)}\le\|\delta\|^{R(\eta)(w+1)}$, because $s\le R(\eta)$ and $\|\delta\|\ge1$. $\square$

## 7. Statement 5

**Lemma 4 (duality).** Let $\delta\in H^\infty$, $\hat\delta(0)=1$, $h\in H^2$, $N\ge1$, let $K\subset[1,N]$, and suppose that $\hat h(N-k)=0$ for all $k\in[1,N]\setminus K$. Then $|\hat h(N)|\le\|h\delta\|\,\mathrm{cost}_\delta(K)$.

*Proof.* Let $v=v_K$ and $u=\delta v\in H^2$. Then $\hat u(0)=1$ and $\hat u(k)=0$ for $k\in K$. The function $hu\in H^1$ has the $N$th coefficient $\sum_{k=0}^N\hat h(N-k)\hat u(k)=\hat h(N)$, since for $1\le k\le N$ one of the two factors vanishes. So $|\hat h(N)|\le\int|h\delta||v|\,dm\le\|h\delta\|\|v\|$. $\square$

**Lemma 5 (choice of $\delta$).** Let $\nu,F,\rho,h$ be as in Statement 5. There is $\delta\in H^\infty$ without zeros in $\mathbb D$ such that $\delta(0)=1$ and
$$\|h\delta\|\le\sqrt2\,\rho^\nu,\qquad\|\delta\|\le\|\delta\|_\infty\le\rho^{-(1-\nu)},\qquad\max_{|z|=1/2}\frac1{|\delta(z)|}\le\rho^{-2(1-\nu)} .$$

*Proof.* Choose a measurable set $F'\subset F$ with $|F'|=\nu$. Let $\lambda=\log\frac1\rho\ge0$, $\varphi=\lambda(\mathbf 1_{F'}-\nu)$ and $\delta(z)=\exp\int\frac{\zeta+z}{\zeta-z}\varphi(\zeta)\,dm(\zeta)$. As $\int\varphi\,dm=0$, $\delta(0)=1$. On $\mathbb T$ we have $|\delta|=e^\varphi$ almost everywhere, that is, $|\delta|=\rho^{-(1-\nu)}$ on $F'$ and $|\delta|=\rho^\nu$ on $\mathbb T\setminus F'$. So $\|\delta\|_\infty\le\rho^{-(1-\nu)}$ and
$$\|h\delta\|^2\le\rho^{-2(1-\nu)}\int_{F'}|h|^2dm+\rho^{2\nu}\int|h|^2dm\le\rho^{2-2(1-\nu)}+\rho^{2\nu}=2\rho^{2\nu} .$$
Let $|z|=\frac12$. The Poisson kernel $P_z$ is at most $3$, so $\int_{\mathbb T\setminus F'}P_z\,dm\le3(1-\nu)$ and
$$\log\frac1{|\delta(z)|}=-\int P_z\varphi\,dm=\lambda\Bigl(\nu-1+\int_{\mathbb T\setminus F'}P_z\,dm\Bigr)\le2(1-\nu)\lambda .\qquad\square$$

**Lemma 6.** Let $\delta\in H^2$, $\hat\delta(0)=1$, have no zeros in $\{|z|\le\frac12\}$, and let $b=\max_{|z|=1/2}|1/\delta(z)|$. For $f\in H^2$ and $n\ge0$ let $[f]_n=\sum_{k\le n}\hat f(k)z^k$; the notation is also used for functions that are analytic near $\{|z|\le\frac12\}$. Then $\|[f/\delta]_n\|\le2^nb\,\|f\|$ for $f\in H^2$. In particular $\mathrm{cost}_\delta([1,L])\le2^Lb$.

*Proof.* Let $\gamma_k$ be the Taylor coefficients of $f/\delta$. By Parseval's formula on $\{|z|=\frac12\}$
$$\sum_{k\le n}|\gamma_k|^2\le4^n\sum_{k\ge0}4^{-k}|\gamma_k|^2=4^n\int\Bigl|\frac{f(\zeta/2)}{\delta(\zeta/2)}\Bigr|^2dm(\zeta)\le4^nb^2\sum_k4^{-k}|\hat f(k)|^2\le4^nb^2\|f\|^2 .$$
The function $v=[1/\delta]_L$ satisfies $v(0)=1$ and $\delta v=1+O(z^{L+1})$, so it is admissible for $K=[1,L]$, and $\|v\|\le2^Lb$. $\square$

*Proof of Statement 5.* Let $\delta$ be the function of Lemma 5 and $K=[1,L]\cup K_1\cup\dots\cup K_q\subset[1,N]$. By Lemma 4 and Statement 3
$$|\hat h(N)|\le\sqrt2\,\rho^\nu\cdot\mathrm{cost}_\delta([1,L])\cdot\rho^{-(1-\nu)s(w+1)} .$$
For $L=0$ the second factor is $1$; for $L\ge1$ it is at most $2^L\rho^{-2(1-\nu)}$ by Lemmas 5 and 6. The last sentence of the statement was proved in Section 6. $\square$

## 8. Statement 6

**Lemma 7 (an arbitrary cluster).** Let $\delta\in H^\infty$, $\hat\delta(0)=1$, have no zeros in $\{|z|\le\frac12\}$, and let $a,b$ be as in Statement 6. Let $A$ be a finite set of positive integers and $K$ a nonempty finite set of integers with $x=\min K>\max A$ ($x\ge1$ if $A=\emptyset$), and $s=\max K-x+1$. Then
$$\mathrm{cost}_\delta(A\cup K)\le2^{s-1}ab\;\mathrm{cost}_\delta(A) .$$

*Proof.* For $f\in H^2$ let $f_{(x)}=\sum_{k\ge0}\hat f(x+k)z^k$. Consider the linear operator
$$\Lambda v=\bigl[(\delta v)_{(x)}/\delta\bigr]_{s-1}\qquad(v\in H^2).$$
By Lemma 6 $\|\Lambda v\|\le2^{s-1}b\|\delta v\|\le\kappa\|v\|$ with $\kappa=2^{s-1}ab$. If $p$ is a polynomial of degree less than $s$, then $(\delta z^xp)_{(x)}=\delta p$, so
$$\Lambda(z^xp)=p .\tag{8.1}$$
Let $u=v_A$, a polynomial of degree less than $x$ with $u(0)=1$ and $\|u\|=\mathrm{cost}_\delta(A)$. Let $p=\Lambda u$ and $v=u-z^xp$. By (8.1) $\Lambda v=0$. So the Taylor polynomial of degree $s-1$ of $(\delta v)_{(x)}/\delta$ is $0$, hence also that of $(\delta v)_{(x)}$, that is, $\widehat{\delta v}(k)=0$ for $x\le k\le x+s-1$. For $k<x$ we have $\widehat{\delta v}(k)=\widehat{\delta u}(k)$; this is $0$ for $k\in A$. Finally $v(0)=1$. So $v$ is admissible for $A\cup K$, and since $u\perp z^xp$,
$$\mathrm{cost}_\delta(A\cup K)^2\le\|u\|^2+\|p\|^2 .$$
It remains to show that $\|u\|^2+\|p\|^2\le\kappa^2\|u\|^2$. By (8.1) $\Lambda(z^x)=1$, so $\kappa\ge1$; this settles the case $p=0$. Let $p\ne0$ and $\alpha=\|p\|^2/\|u\|^2>0$. By (8.1) $\Lambda(\alpha u+z^xp)=(1+\alpha)p$, so
$$(1+\alpha)^2\|p\|^2\le\kappa^2\bigl(\alpha^2\|u\|^2+\|p\|^2\bigr)=\kappa^2(1+\alpha)\|p\|^2 ,$$
that is, $1+\alpha\le\kappa^2$. $\square$

*Proof of Statement 6.* Let $A_j,n_j,T_j,g_j$ be as in Section 5; now $T_j\subset[0,w]$ only for $j\in\{j_1,\dots,j_m\}$. We write $\mathrm{cost}_\delta(A_q)$ as $\mathrm{cost}_\delta([1,L])$ times the product of the quotients $\mathrm{cost}_\delta(A_j)/\mathrm{cost}_\delta(A_{j-1})$. For $j\in P$ the quotient is at most $2^{s_j-1}ab$ by Lemma 7. For $j=j_i$ its square is at most $D(x_{j_i}+T_{j_i})/D(g_{j_i}+T_{j_i})$ by Lemma 2. By hypothesis $g_{j_i}=x_{j_i}-\max K_{j_i-1}-1\ge x_{j_{i-r}}$ for $r<i\le m$. So Lemma 3, used with $y_i=x_{j_i}$ and with $g_{j_i}$, $T_{j_i}$ in place of $g_i$, $T_i$, bounds the product of these squares by $\|\delta\|^{2\min(m,r)(w+1)}$. This is the inequality.

*The condition for $r=R(\eta)$.* Let $\max K_{j-1}\le\eta x_j$ for $2\le j\le q$ and $r<i\le m$. Then $j_i\ge2$ and $j_{i-r}\le j_i-r$. So (6.1) with $j=j_i$ and $j_{i-r}$ in place of $i$ gives $x_{j_{i-r}}\le x_{j_i}-\max K_{j_i-1}-1$.

*The example.* Since $2\sum_{q\ge1}(\bar\zeta z)^q=\frac{1+\bar\zeta z}{1-\bar\zeta z}-1$, we have $\log\delta(z)=M-\int\frac{1+\bar\zeta z}{1-\bar\zeta z}\,d\mu(\zeta)$ and $|\delta(z)|=\exp\bigl(M-\int P_z\,d\mu\bigr)$. As $P_z\ge0$, $a\le e^M$. As $P_z\le3$ for $|z|=\frac12$, $b\le e^{3M-M}=e^{2M}$. Moreover $\delta(0)=1$, $\delta\in H^\infty$, and $\delta$ has no zeros. $\square$

## 9. Statement 7

Let $\delta$ be the function of Lemma 5 and $K=[1,L]\cup K_1\cup\dots\cup K_q\subset[1,N]$. In the notation of Statement 6 $a\le\rho^{-(1-\nu)}$ and $b\le\rho^{-2(1-\nu)}$, so $ab\le\rho^{-3(1-\nu)}$. By Lemma 6 $\mathrm{cost}_\delta([1,L])\le2^L\rho^{-2\epsilon_L(1-\nu)}$ (for $L=0$ it is $1$). Lemma 4, Lemma 5 and Statement 6 give
$$|\hat h(N)|\le\sqrt2\,\rho^\nu\cdot2^L\rho^{-2\epsilon_L(1-\nu)}\cdot\prod_{j\in P}2^{s_j-1}\rho^{-3(1-\nu)}\cdot\rho^{-(1-\nu)\min(m,r)(w+1)} ,$$
which is the assertion. $\square$

## 10. Special cases and remarks

* *Trivial cases.* For $\delta=1$ (in Statements 5 and 7: $\rho=1$) all costs are $1$. For $P=\emptyset$ Statements 6 and 7 are Statements 3 and 5. The bounds of Statements 5 and 7 are smaller than $1$ only if the exponent of $\rho$ is positive, that is, $\nu>e/(e+1)$, where $e$ is the factor of $1-\nu$, and if $\rho$ is small. So they are statements about sets $F$ of measure close to $1$; the content is that $e$ is bounded independently of the number of clusters outside $P$.
* *The condition on the distances cannot be weakened by $1$* (for $r=1$, $w=0$). Let $\delta=1+\alpha z^x$, $\alpha\ne0$, $K_1=\{x\}$, $K_2=\{2x\}$. Then $x_2-\max K_1-1=x-1$, and $\mathrm{cost}_\delta(\{x,2x\})^2=1+|\alpha|^2+|\alpha|^4>1+|\alpha|^2=D(\{2x\})$.
* *The exponent of $\|\delta\|$ in Statement 3 is optimal* for $q\le r$ and general $\delta$. Let $\delta=1-Az$ and cut $[1,s(w+1)]$ into $s$ intervals of $w+1$ points. Then $\mathrm{cost}_\delta^2=\sum_{k=0}^{s(w+1)}A^{2k}\ge(\|\delta\|^2-1)^{s(w+1)}$. (For $A>1$ this $\delta$ has a zero in $\mathbb D$. So the example says nothing about the exponents in Statement 5.)

**Remark A (more general clusters; one check only).** In Statements 3–7 the interval $[0,w]$ can be replaced by any finite set $W$ of nonnegative integers with $0\in W$, and $w+1$ by $\#W$. The assumption is then $K_j\subset x_j+W$ instead of $K_j\subset[x_j,x_j+w]$; the diameter of $W$ does not enter. Precisely, in Statement 3
$$\mathrm{cost}_\delta([1,L]\cup K_1\cup\dots\cup K_q)^2\le\mathrm{cost}_\delta([1,L])^2\,D(W)^{-s}\prod_{j=q-s+1}^qD(x_j+W)\le\mathrm{cost}_\delta([1,L])^2\,\|\delta\|^{2s\,\#W} .$$
*Proof.* Only Lemma 3 changes. There $E_i=D(y_i+W)$, the quotient with the number $i$ is at most $E_i/D(W)$ for $i\le r$ and $E_i/E_{i-r}$ for $i>r$, the product is $D(W)^{-\sigma}\prod_{i>m-\sigma}E_i$, and $1\le D(W)$, $E_i\le\|\delta\|^{2\#W}$ by Lemma 1(d). $\square$

## 11. Tests (evidence only)

* `check_exact.py` (integer arithmetic, $\delta$ with Gaussian integer coefficients, two seeds): Statements 1 and 2 in 800 random cases each, the formula of Lemma 1(a) in 800 cases (also against a direct minimization), Statement 3 in 3000 cases with the least possible $r$, Statement 4 in 922 cases, Remark A in 3000 cases. No violation; equality occurs. The two examples of Section 10 are confirmed.
* `check_float.py` (three seeds): Statement 6 in 4490 cases with $\delta=\exp(-2\sum\hat\mu(q)z^q)$ for discrete $\mu$, with other zero-free $\delta$, and with polynomials that have zeros in $\frac12<|z|<1$; Lemma 7 in 11187 cases. For Statements 5 and 7 the program computes the exact extremal value of $|\hat h(N)|$ (frequencies up to $N+60$; dual problem of two quadratic constraints) for sets $F$ that are unions of arcs: in all 828 cases it is below both bounds. In the 522 cases with a positive exponent in Statement 5 the quotient of the extremal value and the bound of Statement 5 is at most $0.77$.

## 12. Comparison with the earlier work (read after the proofs)

* `targets/semi-one-sided-5`, Proposition 3(a), has the formula $\mathrm{cost}(K)^2=D(K)/D(K-1)$ and $D\ge1$. So Lemma 1(a) is not new.
* `paper/semi-one-sided`: the case of single points ($w=0$, all $K_j$ with one element) of Statements 3–5 is Theorem H and Section 11 there, with the same exponents $\nu-r(1-\nu)$ and $\nu-(r+2)(1-\nu)$. The proof there constructs $v$ step by step, and a remark gives the proof with Gram determinants. My proof extends the second one. What is needed in addition for $w>0$ is Statement 2: the numerators and the denominators belong to clusters of different shape, and Statement 2 compares both with full intervals.
* New against these texts: clusters with $w>0$ (Statements 2–5), and clusters of arbitrary length without a condition on the distances, each with a factor $2^{s_j-1}ab$ (Statements 6, 7).

## 13. Literature

Searched after the proofs (web, Crossref; 11:06 to 11:09 PT).

* *Standard tools:* Fischer's and Hadamard's inequalities, monotonicity of Schur complements. The duality in Lemma 4 is the usual one for prediction with missing observations (Nakazi 1984; Pourahmadi, Inoue and Kasahara 2007), and the determinant formula is that of Pourahmadi and Bondon (2002). These are credited in `paper/semi-one-sided`.
* *To be checked by the writer of a paper:* P. Bondon, *Influence of missing values on the prediction of a stationary time series*, J. Time Ser. Anal. 26 (2005), no. 4, 519–525. According to its abstract it contains "simple bounds for the prediction error variance", that is, for $\mathrm{cost}_\delta(K)^2$ in another normalization. It is not cited in `paper/semi-one-sided`. I could not open the text (abstract only), so I do not know whether its bounds overlap with Statements 1–4.
* *Neighbouring results:* the theorem of Zygmund and the uniqueness theorem of Mikheev (1975) for series with gaps concern functions whose whole spectrum is lacunary. In Statement 5 only the coefficients below $N$ are restricted.
* No source for Statements 2–7 was found. No text of an older copy of this repository appeared in the searches.

## 14. Files

`code_blind_A/`: `check_exact.py`, `check_exact.out`, `check_float.py`, `check_float.out`. No git command that writes was used.
