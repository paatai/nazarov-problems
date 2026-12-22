Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): bodies of constant width of small volume in high dimensions

Input: `blind_statements_A.md` (md5 fc6892efe72d44c8ce29aa08f2d057f9) and `/tmp/work/RULES_BLIND2.md`. Nothing else of the target folder was opened, no sheet, no other note of the repository on constant width, no git history. (From a file listing in an earlier task I knew the names of some files of the folder, not their contents.) Started 22 December 2026, 03:21 PT. First version with all proofs 03:44 PT, final version 03:58 PT.

## 0. Verdicts

| Claim | Verdict | What is proved here |
|---|---|---|
| Theorem 1: $r_{kn}\le(8n)^{1/n}r_n$, the limit exists, $r_\infty\le(8n)^{1/n}r_n$ | **VALID** | complete proof (Section 2); the factor can be replaced by $(6n^{1/4})^{1/n}$ for finite $k$ and by $3^{1/n}$ in the limit |
| Theorem 2: $r_\infty\ge\frac{14\sqrt2}{25}=0.79195\ldots$ | **VALID** | complete proof (Section 4) of the stronger bound $r_\infty\ge0.795$ |
| Theorem 3: $\lim_NV_N(w)^{1/N}$ exists for every $w\in(0,\pi)$ | **VALID** | complete proof (Section 3); moreover $V_{N+1}(w)\le V_N(w)$ |
| Proposition 4: $r_\infty=\inf_{n,K}\Theta(K)$ | **VALID** | complete proof (Section 2) |

No correction of the statements is necessary. The black boxes that are really used: Meissner's completion theorem, the Brunn–Minkowski inequality, Jung's theorem. The logarithmic concavity of the Gaussian measure, the Poincaré inequality on the sphere and the area formula for Lipschitz maps are not needed: Section 3 uses the Brunn–Minkowski inequality directly, and Section 4 works in Gaussian space with Hermite expansions (short proofs are included) and with the change of variables for a smooth diffeomorphism.

---

## 1. Conventions and standard facts

$|\cdot|$ is the Euclidean norm and also the Lebesgue measure. For a body $K\subset\mathbb R^n$ of constant width $2$ let $F_K(z)=\max_{q\in K}|z-q|$; $F_K$ is convex and $1$-Lipschitz.

**(1.1)** $|p-q|\le2$ for $p,q\in K$, and $K=\{z:F_K(z)\le2\}$.
*Proof.* $\langle p-q,u\rangle\le h_K(u)+h_K(-u)=2$ for unit vectors $u$. So $F_K\le2$ on $K$. Let $z\notin K$, $p$ the point of $K$ nearest to $z$ and $u=\frac{z-p}{|z-p|}$; then $\langle p,u\rangle=h_K(u)$. Let $q\in K$ with $\langle q,-u\rangle=h_K(-u)$. Then $\langle p-q,u\rangle=2$ and $|p-q|\le2$, so $q=p-2u$ and $|z-q|=|z-p|+2>2$. $\square$

**(1.2)** We translate $K$ so that the smallest ball that contains $K$ is $B(0,R)$. By Jung's theorem $R^2\le\frac{2n}{n+1}<2$; also $R\ge1$. If $|z|\le2-R$, then $|z-q|\le2$ for all $q\in K$; so $B(0,2-R)\subset K$, and $r_n\ge2-\sqrt2>\frac12$.

**(1.3)** $\kappa_n=\pi^{n/2}/\Gamma(\frac n2+1)$ and $\Gamma(x+1)=\sqrt{2\pi x}\,(\frac xe)^xe^{\vartheta/(12x)}$, $0<\vartheta<1$, for $x>0$. So
$$\frac{e^{-1/(6n)}}{\sqrt{\pi n}}\Big(\frac{2\pi e}n\Big)^{n/2}\le\kappa_n\le\frac1{\sqrt{\pi n}}\Big(\frac{2\pi e}n\Big)^{n/2}.$$

---

## 2. Products: Theorem 1 and Proposition 4

For $t>0$ let $I_K(t)=\int_{\mathbb R^n}e^{t(4-F_K(y)^2)}dy$. It is finite, since $F_K(y)\ge|y|-R$.

**Lemma 2.1.** For every body $K\subset\mathbb R^n$ of constant width $2$, every $k\ge1$ and $t>0$: $r_{kn}^{kn}\kappa_{kn}\le k^{-kn/2}I_K(t)^k$.

*Proof.* Let $A=\{k^{-1/2}(q_1,\dots,q_k):q_i\in K\}\subset(\mathbb R^n)^k$. For $p,q\in K^k$, $\frac1k\sum|p_i-q_i|^2\le4$. So $A$ has diameter $2$, and by Meissner's theorem there is a body $M\supset A$ of constant width $2$ in $\mathbb R^{kn}$. By (1.1) $|m-a|\le2$ for $m\in M$, $a\in A$. Write $m=k^{-1/2}(y_1,\dots,y_k)$ and take the maximum over $a\in A$; the maximum over the $q_i$ can be taken separately, so
$$M\subset\Big\{k^{-1/2}(y_1,\dots,y_k):\ \sum_{i=1}^kF_K(y_i)^2\le4k\Big\}.$$
Hence $r_{kn}^{kn}\kappa_{kn}\le|M|\le k^{-kn/2}\int\prod_ie^{t(4-F_K(y_i)^2)}dy=k^{-kn/2}I_K(t)^k$. $\square$

**Lemma 2.2.** For every $K$ there is $t\in[\frac n4,\frac{n}{4(2-\sqrt2)}]$ with $I_K(t)\le(e^{-4t}+4\sqrt{\pi t})\,|K|\le5.64\sqrt n\,|K|$.

*Proof.* Let $v(s)=|\{F_K\le s\}|^{1/n}$ for $s\ge R$. The sets $\{F_K\le s\}$, $s\ge R$, are compact, convex and not empty, and $(1-\lambda)\{F_K\le s\}+\lambda\{F_K\le s'\}\subset\{F_K\le(1-\lambda)s+\lambda s'\}$. By the Brunn–Minkowski inequality $v$ is concave on $[R,\infty)$. $v(2)=|K|^{1/n}>0$ by (1.1). Let $\beta$ be a supergradient at $2$, i.e. $v(s)\le v(2)+\beta(s-2)$ for $s\ge R$ (note $R<2$). For $s=R$ we get $0\le v(2)-\beta(2-R)$, so $\frac\beta{v(2)}\le\frac1{2-R}\le\frac1{2-\sqrt2}$. As $\{F_K\le s\}\supset B(0,s-R)$ we have $v(s)\ge\kappa_n^{1/n}(s-R)$; letting $s\to\infty$ we get $\beta\ge\kappa_n^{1/n}$, and $\kappa_n^{1/n}\ge v(2)$, because $B^n=\frac12(K-K)$ and hence $\kappa_n\ge|K|$ by the Brunn–Minkowski inequality. Put $t=\frac{n\beta}{4v(2)}$. Then for $s\ge R$
$$|\{F_K\le s\}|\le|K|\Big(1+\frac{4t}n(s-2)\Big)^n\le|K|\,e^{4t(s-2)},$$
and for $s<R$ the left side is $0$. Since $e^{-tF^2}=\int_F^\infty2ts\,e^{-ts^2}ds$,
$$I_K(t)=\int_0^\infty2ts\,e^{t(4-s^2)}|\{F_K\le s\}|\,ds\le|K|\int_0^\infty2ts\,e^{-t(s-2)^2}ds\le|K|\big(e^{-4t}+4\sqrt{\pi t}\big);$$
in the last step $s=2+v$ and $\int_{-2}^\infty2tv\,e^{-tv^2}dv=e^{-4t}$, $\int_{\mathbb R}4t\,e^{-tv^2}dv=4\sqrt{\pi t}$. Finally $4\sqrt{\pi t}\le4\,(\frac\pi{4(2-\sqrt2)})^{1/2}\sqrt n\le4.64\sqrt n$. $\square$

**Lemma 2.3.** $r_{m+1}\le(8\sqrt m)^{1/(m+1)}r_m$ for $m\ge1$.

*Proof.* Let $K\subset\mathbb R^m$ have constant width $2$ and $|K|=r_m^m\kappa_m$, and let $M\supset K\times\{0\}$ be a body of constant width $2$ in $\mathbb R^{m+1}$. For $(z,\zeta)\in M$ we have $F_K(z)^2+\zeta^2\le4$, so $z\in K$ and $|\zeta|\le2$. Hence $r_{m+1}^{m+1}\kappa_{m+1}\le4|K|=4r_m^m\kappa_m$. By $\Gamma(x+\frac12)\le\sqrt x\,\Gamma(x)$ (logarithmic convexity) with $x=\frac m2+1$, $\frac{\kappa_m}{\kappa_{m+1}}=\frac{\Gamma(x+\frac12)}{\sqrt\pi\,\Gamma(x)}\le\big(\frac{m+2}{2\pi}\big)^{1/2}\le\sqrt m$. With $r_m\ge\frac12$ we get $r_{m+1}^{m+1}\le4\sqrt m\,r_m^m\le8\sqrt m\,r_m^{m+1}$. $\square$

**Proof of Theorem 1.** Let $K\subset\mathbb R^n$ be a body with $|K|=r_n^n\kappa_n$. By Lemmas 2.1 and 2.2 and by (1.3)
$$r_{kn}^{kn}\le(5.64\sqrt n)^k\,r_n^{kn}\,\frac{\kappa_n^k}{k^{kn/2}\kappa_{kn}}\le(5.64\sqrt n)^k\,r_n^{kn}\,\frac{\sqrt{\pi kn}\;e^{1/(6kn)}}{(\pi n)^{k/2}},$$
because the powers of $2\pi e$ cancel. As $5.64/\sqrt\pi\le3.19$,
$$r_{kn}\le\Big(3.19\,(\pi kn)^{1/(2k)}e^{1/(6k^2n)}\Big)^{1/n}r_n .\tag{2.1}$$
For $k\ge2$, $(\pi k)^{1/(2k)}\le(2\pi)^{1/4}\le1.59$ (the function $\frac{\log(\pi k)}{2k}$ decreases for $\pi k>e$), $n^{1/(2k)}\le n^{1/4}$ and $e^{1/(6k^2n)}\le1.05$. So $r_{kn}\le(6n^{1/4})^{1/n}r_n\le(8n)^{1/n}r_n$. For $k=1$ the inequality is trivial.

*The limit.* Fix $n$. Every integer $m\ge n$ is $m=kn+i$ with $0\le i<n$. By Lemma 2.3 $r_m\le r_{kn}\prod_{l=0}^{i-1}(8\sqrt{kn+l})^{1/(kn+l+1)}$, and the product tends to $1$ as $k\to\infty$, uniformly in $i<n$. So
$$\limsup_{m\to\infty}r_m\le\limsup_{k\to\infty}r_{kn}\le(8n)^{1/n}r_n .$$
This holds for all $n$, and $(8n)^{1/n}\to1$. Hence $\limsup_mr_m\le\liminf_nr_n$: the limit $r_\infty$ exists, and $r_\infty\le(8n)^{1/n}r_n$. $\square$

*Remark.* If $k\to\infty$ in (2.1) with the bound of Lemma 2.2 kept in the form $e^{-n}+4\sqrt{\pi t}$, one obtains $r_\infty^n\le\big(\frac{e^{-n}}{\sqrt{\pi n}}+\frac2{(2-\sqrt2)^{1/2}}\big)r_n^n\le3\,r_n^n$.

**Proof of Proposition 4.** *Upper bound.* Let $K\subset\mathbb R^n$ and $t>0$ be arbitrary. By Lemma 2.1 $r_{kn}\le k^{-1/2}\kappa_{kn}^{-1/(kn)}I_K(t)^{1/n}$. By (1.3) $\sqrt m\,\kappa_m^{1/m}\to\sqrt{2\pi e}$ as $m\to\infty$, so $k^{-1/2}\kappa_{kn}^{-1/(kn)}\to\big(\frac n{2\pi e}\big)^{1/2}$ as $k\to\infty$. Hence $r_\infty\le\big(\frac n{2\pi e}\big)^{1/2}I_K(t)^{1/n}$, and the infimum over $t$ gives $r_\infty\le\Theta(K)$.
*Lower bound.* Let $K_n\subset\mathbb R^n$ have the volume $r_n^n\kappa_n$. By Lemma 2.2 and (1.3)
$$\Theta(K_n)\le\Big(\frac n{2\pi e}\Big)^{1/2}\big(5.64\sqrt n\,\kappa_n\big)^{1/n}r_n\le(5.64\sqrt n)^{1/n}r_n\to r_\infty .$$
So $\inf\Theta\le r_\infty$. $\square$

---

## 3. The sphere: Theorem 3

Let $w\in(0,\pi)$, $w_0=\min(w,\pi-w)\in(0,\frac\pi2]$, $c_0=\cos w_0\in[0,1)$, and $a_0=c_0$ if $w\le\frac\pi2$, $a_0=0$ if $w>\frac\pi2$; so $0\le a_0\le c_0$. For a compact non-empty $K\subset S^{N-1}$ let
$$G_K(y)=\min_{q\in K}\langle y,q\rangle\qquad(y\in\mathbb R^N).$$
$G_K$ is concave, positively homogeneous of degree $1$, $1$-Lipschitz, and $G_K(y)\le|y|$. A set $K\in\mathcal C_N(w_0)$ is closed, non-empty (the empty set does not satisfy the definition), $K=\{x\in S^{N-1}:G_K(x)\ge c_0\}$, and its polar is $K^*=\{x\in S^{N-1}:G_K(x)\ge0\}$. So in both cases
$$V_N(w)=\inf\big\{\nu_N(\{G_K\ge a_0\}):K\in\mathcal C_N(w_0)\big\}.\tag{3.1}$$

**(3.2) Completion.** *Every $A\subset S^{N-1}$ with $\langle p,q\rangle\ge c_0$ for all $p,q\in A$ is contained in some $M\in\mathcal C_N(w_0)$.* By Zorn's lemma there is a maximal set $M\supset A$ with this property. If $\langle x,q\rangle\ge c_0$ for all $q\in M$, then $M\cup\{x\}$ has the property too, so $x\in M$. The converse inclusion is the property itself. In particular $\mathcal C_N(w_0)\ne\emptyset$.

**(3.3) Monotonicity.** *$V_{N+1}(w)\le V_N(w)$.* Let $K\in\mathcal C_N(w_0)$ and $M\in\mathcal C_{N+1}(w_0)$ with $M\supset K\times\{0\}$. If $x=(x',\xi)\in S^N$, $x'\ne0$ and $G_M(x)\ge a_0$, then $G_K(x')\ge a_0\ge0$, so $G_K(\frac{x'}{|x'|})\ge\frac{a_0}{|x'|}\ge a_0$. If $x$ is uniformly distributed on $S^N$, then $\frac{x'}{|x'|}$ is uniformly distributed on $S^{N-1}$. So $\nu_{N+1}(G_M\ge a_0)\le\nu_N(G_K\ge a_0)$.

**(3.4) The maximum of $G_K$.** *For $K\in\mathcal C_n(w_0)$, $g_0:=\max_{|u|\le1}G_K(u)$ satisfies $g_0-c_0\ge\frac{1-c_0}{2(n+1)}=:d_n$.* Let $q_0$ be the point of the compact convex set $\operatorname{conv}K$ nearest to $0$. By Carathéodory's theorem $q_0=\sum_{i\le n+1}\alpha_iq_i$, $q_i\in K$, $\alpha_i\ge0$, $\sum\alpha_i=1$, so $|q_0|^2=\sum\alpha_i\alpha_{i'}\langle q_i,q_{i'}\rangle\ge c_0+(1-c_0)\sum\alpha_i^2\ge c_0+\frac{1-c_0}{n+1}>0$. As $\langle q,q_0\rangle\ge|q_0|^2$ for $q\in\operatorname{conv}K$, $G_K(q_0/|q_0|)\ge|q_0|$; so $g_0\ge|q_0|$. Hence $g_0^2-c_0^2\ge\frac{1-c_0}{n+1}$, and $g_0+c_0\le2$. In particular $\nu_n(G_K\ge a_0)>0$, so $V_n(w)>0$ (the bound (3.4) and the Lipschitz constant $1$ give a cap in $\{G_K\ge a_0\}$ whose radius depends only on $n$ and $w$).

**Proposition 3.1.** For every $w$ and $n$ there is $\Pi_n<\infty$ with $\Pi_n^{1/n}\to1$ as $n\to\infty$ and
$$\limsup_{k\to\infty}V_{kn}(w)^{1/(kn)}\le\big(\Pi_nV_n(w)\big)^{1/n}.$$

*Proof.* *Step 1 (products).* Let $K\in\mathcal C_n(w_0)$, $N=kn$, $A=\{k^{-1/2}(q_1,\dots,q_k):q_i\in K\}\subset S^{N-1}$. The inner product of two points of $A$ is a mean value of numbers $\ge c_0$. Let $M\in\mathcal C_N(w_0)$, $M\supset A$. Then $G_M(x)\le G_A(x)=k^{-1/2}\sum_{i=1}^kG_K(x_i)$ for $x=(x_1,\dots,x_k)\in(\mathbb R^n)^k$. So $V_N(w)\le\nu_N(U\cap S^{N-1})$ with the cone $U=\{x:\sum G_K(x_i)\ge a_0\sqrt k\,|x|\}$.
For a cone, $\nu_N(U\cap S^{N-1})=|U\cap B(0,\sqrt k)|/(k^{N/2}\kappa_N)$, and $|U\cap B(0,\sqrt k)|\le2\,|\{x\in U:(1-\frac1N)\sqrt k\le|x|\le\sqrt k\}|$, because $(1-\frac1N)^N\le\frac1e\le\frac12$. Put $a_1=(1-\frac1N)a_0$. Then
$$V_N(w)\le\frac2{k^{N/2}\kappa_N}\Big|\Big\{x:\sum|x_i|^2\le k,\ \sum G_K(x_i)\ge a_1k\Big\}\Big|\le\frac2{k^{N/2}\kappa_N}\Big(\int_{\mathbb R^n}e^{\lambda(G_K(y)-a_1)-\mu(|y|^2-1)}dy\Big)^k\tag{3.5}$$
for all $\lambda,\mu>0$.

*Step 2 (the choice of $\lambda,\mu$).* For $\rho\ge0$, $a\in\mathbb R$ let $W(\rho,a)=|\{y\in\mathbb R^n:|y|\le\rho,\ G_K(y)\ge a\}|$. The set is non-empty if and only if $a\le g_0\rho$. By the concavity of $G_K$ and the Brunn–Minkowski inequality $\omega=W^{1/n}$ is concave on the convex cone $\mathcal D=\{(\rho,a):\rho\ge0,a\le g_0\rho\}$; it is non-decreasing in $\rho$, non-increasing in $a$, and $\omega(l\rho,la)=l\,\omega(\rho,a)$ for $l>0$. The point $(1,a_1)$ is an interior point of $\mathcal D$ by (3.4), and $\omega_1:=\omega(1,a_1)>0$. So there are $\mu',\lambda'\ge0$ with
$$\frac{\omega(\rho,a)}{\omega_1}\le1+\mu'(\rho-1)-\lambda'(a-a_1)\qquad((\rho,a)\in\mathcal D).$$
With $(\rho,a)=l(1,a_1)$, $l\to1$ from both sides: $1=\mu'-\lambda'a_1$. With $(\rho,a)=(1,g_0)$: $0\le1-\lambda'(g_0-a_1)$. So $\lambda'\le\frac1{d_n}$ and $\mu'\le1+\frac1{d_n}$. As $\rho-1\le\frac12(\rho^2-1)$ and $1+z\le e^z$, with $\mu_0=\frac12n\mu'$ and $\lambda_0=n\lambda'$
$$W(\rho,a)\le W(1,a_1)\,e^{\mu_0(\rho^2-1)-\lambda_0(a-a_1)}\qquad\text{for all }\rho\ge0,\ a\in\mathbb R .\tag{3.6}$$
Let $\lambda=\lambda_0+1$, $\mu=\mu_0+1$. Since $e^{-\mu|y|^2}=\int_{|y|}^\infty2\mu\rho e^{-\mu\rho^2}d\rho$ and $e^{\lambda G}=\int_{-\infty}^G\lambda e^{\lambda a}da$, the integral in (3.5) is
$$\int_0^\infty\!\!\int_{-\infty}^{\rho}2\mu\rho\,\lambda\,e^{-\mu(\rho^2-1)+\lambda(a-a_1)}W(\rho,a)\,da\,d\rho\le2\mu\lambda W(1,a_1)\int_0^\infty\!\!\int_{-\infty}^\rho\rho\,e^{-(\rho^2-1)+(a-a_1)}da\,d\rho\le C\mu\lambda W(1,a_1)$$
with the absolute constant $C=2e\int_0^\infty\rho e^{-\rho^2+\rho}d\rho$. Put $\Pi_n=C\big(\frac n2(1+\frac1{d_n})+1\big)\big(\frac n{d_n}+1\big)$. This does not depend on $K$ and $k$, and it is a polynomial in $n$ for fixed $w$.

*Step 3 (the limit $k\to\infty$).* As $k\to\infty$, $a_1\uparrow a_0$ and $W(1,a_1)\downarrow W(1,a_0)$, since $\{G_K\ge a_0\}=\bigcap_{a<a_0}\{G_K\ge a\}$. By (1.3) $k^{-1/2}\kappa_{kn}^{-1/(kn)}\to(\frac n{2\pi e})^{1/2}$. So (3.5) gives
$$\limsup_kV_{kn}(w)^{1/(kn)}\le\Big(\frac n{2\pi e}\Big)^{1/2}\big(\Pi_nW(1,a_0)\big)^{1/n}\le\big(\Pi_n\,\nu_n(G_K\ge a_0)\big)^{1/n},$$
because $W(1,a_0)\le|\{|y|\le1:G_K(y)\ge a_0|y|\}|=\kappa_n\nu_n(G_K\ge a_0)$ (here $a_0\ge0$ is used) and $\kappa_n\le(\frac{2\pi e}n)^{n/2}$. Take the infimum over $K$. $\square$

**Proof of Theorem 3.** Let $\Lambda_n=\limsup_kV_{kn}(w)^{1/(kn)}$. For $N=kn+i$, $0\le i<n$, (3.3) gives $V_N^{1/N}\le(V_{kn}^{1/(kn)})^{kn/N}$, and $\frac{kn}N\to1$ as $N\to\infty$. So $\limsup_NV_N^{1/N}\le\Lambda_n\le(\Pi_nV_n(w))^{1/n}$ for every $n$. Now let $n\to\infty$ along a sequence on which $V_n^{1/n}$ tends to its lower limit. $\square$

*The equivalent form.* $\sigma_n(w)=\big(V_{n+1}(w)/\nu_{n+1}(\text{cap of radius }\frac w2)\big)^{1/n}$, and $\nu_{n+1}(\text{cap of radius }\frac w2)^{1/n}\to\sin\frac w2\in(0,1)$ for $w<\pi$. So $\lim\sigma_n(w)=\lim_NV_N(w)^{1/N}/\sin\frac w2$. (That $\mathcal C_N(w)$ consists of the bodies of constant width $w$ is quoted in the statements file and is only needed for this reformulation.)

*The limit is positive.* If $w\ne\frac\pi2$, then $c_0>0$ and by the proof of (3.4) $g_0\ge\sqrt{c_0}>a_0$. As $G_K$ is $1$-Lipschitz, $\{G_K\ge a_0\}$ contains a cap whose radius depends only on $w$. If $w=\frac\pi2$, the cone $\mathcal K$ over $K=K^*$ is self-dual, so $x=\pi(x)-\pi(-x)$ with the metric projection $\pi$ to $\mathcal K$ (Moreau), and $B^N\subset(\mathcal K\cap B^N)-(\mathcal K\cap B^N)$. By the Rogers–Shephard inequality $\nu_N(K)\ge4^{-N}$.

---

## 4. The lower bound: Theorem 2

*Idea.* Let $x(\nu)$ be the boundary point of $K$ with the outer normal $\nu$ and $y(\nu)=x(\nu)-\nu$. Constant width means that $y$ is even; the derivative of $y$ is symmetric, odd, and has norm $\le1$. For almost all directions $\nu$ (in high dimension) the points $q\in K$ satisfy $\langle-\nu,q\rangle\le1+o(1)$, $|q|^2\le2$ (Jung) and $|q-x(\nu)|\le2$. The first two facts show that $r\nu\in K$ for $r^2+2r=2$; this is Schramm's bound $\sqrt3-1$. We use also the third one, and we take averages of $x(\nu')$ over $\nu'$ near a cone around $\nu$. This gives a map $\nu\mapsto a\nu+b\,(\text{average of }y)$ into $K$ for almost all $\nu$ with an explicit $a>\sqrt3-1$. Its Jacobian determinant is controlled, because the derivative of $y$ is odd (so pairs $\nu,-\nu$ give factors $a^2-b^2\lambda^2$), and because averaging makes the derivative small. It is convenient to replace the sphere by Gaussian space.

### 4.1 Set-up

Let $n\ge5$, let $K\subset\mathbb R^n$ be a body of constant width $2$ whose smallest enclosing ball is $B(0,R)$, $R^2<2$, and $\hat K=\sqrt nK$. Let $h=h_K$ and $g(x)=h(x)-|x|$. As $h(x)+h(-x)=2|x|$, $g$ is odd, and $|x|\pm g(x)$ are the convex functions $h(\pm x)$. On a ball that has distance $\varrho>0$ from $0$ the function $\frac{|x|^2}{2\varrho}-|x|$ is convex, so $\frac{|x|^2}{2\varrho}\pm g$ are convex there. Two convex functions whose sum is $|x|^2/\varrho$ are differentiable, and their gradients are Lipschitz with the constant $\frac2\varrho$ (mollify). Hence $g\in C^{1,1}_{loc}(\mathbb R^n\setminus\{0\})$; $D^2g(x)$ exists for almost all $x$, it is symmetric, and $-D^2|x|\le D^2g(x)\le D^2|x|$. For $x\ne0$ put
$$e(x)=\sqrt n\,\frac x{|x|},\qquad Y(x)=\sqrt n\,\nabla g(x),\qquad X(x)=\sqrt n\,\nabla h(x)=e(x)+Y(x),\qquad D(x)=DY(x)=\sqrt n\,D^2g(x).$$
These functions are homogeneous of degree $0$, resp. $-1$ for $D$. $X(x)$ is the point of $\hat K$ with the outer normal $x$. So for all $x\neq0$
$$|q-X(x)|\le2\sqrt n\quad(q\in\hat K),\qquad|X(x)|\le\sqrt{2n},\qquad\langle Y(x),e(x)\rangle=\frac{n\,g(x)}{|x|},\tag{4.1}$$
$$Y(-x)=Y(x),\qquad D(-x)=-D(x),\qquad D(x)x=0,\qquad\|D(x)\|\le\frac{\sqrt n}{|x|}.\tag{4.2}$$

### 4.2 Gaussian averages

$G,Q,P$ are standard Gaussian vectors in $\mathbb R^n$, $Q$ and $P$ independent, $\gamma$ is their law. Fix $s\in(0,1)$, $c=\sqrt{1-s^2}$, and let $T_sf(Q)=\mathbb E_Pf(sQ+cP)$. Since $sQ+cP$ is standard Gaussian, $\mathbb E\,T_sf(Q)=\mathbb Ef(G)$. 

*Hermite expansions.* Let $H_\alpha$, $\alpha\in\mathbb N_0^n$, be the normalized Hermite polynomials, an orthonormal basis of $L^2(\gamma)$, with $\partial_iH_\alpha=\sqrt{\alpha_i}H_{\alpha-e_i}$ and $T_sH_\alpha=s^{|\alpha|}H_\alpha$. For $f\in L^2(\gamma)$ let $f=\sum_{m\ge0}f_m$, where $f_m$ is the part with $|\alpha|=m$. If $f$ is even, $f_m=0$ for odd $m$. Let $f\in L^2(\gamma)$ be weakly differentiable with $\nabla f\in L^2(\gamma)$. Integration by parts gives $\mathbb E[\partial_if\,H_\beta]=\sqrt{\beta_i+1}\;\mathbb E[f\,H_{\beta+e_i}]$. Hence
$$\mathbb E|\nabla f|^2=\sum_mm\,\mathbb Ef_m^2\ \Big(\text{so }\operatorname{Var}f(G)\le\mathbb E|\nabla f(G)|^2\Big),\qquad T_sf=\sum_ms^mf_m,\qquad\nabla T_sf=s\,T_s\nabla f .$$
We use this for the components of $Y$, $e$, for $|X|^2$ and for $g$. The first three are bounded, locally Lipschitz outside $0$, and their derivatives are at most $C|x|^{-1}$; since $n\ge3$, these are in $L^2(\gamma)$, and they are the weak derivatives on $\mathbb R^n$ (cut off a ball of radius $\delta$ around $0$; the boundary term is $O(\delta^{n-1})$). $T_sf$ is smooth, so the last identity holds at every point. Let
$$q_m=\tfrac1n\,\mathbb E|Y_m(G)|^2\ (m=0,2,4,\dots),\qquad\tau=\sum_mq_m=\tfrac1n\mathbb E|Y(G)|^2 .$$

**(4.3)** $\frac1n\mathbb E|X(G)|^2=1+\tau$, because $\mathbb E\langle Y,e\rangle=0$ by (4.1), $g$ being odd. So $\tau\le1$.
**(4.4)** $\sum_mm\,q_m=\frac1n\mathbb E\|D(G)\|_{HS}^2\le\frac{n-1}n\,\mathbb E\frac n{|G|^2}=\frac{n-1}{n-2}$, because $D(x)$ has rank at most $n-1$.
**(4.5)** $T_sY$ is smooth and even, $D(T_sY)=sT_sD$ is symmetric and odd, $\frac1n\mathbb E|T_sY(Q)|^2=\sum s^{2m}q_m$ and $\frac1n\mathbb E\|sT_sD(Q)\|_{HS}^2=\sum m\,s^{2m}q_m$.
**(4.6)** $\|T_sD(Q)\|\le\mathbb E_P\frac{\sqrt n}{|sQ+cP|}\le\frac1c\big(\frac n{n-3}\big)^{1/2}$ for all $Q$; and for $0<\epsilon\le\frac1{10}$ and $n\ge n_0(\epsilon,s)$, $\|T_sD(Q)\|\le1+2\epsilon$ if $(1-\epsilon)n\le|Q|^2\le2n$.

*Proof of (4.6).* If $P'$ is the projection of $P$ to $Q^\perp$, then $|sQ+cP|\ge c|P'|$ and $\mathbb E|P'|^{-2}=\frac1{n-3}$. This is the first bound. Let $\mathsf L=|sQ+cP|^2$, $(1-\epsilon)n\le|Q|^2\le2n$. Then $\mathbb E_P\mathsf L=s^2|Q|^2+c^2n\ge(1-\epsilon)n$ and $\operatorname{Var}_P\mathsf L=4s^2c^2|Q|^2+2c^4n\le4n$. So $\mathbb P_P(\mathsf L<(1-2\epsilon)n)\le\frac4{\epsilon^2n}$, and by the Cauchy–Schwarz inequality $\mathbb E_P(n/\mathsf L)^{1/2}\le(1-2\epsilon)^{-1/2}+\frac1c(\frac n{n-3})^{1/2}(\frac4{\epsilon^2n})^{1/2}$; $(1-2\epsilon)^{-1/2}\le1+\frac32\epsilon$. $\square$

### 4.3 Points of $\hat K$

Let $a>0$, $0<b\le1$ and
$$Z(Q)=aQ+b\,T_sY(Q),\qquad w(Q)=aQ-b\,T_se(Q),$$
$$nJ(Q)=|Z(Q)|^2+2(1-b)n+b\big(4n-T_s(|X|^2)(Q)\big)+2\sqrt n\,h(-w(Q)).$$

**Lemma 4.1.** $\max_{q\in\hat K}|q-Z(Q)|^2\le nJ(Q)$. So $Z(Q)\in\hat K$ if $J(Q)\le4$.

*Proof.* $X=e+Y$ gives $Z=b\,T_sX(Q)+w(Q)$. For $q\in\hat K$
$$|q-Z|^2=|Z|^2+(1-b)|q|^2+b\big(|q|^2-2\langle q,T_sX(Q)\rangle\big)-2\langle q,w(Q)\rangle .$$
Here $|q|^2\le2n$. Next, $|q|^2-2\langle q,T_sX\rangle=T_s\big(|q-X|^2-|X|^2\big)\le4n-T_s(|X|^2)$ by (4.1), and $-\langle q,w\rangle\le h_{\hat K}(-w)=\sqrt n\,h(-w)$. The second statement is (1.1). $\square$

**Lemma 4.2.** Let $bs\le a\le2$ and $A=2+b(2s-1)+\sum_mq_m\,(b-b^2s^{2m})$. Then
$$\mathbb EJ(Q)\le4+(a^2+2a-A)+\frac3{\sqrt n},\qquad\operatorname{Var}J(Q)\le\frac{C_s}n,$$
where $C_s$ depends only on $s$.

*Proof.* *The mean.* $T_sY$ is even, so $\mathbb E\langle Q,T_sY(Q)\rangle=0$ and $\mathbb E|Z|^2=n(a^2+b^2\sum s^{2m}q_m)$. By (4.3) $\mathbb ET_s(|X|^2)=n(1+\tau)$. $w$ is an odd function of $Q$ and $g$ is odd, so $\mathbb Eg(w(Q))=0$ and $\mathbb Eh(-w)=\mathbb E(|w|-g(w))=\mathbb E|w|$. The function $T_s$ of the identity map is $sQ$; so $\mathbb E|T_se(Q)-sQ|\le\mathbb E|e(G)-G|=\mathbb E\big||G|-\sqrt n\big|\le\sqrt2$, because $\mathbb E(|G|-\sqrt n)^2=2\sqrt n(\sqrt n-\mathbb E|G|)$ and $(\mathbb E|G|)^2=n-\operatorname{Var}|G|\ge n-1$. Hence $\mathbb E|w|\le(a-bs)\sqrt n+\sqrt2$. Altogether
$$\mathbb EJ\le a^2+b^2\sum s^{2m}q_m+2(1-b)+b(3-\tau)+2(a-bs)+\frac{2\sqrt2}{\sqrt n}=4+a^2+2a-A+\frac{2\sqrt2}{\sqrt n}.$$
*The variance.* By the Gaussian Poincaré inequality $\operatorname{Var}(nJ)\le\mathbb E|\nabla(nJ)|^2$ ($nJ$ is locally Lipschitz). $C$ denotes constants that depend only on $s$. By (4.6) $\|DZ\|=\|a+bsT_sD\|\le C$, and $|Z|\le a|Q|+3\sqrt n$; so $|\nabla|Z|^2|\le C(|Q|+\sqrt n)$. $\|D^2h(x)\|\le\frac2{|x|}$ gives $|\nabla|X|^2|\le2\sqrt{2n}\cdot\frac{2\sqrt n}{|x|}$, and with the proof of (4.6) $|\nabla T_s(|X|^2)|\le C\sqrt n$. $h$ is Lipschitz with the constant $R\le\sqrt2$, and $\|DT_se\|=s\|T_sDe\|\le C$ because $\|De(x)\|\le\frac{\sqrt n}{|x|}$; so $|\nabla(\sqrt n\,h(-w))|\le C\sqrt n$. Hence $\operatorname{Var}(nJ)\le Cn$. $\square$

### 4.4 The volume

**Proposition 4.3.** Let $0<s<1$, $0<b\le1$, $a_0>\frac{bs}c$ and $\eta>0$. There is $n_0$ such that for all $n\ge n_0$ and all $K\subset\mathbb R^n$ of constant width $2$ the following holds. Let $A$ be as in Lemma 4.2, $a_*=\sqrt{1+A}-1$ and $\theta=\sum_{m\ge2}m\,s^{2m-2}q_m$. If $a_*\ge a_0$, then
$$\frac1n\log\frac{|K|}{\kappa_n}\ge\log a_*-\frac\theta2\,\log\frac{a_*^2}{a_*^2-b^2s^2}-\eta .$$

*Proof.* By (4.3) $A\le2+b(2s-1)+b\le4$, so $a_*\le\sqrt5-1$. By (4.4) $\theta\le\frac{n-1}{n-2}\le2$. Let $\eta_1,\epsilon>0$ be small and $a=a_*-\eta_1$. Then $a^2+2a\le A-2\eta_1$. All statements "for large $n$" below are uniform in $K$.

*Most $Q$ are good.* By Lemma 4.2 $\mathbb EJ\le4-\eta_1$ for large $n$, so $\mathbb P(J(Q)>4)\le\frac{C_s}{\eta_1^2n}$. Let
$$E=\{Q:\ J(Q)\le4,\ J(-Q)\le4,\ (1-\epsilon)n\le|Q|^2\le2n\}.$$
$E=-E$ and $\gamma(E)\to1$. By Lemma 4.1 $Z(E)\subset\hat K$.

*$Z$ is injective.* Let $\Phi(Q)=\frac a2|Q|^2+\frac bs\,T_s(\sqrt n\,g)(Q)$. Then $\nabla\Phi=aQ+bT_sY=Z$ and $D^2\Phi=a+bs\,T_sD$, which is at least $a-\frac{bs}c(\frac n{n-3})^{1/2}>0$ on all of $\mathbb R^n$ for small $\eta_1$ and large $n$, by (4.6). So $\Phi$ is smooth and strictly convex, and $Z=\nabla\Phi$ is a diffeomorphism of $\mathbb R^n$ onto an open set. Hence
$$|\hat K|\ge|Z(E)|=\int_E\det D^2\Phi\,dQ=(2\pi)^{n/2}\int_Ee^{|Q|^2/2}\det D^2\Phi\;d\gamma .$$

*The determinant.* By Jensen's inequality for the probability measure $\gamma(E)^{-1}\gamma|_E$, and $|Q|^2\ge(1-\epsilon)n$ on $E$,
$$\log\frac{|\hat K|}{(2\pi e)^{n/2}}\ge\log\gamma(E)-\frac{\epsilon n}2+\frac1{\gamma(E)}\int_E\log\det(a+bs\,T_sD)\,d\gamma .$$
$T_sD$ is odd and $E=-E$; so the last integral equals $\frac12\int_E\log\det\big(a^2-(bs\,T_sD)^2\big)d\gamma$. Let $\lambda_i$ be the eigenvalues of $sT_sD(Q)$. For $Q\in E$, $|\lambda_i|\le s_1:=s(1+2\epsilon)$ by (4.6), and $bs_1<a$. The function $z\mapsto\log(a^2-b^2z)$ is concave, so for $0\le\lambda^2\le s_1^2$
$$\log(a^2-b^2\lambda^2)\ge\log a^2-\frac{\lambda^2}{s_1^2}\,\ell_1,\qquad\ell_1=\log\frac{a^2}{a^2-b^2s_1^2}.$$
By (4.5) $\mathbb E\sum\lambda_i^2=n\sum ms^{2m}q_m=ns^2\theta$. So the integral is at least $\gamma(E)\,n\log a-\frac12n\theta\,\ell_1$, and
$$\frac1n\log\frac{|\hat K|}{(2\pi e)^{n/2}}\ge\log a-\frac{\theta\,\ell_1}{2\gamma(E)}-\frac\epsilon2+\frac{\log\gamma(E)}n .$$
Finally $|\hat K|=n^{n/2}|K|$ and $\kappa_n\le(\frac{2\pi e}n)^{n/2}$ give $\frac{|K|}{\kappa_n}\ge\frac{|\hat K|}{(2\pi e)^{n/2}}$. As $a_*\in[a_0,\sqrt5-1]$, $a_0>bs$ and $\theta\le2$, the right-hand side differs from that of the Proposition by less than $\eta$ if $\eta_1$ and $\epsilon$ are small and then $n$ is large. $\square$

### 4.5 Proof of Theorem 2

Let $s=b=\frac7{10}$. Then $\frac{bs}c=\frac{0.49}{\sqrt{0.51}}<0.687$. Put $A_0=2+b(2s-1)=2.28$, $a_0=\sqrt{3.28}-1=0.8110\ldots$ and $g_2=\frac12(b-b^2s^4)=0.2911755$. For all $K$, $A\ge A_0$ (as $b\le1$), so $a_*\ge a_0$, and Proposition 4.3 applies.

*$\theta$ and $A$.* For even $m\ge2$ we have $m\,s^{2m-2}\le\frac{s^2}{g_2}(b-b^2s^{2m})$: for $m=2$ this is an equality, and $\frac{s^2}{g_2}>1.68$; for $m=4$ the left side is $4s^6<0.471$ and $b-b^2s^8>0.67$; from $m$ to $m+2$ the left side is multiplied by $\frac{m+2}ms^4<1$ for $m\ge4$, and the right side increases. Hence $\theta\le\frac{s^2}{g_2}(A-A_0)$. Also $\theta\le s^2\sum mq_m\le s^2\frac{n-1}{n-2}$. Let $v=\min(1,\theta/s^2)$. Then
$$A\ge A_0+g_2v,\qquad\theta\le s^2v+\frac{s^2}{n-2}.$$
*The bound.* Let $a(v)=\sqrt{1+A_0+g_2v}-1$ and $\ell_0=\log\frac{a_0^2}{a_0^2-b^2s^2}$. The right-hand side in Proposition 4.3 is increasing in $a_*$ and decreasing in $\theta$, and $a_*\ge a(v)\ge a_0$; so it is at least
$$\log a(v)-\tfrac12s^2\ell_0\,v-\frac{\ell_0}{n-2}-\eta .$$
$v\mapsto\log a(v)-\frac12s^2\ell_0v$ is concave on $[0,1]$, so it is at least the minimum of its values at $v=0$ and $v=1$. These are $\log a_0$, $a_0>0.811$, and $\log\big(a(1)(1-\frac{0.2401}{a_0^2})^{0.245}\big)$ with $a(1)=\sqrt{3.5711755}-1>0.8897$ and $(1-\frac{0.2401}{a_0^2})^{0.245}>0.8946$; the product is $>0.7959$. So $\liminf r_n\ge0.7959$, hence
$$r_\infty\ge0.795>\frac{14\sqrt2}{25}=0.79195\ldots>\sqrt3-1 .\qquad\square$$

---

## 5. Checks

Scripts and outputs are in `code_blind_A/` (no proof depends on them).

1. *Lemma 4.1.* For $K\subset\mathbb R^2$ with $h=1+\frac18\cos3\varphi$ and $K\subset\mathbb R^3$ with $g=\frac{x_1x_2x_3}{2|x|^2}$, and 300 random choices of $s,a,b,Q$ each, $nJ(Q)-\max_{q\in\hat K}|q-Z(Q)|^2$ was positive in all cases ($T_s$ was replaced by the mean over a finite sample; the inequality is true for every averaging measure).
2. *Proposition 4.3.* The bodies with $h(x)=|x|+\kappa\sum_ix_i|x_i|/(2|x|)$, $0\le\kappa\le\frac23$, have constant width $2$ in every dimension, since the eigenvalues of $D^2g$ on $x^\perp$, $|x|=1$, are at most $\frac32\kappa$ in modulus. Their volume radius for $n\to\infty$ can be computed from $|K|/\kappa_n=\int h\det(D^2h|_{x^\perp})d\nu$: it is $0.995$, $0.980$, $0.954$, $0.943$ for $\kappa=0.2,0.4,0.6,\frac23$. The lower bounds of Proposition 4.3 (best $s,b$) are $0.838,0.839,0.843,0.844$.
3. *Proposition 4.* $\Theta=1.117$ for the interval, $1.065$ for the disc, $1.006$ for the Reuleaux triangle; all are larger than $r_\infty$, as they must be. The inequality of Lemma 2.2 was confirmed in these cases.
4. *The known upper bound.* For $C=\{x\ge0,|x|\le\sqrt2\}$, which has diameter $2$, every body $M\supset C$ of constant width $2$ lies in $C'=\{F_C\le2\}=\{|x|^2+2\sqrt2|x_-|\le2\}$. The volume radius of $C'$ tends to $0.89071$. This is the constant quoted in the statements file, so the normalizations agree, and $0.795<0.891$. (In the literature it is shown that $C'$ itself has constant width $2$, so $M=C'$.)
5. *Special cases.* $n=1$: $r_1=1$, Theorem 1 is trivial. $k=1$: trivial. Theorem 3 for $w=\frac\pi2$: $V_1=\frac12$, $V_2=\frac14$ (quarter circle), $V_N\le2^{-N}$ (orthant), in agreement with (3.3). $w\to\pi$ and $w\to0$ need no separate treatment, since $w$ is fixed.
6. *Is Theorem 2 trivial?* No. For $M\supset C$ as in 4 the radius of $M$ in almost all directions, seen from the centre of the smallest ball, is $\sqrt3-1+o(1)$ (it is at most that of $C'$, and at least $\sqrt3-1-o(1)$ by Schramm's argument). So no argument that only looks at typical directions can improve $\sqrt3-1$; the gain has to come from exponentially rare directions. In Section 4 it does: the points $Z(Q)$ have rare directions, and the price is the determinant.

## 6. Remarks

1. *Factor in Theorem 1.* The proof gives $r_{kn}\le(6n^{1/4})^{1/n}r_n$ and $r_\infty\le3^{1/n}r_n$. The second inequality is a bound from below, $r_n\ge3^{-1/n}r_\infty$; nothing is proved on the speed with which $r_n$ approaches $r_\infty$ from above.
2. *A short proof of $r_\infty>\sqrt3-1$.* Without averaging ($s=1$, $Z=aQ+bY(Q)$; instead of (4.4) only $\|D(x)\|\le\sqrt n/|x|$ is used) the same argument, with a small change in the proof of the injectivity near $Q=0$, gives $r_\infty\ge(a^2-b^2)^{1/2}$ for $a^2+2a=2+b$, for instance $0.763$ for $b=0.21$. This already is larger than $\sqrt3-1$. The averaging is needed for $0.7919$.
3. *Optimization.* With the best $s,b$ for each sequence $(q_m)$ the method gives about $0.81$ (numerically, not proved here). I did not try to improve this.
4. *What Section 4 uses about $K$:* the diameter, Jung's theorem, the evenness of $Y$, and $\|D\|\le1$ on the sphere. The bound holds for every sequence of bodies $K_n$ of constant width $2$: $\liminf(|K_n|/\kappa_n)^{1/n}\ge0.7959$. The existence of the limit is not used.
5. *A lead for the sphere (not proved, not part of the claims, checked by nobody).* The method of Section 4 seems to work for widths $w>\frac\pi2$. Let $w_0=\pi-w$, $\kappa=\sin\frac{w_0}2$, $c=\cos w_0$, $K\in\mathcal C_n(w_0)$, $x(\nu)$ the point of $K$ nearest to $\nu\in S^{n-1}$, and $p$ the centre of the smallest cap that contains $K$. For most $\nu$ one expects $G_K(\nu)=-\kappa+o(1)$ and $x(\nu)=\kappa\nu+y(\nu)+o(1)$ with $y$ even, $|y|^2=1-\kappa^2$ and $\|Dy\|\le\kappa$; moreover $G_K(p)\ge\sqrt c$ by (3.4). Since $G_K$ is superadditive, $z=a\nu+b\,y(\nu)+e\,p$ lies in the cone over $K^*$ if $a\ge b\kappa$ and $bc-(a-b\kappa)\kappa+e\sqrt c\ge0$. As in 4.4 this would give $V_n(w)^{1/n}\ge(a^2-b^2\kappa^2)^{1/2}/|z|-o(1)$ with $|z|^2\le a^2+(b\sqrt{1-\kappa^2}+e)^2$. For $b=0$ this is the known bound by Schramm's method; at $w=\frac{2\pi}3$ it is $\sqrt{2/3}=0.8165$. With $a=1$, $b=0.35$ one gets $0.829$. According to Remark 5.5 of the paper of Hall, Prymak and Sujsuntinukul (Section 7) any exponential gain at $w=\frac{2\pi}3$ improves Schramm's upper bound $(\sqrt{3/2}+o(1))^n$ for Borsuk's numbers; $0.829$ would mean about $1.206^n$ instead of $1.225^n$. The numbers are in `code_blind_A/lead_sphere.py`; they do not contradict the known example. All this has to be written out and checked before it is used.

## 7. Literature

Search on 22 December 2026, 03:50–03:57 PT, after the first version with all proofs was on file: arXiv listings ("constant width", "Blaschke–Lebesgue", "diametrically complete"), web searches, and the works that cite the second and third paper below (Semantic Scholar). No result came from a copy of this repository.

* O. Schramm, *On the volume of sets having constant width*, Israel J. Math. 63 (1988), 178–182: $r_n\ge\sqrt{3+\frac2{n+1}}-1$; Problem 1 (is $r_n$ decreasing?); Problem 2: "Show that $\lim r_n$ exists and compute it."
* A. Arman, A. Bondarenko, F. Nazarov, A. Prymak, D. Radchenko, *Small volume bodies of constant width*, IMRN 2025, no. 4, rnaf020 (arXiv:2405.18501): $r_n<0.9$ for large $n$, with the constant $0.89071\ldots$ in Remark 1. As the lower bound they quote Schramm's.
* A. Hall, A. Prymak, C. Sujsuntinukul, *Exponential bounds for the spherical Blaschke–Lebesgue problem*, arXiv:2606.30960v2 (11 August 2026): bounds for the lower and the upper limit of $\sigma_n(w)$ for every $w\in(0,\pi)$. They write: "We note that existence of the limit $\lim_{n\to\infty}\sigma_n(w)$ is not known, which is also the case for the Euclidean situation (see [22, Problem 2])." Their lower bound tends to $\sqrt3-1$ as $w\to0$.
* D. Radchenko, *The solid angle of a self-dual cone*, Hexagon preprint 2612.02091v1 (14 December 2026): a self-dual cone in $\mathbb R^N$ has at least the fraction $2^{-N}$ of the sphere, with equality for orthants. So $V_N(\frac\pi2)=2^{-N}$, and for $w=\frac\pi2$ the limit in Theorem 3 is $\frac12$. (I read the statement and the outline, not the whole proof.)
* Bounds in dimensions three and four (arXiv:2606.01754, 2610.13964, and Hexagon preprints of December 2026) and necessary conditions for minimizers in $\mathbb R^n$ (B. Duan, D. Zhang, arXiv:2610.38257) do not touch the claims.

**Verdict.** As far as I can tell Theorem 1 (it settles the existence part of Schramm's Problem 2), Theorem 2, Proposition 4, and Theorem 3 for $w\ne\frac\pi2$ are new. For $w=\frac\pi2$ Theorem 3 follows from the preprint of 14 December 2026.
