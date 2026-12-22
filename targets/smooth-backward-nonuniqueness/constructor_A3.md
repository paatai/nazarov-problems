Curated by Paata Ivanisvili

# N181: corrections to `constructor_A.md` and `constructor_A2.md`, and one addition (constructor A)

`constructor_A.md` (md5 769964ca6d30b30b8730394df3e73fcc) and `constructor_A2.md` (md5 cbceb124242ed976702f5b1aacc2eca1) are kept exactly as they were audited. This file contains (1) the corrections asked for by the hostile audit and by two internal proof checks, (2) Part VII, written after the audit:
the explicit parabolic system of Part VI in every non-quasi-analytic class, and (3) Part VIII: the same with ONE scalar equation instead of a system. **Parts VII and VIII have not been audited.** Its statement about classes for the linear and the nonlinear equation is Theorem 5(a), which was audited with a different proof; new is only that the explicit system (VI.1) can be used for all these classes.

## 1. Corrections

To `constructor_A.md` (audit, Section 7).
1. Sheet text, "The norms of the solutions can be made arbitrarily small": the nonlinearity changes with the norm, $\mathcal G_\varepsilon(z)=\varepsilon\mathcal G(z/\varepsilon)$; $\sup\|D\mathcal G\|$ stays the same, the constants of the higher derivatives grow.
2. Credit: add A. Pliś, Comm. Pure Appl. Math. 14 (1961), 599–617 (elliptic operators with $C^\infty$ coefficients without uniqueness, known to us through Matsumoto and Nakane). The $C^\infty$ (not the Gevrey) part of Theorem 1 and Corollary 4 may be implicit there.
3. Corollary 4: $w$ satisfies (1.1)–(1.4) of Lions–Malgrange on $(0,t_*)$: $w\in L^2(0,T;V)$, $w'\in L^2(0,T;V)\subset L^2(0,T;H)$, and $\psi\mapsto a(t;w(t),\psi)=-\langle w'(t),\psi\rangle_H$ is continuous for the norm of $H$.
4. Section 5, last line: for $A\ge0$ not injective the reference for symmetric $D\mathcal G$ is Part III of `constructor_A2.md`.

To `constructor_A2.md` (audit, Section B4, and internal checks).
* F1. "The threshold": "$\gg\log k$ in the octave is enough" is false as it stands ($\bigoplus_n2^{-n}I_{\mathbb R^n}$, Theorem 6(b)). Correct: $\gg\log k$ in *every* window $(q^{-k-1},q^{-k}]$, $q=q_\gamma$ close to $1$, is enough.
* F2. Theorem 6(a) for $\frac14<\gamma<1$: only for solutions that are $C^1$ with bounded derivative on $[t_0,\infty)$ for every $t_0>0$ (for $\gamma\le\frac14$ this is Theorem 1.3 of Nazarov–Zumbrun; for larger $\gamma$ their Remark 1.2 is only a sketch).
* F3. Sheet text V.1: add Pliś 1961; the explicit system uses Tychonoff's function and exponentially accurate quasimodes of a non-normal operator.
* F4. Sheet text V.1: "$\mathcal G$ of class $C\{M\}$" means $\|D^l\mathcal G(x)\|\le C^{l+1}M_l$ for all $x\in\mathbb H$, $l\ge1$.
* F5. Remark 1 after Theorem 7 (Gevrey orders for given multiplicities): proved for $R$; for the correction $P_2$ take $\varepsilon_i=\varepsilon_0\exp(-\mu_i^a)$ with $a>\max(1,\frac1{s-s'})$ (or $\varepsilon_i=\exp(-e^{\mu_i})$), or exact eigenvectors ($P_2=0$).
* Small points: "rank one" in (N1) should read "rank at most one"; in Proposition N $k_0\ge1$; in Lemma I2 $T_k$ is finite also for the finitely many $k$ with $\mu_k<\lambda_1$; (N3) uses $4\epsilon_1\Gamma_j\le\frac18\Gamma_{j-1}$, which follows from $8\epsilon_1\le\frac{\delta_2}4$; in Theorem 6(b) $\alpha_n>0$;
  in Lemma 10.1(b) $\varepsilon_1=\frac{1-\theta}\theta\min(\epsilon_0,\frac\delta2)$ is admissible; Corollary 11 uses §3.9 with $\gamma_1=\frac\gamma{2\Lambda}$, with the constant value of $P$ for $|t|\ge t_*$ in the role of $cS$ and $t_*$ in the role of $t_0$; in Theorem 6(a) only the values of $P$ for $t\le t_*$ matter.

---

# Part VII. The explicit example in every non-quasi-analytic class (second proof of Theorem 5(a))

The function $\lambda^\theta$ in Part VI can be replaced by any function $\Omega(\lambda)=\int\log(1+\frac\lambda u)\,dn(u)$ with a suitable positive measure $n$; $\lambda^\theta$ is the case $dn=\frac{\theta\sin\pi\theta}\pi u^{\theta-1}du$. The positivity of $n$ makes the saddle point estimate shorter and uniform. This part uses Part VI.2, VI.3 and Lemmas I1, I3.

> **Theorem 12.** Let $M$ be as in Section 0 with $\sum_lM_{l-1}/M_l<\infty$, and $\kappa\in(0,1)$. Then in Theorem 10 the last assertion can be replaced by $|\partial_t^m\partial_x^nq|\le C_n^{m+1}M_m$ for all $m,n$. With Corollary 11 and §3.9 (in the version of I.6) this proves Theorem 5(a) again.

## VII.1 The function $W$ for a general measure

Let $n$ be a positive measure on $[2,\infty)$, finite on bounded sets, with $\int\frac{dn(u)}u<\infty$ and
$$n([2,v])\big/\sqrt v\to\infty\qquad(v\to\infty). \tag{VII.1}$$
For $\lambda\in\mathbb C\setminus(-\infty,-2]$ and $r>0$ put
$$\Omega(\lambda)=\int\log\Bigl(1+\frac\lambda u\Bigr)dn(u),\qquad\mathsf N(r)=\int\Bigl(\frac r{r+u}\Bigr)^2dn(u)=-r^2\,\Omega''(r).$$
$\Omega$ is holomorphic, $\Omega'(r)=\int\frac{dn(u)}{r+u}$ decreases from $\Omega'(0)<\infty$ to $0$ on $(0,\infty)$, and $\mathsf N(r)\ge\frac14n([2,r])$, so $\mathsf N(r)/\sqrt r\to\infty$. For $0<\tau<\Omega'(0)$ let $r(\tau)$ be the solution of $\Omega'(r)=\tau$; $r(\tau)\to\infty$ as $\tau\to0+$. Let
$$W(\tau,y)=\frac1{2\pi\mathrm i}\int_{\operatorname{Re}\lambda=\sigma}\exp\bigl(\lambda\tau+\mathrm i\sqrt\lambda\,y-\Omega(\lambda)\bigr)d\lambda\qquad(\tau\in\mathbb R,\ y\in\mathbb C,\ \sigma>0).$$

**Lemma 12.1.** (a) $W\in C^\infty(\mathbb R\times\mathbb C)$ is entire in $y$ and independent of $\sigma$, $\partial_\tau W=-\partial_y^2W$, $W(\tau,\cdot)=0$ for $\tau\le0$.
(b) There are absolute constants $\varepsilon_0\in(0,1)$, $C_0$, and for every $\mathcal R\ge1$ an $R_0$ (depending on $n$, $\mathcal R$) such that for $0<\tau_0<\Omega'(0)$ with $r_0:=r(\tau_0)\ge R_0$ and $\mathsf N_0:=\mathsf N(r_0)$: for $|y|\le\mathcal R$ the function $W(\cdot,y)$ extends holomorphically to the disc
$|\tau-\tau_0|\le\varepsilon_0\mathsf N_0/r_0$, it has no zeros there, and for $|y|,|y'|\le\mathcal R$
$$\Bigl|\log\frac{|W(\tau,y)|}{|W(\tau,y')|}+\sqrt{r_0}\operatorname{Im}(y-y')\Bigr|\le C_0+C_0\sqrt{r_0}\,|y-y'|\Bigl(\frac{r_0|\tau-\tau_0|}{\mathsf N_0}+\frac{\sqrt{r_0}\,\mathcal R}{\mathsf N_0}\Bigr). \tag{VII.2}$$
(c) For $\tau\to0+$ (real) and every $j\ge0$, $\mathcal R\ge1$: $\ r(\tau)^j\sup\{|W(\tau,y)|:|y|\le\mathcal R,\ \operatorname{Im}y\ge-r(\tau)^{-1/2}\}\to0$.

*Proof.* (a) For $\lambda=\sigma+\mathrm iv$, $\operatorname{Re}\Omega(\lambda)=\Omega(\sigma)+\frac12\int\log\bigl(1+\frac{v^2}{(u+\sigma)^2}\bigr)dn(u)$. For $|v|\ge\sigma$ and $u\le|v|$ the logarithm is at least $\log\frac54$, so $\operatorname{Re}\Omega(\lambda)\ge\Omega(\sigma)+\frac1{10}n([2,|v|])$; and $\Omega(\sigma)\ge\log2\cdot n([2,\sigma])$. By (VII.1) both terms
dominate $|\lambda|^{1/2}|y|\le(\sigma^{1/2}+|v|^{1/2})|y|$. So the integral converges absolutely with all derivatives, and for $\tau\le0$ it tends to $0$ as $\sigma\to\infty$. The rest is as in Lemma 10.1(a).

(b) *Normalization.* Fix $\tau_0$, let $a(u)=\frac{r_0}{r_0+u}\in(0,1)$ and let $dm=\mathsf N_0^{-1}a^2dn$, a probability measure. Put
$$\xi=\frac{r_0(\tau-\tau_0)}{\mathsf N_0},\qquad z=\frac{\sqrt{r_0}\,y}{\mathsf N_0},\qquad\varpi:=|\xi|+|z| .$$
$|\xi|\le\varepsilon_0$, and $|z|\le\sqrt{r_0}\mathcal R/\mathsf N_0$ is as small as we like if $r_0\ge R_0$. With $\lambda=r_0(1+w)$ and $r_0\tau_0=\int a\,dn$ we get
$$\lambda\tau+\mathrm i\sqrt\lambda\,y-\Omega(\lambda)=r_0\tau_0-\Omega(r_0)+\mathsf N_0\Psi(w),\qquad\Psi(w)=\phi(w)+\xi(1+w)+\mathrm iz(1+w)^{1/2},$$
$$\phi(w)=\frac1{\mathsf N_0}\int\bigl[aw-\log(1+aw)\bigr]dn=\int\frac{aw-\log(1+aw)}{a^2}\,dm,\qquad\phi'(w)=\int\frac w{1+aw}dm,\qquad\phi''(w)=\int\frac{dm}{(1+aw)^2}.$$
So $\phi(0)=\phi'(0)=0$, $\phi''(0)=1$, and where $|1+aw|\ge\frac12$ for all $a\in[0,1]$ we have $|\phi''|\le4$, $|\phi'''|\le16$. All constants below are absolute.
*Critical point.* Let $\varpi\le2^{-8}$. On $|w|\le2^{-6}$ the map $w\mapsto w-\Psi'(w)=[w-\phi'(w)]-\xi-\frac{\mathrm iz}2(1+w)^{-1/2}$ has a derivative of modulus $\le16|w|+|z|\le\frac12$ and maps the disc into itself, since $|w-\phi'(w)|\le8|w|^2$. So $\Psi$ has there exactly one critical point $w_*$, it is holomorphic in $(\xi,z)$, and $|w_*|\le2\varpi$. For
$\mathsf V(\xi,z)=\Psi(w_*)$ we have $\partial_z\mathsf V=\mathrm i(1+w_*)^{1/2}$, so $|\partial_z\mathsf V-\mathrm i|\le2\varpi$.
*Descent.* Let $\delta=\frac\pi8$, $w(s)=w_*+\mathrm ise^{\mathrm i\delta\operatorname{sgn}s}$ $(s\in\mathbb R)$, $D(s)=\Psi(w(s))-\Psi(w_*)$. We claim that with absolute constants $c>0$, $\varepsilon_0>0$, for $\varpi\le2\varepsilon_0$,
$$\operatorname{Re}D(s)\le-c\min(s^2,|s|)\qquad(s\in\mathbb R). \tag{VII.3}$$
If $\xi=z=0$, then $w_*=0$, and with $x=a|s|$ we have $\operatorname{Re}(aw)=-x\sin\delta$, $|1+aw|^2=1-2x\sin\delta+x^2$, so
$$\operatorname{Re}D(s)=-\int\frac{\eta(a|s|)}{a^2}dm,\qquad\eta(x)=x\sin\delta+\tfrac12\log(1-2x\sin\delta+x^2),\qquad\eta(0)=0,\quad\eta'(x)=\frac{x(\cos2\delta+x\sin\delta)}{1-2x\sin\delta+x^2}\ge c'\min(x,1).$$
So $\eta(x)\ge\frac{c'}2\min(x^2,x)$, and as $0<a\le1$, $a^{-2}\eta(a|s|)\ge\frac{c'}2\min(s^2,|s|)$; since $m$ is a probability measure, (VII.3) holds with $c=\frac{c'}2$. In general let $\Delta(w)=\Psi(w_*+w)-\Psi(w_*)-\phi(w)$ for $w=\mathrm ise^{\mathrm i\delta\operatorname{sgn}s}$. On the relevant set $|1+aw|\ge\cos\delta>0.92$, so the bounds for $\phi'',\phi'''$ apply also at $w_*+w$, and
$\Delta(0)=\Delta'(0)=0$, $|\Delta''|\le16|w_*|+|z|\le33\varpi$, $|\Delta'|\le4|w_*|+|\xi|+|z|\le9\varpi$. Hence $|\Delta(w)|\le17\varpi\min(s^2,|s|)$, and (VII.3) follows, with $\frac c2$ in place of $c$, if $\varpi\le\frac c{34}$.
*Contour.* Let $\Gamma$ be the contour $\lambda=r_0(1+w(s))$. For real $\tau>0$ the line $\operatorname{Re}\lambda=\sigma$ may be replaced by $\Gamma$. Indeed, let $\lambda=|\lambda|e^{\pm\mathrm i(\pi/2+\beta)}$, $0\le\beta\le\frac\pi7$, $x=|\lambda|/u$; then $\log|1+\frac\lambda u|=\frac12\log(1-2x\sin\beta+x^2)$ is $\ge0$ for $x\ge1$, at least $\frac12$ for $x\ge2$, and $\ge-Cx\sin\beta$ for $x\le1$. So
$$\operatorname{Re}(\lambda\tau-\Omega(\lambda))\le-|\lambda|\sin\beta\Bigl(\tau-C\int_{u\ge|\lambda|}\frac{dn(u)}u\Bigr)-\tfrac12n([2,\tfrac{|\lambda|}2]),$$
the bracket is positive for large $|\lambda|$, and by (VII.1) the connecting arcs (which for large $|\lambda|$ lie in this range of angles or have bounded real part) contribute nothing in the limit. For complex $\tau$ with $|\tau-\tau_0|\le\varepsilon_0\mathsf N_0/r_0$, (VII.3) shows that the integral over $\Gamma$ converges absolutely and locally uniformly; it does not change if
$w_*$ is replaced by a nearby point. So it is the holomorphic extension of $W(\cdot,y)$, and
$$W(\tau,y)=\frac{r_0}{2\pi\mathrm i}\,e^{r_0\tau_0-\Omega(r_0)+\mathsf N_0\mathsf V(\xi,z)}\,\mathsf N_0^{-1/2}\,\mathsf J,\qquad\mathsf J=\int_{\mathbb R}e^{\mathsf N_0D(\mathsf N_0^{-1/2}x)}\,\mathrm ie^{\mathrm i\delta\operatorname{sgn}x}dx . \tag{VII.4}$$
*Laplace.* By (VII.3) the integrand is at most $\exp(-c\min(x^2,|x|))$ for $\mathsf N_0\ge1$. As $\Psi'(w_*)=0$ and $\Psi'''$ is bounded, $|D(s)+\frac12\Psi''(w_*)e^{2\mathrm i\delta\operatorname{sgn}s}s^2|\le C|s|^3$ for $|s|\le1$, and $|\Psi''(w_*)-1|\le C\varpi\le\frac14$. So $\mathsf J=\mathrm i\bigl(2\pi/\Psi''(w_*)\bigr)^{1/2}+o(1)$ as $\mathsf N_0\to\infty$, with an absolute rate; in particular
$1\le|\mathsf J|\le4$ if $r_0$ is large. Hence $W\ne0$ and
$$\log\frac{|W(\tau,y)|}{|W(\tau,y')|}=\mathsf N_0\operatorname{Re}[\mathsf V(\xi,z)-\mathsf V(\xi,z')]+O(1),\qquad\mathsf N_0[\mathsf V(\xi,z)-\mathsf V(\xi,z')]=\mathrm i\sqrt{r_0}(y-y')+O\bigl(\sqrt{r_0}\,|y-y'|\,(|\xi|+\sup|z|)\bigr),$$
which is (VII.2).

(c) Take $\tau=\tau_0$, so $\xi=0$. $\mathsf V(0,z)=\mathrm iz+O(|z|^2)$, hence $\mathsf N_0\operatorname{Re}\mathsf V(0,z)\le-\sqrt{r_0}\operatorname{Im}y+Cr_0\mathcal R^2/\mathsf N_0\le1+o(\sqrt{r_0})$. And $\Omega(r_0)-r_0\tau_0=\int\bigl[\log(1+\frac{r_0}u)-\frac{r_0}{r_0+u}\bigr]dn(u)\ge(\log2-\frac12)\,n([2,r_0])$, because $\log(1+x)-\frac x{1+x}$ is nonnegative and increasing. By (VII.1) this dominates
$\sqrt{r_0}$ and $\log r_0$, and (VII.4) gives (c). $\square$

## VII.2 Proof of Theorem 12

*Choice of $n$.* Let $\lambda_l=M_l/M_{l-1}$. Replacing $\lambda_l$ by $\min(\lambda_l,\lambda_1l^{3/2})$, i.e. $M_l$ by a smaller sequence with the same properties ($\lambda_l/l$ remains nondecreasing, and $\sum1/\lambda_l$ remains finite), we may assume $\lambda_l\le\lambda_1l^{3/2}$. Let $\omega$ be the function of I.1. Then $\#\{l:\lambda_l\le\sigma\}\ge(\sigma/\lambda_1)^{2/3}-1$, so $\omega(\mu)\ge c_M\mu^{2/3}$ for large $\mu$. For $\varrho\ge1$ let
$$\Lambda(\varrho)=\sup\{\mu>0:\omega(\mu)\le\tfrac\kappa8\varrho\}.$$
$\Lambda$ is nondecreasing, $\lambda_1\le\Lambda(\varrho)\le C\varrho^{3/2}$, and $\omega(\Lambda(\varrho))\le\frac\kappa8\varrho$ since $\omega$ is continuous. Let
$$dn(u)=13\,\frac{u^{3/2}}{\Lambda(\sqrt{u/2})}\,\frac{du}u\quad(u\ge2).$$
Then: (i) $\int\frac{dn}u=13\int_2^\infty\frac{du}{u^{1/2}\Lambda(\sqrt{u/2})}=C\int_1^\infty\frac{d\varrho}{\Lambda(\varrho)}$, and
$\int_1^\infty\frac{d\varrho}{\Lambda(\varrho)}=\int_{\lambda_1}^\infty\bigl|\{\varrho\ge1:\Lambda(\varrho)<\mu\}\bigr|\frac{d\mu}{\mu^2}\le\frac8\kappa\int_0^\infty\frac{\omega(\mu)}{\mu^2}d\mu<\infty$ by Lemma I1(b), because $\Lambda(\varrho)<\mu$ implies $\omega(\mu)>\frac\kappa8\varrho$. (ii) The density $13u^{3/2}/\Lambda(\sqrt{u/2})\ge cu^{3/4}$, so (VII.1) holds. (iii) For $r\ge2$ and $r\le u\le2r$ the density is at least
$13r^{3/2}/\Lambda(\sqrt r)$, so
$$\mathsf N(r)\ge\frac19\int_r^{2r}\frac{13\,r^{3/2}}{\Lambda(\sqrt r)}\frac{du}u\ge\frac{r^{3/2}}{\Lambda(\sqrt r)},\qquad\text{i.e.}\qquad\frac r{\mathsf N(r)}\le\frac{\Lambda(\sqrt r)}{\sqrt r}. \tag{VII.5}$$
*The example.* Define $\mathsf y,\zeta,u,v,F,\mathsf S,x^\flat,q$ by the formulas of VI.2 with the present $W$. Only $W_\tau=-W_{yy}$, the holomorphy in $y$ and $W\ne0$ were used there for the equations; so (VI.1) holds for $0<\tau\le\tau_1$. Let $x\in\mathsf S$, $\mathcal R=2\pi$, $|\tau-\tau_0|\le\varepsilon_2\mathsf N_0/r_0$. As $|\mathsf y(x)-\mathsf y(x^\flat)|\le4$ and $\operatorname{Im}(\mathsf y(x)-\mathsf y(x^\flat))\ge\kappa$,
(VII.2) gives, if $\varepsilon_2=\varepsilon_2(\kappa)\le\varepsilon_0$ is small and $r_0$ is large,
$$\log\frac{|W(\tau,\mathsf y(x))|}{|W(\tau,\mathsf y(x^\flat))|}\le-\tfrac{3\kappa}4\sqrt{r_0}+C .$$
Again by (VII.2), $|W(\tau,y')|\le C|W(\tau,y)|$ for $|y'-y|\le r_0^{-1/2}$, so $|\partial_y^lW(\tau,y)|\le C_lr_0^{l/2}|W(\tau,y)|$ for $|y|\le\pi+2\kappa$ by Cauchy's estimate. As in VI.2 this gives $|\partial_x^nq(\tau,x)|\le C_ne^{-\frac\kappa4\sqrt{r_0}}$ for $|\tau-\tau_0|\le\varepsilon_2\mathsf N_0/r_0$. Cauchy's estimate in $\tau$, (VII.5) and Lemma I1(c) with
$\Gamma=\sqrt{r_0}$, $\mu=\Lambda(\sqrt{r_0})$, $\delta=\frac\kappa8$ give
$$|\partial_\tau^m\partial_x^nq(\tau_0,x)|\le C_n\,m!\Bigl(\frac{r_0}{\varepsilon_2\mathsf N_0}\Bigr)^me^{-\frac\kappa4\sqrt{r_0}}\le C_ne^{-\frac\kappa8\sqrt{r_0}}\,\varepsilon_2^{-m}\,m!\Bigl(\frac{\Lambda(\sqrt{r_0})}{\sqrt{r_0}}\Bigr)^me^{-\frac\kappa8\sqrt{r_0}}\le C_ne^{-\frac\kappa8\sqrt{r_0}}\Bigl(\frac{2e}{\varepsilon_2}\Bigr)^mM_m .$$
So all derivatives of $q$ tend to $0$ as $\tau_0\to0+$, and $q$ has the asserted bounds for $0<\tau\le2t_*$, $t_*$ small. For $t<0$ multiply by $h(\frac{2t+2t_*}{t_*})$ with $h$ from Lemma I3(c), $\kappa=1$ there; the product is in the class by Lemma I3(a). It is small in $C^{m_0}$ for small $t_*$: $\tau=\Omega'(r)\ge\frac{n([2,r])}{2r}\ge r^{-1/2}$ for large $r$, so $\sqrt{r(\tau)}\ge\frac1\tau$ and
$e^{-\frac\kappa8\sqrt{r_0}}$ beats all powers of $\frac1{t_*}$.
*The solution.* By Cauchy's estimate on discs of radius $r^{-1/2}$ and Lemma 12.1(c) all derivatives of $W(\tau,\mathsf y(x))$ tend to $0$ uniformly in $|x|\le\pi$ as $\tau\to0+$; so $u,v$ are $C^\infty$ up to and across $t_*$, and $u(t,0)=W(t_*-t,0)\ne0$ for $0\le t<t_*$. $\square$

*Remark.* So the explicit system (VI.1), with $\kappa$ and all norms of $q$ as small as one likes, already gives: the negative answer to the question of Nazarov and Zumbrun, all non-quasi-analytic classes of Theorem 5, and the negative answer to Problem 3.4 of Lions and Malgrange. For a paper this may be the shortest way; the block construction of the main text and Part II explain which operators $A$ admit such examples.

*Numerical check of Lemma 12.1* (`code_A/check_general_measure.py`, $dn=du/\log^2u$, discretized; $r_0=10^4,10^5,10^6$): $\sup_s\operatorname{Re}D(s)/\min(s^2,|s|)\le-0.56$ (the proof needs a negative number); the left side of (VII.2) divided by $\sqrt{r_0}$, for three pairs $y,y'$ and three values of $\xi$, is at most $0.71,\ 0.34,\ 0.075$; $W$ vanishes for
$\tau<0$ up to $10^{-44}$ (relative).

---

# Part VIII. One scalar equation instead of a system (not audited)

> **Theorem 13.** In Theorems 10 and 12 the system (VI.1) can be replaced by the single equation $u_t=(b\partial_x)^2u+q(t,x)u$ on $\mathbb T$, $b=(1+\mathrm i\kappa\sin x)^{-1}$, with $q$ as there and $u\in C^\infty([0,\infty)\times\mathbb T;\mathbb C)$, $u(t,\cdot)\not\equiv0$ for $t<t_*$, $u=0$ for $t\ge t_*$.

*Proof.* Use the reflection $x\mapsto\pi-x$ instead of the translation by $\pi$: $b(\pi-x)=b(x)$, so $(b\partial_x)^2$ commutes with it. Let $U(t,x)=\zeta(x)W(t_*-t,\mathsf y(x))$ for $|x|\le\pi$, $2\pi$-periodic (this is $u$ of VI.2), $F=U_t-(b\partial_x)^2U$, supported in $\mathsf S=\{\frac{2\pi}3\le|x|\le\frac{5\pi}6\}$, and $u(t,x)=U(t,x)+U(t,\pi-x)$. Then
$u_t-(b\partial_x)^2u=F(t,x)+F(t,\pi-x)$, and the two terms have disjoint supports $\mathsf S$ and $\pi-\mathsf S=\{\frac\pi6\le|x|\le\frac\pi3\}$. For $x\in\mathsf S$ let $x^\flat\in[-\pi,\pi]$, $x^\flat\equiv\pi-x$ (mod $2\pi$); $|x^\flat|=\pi-|x|$, so $\zeta(x^\flat)=1$ and
$$u(t,x)=W(\tau,\mathsf y(x^\flat))\Bigl(1+\zeta(x)\frac{W(\tau,\mathsf y(x))}{W(\tau,\mathsf y(x^\flat))}\Bigr)\qquad(x\in\mathsf S).$$
As before $\operatorname{Im}(\mathsf y(x)-\mathsf y(x^\flat))=-2\kappa\cos x\ge\kappa$, so the quotient is at most $e^{C-\frac{3\kappa}4\sqrt{r_0}}\le\frac12$, also for the complex $\tau$ used in Cauchy's estimate. So $q=F/u$ on $\mathsf S$, $q(t,x)=q(t,\pi-x)$ on $\pi-\mathsf S$, $q=0$ elsewhere is smooth and satisfies the estimates of VI.2, VII.2 with the same proof, and
$u_t=(b\partial_x)^2u+qu$. $u(t,0)=W(t_*-t,0)\ne0$ for $t<t_*$. $\square$

*Numerical check* (`code_A/check_scalar_equation.py`, $\theta=\frac34$, $\kappa=0.3$, 60 digits): relative residual of the equation at ten points, among them points of $\mathsf S$ and $\pi-\mathsf S$ with $|qu|$ up to $1.1\,|(b\partial_x)^2u|$: at most $10^{-31}$; $\max_x|q|=1.3\cdot10^{-4},\ 1.4\cdot10^{-16},\ 2.2\cdot10^{-31}$ at $\tau=0.07,0.05,0.04$.

*Remark.* This settles item 4 of the list V.2 of `constructor_A2.md` (a single scalar equation with complex coefficients): backward uniqueness can fail there too.

## VIII.1 Addition (21 December 2026, 22:55 PT; not audited): $u$ has no zeros at all for $t<t_*$

> **Theorem 14.** In Theorem 13 one has $u(t,x)\ne0$ for all $x\in\mathbb T$ and $0\le t<t_*$, for every class $C\{M\}$ as in Theorem 12. So $q=\frac{u_t-(b\partial_x)^2u}u$ on the whole circle.

(For the elementary example with $\theta=\frac12$ this is the optional remark of `audit_explicit_example.md`; the function $u$ there is the same as here, because $\mathsf y(-x)=-\overline{\mathsf y(x)}$.)

*Step 1: (VII.2) without the additive constant.* With the notation of VII.1, (VII.4) reads $W(\tau,y)=\frac{r_0}{2\pi\mathrm i\sqrt{\mathsf N_0}}e^{r_0\tau_0-\Omega(r_0)+\mathsf N_0\mathsf V(\xi,z)}\mathsf J(\xi,z)$ with $1\le|\mathsf J|\le4$ for $|\xi|+|z|\le\varpi_0$ and $\mathsf N_0\ge\mathsf N_*$ (absolute constants). For fixed $\xi$, $\mathsf J$ is holomorphic in $z$, since
$W$ is entire in $y$ and $\mathsf V$ is holomorphic. So $\log|\mathsf J(\xi,\cdot)|$ is harmonic with values in $[0,\log4]$, its gradient is at most an absolute constant $C$ for $|\xi|,|z|\le\frac{\varpi_0}4$, and $\bigl|\log|\mathsf J(\xi,z)|-\log|\mathsf J(\xi,z')|\bigr|\le C|z-z'|=\frac C{\mathsf N_0}\sqrt{r_0}|y-y'|$. Hence for $0<\eta\le\frac{\varpi_0}4$,
$|\tau-\tau_0|\le\eta\mathsf N_0/r_0$, $|y|,|y'|\le\mathcal R$ and $r_0\ge r_*(n,\eta,\mathcal R)$
$$\Bigl|\log\frac{|W(\tau,y)|}{|W(\tau,y')|}+\sqrt{r_0}\operatorname{Im}(y-y')\Bigr|\le5\eta\sqrt{r_0}\,|y-y'| .$$
*Step 2.* For $\frac\pi2\le|x|\le\frac{5\pi}6$, $s=|x|-\frac\pi2$, $x^\flat\equiv\pi-x$: $\operatorname{Im}(\mathsf y(x)-\mathsf y(x^\flat))=2\kappa\sin s\ge\frac{4\kappa}\pi s$ and $|\mathsf y(x)-\mathsf y(x^\flat)|\le4s$. With $\eta\le\frac\kappa{80}$ this gives $|W(\tau,\mathsf y(x))|\le e^{-\kappa\sqrt{r_0}\,s}|W(\tau,\mathsf y(x^\flat))|$.
*Step 3.* $u=\zeta(x)W(\tau,\mathsf y(x))+\zeta(x^\flat)W(\tau,\mathsf y(x^\flat))$ and $u(t,\pi-x)=u(t,x)$, so let $|x|\ge\frac\pi2$; then $\zeta(x^\flat)=1$. If $|x|=\frac\pi2$, then $x^\flat=x$ and $u=2W\ne0$. If $\frac\pi2<|x|<\frac{5\pi}6$, the first term is smaller than the second in modulus. If $|x|\ge\frac{5\pi}6$, the first term is $0$. $\square$

*Numerical check* (`code_A/check_nonvanishing.py`, $dn=du/\log^2u$ discretized, contour through the critical point, $r_0=10^8,10^{10}$, $\kappa=0.9,0.3$): the left side of the estimate in Step 1 divided by $\sqrt{r_0}|y-y'|(|\xi|+\max|z|)$ is at most $0.28$; $\log\bigl|\frac{W(\mathsf y(x))}{W(\mathsf y(x^\flat))}\bigr|/(\sqrt{r_0}s)\le-1.47$ and $-0.47$, also for $s=10^{-4}$;
$|u|$ is at least $0.70$ times the larger of the two terms on the whole circle.

*End-to-end check for actual classes* (`code_A/check_general_class.py`; constants of the paper: $\eta=\frac\kappa{80}$, $c=\frac\kappa6$, $\Lambda(\varrho)=\sup\{\mu:\omega(\mu)\le\frac\kappa6\varrho\}$): for $\lambda_l=\min(\lambda_1l^{3/2},l\log^2(l+2))$ (nearly critical) and $\lambda_l=l^{3/2}$, $\kappa=0.9,0.3$, $r_0=10^8,10^{10}$, complex $\tau$ on the circle $|\tau-\tau_0|=\eta\mathsf N_0/r_0$:
$\mathsf N(r)\Lambda(\sqrt r)r^{-3/2}\ge15$ (needed: $\ge1$); $|\log|W(\tau,y')/W(\tau,y)||\le1.0$ for $|y'-y|\le r_0^{-1/2}$ (needed: $\le3$); $\log|W(\mathsf y(x))/W(\mathsf y(x^\flat))|/(\sqrt{r_0}s)\le-1.63\,\kappa$ (needed: $\le-\kappa$); $m!\,(\eta\mathsf N_0/r_0)^{-m}e^{-\frac\kappa6\sqrt{r_0}}\le(2e^{\kappa/6}/\eta)^mM_m$ for all $m\le4\cdot10^6$.

The statements that are not covered by `blind_statements_A.md` and `blind_statements_A2.md` are in `blind_statements_A3.md`.

