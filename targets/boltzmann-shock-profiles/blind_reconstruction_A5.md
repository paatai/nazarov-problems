Curated by Paata Ivanisvili

# Blind reconstruction A5 (level 1): smoothness and exponential convergence of the hard-sphere shock profile (N183, Theorem 8)

Input: `blind_statements_A5.md` (md5 ec0b35a964eb238c9fb98bf179e918e1), opened 06:27 PT, 22 December 2026, and the common rules. The file is self-contained; no hint file was opened. First complete version of the proofs: 06:39 PT; final version: 06:54 PT.

## 0. Verdicts

| Statement | Verdict | Remark | Where |
|---|---|---|---|
| Theorem 8 | **VALID** | $\delta$ does not depend on $i,\beta$, as stated; it can even be chosen independent of $b<b_0$ (9.1) | Sections 6, 9 |
| Proposition 3.1 | **VALID** | by compactness of difference quotients; no gain of regularity of $Q^+$ is needed | Sections 2, 3 |
| Proposition 4.1 (Liouville) | **VALID** | first exponential moments, then the energy identity in $L^2(M^{-1}dv)$ | Section 7 |
| Proposition 4.2 | **VALID** | the rate can be chosen independent of $m$ | Section 8 |
| Proposition 5.2 | **VALID** | | Sections 4, 6 |
| Lemma 6.1 | **VALID** | already with the weights $(1+\lvert v\rvert)^2$ for $k=0$ | Section 5 |

No correction is needed; 9.1 is a small strengthening of Theorem 8 that may be useful for the paper. From the list "may be assumed" I use: the exponential moment with $b_0$, the lower bound of $\nu(f)$, the continuity of $x\mapsto f(x,\cdot)\in L^1$ and the limits $M_\pm$ in $L^1$, the symmetry, the fluxes, and the spectral gap of $L$ in $L^2(M^{-1}dv)$ (only in 7.3). It follows from the assumptions that $b_0<1/(2T_\pm)$; $b_0$ may be much smaller than $1/(4T_\pm)$, and then $f-M_\pm$ need not be in $L^2(M_\pm^{-1}dv)$. This is why Section 8 argues by compactness and the Liouville theorem and not by an energy estimate for $f-M_\pm$.

**Order of the proof.** Estimates for the mild formula (1), compactness lemma (2), smoothness in $x$ with values in weighted $L^1$ (3), $L^2$ bounds of all $x$-derivatives (4), gain of one $v$-derivative (5), smoothness in $v$ (6), Liouville theorem (7), exponential decay in $L^1$ (8), interpolation (9).

## 1. Conventions and basic estimates

$d\sigma$ is the normalized measure on $S^2$. For $v_1,v_2\in\mathbb R^3$ let $w=v_1-v_2$, $r=\frac{|w|}2$, $m=\frac{v_1+v_2}2$, $v'=m+r\sigma$, $v'_*=m-r\sigma$. For hard spheres, under the measure $|w|d\sigma$ (of mass $2r$):

* $\xi'$ has the density $1$ on $[m_1-r,m_1+r]$;
* $|v'|^2$ has the density $\frac1{2|m|}$ on $[(|m|-r)^2,(|m|+r)^2]$, and $(|m|+r)^2\le|v_1|^2+|v_2|^2$.

Moreover $\int\varphi\,Q^+(g_1,g_2)dv=\iint g_1(v_1)g_2(v_2)|w|\int\varphi(v')d\sigma\,dv_1dv_2$ and $Q^+(g_1,g_2)=Q^+(g_2,g_1)$ (replace $\sigma$ by $-\sigma$).

For functions $g$ of $v$ and $b\ge0$ let
$$|g|_b=\int e^{b|v|^2}|g|dv,\qquad[g]_b=\operatorname{ess\,sup}_\xi\int e^{b|v|^2}|g(\xi,v_\perp)|dv_\perp,\qquad\|g\|_{L^2_b}=\|e^{b|v|^2}g\|_{L^2}.$$
$L^1_b$, $L^2_b$ are the corresponding spaces. For functions of $(x,v)$, $\|g\|_b=\sup_x|g(x,\cdot)|_b$. We may take $b>0$ everywhere. Constants may depend on $f$ and on the exponents.

Let $N=\nu(f)$; $c(1+|v|)\le N(x,v)\le C(1+|v|)$. For $\xi\ne0$ put
$$S[H](x,v)=\int_0^\infty H(x-\xi\tau,v)\exp\Big(-\int_0^\tau N(x-\xi\tau',v)d\tau'\Big)d\tau .$$
We use the same symbol for other functions $N$ with the same lower bound; the estimates below depend only on $c$.

**(1.1)** *Let $\xi\partial_xg+Ng=H$ in the sense of distributions on $\mathbb R\times\{\xi\ne0\}$, $H\in L^1_{loc}$, and $\int e^{-\varepsilon|x|}\int|g|dvdx<\infty$ for some $\varepsilon<c$. Then $g=S[H]$ a.e.* For a.e. $v$, $g(\cdot,v)$ is locally absolutely continuous and $\int e^{-\varepsilon|x|}|g(x,v)|dx<\infty$. Along a characteristic, $g(x,v)=g(x-\xi\tau,v)e^{-\int_0^\tau N}+\int_0^\tau\dots$; since $(1+|v|)/|\xi|\ge1$, the first term is $\le|g(x-\xi\tau,v)|e^{-c|\xi\tau|}$ and tends to $0$ along a sequence $\tau\to\infty$. (The integral converges absolutely in the applications.)
In particular $f=S[Q^+(f,f)]$.

**Lemma 1.** *Let $0<b<b'$, $\ell(z)=(1+\log_+\frac1{|z|})e^{-c|z|}$. For all $v_1,v_2$ and $z\ne0$*
$$|w|\int_{S^2}\frac{e^{b|v'|^2}}{|\xi'|}\exp\Big(-c|z|\frac{1+|v'|}{|\xi'|}\Big)d\sigma\le\frac C{1+|v_1|}e^{b|v_1|^2+b'|v_2|^2}\ell(z).$$
*Proof.* $(1+|v'|)/|\xi'|\ge1+1/|\xi'|$, and $\int_{|y|\le Y}|y|^{-1}e^{-c|z|/|y|}dy\le C(1+\log_+\frac1{|z|}+\log_+Y)$. *If $|v_2|>\frac1{100}|v_1|$ or $|v_1|\le100$,* the left side is $\le e^{b(|v_1|^2+|v_2|^2)}e^{-c|z|}C(1+\log_+\frac1{|z|}+\log(1+|v_1|+|v_2|))$, and $(1+|v_1|)(1+\log(1+|v_1|+|v_2|))\le Ce^{(b'-b)|v_2|^2}$. *Let $|v_2|\le\frac1{100}|v_1|$, $|v_1|>100$.* The part $|\xi'|\ge1$ is at most $e^{-c|z|}|w|\int e^{b|v'|^2}d\sigma\le e^{-c|z|}\frac1{2b|m|}e^{b(|v_1|^2+|v_2|^2)}$, and $|m|\ge\frac14|v_1|$. For the part $|\xi'|<1$ it is enough that the mean $\langle e^{b|v'|^2}\rangle$ over the rotations about $e_1$ for fixed $\xi'$, $|\xi'|<1$, is $\le\frac C{|v_1|}e^{b(|v_1|^2+|v_2|^2)}$. If $|v_{1\perp}|<\frac12|v_1|$, then $|v'-v_1|\ge|\xi_1|-1\ge0.8|v_1|$, so $|v'_*|=|v_1+v_2-v'|\ge0.7|v_1|$ and $|v'|^2\le|v_1|^2+|v_2|^2-0.4|v_1|^2$. If $|v_{1\perp}|\ge\frac12|v_1|$, then $r,|m_\perp|\ge c|v_1|$ and $|\sigma_1|=|\xi'-m_1|/r\le0.95$; as $m\cdot\sigma\le|m|-|m_\perp||\sigma_\perp|(1-\cos\vartheta)$, $\vartheta$ the angle between $m_\perp$ and $\sigma_\perp$, the mean is $\le e^{b(|m|+r)^2}\langle e^{-2br|m_\perp||\sigma_\perp|(1-\cos\vartheta)}\rangle\le Ce^{b(|v_1|^2+|v_2|^2)}(r|m_\perp||\sigma_\perp|)^{-1/2}$. ∎

**Lemma 2.** *Let $0<b<b'$.*
(i) $[Q^+(g_1,g_2)]_b\le|g_1|_b|g_2|_b$, and $[S[H](x)]_b\le C\sup_y[H(y)]_b$.
(ii) $|S[Q^+(g_1,g_2)](x)|_b\le C\int\ell(x-y)\,\big|\tfrac{g_1(y)}{1+|v|}\big|_b\,|g_2(y)|_{b'}dy$.
(iii) $|S[\nu(g)a](x)|_b\le C\int\ell(x-y)|g(y)|_b\big([(1+|v|)a(y)]_b+|(1+|v|)a(y)|_b\big)dy$, *and for $0<\varepsilon<1$*
$$|S[\nu(g)a](x)|_b\le C\|g\|_b\big(\varepsilon\sup_y[(1+|v|)a(y)]_b+\varepsilon^{-1}\sup_y|(1+|v|)a(y)|_b\big).$$
*Proof.* (i) $\int e^{b|v|^2}Q^+(g_1,g_2)(\xi,v_\perp)dv_\perp\le\iint|g_1||g_2|\mathbf 1\{|\xi-m_1|\le r\}e^{b(|v_1|^2+|v_2|^2)}$. For fixed $\xi$ the shift $x-\xi\tau$ does not depend on $v_\perp$, which gives the second claim. (ii), (iii): substituting $y=x-\xi\tau$,
$$|S[H](x)|_b\le\int dy\int dv\,e^{b|v|^2}|\xi|^{-1}\exp\Big(-c|x-y|\frac{1+|v|}{|\xi|}\Big)|H(y,v)|.\tag{1.2}$$
For $H=Q^+(g_1,g_2)$ use Lemma 1. For (iii), $|\nu(g)|\le C(1+|v|)|g|_b$; for $|\xi|<1$ integrate first over $v_\perp$, for $|\xi|\ge1$ use $|\xi|^{-1}\le1$; for the second bound split at $|\xi|=\varepsilon$ and use $\int dy\int_{|\xi|<\varepsilon}|\xi|^{-1}e^{-c|x-y|/|\xi|}d\xi\le C\varepsilon$. ∎

**(1.3)** By (i), $[f(x)]_{b_0}\le C$, so $[(1+|v|)^pf(x)]_b\le C$ for $b<b_0$. By Hölder's inequality $|g|_b\le|g|_0^{1-b/b_0}|g|_{b_0}^{b/b_0}$; so for $b<b_0$ the map $x\mapsto f(x)\in L^1_b$ is continuous with the limits $M_\pm$ at $\pm\infty$; hence it is uniformly continuous and *its range is relatively compact in $L^1_b$.* Also $\int e^{b_0|v|^2}M_\pm\le C$, hence $b_0<\frac1{2T_\pm}$.

## 2. A compactness lemma

**Lemma 3.** *Let $0<b<b'<b_0$, $X_k\to\infty$ (or $X_k=\infty$), $w_k:(-X_k,\infty)\to L^1_b$ continuous, $|w_k(x)|_b\le1$, and*
$$\xi\partial_xw_k+N_kw_k=Q^+(w_k,a_k)-\nu(w_k)a'_k+R_k\quad\text{on }(-X_k,\infty),$$
*where $c(1+|v|)\le N_k\le C(1+|v|)$, $N_k\to N_\infty$ locally uniformly, $\{a_k\},\{a'_k\}$ are bounded in $C((-X_k,\infty);L^1_{b'})$ and relatively compact in $C(I;L^1_{b'})$ for compact $I$, $\sup_{k,x}[a_k'(x)]_{b'}<\infty$, and $R_k$ contributes to the mild formula an amount that tends to $0$ in $L^1_b$ uniformly on compact $x$-sets. If $\iint w_k\varphi\,dvdx\to0$ for all $\varphi\in C_c(\mathbb R\times\mathbb R^3)$, then $|w_k(0)|_b\to0$.*

*Proof.* Pass to a subsequence with $a_k\to a$, $a'_k\to a'$ in $C(I;L^1_{b'})$. By (1.1) (with an initial point near $-X_k$ for $\xi>0$) $w_k(x)=S_k[H_k](x)+\varrho_k(x)$, $H_k=Q^+(w_k,a_k)-\nu(w_k)a'_k$, where $S_k$ is the operator with $N_k$ and with $H_k=0$ for $x\le-X_k$, and $|\varrho_k(x)|_b\to0$ locally uniformly; the initial value contributes at most $e^{-c(x+X_k)}$.
It is enough to find $|w_k(0)|_b\to0$ for this subsequence.
*(a) $w_k(y)\to0$ weakly for each $y$, i.e. $\int\psi w_k(y,v)dv\to0$ for $\psi\in C_c(\mathbb R^3)$.* $\int\psi S_k[H_k](y,\cdot)dv=\iint\Phi_k(z,v)H_k(z,v)dvdz$, $\Phi_k(z,v)=\psi(v)|\xi|^{-1}\mathbf 1\{(y-z)\xi>0\}\exp(-|\xi|^{-1}|\int_z^yN_k(\cdot,v)|)$. By Lemma 2(i) $\sup[H_k(z)]_b\le C$, so the part $|\xi|<\varepsilon$ contributes $\le C\varepsilon$. For $|\xi|\ge\varepsilon$, $\Phi_k$ is bounded, decays exponentially in $z$ and converges locally uniformly to a function that is continuous except for a jump at $z=y$ (and at $|\xi|=\varepsilon$; use a continuous cut-off). As $H_k$ is bounded in $L^\infty_z(L^1_v\cap[\cdot]_0)$, we may replace $\Phi_k$ by a $\Phi\in C_c(\mathbb R\times\mathbb R^3)$. Now $\iint\Phi H_k=\iint w_k(z,v_1)\Upsilon_k(z,v_1)$, $\Upsilon_k(z,v_1)=\int|v_1-v_2|\big(a_k(z,v_2)\int\Phi(z,v')d\sigma-a_k'(z,v_2)\Phi(z,v_2)\big)dv_2$, which converges locally uniformly to a continuous function, is $\le C(1+|v_1|)$ and vanishes for large $|z|$. Since $|w_k|_b\le1$, this tends to $0$.
*(b) The loss term.* For each $y$, $\nu(w_k(y))(v)\to0$ locally uniformly in $v$ by (a), and it is $\le C(1+|v|)$. So $|\nu(w_k(y))a_k'(y)|_b\to0$. In (1.2) with $x=0$ the inner integral is $\le\frac C{|y|}|H(y)|_b$ for $y\ne0$, and it is dominated by $C\ell(y)$ by Lemma 2(iii). So $|S_k[\nu(w_k)a'_k](0)|_b\to0$.
*(c) The gain term.* Let $\chi_R\in C_c(\mathbb R^3)$, $\chi_R=1$ for $|v|\le R$, $0\le\chi_R\le1$. By Lemma 2(ii), $|S_k[Q^+((1-\chi_R)w_k,a_k)](0)|_b\le C/R$. For $\chi_Rw_k$ we use again the domination by $C\ell(y)$ and the bound $\frac C{|y|}|Q^+(\chi_Rw_k(y),a_k(y))|_b$; as $a_k(y)\to a(y)$ in $L^1_{b'}$, it suffices that $|Q^+(\chi_Rw_k(y),a(y))|_b\to0$ for each $y$. Now
$$Q^+(\chi_Rw_k(y),a)=\int\chi_R(v_1)w_k(y,v_1)F(v_1)dv_1,\qquad F(v_1)=Q^+(\delta_{v_1},a)\in L^1_b.$$
$F$ is *continuous* from $\mathbb R^3$ to $L^1_b$. Indeed, let $b<b_2<b_1<b'$. The map $v_1\mapsto a(\cdot+v_1)$ is continuous from $\mathbb R^3$ to $L^1_{b_1}$ (translations are continuous in $L^1$, and the $L^1$ norm over $|v|>R$ with the weight $e^{b_1|v|^2}$ is small, locally uniformly in $v_1$, since $a\in L^1_{b'}$); $a\mapsto Q^+(\delta_0,a)$ is bounded from $L^1_{b_1}$ to $L^1_{b_2}$; $Q^+(\delta_{v_1},a)$ is the translate by $v_1$ of $Q^+(\delta_0,a(\cdot+v_1))$, and translations are jointly continuous from $\mathbb R^3\times L^1_{b_2}$ to $L_b^1$. On the support of $\chi_R$ approximate $F$ uniformly by finite sums $\sum\psi_i(v_1)F_i$ with $\psi_i\in C_c$, $F_i\in L^1_b$, and use (a). ∎

*(No gain of regularity of $Q^+$ is needed here: weak convergence of $w_k$ becomes strong because the partner density $a$ is fixed.)*

## 3. Proposition 3.1: VALID

*Claim $(P_m)$: for all $b<b_0$, $f\in C^m_b(\mathbb R;L^1_b)$; for $j\le m$ the maps $\partial_x^jf:\mathbb R\to L^1_b$ are uniformly continuous with relatively compact range, and $\sup_x[(1+|v|)\partial_x^jf(x)]_b<\infty$.* $(P_0)$ is (1.3). Let $(P_m)$ hold and $g=\partial_x^mf$. Then
$$\xi\partial_xg+Ng=2Q^+(g,f)-\nu(g)f+R_m,\quad R_m=\sum_{0<j<m}\tbinom mj\big[Q^+(\partial_x^jf,\partial_x^{m-j}f)-\nu(\partial_x^jf)\partial_x^{m-j}f\big]\quad(m\ge1),\tag{3.1}$$
and $\xi\partial_xf+Nf=Q^+(f,f)$ for $m=0$. Write $g_h=g(\cdot+h)$, $w_h=(g_h-g)/h$, $u_h=(f_h-f)/h$, $0<|h|\le1$. Subtracting the equations at $x+h$ and $x$,
$$\xi\partial_xw_h+Nw_h=Q^+(w_h,2f_h)-\nu(w_h)f_h+E_h,\tag{3.2}$$
$E_h=2Q^+(g,u_h)-\nu(g)u_h-\nu(u_h)g_h+\frac{R_m(\cdot+h)-R_m}h$ for $m\ge1$; for $m=0$ replace $2f_h$ by $f_h+f$ and $E_h$ by $0$. If $m\ge1$, then by $(P_m)$ $u_h\to\partial_xf$ in $C_b(\mathbb R;L^1_b)$, the same holds for the difference quotients of $\partial_x^jf$, $j\le m-1$, and their norms $[(1+|v|)\cdot]_b$ are bounded (they are means of $\partial_x^{j+1}f$). So by Lemma 2(ii), (iii) $S[E_h]$ converges in $C_b(\mathbb R;L^1_b)$ as $h\to0$.

*Step 1: $\sup_h\|w_h\|_b<\infty$.* Otherwise there are $h_k\to0$ with $\lambda_k=\|w_{h_k}\|_b\to\infty$ (for each $h$ the norm is finite). Let $|w_{h_k}(x_k)|_b\ge\frac12\lambda_k$ and $W_k=\lambda_k^{-1}w_{h_k}(\cdot+x_k)$. For $\varphi\in C^1_c$, $\iint W_k\varphi=(\lambda_kh_k)^{-1}\iint g(x+x_k,v)[\varphi(x-h_k,v)-\varphi(x,v)]dvdx\to0$, hence for all $\varphi\in C_c$. $W_k$ satisfies the equation of Lemma 3 with $N_k=N(\cdot+x_k)$, $a_k=2f_{h_k}(\cdot+x_k)$ (or $(f_{h_k}+f)(\cdot+x_k)$), $a'_k=f_{h_k}(\cdot+x_k)$, which are relatively compact by (1.3) and Ascoli's theorem, and $R_k=\lambda_k^{-1}E_{h_k}(\cdot+x_k)$. So $|W_k(0)|_b\to0$, a contradiction.

*Step 2: $w_h$ converges in $C_b(\mathbb R;L^1_b)$ as $h\to0$.* Otherwise there are $h_k,h_k'\to0$ and $x_k$ with $|(w_{h_k}-w_{h'_k})(x_k)|_b\ge\eta>0$. $W_k=(w_{h_k}-w_{h_k'})(\cdot+x_k)$ is bounded and tends to $0$ weakly as in Step 1. It satisfies $\xi\partial_xW_k+N_kW_k=Q^+(W_k,2f(\cdot+x_k))-\nu(W_k)f(\cdot+x_k)+R_k$, where $R_k$ consists of $E_{h_k}-E_{h'_k}$ and of the terms $Q^+(w_h,2(f_h-f))-\nu(w_h)(f_h-f)$ for $h=h_k,h'_k$. Their contributions tend to $0$ by Lemma 2, because $\|f_h-f\|_{b'}\to0$ and $[(1+|v|)(f_h-f)]_b$ is bounded. Lemma 3 gives a contradiction.

So $f\in C_b^{m+1}(\mathbb R;L^1_b)$; as uniform limits, $\partial_x^{m+1}f$ is uniformly continuous with relatively compact range. By (3.1) for $m+1$, (1.1) and Lemma 2(i), $[(1+|v|)\partial^{m+1}_xf(x)]_b\le C$ (first with the exponent $b_1\in(b,b_0)$ and without the factor $1+|v|$). This is $(P_{m+1})$. ∎

## 4. Bounds in $L^2$

Let $\delta_1=\frac c2$ and $\|H\|_{2,b}^2=\sup_{x_0}\iint e^{-\delta_1|x-x_0|}e^{2b|v|^2}|H|^2dvdx$.

**Lemma 4.** (a) $\|S[H]\|_{2,b}\le C\|(1+|v|)^{-1}H\|_{2,b}$. (b) *For $b>0$: $\|Q^+(g_1,g_2)\|_{L^2_b}\le b^{-1/2}\|g_1\|_{L^2_b}|g_2|_b$.*
*Proof.* (a) For fixed $v$, by Minkowski's inequality, the norm of $S[H](\cdot,v)$ in $L^2(e^{-\delta_1|x-x_0|}dx)$ is $\le\int_0^\infty e^{-c(1+|v|)\tau+\delta_1|\xi|\tau/2}d\tau$ times that of $H(\cdot,v)$.
(b) Let $\phi\in L^2$, $\gamma_1=e^{b|v|^2}|g_1|$. By $|v'|^2=|v_1|^2+|v_2|^2-|v'_*|^2$,
$$\Big|\int e^{b|v|^2}\phi\,Q^+(g_1,g_2)dv\Big|\le\int e^{b|v_2|^2}|g_2(v_2)|\Big[\int\gamma_1(v_1)|w|\int e^{-b|v_*'|^2}|\phi(v')|d\sigma dv_1\Big]dv_2 .$$
Let $t=|v'-v_2|$. By the Cauchy–Schwarz inequality the bracket is at most $\big(\int\gamma_1^2|w|\int t^{-1}d\sigma dv_1\big)^{1/2}\big(\iint|w|\,t\,e^{-2b|v'_*|^2}\phi(v')^2d\sigma dv_1\big)^{1/2}$. The mean of $1/|v'-v_2|$ over the sphere, which contains $v_2$, is $1/r$; so the first factor is $\sqrt2\|\gamma_1\|_2$. For fixed $v_2$ put $u=v_1-v_2$, $v'-v_2=t\theta$, $\theta\in S^2$; then $t=u\cdot\theta$, $d\sigma=\frac1\pi\frac{u\cdot\theta}{|u|}d\theta$ on $\{u\cdot\theta>0\}$, and $v'_*=v_2+u_\perp$, $u_\perp=u-t\theta$. So the second integral is
$$\frac1\pi\int d\theta\int_0^\infty dt\,t^2\phi(v_2+t\theta)^2\int_{\theta^\perp}e^{-2b|v_2+u_\perp|^2}du_\perp\le\frac1{2b}\|\phi\|_2^2 .\qquad∎$$

**Proposition 5.** *For all $i\ge0$, $b<b_0$: $\sup_x\|\partial_x^if(x)\|_{L^2_b}<\infty$.*
*Proof.* Let $\rho_\eta$ be a mollifier in $v$, $f^\eta=\rho_\eta*_vf$. For fixed $\eta$, $f^\eta(x,v)\le C_\eta e^{-b_1|v|^2}$ for every $b_1<b_0$; and $\sup_x|f(x)-f^\eta(x)|_{b_1}\to0$ as $\eta\to0$: in $L^1$ this holds because the range of $f$ is relatively compact, and $|f^\eta(x)|_{b_2}\le C|f(x)|_{b_0}$ for $b_1<b_2<b_0$, $\eta\le1$; use Hölder's inequality. So by Lemma 2(ii) and Lemma 4 the operator $\mathcal T\varphi=2S[Q^+(\varphi,f-f^\eta)]$ has norm $\le\frac12$ for $\|\cdot\|_b$ and for $\|\cdot\|_{2,b}$, if $\eta$ is small. For $u=\partial_x^if$ we have by (3.1), (1.1)
$$u=\mathcal Tu+F,\quad F=S\big[2Q^+(u,f^\eta)-\nu(u)f+R_i\big]\ (i\ge1),\qquad f=\tfrac12\mathcal Tf+S[Q^+(f,f^\eta)].$$
We show $\|u\|_{2,b}<\infty$ for all $b<b_0$ by induction on $i$. $\|F\|_{2,b}<\infty$: by Lemma 4, $\|Q^+(f^\eta,u)\|_{L^2_b}\le C\|f^\eta\|_{L^2_b}|u|_b$; $|\nu(u)f|\le C(1+|v|)f$ with $\|f\|_{2,b}<\infty$ (the case $i=0$); in $R_i$ each term is a product of lower derivatives, one in $\|\cdot\|_{2,b}$, the other one in $\|\cdot\|_b$. Now $u=\sum_{k<K}\mathcal T^kF+\mathcal T^Ku$ and $\|\mathcal T^Ku\|_b\le2^{-K}\|u\|_b$, so $u=\sum_{k\ge0}\mathcal T^kF$ and $\|u\|_{2,b}\le2\|F\|_{2,b}$. Finally $\sup_x\|u(x)\|_{L_b^2}^2\le2\int_x^{x+1}(\|u\|^2_{L^2_b}+\|\partial_xu\|^2_{L_b^2})dx$, and the right side is finite for all $i$. ∎

## 5. Lemma 6.1: VALID

*Proof.* *The case $k=0$, with the weights $(1+|v|)^2$.* Let $g_1,g_2$ be Schwartz functions, $F(v_1,v_2)=|v_1-v_2|g_1(v_1)g_2(v_2)$ and let $G(p,q)$ be its Fourier transform in the variables $(m,w)$. Since $\int e^{-ir\zeta\cdot\sigma}d\sigma$ depends only on $r|\zeta|$,
$$\widehat{Q^+(g_1,g_2)}(\zeta)=\iint F\,e^{-i\zeta\cdot m}\int e^{-ir\zeta\cdot\sigma}d\sigma\,dv_1dv_2=\iint F\,e^{-i\zeta\cdot m}\int e^{-\frac i2|\zeta|\sigma\cdot w}d\sigma\,dv_1dv_2=\int_{S^2}G(\zeta,\tfrac12|\zeta|\sigma)d\sigma .$$
For every $\sigma$ and $\varrho_0=\frac12|\zeta|$, $\varrho_0^2|G(\zeta,\varrho_0\sigma)|^2\le2\int_{\varrho_0}^\infty|G||\nabla_qG|(\zeta,\varrho\sigma)\varrho^2d\varrho$. Hence
$$\int|\zeta|^2|\widehat{Q^+}(\zeta)|^2d\zeta\le4\int d\zeta\int_{S^2}\varrho_0^2|G(\zeta,\varrho_0\sigma)|^2d\sigma\le C\iint|G||\nabla_qG|\,dq\,d\zeta\le C\|F\|_{L^2(\mathbb R^6)}\||w|F\|_{L^2(\mathbb R^6)}$$
by Plancherel's theorem (this gives $\|\nabla Q^+(g_1,g_2)\|_2^2\le16\pi^2\|F\|\,\||w|F\|$), and $\|F\|\,\||w|F\|\le C\|(1+|v|)^2g_1\|_2^2\|(1+|v|)^2g_2\|_2^2$. By density the estimate holds for all $g_1,g_2$ with finite norms on the right.
*General $k$.* Let $g_1=\sum_ig_1^i$, $g_2=\sum_jg_2^j$ with the parts supported in $2^i\le1+|v|<2^{i+1}$, $i,j\ge0$. $Q^+(g_1^i,g_2^j)$ vanishes for $|v|^2>4^{i+1}+4^{j+1}$, so
$$\|(1+|v|)^k\nabla Q^+(g_1^i,g_2^j)\|_2\le C2^{k\max(i,j)}\,4^{i+j}\|g^i_1\|_2\|g_2^j\|_2\le C2^{-i-j}\|(1+|v|)^{k+3}g_1\|_2\|(1+|v|)^{k+3}g_2\|_2 ;$$
sum over $i,j$. ∎

**(5.1)** *In the same way, for $0<b<b'$: $\|e^{b|v|^2}\nabla_vQ^+(g_1,g_2)\|_{L^2}\le C\|g_1\|_{L^2_{b'}}\|g_2\|_{L^2_{b'}}$.* Decompose according to $i\le|v|^2<i+1$: $Q^+(g_1^i,g_2^j)$ lives in $|v|^2\le i+j+2$, and the pieces are bounded by $Ce^{b(i+j)}(1+i+j)^2e^{-b'(i+j)}\|g_1\|_{L_{b'}^2}\|g_2\|_{L^2_{b'}}$.

## 6. Smoothness in $v$; Proposition 5.2: VALID

*Claim $(V_k)$: for all $i\ge0$, $|\beta|\le k$, $b<b_0$: $\sup_x\|\partial_x^i\partial_v^\beta f(x)\|_{L^2_b}<\infty$.* $(V_0)$ is Proposition 5. Let $(V_k)$ hold, $|\beta|=k$, $g=\partial_x^i\partial_v^\beta f$, $b<b_0$. Differentiating the equation,
$$\xi\partial_xg+Ng=H:=\partial_x^i\partial_v^\beta Q^+(f,f)-\beta_1\partial_x^{i+1}\partial_v^{\beta-e_1}f-\sum_{(i',\beta')\ne0}\tbinom i{i'}\tbinom\beta{\beta'}\partial_x^{i'}\partial_v^{\beta'}N\;\partial_x^{i-i'}\partial_v^{\beta-\beta'}f .$$
*$\|\nabla_vH\|_{2,b}<\infty$, by induction on $i$:* the first term is a sum of $Q^+(\partial_x^{i'}\partial_v^{\beta'}f,\partial_x^{i-i'}\partial_v^{\beta-\beta'}f)$ (Leibniz' rule holds because $Q^+$ commutes with translations), so (5.1) and $(V_k)$ apply. The second one is covered by $(V_k)$. In the third one $\nabla_v\partial_x^{i'}\partial_v^{\beta'}N=\partial_x^{i'}\partial_v^{\beta'}f*\nabla|\cdot|$ is bounded, $|\partial_x^{i'}\partial_v^{\beta'}N|\le C(1+|v|)$, and $|\beta-\beta'|+1\le k$ if $\beta'\ne0$; if $\beta'=0$, $i'\ge1$, there remain the terms $\partial_x^{i'}N\,\nabla_v\partial_x^{i-i'}\partial_v^\beta f$, which are finite in $\|\cdot\|_{2,b}$ by the conclusion below for the smaller numbers $i-i'$ (for $i=0$ there are none).
For $\epsilon\ne0$ let $D^\epsilon g(x,v)=\epsilon^{-1}(g(x,v+\epsilon e_l)-g(x,v))$. Then
$$\xi\partial_xD^\epsilon g+ND^\epsilon g=D^\epsilon H-\delta_{l1}\,\partial_xg(x,v+\epsilon e_1)-(D^\epsilon N)\,g(x,v+\epsilon e_l).$$
The right side is bounded in $\|\cdot\|_{2,b}$ uniformly in $\epsilon\in(0,1]$ (a translation by $\epsilon e_l$ costs an arbitrarily small part of the exponent); by (1.1) and Lemma 4(a) so is $D^\epsilon g$, and $\epsilon\to0$ gives $\|\partial_{v_l}g\|_{2,b}<\infty$. This holds for all $i$ (one after the other); by Sobolev's inequality in $x$, as in Proposition 5, $(V_{k+1})$ follows. ∎

By Sobolev's inequality in $v$ (applied to $e^{b|v|^2}\partial_x^i\partial_v^\beta f$, with a slightly larger exponent on the right) $f$ has a representative in $C^\infty(\mathbb R\times\mathbb R^3)$ and
$$|\partial_x^i\partial_v^\beta f(x,v)|\le C_{i,\beta,b}\,e^{-b|v|^2}\qquad(x\in\mathbb R,\ v\in\mathbb R^3,\ b<b_0).\tag{6.1}$$
For $\beta=0$ this is Proposition 5.2.

## 7. Proposition 4.1 (Liouville theorem): VALID

Let $M=M_+$ or $M_-$, $T=T_\pm$, $\nu_M=\nu(M)\ge c_M(1+|v|)$, $Lh=2Q^+(M,h)-\nu(h)M-\nu_Mh$. By approximation of the test functions the equation holds in the sense of distributions on $\mathbb R\times\mathbb R^3$ (no $\xi$-derivative occurs). Fix $b\in(\frac1{4T},\frac1{2T})$ and $b'\in(b,\frac1{2T})$; then $|M|_{b'}+\|M\|_{L^2_b}<\infty$.

**7.1. Exponential moments.** *There is $\delta_M\in(0,\frac12c_M)$ such that for $0<\delta_0\le\delta_M$ and $h$ as in the proposition $\sup_{x_0}\int e^{-\delta_0|x-x_0|}|h(x)|_bdx<\infty$.*
For $R\ge1$ let $\Theta_R(e)=e^{be}$ for $e\le R^2$, $\Theta_R(e)=e^{bR^2}(e/R^2)^{3/2}$ for $e\ge R^2$, and $\Omega_R(v)=\Theta_R(|v|^2)\le C_R(1+|v|)^3$. By (1.1) (which holds for $\nu_M$ and $\delta_0<c_M$) $h=S_M[2Q^+(M,h)-\nu(h)M]$. Let $\omega(x)=e^{-\delta_0|x-x_0|}$. For $H\ge0$ and fixed $v$, $\int\omega S_M[H]dx\le\int\omega H\,dx\,/(\nu_M-\delta_0|\xi|)$. Multiply by $\Omega_R(\nu_M-\delta_0|\xi|)$ and integrate over $v$:
$$\iint\omega|h|\,\big[(\nu_M-\delta_0|\xi|)\Omega_R-\mathcal K\Omega_R\big]dvdx\le0,\qquad\mathcal K\Omega(v)=\int M_*|w|\Big[\int(\Omega(v')+\Omega(v'_*))d\sigma+\Omega(v_*)\Big]dv_* ;\tag{7.1}$$
all integrals are finite by the hypothesis on $h$. *There are $R_0,R_1$ with $\mathcal K\Omega_R\le0.9\,\nu_M\Omega_R$ for $|v|\ge R_0$, $R\ge R_1$.* Let $e=|v|^2$, $e_*=|v_*|^2$. Note $\Theta_R(e)\le e^{be}$ and $\Theta_R(e+e_*)\le Ce^{be_*}\Theta_R(e)$ for $R\ge R_1$. For $|v_*|\le\varepsilon|v|$, $|v'|^2$ and $|v_*'|^2$ are uniformly distributed on an interval in $[0,e+e_*]$ of length $4r|m|\ge(1-\varepsilon)^2e$, so $\int(\Omega_R(v')+\Omega_R(v'_*))d\sigma\le\frac2{(1-\varepsilon)^2e}\int_0^{e+e_*}\Theta_R$. If $e\le R^2$, this is $\le\frac Ce(1+e_*)e^{be_*}\Theta_R(e)$. If $e>R^2$, it is at most
$$\frac2{(1-\varepsilon)^2e}\Big[\frac{e^{bR^2}}b+\frac25R^2e^{bR^2}\Big(\frac{e+e_*}{R^2}\Big)^{5/2}\Big]\le\Big[\frac C{R^2}+\frac45\,\frac{(1+\varepsilon^2)^{5/2}}{(1-\varepsilon)^2}\Big]\Theta_R(e).$$
The $v_*$ with $|v_*|>\varepsilon|v|$ and the term $\Omega(v_*)$ contribute at most $C\Theta_R(e)\int_{|v_*|>\varepsilon|v|}M_*|w|e^{be_*}dv_*+C(1+|v|)$, which is small compared with $\nu_M\Theta_R(e)$ for large $|v|$, since $b<\frac1{2T}$. Choose $\varepsilon$ small, then $R_0$, $R_1$ large.
With $\delta_M\le0.05\,c_M$ the bracket in (7.1) is $\ge0.05\,\nu_M\Omega_R$ for $|v|\ge R_0$, and it is $\ge-C(R_0)$ for $|v|\le R_0$, uniformly in $R$. So $\iint_{|v|\ge R_0}\omega\nu_M\Omega_R|h|\le C\iint_{|v|\le R_0}\omega|h|$; let $R\to\infty$.

**7.2. $h$ is bounded in $L^1_b$ and in $L^2$.** By Lemma 2 (for $\nu_M$, with $M$ as the factor with the exponent $b'$), $u(x)=|h(x)|_b$ satisfies $u\le C\,\ell_M*u$, $\ell_M(z)=(1+\log_+\frac1{|z|})e^{-c_M|z|}$. So $u\le C^2\ell_M*\ell_M*u$, and $\ell_M*\ell_M\le C'e^{-\delta_0|z|}$ because $\delta_0<\frac12c_M$. By 7.1 $\sup_xu<\infty$. By Lemma 4(b) $\|2Q^+(M,h(x))-\nu(h(x))M\|_{L^2_b}\le C|h(x)|_b$, and by Lemma 4(a) $\sup_{x_0}\int_{x_0}^{x_0+1}\|h(x)\|_{L^2_b}^2dx<\infty$. As $2b>\frac1{2T}$,
$$\sup_{x_0}\int_{x_0}^{x_0+1}\int(1+|v|)^2h^2M^{-1}dvdx<\infty.\tag{7.2}$$

**7.3. The energy identity.** Let $y(x)=\frac12\int\xi h^2M^{-1}dv$. For a.e. $v$ $h(\cdot,v)$ is locally absolutely continuous and $\partial_x(\frac12\xi h^2)=hLh$. $K$ is bounded in $L^2(M^{-1}dv)$ and $\nu_M\le C(1+|v|)$, so by (7.2) $h\,Lh\,M^{-1}$ is integrable over $[x_0,x_0+1]\times\mathbb R^3$; hence $y$ is (after a change on a null set) locally absolutely continuous, $\int_{x_0}^{x_0+1}|y|\le C$, and, by the spectral gap of $L$,
$$y'=\int h\,Lh\,M^{-1}dv\le-\lambda\int(1+|v|)|h-\Pi h|^2M^{-1}dv ,$$
$\Pi$ the projection in $L^2(M^{-1}dv)$ onto the collision invariants times $M$; by the symmetry of $h$, $\Pi h=(a_1+a_2\xi+a_3|v|^2)M$. The hypothesis on the fluxes gives, with $\varphi_{1,2,3}=1,\xi,|v|^2$,
$$\sum_ka_k(x)\int\xi\varphi_i\varphi_kM\,dv=-\int\xi\varphi_i(h-\Pi h)dv\quad(i=1,2,3).$$
The matrix is the derivative of the fluxes $\int\xi\varphi_ie^{a_1+a_2\xi+a_3|v|^2}$ at $M$; in the coordinates $(\rho,u,T)$ the Jacobian of $(\rho u,\rho(u^2+T),\rho u(u^2+5T))$ is $\rho^2u(3u^2-5T)$. It is not $0$ at $M_\pm$: with $\rho u=j$, $\rho(u^2+T)=p$, $\rho u(u^2+5T)=q$ the jump conditions give $4ju^2-5pu+q=0$ for $u=u_\pm$, and $u$ is a double root of this equation if and only if $u=\frac{5p}{8j}$, i.e. $u^2=\frac53T$. As $u_-^2\ne\frac53T_-$, the roots are different and $u_+^2\ne\frac53T_+$; and $u_\pm\ne0$. So $|a_k|\le C\|(1+|v|)^{1/2}(h-\Pi h)\|_{L^2(M^{-1}dv)}$, and
$$y'\le-c_0\int(1+|v|)h^2M^{-1}dv\le-2c_0|y|.$$
If $y(x_1)>0$, then $y(x)\ge y(x_1)e^{2c_0(x_1-x)}$ for $x<x_1$; if $y(x_1)<0$, then $|y(x)|\ge|y(x_1)|e^{2c_0(x-x_1)}$ for $x>x_1$. Both contradict $\int_{x_0}^{x_0+1}|y|\le C$. So $y\equiv0$, $y'=0$ a.e. and $h=0$. ∎

## 8. Proposition 4.2: VALID

We treat $x\to+\infty$, $M=M_+$; the case $-\infty$ is the same. Let $b<b_0$, $g=f-M$. Since $Q(M,M)=0$,
$$\xi\partial_xg+Ng=Q^+(g,M+f)-\nu(g)M,\qquad\int\xi(1,\xi,|v|^2)g\,dv=0.\tag{8.1}$$
Let $n(X)=\sup_{x\ge X}|g(x)|_b$; $n(X)\to0$ by (1.3).

*Claim: there are $\mathsf L$, $X_0$ with $n(X+\mathsf L)\le\frac12n(X)$ for $X\ge X_0$.* Otherwise for every $k\in\mathbb N$ there is $X_k\ge k$ with $n(X_k+k)>\frac12n(X_k)$, and $x_k\ge X_k+k$ with $|g(x_k)|_b>\frac12n(X_k)>0$. Put $\lambda_k=n(X_k)\to0$, $w_k(x)=g(x+x_k)/\lambda_k$ for $x\ge-k$. So $|w_k(x)|_b\le1$ and $|w_k(0)|_b>\frac12$, and on $(-k,\infty)$
$$\xi\partial_xw_k+N_kw_k=Q^+(w_k,a_k)-\nu(w_k)M,\qquad N_k=N(\cdot+x_k)\to\nu_M,\quad a_k=M+f(\cdot+x_k)\to2M$$
locally uniformly, resp. in $C(I;L^1_{b'})$ for $b'<b_0$. *Weak limits are functions.* The mild formula on $(-k,\infty)$ gives $w_k=S_k[2Q^+(w_k,M)-\nu(w_k)M]+S_k[Q^+(w_k,a_k-2M)]+O(e^{-c(x+k)})$ in $L^1_b$; the second term tends to $0$ in $L^1_b$ by Lemma 2(ii), because $\sup_{x\ge-k}|a_k(x)-2M|_{b'}\le\sup_{y\ge X_k}|f(y)-M|_{b'}\to0$; the function in the first bracket is bounded in $L^2_b$ by Lemma 4(b) (as $b<b_0<\frac1{2T}$, $M\in L_b^2$), so by Lemma 4(a) the first term is bounded in $L^2(I;L^2_b)$ for compact $I$. So a subsequence of $w_k$ converges weakly (tested with $C_c(\mathbb R\times\mathbb R^3)$) to a function $h$ with $\sup_{x_0}\int_{x_0}^{x_0+1}|h|_bdx\le1$. It is symmetric. As in part (a) of the proof of Lemma 3 the equation passes to the limit: $\xi\partial_xh+\nu_Mh=2Q^+(M,h)-\nu(h)M$, i.e. $\xi\partial_xh=Lh$ on $\mathbb R$; and $\int\xi(1,\xi,|v|^2)h\,dv=0$ for a.e. $x$, because $|w_k|_b\le1$ makes the integrals over large $|v|$ uniformly small. By Proposition 4.1 $h=0$. So $w_k\to0$ weakly along the subsequence, and Lemma 3 gives $|w_k(0)|_b\to0$, a contradiction.

Hence $n(X)\le Ce^{-\delta X}$ with $\delta=\frac{\log2}{\mathsf L}$: this is the case $m=0$. For $m\ge1$ let $K>m$. For a function $U\in C^K([x,x+1];E)$, $E$ a Banach space, Taylor's formula gives $\|\partial_x^mU(x)\|\le C(\varrho^{-m}\sup\|U\|+\varrho^{K-m}\sup\|\partial_x^KU\|)$, $0<\varrho\le1$. With $U=g$, $E=L^1_b$, Proposition 3.1 and $\varrho=e^{-\delta x/K}$ we get $|\partial_x^mg(x)|_b\le Ce^{-\delta(1-\frac mK)x}$. (So one can take the rate $\frac\delta2$ for all $m$.) ∎

## 9. Theorem 8: VALID

$f\in C^\infty$ is Section 6. Let $b<b_1<b_0$, $\alpha=(i,\beta)$, $D^\alpha=\partial_x^i\partial_v^\beta$, $x\ge0$, $g=f-M_+$. By (6.1) and $b_0<\frac1{2T_+}$, $|D^\alpha g|\le C_{\alpha}e^{-b_1|v|^2}$ for all $\alpha$. By Section 8, $\int|g(x',v')|dv'\le Ce^{-\delta x'}$ for $x'\ge0$, with $\delta$ independent of $\alpha$. For a function $U\in C^K$ on the cylinder $Z=[x,x+1]\times\{|v'-v|\le1\}$ and $0<\varrho\le1$,
$$|D^\alpha U(x,v)|\le C\big(\varrho^{-4-|\alpha|}\|U\|_{L^1(Z)}+\varrho^{K-|\alpha|}\|U\|_{C^K(Z)}\big)$$
(on the part of $Z$ of size $\varrho$ compare $U$ with its Taylor polynomial of degree $K-1$ at $(x,v)$). With $\varrho=e^{-\delta x/(K+4)}$ this gives $|D^\alpha g(x,v)|\le C_{\alpha,K}e^{-\delta x\frac{K-|\alpha|}{K+4}}$, and for $K=2|\alpha|+4$ the exponent is $-\frac12\delta x$. Therefore
$$|D^\alpha g(x,v)|\le\big(Ce^{-\frac12\delta x}\big)^{1-b/b_1}\big(Ce^{-b_1|v|^2}\big)^{b/b_1}=C'_\alpha e^{-\delta'x-b|v|^2},\qquad\delta'=\tfrac12\delta\,(1-\tfrac b{b_1}),$$
and $\delta'$ does not depend on $\alpha$. The same holds for $x\le0$ with $M_-$. ∎

**9.1. A stronger form: one $\delta$ for all $b<b_0$.** *There is $\delta_*>0$, depending only on $f$, such that the estimate of Theorem 8 holds with $\delta=\delta_*$ for all $b<b_0$ and all $i,\beta$.*

*Proof.* Fix one $\tilde b\in(0,b_0)$, let $\delta$ be the rate of Proposition 4.2 for $\tilde b$ and $m=0$, and $\delta_0=\min(\delta,\frac c2)$. Let $\tilde b<b<b_0$, $M=M_+$, $g=f-M$. The equation (8.1) holds on all of $\mathbb R$, so $g=S[Q^+(g,M+f)-\nu(g)M]$ by (1.1). We have $|\frac g{1+|v|}|_b\le\frac1R|g|_b+e^{(b-\tilde b)R^2}|g|_{\tilde b}$ and $|\nu(g)|\le C(1+|v|)|g|_{\tilde b}$; so Lemma 2(ii) and the proof of Lemma 2(iii) give, with $C$ independent of $R\ge1$,
$$|g(x)|_b\le\int\ell(x-y)\Big(\frac CR|g(y)|_b+C_R|g(y)|_{\tilde b}\Big)dy .$$
Let $\theta_A(x)=\min(e^{\delta_0\max(x,0)},A)$. Then $\theta_A(x)\le\theta_A(y)e^{\delta_0|x-y|}$, $\int\ell(z)e^{\delta_0|z|}dz<\infty$, $\theta_A(y)|g(y)|_{\tilde b}\le C$ by Proposition 4.2, and $\sup_x\theta_A(x)|g(x)|_b<\infty$. Multiply by $\theta_A(x)$, take the supremum and choose $R$ large: $\sup_x\theta_A(x)|g(x)|_b\le C$ with $C$ independent of $A$. So $|g(x)|_b\le C_be^{-\delta_0x}$ for $x\ge0$ and *every* $b<b_0$.
Now let $b<b''<b_0$. For $|v'-v|\le1$, $e^{b|v|^2}\le Ce^{b''|v'|^2}$; so the interpolation inequality above and (6.1) (with $b''$) give
$$e^{b|v|^2}|D^\alpha g(x,v)|\le C\Big(\varrho^{-4-|\alpha|}\sup_{x'\ge x}|g(x')|_{b''}+\varrho^{K-|\alpha|}\Big)\le C'e^{-\frac12\delta_0x}\qquad(x\ge0)$$
for $K=2|\alpha|+4$, $\varrho=e^{-\delta_0x/(K+4)}$. The same argument applies to $x\le0$ with $M_-$; $\delta_*$ is half of the smaller one of the two numbers $\delta_0$. ∎ (With larger $K$ every rate smaller than $\delta_0$ is reached.)

## 10. Remarks

1. *Where the hypotheses are used.* The number $b_0$ is never improved: all constants are for $b<b_0$, and only $b_0<1/(2T_\pm)$ is needed. The lower bound $\nu(f)\ge c(1+|v|)$ is used in the form $\nu(f)\ge c|\xi|$ (uniform exponential decay along the characteristics, also for $|\xi|\to\infty$) and in the form $\nu(f)\ge c$ (for $\xi\to0$). The convergence to $M_\pm$ gives the compactness of the range of $x\mapsto f(x,\cdot)$, which is the only source of compactness in Sections 2–4.
2. *What is special for hard spheres.* The density $1$ of $\xi'$ under $|w|d\sigma$ (bounds for $[Q^+]_b$ without loss, Lemma 1), and the explicit formulas in Lemma 4(b) and in Section 5. I have not examined other kernels.
3. *Order of the constants.* $\delta_M$ depends on $M$ only. In Section 8 the numbers $\mathsf L$, $X_0$ depend on $b$ and $f$ and come from a contradiction argument, so no explicit rate is obtained. In Section 9 the rate is $\frac12\delta(1-\frac b{b_1})$, where $\delta$ is the rate of Proposition 4.2 for one fixed exponent; this is why one $\delta=\delta(b)$ serves all $i,\beta$. This rate tends to $0$ as $b\uparrow b_0$; the argument in 9.1 (the factor $(1+|v|)^{-1}$ in Lemma 2(ii) carries the decay from one exponent to all others) avoids this loss.
4. *Is the statement of Proposition 4.1 trivially true or false?* Without the condition on the fluxes it is false: $h=(a_1+a_2\xi+a_3|v|^2)M$ satisfies all other hypotheses. If $M$ were sonic ($u^2=\frac53T$), the matrix in 7.3 would have a kernel, and a non-zero $h=(a_1+a_2\xi+a_3|v|^2)M$ with $(a_k)$ in this kernel would satisfy all hypotheses; the proof uses $u_\pm^2\ne\frac53T_\pm$ exactly there.

## 11. Checks by computer (evidence only)

`code_blind_A5/checks_A5.py`, output in `output.txt`: (1) the largest ratio found in Lemma 1 is 2.05 and decreases as $|v_1|$ grows (0.23 at $|v_1|=200$); (2) the constant $b^{-1/2}$ in Lemma 4(b) is respected (largest quotient 0.991, so it is almost attained); (3) in 7.1 the quotient $\mathcal K\Omega_R/(\nu_M\Omega_R)$ (for $T=1$, $u=1.3$, $b=0.3$) is at most 0.871 for $|v|\ge8$ and $R=5,8,12,20$, and close to $\frac45$ for $|v|\gg R$, as in the proof; (4) the Jacobian and the quadratic equation in 7.3 are confirmed; (5) the quotient in Section 5 is at most 19.9, below the bound $16\pi^2\approx158$.

## 12. Relation to published results

Looked up only after the proofs had been written down (06:39 PT); arXiv and Crossref queries, 06:48–06:51 PT.

* F. Nazarov, K. Zumbrun, *Kinet. Relat. Models* 15 (2022), no. 4, 729 ff., arXiv:2203.14862, Theorem 1.3 and Section 4. Let $A$ be bounded and self-adjoint on a Hilbert space $\mathbb H$ and $\mathcal G\in C^\infty$, $\mathcal G(0)=0$, $\|D\mathcal G\|\le\frac14$, all derivatives bounded; then every weak solution $y\in L^\infty((0,\infty);\mathbb H)$ of $(Ay)'=-y+\mathcal G(y)$ is $C^\infty$ on $(0,\infty)$ and decays exponentially with all derivatives. Applied to hard spheres, with $\mathbb H$ the $L^2$ space with the square root of the Maxwellian as weight: the *tail* of a profile of any amplitude is smooth in $x$ and converges exponentially, if $f-M_\pm$ takes values in $\mathbb H$ and is small in $L^\infty(\mathbb H)$ there. If $b_0>\frac1{4T_\pm}$, this hypothesis holds for large $|x|$ by (1.3) and (6.1), and then the theorem contains the exponential decay of $f-M_\pm$ and of its $x$-derivatives in $\mathbb H$. It does not cover: small $b_0$ (the tail is then not known to lie in $\mathbb H$), the interior of the layer, the derivatives in $v$ and the pointwise bounds.
* A. Pogan, K. Zumbrun, *Kinet. Relat. Models* 12 (2019), no. 1, 1–36, arXiv:1607.03028, Corollary 1.4: exponential decay for any amplitude under the hypothesis $f-M_\pm\in H^1(\mathbb R_\pm;\mathbb H)$.
* G. Métivier, K. Zumbrun, *Kinet. Relat. Models* 2 (2009), no. 4, 667–705: existence and sharp decay rates for weak shocks (small amplitude).

I found no published statement on smoothness in $(x,v)$ in the whole layer for profiles of arbitrary amplitude; this was a short search and not a complete one. Nothing from these papers is used in the proofs.

## 13. Disclosure

No file of the target folder except `blind_statements_A5.md` was opened for this task. `blind_statements_A2.md` and `blind_statements_A3.md` had been read for the preceding task; they concern existence and compactness, not regularity. At 06:40 PT I listed the names of the files in the folder to see the state of the test run of the preceding task; no contents of other reports were shown.
