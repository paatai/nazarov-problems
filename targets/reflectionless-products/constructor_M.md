# Constructor M (thirteenth pass) — reflectionless-products (N060): structure of ALL periodic reflectionless measures

Curated by Paata Ivanisvili

Thirteenth pass, 2026-12-11. Version 4, final (09:36 UTC). Everything in this file is UNAUDITED (single pass).
Tags: **[proved]**, **[conditional on X]**, **[numerical]**, **[failed]**, **[not attempted]**. Constants are not chased.
Citations are to `paper/reflectionless-products/main.tex` (version 10) by label; status: *verified* (no marker),
† (`\onepass`, one check only), ‡ (`\newinpaper`, neither check).

## 0. Summary

**Theorem M [proved; single pass].** Let $\nu\ne0$ be $1$-periodic, locally finite and $k$-reflectionless, $M=\nu([0,1))$,
$\kappa_\beta=(1-\beta)^{1/\beta}$.
* (i) $\mathcal I_\nu(T)\ge\mathcal I_\nu(\mathrm{id})$ for every $T\in\mathcal T$ (reference measure $\nu_\star=\nu$): the converse of Proposition minrefl
  (M.1). So a periodic $\nu\ne0$ is $k$-reflectionless iff $\mathrm{id}$ minimizes $\mathcal I_\nu$ (M.2), and the minimizers of $\mathcal I_\nu$ are exactly the
  $T$ with $T-\mathrm{id}$ constant $\nu$-a.e. (M.3).
* (ii) $\nu$ is the vague limit of discrete $1$-periodic $k$-reflectionless configurations with mass $\le M$ per period, which contain the first
  $n$ atoms of $\nu$ with their exact weights (M.4).
* (iii) $\nu$ satisfies PLG$(2M/\kappa_\beta^2)$, hence (H1), and $\nu_{\rm na}\le(2M/\kappa_\beta^2)m_1$ (M.5): the non-atomic part is absolutely
  continuous with bounded density, never singular.
* (iv) every atom $a$: $\nu((a-g,a+g)\setminus\{a\})=0$, $g=\kappa_\beta^2\nu(\{a\})/M$ (M.6), the continuum gap law of Remark gaplawopen;
  more generally (M.6′) $t'-t\ge\kappa_\beta^2(\nu(\{t\})+\nu(\{t'\})+2\nu((t,t')))/M$ for $t<t'<t+1$ in $\operatorname{supp}\nu$, which also gives
  PLG and $\nu_{\rm na}\le\frac M{2\kappa_\beta^2}m_1$.
* (v) general periods by dilation (5.1); products in $\mathbb R^d$ invariant under a hyperplane and one transversal translation are
  weighted hyperplanes plus a bounded density, each weighted hyperplane isolated by a slab of width $\propto$ its weight (5.2);
  (H1-loc) holds and the singular question is answered negatively for all periodic $k$-reflectionless measures (5.3).

**Mechanism of (i).** Along $T_s=\mathrm{id}+s(T_1-\mathrm{id})$ the energy is convex (pairwise differences stay in $[0,1]$, where $\mathcal V$ is
convex). Its right derivative at $s=0$ is $\frac12\bigl(\mathcal E_\nu-A\bigr)$, where $A=\int X\,d\mu_c+\sum_p[j^-(p)X^-(p)+j^+(p)X^+(p)]$ integrates the
straddle function of $\nu$ against the Stieltjes measure of $T_1$ (total mass $1$), with one-sided straddle functions at the jumps. The
everywhere bounds $X,X^\pm\le\mathcal E_\nu$ (M.0) give $A\le\mathcal E_\nu$. Then (ii)–(iv) follow from Lemma discreteapprox applied to $\nu_\star=\nu$,
the uniqueness M.3 (the limit minimizer is the identity up to a translation, exactly at the atoms), Corollary DG and Lemma PLGlimit.

**Gaps found:** none in the sketch of the brief; the two † inputs (Remark straddlebounds(a), Lemma unique) are re-proved (M.0, M.3).
The only subtle point, whether the images $T_n(p_j)$ converge to the atom $p_j$ itself, is settled by M.3 (§4).
**Not attempted:** non-periodic counterexample to (H1-loc). Extension 5.4 (limits of periodic measures with bounded mean density)
is proved as an implication only.

## 1. Part (i): the identity minimizes the energy [proved]

Notation of §15–16 of the paper: $\mathcal T$, $\mathcal V$, $\Phi_1$, $\mathcal I=\mathcal I_\nu$ with $\nu_\star=\nu$, $\mathbb T=\mathbb R/\mathbb Z$,
$|z|_{\mathbb Z}=\operatorname{dist}(z,\mathbb Z)$. For $u,v\in\mathbb T$ with $0<|u-v|_{\mathbb Z}<\frac12$, $\Lambda(u,v)=(l,r)$ is the open short arc,
written with lifts $l<r$, $r-l=|u-v|_{\mathbb Z}$ ($\{l,r\}\equiv\{u,v\}$ mod 1); $\Lambda^+=[l,r)$, $\Lambda^-=(l,r]$; $\Lambda=\emptyset$ if
$|u-v|_{\mathbb Z}\in\{0,\frac12\}$ (there $\Phi_1(u-v)=0$). $X=X_\nu$ (eq:straddleX), $X^\pm$ the same with $\Lambda^\pm$,
$\mathcal W=\mathcal E_\nu=\iint|\Phi_1(u-v)||u-v|_{\mathbb Z}\,d\nu\,d\nu\le(2+C_0)M^2$, and $\int_{\mathbb T}X=\mathcal W$ (Tonelli; paper, after eq:straddleX).

**Lemma M.0 (= K.2(a), Remark straddlebounds(a) †; re-proved) [proved].** If $\nu$ is $1$-periodic and $k$-reflectionless, then
$X\le\mathcal W$, $X^+\le\mathcal W$ and $X^-\le\mathcal W$ everywhere on $\mathbb T$.

*Proof.* By Proposition straddlechar (verified), (a)$\Rightarrow$(c): $X=\mathcal W$ Lebesgue-a.e.; so $Z=\{X=\mathcal W\}$ is dense
in $\mathbb T$. For fixed $(u,v)$, $p\mapsto\mathbf 1_{\Lambda(u,v)}(p)$ is lower semicontinuous ($\Lambda$ open). If $p_k\to p$, Fatou's lemma
on $(\mathbb T^2,|\Phi_1(u-v)|\,\nu\otimes\nu)$ gives $X(p)\le\liminf X(p_k)$. Take $p_k\in Z$: $X(p)\le\mathcal W$. If $p_k\downarrow p$ ($p_k=p+\varepsilon_k$,
$\varepsilon_k\downarrow0$) then $\mathbf 1[p\in[l,r)]\le\liminf_k\mathbf 1[p_k\in(l,r)]$ (if $l\le p<r$ then $l<p_k<r$ for large $k$; arcs have length
$<\frac12$, so there is no wrap-around), hence $X^+(p)\le\liminf X(p_k)\le\mathcal W$ by Fatou (take $p_k\in Z$). Symmetrically,
$p_k\uparrow p$ gives $X^-(p)\le\mathcal W$. $\square$

**Proposition M.1 (part (i)) [proved].** Let $\nu\ne0$ be $1$-periodic and $k$-reflectionless. Then for every $T_1\in\mathcal T$,
$\mathcal I(T_1)\ge\mathcal I(\mathrm{id})$. (No minimizer is needed.)

*Proof.* *Step 1 (convexity along the segment).* Let $H=T_1-\mathrm{id}$; $H(x+1)=H(x)$ and $H$ is bounded. For $s\in[0,1]$,
$T_s=\mathrm{id}+sH=(1-s)\mathrm{id}+sT_1\in\mathcal T$. For $x,y\in[0,1)$ with $y\le x$ put $z_0=x-y\in[0,1)$ and
$z_1=T_1(x)-T_1(y)\in[0,1]$ (as $T_1(y)\le T_1(x)\le T_1(y+1)=T_1(y)+1$, since $x<y+1$). Then $T_s(x)-T_s(y)=z_0+s(z_1-z_0)\in[0,1]$, and
$f_{xy}(s)=\mathcal V(z_0+s(z_1-z_0))$ is convex on $[0,1]$ because $\mathcal V$ is convex on $[0,1]$ (Lemma potential, verified). For $x<y$
put $f_{xy}=f_{yx}$; then $f_{xy}(s)=\mathcal V(T_s(x)-T_s(y))$ for all $(x,y)\in[0,1)^2$ ($\mathcal V$ even). So $e(s)=\mathcal I(T_s)=\frac12\iint f_{xy}(s)\,d\nu\,d\nu$
is convex and finite on $[0,1]$, and $e(1)-e(0)\ge\frac{e(s)-e(0)}s$ for $s\in(0,1]$.

*Step 2 (first variation).* For each pair, $q_{xy}(s)=(f_{xy}(s)-f_{xy}(0))/s$ is nondecreasing in $s\in(0,1]$ (convexity), and
$q_{xy}(s)\le q_{xy}(1)\le2\|\mathcal V\|_\infty$. By monotone convergence (applied to $q_{xy}(1)-q_{xy}(s)\uparrow$, on the finite measure space
$([0,1)^2,\nu\otimes\nu)$), $D^+:=\lim_{s\downarrow0}\frac{e(s)-e(0)}s=\frac12\iint f'_{xy}(0+)\,d\nu\,d\nu\in[-\infty,\infty)$. If $x=y$, $f_{xy}$ is constant.
If $x>y$, then $z_0\in(0,1)$, where $\mathcal V$ is $C^1$ with $\mathcal V'=-\Phi_1$ (Lemma potential), so
$f'_{xy}(0)=-\Phi_1(x-y)(H(x)-H(y))$; for $x<y$ the same formula holds ($f_{xy}=f_{yx}$, $\Phi_1$ odd). Hence
$$D^+=-\tfrac12\iint_{[0,1)^2}F\,d\nu\,d\nu,\qquad F(x,y)=\Phi_1(x-y)\bigl(H(x)-H(y)\bigr),$$
where $F$ is $1$-periodic in each variable, so it is a function on $\mathbb T^2$, and $-F\le q_{xy}(1)$ is bounded above.

*Step 3 (short-arc form).* Let $(u,v)\in\mathbb T^2$, $z=(u-v)\bmod1$. If $z\in(0,\frac12)$: $\Phi_1(z)>0$ (Lemma periodic(iii)), the short
arc runs from $l=\tilde v$ to $r=\tilde v+z\equiv u$, and $H(u)-H(v)=H(r)-H(l)=[T_1(r)-T_1(l)]-z$. If $z\in(\frac12,1)$: $\Phi_1(z)<0$, the
short arc runs from $l=\tilde u$ to $r=\tilde u+1-z\equiv v$, and $H(u)-H(v)=H(l)-H(r)=-([T_1(r)-T_1(l)]-(1-z))$. In both cases
$$F(u,v)=|\Phi_1(u-v)|\bigl(\Delta(u,v)-|u-v|_{\mathbb Z}\bigr),\qquad \Delta(u,v)=T_1(r)-T_1(l)\ge0,$$
and $F=0$ if $z\in\{0,\frac12\}$ ($\Delta:=0$ there). $\Delta$ does not depend on the choice of lifts ($T_1(x+j)=T_1(x)+j$) and is Borel.
Let $A=\iint|\Phi_1(u-v)|\Delta(u,v)\,d\nu\,d\nu\in[0,\infty]$. Since $|\Phi_1(z)||z|_{\mathbb Z}\le2+C_0$, once $A<\infty$ is known,
$F\in L^1(\nu\otimes\nu)$ and $\iint F=A-\mathcal W$.

*Step 4 ($A\le\mathcal W$).* Let $\mu$ be the Lebesgue–Stieltjes measure of $T_1$: $\mu((a,b))=T_1(b-)-T_1(a+)$, $\mu(\{p\})=T_1(p+)-T_1(p-)$. It
is $1$-periodic with $\mu((a,a+1])=T_1((a+1)+)-T_1(a+)=1$, so it induces a probability measure on $\mathbb T$; write $\mu=\mu_c+\sum_p\mu(\{p\})\delta_p$
(countably many atoms per period) and $j^-(p)=T_1(p)-T_1(p-)$, $j^+(p)=T_1(p+)-T_1(p)$, so $\mu(\{p\})=j^-(p)+j^+(p)$. For $l<r$,
$$T_1(r)-T_1(l)=\mu((l,r))+j^-(r)+j^+(l).$$
By Tonelli (the set $\{(u,v,p):p\in\Lambda(u,v)\}$ is Borel, paper after eq:straddleX; $\mu(\Lambda(u,v))$ on $\mathbb T$ equals $\mu((l,r))$
on $\mathbb R$ since $r-l<\frac12$),
$$A=\int_{\mathbb T}X\,d\mu+\sum_p\bigl[j^-(p)Y_r(p)+j^+(p)Y_l(p)\bigr],\quad Y_r(p)=\iint|\Phi_1(u-v)|\mathbf 1[r(u,v)=p],\ \ Y_l(p)=\iint|\Phi_1(u-v)|\mathbf 1[l(u,v)=p],$$
the sum over the atoms $p\in\mathbb T$ of $\mu$. Now $X^-(p)=X(p)+Y_r(p)$ and $X^+(p)=X(p)+Y_l(p)$ (definitions of $\Lambda^\pm$). Splitting
$\int X\,d\mu=\int X\,d\mu_c+\sum_pX(p)\mu(\{p\})$,
$$A=\int_{\mathbb T}X\,d\mu_c+\sum_p\bigl[j^-(p)X^-(p)+j^+(p)X^+(p)\bigr]\le\mathcal W\Bigl(\mu_c(\mathbb T)+\sum_p\mu(\{p\})\Bigr)=\mathcal W,$$
by Lemma M.0 (all terms are nonnegative).

*Step 5.* By Steps 3–4, $\iint F=A-\mathcal W\le0$, so $D^+=-\frac12\iint F\ge0$, and by Step 1, $\mathcal I(T_1)-\mathcal I(\mathrm{id})=e(1)-e(0)\ge D^+\ge0$. $\square$

**Corollary M.2 [proved].** A $1$-periodic locally finite Borel measure $\nu\ne0$ is $k$-reflectionless if and only if $\mathrm{id}$
minimizes $\mathcal I_\nu$ over $\mathcal T$. (⇐: Proposition minrefl, verified, with $\nu_\star=\nu$, $T=\mathrm{id}$. ⇒: M.1.) Consequently the
$1$-periodic $k$-reflectionless measures are exactly the measures $T_\#\nu_\star$, $\nu_\star$ $1$-periodic, $T$ a minimizer of $\mathcal I_{\nu_\star}$:
the class of Theorem ND without (★) is all of them. (Remark notmin †, which exhibits a reflectionless $T_\#\nu_\star$ with $T$ not a
minimizer, is consistent with this: there the reference measure is not the image measure.)

*Sanity check.* For $\nu=m_1$ every probability measure on $\mathbb T$ is $T_\#m_1$ for a quantile function $T\in\mathcal T$, and M.1 says that
the Lebesgue measure minimizes $\frac12\iint\mathcal V(u-v)\,d\sigma\,d\sigma$ among probability measures $\sigma$ on $\mathbb T$. This is the classical
positive-definiteness statement: $\mathcal V$ is, up to a constant, the periodization of $-|z|^{1-\beta}/(1-\beta)$, whose Fourier coefficients
at $k\ne0$ are positive. For discrete $\nu$ with finitely many atoms per period, M.1 is the statement that the equilibrium minimizes the
convex energy $E_n$ (proof of Theorem discreteunique †, or Lemma equilibria and Corollary uniqueness, verified, plus convexity).

## 2. Part (ii): uniqueness up to translation and discrete approximation

**Lemma M.3 (= Lemma unique †, re-proved with the Fubini step) [proved].** Let $\nu_\star\ne0$ be $1$-periodic and locally finite.
If $T_0,T_1\in\mathcal T$ minimize $\mathcal I_{\nu_\star}$, then there is $c\in\mathbb R$ with $T_1-T_0=c$ $\nu_\star$-a.e.; hence
$(T_1)_\#\nu_\star=(T_0+c)_\#\nu_\star$ is the translate of $(T_0)_\#\nu_\star$ by $c$. In particular, if $\nu$ is $1$-periodic and
$k$-reflectionless, the minimizers of $\mathcal I_\nu$ are exactly the $T\in\mathcal T$ with $T-\mathrm{id}$ constant $\nu$-a.e. (by M.1 and
$\mathcal I(\mathrm{id}+c)=\mathcal I(\mathrm{id})$, Lemma rearr, verified).

*Proof.* $T_{1/2}=\frac12(T_0+T_1)\in\mathcal T$. For $x,y\in[0,1)$, $y\le x$, put $a=T_0(x)-T_0(y)$, $b=T_1(x)-T_1(y)$; $a,b\in[0,1]$ (Step 1
of M.1). $\mathcal V$ is strictly convex on $[0,1]$ (Lemma potential, verified: $\mathcal V''=-\Phi_1'>0$ on $(0,1)$ and continuity; equality at
a midpoint of a convex function forces it to be affine on the segment, impossible on a nondegenerate subinterval of $(0,1)$).
So $\delta(x,y)=\frac12(\mathcal V(a)+\mathcal V(b))-\mathcal V(\frac{a+b}2)\ge0$, with equality iff $a=b$; for $x<y$ put $\delta(x,y)=\delta(y,x)$ (evenness:
this is the same expression with the differences reversed). Then $\frac12(\mathcal I(T_0)+\mathcal I(T_1))-\mathcal I(T_{1/2})=\frac12\iint\delta\,d\nu_\star\,d\nu_\star$,
which is $\ge0$, and $\le0$ because $T_{1/2}\in\mathcal T$ and $\mathcal I(T_0)=\mathcal I(T_1)=\min\mathcal I$. So $\delta=0$ $\nu_\star\otimes\nu_\star$-a.e. on
$[0,1)^2$, i.e. with $D=T_1-T_0$ ($1$-periodic), $D(x)=D(y)$ for $\nu_\star\otimes\nu_\star$-a.e. $(x,y)$. By Fubini, for $\nu_\star$-a.e. $y$ the
equality holds for $\nu_\star$-a.e. $x$; fix such a $y_0$ ($\nu_\star([0,1))>0$) and $c=D(y_0)$. Then $D=c$ $\nu_\star$-a.e. on $[0,1)$, hence on
$\mathbb R$ by periodicity, and $(T_1)_\#\nu_\star=(T_0+c)_\#\nu_\star$. $\square$

**Setting (discretization of $\nu_\star=\nu$; as in Theorem LG(a), verified, whose construction does not use (★)).** Let $\nu\ne0$ be
$1$-periodic and $k$-reflectionless, $\nu=\sum_{p\in P}w_p\delta_p+\mu$ with $\mu=\nu_{\rm na}$, $P$ the set of atoms ($P+1=P$, countable). Enumerate
the atoms in $[0,1)$ as $p_1,p_2,\dots$ (finite, countable or empty list), $P_n=\{p_j:j\le n\}+\mathbb Z$, and
$\mu_n=\sum_{i<2^n}\mu(I_{n,i})\sum_{j\in\mathbb Z}\delta_{x_{n,i}+j}$, $I_{n,i}=[i2^{-n},(i+1)2^{-n})$, $x_{n,i}\in I_{n,i}\setminus P$ (possible: $P$ is
countable), the terms with $\mu(I_{n,i})=0$ omitted. Put $\nu_\star^{(n)}=\sum_{p\in P_n}w_p\delta_p+\mu_n$. Then:
* $\sum_{p\in(P\setminus P_n)\cap[0,1)}w_p\to0$ (tail of a convergent series), and $|\int_{[0,1)}\varphi\,d\mu_n-\int_{[0,1)}\varphi\,d\mu|\le\omega_\varphi(2^{-n})\mu([0,1))$
  for continuous $1$-periodic $\varphi$; so the hypotheses of Lemma discreteapprox (verified) hold.
* $\nu_\star^{(n)}\ne0$ for $n\ge1$ (if $\mu\ne0$ then $\mu_n\ne0$; if $\mu=0$ then $\nu$ has an atom $p_1$), it is purely atomic with finitely
  many atoms per period, pairwise distinct mod 1, and its mass per period is $M_n=\sum_{j\le n}w_{p_j}+\mu([0,1))\le M$, $M_n\uparrow M$.
* Let $T_n$ minimize $\mathcal I_n=\mathcal I_{\nu_\star^{(n)}}$ with $T_n(0)=0$ (Lemma rearr) and $\nu_n=(T_n)_\#\nu_\star^{(n)}$. By Proposition minrefl and
  Lemma nomerge (verified) — exactly as in the proof of Theorem LG(a), first paragraphs, which use neither (★) nor $\mu\ne0$ — $\nu_n$
  is $k$-reflectionless, $T_n$ is injective mod 1 on the atoms of $\nu_\star^{(n)}$, and $\nu_n=\sum_rc_r\sum_j\delta_{q_r+j}$ with $q\in\Omega_{N_n}$,
  the weights of $\nu_\star^{(n)}$ in their cyclic order, total $M_n$. By Lemma equilibria(a) (verified), $q$ is an equilibrium.

**Proposition M.4 (part (ii)) [proved].** In this setting there are a subsequence $n_k$ and $c\in\mathbb R$ such that $T_{n_k}\to T$
pointwise, $T$ minimizes $\mathcal I_\nu$, $T-\mathrm{id}=c$ $\nu$-a.e. (in particular $T(p)=p+c$ for every atom $p$), and
$\nu'_{k}:=(T_{n_k}-c)_\#\nu_\star^{(n_k)}\to\nu$ vaguely. Each $\nu'_k$ is a translate of $\nu_{n_k}$, hence a discrete $1$-periodic
$k$-reflectionless configuration (Remark dilation, verified: translations preserve $k$-reflectionlessness) with mass $M_{n_k}\le M$ per
period, which contains the atoms $p_1,\dots,p_{n_k}$ of $\nu$ (moved to $T_{n_k}(p_j)-c$) with their exact weights, plus particles of weight
$\le\max_i\mu(I_{n_k,i})\to0$ (the latter $\to0$ because $\mu$ has no atoms).

*Proof.* Lemma discreteapprox gives the subsequence, $T$ a minimizer of $\mathcal I_\nu$ and $\nu_{n_k}\to T_\#\nu$ vaguely. By M.1, $\mathrm{id}$ is a
minimizer too, so by M.3 (with $T_0=\mathrm{id}$, $T_1=T$) $T-\mathrm{id}=c$ $\nu$-a.e.; an atom has positive mass, so $T(p)=p+c$; and
$T_\#\nu=(\mathrm{id}+c)_\#\nu=:\tau_{c\#}\nu$. Translation by $-c$ is a homeomorphism of $\mathbb R$, so $\tau_{-c\#}\nu_{n_k}\to\tau_{-c\#}\tau_{c\#}\nu=\nu$
vaguely ($\int f\,d\tau_{-c\#}\nu_{n_k}=\int f(x-c)\,d\nu_{n_k}(x)\to\int f(x-c)\,d(\tau_{c\#}\nu)(x)=\int f\,d\nu$ for $f\in C_c(\mathbb R)$). The weights:
$\max_i\mu(I_{n,i})\to0$ since the distribution function of the finite non-atomic measure $\mu|_{[0,1)}$ is uniformly continuous. $\square$

## 3. Part (iii): punctured linear growth, (H1), bounded density

**Theorem M.5 (part (iii)) [proved].** Let $\nu\ne0$ be $1$-periodic and $k$-reflectionless, $M=\nu([0,1))$. Then $\nu$ satisfies
PLG$(2M/\kappa_\beta^2)$: $\nu(\{\tau:0<|\tau-t|<r\})\le(2M/\kappa_\beta^2)\,r$ for all $t\in\operatorname{supp}\nu$ and $0<r\le1$. Consequently
(Lemma PLG, verified) $\nu$ satisfies (H1), and $\nu_{\rm na}\le(2M/\kappa_\beta^2)\,m_1$: the non-atomic part is absolutely continuous with
density at most $2M/\kappa_\beta^2$, and the singular part of $\nu$ is purely atomic. Moreover $|\operatorname{supp}\nu\cap[0,1)|\ge\kappa_\beta^2\nu_{\rm na}([0,1))/(2M)$.

*Proof.* Each $\nu_n$ of the setting is an equilibrium configuration, so by Corollary DG (verified) $\gamma_r=q_{r+1}-q_r\ge\kappa_\beta^2(c_r+c_{r+1})/M_n$
for all $r$. For $t=q_i$ and $0<\rho\le1$, the particles in $(q_i,q_i+\rho)$ are $q_{i+1},\dots,q_j$ with $j<i+N_n$ (or none), and
$\rho>q_j-q_i=\sum_{l=i}^{j-1}\gamma_l\ge\frac{\kappa_\beta^2}{M_n}\sum_{l=i}^{j-1}(c_l+c_{l+1})\ge\frac{\kappa_\beta^2}{M_n}\sum_{l=i+1}^jc_l=\frac{\kappa_\beta^2}{M_n}\nu_n((q_i,q_i+\rho))$.
With the left side, $\nu_n$ satisfies PLG$(2M_n/\kappa_\beta^2)$, hence PLG$(2M/\kappa_\beta^2)$ (the computation in the proof of Theorem LG(a)
with $\kappa=2\kappa_\beta^2$). By Lemma PLGlimit (verified; in the setting of Lemma discreteapprox) $T_\#\nu$ satisfies PLG$(2M/\kappa_\beta^2)$, and
$T_\#\nu=\tau_{c\#}\nu$ (M.4); PLG is translation invariant (supports translate), so $\nu$ satisfies it. Lemma PLG gives (H1) and
$\nu_{\rm na}\le(2M/\kappa_\beta^2)m_1$; $\nu_{\rm na}$ is carried by $\operatorname{supp}\nu$, which gives the last bound. $\square$

*Remark.* The proof never uses Theorem ND, (★), or Lemma unique for the reference measure of Theorem ND. Applied to $\nu=T_\#\nu_\star$
for an arbitrary minimizer $T$ of an arbitrary reference measure (which is $k$-reflectionless by Proposition minrefl, with
$\nu([0,1))=\nu_\star([0,1))=M_\star$ by Lemma rearr(a)), it gives the conclusions PLG$(2M_\star/\kappa_\beta^2)$, (H1) and
$\nu_{\rm na}\le(2M_\star/\kappa_\beta^2)m_1$ of Theorem NSfalse for every minimizer; the paper obtains this extension (after Theorem
NSfalse, ‡) from Lemma unique †. Here the uniqueness is used only for $\mathcal I_\nu$ itself (M.3, re-proved).

## 4. Part (iv): the continuum linear gap law

**Theorem M.6 (part (iv)) [proved].** Let $\nu\ne0$ be $1$-periodic and $k$-reflectionless, $M=\nu([0,1))$, and let $a$ be an atom,
$w=\nu(\{a\})$, $g=\kappa_\beta^2w/M$. Then $\nu((a-g,a+g)\setminus\{a\})=0$.

*Proof.* By periodicity assume $a=p_j\in[0,1)$ for the enumeration of the setting. Take the subsequence and $c$ of M.4. For $n_k\ge j$,
$p_j\in P_{n_k}$, so $\nu'_k$ has a particle $y_k=T_{n_k}(p_j)-c$ of weight $w$ (no merging). By Corollary DG for $\nu'_k$ (a translate of an
equilibrium), both gaps next to $y_k$ are $\ge\kappa_\beta^2(w+c')/M_{n_k}>\kappa_\beta^2w/M=g$, $c'>0$ the weight of the neighbour (if $y_k$ is the only
particle per period, the gap is $1>g$, since $g\le\kappa_\beta^2<1$). So $\nu'_k((y_k-g,y_k+g)\setminus\{y_k\})=0$. By pointwise convergence,
$y_k\to T(p_j)-c=p_j=a$ (M.4: $T(p)=p+c$ at atoms). For $0<s<g/2$ let $U_s=(a-g+s,a-s)\cup(a+s,a+g-s)$; if $|y_k-a|<s/2$ then
$U_s\subset(y_k-g,y_k+g)\setminus\{y_k\}$, so $\nu'_k(U_s)=0$ for large $k$, and by vague convergence ($U_s$ open)
$\nu(U_s)\le\liminf_k\nu'_k(U_s)=0$. Let $s\downarrow0$. $\square$

This answers the question of Remark gaplawopen (the continuum form of Corollary DG, "plausible ... but not proved here") for every
$1$-periodic $k$-reflectionless measure, in particular for all measures of Theorems ND and NSfalse (for them $M=M_\star$).
*Checks requested in the brief:* (1) every atom of $\nu$ is kept for all large $n$: $p_j\in P_n$ for $n\ge j$ — yes; (2) the images converge
to the atom of the limit: $T_{n_k}(p_j)\to T(p_j)$ by pointwise convergence, and $T(p_j)=p_j+c$ because $T-\mathrm{id}$ is constant
$\nu$-a.e. (M.3) and $\{p_j\}$ has positive $\nu$-mass — yes. (Without M.3 one would only know that $T(p_j)-c$ is *some* atom of $\nu$
of weight $w$, which would suffice for the conclusion only up to a permutation of equal-weight atoms; M.3 removes this.)

**Theorem M.6′ (two-point gap law: Corollary DG passes to every periodic $k$-reflectionless measure) [proved].** Let $\nu$, $M$ be as
in M.6. For all $t<t'$ in $\operatorname{supp}\nu$ with $t'-t<1$,
$$t'-t\ \ge\ \frac{\kappa_\beta^2}{M}\Bigl(\nu(\{t\})+\nu(\{t'\})+2\,\nu((t,t'))\Bigr).$$
For a discrete equilibrium this is Corollary DG summed over the gaps between $t$ and $t'$. It contains M.6 (if $\nu((a,a+g))>0$, take
$t=a$ and $t'\in\operatorname{supp}\nu\cap(a,a+g)$) and a form of M.5: for an open interval $J$, $|J|\le\frac12$, with $\nu_{\rm na}(J)>0$, let
$t=\inf(\operatorname{supp}\nu\cap J)$, $t'=\sup(\operatorname{supp}\nu\cap J)$; then $\nu_{\rm na}(J)=\nu_{\rm na}((t,t'))\le\nu((t,t'))\le\frac M{2\kappa_\beta^2}|J|$, so
$\nu_{\rm na}\le\frac M{2\kappa_\beta^2}m_1$ (outer regularity, as in Lemma PLG); and $\nu((t,t'])\le\frac M{\kappa_\beta^2}(t'-t)$ gives PLG$(2M/\kappa_\beta^2)$ again (for $t\in\operatorname{supp}\nu$, $0<r\le1$, let
$t'=\sup(\operatorname{supp}\nu\cap(t,t+r))$; if $t'<t+r$ then $\nu((t,t+r))=\nu((t,t'])$, otherwise $\nu((t,t+r))=\lim\nu((t,s_m])$ along
$s_m\in\operatorname{supp}\nu$, $s_m\uparrow t+r$; in both cases $\le\frac M{\kappa_\beta^2}r$, and symmetrically on the left).

*Proof.* Take the subsequence and $c$ of M.4. Choose particles $y_k\to t$ and $y'_k\to t'$ of $\nu'_k$: if $t$ is an atom $p_j$ (mod 1),
$y_k=T_{n_k}(p_j)-c$ (weight $\nu(\{t\})$, and $y_k\to t$ by M.4); otherwise any $y_k\in\operatorname{supp}\nu'_k$ with $y_k\to t$, which exists because
$\nu((t-\frac1i,t+\frac1i))>0$ and $\nu(U)\le\liminf\nu'_k(U)$ for open $U$ (as in the proof of Lemma PLGlimit); likewise $y'_k$. For large $k$,
$0<y'_k-y_k<1$, so the particles of $\nu'_k$ in $[y_k,y'_k]$ are consecutive, $y_k=q_i<q_{i+1}<\dots<q_j=y'_k$ with $j-i<N_{n_k}$, and Corollary DG
gives $y'_k-y_k\ge\frac{\kappa_\beta^2}{M_{n_k}}\sum_{l=i}^{j-1}(c_l+c_{l+1})=\frac{\kappa_\beta^2}{M_{n_k}}\bigl(c_i+c_j+2\nu'_k((y_k,y'_k))\bigr)$. Here $c_i\ge\nu(\{t\})$,
$c_j\ge\nu(\{t'\})$ (equality for atoms, $\ge0$ otherwise), $M_{n_k}\le M$, and for $0<s<\frac{t'-t}2$, $(t+s,t'-s)\subset(y_k,y'_k)$ for large $k$, so
$\liminf_k\nu'_k((y_k,y'_k))\ge\nu((t+s,t'-s))\to\nu((t,t'))$ as $s\downarrow0$. Let $k\to\infty$. $\square$

*Corollary M.7 [proved].* For $\nu$ as in M.6, the open intervals $(a,a+g_a)$, $a$ an atom, are pairwise disjoint and disjoint from
$\operatorname{supp}\nu$ (each contains no atom and no mass), so $|[0,1)\setminus\operatorname{supp}\nu|\ge\kappa_\beta^2\nu_{\rm at}([0,1))/M$, where $\nu_{\rm at}$ is
the atomic part; with M.5, $|\operatorname{supp}\nu\cap[0,1)|\ge\kappa_\beta^2\nu_{\rm na}([0,1))/(2M)$. (Disjointness: if $a<b$ are atoms, $b\notin(a,a+g_a)$, so
$b\ge a+g_a$.)

## 5. Part (v): consequences

**5.1 General periods (dilation) [proved].** Let $\nu\ne0$ be $P$-periodic ($P>0$) and $k$-reflectionless, and let $\bar D=\nu([0,P))/P$ be its
mean density. Then $\tilde\nu=(D_{1/P})_\#\nu$ is $1$-periodic and $k$-reflectionless (Remark dilation, verified), with $\tilde\nu([0,1))=P\bar D$. Applying
M.5 and M.6 to $\tilde\nu$ and scaling back: $\nu(\{0<|\tau-t|<r\})\le(2\bar D/\kappa_\beta^2)\,r$ for $t\in\operatorname{supp}\nu$, $0<r\le P$; $\nu$ satisfies (H1);
$\nu_{\rm na}\le(2\bar D/\kappa_\beta^2)\,m_1$; and every atom $a$ has $\nu((a-g_a,a+g_a)\setminus\{a\})=0$ with $g_a=\kappa_\beta^2\nu(\{a\})/\bar D$. (Both bounds are
dilation invariant, as they must be.)

**5.2 Product measures in $\mathbb R^d$ [proved].** Let $d\ge2$, $s\in(d-1,d)$, $\beta=s-d+1$, and let $\mu\ne0$ be a reflectionless measure for
the $s$-Riesz transform in $\mathbb R^d$ that is invariant under the translations by the vectors of a hyperplane $L$ and under one
translation by a vector $v\notin L$. After a rotation (Remark reduction(b), verified) $L=\mathbb R^{d-1}\times\{0\}$, and then $\mu=m_{d-1}\otimes\nu$
(Remark reduction(c), verified). Write $v=(v',P)$, $P\ne0$; composing with the translation by $(-v',0)$, $\mu$ is invariant under
$(0,P)$, so $\nu(E+P)=\nu(E)$ ($\mu(A\times(E+P))=\mu(A\times E)$): $\nu$ is $|P|$-periodic, and $k$-reflectionless by Theorem A (verified). By
5.1 and M.5,
$$\mu=\sum_{a\in A}\nu(\{a\})\,\mathcal H^{d-1}|_{\mathbb R^{d-1}\times\{a\}}+\rho(x_d)\,dm_d,\qquad0\le\rho\le2\bar D/\kappa_\beta^2,\quad \bar D=\nu([0,|P|))/|P|,$$
so **the part of $\mu$ not carried by the weighted hyperplanes is absolutely continuous with respect to $m_d$ with a bounded density**
(never singular continuous); every weighted hyperplane $\mathbb R^{d-1}\times\{a\}$ is the only part of $\operatorname{supp}\mu$ in the slab
$\{|x_d-a|<\kappa_\beta^2\nu(\{a\})/\bar D\}$ (a quantitative form of the $\mathbb R^d$ statement of Theorem IP$^*$ ‡); and $\nu$ satisfies (H1).
This applies to every periodic example of the paper: $c\,m_1$ and the alternating lattices of Proposition B, the measures of Theorems C and D (periodic, discrete; there the bounds are Corollary DG), ND, PS, NSfalse and slabs †.

**5.3 The open problems of Section 18 for periodic measures [proved].**
* *(H1-loc)* holds for every periodic $k$-reflectionless measure: (H1) holds (M.5, 5.1), and (H1) trivially implies (H1-loc) at every
  point. Hence every statement of the paper that assumes (H1) applies to all periodic $k$-reflectionless measures; e.g. by Lemma
  pointwise (verified) $W_\nu$ is constant $\nu$-a.e. (the pointwise form of the reflectionless condition holds also on $A'$).
* *Singular non-atomic part:* impossible for periodic measures: $\nu_{\rm na}\ll m_1$ with a bounded density (M.5, 5.1), so the singular part
  of a periodic $k$-reflectionless measure is purely atomic. So a $k$-reflectionless measure whose non-atomic part has a nonzero
  singular part (the remaining question after Problem mixed) must be non-periodic.
* *The continuum gap law* of Remark gaplawopen holds for all periodic $k$-reflectionless measures (M.6), with the constant
  $\kappa_\beta^2\nu(\{a\})/M$ asked for there.
* *Structure.* Every $1$-periodic $k$-reflectionless $\nu$ is $\nu=\sum_{a\in A}\nu(\{a\})\delta_a+\rho\,dt$ with $\rho\le2M/\kappa_\beta^2$, atoms separated from
  the rest of the support by the gaps of M.6. By Corollary ACs (verified) $\rho$ is continuous and positive on every open interval of
  the support; the a.c. part may also live on a nowhere dense set of positive length (Theorem NSfalse).

**5.4 An extension beyond periodic measures [proved, as an implication; no non-periodic application established].** Let $\nu_k$ be
$P_k$-periodic $k$-reflectionless measures with $P_k\ge1$ and mean densities $\bar D_k=\nu_k([0,P_k))/P_k\le D$, and let $\nu_k\to\nu$ vaguely. Then
$\nu$ satisfies PLG$(2D/\kappa_\beta^2)$, hence (H1) and $\nu_{\rm na}\le(2D/\kappa_\beta^2)m_1$. *Proof.* By 5.1 each $\nu_k$ satisfies the PLG bound with
constant $2D/\kappa_\beta^2$ for $0<r\le1\le P_k$; the proof of Lemma PLGlimit (verified) uses only vague convergence and the PLG bounds of
the approximants, so it gives PLG$(2D/\kappa_\beta^2)$ for $\nu$; then Lemma PLG. $\square$ So a counterexample to (H1-loc), or a
$k$-reflectionless measure with a singular continuous part, cannot be such a limit. Whether $\nu$ is $k$-reflectionless is not claimed,
and none of the non-periodic $k$-reflectionless measures of the paper is shown to be such a limit (for the half-line measures the mean
densities of periodic approximants necessarily blow up, since $\nu([0,R])\gtrsim R^{1+\beta/2}$). **[not attempted]**: a counterexample to
(H1-loc) among non-periodic measures.

**5.5 What a non-periodic version would need [open; smallest missing ingredients identified, nothing attempted].** The proof of (iii)
uses Corollary DG, whose normalization $\gamma_r\ge\kappa_\beta^2(c_r+c_{r+1})/\sum_sc_s$ is by the total mass per period, a global quantity;
for a non-periodic $\nu$ (infinite mass, possibly superlinear growth, e.g. $t_+^{\beta/2}dt$, whose density is unbounded, so no global
PLG can hold) one would need: (L1) a line analog of M.1 — for $k$-reflectionless $\nu$ on $\mathbb R$, the renormalized energy does not
decrease along monotone $T$ with $T-\mathrm{id}$ compactly supported and $\int(T-\mathrm{id})\,d\nu=0$ (the mean-zero constraint is forced: the
first variation in a direction $H$ is $-\int HW_\nu\,d\nu$-type, which vanishes only for $\int H\,d\nu=0$); (L2) a *local* discrete gap law for
equilibria of infinitely many particles on the line, $\gamma_r\ge\kappa\,(c_r+c_{r+1})/\nu_n(I_r)$ with $I_r$ an interval of fixed length around the
gap (dimensionally consistent; it would give a local PLG with constant $\sim$ local mass); (L3) a localized Lemma discreteapprox. Each
is a genuine new lemma; (L2) is the core one.

## 6. Cited results and their status

| result (label in main.tex v10) | content used | status |
|---|---|---|
| Lemma periodic (iii),(v) | sign of $\Phi_1$; periodic $\Rightarrow$ restricted growth | verified |
| Lemma potential | $\mathcal V$ continuous, even, bounded, $1$-periodic, $C^1$ on $\mathbb R\setminus\mathbb Z$ with $\mathcal V'=-\Phi_1$, strictly convex on $[0,1]$; $\lvert\Phi_1(z)\rvert\,\lvert z\rvert_{\mathbb Z}\le2+C_0$ | verified (the periodicity step is ‡) |
| Lemma rearr | $\mathcal I$ well defined, $\mathcal I(T+c)=\mathcal I(T)$, minimizers exist, $T^{-1}([0,1))$ half-open of length 1 | verified |
| Proposition minrefl | minimizers give $k$-reflectionless images | verified (rests on Lemma periodiccrit, one step ‡) |
| Lemma nomerge | minimizers do not merge atoms | verified (uses Theorem IP$^*$, verified) |
| Proposition straddlechar | (a)$\Rightarrow$(c): $X_\nu=\mathcal E_\nu$ a.e.; $\int X_\nu=\mathcal E_\nu$; Borel measurability | verified |
| Remark straddlebounds(a) | $X,X^\pm\le\mathcal E_\nu$ everywhere | † — **re-proved** (M.0) |
| Lemma unique | uniqueness up to translation | † — **re-proved** (M.3) |
| Lemma PLG, Lemma discreteapprox, Lemma PLGlimit | PLG $\Rightarrow$ (H1), density bound; discrete minimizers converge; PLG passes to limits | verified |
| Theorem LG(a) (construction and first paragraphs of its proof) | discretization; $\nu_n$ are $k$-reflectionless discrete configurations with $M_n\le M_\star$; PLG computation | verified |
| Lemma equilibria (a), Corollary DG | $k$-reflectionless discrete = equilibrium; $\gamma_r\ge\kappa_\beta^2(c_r+c_{r+1})/\sum c$ | verified |
| Remark dilation; Remark reduction (b),(c); Theorem A | translations/dilations; rigid motions; products; reduction | verified |
| Lemma pointwise, Corollary ACs | consequences under (H1) | verified |

No statement used in a proof here carries a marker except through the two re-proved remarks/lemmas and the ‡ steps inside the
proofs of Lemma potential (periodicity of $\mathcal V$) and Lemma periodiccrit (the term count in Step 2), which the paper already
flags and on which all of Sections 15–17 rest.

## 7. Numerics [numerical] (evidence only; `code_M/check_firstvar.py` → `code_M/check_firstvar.txt`)

Check of the algebra of Proposition M.1, Steps 3–4, for a discrete configuration ($\beta=\frac12$, weights $0.5,0.1,0.25,0.05,0.1$ per
period; equilibrium by a root solver, field residual $2\cdot10^{-16}$; $\Phi_1$ by the Hurwitz zeta function) and maps $T_1\in\mathcal T$ that are
convex combinations of a step function, with jumps placed at particles and an intermediate value at the jump (so that $j^-,j^+>0$),
and of $x+a\sin(2\pi x)/(2\pi)$:
* the identity $\iint F=A-\mathcal W$ holds to $10^{-12}$ in all runs;
* the decomposition $A=\int X\,d\mu_c+\sum_p[j^-X^-+j^+X^+]$ matches the direct value of $A$ to $\le7\cdot10^{-10}$ (trapezoidal quadrature for
  $\mu_c$; $1.4\cdot10^{-8}$ for a smooth bump map whose density is differentiated numerically);
* at the equilibrium, $X^+=X^-=\mathcal W$ at every particle while $X$ dips below $\mathcal W$ there (by the atom energy), $X=\mathcal W$ on the gaps, and
  $A=\mathcal W$ for every $T_1$ (zero first variation, as it must be at an interior critical point of the convex energy $E_n$);
* for a perturbed, non-reflectionless configuration, $\iint F=A-\mathcal W>0$ for all five maps tried, i.e. the first variation $D^+$ is
  negative and $\mathrm{id}$ is not a minimizer (consistent with Corollary M.2).
A first version of the script counted an arc whose right end is a particle as containing it (the end computed as $l+z$ differed from
the particle by one ulp), which produced spurious values $X^+>\mathcal W$; the corrected script uses the particle coordinates as arc
ends and tolerances $10^{-12}$. No proof uses these computations.
