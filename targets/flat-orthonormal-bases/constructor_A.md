Curated by Paata Ivanisvili

# Flat orthonormal bases and frequency sets of spread $O(N)$ (problem N187) — constructor A

Written 21:13–21:21 PT, 21 December 2026, including a second reading of the whole text (no change of the claims).

**Status: PARTIAL (all claims below PROVED, not yet audited).** For the question of Nazarov, Oberlin and Thiele (sheet N187: is there an absolute $C$ such that every finite $\Xi\subset\mathbb R$ has a $C$-good pair?) we prove a positive answer, with the weight $\mathbf 1_{3I}$, for all frequency sets with $\operatorname{diam}\Xi\le K\cdot\#\Xi$ (interval $I=[0,1]$), with a constant that depends only on $K$. This contains the test case that the sheet calls the smallest open one (two clusters of size $n$ at distance $\asymp n$). The tool is a general theorem on orthonormal bases in $\mathbb F^N$ (Theorem 1). *Not claimed:* anything for $\operatorname{diam}\Xi/\#\Xi\to\infty$; explicit or good constants; an explicit construction of the bases.

## 1. Claims

> **Conventions.** $\mathbb F\in\{\mathbb R,\mathbb C\}$; $\langle\cdot,\cdot\rangle$ is linear in the first argument; $|v|^2=\langle v,v\rangle$. $I=[0,1]$, $3I=[-1,2]$, $L^2(3I)$ with Lebesgue measure. For a multiset $\Xi$ of $N$ real numbers (points $\eta$ with multiplicities $m(\eta)$), $H(\Xi)=\operatorname{span}_{\mathbb C}\{x^re^{i\eta x}:\eta\in\Xi,\ 0\le r<m(\eta)\}$, $\dim H(\Xi)=N$.
>
> **Theorem 1.** For every $B\ge1$ there is $C_1(B)<\infty$ such that: if $\mathcal H$ is a Hilbert space over $\mathbb F$ of dimension $N\ge1$, $Y$ is finite, $a_y\in\mathcal H$, $|a_y|\le1$ $(y\in Y)$ and $\sum_y|\langle v,a_y\rangle|^2\le B|v|^2$ for all $v\in\mathcal H$, then $\mathcal H$ has an orthonormal basis $v_1,\dots,v_N$ with $|\langle v_j,a_y\rangle|\le C_1(B)N^{-1/2}$ for all $j$ and $y$.
>
> **Theorem 2 (absorption).** Let $X\ne\emptyset$, $D\ge1$, let $V$ be a $D$-dimensional inner product space over $\mathbb F$ of bounded functions $X\to\mathbb F$, $f_1,\dots,f_D$ an orthonormal basis and $\frac1D\sum_j\sup_X|f_j|^2\le A^2$. Then $V$ has an orthonormal basis $g_1,\dots,g_D$ with $\sup_X|g_j|\le(4+\sqrt2)A$. It is obtained from $(f_j)$ by a real orthogonal matrix that depends only on the numbers $\sup_X|f_j|$.
>
> **Theorem 3.** For every $K\ge1$ there is $C_3(K)<\infty$ such that for every $N\ge1$ and every multiset $\Xi$ of $N$ real numbers with $\max\Xi-\min\Xi\le KN$ the space $H(\Xi)$ has a basis $u_1,\dots,u_N$, orthonormal in $L^2(3I)$, with $\sup_I|u_j|\le C_3(K)$ for all $j$.
>
> **Corollary 4.** For every $K\ge1$ there is $C_4(K)$ such that for all $n,m\ge1$ and $|D|\le K(n+m)$ the space $\mathcal P_{n-1}\oplus e^{iDx}\mathcal P_{m-1}$ ($\mathcal P_{n+m-1}$ if $D=0$) has a basis, orthonormal in $L^2(3I)$ and bounded by $C_4(K)$ on $I$.

In the language of the sheet, Theorem 3 says: $(\mathbf 1_{3I},(u_j))$ is a $\max(1,C_3(K))$-good pair for $\Xi$.

**Claim ledger.** Theorem 1 [proved]; Theorem 2 [proved]; Theorem 3 [proved, uses Turán's lemma for intervals]; Corollary 4 [proved]; numerical illustration in §8 [numerical, not used].

**External results used.** (E1) Šidák's inequality for Gaussian slabs (statement and short proof in §3). (E2) Turán's lemma for exponential sums with real frequencies on intervals (statement in §6). (E3) If $g\not\equiv0$ is bounded and holomorphic in the upper half-plane and continuous up to $\mathbb R$, then $\log|g(x+iy)|\le\frac1\pi\int_{\mathbb R}\frac{y\log|g(t)|}{(t-x)^2+y^2}dt$ for $y>0$ (standard: $\log|g|$ is subharmonic and bounded above). Nothing else beyond linear algebra and elementary probability.

**Constants.** $C,c$ with or without index are positive absolute constants unless a dependence is shown. $\log$ is the natural logarithm. The fixed absolute constants are
$$C_*=20,\qquad c_0=e^{-12},\qquad S=400 .$$

## 2. The absorption matrix and Theorem 2

**Lemma 2.1 (Haar matrix).** Let $q=2^k$, $k\ge0$. There is a real orthogonal $q\times q$ matrix $W$ whose first column has all entries $q^{-1/2}$ and for which the absolute values of the entries in the other columns have sum at most $\sqrt2+1$ in every row.

*Proof.* For $k=0$ take $W=(1)$. For $k\ge1$ index the columns by $0$ and by the pairs $(l,s)$, $0\le l<k$, $0\le s<2^l$ (this is $1+\sum_{l<k}2^l=q$ columns) and the rows by $i\in\{1,\dots,q\}$. Column $0$ is constant $q^{-1/2}$. Column $(l,s)$ is $+(2^l/q)^{1/2}$ for $sq2^{-l}<i\le(s+\frac12)q2^{-l}$, $-(2^l/q)^{1/2}$ for $(s+\frac12)q2^{-l}<i\le(s+1)q2^{-l}$, and $0$ otherwise. Every column has norm $1$. Column $(l,s)$ has sum $0$, so it is orthogonal to column $0$. Two different columns $(l,s),(l',s')$ with $l\le l'$ either have disjoint supports or $l<l'$ and the support of $(l',s')$ lies in a half of the support of $(l,s)$, where column $(l,s)$ is constant; in both cases they are orthogonal. In row $i$, for each $l$ exactly one $s$ gives a non-zero entry. So the sum in question is $\sum_{l=0}^{k-1}2^{(l-k)/2}<\sum_{j\ge1}2^{-j/2}=\sqrt2+1$. $\square$

**Lemma 2.2 (absorption matrix).** Let $D\ge1$, $s_1,\dots,s_D\ge0$, $A\ge0$ and $\sum_js_j^2\le DA^2$. There is a real orthogonal $D\times D$ matrix $O=(o_{ij})$ with $\sum_j|o_{ij}|s_j\le(4+\sqrt2)A$ for every $i$.

*Proof.* If $A=0$, all $s_j=0$ and $O=\mathrm{Id}$ works. Let $A>0$, $\mathcal L=\{j:s_j>\sqrt2A\}$, $\mathcal S=\{j:s_j\le\sqrt2A\}$. If $\mathcal L=\emptyset$, take $O=\mathrm{Id}$. Otherwise $2A^2\,\#\mathcal L<\sum_{\mathcal L}s_j^2\le DA^2$, so $\#\mathcal L<D/2$ and $\#\mathcal S>D/2$. For $j\in\mathcal L$ let $q_j$ be the unique power of $2$ (with integer exponent) in $[x_j,2x_j)$, $x_j=s_j^2/(4A^2)>\frac12$. Then $q_j\ge x_j>\frac12$, so $q_j\ge1$ is an integer, and
$$\sum_{j\in\mathcal L}(q_j-1)<\sum_{j\in\mathcal L}\frac{s_j^2}{2A^2}\le\frac D2<\#\mathcal S .$$
So there are pairwise disjoint sets $T_j\subset\mathcal S$, $j\in\mathcal L$, with $\#T_j=q_j-1$. Let $O$ be block diagonal: on each block $\{j\}\cup T_j$ it is the matrix $W$ of Lemma 2.1 of order $q_j$, with the first column at $j$; on the remaining indices it is the identity. $O$ is real orthogonal. For a row $i$ in the block of $j$,
$$\sum_{j'}|o_{ij'}|s_{j'}\le q_j^{-1/2}s_j+(\sqrt2+1)\sqrt2A\le2A+(2+\sqrt2)A ,$$
because $q_j\ge s_j^2/(4A^2)$. For the other rows the sum is $s_i\le\sqrt2A$. $\square$

*Proof of Theorem 2.* Apply Lemma 2.2 to $s_j=\sup_X|f_j|$ and put $g_i=\sum_jo_{ij}f_j$. Since $O$ is real orthogonal, $\langle g_i,g_{i'}\rangle=\sum_jo_{ij}o_{i'j}=\delta_{ii'}$, and $|g_i(x)|\le\sum_j|o_{ij}|s_j$. $\square$

## 3. Gaussian preliminaries

For a subspace $V'$ of a Hilbert space over $\mathbb F$, $\dim V'=d'\ge1$, a *standard Gaussian vector* in $V'$ is $G=\sum_{k\le d'}\gamma_kb_k$ with an orthonormal basis $(b_k)$ of $V'$ and independent $\gamma_k$, real $N(0,1)$ if $\mathbb F=\mathbb R$, and $\gamma_k=(\gamma_k'+i\gamma_k'')/\sqrt2$ with independent $N(0,1)$ variables if $\mathbb F=\mathbb C$. The law does not depend on $(b_k)$, and $\mathbb E|\langle G,a\rangle|^2=|P_{V'}a|^2$ for every vector $a$, where $P_{V'}$ is the orthogonal projection.

(3.1) *Lower tail.* $\mathbb E e^{-t|\gamma_k|^2}$ equals $(1+2t)^{-1/2}$ (real) or $(1+t)^{-1}\le(1+2t)^{-1/2}$ (complex), $t\ge0$. So for $0<c\le1$ and $k\ge1$, with $t=1/(2c)$, $\mathbb P(\sum_{j\le k}|\gamma_j|^2\le ck)\le e^{tck}(1+2t)^{-k/2}\le(ec)^{k/2}$.

(3.2) *Upper tail.* $\mathbb E e^{|\gamma_k|^2/4}\le\sqrt2$ in both cases (it is $\sqrt2$ and $4/3$). So $\mathbb P(\sum_{j\le k}|\gamma_j|^2\ge C_*k)\le2^{k/2}e^{-C_*k/4}\le e^{-4.6k}$ for $C_*=20$.

(3.3) *Slabs.* **(E1)** (Z. Šidák, *Rectangular confidence regions for the means of multivariate normal distributions*, J. Amer. Statist. Assoc. 62 (1967), 626–633.) If $(X_1,\dots,X_M)$ is a centred real Gaussian vector (any covariance), then $\mathbb P(|X_i|\le s_i\ \forall i)\ge\prod_i\mathbb P(|X_i|\le s_i)$ for all $s_i\ge0$. *Short proof.* By induction it is enough to show $\mathbb P(|X_1|\le s,\,X'\in\mathcal C)\ge\mathbb P(|X_1|\le s)\,\mathbb P(X'\in\mathcal C)$ for $X'=(X_2,\dots,X_M)$ and a closed symmetric convex set $\mathcal C$. If $X_1=0$ a.s., this is trivial. Otherwise $X'=X_1b+X''$ with a fixed vector $b$ and a centred Gaussian vector $X''$ independent of $X_1$. The function $\varphi(t)=\mathbb P(tb+X''\in\mathcal C)$ is even and log-concave (Prékopa), hence non-increasing in $|t|$, and so is $\mathbf 1_{|t|\le s}$; two non-increasing functions of $|X_1|$ have non-negative covariance.

**Lemma 3.1.** Let $V'$ be a subspace of dimension $d'\ge1$, $\tilde a_y$ $(y\in Y')$ finitely many vectors with $|\tilde a_y|\le1$ and $\sum_y|\langle v,\tilde a_y\rangle|^2\le B'|v|^2$ for $v\in V'$, $B'\ge1$, and let $T=8\log(16B')$. Then $\mathbb P(|\langle G,\tilde a_y\rangle|\le\frac12\sqrt T\ \forall y\in Y')\ge e^{-d'/2}$.

*Proof.* Let $v_y=|P_{V'}\tilde a_y|^2\in[0,1]$. Then $\sum_yv_y=\sum_k\sum_y|\langle b_k,\tilde a_y\rangle|^2\le B'd'$. If $\mathbb F=\mathbb R$, $\langle G,\tilde a_y\rangle\sim N(0,v_y)$ and $\mathbb P(|\langle G,\tilde a_y\rangle|>\frac12\sqrt T)\le2e^{-T/(8v_y)}$ (read as $0$ if $v_y=0$). If $\mathbb F=\mathbb C$, the event $|\langle G,\tilde a_y\rangle|\le\frac12\sqrt T$ contains the two real slabs $|\mathrm{Re}|\le\sqrt{T/8}$, $|\mathrm{Im}|\le\sqrt{T/8}$, and $\mathrm{Re},\mathrm{Im}\sim N(0,v_y/2)$, so each slab fails with probability at most $2e^{-T/(8v_y)}$. By (E1), in both cases the probability in question is at least $\prod_y(1-2e^{-T/(8v_y)})^2$. Since $B'\ge1$, $T\ge8\log16>16$, so $2e^{-T/(8v_y)}\le2e^{-2}<\frac12$, and $-\log(1-x)\le2x$ on $[0,\frac12]$ gives
$$-\log\mathbb P\le8\sum_ye^{-T/(8v_y)} .$$
For $\tau\ge1$ the function $v\mapsto v^{-1}e^{-\tau/v}$ is increasing on $(0,1]$ (its derivative is $e^{-\tau/v}(\tau-v)v^{-3}\ge0$), so $e^{-T/(8v_y)}\le v_ye^{-T/8}=v_y/(16B')$. Hence $-\log\mathbb P\le\frac{8}{16B'}\sum_yv_y\le\frac{d'}2$. $\square$

## 4. A random flat vector that sees every $\tilde a_y$

**Proposition 4.1.** There are absolute constants $C_6\ge1$, $c_6\in(0,1)$ with the following property. Let $R$ be a Hilbert space over $\mathbb F$ of dimension $r\ge1$, $B'\ge1$, $\tilde a_y\in R$ $(y\in Y)$ finitely many vectors with $|\tilde a_y|\le1$ and $\sum_y|\langle v,\tilde a_y\rangle|^2\le B'|v|^2$ for all $v\in R$. Put $\mathcal L=\log_2(32B')\ (\ge5)$. Then there is a probability measure $\mu$ with finite support on the unit sphere of $R$ such that

(a) $|\langle e,\tilde a_y\rangle|^2\le C_6\mathcal L/r$ for all $y\in Y$ and all $e\in\operatorname{supp}\mu$;

(b) $\int|\langle e,\tilde a_y\rangle|^2d\mu(e)\ge c_6/(r\mathcal L^3)$ for every $y\in Y$ with $|\tilde a_y|\ge\frac12$.

Let $T=8\log(16B')\le8\mathcal L$, $Y_1=\{y:|\tilde a_y|\ge\frac12\}$ and
$$\mathcal K=\{w\in R:\ |w|^2\le2C_*r,\ \ |\langle w,\tilde a_y\rangle|^2\le T\ \ \forall y\in Y\}.$$

**Lemma 4.2.** For every probability vector $p=(p_y)_{y\in Y_1}$ there is $w\in\mathcal K$ with $\sum_{y\in Y_1}p_y|\langle w,\tilde a_y\rangle|^2\ge\kappa_*:=c_0/(256\mathcal L^3)$.

*Proof.* **Step 1: levels.** For $l=0,1,2,\dots$ let $Y^l=\{y\in Y_1:2^{-l-1}<p_y\le2^{-l}\}$, $n_l=\#Y^l$, $\omega_l=\sum_{y\in Y^l}p_y$. We only consider $l$ with $n_l\ge1$. Then
$$2^{-l-1}n_l<\omega_l\le2^{-l}n_l,\qquad\sum_l\omega_l=1.\tag{4.1}$$
Let $A_lv=\sum_{y\in Y^l}\langle v,\tilde a_y\rangle\tilde a_y$. This is a positive operator with $0\le A_l\le B'\mathrm{Id}$, rank at most $n_l$ and trace $\sum_{y\in Y^l}|\tilde a_y|^2\in[\frac14n_l,n_l]$. The intervals $(\beta/2,\beta]$, $\beta=2^{-k}B'$, $k=0,\dots,\lfloor\log_2(16B')\rfloor$, cover $(\frac1{16},B']$, and there are at most $\log_2(16B')+1=\mathcal L$ of them. The eigenvalues of $A_l$ that are at most $\frac1{16}$ contribute at most $n_l/16$ to the trace. So the eigenvalues in one of these intervals $(\beta/2,\beta]$ contribute at least $(\frac14-\frac1{16})n_l/\mathcal L=3n_l/(16\mathcal L)$. Fix such a $\beta=\beta(l)$, let $E_l$ be the orthogonal projection onto the span of the corresponding eigenvectors, and $d_l=\operatorname{rank}E_l\ge1$. Then
$$A_l\ge\tfrac12\beta(l)E_l,\qquad\frac{3n_l}{16\mathcal L}\le\beta(l)d_l\le2n_l .\tag{4.2}$$

Let $g=\lceil\log_2(34134\,\mathcal LB')\rceil$. Since $\log_2B'=\mathcal L-5$, $\log_2\mathcal L\le0.54\mathcal L$ and $\mathcal L\ge5$, we have $g\le1+15.06+0.54\mathcal L+\mathcal L-5\le6\mathcal L$. Divide the levels $l$ into at most $\mathcal Lg$ classes according to the value of $\beta(l)$ and to $l$ modulo $g$. One class $\mathfrak L$ satisfies $\sum_{l\in\mathfrak L}\omega_l\ge1/(\mathcal Lg)\ge1/(6\mathcal L^2)$. Let $\beta$ be the common value of $\beta(l)$, $l\in\mathfrak L$. Call $l\in\mathfrak L$ *bad* if $d_l<SB'\sum_{i\in\mathfrak L,\,i<l}d_i$, and *good* otherwise ($S=400$). For a bad $l$, by (4.1) and (4.2),
$$\omega_l\le2^{-l}n_l\le2^{-l}\tfrac{16\mathcal L}3\beta d_l\le2^{-l}\tfrac{16\mathcal L}3SB'\sum_{i\in\mathfrak L,\,i<l}\beta d_i\le2^{-l}\tfrac{16\mathcal L}3SB'\sum_{i\in\mathfrak L,\,i<l}2n_i\le\tfrac{64}3\mathcal LSB'\sum_{i\in\mathfrak L,\,i<l}2^{-(l-i)}\omega_i .$$
For fixed $i$ the differences $l-i$, $l\in\mathfrak L$, $l>i$, are distinct positive multiples of $g$, so $\sum_l2^{-(l-i)}\le2\cdot2^{-g}$. Hence $\sum_{l\text{ bad}}\omega_l\le\frac{128}3\mathcal LSB'2^{-g}\sum_{\mathfrak L}\omega_i\le\frac12\sum_{\mathfrak L}\omega_i$ by the choice of $g$ ($\frac{256}3\cdot400<34134$). So the good levels $l_1<l_2<\dots<l_J$ satisfy
$$\sum_{i=1}^J\omega_{l_i}\ge\frac1{12\mathcal L^2},\qquad d_i\ge SB'\sum_{i'<i}d_{i'}\quad(1\le i\le J),\tag{4.3}$$
where from now on $d_i:=d_{l_i}$, $E_i:=E_{l_i}$, $A_i:=A_{l_i}$. Let $U_0=\{0\}$ and $U_i=\operatorname{ran}E_1+\dots+\operatorname{ran}E_i$. By (4.3), $\dim U_{i-1}\le\sum_{i'<i}d_{i'}\le d_i/(SB')$, and $\dim U_i-\dim U_{i-1}\le d_i$.

**Step 2: construction.** We construct successively $w_i\in U_i\ominus U_{i-1}$, $i=1,\dots,J$, such that with $S_i=w_1+\dots+w_i$ ($S_0=0$)

(i) $|\langle S_i,\tilde a_y\rangle|^2\le T$ for all $y\in Y$; (ii) $|w_i|^2\le C_*d_i$; (iii) $|E_iS_i|^2\ge c_0d_i$.

Suppose $w_1,\dots,w_{i-1}$ are constructed. The $w$'s are pairwise orthogonal, so $|S_{i-1}|^2\le C_*\sum_{i'<i}d_{i'}\le C_*d_i/(SB')$. Let $Z=\{y\in Y:|\langle S_{i-1},\tilde a_y\rangle|^2>T/4\}$. By the Bessel hypothesis
$$\#Z\le\frac4TB'|S_{i-1}|^2\le\frac{4C_*}{TS}d_i\le\frac{d_i}{100},$$
since $T\ge8\log16>22$. Let $P$ be the projection onto $U_i\ominus U_{i-1}$, $Q=\operatorname{span}\{P\tilde a_y:y\in Z\}$, and $V'=(U_i\ominus U_{i-1})\ominus Q$. Since $P_{V'}=P_{U_i}-P_{U_{i-1}}-P_Q$, $\operatorname{ran}E_i\subset U_i$ and $0\le E_i\le\mathrm{Id}$,
$$\operatorname{tr}(E_iP_{V'})\ge d_i-\dim U_{i-1}-\dim Q\ge d_i\bigl(1-\tfrac1{400}-\tfrac1{100}\bigr)\ge0.98d_i.\tag{4.4}$$
In particular $V'\ne\{0\}$, and $\dim V'\le d_i$. Let $G$ be a standard Gaussian vector in $V'$. We use three events.

* $\Omega_1$: $|\langle G,\tilde a_y\rangle|\le\frac12\sqrt T$ for all $y\in Y$. By Lemma 3.1, $\mathbb P(\Omega_1)\ge e^{-d_i/2}$.
* $\Omega_2$: $|G|^2\le C_*d_i$. By (3.2) (adding variables if $\dim V'<d_i$), $\mathbb P(\Omega_2^c)\le e^{-4.6d_i}$.
* $\Omega_3$: $|E_iG|^2\ge c_0d_i$. The operator $P_{V'}E_iP_{V'}$ on $V'$ has eigenvalues $\sigma_k\in[0,1]$ with eigenvectors $b_k$, $k\le\dim V'\le d_i$, and $\sum\sigma_k\ge0.98d_i$ by (4.4). If $k_0$ of them are at least $\frac12$, then $0.98d_i\le k_0+\frac12(d_i-k_0)$, so $k_0\ge0.96d_i$. In the basis $(b_k)$, $|E_iG|^2=\langle E_iG,G\rangle=\sum\sigma_k|\gamma_k|^2\ge\frac12\sum_{k:\sigma_k\ge1/2}|\gamma_k|^2$. By (3.1) with $c=2c_0/0.96$, $\mathbb P(\Omega_3^c)\le\mathbb P(\sum_{k_0\text{ terms}}|\gamma_k|^2\le2c_0d_i)\le(2ec_0/0.96)^{k_0/2}\le(6c_0)^{0.48d_i}\le e^{-4.8d_i}$, because $6c_0<e^{-10.2}$ and $10.2\cdot0.48>4.8$.

Since $e^{-d_i/2}>e^{-4.6d_i}+e^{-4.8d_i}$ for $d_i\ge1$, there is a realization of $G$ in $\Omega_1\cap\Omega_2\cap\Omega_3$. The three events are invariant under $G\mapsto-G$. Let $w_i=\pm G$ with the sign for which $\operatorname{Re}\langle E_iS_{i-1},E_iw_i\rangle\ge0$. Then $|E_iS_i|^2\ge|E_iS_{i-1}|^2+|E_iG|^2\ge c_0d_i$, which is (iii); (ii) is $\Omega_2$. For (i): if $y\in Z$, then $\langle w_i,\tilde a_y\rangle=\langle w_i,P\tilde a_y\rangle=0$ because $w_i\in U_i\ominus U_{i-1}$ and $w_i\perp Q$, so $\langle S_i,\tilde a_y\rangle=\langle S_{i-1},\tilde a_y\rangle$ and (i) holds by (i) for $i-1$ (for $i=1$, $Z=\emptyset$). If $y\notin Z$, then $|\langle S_i,\tilde a_y\rangle|\le\frac12\sqrt T+\frac12\sqrt T$.

**Step 3: conclusion.** Let $w=S_J$. Then $|w|^2=\sum|w_i|^2\le C_*\sum_{i\le J}d_i\le C_*(1+\frac1S)d_J\le2C_*r$, so $w\in\mathcal K$ by (i). For $i'>i$ we have $w_{i'}\perp U_{i'-1}\supset U_i\supset\operatorname{ran}E_i$, so $E_iw_{i'}=0$ and $E_iw=E_iS_i$. By (4.2), (iii) and (4.1),
$$\sum_{y\in Y^{l_i}}|\langle w,\tilde a_y\rangle|^2=\langle A_iw,w\rangle\ge\tfrac12\beta|E_iw|^2\ge\tfrac12c_0\beta d_i\ge\frac{3c_0}{32\mathcal L}n_{l_i}\ge\frac{3c_0}{32\mathcal L}2^{l_i}\omega_{l_i} .$$
Since $p_y>2^{-l_i-1}$ on $Y^{l_i}$, (4.3) gives $\sum_yp_y|\langle w,\tilde a_y\rangle|^2\ge\frac{3c_0}{64\mathcal L}\sum_i\omega_{l_i}\ge\frac{3c_0}{64\mathcal L}\cdot\frac1{12\mathcal L^2}=\frac{c_0}{256\mathcal L^3}$. $\square$

*Proof of Proposition 4.1.* If $Y_1=\emptyset$, (b) is empty; the argument below then works with $m=1$, $w^1=0$. Let $Y_1\ne\emptyset$, $\mathcal Q=\{(|\langle w,\tilde a_y\rangle|^2)_{y\in Y_1}:w\in\mathcal K\}\subset\mathbb R^{Y_1}$. $\mathcal K$ is compact, so $\mathcal Q$ and $\operatorname{conv}\mathcal Q$ are compact. *Claim:* $\operatorname{conv}\mathcal Q$ contains a point all of whose coordinates are at least $\kappa_*$. Otherwise $\operatorname{conv}\mathcal Q$ is disjoint from the closed convex set $\{x:x_y\ge\kappa_*\ \forall y\}$, and there are $p\in\mathbb R^{Y_1}\setminus\{0\}$ and $t\in\mathbb R$ with $p\cdot q<t\le p\cdot x$ for all $q\in\mathcal Q$ and all $x$ with $x_y\ge\kappa_*$. The second inequality forces $p_y\ge0$ for all $y$; normalize $\sum p_y=1$. With $x=(\kappa_*,\dots,\kappa_*)$ we get $p\cdot q<\kappa_*$ for all $q\in\mathcal Q$, against Lemma 4.2. So there are $w^1,\dots,w^m\in\mathcal K$ and $\theta_s>0$, $\sum\theta_s=1$, with $\sum_s\theta_s|\langle w^s,\tilde a_y\rangle|^2\ge\kappa_*$ for all $y\in Y_1$.

Next, there is $u\in R$ with $|u|^2=8C_*r$ and $|\langle u,\tilde a_y\rangle|^2\le(2C_*/c_0)T$ for all $y$: for a standard Gaussian vector $G$ in $R$ the event of Lemma 3.1 (with $V'=R$) has probability at least $e^{-r/2}$, and $\mathbb P(|G|^2<c_0r)\le(ec_0)^{r/2}=e^{-5.5r}$ by (3.1); so some realization satisfies $|G|^2\ge c_0r$ and $|\langle G,\tilde a_y\rangle|^2\le T/4$; put $u=(8C_*r)^{1/2}G/|G|$.

Since $|w^s|\le(2C_*r)^{1/2}=\frac12|u|$, we have $(2C_*r)^{1/2}\le|w^s\pm u|\le3(2C_*r)^{1/2}$. Let $\mu$ give mass $\theta_s/2$ to each of $e_{s,\pm}=(w^s\pm u)/|w^s\pm u|$. Then $|\langle e_{s,\pm},\tilde a_y\rangle|^2\le(2C_*r)^{-1}\bigl(1+(2C_*/c_0)^{1/2}\bigr)^2T$, which gives (a) since $T\le8\mathcal L$. For $y\in Y_1$, by the parallelogram identity for numbers,
$$\int|\langle e,\tilde a_y\rangle|^2d\mu\ge\frac1{18C_*r}\sum_s\theta_s\tfrac12\bigl(|\langle w^s+u,\tilde a_y\rangle|^2+|\langle w^s-u,\tilde a_y\rangle|^2\bigr)\ge\frac1{18C_*r}\sum_s\theta_s|\langle w^s,\tilde a_y\rangle|^2\ge\frac{\kappa_*}{18C_*r},$$
which gives (b). (The constants of (a) and (b) are absolute; decrease $c_6$ if necessary so that $c_6<1\le C_6$.) $\square$

## 5. Proof of Theorem 1

Let $\mathcal H,(a_y),B$ be as in Theorem 1. For a subspace $R\subset\mathcal H$ let $\kappa(R)=\max_y|P_Ra_y|^2\le1$; if $R'\subset R$, then $\kappa(R')\le\kappa(R)$. For $\kappa\in(0,1]$ let $\mathcal L(\kappa)=\log_2(32B/\kappa)\ge5$. We use:

(5.1) $\kappa\mapsto\kappa\mathcal L(\kappa)$ is increasing on $(0,1]$ (its derivative is $\mathcal L(\kappa)-1/\log2>0$).

(5.2) $\sum_y|P_Ra_y|^2\le B\dim R$ (sum the Bessel inequality over an orthonormal basis of $R$).

**Lemma 5.1 (one halving).** There are absolute constants $C_7,C_8\ge1$, $c_7\in(0,\frac12)$ such that the following holds. Let $R\subset\mathcal H$, $r=\dim R$, $\kappa_0=\kappa(R)>0$, $\mathcal L=\mathcal L(\kappa_0)$ and $r\ge C_7\mathcal L^4(\mathcal L+\log_2r)$. Then there are orthonormal vectors $e_1,\dots,e_n\in R$, $n=\lceil r/2\rceil$, such that $\max_y|\langle e_i,a_y\rangle|^2\le C_8\kappa_0\mathcal L/r$ for all $i\le n$, and $\kappa(R')\le(1-c_7\mathcal L^{-3})\kappa_0$ for $R'=R\ominus\operatorname{span}\{e_1,\dots,e_n\}$.

*Proof.* We choose $e_1,\dots,e_n$ at random, one after the other. Let $R_i=R\ominus\operatorname{span}\{e_1,\dots,e_i\}$, $r_i=r-i$, $\kappa_i=\kappa(R_i)$; for $0\le i\le n-1$ we have $r_i\ge r-n+1>r/2$. Given $e_1,\dots,e_i$, if $\kappa_i>0$ we draw $e_{i+1}$ from the measure $\mu$ of Proposition 4.1 for the space $R_i$, the vectors $\tilde a_y=\kappa_i^{-1/2}P_{R_i}a_y$ and $B'=B/\kappa_i\ge1$. The hypotheses hold: $|\tilde a_y|\le1$, and $\sum_y|\langle v,\tilde a_y\rangle|^2=\kappa_i^{-1}\sum_y|\langle v,a_y\rangle|^2\le B'|v|^2$ for $v\in R_i$. If $\kappa_i=0$, let $e_{i+1}$ be any unit vector of $R_i$. By (a), $\langle e_{i+1},a_y\rangle=\kappa_i^{1/2}\langle e_{i+1},\tilde a_y\rangle$, (5.1) and $\kappa_i\le\kappa_0$,
$$\max_y|\langle e_{i+1},a_y\rangle|^2\le\frac{C_6\kappa_i\mathcal L(\kappa_i)}{r_i}\le D_0:=\frac{2C_6\kappa_0\mathcal L}r .$$
This is the first assertion with $C_8=2C_6$, for every outcome.

Let $\lambda=c_6\kappa_0/(16r\mathcal L^3)$, $c_7=c_6/128$, $\theta=c_7\mathcal L^{-3}<\frac12$. Note $\lambda\le D_0$. For $y\in Y$ let $X_i=|P_{R_i}a_y|^2$; then $X_0\le\kappa_0$ and $X_{i+1}=X_i-\xi_{i+1}$, $\xi_{i+1}=|\langle e_{i+1},a_y\rangle|^2$. Let $\mathcal A_y$ be the event $X_n>(1-\theta)\kappa_0$. Suppose $0\le i\le n-1$ and $X_i>(1-\theta)\kappa_0$. Then $\kappa_i\ge X_i>\frac12\kappa_0$, so $\mathcal L(\kappa_i)\le\mathcal L+1\le2\mathcal L$, and $|\tilde a_y|^2=X_i/\kappa_i>\frac12$, so (b) applies to $y$:
$$\mathbb E[\xi_{i+1}\mid e_1,\dots,e_i]\ge\kappa_i\frac{c_6}{r_i\mathcal L(\kappa_i)^3}\ge\frac{\kappa_0}2\cdot\frac{c_6}{8r\mathcal L^3}=\lambda .$$
Let $\eta_{i+1}=\xi_{i+1}$ if $X_i>(1-\theta)\kappa_0$ and $\eta_{i+1}=\lambda$ otherwise. Then $0\le\eta_{i+1}\le D_0$ and $\mathbb E[\eta_{i+1}\mid e_1,\dots,e_i]\ge\lambda$ always. By convexity $e^{-\eta/D_0}\le1-(1-e^{-1})\eta/D_0$ for $0\le\eta\le D_0$, so $\mathbb E[e^{-\eta_{i+1}/D_0}\mid e_1,\dots,e_i]\le\exp(-0.63\lambda/D_0)$, and by induction $\mathbb E\exp(-\sum_{i\le n}\eta_i/D_0)\le\exp(-0.63n\lambda/D_0)$. Markov's inequality gives
$$\mathbb P\Bigl(\sum_{i=1}^n\eta_i\le\frac{n\lambda}4\Bigr)\le\exp\Bigl(-\frac{n\lambda}{3D_0}\Bigr).$$
On $\mathcal A_y$ we have $X_i\ge X_n>(1-\theta)\kappa_0$ for all $i\le n$, so $\eta_i=\xi_i$ for all $i$ and $\sum\eta_i=X_0-X_n<\theta\kappa_0=c_6\kappa_0/(128\mathcal L^3)\le n\lambda/4$ (as $n\ge r/2$). Hence $\mathbb P(\mathcal A_y)\le\exp(-n\lambda/(3D_0))\le\exp(-c_9r/\mathcal L^4)$ with $c_9=c_6/(192C_6)$, because $n\lambda/D_0\ge\frac r2\cdot\frac{c_6}{16r\mathcal L^3}\cdot\frac r{2C_6\mathcal L}=\frac{c_6r}{64C_6\mathcal L^4}$. If $\mathcal A_y$ is not empty, then $|P_Ra_y|^2>(1-\theta)\kappa_0\ge\frac12\kappa_0$; by (5.2) there are at most $2Br/\kappa_0$ such $y$. So the probability that some $\mathcal A_y$ occurs is at most $\frac{2Br}{\kappa_0}\exp(-c_9r/\mathcal L^4)$, and $\log\frac{2Br}{\kappa_0}<\mathcal L+\log_2r$. With $C_7=1/c_9$ this probability is less than $1$. For an outcome in which no $\mathcal A_y$ occurs, $\kappa(R')=\max_y|P_{R_n}a_y|^2\le(1-\theta)\kappa_0$. $\square$

*Proof of Theorem 1.* We may assume that not all $a_y$ vanish. Put $R^{(0)}=\mathcal H$. As long as $\kappa(R^{(s)})>0$ and $r_s\ge C_7\mathcal L_s^4(\mathcal L_s+\log_2r_s)$, where $r_s=\dim R^{(s)}$ and $\mathcal L_s=\mathcal L(\kappa(R^{(s)}))$, apply Lemma 5.1 to $R^{(s)}$ and let $R^{(s+1)}$ be the space $R'$; so $r_{s+1}=\lfloor r_s/2\rfloor$. The condition fails for $r_s=1$, so the process stops at some $R^{(\sigma)}$, $\sigma\ge0$. (If $r_s\geq2$ then $r_{s+1}\ge1$.) All chosen vectors together with an arbitrary orthonormal basis of $R^{(\sigma)}$ form an orthonormal basis $(v_j')$ of $\mathcal H$. Let $s_j=\max_y|\langle v_j',a_y\rangle|$. We bound $\Sigma=\sum_js_j^2$. Write $\kappa_s=\kappa(R^{(s)})=32B\,2^{-\mathcal L_s}$ (when positive) and $x_0=\log_2(32B)\ge5$; since $\kappa_s\le1$, $\mathcal L_s\ge x_0$.

*Halving steps.* Step $s<\sigma$ contributes at most $\lceil r_s/2\rceil C_8\kappa_s\mathcal L_s/r_s\le C_8\kappa_s\mathcal L_s$. By Lemma 5.1, $\mathcal L_{s+1}=\mathcal L_s-\log_2(\kappa_{s+1}/\kappa_s)\ge\mathcal L_s-\log_2(1-c_7\mathcal L_s^{-3})\ge\mathcal L_s+c_7\mathcal L_s^{-3}$ (or $\kappa_{s+1}=0$ and the process stops). So for every $k\ge0$ at most $1+(x_0+k+1)^3/c_7$ indices $s$ satisfy $x_0+k\le\mathcal L_s<x_0+k+1$, and for these $\kappa_s\mathcal L_s\le32B\,2^{-x_0-k}(x_0+k+1)=2^{-k}(x_0+k+1)$. Hence the halving steps contribute at most
$$C_8\sum_{k\ge0}2^{-k}(x_0+k+1)\Bigl(1+\frac{(x_0+k+1)^3}{c_7}\Bigr)=:F_1(B)<\infty .$$

*The rest.* If $\kappa_\sigma=0$, the basis of $R^{(\sigma)}$ contributes $0$. Otherwise it contributes at most $r_\sigma\kappa_\sigma$, and $r_\sigma<C_7\mathcal L_\sigma^4(\mathcal L_\sigma+\log_2r_\sigma)$. Since $\log_2r\le2\sqrt r$ for $r\ge1$, $r_\sigma\le C_7\mathcal L_\sigma^5+2C_7\mathcal L_\sigma^4\sqrt{r_\sigma}$, hence $r_\sigma\le2C_7\mathcal L_\sigma^5+16C_7^2\mathcal L_\sigma^8\le18C_7^2\mathcal L_\sigma^8$ (if $\alpha\le\beta'+\gamma'\sqrt\alpha$ with $\alpha,\beta',\gamma'\geq0$, then $\alpha\le2\beta'+\gamma'^2\cdot4$: either $\gamma'\sqrt\alpha\le\alpha/2$ and $\alpha\le2\beta'$, or $\sqrt\alpha<2\gamma'$). So the contribution is at most $18C_7^2\mathcal L_\sigma^8\cdot32B2^{-\mathcal L_\sigma}\le F_2(B):=18C_7^2\sup_{x\ge x_0}x^82^{-(x-x_0)}<\infty$.

So $\Sigma\le F(B):=F_1(B)+F_2(B)$, which depends only on $B$. Apply Lemma 2.2 with $D=N$ and $A=(F(B)/N)^{1/2}$, and let $v_i=\sum_jo_{ij}v_j'$. This is an orthonormal basis of $\mathcal H$, and $|\langle v_i,a_y\rangle|\le\sum_j|o_{ij}|s_j\le(4+\sqrt2)F(B)^{1/2}N^{-1/2}$. $\square$

*Remark.* $F(B)=O(\log^8(8B))$, so $C_1(B)=O(\log^4(8B))$. We do not optimize this.

## 6. Exponential sums

Let $\Xi$ be a multiset of $N$ real numbers. $H(\Xi)$ is invariant under translations, because $(x+s)^re^{i\eta(x+s)}$ is a combination of $x^ke^{i\eta x}$, $k\le r$.

**Lemma 6.1 (Borwein–Erdélyi).** For $f\in H(\Xi)$, $x\in\mathbb R$ and $\delta>0$: $|f(x)|^2\le\frac N\delta\int_{x-\delta}^{x+\delta}|f|^2$.

*Proof.* Let $u_1,\dots,u_N$ be an orthonormal basis of $H(\Xi)$ in $L^2([0,\delta])$ (restriction to $[0,\delta]$ is injective, since the elements of $H(\Xi)$ are entire functions). As $\int_0^\delta\sum|u_j|^2=N$, there is $t_0\in[0,\delta]$ with $\sum|u_j(t_0)|^2\le N/\delta$, so $|h(t_0)|^2\le\frac N\delta\int_0^\delta|h|^2$ for $h\in H(\Xi)$. Take $h(t)=f(t+x-t_0)$; the interval $[x-t_0,x-t_0+\delta]$ lies in $[x-\delta,x+\delta]$. $\square$ (P. Borwein, T. Erdélyi, Proc. Amer. Math. Soc. 134 (2006), 3243–3246.)

**(E2) Turán's lemma.** If $p(t)=\sum_{k=1}^nc_ke^{i\lambda_kt}$ with real $\lambda_k$ and $J\subset J'$ are bounded intervals, $|J|>0$, then $\sup_{J'}|p|\le(4e|J'|/|J|)^{n-1}\sup_J|p|$. (P. Turán, *Eine neue Methode in der Analysis und deren Anwendungen*, Budapest 1953; in this form in F. L. Nazarov, Algebra i Analiz 5 (1993), no. 4, §1.1.)

**Lemma 6.2 (Bernstein inequality).** There is an absolute constant $C_B\ge1$ such that for $\Xi\subset[-\Lambda,\Lambda]$, $f\in H(\Xi)$, $x\in\mathbb R$, $\delta>0$: $|f'(x)|\le C_B(\Lambda+\frac N\delta)\max_{[x-\delta,x+\delta]}|f|$.

*Proof.* *Sets.* Let $\Xi$ be a set, $x=0$ (translation), $M=\max_{[-\delta,\delta]}|f|$, $f\ne0$; dividing by $M$ we may assume $M=1$ ($M>0$ since $f$ is entire). For real $t$ with $|t|>\delta$, (E2) with $J=[-\delta,\delta]$ and $J'\supset J\cup\{t\}$, $|J'|=|t|+\delta$, gives $\log|f(t)|\le(N-1)\log(2e(|t|+\delta)/\delta)$. The function $g(z)=e^{i\Lambda z}f(z)$ is bounded in the upper half-plane, because $|e^{i(\Lambda+\xi)z}|\le1$ there for $\xi\ge-\Lambda$, and $|g|=|f|$ on $\mathbb R$. By (E3) for $g$, for $|x_0|\le\delta/2$ and $y>0$,
$$\log|f(x_0+iy)|-\Lambda y\le\frac1\pi\int_{\mathbb R}\frac{y\log|f(t)|}{(t-x_0)^2+y^2}dt\le\frac{4y(N-1)}\pi\int_{|t|>\delta}\log\Bigl(\frac{2e(|t|+\delta)}\delta\Bigr)\frac{dt}{t^2}=C\frac{(N-1)y}\delta ,$$
since $\log|f|\le0$ on $[-\delta,\delta]$ and $|t-x_0|\ge|t|/2$ for $|t|>\delta$. The same bound with $|y|$ holds for $y<0$ (consider $\overline{f(\bar z)}$, whose frequencies are $-\xi$). So $|f|\le e^{1+C}$ on the disc $|z|\le\varrho:=\min\{\frac\delta2,(\Lambda+\frac N\delta)^{-1}\}$, and Cauchy's estimate gives $|f'(0)|\le e^{1+C}\varrho^{-1}\le e^{1+C}(\frac2\delta+\Lambda+\frac N\delta)\le3e^{1+C}(\Lambda+\frac N\delta)$.

*Multisets.* Let $\Xi\subset[-\Lambda,\Lambda]$ be a multiset and $f\in H(\Xi)$. The functions $x^re^{i\eta x}$ are limits, uniformly with derivatives on bounded sets, of linear combinations of $e^{i(\eta+sh)x}$, $s=0,\dots,r$, as $h\to0$ ($(ih)^{-r}\Delta_h^r$ applied to $\eta\mapsto e^{i\eta x}$). So $f$ is such a limit of elements $f_h\in H(\Xi_h)$, where $\Xi_h$ is a set of $N$ points in $[-\Lambda-Nh,\Lambda+Nh]$, $h>0$ small. Pass to the limit $h\to0$. $\square$ (With the constant $\Lambda+2e(N+1)/\delta$ and for sets this is T. Erdélyi, *Inequalities for exponential sums*, Sb. Math. 208 (2017), 433–464, Theorem 8.1; we do not need the better constant.)

**Lemma 6.3.** Let $\Xi\subset[-\Lambda,\Lambda]$, $f\in H(\Xi)$, $J$ a bounded interval and $\delta>0$. Then $\|f'\|_{L^2(J)}\le C_B(\Lambda+\frac N\delta)\|f\|_{L^2(J+[-\delta,\delta])}$.

*Proof.* Let $g\in L^2(J)$, $\|g\|=1$, and $F(t)=\int_Jf(x+t)\overline{g(x)}dx$. For $f(x)=x^re^{i\eta x}$ we get $F(t)=\sum_{k\le r}\binom rkt^ke^{i\eta t}\int_Jx^{r-k}e^{i\eta x}\bar g$, so $F\in H(\Xi)$ for every $f\in H(\Xi)$. By Lemma 6.2 at $0$, $|\int_Jf'\bar g|=|F'(0)|\le C_B(\Lambda+\frac N\delta)\max_{|t|\le\delta}|F(t)|$ and $|F(t)|\le\|f(\cdot+t)\|_{L^2(J)}\le\|f\|_{L^2(J+[-\delta,\delta])}$. Take the supremum over $g$. $\square$

**Lemma 6.4.** If $Q$ is an interval of length $h>0$, $y\in Q$ and $f\in C^1(Q)$, then $|f(y)|^2\le\frac2h\int_Q|f|^2+2h\int_Q|f'|^2$.

*Proof.* $|f(y)|\le|f(t)|+\int_Q|f'|$ for $t\in Q$; square, use $(a+b)^2\le2a^2+2b^2$, average over $t\in Q$ and use Cauchy–Schwarz. $\square$

## 7. Proof of Theorem 3 and Corollary 4

Let $\Xi$ be a multiset of $N$ points with $\operatorname{diam}\Xi\le KN$, $K\ge1$. Multiplication by $e^{-icx}$, $c$ the midpoint of $[\min\Xi,\max\Xi]$, maps $H(\Xi)$ onto $H(\Xi-c)$ and preserves the inner product of $L^2(3I)$ and the moduli of functions. So assume $\Xi\subset[-\Lambda,\Lambda]$, $\Lambda=KN/2$. Let $\mathcal H=H(\Xi)$ with the inner product of $L^2(3I)$, and $\|\cdot\|$ its norm. For $x\in3I$ let $d(x)=\min(x+1,2-x)\in[0,\frac32]$ be the distance to the end points; $d\ge1$ on $I$. For $x$ in the interior of $3I$ let $\varphi_x\in\mathcal H$ be the vector with $f(x)=\langle f,\varphi_x\rangle$ for $f\in\mathcal H$. By Lemma 6.1 with $\delta=d(x)$,
$$\|\varphi_x\|^2=\sup_{\|f\|\le1}|f(x)|^2\le N/d(x).\tag{7.1}$$

**The net.** Let $d_j=\frac32\,2^{-j}$ and $S_j=\{x\in3I:\frac12d_j<d(x)\le d_j\}$ for $0\le j\le j_*:=\lfloor\log_2(3N/2)\rfloor$. Then $d_j\ge\frac1N$ for $j\le j_*$, and $\bigcup_{j\le j_*}S_j=\{d>\frac12d_{j_*}\}\supset\{d\ge\frac1N\}$, because $\frac12d_{j_*}<\frac1N$. $S_0$ is an interval of length $\frac32$; for $j\ge1$, $S_j$ consists of two intervals of length $\frac12d_j$, one near each end point. Let $c_1\in(0,\frac1{16}]$ be an absolute constant, chosen below, and
$$h_j=\frac{c_1}{\Lambda+N/d_j}\le\frac{c_1d_j}N\le\frac{d_j}{16}.$$
Divide every interval of $S_j$ into intervals $Q$ of equal length $|Q|\in(\frac12h_j,h_j]$, and choose one point $y_Q\in Q$. Let $Y$ be the finite set of all $y_Q$, for all $j\le j_*$. For $y\in Y$, $y\in S_j$, put
$$a_y=\tfrac12d_jN^{-1/2}\varphi_y .$$

**(1) $|a_y|\le1$.** By (7.1), $\|a_y\|^2\le\frac14d_j^2N^{-1}\cdot\frac N{d(y)}\le\frac12d_j\le\frac34$.

**(2) Bessel inequality.** Let $f\in\mathcal H$ and $S_j^*=\{x\in3I:\frac14d_j\le d(x)\le\frac54d_j\}$. By Lemma 6.4,
$$\sum_{y\in Y\cap S_j}|f(y)|^2\le\frac4{h_j}\int_{S_j}|f|^2+2h_j\int_{S_j}|f'|^2 .$$
Apply Lemma 6.3 to each interval $J$ of $S_j$ with $\delta=\frac14d_j$. For $x\in S_j$ and $|t|\le\frac14d_j$ we have $\frac14d_j\le d(x+t)\le\frac54d_j$ (the function $d$ is $1$-Lipschitz on $3I$, and $x+t\in3I$ since $d(x)>|t|$), so $J+[-\delta,\delta]\subset S_j^*$; for $j\ge1$ the two enlarged intervals are disjoint, because the enlargement of the left one lies in $\{x\le-1+\frac54\cdot\frac34\}$, to the left of the centre $\frac12$ of $3I$, and the other one is its mirror image. Hence $\int_{S_j}|f'|^2\le16C_B^2(\Lambda+N/d_j)^2\int_{S_j^*}|f|^2$, and with the definition of $h_j$
$$\sum_{y\in Y\cap S_j}|f(y)|^2\le\Bigl(\frac4{c_1}+32C_B^2c_1\Bigr)\Bigl(\Lambda+\frac N{d_j}\Bigr)\int_{S_j^*}|f|^2 .$$
Multiply by $\frac14d_j^2N^{-1}$ and use $d_j^2N^{-1}(\Lambda+N/d_j)=\frac12Kd_j^2+d_j\le3K+3$. A point $x$ lies in $S_j^*$ only if $\frac45d(x)\le d_j\le4d(x)$, which holds for at most $3$ values of $j$. So
$$\sum_{y\in Y}|\langle f,a_y\rangle|^2\le B\|f\|^2,\qquad B:=9\Bigl(\frac1{c_1}+8C_B^2c_1\Bigr)(K+1),$$
and $B\ge1$ depends only on $K$.

**(3) The net controls the maximum.** For $f\in\mathcal H$ let $M=\max_{x\in3I}d(x)|f(x)|$. *Claim:*
$$M\le\max\Bigl\{\|f\|,\ 3N^{1/2}\max_{y\in Y}|\langle f,a_y\rangle|\Bigr\}.\tag{7.2}$$
Let $f\ne0$ and let the maximum be attained at $x_0$; then $d(x_0)>0$. If $d(x_0)\le\frac1N$, then (7.1) gives $M\le d(x_0)(N/d(x_0))^{1/2}\|f\|\le\|f\|$. Let $d(x_0)>\frac1N$. Then $x_0\in S_j$ for some $j\le j_*$, $x_0$ lies in one of the intervals $Q$, and $y=y_Q$ satisfies $|y-x_0|\le h_j\le\frac1{16}d_j$. Let $x$ be between $x_0$ and $y$. For $|t-x|\le\frac18d_j$ we have $|t-x_0|\le\frac3{16}d_j$, so $t\in3I$, $d(t)\ge\frac12d_j-\frac3{16}d_j=\frac5{16}d_j$ and $|f(t)|\le M/d(t)\le\frac{16M}{5d_j}$. Lemma 6.2 with $\delta=\frac18d_j$ gives $|f'(x)|\le8C_B(\Lambda+N/d_j)\frac{16M}{5d_j}$, hence
$$|f(y)-f(x_0)|\le h_j\cdot\frac{128}5C_B\Bigl(\Lambda+\frac N{d_j}\Bigr)\frac M{d_j}=\frac{128}5C_Bc_1\frac M{d_j}.$$
Choose $c_1=1/(128C_B)$ (so $c_1\le\frac1{16}$ as $C_B\ge1$). Then $|f(y)-f(x_0)|\le\frac M{5d_j}$, and $|f(x_0)|=M/d(x_0)\ge M/d_j$, so $|f(y)|\ge\frac{4M}{5d_j}$ and $|\langle f,a_y\rangle|=\frac12d_jN^{-1/2}|f(y)|\ge\frac25N^{-1/2}M$. This proves (7.2).

**(4) Conclusion.** By (1), (2) and Theorem 1, $\mathcal H$ has an orthonormal basis $(u_j)$ with $|\langle u_j,a_y\rangle|\le C_1(B)N^{-1/2}$ for all $y\in Y$. By (7.2), $d(x)|u_j(x)|\le\max\{1,3C_1(B)\}$ on $3I$. Since $d\ge1$ on $I$, $\sup_I|u_j|\le C_3(K):=\max\{1,3C_1(B)\}$. This proves Theorem 3. Corollary 4 is the case where $\Xi$ consists of $0$ with multiplicity $n$ and $D$ with multiplicity $m$ ($0$ with multiplicity $n+m$ if $D=0$), $N=n+m$, $\operatorname{diam}\Xi=|D|$. $\square$

*Remark (what the proof gives in addition).* $\sup_{x\in3I}d(x)|u_j(x)|\le C_3(K)$, so the basis is also bounded by $C_3(K)/\varepsilon$ on $[-1+\varepsilon,2-\varepsilon]$. By an affine change of variables: for an arbitrary bounded interval $I$ and $\operatorname{diam}\Xi\le KN/|I|$ there is an orthonormal basis in $L^2(3I)$ with $\sup_I|u_j|\le C_3(K)|I|^{-1/2}$.

## 8. Edge cases and sanity checks

1. *$N=1$.* Theorem 1: $|\langle v_1,a_y\rangle|\le1$. Theorem 3: $H=\mathbb Ce^{i\xi x}$, $u_1=3^{-1/2}e^{i\xi x}$. In §7, $N=1$: $j_*=0$, $S_0=\{d>\frac34\}$, and $\{d\ge1\}\subset S_0$; fine.
2. *$a_y$ an orthonormal basis of $\mathbb F^N$, $B=1$.* The statement is the existence of a unitary (orthogonal) matrix with entries $O(N^{-1/2})$: the Fourier matrix, and for $\mathbb F=\mathbb R$ the matrix of the real Fourier basis of $\mathbb R^N$, with entries at most $(2/N)^{1/2}$. The order $N^{-1/2}$ is optimal: for every orthonormal basis $\sum_j|\langle v_j,a_y\rangle|^2=|a_y|^2$, so $\max_j|\langle v_j,a_y\rangle|\ge|a_y|N^{-1/2}$.
3. *The hypothesis (ii) is needed.* If $Y$ is a fine net of the unit sphere of $\mathbb F^N$, every unit vector has an inner product close to $1$ with some $a_y$; here $B\to\infty$. The proof uses $B$ in Lemma 3.1 ($T\sim\log B'$) and in (4.3).
4. *Where the logarithm of the random rotation disappears.* A Haar-random orthonormal basis gives $C(\log\#Y)^{1/2}N^{-1/2}$. Here the vectors are drawn from the flat part of the Gaussian measure; Lemma 4.2 guarantees that this conditioning does not make the vectors avoid a direction $\tilde a_y$. Without that lemma the maximum $\kappa(R)$ need not decrease, and the sum $\sum_s\kappa_s\mathcal L_s$ over $\log_2N$ halvings would be of order $\log N$.
5. *Polynomials.* For $\Xi=\{0\}$ with multiplicity $N$, Theorem 3 is known with the constant $1$ (Legendre polynomials).
6. *Limits.* Theorem 3 with a set $\Xi$ close to a multiset is compatible with the multiset case, which is proved here directly.
7. *Numerical illustration* (script `code_A/two_cluster.py`, not used in the proof): for $\mathcal P_{n-1}\oplus e^{inx}\mathcal P_{n-1}$ the mean of $\sup_I|u_j|^2$ over the basis was $0.59,0.66,0.87,1.04$ for a random orthonormal basis and $0.38,0.37,0.43,0.46$ for a crude successive choice of flat vectors, $n=6,12,24,48$. The lower bound $\max_I\sum|u_j|^2/N$ is about $0.24$. The script `code_A/absorption_check.py` checks Lemma 2.2 on random data.

## 9. Match with the sheet and what stays open

Verbatim question (N187): "we do not know a construction for such a basis in general" – an orthonormal basis of $\operatorname{span}\{e^{i\xi_jx}\}$ for a perturbed inner product, bounded independently of $N$; known to the authors in the separated case and in the localized case $\xi_N-\xi_1\le C_\epsilon N^{1-\epsilon}|I|^{-1}$.

* *Answered here:* all $\Xi$ with $\xi_N-\xi_1\le KN|I|^{-1}$, $K$ fixed; no perturbation is needed (the inner product of $L^2(3I)$ itself). This contains the localized case of the source, all arithmetic progressions with step $\le K$, and the sheet's test case $\mathcal P_{n-1}\oplus e^{iDx}\mathcal P_{n-1}$ with $D\asymp n$, for clusters of arbitrary sizes $n,m$.
* *Not answered:* $\operatorname{diam}\Xi\gg N$, with a constant independent of $\Xi$. So the question itself stays open. (Existence only; no explicit basis.)

## 10. Literature and novelty

*Searches (21 December 2026):* arXiv API ("uniformly bounded orthonormal", 11; "orthonormal basis" AND "uniformly bounded" AND polynomials, 2; "bounded orthonormal" AND subspace AND "change of density", 0; "leverage score" AND Fourier, 11), web searches on flat orthonormal bases of subspaces, vector balancing and Christoffel functions, MathOverflow and Mathematics Stack Exchange.

* The statement of Theorem 1 is close to two unanswered questions: MathOverflow 156854 (2014, orthonormal basis of a subspace of $\mathbb R^n$ with small $\sum\|v_j\|_\infty^2$) and Mathematics Stack Exchange 5082593 (July 2025, "Rotating vectors to make their entries balanced": unit vectors $v_1,\dots,v_d\in\mathbb C^d$, is there a unitary $U$ with all entries of $Uv_i$ at most $C/\sqrt d$?). Theorem 1 answers the second question for families with a bounded Bessel constant.
* Absorption: A. M. Olevskii, *Fourier Series with Respect to General Orthogonal Systems*, Springer, 1975, and R. I. Ovsepian, A. Pełczyński, *On the existence of a fundamental total and bounded biorthogonal sequence …*, Studia Math. 54 (1975), 149–159, use Haar matrices for this purpose; J. Bourgain, arXiv:1506.05694, §3, and several recent preprints on spheres contain versions of Theorem 2. The proof in §2 is self-contained; no novelty is claimed for Theorem 2.
* Gaussian measure of slabs and vector balancing: E. D. Gluskin (1989), A. A. Giannopoulos, Studia Math. 122 (1997), 225–234 (one flat vector in a subspace). The passage from one flat vector to a basis with control of the remaining kernel (Lemma 4.2, Lemma 5.1) was not found in the literature.
* Verdict: Theorems 1 and 3 and Corollary 4 NEW AS FAR AS WE CAN TELL; Theorem 2 KNOWN in substance; Lemmas 6.1–6.4 known or routine.

## 11. Steps an auditor should attack hardest

1. Lemma 4.2, Step 1: the choice of $\beta(l)$, of the class $\mathfrak L$ and the removal of the bad levels (the constants in the display for bad $l$).
2. Lemma 4.2, Step 2: that conditioning on $\Omega_1$ (probability only $\ge e^{-d_i/2}$) is compatible with $\Omega_3$; the role of $Z$; $E_iw=E_iS_i$.
3. Lemma 5.1: the union bound over $y$ and the measurability of the switch from $\xi$ to $\eta$.
4. The summation over the halvings: the number of $s$ with $\mathcal L_s\in[x_0+k,x_0+k+1)$.
5. Lemma 6.2: the use of Turán's lemma for $|t|>\delta$ and the uniformity in $N$ and $\Lambda$.
6. §7 (2), (3): behaviour of the net near the end points of $3I$.

## 12. Proposed sheet text (LaTeX)

```latex
\item[(8)] \emph{Frequency sets of spread $O(N)$.} For every $K$ there is $C(K)$ such that every multiset $\Xi$ of $N$ real numbers with
$\max\Xi-\min\Xi\le KN$ has a $C(K)$-good pair with $w=\mathbf 1_{3I}$. In particular $\mathcal P_{n-1}\oplus e^{iDx}\mathcal P_{m-1}$,
$|D|\le K(n+m)$, has a uniformly bounded orthonormal basis; this settles the test case of two equal clusters at distance $\asymp n$.
The proof is not constructive. It rests on a general theorem: if $a_y\in\mathbb C^N$, $|a_y|\le1$ and $\sum_y|\langle v,a_y\rangle|^2\le B|v|^2$,
then $\mathbb C^N$ has an orthonormal basis $(v_j)$ with $|\langle v_j,a_y\rangle|\le C(B)N^{-1/2}$. The basis vectors are chosen one after
the other from the part of the Gaussian measure where all inner products are small; a multi-scale argument and a separation argument show
that such vectors can be chosen so that no $a_y$ is avoided; so the reproducing kernel of the remaining space decreases, the
\emph{average} of $\max_y|\langle v_j,a_y\rangle|^2$ is $O_B(1/N)$, and Haar matrices (Olevskii's absorption) make the bound uniform.
Open: frequency sets whose spread is much larger than their number.
```

## 13. Errata after the audit (22 December 2026, 00:21 PT; credits, wording and remarks; no statement and no proof is changed)

The hostile audit (`audit_hostile_A.md`) and the blind reconstruction of level 1 (`blind_reconstruction_A.md`, own complete proofs) found Theorems 1–3 and Corollary 4 correct as stated. The following texts replace or complete the places named in them.

**F1 (§10, literature to be added).** *Olevskii's problem.* For $B=1$ Theorem 1 says: every matrix $0\le G\le I$ of rank $N$ is the Gram matrix of functions on $(0,1)$ that are constant on the intervals $((j-1)/N,j/N)$ and bounded by an absolute constant. A. M. Olevskii (*Fourier Series with Respect to General Orthogonal Systems*, Springer 1975, p. 58) asked whether *some* functions in $L^\infty(0,1)$, bounded by an absolute constant, have the Gram matrix $G$. The question was repeated by B. S. Kashin and S. J. Szarek (C. R. Acad. Sci. Paris 336 (2003), 931–936; Proc. Steklov Inst. Math. 243 (2003), 227–233), G. Pisier (Bull. Amer. Math. Soc. 49 (2012), 237–323, Remark 3.7) and B. S. Kashin (Russian Math. Surveys 77 (2022), 171–173), and it was solved with the constant 1 in the preprint L. Liehr, M. A. Taylor, P. Yu, *Grothendieck's theorem for Bessel sequences*, arXiv:2608.12280 (August 2026). *Flat vectors that see every direction:* K. Ball, M. Prodromou, *A sharp combinatorial version of Vaaler's theorem*, Bull. London Math. Soc. 41 (2009), 853–858, Theorems 1 and 3; so one flat vector is known with the constant 1, and new in Proposition 4.1 is the logarithmic dependence on $B'$. The last sentence of the third bullet of §10 should read: "A whole orthonormal basis (equivalently: $N$ atoms in Olevskii's problem) was not found in the literature."

**F2 (§10, first bullet).** As stated, both questions (MathOverflow 156854, Mathematics Stack Exchange 5082593) have a negative answer: nets of spheres in dimension about $\log d$ (this is the lower bound of Kashin and Szarek 2003). Theorem 1 gives positive results: for families with a bounded Bessel constant, and $\sum_j\|v_j\|_\infty^2\le C$ for every subspace. The same nets show that $C_1(B)\ge c(\log B)^{1/2}$.

**F3 (§8.4).** Read: a Haar-random orthonormal basis gives $C(\log(2N\#Y))^{1/2}N^{-1/2}$.

**F4 (§8.7).** For $n=24$ and $n=48$ the script works with the numerically visible part of the space, of dimension 46 and 83 instead of 48 and 96.

**F5 (references).** Gluskin: *Extremal properties of orthogonal parallelepipeds and their applications to the geometry of Banach spaces*, Math. USSR-Sb. 64 (1989), 85–96. Giannopoulos (Studia Math. 122 (1997), 225–234) treats signed sums, not one flat vector in a subspace; for the latter cite Ball–Prodromou, Theorem 3.

**F6 (§12).** The proposed text is replaced by the text on the sheet N187.

**Remarks.** (a) Hypothesis (i) of Theorem 1 follows from (ii) up to the factor $B^{1/2}$. So the case $B=1$ gives, with an absolute constant: if $\sum_y|\langle v,a_y\rangle|^2\le B|v|^2$ for all $v$, there is an orthonormal basis with $|\langle v_j,a_y\rangle|\le C(B/N)^{1/2}$. (b) The bound in part (A1) of `constructor_A2.md`, $C_1(B)\le C(1+\log B)^4$, was checked by the audit, whose second proof of Lemma 4.2 gives $O(\log^2(8B))$; the blind reconstruction proves $C_1(B)=C(1+\log B)^{1/2}$, which is the exact order, and $C_3(K)=C(1+\log K)^{1/2}$. (c) The statement of §9 that the question itself stays open is superseded by `constructor_A2.md`.
