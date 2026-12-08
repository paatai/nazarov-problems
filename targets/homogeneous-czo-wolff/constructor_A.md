# Constructor A — `homogeneous-czo-wolff` (P108-Q2)

First-pass constructor document. Nothing here is audited. Tags: [proved] = full proof given here;
[conditional on X] = proof given here modulo X; [heuristic] = argument with an identified unchecked step;
[numerical] = numerical evidence only; [failed] = route that does not work, with the reason.

## 0. Summary

Statement attacked: (Q2) of `NOTE.md` §2: $d\ge3$, $s\in(1,d-1)\setminus\mathbb Z$, $\mu$ non-atomic,
$\sup_{\|\Omega\|_{C^1}\le1}\sup_\varepsilon\|T_{\Omega,\varepsilon}\|_{L^2(\mu)\to L^2(\mu)}\le C_0$ $\Rightarrow$
$\mathcal W_2(\mu,Q)\le C\mu(Q)$. Q2 itself is **not** proved. What is obtained:

1. **Reduction (Route B).** If the class of all odd homogeneous kernels is Wolff-rigid (RH$_{\hom}$: no nonzero nice
   measure is reflectionless for every $K_\Omega$), then the weaker conclusion (Q2-$p$) holds:
   $\int_Q\mathbb W_p(\chi_Q\mu)\,d\mu\le C\mu(Q)$ for some $p=p(d,s)$. [conditional on RH$_{\hom}$; uses JN II
   Prop. 3.2 as a cited theorem] (§2).
2. **Symmetries of the rigidity class** $\mathcal R_{\hom}(d,s)$: affine invariance; a compression semiflow that keeps
   measures uniformly nice and whose fixed points are exactly the *two-half-products*
   $\mathcal L^1|_{(0,\infty)}\otimes\nu'_+ +\mathcal L^1|_{(-\infty,0)}\otimes\nu'_-$; a realization lemma (every
   $C^\infty_c$ function on a hyperplane not through $p$ is $K_\Omega(\cdot-p)|_H$ for some odd $\Omega$). [proved] (§3).
3. **Dimension reduction for products.** $\mathcal L^1\otimes\nu'\in\mathcal R_{\hom}(d,s)$ $\Rightarrow$
   $\nu'\in\mathcal R_{\hom}(d-1,s-1)$, by an exact identity between the two reflectionless pairings plus surjectivity of
   $\Omega\mapsto\widetilde\Omega$; bilinear boundedness also passes to $\nu'$. [proved] (§4).
4. **Half-product rigidity.** A nice two-half-product reflectionless for every $K_\Omega$ has $\nu'_+=\nu'_-$. [proved] (§5).
5. **New partial case.** For $k=\lfloor s\rfloor$: there is no nonzero nice measure invariant under translations along a
   $k$-plane that is reflectionless for all $K_\Omega$ and has uniformly bounded bilinear forms; for $s\in(1,2)$ the
   same holds for two-half-products. [conditional on Prat–Tolsa 2015 Thm 1.1 and two standard identifications]
   (§4.4, §5.3).
6. **No-go lemmas.** Every $K_\Omega$ has negative permutation symmetrization on collinear triples when $s>1$; no
   homogeneous Lévy-type operator turns $K_\Omega$ into a distribution supported at $0$ when $s<d-1$; random signs only
   give scale-invariant angular square functions. [proved] (§6).
7. **Smallest missing lemmas** (§7): **ML** (a nonzero element of $\mathcal R_{\hom}(d,s)$ forces a nonzero
   two-half-product in $\mathcal R_{\hom}(d,s)$) and **BC** (base case $s'\in(0,1)$ of RH$_{\hom}$ without the
   boundedness assumption). ML at levels $(d-j,s-j)$, $j<\lfloor s\rfloor$, plus BC give RH$_{\hom}$, hence (Q2-$p$).

---------------------------------------------------------------------------------------------------------------------

## 1. Setting and conventions

$d\ge2$, $0<s<d$, $s\notin\mathbb Z$. Points $x=(x_1,x'')\in\mathbb R\times\mathbb R^{d-1}$. $\mathcal O^1$ = odd
functions in $C^1(S^{d-1})$, $\|\Omega\|_{C^1}=\|\Omega\|_\infty+\|\nabla_S\Omega\|_\infty$. $K_\Omega(x)=\Omega(x/|x|)|x|^{-s}$.
Then $|K_\Omega(x)|\le\|\Omega\|_\infty|x|^{-s}$ and $|\nabla K_\Omega(x)|\le(1+s)\|\Omega\|_{C^1}|x|^{-s-1}$.

*Pairing (JN II §2, verified in `data/src/P104/main.tex`, subsection "Reflectionless Measures").* For a diffuse
$\mu$ and $f,\varphi\in\operatorname{Lip}_0$: $\langle T(f\mu),\varphi\rangle_\mu=\iint K(x-y)H_{f,\varphi}(x,y)\,d\mu\,d\mu$,
$H_{f,\varphi}=\frac12[f(y)\varphi(x)-\varphi(y)f(x)]$. If $\mu$ has restricted growth and $\int f\,d\mu=0$:
$\langle T(f\mu),1\rangle_\mu=\langle T(f\mu),\psi\rangle_\mu+\int T(f\mu)(1-\psi)\,d\mu$ with $\psi\in\operatorname{Lip}_0$,
$\psi\equiv1$ near $\operatorname{supp}f$. $\mu$ is reflectionless for $T$ if this vanishes for all mean-zero $f$.

*Classes.* "Nice" = $\Lambda$-nice for some $\Lambda$ ($\mu(B(x,r))\le\Lambda r^s$). For a dimension parameter $t$ we
say "$t$-nice". Put
- $\mathcal R^0_{\hom}(d,s)$: diffuse measures with $\int_{|x|\ge1}|x|^{-s-1}d\mu<\infty$, reflectionless for every
  $K_\Omega$, $\Omega\in\mathcal O^1$;
- $\mathcal R_{\hom}(d,s)$: the nice members of $\mathcal R^0_{\hom}(d,s)$;
- RH$_{\hom}(d,s)$: the statement $\mathcal R_{\hom}(d,s)=\{0\}$.

Nice measures are diffuse with restricted growth (JN II Lemma "reasint"), so $\mathcal R_{\hom}\subset\mathcal R^0_{\hom}$.

**Lemma 1.1 (two elementary facts).** Let $\mu$ be diffuse with restricted growth (exponent $\alpha=1$).
(a) For mean-zero $f\in\operatorname{Lip}_0$ the map $\Omega\mapsto\langle T_\Omega(f\mu),1\rangle_\mu$ is linear and
$|\langle T_\Omega(f\mu),1\rangle_\mu|\le C(f,\psi,\mu)\|\Omega\|_{C^1}$.
(b) (smooth truncation) Let $\rho\in C^\infty[0,\infty)$, $\rho=0$ on $[0,\frac12]$, $\rho=1$ on $[1,\infty)$,
$K_\varepsilon=K\rho(|\cdot|/\varepsilon)$, $T_\varepsilon(f\mu)(x)=\int K_\varepsilon(x-y)f(y)d\mu(y)$. Then
$\langle T(f\mu),1\rangle_\mu=\lim_{\varepsilon\to0}\int T_\varepsilon(f\mu)\,d\mu$ (absolutely convergent integrals).
(c) (cut-off limits) If $\Phi_j\in\operatorname{Lip}_0$, $0\le\Phi_j\le1$, $\Phi_j\to1$ pointwise and $\Phi_j=1$ near
$\operatorname{supp}f$ for $j$ large, then $\langle T(f\mu),1\rangle_\mu=\lim_j\langle T(f\mu),\Phi_j\rangle_\mu$.
The same holds for iterated limits of a two-parameter family $\Phi_{R,R'}$ with $\lim_R\Phi_{R,R'}=\Phi_{R'}$ pointwise.

*Proof.* [proved] (a) Linearity is clear. $H_{f,\psi}$ is Lipschitz on $\mathbb R^{2d}$, vanishes on the diagonal and is
supported in $S\times S$, $S=\operatorname{supp}\psi$; so $|K_\Omega(x-y)H_{f,\psi}|\le\|\Omega\|_\infty\operatorname{Lip}(H)|x-y|^{1-s}\chi_{S\times S}$,
integrable by diffuseness. For $x\in\operatorname{supp}(1-\psi)$, $\operatorname{dist}(x,\operatorname{supp}f)\ge\eta>0$. If
$\operatorname{supp}f\subset B(0,R_f)$ and $|x|\ge2R_f$, mean zero and the gradient bound give
$|T_\Omega(f\mu)(x)|=|\int[K_\Omega(x-y)-K_\Omega(x)]f(y)d\mu(y)|\le(1+s)2^{s+1}\|\Omega\|_{C^1}R_f\|f\|_{L^1(\mu)}|x|^{-s-1}$;
for $|x|<2R_f$, $|T_\Omega(f\mu)(x)|\le\|\Omega\|_\infty\eta^{-s}\|f\|_{L^1(\mu)}$. Restricted growth gives the bound.
(b) $K_\varepsilon H_{f,\psi}\to KH_{f,\psi}$ off the diagonal ($\mu\times\mu$-null since $\mu$ is diffuse) with the
majorant above, so $\langle T(f\mu),\psi\rangle_\mu=\lim_\varepsilon\iint K_\varepsilon H_{f,\psi}$. Since $K_\varepsilon$ is
bounded and odd and $f,\psi$ have compact support, $\iint K_\varepsilon(x-y)H_{f,\psi}=\int T_\varepsilon(f\mu)\psi\,d\mu$.
For $\varepsilon<\eta$, $T_\varepsilon(f\mu)=T(f\mu)$ on $\operatorname{supp}(1-\psi)$. Add the two pieces. Absolute
convergence of $\int T_\varepsilon(f\mu)d\mu$: $T_\varepsilon(f\mu)$ is bounded and $O(|x|^{-s-1})$ at infinity.
(c) For $j$ large, $\psi\Phi_j=\psi$, and the splitting identity $\langle T(f\mu),\Phi_j\rangle_\mu=\langle T(f\mu),\psi\rangle_\mu+\int T(f\mu)(1-\psi)\Phi_j\,d\mu$
holds (the difference $H_{f,\Phi_j}-H_{f,\psi\Phi_j}=H_{f,(1-\psi)\Phi_j}$ is supported where the kernel is not singular,
and both halves of the antisymmetrization give $\int T(f\mu)(1-\psi)\Phi_j\,d\mu$ by oddness of $K$). Dominated
convergence with majorant $|T(f\mu)|(1-\psi)\in L^1(\mu)$. $\square$

---------------------------------------------------------------------------------------------------------------------

## 2. Route B: homogeneous rigidity implies a $\mathbb W_p$ bound

**Lemma 2.1 (finite subfamily).** Let $(\Omega_j)_{j\ge1}\subset\mathcal O^1\cap C^\infty$ be dense in the unit ball of
$\mathcal O^1$ for $\|\cdot\|_{C^1}$. If RH$_{\hom}(d,s)$ holds, there is $N$ such that the only nice measure that is
reflectionless for each of $K_{\Omega_1},\dots,K_{\Omega_N}$ is the zero measure.

*Proof.* [proved, using JN II Cor. "reflweaklim" (verified statement: "The weak limit of a sequence of
$\Lambda$-reasonable reflectionless measures is (provided it exists) a $\Lambda$-reasonable reflectionless measure")]
Suppose not: for each $N$ there is a nice $\nu_N\ne0$ reflectionless for $K_{\Omega_1},\dots,K_{\Omega_N}$.
The pairing is quadratic in the measure and homogeneous kernels transform by a scalar under dilations, so
$c\,\nu$ and $r^{-s}(x\mapsto(x-x_0)/r)_\#\nu$ stay reflectionless for the same kernels. Let
$\Lambda_N=\sup_{x,r}\nu_N(B(x,r))r^{-s}\in(0,\infty)$; replace $\nu_N$ by $\nu_N/\Lambda_N$, choose a ball with
$\nu_N(B(x_N,r_N))\ge\frac12r_N^s$, and renormalize it to $B(0,1)$. Now each $\nu_N$ is $1$-nice and
$\nu_N(B(0,1))\ge\frac12$. A subsequence converges weakly to $\nu$; $\nu$ is $1$-nice (lower semicontinuity on open
balls) and $\nu(\overline{B(0,1)})\ge\frac12$ (upper semicontinuity on compacts). $1$-nice measures are
$\Lambda$-reasonable in the sense of JN II §5, so for each fixed $j$ the tail $(\nu_N)_{N\ge j}$ and the cited
corollary (applied to the single CZO $T_{\Omega_j}$) show that $\nu$ is reflectionless for $K_{\Omega_j}$. By
Lemma 1.1(a) and density, $\nu$ is reflectionless for every $\Omega$ in the unit ball of $\mathcal O^1$, hence for every
$\Omega\in\mathcal O^1$. So $\nu\in\mathcal R_{\hom}(d,s)\setminus\{0\}$, contradicting RH$_{\hom}$. $\square$

**Corollary 2.2 (RH$_{\hom}\Rightarrow$ Q2-$p$).** Assume RH$_{\hom}(d,s)$. There is $p=p(d,s)<\infty$ such that every
non-atomic $\mu$ satisfying (H$_{\hom}$) with constant $C_0$ satisfies $\int_Q\mathbb W_p(\chi_Q\mu)\,d\mu\le C\mu(Q)$ for
all cubes $Q$, with $C$ depending on $d,s,C_0$ (and on the non-explicit $N$ of Lemma 2.1).

*Proof.* [conditional on RH$_{\hom}$; JN II Prop. 3.2 is used as a published theorem, statement verified in TeX]
Let $K^{(N)}=N^{-1/2}(K_{\Omega_1},\dots,K_{\Omega_N})$: an odd, $C^1$, homogeneous, vector-valued kernel with
$|K^{(N)}(x)|\le|x|^{-s}$. A measure is reflectionless for a vector kernel iff it is for each component, so by
Lemma 2.1 the only nice reflectionless measure for $K^{(N)}$ is $0$. Under (H$_{\hom}$): (i) $\mu$ is nice, because the
components $\theta_j$ of the $s$-Riesz kernel lie in $\mathcal O^1$ (after normalization) and boundedness of the
$s$-Riesz transform on a non-atomic measure implies $\mu(B(x,r))\le C(d,s,C_0)r^s$ (JN II Remark "growthnecessary",
citing David); (ii) $\|T_{K^{(N)}}\|_{L^2(\mu)\to L^2(\mu)}\le C_0$. JN II Prop. 3.2 gives the claim, with $p$
depending on $d,s,\alpha=1$. $\square$

*Remarks.* (1) The constant is not quantitative (compactness). (2) In JN II's proof (Lemma "epsregalt") the
blow-up measures are arbitrary measures with an $\varepsilon$-regular cube, normalized by $\mu(3Q)$; operator norms are
**not** preserved (they scale like $\|T_\mu\|/D_\mu(3Q_k)$), so RH$_{\hom}$ is needed **without** a boundedness
assumption. This matters in §4.4.

---------------------------------------------------------------------------------------------------------------------

## 3. Symmetries of $\mathcal R_{\hom}$

**Lemma 3.1 (affine invariance).** For $A\in GL(d)$, $b\in\mathbb R^d$, $c>0$, $S(x)=Ax+b$:
$\nu\in\mathcal R^0_{\hom}(d,s)\Rightarrow c\,S_\#\nu\in\mathcal R^0_{\hom}(d,s)$. If $\nu$ is $\Lambda$-nice, $c\,S_\#\nu$ is
$c\|A^{-1}\|^s\Lambda$-nice.

*Proof.* [proved] $K_\Omega(Az)=K_{\Omega^A}(z)$ with $\Omega^A(\theta)=\Omega(A\theta/|A\theta|)\,|A\theta|^{-s}$, which is odd and
$C^1$. Diffuseness and restricted growth are preserved by bi-Lipschitz maps. If $\int f\,d(S_\#\nu)=0$ then
$\int f\circ S\,d\nu=0$, and every term of the pairing transforms termwise:
$\langle T_\Omega(f\,cS_\#\nu),\varphi\rangle_{cS_\#\nu}=c^2\langle T_{\Omega^A}((f\circ S)\nu),\varphi\circ S\rangle_\nu$
(also for the $\psi$-term). Niceness: $S^{-1}B(x,r)\subset B(S^{-1}x,\|A^{-1}\|r)$. $\square$

**Lemma 3.2 (compressions stay uniformly nice).** Let $C_t=\operatorname{diag}(t,1,\dots,1)$, $t\in(0,1]$, $s\ge1$.
If $\nu$ is $\Lambda$-nice then $t\,(C_t)_\#\nu$ is $2^{1+s/2}\Lambda$-nice.

*Proof.* [proved] $C_t^{-1}B(x,r)\subset\{|y_1-x_1/t|<r/t\}\times\{|y''-x''|<r\}$. Cut the $y_1$-interval into
$\le1/t+1\le2/t$ intervals of length $2r$; each piece lies in a ball of radius $\sqrt2r$. So
$(C_t)_\#\nu(B(x,r))\le(2/t)\Lambda(\sqrt2r)^s$. $\square$

**Definition (compression semiflow).** $\Phi_\tau(\nu)=e^{-\tau}(C_{e^{-\tau}})_\#\nu$, $\tau\ge0$. Then
$\Phi_\tau\circ\Phi_\sigma=\Phi_{\tau+\sigma}$; by Lemmas 3.1–3.2, $\Phi_\tau$ maps $\mathcal R_{\hom}(d,s)$ into itself
and $\{\Phi_\tau(\nu)\}_{\tau\ge0}$ is uniformly $2^{1+s/2}\Lambda$-nice, hence weakly precompact; by JN II Cor.
"reflweaklim" (applied kernel by kernel, plus Lemma 1.1(a)) all weak limit points as $\tau\to\infty$ lie in
$\mathcal R_{\hom}(d,s)$ (possibly $=0$). [proved]

**Lemma 3.3 (fixed points are two-half-products).** A locally finite $\nu$ satisfies $\Phi_\tau(\nu)=\nu$ for all
$\tau\ge0$ iff
$$\nu=\mathcal L^1|_{(0,\infty)}\otimes\nu'_+ +\mathcal L^1|_{(-\infty,0)}\otimes\nu'_-\qquad(\nu'_\pm\text{ measures on }\mathbb R^{d-1}).$$

*Proof.* [proved] ($\Leftarrow$) $(x_1\mapsto tx_1)_\#\mathcal L^1|_{(0,\infty)}=t^{-1}\mathcal L^1|_{(0,\infty)}$.
($\Rightarrow$) $C_t$ fixes $\{x_1=0\}$ pointwise, so $\nu|_{\{x_1=0\}}=t\,\nu|_{\{x_1=0\}}$ for $t<1$, i.e. it is $0$. On
$\{x_1>0\}$ use $u=\log x_1$; let $\eta$ be the image of $\nu|_{\{x_1>0\}}$. The fixed-point identity
$t\,\nu(C_t^{-1}E)=\nu(E)$ becomes $\eta(F+a)=e^{a}\eta(F)$ for $a=\log(1/t)\ge0$, hence for all $a\in\mathbb R$. Then
$e^{-u}\eta$ is invariant under all translations in $u$, so $e^{-u}\eta=du\otimes\nu'_+$ (a locally finite measure on
$\mathbb R\times\mathbb R^{d-1}$ invariant under translations of the first coordinate is $du\otimes\nu'$, by
disintegration and uniqueness of Haar measure). Thus $\nu|_{\{x_1>0\}}=e^u du\otimes\nu'_+=dx_1\otimes\nu'_+$. Same on
$\{x_1<0\}$. $\square$

**Lemma 3.4 (realization).** Let $H$ be an affine hyperplane and $p\notin H$. For every $h\in C^\infty_c(H)$ there is an
odd $\Omega\in C^\infty(S^{d-1})$ with $K_\Omega(y-p)=h(y)$ for all $y\in H$.

*Proof.* [proved] Translate and rotate so that $p=0$, $H=\{z_1=a\}$, $a>0$. Put
$K(z)=\operatorname{sign}(z_1)\,(|z_1|/a)^{-s}\,h(az/z_1)$ for $z_1\ne0$ and $K(z)=0$ for $z_1=0$, $z\ne0$. Note
$az/z_1\in H$. Then $K=h$ on $H$; $K(\lambda z)=\lambda^{-s}K(z)$ for $\lambda>0$; $K(-z)=-K(z)$. $K$ is $C^\infty$ on
$\{z_1\ne0\}$, and near any $z^0\ne0$ with $z^0_1=0$ we have $|z''|\ge c>0$ and $|az''/z_1|\to\infty$, so
$az/z_1\notin\operatorname{supp}h$ and $K\equiv0$ there. So $K=K_\Omega$ with $\Omega=K|_{S^{d-1}}$ odd and smooth.
(The same works with $\operatorname{sign}$ replaced by $-\operatorname{sign}$ if $H$ lies on the other side.) $\square$

*Consequence.* If $\sigma$ is a signed Radon measure on $H$ and $\int_H K_\Omega(y-p)\,d\sigma(y)=0$ for all odd smooth
$\Omega$ with $K_\Omega(\cdot-p)|_H\in C^\infty_c(H)$, then $\sigma=0$. (Equivalently: radial projection from $p$ maps $H$
injectively into an open hemisphere, so the odd part of the projected measure determines it.)

---------------------------------------------------------------------------------------------------------------------

## 4. Products: dimension reduction $(d,s)\to(d-1,s-1)$

Throughout §4, $s>1$, $\nu'$ is an $(s-1)$-nice measure on $\mathbb R^{d-1}$ and $\nu=\mathcal L^1\otimes\nu'$. Then $\nu$ is
$s$-nice: $\nu(B((a,x''),r))\le2r\,\nu'(B(x'',r))$; conversely $\nu'(B(x'',\rho))\le2^{s-1}\Lambda\rho^{s-1}$ if $\nu$ is
$\Lambda$-nice.

**Proposition 4.1.** Let $\Omega\in\mathcal O^1(S^{d-1})$.
(a) $\widetilde K_\Omega(z''):=\int_{\mathbb R}K_\Omega(w,z'')\,dw=K_{\widetilde\Omega}(z'')$, a kernel on $\mathbb R^{d-1}$ homogeneous of
degree $-(s-1)$, with $\widetilde\Omega(\theta'')=\int_{\mathbb R}\Omega\big((t,\theta'')/\sqrt{1+t^2}\big)(1+t^2)^{-s/2}dt$ odd and
$C^1$, $\|\widetilde\Omega\|_{C^1}\le C_s\|\Omega\|_{C^1}$.
(b) (surjectivity) For every odd $\omega\in C^\infty(S^{d-2})$ (resp. $C^1$) there is an odd $\Omega\in C^\infty(S^{d-1})$
(resp. $C^1$) with $\widetilde\Omega=\omega$.
(c) (exact identity) For every $g\in\operatorname{Lip}_0(\mathbb R^{d-1})$ with $\int g\,d\nu'=0$ and every
$\chi\in C^\infty_c(\mathbb R)$, $f=\chi\otimes g$ satisfies
$$\langle T_\Omega(f\nu),1\rangle_\nu=\Big(\int\chi\Big)\,\langle T_{\widetilde\Omega}(g\nu'),1\rangle_{\nu'} .$$
(d) (bilinear boundedness passes down) If $|\langle T_\Omega(f\nu),h\rangle_\nu|\le M\|f\|_{L^2(\nu)}\|h\|_{L^2(\nu)}$ for all
$f,h\in\operatorname{Lip}_0(\mathbb R^d)$, then $|\langle T_{\widetilde\Omega}(g\nu'),\gamma\rangle_{\nu'}|\le M\|g\|_{L^2(\nu')}\|\gamma\|_{L^2(\nu')}$ for all
$g,\gamma\in\operatorname{Lip}_0(\mathbb R^{d-1})$.

*Proof.* [proved]
(a) Substitute $w=t|z''|$: $K_\Omega(t|z''|,z'')=|z''|^{-s}\Omega((t,\theta'')/\sqrt{1+t^2})(1+t^2)^{-s/2}$, $dw=|z''|dt$;
convergence because $s>1$. Oddness: $K_\Omega(-w,-z'')=-K_\Omega(w,z'')$ and $w\mapsto-w$. The $\theta''$-derivative of the
integrand is $\le\|\Omega\|_{C^1}(1+t^2)^{-(s+1)/2}$.
(b) Let $\phi\in C^\infty_c(\mathbb R)$ be even with $\int\phi=1$ and put
$K(w,z'')=\omega(z''/|z''|)\,|z''|^{-s}\phi(w/|z''|)$ for $z''\ne0$, $K(w,0)=0$. It is homogeneous of degree $-s$, odd
($\phi$ even, $\omega$ odd), and vanishes near every $(w,0)$, $w\ne0$ (there $|w|/|z''|\to\infty$), so it is smooth on
$\mathbb R^d\setminus\{0\}$; and $\int K(w,z'')dw=\omega(\theta'')|z''|^{1-s}$.
(c) By Lemma 1.1(c) with $\Phi_{R,R'}(x)=\phi_1(x_1/R)\phi''(x''/R')$ ($\phi_1,\phi''$ Lipschitz cut-offs equal to $1$ on
the unit balls), $\langle T_\Omega(f\nu),1\rangle_\nu=\lim_{R'}\lim_R\langle T_\Omega(f\nu),\Phi_{R,R'}\rangle_\nu$. The pairing
with $\Phi_{R,R'}$ is an absolutely convergent integral; integrate first in $(x_1,y_1)$. With $z''=x''-y''$, $w=x_1-y_1$,
$A=g(y'')\phi''_{R'}(x'')$, $B=\phi''_{R'}(y'')g(x'')$ and using $K(y_1-x_1,z'')=-K(x_1-y_1,-z'')$, the inner integral is
$$I_R(x'',y'')=\tfrac12\iint\chi(y_1)\phi_1(x_1/R)\big[K(w,z'')A+K(w,-z'')B\big]dx_1dy_1 .$$
*Uniform majorant.* Split $K(w,z'')A+K(w,-z'')B=\frac12K^e(A-B)+\frac12K^o(A+B)$ with
$K^e=K(w,z'')-K(w,-z'')$ and $K^o(w,z'')=K(w,z'')-K(-w,z'')$ (odd in $w$). Since $|A-B|=2|H_{g,\phi''_{R'}}|\le C|z''|$
and $\int_{\mathbb R}|K(w,z'')|dw\le c_s\|\Omega\|_\infty|z''|^{1-s}$, the first part is $\le C|z''|^{2-s}$. For the second,
antisymmetrize in $(x_1,y_1)$: it equals $\frac12\iint[\chi(y_1)\phi_1(x_1/R)-\chi(x_1)\phi_1(y_1/R)]K^o(w,z'')$. If
$\operatorname{supp}\chi\subset[-L,L]$ and $R\ge2L$, the bracket vanishes unless $x_1$ or $y_1$ lies in $[-L,L]$; it is
$\le\|\chi'\|_\infty|w|$ when both $|x_1|,|y_1|\le R$, and otherwise $|w|\ge R/2$. Hence the second part is
$\le C_L\int_{\mathbb R}\min(|w|,1)(w^2+|z''|^2)^{-s/2}dw\le C(1+|z''|^{2-s}+\log_+(1/|z''|))$, times $|A+B|$, which is bounded
and supported in a compact set (for fixed $R'$). All three functions $1,|z''|^{2-s},\log_+(1/|z''|)$ are locally
$\nu'\otimes\nu'$-integrable because $\nu'$ is $(s-1)$-nice (e.g. $\int_{B(x,\rho)}|x-y|^{2-s}d\nu'(y)\le(1+|s-2|)\Lambda'\rho$).
*Limit.* As $R\to\infty$, $I_R\to\frac12(\int\chi)[\widetilde K(z'')A+\widetilde K(-z'')B]=(\int\chi)\widetilde K(x''-y'')H_{g,\phi''_{R'}}(x'',y'')$.
By dominated convergence $\lim_R\langle T_\Omega(f\nu),\Phi_{R,R'}\rangle_\nu=(\int\chi)\langle T_{\widetilde\Omega}(g\nu'),\phi''_{R'}\rangle_{\nu'}$.
Let $R'\to\infty$ and use Lemma 1.1(c) on $\mathbb R^{d-1}$ ($\nu'$ is diffuse with restricted growth for degree $-(s-1)$
kernels).
(d) Take $f=\chi_N\otimes g$, $h=\chi_N\otimes\gamma$, $\chi_N=\chi(\cdot/N)$, $\chi\in C^\infty_c$ even. Both terms of
$H_{f,h}$ carry the factor $\chi_N(x_1)\chi_N(y_1)$, so by Fubini
$\langle T_\Omega(f\nu),h\rangle_\nu=\iint H_{g,\gamma}(x'',y'')\Big[\int_{\mathbb R}K(w,x''-y'')a_N(w)dw\Big]d\nu'd\nu'$ with
$a_N(w)=\int\chi_N(x_1)\chi_N(x_1-w)dx_1=N\,a_1(w/N)$, $|a_1|\le a_1(0)=\|\chi\|_2^2$. Divide by
$\|\chi_N\|_2^2=N\|\chi\|_2^2$: the bracket tends to $\widetilde K(x''-y'')$, with majorant $c_s|x''-y''|^{1-s}$, and
$|H_{g,\gamma}|\le C|x''-y''|$ on a compact set; dominated convergence gives
$\langle T_\Omega(f\nu),h\rangle_\nu/\|\chi_N\|_2^2\to\langle T_{\widetilde\Omega}(g\nu'),\gamma\rangle_{\nu'}$, while
$\|f\|_{L^2(\nu)}\|h\|_{L^2(\nu)}=\|\chi_N\|_2^2\|g\|\|\gamma\|$. $\square$

**Corollary 4.2 (dimension reduction).** If $s>1$ and $\mathcal L^1\otimes\nu'\in\mathcal R_{\hom}(d,s)$ then
$\nu'\in\mathcal R_{\hom}(d-1,s-1)$. More generally, if $k<s$, $V$ is a $k$-dimensional subspace, $W$ a complement, and
$\nu=\mathcal L^k|_V\otimes\nu'\in\mathcal R_{\hom}(d,s)$ ($\nu'$ on $W$), then (after the linear identification
$V\oplus W\cong\mathbb R^k\times\mathbb R^{d-k}$) $\nu'\in\mathcal R_{\hom}(d-k,s-k)$.

*Proof.* [proved] Given mean-zero $g$ and an odd smooth $\omega$ on $S^{d-2}$, pick $\Omega$ with $\widetilde\Omega=\omega$
(Prop. 4.1(b)) and $\chi$ with $\int\chi=1$; Prop. 4.1(c) gives $\langle T_\omega(g\nu'),1\rangle_{\nu'}=0$. $C^1$ kernels follow
by density and Lemma 1.1(a). For $k>1$ apply Lemma 3.1 (to make $V\perp W$ coordinate subspaces) and induct, using
$s-j>1$ for $j<k$. $\square$

### 4.4 A new partial case (bounded product measures)

**Theorem 4.3.** Let $d\ge3$, $s\in(1,d-1)\setminus\mathbb Z$, $k=\lfloor s\rfloor$. Let $\nu$ be a nice measure invariant
under all translations along some $k$-dimensional subspace $V$, reflectionless (JN II sense) for every $K_\Omega$, and
such that the bilinear forms of all $T_\Omega$, $\|\Omega\|_{C^1}\le1$, are bounded on $L^2(\nu)\times L^2(\nu)$ by a common
constant $M$. Then $\nu=0$.

*Proof.* [conditional on: (PT) Prat–Tolsa, Ann. Acad. Sci. Fenn. Math. 40 (2015), Theorem 1.1 (statement verified in
the journal PDF, definition of reflectionless **including** $L^2$ boundedness of $R^s_\mu$ via uniformly bounded
truncations); (I1) for a measure with growth, bilinear-form boundedness of a smooth CZ kernel implies uniform
boundedness of the truncated operators (non-homogeneous Cotlar-type inequality; standard, not re-verified here);
(I2) for such bounded operators the PT condition (1.3) coincides with the JN II reflectionless condition (standard,
JN I §3; not re-verified)]
A measure invariant under translations along $V$ is $\mathcal L^k|_V\otimes\nu'$ (disintegration as in Lemma 3.3). By Lemma
3.1 we may assume $V=\mathbb R^k\times\{0\}$ (bounded linear changes keep all hypotheses with new constants, since
$\Omega\mapsto\Omega^A$ maps $C^1$-balls to $C^1$-balls). By Cor. 4.2 (applied $k$ times), $\nu'$ is $(s-k)$-nice on
$\mathbb R^{d-k}$ and reflectionless for every odd homogeneous kernel of degree $-(s-k)$, in particular for every
component of the $(s-k)$-Riesz kernel; by Prop. 4.1(d) (applied $k$ times, together with (b)) the bilinear forms of
these components are bounded on $L^2(\nu')$. As $s-k\in(0,1)$ and $\nu'$ has no atoms, (I1), (I2) and (PT) give
$\nu'=0$, hence $\nu=0$. $\square$

*Comment.* This is the homogeneous analogue of the last step of P108 (Prop. 8.1 + §9: blow-ups are unions of flat
$k$-planes, then a dimension count). In P108 the flat structure comes from ball-localized kernels; here it is
assumed. Without the boundedness hypothesis Theorem 4.3 reduces exactly to the base case BC of §7.

---------------------------------------------------------------------------------------------------------------------

## 5. Two-half-products are products

**Proposition 5.1 (half-product rigidity).** Let $s>1$, let $\nu'_\pm$ be $(s-1)$-nice measures on $\mathbb R^{d-1}$ and
$$\nu=\mathcal L^1|_{(0,\infty)}\otimes\nu'_+ +\mathcal L^1|_{(-\infty,0)}\otimes\nu'_- .$$
If $\nu$ is reflectionless (JN II sense) for every $K_\Omega$, $\Omega$ odd smooth, then $\nu'_+=\nu'_-$.

*Proof.* [proved] Put $\sigma'=\nu'_+-\nu'_-$. If $\nu'_+=0$ exchange the roles of the two half-spaces below (reflect
$x_1\mapsto-x_1$, Lemma 3.1); if both vanish there is nothing to prove. So assume $\nu'_+\ne0$.

*Step 1 (test functions).* Fix $a\in C^\infty_c((1,2))$, $b\in\operatorname{Lip}_0(\mathbb R^{d-1})$, $\delta\in(0,\frac12)$, and
let $f=a\otimes b-\tau_\delta(a\otimes b)$, $\tau_\delta\varphi(x)=\varphi(x-\delta e_1)$. Since $\nu$ is invariant under
translation by $\delta e_1$ on $\{x_1>\delta\}$, $f\nu=m-m_{+\delta}$ where $m=(a\otimes b)\nu$ and $m_{+\delta}$ is its
translate by $\delta e_1$. In particular $\int f\,d\nu=0$.

*Step 2 (the pairing equals a slab integral).* With $F_\varepsilon=T_\varepsilon m$ (Lemma 1.1(b)),
$T_\varepsilon(f\nu)(x)=F_\varepsilon(x)-F_\varepsilon(x-\delta e_1)=O(\delta|x|^{-s-1})$ at infinity. For a cut-off $\phi_R$,
$$\int[F_\varepsilon(x)-F_\varepsilon(x-\delta e_1)]\phi_R\,d\nu=\int F_\varepsilon\phi_R\,d(\nu-\nu_{-\delta})+\int F_\varepsilon(x)[\phi_R(x)-\phi_R(x+\delta e_1)]\,d\nu_{-\delta}(x),$$
$\nu_{-\delta}=(x\mapsto x-\delta e_1)_\#\nu$. The last term is $O(\frac\delta R\cdot R^{-s}\cdot R^s)\to0$. A direct
computation gives $\nu-\nu_{-\delta}=-\chi_{[-\delta,0]}(x_1)\,dx_1\otimes\sigma'$. On the slab $x_1\in[-\delta,0]$ we have
$|x-y|\ge\frac12$ for $y\in\operatorname{supp}m$, so $F_\varepsilon=F:=T_\Omega m$ there for $\varepsilon<\frac12$, and
$|F(x)|\le C(1+|x''|)^{-s}$, which is $|\sigma'|$-integrable because $\nu'_\pm$ are $(s-1)$-nice. By Lemma 1.1(b),
$$\langle T_\Omega(f\nu),1\rangle_\nu=-\int_{-\delta}^0G(x_1)\,dx_1,\qquad G(x_1)=\int F(x_1,x'')\,d\sigma'(x'').$$
*Step 3 (vanishing on the interface).* Reflectionlessness for all $\delta\in(0,\frac12)$ and continuity of $G$ give
$G(0)=0$. By Fubini, $G(0)=\int a(y_1)\int b(y'')\,\Gamma_\Omega(y_1,y'')\,d\nu'_+(y'')\,dy_1$ with
$\Gamma_\Omega(y)=\int K_\Omega((0,x'')-y)\,d\sigma'(x'')$, continuous on $\{y_1\ge1\}$. As $a,b$ are arbitrary,
$\Gamma_\Omega=0$ on $[1,2]\times\operatorname{supp}\nu'_+$.
*Step 4 (realization).* Fix $y^0=(\frac32,y''_0)$ with $y''_0\in\operatorname{supp}\nu'_+$. As $x''$ ranges over
$\mathbb R^{d-1}$, $(0,x'')-y^0$ ranges over the hyperplane $\{z_1=-\frac32\}\not\ni0$. By Lemma 3.4 every
$h\in C^\infty_c(\mathbb R^{d-1})$ is of the form $x''\mapsto K_\Omega((0,x'')-y^0)$, so $\int h\,d\sigma'=0$ for all such $h$, i.e.
$\sigma'=0$. $\square$

**Corollary 5.2.** If a nice two-half-product $\nu\ne0$ (in some direction, after an affine change) lies in
$\mathcal R_{\hom}(d,s)$, $s>1$, then $\mathcal R_{\hom}(d-1,s-1)\ne\{0\}$. In particular a nonzero fixed point of the
compression semiflow in $\mathcal R_{\hom}(d,s)$ produces a nonzero element of $\mathcal R_{\hom}(d-1,s-1)$. [proved:
Prop. 5.1, Lemma 3.3, Cor. 4.2; $\nu'_\pm$ are $(s-1)$-nice because $\nu$ is nice, as in §4]

**Corollary 5.3 (new partial case, $s\in(1,2)$).** Let $d\ge3$, $s\in(1,2)$. There is no nonzero nice two-half-product
on $\mathbb R^d$ that is reflectionless for every $K_\Omega$ and has uniformly bounded bilinear forms for
$\|\Omega\|_{C^1}\le1$. [conditional on (PT), (I1), (I2) as in Theorem 4.3; Prop. 5.1 + Theorem 4.3 with $k=1$]

*Remark (what the proof of 5.1 really uses).* Only (i) local translation invariance of $\nu$ along $e_1$ on both sides
of a hyperplane $H$, (ii) one point of $\operatorname{supp}\nu$ off $H$, and (iii) the full class of odd homogeneous
kernels through Lemma 3.4. A single kernel (e.g. Riesz) would only give one linear condition on $\sigma'$; the class
gives all of $C^\infty_c(H)^*$. This is the mechanism by which "all homogeneous kernels" replaces the ball-localized
kernels of P108 Lemma 8.2, but it needs a translation-invariant structure to start from.

---------------------------------------------------------------------------------------------------------------------

## 6. No-go lemmas (why the known proofs do not transfer)

**Lemma N1 (random signs only give angular square functions).** If $\Omega_1,\dots,\Omega_m\in\mathcal O^1$ have disjoint
supports and $\|\Omega_j\|_{C^1}\le\frac12$, then (H$_{\hom}$) gives
$\sum_j\|T_{\Omega_j,\varepsilon}f\|^2_{L^2(\mu)}\le C_0^2\|f\|^2_{L^2(\mu)}$. [proved: $\|\sum_j\pm\Omega_j\|_{C^1}\le1$ and average
over signs.] Every operator involved is homogeneous of degree $-s$, so this inequality is invariant under
renormalized dilations of $\mu$; it cannot produce the scale-localized square function (3.1) of P108. The P108 §3
route (signs $\varepsilon_n$ over dyadic scales) is unavailable inside the class. [failed, as a route]

**Lemma N2 (negative symmetrization on collinear triples).** For a kernel $K$ put
$p_K(x_1,x_2,x_3)=\sum_{\sigma\in S_3}K(x_{\sigma(2)}-x_{\sigma(1)})K(x_{\sigma(3)}-x_{\sigma(1)})$. For $K=K_\Omega$ and collinear
points $x_i=x_0+t_ie$ ($|e|=1$, $t_1<t_2<t_3$, $u=t_2-t_1$, $v=t_3-t_2$):
$$p_{K_\Omega}=2\,\Omega(e)^2\,(uv(u+v))^{-s}\big[u^s+v^s-(u+v)^s\big].$$
Hence for $s>1$, $p_{K_\Omega}<0$ on collinear triples in every direction with $\Omega(e)\ne0$ (and nearby), for every
nonzero $\Omega$; the same holds for sums $\sum_jp_{K_{\Omega_j}}$ (vector kernels). [proved; direct computation using
$K(-te)=-\Omega(e)t^{-s}$; checked numerically in `code_A/checks.py`] So the Melnikov–Verdera/MPV curvature identity
$\int|T_\varepsilon\mu|^2d\mu=\frac13\iiint p_K+O(\|\mu\|)$ never has a sign in the class when $s>1$: the curvature method
(MPV, Prat, Prat–Tolsa) cannot start. [failed, as a route]

**Lemma N3 (no homogeneous Lévy-type maximum principle for $s<d-1$).** Let $0<s<d-1$, $\Omega\in\mathcal O^1$ smooth,
$\Omega\ne0$, and let $L$ be the Fourier multiplier with an even symbol $\ell$, continuous on $\mathbb R^d\setminus\{0\}$
and homogeneous of degree $\beta\in(0,2]$. If $LK_\Omega$ is supported in $\{0\}$ then $\ell\,m_\Omega\equiv0$ on
$S^{d-1}$, where $\widehat{K_\Omega}(\xi)=m_\Omega(\xi/|\xi|)|\xi|^{s-d}$; if moreover $\ell$ is a Lévy–Khintchine
exponent, $L=0$.

*Proof.* [proved] $\ell\,\widehat{K_\Omega}$ is locally integrable ($\beta+s-d>-d$) and, as the Fourier transform of a
distribution supported at $0$, equals a polynomial $P$; $P$ is odd and homogeneous of degree $\beta+s-d$. A nonzero
odd homogeneous polynomial has odd degree $\ge1$, so $P\ne0$ forces $\beta\ge d+1-s>2$, impossible. So $P=0$, i.e.
$\ell m_\Omega=0$. $m_\Omega$ is smooth, odd and $\not\equiv0$ (the map $\Omega\mapsto m_\Omega$ is injective), so $\ell=0$ on an
open cone. A Lévy–Khintchine exponent $\langle A\xi,\xi\rangle+\int(1-\cos\langle\xi,y\rangle)d\Pi(y)$ vanishing on an open set
forces $A=0$ and $\Pi=0$. $\square$
For $s\in(d-1,d)$, $\beta=d+1-s\in(1,2)$ works for the Riesz kernel: this is the fractional Laplacian behind JN II
Lemma "sharmon" and the JNRT maximum principle. N3 excludes only homogeneous positivity-preserving operators, not every
conceivable maximum principle.

**Remark N4 (other failed transfers).** [failed]
(i) Radial modulation: kernels $K_\Omega(x)\psi(|x|)$, $\psi$ non-constant, are not in the span of $\mathcal K_s$ (wrong
homogeneity; Mellin variables $|x|^{-s+i\tau}$ are not available at fixed real degree).
(ii) Plane-wave/projection reduction to one dimension: projections $\pi_{\theta\#}\nu$ of infinite nice measures with
$s>1$ are not locally finite (slabs have infinite mass), so the formal identity is meaningless.
(iii) Products, slices, projections and liftings keep the codimension $d-s>1$ (§4 lowers $(d,s)$ to $(d-1,s-1)$), so no
reduction reaches the solved range $(d'-1,d')$.

---------------------------------------------------------------------------------------------------------------------

## 7. The smallest missing lemmas, and what they would give

**(ML$(d,s)$) Translation-invariant blow-ups.** *If $\mathcal R_{\hom}(d,s)\ne\{0\}$, then $\mathcal R_{\hom}(d,s)$ contains
a nonzero two-half-product (in some direction, after an affine change).*

**(BC$(d',s')$), $s'\in(0,1)$. Base case without boundedness.** *$\mathcal R_{\hom}(d',s')=\{0\}$.* (Known only with the
extra hypothesis that $R^{s'}_\nu$ is bounded on $L^2(\nu)$: Prat–Tolsa 2015. JN II does not claim the unbounded
version, even for the Riesz kernel alone.)

**Theorem 7.1.** Let $d\ge3$, $s\in(1,d-1)\setminus\mathbb Z$, $k=\lfloor s\rfloor$. If ML$(d-j,s-j)$ holds for
$0\le j<k$ and BC$(d-k,s-k)$ holds, then RH$_{\hom}(d,s)$ holds, and therefore (Q2-$p$) holds (Cor. 2.2).
[conditional on ML, BC; the deduction is proved: Cor. 5.2 applied $k$ times, each level has $s-j>1$ and
codimension $d-s$; nonvanishing and niceness pass down because $\nu=\mathcal L^1\otimes\nu'$ with $\nu\ne0$ nice forces
$\nu'\ne0$ $(s-1)$-nice]

For $d=3$, $s\in(1,2)$ this needs only ML$(3,s)$ and BC$(2,s-1)$.

*Bounded variant.* Replacing $\mathcal R_{\hom}$ by its subclass with uniformly bounded bilinear forms, BC becomes
Prat–Tolsa (Theorem 4.3 / Cor. 5.3), and the chain needs only a bounded version ML$^b$. But then the output (rigidity
of bounded nice reflectionless measures) does **not** feed JN II Prop. 3.2, whose blow-ups lose operator bounds
(§2, Remark 2). Whether a JNRT-type architecture (blow-ups at cubes of density $\gtrsim1$, which keep operator norms)
can use the bounded rigidity is open.

**Evidence and partial progress on ML.**
1. [proved] The compression semiflow $\Phi_\tau$ preserves $\mathcal R_{\hom}$, keeps orbits uniformly nice, has weak
   limit points in $\mathcal R_{\hom}$, and its fixed points are exactly the two-half-products (§3). ML would follow
   from: (a) some $\nu\in\mathcal R_{\hom}\setminus\{0\}$, direction $e$ and base point with
   $\limsup_{L\to\infty}L^{-1}\nu(\text{tube of radius }1\text{ and length }L)>0$ (non-vanishing of $\omega$-limits), and
   (b) an $\omega$-limit set of $\Phi$ containing a fixed point. Obstruction to (b): the class is **not convex**
   (the pairing is quadratic in $\nu$), so Cesàro averaging along the flow leaves the class; $\omega$-limit sets could
   be periodic orbits (measures discretely self-similar under one-directional compression).
2. [heuristic] Cones. If $\nu\in\mathcal R_{\hom}$ is $s$-homogeneous ($\nu(\lambda E)=\lambda^s\nu(E)$), every blow-up at
   a point $p\ne0$ of $\operatorname{supp}\nu$ at scales $r/|p|\to0$ is invariant under translations along $p/|p|$,
   whatever the normalization, hence a product; with a nice nonzero normalization (choose $\varepsilon$-regular cubes
   of the transverse measure on $S^{d-1}$ at scales $\to0$, as in JN II §6) this yields
   $\mathcal R_{\hom}(d-1,s-1)\ne\{0\}$. Unchecked step: existence of such regular cubes at arbitrarily small scales
   (fails if the transverse measure is "uniform", in which case one must blow up elsewhere).
3. In P108 the analogous step is Prop. 8.1 (smoothly reflectionless measures are unions of flat $k$-planes). ML is the
   exact homogeneous substitute for Lemma 8.2 there; Prop. 5.1 shows that **once** a translation-invariant structure
   exists, the full homogeneous class propagates it (via Lemma 3.4) as efficiently as ball-localized kernels do.
4. Purely geometric arguments cannot give (a): for product-Cantor measures of dimension $s\in(1,d-1)$ tube masses are
   $o(L)$ in every direction. ML must use reflectionlessness.

**Formal reformulation (heuristic, for the record).** Formally $\nu\in\mathcal R^0_{\hom}$ iff for $p,q\in\operatorname{supp}\nu$
the odd parts of $\sigma_p-\sigma_q$ vanish, where $\sigma_p$ is the push-forward of $|y-p|^{-s}d\nu(y)$ under
$y\mapsto(y-p)/|y-p|$ (both divergent; only differences make sense weakly). At a vertex of an $s$-homogeneous
$\nu$ this formally forces the angular measure to be **even** (the suggested angle). Lemma 3.4 is the rigorous form of
"odd parts of projections from a point off a hyperplane determine measures on that hyperplane". This loses all radial
(scale) information, which is why ML is needed.

---------------------------------------------------------------------------------------------------------------------

## 8. Numerics

`code_A/checks.py` (run: `python3 checks.py`, under 1 s) [numerical]:
- Lemma N2 formula, 200 random odd $\Omega$ on $S^2$ per $s\in\{0.5,1.3,1.7,2.5\}$: max relative error $\le1.3\cdot10^{-12}$;
  sign negative in all trials for $s>1$.
- Prop. 4.1(a) ($\widetilde\Omega$ formula, oddness): max relative error $\le2.2\cdot10^{-12}$ ($s=1.3,1.7$).
- Prop. 4.1(b) (surjectivity construction): max relative error $\le5.5\cdot10^{-12}$.
- Lemma 3.4 (realization kernel odd, homogeneous, equal to $h$ on $H$): max error $\le10^{-15}$.
These only check formulas; they carry no weight for ML or BC.

---------------------------------------------------------------------------------------------------------------------

## 9. Claims ledger (constructor A)

| id | statement | tag | where |
|---|---|---|---|
| A1.1 | continuity in $\Omega$; smooth-truncation and cut-off formulas for the pairing | [proved] | Lemma 1.1 |
| A2.1 | RH$_{\hom}$ $\Rightarrow$ finite vector subfamily is Wolff-rigid | [proved] (uses JN II Cor. "reflweaklim") | Lemma 2.1 |
| A2.2 | RH$_{\hom}$ $\Rightarrow$ (Q2-$p$) | [conditional on RH$_{\hom}$] (JN II Prop. 3.2 cited) | Cor. 2.2 |
| A3.1 | affine invariance, niceness bounds | [proved] | Lemma 3.1 |
| A3.2 | compressions uniformly nice; semiflow preserves $\mathcal R_{\hom}$ | [proved] | Lemma 3.2 |
| A3.3 | fixed points = two-half-products | [proved] | Lemma 3.3 |
| A3.4 | realization lemma | [proved] | Lemma 3.4 |
| A4.1 | product identity, surjectivity, bilinear transfer | [proved] | Prop. 4.1 |
| A4.2 | $\mathcal L^k\otimes\nu'\in\mathcal R_{\hom}(d,s)\Rightarrow\nu'\in\mathcal R_{\hom}(d-k,s-k)$ | [proved] | Cor. 4.2 |
| A4.3 | bounded $k$-plane-invariant members of $\mathcal R_{\hom}$ vanish ($k=\lfloor s\rfloor$) | [conditional on PT, I1, I2] | Thm. 4.3 |
| A5.1 | half-product rigidity $\nu'_+=\nu'_-$ | [proved] | Prop. 5.1 |
| A5.3 | bounded two-half-products in $\mathcal R_{\hom}$ vanish, $s\in(1,2)$ | [conditional on PT, I1, I2] | Cor. 5.3 |
| A6.1 | N1 angular square function only | [proved] / route [failed] | §6 |
| A6.2 | N2 negative collinear symmetrization for $s>1$ | [proved] / route [failed] | §6 |
| A6.3 | N3 no homogeneous Lévy operator with $LK_\Omega$ supported at $0$ for $s<d-1$ | [proved] | §6 |
| A7.1 | ML + BC $\Rightarrow$ RH$_{\hom}$ $\Rightarrow$ (Q2-$p$) | [conditional on ML, BC] | Thm. 7.1 |
| A7.2 | ML for cones | [heuristic] | §7 item 2 |
| A8 | formula checks | [numerical] | §8 |

**Main remaining gap.** ML (produce a translation-invariant, i.e. two-half-product, element from any nonzero element
of $\mathcal R_{\hom}$: the homogeneous replacement for P108 Lemma 8.2) and BC (rigidity for $s'\in(0,1)$ without
assuming $L^2$ boundedness). Even with both, the conclusion is the $\mathbb W_p$ bound for some large $p$, not the sharp
$\mathcal W_2$ bound of Q2; the sharp bound would additionally need the JNRT Part II non-existence step for the
homogeneous class (Route A in `NOTE.md` §4).
