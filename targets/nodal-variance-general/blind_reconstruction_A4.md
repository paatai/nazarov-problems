Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of `blind_statements_A4.md` (N225, Question 2)

Started 06:24 PT, 22 December 2026; first full version saved 06:53 PT, final version 07:02 PT. Statements file: md5 351eb477f9673d9419a9cbea6e5c60ec.

**Inputs.** Only the statements file. No hints file was used. Disclosure: before the rules were on my screen, one command printed the *names* of the files of the target folder (together with the rules). No other file of the folder was opened. The proofs below are my own; the literature was looked at only after they had been written (Section 12).

## Verdicts

| claim | verdict | where | remarks |
|---|---|---|---|
| 1 stabilisation of the jump | **VALID** | §3 | elementary topology |
| 2 (Theorem 15) (a), (b), (c) | **VALID** | §4, §5 | complete proof, both windows, both counts |
| 3 (Proposition 16) | **VALID** | §6 | |
| 4 (Corollary 18) | **VALID** | §7 | |
| 5 (Corollary 19) | **VALID** | §7 | |
| 6 (Theorem 20) (a), (b), (c) | **VALID** | §8 | |
| 7 (Lemma 8.1, Theorem 21) (a), (b) | **VALID** | §9 | |
| 8 (Theorem 22) (a)–(e) | **VALID** | §10 | complete proof; error $O(R^{2m-2+\varepsilon}+R^{2m-3\alpha})$ in (b), which is the claimed bound |
| 9 (Theorem C without (O), and for balls) | **VALID** | §11 | short proof |

No correction of the statements is needed. Remarks on their formulation: Section 13.

**Route in a few lines.** (i) The derivative of $P_sN_R$ ($P_s$ = Ornstein–Uhlenbeck) is $s\int K(x-\cdot)\,w_s(x)\,dv(x)$, $w_s(x)$ = conditional Kac–Rice density of the critical points at level $\ell$ weighted with the jump. (ii) $B(R)$ is by duality the norm of $\nu\mapsto\int K_x\,d\nu(x)$ from $\ell^2(L^1)$ to $\mathcal H$; with an integrable two-point bound this gives $\operatorname{Var}N_R\lesssim B(R)R^m$ and uniform smallness of the high chaoses. (iii) First and second chaos: $w_s$ stabilises away from the boundary. (iv) Chaoses $q\ge3$ are negligible if $B(R)\to\infty$, because $\int|K|^q=o(\int K^2)+O(1)$. (v) Normal limit: the operator norm of the second-chaos kernel is $O(B(R))+$ small. (vi) Theorem 20: $\partial_s$ of $\mathbb EN_R$ along $\sqrt{1-s}\,G_0+\sqrt s\,G_1$ is $\frac12\int\varphi_s\,d(\mu_1-\mu_0)$. (vii) Theorem 21: merge tree of $F$ on a cube; the arms are charged to local maxima on the boundary. (viii) Theorem 22: levels are averaged by Cameron–Martin shifts which are constant on balls (norm $\varrho^{\alpha/2}$); dyadic decomposition of the jump in the radius on which it is decided; near pairs are controlled by the second moment in Theorem 21, far pairs by the maximal correlation $(\varrho/r)^\alpha$ of distant balls.

---

## 1. Notation and the constant $B(R)$

$C$ denotes constants that do not depend on $R,x,y,s,t$. $K_x=K(x-\cdot)\in\mathcal H$, $\langle K_x,h\rangle=h(x)$ for $h\in\mathcal H$; $\zeta_h$ is the Gaussian variable with $h(q)=\mathbb E[\zeta_hF(q)]$; $\zeta_{K_x}=F(x)$. In the spectral representation $h(q)=\int e^{iq\xi}\hat h\,d\mu$, $\|h\|=\|\hat h\|_{L^2(\mu)}$, $K_x\leftrightarrow e^{-ix\xi}$. Elements of $\mathcal H$ are $C^3$. $\mathcal H$ is invariant under translations. $v$ is the sum of the Lebesgue (surface) measures on the pieces of dimension $\ge1$ of $\Lambda_R$ (open faces of the cube; interior and sphere for the ball); $\nabla_x,\nabla_x^2$ are derivatives along the piece of $x$ (on the sphere the covariant ones). $D$ is the Malliavin derivative, $P_s$ the Ornstein–Uhlenbeck operator $P_s\Psi=\mathbb E[\Psi(F^s)|F]$, $F^s=sF+\sqrt{1-s^2}F'$, so $P_s=\sum_qs^qJ_q$.

*Cells.* Let $(Q_z)$ be a partition of $\mathbb R^m$ into half-open cubes of diameter $\frac14$. At most $CR^m$ of them meet $\Lambda_R$, and at most $CR^{m-1}$ come within a fixed distance of $\partial\Lambda_R$ (constant depending on the distance).

**Lemma 1.** For $R\ge1$:
1. $\sum_z\sup_{Q_z\cap\Lambda_R}|h|^2\le CB(R)\|h\|^2$ for $h\in\mathcal H$; $B(cR)\le C_cB(R)$; $B(R)\ge K(0)$.
2. For a finite signed (complex) measure $\nu$ on $\Lambda_R$: $\big\|\int K_x\,d\nu(x)\big\|^2\le CB(R)\sum_z|\nu|(Q_z)^2$. For a Hilbert space $E$ and $D:\Lambda_R\to E$: $\big\|\int K_x\otimes D(x)\,dv(x)\big\|^2_{\mathcal H\otimes E}\le CB(R)\sum_z\big(\int_{Q_z}\|D\|dv\big)^2$. In particular, for random $w(x)$, $\mathbb E\big\|\int K_xw(x)dv(x)\big\|^2\le CB(R)\sum_z\mathbb E\big(\int_{Q_z}|w|dv\big)^2$.
3. Let $W_R(\theta)=R^{-m}\int\big|\int_{\Lambda_R}e^{ix(\xi-\theta)}dx\big|^2d\mu(\xi)$. Then $0\le W_R\le CB(R)$, $V_R=R^mW_R(0)$, $Q_R=R^m\int W_R\varphi^2d\mu$ for $\varphi\in L^2(\mu)$, and $\int W_R\,d\mu^{*(q-1)}=R^{-m}\iint_{\Lambda_R^2}K(x-y)^q\,dx\,dy$ for $q\ge2$.
4. Under (A): $B(R)=o(R^m)$; $\int_{|u|\le cR}K(u)^2du\le C_cB(R)$; and if $B(R)\to\infty$, then $\int W_R\,d\mu^{*(q-1)}=o(B(R))$ for every $q\ge3$.

*Proof.* 1. $\Lambda_R$ is covered by $C$ translates of $\mathsf C_R$, and the inequality defining $B(R)$ is translation invariant. In one translate choose $p_z\in Q_z\cap\mathsf C_R$, divide the $z$ into $C$ classes so that in each class the $p_z$ are 1-separated, and use $\sup_{Q_z}|h|\le\sup_{|q-p_z|\le1}|h|$. Doubling is a covering too; $h=K_p$ gives $B\ge K(0)$.
2. $\|\int K_xd\nu\|=\sup_{\|h\|\le1}|\int h\,d\nu|\le\sup_h\sum_z\sup_{Q_z\cap\Lambda_R}|h|\,|\nu|(Q_z)$; Cauchy–Schwarz and 1. For $E$-valued $D$ apply this to the coordinates $\langle D(x),e_i\rangle$, sum over $i$, and use Minkowski's inequality $\sum_i(\int|D_i|)^2\le(\int\|D\|)^2$. For random $w$ apply it for fixed $\omega$.
3. $W_R(\theta)=R^{-m}\|\int_{\Lambda_R}e^{-ix\theta}K_xdx\|^2$ (complexified), so $W_R\le CB(R)$ by 2. The other formulas are Fubini's theorem and the symmetry of $\mu$.
4. For points $q_p\in B(p,1)$, $p\in\mathcal P$, $\sum_p|h(q_p)|^2\le\|(K(q_p-q_{p'}))_{p,p'}\|_{op}\|h\|^2$, and the norm of the Gram matrix is at most $\max_p\sum_{p'}|K(q_p-q_{p'})|\le C_A+CR^m\sup_{|u|\ge A}|K(u)|$; $K\to0$. From 3 with $q=2$ (for a window $R'=cR$ large enough) and $W\le CB$: $\int_{|u|\le cR}K^2\le CB(R)$. For $q\ge3$: $R^{-m}\iint|K|^q\le C\int_{|u|\le CR}|K|^q\le C_A+\sup_{|u|\ge A}|K|^{q-2}\cdot C\int_{|u|\le CR}K^2\le C_A+C\sup_{|u|\ge A}|K|\,B(R)$ (normalise $K(0)=1$); divide by $B(R)\to\infty$, then let $A\to\infty$. $\square$

It follows that $V_R\le CB(R)R^m$, $Q_R\le CB(R)R^m\|\varphi\|^2_{L^2(\mu)}$.

---

## 2. The two-point bound (both windows)

For $x,y$ in one piece of dimension $k\ge1$, $0\le t<1$, let $I_t(x,y)=\varphi_t(x,y)\,\mathbb E[|\det\nabla^2_xF(x)||\det\nabla_y^2F^t(y)|\,|\,\mathcal A_{x,y}]$ as in Fact 3 (for the ball the same definition on the interior and on the sphere).

**Lemma 2.** Let (A) hold. With $r=|x-y|$, $e=\sqrt{1-t^2}$: for $r\le1$
$$I_t(x,y)\le C\,\min\big(1,r+\tfrac er\big)^2(r+e)^{-k}(e+r^3)^{-1},$$
and $I_t(x,y)\le C$ for $r\ge1$; $C$ does not depend on $R\ge1$. Hence there is $\mathsf g\in L^1(0,1)$ with $\sup_x\int_{|x-y|\le1}I_t(x,y)\,dv(y)\le\mathsf g(t)$ for all $R\ge1$.

*Proof.* *Flat pieces.* Let $\nabla$ be the gradient along the piece, $y=x+rv$. Put
$$\mathbf V=\Big(F(x),\ \nabla F(x),\ \frac{\nabla F^t(y)-\nabla F(x)}{r+e},\ \frac{F^t(y)-F(x)-\frac r2v\cdot(\nabla F(x)+\nabla F^t(y))}{e+r^3}\Big).$$
It is a linear image of $(F(x),\nabla F(x),F^t(y),\nabla F^t(y))$ with determinant $(r+e)^{-k}(e+r^3)^{-1}$. *The covariance matrix of $\mathbf V$ lies between $c$ and $C$ for all $(r,e)\in[0,1]^2\setminus0$, $v$.* If not, take a sequence. If $(r,e)$ does not tend to $0$, the limit is non-degenerate: for $e>0$ because of the independent noise $eF'$, for $e=0$, $r>0$ by (A). Let $(r,e)\to0$, $\frac r{r+e}\to a$, $\frac{r^3}{e+r^3}\to b$ (so $b=0$ if $a<1$). Since $1-t\le e^2$ and, by the trapezoidal rule, $F(y)-F(x)-\frac r2v\cdot(\nabla F(x)+\nabla F(y))=-\frac{r^3}{12}\partial_v^3F(0)+o(r^3)$ in $L^2$, $\mathbf V$ tends to
$$\big(F(0),\nabla F(0),\ a\,\partial_v\nabla F(0)+(1-a)\nabla F'(0),\ -\tfrac b{12}\partial_v^3F(0)+(1-b)F'(0)\big).$$
For $b=0$ this is non-degenerate because $(F,\nabla F,\partial_v\nabla F)(0)$ and $(F',\nabla F')(0)$ are non-degenerate and independent and $a^2+(1-a)^2\ge\frac12$; for $a=1$ because $(F,\nabla F,\partial_v\nabla F,\partial_v^3F)(0)$ is non-degenerate (A).

So $\varphi_t(x,y)\le C(r+e)^{-k}(e+r^3)^{-1}$; the condition $\mathcal A_{x,y}$ is $\mathbf V=(\ell,0,0,0)$, and given it all moments of the $C^3(B(x,2))$ norms of $F,F'$ are bounded (the regression on $\mathbf V$ has bounded coefficients). Under the condition, $r\partial_v\nabla F(x)=\nabla F(y)-\nabla F(x)+O(r^2\|F\|_{C^3})=-\nabla(F^t-F)(y)+O(r^2\|F\|_{C^3})$, and $\|F^t-F\|_{C^1}\le e(\|F\|+\|F'\|)$; so $|\partial_v\nabla F(x)|\le(r+\frac er)M$ with bounded moments of $M$, and $|\det\nabla^2F(x)|\le C|\partial_v\nabla F(x)||\nabla^2F(x)|^{k-1}$. The same for $F^t$ at $y$. This gives the bound for $r\le1$. For $r\ge1$ the covariance matrix of $(F,\nabla F)(x),(F^t,\nabla F^t)(y)$ is $t\,\Sigma_1+(1-t)\Sigma_0$, $\Sigma_t$ the matrices for $t=1,0$, both $\ge c$ by (A), compactness and the decay of $K,\partial K,\partial^2K$.

*Integrability.* For $t\le\frac12$, $I_t\le C$ (as $e\ge\frac12$). For $t\ge\frac12$, $dt\le2e\,de$, and
$\int_0^1\!\int_0^1e\,r^{k-1}\min(1,r+\frac er)^2(r+e)^{-k}(e+r^3)^{-1}dr\,de$ is finite: for $e\le r^2$ the integrand is $\le4r^{k-1}r^2r^{-k}$, integral $\le4\int r^3dr$; for $r^2\le e\le r$ it is $\le r^{-1}\cdot4e^2r^{-2}$, integral $\le\int\frac43dr$; for $e\ge r$ it is $\le r^{k-1}e^{-k}$, integral $\frac1k$.

*Spheres.* Use exponential coordinates of the sphere of radius $R\ge1$ at $x$ (unit normal $n$). With $\hat F=F\circ\exp_x$: $\partial_v\partial_w\hat F(0)=\partial_v\partial_wF-\frac1R\langle v,w\rangle\partial_nF$, $\partial_v^3\hat F(0)=\partial_v^3F-\frac3R\partial_v\partial_nF-\frac1{R^2}\partial_vF$. So $(\hat F,\nabla\hat F,\partial_v\nabla\hat F,\partial_v^3\hat F)(0)$ is a surjective linear image of $(F,\nabla F,\partial_v\nabla F,\partial_v^3F)(x)$, uniformly for $\frac1R\in[0,1]$. The compactness argument works with the additional compact parameters $n,\frac1R$; the frames at $y$ and the Hessians change by bounded invertible factors. $\square$

---

## 3. Claim 1

Let $g$ be as in the definition of the jump, $k$ the number of negative eigenvalues of $D^2g(0)$, $g_\pm=g\pm\varepsilon p$. $X_\pm$ stands for $\{g_\pm=0\}$ (LS) or $\{g_\pm\ge0\}$ (ES), $X_0$ for the same set of $g$. Let $b$ be a small closed ball about $0$ with $\partial b$ transversal to $\{g=0\}$, in which $g$ has the shape of its quadratic part; $\operatorname{supp}p\subset\operatorname{int}b$. For small $\varepsilon$, $0$ is a regular value of $g_\pm$ (the critical point near $0$ has the value $\pm\varepsilon p(0)+o(\varepsilon)$). So the components of $X_\pm$ are open and closed in $X_\pm$. $X_+$ and $X_-$ agree outside $\operatorname{supp}p$; so a component of one of them which does not meet $b$ is a component of the other one. *Only the components that meet $b$ count.* These consist of components of $X_\pm\cap b$ and of *outer pieces*: the components of $X_0\setminus\operatorname{int}b$ that meet $\partial b$. There are finitely many outer pieces, and they do not depend on $\varepsilon,p$. Let $B_r$ contain $b$ and all bounded outer pieces. If $\mathcal D\supset\bar B_r$ is bounded, a component that meets $b$ is contained in $\mathcal D$ if and only if it is bounded. Hence $\sigma^{\mathcal D}(g)$ equals
$$J_\infty(g)=\#\{\text{bounded components of }X_+\text{ meeting }b\}-\#\{\text{the same for }X_-\}.\tag{3.1}$$

*Values.* **ES.** $k=m$: $X_-\cap b=\emptyset$, $X_+\cap b$ is a small ball, $J_\infty=1$. $k\le m-2$: $X_\pm\cap b$ are connected and have the same outer pieces: $J_\infty=0$. $k=m-1$: $X_-\cap b$ has two pieces $P_1,P_2$, which are joined in $X_+$: $J_\infty=0$ if $P_1,P_2$ lie in one component of $X_-$; if they lie in $C_1\ne C_2$, then $J_\infty=1_{C_1,C_2\text{ bounded}}-1_{C_1\text{ bounded}}-1_{C_2\text{ bounded}}\in\{-1,0\}$.
**LS.** $J_\infty(-g)=-J_\infty(g)$. $k=m$: $1$; $k=0$: $-1$; $2\le k\le m-2$: both sets $X_\pm\cap b$ are connected, $0$. $k=m-1\ge2$: $X_+\cap b$ is connected, $X_-\cap b$ has two sheets; as before $J_\infty\in\{-1,0\}$. $k=1\le m-2$: by $g\to-g$. $m=2,k=1$: $X_0\cap\partial b=\{a_1,a_2,a_3,a_4\}$ in cyclic order, $g>0$ between $a_1,a_2$ and between $a_3,a_4$; inside $b$, $X_-$ joins $a_1a_2$ and $a_3a_4$, $X_+$ joins $a_2a_3$ and $a_4a_1$. The outer pieces are arcs, each joins two of the $a_i$ or is unbounded. Only neighbours are joined (if $a_1,a_3$ were joined, one of $a_2,a_4$ would be enclosed, and its arc could not end). No joined pair: $J_\infty=0$. One pair: $-1$ if it is $a_1a_2$ or $a_3a_4$ (a loop of $X_-$, all other components unbounded), $+1$ for $a_2a_3$ or $a_4a_1$. Two pairs: $(a_1a_2)(a_3a_4)$ gives $1-2$, $(a_2a_3)(a_4a_1)$ gives $2-1$. So $J_\infty\in\{-1,0,1\}$.

*$G^\ell$ is almost surely admissible.* $G^\ell$ is a $C^3$ Gaussian field. $\det D^2G^\ell(0)=0$ means $\partial_v\nabla G^\ell(0)=0$ for some unit $v$: $m$ equations with $m-1$ parameters, densities bounded uniformly in $v$ by (A). A critical point $y\ne0$ with value $0$: $m+1$ equations for $(G^\ell,\nabla G^\ell)(y)$ with $m$ parameters, densities locally bounded on $y\ne0$ by (A). By Bulinskaya's lemma both have probability $0$. $\square$

*Remarks used later.* $J_\infty(g\circ O)=J_\infty(g)$ for $O\in O(m)$. If $x$ is an interior point of $\Lambda_R$ with $F(x)=\ell$, $\nabla F(x)=0$, then the jump of Fact 1 is $\sigma_x(F)=\sigma^{\mathcal D}(F(x+\cdot)-\ell)$ with $\mathcal D=\operatorname{int}\Lambda_R-x$.

---

## 4. The derivative of $P_sN_R$

$N_R\in L^2$: each component contained in $\operatorname{int}\Lambda_R$ can be assigned injectively to a critical point (LS: a component is the outer boundary of exactly one domain of $\{F\ne\ell\}$, which lies in the convex window and contains an extremum; ES: a maximum), and Fact 2.

For $f\in C^3(\mathbb R^m)$, $0<s<1$, $f^s=sf+\sqrt{1-s^2}F'$ and $x$ in a piece of dimension $\ge1$ put
$$w_s(x;f)=p(\ell,0)\,\mathbb E\big[\sigma_x(f^s)|\det\nabla_x^2f^s(x)|\ \big|\ f^s(x)=\ell,\nabla_xf^s(x)=0\big],$$
$p$ the density of $(f^s(x),\nabla_xf^s(x))$; $\tilde w_s$ is the same without $\sigma_x$. $w_s(x)=w_s(x;F)$, $|w_s|\le\tilde w_s$.

**Lemma 3.** $D(P_sN_R)=s\int_{\Lambda_R}K_xw_s(x)\,dv(x)$ and $\mathbb E[\tilde w_s(x)\tilde w_s(y)]=I_{s^2}(x,y)$. Consequently, for $q\ge1$, $D J_q(N_R)=s^{1-q}\int K_xJ_{q-1}(w_s(x))\,dv(x)$, and for every set $\mathcal Q$ of orders and $0<t<1$
$$\sum_{q\in\mathcal Q}q\,t^{q-1}\,\mathbb E|J_qN_R|^2=\mathbb E\Big\|\int_{\Lambda_R}K_x\sum_{q\in\mathcal Q}J_{q-1}(w_{\sqrt t}(x))\,dv(x)\Big\|^2 .\tag{4.1}$$

*Proof.* Let $h\in\mathcal H$, $f\in C^3$. Consider $f^s+\epsilon h$, $0\le\epsilon\le\epsilon_0$. By Bulinskaya's lemma there are almost surely finitely many $(\epsilon,x)$, $x$ in a piece of dimension $k\ge1$, with $f^s(x)+\epsilon h(x)=\ell$, $\nabla_x(f^s+\epsilon h)(x)=0$ ($k+1$ equations, $k+1$ unknowns); almost surely at all of them $\nabla_x^2(f^s+\epsilon h)(x)$ is invertible (a null direction gives one more equation than unknowns, (A)), $h(x)\ne0$ (where $h=0\neq\nabla_xh$ there are only $k$ unknowns; where $h=0=\nabla_xh$ the equations do not contain $\epsilon$), $x$ is not critical along a piece of higher dimension, and the $\epsilon$ are different. By Fact 1, $\epsilon\mapsto N_R(f^s+\epsilon h)$ is constant between these $\epsilon$ and jumps by $\sigma_x\operatorname{sgn}h(x)$. (If $\psi=1$ near $x$, then $f^s+\epsilon h+\delta h\psi$ and $f^s+\epsilon h+\delta h$ are connected by a path without critical points of value $\ell$; so it does not matter that $h$ has no compact support.) The Kac–Rice formula in the variables $(\epsilon,x)$, with Jacobian $|h(x)||\det\nabla_x^2(f^s+\epsilon h)(x)|$ at the zeros, gives
$$\mathbb EN_R((f+\epsilon h)^s)-\mathbb EN_R(f^s)=\int_0^{s\epsilon}\int h(x)\,w_s\big(x;f+\tfrac{\epsilon'}sh\big)\,dv(x)\,d\epsilon' .$$
Put $f=F$, divide by $\epsilon$, let $\epsilon\to0$. $P_sN_R=\sum s^qJ_qN_R$ belongs to $\mathbb D^{1,2}$, so the left side tends to $\langle DP_sN_R,h\rangle$ in $L^1$; the right side tends to $s\int h\,w_s\,dv$ in $L^1$, because shifts in the direction $h$ are continuous from $L^2$ to $L^1$ (Cameron–Martin) and $\mathbb E\tilde w_s(x)^2=I_{s^2}(x,x)\le C_s$. The formula for $\mathbb E[\tilde w_s(x)\tilde w_s(y)]$ holds since, for independent copies $F',F''$, $(sF+\sqrt{1-s^2}F',sF+\sqrt{1-s^2}F'')$ has the law of $(F,F^{s^2})$. The rest follows from $DJ_q=J_{q-1}D$, $\mathbb E\|DJ_q\Psi\|^2=q\,\mathbb E|J_q\Psi|^2$ and orthogonality. $\square$

**Corollary 4.** $\sum_qqt^{q-1}\mathbb E|J_qN_R|^2\le CB(R)R^m\mathsf g(t)$; $\operatorname{Var}N_R\le CB(R)R^m$ for $R\ge1$; and there are $\tau_Q\to0$, independent of $R$, with $\sum_{q\ge Q}\mathbb E|J_qN_R|^2\le\tau_QB(R)R^m$.

*Proof.* (4.1) with all orders, Lemma 1.2 and $\mathbb E(\int_{Q_z}\tilde w_sdv)^2\le C\sum_\Phi\iint_{(Q_z\cap\Phi)^2}I_t\,dv\,dv\le C\mathsf g(t)$ (Lemma 2). Integrate over $t$; $\int_0^1qt^{q-1}dt=1$. If $(1-\delta)^Q\le\frac12$, then $\int_{1-\delta}^1qt^{q-1}dt\ge\frac12$ for $q\ge Q$, so the tail is at most $2CB(R)R^m\int_{1-\delta}^1\mathsf g\,dt$. $\square$

---

## 5. Claim 2

Fix $s\in(0,1)$. Let $w_{s,\infty}(x)$ be defined like $w_s(x)$ for an interior point, with $\sigma_x$ replaced by $J_\infty(f^s(x+\cdot)-\ell)$. This is a stationary process on $\mathbb R^m$.

**Lemma 5.** $\mathbb E|w_s(x)-w_{s,\infty}(x)|^2\le\omega_s(\operatorname{dist}(x,\partial\Lambda_R))$ for interior points $x$, with $\omega_s$ bounded, independent of $R$, and $\omega_s(\varrho)\to0$ as $\varrho\to\infty$.

*Proof.* As in Lemma 3 the left side is at most $\varphi_{s^2}(x,x)\mathbb E[\Delta(F_1)\Delta(F_2)|U_1(x)=U_2(x)=(\ell,0)]$, $\Delta=|\sigma_x-J_\infty||\det D^2|$, $(F_1,F_2)=(F,F^{s^2})$. Write $F_2=s^2F_1+\sqrt{1-s^4}F''$ with $F''$ independent of $F_1$. The two conditions fix $U_1(x)$ and $U''(x)$; so under them $F_1(x+\cdot)-\ell$ has exactly the law of $G^\ell$, and so has $F_2(x+\cdot)-\ell$ by symmetry. By Claim 1 the probability that $\sigma_x\ne J_\infty$ is at most $\mathbb P(\exists\,\mathcal D\supset B_\varrho\text{ bounded open}:\sigma^{\mathcal D}(G^\ell)\ne J_\infty(G^\ell))\to0$. Hölder's inequality. $\square$

**(a), first chaos.** $a_R(x):=\mathbb Ew_s(x)$; $J_1N_R=\int F(x)a_R(x)\,dv(x)$ by Lemma 3 with $q=1$ (so $a_R$ does not depend on $s$); $\mathbb Ew_{s,\infty}(x)=p_U(\ell,0)\mathbb E[J_\infty(G^\ell)|\det D^2G^\ell(0)|]=c(\ell)$. $d(x)=a_R(x)-c(\ell)1_{\operatorname{int}\Lambda_R}(x)$ is bounded and tends to $0$ as $\operatorname{dist}(x,\partial\Lambda_R)\to\infty$; so $\sum_z(\int_{Q_z}|d|dv)^2=o(R^m)$ and by Lemma 1.2
$$\mathbb E\Big|J_1N_R-c(\ell)\int_{\Lambda_R}F\Big|^2=\Big\|\int K_xd(x)dv(x)\Big\|^2=o(B(R)R^m).$$

**(a), second chaos.** Since $\mathbb E[\zeta_h|F^s]=s\,\zeta_h(F^s)$, $J_1(w_s(x))=s\,\zeta_{A_R(x)}$ with $A_R(x)\in\mathcal H$,
$$\langle A_R(x),h\rangle=p(\ell,0)\,\mathbb E\big[\sigma_x(F)|\det\nabla_x^2F(x)|\,\zeta_h\ \big|\ F(x)=\ell,\nabla_xF(x)=0\big],\tag{5.1}$$
and $J_1(w_{s,\infty}(x))=s\,\zeta_{\tau_xA}$, where $\tau_xA=A(\cdot-x)$ and $A\in\mathcal H$ is given by (5.1) at $x=0$ with $J_\infty(F-\ell)$ in place of $\sigma_x$. Let $\varphi\in L^2(\mu)$ be the spectral function of $A$. $A$ is a real function, and $A(-y)=A(y)$ because $F(-\cdot)$ has the law of $F$ and $J_\infty,|\det|,(\ell,0)$ are invariant; so $\varphi$ is real and even, and it depends only on $\mu,\ell,\star$. For bounded even $b$ the variable $(M_bF)(0)$ has the spectral function $b$; hence $\int\varphi b\,d\mu=\langle A,h_b\rangle$ is the asserted conditional expectation; $b=1$ gives $\ell c(\ell)$. By (4.1) with $\mathcal Q=\{2\}$,
$$\mathbb E|J_2N_R|^2=\tfrac12\Big\|\int_{\Lambda_R}K_x\otimes A_R(x)\,dv(x)\Big\|^2_{\mathcal H\otimes\mathcal H}.\tag{5.2}$$
$\|A_R(x)-\tau_xA\|\le s^{-1}\omega_s(\operatorname{dist}(x,\partial\Lambda_R))^{1/2}$ in the interior and $\|A_R\|\le C$; by Lemma 1.2 the norm in (5.2) changes by $o((B(R)R^m)^{1/2})$ if $A_R(x)dv$ is replaced by $\tau_xA\,dx$. And
$$\Big\|\int_{\Lambda_R}K_x\otimes\tau_xA\,dx\Big\|^2=\iint K(x-y)\int e^{-i(x-y)\xi}\varphi(\xi)^2d\mu(\xi)\,dx\,dy=Q_R\le CB(R)R^m .$$
So $\operatorname{Var}J_2(N_R)=\frac12Q_R+o(B(R)R^m)$. The bounds for $B$, $V_R$, $Q_R$, $\operatorname{Var}N_R$ are in Lemma 1 and Corollary 4. This proves (a).

**(b)** Let $B(R)\to\infty$ and $q\ge3$. Put $\eta_x=J_{q-1}(w_{s,\infty}(x))$, $s=\frac12$; $\eta_x$ is stationary, $\mathbb E[\eta_x\eta_y]=(q-1)!\int e^{i(x-y)(\xi_1+\dots+\xi_{q-1})}|\kappa|^2d\mu^{\otimes(q-1)}$ with a kernel $\kappa\in L^2(\mu^{\otimes(q-1)})$. By (4.1), Lemma 5 and Lemma 1.2
$$q\,s^{2q-2}\,\mathbb E|J_qN_R|^2\le2\,\mathbb E\Big\|\int_{\Lambda_R}K_x\eta_x\,dx\Big\|^2+o(B(R)R^m),\qquad\mathbb E\Big\|\int_{\Lambda_R}K_x\eta_x\,dx\Big\|^2=(q-1)!\,R^m\int W_R(\xi_1+\dots+\xi_{q-1})|\kappa|^2d\mu^{\otimes(q-1)}.$$
Split at $|\kappa|^2=L$: the integral is at most $L\int W_R\,d\mu^{*(q-1)}+CB(R)\int_{|\kappa|^2>L}|\kappa|^2$. The first term is $o(B(R))$ by Lemma 1.4; let $L\to\infty$ afterwards. So $\mathbb E|J_qN_R|^2=o(B(R)R^m)$ for every fixed $q\ge3$, and with the uniform tail bound of Corollary 4, $\sum_{q\ge3}\mathbb E|J_qN_R|^2=o(B(R)R^m)$. With (a) and $V_R\le CB(R)R^m$ (cross term) we get (b).

**(c)** Now $N_R-\mathbb EN_R=J_1+J_2+o_{L^2}((B(R)R^m)^{1/2})$ and $\operatorname{Var}N_R\ge c'B(R)R^m$. Let $T_R$ be the self-adjoint Hilbert–Schmidt operator on $\mathcal H$ with $\langle DJ_2N_R,h\rangle=\zeta_{T_Rh}$; by Lemma 3, $T_Rh=\int h(x)A_R(x)\,dv(x)$. *Claim: $\|T_R\|_{op}=o((B(R)R^m)^{1/2})$.* Let $\varphi_L=\varphi1_{|\varphi|\le L}$ and $A^L$ the element with spectral function $\varphi_L$. The operator $T_R^Lh=\int_{\Lambda_R}h(x)\tau_xA^Ldx$ differs from $T_R$ in Hilbert–Schmidt norm by at most $o((BR^m)^{1/2})+C(BR^m)^{1/2}\|\varphi-\varphi_L\|_{L^2(\mu)}$ (Lemma 1.2). And $\langle T_R^Lh,h'\rangle=\int_{\Lambda_R}h(x)h'_L(x)dx$, where $h'_L$ has the spectral function $\varphi_L\hat h'$ up to conjugation, $\|h_L'\|\le L\|h'\|$; by Lemma 1.1 $|\langle T^L_Rh,h'\rangle|\le CB(R)L\|h\|\|h'\|$, and $B(R)=o((B(R)R^m)^{1/2})$ since $B(R)=o(R^m)$. Let $R\to\infty$, then $L\to\infty$.
Diagonalise $T_R$: $J_1+J_2=\sum_j(b_jX_j+\frac{\lambda_j}2(X_j^2-1))$ with independent standard $X_j$ and $\max|\lambda_j|=o(\sigma_R)$, $\sigma_R^2=\sum(b_j^2+\frac{\lambda_j^2}2)$. For fixed $u$ and $\theta=u/\sigma_R$,
$$\log\mathbb Ee^{i\theta(J_1+J_2)}=\sum_j\Big[-\tfrac{i\theta\lambda_j}2-\tfrac12\log(1-i\theta\lambda_j)-\tfrac{\theta^2b_j^2}{2(1-i\theta\lambda_j)}\Big]=-\tfrac{\theta^2}2\sum_j\big(b_j^2+\tfrac{\lambda_j^2}2\big)(1+o(1))\to-\tfrac{u^2}2 .\qquad\square$$

---

## 6. Claim 3

*Counting along faces.* Let a cube grid of mesh $r\ge1$ be given and let $\Gamma$ be a component of $\{F=\ell\}$ or $\{F\ge\ell\}$ in $\operatorname{int}\Lambda_R$ that is not contained in the interior of a grid cube. Then $\Gamma$ meets a closed face; take one of minimal dimension $k<m$. If $k=0$, $\Gamma$ contains a vertex. If $k\ge1$, $\Gamma$ meets the open face $\Phi$ in a compact set, which contains components of the level (excursion) set of $F|_\Phi$; to these one assigns injectively critical points of $F|_\Phi$ as in Section 4 (for $k=1$, LS: zeros on an edge, at most one more than the number of critical points). So the number of these $\Gamma$ is at most $\sum_\Phi(1+N_{\rm crit}(F|_\Phi))$ over the faces that meet $\Lambda_R$. By the Kac–Rice formula $\mathbb EN_{\rm crit}(F|_\Phi)\le C|\Phi|$.

*Existence.* Let $n$ be the number of grid cubes inside $\Lambda_R$, $N^{(i)}$ the counts in them. The components inside $\Lambda_R$ which are contained in one of the other grid cubes number at most $N_{\rm crit}$ of a layer of volume $CrR^{m-1}$. So
$$\big|\mathbb EN_{\Lambda_R}-n\,\mathbb EN_{[0,r]^m}\big|\le C\big(R^mr^{-1}+R^{m-1}r\big),\qquad n=|\Lambda_R|r^{-m}+O(R^{m-1}r^{1-m}).$$
Divide by $|\Lambda_R|$ and let $R\to\infty$: $|\limsup-\liminf|\le C/r$. So the limit $\nu_\star(\ell)$ exists, is the same for both windows, and $\big|r^{-m}\mathbb EN_{[0,r]^m}-\nu_\star(\ell)\big|\le C/r$, where $C$ depends only on bounds for the mean numbers of critical points on faces.

*Dependence on the level.* $N_R(\ell)$ is the count of $F-\ell$ at level $0$; if $\ell$ increases through a critical value (along a piece), $N_R$ changes by $-\sigma_x$. With the Kac–Rice formula for the critical points with value in $(\ell_1,\ell_2)$ and mark $\sigma_x$,
$$\mathbb EN_R(\ell_2)-\mathbb EN_R(\ell_1)=-\int_{\ell_1}^{\ell_2}\int_{\Lambda_R}a_R(x;\ell)\,dv(x)\,d\ell,$$
$a_R(x;\ell)$ as in Section 5. $|a_R(x;\ell)|\le C(1+|\ell|)^me^{-c\ell^2}$, and $a_R(x;\ell)\to c_\star(\ell)$ away from the boundary. Divide by $|\Lambda_R|$: $\nu_\star(\ell_2)-\nu_\star(\ell_1)=-\int_{\ell_1}^{\ell_2}c_\star$. So $\nu_\star$ is Lipschitz, $\nu_\star'=-c_\star$ almost everywhere, and everywhere on intervals of continuity. If $\ell_2>\max_{\Lambda_R}F$, then $N_R(\ell_2)=0$; so $N_R(\ell)$ is at most the number of critical points along the pieces with value $>\ell$, and $\nu_\star(\ell)\le C\int_\ell^\infty(1+|u|)^me^{-cu^2}du\to0$. For LS, $F\sim-F$ and $J_\infty(-g)=-J_\infty(g)$ give $c_{\rm LS}(-\ell)=-c_{\rm LS}(\ell)$; so $c_{\rm LS}(0)=0$. $\square$

*Positivity.* Suppose that some $h\in\mathcal H$ is positive in a bounded domain $G$ and vanishes on $\partial G$ with $\nabla h\ne0$ there. This is so if $\mu$ is the uniform measure on a sphere about $0$ ($h=K$ is radial, $K(0)>0$, and it has a simple first zero), and if $\mathcal H\supset C_c^\infty(\mathbb R^m)$. Then $\nu_{\rm LS}(0)>0$ and $\nu_{\rm ES}(0)>0$. $\hfill(6.1)$ Indeed there are a ball $B$ and $\eta>0$ such that $\{g=0\}$ and $\{g\ge0\}$ have components inside $B$ whenever $\|g-h\|_{C^1(B)}<\eta$. $\mathbb P(\|F\|_{C^1(B)}<\eta T)>0$ for large $T$, and the law of $F-Th$ is equivalent to that of $F$ (Cameron–Martin); so $F$ has a component in $B$ with positive probability; use disjoint translates of $B$.

---

## 7. Claims 4 and 5

**Claim 4.** Let $q_z\in Q_z$ for the cells of a grid of diameter $\le\frac14$ that meet $\mathsf C_{R}$. The norm of the matrix $(K(q_z-q_{z'}))$ is at most $\max_z\sum_{z'}|K(q_z-q_{z'})|\le C\int_{[-2R,2R]^m}\sup_{|w|\le2}|K(u+w)|\,du$. Since $\sum_p\sup_{|q-p|\le1}|h|^2\le C\sum_z\sup_{Q_z\cap\mathsf C_R}|h|^2$ and $\sum_z|h(q_z)|^2\le\|(K(q_z-q_{z'}))\|_{op}\|h\|^2$, the hypothesis gives $B(R)\le CR^{-m}V_R$, and with $V_R\le CB(R)R^m$: $B(R)R^m\asymp V_R$, $B(R)\to\infty$. By Claim 2 (a), (b),
$$\mathbb E\Big|N_R-\mathbb EN_R-c(\ell)\int_{\Lambda_R}F\Big|^2=\tfrac12Q_R+o(B(R)R^m).$$
Here $\int W_Rd\mu=R^{-m}\iint_{\Lambda_R^2}K(x-y)^2\le C\int_{[-2R,2R]^m}K^2\le C_A+C\sup_{|u|\ge A}|K|\int_{[-2R,2R]^m}|K|\le C_A+C\sup_{|u|\ge A}|K|\,B(R)$, so $\int W_Rd\mu=o(B(R))$. Since $0\le W_R\le CB(R)$ and $\varphi^2\in L^1(\mu)$, $Q_R=R^m\int W_R\varphi^2d\mu=o(B(R)R^m)=o(V_R)$ (split at $\varphi^2=L$). This proves the first statement.
If $K(x)=(1+o(1))|x|^{-\alpha}L(|x|)$, $0<\alpha<m$, Karamata's theorem gives $\int_{[-2R,2R]^m}\sup_{|w|\le2}|K(u+w)|du\le CR^{m-\alpha}L(R)$ (the sup changes the asymptotics only by a factor $1+o(1)$) and, with Potter's bounds for the domination, $V_R\sim R^{2m-\alpha}L(R)\iint_{W^2}|x-y|^{-\alpha}$. So the hypotheses hold, and $\operatorname{Var}N_R=c(\ell)^2V_R+o(V_R)$ is the last assertion (for $c(\ell)=0$ it says that the limit is $0$). $\square$

**Claim 5.** *Upper bound for $B$.* For every finite measure
$$B(R)\le CR^m\sum_{z\in\mathbb Z^m}\ \sup_{\theta\in z+[0,1]^m}\mu(B(\theta,\tfrac1R)).\tag{7.1}$$
By duality we need $\int|a(\xi)|^2d\mu\le\text{(right side)}\cdot\sum|a_p|^2$ for $a(\xi)=\sum a_pe^{iq_p\xi}$ with 1-separated $q_p\in\mathsf C_R$ (divide the points into $C$ classes). $a=a*\eta_R$ with $\eta_R(\xi)=R^m\eta(R\xi)$, $\eta$ a Schwartz function with $\hat\eta=1$ on the unit cube; so $|a|^2\le C|a|^2*|\eta_R|$, $\int|a|^2d\mu\le C\int|a|^2(|\eta_R|*\mu)$. $|\eta_R|*\mu(\zeta)\le C_NR^m\sum_{l\in\mathbb Z^m}(1+|l|)^{-N}\mu(B(\zeta+\frac lR,\frac1R))$ and $\int_{z+[0,1]^m}|a|^2\le C\sum|a_p|^2$ (separated frequencies). Sum over $z$.

For $\mu=\rho\,d\xi+a\sigma_M$: $\sigma_M(B(\theta,\frac1R))\le CR^{-d_0}$, so $B(R)\le C(1+R^{m-d_0})\le CR^{m-d_0}$. If $a=0$ $\sigma_M$-a.e., then $B$ is bounded, $\operatorname{Var}N_R=O(R^m)=o(R^{2m-d_0})$ and $\mathfrak q=0$. Let $a\not\equiv0$. At a Lebesgue point $\omega\in M$ of $a$ with $a(\omega)>0$ let $h$ have the spectral function $1_{B(\omega,\frac cR)\cup B(-\omega,\frac cR)}$, $c$ small: $|h(x)-2\mu(B(\omega,\frac cR))\cos x\cdot\omega|\le\frac14\mu(B(\omega,\frac cR))$ on $\mathsf C_R$, $\|h\|^2=2\mu(B(\omega,\frac cR))$; so $B(R)\ge c'R^{m-d_0}\to\infty$ and Claim 2 (b) applies.

*$V_R=o(R^{2m-d_0})$.* The part $\rho$ gives $O(R^m)$. Let $\Pi(\zeta)$ be a majorant of $\sup_{|\zeta'-\zeta|\le1}|\hat1_W(\zeta')|^2$: $C\prod_j(1+|\zeta_j|)^{-2}$ for the cube, $C(1+|\zeta|)^{-m-1}$ for the ball; $\Pi\in L^1(\mathbb R^m)$. For $\theta\in\mathbb R^m$ and $\varrho\ge0$, covering $M$ by balls of radius $\frac1R$,
$$R^{d_0}\int_{\{\eta\in M:|\eta-\theta|\ge\varrho/R\}}|\hat1_W(R(\eta-\theta))|^2d\sigma_M(\eta)\le C\int_{|\zeta|\ge\varrho-2}\Pi(\zeta)\,d\zeta.\tag{7.2}$$
As $0\notin M$, (7.2) with $\theta=0$ and $\varrho=cR$ gives $\int_M|\hat1_{\Lambda_R}|^2a\,d\sigma_M=R^{2m-d_0}\cdot o(1)$.

*$Q_R$.* $R^{d_0-m}W_R(\xi)=R^{d_0-2m}\int|\hat1_{\Lambda_R}(\eta-\xi)|^2d\mu(\eta)$ is bounded. The part $\rho$ contributes $O(R^{d_0-m})$. If $\xi\notin M$, the limit is $0$ by (7.2). If $\xi\in M$ is a Lebesgue point of $a$, the part $|\eta-\xi|\ge\varrho/R$ is small for large $\varrho$ by (7.2), and in $B(\xi,\varrho/R)$ the $C^1$ manifold $R(M-\xi)$ converges to $T_\xi M$; so $R^{d_0-m}W_R(\xi)\to a(\xi)\int_{T_\xi M}|\hat1_W|^2=a(\xi)q(T_\xi M)$. By dominated convergence ($\varphi^2\in L^1(\mu)$; $\mu$ restricted to $M$ is $a\sigma_M$)
$$R^{d_0-2m}Q_R=\int R^{d_0-m}W_R\,\varphi^2d\mu\to\int_M\varphi^2a^2q(T_\omega M)\,d\sigma_M .$$
So $\operatorname{Var}N_R/R^{2m-d_0}\to\mathfrak q$. If $\mathfrak q>0$, the hypothesis of Claim 2 (c) holds.

*Uniform measure on the sphere.* (A) holds. $F$ is isotropic and $J_\infty$, $|\det|$ are invariant under $O(m)$; so $\varphi$ is constant on the sphere, $\varphi=\int\varphi d\mu=\ell c(\ell)$, and $Q_R=\ell^2c(\ell)^2\iint_{\Lambda_R^2}K(x-y)^2$. By the above (with $\varphi=1$) the double integral is $\sim R^{m+1}\int_Ma^2q(T_\omega M)d\sigma_M$, a positive multiple of $R^{m+1}$; $c(\ell)^2V_R=o(R^{m+1})$. If $\ell c(\ell)=0$ for almost all $\ell$, then $\nu_\star$ is constant by Claim 3, so $\nu_\star\equiv0$, which contradicts (6.1). $\square$

---

## 8. Claim 6

**(a)** Let $G_0,G_1$ be independent fields with spectral measures $\mu_0,\mu_1$ and $F_s=\sqrt{1-s}\,G_0+\sqrt s\,G_1$; its spectral measure is $\mu_s$. ($G_0,G_1$ have $C^3$ paths: for $|\alpha|\le3$ the $L^2$ increments of $\partial^\alpha G_i$ are at most $C_s$ times those of $\partial^\alpha F_s$, and by Fernique's theorem a stationary Gaussian field whose increments are dominated by those of a continuous stationary one is continuous.) For $0<s<1$ the even function $b_s=\frac{d(\mu_1-\mu_0)}{d\mu_s}$ is bounded, $|b_s|\le\frac1{\min(s,1-s)}$. From $\mathbb E[\partial_sF_s(x)F_s(y)]=\frac12(K_1-K_0)(x-y)=\frac12\mathbb E[(M_{b_s}F_s)(x)F_s(y)]$,
$$\mathbb E[\partial_sF_s(x)\,|\,F_s]=\tfrac12(M_{b_s}F_s)(x).\tag{8.1}$$
Suppose first $\mu_0\ne0\ne\mu_1$. Then $(F_s(x),\nabla F_s(x),\partial_sF_s(x))$ is non-degenerate: a relation $\partial_sF_s(0)=\alpha F_s(0)+\beta\cdot\nabla F_s(0)$ would give, comparing the parts in $G_0$ and in $G_1$, $\alpha=-\frac1{2(1-s)}$ and $\alpha=\frac1{2s}$. So by Bulinskaya's lemma almost surely the path $s\mapsto F_s$, $s\in[s_1,s_2]$, has finitely many pairs $(s,x)$ with $F_s(x)=\ell$, $\nabla_xF_s(x)=0$, at different $s$, with $\nabla_x^2F_s(x)$ invertible and $\partial_sF_s(x)\ne0$; there $N_R$ jumps by $\sigma_x(F_s)\operatorname{sgn}\partial_sF_s(x)$. Kac–Rice in $(s,x)$, Jacobian $|\partial_sF_s(x)||\det\nabla_x^2F_s(x)|$, and (8.1) give
$$\mathbb EN_R(F_{s_2})-\mathbb EN_R(F_{s_1})=\tfrac12\int_{s_1}^{s_2}\!\int_{\Lambda_R}p^{(s)}(\ell,0)\,\mathbb E\big[\sigma_x(F_s)|\det\nabla_x^2F_s(x)|(M_{b_s}F_s)(x)\,\big|\,F_s(x)=\ell,\nabla_xF_s(x)=0\big]dv(x)\,ds .$$
The integrand is bounded for $s\in[s_1,s_2]$, $R\ge1$, and for $x$ far from the boundary it tends to the constant of Claim 2 (a) with $b=b_s$, i.e. to $\int\varphi_sb_sd\mu_s=\int\varphi_sd(\mu_1-\mu_0)$. Divide by $|\Lambda_R|$, $R\to\infty$.
If $\mu_0=0$: $\nu(s)=\nu^{G_1}(\ell/\sqrt s)$, and by scaling $c^{F_s}(\ell)=s^{-1/2}c^{G_1}(\ell/\sqrt s)$; by Claim 3 $\nu(s_2)-\nu(s_1)=\int_{s_1}^{s_2}\frac{\ell}{2s^{3/2}}c^{G_1}(\frac\ell{\sqrt s})ds=\int\frac{\ell c^{F_s}(\ell)}{2s}ds=\frac12\int\!\!\int\varphi_sd\mu_1ds$. The case $\mu_1=0$ is the same. $\square$

**(b)** *$\nu$ is continuous on $[0,1]$* if (A) holds for all $s\in[0,1]$. $F_s\to F_{s_0}$ in $C^3$ on compact sets; so $N_R(F_s)\to N_R(F_{s_0})$ (Fact 1 (i)) and $N_{\rm crit}(F_s)\to N_{\rm crit}(F_{s_0})$ in $\Lambda_R$ almost surely, $\mathbb EN_{\rm crit}(F_s)$ is continuous (Kac–Rice), hence $N_{\rm crit}(F_s)$ and $N_R(F_s)\le N_{\rm crit}(F_s)$ are uniformly integrable and $\mathbb EN_R(F_s)$ is continuous. The estimate $|r^{-m}\mathbb EN_{[0,r]^m}-\nu|\le\frac Cr$ of Section 6 is uniform in $s\in[0,1]$. So $\nu$ is a uniform limit of continuous functions.
By Claim 5, $R^{-(2m-d_0)}\operatorname{Var}N_R(F_s)\to\mathfrak q(s)=\frac12\int_M\varphi_s^2a_s^2q(T_\omega M)d\sigma_M$, $a_s=(1-s)a_0+sa_1$, for every $s\in[0,1]$. $q(V)>0$ for every $V$ ($\hat1_W$ is continuous and $\hat 1_W(0)=|W|$). If $\mathfrak q(s)=0$, then $\varphi_s=0$ $\mu_s$-almost everywhere, and $\int\varphi_sd(\mu_1-\mu_0)=0$. If this were so for almost all $s$, $\nu$ would be constant on $(0,1)$ by (a) and on $[0,1]$ by continuity, a contradiction. So $\{s\in(0,1):\mathfrak q(s)>0\}$ (measurable as the set where a limit of measurable functions is positive) has positive measure, and for its elements the normal limit follows from Claim 5. $\square$

**(c)** $M$ is the union of the two spheres; (A) holds for all $s\in[0,1]$. $\nu(1)=\lambda^m\nu(0)$ because $G_\lambda\sim G_1(\lambda\,\cdot)$, and $\nu(0)>0$ by (6.1). $\nu$ is continuous by (b). On compact subsets of $(0,1)$ $|\int\varphi_sd(\mu_1-\mu_0)|\le\|\varphi_s\|_{L^2(\mu_s)}\|b_s\|_{L^2(\mu_s)}$ is bounded; so $\nu$ is locally Lipschitz by (a), and $\nu'(s)=\frac12\int\varphi_sd(\mu_1-\mu_0)$ for almost every $s$. By isotropy $\varphi_s$ is a constant $\alpha_s$ on the unit sphere and $\beta_s$ on the sphere of radius $\lambda$. $c_{\rm LS}(0)=0$ and $\ell=0$ give $\int\varphi_sd\mu_s=(1-s)\alpha_s+s\beta_s=0$, and $\frac12(\beta_s-\alpha_s)=\nu'(s)$. Hence $\alpha_s=-2s\nu'(s)$, $\beta_s=2(1-s)\nu'(s)$ and
$$\tfrac12Q_R=\tfrac12\iint\Big[(1-s)^2\alpha_s^2K_1^2+s^2\beta_s^2K_\lambda^2+s(1-s)(\alpha_s^2+\beta_s^2)K_1K_\lambda\Big](x-y)\,dx\,dy=2s^2(1-s)^2\nu'(s)^2\iint(K_1^2+K_\lambda^2)+o(R^{m+1}):$$
the mixed term is $R^{m}\int W_R^{(\lambda)}d\mu_{(1)}$, $W^{(\lambda)}_R$ formed with the uniform measure on the sphere of radius $\lambda$, which is $o(R^{m+1})$ by (7.2) since the spheres have positive distance. $c(0)^2V_R=0$. By Claim 2 (b) the formula for $\operatorname{Var}N_R(F_s)$ follows for almost every $s$. Since $\nu$ is not constant and is absolutely continuous on compact subsets of $(0,1)$ and continuous on $[0,1]$, $\nu'\ne0$ on a set of positive measure; for almost every such $s$ the limit $\mathfrak q(s)$ is positive and Claim 5 gives the normal limit. $\square$

---

## 9. Claim 7

**(a)** Let $g$ be as stated, $b,g_\pm,X_\pm$ as in Section 3, $k$ the number of negative eigenvalues of $D^2g(0)$. For $\varrho$-regular $g$ and small $\varepsilon$ the sets $\{g>\varepsilon\}$ and $\{g_->0\}$ in $\bar B_\varrho$ are isotopic with $\partial B_\varrho$ fixed as a set (the functions $g-\varepsilon((1-\theta)+\theta p)$ have no critical point of value $0$ in $\bar B_\varrho$ or along $\partial B_\varrho$); so "for all small $\varepsilon$" in the definition of $\mathsf T_\varrho$ is the same as "for one small $\varepsilon$", and one may use $\{g_-\ge0\}$ there. A component of $X_\pm\cap\bar B_\varrho$ which does not meet $\partial B_\varrho$ is a component of $X_\pm$.

*Excursion sets.* By Section 3 only $k=m-1$ (exactly one positive eigenvalue) has to be considered. $g\notin\mathsf T_\varrho$ leaves two cases. (i) $P_1,P_2$ lie in one component of $X_-\cap\bar B_\varrho$. Then $J_\infty=0$. (ii) They lie in different ones, and one of these, say that of $P_1$, does not meet $\partial B_\varrho$. Then it is a bounded component of $X_-$, different from that of $P_2$; $J_\infty=-1$. Both cases are visible in $g|_{\bar B_\varrho}$. For bounded open $\mathcal D\supset\bar B_\varrho$ the same computation with "contained in $\mathcal D$" instead of "bounded" gives $\sigma^{\mathcal D}(g)=J_\infty$: in case (i) $0$; in case (ii), if $P_2$'s component is contained in $\mathcal D$, $1-2$, otherwise $0-1$.

*Level sets, $m\ge3$.* $k=m,0$ or $2\le k\le m-2$: $\sigma^{\mathcal D}=1,-1,0$. Let $k=m-1$; ($k=1$ follows by $g\to-g$, since $-g\notin\mathsf T_\varrho$). Let $C_i$ be the component of $\{g_-\ge0\}$ containing $P_i$, $S_i=\partial P_i\cap\operatorname{int}b$ the two sheets of $X_-\cap b$, $\Gamma_i$ the component of $X_-$ containing $S_i$. A connected level hypersurface has only one component of $\{g_->0\}$ along it; so $\Gamma_i\subset\partial C_i$. Case (ii): $\Gamma_1\subset\partial C_1\subset B_\varrho$, $\Gamma_1\ne\Gamma_2$. $X_+$ has one component $\Gamma_+$ meeting $b$; it contains the outer pieces of $\Gamma_1$ and $\Gamma_2$, so $\Gamma_+\subset\mathcal D$ if and only if $\Gamma_2\subset\mathcal D$, and $\sigma^{\mathcal D}=-1$. Case (i): *$\Gamma_1=\Gamma_2$.* Otherwise $\Gamma_1$, a connected properly embedded hypersurface, separates $\mathbb R^m$ into two sides. $P_1$ and $P_2$ are on the same side (a path in $\{g_->0\}$). $\{g_-<0\}\cap b$ is connected ($k\ge2$) and lies on the other side of $\Gamma_1$ (cross $S_1$), but it is joined to $P_2$ across $S_2\subset\Gamma_2$ without meeting $\Gamma_1$: contradiction. So $X_-$ and $X_+$ have one component each that meets $b$, with the same outer pieces, and $\sigma^{\mathcal D}=0$.

*Level sets, $m=2$, $k=1$.* Follow the four arcs of $\{g=0\}$ from $a_1,\dots,a_4$ (Section 3) in $\bar B_\varrho\setminus\operatorname{int}b$. Each ends at another $a_j$ or on $\partial B_\varrho$ (transversally). If all four reach $\partial B_\varrho$, they cut the annulus into four sectors, the components of $\{g_-\ge0\}\cap\bar B_\varrho$ containing $P_1$ and $P_2$ stay in the two positive sectors, are different, and both reach $\partial B_\varrho$: $g\in\mathsf T_\varrho$, excluded. So either two neighbours are joined inside $B_\varrho$ and the other two arcs reach $\partial B_\varrho$, or all are joined inside $B_\varrho$ (in one of the two planar ways). In the first case, if the joined pair bounds a positive sector, $X_-$ has a loop in $B_\varrho$ and one more component $\Gamma_2$ meeting $b$, $X_+$ has one, contained in $\mathcal D$ if and only if $\Gamma_2$ is: $\sigma^{\mathcal D}=-1$; for a negative sector $+1$. In the second case $\sigma^{\mathcal D}=-1$ for $(a_1a_2)(a_3a_4)$ and $+1$ for $(a_2a_3)(a_4a_1)$. All this is visible in $\bar B_\varrho$. $\square$

*Monotonicity.* If $g\in\mathsf G_\varrho$ and $g$ is $\varrho'$-regular, $\varrho'>\varrho$, then $g\in\mathsf G_{\varrho'}$ (cases (i), (ii) persist), and $\mathsf j_{\varrho'}(g)=\mathsf j_\varrho(g)$. $\hfill(9.1)$

**(b)** *Almost surely all critical points $x\in B$ are $\varrho$-regular*, by counting equations: $\det D^2F(x)=0$; or $\nabla F(x)=\nabla F(y)=0$, $F(x)=F(y)$ ($2m+1$ equations, $2m$ unknowns); or $\nabla F(x)=0$, $F(y)=F(x)$, $\nabla_{\tan}F(y)=0$, $|y-x|=\varrho$ ($2m$ equations, $2m-1$ unknowns). The densities are locally bounded by (A). So $\mathcal N_B$ counts the $x$ with $F(x+\cdot)-F(x)\in\mathsf T_\varrho$ and those with $F(x)-F(x+\cdot)\in\mathsf T_\varrho$; by $F\sim-F$ consider the first ones. Cover $B$ by $C$ balls $b=B(z,\frac{\varrho}{4\sqrt m})$, let $\mathcal Q$ be the cube with centre $z$ and half side $\frac\varrho{2\sqrt m}$: $b\subset\operatorname{int}\mathcal Q$, $\mathcal Q\subset B(x,\varrho)$ for $x\in b$. Let $x\in b$ be of the first kind and $u_0=F(x)$. For small $\varepsilon$ the two local components of $\{F>u_0+\varepsilon\}$ at $x$ lie in different components of $\{F>u_0+\varepsilon\}\cap\mathcal Q$, and both of these meet $\partial\mathcal Q$ (a path from $x$'s neighbourhood to $\partial B(x,\varrho)$ in the component has to leave $\mathcal Q$).

*Merge tree.* Almost surely $F|_{\mathcal Q}$ has only non-degenerate critical points along the faces, with different values. For $u\in\mathbb R$ let $n(u)$ be the number of the components of $\{F>u\}\cap\mathcal Q$ that meet $\partial\mathcal Q$. Let $u'<u$ be levels with one critical value $u_0$ in between. Every component of $\{F>u'\}\cap\mathcal Q$ that meets $\partial\mathcal Q$ contains a point of a component of $\{F>u'\}\cap\partial\mathcal Q$, hence a local maximum of $F|_{\partial\mathcal Q}$ with value $>u'$; if that value is $>u$ it contains a component counted by $n(u)$. So $n(u')\le n(u)+1$ if $u_0$ is the value of a local maximum of $F|_{\partial\mathcal Q}$, and $n(u')\le n(u)$ otherwise. If $u_0=F(x)$ with $x$ of the first kind, two components counted by $n(u)$ are joined and no new one appears: $n(u')\le n(u)-1$. Since $n=0$ for large $u$ and $n\ge0$ always,
$$\#\{x\in b\text{ of the first kind}\}\le\#\{\text{local maxima of }F|_{\partial\mathcal Q}\}\le2^m+\sum_{1\le\dim\Phi\le m-1}N_{\rm crit}(F|_\Phi).$$
The faces consist of at most $C\varrho^{m-1}$ unit pieces of affine subspaces; by Fact 2, stationarity and Minkowski's inequality the right side has a second moment $\le C\varrho^{2m-2}$. This is the first inequality. By the marked Kac–Rice formula and stationarity
$$|B|\int_{\mathbb R}p_U(\ell,0)\mathbb E\big[|\det D^2G^\ell(0)|;G^\ell\notin\mathsf G_\varrho\big]d\ell=\mathbb E\mathcal N_B\le C\varrho^{m-1},$$
the second one. The decay of $K$ was not used. $\square$

---

## 10. Claim 8

$F$ is of the class $(\mathrm{SC})_\alpha$, $0<\alpha<\min(2,m)$. $\varepsilon>0$ is arbitrarily small and may change from line to line. $\varrho_j=2^j$. $s_x=\operatorname{dist}(x,\partial\Lambda_R)$.

### 10.1 Three facts on the class

**(F1)** $|\partial^\beta K(x)|\le C_\beta|x|^{-\alpha-|\beta|}$ for $|x|\ge1$ and all $\beta$, $|K(x)|\le C(1+|x|)^{-\alpha}$; hence $B(R)\le CR^{m-\alpha}$ (Gram matrix, Lemma 1.4). *Proof.* Decompose $\rho=\sum_l\rho_l$ dyadically, $|\xi|\sim2^l$: $|\partial^\gamma\rho_l|\le C2^{-l|\gamma|}2^{l(\alpha-m)}(1+2^l)^{m-\alpha-2k}$, so $|\partial^\beta\hat\rho_l(x)|\le C_N2^{l(\alpha+|\beta|)}(1+2^l)^{m-\alpha-2k}(1+2^l|x|)^{-N}$; sum over $l$.

**(F2)** For $u\in C_c^\infty(\mathbb R^m)$, $\varrho\ge1$: $\|u(\tfrac{\cdot-x_0}\varrho)\|_{\mathcal H}\le C\varrho^{\alpha/2}\big(\int|\hat u(\eta)|^2|\eta|^{m-\alpha}(1+|\eta|)^{2k+\alpha-m}d\eta\big)^{1/2}$. *Proof.* $\|h\|^2=(2\pi)^{-2m}\int|\hat h|^2/\rho$ and $\frac1\rho\le C|\xi|^{m-\alpha}(1+|\xi|)^{2k+\alpha-m}$; substitute $\eta=\varrho\xi$. In particular $C_c^\infty\subset\mathcal H$. Fix $\chi\in C_c^\infty(B_2)$ with $\chi=1$ on $\bar B_1$.

**(F3)** (distant balls) Let $\varrho\ge1$, $r=|x_0-y_0|\ge20\varrho$, and let $\mathcal H_1,\mathcal H_2$ be the closed spans of $\{K_z:z\in B(x_0,3\varrho)\}$, $\{K_z:z\in B(y_0,3\varrho)\}$. For $x\in B(x_0,3\varrho)$, $y\in B(y_0,3\varrho)$
$$K(x-y)=\sum_{n,n'\in\mathbb Z^m}c_{nn'}u_n(x)v_{n'}(y),\qquad|c_{nn'}|\le C_Nr^{-\alpha}(1+|n|+|n'|)^{-N},\quad|u_n|,|v_n|\le C,\quad\|u_n\|,\|v_n\|\le C(1+|n|)^k\varrho^{\alpha/2}.$$
Hence $|\langle a,a'\rangle|\le\kappa\|a\|\|a'\|$, $\kappa=\min(1,C(\varrho/r)^\alpha)$, for $a\in\mathcal H_1,a'\in\mathcal H_2$. If moreover $a,a'$ have *mass zero*, i.e. $\langle a,h\rangle=0$ for $h\in\mathcal H$ with $h=1$ on $B(x_0,3\varrho)$, and the same for $a'$, then $|\langle a,a'\rangle|\le C_Nr^{-\alpha}(\varrho/r)^2\sum_{n,n'}(1+|n|+|n'|)^{-N}|\langle a,u_n\rangle\langle a',v_{n'}\rangle|$.
*Proof.* $K(x_0+\varrho u-y_0-\varrho v)$ times cut-offs in $u,v$ is a function in $C_c^\infty(B_4\times B_4)$ whose derivatives are $\le Cr^{-\alpha}$ by (F1) ($\varrho^{|\beta|}r^{-|\beta|}\le1$); expand it in a Fourier series on a larger cube and multiply by cut-offs $\chi_2(u)\chi_2(v)$. $u_n=(\chi_2e^{i\pi n\cdot/5})(\frac{\cdot-x_0}\varrho)$ has the stated norm by (F2). For $a=K_z,a'=K_{z'}$ the formula $\langle a,a'\rangle=\sum c_{nn'}\langle a,u_n\rangle\langle v_{n'},a'\rangle$ is the expansion; extend by linearity and continuity. For mass zero replace $K(x-y)$ by $K(x-y)-K(x_0-y)-K(x-y_0)+K(x_0-y_0)$, which does not change $\langle a,a'\rangle$; its rescaled derivatives are $\le Cr^{-\alpha}(\varrho/r)^2$. $\square$

If $S,S'\in L^2$ are functions of $\{\zeta_a:a\in\mathcal H_1\}$, $\{\zeta_{a'}:a'\in\mathcal H_2\}$, then $|\mathbb E[J_qS\,J_qS']|\le\kappa^q\|J_qS\|\|J_qS'\|$ (the $q$-th tensor power of an operator of norm $\kappa$).

### 10.2 Two arms at a fixed level

$\mathsf D_\varrho(F,x)=1$ if $F(x+\cdot)-F(x)\notin\mathsf G_\varrho$, otherwise $0$. $f_\varrho(\ell)=p_U(\ell,0)\mathbb E[|\det D^2G^\ell(0)|;G^\ell\notin\mathsf G_\varrho]$. $I_t^{\varrho_1,\varrho_2}(x,y)$ is $I_t(x,y)$ for interior points $x,y$ with the additional factors $\mathsf D_{\varrho_1}(F,x)$, $\mathsf D_{\varrho_2}(F^t,y)$ inside the expectation, $0\le t\le1$.

**Lemma 6.** (a) $f_\varrho(\ell)\le C_\varepsilon\varrho^{-1+\frac\alpha2+\varepsilon}$, $\varrho\ge1$, $\ell\in\mathbb R$. (b) Let $\varrho_i\ge1$, $b_i=B(x_i,\varrho_i)$, $|x_1-x_2|\ge4(\varrho_1+\varrho_2)$. Then $\int_{b_1}\int_{b_2}I_t^{\varrho_1,\varrho_2}(x,y)\,dx\,dy\le C_\varepsilon(\varrho_1\varrho_2)^{m-1+\frac\alpha2+\varepsilon}$ for all $t\in[0,1]$.

*Proof.* (b) For levels $a=(a_1,a_2)$ let $J(a;x,y)$ be the density of $(U(F)(x),U(F^t)(y))$ at $(a_1,0,a_2,0)$ times the conditional expectation of $X=|\det D^2F(x)||\det D^2F^t(y)|\mathsf D_{\varrho_1}(F,x)\mathsf D_{\varrho_2}(F^t,y)$; $I_t^{\varrho_1,\varrho_2}=J(\ell,\ell)$. Let $|\delta_i|\le\varrho_i^{-\alpha/2}$ and $h=\delta_1\chi(\frac{\cdot-x_1}{2\varrho_1})+\delta_2\chi(\frac{\cdot-x_2}{2\varrho_2})$. Then $h=\delta_i$ on $B(x_i,2\varrho_i)$ and $\|h\|\le C$ by (F2). Shift $(F,F')$ by $(h,h')$, $h'=\sqrt{\frac{1-t}{1+t}}\,h$; this shifts $F^t$ by $h$ too. For $x\in b_1,y\in b_2$ it does not change $X$ (which sees $F$ only through differences on $\bar B(x,\varrho_1)$, resp. $\bar B(y,\varrho_2)$), nor the gradients, and it moves the levels by $\delta_1,\delta_2$. By the Cameron–Martin formula and Hölder's inequality
$$J(\ell,\ell)=\mathbb E\text{-density of }Xe^{Z}\text{ at }(\ell+\delta_1,\ell+\delta_2)\ \le\ C_\varepsilon\,J(\ell+\delta_1,\ell+\delta_2)^{1-\varepsilon},$$
where $Z$ is Gaussian with bounded variance (up to a bounded constant); the density of $(U(F)(x),U(F^t)(y))$ is bounded uniformly in $t\in[0,1]$ since $|x-y|\ge4$, and its Gaussian decay in $\ell$ absorbs the conditional mean of $Z$. Average over $\delta$, integrate over $b_1\times b_2$, use Jensen's inequality, and note that $\iiint J(a;x,y)\,da\,dx\,dy=\mathbb E[\mathcal N_{b_1}(F)\mathcal N_{b_2}(F^t)]\le C(\varrho_1\varrho_2)^{m-1}$ by Claim 7 (b) and Cauchy–Schwarz:
$$\iint J(\ell,\ell)\le C_\varepsilon(|b_1||b_2|)^\varepsilon\Big((\varrho_1\varrho_2)^{\alpha/2}(\varrho_1\varrho_2)^{m-1}\Big)^{1-\varepsilon}.$$
(a) The same with one point: $f_\varrho(\ell)\le C_\varepsilon\big(\varrho^{\alpha/2}\int f_\varrho(a)da\big)^{1-\varepsilon}\le C_\varepsilon(\varrho^{\frac\alpha2-1})^{1-\varepsilon}$ by the second inequality of Claim 7 (b). $\square$

This is the first assertion of (a) (even uniformly in $\ell$). *Remark.* If $\varrho_i=1$, the factor $\mathsf D_{\varrho_i}$ may be omitted in Lemma 6 (b): replace $\mathcal N_{b_i}$ by the number of all critical points in the unit ball $b_i$ (Fact 2).

### 10.3 Regularity of $\nu_\star$: end of (a), first part of (b)

Let $\Phi_\varrho(F)=\mathsf j_\varrho(F-F(0))|\det D^2F(0)|1\{F-F(0)\in\mathsf G_\varrho\}$ and $c_\varrho(\ell)=p_U(\ell,0)\mathbb E[\Phi_\varrho(F)|U=(\ell,0)]$. By Claim 7 (a) $|c-c_\varrho|\le f_\varrho$. $\Phi_\varrho$ does not change if $F$ is shifted by multiples of $h_\varrho=\chi(\cdot/\varrho)$; so by the Cameron–Martin formula
$$c_\varrho(\ell+\delta)=p_U(\ell,0)\,\mathbb E\big[\Phi_\varrho(F)\,e^{-\delta\zeta_{h_\varrho}-\frac12\delta^2\|h_\varrho\|^2}\,\big|\,U=(\ell,0)\big],\qquad c_\varrho'(\ell)=-p_U(\ell,0)\,\mathbb E[\Phi_\varrho(F)\zeta_{h_\varrho}|U=(\ell,0)].\tag{10.1}$$
So $c_\varrho$ is smooth. Since $\alpha<2$, $c_\varrho\to c$ uniformly by Lemma 6 (a); $c$ is continuous, and by Claim 3 $\nu_\star\in C^1$, $\nu_\star'=-c_\star$ everywhere. This proves (a).

Put $\Phi^{(0)}=\Phi_{\varrho_0}$, $\Phi^{(j)}=\Phi_{\varrho_j}-\Phi_{\varrho_{j-1}}$. Almost surely under the conditional laws all dyadic radii are regular, and by (9.1) $|\Phi^{(j)}|\le|\det D^2F(0)|\mathsf D_{\varrho_{j-1}}(F,0)$ for $j\ge1$. By (10.1), Hölder's inequality, Lemma 6 (a) and $\|h_{\varrho_j}\|\le C\varrho_j^{\alpha/2}$
$$|c_{\varrho_j}'-c_{\varrho_{j-1}}'|\le C_\varepsilon f_{\varrho_{j-1}}^{1-\varepsilon}\|h_{\varrho_j}\|\le C_\varepsilon\varrho_j^{-1+\alpha+\varepsilon}.\tag{10.2}$$
For $\alpha<1$ this is summable: $c\in C^1$, $\nu_\star\in C^2$, $\nu_\star''=-\lim c_{\varrho_j}'$.

### 10.4 Decomposition of the jump and the chaoses of order $\ge Q+1$

For interior $x$ with $s_x\ge2$ let $j(x)$ be the largest $j$ with $2\varrho_j\le s_x$. By Claim 7 (a) (with $\mathcal D=\operatorname{int}\Lambda_R-x\supset\bar B_{\varrho_j}$) the jump is almost surely $\sigma_x=\sum_{j\le j(x)}\sigma^{(j)}_x+\sigma_x^{last}$, where $\sigma_x^{(j)}$ depends only on $F|_{\bar B(x,\varrho_j)}$, $|\sigma_x^{(j)}|\le\mathsf D_{\varrho_{j-1}}(F,x)$ ($\le1$ for $j=0$), $\sigma_x^{(j)}|\det D^2F(x)|=\Phi^{(j)}(F(x+\cdot))$, and $|\sigma_x^{last}|\le\mathsf D_{\varrho_{j(x)}}(F,x)$. For $s_x<2$ put $\sigma^{last}_x=\sigma_x$. Accordingly $w_s=w_s^\partial+w_s^{last}+\sum_{j\le\log_2R}w_s^{(j)}$, $w^\partial$ the part on the pieces of dimension $<m$, $w^{(j)}$ living on $\Lambda^{(j)}=\{s_x\ge2\varrho_j\}$.

**Proposition 7.** For $Q\in\{1,2\}$ and every $\varepsilon>0$: $\displaystyle\sum_{q\ge Q+1}\mathbb E|J_qN_R|^2\le C_\varepsilon\big(R^{2m-2+\varepsilon}+R^{2m-(Q+1)\alpha+\varepsilon}\big)$; the $\varepsilon$ in the second exponent is not needed if a factor $\log^3R$ is admitted.

*Proof.* By (4.1) the left side is $\int_0^1\mathbb E\|\int K_xw^{\ge Q}_{\sqrt t}(x)dv(x)\|^2dt$, $w^{\ge Q}=\sum_{q\ge Q}J_qw$. By the triangle inequality ($O(\log R)$ parts) it suffices to treat each part. We use: $\mathbb E[|w_{\sqrt t}(x)||w_{\sqrt t}(y)|]\le I_t(x,y)$ with the factors $\mathsf D$ belonging to the part; $I_t\le C$ for $|x-y|\ge1$; and for two cells $\int_0^1\mathbb E[\int_{Q_z}\tilde w\int_{Q_{z'}}\tilde w]dt\le C$ (Lemma 2), so that pairs with $|x-y|\le r_0$ contribute at most $C\cdot$(number of cells). $r_0$ is a constant.

*Elementary bound.* For $0<\gamma<1$: $\int_{\Lambda_R\cap B(x,r)}(1+s_y)^{-\gamma}dy\le Cr^{m-\gamma}$, $r\ge1$. So for $a\ge0$ with $m-a-\gamma>0$
$$\iint_{\Lambda_R^2}(1+|x-y|)^{-a}\big((1+s_x)(1+s_y)\big)^{-\gamma}dx\,dy\le CR^{2m-a-2\gamma}.\tag{10.3}$$

*The part $w^\partial$.* Drop the projection. $\iint_{\partial\times\partial}|K(x-y)|I_t\,dv\,dv$, integrated over $t$, is at most $CR^{m-1}+C\iint_{\partial\times\partial}(1+|x-y|)^{-\alpha}\le CR^{m-1}(1+\log R+R^{m-1-\alpha})\le CR^{2m-2}$.

*The part $w^{last}$.* Drop the projection. Divide $\operatorname{int}\Lambda_R$ into cubes $b$ of the Whitney type with diameter $\asymp\varrho_b=\max(1,c_2\operatorname{dist}(b,\partial\Lambda_R))$, $c_2$ small, $b$ contained in a ball of radius $\varrho_b$. On $b$ the factor is $\mathsf D_{\varrho_{j(x)}}\le\mathsf D_{\varrho_b}$ by (9.1) ($\varrho_{j(x)}>\frac{s_x}4$); where $s_x<2$ there is no factor, but $\varrho_b=1$ there (remark after Lemma 6). For two cubes with centres at distance $r\ge4(\varrho_b+\varrho_{b'})$ Lemma 6 (b) gives the contribution $\le Cr^{-\alpha}(\varrho_b\varrho_{b'})^{m-1+\frac\alpha2+\varepsilon}$; the sum is at most (10.3) with $a=\alpha$, $\gamma=1-\frac\alpha2-\varepsilon$ ($m-a-\gamma=m-1-\frac\alpha2+\varepsilon>0$), i.e. $CR^{2m-2+2\varepsilon}$. For the remaining pairs $\varrho_b\asymp\varrho_{b'}$. For $|x-y|\in[r,2r]$, $r_0\le r\le C\varrho_b$, cover by $C(\varrho_b/r)^m$ pairs of balls of radius $cr$ and use Lemma 6 (b) with radii $cr$:
$$\iint_{x\in b,\,|x-y|\sim r}|K(x-y)|\,I_t^{cr,cr}\le Cr^{-\alpha}\Big(\frac{\varrho_b}r\Big)^mr^{2m-2+\alpha+\varepsilon}=C\varrho_b^m\,r^{m-2+\varepsilon}.\tag{10.4}$$
Sum over $r$ and $b$: $C\sum_b\varrho_b^{2m-2+\varepsilon}\le C\int(1+s_x)^{m-2+\varepsilon}dx\le CR^{2m-2+\varepsilon}$. Pairs with $|x-y|\le r_0$: $CR^m$.

*The part $w^{(j)}$.* Write $\varrho=\varrho_j\le R$; divide $\Lambda^{(j)}$ by a grid of cubes $b$ of diameter $\varrho$.
Pairs at distance $\le C'\varrho$, $C'=40$: $\mathbb E[w^{\ge Q}(x)w^{\ge Q}(y)]=\mathbb E[w(x)w(y)]-\sum_{q<Q}\mathbb E[J_qw(x)J_qw(y)]$. The subtracted terms are at most $C_\varepsilon f_{\varrho/2}(\ell)^{2-\varepsilon}\le C\varrho^{-2+\alpha+\varepsilon}$ (for $q=0$ directly, for $q=1$ as in (10.5) below); they contribute $\le CR^m\varrho^{m-\alpha}\varrho^{-2+\alpha+\varepsilon}$. The first term is treated as in (10.4), with radii $\min(cr,\varrho/2)$: $CR^m\sum_{r\le C\varrho}r^{m-2+\varepsilon}$. Together $\le CR^m\varrho^{m-2+\varepsilon}\le CR^{2m-2+\varepsilon}$.
Pairs of cubes $b,b'$ at distance $r\ge C'\varrho$: for $|u|\le1$ put $S_b[u]=\int_{b\cap\Lambda^{(j)}}u\,w^{(j)}_{\sqrt t}dx$. As above (pairs inside $b$)
$$\int_0^1\mathbb E|S_b[u]|^2dt\le C\varrho^m+C\sum_{r_0\le r\le2\varrho}\varrho^mr^{m-2+\alpha+\varepsilon}\le C\varrho^{2m-2+\alpha+\varepsilon}.$$
$S_b[u]$ is a function of $F|_{B(x_b,3\varrho)}$. With the expansion (F3) of $K(x-y)$ on $b\times b'$,
$$\int_0^1\Big|\mathbb E\iint_{b\times b'}K(x-y)w^{\ge Q}(x)w^{\ge Q}(y)\,dxdy\Big|dt\le\sum_{n,n'}|c_{nn'}|\int_0^1\big|\mathbb E\big[(S_b[u_n])^{\ge Q}(S_{b'}[v_{n'}])^{\ge Q}\big]\big|dt\le Cr^{-\alpha}\Big(\frac\varrho r\Big)^{Q\alpha}\varrho^{2m-2+\alpha+\varepsilon}.$$
There are $C(R/\varrho)^m$ cubes $b$ and $C(r/\varrho)^m$ cubes $b'$ at distance $\sim r$. The sum is at most
$$CR^m\varrho^{-2+(Q+1)\alpha+\varepsilon}\sum_{\varrho\le r\le CR}r^{m-(Q+1)\alpha}\le C\log R\,\Big(R^{2m-(Q+1)\alpha}\varrho^{-2+(Q+1)\alpha+\varepsilon}+R^m\varrho^{m-2+\varepsilon}\Big)\le C\log R\,\big(R^{2m-(Q+1)\alpha}+R^{2m-2+2\varepsilon}\big),$$
since $1\le\varrho\le R$ (a power of $\varrho$ is at most its value at one of the end points; if $-2+(Q+1)\alpha=0$ the $\varepsilon$ is absorbed in the second term). $\square$

### 10.5 First and second chaos

*First chaos.* $J_1N_R-c(\ell)\int_{\Lambda_R}F=\int F(x)d(x)dv(x)$ with $d$ bounded on $\partial\Lambda_R$ and $|d(x)|\le2f_{\varrho_{j(x)}}(\ell)\le C_\varepsilon(1+s_x)^{-1+\frac\alpha2+\varepsilon}$ in the interior. As for $w^\partial$ and by (10.3) with $a=\alpha$, $\gamma=1-\frac\alpha2-\varepsilon$,
$$\mathbb E\Big|J_1N_R-c(\ell)\int_{\Lambda_R}F\Big|^2=\iint K(x-y)d(x)d(y)\,dv\,dv\le C_\varepsilon R^{2m-2+\varepsilon}.\tag{10.5a}$$

*Second chaos, $\alpha<1$.* Let $A^{(j)}\in\mathcal H$, $\langle A^{(j)},h\rangle=p_U(\ell,0)\mathbb E[\Phi^{(j)}(F)\zeta_h|U=(\ell,0)]$. By Hölder's inequality and Lemma 6 (a)
$$\|A^{(j)}\|\le C_\varepsilon f_{\varrho_{j-1}}(\ell)^{1-\varepsilon}\le C_\varepsilon\varrho_j^{-1+\frac\alpha2+\varepsilon}.\tag{10.5}$$
$A^{(j)}$ lies in the closed span of the $K_z$, $|z|\le\varrho_j$ (it annihilates every $h$ for which $\zeta_h$ is independent of $F|_{\bar B_{\varrho_j}}$). Its *mass* $\lambda_j=\langle A^{(j)},h_{\varrho_j}\rangle$ is, by (10.1), $-(c_{\varrho_j}-c_{\varrho_{j-1}})'(\ell)$ ($-c_1'$ for $j=0$). So by (10.2)
$$|\lambda_j|\le C_\varepsilon\varrho_j^{-1+\alpha+\varepsilon},\qquad\sum_{j\ge0}\lambda_j=-c'(\ell)=\nu_\star''(\ell).$$
$E^{(j)}=A^{(j)}-\lambda_jK_0$ is in the same span and has mass zero.

For the kernel $A_R(x)$ of (5.1) and interior $x$ with $s_x\ge2$ (for $s_x<2$ put $A^{last}=A_R$, no $j$, $e=\nu_\star''$), $A_R(x)=\sum_{j\le j(x)}\tau_xA^{(j)}+A^{last}(x)$, $\|A^{last}(x)\|\le C_\varepsilon(1+s_x)^{-1+\frac\alpha2+\varepsilon}$. As in (5.2), and since $D\int_{\Lambda_R}(F^2-K(0))dx=2\int_{\Lambda_R}K_xF(x)dx$,
$$2\,\mathbb E\Big|J_2N_R-\tfrac12\nu_\star''(\ell)\int_{\Lambda_R}(F^2-K(0))dx\Big|^2=\Theta(D):=\iint K(x-y)\langle D(x),D(y)\rangle dv\,dv,\quad D(x)=A_R(x)-\nu_\star''(\ell)1_{\operatorname{int}\Lambda_R}(x)K_x,$$
$$D(x)=\sum_{j\le j(x)}\tau_xE^{(j)}+A^{last}(x)-e(x)K_x\ \ (x\text{ interior}),\qquad|e(x)|=\Big|\sum_{j>j(x)}\lambda_j\Big|\le C_\varepsilon(1+s_x)^{-1+\alpha+\varepsilon}.$$
$\Theta^{1/2}$ is a seminorm. The parts:
- $D1_{\partial\Lambda_R}$: $\le C\iint_{\partial\times\partial}|K|\le CR^{2m-2}$.
- $A^{last}$: $\iint|K(x-y)|\|A^{last}(x)\|\|A^{last}(y)\|\le CR^{2m-2+\varepsilon}$ by (10.3), $a=\alpha$, $\gamma=1-\frac\alpha2-\varepsilon$.
- $e(x)K_x$: $\iint K(x-y)^2|e(x)e(y)|\le CR^{2m-2+\varepsilon}$ by (10.3), $a=2\alpha$, $\gamma=1-\alpha-\varepsilon$ ($m-a-\gamma=m-1-\alpha+\varepsilon>0$).
- $\tau_xE^{(j)}1_{\Lambda^{(j)}}$, $\varrho=\varrho_j$. *Pairs with $|x-y|\le C'\varrho$.* Since $\langle\tau_xA^{(j)},K_y\rangle=A^{(j)}(y-x)$,
$$|\langle\tau_xE^{(j)},\tau_yE^{(j)}\rangle|\le\|A^{(j)}\|^2+|\lambda_j|\big(|A^{(j)}(y-x)|+|A^{(j)}(x-y)|\big)+\lambda_j^2|K(x-y)| .$$
Multiply by $|K(x-y)|$ and integrate. The first term gives $CR^m\varrho^{m-\alpha}\varrho^{-2+\alpha+\varepsilon}$; the last one $CR^m\varrho^{m-2\alpha}\varrho^{-2+2\alpha+\varepsilon}$ ($2\alpha<m$); the middle ones at most
$$CR^m|\lambda_j|\Big(\int_{|z|\le C'\varrho}K^2\Big)^{1/2}\Big(\int_{|z|\le C'\varrho}|A^{(j)}|^2\Big)^{1/2}\le CR^m\varrho^{-1+\alpha+\varepsilon}\varrho^{\frac m2-\alpha}\big(\varrho^{m-\alpha}\big)^{1/2}\varrho^{-1+\frac\alpha2+\varepsilon},$$
by Lemma 1.1 ($\int_{|z|\le C'\varrho}|h|^2\le CB(C\varrho)\|h\|^2$). Each of them is $\le CR^m\varrho^{m-2+2\varepsilon}\le CR^{2m-2+2\varepsilon}$.
*Pairs with $r=|x-y|\ge C'\varrho$.* (F3) for mass zero (centres $x,y$): $|\langle\tau_xE^{(j)},u_n\rangle|\le\|A^{(j)}\|\|u_n\|+C|\lambda_j|\le C(1+|n|)^k\varrho^{-1+\alpha+\varepsilon}$, so
$|\langle\tau_xE^{(j)},\tau_yE^{(j)}\rangle|\le Cr^{-\alpha}(\varrho/r)^2\varrho^{-2+2\alpha+2\varepsilon}=Cr^{-\alpha-2}\varrho^{2\alpha+2\varepsilon}$, and the contribution is at most
$$CR^m\varrho^{2\alpha+2\varepsilon}\int_{C'\varrho\le|z|\le CR}|z|^{-2\alpha-2}dz\le CR^m\log R\,\varrho^{2\alpha+2\varepsilon}\max\big(R^{m-2\alpha-2},\varrho^{m-2\alpha-2}\big)\le C\log R\,R^{2m-2+2\varepsilon}.$$

So $\Theta(D)\le C_\varepsilon R^{2m-2+\varepsilon}$.$\hfill(10.6)$

### 10.6 End of the proofs of (b), (c), (e)

**(b)** The function in the claim is, by orthogonality of the chaoses and $\nu_\star'=-c$, the sum of the differences in (10.5a) and (10.6) and of $\sum_{q\ge3}J_qN_R$. With Proposition 7, $Q=2$,
$$\mathbb E|\cdots|^2\le C_\varepsilon\big(R^{2m-2+\varepsilon}+R^{2m-3\alpha+\varepsilon}\big)=O(R^{2m-2\alpha-\delta})\quad\text{for every }\delta<\min(\alpha,2-2\alpha).$$

**(c)** $2\alpha<2\le m$. $\operatorname{Var}\int_{\Lambda_R}(F^2-K(0))=2\iint_{\Lambda_R^2}K(x-y)^2\sim2C_K^2R^{2m-2\alpha}\iint_{W^2}|x-y|^{-2\alpha}$. If $\nu_\star'(\ell)=0$, (b) gives $R^{2\alpha-2m}\operatorname{Var}N_R\to\frac14\nu_\star''(\ell)^2\cdot2C_K^2\iint_{W^2}|x-y|^{-2\alpha}$, and $R^{\alpha-m}(N_R-\mathbb EN_R)$ has the same limit law as $\frac12\nu_\star''(\ell)R^{\alpha-m}\int_{\Lambda_R}(F^2-K(0))$; Fact 5 applies ($\rho$ is bounded outside every neighbourhood of $0$, and $|\xi|^{m-\alpha}\rho\to c_0$). $\nu_{\rm LS}'(0)=-c_{\rm LS}(0)=0$ by Claim 3.

**(e)** $1\le\alpha<2$: $N_R-\mathbb EN_R-c\int F=(J_1N_R-c\int F)+\sum_{q\ge2}J_qN_R$; (10.5a) and Proposition 7 with $Q=1$ give $O(R^{2m-2+\varepsilon}+R^{2m-2\alpha+\varepsilon})=O(R^{2m-2+\varepsilon})$. For $m=2$ and $\nu_\star'(\ell)=0$ this is the upper bound $C_\varepsilon R^{2+\varepsilon}$; the lower bound $c'R^2$ is Fact 4 ($\mu$ has a density).

### 10.7 Proof of (d)

Let $\rho(\xi)=|\xi|^{\alpha-m}(1+|\xi|^2)^{\frac{m-\alpha}2-k}$, $F$ a field with this spectral density, $\hat G$ an independent field with a density of the same form (same $\alpha,k$), normalised to variance $1$. Fix $\tau>0$ and put $F^\lambda=F+\sqrt\tau\,\hat G(\lambda\,\cdot)$, $0<\lambda\le1$, and $F^0=F+\sqrt\tau Z$, $Z=\hat G(0)$, a random constant. For $\lambda>0$ the spectral density of $F^\lambda$, $\rho(\xi)+\tau\lambda^{-m}\rho_{\hat G}(\xi/\lambda)$, satisfies all conditions of $(\mathrm{SC})_\alpha$ (with constants depending on $\lambda$). Everything is for LS.

*Uniform estimates.* The covariance of $F^\lambda$ dominates that of $F$, so all lower bounds on covariance matrices hold uniformly in $\lambda\in[0,1]$, and the moments of $C^3$ norms on unit balls are bounded. Hence $\mathbb EN_{\rm crit}$ on unit pieces of affine subspaces is bounded, and the first moment in Claim 7 (b) gives $\int f^\lambda_\varrho(\ell)d\ell\le\frac C\varrho$ uniformly in $\lambda\in[0,1]$ (the decay of $K$ is not needed there). In the proof of Lemma 6 (a) and in (10.1), (10.2) shift only the component $F$ of $F^\lambda$, by $\delta\chi(\cdot/\varrho)$; the cost is measured by the norm of $\mathcal H(F)$, which does not depend on $\lambda$. So, uniformly in $\lambda\in[0,1]$ and $\ell\in\mathbb R$,
$$f_\varrho^\lambda(\ell)\le C_\varepsilon\varrho^{-1+\frac\alpha2+\varepsilon},\quad(c^\lambda_{\varrho_j}-c^\lambda_{\varrho_{j-1}})'(\ell)=-p_{U^\lambda}(\ell,0)\mathbb E\big[\Phi^{(j)}(F^\lambda)\zeta_{h_{\varrho_j}}(F)\,\big|\,U^\lambda=(\ell,0)\big]=O(\varrho_j^{-1+\alpha+\varepsilon}).$$

*Limit $\lambda\to0$.* For fixed $j$ the conditional law of $(F^\lambda|_{B_{2\varrho_j}},\zeta_{h_{\varrho_j}}(F))$ converges weakly in $C^2\times\mathbb R$ to the one for $\lambda=0$. On the ($\varrho$-regular) functions $\mathsf G_\varrho$ and $\mathsf T_\varrho$ are open and $\mathsf j_\varrho$ is locally constant (isotopy), and the limit field is almost surely regular; so $\Phi^{(j)}$ is almost surely continuous at the limit, and by uniform integrability the derivatives converge. With the summable bound, $(c^\lambda)'(0)\to\lim_j(c^0_{\varrho_j})'(0)$. Conditioning on $Z$, and since $\Phi_\varrho$ does not see additive constants, $c^0_\varrho(\ell)=\mathbb E_Z\,c^F_\varrho(\ell-\sqrt\tau Z)$; so the limit is $\mathbb E_Z(c^F)'(-\sqrt\tau Z)$. As $\nu^F$ is even and $C^2$ with $\nu^F{}''=-(c^F)'$ bounded,
$$\nu_{F^\lambda}''(0)\ \longrightarrow\ \mathbb E_Z\,\nu_F''(\sqrt\tau Z)=2\,\frac{d}{d\tau}v(\tau),\qquad v(\tau)=\mathbb E_Z\,\nu_F(\sqrt\tau Z)$$
(heat equation). $v$ is continuous on $[0,\infty)$, $v(0)=\nu_F(0)>0$ by (6.1) (as $C_c^\infty\subset\mathcal H$), and $v(\tau)\to0$ as $\tau\to\infty$, because $\nu_F$ is bounded and tends to $0$ at $\pm\infty$ (Claim 3). So $v'(\tau)\ne0$ for some $\tau>0$; with this $\tau$, $\nu_{F^\lambda}''(0)\ne0$ for all small $\lambda>0$. $\square$

---

## 11. Claim 9

Let $F$ have $C^3$ paths, $K(0)>0$, $\sup_RB(R)<\infty$. Since $R^{-m}|\hat1_{\Lambda_R}|^2\ge cR^m$ on $B(0,\frac cR)$, $W_R\le CB(R)$ gives $\mu(B(\theta,\frac cR))\le CR^{-m}$ for all $\theta$, $R\ge1$: $\mu$ has a bounded density $\rho$. $\int|\xi|^6\rho<\infty$; so $\partial^\alpha K\to0$ by the Riemann–Lebesgue lemma, and (A) holds because $\mu$ is not singular. Sections 1–5 (a) apply.

*Variance.* $J_1$ gives $c(\ell)^2V_R+o(R^m)$. Let $q\ge2$, and $\eta_x=J_{q-1}(w_{s,\infty}(x))$, $s=\frac12$, as in Section 5 (b), $\mu_\eta$ its spectral measure (the image of $(q-1)!|\kappa|^2\mu^{\otimes(q-1)}$ under the sum), $\mu_\eta\ll\mu^{*(q-1)}\ll$ Lebesgue measure. As there,
$$q\,s^{2q-2}\,\mathbb E|J_qN_R|^2=R^m\int W_R\,d\mu_\eta+o(R^m).$$
$R^{-m}|\hat1_{\Lambda_R}|^2$ is an approximate identity of mass $(2\pi)^m|W|$; so $W_R\to(2\pi)^m|W|\rho$ in $L^1(\mathbb R^m)$, hence in measure, and $W_R$ is bounded: $\int W_Rd\mu_\eta\to(2\pi)^m|W|\int\rho\,d\mu_\eta$. So $R^{-m}\mathbb E|J_qN_R|^2\to|W|\sigma_q^2$ with $\sigma_q$ independent of the window. By the uniform tail bound of Corollary 4, $\sum_{q\ge2}\mathbb E|J_qN_R|^2=\sigma_o^2|\Lambda_R|+o(R^m)$, $\sigma_o^2=\sum_{q\ge2}\sigma_q^2<\infty$. The lower bound for $\operatorname{Var}N_R$ is Fact 4.

*Normal limit.* $J_q=\frac1q\delta DJ_q$ ($\delta$ the divergence), so by Lemmas 3 and 5, $J_qN_R=\frac{s^{1-q}}q\int_{\Lambda_R}\delta(K_x\eta_x)dx+o_{L^2}(R^{m/2})$. The map $\eta_0\mapsto\int_{\Lambda_R}\delta(K_x\eta_x)dx$ has norm $\le CR^{m/2}$ (Lemma 1.2). So, up to $\varepsilon R^{m/2}$ in $L^2$, one may replace $\eta_0$ by a finite sum of Wick products $:\!Y_1(0)\cdots Y_{q-1}(0)\!:$, $Y_i=M_{b_i}F$, $b_i$ bounded, and $\delta(K_x\eta_x)$ becomes $:\!F(x)Y_1(x)\cdots Y_{q-1}(x)\!:$. The cross-covariances $r$ of these fields have spectral densities in $L^1\cap L^\infty$; so $r\in L^2\cap L^\infty$, and convolution with $r$, and with products of two or more of them (which are in $L^1$), is bounded on $L^2(\mathbb R^m)$. The contraction norms of the $q$-th chaos, $q\ge2$, are finite sums of integrals $\int_{\Lambda_R^4}T_1(x-y)T_2(y-z)T_3(z-w)T_4(w-x)$, $T_1,T_3$ products of $a$ and $T_2,T_4$ of $q-a$ covariances, $1\le a\le q-1$; they are at most $\|T_1\|_{op}\|T_3\|_{op}\|T_2\|_{HS(\Lambda_R)}\|T_4\|_{HS(\Lambda_R)}\le CR^m=o(R^{2m})$. By the fourth moment theorem (Nualart–Peccati) and its vector version (Peccati–Tudor), along subsequences on which the (bounded) covariances of $R^{-m/2}(J_1,\dots,J_{q_0})$ converge, the limit is Gaussian. Let $q_0\to\infty$ with the uniform tail bound; $\operatorname{Var}N_R\ge c'R^m$. $\square$

---

## 12. Tests, special cases, literature

**Constants.** (i) For $\frac\kappa2\int_{\Lambda_R}(F^2-K(0))$ in place of $N_R$ the element $A$ is $\kappa K_0$, $\varphi=\kappa$, and $\frac12Q_R=\frac{\kappa^2}2\iint K(x-y)^2$ is the exact variance: the factor $\frac12$ in Claim 2 is right. (ii) *Frozen level.* If the low frequencies of $F$ act as a slowly varying level, $N_R\approx\int\nu_\star(\ell-F_{low}(x))dx$, whose first two terms are $-\nu_\star'\int F+\frac12\nu_\star''\int(F^2-K(0))$: signs and constants of Claim 8 (b). (iii) In Claim 6 (c) the sign pattern $\alpha_s:\beta_s=-s:(1-s)$ is forced by $\int\varphi_sd\mu_s=0$.

**Numerical test of Claims 2 and 5** (evidence only). Plane wave, $m=2$, $K=J_0$, excursion sets: by Claim 5 the regression coefficient of $N_R$ on $\int_{\Lambda_R}(F^2-1)$ should tend to $\frac12\varphi=\frac12\ell c(\ell)=-\frac12\ell\nu_{\rm ES}'(\ell)$. Simulation (`code_blind_A4/plane_wave_second_chaos.py`, output in `plane_wave_output.txt`):

| $R$ | $\ell$ | samples | coefficient | $-\frac12\ell\nu'$ (difference quotient of the mean) |
|---|---|---|---|---|
| 40 | 0.5 | 6000 | $-0.00451\pm0.00011$ | $-0.00489$ |
| 100 | 0.5 | 2500 | $-0.00491\pm0.00011$ | $-0.00506$ |
| 40 | 1.8 | 6000 | $0.01143\pm0.00009$ | $0.01084$ |
| 100 | 1.8 | 2500 | $0.01236\pm0.00009$ | $0.01196$ |

The differences decrease with $R$ like a boundary effect.

**Numerical test of Claim 8 (b)** (evidence only; `code_blind_A4/long_range_two_terms.py`). $m=2$, LS, field on a torus with spectral density $|\xi|^{\alpha-2}(1+|\xi|^2)^{(2-\alpha)/2-4.5}$. The proof says that $\varphi(\xi)\to\nu_\star''(\ell)$ as $\xi\to0$, with an error of the order $|\xi|^{1-\alpha-\varepsilon}$. So the regression coefficient of the count on $\int(F_\eta^2-\mathbb EF_\eta^2)$, $F_\eta$ the part of $F$ with frequencies $\le\eta$, should tend to $\frac12\nu_\star''(\ell)$ as $\eta\to0$, slowly.

| $\alpha$ | side | $\ell$ | $\frac12\nu''$ (second difference, step 0.25) | $\eta=0.02$ | $0.04$ | $0.08$ | $0.15$ | all |
|---|---|---|---|---|---|---|---|---|
| 0.3 | 480 | 0 | $-0.00008\pm3$ | $-0.00017$ | $-0.00022$ | $-0.00026$ | $-0.00030$ | $-0.00032$ |
| 0.3 | 480 | 0.7 | $-0.00074\pm3$ | $-0.00082$ | $-0.00084$ | $-0.00086$ | $-0.00087$ | $-0.00088$ |
| 0.5 | 480 | 0 | $0.00036\pm3$ | $0.00020$ | $0.00014$ | $0.00004$ | $-0.00005$ | $-0.00012$ |
| 0.5 | 480 | 0.7 | $-0.00105\pm3$ | $-0.00097$ | $-0.00103$ | $-0.00108$ | $-0.00111$ | $-0.00114$ |

(3000 samples; standard errors of the coefficients $0.00002$–$0.00004$, in units of the last digit $2$–$4$.) The coefficients move towards $\frac12\nu''$ as $\eta$ decreases; for $\ell=0$ an extrapolation linear in $\eta^{1-\alpha}$ gives $-0.00012$ and $0.00035$. The last row is flat and agrees within about 10 %. The full coefficient ("all") is far from the limit at these sizes, as the slow rate predicts.

**Degenerate cases.** Nodal components of the plane wave: $\varphi=\ell c(\ell)=0$, Claim 5 gives $\operatorname{Var}N_R=o(R^{m+1})$ and no more; consistent. If $B(R)$ is bounded, chaoses of order $\ge3$ have the same order $R^m$, so the hypothesis $B(R)\to\infty$ in Claim 2 (b) cannot be dropped. In Claim 8 (b) the two restrictions on $\delta$ come from the third chaos ($\delta\le\alpha$) and from the scale $R$ itself ($\delta\le2-2\alpha$).

**Literature** (searched 06:53–06:58 PT, after the first full version of the proofs had been saved at 06:53 PT; no text from an older copy of this repository came up). Closest are:
- D. Beliaev, M. McAuley, S. Muirhead, arXiv:2303.07823 (Fact 3; $\operatorname{Var}N_R\le CR^m\int_{\Lambda_{2R}}\tilde K$, sharp in order for regularly varying $K$; constant for $K\in L^1$); arXiv:2205.09085 (central limit theorem, fast decay); arXiv:1908.10708 ($m=2$, lower bounds, $\operatorname{Var}\ge cR^3$ for the plane wave at certain levels); arXiv:1905.09759 ($m=2$, $\nu_\star\in C^1$ from decay of four-arm events for some fields).
- M. McAuley, S. Muirhead, arXiv:2501.14707: clusters of the Gaussian free field on $\mathbb Z^d$, chaos expansion of the count; for $d=3$ Gaussian or second-order Hermite limits, variances with $(\mu'(\ell))^2$, $\frac12(\mu''(\ell))^2$, away from the critical levels; whether $\mu''(0)\ne0$ is left open there. This is the discrete model of Claims 4 and 8 (b), (c).
- M. McAuley, arXiv:2601.04002 (quasi-association, concentration, quantitative central limit theorem).

Verdict: for smooth fields I found none of the Claims 2, 5, 6, 7 (b), 8 in the literature. The use of the chaos expansion for a non-local count is due to arXiv:2501.14707; new, as far as I can see, are the estimate through $B(R)$ (sharp for oscillating covariances), the function $\varphi$ and Claims 5, 6, the bound for two arms at every level (no non-criticality is assumed), and existence in 8 (d).

---

## 13. Remarks on the statements

1. Claim 2: for the ball $\Lambda_R$ has diameter $2R$, while $B(R)$ refers to the cube of side $R$; harmless, since $B(cR)\le C_cB(R)$.
2. Claim 8 (a): the bound holds uniformly in $\ell\in\mathbb R$. In (b) the proof gives the error $C_\varepsilon(R^{2m-2+\varepsilon}+R^{2m-3\alpha+\varepsilon})$.
3. Claim 7 (b): it is the *second* moment that is needed in Claim 8 (pairs of points at the same level); the first moment alone would give a weaker exponent.
4. In the class $(\mathrm{SC})_\alpha$ the estimates for $\partial^\beta\rho$ are used only up to a finite order.
5. Fact 3 was not needed; Lemma 2 gives a proof of the two-point bound for both windows. Fact 2 is used for unit cubes of affine subspaces only.
6. Fact 1 (for balls) and Facts 2, 4, 5 were used as stated and not re-proved here.
