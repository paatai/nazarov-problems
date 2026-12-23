Curated by Paata Ivanisvili

# Radial multipliers, sphere sums, endpoint local smoothing and cone multipliers from decoupling (constructor B)

**Problems:** N157, N160, N159, N219. **Role:** constructor B, folder `targets/radial-multipliers-decoupling/`.
**Times (Pacific):** started 22:52 PT, Monday 21 December 2026; see the last line of the file for the end. `constructor_A.md` was not opened before this file was finished.
**Origin of the method:** the iterated density decomposition with smooth angular masks is due to X. Lai (*Radial Fourier multipliers on a fixed annulus*, preprint, hexagonmath.org/2612.04130v2, 19 December 2026; unrefereed; automated assistance disclosed by the author), called "the manuscript" below. The density decomposition itself is due to Heo–Nazarov–Seeger. What is new here: the replacement of its two unrefereed inputs by $\ell^2$ decoupling, the observation that for $d\ge4$ the product structure is not needed, and the consequences.

## 0. Status: PROVED (pending hostile audit and blind reconstruction)

Let $p_1=\frac{2(d+1)}{d+3}$ and $p_c=\frac{2d}{d+1}$; $p_1$ is the Stein–Tomas exponent and $\frac{2(d-1)}{d+1}<p_1<p_c$.

* **Unconditional** (input: the Bourgain–Demeter decoupling theorem for the cone; for Theorem 4 also a corollary of Heo–Nazarov–Seeger. For $d=3$ the elementary incidence estimates of the manuscript are needed; they are proved in Appendix A): for $1<p<p_1$ and $d\ge3$ the characterization of radial multipliers asked for in N157, for *all* bounded radial $m$; for $d\ge4$ also Hypothesis $\mathrm{Sph}(p,d)$ (N160), the weak-type endpoint for cone multipliers (N159(b)), and the endpoint local smoothing estimate (N219) for $q>p_1'=\frac{2(d+1)}{d-1}$. The ranges known before are $\frac{2(d-1)}{d+1}$ for $d\ge4$ and essentially nothing for $d=3$ (restricted strong type for $p<\frac{13}{12}$ in one annulus).
* **Conditional** on (LS)$_d$ and (RS)$_d$ (defined below; (LS)$_d$ is Sogge's conjecture at the critical exponent, problem N158): the same statements with $p_1$ replaced by $p_c$, i.e. in the full conjectured range.
* **Conditional** on (LS)$_d$ alone: N159(a), the cone multiplier theorem in $\mathbb R^{d+1}$, for all $d\ge2$ and $1<p<p_c$.

**Not claimed:** anything at $p=p_1$ or $p=p_c$; $d=2$ except N159(a); for $d=3$ nothing about N160, N159(b), N219; no statement about (LS)$_d$ or (RS)$_d$ themselves.

---

## 1. Claims

**Conventions.** $\hat f(\xi)=\int f(x)e^{-2\pi i\langle x,\xi\rangle}dx$, $\check f(x)=\hat f(-x)$; $m(D)$ is the Fourier multiplier with symbol $m$; $T_m=m(D)$. $\sigma_r$ is surface measure on $\{|x|=r\}\subset\mathbb R^d$ (total mass $|S^{d-1}|r^{d-1}$), $\sigma=\sigma_1$. $q_c=p_c'=\frac{2d}{d-1}$, $q_1=p_1'=\frac{2(d+1)}{d-1}$.

**(LS)$_d$.** With $q=q_c$: for every $\chi_0\in C_c^\infty(\mathbb R^d\setminus\{0\})$ and $\varepsilon>0$ there is $C$ with
$$\|e^{2\pi it|D|}\chi_0(D)g\|_{L^{q}(\mathbb R^d\times[R,2R])}\le CR^{\frac1q+\varepsilon}\|g\|_{L^q(\mathbb R^d)}\qquad(R\ge1).$$

**(RS)$_d$.** With $q=q_c$: for all $C_0\ge1$, $\varepsilon>0$ there is $C$ such that for $D\ge1$, every maximal $D^{-1}$-separated set $\Theta\subset S^{d-1}$ and all Schwartz functions $f_\theta$ on $\mathbb R^{d+1}$ with $\mathrm{supp}\,\hat f_\theta\subset\{(\xi,\rho):C_0^{-1}\le|\xi|\le C_0,\ |\tfrac{\xi}{|\xi|}-\theta|\le\tfrac{C_0}D,\ |\rho-|\xi||\le\tfrac{C_0}{D^2}\}$: $\ \|\sum_\theta f_\theta\|_q\le CD^\varepsilon\|(\sum_\theta|f_\theta|^2)^{1/2}\|_q$.

*(In the sources both hold with powers of a logarithm instead of $R^\varepsilon$, $D^\varepsilon$: (LS)$_d$ is Theorem 1.2 of the manuscript of 25 October 2026 discussed on the sheet N158, (RS)$_d$ is Theorem 1 of F. Temur, arXiv:2611.07085. For $d=2$ both are theorems of Guth–Wang–Zhang.)*

**Convention on $p_\sharp$.** In Theorems 1–5, $p_\sharp$ denotes $p_1$ (then the theorem is unconditional) or $p_c$ (then (LS)$_d$ and (RS)$_d$ are assumed).

**Theorem 1 (one annulus; N157, second question).** Let $d\ge3$, $1<p<p_\sharp$, $0<a<b$. There is $C$ such that $\|K*f\|_p\le C\|K\|_p\|f\|_p$ for all $f\in L^p(\mathbb R^d)$ and all radial $K\in L^p(\mathbb R^d)$ with $\mathrm{supp}\,\hat K\subset\{a\le|\xi|\le b\}$. Hence for radial $m$ supported there, $\|T_m\|_{L^p\to L^p}\asymp\|\check m\|_p$.

**Theorem 2 (all radial multipliers; N157, first question).** Let $d\ge3$, $1<p<p_\sharp$, and let $\eta\ne0$ be a Schwartz function on $\mathbb R^d$. For every bounded measurable radial $m$: $\ \|T_m\|_{L^p\to L^p}\asymp\sup_{t>0}t^{d/p}\|T_m[\eta(t\,\cdot)]\|_p$, with constants depending only on $d,p,\eta$.

**Theorem 3 (N160).** Let $d\ge4$, $1\le p<p_\sharp$. Then Hypothesis $\mathrm{Sph}(p,d)$ of Heo–Nazarov–Seeger holds: with their $\psi$,
$$\Big\|\int_{\mathbb R^d}\int_1^\infty h(y,r)\,\sigma_r*\psi(\cdot-y)\,dr\,dy\Big\|_p\le C\Big(\int_{\mathbb R^d}\int_1^\infty|h(y,r)|^pr^{d-1}dr\,dy\Big)^{1/p}.$$

**Theorem 4 (N159(b)).** Let $d\ge4$, $1<p<p_\sharp$, $\lambda=d(\frac1p-\frac12)-\frac12$. Then the multiplier $\rho_\lambda(\xi,\tau)=(1-|\xi|^2/\tau^2)_+^\lambda$ is of weak type $(p,p)$ on $\mathbb R^{d+1}$.

**Theorem 5 (N219).** Let $d\ge4$, $p_\sharp'<q<\infty$, $\alpha=\frac{d-1}2-\frac dq$. Then $\big(\int_1^2\|e^{it\sqrt{-\Delta}}f\|_{L^q(\mathbb R^d)}^qdt\big)^{1/q}\le C\|(I-\Delta)^{\alpha/2}f\|_{L^q(\mathbb R^d)}$.

**Theorem 6 (N159(a)).** Let $d\ge2$ and assume (LS)$_d$. If $1<p<p_c$ and $\lambda>d(\frac1p-\frac12)-\frac12$, then $\rho_\lambda$ is a bounded multiplier on $L^p(\mathbb R^{d+1})$.

**The central estimate (Theorem 8.2)** is a discrete inequality with a gain for dense sets; Theorems 1–5 follow from it.

**Allowed black boxes.** Bourgain–Demeter, Ann. of Math. 182 (2015), Theorem 1.2 (cone); for Theorem 4: Corollary 1.3 of Heo–Nazarov–Seeger, J. Geom. Anal. 21 (2011); standard facts (Bessel asymptotics, maximal function and Littlewood–Paley theorems of Fefferman–Stein, Khinchin's inequality, sampling of band-limited functions).

---

## 2. Claim ledger and table for the sheets

| # | Claim | Tag |
|---|---|---|
| L1 | Local estimates (L$_q$), (S$_q$) at $q=q_1$ (Prop. 4.1) | [proved] from Bourgain–Demeter |
| L2 | (L$_q$), (S$_q$) at $q=q_c$ (Prop. 4.2) | [conditional on (LS)$_d$, (RS)$_d$] |
| L3 | Iteration in the flat model (Prop. 5.1) | [proved] for every $q>2$ with (L$_q$), $d\ge3$ |
| L4 | Scalar products of smoothed spheres (Lemma 6.2) | [proved] |
| L5 | Distant parameters, $d\ge4$, arbitrary sets (Prop. 7.1) | [proved] |
| L6 | Distant parameters, $d=3$, product sets (Prop. 7.2) | [proved]; the incidence estimates (Lemma M) are proved in Appendix A, following Sections 6–7 of the manuscript |
| L7 | Level sets and discrete inequality with gain (Prop. 8.1, Theorem 8.2) | [proved] given (L$_q$), (S$_q$) |
| T1, T2 | Theorems 1, 2 for $p<p_1$ | [proved] |
| T3, T5 | Theorems 3, 5 for $p<p_1$, $q>q_1$ | [proved] |
| T4 | Theorem 4 for $p<p_1$ | [proved] from T3 and HNS II, Cor. 1.3 |
| T1–T5 | for $p<p_c$ | [conditional on (LS)$_d$, (RS)$_d$] |
| T6 | Theorem 6 | [conditional on (LS)$_d$]; for $d=2$ known (Guth–Wang–Zhang) |

| Problem | $d$ | Range | Rests on | Known before |
|---|---|---|---|---|
| N157, one annulus | $3$ | $1<p<\frac43$ | decoupling | $p<\frac{13}{12}$, restricted strong type (Cladek) |
| N157, one annulus | $4$ | $1<p<\frac{10}7$ | decoupling | $p<\frac{36}{29}$ (Cladek) |
| N157, one annulus | $\ge5$ | $1<p<\frac{2(d+1)}{d+3}$ | decoupling | $p<\frac{2(d-1)}{d+1}$ (HNS I) |
| N157, all radial $m$ | $3$ | $1<p<\frac43$ | decoupling | nothing |
| N157, all radial $m$ | $\ge4$ | $1<p<\frac{2(d+1)}{d+3}$ | decoupling | $p<\frac{2(d-1)}{d+1}$ (HNS I) |
| N160 | $\ge4$ | $1\le p<\frac{2(d+1)}{d+3}$ | decoupling | $p<\frac{2(d-1)}{d+1}$ (HNS I) |
| N159(b) | $\ge4$ | $1<p<\frac{2(d+1)}{d+3}$ | decoupling, HNS II | $p<\frac{2(d-1)}{d+1}$ (HNS II) |
| N219 | $\ge4$ | $\frac{2(d+1)}{d-1}<q<\infty$ | decoupling | $q>\frac{2(d-1)}{d-3}$ (HNS I) |
| N157 (both questions) | $\ge3$ | $1<p<\frac{2d}{d+1}$ (all) | (LS)$_d$, (RS)$_d$ | – |
| N160, N159(b) | $\ge4$ | $p<\frac{2d}{d+1}$ (all) | (LS)$_d$, (RS)$_d$ | – |
| N219 | $\ge4$ | $q>\frac{2d}{d-1}$ (all) | (LS)$_d$, (RS)$_d$ | – |
| N159(a) | $\ge2$ | $1<p<\frac{2d}{d+1}$, $\lambda>d(\frac1p-\frac12)-\frac12$ (all) | (LS)$_d$ | $d=2$ all; $d\ge3$: $p<\frac{2(d+1)}{d+3}$ (decoupling) |

**Relation to the manuscript.** For the reader who wants to compare: 

| Manuscript | Here | Change |
|---|---|---|
| Lemma 2.1 | (3.4) | – |
| Section 3.3 | (8.1)–(8.3) | arbitrary dominating function for $d\ge4$ |
| Lemmas 4.1, 4.2 (from (LS), (RS)) | Prop. 4.2 | loss $Z^\varepsilon$ instead of logarithms |
| – | **Prop. 4.1** (from decoupling) | new |
| Prop. 5.1 | Prop. 5.1 | general $q$, recursion with fixed point $E^{-1/(q-2)}$, losses $Z^\varepsilon$; proof written out |
| Sections 6, 7 ($d=3$) | Lemma M, Appendix A | none; proof written out |
| (8.1), (8.2), Lemma 8.1 | Lemmas 6.1, 6.2 | none; proofs written out |
| Lemma 8.2 | Props. 7.1, 7.2 | Prop. 7.1: arbitrary sets for $d\ge4$ |
| Lemma 9.1 | (S$_q$), Prop. 4.1, Steps 5, 6 | from decoupling |
| (9.2)–(9.6), Section 9.3 | Prop. 8.1, Theorem 8.2 | general $q$; gain $u_0^{-\kappa}$ |
| Theorem A | Theorem 1, $p_\sharp=p_c$ | – |
| – | Cor. 8.3, Prop. 9.1, Theorems 2–6 | new |

So no statement of the manuscript is used without proof.

---

## 3. Notation

$d\ge3$ in Sections 3–13. $s=\frac{d-1}2$ (so $s\ge1$). $C,c$ denote constants that may change; they never depend on the finite sets, the coefficients, $L$, $u$, $U$, $\lambda$, unless a dependence is displayed. A parameter is $P=(y,r)\in\mathbb R^d\times\mathbb R$. A set of parameters is *separated* if different points have distance $\ge1$. For $\omega\in S^{d-1}$ let $\pi_\omega(P)=r+\langle y,\omega\rangle$; so $|\pi_\omega(P)|\le2|P|$.

**Caps.** For $D\ge1$ let $\Theta_D$ be a maximal $D^{-1}$-separated subset of $S^{d-1}$ and $\{\lambda_{D,\theta}\}_{\theta\in\Theta_D}$ a smooth partition of unity on $S^{d-1}$, $\lambda_{D,\theta}\ge0$ supported in $|\omega-\theta|\le2/D$, with $j$-th derivatives $\le C_jD^j$. Each $\omega$ lies in at most $C$ of these supports, and $\#\Theta_D\le CD^{d-1}$.

**Parabolic coordinates.** For $D\ge10$, $\theta\in\Theta_D$ let
$$L_{D,\theta}(y,r)=(b,z,a)=\Big(r+\langle y,\theta\rangle,\ \frac{y-\langle y,\theta\rangle\theta}D,\ \frac{\langle y,\theta\rangle}{D^2}\Big)\in\mathbb R\times\theta^\perp\times\mathbb R,\qquad \theta^\perp\cong\mathbb R^{d-1}.$$
For $v\in\theta^\perp$, $|v|\le3$, let $\omega_\theta(v)=\theta\sqrt{1-|v|^2/D^2}+v/D$. Every $\omega$ with $|\omega-\theta|\le2/D$ is $\omega_\theta(v)$ with $|v|\le2$. Since $\pi_{\omega_\theta(v)}(P)=r+\langle y,\theta\rangle\sqrt{1-|v|^2/D^2}+\langle y,v\rangle/D$,
$$\pi_{\omega_\theta(v)}(P)=b+\langle z,v\rangle-a\,\kappa_D(v),\qquad \kappa_D(v)=D^2\big(1-\sqrt{1-|v|^2/D^2}\big)=\frac{|v|^2}{1+\sqrt{1-|v|^2/D^2}}.\tag{3.1}$$
$\kappa_D$ is smooth on $|v|<D$, $0\le\kappa_D\le|v|^2$, $\nabla\kappa_D(v)=v(1-|v|^2/D^2)^{-1/2}$, its Hessian is $\ge I$, and its derivatives on $|v|\le3$ are bounded uniformly in $D\ge10$. Moreover $|L_{D,\theta}P|\le2|P|$ and $|P|\le4D^2|L_{D,\theta}P|$. $e_1:=(1,0,0)=L_{D,\theta}(0,1)$. In the chart $v$, $d\sigma(\omega_\theta(v))=D^{-(d-1)}(1-|v|^2/D^2)^{-1/2}dv$.

**Masks.** Let $c_1>0$. A *mask function* is a function $b$ on $\mathbb R^{d+1}$, $|b|\le1$, of the form $b=\mathrm{const}+b^\natural$ with $b^\natural$ Schwartz and $\mathrm{supp}\,\widehat{b^\natural}\subset\{|\cdot|\le c_1\}$. A *mask at scale $D$* is
$$m(P,\omega)=\sum_{\theta\in\Theta_D}\lambda_{D,\theta}(\omega)\,b_\theta(L_{D,\theta}P),\qquad b_\theta\text{ mask functions}.\tag{3.2}$$
Then $|\partial_\omega^jm(P,\omega)|\le C_jD^j$ uniformly in $P$.

**Flat sums.** For a finite set $\mathcal C$ of parameters, coefficients $a_P$, an amplitude $\mathbf a(P,\omega)$ and a function $\phi$ on $\mathbb R$,
$$\mathcal H_{\mathcal C}(\phi,\mathbf a)(\omega,t)=\sum_{P\in\mathcal C}a_P\,\mathbf a(P,\omega)\,\phi(t-\pi_\omega P),\qquad(\omega,t)\in S^{d-1}\times\mathbb R .$$
Norms are taken in $d\sigma(\omega)dt$. A *profile* is a Schwartz function $\phi$ on $\mathbb R$ with $\mathrm{supp}\,\hat\phi$ compact in $\mathbb R\setminus\{0\}$. For a profile $\phi$ and a function $G$ on $S^{d-1}\times\mathbb R$ let
$$\mathcal E_\phi G(P)=\int_{S^{d-1}}(\phi*_tG)(\omega,\pi_\omega P)\,d\sigma(\omega)=\int_{S^{d-1}}\int_{\mathbb R}\hat\phi(\rho)\hat G(\omega,\rho)e^{2\pi i\rho(r+\langle y,\omega\rangle)}d\rho\,d\sigma(\omega)\tag{3.3}$$
($\hat G$ = Fourier transform in $t$). Its Fourier transform in $P=(y,r)$ is carried by the points $(\rho\omega,\rho)$, $\rho\in\mathrm{supp}\,\hat\phi$, of the light cone.

**Spheres.** Fix a radial $\chi\in C_c^\infty(\mathbb R^d\setminus\{0\})$. For $P=(y,r)$, $r\ge1$, put $F_P=\check\chi*\sigma_r(\cdot-y)$.

**Fourier transform of $\sigma$.** There are smooth functions $b_\pm$ on $(0,\infty)$ with $|b_\pm^{(j)}(v)|\le C_jv^{-j}$ and
$$\hat\sigma(\xi)=|\xi|^{-s}\sum_\pm e^{\pm2\pi i|\xi|}b_\pm(|\xi|),\qquad b_\pm(v)=b_{\pm,0}+O(v^{-1})\ (v\ge1)\text{ in the sense of symbols},\quad b_{\pm,0}=e^{\mp i\pi(d-1)/4}.\tag{3.4}$$
(Bessel asymptotics: $\hat\sigma(\xi)=2\pi|\xi|^{1-d/2}J_{d/2-1}(2\pi|\xi|)$.) Also $\hat\sigma_r(\xi)=r^{d-1}\hat\sigma(r\xi)$, so $\hat\sigma_r(\xi)=r^s|\xi|^{-s}\sum_\pm e^{\pm2\pi ir|\xi|}b_\pm(r|\xi|)$.

---

## 4. The two local estimates

**Definition.** Let $q>2$. We say that **(L$_q$)** holds if for every compact band $\{c\le|\rho|\le C\}\subset\mathbb R\setminus\{0\}$ and every $k\in\mathbb N$ there is $c_1>0$ such that for every profile $\phi$ with $\mathrm{supp}\,\hat\phi$ in the band and every $\varepsilon>0$ there is a constant $C_\varepsilon$ with
$$\Big\|\sum_{P\in\mathcal P_0}a_P\prod_{i=1}^jm_i(P,\omega)\,\phi(t-\pi_\omega P)\Big\|_{L^{q'}(S^{d-1}\times\mathbb R)}\le C_\varepsilon Z^\varepsilon\Big(\sum_{P\in\mathcal P_0}|a_P|^{q'}\Big)^{1/q'}\tag{4.1}$$
whenever $0\le j\le k$, $10\le D_1\le\dots\le D_j$, $m_i$ is a mask at scale $D_i$ (with this $c_1$), $Z\ge\max(2,D_j^2)$, and $\mathcal P_0$ is a finite separated set in a cube of side $Z$. We say that **(S$_q$)** holds if for every $\varepsilon>0$, $L\ge1$ and every finite separated $\mathcal P\subset\mathbb R^d\times[L,2L)$
$$\Big\|\sum_{P\in\mathcal P}a_PF_P\Big\|_{L^{q'}(\mathbb R^d)}\le C_\varepsilon L^\varepsilon\Big(L^{d-1}\sum_{P\in\mathcal P}|a_P|^{q'}\Big)^{1/q'} .\tag{4.2}$$

**Proposition 4.1.** (L$_{q_1}$) and (S$_{q_1}$) hold.

*Proof.* Write $q=q_1$, $\kappa=(d-1)(\frac12-\frac1q)=\frac{d-1}{d+1}$. For $\theta\in S^{d-1}$, $0<\delta\le1$ let $\mathrm{Sec}(\theta,\delta;C_0)=\{(\xi,\rho):C_0^{-1}\le|\xi|\le C_0,|\frac\xi{|\xi|}-\theta|\le C_0\delta^{1/2},|\rho-|\xi||\le C_0\delta\}$.

*Step 1 (decoupling).* Bourgain–Demeter, Theorem 1.2, for the cone in $\mathbb R^n$, $n=d+1$, whose critical exponent $\frac{2n}{n-2}$ is $q$: if $\hat f$ is supported in the $\delta$-neighbourhood of $\{(\xi,|\xi|):1\le|\xi|^2\le2\}$, then $\|f\|_q\le C_\varepsilon\delta^{-\varepsilon}(\sum_\theta\|f_\theta\|_q^2)^{1/2}$, $f_\theta$ the pieces over a partition into $\delta^{1/2}$-caps. By dilations, a finite decomposition of the radial variable and of the caps, and smooth projections, this gives for functions $F_\theta$, $\theta\in\Theta\subset\Theta_{\delta^{-1/2}}$, with $\mathrm{supp}\,\hat F_\theta\subset\mathrm{Sec}(\theta,\delta;C_0)$, and then by Hölder's inequality in $\theta$:
$$\Big\|\sum_{\theta\in\Theta}F_\theta\Big\|_q\le C_\varepsilon\delta^{-\varepsilon}\Big(\sum_\theta\|F_\theta\|_q^2\Big)^{1/2}\le C_\varepsilon\delta^{-\varepsilon}(\#\Theta)^{\frac1{d+1}}\Big(\sum_\theta\|F_\theta\|_q^q\Big)^{1/q},\tag{4.3}$$
$C_\varepsilon$ depending also on $C_0$.

*Step 2 (decoupling inside a cap).* Let $1\le D'\le D''$, $\theta'\in S^{d-1}$, and suppose that $\mathrm{supp}\,\hat F_\theta\subset\mathrm{Sec}(\theta,D''^{-2};C_0)$ for $\theta\in\Theta\subset\Theta_{D''}\cap\{|\theta-\theta'|\le C_0/D'\}$. Then
$$\Big\|\sum_{\theta\in\Theta}F_\theta\Big\|_q\le C_\varepsilon(D''/D')^{\kappa+\varepsilon}\Big(\sum_\theta\|F_\theta\|_q^q\Big)^{1/q}.\tag{4.4}$$
If $D''\le C(C_0)D'$, then $\#\Theta\le C$ and (4.4) is trivial. If $D'\le C(C_0)$, it is (4.3) with $\delta=D''^{-2}$, $\#\Theta\le CD''^{d-1}$. Otherwise rotate so that $\theta'=e_1$, write $\xi=(\xi_1,\xi')$ and use the linear coordinates $p=\frac12(\rho+\xi_1)$, $\bar m=\frac12(\rho-\xi_1)$, $\xi'$. Then $4p\bar m-|\xi'|^2=\rho^2-|\xi|^2$. The linear map $S:(p,\bar m,\xi')\mapsto(p,D'^2\bar m,D'\xi')$ multiplies $4p\bar m-|\xi'|^2$ by $D'^2$. On the supports in question $p\asymp1$, $|\xi'|\le C/D'$, $|\rho^2-|\xi|^2|\le C/D''^2$, hence $|\bar m|\le C/D'^2$; so the image points have $\tilde\rho=p+D'^2\bar m\asymp1$ and distance $O(D'^2/D''^2)$ from the cone. A point of the cone with direction $\omega=(\omega_1,\omega')$ has $\xi'/(2p)=\omega'/(1+\omega_1)$, the stereographic coordinate of $\omega$; $S$ multiplies it by $D'$. So $S$ maps $\mathrm{Sec}(\theta,D''^{-2};C_0)$ into $\mathrm{Sec}(\tilde\theta,(D'/D'')^2;C_1)$, where the points $\tilde\theta$ are $cD'/D''$-separated and $C_1$ depends on $C_0$. A linear change of variables multiplies all $L^q$ norms by the same factor. Apply (4.3) with $\delta=(D'/D'')^2$ and $\#\Theta\le C(D''/D')^{d-1}$. This is (4.4).

*Step 3 (one cap).* Let $w$ be a Schwartz function on $\mathbb R^{d+1}$ with $|w|\ge1$ on $[-1,1]^{d+1}$ and $\mathrm{supp}\,\hat w\subset\{|\cdot|\le c_1\}$, and $w_Z(P)=w((P-P_0)/Z)$. Let $\mathrm{supp}\,\hat\phi\subset[c,C]\subset(0,\infty)$. *Claim:* for $1\le D\le Z^{1/2}$, $\theta\in S^{d-1}$ and $G$ supported in $|\omega-\theta|\le2/D$,
$$\|w_Z\mathcal E_\phi G\|_{L^q(\mathbb R^{d+1})}\le C_\varepsilon Z^\varepsilon D^{-\kappa}\|G\|_{L^q(S^{d-1}\times\mathbb R)}.\tag{4.5}$$
Split $G=\sum_\tau G\mathbf 1_\tau$ over a partition into caps $\tau$ of width $Z^{-1/2}$; at most $C(Z^{1/2}/D)^{d-1}$ of them occur. By (3.3) $w_Z\mathcal E_\phi(G\mathbf 1_\tau)$ has Fourier transform in $\mathrm{Sec}(\tau,Z^{-1};C)$. By (4.3), $\|w_Z\mathcal E_\phi G\|_q\le C_\varepsilon Z^\varepsilon(Z^{1/2}/D)^\kappa(\sum_\tau\|w_Z\mathcal E_\phi(G\mathbf 1_\tau)\|_q^q)^{1/q}$. For one $\tau$ we interpolate the linear map $G\mapsto w_Z\mathcal E_\phi(G\mathbf 1_\tau)$ between $L^2$ and $L^\infty$. For fixed $r$, (3.3) shows that $y\mapsto\mathcal E_\phi(G\mathbf 1_\tau)(y,r)$ is the inverse Fourier transform of $\rho\omega\mapsto\rho^{-(d-1)}\hat\phi(\rho)\hat G(\omega,\rho)\mathbf 1_\tau(\omega)e^{2\pi i\rho r}$; by Plancherel's theorem its $L^2(dy)$ norm is $\le C\|G\mathbf 1_\tau\|_2$, and integrating $\sup_y|w_Z(y,r)|^2$ in $r$ gives the norm $CZ^{1/2}$ on $L^2$. On $L^\infty$ the norm is at most $C\sigma(\tau)\le CZ^{-s}$. So on $L^q$ the norm is at most $CZ^{\frac1q-s(1-\frac2q)}=CZ^{\frac dq-s}=CZ^{-\kappa/2}$, because $\frac dq-s=\frac{d-1}2(\frac d{d+1}-1)$. The powers of $Z$ cancel, and $\sum_\tau\|G\mathbf 1_\tau\|_q^q=\|G\|_q^q$. This proves (4.5).

*Step 4 (masks).* By splitting $\hat\phi$ and complex conjugation we may assume $\mathrm{supp}\,\hat\phi\subset[c,C]$, $c>0$. Fix $k$ and take $c_1\le c/(10k)$, $c_1\le1$. The adjoint of the map $(a_P)\mapsto\sum a_P\prod m_i(P,\omega)\phi(t-\pi_\omega P)$ is $G\mapsto(V(P))_{P\in\mathcal P_0}$,
$$V(P)=\int_{S^{d-1}}\prod_{i=1}^j\overline{m_i(P,\omega)}\,(\phi^\sharp*_tG)(\omega,\pi_\omega P)d\sigma(\omega),\qquad\phi^\sharp(t)=\overline{\phi(-t)},\ \ \widehat{\phi^\sharp}=\overline{\hat\phi}.$$
We must show $(\sum_{P\in\mathcal P_0}|V(P)|^q)^{1/q}\le C_\varepsilon Z^\varepsilon\|G\|_q$. Let $P_0$ be the centre of the cube, $w_Z$ as in Step 3. For $\vec\theta=(\theta_1,\dots,\theta_j)$, $\theta_i\in\Theta_{D_i}$, let $\lambda_{\vec\theta}=\prod_i\lambda_{D_i,\theta_i}$; it is nonzero only if the caps meet, so $|\theta_l-\theta_i|\le4/D_i$ for $l\ge i$. Put $\beta_{i,\theta}(P)=\overline{b_{i,\theta}(L_{D_i,\theta}P)}$ and, for $0\le i\le j$,
$$G_{\theta_1\dots\theta_i}=w_Z\sum_{\theta_{i+1},\dots,\theta_j}\Big(\prod_{l>i}\beta_{l,\theta_l}\Big)\mathcal E_{\phi^\sharp}(G\lambda_{\vec\theta}) .$$
Then $w_ZV=G_\emptyset$, $G_{\theta_1\dots\theta_{i-1}}=\sum_{\theta_i}\beta_{i,\theta_i}G_{\theta_1\dots\theta_i}$, $G_{\theta_1\dots\theta_j}=w_Z\mathcal E_{\phi^\sharp}(G\lambda_{\vec\theta})$.

*Fourier support.* We claim that $\beta_{i,\theta_i}G_{\theta_1\dots\theta_i}$ has Fourier transform in $\mathrm{Sec}(\theta_i,D_i^{-2};C)$. The factor $\beta_{l,\theta_l}$ is a superposition of a constant and of exponentials $e^{2\pi i\langle(\beta,\zeta,\alpha),L_{D_l,\theta_l}P\rangle}$, $|(\beta,\zeta,\alpha)|\le c_1$, $\zeta\perp\theta_l$, i.e. of frequency $(\beta\theta_l+\zeta/D_l+\alpha\theta_l/D_l^2,\ \beta)$ in $(y,r)$. So the frequencies that occur are
$$(\xi,\rho')=\Big(\rho\omega+\sum_{l\ge i}\big(\beta_l\theta_l+\tfrac{\zeta_l}{D_l}+\tfrac{\alpha_l\theta_l}{D_l^2}\big)+O(\tfrac1Z),\ \rho+\sum_{l\ge i}\beta_l+O(\tfrac1Z)\Big),\qquad \rho\in[c,C],\ |\omega-\theta_l|\le\tfrac2{D_l}\ (l\ge i).$$
Here $1-\langle\omega,\theta_i\rangle=\frac12|\omega-\theta_i|^2=O(D_i^{-2})$, $1-\langle\theta_l,\theta_i\rangle=O(D_i^{-2})$, $|\langle\zeta_l,\theta_i\rangle|=|\langle\zeta_l,\theta_i-\theta_l\rangle|=O(D_i^{-1})$, $D_l\ge D_i$ and $Z\ge D_i^2$. Hence $\langle\xi,\theta_i\rangle=\rho'+O(D_i^{-2})$, the component of $\xi$ orthogonal to $\theta_i$ is $O(D_i^{-1})$, and $\rho'\ge c-kc_1-O(c_1)\ge c/2$. So $|\xi|=\rho'+O(D_i^{-2})$ and $\xi/|\xi|=\theta_i+O(D_i^{-1})$, as claimed.

*Decoupling step by step.* Put $D_0=1$. For fixed $\theta_1,\dots,\theta_{i-1}$ the directions $\theta_i$ that occur satisfy $|\theta_i-\theta_{i-1}|\le4/D_{i-1}$. By (4.4) and $|\beta_{i,\theta_i}|\le1$,
$$\|G_{\theta_1\dots\theta_{i-1}}\|_q\le C_\varepsilon\Big(\frac{D_i}{D_{i-1}}\Big)^{\kappa+\varepsilon}\Big(\sum_{\theta_i}\|G_{\theta_1\dots\theta_i}\|_q^q\Big)^{1/q}\qquad(1\le i\le j).$$
Multiply these inequalities, and use (4.5) with $D=D_j$ for $G\lambda_{\vec\theta}$, which is supported in $|\omega-\theta_j|\le2/D_j$ (for $j=0$ use (4.5) with $D=1$ on a finite partition):
$$\|w_ZV\|_q\le C_\varepsilon D_j^{\kappa+\varepsilon}\Big(\sum_{\vec\theta}\|w_Z\mathcal E_{\phi^\sharp}(G\lambda_{\vec\theta})\|_q^q\Big)^{1/q}\le C_\varepsilon D_j^{\kappa+\varepsilon}Z^\varepsilon D_j^{-\kappa}\Big(\sum_{\vec\theta}\|G\lambda_{\vec\theta}\|_q^q\Big)^{1/q}\le C_\varepsilon Z^{2\varepsilon}\|G\|_q,$$
because $0\le\lambda_{\vec\theta}\le1$ and $\sum_{\vec\theta}\lambda_{\vec\theta}=1$.

*Sampling.* $w_ZV$ has Fourier transform in a fixed ball, so $w_ZV=(w_ZV)*\Psi$ with a fixed Schwartz function $\Psi$, and $|w_ZV(P)|^q\le C_N\int|w_ZV(P')|^q(1+|P-P'|)^{-N}dP'$. Sum over the separated set $\mathcal P_0$ and use $|w_Z|\ge1$ on the cube. This proves (4.1).

*Step 5 (local smoothing at $q_1$).* For $\chi_0\in C_c^\infty(\mathbb R^d\setminus0)$, $R\ge1$:
$$\|e^{\pm2\pi it|D|}\chi_0(D)g\|_{L^q(\mathbb R^d\times[R,2R])}\le C_\varepsilon R^{\frac1q+\frac\kappa2+\varepsilon}\|g\|_q ,\qquad \tfrac\kappa2=\tfrac{d-1}2-\tfrac dq .\tag{4.6}$$
Let $w_0$ be Schwartz on $\mathbb R$, $\mathrm{supp}\,\hat w_0$ compact, $|w_0|\ge1$ on $[1,2]$. Let $\chi_0=\sum_\tau\chi_0p_\tau$ be a smooth decomposition into sectors of angular width $R^{-1/2}$. The function $w_0(t/R)e^{2\pi it|D|}(\chi_0p_\tau)(D)g(x)$ has space-time Fourier transform in $\mathrm{Sec}(\tau,R^{-1};C)$, so by (4.3) the left side of (4.6) is at most $C_\varepsilon R^\varepsilon(R^{\frac{d-1}2})^{\frac1{d+1}}(\sum_\tau\|w_0(\tfrac tR)e^{2\pi it|D|}(\chi_0p_\tau)(D)g\|_{L^q(\mathbb R^{d+1})}^q)^{1/q}$. After removing the translation $e^{2\pi it\langle\tau,\xi\rangle}$ the symbol $e^{2\pi it|\xi|}\chi_0p_\tau$ is, in the coordinates adapted to the sector, smooth with derivatives $O((1+|t|/R)^N)$, so the operator has norm $\le C(1+|t|/R)^N$ on $L^q$, relative to a slightly larger projection $\tilde p_\tau(D)$. Finally $(\sum_\tau\|\tilde p_\tau(D)g\|_q^q)^{1/q}\le C\|g\|_q$ for $2\le q\le\infty$ (interpolate $q=2$ and $q=\infty$). Integration in $t$ gives the factor $R^{1/q}$. The minus sign follows by conjugation.

*Step 6 (one shell).* We prove: **(4.6) with some $q\ge2$ and $\frac\kappa2$ replaced by $\frac{d-1}2-\frac dq$ implies (S$_q$).** The adjoint of $(a_P)\mapsto\sum a_PF_P$ is $g\mapsto(\overline\chi(D)\sigma_r*g)(y)$ (up to conjugations), with symbol $\overline\chi(\xi)r^s|\xi|^{-s}\sum_\pm e^{\pm2\pi ir|\xi|}b_\pm(r|\xi|)$. Let $\chi_0\in C_c^\infty(\mathbb R^d\setminus0)$ be $1$ on $\mathrm{supp}\,\chi$ and supported in a cube $\{|\xi|_\infty<A_1/2\}$. The functions $\overline\chi(\xi)|\xi|^{-s}b_\pm(r|\xi|)$ have derivatives bounded uniformly in $r\ge1$; expand them in Fourier series on this cube: $\sum_{n\in\mathbb Z^d}c_n^\pm(r)e^{2\pi i\langle n,\xi\rangle/A_1}$, $|c^\pm_n(r)|\le C_N(1+|n|)^{-N}$. So the adjoint is bounded at $P=(y,r)$, $L\le r<2L$, by $CL^s\sum_{\pm,n}(1+|n|)^{-N}|\mathcal W_\pm(y+n/A_1,r)|$, $\mathcal W_\pm(y,r)=e^{\pm2\pi ir|D|}\chi_0(D)g(y)$. The function $w_0(r/L)\mathcal W_\pm(y,r)$ has Fourier transform in a fixed ball of $\mathbb R^{d+1}$, so by sampling $\sum_{P\in\mathcal P}|\mathcal W_\pm(y+n/A_1,r)|^q\le C\int\!\!\int|w_0(r/L)\mathcal W_\pm(y,r)|^qdy\,dr$. Decompose $\{|r|\le1\}$ (where $\mathcal W_\pm(\cdot,r)$ is bounded on $L^q$) and $\{|r|\asymp2^j\}$, and use (4.6) and the decay of $w_0$: the integral is $\le C_\varepsilon L^{1+q(\frac{d-1}2-\frac dq)+\varepsilon}\|g\|_q^q$. Since $s+\frac1q+\frac{d-1}2-\frac dq=(d-1)(1-\frac1q)=\frac{d-1}{q'}$, the adjoint has norm $\le C_\varepsilon L^{\frac{d-1}{q'}+\varepsilon}$ from $L^q$ to $\ell^q(\mathcal P)$. This is (S$_q$). $\square$

**Proposition 4.2.** If (LS)$_d$ and (RS)$_d$ hold, then (L$_{q_c}$) and (S$_{q_c}$) hold.

*Proof.* (S$_{q_c}$) is Step 6 above, since $\frac{d-1}2-\frac d{q_c}=0$. For (L$_{q_c}$) let $q=q_c$.

*Flat extension.* For every profile $\phi$, $P_0$ and $Z\ge2$: $\|\mathcal E_\phi G\|_{L^q(B(P_0,Z))}\le C_\varepsilon Z^\varepsilon\|G\|_q$. (This is Lemma 4.1 of the manuscript.) A translation of $P$ by $P_0$ is the isometry $G(\omega,t)\mapsto G(\omega,t+\pi_\omega P_0)$, so take $P_0=0$; by conjugation $\mathrm{supp}\,\hat\phi\subset(0,\infty)$; and we may suppose $G=0$ for $|t|>5Z$, since the rest contributes $O(Z^{-N})\|G\|_q$. Let $R=(100Z)^{4d+10}$, $f(x)=G(x/|x|,|x|-R)$; then $\|f\|_q\le CR^{(d-1)/q}\|G\|_q$. Let $\eta(\rho)=\hat\phi(\rho)/(b_{-,0}\rho^s)$. The kernel of $e^{2\pi iT|D|}\eta(|D|)$ is $\int_0^\infty e^{2\pi iT\rho}\eta(\rho)\hat\sigma(\rho x)\rho^{d-1}d\rho$, by (3.4) equal to $|x|^{-s}(\phi(T-|x|)+O(R^{-1}))$ for $T,|x|\in[R/2,2R]$. For $|(y,r)|\le Z$, $|t|\le5Z$ we have $|y-(R+t)\omega|=R+t-\langle y,\omega\rangle+O(Z^2/R)$. Hence
$$R^{-s}\,e^{2\pi i(R+r)|D|}\eta(|D|)f(y)=\mathcal E_\phi G(y,r)+O(Z^2/R)\,\|G\|_{L^1},\qquad\|G\|_{L^1}\le CZ\|G\|_q .$$
The $L^q(B(0,Z))$ norm of the error is $\le C\|G\|_q$. By (LS)$_d$ on $[R/2,R]\cup[R,2R]$ the $L^q$ norm of the left side is $\le C_\varepsilon R^{-s+\frac1q+\varepsilon+\frac{d-1}q}\|G\|_q=C_\varepsilon R^\varepsilon\|G\|_q$, as $s=d/q$. Since $R$ is a power of $100Z$, the claim follows. By the decay of $w$, also $\|w_Z\mathcal E_\phi G\|_q\le C_\varepsilon Z^\varepsilon\|G\|_q$.

*Masks.* (This is Lemma 4.2 of the manuscript.) Keep the notation and the verification of the Fourier supports of Step 4 above. (RS)$_d$ extends to families $f_{\theta,\nu}$: $\|(\sum_\nu|\sum_\theta f_{\theta,\nu}|^2)^{1/2}\|_q\le C_\varepsilon D^\varepsilon\|(\sum_{\theta,\nu}|f_{\theta,\nu}|^2)^{1/2}\|_q$; apply it to $\sum_\nu\epsilon_\nu f_{\theta,\nu}$ with random signs and use Khinchin's inequality, scalar on the left and $\ell^2_\theta$-valued on the right. Apply this at $D_1$ to $G_\emptyset=\sum_{\theta_1}\beta_{1,\theta_1}G_{\theta_1}$ and drop $|\beta_{1,\theta_1}|\le1$; then at $D_2$ with $\nu=\theta_1$, and so on. After $j$ steps $\|w_ZV\|_q\le C_\varepsilon Z^\varepsilon\|(\sum_{\vec\theta}|w_Z\mathcal E_{\phi^\sharp}(G\lambda_{\vec\theta})|^2)^{1/2}\|_q$. The flat extension estimate for the linear operator $w_Z\mathcal E_{\phi^\sharp}$ extends to $\ell^2$-valued functions (Khinchin again), so this is $\le C_\varepsilon Z^{2\varepsilon}\|(\sum_{\vec\theta}\lambda_{\vec\theta}^2)^{1/2}G\|_q\le C_\varepsilon Z^{2\varepsilon}\|G\|_q$. Conclude by sampling as in Step 4. $\square$


---

## 5. The iteration in the flat model

Fix $q>2$ with (L$_q$), and $\varsigma=\frac1{q-2}$. (For $q=q_c$: $\varsigma=s$; for $q=q_1$: $\varsigma=s/2$.) This section follows Section 5 of the manuscript; it is written out because the exponent and the losses are different.

**Proposition 5.1.** Let $d\ge3$, let $\phi$ be a profile, $k\ge1$ and $B\ge2$ integers, $0<\delta<1$. There are $K_d$ (a power of 2 depending on $d$), $M=M(d,q)$, $\Gamma=\Gamma(d,q,B,k)$ and $C=C(d,q,\phi,k,B,\delta)$ such that the following holds. Let $U\ge2$ be dyadic and $1\le E\le U$. Define dyadic numbers
$$Z_0=1,\qquad D_i=(UZ_{i-1})^{M},\quad X_i=K_d(UD_i)^B,\quad T_i=K_dX_i,\quad Z_i=K_dD_i^2T_i\qquad(1\le i\le k),$$
so $Z_k\le CU^\Gamma$. For every finite separated set $\mathcal P_0\subset\mathbb R^{d+1}$ with $N$ elements and all $|a_P|\le1$ there are masks $m_i$ at scales $D_i$, with values in $[0,1]$, such that for $\mathbf b_0=1$, $\mathbf b_i=m_1\cdots m_i$ and $\mu_i=E^{-\varsigma(1-(2/q)^i)}$
$$\sum_{\ell(Q)=Z_k}\|\mathcal H_{Q\cap\mathcal P_0}(\phi,\mathbf b_k)\|_{L^1}\le CU^\delta\mu_kN,\tag{5.1}$$
$$\sum_{\ell(Q)=X_i}\|\mathcal H_{Q\cap\mathcal P_0}(\phi,\mathbf b_{i-1}-\mathbf b_i)\|_{L^2}^2\le CU^\delta EN\qquad(1\le i\le k).\tag{5.2}$$
The sums run over dyadic cubes of $\mathbb R^{d+1}$; $|\partial_\omega^j\mathbf b_i(P,\omega)|\le C_{j,k}D_i^j$.

Note $\mu_0=1$ and $\mu_i=(\mu_{i-1}^2/E)^{1/q}$, because $x_i=\varsigma(1-(2/q)^i)$ satisfies $x_i=(1+2x_{i-1})/q$ ($\varsigma(q-2)=1$). Also $\mu_i\ge E^{-\varsigma}\ge U^{-\varsigma}$.

### 5.1. An oscillatory integral

For $\ell=(b,z,a)$ put $\mathsf P_\ell(v)=b+\langle z,v\rangle-a\kappa_D(v)$, so $\pi_{\omega_\theta(v)}P=\mathsf P_{L_{D,\theta}P}(v)$.

**Lemma 5.2.** Let $0<c<C$. There are $J_*,M_*$ depending on $d$ such that the following holds for $D\ge10$. Let $u_1,u_2$ be smooth on $\mathbb R^{d-1}\times\mathbb R$, zero for $|v|\ge\frac52$, with Fourier transforms in $t$ supported in $\{c\le|\rho|\le C\}$ and $|\partial_v^\gamma\partial_t^hu_j(v,t)|\le A_j(1+|t|)^{-M_*}$ for $|\gamma|+h\le J_*$. Let $g(v)$ be smooth with bounded derivatives. Then
$$\Big|\int\!\!\int u_1(v,t-\mathsf P_{\ell_1}(v))\overline{u_2(v,t-\mathsf P_{\ell_2}(v))}g(v)\,dt\,dv\Big|\le C'A_1A_2(1+|\ell_1-\ell_2|)^{-s}.$$

*Proof.* Let $\ell=\ell_1-\ell_2=(b,z,a)$, $R=|\ell|$; we may assume $R\ge1$. By Parseval in $t$ the integral is $\int\!\!\int A(v,\rho)e^{-2\pi i\rho\mathsf P_\ell(v)}dv\,d\rho$ with $A=\hat u_1\overline{\hat u_2}g$ supported in $|v|\le\frac52$, $c\le|\rho|\le C$, and with derivatives $\le C'A_1A_2$. On $|v|\le\frac52$, $D\ge10$: $|\nabla\kappa_D|\le3$ and $\kappa_D\le\frac{25}4$.
(i) $|a|\le\frac R{120}$, $|z|\ge\frac R{20}$. Then $|\nabla_v\mathsf P_\ell|\ge\frac R{20}-\frac{3R}{120}=\frac R{40}$, the higher $v$-derivatives of $\mathsf P_\ell$ are $\le CR$, and integration by parts in $v$ gives $O(R^{-N}A_1A_2)$.
(ii) $|a|\le\frac R{120}$, $|z|<\frac R{20}$. Then $|b|\ge R(1-\frac1{120}-\frac1{20})$ and $|\mathsf P_\ell(v)|\ge\frac{9R}{10}-\frac R8-\frac R{19}\ge\frac R2$; integrate by parts in $\rho$.
(iii) $|a|\ge\frac R{120}$. The map $\nabla\kappa_D$ is a bijection of $\{|v|<D\}$ onto $\mathbb R^{d-1}$; let $\nabla\kappa_D(v_0)=z/a$. As the Hessian of $\kappa_D$ is $\ge I$ on the convex set $|v|<D$, $|\nabla_v\mathsf P_\ell(v)|=|a||\nabla\kappa_D(v)-\nabla\kappa_D(v_0)|\ge|a||v-v_0|\ge cR|v-v_0|$. The set $|v-v_0|\le2R^{-1/2}$ contributes $O(R^{-(d-1)/2}A_1A_2)$. For dyadic $h\in[R^{-1/2},1]$ a smooth cutoff to $|v-v_0|\asymp h$ and the substitution $v=v_0+hx$ give a phase with gradient $\ge cRh^2$ and higher derivatives $\le CRh^2$, and an amplitude with bounded derivatives; $N$ integrations by parts give $O(h^{d-1}(Rh^2)^{-N}A_1A_2)$. For $2N>d-1$ the sum over $h$ is $O(R^{-(d-1)/2}A_1A_2)$. On $|v-v_0|\ge\frac12$ we get $O(R^{-N}A_1A_2)$. $\square$

### 5.2. Set-up of one step

Let $\mathrm{supp}\,\hat\phi\subset\{c\le|\rho|\le C\}$. Choose profiles $\phi_k=\phi,\phi_{k-1},\dots,\phi_0$ and $c_2>0$ with all $\hat\phi_i$ supported in $\{\frac c2\le|\rho|\le2C\}$ and $\hat\phi_{i-1}=1$ on the $c_2$-neighbourhood of $\mathrm{supp}\,\hat\phi_i\cup\mathrm{supp}\,\hat\phi$. Let $c_1\le c_2$ be admissible in (L$_q$) for this band and $k$. Let $\varepsilon_1>0$ be small, depending on $\delta,k,\Gamma$ (chosen at the end of 5.4), and let $H_0$ be the least dyadic number $\ge100U^{\delta/8}$. $K$ denotes an arbitrarily large number; $O(U^{-K})$ means $\le C_KU^{-K}$ for every $K$, with $C_K$ depending also on $\delta$. We take $M\ge100d+\varsigma+1$.

We construct the masks inductively and prove
$$\sum_{\ell(Q)=Z_i}\|\mathcal H_{Q}(\phi_i,\mathbf b_i)\|_{L^1}\le\mathsf A_i\mu_iN\qquad(0\le i\le k)\tag{5.3}$$
with constants $\mathsf A_i\ge1$. ($\mathcal H_Q$ means $\mathcal H_{Q\cap\mathcal P_0}$.) For $i=0$ this is the triangle inequality, as a unit cube contains at most $C$ points of $\mathcal P_0$ and $\|\phi_0(\cdot-\pi_\omega P)\|_{L^1(d\sigma dt)}\le C$.

Assume (5.3) with $i-1$ in place of $i$. Abbreviate
$$D=D_i,\ X=X_i,\ T=T_i,\ Z=Z_{i-1},\ \mu=\mu_{i-1},\ \mathsf A=\mathsf A_{i-1},\ \psi=\phi_{i-1},\ \mathbf b=\mathbf b_{i-1},\qquad\Lambda_*=E/\mu\ (\ge1).$$
Thus $Z/D\le U^{-M}$ and $D_{i-1}\le Z$.

$\mathcal C$ runs over the dyadic cubes of side $Z$ which meet $\mathcal P_0$; choose $P_{\mathcal C}\in\mathcal C\cap\mathcal P_0$, and write $\#\mathcal C$ for $\#(\mathcal C\cap\mathcal P_0)$. For $\theta\in\Theta_D$, $|v|\le3$, $P\in\mathcal C$ let
$$w_P(v)=\pi_{\omega_\theta(v)}(P-P_{\mathcal C}),\qquad\Delta_P(v)=L_{D,\theta}(P-P_{\mathcal C})-w_P(v)e_1 .$$
Then $|w_P(v)|\le4dZ$; all derivatives of order $\ge1$ of $w_P$, the difference $w_P(v)-\pi_\theta(P-P_{\mathcal C})$, and all derivatives of order $\ge0$ of $\Delta_P$ are $O(Z/D)$, because $\omega_\theta(v)-\theta$ and its derivatives are $O(1/D)$. The derivatives of order $\ge1$ of $v\mapsto\mathbf b(P,\omega_\theta(v))$ are $O(D_{i-1}/D)=O(Z/D)$. For multiindices $\gamma$ with $|\gamma|<J$ ($J$ fixed later) put
$$h_{\mathcal C,\gamma}(v,x)=\sum_{P\in\mathcal C}a_P\mathbf b(P,\omega_\theta(v))\frac{\Delta_P(v)^\gamma}{\gamma!}\,\psi(x-w_P(v)),\qquad h_{\mathcal C}=h_{\mathcal C,0},\qquad \mathsf l_{\mathcal C}(x)=\sum_{P\in\mathcal C}(1+|x-\pi_\theta(P-P_{\mathcal C})|)^{-10}.$$
So $h_{\mathcal C}(v,t-\pi_{\omega_\theta(v)}P_{\mathcal C})=\mathcal H_{\mathcal C}(\psi,\mathbf b)(\omega_\theta(v),t)$.

**Masses.** Let $N_0=K_d'UZ$, $K_d'$ a constant with $16dZ\le N_0\le X$. For $|n|\le N_0$, $n\in\mathbb Z$, let
$$\alpha_{\mathcal C,n}=\int_{|v|\le3}\int_{\mathbb R}(1+|n-x|)^{-10}|h_{\mathcal C}(v,x)|\,dx\,dv+\frac ZD\,\mathsf l_{\mathcal C}(n).$$
(The dependence on $\theta$ is not displayed.) *First,*
$$\sum_{\theta\in\Theta_D}D^{-(d-1)}\sum_{\mathcal C,n}\alpha_{\mathcal C,n}\le C\Big(\mathsf A\mu+\frac ZD\Big)N\le C\mathsf A\mu N.\tag{5.4}$$
Indeed the sum over $n$ costs a constant; $D^{-(d-1)}dv\asymp d\sigma(\omega)$ in the chart; the caps $|\omega-\theta|\le4/D$ have bounded overlap; so the first terms are controlled by (5.3). For the second use $\#\Theta_D\le CD^{d-1}$ and $Z/D\le U^{-M}\le\mu$.
*Second,* for $|v|\le3$, $|x-n|\le2$, $|\gamma|<J$ and $|\beta|+j\le J_*+1$
$$|\partial_v^\beta\partial_x^jh_{\mathcal C,\gamma}(v,x)|\le C\alpha_{\mathcal C,n}.\tag{5.5}$$
If $|\beta|+|\gamma|\ge1$, every term of the derivative contains a factor $O(Z/D)$, and the bound $C\frac ZD\mathsf l_{\mathcal C}(n)$ follows. If $\beta=\gamma=0$, write $h_{\mathcal C}(v',\cdot)=h_{\mathcal C}(v',\cdot)*\Psi$ with a fixed Schwartz function $\Psi$, $\hat\Psi=1$ on $\mathrm{supp}\,\hat\psi$; average $|\partial_x^jh_{\mathcal C}(v',x)|\le\int|h_{\mathcal C}(v',x')||\partial^j\Psi(x-x')|dx'$ over $|v'|\le3$, and bound the difference $\partial_x^jh_{\mathcal C}(v,x)-\partial_x^jh_{\mathcal C}(v',x)$ by the case $|\beta|=1$.

### 5.3. The new mask

Fix $\theta$. For $|n|\le N_0$ let $P_{\mathcal C,n}=P_{\mathcal C}+(0,n)$ and $p(\mathcal C,n)=L_{D,\theta}P_{\mathcal C,n}=L_{D,\theta}P_{\mathcal C}+ne_1$. Let $\nu_\theta=\sum_{\mathcal C,n}\alpha_{\mathcal C,n}\delta_{p(\mathcal C,n)}$, a finite positive measure on $\mathbb R^{d+1}$. Call $(\mathcal C,n)$ *dense* if $p(\mathcal C,n)$ lies in a ball $\mathcal B$ of some radius $H\in[H_0,T]$ with $\nu_\theta(\mathcal B)>\Lambda_*H$. Choose one such ball for each dense index and select from these finitely many balls, in decreasing order of radius, disjoint balls $\mathcal B_j=\mathcal B(x_j,H_j)$, so that every dense point lies in some $\mathcal B(x_j,3H_j)$. Then
$$\sum_jH_j\le\Lambda_*^{-1}\|\nu_\theta\| .\tag{5.6}$$
If $(\mathcal C,n)$ is not dense, then $\nu_\theta(\mathcal B)\le\Lambda_*H$ for every ball $\mathcal B\ni p(\mathcal C,n)$ of radius $H\in[H_0,T]$.

Let $\beta\ge0$ be a Schwartz function on $\mathbb R^{d+1}$ with $\int\beta=1$, $\mathrm{supp}\,\hat\beta\subset\{|\cdot|\le c_1\}$, and put
$$b_\theta=\beta*\mathbf 1_{\bigcup_j\mathcal B(x_j,5H_j)},\qquad m_i(P,\omega)=\sum_{\theta\in\Theta_D}\lambda_{D,\theta}(\omega)b_\theta(L_{D,\theta}P),\qquad \mathbf b_i=\mathbf b\,m_i .$$
$b_\theta$ is a mask function with values in $[0,1]$. Since $\beta$ decays rapidly and $H_j\ge H_0\ge100U^{\delta/8}$:
(M1) at every point at distance $\le4$ from a dense point, $1-b_\theta$ and its derivatives of any fixed order are $O(U^{-K})$ (such a point has distance $\ge5H_j-3H_j-4\ge H_0$ from the complement of $\mathcal B(x_j,5H_j)$; for derivatives use $\int\partial^\gamma\beta=0$);
(M2) outside $\bigcup_j\mathcal B(x_j,7H_j)$, $b_\theta=O(U^{-K})$.

### 5.4. The retained part: proof of (5.3) for $i$

For $\theta$ and $j$ let $\mathcal S_{\theta,j}=\{(\omega,t):|\omega-\theta|\le\frac2D,\ |t-\pi_\omega(L_{D,\theta}^{-1}x_j)|\le100H_j\}$; its measure is $\le CD^{-(d-1)}H_j$. If $L_{D,\theta}P\in\mathcal B(x_j,7H_j)$ and $|\omega-\theta|\le\frac2D$, then by (3.1) with $|v|\le2$: $|\pi_\omega P-\pi_\omega(L_{D,\theta}^{-1}x_j)|\le7H_j(1+2+4)=49H_j$. For a dyadic cube $Q$ of side $Z_i$ let $\mathcal U_Q$ be the union of those $\mathcal S_{\theta,j}$ for which $Q$ meets $L_{D,\theta}^{-1}\mathcal B(x_j,7H_j)$. This set has diameter $\le4D^2\cdot14H_j\le56D^2T\le Z_i$ (if $K_d\ge56$), so it meets at most $C$ cubes $Q$. By (5.6), (5.4)
$$\sum_{\ell(Q)=Z_i}|\mathcal U_Q|\le C\sum_\theta D^{-(d-1)}\sum_jH_j\le C\mathsf A\frac{\mu}{\Lambda_*}N=C\mathsf A\frac{\mu^2}EN.\tag{5.7}$$
*Outside $\mathcal U_Q$.* Let $P\in Q\cap\mathcal P_0$, $(\omega,t)\notin\mathcal U_Q$, and $\lambda_{D,\theta}(\omega)\ne0$. Either $L_{D,\theta}P\notin\bigcup_j\mathcal B(x_j,7H_j)$ and $b_\theta(L_{D,\theta}P)=O(U^{-K})$ by (M2); or $L_{D,\theta}P\in\mathcal B(x_j,7H_j)$ for some $j$, then $\mathcal S_{\theta,j}\subset\mathcal U_Q$, so $|t-\pi_\omega P|\ge100H_j-49H_j\ge H_0$ and $|\phi_i(t-\pi_\omega P)|=O(U^{-K})(1+|t-\pi_\omega P|)^{-2}$. Since $0\le\mathbf b\le1$, $\sum_Q\|\mathbf 1_{\mathcal U_Q^c}\mathcal H_Q(\phi_i,\mathbf b_i)\|_{L^1}=O(U^{-K})N$.
*Inside.* By (L$_q$) with $j=i$, $Z=Z_i\ge D_i^2$ and exponent $\varepsilon_1$: $\sum_Q\|\mathcal H_Q(\phi_i,\mathbf b_i)\|_{q'}^{q'}\le(CZ_i^{\varepsilon_1})^{q'}N$. By Hölder's inequality on the disjoint union of the sets $\mathcal U_Q$ and (5.7)
$$\sum_Q\|\mathbf 1_{\mathcal U_Q}\mathcal H_Q(\phi_i,\mathbf b_i)\|_{L^1}\le\Big(\sum_Q|\mathcal U_Q|\Big)^{\frac1q}\Big(\sum_Q\|\mathcal H_Q(\phi_i,\mathbf b_i)\|_{q'}^{q'}\Big)^{\frac1{q'}}\le CZ_i^{\varepsilon_1}\Big(\mathsf A\frac{\mu^2}E\Big)^{\frac1q}N\le CZ_i^{\varepsilon_1}\mathsf A\,\mu_iN .$$
As $\mu_i\ge U^{-\varsigma}$, the two parts give (5.3) with $\mathsf A_i=C'Z_k^{\varepsilon_1}\mathsf A_{i-1}$. Hence $\mathsf A_k\le(C'Z_k^{\varepsilon_1})^k\le C''U^{k\Gamma\varepsilon_1}$. With $\varepsilon_1=\delta/(8k\Gamma)$ all $\mathsf A_i\le CU^{\delta/8}$, and (5.3) for $i=k$ is (5.1).

### 5.5. The removed part: proof of (5.2)

Fix a dyadic cube $Q$ of side $X$; it is a disjoint union of cubes $\mathcal C$ of side $Z$. Put $\beta_\theta=1-b_\theta$. Then
$$\mathcal H_Q(\phi,\mathbf b_{i-1}-\mathbf b_i)=\sum_\theta F_\theta,\qquad F_\theta(\omega,t)=\lambda_{D,\theta}(\omega)\sum_{\mathcal C\subset Q}\sum_{P\in\mathcal C}a_P\mathbf b(P,\omega)\beta_\theta(L_{D,\theta}P)\phi(t-\pi_\omega P),$$
and $\|\sum_\theta F_\theta\|_2^2\le C\sum_\theta\|F_\theta\|_2^2$ by bounded overlap. Fix $\theta$; write $\omega=\omega_\theta(v)$, $|v|\le2$, and $x=t-\pi_{\omega_\theta(v)}P_{\mathcal C}$ for the terms of $\mathcal C$, so that $\phi(t-\pi_\omega P)=\phi(x-w_P(v))$.

*Taylor expansion.* $L_{D,\theta}P=L_{D,\theta}P_{\mathcal C}+w_P(v)e_1+\Delta_P(v)$, all derivatives of $\beta_\theta$ are bounded, and $\Delta_P=O(Z/D)=O(U^{-M})$. Hence, with $g_{\mathcal C,\gamma}(x)=(\partial^\gamma\beta_\theta)(L_{D,\theta}P_{\mathcal C}+xe_1)$ and $J=J(K)$ large,
$$\beta_\theta(L_{D,\theta}P)=\sum_{|\gamma|<J}\frac{\Delta_P(v)^\gamma}{\gamma!}g_{\mathcal C,\gamma}(w_P(v))+O(U^{-K}).$$
*Reproducing identity.* For every $w\in\mathbb R$
$$g_{\mathcal C,\gamma}(w)\phi(x-w)=\big[\phi*\big(g_{\mathcal C,\gamma}(\cdot)\,\psi(\cdot-w)\big)\big](x).\tag{5.8}$$
By (the definition of) $\beta_\theta=1-\beta*\mathbf 1_{\cup}$, the function $g_{\mathcal C,\gamma}$ is a constant plus an absolutely convergent superposition of exponentials $e^{2\pi i\eta x}$, $|\eta|\le c_1$. For $g=e^{2\pi i\eta\,\cdot}$ the Fourier transform of the right side at $\rho$ is $\hat\phi(\rho)\hat\psi(\rho-\eta)e^{-2\pi i(\rho-\eta)w}=\hat\phi(\rho)e^{-2\pi i\rho w}e^{2\pi i\eta w}$, because $\hat\psi=\hat\phi_{i-1}=1$ on the $c_1$-neighbourhood of $\mathrm{supp}\,\hat\phi$. This is the transform of the left side.

So the sum over $P\in\mathcal C$ equals $\sum_{|\gamma|<J}\phi*_x[g_{\mathcal C,\gamma}h_{\mathcal C,\gamma}(v,\cdot)](x)$ up to an error. Insert $1=\sum_{n\in\mathbb Z}\zeta(x'-n)$, $\zeta\in C_c^\infty(-2,2)$, before the convolution. We discard: the Taylor remainder; the terms with $|n|>N_0$, for which $|x'-n|\le2$ and $|w_P|\le4dZ\le N_0/4$ give $|h_{\mathcal C,\gamma}(v,x')|\le C_K(\#\mathcal C)|n|^{-K}$; and the terms with $(\mathcal C,n)$ dense, for which $L_{D,\theta}P_{\mathcal C}+x'e_1$ has distance $\le2$ from the dense point $p(\mathcal C,n)$, so $g_{\mathcal C,\gamma}(x')=O(U^{-K})$ by (M1). Each of these errors has $L^2(dv\,dx)$ norm $O(U^{-K})\#\mathcal C$. Summing over $\mathcal C\subset Q$ and then over $\theta$ (with the factor $D^{-(d-1)}$ from the chart and $\#\Theta_D\le CD^{d-1}$), the total squared error for $Q$ is $O(U^{-2K})(\#(Q\cap\mathcal P_0))^2\le O(U^{-2K})X^{d+1}\#(Q\cap\mathcal P_0)$. As $X\le CU^\Gamma$, the sum over $Q$ is $\le CN$.

*Main terms.* For a non-dense index $I=(\mathcal C,n)$, $\mathcal C\subset Q$, $|n|\le N_0$, put
$$u_{I,\gamma}(v,x)=\lambda_{D,\theta}(\omega_\theta(v))\big[\phi*\big(\zeta(\cdot)\,g_{\mathcal C,\gamma}(\cdot+n)\,h_{\mathcal C,\gamma}(v,\cdot+n)\big)\big](x).$$
The corresponding term of $F_\theta$ is $u_{I,\gamma}(v,t-\pi_{\omega_\theta(v)}P_I)$, $P_I=P_{\mathcal C,n}$, and $\pi_{\omega_\theta(v)}P_I=\mathsf P_{p_I}(v)$, $p_I=L_{D,\theta}P_I$. By (5.5) and the boundedness of the derivatives of $g_{\mathcal C,\gamma}$ and of $v\mapsto\lambda_{D,\theta}(\omega_\theta(v))$, the functions $u_{I,\gamma}$ satisfy the hypotheses of Lemma 5.2 with $A=C\alpha_I$. There are $C_J$ multiindices $\gamma$. By Lemma 5.2
$$\|F_\theta^{\rm main}\|_2^2\le CD^{-(d-1)}\sum_{I,I'}\alpha_I\alpha_{I'}(1+|p_I-p_{I'}|)^{-s},$$
the sum over non-dense indices with cubes in $Q$. For these $|p_I-p_{I'}|\le2|P_I-P_{I'}|\le2(\sqrt{d+1}X+2N_0)\le\frac T4$ if $K_d$ is large. For fixed $I$, since $I$ is not dense,
$$\sum_{I'}\alpha_{I'}(1+|p_I-p_{I'}|)^{-s}\le\nu_\theta(\mathcal B(p_I,H_0))+\sum_{\substack{H=2^jH_0\\H\le T/2}}H^{-s}\nu_\theta(\mathcal B(p_I,2H))\le\Lambda_*\Big(H_0+2\sum_{H}H^{1-s}\Big)\le C\Lambda_*U^{\delta/4}.\tag{5.9}$$
**Here $s\ge1$, i.e. $d\ge3$, is used:** the sum has $O(\log T)=O_\delta(U^{\delta/8})$ terms, each $\le1$. Now sum over $I$, $Q$ and $\theta$, use (5.4) and $\Lambda_*\mu=E$:
$$\sum_{\ell(Q)=X_i}\|\mathcal H_Q(\phi,\mathbf b_{i-1}-\mathbf b_i)\|_2^2\le C\Lambda_*U^{\delta/4}\cdot\mathsf A\mu N+CN\le CU^{\delta}EN .$$
The bound for $\partial_\omega^j\mathbf b_i$ follows from (3.2) and $D_1\le\dots\le D_i$. $\square$

---

## 6. Spheres

For $P=(y,r)$, $r\ge1$, a smooth function $\mathbf a$ on $S^{d-1}$ and the profile $\phi$ with $\hat\phi(v)=\chi(ve_1)$, $v\in\mathbb R$ (here $e_1\in\mathbb R^d$), let
$$K_{P,\mathbf a}(x)=\mathbf a\Big(\frac{x-y}{|x-y|}\Big)\phi(|x-y|-r).$$

**Lemma 6.1.** (a) $F_P(x)=\phi(|x-y|-r)+\mathcal R_P(x)$, $|\mathcal R_P(x)|\le C_Nr^{-1}(1+||x-y|-r|)^{-N}$. In particular $|F_P(x)|\le C_N(1+||x-y|-r|)^{-N}$, $\|F_P\|_1\le Cr^{d-1}$, $\|\mathcal R_P\|_1\le Cr^{d-2}$.
(b) Let $L\ge C_dZ^3$, $Z\ge1$, let $\mathcal C$ be a finite set of parameters in a cube of side $Z$, with radii in $[L/2,4L]$, $n_{\mathcal C}$ its cardinality, $|a_P|\le1$, and $\mathbf a(P,\cdot)$ amplitudes. Then for $j=1,2$
$$\Big\|\sum_{P\in\mathcal C}a_PK_{P,\mathbf a(P,\cdot)}\Big\|_{L^j(\mathbb R^d)}\le CL^{\frac{d-1}j}\Big(\|\mathcal H_{\mathcal C}(\phi,\mathbf a)\|_{L^j(S^{d-1}\times\mathbb R)}+\frac{Z^2}Ln_{\mathcal C}\sup_P\|\mathbf a(P,\cdot)\|_{C^1}\Big).$$

*Proof.* (a) Let $y=0$. $F_P(x)=\int\chi(\xi)\hat\sigma_r(\xi)e^{2\pi i\langle x,\xi\rangle}d\xi=\int_0^\infty\chi(\rho e_1)\hat\sigma_r(\rho e_1)\hat\sigma(\rho|x|e_1)\rho^{d-1}d\rho$. If $|x|\ge1$, (3.4) gives $F_P(x)=(r/|x|)^s\sum_{\pm,\pm'}\int_0^\infty\chi(\rho e_1)e^{2\pi i\rho(\pm r\pm'|x|)}b_\pm(r\rho)b_{\pm'}(|x|\rho)d\rho$. The terms with equal signs are $O((r+|x|)^{-N})$ by integration by parts. In the terms with opposite signs $b_\pm(r\rho)b_\mp(|x|\rho)=1+O(\frac1r+\frac1{|x|})$ together with all $\rho$-derivatives, since $b_{+,0}b_{-,0}=1$; so their sum is $\int_{\mathbb R}\chi(\rho e_1)e^{2\pi i\rho(|x|-r)}d\rho=\phi(|x|-r)$ up to $O((\frac1r+\frac1{|x|})(1+||x|-r|)^{-N})$. If $|x|\ge r/2$, then $(r/|x|)^s=1+O(||x|-r|/r)$ and (a) follows. If $1\le|x|<r/2$, then $||x|-r|\ge r/2$ and all terms are $O(r^{-N})$ for every $N$. If $|x|<1$, the function $\rho\mapsto\hat\sigma(\rho|x|e_1)$ has bounded derivatives, and integration by parts with $e^{\pm2\pi ir\rho}$ gives $O(r^{-N})$.
(b) Let $P_*=(y_*,r_*)\in\mathcal C$ and $x=y_*+(r_*+t)\omega$. If $|t|\le r_*/2$ and $P=(y,r)\in\mathcal C$, put $A=r_*+t\ge L/4$, $e=y-y_*$, $|e|\le CZ$. Since $|A\omega-e|^2=(A-\langle\omega,e\rangle)^2+|e_\perp|^2$, $|x-y|=A-\langle\omega,e\rangle+O(Z^2/L)$, so $|x-y|-r=t-\pi_\omega(P-P_*)+O(Z^2/L)$; also $\frac{x-y}{|x-y|}=\omega+O(Z/L)$. As $Z^2/L\le1$, the mean value theorem gives $|K_{P,\mathbf a}(x)-\mathbf a(\omega)\phi(t-\pi_\omega(P-P_*))|\le C_N\frac{Z^2}L\|\mathbf a\|_{C^1}(1+|t-\pi_\omega(P-P_*)|)^{-N}$, whose $L^j(dx)$ norm on this region is $\le CL^{(d-1)/j}\frac{Z^2}L\|\mathbf a\|_{C^1}$. For $|t|>r_*/2$ both functions are $O((1+|t|)^{-N})\|\mathbf a\|_\infty$, with norms $O(L^{-N})\|\mathbf a\|_\infty$. On $|t|\le r_*/2$, $dx\asymp L^{d-1}d\sigma(\omega)dt$, and the common translation $t\mapsto t+\pi_\omega(P_*)$ does not change the norms on $S^{d-1}\times\mathbb R$. Sum over $P$. $\square$

For $P=(y,r)$, $P'=(y',r')$ let $D_0=|y-y'|$, $\mathsf h(P,P')=\min\{|D_0-(r+r')|,|D_0-|r-r'||\}$.

**Lemma 6.2.** Let $d\ge3$. For every $N$ there are $J=J(d,N)$ and $C$ with
$$|\langle K_{P,\mathbf a},K_{P',\mathbf a'}\rangle|\le C\|\mathbf a\|_{C^J}\|\mathbf a'\|_{C^J}\,\mathcal K(P,P'),\qquad\mathcal K(P,P')=\frac{(rr')^s}{(1+D_0+|r-r'|)^s}\,(1+\mathsf h(P,P'))^{-N}\qquad(r,r'\ge1).$$

*Proof.* (This is Lemma 8.1 of the manuscript.) Let the two norms be $\le1$. It suffices to prove the bound with $(1+D_0)^{-s}(1+\mathsf h)^{-N-s}$, because $1+D_0+|r-r'|\le2(1+D_0)(1+\mathsf h)$ (if $\mathsf h=|D_0-|r-r'||$ this is clear; if $\mathsf h=|D_0-(r+r')|$ use $|r-r'|\le r+r'$).
*Case $D_0\le1$.* The two distances $|x-y|,|x-y'|$ differ by at most 1, so the scalar product is at most $C_{N'}\int(1+||x-y|-r|)^{-N'}(1+||x-y|-r'|)^{-N'}dx\le C\min(r,r')^{d-1}(1+|r-r'|)^{-N'/2}\le C(rr')^s(1+\mathsf h)^{-N'/2}$, as $\mathsf h\le1+|r-r'|$.
*Case $\mathsf D:=D_0>1$.* Put $y=0$, $y'=\mathsf De_1$, $v=|x|$, $w=|x-\mathsf De_1|$, $x=x_1e_1+h\vartheta$, $h\ge0$, $\vartheta\in S^{d-2}\subset e_1^\perp$. Then $x_1=\frac{v^2-w^2+\mathsf D^2}{2\mathsf D}$, $4\mathsf D^2h^2=(v+w+\mathsf D)(v+w-\mathsf D)(\mathsf D+v-w)(\mathsf D+w-v)$, $|\partial(v,w)/\partial(x_1,h)|=\mathsf Dh/(vw)$, so
$$dx=\frac{vw}{\mathsf D}h^{d-3}\,dv\,dw\,d\sigma_{S^{d-2}}(\vartheta)\qquad\text{on }\mathcal T=\{(v,w):|v-w|<\mathsf D<v+w\}.$$
Let $\delta$ be the least of the three gaps $v+w-\mathsf D$, $\mathsf D+v-w$, $\mathsf D+w-v$. It is the gap opposite to the longest of the three lengths; if $a_1\le a_2\le a_3$ are the lengths, then $\delta=a_1+a_2-a_3\le a_1$, the other gaps are $\le2a_1,2a_2$, and $v+w+\mathsf D\le3a_3$. Hence $\delta\le\min(v,w,\mathsf D)$ and $h^2\le3\frac{vw}{\mathsf D}\delta$. The scalar product is $\iint_{\mathcal T}A(v,w)\phi(v-r)\overline{\phi(w-r')}\,dv\,dw$,
$$A(v,w)=\frac{vw}{\mathsf D}h^{d-3}\int_{S^{d-2}}\mathbf a\Big(\frac{x_1e_1+h\vartheta}v\Big)\overline{\mathbf a'\Big(\frac{(x_1-\mathsf D)e_1+h\vartheta}w\Big)}d\sigma(\vartheta),\qquad|\partial_v^jA|\le C_j\Big(\frac{vw}{\mathsf D}\Big)^s\delta^{\frac{d-3}2-j}\ \ (j\le J).\tag{6.1}$$
To see (6.1): each of the four linear factors of $4\mathsf D^2h^2$ and each of $v,w,\mathsf D$ is $\ge\delta$, so derivatives of (real) powers of these factors cost $C/\delta$ each; $h/v,h/w\le1$; and $1-\frac{x_1}v=\frac{(w-v+\mathsf D)(w+v-\mathsf D)}{2\mathsf Dv}$, $1+\frac{x_1-\mathsf D}w=\frac{(v-w+\mathsf D)(v+w-\mathsf D)}{2\mathsf Dw}$ lie in $[0,2]$ and are products of such factors. Extend $\mathbf a,\mathbf a'$ to a neighbourhood of the sphere and use the chain rule and $h^{d-3}\le C(\frac{vw}{\mathsf D}\delta)^{\frac{d-3}2}$.
Let $\mathsf h=\mathsf h(P,P')$ be the minimum of the absolute values of the gaps $r+r'-\mathsf D$, $\mathsf D+r-r'$, $\mathsf D+r'-r$ (the same number as above). On $\mathcal T$, $\delta\le\mathsf h+|v-r|+|w-r'|$. Since $\frac{d-3}2\ge0$, (6.1) with $j=0$ and the decay of $\phi$ bound the integral by $C(rr'/\mathsf D)^s(1+\mathsf h)^{(d-3)/2}$, and the part of it over $|v-r|+|w-r'|\ge\mathsf h/8$ by $C_{N'}(rr'/\mathsf D)^s(1+\mathsf h)^{-N'}$ for every $N'$. This settles $\mathsf h\le10$. Let $\mathsf h>10$. If one of the gaps of $(r,r',\mathsf D)$ is negative, it is $\le-\mathsf h$, and on $\mathcal T$ $|v-r|+|w-r'|\ge\mathsf h$; nothing else is left. If all gaps are positive, $\mathsf h\le\min(r,r',\mathsf D)$. Multiply $A$ by $\zeta_1(v)\zeta_2(w)$, smooth cutoffs equal to 1 for $|v-r|,|w-r'|\le\mathsf h/8$ and supported in $|v-r|,|w-r'|\le\mathsf h/4$. On this rectangle all gaps are $\ge\mathsf h/2$, $\delta\asymp\mathsf h$, $v\asymp r$, $w\asymp r'$. For fixed $w$ subtract from $v\mapsto A\zeta_1$ its Taylor polynomial of degree $J-1$ at $v=r$; it does not contribute, because $\int\phi(t)t^jdt=0$ for all $j$. The remainder gives $C(rr'/\mathsf D)^s\mathsf h^{\frac{d-3}2-J}\int|t|^J|\phi(t)|dt$. Take $J\ge N+s+\frac{d-3}2$. $\square$

---

## 7. Distant parameters

**Hypotheses.** $u\ge1$; $\mathcal S_L$ ($L\ge1$ dyadic) are finite sets of parameters with radii in $[L,2L)$, their union is separated, and
$$\#(\mathcal B\cap\mathcal S_L)\le2uH\quad\text{for every ball }\mathcal B\text{ of radius }H\in[1,L]\text{ with }\mathcal B\cap\mathcal S_L\ne\emptyset.\tag{7.1}$$
$|a_P|\le1$; the amplitudes $\mathbf a(P,\cdot)$ satisfy $\|\mathbf a(P,\cdot)\|_{C^j}\le C_1D^j$ for $j\le J_1$, where $D\ge1$, $C_1\ge1$ and $J_1=J(d,N)$ is the number of Lemma 6.2 for $N=2d+20$. Let $U\ge\max(2,2u)$ and $D$ be powers of two, $X=K_d(UD)^B$, and
$$\sum_{\ell(Q)=X}\|\mathcal H_{Q\cap\mathcal S_L}(\phi,\mathbf a)\|_{L^2}^2\le A_*\#\mathcal S_L\qquad(L\ge L_0).\tag{7.2}$$

**Proposition 7.1 ($d\ge4$, no structure).** There are $B_0,B_1$ depending on $d$ such that for $B\ge B_0$, $L_0\ge X^{B_1}$
$$\Big\|\sum_{L\ge L_0}\sum_{P\in\mathcal S_L}a_PK_{P,\mathbf a(P,\cdot)}\Big\|_{L^2(\mathbb R^d)}^2\le C(A_*+C_1^2)\sum_{L\ge L_0}L^{d-1}\#\mathcal S_L .\tag{7.3}$$

*Proof.* Split the dyadic scales into 10 residue classes of $\log_2L$ modulo 10; by the Cauchy–Schwarz inequality it suffices to treat the scales of one class, so different scales have ratio $\ge1024$.
*Near pairs.* Let $G_Q=\sum_{P\in Q\cap\mathcal S_L}a_PK_{P,\mathbf a}$, $\ell(Q)=X$. By Lemma 6.1(b) (with $Z=X$; $L_0\ge C_dX^3$) and (7.2), $\sum_Q\|G_Q\|_2^2\le CL^{d-1}\big(A_*\#\mathcal S_L+X^4L^{-2}C_1^2D^2\sum_Q(\#Q\cap\mathcal S_L)^2\big)$, and $\sum_Q(\#Q\cap\mathcal S_L)^2\le CX^{d+1}\#\mathcal S_L$. If $B_1$ is large this is $\le CL^{d-1}(A_*+C_1^2)\#\mathcal S_L$. The scalar products $\langle G_Q,G_{Q'}\rangle$ of cubes (of the same scale $L$) whose indices differ by at most 2 in every coordinate are bounded by the same quantity, since each cube has at most $5^{d+1}$ such partners.
*Other pairs.* All remaining pairs $(P,P')$ have $|P-P'|\ge X$ and equal scales, or have different scales. By Lemma 6.2 their scalar products are at most $CC_1^2D^{2J_1}\mathcal K(P,P')$, with $N=2d+20$ in $\mathcal K$. We bound row sums.
(i) *Equal scales.* Fix $P\in\mathcal S_L$. For $X\le V\le20L$ there are at most $CuV$ points $P'\in\mathcal S_L$ with $V\le|P-P'|<2V$ (by (7.1), using $O(1)$ balls of radius $L$ if $V>L/2$), and $\mathcal K(P,P')\le CL^{2s}V^{-s}$. The sum over dyadic $V\ge X$ is $\le CuL^{2s}X^{1-s}$. For $V>20L$, $|y-y'|\ge V/2$, $\mathsf h\ge V/4$, there are at most $CuL(V/L)^d$ points and $\mathcal K\le CL^{2s}V^{-N}$; the sum is $\le CuL^{2s}L^{-10}$.
(ii) *Different scales.* Let $t\le L/1024$, $P=(y,r)\in\mathcal S_L$, and let $P'=(z,\rho)$ run over $\mathcal S_t$. A cube of side $t$ in $\mathbb R^d$ times $[t,2t)$ is covered by $O(1)$ balls of radius $t$, so it contains at most $Cut$ points of $\mathcal S_t$. Let $V=||y-z|-r|$. For $|y-z|\le10L$: $\mathcal K\le C(Lt)^sL^{-s}(1+\mathsf h)^{-N}=Ct^s(1+\mathsf h)^{-N}$ and $\mathsf h\ge V-2t$. The region $V\le5t$ is covered by $C(L/t)^{d-1}$ cubes of side $t$ and contributes at most $Ct^s\cdot ut(L/t)^{d-1}=CuL^{2s}t^{1-s}$. The region $V\in[2^i5t,2^{i+1}5t)$, $V\le12L$, is covered by $C(L/t)^{d-1}2^i$ cubes, and $\mathsf h\ge V/2$ there; it contributes at most $CuL^{2s}t^{1-s}2^{i}(2^it)^{-N}$. For $|y-z|\asymp V'>10L$: $\mathsf h\ge V'/2$, at most $Cut(V'/t)^d$ points, $\mathcal K\le C(Lt/V')^sV'^{-N}$; the sum over dyadic $V'$ is $\le CuL^{2s}t^{1-s}L^{-10}$. Altogether $\sum_{P'\in\mathcal S_t}\mathcal K(P,P')\le CuL^{2s}t^{1-s}$, and since $s\ge\frac32$ the sum over $t\ge L_0$ is $\le CuL^{2s}L_0^{1-s}\le CuL^{2s}L_0^{-1/2}$.
The sum over all these pairs is therefore at most $CC_1^2D^{2J_1}u(X^{-1/2}+L_0^{-1/2}+L_0^{-10})\sum_LL^{2s}\#\mathcal S_L\le CC_1^2\sum_LL^{d-1}\#\mathcal S_L$, if $B\ge4J_1+2$. $\square$

**The case $d=3$.** Here $s=1$, and (i), (ii) lose logarithms of $L$. The manuscript recovers a power for sets with product structure. Let $Y\subset\mathbb R^3$, $\mathcal R\subset[1,\infty)$ be finite separated sets, $g:Y\to\mathbb C$, $h:\mathcal R\to\mathbb C$, $j\in\mathbb Z$, and
$$E_L^i=\{(y,r)\in Y\times(\mathcal R\cap[L,2L)):2^i\le|g(y)h(r)|<2^{i+1}\},\quad\widetilde E_L=\bigcup_{|i-j|\le3}E_L^i,\quad W_L=\sum_{i\ge j-3}2^{(i-j)/10}\#E_L^i,\quad M_L=L^2W_L.\tag{7.4}$$
For $u=1,2,4,\dots$ let $\mathcal S_L=\mathcal S_{L,j,u}$ be the set of $P\in E_L^j$ for which $\sup\{\#(\widetilde E_L\cap\mathcal B)/H:\mathcal B\ni P\text{ a ball of radius }H\in[1,L]\}\in[u,2u)$. Let $K_1(P,P')=\frac{rr'}{1+D_0}\sum_{\pm,\pm}(1+|r\pm r'\pm D_0|)^{-20}$ and $\mathfrak l(v)=1+\log(2+v)$.

**Lemma M** (Lemma 6.4 with $w=1$, (7.4), (7.5) and (7.16) of the manuscript; proved in Appendix A)**.** There are absolute constants $C$, $C_0$, $c_*,\beta_0\in(0,1)$ such that:
(i) $\sum_{P,P'\in\mathcal S_L,\,V\le|P-P'|<2V}K_1(P,P')\le CuV^{-1/40}\mathfrak l(uV)^2M_L$ for $1\le V\le20L$, and $\sum_{P,P'\in\mathcal S_L,|P-P'|>20L}K_1\le CuL^{-20}M_L$;
(ii) $\sum_{P\in\mathcal S_L,P'\in\mathcal S_t}K_1(P,P')\le Cu\,\mathfrak l(uL)^2L^{-1/40}(L/t)^4(M_L+M_t)$ if $L^{1-1/1000}\le t\le L/100$;
(iii) the dyadic scales $\ge T_0=(C_0(2+u))^{100/\beta_0}$ can be divided into $C$ colour classes, and each class into groups (of consecutive scales), such that $t\ge L^{1-1/1000}$ if $t\le L$ belong to the same group, and for every $t$ in the class
$$\sum_{L}\ \sum_{P\in\mathcal S_L,\,P'\in\mathcal S_t}K_1(P,P')\le C\,(t^{-c_*}+u\,t^{-16\beta_0})\Big(M_t+\sum_LM_L\Big),$$
the sums over the scales $L$ of the class in groups later (larger) than that of $t$.

**Proposition 7.2 ($d=3$, product structure).** Let $\mathcal S_L$ be the sets just defined. There are absolute $B_0,B_1$ such that under (7.2), for $B\ge B_0$ and $L_0\ge X^{B_1}$
$$\Big\|\sum_{L\ge L_0}\sum_{P\in\mathcal S_L}a_PK_{P,\mathbf a(P,\cdot)}\Big\|_{L^2(\mathbb R^3)}^2\le C(A_*+C_1^2)\sum_{L\ge L_0}M_L .\tag{7.5}$$

*Proof.* (7.1) holds by the definition of $\mathcal S_L$, and $\#\mathcal S_L\le W_L$. Since $\mathsf h=\min$ of two of the numbers $|r\pm r'\pm D_0|$, and $1+D_0+|r-r'|\ge1+D_0$, Lemma 6.2 gives $|\langle K_{P,\mathbf a},K_{P',\mathbf a'}\rangle|\le CC_1^2D^{2J_1}K_1(P,P')$. For $B_1$ large $L_0\ge T_0$, because $2u\le U$ and $U\ge2$. By Cauchy–Schwarz we may restrict to the scales of one colour class of Lemma M(iii) and of one residue class of $\log_2L$ modulo 7, so that different scales have ratio $>100$. Near pairs are treated as in Proposition 7.1. Equal scales, $|P-P'|\ge X$: by (i), summing over dyadic $V\ge X$, the sum of $K_1$ is $\le Cu(X^{-1/40}\mathfrak l(uX)^2+L^{-20})M_L$. Different scales in one group: by (ii) and $(L/t)^4\le L^{4/1000}$ the coefficient is $\le Cu\mathfrak l(uL)^2L^{-1/40+1/250}\le CL^{-1/60}$ (as $u\le L^{\beta_0/100}$); for fixed $L$ there are $\le1+\log_2L$ scales $t$, for fixed $t$ the sum over $L\ge t$ is geometric; so the total is $\le CL_0^{-1/100}\sum_LM_L$. Different groups: sum (iii) over $t\ge L_0$: at most $C(L_0^{-c_*}+uL_0^{-16\beta_0})\sum_LM_L$. All these coefficients, multiplied by $C_1^2D^{2J_1}$, are $\le CC_1^2$ if $B$ and then $B_1$ are large. $\square$


---

## 8. Level sets and the discrete inequality

Fix $q>2$ with (L$_q$) and (S$_q$), and put $p_\sharp=q'$, $\varsigma=\frac1{q-2}$. By Propositions 4.1, 4.2 this is allowed for $q=q_1$ ($p_\sharp=p_1$), and for $q=q_c$ ($p_\sharp=p_c$) under (LS)$_d$, (RS)$_d$.

**Data.** $\mathcal P\subset\mathbb R^d\times[1,\infty)$ is a finite separated set, $\mathsf b:\mathcal P\to(0,\infty)$, and $c_P\in\mathbb C$, $|c_P|\le\mathsf b(P)$. *If $d=3$ we assume in addition* that $\mathcal P=Y\times\mathcal R$ with separated $Y\subset\mathbb R^3$, $\mathcal R\subset[1,\infty)$, and $\mathsf b(y,r)=g(y)h(r)$. For $i\in\mathbb Z$ and dyadic $L\ge1$ let
$$E_L^i=\{P=(y,r)\in\mathcal P:L\le r<2L,\ 2^i\le\mathsf b(P)<2^{i+1}\},\quad\widetilde E_L^i=\bigcup_{|i'-i|\le3}E_L^{i'},\quad W_L^i=\sum_{i'\ge i-3}2^{(i'-i)/10}\#E_L^{i'},\quad M^i=\sum_LL^{d-1}W_L^i .$$
For $P\in E_L^i$ let $\mathrm{dens}(P)=\sup\{\#(\widetilde E_L^i\cap\mathcal B)/H:\mathcal B\ni P\text{ a ball of radius }H\in[1,L]\}$; clearly $\mathrm{dens}(P)\ge1$. For $u=1,2,4,\dots$ let $\mathcal S_L^{i,u}=\{P\in E_L^i:u\le\mathrm{dens}(P)<2u\}$. We record:

(8.1) $\#(\widetilde E_L^i\cap\mathcal B)\le2uH$ for every ball $\mathcal B$ of radius $H\in[1,L]$ which meets $\mathcal S_L^{i,u}$.

(8.2) There are balls $\mathcal B$ (a finite family $\mathcal D_L$) of radii $H_{\mathcal B}\in[1,L]$, each containing a point of $\mathcal S^{i,u}_L$, with $\mathcal S_L^{i,u}\subset\bigcup_{\mathcal D_L}3\mathcal B$ and $\sum_{\mathcal D_L}H_{\mathcal B}\le2\#\widetilde E_L^i/u\le CW_L^i/u$. (Choose for each point a ball with $\#(\widetilde E_L^i\cap\mathcal B)\ge uH_{\mathcal B}/2$ and select disjoint balls in decreasing order of radius.)

(8.3) $\sum_{i\in\mathbb Z}2^{ip}M^i\le C_p\sum_{P=(y,r)\in\mathcal P}\mathsf b(P)^pr^{d-1}$ for $p\ge1$: a point of $E_L^{i'}$ contributes $L^{d-1}\sum_{i\le i'+3}2^{ip+(i'-i)/10}\le C_pL^{d-1}2^{i'p}$.

**Proposition 8.1.** Let $0<\delta<1$, $i\in\mathbb Z$, $u\ge1$ dyadic, $|a_P|\le1$, $G=\sum_L\sum_{P\in\mathcal S_L^{i,u}}a_PF_P$, $M=M^i$ and $\Lambda=(2u)^{1/p_\sharp}$. Then for $\lambda>0$
$$|\{|G|\ge\lambda\}|\le C_\delta M\times\begin{cases}u^{-1+\delta}(1+\lambda^{-1}),&\lambda<\Lambda,\\ \lambda^{-p_\sharp(1-\delta)},&\lambda\ge\Lambda.\end{cases}$$

*Proof.* Write $\mathcal S_L=\mathcal S_L^{i,u}$. Note $\#\mathcal S_L\le W_L^i$, so $\sum_LL^{d-1}\#\mathcal S_L\le M$.

*Small $\lambda$.* Let $\beta=u^{\delta/d}\ge1$. Split $F_P=F_P\mathbf 1_{\{||x-y|-r|\le\beta\}}+F_P'$. If $P=(y,r)\in3\mathcal B$, $\mathcal B\in\mathcal D_L$ with centre $(y_{\mathcal B},r_{\mathcal B})$ and radius $H$, the first part is supported in $||x-y_{\mathcal B}|-r_{\mathcal B}|\le\beta+6H$, and $r_{\mathcal B}\le3L$, $H\le L$; the volume of this shell is $\le C(\beta L)^{d-1}\beta H$. By (8.2) the union of all these shells has measure $\le C\beta^d\sum_LL^{d-1}W_L^i/u=Cu^{-1+\delta}M$. By Lemma 6.1(a) $\|F_P'\|_1\le C_Nr^{d-1}\beta^{-N}$, so $\|\sum a_PF_P'\|_1\le C_\delta u^{-1}M$; use Chebyshev's inequality outside the union.

*Large $\lambda$.* Let $\lambda\ge\Lambda$, let $U$ be the least dyadic number $\ge\lambda^{p_\sharp}$ and $E=\lambda^{2-p_\sharp}$. Then $2u\le\lambda^{p_\sharp}\le U<2\lambda^{p_\sharp}$, $U\ge2$, and $1\le E\le U$, since $2-p_\sharp\le p_\sharp$. Moreover $p_\sharp=\frac q{q-1}$ gives $2-p_\sharp=\frac{q-2}{q-1}$, $\varsigma(2-p_\sharp)=\frac1{q-1}=p_\sharp-1$, hence
$$\lambda^{-1}E^{-\varsigma}=\lambda^{-p_\sharp},\qquad\lambda^{-2}E=\lambda^{-p_\sharp}.\tag{8.4}$$
Put $\delta'=\delta/4$ and take $k$ with $\varsigma(2/q)^k\le\delta'$. Let $B=B_0$ and $B_1$ be the constants of Proposition 7.1 (or 7.2), and $D_i,X_i,Z_i$ ($i\le k$) the scales of Proposition 5.1 with $\delta'$ in place of $\delta$. Then $\mu_k=E^{-\varsigma}E^{\varsigma(2/q)^k}\le E^{-\varsigma}U^{\delta'}$. Let $L_0$ be a power of 2, $L_0=U^{\Gamma'}$ with $\Gamma'$ depending on $d,q,k,\delta$ only, such that $L_0\ge X_k^{B_1}$, $L_0\ge C_dZ_k^3$ and $Z_k^2D_k/L_0\le U^{-1}$, $L_0\ge U$.

(a) *Radii below $L_0$.* By (S$_q$) with $\varepsilon=\varepsilon(\delta,\Gamma')$ small, $\|\sum_{L<L_0}\sum_{P\in\mathcal S_L}a_PF_P\|_{p_\sharp}\le\sum_{L<L_0}C_\varepsilon L^\varepsilon(L^{d-1}\#\mathcal S_L)^{1/p_\sharp}\le C_\varepsilon L_0^{2\varepsilon}M^{1/p_\sharp}\le C_\delta U^{\delta'/p_\sharp}M^{1/p_\sharp}$. So this sum exceeds $\lambda/4$ on a set of measure $\le C_\delta U^{\delta'}\lambda^{-p_\sharp}M$.
(b) *Radii $\ge L_0$: replacement.* By Lemma 6.1(a), $\|\sum_{L\ge L_0}\sum_{P\in\mathcal S_L}a_P(F_P-K_{P,1})\|_1\le C\sum_{L\ge L_0}L^{d-2}\#\mathcal S_L\le CL_0^{-1}M$, and $\lambda^{-1}L_0^{-1}\le\lambda^{-1}U^{-1}\le\lambda^{-p_\sharp}$.
(c) *Decomposition.* For each $L\ge L_0$ apply Proposition 5.1 to $\mathcal P_0=\mathcal S_L$ with the coefficients $a_P$. With the amplitudes $\mathbf b_i(P,\omega)$ obtained, $1=\mathbf b_k+\sum_{i=1}^k(\mathbf b_{i-1}-\mathbf b_i)$, so $\sum_{L\ge L_0}\sum_{P\in\mathcal S_L}a_PK_{P,1}=G_{\rm h}+\sum_{i=1}^kG_i$, where $G_{\rm h}$ has the amplitude $\mathbf b_k(P,\cdot)$ and $G_i$ the amplitude $\mathbf b_{i-1}(P,\cdot)-\mathbf b_i(P,\cdot)$, evaluated at $\frac{x-y}{|x-y|}$.
(d) *$L^1$.* Lemma 6.1(b) with $j=1$ on the cubes of side $Z_k$, (5.1) and $\|\mathbf b_k(P,\cdot)\|_{C^1}\le CD_k$ give
$$\|G_{\rm h}\|_1\le C\sum_{L\ge L_0}L^{d-1}\Big(U^{\delta'}\mu_k+\frac{Z_k^2D_k}L\Big)\#\mathcal S_L\le C(U^{2\delta'}E^{-\varsigma}+U^{-1})M .$$
By (8.4) and $\lambda^{-1}U^{-1}\le\lambda^{-p_\sharp}$, $|\{|G_{\rm h}|\ge\lambda/4\}|\le CU^{2\delta'}\lambda^{-p_\sharp}M$.
(e) *$L^2$.* The amplitude of $G_i$ has $C^j$ norm $\le CD_i^j$, and (5.2) is hypothesis (7.2) with $X=X_i$, $D=D_i$, $A_*=CU^{\delta'}E$. If $d\ge4$, Proposition 7.1 applies, since (8.1) contains (7.1). If $d=3$, the sets $\mathcal S_L$ are those of (7.4) with $j=i$, and Proposition 7.2 applies. In both cases $\|G_i\|_2^2\le CU^{\delta'}EM$. By (8.4) $|\{|\sum_iG_i|\ge\lambda/4\}|\le CU^{\delta'}\lambda^{-p_\sharp}M$.
Altogether $|\{|G|\ge\lambda\}|\le C_\delta U^{2\delta'}\lambda^{-p_\sharp}M\le C_\delta\lambda^{-p_\sharp(1-2\delta')}M$. $\square$

**Theorem 8.2 (discrete inequality with gain).** Let $1<p<p_\sharp$. There are $\kappa>0$ and $C$, depending on $d,p,q,\chi$, such that for all data as above and every $u_0\ge1$ with $\mathrm{dens}(P)\ge u_0$ for all $P\in\mathcal P$
$$\Big\|\sum_{P\in\mathcal P}c_PF_P\Big\|_{L^p(\mathbb R^d)}\le Cu_0^{-\kappa}\Big(\sum_{P=(y,r)\in\mathcal P}\mathsf b(P)^pr^{d-1}\Big)^{1/p}.$$

*Proof.* Choose $\delta\in(0,1)$ with $p<\bar p:=p_\sharp(1-\delta)$. For $i,u$ let $G_{i,u}=\sum_L\sum_{P\in\mathcal S_L^{i,u}}2^{-i-1}c_PF_P$; then $\sum c_PF_P=2\sum_u\sum_i2^iG_{i,u}$, and only $u>u_0/2$ occur. Fix $u$, $\Lambda=(2u)^{1/p_\sharp}\ge1$, $V_i=\Lambda^{-1}G_{i,u}$, $V_{i,n}=V_i\mathbf 1_{\{2^n\le|V_i|<2^{n+1}\}}$. By Proposition 8.1 with $\lambda=2^n\Lambda$ and $\Lambda^{-\bar p}=(2u)^{-1+\delta}$: $|\{V_{i,n}\ne0\}|\le C u^{-1+\delta}M^i\gamma_n$ with $\gamma_n=2^{-n}$ for $n<0$, $\gamma_n=2^{-\bar pn}$ for $n\ge0$. At a point $x$ let $i_0$ be the largest $i$ with $V_{i,n}(x)\ne0$; then $\sum_i2^i|V_{i,n}(x)|\le2^{n+1}\sum_{i\le i_0}2^i=4\cdot2^{n+i_0}$. Hence
$$\Big\|\sum_i2^iV_{i,n}\Big\|_p^p\le C2^{np}\sum_i2^{ip}|\{V_{i,n}\ne0\}|\le C2^{np}\gamma_nu^{-1+\delta}\sum_i2^{ip}M^i .$$
$\sum_n2^n\gamma_n^{1/p}<\infty$, because $1<p<\bar p$. So $\|\sum_i2^iG_{i,u}\|_p\le C\Lambda u^{-(1-\delta)/p}(\sum_i2^{ip}M^i)^{1/p}=Cu^{-\kappa}(\dots)^{1/p}$ with $\kappa=\frac{1-\delta}p-\frac1{p_\sharp}>0$. Sum over dyadic $u>u_0/2$ and use (8.3). $\square$

**Where $p<p_\sharp$ is used:** in $\kappa>0$ and in the convergence of the sum over $n\ge0$.

**Corollary 8.3.** Let $1<p<p_\sharp$. There are $\varepsilon>0$, $C$ such that the following holds for every integer $\ell\ge0$. Let $\varpi\in[0,1)^d$, $\tau\in[0,1)$, $Y=\varpi+\mathbb Z^d$, $\mathcal R\subset\tau+\mathbb N$ with $\min\mathcal R\ge2^\ell$, and let $\mathscr W^\ell$ be the set of dyadic cubes of side $2^\ell$ in $\mathbb R^d$. Let $\mathsf b\ge0$ be a function on $Y\times\mathcal R$ which for each $r$ is constant on $Y\cap W$, $W\in\mathscr W^\ell$, and (if $d=3$) of the form $g(y)h(r)$. If $|c(y,r)|\le\mathsf b(y,r)$ and the right side is finite, then
$$\Big\|\sum_{(y,r)}c(y,r)F_{(y,r)}\Big\|_p\le C2^{-\varepsilon\ell}\Big(\sum_{(y,r)}\mathsf b(y,r)^pr^{d-1}\Big)^{1/p}.$$

*Proof.* First let $\mathsf b$ have finite support; discard the points with $\mathsf b=0$ (for $d=3$ the rest is again a product set). Let $L\le r<2L$, $L$ dyadic, $\mathsf b(y,r)>0$; then $2L>2^\ell$, so $L\ge2^\ell$. Let $y\in W\in\mathscr W^\ell$. All $2^{\ell d}$ points of $(Y\cap W)\times\{r\}$ belong to the same set $E^i_L$. Let $2^{j_d}\ge\sqrt d$. If $\ell\ge j_d$, the dyadic subcube $W'\ni y$ of $W$ of side $2^{\ell-j_d}$ has diameter $\le2^\ell\le L$, so $\mathrm{dens}(y,r)\ge2^{(\ell-j_d)d}/2^\ell=c2^{\ell(d-1)}$; for $\ell<j_d$ use $\mathrm{dens}\ge1$. Apply Theorem 8.2 with $u_0=\max(1,c2^{\ell(d-1)})$; $\varepsilon=\kappa(d-1)$. In general exhaust $Y\times\mathcal R$ by products $Y_m\times\mathcal R_m$ of finite unions of blocks $Y\cap W$ and finite sets; differences of such products are unions of two products, so the partial sums are Cauchy in $L^p$. $\square$

---

## 9. From the discrete to the continuous inequality; general $\psi$

Let $\Psi_0$ be the class of radial Schwartz functions $\psi$ on $\mathbb R^d$ with $|\partial^\alpha\hat\psi(\xi)|\le C_\alpha|\xi|^{10d-|\alpha|}$ for $|\xi|\le1$, $|\alpha|\le d+1$. It contains $\check\chi$, $\chi\in C_c^\infty(\mathbb R^d\setminus0)$ radial, and the functions $\psi$ used by Heo–Nazarov–Seeger. Put $F^\psi_{(y,r)}=\psi*\sigma_r(\cdot-y)$ and, for measurable $h$ on $\mathbb R^d\times(0,\infty)$,
$$\mathcal T^\psi h=\int_0^\infty\int_{\mathbb R^d}h(y,r)F^\psi_{(y,r)}dy\,dr,\qquad \mathcal N_\ell(h)=\Big(\int_0^\infty\sum_{W\in\mathscr W^\ell}|W|\sup_{y\in W}|h(y,r)|^pr^{d-1}dr\Big)^{1/p}\ (\ell\in\mathbb Z),\qquad\mathcal N(h)=\Big(\int_0^\infty\!\!\int|h|^pdy\,r^{d-1}dr\Big)^{1/p}.$$
$\mathscr W^\ell$ is the set of dyadic cubes of side $2^\ell$; suprema of measurable functions are essential suprema; clearly $\mathcal N(h)\le\mathcal N_\ell(h)$.

**Proposition 9.1.** Let $1<p<p_\sharp$, $\psi\in\Psi_0$. There are $\varepsilon>0$ and $C$ such that for every integer $\ell\ge0$ and every bounded measurable $h$ with bounded support contained in $\{r\ge2^\ell\}$ – if $d=3$, of the form $h(y,r)=g(y)\kappa(r)$ –
$$\text{(a)}\ \ \|\mathcal T^\psi h\|_p\le C2^{-\varepsilon\ell}\mathcal N_\ell(h),\qquad\text{(b)}\ \ \|\mathcal T^\psi h\|_p\le C\,\mathcal N(h).$$
By density (b) holds for all $h$ of finite norm supported in $r\ge1$, and (a) whenever $\mathcal N_\ell(h)<\infty$.

*Proof.* *Step 1: $\psi=\check\chi$.* Write $y=\varpi+z$, $r=\tau+n$ with $\varpi\in[0,1)^d$, $z\in\mathbb Z^d$, $\tau\in[0,1)$, $n\in\mathbb N$. Then $\mathcal T^{\check\chi}h=\int_{[0,1)^d}\int_0^1\sum_{z,n}h(\varpi+z,\tau+n)F_{(\varpi+z,\tau+n)}d\tau d\varpi$, where only $n\ge2^\ell$ occur. For fixed $(\varpi,\tau)$ use Corollary 8.3 with $c=h$ and $\mathsf b(y,r)=\sup_{y'\in W}|h(y',r)|$ for $y\in W\in\mathscr W^\ell$ (a product if $d=3$), and for (b) Corollary 8.3 with $\ell=0$ and $\mathsf b=|h|$ (a cube of $\mathscr W^0$ contains exactly one point of $Y$, so there is no constancy condition; $\mathsf b$ is a product if $d=3$). By Minkowski's and Hölder's inequalities in $(\varpi,\tau)$ we get (a) and (b) for $\psi=\check\chi$.

*Step 2: scaling.* For $k\in\mathbb Z$ let $\chi_k=\chi(2^{-k}\cdot)$. Since $\check\chi_k*\sigma_r(x)=2^k(\check\chi*\sigma_{2^kr})(2^kx)$, with $h_k(y,r)=h(2^{-k}y,2^{-k}r)$
$$\mathcal T^{\check\chi_k}h(x)=2^{-kd}(\mathcal T^{\check\chi}h_k)(2^kx),\qquad\|\mathcal T^{\check\chi_k}h\|_p=2^{-kd-\frac{kd}p}\|\mathcal T^{\check\chi}h_k\|_p,\qquad\mathcal N_{\ell+k}(h_k)=2^{\frac{2kd}p}\mathcal N_\ell(h),\quad\mathcal N(h_k)=2^{\frac{2kd}p}\mathcal N(h).$$
$h_k$ is supported in $r\ge2^{\ell+k}$. If $\ell+k\ge0$, Step 1 gives $\|\mathcal T^{\check\chi_k}h\|_p\le C2^{-\varepsilon(\ell+k)}2^{-kd/p'}\mathcal N_\ell(h)$. For every $k$,
$$\|\mathcal T^{\check\chi_k}h\|_p\le C2^{-kd/p'}\mathcal N(h):\tag{9.1}$$
split $h_k=h_k\mathbf 1_{r\ge1}+h_k\mathbf 1_{r<1}$; the first part is Step 1(b); for the second $\|F_{(y,r)}\|_1\le Cr^{d-1}$ and Hölder's inequality on $((0,1),r^{d-1}dr)$ give $\|\mathcal T^{\check\chi}(h_k\mathbf 1_{r<1})\|_p\le C\int_0^1\|h_k(\cdot,r)\|_pr^{d-1}dr\le C\mathcal N(h_k)$.

*Step 3: general $\psi$.* Let $\sum_{k\in\mathbb Z}\beta_0(2^{-k}|\xi|)=1$ ($\xi\ne0$), $\beta_0\in C_c^\infty(\frac12,2)$, and let $\chi=1$ on $\{\frac12\le|\xi|\le2\}$. Then $\psi=\sum_k\psi^{(k)}*\check\chi_k$, $\widehat{\psi^{(k)}}=\hat\psi\beta_0(2^{-k}|\cdot|)$, and $\|\psi^{(k)}\|_1\le C\min(2^{10dk},2^{-10dk})$ (rescale and integrate by parts). So $\|\mathcal T^\psi h\|_p\le C\sum_k2^{-10d|k|}\|\mathcal T^{\check\chi_k}h\|_p$. By (9.1) this gives (b), since $2^{-10d|k|-kd/p'}$ is summable. For (a): the terms with $k\ge-\ell$ give $C2^{-\varepsilon\ell}\mathcal N_\ell(h)\sum_k2^{-10d|k|+(\varepsilon+d)|k|}$; the terms with $k<-\ell$ give by (9.1) at most $C\sum_{k<-\ell}2^{-9d|k|}\mathcal N(h)\le C2^{-9d\ell}\mathcal N_\ell(h)$. $\square$

---

## 10. N157: proof of Theorems 1 and 2

*Proof of Theorem 1.* Let $K(x)=\kappa(|x|)\in L^p$ be radial with $\mathrm{supp}\,\hat K\subset A=\{a\le|\xi|\le b\}$, and let $\chi\in C_c^\infty(\mathbb R^d\setminus0)$ be radial, $\chi=1$ on $A$. Then $K*f=\check\chi*(K\mathbf 1_{|x|<1})*f+\mathcal T^{\check\chi}h$ with $h(y,r)=f(y)\kappa(r)\mathbf 1_{r\ge1}$. The first term has norm $\le C\|K\mathbf 1_{|x|<1}\|_1\|f\|_p\le C\|K\|_p\|f\|_p$. By Proposition 9.1(b) the second has norm $\le C\mathcal N(h)=C(\int_1^\infty|\kappa|^pr^{d-1}dr)^{1/p}\|f\|_p\le C\|K\|_p\|f\|_p$. For the converse, $K=T_m\check\chi$ and $\check\chi\in L^p$. $\square$

*Proof of Theorem 2.* **Necessity.** $\|\eta(t\,\cdot)\|_p=t^{-d/p}\|\eta\|_p$.

**Sufficiency, step 1: the test function.** We have $T_m[\eta(t\,\cdot)]=(\mathcal F^{-1}[m(t\,\cdot)\hat\eta])(t\,\cdot)$, so $\mathfrak B:=\sup_tt^{d/p}\|T_m[\eta(t\,\cdot)]\|_p=\sup_{t>0}\|\mathcal F^{-1}[m(t\,\cdot)\hat\eta]\|_p$. *For every $\varphi\in C_c^\infty(\mathbb R^d\setminus0)$: $\sup_t\|\mathcal F^{-1}[m(t\,\cdot)\varphi]\|_p\le C_{\varphi,\eta}\mathfrak B$.* As $\hat\eta$ is continuous and not $0$, there is a ball $V$, $0\notin\overline V$, on whose closure $\hat\eta\ne0$. For each $\xi_0\in\mathrm{supp}\,\varphi$ there are $\lambda>0$ and a rotation $\mathcal O$ with $\lambda\mathcal O\xi_0\in V$. By compactness there are finitely many $(\lambda_j,\mathcal O_j)$ and $\vartheta_j\in C_c^\infty$ with $\varphi=\sum_j\varphi\vartheta_j$ and $\lambda_j\mathcal O_j\,\mathrm{supp}(\varphi\vartheta_j)\subset V$. Then $\varphi\vartheta_j=\hat\eta(\lambda_j\mathcal O_j\,\cdot)g_j$ with $g_j\in C_c^\infty$. As $m$ is radial, $m(t\xi)\hat\eta(\lambda_j\mathcal O_j\xi)=[m(t\lambda_j^{-1}\cdot)\hat\eta](\lambda_j\mathcal O_j\xi)$, so $\|\mathcal F^{-1}[m(t\cdot)\varphi\vartheta_j]\|_p\le\|\check g_j\|_1C_j\mathfrak B$.

**Step 2: decomposition.** Let $\beta\in C_c^\infty(\{\frac12<|\xi|<2\})$ be radial with $\sum_{\nu\in\mathbb Z}\beta(2^{-\nu}\xi)=1$ for $\xi\ne0$. Let $\psi_\circ\in C_c^\infty(\mathbb R^d)$ be radial, supported in $|x|\le\frac1{10}$, with $\hat\psi_\circ$ vanishing to order $10d$ at $0$ and $\hat\psi_\circ\ne0$ on $\{\frac14\le|\xi|\le4\}$ (e.g. $\psi_\circ=\varrho^d(\Delta^{5d}g)(\varrho\,\cdot)$ with $\int g\ne0$, $\varrho$ large). Put $\psi=\psi_\circ*\psi_\circ$, $\varphi=\beta/\hat\psi^2$, and let $\beta^+\in C_c^\infty(\{\frac14<|\xi|<4\})$, $\beta^+=1$ on $\mathrm{supp}\,\beta$. For $\nu\in\mathbb Z$ let $\psi_\nu=2^{\nu d}\psi(2^\nu\cdot)$, $H_\nu=\mathcal F^{-1}[\varphi\,m(2^\nu\cdot)]$, $K_\nu=2^{\nu d}H_\nu(2^\nu\cdot)$, $f_\nu=\beta^+(2^{-\nu}D)f$. The $H_\nu,K_\nu$ are radial, $B_p:=\sup_\nu\|H_\nu\|_p\le C\mathfrak B$ by Step 1, and for $f$ in the dense class of Schwartz functions with $\hat f\in C_c^\infty(\mathbb R^d\setminus0)$
$$T_mf=\sum_\nu\psi_\nu*\psi_\nu*K_\nu*f_\nu\qquad(\text{finite sum}).$$
We show $\|T_mf\|_p\le CB_p\|f\|_p$. The following facts will be used.
(F1) $\|\sum_\nu\psi_\nu*h_\nu\|_{p}\le C(\sum_\nu\|h_\nu\|_p^p)^{1/p}$, $1\le p\le2$ (Plancherel and $\sup_\xi\sum_\nu|\hat\psi(2^{-\nu}\xi)|^2<\infty$ for $p=2$; trivial for $p=1$; interpolation).
(F2) If $K=\kappa(|\cdot|)$ is radial and $p<p_c$, then $\|\hat\psi\hat K\|_\infty\le C\|K\|_p$: by (3.4) $|\hat K(\xi)|\le C\int|\kappa(r)|r^{d-1}(1+r|\xi|)^{-s}dr\le C\|K\|_p|\xi|^{-d/p'}$, since $sp'>d$, and $\hat\psi$ vanishes to high order at 0.
(F3) Let $Sf(x)=(\sum_\nu\sup_{|y|\le10d2^{-\nu}}|f_\nu(x+y)|^2)^{1/2}$. Then $\|Sf\|_p\le C\|f\|_p$, $1<p<\infty$: the supremum is $\le C\mathcal Mf_\nu(x)$ ($\mathcal M$ = uncentred Hardy–Littlewood maximal operator over cubes), because $f_\nu$ is reproduced by a Schwartz kernel of scale $2^{-\nu}$; use the Fefferman–Stein inequality and Littlewood–Paley theory.
(F4) Let $0<p_-<p<p_+<\infty$ and $\|V_j\|_{p_\pm}^{p_\pm}\le2^{jp_\pm}s_j$, $j\in\mathbb Z$. Then $\|\sum_jV_j\|_p^p\le C\sum_j2^{jp}s_j$ (HNS I, Lemma 2.2; the proof is the argument of Theorem 8.2: $|\{2^{j+n}\le|V_j|<2^{j+n+1}\}|\le\min(2^{-np_-},2^{-np_+})s_j$).

**Step 3: atoms.** (Chang–Fefferman, in the form of HNS I, Section 7.) Let $\Omega_j=\{Sf>2^j\}$, $\Omega_j^*=\{\mathcal M\mathbf 1_{\Omega_j}>100^{-d}\}$; $|\Omega_j^*|\le C|\Omega_j|<\infty$. Let $\mathcal Q_\nu$ be the dyadic cubes of side $2^{-\nu}$ and $\mathcal Q_{\nu,j}=\{Q\in\mathcal Q_\nu:|Q\cap\Omega_j|\ge\frac12|Q|,|Q\cap\Omega_{j+1}|<\frac12|Q|\}$. If $f_\nu\not\equiv0$ on $Q\in\mathcal Q_\nu$, then $Sf$ is bounded below by a positive constant on $Q$, so $Q$ belongs to $\mathcal Q_{\nu,j}$ for exactly one $j$. Let $\mathcal W_j$ be the set of maximal dyadic cubes whose 20-fold dilate lies in $\Omega_j^*$. The cubes of $\mathcal W_j$ are disjoint, their 4-fold dilates $W^*$ have bounded overlap and lie in $\Omega_j^*$, and every $Q\in\mathcal Q_{\nu,j}$ lies in one $W\in\mathcal W_j$ (the 20-fold dilate of $Q$ is contained in $\Omega_j^*$, as $\frac12\cdot20^{-d}>100^{-d}$). For $W\in\mathcal W_j$ put $A_{\nu,W,j}=\sum_{Q\in\mathcal Q_{\nu,j},Q\subset W}f_\nu\mathbf 1_Q$. Then $f_\nu=\sum_j\sum_{W\in\mathcal W_j}A_{\nu,W,j}$, and
$$\text{(i)}\ \sum_{W\in\mathcal W_j}\sum_\nu\|A_{\nu,W,j}\|_2^2\le C2^{2j}|\Omega_j|,\qquad\text{(ii)}\ \|A_{\nu,W,j}\|_\infty\le2^{j+1},\quad\sum_{W\in\mathcal W_j}|W|\le C|\Omega_j| .$$
For (i) and (ii): if $Q\in\mathcal Q_{\nu,j}$, then $\sup_Q|f_\nu|\le\sup_{|y|\le\sqrt d2^{-\nu}}|f_\nu(x+y)|$ for every $x\in Q$, in particular for $x$ in the set $Q\setminus\Omega_{j+1}$ of measure $\ge\frac12|Q|$, where $Sf\le2^{j+1}$. So $\|A_{\nu,W,j}\|_\infty\le2^{j+1}$ and the left side of (i) is at most $2\int_{\Omega_j^*\setminus\Omega_{j+1}}(Sf)^2dx\le8\cdot2^{2j}|\Omega_j^*|$.
A cube $W$ which contains a $Q\in\mathcal Q_\nu$ has side $2^{-\nu+\ell}$, $\ell\ge0$. For such $\nu,W$ split $H_\nu=H_{\nu,\ell}^{\rm sh}+H_{\nu,\ell}^{\rm lg}$, $H_{\nu,\ell}^{\rm sh}=H_\nu\mathbf 1_{|x|\le2^\ell}$, and $K_\nu=K_{\nu,\ell}^{\rm sh}+K^{\rm lg}_{\nu,\ell}$ accordingly.

**Step 4: short range.** Let $V_j=\sum_\nu\sum_{\ell\ge0}\sum_{W\in\mathcal W_j,\ \mathrm{side}(W)=2^{\ell-\nu}}\psi_\nu*\psi_\nu*K_{\nu,\ell}^{\rm sh}*A_{\nu,W,j}$. The term of $W$ is supported in $W^*$ (the kernels are supported in $|x|\le\frac25\cdot2^{-\nu}+2^{\ell-\nu}$). By bounded overlap, (F1) for $p=2$, (F2) and (i),
$$\|V_j\|_2^2\le C\sum_{W\in\mathcal W_j}\sum_\nu\|\psi_\nu*K_{\nu,\ell}^{\rm sh}*A_{\nu,W,j}\|_2^2\le CB_p^2\,2^{2j}|\Omega_j| .$$
$V_j$ is supported in $\Omega_j^*$, so by Hölder's inequality $\|V_j\|_{\bar p}^{\bar p}\le CB_p^{\bar p}2^{j\bar p}|\Omega_j|$ for $0<\bar p\le2$. By (F4) $\|\sum_jV_j\|_p^p\le CB_p^p\sum_j2^{jp}|\Omega_j|\le CB_p^p\|Sf\|_p^p$.

**Step 5: long range.** For fixed $\ell\ge0$ and $\nu$ let $g_{\nu,\ell}=\sum_j\sum_{W\in\mathcal W_j,\,\mathrm{side}(W)=2^{\ell-\nu}}A_{\nu,W,j}$. By Minkowski in $\ell$ and (F1) the rest of $T_mf$ has norm $\le C\sum_\ell(\sum_\nu\|\psi_\nu*K_{\nu,\ell}^{\rm lg}*g_{\nu,\ell}\|_p^p)^{1/p}$. We claim
$$\|\psi_\nu*K_{\nu,\ell}^{\rm lg}*g\|_p\le C2^{-\varepsilon\ell}\|H_\nu\|_p\Big(\sum_{W:\ \mathrm{side}(W)=2^{\ell-\nu}}|W|\,\|g\mathbf 1_W\|_\infty^p\Big)^{1/p}.\tag{10.1}$$
By scaling take $\nu=0$. Then $\psi*H^{\rm lg}*g=\mathcal T^\psi h$ with $h(y,r)=g(y)\kappa(r)\mathbf 1_{r>2^\ell}$, $H_0=\kappa(|\cdot|)$, and (10.1) is Proposition 9.1(a), because $\mathcal N_\ell(h)^p=\int_{2^\ell}^\infty|\kappa|^pr^{d-1}dr\cdot\sum_W|W|\|g\mathbf 1_W\|_\infty^p$. **This is the only place where $p<p_\sharp$ is needed; for $d=3$ note that $h$ is a product.**
For fixed $\nu$ each $Q\in\mathcal Q_\nu$ lies in at most one of the families $\mathcal Q_{\nu,j}$, so $\|g_{\nu,\ell}\mathbf 1_W\|_\infty^p\le\sum_{j:W\in\mathcal W_j}2^{(j+1)p}$. For fixed $\ell$ the side of $W$ determines $\nu$. Hence
$$\sum_\nu\sum_{\mathrm{side}(W)=2^{\ell-\nu}}|W|\|g_{\nu,\ell}\mathbf 1_W\|_\infty^p\le\sum_j2^{(j+1)p}\sum_{W\in\mathcal W_j}|W|\le C\sum_j2^{jp}|\Omega_j|\le C\|Sf\|_p^p .$$
With (10.1) the long range part has norm $\le C\sum_\ell2^{-\varepsilon\ell}B_p\|Sf\|_p\le CB_p\|f\|_p$. $\square$

---

## 11. N160 and N159(b): proof of Theorems 3 and 4

*Proof of Theorem 3.* The function $\psi=\psi_\circ*\psi_\circ$ of Heo–Nazarov–Seeger is radial, smooth, compactly supported, and $\hat\psi$ vanishes at $0$ to order $\ge100d$; so $\psi\in\Psi_0$. For $1<p<p_\sharp$ apply Proposition 9.1(b) to $h\mathbf 1_{r\ge1}$. For $p=1$ use $\|\sigma_r*\psi\|_1\le Cr^{d-1}$. $\square$

*Proof of Theorem 4.* **[HNS II, Corollary 1.3]** (Y. Heo, F. Nazarov, A. Seeger, *On radial and conical Fourier multipliers*, J. Geom. Anal. 21 (2011), 96–117; arXiv:1001.2789): *"Let $d\ge2$ and $p_1>1$, and suppose that Hypothesis $\mathrm{Sph}(p_1,d)$ holds. … If $\lambda=d(1/p-1/2)-1/2$ and $1<p<p_1$ then $\|\mathcal F^{-1}[\rho_\lambda\hat f]\|_{L^{p,\infty}(\mathbb R^{d+1})}\le C_p\|f\|_{L^p(\mathbb R^{d+1})}$."* Given $p<p_\sharp$ choose their exponent $p_1$ in $(p,p_\sharp)$ and use Theorem 3. $\square$

(In the same way HNS II, Theorem 1.1 and Corollary 1.4, hold for $d\ge4$ and $1<p<p_\sharp$; this gives a second proof of Theorem 2 for $d\ge4$ and its $L^p\to L^{p,\nu}$ versions.)

---

## 12. N219: proof of Theorem 5

Let $d\ge4$, $1<p<p_\sharp$, $q=p'$, $\alpha=\frac{d-1}2-\frac dq=\frac dp-\frac{d+1}2$. In our normalization $\sqrt{-\Delta}=2\pi|D|$, so $e^{it\sqrt{-\Delta}}=e^{2\pi it|D|}$. $\mathscr W^{j}$, $j\in\mathbb Z$, are the dyadic cubes of side $2^j$.

**Lemma 12.1.** Let $\chi\in C_c^\infty(\mathbb R^d\setminus0)$ be radial. There is $\varepsilon>0$ such that for $k\ge0$, $0\le\ell\le k$ and all bounded $g$ on $\mathbb R^d\times[1,2]$ with bounded support
$$\Big\|\int_1^2e^{2\pi it|D|}\chi(2^{-k}D)g(\cdot,t)\,dt\Big\|_{L^p(\mathbb R^d)}\le C2^{k\alpha}2^{-\varepsilon\ell}\Big(\int_1^2\sum_{W\in\mathscr W^{\ell-k}}|W|\sup_{y\in W}|g(y,t)|^pdt\Big)^{1/p}.$$
By density this holds whenever the right side is finite.

*Proof.* Let $R=2^k$, $G(y,r)=g(2^{-k}y,2^{-k}r)$, $r\in[R,2R]$. Substituting $r=2^kt$, the function on the left is $2^{-k}\big(\int_R^{2R}e^{2\pi ir|D|}\chi(D)G(\cdot,r)dr\big)(2^kx)$. We show
$$\Big\|\int_R^{2R}e^{2\pi ir|D|}\chi(D)G(\cdot,r)dr\Big\|_p\le C2^{-\varepsilon\ell}R^{\frac{d-1}p-s}\Big(\int_R^{2R}\sum_{W\in\mathscr W^\ell}|W|\sup_W|G(\cdot,r)|^pdr\Big)^{1/p}.\tag{12.1}$$
This implies the lemma: the powers of $2^k$ are $-1-\frac dp+\frac{d-1}p-s+\frac{1+d}p=\frac dp-1-s=\alpha$.
The kernel of $e^{2\pi ir|D|}\chi(D)$ is radial, $\kappa_r(|x|)=\int_0^\infty e^{2\pi ir\rho}\chi(\rho e_1)\hat\sigma(\rho|x|e_1)\rho^{d-1}d\rho$; by (3.4) and integration by parts in $\rho$, for $r\ge1$: $|\kappa_r(\varrho)|\le C_NR^{-s}(1+|\varrho-r|)^{-N}$ if $\frac R2\le\varrho\le4R$, and $|\kappa_r(\varrho)|\le C_N(R+\varrho)^{-N}$ otherwise. Let $\chi^\sharp\in C_c^\infty(\mathbb R^d\setminus0)$ be radial with $\chi^\sharp=1$ on $\mathrm{supp}\,\chi$. Since a radial kernel is an integral of spherical measures, $e^{2\pi ir|D|}\chi(D)G(\cdot,r)=\int_{R/2}^{4R}\kappa_r(\varrho)\,\check{\chi^\sharp}*\sigma_\varrho*G(\cdot,r)d\varrho+\mathcal R_rG(\cdot,r)$ with $\|\mathcal R_r\|_{L^p\to L^p}\le C_NR^{-N}$. So the integral in (12.1) is $\mathcal T^{\check{\chi^\sharp}}h+\int_R^{2R}\mathcal R_rG(\cdot,r)dr$,
$$h(y,\varrho)=\mathbf 1_{[R/2,4R]}(\varrho)\int_R^{2R}\kappa_r(\varrho)G(y,r)dr .$$
The second term has norm $\le C_NR^{1-N}(\int_R^{2R}\|G(\cdot,r)\|_p^pdr)^{1/p}$, which is admissible, because $2^{-\varepsilon\ell}\ge R^{-\varepsilon}$ and $\frac{d-1}p\ge s$. For the first term use Proposition 9.1(a) with $\ell'=\max(\ell-1,0)$ (if $R=1$ and $\varrho<1$, use $\|\check{\chi^\sharp}*\sigma_\varrho\|_1\le C$ for that part): $h$ is supported in $\varrho\ge2^{\ell-1}$, and by Young's inequality in $\varrho$, for each $W$,
$$\int\sup_W|h(\cdot,\varrho)|^p\varrho^{d-1}d\varrho\le CR^{d-1-sp}\int\Big(\int(1+|\varrho-r|)^{-2}\sup_W|G(\cdot,r)|dr\Big)^pd\varrho\le CR^{d-1-sp}\int_R^{2R}\sup_W|G(\cdot,r)|^pdr .$$
The suprema over $W\in\mathscr W^{\ell'}$ are bounded by those over the cubes of $\mathscr W^\ell$ containing them. This proves (12.1). $\square$

*Proof of Theorem 5.* Let $1=\chi_{\rm low}(\xi)+\sum_{k\ge1}\beta(2^{-k}\xi)$ with $\beta\in C_c^\infty(\{\frac12<|\xi|<2\})$ and $\chi_{\rm low}\in C_c^\infty$ radial, $P_k=\beta(2^{-k}D)$, $P_k^+=\beta^+(2^{-k}D)$, where $\beta^+\in C_c^\infty(\{\frac14<|\xi|<4\})$ is radial and $=1$ on $\mathrm{supp}\,\beta$. The operators $e^{2\pi it|D|}\chi_{\rm low}(D)$, $1\le t\le2$, have kernels bounded in $L^1$ (the kernel is $O((1+|x|)^{-d-1})$, because $e^{2\pi it|\xi|}-1$ is $O(|\xi|)$ with the corresponding symbol estimates at $0$). For the rest we prove more:
$$\Big\|\sum_{k\ge1}|e^{2\pi it|D|}P_kf|\Big\|_{L^q(\mathbb R^d\times[1,2])}\le C\Big(\sum_{k\ge1}2^{k\alpha q}\|P_k^+f\|_q^q\Big)^{1/q}.\tag{12.2}$$
As $q\ge2$, the right side is $\le C\|(\sum_k|2^{k\alpha}P_k^+f|^2)^{1/2}\|_q\le C\|(I-\Delta)^{\alpha/2}f\|_q$. By duality (12.2) follows from: *if $g_k$ ($k\ge1$, finitely many $\ne0$) are bounded functions on $\mathbb R^d\times[1,2]$ with bounded support, then*
$$\Big(\sum_{k\ge1}2^{-k\alpha p}\Big\|\int_1^2e^{2\pi it|D|}P_kg_k(\cdot,t)dt\Big\|_p^p\Big)^{1/p}\le C\big\|\sup_k|g_k|\big\|_{L^p(\mathbb R^d\times[1,2])} .\tag{12.3}$$
(The dual of $L^q(\ell^1)$ is $L^p(\ell^\infty)$; if $\|\sup_k|g_k|\|_p\le1$, then, $\beta$ being radial, $\sum_k\int\!\!\int e^{2\pi it|D|}P_kf\,g_k\,dx\,dt=\sum_k\int P_k^+f\cdot\big[\int_1^2e^{2\pi it|D|}P_kg_k(\cdot,t)dt\big]dx$; use Hölder's inequality in $x$ and in $k$.)
In (12.3) we may replace $g_k$ by $P_k^+g_k$, since $P_kP_k^+=P_k$ and $\sup_k|P_k^+g_k|\le C\mathcal M(\sup_k|g_k|)$. Let
$$\mathcal G(x,t)=\sup_{k\ge1}\sup_{|y|\le10d2^{-k}}|P_k^+g_k(x+y,t)|\le C\mathcal M(\sup_k|g_k|(\cdot,t))(x),\qquad\|\mathcal G\|_{L^p}\le C\|\sup_k|g_k|\|_{L^p} .$$
From now on write $g_k$ for $P_k^+g_k$. Fix $t$ with $\mathcal G(\cdot,t)\in L^p$, and let $\Omega_j(t)=\{x:\mathcal G(x,t)>2^j\}$, a set of finite measure. Let $Q$ be a dyadic cube of side $2^{-k}$ on which $g_k(\cdot,t)\not\equiv0$. Then $\mathcal G(\cdot,t)\ge\sup_Q|g_k(\cdot,t)|>0$ on $Q$, so there is a largest $j=j(Q,t)$ with $Q\subset\Omega_j(t)$, and $\sup_Q|g_k(\cdot,t)|\le2^{j+1}$, since $Q$ contains a point outside $\Omega_{j+1}(t)$. Let $\mathcal W_j(t)$ be the set of maximal elements among the dyadic cubes of side $\le1$ contained in $\Omega_j(t)$; they are disjoint. Let $W(Q,t)$ be the cube of $\mathcal W_{j(Q,t)}(t)$ which contains $Q$; its side is $2^{\ell-k}$ with $0\le\ell\le k$. Write $g_k=\sum_{\ell=0}^kg_{k,\ell}$, where $g_{k,\ell}(x,t)=g_k(x,t)$ if the dyadic cube $Q\ni x$ of side $2^{-k}$ has $\mathrm{side}\,W(Q,t)=2^{\ell-k}$, and $0$ otherwise.
For $W\in\mathscr W^{\ell-k}$: if $g_{k,\ell}(\cdot,t)\not\equiv0$ on a cube $Q\subset W$ of side $2^{-k}$, then $W(Q,t)=W$, so $W\in\mathcal W_j(t)$ for $j=j(Q,t)$. Hence $\sup_W|g_{k,\ell}(\cdot,t)|^p\le\sum_{j:W\in\mathcal W_j(t)}2^{(j+1)p}$. For fixed $\ell$ the side of $W$ determines $k$. By Lemma 12.1 (with $\chi=\beta$)
$$\sum_{k\ge\max(\ell,1)}2^{-k\alpha p}\Big\|\int_1^2e^{2\pi it|D|}P_kg_{k,\ell}dt\Big\|_p^p\le C2^{-\varepsilon\ell p}\int_1^2\sum_j2^{(j+1)p}\sum_{W\in\mathcal W_j(t)}|W|\,dt\le C2^{-\varepsilon\ell p}\int_1^2\sum_j2^{jp}|\Omega_j(t)|dt\le C2^{-\varepsilon\ell p}\|\mathcal G\|_{L^p}^p .$$
Minkowski's inequality in $\ell$ gives (12.3). (This is the argument of HNS I, Section 10, with Lemma 12.1 in place of their Proposition 10.3.) $\square$


---

## 13. N159(a): proof of Theorem 6

In this section $d\ge2$, and we assume (LS)$_d$. Let $1<p<p_c$, $q=p'>q_c$, $\sigma_q=\frac{d-1}2-\frac dq=d(\frac1p-\frac12)-\frac12>0$, $\lambda>\sigma_q$. For a function $m$ on $\mathbb R^{d+1}$ let $\|m\|_{M_p}$ be the norm of $m(D_{x,x_0})$ on $L^p(\mathbb R^{d+1})$; $\|m\|_{M_p}=\|m\|_{M_q}$.

**Step 1 (local smoothing for all $q\ge q_c$, dual form).** Interpolating (LS)$_d$ with the bound $\|e^{2\pi it|D|}\chi_0(D)\|_{L^\infty\to L^\infty}\le C(1+|t|)^{(d-1)/2}$ (the kernel is $O((1+|t|)^{-(d-1)/2}(1+||x|-|t||)^{-N})$ by (3.4)) we get, for our $q$ and every $\varepsilon>0$, $\|e^{2\pi it|D|}\chi_0(D)g\|_{L^q(\mathbb R^d\times[R,2R])}\le C_\varepsilon R^{\frac1q+\sigma_q+\varepsilon}\|g\|_q$, $R\ge1$: with $\frac1q=\frac{1-\theta}{q_c}$, the exponent is $(1-\theta)\frac1{q_c}+\theta\frac{d-1}2$, and $\theta\frac{d-1}2=\frac{d-1}2-\frac{q_c}q\frac{d-1}2=\frac{d-1}2-\frac dq$. By duality and complex conjugation, for $R\ge1$ and both signs
$$\Big\|\int_{R\le|t|<2R}e^{\mp2\pi it|D|}\chi_0(D)G(\cdot,t)dt\Big\|_{L^p(\mathbb R^d)}\le C_\varepsilon R^{\frac1q+\sigma_q+\varepsilon}\|G\|_{L^p(\mathbb R^d\times\{R\le|t|<2R\})}.\tag{13.1}$$

**Step 2 (reduction to dyadic distances from the cone).** Let $\omega_0\in C^\infty(\mathbb R)$, $\omega_0(v)=0$ for $v\le\frac12$, $\omega_0(v)=1$ for $v\ge\frac34$. The function $\rho_\lambda(\xi,\tau)(1-\omega_0(|\xi|/|\tau|))$ is homogeneous of degree $0$ and smooth outside the origin (near $\tau=0$ it vanishes); it is a multiplier by the Mikhlin–Hörmander theorem. $\rho_\lambda$ is even in $\tau$, so it remains to consider $m(\xi,\tau)=(1-|\xi|^2/\tau^2)_+^\lambda\omega_0(|\xi|/\tau)\mathbf 1_{\tau>0}$ (the restriction to $\tau>0$ is harmless, since $\mathbf 1_{\tau>0}$ is a multiplier for $1<p<\infty$). For $0<v<1$ write $(1-v^2)^\lambda\omega_0(v)=(1-v)^\lambda\omega_1(v)$ with $\omega_1\in C_c^\infty((\frac14,2))$. Let $\Phi_0\in C_c^\infty((\frac12,2))$, $\sum_{k\in\mathbb Z}\Phi_0(2^kx)=1$ for $x>0$, and $\Phi(x)=x^\lambda\Phi_0(x)$. On $\mathrm{supp}\,\omega_0\cap(0,1)$ we have $0<1-v\le\frac12$, so only $k\ge0$ occur:
$$m=\sum_{k\ge0}2^{-k\lambda}m_k,\qquad m_k(\xi,\tau)=\Phi\big(2^k(1-\tfrac{|\xi|}\tau)\big)\,\omega_1\big(\tfrac{|\xi|}\tau\big)\mathbf 1_{\tau>0}.$$
*Claim:* for every $\varepsilon>0$, $\|m_k\|_{M_p}\le C_\varepsilon(k+1)2^{k(\sigma_q+\varepsilon)}$. Since $\lambda>\sigma_q$ this proves the theorem.

**Step 3 (one dyadic piece in $\tau$).** Let $\chi_1\in C_c^\infty((\frac12,2))$, $\sum_{j\in\mathbb Z}\chi_1(2^{-j}\tau)=1$ for $\tau>0$, and $m_k^0=\chi_1(\tau)m_k$. *We show $\|m_k^0\|_{M_p}\le C_\varepsilon2^{k(\sigma_q+\varepsilon)}$.* Since $\Phi(2^k\frac{\tau-|\xi|}\tau)=\int\hat\Phi(v)e^{2\pi iv2^k(\tau-|\xi|)/\tau}dv$, the substitution $v=2^{-k}\tau t$ gives
$$m_k^0(\xi,\tau)=\int_{\mathbb R}2^{-k}\mathsf A(2^{-k}t;\xi,\tau)\,e^{2\pi it(\tau-|\xi|)}dt,\qquad\mathsf A(v;\xi,\tau)=\tau\hat\Phi(\tau v)\chi_1(\tau)\omega_1(|\xi|/\tau).$$
$\mathsf A(v;\cdot)$ is smooth, supported in $\{\frac12\le\tau\le2,\frac18\le|\xi|\le4\}$, with derivatives $O((1+|v|)^{-N})$; so $\mathsf A(v;\xi,\tau)=\int_{\mathbb R^{d+1}}\mathsf a_v(z)e^{-2\pi i\langle z,(\xi,\tau)\rangle}dz$ with $|\mathsf a_v(z)|\le C_N(1+|v|)^{-N}(1+|z|)^{-N}$. Let $\chi_0\in C_c^\infty(\mathbb R^d\setminus0)$, $\chi_0=1$ on $\{\frac18\le|\xi|\le4\}$. The factor $e^{2\pi it\tau}$ is the translation $F(x,x_0)\mapsto F(x,x_0+t)$. Hence
$$m_k^0(D)F(x,x_0)=\int_{\mathbb R^{d+1}}\Big[\int_{\mathbb R}2^{-k}\mathsf a_{2^{-k}t}(z)\,e^{-2\pi it|D_x|}\chi_0(D_x)F(\cdot,\cdot+t)dt\Big]\big((x,x_0)-z\big)dz .$$
By Minkowski's inequality it is enough to bound, for a scalar function $\mathsf c$ with $|\mathsf c(t)|\le2^{-k}(1+2^{-k}|t|)^{-N}$, the operator $F\mapsto\int\mathsf c(t)e^{-2\pi it|D_x|}\chi_0(D_x)F(\cdot,\cdot+t)dt$. For $|t|<1$ the operators $e^{-2\pi it|D|}\chi_0(D)$ are bounded on $L^p$, which gives $C2^{-k}$. For dyadic $R\ge1$ and fixed $x_0$, (13.1) with $G(x,t)=\mathsf c(t)F(x,x_0+t)$ gives
$$\Big\|\int_{R\le|t|<2R}\mathsf c(t)e^{-2\pi it|D|}\chi_0(D)F(\cdot,x_0+t)dt\Big\|_{L^p(\mathbb R^d)}^p\le\big(C_\varepsilon R^{\frac1q+\sigma_q+\varepsilon}\sup_{|t|\ge R}|\mathsf c|\big)^p\int_{R\le|t|<2R}\|F(\cdot,x_0+t)\|_p^pdt .$$
Integrate in $x_0$: the norm on $L^p(\mathbb R^{d+1})$ is at most $C_\varepsilon R^{\frac1q+\sigma_q+\varepsilon+\frac1p}2^{-k}(1+2^{-k}R)^{-N}=C_\varepsilon2^{-k}R^{1+\sigma_q+\varepsilon}(1+2^{-k}R)^{-N}$. The sum over $R$ is $\le C_\varepsilon2^{k(\sigma_q+\varepsilon)}$.

**Step 4 (summation over $j$).** As $m_k$ is homogeneous of degree 0, $m_k=\sum_{j\in\mathbb Z}m_k^0(2^{-j}\cdot)$. We bound $m_k(D)$ on $L^q(\mathbb R^{d+1})$, $q>2$; write $\mathsf n=d+1$ and $D$ for $D_{x,x_0}$. Let $\vartheta\in C_c^\infty(\mathbb R^{\mathsf n}\setminus0)$, $\vartheta=1$ on $\bigcup_k\mathrm{supp}\,m_k^0$, and $P_j=\vartheta(2^{-j}D)$; so $m_k(D)=\sum_jP_jm_k^0(2^{-j}D)P_j$. The kernel $\mathsf K=\mathcal F^{-1}m_k^0$ satisfies $|\partial^\alpha\mathsf K(z)|\le C_{N,\alpha}(1+2^{-k}|z|)^{-N}$, because $|\partial^\alpha m_k^0|\le C_\alpha2^{k|\alpha|}$. Let $\mathsf K'=\mathsf K\,\zeta_0(2^{-2k}\cdot)$, $\zeta_0\in C_c^\infty(\{|z|\le2\})$, $\zeta_0=1$ on $|z|\le1$, and $\mathsf K''=\mathsf K-\mathsf K'$. On $\mathrm{supp}\,\mathsf K''$ $|z|\ge2^{2k}$, so $2^{-k}|z|\ge|z|^{1/2}$ and $|\partial^\alpha\mathsf K''(z)|\le C_{N,\alpha}(1+|z|)^{-N}$ for all $N$, uniformly in $k$. Hence $\sum_j\vartheta(2^{-j}\cdot)^2\widehat{\mathsf K''}(2^{-j}\cdot)$ satisfies the hypotheses of the Mikhlin–Hörmander theorem uniformly in $k$, and is bounded on $L^q$.
It remains to bound $T'f=\sum_jP_jg_j$, $g_j=\mathsf K_j'*f_j$, $\mathsf K_j'=2^{j\mathsf n}\mathsf K'(2^j\cdot)$, $f_j=P_jf$, for $f$ Schwartz with $\hat f\in C_c^\infty(\mathbb R^{\mathsf n}\setminus0)$. By Step 3 (and duality) and $\|\mathsf K''\|_1\le C$
$$\|g_j\|_q\le\mathbb A\|f_j\|_q,\quad\mathbb A=C_\varepsilon2^{k(\sigma_q+\varepsilon)}\ (\ge1),\qquad\|\mathsf K_j'*h\|_2\le C\|h\|_2,\tag{13.2}$$
since $\|m_k^0\|_\infty\le C$. Let $\mathcal M$ be the uncentred maximal operator over cubes and $F^\#$ the sharp function. Let $Q$ be a cube with side in $[2^{-i},2^{-i+1})$, $x\in Q$, and let $cQ$ be the concentric dilates. We show that, with suitable constants $a_Q$,
$$\frac1{|Q|}\int_Q|T'f-a_Q|\le C(k+1)^{1/p}\Big(\sum_j\big[(\mathcal Mg_j)^q+(\mathcal M(P_jg_j))^q\big]\Big)^{1/q}(x)+C\Big(\mathcal M\big(\sum_j|f_j|^2\big)\Big)^{1/2}(x).\tag{13.3}$$
* *$j\le i$.* $|\nabla P_jg_j|\le C2^j\mathcal Mg_j(x)$ on $Q$, so $P_jg_j$ differs on $Q$ from its value at the centre by at most $C2^{j-i}\mathcal Mg_j(x)$. The sum is $\le C\sup_j\mathcal Mg_j(x)$. The values at the centre make up $a_Q$.
* *$i<j\le i+2k+10$.* $\frac1{|Q|}\int_Q|P_jg_j|\le\mathcal M(P_jg_j)(x)$; there are $\le2k+10$ terms; Hölder's inequality in $j$ gives the factor $(k+1)^{1/q'}=(k+1)^{1/p}$.
* *$j>i+2k+10$.* $\mathsf K_j'$ is supported in $|z|\le2\cdot2^{2k-j}<2^{-i-9}$. So on $2Q$ $g_j=\mathsf K_j'*(f_j\mathbf 1_{3Q})$. Write $P_jg_j=P_j(g_j\mathbf 1_{2Q})+P_j(g_j\mathbf 1_{(2Q)^c})$. On $Q$ the second term is $\le C_N2^{-(j-i)N}\mathcal Mg_j(x)$, summable in $j$. For the first, by almost orthogonality of the $P_j$ and (13.2),
$$\frac1{|Q|}\int_Q\Big|\sum_jP_j(g_j\mathbf 1_{2Q})\Big|\le\Big(\frac C{|Q|}\sum_j\|g_j\mathbf 1_{2Q}\|_2^2\Big)^{1/2}\le\Big(\frac C{|Q|}\int_{3Q}\sum_j|f_j|^2\Big)^{1/2}\le C\Big(\mathcal M\big(\sum_j|f_j|^2\big)(x)\Big)^{1/2}.$$

This proves (13.3). $T'f\in L^2\cap L^q$, so by the Fefferman–Stein theorem $\|T'f\|_q\le C\|(T'f)^\#\|_q$, and by (13.3), the $L^q$ and $L^{q/2}$ bounds for $\mathcal M$ ($q>2$), and (13.2),
$$\|T'f\|_q\le C(k+1)^{1/p}\Big(\sum_j\|g_j\|_q^q\Big)^{1/q}+C\Big\|\big(\sum_j|f_j|^2\big)^{1/2}\Big\|_q\le C(k+1)\mathbb A\Big(\sum_j\|f_j\|_q^q\Big)^{1/q}+C\|f\|_q\le C(k+1)\mathbb A\|f\|_q ;$$
in the last step $(\sum_j\|f_j\|_q^q)^{1/q}\le\|(\sum_j|f_j|^2)^{1/2}\|_q\le C\|f\|_q$, as $q\ge2$. This is the claim of Step 2. $\square$

**Remark.** With (4.6) (decoupling) instead of (LS)$_d$, Step 1 works for $q\ge q_1$; so Theorem 6 holds unconditionally for $1<p\le p_1$ (known). For $d=2$, (LS)$_2$ is the theorem of Guth–Wang–Zhang, and Theorem 6 is the known solution of N159(a) for $d=2$.

---

## 14. How this bears on the sheets; what stays open

* **N157.** For $d\ge3$ both questions are answered for $1<p<p_1$ unconditionally, and in the full range under (LS)$_d$ and (RS)$_d$. Open without these hypotheses: $p_1\le p<p_c$. Not treated: $d=2$.
* **N160.** For $d\ge4$: $1\le p<p_1$ unconditionally, the full range under (LS)$_d$, (RS)$_d$. For $d=3$ only product functions $h(y,r)=g(y)\kappa(r)$ are covered (Proposition 9.1(b)). The place where the proof fails for $d=3$ and general $h$ is the logarithm in Section 7, (i) and (ii) with $s=1$ (see `sph_d3_notes.md`).
* **N159.** (b) for $d\ge4$ as N160. (a) for all $d\ge2$ under (LS)$_d$ alone.
* **N219.** For $d\ge4$: $q>q_1$ unconditionally, $q>q_c$ under (LS)$_d$, (RS)$_d$. $d=2,3$: nothing here.
* **Optimality.** For $p_c\le p\le2$ Theorem 1 fails (test $\check\chi*K$ with $\kappa(r)=r^{-(d+1)/2}e^{2\pi ir}$, $1\le r\le R$: its $L^p$ norm is $O((\log R)^{1/p})$, and its Fourier transform has size $\log R$ on $|\xi|=1$), hence also Theorems 2, 3. The exponent $p_1$ is the exponent at which $\ell^2$ decoupling for the cone is critical; the proof gives nothing between $p_1$ and $p_c$ without a stronger local estimate (L$_q$), $q_c\le q<q_1$. Any such estimate with $\varepsilon$-loss improves all results at once (Theorem 8.2 is stated for general $q$).

## 15. Literature

* *Read:* Heo–Nazarov–Seeger I (arXiv:0902.0943v2; Sections 2–10) and II (arXiv:1001.2789; Introduction, Section 1, Proposition 3.1); Cladek (arXiv:1610.03201; Section 1, Theorems 1.2 and 1.4); Bourgain–Demeter (arXiv:1403.5335; Theorems 1.1, 1.2); the manuscript (v1 = v2; completely); Temur (arXiv:2611.07085; Sections 1–7); the proof file of N158.
* *Searched (21 December 2026):* arXiv listings of math.CA for July–December 2026 (about 1650 entries, at most 500 per month) and of eight further categories for November–December 2026 (about 7200 entries), titles and authors filtered by key words, not read one by one; arXiv search for "radial Fourier multipliers", "radial multiplier conjecture", "endpoint local smoothing", "local smoothing wave endpoint decoupling", "radial Fourier multipliers characterization", "radial convolution operators", "Heo Nazarov Seeger"; the preprint server of the manuscript ("local smoothing", "radial Fourier", "cone multiplier", "endpoint wave", "spherical measures density"). No citation index was consulted. The first literature sweep (`catalog/recheck/sweep2_F.md`) searched the same question independently.
* *Verdict.* Theorems 1–5 for $p<p_1$: NEW AS FAR AS WE CAN TELL (for $p\ge\frac{2(d-1)}{d+1}$, $d\ge4$; for $d=3$ beyond Cladek's restricted strong type for $p<\frac{13}{12}$ in one annulus). The conditional Theorem 1 is the main theorem of the manuscript. The conditional Theorems 2–5: the lead for Theorem 2 is recorded in `sweep2_F.md` (L6); otherwise new as far as we can tell. Theorem 6: that local smoothing implies the cone multiplier theorem is folklore (stated in the introduction of HNS I); the proof here is written for completeness. An unrefereed claim of N159(a) for all $d$ from the same input is mentioned in `sweep2_F.md`; it was not used.
* *Credit.* The decisive idea, to split sums of spheres by smooth angular masks that survive the local $L^p$ estimate, and the treatment of $d=3$ (Appendix A), are due to the manuscript of X. Lai. The density decomposition, the passage to all multipliers and the wave equation argument are due to Heo, Nazarov and Seeger. The local input is the theorem of Bourgain and Demeter.

## 16. What an auditor should attack first

1. Proposition 5.1, Section 5.5: the reproducing identity (5.8), the Taylor expansion with $\Delta_P=O(U^{-M})$, and the row sum (5.9) at a non-dense index (the measure $\nu_\theta$ uses the *masses* of the previous step, not the points).
2. Proposition 4.1, Step 4: the Fourier supports after removing the first $i-1$ masks, and decoupling inside caps (4.4).
3. Section 5.4: that the exceptional sets $\mathcal U_Q$ really contain all parameters where the mask is not negligible, and that each occurs for $O(1)$ cubes.
4. The order of the choices: $\delta\to k\to(B,\Gamma)\to\varepsilon_1,L_0$; no constant may depend on $U,u,\lambda$, the scales $L$ or their number.
5. Proposition 7.1 (ii): the count of small spheres near a large one, and that $s>1$ is needed.
6. For $d=3$: Appendix A, in particular Lemma A.4 (the two bounds for a pair of groups) and the induction in Proposition A.5 (that the constant $A_0$ closes, and that nothing depends on the number of scales).
7. Proposition 9.1, Step 3: the terms $k<-\ell$.

## 17. Proposed sheet texts (LaTeX)

**N157** (Previous results / Our progress):
```latex
\item \emph{Stein--Tomas range (this project, 2026; to be audited).} Let $d\ge3$ and $1<p<\frac{2(d+1)}{d+3}$. Then for every bounded
radial $m$ and every Schwartz function $\eta\ne0$, $\|T_m\|_{L^p\to L^p}\asymp\sup_{t>0}t^{d/p}\|T_m[\eta(t\cdot)]\|_p$; in particular
$\|T_m\|_{L^p\to L^p}\asymp\|\mathcal F^{-1}m\|_p$ if $m$ is supported in an annulus. For $d=3$ this is the range $p<\frac43$. The proof
combines the density decomposition of \cite{HNS} with the smooth angular masks of \cite{La} and $\ell^2$ decoupling for the cone
\cite{BD}; for $d=3$ it uses the incidence estimates of \cite{La} for product coefficients.
\item \emph{Full range, conditional.} For $d\ge3$ the characterization holds for all $1<p<\frac{2d}{d+1}$ if the critical local smoothing
estimate (problem N158) and the reverse square function estimate for the cone \cite{Te} hold (one annulus: \cite{La}; all $m$: this project).
```
**N160:**
```latex
\item \emph{New range (this project, 2026; to be audited).} $\mathrm{Sph}(p,d)$ holds for $d\ge4$, $1\le p<\frac{2(d+1)}{d+3}$ (before:
$p<\frac{2(d-1)}{d+1}$), and for $d\ge4$, $1\le p<\frac{2d}{d+1}$, if (LS)$_d$ and (RS)$_d$ hold. For $d=3$ the inequality is proved for
$h(y,r)=g(y)\kappa(r)$ in the same ranges; the general case is open.
```
**N159:**
```latex
\item \emph{(b), new range (this project, 2026; to be audited).} $d\ge4$, $1<p<\frac{2(d+1)}{d+3}$; full range $1<p<\frac{2d}{d+1}$ if
(LS)$_d$ and (RS)$_d$ hold (from \cite[Cor.~1.3]{HNS2} and problem N160).
\item \emph{(a), conditional.} (a) holds for all $d\ge2$ and $1<p<\frac{2d}{d+1}$ if the critical local smoothing estimate of problem N158
holds (complete proof in this project).
```
**N219:**
```latex
\item \emph{New range (this project, 2026; to be audited).} For $d\ge4$ the endpoint estimate holds for all $q>\frac{2(d+1)}{d-1}$, i.e.
without $\varepsilon$-loss in the interior of the decoupling range (before: $q>\frac{2(d-1)}{d-3}$ \cite{HNS11}); and for all
$q>\frac{2d}{d-1}$ if (LS)$_d$ and (RS)$_d$ hold. Nothing new for $d=2,3$.
```
Bibliography entries:
```latex
\bibitem{La} X.~Lai, \emph{Radial Fourier multipliers on a fixed annulus}, preprint, hexagonmath.org/2612.04130v2 (19 December 2026).
\bibitem{Te} F.~Temur, \emph{The square function estimates for cones in arbitrary dimensions and elliptic quadrics}, arXiv:2611.07085 (2026).
\bibitem{BD} J.~Bourgain, C.~Demeter, \emph{The proof of the $\ell^2$ decoupling conjecture}, Ann.\ of Math.\ (2) \textbf{182} (2015), 351--389.
\bibitem{HNS2} Y.~Heo, F.~Nazarov, A.~Seeger, \emph{On radial and conical Fourier multipliers}, J.\ Geom.\ Anal.\ \textbf{21} (2011), 96--117.
```

---

## Appendix A. Proof of Lemma M ($d=3$)

With this appendix the case $d=3$ does not depend on the unrefereed manuscript. The argument is that of its Sections 6 and 7, with the details filled in. Notation of (7.4): $j,u$ are fixed, and $\mathcal S_L,\widetilde E_L,W_L,M_L$ are the sets and numbers there. $\mathfrak l(v)=1+\log(2+v)$. Constants $C$ are absolute. For a box $Q$ (a cube in $\mathbb R^3$ times an interval) put $W_L(Q)=\sum_{i\ge j-3}2^{(i-j)/10}\#(E_L^i\cap Q)$. We use (8.1): a ball $\mathcal B$ of radius $H\in[1,L]$ which meets $\mathcal S_L$ contains at most $2uH$ points of $\widetilde E_L$. For $P=(y,r)$, $P'=(y',r')$, $D_0=|y-y'|$ and $w\ge1$ let
$$K_w(P,P')=\frac{rr'}{w+D_0}\sum_{\pm,\pm}\Big(1+\frac{|r\pm r'\pm D_0|}w\Big)^{-20}\le\frac{C\,rr'}{w+D_0+|r-r'|}\sum_{\pm,\pm}\Big(1+\frac{|r\pm r'\pm D_0|}w\Big)^{-19}.\tag{A.1}$$
(The inequality holds because $|r-r'|\le D_0+|r\pm r'\pm D_0|$ for all signs.)

### A.1. Groups

Divide $\mathcal S_L\cap Q$ into groups according to $(a,b)=(\lfloor\log_2|g(y)|\rfloor,\lfloor\log_2|h(r)|\rfloor)$. Since $2^j\le|g(y)h(r)|<2^{j+1}$, $a+b\in\{j-1,j\}$. For a nonempty group $\mathfrak g$ let $Y_{\mathfrak g},N_{\mathfrak g}$ be the numbers of different centres and of different radii in it, and $B_{\mathfrak g}=Y_{\mathfrak g}N_{\mathfrak g}$. The *completed group* (all centres times all radii) consists of points of $Y\times\mathcal R$ in $Q$ with $2^{j-1}\le|gh|<2^{j+2}$, so it lies in $\widetilde E_L\cap Q$; completed groups are disjoint. Hence $\sum_{\mathfrak g}B_{\mathfrak g}\le CW_L(Q)$.

**Lemma A.1.** Let $Q,Q'$ be boxes, $B_{\mathfrak g}$ the numbers for $\mathcal S_L\cap Q$, $B'_{\mathfrak g'}$ those for $\mathcal S_{L'}\cap Q'$, all $\le P_0$, $P_0\ge2$. Then $\sum_{\mathfrak g,\mathfrak g'}\max(B_{\mathfrak g},B'_{\mathfrak g'})\le C\mathfrak l(P_0)^2(W_L(Q)+W_{L'}(Q'))$.

*Proof.* Let $m_0$ be the larger of the two numbers of groups, say that of $Q$. If $m_0\le C'\mathfrak l(P_0)$, use $\max\le B_{\mathfrak g}+B'_{\mathfrak g'}$. Let $m_0>C'\mathfrak l(P_0)$. Each $a$ occurs in at most two groups, so $a_{\max}-a_{\min}\ge\frac{m_0}2-1$. Take a centre $y$ from a group with $a=a_{\max}$ and a radius $r$ from a group with $a=a_{\min}$; then $\lfloor\log_2|h(r)|\rfloor\ge j-1-a_{\min}$ and $|g(y)h(r)|\ge2^{j+m_0/2-2}$. As $(y,r)\in Q$, $W_L(Q)\ge2^{(m_0/2-3)/10}\ge m_0^2P_0$, if $C'$ is large; and the left side is $\le m_0^2P_0$. $\square$

### A.2. Incidences of shells

**Lemma A.2.** There are absolute $C_1,C$ such that for $V\ge C$, $C_1\sqrt V\le l\le V$, $0\le T\le20V$ and three points of $\mathbb R^3$ with mutual distances $\ge l$, every separated set contains at most $CV^{7/2}l^{-3}$ points $x$ whose distances to the three points lie in $[T-1,T+1]$.

*Proof.* It suffices to bound the volume of the set of $x$ with distances in $[T-2,T+2]$. Let the points be $0$, $(\alpha,0,0)$, $(\beta_1,\beta_2,0)$, $\alpha$ the largest distance, so $0\le\beta_1\le\alpha$, and $\beta_2\ge0$. For $x=(x_1,x_2,x_3)$ in the set the three squared distances are $T^2+O(V)$. Subtracting, $2\alpha x_1=\alpha^2+O(V)$ and $2\beta_2x_2=\beta_2^2-\beta_1(\alpha-\beta_1)+O(V)$. If $\beta_2<l/10$, then $\beta_1,\alpha-\beta_1\ge0.9\,l$, so $|2\beta_2x_2|\ge0.8\,l^2-O(V)\ge l^2/2$ for large $C_1$, and $|x_2|\le CV$ gives $\beta_2\ge cl^2/V$; this holds trivially if $\beta_2\ge l/10$. So $(x_1,x_2)$ lies in a set of area $\le C\frac V\alpha\cdot\frac V{\beta_2}\le CV^3l^{-3}$. For fixed $(x_1,x_2)$, $|x_3^2-(T^2-x_1^2-x_2^2)|\le CV$ restricts $x_3$ to a set of length $\le C\sqrt V$. $\square$

**Lemma A.3.** Let $V,l,T$ be as in Lemma A.2, $\mathcal X,\mathcal Z\subset\mathbb R^3$ finite separated sets, and suppose that every ball of radius $l$ centred in $\mathcal X$ contains at most $\nu$ points of $\mathcal X$. Then
$$\#\{(x,z)\in\mathcal X\times\mathcal Z:||x-z|-T|\le1\}\le C\big(\nu\#\mathcal Z+V^{7/6}l^{-1}\#\mathcal X(\#\mathcal Z)^{2/3}\big).$$

*Proof.* Colour $\mathcal X$ with $\nu$ colours so that points of one colour have distances $\ge l$. For a colour class with $A$ points let $d_z$ be the number of its points $x$ with $||x-z|-T|\le1$. By Lemma A.2, $\sum_z\binom{d_z}3\le CA^3V^{7/2}l^{-3}$. The $z$ with $d_z\le2$ contribute $\le2\#\mathcal Z$ to $\sum d_z$; for the others $d_z^3\le27\binom{d_z}3$ and Hölder's inequality give $\le CAV^{7/6}l^{-1}(\#\mathcal Z)^{2/3}$. Sum over the colours. $\square$

### A.3. Pairs at equal or nearby scales

**Lemma A.4.** Let $1\le w\le t\le L$.
(a) If $t=L$ and $w\le V\le20L$, then $\sum_{P,P'\in\mathcal S_L,\,V\le|P-P'|<2V}K_w(P,P')\le CwuV^{-1/40}\mathfrak l(uV)^2M_L$; moreover $\sum_{P,P'\in\mathcal S_L,\,|P-P'|>20L}K_w(P,P')\le Cu(w/L)^{20}M_L$.
(b) If $L^{1-1/1000}\le t\le L/100$ and $S=L/t$, then $\sum_{P\in\mathcal S_L,P'\in\mathcal S_t}K_w(P,P')\le Cwu\,\mathfrak l(uL)^2L^{-1/40}S^4(M_L+M_t)$.

*Proof.* In (a) put $S=1$; in (b) put $V=L$ and consider first the pairs with $D_0\le10L$. If $V\le C$, (a) is trivial, since a point has at most $CuV$ partners and $K_w\le CL^2$. Let $V$ be large. Cover: in (a) both points by boxes which are cubes of side $V/100$ in $\mathbb R^4$; in (b) $P$ by boxes of spatial side $L/100$ and radial length $L/100$, $P'$ by boxes of spatial side $L/100$ and radial length $t/4$. Each box has at most $C$ partners. Fix a pair of boxes $Q,Q'$ and a pair of groups in $\mathcal S_L\cap Q$, $\mathcal S_t\cap Q'$, with numbers $Y_1,N_1,B_1$ and $Y_2,N_2,B_2$. Then
$$B_1\le CuV,\qquad B_2\le CuVS^2.\tag{A.2}$$
The first bound (and the second one in case (a)) follows from (8.1): the completed group lies in $\widetilde E_L\cap Q$, and $Q$, whose diameter is $\le V/50\le L$, lies in a ball of radius $V/50$ about a point of $\mathcal S_L\cap Q$. In case (b) divide the spatial cube of $Q'$ into $CS^3$ cubes of side $\le t/4$. If such a cube contains a centre $z$ of the second group, there is $\rho$ with $(z,\rho)\in\mathcal S_t\cap Q'$; the small cube times the radial interval of $Q'$ has diameter $\le t$, so by (8.1) it contains at most $2ut$ points of $\widetilde E_t$. So $B_2\le CS^3ut=CuVS^2$.

*Incidence bound.* Let $\mathcal X,\mathcal Z$ be the sets of centres of the two groups. For $x\in\mathcal X$ choose $r_x$ with $(x,r_x)\in\mathcal S_L$ in the group; $\mathcal X\times\{r_x\}$ lies in the completed group, so by (8.1) a ball of radius $l:=V^{19/20}$ about $x$ contains at most $\nu=Cul$ points of $\mathcal X$ (if $l>L$, cover it by $O(1)$ balls of radius $\frac L2$ about points of $\mathcal X$). By Lemma A.3, for every $T\le20V$ the number of pairs with $D_0\in[T,T+1]$ is
$$\le C\big(uV^{19/20}Y_2+V^{\frac76-\frac{19}{20}}Y_1Y_2^{2/3}\big)\le CuV^{19/20}S^2\max(Y_1,Y_2),$$
because $Y_2\le CuVS^2$ and $\frac76-\frac{19}{20}+\frac23=\frac{53}{60}<\frac{19}{20}$. For the pairs considered $w+D_0+|r-r'|\ge cV$. For fixed radii $r,r'$ sum (A.1) over $D_0$ in unit intervals; the sum of the suprema of the decay factors is $\le Cw$. Hence, with $B_{\max}=\max(B_1,B_2)$, $N_{\max}=\max(N_1,N_2)$, and $N_1N_2\max(Y_1,Y_2)\le B_{\max}N_{\max}$, the sum of $K_w$ over the pair of groups is at most
$$C\frac{Lt}Vw\cdot uV^{19/20}S^2\cdot B_{\max}N_{\max}=C\,Lt\,wuS^2\,V^{-1/20}N_{\max}B_{\max} .$$
*Second bound.* Sum first over the radii on the side with $N_{\max}$ radii: for fixed centres and a fixed radius on the other side this gives $\le Cw$. The side with $N_{\max}$ radii has at most $CuVS^2/N_{\max}$ centres by (A.2), the other side at most $B_{\max}$ points. So the sum is at most $C\frac{Lt}Vw\cdot\frac{uVS^2}{N_{\max}}B_{\max}=C\,Lt\,wuS^2N_{\max}^{-1}B_{\max}$. As $\min(V^{-1/20}N_{\max},N_{\max}^{-1})\le V^{-1/40}$ and $Lt=L^2/S$, the sum over the pair of groups is $\le CL^2wuSV^{-1/40}B_{\max}$. By Lemma A.1 with $P_0=CuVS^2$, and summing over the pairs of boxes, we get $CL^2wuSV^{-1/40}\mathfrak l(uVS)^2(W_L+W_t)$. Since $L^2W_t=S^2M_t$ this proves the first part of (a), and (b) (even with $S^3$) for the pairs with $D_0\le10L$.
*Large distances.* For fixed $P\in\mathcal S_L$ and dyadic $V'$ there are at most $Cut(V'/t)^3$ points $P'\in\mathcal S_t$ with $D_0\le V'$, if $V'\ge t$. If $D_0\asymp V'\ge10L$, then $K_w\le C\frac{Lt}{V'}(w/V')^{20}$. The sum over $V'\ge10L$ is $\le CuL^3t^{-1}(w/L)^{20}=CuSL^2(w/L)^{20}$; as $w\le L$, summation over $P$ gives $CuS(w/L)^{20}M_L$, which is admissible in (b) and (with $S=1$; $|P-P'|>20L$ implies $D_0>10L$) proves the second part of (a). $\square$

(a) and (b) with $w=1$ are (i) and (ii) of Lemma M.

### A.4. Contacts of small spheres with much larger ones

Constants: $\alpha=10^{-4}$, $\beta_0=\alpha/16$, $c_*=\alpha/4$, $\mathsf B=10^4$, $\omega_0=10^{-3}$, $T_0=(C_0(2+u))^{100/\beta_0}$ with a large absolute $C_0$. So $u\le t^{\beta_0/100}$ and $\mathfrak l(t)\le t^{\beta_0/100}$ for $t\ge T_0$. Let $\varkappa=(1-\omega_0)^{-1}$; divide the dyadic scales $L\ge T_0$ into groups according to the interval $[\varkappa^m,\varkappa^{m+1})$, $m\in\mathbb Z$, which contains $\log_2L$, and colour the groups by $m$ modulo $J$, $\varkappa^{J-1}\ge \mathsf B$. Then $t\ge L^{1-\omega_0}$ if $t\le L$ are in one group, and $L\ge t^{\mathsf B}$ if $L$ is in a later group of the same colour as $t$. Fix a colour; from now on all scales have this colour. For a scale $t$ let $\mathcal I_>(t)$ be the set of scales in later groups, and $M_>=\sum_{L\in\mathcal I_>(t)}M_L$. Let $\mathcal A\subset\bigcup_{L\in\mathcal I_>(t)}\mathcal S_L$, $\mathcal Z\subset\mathcal S_t$ be arbitrary subsets. For $P=(Y,r)\in\mathcal A$, $Q=(z,\rho)\in\mathcal Z$, $\epsilon=\pm1$, we call $(P,Q)$ a *contact of sign $\epsilon$* if $||Y-z|-r+\epsilon\rho|\le t^{\beta_0}$, and let $I_t(\mathcal A,\mathcal Z)$ be the number of contacts of sign $+1$ plus the number of contacts of sign $-1$.

**Elementary counts.** Let $P=(Y,r)\in\mathcal S_L$, $L\ge t^{\mathsf B}$. A cube of side $t$ times $[t,2t)$ contains at most $Cut$ points of $\mathcal S_t$. Covering by such cubes we see that the number of $Q=(z,\rho)\in\mathcal S_t$ is
$$\le CuL^2/t\ \text{ if }||Y-z|-r|\le6t;\qquad\le CuL^2V/t^2\ \text{ if }||Y-z|-r|\le V,\ 5t\le V\le24L;\qquad\le Cut(V/t)^3\ \text{ if }|Y-z|\le V,\ V\ge t.\tag{A.3}$$

**Proposition A.5.** There is an absolute constant $A_0$ with $t\,I_t(\mathcal A,\mathcal Z)\le A_0t^{-c_*}(M_>+M_t)$ for all $t$, $\mathcal A$, $\mathcal Z$ as above.

*Proof.* Induction on the number of (nonempty) groups later than that of $t$; if there is none, $\mathcal A=\emptyset$. Suppose the estimate holds, with a constant $A_0\ge1$ to be determined, for all scales $v$ in later groups.

**Step 1: large spheres with many neighbours.** Let $H=t^{1/2}$, and let $\mathcal A_1$ be the set of $P\in\mathcal A\cap\mathcal S_L$, $L\in\mathcal I_>(t)$, for which at least $t^\alpha$ points $P'\in\mathcal A\cap\mathcal S_L$ satisfy $|P-P'|\le H$. We show
$$t\,I_t(\mathcal A_1,\mathcal Z)\le Ct^{-c_*}M_> .\tag{A.4}$$
For $P=(Y,r)\in\mathcal A\cap\mathcal S_L$, $\theta\in S^2$, $\tau\ge1$ let $d_P^\tau(\theta)$ be the number of $P'=(Y',r')\in\mathcal A\cap\mathcal S_L$ with $|P'-P|\le3H$, $|\langle Y'-Y,\theta\rangle+r'-r|\le\tau$. For $e\in\mathbb R^3$, $|\{\theta:|\langle e,\theta\rangle+a|\le\tau\}|\le C\min(1,\tau/|e|)$. If $|P'-P|\asymp V\ge C\tau$, the condition can hold for some $\theta$ only if $|Y'-Y|\ge cV$. By (8.1), $\int d^\tau_P\,d\sigma\le Cu\tau+\sum_{\tau\le V\le3H}CuV\cdot\frac\tau V\le Cu\tau\,\mathfrak l(t)$. Call $\theta$ *bad* for $P$ if $d_P^{20t^{\beta_0}}(\theta)>t^{\alpha/2}$. If $|\theta-\theta'|\le Ct/L$ and $\theta'$ is bad, then $d_P^{21t^{\beta_0}}(\theta)>t^{\alpha/2}$, since $3H\cdot Ct/L\le t^{\beta_0}$. So the $Ct/L$-neighbourhood of the set of bad directions has measure $\le Cut^{\beta_0-\alpha/2}\mathfrak l(t)$, and this set is covered by $C(L/t)^2ut^{\beta_0-\alpha/2}\mathfrak l(t)$ caps of radius $t/L$. The contacts $(P,Q)$ satisfy $||Y-z|-r|\le5t$; those with direction $\frac{z-Y}{|z-Y|}$ in a given cap of radius $t/L$ have $z$ in $O(1)$ cubes of side $t$, so there are at most $Cut$ of them. Hence $P$ has at most $Cu^2t^{\beta_0-\alpha/2}\mathfrak l(t)L^2/t$ contacts in bad directions.
Now fix $\epsilon$ and let $\mathcal G$ be the number of contacts $(P,Q)$ of sign $\epsilon$ with $P\in\mathcal A_1\cap\mathcal S_L$ and a good direction. The number of triples $(P,Q,P')$ with $P'\in\mathcal A\cap\mathcal S_L$, $|P-P'|\le H$, is $\ge t^\alpha\mathcal G$. For given $P'$ the points $Q$ which occur satisfy $||Y'-z|-r'|\le6t$, so by (A.3) there are at most $CuL^2/t$ of them. For given $P',Q$ let $P_*=(Y_*,r_*)$ be one of the admissible $P$, with direction $\theta_*=\frac{z-Y_*}{|z-Y_*|}$. For any other one, $|P-P_*|\le2H$ and $|z-Y|=|z-Y_*|-\langle Y-Y_*,\theta_*\rangle+O(H^2/L)$; subtracting the two contact conditions, $|\langle Y-Y_*,\theta_*\rangle+r-r_*|\le2t^{\beta_0}+O(H^2/L)\le20t^{\beta_0}$. As $\theta_*$ is good for $P_*$, there are at most $t^{\alpha/2}$ such $P$. So $t^\alpha\mathcal G\le CuL^2t^{-1}t^{\alpha/2}\#(\mathcal A\cap\mathcal S_L)$. Since $L^2\#\mathcal S_L\le M_L$, adding up,
$$t\,I_t(\mathcal A_1,\mathcal Z)\le C\big(ut^{-\alpha/2}+u^2t^{\beta_0-\alpha/2}\mathfrak l(t)\big)M_>\le Ct^{-\alpha/4}M_> .$$

**Step 2: two $L^2$ estimates at low frequency.** Let $\mathcal A_2=\mathcal A\setminus\mathcal A_1$. For $\eta\in C_c^\infty((\frac14,4))$ (from a bounded family) and $w\ge1$ let $U^\pm_{P,w}(\xi)=\frac r{|\xi|}e^{2\pi i(-\langle Y,\xi\rangle\pm r|\xi|)}\eta(w|\xi|)$, $\xi\in\mathbb R^3$. Then
$$|\langle U^\pm_{P,w},U^\pm_{P',w}\rangle_{L^2(\mathbb R^3)}|\le CK_w(P,P').\tag{A.5}$$
In polar coordinates the integral is $rr'\int_0^\infty\frac{2\sin(2\pi D_0\varrho)}{D_0\varrho}e^{\pm2\pi i(r-r')\varrho}|\eta(w\varrho)|^2d\varrho$. If $D_0\ge w$ expand the sine and integrate by parts in $w\varrho$; if $D_0<w$ the quotient and its derivatives in $w\varrho$ are bounded, and the integral is $O(\frac1w(1+\frac{|r-r'|}w)^{-20})$.
Let $W=t^{4\alpha}$ and $V_0=2^nW$ with $t^{8\alpha}\le V_0<2t^{8\alpha}$. *For $W\le w\le V_0$*
$$\Big\|\sum_{P\in\mathcal A_2}U^\pm_{P,w}\Big\|_2^2\le C(1+A_0)t^{-2\alpha}M_>,\qquad\Big\|\eta(w|\xi|)\sum_{(z,\rho)\in\mathcal Z}e^{2\pi i(-\langle z,\xi\rangle\pm\rho|\xi|)}\Big\|_2^2\le Cw^{-2}u\,\mathfrak l(t)\,\#\mathcal Z.\tag{A.6}$$

*Second estimate.* As in (A.5) the scalar products are $\le Cw^{-2}(w+|Q-Q'|)^{-1}$, with an additional factor $(w/|Q-Q'|)^{16}$ if $|Q-Q'|>10t$ (the two factors $r/|\xi|$ are absent, and $|\xi|^2\asymp w^{-2}$). By (8.1) a row sum is at most $Cw^{-2}\big(uw\cdot w^{-1}+\sum_{w\le V\le10t}uV\cdot V^{-1}+\dots\big)\le Cw^{-2}u\,\mathfrak l(t)$, the rest coming from $|Q-Q'|>10t$ by (A.3).

*First estimate.* We bound $\sum_{P,P'\in\mathcal A_2}K_w(P,P')$.
– *Equal scales $L$.* A point of $\mathcal A_2\cap\mathcal S_L$ has at most $t^\alpha$ points $P'\in\mathcal A_2\cap\mathcal S_L$ with $|P-P'|\le H$, and $K_w\le CL^2/w$; this gives $Ct^\alpha w^{-1}M_L\le Ct^{-3\alpha}M_L$. For $|P-P'|>H$, Lemma A.4(a) gives $C(wuH^{-1/40}\mathfrak l(uH)^2+u(w/L)^{20})M_L\le Ct^{-2\alpha}M_L$, as $H^{-1/40}=t^{-1/80}$ and $w\le2t^{8\alpha}$.
– *Scales $\frac L{100}<v<L$.* By Cauchy–Schwarz for the functions $\sum_{P\in\mathcal A_2\cap\mathcal S_L}U_{P,w}$ these scalar products are controlled by the previous case (each scale has at most 7 such partners on either side).
– *Different scales $v\le\frac L{100}$ of one group.* Here $v\ge L^{1-\omega_0}$, and Lemma A.4(b) gives the coefficient $wu\,\mathfrak l(uL)^2L^{-1/40}(L/v)^4\le CL^{-1/100}$, because $(L/v)^4\le L^{4/1000}$ and $w\le2t^{8\alpha}\le2L^{8\alpha/\mathsf B}$. Summing over the at most $1+\log_2L$ scales $v$ for fixed $L$, and over $L$ for fixed $v$, we get at most $Ct^{-2\alpha}M_>$, since $L\ge t^{\mathsf B}$.
– *Scales $v<L$ in different groups.* Then $v\ge t^{\mathsf B}$, $L\ge v^{\mathsf B}$. Let $P=(Y,r)\in\mathcal A_2\cap\mathcal S_L$, $Q=(z,\rho)\in\mathcal A_2\cap\mathcal S_v$. If $(P,Q)$ is a contact (with $v$ in place of $t$), then $|Y-z|\ge L/2$ and $K_w(P,Q)\le Cv$. By the induction hypothesis for the scale $v$, applied to the sets $\mathcal A_2\cap\bigcup_{L\in\mathcal I_>(v)}\mathcal S_L$ and $\mathcal A_2\cap\mathcal S_v$, the sum over all contacts with all $L\in\mathcal I_>(v)$ is $\le CA_0v^{-c_*}M_>$. For the other pairs: *for $P\in\mathcal S_L$, $L\ge v^{\mathsf B}$, $1\le w\le v^{\beta_0}$,*
$$\sum_{Q\in\mathcal S_v\text{, no contact}}K_w(P,Q)\le Cu\Big(\frac w{v^{\beta_0}}\Big)^{16}L^2 .\tag{A.7}$$
Indeed, by (A.3) and (A.1) (whose denominator is $\ge|r-\rho|\ge L/2$): the region $||Y-z|-r|\le5v$ contributes at most $Cu\frac{L^2}v\cdot v(\frac w{v^{\beta_0}})^{16}$; the regions $||Y-z|-r|\asymp V\in[5v,24L]$ at most $\sum_VCu\frac{L^2V}{v^2}\cdot v(\frac wV)^{16}\le CuL^2(\frac wv)^{16}$; and $|Y-z|\asymp V'>10L$ at most $\sum_{V'}Cuv(\frac{V'}v)^3\frac{Lv}{V'}(\frac w{V'})^{20}\le CuL^2\frac Lv(\frac wL)^{20}$. As $w\le v^{\beta_0}\le v\le L$, all are $\le Cu(w/v^{\beta_0})^{16}L^2$. Here $w\le2t^{8\alpha}\le2v^{8\alpha/\mathsf B}$, so $w/v^{\beta_0}\le2v^{-\beta_0/2}$. Altogether the pairs of scales in different groups contribute at most
$$C\sum_{v\ge t^{\mathsf B}\text{ dyadic}}\big(A_0v^{-c_*}+uv^{-8\beta_0}\big)M_>\le C(1+A_0)t^{-2\alpha}M_>,$$
because $\mathsf Bc_*=\frac14>2\alpha$ and $8\mathsf B\beta_0=\frac12$. This proves (A.6).

**Step 3: an identity, and conclusion.** Let $\phi\ge0$ be an even Schwartz function on $\mathbb R$ with $\phi\ge1$ on $[-1,1]$, $\mathrm{supp}\,\hat\phi\subset[-1,1]$. Fix $\epsilon$; for $P=(Y,r)\in\mathcal A_2$, $Q=(z,\rho)\in\mathcal Z$ let $D_0=|Y-z|$, $a_0=r-\epsilon\rho$, and for $b>0$ and an even real Schwartz function $\varphi$
$$J_b^\varphi(P,Q)=\frac r{D_0}\Big[\varphi\Big(\frac{D_0-a_0}b\Big)-\varphi\Big(\frac{D_0+a_0}b\Big)\Big]=-2b\,\mathrm{Im}\int_{\mathbb R^3}\frac r{|\xi|}e^{2\pi i(\langle z-Y,\xi\rangle-a_0|\xi|)}\hat\varphi(b|\xi|)d\xi .\tag{A.8}$$
To verify the identity, integrate over $|\xi|=\varrho$: the integral of $e^{2\pi i\langle z-Y,\xi\rangle}$ is $2\varrho\sin(2\pi D_0\varrho)/D_0$, so the right side is $\frac{4br}{D_0}\int_0^\infty\sin(2\pi D_0\varrho)\sin(2\pi a_0\varrho)\hat\varphi(b\varrho)d\varrho$; use the product formula for sines and Fourier inversion. ($J$ is extended continuously to $D_0=0$.)
*We claim*
$$t\,\#\{(P,Q)\in\mathcal A_2\times\mathcal Z:|D_0-a_0|\le t^{\beta_0}\}\le Ct\Big|\sum_{P,Q}J_W^\phi(P,Q)\Big|+Ct^{-2}M_>,\qquad t\sum_{P,Q}|J^\varphi_{V_0}(P,Q)|\le CuM_>,\tag{A.9}$$
the second for $\varphi$ in a bounded set of Schwartz functions. For $\frac r2\le D_0\le2r$ the first term of $J_W^\phi$ is $\ge0$, and it is $\ge\frac12$ at a contact, because $t^{\beta_0}\le W$; the second one is $O((W/L)^N)$. For $D_0<\frac r2$ the difference is $\frac r{D_0}\cdot O(\frac{D_0}W)(W/L)^{N+1}$ by evenness and the mean value theorem; for $D_0>2r$ it is $O((W/D_0)^N)$. By (A.3) all these errors, multiplied by $t$ and summed over $Q$, are $\le Cu\frac{L^3}t(\frac WL)^{N}\le t^{-2}L^2$ for $N=30$, as $L\ge t^{\mathsf B}$. This is the first estimate. For the second one use the same bounds off $\frac r2\le D_0\le2r$; in this region the shell $|D_0-r|\le5t$ contains $\le CuL^2/t$ points $Q$, and the shells $|D_0-r|\asymp V\ge5t$ contain $\le CuL^2V/t^2$ points with $|J|\le C(V_0/V)^{N}$, and $V_0\le t$.
Let $\zeta\in C_c^\infty(-2,2)$ be even, $\zeta=1$ on $[-1,1]$. As $\zeta(W\varrho)=1$ on the support of $\hat\phi(W\varrho)$,
$$\hat\phi(W\varrho)=\hat\phi(W\varrho)\zeta(V_0\varrho)+\sum_{w=W,2W,\dots,V_0/2}\hat\phi(W\varrho)\big(\zeta(w\varrho)-\zeta(2w\varrho)\big).$$
Insert this in (A.8) with $b=W$. The first term gives $\frac W{V_0}J^{\varphi}_{V_0}$ with $\hat\varphi(\varrho)=\hat\phi(\frac W{V_0}\varrho)\zeta(\varrho)$, and by (A.9) contributes at most $Cu\frac W{V_0}M_>\le Ct^{-3\alpha}M_>$ to $t|\sum J_W^\phi|$. In the term with $w$ the multiplier is $\eta(w\varrho)$ with $\eta$ from a bounded family in $C_c^\infty([\frac12,2])$ (as $W\le w$); multiply it by $\eta_1(w\varrho)$, $\eta_1\in C_c^\infty((\frac14,4))$, $\eta_1=1$ on $[\frac12,2]$, and factor the exponential:
$$e^{2\pi i(\langle z-Y,\xi\rangle-(r-\epsilon\rho)|\xi|)}=e^{2\pi i(-\langle Y,\xi\rangle-r|\xi|)}\cdot e^{2\pi i(\langle z,\xi\rangle+\epsilon\rho|\xi|)} .$$
By Cauchy–Schwarz in $\xi$ and (A.6) its contribution to $t|\sum J_W^\phi|$ is at most
$$CtW\big((1+A_0)t^{-2\alpha}M_>\big)^{1/2}\big(w^{-2}u\,\mathfrak l(t)\#\mathcal Z\big)^{1/2}\le C\frac Ww(1+A_0)^{1/2}t^{-\alpha}(u\,\mathfrak l(t))^{1/2}(M_>M_t)^{1/2},$$
since $t^2\#\mathcal Z\le M_t$. Sum over $w$ and $\epsilon$: $t\,I_t(\mathcal A_2,\mathcal Z)\le C(1+A_0)^{1/2}t^{-c_*}(M_>+M_t)$. With (A.4), $t\,I_t(\mathcal A,\mathcal Z)\le C_2(1+(1+A_0)^{1/2})t^{-c_*}(M_>+M_t)$ with an absolute $C_2$. Choose $A_0$ with $C_2(1+(1+A_0)^{1/2})\le A_0$. This completes the induction. $\square$

**Proof of Lemma M(iii).** At a contact of $P\in\mathcal S_L$ and $Q\in\mathcal S_t$, $|Y-z|\ge L/2$ and $K_1(P,Q)\le Ct$; so Proposition A.5 with $\mathcal A=\bigcup_{L\in\mathcal I_>(t)}\mathcal S_L$, $\mathcal Z=\mathcal S_t$ bounds the sum over the contacts by $Ct^{-c_*}(M_>+M_t)$. For the other pairs use (A.7) with $w=1$, $v=t$: at most $\sum_{L}\sum_{P\in\mathcal S_L}Cut^{-16\beta_0}L^2\le Cut^{-16\beta_0}M_>$. $\square$


---

**End.** Finished 23:38 PT, Monday 21 December 2026. When the text above was complete (23:32 PT) I saw the list of claims of constructor A in `MAIN_READY.txt` (statements only); nothing was changed because of it. `constructor_A.md` was opened only after this file was closed.

---

## Errata after the audit (22 December 2026)

No argument changes. (F1, F2: `audit_hostile_B.md`, Section 3.)

* **F1 (Proposition 4.1, Step 1).** The passage from the cited theorem to (4.3), written out. Choose finitely many radial cutoffs so that all supports lie over {λ ≤ |ξ| ≤ 1.2λ}, and dilate so that they lie over {1 ≤ |ξ| ≤ 1.2}. There are O(1) partitions of S^{d−1} into caps of diameter comparable to δ^{1/2} such that every cap {|ω−θ| ≤ C₀δ^{1/2}} is contained in a cell of one of them (shifted grids in charts). Split Θ accordingly. For each family the Fourier restriction of ΣF_θ to the piece over a cell is the sum of the O(1) functions F_θ assigned to this cell. Apply the theorem with C(C₀)δ in place of δ, and the triangle inequality. (In arXiv:1403.5335 the truncated cone is 1 ≤ |ξ| ≤ 2.)
* **F2 (Section 14, "Optimality").** Read "without stronger local estimates (L_q) and (S_q)" in place of "without a stronger local estimate (L_q)".
* **Literature.** Add S. Lee, A. Seeger, *Lebesgue space estimates for a class of Fourier integral operators associated with wave propagation*, Math. Nachr. 286 (2013), 743–755 (variable coefficients, range q > 2(d−1)/(d−3)); D. Beltran, G. Garrigós, A. Seeger, *Endpoint space-time regularity for radial solutions to the wave equation* (note, 20 December 2026). For N159(a): D. Goel, Hexagon preprint 2612.02023v1 (14 December 2026), Theorem 1.1, claims the statement of Theorem 6 for all d on the basis of the manuscript of N158; it was not used here.
* **What the hypotheses rest on now.** (LS)_d is Theorem 1.2 of the manuscript of 25 October 2026 (problem N158, recorded as solved in the literature). (RS)_d is Theorem 1 of F. Temur, arXiv:2611.07085, at the exponent 2d/(d−1), deduced there from that manuscript. For the checks see `AUDIT.md`.
