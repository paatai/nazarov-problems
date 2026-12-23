Curated by Paata Ivanisvili

# N058 for s > 1, part 3: all odd kernels, all positive pairs (target `square-function-sio-direct`, constructor A)

Continues `constructor_A2.md` (md5 266623ee0c39c1dd0711210fda02c67c, frozen; called [A2]) and `constructor_A.md` ([A]). Notation as there: $p=|x-y|$, $q=|x-z|$, $r=|y-z|$, $\theta$ the angle at $x$, $\omega_y=\frac{y-x}{|y-x|}$, $t_i=2^{-i}$, $S=S^{d-1}$. Times: Section 8.

**Status.** PROVED here (new, not yet audited), using Theorem A′ and Lemma 7.2 of [A2]: for every *positive* pair $(s,d)$ with $s>1$ (definition in Section 1) the square function bounds **all** singular integrals with odd kernels, and so does the Riesz transform. So the two implications asked for in the source,
$$\text{(iii)}\Rightarrow\text{(ii)},\qquad\text{(ii)}\Rightarrow\text{(i)},$$
have proofs without the energies (iv), without planes and without compactness for all positive pairs. By `targets/riesz-null-forms-integer/AUDIT.md` (verified) these are, among others, **all $1<s\le13$ in every dimension, all $s\in(1,d)$ if $d\le50$, and all $s\ge d-3$**. Together with [A] ($0<s\le1$) this answers the question of the source for these pairs. It removes both restrictions of Theorem G and Corollary H of [A2]: the restriction on the radial behaviour of the kernels ([A2], 8.8(1)) and, for positive pairs, the restriction to good pairs (8.8(2)).
Not covered: pairs that are not positive, or not known to be. By Theorem 6 of the same folder no pair with $s\ge62$, $d-s\ge36$ is positive.

**The new point.** In [A2], 8.5, only the average at the *finer* scale was moved to the coarser one; this left terms that are linear in averages with cancellation (the terms $II_k$), and for kernels that are not homogeneous these were not controlled. Here *both* averages are moved to a common scale. Every term is then either quadratic in averages with cancellation, or a form at one scale; and the forms at one scale vanish on fractional planes **together with the derivative in the dimension** ($\Phi_0=\Phi_1=0$), for every pair of profiles. So Theorem A′ applies at every scale separately, and no relation between the profiles at different scales is needed. Lemma D of [A2] is not needed any more.

## 1. Statements

$\mathcal K(s,M)$ is the class of odd $K\in C^M(\mathbb R^d\setminus\{0\})$ with $|\partial^\alpha K(u)|\le|u|^{-s-|\alpha|}$ for $|\alpha|\le M$. $\mathsf K(u)=u|u|^{-s-1}$, $R^s_\delta\nu=T_{\mathsf K,\delta}\nu$. For a finite measure $\nu$ with growth $\Lambda$ and $\delta>0$ let
$$\mathcal Q_\delta=\int|R^s_\delta\nu|^2d\nu+\Lambda^2\nu(\mathbb R^d).$$

**Positive pairs** (definition of `targets/riesz-null-forms-integer/blind_statements_A.md`). $(s,d)$, $1<s<d$, is *positive* if there is a continuous function $B(x;y,z)=B(P,Q,R)$ of triples of distinct points, symmetric in $y,z$, such that, with $\mathfrak m\le\mathfrak M$ the smallest and the largest of $p,q,r$:
* (A1) $\operatorname{Sym}B=c_B\operatorname{Sym}[\mathsf K(x-y)\cdot\mathsf K(x-z)]$, $c_B>0$; (A2) $|B|\le C\mathfrak M^{-s-1}\mathfrak m^{1-s}$;
* (A3) there are continuous bounded even functions $b_l$ with $\iint B(x;y,z)\rho(y)\rho(z)dydz=\sum_{l,m}\int b_l(\tau)\big|\int|y-x|^{-s-i\tau}Y_{lm}(\omega_y)\rho(y)dy\big|^2d\tau$ (absolutely convergent) for all $x$ and all bounded real $\rho$ with compact support, and $b_l(\tau)\ge c_l\tau^2(1+|\tau|)^{-N_l}$ for all $l$, $b_1(\tau)\ge c_1(1+|\tau|)^{-N_1}$, with $c_l,N_l>0$.

*No uniformity in $l$ is assumed.* Good pairs that are not exceptional are positive, with the kernel $B^R$ of `targets/riesz-square-function/constructor_A.md`, Theorem 2.

> **Theorem I.** Let $1<s<d$ and let $(s,d)$ be positive. There are $M=M(s,d)$ and $C$ (depending on $s,d$ and in (b) on $\varphi$) such that for every finite measure $\nu$ with growth $\Lambda$, every $\delta>0$ and every $K\in\mathcal K(s,M)$:
> (a) $\displaystyle\int|T_{K,\delta}\nu|^2d\nu\le C\Big(\int|R^s_\delta\nu|^2d\nu+\Lambda^2\nu(\mathbb R^d)\Big)$;
> (b) $\displaystyle\int|T_{K,\delta}\nu|^2d\nu\le C\Big(\int S_\nu^2\,d\nu+\Lambda^2\nu(\mathbb R^d)\Big)$.

> **Corollary J.** Let $(s,d)$ be positive, $1<s<d$, and let $\mu$ be a locally finite measure without atoms.
> (1) If $\mathcal S_\mu$ is bounded on $L^2(\mu)$ with norm $N$, then $\int_Q|T_{K,\delta}(\mathbf 1_Q\mu)|^2d\mu\le CN^2\mu(Q)$ for all cubes $Q$, $\delta>0$, $K\in\mathcal K(s,M)$, and every $T_K$ is bounded on $L^2(\mu)$ with norm $\le CN$. So (iii)⇒(i), in particular (iii)⇒(ii).
> (2) The same holds with $R^s_\mu$ in place of $\mathcal S_\mu$. So the boundedness of one operator in (ii), the Riesz transform, implies (i); in particular (ii)⇒(i).

*Proof of the corollary from Theorem I.* As for Corollary H of [A2]: growth $\Lambda\le CN$ by [A], Section 2 (for (2) with $R^s_\delta$ in place of $\mathcal S_\mu$); Theorem I for $\nu=\mathbf 1_Q\mu$; then the $T1$ theorem for measures with growth ([A], Section 12 with erratum F6). $\square$

---

## 2. A positive form with uniform constants

> **Lemma 1.** Let $(s,d)$ be positive. There is a kernel $B$ with (A1) with $c_B=1$, (A2), (A3), and with constants $c>0$, $N_0$ such that for all $l$, $\tau$
> $$b_l(\tau)\ge c(1+l)^{-N_0}\min(\tau^2,|\tau|^{-N_0})\ (l\ne1),\qquad b_1(\tau)\ge c\min(1,|\tau|^{-N_0}).$$

*Proof.* Let $B$ be a kernel as in the definition, divided by $c_B$, and let $B^R$ be the kernel of `riesz-square-function`, Theorem 2, divided by its constant $2(s-1)$. $B^R$ exists for every $1<s<d$; it has (A1) with constant $1$, (A2), and the representation in (A3) with continuous bounded even $b^R_l(\tau)=c\,\tau\operatorname{Im}k_l(\tau)$, $c>0$, which may be negative somewhere if $(s,d)$ is not good. But:
(α) by [A2], Lemma 4.3 (valid for all $1<s<d$), there is $L_0\ge2$ with $b^R_l(\tau)\ge c(1+l+|\tau|)^{-(d+3-s)}\tau^2$ for $l\ge L_0$ and all $\tau$;
(β) for every fixed $l$, $b^R_l(\tau)|\tau|^{d+1-s}$ has a positive limit as $|\tau|\to\infty$: with $\zeta=\frac{l+i\tau}2$, Stirling's formula as in the proof of Lemma 4.3 gives $|k_l(\tau)|\sim|\frac\tau2|^{-(d+1-s)}$ and $\operatorname{Im}\log k_l(\tau)=\frac{(d+1-s)(s+1)}{2\tau}+O(\tau^{-2})$, $\tau\to+\infty$. So there are $T_0$ and $c>0$ with $b_l^R(\tau)\ge c|\tau|^{-(d+1-s)}$ for $l<L_0$, $|\tau|\ge T_0$;
(γ) on the remaining set $\{l<L_0,|\tau|\le T_0\}$: $|b^R_l(\tau)|\le C\tau^2$ for $l\ne1$, because $k_l$ is smooth near $[-T_0,T_0]$ and real at $0$; and $|b^R_1|\le C$.
Let $B^\vartheta=\vartheta B^R+(1-\vartheta)B$, $0<\vartheta<1$. (A1) with constant $1$, (A2) and the representation hold for $B^\vartheta$, with $b^\vartheta_l=\vartheta b_l^R+(1-\vartheta)b_l$. Outside the set in (γ), $b^\vartheta_l\ge\vartheta b^R_l$ and (α), (β) give the claim. On this set, which involves finitely many $l$, $b_l\ge c'\tau^2$ for $l\ne1$ and $b_1\ge c'$ with $c'>0$; so $b^\vartheta_l\ge\frac{c'}4\tau^2$ and $b_1^\vartheta\ge\frac{c'}4$ if $\vartheta$ is small. $\square$

Let $\mathcal U_{l,i}(x)=\sup_\eta\big|\big(\int t_i^{-s}\eta(\frac p{t_i})Y_{lm}(\omega_y)d\nu(y)\big)_m\big|$, the supremum over $\eta\in C_c^{N}((\frac1{16},16))$ with $\|\eta\|_{C^N}\le1$ and $\int_0^\infty\eta(\rho)\rho^{s-1}d\rho=0$, as in [A2], 4.1. By growth $\mathcal U_{l,i}\le C(1+l)^C\Lambda$.

> **Lemma 2.** Let $(s,d)$ be positive. There are $N$, $N_1$ depending on $s,d$ with $\displaystyle\sum_{i:\,t_i\ge16\delta}\int\mathcal U_{l,i}^2\,d\nu\le C(1+l)^{N_1}\mathcal Q_\delta$ for all $l$, $\delta$, $\nu$.

*Proof.* Let $B$ be as in Lemma 1, $Q_{x,\delta}=\iint_{p,q>\delta}B(x;y,z)d\nu(y)d\nu(z)$; by (A2) and growth the integral converges absolutely.
*(i) $\int Q_{x,\delta}d\nu(x)\le\int|R^s_\delta\nu|^2d\nu+C\Lambda^2\nu(\mathbb R^d)$.* On $U=\{p,q,r>\delta\}$, which is symmetric, $\iiint_UB\,d\nu^3=\frac13\iiint_U\operatorname{Sym}B=\iiint_U\mathsf K(x-y)\cdot\mathsf K(x-z)d\nu^3$ by (A1). On $E=\{p,q>\delta\ge r\}$ we have $\frac12\le\frac pq\le2$, $|B|\le Cp^{-s-1}r^{1-s}$, and $\int_{r\le\delta}r^{1-s}d\nu(z)\le C\Lambda\delta$, $\int_{p>\delta}p^{-s-1}d\nu(y)\le C\Lambda\delta^{-1}$; similarly $\iiint_Ep^{-s}q^{-s}\le C\Lambda^2\nu(\mathbb R^d)$.
*(ii) With $A_{lm}(\tau)=\int_{p>\delta}p^{-s-i\tau}Y_{lm}(\omega_y)d\nu(y)$: $\sum_{l,m}\int b_l|A_{lm}|^2d\tau\le Q_{x,\delta}$ for every $x$.* Restrict $\nu$ to $\{\delta<p<\varrho\}$ and convolve with a mollifier $\phi_\epsilon$, $\epsilon<\frac\delta2$. For the resulting bounded function with compact support (A3) holds. As $\epsilon\to0$ the left side of (A3) converges to $\iint_{\delta<p,q<\varrho}B\,d\nu d\nu$: $B$ is continuous off the diagonal, the diagonal is a null set, and $|B|\le C(\delta)(1+r^{1-s})$, where the averages of $r^{1-s}$ over $\epsilon$-balls are $\le Cr^{1-s}$, which is integrable. On the right side the integrals over $\rho$ converge for every $\tau$, all $b_l$ are $\ge0$, and Fatou's lemma applies. Then let $\varrho\to\infty$ in the same way.
*(iii)* By Lemma 1, $\int\sum_m\int w(\tau)|A_{lm}|^2d\tau d\nu\le C(1+l)^{N_0}\mathcal Q_\delta$, $w(\tau)=\min(\tau^2,|\tau|^{-N_0})$. From this the lemma follows as Lemma 6.1 of [A]: for $t_i\ge16\delta$, $t_i^{-s}\eta(\frac p{t_i})=p^{-s}E(\log p-\log t_i)$ with $E(w)=e^{sw}\eta(e^w)$, $\int E=\int\eta\rho^{s-1}d\rho=0$; use Plancherel, and Fourier series for the supremum. $\square$

## 3. One scale, with a profile that depends on the scale

$\mathcal S(a,b)$ is the class of smooth forms at one scale of [A2], 7.1: $F=f(p,q,\cos\theta)$, $f$ supported in $(a,b)^2\times[-1,1]$; $f$ of class $C^{N'}$ suffices, and symmetry in $y,z$ is no restriction (replace $F$ by the mean of $F(x;y,z)$ and $F(x;z,y)$; this changes neither $\iiint F\,d\nu^3$ nor $\Phi_0,\Phi_1$). $\Phi_0(F)=\int F\,\mathrm{Area}^{s-3}dPdQdR$, $\Phi_1(F)=\int F\log(\mathrm{Area})\,\mathrm{Area}^{s-3}dPdQdR$.

> **Proposition 3.** Let $s>1$ and let $(s,d)$ be positive. Given $0<a<b$ there are $N'$ and $C$ such that the following holds. For $t>0$ let $F^{(t)}\in\mathcal S(a,b)$ at one of the vertices, with $\|f^{(t)}\|_{C^{N'}}\le1$, measurable in $t$, and $\Phi_0(F^{(t)})=\Phi_1(F^{(t)})=0$ **for every $t$**. Let $F_t(x;y,z)=t^{-2s}F^{(t)}(\frac xt;\frac yt,\frac zt)$. Then for all $\delta>0$
> $$\int_\delta^\infty\Big|\iiint F_t\,d\nu^3\Big|\frac{dt}t\le C\,\mathcal Q_\delta .$$

*Proof.* Theorem A′ of [A2], applied to $F^{(t)}$ for each $t$ (it is linear with bounds that depend only on $a,b,s$), gives $F_t=\sum_v((E+s)^2-L_v^2)G_{v,t}$ with $G_{v,t}$ in the class $\mathcal G_v$ at the scale $t$, with constants independent of $t$. By Lemma 7.2 of [A2] at the three vertices, with $t\in[t_j,2t_j)$ and any $A$,
$$\Big|\iiint F_td\nu^3\Big|\le C_A\sum_l(1+l)^{-A}\sum_{i,i'}e^{-\kappa'(|i-j|+|i'-j|)}\int\mathcal U_{l,i}\,\mathcal U_{l,i'}d\nu\le C_A\sum_l(1+l)^{-A}\sum_ie^{-\kappa'|i-j|}\int\mathcal U_{l,i}^2d\nu .$$
Sum over $j$ with $2t_j\ge\delta$. For $t_i\ge16\delta$ use Lemma 2 with $A\ge N_1+2$; for $t_i<16\delta$ use $\mathcal U_{l,i}\le C(1+l)^C\Lambda$ and $\sum_{t_i<16\delta}\sum_{2t_j\ge\delta}e^{-\kappa'|i-j|}\le C$. $\square$

## 4. Two scales

Let $n$ be odd and $Y_1,\dots,Y_{D}$, $D=D_n$, an orthonormal basis of the real spherical harmonics of degree $n$. For a function $a$ on $(0,\infty)$ with support in $[\frac12,2]$ put $a^m(v)=a(|v|)Y_m(\frac v{|v|})$, and for $t>0$
$$T^m_{a,t}\nu(x)=\int t^{-s}a^m\Big(\frac{x-y}t\Big)d\nu(y),\qquad\mathcal E_{a,b}(t,t')=\sum_{m=1}^{D}\int T^m_{a,t}\nu\;T^m_{b,t'}\nu\;d\nu .$$

> **Proposition 4.** Let $s>1$ and let $(s,d)$ be positive. There are $M_1$, $N_*$, $C$ such that for all odd $n$, $\mu\ge0$, $\delta>0$ and all families $a_t,b_t$ ($t>0$, measurable in $t$) of functions with support in $[\frac12,2]$ and $\|a_t\|_{C^{M_1}},\|b_t\|_{C^{M_1}}\le1$
> $$\int_{\delta e^\mu}^\infty\big|\mathcal E_{a_t,b_t}(t,te^{-\mu})\big|\frac{dt}t\le C(1+n)^{N_*}(1+\mu)^2e^{-\mu}\,\mathcal Q_\delta .$$

(The profiles at different scales are unrelated.) *Proof.* All constants $C_n$ below are $\le C(1+n)^{C}$. We write $t'=te^{-\mu}$ and
$$u=\frac{x-y}t,\qquad u'=\frac{z-x}{t'} .$$

**Step 1: $\mu\le\log8$.** $\sum_mY_m(\omega)Y_m(\omega')=c_dD_nP_n(\omega\cdot\omega')$, so $\mathcal E_{a_t,b_t}(t,t')=\iiint F_td\nu^3$ with $F^{(t)}=c_dD_n\,e^{s\mu}a_t(p)b_t(e^\mu q)P_n(\cos\theta)\in\mathcal S(\frac1{20},3)$ at $x$. In polar coordinates at $x$, $\mathrm{Area}^{s-3}dPdQdR=c(pq)^{s-1}\sin^{s-2}\theta\,dp\,dq\,d\theta$ and $\mathrm{Area}=\frac12pq\sin\theta$ are even in $\cos\theta$, and $F^{(t)}$ is odd in $\cos\theta$. So $\Phi_0(F^{(t)})=\Phi_1(F^{(t)})=0$, and Proposition 3 applies.

**Step 2: antisymmetry and Taylor's formula.** Let $\mu>\log8$. Since $b^m$ is odd,
$\mathcal E_{a,b}(t,t')=-\sum_m\iiint(tt')^{-s}a^m(u)b^m(u')d\nu^3$; exchanging the names of $x$ and $z$, $\mathcal E_{a,b}(t,t')=\sum_m\iiint(tt')^{-s}a^m(\frac{z-y}t)\,b^m(u')d\nu^3$, and $\frac{z-y}t=u+e^{-\mu}u'$. Hence
$$\mathcal E_{a,b}(t,t')=\frac12\sum_m\iiint(tt')^{-s}\big[a^m(u+e^{-\mu}u')-a^m(u)\big]b^m(u')\,d\nu^3=\frac12\sum_{k=1}^{K_0}\frac{e^{-k\mu}}{k!}\iiint\mathcal T_kd\nu^3+\frac12\iiint\mathcal R\,d\nu^3,$$
$$\mathcal T_k=\mathcal T_k[a,b;t,t']=(tt')^{-s}\sum_m\big[(u'\cdot\nabla)^ka^m\big](u)\,b^m(u'),$$
and $\mathcal R$ is the remainder of Taylor's formula of order $K_0$; $K_0$ is fixed in Step 6.

**Step 3: $\Phi_0$ and $\Phi_1$ vanish on all these forms.** *For all $a,b\in C^{K_0+1}$ with support in $[\frac12,2]$, all $1\le k\le K_0$ and all $t,t'>0$: $\Phi_0(\mathcal T_k[a,b;t,t'])=\Phi_1(\mathcal T_k[a,b;t,t'])=0$. For $\mu>\log8$ also $\Phi_0(\mathcal R)=\Phi_1(\mathcal R)=0$.*
Proof. $\mathcal T_k$ is a form at $x$ (it is rotation invariant). In polar coordinates at $x$ substitute $p=t\tilde p$, $q=t'\tilde q$; with $\log\mathrm{Area}=\log t+\log t'+\log(\tfrac12\tilde p\tilde q\sin\theta)$ this gives
$$\Phi_0(\mathcal T_k[a,b;t,t'])=c_k,\qquad\Phi_1(\mathcal T_k[a,b;t,t'])=\tilde c_k+(\log t+\log t')c_k,$$
where $c_k,\tilde c_k$ depend on $a,b,k$ but not on $t,t'$. Let $t=1$, $t'=e^{-\mu}$. The form $(tt')^{-s}\sum_ma^m(u)b^m(u')$ is odd in $\cos\theta_x$, so $\Phi_0$ and $\Phi_1$ vanish on it. $\Phi_0$ and $\Phi_1$ do not change if the vertices are relabelled, because $\mathrm{Area}$ and $dPdQdR$ are symmetric; so they also vanish on $(tt')^{-s}\sum_ma^m(u+e^{-\mu}u')b^m(u')$. (All integrals converge absolutely, since $s>1$.) Therefore, for all $\mu>\log8$ and $j=0,1$,
$$\sum_{k=1}^{K_0}\frac{e^{-k\mu}}{k!}\Phi_j(\mathcal T_k)+\Phi_j(\mathcal R)=0,\qquad|\Phi_0(\mathcal R)|+|\Phi_1(\mathcal R)|\le C_{a,b}(1+\mu)e^{-(K_0+1)\mu},$$
because $|\mathcal R|\le C_{a,b}e^{-(K_0+1)\mu}(tt')^{-s}$, with support in $\{\frac14\le p\le3,\ \frac12t'\le q\le2t'\}$. For $j=0$: $\sum_{k\le K_0}c_k\frac{e^{-k\mu}}{k!}=O((1+\mu)e^{-(K_0+1)\mu})$ as $\mu\to\infty$; hence $c_k=0$ for all $k\le K_0$. For $j=1$, now with $c_k=0$, the same argument gives $\tilde c_k=0$. Then $\Phi_j(\mathcal R)=0$. $\square$

**Step 4: both averages at one scale.** Integrating $\mathcal T_k$ over $y$ and $z$ we get
$$\iint\mathcal T_k[a,b;t,t']d\nu(y)d\nu(z)=\big\langle A_t[a],M_{t'}[b]\big\rangle(x):=\sum_m\Big\langle\int t^{-s}(\nabla^ka^m)\Big(\frac{x-y}t\Big)d\nu(y),\int t'^{-s}\big(v^{\otimes k}b^m(v)\big)\Big|_{v=\frac{z-x}{t'}}d\nu(z)\Big\rangle .$$
Here $A_\tau[a]$ and $M_\tau[b]$ make sense for all $\tau>0$, with a fixed profile. Since $\tau\partial_\tau[\tau^{-s}g(\frac v\tau)]=\tau^{-s}(-sg-v\cdot\nabla g)(\frac v\tau)$ and $v\cdot\nabla(\nabla^ka^m)=\nabla^k(v\cdot\nabla a^m)-k\nabla^ka^m$,
$$\tau\partial_\tau A_\tau[a]=A_\tau[a^\sharp],\quad a^\sharp=(k-s)a-\rho a'(\rho);\qquad\tau\partial_\tau M_\tau[b]=M_\tau[b^\flat],\quad b^\flat=-(k+s)b-\rho b'(\rho). \tag{4.1}$$
So, for every $x$,
$$\big\langle A_t[a],M_{t'}[b]\big\rangle=\underbrace{\big\langle A_{t'}[a],M_{t'}[b]\big\rangle}_{\mathrm I}+\int_{t'}^t\underbrace{\big\langle A_\tau[a^\sharp],M_\tau[b]\big\rangle}_{\mathrm{II}}\frac{d\tau}\tau-\int_{t'}^t\int_{t'}^\tau\underbrace{\big\langle A_\tau[a^\sharp],M_\sigma[b^\flat]\big\rangle}_{\mathrm{III}}\frac{d\sigma}\sigma\frac{d\tau}\tau . \tag{4.2}$$
(First move $A$ from $t$ to $t'$; in $\langle A_\tau[a^\sharp],M_{t'}[b]\rangle$ then move $M$ from $t'$ to $\tau$.)

**Step 5: the three terms.** Put $a=a_t$, $b=b_t$, multiply by $\frac{dt}t$ and integrate over $t\ge\delta e^\mu$; all scales $t',\sigma,\tau$ that occur are $\ge\delta$.
*I and II.* After integration in $x$ these are $\iiint\mathcal T_k[a_t,b_t;t',t']d\nu^3$ and $\iiint\mathcal T_k[a_t^\sharp,b_t;\tau,\tau]d\nu^3$: forms at one scale, in $\mathcal S(\frac13,3)$ at $x$, with $C^{N'}$ norms $\le C_n$, on which $\Phi_0$ and $\Phi_1$ vanish for every $t$ by Step 3. For I use Proposition 3 with the variable $t'=te^{-\mu}\ge\delta$; for II, for every fixed $\lambda\in(0,\mu)$, with the variable $\tau=te^{-\lambda}\ge\delta$. The contributions are $\le C_n\mathcal Q_\delta$ and $\le C_n\mu\,\mathcal Q_\delta$. (That $\mathcal T_k$ is smooth in $(p,q,\cos\theta)$: see (4.3).)
*III.* The components of $\nabla^ka^m$ and of $v^{\otimes k}b^m$ are finite sums of terms $g(|v|)Y_{lj}(\frac v{|v|})$, $l\le n+k$. By (4.1) the corresponding components of the profiles of $A_\tau[a^\sharp]$, $M_\sigma[b^\flat]$ are $-sg-\rho g'$, and $\int_0^\infty(-sg-\rho g')\rho^{s-1}d\rho=-\int_0^\infty(\rho^sg)'d\rho=0$. So $|A_\tau[a_t^\sharp](x)|\le C_n\sum_{l\le n+k}\mathcal U_{l,i}(x)$ for $\tau\in[t_i,2t_i)$, and similarly for $M_\sigma[b_t^\flat]$. With $\tau=te^{-\lambda}$, $\sigma=te^{-\lambda'}$, $0<\lambda<\lambda'<\mu$, and $|\mathrm{III}|\le\frac12(|A_\tau|^2+|M_\sigma|^2)$, the contribution is at most $C_n\mu^2\sum_{l\le n+k}\sum_{i:\,2t_i\ge\delta}\int\mathcal U_{l,i}^2d\nu\le C_n\mu^2\mathcal Q_\delta$ by Lemma 2 (and $\mathcal U_{l,i}\le C(1+l)^C\Lambda$ for the boundedly many $i$ with $\frac\delta2\le t_i<16\delta$).
Hence $\int_{\delta e^\mu}^\infty\big|\iiint\mathcal T_k[a_t,b_t;t,t']d\nu^3\big|\frac{dt}t\le C_n(1+\mu)^2\mathcal Q_\delta$ for $1\le k\le K_0$. In Step 2 this is multiplied by $e^{-k\mu}\le e^{-\mu}$.

**Step 6: the remainder.** With $X=|u|^2$, $Y=|u'|^2$, $Z=u\cdot u'$ and $w^2=|u+\varsigma u'|^2=X+2\varsigma Z+\varsigma^2Y$
$$\sum_ma^m(u+\varsigma u')b^m(u')=c_dD_n\,a(w)\,b(\sqrt Y)\,P_n\Big(\frac{Z+\varsigma Y}{w\sqrt Y}\Big)=:G(\varsigma;X,Y,Z), \tag{4.3}$$
a function of class $C^{M_1}$ in all variables with norms $\le C_n$ (for $|\varsigma|\le\frac18$, $\frac14\le Y\le4$). $\mathcal T_k=(tt')^{-s}\partial_\varsigma^kG(0;X,Y,Z)$, and $\mathcal R=(tt')^{-s}\frac{e^{-(K_0+1)\mu}}{K_0!}\int_0^1(1-\kappa)^{K_0}\partial_\varsigma^{K_0+1}G(\kappa e^{-\mu};X,Y,Z)d\kappa$. On the support of $\mathcal R$, $|y-x|$ and $|y-z|$ are in $[\frac t4,3t]$. Consider $\mathcal R$ as a form at the vertex $y$: with $p=|y-x|$, $r=|y-z|$ and the angle $\theta_y$ at $y$
$$X=\frac{p^2}{t^2},\qquad Y=e^{2\mu}\,\frac{p^2+r^2-2pr\cos\theta_y}{t^2},\qquad Z=e^\mu\,\frac{pr\cos\theta_y-p^2}{t^2} .$$
So $\mathcal R=t^{-2s}f_{\mu,t}(\frac pt,\frac rt,\cos\theta_y)$ with $\|f_{\mu,t}\|_{C^{N'}}\le C_n\,e^{s\mu}e^{-(K_0+1)\mu}e^{2N'\mu}$, $N'$ from Proposition 3 with $(a,b)=(\frac15,4)$. By Step 3 and Proposition 3, $\int_{\delta e^\mu}^\infty|\iiint\mathcal R\,d\nu^3|\frac{dt}t\le C_ne^{(s+2N'-K_0-1)\mu}\mathcal Q_\delta$. Let $K_0=\lceil s\rceil+2N'$ and $M_1=2K_0+N'+N+d$, say. This proves Proposition 4. $\square$

*Remark.* The absolute value inside the integral over $t$ shows what has been gained: no cancellation between different scales is used. For $k$ even Step 3 is trivial, since $\mathcal T_k$ is then odd in $\cos\theta$. For $k=n=1$ it says: with $W(s)=\int_{-1}^1(1-c^2)^{\frac{s-3}2}dc$ one has $\int_{-1}^1c^2(1-c^2)^{\frac{s-3}2}dc=\frac{W(s)}s$ (this is $c_1=0$) and $W'(s)-s\frac d{ds}\frac{W(s)}s=\frac{W(s)}s$ (this is $\tilde c_1=0$); the profiles $a$, $b$ enter only through the factor $\int a\rho^{s-2}d\rho\int b\rho^sd\rho$. In general $\Phi_1=\partial_s\Phi_0$ for a fixed form, and $c_k=0$ for all $s>1$. Step 3 was also checked numerically for unrelated profiles $a$, $b$, $n=1,3,5$, $k\le5$ and five pairs $(s,d)$ (`code_A3/check_phi0_phi1.py`; no proof depends on it). For integer $s$, $c_k=0$ says that $\int_V(u'\cdot\nabla)^ka^m\,d\mathcal H^s=0$ for $u'$ in the $s$-plane $V$.

## 5. Proof of Theorem I

**(a).** Fix $\chi\in C_c^\infty((\frac12,2))$, $\chi\ge0$, $\int\chi(\rho)\frac{d\rho}\rho=1$, and $K^{(\delta)}(u)=\int_\delta^\infty K(u)\chi(\frac{|u|}t)\frac{dt}t$. It is $K(u)$ for $|u|\ge2\delta$, $0$ for $|u|\le\frac\delta2$, and $|K^{(\delta)}|\le|K|$; so $|T_{K,\delta}\nu-T_{K^{(\delta)}}\nu|\le C\Lambda$. Expand $K(\rho\omega)=\sum_{n\text{ odd}}\sum_m\rho^{-s}\psi_{nm}(\rho)Y_{nm}(\omega)$ (only odd $n$, since $K$ is odd). Integration by parts on the sphere gives $|(\rho\partial_\rho)^j\psi_{nm}|\le C_A(1+n)^{-A}$ for $j\le M_1$, if $M=M(M_1,A)$. Fix $n$ and $m_0$, let $\psi=\psi_{nm_0}$ and $a_t(\rho)=\rho^{-s}\psi(t\rho)\chi(\rho)$. Then $\|a_t\|_{C^{M_1}}\le C_A(1+n)^{-A}$ and
$$\rho^{-s}\psi(\rho)\Big(\int_\delta^\infty\chi(\tfrac\rho t)\tfrac{dt}t\Big)Y_m(\omega)=\int_\delta^\infty t^{-s}a_t^m\Big(\frac{\rho\omega}t\Big)\frac{dt}t\qquad\text{for every }m=1,\dots,D_n .$$
We add the squares over *all* $m$, with the same $\psi$:
$$\int|T_{K^{(\delta)}_{nm_0}}\nu|^2d\nu\le\sum_{m=1}^{D_n}\int\Big|\int_\delta^\infty T^m_{a_t,t}\nu\frac{dt}t\Big|^2d\nu=2\int_0^\infty\int_{\delta e^\mu}^\infty\mathcal E_{a_t,\,a_{te^{-\mu}}}(t,te^{-\mu})\frac{dt}t\,d\mu\le C_A(1+n)^{N_*-2A}\mathcal Q_\delta$$
by Proposition 4 with $b_t=a_{te^{-\mu}}$. (Fubini: $|T^m_{a_t,t}\nu|\le C_nt^{-s}\nu(\mathbb R^d)$.) By Minkowski's inequality and $D_n\le C(1+n)^{d-2}$, with $A=N_*+d$, $\int|T_{K^{(\delta)}}\nu|^2d\nu\le C\mathcal Q_\delta$. $\square$

**(b).** By (a) it suffices to show $\int|R^s_\delta\nu|^2d\nu\le C(\int S_\nu^2d\nu+\Lambda^2\nu(\mathbb R^d))$. This is [A2], 8.7, with Proposition 4 in place of 8.2–8.6. Let $\phi(p)=\int_\delta^\infty\chi(\frac pt)\frac{dt}t$ and, for real $\tau$, $Z_\tau(x)=\int\mathsf K(x-y)|x-y|^{-i\tau}\phi(|x-y|)d\nu(y)$, $F(\tau)=\int|Z_\tau|^2d\nu$. $F$ is even, because $Z_{-\tau}=\overline{Z_\tau}$. With $a^\tau(\rho)=\rho^{-s-i\tau}\chi(\rho)$ and $n=1$,
$$F(\tau)=c\operatorname{Re}\int_0^\infty e^{-i\tau\mu}\int_{\delta e^\mu}^\infty\mathcal E_{a^\tau,\overline{a^\tau}}(t,te^{-\mu})\frac{dt}t\,d\mu .$$
A derivative in $\tau$ gives a factor $\mu$ or falls on $a^\tau$, and $\partial_\tau^ja^\tau=(-i\log\rho)^ja^\tau$ is bounded in $C^{M_1}$ for $|\tau|\le1$. By Proposition 4, $|F''(\tau)|\le C\int_0^\infty(1+\mu)^4e^{-\mu}d\mu\,\mathcal Q_\delta\le C\mathcal Q_\delta$ for $|\tau|\le1$.
Let $g_1$, $h$ be as in [A], Section 3: $g_1\in C_c^\infty((-1,1))$ even, $\ge0$, $\int g_1=1$, $h(u)=\int g_1(\tau)\cos(\tau u)d\tau$. By [A], Lemma 3.1 (its proof is valid for all $s>0$), applied with $\frac\delta2$ in place of $\delta$ and $b=4$, for small $\varepsilon$
$$\int\varepsilon^{-1}g_1(\tau/\varepsilon)F(\tau)d\tau=\iiint\phi(p)\phi(q)\,\mathsf K(y-x)\cdot\mathsf K(z-x)\,h\big(\varepsilon\log\tfrac pq\big)d\nu^3\le C(\varepsilon)\Big(\int S_\nu^2d\nu+\Lambda^2\nu(\mathbb R^d)\Big).$$
Since $F$ is even, $F(\tau)\ge F(0)-\frac{\tau^2}2\sup_{|\tau'|\le\varepsilon}|F''|$ for $|\tau|\le\varepsilon$. So $F(0)\le C(\varepsilon)(\int S_\nu^2d\nu+\Lambda^2\nu(\mathbb R^d))+C\varepsilon^2\mathcal Q_\delta$, and $\int|R^s_\delta\nu|^2d\nu\le2F(0)+C\Lambda^2\nu(\mathbb R^d)$. Choose $\varepsilon$ small and absorb; $\int|R^s_\delta\nu|^2d\nu\le\delta^{-2s}\nu(\mathbb R^d)^3<\infty$. $\square$

## 6. Corrections to [A2]

1. **8.8(1), and the paragraph "Not covered" in the status of [A2]** are superseded by Theorem I. It is true that Lemma D fails for the terms $II_k$ if the profiles are not dilates of each other, but these terms can be avoided, by (4.2).
2. **8.8(2):** the assumption "with $c_l^{-1}$ polynomial and $N_l$ bounded in $l$" is not needed (Lemma 1). Also the exceptional values $s_d$ are covered, since these pairs are positive ($s_d<13$).
3. **8.8(1), the "simple question"** should not have a fixed $\delta$. Correct form: for a positive pair and a finite measure $\nu$ with growth $\Lambda$, is the total variation on $(0,\infty)$ of $t\mapsto\int(\nu(B(x,t))t^{-s})^2d\nu(x)$ at most $C(\liminf_{\varepsilon\to0}\int|R^s_\varepsilon\nu|^2d\nu+\Lambda^2\nu(\mathbb R^d))$? For non-integer $s$ yes, by `targets/riesz-square-function/`, Theorem 4(a) (which uses compactness). For integer $s$ we do not know. The question is not needed for Theorem I: the forms that come from odd kernels have $\Phi_1=0$ at every scale, while $t\partial_t$ of $\iiint t^{-2s}\mathbf 1_{p,q<t}d\nu^3$ is a form with $\Phi_0=0$, $\Phi_1\ne0$.
4. The last sentence of the first paragraph of the proposed sheet text ([A2], Section 11) is outdated; new text in Section 9.

## 7. What is used, and what remains open

*Used from outside:* [A2], Theorem A′ and Lemma 7.2 (these contain the main work); [A], Section 2, Lemma 3.1, and the method of Lemma 6.1; `riesz-square-function`, Theorem 2 (the kernel $B^R$ and its multipliers, for all $1<s<d$); `riesz-null-forms-integer`, Theorem 1, only for the list of positive pairs (for pairs that are not good this list rests on exact computations); the $T1$ theorem for measures with growth, only in Corollary J.

*Open:* direct proofs for pairs that are not positive, or not known to be: only $s>13$ and $d>50$ and $d-s>3$. There Theorems A, A′, B of [A2] and Steps 1–6 above hold (they do not use positivity), and the only thing missing is Lemma 2, the control of the averages with cancellation. For (iii)⇒(i) one needs it only with $\int S_\nu^2d\nu$ in place of $\int|R^s_\delta\nu|^2d\nu$, which is a weaker requirement than positivity.

*What to attack first:* Step 3 (the functionals $\Phi_0,\Phi_1$ are invariant under relabelling, the integrals converge absolutely, and $c_k$, $\tilde c_k$ do not depend on $t,t'$); (4.1), (4.2); the claim that Theorem A′ gives constants independent of $t$; the vertex $y$ in Step 6; the sum over all $m$ with one $\psi$ in Section 5; Lemma 1, (γ).

## 8. Times (PT, 22 December 2026)

05:05–05:11 the argument of Section 4 (found while preparing the note for the paper); 05:12–05:16 first version of this text; 05:17–05:25 numerical check of Step 3, re-reading as a referee (also of the proof of Theorem A′ in [A2]), corrections, Section 9.

## 9. Proposed sheet text for $s>1$ (LaTeX; replaces the first two paragraphs of [A2], Section 11)

```latex
\textbf{The range $s>1$.} Let $1<s<d$, and let $(s,d)$ be one of the pairs for which $\int|R^s\nu|^2d\nu$ is, up to null forms, a sum of non-negative square functions
(see problem N041; for instance $s\le13$ and any $d>s$, or $d\le50$ and any $s$, or $s\ge d-3$).
\begin{theorem*}
There are $M$ and $C$ such that for every finite measure $\nu$ with $\nu(B(x,r))\le\Lambda r^s$, every $\delta>0$ and every odd kernel $K$ with
$|\partial^\alpha K(u)|\le|u|^{-s-|\alpha|}$ for $|\alpha|\le M$
\[\int|T_{K,\delta}\nu|^2d\nu\le C\Bigl(\int|R^s_\delta\nu|^2d\nu+\Lambda^2\nu(\R^d)\Bigr),\qquad
\int|T_{K,\delta}\nu|^2d\nu\le C\Bigl(\int S_\nu^2\,d\nu+\Lambda^2\nu(\R^d)\Bigr).\]
\end{theorem*}
So for these pairs (iii) implies (i), and (ii) implies (i), already if only the Riesz transform is bounded. The proofs use neither the energies (iv) nor planes nor compactness.
The implications are open, as direct implications, for the pairs with $s>13$, $d>50$, $d-s>3$ that are not known to have such a representation
(for $s\ge62$, $d-s\ge36$ there is none).

\emph{Idea.} The shapes of triangles form the hyperbolic plane; scaling the two sides at one vertex in opposite directions is a translation along one side of an ideal triangle.
A form at one scale is a sum of forms with cancellation in both variables at the three vertices if and only if it vanishes on the ``fractional $s$-planes''
$\int F\,\mathrm{Area}^{s-3}\,d|x-y|^2d|x-z|^2d|y-z|^2$ and on their derivative in $s$; this follows from explicit identities in $U(\mathfrak{sl}_2)$.
For two scales of an odd kernel one uses antisymmetry in the finer scale and Taylor's formula. In every Taylor term both averages are moved to a common scale;
what remains is quadratic in averages with cancellation, or a form at one scale that vanishes on fractional $s$-planes and on their derivative.
```
(The paragraph "An obstruction" of [A2], Section 11, stays.)

---

# Errata after the audit (22 December 2026)

From `audit_hostile_A3.md`, Section 4. The audited text has md5 cf552e0b485d4b4bfc28c54c2c46a543; only this section was added. No proof changes.
1. **(G1) Section 7, inputs.** Add [A2], Lemma 4.3 (used in Lemma 1, (α)).
2. **(G2) Section 6, item 2.** The exceptional value $s=s_d$ is covered; $s=d-s_d$ is covered by the recorded list only for $d\le51$. (The audit, Section 5, has a proof that all good pairs are positive; one check only.)
3. **(G3) Section 7, open.** Steps 1, 5 and 6 quote Proposition 3 and Lemma 2, which use positivity. Correct: Proposition 3 and Steps 1–6 hold for all $1<s<d$ with $\mathcal Q_\delta$ replaced by $\Lambda^2\nu(\mathbb R^d)+\sum_l(1+l)^{-A}\sum_{t_i\ge16\delta}\int\mathcal U_{l,i}^2d\nu$.
4. **(G4) Section 5(a).** $K$ is real; for complex $K$ take real and imaginary parts.
5. **(G5) Section 9.** There is no positive pair for $s\ge62$, $d-s\ge36$ and none for $s\ge32$, $d-s\ge60$. $M$ and $C$ depend only on $s$, $d$ and $\varphi$. Credit: for $s=d-1$ the implication from the Riesz transform to all odd kernels is Corollary 1.4 of D. Dąbrowski, X. Tolsa, Mem. Amer. Math. Soc. 321 (2026), no. 1634.
6. **A shorter proof of Step 3** (audit, Section 2): in the variables of (4.3) the map $(X,Y,Z)\mapsto(X+2\varsigma Z+\varsigma^2Y,Y,Z+\varsigma Y)$ has determinant $1$ and preserves $XY-Z^2$. So $\Phi_0$ and $\Phi_1$ of the form (4.3) do not depend on $\varsigma$; they are $0$ at $\varsigma=0$. Differentiate in $\varsigma$.
