Curated by Paata Ivanisvili

# N050, statements D3 (part 3, integer dimension, no growth condition): blind reconstruction

Start time (America/Los_Angeles): Wed Dec 30 04:25:46 AM PST 2026. End time: Wed Dec 30 05:01:16 AM PST 2026

Files read: blind_inputs/n050_D3_blind_statements.md (md5 64ca7dedb1b162fcfa0d46bc108dde07), my own reports n041_D_blind_reconstruction.md ("Part 1", md5 9b39e108fd276dc68b9bf80bbe5246d0) and n050_D2_blind_reconstruction.md ("Part 2", md5 52ee4d617792d1a35826d4999d36f739). No constructor's text, audit or hostile report was opened. No level 2 hints were asked for.

## Status table

| Statement | Verdict | Level | Remarks | Where |
|---|---|---|---|---|
| Main new step (Theorem A) | PROVED | 1 | | Sections 1-5 |
| Theorem 7 | PROVED | 1 | also with P(1) + T(1) finite in place of the growth bound | Sections 6, 7 |
| Theorem 6* | PROVED | 1 | from Theorem 7 and Part 2 | Section 7 |
| Theorem 5* | PROVED | 1 | from Theorem 7 and Part 2, with the changes listed in Section 7; uses the two allowed theorems | Section 7 |

# 0. Conventions

"Part 1" = n041_D_blind_reconstruction.md, "Part 2" = n050_D2_blind_reconstruction.md. From Part 1 we use, for $s=n$: the functions $h,\theta,g,\gamma,P,T$ ($h(r)=\nu(B(0,r))$, $0\in\operatorname{supp}\nu$ the base point, $g=hr^{1-n}$, $\gamma=hr^{-n-1}$, $P(r)=\int_0^rg\frac{dt}t$, $T(r)=\int_r^\infty\gamma\frac{dt}t$), formulas (0.1)–(0.10), Lemmas 0.1, 0.2, the class $\mathcal S$ with (S1), (S2), Lemma 1.1 (pressure limits), Lemma 1.3 (tidal limits, with $\lfloor s+1\rfloor=n+1$). None of these uses $s\notin\mathbb Z$. We write [1:(0.5)] for formula (0.5) of Part 1, and so on.

$\mathcal N$ is the class of all reflectionless $\nu\ne0$ with (G2') $\nu(B(x,r))\le C_0'\nu(B(y,r))$ for $x,y\in\operatorname{supp}\nu$, $r>0$ ($C_0'=C_0^2$) and $P(1)+T(1)<\infty$. By [1:0.1] measures as in Theorem 7 belong to $\mathcal N$. $\mathcal N$ is invariant under dilations and under translations that move a point of the support to $0$; for another base point $h,g,P,T$ change at most by the factor $C_0'$. $C,c>0$ are *admissible*: they depend only on $n,d,C_0$. For $x\in\operatorname{supp}\nu$, $t>0$ let
$$\sigma_t(x)=\int_{|x-y|<t}\frac{(x-y)\otimes(x-y)}{|x-y|^{n+1}}d\nu(y)\ge0,\qquad e_t(x)=\operatorname{tr}\sigma_t(x)=\int_{|x-y|<t}|x-y|^{1-n}d\nu(y).$$
By [1:(0.5)] $cP(t)\le e_t(x)\le C(P(t)+g(t))$. The main new step reads, up to admissible constants (sums over dyadic $t$ and the integrals $P$, $T$ are comparable):

**Theorem A.** *There is an admissible $A_0$ with $P(r)\le A_0\max(g(r),r^2T(r))$ for all $\nu\in\mathcal N$, $r>0$.*

*Idea.* If $P\gg g$, $r^2T$ on a long range of scales, $\nu$ is almost a stationary $(n-1)$-dimensional object with stress $\sigma$. Since $P(0+)=0$, the function $g$ cannot stay bounded below. But a drop of $g$ costs normal energy (Lemma 1.1), and normal energy is at most $P\cdot$flatness$^2$. As long as $g$ does not drop, the measure does not split into sheets and flatness improves geometrically. So $g$ has to drop by a factor within the range of ratio $(P/g)^{C}$, and then too little of $P$ is used up in each step.

# 1. A drop of $g$ costs normal energy

**Lemma 1.1.** *Let $m$ be a finite measure on $\mathbb R^d$, $\iint|x-y|^{1-n}dm\,dm<\infty$, and $V$ a linear subspace of dimension $n-1$. Then for all $u>0$*
$$u^{1-n}\iint e^{-|x-y|^2/2u^2}dm\,dm\le C(n)\iint\frac{|P_{V^\perp}(x-y)|^2}{|x-y|^{n+1}}dm\,dm .$$

Proof. Let $\mathcal E(u)$ be the double integral on the left, $z=x-y$, $z'=P_Vz$, $z''=P_{V^\perp}z$. For a unit vector $v$ the function $(1-\frac{(v\cdot z)^2}{u^2})e^{-|z|^2/2u^2}=-u^2\partial_v^2e^{-|z|^2/2u^2}$ has a non-negative Fourier transform, so $\iint\frac{(v\cdot z)^2}{u^2}e^{-|z|^2/2u^2}\le\mathcal E(u)$. Sum over an orthonormal basis of $V$: $u\mathcal E'(u)=\iint\frac{|z|^2}{u^2}e^{-|z|^2/2u^2}\le(n-1)\mathcal E(u)+\iint\frac{|z''|^2}{u^2}e^{-|z|^2/2u^2}$, that is $\frac d{du}(u^{1-n}\mathcal E(u))\le\iint|z''|^2u^{-n-2}e^{-|z|^2/2u^2}$. Integrate over $(u_0,u)$; $\int_0^\infty u^{-n-2}e^{-|z|^2/2u^2}du=C|z|^{-n-1}$. Finally $\liminf_{u_0\to0}u_0^{1-n}\mathcal E(u_0)=0$, because $\int_0^1u^{1-n}\mathcal E(u)\frac{du}u\le C\iint|z|^{1-n}dm\,dm<\infty$. $\square$

With $m=\nu\mathbf 1_{B(z,t)}$, $u=t$ we get for $\nu\in\mathcal N$, $z\in\operatorname{supp}\nu$, $t>0$ and *every* $V$

(1.1) $\displaystyle g(t)\,h(t)\le C\iint_{B(z,t)^2}\frac{|P_{V^\perp}(x-y)|^2}{|x-y|^{n+1}}\,d\nu\,d\nu .$

# 2. Large $P$: almost monotone densities and almost stationarity

**2.1. General estimates.** In this section $\nu\in\mathcal N$, $g(1)=1$, $p:=P(1)\ge2$ and $T(1)\le p$. For $z\in\operatorname{supp}\nu$, $0<t\le1$ we call $X\in C_c^2(\mathbb R^d;\mathbb R^d)$ *$t$-normalized at $z$* if $\operatorname{supp}X\subset B(z,t)$, $|X|\le t$, $|DX|\le1$, $|D^2X|\le\frac1t$.

**Lemma 2.1.** *For such $X$: $\ |\int\sigma_t:DX\,d\nu|\le C\,h(t)\,\mathsf e(t)$, where*

(2.1) $\displaystyle\mathsf e(t)=p\,t+\frac1t\int_0^{2t}g(u)\,du+t\int_t^4g(u)\frac{du}{u^2}.$

Proof. Let $c_t(z)$ be the vector $c_\rho$ in [1:(0.8)] for the base point $z$ and $\rho=t$. The pairs with $|x-y|\ge t$ in the first integral of [1:(0.8)] contribute at most $Ch(t)g(t)$, the second integral at most $Ch(t)t^2T(t)$, the right side at most $t|c_t(z)|h(t)$. For $|x-y|<t$, $X(x)-X(y)=DX(x)(x-y)+O(\frac{|x-y|^2}t)$ gives $\frac12\int\sigma_t:DXd\nu$ with an error $\frac Ct\iint_{x\in B(z,2t),|x-y|<t}|x-y|^{2-n}\le Ch(t)\frac1t\int_0^{2t}g\,du$. It remains to bound $t^2T(t)$ and $t|c_t(z)|$. First $t^2T(t)=t^2T(1)+t^2\int_t^1g\frac{du}{u^3}\le pt+t\int_t^1g\frac{du}{u^2}$. For $c_t(z)$ use the functions $\phi_t$ of Lemma 2.2 in Part 1 (base point $z$), $\int\phi_td\nu=1$: $c_t(z)=I_t(\phi_t)$, and as there $c_t(z)-c_1(z)=\int_{2t<|y-z|\le2}\frac{y-z}{|y-z|^{n+1}}d\nu(y)$, which is at most $C\int_t^4g\frac{du}{u^2}$; by [1:(0.7)] $|c_1(z)|\le C(P(4)+g(4)+T(1))\le Cp$. $\square$

**2.2. Density ratios.** Let $\zeta\in C_c^\infty((\frac12,1))$, $\zeta\ge0$, $\zeta\not\equiv0$, $\psi(r)=\int_r^\infty\zeta(u)^2\frac{du}u$ (constant $>0$ on $[0,\frac12]$, $0$ on $[1,\infty)$). Let $\hat e=\frac1pe_1$; so $c\le\hat e\le C$ on $\operatorname{supp}\nu$. For $z\in\operatorname{supp}\nu$, $0<t\le1$ let
$$\Theta(z,t)=t^{1-n}\int\psi\Big(\frac{|x-z|}t\Big)\hat e(x)\,d\nu(x),\qquad c\,g(t)\le\Theta(z,t)\le C\,g(t).$$

**Lemma 2.2.** $\displaystyle t\,\partial_t\Theta(z,t)\ge-\frac Cp\,g(t)\Big[\mathsf e(t)+\int_t^2g\,\frac{du}u\Big]$ *for $0<t\le1$, $z\in\operatorname{supp}\nu$. More precisely, with $\hat n=\frac{x-z}{|x-z|}$, $\zeta_t=\zeta(\frac{|x-z|}t)$,*
$$t\,\partial_t\Theta(z,t)=\frac{t^{1-n}}p\int\zeta_t^2\,\big(e_t-(n-1)\,\hat n\cdot\sigma_t\hat n\big)d\nu+O\Big(\frac{g(t)}p\Big[\mathsf e(t)+\int_t^2g\frac{du}u\Big]\Big).$$

Proof. With $\psi_t=\psi(\frac{|x-z|}t)$ we have $t\partial_t\Theta=\frac{t^{1-n}}p\int(\zeta_t^2-(n-1)\psi_t)e_1d\nu$, and $0\le e_1-e_t\le C\int_t^2g\frac{du}u$. The field $c\,\psi_t\,(x-z)$ is $t$-normalized and $D(\psi_t(x-z))=\psi_tI-\zeta_t^2\hat n\otimes\hat n$; so Lemma 2.1 gives $\int\psi_te_td\nu=\int\zeta_t^2\hat n\cdot\sigma_t\hat n\,d\nu+O(h(t)\mathsf e(t))$. This is the second formula. For the first one we need

(2.2) $\displaystyle\int\zeta_t^2\,\hat n\cdot\sigma_t\hat n\,d\nu\le\frac1{n-1}\int\zeta_t^2\,e_t\,d\nu+C\,h(t)\,\mathsf e(t).$

Let $a=\zeta_t\hat n$, $|a|\le C$, $|Da|\le\frac Ct$, and apply [1:(0.10)] to $\nu\mathbf 1_{B(z,2t)}$. As $(a(x)\cdot z')(a(y)\cdot z')=\frac12(a(x)\cdot z')^2+\frac12(a(y)\cdot z')^2-\frac12((a(x)-a(y))\cdot z')^2$ for $z'=x-y$, and similarly for $a(x)\cdot a(y)$, we get $\iint\frac{(a(x)\cdot z')^2}{|z'|^{n+1}}\le\frac1{n-1}\iint|a(x)|^2|z'|^{1-n}+\frac12\iint|a(x)-a(y)|^2|z'|^{1-n}$. The pairs with $|z'|\ge t$ contribute at most $Ch(t)g(t)$; for $|z'|<t$ the last integral is at most $\frac C{t^2}h(t)\int_0^{2t}u^2g\frac{du}u\le Ch(t)\frac1t\int_0^{2t}g\,du$. $\square$

**Lemma 2.3 (upper bound for $g$).** *There is an admissible $C_1$, and for every $L\ge1$ there is $p(L)$, such that for $\nu$ as in 2.1 with $p\ge p(L)$: $g(t)\le C_1$ for $p^{-L}\le t\le1$.*

Proof. For $u\le\frac12$ we have $g(u)\le CP(2u)\le Cp$. Let $C_1\ge2$ and let $t_1$ be the infimum of all $t\in[p^{-L},1]$ with $g\le C_1$ on $[t,1]$. By Lemma 2.2, $\partial_{\log t}\log\Theta(z,t)\ge-\omega(t)$, $\omega(t)=\frac Cp[\mathsf e(t)+\int_t^2g\frac{du}u]$. Let $t\in[t_1,1]$. Then $t\int_t^4g\frac{du}{u^2}\le CC_1$ and $\int_t^2g\frac{du}u\le CC_1(1+L\log p)$. In $\frac1t\int_0^{2t}g\,du$ the part $u\ge t_1$ is at most $CC_1$; for $u<t_1$, $g(u)\le(\frac{t_1}u)^{n-1}g(t_1)$ since $h$ is non-decreasing, and $g(u)\le Cp$, so $g(u)\le(Cp)^{1-\frac1n}\big(C_1(\frac{t_1}u)^{n-1}\big)^{\frac1n}$, and this part is at most $CC_1p^{1-1/n}$. Hence $\omega(t)\le Ct+CC_1\big(p^{-1/n}+\frac{1+L\log p}p\big)$ and $\int_{t_1}^1\omega\frac{dt}t\le C+CC_1L\log p\,\big(p^{-1/n}+\tfrac{1+L\log p}p\big)\le C+1$ for $p\ge p(L,C_1)$. So $g(t)\le C\Theta(0,t)\le Ce^{C+1}\Theta(0,1)\le C''$ on $[t_1,1]$, with $C''$ independent of $C_1$. Take $C_1=2^nC''$. If $t_1>p^{-L}$, then $g(t)\le2^{n-1}g(t_1)<C_1$ for $\frac{t_1}2\le t\le t_1$, a contradiction. $\square$

**2.3. The window.** Let $L\ge5$, $p\ge p(L)$ and

(2.3) $W=[p^{-L+2},p^{-2}].$

For $t\in W$ the part of $\frac1t\int_0^{2t}g\,du$ over $u<p^{-L}$ is at most $\frac{Cp\cdot p^{-L}}t\le1$. So by Lemmas 2.1–2.3 and their proofs, for $t\in W$, $z\in\operatorname{supp}\nu$ and $p\ge p(L)$:

(2.4) $\mathsf e(t)\le C$, $\quad t^2T(t)\le C$, $\quad|c_t(z)|\le\frac Ct$, $\quad\frac12p\le p-CL\log p\le P(t)\le p$;

(2.5) $|\int\sigma_t:DX\,d\nu|\le C\,h(t)$ for all $X$ that are $t$-normalized at $z$;

(2.6) $\Theta(z,t')-\Theta(z,t)\ge-\omega_*:=-C\frac{(L\log p)^2}p$ for $t<t'$ in $W$, and $\Theta(z,t)\le C$;

(2.7) $\hat e-\frac1pe_t=O\big(\frac{L\log p}p\big)$ on $\operatorname{supp}\nu$.

The compactness lemma of Part 1 can be applied at every scale of the window: *if $p_j\to\infty$, $\nu_j$ as in 2.1 with $P_j(1)=p_j$, $t_j\in W_j$, $z_j\in\operatorname{supp}\nu_j$ and $g_j(t_j)\ge\frac12$, then for a subsequence the measures $\nu_j(z_j+t_j\,\cdot)/\nu_j(B(z_j,t_j))$ converge weakly to some $\nu\in\mathcal S$, with a matrix function $\hat\sigma$, and $\hat e_j(z_j+t_j\,\cdot)$ times these measures converge to $\operatorname{tr}\hat\sigma\,\nu$.* [Lemma 1.1 of Part 1: for the dilated measures $P(1)=\frac{P_j(t_j)}{g_j(t_j)}\to\infty$ and $T(1)=\frac{t_j^2T_j(t_j)}{g_j(t_j)}\le C$. By (2.7) and (2.4), $\hat e_j=\frac{e_{t_j}}{P_j(t_j)}+o(1)$. If $P$ is computed at $z_j$ instead of $0$, a factor in $[C^{-1},C]$ appears; so in $\mathcal S$ we allow bounds $c\le\operatorname{tr}\hat\sigma\le C$ with admissible constants, and $\hat\sigma$ may be multiplied by such a factor. The same convention is used for the normalized functions $\Theta_j$, which differ from $\Theta(z_j+t_j\,\cdot,t_j\,\cdot)$ by the factor $g_j(t_j)^{-1}\in[c,C]$.]

# 3. Windows without a drop

**3.1. Assumption and choice of a sub-window.** From now on until the end of Section 4 we assume in addition to 2.1

(3.1) $g(t)>\frac12$ for $p^{-L}\le t\le1$, where $L=4+3N$ and $N\ge1$ is an integer.

Later $N$ is an admissible constant and $p\to\infty$. For $t\in W$ we have $\frac12<g(t)\le C_1$ and $c\le\Theta(z,t)\le C$. Divide $W$ into $N$ intervals $[a_l,b_l]$ with $b_l=p^3a_l$, and let $v_l(z)=(\Theta(z,b_l)-\Theta(z,a_l))^+$. By (2.6) $\sum_lv_l\le C+N\omega_*\le C$ for $p\ge p(L)$. So for some $l$ the mean value of $v_l$ over $B(0,1)$ is at most $\frac CN$. Fix this $l$ and write $a=a_l$, $b=b_l$, $v=v_l$; so

(3.2) $b=p^3a$, $\ [a,b]\subset W$, $\ v(z)=(\Theta(z,b)-\Theta(z,a))^+$, and $\Theta(z,t')-\Theta(z,t)\le v(z)+2\omega_*$ for $a\le t<t'\le b$.

$\nu$ is doubling on its support; by the weak type estimate for the maximal function there is $z_0\in\operatorname{supp}\nu\cap B(0,\frac12)$ with

(3.3) $\displaystyle\frac1{\nu(B(z_0,t))}\int_{B(z_0,t)}v\,d\nu\le\frac{C_2}N$ for all $0<t\le\frac12$.

**3.2. Rigidity. Lemma 3.1.** *Let $\nu\in\mathcal S$ with matrix function $\hat\sigma$, $\mu=\operatorname{tr}\hat\sigma\,\nu$, $c\le g_\nu(t)\le C$ for all $t>0$, and suppose that $\Theta_\nu(w,t)=t^{1-n}\int\psi(\frac{|x-w|}t)d\mu(x)$ does not depend on $t\in(0,\infty)$, for every $w\in\operatorname{supp}\nu$. Then there are an $(n-1)$-plane $V$ and $\kappa_0>0$ with $\mu=\kappa_0\mathcal H^{n-1}|_V$, and $\hat\sigma=\frac{\operatorname{tr}\hat\sigma}{n-1}P_V$ $\nu$-almost everywhere.*

Proof. As in Lemma 2.2, now with (S2) for $\psi_t(x-w)$: $0=t\partial_t\Theta_\nu(w,t)=t^{1-n}\int\zeta_t^2(\operatorname{tr}\hat\sigma-(n-1)\hat n\cdot\hat\sigma\hat n)d\nu$, $\hat n=\frac{x-w}{|x-w|}$. By (S1) the integrand is $\ge0$, so $\hat n\cdot\hat\sigma(x)\hat n=\frac{\operatorname{tr}\hat\sigma(x)}{n-1}$, and as this is the largest possible value of the form $\hat\sigma(x)$ on unit vectors, $\hat\sigma(x)(x-w)=\frac{\operatorname{tr}\hat\sigma(x)}{n-1}(x-w)$ for $\nu$-almost every $x$. Using a countable dense set of points $w$, for $\nu$-almost every $x$ this holds for all $w\in\operatorname{supp}\nu$. The space $V_0$ spanned by $\{x-w:w\in\operatorname{supp}\nu\}$ is the same for all $x\in\operatorname{supp}\nu$. So $\hat\sigma(x)=\frac{\operatorname{tr}\hat\sigma(x)}{n-1}I$ on $V_0$, hence $\dim V_0\le n-1$. As $\operatorname{supp}\nu\subset x+V_0$ and $h_\nu(t)\ge ct^{n-1}$, [1:(0.2)] gives $\dim V_0\ge n-1$. So $\dim V_0=n-1$ and $\hat\sigma=\frac{\operatorname{tr}\hat\sigma}{n-1}P_{V_0}$. Now (S2) for $\varphi\,e$, $e\in V_0$, says $\int\partial_e\varphi\,d\mu=0$; so $\mu$ is invariant under translations by $V_0$. $\square$

**Lemma 3.2 (flatness inside the window).** For $z\in\operatorname{supp}\nu$, $t>0$ let $\beta(z,t)^2=\inf_V\frac1{\nu(B(z,t))}\int_{B(z,t)}\frac{\operatorname{dist}(x,V)^2}{t^2}d\nu\le1$ ($V$ affine $(n-1)$-planes). *For every $\epsilon>0$ there are $\epsilon_2>0$, $\Lambda_2$, admissible for given $\epsilon$, and $p(\epsilon,L)$ such that $\beta(z,t)\le\epsilon$, if $p\ge p(\epsilon,L)$, $z\in\operatorname{supp}\nu$, $\Lambda_2a\le t\le b/\Lambda_2$ and the mean value of $v$ over $B(z,\Lambda_2t)$ is at most $\epsilon_2$.*

Proof. Otherwise there are $\nu_j$, $p_j\to\infty$, $z_j,t_j$ as in the lemma with $\Lambda_2=j$, $\epsilon_2=j^{-n}$ and $\beta_j(z_j,t_j)>\epsilon$. By 2.3 the normalized dilates at $(z_j,t_j)$ converge (subsequence) to some $\nu\in\mathcal S$, and $\hat e_j$ times them to $\mu=\operatorname{tr}\hat\sigma\,\nu$. As $t_j/a_j\to\infty$, $b_j/t_j\to\infty$ and $\frac12<g_j\le C_1$ on $[a_j,b_j]$, $c\le g_\nu\le C$ on $(0,\infty)$. The normalized functions $\Theta_j$ converge to $\Theta_\nu$, locally uniformly in $(w,t)$, $w_j\to w$. By (3.2) $(\Theta_j(w,t')-\Theta_j(w,t))^+\le Cv_j(w)+2C\omega_{*,j}$ for fixed $t<t'$ and large $j$, and the mean values of $v_j$ over the balls of radius $R$ around the base point are at most $C(\frac jR)^{n-1}j^{-n}$ (compare the masses of the balls of radius $R$ and $j$), so they tend to $0$ for every $R$. So $\Theta_\nu(w,t')\le\Theta_\nu(w,t)$ for all $w\in\operatorname{supp}\nu$, and by (2.6) also $\ge$. By Lemma 3.1 $\operatorname{supp}\nu$ is an $(n-1)$-plane, so $\beta_j(z_j,t_j)\to0$, a contradiction. $\square$

**3.3. Weighted flatness and the energy estimate.** For $z\in\operatorname{supp}\nu$, $a\le t\le b$ let $\beta^b(z,u)=\beta(z,u)$ for $u\le b$, $\beta^b(z,u)=1$ for $u>b$, and
$$\delta(z,t)=\sup_{i\ge0}2^{-i/2}\beta^b(z,2^it)\in(0,1].$$

(3.4) $\delta(z,t)^2\ge\frac t{2b}$; $\quad\delta(z,\frac t2)=\max\big(\beta(z,\tfrac t2),2^{-1/2}\delta(z,t)\big)$.

Let $V_{z,t}$ be an optimal plane for $\beta(z,t)$, and write $x''$ for $P_{V^\perp}x$, $V$ the direction of $V_{z,t}$.

**Lemma 3.3.** *Let $z\in\operatorname{supp}\nu$, $a\le t\le b$, $\delta=\delta(z,t)$, $p\ge p(L)$. (a) $\int_{B(z,2^it)}\operatorname{dist}(x,V_{z,t})^2d\nu\le C\,2^{i(n+2)}\delta^2\,t^2h(t)$ for $i\ge0$, $2^it\le b$. (b) For $\rho\ge1$, $8\rho t\le b$, $\displaystyle\iint_{B(z,\rho t)^2}\frac{|x''-y''|^2}{|x-y|^{n+1}}d\nu\,d\nu\le C_\rho\,p\,\delta^2\,h(t)$.*

Proof. *(a)* This is (4.4) of Part 2 with $n-1$ in place of $n$. We only need non-degeneracy: for $t\le s\le b$ and an affine $(n-2)$-plane $V'$, the $c_3s$-neighbourhood of $V'$ in $B(z,s)$ has at most $\frac14$ of the mass of $B(z,s)$. It is covered by $Cc_3^{-(n-2)}$ balls of radius $c_3s$ with centres in the support, and $h(c_3s)\le C(c_3s)^{n-1}\le Cc_3^{n-1}h(s)$ if $c_3s\ge p^{-L}$, by $\frac12<g\le C_1$; so the mass is at most $Cc_3h(s)$. As in 4.3 of Part 2, optimal planes at consecutive scales satisfy $\operatorname{dist}(x,V_{z,t})\le\operatorname{dist}(x,V_{z,2^it})+C2^{3i/2}\delta t$ on $B(z,2^it)$, and $h(2^it)\le C2^{i(n-1)}h(t)$.

*(b)* We may assume $z=0$. Let $\chi$ be a cut-off, $\chi=1$ on $B(0,\rho t)$, $\chi=0$ off $B(0,2\rho t)$, $|\nabla\chi|\le\frac1{\rho t}$, $\bar b=\int\chi^2x''d\nu/\int\chi^2d\nu$, $\mathsf a(x)=x''-\bar b$, $Y=\chi^2\mathsf a$; $\int Yd\nu=0$. By (a) $|\bar b-b_0|\le C_\rho\delta t$, where $V_{z,t}=\{x''=b_0\}$. Exactly as in 4.4 of Part 2, [1:(0.8)] for $Y$ (its right side is $0$) gives with $B'=B(0,4\rho t)$
$$\frac12\iint_{B'\times B'}\frac{|\chi\mathsf a(x)-\chi\mathsf a(y)|^2}{|x-y|^{n+1}}=\frac12\iint_{B'\times B'}\frac{(\chi(x)-\chi(y))^2\mathsf a(x)\cdot\mathsf a(y)}{|x-y|^{n+1}}-\int\chi^2\mathsf a(x)\cdot\int_{|y|>4\rho t}\Big[\frac{\mathsf a(x)-\mathsf a(y)}{|x-y|^{n+1}}+\frac{\mathsf a(y)}{|y|^{n+1}}\Big]d\nu d\nu .$$
The first integral on the right is at most $\frac C{(\rho t)^2}\big(P(8\rho t)+g(8\rho t)\big)\int_{B'}|\mathsf a|^2d\nu\le C_\rho\,p\,\delta^2h(t)$ by (a). In the second one the terms with $\mathsf a(x)$ are at most $C\,T(\rho t)\int\chi^2|\mathsf a|^2d\nu\le C_\rho\delta^2h(t)$ by (2.4). The terms with $\mathsf a(y)$ are at most $C_\rho t\int\chi^2|\mathsf a|d\nu\int_{|y|>4\rho t}\frac{|\mathsf a(y)|}{|y|^{n+2}}d\nu(y)$; by (a), Cauchy–Schwarz and dyadic summation the part $|y|\le b$ of the last integral is at most $C_\rho\delta t^{-2}$, and the part $|y|>b$ is at most $C\,T(b)\le\frac C{b^2}\le\frac{C\delta^4}{t^2}$ by (2.4), (3.4). So these terms are at most $C_\rho\delta^2h(t)$. $\square$

By (1.1) and Lemma 3.3(b) with $\rho=1$ (this is the only place where the drop inequality is used):

(3.5) $p\,\delta(z,t)^2\ge c_F$ *for all $z\in\operatorname{supp}\nu$, $a\le t\le\frac b8$, with an admissible $c_F\in(0,1)$, if $p\ge p(L)$.*

**3.4. The improvement of flatness.** The next proposition is proved in Section 4.

**Proposition 3.4.** *There is an admissible $\epsilon_F\in(0,1)$ such that, if $\nu$ satisfies 2.1 and (3.1), $[a,b]$, $v$ are as in (3.2), $z\in\operatorname{supp}\nu$, $a\le t\le\frac b8$,*
$$\delta(z,t)\le\epsilon_F,\qquad a\le\delta(z,t)^2\,t,\qquad\frac1{\nu(B(z,2^it))}\int_{B(z,2^it)}v\,d\nu\le\epsilon_F\ \ \Big(0\le i\le\frac1{\epsilon_F}\Big),$$
*and $p\ge p_F(L)$, then $\beta(z,\frac t2)\le2^{-1/2}\delta(z,t)$.*

**3.5. The contradiction. Proposition 3.5 (drop).** *There are admissible $C_*$, $A_*$ such that for $\nu\in\mathcal N$, $r>0$ with $p=\frac{P(r)}{g(r)}\ge A_*$ and $r^2T(r)\le P(r)$ there is $t\in[r\,p^{-C_*},r]$ with $g(t)\le\frac12g(r)$.*

Proof (given Proposition 3.4). Let $\epsilon_F$ be as in 3.4, let $\epsilon_2,\Lambda_2$ be the numbers of Lemma 3.2 for $\epsilon=\epsilon_F$, and choose $N$ with $\frac{C_2}N\le\min(\epsilon_2,\epsilon_F)$, $L=4+3N$, $C_*=L$. We may assume $r=1$, $g(1)=1$. If the claim is false for this $C_*$ and every $A_*$, there are such $\nu$ with (3.1) and arbitrarily large $p$. Take $z_0$ from (3.3), $\Lambda_3=4\Lambda_2\epsilon_F^{-2}$, $t_0=b/\Lambda_3$ and $t_k=2^{-k}t_0$, $\delta_k=\delta(z_0,t_k)$. All radii that occur below are at most $\max(\Lambda_2,2^{1/\epsilon_F})\,b\le\frac12$ for large $p$, so (3.3) applies.
*Start:* for $2^it_0\le b/\Lambda_2$, Lemma 3.2 gives $\beta(z_0,2^it_0)\le\epsilon_F$; for larger $i$, $2^{-i/2}\le(\Lambda_2/\Lambda_3)^{1/2}\le\epsilon_F$. So $\delta_0\le\epsilon_F$.
*Iteration:* let $k_1$ be the integer with $\frac{2p}{c_F}\le2^{k_1}<\frac{4p}{c_F}$. For $k\le k_1$, by (3.5), $\delta_k^2t_k\ge\frac{c_F}p\cdot\frac{c_F}{4p}\cdot\frac b{\Lambda_3}\ge a=p^{-3}b$, if $p$ is large. So as long as $\delta_k\le\epsilon_F$, Proposition 3.4 and (3.4) give $\delta_{k+1}=\max(\beta(z_0,t_{k+1}),2^{-1/2}\delta_k)=2^{-1/2}\delta_k$. Hence $\delta_{k_1}=2^{-k_1/2}\delta_0$ and $p\,\delta_{k_1}^2\le p\,\frac{c_F}{2p}<c_F$. This contradicts (3.5). $\square$

# 4. Proof of Proposition 3.4

**4.1. Set-up.** Suppose that no $\epsilon_F$ has the property. Then for every $j\in\mathbb N$ there is a counterexample $(\nu_j,p_j,[a_j,b_j],v_j,z_j,t_j)$ for $\epsilon_F=\frac1j$, with some $L_j$ and with $p_j$ as large as we like; we take $p_j$ so large that all quantities $\frac{(L_j\log p_j)^2}{p_j}$, $\omega_{*,j}$, ... are at most $\frac1j$. (So $\epsilon_F$ will not depend on $L$. In the same way $\epsilon_2,\Lambda_2$ in Lemma 3.2 do not depend on $L$.) We dilate and translate so that $z_j=0$, $t_j=1$, $\nu_j(B(0,1))=1$; we keep the letters $a_j,b_j$ for the new interval and from now on $p_j$ is the old $p_j$ divided by $G_j=t_j^{1-n}\nu_j(B(z_j,t_j))\in[C^{-1},C]$ (old measure $\nu_j$). With this choice $\hat e_j$ is unchanged and (2.7) keeps its form; $p_j$ is comparable to the new $P_j(1)$. Let $\delta_j=\delta(0,1)$. Then, with $C$ independent of $j$:

(4.1) $\delta_j\to0$, $\ a_j\le\delta_j^2$, $\ b_j\ge\frac1{2\delta_j^2}$, $\ p_j\delta_j^2\ge c$, $\ \beta_j(0,\frac12)>2^{-1/2}\delta_j$; for $a_j\le s\le b_j$: $c\le g_j(s)\le C$, $\frac1s\int_0^{2s}g_jdu\le C$, $s^2T_j(s)\le C$, $|c_s(z)|\le\frac Cs$; and the mean values of $v_j$ over $B(0,R)$ tend to $0$ for every $R$.

By 2.3, the proof of Lemma 3.2 and Lemma 3.1 we may assume that $\nu_j\to\nu$ and $\hat e_j\nu_j\to\mu=\kappa_0\mathcal H^{n-1}|_V$ weakly, $V$ a linear $(n-1)$-space, $\operatorname{supp}\nu=V$. Optimal planes for $\beta_j(0,1)$ converge to $V$; after rotations that tend to $I$ they are $\{x''=b_j''\}$, $x=(x',x'')\in V\times V^\perp$, $V=\mathbb R^{n-1}$, $b_j''\to0$. Let $\mathsf a_j(x)=\delta_j^{-1}(x''-b_j'')$. By Lemma 3.3 with $t=1$

(4.2) $\displaystyle\int_{B(0,2^i)}|\mathsf a_j|^2d\nu_j\le C2^{i(n+2)}$, $\qquad\displaystyle\frac1{p_j}\iint_{B(0,\rho)^2}\frac{|\mathsf a_j(x)-\mathsf a_j(y)|^2}{|x-y|^{n+1}}d\nu_jd\nu_j\le C_\rho\qquad(j\ge j(i),j(\rho)).$

For $a_j\le s\le1$ let $\hat\sigma^s=\frac1{p_j}\sigma_s$ (for $\nu_j$), with the blocks $\hat\sigma^s_{VV}$, $\hat\sigma^s_{\perp V}$, $\hat\sigma^s_{\perp\perp}$, $\hat e^s=\operatorname{tr}\hat\sigma^s\in[c,C]$, $\tau^s=\operatorname{tr}\hat\sigma^s_{\perp\perp}$. By (2.7) $\hat e^s=\hat e_j+o(1)$ uniformly in $s$ and $x$. As $\hat\sigma^s\ge0$, and by (4.2),

(4.3) $\displaystyle0\le\tau^s\le C,\qquad|\hat\sigma^s_{\perp V}|\le C(\tau^s)^{1/2},\qquad\int_{B(0,\rho)}\tau^s\,d\nu_j\le C_\rho\,\delta_j^2 .$

**4.2. The transport estimate.** For a set $\Sigma$ let $\Sigma_r$ be its $r$-neighbourhood.

**Lemma 4.1.** *Let $\delta_j\le s\le1$, $\rho\ge1$, $\Phi\in C_c^2(B(0,\rho))$, $|\Phi|\le1$, $|D\Phi|\le\frac1s$, $|D^2\Phi|\le\frac1{s^2}$, $\Sigma=\operatorname{supp}\Phi$, $v\in V$, $|v|=1$, and $|\partial_{x'}\Phi|\le M$, $|D\partial_{x'}\Phi|\le\frac Ms$ with some $M\le\frac1s$. Then for large $j$ (depending on $\rho$)*
$$\Big|\int\partial_v\Phi\,\hat e^s\,d\nu_j+(n-1)\int\partial_{x''}\Phi\cdot\hat\sigma^s_{\perp V}v\,d\nu_j\Big|\le C_\rho\Big[M\int_{\Sigma_{2s}}\tau^sd\nu_j+\frac{\nu_j(\Sigma_{3s})}{p_j\,s}\Big].$$

Proof. *(i)* Use [1:(0.8)] for $X=\Phi v$ and the radius $\rho$. By (4.1) the second integral and the right side are at most $C_\rho\int|\Phi|d\nu_j$; the pairs with $|x-y|\ge s$ contribute at most $\int|\Phi(x)|\int_{|x-y|\ge s}|x-y|^{-n}d\nu_jd\nu_j\le\frac Cs\nu_j(\Sigma)$; for $|x-y|<s$ Taylor's formula has the error $\frac C{s^2}\iint_{x\in\Sigma_s,|x-y|<s}|x-y|^{2-n}\le\frac C{s^2}\nu_j(\Sigma_s)\int_0^{2s}g_jdu\le\frac Cs\nu_j(\Sigma_s)$. After division by $p_j$

(4.4) $\displaystyle\Big|\int\big(\partial_{x'}\Phi\cdot\hat\sigma^s_{VV}v+\partial_{x''}\Phi\cdot\hat\sigma^s_{\perp V}v\big)d\nu_j\Big|\le\frac{C_\rho\,\nu_j(\Sigma_s)}{p_j\,s}.$

*(ii)* Let $\mathfrak D=\frac{\hat e^s}{n-1}I_V-\hat\sigma^s_{VV}$, a symmetric matrix on $V$ with $\operatorname{tr}\mathfrak D=\hat e^s-\operatorname{tr}\hat\sigma^s_{VV}=\tau^s$. *If $F\in C_c^1$, $|F|\le1$, $|DF|\le\frac Cs$, then*

(4.5) $\displaystyle\Big|\int F\,\mathfrak D\,d\nu_j\Big|\le C\int_{(\operatorname{supp}F)_{2s}}\tau^sd\nu_j+\frac C{p_j}\nu_j\big((\operatorname{supp}F)_{2s}\big).$

First let $q$ be a function with support in $B(w,s)$, $w\in\operatorname{supp}\nu_j$, $|q|\le2$, $|Dq|\le\frac Cs$. As in the proof of (2.2), now with $a=qv$, $\int q^2\,v\cdot\sigma_sv\,d\nu_j\le\frac1{n-1}\int q^2e_sd\nu_j+Ch_j(s)$ for unit vectors $v\in V$; that is, the matrix $\mathsf M=\int q^2\mathfrak D\,d\nu_j$ satisfies $\mathsf M\ge-\frac{C}{p_j}h_j(s)I$. Its trace is $\int q^2\tau^sd\nu_j$, so $|\mathsf M|\le C\int q^2\tau^sd\nu_j+\frac C{p_j}h_j(s)$. In general let $w_i$ be a maximal $\frac s2$-separated subset of $\operatorname{supp}F\cap\operatorname{supp}\nu_j$, and $\chi_i\in C_c^1(B(w_i,s))$ with $\sum\chi_i^2=1$ on $\operatorname{supp}F\cap\operatorname{supp}\nu_j$, $|D\chi_i|\le\frac Cs$. Since $F=\frac12[(1+\frac F2)^2-(1-\frac F2)^2]$, $\int F\mathfrak D\,d\nu_j=\frac12\sum_i\int\big[(\chi_i(1+\tfrac F2))^2-(\chi_i(1-\tfrac F2))^2\big]\mathfrak D\,d\nu_j$. Add the estimates; the balls $B(w_i,s)$ have bounded overlap. This is (4.5).

*(iii)* $\int\partial_v\Phi\,\hat e^s+(n-1)\int\partial_{x''}\Phi\cdot\hat\sigma^s_{\perp V}v=(n-1)\int\partial_{x'}\Phi\cdot\mathfrak Dv+(n-1)\int(\partial_{x'}\Phi\cdot\hat\sigma^s_{VV}v+\partial_{x''}\Phi\cdot\hat\sigma^s_{\perp V}v)$. Use (4.5) for the components of $M^{-1}\partial_{x'}\Phi$ and (4.4), and $M\le\frac1s$. $\square$

**4.3. Horizontal averages.** Let $\varkappa\in C_c^\infty(\{x'\in V:|x'|<1\})$, $\varkappa\ge0$, $\int\varkappa=1$, $\varkappa\ge c$ for $|x'|\le\frac12$, $\varkappa_s(x')=s^{1-n}\varkappa(\frac{x'}s)$. Fix $\chi_0\in C_c^\infty(V^\perp)$, $\chi_0=1$ for $|x''|\le\frac12$, $\chi_0=0$ for $|x''|\ge1$. For a function $\varphi$ on $V^\perp$ and $x_0'\in V$ let
$$U_j^{\varphi,s}(x_0')=\int\varkappa_s(x_0'-x')\,\chi_0(x'')\,\varphi(\mathsf a_j(x))\,\hat e^s(x)\,d\nu_j(x).$$
We use $B'_R=\{x'\in V:|x'|<R\}$ and the constants $C_R$. As $|x''|\ge\frac12$ is impossible for $x\in\operatorname{supp}\nu_j$, $|x'|\le R$, $|x''|\le2$ and $j\ge j(R)$ [by (4.2) and the lower bound for the mass of $B(x,\frac14)$], $\chi_0$ only removes the part of the measure with $|x''|\geq 1$.

**Lemma 4.2.** *(a) For $\varphi\in C_c^\infty(V^\perp)$ and $R\ge1$: $|U_j^{\varphi,\delta_j}|\le C_\varphi$ and $\int_{B'_R}|\nabla U_j^{\varphi,\delta_j}|^2dx'\le C_{\varphi,R}$ for $j\ge j(\varphi,R)$. (b) $U_j^{1,\delta_j}\to\kappa_0$ in $L^1(B'_R)$. (c) Let $\varphi_*\in C_c^\infty(V^\perp)$, $0\le\varphi_*\le1$, $\varphi_*(\mathsf a)=1$ for $\frac34\le|\mathsf a|\le\frac52$, $\varphi_*(\mathsf a)=0$ for $|\mathsf a|\le\frac12$ and $|\mathsf a|\ge3$, and $\varphi_k=\varphi_*(2^{-k}\,\cdot)$, $s_k=2^k\delta_j$. Then for $k\ge0$, $s_k\le\frac1{16}$: $|U_j^{\varphi_k,s_k}|\le C$ and $\int_{B'_2}|\nabla U_j^{\varphi_k,s_k}|^2dx'\le C\,2^{-2k}$.*

Proof. We have $\partial_vU_j^{\varphi,s}(x_0')=-\int\partial_v\Phi\,\hat e^sd\nu_j$ with $\Phi(x)=\varkappa_s(x_0'-x')\chi_0(x'')\varphi(\mathsf a_j(x))$, because $\mathsf a_j$ depends only on $x''$. In (a) take $s=\delta_j$, in (c) $s=s_k$, $\varphi=\varphi_k$. In both cases $|D^i\Phi|\le C_\varphi s^{1-n-i}$, $i=0,1,2$, and $\operatorname{supp}\Phi$ lies in the set $|x'-x_0'|\le s$, $|x''-b_j''|\le C_\varphi s$; so $\Sigma_{3s}$ lies in a ball of radius $C_\varphi s$ and $\nu_j(\Sigma_{3s})\le C_\varphi s^{n-1}$ by (4.1). In particular $|U_j^{\varphi,s}|\le C_\varphi$. Lemma 4.1 for $c_\varphi s^{n-1}\Phi$, $M=\frac1s$, and (4.3) give with $Z(x_0')=\{x:|x'-x_0'|<3s,\ |x''-b_j''|\le C_\varphi s\}$
$$|\nabla U_j^{\varphi,s}(x_0')|\le\frac{C_\varphi}s\,s^{1-n}\int_{Z(x_0')}\big((\tau^s)^{1/2}+\tau^s\big)d\nu_j+\frac{C_\varphi}{p_j\,s}\le\frac{C_\varphi}s\Big(s^{1-n}\int_{Z(x_0')}\tau^sd\nu_j\Big)^{1/2}+\frac{C_\varphi}{p_j\,s},$$
by Cauchy–Schwarz and $\tau^s\le C$. Square and integrate over $x_0'\in B'_R$; by Fubini and (4.3) $\int_{B'_R}|\nabla U_j^{\varphi,s}|^2\le\frac{C_\varphi}{s^2}\int_{B(0,R+2)}\tau^sd\nu_j+\frac{C_{\varphi,R}}{p_j^2s^2}\le C_{\varphi,R}\Big(\frac{\delta_j^2}{s^2}+\frac1{p_j^2s^2}\Big)$. As $p_j\delta_j\ge\frac c{\delta_j}$ by (4.1), this is at most $C_{\varphi,R}$ for $s=\delta_j$ and at most $C2^{-2k}$ for $s=s_k$; in (c) all constants are independent of $k$, since $\varphi_k(\mathsf a_j(x))=\varphi_*\big(\frac{x''-b_j''}{s_k}\big)$.

*(b)* Now $\varphi=1$, $s=\delta_j$, $\Phi=\varkappa_s(x_0'-x')\chi_0(x'')$, and $|\partial_{x''}\Phi|\le Cs^{1-n}$. Lemma 4.1 gives $|\nabla U|\le Cs^{1-n}\int_{|x'-x_0'|<3s,|x''|\le2}\big[(\tau^s)^{1/2}+\frac{\tau^s}s+\frac1{p_js}\big]d\nu_j$; integrating over $B'_R$ we get $\int_{B'_R}|\nabla U_j^{1,\delta_j}|\le C_R\big(\delta_j+\frac{\delta_j^2}{\delta_j}+\frac1{p_j\delta_j}\big)\le C_R\delta_j$. By Poincaré's inequality $U_j^{1,\delta_j}$ differs from its mean value over $B'_R$ by $O(\delta_j)$ in $L^1$, and for $\eta\in C_c(B'_R)$, $\int\eta\,U_j^{1,\delta_j}dx'\to\kappa_0\int\eta\,dx'$, since $\hat e^s\nu_j\to\kappa_0\mathcal H^{n-1}|_V$ weakly. $\square$

**4.4. Most points see a single sheet at the scale $\delta_j$.** For $K\ge1$, $\epsilon>0$ let $\mathrm{Reg}_j(K,\epsilon)$ be the set of all $z\in\operatorname{supp}\nu_j$ with
$$\delta_j^{1-n}\int_{B(z,K\delta_j)}\min(1,|\mathsf a_j(x)-\mathsf a_j(z)|)\,d\nu_j(x)\le\epsilon,\qquad\Big|\int_{B(z,K\delta_j)}\varkappa_{\delta_j}(x_0'-x')\,\hat e_j(x)\,d\nu_j(x)-\kappa_0\Big|\le\epsilon\ \text{ if }|x_0'-z'|\le\delta_j .$$

**Lemma 4.3.** *For fixed $R$, $K\ge4$, $\epsilon$: $\nu_j(B(0,R)\setminus\mathrm{Reg}_j(K,\epsilon))\to0$.*

Proof. Otherwise, for a subsequence, there are sets $\mathcal Z_j\subset\operatorname{supp}\nu_j\cap B(0,R)\setminus\mathrm{Reg}_j(K,\epsilon)$ with $\nu_j(\mathcal Z_j)\ge c>0$. By Fubini's theorem, doubling, (4.3) and (4.1), $\int_{B(0,R)}\delta_j^{1-n}\int_{B(z,K'\delta_j)}(\tau^1+v_j)d\nu_j\,d\nu_j(z)\le C_{K'}\int_{B(0,R+1)}(\tau^1+v_j)d\nu_j\to0$ for every $K'$, hence also for some $K'_j\to\infty$; and $\int_{B(0,R)}v_jd\nu_j\to0$. So there are $z_j\in\mathcal Z_j$ with

(4.6) $\displaystyle\delta_j^{1-n}\int_{B(z_j,K'_j\delta_j)}(\tau^1+v_j)\,d\nu_j\to0,\qquad v_j(z_j)\to0 .$

By 2.3 (the scale $\delta_j$ lies in $[a_j,b_j]$, since $a_j\le\delta_j^2$) the measures $\nu_j^\sharp(E)=\delta_j^{1-n}\nu_j(z_j+\delta_jE)$ converge, for a subsequence, to a multiple $\nu^\sharp$ of an element of $\mathcal S$, and $\hat e_j(z_j+\delta_j\,\cdot)\nu_j^\sharp\to\mu^\sharp=\operatorname{tr}\hat\sigma^\sharp\,\nu^\sharp$ (up to the normalization of $\hat\sigma^\sharp$). As $a_j/\delta_j\to0$ and $b_j/\delta_j\to\infty$, $c\le g_{\nu^\sharp}\le C$ on $(0,\infty)$; by (4.6), (3.2), as in the proof of Lemma 3.2, $\Theta_{\nu^\sharp}(w,\cdot)$ is constant for every $w\in\operatorname{supp}\nu^\sharp$. By Lemma 3.1 $\mu^\sharp=\kappa^\sharp\mathcal H^{n-1}|_{V^\sharp}$ and $\hat\sigma^\sharp=\frac{\operatorname{tr}\hat\sigma^\sharp}{n-1}P_{V^\sharp}$. By (4.6) the $\perp\perp$-block of $\hat\sigma^\sharp$ vanishes, so $V^\sharp=V$ ($0\in\operatorname{supp}\nu^\sharp$). By (3.2), $v_j(z_j)\to0$, (2.6) and the convergence at the scale $1$ (where $z_j$ stays in $B(0,R)$ and accumulates at points of $V$), with $c_\psi=\int_V\psi(|x'|)dx'$: $\kappa^\sharp c_\psi=\lim\Theta_j(z_j,\delta_j)=\lim\Theta_j(z_j,1)=\kappa_0c_\psi$, so $\kappa^\sharp=\kappa_0$. Since $\mathsf a_j(z_j+\delta_jx)-\mathsf a_j(z_j)=x''$, the first quantity in the definition of $\mathrm{Reg}_j$ at $z_j$ converges to $\int_{B(0,K)}\min(1,|x''|)d\nu^\sharp=0$, and the second integral to $\kappa_0\int_V\varkappa(y'-x')dx'=\kappa_0$, uniformly for $y'=\delta_j^{-1}(x_0'-z_j')$, $|y'|\le1$, as $K\ge4$. So $z_j\in\mathrm{Reg}_j(K,\epsilon)$ for large $j$, a contradiction. $\square$

**4.5. The limit of the heights is a function.** Let $\tilde\mu_j$ be the image of $\chi_0(x'')\hat e_j\nu_j$ under $x\mapsto(x',\mathsf a_j(x))\in V\times V^\perp$. By (4.2) $\int_{|x'|<R}(1+|\mathsf a|^2)d\tilde\mu_j\le C_R$, so for a subsequence $\tilde\mu_j\to\tilde\mu$ weakly, without loss of mass over bounded sets of $x'$. The image of $\tilde\mu$ in $V$ is $\kappa_0\mathcal L^{n-1}$; write $\tilde\mu=\int_V\lambda_{x'}dx'$ with measures $\lambda_{x'}$ on $V^\perp$, $\lambda_{x'}(V^\perp)=\kappa_0$.

**Lemma 4.4.** *$\lambda_{x'}=\kappa_0\,\delta_{\mathfrak a(x')}$ for almost every $x'$, with a measurable $\mathfrak a:V\to V^\perp$, and $\int_{|x'|<2^i}|\mathfrak a|^2dx'\le C2^{i(n+2)}$ for $i\ge0$.*

Proof. Let $\varphi\in C_c^\infty(V^\perp)$, $\varphi=0$ for $|\mathsf a|\ge K_\varphi$. By Lemma 4.2(a) and Rellich's theorem $U_j^{\varphi,\delta_j}$ converges, for a subsequence, in $L^2(B'_R)$ for every $R$; the limit is $U^\varphi(x')=\int\varphi\,d\lambda_{x'}$, because $\int\eta\,U_j^{\varphi,\delta_j}dx'=\int(\tilde\varkappa_{\delta_j}*\eta)(x')\varphi(\mathsf a)d\tilde\mu_j+o(1)\to\int\eta\varphi\,d\tilde\mu$ for $\eta\in C_c(V)$ ($\tilde\varkappa(x')=\varkappa(-x')$). *Claim:*

(4.7) $\kappa_0\,U^{\varphi^2}=(U^\varphi)^2$ almost everywhere.

Fix $R\geq1$, $\epsilon\in(0,\frac{\kappa_0}8)$, $K_1\ge1$ and $K=2K_1+K_\varphi+8$. Let $\mathrm{Irr}_j$ be the set of all $z\in\operatorname{supp}\nu_j\cap B(0,R+2)$ that are not in $\mathrm{Reg}_j(K,\epsilon)$ or have $|\mathsf a_j(z)|>K_1$. By Lemma 4.3 and (4.2) $\limsup_j\nu_j(\mathrm{Irr}_j)\le C_RK_1^{-2}$. Let $\mathcal X_j$ be the set of all $x_0'\in B'_R$ for which there is $z\in\operatorname{supp}\nu_j\setminus\mathrm{Irr}_j$ with $|z'-x_0'|\le\delta_j$, $|z''|\le1$. If $x_0'\in B'_R\setminus\mathcal X_j$, then either $U_j^{1,\delta_j}(x_0')<\frac{\kappa_0}2$, or $\delta_j^{1-n}\nu_j(\mathrm{Irr}_j\cap\{|x'-x_0'|\le\delta_j\})\ge c\,U_j^{1,\delta_j}(x_0')\ge c$. So by Lemma 4.2(b) and Fubini $\limsup_j\mathcal L^{n-1}(B'_R\setminus\mathcal X_j)\le C\limsup_j\nu_j(\mathrm{Irr}_j)\le C_RK_1^{-2}$. Let $x_0'\in\mathcal X_j$ with $z$ as above. If $|x'-x_0'|\le\delta_j$ and $|\mathsf a_j(x)|\le K_\varphi$, then $|x'-z'|\le2\delta_j$, $|x''-z''|\le(K_1+K_\varphi)\delta_j$, so $x\in B(z,K\delta_j)$. Hence, as $z\in\mathrm{Reg}_j(K,\epsilon)$ and $\hat e^{\delta_j}=\hat e_j+o(1)$,
$$U_j^{\varphi,\delta_j}(x_0')=\int_{B(z,K\delta_j)}\varkappa_{\delta_j}(x_0'-x')\varphi(\mathsf a_j(x))\hat e_j\,d\nu_j+o(1)=\varphi(\mathsf a_j(z))\,\kappa_0+O(C_\varphi\epsilon)+o(1),$$
and the same holds for $\varphi^2$. So $|\kappa_0U_j^{\varphi^2,\delta_j}-(U_j^{\varphi,\delta_j})^2|\le C_\varphi\epsilon+o(1)$ on $\mathcal X_j$. Let $j\to\infty$, then $\epsilon\to0$, $K_1\to\infty$; this proves (4.7).
Apply (4.7) to a countable family of functions $\varphi$ that is dense in $C_c(V^\perp)$: for almost every $x'$ every such $\varphi$ has variance $0$ with respect to the probability measure $\kappa_0^{-1}\lambda_{x'}$, which is therefore a point mass. The last claim follows from (4.2) by lower semicontinuity. $\square$

**4.6. $\mathfrak a$ is affine.** Let $s=\delta_j$ and $\mathsf m_j=\delta_j^{-1}\hat\sigma^s_{\perp V}$, a function with values in the linear maps $V\to V^\perp$. By (4.3)

(4.8) $\displaystyle\int_{B(0,\rho)}|\mathsf m_j|^2d\nu_j\le C_\rho,\qquad\int_{B(0,\rho)\cap\{|\mathsf a_j|>K\}}|\mathsf m_j|\,d\nu_j\le C_\rho K^{-1}.$

After passing to a subsequence, the images of $\chi_0\mathsf m_j\nu_j$ under $x\mapsto(x',\mathsf a_j(x))$ converge weakly to $\mathsf m\,\tilde\mu$ with $\mathsf m\in L^2_{loc}$. Since $\tilde\mu$ lives on the graph of $\mathfrak a$, let $\bar{\mathsf m}(x')=\kappa_0\mathsf m(x',\mathfrak a(x'))\in L^2_{loc}(V)$.

*Tangential equation.* Let $\eta\in C_c^\infty(V)$, $\varphi\in C_c^\infty(V^\perp)$, $v\in V$, $|v|=1$, $\Phi(x)=\eta(x')\chi_0(x'')\varphi(\mathsf a_j(x))$. For $c_{\eta,\varphi}\Phi$ the hypotheses of Lemma 4.1 hold with $s=\delta_j$ and $M=1$. So
$$\int\partial_v\eta\,\varphi(\mathsf a_j)\,\hat e_j\,d\nu_j+(n-1)\int\eta\;D\varphi(\mathsf a_j)\cdot\mathsf m_jv\;d\nu_j=O\Big(\delta_j^2+\frac1{p_j\delta_j}\Big)+o(1)\to0,$$
and in the limit $\kappa_0\int\partial_v\eta\,\varphi(\mathfrak a)dx'+(n-1)\int\eta\,D\varphi(\mathfrak a)\cdot\bar{\mathsf m}v\,dx'=0$. Take $\varphi(\mathsf a)=\chi(\frac{\mathsf a}K)\,\mathsf a\cdot w$, $w\in V^\perp$, with a cut-off $\chi$, and let $K\to\infty$ (dominated convergence, as $\mathfrak a,\bar{\mathsf m}\in L^2_{loc}$):

(4.9) $\mathfrak a\in W^{1,2}_{loc}(V;V^\perp)$, $\quad\partial_v\mathfrak a=\frac{n-1}{\kappa_0}\,\bar{\mathsf m}v.$

*Normal equation.* Let $\eta\in C_c^\infty(V)$, $w\in V^\perp$, $|w|=1$, $X(x)=\eta(x')\chi_1(x'')w$ with a cut-off $\chi_1$, $\chi_1=1$ for $|x''|\le1$, and let $\rho$ be fixed with $\operatorname{supp}X\subset B(0,\rho)$. For large $j$ all points of $\operatorname{supp}\nu_j\cap B(0,2\rho)$ have $|x''|<\frac12$ [by (4.2) and the lower bound for the masses of balls of radius $\frac14$]; so $X(x)=\eta(x')w$ on this set. In [1:(0.8)] for $X$ the second integral and the right side are $O(1)$ by (4.1), and so are the pairs with $|x-y|\ge1$ in the first integral. After division by $p_j\delta_j\to\infty$,
$$\frac1{2p_j\delta_j}\iint_{B(0,2\rho)^2,\,|x-y|<1}\frac{(x''-y'')\cdot w\,(\eta(x')-\eta(y'))}{|x-y|^{n+1}}d\nu_jd\nu_j\to0 .$$
Here $x''-y''=\delta_j(\mathsf a_j(x)-\mathsf a_j(y))$. By Cauchy–Schwarz and (4.2) the part $\delta_j\le|x-y|<1$ is at most $\frac{C}{p_j}\,p_j^{1/2}\big(\iint_{\delta_j\le|x-y|<1}|x-y|^{1-n}\big)^{1/2}\le C\big(\frac{\log(1/\delta_j)}{p_j}\big)^{1/2}\to0$, since $p_j\ge c\,\delta_j^{-2}$. For $|x-y|<\delta_j$ replace $\eta(x')-\eta(y')$ by $\nabla\eta(x')\cdot(x'-y')$; the error is at most $\frac C{p_j}p_j^{1/2}\big(\iint_{|x-y|<\delta_j}|x-y|^{3-n}\big)^{1/2}\to0$. What remains is $\frac12\int w\cdot\mathsf m_j\nabla\eta\,d\nu_j$. By (4.8) nothing is lost at $|\mathsf a|\to\infty$, so $\int_Vw\cdot\bar{\mathsf m}\nabla\eta\,dx'=0$. With (4.9): $\int_V\nabla(w\cdot\mathfrak a)\cdot\nabla\eta\,dx'=0$ for all $\eta\in C_c^\infty(V)$.

So $\mathfrak a$ is harmonic on $V=\mathbb R^{n-1}$, and $\int_{|x'|<R}|\mathfrak a|^2\le CR^{(n-1)+3}$ for $R\ge1$ by Lemma 4.4. By Liouville's theorem $\mathfrak a$ is a polynomial of degree at most $1$.

**4.7. Uniform integrability.** *Claim:* $\displaystyle\lim_{K\to\infty}\limsup_{j\to\infty}\int_{B(0,1)\cap\{|\mathsf a_j|\ge K\}}|\mathsf a_j|^2d\nu_j=0.$

Proof. For large $j$ all $x\in\operatorname{supp}\nu_j\cap B(0,1)$ have $|x''-b_j''|\le\frac1{32}$ (see above, with balls of radius $\frac1{64}$). So it is enough to consider the sets $E_k=\{x\in\operatorname{supp}\nu_j\cap B(0,1):2^k\le|\mathsf a_j(x)|<2^{k+1}\}$ with $s_k=2^k\delta_j\le\frac1{16}$. Let $U_k=U_j^{\varphi_k,s_k}$ be as in Lemma 4.2(c), and let $q>2$ be an exponent, depending on $n$ only, for which Sobolev's inequality $\|U-\langle U\rangle\|_{L^q(B'_2)}\le C\|\nabla U\|_{L^2(B'_2)}$ holds. As $\varphi_k(\mathsf a_j)\ne0$ only for $|\mathsf a_j|\ge2^{k-1}$, (4.2) gives $\int_{B'_2}U_kdx'\le C\int_{B(0,4)\cap\{|\mathsf a_j|\ge2^{k-1}\}}d\nu_j\le C2^{-2k}$. So by Lemma 4.2(c) $\|U_k\|_{L^q(B'_2)}\le C2^{-k}$. Let $x\in E_k$. On $B(x,\frac{s_k}8)$ we have $|\mathsf a_j(y)-\mathsf a_j(x)|\le2^{k-3}$, hence $\varphi_k(\mathsf a_j(y))=1$; this ball has mass $\ge cs_k^{n-1}$; so $U_k(x_0')\ge c$ for $|x_0'-x'|\le\frac{s_k}4$. Hence the $\frac{s_k}4$-neighbourhood $E_k'$ of the projection of $E_k$ to $V$ satisfies $\mathcal L^{n-1}(E_k')\le C\|U_k\|_{L^q}^q\le C2^{-qk}$. The part of $E_k$ over a ball of radius $\frac{s_k}4$ in $V$ lies in a ball of radius $Cs_k$ and has mass $\le Cs_k^{n-1}$; by a covering argument $\nu_j(E_k)\le C\mathcal L^{n-1}(E_k')\le C2^{-qk}$. So $\int_{E_k}|\mathsf a_j|^2d\nu_j\le C2^{(2-q)k}$, and the sum over $k\ge k_0$ is at most $C2^{-(q-2)k_0}$, uniformly in large $j$. $\square$

**4.8. End of the proof of Proposition 3.4.** The function $|\mathsf a-\mathfrak a(x')|^2$ is continuous on $V\times V^\perp$, since $\mathfrak a$ is affine, and vanishes $\tilde\mu$-almost everywhere. By the weak convergence $\tilde\mu_j\to\tilde\mu$, 4.7 and $\hat e_j\ge c$
$$\int_{B(0,1/2)}|\mathsf a_j(x)-\mathfrak a(x')|^2d\nu_j\to0 .$$
The set $\{x''=b_j''+\delta_j\mathfrak a(x')\}$ is an $(n-1)$-plane, and the distance of $x$ from it is at most $\delta_j|\mathsf a_j(x)-\mathfrak a(x')|$. So $\beta_j(0,\frac12)^2\le\frac{4\delta_j^2}{\nu_j(B(0,1/2))}\int_{B(0,1/2)}|\mathsf a_j-\mathfrak a|^2d\nu_j=o(\delta_j^2)$, which contradicts $\beta_j(0,\frac12)>2^{-1/2}\delta_j$ in (4.1). $\square$

# 5. Proof of Theorem A (the main new step)

Let $C_*,A_*$ be as in Proposition 3.5, $p(\cdot)$ as in Lemma 2.3, and let $A\ge\max(A_*,p(C_*),2)$ be large. Suppose that $P(r)\ge A\max(g(r),r^2T(r))$ for some $\nu\in\mathcal N$, $r>0$. We may assume $r=1$, $g(1)=1$; put $p=P(1)\ge A$, so $T(1)\le\frac pA$. We construct $1=r_0\ge r_1\ge\dots$ with

(5.1) $g(r_k)\le2^{-k}$, $\quad P(r_k)\ge\frac34p$, $\quad r_k^2T(r_k)\le\frac12p$.

Let $r_0,\dots,r_k$ be constructed, $G_l=g(r_l)$, $p_l=\frac{P(r_l)}{G_l}\in[\frac{3p}{4G_l},\frac p{G_l}]$. As $p_k\ge\frac34A\,2^k$ is large and $r_k^2T(r_k)\le P(r_k)$, Proposition 3.5 gives $r_{k+1}\in[r_kp_k^{-C_*},r_k]$ with $g(r_{k+1})\le\frac12G_k\le2^{-k-1}$. By Lemma 2.3 (dilated to the scale $r_k$, with $L=C_*$) $g\le C_1G_k$ on $[r_{k+1},r_k]$. Hence
$$P(r_k)-P(r_{k+1})\le C_1C_*\,G_k\log p_k\le C\,G_k\log\frac p{G_k}\le C\,2^{-k}(\log p+k),$$
because $x\log\frac px$ is increasing for $x\le\frac pe$ and $G_k\le2^{-k}$. This holds for all indices $\le k$; so $P(r_{k+1})\ge p-C(1+\log p)\ge\frac34p$ if $A$ is large. Moreover $r_{k+1}^2T(r_{k+1})\le\big(\frac{r_{k+1}}{r_k}\big)^2r_k^2T(r_k)+r_{k+1}^2\int_{r_{k+1}}^{r_k}C_1G_k\frac{du}{u^3}\le r_k^2T(r_k)+C_1G_k$, and by induction $r_{k+1}^2T(r_{k+1})\le\frac pA+2C_1\le\frac12p$. So (5.1) holds for $k+1$.

The sequence $r_k$ decreases to some $r_\infty\ge0$. If $r_\infty>0$, then $g(r_k)\ge h(r_\infty)r_k^{1-n}\ge h(r_\infty)>0$ for all $k$, in contradiction to $g(r_k)\le2^{-k}$. If $r_\infty=0$, then $P(r_k)\to0$, in contradiction to $P(r_k)\ge\frac34p$. So $P(r)<A\max(g(r),r^2T(r))$ for all $\nu\in\mathcal N$ and $r>0$. $\square$

# 6. The upper growth bound without condition (L)

**Proposition 6.1.** *There is an admissible $\epsilon_5>0$ with $r^2T(r)<\epsilon_5^{-1}\max(g(r),P(r))$ for all $\nu\in\mathcal N$, $r>0$.*

In Part 2 this was proved (Lemma 1.1) with the help of (L), that is, of $P\le Cg$. Here $P$ may be much larger than $g$. We follow the scales upwards with two quantities, $\gamma(t)$ and $P(t)/t^2$.

**Lemma 6.2.** *Let $C_9=2\cdot3^dC_0'D$ ($D$ the doubling constant). (a) For $M\ge1$ there is $\epsilon(M)>0$ such that $\max(\gamma(r),\frac{P(r)}{r^2})\le\epsilon(M)T(r)$ implies $\gamma(r')\le C_9\gamma(r)$ for $r\le r'\le Mr$. (b) There are admissible $\epsilon_4$, $C$ such that $\max(\gamma(r),\frac{P(r)}{r^2})\le\epsilon_4T(r)$ implies $\int_r^\infty\gamma(t)\frac rt\frac{dt}t\le C\gamma(r)$. (c) For every $K\ge1$ there are $M_2(K)>1$, $\epsilon_0(K)>0$ such that $\max(\gamma(r),\frac{P(r)}{r^2})\le\epsilon_0(K)T(r)$ and $P(r)\le K\,g(r)$ imply $\gamma(M_2r)\le\frac12\gamma(r)$. (All for $\nu\in\mathcal N$.)*

Proof. *(a)* This is the proof of Lemma 1.2 of Part 2; there $P_j(1)\le C$ was used only to have $P_j(1)/T_j(1)\to0$, which is now part of the hypothesis (for a sequence of counterexamples with $r=1$, $h_j(1)=1$, $T_j(1)\ge j\max(1,P_j(1))$).

*(b)* This is the proof of Lemma 1.3 of Part 2, with $M_3=C_9^4$, $t_i=M_3^ir$, $\epsilon_3=\min(1,\epsilon(M_3))$. In the induction there we have for $i\le i_*$ $\gamma(t)\le C_9^i\gamma(r)$ for $r\le t\le t_i$ and $T(t_i)\ge\frac12T(r)$. To apply (a) at $t_i$ we need in addition $\frac{P(t_i)}{t_i^2}\le\epsilon_3T(t_i)$, and this holds, because
$$\frac{P(t_i)}{t_i^2}=\frac{P(r)}{t_i^2}+\frac1{t_i^2}\int_r^{t_i}u^2\gamma(u)\frac{du}u\le\frac{P(r)}{r^2}+C_9^i\gamma(r)\le\epsilon_4T(r)+C_9^i\gamma(r),$$
and $C_9^i\gamma(r)\le\frac{\epsilon_3}8T(r)$ for $i\le i_*$ (choose the constant in the definition of $i_*$ accordingly), $\epsilon_4\le\frac{\epsilon_3}8$. The rest is unchanged.

*(c)* This is the proof of Lemma 1.4 of Part 2. Suppose it is false for some $K$. Then for every $j\ge2$ there are $\tilde\nu_j\in\mathcal N$ with $h_j(1)=1$, $P_j(1)\le K$, $T_j(1)$ as large as we like (depending on $j$) and $\gamma_j(j^2)>\frac12$. As long as $\gamma_j\le C_9$ on $[1,t]$, $t\le j^2$, we have $\frac{P_j(t)}{t^2}\le K+C_9$ and $T_j(t)\ge T_j(1)-C_9\log j^2$; so the hypothesis of (a) with $M=j^2$ holds at every $t\in[1,j^2]$, and as in Part 2, $\frac1{2C_9}\le\gamma_j\le C_9$ on $[1,j^2]$. For the dilated measures $\nu_j=\tilde\nu_j^{\,j}$: $c\le\gamma_j\le C$ on $[\frac1j,j]$, $h_j(1)=1$, $T_j(1)\to\infty$, and by [1:(0.4)] for $\frac1j\le u\le1$

(6.1) $\displaystyle P_{\nu_j}(u)=\frac{P_{\tilde\nu_j}(ju)}{g_{\tilde\nu_j}(j)}\le\frac{K+C_9(ju)^2}{c\,j^2}\le C\Big(\frac K{j^2}+u^2\Big).$

So $P_{\nu_j}(1)$ is bounded and $\limsup_jP_{\nu_j}(u)\le Cu^2$. In the proof of Lemma 1.4 of Part 2, condition (L) was used only for the boundedness of $P_{\nu_j}(1)$ (Step 2) and for the uniform smallness of the part $|x-y|<\delta$ of the first integral in (1.3) there; this part is at most $C_XP_{\nu_j}(2\delta)$, and (6.1) replaces (L). Lemma 1.3 of Part 2, used in Step 3, is replaced by (b). All other steps are unchanged and lead to a contradiction. $\square$

*Proof of Proposition 6.1.* Let $\vartheta=\frac1{8C_9}$, $K=\frac{8C_9}\vartheta=64C_9^2$, $M=\max(M_2(K),2)$ (we may take $M=M_2(K)\ge2$, since $M_2(K)$ in (c) can be chosen arbitrarily large) and $\epsilon_6=\min(\epsilon(M),\epsilon_0(K))$. Suppose that $\max(\gamma(r),\frac{P(r)}{r^2})\le\epsilon\,T(r)$ with a small $\epsilon$. Let $t_i=M^ir$, $x_i=\gamma(t_i)$, $y_i=\frac{P(t_i)}{t_i^2}$, $\Psi_i=x_i+\vartheta y_i$. We show by induction

(6.2) $\Psi_i\le(\frac34)^i\Psi_0$, $\quad T(t_i)\ge\frac12T(r)$, $\quad\max(x_i,y_i)\le\epsilon_6T(t_i)$.
For $i=0$ this is clear if $\epsilon\le\epsilon_6$. Let it hold up to $i$. By Lemma 6.2(a) $\gamma\le C_9x_i$ on $[t_i,t_{i+1}]$, so
$$y_{i+1}=\frac{P(t_i)}{M^2t_i^2}+\frac1{M^2t_i^2}\int_{t_i}^{Mt_i}u^2\gamma\frac{du}u\le\tfrac14y_i+\tfrac12C_9x_i,\qquad x_{i+1}\le C_9x_i .$$
*Case 1:* $y_i\le Kx_i$, that is $P(t_i)\le Kg(t_i)$. Then $x_{i+1}\le\frac12x_i$ by Lemma 6.2(c), and $\Psi_{i+1}\le(\frac12+\frac{\vartheta C_9}2)x_i+\frac\vartheta4y_i\le\frac34\Psi_i$. *Case 2:* $y_i>Kx_i$. Then $x_{i+1}\le\frac{C_9}Ky_i=\frac\vartheta8y_i$ and $y_{i+1}\le(\frac14+\frac{C_9}{2K})y_i\le\frac5{16}y_i$, so $\Psi_{i+1}\le\frac\vartheta8y_i+\frac{5\vartheta}{16}y_i\le\frac34\Psi_i$. Therefore $\Psi_{i+1}\le(\frac34)^{i+1}\Psi_0$, and
$$T(r)-T(t_{i+1})\le\sum_{l\le i}C_9x_l\log M\le4C_9\log M\;\Psi_0\le8C_9\log M\;\epsilon\,T(r)\le\tfrac12T(r),\qquad\max(x_{i+1},y_{i+1})\le\vartheta^{-1}\Psi_0\le2\vartheta^{-1}\epsilon\,T(r)\le\epsilon_6T(t_{i+1}),$$
if $\epsilon$ is small, depending on $M,\vartheta,\epsilon_6$, that is, on admissible constants. So (6.2) holds for all $i$. But $T(t_i)\to0$ for $i\to\infty$ and $T(r)>0$, a contradiction. $\square$

# 7. The theorems

**Theorem 7 (proved).** *Let $\nu\ne0$ be reflectionless with (G2), $r_0=\infty$, and $\nu(B(x,r))\le\Lambda r^n\max(r,\frac1r)^{1/2}$ for all balls. Then there are $k\in(0,1)$, $C$, depending only on $n,d,C_0$, with $C^{-1}(\frac{r'}r)^{n-1+k}\le\frac{h(r')}{h(r)}\le C(\frac{r'}r)^{n+1-k}$ for $0<r<r'$.*

Proof. $\nu\in\mathcal N$. Theorem A and Proposition 6.1 give, with $\epsilon_1=\min(A_0^{-1},\epsilon_5)$, for all $r>0$
$$P(r)\le\epsilon_1^{-1}\max(g(r),r^2T(r)),\qquad r^2T(r)\le\epsilon_1^{-1}\max(g(r),P(r)).$$
These are (B1) and (B2) in the proof of Proposition 1.5 of Part 1 (replace $\epsilon_1$ by $\frac{\epsilon_1}2$ to have strict inequalities). Part (C) of that proof uses nothing else and gives $\max(P(r),r^2T(r))\le C_4\,g(r)$ for all $r$, with an admissible $C_4$; and 1.6 of Part 1 deduces the growth bounds, with $k=\frac1{C_4}$. $\square$

The main new step in the form of the statement file follows from Theorem A, because for dyadic sums $\sum_{t\le r}h(t)t^{1-n}\le C(P(r)+g(r))$ and $T(r)\le C\sum_{t>r}h(t)t^{-n-1}$.

**Theorem 6\* (proved).** *Let $\nu\ne0$ be reflectionless, $\nu(B(x,r))\le\Lambda r^n$ for all balls, with (G2), $r_0=\infty$. Then $h(r)r^{-n}\ge c_*\sup_{t>0}h(t)t^{-n}$ for all $r>0$, where $c_*>0$ depends only on $n,d,C_0$.*

Proof. The hypothesis of Theorem 7 holds, since $\max(r,\frac1r)\ge1$. By Theorem 7 $\nu$ satisfies (L) of Part 2 with $r_0=\infty$, $k_1=k$, $c_1=C^{-1}$, which depend only on $n,d,C_0$. Apply Theorem 6 of Part 2. $\square$

**Theorem 5\* (proved).** *Let $\mu$ be a finite measure without atoms, with (G2) for some $r_0>0$, let $R_\mu$ be bounded and $\limsup_{r\to0}h(r)r^{-n}>0$. Then $\liminf_{r\to0}h(r)r^{-n}>0$ and $\mu$ is $n$-rectifiable. In particular, if $0<\mathcal H^n(E)<\infty$, $\mu=\mathcal H^n|_E$ has (G2) and $R_\mu$ is bounded, then $E$ is $n$-rectifiable up to a set of $\mathcal H^n$-measure $0$, and $\liminf_{r\to0}h(r)r^{-n}>0$.*

Proof. The proof of Theorem 5 in Part 2 (Sections 3–5 there) used (L) in the following places only; we replace them. As there $D_x(r)=\mu(B(x,r))r^{-n}$.

*(1) Lemma 3.1 of Part 2: $\mu(B(x,r))\le\Lambda r^n$ for all balls.* Let $x\in\operatorname{supp}\mu$, $r\le\frac{r_0}2$, $m=\mu(B(x,r))$ and $u=\inf\{u'>0:\mu(B(x,u'))\ge\frac m2\}\le r$. As $\mu(\{x\})=0$, $u>0$; and $\mu(B(x,u))\ge\frac m2>\mu(B(x,\frac u2))$. So there is $y\in\operatorname{supp}\mu$ with $\frac u2<|x-y|\le u$. Let $B_1=B(x,\frac u{16})$, $B_2=B(y,\frac u{16})$. By (G2) and doubling $\mu(B_1),\mu(B_2)\ge c\,\mu(B(x,u))\ge c\,m$. For small $\varepsilon$, $|R_\varepsilon(\mathbf 1_{B_1}\mu)|\ge c\,\mu(B_1)u^{-n}$ on $B_2$, so $c\,\mu(B_1)^2u^{-2n}\mu(B_2)\le N_0^2\mu(B_1)$ and $m\le CN_0u^n\le CN_0r^n$. Larger radii and other centres are treated as in Part 2.

*(2) Lemma 3.2 of Part 2.* The blow-up limit $\nu$ is reflectionless, has (G2') for all radii and bounded density. By Theorem 7 it satisfies (L) for all radii with admissible constants, so $\nu\in\mathcal R$, and Theorem 6 and Corollary 2.8 of Part 2 apply to it. The rest of the proof does not use (L). Lemma 3.3 of Part 2 does not use (L) either.

*(3) Section 4 of Part 2.* We replace $r_0$ by a number $R_1\le r_0$ with the property that $D_x(u)\ge\kappa$ for all $x\in\operatorname{supp}\mu$ and $t\le u\le R_1$, and put $\beta(z,u)=1$ for $u>\frac{R_1}4$. So in Proposition 4.1 there the hypothesis "$D_z(t)\ge\kappa$, $t\le\frac{r_0}4$" becomes "$t\le\frac{R_1}4$ and $D_x(u)\ge\kappa$ for $x\in\operatorname{supp}\mu$, $t\le u\le R_1$". In the proof $R_{1,j}/t_j\ge2\delta_j^{-2}\to\infty$. Condition (L') was used in two places. In 4.2, for the limit measure $\nu$: it is reflectionless with (G2') and $\nu(B(x,r))\le\frac\Lambda\kappa r^n$, so by Theorem 7 $\nu\in\mathcal R$. In 4.3(i): for $1\le s\le R_{1,j}/t_j$ we have $\nu_j(B(0,s))\ge\frac\kappa\Lambda s^n$, and the $c_3s$-neighbourhood of an $(n-1)$-plane in $B(0,s)$ is covered by $Cc_3^{-(n-1)}$ balls of radius $c_3s$, each of mass at most $\frac\Lambda\kappa(c_3s)^n$; so its mass is at most $Cc_3\big(\frac\Lambda\kappa\big)^2\nu_j(B(0,s))\le\frac14\nu_j(B(0,s))$ for small $c_3$. All other steps are unchanged (for radii $>R_{1,j}/t_j$ only the upper bound of the masses is used).

*(4) Section 5 of Part 2.* In the proof of Proposition 5.1 take $R_1=AR$. It was shown there, by Lemma 3.2 and the definition of $r_*$, that $D_z(u)\ge\kappa$ for $z\in\operatorname{supp}\mu$, $r_*<u\le AR$; so the modified Proposition 4.1 applies at all scales $2^{-k}R>r_*$. (5.2) there holds with the new definition of $\beta$: for $2^mR\le\frac{AR}4$, $\beta(z,2^mR)\le C\epsilon$, and for larger $m$, $2^{-m/2}\le2A^{-1/2}$. The rest of Section 5 is unchanged.

For $\mu=\mathcal H^n|_E$: $\mu$ has no atoms, and $\limsup_{r\to0}r^{-n}\mu(B(x,r))\ge c(n)$ for $\mathcal H^n$-almost all $x\in E$, so $\limsup_{r\to0}h(r)r^{-n}>0$. $\square$

# 8. Remarks

1. *Main ideas.* (a) Lemma 1.1: a Gaussian monotonicity formula. For a measure that is close to $(n-1)$-dimensional, $g$ can only decrease towards small scales if there is normal energy $\iint|x''-y''|^2|x-y|^{-n-1}$; by the virial identity in the normal directions this energy is at most $Cp\,\delta^2$, $p=P/g$, $\delta$ the flatness. As $P(0+)=0$, this gives the lower bound (3.5): no ball is flatter than $c\,p^{-1/2}$. (b) If $g$ does not drop on a range of scales of ratio $p^C$, then on a sub-range the density ratios are almost constant; so there is no splitting into several sheets, and flatness improves by the factor $2^{-1/2}$ from scale to scale until it is below $c\,p^{-1/2}$, a contradiction. (c) So $g$ is halved within a factor $p^{-C}$ of the radius; summing up, only $Cg\log p\ll P$ of the energy $P$ is used on the way to the scale $0$, a contradiction. (d) Compactness in Proposition 3.4: the images of the measure under $x\mapsto(x',(x''-b)/\delta)$ solve in the limit a transport equation with square integrable velocity, so that horizontal averages are bounded in $W^{1,2}$ (Lemma 4.2); together with the single-sheet property at the scale $\delta$ (Lemma 4.3) the limit is the graph of a harmonic function.

   *Lemma 1.1 is sharp* (not used in the proofs). Let $m$ be the Gaussian probability measure with variance $a^2$ in the directions of $V$ and $b^2$ in those of $V^\perp$, $q=\dim V^\perp$, and take the constant $C(n)=\int_0^\infty s^{-n-2}e^{-1/2s^2}ds$ of the proof. The left side is $(u^2+2a^2)^{\frac{1-n}2}(1+\frac{2b^2}{u^2})^{-\frac q2}$, the right side $\int_0^\infty s^{-3}(s^2+2a^2)^{\frac{1-n}2}\,2qb^2\,(1+\frac{2b^2}{s^2})^{-\frac q2-1}ds$. With $w=\frac{2b^2}{s^2}$ and $\frac q2\int_0^\infty(1+w)^{-\frac q2-1}dw=1$, both sides are $(1+o(1))(\sqrt2\,a)^{1-n}$ for $\frac bu\to0$, $\frac ua\to0$.

2. *Order of the constants.* $C_1$ (Lemma 2.3); $c_F$ (3.5); $\epsilon_F$ (Proposition 3.4, independent of $L$); $\epsilon_2,\Lambda_2$ (Lemma 3.2 for $\epsilon=\epsilon_F$, independent of $L$); $N$ with $C_2/N\le\min(\epsilon_2,\epsilon_F)$; $L=4+3N=C_*$; then $p\ge A_*$ large, depending on $L$; $A_0$. Section 6: $C_9$; $\vartheta$, $K$; $M=M_2(K)$, $\epsilon_0(K)$, $\epsilon(M)$, $\epsilon_6$; $\epsilon_5$. Section 7: $C_4$, $k=1/C_4$.

3. *Points on which the validity depends most.* (i) Lemma 2.3: the upper bound for $g$ on the long window, with an error that is summable because $p^{-1/n}\log p\to0$. (ii) (2.4), (2.5): on the window all errors are of the order of $g$, that is $1/p$ relative to the main terms; the constant force $c_t(z)$ is $O(1/t)$ because $t\le p^{-2}$. (iii) (3.5), used three times: in 3.5, for $p_j\delta_j\to\infty$, and for $\log(1/\delta_j)/p_j\to0$. (iv) (4.5): $\operatorname{tr}\mathfrak D=\tau^s$, so that the deviation from $\frac{\hat e}{n-1}P_V$ is controlled by $\delta_j^2$ and not only by $o(1)$. (v) Lemma 4.3 needs $a_j\ll\delta_j$ (from $a_j\le\delta_j^2$) and the smallness of $v_j$ in the mean. (vi) Lemma 6.2(c) and the choice of $\vartheta,K$ in 6.1.

4. *Used without proof.* As in Parts 1 and 2; in addition the weak type estimate for the maximal function of a doubling measure, Rellich's, Sobolev's and Poincaré's inequalities, disintegration of measures, Liouville's theorem for harmonic functions. The tensor inequality [1:(0.10)] is proved in Part 1. The excluded theorem on AD-regular measures was not used.

5. *Not checked:* novelty and literature. No numerical experiments. Constants come from compactness and are not explicit.
