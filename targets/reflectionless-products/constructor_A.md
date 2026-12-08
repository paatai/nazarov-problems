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
* **Remaining gap** (§6): the corrected conjecture "$\nu=c\,m_1$ or $\nu$ is discrete and satisfies the equilibrium
  equations" needs (M1) no non-atomic part / no accumulation of atoms when $\operatorname{supp}\nu\ne\mathbb R$, and (M2)
  full support $\Rightarrow c\,m_1$. A heuristic count leaves room for mixed "slab + hyperplanes" examples, so (M1) may
  itself be false; a gap-monotonicity lemma (§6.2) is the first concrete step.
* Numerics [numerical]: `code_A/check_3periodic.py`, `code_A/check_3periodic_convergence.py`, `code_A/check_halfline.py`,
  `code_A/newton_periodic.py` (§7).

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
