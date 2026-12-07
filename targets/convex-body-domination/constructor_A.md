# Constructor A — N032 (P114-Q3): scalar sparse domination versus convex body domination

Notation as in `NOTE.md` §2: ambient $\mathbb R^d$, vector dimension $n$, $\langle\!\langle f\rangle\!\rangle_{L^r(Q)}$, Minkowski dot product $A\cdot B$, $(\mathrm{PW}_n)(C,\eta)$, $(\mathrm F^{r,s}_n)(C,\eta)$, and the scale-free constants $\gamma^{\rm pw}_n$, $\gamma^{r,s}_n$. Real scalars throughout. Tags: [proved], [conditional on X], [numerical], [failed], [open]. "New" means: not found in P114, in Hytönen (JMAA 2024), in Laukkarinen–Lorist (arXiv:2608.24802), or in the literature searches recorded in the openness block.

## Summary of results

* **R1** [proved, elementary] $(\mathrm{PW}_n)(C,\eta)$ holds iff one $\eta$-sparse family dominates $T(\theta\cdot f)$ for all $\theta\in\mathbb R^n$ simultaneously; and $(\mathrm{PW}_n)(C,\eta)\Rightarrow(\mathrm F^{1,1}_n)(\sqrt{\pi/2}\,nC,\eta)$.
* **R2** [proved, new] Lower bound for forms. For the sibling Haar shift $S$ (and for the Hilbert transform $H$), for every $n$: $\gamma^{1,1}_n(S)\ge n/8.6$, $\gamma^{1,1}_n(H)\ge n/20.5$ (and $\ge(1-o(1))\,n/11.5$), and $\gamma^{r,s}_n\ge c_\sigma n$ for $r,s\in[1,2]$, $\sigma=1/r+1/s>1$. Both operators have scalar sparse bounds with absolute constants. Hence the factor $n$ in any "scalar $\Rightarrow$ convex body" theorem is necessary, and the exponent $1+1/r+1/s$ of Laukkarinen–Lorist cannot be lowered below $1$.
* **R3** [proved, new] Lower bound for pointwise domination: $\gamma^{\rm pw}_n(S)\ge\sqrt n/8.7$, $\gamma^{\rm pw}_n(H)\ge\sqrt n/20.5$.
* **R4** [proved; the $n$-dependence is new as far as we know] Dini Calderón–Zygmund operators: $\gamma^{\rm pw}_n(T)\le C_T\,n$ (P114's proof gives $n^2$).
* **R5** [proved; new as far as we know] Dini Calderón–Zygmund operators: $\gamma^{1,1}_n(T)\le C_T\,n\log(n+1)$ (Hytönen's Corollary 5.4 gives $n^{5/2}$ after choosing $\varepsilon\sim1/n$; Laukkarinen–Lorist give $n^3$). Together with R2: $n\lesssim\gamma^{1,1}_n(H)\lesssim n\log(n+1)$.
* **R6** [conditional on hypothesis (H6), an $n$-uniform $\ell^2_n$-valued local sparse form bound] general $T$: $\gamma^{1,1}_n\lesssim n\log(n+1)$.
* **Open**: Q-pw for general $T$; smallest missing lemma (ML) in §5. Gap for CZOs, pointwise: $\sqrt n\lesssim\gamma^{\rm pw}_n\lesssim n$.

---

## 1. Reformulation [proved]

**Proposition 1.1.** Let $T$ be linear, $f\in L^\infty_c(\mathbb R^d;\mathbb R^n)$, $\mathcal S$ an $\eta$-sparse family and $C>0$. The following are equivalent:
(a) $Tf(x)\in C\sum_{Q\in\mathcal S}\langle\!\langle f\rangle\!\rangle_Q\mathbf 1_Q(x)$ for a.e. $x$;
(b) for a.e. $x$ and all $\theta\in\mathbb R^n$: $|T(\theta\cdot f)(x)|\le C\sum_{Q\in\mathcal S,\,Q\ni x}\langle|\theta\cdot f|\rangle_Q$.

*Proof.* $\sum_{Q\in\mathcal S}\langle|f|\rangle_Q\mathbf 1_Q\in L^1_{\rm loc}$ for $f\in L^\infty_c$ (sparse operators are bounded on $L^2$), so for a.e. $x$ the Minkowski series $K_x:=C\sum_{Q\ni x}\langle\!\langle f\rangle\!\rangle_Q$ converges absolutely; $K_x$ is compact, convex, symmetric, with support function $h_{K_x}(\theta)=C\sum_{Q\ni x}\langle|\theta\cdot f|\rangle_Q$. By linearity $\theta\cdot Tf=T(\theta\cdot f)$. By the separation theorem, $Tf(x)\in K_x$ iff $\theta\cdot Tf(x)\le h_{K_x}(\theta)$ for all $\theta$. The exceptional null set may be taken independent of $\theta$: use a countable dense set of $\theta$ and continuity in $\theta$ of both sides. $\square$

So $(\mathrm{PW}_n)$ asks for scalar sparse domination of the $n$-dimensional space $\{\theta\cdot f\}$ by **one** sparse family; the scalar hypothesis provides one family per function.

**Proposition 1.2.** $(\mathrm{PW}_n)(C,\eta)\Rightarrow(\mathrm F^{1,1}_n)(\sqrt{\pi/2}\,n\,C,\eta)$ for $\Lambda(f,g)=\int Tf\cdot g$.

*Proof.* By (b) with $\theta=g(x)$: $|\Lambda(f,g)|\le C\sum_{Q}\int_Q h_{K}(g(x))\,dx$, $K=\langle\!\langle f\rangle\!\rangle_Q$. If $K$ spans a subspace $V$, replace $g$ by its orthogonal projection onto $V$ (this changes neither side). Take $A$ with $B\subset AK\subset\sqrt n B$ (John). Then $h_K(b)=h_{AK}(A^{-T}b)\le\sqrt n|A^{-T}b|$, and with $c_n=\int_{S^{n-1}}|\theta_1|d\sigma$, $|v|=c_n^{-1}\int_{S^{n-1}}|\theta\cdot v|\,d\sigma(\theta)$, so
$\langle|A^{-T}g|\rangle_Q=c_n^{-1}\int h_{A^{-T}L}\,d\sigma\le c_n^{-1}\,AK\cdot A^{-T}L=c_n^{-1}K\cdot L$ with $L=\langle\!\langle g\rangle\!\rangle_Q$ (since $B\subset AK$). Finally $c_n^{-1}=\sqrt\pi\,\Gamma(\frac{n+1}2)/\Gamma(\frac n2)\le\sqrt{\pi n/2}$ (Gautschi's inequality $\Gamma(x+\frac12)\le\sqrt x\,\Gamma(x)$). $\square$

The factor $n$ is sharp up to constants in general (fine coordinates in §2 realize $\langle h_K(g)\rangle_Q\approx\sqrt n$ while $K\cdot L\approx1$; combined with John's $\sqrt n$ this is the source of the gap between R2 and R3). Not used below.

---

## 2. Lower bounds [proved; new]

### 2.1 Test functions

Let $L\ge3$ be an integer, $s_k=2^{-Lk}$ ($1\le k\le n$), $\mathcal D_k$ the dyadic intervals of length $s_k$ contained in $[0,1)$. For $P\in\mathcal D_k$ let $P^{(1)},\dots,P^{(4)}$ be its four quarters, left to right. Define $f_k,g_k:\mathbb R\to\{-1,0,1\}$, zero off $[0,1)$, by their values on the quarters of every $P\in\mathcal D_k$:

* Example S (sibling shift): $f_k=(1,-1,0,0)$, $g_k=(0,0,1,-1)$.
* Example H (Hilbert transform): $f_k=(1,0,-1,0)$, $g_k=(0,1,0,-1)$.

Both satisfy:

* (S1) on $[0,1)$, $|f_k|+|g_k|=1$ (disjoint supports covering $[0,1)$);
* (S2) $f_k,g_k$ are constant on every cell $[m s_k/4,(m+1)s_k/4)$;
* (S3) $\int_Pf_k=\int_Pg_k=0$ for $P\in\mathcal D_k$, and $F_k(x)=\int_0^xf_k$, $G_k(x)=\int_0^xg_k$ take values in $[0,s_k/4]$ on $[0,1]$ (and vanish on $s_k\mathbb Z\cap[0,1]$);
* (S4) $\operatorname{supp}f_k\cap[0,1)$ is the trace of an $s_k$-periodic set of density $\frac12$ (hence so is $\operatorname{supp}g_k\cap[0,1)$).

Write $f=(f_1,\dots,f_n)$, $g=(g_1,\dots,g_n)$ and $P_{r,s}(I)=\langle\!\langle f\rangle\!\rangle_{L^r(I)}\cdot\langle\!\langle g\rangle\!\rangle_{L^s(I)}$ for bounded intervals $I$.

### 2.2 Geometry of the averages

For an interval $J\subset[0,1)$ of length $t$ split $\{1,\dots,n\}$ into
$\mathsf F=\{k:s_k\le t\}$ (fine), $\mathsf T=\{k:t<s_k\le4t\}$ (transition; $|\mathsf T|\le1$ since $2^L>4$), $\mathsf C=\{k:s_k>4t\}$ (coarse), and let $\mathsf N(J)\subset\mathsf C$ be the set of $k$ such that the interior of $J$ contains a point of $\frac{s_k}4\mathbb Z$ (straddled coordinates).

**Lemma 2.1 (splitting).** If $\{1,\dots,n\}=\bigsqcup_\pi\pi$ and $f^\pi=(f_k\mathbf 1_{k\in\pi})_k$, then $P_{r,s}(J)\le\sum_\pi\langle\!\langle f^\pi\rangle\!\rangle_{L^r(J)}\cdot\langle\!\langle g^\pi\rangle\!\rangle_{L^s(J)}$.

*Proof.* $\langle\!\langle f\rangle\!\rangle\subset\sum_\pi\langle\!\langle f^\pi\rangle\!\rangle$ (Minkowski sum) since $\langle\varphi f\rangle=\sum_\pi\langle\varphi f^\pi\rangle$; likewise for $g$; and $a_\pi\cdot b_{\pi'}=0$ for $\pi\ne\pi'$ because they lie in complementary coordinate subspaces. $\square$

**Lemma 2.2 (one coordinate).** $\langle\!\langle f_ke_k\rangle\!\rangle_{L^r(J)}\cdot\langle\!\langle g_ke_k\rangle\!\rangle_{L^s(J)}=\alpha^{1/r}(1-\alpha)^{1/s}$, $\alpha=\langle|f_k|\rangle_J$. This is $\le\beta_{r,s}:=\max_{\alpha\in[0,1]}\alpha^{1/r}(1-\alpha)^{1/s}$; $\beta_{1,1}=\frac14$ and $\beta_{r,s}\le\frac12$ for $r,s\in[1,2]$. It is $0$ if $k\in\mathsf C\setminus\mathsf N(J)$.

*Proof.* For scalar $u$, $\langle\!\langle u\rangle\!\rangle_{L^r(J)}=[-\langle|u|^r\rangle_J^{1/r},\langle|u|^r\rangle_J^{1/r}]$ by Hölder duality; $|f_k|,|g_k|$ are indicators and by (S1) $\langle|g_k|\rangle_J=1-\alpha$. For $r,s\le2$, $\alpha^{1/r}(1-\alpha)^{1/s}\le(\alpha(1-\alpha))^{1/2}\le\frac12$. If $k\in\mathsf C\setminus\mathsf N(J)$, then $J$ lies in one cell of mesh $s_k/4>t$, so by (S2) $f_k,g_k$ are constant on $J$ and by (S1) one of them vanishes there: $\alpha\in\{0,1\}$. $\square$

**Lemma 2.3 (fine block).** For $r,s\in[1,2]$: $\langle\!\langle f^{\mathsf F}\rangle\!\rangle_{L^r(J)}\cdot\langle\!\langle g^{\mathsf F}\rangle\!\rangle_{L^s(J)}\le\rho_L:=\frac34+2^{-L-1}+\frac1{2(2^L-1)}$ ($\rho_3<0.884$).

*Proof.* Since $r\le2$, $\langle\!\langle u\rangle\!\rangle_{L^r(J)}\subset\langle\!\langle u\rangle\!\rangle_{L^2(J)}$ (Hölder: $\langle|\varphi|^2\rangle^{1/2}\le\langle|\varphi|^{r'}\rangle^{1/r'}$), and $\langle\!\langle f^{\mathsf F}\rangle\!\rangle_{L^2(J)}=\mathcal G^{1/2}B$ with the Gram matrix $\mathcal G_{jk}=\langle f_jf_k\rangle_J$ ($j,k\in\mathsf F$), because its support function is $\langle(\theta\cdot f)^2\rangle_J^{1/2}=(\theta^{\!\top}\mathcal G\theta)^{1/2}$. Similarly with $\mathcal H_{jk}=\langle g_jg_k\rangle_J$. So the product is $\|\mathcal G^{1/2}\mathcal H^{1/2}\|\le\|\mathcal G\|^{1/2}\|\mathcal H\|^{1/2}$, and it suffices to show $\|\mathcal G\|,\|\mathcal H\|\le\rho_L$ by Schur's test (maximal absolute row sum).

Diagonal: by (S4), for an $s$-periodic set $E$ of density $\frac12$, writing $t=qs+\rho'$ with $0\le\rho'<s$, $|J\cap E|\le\frac{qs}2+\min(\rho',\frac s2)\le\frac t2+\frac s4$. So $\mathcal G_{kk}\le\frac12+\frac{s_k}{4t}\le\frac34$ for $k\in\mathsf F$.

Off-diagonal, $j<k$ (so $s_j=2^{L(k-j)}s_k$ and $s_k$ divides $s_j/4$): by (S2) $f_j$ is constant on each cell of mesh $s_j/4$, each such cell is a union of intervals of $\mathcal D_k$, and $F_k$ vanishes at its endpoints by (S3). Hence $\int_Jf_jf_k=\sum_{\text{cells }c}f_j|_c\,[F_k]_{\partial(J\cap c)}$, and all interior endpoint terms vanish, leaving $|\int_Jf_jf_k|\le|F_k(a)|+|F_k(b)|\le s_k/2$, $J=[a,b)$. So $|\mathcal G_{jk}|\le\min(s_j,s_k)/(2t)$.

Row sum for $k\in\mathsf F$: the $m\ge1$ indices $j<k$ in $\mathsf F$ satisfy $2^{Lm}s_k\le t$, so they contribute $\le m\,s_k/(2t)\le\frac12m2^{-Lm}\le2^{-L-1}$; the indices $j>k$ contribute $\le\sum_{i\ge1}2^{-Li}s_k/(2t)\le\frac1{2(2^L-1)}$. The same holds for $\mathcal H$ (with $G_k$). $\square$

**Corollary 2.4.** For $r,s\in[1,2]$ and every interval $J\subset[0,1)$:
$P_{r,s}(J)\le\rho_L+\beta_{r,s}\,(1+|\mathsf N(J)|)$. If $J$ has an endpoint in $\{0,1\}$ then $\mathsf N(J)=\varnothing$.

*Proof.* Lemma 2.1 with the partition $\mathsf F$, $\mathsf T$ (one block) and singletons of $\mathsf C$, then Lemmas 2.2–2.3. If $0$ (or $1$) is an endpoint of $J$: it lies in every grid $\frac{s_k}4\mathbb Z$, whose mesh exceeds $t$ for $k\in\mathsf C$, so no grid point lies in the interior of $J$. $\square$

**Lemma 2.5 (intervals leaving $[0,1)$).** If $I$ is a bounded interval with $J=I\cap[0,1)\ne\varnothing$, then $P_{r,s}(I)=(|J|/|I|)^{\sigma}P_{r,s}(J)$, $\sigma=\frac1r+\frac1s$.

*Proof.* For $u$ supported in $J$: $\langle\!\langle u\rangle\!\rangle_{L^r(I)}=(|J|/|I|)^{1/r}\langle\!\langle u\rangle\!\rangle_{L^r(J)}$ (restrict $\varphi$ to $J$ and rescale the constraint). $\square$

### 2.3 The maximal functions

Let $\delta_j(x)=\operatorname{dist}(x,\frac{s_j}4\mathbb Z)$ and $N^*(x)=\max_j\#\{k\ge j:\ s_k>4\delta_j(x)\}$.

**Lemma 2.6.** (i) If $x\in J\subset[0,1)$ then $|\mathsf N(J)|\le N^*(x)$. (ii) $N^*(x)\le1+\frac1L\sum_{j=1}^n\log_2\frac{s_j}{4\delta_j(x)}$. (iii) $\int_0^1N^*\le1+\frac nL\,(1+\frac1{\ln2})$.

*Proof.* (i) Let $j=\min\mathsf N(J)$; the interior of $J$ contains a point $p\in\frac{s_j}4\mathbb Z$, so $\delta_j(x)\le|x-p|<t$. Every $k\in\mathsf N(J)$ has $k\ge j$ and $s_k>4t>4\delta_j(x)$. (ii) $\#\{m\ge0:2^{-Lm}s_j>4\delta_j\}\le1+\frac1L\log_2\frac{s_j}{4\delta_j}$, and every summand is $\ge1$ because $\delta_j\le s_j/8$. (iii) $[0,1)$ is a union of cells of mesh $h=s_j/4$, on which $\delta_j/h$ is distributed uniformly on $[0,\frac12]$; so $\int_0^1\log_2\frac h{\delta_j}=\mathbb E\log_2\frac2V=1+\frac1{\ln 2}$, $V$ uniform on $[0,1]$. $\square$

**Proposition 2.7.** Let $M_{r,s}(x)=\sup_{I\ni x}P_{r,s}(I)$ (all bounded intervals). For $r,s\in[1,2]$, $\sigma=\frac1r+\frac1s>1$:
$$\int_{\mathbb R}M_{r,s}\le\rho_L+\beta_{r,s}\Big(2+\frac nL\big(1+\tfrac1{\ln2}\big)\Big)+\frac{2(\rho_L+\beta_{r,s})}{\sigma-1}.$$
In particular, with $L=\max(n,3)$: $\int M_{1,1}\le4.27$, and $\int M_{r,s}\le3.11+2.77/(\sigma-1)$.

*Proof.* For $x\in[0,1)$: intervals $I\subset[0,1)$ give $\le\rho_L+\beta(1+N^*(x))$ by Corollary 2.4 and Lemma 2.6(i); intervals $I\ni x$ leaving $[0,1)$ give $\le\rho_L+\beta$ by Lemma 2.5 and Corollary 2.4 ($J$ has an endpoint in $\{0,1\}$). Integrate using Lemma 2.6(iii). For $x\notin[0,1)$ at distance $\delta$: $|J|/|I|\le|J|/(\delta+|J|)\le(1+\delta)^{-1}$, so $M_{r,s}(x)\le(\rho_L+\beta)(1+\delta)^{-\sigma}$, whose integral over both sides is $2(\rho_L+\beta)/(\sigma-1)$. Numbers: $\rho_3<0.884$, $\beta_{1,1}=\frac14$, $1+1/\ln2<2.443$. $\square$

### 2.4 The pairings

**Lemma 2.8 (sibling shift).** Let $Sh_J=h_{J^{\rm s}}$ for every dyadic interval $J$, where $J^{\rm s}$ is the dyadic sibling and $h_J=|J|^{-1/2}(\mathbf 1_{J_-}-\mathbf 1_{J_+})$. Then $S$ is unitary on $L^2(\mathbb R)$, $S=2S'$ with $S'$ a normalized dyadic Haar shift of complexity $(1,1)$, and in Example S: $Sf_k=g_k$, so $\Lambda_S(f,g)=\sum_k\langle Sf_k,g_k\rangle=\sum_k\|g_k\|_2^2=\frac n2$.

*Proof.* $f_k=\sum_{P\in\mathcal D_k}|P_-|^{1/2}h_{P_-}$ and $(P_-)^{\rm s}=P_+$. The coefficients of $S$ relative to the parent $K$ are $1$ for the pairs (left child, right child) and (right, left), and $\sqrt{|K_\pm||K_\mp|}/|K|=\frac12$. $\square$

Scalar sparse domination of $S$ (pointwise, hence also $(1,1)$ forms) with absolute constants: P114 Theorem 3.7 (case of vector dimension $1$).

**Lemma 2.9 (Hilbert transform).** Let $Hu(x)=\mathrm{p.v.}\frac1\pi\int\frac{u(y)}{x-y}dy$. In Example H,
$|\langle Hf_k,g_k\rangle-c_{\rm H}|\le1.06\,s_k$, where $c_{\rm H}=\frac4{\pi^2}\sum_{i\ge0}\frac{(-1)^i}{(2i+1)^2}=\frac{4G}{\pi^2}=0.37122\ldots$ ($G$ Catalan's constant). Hence $\Lambda_H(f,g)\ge c_{\rm H}n-\frac{1.06}{2^L-1}\ge0.37n-0.16$.

*Proof.* By dilation invariance, $\langle Hf_k,g_k\rangle=s_k\langle HW,V\rangle$, where $W=\sum_{a=0}^{N-1}w(\cdot-a)$, $V=\sum_{b=0}^{N-1}v(\cdot-b)$, $N=1/s_k$, and $w=(1,0,-1,0)$, $v=(0,1,0,-1)$ on the quarters of $[0,1)$. Put $\kappa(j)=\langle Hw,v(\cdot-j)\rangle$, so $\langle HW,V\rangle=\sum_{a,b}\kappa(b-a)$.

*Decay.* Both $w$ and $v$ have mean zero, so for $|j|\ge2$ we may subtract the first-order Taylor terms of the kernel at the centres:
$|\kappa(j)|\le\frac1\pi\sup|\partial_x\partial_y(x-y)^{-1}|\int|w(y)||y-\tfrac12|dy\int|v(x)||x-\tfrac12|dx\le\frac1\pi\cdot\frac2{(|j|-1)^3}\cdot\frac18\cdot\frac18$.
For $|j|=1$: $|\kappa(\pm1)|\le\|w\|_2\|v\|_2=\frac12$.

*Periodic sum.* $\sum_{j\in\mathbb Z}\kappa(j)=\int_0^1(H_{\rm per}w)v$, where $H_{\rm per}$ has Fourier multiplier $-i\operatorname{sgn}m$ (absolute convergence by the decay; $\sum_j\frac1{u+j}=\pi\cot\pi u$ in the symmetric sense). Now $\hat w(m)=\frac{1-(-i)^m}{\pi im}$ for odd $m$, $0$ for even $m$, so $|\hat w(m)|^2=\frac2{\pi^2m^2}$; $\hat v(m)=(-i)^m\hat w(m)$. Therefore $\int_0^1(H_{\rm per}w)v=\sum_m(-i\operatorname{sgn}m)\,i^m|\hat w(m)|^2=\sum_{m\ \rm odd}\chi(m)\frac2{\pi^2m^2}$ with $\chi(m)=1$ if $|m|\equiv1$ and $-1$ if $|m|\equiv3\pmod 4$; this equals $c_{\rm H}$.

*Boundary error.* $\langle HW,V\rangle-Nc_{\rm H}=-\sum_{a=0}^{N-1}\sum_{b\notin[0,N)}\kappa(b-a)$, and each $j\ge1$ occurs at most $j$ times with each sign, so the modulus is $\le\sum_{j\ge1}j(|\kappa(j)|+|\kappa(-j)|)\le1+\frac1{16\pi}(\zeta(2)+\zeta(3))<1.06$. Multiply by $s_k$ and use $s_kN=1$. Finally $\sum_k s_k\le1/(2^L-1)\le\frac17$. $\square$

(The Example S pattern is useless for $H$: there $v=w(\cdot-\frac12)$, so $\hat v(m)=(-1)^m\hat w(m)$ and the periodic pairing vanishes by symmetry $m\leftrightarrow-m$.)

Scalar sparse domination of $H$ with absolute constants: P114 Theorem 3.4 (vector dimension $1$), or Lerner's pointwise theorem.

### 2.5 Lower bounds

**Theorem 2.10 (forms).** [proved, new] Let $T\in\{S,H\}$, $r,s\in[1,2]$, $\sigma=\frac1r+\frac1s>1$. If $(\mathrm F^{r,s}_n)(C,\eta)$ holds for $\Lambda_T(f,g)=\sum_k\langle Tf_k,g_k\rangle$ then
$$\frac C\eta\ \ge\ \frac{\kappa_T\,n}{3.11+2.77/(\sigma-1)},\qquad\text{and for }r=s=1:\ \frac C\eta\ge\frac{\kappa_Tn}{4.27},$$
with $\kappa_S=\frac12$ and $\kappa_H=0.37-0.16/n\ (\ge0.21)$. So $\gamma^{1,1}_n(S)\ge n/8.54$ and $\gamma^{1,1}_n(H)\ge0.049\,n$, $\gamma^{1,1}_n(H)\ge(0.087-o(1))n$.

*Proof.* Take $L=\max(n,3)$ and the test functions of §2.1. If $\mathcal S$ is $\eta$-sparse, then $\sum_{I\in\mathcal S}|I|P_{r,s}(I)\le\eta^{-1}\sum_I|E_I|\inf_{E_I}M_{r,s}\le\eta^{-1}\int M_{r,s}$. Combine with Lemmas 2.8, 2.9 and Proposition 2.7. $\square$

**Theorem 2.11 (pointwise).** [proved, new] For $T\in\{S,H\}$, if $(\mathrm{PW}_n)(C,\eta)$ holds then $C/\eta\ge\kappa_T\,n/(4.31\sqrt n)$; thus $\gamma^{\rm pw}_n(S)\ge\sqrt n/8.7$ and $\gamma^{\rm pw}_n(H)\ge0.049\sqrt n$.

*Proof.* As in Proposition 1.2, $|\Lambda_T(f,g)|\le C\sum_{I\in\mathcal S}|I|\,P^{\rm pw}(I)$ with $P^{\rm pw}(I)=\frac1{|I|^2}\int_I\int_I|g(x)\cdot f(y)|\,dy\,dx$. For $J\subset[0,1)$ use the partition of §2.2: coarse non-straddled coordinates give $g_k(x)f_k(y)=0$ on $J\times J$; each straddled or transition coordinate gives $\langle|g_k|\rangle_J\langle|f_k|\rangle_J\le\frac14$; and by Cauchy–Schwarz the fine block gives
$\big(\frac1{t^2}\int_J\int_J|\sum_{k\in\mathsf F}g_k(x)f_k(y)|^2\big)^{1/2}=\operatorname{tr}(\mathcal H\mathcal G)^{1/2}\le(\|\mathcal G\|\operatorname{tr}\mathcal H)^{1/2}\le(0.884\cdot\tfrac34\,n)^{1/2}\le0.815\sqrt n$.
So $P^{\rm pw}(J)\le0.815\sqrt n+\frac14(1+|\mathsf N(J)|)$, and $P^{\rm pw}(I)=(|J|/|I|)^2P^{\rm pw}(J)$ when $I$ leaves $[0,1)$. As in Proposition 2.7, $\int\sup_{I\ni x}P^{\rm pw}(I)\,dx\le3(0.815\sqrt n+\frac14)+\frac14(1+2.443\frac nL)\le2.45\sqrt n+1.86\le4.31\sqrt n$ for $L=\max(n,3)$. $\square$

**Remarks.** (1) Only (S1)–(S4) and the size of the pairing were used, so any operator with scalar sparse bounds and $|\langle Tf_k,g_k\rangle|\ge\kappa$ for such patterns satisfies $\gamma^{1,1}_n\gtrsim\kappa n$. (2) The mechanism: the $n$ coordinates live at scales separated by $2^{L}\ge2^n$; on any interval, the coordinates finer than the interval form an almost orthonormal system (Lemma 2.3), the coarser ones are invisible except at the $\lesssim1+\frac nL\sum_j\log\frac{s_j}{\delta_j}$ scales whose grid passes nearby (Lemma 2.6). So every convex-body sparse sum is $O(1)$ while the pairing is $\asymp n$. (3) For pointwise bounds the fine block costs $\sqrt n$ instead of $1$, because $\langle|b\cdot f|\rangle_J\approx|b|$ for a fixed vector $b=g(x)$, $|b|\approx\sqrt n$; this is why only $\sqrt n$ is obtained there.
