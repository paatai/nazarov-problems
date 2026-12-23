Curated by Paata Ivanisvili

# Statements for a blind reconstruction (N183, report A3)

Written 05:35 PT, 22 December 2026. Statements only; no proofs, no hints. The reader may use the statements of `blind_statements_A2.md` (hard spheres) as background, and may assume the general theory for finite systems and the jump conditions stated in `blind_statements_A.md`.

**Setting.** $v=(\xi,v_\perp)\in\mathbb R\times\mathbb R^2$, $\mathsf g=v-v_*$, $\hat{\mathsf g}=\mathsf g/|\mathsf g|$, $v'=\frac{v+v_*}2+\frac{|\mathsf g|}2\sigma$, $v_*'=\frac{v+v_*}2-\frac{|\mathsf g|}2\sigma$, $d\bar\sigma$ the normalized measure on $S^2$. Let $0\le\gamma\le1$ and let $b:[-1,1]\to[0,\infty)$ be bounded, measurable, not zero almost everywhere, even, with $\int b(\sigma\cdot e)d\bar\sigma=1$.
$$Q(f,f)(v)=\int_{\mathbb R^3}\int_{S^2}|\mathsf g|^\gamma b(\sigma\cdot\hat{\mathsf g})(f'f_*'-ff_*)\,d\bar\sigma\,dv_* .$$
$M_\pm$ are Maxwellians with parameters $(\rho_\pm,u_\pm,T_\pm)$ that satisfy the jump conditions, $u_->0$, $u_-^2>\frac53T_-$; $(j,P,E)$ are the common fluxes $\int\xi(1,\xi,|v|^2)M_\pm dv$.

**Theorem 7.** The equation $\xi\partial_xf=Q(f,f)$ has a mild solution $f>0$ on $\mathbb R\times\mathbb R^3$ with:
(a) $f$ is axisymmetric and $\int\xi(1,\xi,|v|^2)f\,dv=(j,P,E)$ for almost every $x$;
(b) $\int_{\lambda\le|v|<4\lambda}|v|^2f\,dv\le C_0P$ for all $\lambda>0$ and $\frac1\rho\int|v|^2f\,dv\le C_0(P/j)^2$ for almost every $x$, with $C_0=C_0(\gamma,b)$; $\sup_x\int|v|^pf\,dv<\infty$ for every $p>2$; the total entropy production is finite;
(c) $f(x,\cdot)\to M_\pm$ as $x\to\pm\infty$, in the sense that $\int\psi f\,dv\to\int\psi M_\pm dv$ for all $\psi\in C_c(\{\xi\ne0\})$, and $\|f(x,\cdot)-M_\pm\|_{L^1}\to0$ in measure on unit intervals.

**Main steps (statements).**

*Truncated equation.* $V_n=\{|v|\le n,|\xi|\ge\frac1n\}$, $b_n=|\mathsf g|^\gamma b\,\mathbf 1\{v,v_*,v',v_*'\in V_n\}$, $p_n(v,v_*)=\int b\,\mathbf 1\{v',v_*'\in V_n\}d\bar\sigma$, $\kappa_n=e^{-n}$. In the coordinate $ds=\rho\,dx$:
$$\xi\partial_sf=g-\alpha f,\quad g=\tfrac1\rho Q_n^+(f,f)+\kappa_nM_n[f],\quad\alpha(v)=\int|\mathsf g|^\gamma p_n\hat f_*dv_*+\kappa_n,\quad\hat f=f/\rho,$$
$M_n[f]$ the Maxwellian on $V_n$ with the same moments $1,\xi,|v|^2$ as $f$. A *regular orbit* is an axisymmetric solution on $\mathbb R$ with fluxes $(j,P,E)$, bounded in $L^{5/2}(V_n)$ and bounded below by a positive constant. $Z_l=\{4^l\le|v|<4^{l+1}\}$, $l\in\mathbb Z$.

*Lemma 4.2.* There is $C_0=C_0(\gamma,b)$ such that for $n\ge n_0(j,P,E)$ every regular orbit satisfies $\sup_s\int_{Z_l}|v|^2f\,dv\le C_0P$ for all $l\in\mathbb Z$.

*Lemma 5.1.* Let $\Lambda'=\max(P^2/j^2,\sup_s\int|v|^2\hat f\,dv)$ and $\bar a_l=\sup_s\int_s^{s+4^{l(1-\gamma)}}\int_{Z_l}|v|^2f\,dvds'$. There are $C_4,q_0$ and for $q\ge q_0$ numbers $c_q>0$, depending only on $q,\gamma,b$, such that for $n\ge n_0(j,P,E,q)$: if $\Lambda'4^{-2l}\le c_q$, then
$$\sum_{i\ge l+1}4^{q(i-l-1)}\bar a_i\le C_4\Lambda'4^{-2l}\bar a_l+e^{-n/2}P .$$

*Proposition 5.2.* For $n\ge n_0(j,P,E,q)$ every regular orbit satisfies for all $s$, $l$: $\int|v|^2\hat f\,dv\le C_0(P/j)^2$ and $\int_{Z_l}|v|^2f\,dv\le C_q\big(\frac P{j4^l}\big)^qP$.

*Lemma 6.0.* If $F\in L^1(S^2)$ and $F(\omega)=F(\sigma)$ for almost all $(\omega,\sigma)$ with $b(\omega\cdot\sigma)>0$, then $F$ is constant.

*Compactness.* The statements of the compactness theorem for A2 hold for these kernels with the bounds of Proposition 5.2 instead of $\int|v|^2f\le C_0P$ and the bound of the moment of order $7/2$.

**Not claimed:** $\gamma<0$, non-cutoff kernels, unbounded $b$, uniqueness, stability, smoothness.
