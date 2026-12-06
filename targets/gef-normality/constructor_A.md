# constructor_A — gef-normality (P064-Q1/Q2/Q3 = P067-Q1/Q2/Q3)

Author on any resulting paper: Paata Ivanisvili. All "[proved]" tags below are constructor-level: a complete written proof is
given here, pending hostile audit and blind reconstruction (`targets/ROLES.md`). Every external input is listed in §0.2 with
its hypotheses.

## Summary of results
| # | Statement | Tag |
|---|---|---|
| M | **Lemma M** (mixed clustering). For real bounded compactly supported $g,\phi$ and $k\ge2$: $\lvert\kappa_k\big(\int g\bar U\,dA+\sum_{a\in\mathcal Z_F}\phi(a)\big)\rvert\le C_k(\lVert g\rVert_k^k+\lVert\phi\rVert_k^k)$, with $C_k$ depending only on $k$. | [proved] §1 |
| C | **Theorem C.** Let $0\le\alpha\le1$ and $h\in C^\alpha_0$ real. For $k\ge3$, $\lvert\kappa_k(n(R,h))\rvert\le C_k[h]_\alpha^{k-2}R^{-\alpha(k-2)}\sigma(R,h)^2$. Hence $R^\alpha\sigma(R,h)\to\infty$ implies asymptotic normality. | [proved] §2 |
| C1 | **Q1 answered YES.** Every real compactly supported Lipschitz $h\not\equiv0$, in particular every $h\in C^1_0\setminus\{0\}$, is normal. | [proved] §2.3 |
| C2 | **Q2 answered YES** for $0<\alpha\le1$. At $\alpha=0$: bounded $h$ with $\sigma\to\infty$ is normal, improving P063 Thm 1.5 ($\sigma\ge R^\delta$) for GEF zeros. Sharp: NS's $\lvert x\rvert^\alpha\psi$ has $R^\alpha\sigma\asymp1$ and is abnormal. | [proved] §2.3 |
| L | **Q3, reading (L).** For $2<p<\infty$ and $h\in L^p$ compactly supported, $\liminf R^{-2/p}\sigma>0$ implies normality. With $\alpha=-2/p$ this is NS's conjecture with $\epsilon=0$. | [proved] §3 |
| wL | **Q3, reading (wL).** For $h\in L^{p,\infty}$ compactly supported, $R^{-2/p}\sigma\to\infty$ implies normality. This is the exact analogue of Q2. | [proved] §3 |
| S | **Sharpness of wL.** $h_s=\lvert x\rvert^{-s}\psi$ with $0<s<1$ has $R^{-s}\sigma\to c_s>0$ and is abnormal. | [proved] §3.3 |
| Z | **Q3, reading (Z), answered NO.** For each $\alpha\in(-1,0)$ there is a real compactly supported $h\in L^2\cap B^\alpha_{\infty,\infty}$ with $\sigma(R,h)\ge c\,R^{1/2-\beta}\ge R^{-\alpha+\epsilon}$ for all large $R$ that is not asymptotically normal (along a sequence $R_k\to\infty$). | [proved] §4 |
| N | $\kappa_4$ of the oscillating-bump limit law has both signs (sign check for §4). | [numerical] §5 |

**Mechanism.** NS split $h=h_L+h_H$ at frequency $R$. The low part is a linear functional of the potential $\bar U$; the high part
is a bounded linear statistic of the zeros. Lemma M bounds all joint cumulants of these two pieces by $L^k$ norms, with no loss.
NS's $L^2$ estimates ($\|h_H\|_2^2\lesssim R^{-2}\sigma^2$, $\|\Delta h_L\|_2^2\lesssim R^2\sigma^2$) then convert $L^k$ norms into $\sigma^2$ times
powers of the $L^\infty$ bounds. Lemma M follows the P063 route: Kac–Rice, Claim 3.3, Ursell functions. The new ingredients are
the logarithmic weights $\bar U(x_i)$ inside the Kac–Rice densities, and a log-singularity majorant that survives the Ursell
induction and the Hölder trick.

**Points the auditor should check first.**
1. Lemma M4: P063 Claim 3.3 applied to mixed configurations (potential points and zeros).
2. Lemma M1: the weighted Kac–Rice identity with the unbounded weights $\log|F^*|$ (truncation and limit).
3. Lemma M3: the conditional-variance lower bound giving the log majorant.
4. §4: the Besov estimate and the Riemann–Lebesgue limit.

---

## 0. Notation and cited results

### 0.1 Notation
- $F(z)=\sum_{k\ge0}\zeta_kz^k/\sqrt{k!}$, with $\zeta_k$ i.i.d. standard complex Gaussian ($\mathbb E|\zeta|^2=1$) and $\mathbb E F(z)\overline{F(w)}=e^{z\bar w}$.
  $F^*(z)=e^{-|z|^2/2}F(z)$, so $|\mathbb E F^*(z)\overline{F^*(w)}|=e^{-|z-w|^2/2}$.
- $\bar U(x)=\log|F^*(x)|+\gamma/2$. Since $\mathbb E\log|\zeta|=-\gamma/2$ (NS l. 477), $\mathbb E\bar U(x)=0$, and $\bar U$ is stationary in law:
  $|F^*|$ is, because $F(\cdot+w)$ and $F(\cdot)e^{\cdot\bar w+|w|^2/2}$ are equidistributed (P064 l. 234–240).
- $\mathcal Z_F$ is the zero set: a.s. simple ([S] below), translation invariant, with $k$-point functions $\rho_k$ and $\rho_1=1/\pi$.
- Notation for the random variables:
  - $N_\phi=\sum_{a\in\mathcal Z_F}\phi(a)$.
  - $A_g=\int_{\mathbb C}g(x)\bar U(x)\,dA(x)$, for real bounded compactly supported $g,\phi$. ($A_g$ is also defined for compactly supported
    $g\in L^2$, since $\mathbb E\int|g||\bar U|=\|g\|_1\mathbb E|\bar U(0)|<\infty$.)
  - $n(R,h)=N_{h(\cdot/R)}$, $\bar n=n-\mathbb E n$, $\sigma(R,h)^2=\operatorname{Var}n(R,h)$.
- $\hat h(\lambda)=\int h(x)e^{-2\pi i\langle\lambda,x\rangle}dA(x)$ and $M(\lambda)=\pi^3|\lambda|^4\sum_{a\ge1}a^{-3}e^{-\pi^2|\lambda|^2/a}$.
  We fix $0<c_M\le C_M<\infty$ with $c_M\min(|\lambda|^4,1)\le M(\lambda)\le C_M\min(|\lambda|^4,1)$. This is NS "$M\simeq\min(|\lambda|^4,1)$";
  numerically $c_M\approx0.318$, §5.
- $\log^-t:=\max(0,-\log t)$. $\kappa_k(X)$ is the $k$-th cumulant and $\kappa(X_1,\dots,X_k)$ the joint cumulant. $\Pi(S)$ is the set of
  partitions of a finite set $S$, and $\Pi([m])=\Pi(\{1,\dots,m\})$.
- $[h]_\alpha=\sup_{x\ne y}|h(x)-h(y)|/|x-y|^\alpha$ for $0<\alpha\le1$, and $[h]_0:=2\|h\|_\infty$.
- $\chi\in C^\infty_c(\mathbb R^2)$ is fixed: radial, $\chi\ge0$, $\int\chi=1$. Set $\chi_R=R^2\chi(R\,\cdot)$, $h_L=h*\chi_R$, $h_H=h-h_L$ (NS l. 1042–1051).
  Then $\hat\chi$ is real, even, Schwartz, $\hat\chi(0)=1$, $\nabla\hat\chi(0)=0$, $|\hat\chi|\le1$. Hence
  $C_\chi:=\sup_\xi|1-\hat\chi(\xi)|^2/\min(|\xi|^4,1)<\infty$ and $C'_\chi:=\sup_\xi|\xi|^4|\hat\chi(\xi)|^2/\min(|\xi|^4,1)<\infty$.

### 0.2 Cited results (exact hypotheses)
- **[V] NS Thm 1.1** (P064 l. 293–302). For every non-zero real $h\in L^1\cap L^2(\mathbb R^2)$ and $R>0$:
  $\operatorname{Var}n(R,h)=R^2\int|\hat h(\lambda)|^2M(\lambda/R)\,dA(\lambda)$.
- **[V1] NS [cor_Var_A]** (l. 647–656). $\operatorname{Var}n(R,h)\lesssim R^2\|h\|_2^2$ for $h\in L^1\cap L^2$. This is immediate from [V] and $M\le C_M$.
- **[V2] NS [cor_Var_B]** (l. 662–667). $\operatorname{Var}n(R,h)\lesssim R^{-2}\|\Delta h\|_2^2$ for $h\in L^1\cap W^2_2$. Immediate from [V] and $M(\xi)\le C_M|\xi|^4$.
- **[V3] NS [remark-var]** (l. 634–640). For $g\in L^2$ with compact support, $\operatorname{Var}\int g\,U\,dA\lesssim\|g\|_2^2$, where $U=\log|F^*|$. Since $\mathbb E A_g=0$,
  this says $\|A_g\|_{L^2(\mathbb P)}\le C_V\|g\|_2$. NS only sketch it ("can be proven in a similar way"); a complete proof follows.
  - By NS Lemma [lemma_covar] (l. 509–518), $\operatorname{Cov}(\bar U(x),\bar U(y))=K(x-y)$ with $K(w)=\frac14\sum_{a\ge1}a^{-2}e^{-a|w|^2}$, and
    $\|K\|_{L^1(\mathbb R^2)}=\frac\pi4\zeta(3)$.
  - By Fubini and Young, $\operatorname{Var}A_g=\iint g(x)g(y)K(x-y)\le\|K\|_1\|g\|_2^2$. So $C_V^2=\frac\pi4\zeta(3)$ works.
- **[EK] Edelman–Kostlan.** $n_F=\frac1{2\pi}\Delta\log|F|$ in $\mathcal D'$ (P064 l. 563; HKPV §2.4). Hence, for $\phi\in C^2_c$,
  $N_\phi-\frac1\pi\int\phi=\frac1{2\pi}\int\Delta\phi\,\bar U\,dA$. This uses $\Delta(|x|^2/2)=2$ and $\int\Delta\phi=0$. In particular
  $\bar n(R,h)=A_g$ with $g=(2\pi R^2)^{-1}(\Delta h)(\cdot/R)$ for $h\in C^2_c$.
- **[KR] Kac–Rice for zeros.** For distinct $z_1,\dots,z_m$: $\rho_m(z)=p_{F(z)}(0)\,\mathbb E\big[\prod_l|F'(z_l)|^2\,\big|\,F(z_1)=\dots=F(z_m)=0\big]$.
  Here $p_{F(z)}$ is the density of the nondegenerate complex Gaussian vector $(F(z_l))_l$, and the conditional expectation is
  defined by Gaussian regression (P063 eq. (eq:KRH*)–(eq-30*), l. 339–358; HKPV Ch. 3).
- **[ρ] P063 Thm 1.3** [thm-multipl] (l. 301–309). For each $k$ there is $C_k$ with $\rho_k(z_1,\dots,z_k)\le C_k\prod_{i<j}\min(|z_i-z_j|^2,1)\le C_k$ for
  all distinct $z$.
- **[D] P063 Claim 3.3** [claim-key] (l. 893–909). There is $\Delta=\Delta(k)$ such that the following holds. Let $z_1,\dots,z_k\in\mathbb C$ and let
  $\{1,\dots,k\}=I\sqcup J$ (both non-empty) with $d=\inf_{i\in I,j\in J}|z_i-z_j|\ge\Delta$. Then for all
  $L^If=\sum_{i\in I}[\alpha_if(z_i)+\beta_if'(z_i)]$ and $L^Jf=\sum_{j\in J}[\alpha_jf(z_j)+\beta_jf'(z_j)]$:
  $|\mathbb E\,L^IF\,\overline{L^JF}|\le C(k)e^{-(d-\Delta)^2/2}(\mathbb E|L^IF|^2+\mathbb E|L^JF|^2)$.
  Applying this to $tL^I$ and $t^{-1}L^J$ and optimizing over $t>0$ gives
  $|\mathbb E\,L^IF\,\overline{L^JF}|\le r_k(d)\,\|L^IF\|_2\|L^JF\|_2$ with $r_k(d):=2C(k)e^{-(d-\Delta(k))^2/2}$. **(D')**
- **[AW] Azaïs–Wschebor**, *Level Sets and Extrema of Random Processes and Fields*, Wiley 2009, Thm 6.4 (expected number of
  weighted roots). Hypotheses:
  - $Z:U\to\mathbb R^d$ is a random field on an open $U\subset\mathbb R^d$ satisfying the hypotheses of their Thm 6.2: (i) $Z$ Gaussian;
    (ii) a.s. $C^1$ paths; (iii) $\operatorname{Var}Z(t)$ nondegenerate for each $t\in U$; (iv) $\mathbb P\{\exists t\in U:Z(t)=0,\ \det Z'(t)=0\}=0$.
  - For each $t$, $Y^t:W\to\mathbb R^n$ is a random field on a topological space $W$, measurable in $(\omega,t,w)$, with $(t,w)\mapsto Y^t(w)$ a.s.
    continuous and $(s,w)\mapsto(Z(s),Y^t(w))$ Gaussian.
  - $g:U\times C(W,\mathbb R^n)\to\mathbb R$ is bounded and continuous (topology of uniform convergence on compacts on $C(W,\mathbb R^n)$).
  
  Conclusion: for each compact $I\subset U$,
  $\mathbb E\sum_{t\in I,Z(t)=0}g(t,Y^t)=\int_I\mathbb E[\,|\det Z'(t)|\,g(t,Y^t)\mid Z(t)=0]\,p_{Z(t)}(0)\,dt$ (their (6.6), at level $u=0$), with the conditional
  expectation given by Gaussian regression. The statement and hypotheses were checked against the book text: Ch. 6, §6.1.2 "Rice formulas for
  Gaussian random fields — main results", Thm 6.2 and Thm 6.4, pp. 164–165.
- **[S] Simple zeros.** A.s. $F$ has no multiple zeros. Proof (Bulinskaya-type): fix a compact disc $K$ and $M>0$, and let
  $E_M=\{\sup_{2K}|F''|\le M\}$. Cover $K$ by $O(\delta^{-2})$ discs of radius $\delta$ with centres $t_c$. If $F(t)=F'(t)=0$ for some $t$ in such
  a disc, then on $E_M$ we have $|F'(t_c)|\le M\delta$ and $|F(t_c)|\le M\delta^2$. The density of $(F(t_c),F'(t_c))$ on $\mathbb C^2$ is bounded uniformly for
  $t_c\in K$ (nondegenerate covariance), so each such event has probability $\le CM^4\delta^6$. Summing gives $O(M^4\delta^4)\to0$ as $\delta\to0$;
  then let $M\to\infty$.
- **[H] Hypercontractivity** (Nelson; Janson, *Gaussian Hilbert Spaces*, CUP 1997, Ch. 5). If $P$ is a polynomial of degree $\le D$ in a
  finite Gaussian vector, then $\|P\|_q\le(q-1)^{D/2}\|P\|_2$ for $q\ge2$. (Decompose $P$ into chaoses $P=\sum_{k\le D}P_k$; then
  $P=T_t\sum e^{kt}P_k$ with $e^{2t}=q-1$, and $\|T_tf\|_q\le\|f\|_2$.) Consequently $\|P\|_2\le\|P\|_1^{1/3}\|P\|_4^{2/3}\le\|P\|_1^{1/3}3^{D/3}\|P\|_2^{2/3}$, i.e.
  $\|P\|_2\le3^{D}\|P\|_1$. **(H')**
- **[J] Janson**, Ann. Probab. 16 (1988) 305–312, Thm 1. Suppose $X_n$ have all moments, $\mathbb EX_n\to\mu$, $\operatorname{Var}X_n\to\sigma^2>0$, and $\kappa_j(X_n)\to0$
  for every $j\ge m$, for some fixed $m\ge3$. Then $X_n\Rightarrow N(\mu,\sigma^2)$.
- **[MM] Method of moments.** If all cumulants of $X_n$ converge to those of $N(0,1)$, then all moments converge and $X_n\Rightarrow N(0,1)$,
  because the normal law is determined by its moments. (This is also the case $m=3$ of [J].)

---

## 1. Part M — mixed correlation functions and Lemma M

### 1.1 Configurations, mixed correlation functions, majorant
A **configuration** $Y=(x;z)=(x_1,\dots,x_j;z_1,\dots,z_m)$, $j,m\ge0$, $n=j+m\ge1$, consists of $n$ pairwise distinct points of $\mathbb C$:
"potential points" $x_i$ and "zero points" $z_l$. Let $\mathcal O_{j,m}\subset\mathbb C^j\times\mathbb C^m$ be the set of such configurations; it is open and of full
measure. For a set $B$ of labels, $Y_B$ is the sub-configuration (types kept).

**Gaussian vector.** $G_Y=(V;W)$ with $V=(F(x_1),\dots,F(x_j),F'(z_1),\dots,F'(z_m))$ and $W=(F(z_1),\dots,F(z_m))$, of complex dimension
$N=j+2m$. For $Y\in\mathcal O_{j,m}$, $G_Y$ is nondegenerate.

*Proof of nondegeneracy.* If $\sum_uc_uL_uF=0$ a.s. for the functionals $L_u$ above, then expanding $F=\sum_k\zeta_kz^k/\sqrt{k!}$ with independent
$\zeta_k$ gives $\sum_uc_uL_u(z^k)=0$ for all $k$. So the functional $\sum c_uL_u$ kills all polynomials. Hermite interpolation at distinct points
(values at the $x_i$; values and first derivatives at the $z_l$) shows these functionals are linearly independent on polynomials, so $c=0$.

**Definitions.** For $v=(v_1,\dots,v_j,v'_1,\dots,v'_m)$ put
$$\Psi_Y(v)=\prod_{i=1}^j\big(\log|v_i|-\tfrac12|x_i|^2+\tfrac\gamma2\big)\prod_{l=1}^m|v'_l|^2,\qquad
\widetilde\Psi_Y(v)=\prod_{i=1}^j\big(1+\big|\log|v_i|-\tfrac12|x_i|^2+\tfrac\gamma2\big|\big)\prod_{l=1}^m|v'_l|^2,$$
$$\mu(Y)=\int\Psi_Y(v)\,p_{G_Y}(v,0)\,dA(v),\qquad \nu(Y)=\int\widetilde\Psi_Y(v)\,p_{G_Y}(v,0)\,dA(v).$$
Here $p_{G_Y}$ is the density of $G_Y$ on $\mathbb C^N$ evaluated at $W=0$. Equivalently, by Gaussian regression,
$\mu(Y)=p_W(0)\,\mathbb E[\prod_i\bar U(x_i)\prod_l|F'(z_l)|^2\mid W=0]$ and $\nu(Y)=p_W(0)\,\mathbb E[\prod_i(1+|\bar U(x_i)|)\prod_l|F'(z_l)|^2\mid W=0]$.
Special cases: for $j=0$, $\mu=\nu=\rho_m$ [KR]; for $m=0$, $\mu(x)=\mathbb E\prod\bar U(x_i)$. Conventions: $\mu(\emptyset)=1$, $\mu((x_1;))=0$, $\mu((;z_1))=1/\pi$.
Absolute convergence of the integrals follows from Lemma M3.

**Ursell functions.** For $Y\in\mathcal O_{j,m}$,
$$\mu^T(Y)=\sum_{\pi\in\Pi(Y)}(-1)^{|\pi|-1}(|\pi|-1)!\prod_{B\in\pi}\mu(Y_B),\qquad\text{equivalently}\qquad \mu(Y)=\sum_{\pi\in\Pi(Y)}\prod_{B\in\pi}\mu^T(Y_B)$$
(Möbius inversion on the partition lattice). For $j=0$ this is P063's $\rho^T$ (eq. (eq_mc1), l. 1133–1137).

**Majorant.** $\mathcal N(Y)=\prod_{i=1}^j\big(1+\sum_{l=1}^m\log^-|x_i-z_l|\big)$, with $\mathcal N=1$ if $j=0$ or $m=0$.

*Supermultiplicativity:* $\prod_{B\in\pi}\mathcal N(Y_B)\le\mathcal N(Y)$ for every $\pi\in\Pi(Y)$. Each $x_i$ lies in one block, and its factor in that block
sees only the $z_l$ of the block. Also $\mathcal N$ depends only on the differences of the points.

### 1.2 Lemma M1 (weighted Kac–Rice; moment identity) [proved]
*Let $g_1,\dots,g_j,\phi_1,\dots,\phi_m$ be real bounded Borel functions with compact support. Let $\sum^{\neq}$ run over ordered $m$-tuples
of distinct zeros of $F$. Then*
$$\mathbb E\Big[\prod_{i=1}^jA_{g_i}\cdot\sum^{\neq}_{(a_1,\dots,a_m)}\prod_{l=1}^m\phi_l(a_l)\Big]=\int_{\mathcal O_{j,m}}\prod_ig_i(x_i)\prod_l\phi_l(z_l)\,\mu(x;z)\,dA(x)\,dA(z),$$
*and the right side converges absolutely.*

*Proof.* Lemma M3 below is proved independently of M1 and M2 and is used here.

*Step 1 (fixed $x$, bounded weights).* Fix $x\in\mathbb C^j$ with distinct coordinates and $M>0$. Put
$G_{M,i}(w)=\max(-M,\min(M,\log|w|-\frac12|x_i|^2+\frac\gamma2))$, a bounded continuous function on $\mathbb C$ (equal to $-M$ at $w=0$).
Let $U_m=\{t\in\mathbb C^m:t_l\text{ distinct}\}$ (open) and $Z(t)=(F(t_1),\dots,F(t_m))\in\mathbb R^{2m}$. Apply [AW] with $d=2m$, $W=\{1,\dots,j\}$ discrete,
$Y^t(i)=F(x_i)$ (independent of $t$), and $g(t,y)=\Phi(t)\prod_iG_{M,i}(y_i)$ with $\Phi\in C_c(U_m)$ and $I=\mathrm{spt}\,\Phi$. The hypotheses hold:
- (i)–(ii): $Z$ is Gaussian with analytic paths.
- (iii): $(F(t_l))_l$ is nondegenerate for distinct $t$ (§1.1 with $j=0$, values only).
- (iv): $Z'(t)$ is block diagonal with $2\times2$ blocks representing multiplication by $F'(t_l)$, so $\det Z'(t)=\prod_l|F'(t_l)|^2$.
  $Z(t)=0$ together with $\det Z'(t)=0$ means a multiple zero, which has probability $0$ by [S].
- $Y^t$ is continuous and jointly Gaussian with $Z$; $g$ is bounded and continuous.

The zeros of $Z$ in $U_m$ are exactly the ordered $m$-tuples of distinct zeros of $F$. So
$$\mathbb E\Big[\prod_iG_{M,i}(F(x_i))\sum^{\neq}\Phi(a)\Big]=\int\Phi(t)\,p_{Z(t)}(0)\,\mathbb E\Big[\prod_l|F'(t_l)|^2\prod_iG_{M,i}(F(x_i))\,\Big|\,Z(t)=0\Big]dt.\tag{1.1}$$

*Step 2 ($M\to\infty$).*
- Left side of (1.1). Let $K\subset\mathbb C$ be a compact set containing all coordinates of $\mathrm{spt}\,\Phi$, and $N(K)=\#(\mathcal Z_F\cap K)$. The integrand is bounded
  by $\|\Phi\|_\infty N(K)^m\prod_i|\bar U(x_i)|$, since $|G_{M,i}(F(x_i))|\le|\bar U(x_i)|$. This is integrable: $\mathbb EN(K)^{2m}<\infty$, because factorial moments
  are $\int_{K^k}\rho_k\le C_k|K|^k$ by [ρ]; and $\bar U(x_i)\overset{d}{=}\log|\zeta|+\gamma/2$ has all moments; apply Hölder. Since $F(x_i)\neq0$ a.s., dominated
  convergence gives the limit $\mathbb E[\prod_i\bar U(x_i)\sum^{\neq}\Phi(a)]$.
- Right side of (1.1). For a.e. $t$ (namely $t_l\notin\{x_i\}$), the conditional law of $F(x_i)$ given $Z(t)=0$ is a nondegenerate centered complex
  Gaussian (Lemma M3, Step 2). So the conditional integrand converges a.s. and is dominated by $\prod_i|\bar U(x_i)|\prod_l|F'(t_l)|^2$, which is
  conditionally integrable (Lemma M3). Hence the $t$-integrand converges to $\Phi(t)\mu(x;t)$ and is bounded by $\|\Phi\|_\infty\nu(x;t)\le K_{j,m}\|\Phi\|_\infty\mathcal N(x;t)$
  (Lemma M3). This bound is integrable over the compact $\mathrm{spt}\,\Phi$, since $\int_{|w|<1}\log(1/|w|)\,dA=\pi/2$ (expand the product; each $x$-variable is fixed
  here, and each factor $\log^-|x_i-t_l|$ is integrable in $t_l$).

Hence $\mathbb E[\prod_i\bar U(x_i)\sum^{\neq}\Phi(a)]=\int\Phi(t)\mu(x;t)\,dt$ for all $\Phi\in C_c(U_m)$.

*Step 3 (bounded Borel test functions).* Consider two set functions on relatively compact Borel subsets $B$ of $U_m$:
- $\lambda_1(B)=\mathbb E[\prod\bar U(x_i)\,\#\{t\in B:Z(t)=0\}]$, a signed measure with $|\lambda_1|(B)\le\mathbb E[\prod|\bar U(x_i)|N(K)^m]<\infty$;
- $\lambda_2(B)=\int_B\mu(x;t)\,dt$, a signed measure with $|\lambda_2|(B)\le K_{j,m}\int_B\mathcal N<\infty$.

They agree on $C_c(U_m)$, hence on all relatively compact Borel subsets of $U_m$ (Riesz uniqueness). For each compact $K\subset\mathbb C$ both have finite
total variation on $U_m\cap K^m$: $|\lambda_1|\le\mathbb E[\prod|\bar U(x_i)|N(K)^m]$ and $|\lambda_2|\le K_{j,m}\int_{K^m}\mathcal N$. Exhausting $U_m\cap K^m$ by compacts, they agree on all
Borel subsets of $U_m\cap K^m$. The diagonal is not in $U_m$ and is Lebesgue-null; the sets $\{t_l=x_i\}$ are Lebesgue-null and a.s. contain no zero
($F(x_i)\neq0$ a.s.). Therefore, for bounded Borel compactly supported $\phi_l$:
$$\mathbb E\Big[\prod_i\bar U(x_i)\sum^{\neq}\prod_l\phi_l(a_l)\Big]=\int_{\mathbb C^m}\prod_l\phi_l(z_l)\,\mu(x;z)\,dz.\tag{1.2}$$

*Step 4 (integrate in $x$).* Multiply (1.2) by $\prod g_i(x_i)$ and integrate over $x$ (a.e. $x$ has distinct coordinates).
- Left: Fubini applies because $\mathbb E[N(K)^m\int\prod|g_i(x_i)||\bar U(x_i)|dx]<\infty$ (Hölder, stationarity of $\bar U$). This gives $\mathbb E[\prod A_{g_i}\sum^{\neq}\prod\phi_l]$.
- Right: absolute convergence by Lemma M3 and local integrability of $\mathcal N$. $\square$

### 1.3 Lemma M2 (cumulant expansion) [proved]
*In the setting of M1, let $\mathsf G=\{1,\dots,j\}$, $\Phi=\{1,\dots,m\}$, and let the family $(X_u)_{u\in\mathsf G\sqcup\Phi}$ be $X_i=A_{g_i}$, $X_l=N_{\phi_l}$. Then*
$$\kappa(X_u:u\in\mathsf G\sqcup\Phi)=\sum_{\pi\in\Pi(\Phi)}\int\prod_{i\in\mathsf G}g_i(x_i)\prod_{B\in\pi}\phi_B(z_B)\;\mu^T(x;z_\pi)\;dA(x)\,dA(z_\pi),\qquad\phi_B:=\prod_{l\in B}\phi_l,\tag{1.3}$$
*where $z_\pi=(z_B)_{B\in\pi}\in\mathbb C^{|\pi|}$ and all integrals converge absolutely. In particular*
$$\kappa(\underbrace{A_g,\dots,A_g}_{j},\underbrace{N_\phi,\dots,N_\phi}_{m})=\sum_{\pi\in\Pi([m])}\int\prod_{i=1}^jg(x_i)\prod_{B\in\pi}\phi^{|B|}(z_B)\;\mu^T(x;z_\pi).$$
*For $j=0$ this is P063 Claim 4.3 [claim-moments-cumulants].*

*Proof.* Absolute convergence holds because $|\mu^T(Y)|\le K'_n\mathcal N(Y)$ for every configuration (Lemma M5(a)), and $\mathcal N$ is locally
integrable. For $S\subset\mathsf G\sqcup\Phi$ write $K(S)$ for the right side of (1.3) built from the sub-family $S$; set $S_{\mathsf G}=S\cap\mathsf G$, $S_\Phi=S\cap\Phi$.

(a) *Moments.* Grouping equal indices, $\prod_{l\in S_\Phi}N_{\phi_l}=\sum_{\pi\in\Pi(S_\Phi)}\sum^{\neq}_{(a_B)_{B\in\pi}}\prod_{B\in\pi}\phi_B(a_B)$. By M1,
$$\mathbb E\prod_{u\in S}X_u=\sum_{\pi\in\Pi(S_\Phi)}\int\prod_{i\in S_{\mathsf G}}g_i(x_i)\prod_{B\in\pi}\phi_B(z_B)\,\mu(x_{S_{\mathsf G}};z_\pi).$$

(b) *Bijection.* We show $\sum_{\sigma\in\Pi(S)}\prod_{C\in\sigma}K(C)=\mathbb E\prod_{u\in S}X_u$.
- Expanding the product of sums, the left side is a sum over pairs $(\sigma,(\pi_C)_{C\in\sigma})$ with $\pi_C\in\Pi(C_\Phi)$.
- Map such a pair to $(\pi,\tau)$: $\pi=\bigsqcup_C\pi_C\in\Pi(S_\Phi)$, and $\tau$ is the partition of the "atom set" $S_{\mathsf G}\sqcup\pi$ (potential labels and blocks of $\pi$)
  with blocks $T_C=C_{\mathsf G}\sqcup\pi_C$. Each $T_C\neq\emptyset$ because $C\neq\emptyset$.
- The inverse: given $(\pi,\tau)$, set $C_T=(T\cap S_{\mathsf G})\cup\bigcup_{B\in T\cap\pi}B$ and $\pi_{C_T}=T\cap\pi$. So the map is a bijection.
- The variables of different $C$'s are disjoint, so by Fubini the product of integrals is $\int\prod g\prod_{B\in\pi}\phi_B\prod_{T\in\tau}\mu^T(Y_T)$, with
  $Y=(x_{S_{\mathsf G}};z_\pi)$. Here $\prod_T|\mu^T(Y_T)|\le\prod_TK'\mathcal N(Y_T)\le K''\mathcal N(Y)$ by supermultiplicativity, so everything is absolutely integrable.
- Finally $\sum_{\tau\in\Pi(Y)}\prod_T\mu^T(Y_T)=\mu(Y)$ by Möbius inversion, so (a) gives the claim.

(c) *Uniqueness.* Joint cumulants are the unique family satisfying $\mathbb E\prod_{u\in S}X_u=\sum_{\sigma\in\Pi(S)}\prod_{C\in\sigma}\kappa(X_C)$ for all $S$, by induction on
$|S|$. Hence $K(S)=\kappa(X_S)$. $\square$

### 1.4 Lemma M3 (logarithmic majorant) [proved]
*For all $j,m$ there is $K_{j,m}<\infty$ such that $|\mu(Y)|\le\nu(Y)\le K_{j,m}\,\mathcal N(Y)$ for all $Y\in\mathcal O_{j,m}$. Moreover, conditionally on $W=0$, each
$F(x_i)$ is a nondegenerate centered complex Gaussian.*

*Proof.* $|\mu|\le\nu$ is clear since $|\Psi_Y|\le\widetilde\Psi_Y$. Write $\mathbb E_c$ for expectation under the conditional law given $W=0$, which is a centered Gaussian
law for $V$ by regression. Apply Hölder with exponent $2$ on $\prod_l|F'(z_l)|^2$ and exponent $2j$ on each of the $j$ log-factors ($\frac12+j\cdot\frac1{2j}=1$):
$$\nu(Y)\le p_W(0)\big(\mathbb E_c\textstyle\prod_l|F'(z_l)|^4\big)^{1/2}\prod_{i=1}^j\big\|1+|\bar U(x_i)|\big\|_{L^{2j}(\mathbb P_c)}.$$
For $j=0$ read the right side as $p_W(0)\mathbb E_c\prod|F'|^2=\rho_m$.

*Step 1 (derivative factor).* $P=\prod_l|F'(z_l)|^2$ is a nonnegative polynomial of degree $2m$ in the real coordinates of the conditional Gaussian
vector. By (H'), $(\mathbb E_cP^2)^{1/2}\le3^{2m}\mathbb E_cP$. Hence $p_W(0)(\mathbb E_cP^2)^{1/2}\le9^m\rho_m(z)\le9^mC_m$ by [KR] and [ρ].

*Step 2 (conditional variance lower bound).* Set $\tilde s_i^2=\operatorname{Var}(F^*(x_i)\mid W=0)$. Then $\tilde s_i^2\le\operatorname{Var}F^*(x_i)=1$, and
$\tilde s_i^2\ge(4^mm!)^{-1}\prod_{l=1}^m\min(1,|x_i-z_l|^2)>0$.

*Proof of the lower bound.*
- *Reduction to $x_i=0$.* $G(w)=F(w+x_i)e^{-w\bar x_i-|x_i|^2/2}$ has the same law as $F$ (same covariance $e^{w\bar w'}$). Also $|G(0)|=|F^*(x_i)|$, and
  $\{F(z_l)=0\}=\{G(z_l-x_i)=0\}$. So $\tilde s_i^2=\operatorname{Var}(F(0)\mid F(w_l)=0\ \forall l)$ with $w_l=z_l-x_i$.
- *RKHS formula.* In the Fock space $\mathcal F$ (reproducing kernel $e^{z\bar w}$, orthonormal basis $z^k/\sqrt{k!}$), the conditional variance is the squared
  norm of the projection of $K_0$ onto $\{K_{w_l}\}^\perp$. That is, $\tilde s_i^2=\sup\{|f(0)|^2:\|f\|_{\mathcal F}\le1,\ f(w_l)=0\ \forall l\}$.
- *Test function.* Take $p(w)=\prod_{|w_l|\le1}(w-w_l)\prod_{|w_l|>1}(1-w/w_l)$. Then $|p(0)|=\prod_l\min(1,|w_l|)$. Each factor is $a+bw$ with $|a|,|b|\le1$,
  so $p=\sum_kc_kw^k$ with $\sum|c_k|\le2^m$ and $\|p\|_{\mathcal F}\le\sum_k|c_k|\sqrt{k!}\le2^m\sqrt{m!}$.

*Step 3 (log factor).* Conditionally, $F^*(x_i)\overset d=\tilde s_i\zeta$ with $\zeta\sim N_{\mathbb C}(0,1)$, so $\bar U(x_i)=\log|\zeta|+\log\tilde s_i+\gamma/2$. By Step 2,
$\log(1/\tilde s_i)\le\frac12\log(4^mm!)+\sum_l\log^-|x_i-z_l|$. Therefore
$$\big\|1+|\bar U(x_i)|\big\|_{L^{2j}(\mathbb P_c)}\le a_{j,m}\Big(1+\sum_l\log^-|x_i-z_l|\Big),\qquad a_{j,m}=1+\tfrac\gamma2+\|\log|\zeta|\|_{2j}+\tfrac12\log(4^mm!).$$
Combining, $\nu(Y)\le9^mC_m\,a_{j,m}^j\,\mathcal N(Y)=:K_{j,m}\mathcal N(Y)$. $\square$

### 1.5 Lemma M4 (decoupling of mixed configurations) [proved]
Let $\Delta^*_n=\max_{k\le n}\Delta(k)$ and $C^*_n=\max(1,\max_{k\le n}C(k))$, with $\Delta(k),C(k)$ from [D]. Define
$r^*_n(d)=2C^*_n\exp(-((d-\Delta^*_n)_+)^2/2)$.

*Let $Y\in\mathcal O_{j,m}$ with $n=j+m\ge2$ points, and let $Y=Y_I\sqcup Y_J$ be a split into non-empty sub-configurations with $d=\operatorname{dist}(Y_I,Y_J)$.
If $r:=r^*_n(d)\le1/4$, then*
$$|\mu(Y)-\mu(Y_I)\mu(Y_J)|\le D_{2n}\,r\,\nu(Y_I)\,\nu(Y_J),\qquad D_N:=2^N\big(N(4/3)^{N+1}+2\big).$$

*Proof.*

*Step 1 (covariance sandwich; cf. P063 eq. (eq-7)).* Since $r\le1/4<2C^*_n$, we have $d>\Delta^*_n\ge\Delta(n)$.
- Order $G_Y=(G_{Y_I},G_{Y_J})$ and let $\Gamma=\operatorname{Cov}G_Y$, $\Gamma_0=\operatorname{diag}(\Gamma_{II},\Gamma_{JJ})$.
- For $c=(a,b)$, the quantity $a^*\Gamma_{IJ}b$ is a covariance $\mathbb E\,L^IF\,\overline{L^JF}$. Here $L^I$ is a linear combination of the values $F(x_i)$ ($x_i\in Y_I$) and of
  $F(z_l),F'(z_l)$ ($z_l\in Y_I$), i.e. a functional of the form in [D] with $\beta=0$ at potential points; similarly for $L^J$. The total number of points is $n$.
- By (D'), $|a^*\Gamma_{IJ}b|\le r_n(d)\sqrt{a^*\Gamma_{II}a}\sqrt{b^*\Gamma_{JJ}b}\le\frac r2(a^*\Gamma_{II}a+b^*\Gamma_{JJ}b)$, since $r_n(d)\le r^*_n(d)$ for $d\ge\Delta^*_n$.

Hence $(1-r)\Gamma_0\le\Gamma\le(1+r)\Gamma_0$.

*Step 2 (density comparison).* Let $A=\Gamma_0^{-1/2}\Gamma\Gamma_0^{-1/2}$, whose eigenvalues lie in $[1-r,1+r]$, and $w=\Gamma_0^{-1/2}u$. Then:
- $\det A^{-1}\in[(1+r)^{-N},(1-r)^{-N}]$, so $|\det A^{-1}-1|\le Nr(1-r)^{-N-1}\le Nr(4/3)^{N+1}$.
- $w^*A^{-1}w\ge\frac45|w|^2\ge\frac12|w|^2$.
- $|w^*A^{-1}w-|w|^2|\le\frac r{1-r}|w|^2\le\frac43r|w|^2$, hence $|e^{-w^*A^{-1}w}-e^{-|w|^2}|\le\frac43r|w|^2e^{-\frac45|w|^2}\le\frac{40}{9e}re^{-|w|^2/2}$.

Since $p_\Gamma(u)=\pi^{-N}\det\Gamma_0^{-1}\det A^{-1}e^{-w^*A^{-1}w}$ and $p_{2\Gamma_0}(u)=(2\pi)^{-N}\det\Gamma_0^{-1}e^{-|w|^2/2}$, we get
$$|p_\Gamma(u)-p_{\Gamma_0}(u)|\le D_Nr\,p_{2\Gamma_0}(u)\qquad(u\in\mathbb C^N,\ N=j+2m\le2n).$$
$D_N$ is increasing in $N$.

*Step 3.* $\Psi_Y(v)=\Psi_{Y_I}(v_I)\Psi_{Y_J}(v_J)$ and $p_{\Gamma_0}=p_{\Gamma_{II}}\otimes p_{\Gamma_{JJ}}$. Hence
$\mu(Y)-\mu(Y_I)\mu(Y_J)=\int\Psi_Y(v)\,(p_\Gamma-p_{\Gamma_0})(v,0)\,dv$, which by Step 2 is bounded by
$D_Nr\prod_{\star\in\{I,J\}}\int|\Psi_{Y_\star}(v)|p_{2\Gamma_{\star\star}}(v,0)\,dv$.

*Step 4 (doubling).* Substitute $v=\sqrt2v'$: $p_{2\Gamma}(\sqrt2v',0)=2^{-N_\star}p_\Gamma(v',0)$, and the Jacobian is $2^{j_\star+m_\star}$. Also
$|\Psi(\sqrt2v')|\le2^{m_\star}\widetilde\Psi(v')$ since $\frac12\log2<1$. So $\int|\Psi_{Y_\star}|p_{2\Gamma_{\star\star}}(\cdot,0)\le\nu(Y_\star)$. $\square$

### 1.6 Lemma M5 (Ursell decay) [proved]
*For each $n$ there are $K'_n<\infty$ and $c_n=\frac1{4(n-1)^2}$ ($c_1=1$) such that for all configurations $Y$ with $n$ points:*
*(a) $|\mu^T(Y)|\le K'_n\mathcal N(Y)$;*
*(b) $|\mu^T(Y)|\le K'_ne^{-c_n\operatorname{diam}(Y)^2}\mathcal N(Y)$.*

*Proof.*
(a) From the definition, M3, and supermultiplicativity: $|\mu^T(Y)|\le\sum_\pi(|\pi|-1)!\prod_BK\mathcal N(Y_B)\le(\sum_\pi(|\pi|-1)!K^{|\pi|})\mathcal N(Y)$, with $K=\max_{j+m\le n}K_{j,m}$.

(b) Let $n\ge2$ and $D=\operatorname{diam}Y$.
- *Split.* The graph joining points at distance $<D/(n-1)$ is disconnected; otherwise every two points would be joined by a path of at most
  $n-1$ edges. Take $Y_I$ to be a component and $Y_J$ the rest. Then $d=\operatorname{dist}(Y_I,Y_J)\ge D/(n-1)$.
- *Decoupled functional.* For blocks $B$ put $\tilde\mu(Y_B)=\mu(Y_{B\cap I})\mu(Y_{B\cap J})$ (with $\mu(\emptyset)=1$). Then
  $\tilde\mu(Y_B)=\sum_{\rho\in\Pi(B)}\prod_{C\in\rho}w(Y_C)$, where $w(Y_C)=\mu^T(Y_C)$ if $C\subset I$ or $C\subset J$, and $w=0$ otherwise. By uniqueness of Möbius inversion,
  $\tilde\mu^T=w$, so $\tilde\mu^T(Y)=0$.
- *Telescoping.* Hence $\mu^T(Y)=\sum_\pi(-1)^{|\pi|-1}(|\pi|-1)!\big[\prod_{B\in\pi}\mu(Y_B)-\prod_{B\in\pi}\tilde\mu(Y_B)\big]$. Telescope each bracket. Every term contains one factor
  $\mu(Y_{B_0})-\tilde\mu(Y_{B_0})$, which vanishes unless $B_0$ meets both $I$ and $J$. In that case $\operatorname{dist}(Y_{B_0\cap I},Y_{B_0\cap J})\ge d$, and M4 bounds it by
  $D_{2n}r^*_n(d)K^2\mathcal N(Y_{B_0\cap I})\mathcal N(Y_{B_0\cap J})$ when $r^*_n(d)\le1/4$. (M4 for $|B_0|$ points with constants $\Delta^*_n,C^*_n$ holds since
  $r^*_{|B_0|}\le r^*_n$.) The other factors are bounded by $K\mathcal N(Y_B)$ or $K^2\mathcal N(Y_{B\cap I})\mathcal N(Y_{B\cap J})$.
- *Assembling.* All the $\mathcal N$'s are over the blocks of a partition of $Y$, so their product is $\le\mathcal N(Y)$. Thus
  $|\mu^T(Y)|\le K''_nr^*_n(d)\mathcal N(Y)$ if $r^*_n(d)\le1/4$. If $r^*_n(d)>1/4$, (a) gives $|\mu^T|\le4K'_nr^*_n(d)\mathcal N(Y)$.
- *Conclusion.* Finally $r^*_n(d)\le2C^*_n\exp(-\frac12(\frac D{n-1}-\Delta^*_n)_+^2)\le2C^*_ne^{(\Delta^*_n)^2/2}e^{-D^2/(4(n-1)^2)}$, using $(a-b)_+^2\ge a^2/2-b^2$. $\square$

### 1.7 Lemma M6 (integrated bound; Hölder trick, cf. P063 Claim 4.4) [proved]
*Let $Y=(x_1,\dots,x_j;z_1,\dots,z_p)$ with $n=j+p\ge1$. Let $u_i,w_l\in L^1\cap L^\infty$, and let the exponents $q_i,q'_l\in[1,\infty]$ satisfy
$\sum1/q_i+\sum1/q'_l=1$. Then*
$$\int\prod_i|u_i(x_i)|\prod_l|w_l(z_l)|\,|\mu^T(x;z)|\,dA(x)\,dA(z)\le B_n\prod_i\|u_i\|_{q_i}\prod_l\|w_l\|_{q'_l},$$
*with $B_n$ depending only on $n$.*

*Proof.*
- *Translation-invariant majorant.* By M5(b), $|\mu^T|\le K'_n\Theta$ with $\Theta(Y)=e^{-c_n\operatorname{diam}(Y)^2}\mathcal N(Y)$. $\Theta$ depends only on differences: $\Theta(Y)=\psi(y_2-y_1,\dots,y_n-y_1)$,
  where $(y_1,\dots,y_n)$ lists the points of $Y$.
- *Hölder.* $\int\prod_k|f_k(y_k)|\psi(y_2-y_1,\dots)\,dy=\int\psi(t)\int\prod_k|f_k(y+t_k)|\,dy\,dt\le\|\psi\|_{L^1(\mathbb C^{n-1})}\prod_k\|f_k\|_{q_k}$ (with $t_1=0$).
- *$\psi\in L^1$.* Use $\operatorname{diam}^2\ge\frac1{n-1}\sum_{k\ge2}|y_k-y_1|^2$ and expand $\mathcal N$ into terms $\prod_{i\in S}\log^-|x_i-z_{l(i)}|$. Integrate first over the $x_i$
  ($i\in S$, $x_i\neq y_1$), each giving $\le\int\log^-|w|\,dA(w)=\pi/2$ after dropping its Gaussian factor. The remaining integrand is a product of
  Gaussian factors, times possibly one factor $\log^-|z_{l(i_0)}-y_1|$; this is integrable.
- *$n=1$.* $\mu^T((x;))=0$ and $\mu^T((;z))=1/\pi$. $\square$

### 1.8 Proof of Lemma M [proved, modulo M1–M6]
Let $k\ge2$. By multilinearity, $\kappa_k(A_g+N_\phi)=\sum_{j=0}^k\binom kj\kappa(A_g[j],N_\phi[k-j])$ (all moments are finite).
- By M2, with $m=k-j$, each term is a sum over $\pi\in\Pi([m])$ of $\int\prod_{i\le j}g(x_i)\prod_{B\in\pi}\phi^{|B|}(z_B)\mu^T(x;z_\pi)$, a configuration with $j+|\pi|\ge1$ points.
- Apply M6 with $q_i=k$ for the $g$'s and $q'_B=k/|B|\in[1,\infty)$ for the $\phi^{|B|}$'s. The exponents sum to $j/k+m/k=1$, and
  $\|\phi^{|B|}\|_{k/|B|}=\|\phi\|_k^{|B|}$. So each term is $\le B_{j+|\pi|}\|g\|_k^j\|\phi\|_k^m\le B_{j+|\pi|}(\|g\|_k^k+\|\phi\|_k^k)$, by Young's inequality.
- Summing, $|\kappa_k(A_g+N_\phi)|\le C_k(\|g\|_k^k+\|\phi\|_k^k)$ with $C_k=\sum_j\binom kj\sum_{\pi\in\Pi([k-j])}B_{j+|\pi|}$. $\square$

**Special cases used below.**
- $g=0$: $|\kappa_k(N_\phi)|\le C_k\|\phi\|_k^k$ for bounded compactly supported $\phi$ and $k\ge2$ (a variant of P063 Claim 4.4).
- $\phi=0$: $|\kappa_k(A_g)|\le C_k\|g\|_k^k$.

---

## 2. Part C — Hölder test functions ($0\le\alpha\le1$): Q1 and Q2

### 2.1 Splitting lemma (NS §4, constants tracked) [proved]
*Let $0\le\alpha\le1$, $h$ real, bounded, measurable, compactly supported, $[h]_\alpha<\infty$, and $R\ge1$. Then $h_L\in C^\infty_c$, $h_H$ is bounded with compact
support, and:*
1. $\|h_H\|_\infty\le c_1[h]_\alpha R^{-\alpha}$, with $c_1=1+\int|y|\chi(y)\,dy$.
2. $\|\Delta h_L\|_\infty\le c_2[h]_\alpha R^{2-\alpha}$, with $c_2=\int(1+|y|)|\Delta\chi(y)|\,dy$.
3. $\|h_H\|_2^2\le(C_\chi/c_M)R^{-2}\sigma(R,h)^2$.
4. $\|\Delta h_L\|_2^2\le(16\pi^4C'_\chi/c_M)R^2\sigma(R,h)^2$.

*Proof.*
1. For $\alpha>0$: $h_H(x)=\int(h(x)-h(x-y))\chi_R(y)\,dy$, so $|h_H(x)|\le[h]_\alpha\int|y|^\alpha\chi_R=[h]_\alpha R^{-\alpha}\int|y|^\alpha\chi$, and $|y|^\alpha\le1+|y|$.
   For $\alpha=0$: $|h_H|\le2\|h\|_\infty=[h]_0$.
2. $\int\Delta\chi_R=0$ and $\Delta\chi_R(y)=R^4(\Delta\chi)(Ry)$. So $|\Delta h_L(x)|=|\int(h(x-y)-h(x))\Delta\chi_R(y)\,dy|\le[h]_\alpha R^{2-\alpha}\int|y|^\alpha|\Delta\chi(y)|\,dy$.
   For $\alpha=0$ use $|\Delta h_L|\le\|h\|_\infty R^2\|\Delta\chi\|_1\le[h]_0R^2c_2$.
3. $\widehat{\chi_R}(\lambda)=\hat\chi(\lambda/R)$. Plancherel gives $\|h_H\|_2^2=\int|\hat h|^2|1-\hat\chi(\lambda/R)|^2\le C_\chi\int|\hat h|^2\min(|\lambda/R|^4,1)$, and
   $\min(|\lambda/R|^4,1)\le c_M^{-1}M(\lambda/R)$. Conclude with [V].
4. $\widehat{\Delta h_L}=-4\pi^2|\lambda|^2\hat h\,\hat\chi(\lambda/R)$, so $\|\Delta h_L\|_2^2=16\pi^4R^4\int|\hat h|^2|\lambda/R|^4|\hat\chi(\lambda/R)|^2\le16\pi^4R^4C'_\chi c_M^{-1}\int|\hat h|^2M(\lambda/R)$.
   Conclude with [V]. $\square$

### 2.2 Theorem C [proved, given Lemma M]
*Let $0\le\alpha\le1$ and let $h$ be real, bounded, measurable, compactly supported, with $[h]_\alpha<\infty$. For $R\ge1$ and $k\ge3$:*
$$|\kappa_k(n(R,h))|\le C_k\,[h]_\alpha^{k-2}R^{-\alpha(k-2)}\,\sigma(R,h)^2,$$
*where $C_k$ depends only on $k$ (and the fixed $\chi$). Consequently $|\kappa_k(\bar n(R,h)/\sigma(R,h))|\le C_k\big([h]_\alpha/(R^\alpha\sigma(R,h))\big)^{k-2}$. If $R^\alpha\sigma(R,h)\to\infty$,
then $\bar n(R,h)/\sigma(R,h)\Rightarrow N(0,1)$ by [MM]. The same holds along any sequence $R_\nu\to\infty$ with $R_\nu^\alpha\sigma(R_\nu,h)\to\infty$.*

*Proof.*
- *Decomposition.* $n(R,h)=n(R,h_L)+n(R,h_H)$. By [EK] applied to $h_L(\cdot/R)\in C^\infty_c$, $n(R,h_L)-\mathbb En(R,h_L)=A_{g_R}$ with $g_R=(2\pi R^2)^{-1}(\Delta h_L)(\cdot/R)$.
  Also $n(R,h_H)=N_{\phi_R}$ with $\phi_R=h_H(\cdot/R)$. Both $g_R$ and $\phi_R$ are bounded and compactly supported.
- *Lemma M.* For $k\ge2$, $\kappa_k(n(R,h))=\kappa_k(A_{g_R}+N_{\phi_R})$, so $|\kappa_k(n(R,h))|\le C_k(\|g_R\|_k^k+\|\phi_R\|_k^k)$.
- *Low part.* Using $\|f\|_k^k\le\|f\|_\infty^{k-2}\|f\|_2^2$ and §2.1,
  $$\|g_R\|_k^k=(2\pi)^{-k}R^{2-2k}\|\Delta h_L\|_k^k\le(2\pi)^{-k}R^{2-2k}(c_2[h]_\alpha R^{2-\alpha})^{k-2}\tfrac{16\pi^4C'_\chi}{c_M}R^2\sigma^2=c_3^{(k)}[h]_\alpha^{k-2}R^{-\alpha(k-2)}\sigma^2.$$
  The exponent is $2-2k+(2-\alpha)(k-2)+2=-\alpha(k-2)$.
- *High part.* $\|\phi_R\|_k^k=R^2\|h_H\|_k^k\le R^2(c_1[h]_\alpha R^{-\alpha})^{k-2}\frac{C_\chi}{c_M}R^{-2}\sigma^2=c_4^{(k)}[h]_\alpha^{k-2}R^{-\alpha(k-2)}\sigma^2$. $\square$

*Remark (why there is no loss).* Lemma M bounds cumulants by $L^k$ norms. Interpolating between $L^\infty$ and $L^2$, the $L^2$ factors are exactly
$\sigma^2$ by NS's two-sided Fourier estimates. Hyperuniformity is therefore used only through [V], and enters the bound for every $k$ simultaneously.
No block decomposition or almost-independence at scale $\sqrt{\log R}$ is used. NS needed these, and they cost a power $R^{\epsilon}$.

### 2.3 Corollaries
**Corollary C2 (Q2) [proved, given Theorem C].**
- For $0<\alpha\le1$, every real $h\in C^\alpha_0$ with $R^\alpha\sigma(R,h)\to\infty$ is normal. This answers Q2 affirmatively. (For $\alpha>1$ the answer was known: NS Cor 1.3.)
- For $\alpha=0$: every real bounded compactly supported measurable $h$ with $\sigma(R,h)\to\infty$ is normal. For GEF zeros this improves P063 Thm 1.5 [thm_norm],
  which assumes $\sigma\ge R^\delta$.
- *Sharpness* (NS Prop. [thm-abnormal], P064 l. 1763–1775). $h=|x|^\alpha\psi$, $0<\alpha<1$, has $R^\alpha\sigma\to c>0$ and is not normal. So "$\to\infty$" cannot be relaxed to
  "$\ge c$".

**Lemma C4 ($R\sigma\to\infty$ off $W^2_2$) [proved].** *If $h\in L^1\cap L^2$ is real and $h\notin W^2_2$, then $R\sigma(R,h)\to\infty$.*
*Proof.* $R^2\sigma^2=R^4\int|\hat h|^2M(\lambda/R)\ge c_M\int|\hat h(\lambda)|^2\min(|\lambda|^4,R^4)\,d\lambda$. This increases to $c_M\int|\lambda|^4|\hat h|^2=\infty$ by monotone
convergence. $\square$

**Proposition C3 ($W^2_2$) [proved, given [V], [V1], [V3] and Lemma M].** *Every real compactly supported $h\in W^2_2$, $h\not\equiv0$, is normal.*
*Proof.*

(i) *Variance.* $R^4M(\lambda/R)=\pi^3|\lambda|^4\sum_aa^{-3}e^{-\pi^2|\lambda|^2/(aR^2)}$ increases to $\pi^3\zeta(3)|\lambda|^4$. By monotone convergence,
$R^2\sigma^2\to\pi^3\zeta(3)\int|\lambda|^4|\hat h|^2=\frac{\zeta(3)}{16\pi}\|\Delta h\|_2^2=:s_h^2$. Here $s_h>0$, since a compactly supported $h$ with $\Delta h=0$ vanishes.

(ii) *Representation.* Let $h_\varepsilon=h*\chi_\varepsilon$ (mollifier at scale $\varepsilon$). By [EK], $\bar n(R,h_\varepsilon)=A_{g^\varepsilon_R}$ with $g^\varepsilon_R=(2\pi R^2)^{-1}(\Delta h_\varepsilon)(\cdot/R)$. As $\varepsilon\to0$:
- $\bar n(R,h_\varepsilon)\to\bar n(R,h)$ in $L^2(\mathbb P)$ by [V1];
- $A_{g^\varepsilon_R}\to A_{g_R}$ in $L^2(\mathbb P)$ by [V3], with $g_R=(2\pi R^2)^{-1}(\Delta h)(\cdot/R)\in L^2$ compactly supported, because $\Delta h_\varepsilon=(\Delta h)*\chi_\varepsilon\to\Delta h$ in $L^2$.

Hence $\bar n(R,h)=A_{g_R}$ a.s.

(iii) *Truncation.* Write $\Delta h=a_T+b_T$ with $a_T=\Delta h\,\mathbb 1_{|\Delta h|\le T}$, and split $A_{g_R}=A_{g_R^T}+A_{e_R^T}$ accordingly.
- By [V3], $\|A_{e^T_R}\|_2\le C_V(2\pi)^{-1}R^{-1}\|b_T\|_2$.
- By Lemma M with $\phi=0$, for $k\ge3$:
  $|\kappa_k(A_{g^T_R})|\le C_k(2\pi)^{-k}R^{2-2k}\|a_T\|_k^k\le C_k(2\pi)^{-k}R^{2-2k}T^{k-2}\|\Delta h\|_2^2$.

(iv) *Conclusion.* Take $T=T(R)=\log R$.
- $\|A_{e^T_R}\|_2/\sigma\to0$, because $R^{-1}/\sigma\to1/s_h$ and $\|b_{T(R)}\|_2\to0$.
- $|\kappa_k(A_{g_R^T}/\sigma)|\lesssim(\log R)^{k-2}R^{2-k}\to0$ for $k\ge3$.
- $\operatorname{Var}(A_{g^T_R}/\sigma)\to1$.

By [MM] and Slutsky, $\bar n(R,h)/\sigma\Rightarrow N(0,1)$. $\square$

This $W^2_2$ case is also covered by the Sodin–Tsirelson CLT together with NS's footnote (P064 l. 318–323). The proof above is self-contained
given Lemma M.

**Corollary C1 (Q1) [proved, given Theorem C and Prop C3].** *Every real compactly supported Lipschitz $h\not\equiv0$ is normal; in particular
every $h\in C^1_0\setminus\{0\}$ is.* This answers Q1 affirmatively.

*Proof.* If $h\notin W^2_2$, then $R\sigma\to\infty$ (Lemma C4), and Theorem C with $\alpha=1$ applies. If $h\in W^2_2$, Prop C3 applies. $\square$

Example: $|x|\psi$ has $\sigma^2\asymp R^{-2}\log R$ (openness block), so $R\sigma\asymp\sqrt{\log R}\to\infty$, and Theorem C applies even though NS's $\epsilon$-condition fails.

---

## 3. Part L — Q3 in readings (L) and (wL)

Throughout, $2<p<\infty$ and $\alpha=-2/p\in(-1,0)$. For $T>0$ write $h^{\le}=h\mathbb 1_{|h|\le T}$ and $h^{>}=h\mathbb 1_{|h|>T}$.

### 3.1 Theorem L [proved, given Lemma M and [J]]
*Let $h\in L^p(\mathbb R^2)$ be real and compactly supported, with $\liminf_{R\to\infty}R^{-2/p}\sigma(R,h)>0$. Then $h$ is normal.* This is NS's conjecture in
reading (L), with $\epsilon=0$.

*Proof.* Fix $c>0$ and $R_0$ with $\sigma(R,h)\ge cR^{2/p}$ for $R\ge R_0$. Take $T=R^{2/p}$ and let $\varepsilon(t)=\int_{|h|>t}|h|^p\to0$ as $t\to\infty$.

(i) *Tail.* $\|h^>\|_2^2\le T^{2-p}\varepsilon(T)$. By [V1], $\operatorname{Var}n(R,h^>)\le C_MR^2T^{2-p}\varepsilon(T)=C_MR^{4/p}\varepsilon(R^{2/p})=o(\sigma^2)$.

(ii) *Main part.* $X_R=n(R,h^{\le})=N_{\phi_R}$ with $\phi_R=h^{\le}(\cdot/R)$ bounded and compactly supported. By Lemma M ($g=0$), $|\kappa_k(X_R)|\le C_kR^2\|h^{\le}\|_k^k$.
For $k>p$ and $\delta\in(0,1)$, $\|h^{\le}\|_k^k\le(\delta T)^{k-p}\|h\|_p^p+T^{k-p}\varepsilon(\delta T)$. Since $R^2T^{k-p}=R^{2k/p}$,
$$|\kappa_k(X_R)|/\sigma^k\le C_kc^{-k}\big(\delta^{k-p}\|h\|_p^p+\varepsilon(\delta R^{2/p})\big).$$
Let $R\to\infty$ and then $\delta\to0$: $\kappa_k(X_R/\sigma)\to0$ for every $k>p$.

(iii) *Variance.* By (i) and Minkowski, $\operatorname{Var}(X_R)/\sigma^2\to1$.

(iv) *Conclusion.* Apply [J] to $\tilde X_R=(X_R-\mathbb EX_R)/\sigma$ with $m=\lfloor p\rfloor+1\ge3$; only cumulants of order $j\ge m>p$ are needed. So $\tilde X_R\Rightarrow N(0,1)$.
Then $\bar n(R,h)/\sigma=\tilde X_R+\bar n(R,h^>)/\sigma$, where the last term tends to $0$ in $L^2$ by (i). Slutsky. $\square$

### 3.2 Theorem wL [proved, given Lemma M and [J]]
*Let $h$ be real and compactly supported with $w:=\sup_{t>0}t^p|\{|h|>t\}|<\infty$ (that is, $h\in L^{p,\infty}$), and $R^{-2/p}\sigma(R,h)\to\infty$. Then $h$ is normal.* This
is the exact analogue of Q2. In particular NS's conjecture holds in reading (wL): $\sigma>R^{2/p+\epsilon}$ implies normality.

*Proof.* $h\in L^q$ for all $q<p$, so $h\in L^1\cap L^2$. Take $T=R^{2/p}$.
- *Tail.* $\|h^>\|_2^2=T^2|\{|h|>T\}|+2\int_T^\infty t|\{|h|>t\}|\,dt\le\frac p{p-2}wT^{2-p}$. So $\operatorname{Var}n(R,h^>)\le C_M\frac p{p-2}wR^{4/p}=o(\sigma^2)$.
- *Main part.* For $k>p$, $\|h^{\le}\|_k^k\le k\int_0^Tt^{k-1}|\{|h|>t\}|\,dt\le\frac k{k-p}wT^{k-p}$. So $|\kappa_k(X_R)|/\sigma^k\le C_k\frac k{k-p}w\,(R^{2/p}/\sigma)^k\to0$.
- *Conclusion.* As in 3.1 (iii)–(iv). $\square$

### 3.3 Proposition S (sharpness of Theorem wL) [proved]
*Let $0<s<1$ and $p=2/s$. Let $\psi\in C^\infty_c(\mathbb R^2)$ be radial with $0\le\psi\le1$, $\psi=1$ on $D(0,\frac12)$ and $\mathrm{spt}\,\psi\subset D(0,\varrho)$. Set $h_s=|x|^{-s}\psi$. Then
$h_s\in L^{p,\infty}\setminus L^p$, and:*
- *(a) $R^{-s}\bar n(R,h_s)\to X_\infty$ in $L^2(\mathbb P)$, where $X_\infty\notin L^{2/s}(\mathbb P)$. In particular $X_\infty\neq0$ and $X_\infty$ is not Gaussian;*
- *(b) $R^{-s}\sigma(R,h_s)\to c_s=\|X_\infty\|_2\in(0,\infty)$;*
- *(c) $\bar n(R,h_s)/\sigma(R,h_s)\to X_\infty/c_s$ in $L^2$, so $h_s$ is not normal.*

*So in Theorem wL the hypothesis "$R^{-2/p}\sigma\to\infty$" cannot be weakened to "$\liminf R^{-2/p}\sigma>0$". By Theorem L, for $h\in L^p$ it can. This is the
negative-$\alpha$ analogue of NS [thm-abnormal].*

*Proof.*
- *Scaling.* $n(R,h_s)=R^s\,n(1,G_R)$ with $G_R(x)=|x|^{-s}\psi(x/R)$. Write $G_R=G_1+m_R$, $m_R=|x|^{-s}(\psi(x/R)-\psi(x))$, for $R\ge1$. Then $m_R\in C^\infty_c$, and
  $m_R=0$ on $D(0,\frac12)$.
- *Derivative bound.* On $\mathrm{spt}\,\nabla[\psi(\cdot/R)]$ we have $R/2\le|x|\le\varrho R$. Expanding
  $\Delta(|x|^{-s}u)=s^2|x|^{-s-2}u-2s|x|^{-s-2}x\cdot\nabla u+|x|^{-s}\Delta u$ gives $|\Delta m_R(x)|\le C_\psi|x|^{-s-2}$ for $|x|\ge\frac12$, uniformly in $R\ge1$.
  Moreover $m_R-m_{R'}=0$ on $D(0,\frac12\min(R,R'))$.
- *Cauchy.* By [V2] at scale $1$, $\operatorname{Var}n(1,m_R-m_{R'})\lesssim\int_{|x|\ge\min(R,R')/2}|x|^{-2s-4}\to0$. So $\bar n(1,m_R)\to Y_\infty$ in $L^2$.
- *Limit.* $G_1\in L^1\cap L^2$ because $s<1$, so $\bar n(1,G_1)\in L^2$ by [V1]. Hence $R^{-s}\bar n(R,h_s)\to X_\infty:=\bar n(1,G_1)+Y_\infty$ in $L^2$.
- *$Y_\infty$ has all moments.* By [EK], $\bar n(1,m_R)=\frac1{2\pi}\int\Delta m_R\,\bar U$. By Minkowski's integral inequality and stationarity,
  $\|\bar n(1,m_R)\|_q\le\frac1{2\pi}\|\Delta m_R\|_1\|\bar U(0)\|_q$, and $\|\Delta m_R\|_1\le C_\psi\int_{|x|\ge1/2}|x|^{-s-2}<\infty$ uniformly in $R$. Fatou along an a.s.
  subsequence gives $Y_\infty\in L^q$ for all $q<\infty$.
- *$\bar n(1,G_1)$ is heavy-tailed.* $G_1\ge0$, so $(\sum_aG_1(a))^q\ge\sum_aG_1(a)^q$, and $\mathbb E\sum_aG_1(a)^q=\pi^{-1}\int|x|^{-sq}\psi^q=\infty$ for $q\ge2/s$. Hence $X_\infty\notin L^{2/s}$.
  Gaussian variables have all moments, so $X_\infty$ is not Gaussian and $X_\infty\ne0$.
- (b) and (c) follow from (a). Finally, $|\{h_s>t\}|\le\pi t^{-2/s}$ and $\int|x|^{-2}\psi^p=\infty$ give $h_s\in L^{p,\infty}\setminus L^p$. $\square$

---

## 4. Part Z — Q3 in reading (Z) is false

### 4.1 Besov space and two Fourier facts
**Littlewood–Paley pieces.**
- Fix a radial, radially nonincreasing $\hat\varphi_0\in C^\infty_c(D(0,2))$ with $0\le\hat\varphi_0\le1$ and $\hat\varphi_0=1$ on $D(0,1)$.
- Put $\hat\varphi_1=\hat\varphi_0(\cdot/2)-\hat\varphi_0$ (supported in $1\le|\xi|\le4$, values in $[0,1]$) and $\hat\varphi_j=\hat\varphi_1(2^{1-j}\cdot)$ for $j\ge1$ (supported in $2^{j-1}\le|\xi|\le2^{j+1}$).
- $\Delta_jf=\mathcal F^{-1}(\hat\varphi_j\hat f)$ and $\|f\|_{B^\alpha_{\infty,\infty}}=\sup_{j\ge0}2^{j\alpha}\|\Delta_jf\|_\infty$. This is the standard definition (e.g. Bahouri–Chemin–Danchin, *Fourier
  Analysis and Nonlinear PDE*, Ch. 2); other admissible choices give equivalent norms.

**Facts.**
- (B1) $\|\Delta_jf\|_\infty\le K_0\|f\|_\infty$, with $K_0=\max(\|\mathcal F^{-1}\hat\varphi_0\|_1,\|\mathcal F^{-1}\hat\varphi_1\|_1)$. ($L^1$ norms are dilation invariant.)
- (B2) $\|\Delta_jf\|_\infty\le\int_{\mathrm{spt}\hat\varphi_j}|\hat f|$.
- (B3) If $0<\beta<1$ and $f\in C^\beta_c$, then $\|\Delta_jf\|_\infty\le C[f]_\beta2^{-j\beta}$ for $j\ge1$. Indeed $\int\mathcal F^{-1}\hat\varphi_j=0$, so
  $|\Delta_jf(x)|\le[f]_\beta\int|y|^\beta|\mathcal F^{-1}\hat\varphi_j(y)|\,dy=[f]_\beta2^{-(j-1)\beta}\int|y|^\beta|\mathcal F^{-1}\hat\varphi_1|$. Hence $C^\beta_c\subset B^\beta_{\infty,\infty}\subset B^\alpha_{\infty,\infty}$ for $\alpha<\beta$.

**Fourier asymptotics of $|t|^\beta$** (one variable). Let $\beta\in(-1,1)\setminus\{0\}$, let $\psi_2\in C^\infty_c(\mathbb R)$ be even with $0\le\psi_2\le1$ and $\psi_2=1$ on $[-1,1]$, and
let $u(t)=|t|^\beta\psi_2(t)$. Then:
- (F1) $|\hat u(\eta)|\le C_u(1+|\eta|)^{-1-\beta}$;
- (F2) $\hat u(\eta)=\hat c_\beta|\eta|^{-1-\beta}+r(\eta)$ with $|r(\eta)|\le C_N|\eta|^{-N}$ for $|\eta|\ge1$, where $\hat c_\beta=2(2\pi)^{-1-\beta}\Gamma(1+\beta)\cos(\tfrac{\pi(1+\beta)}2)\neq0$.

*Proof of (F1)–(F2).*
- $\widehat{|t|^\beta}=\hat c_\beta|\eta|^{-1-\beta}$ as tempered distributions (Gel'fand–Shilov, *Generalized Functions* I, Ch. II §2.3). Also $\cos(\pi(1+\beta)/2)\ne0$ for $\beta\in(-1,1)\setminus\{0\}$.
- $v=|t|^\beta(1-\psi_2)$ is smooth with $|v^{(N)}(t)|\le C_N(1+|t|)^{\beta-N}$, so $v^{(N)}\in L^1$ for $N\ge2$. Distributionally $(2\pi i\eta)^N\hat v=\widehat{v^{(N)}}$, so on $|\eta|\ge1$
  $\hat v$ is a function bounded by $\|v^{(N)}\|_1(2\pi|\eta|)^{-N}$. This gives (F2).
- (F1) follows from (F2) for $|\eta|\ge1$, and from $|\hat u|\le\|u\|_1$ otherwise. $\square$

### 4.2 Statement
**Theorem Z [proved].** *Let $\alpha\in(-1,0)$ and $a=-\alpha$. There exist a real compactly supported $h\in L^2(\mathbb R^2)\cap B^\alpha_{\infty,\infty}(\mathbb R^2)$,
$\beta\in(-\frac12,\frac12)$ with $\frac12-\beta>a$, $c_1>0$ and $R_*$ such that:*
- *(i) $\sigma(R,h)\ge c_1R^{1/2-\beta}$ for all $R\ge R_*$. In particular $\sigma(R,h)>R^{-\alpha+\epsilon}$ for all large $R$, with $\epsilon=\frac12(\frac12-\beta-a)$;*
- *(ii) there is a sequence $R_k\to\infty$ along which $\bar n(R_k,h)/\sigma(R_k,h)\not\Rightarrow N(0,1)$.*

*So the assertion of NS Thm 1.2 does not extend to $B^\alpha_{\infty,\infty}\cap L^2_0$ for any $\alpha\in(-1,0)$.*

### 4.3 Construction
**Parameters.**
- (P1) Choose $\beta\in(\max(\alpha,-\frac12),\alpha+\frac12)$ with $\beta\neq0$. Then $a<\frac12-\beta<1$.
- (P2) Choose $\theta\in(\max(1,(\frac12-\beta)/a),\,1/a)$. Then $\theta>1$ and $\theta a\in(\max(a,\frac12-\beta),1)$.
- (P3) *Background.* $h_0(x)=|x_2|^\beta\psi_1(x_1)\psi_2(x_2)$, with $\psi_1,\psi_2$ as $\psi_2$ in 4.1, and $u=|t|^\beta\psi_2$.
  - $\hat h_0(\lambda)=\hat\psi_1(\lambda_1)\hat u(\lambda_2)$, where $\hat\psi_1$ is real, even, continuous and $\hat\psi_1(0)=\int\psi_1>0$.
  - Fix $\delta\in(0,1]$ with $\hat\psi_1\ge\hat\psi_1(0)/2$ on $[-\delta,\delta]$, and $\eta_0\ge1$ with $|\hat u(\eta)|\ge\frac12|\hat c_\beta||\eta|^{-1-\beta}$ for $|\eta|\ge\eta_0$ (by (F2)).
- (P4) *Bump profile.* Fix a real $\phi_0\in C^\infty_c(D(0,1))$, $\phi_0\not\equiv0$, and $L\ge1$ such that $\phi:=\phi_0(\cdot/L)$ has $\kappa^\infty(\phi)<0$ (Lemma Z3), where
  $\kappa^\infty(\phi):=\frac34\int|\widehat{\phi^2}|^2(M-\frac1{2\pi})$.
- (P5) *Bumps.* $h_k(x)=A_k\cos(2\pi\nu_kx_1)\,\phi(R_kx)$, with $\nu_k=R_k^\theta$ and $A_k=\nu_k^a=R_k^{\theta a}$. Then $\mathrm{spt}\,h_k\subset D(0,L)$, and
  $$\hat h_k(\lambda)=\tfrac{A_k}2R_k^{-2}\big[\hat\phi((\lambda-\nu_ke_1)/R_k)+\hat\phi((\lambda+\nu_ke_1)/R_k)\big],\qquad|\hat\phi(\xi)|\le C_N(1+|\xi|)^{-N}.$$
- (P6) *Exponent.* Fix $N\ge2$ with $(\theta-1)N\ge\theta(2+a)+\theta(1+\beta)$. This makes the exponents in Lemmas Z1 and Z2 at most $-1$ and $-2$.

**Growth conditions.** Choose $R_1<R_2<\dots$ inductively (each condition is a lower bound on $R_k$ given $R_1,\dots,R_{k-1}$):
- (G1) $R_1\ge\max(\eta_0,4)$ and $R_{k+1}\ge16R_k$. Hence $\nu_{k+1}\ge16\nu_k$ and $\nu_k\ge4\ge4\delta$.
- (G2) $\sum_kR_k^{\theta a-1}\le1$, $\sum_kC''_NR_k^{-1}\le1$ (Lemma Z1), and $\sum_kC_\Omega R_k^{-1}\le\frac12$ (Lemma Z2).
- (G3) $R_k\ge2^k\sum_{j<k}\|\Delta h_j\|_2$ and $R_k^{1-\theta a}\ge2^kR_{k-1}$.

Set $h=h_0+\sum_kh_k$. The series converges in $L^2$, since $\|h_k\|_2\le A_kR_k^{-1}\|\phi\|_2=R_k^{\theta a-1}\|\phi\|_2$. The function $h$ is real, supported in the fixed compact
$(\mathrm{spt}\,\psi_1\times\mathrm{spt}\,\psi_2)\cup\overline{D(0,L)}$, and in $L^1\cap L^2$ ($h_0\in L^2$ because $2\beta>-1$). A.s. $F(0)\ne0$, so for each $R$ only finitely many $h_k(\cdot/R)$ meet $\mathcal Z_F$. Hence $n(R,h)=n(R,h_0)+\sum_kn(R,h_k)$ a.s.,
with the series also converging in $L^2(\mathbb P)$ by [V1].

### 4.4 Lemmas
**Lemma Z1 ($h\in B^\alpha_{\infty,\infty}$).** $\|\sum_kh_k\|_{B^\alpha_{\infty,\infty}}\le4^aK_0\|\phi\|_\infty+1$, and $h_0\in B^\alpha_{\infty,\infty}$.

*Proof.* Fix $k$ and split $j$ into three ranges.
- *Resonant* ($\nu_k/4<2^j<4\nu_k$). By (B1), $2^{j\alpha}\|\Delta_jh_k\|_\infty\le K_0\|\phi\|_\infty A_k2^{-ja}=K_0\|\phi\|_\infty(2^j/\nu_k)^{-a}\le4^aK_0\|\phi\|_\infty$.
- *Low* ($2^j\le\nu_k/4$). $\mathrm{spt}\hat\varphi_j\subset D(0,\nu_k/2)$, where $|\lambda\mp\nu_ke_1|\ge\nu_k/2$. By (B2), with $2^{j\alpha}\le1$,
  $2^{j\alpha}\|\Delta_jh_k\|_\infty\le\pi(\nu_k/2)^2A_kR_k^{-2}C_N(2R_k/\nu_k)^N\le C2^NR_k^{\theta(2+a-N)+N-2}$.
- *High* ($2^j\ge4\nu_k$). On $\mathrm{spt}\hat\varphi_j$, $|\lambda|\ge2\nu_k$ and $|\lambda\mp\nu_ke_1|\ge|\lambda|/2$. So $2^{j\alpha}\|\Delta_jh_k\|_\infty\le C_NA_kR_k^{-2}\int_{|\lambda|\ge2\nu_k}(|\lambda|/2R_k)^{-N}\le C'_NR_k^{\theta(2+a-N)+N-2}$.

By (P6), $\theta(2+a-N)+N-2\le-1$, so both off-resonant contributions are $\le C''_NR_k^{-1}$. By (G1), each $j$ is resonant for at most one $k$. The series
converges in $L^2$, and $\|\Delta_jf\|_\infty\le\|\hat\varphi_j\|_2\|f\|_2$, so $\Delta_j\sum h_k=\sum\Delta_jh_k$ in $L^\infty$. With (G2) this gives the bound.

For $h_0$:
- If $\beta>0$, then $h_0\in C^\beta_c$, and (B3) applies since $\beta>\alpha$.
- If $\beta<0$, then (B2) and (F1) give $\|\Delta_jh_0\|_\infty\le\|\hat\psi_1\|_1C_u\int_{|\eta|\le2^{j+1}}(1+|\eta|)^{-1-\beta}d\eta\le C2^{-j\beta}$, so $h_0\in B^\beta_{\infty,\infty}\subset B^\alpha_{\infty,\infty}$. $\square$

**Lemma Z2 (variance lower bound at every scale).** Let $\Omega_R=\{|\lambda_1|\le\delta,\ |\lambda_2|\ge R\}$ with $R\ge\eta_0$. Then $\|\hat h_0\|^2_{L^2(\Omega_R)}\ge c_0R^{-1-2\beta}$, with
$c_0=\frac{4\delta}{1+2\beta}(\hat\psi_1(0)|\hat c_\beta|/4)^2$, and $\|\hat h_k\|_{L^2(\Omega_R)}\le C_\Omega R_k^{-1}\|\hat h_0\|_{L^2(\Omega_R)}$ for all $k$. Consequently
$\sigma(R,h)^2\ge\frac{c_M}4R^2\|\hat h_0\|^2_{L^2(\Omega_R)}\ge c_1^2R^{1-2\beta}$ for $R\ge R_*:=\eta_0$, with $c_1^2=c_Mc_0/4$.

*Proof.*
- *Lower bound.* On $\Omega_R$, $|\hat h_0|\ge\frac{\hat\psi_1(0)}2\cdot\frac{|\hat c_\beta|}2|\lambda_2|^{-1-\beta}$. Integrate, using $1+2\beta>0$.
- *Upper bound.* On $\Omega_R$, $|\lambda_1|\le\delta\le\nu_k/2$, so $|\lambda\mp\nu_ke_1|\ge\max(\nu_k/2,|\lambda_2|)\ge(\nu_k+|\lambda_2|)/4$. Hence
  $\|\hat h_k\|^2_{L^2(\Omega_R)}\le C_NA_k^2R_k^{2N-4}(\nu_k+R)^{1-2N}$. Dividing by $c_0R^{-1-2\beta}$ and using $R^{1+2\beta}\le(\nu_k+R)^{1+2\beta}$, $N\ge2$:
  $$\frac{\|\hat h_k\|^2_{L^2(\Omega_R)}}{c_0R^{-1-2\beta}}\le C_NA_k^2R_k^{2N-4}\nu_k^{2+2\beta-2N}=C_NR_k^{-2N(\theta-1)+2\theta a+2\theta(1+\beta)-4}\le C_\Omega^2R_k^{-2}\quad\text{by (P6)}.$$
- *Conclusion.* By (G2), $\|\hat h\|_{L^2(\Omega_R)}\ge\frac12\|\hat h_0\|_{L^2(\Omega_R)}$. Finally, $M(\lambda/R)\ge c_M$ on $\Omega_R$, and [V] applies. $\square$

**Lemma Z3 (wide bumps have negative $\kappa^\infty$).** *For real $\phi_0\in C^\infty_c$, $\phi_0\not\equiv0$, and $\phi=\phi_0(\cdot/L)$:*
$L^{-2}\kappa^\infty(\phi)=\frac34\int|\widehat{\phi_0^2}(\eta)|^2(M(\eta/L)-\frac1{2\pi})\,d\eta\to-\frac3{8\pi}\|\phi_0^2\|_2^2<0$ *as $L\to\infty$.*

*Proof.* Change variables. Then use dominated convergence ($0\le M\le C_M$ and $M(\eta/L)\to0$). $\square$

**Lemma Z4 (moments of the oscillating statistic).** *Let $\phi$ be real, bounded, compactly supported, and $S_\tau=\sum_{a\in\mathcal Z_F}\cos(2\pi\tau\,\mathrm{Re}\,a)\,\phi(a)$. As
$\tau\to\infty$, for each $q\ge1$:*
$$\mathbb ES_\tau^q\to\mu_q:=\sum_{\pi\in\Pi([q])}\prod_{B\in\pi}m_{|B|}\int\prod_{B\in\pi}\phi(z_B)^{|B|}\rho_{|\pi|}(z_\pi)\,dz_\pi,\qquad m_b=\frac1{2\pi}\int_0^{2\pi}\cos^bt\,dt.$$
*In particular $\mu_1=0$, $\mu_2=v_\infty:=\frac1{2\pi}\int\phi^2$, and $\mu_4-3\mu_2^2=\kappa^\infty(\phi)$.*

*Proof.*
- *Moment formula.* Grouping coincident zeros, $\mathbb ES_\tau^q=\sum_\pi\int\prod_B[\cos^{|B|}(2\pi\tau\,\mathrm{Re}\,z_B)\phi^{|B|}(z_B)]\rho_{|\pi|}(z_\pi)$. The integrand is in $L^1$ by [ρ].
- *Limit.* Expand $\cos^b t=\sum_{r=0}^b2^{-b}\binom bre^{i(2r-b)t}$; the $t$-independent part is $m_b$. Every other product term carries a non-zero integer frequency vector in
  $(\mathrm{Re}\,z_B)_B$, and tends to $0$ by Riemann–Lebesgue.
- *Low moments.* $m_1=m_3=0$, $m_2=\frac12$, $m_4=\frac38$. So $\mu_2=\frac1{2\pi}\int\phi^2$, and
  $\mu_4=\frac3{8\pi}\int\phi^4+\frac34\iint\phi^2(z)\phi^2(w)\rho_2(z,w)$.
- *Fourth cumulant.* Use $\iint ff(\rho_2-\pi^{-2})=\operatorname{Var}N_f-\frac1\pi\int f^2$ and $\operatorname{Var}N_f=\int|\hat f|^2M$ ([V], $R=1$) with $f=\phi^2$. This gives
  $\mu_4-3\mu_2^2=\frac34\int|\hat f|^2M-\frac3{8\pi}\int|\hat f|^2=\kappa^\infty(\phi)$. $\square$

**Lemma Z5 (background upper bound).** $\operatorname{Var}n(R,h_0)\le C_{h_0}^2R^{1-2\beta}$ for $R\ge1$.

*Proof.* $\min(|\lambda/R|^4,1)\le\min(2\lambda_1^4/R^4,1)+\min(2\lambda_2^4/R^4,1)$. With (F1) and [V],
$$\operatorname{Var}\le C_MR^2\Big[2R^{-4}\textstyle\int\lambda_1^4|\hat\psi_1|^2\,\|u\|_2^2+\|\hat\psi_1\|_2^2C_u^2\big(2R^{-4}\int_{|\eta|\le R}(1+|\eta|)^{2-2\beta}+\int_{|\eta|>R}|\eta|^{-2-2\beta}\big)\Big]\lesssim R^{1-2\beta}.$$
Here $u\in L^2$ since $2\beta>-1$, $3-2\beta>0$ and $1-2\beta>-2$. $\square$

### 4.5 Proof of Theorem Z
(i) is Lemma Z2.

(ii) *Decomposition at $R=R_k$.* $n(R_k,h_k)=A_kS_{\tau_k}$ with $\tau_k=\nu_k/R_k=R_k^{\theta-1}\to\infty$. Let $E_k=n(R_k,h_0)+\sum_{j\ne k}n(R_k,h_j)$. By Lemma Z5, [V2], [V1] and (G3),
$$\|\bar E_k\|_2\le C_{h_0}R_k^{1/2-\beta}+\Big(\tfrac{C_M}{16\pi^4}\Big)^{1/2}R_k^{-1}\sum_{j<k}\|\Delta h_j\|_2+C_M^{1/2}\|\phi\|_2\sum_{j>k}R_kR_j^{\theta a-1}\le C_{h_0}R_k^{1/2-\beta}+C_M^{1/2}(1+\|\phi\|_2).$$
(Here [V2] holds with constant $C_M/16\pi^4$, since $\int|\lambda|^4|\hat f|^2=\|\Delta f\|_2^2/16\pi^4$, and (G3) gives $\sum_{j>k}R_kR_j^{\theta a-1}\le\sum_{j>k}R_{j-1}R_j^{\theta a-1}\le1$.)
Since $A_k=R_k^{\theta a}$ with $\theta a>\frac12-\beta$, we get $\|\bar E_k\|_2=o(A_k)$. By Lemma Z4, $\operatorname{Var}S_{\tau_k}\to v_\infty>0$, so $\sigma(R_k,h)^2=A_k^2v_\infty(1+o(1))$.

*Contradiction.* Suppose $\bar n(R_k,h)/\sigma(R_k,h)\Rightarrow N(0,1)$. Write $\bar S_k=S_{\tau_k}-\mathbb ES_{\tau_k}$.
- $\bar n(R_k,h)/\sigma(R_k,h)-\bar S_k/\sqrt{v_\infty}\to0$ in $L^2$, so $\bar S_k/\sqrt{v_\infty}\Rightarrow N(0,1)$.
- By Lemma Z4, $\sup_k\mathbb E\bar S_k^6<\infty$, so $\bar S_k^4$ is uniformly integrable and $\mathbb E\bar S_k^4\to3v_\infty^2$.
- But Lemma Z4 (with $\mathbb ES_{\tau_k}\to0$) gives $\mathbb E\bar S_k^4\to\mu_4=3v_\infty^2+\kappa^\infty(\phi)\neq3v_\infty^2$ by (P4).

This contradiction proves (ii). $\square$

*Remarks.*
1. *Mechanism.* For $\alpha<0$, $B^\alpha_{\infty,\infty}$ controls only frequency-localized sup norms. Oscillation at frequency $\nu_k\gg R_k$ keeps $h_k$ $B^\alpha$-bounded while
   its height $A_k=R_k^{\theta a}$ far exceeds the critical height $R_k^{a}$. At scale $R_k$ the bump sees $O(1)$ zeros with asymptotically independent uniform
   phases. The $\mu_q$ are the moments of $\sum_a\phi(a)\cos\Theta_a$, where the phases $\Theta_a$ are i.i.d. uniform and independent of the zeros. This is a
   mixture law whose fourth cumulant is non-zero for wide $\phi$. The line singularity $h_0$ keeps NS's variance hypothesis at all scales.
2. *Consistency with Part L.* $h\notin L^{2/a,\infty}$: on a set of area $\asymp R_k^{-2}$, $|h|\gtrsim A_k$, so $t^{2/a}|\{|h|>t\}|\gtrsim A_k^{(2/a)(1-1/\theta)}\to\infty$. This is consistent with Theorem wL.
3. *Why $\alpha>-1$ matters.* $L^2$ summability needs $A_k\ll R_k$, while the $B^\alpha$ bound needs $A_k\le\nu_k^a$ with $\nu_k\gg R_k$. Both hold iff $a<1$.

---

## 5. Numerics [numerical] (evidence only; not used in any proof)
Script `code_A/kappa4_check.py`; output `code_A/kappa4_check.out`.

**Kernel $M$.**
- $\max M/\min(\pi^3\zeta(3)r^4,1/\pi)=1.039$. So $M>1/\pi$ somewhere ($\max\pi M\approx1.039$), and "$M\le1/\pi$" is false. Only $M\simeq\min(r^4,1)$ is used.
- $\min M/\min(r^4,1)=0.318$ on the grid ($c_M\approx0.318$).
- $M$ is not monotone, and $\pi M(20)=0.9998$.

**Sign of $\kappa^\infty(\phi)$** for the Gaussian profile $\phi=e^{-|x|^2/2L^2}$ (not compactly supported; illustration only):

| $L$ | 0.05 | 0.1 | 0.2 | 0.3 | 0.5 | 1 | 2 | 4 |
|---|---|---|---|---|---|---|---|---|
| $\kappa^\infty$ | +4.6e-4 | +1.8e-3 | +6.3e-3 | +1.1e-2 | +1.1e-2 | −0.110 | −0.709 | −2.987 |

The large-$L$ prediction $-\frac3{8\pi}\int\phi^4=-\frac3{16}L^2$ gives $-3.0$ at $L=4$, consistent with Lemma Z3. Both signs occur; the proof only needs $L$ large (Lemma Z3,
proved).

---

## 6. Claims ledger (constructor A) and remaining gaps

| ID | Claim | Tag | Rests on |
|---|---|---|---|
| C1 | Lemma M (M1–M6) | [proved] §1 | [AW], [S], [KR], [ρ], [D], [H], Fock-space RKHS facts |
| C2 | Theorem C, $0\le\alpha\le1$ | [proved] §2.2 | C1, [V], [EK] |
| C2' | Q2 YES for $0<\alpha\le1$; $\alpha=0$ with $\sigma\to\infty$ | [proved] §2.3 | C2 |
| C3 | Q1 YES (all compactly supported Lipschitz $h\not\equiv0$) | [proved] §2.3 | C2, Lemma C4, Prop C3 ([V1], [V3], C1) |
| C4 | Theorem L ($\epsilon=0$) and Theorem wL | [proved] §3.1–3.2 | C1 ($g=0$), [V1], [J] |
| C5 | Prop S (sharpness of wL) | [proved] §3.3 | [V1], [V2], [EK], $\rho_1=1/\pi$ |
| C6 | Theorem Z (Q3 false in reading (Z)) | [proved] §4 | [V], [V1], [V2], [ρ], (B1)–(B3), (F1)–(F2) |
| N | sign change of $\kappa^\infty$; $M$ overshoots $1/\pi$ | [numerical] §5 | — |

**Remaining gaps (smallest concrete items for the auditor / blind reconstruction).**
1. **[AW] in M1.** The statement of Azaïs–Wschebor Thm 6.4 was checked against the book text (pp. 164–165). What remains is to check its
   application:
   - $W=\{1,\dots,j\}$ is discrete, and $Y^t(i)=F(x_i)$ does not depend on $t$.
   - $g(t,y)=\Phi(t)\prod_iG_{M,i}(y_i)$ is bounded and continuous on $U_m\times(\mathbb R^2)^j$; $G_{M,i}$ is continuous at $0$, where it equals $-M$.
   - Hypothesis (iv) follows from [S].
   - The passage to the unbounded weights $\log|F^*(x_i)|$ (Step 2 of M1) uses only Lemma M3 and dominated convergence.
2. **M3.** The conditional-variance lower bound $\tilde s_i^2\ge(4^mm!)^{-1}\prod_l\min(1,|x_i-z_l|^2)$, via the RKHS formula and the explicit test polynomial. It is the
   only source of the log singularity in $\mathcal N$.
3. **M4.** Applying P063 Claim 3.3 to mixed configurations. Values at potential points are functionals with $\beta_i=0$. Each zero point contributes
   both $F$ and $F'$, inside a single functional per side. Check that $C(k)$ and $\Delta(k)$ are uniform in the coefficients; the statement says so (l. 893–909).
4. **M2/M5.** The bijection in M2(b); the vanishing $\tilde\mu^T(Y)=0$ for the decoupled functional; supermultiplicativity of $\mathcal N$ under the telescoping.
5. **Part Z.** The Besov facts (B1)–(B3) and the Fourier asymptotics (F2) of $|t|^\beta\psi_2$ (sign and non-vanishing of $\hat c_\beta$). Also check that reading (Z) is
   a fair reading of NS's "$C^\alpha\cap L^2_0$, $-1<\alpha<0$".
   - Any reading imposing only frequency-localized sup-norm control is covered by Theorem Z. Locally this is the same class as
     $g_0+\partial_1g_1+\partial_2g_2$ with $g_i\in C^{1+\alpha}$.
   - Readings with integrability ((L), (wL)) are answered positively by Part L.
6. **Not addressed.** Rates of convergence (Berry–Esseen); other Gaussian analytic functions (the proof of Lemma M uses only P063-type inputs, which
   P063 proves for the GEF).

**Main remaining gap.** Everything in Parts C and L rests on Lemma M. Its non-standard steps are the weighted Kac–Rice identity with logarithmic
weights (M1, M3) and the decorrelation of mixed configurations (M4). These need hostile audit and blind reconstruction before any [proved] tag is
promoted. Part Z (Theorem Z) is independent of Lemma M.

