Curated by Paata Ivanisvili

# Shock profiles of the Boltzmann equation at every Mach number for hard cut-off potentials and Maxwell molecules (N183)

Constructor A, report 3. Started 05:15 PT, Tuesday 22 December 2026. It extends `constructor_A2.md` (hard spheres; quoted as A2, version with md5 c901abeb73a17991e7e731b71d69dcaa). `constructor_A.md` is quoted as A1.

**Status: PROVED (audit and blind reconstruction pending); it depends on the parts of A2 that are quoted.** The existence theorem for shock profiles holds for all collision kernels $|v-v_*|^\gamma\,b(\cos\theta)$ with $0\le\gamma\le1$ and $b$ bounded, nonnegative and not identically zero: hard spheres, hard potentials with angular cut-off, and Maxwell molecules with cut-off, at every Mach number larger than $1$.
**Not claimed:** soft potentials ($\gamma<0$), kernels without angular cut-off, unbounded $b$; uniqueness, stability, monotonicity, smoothness.

---

## 1. Claim

*Collision operator.* Notation of A2, Section 1; $\mathsf g=v-v_*$, $\hat{\mathsf g}=\mathsf g/|\mathsf g|$. Let $0\le\gamma\le1$ and let $b:[-1,1]\to[0,\infty)$ be bounded, measurable, not zero almost everywhere. Put
$$Q(f,f)(v)=\int_{\mathbb R^3}\int_{S^2}|\mathsf g|^\gamma\,b(\sigma\cdot\hat{\mathsf g})\,(f'f_*'-ff_*)\,d\bar\sigma\,dv_* .$$
$Q$ does not change if $b(t)$ is replaced by $\frac12(b(t)+b(-t))$ (exchange $v'$ and $v_*'$), and a constant factor can be absorbed in $x$. So we assume that $b$ is even and $\int b(\sigma\cdot e)\,d\bar\sigma=\frac12\int_{-1}^1b(t)dt=1$; let $b_1=\sup b$.

> **Theorem 7.** Let $\rho_-,u_-,T_->0$, $u_-^2>\frac53T_-$, and let $(\rho_+,u_+,T_+)$, $M_\pm$, $j,P,E$ be as in A2, Theorem 5. Then $\xi\partial_xf=Q(f,f)$ has a mild solution $f$ on $\mathbb R\times\mathbb R^3$, $f>0$ almost everywhere, with the following properties.
> (a) $f$ depends on $v_\perp$ only through $|v_\perp|$, and $\int\xi(1,\xi,|v|^2)f\,dv=(j,P,E)$ for almost every $x$.
> (b) With a constant $C_0$ that depends only on $\gamma$ and $b$: $\ \int_{\lambda\le|v|<4\lambda}|v|^2f(x,v)dv\le C_0P$ for all $\lambda>0$, and $\frac1{\rho(x)}\int|v|^2f(x,v)\,dv\le C_0\big(\frac Pj\big)^2$, for almost every $x$. For every $p>2$ $\ \int|v|^pf(x,v)\,dv\le C_p$ for almost every $x$, $C_p$ depending only on $p,\gamma,b,j,P$. $\rho\in L^1_{loc}(\mathbb R)$, $\rho\ge j^2/P$, and the total entropy production is finite.
> (c) $f(x,\cdot)\to M_\pm$ as $x\to\pm\infty$ in the sense of A2, Theorem 5(c).

For $\gamma=1$, $b\equiv1$ this is A2, Theorem 5, with the additional information that all moments are bounded.

## 2. Ledger, idea, and what is taken from A2

| Claim | Tag |
|---|---|
| Section 3: collision facts, truncated equations, size of the allowed set | [proved] |
| Lemma 4.1 (frozen states), Lemma 4.2 (energy in a dyadic shell of speeds) | [proved] |
| Lemma 5.1 (fast particles), Proposition 5.2 (uniform bounds) | [proved] |
| Section 6: compactness, with the changes to A2, Section 6 | [proved] |
| Section 7: existence for the truncated equations, with the changes to A2, Section 7 | [proved] |
| Theorem 7 (Section 8) | [proved] |

*Idea.* For $\gamma<1$ a particle with speed $|v|$ has the free path $|v|^{1-\gamma}$ in the mass coordinate $s$, so fast particles are not in equilibrium with a neighbourhood of fixed length, and the absorption $\int|v|^\gamma\varphi f$ does not control the flux $\int\xi\varphi f$. Therefore we treat the shells $Z_l=\{4^l\le|v|<4^{l+1}\}$ separately. (i) *Every shell carries at most $C_0P$ of energy at every point.* The argument of A2, Lemma 4.1, works shell by shell: the particles of $Z_l$ with $|\xi|<r|v|$ come from collisions with $|v|^2+|v_*|^2\ge4^{2l}$, and the weight of the shells $m>l$ in this sum decreases geometrically. Taking the supremum over $l$ closes the estimate. (ii) *Fast shells are empty.* In $Z_{l+1}$ the flux of $(|v|^2-B^2)_+^{5/4}$, $B\sim4^l$, is controlled by the absorption, up to the contribution of the faster shells and a gain which has the small factor $\Lambda'4^{-2l}$, $\Lambda'=\sup_s\int|v|^2\hat f$. For a truncated equation there is a fastest shell, and one can add these inequalities over all $l'\ge l$ with rapidly growing weights. The result is that the energy of $Z_{l+1}$, averaged over a free path, is at most $C\Lambda'4^{-2l}$ times the averaged energy of $Z_l$, for all $l$ with $4^{2l}\ge C\Lambda'$, with $C$ independent of the truncation. (iii) Between the speeds $c\sqrt{\Lambda'}$ and $C\sqrt{\Lambda'}$ there are only $O(1)$ shells. So $\Lambda'\rho\le CP$ at a point where $\int|v|^2\hat f\ge\frac12\Lambda'$, i.e. $\Lambda'\le C(P/j)^2$. The rest is as for hard spheres.

---

## 3. Collisions and truncated equations

$C,c>0$ denote constants that depend only on $\gamma$ and $b$ (*structural constants*), $C_J,c_J$ may also depend on $J=(j,P,E)$; they may change from line to line. $c_0=E-P^2/j>0$ and (3.1) of A2 hold. All functions of $v$ are axisymmetric. In the mass coordinate $ds=\rho\,dx$ the equation is
$$\xi\partial_sf=g-\alpha f,\qquad g=\frac1\rho Q^+(f,f),\qquad\alpha(v)=\int|\mathsf g|^\gamma\hat f_*\,dv_*,\qquad D(f)=\frac1{4\rho}\iiint|\mathsf g|^\gamma b\,(f'f_*'-ff_*)\log\frac{f'f_*'}{ff_*}\,d\bar\sigma dvdv_* .$$

**3.1. Absorption and emission.** *Rotation.* For $v,v_*$ let $\phi\in(-\pi,\pi]$ be the angle between $v_\perp$ and $v_{*\perp}$. Since $f$ is axisymmetric, in integrals $\iint f\hat f_*K\,dvdv_*$ we may replace $K$ by its mean over rotations of $v_*$ about the axis, i.e. over $\phi$. For $|\phi|\ge\frac\pi2$, half of the angles, $|\mathsf g|\ge\max(|v_\perp|,|v_{*\perp}|)$. Hence for axisymmetric $q\ge0$

(3.1) $\displaystyle\int|\mathsf g|^\gamma q(v_*)\hat f_*dv_*\ge\tfrac12|v_\perp|^\gamma\int q\hat f\,dv,\qquad\alpha(v)\ge\tfrac12|v_\perp|^\gamma,\qquad\alpha(v)\le|v|^\gamma+\Big(\int|v|^2\hat f\Big)^{\gamma/2}.$

*Emission.* If $\sigma$ has the density $b(\sigma\cdot\hat{\mathsf g})$ with respect to $d\bar\sigma$, then $\xi'=\mathsf c_1+\frac{|\mathsf g|}2\sigma_1$ has a density which is at most $\frac{b_1}{|\mathsf g|}$ and lives on the interval $\mathsf J=[\mathsf c_1-\frac{|\mathsf g|}2,\mathsf c_1+\frac{|\mathsf g|}2]$, and $|v'|\le\sqrt S$, $S=|v|^2+|v_*|^2$.

**3.2. Truncated equations.** $V_n$, $\Sigma$, $\tau$, $R=|\mathsf c||\mathsf g|$, $z=\sigma\cdot\hat{\mathsf c}$, $d(v)=1-\frac{|v|^2}{n^2}$ are as in A2, 3.3, so $|v'|,|v_*'|\le n$ iff $|z|\le\tau=\min\big(1,\frac{n^2-S/2}R\big)$, and $\tau\ge\frac{d+d_*}2$ (hence $|\hat{\mathsf g}\cdot\hat{\mathsf c}|\le\tau$ for $v,v_*\in V_n$). Put
$$b_n=|\mathsf g|^\gamma b(\sigma\cdot\hat{\mathsf g})\mathbf 1\{v,v_*,v',v_*'\in V_n\},\qquad p_n(v,v_*)=\int_\Sigma b(\sigma\cdot\hat{\mathsf g})\,d\bar\sigma,\qquad\kappa_n=e^{-n}.$$
$(E_n)$, $D_n$ and *regular orbits* are defined as in A2, (3.5), with these $b_n$, $p_n$, $\kappa_n$:
$$\xi\partial_sf=g-\alpha f,\quad g=\frac1\rho Q_n^+(f,f)+\kappa_nM_n[f],\quad\alpha(v)=\int|\mathsf g|^\gamma p_n(v,v_*)\hat f_*dv_*+\kappa_n .$$

**Lemma 3.1.** *There is a structural constant $c_b>0$ such that for $v,v_*\in V_n$*

(3.2) $\displaystyle b_1\tau\ \ge\ p_n(v,v_*)\ \ge\ c_b\tau-\frac{4b_1}{n|\mathsf g|},\qquad\int_{\{|z|\le\tau\}}b(\sigma\cdot\hat{\mathsf g})\,d\bar\sigma\ge c_b\tau .$

*Proof.* The upper bound is clear, and the conditions $|\xi'|,|\xi_*'|\ge\frac1n$ exclude a set of $\bar\sigma$-measure at most $\frac4{n|\mathsf g|}$. So it is enough to prove the last inequality. Fix $\eta\in(0,1)$ with $\int_{|t|\le1-\eta}b\,dt>0$. Let $z_0=\hat{\mathsf g}\cdot\hat{\mathsf c}$, $|z_0|\le\tau$. The variable $t=\sigma\cdot\hat{\mathsf g}$ is uniform on $[-1,1]$, and given $t$, $\sigma\cdot\hat{\mathsf c}=tz_0+\sqrt{1-t^2}\sqrt{1-z_0^2}\cos\chi$ with $\chi$ uniform. Since $|tz_0|\le|t|\tau$, $|\sigma\cdot\hat{\mathsf c}|\le\tau$ holds if $|\cos\chi|\le(1-|t|)\tau$. For $|t|\le1-\eta$ this has probability at least $c\eta\tau$. So the integral is at least $c\eta\tau\cdot\frac12\int_{|t|\le1-\eta}b\,dt$. $\square$

**3.3. Notation for regular orbits.** Let $f$ be a regular orbit of $(E_n)$, $V_n$ as above. For $l\in\mathbb Z$ put
$$Z_l=\{4^l\le|v|<4^{l+1}\},\quad e_l(s)=\int_{Z_l}|v|^2f(s,v)\,dv,\quad x_l=\sup_{s\in\mathbb R}e_l(s),\quad L_l=4^{l(1-\gamma)},\quad\bar a_l=\sup_{s\in\mathbb R}\int_s^{s+L_l}e_l\,ds' ,$$
$$\Lambda'=\max\Big(\frac{P^2}{j^2},\ \sup_s\int|v|^2\hat f(s,v)dv\Big),\qquad X=\sup_lx_l .$$
All these numbers are finite; $e_l=0$ if $4^l>n$ or $4^{l+1}\leq\frac1n$. So at most $C\log n$ shells are not empty, and $m_2(s)=\int|v|^2f\,dv\le C(\log n)X$. $\int|v|^2M_n[f]dv=m_2$.

---

## 4. Every dyadic shell of speeds carries at most $C_0P$

**Lemma 4.1 (frozen states do not last).** *Let $A(s)=\int d(v)\hat f(s,v)dv$. There are structural constants $\epsilon_2\in(0,1)$, $C_2$, and a number $n_0(J)$, such that for $n\ge n_0$, every regular orbit of $(E_n)$ and every interval $I$ with $|I|>t_0:=\dfrac{C_2P^2}{j^2n^{1+\gamma}}$ we have $\frac1{|I|}\int_IA\,ds\ge\epsilon_2$. There are structural constants $r_0\in(0,\frac18]$, $c_1>0$ such that for $n\geq n_0$*

(4.1) $\displaystyle\int_0^t\alpha(s\mp t',v)\,dt'\ge c_1|v|^\gamma t\qquad\text{if }|\xi|<r_0|v|\text{ and }\big(|v|\le\tfrac n2,\ t>0\big)\text{ or }\big(|v|>\tfrac n2,\ t>t_0\big).$

*Proof.* *The first claim implies (4.1).* By (3.2), $\tau\ge\frac{d+d_*}2$ and a rotation (use only $|\phi|\ge\frac\pi2$, where $|\mathsf g|\ge|v_\perp|$, and $p_n\ge0$ for the other angles)

(4.2) $\displaystyle\alpha(s,v)\ge\tfrac{c_b}4|v_\perp|^\gamma\big(d(v)+A(s)\big)-\frac{2b_1}n|v_\perp|^{\gamma-1}.$

Let $|\xi|<r_0|v|$, so $|v_\perp|\ge0.9|v|$ and $|v|\ge\frac{|\xi|}{r_0}\ge\frac1{nr_0}$. If $|v|\le\frac n2$, then $d(v)\ge\frac34$ and $\frac{2b_1}n|v_\perp|^{\gamma-1}\le\frac{2b_1r_0}{0.9}|v_\perp|^\gamma$; for $r_0$ small this gives $\alpha\ge c|v|^\gamma$. If $|v|>\frac n2$, the last term in (4.2) is at most $\frac{C}{n^2}|v_\perp|^\gamma$, and the first claim gives (4.1) for $t>t_0$ and $n\ge n_0$.

*The first claim.* By subdivision it is enough to show: *if $|I|=t\le n^{1-\gamma}$ and $\frac1t\int_IA\,ds<\epsilon_2$, then $t\le t_0$.* (An interval with $|I|>n^{1-\gamma}$ is a union of intervals with lengths in $[\frac12n^{1-\gamma},n^{1-\gamma}]$, and $\frac12n^{1-\gamma}>t_0$ for $n\ge n_0(J)$.) The proof is the one of A2, Lemma 4.1, Step 1; we repeat it with the changes. Let $I'=\{s\in I:A(s)\le2\epsilon_2\}$, $|I'|\ge\frac t2$, $\epsilon_2\le\frac1{100}$. For $s\in I'$ the set $\mathcal V=\{|v|^2\ge\frac{n^2}2,|\xi|<\frac n4\}$ has $\hat f(s,\cdot)$-measure at least $0.9$, because $\hat f\{|v|^2<\frac{n^2}2\}\le2A\le4\epsilon_2$ and $\hat f\{|\xi|\ge\frac n4\}\le\frac{16P}{n^2\rho}\le\frac{16P^2}{n^2j^2}\le\frac1{100}$. Let $v\in\mathcal V$, $v_*\in V_n$ with $|\phi|\in[\frac\pi3,\frac{2\pi}3]$ (probability $\frac13$ under rotation of $v_*$). Then $|\mathsf g|\ge0.57n$, $|\mathsf c_\perp|\ge0.28n$, $|\mathsf c|\le n$, and with $\sigma=z\hat{\mathsf c}+\sqrt{1-z^2}(\cos\vartheta\,p+\sin\vartheta\,q)$ as in A2 we have $\sigma_1=z\hat{\mathsf c}_1+\sqrt{1-z^2}\cos\vartheta\,(e_1\cdot p)$, $e_1\cdot p\ge0.28$.
We show that for suitable structural $\eta',\epsilon_3>0$ and $n\ge n_0$ the set $\Sigma'=\Sigma\cap\{|z|\le\min(\tau,1-\eta'),\ |\sigma_1|\ge\epsilon_3\}$ satisfies $\int_{\Sigma'}b(\sigma\cdot\hat{\mathsf g})d\bar\sigma\ge\frac{c_b}4\tau$. By (3.2) $\{|z|\le\tau\}$ has $b$-mass at least $c_b\tau$. If $\tau>1-\eta'$, the part $|z|>1-\eta'$ has $b$-mass at most $b_1\eta'\le\frac{c_b}4\tau$ for $\eta'=\frac{c_b}{8b_1}\leq\frac18$. For fixed $z$ with $|z|\le1-\eta'$ we have $\sqrt{1-z^2}\ge\sqrt{\eta'}$, so $\{\vartheta:|\sigma_1|<\epsilon\}$ has normalized measure at most $C(\epsilon/\sqrt{\eta'})^{1/2}$. With $\epsilon=\epsilon_3$ small the $b$-mass that is removed by $|\sigma_1|\ge\epsilon_3$ is at most $\frac{c_b}4\tau$; the conditions $|\xi'|,|\xi_*'|\ge\frac1n$ exclude two intervals of length $\frac4{n|\mathsf g|}\le\frac8{n^2}$ for $\sigma_1$, i.e. for $n\ge n_0$ again a $b$-mass of at most $\frac{c_b}4\tau$.
$\Sigma'$ and $b(\sigma\cdot\hat{\mathsf g})$ are invariant under $\sigma\to-\sigma$, i.e. $v'\leftrightarrow v_*'$, and $\max(|\xi'|,|\xi_*'|)\ge\frac12|\mathsf g||\sigma_1|\ge c\,n$ on $\Sigma'$. Since $\alpha\le(2n)^\gamma+\kappa_n\le3n^\gamma$ and $3n^\gamma t\le3n$,
$$|\mathsf g|^\gamma\int_\Sigma b\,|\xi'|\,e^{-3n^\gamma t/|\xi'|}d\bar\sigma\ \ge c\,n^{1+\gamma}\tau\ \ge c\,n^{1+\gamma}d(v_*).$$
As in A2, (3.8) at the two ends of $I$ and $P=\int\xi^2f$ give $2P\ge\int_I\int|\xi|e^{-3n^\gamma t/|\xi|}g\,dvds$, hence
$$2P\ge c\,n^{1+\gamma}\int_{I'}\int d(v_*)f(s,v_*)dv_*ds=c\,n^{\gamma-1}\int_{I'}\int(n^2-|v|^2)f\,dvds\ge c\,n^{\gamma-1}\,\frac t2\,\frac{n^2j^2}{4P};$$
the last step is the inequality $\int(n^2-|v|^2)f\,dv\ge\frac{(n^2j-E)^2}{n^2P}\ge\frac{n^2j^2}{4P}$ of A2 (valid if $n^2j\ge2E$). So $t\le\frac{C_2P^2}{j^2n^{1+\gamma}}$. $\square$

**Lemma 4.2 (shell inequality).** *There is a structural constant $C_3$ such that for $r\in(0,r_0]$, $n\ge n_0(J,r)$, every regular orbit of $(E_n)$ and every $l\in\mathbb Z$*

(4.3) $\displaystyle x_l\ \le\ \mathcal R_l+C_3\,r\log\tfrac1r\sum_{m\ge l-1}(2+m-l)\,4^{-2(m-l)}\,x_m+C_3n^4\kappa_nX ,$

*where $\mathcal R_l=\frac P{r^2}$. If $4^{2l}\ge\Lambda'$, then (4.3) also holds with $\mathcal R_l=\frac{C_3}r\,\frac{\bar a_l}{L_l}$. Moreover $X\le C_0P$ with a structural constant $C_0$, for $n\ge n_0(J)$.*

*Proof.* Fix $s$ and $l$ and split $Z_l$ into $|\xi|\ge r|v|$ and $|\xi|<r|v|$.

*(i) The part $|\xi|\ge r|v|$* of $e_l(s)$ is at most $\frac1{r^2}\int\xi^2f=\frac P{r^2}$. Let $4^{2l}\ge\Lambda'$. By (3.1) (which holds for $(E_n)$ with the additional term $\kappa_n$, since $p_n\le1$) $\alpha\le6\cdot4^{l\gamma}$ on $Z_l$ for $n\ge n_0(J)$. For $v\in Z_l$, $\xi\ge r|v|$ and $0\le t\le rL_l$ the equation gives $f(s+t,v)\ge f(s,v)\exp(-\frac t\xi6\cdot4^{l\gamma})\ge e^{-6}f(s,v)$, because $\frac{rL_l4^{l\gamma}}{r4^l}=1$. Multiply by $|v|^2$ and integrate over $v$ and over $t\in[0,rL_l]$: the part $\xi\ge r|v|$ of $e_l(s)$ is at most $\frac{e^6}{rL_l}\bar a_l$. For $\xi<0$ use $s-t$.

*(ii) The part $|\xi|<r|v|$.* We use (3.8) of A2 and let $t\to\infty$. By (4.1), and since $|v|^{\gamma-1}\ge\frac1n$ on $V_n$, the first term contributes at most $e^{-c_1t/(rn)}x_l\to0$. So the energy of this part is at most the sum over the two signs of $\xi$ of
$$\int_0^\infty\int_{Z_l\cap\{|\xi|<r|v|\}}\frac{|v|^2}{|\xi|}e^{-\frac1{|\xi|}\int_0^t\alpha(s\mp t',v)dt'}g(s\mp t,v)\,dv\,dt .$$
We replace the exponential by $e^{-c_1|v|^\gamma t/|\xi|}$, except for $|v|>\frac n2$, $t\le t_0$, where we replace it by $1$. There are three contributions.

*(ii.1) The term $\kappa_nM_n[f]$.* $\frac1{|\xi|}e^{-c_1|v|^\gamma t/|\xi|}\le ne^{-c_1t/(rn)}$. So the contribution is at most $C(n^2+nt_0)\kappa_n\sup_sm_2\le Cn^3\kappa_n(\log n)X$.

*(ii.2) Collisions, with the factor $e^{-c_1|v|^\gamma t/|\xi|}$.* Let $h=4r4^l$, $a=c_14^{l\gamma}$, $u=\frac{at}h$. On $Z_l\cap\{|\xi|<r|v|\}$ we have $|\xi|<h$, $|v|^2\le16\cdot4^{2l}$ and $|v|^\gamma\ge4^{l\gamma}$. So a pair $(v,v_*)$ contributes at most
$$K(t)=16\cdot4^{2l}|\mathsf g|^\gamma\int b(\sigma\cdot\hat{\mathsf g})\,\mathbf 1\{v'\in Z_l,|\xi'|<h\}\,\frac{e^{-at/|\xi'|}}{|\xi'|}\,d\bar\sigma .$$
$K=0$ unless $S\ge|v'|^2\ge4^{2l}$. Let $4^{2m}\le S<4^{2m+2}$, $m\ge l$. With $E_1(u)=\int_u^\infty e^{-y}\frac{dy}y$ we have $\int_{|\eta|<h}\frac{e^{-at/|\eta|}}{|\eta|}d\eta=2E_1(u)$ and $\sup_{|\eta|<h}\frac{e^{-at/|\eta|}}{|\eta|}\le\frac1h(1+\frac1u)e^{-u}$. By 3.1
$$K(t)\le16\cdot4^{2l}|\mathsf g|^\gamma\min\Big(\frac{2b_1E_1(u)}{|\mathsf g|},\ \frac{1+u}{hu}e^{-u}\Big),\qquad|\mathsf g|\le2\sqrt S\le4^{m+2}.$$
*Claim: the mean $\langle K(t)\rangle$ of $K(t)$ over rotations of $v_*$ satisfies*

(4.4) $\displaystyle\langle K(t)\rangle\le C\,4^{2l}\,4^{-m(1-\gamma)}E_1(u)\Big(1+|\log u|+\log\frac{4^{m-l}}r\Big).$

Let $\mathsf m=\max(|v_\perp|,|v_{*\perp}|)\le4^{m+1}$. If $\mathsf m\ge\frac1{10}4^m$, then $|\mathsf g|\ge|v_\perp-v_{*\perp}|\ge\frac{\mathsf m|\phi|}\pi$, and for $A_1,A_2>0$ the mean of $\min(\frac{A_1}{|\mathsf g|},A_2)$ is at most $\frac{A_1}{\mathsf m}\big(1+\log^+\frac{\mathsf mA_2}{A_1}\big)$. With $A_1=2b_1E_1(u)$, $A_2=\frac{1+u}{hu}e^{-u}$ and $E_1(u)\ge\frac{e^{-u}}{u+2}$ the argument of the logarithm is at most $C\,\frac{4^{m-l}}r\,\frac{(1+u)(2+u)}u$. This gives (4.4). If $\mathsf m<\frac1{10}4^m$ and $|\mathsf g|\ge\frac1{10}4^m$, (4.4) is clear. If $\mathsf m<\frac1{10}4^m$ and $|\mathsf g|<\frac1{10}4^m$, then $\max(|\xi|,|\xi_*|)\ge0.7\cdot4^m$ and $|\xi-\xi_*|<\frac1{10}4^m$, so $|\xi'|\ge|\mathsf c_1|-\frac{|\mathsf g|}2\ge0.6\cdot4^m>h$, since $h\le\frac12 4^l$; so $K=0$.

By (4.4) and $\int_0^\infty E_1(u)(1+|\log u|)du<\infty$, with $dt=\frac hadu$, $\frac ha=\frac4{c_1}\,r\,4^{l(1-\gamma)}$,
$$\int_0^\infty\sup_{(v,v_*):\,4^{2m}\le S<4^{2m+2}}\langle K(t)\rangle\,dt\ \le\ C\,4^{2l}\,r\,4^{-(m-l)(1-\gamma)}\Big(1+\log\tfrac{4^{m-l}}r\Big)\le C\,4^{2l}\,r\log\tfrac1r\,(1+m-l).$$
If $4^{2m}\le S<4^{2m+2}$, then $\frac{4^m}{\sqrt2}\le\max(|v|,|v_*|)<4^{m+1}$. So for every $s'$ the measure of these pairs under $f\hat f_*dvdv_*$ is at most $4\cdot4^{-2m}(e_{m-1}(s')+e_m(s'))$. Therefore the contribution (ii.2) is at most
$$C\,r\log\tfrac1r\sum_{m\ge l}(1+m-l)4^{-2(m-l)}(x_{m-1}+x_m),$$
which is bounded by the second term of (4.3).

*(ii.3) Collisions, $|v|>\frac n2$, $t\le t_0$.* It is not empty only if $4^{l+1}>\frac n2$; then $S\le2n^2$ gives $m\le l+1$, and $4^m\geq\frac n8$. Since $\frac1n\le|\xi'|<h$, a pair contributes, per unit of $t$, at most $16\cdot4^{2l}|\mathsf g|^\gamma\min\big(\frac{C\log n}{|\mathsf g|},n\big)$, and by the same three cases its mean over rotations is at most $C4^{2l}4^{-m(1-\gamma)}(\log n)^2$. So the contribution is at most $Ct_0n^{-(1-\gamma)}(\log n)^2\sum_{m=l-1}^{l+1}x_m$, and $t_0n^{-(1-\gamma)}(\log n)^2=\frac{C_2P^2}{j^2}\frac{(\log n)^2}{n^2}\le r\log\frac1r$ for $n\ge n_0(J,r)$. This proves (4.3).

*(iii) The bound for $X$.* Take $\mathcal R_l=P/r^2$ and the supremum over $l$: $X\le\frac P{r^2}+\big(C\,r\log\frac1r+C_3n^4\kappa_n\big)X$. Choose $r\le r_0$ (structural) such that the bracket is at most $\frac12$ for $n\ge n_0$. Then $X\le\frac{2P}{r^2}$. $\square$

*Remark.* For the full equation the same computation (without (ii.1), (ii.3)) shows: if a solution has the fluxes $J$ and $\sup_{l,s}e_l<\infty$, then $\sup_{l,s}e_l\le C_0P$.

---

## 5. Fast shells are empty

From now on $n\ge n_0(J)$, so that $X\le C_0P$ and, with $\kappa_n=e^{-n}$, the last term of (4.3) is at most $e^{-n/2}P$. Put $\delta_l=\Lambda'4^{-2l}$.

**Lemma 5.1.** *There are structural constants $C_4$ and $q_0\ge3$, and for every $q\ge q_0$ a number $c_q\in(0,1]$ that depends only on $q,\gamma,b$, such that for $n\ge n_0(J,q)$, every regular orbit of $(E_n)$ and every $l\in\mathbb Z$ with $\delta_l\le c_q$*

(5.1) $\displaystyle\sum_{i\ge l+1}4^{q(i-l-1)}\,\bar a_i\ \le\ C_4\,\delta_l\,\bar a_l+e^{-n/2}P .$

*Proof.* *Step 1: one test function.* Let $\delta_l\le c_*$, with a structural $c_*\in(0,1]$ that will be fixed. We may assume $4^{l+1}\le n$; otherwise the left side is $0$. Note that $4^l\ge\sqrt{\Lambda'}\ge\frac Pj$. Let
$$B=\frac{4^{l+1}}{\sqrt2},\qquad\Phi(y)=(y-B^2)_+^{5/4},\qquad\varphi(v)=\Phi(|v|^2),\qquad\Psi(s)=\int\xi\varphi f(s,v)\,dv .$$
By the symmetries of $b_n$
$$\Psi'=\iint_{|v_*|\le|v|}f\hat f_*|\mathsf g|^\gamma\int_\Sigma b\,\{\varphi(v')+\varphi(v_*')-\varphi(v)-\varphi(v_*)\}\,d\bar\sigma\,dvdv_*+\kappa_n\int(M_n[f]-f)\varphi\,dv .$$

*Pairs.* For $\theta\in[0,1]$ we have $(\theta S-B^2)_+\le\theta(S-B^2)_+$, so $\Phi(\theta S)\le\theta^{5/4}\Phi(S)$. Since $|v'|^2=\frac S2+Rz$, $|v_*'|^2=\frac S2-Rz$ and $R\le\frac S2$,

(5.2) $\displaystyle\varphi(v')+\varphi(v_*')\le\Big[\Big(\frac{1+|z|}2\Big)^{5/4}+\Big(\frac{1-|z|}2\Big)^{5/4}\Big]\Phi(S)\le\big(1-0.15\,(1-|z|)\big)\Phi(S),$

because the bracket is increasing in $|z|$ and convex, equals $1$ at $|z|=1$, and $2^{-1/4}<0.85$ at $z=0$. Moreover, for $|v_*|\le|v|$, $\Phi(S)-\varphi(v)\le\frac54|v_*|^2(S-B^2)_+^{1/4}\le2|v_*|^2|v|^{1/2}\mathbf 1\{|v|\ge\tfrac B{\sqrt2}\}$, since $S\le2|v|^2$. As $p_n\le1$, for all pairs with $|v_*|\le|v|$

(5.3) $\displaystyle\int_\Sigma b\{\dots\}d\bar\sigma\le2|v_*|^2|v|^{1/2}\mathbf 1\{|v|\ge\tfrac B{\sqrt2}\}-0.15\,\Phi(S)\int_\Sigma b\,(1-|z|)\,d\bar\sigma .$

*For $|v_*|\le\epsilon_1|v|$, $|v|\ge B$, the last integral is at least a structural constant $c_5>0$, if $\epsilon_1$ is a small structural constant and $n\ge n_0(J)$.* Indeed $|\hat{\mathsf c}-\hat{\mathsf g}|\le4\epsilon_1$, so $\int_{S^2}b(1-|z|)d\bar\sigma\ge\frac12\int_{-1}^1b(t)(1-|t|)dt-4\epsilon_1=:2c_5-4\epsilon_1$. Since $\frac S2\le\frac{1+\epsilon_1^2}2n^2$ and $R\le\frac S2$, $\tau\ge\frac{1-\epsilon_1^2}{1+\epsilon_1^2}\ge1-2\epsilon_1^2$; so the complement of $\Sigma$ has measure at most $2\epsilon_1^2+\frac4{n|\mathsf g|}\le2\epsilon_1^2+\frac8{nB}$, and $nB\ge\frac{nP}j$.

We have $|\mathsf g|^\gamma\le2|v|^\gamma$ for $|v_*|\le|v|$, and $|\mathsf g|^\gamma\ge\frac12|v|^\gamma$ for $|v_*|\le\epsilon_1|v|$. Also $\Phi(S)\ge\varphi(v)$, and for $|v|\ge B$ the set $\{|v_*|\le\epsilon_1|v|\}$ has $\hat f$-measure at least $1-\frac{\Lambda'}{\epsilon_1^2B^2}\ge\frac12$, if $c_*\le4\epsilon_1^2$. With
$$F(s)=\int|v|^\gamma\varphi f\,dv,\qquad\Gamma(s)=\Lambda'\int_{|v|\ge B/\sqrt2}|v|^{\gamma+\frac12}f\,dv+\kappa_n\int M_n[f]\varphi\,dv$$
we get

(5.4) $\Psi'\le-c\,F+C\,\Gamma .$

*Step 2: a window of length $\mathsf W=N L_l$.* On $|v|<4^{l+2}$ we have $|v|\le16L_l|v|^\gamma$. So $|\Psi|\le16L_lF+Y$, $Y(s)=\int_{|v|\ge4^{l+2}}|v|\varphi f\,dv$. For a function $q\ge0$ on $\mathbb R$ put $[q]=\sup_s\int_s^{s+\mathsf W}q\,ds'$. Integrate (5.4) from $s'$ to $s''$ and average over $s'\in[s_1-\mathsf W,s_1]$ and $s''\in[s_1+\mathsf W,s_1+2\mathsf W]$:
$$c\int_{s_1}^{s_1+\mathsf W}F\,ds\le\frac2{\mathsf W}[|\Psi|]+3C[\Gamma]\le\frac{32}N[F]+\frac2{\mathsf W}[Y]+3C[\Gamma].$$
$[F]<\infty$. Let $N\geq4$ be a structural constant with $\frac{32}N\le\frac c2$; then $[F]\le\frac C{L_l}[Y]+C[\Gamma]$.
Now we express this by the numbers $\bar a_i$. For $i\ge l$ we have $\mathsf W\le NL_i$, so $[e_i]\le(N+1)\bar a_i$. Since $\varphi\le|v|^{5/2}$ and $\frac B{\sqrt2}=2\cdot4^l$,
$$[Y]\le C\sum_{i\ge l+2}4^{\frac32i}\bar a_i,\qquad[\Gamma]\le C\Lambda'\sum_{i\ge l}4^{(\gamma-\frac32)i}\bar a_i+\mathsf W\kappa_n\sup_s\int M_n[f]\varphi\,dv .$$
On $Z_{l+1}$ we have $|v|^2-B^2\ge\frac12|v|^2$, hence $|v|^\gamma\varphi\ge c4^{l(\gamma+\frac12)}|v|^2$, and $\mathsf W\ge4L_l\ge L_{l+1}$; so $[F]\ge c\,4^{l(\gamma+\frac12)}\bar a_{l+1}$. The $\kappa_n$-term: $\int M_n[f]\varphi\le n^{1/2}m_2\le Cn^{1/2}(\log n)P$, $L_l\le n$, $4^l\ge\frac Pj$. Divide by $4^{l(\gamma+\frac12)}$: with a structural constant $C_6$

(5.5) $\displaystyle\bar a_{l+1}\le C_6\Big[\sum_{i\ge l+2}4^{\frac32(i-l)}\bar a_i+\delta_l\sum_{i\ge l}4^{-\frac12(i-l)}\bar a_i\Big]+C_Jn^2e^{-n}P\qquad\text{whenever }\delta_l\le c_* .$

(For the second sum: $4^{(\gamma-\frac32)i-l(\gamma+\frac12)}=4^{-2l}4^{(\gamma-\frac32)(i-l)}$ and $\gamma-\frac32\le-\frac12$.)

*Step 3: summation.* Let $q\ge3$ and $\delta_l\le c_*$. Then $\delta_{l'}=\delta_l4^{-2(l'-l)}\le c_*$ for $l'\ge l$. Multiply (5.5), written for $l'$, by $4^{q(l'-l)}$, and add over all $l'\ge l$ with $4^{l'+1}\le n$. The left side is $\mathcal Y:=\sum_{i\ge l+1}4^{q(i-l-1)}\bar a_i<\infty$. In the first double sum the coefficient of $\bar a_i$, $i\ge l+2$, is
$$\sum_{l'=l}^{i-2}4^{q(l'-l)+\frac32(i-l')}=4^{q(i-l-1)}\sum_{m=1}^{i-l-1}4^{\frac32-(q-\frac32)m}\le2\cdot4^{3-q}\,4^{q(i-l-1)}.$$
In the second one the coefficient of $\bar a_i$, $i\ge l$, is $\delta_l\sum_{l'=l}^i4^{(q-2)(l'-l)-\frac12(i-l')}\le2\delta_l4^{(q-2)(i-l)}$; it is at most $2\delta_l$ for $i=l$ and at most $2\cdot4^q\delta_l\,4^{q(i-l-1)}$ for $i\ge l+1$. So
$$\mathcal Y\le C_6\big(2\cdot4^{3-q}+2\cdot4^q\delta_l\big)\mathcal Y+2C_6\delta_l\bar a_l+C_Jn^{2}e^{-n}P\sum_{l'}4^{q(l'-l)} .$$
Let $q_0\ge3$ be such that $2C_64^{3-q_0}\le\frac14$ and let $c_q=\min\big(c_*,\frac{4^{-q}}{8C_6}\big)$. For $q\ge q_0$, $\delta_l\le c_q$ the first term on the right is at most $\frac12\mathcal Y$. The last sum is at most $2(nj/P)^q$. This gives (5.1) for $n\ge n_0(J,q)$. $\square$

**Proposition 5.2 (uniform bounds).** *There are a structural constant $C_0$, and for every $q\ge0$ a constant $C_q$ that depends only on $q,\gamma,b$ and a number $n_0(J,q)$, such that for $n\ge n_0(J,q)$ every regular orbit $f$ of $(E_n)$ satisfies for all $s\in\mathbb R$, $l\in\mathbb Z$*

(5.6) $\displaystyle\int_{Z_l}|v|^2f(s,v)dv\le C_0P,\qquad\int|v|^2\hat f(s,v)\,dv\le\Lambda:=C_0\frac{P^2}{j^2},\qquad\int_{Z_l}|v|^2f(s,v)dv\le C_q\Big(\frac P{j\,4^l}\Big)^{q}P .$

*Consequently, for $p>2$, $w>0$ and $n\ge n_0(J,p)$, with $C_p$ depending on $p,\gamma,b$ only,*

(5.7) $\displaystyle\int|v|^pf\,dv\le C_pP\Big(\frac Pj\Big)^{p-2},\qquad\int_{|v|\le w}|v|^3f\,dv\le CwP,\qquad\int_{|v|\ge w}|v|^2f\,dv\le CP\Big(1+\log^+\frac P{jw}\Big).$

*Proof.* The first bound is Lemma 4.2. *Decay of the shells.* Let $q\ge q_0$, and let $l_0=l_0(q)$ be the least integer with $\delta_{l_0}\le c_q$; so $\frac{c_q}{16}<\Lambda'4^{-2l_0}\le c_q$. By Lemma 5.1 with $l=l_0$, and $\bar a_{l_0}\le L_{l_0}x_{l_0}\le L_{l_0}C_0P$, we have for $i\ge l_0+1$
$$\frac{\bar a_i}{L_i}\le4^{-q(i-l_0-1)}\Big(C_4C_0P+\frac{e^{-n/2}P}{L_{l_0}}\Big)\le C_q4^{-q(i-l_0)}P ,$$
because $L_i\ge L_{l_0}\ge(P/j)^{1-\gamma}$ and $n\geq n_0(J)$. Let $\omega=\sup_{i\ge l_0}4^{q(i-l_0)}x_i<\infty$. For $i\ge l_0+1$ we have $4^{2i}\ge\Lambda'$, and (4.3) with the second choice of $\mathcal R_i$ gives for $r\le r_0$
$$4^{q(i-l_0)}x_i\le\frac{C_q}rP+C_3r\log\tfrac1r\sum_{m\ge i-1}(2+m-i)4^{-(2+q)(m-i)}\,\omega+4^{q(i-l_0)}e^{-n/2}P .$$
(Terms with $m\ge i-1\ge l_0$ only.) The sum is at most $C4^q$, and $4^{q(i-l_0)}\le(nj/P)^q$ if $4^i\le n$. Choose $r=r(q)$ so small that the coefficient of $\omega$ is at most $\frac12$. With $x_{l_0}\le C_0P$ we get $\omega\le C_qP$ for $n\ge n_0(J,q)$, i.e.

(5.8) $x_i\le C_q4^{-q(i-l_0(q))}P\qquad(i\ge l_0(q)).$

*Energy per particle.* We show $\Lambda'\le CP^2/j^2$. Let $\Lambda'>P^2/j^2$. Then there is $s_0$ with $\int|v|^2\hat f(s_0,v)dv\ge\frac12\Lambda'$. The set $\{|v|\le\frac12\sqrt{\Lambda'}\}$ contributes at most $\frac14\Lambda'$ to this integral. So with $q=q_0$, $l_0=l_0(q_0)$
$$\tfrac14\Lambda'\rho(s_0)\le\sum_{l:\,4^{l+1}>\frac12\sqrt{\Lambda'}}e_l(s_0)\le\#\big\{l\le l_0:4^l>\tfrac18\sqrt{\Lambda'}\big\}\,C_0P+\sum_{l>l_0}C_{q_0}4^{-q_0(l-l_0)}P\le CP ,$$
because $4^{l_0}\le4\sqrt{\Lambda'/c_{q_0}}$. Since $\rho(s_0)\ge\frac{j^2}P$, $\Lambda'\le CP^2/j^2$. This is the second bound in (5.6) (with a larger $C_0$).
*Third bound.* For $q\ge q_0$ we have now $4^{l_0(q)}\le C_q\frac Pj$. For $l\ge l_0(q)$ use (5.8), for $l<l_0(q)$ the first bound. For $q<q_0$ the third bound follows from the one for $q_0$ if $j4^l\ge P$, and from the first one if $j4^l<P$.
(5.7) follows by summation over the shells: use the first bound for $4^l\le\frac Pj$, and the third one with $q=p-1$, resp. $q=1$, for $4^l>\frac Pj$. $\square$

*Remark (what happens to the energy at slow speeds).* For $\gamma=1$ A2 gives $\int|v|^2f\,dv\le C_0P$. Here we only have the logarithmic bound $\int|v|^2f\,dv\le CP(1+\log^+\frac{\rho P}{j^2})$, because $|v|^2\hat f$ has mass at most $w^2$ in $|v|\le w=(P/\rho)^{1/2}$. This is enough.

---

## 6. Compactness: the changes in A2, Section 6

Let $\mathcal D(\hat f)=\frac14\iiint|\mathsf g|^\gamma b(\sigma\cdot\hat{\mathsf g})(\hat f'\hat f_*'-\hat f\hat f_*)\log\frac{\hat f'\hat f_*'}{\hat f\hat f_*}$, so $D(f)=\rho\mathcal D(\hat f)$. The map $T(v,v_*,\sigma)=(v',v_*',\hat{\mathsf g})$ preserves $dvdv_*d\bar\sigma$, $|\mathsf g|$, $S$ and also $\sigma\cdot\hat{\mathsf g}$. If $\psi$ is a bounded continuous function of $(v,v_*,\sigma)$, then

(6.1) $\displaystyle(v,v_*)\mapsto\int\psi(v,v_*,\sigma)\,b(\sigma\cdot\hat{\mathsf g})\,d\bar\sigma$ is bounded, and continuous on $\{v\ne v_*\}$,

because it is $\int\psi(v,v_*,R\omega)b(\omega\cdot e_1)d\bar\sigma(\omega)$ with a rotation $R=R(\hat{\mathsf g})$, $Re_1=\hat{\mathsf g}$, that can be chosen locally continuous.

**Lemma 6.0 (where $b$ vanishes).** *Let $F\in L^1(S^2)$ and $F(\omega)=F(\sigma)$ for almost all $(\omega,\sigma)$ with $b(\omega\cdot\sigma)>0$. Then $F$ is constant almost everywhere. Consequently, if $\mathcal D(\hat f)=0$ for a probability density $\hat f$, then $\hat f'\hat f_*'=\hat f\hat f_*$ for almost all $(v,v_*,\sigma)$; and if $\mathcal D(\hat f)<\infty$ and $A=\{\hat f>0\}$, then for almost all $(v,v_*,\sigma)$: $v,v_*\in A$ if and only if $v',v_*'\in A$.*

*Proof.* Multiply by $b(\omega\cdot\sigma)$ and integrate over $\sigma$: $F(\omega)=\int b(\omega\cdot\sigma)F(\sigma)d\bar\sigma$. By the Funk–Hecke formula the projection $F_k$ of $F$ to the spherical harmonics of degree $k$ satisfies $F_k=\lambda_kF_k$, $\lambda_k=\frac12\int_{-1}^1b(t)P_k(t)dt$. For $k\ge1$ the Legendre polynomial satisfies $|P_k|<1$ on $(-1,1)$, so $|\lambda_k|<1$ and $F_k=0$. Hence $F$ is constant. For the consequences use the coordinates $\mathsf c,|\mathsf g|$, $\omega=\hat{\mathsf g}$: for almost all $(\mathsf c,|\mathsf g|)$ apply the first part to $F(\omega)=\hat f(\mathsf c+\frac{|\mathsf g|}2\omega)\hat f(\mathsf c-\frac{|\mathsf g|}2\omega)$, which is in $L^1(S^2)$, resp. to the indicator function of $\{F>0\}$. $\square$

**6.1. Lemma 6.1 of A2 holds for $\mathcal D$ and $b_n$ as in Section 3 here.** (*A narrow limit $\mu$ of probability densities $\hat f_k$ with $\liminf\mathcal D_k(\hat f_k)<\infty$ is a Dirac mass or absolutely continuous; in the second case $\mathcal D(\hat f)\le\liminf\mathcal D_k(\hat f_k)$.*) Changes in the proof: Put $m_k=\chi\,b(\sigma\cdot\hat{\mathsf g})\hat f_k(v)\hat f_k(v_*)dvdv_*d\bar\sigma$ (times $\mathbf 1_\Sigma$ in the case of $(E_n)$) and $m=\chi\,b\,\mu(dv)\mu(dv_*)d\bar\sigma$. By (6.1) and $\operatorname{supp}\chi\subset\{\mathsf g\ne0\}$, $m_k\to m$ and $T_\#m_k\to T_\#m$ weakly. As in A2 $\mathcal H(m|T_\#m)\le4\sup\frac\chi{|\mathsf g|^\gamma}\liminf\mathcal D_k(\hat f_k)<\infty$, hence $m\sim T_\#m$ (same null sets), and for the first components $w_\chi\mu\sim Q_{\chi b}^+(\mu,\mu)$ with $w_\chi=\int\chi\,\mu(dv_*)$ (because $\int b\,d\bar\sigma=1$) and with $Q_{\chi b}^+(\mu,\mu)$ the law of $v'$ under $\chi b\,\mu\otimes\mu\otimes d\bar\sigma$. If $\mu$ is not a Dirac mass, we get as in A2 $\mu\sim\mu_1:=Q^+_{\bar\chi b}(\mu,\mu)$ and $\mu\sim Q_{\bar\chi b}^+(\mu_1,\mu_1)$. Since $b\le b_1$, $\mu_1\le b_1\tilde\mu_1$ with $\tilde\mu_1=Q^+_{\bar\chi}(\mu,\mu)$, a mixture of uniform measures on spheres of positive radius, and $Q_{\bar\chi b}^+(\mu_1,\mu_1)\le b_1^3Q^+_{\bar\chi}(\tilde\mu_1,\tilde\mu_1)$. The last measure is absolutely continuous by the proof in A2. So $\mu$ is absolutely continuous. For the last statement take $\chi=|\mathsf g|^\gamma\chi_i$ with $0\le\chi_i\uparrow1$. $\square$

**6.2. Lemma 6.2 (new form).** *Let $f_k\ge0$ be axisymmetric densities on $V_{n_k}$, $n_k\to\infty$ (or on $\mathbb R^3$, with $D$ instead of $D_{n_k}$), with $\rho_k\to\infty$, $\hat f_kdv\to\delta_0$ narrowly, and $\sup_k\int_{|v|\ge w}f_kdv<\infty$ for every $w>0$. If there are a compact set $U\subset\{\xi\ne0\}$ and $c_U>0$ with $\int_Uf_kdv\ge c_U$ for all $k$, then $D_{n_k}(f_k)\to\infty$.*

*Proof.* Let $U\subset\{|\xi|\ge r,\ |v|\le R_U\}$, $0<\epsilon<\frac r4$, $\mathcal U=\{v\in U,|v_*|<\epsilon\}$, $A=ff_*b_n$, $B=f'f_*'b_n$ with $f=f_k$, $n=n_k$. For large $k$ (3.2) gives $p_n\ge\frac{c_b}2$ for $v\in U$, $|v_*|<\epsilon$, so $A(\mathcal U)\ge\frac{c_b}2(\frac r2)^\gamma c_U\int_{|v_*|<\epsilon}f_*\ge c'\rho_k$, where $c'>0$ does not depend on $\epsilon$ and $k$. By the change of variables $T$
$$B(\mathcal U)=\iiint ff_*b_n\mathbf 1\{v'\in U,|v_*'|<\epsilon\}\,d\bar\sigma dvdv_* .$$
On this set $\frac r2\le|\mathsf g|=|v'-v_*'|\le R_U+r$ and $S\ge|v'|^2\ge r^2$, so $\max(|v|,|v_*|)\ge\frac r2$; and for given $v,v_*$ the set $\{\sigma:|v_*'|<\epsilon\}$ has measure at most $C\epsilon^2/|\mathsf g|^2$. Hence $B(\mathcal U)\le C(r,R_U)b_1\epsilon^2\cdot2\rho_k\int_{|v|\ge r/2}f_kdv\le C''\epsilon^2\rho_k$ with $C''$ independent of $\epsilon$, $k$. By the log-sum inequality $4\rho_kD_{n_k}(f_k)\ge A(\mathcal U)\big(\log\frac{A(\mathcal U)}{B(\mathcal U)}-1\big)\ge c'\rho_k\big(\log\frac{c'}{C''\epsilon^2}-1\big)$ for small $\epsilon$. Divide by $\rho_k$; $k\to\infty$, then $\epsilon\to0$. $\square$

**6.3. The class $\mathcal X_H$ (new definition).** Let $\mathcal X_H$ be the set of all axisymmetric mild solutions $f\ge0$ of $\xi\partial_sf=g-\alpha f$ on $\mathbb R$ such that for almost every $s$ the fluxes of $f(s,\cdot)$ are $J$, $\rho(s)<\infty$, the bounds (5.6) hold for all $l\in\mathbb Z$ and $q\in\mathbb N$, and $\int_{\mathbb R}D(f(s))ds\le H$. *Convergence* is defined as in A2: narrow convergence of $f_k(s,\cdot)dv$ for almost every $s$.

(5.7) follows from (5.6), so it holds in $\mathcal X_H$. We shall use, with $C_J$ depending only on $J,\gamma,b$ and for $0<r\le1\le B$,

(6.2) $\displaystyle\int_{|v|>B}|v|^3f\,dv\le\frac{C_J}B,\qquad\int_{|\xi|<r}|\xi||v|^2f\,dv\le\int_{|v|\le\sqrt r}|v|^3f\,dv+r\int_{|v|>\sqrt r}|v|^2f\,dv\le C_J\sqrt r .$

**Proposition 6.3 (new form).** *Let $(f_k)$ be a sequence of one of the types: (I) $f_k$ is a regular orbit of $(E_{n_k})$, $n_k\to\infty$, with $\int_{\mathbb R}D_{n_k}(f_k(s))ds\le H$; (II) $f_k\in\mathcal X_H$. Then a subsequence converges to some $f\in\mathcal X_H$.*

*Proof.* In type I the bounds (5.6) for given $q$, and (6.2), hold for all large $k$ and *all* $s$, by Proposition 5.2. The tail sets $\mathcal G_k^B$ of A2 are not needed. We follow the steps of A2.

*Step 1* (vague convergence $f_k(s,\cdot)dv\to f(s,dv)$ on $\{\xi\ne0\}$ for every $s$, after passing to a subsequence): unchanged; on $\operatorname{supp}\psi\subset\{|\xi|\ge r,|v|\le B\}$ we have $\alpha_k\le B^\gamma+\Lambda^{\gamma/2}+1$.

*Step 2 (i): for $S,\epsilon_1>0$ there is $K$ with $|\{|s|\le S:\rho_k(s)>K\}|\le\epsilon_1$ for all large $k$.* If not, then for a subsequence and some $K_k\to\infty$ the sets $\{|s|\le S:\rho_k>K_k,\ D_k(f_k(s))\le\frac{2H}{\epsilon_1}\}$ have measure at least $\frac{\epsilon_1}2$. Fix $s$ in their limsup, and a subsequence (depending on $s$) along which $s$ belongs to them and $\hat f_k(s,\cdot)dv\to\mu$ narrowly (second moments are bounded by $\Lambda$). Then $\int\xi^2d\mu\le\liminf\frac P{\rho_k}=0$ and $\mathcal D_k(\hat f_k)\le\frac{D_k}{\rho_k}\to0$; so by 6.1 and axisymmetry $\mu=\delta_0$. By (5.7) $\int_{|v|\ge w}f_kdv\le w^{-2}C_J(1+\log^+\frac1w)$. If $f(s,\cdot)\ne0$ on $\{\xi\ne0\}$, Lemma 6.2 applies with a compact neighbourhood $U$ of a point of its support and gives $D_k\to\infty$, a contradiction. So $f_k(s,\cdot)dv\to0$ vaguely on $\{\xi\ne0\}$. But by (6.2)
$$E=\int\xi|v|^2f_kdv\le\int_{|\xi|\ge r,|v|\le B}|v|^3f_kdv+C_J\sqrt r+\frac{C_J}B .$$
Choose $r,B$ such that the last two terms are at most $\frac E2$ and let $k\to\infty$: $E\le\frac E2$, a contradiction.

*(ii): for $S,\epsilon,\epsilon_1>0$ there is $r>0$ with $|\{|s|\le S:\int_{|\xi|<r}\hat f_k\,dv\ge\epsilon\}|\le\epsilon_1$ for all large $k$.* If not, there are, for a subsequence, $r_k\to0$, a number $K$ from (i) and $s$ with $\int_{|\xi|<r_k}\hat f_k(s,v)dv\ge\epsilon$, $\rho_k(s)\le K$, $D_k(f_k(s))\le C(H,\epsilon_1)$, $\hat f_k(s,\cdot)dv\to\mu$. Then $\mu(\{\xi=0\})\ge\epsilon$, $\mathcal D_k(\hat f_k)\le D_kP/j^2$ is bounded, so by 6.1 $\mu=\delta_0$. But $P=\int\xi^2f_k\le K\int_{|v|\le B}\xi^2\hat f_kdv+\frac{C_J}{B^2}\to\frac{C_J}{B^2}$, a contradiction for $B$ large.

*Step 3* (narrow convergence for almost every $s$, and $f(s,\{\xi=0\})=0$): unchanged, with $\int_{|v|>B}f_kdv\le\frac{C_J}{B^3}$.

*Step 4* (density, fluxes, bounds). By 6.1 and Fatou's lemma, for almost every $s$ the measure $\hat f(s,\cdot)$ is a Dirac mass or has a density, and in the second case $D(f(s))\le\liminf D_k(f_k(s))$, whose integral is at most $H$. The fluxes pass to the limit for every $s$ with narrow convergence, by (6.2). A Dirac mass has $E=\frac{P^2}j$, which contradicts (3.1) of A2. So $f(s,\cdot)$ has a density, the boundaries of the shells are null sets, and (5.6) passes to the limit.

*Step 5* (equation). Let $\psi\in C_c(\{\xi\ne0\})$. For almost every $s$, $\hat f_k\otimes\hat f_k\to\hat f\otimes\hat f$ narrowly, with bounded second moments, and since $\hat f$ has a density,

(6.3) $\displaystyle\lim_{\eta\to0}\limsup_k\iint_{|\mathsf g|\le\eta}\hat f_k\hat f_{k*}dvdv_*=0 .$

On $\{|\mathsf g|\ge\eta,|v|+|v_*|\le B'\}$ we have $1-p_n\le b_1(1-\tau)+\frac{4b_1}{n\eta}\to0$ uniformly. So
$$\int\psi\alpha_kf_kdv=\rho_k\iint\psi(v)|\mathsf g|^\gamma p_n\hat f_k\hat f_{k*}+\kappa\int\psi f_k\ \to\ \int\psi\alpha f\,dv,\qquad\int\psi g_kdv=\rho_k\iint\hat f_k\hat f_{k*}|\mathsf g|^\gamma\int_\Sigma\psi(v')b\,d\bar\sigma+\kappa\int\psi M_n[f_k]\ \to\ \int\psi g\,dv .$$
For the first one the integrand is dominated by $\|\psi\|_\infty(|v|^\gamma+|v_*|^\gamma)$ with $|v|$ bounded. For the second one the function $G(v,v_*)=|\mathsf g|^\gamma\int\psi(v')b(\sigma\cdot\hat{\mathsf g})d\bar\sigma$ is continuous for $v\ne v_*$ by (6.1), and bounded, because $\bar\sigma\{|v'|\le B\}\le C\min(1,B^2/|\mathsf g|^2)$ if $\operatorname{supp}\psi\subset\{|v|\le B\}$; near the diagonal use (6.3). Moreover $\kappa\int M_n[f_k]dv\le\kappa_nn^2P\to0$. The rest of Step 5 (equi-integrability of $\int|\psi|g_kdv$ in $s$, from $f'f_*'\le Lff_*+\frac L{(L-1)\log L}(f'f_*'-ff_*)\log\frac{f'f_*'}{ff_*}$ with the weight $b_n$; Vitali's theorem; passage to the limit in the equation) is unchanged. $\square$

**6.4. Lemmas 6.4, 6.5 and 6.6 of A2 hold for the kernels considered here.**

*Lemma 6.4* ($f\in\mathcal X_H$, $D(f(s))=0$ for almost every $s$ imply $f\equiv M_-$ or $f\equiv M_+$): by Lemma 6.0 $\hat f'\hat f_*'=\hat f\hat f_*$ almost everywhere; the rest is unchanged.

*Lemma 6.5* ($\hat f_kdv\to\hat fdv$ narrowly and $\mathcal D(\hat f_k)\to0$ imply $\hat f_k\to\hat f$ in $L^1$). In the proof put $m_k=\chi b\,\hat f_k\hat f_{k*}dvdv_*d\bar\sigma$ and $h_k=Q_{\chi b}^+(\hat f_k,\hat f_k)$; the first marginal of $m_k$ is still $w_k\hat f_k$, $w_k=\int\chi\hat f_{k*}dv_*$, and (6.1) of A2, $\|w\hat f_k-h_k\|_1\to0$, holds. In the continuity property the function $\Xi(z)\in L^1(\mathbb R^3)$ is now defined with three factors $b$ (one for each of the three collisions). If $b$ is continuous, the proof in A2 applies. For a general $b$ let $\tilde b$ be continuous with $0\le\tilde b\le b_1$. Replacing $b$ by $\tilde b$ changes $\Xi(z)$ in $L^1$ by at most $C\|b-\tilde b\|_{L^1(-1,1)}$, uniformly in $z$; so $\Xi$ is a uniform limit of bounded continuous maps. The conclusion is unchanged, because it only uses $w$, $w^0$, (6.1) and the continuity property.

*Lemma 6.6* ($\mathcal D(\hat f)<\infty$ implies $\hat f>0$ almost everywhere): by Lemma 6.0 the property of the set $A=\{\hat f>0\}$ used in A2 holds for almost all $(v,v_*,\sigma)$, also where $b=0$; the rest of the proof does not involve the kernel.

---

## 7. Existence for the truncated equations: the changes in A2, Section 7

**Proposition 7.1.** *Proposition 7.1 of A2 holds for $(E_n)$ of Section 3: for $n\ge n_0(J)$ there are exactly two equilibria $M_\pm^n$ with fluxes $J$, $M_\pm^n\to M_\pm$ narrowly, and a regular orbit $f_n$ with $f_n(\mp\infty)=M_\mp^n$ in $L^2(V_n)$ and $\int_{\mathbb R}D_n(f_n)ds\le H:=h(M_-)-h(M_+)+1$.*

Here $n$ is fixed and constants may depend on $n$. The proof in A2 uses the collision kernel only through the following facts.

1. *Symmetries of $b_n$* (invariance under $(v,v_*,\sigma)\to(v_*,v,-\sigma)$, $\sigma\to-\sigma$ and $T$). They hold because $b$ is even and $T$ preserves $\sigma\cdot\hat{\mathsf g}$. Hence the conservation laws, (3.6) and the formula for the linearization in 7.5 are the same.

2. *7.1(b), bounds for the gain.* $0\le b_n\le b_1(2n)^\gamma\leq C$; so $Q_n^+(f,h)$ is at most a constant times the gain term with the kernel $\mathbf 1$, for which the proof in A2 gives (7.1) for $1\le p<3$.

3. *7.1(c), compactness of the gain.* The kernel is now
$$K_\psi(v,v_*)=|\mathsf g|^\gamma\int b(\sigma\cdot\hat{\mathsf g})\mathbf 1_V(v')\mathbf 1_V(v_*')\psi(v')\,d\bar\sigma ,$$
and we have to show that $\{K_\psi:\|\psi\|_\infty\le1\}$ is relatively compact in $L^2(V\times V)$. If $b$ is replaced by $\tilde b$, then $K_\psi$ changes by at most $\frac12(2n)^\gamma\|b-\tilde b\|_{L^1(-1,1)}$, uniformly. So we may assume that $b$ is a polynomial, and then that $b(t)=t^k$. As $(\sigma\cdot\hat{\mathsf g})^k$ is a sum of terms $c_\beta\hat{\mathsf g}^\beta\sigma^\beta$, and multiplication by the bounded function $|\mathsf g|^\gamma\hat{\mathsf g}^\beta$ preserves relative compactness, it is enough to consider
$$\mathcal A_\beta[h_1,h_2](x,R)=\int\sigma^\beta h_1(x+R\sigma)h_2(x-R\sigma)\,d\bar\sigma .$$
The Fourier transform of $\mathcal A_\beta[h_1,1](\cdot,R)$ is $\hat h_1(k)\,\mathsf m_\beta(Rk)$, $\mathsf m_\beta(k)=\int\sigma^\beta e^{ik\cdot\sigma}d\bar\sigma$, and $|\mathsf m_\beta(k)|+|\nabla\mathsf m_\beta(k)|\le C_\beta(1+|k|)^{-1}$. So $\mathcal A_\beta[h_1,1]$ is bounded in $H^1(dx\,dR)$ for $\epsilon\le R\le n$, $\|h_1\|_2\le C$. The rest of 7.1(c) (from $\mathcal A[h_1,1]$ to $\mathcal A[h_1,h_2]$ by $x-R\sigma=2x-(x+R\sigma)$, small $R$) is unchanged.

4. *7.1(d), absorption.* $\alpha[f](v)=\int|\mathsf g|^\gamma p_n\hat f_*dv_*+\kappa_n$ has a bounded kernel, and $\kappa_n\le\alpha[f]\le C$.

5. *The relaxation term $\kappa_n(M_n[f]-f)$, $\kappa_n>0$.* The value of $\kappa_n$ is not used. This term gives the lower bound of $\mathcal G^N$, the matrix for $b^N$ (7.2), the coercivity (7.3) and the fact that $D_n(f)=0$ implies $f=M_n[f]$ (7.4). So zeros of $b$ cause no problem here.

6. *7.4.* The convergence of equilibria of $(E_n)$ to $M_\pm$ as $n\to\infty$ follows from Proposition 6.3 (new form, type I, $H=0$) and Lemma 6.4.

Sections 7.2, 7.3 (with (7.1) and the bound for $h_N$), 7.5 and 7.6 (the index argument) are unchanged. $\square$

---

## 8. Proof of Theorem 7

Let $f_n$ be the orbits of Proposition 7.1. Proposition 5.2 and Proposition 6.3 apply to all sequences $f_{n_k}(s_k+\cdot)$. Sections 8.1–8.4 of A2 use only Proposition 6.3, Lemmas 6.1, 6.4 and 6.5, Proposition 7.1, $\rho\ge j^2/P$ and the function $U_f(s)=\int_s^{s+1}\frac j\rho ds'$. So they give a solution $f\in\mathcal X_H$ in the variable $s$ that converges to $M_\mp$ as $s\to\mp\infty$ in the sense of (c). (For Step 5 in 8.4 note that $g=\alpha M_\pm$ for a Maxwellian.) Section 8.5 (return to $x$) uses only $\frac1\rho\le\frac P{j^2}$ and $U_f(\pm\infty)=u_\pm>0$ and is unchanged. $f>0$ almost everywhere by Lemma 6.6. (b) is (5.6) and (5.7); an interval $[\lambda,4\lambda)$ meets at most two shells. (a) and (c) are as in A2. $\blacksquare$

---

## 9. Bearing on the question, remarks, what stays open

1. The sheet asks for shock profiles "for hard spheres, or more generally hard cut-off potentials" at every Mach number. A2 and Theorem 7 together give existence for all kernels $|v-v_*|^\gamma b(\cos\theta)$, $0\le\gamma\le1$, $b$ bounded, $b\ge0$, $b\not\equiv0$. No smallness of the shock and no lower bound for $b$ is assumed.
2. *The difficulty for $\gamma<1$ and how it is avoided.* In A2, Lemma 5.1, the absorption $\int|v|\varphi f$ controls the flux $\int\xi\varphi f$. For $\gamma<1$ the absorption is only $\int|v|^\gamma\varphi f$. In a shell $|v|\sim4^l$ the flux is still controlled if one integrates over windows of length $4^{l(1-\gamma)}$; what is lost is the control of the flux by *faster* particles. Since the test function $(|v|^2-B^2)_+^{5/4}$ vanishes for slow particles, this gives an inequality for the shell $l+1$ in terms of faster shells and of a gain with the factor $\Lambda'4^{-2l}$. For the truncated equation there are finitely many shells, and the sum over all of them with weights $4^{ql}$, $q$ large, closes. The bound does not depend on the number of shells.
3. *Energy per particle.* $\int|v|^2\hat f\,dv\le C_0(P/j)^2$ holds with a constant that does not depend on the Mach number. At the end states $\int|v|^2\hat f=u_\pm^2+3T_\pm\le3\big(u_\pm+\frac{T_\pm}{u_\pm}\big)^2=3(P/j)^2$, so the bound has the right order.
4. *Where cut-off and boundedness of $b$ are used.* The density of $\xi'$ is at most $b_1/|\mathsf g|$ (emission into $|\xi|<r|v|$); $\alpha(v)<\infty$; 7.1(b) and (c). For $b\in L^p(-1,1)$, $p>1$, one can try Hölder's inequality in the emission estimate, $\min(b,k)$ in the lower bounds and $\min(b,n)$ in $(E_n)$; this has not been written down and nothing is claimed.
5. *Soft potentials $\gamma<0$.* Slow particles are absorbed at the rate $(\int|v|^2\hat f)^{\gamma/2}$ and not at the rate $|v|^\gamma$, so our proof of the shell inequality (4.3) breaks down for slow shells; and $|\mathsf g|^\gamma$ is singular at $\mathsf g=0$, so weak convergence is not enough to pass to the limit in $\alpha f$. Nothing is claimed.
6. As in A2: uniqueness, stability, monotonicity, smoothness and the rate of convergence are open. The proof gives no explicit constants.

## 10. Literature

*Weak shocks.* Hard potentials with cut-off: R. Caflisch, B. Nicolaenko, Comm. Math. Phys. 86 (1982) 161–194. Hard spheres: T.-P. Liu, S.-H. Yu, Comm. Math. Phys. 246 (2004) 133–179 (positivity), and later papers quoted in A2. Cut-off potentials in the full range $-3<\gamma\le1$, small amplitude, also for binary mixtures: R. Duan, Z. Li, Z. Zhang, arXiv:2608.23056 (2026). Without cut-off, small amplitude: arXiv:2411.00971. We found no existence theorem at large amplitude for any of these kernels (searches of 22 December 2026).
*Tools that are not ours.* Povzner's inequality in the form (5.2) for convex powers (A. Povzner; L. Desvillettes; B. Wennberg; S. Mischler, B. Wennberg); compactness of the gain term (P.-L. Lions; B. Wennberg; here only for a bounded kernel); Funk–Hecke formula; for the rest see A2, Section 10. For stationary solutions in a slab with $0\le\gamma\leq1$ and large data see L. Arkeryd, A. Nouri, Ann. Fac. Sci. Toulouse Math. (6) 9 (2000) 375–413; they use the mass coordinate and entropy production.
*Verdict.* Theorem 7: NEW AS FAR AS WE CAN TELL. We have not found the shell inequality (4.3) or the summation in Lemma 5.1 in the literature.

## 11. Steps that an auditor should attack hardest

1. Lemma 3.1: the lower bound $c_b\tau$ for the $b$-mass of the band $\{|z|\le\tau\}$ when $b$ vanishes on a large set.
2. Lemma 4.1: the time scale $n^{1-\gamma}$, the set $\Sigma'$, and (4.1) for $|v|\le\frac n2$ close to the hole $|\xi|<\frac1n$.
3. Lemma 4.2: the averaging over rotations, the three cases in (4.4), the geometric weights in $m-l$, and the short times (ii.3); no logarithm of $n$ may survive in $C_0$.
4. Lemma 5.1: (5.3) for kernels $b$ that vanish near $z=0$; the absorption of $[F]$ in Step 2; the summation in Step 3 (it needs that $\mathcal Y$ is finite, which is true only for the truncated equation, but gives a bound independent of $n$).
5. Proposition 5.2: the order of the choices ($q$, then $c_q,l_0(q)$, then $r(q)$, then $n_0(J,q)$), and the bound for $\Lambda'$ (the number of shells between $\frac18\sqrt{\Lambda'}$ and $4^{l_0}$ is bounded).
6. Section 6: Lemma 6.0, the mixture argument for $b\ge0$, Lemma 6.2 without the bound $\int|v|^2f\le C_0P$, Step 5 for $\gamma=0$ (diagonal $v=v_*$).
7. Section 7, item 3.

## 12. Proposed text for the sheet (LaTeX)

```latex
\paragraph{Hard cut-off potentials and Maxwell molecules (existence).}
\begin{theorem}
Let $0\le\gamma\le1$ and let $b\ge0$ be bounded, measurable and not zero almost everywhere on $[-1,1]$. Let $M_-$, $M_+$
be Maxwellians on $\mathbb R^3$ with parameters $(\rho_\pm,u_\pm,T_\pm)$ that satisfy the jump conditions, $u_->0$,
$u_-^2>\frac53T_-$. Then the Boltzmann equation $v_1\partial_xf=Q(f,f)$ with the kernel
$|v-v_*|^\gamma b(\cos\theta)$ has a mild solution $f>0$ on $\mathbb R\times\mathbb R^3$ with constant fluxes
$\int v_1(1,v_1,|v|^2)f\,dv=(j,P,E)$, finite total entropy production, and $f(x,\cdot)\to M_\pm$ as $x\to\pm\infty$.
Moreover $\int|v|^2f\,dv\le C_0(P/j)^2\int f\,dv$ for almost every $x$, with $C_0=C_0(\gamma,b)$ independent of the Mach number, and
$\sup_x\int|v|^pf\,dv<\infty$ for every $p>2$.
\end{theorem}

\emph{Idea of the proof.} As for hard spheres, but the a priori bounds are proved for each dyadic shell
$\{4^l\le|v|<4^{l+1}\}$ of speeds separately. In the coordinate $ds=\rho\,dx$ a particle of speed $|v|$ has the free path
$|v|^{1-\gamma}$. Particles with $|v_1|<r|v|$ are created near their position, by collisions with total energy
at least $|v|^2$; this gives the bound $C_0P$ for the energy in each shell. For a fast shell the flux of
$(|v|^2-B^2)_+^{5/4}$, averaged over a free path, is controlled by the absorption, up to the flux of still faster shells and
a gain with a small factor. For a truncated equation one can sum over all fast shells; the result does not depend on the
truncation and says that the energy of the shells decays faster than any power of the speed.

\emph{What remains.} Uniqueness, regularity, monotonicity and stability of strong profiles; soft potentials; kernels without
angular cut-off.
```

## Errata after the audit

*Added on 22 December 2026, 07:39 PT. The version that was audited and is quoted in the reports has the md5 7f5aa000f9332ac1f1e448bb27e1e33e; nothing above this line was changed.*

The hostile audit (`audit_hostile_A3.md`, 06:19 PT) and the blind reconstruction of level 1 (`blind_reconstruction_A3.md`, 06:35 PT; a complete proof of its own) confirm Theorem 7. No step of the proof changes. The status line at the top is superseded: Theorem 7 is **verified**. W1–W5 are the numbers of the audit; all of them concern the wording of Sections 9, 10 and 12.

1. **W1 (which kernels).** Read "$|v-v_*|^\gamma b(\cos\theta)$, $0\le\gamma\le1$, with bounded $b$ (hard potentials and Maxwell molecules with Grad's cut-off)" instead of "hard potentials with angular cut-off". Many authors require only $b\in L^1$; this case is not covered, nor are kernels that are not products (Section 4(B) of the audit is a remark, not a proof).
2. **W2.** "$f>0$ almost everywhere"; the bounds hold for almost every $x$.
3. **W3.** "$f(x,\cdot)\to M_\pm$" has the meaning of A2, Theorem 5(c). (Supplement 4(A) of the audit, convergence for every $x$ with the weights $\xi^2(1+|v|^q)$ and $|\xi||v|^2$, has not been checked by a second reader and is not recorded.)
4. **W4 (what remains open for $\gamma<1$).** A bound of $\rho$ that is uniform in $x$; continuity in $x$ with values in $L^1((1+|v|^2)dv)$ and convergence in this space; Gaussian bounds; smoothness and rates; unbounded $b$; uniqueness, monotonicity, width, stability. It is not shown that for weak shocks the profile is the one of Caflisch and Nicolaenko.
5. **W5 (literature).** Add T.-P. Liu, S.-H. Yu, Arch. Ration. Mech. Anal. 209 (2013) 869–997, and Problem 4.3 (D. Wynter) of the list "Integro-differential equations in many-particle interacting systems" of the American Institute of Mathematics, which asks for travelling waves of large amplitude without fixing the kernel.
