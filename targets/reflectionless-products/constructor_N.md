# Constructor N (fourteenth pass) — reflectionless-products (N060): non-periodic measures, (H1-loc) and singular parts

Curated by Paata Ivanisvili

Fourteenth pass, 2026-12-11. Version 3 (final of this pass; adds N.5′ and N.6′, which make N.12 and the answer to (B)
unconditional). Everything in this file is UNAUDITED (single pass).
Tags: **[proved]**, **[conditional on X]**, **[numerical]**, **[failed]**. Constants are not chased.
Citations are to `paper/reflectionless-products/main.tex` (version 10) by label, with status: *verified* (unmarked in the paper),
† (one check), ‡ (neither); "Theorem M" is constructor_M's Theorem M (verified by two passes, not yet in the paper).

## 0. Summary

**Outcome.** **(B) is answered negatively [proved; single pass, unaudited]**: for every $k$-reflectionless $\nu$ the non-atomic part is
absolutely continuous, with locally bounded density near every point that $\nu$ charges on both sides (Corollary N.12′). **(A) is
not decided.** It is reduced to the local finiteness of the atom–atom energy $\sum_{j\ne l}w_jw_l|p_j-p_l|^{-\beta}$ (N.12″), and one half of
an atom-gap law that would give it is proved (N.11). The pass builds the non-periodic, (H1)-free version of constructor_M's
variational structure and constructor_L's gap machinery in a *window*. The newest and least checked steps are Theorem N.6′
(window L.9 with particles allowed at the walls) and Theorem N.12; the auditor should start there.

Setting: $\nu$ is $k$-reflectionless (paper §2: restricted growth and $\ell_\nu(g)=0$ for $g\in{\rm Lip}_c$ with $\int g\,d\nu=0$),
not a single atom, $c$ is the constant of Proposition WI. No (H1), no periodicity, no growth bound beyond restricted growth;
atoms allowed. A **good window** is $\Omega=(a,b]$ whose endpoints have finite upper density; such windows exist with endpoints
near any two given points (N.0). Only the verified case of Proposition WI (good windows) and Theorem F (verified) are used as inputs.

*Unconditional results.*
* **N.1 [proved] (window minimality; line analog of Theorem M's M.1, without (H1)).** For every nondecreasing $T:\Omega\to[a,b]$,
  $E_\Omega(T)\ge E_\Omega(\mathrm{id})$, with equality iff $T=\mathrm{id}$ $\nu$-a.e. Here $E_\Omega(T)=\frac12\iint_{\Omega^2}V(T(x)-T(y))+\int_\Omega U(T)$,
  $V(z)=-|z|^{1-\beta}/(1-\beta)$, $U'=c-W^\Omega$ (strictly convex exterior potential).
* **N.1′ [proved] (window straddle identity).** $X_\Omega=Z$ a.e. on $(a,b)$; $X^-_\Omega\le Z$ and $X^+_\Omega\le Z(\cdot+)$ *everywhere*,
  $Z(p)=\int_{[p,b]}(c-W^\Omega)\,d\nu$.
* **N.2 [proved] ((L1) on the line).** For nondecreasing $T$ with $T=\mathrm{id}$ off a compact interval $K$ and $\int_K(T-\mathrm{id})\,d\nu=0$, the
  renormalized energy change is $\ge0$, and $=0$ iff $T=\mathrm{id}$ $\nu$-a.e.
* **N.3 [proved] ((L3), localized).** Discrete window problems (cells of a partition of $(0,\nu(\Omega))$, frozen exterior field) have unique
  strictly ordered minimizers satisfying the exact discrete equilibrium equations, obey a comparison principle **without pinning**,
  and converge to $\nu|_\Omega$, each atom of $\nu$ becoming one particle with its exact weight.
* **N.4 [proved] (non-periodic Frostman bound).** $\nu_{\rm na}(I)\le2C_\Omega^{1/2}|I|^{\beta/2}$ on good windows; $\nu_{\rm na}(I(y,s))=o(s^{\beta/2})$ for
  $\nu$-a.e. $y$; $\nu_{\rm na}$ vanishes on sets of $\sigma$-finite $\mathcal H^{\beta/2}$-measure. So a singular continuous part, if any, gives no mass
  to sets of dimension $<\beta/2$; $\beta/2$ is the limit of straddle bounds (§8). (Superseded for (B) by N.12′.)
* **N.5 [proved] (monotone harmonic measure in a window).** With the frozen exterior shorted to one node $G$ (which is harmonic),
  $\eta_{r+1}>\dots>\eta_N>0=\eta_G>\eta_1>\dots>\eta_r$ for every configuration, weights and exterior.
* **N.6 / N.6′ [proved] (window L.9).** Merging two consecutive cells never shrinks any other gap. N.6 assumes that no particle
  touches the walls along the merging path (NW); N.6′ removes this, via local Lipschitz continuity of the path of constrained
  minimizers and a variant N.5′ of N.5 in which a stuck pair member joins the ground.
* **N.11 [proved] (window L.3, one side).** Merging a block of $p$ equal cells whose particles have consecutive gaps $\ge\ell$ (and
  outer gaps $\ge\ell$) gives an atom with at least one adjacent gap $\ge\kappa_\beta p\ell$, $\kappa_\beta=(1-\beta)^{1/\beta}$; both, if the atom lands
  in $[y_1-\ell+\kappa_\beta p\ell,\,y_p+\ell-\kappa_\beta p\ell]$, which holds when $\kappa_\beta p\le1$. (Tools: the line Riemann inequality
  N.11a and a pinned comparison N.11b, both [proved]; left shifts preserve super-solutions since $W^\Omega$ decreases.)
* **N.12a [proved; uses standard elliptic regularity] (continuum window equilibrium).** The minimizer $\mu_{\rm eq}$ of the window
  energy over all measures of mass $\nu(\Omega)$ on $[a,b]$ has an interval $[\alpha,\alpha']$ as support and a $C^\infty$ density inside it.
* **N.12 [proved] — main result for (B).** If $\Omega=(a,b]$ is a good window and $a<a'<b'<b$ with $\nu$ charging $(a,a')$ and $(b',b]$,
  then $\nu_{\rm na}\le C_*m_1$ on $(a',b')$, where $C_*$ bounds the density of $\mu_{\rm eq}$ on a compact part of its support. Proof: within a run
  of unit cells, merging in the atoms only stretches the configuration (N.6′), and the base configuration follows $\mu_{\rm eq}$ uniformly
  (N.8a). **N.12′ [proved]:** hence $\nu_{\rm na}\ll m_1$ for every $k$-reflectionless $\nu$, and **(B) has a negative answer**.
* **N.12″ [proved]:** (H1) near a two-sided point $x$ $\iff$ $\sum_{j\ne l}w_jw_l|p_j-p_l|^{-\beta}<\infty$ over the atoms in some neighbourhood of $x$.

*Conditional results.*
* **N.7–N.9** (an earlier route to (B), superseded by N.12) and **N.10 [conditional on (G$_{\rm win}$) and (Atom$_{\rm win}$)]:** local PLG,
  hence (A). Here (G$_{\rm win}$) $\Leftarrow$ (Base$_{\rm win}$) (N.8 with N.6′). (Base$_{\rm win}$) is a microscopic no-clustering law,
  $\min(\text{gap})\ge m/D$ [numerical: $\min(\text{gap})\cdot N\in[0.39,0.48]$, $N\le800$]. (Atom$_{\rm win}$) is half proved by N.11; the other half
  held numerically in every trial.

**Smallest missing lemma for (A)** (§6, N.12″): local finiteness of the atom–atom energy near accumulation points of atoms. The
route of this pass needs two steps: (Base$_{\rm win}$), microscopic gaps $\ge m/D$ for window ground states with cells of lengths in
$[m,2m]$; and the localisation of merged atoms for large blocks (Remark (3) after N.11), which gives the other half of
(Atom$_{\rm win}$). For (B) nothing is missing beyond an audit of N.6′ and N.12.

*Failed or abandoned* (§8): the confinement heuristic (refuted by N.5); route 3, periodic approximation (no approximants, no
identification of the limit); upper straddle bounds (stuck at $\beta/2$).

---

## 1. Setting, good windows, the exterior field

Notation of the paper: $k(t)=\operatorname{sign}(t)|t|^{-\beta}$, $k(0)=0$, $\beta\in(0,1)$; $\kappa(t,\tau)=k(t-\tau)-k(-\tau)\mathbf 1_{|\tau|>1}$;
for a window $\Omega=(a,b]$ (endpoints admissible) the exterior field is (eq:WOmega)
$$W^\Omega(t)=\int_{\mathbb R\setminus\Omega}\kappa(t,\tau)\,d\nu(\tau)-\int_\Omega k(-\tau)\mathbf 1_{|\tau|>1}\,d\nu(\tau),$$
and $\Gamma_\Omega(g)=\frac12\iint_{\Omega^2}k(t-\tau)(g(t)-g(\tau))\,d\nu\,d\nu+\int_\Omega gW^\Omega\,d\nu$ (eq:Gamma).

**Cited results.**
* *Proposition WI* (prop:WI). For $\nu$ $k$-reflectionless, not a single atom, there is a unique $c$ with
  $\Gamma_\Omega(g)=c\int_\Omega g\,d\nu$ for every window $\Omega=(a,b]$ and every $g$ Lipschitz on $[a,b]$. *Status:* for windows
  whose two endpoints $e$ satisfy $\nu([e-h,e+h])\le Mh$ for small $h$ it was proved by the blind reconstruction of the seventh
  pass and checked by the audit (paper text after prop:WI; Remark blindroutes (b)) — **verified**; in full generality †.
  **Only the verified case is used below.**
* *Theorem F* (thm:F), verified: a finite nonzero $k$-reflectionless measure is a single atom.
* *Lebesgue–Besicovitch differentiation* (standard; cited in the paper as [Ma, Thm 2.12]): for Lebesgue-a.e. $e$,
  $\limsup_{h\downarrow0}\nu([e-h,e+h])/(2h)<\infty$.

**Definition.** $e\in\mathbb R$ has *finite upper density* if $\nu([e-h,e+h])\le Mh$ for $0<h\le h_0$ (some $M,h_0>0$). A *good window*
is $\Omega=(a,b]$, $a<b$, both endpoints of finite upper density.

**Lemma N.0 [proved].** (a) A point $e$ of finite upper density is admissible and $\nu(\{e\})=0$. Hence good windows are windows,
and for any $x<y$ and $\varepsilon>0$ there is a good window $(a,b]$ with $a\in(x-\varepsilon,x)$, $b\in(y,y+\varepsilon)$.
(b) For a good window, the formula for $W^\Omega(t)$ converges absolutely for every $t\in[a,b]$, and $W^\Omega$ is continuous and
strictly decreasing on $[a,b]$.

*Proof.* (a) $\nu(\{e\})\le Mh\to0$. With $h_j=2^{-j}h_0$,
$\int_{0<|\tau-e|\le h_0}|e-\tau|^{-\beta}d\nu\le\sum_{j\ge0}h_{j+1}^{-\beta}\nu([e-h_j,e+h_j])\le\sum_j2^{\beta}h_j^{-\beta}Mh_j<\infty$, and
$\{h_0<|\tau-e|<1\}$ contributes at most $h_0^{-\beta}\nu([e-1,e+1])<\infty$. The last statement follows from Lebesgue–Besicovitch.
(b) Since $\nu(\{a\})=0$, only $\tau\in(-\infty,a)\cup(b,\infty)$ matter. For $t\in[a,b]$: if $\tau<a$ then $0<k(t-\tau)=(t-\tau)^{-\beta}\le(a-\tau)^{-\beta}$;
if $\tau>b$ then $0>k(t-\tau)=-(\tau-t)^{-\beta}\ge-(\tau-b)^{-\beta}$. Let $R=2(|a|+|b|)+2$. For $|\tau|\le R$, $|\kappa(t,\tau)|\le(a-\tau)^{-\beta}\mathbf 1_{\tau<a}
+(\tau-b)^{-\beta}\mathbf 1_{\tau>b}+1$, which is $\nu$-integrable on $[-R,R]$ by the admissibility of $a,b$ and local finiteness.
For $|\tau|>R$, the segment between $-\tau$ and $t-\tau$ avoids $[-|\tau|/2,|\tau|/2]$, so by the mean value theorem
$|\kappa(t,\tau)|=|k(t-\tau)-k(-\tau)|\le\beta|t|(|\tau|/2)^{-1-\beta}$, integrable by restricted growth. These bounds are uniform in
$t\in[a,b]$, and $t\mapsto\kappa(t,\tau)$ is continuous on $[a,b]$ for $\tau\notin[a,b]$; dominated convergence gives finiteness and
continuity. For $a\le s<t\le b$, $W^\Omega(s)-W^\Omega(t)=\int_{(-\infty,a)\cup(b,\infty)}[k(s-\tau)-k(t-\tau)]\,d\nu(\tau)$, and the integrand is
$>0$ for every such $\tau$ ($k$ is strictly decreasing on $(0,\infty)$ and on $(-\infty,0)$). Finally $\nu((-\infty,a)\cup(b,\infty))>0$:
otherwise $\nu=\nu|_{(a,b]}$ would be finite, hence a single atom by Theorem F, which is excluded. $\square$

## 2. Window minimality (N.1) and the line form of (L1) (N.2)

Fix a good window $\Omega=(a,b]$. Put $V(z)=-|z|^{1-\beta}/(1-\beta)$ (so $V(0)=0$, $V$ even, $V'(z)=-k(z)$ and $V''(z)=\beta|z|^{-1-\beta}>0$
for $z\ne0$; $V$ is continuous on $\mathbb R$ and strictly convex on $[0,\infty)$), and
$$U(s)=cs-\int_a^sW^\Omega(u)\,du\quad(s\in[a,b]),\qquad
E_\Omega(T)=\frac12\iint_{\Omega^2}V(T(x)-T(y))\,d\nu(x)d\nu(y)+\int_\Omega U(T(x))\,d\nu(x)$$
for nondecreasing $T:\Omega\to[a,b]$. By Lemma N.0(b), $U\in C^1[a,b]$, $U'=c-W^\Omega$ is strictly increasing, so $U$ is strictly
convex; $V$ and $U$ are bounded on the relevant ranges and $\nu(\Omega)<\infty$, so $E_\Omega(T)$ is finite.
(Physically: particles with the repulsive pair potential $V$, confined to $[a,b]$ by the convex potential $U$ of the exterior mass and
of the uniform force $c$.)

**Straddle functions.** For $p\in(a,b)$ let
$$X_\Omega(p)=\iint_{y<p<x}(x-y)^{-\beta}\,d\nu(x)d\nu(y),\quad X^-_\Omega(p)=\iint_{y<p\le x}(\cdots),\quad X^+_\Omega(p)=\iint_{y\le p<x}(\cdots),$$
all over $x,y\in\Omega$, and
$$Z(p)=\int_{(a,p)}(W^\Omega-c)\,d\nu,\qquad Z(p+)=\int_{(a,p]}(W^\Omega-c)\,d\nu .$$
$X^\pm_\Omega=X_\Omega$ at non-atoms. Let $B=\iint_{y<x}(x-y)^{1-\beta}\,d\nu(x)d\nu(y)\le(b-a)^{1-\beta}\nu(\Omega)^2<\infty$.

**Lemma N.1′ (window straddle identity) [proved].** (i) $\int_\Omega(W^\Omega-c)\,d\nu=0$; hence $Z(p)=\int_{[p,b]}(c-W^\Omega)d\nu$ and
$Z(p+)=\int_{(p,b]}(c-W^\Omega)d\nu$. (ii) $\int_a^bX_\Omega\,dp=B$ and $X_\Omega=Z$ Lebesgue-a.e. on $(a,b)$.
(iii) For **every** $p\in(a,b)$: $X^-_\Omega(p)\le Z(p)$ and $X^+_\Omega(p)\le Z(p+)$. In particular
$$0\le X_\Omega(p)\le\min\bigl\{(W^\Omega(a)-c)\,\nu((a,p)),\ (c-W^\Omega(b))\,\nu([p,b])\bigr\}.$$
(iv) $B=\int_\Omega(c-W^\Omega(x))\,x\,d\nu(x)$.

*Proof.* Let $g$ be Lipschitz on $[a,b]$. Pairing $(t,\tau)$ with $(\tau,t)$, the first term of $\Gamma_\Omega(g)$ equals
$\iint_{\tau<t}(t-\tau)^{-\beta}(g(t)-g(\tau))\,d\nu d\nu$ (absolutely convergent: $|g(t)-g(\tau)|\le{\rm Lip}(g)(t-\tau)$ and $B<\infty$), and
$g(t)-g(\tau)=\int_a^b\mathbf 1_{\tau<p<t}\,g'(p)\,dp$. By Fubini (the absolute integrand has integral $\le{\rm Lip}(g)B$), it equals
$\int_a^bg'X_\Omega\,dp$. So Proposition WI (verified case) reads
$$\int_a^bg'(p)X_\Omega(p)\,dp=\int_\Omega g\,(c-W^\Omega)\,d\nu\qquad(g\ \text{Lipschitz on }[a,b]).\tag{2.1}$$
(i) is $g=1$. For (ii), $g(t)=t$ gives $\int_a^bX_\Omega=\int_\Omega t(c-W^\Omega)d\nu$, and $\int_a^bX_\Omega\,dp=B$ by Tonelli since
$x-y=\int\mathbf 1_{y<p<x}dp$; this is also (iv). For $\varphi\in C[a,b]$ take $g(t)=\int_a^t\varphi$; by Fubini (bounded integrand)
the right side of (2.1) is $\int_a^b\varphi(p)\tilde Z(p)\,dp$ with $\tilde Z(p)=\int_{(p,b]}(c-W^\Omega)d\nu$. Hence $X_\Omega=\tilde Z$ a.e.
($X_\Omega\in L^1(a,b)$ by (iv)); $\tilde Z=Z$ off the countable set of atoms, by (i).
(iii) Let $p\in(a,b)$ and choose $p_n\uparrow p$, $p_n\in(a,p)$, with $X_\Omega(p_n)=Z(p_n)$ (possible by (ii)). For fixed $y,x$,
$\mathbf 1_{y<p_n<x}\to\mathbf 1_{y<p\le x}$. By Fatou, $X^-_\Omega(p)\le\liminf Z(p_n)=Z(p)$ (dominated convergence for $Z$; $W^\Omega$ is
bounded on $[a,b]$). With $p_n\downarrow p$ instead, $\mathbf 1_{y<p_n<x}\to\mathbf 1_{y\le p<x}$ and $Z(p_n)\to Z(p+)$. The displayed bound
follows from $X_\Omega\le X^-_\Omega\le Z$, the two expressions of $Z$ in (i), and $W^\Omega(b)\le W^\Omega\le W^\Omega(a)$ on $\Omega$. $\square$

*Remarks.* (1) Under (H1), $Z(p)=X^-_\Omega(p)$ identically (direct computation), so (iii) is sharp. (2) The paper's $X_\Omega(p)$ in Proposition
straddle (†) is our $X^+_\Omega(p)$, bounded there by $(c-W^\Omega(b))\nu((p,b])$ for every window; for good windows (iii) gives the sharper
$X^+_\Omega(p)\le Z(p+)=\int_{(p,b]}(c-W^\Omega)\,d\nu$, using only the verified case of Proposition WI. (3) The everywhere bounds (iii) are the window
analog of constructor_M's M.0 (one-sided straddle functions at atoms).

**Theorem N.1 (window minimality) [proved].** Let $\nu$ be $k$-reflectionless, not a single atom, and $\Omega=(a,b]$ a good window.
For every nondecreasing $T:\Omega\to[a,b]$,
$$E_\Omega(T)\ge E_\Omega(\mathrm{id}),$$
with equality if and only if $T(x)=x$ for $\nu$-a.e. $x\in\Omega$. Moreover
$\mathcal A(T):=\iint_{y<x}(x-y)^{-\beta}(T(x)-T(y))\,d\nu(x)d\nu(y)\le\int_\Omega(c-W^\Omega)\,T\,d\nu<\infty$.

*Proof.* *Step 1 (convexity).* $T_s=(1-s)\mathrm{id}+sT$ ($0\le s\le1$) is nondecreasing with values in $[a,b]$. For $x>y$,
$T_s(x)-T_s(y)=(1-s)(x-y)+s(T(x)-T(y))\ge0$ is affine in $s$ and $V$ is convex on $[0,\infty)$; pairs with $x<y$ are the same by
evenness, and the diagonal contributes $V(0)=0$. $s\mapsto U(T_s(x))$ is convex. So $e(s)=E_\Omega(T_s)$ is a finite convex function on
$[0,1]$, and $e(1)-e(0)\ge D^+e(0):=\lim_{s\downarrow0}(e(s)-e(0))/s\in[-\infty,\infty)$.

*Step 2 (first variation).* For $x>y$ put $\phi(s)=V(T_s(x)-T_s(y))$. The quotients $(\phi(s)-\phi(0))/s$ decrease as $s\downarrow0$ to
$\phi'(0)=V'(x-y)\bigl((T(x)-T(y))-(x-y)\bigr)=(x-y)^{1-\beta}-(x-y)^{-\beta}(T(x)-T(y))$, and are bounded above by
$\phi(1)-\phi(0)$, which is bounded. By monotone convergence the pair term has right derivative $B-\mathcal A(T)$ (the factor
$\frac12$ and the two orders of each pair give the integral over $y<x$). For the exterior term the quotients converge to
$U'(x)(T(x)-x)$ and are bounded by $\sup|U'|(b-a)$. Hence
$$D^+e(0)=B-\mathcal A(T)+\int_\Omega(c-W^\Omega(x))(T(x)-x)\,d\nu(x).\tag{2.2}$$

*Step 3 (Stieltjes decomposition).* Let $\mu_T$ be the Lebesgue–Stieltjes measure of $T$ on $(a,b)$, so $\mu_T((y,x))=T(x-)-T(y+)$
for $a<y<x\le b$, and $j^-(x)=T(x)-T(x-)\ge0$, $j^+(y)=T(y+)-T(y)\ge0$. Then for $y<x$ in $\Omega$,
$T(x)-T(y)=j^-(x)+\int\mathbf 1_{y<p<x}\,d\mu_T(p)+j^+(y)$. Write $\mu_T=\mu^c_T+\sum_p(j^-(p)+j^+(p))\delta_p$ (the sum over the countably
many jumps $p\in(a,b)$). Since $j^\pm$ vanish off a countable set, $\iint_{y<x}(x-y)^{-\beta}j^-(x)\,d\nu d\nu=\sum_p j^-(p)\,\nu(\{p\})
\int_{(a,p)}(p-y)^{-\beta}d\nu(y)$ (the jump at $x=b$ does not contribute, $\nu(\{b\})=0$), and similarly for $j^+$. Adding the atom
$(j^-(p)+j^+(p))\delta_p$ of $\mu_T$, which contributes $(j^-(p)+j^+(p))X_\Omega(p)$, Tonelli gives
$$\mathcal A(T)=\int_{(a,b)}X_\Omega\,d\mu^c_T+\sum_p\bigl[j^-(p)X^-_\Omega(p)+j^+(p)X^+_\Omega(p)\bigr].$$
By Lemma N.1′(iii) (and $X_\Omega\le X^-_\Omega\le Z$ everywhere),
$$\mathcal A(T)\le\int Z\,d\mu^c_T+\sum_p\bigl[j^-(p)Z(p)+j^+(p)Z(p+)\bigr]
=\int_\Omega(W^\Omega(x)-c)\Bigl[\mu^c_T((x,b))+\sum_{x<p<b}j^-(p)+\sum_{x\le p<b}j^+(p)\Bigr]d\nu(x),$$
by Fubini ($W^\Omega-c$ is bounded, $\mu_T((a,b))\le b-a$), using $Z(p)=\int\mathbf 1_{x<p}(W^\Omega-c)d\nu(x)$ and
$Z(p+)=\int\mathbf 1_{x\le p}(\cdots)$. For $x<b$ the bracket is $j^+(x)+\mu_T((x,b))=T(b-)-T(x)$; $x=b$ is $\nu$-null. By Lemma
N.1′(i) the constant $T(b-)$ integrates to $0$, so
$$\mathcal A(T)\le\int_\Omega(c-W^\Omega)\,T\,d\nu .\tag{2.3}$$

*Step 4 (conclusion).* By Lemma N.1′(iv), (2.2) and (2.3),
$D^+e(0)\ge\int(c-W^\Omega)x\,d\nu-\int(c-W^\Omega)T\,d\nu+\int(c-W^\Omega)(T-x)\,d\nu=0$. Hence $E_\Omega(T)-E_\Omega(\mathrm{id})\ge0$.

*Step 5 (equality).* If $E_\Omega(T)=E_\Omega(\mathrm{id})$, then $e$ is convex with $e(1)=e(0)$ and $D^+e(0)\ge0$, so
$e\equiv e(0)$ on $[0,1]$; in particular $e(\frac12)=\frac12(e(0)+e(1))$. Each integrand (pair or exterior) satisfies the midpoint
inequality pointwise, so each satisfies it with equality almost everywhere; for the exterior term,
$U(\frac{x+T(x)}2)=\frac12(U(x)+U(T(x)))$ for $\nu$-a.e. $x$, and strict convexity of $U$ on $[a,b]$ gives $T(x)=x$. The converse is
trivial. $\square$

*Remarks.* (1) No (H1), no admissibility of $\nu$-a.e. point and no information on atoms is used; jumps of $T$ at atoms (where the
smoothing argument of Theorem MPs † fails) are handled by the one-sided bounds N.1′(iii), exactly as M.0 handles them in the periodic
case. (2) The exterior potential is strictly convex because the exterior mass is nonzero (Theorem F); this is what removes the
translation degeneracy of the periodic problem.

**Corollary N.2 ((L1), compactly supported rearrangements) [proved].** Let $T:\mathbb R\to\mathbb R$ be nondecreasing, $T=\mathrm{id}$ off a
compact interval $K=[a',b']$, and $\int_K(T(x)-x)\,d\nu(x)=0$. Then
$$\Delta_\nu(T)=\frac12\iint_{K^2}[V(T(x)-T(y))-V(x-y)]\,d\nu d\nu+\int_{\mathbb R\setminus K}\Bigl(\int_K[V(T(x)-\tau)-V(x-\tau)]\,d\nu(x)\Bigr)d\nu(\tau)$$
is well defined (the outer integral converges absolutely), $\Delta_\nu(T)\ge0$, and $\Delta_\nu(T)=0$ iff $T=\mathrm{id}$ $\nu$-a.e.

*Proof.* $T(K)\subset K$: for $x\in K$ and $\varepsilon>0$, $a'-\varepsilon=T(a'-\varepsilon)\le T(x)\le T(b'+\varepsilon)=b'+\varepsilon$. Let $L=b'-a'$.
*Well defined.* For $x\in K$ and $|\tau|>R:=2(|a'|+|b'|)+2$, by the mean value theorem $V(T(x)-\tau)-V(x-\tau)=-k(\xi-\tau)(T(x)-x)$
for some $\xi\in K$, and $|k(\xi-\tau)-k(-\tau)|\le\beta R(|\tau|/2)^{-1-\beta}$. Since $\int_K(T-x)\,d\nu=0$, the inner integral equals
$\int_K(T(x)-x)[k(-\tau)-k(\xi_x-\tau)]\,d\nu(x)=O(L\,\nu(K)\,|\tau|^{-1-\beta})$, integrable by restricted growth; for $|\tau|\le R$ the
inner integrand is bounded. *Identity.* Choose a good window $\Omega=(a,b]$ with $a<a'$, $b>b'$ (Lemma N.0(a)); then $T|_\Omega$ maps $\Omega$
to $\Omega\subset[a,b]$. For $x\in\Omega$, $U(T(x))-U(x)=c(T(x)-x)-\int_x^{T(x)}W^\Omega$, and by Fubini (the bounds of Lemma N.0(b) are
uniform on $[a,b]$) and $\int_x^{T(x)}k(u-\tau)\,du=-[V(T(x)-\tau)-V(x-\tau)]$ for $\tau\notin[a,b]$,
$$U(T(x))-U(x)=c(T(x)-x)+\int_{\mathbb R\setminus\Omega}\bigl[V(T(x)-\tau)-V(x-\tau)+(T(x)-x)k(-\tau)\mathbf 1_{|\tau|>1}\bigr]d\nu(\tau)
+(T(x)-x)\int_\Omega k(-\tau)\mathbf 1_{|\tau|>1}d\nu .$$
Integrate against $\nu|_\Omega$; the integrand vanishes for $x\notin K$, and on $K\times(\mathbb R\setminus\Omega)$ it is absolutely integrable
(bounded for $|\tau|\le R$, $O(L|\tau|^{-1-\beta})$ beyond, as above), so the order may be exchanged. All terms carrying the factor
$T(x)-x$ alone integrate to $0$ by the mean-zero condition. Hence $\int_\Omega[U(T)-U]\,d\nu$ equals the part of the second term of
$\Delta_\nu(T)$ with $\tau\notin\Omega$, while the part with $\tau\in\Omega\setminus K$ and the first term together make up
$\frac12\iint_{\Omega^2}[V(T(x)-T(y))-V(x-y)]$. So $\Delta_\nu(T)=E_\Omega(T|_\Omega)-E_\Omega(\mathrm{id})$, and Theorem N.1 applies. $\square$

This is (L1) of constructor_M §5.5 in the strongest form one can ask for: global (all monotone competitors of the window, not only
small perturbations), with strict uniqueness, for every $k$-reflectionless measure.

## 3. Localized discrete approximation (L3) (N.3)

Fix a good window $\Omega=(a,b]$ with $m=\nu(\Omega)>0$. Let $F(x)=\nu((a,x])$ and $Q(u)=\inf\{x\in[a,b]:F(x)\ge u\}$ for $u\in(0,m)$ (the
quantile function: nondecreasing, values in $(a,b]$, $Q_\#(\mathrm{Leb}|_{(0,m)})=\nu|_\Omega$). For the atoms $p_j\in\Omega$ (weights $w_j$,
any enumeration) let $J_j=(F(p_j-),F(p_j))$, an interval of length $w_j$ on which $Q=p_j$. Off $\bigcup_j\bar J_j$, $Q$ is strictly
increasing and $F(Q(u))=u$ (if $F(Q(u))>u$ or $Q(v)=Q(u)$ for some $v\ne u$, then $Q(u)$ is an atom and $u\in\bar J_j$).
For Borel $R:(0,m)\to[a,b]$ put $\mathcal E(R)=\frac12\iint V(R(u)-R(v))\,du\,dv+\int U(R(u))\,du$; then $E_\Omega(S)=\mathcal E(S\circ Q)$ for
nondecreasing $S:\Omega\to[a,b]$ (change of variables).

For a finite partition $\mathcal P$ of $(0,m)$ into intervals $I_1<\dots<I_N$ with lengths $c_i=|I_i|$, the **discrete window problem** is
to minimize
$$E_{\mathcal P}(q)=\tfrac12\sum_{i\ne l}c_ic_lV(q_i-q_l)+\sum_ic_iU(q_i)\quad\text{over }K_N=\{a\le q_1\le\dots\le q_N\le b\}.$$
Since $V(0)=0$, $E_{\mathcal P}(q)=\mathcal E(R_q)$ with $R_q=\sum_iq_i\mathbf 1_{I_i}$. Put $F_i(q)=\sum_{l\ne i}c_lk(q_i-q_l)+W^\Omega(q_i)$ (the force).

**Proposition N.3 [proved].** (a) $E_{\mathcal P}$ has a unique minimizer $q^{\mathcal P}$ on $K_N$; it is strictly ordered, and
$F_i=c$ if $a<q_i<b$, $F_1\le c$ if $q_1=a$, $F_N\ge c$ if $q_N=b$.
(b) (Comparison principle, no pinning.) If $\rho\in K_N$ is strictly ordered and $F_i(\rho)\ge c$ for every $i$ with $\rho_i>a$, then
$\rho\le q^{\mathcal P}$ componentwise. If $F_i(\rho)\le c$ for every $i$ with $\rho_i<b$, then $\rho\ge q^{\mathcal P}$.
(c) (Convergence.) Let $\mathcal P_n$ be partitions such that, for $n\ge j$, $J_j$ is contained in a cell $J_j^{(n)}$ of $\mathcal P_n$ with
$|J_j^{(n)}|\to w_j$, and the largest length of the cells other than $J^{(n)}_1,\dots,J^{(n)}_n$ tends to $0$. Then $R_n:=R_{q^{\mathcal P_n}}\to Q$ in
$L^1(0,m)$; the empirical measures $\mu_n=\sum_ic_i\delta_{q_i}$ converge weakly to $\nu|_\Omega$ on $[a,b]$; and the particle carrying $J^{(n)}_j$
tends to $p_j$.

*Proof.* (a) Existence: $E_{\mathcal P}$ is continuous on the compact $K_N$. On $K_N$, $q_l-q_i\ge0$ for $l>i$ is linear and $V$ is convex
on $[0,\infty)$, while $\sum_ic_iU(q_i)$ is strictly convex; so $E_{\mathcal P}$ is strictly convex on $K_N$ and the minimizer is unique.
Strict order: let $q_i=\dots=q_{i+k}$ ($k\ge1$) be a maximal block of equal coordinates. If $q_i>a$ replace $q_i$ by $q_i-\delta$,
otherwise ($q_i=a<b$) replace $q_{i+k}$ by $q_{i+k}+\delta$; for small $\delta>0$ the point stays in $K_N$. The pairs of the moved particle
with the rest of the block change the energy by $C(V(\delta)-V(0))=-C\delta^{1-\beta}/(1-\beta)$, $C>0$; all other changes are $O(\delta)$
($V$ is $C^1$ off $0$, $U\in C^1$). This contradicts minimality. KKT: by strict order, $E_{\mathcal P}$ is differentiable at
$q^{\mathcal P}$ with $\partial_{q_i}E_{\mathcal P}=c_i(-\sum_{l\ne i}c_lk(q_i-q_l)+c-W^\Omega(q_i))=-c_i(F_i-c)$; it vanishes if $q_i$ can move both
ways, is $\ge0$ if $q_1=a$ and $\le0$ if $q_N=b$.
(b) Let $q=q^{\mathcal P}$, $D=\rho-q$, and suppose $D_s=\max D>0$. Then $\rho_s>q_s\ge a$, so $F_s(\rho)\ge c$; and $q_s<\rho_s\le b$, so
$F_s(q)\le c$ by (a). For $l<s$, $\rho_s-\rho_l\ge q_s-q_l>0$; for $l>s$, $q_s-q_l\le\rho_s-\rho_l<0$; $k$ is decreasing on each half-line, so
$k(\rho_s-\rho_l)\le k(q_s-q_l)$ for all $l\ne s$, and $W^\Omega(\rho_s)<W^\Omega(q_s)$ (Lemma N.0(b)). Hence $F_s(\rho)<F_s(q)\le c$, a
contradiction. The second statement is symmetric.
(c) *Upper bound.* Let $u_i\in I_i$ be the midpoint of $I_i\in\mathcal P_n$, except that $u_i\in J_j$ for $I_i=J^{(n)}_j$, and
$Q_n=\sum_iQ(u_i)\mathbf 1_{I_i}$; $(Q(u_i))_i\in K_N$, so $\mathcal E(R_n)\le\mathcal E(Q_n)$. At every continuity point $u$ of $Q$ not in
$\bigcup\partial J_j$ we have $g_n(u):=|Q_n(u)-Q(u)|\mathbf 1_{u\notin B_n}\to0$, where $B_n=\bigcup_{j\le n}(J^{(n)}_j\setminus J_j)$: if $u\notin B_n$, either
$u\in J_j$ with $j\le n$ and $Q_n(u)=p_j=Q(u)$, or the cell of $u$ has length $\le$ the mesh of the small cells, which tends to $0$. We
also assume $|B_n|=\sum_{j\le n}(|J^{(n)}_j|-w_j)\to0$. Then $Q_n\to Q$ in measure (bounded convergence for $g_n$, and $|B_n|\to0$). As $V,U$ are uniformly continuous on the relevant compact ranges, convergence in measure on $(0,m)$ and on $(0,m)^2$
gives $\mathcal E(Q_n)\to\mathcal E(Q)=E_\Omega(\mathrm{id})$.
*Compactness.* By Helly's theorem a subsequence of $R_n$ converges pointwise on $(0,m)$ to a nondecreasing $R:(0,m)\to[a,b]$, and
$\mathcal E(R_n)\to\mathcal E(R)$ (dominated convergence). $R_n$ is constant on $J_j$ for $n\ge j$, so $R$ is constant on each $J_j$; call
the value $r_j$. Hence $\mathcal E(R)\le E_\Omega(\mathrm{id})$.
*Representation.* Define $S:\Omega\to[a,b]$ by $S(p_j)=r_j$ at atoms, $S(x)=R(F(x))$ at non-atoms with $0<F(x)<m$, $S(x)=\inf R$ if $F(x)=0$
and $S(x)=\sup R$ if $F(x)=m$ (non-atoms). $S$ is nondecreasing: $F$ is nondecreasing, $F(x)\le F(p_j-)=\inf J_j$ for $x<p_j$, and
$F(x)\ge F(p_j)=\sup J_j$ for $x>p_j$, and $R$ is nondecreasing and equal to $r_j$ on $J_j$. For $u$ off the countable set $\bigcup_j\partial J_j$:
if $u\in J_j$, $S(Q(u))=r_j=R(u)$; otherwise $Q(u)$ is not an atom and $S(Q(u))=R(F(Q(u)))=R(u)$. So $S\circ Q=R$ a.e., and
$E_\Omega(S)=\mathcal E(R)\le E_\Omega(\mathrm{id})$. By Theorem N.1, $S=\mathrm{id}$ $\nu$-a.e., so $R=S\circ Q=Q$ a.e. (as $Q_\#\mathrm{Leb}=\nu|_\Omega$).
Every subsequence of $(R_n)$ has a further subsequence converging a.e. to $Q$; as $|R_n|\le|a|+|b|$, $R_n\to Q$ in $L^1$. On $J_j$ ($n\ge j$),
$R_n$ is the position of the particle carrying $J_j$, so it tends to $p_j$. Finally $\int\varphi\,d\mu_n=\int\varphi\circ R_n\to\int\varphi\circ Q=
\int\varphi\,d\nu|_\Omega$ for $\varphi\in C[a,b]$. $\square$

*Remarks.* (1) The discrete minimizers are finite particle systems with the exact discrete equilibrium equations in the frozen
exterior field $W^\Omega$; every atom of $\nu$ in $\Omega$ is eventually one particle with its exact weight. This is (L3) of
constructor_M §5.5 (localized discrete approximation), with no growth assumption. (2) Unlike the periodic problem (L.1, which
needs a pinned particle), the window problem has no translation degeneracy: (b) holds without pinning, because $W^\Omega$ is strictly
decreasing. (3) The choice of the interior cells is free (equal lengths are allowed except for one remainder cell); this is used
in §6.

## 4. A Frostman bound for the non-atomic part (N.4)

**Corollary N.4 [proved].** Let $\nu$ be $k$-reflectionless, not a single atom, $\Omega=(a,b]$ a good window and
$C_\Omega=\sup_{(a,b)}Z\le\int_\Omega|W^\Omega-c|\,d\nu<\infty$.
(i) (Product bound.) For $p\in(a,b)$ and $r>0$: $\nu((p-r,p]\cap\Omega)\,\nu((p,p+r)\cap\Omega)\le(2r)^\beta C_\Omega$.
(ii) (Frostman bound.) For every interval $I$ with $\bar I\subset(a,b)$: $\nu_{\rm na}(I)\le2C_\Omega^{1/2}|I|^{\beta/2}$.
(iii) For $\nu$-a.e. $y\in(a,b)$: $\nu_{\rm na}((y-s,y+s))=o(s^{\beta/2})$ as $s\downarrow0$.
(iv) Consequently $\nu_{\rm na}(E)=0$ for every Borel set $E$ of $\sigma$-finite $\mathcal H^{\beta/2}$-measure; in particular the singular
continuous part of $\nu$ (if any) gives no mass to sets of Hausdorff dimension $<\beta/2$.

*Proof.* (i) Pairs $y\in(p-r,p]$, $x\in(p,p+r)$ (in $\Omega$) satisfy $y\le p<x$ and $x-y<2r$; so the left side is
$\le(2r)^\beta X^+_\Omega(p)\le(2r)^\beta Z(p+)\le(2r)^\beta C_\Omega$ by N.1′(iii) ($Z(p+)=\lim_{p'\downarrow p}Z(p')\le C_\Omega$).
(ii) Let $\ell=|I|$ and $\nu_{\rm na}(I)>0$. As $\nu_{\rm na}$ has no atoms, there is $p\in\bar I$ with
$\nu_{\rm na}(I\cap(-\infty,p])=\nu_{\rm na}(I\cap(p,\infty))=\frac12\nu_{\rm na}(I)$. Pairs $y\in I\cap(-\infty,p]$, $x\in I\cap(p,\infty)$ have $y\le p<x$,
$x-y\le\ell$; so $\ell^{-\beta}\frac14\nu_{\rm na}(I)^2\le X^+_\Omega(p)\le C_\Omega$.
(iii) $\int_{(a,b)}X^+_\Omega\,d\nu\le C_\Omega\,\nu(\Omega)<\infty$, and by Tonelli this integral is
$\iint_{y<x}(x-y)^{-\beta}\nu([y,x))\,d\nu(y)d\nu(x)$. So for $\nu$-a.e. $y$, $I(y)=\int_{(y,b]}(x-y)^{-\beta}\nu((y,x))\,d\nu(x)<\infty$, and its part
over $x\in(y,y+s)$ tends to $0$ with $s$. That part is $\ge s^{-\beta}\int_{(y,y+s)}\lambda((y,x))\,d\lambda(x)$ with $\lambda=\nu|_{(y,y+s)}$, and for a
finite measure $\lambda$ on an interval, $\int\lambda((-\infty,x))\,d\lambda(x)=\frac12(\lambda(\mathbb R)^2-\sum_{\rm atoms}\lambda(\{x\})^2)\ge\frac12\lambda_{\rm na}(\mathbb R)^2$.
Hence $\nu_{\rm na}((y,y+s))^2\le2s^\beta o(1)$. The left side is symmetric, with $X^-_\Omega$ and $\nu((y,x])$ in place of $X^+_\Omega$, $\nu([y,x))$.
(iv) Cover $\mathbb R$ by countably many good windows (Lemma N.0(a)). On each, by (iii) the upper $\beta/2$-density of $\nu_{\rm na}$ vanishes
$\nu_{\rm na}$-a.e., so $\nu_{\rm na}(E)\le2^{\beta/2}\lambda\,\mathcal H^{\beta/2}(E)$ for every $\lambda>0$ and every $E$ in the good set
([Mattila, Geometry of sets and measures, Thm 6.9(1)]); the rest is $\nu$-null. $\square$

*Remarks (N.4).* (1) This is the non-periodic analog of the Frostman bound of Remark straddlebounds(a) (†, periodic), now for every
$k$-reflectionless measure, and resting only on verified results. (2) By Remark straddlebounds(b) (†), upper bounds for the straddle
function alone cannot give more than the exponent $\beta/2$; so N.4 is the limit of this method, and (H1-loc)/(B) need the gap law
of §§5–6. (3) [conditional on Corollary structureH1free † and Lemma Asecond †] Combined with Corollary structureH1free (the singular part lives
on $A'$) and Lemma Asecond ($\nu(A'\setminus A'')=0$): a singular continuous part, if it exists, lives on $A''$ and gives no mass to sets
of dimension $<\beta/2$.

## 5. Finite window systems: monotone harmonic measure (N.5, N.5′) and merging (N.6, N.6′)

This section transfers constructor_L's L.H and L.9 (periodic) to the window problem of §3, where the exterior is frozen and the
translation invariance is gone. The key observation is that **the frozen exterior, shorted to one node, is a harmonic node**: its
Kirchhoff law is the global identity $\sum_\sigma c_\sigma w_\sigma\eta_\sigma=0$. So the window problem has exactly L's cyclic structure, with
one extra node.

**Setting.** $\psi(z)=\beta|z|^{-1-\beta}$ ($=-k'(z)$, $z\ne0$). Data: $N\ge2$, positions $a<q_1<\dots<q_N<b$, weights $c\in(0,\infty)^N$, an
exterior measure $\lambda\ne0$ on $(-\infty,a]\cup[b,\infty)$ with $\int(1+|x|)^{-1-\beta}d\lambda<\infty$, and a pair index $r\in\{1,\dots,N-1\}$.
Conductances: $C_{\sigma l}=c_\sigma c_l\psi(q_\sigma-q_l)$ ($\sigma\ne l$), $C_{\sigma G}=c_\sigma w_\sigma$ with $w_\sigma=\int\psi(q_\sigma-x)\,d\lambda(x)\in(0,\infty)$. Let $L$ be the
$N\times N$ matrix with $(L\eta)_\sigma=\sum_{l\ne\sigma}C_{\sigma l}(\eta_\sigma-\eta_l)+C_{\sigma G}\eta_\sigma$; it is symmetric and positive definite
($x^{\mathsf T}Lx=\frac12\sum_{\sigma,l}C_{\sigma l}(x_\sigma-x_l)^2+\sum_\sigma C_{\sigma G}x_\sigma^2$). Define $\eta=\mu L^{-1}(e_{r+1}-e_r)$, normalized by
$\eta_{r+1}-\eta_r=1$ ($\mu^{-1}=(e_{r+1}-e_r)^{\mathsf T}L^{-1}(e_{r+1}-e_r)>0$), and $\eta_G:=0$. Equivalently, $\eta$ is the unique solution of
$$(H_\sigma)\ (L\eta)_\sigma=0\ (\sigma\ne r,r+1),\qquad (H_G)\ \textstyle\sum_\sigma C_{\sigma G}(\eta_G-\eta_\sigma)=0,\qquad (P)\ \eta_{r+1}-\eta_r=1,$$
since $\sum_\sigma(L\eta)_\sigma=\sum_\sigma C_{\sigma G}\eta_\sigma$. $\eta$ depends continuously on $(q,c,w)$. Electrically: a unit battery between $r$ and $r+1$ in
the network of the interior nodes and the grounded exterior $G$, with no net current to ground.
The **cycle** is $r+1,r+2,\dots,N,G,1,2,\dots,r$; the *harmonic nodes* are all its nodes except $r,r+1$.

**Lemma N.5a (ratios) [proved].** Let $u,u'$ be consecutive harmonic nodes of the cycle ($u'$ after $u$), and list the other nodes
in cycle order starting after $u'$. Then $\rho_\tau=C_{u'\tau}/C_{u\tau}$ is strictly decreasing along the list (in case (β) below:
along the reversed list).

*Proof.* (α) $u=i$, $u'=i+1$ interior. For interior $\tau$ with $q_\tau>q_{i+1}$, $\rho_\tau=\frac{c_{i+1}}{c_i}\bigl(\frac{q_\tau-q_i}{q_\tau-q_{i+1}}\bigr)^{1+\beta}$,
strictly decreasing in $q_\tau$; for $q_\tau<q_i$, $\rho_\tau=\frac{c_{i+1}}{c_i}\bigl(\frac{q_i-q_\tau}{q_{i+1}-q_\tau}\bigr)^{1+\beta}$, strictly decreasing in $q_\tau$; the
first values exceed $c_{i+1}/c_i$, the second are below it. $\rho_G=\frac{c_{i+1}}{c_i}\int f\,\psi(q_i-\cdot)\,d\lambda/\int\psi(q_i-\cdot)\,d\lambda$ is a weighted
average of $f(x)=\psi(q_{i+1}-x)/\psi(q_i-x)$ over the exterior. For $x\ge b$, $f(x)=(\frac{x-q_i}{x-q_{i+1}})^{1+\beta}$ is below the ratio of every
interior node right of $i+1$ (they are closer) and above $1$; for $x\le a$, $f(x)=(\frac{q_i-x}{q_{i+1}-x})^{1+\beta}$ is above the ratio of every
interior node left of $i$ and below $1$. So $\rho_G$ lies strictly between the right block and the left block, as the cycle order
(right interior nodes, then $G$, then left interior nodes) requires.
(β) $u=N$, $u'=G$; the list is $1,\dots,N-1$. $\rho_\tau=C_{G\tau}/C_{N\tau}=c_N^{-1}\int\psi(q_\tau-x)/\psi(q_N-q_\tau)\,d\lambda(x)$. For $x\le a$ the
integrand is $(\frac{q_N-q_\tau}{q_\tau-x})^{1+\beta}$, and for $x\ge b$ it is $(\frac{q_N-q_\tau}{x-q_\tau})^{1+\beta}$, whose base has derivative
$(q_N-x)/(x-q_\tau)^2<0$ in $q_\tau$; both strictly decrease in $q_\tau\in(a,q_N)$, so $\rho_\tau$ is strictly decreasing along $1,\dots,N-1$.
(γ) $u=G$, $u'=1$; the list is $2,\dots,N$. $\rho_\tau=C_{1\tau}/C_{G\tau}=c_1\psi(q_\tau-q_1)/w_\tau=c_1/\int\psi(q_\tau-x)/\psi(q_\tau-q_1)\,d\lambda$; the integrands
$(\frac{q_\tau-q_1}{q_\tau-x})^{1+\beta}$ ($x\le a$; base derivative $(q_1-x)/(q_\tau-x)^2>0$) and $(\frac{q_\tau-q_1}{x-q_\tau})^{1+\beta}$ ($x\ge b$) strictly
increase in $q_\tau$, so $\rho_\tau$ strictly decreases. $\square$

**Lemma N.5b (two rows; = constructor_L's L.H2, reproved) [proved].** Let $a_\tau>0$, $\rho_\tau$ strictly monotone and $h_\tau$ real
($\tau=1,\dots,M$) with $\sum a_\tau h_\tau=\sum a_\tau\rho_\tau h_\tau=0$, and suppose $h$ changes sign at most once along the list (all $h_\tau\ge0$
before some index, $\le0$ after, or the reverse). Then $h=0$.
*Proof.* Choose $\theta$ between the $\rho$-values of the two blocks; then $\sum a_\tau(\rho_\tau-\theta)h_\tau=0$ with all terms of one sign, so all
vanish; $\rho_\tau=\theta$ for at most one $\tau^*$, so $h=0$ off $\tau^*$, and then $a_{\tau^*}h_{\tau^*}=0$. $\square$

**Theorem N.5 (monotone harmonic measure in a window) [proved].** For all data as above,
$$\eta_{r+1}>\eta_{r+2}>\dots>\eta_N>0=\eta_G>\eta_1>\eta_2>\dots>\eta_r,$$
i.e. $\eta$ is strictly decreasing along the cycle from $r+1$ to $r$ (empty ranges allowed).

*Proof.* Fix the target data $P_1=(q,c,\lambda)$. The data space is convex, and along a segment of data $w$ varies continuously
(dominated convergence: $q$ stays in a compact subset of $(a,b)$, and $\psi(q_\sigma-x)\le C(1+|x|)^{-1-\beta}$ there).
*Base point.* Let $c^\varepsilon_r=c^\varepsilon_{r+1}=1$, $c^\varepsilon_\sigma=\varepsilon$ otherwise, and replace $\lambda$ by $\theta\lambda$. Divide $(H_\sigma)$ by $c_\sigma$ and
$(H_G)$ by $\theta$. At $\varepsilon=\theta=0$ the system becomes
$\eta_\sigma=\frac{\psi_{\sigma r}\eta_r+\psi_{\sigma,r+1}\eta_{r+1}}{\psi_{\sigma r}+\psi_{\sigma,r+1}}$ ($\sigma\ne r,r+1$), $w_r\eta_r+w_{r+1}\eta_{r+1}=0$, $\eta_{r+1}-\eta_r=1$, with the
unique solution $\eta^0_r=-\frac{w_{r+1}}{w_r+w_{r+1}}$, $\eta^0_{r+1}=\frac{w_r}{w_r+w_{r+1}}$; so the solutions converge to $\eta^0$ as
$\varepsilon,\theta\to0$. For $\sigma>r+1$, $\eta^0_\sigma$ is the average of $\eta^0_{r+1},\eta^0_r$ with weight ratio
$R(q_\sigma)=(\frac{q_\sigma-q_r}{q_\sigma-q_{r+1}})^{1+\beta}$, strictly decreasing in $q_\sigma$; so $\eta^0$ strictly decreases along $r+1,\dots,N$, and
$\eta^0_N>0$ iff $R(q_N)>w_{r+1}/w_r$, which holds because $w_{r+1}/w_r$ is a weighted average of $\psi(q_{r+1}-x)/\psi(q_r-x)$ over the
exterior, each value being $<1<R(q_N)$ ($x\le a$) or $(\frac{x-q_r}{x-q_{r+1}})^{1+\beta}<R(q_N)$ ($x\ge b>q_N$). The left side is symmetric.
So the strict chain holds for small $\varepsilon,\theta>0$; call these data $P_0$.
*Continuation.* Along $P(s)=(1-s)P_0+sP_1$, the set of $s$ where the strict chain holds is open and contains $0$. If it is not all of
$[0,1]$, at its first boundary point $s^*$ the non-strict chain holds with an equality between two consecutive nodes of the cycle.
(1) Both nodes $u,u'$ harmonic, common value $v$: in $(H_u)$, $(H_{u'})$ the mutual term vanishes, so
$\sum_\tau C_{u\tau}(v-\eta_\tau)=\sum_\tau C_{u'\tau}(v-\eta_\tau)=0$ over the other nodes. Along the list (cycle order after $u'$) the values
first are $\le v$ (from $u'$ down to $r$) and then $\ge v$ (from $r+1$ to $u$), so $h_\tau=v-\eta_\tau$ changes sign once; Lemmas N.5a,
N.5b (with $a_\tau=C_{u\tau}$) give $h=0$, so $\eta_r=\eta_{r+1}$, contradicting (P).
(2) One node is $r+1$ (or $r$): its neighbour $u$ in the cycle is harmonic, and by $(H_u)$ $\eta_u$ is an average with positive weights of
all other values (for $u=G$: of the interior values, by $(H_G)$), all $\le\eta_{r+1}=\eta_u$ (resp. $\ge\eta_r$); so all values are equal,
and again $\eta_r=\eta_{r+1}$. Hence $s^*$ does not exist and the chain holds at $P_1$. $\square$

*Remarks.* (1) Exterior mass at $a$ or $b$ is allowed (used for particles stuck at a wall, which then belong to $G$). (2) Numerics:
`code_N/exp_eta.py` → `exp_eta.txt`, 15 998 random configurations (not equilibria), weights over 5 decades, $\beta\in\{0.2,0.5,0.8,0.95\}$: no
violation of monotonicity or of the signs [numerical]. (3) The heuristic "a frozen exterior confines the cloud, so merging can
shrink other gaps", with which this pass started, is **false** [failed]: N.5 shows the opposite.

**Theorem N.6 (merging never shrinks other gaps, window form of L.9) [proved under (NW)].** Let $\Omega$ be a good window, $\mathcal P$ a
partition as in §3 with $N\ge3$ cells, $r$ an index, $q^{**}=q^{\mathcal P}$, and $q^*=q^{\mathcal P'}$ for $\mathcal P'$ = $\mathcal P$ with $I_r,I_{r+1}$ merged.
Let $\gamma^{**}=q^{**}_{r+1}-q^{**}_r$ and, for $0\le t\le\gamma^{**}$, let $q(t)$ be the minimizer of $E_{\mathcal P}$ on $A_t=\{q\in K_N:q_{r+1}-q_r=t\}$.
Assume **(NW)**: $a<q_1(t)$ and $q_N(t)<b$ for $0<t\le\gamma^{**}$. Then every gap between consecutive particles $\sigma,\sigma+1\notin\{r,r+1\}$ is at
least as large in $q^*$ as in $q^{**}$. Consequently, merging a block of consecutive cells one at a time (with (NW) at every step)
does not decrease any gap between consecutive particles outside the block.

*Proof.* We follow L.9 (a)–(g) of constructor_L, with $[0,1)$ replaced by $[a,b]$ and no pinning. (a) $q(t)$ exists and is unique:
$E_{\mathcal P}$ is continuous and strictly convex on the compact convex $A_t$ (§3). (b) For $0<t$, $q(t)$ is strictly ordered: a maximal block
of coincident particles cannot contain both $r,r+1$; move its last particle right if the block starts with $r+1$, else its first
particle left (if the block ends with $r$ this is not $r$, as the block has $\ge2$ particles); by (NW) and maximality the move stays in
$A_t$, and the cusp of $V$ gives a decrease, as in N.3(a). (c) For $0<t$: $F_\sigma(q(t))=c$ ($\sigma\ne r,r+1$) and
$c_r(F_r-c)+c_{r+1}(F_{r+1}-c)=0$ (derivatives along $e_\sigma$ and $e_r+e_{r+1}$, feasible both ways by (b) and (NW)); $q(\gamma^{**})=q^{**}$, since
$q^{**}\in A_{\gamma^{**}}$ minimizes over $K_N\supset A_{\gamma^{**}}$. (d) On $A_0$, $E_{\mathcal P}$ is the energy of $\mathcal P'$ ($V(0)=0$; the $U$-terms and the
pair terms with other particles add up), so $q(0)$ is $q^*$ with the merged particle doubled. (e) $t\mapsto q(t)$ is continuous on
$[0,\gamma^{**}]$: limit points of $q(t_k)$ lie in $A_t$, and every $q'$ in the dense subset $\{a<q'_1,\ q'_N<b\}$ of $A_t$ (dense since
$t\le\gamma^{**}<b-a$; by continuity of $E_{\mathcal P}$ this subset suffices) is a limit of points $q'_k\in A_{t_k}$ (apply to the coordinates
the increasing piecewise linear map of $[a,b]$ fixing $a,b,q'_r$ and sending $q'_{r+1}$ to $q'_r+t_k$; for $t=0$ set $q'_{r+1}=q'_r+t_k$ and
compress $[q'_r,b]$ affinely onto $[q'_r+t_k,b]$), so limit points minimize on $A_t$ and equal $q(t)$ by (a). (f) For $0<t\le\gamma^{**}$
the equations (c) define $q(t)$ near $t$ by the implicit function theorem: the unknowns are $q_\sigma$ ($\sigma\ne r,r+1$) and the
common shift of $q_r,q_{r+1}$, and the Jacobian is the Hessian of $E_{\mathcal P}$ restricted to the span of these directions, which is
positive definite (the Hessian of $E_{\mathcal P}$ at a strictly ordered point of $(a,b)^N$ is exactly the matrix $L$ of this section with
$\lambda=\nu|_{\mathbb R\setminus\Omega}$, since $\partial_{q_i}E_{\mathcal P}=-c_i(F_i-c)$, $k'=-\psi$ and $w_\sigma=-(W^\Omega)'(q_\sigma)=\int\psi(q_\sigma-x)\,d\nu|_{\mathbb R\setminus\Omega}(x)$,
differentiating under the integral as in Lemma N.0(b)). By (a) and (b) the branch is $q(t)$, so
$q$ is $C^\infty$ on $(0,\gamma^{**}]$. Differentiating (c), $\eta=dq/dt$ satisfies $(H_\sigma)$ for $\sigma\ne r,r+1$ and $(L\eta)_r+(L\eta)_{r+1}=0$ (the
mutual terms of $r,r+1$ cancel), hence $(H_G)$, and (P). (g) By Theorem N.5, for consecutive $\sigma,\sigma+1\notin\{r,r+1\}$ (necessarily on the
same side), $\frac d{dt}(q_{\sigma+1}-q_\sigma)=\eta_{\sigma+1}-\eta_\sigma<0$ on $(0,\gamma^{**}]$; so the gap at $t\downarrow0$ is at least the gap at $\gamma^{**}$,
and (e) gives the claim. For a block, merge one neighbour at a time; consecutive particles outside the block stay outside
every merged pair. $\square$

*Remarks.* (1) Without (NW) a particle may stick to a wall along the path; it then moves with $\eta=0$ and can be put into the
exterior node $G$ (Remark (1) after N.5), so N.5 still gives the sign of $\frac d{dt}$ of the gaps on intervals of $t$ where the set of stuck
particles is constant. Control across the switching times is supplied by Theorem N.6′ below (Lipschitz path). (2) Numerics: `exp_merge.py` (units in the field of the exterior Lebesgue measure, blocks of
$2$–$60$ merged, $\beta\in\{0.3,0.5,0.8\}$: other gaps grow by factors $1.000$–$1.78$); `exp_L9win.py` → `exp_L9win.txt` (153 random merges,
weights over 4 decades, random exteriors with atoms close to the walls, random $c$, residuals $<10^{-11}$: smallest relative
change of another gap $+7\cdot10^{-13}$, never negative); `exp_adversarial.py` → `exp_adversarial.txt` (heavy merging pair, light
particles, one-sided exterior: light gaps grow by $3\%$–$19\%$) [numerical]. (3) A particle on the right of the merged pair moves
*towards* it ($\eta_\sigma>0$ and $t$ decreases), so merging contracts the configuration towards the merge while opening every gap;
the freed length is absorbed by the exterior field.

**Lemma N.5′ (battery at the ground) [proved].** Suppose in the setting of N.5 that $r$ is replaced by the ground: unknowns $\eta_\sigma$ for
$\sigma\ne r$, $\eta_r:=0=\eta_G$, $\eta_{r+1}=1$, and $(H_\sigma)$ for $\sigma\ne r,r+1$, where $r$ is treated as exterior mass $c_r\delta_{q_r}$ with $q_r\le a$. This is the case
$r=1$, $q_1=a$. Then $1=\eta_{r+1}>\eta_{r+2}>\dots>\eta_N>0$. The mirror statement holds when $r+1=N$ sits at $b$.
*Proof.* As for N.5, with the cycle $r+1,\dots,N,G'$ ($G'=G\cup\{r\}$) and $G'$ a terminal. At the base point (weights $\varepsilon$ on the harmonic
nodes) $\eta^0_\sigma=c_{r+1}\psi_{\sigma,r+1}/(c_{r+1}\psi_{\sigma,r+1}+w'_\sigma)$, $w'_\sigma=\int\psi(q_\sigma-x)\,d(\lambda+c_r\delta_{q_r})(x)$. This is strictly decreasing in $q_\sigma$, since
$\psi(q_\sigma-x)/\psi(q_\sigma-q_{r+1})$ increases in $q_\sigma$ for $x\le a$ and for $x\ge b$, and it lies in $(0,1)$. In the continuation, equal consecutive harmonic
nodes are excluded by N.5a(α) and N.5b, exactly as in case (1) of N.5: the list after $u'$ reads "down to $G'$ (value $0$), then from
$r+1$ (value $1$) up to $u$". The equalities $\eta_{r+2}=1$ and $\eta_N=0$ are excluded as in case (2), by $(H_{r+2})$ and $(H_N)$, since the
terminals $r+1$ and $G'$ carry positive conductance to every node. $\square$
[numerical: `exp_eta_wall.py`, 11 850 random configurations, no violation.]

**Theorem N.6′ (N.6 without (NW)) [proved].** The conclusion of Theorem N.6 holds without the assumption (NW).

*Proof.* Notation as in N.6; $q(t)$ is the minimizer on $A_t$, $0\le t\le\gamma^{**}$. Since $N\ge3$ and $q^{**}$ is strictly ordered, $\gamma^{**}<b-a$.
Steps (a), (d) and (e) of N.6 did not use (NW).
*(b′) Strict order for $t>0$.* Let $B$ be a maximal block of $\ge2$ coincident particles at $y$. It contains at most one of $r,r+1$. If
$a<y<b$, one end of $B$ is not a pair member. Move that particle outwards (the first particle left, or the last right) by $\delta$; this
is feasible by maximality, also when it is particle $1$ or $N$. If $y=a$, then $B=\{1,\dots,j\}$. If $j\ne r$, move particle $j$ right. If $j=r$,
move $r$ and $r+1$ right together: this is feasible unless $r+1$ starts a block at $a+t$, and that block is interior (it cannot
lie at $b$, as $t<b-a$), so it is treated by the first case. The case $y=b$ is symmetric. Each move decreases $E_{\mathcal P}$ (cusp of $V$,
as in N.3(a)), contradicting minimality. So $q(t)$ is strictly ordered; only $q_1=a$ and $q_N=b$ are possible at the walls.
*(c′) KKT.* $F_\sigma=c$ for $\sigma\notin\{r,r+1\}$ with $a<q_\sigma<b$. If the pair is off the walls, $c_r(F_r-c)+c_{r+1}(F_{r+1}-c)=0$.
*(L) $q$ is locally Lipschitz on $(0,\gamma^{**}]$.* Fix $t_0\in(0,\gamma^{**})$. By (b′), (e) and compactness, the gaps of $q(t)$ are $\ge g_0>0$ on $[t_0,\gamma^{**}]$.
Let $\theta_0=\frac12(b-a-\gamma^{**})$; for each $t$ one of $b-q_{r+1}(t)$, $q_r(t)-a$ is $\ge\theta_0$. Take $t,t'\in[t_0,\gamma^{**}]$ so close that $q=q(t)$ and
$q'=q(t')$ differ by $<g_0/4$ and, say, $b-q_{r+1},\,b-q'_{r+1}\ge\theta_0/2$ (the other case is symmetric, stretching towards $a$). For $p\in A_s$ let
$S_{s\to s'}(p)$ keep $p_\sigma$ ($\sigma\le r$) and replace $p_\sigma$ ($\sigma\ge r+1$) by $b-(b-p_\sigma)\frac{b-p_r-s'}{b-p_r-s}$; then $S_{s\to s'}(p)\in A_{s'}$. Put
$\Delta'=S_{t\to t'}(q)-q$ and $\Delta=S_{t'\to t}(q')-q'$. Then $\Delta_\sigma,\Delta'_\sigma=0$ for $\sigma\le r$, $|\Delta_\sigma|\le4(b-q'_\sigma)|t-t'|/\theta_0$, and
$|\Delta+\Delta'|\le C|t-t'|(|q-q'|+|t-t'|)$. The variational inequalities $\langle\nabla E(q),S_{t'\to t}(q')-q\rangle\ge0$ and
$\langle\nabla E(q'),S_{t\to t'}(q)-q'\rangle\ge0$ ($E=E_{\mathcal P}$ is convex and $C^1$ on $K_N$ near these points) add up to
$$\langle\nabla E(q)-\nabla E(q'),q-q'\rangle\le\langle\nabla E(q)-\nabla E(q'),\Delta\rangle+\langle\nabla E(q'),\Delta+\Delta'\rangle .$$
The left side is $\ge\lambda_0|q-q'|^2$, $\lambda_0=\min_ic_i\cdot\inf_{[a,b]}w>0$, where $w=-(W^\Omega)'=\int\psi(\cdot-\tau)\,d\nu|_{\mathbb R\setminus\Omega}$: the pair part of $E$ is convex
on $K_N$ and $U'=c-W^\Omega$ has $U'(x)-U'(y)\ge\inf w\,(x-y)$. On the right, $|\nabla E(q')|\le C(g_0)$, so the second term is
$\le C|t-t'|(|q-q'|+|t-t'|)$. In the first term the pair forces are Lipschitz on configurations with gaps $\ge g_0/2$. The field
part is $\sum_{\sigma\ge r+1}c_\sigma|W^\Omega(x_\sigma)-W^\Omega(y_\sigma)||\Delta_\sigma|$ with $x_\sigma=q_\sigma$, $y_\sigma=q'_\sigma\in[a+t_0,b]$. Here $w(s)\le C_1((b-s)^{-\beta}+1)$ on $[a+t_0,b)$, by
the finite upper density of $b$ (dyadic shells: $\int_{(b,b+h_0]}(\tau-s)^{-1-\beta}d\nu\le C_\beta M(b-s)^{-\beta}$), and $s-\tau\ge t_0$ for $\tau\le a$. If $b-x\ge(b-y)/2$, then
$|W^\Omega(x)-W^\Omega(y)|\le C|x-y|((b-y)^{-\beta}+1)$. Otherwise $x-y>(b-y)/2$ and $|W^\Omega(x)-W^\Omega(y)|\le C(b-y)^{1-\beta}\le 2C(b-y)^{-\beta}|x-y|$. Either
way $|W^\Omega(x)-W^\Omega(y)|(b-y)\le C|x-y|$, so the first term is $\le C|q-q'||t-t'|$. Hence $\lambda_0|q-q'|^2\le C|t-t'||q-q'|+C|t-t'|^2$, and
$|q(t)-q(t')|\le C'|t-t'|$.
*(f′) Derivatives.* By Rademacher, $\eta=\dot q(t)$ exists for a.e. $t$. At such $t$: if $q_1(t)=a$, then $\eta_1=0$ ($q_1-a\ge0$ has a minimum
at $t$); likewise at $b$. For the other $\sigma\notin\{r,r+1\}$, $F_\sigma(q(s))=c$ near $t$ by (b′), (c′) and continuity, so $(H_\sigma)$ holds. If the pair is
off the walls, the pair equation holds as in N.6(f); always $\eta_{r+1}-\eta_r=1$. Put the stuck particles into $G$ (exterior mass at
$a$ or $b$; Remark (1) after N.5). The reduced system is that of N.5, or of N.5′ if $r=1$ is stuck at $a$ (resp. $r+1=N$ at $b$).
(g′) In all cases $\frac d{dt}(q_{\sigma+1}-q_\sigma)<0$ at a.e. $t\in[t_0,\gamma^{**}]$, for consecutive $\sigma,\sigma+1\notin\{r,r+1\}$; a stuck particle has $\eta=0$
and its neighbour lies on the correct side of $0$. The gaps are Lipschitz on $[t_0,\gamma^{**}]$, so they are nonincreasing in $t$ there. Let
$t_0\downarrow0$ and use (e) and (d). $\square$

*Remark.* (NW) was only used in N.6 to apply the implicit function theorem. N.6′ replaces it by Lipschitz continuity of the
path, which holds because the exterior field of a good window has $|(W^\Omega)'(s)|\lesssim\operatorname{dist}(s,\{a,b\})^{-\beta}$. The case analysis in (b′)
and the estimate (L) are new in this pass and deserve an independent check.

## 6. Consequences for (B) and (A) via microscopic gap laws

Fix a good window $\Omega=(a,b]$, $m_\Omega=\nu(\Omega)>0$, its atoms $p_j$ (weights $w_j$, $j\ge1$, possibly finitely many) and compact
intervals $[a',b']\subset(a'',b'')\subset[a'',b'']\subset(a,b)$.

**Standard partitions.** For $n\ge1$ let $0<m_n\le\frac12\min\{n^{-2},w_1,\dots,w_n\}$ (and $m_n<m_0$ below; N.12 shrinks $m_n$ further). The intervals $J_1,\dots,J_n$ cut
$(0,m_\Omega)$ into at most $n+1$ further open intervals. Split each of length $\ge m_n$ into cells of lengths in $[m_n,2m_n]$, and adjoin
each of length $<m_n$ to an adjacent $J_j$. This gives $\mathcal P_n$: *atom cells* $J^{(n)}_j\supset J_j$ with $|J^{(n)}_j|-w_j<2m_n$ ($j\le n$) and
*unit cells* of lengths in $[m_n,2m_n]$. N.3(c) applies ($|B_n|\le2nm_n\to0$). Let $\mathcal P^0_n$ be $\mathcal P_n$ with every atom cell split
into cells of lengths in $[m_n,2m_n]$ (possible, $|J^{(n)}_j|\ge w_j\ge2m_n$).

**(G$_{\rm win}$) (unit-gap law) [open].** There are $D'<\infty$, $n_0$ such that for $n\ge n_0$, any two consecutive unit cells of $\mathcal P_n$
whose particles in $q^{\mathcal P_n}$ lie in $[a',b']$ are at distance $\ge m_n/D'$.

**(Base$_{\rm win}$) [open; needed for (A) via N.10, no longer for (B) after N.12].** There are $D<\infty$ and $m_0>0$ such that for every $m\in(0,m_0)$ and every
partition $\mathcal P$ of $(0,m_\Omega)$ into intervals of lengths in $[m,2m]$, any two consecutive particles of $q^{\mathcal P}$ lying in
$[a'',b'']$ are at distance $\ge m/D$.

(Base$_{\rm win}$) involves $\nu$ only through the exterior potential $U$ (real-analytic and strictly convex on $(a,b)$) and the mass
$m_\Omega$: it is a no-clustering estimate, at the scale of the interparticle distance, for ground states of a one-dimensional gas with
pair potential $-|z|^{1-\beta}$ and nearly equal charges in a smooth convex confinement. In the periodic case its analog is trivial
(equal charges are equally spaced, by symmetry; this is the starting point of L.10); in a window there is no symmetry.
[numerical] `exp_L9win.py`: weights uniform in $[m,2m]$, an asymmetric exterior with atoms at distance $0.01$ from the walls,
$\beta\in\{0.3,0.5,0.8\}$, $N=1/m\in\{50,\dots,800\}$: $\min_{[0.2,0.8]}(\text{gap})\cdot N$ stays in $[0.39,0.48]$, with no trend.

**Theorem N.7 ((B) from the unit-gap law) [conditional on (G$_{\rm win}$)].** $\nu_{\rm na}\le2D'\,m_1$ on $(a',b')$. Hence, if (G$_{\rm win}$) holds for
windows and intervals $(a',b')$ covering $\mathbb R$, then $\nu_{\rm na}$ is absolutely continuous with locally bounded density: $\nu$ has no
singular continuous part, i.e. (B) has a negative answer.

*Proof.* Let $\mu^u_n=\sum_{\text{unit cells}}c_i\delta_{q_i}$ and $\mu^{at}_n=\mu_n-\mu^u_n$ for $q=q^{\mathcal P_n}$. By N.3(c) the atom particles tend to $p_j$
and $|J^{(n)}_j|\to w_j$, so $\mu^{at}_n\to\nu_{\rm at}|_\Omega$ weakly (dominated convergence in $j$; $\sum_{j>n}w_j\to0$; $\sum_{j\le n}(|J^{(n)}_j|-w_j)\le2nm_n\to0$),
and $\mu^u_n=\mu_n-\mu^{at}_n\to\nu_{\rm na}|_\Omega$ weakly. Let $J\subset(a',b')$ be an open interval. The unit particles in $J$ form at most $n+1$ runs of
consecutive unit cells (runs are separated by atom particles), with disjoint convex hulls. A run of $k$ unit particles in $J$
has $(k-1)m_n/D'\le$ (length of its hull), so its mass is $\le2m_nk\le2m_n+2D'\cdot$(length of its hull). Summing,
$\mu^u_n(J)\le2(n+1)m_n+2D'|J|$. By weak convergence, $\nu_{\rm na}(J)\le\liminf\mu^u_n(J)\le2D'|J|$; outer regularity of $m_1$ (as in the proof
of Lemma PLG) gives $\nu_{\rm na}\le2D'm_1$ on $(a',b')$. $\square$

**Lemma N.8a (the unconstrained window equilibrium) [proved; standard].** $\mathcal E(\mu)=\frac12\iint V(x-y)\,d\mu d\mu+\int U\,d\mu$ has a unique
minimizer $\mu_{\rm eq}$ among positive measures of mass $m_\Omega$ on $[a,b]$; $\mu_{\rm eq}$ has no atoms; and for partitions with mesh $\to0$,
the window minimizers satisfy $R_{q^{\mathcal P}}\to Q_{\rm eq}$ a.e. ($Q_{\rm eq}$ = quantile function of $\mu_{\rm eq}$).
*Proof.* Existence: weak compactness and weak continuity ($V,U$ continuous on compacts). Uniqueness: for $\mu_0\ne\mu_1$ of equal mass,
$s\mapsto\mathcal E((1-s)\mu_0+s\mu_1)$ is a quadratic polynomial with leading coefficient $\frac12\iint V\,d\sigma d\sigma$, $\sigma=\mu_1-\mu_0$, which is
$>0$: $-|z|^{\alpha}$ ($0<\alpha=1-\beta<2$) is conditionally positive definite, with
$-\iint|x-y|^\alpha d\sigma d\sigma=c_\alpha\int|\hat\sigma(\xi)|^2|\xi|^{-1-\alpha}d\xi$, $c_\alpha>0$, for compactly supported signed $\sigma\ne0$ with
$\sigma(\mathbb R)=0$ (Schoenberg; standard). No atoms: moving mass $\varepsilon$ from an atom of weight $w$ by $\delta$ (into $[a,b]$) changes $\mathcal E$ by
$-\varepsilon w\delta^{1-\beta}/(1-\beta)+O(\varepsilon\delta)+O(\varepsilon^2)<0$ for suitable small $\delta,\varepsilon$. Convergence: as in N.3(c), with no atom cells and
uniqueness of $\mu_{\rm eq}$ (among all measures, which all are $R_\#\mathrm{Leb}$ for nondecreasing $R$) in place of Theorem N.1. $\square$

**Proposition N.8 ((G$_{\rm win}$) from the base case) [conditional on (Base$_{\rm win}$); (NW) is not needed, by N.6′].** Suppose
$u_1:=F(a'-\delta)>0$ and $u_2:=F(b'+\delta)<m_\Omega$ for some $\delta>0$ (mass of $\nu$ in $\Omega$ on both sides of $[a'-\delta,b'+\delta]$), and
$[a'',b'']\supset[Q_{\rm eq}(u_1/4),\ Q_{\rm eq}((u_2+3m_\Omega)/4)]$, which is possible inside $(a,b)$ because $\mu_{\rm eq}$ has no atoms, so
$Q_{\rm eq}((0,m_\Omega))\subset(a,b)$. Then (G$_{\rm win}$) holds with $D'=D$.

*Proof.* Go from $\mathcal P^0_n$ to $\mathcal P_n$ by merging, one neighbour at a time, the pieces of each atom cell. Two consecutive unit
cells of $\mathcal P_n$ are consecutive in every intermediate partition and never in a merged block, so by Theorem N.6′ their distance
never decreases. Positions: let $R_n=R_{q^{\mathcal P_n}}\to Q$ and $R^0_n=R_{q^{\mathcal P^0_n}}\to Q_{\rm eq}$ a.e. (N.3(c), N.8a); nondecreasing functions
converging a.e. converge at every continuity point of the limit. Pick continuity points $u'\in(u_1/2,u_1)$ of $Q$ and
$u''\in(u_1/4,u_1/2)$ of $Q_{\rm eq}$ (and symmetric ones on the right). $Q(u')\le a'-\delta$ (as $F(a'-\delta)=u_1>u'$), so for large $n$ every cell
with quantiles $\le u_1/2$ has its particle $<a'$ in $q^{\mathcal P_n}$; and $R^0_n\ge R^0_n(u'')\to Q_{\rm eq}(u'')\ge Q_{\rm eq}(u_1/4)$ on $[u_1/2,m_\Omega)$. So for
large $n$ a pair of unit cells whose particles end in $[a',b']$ has quantiles in $(u_1/2,(u_2+m_\Omega)/2)$, and its particles in $q^{\mathcal P^0_n}$
lie in $[a'',b'']$ (up to $o(1)$, absorbed by taking $[a'',b'']$ slightly larger), where (Base$_{\rm win}$) gives distance $\ge m_n/D$. $\square$

**Corollary N.9 [conditional on (Base$_{\rm win}$) for all good windows; superseded by the unconditional N.12′].** Every $k$-reflectionless measure $\nu$ (not a single
atom) has $\nu_{\rm na}\ll m_1$; the density is bounded near every point $x$ such that $\nu$ charges both $(x-\varepsilon,x)$ and $(x,x+\varepsilon)$
for every $\varepsilon>0$. In particular (B) has a negative answer.
*Proof.* The set $Y$ of $x\in\operatorname{supp}\nu$ with $\nu((x-\varepsilon,x))=0$ or $\nu((x,x+\varepsilon))=0$ for some $\varepsilon>0$ is countable (assign to such
$x$ a rational in the empty one-sided interval; two points with the same rational would contradict $x\in\operatorname{supp}\nu$), hence
$\nu_{\rm na}$-null. For $x\notin Y$, take a good window $(a,b]\ni x$ (Lemma N.0(a)) and $a'<x<b'$, $\delta>0$, with $\nu$-mass in $(a,a'-\delta)$ and in
$(b'+\delta,b]$; N.8 and N.7 give $\nu_{\rm na}\le2D\,m_1$ on $(a',b')$. Countably many such intervals cover $\mathbb R\setminus Y$ up to a $\nu_{\rm na}$-null set
(Lindelöf). $\square$

**(H1-loc), i.e. (A).** For (A) one needs in addition the atom gaps:
**(Atom$_{\rm win}$) [open].** There are $\kappa,D''$ such that in $q^{\mathcal P_n}$, every gap in $[a',b']$ next to an atom particle of weight $W$ is
$\ge\kappa W/D''$.
**Proposition N.10 [conditional on (G$_{\rm win}$) and (Atom$_{\rm win}$)].** $\nu$ satisfies PLG$(M)$ at the points of $\operatorname{supp}\nu\cap(a',b')$ for
$r\le r_0$, with $M=2\max(4D',2D''/\kappa)$; hence $\iint_{I\times I}|k(t-\tau)|\,d\nu d\nu<\infty$ for compact $I\subset(a',b')$. So (A) holds at every
point covered by such windows.
*Proof.* All consecutive gaps of $q^{\mathcal P_n}$ in $[a',b']$ satisfy $\gamma_i\ge(c_i+c_{i+1})/D_*$, $D_*=\max(4D',2D''/\kappa)$ (unit–unit:
$c_i+c_{i+1}\le4m_n$; with an atom: $c_i+c_{i+1}\le2\max$). For a particle $q_s$ and the particles $q_{s+1},\dots,q_{s+k}$ in $(q_s,q_s+r)\subset[a',b']$,
$\sum_{j=1}^kc_{s+j}\le\sum_{j=0}^{k-1}(c_{s+j}+c_{s+j+1})\le D_*r$; likewise on the left. So $\mu_n$ has PLG$(2D_*)$ at its particles, for $r$ up to
the distance to $\partial[a',b']$. The proof of Lemma PLGlimit (vague convergence, open sets) is local and gives the same for $\nu$
on $(a',b')$, for $r\le r_0$. The proof of Lemma PLG is local as well and gives the energy bound on compact $I\subset(a',b')$ (pairs at
distance $\ge r_0$ contribute at most $r_0^{-\beta}\nu(I)^2$). $\square$

In the periodic case, (Atom) is L.3 + L.10(ii)–(iii) (constructor_L), whose proof pins the merged atom by translation. In a window
translations are not symmetries, but *left* shifts preserve super-solutions (they increase $W^\Omega$) and *right* shifts preserve
sub-solutions. This gives half of (Atom$_{\rm win}$):

**Lemma N.11a (line Riemann inequality) [proved].** Let $\kappa_\beta=(1-\beta)^{1/\beta}\in(0,e^{-1})$. For $t\ge0$, $L>0$:
$\frac1L\int_t^{t+L}z^{-\beta}dz\le(t+\kappa_\beta L)^{-\beta}$, with equality at $t=0$.
*Proof.* By scaling $L=1$. Let $A(t)=\int_t^{t+1}z^{-\beta}dz$ and $\varphi(t)=A(t)^{-1/\beta}-t$, continuous on $[0,\infty)$, $\varphi(0)=(1-\beta)^{1/\beta}=\kappa_\beta$. For
$t>0$, $\varphi'(t)=\frac1\beta A^{-1/\beta-1}\big(t^{-\beta}-(t+1)^{-\beta}\big)-1$, and $t^{-\beta}-(t+1)^{-\beta}=\beta\int_t^{t+1}z^{-1-\beta}dz\ge\beta A^{(1+\beta)/\beta}$ by Jensen
($s\mapsto s^{(1+\beta)/\beta}$ is convex; apply it to $s=z^{-\beta}$ on the probability space $[t,t+1]$). So $\varphi'\ge0$, $\varphi\ge\kappa_\beta$, i.e.
$A(t)\le(t+\kappa_\beta)^{-\beta}$. $\square$ [numerical check: `check_lineL2.py`, relative margin $\ge0$ on a grid, $=0$ only at $t=0$.]

**Lemma N.11b (comparison with one pinned particle) [proved].** Let $q=q^{\mathcal P}$, $A$ an index, and $\rho\in\mathbb R^N$ strictly increasing with
$\rho_A=q_A$, $\rho\le b$, and $F_\sigma(\rho)\ge c$ for every $\sigma\ne A$ with $\rho_\sigma\in(a,b]$ ($F_\sigma$ as in N.3, with the pair terms of $\rho$). Then $\rho\le q$.
Mirror: if $\rho\ge a$ and $F_\sigma(\rho)\le c$ for every $\sigma\ne A$ with $\rho_\sigma\in[a,b)$, then $\rho\ge q$.
*Proof.* If $D=\rho-q$ has $\max D=D_s>0$, then $s\ne A$, $\rho_s\in(q_s,b]\subset(a,b]$ and $q_s<b$, so $F_s(q)\le c\le F_s(\rho)$ (KKT, N.3(a)). But $D_l\le D_s$
for all $l$ gives $k(\rho_s-\rho_l)\le k(q_s-q_l)$ ($k$ decreases on each half-line, and the order is the same), and $W^\Omega(\rho_s)<W^\Omega(q_s)$
(N.0(b)); so $F_s(\rho)<F_s(q)$, a contradiction. The mirror is identical. $\square$

**Proposition N.11 (atom gaps on one side; window form of L.3) [proved; no (NW)].** Let $\mathcal P$ have consecutive cells $b,\dots,b+p-1$
($p\ge2$) of equal length $m$, and let $\mathcal P^*$ be $\mathcal P$ with these merged into one cell (index $A$) of length $W=pm$. Write
$q^{**}=q^{\mathcal P}$ with block positions $y_1<\dots<y_p$ and other positions $x_\sigma$, $q^*=q^{\mathcal P^*}$, $\zeta^*=q^*_A$, $\bar y=\frac1p\sum y_i$. Let $\ell>0$
with $y_{i+1}-y_i\ge\ell$, and put $\zeta_R=y_p+\ell-\kappa_\beta p\ell$, $\zeta_L=y_1-\ell+\kappa_\beta p\ell$. Then $\zeta_L<\bar y<\zeta_R$, and:
(i) if the block has a right neighbour with $x_{b+p}-y_p\ge\ell$ and $\zeta^*\le\zeta_R$, then $q^*_{A+1}-\zeta^*\ge\kappa_\beta p\ell$;
(ii) if it has a left neighbour with $y_1-x_{b-1}\ge\ell$ and $\zeta^*\ge\zeta_L$, then $\zeta^*-q^*_{A-1}\ge\kappa_\beta p\ell$;
(iii) under both hypotheses, at least one gap next to the atom is $\ge\kappa_\beta p\ell=\kappa_\beta W\ell/m$, and both are if $\zeta^*\in[\zeta_L,\zeta_R]$; this
interval contains $[y_1,y_p]$ when $\kappa_\beta p\le1$.

*Proof.* $y_p-y_i\ge(p-i)\ell$ gives $\bar y\le y_p-\frac{p-1}2\ell$, so $\zeta_R-\bar y\ge\ell(\frac{p+1}2-\kappa_\beta p)>0$ as $\kappa_\beta<\frac12$; symmetrically $\bar y>\zeta_L$.
(i) Let $\rho_\sigma=x_\sigma$ ($\sigma\ne A$), $\rho_A=\zeta_R$; it is strictly increasing ($x_{b-1}<y_1\le\bar y<\zeta_R<y_p+\ell\le x_{b+p}$). For $\sigma\ne A$ with
$x_\sigma\in(a,b]$, $F_\sigma(q^{**})\ge c$ (KKT), and $F_\sigma(\rho)-F_\sigma(q^{**})=W k(x_\sigma-\zeta_R)-m\sum_ik(x_\sigma-y_i)$. *Right* of the block ($x=x_\sigma\ge x_{b+p}$):
$z_j:=x-y_{p+1-j}\ge u+(j-1)\ell$ with $u=x-y_p\ge\ell$; as $z^{-\beta}$ decreases, $z_j^{-\beta}\le\frac1\ell\int_{u+(j-2)\ell}^{u+(j-1)\ell}z^{-\beta}dz$; summing and applying
N.11a with $t=u-\ell\ge0$, $L=p\ell$: $\sum_jz_j^{-\beta}\le p(t+\kappa_\beta p\ell)^{-\beta}=p(x-\zeta_R)^{-\beta}$, i.e. $m\sum_ik(x-y_i)\le Wk(x-\zeta_R)$. *Left* of the block
($x<y_1$): by convexity of $y\mapsto(y-x)^{-\beta}$ on $(x,\infty)$, $m\sum_i(y_i-x)^{-\beta}\ge W(\bar y-x)^{-\beta}\ge W(\zeta_R-x)^{-\beta}$, i.e.
$Wk(x-\zeta_R)\ge m\sum_ik(x-y_i)$. So $F_\sigma(\rho)\ge c$. Now shift: $s=\zeta^*-\zeta_R\le0$, $\rho^s=\rho+s$. Pair terms are invariant; if $\rho^s_\sigma\in(a,b]$
then $x_\sigma\in(a,b]$ and $W^\Omega(x_\sigma+s)\ge W^\Omega(x_\sigma)$, so $F_\sigma(\rho^s)\ge F_\sigma(\rho)\ge c$. Also $\rho^s\le b$ and $\rho^s_A=\zeta^*=q^*_A$. By N.11b,
$\rho^s\le q^*$; hence $q^*_{A+1}-\zeta^*\ge(x_{b+p}+s)-(\zeta_R+s)=(x_{b+p}-y_p-\ell)+\kappa_\beta p\ell\ge\kappa_\beta p\ell$.
(ii) Mirror: atom at $\zeta_L$, the mirrored N.11a on the left, Jensen on the right (using $\zeta_L<\bar y$), a sub-solution; shift by
$\zeta^*-\zeta_L\ge0$ (which decreases $W^\Omega$, preserving $F\le c$), and the mirror of N.11b.
(iii) $\zeta_L<\zeta_R$, so $\zeta^*\le\zeta_R$ or $\zeta^*\ge\zeta_L$. If $\kappa_\beta p\le1$, then $\zeta_L\le y_1$ and $\zeta_R\ge y_p$. $\square$

*Remarks (N.11).* (1) [proved] $\zeta^*\in[y_1,y_p]$: merge the block one neighbour at a time (the end point $q^*$ is the same).
Along each Lipschitz merging path of N.6′, a.e. in $t$, N.5 or N.5′ gives that particles on the left of the merging pair move right,
those on the right move left, and stuck particles stay. The merged particle lies between the pair, so the hull of the block
only shrinks. Hence for blocks with $\kappa_\beta p\le1$ both atom gaps are $\ge\kappa_\beta p\ell$.
(2) In the setting of §6, take $q^{**}$ for $\mathcal P_n$ with the atom cell $J^{(n)}_j$ split into $p$ equal pieces of length in $[m_n,2m_n)$
(N.8 covers this partition as well: start from $\mathcal P^0_n$ with that equal split and merge the other atom cells), and suppose the
neighbouring cells of $J^{(n)}_j$ are unit cells. Then $\ell=m_n/D$ is admissible and N.11 gives: one gap next to the atom particle of
$p_j$ in $[a',b']$ is $\ge\kappa_\beta pm_n/D>\kappa_\beta W_j/(2D)$ [conditional on (Base$_{\rm win}$)]; both gaps are, if $\kappa_\beta p\le1$.
(3) **The missing half of (Atom$_{\rm win}$)** is the localisation $\zeta^*\in[\zeta_L,\zeta_R]$ of the merged atom for large blocks ($\kappa_\beta p>1$),
i.e. that the merged atom does not sit within $(\kappa_\beta p-1)\ell$ of an end of its block. One-sided gaps do not suffice for PLG (an
atom of weight $W$ at distance $\ell\ll W$ from a unit violates PLG at scale $2\ell$). The neighbouring-atom case is as in L.10(iii)
and is not treated here.
(4) [numerical] `exp_atom.py` → `exp_atom.txt`: random exteriors, $N\in[20,160)$ cells with weights in $[m,2m]$, a block of
$2\le p<N/2$ equal cells merged, $\beta\in\{0.2,0.5,0.8\}$, 148 accepted solves (residuals $<10^{-11}$): no violation of (i) or (ii); in
**every** case $\zeta^*\in[\zeta_L,\zeta_R]$, and both atom gaps are $\ge1.47\,\kappa_\beta p\ell$ (min ratios $1.47$, $1.75$, $2.90$ for
$\beta=0.2,0.5,0.8$). So the missing localisation is supported numerically, with room to spare.
(5) Heuristic for (3): with the exterior frozen at its $q^*$ positions, the atom solves $G^*(\zeta^*)=c$; its light neighbours are
pushed out to a cavity, and a smaller cavity on one side pushes the atom to the other side, so the near field restores
centring. Making this quantitative needs the same microscopic control as (Base$_{\rm win}$).

**Summary of the reduction in this section.** (B) $\Leftarrow$ (G$_{\rm win}$) [N.7] $\Leftarrow$ (Base$_{\rm win}$) [N.8, using the proved N.5, N.6′].
(A) $\Leftarrow$ (G$_{\rm win}$) + (Atom$_{\rm win}$) [N.10], and N.11 proves one half of (Atom$_{\rm win}$) (one side of every atom; both sides for
small blocks). **§7 replaces the first chain: (B) holds unconditionally** (Theorem N.12 with N.6′).

## 7. (B) without microscopic gap laws: regularity of the continuum equilibrium (N.12)

This section makes (Base$_{\rm win}$) unnecessary for (B). Within a run of unit cells, merging only stretches the configuration
(Theorem N.6′), so the unit particles of $q^{\mathcal P_n}$ are *more spread out* than those of the base configuration, which follows
the continuum equilibrium $\mu_{\rm eq}$ of Lemma N.8a; and $\mu_{\rm eq}$ has a smooth density. Only macroscopic information is needed.

*Cited (standard): elliptic regularity.* If $a\in S^m_{1,0}(\mathbb R\times\mathbb R)$ is elliptic ($|a(x,\xi)|\ge c|\xi|^m$ for $|\xi|\ge R$), $u\in\mathcal E'(\mathbb R)$,
and $\mathrm{Op}(a)u\in C^\infty(I)$ for an open interval $I$, then $u\in C^\infty(I)$ (microlocal elliptic regularity,
$\mathrm{WF}(u)\subset\mathrm{WF}(\mathrm{Op}(a)u)\cup\mathrm{Char}(a)$; e.g. Hörmander, *The Analysis of Linear Partial Differential Operators III*, §18.1).

**Lemma N.12a (the continuum window equilibrium) [proved; uses the cited elliptic regularity].** Let $\mu_{\rm eq}$ be the minimizer of
Lemma N.8a and $P=V*\mu_{\rm eq}+U$ on $[a,b]$. Then:
(i) $P\ge\lambda$ on $[a,b]$ and $P=\lambda$ on $\operatorname{supp}\mu_{\rm eq}$, where $\lambda=m_\Omega^{-1}\int P\,d\mu_{\rm eq}$;
(ii) $\operatorname{supp}\mu_{\rm eq}=[\alpha,\alpha']$ with $a\le\alpha<\alpha'\le b$; the quantile function $Q_{\rm eq}$ is continuous and strictly increasing on
$(0,m_\Omega)$, with values in $(\alpha,\alpha')$;
(iii) $\mu_{\rm eq}=f_{\rm eq}\,dx$ with $f_{\rm eq}\in C^\infty(\alpha,\alpha')$; in particular $f_{\rm eq}$ is bounded on compact subsets of $(\alpha,\alpha')$.

*Proof.* (i) For $x\in[a,b]$ and $s\in[0,1]$, $\mathcal E((1-s)\mu_{\rm eq}+s\,m_\Omega\delta_x)$ is a quadratic polynomial in $s$ (finite, $V(0)=0$) with
derivative $m_\Omega P(x)-\int P\,d\mu_{\rm eq}$ at $s=0$, which is $\ge0$ by minimality. So $P\ge\lambda$, and $\int(P-\lambda)\,d\mu_{\rm eq}=0$ gives $P=\lambda$
$\mu_{\rm eq}$-a.e., hence on the support, since $P$ is continuous ($V$, $U$ continuous and bounded on the relevant ranges).
(ii) If $(\alpha_1,\alpha_2)$ were a bounded gap of the support with $\alpha_1,\alpha_2\in\operatorname{supp}\mu_{\rm eq}$, then on $[\alpha_1,\alpha_2]$ every
$x\mapsto V(x-y)$, $y\in\operatorname{supp}\mu_{\rm eq}$, is convex ($x-y$ keeps its sign and $V$ is convex on each half-line), and $U$ is strictly convex
(N.0(b)); so $P$ is strictly convex on $[\alpha_1,\alpha_2]$ and $P<\max(P(\alpha_1),P(\alpha_2))=\lambda$ inside, contradicting (i). So the support is an
interval $[\alpha,\alpha']$, non-degenerate as $\mu_{\rm eq}$ has no atoms (N.8a). A distribution function without atoms that is strictly
increasing on $[\alpha,\alpha']$ has a continuous, strictly increasing quantile function, and $Q_{\rm eq}(u)\in\{\alpha,\alpha'\}$ would give an atom.
(iii) $V\in W^{1,1}_{\rm loc}$ with $V'=-k$, so $P'=-k*\mu_{\rm eq}+U'$ in $\mathcal D'(a,b)$, and $P=\lambda$ on $(\alpha,\alpha')$ gives $k*\mu_{\rm eq}=c-W^\Omega$ on
$(\alpha,\alpha')$. $W^\Omega\in C^\infty(a,b)$: for $t\in[a+\delta,b-\delta]$ and $\tau\notin(a,b]$ one has $|t-\tau|\ge\max(\delta,|\tau|-R')$ with $R'=|a|+|b|$, so
$|\partial_t^jk(t-\tau)|\le C_j\max(\delta,|\tau|-R')^{-\beta-j}$, which for $j\ge1$ is $\nu$-integrable over $\tau\notin(a,b]$ (restricted growth); so one may
differentiate under the integral (the case $j=0$ is N.0(b)). Next,
$\hat k(\xi)=-2i\,\Gamma(1-\beta)\cos(\pi\beta/2)\,\operatorname{sign}(\xi)|\xi|^{\beta-1}$, with nonzero constant. Take $\theta\in C_c^\infty$, $\theta=1$ near $0$. Then
$(\theta\hat k\,\hat\mu_{\rm eq})^\vee$ is smooth ($\theta\hat k\in L^1$ has compact support), and $a=(1-\theta)\hat k\in S^{\beta-1}_{1,0}$ is elliptic. So
$\mathrm{Op}(a)\mu_{\rm eq}=k*\mu_{\rm eq}-(\theta\hat k\hat\mu_{\rm eq})^\vee\in C^\infty(\alpha,\alpha')$ and, by elliptic regularity, $\mu_{\rm eq}\in C^\infty(\alpha,\alpha')$. With no
atoms at $\alpha,\alpha'$, $\mu_{\rm eq}=f_{\rm eq}dx$. $\square$

**Theorem N.12 (local density bound for $\nu_{\rm na}$) [proved; uses N.6′].** In the setting of §6 (a good window $\Omega$, $a'<b'$ and $\delta>0$ with
$u_1=F(a'-\delta)>0$ and $u_2=F(b'+\delta)<m_\Omega$), let $\mathcal U=[u_1/4,(u_2+3m_\Omega)/4]$, $K_{\rm eq}=Q_{\rm eq}(\mathcal U)$ (a compact subset of $(\alpha,\alpha')$), and
$C_*=\max_{K_{\rm eq}}f_{\rm eq}$. Choose the standard partitions with $m_n$ also so small that $\varepsilon(2m_n)\le n^{-2}$ (Step 1). Then
$\nu_{\rm na}\le C_*\,m_1$ on $(a',b')$.

*Proof.* *Step 1 (uniform base approximation).* For $h>0$ let $\varepsilon(h)=\sup\sup_{u\in\mathcal U}|R_{q^{\mathcal P}}(u)-Q_{\rm eq}(u)|$, the outer supremum over
all partitions $\mathcal P$ of $(0,m_\Omega)$ with all cells of length $\le h$. Then $\varepsilon(h)\to0$. Otherwise there are $\delta_0>0$ and partitions
with mesh $\to0$ and $\sup_{\mathcal U}|R_k-Q_{\rm eq}|\ge\delta_0$. By N.8a a subsequence has $R_k\to Q_{\rm eq}$ a.e. Nondecreasing functions converging a.e.
to a continuous limit converge uniformly on compact subintervals: pick convergence points $v_0<\dots<v_M$ around $\mathcal U$ with
oscillation of $Q_{\rm eq}$ $<\eta$ on each $[v_{i-1},v_i]$, and bound $R_k(u)$ for $u\in[v_{i-1},v_i]$ by $R_k(v_{i-1})$ and $R_k(v_i)$. This is a
contradiction.
*Step 2 (runs stretch).* As in the proof of N.8, now with Theorem N.6′ (no (NW) needed): for unit cells $i<i'$ of $\mathcal P_n$ in the same
run (no atom cell between them), $q^n_{i'}-q^n_i\ge q^{0,n}_{i'}-q^{0,n}_i$, where $q^n=q^{\mathcal P_n}$ and $q^{0,n}=q^{\mathcal P^0_n}$.
*Step 3 (counting).* Let $G\subset(a',b')$ be a union of $r$ disjoint open intervals. As in the proof of N.8, for large $n$ every unit
particle of $q^n$ in $(a',b')$ has its cell inside $\mathcal U$. Fix a run $\mathcal R$ and a component $J$ of $G$. The unit particles of $\mathcal R$
in $J$ are consecutive cells $i_1<\dots<i_k$ of $\mathcal R$ whose union is a quantile interval $[s,s']\subset\mathcal U$. Since
$q^{0,n}_i=R_{q^{0,n}}(u)$ for $u\in I_i$, Step 1 and the continuity of $Q_{\rm eq}$ give $q^{0,n}_{i_k}\ge Q_{\rm eq}(s')-\varepsilon_n$ and
$q^{0,n}_{i_1}\le Q_{\rm eq}(s)+\varepsilon_n$ ($\varepsilon_n=\varepsilon(2m_n)$). With Step 2:
$$Q_{\rm eq}(s')-Q_{\rm eq}(s)\le q^n_{i_k}-q^n_{i_1}+2\varepsilon_n .$$
The mass of these cells is $s'-s=\mu_{\rm eq}([Q_{\rm eq}(s),Q_{\rm eq}(s')])$ (N.12a(ii)). The intervals $[Q_{\rm eq}(s),Q_{\rm eq}(s')]$ belonging to
different pairs $(\mathcal R,J)$ have disjoint interiors (disjoint quantile ranges) and lie in $K_{\rm eq}$. The hulls $[q^n_{i_1},q^n_{i_k}]$ are
disjoint subsets of $G$. There are at most $(n+1)r$ pairs (at most $n+1$ runs). Hence the unit part $\mu^u_n$ of $\mu_n$ satisfies
$$\mu^u_n(G)\le\mu_{\rm eq}(E_n)\le C_*|E_n|,\qquad |E_n|\le|G|+2(n+1)r\,\varepsilon_n\le|G|+2r(n+1)n^{-2}.$$
*Step 4 (limit).* $\mu^u_n\to\nu_{\rm na}|_\Omega$ weakly (proof of N.7) and $G$ is open, so $\nu_{\rm na}(G)\le\liminf\mu^u_n(G)\le C_*|G|$. Every open subset of
$(a',b')$ is an increasing union of such $G$, and outer regularity of $m_1$ gives $\nu_{\rm na}\le C_*m_1$ on $(a',b')$. $\square$

**Corollary N.12′ (answer to (B)) [proved; single pass].** Every $k$-reflectionless $\nu$ (not a single atom) has $\nu_{\rm na}\ll m_1$, with
locally bounded density near every point that $\nu$ charges on both sides. So **(B) has a negative answer**: no $k$-reflectionless
measure has a nonzero singular continuous part. (Covering argument of N.9, with N.12 in place of N.8 and N.7; a single atom has
$\nu_{\rm na}=0$.)

**Corollary N.12″ ((A) reduced to atoms) [proved].** Let $x$ be a two-sided point of $\operatorname{supp}\nu$. Then (H1) holds near $x$ iff
$\sum_{j\ne l:\,p_j,p_l\in I}w_jw_l|p_j-p_l|^{-\beta}<\infty$ for some open interval $I\ni x$. Indeed, with $\nu_{\rm na}\le Cm_1$ on $I$, the non-atomic–non-atomic part
of $\iint_{I^2}|t-\tau|^{-\beta}d\nu\,d\nu$ is $\le C^2\iint_{I^2}|t-\tau|^{-\beta}dt\,d\tau$, and the mixed part is $\le2C\,\nu(I)\sup_p\int_I|p-\tau|^{-\beta}d\tau$; both are finite.

*Remarks (N.12).* (1) N.12 supersedes N.7–N.9 for (B): neither (Base$_{\rm win}$), (G$_{\rm win}$) nor (NW) is needed. They remain relevant for
(A) through PLG (N.10). (2) The density bound $C_*$ is that of the continuum equilibrium in the frozen exterior field, not of $\nu$; the
proof shows that inserting atoms can only *dilute* the non-atomic part. (3) The run-stretching argument gives nothing for atom–atom
distances: between two atoms it bounds their distance below by the non-atomic mass between them, which may vanish. This is why
(A) needs atom information (N.12″, N.11).

## 8. Routes tried and not completed

* **Confinement heuristic** [failed]: "a frozen exterior confines the cloud, so merging may shrink other gaps." Refuted
  numerically (`exp_merge.py`) and then by Theorem N.5; it was the starting worry of this pass.
* **Route 3, periodic approximation** [failed in this pass]. Plan: approximate $\nu$ by periodic $k$-reflectionless $\nu_L$ (period
  $L\to\infty$), apply constructor_L/M (gap laws, (H1)) with uniform constants, pass to the limit. Obstructions: (a) there is no
  construction of periodic reflectionless approximants of a given $\nu$ — the window minimizers of §3 are not reflectionless on the
  line; (b) the constants of L.10 depend on the weights relative to the period mass, which degenerate; (c) even if
  $\nu_L\to\nu'$ with $\nu'$ reflectionless, nothing identifies $\nu'=\nu$: reflectionless measures are not determined by local data
  (dilations $\nu(\lambda\,\cdot)$ are reflectionless, and no uniqueness for a prescribed restriction to a window is known).
  The window method of §§2–6 replaces this route: it localizes the variational structure directly.
* **Straddle bounds alone** [proved: they cannot give (B)]. N.1′(iii) bounds $X_\Omega$ everywhere, and N.4 extracts
  $\nu((p-r,p])\,\nu((p,p+r))\lesssim r^\beta$. Upper bounds of this type cannot exclude singular parts of dimension $s\in(\beta/2,1)$: if
  $\nu(I(x,r))\le Cr^s$ for all $x$ and $r\le1$, then pairs straddling $p$ with $x-y<2^{-j}$ lie in $I(p,2^{-j})^2$, so
  $X(p)\le\sum_{j\ge0}C^2 2^{-2js}2^{(j+1)\beta}+O(1)<\infty$ uniformly in $p$; a self-similar Cantor measure of dimension $s$ is an
  example. So $\beta/2$ is the limit of the method of N.4, and (B) needs the finer structure of §§5–7.
* **Approaches to (Base$_{\rm win}$)** [open; after N.12 needed only for (A) via PLG]. (i) *Discrete Harnack.* Subtracting the KKT equations of interior particles $i,i+1$:
  $(c_i+c_{i+1})\gamma_i^{-\beta}=\sum_{l\ne i,i+1}c_l[k(q_i-q_l)-k(q_{i+1}-q_l)]+W^\Omega(q_i)-W^\Omega(q_{i+1})$, all terms on the right positive and
  $\le\gamma_iS_i$, $S_i=\beta\sum_{l<i}c_l(q_i-q_l)^{-1-\beta}+\beta\sum_{l>i+1}c_l(q_l-q_{i+1})^{-1-\beta}+\max|(W^\Omega)'|$. So
  $\gamma_i^{1+\beta}\ge(c_i+c_{i+1})/S_i$ [proved]: a gap is not much smaller than the nearby gaps; this excludes isolated short gaps
  but not a cluster of comparable short gaps. (ii) *Discrete straddle identity.* The KKT equations are the identity (2.1) for
  $\mu=\sum c_i\delta_{q_i}$, so $c_ic_{i+1}\gamma_i^{-\beta}\le X^\mu(p)=Z^\mu(p)\le C_\Omega m_\Omega$ for $p\in(q_i,q_{i+1})$ [proved]; this gives only
  $\gamma_i\gtrsim m^{2/\beta}$, the discrete form of N.4. (iii) *Sandwich barriers* for N.3(b)/N.11b would need positions to precision
  $o(m)$, i.e. a microscopic rigidity statement, which is (Base$_{\rm win}$) itself. What is missing is a no-clustering estimate at the
  interparticle scale for ground states of $N$ nearly equal charges with pair potential $-|z|^{1-\beta}$ (convex on ordered
  configurations) in a smooth convex confinement.
* **Removing (NW)** [done: Theorem N.6′]. The problem was control of the merging path across the closed set of times at which
  particles reach or leave the walls. N.6′ proves that the path is locally Lipschitz, so the a.e. sign from N.5 / N.5′ integrates.
  Wall contact is not tested numerically: the solver of `window_eq.py` keeps particles off the walls.
  *Alternative (superseded, not carried out):* avoid wall contact by choosing the walls well. Near a point of $A''$ there are gaps of
  $\operatorname{supp}\nu$ on both sides (Lemma Asecond †). Put $a$ in such a gap, left of the point where the full field $W_\nu$ equals $c$, so that $W_\nu(a)>c$:
  the field pushes into the window. Then show that for large $n$ no particle of the path reaches $a$: the total force on a
  cluster of particles near $a$ equals the external force on it, because the internal forces cancel. The difficulty is to
  control the interaction across the edge of the cluster. Soft walls (a convex extension of $U$ beyond $[a,b]$) keep N.1 valid,
  but they destroy the charge form $w_\sigma=\int\psi(q_\sigma-x)\,d\lambda(x)$ on which N.5a relies.

## 9. Numerics and code (all in `code_N/`, outputs $<1$ MB) [numerical]

| script | output | content |
|---|---|---|
| `window_eq.py` | — | exterior field from atoms/Lebesgue pieces; window energy, forces, Newton solver with ordered line search |
| `exp_merge.py` | stdout | units in a Lebesgue exterior: merging blocks of 2–60 never shrinks other gaps (ratios $1.000$–$1.78$); random weights |
| `exp_L9win.py` | `exp_L9win.txt`, `.log` | 153 random merges, $\beta\in\{0.2,0.5,0.8,0.95\}$, residuals $<10^{-11}$: min relative change of other gaps $+7\cdot10^{-13}$; base test $N=50$–$800$: $\min(\text{gap})\cdot N\in[0.39,0.48]$ |
| `exp_adversarial.py` | `exp_adversarial.txt` | heavy pair, light particles, strong wall atoms, one-sided exteriors: light gaps grow $3\%$–$19\%$ |
| `exp_eta.py` | `exp_eta.txt` | 15 998 random (non-equilibrium) configurations: no violation of N.5; $\min(\eta_N,-\eta_1)=2.4\cdot10^{-11}>0$ |
| `check_lineL2.py` | `check_lineL2.txt` | N.11a on a grid of $\beta$ and $t\in[10^{-12},10^4]$: relative margin $\ge0$ |
| `exp_atom.py` | `exp_atom.txt` | N.11: 148 random block merges, no violation; merged atom always central; both atom gaps $\ge1.47\,\kappa_\beta p\ell$ |
| `exp_eta_wall.py` | `exp_eta_wall.txt` | N.5′: 11 850 random configurations (pair member at $a$, optionally particle $N$ at $b$; weights over 5 decades; gaps down to $10^{-6}$; $\beta\in\{0.2,0.5,0.8,0.95\}$): no violation of $1>\eta_3>\dots>0$; smallest consecutive decrease $6\cdot10^{-18}$, at rounding level (nearly coincident particles) |

## 10. Status of cited results

| result | used in | status |
|---|---|---|
| Proposition WI (prop:WI), windows with endpoints of finite upper density | N.1′, N.1, everything after | verified (Remark blindroutes (b)) |
| Proposition WI, general windows | not used | † |
| Theorem F (thm:F) | N.0(b) | verified |
| Lemma PLG, Lemma PLGlimit, Lemma discreteapprox | N.10 (local versions of the proofs), N.3 (model) | verified |
| Proposition straddle (prop:straddle) | compared in Remark (2) after N.1′, not used | † |
| Lemma Asecond, Corollary structureH1free, Remark straddlebounds | compared in §4 remarks, not used | † |
| constructor_M, Theorem M (M.1, §5.4–5.5) | model for N.1–N.3 | verified by two passes, not in the paper |
| constructor_L, L.H, L.3, L.9, L.10 | models for N.5, N.6, N.11 (all reproved here) | single pass; not used as inputs |
| Lebesgue–Besicovitch differentiation; Schoenberg (conditional positive definiteness of $-\lvert z\rvert^\alpha$, $0<\alpha<2$); Helly | N.0, N.8a, N.3 | standard |
| Microlocal elliptic regularity for elliptic symbols in $S^m_{1,0}$ (hypotheses stated in §7) | N.12a(iii) | standard |
| Mattila, Thm 6.9 (density theorem) | N.4(iv) | standard |
| Rademacher (one variable): a Lipschitz $g:[t_0,t_1]\to\mathbb R$ is absolutely continuous, differentiable a.e., and $g(t_1)-g(t_0)=\int g'$ | N.6′ | standard |
