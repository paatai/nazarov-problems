# Constructor A — reflectionless product measures for $R^s$, $s\in(d-1,d)$ (P111-Q2 / N060)

Author line: Curated by Paata Ivanisvili. First pass, 2026-12-08. Every claim is tagged; "[proved]" means a complete
written proof is given here (audit and blind reconstruction pending). Definitions and notation: `NOTE.md` §2, §2.1.

## Summary

Throughout $d\ge2$, $s\in(d-1,d)$, $\beta=s-d+1\in(0,1)$, $k(t)=\operatorname{sign}(t)|t|^{-\beta}$,
$c_{d,s}=\pi^{(d-1)/2}\Gamma(\frac{\beta+1}2)/\Gamma(\frac{s+1}2)$, $m_{d-1}=\mathcal H^{d-1}|_{\mathbb R^{d-1}}$.

* **Theorem R (reduction)** [proved, §1]. $\mu=m_{d-1}\otimes\nu$ is non-atomic and diffuse for every locally finite
  $\nu$; it has restricted growth iff $\int(1+|t|)^{-1-\beta}d\nu<\infty$; then
  $\langle\mathcal R(f\mu),1\rangle_\mu=c_{d,s}\,\ell_\nu(F)\,e_d$ with $F=\int f(x',\cdot)\,dx'$. So $\mu$ is reflectionless
  iff $\nu$ is 1D-reflectionless for $k$.
* **Toolbox** [proved, §2]: truncated-field formula; pointwise criterion (with the needed off-diagonal integrability);
  for discrete $\nu$: reflectionless $\iff$ equilibrium equations $W_\nu(p)=\mathrm{const}$ on the atoms; weak limits.
* **Answer to (A)** [proved, §3.1]: $\sum_j(a\,\mathcal H^{d-1}|_{L+2jhv}+b\,\mathcal H^{d-1}|_{L+(2j+1)hv})$ is
  reflectionless for all $a,b\ge0$ (any $s\in(d-1,d)$). For $a\ne b$, $a,b>0$ it is not in the catalogue list (L_cat).
* **Theorem E2 (non-lattice periodic examples)** [proved, §3.2]. For $\delta\in(-\frac14,\frac12)$ let
  $A_1(\delta)=\sum_{n\ge0}[(3n+1+\delta)^{-\beta}-(3n+2-\delta)^{-\beta}]>0$,
  $A_2(\delta)=\sum_{n\ge0}[(3n+2+2\delta)^{-\beta}-(3n+1-2\delta)^{-\beta}]<0$ and $a/b=-A_2(\delta)/A_1(\delta)$. Then
  $$\mu_\delta=\sum_{m\in\mathbb Z}\Big(a\,\mathcal H^{d-1}|_{L+3mv}+b\,\mathcal H^{d-1}|_{L+(3m+1+\delta)v}+b\,\mathcal H^{d-1}|_{L+(3m-1-\delta)v}\Big)$$
  ($|v|=1$, $v\perp L$) is reflectionless for $R^s$; its planes are **not equally spaced** for $\delta\ne0$. Hence
  (L_cat) is false, even among periodic families of parallel hyperplanes.
* **Theorem E3 (large families)** [proved, §3.3]. For every $N\ge1$ the $N$-periodic reflectionless configurations near
  the lattice $\mathbb Z$ form a real-analytic manifold of dimension $N+1$; for $N\ge3$ it contains non-lattice points.
  So in the product case there is no finite list: discrete reflectionless measures form infinite-dimensional families.
* **Proposition 4.1 (rigidity)** [proved, §4]. If $\nu$ is finite, 1D-reflectionless and $\int|t|^{1-\beta}d\nu<\infty$
  (e.g. compact support), then $\nu=c\delta_p$. In $\mathbb R^d$: a reflectionless product measure in a slab is
  $c\mathcal H^{d-1}|_L$.
* **Proposition 5.1 (warning example)** [proved, §5]. $\nu=t_+^{\beta/2-1}dt$: the field $\int k(t-\tau)d\nu(\tau)$ is $0$
  for every $t>0$, but $\ell_\nu(g)=\Theta\,g(0)$ with $\Theta=\pi\cot(\frac{\pi\beta}2)B(\frac\beta2,1-\beta)>0$, so
  $\nu$ is **not** reflectionless. Same for the half-space measure $(x_d)_+^{(s-d-1)/2}dm_d$ in $\mathbb R^d$.
* **Mixed examples** [numerical, §6.2]. A 1-periodic measure made of slabs $[m-l,m+l]$ with an even density
  $\asymp\operatorname{dist}^{\beta/2}$ at the faces, alternating with atoms at $m+\frac12$, has field $\equiv0$ on its support. The
  residual is $10^{-15}$ to $10^{-6}$; there is an independent check, and the density is positive. If exact, it is
  reflectionless (this implication is [proved]). In $\mathbb R^d$ that means periodic slabs alternating with hyperplanes.
  The free-field identity behind the mechanism, $\int_{-1}^1k(x-v)(1-v^2)^{\beta/2}dv=\frac{\pi\beta}{\sin(\pi\beta/2)}x$, is proved
  (Lemma 6.4, using Getoor's formula).
  So even the natural corrected conjecture (Q'_prod) "$c\,m_1$ or discrete" (§6.4) is expected to be false.
* **Proposition 6.3** [proved]: a 1-periodic $\nu$ with (H1) whose field is constant Lebesgue-a.e. is $c\,m_1$.
* **Remaining gap** (§6.4): no finite list exists. The open structural statements are (M3) one-sided support $\Rightarrow$
  single atom; (M2) full support $\Rightarrow c\,m_1$ in general; (M1') every bounded gap has an atom at an endpoint (Lemma 6.1
  is the start); and a rigorous version of the mixed examples, which needs formula (P) for $j\ge1$ and a small-$l$
  perturbation.
* Numerics [numerical]: `code_A/check_3periodic.py`, `code_A/check_3periodic_convergence.py`, `code_A/check_halfline.py`,
  `code_A/slab_atom.py`, `code_A/slab_atom_check.py` (§7).

---------------------------------------------------------------------------------------------------------------

## 0. Conventions

$x=(x',t)\in\mathbb R^{d-1}\times\mathbb R$; $e_d=(0,\dots,0,1)$; $B'_n=\{x'\in\mathbb R^{d-1}:|x'|<n\}$; $|E|$ = Lebesgue
measure. $\mathcal H^{d-1}$ is normalised to agree with Lebesgue measure on hyperplanes (another normalisation multiplies
$\mu$ by a constant, which changes nothing). $\mu=m_{d-1}\otimes\nu$ means $\mu(A)=\iint\chi_A(x',t)\,dx'\,d\nu(t)$; after a rigid
motion this is $\int\mathcal H^{d-1}|_{L+tv}\,d\nu(t)$, so $\sum_jw_j\mathcal H^{d-1}|_{L+p_jv}$ corresponds to
$\nu=\sum_jw_j\delta_{p_j}$. Three elementary integrals ($u\ne0$, $z\in\mathbb R^{d-1}$):
$$\int_{\mathbb R^{d-1}}\frac{dz}{(|z|^2+u^2)^{s/2}}=C'_{d,s}|u|^{-\beta},\qquad
\int_{\mathbb R^{d-1}}\frac{(z,u)}{(|z|^2+u^2)^{(s+1)/2}}dz=c_{d,s}k(u)e_d,\qquad
\int_{|z|\ge r}\frac{dz}{|z|^s}=C_3r^{-\beta},$$
all finite because $s>d-1$ (substitute $z=|u|y$; the first $d-1$ components of the middle integral vanish by oddness,
the integrand being absolutely integrable); $c_{d,s}=\int(1+|y|^2)^{-(s+1)/2}dy=\pi^{(d-1)/2}\Gamma(\frac{\beta+1}2)/\Gamma(\frac{s+1}2)$
by the formula $\int_{\mathbb R^n}(1+|y|^2)^{-a}dy=\pi^{n/2}\Gamma(a-\frac n2)/\Gamma(a)$ with $n=d-1$, $a=\frac{s+1}2$.
Also $C_2:=\int_{|z|<1}|z|^{1-s}dz<\infty$ because $s-1<d-1$.

## 1. The reduction [proved]

### 1.1 Diffuseness and growth

**Lemma 1.0.** Let $\nu$ be a locally finite Borel measure on $\mathbb R$ (atoms allowed) and $\mu=m_{d-1}\otimes\nu$.
(i) $\mu$ is non-atomic, locally finite and diffuse. (ii) $\mu$ has restricted growth iff
$\int_{\mathbb R}(1+|t|)^{-1-\beta}d\nu(t)<\infty$.

*Proof.* (i) $\mu(\{x\})=m_{d-1}(\{x'\})\nu(\{t\})=0$; $\mu(B'_R\times[-R,R])=|B'_R|\nu([-R,R])<\infty$. If $K\subset
B'_R\times[-R,R]$ is compact, Tonelli and $(|z|^2+u^2)^{(1-s)/2}\le|z|^{1-s}$ ($1-s<0$) give
$\iint_{K\times K}|x-y|^{1-s}d\mu d\mu\le\nu([-R,R])^2\iint_{B'_R\times B'_R}|x'-y'|^{1-s}dx'dy'<\infty$ since $s-1<d-1$.
(The diagonal is $\mu\times\mu$-null because $\mu$ is non-atomic.)
(ii) $\int_{|x|\ge1}|x|^{-s-1}d\mu=\int h\,d\nu$ with $h(t)=\int_{|x'|^2+t^2\ge1}(|x'|^2+t^2)^{-(s+1)/2}dx'$. For
$|t|\ge1$, $h(t)=c_{d,s}|t|^{-1-\beta}$ (exponent $d-1-(s+1)=-(1+\beta)$). For $|t|<1$, on the domain of integration
$|x'|^2+t^2\ge\max(1,|x'|^2)$, so $0<c_1:=\int_{|x'|\ge1}(|x'|^2+1)^{-\frac{s+1}2}dx'\le h(t)\le\int\min(1,|x'|^{-s-1})dx'=:C_1<\infty$.
Hence $\int h\,d\nu$ is finite iff $\int_{|t|\ge1}|t|^{-1-\beta}d\nu<\infty$. $\square$

### 1.2 A localisation formula

**Lemma 1.1 ($\mathbb R^d$).** Let $\mu$ be diffuse with restricted growth, $f\in\operatorname{Lip}_0(\mathbb R^d)$, $\int f\,d\mu=0$,
and $U$ a bounded open set with $\operatorname{dist}(\operatorname{supp}f,\mathbb R^d\setminus U)=:\eta>0$. Then
$$\langle\mathcal R(f\mu),1\rangle_\mu=\tfrac12\iint_{U\times U}K(x-y)[f(y)-f(x)]\,d\mu(x)d\mu(y)+\int_{\mathbb R^d\setminus U}\mathcal R(f\mu)\,d\mu,$$
both terms being absolutely convergent.

*Proof.* First term: $|K(x-y)||f(y)-f(x)|\le\operatorname{Lip}(f)|x-y|^{1-s}$ and $\overline U$ is compact. Second term: fix
$y_0\in\operatorname{supp}f$, $D=\operatorname{diam}\operatorname{supp}f$. For $x\notin U$, $\mathcal R(f\mu)(x)=\int[K(x-y)-K(x-y_0)]f(y)d\mu(y)$
(mean zero). If $|x-y_0|\ge2D$ the mean value theorem and $|\nabla K(z)|\le(s+2)|z|^{-s-1}$ give
$|\mathcal R(f\mu)(x)|\le(s+2)2^{s+1}D\|f\|_{L^1(\mu)}|x-y_0|^{-s-1}$; otherwise $|\mathcal R(f\mu)(x)|\le\eta^{-s}\|f\|_{L^1(\mu)}$.
So $|\mathcal R(f\mu)|\le C(1+|x|)^{-s-1}$ on $\mathbb R^d\setminus U$, which is $\mu$-integrable there (restricted growth,
local finiteness). Choose $\psi\in\operatorname{Lip}_0(\mathbb R^d)$, $\psi\equiv1$ on $U$ (e.g. $\psi=\max(0,1-\operatorname{dist}(\cdot,U))$).
Split $\mathbb R^d\times\mathbb R^d$ into $U\times U$, $U^c\times U$, $U\times U^c$, $U^c\times U^c$. On $U\times U$,
$H_{f,\psi}=\frac12[f(y)-f(x)]$; on $U^c\times U^c$, $H_{f,\psi}=0$; on $U^c\times U$ (first variable $x$),
$H_{f,\psi}=\frac12f(y)\psi(x)$; on $U\times U^c$, $H_{f,\psi}=-\frac12\psi(y)f(x)$. On the last two pieces
$|x-y|\ge\eta$ wherever $H\ne0$, so the integrals converge absolutely, and renaming $(x,y)\to(y,x)$ in the last one
($K$ odd) gives
$$\langle\mathcal R(f\mu),\psi\rangle_\mu=\tfrac12\iint_{U\times U}K(x-y)[f(y)-f(x)]+\int_{U^c}\psi\,\mathcal R(f\mu)\,d\mu.$$
Adding $\int\mathcal R(f\mu)(1-\psi)d\mu=\int_{U^c}\mathcal R(f\mu)(1-\psi)d\mu$ gives the claim. $\square$

**Lemma 1.1' (1D).** Let $\nu$ have 1D restricted growth, $g\in\operatorname{Lip}_0(\mathbb R)$, $\int g\,d\nu=0$, $J$ a bounded
open set with $\operatorname{dist}(\operatorname{supp}g,\mathbb R\setminus J)>0$. Then
$$\ell_\nu(g)=\tfrac12\iint_{J\times J,\ t\ne\tau}k(t-\tau)[g(\tau)-g(t)]\,d\nu(t)d\nu(\tau)+\int_{\mathbb R\setminus J}k(g\nu)\,d\nu .$$
*Proof.* Identical (with $|k(t-\tau)||g(\tau)-g(t)|\le\operatorname{Lip}(g)|t-\tau|^{1-\beta}$, bounded on $J\times J$, and
$|k(g\nu)(t)|\le C(1+|t|)^{-1-\beta}$ off $J$, from $|k'(z)|=\beta|z|^{-1-\beta}$). The diagonal is excluded throughout;
on $J^c\times J$ and $J\times J^c$ it is not met. $\square$

(Both lemmas also show that $\ell_\nu(g)$ and $\langle\mathcal R(f\mu),1\rangle_\mu$ do not depend on $\psi$.)

### 1.3 The pairing formula

**Proposition 1.2.** Let $\nu$ have 1D restricted growth, $\mu=m_{d-1}\otimes\nu$, $f\in\operatorname{Lip}_0(\mathbb R^d)$ with
$\int f\,d\mu=0$, and $F(t)=\int_{\mathbb R^{d-1}}f(x',t)dx'$. Then $F\in\operatorname{Lip}_0(\mathbb R)$, $\int F\,d\nu=0$ and
$$\langle\mathcal R(f\mu),1\rangle_\mu=c_{d,s}\,\ell_\nu(F)\,e_d .$$

*Proof.* Let $\operatorname{supp}f\subset\overline{B'_{n_0}}\times[-T_0,T_0]$, $P=\overline{B'_{n_0}}$, $L=\operatorname{Lip}(f)$. Then
$|F(t)-F(t')|\le L|P||t-t'|$, $\operatorname{supp}F\subset[-T_0,T_0]$, $\int Fd\nu=\int fd\mu=0$. Put $J=(-T_0-1,T_0+1)$ and
$U_n=B'_n\times J$ ($n\ge n_0+2$); $\operatorname{dist}(\operatorname{supp}f,U_n^c)\ge1$. By Lemma 1.1, for every such $n$,
$$\langle\mathcal R(f\mu),1\rangle_\mu=I_n+T_n,\quad I_n=\tfrac12\iint_{U_n\times U_n}K(x-y)[f(y)-f(x)]d\mu d\mu,\quad T_n=\int_{U_n^c}\mathcal R(f\mu)d\mu .$$

*Tail.* $U_n^c\subset U_{n_0+2}^c$, $\mathcal R(f\mu)\in L^1(U_{n_0+2}^c,\mu)$, and $\chi_{U_n^c}\to\chi_{\mathbb R^{d-1}\times J^c}$
pointwise, so $T_n\to\int_{\mathbb R^{d-1}\times J^c}\mathcal R(f\mu)d\mu$. For $t\notin J$ (so $|t-\tau|\ge1$ when
$\tau\in[-T_0,T_0]$), $\iiint|K(x'-y',t-\tau)||f(y',\tau)|dx'dy'd\nu(\tau)\le C'_{d,s}\|f\|_{L^1(\mu)}<\infty$, hence by
Fubini $\int_{\mathbb R^{d-1}}\mathcal R(f\mu)(x',t)dx'=\iint c_{d,s}k(t-\tau)e_df(y',\tau)dy'd\nu(\tau)=c_{d,s}k(F\nu)(t)e_d$,
and (Fubini again, $\mathcal R(f\mu)\in L^1(\mathbb R^{d-1}\times J^c,\mu)$)
$$\lim_nT_n=c_{d,s}\,e_d\int_{\mathbb R\setminus J}k(F\nu)\,d\nu .$$

*Local part.* By Fubini (absolute convergence), $I_n=\frac12\iint_{J\times J}\Phi_n(t,\tau)d\nu(t)d\nu(\tau)$ with
$$\Phi_n(t,\tau)=\int_{B'_n}\!\int_{B'_n}K(x'-y',t-\tau)\,[f(y',\tau)-f(x',t)]\,dx'dy' .$$
*Uniform bound.* The integrand vanishes unless $x'\in P$ or $y'\in P$. Where $|x'-y'|<1$ both lie in $P_1=B'_{n_0+1}$ and,
with $z=x'-y'$, $u=t-\tau$: $|K||f(y',\tau)-f(x',t)|\le L(|z|+|u|)(|z|^2+u^2)^{-s/2}\le\sqrt2L|z|^{1-s}$. Where $|x'-y'|\ge1$:
$\le|z|^{-s}(|f(y',\tau)|+|f(x',t)|)$. Hence, for all $n,t,\tau$,
$|\Phi_n(t,\tau)|\le C_f:=\sqrt2L|P_1|C_2+2\|f\|_\infty|P|C_3$.
*Limit off the diagonal ($u=t-\tau\ne0$).* $K(\cdot,u)\in L^1(\mathbb R^{d-1})$, so we may split
$\Phi_n=\int_Pf(y',\tau)[\int_{B'_n}K(x'-y',u)dx']dy'-\int_Pf(x',t)[\int_{B'_n}K(x'-y',u)dy']dx'$. For $x',y'\in P$ the
inner integrals differ from $\int_{\mathbb R^{d-1}}K(z,u)dz=c_{d,s}k(u)e_d$ by at most $\int_{|z|\ge n-n_0}|z|^{-s}dz=C_3(n-n_0)^{-\beta}$.
Hence $\Phi_n(t,\tau)\to c_{d,s}k(t-\tau)[F(\tau)-F(t)]e_d$.
*Limit on the diagonal.* $K(z,0)=(z,0)|z|^{-s-1}$. By dominated convergence (majorant $\sqrt2L|z|^{1-s}\chi_{P_1\times P_1}$
near $z=0$), $\Phi_n(t,t)=\lim_{\varepsilon\to0}\Phi^\varepsilon_n(t)$, where $\Phi_n^\varepsilon$ is the same integral over
$|x'-y'|>\varepsilon$. For fixed $\varepsilon$ the two pieces converge absolutely and, renaming variables in the second
($K(\cdot,0)$ odd), $\Phi_n^\varepsilon(t)=2\int_Pf(y',t)\big[\int_{x'\in B'_n,|x'-y'|>\varepsilon}K(x'-y',0)dx'\big]dy'$. For $y'\in P$
and $\varepsilon<n-n_0$ the shell $\{\varepsilon<|x'-y'|<n-n_0\}\subset B'_n$ contributes $0$ (oddness) and the rest lies in
$\{|x'-y'|\ge n-n_0\}$; so $|\Phi_n^\varepsilon(t)|\le2\|f(\cdot,t)\|_{L^1}C_3(n-n_0)^{-\beta}$ uniformly in $\varepsilon$, and
$\Phi_n(t,t)\to0$.
By dominated convergence on $J\times J$ ($|\Phi_n|\le C_f$, $\nu\times\nu(J\times J)<\infty$):
$$\lim_nI_n=c_{d,s}\,e_d\cdot\tfrac12\iint_{J\times J,\,t\ne\tau}k(t-\tau)[F(\tau)-F(t)]\,d\nu(t)d\nu(\tau).$$
*Conclusion.* $\langle\mathcal R(f\mu),1\rangle_\mu=\lim_n(I_n+T_n)=c_{d,s}e_d\,\ell_\nu(F)$ by Lemma 1.1' (with this $J$;
$\operatorname{dist}(\operatorname{supp}F,J^c)\ge1$). $\square$

**Theorem R.** With $\nu,\mu$ as in Lemma 1.0 and $\nu$ of 1D restricted growth: $\mu$ is reflectionless for $R^s$ iff $\nu$
is 1D-reflectionless for $k$.

*Proof.* ($\Leftarrow$) Proposition 1.2. ($\Rightarrow$) Given $G\in\operatorname{Lip}_0(\mathbb R)$ with $\int Gd\nu=0$, take
$f=a\otimes G$ with $a\in\operatorname{Lip}_0(\mathbb R^{d-1})$, $\int a=1$; then $F=G$, $\int fd\mu=0$ and
$0=c_{d,s}\ell_\nu(G)e_d$, $c_{d,s}>0$. $\square$

*Remarks.* (1) The horizontal components of $\langle\mathcal R(f\mu),1\rangle_\mu$ vanish for every admissible $f$; this
is where $s>d-1$ (integrability of $K(\cdot,u)$ on $\mathbb R^{d-1}$) is used. (2) A locally finite $\mu$ invariant under
all translations parallel to $L=\mathbb R^{d-1}$ is of the form $m_{d-1}\otimes\nu$: for bounded Borel $B\subset\mathbb R$,
$A\mapsto\mu(A\times B)$ is a translation-invariant Radon measure on $\mathbb R^{d-1}$, hence $\nu(B)m_{d-1}$.

## 2. One-dimensional toolbox [proved]

Standing assumption: $\nu$ locally finite on $\mathbb R$ with 1D restricted growth $\int(1+|t|)^{-1-\beta}d\nu<\infty$.

### 2.1 The regularised field and field differences

Call $t$ *admissible* if $\int_{0<|\tau-t|<1}|t-\tau|^{-\beta}d\nu(\tau)<\infty$. For admissible $t$ put
$$W_\nu(t):=\int_{\tau\ne t}\big[k(t-\tau)-k(-\tau)\chi_{|\tau|>1}\big]d\nu(\tau)-\nu(\{t\})\,k(-t)\chi_{|t|>1}.$$
The integral converges absolutely: near $t$ by admissibility; on bounded sets the remaining terms are bounded; for
$|\tau|\ge2|t|+2$ the mean value theorem gives $|k(t-\tau)-k(-\tau)|\le\beta|t|(|\tau|/2)^{-1-\beta}$, integrable by restricted
growth. For $R>1$, $J=(-R,R)$ and admissible $t\in J$ put
$$W^{(J)}(t):=\int_{J\setminus\{t\}}k(t-\tau)d\nu(\tau)+\int_{J^c}[k(t-\tau)-k(-\tau)]d\nu(\tau).$$
**Lemma 2.0.** $W^{(J)}(t)=W_\nu(t)+C_J$ with $C_J=\int_{J\cap\{|\tau|>1\}}k(-\tau)d\nu(\tau)$ (independent of $t$). Hence for
admissible $p\ne q$,
$$\Delta(p,q):=W_\nu(p)-W_\nu(q)=\int_{\tau\notin\{p,q\}}[k(p-\tau)-k(q-\tau)]d\nu(\tau)+\nu(\{q\})k(p-q)-\nu(\{p\})k(q-p).$$
*Proof.* Split the integral defining $W_\nu(t)$ into $J\setminus\{t\}$ and $J^c$ (on $J^c$, $|\tau|\ge R>1$); the terms
$-\int_{J\setminus\{t\},|\tau|>1}k(-\tau)d\nu-\nu(\{t\})k(-t)\chi_{|t|>1}$ add up to $-C_J$ (finite, $|k(-\tau)|\le1$ there). The
formula for $\Delta$ follows by subtracting (all integrals absolutely convergent). $\square$

(Without the atom term $-\nu(\{t\})k(-t)\chi_{|t|>1}$ the function would differ from $W^{(J)}$ by a $t$-dependent amount at
atoms; this is why it is included.)

### 2.2 Truncated-field formula

**Lemma 2.1.** Let $g\in\operatorname{Lip}_0$, $\int g\,d\nu=0$, $R>1$ with $\operatorname{supp}g\subset(-R+1,R-1)$, $J=(-R,R)$. For
$0<\varepsilon<1$, $t\in J$, let $W^{(J)}_\varepsilon(t):=\int_{\tau\in J,|t-\tau|>\varepsilon}k(t-\tau)d\nu(\tau)+\int_{J^c}[k(t-\tau)-k(-\tau)]d\nu(\tau)$.
Then $\ell_\nu(g)=-\lim_{\varepsilon\to0}\int g\,W^{(J)}_\varepsilon\,d\nu$.

*Proof.* By Lemma 1.1', $\ell_\nu(g)=I_J+\int_{J^c}k(g\nu)d\nu$, and by dominated convergence (majorant
$\operatorname{Lip}(g)|t-\tau|^{1-\beta}$ on $J\times J$) $I_J=\lim_\varepsilon I_J^\varepsilon$, $I^\varepsilon_J$ the same integral over
$|t-\tau|>\varepsilon$. For fixed $\varepsilon$ the two halves converge absolutely and the swap $t\leftrightarrow\tau$ gives
$I_J^\varepsilon=-\int_Jg(t)\int_{J,|t-\tau|>\varepsilon}k(t-\tau)d\nu(\tau)d\nu(t)$. For $t\in\operatorname{supp}g$ and $\tau\in J^c$,
$|k(t-\tau)-k(-\tau)|\le C_R|\tau|^{-1-\beta}$, so Fubini and $\int g\,d\nu=0$ give
$-\int g(t)\int_{J^c}[k(t-\tau)-k(-\tau)]d\nu(\tau)d\nu(t)=-\int_{J^c}\int g(t)k(t-\tau)d\nu(t)d\nu(\tau)=\int_{J^c}k(g\nu)d\nu$.
Adding: $-\int gW^{(J)}_\varepsilon d\nu=I^\varepsilon_J+\int_{J^c}k(g\nu)d\nu\to\ell_\nu(g)$. $\square$

### 2.3 Pointwise criterion

**Lemma 2.2.** Assume **(H1)**: $\iint_{I\times I,\,t\ne\tau}|t-\tau|^{-\beta}d\nu(t)d\nu(\tau)<\infty$ for every bounded interval $I$.
Then $\nu$-a.e. $t$ is admissible, $W_\nu\in L^1_{\rm loc}(\nu)$, and $\ell_\nu(g)=-\int gW_\nu\,d\nu$ for every
$g\in\operatorname{Lip}_0$ with $\int g\,d\nu=0$. Consequently $\nu$ is 1D-reflectionless iff $W_\nu$ is $\nu$-a.e. constant.

*Proof.* Tonelli and (H1) give $\int_{I\setminus\{t\}}|t-\tau|^{-\beta}d\nu(\tau)<\infty$ for $\nu$-a.e. $t\in I$. With $J$ as in
Lemma 2.1, for admissible $t\in\operatorname{supp}g$: $W^{(J)}_\varepsilon(t)\to W^{(J)}(t)$ and
$|W^{(J)}_\varepsilon(t)|\le\int_{J\setminus\{t\}}|k(t-\tau)|d\nu(\tau)+C$, a $|g|\nu$-integrable majorant by (H1). Dominated
convergence and Lemma 2.0: $\ell_\nu(g)=-\int gW^{(J)}d\nu=-\int g(W_\nu+C_J)d\nu=-\int gW_\nu d\nu$. The same majorant shows
$W_\nu\in L^1_{\rm loc}(\nu)$. If $W_\nu=c$ $\nu$-a.e., $\ell_\nu(g)=-c\int g=0$. Conversely, if $\nu\ne0$ is reflectionless,
take $e\in\operatorname{Lip}_0$ with $\int e\,d\nu=1$, $c=\int eW_\nu d\nu$; for $h\in\operatorname{Lip}_0$ apply the identity to
$h-(\int h\,d\nu)e$ to get $\int h(W_\nu-c)d\nu=0$; the signed Radon measure $(W_\nu-c)\nu$ annihilates $\operatorname{Lip}_0$,
hence $C_c$, hence vanishes. $\square$

**Corollary 2.3 (discrete measures).** Let $\nu=\sum_{p\in S}w_p\delta_p$, $S$ locally finite, $w_p>0$, with 1D restricted
growth. Then (H1) holds (finitely many pairs of distinct atoms in each $I\times I$), every point of $S$ is admissible, and
$\nu$ is reflectionless iff $\Delta(p,q)=0$ for all $p,q\in S$ (the **equilibrium equations**).

**Lemma 2.4 (symmetric sums).** If moreover $M_1:=\sup_x\nu([x,x+1])<\infty$, put $S_R(q)=\sum_{p\in S,\,0<|p-q|\le R}w_pk(q-p)$.
Then $\Delta(p,q)=\lim_{R\to\infty}[S_R(p)-S_R(q)]$ for $p,q\in S$.

*Proof.* $\Delta(p,q)=\sum_ra_r$ (absolutely convergent), $a_r=w_r[k(p-r)-k(q-r)]$ for $r\notin\{p,q\}$, $a_q=w_qk(p-q)$,
$a_p=-w_pk(q-p)$. So $\Delta(p,q)=\lim_R\sum_{|r-p|\le R}a_r=\lim_R\big[S_R(p)-\sum_{|r-p|\le R,r\ne q}w_rk(q-r)\big]$, and the last
sum differs from $S_R(q)$ by at most $\sum_{r\in[p-R,p+R]\triangle[q-R,q+R]}w_r|k(q-r)|\le2(|p-q|+1)M_1(R-|p-q|)^{-\beta}\to0$. $\square$

### 2.4 Weak limits

**Lemma 2.5.** Let $\nu_n\to\nu$ vaguely, with $\lim_{T\to\infty}\sup_n\int_{|t|>T}|t|^{-1-\beta}d\nu_n=0$. If all $\nu_n$ are
1D-reflectionless, so is $\nu$.

*Proof.* Assume $\nu\ne0$. Vague convergence gives $\sup_n\nu_n(I)<\infty$ for bounded $I$, and $\nu$ inherits restricted
growth. Fix $g\in\operatorname{Lip}_0$ with $\int gd\nu=0$, $e\in\operatorname{Lip}_0$, $e\ge0$, $\int ed\nu=1$, and put
$g_n=g-c_ne$, $c_n=\int gd\nu_n/\int ed\nu_n\to0$ (for large $n$). Fix $\psi\in\operatorname{Lip}_0$, $\psi\equiv1$ near
$\operatorname{supp}g\cup\operatorname{supp}e$. Then $0=\ell_{\nu_n}(g_n)=B_{\nu_n}(g_n,\psi)+\int k(g_n\nu_n)(1-\psi)d\nu_n$.
(a) $B_{\nu_n}(g_n,\psi)=\iint\Phi_nd\nu_nd\nu_n$, where $\Phi_n=k(t-\tau)H_{g_n,\psi}$, extended by $0$ on the diagonal, is
**continuous** on $\mathbb R^2$ (it is $O(|t-\tau|^{1-\beta})$), supported in a fixed compact set, and $\Phi_n\to\Phi$
uniformly. Since $\nu_n\times\nu_n\to\nu\times\nu$ vaguely (Stone–Weierstrass on products plus uniform mass bounds),
$B_{\nu_n}(g_n,\psi)\to B_\nu(g,\psi)$. (In $\mathbb R^d$ this step needs uniform diffuseness; in 1D it is free because
$1-\beta>0$.) (b) On $\operatorname{supp}(1-\psi)$ the functions $k(g_n\nu_n)$ are continuous, converge locally uniformly
to $k(g\nu)$, and are bounded by $C(1+|t|)^{-1-\beta}$ uniformly in $n$; with the uniform tail bound and vague
convergence on $\{|t|\le T\}$ this gives $\int k(g_n\nu_n)(1-\psi)d\nu_n\to\int k(g\nu)(1-\psi)d\nu$. So $\ell_\nu(g)=0$. $\square$

## 3. Examples

### 3.1 Lebesgue measure, single atoms, two-weight lattices [proved]

**Proposition 3.1.** The following are 1D-reflectionless: (a) $c\,m_1$; (b) $c\delta_p$; (c) $\sum_{j\in\mathbb Z}w_j\delta_{p+jh}$
with $h>0$, $w_j\ge0$, $w_{j+2}=w_j$; more generally (c') every discrete $\nu$ with locally finite support and bounded local
mass that is symmetric about each of its atoms.

*Proof.* (a) (H1) holds. $\int_{-R}^Rk(-\tau)\chi_{|\tau|>1}d\tau=0$, so $W(t)=c\lim_R\int_{t-R}^{t+R}k(u)du$, and for $R>|t|$,
$|\int_{t-R}^{t+R}k|=\int_{R-|t|}^{R+|t|}u^{-\beta}du\le2|t|(R-|t|)^{-\beta}\to0$. So $W\equiv0$; Lemma 2.2. (b) One atom: the
equilibrium equations are void (Corollary 2.3). (c') Symmetry about $q$ gives $S_R(q)=0$ for every $R$ ($k$ odd), so
$\Delta\equiv0$ by Lemma 2.4. (c) is symmetric about each atom: the atom $p+mh$ sees weights $w_{m-n}=w_{m+n}$ at distance
$nh$ on both sides. $\square$

**Corollary 3.2 (answer to (A)).** For every $d\ge2$, $s\in(d-1,d)$, hyperplane $L$, unit normal $v$, $h>0$ and $a,b\ge0$,
$$\mu_{a,b}=\sum_{j\in\mathbb Z}\Big(a\,\mathcal H^{d-1}|_{L+2jhv}+b\,\mathcal H^{d-1}|_{L+(2j+1)hv}\Big)$$
is diffuse, has restricted growth and is reflectionless for $R^s$ (Theorem R + Proposition 3.1(c)). The same holds for
$c\,m_d$ and $c\,\mathcal H^{d-1}|_L$, which reproves the examples of [JNRT, §5]. For $a\ne b$, $a,b>0$, $\mu_{a,b}$ is not
in (L_cat): its support is the union of the planes $L+jhv$; a measure in (L_cat) with this support must be
$c\sum_j\mathcal H^{d-1}|_{L+jhv}$ (supports of $m_d$ and of a single plane are different), whose weights are equal.

### 3.2 An explicit non-lattice periodic family [proved]

**Theorem 3.3 (E2).** Let $\beta\in(0,1)$ and $\delta\in(-\frac14,\frac12)$. Define
$$A_1(\delta)=\sum_{n\ge0}\big[(3n+1+\delta)^{-\beta}-(3n+2-\delta)^{-\beta}\big],\qquad
A_2(\delta)=\sum_{n\ge0}\big[(3n+2+2\delta)^{-\beta}-(3n+1-2\delta)^{-\beta}\big].$$
Then $A_1(\delta)>0>A_2(\delta)$, and with $a=-A_2(\delta)$, $b=A_1(\delta)$ the measure
$$\nu_\delta=\sum_{m\in\mathbb Z}\big(a\,\delta_{3m}+b\,\delta_{3m+1+\delta}+b\,\delta_{3m-1-\delta}\big)$$
is 1D-reflectionless. Its consecutive gaps are $1+\delta,\,1-2\delta,\,1+\delta$ (period 3), so for $\delta\ne0$ the support
is not an arithmetic progression. Consequently $\mu_\delta=m_{d-1}\otimes\nu_\delta$ (the measure displayed in the Summary)
is a reflectionless measure for $R^s$, $s=d-1+\beta$, made of parallel hyperplanes that are **not equally spaced**.

*Proof.* Signs: for $\delta<\frac12$, $1+\delta<2-\delta$, so every term of $A_1$ is positive; for $\delta>-\frac14$,
$2+2\delta>1-2\delta>0$, so every term of $A_2$ is negative; both series converge (terms $O(n^{-1-\beta})$). The points
$\dots<-1-\delta<0<1+\delta<2-\delta<3<\dots$ are distinct, $\nu_\delta$ is 3-periodic, so Corollary 2.3 and Lemma 2.4 apply.
The configuration is symmetric about $0$ (and about every $3m$), so $S_R(3m)=0$ for all $R$; it is also symmetric about
$\frac32$, so $S_R(3-q)=-S_R(q)$, and by periodicity all equilibrium equations reduce to $\lim_RS_R(1+\delta)=0$. Seen from
$q=1+\delta$: the atoms $3m+1+\delta$, $m\ne0$, cancel in pairs ($\pm3m$); the $a$-atoms lie at distances $3n+1+\delta$ to the
left and $3n+2-\delta$ to the right ($n\ge0$); the atoms $3m-1-\delta$ lie at distances $3n+2+2\delta$ to the left and
$3n+1-2\delta$ to the right. Pairing the $n$-th left and right atoms of each kind (the window $|p-q|\le R$ leaves at most two
unpaired terms per kind, each $O(R^{-\beta})$) gives $\lim_RS_R(1+\delta)=aA_1(\delta)+bA_2(\delta)=0$. $\square$

*Remarks.* (1) $\delta=0$: $A_2(0)=-A_1(0)$, $a=b$, the lattice $\mathbb Z$. As $\delta\to\frac12$, $b/a\to0$ and the limit is
$3\mathbb Z$; as $\delta\to-\frac14$, $a/b\to0$ and the limit is $\frac32\mathbb Z+\frac34$ (consistent with Lemma 2.5).
(2) Hurwitz form: $A_1=3^{-\beta}[\zeta(\beta,\frac{1+\delta}3)-\zeta(\beta,\frac{2-\delta}3)]$,
$A_2=3^{-\beta}[\zeta(\beta,\frac{2+2\delta}3)-\zeta(\beta,\frac{1-2\delta}3)]$ (differences of Hurwitz zeta values are given by
the convergent series for $\operatorname{Re}\beta>0$). Sample ratios [numerical, `code_A/check_3periodic_convergence.py`]:
$a/b=4.5525063675$ ($\beta=0.3,\delta=0.25$), $0.4748488115$ ($\beta=0.5,\delta=-0.1$), $29.9105889815$ ($\beta=0.7,\delta=0.4$);
for these, $M^\beta\cdot[W_M(1+\delta)-W_M(0)]$ with window $M$ is constant to 4 digits (pure $O(M^{-\beta})$ truncation error),
while multiplying $a/b$ by $1.3$ leaves a nonzero limit.

### 3.3 Periodic configurations form large families [proved]

Fix $N\ge1$. For $x=(x_0,\dots,x_{N-1})\in(-\frac14,\frac14)^N$ and $y\in(-\frac12,\frac12)^N$ (indices mod $N$) put
$p_i=i+x_{i\bmod N}$, $w_i=1+y_{i\bmod N}$ ($i\in\mathbb Z$) and $\nu_{x,y}=\sum_iw_i\delta_{p_i}$. Since $p_{i+1}-p_i>\frac12$, the
support is locally finite with bounded local mass, and $\nu_{x,y}$ is $N$-periodic.

**Theorem 3.4 (E3).** The set $Z=\{(x,y):\nu_{x,y}\text{ is reflectionless}\}$ is, near $(0,0)$, a real-analytic submanifold
of $\mathbb R^{2N}$ of dimension $N+1$. The configurations in $Z$ whose support is an arithmetic progression form a linear
subspace of dimension $\le3$ (2 if $N$ is odd). Hence for $N\ge3$, arbitrarily close to the lattice $\mathbb Z$ there are
reflectionless $N$-periodic configurations of hyperplanes that are not equally spaced, depending on $N+1$ real
parameters ($N-2$ or $N-1$ of them beyond translation, scaling and the two-weight lattices). For $N=2$, $Z$ coincides near
$(0,0)$ with the two-weight lattices.

*Proof.* *Equations.* By periodicity $\Delta(p_i+N,p_i)=\lim_R[S_R(p_i+N)-S_R(p_i)]=0$ (Lemma 2.4) and $\Delta$ is
translation-covariant, so $\nu_{x,y}$ is reflectionless iff $G_j(x,y):=\Delta(p_j,p_0)=0$, $j=1,\dots,N-1$.
*Analyticity.* $G_j=\sum_{i\notin\{0,j\}}w_i[k(p_j-p_i)-k(p_0-p_i)]+w_0k(p_j-p_0)-w_jk(p_0-p_j)$. Each term extends holomorphically
to a complex neighbourhood (principal branch of $z^{-\beta}$ on $\operatorname{Re}z>0$, applied to $\pm(p_j-p_i)$), and for
$|i|>N+2$ the term is bounded by $C|i|^{-1-\beta}$ uniformly there (mean value inequality for $z^{-\beta}$). So $G$ is
real-analytic.
*Derivative in $x$ at $(0,0)$.* Termwise differentiation is justified (the differentiated terms are $O(|i|^{-1-\beta})$),
and gives $\partial_{x_l}G_j=(T)_{jl}-(T)_{0l}$, where, for $\xi\in\mathbb R^N$,
$$(T\xi)_j=\sum_{n\ne0}k'(n)\,(\xi_j-\xi_{j-n}),\qquad k'(n)=-\beta|n|^{-1-\beta}.$$
$T$ is a symmetric circulant ($k'$ even); $Te_m=-A(\theta_m)e_m$ for $e_m=(e^{ij\theta_m})_j$, $\theta_m=2\pi m/N$, with
$A(\theta)=2\beta\sum_{n\ge1}n^{-1-\beta}(1-\cos n\theta)>0$ for $\theta\notin2\pi\mathbb Z$. So $\ker T=\mathbb R(1,\dots,1)$ and
$\operatorname{ran}T=\{\zeta:\sum\zeta_j=0\}$. Given $\eta\in\mathbb R^{N-1}$, let $\zeta_0=c$, $\zeta_j=\eta_j+c$ with
$c=-\frac1N\sum_j\eta_j$; then $\zeta=T\xi$ for some $\xi$ and $D_xG(0,0)\xi=\eta$. So $D_xG(0,0)$ is onto $\mathbb R^{N-1}$, and the
real-analytic implicit function theorem gives a manifold of dimension $2N-(N-1)=N+1$.
*Lattice-type solutions.* The support $\{p_i\}$ (ordered) is an arithmetic progression iff $x_{j+1}-x_j$ is the same for
all $j$ (cyclically); these differences sum to $0$, so iff $x$ is constant. For $x\equiv c$ the configuration is a translate
of $\mathbb Z$ with $N$-periodic weights, and by Lemma 2.4, $\lim_RS_R(j)=\sum_{n\ge1}(w_{j-n}-w_{j+n})n^{-\beta}
=-2i\sum_m\hat w(m)e^{ij\theta_m}S(\theta_m)$, where $\hat w(m)=\frac1N\sum_jw_je^{-ij\theta_m}$ and
$S(\theta)=\sum_{n\ge1}n^{-\beta}\sin n\theta$. This is independent of $j$ iff $\hat w(m)S(\theta_m)=0$ for all $m\not\equiv0$.
By Lemma 3.5, $S(\theta_m)\ne0$ unless $\theta_m\in\{0,\pi\}$; so $w_j=A+B(-1)^j$ ($B=0$ if $N$ is odd). The lattice-type part
of $Z$ is therefore contained in $\{x\text{ const},\ w\in\operatorname{span}(1,(-1)^j)\}$, of dimension $\le3$; a manifold of
dimension $N+1\ge4$ cannot lie in it. For $N=2$ that subspace has dimension $3=N+1$ and consists of reflectionless
configurations (Proposition 3.1(c)), so it is $Z$ near $(0,0)$. $\square$

**Lemma 3.5.** For $\beta\in(0,1)$ and $\theta\in(0,\pi)$,
$$S(\theta)=\sum_{n\ge1}\frac{\sin n\theta}{n^\beta}=\frac{\sin\theta}{\Gamma(\beta)}\int_0^\infty\frac{u^{\beta-1}e^{-u}\,du}{1-2e^{-u}\cos\theta+e^{-2u}}>0,$$
and $S(2\pi-\theta)=-S(\theta)$, $S(\pi)=0$.

*Proof.* The series converges (Dirichlet), so by Abel's theorem $S(\theta)=\lim_{\varepsilon\to0}\sum_nn^{-\beta}e^{-n\varepsilon}\sin n\theta$.
With $n^{-\beta}=\Gamma(\beta)^{-1}\int_0^\infty u^{\beta-1}e^{-nu}du$ and Fubini (absolute convergence for $\varepsilon>0$),
$\sum_nn^{-\beta}e^{-n\varepsilon}\sin n\theta=\Gamma(\beta)^{-1}\int_0^\infty u^{\beta-1}\operatorname{Im}\frac{q e^{i\theta}}{1-qe^{i\theta}}du$
with $q=e^{-u-\varepsilon}$, and $\operatorname{Im}\frac{qe^{i\theta}}{1-qe^{i\theta}}=\frac{q\sin\theta}{1-2q\cos\theta+q^2}$. The
denominator is $(q-\cos\theta)^2+\sin^2\theta\ge\sin^2\theta$, so $u^{\beta-1}e^{-u}/\sin^2\theta$ dominates and $\varepsilon\to0$
gives the formula. The rest is clear. $\square$

**Corollary 3.6.** For $N\ge3$ the $N$-periodic families of Theorem 3.4 give, via Theorem R, reflectionless measures
$\sum_iw_i\mathcal H^{d-1}|_{L+p_iv}$ for $R^s$ depending on $N+1$ parameters. In particular no finite list of
families describes the reflectionless measures, even among measures invariant under $d-1$ independent translations.
(Theorem 3.3 is an explicit curve in the case $N=3$.)

## 4. Rigidity for finite measures [proved]

**Proposition 4.1.** Let $\nu\ne0$ be finite, 1D-reflectionless, with $\int|t|^{1-\beta}d\nu(t)<\infty$ (e.g. compactly
supported). Then $\nu=c\,\delta_p$.

*Proof.* *Step 0.* For $h\in\operatorname{Lip}_0$ put $\tilde\ell(h)=\frac12\iint_{t\ne\tau}k(t-\tau)[h(\tau)-h(t)]d\nu(t)d\nu(\tau)$; the
integrand is bounded by $\max(\operatorname{Lip}h,2\|h\|_\infty)$ (use $|t-\tau|^{1-\beta}\operatorname{Lip}h$ if $|t-\tau|\le1$
and $2\|h\|_\infty|t-\tau|^{-\beta}$ otherwise), so $\tilde\ell$ is well defined. If $\int g\,d\nu=0$ then
$\ell_\nu(g)=\tilde\ell(g)$: split $\mathbb R^2$ as in Lemma 1.1' ($J\supset\operatorname{supp}g$); the pieces $J^c\times J$ and
$J\times J^c$ of $\tilde\ell(g)$ add up to $\int_{J^c}k(g\nu)d\nu$ (absolute convergence because $\nu$ is finite).
*Step 1.* Reflectionless means $\tilde\ell(g)=0$ whenever $\int gd\nu=0$; by linearity $\tilde\ell(h)=\gamma\int h\,d\nu$ for all
$h\in\operatorname{Lip}_0$, with $\gamma=\tilde\ell(e)/\int e\,d\nu$ for any fixed $e$ with $\int e\,d\nu\ne0$.
*Step 2: $\gamma=0$.* Let $\varphi\in\operatorname{Lip}_0$, $0\le\varphi\le1$, $\varphi=1$ on $[-1,1]$, $\operatorname{supp}\varphi\subset[-2,2]$,
$\operatorname{Lip}\varphi\le1$, and $\varphi_R=\varphi(\cdot/R)$, $R\ge1$. The integrand of $\tilde\ell(\varphi_R)$ is bounded by $2$
and tends to $0$ pointwise, so $\tilde\ell(\varphi_R)\to0$, while $\gamma\int\varphi_Rd\nu\to\gamma\nu(\mathbb R)$, $\nu(\mathbb R)>0$.
*Step 3.* $h_R(t)=t\varphi_R(t)$ has $\operatorname{Lip}h_R\le1+2R\cdot R^{-1}=3$, so the integrand of $\tilde\ell(h_R)$ is
bounded by $3|t-\tau|^{1-\beta}\le3(|t|^{1-\beta}+|\tau|^{1-\beta})$, which is $\nu\times\nu$-integrable. Since $h_R(\tau)-h_R(t)\to\tau-t$
and $k(t-\tau)(\tau-t)=-|t-\tau|^{1-\beta}$, dominated convergence gives
$$0=\gamma\int h_Rd\nu=\tilde\ell(h_R)\longrightarrow-\tfrac12\iint_{t\ne\tau}|t-\tau|^{1-\beta}d\nu(t)d\nu(\tau).$$
So $\nu\times\nu$ is carried by the diagonal: $\nu(\mathbb R)^2=\sum_p\nu(\{p\})^2\le\max_p\nu(\{p\})\cdot\nu(\mathbb R)$, i.e.
$\nu=\nu(\{p\})\delta_p$. $\square$

**Corollary 4.2.** If $\mu=m_{d-1}\otimes\nu$ is reflectionless for $R^s$ and $\nu$ is finite with
$\int|t|^{1-\beta}d\nu<\infty$ (e.g. $\mu$ lives in a slab $\{|x_d|\le T\}$), then $\mu=c\,\mathcal H^{d-1}|_L$ for a hyperplane
$L$ parallel to $\mathbb R^{d-1}$. (This is a "virial identity" in the sense of `targets/reflectionless-growth/`, applied to
the test function $t$; Step 2 is needed because $\int t\varphi_R\,d\nu\ne0$ in general.)

## 5. A warning example: zero field on the support, not reflectionless [proved]

**Proposition 5.1.** Let $\lambda=\frac\beta2-1\in(-1,-\frac12)$ and $\nu=t_+^\lambda\,dt$. Then:
(a) $\nu$ is locally finite with 1D restricted growth, and for every $t>0$ the absolutely convergent integral
$V(t)=\int k(t-\tau)\,d\nu(\tau)$ equals $0$. Among the exponents $\lambda\in(-1,\beta-1)$ this happens only for $\lambda=\frac\beta2-1$.
(b) For every $g\in\operatorname{Lip}_0$ with $\int g\,d\nu=0$, $\ell_\nu(g)=\Theta\,g(0)$, where
$$\Theta=\int_0^1(1-u)^{-\beta}u^{\beta/2-1}\log\tfrac1u\,du=B(\tfrac\beta2,1-\beta)\big[\psi(1-\tfrac\beta2)-\psi(\tfrac\beta2)\big]
=\pi\cot\big(\tfrac{\pi\beta}2\big)B\big(\tfrac\beta2,1-\beta\big)>0 .$$
So $\nu$ is not reflectionless, although its field is constant on $\operatorname{supp}\nu$; (H1) fails at $0$.
(c) In $\mathbb R^d$, $\mu=(x_d)_+^{(s-d-1)/2}dm_d$ is diffuse with restricted growth, $\int K(x-y)d\mu(y)$ converges absolutely
and vanishes for every $x$ with $x_d>0$, but $\langle\mathcal R(f\mu),1\rangle_\mu=c_{d,s}\Theta\big(\int f(x',0)dx'\big)e_d$.

*Proof.* (a) $\lambda>-1$ gives local finiteness; $\int_1^\infty t^{\lambda-1-\beta}dt<\infty$. For $t>0$, near $\tau=t$ the
singularity is integrable and at infinity $|k(t-\tau)|\tau^\lambda\sim\tau^{\lambda-\beta}$, $\lambda-\beta<-1$. Substituting
$\tau=tu$ on $(0,t)$ and $\tau=t/u$ on $(t,\infty)$:
$V(t)=t^{1-\beta+\lambda}[B(\lambda+1,1-\beta)-B(\beta-\lambda-1,1-\beta)]$. For $\lambda=\frac\beta2-1$ both arguments equal $\frac\beta2$.
$a\mapsto B(a,1-\beta)$ is strictly decreasing, which gives uniqueness.
(b) Let $R>1$ with $\operatorname{supp}g\subset(-R+1,R-1)$, $J=(-R,R)$. For $t\in(0,R)$, $W^{(J)}(t)=V(t)-\int_{J^c}k(-\tau)d\nu=:C'_J$
is constant, and $W^{(J)}_\varepsilon(t)=C'_J-E_\varepsilon(t)$ with $E_\varepsilon(t)=\int_{|t-\tau|<\varepsilon}k(t-\tau)d\nu(\tau)$.
By Lemma 2.1 and $\int gd\nu=0$, $\ell_\nu(g)=\lim_\varepsilon\int_0^\infty g(t)E_\varepsilon(t)t^\lambda dt$. Scaling,
$E_\varepsilon(\varepsilon x)=\varepsilon^{1-\beta+\lambda}e(x)$ with $e(x)=\int_{y>0,|x-y|<1}k(x-y)y^\lambda dy$, and since
$2+2\lambda-\beta=0$, $\int_0^\infty gE_\varepsilon t^\lambda dt=\int_0^\infty g(\varepsilon x)e(x)x^\lambda dx$.
Bounds on $e$: for $0<x<1$, $V(x)=0$ gives $e(x)=\int_1^\infty w^{-\beta}(x+w)^\lambda dw\in(0,\frac2\beta]$; for $x\ge1$,
$e(x)=\int_0^1v^{-\beta}[(x-v)^\lambda-(x+v)^\lambda]dv>0$, with $e\le B(1-\beta,\frac\beta2)$ on $[1,2]$ and
$e(x)\le2|\lambda|2^{1-\lambda}x^{\lambda-1}$ for $x\ge2$ (mean value theorem). So $0<e(x)x^\lambda\in L^1(0,\infty)$, and dominated
convergence gives $\ell_\nu(g)=g(0)\Theta$ with $\Theta=\int_0^\infty e(x)x^\lambda dx>0$.
Closed form: $\Theta=\lim_{\delta\to0}\int_\delta^\infty x^\lambda e(x)dx$. Split the inner integral at $y=\delta$. The part over
$\{x>\delta,y>\delta,|x-y|<1\}$ converges absolutely and is antisymmetric, so it vanishes. The rest, after
$x=\delta X$, $y=\delta Y$ (the power of $\delta$ is $2-\beta+2\lambda=0$), is
$\int_1^\infty\int_0^1\chi_{X-Y<1/\delta}(X-Y)^{-\beta}(XY)^\lambda dYdX\to\int_1^\infty\int_0^1(X-Y)^{-\beta}(XY)^\lambda dYdX$. With
$Y=Xu$ and $1-\beta+2\lambda=-1$ this equals $\int_1^\infty X^{-1}\int_0^{1/X}(1-u)^{-\beta}u^\lambda du\,dX
=\int_0^1(1-u)^{-\beta}u^\lambda\log\frac1u\,du=-\partial_aB(a,1-\beta)|_{a=\beta/2}$, and
$-\partial_aB(a,b)=B(a,b)[\psi(a+b)-\psi(a)]$, $\psi(1-z)-\psi(z)=\pi\cot\pi z$.
(c) $(s-d-1)/2=\lambda$; Lemma 1.0, Proposition 1.2 and (b) give the pairing. For $x_d>0$, Tonelli and the first
integral of §0 give $\int|K(x-y)|d\mu(y)=C'_{d,s}\int|x_d-\tau|^{-\beta}\tau_+^\lambda d\tau<\infty$, and Fubini gives
$\int K(x-y)d\mu(y)=c_{d,s}V(x_d)e_d=0$. $\square$

*Meaning.* The weak pairing sees a boundary term at the free boundary. In potential-theoretic terms, $t_+^{-\alpha/2}$
($-\alpha/2=\frac\beta2-1$) is the "singular" endpoint behaviour of the $\alpha$-harmonic free-boundary problem; Lemma 2.2
applies only to "regular" endpoints, e.g. densities $O(\operatorname{dist}^{\gamma})$ with $\gamma>\frac\beta2-1$, which make (H1)
hold. Numerics [numerical, `code_A/check_halfline.py`]: $M(\lambda)=0$ to machine precision at $\lambda=\frac\beta2-1$;
$e(10^{-6})\approx2/\beta$; $\Theta(0.5)=16.4746$, $\Theta(0.8)=6.98008$, matching $\pi\cot(\pi\beta/2)B(\beta/2,1-\beta)$.

## 6. Structure beyond the examples; what is missing

### 6.1 Gaps

**Lemma 6.1 (gap monotonicity)** [proved]. Let $(a,b)$ be a bounded component of $\mathbb R\setminus\operatorname{supp}\nu$. Then
every $t\in(a,b)$ is admissible, $W_\nu\in C^\infty(a,b)$ and $W_\nu'(t)=-\beta\int|t-\tau|^{-1-\beta}d\nu(\tau)<0$. Hence
$W_\nu(a+)\in(-\infty,+\infty]$ and $W_\nu(b-)\in[-\infty,+\infty)$ exist and $W_\nu(a+)>W_\nu(b-)$.

*Proof.* Fix a compact $[a',b']\subset(a,b)$; then $|t-\tau|\ge\eta>0$ for $t\in[a',b']$, $\tau\in\operatorname{supp}\nu$, and the
atom term of $W_\nu$ vanishes. For $j\ge1$, $|\partial_t^jk(t-\tau)|=C_j|t-\tau|^{-\beta-j}\le C_j\min\big(\eta^{-\beta-j},\,(|\tau|/2)^{-\beta-j}\big)$
when $|\tau|\ge2\max(|a'|,|b'|)$. This is $\nu$-integrable by restricted growth, which justifies differentiating under the integral sign.
Then use strict monotonicity. $\square$

So if $\nu$ is reflectionless with $W_\nu=c$ $\nu$-a.e., then no bounded gap can have both endpoints at which $W_\nu$ is
continuous from outside with the value $c$. An atom at $a$ gives $W_\nu(a+)=+\infty$ and an atom at $b$ gives
$W_\nu(b-)=-\infty$, as in all the examples. A gap between two "regular" endpoints of absolutely continuous parts is
excluded, provided the field is continuous there (not proved here in general).

### 6.2 Mixed examples: slabs plus hyperplanes [numerical]

**Proposition 6.2** [numerical]. Let $b=1$. For $\beta\in\{0.3,0.5,0.8\}$ and $l\in\{0.05,0.2,0.35\}$, the code finds an even
$\rho_l(t)=(1-t^2/l^2)_+^{\beta/2}p_l(t^2/l^2)$, with $p_l$ a polynomial of degree $\le8$ and $p_l>0$ on $[0,1]$, such that the
1-periodic measure
$$\nu_l=\sum_{m\in\mathbb Z}\big(\rho_l(t-m)\,dt+b\,\delta_{m+1/2}\big)$$
has symmetric periodic field vanishing on the slabs $[m-l,m+l]$. The relative residual $\max|F|/\max|\text{atom field}|$
is $\approx2\cdot10^{-15}$ for $l=0.05$, $2$–$14\cdot10^{-11}$ for $l=0.2$ ($n=6$), and $7\cdot10^{-9}$ to $2\cdot10^{-6}$ for $l=0.35$ ($n=6$–$8$),
with spectral convergence in $n$ (`code_A/slab_atom.py`). There is an independent check by paired lattice sums with
Gauss–Jacobi quadrature and no zeta functions, at $\beta=0.5$, $l=0.2$: $|F|\le6.4\cdot10^{-11}$ at five points of the slab,
against an atom field of size $0.9$ (`code_A/slab_atom_check.py`). Slab masses for $l=0.05,0.2,0.35$:
$0.0650,\,0.528,\,2.019$ ($\beta=0.3$); $0.0432,\,0.438,\,1.797$ ($\beta=0.5$); $0.0213,\,0.312,\,1.446$ ($\beta=0.8$). At $l=0.45$
($\beta=0.5,0.8$) the residual is $3$–$7\cdot10^{-4}$ and the coefficients are not yet converged; this is not claimed.

*Why the computed objects would be reflectionless if exact* [proved implication]. The configuration is symmetric about
$0$ and about $\frac12$. Hence the symmetric periodic field $F$ is odd about both points, and it vanishes at the atoms.
$\rho_l$ is bounded and the atoms are at positive distance from the slabs, so (H1) holds. For admissible $t,t'$,
$W_\nu(t)-W_\nu(t')=F(t)-F(t')$: the paired sums converge absolutely, as in the proof of Proposition 6.3 below. If
$F\equiv0$ on the slabs, Lemma 2.2 makes $\nu_l$ reflectionless. Via Theorem R,
$$\mu_l=\sum_{m\in\mathbb Z}\Big(\rho_l(x_d-m)\,\chi_{\{|x_d-m|<l\}}\,dm_d+\mathcal H^{d-1}|_{\{x_d=m+1/2\}}\Big)$$
would then be a reflectionless measure for $R^s$ that is neither $c\,m_d$ nor a sum of hyperplanes.

*Mechanism and small-$l$ heuristic* [conditional on (P) for $j\ge1$].
(P) For $j\ge0$, $\int_{-1}^1k(x-v)(1-v^2)^{\beta/2}v^{2j}dv$ is an odd polynomial of degree $2j+1$ in $x\in(-1,1)$.

**Lemma 6.4** [proved, using a classical formula]. For $x\in(-1,1)$,
$$\int_{-1}^1k(x-v)(1-v^2)^{\beta/2}dv=C_\beta\,x,\qquad C_\beta=\frac{\pi\beta}{\sin(\pi\beta/2)} .$$
*Proof.* Let $\rho(v)=(1-v^2)_+^{\beta/2}$, $F(x)=\int k(x-v)\rho(v)dv$. $\rho$ is continuous, $\rho'\in L^1$, and $\operatorname{supp}\rho'\subset[-1,1]$.
By Fubini, $F(x)-F(0)=\int_0^xG$ with $G(y)=\int k(y-v)\rho'(v)dv$. For $y\in(-1,1)$, integrate by parts on
$\mathbb R\setminus(y-\varepsilon,y+\varepsilon)$ against $\rho(v)-\rho(y)$. The boundary terms are $O(\varepsilon^{1-\beta})$ at $y\pm\varepsilon$ and
$\rho(y)k(y-v)\to0$ at $\pm\infty$, and $\partial_vk(y-v)=\beta|y-v|^{-1-\beta}$. So
$G(y)=\beta\int_{\mathbb R}(\rho(y)-\rho(v))|y-v|^{-1-\beta}dv$, an absolutely convergent integral that is continuous in $y$.
By Getoor's formula for the symmetric $\beta$-stable exit time (R. K. Getoor, Trans. Amer. Math. Soc. 101 (1961)), in the
normalisation $(-\Delta)^{\sigma}u=C_{1,\sigma}\int(u(y)-u(v))|y-v|^{-1-2\sigma}dv$ with $C_{1,\sigma}=4^\sigma\Gamma(\frac12+\sigma)/(\sqrt\pi|\Gamma(-\sigma)|)$,
one has $(-\Delta)^{\sigma}(1-y^2)_+^{\sigma}=4^\sigma\Gamma(1+\sigma)\Gamma(\frac12+\sigma)/\sqrt\pi$ on $(-1,1)$. With $\sigma=\beta/2$ this gives
$\int(\rho(y)-\rho(v))|y-v|^{-1-\beta}dv=\Gamma(1+\sigma)|\Gamma(-\sigma)|=\pi/\sin(\pi\beta/2)$. So $G\equiv C_\beta$. Finally $F$ is odd. $\square$

Numerically [numerical, `code_A/slab_atom.py`], $C_{0.3}=2.0759857235$, $C_{0.5}=2.2214414691$ and $C_{0.8}=2.6426127994$ agree with
$\pi\beta/\sin(\pi\beta/2)$ to 10 digits. For $j=1$ an odd cubic fits to $10^{-15}$. For general $j$, (P) should follow in the same way
from the polynomial formulas for $(-\Delta)^{\sigma}[(1-y^2)_+^{\sigma}P]$ (Dyda, Fract. Calc. Appl. Anal. 15 (2012); statement
still to be checked [literature]).
Given (P), the free operator maps the even regular class $(1-u^2)^{\beta/2}\cdot\{\text{even polynomials}\}$ onto the odd
polynomials. The periodic images and the atoms add a field that is analytic near $[-l,l]$ and, after $t=lx$, of lower order
as $l\to0$. To leading order, $\rho_l\approx\frac{|E'(0)|}{C_\beta}l^\beta(1-t^2/l^2)^{\beta/2}$ with
$E'(0)=b\,\Phi'(-\frac12)+(\text{slab mass})\,\Phi_{\rm reg}'(0)<0$, because $k'<0$ everywhere. Hence positivity for small $l$.
Check at $\beta=0.5$, $l=0.05$: $b\Phi'(-\frac12)=-2\beta(2^{1+\beta}-1)\zeta(1+\beta)=-4.7766$ gives $p_l(0)\approx0.4808$ from the atoms
alone. The computed value is $0.4929$, and the 2.5% difference matches the slab-image term $0.0432\cdot2\beta\zeta(1+\beta)=0.113$.
The singular density $(1-u^2)^{\beta/2-1}$ is expected to have zero free field on $(-1,1)$. This is the two-sided analogue
of Proposition 5.1 and the continuation of the Riesz equilibrium density; it is not proved here. It is exactly the part that
the regular class excludes, and it would carry boundary terms.
Making Proposition 6.2 rigorous for small $l$ needs (P) for all $j$ (or Jacobi-polynomial diagonalisation of the free
operator) plus a Neumann-series estimate in a norm that controls $\sup|p_l|$. This is the most promising **new rigorous
target** of this pass.

### 6.3 Full support, periodic case

**Proposition 6.3** [proved]. Let $\nu$ be 1-periodic and satisfy (H1), and suppose that a.e. $t$ (Lebesgue) is admissible
with $W_\nu(t)=c$ (e.g. $\nu$ reflectionless, (H1), and $\nu$ mutually absolutely continuous with $m_1$). Then $\nu=c'\,m_1$.

*Proof.* Let $\Phi$ be the 1-periodic odd function with $\Phi(x)=\zeta(\beta,x)-\zeta(\beta,1-x)$ on $(0,1)$. It is the limit of
$\Phi_N(x)=\sum_{|n|\le N}k(x+n)$, with $|\Phi_N-\Phi|\le CN^{-\beta}$ on $(0,1)$ because pairing $\pm n$ gives $O(n^{-1-\beta})$ terms.
Also $\Phi\in L^1(\mathbb T)$, since $|\Phi(x)|\le|x|^{-\beta}+|1-x|^{-\beta}+C$.
Let $\nu_0=\nu|_{[0,1)}$. For admissible non-atoms $t,t'$, $\sum_n\int|k(t-\tau-n)-k(t'-\tau-n)|d\nu_0<\infty$: finitely many terms
are controlled by admissibility, the rest are $O(n^{-1-\beta})$. By Fubini,
$W_\nu(t)-W_\nu(t')=F(t)-F(t')$ with $F=\Phi*\nu_0$ (convolution on $\mathbb T$, absolutely convergent at admissible $t$). So
$F$ is a.e. constant and $\hat\Phi(m)\hat\nu_0(m)=0$ for $m\ne0$. By the uniform convergence,
$\hat\Phi(m)=\lim_N\int_{-N}^{N+1}k(x)e^{-2\pi imx}dx=-2i\,\operatorname{sign}(m)\,\Gamma(1-\beta)\cos\frac{\pi\beta}2\,(2\pi|m|)^{\beta-1}\ne0$.
Hence $\hat\nu_0(m)=0$ for $m\ne0$, and $\nu_0$ is a multiple of Lebesgue measure on $\mathbb T$. $\square$

Proposition 6.2 shows that "a.e. with respect to $m_1$" cannot be replaced by "$\nu$-a.e." here.

### 6.4 Corrected picture and missing lemmas

* (L_cat) is false (Corollary 3.2, Theorem 3.3) [proved]. In the product case the reflectionless measures include
  infinite-dimensional families of discrete configurations (Theorem 3.4) [proved]. They apparently also include mixed
  slab + hyperplane measures (Proposition 6.2) [numerical]. Consider the natural corrected conjecture
  **(Q'_prod)**: $\nu$ is 1D-reflectionless iff $\nu=c\,m_1$ or $\nu$ is discrete with $\Delta\equiv0$ on its atoms. Its "if"
  direction is proved (Proposition 3.1, Corollary 2.3). Its "only if" direction is expected to be **false** because of
  Proposition 6.2.
* A realistic classification is structural, not a list. The smallest open statements, in increasing difficulty:
  - **(M3) one-sided support**: $\operatorname{supp}\nu\subset[0,\infty)$ ⇒ $\nu=c\delta_p$. Known here: the finite case with
    a $(1-\beta)$-moment (Proposition 4.1). The power-law candidate $t_+^{\beta/2-1}$ fails (Proposition 5.1). A virial
    argument with $h=t\varphi_R$ needs control of $\iint_{t\ne\tau}|t-\tau|^{1-\beta}\varphi_R$-type terms against the boundary
    term at infinity; this is the concrete missing estimate.
  - **(M2) full support** ⇒ $c\,m_1$. Proved for periodic $\nu$ equivalent to Lebesgue (Proposition 6.3). The general case
    needs a non-periodic Fourier/Wiener argument for tempered $\nu$ with $W_\nu$ constant Lebesgue-a.e. (route F3 in `NOTE.md`),
    plus a separate argument when $\nu$ has full support but is singular.
  - **(M1') gaps**: every bounded component of $\mathbb R\setminus\operatorname{supp}\nu$ has an atom at an endpoint, or a
    singular endpoint with compensating boundary terms. Lemma 6.1 is the starting point.
  - Rigorous version of Proposition 6.2: prove (P) and the small-$l$ perturbation.
* Suggestions for the killer / computation roles: (i) audit Proposition 1.2, Steps "diagonal" and dominated convergence,
  and Lemma 2.5 (b); (ii) push `code_A/slab_atom.py` to $l\to\frac12$ (atom touching the slab) and to asymmetric
  configurations; (iii) test (M2) on quasi-periodic full-support candidates.

## 7. Numerics index [numerical]

| file | what it checks | result |
|---|---|---|
| `code_A/check_3periodic.py` | signs of $A_1,A_2$ via Hurwitz zeta; brute-force windowed field | $A_1>0>A_2$ on $\delta\in(-0.24,0.49)$ for all $\beta$ tested |
| `code_A/check_3periodic_convergence.py` | field differences of $\nu_\delta$ with window $M$ | $M^\beta\times$difference constant to 4 digits; wrong ratio leaves nonzero limit |
| `code_A/check_halfline.py` | Proposition 5.1: $M(\lambda)$, $e(x)$, $\Theta$ | $M=0$ to machine precision; $\Theta$ matches the closed form |
| `code_A/slab_atom.py` | Proposition 6.2; formula (P) for $j=0,1$ | residuals $10^{-15}$–$10^{-6}$, $p_l>0$; (P) to $10^{-15}$ |
| `code_A/slab_atom_check.py` | independent field evaluation for $\beta=0.5,l=0.2$ | $|F|\le6.4\cdot10^{-11}$ on the slab |
