Curated by Paata Ivanisvili

# N010: a characterization of the operator measures that embed analytic vector functions

Problem: N010 (Nazarov--Treil--Volberg 1997, §4, item 4: "How can one characterize measures, which provide an embedding for analytic vector valued functions only?"). Role: constructor A, eighteenth pass. Started 22:05 PT, report complete 23:10 PT, 21 December 2026.

**Status: PROVED (constructor's claim; not yet audited).** For an arbitrary positive operator measure $\mu$ on the disc, with values in $B(H)$ and $\dim H\le\infty$, we prove two necessary and sufficient conditions for the analytic Carleson embedding $\int(d\mu f,f)\le C\|f\|^2_{H^2(H)}$, with constants that do not depend on $\dim H$.

1. *(Bounded analytic functions.)* $\mu$ embeds $H^2(H)$ if and only if there is a bounded analytic operator function $\Psi$ with $\mu(D(z))\le(1-|z|^2)^3\Psi'(z)^*\Psi'(z)$ for all $z\in\mathbb D$, where $D(z)$ is the hyperbolic disc of a fixed size about $z$. So, up to local averaging, the embedding measures are exactly the measures dominated by $\Psi'^*\Psi'(1-|z|^2)dA$, $\Psi\in H^\infty$. That these measures embed $H^2(H)$ is an easy known observation (Leibniz rule); the converse is the new point.
2. *(Curvature or Riccati condition, lead L3.)* $\mu$ embeds $H^2(H)$ if and only if there is a bounded self-adjoint function $\varphi$ with $\partial\bar\partial\varphi\ge(\partial\varphi)^*(\partial\varphi)+c\,m_\mu$, $m_\mu(z)=(1-|z|^2)^{-3}\mu(D(z))$. Without the quadratic term this inequality is equivalent to the finiteness of the Carleson intensity, which is not sufficient in infinite dimension. An explicit solution is given in terms of a reproducing kernel (Theorem 3).
3. The embedding for analytic functions is equivalent to the embedding for all $H$-valued conformal martingales. This answers the question in lead L3: yes.

*Not claimed:* a test on a small family of functions or a packing condition on $\mu$ (the conditions are of the type "there is a function $\Psi$, or $\varphi$, with a pointwise property"); anything on bounded Hankel operators themselves; explicit constants.

## 1. Claims (self-contained)

**Notation.** $\mathbb D$, $\mathbb T$; $m$ = normalized arc length on $\mathbb T$; $dA=\frac1\pi dxdy$; $\partial=\frac12(\partial_x-i\partial_y)$, $\bar\partial=\frac12(\partial_x+i\partial_y)$, $\partial\bar\partial=\frac14\Delta$. $\rho(z,w)=|z-w|/|1-\bar wz|$, $D_r(z)=\{w\in\mathbb D:\rho(z,w)<r\}$, $D(z)=D_{1/2}(z)$. $H$ is a complex Hilbert space, $(\cdot,\cdot)$ is linear in the first variable. $H^2(H)$ is the Hardy space, $\|\sum z^kx_k\|^2=\sum\|x_k\|^2$. "Absolute constant" means independent of everything, in particular of $\dim H$; $C$ denotes absolute constants that may change from line to line, $C_r$ constants depending only on $r$.

A *positive operator measure* $\mu$ on $\mathbb D$ assigns to every Borel set $E$ with compact closure in $\mathbb D$ a bounded operator $\mu(E)\ge0$ on $H$ such that $E\mapsto\mu_{x,y}(E)=(\mu(E)x,y)$ is a complex Borel measure on every compact subset of $\mathbb D$, for all $x,y\in H$. For a polynomial $f=\sum_{k\le N}z^kx_k$, $\int_{\mathbb D}(d\mu f,f):=\lim_{r\to1}\sum_{j,k}\int_{|z|<r}z^j\bar z^kd\mu_{x_j,x_k}\in[0,\infty]$. Put $m_\mu(z)=(1-|z|^2)^{-3}\mu(D(z))$.

*Conformal martingales:* $B$ is a complex Brownian motion with $B_0=0$ (independent standard real and imaginary parts) with respect to a filtration satisfying the usual conditions, $\tau$ its exit time from $\mathbb D$, $F_t=x+\int_0^{t\wedge\tau}G_sdB_s$ with $x\in H$ and $G$ progressively measurable, $H$-valued, $E\int_0^\tau\|G_t\|^2dt<\infty$ ($H$ separable). $\mathcal M(H)$ is the class of all such pairs $(B,F)$.

> **Theorem 1.** Let $H$ be a separable Hilbert space, $\dim H\le\infty$, $\mu$ a positive operator measure on $\mathbb D$ with values in $B(H)$. The following are equivalent.
> (a) $\int_{\mathbb D}(d\mu f,f)\le C_a\|f\|^2$ for all polynomials $f$ with coefficients in $H$.
> (b) There are a Hilbert space $H'$ and a bounded analytic $\Psi:\mathbb D\to B(H,H')$ with $\mu(D(z))\le(1-|z|^2)^3\,\Psi'(z)^*\Psi'(z)$ for every $z\in\mathbb D$.
> (c) There are $c>0$ and a bounded $\varphi:\mathbb D\to B(H)$ of class $C^2$ (operator norm) with self-adjoint values and $\partial\bar\partial\varphi\ge(\partial\varphi)^*(\partial\varphi)+c\,m_\mu$ on $\mathbb D$.
> (d) $E\int_0^\tau(m_\mu(B_t)F_t,F_t)dt\le C_dE\|F_\tau\|^2$ for all $(B,F)\in\mathcal M(H)$.
> With the best constants $C_a,C_d$, with $C_b=\inf\sup_{\mathbb D}\|\Psi\|^2$ over $\Psi$ in (b), and with $C_c=\inf1/c$ over the pairs $(\varphi,c)$ in (c) with $0\le\varphi\le I$, any two of $C_a,C_b,C_c,C_d$ are comparable with absolute constants.

> **Theorem 2 (discrete measures, constant 1).** Let $z_1,z_2,\dots$ be a finite or infinite sequence of distinct points of $\mathbb D$, $A_j\in B(H)$, $A_j\ge0$. If $\sum_j(1-|z_j|^2)(A_jf(z_j),f(z_j))\le\|f\|^2$ for all polynomials $f$ with coefficients in $H$, then there are a Hilbert space $H'$ and an analytic $\Psi:\mathbb D\to B(H,H')$ with $\|\Psi(z)\|\le1$ on $\mathbb D$ and $A_j\le(1-|z_j|^2)^2\Psi'(z_j)^*\Psi'(z_j)$ for every $j$.

> **Theorem 3 (explicit solution of (c)).** Let $\mu$ satisfy (a), $M(z)=(1-|z|^2)^{-3}\mu(D_{7/8}(z))$. There is $\lambda>0$ with $\lambda\int(Mf,f)(1-|z|^2)dA\le\frac12\|f\|^2$ for all $f\in H^2(H)$ (one can take $\lambda=c/C_a$, $c$ absolute, if $C_a>0$). For every such $\lambda$ the operators $Q(z)$ given by
> $$(Q(z)x,x)=\frac1{1-|z|^2}\inf\Bigl\{\|f\|^2-\lambda\int_{\mathbb D}(Mf,f)(1-|w|^2)dA:\ f\in H^2(H),\ f(z)=x\Bigr\}$$
> satisfy $\frac12\le Q\le1$, $Q$ is real-analytic, and $\partial\bar\partial Q-(\bar\partial Q)Q^{-1}(\partial Q)\ge c_0\lambda\,m_\mu$ with an absolute constant $c_0>0$.

> **Corollary 4.** (i) The embedding for antianalytic polynomials $\sum\bar z^kx_k$ holds iff $\mu(D(z))\le(1-|z|^2)^3(\bar\partial\Psi)^*(\bar\partial\Psi)$ for a bounded antianalytic $\Psi:\mathbb D\to B(H,H')$, iff there are $c>0$ and a bounded self-adjoint $\varphi\in C^2$ with $\partial\bar\partial\varphi\ge(\partial\varphi)(\partial\varphi)^*+c\,m_\mu$. (ii) The embedding for harmonic polynomials holds iff both (b) and the condition in (i) hold.

> **Corollary 5.** Let $\Gamma_\phi f=\sum_n(\sum_m\hat\phi(m+n)\hat f(m))z^n$, $D^\alpha f=\sum(1+n)^\alpha\hat f(n)z^n$, $\phi:\mathbb D\to B(H)$ analytic, $H$ separable, $\alpha>0$. Then $D^\alpha\Gamma_\phi$ is bounded on $H^2(H)$ iff there is a bounded analytic $\Psi:\mathbb D\to B(H,H')$ with $\|(D^{1+\alpha}\phi)(\bar z)x\|\le\|\Psi'(z)x\|$ for all $x\in H$, $z\in\mathbb D$.

> **Proposition 6 (comparison).** $\mu$ has finite Carleson intensity, i.e. $\sup_{a\in\mathbb D,\|x\|=1}\int\frac{1-|a|^2}{|1-\bar aw|^2}d\mu_{x,x}(w)<\infty$, iff there is a bounded self-adjoint $\varphi\in C^2$ with $\partial\bar\partial\varphi\ge m_\mu$.

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| C1 | Theorem 1, (a)⟺(b)⟺(c)⟺(d), constants comparable | [proved], §§4--8 |
| C2 | Theorem 2 | [proved], §6 |
| C3 | Theorem 3 (independent second proof of (a)⟹(c)) | [proved], §9 |
| C4 | Corollary 4 | [proved], §10 |
| C5 | Corollary 5 | [proved], given Theorem 1.4 of Rydhe (GAFA 2017), §10 |
| C6 | Proposition 6 | [proved], §11; known in substance |
| C7 | Numerical checks: the curvature identity (9.6); Theorem 2 by semidefinite programming; Theorem 1 (a)⟹(b) at clustered points (`code_A/`) | [numerical] |

**The idea in a few lines.** *Sufficiency of (b):* $\Psi'f=(\Psi f)'-\Psi f'$, and $\int\|g'\|^2(1-|z|^2)dA\le\|g\|^2$ on $H^2$. *Necessity:* the set of measures dominated by some $\Psi'^*\Psi'$, $\|\Psi\|_\infty\le1$, is convex, because contractive functions can be put in a column. So one separates by a "dual measure" $\Lambda$ with values in the trace class. The bound $\sup_\Psi\int\operatorname{tr}(\Psi'd\Lambda\Psi'^*)\le1$ is a bound for a map from $H^\infty$ with column norm to $L^2$; by a Hahn--Banach (Pietsch) argument it is given by a state: $\int\psi'd\Lambda\psi'^*\le\int_{\mathbb T}\psi W\psi^*$ for row functions $\psi$, with a matrix weight $W\ge0$, $\int\operatorname{tr}W\le1$. Factor $W=GG^*$ with $G$ analytic (Szegő, Wiener--Masani) and put $\psi=\upsilon G^{-1}$: the Leibniz rule, used once more, shows that $\Lambda$ is dominated by $(1-|z|^2)^3GG^*$, and $GG^*$ is a sum of squares of analytic vector functions, to which the embedding can be applied.

## 3. Preliminaries

**3.1. Pseudo-hyperbolic discs.** $\phi_a(\zeta)=\frac{a+\zeta}{1+\bar a\zeta}$, $b_a(z)=\frac{z-a}{1-\bar az}=\phi_a^{-1}(z)$, so $\rho(z,a)=|b_a(z)|$ and $D_r(a)=\phi_a(\{|\zeta|<r\})$.

(G1) $\rho(x,z)\le\frac{\rho(x,y)+\rho(y,z)}{1+\rho(x,y)\rho(y,z)}$. Hence $D_s(a)\subset D_t(z)$ if $\rho(z,a)\le r$ and $t\ge\frac{r+s}{1+rs}$.

(G2) $|b_a'(z)|=\frac{1-|a|^2}{|1-\bar az|^2}$ and $|b_a'(z)|(1-|z|^2)=1-|b_a(z)|^2$. If $\rho(z,a)\le r$, then $\frac{1-r}{1+r}\le\frac{1-|z|^2}{1-|a|^2}\le\frac{1+r}{1-r}$ (for $z=\phi_a(\zeta)$ the quotient is $(1-|\zeta|^2)/|1+\bar a\zeta|^2$).

(G3) $d\lambda(z)=(1-|z|^2)^{-2}dA(z)$ is invariant under the maps $\phi_a$, and $\lambda(D_r(a))=r^2/(1-r^2)$.

(G4) Let $\{a_j\}$ be a maximal subset of $\mathbb D$ with $\rho(a_i,a_j)\ge\frac18$ for $i\ne j$ (it is countable). The discs $D_{1/8}(a_j)$ cover $\mathbb D$ by maximality. The discs $D_{1/17}(a_j)$ are pairwise disjoint by (G1), since $\frac{2/17}{1+1/289}<\frac18$. By (G1) and (G3), for every $r<1$ each point of $\mathbb D$ lies in at most $N(r)<\infty$ of the discs $D_r(a_j)$, where $N(r)$ depends only on $r$. Let $\Delta_j=D_{1/8}(a_j)\setminus\bigcup_{i<j}D_{1/8}(a_i)$; these Borel sets form a partition of $\mathbb D$.

(G5) $k_a(z)=\frac{(1-|a|^2)^{1/2}}{1-\bar az}$ has norm 1 in $H^2$, and $|k_a(z)|^2=|b_a'(z)|$.

**3.2. Littlewood--Paley.** For $f=\sum z^kx_k\in H^2(H)$, $\int_{\mathbb D}\|f'\|^2(1-|z|^2)dA=\sum_{k\ge1}\frac k{k+1}\|x_k\|^2\le\|f\|^2$.

**3.3. Integrals.** Let $V\subset H$ be finite-dimensional, $P_V$ the orthogonal projection. On a compact set the matrix measure $P_V\mu|_V$ has a density with respect to its trace: $P_Vd\mu|_V=T_Vd\tau_V$, $T_V\ge0$. For a bounded Borel function $u$ with values in $V$ and a Borel set $E$ with compact closure put $\int_E(d\mu u,u)=\int_E(T_Vu,u)d\tau_V$. This does not depend on $V$, agrees with the definition of §1 for polynomials, and $u\mapsto(\int_E(d\mu u,u))^{1/2}$ is a seminorm. For a scalar bounded Borel function $g$ we have $\int_E(d\mu\,gu,gu)\le\sup_E|g|^2\int_E(d\mu u,u)$, and $\int_E(d\mu x,x)=(\mu(E)x,x)$ for constant $x$.

For $0<r<1$ put $m^{(r)}(z)=(1-|z|^2)^{-3}\mu(D_r(z))$; so $m_\mu=m^{(1/2)}$. The functions $z\mapsto(\mu(D_r(z))x,x)$ are lower semicontinuous (Fatou's lemma: if $\rho(z,w)<r$ and $z_k\to z$, then $\rho(z_k,w)<r$ for large $k$), hence Borel. If $f\in H^2(H)$, $\int_{\mathbb D}(m^{(r)}f,f)(1-|z|^2)dA$ makes sense in $[0,\infty]$.

**Lemma 1.** Let $a\in\mathbb D$, let $f$ be analytic in $\mathbb D$ with values in a finite-dimensional subspace of $H$, and $f(\phi_a(\zeta))=\sum_{k\ge0}\zeta^kx_k$.
(i) $\int_{D_r(a)}\|f'\|^2dA=\sum_{k\ge1}k\,r^{2k}\|x_k\|^2$ for $0<r<1$.
(ii) If $N\ge0$ is a bounded operator, then $\int_{D_r(a)}(Nf,f)d\lambda\le(1-r^2)^{-2}\sum_kr^{2k}(Nx_k,x_k)$ for $0<r<1$, and $\int_{D_{1/4}(a)}(Nf,f)d\lambda\ge\sum_k\frac{4^{-2k-2}}{k+1}(Nx_k,x_k)$.
(iii) If $E\subset D_{1/8}(a)$ is a Borel set and $N=\mu(E)$, then
$$\int_E(d\mu f,f)\le\Bigl(\sum_k8^{-k}(Nx_k,x_k)^{1/2}\Bigr)^2\le30\int_{D_{1/4}(a)}(Nf,f)\,d\lambda .$$
*Proof.* (i) The integral is conformally invariant and $\int_{|\zeta|<r}|\zeta|^{2k-2}dA=r^{2k}/k$. (ii) By (G3) the integral equals $\int_{|\zeta|<r}(Nf\circ\phi_a,f\circ\phi_a)(1-|\zeta|^2)^{-2}dA$; bound the weight by $(1-r^2)^{-2}$, resp. from below by 1, and use $\int_{|\zeta|<r}|\zeta|^{2k}dA=r^{2k+2}/(k+1)$ and orthogonality of the powers. (iii) On $E$, $f=\sum b_a^kx_k$ with $|b_a|<\frac18$; the first inequality is the triangle inequality for the seminorm of 3.3. By Cauchy--Schwarz the square is at most $\sum_k8^{-2k}4^{2k+2}(k+1)\cdot\sum_k\frac{4^{-2k-2}}{k+1}(Nx_k,x_k)$; the first sum is $16\sum(k+1)4^{-k}=256/9<30$, the second is bounded by (ii). ∎

## 4. Local averages do not change the embedding

**Lemma 2.** (i) $\int_{\mathbb D}(d\mu f,f)\le C\int_{\mathbb D}(m_\mu f,f)(1-|z|^2)dA$ for every polynomial $f$ and every $\mu$.
(ii) Let $\mu$ satisfy (a) and $0<r<1$. Then $\|\mu(D_r(a))\|\le(1-r)^{-2}C_a(1-|a|^2)$ for all $a\in\mathbb D$, and $\int_{\mathbb D}(m^{(r)}f,f)(1-|z|^2)dA\le C_rC_a\|f\|^2$ for all $f\in H^2(H)$.

*Proof.* (i) By Lemma 1 (iii) with $E=\Delta_j$, $\int(d\mu f,f)=\sum_j\int_{\Delta_j}(d\mu f,f)\le30\sum_j\int_{D_{1/4}(a_j)}(\mu(\Delta_j)f,f)d\lambda$. If $\rho(z,a_j)<\frac14$, then $\Delta_j\subset D_{1/8}(a_j)\subset D_{1/2}(z)$ by (G1), so $\mu(\Delta_j)\le\mu(D(z))$. By (G4) the sum is at most $30N(\frac14)\int(\mu(D(z))f(z),f(z))d\lambda(z)$, and $\mu(D(z))d\lambda=m_\mu(z)(1-|z|^2)dA$.

(ii) The Taylor polynomials of $k_a$ converge to $k_a$ uniformly on $\overline{\mathbb D}$; so (a) gives $\int_E|k_a|^2d\mu_{x,x}\le C_a\|x\|^2$ for all $E$ with compact closure. On $D_r(a)$, by (G5) and (G2), $|k_a(z)|^2=\frac{1-|b_a(z)|^2}{1-|z|^2}\ge(1-r^2)\frac{1-r}{1+r}\frac1{1-|a|^2}=\frac{(1-r)^2}{1-|a|^2}$. This is the first claim.

For the second claim let $f$ be a polynomial. Since $m^{(r)}$ increases with $r$, we may assume $r\ge\frac12$. Put $s=\frac{r+1/8}{1+r/8}$, so $\frac12<s<1$, and $N_j=\mu(\Delta_j)$. If $\Delta_j$ meets $D_r(z)$, then $\rho(z,a_j)<s$. Hence $\mu(D_r(z))\le\sum_{j:\rho(z,a_j)<s}N_j$, and with $f\circ\phi_{a_j}=\sum_k\zeta^kx_k^{(j)}$ and Lemma 1 (ii),
$$\int(m^{(r)}f,f)(1-|z|^2)dA=\int(\mu(D_r(z))f,f)d\lambda\le\sum_j\int_{D_s(a_j)}(N_jf,f)d\lambda\le(1-s^2)^{-2}\sum_j\sum_{k\ge0}s^{2k}(N_jx^{(j)}_k,x^{(j)}_k).$$
*Terms with $k\ge1$.* By Lemma 1 (i), $\sum_{k\ge1}s^{2k}(N_jx_k^{(j)},x_k^{(j)})\le\|N_j\|\int_{D_s(a_j)}\|f'\|^2dA$, and $\|N_j\|\le2C_a(1-|a_j|^2)\le2C_a\frac{1+s}{1-s}(1-|z|^2)$ for $z\in D_s(a_j)$. Summing over $j$ with (G4) and 3.2 we get at most $C_rC_a\int\|f'\|^2(1-|z|^2)dA\le C_rC_a\|f\|^2$.
*Terms with $k=0$.* By the triangle inequality for the seminorm on $\Delta_j$,
$$(N_jx_0^{(j)},x_0^{(j)})^{1/2}\le\Bigl(\int_{\Delta_j}(d\mu f,f)\Bigr)^{1/2}+\sum_{k\ge1}8^{-k}(N_jx_k^{(j)},x_k^{(j)})^{1/2},$$
and the square of the last sum is at most $\|N_j\|\sum_{k\ge1}8^{-k}\|x_k^{(j)}\|^2\le\|N_j\|\int_{D_s(a_j)}\|f'\|^2dA$, because $\sum_{k\ge1}8^{-k}<1$ and $8^{-k}\le s^{2k}$. So $\sum_j(N_jx_0^{(j)},x_0^{(j)})\le2\int(d\mu f,f)+C_rC_a\|f\|^2\le C_rC_a\|f\|^2$.
For $f\in H^2(H)$ apply the result to the partial sums of the Taylor series, which converge pointwise, and use Fatou's lemma. ∎

## 5. Duality

In §§5--7 let first $\dim H=n<\infty$, $H=\mathbb C^n$ (columns), $B(H)=M_n$. Rows are elements of $\mathbb C^{1\times n}$; for a row $y$, $yy^*=\|y\|^2$. A *contractive polynomial* is a polynomial $\Psi$ with values in $M_{m,n}$, for some $m\ge1$, with $\|\Psi(z)\|\le1$ on $\mathbb D$. Let $w_1,\dots,w_N\in\mathbb D$ be distinct and $\Lambda_1,\dots,\Lambda_N\in M_n$, $\Lambda_i\ge0$. Consider the property

(P) $\sum_i\operatorname{tr}\bigl(\Psi'(w_i)\Lambda_i\Psi'(w_i)^*\bigr)\le1$ for all contractive polynomials $\Psi$ (all $m$).

**Lemma 3.** Let $B_1,\dots,B_N\in M_n$, $B_i\ge0$, be such that $\sum_i\operatorname{tr}(B_i\Lambda_i)\le1$ for every family $(\Lambda_i)$ with (P). Then for every $\eta>0$ there is a contractive polynomial $\Psi$ with $\Psi'(w_i)^*\Psi'(w_i)\ge B_i-\eta I$ for $i=1,\dots,N$.

*Proof.* Let $\mathcal K$ be the set of all $(X_i)\in(M_n^{sa})^N$ for which there is a contractive polynomial $\Psi$ with $X_i\le\Psi'(w_i)^*\Psi'(w_i)$ for all $i$. $\mathcal K$ is convex: if $\Psi_1,\Psi_2$ belong to $(X_i^1)$, $(X_i^2)$ and $0\le t\le1$, then the column $\Psi=\binom{\sqrt t\,\Psi_1}{\sqrt{1-t}\,\Psi_2}$ satisfies $\Psi^*\Psi=t\Psi_1^*\Psi_1+(1-t)\Psi_2^*\Psi_2\le I$ and $\Psi'^*\Psi'=t\Psi_1'^*\Psi_1'+(1-t)\Psi_2'^*\Psi_2'$. Suppose that $(B_i)\notin\overline{\mathcal K}$. Then there are $\Lambda_i\in M_n^{sa}$ with $\sigma:=\sup_{\mathcal K}\sum\operatorname{tr}(X_i\Lambda_i)<\sum\operatorname{tr}(B_i\Lambda_i)$. Since each $X_i$ may be replaced by $X_i-Y$, $Y\ge0$, all $\Lambda_i$ are $\ge0$. They are not all zero, and $\Psi=zI$ gives $\sigma\ge\sum\operatorname{tr}\Lambda_i>0$. Dividing by $\sigma$ we may assume $\sigma=1$; then (P) holds, so $\sum\operatorname{tr}(B_i\Lambda_i)\le1=\sigma$, a contradiction. So $(B_i)\in\overline{\mathcal K}$. ∎

**Lemma 4.** Let $(\Lambda_i)$ satisfy (P), and let $\epsilon>0$. Then there is $G\in H^2(M_n)$ such that $G(z)$ is invertible for every $z\in\mathbb D$, $G^{-1}\in H^\infty(M_n)$, $\int_{\mathbb T}\operatorname{tr}(GG^*)dm\le1+n\epsilon$, and
$$\sum_i\psi'(w_i)\Lambda_i\psi'(w_i)^*\le\int_{\mathbb T}\|\upsilon\|^2dm,\qquad\psi=\upsilon G^{-1},\tag{5.1}$$
for every bounded analytic function $\upsilon$ with values in $\mathbb C^{1\times n}$.

*Proof.* *Step 1 (a state).* Let $\mathcal S$ be the set of positive $M_n$-valued Borel measures $S$ on $\mathbb T$ with $\operatorname{tr}S(\mathbb T)=1$; it is convex and weak* compact. For a polynomial $\Psi$ with values in $M_{m,n}$ let
$$h_\Psi(S)=\int_{\mathbb T}\operatorname{tr}(\Psi\,dS\,\Psi^*)-\sum_i\operatorname{tr}(\Psi'(w_i)\Lambda_i\Psi'(w_i)^*),\qquad S\in\mathcal S .$$
This is a continuous affine function on $\mathcal S$. Since $\max_{S\in\mathcal S}\int\operatorname{tr}(\Psi^*\Psi dS)=\max_{\mathbb T}\|\Psi\|^2$ (take $S=xx^*\delta_\zeta$), (P) and homogeneity give $\max_{\mathcal S}h_\Psi\ge0$. The functions $h_\Psi$ form a convex cone: $h_{\Psi_1}+h_{\Psi_2}=h_\Psi$ for the column $\Psi=\binom{\Psi_1}{\Psi_2}$, and $th_\Psi=h_{\sqrt t\Psi}$. This cone does not meet the open convex cone of the strictly negative functions in $C(\mathcal S)$. By the Hahn--Banach theorem there is a nonzero measure $\nu$ on $\mathcal S$ with $\int h\,d\nu\le0$ for all $h<0$ and $\int h_\Psi d\nu\ge0$ for all $\Psi$. So $\nu\ge0$, and we may assume $\nu(\mathcal S)=1$. Let $S_0\in\mathcal S$ be the barycentre of $\nu$. Then $h_\Psi(S_0)=\int h_\Psi d\nu\ge0$ for all $\Psi$. With $m=1$:
$$\sum_i\psi'(w_i)\Lambda_i\psi'(w_i)^*\le\int_{\mathbb T}\psi\,dS_0\,\psi^*\tag{5.2}$$
for all polynomials $\psi$ with values in $\mathbb C^{1\times n}$, and, by uniform approximation, for all $\psi$ in the disc algebra $A(\mathbb D)$ with values in $\mathbb C^{1\times n}$.

*Step 2 (the singular part).* Let $dS_0=W\,dm+dS_s$, $S_s$ singular, carried by a Borel set $E$ with $m(E)=0$. Choose compact sets $E_l\subset E$ with $\operatorname{tr}S_s(E\setminus E_l)\to0$. By Fatou's theorem there are $p_l\in A(\mathbb D)$ with $p_l=1$ on $E_l$ and $|p_l|<1$ on $\overline{\mathbb D}\setminus E_l$. Apply (5.2) to $(1-p_l^k)\psi$ and let $k\to\infty$. In $\mathbb D$, $1-p_l^k\to1$ locally uniformly, so the left side tends to the left side of (5.2). On $\mathbb T$, $|1-p_l^k|\le2$, $1-p_l^k=0$ on $E_l$ and $\to1$ off $E_l$; by dominated convergence the right side tends to $\int_{\mathbb T\setminus E_l}\psi\,dS_0\psi^*$. Then let $l\to\infty$:
$$\sum_i\psi'(w_i)\Lambda_i\psi'(w_i)^*\le\int_{\mathbb T}\psi W\psi^*dm .\tag{5.3}$$
This holds for $\psi\in A(\mathbb D)$; for a bounded analytic row function $\psi$ apply it to $\psi(tz)$, $t\uparrow1$, and use dominated convergence ($W\in L^1$).

*Step 3 (factorization).* $W_\epsilon=W+\epsilon I$ is integrable, $\int\operatorname{tr}W_\epsilon\le1+n\epsilon$, and $n\log\epsilon\le\log\det W_\epsilon\le\operatorname{tr}W_\epsilon$, so $\log\det W_\epsilon\in L^1$. By the theorem of Wiener--Masani and Helson--Lowdenslager, applied to the transposed matrix $W_\epsilon^T$, there is an outer function $F\in H^2(M_n)$ with $W_\epsilon^T=F^*F$ a.e. Then $W_\epsilon=GG^*$ with $G=F^T\in H^2(M_n)$, $\det G$ is outer, so $G(z)$ is invertible in $\mathbb D$, and $G^{-1}=(\det G)^{-1}\operatorname{adj}G$ belongs to the Smirnov class (quotient of a Smirnov class function by an outer function). Its boundary values satisfy $\|G^{-1}\|\le\epsilon^{-1/2}$, because $GG^*\ge\epsilon I$. By Smirnov's theorem $G^{-1}\in H^\infty(M_n)$. If $\upsilon$ is bounded and analytic, so is $\psi=\upsilon G^{-1}$, and $\psi W\psi^*\le\psi W_\epsilon\psi^*=\upsilon\upsilon^*$ a.e. on $\mathbb T$. Now (5.1) follows from (5.3). ∎

**Lemma 5 (compactness).** Let $H$ be an arbitrary Hilbert space, $\mathcal W\subset\mathbb D$, $B(w)\in B(H)$, $B(w)\ge0$ for $w\in\mathcal W$, and $\kappa>0$. Suppose that for every finite-dimensional subspace $V\subset H$, every finite set $F\subset\mathcal W$ and every $\eta>0$ there is an analytic function $\Psi_{V,F,\eta}:\mathbb D\to B(V,\mathbb C^m)$ ($m$ may depend on $V,F,\eta$) with norm $\le\kappa$ on $\mathbb D$ and $\Psi_{V,F,\eta}'(w)^*\Psi_{V,F,\eta}'(w)\ge P_VB(w)|_V-\eta I_V$ for $w\in F$. Then there are a Hilbert space $H'$ (separable if $H$ is) and an analytic $\Psi:\mathbb D\to B(H,H')$ with $\|\Psi\|\le\kappa$ on $\mathbb D$ and $\Psi'(w)^*\Psi'(w)\ge B(w)$ for all $w\in\mathcal W$.

*Proof.* Order the triples $\iota=(V,F,\eta)$ by $V\subset V_1$, $F\subset F_1$, $\eta\ge\eta_1$, and let $\mathcal U$ be an ultrafilter that contains all sets $\{\iota:\iota\ge\iota_0\}$. Put $L_\iota(z,w)=P_V\Psi_\iota(w)^*\Psi_\iota(z)P_V\in B(H)$. For $x,y\in H$ the function $(L_\iota(z,w)x,y)$ is analytic in $(z,\bar w)\in\mathbb D^2$ and bounded by $\kappa^2\|x\|\|y\|$. Let $\ell_{x,y}(z,w)=\lim_{\mathcal U}(L_\iota(z,w)x,y)$. By Cauchy's estimates the functions $(L_\iota x,y)$ are uniformly Lipschitz on compact subsets of $\mathbb D^2$; so the limit is locally uniform, $\ell_{x,y}$ is analytic in $(z,\bar w)$, and the derivatives $\partial_z\partial_{\bar w}$ converge as well. For fixed $(z,w)$, $\ell_{x,y}$ is a sesquilinear form with bound $\kappa^2$; so $\ell_{x,y}(z,w)=(L(z,w)x,y)$, $\|L(z,w)\|\le\kappa^2$. For $z_1,\dots,z_q\in\mathbb D$, $x_1,\dots,x_q\in H$: $\sum_{i,k}(L(z_i,z_k)x_i,x_k)=\lim_{\mathcal U}\|\sum_i\Psi_\iota(z_i)P_Vx_i\|^2\ge0$. By Kolmogorov's theorem there are a Hilbert space $H'$ and operators $\Psi(z)\in B(H,H')$ with $L(z,w)=\Psi(w)^*\Psi(z)$ such that the vectors $\Psi(w)y$ span a dense subspace of $H'$. We have $\|\Psi(z)\|^2=\|L(z,z)\|\le\kappa^2$. The functions $z\mapsto(\Psi(z)x,\Psi(w)y)=(L(z,w)x,y)$ are analytic; since $\Psi$ is bounded, $z\mapsto(\Psi(z)x,h)$ is analytic for every $h\in H'$, so $\Psi$ is analytic (in norm). Finally, for $w\in\mathcal W$ and $x\in H$,
$$\|\Psi'(w)x\|^2=\partial_z\partial_{\bar\omega}(L(z,\omega)x,x)\big|_{z=\omega=w}=\lim_{\mathcal U}\|\Psi_\iota'(w)P_Vx\|^2\ge\lim_{\mathcal U}\bigl[(B(w)P_Vx,P_Vx)-\eta\|x\|^2\bigr]=(B(w)x,x).$$
If $H$ is separable, $H'$ is the closed span of $\Psi(w)y$ with $w$ and $y$ in countable dense sets. ∎

## 6. Proof of Theorem 2

*Finite-dimensional case.* Let $\dim H=n<\infty$ and let the sequence be finite, $j=1,\dots,N$. Put $B_j=(1-|z_j|^2)^{-2}A_j$ and let $(\Lambda_j)$ satisfy (P) with $w_j=z_j$. Take $\epsilon>0$ and $G$ from Lemma 4. For a row $y$ and a fixed $j$ let $\upsilon=b_{z_j}k_{z_j}y$. Then $\int\|\upsilon\|^2dm=\|y\|^2$, $\upsilon(z_j)=0$, $\upsilon'(z_j)=b_{z_j}'(z_j)k_{z_j}(z_j)y=(1-|z_j|^2)^{-3/2}y$. Since $\upsilon(z_j)=0$, $\psi'(z_j)=\upsilon'(z_j)G(z_j)^{-1}$. All terms on the left of (5.1) are nonnegative; keeping only the $j$th, we get $(1-|z_j|^2)^{-3}yG(z_j)^{-1}\Lambda_jG(z_j)^{-1*}y^*\le yy^*$ for all $y$, i.e.
$$\Lambda_j\le(1-|z_j|^2)^3\,G(z_j)G(z_j)^* .\tag{6.1}$$
Let $e_1,\dots,e_n$ be the standard basis. The hypothesis extends from polynomials to all $f\in H^2(\mathbb C^n)$ (partial sums; finitely many points). Hence
$$\sum_j\operatorname{tr}(B_j\Lambda_j)\le\sum_j(1-|z_j|^2)\operatorname{tr}(A_jG(z_j)G(z_j)^*)=\sum_{l=1}^n\sum_j(1-|z_j|^2)(A_jG(z_j)e_l,G(z_j)e_l)\le\sum_l\|Ge_l\|^2_{H^2}=\int\operatorname{tr}(GG^*)dm\le1+n\epsilon .$$
Let $\epsilon\to0$: $\sum\operatorname{tr}(B_j\Lambda_j)\le1$. By Lemma 3, for every $\eta>0$ there is a contractive polynomial $\Psi$ with $\Psi'(z_j)^*\Psi'(z_j)\ge B_j-\eta I$ for all $j$.

*General case.* If $V\subset H$ is finite-dimensional and $J$ a finite set of indices, the operators $P_VA_j|_V$, $j\in J$, satisfy the hypothesis on $V$. So the hypothesis of Lemma 5 holds with $\mathcal W=\{z_j\}$, $B(z_j)=(1-|z_j|^2)^{-2}A_j$ and $\kappa=1$. ∎

(For one point the constant 1 cannot be improved: $(1-|z|^2)\|\Psi'(z)\|\le1$ for contractive $\Psi$.)

## 7. Proof of (a)⟹(b)

*Step 1.* Let $\dim H=n<\infty$, $\mu$ satisfy (a) with $C_a>0$ (if $C_a=0$ then $\mu=0$ and $\Psi=0$ works). We claim: there is an absolute constant $C_1$ such that for all finite sets of distinct points $w_1,\dots,w_N\in\mathbb D$ (*no separation is assumed*) and all $(\Lambda_i)$ with (P),
$$\sum_i\operatorname{tr}(m_\mu(w_i)\Lambda_i)\le C_1C_a .\tag{7.1}$$

Let $\epsilon>0$, $G$ from Lemma 4, $\tilde\Lambda_i=G(w_i)^{-1}\Lambda_iG(w_i)^{-1*}$. Fix $a\in\mathbb D$ and put $g=k_aG^{-1}$, an analytic $M_n$-valued function. Apply (5.1) to $\upsilon=k_ay$ and to $\upsilon=b_ak_ay$, where $y$ is a row; in both cases $\int\|\upsilon\|^2dm=\|y\|^2$, and $\psi=yg$, $\psi=yb_ag$. Since $y$ is arbitrary, as inequalities between matrices
$$\sum_ig'(w_i)\Lambda_ig'(w_i)^*\le I,\qquad\sum_i(b_ag)'(w_i)\Lambda_i(b_ag)'(w_i)^*\le I .$$
Now $b_a'g=(b_ag)'-b_ag'$ and $|b_a|\le1$, and $(X-Y)\Lambda(X-Y)^*\le2X\Lambda X^*+2Y\Lambda Y^*$ for $\Lambda\ge0$. Hence $\sum_i|b_a'(w_i)|^2g(w_i)\Lambda_ig(w_i)^*\le4I$, that is, by (G5),
$$\sum_i|k_a(w_i)|^6\,\tilde\Lambda_i\le4I .\tag{7.2}$$
On $D_{1/8}(a)$, by (G2), $|k_a(w)|^2=\frac{1-|b_a(w)|^2}{1-|w|^2}\ge\frac{63}{64}\cdot\frac79\cdot\frac1{1-|a|^2}\ge\frac3{4(1-|a|^2)}$. With $a=a_j$ from (G4) we obtain
$$\sum_{i:w_i\in\Delta_j}\tilde\Lambda_i\le C(1-|a_j|^2)^3I .\tag{7.3}$$

Let $w_i\in\Delta_j$. By (G1), $D_{1/2}(w_i)\subset D_{3/4}(a_j)$ (since $\frac{1/2+1/8}{1+1/16}=\frac{10}{17}<\frac34$), and $1-|w_i|^2\ge\frac79(1-|a_j|^2)$; so $m_\mu(w_i)\le N_j:=(\frac97)^3(1-|a_j|^2)^{-3}\mu(D_{3/4}(a_j))$. For an analytic matrix function $X$ put $\|X\|_{(j)}^2=\sum_{i:w_i\in\Delta_j}\operatorname{tr}(N_jX(w_i)\tilde\Lambda_iX(w_i)^*)$; this is a seminorm. Write $G\circ\phi_{a_j}=\sum_k\zeta^kG_k$, i.e. $G=\sum_kb_{a_j}^kG_k$. As $|b_{a_j}(w_i)|<\frac18$, by (7.3)
$$\|G\|_{(j)}\le\sum_k8^{-k}\Bigl(\operatorname{tr}\bigl(N_jG_k\bigl(\textstyle\sum_{w_i\in\Delta_j}\tilde\Lambda_i\bigr)G_k^*\bigr)\Bigr)^{1/2}\le C(1-|a_j|^2)^{3/2}\sum_k8^{-k}\bigl(\operatorname{tr}(N_jG_kG_k^*)\bigr)^{1/2}.$$
As in the proof of Lemma 1 (iii) (applied to the $n$ columns of $G$, which are analytic functions with values in $\mathbb C^n$, and Cauchy--Schwarz), $\bigl(\sum_k8^{-k}(\operatorname{tr}N_jG_kG_k^*)^{1/2}\bigr)^2\le30\int_{D_{1/4}(a_j)}\operatorname{tr}(N_jGG^*)d\lambda$. Therefore
$$\sum_{i:w_i\in\Delta_j}\operatorname{tr}(m_\mu(w_i)\Lambda_i)=\sum_{i:w_i\in\Delta_j}\operatorname{tr}(m_\mu(w_i)G(w_i)\tilde\Lambda_iG(w_i)^*)\le\|G\|_{(j)}^2\le C\int_{D_{1/4}(a_j)}\operatorname{tr}\bigl(\mu(D_{3/4}(a_j))GG^*\bigr)d\lambda .$$
If $\rho(z,a_j)<\frac14$, then $D_{3/4}(a_j)\subset D_{7/8}(z)$ (since $\frac{1}{1+3/16}=\frac{16}{19}<\frac78$). Sum over $j$ and use (G4) and Lemma 2 (ii) with $r=\frac78$ for the columns $Ge_l\in H^2(\mathbb C^n)$:
$$\sum_i\operatorname{tr}(m_\mu(w_i)\Lambda_i)\le C\int_{\mathbb D}\operatorname{tr}(\mu(D_{7/8}(z))GG^*)d\lambda=C\sum_{l=1}^n\int(m^{(7/8)}Ge_l,Ge_l)(1-|z|^2)dA\le C_1C_a\sum_l\|Ge_l\|^2\le C_1C_a(1+n\epsilon).$$
Let $\epsilon\to0$; this is (7.1).

*Step 2.* By (7.1) and Lemma 3 with $B_i=(C_1C_a)^{-1}m_\mu(w_i)$, for every $\eta>0$ there is a contractive polynomial $\Psi_0$ with $\Psi_0'(w_i)^*\Psi_0'(w_i)\ge B_i-\eta I$. Then $\Psi=(C_1C_a)^{1/2}\Psi_0$ has norm $\le\kappa:=(C_1C_a)^{1/2}$ and $\Psi'(w_i)^*\Psi'(w_i)\ge m_\mu(w_i)-C_1C_a\eta I$.

*Step 3.* Let $H$ be arbitrary. If $V\subset H$ is finite-dimensional, the measure $P_V\mu|_V$ satisfies (a) on $V$ with the same constant, and $m_{P_V\mu|_V}=P_Vm_\mu|_V$. By Step 2 the hypothesis of Lemma 5 holds with $\mathcal W=\mathbb D$, $B(w)=m_\mu(w)$ and $\kappa=(C_1C_a)^{1/2}$. Lemma 5 gives $\Psi:\mathbb D\to B(H,H')$ with $\|\Psi\|_\infty^2\le C_1C_a$ and $\Psi'(w)^*\Psi'(w)\ge m_\mu(w)$ for every $w\in\mathbb D$. This is (b), and $C_b\le C_1C_a$. ∎

## 8. Proof of (b)⟹(c)⟹(d)⟹(a), and the constants

**(b)⟹(c).** Let $\Psi\ne0$ be as in (b), $\beta=\|\Psi\|_\infty^2$, $\varphi=\frac1{2\beta}\Psi^*\Psi$. Then $0\le\varphi\le\frac12$, $\varphi$ is real-analytic in norm, and $\partial\varphi=\frac1{2\beta}\Psi^*\Psi'$, $\partial\bar\partial\varphi=\frac1{2\beta}\Psi'^*\Psi'$,
$$(\partial\varphi)^*(\partial\varphi)=\frac1{4\beta^2}\Psi'^*\Psi\Psi^*\Psi'\le\frac1{4\beta}\Psi'^*\Psi'=\frac12\partial\bar\partial\varphi .$$
Hence $\partial\bar\partial\varphi-(\partial\varphi)^*(\partial\varphi)\ge\frac1{4\beta}\Psi'^*\Psi'\ge\frac1{4\beta}m_\mu$. So $C_c\le4C_b$. (If $\mu\ne0$ then $\Psi\neq0$; if $\mu=0$ take $\varphi=0$.)

**(c)⟹(d).** Let $\varphi,c$ be as in (c), $\|\varphi\|\le b$. Put $Q=(1+b)I+\varphi$; so $I\le Q\le(1+2b)I$. Since $\varphi$ is self-adjoint, $(\partial Q)^*=\bar\partial Q$. As $Q^{-1}\le I$,
$$\partial\bar\partial Q\ge(\bar\partial Q)(\partial Q)+c\,m_\mu\ge(\bar\partial Q)Q^{-1}(\partial Q)+c\,m_\mu .$$
Therefore, for all $z\in\mathbb D$, $x,y\in H$, by completing the square ($(Qy,y)+2\operatorname{Re}((\partial Q)x,y)+(Q^{-1}(\partial Q)x,(\partial Q)x)=\|Q^{1/2}y+Q^{-1/2}(\partial Q)x\|^2$),
$$((\partial\bar\partial Q)x,x)+2\operatorname{Re}((\partial Q)x,y)+(Qy,y)\ge c\,(m_\mu x,x).\tag{8.1}$$
Let first $H$ be replaced by a finite-dimensional subspace $V$ in which $F$ and $G$ take their values; (8.1) holds for $x,y\in V$, and we use $P_VQ|_V$. It\^o's formula for $u(B_t,F_t)$, $u(z,x)=(Q(z)x,x)$, $dF=G\,dB$, gives, for $t<\tau$,
$$d(Q(B_t)F_t,F_t)=dN_t+2\Bigl[((\partial\bar\partial Q)F_t,F_t)+2\operatorname{Re}((\partial Q)F_t,G_t)+(QG_t,G_t)\Bigr]dt,\tag{8.2}$$
with a local martingale $N$. (The generator of $B$ is $\frac12\Delta=2\partial\bar\partial$. The drift is determined by the 2-jet of $u$ and the covariations, so it can be read off from the case $F_t=f(B_t)$, $f$ analytic, $G_t=f'(B_t)$, where $\partial\bar\partial(Qf,f)=((\partial\bar\partial Q)f,f)+2\operatorname{Re}((\partial Q)f,f')+(Qf',f')$.) Let $r<1$, $\tau_r$ the exit time from $\{|z|<r\}$, $\sigma_k=\inf\{t:\|F_t\|+\int_0^t\|G_s\|^2ds\ge k\}$, $T=\tau_r\wedge\sigma_k$, $k>\|x\|$. The stochastic integral stopped at $T$ is a martingale with mean zero (its integrand is square integrable), so by (8.1)
$$2c\,E\int_0^T(m_\mu(B_t)F_t,F_t)dt\le E(Q(B_T)F_T,F_T)\le(1+2b)E\|F_T\|^2\le(1+2b)E\|F_\tau\|^2 .$$
Let $k\to\infty$, $r\to1$ (monotone convergence). For general $F$ and increasing finite-rank projections $P_l\to I$, apply this to $P_lF$; $E\|P_lF_\tau\|^2\le E\|F_\tau\|^2$ and $(m_\mu P_lF_t,P_lF_t)\to(m_\mu F_t,F_t)$; use Fatou's lemma. So (d) holds with $C_d\le\frac{1+2b}{2c}$. If $0\le\varphi\le I$, we take $Q=I+\varphi\le2I$ and get $C_d\le\frac1c$; so $C_d\le C_c$.

**(d)⟹(a).** Let $f$ be an $H$-valued polynomial. By It\^o's formula $F_t=f(B_{t\wedge\tau})$ is of the required form with $G=f'(B)$, and $E\|F_\tau\|^2=\|f\|^2$. The occupation formula $E\int_0^\tau h(B_t)dt=\int_{\mathbb D}h(z)\log\frac1{|z|}dA(z)$, $h\ge0$, and $\log\frac1{|z|}\ge\frac12(1-|z|^2)$ give $\int(m_\mu f,f)(1-|z|^2)dA\le2C_d\|f\|^2$. By Lemma 2 (i), $C_a\le CC_d$.

**Constants.** $C_b\le C_1C_a$, $C_a\le CC_d$, $C_d\le C_c$, $C_c\le4C_b$ (in $[0,\infty]$); this closes the circle and proves the last statement of Theorem 1. (The normalization $0\le\varphi\le I$ in $C_c$ is no restriction: if $\|\varphi\|\le b$ and $0<s\le\min(1,\frac1{2b})$, then $s(\varphi+b)$ satisfies (c) with $sc$ in place of $c$.) ∎

**8.1. Direct proof of (b)⟹(a)** (not needed, but it shows the mechanism). If $\|\Psi\|_\infty^2\le\beta$, then for $f\in H^2(H)$, by $\Psi'f=(\Psi f)'-\Psi f'$ and 3.2,
$$\int\|\Psi'f\|^2(1-|z|^2)dA\le\bigl(\|\Psi f\|_{H^2}+\beta^{1/2}\|f\|\bigr)^2\le4\beta\|f\|^2 .\tag{8.3}$$
If $m_\mu\le\Psi'^*\Psi'$, then $\int(m_\mu f,f)(1-|z|^2)dA\le4\beta\|f\|^2$, and Lemma 2 (i) applies.

## 9. Proof of Theorem 3 (a second, independent proof of (a)⟹(c))

The existence of $\lambda$ is Lemma 2 (ii) with $r=\frac78$. Let $\mathcal E(f)=\|f\|^2-\lambda\int(Mf,f)(1-|w|^2)dA$, so $\frac12\|f\|^2\le\mathcal E(f)\le\|f\|^2$ on $H^2(H)$; let $\mathcal H$ be the space $H^2(H)$ with the inner product $\langle\cdot,\cdot\rangle$ that belongs to $\mathcal E$. Adjoints of operators on or from $\mathcal H$ are taken with respect to $\langle\cdot,\cdot\rangle$.

*Step 1.* Let $E_z:\mathcal H\to H$, $E_zf=f(z)$, $K(z)=E_zE_z^*$. Then $(K(z)x,x)=\sup\{|(f(z),x)|^2:\mathcal E(f)\le1\}$. Since $\{\|f\|\le1\}\subset\{\mathcal E(f)\le1\}\subset\{\|f\|^2\le2\}$, $\frac1{1-|z|^2}\le K(z)\le\frac2{1-|z|^2}$. If $f_0=E_z^*K(z)^{-1}x$, then $f_0(z)=x$, and $f_0\perp\ker E_z$; so $\inf\{\mathcal E(f):f(z)=x\}=\mathcal E(f_0)=(K(z)^{-1}x,x)$. Hence $Q(z)=(1-|z|^2)^{-1}K(z)^{-1}$ and $\frac12\le Q\le1$. Let $E^{(k)}f=\hat f(k)$, $\|E^{(k)}\|\le\sqrt2$. Then $E_z=\sum z^kE^{(k)}$ and $K(z)=\sum_{k,l}z^k\bar z^lE^{(k)}E^{(l)*}$, so $K$ and $Q$ are real-analytic in norm.

*Step 2 (invariance).* Write $\mathcal R_Q=\partial\bar\partial Q-(\bar\partial Q)Q^{-1}(\partial Q)$. Let $a\in\mathbb D$ and $U_af(\zeta)=\kappa(\zeta)f(\phi_a(\zeta))$, $\kappa(\zeta)=\frac{(1-|a|^2)^{1/2}}{1+\bar a\zeta}$, $|\kappa|^2=|\phi_a'|$. $U_a$ is unitary on $H^2(H)$. Changing variables and using $1-|\phi_a(\zeta)|^2=|\phi_a'(\zeta)|(1-|\zeta|^2)$, we get $\mathcal E(f)=\mathcal E_a(U_af)$ with
$$\mathcal E_a(g)=\|g\|^2-\lambda\int(M_ag,g)(1-|\zeta|^2)dA(\zeta),\qquad M_a=|\phi_a'|^2\,M\circ\phi_a .$$
Again $\frac12\|g\|^2\le\mathcal E_a(g)\le\|g\|^2$. If $Q_a$ is built from $\mathcal E_a$ as $Q$ from $\mathcal E$, then
$$(Q_a(\zeta)x,x)=\frac1{1-|\zeta|^2}\inf\{\mathcal E(f):\kappa(\zeta)f(\phi_a(\zeta))=x\}=\frac{1-|\phi_a(\zeta)|^2}{(1-|\zeta|^2)|\phi_a'(\zeta)|}(Q(\phi_a(\zeta))x,x)=(Q(\phi_a(\zeta))x,x).$$
Hence $\mathcal R_{Q_a}(0)=|\phi_a'(0)|^2\mathcal R_Q(a)=(1-|a|^2)^2\mathcal R_Q(a)$.

*Step 3 (the curvature at the origin).* Work with $\mathcal E_a$ and its space $\mathcal H_a$; $K_a(\zeta)=\sum\zeta^k\bar\zeta^lE^{(k)}E^{(l)*}$ (adjoints in $\mathcal H_a$), $h(\zeta)=K_a(\zeta)^{-1}$, $Q_a=e^\theta h$ with $e^\theta=(1-|\zeta|^2)^{-1}$. A direct computation gives $\mathcal R_{e^\theta h}=e^\theta(\mathcal R_h+(\partial\bar\partial\theta)h)$, and $\mathcal R_h=-h\bigl[\partial\bar\partial K_a-(\partial K_a)h(\bar\partial K_a)\bigr]h$. At $\zeta=0$: $\theta=0$, $\partial\bar\partial\theta=1$, $\partial K_a=E^{(1)}E^{(0)*}$, $\bar\partial K_a=E^{(0)}E^{(1)*}$, $\partial\bar\partial K_a=E^{(1)}E^{(1)*}$. Let $h$ now denote $h(0)=(E^{(0)}E^{(0)*})^{-1}$. $P_0=E^{(0)*}hE^{(0)}$ is the orthogonal projection of $\mathcal H_a$ onto $(\ker E^{(0)})^\perp$. So
$$\mathcal R_{Q_a}(0)=h-hE^{(1)}(1-P_0)E^{(1)*}h .$$
Let $T$ be the multiplication by $\zeta$ on $\mathcal H_a$. For $g\in\mathcal H_a$,
$$\mathcal E_a(\zeta g)=\|g\|^2-\lambda\int|\zeta|^2(M_ag,g)(1-|\zeta|^2)dA=\mathcal E_a(g)+\lambda\int(1-|\zeta|^2)^2(M_ag,g)dA,\tag{9.1}$$
and $\mathcal E_a(\zeta g)\le\|g\|^2\le2\mathcal E_a(g)$; so $1\le T^*T\le2$. The range of $T$ is $\ker E^{(0)}$; the orthogonal projection onto it is $1-P_0=TL$, $L=(T^*T)^{-1}T^*$. Since $E^{(1)}T=E^{(0)}$, $E^{(1)}(1-P_0)=E^{(0)}L$, and $LL^*=(T^*T)^{-1}$. As $1-P_0$ is a projection, $E^{(1)}(1-P_0)E^{(1)*}=E^{(0)}LL^*E^{(0)*}=E^{(0)}(T^*T)^{-1}E^{(0)*}$. With $h=hE^{(0)}E^{(0)*}h$,
$$\mathcal R_{Q_a}(0)=hE^{(0)}\bigl[1-(T^*T)^{-1}\bigr]E^{(0)*}h .\tag{9.2}$$

*Step 4 (lower bound).* For $x\in H$ let $g=E^{(0)*}hx$; then $g(0)=x$. For $1\le t\le2$, $1-\frac1t\ge\frac12(t-1)$. By (9.2) and (9.1)
$$(\mathcal R_{Q_a}(0)x,x)\ge\tfrac12\langle(T^*T-1)g,g\rangle=\frac\lambda2\int(1-|\zeta|^2)^2(M_a(\zeta)g(\zeta),g(\zeta))dA(\zeta).$$
Let $|\zeta|<\frac14$ and $w=\phi_a(\zeta)$. Then $D_{1/2}(a)\subset D_{7/8}(w)$, since $\frac{3/4}{1+1/8}=\frac23<\frac78$, and by (G2)
$$(1-|\zeta|^2)^2M_a(\zeta)=(1-|w|^2)^2(1-|w|^2)^{-3}\mu(D_{7/8}(w))\ge\frac{\mu(D(a))}{1-|w|^2}\ge\frac35\,\frac{\mu(D(a))}{1-|a|^2}=\frac35(1-|a|^2)^2m_\mu(a).$$
The function $\zeta\mapsto(m_\mu(a)g(\zeta),g(\zeta))$ is subharmonic, so its integral over $|\zeta|<\frac14$ is at least $\frac1{16}(m_\mu(a)x,x)$. Hence $(1-|a|^2)^2\mathcal R_Q(a)=\mathcal R_{Q_a}(0)\ge\frac{3\lambda}{160}(1-|a|^2)^2m_\mu(a)$. ∎

*Remarks.* 1. Since $\frac12\le Q\le1$, $(\bar\partial Q)Q^{-1}(\partial Q)\ge(\partial Q)^*(\partial Q)$; so $\varphi=Q$ and $c=c_0\lambda$ satisfy (c). 2. $Q$ is a Hermitian metric on the trivial holomorphic bundle $\mathbb D\times H$ whose curvature is $\le-c_0\lambda m_\mu$ in the sense that $\mathcal R_Q\ge c_0\lambda m_\mu$. The proof shows that $\mathcal R_Q\ge0$ for *every* perturbation of this form, because multiplication by $z$ is expansive on $\mathcal H$.

## 10. Proofs of the corollaries

**Corollary 4.** (i) Let $\tilde\mu(E)=\mu(\{\bar z:z\in E\})$ and $\tilde f(z)=f(\bar z)$. If $f=\sum\bar z^kx_k$, then $\tilde f$ is an analytic polynomial with the same norm and $\int(d\mu f,f)=\int(d\tilde\mu\tilde f,\tilde f)$; $D(\bar z)=\overline{D(z)}$, so $m_{\tilde\mu}(z)=m_\mu(\bar z)$. Apply Theorem 1 to $\tilde\mu$ and put $\Psi(z)=\tilde\Psi(\bar z)$, $\varphi(z)=\tilde\varphi(\bar z)$: $(\bar\partial\Psi)(z)=\tilde\Psi'(\bar z)$, $(\partial\varphi)(z)=(\bar\partial\tilde\varphi)(\bar z)$, so $(\partial\tilde\varphi)^*(\partial\tilde\varphi)=(\bar\partial\tilde\varphi)(\partial\tilde\varphi)$ at $\bar z$ equals $(\partial\varphi)(\bar\partial\varphi)=(\partial\varphi)(\partial\varphi)^*$ at $z$. (Theorem 1 (a)⟺(b)⟺(c) does not need separability of $H$: (c)⟹(a) can be reduced to a finite-dimensional subspace that contains the coefficients of $f$.) (ii) If $f=g+h$ with $g=\sum_{k\ge0}z^kx_k$, $h=\sum_{k\ge1}\bar z^ky_k$, then $\|f\|^2=\|g\|^2+\|h\|^2$ and $\int(d\mu f,f)\le2\int(d\mu g,g)+2\int(d\mu h,h)$; conversely restrict to $h=0$ and to $g=x_0$. ∎

**Corollary 5.** Rydhe \[Ry17, Theorem 1.4\]: for $\alpha>0$ the operator $D^\alpha\Gamma_\phi$ is bounded on $H^2(H)$ iff $\int\|(D^{1+\alpha}\phi)(z)f(\bar z)\|^2(1-|z|^2)dA(z)\le C\|f\|^2$ for all $f\in H^2(H)$. Put $\Phi(z)=(D^{1+\alpha}\phi)(\bar z)$ and $M=\Phi^*\Phi$, $d\mu=M(1-|z|^2)dA$. After the substitution $z\to\bar z$ the condition is $\int(M f,f)(1-|z|^2)dA\le C\|f\|^2$, which is (a) for $\mu$ (from polynomials to $H^2(H)$ by Fatou's lemma).
If (a) holds, take $\Psi$ from (b). For $x\in H$, $\|\Phi x\|^2$ is subharmonic. With $w=\phi_z(\zeta)$, $(1-|w|^2)|\phi_z'(\zeta)|^2=(1-|w|^2)^3(1-|\zeta|^2)^{-2}\ge\frac1{27}(1-|z|^2)^3$ for $|\zeta|<\frac12$, so
$$(\mu(D(z))x,x)=\int_{|\zeta|<1/2}\|\Phi(\phi_z(\zeta))x\|^2(1-|\phi_z|^2)|\phi_z'|^2dA\ge\frac{(1-|z|^2)^3}{27}\cdot\frac14\|\Phi(z)x\|^2 .$$
Hence $M\le108\,m_\mu\le108\,\Psi'^*\Psi'$, and $\sqrt{108}\,\Psi$ is the required function. Conversely, if $\|\Phi(z)x\|\le\|\Psi'(z)x\|$, then $\int\|\Phi f\|^2(1-|z|^2)dA\le4\|\Psi\|_\infty^2\|f\|^2$ by (8.3). ∎

**Two more consequences** (not on the list of claims). *Composition.* If $m_\mu\le\Psi'^*\Psi'$ and $\theta:\mathbb D\to\mathbb D$ is analytic, then $|\theta'|^2m_\mu\circ\theta\le(\Psi\circ\theta)'^*(\Psi\circ\theta)'$; so the density $|\theta'|^2m_\mu\circ\theta$ embeds $H^2(H)$ with a constant that does not depend on $\theta$. *Rank one.* If $z_j$ are separated in the metric $\rho$ and $e_j\in H$, $\|e_j\|\le1$, then the matrix $\Bigl((e_j,e_k)\frac{(1-|z_j|^2)^{1/2}(1-|z_k|^2)^{1/2}}{1-\bar z_jz_k}\Bigr)_{j,k}$ is bounded on $\ell^2$ if and only if $e_j=(1-|z_j|^2)\Psi'(z_j)^*u_j$ with a bounded analytic $\Psi$ and $\|u_j\|\le1$. (The matrix is the Gram matrix that belongs to the measure $\sum(1-|z_j|^2)(\cdot,e_j)e_j\delta_{z_j}$; "only if" is Theorem 2, after division by the norm, and Douglas' lemma; "if" follows from $\sum(1-|z_j|^2)|(f(z_j),e_j)|^2\le\sum(1-|z_j|^2)^3\|\Psi'(z_j)f(z_j)\|^2$, the subharmonicity of $\|\Psi'f\|^2$ on small disjoint discs about the $z_j$, and (8.3).)

## 11. Proof of Proposition 6

*(ii)⟹(i).* Let $\|\varphi\|\le b$, $a\in\mathbb D$, $\|x\|=1$. Green's formula on $|\zeta|<r$ for $u=(\varphi x,x)\circ\phi_a$ and $r\to1$ give $\int_{\mathbb D}(\partial\bar\partial\varphi\,x,x)\log\frac1{|b_a|^2}dA\le2b$. As $\partial\bar\partial\varphi\ge m_\mu$ and $\log\frac1{|b_a(z)|^2}\ge1-|b_a(z)|^2=|k_a(z)|^2(1-|z|^2)$,
$$2b\ge\int|k_a(z)|^2(1-|z|^2)(m_\mu(z)x,x)dA=\int|k_a(z)|^2\mu_{x,x}(D(z))d\lambda(z)=\int d\mu_{x,x}(w)\int_{D(w)}|k_a|^2d\lambda\ge\frac14\int|k_a(w)|^2d\mu_{x,x}(w),$$
because $w\in D(z)$ iff $z\in D(w)$, and $|k_a|^2$ is subharmonic, so that $\int_{D(w)}|k_a|^2d\lambda\ge\int_{|\zeta|<1/2}|k_a(\phi_w(\zeta))|^2dA\ge\frac14|k_a(w)|^2$.

*(i)⟹(ii).* Let $S$ be the supremum in (i). As in Lemma 2 (ii), $\|\mu(D_r(a))\|\le(1-r)^{-2}S(1-|a|^2)$. Let $\chi\in C^\infty(\mathbb R)$, $0\le\chi\le1$, $\chi(t)=1$ for $t\le\frac14$, $\chi(t)=0$ for $t\ge\frac9{16}$, and $n(z)=(1-|z|^2)^{-3}\int\chi(\rho(z,w)^2)d\mu(w)$ (weak integral). Then $m_\mu\le n\le m^{(3/4)}$. Locally in $z$ only a fixed compact set of $w$ matters, and $\|\int g\,d\mu\|\le\sup|g|\,\|\mu(K)\|$ for real $g$ supported in $K$; so $n$ is $C^\infty$ in norm. Let
$$\varphi(z)=-\int_{\mathbb D}\log\frac1{\rho(z,w)^2}\,n(w)\,dA(w).$$
*Boundedness.* Let $\|x\|=1$. If $\rho=\rho(z,w)\ge\frac12$, then $\log\rho^{-2}\le2(1-\rho^2)=2|k_z(w)|^2(1-|w|^2)$, and
$$\int|k_z(w)|^2(1-|w|^2)(n(w)x,x)dA(w)\le\int d\mu_{x,x}(v)\int_{D_{3/4}(v)}|k_z|^2d\lambda\le49\,\lambda(D_{3/4}(0))\int|k_z|^2d\mu_{x,x}\le63S,$$
because $|1-\bar zv|\le7|1-\bar zw|$ if $\rho(v,w)<\frac34$ (put $w=\phi_v(\zeta)$; then $\frac{1-\bar zv}{1-\bar zw}=\frac{1+\bar v\zeta}{1+\overline{b}\zeta}$ with $|b|=\rho(z,v)$). If $\rho<\frac12$, then $\|n(w)\|\le CS(1-|w|^2)^{-2}$ and $\int_{D(z)}\log\rho(z,w)^{-2}d\lambda(w)$ is a finite constant by (G3). So $\|\varphi\|\le CS$.
*Smoothness.* Near a point $z_0$ write $n=\eta n+(1-\eta)n$ with a smooth cut-off $\eta$, $\eta=1$ near $z_0$. We have $\log\rho(z,w)^{-2}=-\log|z-w|^2+\log|1-\bar wz|^2$. The part of $\varphi$ with $\eta n$ is the convolution of a $C_c^\infty$ function with $\log|z|^2$ plus a function harmonic near $z_0$; it is $C^\infty$, and $\partial\bar\partial$ of it is $\eta n$, since $\partial\bar\partial\log|z|^2$ is the unit mass at $0$ with respect to $dA$. The part with $(1-\eta)n$ is weakly harmonic near $z_0$ and bounded, hence harmonic and smooth in norm. So $\varphi\in C^\infty$ and $\partial\bar\partial\varphi=n\ge m_\mu$. ∎

**Why one dimension is special.** If $\dim H=1$ and $\partial\bar\partial\varphi\ge m_\mu$, $0\le\varphi\le b$, then $\varphi_1=\epsilon e^\varphi$ satisfies $\partial\bar\partial\varphi_1=\epsilon e^\varphi(\partial\bar\partial\varphi+|\partial\varphi|^2)$ and $|\partial\varphi_1|^2=\epsilon^2e^{2\varphi}|\partial\varphi|^2$; for $\epsilon=e^{-b}$ condition (c) holds with $c=e^{-b}$. This is the classical proof of Carleson's theorem. For operators $e^\varphi$ has no such property, and the examples of Nazarov, Treil, Volberg and Pisier show that the step from Proposition 6 to (c) is false in infinite dimension. Thus condition (c) isolates what has to be added to the Carleson intensity: the single quadratic term $(\partial\varphi)^*(\partial\varphi)$; for antianalytic functions it is $(\partial\varphi)(\partial\varphi)^*$.

## 12. Sanity checks

1. *One point.* $\mu=(1-|a|^2)A\delta_a$: (a) holds with constant $\|A\|$. If $\|A\|\le1$, then $\Psi=b_aA^{1/2}$ is contractive and $(1-|a|^2)^2\Psi'(a)^*\Psi'(a)=A$. Consistent with Theorem 2; by the Schwarz--Pick inequality $(1-|a|^2)\|\Psi'(a)\|\le1$ the constant 1 is sharp.
2. *Radial densities.* $M(z)=M(|z|)$: (a) holds iff $\sup_n\|\int|z|^{2n}M(1-|z|^2)dA\|<\infty$. For $M=4^kM_k$ on $1-|z|\approx2^{-k}$ this is $\|\sum M_k\|<\infty$, and $\Psi x=(z^{2^k}M_k^{1/2}x)_k$ satisfies (b). Consistent.
3. *Analytic versus antianalytic.* If $\Psi\in H^\infty(B(H))$, then $\Psi'^*\Psi'(1-|z|^2)dA$ embeds analytic functions, but in general not antianalytic ones (Rydhe 2017, Corollary 1.11). Consistent with Corollary 4: the condition is not symmetric.
4. *Finite Carleson intensity is not enough.* Consistent: Proposition 6 lacks the quadratic term.
5. *Numerics* (`code_A/`, evidence only). `check_identity.py`: for a non-commuting smooth density in $\mathbb C^2$ formula (9.2) agrees with finite differences to 7 digits, and $\mathcal R_Q>0$ at all test points. `sdp_param.py`: Theorem 2 predicts that the optimal $t$ in $\Psi'(z_j)^*\Psi'(z_j)(1-|z_j|^2)^2\ge tA_j$ is at least 1 when the embedding constant is 1; six random tests ($\mathbb C^2$, 3 or 4 points) gave $t$ between 1.09 and 1.89. `sdp_pointwise.py`: Theorem 1 (b) at many clustered points at once (rank-one masses at 6 points, embedding constant 1, optimal $t$ in $\Psi'(w)^*\Psi'(w)\ge t\,m_\mu(w)$): $t=1.04,\ 1.00$ with 10 points $w$, and $0.93,\ 0.86$ with 40 points; no deterioration, as predicted.

## 13. Match with the sheet

*Verbatim question:* "How can one characterize measures, which provide an embedding for analytic vector valued functions only?" Theorem 1 gives two characterizations, valid for all positive operator measures and in all dimensions, with constants independent of the dimension. (b) describes the class: the measures dominated, after averaging over hyperbolic discs of a fixed size, by $\Psi'^*\Psi'(1-|z|^2)dA$ with $\Psi$ bounded and analytic. (c) is a local differential inequality for one auxiliary function; it is convex in $\varphi$ (it can be written as the linear matrix inequality $\begin{pmatrix}\partial\bar\partial Q-cm_\mu&\bar\partial Q\\\partial Q&Q\end{pmatrix}\ge0$, $0\le Q\le1$), and it is the operator form of the classical statement "Carleson measures are the Laplacians of bounded subharmonic functions".

*"Checkable".* The sheet asks for a "checkable" characterization and says that the word is not defined in the source. The conditions (b), (c) do not involve the functions $f$; to prove an embedding one exhibits $\Psi$ or $\varphi$, and by the theorem this method never fails. They are not tests on $\mu$ alone, like Carleson's condition; the failure of the reproducing kernel thesis shows that simple tests cannot suffice.

*What stays open.* (1) A condition expressed directly through $\mu$ (a noncommutative packing condition). (2) By the remark in the literature sweep, scalar measures $\nu$ on $\mathbb D^2$ correspond to diagonal operator measures with values in $B(H^2(\mathbb D))$; Theorem 1 then says that $\nu$ is a Carleson measure for $H^2(\mathbb D^2)$ iff there is a bounded analytic $\Psi:\mathbb D\to B(H^2(\mathbb D),H')$ with $\int_{D(z)\times\mathbb D}|g(w)|^2d\nu(\zeta,w)\le(1-|z|^2)^3\|\Psi'(z)g\|^2$ for all $g\in H^2(\mathbb D)$, $z\in\mathbb D$. A geometric condition on $\nu$ is not known. (3) Bounded Hankel operators ($\alpha=0$ in Corollary 5).

## 14. Literature and novelty

*Read:* Rydhe, arXiv:1604.05505v4 (introduction, Theorem 1.4, Corollaries 1.8--1.12) and arXiv:1608.06728 (introduction); Limani--Perfekt--Rydhe, arXiv:2612.24626v1 (introduction; an unrefereed preliminary announcement). *Statements only (abstracts, introductions or extracts):* Kwon--Treil, arXiv:0712.0114, Theorem 0.1; Lempert, arXiv:1610.03523 (a text search finds no mention of Carleson measures); Constantin--Găvruţa, arXiv:1409.3810; Chen, arXiv:0808.1387 (there Carleson measures are defined by finite intensity). *Not available today:* the source Nazarov--Treil--Volberg 1997 (the author's page did not answer; we rely on the verbatim quotation on the sheet) and Nazarov--Pisier--Treil--Volberg 2002 (only the review was seen).

*Searched* (21 December 2026): arXiv API, abstracts: "operator-valued" with "Carleson" (6 records), "Carleson embedding" with "vector-valued" (7), with "operator" (51 records, 40 titles read), "curvature" with "Carleson" (9), "Hermitian metric" with "Carleson" (0), "matrix weights" with "Carleson embedding" (10), "reproducing kernel thesis" (14), "conformal martingales" (16), "admissible" with "observation operators" (25), "curvature" with "backward shift" (4); web searches for a curvature or Riccati characterization, for the domination by $|\Psi'|^2(1-|z|^2)dA$, and for noncommutative potential theory with Carleson measures. Citation listings (titles only): the works citing Nazarov--Treil--Volberg 1997, Nazarov--Pisier--Treil--Volberg 2002 and Rydhe 2018 (about 140 entries); no title points to a characterization of the analytic embedding. Rydhe 2017 (abstract) and Limani--Perfekt--Rydhe 2026 treat it as not understood.

*Closest results.* (i) The sufficiency of (b) is known: Rydhe (after Corollary 1.11) notes that $\phi\in H^\infty(B(H))$ implies the analytic embedding for $|\phi'|^2(1-|z|^2)dA$, by the Leibniz rule. (ii) Kwon and Treil (Publ. Mat. 53 (2009); arXiv:0712.0114, Theorem 0.1) characterize similarity to the backward shift of finite multiplicity by a bounded subharmonic function whose Laplacian dominates a difference of mean curvatures; there a scalar (trace) condition suffices because the multiplicity is finite. (iii) Lempert studies Hermitian metrics on trivial Hilbert bundles as noncommutative analogues of functions, with curvature in the role of the Laplacian. (iv) Grabowski's Lyapunov equation criterion for admissible observation operators restates the embedding on the whole space $H^2(H)$; condition (c) is pointwise in $z$ and lives in $B(H)$. (v) In the scalar case (b) is a corollary of Theorem 1 and Carleson's theorem; we did not search for a reference. (vi) The Hahn--Banach argument in Lemma 4 is the one of Pietsch's factorization theorem and of the noncommutative Grothendieck inequality (Haagerup, Pisier); the use of the factorization $W=GG^*$ is in the spirit of Sarason's proof of $H^1(S^1)=H^2(S^2)\cdot H^2(S^2)$.

*Verdict.* Theorem 1 (a)⟹(b), (a)⟹(c), (a)⟹(d), Theorem 2, Theorem 3, Corollary 5: NEW AS FAR AS WE CAN TELL. (b)⟹(a): KNOWN. Proposition 6: KNOWN in substance.

## 15. The steps an auditor should attack hardest

1. Lemma 4, Step 1: the cone argument needs columns of arbitrary height $m$; this is why (P) is stated for all $m$ and why $\mathcal K$ in Lemma 3 is convex. Step 2: removal of the singular part.
2. §7, (7.2): the second use of the Leibniz rule; the fact that no separation of the points $w_i$ is used, and that $C_1$ depends neither on $n$ nor on $N$.
3. §7, last display: the averages $\mu(D_{7/8}(z))$ come from Lemma 2 (ii), whose proof uses only (a) and Littlewood--Paley.
4. Lemma 5: convergence of the mixed derivatives and the pointwise inequality at *every* $w$.
5. §9, Steps 2 and 3: covariance of $Q$ under $\phi_a$ and the identity $E^{(1)}(1-P_0)=E^{(0)}L$.
6. §8, (c)⟹(d): order of the factors, $(\partial\varphi)^*(\partial\varphi)=(\bar\partial\varphi)(\partial\varphi)$, not $(\partial\varphi)(\bar\partial\varphi)$.

## 16. Proposed sheet text (LaTeX)

```latex
\section{Our progress}
\begin{quote}
\textbf{A characterization.} Let $\mu$ be a positive operator measure on $\mathbb D$ with values in $B(H)$, $\dim H\le\infty$, let $D(z)$ be the
pseudo-hyperbolic disc of radius $\frac12$ about $z$, and $m_\mu(z)=(1-|z|^2)^{-3}\mu(D(z))$. The following are equivalent, with constants that are
comparable independently of $\dim H$:
\begin{itemize}
\item[(a)] $\int_{\mathbb D}(d\mu f,f)\le C\|f\|^2$ for all $f\in H^2(H)$;
\item[(b)] there is a bounded analytic function $\Psi:\mathbb D\to B(H,H')$, $H'$ a Hilbert space, with
$m_\mu(z)\le\Psi'(z)^*\Psi'(z)$ for all $z\in\mathbb D$;
\item[(c)] there are $c>0$ and a bounded self-adjoint function $\varphi:\mathbb D\to B(H)$ of class $C^2$ with
$\partial\bar\partial\varphi\ge(\partial\varphi)^*(\partial\varphi)+c\,m_\mu$;
\item[(d)] $\mathbb E\int_0^\tau(m_\mu(B_t)F_t,F_t)\,dt\le C\,\mathbb E\|F_\tau\|^2$ for all $H$-valued conformal martingales $dF=G\,dB$ on the
filtration of a Brownian motion $B$ in $\mathbb D$, stopped at the exit time $\tau$.
\end{itemize}
\end{quote}
So the measures that embed analytic functions are, up to local averages, exactly those dominated by $\Psi'^*\Psi'(1-|z|^2)\,dA$ with a bounded
analytic $\Psi$. Without the quadratic term, (c) is equivalent to the finiteness of the Carleson intensity. For antianalytic functions the term is
$(\partial\varphi)(\partial\varphi)^*$; for harmonic functions both conditions are needed. For discrete measures (b) holds with constant one: if
$\sum(1-|z_j|^2)(A_jf(z_j),f(z_j))\le\|f\|^2$ on $H^2(H)$, then $A_j\le(1-|z_j|^2)^2\Psi'(z_j)^*\Psi'(z_j)$ with $\|\Psi\|_\infty\le1$.

\medskip\noindent\emph{Outline of the proof.} (b)$\Rightarrow$(a) is the Leibniz rule $\Psi'f=(\Psi f)'-\Psi f'$ and the Littlewood--Paley identity
(known). For (a)$\Rightarrow$(b) one separates: the measures dominated by some $\Psi'^*\Psi'$, $\|\Psi\|_\infty\le1$, form a convex set, since
contractions can be put in a column. A dual measure $\Lambda$ with $\sup_\Psi\int\operatorname{tr}(\Psi'd\Lambda\Psi'^*)\le1$ satisfies, by a
Hahn--Banach argument, $\int\psi'd\Lambda\psi'^*\le\int_{\mathbb T}\psi W\psi^*dm$ for analytic row functions $\psi$, with $W\ge0$,
$\int\operatorname{tr}W\le1$. Write $W=GG^*$ with an outer $G$ (Wiener--Masani) and put $\psi=\upsilon G^{-1}$; the Leibniz rule shows that $\Lambda$ is
dominated by $(1-|z|^2)^3GG^*$ on hyperbolic discs, and (a), applied to the columns of $G$, bounds $\int\operatorname{tr}(m_\mu d\Lambda)$.
(b)$\Rightarrow$(c): $\varphi=\varepsilon\Psi^*\Psi$. (c)$\Rightarrow$(d): It\^o's formula. A second proof of (a)$\Rightarrow$(c) gives an explicit
function: if $K$ is the reproducing kernel of $H^2(H)$ with the norm $\|f\|^2-\lambda\int(Mf,f)(1-|z|^2)dA$, $M$ a local average of $\mu$, then
$Q(z)=((1-|z|^2)K(z,z))^{-1}$ satisfies $\partial\bar\partial Q-(\bar\partial Q)Q^{-1}(\partial Q)\ge c\,m_\mu$; that is, $Q$ is a bounded Hermitian
metric whose curvature is at most $-c\,m_\mu$.

\medskip\noindent\emph{Corollary.} With a theorem of Rydhe \cite{Ry17}: for $\alpha>0$ the operator $D^\alpha\Gamma_\phi$ is bounded on $H^2(H)$ if and
only if $\|(D^{1+\alpha}\phi)(\bar z)x\|\le\|\Psi'(z)x\|$ for some bounded analytic $\Psi$.

\medskip\noindent\emph{What remains.} The conditions ask for an auxiliary function; a condition expressed directly through $\mu$ (a packing
condition) is not known, not even for the diagonal measures that correspond to the Carleson measures of $H^2(\mathbb D^2)$.
```

Bibliography entries for the sheet: \[Ry17\] as on the sheet; N. Wiener, P. Masani, *The prediction theory of multivariate stochastic processes, I*, Acta Math. 98 (1957), 111--150; H. Helson, D. Lowdenslager, *Prediction theory and Fourier series in several variables*, Acta Math. 99 (1958), 165--202; H.-K. Kwon, S. Treil, *Similarity of operators and geometry of eigenvector bundles*, Publ. Mat. 53 (2009), 417--438, arXiv:0712.0114; L. Lempert, *Noncommutative potential theory*, Anal. Math. 43 (2017), 603--627, arXiv:1610.03523.

## 17. Errata after the audit (22 December 2026)

No statement and no argument of Sections 1--11 changes. Corrections of credit, status and wording (hostile audit A, Section 6; blind reconstruction A, Section 8):

- E1. *Credit* (status paragraph, items 1 and 2; Section 2; Section 14). "The converse is the new point" is replaced by: the necessity of (b), and Theorem 2, are short consequences of the commutant lifting theorem of Sz.-Nagy and Foiaş; we did not find them in print. For discrete measures the embedding with constant $C$ holds if and only if there are analytic $\Theta_j$ with $\Theta_j(z_j)=A_j^{1/2}$ and $\sum_j\Theta_j(z)^*\Theta_j(z)\le C$ on $\mathbb D$ (operator Nevanlinna--Pick theorem; or the observation of Treil, Algebra i Analiz 1 (1989), no. 6, 200--234, that such embeddings are vectorial Hankel operators, with the theorem of Page, Trans. Amer. Math. Soc. 150 (1970), 529--539); then $\Psi=(b_{z_j}\Theta_j)_j$. A half-page proof of (a)⟹(b) for all measures and all $z$ is in `audit_hostile_A.md`, Section 2.2; it is the proof on the sheet. A third proof, with an explicit $\Psi$, is in `blind_reconstruction_A.md`, Section 5.
- E2. *Status.* The theorems are proved; the *problem* N010 is recorded as partial: an abstract characterization, of the type of the Nehari--Page theorem. In Section 13 the argument for "checkable" ("by the theorem this method never fails", "simple tests cannot suffice") is withdrawn. Conditions (b) and (c) are certificates, not tests for a given $\mu$. The failure of the reproducing kernel thesis excludes one test, not all.
- E3. In statements for the sheet, (a) is for polynomials $f$ with coefficients in $H$. For a general $f\in H^2(H)$ the integral against an operator measure needs a definition.
- E4. The radius $\frac12$ in $D(z)$ can be replaced by any fixed radius in $(0,1)$, with constants that depend on it.
- E5. Section 11, last paragraph: that finite Carleson intensity does not imply the *analytic* embedding if $\dim H=\infty$ is due to Nazarov, Pisier, Treil and Volberg (2002); see Rydhe, arXiv:1608.06728, Proposition 1.2. The example of the source is dyadic.
- E6. Section 14: the source was read by the auditor in two versions; the quotation on the sheet is correct. Rydhe's first name is Eskil.
- E7. (a)⟺(b)⟺(c) holds for every Hilbert space $H$; separability is used only in (d). In Theorem 3 the choice $\lambda=c/C_a$ presupposes $C_a>0$.
