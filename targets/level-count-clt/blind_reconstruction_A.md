Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) of Theorem 1, target level-count-clt

Started Tuesday 22 December 2026, 01:24 PT. File of the repository that was opened for this task: `targets/level-count-clt/blind_statements_A.md` only.

## 0. Verdict (final version, 02:10 PT)

| Part | Verdict | Proof | External input |
|---|---|---|---|
| (b), $\ell\ne0$ | **VALID** | Sections 1–6, constant identified in Section 7 | weighted Kac–Rice formula; for the form of the constant also (a) |
| (b), $\ell=0$ | **VALID** | Sections 1–6 | weighted Kac–Rice formula; no percolation input |
| (a) | **VALID** | Section 7 | the known theorem of Muirhead, Rivera and Vanneuville |
| (c) | **VALID** | Section 8 | (b) |
| (d) | **VALID** | Section 8 | (b) |

No correction of the statement is needed. What is proved is slightly more than (b): for every $\ell\in\mathbb R$ the approximation holds with $c=\frac\ell2p_\star(\ell)$, where $p_\star(\ell)$ is the density of signed pivotal critical points at level $\ell$ (Section 5). The percolation theorem is used only to show that $p_\star$ is continuous on $\mathbb R\setminus\{0\}$ and equal to $-\nu_\star'$ there.

**Route.**
1. Let $P_s$ be the Ornstein–Uhlenbeck semigroup. For every $F\in L^2$, $\operatorname{Var}F=2\int_0^\infty\mathbb E\|DP_sF\|_H^2ds$. For the count $F$, the Kac–Rice formula and Morse theory give $DP_sF=\int K(x-\cdot)\mu_s(dx)$ with a random signed measure $\mu_s$: the smoothed density of the critical points at level $\ell$ at which the count jumps.
2. $\|DP_sF\|_H^2=\int|\hat\mu_s|^2d\sigma$ over the unit circle. The $L^2$ restriction estimate for the circle bounds this by $CR\sum_Q|\mu_s|(Q)^2$ (unit cells $Q$). The expectation of $|\mu_s|(Q)^2$ is integrable in $s$. This gives $\operatorname{Var}N=O(R^3)$ at every level, and the same bound with a small constant for every error whose pivotal density is small.
3. So $\mu_s$ may be replaced by a stationary density $\Psi_s(x)dx$. After division by $R^3$ only the part of the spectral measure of $\Psi_s$ that lies on the unit circle survives as $R\to\infty$. The chaoses of order $q\ne1$ have no spectral mass on the unit circle. The first chaos of $\Psi_s(0)$ is $\alpha g(0)$ by isotropy, and $\alpha=e^{-2s}\ell p_\star(\ell)$, because pivotal points lie exactly at the level $\ell$. This is the derivative of $\frac\ell2p_\star(\ell)\int(g^2-1)$, and it vanishes for $\ell=0$.

## 1. Notation and tools

$C$ denotes constants that depend only on $\Omega$ and $\ell$, and are locally bounded in $\ell$.

**1.1.** Let $\sigma$ be the uniform probability measure on the unit circle $\mathbb S^1$ and $K(z)=J_0(|z|)=\int e^{i\theta\cdot z}d\sigma(\theta)$. Let $H$ be the reproducing kernel Hilbert space of $g$: the functions $h(x)=\int a(\theta)e^{i\theta\cdot x}d\sigma(\theta)$ with $a\in L^2(\sigma)$, $a(-\theta)=\overline{a(\theta)}$, and $\|h\|_H=\|a\|_{L^2(\sigma)}$. They are real analytic. Let $(e_k)$ be an orthonormal basis of $H$ and $g=\sum_k\xi_ke_k$ with i.i.d. standard normal $\xi_k$. For $h=\sum h_ke_k$ put $\langle h,g\rangle=\sum h_k\xi_k$. Let $g',g''$ be independent copies of $g$; $\mathbb E'$ is the expectation over the copies only.

For a finite signed measure $\mu$ with compact support let $\hat\mu(\theta)=\int e^{i\theta\cdot x}\mu(dx)$ and $k_\mu=\int K(x-\cdot)\mu(dx)\in H$. Then
$$\langle k_\mu,h\rangle_H=\int h\,d\mu\quad(h\in H),\qquad\|k_\mu\|_H^2=\int_{\mathbb S^1}|\hat\mu|^2d\sigma .\tag{1.1}$$

At one point put $a=\frac12(g_{11}-g_{22})$, $b=g_{12}$. Then $g,g_1,g_2,a,b$ are independent with variances $1,\frac12,\frac12,\frac18,\frac18$, and
$$\nabla^2g=-\tfrac g2I+\begin{pmatrix}a&b\\b&-a\end{pmatrix},\qquad\det\nabla^2g=\tfrac{g^2}4-a^2-b^2 .\tag{1.2}$$

**1.2. Non-degeneracy.** For $x\ne y$ the vector $(g(x),\nabla g(x),g(y),\nabla g(y))$ is non-degenerate, and
$$\operatorname{Cov}\big(\nabla g(y)\,\big|\,g(x),\nabla g(x)\big)\succeq c_0|x-y|^2I\qquad(0<|x-y|\le3).\tag{1.3}$$
*Proof.* Let $z=y-x$; by rotation $z=(|z|,0)$. A degeneracy means $\gamma_0+i\gamma\cdot\theta+(\delta_0+i\delta\cdot\theta)e^{i\theta\cdot z}=0$ on $\mathbb S^1$, hence for all complex angles $\varphi$ with $\theta=(\cos\varphi,\sin\varphi)$. For $\varphi=\frac\pi2+i\tau$ we have $\theta=(-i\sinh\tau,\cosh\tau)$ and $e^{i\theta\cdot z}=e^{|z|\sinh\tau}$. As $\tau\to\infty$ this forces $\delta_0+\delta_1\sinh\tau+i\delta_2\cosh\tau=0$ for all large $\tau$, so $\delta_0=\delta_1=\delta_2=0$, and then $\gamma=0$, $\gamma_0=0$. So for $\delta\le|x-y|\le3$ (1.3) follows by compactness. For small $|z|$ and a unit vector $w$, $w\cdot\nabla g(y)=w\cdot\nabla g(x)+w^T\nabla^2g(x)z+O_{L^2}(|z|^2)$. By (1.2), $w^T\nabla^2g(x)z=-\frac12g(x)w\cdot z+a(w_1z_1-w_2z_2)+b(w_1z_2+w_2z_1)$, where $(a,b)$ is independent of $(g(x),\nabla g(x))$ and the last two terms have variance $\frac18|z|^2$. So the conditional standard deviation is at least $|z|/\sqrt8-C|z|^2$. ∎

**1.3. Cells.** A *cell* is $k+[0,1]^2$, $k\in\mathbb Z^2$. A *grid domain* is the interior of a finite union of cells. Let $D_R$ be the interior of the union of all cells contained in $R\Omega$. Since $\Omega$ is bounded and convex, at most $CR$ cells meet $\partial(R\Omega)$ (for $R\ge1$). So $|R\Omega\setminus D_R|\le CR$, $\partial D_R$ consists of at most $CR$ unit edges, and $D_R$ lies in a ball of radius $CR$.

**Lemma 1 (restriction estimate).** Let $\varrho\ge1$ and let $\mu$ be a finite complex measure supported in a ball of radius $\varrho$. Then $\int_{\mathbb S^1}|\hat\mu|^2d\sigma\le C_1\varrho\sum_Q|\mu|(Q)^2$, where the sum is over all cells. In particular $\int_{\mathbb S^1}|\hat f|^2d\sigma\le C_1\varrho\|f\|_{L^2}^2$ for functions $f$ supported there.

*Proof.* Let $\phi=(2\pi J_1(1))^{-1}\mathbf 1_{B(0,1)}$. For $|\theta|=1$, $\hat\phi(\theta)=J_1(1)^{-1}\int_0^1J_0(r)r\,dr=1$. So $\hat\mu=\hat f$ on $\mathbb S^1$ for $f=\phi*\mu$, and $|f(x)|\le C|\mu|(B(x,1))$. Hence $\|f\|_2^2\le C\sum_Q|\mu|(Q)^2$. The support of $f$ lies in a ball of radius $2\varrho$, which we may center at $0$. Let $\chi$ be a Schwartz function with $\chi=1$ on $B(0,2)$, and $\chi_\varrho=\chi(\cdot/\varrho)$. Then $f=f\chi_\varrho$, $\hat f=(2\pi)^{-2}\hat f*\hat\chi_\varrho$ and $\hat\chi_\varrho(\zeta)=\varrho^2\hat\chi(\varrho\zeta)$. By the Cauchy–Schwarz inequality $|\hat f(\theta)|^2\le C\int|\hat f(\zeta)|^2|\hat\chi_\varrho(\theta-\zeta)|d\zeta$. Since $\sigma(B(\zeta,t))\le Ct$ for all $\zeta$ and $t$, we have $\int_{\mathbb S^1}\varrho^2(1+\varrho|\theta-\zeta|)^{-3}d\sigma(\theta)\le C\varrho$. So $\int_{\mathbb S^1}|\hat f|^2d\sigma\le C\varrho\|\hat f\|_2^2=C'\varrho\|f\|_2^2$. The last statement follows from $|\mu|(Q)^2\le\int_Q|f|^2$. ∎

**Lemma 2 (energy).** Let $\mathcal E_R=\int_{R\Omega}(g^2-1)dx$. Then $R^{-3}\operatorname{Var}\mathcal E_R\to4\mathcal I(\Omega)$, and $R^{-3/2}\mathcal E_R$ converges in law to $2\sqrt{\mathcal I(\Omega)}\,Z$ with $Z$ standard normal.

*Proof.* $\operatorname{Var}\mathcal E_R=2\iint_{(R\Omega)^2}J_0(|x-y|)^2dxdy$, and $J_0(r)^2=\frac{1+\sin2r}{\pi r}+O(\min(r^{-1},r^{-2}))$. The error contributes $O(R^2\log R)$. With $\gamma(z)=|\Omega\cap(\Omega+z)|$, a Lipschitz function with compact support, the sine term contributes $\frac2\pi R^2\int_0^{2\pi}\int_0^\infty\gamma(r\omega/R)\sin(2r)\,dr\,d\omega=O(R^2)$, by one integration by parts in $r$. The main term is $\frac2\pi R^3\iint_{\Omega^2}\frac{dxdy}{|x-y|}=4\mathcal I(\Omega)R^3$.

Let $A$ be the operator on $H$ with $\langle Ah,h\rangle=\int_{R\Omega}h^2$. It is nonnegative and of trace class. If $h$ has the density $a\in L^2(\sigma)$, then $\int_{R\Omega}h^2=\int a\,\widehat{(h\mathbf 1_{R\Omega})}d\sigma\le\|a\|\,(CR)^{1/2}\|h\mathbf 1_{R\Omega}\|_2$ by Lemma 1. So $\|A\|\le CR$. In an eigenbasis, $\mathcal E_R=\sum_j\lambda_j(\eta_j^2-1)$ with i.i.d. standard normal $\eta_j$, $0\le\lambda_j\le CR$ and $2\sum\lambda_j^2=\operatorname{Var}\mathcal E_R\ge cR^3$. So $\sum_j\lambda_j^4/(\sum_j\lambda_j^2)^2\le CR^2/R^3\to0$, and Lyapunov's theorem applies. ∎

**1.4. Ornstein–Uhlenbeck semigroup.** For $s>0$ let $\kappa_s=\sqrt{1-e^{-2s}}$, $\lambda_s=e^{-s}/\kappa_s$ and $P_sF(g)=\mathbb E'F(e^{-s}g+\kappa_sg')$. For $F\in L^2$ with the chaos components $F_q$ we have $P_sF=\sum_qe^{-qs}F_q$, and its Malliavin derivative $DP_sF\in L^2(\mathbb P;H)$ satisfies $\mathbb E\|DP_sF\|_H^2=\sum_qqe^{-2qs}\mathbb EF_q^2$. Hence
$$\operatorname{Var}F=2\int_0^\infty\mathbb E\|DP_sF\|_H^2\,ds .\tag{1.4}$$
For $h\in H$, almost surely
$$\langle DP_sF,h\rangle_H=\lambda_s\mathbb E'\big[F(e^{-s}g+\kappa_sg')\,\langle h,g'\rangle\big].\tag{1.5}$$
Both sides of (1.5) are continuous in $F\in L^2$ with values in $L^2$, and they agree for $F=e^{\langle k,g\rangle}$, $k\in H$; these functions span a dense subspace.

**1.5. Counts per cell.** For a cell $Q$ let $Y_Q=1+\#\{x\in Q:\nabla g(x)=0\}+\#\{x\in\partial Q:g(x)=\ell\}$. Then $\mathbb EY_Q^2\le C$, and almost surely at most $Y_Q$ bounded components of $\{g=\ell\}$, and at most $Y_Q$ bounded components of $\{g\ge\ell\}$, meet $Q$.

*Proof.* Components that meet $\partial Q$: such a component of $\{g=\ell\}$ contains a zero of $g-\ell$ on $\partial Q$, and such a component of $\{g\ge\ell\}$ contains one or contains $\partial Q$; the latter happens for at most one component. Components inside $Q$: a component of $\{g\ge\ell\}$ contains a local maximum of $g$. A component of $\{g=\ell\}$ is almost surely a Jordan curve; the component of $\{g\ne\ell\}$ that lies directly inside it contains an extremum of $g$, and different curves have different such components. This proves the second statement.

Second moments. By the Kac–Rice formula for the second factorial moment, the number of critical points $\#$ satisfies $\mathbb E\#(\#-1)=\iint_{Q^2}\mathbb E[|\det\nabla^2g(x)\det\nabla^2g(y)|\,|\,\nabla g(x)=\nabla g(y)=0]\,p_{\nabla g(x),\nabla g(y)}(0,0)dxdy$. By (1.3) the density is at most $C|x-y|^{-2}$. If $\nabla g(x)=\nabla g(y)=0$, then $\int_0^1\nabla^2g(x+t(y-x))(y-x)dt=0$, so $|\nabla^2g(x)(y-x)|\le|y-x|^2\|g\|_{C^3(Q)}$ and $|\det\nabla^2g(x)|\le|x-y|\,\|g\|_{C^3(Q)}^2$; the same holds at $y$. The conditioned field is a centred Gaussian field $\tilde g$ such that $g$ is the sum of $\tilde g$ and an independent centred field, so $\mathbb E\|\tilde g\|_{C^3(Q)}^4\le\mathbb E\|g\|_{C^3(Q)}^4$ by Jensen's inequality. So the integrand is bounded. For the zeros of $g-\ell$ on a side of $Q$ the density of $(g(x),g(y))$ is at most $C|x-y|^{-1}$; if $g(x)=g(y)$, then by Rolle's theorem the tangential derivatives at $x$ and $y$ are at most $|x-y|\sup|\partial^2g|$; and the conditional mean of $\partial^2g$, given $g(x)=g(y)=\ell$, is bounded. So the integrand is at most $C|x-y|$. ∎

Consequences: $N_\star(D,\ell):=\#\{\text{components contained in }D\}$ is in $L^2$ for bounded $D$. A component contained in $R\Omega$ but not in $D_R$ meets a cell that meets $\partial(R\Omega)$. So
$$\|N_\star(R,\ell)-N_\star(D_R,\ell)\|_{L^2}\le CR,\qquad\Big\|\int_{R\Omega\setminus D_R}(g^2-1)dx\Big\|_{L^2}\le CR .\tag{1.6}$$

## 2. How the count jumps (deterministic)

Let $f\in C^3(\mathbb R^2)$. For a grid domain $D$ let $N(D,f)$ be the number of components of $\{f=0\}$ (case LS) or of $\{f\ge0\}$ (case ES) that are contained in $D$. So $N_\star(D,\ell)=N(D,g-\ell)$. The *strata* of $\bar D$ are $D$, the open unit edges in $\partial D$ and the grid points in $\partial D$. For a stratum $S$ let $\nabla_S$ be the gradient along $S$ (for a grid point there is no condition). A *critical zero* of $f$ is a point $x$ of a stratum $S$ with $f(x)=0$ and $\nabla_Sf(x)=0$. It is *non-degenerate* if $\det\nabla^2f(x)\ne0$ ($S=D$); $\partial_S^2f(x)\ne0$ and $\nabla f(x)\ne0$ ($S$ an edge); $\partial_1f(x)\partial_2f(x)\ne0$ ($S$ a grid point).

**Lemma 3.** (i) If $f^t$, $0\le t\le1$, is a continuous path in $C^3$ (near $\bar D$) of functions without critical zeros on $\bar D$, then $N(D,f^0)=N(D,f^1)$.
(ii) Let $f$ have exactly one critical zero $x_0$ on $\bar D$ and let it be non-degenerate. Then $J_D(f):=\lim_{\eta\downarrow0}\big(N(D,f+\eta)-N(D,f-\eta)\big)$ exists and $|J_D(f)|\le2$. If $h\in C^3$ and $h(x_0)\ne0$, then $N(D,f+uh)-N(D,f-uh)=\operatorname{sgn}(h(x_0))J_D(f)$ for all small $u>0$.

*Proof.* (i) The condition "no critical zeros on $\bar D$" is open in $C^1$, by compactness. So it is enough to treat $f^t=(1-t)f^0+tf^1$ with $f^1$ close to $f^0$. We construct vector fields $V_t$ that are $C^1$ in $x$, tangent to the edges in $\partial D$, zero near the grid points in $\partial D$, and satisfy $\partial_tf^t+V_t\cdot\nabla f^t=0$ on $\{|f^t|<\delta\}\cap\bar D$ for some $\delta>0$. Locally one takes $V_t=-\partial_tf^t\,\nabla f^t/|\nabla f^t|^2$ in $D$ and $V_t=-\partial_tf^t\,\mathbf e/\partial_{\mathbf e}f^t$ near a point of an edge with the direction $\mathbf e$; the conditions are affine in $V_t$, so a partition of unity gives a global field. Its flow $\Phi_t$ maps $\bar D$ and $\partial D$ onto themselves, and $f^t(\Phi_t(x))=f^0(x)$ if $|f^0(x)|<\delta$, while $|f^t(\Phi_t(x))|\ge\delta$ with unchanged sign otherwise. So $\Phi_1$ maps $\{f^0\ge0\}\cap\bar D$ onto $\{f^1\ge0\}\cap\bar D$, and the same holds for the zero sets. Finally, the components of $\{f\ge0\}$ that are contained in $D$ are exactly the components of the compact set $\{f\ge0\}\cap\bar D$ that do not meet $\partial D$, because components of compact sets are intersections of relatively open and closed subsets.

(ii) Consider $f+uh+\eta$ for small $(u,\eta)$. By the implicit function theorem $f+uh$ has exactly one critical point $x(u)$ (of the stratum of $x_0$, and of no other stratum) in a small neighbourhood of $x_0$, and $x(u)$ is $C^1$. By compactness there are no critical zeros elsewhere. So a critical zero exists if and only if $\eta=\gamma(u):=-(f+uh)(x(u))$. Here $\gamma(0)=0$ and $\gamma'(0)=-h(x_0)$, because $x'(0)$ is tangent to the stratum of $x_0$. The graph of $\gamma$ divides a small rectangle into two connected parts. By (i) the count is constant in each part, say $n_+$ above and $n_-$ below the graph. So $J_D(f)=n_+-n_-$. If $h(x_0)>0$, then $(u,0)$ lies above and $(-u,0)$ below the graph for small $u>0$; if $h(x_0)<0$, it is the other way round. For $|J_D|\le2$ let $B$ be a small closed disc around $x_0$ whose boundary is crossed transversally by $\{f=0\}$. By the argument in (i), applied to $\bar D\setminus\operatorname{int}B$, the components that do not meet $B$ are in bijection for all small $\eta$. The sets $\{f\pm\eta\ge0\}\cap B$ and $\{f\pm\eta=0\}\cap B$ have at most two components. ∎

**2.1. Interior critical zeros.** Let $x_0\in D$ in Lemma 3(ii).

* Local maximum: $J_D=1$ in both cases. Local minimum: $J_D=0$ for ES and $J_D=-1$ for LS.
* Saddle. Let $B$ be a small closed disc around $x_0$. Then $\{f=0\}\cap B$ consists of four arcs from $x_0$ to points $a_1,a_2,a_3,a_4$ of $\partial B$ (counter-clockwise), with $f>0$ in the sectors $P_1=(a_1a_2)$ and $P_2=(a_3a_4)$ and $f<0$ in $(a_2a_3)$ and $(a_4a_1)$. Let $A_i$ be the component of $\{f\ge0\}\setminus\operatorname{int}B$ that contains $\bar P_i\cap\partial B$, and $\Gamma_i$ the component of $\{f=0\}\setminus\operatorname{int}B$ that contains $a_i$ (components in the plane).
  * ES: $J_D=-1$ if $A_1\ne A_2$ and at least one of $A_1,A_2$ is contained in $D$; otherwise $J_D=0$.
  * LS: if $\Gamma_i\subset D$, then $\Gamma_i$ is an arc from $a_i$ to some $a_j$ with $j\not\equiv i\pmod2$. $J_D=-1$ if some $\Gamma_i\subset D$ joins $a_1,a_2$ or $a_3,a_4$; $J_D=1$ if some $\Gamma_i\subset D$ joins $a_2,a_3$ or $a_4,a_1$; $J_D=0$ if no $\Gamma_i$ is contained in $D$.

*Proof.* On $\bar D\setminus\operatorname{int}B$ the sets for $f\pm\eta$ are isotopic to those of $f$. As in the proof of Lemma 3(i), a component in the plane is contained in $D$ if and only if the corresponding component in $\bar D\setminus\operatorname{int}B$ does not meet $\partial D$; so the conditions $A_i\subset D$ and $\Gamma_i\subset D$ are stable. By the Morse lemma, $\{f-\eta\ge0\}\cap B$ has two components, one at $P_1$ and one at $P_2$, and $\{f+\eta\ge0\}\cap B$ is connected. Let $n_\pm$ be the number of components for $f\pm\eta$ that meet $B$ and are contained in $D$; then $J_D=n_+-n_-$. If $A_1=A_2$, then $n_-=n_+$. If $A_1\ne A_2$, then $n_-=\mathbf 1[A_1\subset D]+\mathbf 1[A_2\subset D]$ and $n_+=\mathbf 1[A_1\cup A_2\subset D]$. This gives the ES formula. For LS orient the level lines such that $f>0$ on the left. Then the arcs at $a_1,a_3$ leave $x_0$ and those at $a_2,a_4$ arrive at $x_0$, so $\Gamma_i$ joins an odd to an even index. In $B$ the set $\{f=\eta\}$ joins $a_1a_2$ and $a_3a_4$, and $\{f=-\eta\}$ joins $a_2a_3$ and $a_4a_1$. If the pairs that are joined in $D$ outside $B$ are $\{12\}$, $\{34\}$, or both, then $(n_-,n_+)=(1,0),(1,0),(2,1)$. If they are $\{23\}$, $\{41\}$, or both, then $(n_-,n_+)=(0,1),(0,1),(1,2)$. If there are none, it is $(0,0)$. ∎

**2.2. Infinite volume.** Let $f\in C^3(\mathbb R^2)$ have exactly one critical point $x_0$ with $f(x_0)=0$ in the whole plane, and let it be non-degenerate. Define $J_\infty(f)$ by the formulas in 2.1 with "contained in $D$" replaced by "bounded", and $J_\rho(f)$, $\rho>0$, with "contained in $D$" replaced by "contained in $B(x_0,\rho)$". Then $|J_\infty|\le1$, $J_\rho(f)\to J_\infty(f)$ as $\rho\to\infty$, and
$$|J_D(f)-J_\infty(f)|\le\Delta_\rho(f):=|J_\rho(f)-J_\infty(f)|\le1\qquad\text{if }B(x_0,\rho)\subset D .\tag{2.1}$$
Indeed $J_D,J_\rho\in\{0,J_\infty\}$, and $J_\rho=J_\infty\ne0$ implies $J_D=J_\infty$. The functionals $J_\infty,J_\rho$ do not change if $f$ is composed with an isometry of the plane. All these functionals are Borel functions of $f$: $J_D$ is the limit of $N(D,f+\frac1n)-N(D,f-\frac1n)$, which is locally constant on an open set, and $J_\infty$, $J_\rho$ are the limits of $J_{D'}$ along sequences of domains $D'$ that are finite unions of small squares and increase to $\mathbb R^2$, $B(x_0,\rho)$. Where a functional is not defined, we give it the value $0$.

## 3. The derivative of the smoothed count

In this section $D$ is a grid domain, $0<\kappa\le1$, $m\in C^\infty(\mathbb R^2)$ is deterministic, $X=m+\kappa g'$, $h\not\equiv0$ is a real analytic function on $\mathbb R^2$, and $X_u=X+uh$.

**Lemma 4.** Let $u_0>0$. Almost surely there are only finitely many pairs $(u,x)$ such that $u\in[0,u_0]$ and $x$ is a critical zero of $X_u$ on $\bar D$. They are non-degenerate, $h(x)\ne0$ and $0<u<u_0$ for all of them, and different pairs have different $u$.

*Proof.* We use Bulinskaya's argument: *let $T\subset\mathbb R^n$ be a set that is covered by at most $C\delta^{-\alpha}$ balls of radius $\delta$ centred in $T$, for all $\delta<1$, let $Y\colon T\to\mathbb R^k$ be a random field with Lipschitz paths, $k>\alpha$, and let the density of $Y(t)$ be bounded near $0$ uniformly in $t\in T$. Then almost surely $Y$ has no zero on $T$.* Indeed, $\mathbb P(\exists t:Y(t)=0,\ \mathrm{Lip}(Y)\le L)\le C\delta^{-\alpha}\cdot C(L\delta)^k\to0$.

Interior points. The vector $(X_u(x),\nabla X_u(x))$ has the covariance matrix $\kappa^2\operatorname{diag}(1,\frac12,\frac12)$. Given this vector, $\det\nabla^2X_u(x)=\text{const}-|\zeta|^2$, where $\zeta$ is a Gaussian vector in the plane with covariance $\frac{\kappa^2}8I$, by (1.2); so it has a bounded density. Hence $Y=(X_u,\nabla X_u,\det\nabla^2X_u)$ on $[0,u_0]\times\bar D$ has no zero ($\alpha=3$, $k=4$). The same holds for $Y=(X_u,\nabla X_u)$ on $[0,u_0]\times(\{h=0\}\cap\bar D)$ ($\alpha=2$, $k=3$; the zero set of $h$ in a compact set is a finite union of points and analytic arcs), on $\{0,u_0\}\times\bar D$ and on $[0,u_0]\times\partial D$ ($\alpha=2$, $k=3$).

Edges $e$. By the last remark the normal derivative is not $0$ at critical zeros on $e$. The vector $(g',\partial_eg',\partial_e^2g')$ is non-degenerate (the variance of $\partial_e^2g'$ given the others is $\frac38-\frac14$). So $(X_u,\partial_eX_u,\partial_e^2X_u)$ has no zero on $[0,u_0]\times\bar e$ ($\alpha=2$, $k=3$). $Y=(X_u,\partial_eX_u)$ has no zero on $\{0,u_0\}\times\bar e$ ($\alpha=1$, $k=2$). If $h$ is not identically $0$ on $e$, it has finitely many zeros on $\bar e$, and $Y$ has no zero at these points ($\alpha=1$, $k=2$). If $h=0$ on $e$, then $X_u=X_0$ on $e$, and there are no critical zeros on $e$ for any $u$.

Grid points $v$: $(X_u(v),\partial_iX_u(v))$ has no zero on $[0,u_0]$, and $X_0(v),X_{u_0}(v)\ne0$; if $h(v)=0$, then $X_u(v)=X_0(v)\ne0$.

Two critical zeros $x\ne y$ of strata $S,S'$ for the same $u$: for every $n$ the vector $(X_u(x),\nabla_SX_u(x),X_u(y),\nabla_{S'}X_u(y))$ on $\{(u,x,y):x\in\bar S,y\in\bar S',|x-y|\ge1/n\}$ has uniformly bounded densities by 1.2, $\alpha=1+\dim S+\dim S'$ and $k=\alpha+1$. So there are none.

Finiteness: a limit of critical zeros $(u_j,x_j)$ is a critical zero $(u,x)$, possibly of a smaller stratum. By non-degeneracy and $h(x)\ne0$ the map $(u,y)\mapsto(X_u(y),\nabla_SX_u(y))$ has an invertible derivative at $(u,x)$, where $S$ is the stratum of $x$, and there are no critical points of larger strata near $x$. So critical zeros are isolated. ∎

**Lemma 5 (weighted Kac–Rice formula).** For a stratum $S$ and a bounded Borel function $\Gamma$ of $(u,x,X)$,
$$\mathbb E'\sum\Gamma(u,x,X)=\int_0^{u_0}\!\!\int_S|h(x)|\;\mathbb E'\big[\Gamma(u,x,X)\,|\det\nabla_S^2X_u(x)|\;\big|\;X_u(x)=0,\nabla_SX_u(x)=0\big]\;p_{(X_u(x),\nabla_SX_u(x))}(0)\,dx\,du,$$
where the sum is over all pairs $(u,x)$ such that $0<u<u_0$ and $x\in S$ is a critical zero of $X_u$. Conditional expectations are those given by Gaussian regression. For a grid point $S=\{v\}$ the integral over $S$ is the value at $v$ and the determinant is $1$.

*Proof.* For $\dim S\ge1$ this is the formula for weighted roots of Azaïs and Wschebor (*Level Sets and Extrema of Random Processes and Fields*, 2009, Theorem 6.4) for the Gaussian field $Z(u,x)=(X_u(x),\nabla_SX_u(x))$ on the open set $(0,u_0)\times S$, which has the same dimension $1+\dim S$. It has smooth paths, $Z(u,x)$ is non-degenerate, and it has no degenerate zeros by Lemma 4. At a zero $\det Z'=h(x)\det\nabla_S^2X_u(x)$, because $\nabla_SX_u(x)=0$. The theorem is stated for bounded continuous $\Gamma$. Both sides are finite measures as functionals of $\Gamma$, so it holds for bounded Borel $\Gamma$. For a grid point $X_u(v)=X_0(v)+uh(v)$, and the formula is a change of variables. ∎

For a bounded Borel function $\Theta$ on $C^3(\mathbb R^2)$ put
$$\mathfrak q_S[\Theta](x;m)=\mathbb E'\big[\Theta(X)\,|\det\nabla_S^2X(x)|\;\big|\;X(x)=0,\nabla_SX(x)=0\big]\;p_{(X(x),\nabla_SX(x))}(0),\qquad X=m+\kappa g'.\tag{3.1}$$

**Proposition 6.** $\displaystyle\mathbb E'\big[N(D,X_{u_0})-N(D,X_0)\big]=\int_0^{u_0}\sum_S\int_Sh(x)\,\mathfrak q_S[J_D](x;m+uh)\,dx\,du.$

*Proof.* By Lemmas 3 and 4, almost surely $N(D,X_{u_0})-N(D,X_0)=\sum\operatorname{sgn}(h(x))J_D(X_u)$, where the sum is over all critical zeros. Apply Lemma 5. ∎

**Proposition 7.** Let $F=N(D,g-\ell)$, $s>0$ and $\kappa=\kappa_s$. Let $\mu_s$ be the random measure $e^{-s}\sum_S\mathfrak q_S[J_D](x;e^{-s}g-\ell)\,dx|_S$ on $\bar D$. Then $DP_sF=k_{\mu_s}$ almost surely.

*Proof.* Let $h\in H\setminus\{0\}$ and $\mathcal D(g)=\lambda_s\mathbb E'[F(e^{-s}g+\kappa g')\langle h,g'\rangle]$. By the Cameron–Martin formula for $g'$, $P_sF(g+uh)=\mathbb E'[F(e^{-s}g+\kappa g')\exp(u\lambda_s\langle h,g'\rangle-\frac12u^2\lambda_s^2\|h\|_H^2)]$ for all $u$ if $P_s(F^2)(g)<\infty$. So $u\mapsto P_sF(g+uh)$ is differentiable at $u=0$ with the derivative $\mathcal D(g)$, for almost every $g$. The laws of $g$ and $g+uh$ are equivalent. Hence for almost every $(g,u)$ the derivative at $u$ is $\mathcal D(g+uh)$. On the other hand, by Proposition 6 with $m=e^{-s}g-\ell$ and the direction $e^{-s}h$, $P_sF(g+u_0h)-P_sF(g)=\int_0^{u_0}\Lambda(g+uh)du$ with $\Lambda=\int h\,d\mu_s$. So $\mathcal D(g+uh)=\Lambda(g+uh)$ for almost every $(g,u)$, thus for some $u$ and almost every $g$, and again by equivalence of the laws $\mathcal D=\Lambda$ almost surely. With (1.5), $\langle DP_sF,h\rangle_H=\int h\,d\mu_s$ almost surely, for every $h\in H$. Take $h=e_k$ for all $k$ and use (1.1). The measure $\mu_s$ is almost surely finite by Lemma 8 below. ∎

## 4. Second moments of the pivotal measure

Let $\hat\mu_s\ge|\mu_s|$ be the measure defined like $\mu_s$ with $J_D$ replaced by the constant $2$. Let $\epsilon_s=1-e^{-4s}$ and $a(s)=e^{-2s}\epsilon_s^{-1/2}\log(4/\epsilon_s)$. Then $\int_0^\infty a(s)ds<\infty$.

**4.1. A two-point formula.** Let $X'=e^{-s}g-\ell+\kappa_sg'$, $X''=e^{-s}g-\ell+\kappa_sg''$. Then $X'+\ell$ and $X''+\ell$ are random plane waves with the cross-covariance $e^{-2s}K$. For $x,y\in S$ let $V'=(X'(x),\nabla_SX'(x))$, $V''=(X''(y),\nabla_SX''(y))$. For nonnegative $\Theta_1,\Theta_2$
$$\mathbb E\big[\mathfrak q_S[\Theta_1](x;e^{-s}g-\ell)\,\mathfrak q_S[\Theta_2](y;e^{-s}g-\ell)\big]=\mathbb E\big[\Theta_1(X')\Theta_2(X'')|\det\nabla_S^2X'(x)\det\nabla_S^2X''(y)|\,\big|\,V'=V''=0\big]\,p_{(V',V'')}(0).\tag{4.1}$$
Similarly, for $Y=g(y)$,
$$\mathbb E\big[\mathfrak q_S[\Theta](x;e^{-s}g-\ell)\,Y\big]=\mathbb E\big[\Theta(X')|\det\nabla_S^2X'(x)|\,Y\,\big|\,V'=0\big]\,p_{V'}(0).\tag{4.2}$$
*Proof.* Replace the conditions $V'=0$, $V''=0$ by $V'=v'$, $V''=v''$ on both sides. For almost every $(v',v'')$ the identities hold by the definition of conditional densities, since $g',g''$ are independent given $g$. For bounded continuous $\Theta_i$ (and truncated determinants) both sides are continuous in $(v',v'')$, because Gaussian regression depends continuously on the values. So they hold for all $(v',v'')$. The general case follows by the monotone class theorem and monotone convergence. ∎

**Lemma 8.** $\mathbb E[\hat\mu_s(Q)^2]\le C\,a(s)$ for all cells $Q$, all grid domains $D$ and all $s>0$.

*Proof.* At most nine strata meet $Q$. So it is enough to bound, for one stratum $S$ of dimension $d\in\{0,1,2\}$, the integral of (4.1) with $\Theta_i=1$ over $x,y\in S\cap Q$. Let $A=\operatorname{diag}(1,\frac12I_d)$ and $B=\operatorname{Cov}\big((g(x),\nabla_Sg(x)),(g(y),\nabla_Sg(y))\big)$, and let $\Sigma$ be the covariance matrix of $(V',V'')$. With $M=A-B^TA^{-1}B\succeq0$,
$$\det\Sigma=\det A\cdot\det\big(A-e^{-4s}B^TA^{-1}B\big)=\det A\cdot\det\big(\epsilon_sA+e^{-4s}M\big).$$
$M$ is the covariance matrix of $(g(y),\nabla_Sg(y))$ given $(g(x),\nabla_Sg(x))$. By (1.3) its gradient block satisfies $M_{\nabla\nabla}\succeq c_0|x-y|^2I_d$ (for $d=1$ the conditional variance does not increase if we condition on the full gradient). For a positive definite matrix the determinant is the product of the determinant of the gradient block and of the Schur complement of this block, and Schur complements are monotone. The Schur complement for $\epsilon_sA$ is $\epsilon_s$. So
$$\det\Sigma\ge c\,\epsilon_s\big(\epsilon_s+e^{-4s}|x-y|^2\big)^d\ge c'\epsilon_s\big(\epsilon_s+|x-y|^2\big)^d ,$$
where the last step is clear if $e^{-4s}\ge\frac12$, and otherwise $\epsilon_s\ge\frac12$ and $|x-y|\le2$.

The event $V'=V''=0$ means that the centred Gaussian vector $V=(V',V'')+(\ell,0,\ell,0)$ has the value $v=(\ell,0,\ell,0)$. Let $Q_v=v^T\Sigma^{-1}v$. Given $V=v$, every second derivative of $X'$ at $x$ and of $X''$ at $y$ is Gaussian with a variance at most $1$ and, by the Cauchy–Schwarz inequality, with a mean of absolute value at most $Q_v^{1/2}$. So the conditional expectation in (4.1) is at most $C(1+Q_v)^d$, and $p_{(V',V'')}(0)\le C(\det\Sigma)^{-1/2}e^{-Q_v/2}$. The product is at most $C(\det\Sigma)^{-1/2}$. Hence the integral is at most
$$C\epsilon_s^{-1/2}\int_{S\cap Q}\int_{S\cap Q}(\epsilon_s+|x-y|^2)^{-d/2}dxdy\le C\epsilon_s^{-1/2}\log(4/\epsilon_s).$$
Together with the factor $e^{-2s}$ from the definition of $\mu_s$ this is the assertion. ∎

**Corollary 9.** For all $R\ge1$ and $s>0$: $\mathbb E\|DP_sN(D_R,g-\ell)\|_H^2\le CR^3a(s)$. Hence $\operatorname{Var}N_\star(R,\ell)\le CR^3$ for every $\ell\in\mathbb R$.

*Proof.* Proposition 7, (1.1), Lemma 1, Lemma 8 and the number $O(R^2)$ of cells; then (1.4) and (1.6). ∎

## 5. The stationary pivotal density

For $s>0$ let $\Psi_s(x)=e^{-s}\,\mathfrak q_{\mathbb R^2}[J_\infty](x;e^{-s}g-\ell)$ with $\kappa=\kappa_s$. For $\ell\in\mathbb R$ let
$$p_\star(\ell)=\mathfrak q_{\mathbb R^2}[J_\infty](0;-\ell)\big|_{\kappa=1}=\tfrac1{\pi\sqrt{2\pi}}e^{-\ell^2/2}\;\mathbb E\big[J_\infty(G^\ell-\ell)\,|\det\nabla^2G^\ell(0)|\big],\tag{5.1}$$
where $G^\ell$ is the plane wave $g$ conditioned on $g(0)=\ell$, $\nabla g(0)=0$; explicitly $G^\ell=G^0+\ell J_0(|\cdot|)$ and $G^0=g-g(0)J_0(|\cdot|)+2\sum_jg_j(0)\,\partial_jJ_0(|\cdot|)$.

*$J_\infty$ is defined almost surely.* By (1.2), $\det\nabla^2G^\ell(0)=\frac{\ell^2}4-a^2-b^2\ne0$ almost surely. So $0$ is isolated. For every $n$ the vector $(G^\ell(y)-\ell,\nabla G^\ell(y))$, $\frac1n\le|y|\le n$, has uniformly bounded densities by 1.2, so it has no zero (Bulinskaya's argument with $\alpha=2$, $k=3$). So $0$ is the only critical point of $G^\ell$ with the value $\ell$. In the same way ($\alpha=1$, $k=2$ on edges, one condition at grid points) $G^\ell-\ell$ has no critical zeros on the boundary strata of a given translated grid domain that contains $0$. So $J_D$ is also defined almost surely. For the field $X'$ conditioned on $V'=0$, or on $V'=V''=0$ as in 4.1, the same is true, since these laws are absolutely continuous with respect to the law of $G^\ell-\ell$, translated by $x$: given $X'$, the vector $V''$ has a bounded density if $s>0$.

**Lemma 10.** (i) $\Psi_s$ is stationary: $\Psi_s(x)=\Psi_s(0)\circ\tau_x$ with $\tau_xg=g(\cdot+x)$. $\mathbb E\Psi_s(0)^2<\infty$ for every $s>0$.
(ii) The projection of $\Psi_s(0)$ to the first chaos is $e^{-2s}\,\ell\,p_\star(\ell)\,g(0)$.

*Proof.* (i) $J_\infty$ is invariant under translations. The second moment is bounded by the proof of Lemma 8 with $x=y$: it is at most $C\epsilon_s^{-3/2}$. (ii) The first chaos consists of the variables $\langle k,g\rangle$, $k\in H$. Let $\langle k,g\rangle$ be the projection. Since $J_\infty$, $|\det\nabla^2|$ and the law of $g'$ are invariant under rotations about $0$, so is $\Psi_s(0)$ as a function of $g$. So $k$ is rotation invariant, its density in $L^2(\sigma)$ is constant, and $\langle k,g\rangle=\alpha g(0)$ with $\alpha=\mathbb E[\Psi_s(0)g(0)]$. By (4.2) with $x=y=0$,
$$\alpha=e^{-s}\,\mathbb E\big[J_\infty(X')\,|\det\nabla^2X'(0)|\,g(0)\,\big|\,X'(0)=0,\nabla X'(0)=0\big]\,p_{V'}(0).$$
The pair $(g,X'+\ell)$ consists of two plane waves with the cross-covariance $e^{-s}K$, so $g=e^{-s}(X'+\ell)+\kappa_s\tilde g$ with a plane wave $\tilde g$ independent of $X'$. Given $X'$ with $X'(0)=0$, the conditional mean of $g(0)$ is $e^{-s}\ell$. Hence $\alpha=e^{-2s}\,\ell\,p_\star(\ell)$. ∎

**Lemma 11 (spectrum).** Let $u\in L^2$ be a function of $g$ whose projection to the first chaos is $0$, and let $u(x)=u\circ\tau_x$. Then
$$\lim_{R\to\infty}R^{-3}\int_{\mathbb S^1}\mathbb E\Big|\int_{D_R}u(x)e^{i\theta\cdot x}dx\Big|^2d\sigma(\theta)=0 .$$

*Proof.* The translations form a strongly continuous unitary group on $L^2$. Let $\rho_u$ be the spectral measure: $\mathbb E[u(x)u(y)]=\int e^{i\xi\cdot(x-y)}\rho_u(d\xi)$, a finite measure on $\mathbb R^2$. The integral in the lemma is $\int G_R\,d\rho_u$ with $G_R(\xi)=\int_{\mathbb S^1}|\widehat{\mathbf 1_{D_R}}(\theta+\xi)|^2d\sigma(\theta)$. Lemma 1 for the function $e^{i\xi\cdot x}\mathbf 1_{D_R}(x)$ gives $G_R(\xi)\le CR\cdot|D_R|\le CR^3$ for all $\xi$. If $|\xi|\ne1$, then $|\theta+\xi|\ge\big||\xi|-1\big|$ on $\mathbb S^1$, and by the divergence theorem $|\widehat{\mathbf 1_{D_R}}(\zeta)|\le|\partial D_R|/|\zeta|\le CR/|\zeta|$; so $G_R(\xi)=O(R^2)$. By dominated convergence the limit superior is at most $C\rho_u(\mathbb S^1)$.

It remains to show $\rho_u(\mathbb S^1)=0$. The chaoses are invariant under translations and orthogonal, so $\rho_u=\sum_q\rho_{u_q}$. For $q=0$ the measure is concentrated at $0$, and $u_1=0$. Let $q\ge2$. For finite linear combinations $Y$ of Wick products ${:}g(y_1)\cdots g(y_q){:}$ the function $x\mapsto\mathbb E[Y\circ\tau_x\,Y]$ is a finite linear combination of products $\prod_{j=1}^qK(x+z_j)$. These are Fourier transforms of measures that are absolutely continuous with respect to the convolution power $\sigma^{*q}$. Such $Y$ are dense in the $q$-th chaos, and $|\rho_Y(E)^{1/2}-\rho_{Y'}(E)^{1/2}|\le\|Y-Y'\|_{L^2}$ for Borel sets $E$. So $\rho_{u_q}\ll\sigma^{*q}$. Finally $\sigma^{*q}(\mathbb S^1)=\int\sigma(\mathbb S^1-w)\,\sigma^{*(q-1)}(dw)=0$, because two different unit circles have at most two common points and $\sigma^{*(q-1)}(\{0\})=0$ for $q\ge2$. ∎

## 6. Proof of (b) with the constant $c=\frac\ell2p_\star(\ell)$

Let $\ell\in\mathbb R$, $c=\frac\ell2p_\star(\ell)$ and $F_R=N(D_R,g-\ell)-c\int_{D_R}(g^2-1)dx$. By (1.6) it is enough to show $R^{-3}\operatorname{Var}F_R\to0$. Since $P_s(g(x)^2-1)=e^{-2s}(g(x)^2-1)$, Proposition 7 gives $DP_sF_R=k_{\mu_s}-2ce^{-2s}\int_{D_R}g(x)K(x-\cdot)dx$. Decompose
$$DP_sF_R=k_{\mu_s-\mu_s^\infty}+k_{\nu_s},\qquad\mu_s^\infty=\Psi_s(x)\mathbf 1_{D_R}(x)dx,\quad\nu_s=\big(\Psi_s(x)-2ce^{-2s}g(x)\big)\mathbf 1_{D_R}(x)dx .$$

*Fixed $s$, second term.* By Lemma 10(ii) and the choice of $c$, the projection of $u=\Psi_s(0)-2ce^{-2s}g(0)$ to the first chaos is $e^{-2s}(\ell p_\star(\ell)-2c)g(0)=0$. So $R^{-3}\mathbb E\|k_{\nu_s}\|_H^2\to0$ by (1.1) and Lemma 11.

*Fixed $s$, first term.* Let $\rho\ge2$. Consider a cell $Q\subset\bar D_R$. If the distance of $Q$ to $\partial D_R$ is less than $\rho$, we use $\mathbb E[|\mu_s-\mu_s^\infty|(Q)^2]\le Ca(s)$ (Lemma 8, whose proof covers $J_\infty$ as well). There are at most $C\rho^2R$ such cells. For the other cells $Q$ there are no boundary strata in $Q$, and $B(x,\rho)\subset D_R$ for $x\in Q$. So by (2.1), (4.1) and stationarity
$$\mathbb E\big[|\mu_s-\mu_s^\infty|(Q)^2\big]\le e^{-2s}\beta_\rho(s),\quad\beta_\rho(s)=\int_{[0,1]^2}\int_{[0,1]^2}\mathbb E\big[\Delta_\rho(X')|\det\nabla^2X'(x)\det\nabla^2X''(y)|\,\big|\,V'=V''=0\big]p_{(V',V'')}(0)dxdy .$$
Here $\Delta_\rho(X')\le1$, and $\Delta_\rho(X')\to0$ almost surely under the conditional law as $\rho\to\infty$ (Section 5 and 2.2). The integrand without $\Delta_\rho$ is integrable by the proof of Lemma 8. So $\beta_\rho(s)\to0$ as $\rho\to\infty$, for every $s>0$. By Lemma 1
$$R^{-3}\,\mathbb E\|k_{\mu_s-\mu_s^\infty}\|_H^2\le C\big(\rho^2R^{-1}a(s)+e^{-2s}\beta_\rho(s)\big).$$
Let $R\to\infty$ and then $\rho\to\infty$. So $R^{-3}\mathbb E\|DP_sF_R\|_H^2\to0$ for every $s>0$.

*Integration in $s$.* By Corollary 9 and Lemma 1, $R^{-3}\mathbb E\|DP_sF_R\|_H^2\le C(a(s)+e^{-4s})$ for all $R\ge1$, and the right side is integrable on $(0,\infty)$. By (1.4) and dominated convergence $R^{-3}\operatorname{Var}F_R\to0$. ∎

For $\ell=0$ the constant is $c=0$. So (b) is proved for $\ell=0$. For $\ell\ne0$ it remains to show $p_\star(\ell)=-\nu_\star'(\ell)$.

## 7. Proof of (a), and $\nu_\star'=-p_\star$ on $\mathbb R\setminus\{0\}$

**7.1. Integral formula.** For all $\ell_1<\ell_2$: $\nu_\star(\ell_2)-\nu_\star(\ell_1)=-\int_{\ell_1}^{\ell_2}p_\star(\ell)\,d\ell$.

*Proof.* Proposition 6 with $\kappa=1$, $m=-\ell_1$, $h=-1$ and $u_0=\ell_2-\ell_1$ gives
$$\mathbb EN(D_R,g-\ell_2)-\mathbb EN(D_R,g-\ell_1)=-\int_{\ell_1}^{\ell_2}\sum_S\int_S\mathfrak q_S[J_{D_R}](x;-\ell)dx\,d\ell .$$
The integrands are bounded. So the boundary strata contribute $O(R)$, and so do the points of $D_R$ at distance less than $\rho$ from $\partial D_R$, for fixed $\rho$. For the other points, (2.1) gives $|\mathfrak q[J_{D_R}](x;-\ell)-p_\star(\ell)|\le\mathfrak q[\Delta_\rho](0;-\ell)$, which tends to $0$ as $\rho\to\infty$, boundedly. Divide by $R^2|\Omega|$ and use (1.6). ∎

**7.2. Boundedness under the conditional law.** Let $\ell_0>0$. Almost surely, for every $a>0$ all components of $\{G^{\ell_0}\ge a\}$ are bounded.

*Proof.* For $(v,w)\in\mathbb R\times\mathbb R^2$ let $G^{v,w}=G^0+vJ_0(|\cdot|)-2\sum_jw_j\partial_jJ_0(|\cdot|)$; this is $g$ conditioned on $g(0)=v$, $\nabla g(0)=w$. By the known theorem and Fubini's theorem, for almost every $(v,w)$, almost surely all components of $\{G^{v,w}\ge a\}$ are bounded for all rational $a>0$. Choose such $(v_n,w_n)\to(\ell_0,0)$. Then $\|G^{v_n,w_n}-G^{\ell_0}\|_\infty\to0$. For $a>0$ and large $n$, $\{G^{\ell_0}\ge a\}\subset\{G^{v_n,w_n}\ge a'\}$ with some rational $a'\in(0,a)$. ∎

By the symmetry $g\mapsto-g$: for $\ell_0<0$, almost surely all components of $\{G^{\ell_0}\le-a\}$ are bounded for all $a>0$.

**7.3. The type of a saddle.** Let $f=G^\ell-\ell$ with $\ell\ne0$, and let $0$ be a saddle. If $\ell>0$, the component of $\{f\ge0\}=\{G^\ell\ge\ell\}$ that contains $0$ is bounded; if $\ell<0$, the component of $\{f\le0\}$ that contains $0$ is bounded. In both cases all four arcs $\Gamma_i$ of 2.1 are bounded. So the pairs that are joined are $\{12\},\{34\}$ (type U) or $\{23\},\{41\}$ (type L). Then
$$J_\infty^{LS}=-1,\ J_\infty^{ES}=-1\ \text{ for type U},\qquad J_\infty^{LS}=1,\ J_\infty^{ES}=0\ \text{ for type L}.$$
*Proof.* For LS this is the definition. For ES and type L, $\Gamma_1\subset\{f\ge0\}$ joins $a_4\in\bar P_2$ to $a_1\in\bar P_1$, so $A_1=A_2$. For type U let $\gamma$ be the Jordan curve formed by $\Gamma_1$ and the two arcs from $x_0$ to $a_1,a_2$. Near $x_0$ the sector $P_1$ lies on one side of $\gamma$ and $P_2$ on the other side. If $A_1=A_2$, there would be a path from $P_1\cap\partial B$ to $P_2\cap\partial B$ in $\{f>0\}\setminus\operatorname{int}B$, because this set is obtained from $\{f\ge0\}\setminus\operatorname{int}B$ by removing regular boundary curves. Such a path does not meet $\gamma$, a contradiction. So $A_1\ne A_2$, and for the same reason $A_1$ and $A_2$ lie on different closed sides of $\gamma$. One of the sides is bounded. ∎

**7.4. Continuity of $p_\star$ at $\ell_0\ne0$.** Put $f_\ell=G^\ell-\ell=G^0+\ell(J_0(|\cdot|)-1)$. Then $\|f_\ell-f_{\ell_0}\|_{C^3(\mathbb R^2)}\le C|\ell-\ell_0|$, and $0$ is a critical point of every $f_\ell$ with the value $0$. We show that almost surely $J_\infty(f_\ell)=J_\infty(f_{\ell_0})$ for all $\ell$ close to $\ell_0$. Since $|\det\nabla^2G^\ell(0)|\le C(1+\ell^2)(1+|\nabla^2G^0(0)|^2)$, dominated convergence in (5.1) then gives the continuity of $p_\star$ at $\ell_0$.

Almost surely $\det\nabla^2f_{\ell_0}(0)\ne0$, so the type of $0$ (maximum, minimum, saddle) is the same for $\ell$ close to $\ell_0$. This settles maxima and minima. Let $0$ be a saddle, and let first $\ell_0>0$. By 7.2 the component $\mathcal K$ of $\{f_{\ell_0}\ge-\ell_0/2\}=\{G^{\ell_0}\ge\ell_0/2\}$ that contains $0$ is compact. So there is a bounded open set $O\supset\mathcal K$ with $f_{\ell_0}<-\ell_0/2$ on $\partial O$. (Take a relatively open and closed subset of $\{f_{\ell_0}\ge-\ell_0/2\}$ that contains $\mathcal K$ and is bounded, and a small neighbourhood of it.) For $\ell$ close to $\ell_0$ we have $f_\ell<0$ on $\partial O$. So the sets $\Gamma_i$ for $f_\ell$ are contained in $O$. Let $B$ be a small disc around $0$ such that on every circle around $0$ in $B$ the function $f_{\ell_0}$ has exactly four zeros, all of them simple. The same holds for $f_\ell$ if $\ell$ is close to $\ell_0$, because $f_\ell$ and $\nabla f_\ell$ vanish at $0$ and the second and third derivatives are close. In $\bar O\setminus\operatorname{int}B$ the function $f_{\ell_0}$ has no critical point with the value $0$. So the isotopy in the proof of Lemma 3(i), in $\bar O\setminus\operatorname{int}B$ with the stratum $\partial B$, shows that the arcs $\Gamma_i$ of $f_\ell$ join the same pairs as those of $f_{\ell_0}$. By 7.3, $J_\infty(f_\ell)=J_\infty(f_{\ell_0})$. For $\ell_0<0$ use $\{f_{\ell_0}\le|\ell_0|/2\}$ in the same way. ∎

By 7.1 and 7.4, $\nu_\star$ is continuously differentiable on $\mathbb R\setminus\{0\}$ and $\nu_\star'=-p_\star$ there. This is (a), and it completes the proof of (b): $c=\frac\ell2p_\star(\ell)=-\frac\ell2\nu_\star'(\ell)=c_\star(\ell)$ for $\ell\ne0$. ∎

*Remark.* Let $d_{\max},d_{\min},d_U,d_L$ be the densities at level $\ell$ of maxima, minima and saddles of type U and L. For $\ell\ne0$ we have $\nu_{ES}'=-d_{\max}+d_U$ and $\nu_{LS}'=-d_{\max}+d_{\min}+d_U-d_L$.

## 8. Proofs of (c) and (d)

By (b), $R^{-3/2}\big(N_\star(R,\ell)-\mathbb EN_\star(R,\ell)\big)=c_\star(\ell)R^{-3/2}\mathcal E_R+o(1)$ in $L^2$. By Lemma 2 the variance of the right side converges to $4c_\star(\ell)^2\mathcal I(\Omega)$, which is $\mathcal I(\Omega)\ell^2\nu_\star'(\ell)^2$ for $\ell\ne0$ and $0$ for $\ell=0$. This is (c). For $\ell_1,\dots,\ell_m$ the vector in (d) is $(c_\star(\ell_i))_{i\le m}R^{-3/2}\mathcal E_R+o(1)$ in $L^2$. By Lemma 2 and Slutsky's theorem it converges in law to $2\sqrt{\mathcal I(\Omega)}(c_\star(\ell_i))_{i\le m}Z$. ∎

## 9. Checks

1. **A case with a known answer.** The proof of (b) uses only that the functional jumps by a bounded, isometry invariant amount when a critical value crosses the level. For the number of all critical points with $g\ge\ell$ the jump is $1$ at every critical point. So the analogue of (b) holds with $c=\frac\ell2p(\ell)$, where $p(\ell)=\frac1{4\pi\sqrt{2\pi}}(2e^{-\ell^2}+\ell^2-1)e^{-\ell^2/2}$ is the density of critical points at level $\ell$. For random spherical harmonics of degree $n$ (local scale $1/n$, $\operatorname{Var}\int_{\mathbb S^2}T^2\sim16\pi^2/n$) this predicts the variance $4\pi^2\ell^2p(\ell)^2n^3=\frac{n^3}{8\pi}\ell^2e^{-3\ell^2}\big(2+e^{\ell^2}(\ell^2-1)\big)^2$. This is exactly the constant of Cammarota, Marinucci and Wigman (J. Geom. Anal. 26 (2016), Theorem 1.2 and Remark 1.4). Script `check_formulas.py`, item 2.
2. **LS against ES.** For convex $\Omega$, almost surely $N_{LS}(R,\ell)[g]=N_{ES}(R,\ell)[g]+N_{ES}(R,-\ell)[-g]$, because every level curve in $R\Omega$ is the outer boundary of exactly one component of $\{g\ge\ell\}$ or $\{g\le\ell\}$. So $\nu_{LS}(\ell)=\nu_{ES}(\ell)+\nu_{ES}(-\ell)$, and (b) for ES gives (b) for LS with $c_{ES}(\ell)+c_{ES}(-\ell)=-\frac\ell2(\nu_{ES}'(\ell)-\nu_{ES}'(-\ell))=c_{LS}(\ell)$. This is consistent.
3. **Published variance formula.** With $t=e^{-2s}$, (1.4) and Proposition 7 give $\operatorname{Var}N=\int_0^1\iint K(x-y)\,\pi_t(dx,dy)\,dt$ with the signed two-point measure $\pi_t$ of pivotal points of two plane waves with cross-covariance $tK$. For boxes this is Theorem 2 of Beliaev, McAuley and Muirhead (Ann. Inst. H. Poincaré Probab. Statist. 61 (2025), arXiv:2303.07823), whose hypotheses contain the plane wave. So the step from the count to the pivotal measure has an independent published proof.
4. **Second route to (a).** Theorem 2.11 of Beliaev, McAuley and Muirhead (Electron. J. Probab. 25 (2020), no. 93) states that $\nu_{ES}$ and $\nu_{LS}$ are continuously differentiable on every interval of levels $\ell$ for which almost surely $0$ is not an "infinite four-arm saddle" of $G^\ell$, that is, a saddle at which two different components of $\{G^\ell>\ell\}$ and two different components of $\{G^\ell<\ell\}$ meet. Its hypotheses hold for the plane wave (stated there), and 7.3 excludes such saddles for $\ell\ne0$.
5. **Degenerate cases.** For $\ell=0$ we get $c=0$ whatever the value of $p_\star(0)$ is; only the factor $\ell$ matters. If $\ell\nu_\star'(\ell)=0$, the theorem says only $o(R^3)$. The statement is not void. At a level $\ell>0$ all extrema are maxima, since $\Delta g=-g$. By (1.2) and the formula in item 1, the densities of maxima and saddles at level $\ell>0$ are $\frac{e^{-\ell^2/2}}{4\pi\sqrt{2\pi}}(\ell^2-1+e^{-\ell^2})$ and $\frac{e^{-\ell^2/2}}{4\pi\sqrt{2\pi}}e^{-\ell^2}$. With the remark at the end of Section 7,
$$-\nu_\star'(\ell)\ge d_{\max}(\ell)-d_U(\ell)-d_L(\ell)=\frac{(\ell^2-1)e^{-\ell^2/2}}{4\pi\sqrt{2\pi}}>0\qquad(\ell>1).$$
So $\operatorname{Var}N_\star(R,\ell)$ has the exact order $R^3$ for all $\ell>1$, and for LS for all $|\ell|>1$. For ES, $-\nu_{ES}'(\ell)\le d_{\max}(\ell)$, so at $\ell=2$ the constant $c_{ES}(2)=-\nu_{ES}'(2)$ lies between $0.01289$ and $0.01297$.
6. **Constants.** $\mathcal I(\text{unit disc})=\frac83$ and $R^{-3}\operatorname{Var}\int_{R\Omega}(g^2-1)\to4\mathcal I(\Omega)$ were checked numerically (`check_formulas.py`, item 4), also the lower bound for $\det\Sigma$ in Lemma 8 (item 3).
7. **Simulation** (`simulate_bulk.py`, output `sim_R50.out`, `sim_R100.out`, `sim_R200.out`; illustration, no part of the proof). Squares of side $R=50,100,200$ with $2000$, $1200$, $500$ samples. The slope is that of the regression of the count (ES) on $\int(g^2-1)$; the residual is what remains after subtracting $c\int(g^2-1)$. Standard errors of the last digit in parentheses.

| $\ell$ | $c=-\frac\ell2\nu_{ES}'(\ell)$ | slope, $R=50$ | $R=100$ | $R=200$ | correlation, $R=200$ | $10^5\cdot$ residual variance$/R^3$ for $R=50,100,200$ |
|---|---|---|---|---|---|---|
| $0$ | $0$ | $0.0000(1)$ | $0.0001(1)$ | $0.0000(1)$ | $0.02$ | $5.2,\ 3.0,\ 1.5$ |
| $0.5$ | $-0.0053(1)$ | $-0.0050(2)$ | $-0.0050(2)$ | $-0.0051(2)$ | $-0.83$ | $11.4,\ 5.3,\ 2.3$ |
| $1$ | $0.0001(1)$ | $0.0002(2)$ | $0.0002(1)$ | $0.0002(2)$ | $0.07$ | $8.3,\ 3.9,\ 2.3$ |
| $1.5$ | $0.0100(2)$ | $0.0099(2)$ | $0.0099(2)$ | $0.0102(2)$ | $0.93$ | $10.0,\ 5.5,\ 2.8$ |
| $2$ | $0.0128(2)$ | $0.0130(1)$ | $0.0129(1)$ | $0.0128(1)$ | $0.97$ | $6.2,\ 3.2,\ 1.7$ |

   The slopes agree with $c$. The residual variance divided by $R^3$ is about halved when $R$ is doubled, also at $\ell=0$ and at $\ell=1$, where $\nu_{ES}'$ is close to $0$.

## 10. Sources and literature

The proofs were written before the literature was searched (first complete version 01:42 PT). Papers were found through arXiv queries; no text of this repository appeared. Between 01:53 and 01:58 PT a file `simulate_counts.txt`, which is not from this reconstruction, was in my code folder; I did not open it.

**Imported theorems, compared with the sources.**
* Azaïs and Wschebor, *Level Sets and Extrema of Random Processes and Fields* (2009), Theorems 6.2–6.4: hypotheses as used in 1.5 and Lemma 5 (Gaussian field from an open set of $\mathbb R^k$ to $\mathbb R^k$ with $C^1$ paths, non-degenerate at every point, almost surely no degenerate zero; bounded continuous weights; for second moments non-degenerate pairs).
* Muirhead, Rivera and Vanneuville, Theorem 1.3, first part (arXiv:2010.11770v3): in their notation $\{f\ge-\ell\}$ has bounded components for $\ell<0$; Example 1.4 there states that the plane wave satisfies the hypotheses.

**What was known** (as far as I could find; arXiv searches up to 22 December 2026).
* $\operatorname{Var}N_\star(R,\ell)\ge cR^3$ if $\ell\nu_\star'(\ell)\ne0$: Beliaev, McAuley and Muirhead, Prob. Math. Phys. 3 (2022).
* $\operatorname{Var}N_\star(R,\ell)\le CR^{7/2}$ at all levels: the same authors, Corollary 2 of arXiv:2303.07823. They expect the order $R^3$ at most levels and write that it is unclear whether a central limit theorem holds.
* That the second chaos of such functionals is given by the energy and disappears at level $0$ is well known for local functionals of random waves (nodal length, excursion area, critical points; Wigman; Marinucci and Rossi; Nourdin, Peccati and Rossi; Cammarota, Marinucci and Wigman; Gass, arXiv:2501.07356). For non-local functionals, including the number of components, Gass, Marinucci, Peccati, Pistolato and Stecconi (arXiv:2512.17076) prove that the second chaos vanishes for spherical harmonics that are normalized in $L^2$. They do not treat the variance of the number of components. McAuley and Muirhead (arXiv:2501.14707) prove limit theorems with a similar dependence on the level for the clusters of the lattice Gaussian free field.

**Verdict on novelty.** (a) is a short consequence of published results (check 4). I found no source for (b), (c), (d) for the plane wave. They improve the exponent $\frac72$ to the exact asymptotics.
