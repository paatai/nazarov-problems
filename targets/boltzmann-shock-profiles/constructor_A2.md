Curated by Paata Ivanisvili

# Shock profiles of the Boltzmann equation for hard spheres at every Mach number (N183)

Constructor A, second report. Started 04:05 PT, complete 05:05 PT, Tuesday 22 December 2026. The first report `constructor_A.md` treats the BGK equation; from it only Section 3 (3.1–3.3 and 3.5, finite systems) and Lemma 4.1 (jump conditions) are used here.

**Status: PROVED (audit and blind reconstruction pending).** For the Boltzmann equation of hard spheres in $\mathbb R^3$ a positive shock profile exists for every pair of Maxwellians that satisfies the jump conditions and the Lax condition, i.e. at every Mach number larger than $1$. The profile is a mild solution; all three fluxes are constant, and the energy density is bounded by an absolute constant times the momentum flux.
**Not claimed:** uniqueness, stability, monotonicity, smoothness or pointwise bounds of the profile; convergence to $M_\pm$ in a stronger sense than stated; other collision kernels (Section 9).

---

## 1. Claim

*Notation.* $v=(\xi,v')\in\mathbb R\times\mathbb R^2$, $|v|^2=\xi^2+|v'|^2$, $e_1=(1,0,0)$. For $v,v_*\in\mathbb R^3$ and $\sigma\in S^2$ let
$$v'=\tfrac{v+v_*}2+\tfrac{|v-v_*|}2\sigma,\qquad v_*'=\tfrac{v+v_*}2-\tfrac{|v-v_*|}2\sigma .$$
(To avoid confusion the transverse part of $v$ is written $v_\perp$ from now on: $v=(\xi,v_\perp)$.) $d\bar\sigma$ is the normalized surface measure on $S^2$. The collision operator of hard spheres is, up to a constant factor that can be absorbed in $x$,
$$Q(f,f)=Q^+(f,f)-\nu(f)f,\quad Q^+(f,f)(v)=\int_{\mathbb R^3}\!\int_{S^2}|v-v_*|\,f(v')f(v_*')\,d\bar\sigma\,dv_*,\quad\nu(f)(v)=\int_{\mathbb R^3}|v-v_*|f(v_*)\,dv_* .$$
We look for $f(x,v)\ge0$ with

(1.1) $\xi\,\partial_xf=Q(f,f),\qquad x\in\mathbb R.$

*Mild solution:* $f\ge0$ is measurable on $\mathbb R\times\mathbb R^3$; for almost every $v$ the functions $Q^+(f,f)(\cdot,v)$ and $(\nu(f)f)(\cdot,v)$ are in $L^1_{loc}(\mathbb R)$, $f(\cdot,v)$ is (after a change on a null set) locally absolutely continuous, and (1.1) holds for almost every $x$.

> **Theorem 5.** Let $\rho_-,u_-,T_->0$ with $u_-^2>\frac53T_-$, let $(\rho_+,u_+,T_+)$ be the other solution of the jump conditions
> $$\rho_+u_+=\rho_-u_-,\quad\rho_+(u_+^2+T_+)=\rho_-(u_-^2+T_-),\quad u_+^2+5T_+=u_-^2+5T_-,$$
> and let $M_\pm(v)=\rho_\pm(2\pi T_\pm)^{-3/2}e^{-|v-u_\pm e_1|^2/2T_\pm}$. Put $j=\rho_-u_-$, $P=\rho_-(u_-^2+T_-)$, $E=\rho_-u_-(u_-^2+5T_-)$. Then (1.1) has a mild solution $f$ with $f>0$ almost everywhere and with the following properties.
> (a) $f$ depends on $v_\perp$ only through $|v_\perp|$, and for almost every $x$: $\int\xi f\,dv=j$, $\int\xi^2f\,dv=P$, $\int\xi|v|^2f\,dv=E$.
> (b) $\int|v|^2f(x,v)\,dv\le C_0P$ for almost every $x$, with an absolute constant $C_0$. The density $\rho(x)=\int f\,dv$ satisfies $\frac{j^2}P\le\rho(x)<\infty$ for almost every $x$, and $\rho\in L^1_{loc}(\mathbb R)$. The total entropy production $\frac14\int_{\mathbb R}\iiint|v-v_*|(f'f_*'-ff_*)\log\frac{f'f_*'}{ff_*}\,d\bar\sigma dv\,dv_*\,dx$ is finite.
> (c) $f(x,\cdot)\to M_-$ as $x\to-\infty$ and $f(x,\cdot)\to M_+$ as $x\to+\infty$ in the following sense: $\int\psi f(x,v)\,dv\to\int\psi M_\pm\,dv$ for every continuous $\psi$ with compact support in $\{\xi\ne0\}$; and for every $\epsilon>0$ the measure of the set of all $x\in[y,y+1]$ with $\|f(x,\cdot)-M_\pm\|_{L^1(\mathbb R^3)}>\epsilon$ tends to $0$ as $y\to\pm\infty$.

There is no smallness condition. By $x\to-x$, $\xi\to-\xi$ the same holds for shocks that move in the other direction.

## 2. Claim ledger and idea

| Claim | Tag |
|---|---|
| Section 3: mass coordinate, truncated equations $(E_n)$ | [proved] |
| Lemma 4.1: $\sup_x\int\lvert v\rvert^2f\,dv\le C_0P$, for hard spheres and for $(E_n)$, $n\ge n_0$ | [proved] |
| Lemma 5.1: moments of order $7/2$, uniformly in $n$ | [proved] |
| Proposition 6.1: compactness of solutions with bounded entropy production | [proved] |
| Proposition 7.1: $(E_n)$ has a shock profile | [proved] |
| Theorem 5 (Section 8) | [proved] |

*Idea.* Use the coordinate $s$ with $ds=\rho\,dx$; then the equation is $\xi\partial_sf=\rho^{-1}Q(f,f)$ and the mean free path is of order $1$ everywhere. (i) *Energy.* A particle with $|\xi|<r|v|$ is absorbed after a distance of order $|\xi|/|v|<r$, so it was created near its position; a collision of hard spheres distributes the new $\xi$ uniformly over an interval of length $|v-v_*|$ (Archimedes), so only a fraction $O(r)$ of the energy goes to such particles. The other particles have $|v|^2\le\xi^2/r^2$, and $\int\xi^2f=P$. Hence $\int|v|^2f\le P/r^2+Cr\sup\int|v|^2f$. (ii) *Energy flux.* For hard spheres the moments of order larger than $2$ are absorbed at a rate that controls their own flux; so no energy flux is lost at large velocities. (iii) *Compactness.* Away from $\xi=0$ the solutions have bounded variation in $s$. Bounded entropy production and lower semicontinuity of the relative entropy show that a weak limit of the velocity distributions is either a Dirac mass or absolutely continuous; so no mass concentrates on $\xi=0$. A dense and cold region would be crossed by fast particles, which carry the energy flux, and this costs infinite entropy. (iv) *Existence* for truncated equations: finite-dimensional approximation and the index argument of `constructor_A.md`, Section 3. (v) A limit of the profiles of the truncated equations could break into several pieces; each piece costs a fixed amount of entropy, all end states are $M_-$ or $M_+$, and one of the finitely many pieces goes from $M_-$ to $M_+$.

---

## 3. Mass coordinate, collision facts, truncated equations

Throughout, $j,P,E$ are the fluxes of Theorem 5, $J=(j,P,E)$, $a=P/j$, and

(3.1) $c_0:=E-P^2/j>0$, $\qquad$ and exactly two Maxwellians have the fluxes $J$, namely $M_-$ and $M_+$

(`constructor_A.md`, Lemma 4.1 with $\delta=2$; a Maxwellian with zero transverse mean velocity is meant). All functions of $v$ are *axisymmetric*: they depend on $\xi$ and $|v_\perp|$ only. $C,c>0$ are absolute constants, $C_J,c_J>0$ depend only on $J$; they may change from line to line.

**3.1. Mass coordinate.** For a solution with density $\rho(x)$ let $s=\int_0^x\rho$. In the variable $s$ (1.1) reads

(3.2) $\xi\,\partial_sf=g-\alpha f,\qquad g=\frac1\rho Q^+(f,f),\quad\alpha(v)=\int|v-v_*|\hat f(v_*)\,dv_*,\quad\hat f=\frac f\rho .$

We work with (3.2) and return to $x$ at the end of Section 8. The unknown is $f(s,v)$, $\rho(s)=\int f(s,v)dv$. *Mild solution* of (3.2) on $\mathbb R$: as in Section 1, with $g(\cdot,v),(\alpha f)(\cdot,v)\in L^1_{loc}(ds)$. If $\int\xi^2f\,dv=P$ and $\int\xi f\,dv=j$, then $j^2\le\rho P$, so

(3.3) $\rho\ge j^2/P$, $\qquad u:=j/\rho\in(0,a]$.

For $s\in\mathbb R$ and a density $f$ put $m_2=\int|v|^2f\,dv$ and
$$D(f)=\frac1{4\rho}\iiint|v-v_*|\,(f'f_*'-ff_*)\log\frac{f'f_*'}{ff_*}\,d\bar\sigma\,dv\,dv_*\in[0,\infty],\qquad \mathcal D(\hat f)=\tfrac14\iiint|v-v_*|(\hat f'\hat f_*'-\hat f\hat f_*)\log\frac{\hat f'\hat f_*'}{\hat f\hat f_*},$$
so $D(f)=\rho\,\mathcal D(\hat f)$. (The integrand is $0$ if both products are $0$ and $+\infty$ if exactly one is $0$.)

**3.2. Two facts on collisions.** For a pair $(v,v_*)$ let $\mathsf g=v-v_*$, $\mathsf c=\frac{v+v_*}2$, $S=|v|^2+|v_*|^2$.

(A) *Absorption.* If $\hat f$ is an axisymmetric probability density, then by convexity $\alpha(v)=\int|v-v_*|\hat f_*\ge|v-\int v_*\hat f_*|\ge|v_\perp|$. More generally $\int|v-v_*|\,q(v_*)\hat f_*\,dv_*\ge|v_\perp|\int q\hat f$ for every axisymmetric $q\ge0$. Moreover $\alpha(v)\le|v|+\int|v_*|\hat f_*$.

(B) *Emission.* For $\sigma$ uniform on $S^2$ the component $\sigma_1$ is uniform on $[-1,1]$. So the first component $\xi'=\mathsf c_1+\frac{|\mathsf g|}2\sigma_1$ of $v'$ is uniformly distributed on an interval of length $|\mathsf g|$; its density is at most $1/|\mathsf g|$. Also $|v'|^2\le|v'|^2+|v_*'|^2=S$. Hence for every measurable $\psi(\xi,w)\ge0$ and every density $f$

(3.4) $\displaystyle\frac1\rho\int Q^+(f,f)(v)\,\psi(\xi,|v|)\,dv=\iint f\hat f_*\,|\mathsf g|\int\psi(\xi',|v'|)\,d\bar\sigma\,dv\,dv_*\le\iint f\hat f_*\int_{\mathbb R}\sup_{|\eta|\le w\le\sqrt S}\psi(\eta,w)\,d\eta\,dv\,dv_* .$

**3.3. Truncated equations.** For $n\in\mathbb N$ let $V_n=\{v\in\mathbb R^3:|v|\le n,\ |\xi|\ge\frac1n\}$ and
$$b_n(v,v_*,\sigma)=|v-v_*|\,\mathbf 1\{v,v_*,v',v_*'\in V_n\},\qquad\Sigma=\Sigma(v,v_*)=\{\sigma:v',v_*'\in V_n\},\quad p_n(v,v_*)=\bar\sigma(\Sigma).$$
$Q_n$ is the operator with $b_n$ instead of $|v-v_*|$. It has the usual conservation laws and symmetries. For $f\ge0$ on $V_n$, $f\not\equiv0$, let $M_n[f](v)=e^{\alpha_0+\beta\xi-\kappa|v|^2}$ on $V_n$ with $\int_{V_n}(1,\xi,|v|^2)M_n[f]dv=\int(1,\xi,|v|^2)f\,dv$ (existence in Section 7). Let $\kappa_n=n^{-10}$. The equation $(E_n)$ for $f(s,\cdot)\geq0$ on $V_n$ is

(3.5) $\xi\,\partial_sf=g-\alpha f,\qquad g=\frac1\rho Q_n^+(f,f)+\kappa_nM_n[f],\qquad\alpha(v)=\int|v-v_*|\,p_n(v,v_*)\hat f_*\,dv_*+\kappa_n .$

Its fluxes $\int\xi(1,\xi,|v|^2)f\,dv$ do not depend on $s$. We only consider solutions with fluxes $J$. Then (3.3) holds and, since $|\xi|\ge\frac1n$, $\rho\le n^2P$. Put
$$D_n(f)=\frac1{4\rho}\iiint b_n(f'f_*'-ff_*)\log\frac{f'f_*'}{ff_*}\,d\bar\sigma dvdv_*+\kappa_n\int(M_n[f]-f)\log\frac{M_n[f]}f\,dv\ \ge0 .$$
A *regular orbit* of $(E_n)$ is a solution $f:\mathbb R\to L^{5/2}(V_n)$ of (3.5), axisymmetric, with fluxes $J$, bounded in $L^{5/2}(V_n)$ and bounded below by a positive constant (these bounds may depend on $n$). By (7.1) below $f$ is then Lipschitz in $s$ with values in $L^{5/2}$, and

(3.6) $\displaystyle\frac{d}{ds}\int\xi f\log f\,dv=-D_n(f(s)).$

*Size of $p_n$.* Let $d(v)=1-|v|^2/n^2\in[0,1]$ on $V_n$. With $R=|\mathsf c||\mathsf g|$ and $z=\sigma\cdot\mathsf c/|\mathsf c|$, uniform on $[-1,1]$, we have $|v'|^2=\frac S2+Rz$, $|v_*'|^2=\frac S2-Rz$. So $|v'|,|v_*'|\le n$ iff $|z|\le\tau:=\min\big(1,\frac{n^2-S/2}R\big)$. Since $R\le|\mathsf c|^2+\frac{|\mathsf g|^2}4=\frac S2\le n^2$ and $n^2-\frac S2=\frac{n^2}2(d+d_*)$, we have $\tau\ge\frac{d+d_*}2$. By (B) the conditions $|\xi'|,|\xi_*'|\ge\frac1n$ exclude a set of $\sigma$ of measure at most $\frac4{n|\mathsf g|}$. So

(3.7) $\tau\ge p_n(v,v_*)\ge\tau-\dfrac4{n|\mathsf g|},\qquad\tau\ge\dfrac{d(v)+d(v_*)}2 .$

(3.4) holds with $Q_n^+$ on the left side (the set $\Sigma$ only makes the left side smaller).

**3.4. Representation.** Let $f$ be a regular orbit of $(E_n)$. For $t>0$, with $s\mp t$ meaning $s-t$ if $\xi>0$ and $s+t$ if $\xi<0$,

(3.8) $\displaystyle f(s,v)=f(s\mp t,v)\,e^{-\frac1{|\xi|}\int_0^t\alpha(s\mp t',v)dt'}+\int_0^t\frac{g(s\mp t',v)}{|\xi|}\,e^{-\frac1{|\xi|}\int_0^{t'}\alpha(s\mp t'',v)dt''}dt'.$

---

## 4. The energy bound

**Lemma 4.1.** *There are an absolute constant $C_0$ and $n_0=n_0(J)$ such that for $n\ge n_0$ every regular orbit of $(E_n)$ satisfies $\sup_s\int|v|^2f(s,v)\,dv\le C_0P$.*

*The mechanism for the full equation (3.2).* For $r\le\frac14$ the particles with $|\xi|\ge r|v|$ have energy at most $P/r^2$. For $|\xi|<r|v|$ we have $|v_\perp|\ge0.9|v|$, and by (A) and (3.8) with $t\to\infty$ their energy is at most $\int_0^\infty\int_{|\xi|<r|v|}\frac{|v|^2}{|\xi|}e^{-0.9|v|t/|\xi|}g(s\mp t,v)\,dv\,dt$. By (4.1) below with $c=0.9$ this is at most $Cr\sup_sm_2$. So $\sup m_2\le P/r^2+Cr\sup m_2$. For $(E_n)$ we need in addition that the cut-off $|v|\le n$ does not switch off the absorption.

*Proof.* *A computation.* Let $c,r\in(0,1]$ and for $t>0$ let $\psi_t(\eta,w)=\frac{w^2}{|\eta|}e^{-cwt/|\eta|}\mathbf 1\{|\eta|<rw\}$. Then for every density $f$ with $m_2=\int|v|^2f$

(4.1) $\displaystyle\int_0^\infty\iint f_t\hat f_{t*}\int_{\mathbb R}\sup_{w\le\sqrt S}\psi_t(\eta,w)\,d\eta\,dvdv_*\,dt\le\frac{20r}c\,\sup_t\int|v|^2f_t\,dv$

for every family $(f_t)_{t>0}$ of densities. Indeed, put $\eta=\sqrt S\,x$, $w=y|\eta|$. Then $\int\sup_w\psi_t\,d\eta\le S\,\beta(t)$, $\beta(t)=\int_{|x|\le r}|x|\sup_{1/r\le y\le1/|x|}y^2e^{-cyt}dx$, which does not depend on $S$. For fixed $x$ let $Y=1/|x|\ge1/r$. The supremum is at most $Y^2$ for $t\le\frac2{cY}$, at most $\frac4{c^2t^2}$ for $\frac2{cY}<t\le\frac{2r}c$, and at most $r^{-2}e^{-ct/r}$ for $t>\frac{2r}c$. So its integral over $t$ is at most $\frac{2Y}c+\frac{2Y}c+\frac1{rc}\le\frac{5Y}c$, and $\int_0^\infty\beta\,dt\le\frac{10r}c$. Finally $\iint f\hat f_*S=2m_2$.

*Step 1: absorption and frozen states.* Let $A(s)=\int d\,\hat f(s,v)dv\in[0,1]$. By (3.7) $|\mathsf g|p_n\ge\frac12|\mathsf g|d(v_*)-\frac4n$, so by (A)

(4.2) $\alpha(s,v)\ge\frac12|v_\perp|A(s)-\frac4n .$

*Claim. There are absolute constants $\epsilon_2\in(0,1)$ and $C$ such that for $n\ge n_0(J)$: if $I$ is an interval of length $t\le1$ and $\frac1t\int_IA\,ds<\epsilon_2$, then $t\le\dfrac{CP^2}{n^2j^2}$.*

Let $I'=\{s\in I:A(s)\le2\epsilon_2\}$, $|I'|\ge t/2$. Let $s\in I'$. The $\hat f$-measure of $\{|v|^2<\frac{n^2}2\}$ is at most $2A\le4\epsilon_2$. The $\hat f$-measure of $\{|\xi|\ge\frac n4\}$ is at most $\frac{16P}{n^2\rho}\le\frac{16P^2}{n^2j^2}\le\frac1{100}$ for $n\ge n_0$. So (with $\epsilon_2\le\frac1{100}$) the set $\mathcal V=\{|v|^2\ge\frac{n^2}2,\ |\xi|<\frac n4\}$, on which $|v_\perp|\ge0.66\,n$, has $\hat f(s,\cdot)$-measure at least $0.9$.
Consider a pair $v\in\mathcal V$, $v_*\in V_n$ such that the angle between $v_\perp$ and $v_{*\perp}$ lies in $[\frac\pi3,\frac{2\pi}3]$ (or $v_{*\perp}=0$); if $v_*$ is rotated about the axis this has probability $\frac13$. Then $|v_\perp\pm v_{*\perp}|^2\ge\frac34|v_\perp|^2$, so $|\mathsf g|\ge0.57\,n$ and $|\mathsf c_\perp|\ge0.28\,n$, while $|\mathsf c|\le n$. Write $\hat c=\mathsf c/|\mathsf c|$ and $\sigma=z\hat c+\sqrt{1-z^2}(\cos\vartheta\,p+\sin\vartheta\,q)$, where $p,q$ is an orthonormal basis of $\hat c^\perp$ with $q\perp e_1$ and $e_1\cdot p=|\mathsf c_\perp|/|\mathsf c|\ge0.28$. So $\sigma_1=z\hat c_1+\sqrt{1-z^2}\,\cos\vartheta\,(e_1\cdot p)$. If $|z|\le\frac12$ and $|\cos\vartheta|\ge0.8$, the second term has absolute value at least $0.19$, and it changes sign under $\vartheta\to\vartheta+\pi$; so $|\sigma_1|\ge0.19$ for at least one of the two angles. Hence the set $\Sigma'=\{\sigma:|z|\le\min(\tau,\frac12),|\sigma_1|\ge0.1\}$ has measure at least $c\tau$. For fixed $z$ the condition $|\xi'|<\frac1n$ or $|\xi_*'|<\frac1n$ restricts $\sigma_1$ to two intervals of length $\frac4{n|\mathsf g|}\le\frac8{n^2}$, and by the formula for $\sigma_1$ this is a set of angles $\vartheta$ of measure at most $\frac Cn$; so for $n\ge n_0$ the set $\Sigma'\cap\Sigma$ still has measure at least $c\tau$. It is symmetric under $\sigma\to-\sigma$, i.e. under $v'\leftrightarrow v_*'$, and $|\xi'|+|\xi_*'|\ge|\mathsf g||\sigma_1|\ge0.05\,n$. Therefore

(4.3) $\displaystyle|\mathsf g|\int_\Sigma|\xi'|e^{-3n/|\xi'|}d\bar\sigma\ \ge c\,n^2\tau\ \ge c\,n^2d(v_*).$

On the other side, let $I=[s_a,s_b]$. By (3.8) with $|\alpha|\le2n+1\le3n$ and $|I|\le1$,
$$P\ge\int_{\xi>0}\xi^2f(s_b,v)dv\ge\int_I\int_{\xi>0}\xi e^{-3n/\xi}g(s,v)\,dvds,\qquad P\ge\int_{\xi<0}\xi^2f(s_a,v)dv\ge\int_I\int_{\xi<0}|\xi|e^{-3n/|\xi|}g(s,v)\,dvds.$$
Add the two inequalities, use $g\ge\rho^{-1}Q_n^+(f,f)$ and (4.3) for the pairs described above:
$$2P\ge\int_{I'}\frac13\cdot0.9\cdot c\,n^2\int d(v_*)f(s,v_*)dv_*\,ds=c\int_{I'}\int(n^2-|v|^2)f(s,v)\,dv\,ds .$$
By the flux relations and Cauchy–Schwarz, for every $s$
$$n^2j-E=\int\xi(n^2-|v|^2)f\,dv\le\Big(\int\xi^2f\Big)^{1/2}\Big(\int(n^2-|v|^2)^2f\Big)^{1/2}\le P^{1/2}\Big(n^2\int(n^2-|v|^2)f\Big)^{1/2}.$$
So $\int(n^2-|v|^2)f\,dv\ge\frac{(n^2j-E)^2}{n^2P}\ge\frac{n^2j^2}{4P}$ if $n^2j\ge2E$, and $2P\ge c\,\frac t2\,\frac{n^2j^2}{4P}$. This proves the claim.

*Step 2: conclusion.* Let $\mathsf M=\sup_sm_2(s)<\infty$, fix $s$, and let $r\in(0,\frac14]$ be an absolute constant to be chosen. The part $|\xi|\ge r|v|$ of $m_2(s)$ is at most $P/r^2$. The part $|v|<\frac{20}{n\epsilon_2}$ is at most $\frac{400\rho}{n^2\epsilon_2^2}\le\frac{400P}{\epsilon_2^2}$. Consider $R_2=\{|\xi|<r|v|,\ |v|\ge\frac{20}{n\epsilon_2}\}$; there $|v_\perp|\ge0.9|v|$. Use (3.8) with $t=1$. Let $t_0=\frac{CP^2}{n^2j^2}$ be the number of the claim, $t_0<1$ for $n\ge n_0$. For $t\in(t_0,1]$ the claim, applied to $[s-t,s]$ and to $[s,s+t]$, and (4.2) give on $R_2$
$$\int_0^t\alpha(s\mp t',v)dt'\ge0.45\,|v|\epsilon_2t-\frac{4t}n\ge\tfrac14\epsilon_2|v|t .$$
(a) The contribution of $f(s\mp1,\cdot)$ is at most $2e^{-\epsilon_2/4r}\mathsf M$. (b) The contribution of $t'\in[0,t_0]$ is at most $2t_0\sup_{s'}\int_{|\xi|\ge1/n}\frac{|v|^2}{|\xi|}g(s',v)dv$. By (3.4) with $\psi=\frac{w^2}{|\eta|}\mathbf 1\{\frac1n\le|\eta|\le n\}$ and because $\int|v|^2M_n[f]=m_2$, this is at most $2t_0\,(8\log n+n\kappa_n)\,\mathsf M\le\frac{\mathsf M}{100}$ for $n\ge n_0(J)$. (c) The contribution of $t'\in[t_0,1]$ of the collisions is, by (3.4) and (4.1) with $c=\frac{\epsilon_2}4$ (once for each sign of $\xi$), at most $\frac{160r}{\epsilon_2}\mathsf M$; the term with $\kappa_nM_n[f]$ contributes at most $n\kappa_n\mathsf M$. Altogether
$$m_2(s)\le\frac P{r^2}+\frac{400P}{\epsilon_2^2}+\Big(2e^{-\epsilon_2/4r}+\frac{160r}{\epsilon_2}+\frac1{50}\Big)\mathsf M .$$
Choose $r$ (absolute) such that the bracket is at most $\frac12$ and take the supremum over $s$. $\square$

---

## 5. No energy flux is carried to infinity

By Lemma 4.1 and (3.3), for a regular orbit of $(E_n)$, $n\ge n_0$, $\int|v|^2\hat f\,dv\le\Lambda:=C_0P^2/j^2$ for all $s$.

**Lemma 5.1.** *There is $C_J$ such that for $n\ge n_0(J)$ every regular orbit of $(E_n)$ satisfies $\displaystyle\int_s^{s+1}\!\!\int|v|^{7/2}f(s',v)\,dv\,ds'\le C_J$ for all $s\in\mathbb R$.*

*Proof.* Let $b=B^2$ with $B^2=16\Lambda+1$, $\Phi(y)=(y-b)_+^{5/4}$, $\varphi(v)=\Phi(|v|^2)$, $\Psi(s)=\int\xi\varphi f\,dv$ and $\mathcal L(s)=\int|v|\varphi f\,dv$; so $|\Psi|\le\mathcal L$. By (3.5) and the symmetries of $b_n$
$$\Psi'=\iint_{|v_*|\le|v|}f\hat f_*\,|\mathsf g|\Big\{\int_\Sigma(\varphi(v')+\varphi(v_*'))d\bar\sigma-p_n(\varphi(v)+\varphi(v_*))\Big\}dv\,dv_*+\kappa_n\int(M_n[f]-f)\varphi\,dv .$$
Let $|v_*|\le|v|$. The function $z\mapsto\Phi(\frac S2+Rz)+\Phi(\frac S2-Rz)$ is even and nondecreasing in $|z|$, because $\Phi$ is convex; and $R\le\frac S2$. So its mean over $|z|\le\tau$ is at most its mean over $|z|\le1$, and this is at most $\frac2S\int_0^S\Phi(y)dy=\frac89\,\frac{(S-b)_+}S\Phi(S)\le\frac89\Phi(S)$. Hence $\int_\Sigma(\varphi(v')+\varphi(v_*'))d\bar\sigma\le\frac89\tau\Phi(S)$. With $S=|v|^2+|v_*|^2$, and since $S>b$ implies $|v|^2\ge\frac b2$, $\frac89\Phi(S)\le\frac{17}{18}\Phi(|v|^2)+C|v_*|^{5/2}\mathbf 1\{|v|^2\ge\frac b2\}$. Together with $p_n\ge\tau-\frac4{n|\mathsf g|}$:
$$|\mathsf g|\{\dots\}\le-\tfrac1{18}|\mathsf g|\,\tau\,\varphi(v)+\tfrac4n\varphi(v)+C|\mathsf g|\,|v_*|^{5/2}\mathbf 1\{|v|^2\ge\tfrac b2\}.$$
If $\varphi(v)>0$, then $|v|\ge B$, the set $\{|v_*|\le\frac12|v|\}$ has $\hat f$-measure at least $1-\frac{4\Lambda}{B^2}\ge\frac12$, and on it $|\mathsf g|\ge\frac12|v|$ and $\tau\ge\frac12d(v_*)\ge\frac38$. In the last term $|\mathsf g|\le2|v|$ and $\int_{|v_*|\le|v|}|v_*|^{5/2}\hat f_*dv_*\le|v|^{1/2}\Lambda$. So for $n\ge n_0(J)$
$$\Psi'\le-c\,\mathcal L+C\Lambda\int_{|v|^2\ge b/2}|v|^{3/2}f\,dv+\kappa_n\int M_n[f]\varphi\,dv\le-c\,\mathcal L+C_J ,$$
where we used that $|v|^{3/2}\le2|v|^2$ for $|v|^2\ge\frac b2\ge\frac12$, $m_2\le C_0P$ and $\kappa_n\int M_n\varphi\le\kappa_nn^{1/2}m_2$. Since $|\Psi|\le\mathcal L$, $\Psi'\le-c|\Psi|+C_J$. $\Psi$ is bounded on $\mathbb R$. If $\Psi(s_1)>C_J/c$ for some $s_1$, then $\Psi$ grows exponentially as $s\to-\infty$; if $\Psi(s_1)<-C_J/c$, then $\Psi\to-\infty$ exponentially as $s\to+\infty$. So $|\Psi|\le C_J/c$, and $c\int_s^{s+1}\mathcal L\,ds'\le\Psi(s)-\Psi(s+1)+C_J\le C_J'$. For $|v|\ge2B$ we have $|v|\varphi(v)\ge c|v|^{7/2}$, and for $|v|\le2B$ we have $|v|^{7/2}\le(2B)^{3/2}|v|^2$. $\square$

*Remark.* For the full equation (3.2) the same proof (with $\tau=p_n=1$) works for solutions for which $\Psi$ is finite and bounded. We shall not need this; the limits below inherit the bound by Fatou's lemma.

---

## 6. Compactness

**6.1. Weak limits of velocity distributions.** For a probability measure $\mu$ on $\mathbb R^3$ that is not a Dirac mass and $\chi\in C_b(\mathbb R^3\times\mathbb R^3)$, $\chi\ge0$, let $Q^+_\chi(\mu,\mu)$ be the law of $v'$ under $\chi(v,v_*)\mu(dv)\mu(dv_*)d\bar\sigma$ (a finite measure).

**Lemma 6.1.** *Let $\hat f_k$ be probability densities on $\mathbb R^3$ with $\hat f_k\,dv\to\mu$ narrowly, where $\mu$ is a probability measure. Let $\mathcal D_k(\hat f_k)$ be either $\mathcal D(\hat f_k)$, or, if $\hat f_k$ lives on $V_{n_k}$ with $n_k\to\infty$, the same expression with $b_{n_k}$ instead of $|v-v_*|$. If $\liminf\mathcal D_k(\hat f_k)<\infty$, then $\mu$ is a Dirac mass or absolutely continuous with respect to the Lebesgue measure. In the second case, with $\mu=\hat f\,dv$, $\mathcal D(\hat f)\le\liminf\mathcal D_k(\hat f_k)$.*

*Proof.* Let $\mathcal Z=\{(v,v_*,\sigma):v\ne v_*\}$ and $T(v,v_*,\sigma)=\big(v',v_*',\frac{v-v_*}{|v-v_*|}\big)$. $T$ is a continuous involution of $\mathcal Z$ that preserves $dv\,dv_*d\bar\sigma$, $|\mathsf g|$ and $S$. Let $\chi=\chi(|\mathsf g|,S)\ge0$ be continuous with compact support in $(0,\infty)^2$. Put $m_k=\chi\,\hat f_k(v)\hat f_k(v_*)dvdv_*d\bar\sigma$ and $m=\chi\,\mu(dv)\mu(dv_*)d\bar\sigma$; in the case of $b_{n_k}$ multiply the density of $m_k$ by $\mathbf 1_\Sigma(\sigma)$, a factor which is invariant under $T$ and changes $m_k$ in total variation by at most $\sup\frac{4\chi}{n_k|\mathsf g|}+\sup\chi\cdot\mathbf 1\{\frac{n_k^2}2\le\sup_{\operatorname{supp}\chi}S\}\to0$. Then $m_k\to m$ and $T_\#m_k\to T_\#m$ weakly as finite measures. For finite measures let $\mathcal H(m|m')=\sup_\phi\big(\int\phi\,dm-\int(e^\phi-1)dm'\big)$, supremum over bounded continuous functions; it is lower semicontinuous in $(m,m')$, it equals $\int(A\log\frac AB-A+B)$ if $m,m'$ have densities $A,B$ with respect to a common measure, and it is $+\infty$ if $m$ is not absolutely continuous with respect to $m'$. Since $(B-A)\log\frac BA=(A\log\frac AB-A+B)+(B\log\frac BA-B+A)$ and both terms are nonnegative,
$$\mathcal H(m|T_\#m)\le\liminf\mathcal H(m_k|T_\#m_k)\le4\sup\tfrac{\chi}{|\mathsf g|}\,\liminf\mathcal D_k(\hat f_k)<\infty .$$
So $m\ll T_\#m$, and applying $T$, $T_\#m\ll m$: the two measures have the same null sets. Take the law of the first component. The one of $m$ is $w_\chi\mu$, $w_\chi(v)=\int\chi\,\mu(dv_*)$, the one of $T_\#m$ is $Q^+_\chi(\mu,\mu)$. So $w_\chi\mu\sim Q_\chi^+(\mu,\mu)$. Apply this to an increasing sequence of functions $\chi_i$ with $\bigcup\{\chi_i>0\}=(0,\infty)^2$. Let $\mu$ not be a Dirac mass. Then for every $v$ there is $i$ with $w_{\chi_i}(v)>0$. With the weight $\bar\chi=\sum_i2^{-i}\chi_i/\sup\chi_i$ we get that $\mu$ and $\mu_1:=Q^+_{\bar\chi}(\mu,\mu)$ have the same null sets, and then also $\mu\otimes\mu$ and $\mu_1\otimes\mu_1$; hence $\mu\sim Q^+_{\bar\chi}(\mu,\mu)\sim Q^+_{\bar\chi}(\mu_1,\mu_1)$.
The measure $\mu_1$ is a mixture of uniform measures on spheres of positive radius (with diameters $[v,v_*]$, $v\ne v_*$). So $Q^+_{\bar\chi}(\mu_1,\mu_1)$ is a mixture of measures $Q^+_{\bar\chi}(\sigma_1,\sigma_2)$, where $\sigma_1,\sigma_2$ are the uniform measures on spheres $\Sigma_1,\Sigma_2$ of positive radius. Each of these is absolutely continuous: it is the image of a measure with a density under the map $\Theta(v,v_*,\sigma)=\frac{v+v_*}2+\frac{|v-v_*|}2\sigma$ on $\{(v,v_*,\sigma)\in\Sigma_1\times\Sigma_2\times S^2:v\ne v_*\}$, which is a connected real analytic manifold (a set of codimension at least $2$ is removed), $\Theta$ is analytic, and its differential has rank $3$ at some point: the derivatives in $\sigma$ span $\sigma^\perp$, and the derivative in the direction $\tau\in T_v\Sigma_1$ has the $\sigma$-component $\frac12\tau\cdot(\sigma+\frac{\mathsf g}{|\mathsf g|})$, which is not zero for some $\tau$ unless $\sigma+\frac{\mathsf g}{|\mathsf g|}$ is normal to $\Sigma_1$ at $v$. So the rank is $3$ outside a null set, and the image measure has a density. Hence $\mu$ is absolutely continuous.
The last statement: for $\chi=|\mathsf g|\chi_i$, $0\le\chi_i\uparrow1$, add the inequalities $\mathcal H(m|T_\#m)\le\liminf\mathcal H(m_k|T_\#m_k)$ and $\mathcal H(T_\#m|m)\le\liminf\mathcal H(T_\#m_k|m_k)$ and let $i\to\infty$. $\square$

**Lemma 6.2 (fast particles in a cold dense gas).** *Let $f_k\ge0$ be axisymmetric densities on $V_{n_k}$, $n_k\to\infty$ (or on $\mathbb R^3$, then with $D$ instead of $D_{n_k}$), with $\rho_k=\int f_k\to\infty$, $\int|v|^2f_k\le C_0P$, $\hat f_kdv\to\delta_0$ narrowly. If there are a compact set $U\subset\{\xi\ne0\}$ and $c_U>0$ with $\int_Uf_k\,dv\ge c_U$ for all $k$, then $D_{n_k}(f_k)\to\infty$.*

*Proof.* Let $U\subset\{|\xi|\ge r\}$ and $0<\epsilon<\frac r4$. Put $\mathcal U=\{(v,v_*,\sigma):v\in U,|v_*|<\epsilon\}$, and let $A=ff_*b_n$, $B=f'f_*'b_n$, $f=f_k$, $n=n_k$. For large $k$: $p_n\ge\frac14$ for $v\in U$, $|v_*|<\epsilon$ by (3.7), and $|\mathsf g|\ge\frac r2$. So $A(\mathcal U):=\int_{\mathcal U}A\ge\frac r8c_U\int_{|v_*|<\epsilon}f_*\ge\frac r{16}c_U\rho_k$. On the other side, by the change of variables $T$,
$$B(\mathcal U)=\iiint ff_*b_n\mathbf 1\{v'\in U,|v_*'|<\epsilon\}\le\iint_{|\mathsf g|\ge r/2}ff_*|\mathsf g|\,\bar\sigma\{|v_*'|<\epsilon\}\,dvdv_*\le\iint_{|\mathsf g|\ge r/2}ff_*\frac{C\epsilon^2}{|\mathsf g|}\,dvdv_*\le\frac{C\epsilon^2}{r^3}\iint ff_*|\mathsf g|^2\le\frac{C\epsilon^2}{r^3}\rho_kC_0P,$$
because $v_*'$ is uniform on a sphere of radius $|\mathsf g|/2$, and $|\mathsf g|=|v'-v_*'|\ge\frac r2$. By the log-sum inequality $4\rho_kD_{n_k}(f_k)\ge\int_{\mathcal U}(A\log\frac AB-A+B)\ge A(\mathcal U)\big(\log\frac{A(\mathcal U)}{B(\mathcal U)}-1\big)\ge\frac{r}{16}c_U\rho_k\big(\log\frac{c(r,c_U,P)}{\epsilon^2}-1\big)$. Divide by $\rho_k$ and let $k\to\infty$, then $\epsilon\to0$. $\square$

**6.2. The class $\mathcal X_H$ and the compactness theorem.** For $H\ge0$ let $\mathcal X_H$ be the set of all axisymmetric mild solutions $f\ge0$ of (3.2) on $\mathbb R$ such that for almost every $s$ the fluxes of $f(s,\cdot)$ are $J$, $\int|v|^2f\,dv\le C_0P$ and $\rho(s)<\infty$, and
$$\int_s^{s+1}\!\!\int|v|^{7/2}f\,dv\,ds'\le C_J\ \ (s\in\mathbb R),\qquad\int_{\mathbb R}D(f(s))\,ds\le H ,$$
with the constants of Lemmas 4.1 and 5.1. By (3.3) $\int|v|^2\hat f\,dv\le\Lambda$. We say that $f_k$ *converges* to $f$ if for almost every $s\in\mathbb R$ the measures $f_k(s,\cdot)dv$ converge narrowly to $f(s,\cdot)dv$ (test functions in $C_b(\mathbb R^3)$; in particular $\rho_k(s)\to\rho(s)$).

**Proposition 6.3.** *Let $(f_k)$ be a sequence of functions of one of the following two types: (I) $f_k$ is a regular orbit of $(E_{n_k})$, $n_k\to\infty$, with $\int_{\mathbb R}D_{n_k}(f_k(s))ds\le H$; (II) $f_k\in\mathcal X_H$. Then a subsequence converges to some $f\in\mathcal X_H$.*

*Proof.* We write $D_k$ for $D_{n_k}$ (type I) or $D$ (type II), and $\kappa=\kappa_{n_k}$, $n=n_k$ (in type II put $\kappa=0$, $p_n=1$, $V_n=\mathbb R^3$). In type I the bounds in the definition of $\mathcal X_H$ hold by Lemmas 4.1 and 5.1 for large $k$. In type II choose the representative for which $s\mapsto\int\xi\psi f_kdv$ is continuous for $\psi\in C_c(\{\xi\neq0\})$, see Step 1.

*Step 1: strong compactness in $s$ away from $\xi=0$.* Let $\psi\in C_c(\{\xi\ne0\})$, $\operatorname{supp}\psi\subset\{|\xi|\ge r,|v|\le B\}$, and $a_k(s)=\int\xi\psi f_k(s,v)dv$. On the support of $\psi$ we have $\int f_kdv\le P/r^2$ and $\alpha_k\le B+\Lambda^{1/2}+1$. Let $0\le\psi_0\in C_c(\{\xi\ne0\})$, $\psi_0\ge|\psi|$, and let $\psi_0^\pm$ be its restrictions to $\pm\xi>0$. Integrating the equation, $\int_{-S}^S\int\psi_0^\pm g_k\,dvds=\big[\int\xi\psi^\pm_0f_kdv\big]_{-S}^S+\int_{-S}^S\int\psi_0^\pm\alpha_kf_k\,dvds\le C(\psi_0,S)$. So $a_k$ is absolutely continuous and its variation on $[-S,S]$ is bounded independently of $k$. By Helly's theorem, applied to a countable dense set of functions $\psi$, and a diagonal procedure there is a subsequence such that for *every* $s\in\mathbb R$ the measures $f_k(s,\cdot)dv$ converge vaguely on $\{\xi\ne0\}$ to a Radon measure $f(s,dv)$ on $\{\xi\ne0\}$. We fix this subsequence.

For $S,B\ge1$ let $\mathcal G_k^B=\{|s|\le S:\int_{|v|>B}|v|^3f_k(s,v)dv\le B^{-1/4}\}$. Since $\int_{-S}^S\int_{|v|>B}|v|^3f_k\le B^{-1/2}(2S+1)C_J$, we have $\big|[-S,S]\setminus\mathcal G_k^B\big|\le(2S+1)C_JB^{-1/4}$.

*Step 2: (i) For all $S,\epsilon_1>0$ there is $K$ with $|\{|s|\le S:\rho_k(s)>K\}|\le\epsilon_1$ for all large $k$.* Suppose not. Then, after passing to a subsequence, there are $K_k\to\infty$ with $|\{|s|\le S:\rho_k>K_k\}|>\epsilon_1$. Fix $B$ with $(2S+1)C_JB^{-1/4}\le\frac{\epsilon_1}4$ and $B^{-1/4}\le\frac E4$. The set $\mathcal S_k=\{|s|\le S:\rho_k>K_k,\ D_k(f_k(s))\le\frac{4H}{\epsilon_1},\ s\in\mathcal G_k^B\}$ has measure at least $\frac{\epsilon_1}2$, so $\limsup\mathcal S_k$ has positive measure. Fix $s$ in it and pass to a subsequence (depending on $s$) with $s\in\mathcal S_k$ for all $k$ and $\hat f_k(s,\cdot)dv\to\mu$ narrowly. Then $\int\xi^2d\mu\le\liminf\frac P{\rho_k}=0$, so $\mu$ lives on $\{\xi=0\}$. Also $\mathcal D_k(\hat f_k)\le D_k/\rho_k\to0$. By Lemma 6.1 $\mu$ is a Dirac mass, and it is axisymmetric, so $\mu=\delta_0$. If $f(s,\cdot)\ne0$, there is a relatively compact open $O$, $\overline O\subset\{\xi\ne0\}$, with $\liminf\int_Of_k(s,v)dv\ge f(s,O)>0$, and Lemma 6.2 gives $D_k\to\infty$, a contradiction. So $f(s,\cdot)=0$ on $\{\xi\ne0\}$. But then with $r=\frac E{4C_0P}$
$$E=\int\xi|v|^2f_k(s,v)dv\le\int_{|\xi|\ge r,|v|\le B}|v|^3f_kdv+r\int|v|^2f_kdv+\int_{|v|>B}|v|^3f_kdv\le o(1)+\tfrac E4+\tfrac E4 ,$$
a contradiction. So (i) holds.

*(ii) For all $S,\epsilon,\epsilon_1>0$ there is $r>0$ with $|\{|s|\le S:\int_{|\xi|<r}\hat f_k(s,v)dv\ge\epsilon\}|\le\epsilon_1$ for all large $k$.* Suppose not; then, for a subsequence, there are $r_k\to0$ such that these sets with $r=r_k$ have measure larger than $\epsilon_1$. With (i) choose $K$ such that $\rho_k\le K$ outside a set of measure $\frac{\epsilon_1}8$, and $B$ with $(2S+1)C_JB^{-1/4}\le\frac{\epsilon_1}8$, $B^{-1/4}\le\frac P2$. As before there is $s$ such that for a subsequence $\int_{|\xi|<r_k}\hat f_k(s,v)dv\ge\epsilon$, $\rho_k(s)\le K$, $D_k(f_k(s))\le\frac{8H}{\epsilon_1}$, $s\in\mathcal G_k^B$, and $\hat f_k(s,\cdot)dv\to\mu$. Then $\mu(\{\xi=0\})\ge\epsilon$, so $\mu$ is not absolutely continuous, and $\mathcal D_k(\hat f_k)\le D_kP/j^2$ is bounded. By Lemma 6.1 and axisymmetry $\mu=\delta_0$. But $P=\int\xi^2f_kdv\le K\int_{|v|\le B}\xi^2\hat f_kdv+\frac1B\int_{|v|>B}|v|^3f_kdv\le o(1)+\frac P2$, a contradiction.

*Step 3: narrow convergence.* Let $\rho(s)=f(s,\{\xi\ne0\})$. Let $\chi\in C_c(\{\xi\ne0\})$, $0\le\chi\le1$, $\chi=1$ on $\{|\xi|\ge2r,|v|\le B\}$. Then $0\le\rho_k(s)-\int\chi f_k(s,v)dv\le\rho_k(s)\int_{|\xi|<2r}\hat f_kdv+\frac{C_0P}{B^2}$. By Step 2 the right side is small outside a set of small measure, uniformly in $k$, if $r$ is small and $B$ is large. Hence $\rho_k\to\rho$ in measure on bounded intervals and $\rho<\infty$ almost everywhere. For a further subsequence $\rho_k(s)\to\rho(s)$ for almost every $s$, and then vague convergence on $\{\xi\ne0\}$ and convergence of the total mass give the narrow convergence $f_k(s,\cdot)dv\to f(s,dv)$ on $\mathbb R^3$, where $f(s,\{\xi=0\})=0$.

*Step 4: densities, fluxes, bounds.* By Fatou's lemma $\int\liminf D_k(f_k(s))ds\le H$. By Lemma 6.1, for almost every $s$ the measure $\hat f(s,\cdot)=f(s,\cdot)/\rho(s)$ is a Dirac mass or absolutely continuous, and in the second case $D(f(s))\le\liminf D_k(f_k(s))$. *Fluxes:* let $q\in\{\xi,\xi^2,\xi|v|^2\}$ and let $\chi_B$ be a continuous cut-off, $\chi_B=1$ for $|v|\le B$, $0$ for $|v|\ge2B$. For $B\ge1$ $\big|\int qf_kdv-\int q\chi_Bf_kdv\big|\le e_k(s):=\int_{|v|>B}|v|^3f_kdv$, and $\int_{-S}^Se_kds\le C_SB^{-1/2}$. The left integral is a constant ($j$, $P$ or $E$), and $\int q\chi_Bf_kdv\to\int q\chi_Bf(s,dv)$ for almost every $s$. So $|\text{const}-\int q\chi_Bf(s,dv)|\le\liminf e_k(s)$, whose integral over $[-S,S]$ is at most $C_SB^{-1/2}$. Let $B\to\infty$ along powers of $2$ (then $\int |q|f(s,dv)<\infty$ for almost every $s$ by Fatou's lemma): the fluxes of $f(s,\cdot)$ are $J$. If $f(s,\cdot)=\rho\,\delta_{v_0}$, then $v_0=(\xi_0,0)$ by axisymmetry and $E=\rho\xi_0^3=P^2/j$, which contradicts (3.1). So $f(s,\cdot)$ has a density, also denoted by $f$. The bounds in the definition of $\mathcal X_H$ follow from Fatou's lemma.

*Step 5: the equation.* Let $\psi\in C_c(\{\xi\ne0\})$ and $s_1<s_2$. For almost every $s$, as $k\to\infty$,
$$\int\psi\alpha_kf_kdv=\rho_k\iint\psi(v)|\mathsf g|p_n\hat f_k\hat f_{k*}dvdv_*+\kappa\int\psi f_kdv\ \to\ \rho\iint\psi(v)|\mathsf g|\hat f\hat f_*dvdv_*=\int\psi\alpha f\,dv,$$
because $\hat f_k\otimes\hat f_k\to\hat f\otimes\hat f$ narrowly, the second moments are bounded, and $|\mathsf g|(1-p_n)\to0$ uniformly for bounded $v,v_*$. This expression is bounded by a constant, so it converges in $L^1(s_1,s_2)$. In the same way for almost every $s$
$$\int\psi g_kdv=\rho_k\iint\hat f_k\hat f_{k*}|\mathsf g|\int_\Sigma\psi(v')d\bar\sigma\,dvdv_*+\kappa\int\psi M_n[f_k]dv\ \to\ \rho\iint\hat f\hat f_*|\mathsf g|\int\psi(v')d\bar\sigma\,dvdv_*=\int\psi g\,dv,$$
since $|\mathsf g|\int\psi(v')d\bar\sigma$ is continuous and bounded (if $\operatorname{supp}\psi\subset\{|v|\le B\}$, then $\bar\sigma\{|v'|\le B\}\le C\min(1,B^2/|\mathsf g|^2)$), and $\kappa\int M_n[f_k]dv\le n^{-10}n^2P$. The functions $s\mapsto\int|\psi|g_kdv$ are equi-integrable on $(s_1,s_2)$: for every $L>1$ we have $f'f_*'\le L\,ff_*+\frac L{(L-1)\log L}(f'f_*'-ff_*)\log\frac{f'f_*'}{ff_*}$, hence
$$\int|\psi|\,g_kdv\le L\int|\psi|\,\alpha_kf_kdv+\frac{4L\|\psi\|_\infty}{(L-1)\log L}\,D_k(f_k(s))+n^{-8}P\|\psi\|_\infty ;$$
the first term is bounded and the integral of the second one is at most $C_\psi H/\log L$ for $L\geq2$. By Vitali's theorem $\int\psi g_kdv\to\int\psi g\,dv$ in $L^1(s_1,s_2)$. By Step 1 we can pass to the limit in $a_k(s_2)-a_k(s_1)$ for all $s_1<s_2$:
$$\int\xi\psi f(s_2,dv)-\int\xi\psi f(s_1,dv)=\int_{s_1}^{s_2}\int\psi(g-\alpha f)\,dv\,ds .$$
Here $g,\alpha f\in L^1_{loc}(\mathbb R\times\{\xi\ne0\})$. So $\xi\partial_sf=g-\alpha f$ in the sense of distributions on $\mathbb R\times\{\xi\ne0\}$, and this is equivalent to: for almost every $v$, $f(\cdot,v)$ has a locally absolutely continuous representative and (3.2) holds. So $f\in\mathcal X_H$. $\square$

**Lemma 6.4.** *Let $f\in\mathcal X_H$ and $D(f(s))=0$ for almost every $s\in\mathbb R$. Then $f(s,\cdot)=M_-$ for almost every $s$ or $f(s,\cdot)=M_+$ for almost every $s$.*

*Proof.* For almost every $s$ we have $\hat f'\hat f_*'=\hat f\hat f_*$ for almost all $(v,v_*,\sigma)$, and $\hat f\in L^1$. So $\hat f(s,\cdot)$ is a Maxwellian (T. Carleman; for $L^1$ functions see L. Arkeryd, Arch. Rational Mech. Anal. 45 (1972), and C. Cercignani, R. Illner, M. Pulvirenti, *The mathematical theory of dilute gases*, Section 3.1). Hence $g=\alpha f$, $\partial_sf=0$, and $f$ is a constant Maxwellian with fluxes $J$ and zero transverse mean velocity. Use (3.1). $\square$

**6.3. Two complements.** They are used only for the last claims of Theorem 5 (positivity, convergence in $L^1$).

**Lemma 6.5 (strong convergence).** *Let $\hat f_k$, $\hat f$ be probability densities on $\mathbb R^3$ with $\hat f_kdv\to\hat f\,dv$ narrowly and $\mathcal D(\hat f_k)\to0$. Then $\hat f_k\to\hat f$ in $L^1(\mathbb R^3)$.*

*Proof.* For a continuous $\chi=\chi(|\mathsf g|,S)$ with compact support in $(0,\infty)^2$, $0\le\chi\le1$, let $w(v)=\int\chi\hat f_*dv_*$, $w_k(v)=\int\chi\hat f_{k*}dv_*$ and $h_k=Q_\chi^+(\hat f_k,\hat f_k)$. By the proof of Lemma 6.1 $\mathcal H(m_k|T_\#m_k)\to0$. The inequality $3(A-B)^2\le(2A+4B)(A\log\frac AB-A+B)$ and Cauchy–Schwarz give $\|m_k-T_\#m_k\|_{TV}\to0$, and $w_k\to w$ uniformly, since $\chi(|v-v_*|,|v|^2+|v_*|^2)$ is continuous with compact support. Taking the laws of the first component,

(6.1) $\|w\hat f_k-h_k\|_1\to0.$

*A continuity property.* Let $\chi^0$ be another such function, let $\lambda\ge0$ be bounded and continuous on $\mathbb R^3$, and let $q_k=\lambda h_k$. Then $Q^+_{\chi^0}(q_k,q_k)$ converges in $L^1(\mathbb R^3)$. Indeed, with the uniform probability measure $\bar\sigma_{zz'}$ on the sphere with diameter $[z,z']$,
$$Q^+_{\chi^0}(q_k,q_k)=\int\Xi(z)\,\hat f_k(z_1)\hat f_k(z_2)\hat f_k(z_3)\hat f_k(z_4)\,dz,\qquad\Xi(z)=Q^+_{\chi^0}\big(\lambda\,\chi(z_1,z_2)\bar\sigma_{z_1z_2},\ \lambda\,\chi(z_3,z_4)\bar\sigma_{z_3z_4}\big),$$
and it suffices that $\Xi:(\mathbb R^3)^4\to L^1(\mathbb R^3)$ is bounded and continuous. Boundedness is clear, and continuity at points with $\chi(z_1,z_2)\chi(z_3,z_4)=0$ too. Near a point $z^0$ with $\chi(z_1,z_2)\chi(z_3,z_4)\neq0$ the radii of the two spheres are bounded below; parametrize them by $S^2$. Then $\Xi(z)$ is the image, under a map $\Theta_z:(S^2)^3\to\mathbb R^3$ as in the proof of Lemma 6.1, of a measure with a continuous density which vanishes near the set where the two velocities coincide, and both depend continuously on $z$ ($\Theta_z$ in the $C^1$ topology outside that set). The critical points of $\Theta_{z^0}$ form a null set. Outside a neighbourhood of this set of small measure, $\Theta_z$ is a submersion for $z$ near $z^0$, and the densities of the images converge in $L^1$ as $z\to z^0$. This proves the continuity.

*Conclusion.* Let $\epsilon>0$. Since $w(v)\uparrow1$ for every $v$ if $\chi\uparrow1$, we can choose $\chi^0$ and $\delta_0\in(0,1)$ with $\int_{\{w^0<\delta_0\}}\hat f<\epsilon$, where $w^0=\int\chi^0\hat f_*dv_*$, and then $\chi$ and $\delta$ with $\int_{\{w<\delta\}}\hat f<\epsilon\delta_0$. Let $\zeta=\min(1,\frac w\delta)$ and $\lambda=\min(\frac1w,\frac1\delta)$, so $\zeta=\lambda w$. By (6.1) $\|\zeta\hat f_k-\lambda h_k\|_1\to0$, so by the continuity property $Q^+_{\chi^0}(\zeta\hat f_k,\zeta\hat f_k)$ converges in $L^1$. For $h_k^0=Q_{\chi^0}^+(\hat f_k,\hat f_k)$ we have $\|h_k^0-Q_{\chi^0}^+(\zeta\hat f_k,\zeta\hat f_k)\|_1\le2\int(1-\zeta)\hat f_k\,dv\to2\int(1-\zeta)\hat f\,dv<2\epsilon\delta_0$. By (6.1) for $\chi^0$, $w^0\hat f_k$ is for large $k$ within $3\epsilon\delta_0$ of a sequence that converges in $L^1$. Multiply by $\min(\frac1{w^0},\frac1{\delta_0})\le\frac1{\delta_0}$: with $\zeta^0=\min(1,\frac{w^0}{\delta_0})$, $\zeta^0\hat f_k$ is within $3\epsilon$ of a convergent sequence. Finally $\|\hat f_k-\zeta^0\hat f_k\|_1\to\int(1-\zeta^0)\hat f<\epsilon$. Since $\epsilon$ is arbitrary, $(\hat f_k)$ is a Cauchy sequence in $L^1$, and its limit is $\hat f$. $\square$

**Lemma 6.6 (positivity).** *Let $\hat f$ be a probability density with $\mathcal D(\hat f)<\infty$. Then $\hat f>0$ almost everywhere.*

*Proof.* Let $A=\{\hat f>0\}$. For almost all $(v,v_*,\sigma)$: $v,v_*\in A$ if and only if $v',v_*'\in A$. Let $v_0$ be a density point of $A$ and let $r>0$. For $v,v_*\in B(v_0,\frac r2)$ we have $v',v_*'\in B(v_0,r)$ for all $\sigma$, because $|v'-v_0|^2+|v_*'-v_0|^2=|v-v_0|^2+|v_*-v_0|^2$. For fixed $v$ the image of $dv_*d\bar\sigma$ on $B(v_0,\frac r2)\times S^2$ under $(v_*,\sigma)\mapsto v'$ (or $v_*'$) has at the point $y$ a density at most $Cr/|v-y|$ (computation as in 7.1(b)). So the measure of the $(v_*,\sigma)$ with $v'\notin A$ or $v_*'\notin A$ is at most $Cr|B(v_0,r)\setminus A|^{2/3}=o(r^3)$, uniformly in $v$. For small $r$ this is less than the measure of $B(v_0,\frac r2)\times S^2$; hence almost every $v\in B(v_0,\frac r2)$ is in $A$. If almost all points of a ball $B(v_0,r_1)$ are in $A$, then the same is true for $B(v_0,\sqrt2r_1)$: for $v$ in this ball write $v-v_0=y+y'$ with $y\perp y'$, $|y|,|y'|<r_1$; the collision with $v_*=v_0$, $v'=v_0+y$, $v_*'=v_0+y'$ is possible, and the same is true for $(v_*,\sigma)$ in an open set, for which $v',v_*'\in B(v_0,r_1)$. Iterate. $\square$

---

## 7. The truncated equations have shock profiles

Let $h(f)=\int\xi f\log f\,dv$. By `constructor_A.md`, Lemma 4.1 ($\delta=2$), $h(M_-)>h(M_+)$; put $H:=h(M_-)-h(M_+)+1$.

**Proposition 7.1.** *There is $n_0(J)$ such that for every $n\ge n_0(J)$ the equation $(E_n)$ has exactly two equilibria with fluxes $J$, $M_-^n$ and $M_+^n$, and a regular orbit $f_n$ with $f_n(s)\to M_-^n$ ($s\to-\infty$) and $f_n(s)\to M_+^n$ ($s\to+\infty$) in $L^2(V_n)$. Moreover $M_\pm^n\to M_\pm$ narrowly, and $\int_{\mathbb R}D_n(f_n(s))ds\le H$.*

In this section $n$ is fixed (large), $V=V_n$, $L^p=L^p(V)$ (axisymmetric functions), $\varphi(v)=(1,\xi,|v|^2)$, and $C,c>0$ may depend on $n$ and $J$.

**7.1. Four facts.**

*(a) Maxwellians.* Let $\mathcal C^\circ\subset\mathbb R^3$ be the interior of the convex cone generated by $\varphi(v)$, $v\in V$. For $n$ large $J\in\mathcal C^\circ$, because $a^2<E/j<n^2$. Let $f\ge0$ be a finite measure on $V$ with $\int\xi\varphi\,df=J$. Then $\mathsf m=\int\varphi\,df\in\mathcal C^\circ$: otherwise there is $b\neq0$ with $b\cdot\varphi\ge0$ on $V$ and $b\cdot\mathsf m\le0$, so $f$ lives on $\{b\cdot\varphi=0\}$ and $b\cdot J=0$, which is impossible for $J\in\mathcal C^\circ$. The mass of such $f$ is at most $n^2P$, so the set of these $\mathsf m$ is a compact subset of $\mathcal C^\circ$. For $\mathsf m\in\mathcal C^\circ$ the function $\alpha\mapsto\int_Ve^{\alpha\cdot\varphi}dv-\alpha\cdot\mathsf m$ on $\mathbb R^3$ is strictly convex and tends to $\infty$ along rays; so there is exactly one $\alpha$ with $\int_V\varphi e^{\alpha\cdot\varphi}dv=\mathsf m$, and it is a smooth function of $\mathsf m$. Hence $M_n[f]$ is well defined, depends smoothly on $\int\varphi\,df$, and $c\le M_n[f]\le C$ on $V$ for all such $f$.

*(b) Bounds for the gain.* For $f,h\ge0$ on $V$ let $Q_n^+(f,h)(v)=\iint b_nf(v')h(v_*')d\bar\sigma dv_*$. For $1\le p<3$

(7.1) $\|Q_n^+(f,h)\|_p\le C\min\big(\|f\|_1\|h\|_p,\|f\|_p\|h\|_1\big).$

By symmetry ($\sigma\to-\sigma$) it is enough to prove the first bound. For $0\le\psi\in L^{p'}$ (extended by $0$) $\int Q_n^+(f,h)\psi\le2n\int f(v)\int h(v_*)\int\psi(v')d\bar\sigma dv_*dv$. Let $y=v_*-v$ and let $\theta$ be the angle between $\sigma$ and $-y$. Then $v'=v+|y|\sin\frac\theta2\,\omega$ with a unit vector $\omega$ that makes the fixed angle $\frac{\pi-\theta}2$ with $y$ and has uniform azimuth. For fixed $\theta$ and $|y|$ the average over the azimuth is a Markov operator on functions on $S^2$ that commutes with rotations, so it is a contraction in $L^{p'}(S^2)$; so $\|\int\psi(v')d\bar\sigma\|_{L^{p'}(dv_*)}\le\frac12\int_0^\pi\sin\theta\,(\sin\frac\theta2)^{-3/p'}d\theta\,\|\psi\|_{p'}$, which is finite for $p'>\frac32$.

*(c) Compactness of the gain.* If $f_k\to f$ weakly in $L^2$ and $(f_k)$ is bounded in $L^{5/2}$, then $Q_n^+(f_k,f_k)\to Q_n^+(f,f)$ in $L^2$. By (7.1) and interpolation it suffices to prove convergence in $L^1$. We have $\|Q_n^+(f_k,f_k)-Q_n^+(f,f)\|_1=\sup_{\|\psi\|_\infty\le1}\big|\iint(f_kf_{k*}-ff_*)K_\psi dvdv_*\big|$, $K_\psi(v,v_*)=|\mathsf g|\int\mathbf 1_V(v')\mathbf 1_V(v_*')\psi(v')d\bar\sigma$, and $f_k\otimes f_k\to f\otimes f$ weakly in $L^2(V\times V)$. So it suffices that $\{K_\psi:\|\psi\|_\infty\le1\}$ is relatively compact in $L^2(V\times V)$. $K_\psi$ is $|\mathsf g|$ times $\mathcal A[\psi\mathbf 1_V,\mathbf 1_V](\mathsf c,\frac{|\mathsf g|}2)$, where $\mathcal A[h_1,h_2](x,R)=\int h_1(x+R\sigma)h_2(x-R\sigma)d\bar\sigma$. The Fourier transform of $\mathcal A[h_1,1](\cdot,R)$ is $\hat h_1(k)\frac{\sin R|k|}{R|k|}$; so for $\epsilon\le R\le n$ the functions $\mathcal A[h_1,1]$, $\|h_1\|_2\le C$, are bounded in $H^1(dx\,dR)$, and therefore relatively compact in $L^2_{loc}$. Since $x-R\sigma=2x-(x+R\sigma)$, $\mathcal A[h_1,e^{il\cdot}](x,R)=e^{2il\cdot x}\mathcal A[h_1e^{-il\cdot},1](x,R)$; so the same holds for $\mathcal A[h_1,h_2]$ if $h_2$ is a trigonometric polynomial, then for smooth $h_2$ (uniform approximation on a ball), and then for $h_2=\mathbf 1_V$, because $|\mathcal A[\psi\mathbf 1_V,h_2-\tilde h_2](x,R)|\le\int|h_2-\tilde h_2|(x-R\sigma)d\bar\sigma$ has $L^2(dx)$-norm at most $\|h_2-\tilde h_2\|_2$. The part $R<\epsilon$ is small, since $K_\psi$ is bounded.

*(d) Absorption.* For $f\geq0$ with $\rho(f)>0$ let $\alpha[f](v)=\int|\mathsf g|p_n(v,v_*)\hat f_*dv_*+\kappa_n$. $\kappa_n\le\alpha[f]\le3n$, and if $f_k\to f$ weakly in $L^2$, then $\alpha[f_k]\to\alpha[f]$ in $L^2$ (bounded kernel).

**7.2. Finite systems.** Let $\mathcal P_N$, $N=1,2,\dots$, be partitions of $V$ into finitely many axisymmetric sets of positive measure, on each of which $\xi$ has a constant sign, such that the diameters of the corresponding sets in the variables $(\xi,|v_\perp|)$ tend to $0$. $E_N$ denotes the average over the sets of $\mathcal P_N$ (conditional expectation), $\xi^N=E_N\xi$, $\varphi^N=E_N\varphi=(1,\xi^N,E_N|v|^2)$, $\epsilon_N=\sup_V(|\xi-\xi^N|+|\varphi-\varphi^N|)\to0$. *Step functions* are functions that are constant on the sets of $\mathcal P_N$. Let
$$\mathcal K_N=\Big\{f\ge0\text{ step function}:\int\xi^N\varphi^Nf\,dv=J\Big\}.$$
For $f\in\mathcal K_N$: $\int(\xi^N)^2f=P$, so $\frac{j^2}P\le\rho(f)\le n^2P$. Since $\int\xi\varphi f=J+O(\epsilon_N)$, fact (a) and compactness show that for $N$ large $M_n[f]$ is defined for $f$ in a neighbourhood of $\mathcal K_N$ in the space of step functions with $\int\xi^N\varphi^Nf=J$, and $c\le M_n[f]\le C$. The $N$-system is
$$\xi^Nf'=\mathfrak F_N(f):=\mathcal G^N(f)-\alpha^N[f]f,\quad\alpha^N[f]=E_N\alpha[f],\quad\mathcal G^N(f)=E_N\big[\tfrac1\rho Q_n^+(f,f)\big]+\kappa_nE_N[M_n[f]]\,\big(1+b^N(f)\cdot\varphi^N\big),$$
where $b^N(f)\in\mathbb R^3$ is determined by $\int\varphi^N\mathfrak F_N(f)dv=0$. Since $\int\varphi^NE_N[X]=\int\varphi^NX$, $\alpha^N[f]f=E_N[\alpha[f]f]$ and $\int\varphi\big(\frac1\rho Q_n^+(f,f)+\kappa_nM_n[f]-\alpha[f]f\big)=0$, this condition reads
$$\kappa_n\Big(\int\varphi^N\otimes\varphi^NE_N[M_n[f]]dv\Big)b^N(f)=-\int(\varphi^N-\varphi)\big(\tfrac1\rho Q_n^+(f,f)+\kappa_nM_n[f]-\alpha[f]f\big)dv .$$
The matrix is bounded below by a positive constant, so $b^N$ is a smooth function of $f$ and $|b^N(f)|\le C\epsilon_N$; in the same way its derivative with respect to $f\in L^2$ is at most $C\epsilon_N$. For $N$ large $1+b^N\cdot\varphi^N\ge\frac12$, hence $\mathcal G^N(f)\ge c>0$. So *the $N$-system is a system as in setting (F) of `constructor_A.md`, Section 3, except that no function $h$ is given*: $K=\mathcal P_N$, $f_k$ is the mass of $f$ in the $k$-th set, $\xi_k$ and $\varphi_k$ are the values of $\xi^N$ and $\varphi^N$; (3.2) there holds, and (3.1) there holds for $N$ large because $J\in\mathcal C^\circ$.

**7.3. Bounds and compactness.** *Let $f$ be an orbit of the $N$-system in $\mathcal K_N$ (defined on $\mathbb R$), $N\ge N_0$. Then $f\ge c$ and $\|f(s)\|_{5/2}\le C$ for all $s$, with $c,C$ independent of $N$ and of $f$.*
The orbit is bounded, so for $s\in\mathbb R$

(7.2) $\displaystyle f(s,v)=\int_0^\infty\frac{\mathcal G^N(f(s\mp t))(v)}{|\xi^N|}\exp\Big(-\frac1{|\xi^N|}\int_0^t\alpha^N[f(s\mp t')](v)dt'\Big)dt$

and $f\ge\inf\mathcal G^N/\sup\alpha^N\ge c$. Let $h_N(s)=\int\xi^Nf\log f\,dv$. Since $\log f$ is a step function,
$$h_N'=\int\mathfrak F_N(f)\log f\,dv=\int\Big(\tfrac1\rho Q_n(f,f)+\kappa_n(M_n[f]-f)\Big)\log f\,dv+\kappa_n\int E_N[M_n[f]]\,(b^N\cdot\varphi^N)\log f\,dv\le-\kappa_n\int(M_n[f]-f)\log\tfrac{M_n[f]}f\,dv+C\epsilon_N,$$
because $|\log f|\le C+f$ and $\int(M_n[f]-f)\log M_n[f]dv=0$. So $h_N'\le-\kappa_n\int f\log f\,dv+C$. On the other side $|h_N|\le n\int f\log f\,dv+C$. Hence $h_N'\le-\frac{\kappa_n}n|h_N|+C$, and since $h_N$ is bounded on $\mathbb R$, $|h_N|\le C$ (as in the proof of Lemma 5.1), and $\int_s^{s+1}\int f\log f\,dvds'\le C$. For $\xi>0$ we have $f(s,v)\le Cf(s',v)$ for $s\le s'\le s+1$, for $\xi<0$ for $s-1\le s'\le s$ (because $\xi^Nf'\ge-3nf$). So $\int f\log^+f\,dv\le C$ for all $s$, and $\sup_s\|f\mathbf 1_{\{f>L\}}\|_1\le\frac C{\log L}$. Let $Y=\sup_s\|f(s)\|_{5/2}<\infty$. By (7.2), $\alpha^N\ge\kappa_n$ and $\frac1n\le|\xi^N|\le n$, $Y\le C\sup_s\|\mathcal G^N(f(s))\|_{5/2}$, and by (7.1), applied to $f=f\mathbf 1_{\{f\le L\}}+f\mathbf 1_{\{f>L\}}$, $\|\mathcal G^N(f)\|_{5/2}\le C(L)+\frac C{\log L}Y$. Choose $L$ large. This proves the bounds. The same proof (with $\epsilon_N=0$) gives such bounds for every regular orbit of $(E_n)$, with constants that depend only on $n$ and $J$.

*Compactness.* *Let $f_i$ be orbits of the $N_i$-systems in $\mathcal K_{N_i}$, $N_i\to\infty$, or regular orbits of $(E_n)$. Then a subsequence converges in $L^2$, uniformly on bounded $s$-intervals, to a regular orbit $f$ of $(E_n)$.* The $f_i$ are bounded in $L^{5/2}$ and equi-Lipschitz in $s$; so for a subsequence $f_i(s)\to f(s)$ weakly for every $s$. By (c) and (d) $\mathcal G^{N_i}(f_i(s))\to\frac1\rho Q_n^+(f,f)+\kappa_nM_n[f]$ and $\alpha^{N_i}[f_i]\to\alpha[f]$ in $L^2$ for every $s$. Pass to the limit in (7.2); the convergence $f_i(s)\to f(s)$ is strong in $L^2$, and $f$ satisfies the analogue of (7.2) for $(E_n)$, i.e. it is a regular orbit.

**7.4. Equilibria and limits of orbits of $(E_n)$.** By (3.6) a constant regular orbit has $D_n=0$, so $f=M_n[f]$ is a Maxwellian on $V$; conversely $Q_n(M,M)=0$ for a Maxwellian $M$ on $V$. Let $\mathsf M^{(n)}$ be equilibria of $(E_n)$ with fluxes $J$, for a sequence $n\to\infty$. By Proposition 6.3 (type I, $H=0$) and Lemma 6.4 a subsequence converges narrowly to $M_-$ or $M_+$. Since $\log\mathsf M^{(n)}$ is in the three-dimensional space spanned by $1,\xi,|v|^2$, its coefficients converge. The map $\alpha\mapsto\int_{V_n}\xi\varphi e^{\alpha\cdot\varphi}dv$ converges to $\alpha\mapsto\int_{\mathbb R^3}\xi\varphi e^{\alpha\cdot\varphi}dv$ with its first derivatives, locally uniformly for $\alpha_3<0$, and the derivative of the limit is invertible at $M_\pm$ (`constructor_A.md`, Lemma 4.1). So for $n$ large there are exactly two equilibria $M_\pm^n$ with fluxes $J$, $M_\pm^n\to M_\pm$, $h(M_\pm^n)\to h(M_\pm)$, and the matrices $\int_V\xi\varphi\otimes\varphi M^n_\pm dv$ are invertible. We take $n$ so large that also $0<h(M_-^n)-h(M_+^n)\le H$.
*Every regular orbit $f$ of $(E_n)$ that is not constant satisfies $f(\mp\infty)=M_\mp^n$ in $L^2$ and $\int D_nds=h(M_-^n)-h(M_+^n)$.* Indeed $h(f(s))$ is nonincreasing and bounded. If $s_i\to+\infty$, a subsequence of $f(s_i+\cdot)$ converges to a regular orbit on which $h$ is constant, so $D_n=0$ on it, $f=M_n[f]$ and $Q_n(f,f)=0$; so it is $M_-^n$ or $M_+^n$. Since $f$ is continuous in $s$ and the two equilibria are isolated from each other, $f(s)$ converges to one of them as $s\to+\infty$, and similarly for $s\to-\infty$. As $f$ is not constant, $\int D_n>0$, and $h(f(-\infty))>h(f(+\infty))$.

**7.5. Near an equilibrium.** *Let $M\in\{M_-^n,M_+^n\}$. There are $r_0>0$ and $N_0$ such that for $N\ge N_0$: the ball $\mathcal B=\{f\in\mathcal K_N:\|f-M\|_2\le r_0\}$ contains exactly one rest point $M^N$ of the $N$-system, $M^N$ is hyperbolic, it is the only orbit of the $N$-system that stays in $\mathcal B$ for all $s\in\mathbb R$, and $M^N\to M$ in $L^2$ as $N\to\infty$.*

First we show that for $r_0$ small and $N$ large

(7.3) $\displaystyle\int\frac{f_1-f_2}M\big(\mathfrak F_N(f_1)-\mathfrak F_N(f_2)\big)dv\le-c\,\|f_1-f_2\|_2^2\qquad(f_1,f_2\in\mathcal B).$

Let $q=f_1-f_2$ and $\mathfrak F(f)=\frac1\rho Q_n(f,f)+\kappa_n(M_n[f]-f)$. By (7.1) with $p=2$ and (a), $\mathfrak F$ is a $C^2$ map near $M$ in $L^2$, so $\mathfrak F(f_1)-\mathfrak F(f_2)=\mathfrak F'(M)q+O(r_0\|q\|_2)$. With $y=q/M$, $\rho_M=\int M$ and the orthogonal projection $\Pi$ in $L^2(dv/M)$ onto the span of $M,M\xi,M|v|^2$,
$$\int\frac qM\,\mathfrak F'(M)q\,dv=-\frac1{4\rho_M}\iiint b_nMM_*(y'+y_*'-y-y_*)^2d\bar\sigma dvdv_*-\kappa_n\int\frac{(q-\Pi q)^2}Mdv .$$
Since $\int\xi^N\varphi^Nq\,dv=0$, $|\int\xi\varphi q\,dv|\le C\epsilon_N\|q\|_2$. Write $\Pi q=M\,b\cdot\varphi$. Then $\big(\int\xi\varphi\otimes\varphi M\big)b=\int\xi\varphi q-\int\xi\varphi(q-\Pi q)$, and the matrix is invertible, so $\|\Pi q\|_2\le C\|q-\Pi q\|_2+C\epsilon_N\|q\|_2$. Hence $\int\frac qM\mathfrak F'(M)q\le-c\|q\|_2^2$ for $N$ large. Finally we compare $\mathfrak F_N$ with $\mathfrak F$. For $f\in\mathcal K_N$, $\mathfrak F_N(f)=E_N[\mathfrak F(f)]+\kappa_nE_N[M_n[f]]\,b^N(f)\cdot\varphi^N$. The last term is Lipschitz in $f\in L^2$ with constant $C\epsilon_N$. Since $q$ is a step function, $\int\frac qME_N[X]dv=\int qE_N[\frac1M]X\,dv=\int\frac qMX\,dv+O(\epsilon_N)\|q\|_2\|X\|_2$. This proves (7.3) for $r_0$ small and $N$ large.

*Existence.* A zero of $\mathfrak F_N$ must be nonnegative to be a rest point in $\mathcal K_N$. Therefore we extend $\mathfrak F_N$: for step functions $f$, not necessarily nonnegative, with $\int\xi^N\varphi^Nf=J$ and $\|f-M\|_2\le2r_0$, let $f^\pm=\max(\pm f,0)$ and
$$\tilde{\mathfrak F}_N(f)=E_N\big[\tfrac1{\rho(f)}Q_n^+(f^+,f^+)\big]+\kappa_nE_N[M_n[f]]\,(1+\tilde b^N(f)\cdot\varphi^N)-\alpha^N[f]f ,$$
where $\rho(f)=\int f$, $\alpha[f]=\frac1{\rho(f)}\int|\mathsf g|p_nf_*dv_*+\kappa_n$, $M_n[f]$ is given by the moments of $f$, and $\tilde b^N(f)$ is determined by $\int\varphi^N\tilde{\mathfrak F}_N(f)=0$. For $f\ge0$ this is $\mathfrak F_N(f)$. Since $M\ge c$, $f^-\ne0$ only where $|f-M|\ge c$; so for two such functions $\|f_1^--f_2^-\|_1\le\|f_1-f_2\|_2\,|\{|f_1-M|\ge c\}\cup\{|f_2-M|\ge c\}|^{1/2}\le Cr_0\|f_1-f_2\|_2$ and $\|f_i^-\|_1\le Cr_0^2$. With the first bound in (7.1), and its symmetric version, replacing $Q_n^+(f,f)$ by $Q_n^+(f^+,f^+)$ changes $\mathfrak F_N$, and also $\tilde b^N$, by a map with Lipschitz constant at most $Cr_0$ in $L^2$. Hence (7.3) holds for $\tilde{\mathfrak F}_N$ and for all these $f_1,f_2$, and
$$\big\|\tilde{\mathfrak F}_N(f_1)-\tilde{\mathfrak F}_N(f_2)-L_N(f_1-f_2)\big\|_2\le(Cr_0+o(1))\|f_1-f_2\|_2\qquad(N\to\infty),$$
where $L_N$ is the derivative of $\mathfrak F_N$ at $f_0$, and $f_0=E_N[M](1+\tilde b\cdot\varphi^N)$ with $\tilde b\in\mathbb R^3$ such that $\int\xi^N\varphi^Nf_0=J$; since $\int\xi^N\varphi^N\otimes\varphi^NE_N[M]\to\int\xi\varphi\otimes\varphi M$, this is possible for $N$ large, and $\tilde b\to0$, $f_0\to M$ uniformly, $\mathfrak F_N(f_0)\to\mathfrak F(M)=0$ in $L^2$. $L_N$ maps $\{q\text{ step function}:\int\xi^N\varphi^Nq=0\}$ into $\{X\text{ step function}:\int\varphi^NX=0\}$, two spaces of the same dimension, and by (7.3) $\int\frac qML_Nq\le-c\|q\|_2^2$. So $L_N$ is bijective and $\|L_N^{-1}X\|_2\le C\|X\|_2$ with $C$ independent of $N$. If $r_0$ is small and $N$ is large, then $f\mapsto f-L_N^{-1}\tilde{\mathfrak F}_N(f)$ is a contraction of a small $L^2$-ball around $f_0$ in the affine space $\{\int\xi^N\varphi^Nf=J\}$, and it has a fixed point $M^N$ with $\|M^N-f_0\|_2\le C\|\mathfrak F_N(f_0)\|_2\to0$. From $\tilde{\mathfrak F}_N(M^N)=0$ we get $\alpha^N[M^N]M^N\ge\frac12\kappa_nE_N[M_n[M^N]]>0$, and $\alpha^N[M^N]>0$ because it is close to $\alpha[M]\geq\kappa_n$ uniformly. So $M^N>0$, i.e. $M^N\in\mathcal K_N$ is a rest point of the $N$-system. By (7.3) it is the only one in $\mathcal B$.
*Uniqueness of orbits.* Let $f$ be an orbit in $\mathcal B$ and $q(s)=f(s)-M^N$. By (7.3) $\frac{d}{ds}\int\frac{\xi^Nq^2}Mdv\le-2c\|q\|_2^2$. The integral on the left is bounded; so $\int_{\mathbb R}\|q\|_2^2ds<\infty$, there are $s_i\to\pm\infty$ with $q(s_i)\to0$, and the monotone function $\int\xi^Nq^2/M$ tends to $0$ at both ends. So it is $0$, and $q\equiv0$.
*Hyperbolicity.* If $q\ne0$ is a complex eigenvector of the linearization with eigenvalue $i\omega$, $\omega\in\mathbb R$, then $i\omega\xi^Nq=\mathfrak F_N'(M^N)q$ and $\operatorname{Re}\int\frac{\bar q}M\mathfrak F_N'(M^N)q=\operatorname{Re}\,i\omega\int\frac{\xi^N|q|^2}M=0$, but by (7.3), applied to real and imaginary part, it is at most $-c\|q\|_2^2$. Contradiction.

**7.6. Proof of Proposition 7.1.** By 7.4 it suffices to find a regular orbit of $(E_n)$ that is not constant. *Suppose that there is none.* Let $r_0$ be so small that 7.5 holds for both equilibria and that the balls of radius $2r_0$ in $L^2$ around $M_-^n$ and $M_+^n$ are disjoint.

*Claim: for $N$ large the only orbits of the $N$-system in $\mathcal K_N$ are the two rest points $M^N_-,M^N_+$ near $M_-^n,M_+^n$.* Otherwise, by 7.5, there are $N_i\to\infty$, orbits $f_i$ in $\mathcal K_{N_i}$ and, after a shift in $s$, $\|f_i(0)-M_\pm^n\|_2\geq r_0$ for both signs (an orbit that is always in the union of the two balls stays in one of them by continuity). By 7.3 a subsequence converges to a regular orbit $f$ of $(E_n)$ with $\|f(0)-M_\pm^n\|_2\ge r_0$. By assumption $f$ is constant, so by 7.4 $f=M_-^n$ or $f=M_+^n$. Contradiction.

Fix such an $N$ and write $\mathcal K=\mathcal K_N$; $\phi^t$ is the flow of the $N$-system. 3.1, 3.2 and the first part of 3.3 of `constructor_A.md` use only (3.1), (3.2) there and the boundedness of $\mathcal K$. (There is a set of $\mathcal P_N$ with $\xi<0$.) So with $Z=\{z\in\mathcal K:\phi^t(z)\in\mathcal K\ \forall t\ge0\}$

(7.4) $H_*(\mathcal K,\mathcal K\setminus Z)=0.$

The $\omega$-limit set of $z\in Z$ is compact, connected and consists of orbits in $\mathcal K$; by the claim $\phi^t(z)$ converges to $M_-^N$ or to $M_+^N$. Let $A=\{z\in Z:\phi^t(z)\to M_-^N\}$, $Z'=\{z\in Z:\phi^t(z)\to M_+^N\}$. *$A$ and $Z'$ are closed.* Let $z_i\in A$, $z_i\to z\in Z'$. Let $\overline B\subset\mathcal K$ be a closed ball around $M_+^N$ that does not contain $M_-^N$. There are $t_i\to\infty$ with $\phi^{t_i}(z_i)\to M_+^N$; let $t_i'>t_i$ be the first time after $t_i$ with $\phi^{t_i'}(z_i)\in\partial\overline B$. Then $t_i'-t_i\to\infty$, and a limit point $w\in\partial\overline B$ of $\phi^{t_i'}(z_i)$ satisfies $\phi^{-t}(w)\in\overline B$ for all $t\ge0$ and $\phi^t(w)\in\mathcal K$ for all $t\ge0$ ($Z$ is closed). So $w$ lies on an orbit in $\mathcal K$ and is not a rest point: contradiction to the claim. By symmetry $Z'$ is closed. Hence, by excision, (7.4) gives $H_*(O,O\setminus A)=0$ for all small neighbourhoods $O$ of $A$ in $\mathcal K$. Now 3.5 of `constructor_A.md` applies to the hyperbolic rest point $M_-^N$: there is $t_0$ with $\phi^{t_0}(A)\subset S$, where $S$ is the local stable manifold (if $z_i\in A$, $z_i\to z\in A$ and the orbits of the $z_i$ leave a small neighbourhood of $M_-^N$ after times that tend to $\infty$, then as above there is an orbit in $\mathcal K$ that is not a rest point), and the map $\Phi$ constructed there shows $H_k(O,O\setminus A)\ne0$ for $k=\dim W^u(M_-^N)$. This is a contradiction, and Proposition 7.1 is proved. $\square$

---

## 8. Proof of Theorem 5

**8.1. Set-up.** Let $f_n$, $n\ge n_0$, be the orbits of Proposition 7.1. They are regular orbits of $(E_n)$ with $\int D_nds\le H$; so Lemmas 4.1 and 5.1 and Proposition 6.3 (type I) apply to every sequence $f_{n_k}(s_k+\cdot)$, $n_k\to\infty$, $s_k\in\mathbb R$. For $f$ with density $\rho$ let $u=j/\rho\in(0,a]$ and $U_f(s)=\int_s^{s+1}u(s')ds'$, a continuous function of $s$. If $f_k\to f$ in the sense of 6.2, then $U_{f_k}\to U_f$ pointwise. By Proposition 7.1 $U_{f_n}(\mp\infty)=j/\rho(M_\mp^n)$, which tends to $u_\mp$ as $n\to\infty$. Recall $u_->u_+$. Fix $\vartheta\in(0,\frac{u_--u_+}4)$.

**8.2. A bad position costs entropy.** *There are $S_0\ge1$, $\delta_0>0$, $n_1$ such that for $n\ge n_1$ and $s\in\mathbb R$ with $|U_{f_n}(s)-u_-|\ge\vartheta$ and $|U_{f_n}(s)-u_+|\ge\vartheta$ we have $\int_{s-S_0}^{s+S_0}D_n(f_n)ds'\ge\delta_0$.* Otherwise there are $n_k\to\infty$ and $s_k$ with this property of $U$ and $\int_{s_k-k}^{s_k+k}D_{n_k}\to0$. A subsequence of $f_{n_k}(s_k+\cdot)$ converges to $f\in\mathcal X_H$ with $D(f(s))=0$ for almost every $s$ (Lemma 6.1 and Fatou). By Lemma 6.4 $f=M_-$ or $M_+$, so $U_f(0)\in\{u_-,u_+\}$, but $|U_f(0)-u_\pm|\ge\vartheta$. Contradiction.

**8.3. Choice of the piece.** For $n\ge n_1$ let $B_n$ be the set of the bad positions $s$ in 8.2. Choose a maximal set of points of $B_n$ with mutual distances at least $2S_0$. It has at most $m_0:=H/\delta_0$ elements $\sigma_1<\dots<\sigma_m$, and $B_n\subset\bigcup[\sigma_i-2S_0,\sigma_i+2S_0]=:\hat B_n$. The complement of $\hat B_n$ has at most $m_0+1$ components. On each component $U_{f_n}$ is within $\vartheta$ of $u_-$ or of $u_+$, and by continuity it is always the same one: we call the component of type $-$ or $+$. The first component $(-\infty,\cdot)$ has type $-$ and the last one type $+$ for $n$ large. Pass to a subsequence for which the number of components, their types and order are constant, and the length of each component converges in $[0,\infty]$. Call a component long if its length tends to $\infty$. The first and the last component are long. In the order of the line there are two consecutive long components $G_n$ of type $-$ and $G_n'$ of type $+$. The distance between them is bounded, say by $L$, for all $n$. Let $s_n$ be the right end of $G_n$. By Proposition 6.3 a subsequence of $f_n(s_n+\cdot)$ converges to some $f\in\mathcal X_H$, and
$$|U_f(s)-u_-|\le\vartheta\ \text{ for } s<0,\qquad|U_f(s)-u_+|\le\vartheta\ \text{ for } s>L .$$

**8.4. The end states.** Let $s_k\to-\infty$. The functions $f(s_k+\cdot)$ belong to $\mathcal X_H$, and $\int_{-S}^SD(f(s_k+s))ds\to0$ for every $S$. By Proposition 6.3 (type II) and Lemma 6.4 a subsequence converges to $M_-$ or $M_+$, and by the bound for $U_f$ the limit is $M_-$. So $f(s_0+\cdot)\to M_-$ as $s_0\to-\infty$, in the sense that every sequence has a subsequence that converges in the sense of 6.2. In the same way $f(s_0+\cdot)\to M_+$ as $s_0\to+\infty$.
Moreover, for a further subsequence $D(f(s_k+s))\to0$ for almost every $s$, hence $\mathcal D(\hat f(s_k+s))\le\frac P{j^2}D(f(s_k+s))\to0$, and by Lemma 6.5 (and $\rho(s_k+s)\to\rho_\pm$) $f(s_k+s,\cdot)\to M_\pm$ in $L^1(\mathbb R^3)$ for almost every $s$. So for $\epsilon>0$ the measure of $\{s\in[s_0,s_0+1]:\|f(s,\cdot)-M_\pm\|_1>\epsilon\}$ tends to $0$ as $s_0\to\pm\infty$. For $\psi\in C_c(\{\xi\ne0\})$ the function $a_\psi(s)=\int\xi\psi f(s,v)dv$ is continuous, and by Step 5 of the proof of Proposition 6.3, applied to $f(s_k+\cdot)$, $a_\psi(s_k+s)-a_\psi(s_k+s')\to\int_{s'}^s\int\psi\,(g-\alpha M_\pm)=0$ for all $s,s'$ (with $g=\alpha M_\pm$ for a Maxwellian), and $a_\psi(s_k+s)\to\int\xi\psi M_\pm dv$ for almost every $s$, hence for $s=0$. So $\int\xi\psi f(s,v)dv\to\int\xi\psi M_\pm dv$ as $s\to\pm\infty$ for every $\psi\in C_c(\{\xi\ne0\})$.

**8.5. Back to $x$.** Let $x(s)=\int_0^s\frac{ds'}{\rho(s')}$. Since $\frac1\rho=\frac uj\in(0,\frac aj]$ and $\int_s^{s+1}\frac{ds'}\rho=\frac{U_f(s)}j$, which tends to $\frac{u_\pm}j>0$ as $s\to\pm\infty$, $x$ is a Lipschitz homeomorphism of $\mathbb R$ with $x'>0$ almost everywhere; so its inverse $s(x)$ is locally absolutely continuous with $s'(x)=\rho$, and null sets correspond to null sets. The function $f(s(x),v)$, again denoted by $f(x,v)$, satisfies $\xi\partial_xf=\rho\,\xi\partial_sf=\rho(g-\alpha f)=Q(f,f)$ for almost every $v$ and almost every $x$, with $\int_{x_1}^{x_2}Q^+(f,f)(x,v)dx=\int_{s(x_1)}^{s(x_2)}g(s,v)ds<\infty$, and similarly for the loss term. So $f$ is a mild solution of (1.1). $\rho\in L^1_{loc}(dx)$ because $\int_{x_1}^{x_2}\rho\,dx=s(x_2)-s(x_1)$. $f>0$ almost everywhere by Lemma 6.6. (a) and (b) follow from $f\in\mathcal X_H$ and (3.3) ($D\,ds=\frac14\iiint\dots dx$). (c) is 8.4; note that an interval $[y,y+1]$ in $x$ corresponds to an interval in $s$ whose length tends to $\rho_\pm$ as $y\to\pm\infty$, and $dx\le\frac aj\,ds$. $\blacksquare$

---

## 9. Bearing on the question, remarks, what stays open

1. The sheet asks for existence of shock profiles of (1.1) for hard spheres or hard cut-off potentials at every Mach number, and for a description of their structure. Theorem 5 gives the existence for hard spheres. About the structure it gives the exact conservation of the three fluxes, the bound $\int|v|^2f\,dv\le C_0P$ at every point (so the mean kinetic energy per particle is at most $C_0(P/j)^2$, however strong the shock is), and finite entropy production. The shape of the profile (monotonicity, width, overshoot), smoothness, uniqueness and stability are open.
2. *Where the hard-sphere kernel is used.* (B) in 3.2: the first component of $v'$ has the density $1/|\mathsf g|$, which is exactly compensated by the collision rate $|\mathsf g|$; (A): the collision frequency of a particle is at least $|v_\perp|$; Lemma 5.1: the collision frequency grows with $|v|$. For the kernels $|\mathsf g|^\gamma b(\cos\theta)$, $0<\gamma\le1$, $b$ bounded between two positive constants, analogues of these facts hold, but the details have not been checked and nothing is claimed.
3. *No smallness, no comparison with the Navier–Stokes profile.* The only place where the Lax condition enters is $J$: there are two Maxwellians, $c_0>0$, and $h(M_-)>h(M_+)$ determines the direction.
4. The convergence to $M_\pm$ can probably be improved to $L^1(\mathbb R^3)$ and to an exponential rate (A. Pogan and K. Zumbrun prove exponential convergence for profiles that are bounded and converge in a suitable sense); this is not done here.
5. The proof uses compactness; it gives no explicit profile and no numerical value of the constants except where stated.

## 10. Literature

*Existence for the Boltzmann equation:* only weak shocks (R. Caflisch, B. Nicolaenko, Comm. Math. Phys. 86 (1982) 161–194; T.-P. Liu, S.-H. Yu, Comm. Math. Phys. 246 (2004) 133–179; G. Métivier, K. Zumbrun 2009; A. Pogan, K. Zumbrun 2018; and later papers for non-cutoff kernels and for the Landau equation, arXiv:2411.00971, arXiv:2402.01581). Existence at large amplitude is called "one of the fundamental open problems in the theory" in arXiv:1607.03028, Section 1.3, and it is asked in F. Nazarov, K. Zumbrun, Kinet. Relat. Models 15 (2022) 729–752.
*Stationary Boltzmann equation in a slab with large data:* L. Arkeryd, A. Nouri, "$L^1$ solutions to the stationary Boltzmann equation in a slab", Ann. Fac. Sci. Toulouse Math. (6) 9 (2000) 375–413, and their earlier papers cited there. They use the entropy production to get weak compactness and the mass coordinate ("a classical transformation of the space variable"). The present proof uses the same coordinate and the same source of compactness; Lemma 6.1 replaces their equi-integrability criterion. We have not found the energy bound of Lemma 4.1 in the literature.
*Tools:* gain of moments for hard spheres (A. Povzner, L. Desvillettes, B. Wennberg, A. Bobylev); compactness of the gain term (P.-L. Lions 1994; here only the elementary version 7.1(c) is needed); equality case of the H-theorem (Carleman, Arkeryd, Cercignani–Illner–Pulvirenti); T. Ważewski, C. Conley for Section 7.6.
*Verdict.* Theorem 5: NEW AS FAR AS WE CAN TELL (searches of 22 December 2026, see `constructor_A.md`, Section 11).

## 11. Steps that an auditor should attack hardest

1. Lemma 4.1: (3.4) and (4.1) (is the emission into $|\xi|<r|v|$ really $O(r)$ of the *total* energy, uniformly?), (4.2), and the claim about frozen states, in particular the lower bound (4.3) and the use of the energy flux $E$.
2. Lemma 5.1: the inequality for $\Psi'$ near the cut-off $|v|=n$ and the conclusion for bounded $\Psi$.
3. Lemma 6.1: equivalence of $m$ and $T_\#m$, and the absolute continuity after two collisions.
4. Proposition 6.3, Step 2: the selection of a point $s$ in the limsup set, the use of the tail set $\mathcal G^B_k$, Lemma 6.2. Step 5: equi-integrability of the gain in $s$.
5. Section 7: the correction $b^N$ (it is attached only to the smooth term $\kappa_nM_n$), the bound of $h_N$, (7.3), and 7.6 (use of Section 3 of the first report without the function $h$).
6. Section 8.3–8.4: that the limit goes from $M_-$ to $M_+$ and is not constant. Section 8.5: the change of variables $x(s)$ when $\rho$ is not known to be bounded.

## 12. Proposed text for the sheet (LaTeX)

```latex
\paragraph{Solution for hard spheres (existence).}
\begin{theorem}
Let $M_-$, $M_+$ be Maxwellians on $\mathbb R^3$ with parameters $(\rho_\pm,u_\pm,T_\pm)$ that satisfy the jump
conditions, $u_->0$, $u_-^2>\frac53T_-$ (any Mach number larger than $1$). Then the Boltzmann equation
$v_1\partial_xf=Q(f,f)$ for hard spheres has a mild solution $f\ge0$ on $\mathbb R\times\mathbb R^3$ with constant fluxes
$\int v_1(1,v_1,|v|^2)f\,dv=(j,P,E)$, finite total entropy production, $\sup_x\int|v|^2f\,dv\le C_0P$, and
$f(x,\cdot)\to M_\pm$ as $x\to\pm\infty$.
\end{theorem}

\emph{Idea of the proof.} In the coordinate $ds=\rho\,dx$ the mean free path is of order one. A particle with
$|v_1|<r|v|$ was created within a distance of order $r$, and a collision of hard spheres distributes the new $v_1$ uniformly
over an interval of length $|v-v_*|$. So such particles carry only $O(r)$ of the energy, and
$\int|v|^2f\,dv\le C_0\int v_1^2f\,dv=C_0P$. Higher moments are absorbed faster than they are transported, so no energy
flux is lost. By lower semicontinuity of the relative entropy a weak limit of velocity distributions with bounded entropy
production is a Dirac mass or has a density; this excludes concentration at $v_1=0$. For truncated equations the profile is
found by an index argument on the convex set of nonnegative states with given fluxes, without continuation from weak shocks.
In the limit the profile can break only into finitely many pieces with end states $M_-$, $M_+$, and one of them goes from
$M_-$ to $M_+$.

\emph{What remains.} Uniqueness, regularity, monotonicity and stability of strong profiles; other collision kernels.
```

## Errata after the audit

*Added on 22 December 2026, 07:39 PT, last change 08:09 PT. The version that was audited and is quoted in the reports has the md5 c901abeb73a17991e7e731b71d69dcaa; nothing above this line was changed.*

Two hostile audits (`audit_hostile_A2.md`, 05:38 PT; `audit_hostile_B2.md`, 05:35 PT) and two complete independent proofs (`blind_reconstruction_A3.md`, Section 12.2: the case $\gamma=1$, $b\equiv1$, with Lemma 13 for the energy, 06:35 PT; `blind_reconstruction_B2.md`, 08:02 PT) confirm Theorem 5. No step of the proof changes. The status line at the top ("audit and blind reconstruction pending") is superseded: Theorem 5 is **verified**. A2-W1, ..., B2-F1, ... are the numbers of the two audits.

1. **Meaning of the convergence (B2-F1, A2-W1; Sections 9 and 12).** "$f(x,\cdot)\to M_\pm$ as $x\to\pm\infty$" stands for Theorem 5(c): $\int\psi f\,dv\to\int\psi M_\pm dv$ for $\psi\in C_c(\{\xi\ne0\})$, and convergence in $L^1(\mathbb R^3)$ in measure with respect to $x$. In Section 12 read "for almost every $x$" instead of "$\sup_x$". (With `constructor_A4.md`, Theorem 6, the convergence holds in $L^1((1+|v|^2)dv)$ for every $x\to\pm\infty$, and the bound for every $x$.)
2. **Positivity and parameters (A2-W2).** Read "$f>0$ almost everywhere". The transverse mean velocity of $M_\pm$ is zero; this is no restriction, because for $j\ne0$ the jump conditions force equal transverse velocities, and a Galilean transformation removes them.
3. **Lemma 6.4 (B2-F3).** The equality case of the $H$-theorem is needed for functions that are only in $L^1$ with a finite second moment. A complete short proof is in `audit_hostile_B2.md`, 5.4; a second one, by Fourier transform, is Lemma 7.2 of `../boltzmann-shock-profiles-2/constructor_A.md`.
4. **Proposition 6.3 (optional, B2-O1, B2-O2).** Step 3: add "so $(\rho_k)$ is a Cauchy sequence in measure". Step 2(i): $\int|v|^2\hat f_k\,dv\le C_0P/\rho_k\to0$ gives $\mu=\delta_0$ at once, without Lemma 6.1.
5. **What remains open (B2-F2, A2-W3, A2-W5).** The list in Sections 9 and 12 is superseded: bounded density, continuity in $x$, strong convergence and local entropy are proved in `constructor_A4.md`, Gaussian bounds in `../boltzmann-shock-profiles-2/constructor_A.md`, smoothness and the exponential rate in `constructor_A5.md`, other kernels in `constructor_A3.md`. Still open: uniqueness, monotonicity, shape and width, stability, explicit rates. The sentence in A2-W3 that the results of Pogan and Zumbrun "do not yet apply" needs the correction in `audit_hostile_A4.md`, W2: for $T_+>2T_-$ (Mach number larger than $1.939$) their hypothesis is false at $-\infty$.
6. **Credits (literature_A2.md, Section 9).** For the variable $s$: M. Krook, Phys. Rev. 99 (1955) 1896–1897, and C. Cercignani, Transport Theory Statist. Phys. 27 (1998) 257–271. For the alternative "density or Dirac mass" in Lemma 6.1: L. Arkeryd, Banach Center Publ. 66 (2004) 13–27 (stated in words); parts of the proof are known: M. Erbar, J. Eur. Math. Soc. 26 (2024) 4441–4490, Lemma 2.6; S. Mischler, B. Wennberg, Ann. Inst. H. Poincaré C 16 (1999) 467–501, Lemma 2.1. Compactness from the entropy production for the stationary equation: also L. Arkeryd, A. Nouri, Indiana Univ. Math. J. 44 (1995) 815–839.
