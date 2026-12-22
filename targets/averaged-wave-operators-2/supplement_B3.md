Curated by Paata Ivanisvili

# Supplement to `constructor_A.md` (N013): Theorem B for every rank $r\ge3$

Role: constructor A. Written on 22 December 2026, 06:00–06:30 PT, after `MAIN_READY.txt`. The main file is not changed. This supplement uses the notation, the measure and the estimates of Sections 3 and 7–10 of the main file (they are quoted by their numbers) and Bessonov's theorem for rank $\le2$ (only for "exactly three" and for the optimality).

> **Theorem B₃.** There is a singular probability measure $\mu$ on $\mathbb T$ without atoms such that for every integer $r\ge3$ there is a bounded operator $X$ on $L^2(\mu)$ with $\operatorname{rank}(XU-UX)=r$ and, in the weak operator topology,
> $$W_N^-(X)\to I,\qquad W_N^+(X)\to0\qquad(N\to\infty).$$
> For $r\le2$ this is impossible for a singular $\mu$, by Bessonov's theorem.

$\mu$ is the measure of Section 7, with a sufficiently small $\delta$.

**Status:** PROVED (constructor's claim, not audited). **Idea.** A kernel of rank three has the form $k_3(\omega,\omega')=c(\omega')-c(\omega)+p(\omega)(q(\omega')-q(\omega))$. Its symmetric part is $-\frac12\Delta p\,\Delta q$, its antisymmetric part is $-S$, $S=\Delta c+\frac12(p+p')\Delta q$. (1) The symmetric part gives an antisymmetric operator, as in the main file; $X_s1=0$ is now a quadratic equation for $p$ with $q=p-s_0a_1$, and it is solved by a contraction near $p=a_0$. (2) The antisymmetric part gives a symmetric operator $X_a$, and $c$ can be used to get $X_a1=0$. This is a triangular linear system: the new part of $c$ at the level $m+1$ produces a function of the first $m$ digits, which cancels what the levels $\le m$ have left at the level $m$. (3) $D_N(X_a)\to0$, and the averages of $X_a$ converge by the renewal theorem, after a summation by parts with a stopping time.

## S1. The functions $p$ and $q$

Let $s_0=2\sqrt2/\delta$. We look for $g\in\mathcal G$ and put $p=-\frac\delta{\sqrt2}g$, $q=p-s_0a_1$. Then
$$\Delta p\,\Delta q=(\Delta p)^2-s_0\Delta a_1\Delta p=\tfrac{\delta^2}2(\Delta g)^2+2\Delta a_1\Delta g. \tag{S.1}$$

**Proposition S.1.** For small $\delta$ there is $g=\sum g_m\in\mathcal G$, $\|g\|\le1$, with
(i) $g_m=-\kappa_{m-1}^{1/2}\theta_m+O(\delta\gamma_m)$ for even $m$ and $g_m=O(\delta\gamma_m)$ for odd $m$;
(ii) $\sum_{\ell\le m}\bigl(\int_{\ell(\omega,\omega')=\ell}\frac{\Delta p\Delta q}D\,dP(\omega')\bigr)_m=0$ for all $m\ge1$;
(iii) $|g^u_m-g^{u'}_m|\le C_\delta\delta^{m/2}\bar\gamma_m$ for words $u,u'$ of even length (notation of 8.4).

*Proof.* For $g,h\in\mathcal G$ let $b_\ell[g,h](\omega)=\frac{\delta^2}2\int_{\ell(\omega,\omega')=\ell}\frac{\Delta g\Delta h}DdP(\omega')=\frac{\delta^2}4\sigma\langle\Delta\hat g\,\Delta\hat h\,(1+e)\rangle$, where the hat is the factor $\kappa_\ell^{-1/2}$, and $(\mathsf B(g,h))_m=\sum_{\ell\le m}(b_\ell[g,h])_m$. As in (7.5) $\mathbb E_{\ell-1}b_\ell[g,h]=0$. By (S.1) assertion (ii) is the equation $\mathsf Lg+\mathsf B(g,g)=0$. Let $(\mathsf B_0(g,h))_m=0$ for odd $m$ and
$$(\mathsf B_0(g,h))_m=\delta^2\sigma_m\kappa_m^{-1}g_mh_m=2\sigma_m\kappa_{m-1}^{-1}g_mh_m\quad(m\text{ even}),\qquad\sigma_m=2\theta_m ,$$
so $\|\mathsf B_0(g,h)\|\le2\|g\|\|h\|$; $\sigma_mg_mh_m$ changes its sign with $\omega_m$, as it should.

**Lemma S.2.** Let $\|g\|\le1$ and let $h$ have only one component $h_j$, $|h_j|\le\gamma_j$. Then $|(\mathsf B(g,h)-\mathsf B_0(g,h))_m|\le C\delta^{\max(1,|m-j|)}$. If $\|g\|,\|h\|\le1$ and $\ell<m$, then $|(b_\ell[g,h])_m|\le C\delta^{m-\ell}$.

*Proof.* Let $\ell\le j$, $p_{\ell j}$ as in (8.2), $\nu=1$ for odd and $\nu=\delta^{-1}$ for even $\ell$. Let $\hat G=\sum_{i>\ell}\hat g_i$ and $H(\omega,\omega')=\Delta\hat g\,(1+e)=(2\hat g_\ell(\omega)+\hat G(\omega)-\hat G(\omega'))(1+e)$. By (8.2) $|\hat g_\ell|\le2\nu$, and for odd $\ell$ $|\hat G|\le2$, $\operatorname{osc}_i\hat G\le C\delta^{i-\ell}$, for even $\ell$ $|\hat G|\le2\delta$, $\operatorname{osc}_i\hat G\le C\delta^{i-\ell+1}$ $(i\ge\ell)$. With (7.2): $|H|\le C\nu$; the oscillation of $H$ in $\omega$, or in $\omega'$, over cells of level $i\ge\ell$ is at most $C\delta^{i-\ell}$ for odd and at most $C\delta^{i-\ell+1}$ for even $\ell$; the mixed second differences over cells of the levels $i$ and $i'$ are at most $C\delta^{(i-\ell)+(i'-\ell)+1}$.
*Case $j=\ell$.* $\Delta\hat h=2\hat h_\ell(\omega)$ and $b_\ell[g,h]=\frac{\delta^2}2\sigma\hat h_\ell\langle H\rangle$, $\langle H\rangle=(2\hat g_\ell+\hat G)\mathsf w-\langle\hat G'e\rangle$. At $m=\ell$ this is $\delta^2\sigma\hat g_\ell\hat h_\ell$ with an error at most $C\delta^2\nu(\nu\delta^2+\delta^2)\le C\delta^2$ (as $\mathbb E_\ell\hat G=0$); for even $\ell$ the main term is $(\mathsf B_0(g,h))_\ell$, for odd $\ell$ it is $O(\delta^2)$. For $m>\ell$ the $m$th component is at most $C\delta^2\nu\operatorname{osc}_{m-1}\langle H\rangle\le C\delta^{m-\ell+1}$ in both cases.
*Case $j>\ell$.* $b_\ell[g,h]=\frac{\delta^2}4\sigma\bigl(\hat h\langle H\rangle-\langle\hat h'H\rangle\bigr)$. As in the proof of Lemma 8.1 the $m$th component of $\hat h\langle H\rangle$ is at most $2p_{\ell j}\operatorname{osc}_{j-1}\langle H\rangle$ for $m<j$, $2p_{\ell j}\sup|\langle H\rangle|\le C$ for $m=j$ (because $p_{\ell j}\nu\le1$), $p_{\ell j}\operatorname{osc}_{m-1}\langle H\rangle$ for $m>j$; and, as $\hat h'$ has mean zero on the cells of level $j-1$, $|\langle\hat h'H\rangle|\le Cp_{\ell j}\delta^{j-1-\ell}$, and for $m>\ell$ its $m$th component is at most $Cp_{\ell j}\delta^{(j-1-\ell)+(m-1-\ell)+1}$. With the factor $\delta^2$ we get at most $C\delta^{\max(j,m)-\ell+1}$ for $m\ne j$ and $C\delta^2p_{\ell j}\nu$ for $m=j$. Addition over $\ell\le\min(j,m)$ gives the first assertion ($\sum_{\ell<j}p_{\ell j}\nu\le C$). The second one follows by summation over $j$. ∎

*Existence.* Let $g^*_m=-\kappa_{m-1}^{1/2}\theta_m$ for even and $g_m^*=0$ for odd $m$. As $\sigma_m\theta_m^2=\frac12\theta_m$, for even $m$ $(\mathsf L_0g^*+\mathsf B_0(g^*,g^*))_m=-\theta_m+2\sigma_m\theta_m^2=0$. For $h\in\mathcal G$ let $\mathsf M_0h=\mathsf L_0h+2\mathsf B_0(g^*,h)$. Since $\sigma_m\theta_m=\frac12$, $(\mathsf M_0h)_m=\kappa_{m-1}^{-1/2}h_m-4\sigma_m\theta_m\kappa_{m-1}^{-1/2}h_m=-\kappa_{m-1}^{-1/2}h_m$ for even $m$, and $(\mathsf M_0h)_m=2\kappa_m^{-1/2}h_m$ for odd $m$. So $\|\mathsf M_0^{-1}\|\le1$. With $g=g^*+h$ the equation $\mathsf Lg+\mathsf B(g,g)=0$ is
$$\mathsf M_0h=-(\mathsf L-\mathsf L_0)(g^*+h)-(\mathsf B-\mathsf B_0)(g^*+h,g^*+h)-\mathsf B_0(h,h).$$
By Lemmas 8.1 and S.2 the first two terms have norms at most $C\delta$ and Lipschitz constants at most $C\delta$ for $\|h\|\le\frac12$. So for small $\delta$ the right-hand side composed with $\mathsf M_0^{-1}$ is a contraction of a ball $\{\|h\|\le C\delta\}$. Its fixed point gives (i) and (ii).

*Locality.* Let $|u|,|u'|$ be even. As in 8.4, $\bar{\mathsf L}g^u+\bar{\mathsf B}(g^u,g^u)=\rho^u$ with $|\rho^u_m|\le C_\delta\delta^m$; the terms with $\ell\le|u|$ are estimated by Lemma 8.1 (b) and the second part of Lemma S.2, the replacement of $e$ by $\bar e$ gives the additional factor $\delta^{4(\ell-1)}$. For $h=g^u-g^{u'}$ we get $\bar{\mathsf L}h+\bar{\mathsf B}(g^u+g^{u'},h)=\rho^u-\rho^{u'}$. By (i), $g^u+g^{u'}=2\bar g^*+O(\delta)$, where $\bar g^*$ does not depend on $u$; so $\mathsf M_0h$ (for the scaled tree) is $\rho^u-\rho^{u'}$ plus terms whose $m$th component is at most $C\sum_j\delta^{\max(1,|m-j|)}\sup|h_j|/\bar\gamma_j$. The end of the argument is the same as in 8.4. ∎

By (i), $p_m=\kappa_m^{1/2}\theta_m+O(\delta\kappa_m^{1/2})$ for even $m$ and $p_m=O(\delta^2\kappa_m^{1/2})$ for odd $m$ (use $\kappa_m=\frac{\delta^2}2\kappa_{m-1}$ for even $m$).

## S2. The antisymmetric operator $X_s$

Let $\mathcal K_s=-\frac12\Delta p\Delta q/D$. It is antisymmetric. By (S.1) and the bounds in 9.2 (for even $\ell$: $\frac{\delta^2}2(\Delta g)^2\le C\kappa_\ell$ since $|\Delta g|\le5\delta^{-1}\kappa_\ell^{1/2}$, and $\delta^2|\Delta g|\operatorname{osc}_mg\le C\kappa_\ell\delta^{m-\ell}$) it satisfies (9.1) with an absolute constant, and by Proposition S.1 (ii) the condition of Lemma 9.1 holds. So Lemma 9.1 gives a bounded operator $X_s$ with $X_s^{\mathsf t}=-X_s$. Section 10 applies to $k_s=-\frac12\Delta p\Delta q$ in place of $k$: the only properties of $k$ that are used there are the bound $|k|\le C\kappa_\ell$, the locality (now Proposition S.1 (iii)), and in the last step the leading terms. For even $\ell$ $\kappa_\ell^{-1}\Delta p\Delta q=1+O(\delta)$; for odd $\ell$ the mean of $\kappa_\ell^{-1}\Delta p\Delta q/|\tau_v|$ over $\zeta,\zeta'$ with $\zeta_1\ne\zeta_1'$ is $O(\delta)$, as in 10.2, since $\frac{\delta^2}2(\Delta g)^2=O(\delta^2\kappa_\ell)$. So
$$W_N^-(X_s)\to\tfrac{ic_s}2I,\qquad W_N^+(X_s)\to-\tfrac{ic_s}2I,\qquad c_s=\frac\pi{\mathbb E\xi_1}\Bigl(-\frac14+O(\delta)\Bigr)\ne0. \tag{S.2}$$

## S3. The function $c$

Let $P_m=\mathbb E_mp$, $q_m=(q)_m$, $\sigma_m=2\theta_m$. For bounded functions $\psi_m$ of $\omega_1,\dots,\omega_m$, $m\ge0$, $\sup_{m,\omega}|\psi_m|<\infty$, let
$$c=-\sum_{j\ge1}P_{j-1}q_j+c^\circ,\qquad c^\circ=\sum_{j\ge1}\sigma_j\kappa_j\psi_{j-1},\qquad S(\omega,\omega')=\Delta c+\tfrac12(p(\omega)+p(\omega'))\Delta q .$$
The series converge uniformly. $S$ is antisymmetric. With $k_3(\omega,\omega')=c(\omega')-c(\omega)+p(\omega)(q(\omega')-q(\omega))$ we have
$$k_3=-\tfrac12\Delta p\,\Delta q-S . \tag{S.3}$$

**Scaling.** Let $\ell(\omega,\omega')=\ell$ and $\hat p=\kappa_\ell^{-1/2}(p-P_{\ell-1})$, $\hat q_j=\kappa_\ell^{-1/2}q_j$, $\hat q=\sum_{j\ge\ell}\hat q_j$ on the cell of level $\ell-1$ that contains both points. In $\Delta c$ the terms with $j<\ell$ vanish and the term $j=\ell$ is $-P_{\ell-1}\Delta q_\ell$; in $\frac12(p+p')\Delta q$ we split off $P_{\ell-1}\Delta q=P_{\ell-1}\sum_{j\ge\ell}\Delta q_j$. So the large terms cancel and
$$\kappa_\ell^{-1}S=F_\ell+\Delta\hat c,\qquad F_\ell=\tfrac12(\hat p+\hat p')\Delta\hat q-\Delta\Bigl(\sum_{j>\ell}(\mathbb E_{j-1}\hat p)\,\hat q_j\Bigr),\qquad\hat c=\sum_{j\ge\ell}\hat c_j,\quad\hat c_j=\sigma_j\frac{\kappa_j}{\kappa_\ell}\psi_{j-1}. \tag{S.4}$$
The $j$th components of $\hat p$ and $\hat q$ are at most $C_\delta\delta^{j-\ell}$. Hence $|F_\ell|\le C_\delta$, the oscillation of $F_\ell$ in one variable over a cell of level $m\ge\ell$ is at most $C_\delta\delta^{m-\ell}$; and $|\hat c_j|\le\delta^{2(j-\ell)}\sup|\psi|$. Let
$$e_\ell(\omega)=\int_{\ell(\omega,\omega')=\ell}\frac SD\,dP(\omega')=\frac{\sigma_\ell}2\bigl\langle\kappa_\ell^{-1}S\,(1+e)\bigr\rangle=e_\ell^F+e_\ell^c,\qquad E_n=\sum_{\ell\le n}e_\ell .$$
Here $e_\ell^F=\frac{\sigma_\ell}2\langle F_\ell(1+e)\rangle$ does not depend on $\psi$, and, since $\Delta\hat c_\ell=2\sigma_\ell\psi_{\ell-1}$ and $\langle\hat c_j'\rangle=0$ for $j>\ell$,
$$e_\ell^c=\psi_{\ell-1}\mathsf w_\ell+\frac{\sigma_\ell}2\sum_{j>\ell}\bigl(\hat c_j\mathsf w_\ell-\langle\hat c_j'e\rangle\bigr),\qquad\mathsf w_\ell=\langle1+e\rangle=1+O(\delta^2). \tag{S.5}$$

**Proposition S.3.** For small $\delta$ there are functions $\psi_m$ with $\sup|\psi_m|\le C_\delta$ such that
$$\mathbb E_0e_1=0,\qquad\mathbb E_me_{m+1}=-(E_m)_m\quad(m\ge1). \tag{S.6}$$
Then for all $n\ge1$: $\mathbb E_0E_n=0$; $(E_n)_m=0$ for $1\le m<n$; $|(E_n)_n|\le C_\delta$; $|(E_n)_m|\le C_\delta\delta^{m-n}$ for $m>n$. (S.7) Moreover, for words $u,u'$ of even length and every word $s$, $|\psi(us)-\psi(u's)|\le C_\delta\delta^{|s|/4}$, where $\psi(v)=\psi_{|v|}(v)$. (S.8)

*Proof.* *The equation.* Let $\bar{\mathsf w}_m=\mathbb E_m\mathsf w_{m+1}=1+O(\delta^2)$. By (S.5) the relations (S.6) are equivalent to $\psi=\Phi(\psi)$ with
$$\Phi_m(\psi)=-\frac1{\bar{\mathsf w}_m}\Bigl[\mathbb E_me^F_{m+1}+\mathbb E_m\Bigl(\frac{\sigma_{m+1}}2\sum_{j>m+1}(\hat c_j\mathsf w_{m+1}-\langle\hat c_j'e\rangle)\Bigr)+(E_m)_m\Bigr]$$
(the last term is absent for $m=0$). $\Phi_m(\psi)$ is a function of $\omega_1,\dots,\omega_m$. $\Phi$ is affine, and *the coefficient of $\psi_i$ in $\Phi_m$ is at most $C\delta^{\max(2,|m-i|)}$.* (S.9) Proof of (S.9): since $\mathbb E_{j-1}\sigma_j=0$, by (7.2) and (8.5), for $j>\ell$,
$$|\mathbb E_{j-1}(\hat c_j\mathsf w_\ell)|\le\sup|\hat c_j|\operatorname{osc}_{j-1}\mathsf w_\ell\le C\delta^{4(j-\ell)}\sup|\psi_{j-1}|,\quad|\langle\hat c_j'e\rangle|\le C\delta^{4(j-\ell)}\sup|\psi_{j-1}|,\quad\operatorname{osc}_r\langle\hat c_j'e\rangle\le C\delta^{4(j-\ell)+2(r-\ell+1)}\sup|\psi_{j-1}|.$$
The second term of $\Phi_m$ ($\ell=m+1$) contains $\psi_i$ with $i=j-1\ge m+1$, with a coefficient at most $C\delta^{4(i-m)}$. In $(E_m)_m=\sum_{\ell\le m}(e_\ell)_m$: the term $\psi_{\ell-1}\mathsf w_\ell$ gives $\psi_i$, $i=\ell-1$, with the coefficient $|(\mathsf w_\ell)_m|\le C\delta^{\max(2,2(m-\ell))}=C\delta^{\max(2,2(m-1-i))}$; the terms with $\hat c_j$, $i=j-1$, give for $j=m$ at most $C\sum_{\ell<m}\delta^{2(m-\ell)}\le C\delta^2$, for $j>m$ at most $C\sum_{\ell\le m}\delta^{4(j-\ell)}\le C\delta^{4(j-m)}$, for $j<m$ at most $C\sum_{\ell<j}\delta^{2(j-\ell)+2(m-\ell)}\le C\delta^{4+2(m-j)}$. This proves (S.9).
So $\Phi$ is a contraction in the supremum norm for small $\delta$. The terms that do not contain $\psi$ are at most $C_\delta$, because $|e_\ell^F|\le C_\delta$ and $\operatorname{osc}_re_\ell^F\le C_\delta\delta^{r-\ell}$ for $r\ge\ell$. Hence there is a unique bounded solution, and $\sup|\psi_m|\le C_\delta$.

*(S.7).* For $\ell\ge2$ (S.6) says $\mathbb E_{\ell-1}e_\ell=-(E_{\ell-1})_{\ell-1}$, and $\mathbb E_{\ell-2}$ of the right-hand side is $0$. So $\mathbb E_0e_\ell=0$, $(e_\ell)_m=0$ for $1\le m\le\ell-2$ and $(e_\ell)_{\ell-1}=-(E_{\ell-1})_{\ell-1}$. Hence for $1\le m<n$
$$(E_n)_m=\sum_{\ell\le m}(e_\ell)_m+(e_{m+1})_m=(E_m)_m-(E_m)_m=0 .$$
The bounds for $m\ge n$ follow from $|(e_\ell)_m|\le\operatorname{osc}_{m-1}e_\ell\le C_\delta\delta^{m-1-\ell}$ for $m>\ell$ and $|(e_n)_n|\le2\sup|e_n|\le C_\delta$.

*(S.8).* Let $|u|,|u'|$ be even and $\psi^u_m(\zeta)=\psi(u\zeta_1\dots\zeta_m)$. We compare the equations $\psi=\Phi(\psi)$ with the index $|u|+m$ at $u\zeta$ and with $|u'|+m$ at $u'\zeta$. The numbers $\kappa_j/\kappa_\ell$ for the levels $\ell>|u|$ are the same. *Terms without $\psi$ from the levels $\ell=|u|+i$, $i\ge1$.* In $F_\ell$ occur only the components $\hat p_j,\hat q_j$, $j\ge\ell$, which are at most $C_\delta\delta^{j-\ell}$; if $u$ is replaced by $u'$, they change by at most $C_\delta\delta^{(j-|u|)/2}\delta^{j-\ell}$ by Proposition S.1 (iii) (the components of $\kappa_\ell^{-1/2}s_0a_1$ do not change). So $F_\ell$ changes by at most $C_\delta\delta^{i/2}$, and $e$ changes by at most $C\delta^{4(i-1)}$ (see 8.4). So the $m$th component of $e_{|u|+i}^F$ changes by at most $C_\delta\min(\delta^{i/2},\delta^{m-i})$, and the sum over $i\le m+1$ is at most $C_\delta\delta^{m/4}$ (consider $i\le\frac m2$ and $i>\frac m2$). *The levels $\ell\le|u|$* contribute to $(E_{|u|+m})_{|u|+m}$ at most $C_\delta\sum_{\ell\le|u|}\delta^{|u|+m-1-\ell}\le C_\delta\delta^{m}$. *Coefficients of $\psi$:* those with $\ell>|u|$ depend on $u$ only through $e$, so they change by at most $C_\delta\delta^{m/4}$ in total, and otherwise (S.9) holds. So $h_m=\psi^u_m-\psi^{u'}_m$ satisfies
$$\sup|h_m|\le C_\delta\delta^{m/4}+C\sum_{i\ge0}\delta^{\max(2,|m-i|)}\sup|h_i| .$$
Since $\sum_i\delta^{\max(2,|m-i|)-|m-i|/4}\le C\delta$, we get as in 8.4 $\sup|h_m|\le C_\delta\delta^{m/4}$ for small $\delta$. ∎

## S4. The symmetric operator $X_a$

**Lemma S.4.** Let $\mathcal K$ be a real function on $\{\omega\ne\omega'\}$ with $\mathcal K(\omega,\omega')=\mathcal K(\omega',\omega)$ and (9.1), let $X_n$ be the integral operator with the kernel $\mathcal K\mathbf 1_{\{\ell(\omega,\omega')\le n\}}$ and $s_n=X_n\mathbf 1$. If $\mathbb E_0s_n=0$, $(s_n)_m=0$ for $1\le m<n$ and $|(s_n)_n|\le A$ for all $n\ge1$, then $\|X_n\|\le CA$, and $X_n$ converges in the weak operator topology to an operator $X$ with $X^{\mathsf t}=X$ and, for functions $f,h$ of the first $j$ digits, $j\ge1$,
$$(Xf,\bar h)=\iint_{\ell(\omega,\omega')\le j}\mathcal K(\omega,\omega')f(\omega')h(\omega)\,dPdP-\int fh\,s_j\,dP. \tag{S.10}$$

*Proof.* We follow the proof of Lemma 9.1; now $X_n^{\mathsf t}=X_n$. (9.2) holds. For $l=m=0$ we have $(X_nf_0,h_0)=f_0h_0\,\mathbb E_0s_n=0$. For $l<m$ the first part of $(X_nf_l,h_m)$ is estimated as there. The second parts give $\sum_{l<m}(f_ls_n,h_m)=((\mathbb E_{m-1}f)(s_n)_m,h_m)$, which is $0$ for $m<n$ and at most $CA\delta^{m-n}\|f\|\|h_m\|$ for $m\ge n$ (for $m>n$ by (9.2), with $\delta^{m-1-n}$, which is enough). For $l>m$ use the symmetry. For $l=m\ge1$ the pairs with $\ell(\omega,\omega')\le m$ are treated as there. The pairs with $m<\ell(\omega,\omega')\le n$ lie in one cell $C''$ of level $m$; they contribute $\sum_{C''}f_mh_m|_{C''}\int_{C''}(s_n-s_m)dP$. For $n>m$ we have $\mathbb E_ms_n=0$ and $\mathbb E_ms_m=(s_m)_m$, so this is $-\int f_mh_m(s_m)_mdP$, at most $A\|f_m\|\|h_m\|$. This gives the norm. If $f,h$ depend on the first $j$ digits and $n>j$, the pairs with $j<\ell(\omega,\omega')\le n$ contribute in the same way $\int fh\,\mathbb E_j(s_n-s_j)\,dP=-\int fh\,s_j\,dP$. So $(X_nf,\bar h)$ does not depend on $n>j$, which gives the convergence and (S.10). ∎

Let $\mathcal K_a=-S/D$; it is symmetric. By (S.4) and the bounds after it, $\mathcal K_a$ satisfies (9.1) with $A=C_\delta$, and $s_n=-E_n$. By (S.7) Lemma S.4 applies and gives a bounded operator $X_a$, $X_a^{\mathsf t}=X_a$. Let $X_0=X_s+X_a$. As in 9.2 its commutator $X_0U-UX_0$ is the integral operator with the kernel $-ie^{i(x(\omega)+x(\omega'))/2}k_3(\omega,\omega')$, by (S.3). As $k_3(\omega,\omega')=c(\omega')\cdot1-(c+pq)(\omega)\cdot1+p(\omega)q(\omega')$,
$$\operatorname{rank}(X_0U-UX_0)\le3. \tag{S.11}$$

## S5. The averages of $X_a$

**Proposition S.5.** There is a real number $c_a$ with $W_N^-(X_a)\to\frac{c_a}2I$ and $W_N^+(X_a)\to\frac{c_a}2I$ weakly.

*Proof.* Let $\Sigma_N=W_N^-(X_a)+W_N^+(X_a)$. *It is enough to show that $\Sigma_N\to c_aI$ weakly.* If $W_{N_\nu}^-(X_a)\to Y$ weakly, then $Y$ is a multiplication operator (see 10.3), and $W_N^+(X_a)=W_N^-(X_a)^{\mathsf t}$ because $X_a^{\mathsf t}=X_a$; so $W_{N_\nu}^+(X_a)\to Y^{\mathsf t}=Y$ and $2Y=c_aI$.

*A formula.* From $U^{j+1}X_aU^{-j-1}-U^jX_aU^{-j}=-U^jK_aU^{-j-1}$, $K_a=X_aU-UX_a$, we see that $U^nX_aU^{-n}-X_a$ is, for $n\in\mathbb Z$, the integral operator with the kernel $\mathcal K_a(\omega,\omega')(e^{int}-1)$, $t=x(\omega)-x(\omega')$. So $\Sigma_N-2X_a$ has the kernel $\mathcal K_a(\omega,\omega')(C_N(t)-2)$, $C_N(t)=\frac2N\sum_{n=1}^N\cos nt$. Since $|C_N(t)-2|\le\min(4,N^2t^2)$ and $|\mathcal K_a|\le C_\delta2^\ell$, this kernel is absolutely integrable. We also have $|C_N(t)|\le\frac C{N|t|}$ for $0<|t|\le1$.
Let $f,h$ be real functions of the first $j$ digits, $\varphi=fh$. By (S.10)
$$(\Sigma_Nf,h)=2\iint_{\ell\le j}\mathcal K_af(\omega')h(\omega)-2\int\varphi s_j\,dP+\iint\mathcal K_a(C_N(t)-2)f(\omega')h(\omega)\,dPdP .$$
The pairs with $\ell(\omega,\omega')\le j$ give together $\iint_{\ell\le j}\mathcal K_aC_N(t)f(\omega')h(\omega)\to0$ as $N\to\infty$. For the other pairs $f(\omega')h(\omega)=\varphi(\omega)$. Let $\chi_\ell(\omega)=1$ if $N\varrho_{\ell-1}(\omega)>1$, and $0$ otherwise; it depends on $\omega_1,\dots,\omega_{\ell-1}$, and $\chi_\ell=1$ if and only if $\ell\le n_N(\omega):=\max\{\ell:N\varrho_{\ell-1}(\omega)>1\}$. For large $N$, $n_N>j$ everywhere. Since $\int_{\ell(\omega,\omega')=\ell}\mathcal K_adP(\omega')=s_\ell-s_{\ell-1}$,
$$\iint_{\ell>j}\mathcal K_a(C_N-2)\varphi=\sum_{\ell>j}\mathbb E\Bigl[\varphi\int_{\ell(\omega,\omega')=\ell}\mathcal K_a(C_N(t)-2+2\chi_\ell)dP(\omega')\Bigr]-2\,\mathbb E\bigl[\varphi\,(s_{n_N}-s_j)\bigr].$$
The terms with $s_j$ cancel, and
$$(\Sigma_Nf,h)=\sum_{\ell>j}\mathbb E\Bigl[\varphi\int_{\ell(\omega,\omega')=\ell}\mathcal K_a(C_N(t)-2+2\chi_\ell)dP(\omega')\Bigr]-2\,\mathbb E[\varphi\,s_{n_N}]+o(1). \tag{S.12}$$

*The second term.* $\{n_N=n\}=\{N\varrho_{n-1}>1\ge N\varrho_n\}$ depends on $\omega_1,\dots,\omega_n$, and $\mathbb E_ns_n=(s_n)_n$ by (S.7). So $\mathbb E[\varphi s_{n_N}]=\sum_{n>j}\mathbb E[\varphi\,\mathbf 1_{\{N\varrho_{n-1}>1\ge N\varrho_n\}}(s_n)_n]$, and by (S.6) $(s_n)_n=-(E_n)_n=\mathbb E_ne_{n+1}$.

*The first term.* $\frac2N\sum_{n\le N}\cos nt=\frac{\sin Nt}N\cot\frac t2+\frac{\cos Nt-1}N$, so $|C_N(t)-\frac{2\sin Nt}{Nt}|\le\frac CN$ for $0<|t|\le1$; for $N|t|\le1$ the difference is also at most $CN^2t^2$. If we replace $C_N(t)$ by $\frac{2\sin Nt}{Nt}$, the sum changes by at most $C_\delta\sum_\ell\mathbb E\min(\frac1N,N^2\varrho_{\ell-1}^2)\le C_\delta\frac{\log(N+1)}N$. After this replacement the $\ell$th term is $\mathbb E[\varphi\,\Theta_v(N\varrho_v)]$, $v=\omega_1\dots\omega_{\ell-1}$, where with the notation of 10.2
$$\Theta_v(r)=\mathbb E'\Bigl[\mathbf 1_{\{\zeta_1\ne\zeta_1'\}}\,\frac{-S(v\zeta,v\zeta')}{\kappa_v}\,\frac{\eta(\varrho_v\tau_v)}{\tau_v}\Bigl(\frac{2\sin r\tau_v}{r\tau_v}-2+2\cdot\mathbf 1_{\{r>1\}}\Bigr)\Bigr],\quad\eta(t)=\frac{t/2}{\sin(t/2)},\qquad|\Theta_v(r)|\le C_\delta\min(r,\tfrac1r)$$
(note $\kappa_v2^{-|v|}=\varrho_v$).

*Locality.* Let $v=us$ with even $|u|$. $\kappa_v^{-1}S(v\zeta,v\zeta')$ is, by (S.4), composed of $F_\ell$, $\ell=|v|+1$, and of the values $\psi(v\zeta_1\dots\zeta_i)$, $i\ge0$, with coefficients that do not depend on $u$. So by the estimate of the change of $F_\ell$ in the proof of (S.8) and by (S.8) itself $\Theta_v(r)$ differs from $\Theta_s(r)$ by at most $C_\delta\delta^{|s|/4}\min(r,\frac1r)$, and in the same way $\mathbb E_ne_{n+1}$ at $us$, $n=|us|$, differs from its value at $s$ by at most $C_\delta\delta^{|s|/4}$. ($\tau_v$ does not depend on $u$; $\eta(\varrho_v\tau_v)$ and $e$ change by at most $C\varrho_s^2\le C\delta^{4|s|}$.)

*Renewal theorem.* Now both sums in (S.12) are treated as in 10.2: we replace $v$ by its last $L$ or $L+1$ digits, with an error at most $C_\delta\delta^{L/4}\sup|\varphi|$ uniformly in $N$ (for the second sum note $\sum_n\mathbf 1_{\{n_N=n\}}=1$), and take the mean over these digits. In the second sum the condition $N\varrho_{n-1}>1\ge N\varrho_n$ is a condition on $\log N-S_q$ and on the last digits. The resulting functions of $\log N-S_q$ are bounded, have at most finitely many discontinuities and decay exponentially, or have bounded support; so they are directly Riemann integrable. Hence $(\Sigma_Nf,h)\to c_a\int fh\,dP$ with a real number $c_a$ that does not depend on $f,h$. As $\|\Sigma_N\|\le2\|X_a\|$ and functions of finitely many digits are dense, $\Sigma_N\to c_aI$ weakly. ∎

## S6. End of the proof

By (S.2) and Proposition S.5 $W_N^-(X_0)\to w_-I$ and $W_N^+(X_0)\to w_+I$ weakly with $w_\pm=\frac{c_a}2\mp\frac{ic_s}2$ and $w_--w_+=ic_s\ne0$. Let $X=(X_0-w_+I)/(ic_s)$. Then $W_N^-(X)\to I$, $W_N^+(X)\to0$, and $\operatorname{rank}(XU-UX)=\operatorname{rank}(X_0U-UX_0)\le3$ by (S.11). By Bessonov's theorem the rank is not smaller than three. For $r>3$ add a Hilbert–Schmidt operator as in Remark 6.2 of the main file. ∎

## S7. Numerical check

`code_A/check_rank3.py`, output `check_rank3.txt` (evidence only): trees of depth $n=2,4,6,8$ with $(\lambda,\lambda_0,\lambda_1)=(0.05,0.004,0.0013)$ and $n=4,6$ with $(0.06,0.03,0.0004)$. The Newton iteration for $p$ and the fixed point iteration for $\psi$ converge; the components $(E_n)_m$, $m<n$, vanish up to rounding and $(E_n)_n\approx0.27$; $\max|\psi|\approx0.27$; the norm of $X_0$ is $1.11$, $1.24$, $1.29$ for $n=4,6,8$; $k_3$ has exactly three singular values different from zero.

## S8. Consequences for the main file

* In Theorem B "a number $q\in\{3,4,5\}$ such that for every integer $r\ge q$" can be replaced by "for every integer $r\ge3$", and this is optimal.
* The picture for singular $U_1,U_2$ and $K=XU_1-U_2X$ is now complete as far as the rank is concerned. $\operatorname{rank}K=1$: both averaged wave operators exist and coincide (Kapustin). $\operatorname{rank}K=2$: they need not exist (Kapustin), but the averages are asymptotically equal (Bessonov). For every rank $r\ge3$: exactly one of them can exist (earlier pass, Part B of the sheet), and both can exist and be different (Theorem B₃).

| # | Claim | Tag |
|---|---|---|
| S1 | Theorem B₃ for rank three | [proved], S1–S6 |
| S2 | every $r\ge3$ | [proved], S6 with Remark 6.2 of the main file |
| S3 | $r\le2$ impossible | known (Bessonov 2012, Theorem 1) |
| S4 | the construction on finite trees | [numerical], S7 |

*Literature.* In addition to Section 13 of the main file the index of the World Research State (12,195 titles and 17,678 answers) was searched on 22 December 2026, 05:57 PT, for averaged wave operators, almost intertwining operators, Kapustin and singular unitary operators: no hit. Verdict for Theorem B₃: NEW AS FAR AS WE CAN TELL.

## S9. The steps an auditor should attack hardest

1. Lemma S.2 for even $\ell$, where $\hat g_\ell$ and $\hat h_\ell$ are of the order $\delta^{-1}$.
2. The linearization $\mathsf M_0$: the factor $1-4\sigma_m\theta_m=-1$.
3. (S.4): the cancellation of the terms with $P_{\ell-1}$.
4. Proposition S.3: that (S.6) is a fixed point equation for all $\psi_m$ at once ($\Phi_m$ contains also $\psi_i$ with $i>m$, with small coefficients), and the telescoping in (S.7).
5. Proposition S.5: the cancellation of the terms with $s_j$ and the use of the stopping time $n_N$.

## S10. Proposed text for the sheet (results of this pass, main file and supplement)

```latex
\medskip\noindent\textbf{C. For which spectral measures does the conjecture hold, and can the
past and the future differ?}
For a finite measure $\mu\ne0$ on $\mathbb T$ let $U$ be the multiplication by $z$ on $L^2(\mu)$ and
\[
W_N^-(X)=\frac1N\sum_{n=1}^NU^nXU^{-n},\qquad W_N^+(X)=\frac1N\sum_{n=1}^NU^{-n}XU^n .
\]
\textbf{Criterion.} The following are equivalent:
(a)~$W_N^-(X)-W_N^+(X)\to0$ weakly for every bounded $X$ on $L^2(\mu)$;
(b)~the same for all bounded $X$ with $\operatorname{rank}(XU-UX)\le5$;
(c)~$\mu(B(x,2r))/\mu(B(x,r))\to1$ in $\mu$-measure as $r\to0$.
For two unitary operators $U_1,U_2$ the same holds with the common part of their spectral
types in place of $\mu$. There are singular measures without atoms with (c), for example the law of
$2\pi\sum_j\xi_j2^{-j}$ with independent $\xi_j\in\{0,1\}$, $P(\xi_j=1)\to0$,
$\sum_jP(\xi_j=1)=\infty$. A singular measure with $\liminf_{r\to0}\log\mu(B(x,r))/\log r>0$ on
a set of positive measure violates (c). So the answer to question~(a) below is negative, and for
finite rank the exceptional operators $U$ are exactly those with~(c).

\textbf{Two different averaged wave operators.} There is a singular probability measure $\mu$ on
$\mathbb T$ without atoms such that for every $r\ge3$ there is a bounded $X$ on $L^2(\mu)$ with
$\operatorname{rank}(XU-UX)=r$ and
\[
W_N^-(X)\to I,\qquad W_N^+(X)\to0\qquad\text{weakly as }N\to\infty .
\]
For $r\le2$ this is impossible, by Bessonov's theorem.

\emph{Open.} The smallest rank of an example (it is $3$, $4$ or $5$ for each singular measure
that violates (c)); testing conditions for commutators of rank $r\ge2$.
```
