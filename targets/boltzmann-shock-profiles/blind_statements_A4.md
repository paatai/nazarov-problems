Curated by Paata Ivanisvili

# Statements for a blind reconstruction (N183, report A4)

Written 05:45 PT, 22 December 2026. Statements only; no proofs, no hints. The reader may assume everything that is stated in `blind_statements_A2.md` (hard spheres), in particular the bounds and the compactness theorem for the truncated equations.

**Setting.** Hard spheres in $\mathbb R^3$; $M_\pm$ Maxwellians that satisfy the jump conditions, $u_->0$, $u_-^2>\frac53T_-$; $J=(j,P,E)$ their common fluxes. $f_n$, $n\ge n_0$, are the profiles of the truncated equations of A2 (regular orbits from $M_-^n$ to $M_+^n$, total entropy production at most $H$), in the coordinate $ds=\rho\,dx$. $f$ is the profile obtained in A2 as the limit of $f_{n_k}(s_k+\cdot)$.

**Theorem 6.** After a change on a null set $f$ has the following properties; $R_J,C_J$ depend only on $J$.
(a) $\sup_x\rho(x)\le R_J$; $\sup_x\int_{|v|>B}|v|^2f(x,v)dv\le C_JB^{-3/2}$ for $B\ge1$; $\int_{|\xi|<r}f(x,v)dv\le C_Jr$ for all $x$ and $0<r\le1$.
(b) $x\mapsto f(x,\cdot)$ is uniformly continuous with values in $L^1((1+|v|^2)dv)$.
(c) $f(x,\cdot)\to M_\pm$ in $L^1((1+|v|^2)dv)$ as $x\to\pm\infty$.
(d) $\int_{x_1}^{x_2}\int f|\log f|\,dvdx<\infty$ for $x_1<x_2$; $\sup_x\int Q^\pm(f,f)dv<\infty$; $\xi\partial_xf=Q(f,f)$ in the sense of distributions on $\mathbb R\times\mathbb R^3$.

**Main steps (statements), uniformly in $n\ge n_1(J)$ and $s\in\mathbb R$.**

*Lemma 1.* There are $c_*>0$ and $K:(0,1]\to(0,\infty)$ with $|\{s'\in[s,s+1]:\rho_n(s')>K(\epsilon)\}|\le\epsilon$ and $\int_{\{1<|v_\perp|<2,1<\xi<2\}}f_n(s,v)dv\ge c_*$.

*Lemma 2.* $\rho_n(s)\alpha_n(s,v)\ge c_1>0$ for all $v\in V_n$, and $\alpha_n(s,v)\ge0.4|v|$ if $|\xi|\le\frac{|v|}{100}$.

*Lemma 3.* $\int|v|f_n(s,v)dv\le C_J$.

*Lemma 4.* $\rho_n(s)\le R_J$.

*Lemma 5.* $\int_{|\xi|<r}f_n(s,v)dv\le C_Jr$; $\int_{|v|>B}|v|^2f_n(s,v)dv\le C_JB^{-3/2}$; $\int_{|\xi|\ge r}|f_n(s,v)-f_n(s',v)|dv\le\frac{C_J}r|s-s'|$.

**Not claimed:** uniqueness, monotonicity, stability, smoothness, exponential convergence.
