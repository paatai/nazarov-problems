# Constructor P (sixteenth pass) — reflectionless-products (N060): (H1-loc) at a finite end of the support

Curated by Paata Ivanisvili

Sixteenth pass, 2026-12-11. Version 2 (complete; single pass). Everything here is UNAUDITED.
Tags: **[proved]**, **[conditional on X]**, **[numerical]**, **[failed]**. Constants are not chased.
Citations: `paper/reflectionless-products/main.tex` (version 13) by label, with the status recorded in the paper
(unmarked = confirmed by both checks; † = one check only). "O.x" = `constructor_O.md`.

## 0. Summary

Setting: $\nu$ is $k$-reflectionless, not a single atom, $S=\operatorname{supp}\nu$, $x=\inf S>-\infty$, $x\in A'$ (atoms accumulate at $x$
from the right). (The case $x=\sup S$ is the mirror image.) Target: (H1-loc) at $x$.

**Main result. Theorem P.5 [proved; single pass, unaudited]: (H1-loc) holds at every finite end of $S$ that lies in $A'$. With
cor:H1compact, every $k$-reflectionless measure satisfies (H1).** This is the reduction O.10 / rem:edge of the fifteenth pass with both of
its hypotheses proved:

* **P.3 [proved] ((E2), no stragglers).** For the window equilibrium of prop:edgewall† (free left end $\alpha>a$), the first particle of the
  discrete window minimizers tends to $\alpha$ as the mesh tends to $0$, so the discrete minimizers converge to $Q_{\rm eq}$ uniformly on $(0,u]$.
  Proof: force balance on the particles left of a threshold $t<\alpha$ (the strict inequality $F>\Pi$ left of $\alpha$ comes from the strict
  convexity of $P$), integrated over $t$.
* **P.4 [proved] (soft-edge integrability).** $\int(y-\alpha)^{-\beta}d\mu_{\rm eq}(y)\le F(\alpha)<\infty$.
* **Lemma P.7 [proved] (elementary).** A finite measure carried by $(c,d)$ whose field is a.e. constant on $(c,d)$ and which satisfies
  $\int(y-c)^{-\beta}d\nu_0<\infty$, $\int(d-y)^{-\beta}d\nu_0<\infty$ is zero (integrating the field near each endpoint gives $c_0=-R_0$ and $c_0=+L_0$).
* **P.8 [proved] ((E1′), soft-edge density).** $f_{\rm eq}(t)=O((t-\alpha)^{\beta/2})$ as $t\downarrow\alpha$. Proof: $\mu_{\rm eq}+\nu|_{\mathbb R\setminus\Omega}$ is $\sigma$-harmonic on
  $(\alpha,\alpha')$ and vanishes left of $\alpha$; the Poisson-extension part of the proof of lem:dirichlet† (which does not use (H1)) plus
  Lemma P.7 with P.4 (in place of (H1) and Theorem F) gives $f_{\rm eq}=P_O[\cdot]$ near $\alpha$, and the Poisson kernel gives the bound.
* **Theorem P.5**: thm:densitywindow, lem:semidiscrete†, thm:onesidedgap and prop:onesided(b),(c) are rerun with $a'=a$ and the non-compact
  quantile range $\mathcal U_0=(0,u_3]$, as audit O required: $\nu_{\rm na}\le C_0m_1$ on $(a,b')$, every atom $p\in(x,b')$ has an empty interval of
  length $\kappa_\beta w_p/C_0$ on one side, and $E((a,b'))<\infty$.

Further results:
* **P.1 [proved] (edge straddle bounds)**: $X_\Omega(t)\le F(x)\nu([x,t))$; $w_pL(p)\le F(x)\nu([x,p))$; $w_p\le F(x)(p-x)^\beta$; $\nu([x,x+r])\le Cr^\beta$; far
  pairs have finite energy. **P.2 [proved] (counting criterion)**: a direct elementary proof of (H1-loc) at $x$ when $\nu_{\rm na}$ has finite energy
  near $x$ and $\sum_{p\in A\cap(x,x+r)}\nu([x,p))<\infty$ (e.g. $\#(A\cap[t,x+r))=O((t-x)^{-\gamma})$, $\gamma<\beta$).
* **P.6 [proved]**: every self-similar $k$-reflectionless measure satisfies (H1) (cor:selfsimline† without its hypothesis on the atoms; the
  proof replaces prop:FE by cor:H1compact); so Theorem S holds without (H1), independently of P.5.

**[numerical]** (§9): in a model window, the first particle tends to the soft edge at the rate of the local spacing and the edge density
behaves like $\operatorname{dist}^{\beta/2}$, as P.3 and P.8 predict.

What remains: an audit (§8 lists the points to check first). No counterexample exists if P.5 is correct. **[failed]** routes: §7.

---

## 1. Setting and cited results

Throughout, $\nu$ is $k$-reflectionless and not a single atom, $c$ the constant of prop:WI, $S=\operatorname{supp}\nu$, $A$ the atoms,
$w_p=\nu(\{p\})$, $A'=\bar A\setminus A$, $E(I)=\iint_{I\times I}|k(t-\tau)|\,d\nu\,d\nu$. We fix $x=\inf S>-\infty$ with $x\in A'$. Then $x\notin A$
(thm:IPs: atoms are isolated points of $S$), $\nu(\{x\})=0$, $\nu((-\infty,x))=0$, and $\nu((x,p))>0$ for every $p>x$.

Cited (v13 labels; status from §subsec:verification of the paper):
* lem:goodwindow (good windows exist; $W^\Omega$ continuous, strictly decreasing on $[a,b]$, $C^\infty$ inside) — unmarked.
* lem:windowstraddle (window straddle identity; (iii) $X_\Omega\le X_\Omega^-\le Z_\Omega$, $X^+_\Omega\le Z_\Omega(\cdot+)$ everywhere) — unmarked.
* prop:windowdiscrete (discrete window problems: existence, KKT, comparison, convergence) — unmarked.
* thm:mergewindow (merging in a window) — unmarked.
* lem:windoweq (continuum window equilibrium: unique minimizer, $P\ge\ell$, support $[\alpha,\alpha']$, smooth density, uniform convergence of
  discrete minimizers on compacts of $(0,m_\Omega)$) — unmarked.
* thm:densitywindow (= Theorem 19.12) and its proof — unmarked.
* lem:atomid (= Lemma 20.1), prop:onesided (= Proposition 20.2; only the second inequality of (b) is †, and it is not used here),
  lem:riemannline, thm:onesidedgap (= Theorem 20.6), thm:H1interior, cor:H1compact (= Corollary 20.9) — unmarked; lem:pinned†, lem:semidiscrete†.
* prop:edgewall (= Proposition 20.10)† — audited VALID in `audit_hostile_O.md` §8 (as O.9).
* §subsec:poisson–§subsec:exterior: lem:derivative, lem:weyl (Poisson representation), lem:edge (no atom at an edge), lem:ext (Poisson
  extensions) — unmarked; lem:dirichlet† (only its first two paragraphs and the computation in (b), which do not use (H1), are used, in P.8).
* thm:IPs, thm:Ts, prop:FE — unmarked. cor:selfsimline† (its statement $\kappa>\beta/2$ and the (H1) part of its proof are used in P.6).

A window $\Omega=(a,b]$ with $a<x$ and $b>x$ of finite upper density is a good window ($\nu$ vanishes near $a$). For such a window put
$$F(t)=W^\Omega(t)-c\qquad(t\in[a,b]),$$
continuous and strictly decreasing (lem:goodwindow(b)), and $M=\max_{[a,b]}|F|$. Note $F(x)>0$: by eq:field and eq:WOmega,
$W^\Omega(x)=W_\nu(x)+\int_\Omega(\tau-x)^{-\beta}d\nu(\tau)$ (absolutely convergent, $x$ being admissible by thm:Ts(i)), and $W_\nu(x)\ge c$ by thm:Ts(i).

## 2. P.1: edge straddle bounds

**Proposition P.1 [proved].** Let $\Omega=(a,b]$ be a good window with $a<x<b$.
(a) For every $t\in(a,b)$: $X_\Omega(t)\le X_\Omega^-(t)\le Z_\Omega(t)\le F(x)\,\nu([x,t))$ and $X_\Omega^+(t)\le Z_\Omega(t+)\le F(x)\,\nu([x,t])$.
(b) For every atom $p\in(x,b)$: $w_pL(p)\le F(x)\nu([x,p))$ and $w_pR(p)\le F(x)\nu([x,p])$, where $L(p)=\int_{[x,p)}(p-y)^{-\beta}d\nu(y)$,
$R(p)=\int_{(p,b]}(y-p)^{-\beta}d\nu(y)$ (the pushes of lem:atomid; the mass of $\Omega$ left of $p$ lies in $[x,p)$).
(c) (Weights.) $w_p\le F(x)(p-x)^\beta$ for every atom $p\in(x,b)$.
(d) (Growth.) $\nu((t,2t-x])\le F(x)(2(t-x))^\beta$ for $x<t\le(x+b)/2$, and $\nu([x,x+r])\le F(x)r^\beta/(1-2^{-\beta})$ for $0<r\le b-x$.
(e) (Far pairs.) For $0<r\le b-x$, $\iint_{\{x\le y<y'<x+r,\ y'-x>2(y-x)\}}(y'-y)^{-\beta}d\nu(y)d\nu(y')\le C\,\nu([x,x+r))<\infty$, $C=2^{\beta}F(x)/(1-2^{-\beta})$.
Consequently (H1-loc) at $x$ holds iff $\sum_{j\ge1}E(B_j)<\infty$, $B_j=[x+r2^{-j-1},x+r2^{-j+1})$ (bands of comparable distance to $x$).

*Proof.* (a) The first two inequalities are lem:windowstraddle(iii) (valid at every point of $(a,b)$). Since $F$ is decreasing and
$\nu((a,x))=0$, $Z_\Omega(t)=\int_{[x,t)}F\,d\nu\le F(x)\nu([x,t))$; likewise $Z_\Omega(t+)=\int_{[x,t]}F\,d\nu\le F(x)\nu([x,t])$ (where $F<0$ the bound is
trivial). (b) lem:atomid gives $w_pL(p)=Z_\Omega(p)-X_\Omega(p)\le Z_\Omega(p)$ and $w_pR(p)=Z_\Omega(p+)-X_\Omega(p)\le Z_\Omega(p+)$, as $X_\Omega\ge0$; apply (a).
(c) For $y\in[x,p)$, $p-y\le p-x$, so $L(p)\ge(p-x)^{-\beta}\nu([x,p))$; with (b), $w_p(p-x)^{-\beta}\nu([x,p))\le F(x)\nu([x,p))$, and $\nu([x,p))>0$.
(d) The pairs $y\in[x,t)$, $y'\in(t,2t-x]$ straddle $t$ and have $y'-y\le2(t-x)$, so
$\nu([x,t))\,\nu((t,2t-x])\,(2(t-x))^{-\beta}\le X_\Omega(t)\le F(x)\nu([x,t))$; divide by $\nu([x,t))>0$. Then
$\nu([x,x+r])=\nu(\{x\})+\sum_{j\ge0}\nu((x+r2^{-j-1},x+r2^{-j}])\le\sum_{j\ge0}F(x)(r2^{-j})^\beta$.
(e) For such pairs $y'-y>(y'-x)/2$, so the integral is at most $2^\beta\int_{[x,x+r)}(y'-x)^{-\beta}\nu([x,x+(y'-x)/2))\,d\nu(y')\le
2^\beta\int(y'-x)^{-\beta}\,\frac{F(x)}{1-2^{-\beta}}\bigl(\tfrac{y'-x}2\bigr)^\beta d\nu(y')$ by (d). For the consequence: $E((x-r,x+r))=E([x,x+r))$ is twice
the integral over $\{y<y'\}$ (the diagonal contributes nothing, $k(0)=0$; $\nu(\{x\})=0$); the pairs with $y'-x\le2(y-x)$ and $y'-x\in[r2^{-j},r2^{-j+1})$
lie in $B_j\times B_j$ (since then $y-x\ge r2^{-j-1}$), and each $E(B_j)<\infty$ by cor:H1compact ($\bar B_j$ avoids $x$); conversely
$\sum_jE(B_j)\le 2E([x,x+r))$ as each pair lies in at most two bands. $\square$

*Remarks.* (1) (a) is the edge form of the straddle bound: at an interior point $Z_\Omega$ is only bounded; at the end of $S$ it vanishes
like the mass on the left. (d) re-proves the admissibility of $x$ quantitatively. (2) The exponent $\beta$ in (d) is not sharp: for the
self-similar examples of thm:L, $\nu([0,r])\asymp r^\kappa$ with a larger exponent. (3) (a) controls the energy of "regular" clusters: a group of mass $m$
spread over length $\ell$ in $B_j$ has self-energy $\asymp m^2\ell^{-\beta}\lesssim X_\Omega(\text{median})\le F(x)\nu([x,x+r2^{-j+1}])$, which is summable
by (d). What (a) cannot see are the downward spikes of the straddle function at atoms (O.1, Remark (2)); (b) sees each spike, but
only with the bound $F(x)\nu([x,p))$, whose sum over the atoms may diverge when there are many atoms per band.

## 3. P.2: a counting criterion

**Corollary P.2 [proved].** Let $0<r\le b-x$, $I=[x,x+r)$, and suppose
(i) $E_{\rm na}(I):=\iint_{I\times I}|t-\tau|^{-\beta}d\nu_{\rm na}d\nu_{\rm na}<\infty$ (e.g. $\nu_{\rm na}(I)=0$, or $\nu_{\rm na}\le Cm_1$ on $I$), and
(ii) $\Sigma_I:=\sum_{p\in A\cap I}\nu([x,p))<\infty$.
Then $E((x-r,x+r))\le 4F(x)\Sigma_I+2M\nu(\Omega)+E_{\rm na}(I)<\infty$, i.e. (H1-loc) holds at $x$. Condition (ii) holds if
$N(t):=\#(A\cap[t,x+r))\le C(t-x)^{-\gamma}$ for $t\in(x,x+r)$, for some $\gamma<\beta$; for atoms $p_1>p_2>\dots\to x$ (no other accumulation point
in $I$) it reads $\sum_ii\,w_i<\infty$, and it holds if $p_i-x\le Ci^{-1/\gamma}$ with $\gamma<\beta$ (by P.1(c)), e.g. for geometric accumulation.

*Proof.* As in the proof of prop:onesided(b), with the window $\Omega$ (whose part left of $x$ carries no mass): split
$\nu|_I=\sum_{p\in A\cap I}w_p\delta_p+\nu_{\rm na}|_I$. The pairs with $t$ an atom contribute at most $\sum_pw_p(L(p)+R(p))$, the pairs with
$\tau$ an atom and $t$ non-atomic at most the same, and the rest is $E_{\rm na}(I)$. By lem:atomid, $|L(p)-R(p)|=|F(p)|\le M$, so
$L(p)+R(p)\le2L(p)+M$, and by P.1(b) $w_pL(p)\le F(x)\nu([x,p))$; also $\sum_pw_p\le\nu(\Omega)$. For the sufficient condition:
$\Sigma_I=\sum_{p}\int\mathbf 1_{\{t<p\}}d\nu(t)=\int_IN'(t)\,d\nu(t)$ with $N'(t)=\#(A\cap(t,x+r))\le N(t)$ (Tonelli), and
$\int_I(t-x)^{-\gamma}d\nu(t)\le\sum_{j\ge0}(r2^{-j-1})^{-\gamma}\nu((x+r2^{-j-1},x+r2^{-j}])\le\sum_j(r2^{-j-1})^{-\gamma}F(x)(r2^{-j})^\beta<\infty$ by P.1(d), as
$\gamma<\beta$. For decreasing atoms, $\Sigma_I=\sum_i\sum_{l>i}w_l=\sum_l(l-1)w_l$; and $p_i-x\le Ci^{-1/\gamma}$ gives $N(t)\le C'(t-x)^{-\gamma}$. $\square$

*Remark.* (ii) fails only if the atoms near $x$ are very numerous (at least $(t-x)^{-\beta}$ of them in $[t,x+r)$, up to the mass
distribution), e.g. when $A'\cap(x,x+r)\neq\emptyset$ accumulates at $x$ (then $N(t)=\infty$). Hypothesis (i) always holds by Step A of
Theorem P.5 ($\nu_{\rm na}\le C_0m_1$ near $x$); so P.2 is superseded by P.5, but it is elementary (it uses only lem:windowstraddle, lem:atomid
and cor:H1compact besides Step A) and gives the explicit bound above.

## 4. The soft edge of the window equilibrium: (E2) and (E1′)

Setting of this section: $\Omega=(a,b]$ is a good window with $a<x-1-M_0$ as in prop:edgewall†, so that (prop:edgewall†, audited VALID as O.9)
$\alpha>a$, where $\operatorname{supp}\mu_{\rm eq}=[\alpha,\alpha']$ (lem:windoweq(b)). Recall (lem:windoweq) $P=V_\beta*\mu_{\rm eq}+U_\Omega$,
$P\ge\ell$ on $[a,b]$, $P=\ell$ on $[\alpha,\alpha']$, $\mu_{\rm eq}=f_{\rm eq}\mathbf 1_{(\alpha,\alpha')}dt$ with $f_{\rm eq}\in C^\infty(\alpha,\alpha')$, and $U_\Omega'=c-W^\Omega$ on
$[a,b]$. Since $V_\beta'=-k$, for $t\in[a,\alpha)$
$$P'(t)=\Pi(t)-F(t),\qquad \Pi(t):=\int(y-t)^{-\beta}\,d\mu_{\rm eq}(y),\qquad F=W^\Omega-c .\tag{4.1}$$
On $[a,\alpha]$ the function $V_\beta*\mu_{\rm eq}$ is convex ($\mu_{\rm eq}$ lives on $[\alpha,\alpha']$) and $U_\Omega$ is strictly convex, so $P$ is strictly convex on
$[a,\alpha]$; with $P\ge\ell=P(\alpha)$ this gives $P'<0$ on $[a,\alpha)$ (if $P'(t_0)\ge0$ for some $t_0<\alpha$, then $P'>0$ on $(t_0,\alpha]$ and
$P(\alpha)>P(t_0)\ge\ell$). Hence
$$\Pi<F\ \text{ on }[a,\alpha),\qquad \delta_\varepsilon:=\min_{[a,\alpha-\varepsilon]}(F-\Pi)>0\quad(0<\varepsilon<\alpha-a),\tag{4.2}$$
the minimum of a positive continuous function ($\Pi$ is continuous on $[a,\alpha-\varepsilon]$, at distance $\ge\varepsilon$ from $\operatorname{supp}\mu_{\rm eq}$).

**Proposition P.3 [proved] ((E2): no stragglers at the soft edge).** Let $\mathcal P_n$ be partitions of $(0,m_\Omega)$ whose largest cell length tends to
$0$, $q^{(n)}=q^{\mathcal P_n}$ the minimizers of prop:windowdiscrete(a) and $R_n=R_{q^{(n)}}$. Then $q^{(n)}_1\to\alpha$, and for every $u<m_\Omega$,
$\sup_{0<v\le u}|R_n(v)-Q_{\rm eq}(v)|\to0$.

*Proof.* Write $q=q^{(n)}$, $c_i$ the cell lengths, $\mu_n=\sum_ic_i\delta_{q_i}=(R_n)_\#m_1|_{(0,m_\Omega)}$. By lem:windoweq(d), $R_n\to Q_{\rm eq}$ pointwise on
$(0,m_\Omega)$, so $\mu_n\to\mu_{\rm eq}$ weakly on $[a,b]$ (dominated convergence for $\int g\circ R_n\,du$, $g\in C[a,b]$).

*Upper bound.* $q_1\le R_n(u)\to Q_{\rm eq}(u)$ for every $u$, and $Q_{\rm eq}(u)\downarrow\alpha$ as $u\downarrow0$; so $\limsup q_1\le\alpha$.

*Lower bound.* Suppose that $q_1^{(n)}\le\alpha-2\varepsilon$ along a subsequence, for some $\varepsilon\in(0,(\alpha-a)/2)$. Fix $n$ in it and
$t\in(\alpha-2\varepsilon,\alpha-\varepsilon]$ with $t\notin\{q_l\}$, and let $I_t=\{i:q_i<t\}\ni1$. By prop:windowdiscrete(a), $f_i(q)\le c$ for every $i\in I_t$ (such
$q_i$ are $<b$; $f_i=c$ if $q_i>a$, $f_1\le c$ if $q_1=a$). Summing $c_if_i(q)$ over $i\in I_t$, the pairs inside $I_t$ cancel ($k$ is odd), and for
$i\in I_t$, $l\notin I_t$ we have $q_l>t>q_i$, $k(q_i-q_l)=-(q_l-q_i)^{-\beta}$. So
$$\sum_{i\in I_t}c_iF(q_i)\le\sum_{i\in I_t}c_i\sum_{l\notin I_t}c_l(q_l-q_i)^{-\beta}.\tag{4.3}$$
Put $\varphi_s(y)=\max(y-s,\varepsilon/2)^{-\beta}$. For $l$ with $q_l\ge\alpha-\varepsilon/2$ and $i\in I_t$, $(q_l-q_i)^{-\beta}=\varphi_{q_i}(q_l)$; and
$\int\varphi_s\,d\mu_{\rm eq}=\Pi(s)$ for $s\le\alpha-\varepsilon/2$. The family $\{\varphi_s\}_{s\in[a,\alpha-\varepsilon]}$ is bounded by $(\varepsilon/2)^{-\beta}$ and
$\beta(\varepsilon/2)^{-1-\beta}$-Lipschitz on $[a,b]$, hence precompact in $C[a,b]$ (Arzelà–Ascoli), so weak convergence is uniform on it:
$\eta_n:=\sup_{s\in[a,\alpha-\varepsilon]}|\int\varphi_s\,d\mu_n-\Pi(s)|\to0$. For the remaining $l\notin I_t$ ($t<q_l<\alpha-\varepsilon/2$) use $(q_l-q_i)^{-\beta}\le(q_l-t)^{-\beta}$.
With $F(q_i)\ge\Pi(q_i)+\delta_\varepsilon$ from (4.2), (4.3) gives
$$(\delta_\varepsilon-\eta_n)\sum_{i\in I_t}c_i\le\Phi_n(t)\sum_{i\in I_t}c_i,\qquad \Phi_n(t):=\sum_{l:\ t<q_l<\alpha-\varepsilon/2}c_l(q_l-t)^{-\beta}.$$
For $n$ large, $\eta_n\le\delta_\varepsilon/2$, so $\Phi_n\ge\delta_\varepsilon/2$ on $(\alpha-2\varepsilon,\alpha-\varepsilon]$ minus a finite set (note $q_1\le\alpha-2\varepsilon<t$).
Only the $l$ with $q_l\in(\alpha-2\varepsilon,\alpha-\varepsilon/2)$ contribute to $\int_{\alpha-2\varepsilon}^{\alpha-\varepsilon}\Phi_n$, each at most $c_l\int_0^{2\varepsilon}u^{-\beta}du$, so
$$\frac{\varepsilon\delta_\varepsilon}2\le\int_{\alpha-2\varepsilon}^{\alpha-\varepsilon}\Phi_n(t)\,dt\le\frac{(2\varepsilon)^{1-\beta}}{1-\beta}\,\mu_n\bigl([a,\alpha-\varepsilon/2]\bigr).$$
By the portmanteau theorem, $\limsup_n\mu_n([a,\alpha-\varepsilon/2])\le\mu_{\rm eq}([a,\alpha-\varepsilon/2])=0$, a contradiction. So $q_1^{(n)}\to\alpha$.

*Uniformity.* For $0<v\le u'$: $R_n(v)\in[q_1,R_n(u')]$ and $Q_{\rm eq}(v)\in(\alpha,Q_{\rm eq}(u')]$, so
$\sup_{0<v\le u'}|R_n(v)-Q_{\rm eq}(v)|\le|R_n(u')-Q_{\rm eq}(u')|+(Q_{\rm eq}(u')-\alpha)+|\alpha-q_1|$. Given $\eta>0$ choose $u'\le u$ with $Q_{\rm eq}(u')-\alpha<\eta$; then
use lem:windoweq(d) on $[u',u]$ and $q_1\to\alpha$. $\square$

**Proposition P.4 [proved] (integrability at the soft edge).** $\Pi(\alpha)=\int(y-\alpha)^{-\beta}d\mu_{\rm eq}(y)\le F(\alpha)<\infty$; hence
$\mu_{\rm eq}([\alpha,\alpha+h])\le F(\alpha)h^\beta$ for $h>0$.

*Proof.* By (4.2), $\Pi(t)\le F(t)$ for $t<\alpha$. As $t\uparrow\alpha$, $(y-t)^{-\beta}\uparrow(y-\alpha)^{-\beta}$ for every $y\ge\alpha$ ($\mu_{\rm eq}(\{\alpha\})=0$), so
$\Pi(t)\uparrow\Pi(\alpha)$ by monotone convergence, while $F(t)\to F(\alpha)$. Finally $\mu_{\rm eq}([\alpha,\alpha+h])\le h^\beta\Pi(\alpha)$. $\square$

**Lemma P.7 [proved] (two-sided integrability excludes a constant field on an interval).** Let $\nu_0\ge0$ be a finite measure carried by a
bounded open interval $(c,d)$ such that $G(t)=\int k(t-y)\,d\nu_0(y)$ equals a constant $c_0$ for Lebesgue-almost every $t\in(c,d)$, and such that
$$R_0:=\int(y-c)^{-\beta}d\nu_0(y)<\infty,\qquad L_0:=\int(d-y)^{-\beta}d\nu_0(y)<\infty .$$
Then $\nu_0=0$.

*Proof.* ($G$ is finite a.e. on $(c,d)$ by Tonelli, as $\int_c^d|t-y|^{-\beta}dt\le2(d-c)^{1-\beta}/(1-\beta)$.) Let $0<s<(d-c)/4$. By Fubini (justified by the
same bound),
$$s\,c_0=\int_c^{c+s}G\,dt=\int I_s(y)\,d\nu_0(y),\qquad I_s(y)=\int_c^{c+s}k(t-y)\,dt .$$
For $y\in(c,c+2s)$: $|I_s(y)|\le\int_c^{c+s}|t-y|^{-\beta}dt\le 2s^{1-\beta}/(1-\beta)$. For $y\ge c+2s$: $I_s(y)=-\int_c^{c+s}(y-t)^{-\beta}dt$, so
$s^{-1}|I_s(y)|\le(y-c-s)^{-\beta}\le2^\beta(y-c)^{-\beta}$, and $s^{-1}|I_s(y)|\to(y-c)^{-\beta}$ as $s\to0$. Hence
$$\Bigl|c_0+\int_{[c+2s,d)}s^{-1}|I_s|\,d\nu_0\Bigr|\le\frac{2s^{-\beta}}{1-\beta}\nu_0((c,c+2s))\le\frac{2^{1+\beta}}{1-\beta}\int_{(c,c+2s)}(y-c)^{-\beta}d\nu_0(y)\xrightarrow[s\to0]{}0,$$
and by dominated convergence (dominant $2^\beta(y-c)^{-\beta}\in L^1(\nu_0)$) the integral tends to $R_0$. So $c_0=-R_0$. The mirror computation on
$(d-s,d)$, where $k(t-y)=+(t-y)^{-\beta}$ for $y\le d-2s$, gives $c_0=+L_0$. Hence $R_0=-L_0\le0$, so $R_0=0$ and $\nu_0=0$. $\square$

*Remark.* The hypotheses exclude exactly the Martin kernels of $(-\Delta)^{\beta/2}$ at the endpoints: $(y-c)^{\beta/2-1}$ is not integrable against
$(y-c)^{-\beta}$. Lemma P.7 replaces, in the uniqueness part of lem:dirichlet†, the use of (H1) and Theorem F by two one-sided integrability
conditions.

**Proposition P.8 [proved] ((E1′): bounded density at the soft edge).** In the setting of this section, $f_{\rm eq}(t)=O((t-\alpha)^{\beta/2})$ as
$t\downarrow\alpha$. In particular $f_{\rm eq}$ is bounded on $(\alpha,Q_{\rm eq}(u)]$ for every $u<m_\Omega$, which is hypothesis (E1′) of O.10 / rem:edge.

*Proof.* Let $\tilde\mu=\mu_{\rm eq}+\nu|_{\mathbb R\setminus\Omega}$, a locally finite measure with restricted growth. It vanishes on $(-\infty,\alpha)$: $\mu_{\rm eq}$ lives on
$[\alpha,\alpha']$, and $\nu|_{\mathbb R\setminus\Omega}=\nu|_{(b,\infty)}$ because $\nu((-\infty,a])=0$. Also $\tilde\mu(\{\alpha\})=0$.
(i) *$\tilde\mu$ is $\sigma$-harmonic on $U=(\alpha,\alpha')$, $\sigma=\beta/2$.* By eq:field and eq:WOmega, at admissible $t\in\Omega$,
$W_{\tilde\mu}(t)=W^\Omega(t)+\int k(t-y)d\mu_{\rm eq}(y)+C$ with a constant $C$. As $P'=-k*\mu_{\rm eq}+U_\Omega'$ in $\mathcal D'(a,b)$ and $P=\ell$ on $U$,
$k*\mu_{\rm eq}=c-W^\Omega$ on $U$ (this is the first line of the proof of lem:windoweq(c)); so $W_{\tilde\mu}$ is constant on $U$, and $\tilde\mu$ is $\sigma$-harmonic on $U$ by lem:derivative(b) (the equivalence stated at the start of §subsec:poisson, line 1845 of
main.tex).
(ii) Fix $h>0$ with $\alpha+3h<\alpha'$, and let $O=(c,d)=(\alpha,\alpha+h)$. The first two paragraphs of the proof of lem:dirichlet† use (H1) nowhere
and apply verbatim to $\tilde\mu$, $O$ and $U$ ($c=\alpha$ is a gap endpoint of $\tilde\mu$, with any $\eta>0$, and $d\in U$): they use only lem:weyl,
lem:edge, Fatou's lemma and lem:ext(b),(c). They give: with $\rho=f_{\rm eq}$ the density of $\tilde\mu$ on $U$ and $h_O=P_O[\tilde\mu|_{\mathbb R\setminus\bar O}]$,
$\rho\ge h_O$ on $O$, and $\tilde\mu|_{\mathbb R\setminus\bar O}+h_O\mathbf 1_Odt$ is $\sigma$-harmonic on $O$. So $\nu_0:=(f_{\rm eq}-h_O)\mathbf 1_O\,dt\ge0$ is a finite measure carried
by $O$ and $\sigma$-harmonic on $O$ (difference of two measures that are $\sigma$-harmonic on $O$), and by lem:derivative(b) $W_{\nu_0}$, hence
$G(t)=\int k(t-y)d\nu_0(y)=W_{\nu_0}(t)+\mathrm{const}$, is a.e. constant on $O$.
(iii) $\nu_0\le\mu_{\rm eq}|_O$, so $R_0\le\Pi(\alpha)<\infty$ by P.4; and $f_{\rm eq}$ is bounded on $[\alpha+h/2,\alpha+h]$, so $L_0<\infty$. By Lemma P.7, $\nu_0=0$:
$f_{\rm eq}=h_O$ on $O$.
(iv) The data of $h_O$ are carried by $[d,\infty)$. With the explicit kernel
$P_O(t,y)=c_\beta\bigl(\frac{(t-c)(d-t)}{(y-c)(y-d)}\bigr)^{\sigma}\frac1{|t-y|}$ ($y\notin\bar O$; the kernel of eq:Poisson), for $t\in(c,c+h/2)$ and $y>d$ we have $d-t\le h$,
$y-c\ge\max(h,y-d)$ and $|t-y|\ge\max(h/2,y-d)$. For $y\in(d,d+h)$ this gives $P_O(t,y)\le 2c_\beta h^{-1}(t-c)^\sigma(y-d)^{-\sigma}$, and for $y\ge d+h$ it gives
$P_O(t,y)\le c_\beta h^\sigma(t-c)^\sigma(y-d)^{-1-\beta}\le C_h(t-c)^\sigma(1+|y|)^{-1-\beta}$ (as in the proof of lem:dirichlet(b)†).
Since $\tilde\mu=f_{\rm eq}dt$ with $f_{\rm eq}$ bounded on $(d,d+h)\subset(\alpha,\alpha'-h)$, and $\tilde\mu$ has restricted growth,
$f_{\rm eq}(t)=h_O(t)\le C'(t-\alpha)^{\beta/2}$ for $t\in(\alpha,\alpha+h/2)$. Boundedness on $(\alpha,Q_{\rm eq}(u)]$ follows, as $Q_{\rm eq}(u)<\alpha'$ and $f_{\rm eq}$ is continuous on
$(\alpha,\alpha')$. $\square$

*Remark.* P.8 is the classical "soft edge" behaviour $\operatorname{dist}^{\beta/2}$ of an obstacle problem for $(-\Delta)^{1-\beta/2}$, and P.4 is what
distinguishes the soft edge from a hard wall (where the Martin part $(t-\alpha)^{\beta/2-1}$ appears and $\Pi(\alpha)=\infty$). The classical
boundary estimate (BH) mentioned in version 0 of this note is thus not needed: Lemma P.7 replaces it.

## 5. (H1-loc) at a finite end of the support

**Theorem P.5 [proved; single pass, unaudited].** Let $\nu$ be $k$-reflectionless and not a single atom, and let $x=\inf S>-\infty$ with
$x\in A'$. Then $E((x-r,x+r))<\infty$ for some $r>0$. The same holds at $x=\sup S<\infty$ with $x\in A'$. Consequently (cor:H1compact)
**every $k$-reflectionless measure satisfies (H1)**, and (thm:A) the second factor of every reflectionless product measure does.

Dependencies. Unmarked: lem:goodwindow, prop:windowdiscrete, thm:mergewindow, lem:windoweq, the proof of thm:densitywindow, lem:atomid,
lem:riemannline, the proof of thm:onesidedgap, prop:onesided(b) (first inequality) and (c), lem:derivative, lem:weyl, lem:edge, lem:ext,
cor:H1compact. Marked †: prop:edgewall (audited VALID as O.9), lem:semidiscrete, lem:pinned, and the first two paragraphs and the computation
of (b) of the proof of lem:dirichlet (re-derived in P.8(ii),(iv); they do not use (H1)). New here: P.3, P.4, P.7, P.8 and the adaptations
below. This is the reduction O.10 of the fifteenth pass with its two hypotheses (E1′), (E2) proved, and written out with $a'=a$ and the
non-compact quantile range $\mathcal U_0$, as audit O (§8) required.

*Set-up.* As $x\in A'$, there is $s_2\in S$ with $s_2>x$. Choose $\delta>0$ and $b'$ with $x<b'<b'+\delta<s_2$, and $b>s_2$ of finite upper density
(lem:goodwindow(a)). Let $m_\Omega=\nu([x,b])$ (it does not depend on $a<x$), and choose $a<x-1-M_0$ as in prop:edgewall†; then
$\Omega=(a,b]$ is a good window, $\nu((-\infty,a])=0$, and $\alpha>a$. Put
$$u_2=F_\Omega(b'+\delta)<m_\Omega,\quad u_3=\tfrac{u_2+3m_\Omega}4,\quad \mathcal U_0=(0,u_3],\quad K_0=(\alpha,Q_{\rm eq}(u_3)],\quad C_0=\sup_{K_0}f_{\rm eq}<\infty\ \text{(P.8)},$$
($u_2<m_\Omega$ because $(b'+\delta,b)$ is an open neighbourhood of $s_2\in S$), and extend $Q_{\rm eq}$ by $Q_{\rm eq}(0)=\alpha$, which makes it continuous on
$[0,m_\Omega)$. For $h>0$ let $\varepsilon_0(h)=\sup_{\mathcal P}\sup_{u\in\mathcal U_0}|R_{q^{\mathcal P}}(u)-Q_{\rm eq}(u)|$, over all partitions $\mathcal P$ of $(0,m_\Omega)$ with cells of
length at most $h$. Then $\varepsilon_0(h)\to0$ as $h\to0$: otherwise there are $\eta>0$ and partitions $\mathcal P_n$ with cells of length at most $1/n$
and $\sup_{\mathcal U_0}|R_{q^{\mathcal P_n}}-Q_{\rm eq}|\ge\eta$, contradicting P.3. Take the standard partitions $\mathcal P_n$ of §subsec:densitywindow with $m_n$ so
small that also $\varepsilon_0(2m_n)\le n^{-2}$.

**Step A (density at the edge) [proved].** $\nu_{\rm na}\le C_0\,m_1$ on $(a,b')$.

*Proof.* Follow the proof of thm:densitywindow with $(\mathcal U,\varepsilon,C_*,K_{\rm eq})$ replaced by $(\mathcal U_0,\varepsilon_0,C_0,\bar K_0)$. Step 1 is the paragraph above;
Step 2 (runs stretch, thm:mergewindow) does not involve $\mathcal U$. Step 3: let $G\subset(a,b')$ be a union of $r'$ disjoint open intervals; choose a
continuity point $u''\in(u_2,(u_2+m_\Omega)/2)$ of $Q$, so $Q(u'')\ge b'+\delta$; by prop:windowdiscrete(c), for large $n$ every unit particle of $q^n$
in $(a,b')$ has its cell inside $(0,u'')\subset\mathcal U_0$ (no lower quantile is needed now). For a run $\mathcal R$ and a component $J$ of $G$, the
cells $i_1<\dots<i_k$ of $\mathcal R$ whose particles lie in $J$ have union with closure $[s,s']\subset[0,u_3]$. Since $R_{q^{0,n}}$ is constant on each cell
and $|R_{q^{0,n}}-Q_{\rm eq}|\le\varepsilon_n$ on $\mathcal U_0$, letting $u\downarrow s$ inside $I_{i_1}$ and $u\uparrow s'$ inside $I_{i_k}$ and using the continuity of $Q_{\rm eq}$
on $[0,m_\Omega)$ gives $q^{0,n}_{i_1}\le Q_{\rm eq}(s)+\varepsilon_n$ and $q^{0,n}_{i_k}\ge Q_{\rm eq}(s')-\varepsilon_n$, also when $s=0$. With Step 2,
$Q_{\rm eq}(s')-Q_{\rm eq}(s)\le q^n_{i_k}-q^n_{i_1}+2\varepsilon_n$. The mass of these cells is $s'-s=\mu_{\rm eq}([Q_{\rm eq}(s),Q_{\rm eq}(s')])$ (lem:windoweq(a),(b); $\mu_{\rm eq}$ has no
atoms), these intervals have disjoint interiors and lie in $\bar K_0=[\alpha,Q_{\rm eq}(u_3)]$, where $f_{\rm eq}\le C_0$ a.e. The rest of Step 3 and Step 4 are
unchanged and give $\nu_{\rm na}(G)\le C_0|G|$, hence the claim by outer regularity. $\square$

**Step B (one-sided gap law at the edge) [proved].** With $\kappa_\beta=(1-\beta)^{1/\beta}$, every atom $p\in(a,b')$ (so $p\in(x,b')$), of weight $w$,
satisfies $\nu((p,p+\kappa_\beta w/C_0))=0$ or $\nu((p-\kappa_\beta w/C_0,p))=0$.

*Proof.* Follow §subsec:onesidedgap with the following changes. (1) For an atom $p_j\in(x,b')$ of the list and $n\ge j$, $J=J_j^{(n)}$ satisfies
$J\subset(F_\Omega(p_j-)-2m_n,F_\Omega(p_j)+2m_n)$, where $F_\Omega(p_j-)=\nu([x,p_j))>0$ (atoms accumulate at $x$) and $F_\Omega(p_j)\le u_2$. So for $n\ge n_0(j)$,
$J\subset\mathcal U_0$ and $\mathcal P_n$ has cells on both sides of $J$. (2) In the proof of lem:semidiscrete(b)†, the partitions $\mathcal P_k^0$ have cells of
length at most $2h_k$, so $|R_{q^{\mathcal P_k^0}}-Q_{\rm eq}|\le\varepsilon_0(2h_k)$ on $\mathcal U_0\supset J$; the points $s<s'$ used there lie in $J$, and
$[Q_{\rm eq}(s),Q_{\rm eq}(s')]\subset K_0$, where $f_{\rm eq}\le C_0$. So $\mu_J\le C_0m_1$ and $y_2-y_1\ge W/C_0$. (3) lem:semidiscrete(a),(c),(d)†, lem:pinned†,
lem:riemannline and Steps 1–3 of the proof of thm:onesidedgap use $C_*$ only through lem:semidiscrete(b); replace $C_*$ by $C_0$. (4) In Step 4,
the first alternative is concluded as there (with $\nu((b'+\delta,b])>0$). The second alternative gives $\nu((p-e,p)\cap(a,b])=0$, and
$\nu((p-e,p))=0$ follows because $\nu((-\infty,a])=0$; the hypothesis $\nu((a,a'-\delta))>0$ of thm:onesidedgap is not needed. $\square$

**Step C (energy) [proved].** $E((a,b'))<\infty$.

*Proof.* prop:onesided(b) (first inequality) and (c), with $(a',b')$ replaced by $(a,b')$, $C_*$ by $C_0$ and $\kappa=\kappa_\beta/C_0$. Their proofs use only
lem:atomid (valid at every atom of $(a,b)$), $\nu_{\rm na}\le C_0m_1$ on $(a,b')$ (Step A), the disjointness of the empty intervals $E_p$ of
Step B, and $E_p\subset(a,\infty)$ for right-type atoms, $E_p\subset(-\infty,b)$ for left-type atoms (for the latter, $\kappa w_pL(p)\le\int_{E_p}\int_{(a,s)}(s-y)^{-\beta}d\nu(y)\,ds$
since $\nu(E_p)=0$, and the Tonelli bound $\int_{(a,b]}\int_y^b(s-y)^{-\beta}ds\,d\nu(y)\le(b-a)^{1-\beta}\nu(\Omega)/(1-\beta)$ applies). They do not use mass of $\nu$ on the
left of $x$. So
$$E((a,b'))\le 2\sum_{p\in A\cap(a,b')}w_p\bigl(2\min\{L(p),R(p)\}+M\bigr)+C_0^2\iint_{(a,b')^2}|t-\tau|^{-\beta}dt\,d\tau,\qquad
\sum_{p}w_p\min\{L(p),R(p)\}\le\frac{2(b-a)^{1-\beta}\nu(\Omega)C_0}{\kappa_\beta(1-\beta)} . \ \square$$

*Proof of Theorem P.5.* With $r=\min(x-a,b'-x)$, $E((x-r,x+r))\le E((a,b'))<\infty$ by Step C. For $x=\sup S$ apply this to the reflected measure
$\nu(-\,\cdot)$, which is $k$-reflectionless because $k$ is odd. Then (H1-loc) holds at the points of $E_\nu$, and cor:H1compact gives (H1). $\square$

*Remarks.* (1) The constants $C_0$, $M_0$ depend on $\nu$ and the window; per the owner directive they are not quantified. (2) What made the
edge case harder than thm:H1interior is that the quantile range reaches $u=0$, where the equilibrium has a free boundary. P.3 (no stragglers)
and P.8 (soft-edge density $O(\operatorname{dist}^{\beta/2})$) are exactly the two missing facts named in rem:edge. (3) Subject to an audit of
this pass, the hypothesis (H1) can then be dropped from every statement of the paper that assumes it (e.g. Theorems S and V).

## 6. P.6: self-similar measures (an independent, shorter route for this class)

**Corollary P.6 [proved].** Let $\nu$ be $k$-reflectionless, not a multiple of $\delta_0$, with $\nu(\lambda B)=\lambda^\kappa\nu(B)$ for all Borel $B$
(some $\lambda>1$; no condition on the support or on the atoms). Then $\nu$ satisfies (H1). This removes from cor:selfsimline† the hypothesis
that the atoms accumulate at no point other than $0$. For $\kappa\ge\beta$ (the case of Theorem S that assumes (H1)) only unmarked results
are used besides the (H1) part of the proof of cor:selfsimline†, so Theorem S holds without (H1), independently of Theorem P.5.

*Proof.* By cor:selfsimline†, $\kappa>\frac\beta2$ (automatic if $\kappa\ge\beta$). $S$ is invariant under $t\mapsto\lambda t$, so $\inf S\in\{-\infty,0\}$,
$\sup S\in\{0,\infty\}$ and $E_\nu\subset\{0\}$. The (H1) part of the proof of cor:selfsimline† uses the hypothesis on the atoms only to get
$E(K_0)<\infty$ for the compact set $K_0=\{\lambda^{-2}\le|t|\le\lambda\}$, via prop:FE. Since $K_0$ is a compact subset of $\mathbb R\setminus E_\nu$, cor:H1compact gives
$E(K_0)<\infty$ directly; the rest of that proof (scaling $E(\lambda^jK_0)=\lambda^{j(2\kappa-\beta)}E(K_0)$, and the bound for pairs in non-adjacent shells by
$N(r)\le Cr^\kappa$) is unchanged and gives $E((-\lambda^m,\lambda^m))<\infty$ for every $m$. $\square$

(By Theorem P.5, P.6 also follows from the general statement; it is kept because its proof is much shorter and uses Section 20 only through cor:H1compact.)

## 7. Failed routes [failed]

* **Linear straddle identities alone.** P.1 gives the Frostman exponent $\beta$ at $x$ and controls every regular cluster, but not the downward
  spikes of $X_\Omega$ at atoms; summing P.1(b) over atoms needs the counting condition of P.2, which is not automatic. **[failed]** as a general route.
* **Compactness / tangent measures at $x$.** Rescalings $\nu_r=r^{-\gamma}\nu(x+r\,\cdot)$ have reflectionless limits, but the energy is only lower
  semicontinuous, so finiteness for limits does not transfer back. **[failed]**
* **Scale-by-scale windows** $(x+2^{-j-1}r,x+2^{-j+1}r]$ with thm:densitywindow on each: the constants $C_*(j)$ are not uniform in $j$ (they depend
  on the equilibrium of each window). **[failed]**
* **A discrete gap law from merging alone** (thm:mergewindow): merging gives monotonicity of the other gaps, i.e. upper-type information on
  the configuration, not the lower bound $\kappa w$ near a big atom; the lower bound needs the semi-discrete block, as in thm:onesidedgap. **[failed]**
* **Counterexample by self-similar measures**: impossible, by P.6 (every self-similar $k$-reflectionless measure with $\kappa>\beta/2$ satisfies (H1)).
  No non-self-similar candidate was constructed. **[failed]** (and now excluded by Theorem P.5).
* **The classical boundary estimate (BH)** for $(-\Delta)^{\beta/2}$ (Green function and Martin kernels of an interval), proposed in version 0
  for (E1′), would require importing the Martin representation on bounded intervals; Lemma P.7 makes it unnecessary. (Not failed, superseded.)

## 8. What remains, and what an audit should check first

Nothing remains open in the target, if the proofs above survive an audit: (H1-loc) holds at finite ends of $S$ in $A'$ (Theorem P.5), so
(H1) holds for every $k$-reflectionless measure. Points an auditor should check first, in decreasing order of risk:

1. **P.8(ii)**: that the first two paragraphs of the proof of lem:dirichlet† apply to $\tilde\mu=\mu_{\rm eq}+\nu|_{\mathbb R\setminus\Omega}$ (a measure that is not
   reflectionless, but locally finite with restricted growth and $\sigma$-harmonic on $(\alpha,\alpha')$), with $c=\alpha$ a gap endpoint. Only lem:weyl, lem:edge,
   lem:ext(b),(c) and Fatou's lemma are used.
2. **Lemma P.7** (elementary; replaces (H1) + Theorem F in the uniqueness step).
3. **P.3**: the force balance (4.3) on the particles left of a threshold, and the uniformity of weak convergence over $\{\varphi_s\}$.
4. **Step A, Step 3 with $s=0$**, and **Step B (1)** ($J\subset\mathcal U_0$ with cells on both sides, from $\nu([x,p_j))>0$).
5. The † dependencies: prop:edgewall, lem:semidiscrete, lem:pinned (each single-pass in the paper).

If P.8 failed, the result would revert to "Theorem P.5 conditional on (E1′)", with (E2) still proved by P.3, and the smallest missing lemma
would be: *the window equilibrium of prop:edgewall has bounded density near its free left end $\alpha$* (P.4 shows $\int(y-\alpha)^{-\beta}d\mu_{\rm eq}<\infty$,
which already excludes the Martin kernel $(y-\alpha)^{\beta/2-1}$).

## 9. Numerical sanity check [numerical]

`code_P/softedge.py` (run: `python3 softedge.py 0.5`, about 20 s): $N$ particles of charge $1/N$ in the window $[-3,3]$, external potential
$t^2/2$, pair potential $V_\beta$; the continuum minimizer has soft edges at $\pm R$ with density $\propto(R^2-t^2)^{\beta/2}$. Output:

| $\beta$ | $N$ | $q_1+R$ | edge quantile exponent (predicted $1/(1+\beta/2)$) |
|---|---|---|---|
| 0.5 | 100 / 200 / 400 / 800 | 0.0292 / 0.0167 / 0.0095 / 0.0053 | 0.777 / 0.787 / 0.795 / 0.801 (0.800) |
| 0.8 | 100 / 200 / 400 / 800 | 0.0484 / 0.0306 / 0.0184 / 0.0110 | 0.675 / 0.680 / 0.695 / 0.707 (0.714) |

So the first particle converges to the soft edge at the rate $N^{-1/(1+\beta/2)}$ of the local spacing (no stragglers, P.3), and the edge density
behaves like $\operatorname{dist}^{\beta/2}$ (P.8). This is a model window (smooth confinement instead of the exterior field of $\nu$), so it only
illustrates the mechanism.
