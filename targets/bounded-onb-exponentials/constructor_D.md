# Constructor D (fourth pass): two clusters $\mathcal P_{n-1}\oplus e_D\mathcal P_{m-1}$

Version 4 (16:25 UTC). Not audited. Scripts and outputs are in `code_D/`; each script `X.py` writes `X.txt`.
Notation follows the paper `paper/bounded-onb-exponentials/main.tex` (v2), Sections 6–7. Labels such as
`lem:JA`, `prop:remainders` and `eq:CL` refer to that file.

## 0. Summary

Write $\Xi_{n,m,D}$ for the multiset made of $0$ with multiplicity $n$ and $D$ with multiplicity $m$. For $D\neq0$,
$\mathcal H(\Xi_{n,m,D})=\mathcal P_{n-1}\oplus e_D\mathcal P_{m-1}$. The question is whether a $C$-good pair exists
with $C$ independent of $n$, $m$ and $D$. **It is not decided here.** Results:

| # | statement | tag |
|---|---|---|
| T1 | $m=2$: for all $n\ge1$ and $D\in\mathbb R$, $\Xi_{n,2,D}$ has a $C$-good pair with $C=8.88$. | [proved] |
| T2 | Fixed $m$, separated: for $m\ge1$ and $\varepsilon>0$ there is an explicit $C(m,\varepsilon)<\infty$ such that $\Xi_{n,m,D}$ has a $C(m,\varepsilon)$-good pair whenever $\lvert D\rvert\ge(1+\varepsilon)(n+m)/\sqrt2$. This covers $D\ge(1+c)(n+m)$. | [proved] (constant enormous: $\approx 5.7\cdot10^2$ for $m=2$, $5.3\cdot10^3$ for $m=3$, at $\varepsilon=1/2$) |
| T3 | $m=3$: for all $n\ge1$ and $D\in\mathbb R$, $\Xi_{n,3,D}$ has a $C$-good pair with $C=5.3\cdot10^3$. | [proved] (constant not meaningful; numerically $\le 1.7$) |
| T4 | **Every fixed $m$, all $D$:** for every $m\ge1$ there is $C(m)<\infty$ such that $\Xi_{n,m,D}$ has a $C(m)$-good pair for all $n\ge1$ and $D\in\mathbb R$. This covers "$m$ fixed, $D\asymp n$, uniformly". With R2: $\Xi_{n,m,D}$ has a $C(\min(n,m))$-good pair (Corollary 4'). | [proved] ($C(m)$ not explicit; it grows with $m$ through the method) |
| N | Numerically, for $m\in\{2,3,4,8\}$ and $n\le2048$, the construction's basis has sup at most $1.69$ on $I$ (good-pair constant at most $1.51$). $\lambda_{\min}$ of the remainder Gram matrix is independent of $n$ but decays fast in $m$. | [numerical] |
| N' | Equal clusters $m=n\le192$: the kernel density $\max_IK_V/m$ is flat ($\le1.51$), so it gives no obstruction. A uniform bound $O(n+m)$ for it is [proved] from the paper's `eq:BE`. The best tested basis (two weights, three orthonormalisations) has worst sup $1.69/1.89/2.19$ for $n=m=32/64/128$, attained at $1.6\lesssim D/n\lesssim2$. That is slow, log-like growth. The coefficient $\ell^1$ norms grow like $n^{1/2}$, so any proof must use cancellation. | [numerical]; undecided |

The construction is the one of Theorem D of the paper, extended to a second cluster. It uses the Gram–Schmidt basis of
$1,\dots,x^{n-1}$, then of $e_D,\dots,e_Dx^{m-1}$, for the semicircle weight $W_L$, switching between $L=1.24$
("below") and $L=3$ ("above") at $D=1.17(n+1)$. The new ingredients are:

1. **Structure lemma** (§2) [proved]. The remainders of the second cluster are the $\Lambda$-derivatives of the
   one-point remainder. Their coefficients are $\partial_\Lambda^j\gamma_k=\gamma_k\,Y_j(\sigma_k,\sigma_k',\dots)$
   (complete Bell polynomials) with $\sigma_k=k/\Lambda-J_{k+2}(\Lambda)/J_{k+1}(\Lambda)$. In particular
   $X_{k1}=-2i\sigma_k\gamma_k$.
2. **Contraction bounds** for the first and second differences of the Bessel ratios
   $q_\nu=J_{\nu+1}(\Lambda)/J_\nu(\Lambda)$ in the evanescent range (§3) [proved]. They make the "nodes"
   $\sigma_k$ quasi-uniform: $\sigma_{k+1}-\sigma_k\in[1/\Lambda,1.4528/\Lambda]$.
3. **Head domination** (§4, §6): a dual-basis criterion. Newton/Lagrange extrapolation in the node variable
   $\tau=\Lambda\sigma$ gives uniform sup bounds in the below regime. For general $m$ (§6.4), the input is the
   analytic continuation of $J_{\nu+1}(\Lambda)/J_\nu(\Lambda)$ in the order $\nu$ by a continued fraction.
   Worpitzky's theorem gives uniform bounds on polydiscs of radius $\asymp\nu$, and Cauchy estimates turn these into
   bounds for all differences and $\Lambda$-derivatives.
4. **Lower bounds for $\lambda_{\min}$ of the remainder Gram matrix** in the above regime (§4.3, §5): a Sonine-energy
   bound (explicit, $m=2$) and a non-stationary-phase test-function bound (every fixed $m$).

So the fixed-$m$ case is settled, qualitatively. Explicit moderate constants are known only for $m=2$ ($8.88$).
For $m\asymp n$ both mechanisms fail by design: $\lambda_{\min}(G)$ and the head-domination ratio both degrade
exponentially in $m$ (§8). The smallest missing lemma for the full test case is stated in §10.

## 1. Setting and reductions

$I=[0,1]$, $3I=[-1,2]$. For $1<L\le3$: $I_L=[(1-L)/2,(1+L)/2]$, $t=t_L(x)=(2x-1)/L$,
$W_L=\frac4{\pi L}(1-t^2)^{1/2}$ on $I_L$, and $\mu=\frac2\pi(1-t^2)^{1/2}dt$. The $U_k$ (Chebyshev, second kind) are
orthonormal in $L^2(\mu)$. On $I$, $|t|\le1/L$ and $|U_k(t)|\le(1-t^2)^{-1/2}\le b_L=(1-L^{-2})^{-1/2}$ (`eq:bL`).
By `eq:CL`, an orthonormal basis of $\mathcal H$ in $L^2(W_L)$ bounded by $B$ on $I$ gives a $C$-good pair with
$C=\max\{b_L^{1/2},B(m_LM_L)^{1/4}\}$. The constants are $b_{1.24}=1.69119$, $(m_{1.24}M_{1.24})^{1/4}=0.88858$,
$b_3=(9/8)^{1/2}$ and $(m_3M_3)^{1/4}=0.64195$.

Further notation: $\Lambda=LD/2$, $E=e^{i\Lambda t}$, $c_s=i^sJ_s(\Lambda)$, and
$\gamma_k=\langle E,U_k\rangle_\mu=2(k+1)i^kJ_{k+1}(\Lambda)/\Lambda$ (`eq:gamma`). $\Pi$ is the orthogonal
projection of $L^2(\mu)$ onto $\mathcal P_{n-1}$.

**Reduction R0 (the semicircle construction).** [proved] Let $D>0$. Since $e_D(x)=e^{iD/2}E(t)$ and $x$ is affine in
$t$, the space $e_D\mathcal P_{m-1}$ corresponds to $e^{iD/2}E\cdot\mathcal P_{m-1}$, and
$\mathcal H\cong\mathcal P_{n-1}\oplus^\perp V$ in $L^2(\mu)$. Here
$V=(I-\Pi)(E\mathcal P_{m-1})=\operatorname{span}\{r_l:l<m\}$ with $r_l=(I-\Pi)(EU_l)$, and $\dim V=m$, because
$Ep$ is not a polynomial for $p\ne0$. So $U_0,\dots,U_{n-1}$ followed by any orthonormal basis of $V$ is an
orthonormal basis of $\mathcal H$. If the basis of $V$ is bounded by $B_V$ on $|t|\le1/L$, then
$$C=\max\{b_L^{1/2},\ \max(b_L,B_V)\,(m_LM_L)^{1/4}\}.\tag{1.1}$$
$X_{kl}=\langle EU_l,U_k\rangle=c_{k-l}-c_{k+l+2}$ (`lem:expansion`(b)), the Gram matrix of $(r_l)$ is
$G=I-X^*X$ with $X=(X_{kl})_{k<n,\,l<m}$, and $r_l=\sum_{k\ge n}X_{kl}U_k$ in $L^2(\mu)$.

**Reduction R1 (sign of $D$).** [proved] Complex conjugation maps $\mathcal H(\Xi_{n,m,D})$ onto
$\mathcal H(\Xi_{n,m,-D})$. It preserves orthonormality in $L^2(w)$ and sup norms. For $D=0$ the multiset is the
point $0$ with multiplicity $n+m$, which has a $1$-good pair (`prop:poly`).

**Reduction R2 (swap).** [proved] $\mathcal H(\Xi_{n,m,D})=e_D\cdot\mathcal H(\Xi_{m,n,-D})$, and multiplication
by the unimodular $e_D$ preserves everything. So $\Xi_{1,m,D}$ is covered by Theorem D of the paper (with $C=3.31$),
and $\Xi_{n,m,D}$ is equivalent to $\Xi_{m,n,-D}$.

**Reduction R3 (Borwein–Erdélyi).** [proved] Every $\Xi$ with $N$ points (a multiset) has a $\sqrt N$-good pair.
Take $w=\mathbf 1_{3I}$ and any orthonormal basis. Inequality `eq:BE` gives $K_{\mathbf 1_{3I}}(x,x)\le N$ on $I$
for sets. For multisets, every $v\in\mathcal H(\Xi)$ is a uniform limit on $3I$ of elements of $\mathcal H(\Xi_h)$
for sets $\Xi_h\to\Xi$: replace $x^re^{i\eta x}=(-i\partial_\eta)^re^{i\eta x}$ by divided differences in $\eta$
with step $h$. The inequality passes to the limit.

## 2. Structure lemma

**Lemma S.** [proved] Let $\Lambda\ne0$.

(a) For every polynomial $p$ and $k\ge0$: $\langle pE,U_k\rangle_\mu=[p(-i\partial_\Lambda)\gamma_k](\Lambda)$.
Hence $X_{kl}=[U_l(-i\partial_\Lambda)\gamma_k](\Lambda)$.

(b) For $k\ge n$, the coefficient sequences $(\langle v,U_k\rangle)_{k\ge n}$ of $v\in V$ are exactly the sequences
$\bigl(\sum_{j<m}b_j\,\partial_\Lambda^j\gamma_k\bigr)_{k\ge n}$, $b\in\mathbb C^m$.

(c) If $J_{k+1}(\Lambda)\ne0$, then $\partial_\Lambda\gamma_k=\sigma_k\gamma_k$ with
$\sigma_k=\frac k\Lambda-q_{k+1}$ and $q_\nu=J_{\nu+1}(\Lambda)/J_\nu(\Lambda)$. Hence
$\partial^j_\Lambda\gamma_k=\gamma_kY_j(\sigma_k,\partial\sigma_k,\dots,\partial^{j-1}\sigma_k)$ with the complete
Bell polynomials $Y_0=1$, $Y_1=\sigma$, $Y_2=\sigma^2+\sigma'$, $Y_3=\sigma^3+3\sigma\sigma'+\sigma''$. In particular
$$X_{k1}=-2i\sigma_k\gamma_k,\qquad X_{k2}=-4\partial^2_\Lambda\gamma_k-\gamma_k .$$

(d) If moreover $J_{k+2}(\Lambda)\ne0$, then $\partial_\Lambda\sigma_k=-\varepsilon_k$ with
$\varepsilon_k=\frac k{\Lambda^2}+\frac{q_{k+1}}\Lambda+q_{k+1}d_{k+1}$ and $d_\nu=q_\nu-q_{\nu+1}$.

*Proof.* (a) $\partial_\Lambda^jE=(it)^jE$, so $p(t)E=p(-i\partial_\Lambda)E$. The integrand is smooth in $\Lambda$
and bounded on the compact support of $\mu$, so we may differentiate under the integral sign.

(b) By (a), the $k$-th coefficient of $(I-\Pi)(EU_l)$, $k\ge n$, is $U_l(-i\partial_\Lambda)\gamma_k$. Since
$U_l(-i\partial)=(-2i)^l\partial^l+(\text{lower order})$, we get
$\operatorname{span}\{U_l(-i\partial):l<m\}=\operatorname{span}\{\partial^j:j<m\}$.

(c) $\partial_\Lambda\log(J_{k+1}(\Lambda)/\Lambda)=J'_{k+1}/J_{k+1}-1/\Lambda=(k+1)/\Lambda-q_{k+1}-1/\Lambda$, using
DLMF 10.6.2 ($J'_\nu=\frac\nu\Lambda J_\nu-J_{\nu+1}$). The Bell form is Faà di Bruno's formula for
$\partial^j e^{\log\gamma}$. Finally $U_1(-i\partial)=-2i\partial$ and $U_2(-i\partial)=-4\partial^2-1$.

(d) From DLMF 10.6.2, $\partial_\Lambda q_\nu=1-\frac{2\nu+1}\Lambda q_\nu+q_\nu^2$ (Riccati). The recurrence
$J_{k+1}+J_{k+3}=\frac{2(k+2)}\Lambda J_{k+2}$ gives $1=\frac{2(k+2)}\Lambda q_{k+1}-q_{k+1}q_{k+2}$. Hence
$1-\frac{2k+3}\Lambda q_{k+1}+q_{k+1}^2=\frac{q_{k+1}}\Lambda+q_{k+1}d_{k+1}$, and
$\partial_\Lambda\sigma_k=-\frac k{\Lambda^2}-\partial_\Lambda q_{k+1}=-\varepsilon_k$. ∎

Checks (`code_D/m2_checks.py`, part 1): $|X_{kl}-U_l(-i\partial_\Lambda)\gamma_k|\le3\cdot10^{-51}$ for
$l\le3$, $k<30$ and four values of $\Lambda$. The formula in (d) was checked against numerical differentiation
(`hd3_and_sep.py`).

*Remark.* Equivalently, the coefficient sequence of $pE$ is $p(A)\gamma$, where $A$ is the Jacobi matrix of
multiplication by $t$ in the basis $(U_k)$. $V$ is a Krylov space of $\gamma$, and its elements are locally
$\gamma_k\,p(-i\sigma_k)$. The "local ratio" $\gamma_{k+1}/\gamma_k$ satisfies
$\frac12(\rho+\rho^{-1})\approx-i\sigma_k$.

## 3. Bessel-ratio lemmas

Fix $0<\theta\le0.98$, $n\ge2$ and $0<\Lambda\le\theta(n+1)$. Put $r=r_\theta=(1-\sqrt{1-\theta^2})/\theta$,
$\beta=2-\theta r$, $c'=2/(\beta^2-\theta^2)$ and $\kappa=\theta^2/\beta^2<1$. By `lem:besselratio`(b),
$J_\nu(\Lambda)>0$ and $0<q_\nu\le r$ for $\nu\ge n+1$. For $j\ge n+1$ put $D_j=2(j+1)-\Lambda q_{j+1}$. The
recurrence $J_j+J_{j+2}=\frac{2(j+1)}\Lambda J_{j+1}$ gives $q_j=\Lambda/D_j$. Moreover
$D_j\ge2(j+1)-\theta(j+1)r=\beta(j+1)$ and $D_{j+1}-D_j=2+\Lambda d_{j+1}$.

**Lemma R1.** [proved] For all $j\ge n+1$:

(a) $0<d_j\le c'\Lambda/((j+1)(j+2))$. Hence, for $k\ge n$,
$\Delta_k:=\sigma_{k+1}-\sigma_k=1/\Lambda+d_{k+1}\in[1/\Lambda,(1+c_\Delta)/\Lambda]$ with $c_\Delta=c'\theta^2$.

(b) $0<e_j:=d_j-d_{j+1}\le c''\Lambda/((j+1)(j+2)(j+3))$, with
$c''=(2+c'\theta^2)(4+2c'\theta^2)\beta^{-3}/(1-\kappa)$.

*Proof.* (a) $d_j=\Lambda/D_j-\Lambda/D_{j+1}=A_j+\kappa'_jd_{j+1}$ with $A_j=2\Lambda/(D_jD_{j+1})>0$ and
$0<\kappa'_j=\Lambda^2/(D_jD_{j+1})\le\theta^2(n+1)^2/(\beta^2(j+1)(j+2))\le\kappa$. Iterating $N$ times,
$$d_j=\sum_{i<N}\Bigl(\prod_{l<i}\kappa'_{j+l}\Bigr)A_{j+i}+\Bigl(\prod_{l<N}\kappa'_{j+l}\Bigr)d_{j+N}.$$
Here $|d_{j+N}|\le2r$, so the last term tends to $0$. Hence $d_j=\sum_{i\ge0}(\prod\kappa')A_{j+i}>0$ and
$$d_j\le\sum_{i\ge0}\kappa^i\frac{2\Lambda}{\beta^2(j+1)(j+2)}=\frac{c'\Lambda}{(j+1)(j+2)}.$$
For $\Delta_k$: $\sigma_{k+1}-\sigma_k=1/\Lambda+q_{k+1}-q_{k+2}$ and
$d_{k+1}\le c'\Lambda/(n+1)^2\le c'\theta^2/\Lambda$.

(b) Subtracting the recurrence at $j$ and $j+1$, and using
$D_{j+2}-D_j=4+\Lambda(d_{j+1}+d_{j+2})$:
$$e_j=P_j+\kappa_je_{j+1},\qquad P_j=\frac{\Lambda(2+\Lambda d_{j+1})(4+\Lambda d_{j+1}+\Lambda d_{j+2})}{D_jD_{j+1}D_{j+2}}>0,\qquad \kappa_j=\frac{\Lambda^2}{D_{j+1}D_{j+2}}\le\kappa .$$
By (a), $\Lambda d_{j+1}\le c'\Lambda^2/((j+2)(j+3))\le c'\theta^2$, so
$P_j\le(2+c'\theta^2)(4+2c'\theta^2)\Lambda/(\beta^3(j+1)(j+2)(j+3))$. Iterate as in (a), using $|e|\le4r$. ∎

At $\theta=0.7254$ (ball arithmetic, `m2_checks.txt` and `hd3_and_sep.txt`): $r=0.4296560$, $\beta=1.6883276$,
$c'=0.8604946$, $c_\Delta=0.4527967$, $\kappa=0.1846042$ and $c''=3.066299$. On a grid of $(n,\Lambda,j)$, the
ratios to the bounds are at most $0.981$ for (a) and $0.949$ for (b).

**Lemma R2 (Sonine energy; classical).** [proved] For $\nu\ge1/2$, let $u=\sqrt xJ_\nu(x)$ and
$Q_\nu(x)=1-(\nu^2-\frac14)/x^2$. Then $E_\nu(x)=u'^2+Q_\nu u^2\le2/\pi$ for all $x>0$.

*Proof.* $u''=-Q_\nu u$ gives $E_\nu'=2(\nu^2-\frac14)u^2/x^3\ge0$. By DLMF 10.17.3 and its derivative,
$u=\sqrt{2/\pi}(\cos\omega+O(x^{-1}))$ and $u'=-\sqrt{2/\pi}(\sin\omega+O(x^{-1}))$, so $E_\nu\to2/\pi$. ∎

## 4. Theorem 1 ($m=2$)

**Theorem 1.** [proved] For every $n\ge1$ and $D\in\mathbb R$, $\Xi_{n,2,D}$ has a $C$-good pair with $C=8.88$. More
precisely, for $n\ge2$ and $0<D\le1.17(n+1)$ the construction of R0 with $L=1.24$ gives $C<8.8733$. For $n\ge2$ and
$D>1.17(n+1)$ it gives, with $L=3$, $C<7.5995$.

*Reductions.* $D=0$ and $D<0$ by R1; $n=1$ by R2 and Theorem D of the paper ($3.31$). So let $n\ge2$ and $D>0$.

### 4.1 Head domination (any $m$)

**Lemma H.** [proved] In R0 with $L=1.24$, suppose there are $v^{(i)}\in V$ ($i<m$) whose coefficient vectors
satisfy $v^{(i)}_{n+j}=\delta_{ij}$ ($j<m$) and $\sum_{k\ge n}|v^{(i)}_k|\le1+T_i$. Then every orthonormal basis of
$V$ is bounded on $I$ by $B_V=b_L\bigl(\sum_{i<m}(1+T_i)^2\bigr)^{1/2}$.

*Proof.* The head map $V\to\mathbb C^m$, $v\mapsto(v_{n+j})_{j<m}$, is surjective, and $\dim V=m$, so it is
bijective. Hence a unit vector $u\in V$ equals $\sum_iu_{n+i}v^{(i)}$, with
$\sum_i|u_{n+i}|^2\le\|u\|^2=1$. Since $\sum_k|v^{(i)}_k|<\infty$, the series $\sum v_kU_k$ converges uniformly on
$|t|\le1/L$ to $v$ (as in the proof of Theorem D). There $|U_k|\le b_L$, so
$|u|\le b_L\sum_i|u_{n+i}|(1+T_i)\le B_V$ by Cauchy–Schwarz. ∎

### 4.2 Below: $L=1.24$, $D\le1.17(n+1)$

$\Lambda=0.62D\le\theta(n+1)$ with $\theta=0.7254$. By Lemma S(b,c), for $k\ge n$ (where $J_{k+1}>0$), the
coefficients of $v\in V$ are $v_k=\gamma_k(b_0+b_1\sigma_k)$, $b\in\mathbb C^2$. The dual vectors are:

- $v^{(0)}_k=-\gamma_k(\sigma_k-\sigma_{n+1})/(\gamma_n\Delta_n)$;
- $v^{(1)}_k=\gamma_k(\sigma_k-\sigma_n)/(\gamma_{n+1}\Delta_n)$.

For $k\ge n$, $|\gamma_{k+1}/\gamma_k|=\frac{k+2}{k+1}q_{k+1}\le\frac{k+2}{k+1}r$, which telescopes. Lemma R1(a) gives
$\sigma_{n+1+s}-\sigma_{n+1}\le s(1+c_\Delta)/\Lambda$ and $\Delta_n\ge1/\Lambda$. Hence, for $s\ge1$ and $n\ge2$:
$$|v^{(0)}_{n+1+s}|\le\Bigl(1+\tfrac{s+1}3\Bigr)r^{s+1}s(1+c_\Delta),\qquad |v^{(1)}_{n+1+s}|\le\Bigl(1+\tfrac s4\Bigr)r^s\bigl(1+s(1+c_\Delta)\bigr).$$
For the second bound write $\sigma_{n+1+s}-\sigma_n=\Delta_n+(\sigma_{n+1+s}-\sigma_{n+1})$. Summing, with
$S_1=\sum sr^s$ and $S_2=\sum s^2r^s$:

- $T_0=(1+c_\Delta)r(\frac43S_1+\frac13S_2)=1.788172$;
- $T_1=\frac r{1-r}+(\frac54+c_\Delta)S_1+\frac{1+c_\Delta}4S_2=4.204937$.

Lemma H gives $B_V\le b_{1.24}\sqrt{(1+T_0)^2+(1+T_1)^2}=9.985932$. By (1.1),
$C\le\max\{1.3005,\ 9.985932\cdot0.888579\}=8.873292$ (`m2_checks.txt`, part 4, ball arithmetic).

### 4.3 Above: $L=3$, $D>1.17(n+1)$

$\Lambda=1.5D>1.755(n+1)\ge5.265$. Put $v=(n+1)/\Lambda<1/1.755$ and $\epsilon=3/\Lambda\le1/1.755$.

*Gram matrix.* Let $a=(\alpha,\beta)$ be a unit vector and $\nu=k+1\le n$. By Lemma S,
$(Xa)_k=(\alpha+\beta(-2i\partial_\Lambda))\gamma_k$. Write $\gamma_k=2\nu i^k\Lambda^{-3/2}u$ with
$u=\sqrt\Lambda J_\nu(\Lambda)$. Then
$$(Xa)_k=2\nu i^k\Lambda^{-3/2}\bigl[(\alpha+3i\beta/\Lambda)u-2i\beta u'\bigr].$$
Since $Q_\nu(\Lambda)>1-v^2>0$, Cauchy–Schwarz and Lemma R2 give
$$|(Xa)_k|^2\le\frac{8\nu^2}{\pi\Lambda^3}\Bigl(\frac{(|\alpha|+\epsilon|\beta|)^2}{1-v^2}+4|\beta|^2\Bigr)\le\frac{8\nu^2}{\pi\Lambda^3}\lambda_{\max}(M),$$
$$M=\begin{pmatrix}1/Q&\epsilon/Q\\ \epsilon/Q&\epsilon^2/Q+4\end{pmatrix},\qquad Q=1-v^2 .$$
$M$ has nonnegative entries, so $\lambda_{\max}$ is monotone in its entries (Perron–Frobenius). Using
$\sum_{\nu\le n}\nu^2\le(n+1)^3/3$, we get $\|X\|^2\le\frac8{3\pi}v^3\lambda_{\max}(M)\le0.738329$. Hence
$\lambda_{\min}(G)\ge0.261671$.

*Remainders.* `prop:remainders` with $\delta=0.36$ applies to $l\le1$. The paper states it for $l<n$, but its proof
works verbatim for every $l\ge0$. The two partial sums there are $A_{-n-l-1,\,n-l-1}$ and $A_{-n+l+1,\,n+l+1}$. The
hypothesis of `lem:JA` for the first one is $\Lambda\sin\psi\ge n+l+1$. It implies the hypothesis for the second
one, which is automatic when $-n+l+1\ge0$. It needs $\Lambda\sin(\phi_0-\delta)\ge n+2$, and indeed
$(n+2)/\Lambda<4/(3\cdot1.755)=0.759734<\sin(\phi_0-0.36)=0.764947$. So
$\sup_{|t|\le1/3}|r_l|\le b_3(1+a(0.36))=4.281983$.

*Basis.* By `eq:kernel`, any orthonormal basis of $V$ satisfies
$\sum|u_j|^2=K_V\le(|r_0|^2+|r_1|^2)/\lambda_{\min}(G)$. So $B_V\le\sqrt2\cdot4.281983/0.261671^{1/2}=11.838098$,
and $C\le\max\{(9/8)^{1/4},\,11.838098\cdot0.641949\}=7.599453$. ∎

*Numerically* (`fixed_m_scan_*.txt`), the bases of the proof satisfy $B_V\le1.69$ (below) and $B_V\le1.14$ (above,
$n\ge32$), giving good-pair constants at most $1.51$. The proof's constant is far from sharp: the dual-basis tails
$T_0,T_1$ are crude, and so are the Sonine envelope (a factor of about $2$, see `energy_m3_probe.txt`) and
$a(\delta)$.

## 5. Theorem 2 (fixed $m$, separated clusters)

**Theorem 2.** [proved] Let $m\ge1$ and $\varepsilon>0$. Put $s_*=\sin\phi_0/(1+\varepsilon)$ with
$\sin\phi_0=2\sqrt2/3$, $\delta=\phi_0-\arcsin s_*$, $s_1=(1+s_*)/2$, $s_2=(1+s_1)/2$ and $c_1=\sqrt{1-s_1^2}$. Let
$|S|=2(\pi-2\arcsin s_1)$ and
$$K_m=\frac{c_1/(s_2-s_1)+m}{s_1-s_*}+\frac{c_1}{(s_1-s_*)^2},\qquad \alpha=\lambda_{\min}\Bigl[\frac1\pi\int_{|\sin\phi|\ge s_2}\sin((j+1)\phi)\sin((l+1)\phi)\,d\phi\Bigr]_{j,l<m}>0 ,$$
$$n_0=\Bigl\lceil\frac{4s_*^2K_m^2|S|}{\pi\alpha^2}\Bigr\rceil .$$
If $n\ge n_0$ and $|D|\ge(1+\varepsilon)(n+m)/\sqrt2$, then $\Xi_{n,m,D}$ has a $C$-good pair with
$C=\max\{(9/8)^{1/4},\,0.64195\cdot\max(b_3,\,2\sqrt m\,b_3(1+a(\delta))/\alpha)\}$. If $n<n_0$, R3 gives
$\sqrt{n_0+m}$.

*Proof.* Take $D>0$ (R1), $L=3$ and $\Lambda=1.5D$. Then $\Lambda s_*\ge1.5(1+\varepsilon)\frac{n+m}{\sqrt2}\cdot\frac{2\sqrt2}{3(1+\varepsilon)}=n+m$.

(i) *Remainders.* $\Lambda\sin(\phi_0-\delta)=\Lambda s_*\ge n+l+1$ for every $l<m$, so
$\sup_{|t|\le1/3}|r_l|\le b_3(1+a(\delta))$ by `prop:remainders` (valid for all $l$, §4.3).

(ii) *Lower bound for $G$.* Let $\psi(s)=\min\{1,(s-s_1)_+/(s_2-s_1)\}$ and $\chi(\phi)=\psi(|\sin\phi|)$. Then
$\chi(\phi)=\tilde\chi(\cos\phi)$ with $\tilde\chi(t)=\psi(\sqrt{1-t^2})$, and $0\le\tilde\chi\le1$. Let
$p\in\mathcal P_{m-1}$ with $\|p\|_\mu=1$, and put $h=\tilde\chi p$, so $\|h\|_\mu\le1$. Since $|E|=1$,
$$\langle(I-\Pi)(Ep),(I-\Pi)(Eh)\rangle=\langle p,h\rangle-\langle\Pi(Ep),\Pi(Eh)\rangle .$$
Here $\langle p,h\rangle=\int\tilde\chi|p|^2d\mu\ge\alpha$, because $\tilde\chi\ge\mathbf 1_{\{|\sin\phi|\ge s_2\}}$.
Hence $\|(I-\Pi)(Ep)\|\ge\alpha-\|\Pi(Eh)\|$.

With $T$ as in the proof of `prop:remainders`, let $F=T(Eh)=e^{i\Lambda\cos\phi}\chi(\phi)g(\phi)$. Here
$g=Tp=p(\cos\phi)\sin\phi$ is a trigonometric polynomial of degree at most $m$ with $\|g\|_{L^2(-\pi,\pi)}=\sqrt\pi$
and $\|g'\|_{L^2}\le m\sqrt\pi$. Then $\langle Eh,U_k\rangle=-i(\hat F(-k-1)-\hat F(k+1))$, so
$\|\Pi(Eh)\|^2\le2\sum_{1\le|j|\le n}|\hat F(j)|^2$.

On $\operatorname{supp}\chi=S=\{|\sin\phi|\ge s_1\}$ (two arcs), the phase $\Phi_j=\Lambda\cos\phi-j\phi$ has
$|\Phi_j'|\ge\Lambda s_1-n\ge\Lambda(s_1-s_*)$ with constant sign on each arc, and $|\Phi_j''|\le\Lambda c_1$.
Moreover $\chi g$ is Lipschitz and vanishes at the ends of the arcs. One integration by parts and Cauchy–Schwarz on
$S$ (using $|\chi'|\le c_1/(s_2-s_1)$) give
$$|\hat F(j)|\le\frac1{2\pi\Lambda}\Bigl[\frac{\|(\chi g)'\|_{L^1(S)}}{s_1-s_*}+\frac{c_1\|\chi g\|_{L^1(S)}}{(s_1-s_*)^2}\Bigr]\le\frac{(\pi|S|)^{1/2}K_m}{2\pi\Lambda}.$$
Hence $\|\Pi(Eh)\|^2\le n|S|K_m^2/(\pi\Lambda^2)\le s_*^2|S|K_m^2/(\pi n)$, using $\Lambda\ge n/s_*$. For $n\ge n_0$
this gives $\|\Pi(Eh)\|\le\alpha/2$, so $\lambda_{\min}(G)\ge\alpha^2/4$.

(iii) As in §4.3, $B_V\le\sqrt m\,b_3(1+a(\delta))\cdot2/\alpha$. Conclude with (1.1). The matrix in $\alpha$ is
positive definite because the $\sin((j+1)\phi)$ are linearly independent on any set of positive measure. ∎

*Numbers* (`hd3_and_sep.txt`, ball arithmetic; $\alpha$ certified by Sylvester's criterion). For $\varepsilon=0.5$:
$\delta=0.5513$, $a(\delta)=2.890$, $K_m=61.25/66.64/72.02$ and $\alpha\ge0.1196/0.01413/0.001178$ for
$m=2/3/4$. This gives $n_0=3.3\cdot10^5/2.8\cdot10^7/4.7\cdot10^9$. For $n\ge n_0$, $C=62.6/649/8993$; overall
$C(m,\tfrac12)=\sqrt{n_0+m}=572/5266/6.8\cdot10^4$.

The constants are useless, but the statement is uniform in $n$ and $D$. It covers "two clusters with
$D\ge(1+c)(n+m)$" for every fixed $m$, since $(1+c)(n+m)\ge(1+\varepsilon)(n+m)/\sqrt2$ with
$1+\varepsilon=\sqrt2(1+c)$. It even covers $D\ge0.71(1+\varepsilon)(n+m)$.

## 6. Head domination for $m=3$ and for every fixed $m$

### 6.1 The algebra for $m=3$

Below regime as in §4.2 ($L=1.24$, $\theta=0.7254$, $n\ge2$, $0<\Lambda\le\theta(n+1)$). By Lemma S(b–d), for
$k\ge n$, the coefficients of $w\in V$ are
$$w_k=\gamma_k\bigl(b_0+b_1\sigma_k+b_2(\sigma_k^2-\varepsilon_k)\bigr).$$
Nodes: $x_s=\sigma_{n+s}$, increasing, with $x_{s+1}-x_s\in[1/\Lambda,(1+c_\Delta)/\Lambda]$ (Lemma R1(a)).

**Lemma E.** [proved] For $k\ge n$, $-a_-/\Lambda^2\le\varepsilon_{k+1}-\varepsilon_k\le1/\Lambda^2$, with
$a_-=c'\theta^2+rc''\theta^3+c'^2\theta^4-1=0.160706$.

*Proof.* From Lemma S(d) and $q_{k+2}d_{k+2}-q_{k+1}d_{k+1}=-q_{k+2}e_{k+1}-d_{k+1}^2$:
$$\varepsilon_{k+1}-\varepsilon_k=\frac1{\Lambda^2}-\frac{d_{k+1}}\Lambda-q_{k+2}e_{k+1}-d_{k+1}^2 .$$
The last three terms are $\le0$ by Lemma R1. Bound them by R1(a,b), $q\le r$, and
$\Lambda\le\theta(k+1)$. ∎

Numerically $\Lambda^2(\varepsilon_{k+1}-\varepsilon_k)\in[-0.085,1.000]$ on the grid (`hd3_and_sep.txt`).

### 6.2 HD$_3$

**Proposition HD$_3$.** [proved] In the below regime with $n\ge2$, the dual vectors $v^{(i)}$ ($i=0,1,2$) of
Lemma H exist and satisfy $T_0\le21.976$, $T_1\le91.913$ and $T_2\le96.472$.

*Proof.* Fix $i$, and let $w=v^{(i)}$, $h_j=w_{n+j}/\gamma_{n+j}=\delta_{ij}/\gamma_{n+i}$ and
$\varphi(s)=w_{n+s}/\gamma_{n+s}$. Put $\eta_s=\varepsilon_{n+s}-\varepsilon_n$ and
$P(x)=b_0-b_2\varepsilon_n+b_1x+b_2x^2$. Then $\varphi(s)=P(x_s)-b_2\eta_s$. Since $P$ is quadratic,
$P=\sum_{j<3}(h_j+b_2\eta_j)\ell_j$, with $\ell_j$ the Lagrange basis at $x_0,x_1,x_2$. Comparing leading
coefficients,
$$b_2\bigl(1-\eta[x_0,x_1,x_2]\bigr)=h[x_0,x_1,x_2].$$

By Lemma E, each first divided difference $\eta[x_j,x_{j+1}]=(\varepsilon_{n+j+1}-\varepsilon_{n+j})/(x_{j+1}-x_j)$
lies in $[-a_-/\Lambda,1/\Lambda]$. Since $x_2-x_0\ge2/\Lambda$,
$|\eta[x_0,x_1,x_2]|\le(1+a_-)/2=:\bar\eta=0.58035<1$. So the system is solvable, and
$|b_2|\le|\gamma_{n+i}|^{-1}\Lambda^2/(\pi_i(1-\bar\eta))$ with $\pi_i=\prod_{l\ne i}|i-l|\in\{2,1,2\}$.

For $s\ge3$: $\varphi(s)=h_i\ell_i(x_s)+b_2\bigl(\sum_j\eta_j\ell_j(x_s)-\eta_s\bigr)$. Use
$|\ell_j(x_s)|\le\bar\ell_j(s):=\prod_{l\ne j}(1+c_\Delta)(s-l)/|j-l|$, $|\eta_j|\le j/\Lambda^2$ (Lemma E) and
$|\gamma_{n+s}/\gamma_{n+i}|\le(1+\frac{s-i}3)r^{s-i}$. This gives
$$|w_{n+s}|\le\Bigl(1+\frac{s-i}3\Bigr)r^{s-i}\Bigl[\bar\ell_i(s)+\frac{\bar\ell_1(s)+2\bar\ell_2(s)+s}{\pi_i(1-\bar\eta)}\Bigr].$$
Summing over $s\ge3$ gives the stated $T_i$ (`hd3_and_sep.txt`, ball arithmetic, the tail beyond $s=400$ bounded
by $10^{-100}$). ∎

**Corollary.** [proved] In the below regime ($n\ge2$, $0<D\le1.17(n+1)$), $\Xi_{n,3,D}$ has a $C$-good pair with
$B_V\le b_{1.24}\sqrt{\sum(1+T_i)^2}=231.03$ and $C\le205.29$.

### 6.3 Theorem 3 ($m=3$)

**Theorem 3.** [proved] For all $n\ge1$ and $D\in\mathbb R$, $\Xi_{n,3,D}$ has a $C$-good pair with $C=5266$.

*Proof.* R1 handles $D\le0$. For $n\in\{1,2\}$, R3 gives $\sqrt{n+3}\le\sqrt5$. For $n\ge2$ and
$D\le1.17(n+1)$, use §6.2 ($205.3$). For $D>1.17(n+1)$:

- if $n\ge n_0(3,\frac12)=2.78\cdot10^7$, then $1.17(n+1)\ge1.5(n+3)/\sqrt2$ (true for $n\ge19$), and Theorem 2
  with $\varepsilon=\frac12$ gives $649.5$;
- otherwise R3 gives $\sqrt{n_0+3}<5266$. ∎

The huge constant comes from using Theorem 2 for all $D>1.17(n+1)$. Copying §4.3 for $m=3$ would handle
$\Lambda\ge2.2(n+1)$, i.e. $D\ge1.47(n+1)$, with a moderate constant: numerically the Sonine bound gives
$\|X\|^2\le0.66$ there (`energy_m3_probe.txt`; not written out). That would leave only the window
$1.17(n+1)<D<1.47(n+1)$. In the window the Sonine bound fails for $m=3$: it exceeds $1$ at $\Lambda=1.755(n+1)$,
while the true value is $0.52$. Two routes would make the constant reasonable: bounds for the third differences of
$q$ (to extend HD$_3$ to $\theta=0.91$ by bounding $\eta[x_0,x_1,x_2]$ through second differences of
$\varepsilon$), or a phase-averaged energy bound.

### 6.4 Head domination for every fixed $m$, and Theorem 4

The proof of §6.2 used explicit bounds on the first and second differences of $q_\nu$ (Lemma R1), one order at a
time. For general $m$ we instead continue $q_\nu$ analytically in the order $\nu$. A continued fraction gives
uniform bounds on polydiscs of radius $\asymp\nu$, and Cauchy estimates then control all differences and
$\Lambda$-derivatives at once. The price is that the constants are not explicit.

Setting: the below regime, $\theta=0.7254$ (any $\theta<1$ works), $n\ge2$, $0<\Lambda\le\theta(n+1)$, $r$ and
$c_\Delta$ as in §3, and $\rho=(1-\theta)/3$. $K,K',\dots$ and $C_{j,l}$ denote finite constants that depend only
on $m$, $j$, $l$ and $\theta$. They are not computed.

**Lemma A (the Bessel ratio as an analytic function of the order).** [proved] For complex $\mu,\Lambda'$ put
$a_j(\mu,\Lambda')=\Lambda'^2/(4(\mu+j)(\mu+j+1))$, $j\ge1$. For real $\mu_0\ge n+1$ let
$\mathcal D(\mu_0)=\{(\mu,\Lambda'):|\mu-\mu_0|\le\rho\mu_0,\ |\Lambda'-\Lambda|\le\rho\mu_0\}$.

(a) $|a_j|\le\frac14$ on $\mathcal D(\mu_0)$ for all $j\ge1$.

(b) The continued fraction
$$Q(\mu;\Lambda')=\cfrac{\Lambda'/(2(\mu+1))}{1-\cfrac{a_1}{1-\cfrac{a_2}{1-\cdots}}}$$
converges uniformly on $\mathcal D(\mu_0)$ to an analytic function with $|Q|\le|\Lambda'|/|\mu+1|<1$.

(c) For real $\mu\ge n+1$ and real $0<\Lambda'\le\theta(n+1)$:
$Q(\mu;\Lambda')=J_{\mu+1}(\Lambda')/J_\mu(\Lambda')$, $0<Q\le r$, and
$Q(\mu;\Lambda')=\Lambda'/(2(\mu+1)-\Lambda'Q(\mu+1;\Lambda'))$.

*Proof.* (a) $|\Lambda'|\le\theta(n+1)+\rho\mu_0\le(\theta+\rho)\mu_0$, and $|\mu+j|\ge\operatorname{Re}\mu+j\ge(1-\rho)\mu_0$
for $j\ge1$. Since $\theta+2\rho<1$, $|\Lambda'|^2\le|\mu+j|\,|\mu+j+1|$.
(b) Worpitzky's theorem: if $|a_j|\le\frac14$ for all $j$, then $w=a_1/(1-a_2/(1-\cdots))$ converges uniformly
in the $a_j$, and all tails and approximants lie in $|w|\le\frac12$. So the approximants are analytic on
$\mathcal D(\mu_0)$ (no denominator vanishes) and converge uniformly, and the limit is analytic. From
$|1-w|\ge\frac12$, $|Q|\le|\Lambda'|/|\mu+1|\le(\theta+\rho)/(1-\rho)<1$.
(c) The tails satisfy $w(\mu)=a_1(\mu)/(1-w(\mu+1))=\frac{\Lambda'}{2(\mu+1)}Q(\mu+1)$, because
$a_j(\mu+1)=a_{j+1}(\mu)$. This is the stated recursion. For real arguments, $0<a_j\le\theta^2/4$. By induction,
all approximant tails lie in $[0,w_*]$ with $w_*=(1-\sqrt{1-\theta^2})/2$, the fixed point of
$w=(\theta^2/4)/(1-w)$. Hence $0<Q\le(\theta/2)/(1-w_*)=r$. The identification with $J_{\mu+1}/J_\mu$ is the
classical S-fraction (DLMF 10.10.1, after an equivalence transformation, with $\nu=\mu+1$). It is valid because
$J_\mu(\Lambda')>0$ for $0<\Lambda'\le\theta\mu<j_{\mu,1}$. ∎

**Lemma T (the node function).** [proved] For real $\nu\ge n$ let $\tau(\nu)=\nu-\Lambda Q(\nu+1;\Lambda)$. Then
$\tau(k)=\Lambda\sigma_k$ for integers $k\ge n$, $\tau$ is real-analytic, and

(a) $1\le\tau'\le1+c_\Delta$, where $c_\Delta=2r^2/(1-r^2)=c'\theta^2=0.4528$;

(b) $|\tau^{(l)}(\nu)|\le l!\,\theta\rho^{-l}(\nu+1)^{1-l}$ for $l\ge2$.

So $\tau$ is an increasing bijection $[n,\infty)\to[\tau(n),\infty)$. Its inverse $\nu(x)$ satisfies
$(1+c_\Delta)^{-1}\le\nu'\le1$ and $|\nu^{(l)}(x)|\le C_l(\nu(x)+1)^{1-l}$.

*Proof.* $\tau(k)=k-\Lambda q_{k+1}=\Lambda\sigma_k$ by Lemma A(c). For $l\ge1$, Cauchy's estimate on the disc
$|\mu-(\nu+1)|\le\rho(\nu+1)$, where $|Q|\le1$, together with $\Lambda\le\theta(\nu+1)$, gives
$\Lambda|\partial^l_\mu Q(\nu+1;\Lambda)|\le l!\,\theta\rho^{-l}(\nu+1)^{1-l}$. This is (b), because
$\tau^{(l)}=-\Lambda\partial_\mu^lQ$ for $l\ge2$. (a) Put $u(\mu)=-\Lambda\partial_\mu Q(\mu;\Lambda)$, so
$|u|\le\theta/\rho$ by the case $l=1$. Differentiating the recursion of Lemma A(c) gives
$u(\mu)=Q(\mu)^2(2+u(\mu+1))$, and $0<Q\le r<1$. Iterating,
$u(\mu)=2\sum_{i\ge0}\prod_{l\le i}Q(\mu+l)^2\in(0,2r^2/(1-r^2)]$. Now $\tau'(\nu)=1+u(\nu+1)$. The identity
$2r^2/(1-r^2)=c'\theta^2$ follows from $\beta=\theta/r$. The inverse-function bounds follow by induction from
$\nu'=1/\tau'(\nu)$. Each term of $\nu^{(l)}$ is $\pm(\tau')^{-a}\prod_i\tau^{(l_i)}(\nu)$ with
$\sum_i(l_i-1)=l-1$. ∎

(Lemma T(a) recovers Lemma R1(a) for the node spacing, $\Lambda\Delta_k=\tau(k+1)-\tau(k)\in[1,1+c_\Delta]$.)

**Lemma Z (Bell corrections).** [proved] For $j\ge0$ and integers $k\ge n$ let
$\mathcal Y_j(k)=\Lambda^jY_j(\sigma_k,\partial_\Lambda\sigma_k,\dots,\partial_\Lambda^{j-1}\sigma_k)$. Then
$\partial_\Lambda^j\gamma_k=\Lambda^{-j}\gamma_k\mathcal Y_j(k)$ (Lemma S(c)). There are real-analytic functions
$\zeta_j$ on $[n,\infty)$ with
$$\mathcal Y_j(k)=\tau(k)^j+\zeta_j(k)\quad(k\ge n),\qquad\bigl|(\zeta_j\circ\nu)^{(l)}(x)\bigr|\le C_{j,l}\,(\nu(x)+1)^{j-1-l}\quad(x\ge\tau(n),\ l\ge0).\tag{6.4}$$

*Proof.* $Y_j$ is isobaric (weight $j$, its $i$-th argument having weight $i$). So
$\mathcal Y_j(k)=Y_j(\tau_0,\dots,\tau_{j-1})$ with $\tau_i=\Lambda^{i+1}\partial_\Lambda^i\sigma_k$. By Lemma A(c),
$q_{k+1}(\Lambda')=Q(k+1;\Lambda')$ for real $\Lambda'\in(0,\Lambda]$. Both sides are analytic in $\Lambda'$ near
$\Lambda$, so their $\Lambda'$-derivatives at $\Lambda$ agree. Since $\sigma_k=k/\Lambda-q_{k+1}$, this gives
$\tau_i=T_i(k)$, where
$$T_i(\nu):=(-1)^ii!\,\nu-\Lambda^{i+1}\,\partial_{\Lambda'}^iQ(\nu+1;\Lambda')\big|_{\Lambda'=\Lambda},\qquad T_0=\tau .$$
Set $\zeta_j=Y_j(T_0,\dots,T_{j-1})-T_0^j$.

Fix real $\nu_0\ge n$ and let $\delta=\rho(\nu_0+1)/2$. If $|\nu-\nu_0|\le\delta$ and $|\Lambda'-\Lambda|\le\delta$,
then $(\nu+1,\Lambda')\in\mathcal D(\nu_0+1)$. By Lemma A(b) and Cauchy's estimate in $\Lambda'$,
$|\partial^i_{\Lambda'}Q|\le i!\,\delta^{-i}$. With $\Lambda\le\theta(\nu_0+1)$ this gives $|T_i(\nu)|\le A(\nu_0+1)$
on $|\nu-\nu_0|\le\delta$ for $i<j$, where $A=A(j,\theta)\ge1$.

$Y_j-x_1^j$ is the sum over the set partitions of $\{1,\dots,j\}$ with at most $j-1$ blocks, the block sizes giving
the indices. So it has at most $B_j$ (Bell number) monomials, each of degree at most $j-1$. Hence
$|\zeta_j|\le B_jA^{j-1}(\nu_0+1)^{j-1}$ on that disc. Cauchy's estimate gives
$|\zeta_j^{(l)}(\nu_0)|\le l!\,\delta^{-l}B_jA^{j-1}(\nu_0+1)^{j-1}$, which is of order $(\nu_0+1)^{j-1-l}$.
(6.4) then follows from Faà di Bruno and Lemma T: each term of $(\zeta_j\circ\nu)^{(l)}$ is
$\zeta_j^{(p)}(\nu)\prod_{B}\nu^{(|B|)}$ over a partition of $l$ into $p$ blocks, so it is
$O((\nu+1)^{j-1-p}(\nu+1)^{p-l})$. ∎

**Proposition HD$_m$.** [proved; constants not explicit] For every $m\ge1$ there are $N(m)$ and $T(m)$ such
that, for $n\ge N(m)$ and $0<\Lambda\le\theta(n+1)$, every $w\in V$ satisfies
$$\sum_{k\ge n+m}|w_k|\le T(m)\max_{n\le k<n+m}|w_k| .$$
Hence the dual vectors of Lemma H exist with $T_i\le T(m)$, and every orthonormal basis of $V$ is bounded on $I$ by
$b_{1.24}\sqrt m\,(1+T(m))$.

*Proof.* By Lemma S(b,c), $w_k=\gamma_k\varphi(k)$ for $k\ge n$, with $\varphi=\sum_{j<m}\beta_j\mathcal Y_j$ and
$\beta_j=\Lambda^{-j}b_j$. Set $x_s=\tau(n+s)$ and $f=p+z$ on $[x_0,\infty)$, where
$p(x)=\sum_{j<m}\beta_jx^j$, $z_j=\zeta_j\circ\nu$ and $z=\sum_j\beta_jz_j$. Then $f(x_s)=\varphi(n+s)$ by
Lemma Z. By Lemma T, $x_{s+1}-x_s\in[1,1+c_\Delta]$ and $0<x_0\le n$. Let $M=\max_{s<m}|f(x_s)|$.

*Step 1 (head divided differences).* Since $x_l-x_0\ge l$, induction gives $|f[x_0,\dots,x_l]|\le2^lM/l!$.

*Step 2 (coefficients).* For $l<m$, $x^j[x_0,\dots,x_l]=h_{j-l}(x_0,\dots,x_l)$ (complete homogeneous symmetric
polynomial; $0$ for $j<l$). By the mean-value theorem for divided differences of the real smooth function $z_j$,
$z_j[x_0,\dots,x_l]=z_j^{(l)}(\xi_{lj})/l!$ for some $\xi_{lj}\in[x_0,x_l]$. With $\hat\beta_j=n^j\beta_j$,
$$\bigl(n^lf[x_0,\dots,x_l]\bigr)_{l<m}=(A_0+A_1)\hat\beta,\qquad(A_0)_{lj}=n^{l-j}h_{j-l}(x_0,\dots,x_l),\quad(A_1)_{lj}=n^{l-j}z_j^{(l)}(\xi_{lj})/l!.$$
$A_0$ is upper unitriangular. Since $x_i\le n+(1+c_\Delta)m$, its entries are at most
$\binom jl(1+(1+c_\Delta)m/n)^{j-l}\le\binom jl3^{j-l}$ for $n\ge m$, so $\|A_0^{-1}\|_\infty\le K$. By (6.4)
with $\nu(\xi_{lj})\in[n,n+m]$, $|(A_1)_{lj}|\le K'/n$. For $n\ge N(m)=\max(m,2mKK')$ the Neumann series gives
$\|(A_0+A_1)^{-1}\|_\infty\le2K$. Then Step 1 gives
$$|\beta_j|\le K''n^{m-1-j}M\qquad(j<m).$$

*Step 3 (extrapolation).* For $s\ge m$, Newton's formula with remainder reads
$$f(x_s)=\sum_{l<m}f[x_0,\dots,x_l]\prod_{i<l}(x_s-x_i)+f[x_0,\dots,x_{m-1},x_s]\prod_{i<m}(x_s-x_i).$$
Since $\deg p<m$, $f[x_0,\dots,x_{m-1},x_s]=\sum_j\beta_jz_j^{(m)}(\xi_j)/m!$ with $\nu(\xi_j)\ge n$. By (6.4)
and Step 2 this is at most $\sum_{j<m}K''n^{m-1-j}M\,C_{j,m}n^{j-1-m}/m!\le K'''n^{-2}M$. Since
$0<x_s-x_i\le(1+c_\Delta)s$,
$$|f(x_s)|\le M\,P_m(s),\qquad P_m(s)=\sum_{l<m}\frac{2^l}{l!}\bigl((1+c_\Delta)s\bigr)^l+K'''\bigl((1+c_\Delta)s\bigr)^m .$$

*Step 4 (weights).* $|\gamma_{k+1}/\gamma_k|=\frac{k+2}{k+1}q_{k+1}$, so $M\le\max_{s<m}|w_{n+s}|/|\gamma_{n+m-1}|$
and $|\gamma_{n+s}/\gamma_{n+m-1}|\le(1+\frac{s-m+1}3)r^{s-m+1}$ for $s\ge m$. Hence
$$\sum_{s\ge m}|w_{n+s}|\le\max_{s<m}|w_{n+s}|\cdot\sum_{s\ge m}\Bigl(1+\frac{s-m+1}3\Bigr)r^{s-m+1}P_m(s)=:T(m)\max_{s<m}|w_{n+s}|.$$
The head map is bijective (Lemma H), so the dual vectors are the $w$ with head $e_i$. ∎

**Theorem 4.** [proved; $C(m)$ not explicit] For every $m\ge1$ there is $C(m)<\infty$ such that for all $n\ge1$
and $D\in\mathbb R$, $\Xi_{n,m,D}$ has a $C(m)$-good pair.

*Proof.* R1 handles $D\le0$. Let $D>0$.

- *Below:* $n\ge\max(N(m),2)$ and $D\le1.17(n+1)$, so $\Lambda=0.62D\le0.7254(n+1)$. Proposition HD$_m$ and
  (1.1) give $C\le\max\{1.3005,\ 0.88858\,b_{1.24}\sqrt m(1+T(m))\}$.
- *Above:* $D>1.17(n+1)$ and $n\ge\max(n_0(m,\frac12),10m)$. Theorem 2 applies, because
  $1.17(n+1)\ge1.5(n+m)/\sqrt2$ for $n\ge9.71m-10.7$.
- *The finitely many remaining $n$:* R3 gives $\sqrt{n+m}$. ∎

**Corollary 4'.** [proved; non-explicit] Replace $C(k)$ by $\max_{j\le k}C(j)$, so it is nondecreasing. Then for all
$n,m\ge1$ and $D\in\mathbb R$, $\Xi_{n,m,D}$ has a $C(\min(n,m))$-good pair. So a uniform bound fails, if at all,
only when both clusters are large.

*Proof.* By R2, $\mathcal H(\Xi_{n,m,D})=e_D\mathcal H(\Xi_{m,n,-D})$. Apply Theorem 4 to $\Xi_{n,m,D}$ (constant
$C(m)$) or to $\Xi_{m,n,-D}$ (constant $C(n)$). ∎

*Remarks.* (i) For $m=2,3$ this reproves HD$_2$ and HD$_3$ only for $n\ge N(m)$, with non-explicit constants.
§4.2 and §6.2 are explicit and hold for all $n\ge2$.
(ii) Lemma A is the only Bessel input. It replaces the order-by-order contraction recurrences of Lemma R1.
Numerically (`worpitzky_check.txt`): the continued fraction matches $J_{\mu+1}/J_\mu$ to $10^{-31}$ at integer and
non-integer orders. On boundaries of $\mathcal D(\mu_0)$, $|a_j|\le0.196$ and $|Q|\le0.68|\Lambda'|/|\mu+1|$. On
the real axis, $\tau'\in[1.00002,1.431]$ against the proved $[1,1.4528]$. The scaling (6.4) was also checked
directly (`lemma_z_check.txt`, $\Lambda=0.7254(n+1)$, $n\le5120$). $\zeta_j(n)/(n+1)^{j-1}$ converges, to
$-1.45,-3.00,-4.13,-4.73$ for $j=2,\dots,5$. The $m$-th divided differences of $\zeta_j\circ\nu$ over
$\tau(n),\dots,\tau(n+m)$, multiplied by $(n+1)^{m+1-j}$, stay bounded. For $j=2$ they converge, to about
$-1.61,2.33,-3.37,4.9$ for $m=2,\dots,5$, so (6.4) is sharp there. For $j\ge3$ they decay like $1/n$.
(iii) Every Cauchy radius above is explicit, so explicit $N(m)$ and $T(m)$ are a bookkeeping matter. The method
cannot be uniform in $m$. The dual vectors are unique, and with $A$ the head-to-tail map we have
$\max_iT_i\le\tau=\sum_k\|\mathrm{row}_k(A)\|_2\le\sum_iT_i\le m\max_iT_i$. Numerically $\tau$ grows exponentially in
$m$ (table below), so $\max_iT_i\ge\tau/m$ does too.

Numerical size of the head-domination ratio $\tau\ge\max_iT_i$, which is bounded in $n$ as Proposition HD$_m$
predicts:

| $D/n=1.17$ | $n=32$ | $128$ | $512$ | $1024$ | $2048$ |
|---|---|---|---|---|---|
| $m=2$ | 1.59 | 1.96 | 2.10 | 2.13 | 2.14 |
| $m=4$ | 5.3 | 9.0 | 11.0 | 11.4 | 11.6 |
| $m=8$ | 35 | 145 | 281 | 324 | 349 |

## 7. Numerics [numerical]

Script `fixed_m_scan.py`: GS of the second block in the coefficient domain (mpmath, 60–80 digits), evaluated on
$|t|\le1/L$.

*Below* ($L=1.24$, $D/n\in\{0.25,\dots,1.17\}$, $n\in\{32,\dots,2048\}$, $m\in\{2,3,4,8\}$): $\max\sup_I$ of the
second-block functions is $1.686$, always below $b_{1.24}=1.691$. So the second block behaves like the Chebyshev
block. $\tau$ grows with $D/n$ and with $m$ (table above), but saturates in $n$.

*Above* ($L=3$, $D/n\in\{1.17,1.5,2,3,6\}$, $n\le512$):

| $D/n$ | $m=2$ | $m=3$ | $m=4$ | $m=8$ |
|---|---|---|---|---|
| sup on $I$, $n=512$, $D/n=1.17$ | 1.07 | 1.14 | 1.24 | 1.24 |
| $\lambda_{\min}(G)$, $D/n=1.17$ | 0.72 | 0.48 | 0.27 | 0.0070 |
| $\lambda_{\min}(G)$, $D/n=2$ | 0.94 | 0.86 | 0.76 | 0.27 |
| $\lambda_{\min}(G)$, $D/n=6$ | 0.998 | 0.994 | 0.989 | 0.94 |

$\lambda_{\min}(G)$ is essentially independent of $n$ ($n=32,128,512$ agree to about $\pm0.02$), and it decreases
roughly geometrically in $m$ at fixed $D/n$.

Over all fixed-$m$ scans ($m\le8$), the largest sup on $I$ is $1.686$, in the below regime ($m=8$, $n=512$,
$D/n=0.25$). The good-pair constant there is $1.686\cdot0.8886=1.50$. In the above regime the largest is $1.657$
($m=8$, $n=32$, $D/n=1.17$), with good-pair constant $1.06$.

*Equal clusters $m=n$* (`fixed_m_scan_L1.24_equal.txt`, `fixed_m_scan_L3_equal.txt`; 120–300 digits). This is the
same degree-order Gram–Schmidt construction with switched weights, in the setting of Problem `prob:two` of the
paper.

| $m=n$ | below, $D/n=0.6/0.9/1.17$ | above, $D/n=1.17/1.5/2/3$ | $\lambda_{\min}(G)$ above, $D/n=1.5/2/3$ |
|---|---|---|---|
| 16 | 1.676 / 1.670 / 1.671 | 1.636 / 1.596 / 1.432 / 1.224 | $6\cdot10^{-8}$ / $2.7\cdot10^{-3}$ / $0.095$ |
| 32 | 1.685 / 1.677 / 1.691 | 1.769 / 1.980 / 1.831 / 1.247 | $3\cdot10^{-17}$ / $3.4\cdot10^{-8}$ / $2.5\cdot10^{-4}$ |
| 48 | – | – / 2.076 / 1.649 / – | $1\cdot10^{-26}$ / $4.8\cdot10^{-13}$ / – |
| 64 | – | – / 2.142 / 1.625 / – | $3\cdot10^{-36}$ / $9.5\cdot10^{-18}$ / – |

Below, the second block stays under $b_{1.24}=1.691$. Above, at $D/n=1.5$, the sup increases with $n$:
$1.60,1.98,2.08,2.14$. The increments shrink ($+0.38,+0.10,+0.07$), and the good-pair constant is at most
$2.14\cdot0.642=1.38$. At $D/n=2$ the values are not monotone in $n$. The maximum is attained by second-block
functions of middle index ($l\approx0.6$–$0.7\,n$). $\lambda_{\min}(G)$ decays exponentially in $n=m$.

## 8. The case $m\asymp n$, and what fails

* **$\lambda_{\min}(G)$ cannot be used for $m\asymp n$** [numerical]. At fixed $D/n$, $\lambda_{\min}(G)$ decays
  roughly geometrically in $m$. So any bound $B_V\le(\sum|r_l|^2/\lambda_{\min})^{1/2}$ (§4.3, Theorem 2) degrades
  exponentially in $m$. Heuristically, the near-null directions of $G$ are $p\in\mathcal P_{m-1}$ concentrated near
  $t=\pm1$, where $\mathcal P_{n-1}$ resolves the oscillation of $E$ (the "layers" of the paper). The corresponding
  normalised elements of $V$ live near the ends of $3I$ and are small on $I$. So this is an obstruction to the
  method, not to the problem. A proof for $m\asymp n$ needs a localised orthonormalisation that controls the sup on
  $I$ of functions in near-null directions. It cannot go through $\lambda_{\min}$.
* **Head domination for $m\asymp n$ fails** [numerical]: $\tau$ grows exponentially in $m$ (e.g. $2.1$, $11.6$,
  $349$ for $m=2,4,8$ at $n=2048$). Lemma H loses $\sqrt m(1+T)$, so it is useless for large $m$, even though the
  actual sups stay at $1.69$.
* **Toeplitz/Szegő.** $X$ is a Toeplitz-plus-Hankel truncation of multiplication by $e^{i\Lambda\cos\phi}$ on odd
  functions. A Szegő/Avram–Parter limit predicts the eigenvalue distribution of $X^*X$ for $n,m\to\infty$ with
  $m/n$ and $D/n$ fixed. It concentrates near $0$ and $1$, which explains the decay of $\lambda_{\min}(G)$, but it
  says nothing about sups on $I$. [heuristic, not pursued]
* **Airy transition.** For fixed $m$ the switch at $D=1.17(n+1)$ keeps both regimes away from the turning point
  ($\Lambda\approx n$), as in Theorem D. The $n^{1/6}$ window of Remark D(b) of the paper is avoided, and no Airy
  asymptotics are needed. [proved, by construction]
* **Interpolation nodes.** Not pursued.
* **Negative answer.** No evidence. For fixed $m\le8$, all computed sups are at most $1.69$, flat in $n$. For
  $m=n$ the degree-order Gram–Schmidt basis grows slowly (next item), but the optimised bases of the paper's Table 1
  stay near the barrier. [failed to find an obstruction]
* **Sonine energy for $m=3$ at the switching point.** Fails ($1.15>1$, §6.3). [failed]

* **Degree-order Gram–Schmidt for $m=n$** [numerical, §7]. With the switched weights, the sup on $I$ at
  $D/n=1.5$ grows slowly in the range computed ($1.60\to2.14$ for $n=16\to64$). These $D$ satisfy the hypothesis of
  `prop:remainders` with $\delta\approx0.14$, so the remainders $r_l$ are bounded by about $4.8$. The growth comes
  from the orthonormalisation ($\lambda_{\min}(G)\approx10^{-36}$ at $n=64$). The data do not decide boundedness.
  They suggest that for $m\asymp n$ the degree order within the second block is not the right orthonormalisation;
  compare the optimised bases of Table 1 of the paper, which stay within $2.3\%$ of the barrier.
* **Kernel density: no obstruction** [proved part / numerical part]. If $V$ has an orthonormal basis bounded by $B$
  on $|t|\le1/L$, then $K_V(t,t)\le B^2m$ there. This necessary condition holds automatically when $m\asymp n$.
  *Claim* [proved, from `eq:BE`]: for every $N$-point multiset $\Xi$ and $x\in I$,
  $K_{W_3}(x,x)\le9.49N$ and $K_{W_{1.24}}(x,x)\le51.7N$.
  *Proof.* Apply `eq:BE` (stated in the paper for every interval) to $I_x=[x-a/3,x+a/3]$, so $3I_x=[x-a,x+a]$:
  $|v(x)|^2\le\frac{3N}{2a}\int_{3I_x}|v|^2\le\frac{3N}{2a\,w_a}\int|v|^2W_L$, where $w_a=\min_{[-a,1+a]}W_L$. Take
  $a=1/2$, $w_a=\frac4{3\pi}\frac{\sqrt5}3=0.3163$ for $L=3$, and $a=0.081$, $w_a=0.3584$ for $L=1.24$. Multisets
  follow by the limit argument of R3. ∎
  Hence $K_V\le K_{\mathcal H}\le51.7(n+m)$ on $I$. Numerically the truth is much smaller and flat in $n=m$:
  $\max_IK_V(t,t)/m\in[0.60,0.76]$ for $L=3$ ($n\le192$, $1.17\le D/n\le3$) and $\in[1.32,1.51]$ for $L=1.24$
  ($n\le128$, $0.6\le D/n\le3$). For
  comparison, $\max_IK_{\mathcal P_{n-1}}(t,t)/n\to b_{1.24}^2/2=1.43$ for $L=1.24$ (`equal_kernel_*.txt`).
  So the missing lemma of §10 is a "flat basis from bounded kernel density" statement for the specific space $V$.
  I know of no general theorem that gives such a basis from the kernel bound alone, so the structure of $V$ must
  enter.
* **Other orthonormalisations for $m=n$** [numerical] (`equal_kernel.py`; sups over $|t|\le1/L$). For $L=3$ and
  $D/n=1.5$:

  | $n=m$ | 16 | 32 | 48 | 64 | 96 | 128 | 160 | 192 |
  |---|---|---|---|---|---|---|---|---|
  | Löwdin $YG^{-1/2}$ | 1.56 | 1.56 | 1.75 | 1.73 | 1.78 | 1.80 | 1.92 | 1.82 |
  | degree-order GS | 1.60 | 1.98 | 2.08 | 2.14 | 2.29 | 2.56 | 2.68 | 2.74 |
  | eigenbasis of $G$ | 1.50 | 2.04 | 2.33 | 2.53 | 2.82 | 3.02 | 3.15 | 3.27 |

  The Löwdin basis (canonical given the $r_l$) appears to level off near $1.8$–$1.9$, while the other two grow
  roughly like $\log n$. For $L=1.24$ and $D/n\le1.17$, Gram–Schmidt is flat at $1.67$–$1.69$ ($n\le64$) and Löwdin
  is at $1.8$–$2.3$.
* **Choice of weight for $m=n$** [numerical] (`equal_kernel_L1.24turn.txt`, `_switch.txt`, `_Lscan.txt`).
  Degree-order GS with the fixed weight $W_{1.24}$ stays at $1.68$–$1.69$ for all computed $D/n\in[0.6,1.65]$
  ($n=m\in\{32,64\}$, and $D/n\in\{1.5,1.613\}$ for $n=128$). This includes the turning point $\Lambda=n$
  ($D/n=1.613$), where no $n^{1/6}$ growth is
  visible, unlike the one-point case (Remark D(b) of the paper). It grows for $D/n\ge1.7$: $1.76$ at $1.7$ and
  $2.12$ at $2.0$ for $n=128$. With $W_3$ it is at most $1.74$ for $D/n\ge2$ ($n=64,128$), but $2.30$/$2.40$ at
  $D/n=1.75$ ($n=64/128$). Intermediate $L\in\{1.6,2,2.5\}$ are not better. So for equal clusters the switch
  should sit near $D/n\approx1.6$–$2$, not at $1.17$. The worst ratio lies in the window $1.6\lesssim D/n\lesssim2$
  (`equal_kernel_cross.txt`, grid step $0.05$):

  | $n=m$ | 32 | 64 | 128 |
  |---|---|---|---|
  | $\max_{1.55\le D/n\le2}\min(\mathrm{GS}_{1.24},\mathrm{GS}_3)$ | 1.69 | 1.89 | 2.19 |
  | worst $D/n$ | – | 1.95 | 1.90 |

  The Löwdin basis is not better in the window ($2.04$ at $n=128$, $D/n=1.75$, $L=3$). So the best tested
  construction grows by about $0.2$–$0.3$ per doubling of $n=m$, consistent with $c\log n$. These data neither
  support nor refute a uniform bound.
* **For $m=n$ the bound must come from cancellation** [numerical] (`equal_l1.py`). Write the Gram–Schmidt vectors
  as $e_j=\sum_{k\ge n}Q_{kj}U_k$. Their $\ell^1$ coefficient norms grow roughly like $n^{1/2}$: $\max_j\|Q_{\cdot j}\|_1$
  is $3.75\to4.85$ ($L=1.24$, $D/n=0.6$) and $7.92\to10.94$ ($L=3$, $D/n=1.5$) from $n=32$ to $64$. They are not
  close to $U_{n+j}$: the mean of $|Q_{n+j,j}|^2$ is $0.01$–$0.15$. Yet the sups stay at $1.69$ ($L=1.24$). So
  $b_L\|Q_{\cdot j}\|_1$, the quantity behind Lemma H and every other absolute-coefficient bound, is off by a
  factor that grows with $n$. A proof for $m\asymp n$ must use cancellation in $\sum_kQ_{kj}U_k(t)$, as
  `lem:JA` does for single partial sums.

## 9. Novelty

As far as I can tell the following are new. (i) The description of the second-cluster remainders as $\Lambda$-jets
of the one-point remainder (Lemma S), with the explicit Bell-polynomial form of the coefficients in terms of
$\sigma_k=k/\Lambda-J_{k+2}/J_{k+1}$. This turns the second cluster into "polynomials in the node variable
$\sigma_k$". (ii) Contraction bounds for the first and second differences of Bessel ratios in the evanescent range,
obtained by iterating the exact affine recurrences (Lemma R1). They need no asymptotics and have explicit constants.
(iii) The dual-basis head-domination criterion (Lemma H, Proposition HD$_3$). It proves uniform sup bounds for the
degree-order Gram–Schmidt basis of the second cluster by Lagrange extrapolation in the node variable. (iv) The
Sonine-energy bound for the cross-Gram matrix, and the non-stationary-phase lower bound for $\lambda_{\min}(G)$.
(v) Using the order-analytic continuation of the Bessel ratio (Worpitzky's theorem on polydiscs of radius $\asymp\nu$)
to control all finite differences in the order and all $\Lambda$-derivatives of $J_{\nu+1}/J_\nu$ at once, uniformly
up to $\Lambda\le\theta\nu$ (Lemmas A, T, Z). Together with Newton extrapolation in $\tau=\Lambda\sigma$, this
proves head domination for every fixed $m$ (Proposition HD$_m$).

Consequently: the first uniform results for two polynomial clusters at distance $\asymp n$. These are $m=2$ with
$C=8.88$, $m=3$ with a finite explicit constant, every fixed $m$ when $D\ge(1+\varepsilon)(n+m)/\sqrt2$ with
explicit constants, and every fixed $m$ for all $D$ with a non-explicit $C(m)$ (Theorem 4). The paper's
`lem:JA`, `prop:remainders` and `lem:besselratio` are used as black boxes. Sonine's energy argument, Bessel
recurrences, the Riccati equation for $J_{\nu+1}/J_\nu$, the S-fraction for $J_{\nu+1}/J_\nu$, Worpitzky's theorem,
Cauchy estimates, Lagrange/Newton interpolation and integration by parts are classical.

## 10. Smallest missing lemma

Fixed $m$ is done (Theorem 4), and by Corollary 4' the constant depends only on $\min(n,m)$. What remains is
uniformity when both clusters are large, the essential case being $m\asymp n$. Both proofs bound one
specific basis of $V=(I-\Pi)(E\mathcal P_{m-1})$ through a quantity that degrades exponentially in $m$:
$\lambda_{\min}(G)$ above, and the head-domination ratio $T(m)$ below. The smallest missing lemma is:

**Missing lemma (flat basis of the remainder space).** There is an absolute $C$ such that for all $n,m\ge1$ and
$D>0$, with $L=1.24$ for $D\le1.17(n+1)$ and $L=3$ otherwise, the space $V$ has an orthonormal basis in
$L^2(\mu)$ that is bounded by $C$ on $|t|\le1/L$. The essential range is $D\asymp n\asymp m$.

By R0, R1 and (1.1), this lemma suffices. It would answer the test case positively with constant
$\max\{1.3005,\,0.8886\,\max(b_L,C)\}$. It is not known to be necessary, since a good pair may use another weight.
A necessary condition for the lemma is $\sup_{|t|\le1/L}K_V(t,t)\le C^2m$ for the reproducing kernel of $V$. For
$m\asymp n$ this condition holds, by the proved bound $K\le51.7N$ (§8). Section 8 gives two further constraints on
any proof. First, the near-null directions of $G$ (polynomials concentrated near $t=\pm1$) defeat every
$\lambda_{\min}$-based construction. Second, the $\ell^1$ norms of the coefficients in $(U_k)$ grow like $n^{1/2}$
even for a basis whose sups stay bounded. So the lemma must be proved with cancellation, for instance by writing the
basis vectors as $(I-\Pi)(Ep_j)$ and bounding them through Jacobi–Anger partial sums (`lem:JA`), and not through
coefficient sizes.

For fixed $m\ge3$, a smaller gap is reasonable explicit constants. It would suffice to make §6.4 explicit, or to
extend HD$_3$ to $\theta\approx0.91$ and the Sonine bound of §4.3 to $m=3$ for $\Lambda\ge2.2(n+1)$ (§6.3).

## 11. Claims ledger and files

| claim | tag | where |
|---|---|---|
| R0–R3 reductions | [proved] | §1 |
| Lemma S (structure, Bell form, $\partial\sigma=-\varepsilon$) | [proved] | §2; `m2_checks.py` (1) |
| Lemma R1 (a) $c'=0.8605$, (b) $c''=3.0663$ | [proved] | §3; `m2_checks.txt`, `hd3_and_sep.txt` |
| Lemma R2 (Sonine) | [proved, classical] | §3; `m2_checks.py` (3) |
| Lemma H (dual-basis bound) | [proved] | §4.1 |
| Theorem 1 ($m=2$, $C=8.88$) | [proved] | §4; `m2_checks.txt` (4) |
| Theorem 2 (fixed $m$, $D\ge(1+\varepsilon)(n+m)/\sqrt2$) | [proved] | §5; `hd3_and_sep.txt` (B) |
| Lemma E, Proposition HD$_3$, Corollary ($205.3$) | [proved] | §6.1–6.2; `hd3_and_sep.txt` (A) |
| Theorem 3 ($m=3$, $C=5266$) | [proved] | §6.3 |
| Lemma A (Worpitzky continuation of $J_{\nu+1}/J_\nu$ in $\nu$), Lemma T, Lemma Z | [proved] | §6.4; sanity checks `worpitzky_check.txt`, `lemma_z_check.txt` |
| Proposition HD$_m$ (every $m$, $n\ge N(m)$) | [proved, non-explicit] | §6.4 |
| Theorem 4 (every fixed $m$, all $n$, $D$) | [proved, non-explicit $C(m)$] | §6.4 |
| Corollary 4' ($C(\min(n,m))$-good pairs) | [proved, non-explicit] | §6.4 |
| Sonine bound for $m=3$ at $\Lambda\ge2.2(n+1)$ ($\le0.66$) | [numerical] | `energy_m3_probe.txt` |
| sups $\le1.69$, $\tau$ saturating, $\lambda_{\min}(G)$ tables | [numerical] | §7; `fixed_m_scan_*.txt` |
| $\lambda_{\min}(G)\to0$ geometrically in $m$ | [numerical] | §7–8 |
| Kernel bound $K_{W_L}(x,x)\le c_LN$ on $I$ ($c_3=9.49$, $c_{1.24}=51.7$) | [proved, from `eq:BE`] | §8 |
| $m=n$: $\max_IK_V/m\le1.51$ flat; Löwdin sup $\le1.92$ ($n\le192$, $L=3$, $D/n=1.5$); GS flat $1.69$ for $L=1.24$, $D/n\le1.65$; worst best-of-two GS $1.69/1.89/2.19$ ($n=32/64/128$) | [numerical] | §8; `equal_kernel_*.txt` |
| $m=n$: GS coefficient $\ell^1$ norms grow like $n^{1/2}$ while sups stay bounded (cancellation needed) | [numerical] | §8; `equal_l1.txt` |
| Szegő heuristic | [heuristic] | §8 |
| Negative answer | [failed] | §8 |

Files in `code_D/`: `fixed_m_scan.py` (+ `fixed_m_scan_L1.24_below.txt`, `_below_large.txt`, `_L3_above.txt`,
`_equal.txt`), `m2_checks.py` (+ `.txt`), `hd3_and_sep.py` (+ `.txt`), `energy_m3_probe.py` (+ `.txt`),
`worpitzky_check.py` (+ `.txt`), `lemma_z_check.py` (+ `.txt`), `equal_kernel.py` (+ `equal_kernel_L3.txt`, `_L1.24.txt`, `_Lscan.txt`,
`_L1.24turn.txt`, `_switch.txt`, `_window*.txt`, `_cross.txt`), `equal_l1.py` (+ `.txt`).
