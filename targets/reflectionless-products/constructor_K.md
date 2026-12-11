# Constructor K (eleventh pass) — reflectionless-products (N060): (NS) under (H1)

Curated by Paata Ivanisvili

Eleventh pass, 2026-12-11. Version 3, final (06:30 UTC). Everything in this file is UNAUDITED. Tags: **[proved]**,
**[conditional on X]**, **[numerical]**, **[failed]**, **[open]**. Constants are not tracked (owner directive).

Target: is there a $k$-reflectionless $\nu$ satisfying (H1) with $\nu(A'')>0$?

## 0. Summary

The target is **not decided**. It is reduced, rigorously, to one explicit inequality about finite periodic
equilibria: a linear lower bound for the gaps next to the heavy particles, (LG) below.

* **K.1 [proved]** (straddle characterization). For a $1$-periodic locally finite $\nu\ne0$ let $X_\nu(p)$ be the
  $|\Phi_1|$-weighted $\nu\otimes\nu$-mass of the ordered pairs whose short arc contains $p$, and
  $\mathcal W_\nu=\iint|\Phi_1(u-v)|\,|u-v|_{\mathbb Z}\,d\nu\,d\nu$ (per period). Then
  $\Pi_\nu(G)=\int_0^1G'X_\nu$ for periodic Lipschitz $G$, and: $\nu$ is $k$-reflectionless $\iff\Pi_\nu\equiv0\iff X_\nu=\mathcal W_\nu$
  Lebesgue-a.e. (The first $\Rightarrow$ is the converse of Lemma periodiccrit; Steps 1–3 of its proof give it.)
* **K.2 [proved]** (consequences, every 1-periodic $k$-reflectionless $\nu$). $X_\nu\le\mathcal W_\nu$ everywhere, also with
  half-open arcs; $w_a\int_{0<|y-a|\le1/4}|y-a|^{-\beta}d\nu(y)\le C_\beta\mathcal W_\nu$ for every atom $a$, and exactly
  $w_a\int_{0<|y-a|_{\mathbb Z}<1/2}|\Phi_1(y-a)|d\nu(y)=\mathcal W_\nu-X_\nu(a)$ if $a$ is isolated in $S$ (atom energy = straddle deficit);
  $\nu((p-r,p])\,\nu((p,p+r))\le C_\beta\mathcal W_\nu r^\beta$; $\nu_{\rm na}(I)\le C_\beta\mathcal W_\nu^{1/2}|I|^{\beta/2}$; for discrete
  configurations the virial identity $\sum_{i,j}c_ic_j|\Phi_1(q_i-q_j)|(D_{ij}-|q_i-q_j|_{\mathbb Z})=0$ ($D$ = mass length of the arc).
* **K.3 [proved]; route "(H1) from the global variational information" [failed].** Periodized Ahlfors $s$-regular
  Cantor measures, $\beta/2<s<\beta$, have bounded straddle function and infinite energy, so no consequence of
  "$X\le$ const" gives (H1); the equality $X=\mathcal W$ (local force balance) must be used quantitatively.
* **K.4 [proved].** Punctured linear growth PLG$(M)$: $\nu(\{0<|\tau-t|<r\})\le Mr$ ($t\in S$, $0<r\le1$) implies (H1) and
  $\nu_{\rm na}\le M\,m_1$.
* **K.5, K.5′ [proved]** (discretization). If the reference measure $\nu_\star$ is discretized (finitely many of its atoms
  kept, its non-atomic part replaced by point masses), the discrete minimizers converge vaguely, along a subsequence,
  to $T_\#\nu_\star$ for a minimizer $T$; PLG with a fixed constant passes to the limit.
* **K.6 [conditional on (DG)].** (DG$_\kappa$): every $k$-reflectionless periodic configuration has
  $q_{r+1}-q_r\ge\kappa(c_r+c_{r+1})/(2\sum_sc_s)$. Under (DG$_\kappa$) for the discretizations of one $\nu_\star$ with (★) and
  $(\nu_\star)_{\rm na}\ne0$, the measure of Theorem ND satisfies PLG, hence **(H1) and $\nu(A'')>0$, so (NS) would be false**;
  also $\nu_{\rm na}\le Cm_1$, absolutely continuous with bounded density, $|S|>0$ (would answer (O1)).
* **K.7 [proved]** (discrete maximum principle for the medium). If all weights are integer multiples of the smallest
  one, $m$ (total mass 1), the minimum over all gaps of $\gamma_s/\mu_s$ is $\ge\min\{1/(1+m),\lambda_*\}$, where $\lambda_*$
  is the minimum over the gaps with an endpoint heavier than $m$. Proof by an exact telescoping comparison with
  equally spaced packing.
* **K.8 [conditional on (LG)]** (main reduction). For $\nu_\star$ = Lebesgue measure + atoms $2^{-j}$ at $r_j+\mathbb Z$
  ($r_j$ an enumeration of $\mathbb Q\cap[0,1)$; the first example after Theorem ND) and its dyadic discretizations, all
  weights are multiples of $2^{-n}$, so by K.7 (DG) reduces to the gaps next to the atoms:
  **(LG$_\kappa$)** *every gap of the $n$-th discrete minimizer with an endpoint $T_n(r_j)$, $j<n$, has length
  $\ge\kappa\,(c+c')/(2M_n)$* ($c,c'$ the weights of its endpoints, $M_n$ the total mass), uniformly in $n$.
  (LG$_\kappa$) $\Rightarrow$ the measure of Theorem ND for this $\nu_\star$ satisfies (H1), $\nu(A'')>0$ and
  $\nu_{\rm na}\le Cm_1$: **(NS) is false**.
* **K.9 [failed]**: the same packing comparison at a gap next to a heavy atom loses the factor $2^{-\beta}/(1-\beta)>1$; the
  true gaps are larger because the medium is depleted next to the atom.
  **K.9′ [proved]**: for an atom whose two neighbours have the minimal weight, the smaller of its two gap ratios is
  $\ge\min\{\frac14,\rho_\beta\min(1,\lambda')\}$, $\lambda'$ the minimal ratio of the non-adjacent gaps, $\rho_\beta>0$ explicit;
  $\approx2^\beta(1-\beta)\min(1,\lambda')$ for heavy atoms. Combined with K.7 this is circular, so it does not prove (LG).
* **K.10 [numerical]** (evidence only). (DG) holds in all tests (~300 configurations, $\beta\in[0.1,0.97]$, weights over
  12 orders of magnitude, J's Cantor schemes, Nelder–Mead adversarial search over the weights): smallest ratio $0.674$
  ($\beta=0.97$), always at a heavy-atom/light-neighbour gap; the continuum value of $2g_a/w_a$ (atom in a medium) is
  $\approx0.84$ ($\beta=0.5$) and $\approx0.65$–$0.68$ ($\beta=0.97$). Medium–medium ratios were $\ge1$ in all checks.
  **Direct test of (LG) on the exact sequence of K.8** (levels $n\le11$, up to 2059 particles): the (LG) minimum
  decreases geometrically, with limits $\approx0.94,0.84,0.69,0.66$ for $\beta=0.2,0.5,0.9,0.97$, always at the gap between
  the atom $\frac12$ and a medium particle; the PLG constants and the punctured energies of the discrete minimizers
  converge (the energies at the rate $2^{-(1-\beta)n}$ expected for a bounded density).
* **Smallest missing lemma [open]: (LG$_\kappa$)** (or (DG$_\kappa$); or, alternatively, a uniform bound on the punctured
  energy of the discrete minimizers, K.6(b)). Its continuum shadow is the linear gap law $g_a\ge\kappa w_a$ for both gaps
  of every atom of the measure of Theorem ND.

## 1. Notation and cited results

$k(t)=\operatorname{sign}(t)|t|^{-\beta}$, $k(0)=0$, $0<\beta<1$. $\Phi_1$: the 1-periodic kernel of Lemma periodic;
$|z|_{\mathbb Z}=\operatorname{dist}(z,\mathbb Z)$; $\mathcal V$: the periodic potential of Lemma potential ($\mathcal V'=-\Phi_1$ off $\mathbb Z$).
A measure is 1-periodic if $\nu(B+1)=\nu(B)$; $\mathbb T=\mathbb R/\mathbb Z$; a 1-periodic locally finite measure is identified with the
finite measure it induces on $\mathbb T$ (integrals of 1-periodic functions over any half-open interval of length 1).
$\mathcal T,\mathcal I,\Pi_\nu$ as in Section 15 (nowheredense). $S=\operatorname{supp}\nu$, $A$ atoms, $A'=\bar A\setminus A$, $A''$
two-sided limits of atoms; (★) = eq:star. $\mathrm{Lip}_0$ = compactly supported Lipschitz functions; $k$-reflectionless =
restricted growth and $\ell_\nu(g)=0$ for all $g\in\mathrm{Lip}_0$ with $\int g\,d\nu=0$ (NOTE.md §2.1).
**PLG$(M)$**: $\nu(\{\tau:0<|\tau-t|<r\})\le Mr$ for all $t\in S$ and $0<r\le1$.
Discrete configurations: $\nu=\sum_{r=0}^{n-1}c_r\sum_{j\in\mathbb Z}\delta_{q_r+j}$, $q\in\Omega_n$ ($q_0<\dots<q_{n-1}<q_0+1$), indices mod $n$
with $q_{r+n}=q_r+1$; gaps $\gamma_r=q_{r+1}-q_r$; $\mu_r=(c_r+c_{r+1})/2$; **ratio** of gap $r$ = $\gamma_r/\hat\mu_r$,
$\hat\mu_r=\mu_r/\sum_sc_s$ (so $\sum_r\gamma_r=\sum_r\hat\mu_r=1$).

Cited (main.tex v8), with status:

| result | content used | status |
|---|---|---|
| Lemma periodic (i),(iii),(v) | series for $\Phi_1$; $\Phi_1'<0$ on $(0,1)$ with the series for $\Phi_1'$; $\Phi_1>0$ on $(0,\frac12)$, $<0$ on $(\frac12,1)$, odd; periodic $\Rightarrow$ restricted growth | verified |
| Corollary periodic | discrete periodic $\nu$ is reflectionless iff $E(q_0)=\dots=E(q_{n-1})$, $E(q)=\sum_\sigma c_\sigma\Phi_1(q-q_\sigma)$ | verified |
| Lemma local (b) | localization formula for $\ell_\nu(g)$ | verified |
| Lemma potential | $\mathcal V$ continuous, even, 1-periodic, bounded; $\lvert\Phi_1(z)\rvert\le2\lvert z\rvert_{\mathbb Z}^{-\beta}+C_0$ | verified |
| Lemma periodiccrit and its proof (Steps 1–3) | $\Pi_\nu\equiv0\Rightarrow$ reflectionless; the steps give $\ell_\nu(g)=-\frac12\Pi_\nu(G)$ | verified |
| Lemma rearr, Prop minrefl, Lemma nomerge, Theorem IP$^*$ | minimizers exist, are reflectionless, do not merge atoms; atoms isolated in $S$ | verified |
| Theorem ND (its proof applies to every minimizer $T$) | (i)–(v) | verified |
| Theorem discreteunique, Lemma unique, Rem finitelevels | uniqueness; finite-level reductions | single pass — **not used** in any proof here (only to interpret numerics) |

## 2. The straddle characterization (K.1) [proved]

Let $\nu$ be 1-periodic, locally finite, $M=\nu([0,1))>0$. For $u,v\in\mathbb T$ with $0<|u-v|_{\mathbb Z}<\frac12$ let $\Lambda(u,v)$
be the **open** short arc between them (length $|u-v|_{\mathbb Z}$); for $|u-v|_{\mathbb Z}\in\{0,\frac12\}$ put $\Lambda(u,v)=\emptyset$
(there $\Phi_1(u-v)=0$). Write $\Lambda=(l,r)$ in the positive orientation, $\Lambda^+=[l,r)$, $\Lambda^-=(l,r]$. Over ordered pairs,
$$X(p)=\iint_{\mathbb T^2}|\Phi_1(u-v)|\,\mathbf 1[p\in\Lambda(u,v)]\,d\nu(u)\,d\nu(v),\quad X^\pm(p)=\text{same with }\Lambda^\pm,\quad
\mathcal W_\nu=\iint_{\mathbb T^2}|\Phi_1(u-v)|\,|u-v|_{\mathbb Z}\,d\nu\,d\nu .$$
By Lemma potential $|\Phi_1(z)||z|_{\mathbb Z}\le2+C_0$, so $\mathcal W_\nu\le(2+C_0)M^2$; by Tonelli $\int_{\mathbb T}X=\mathcal W_\nu$, $X\in L^1(\mathbb T)$.

**Proposition K.1.** (a) $\nu$ is $k$-reflectionless $\iff$ (b) $\Pi_\nu(G)=0$ for every 1-periodic Lipschitz $G$ $\iff$
(c) $X=\mathcal W_\nu$ Lebesgue-a.e. Moreover, for every 1-periodic Lipschitz $G$,
$$\Pi_\nu(G)=\int_{\mathbb T}G'(p)\,X(p)\,dp. \tag{2.1}$$

*Proof.* (2.1): $G$ is absolutely continuous with $|G'|\le L$ a.e. Let $z=x-y$ mod 1. If $z\in(0,\frac12)$, then $\Phi_1(z)>0$
(Lemma periodic(iii)) and $\Lambda(x,y)=(y,y+z)$, so $\Phi_1(x-y)(G(x)-G(y))=|\Phi_1(z)|\int_\Lambda G'$. If $z\in(\frac12,1)$, then
$\Phi_1(z)<0$, $\Lambda(x,y)=(x,x+1-z)$ and $G(x)-G(y)=-\int_\Lambda G'$, so the product is again $|\Phi_1(z)|\int_\Lambda G'$. If
$z\in\{0,\frac12\}$ both sides vanish. So $\Pi_\nu(G)=\iint|\Phi_1(x-y)|\int_{\mathbb T}G'(p)\mathbf 1[p\in\Lambda(x,y)]\,dp\,d\nu\,d\nu$; the
integrand on $\mathbb T^3$ is Borel with absolute integral $\le L\mathcal W_\nu<\infty$, and Fubini gives (2.1).

(c)$\Rightarrow$(b): $\Pi_\nu(G)=\mathcal W_\nu\int_{\mathbb T}G'=0$. (b)$\Rightarrow$(c): for $h\in L^\infty(\mathbb T)$ with $\int h=0$, $G(x)=\int_0^xh$ is
1-periodic Lipschitz with $G'=h$ a.e., so $\int hX=0$. For any $h\in L^\infty$, with $\bar h=\int h$,
$\int(X-\mathcal W_\nu)h=\int X(h-\bar h)+\bar h\int(X-\mathcal W_\nu)=0$; take $h=\operatorname{sign}(X-\mathcal W_\nu)$. (b)$\Rightarrow$(a): Lemma periodiccrit.

(a)$\Rightarrow$(b): $\Pi_\nu(G-c)=\Pi_\nu(G)$, so assume $\int_{[0,1)}G\,d\nu=0$. With $\chi(x)=\max(0,1-|x|)$ we have $\sum_j\chi(x+j)=1$;
$g=G\chi\in\mathrm{Lip}_0$, $\sum_jg(\cdot+j)=G$, and $\int g\,d\nu=\int_{[0,1)}G\sum_j\chi(\cdot+j)\,d\nu=0$ by periodicity. So $\ell_\nu(g)=0$.
Steps 1–3 of the proof of Lemma periodiccrit use only that $\nu$ is 1-periodic and locally finite (hence of restricted
growth, Lemma periodic(v)), that $g\in\mathrm{Lip}_0$ with $\int g\,d\nu=0$, and that $G$ is its periodization; they give
$\ell_\nu(g)=\lim_ND_N=-\frac12\Pi_\nu(G)$. Hence $\Pi_\nu(G)=0$. $\square$

## 3. Consequences (K.2) [proved]

Let $\nu$ be 1-periodic and $k$-reflectionless, $\mathcal W=\mathcal W_\nu$, $c_\beta=1-3^{-\beta}$.

**(a)** *$X\le\mathcal W$ and $X^\pm\le\mathcal W$ everywhere.* If $p_k\to p$, then $\mathbf 1[p\in\Lambda]\le\liminf\mathbf 1[p_k\in\Lambda]$ ($\Lambda$ open),
so $X$ is lower semicontinuous (Fatou); choosing $p_k\to p$ with $X(p_k)=\mathcal W$ (K.1(c)) gives $X(p)\le\mathcal W$. If
$p_k\downarrow p$, $p_k\ne p$, then $\mathbf 1[p\in\Lambda^+]\le\liminf\mathbf 1[p_k\in\Lambda]$, so $X^+(p)\le\liminf X(p_k)\le\mathcal W$; likewise $X^-$.

**(b)** *$|\Phi_1(z)|\ge c_\beta|z|^{-\beta}$ for $0<|z|\le\frac14$:* for $0<z<\frac12$ all terms of
$\Phi_1(z)=\sum_{n\ge0}[(z+n)^{-\beta}-(1-z+n)^{-\beta}]$ are positive, so $\Phi_1(z)\ge z^{-\beta}-(1-z)^{-\beta}\ge(1-3^{-\beta})z^{-\beta}$
for $z\le\frac14$; oddness.

**(c)** *Atoms.* For an atom $a$ of weight $w$, the ordered pairs $(a,y),(y,a)$ with $y\in(a,a+\frac12)$ have $a$ as left end,
so $X^+(a)\ge2w\int_{(a,a+1/2)}|\Phi_1(y-a)|d\nu(y)$, and symmetrically for $X^-(a)$. By (a),(b):
$w\int_{0<|y-a|<1/2}|\Phi_1(y-a)|d\nu(y)\le\mathcal W$ and $w\int_{0<|y-a|\le1/4}|y-a|^{-\beta}d\nu(y)\le\mathcal W/c_\beta$.

**(c′)** *Exact form.* If $\nu((a,a+\varepsilon))=0$ for some $\varepsilon>0$, then
$2w\int_{(a,a+1/2)}|\Phi_1(y-a)|d\nu(y)=\mathcal W-X(a)$. Indeed $X$ is constant on the $\nu$-free interval $(a,a+\varepsilon)$, hence
$=\mathcal W$ there (K.1(c)); for $p$ in it, an open short arc $\Lambda$ with endpoints in $S$ contains $p$ iff it contains $a$
(contributing $X(a)$; then its right end is $\ge a+\varepsilon$) or has $a$ as its left end (the pairs $(a,y),(y,a)$,
$y\in(a,a+\frac12)$). Symmetrically on the left. So for an atom isolated in $S$ (all atoms of the measures of Theorem
ND, Theorem IP$^*$) the two one-sided potentials are equal and $w\int_{y\ne a}|\Phi_1(y-a)|d\nu(y)=\mathcal W-X(a)$, so
$\sum_aw_a\int_{y\ne a}|\Phi_1(y-a)|d\nu(y)=\sum_a(\mathcal W-X(a))$ (sums over the atoms in one period): the atom–atom and
atom–medium energy is the total dip of the lower semicontinuous function $X$ below its a.e. value, at the atoms.

**(d)** *Product bound.* For $0<r\le\frac18$, the pairs $x\in(p-r,p]$, $y\in(p,p+r)$ (both orders) have $p\in\Lambda^+$ and
$|x-y|<2r$, so $\nu((p-r,p])\,\nu((p,p+r))\le\mathcal W(2r)^\beta/(2c_\beta)$.

**(e)** *Frostman exponent $\beta/2$.* For an interval $I$ with $|I|=r\le\frac1{16}$ and $\nu_{\rm na}(I)>0$, pick $p\in\bar I$ splitting
$\nu_{\rm na}|_I$ into halves (continuous distribution function); $I\subset(p-2r,p+2r)$ and (d) give
$\nu_{\rm na}(I)\le2(\mathcal W/(2c_\beta))^{1/2}(4r)^{\beta/2}$.

**(f)** *Discrete configurations* ($\sum c_r=1$). $X$ is constant on each gap, hence $\equiv\mathcal W$ there. (i) The pair
$(r,r+1)$ crosses gap $r$: $\gamma_r\ge\min\{\frac14,(2c_\beta c_rc_{r+1}/\mathcal W)^{1/\beta}\}$. (ii) Since $\sum_r\mu_r=1$,
$\mathcal W=\sum_r\mu_rX|_{\text{gap }r}=\iint|\Phi_1(u-v)|D(u,v)\,d\nu\,d\nu$ with $D(u,v)=\sum_{\text{gaps }r\subset\Lambda(u,v)}\mu_r$ (the mass of
the arc, end particles counted $\frac12$), i.e. $\sum_{i,j}c_ic_j|\Phi_1(q_i-q_j)|(D_{ij}-|q_i-q_j|_{\mathbb Z})=0$. (For general
periodic reflectionless $\nu$ with $M=1$, (a) gives $\iint|\Phi_1|D\le\mathcal W$.) Bound (i) is far from what PLG needs
($\gamma_r\gtrsim\max(c_r,c_{r+1})$).

## 4. Upper bounds on the straddle function do not give (H1) (K.3) [proved]; route [failed]

Let $\frac\beta2<s<\beta$, $\lambda=2^{-1/s}<\frac12$, $C\subset[0,\frac12]$ the self-similar set of two maps of ratio $\lambda$, $\mu_0$ its
natural measure, $\mu=\sum_j\mu_0(\cdot-j)$. Then $\mu(B(x,\rho))\le C\rho^s$ for all $x$, $\rho\le1$, and $\ge c\rho^s$ for
$x\in\operatorname{supp}\mu$ (standard). Pairs crossing $p$ with $2^{-j-1}\le|u-v|_{\mathbb Z}<2^{-j}$ lie in $B(p,2^{-j})^2$, so
$X_\mu(p)\le\sum_{j\ge1}2(2^{(j+1)\beta+1}+C_0)\mu(B(p,2^{-j}))^2\le C\sum_j2^{j(\beta-2s)}<\infty$ uniformly in $p$ (also $X_\mu^\pm$), while
$\iint_{[0,1)^2}|u-v|^{-\beta}d\mu\,d\mu\ge c\sum_j2^{j\beta}\mu\otimes\mu(\{|u-v|<2^{-j}\})\ge c'\sum_j2^{j(\beta-s)}=\infty$ (Abel summation).
Every bound of §3(c)–(f)(i) uses only "$X^\pm\le$ const", so none of them can give (H1): the global variational
information yields exactly the exponent $\beta/2$. This is the obstruction to route (a) of the task.

## 5. The reduction (K.4–K.8)

**Lemma K.4 [proved].** If $\nu$ is 1-periodic with PLG$(M)$, then (H1) holds, $\nu_{\rm na}\le M\,m_1$, and
$|S\cap[0,1)|\ge\nu_{\rm na}([0,1))/M$.

*Proof.* For $t\in S$: $\int_{0<|\tau-t|<1}|t-\tau|^{-\beta}d\nu(\tau)\le\sum_{j\ge0}2^{(j+1)\beta}\nu(\{0<|\tau-t|<2^{-j}\})\le2^\beta M\sum_j2^{-j(1-\beta)}$.
For bounded $I$, $\nu$-a.e. $t\in I$ is in $S$, $|k|\le1$ where $|t-\tau|\ge1$, and $k(0)=0$; so
$\iint_{I^2}|k(t-\tau)|d\nu\,d\nu\le(C_\beta M+\nu(I))\nu(I)$. If $J$ is an open interval, $|J|\le1$, $t\in J\cap S$, then
$J\subset(t-|J|,t+|J|)$ and $\nu_{\rm na}(J)\le\nu(\{0<|\tau-t|<|J|\})\le M|J|$; if $J\cap S=\emptyset$, $\nu(J)=0$. Open sets are
countable disjoint unions of such intervals up to countable ($\nu_{\rm na}$-null) sets; outer regularity gives
$\nu_{\rm na}\le Mm_1$; $\nu_{\rm na}$ is carried by $S$. $\square$

**Lemma K.5 [proved] (discrete approximation).** Let $\nu_\star=\sum_{p\in P}w_p\delta_p+\mu$ be 1-periodic and locally finite, $P$
countable with $P+1=P$, $w_{p+1}=w_p>0$, $\mu=(\nu_\star)_{\rm na}$. Let $P_1\subset P_2\subset\cdots$ be 1-periodic subsets of $P$ with
$\sum_{p\in(P\setminus P_n)\cap[0,1)}w_p\to0$, and $\mu_n$ 1-periodic locally finite with $\int_{[0,1)}\varphi\,d\mu_n\to\int_{[0,1)}\varphi\,d\mu$ for
all continuous 1-periodic $\varphi$. Let $\nu_\star^{(n)}=\sum_{p\in P_n}w_p\delta_p+\mu_n$, $\mathcal I_n$ its energy, $T_n\in\mathcal T$ a
minimizer (Lemma rearr) with $T_n(0)=0$ ($\mathcal I_n(T+c)=\mathcal I_n(T)$). Then along a subsequence $T_n\to T$ pointwise, $T$
minimizes $\mathcal I$, and $\nu_n=(T_n)_\#\nu_\star^{(n)}\to\nu=T_\#\nu_\star$: $\int_{[0,1)}\varphi\,d\nu_n\to\int_{[0,1)}\varphi\,d\nu$ for all
continuous 1-periodic $\varphi$ (equivalently, vaguely on $\mathbb R$).

*Proof.* $|T_n(x)|\le|x|+1$; Helly and a diagonal argument give $T_n\to T$ at every point along a subsequence, $T\in\mathcal T$.
*Step A.* If $T$ is continuous at $x$ and $x_n\to x$ (along any further subsequence), then $T_n(x_n)\to T(x)$, by
$T_n(x-\delta)\le T_n(x_n)\le T_n(x+\delta)$ for large $n$. *Step B (non-atomic part).* Let $\varphi$ be continuous 1-periodic,
$h_n=\varphi\circ T_n$, $h=\varphi\circ T$ (1-periodic, $|h_n|\le\|\varphi\|_\infty$), $D$ the countable discontinuity set of $T$, $\mu(D)=0$.
For $\delta\in(0,\frac14)$, $N\ge1$ let $H^{\delta,N}(x)=\sup\{h_m(y):m\ge N,|y-x|<\delta\}$ and $\bar H^{\delta,N}$ its upper
semicontinuous envelope; $h_m\le H^{\delta,N}\le\bar H^{\delta,N}\le H^{2\delta,N}$ for $m\ge N$. A bounded usc function on $\mathbb T$ is a
decreasing limit of continuous functions, so $\limsup_m\int\bar H^{\delta,N}d\mu_m\le\int\bar H^{\delta,N}d\mu$, and
$\limsup_m\int h_md\mu_m\le\int H^{2\delta,N}d\mu$. For $\delta_k\downarrow0$, $N_k\uparrow\infty$, $H^{2\delta_k,N_k}$ decreases to a limit
$\le h$ on $\mathbb T\setminus D$ (Step A), so $\limsup\int h_md\mu_m\le\int h\,d\mu$ by dominated convergence; with $-\varphi$, equality of
the limits. *Step C (atoms).* $\sum_{p\in P_n\cap[0,1)}w_p\varphi(T_n(p))\to\sum_{p\in P\cap[0,1)}w_p\varphi(T(p))$ by dominated convergence
(every $p$ lies in $P_n$ for large $n$). As $\int_{[0,1)}\varphi\,d(S_\#\rho)=\int_{[0,1)}\varphi\circ S\,d\rho$ for $S\in\mathcal T$ and 1-periodic
$\rho$ (Lemma rearr(a)), B and C give $\nu_n\to\nu$. *Step D.* By Lemma rearr(b), $\mathcal I_n(T_n)=\frac12\iint_{\mathbb T^2}\mathcal V(u-v)\,d\nu_nd\nu_n$;
the masses converge, so $\nu_n\otimes\nu_n\to\nu\otimes\nu$ weakly on $\mathbb T^2$ and $\mathcal I_n(T_n)\to\mathcal I(T)$, $\mathcal V(u-v)$ being
continuous on $\mathbb T^2$. For fixed $S\in\mathcal T$, B–D with $T_n\equiv S$ give $\mathcal I_n(S)\to\mathcal I(S)$. So
$\mathcal I(T)=\lim\mathcal I_n(T_n)\le\lim\mathcal I_n(S)=\mathcal I(S)$. $\square$

**Lemma K.5′ [proved] (PLG passes to limits).** If $\nu_n\to\nu$ as in K.5 and all $\nu_n$ satisfy PLG$(M)$, so does $\nu$.
*Proof.* Let $t\in S$, $0<r<1$, $0<\varepsilon<\min(r,2(1-r))$, $U_\varepsilon=\{\varepsilon<|\tau-t|<r\}$. Since
$\liminf_n\nu_n(B(t,1/k))\ge\nu(B(t,1/k))>0$ for every $k$, there are $t_n\in\operatorname{supp}\nu_n$ with $t_n\to t$. For large $n$,
$U_\varepsilon\subset\{0<|\tau-t_n|<r+\varepsilon/2\}$ with $r+\varepsilon/2<1$, so $\nu(U_\varepsilon)\le\liminf\nu_n(U_\varepsilon)\le M(r+\varepsilon/2)$.
Let $\varepsilon\to0$; for $r=1$ let $r\uparrow1$. $\square$

**Theorem K.6 [conditional on (DG$_\kappa$) for the configurations $\nu_n$].** Let $\nu_\star$ be 1-periodic, locally finite,
satisfying (★), with $(\nu_\star)_{\rm na}=\mu\ne0$, $M_\star=\nu_\star([0,1))$. Let $P_n$ = the first $n$ atoms per period of a fixed
enumeration, $+\mathbb Z$, and $\mu_n=\sum_{i<2^n}\mu(I_{n,i})\sum_j\delta_{x_{n,i}+j}$, $I_{n,i}=[i2^{-n},(i+1)2^{-n})$, $x_{n,i}\in I_{n,i}\setminus P$
(terms with $\mu(I_{n,i})=0$ omitted). Then $|\int_{[0,1)}\varphi\,d\mu_n-\int_{[0,1)}\varphi\,d\mu|\le\omega_\varphi(2^{-n})\mu([0,1))\to0$, so K.5
applies. If every $\nu_n$ satisfies (DG$_\kappa$), then $\nu=T_\#\nu_\star$ satisfies PLG$(4M_\star/\kappa)$, (H1), $\nu$ is
$k$-reflectionless and $\nu(A'')=\mu([0,1))>0$ (Theorem ND), and $\nu_{\rm na}\le(4M_\star/\kappa)m_1$.

*Proof.* $\nu_\star^{(n)}$ is purely atomic with finitely many atoms per period; $\nu_n$ is $k$-reflectionless (Prop minrefl).
By Lemma nomerge, atoms of $\nu_\star^{(n)}$ that are distinct mod 1 have images distinct mod 1, so $T_n$ is strictly increasing
on the atoms and $\nu_n=\sum_rc_r\sum_j\delta_{q_r+j}$, $q\in\Omega_N$, with the weights of $\nu_\star^{(n)}$ in their order and total
$M_n\le M_\star$. (DG$_\kappa$): $\gamma_r\ge\kappa(c_r+c_{r+1})/(2M_n)$. For a particle $q_i$ and $0<r\le1$ the particles in $(q_i,q_i+r)$
are $q_{i+1},\dots,q_j$ with $j<i+N$, and $q_j-q_i\ge\frac{\kappa}{2M_n}\sum_{l=i}^{j-1}(c_l+c_{l+1})\ge\frac{\kappa}{2M_n}\sum_{l=i+1}^jc_l$, so
$\nu_n((q_i,q_i+r))<2M_\star r/\kappa$; with the left side, PLG$(4M_\star/\kappa)$. Conclude by K.5, K.5′, K.4 and Theorem ND
for the minimizer $T$. $\square$

**K.6(b) [proved as an implication; hypothesis open].** If $\sup_n\iint_{[0,1)^2,\,u-v\notin\mathbb Z}|u-v|_{\mathbb Z}^{-\beta}d\nu_nd\nu_n<\infty$,
then $\nu$ satisfies (H1). *Proof.* $K_\varepsilon=\min(|u-v|_{\mathbb Z}^{-\beta},\varepsilon^{-\beta})$ is continuous on $\mathbb T^2$; its diagonal part
is $\varepsilon^{-\beta}\sum_{\rm atoms}c^2$, and $\sum_{P_n}w_p^2+\sum_i\mu(I_{n,i})^2\to\sum_Pw_p^2$ ($\max_i\mu(I_{n,i})\to0$, $\mu$ non-atomic). So the
off-diagonal $K_\varepsilon$-energy of $\nu$ is at most the $\liminf$ of the punctured energies; let $\varepsilon\to0$. Finite punctured
energy per period gives (H1): pairs in $I^2$ at distance $<\frac12$ are counted at most $|I|+1$ times, the others have $|k|\le2^\beta$. $\square$

### 5.1 A discrete maximum principle for the medium (K.7) [proved]

**Lemma K.7.** Let $m>0$ with $K=1/m\in\mathbb Z$, $c_r=k_rm$ with integers $k_r\ge1$, $\sum_rc_r=1$, and let the discrete
configuration $(q,c)$ be $k$-reflectionless. Let $\lambda=\min_s\gamma_s/\mu_s$. If the minimum is attained at a gap $r$ with
$c_r=c_{r+1}=m$, then $\lambda\ge1/(1+m)$. Consequently $\min_s\gamma_s/\mu_s\ge\min\{1/(1+m),\lambda_*\}$, where
$\lambda_*=\min\{\gamma_s/\mu_s:\max(c_s,c_{s+1})>m\}$ ($\min\emptyset=+\infty$).

*Proof.* By Corollary periodic, $E(q_0)=\dots=E(q_{n-1})$; since $\sum_rc_rE(q_r)=\sum_{r,\sigma}c_rc_\sigma\Phi_1(q_r-q_\sigma)=0$ ($\Phi_1$ odd),
$E(q_r)=0$ for all $r$. Subtracting the equations at $q_{r+1}$ and $q_r$:
$$(c_r+c_{r+1})\Phi_1(\gamma)=\sum_{\sigma\ne r,r+1}c_\sigma\,\tau_\gamma(d_\sigma),\qquad\gamma=\gamma_r,\quad d_\sigma=(q_\sigma-q_{r+1})\bmod1\in(0,1-\gamma),\tag{5.1}$$
where $\tau_\gamma(d)=\Phi_1(d)-\Phi_1(d+\gamma)=\int_d^{d+\gamma}\psi$, $\psi=-\Phi_1'=\beta\sum_{n\ge0}[(z+n)^{-1-\beta}+(n+1-z)^{-1-\beta}]$ on $(0,1)$
(Lemma periodic(iii)); indeed $\Phi_1(q_r-q_\sigma)-\Phi_1(q_{r+1}-q_\sigma)=\Phi_1(-d_\sigma-\gamma)-\Phi_1(-d_\sigma)=\tau_\gamma(d_\sigma)$. $\psi$ is positive,
convex (termwise) and symmetric about $\frac12$, so $\tau_\gamma$ is convex on $[0,1-\gamma]$ ($\tau_\gamma''(d)=\psi'(d+\gamma)-\psi'(d)\ge0$) and
symmetric about $h=\frac{1-\gamma}2$ ($\tau_\gamma(1-\gamma-d)=\Phi_1(1-\gamma-d)-\Phi_1(1-d)=\tau_\gamma(d)$), hence $\tau_\gamma(d)=T(\min(d,1-\gamma-d))$ with
$T=\tau_\gamma|_{[0,h]}$ convex and nonincreasing.

Suppose $\lambda<1/(1+m)$, attained at $r$ with $c_r=c_{r+1}=m$, so $\gamma=\lambda m$. For $\sigma\ne r,r+1$ let
$R_\sigma=\sum_{s=r+1}^{\sigma-1}\mu_s$ and $L_\sigma=\sum_{s=\sigma}^{r-1}\mu_s$ (indices increasing mod $n$); $R_\sigma+L_\sigma=1-m$. All gaps have
ratio $\ge\lambda$, so $d_\sigma\ge\lambda R_\sigma$ and $1-\gamma-d_\sigma\ge\lambda L_\sigma$, whence
$\tau_\gamma(d_\sigma)\le T(\phi(R_\sigma))$ with $\phi(x)=\lambda\min(x,1-m-x)$ on $[0,1-m]$; $\phi\le\lambda(1-m)/2\le h$ as $\lambda\le1$. $\phi$ is
concave and $T$ convex nonincreasing, so $T\circ\phi$ is convex. Split $\sigma$ into $k_\sigma$ points of mass $m$ at
$R_\sigma-\frac{c_\sigma}2+(i-\frac12)m$, $i=1,\dots,k_\sigma$ (mean $R_\sigma$); a direct count shows that, over all $\sigma\ne r,r+1$, these points
are exactly $m,2m,\dots,(K-2)m$. Jensen gives
$$\sum_{\sigma\ne r,r+1}c_\sigma\tau_\gamma(d_\sigma)\le m\sum_{j=1}^{K-2}T\bigl(\gamma\min(j,K-1-j)\bigr)=m\Bigl[\sum_{j=1}^{J_R}T(j\gamma)+\sum_{i=1}^{J_L}T(i\gamma)\Bigr],$$
$J_R=\lfloor\frac{K-1}2\rfloor$, $J_L=K-2-J_R$. Since $T(i\gamma)=\Phi_1(i\gamma)-\Phi_1((i+1)\gamma)$, both sums telescope, and (5.1) gives
$2m\Phi_1(\gamma)\le m[2\Phi_1(\gamma)-\Phi_1((J_R+1)\gamma)-\Phi_1((J_L+1)\gamma)]$, i.e. $\Phi_1((J_R+1)\gamma)+\Phi_1((J_L+1)\gamma)\le0$. But
$J_R+1,J_L+1\le\frac{K+1}2$, so both arguments lie in $(0,\lambda\frac{1+m}2]\subset(0,\frac12)$, where $\Phi_1>0$: contradiction. The
consequence: the global minimum is attained either at a gap between two particles of weight $m$ (then it is
$\ge1/(1+m)$) or at a gap counted in $\lambda_*$. $\square$

The comparison configuration in the proof is equally spaced packing at the minimal ratio, which is an exact
equilibrium up to the removed particles near the antipode of the gap; the removed particles would have pushed the
pair together, which is where the contradiction comes from. Numerically the medium is never compressed at all
(ratios $\ge1$, §7).

### 5.2 Reduction to the gaps next to the atoms (K.8) [conditional on (LG$_\kappa$)]

Let $\nu_\star=m_1+\sum_{j\ge1}2^{-j}\sum_{i\in\mathbb Z}\delta_{r_j+i}$, $(r_j)$ an enumeration of $\mathbb Q\cap[0,1)$; (★) holds, $\mu=m_1\ne0$,
$M_\star=2$. Take $P_n=\{r_1,\dots,r_n\}+\mathbb Z$ and $\mu_n=2^{-n}\sum_{i<2^n}\sum_j\delta_{x_{n,i}+j}$ as in K.6. All weights of $\nu_\star^{(n)}$ are
integer multiples of $2^{-n}$ (atoms $2^{-j}=2^{n-j}2^{-n}$, medium $2^{-n}$), $M_n=2-2^{-n}$; after division by $M_n$, $m=2^{-n}/M_n\le\frac13$
and $K=2^{n+1}-1\in\mathbb Z$. The particles of weight $>m$ are exactly the images $T_n(r_j)$, $j<n$.

**(LG$_\kappa$)** *For every $n$, every gap of $\nu_n$ with an endpoint $T_n(r_j)$, $j<n$, has ratio $\ge\kappa$.*

**Theorem K.8.** If (LG$_\kappa$) holds for some $\kappa>0$, then (DG$_{\kappa'}$) holds for every $\nu_n$ with
$\kappa'=\min(\kappa,\frac34)$ (Lemma K.7), and by Theorem K.6 the measure $\nu$ of Theorem ND for this $\nu_\star$ satisfies
PLG$(8/\kappa')$, (H1), $\nu(A'')=1$ per period, and $\nu_{\rm na}\le(8/\kappa')m_1$. Hence (NS) is false; $\nu_{\rm na}$ is absolutely
continuous with bounded density and $S$ is a nowhere dense set of positive length.

## 6. On (LG)/(DG): what is known

* **[proved]** Equal weights: equally spaced is reflectionless (Corollary periodic, symmetry), ratio 1; $n=2$: $\gamma=\frac12$.
* **[proved]** K.2(f)(i): $\gamma_r\ge c(c_rc_{r+1})^{1/\beta}$; not sufficient.
* **[proved]** Continuum form of PLG. For 1-periodic $\nu$ with atoms isolated in $S$: if $\nu_{\rm na}\le M_1m_1$ and both gaps
  of every atom $a$ have length $\ge\kappa w_a$, then PLG$(2M_1+2/\kappa)$. (For $t\in S$, $r\le1$: the non-atomic mass of
  $\{0<|\tau-t|<r\}$ is $\le2M_1r$; the gap of an atom $a\ne t$, $|a-t|<r$, on the side of $t$ lies between $a$ and $t$; a gap faces
  $t$ for at most one atom, its endpoint farther from $t$; so $\sum_a\kappa w_a\le2r$.)
* **K.9 [failed]** Packing comparison at a heavy-atom gap. Take the gap between an atom of weight $W=(2p-1)m$ and a
  particle of weight $m$, at the minimal ratio $\lambda$, $\gamma=p\lambda m$. Splitting and packing as in K.7 (exact
  telescoping with step $p$) bounds the right side of (5.1) by $m[\sum_{i=1}^{p}\Phi_1(i\lambda m)+\sum_{i=p}^{2p-1}\Phi_1(i\lambda m)]$ minus
  positive far terms, against the left side $2pm\Phi_1(p\lambda m)$; for small $\lambda m$ and large $p$ the ratio is
  $\to2^{-\beta}/(1-\beta)>1$ for every $\beta\in(0,1)$, so there is no contradiction. The direct extremal estimate without
  packing loses even more. The actual atom gaps are larger than packing predicts because the image of the medium is
  depleted next to each atom (density $\to0$ at the slab edges); a proof of (LG) must quantify this depletion,
  e.g. through the solution of the model problem "one atom in a medium of unit density on $\mathbb R$" (by dilation
  invariance $g=c_\beta w$ there) together with a comparison principle for clustered atoms.
* **Lemma K.9′ [proved]** (an atom gap is controlled by the non-adjacent gaps). Let all weights be integer multiples
  of $m$, $\sum c=1$, $K=1/m$, and let the particle $q_r$ have weight $W=(2p-1)m$ and both neighbours of weight $m$. Suppose
  gap $r$ has ratio $\lambda$, gap $r-1$ has ratio $\ge\lambda$, and every other gap has ratio $\ge\lambda'$, where $\lambda\le\lambda'\le1$. Then
  $$\lambda\ \ge\ \min\Bigl\{\tfrac14,\ \lambda'\bigl(2-\tfrac1p\bigr)\rho_2(\gamma_r)\Bigr\},\qquad \rho_2(\gamma)=\frac{\gamma\,\Phi_1(\gamma)}{\int_0^{2\gamma}\Phi_1}\ \ge\ \rho_\beta:=\frac{c_\beta}{2^{2-\beta}/(1-\beta)+2C_0}\quad(\gamma\le\tfrac18).$$
  For small $\gamma$, $\rho_2(\gamma)\to2^{\beta-1}(1-\beta)$, so for heavy atoms the bound is $\approx2^\beta(1-\beta)\lambda'$. (Without the restriction
  $\lambda\le\lambda'\le1$: apply the lemma with $\min(1,\lambda')$ if $\lambda\le\min(1,\lambda')$; otherwise $\lambda>\min(1,\lambda')\ge\rho_\beta\min(1,\lambda')$, as
  $\rho_\beta<1$. So in all cases the smaller atom ratio is $\ge\min\{\frac14,\rho_\beta\min(1,\lambda')\}$.)
  *Proof.* If $\gamma=\gamma_r>\frac18$, then $\lambda=\gamma/(pm)\ge2\gamma>\frac14$ ($pm=\mu_r\le\frac12$). Let $\gamma\le\frac18$, so $\gamma\le h=\frac{1-\gamma}2$.
  Use (5.1), $\tau_\gamma=T(\min(d,1-\gamma-d))$ and the splitting of K.7. Now $R_\sigma+L_\sigma=1-pm$, $\mu_{r-1}=pm$, and the gap
  bounds give $d_\sigma\ge\lambda'R_\sigma$, $1-\gamma-d_\sigma\ge\gamma+\lambda'(L_\sigma-pm)$, i.e. $\min(d_\sigma,1-\gamma-d_\sigma)\ge\phi(R_\sigma)$ with
  $\phi(x)=\min\{\lambda'x,\gamma+\lambda'(1-2pm-x)\}$ on $[0,1-2pm]$, concave, $0\le\phi\le\frac12(\gamma+\lambda'(1-2pm))\le\frac12(1-\gamma)=h$
  (as $2\gamma=2\lambda pm\le2\lambda'pm$ and $\lambda'\le1$). The split points are $m,2m,\dots,(K-2p)m$; Jensen gives
  $\sum_{\sigma\ne r,r+1}c_\sigma\tau_\gamma(d_\sigma)\le m\sum_{j=1}^{K-2p}T(\phi(jm))$. Where $\phi(jm)=\lambda'jm$ use
  $\lambda'm\,T(\lambda'jm)\le\int_{\lambda'(j-1)m}^{\lambda'jm}T$; where $\phi(jm)=\gamma+\lambda'(i-1)m$ ($i=K-2p-j+1\ge1$) keep the term $i=1$ and use
  $\lambda'm\,T(\gamma+\lambda'(i-1)m)\le\int_{\gamma+\lambda'(i-2)m}^{\gamma+\lambda'(i-1)m}T$ for $i\ge2$ ($T\ge0$ nonincreasing on $[0,h]$). So the right side of
  (5.1) is $\le\frac1{\lambda'}(\int_0^hT+\int_\gamma^hT)+mT(\gamma)$. Since $\int_h^{h+\gamma}\Phi_1=0$ ($\Phi_1(1-x)=-\Phi_1(x)$), $\int_0^hT=\int_0^\gamma\Phi_1$ and
  $\int_\gamma^hT=\int_\gamma^{2\gamma}\Phi_1$. Hence $(W+m)\Phi_1(\gamma)\le\frac1{\lambda'}\int_0^{2\gamma}\Phi_1+m(\Phi_1(\gamma)-\Phi_1(2\gamma))$, so
  $W\Phi_1(\gamma)\le\frac1{\lambda'}\int_0^{2\gamma}\Phi_1$; with $W=2pm-m=(2-\frac1p)\gamma/\lambda$ this is the claim. For $\gamma\le\frac18$: $\Phi_1(\gamma)\ge c_\beta\gamma^{-\beta}$
  (K.2(b)) and $\int_0^{2\gamma}\Phi_1\le\int_0^{2\gamma}(2x^{-\beta}+C_0)\le(2^{2-\beta}/(1-\beta)+2C_0)\gamma^{1-\beta}$. $\square$

  So an atom gap is never much worse than the gaps not adjacent to that atom: for an atom whose two neighbours
  have the minimal weight, (LG) follows from a lower bound for the ratios of all non-adjacent gaps, and $\lambda'=1$ (the
  numerically observed medium) would give $\kappa\approx2^\beta(1-\beta)$. It does not close the argument: the non-adjacent gaps
  include the gaps of the other atoms, and Lemma K.7 bounds the medium gaps only by $\min\{1/(1+m),\lambda_*\}$, so
  combining K.7 and K.9′ is circular.

## 7. Numerics [numerical] (evidence only; scripts and outputs in `code_K/`, reusing `code_J/qmin.py`)

Ratio as in §1 (total mass normalized to 1); configurations by J's damped Newton method on the convex energy
$E_n$ (unique critical point by Theorem discreteunique, single pass). Field residuals (field at the particles, not
the weighted gradient) are reported where relevant.

* `dg_test.py` → `dg_test_run1.txt`: $\beta\in\{0.3,0.5,0.8\}$, 16 weight families (equal; log-uniform $10^{-3}..1$, $10^{-6}..1$
  in random order; heavy/light clusters; alternating $1,10^{-4}$; geometric $2^{-j}$ ordered and shuffled; 200 equal
  particles + one atom $0.5,0.05,0.005$): minimum $0.763$ ($\beta=0.8$, atom $0.5$); equal weights give 1.
* `dg_test2.py` → `dg_test2_*.txt`: atom $W\in\{0.9,0.5,0.1,0.02\}$ + $n\in\{100,400\}$ equal particles, $\beta\in\{0.1,0.5,0.9,0.97\}$:
  minima $0.971,0.852,0.722,0.698$; log-uniform $10^{-12}..1$, $n=80$: minimum $0.746$ ($\beta=0.97$); J's Cantor scheme
  ($\theta=\frac12$, 12 particles per slab, $L=3,4,5$): $0.878,0.863,0.854$ ($\beta=0.5$), $0.801,0.776,0.759$ ($0.8$),
  $0.756,0.724,0.703$ ($0.97$), always at the heaviest atom. One run ($\beta=0.1$, log-uniform $10^{-12}..1$, trial 1)
  returned ratio $0$ for two particles of weights $9\cdot10^{-11}$, $1.4\cdot10^{-12}$; its field residual $6.5\cdot10^{-9}$
  exceeds the mutual field of these particles ($\sim10^{-10}$), so their positions are not resolved in double precision
  (`dg_refine_random.txt`); excluded.
* `dg_refine.py` → `dg_refine_atom.txt`: atom $W$ + $n=200,400,800,1600$ equal particles (field residuals $\le8\cdot10^{-12}$),
  $2g/W$: $\beta=0.5$: $W=0.5$: $0.860,0.854,0.850,0.848$; $W=0.1$: $0.920,0.884,0.863,0.851$; $W=0.02$: $1.180,1.029,0.945,0.897$;
  $\beta=0.97$: $W=0.5$: $0.712,0.699,0.692,0.687$; $W=0.1$: $0.791,0.739,0.706,0.685$; $W=0.02$: $1.110,0.930,0.823,0.758$.
  Increments shrink by $\approx0.6$ per doubling; extrapolated continuum values $\approx0.84$ ($\beta=0.5$), $\approx0.65$–$0.68$
  ($\beta=0.97$), nearly independent of $W$ for small $W$ (dilation invariance: $g\approx c_\beta W$).
* `check_medium.py` → `check_medium.txt`: gaps between two medium particles: ratio $\ge1.0004$ in all runs ($\beta\in\{0.3,0.8,0.97\}$;
  atom $0.5$ or $0.1$ + 300 particles; Cantor $L=3,4$); atom gaps $0.70$–$0.93$. Suggests $\nu_{\rm na}\le\nu([0,1))m_1$ [open].
* `dgmin_test.py` → `dgmin_test.txt`: the tempting sharper form $\gamma_r\ge\min(c_r,c_{r+1})$ is **false**: ratios down to
  $0.975$ for nearly equal weights ($\beta=0.95$). (Lemma K.7 needs exactly equal minimal weights.)
* `dg_adversarial.py` → `dg_adv_*.txt`: Nelder–Mead over log-weights (6 restarts, 1500 evaluations each) minimizing the
  smallest ratio: $\beta=0.5$, $n=8$: $0.868$; $\beta=0.9$, $n=8$: $0.768$; $\beta=0.9$, $n=14$: $0.741$. The optimizers are a heavy
  atom ($\approx0.5$) next to an extremely light particle, followed by a graded medium — the continuum atom-gap
  configuration; no sign of degeneration.
* `k9p_check.py` → `k9p_check.txt`: the inequality $W\Phi_1(\gamma)\le\frac1{\lambda'}\int_0^{2\gamma}\Phi_1$ of Lemma K.9′ holds on 12 exact equilibria
  (one atom $(2p-1)m$ in $n$ particles $m$, $n\le1600$, $p\le60$); there all non-adjacent ratios are $\ge1$, so $\lambda'=1$, and the
  resulting lower bound vs. the true atom ratio is $0.85$ vs $0.91$ ($\beta=0.3$), $0.70$ vs $0.85$ ($\beta=0.5$), $0.18$ vs $0.71$ ($\beta=0.9$).
* `k8_test.py` → `k8_test_b{0.2,0.5,0.9,0.97}.txt`: the exact discretizations of K.8 (atoms $r_1,\dots,r_n$ in the order
  $0,\frac12,\frac13,\frac23,\frac14,\dots$ with weights $2^{-j}$, one particle $2^{-n}$ per dyadic cell; only the cyclic order of the
  weights matters), $n=2,\dots,11$, field residuals $\le4\cdot10^{-10}$ ($\le10^{-11}$ for $n\ge3$). Minimum ratio over the (LG) gaps
  (= global minimum in every run), $n=8,9,10,11$: $\beta=0.2$: $0.943,0.941,0.940,0.939$; $\beta=0.5$: $0.853,0.847,0.844,0.842$;
  $\beta=0.9$: $0.725,0.713,0.705,0.700$; $\beta=0.97$: $0.702,0.689,0.680,0.674$ (increments shrink by $\approx0.65$ per level),
  always at the atom $\frac12$ next to a medium particle. Medium–medium minimum $\ge1.008$. One-sided PLG constant
  ($\max$ of mass/distance, total mass 1), $n=11$: $2.13,2.37,2.85,2.96$, increments shrinking by $\approx0.6$. Punctured
  energies converge geometrically with ratio $\approx2^{-(1-\beta)}$ (e.g. $\beta=0.5$: $2.169,2.187,2.200,2.209$).
