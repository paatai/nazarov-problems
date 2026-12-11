# Blind statements N (fourteenth pass) — reflectionless-products (N060)

Curated by Paata Ivanisvili

Level 1 blind reconstruction: prove each statement R1–R7 yourself. You may use the verified (unmarked) results of the FINAL paper
`paper/reflectionless-products/main.tex` (version 11) as black boxes, citing exact numbers/labels — in particular the definition of
$k$-reflectionless measures (§2), the window field $W^\Omega$ (eq:WOmega), Proposition WI **only in its verified case** (windows whose two
endpoints have finite upper density; see the text after Proposition WI and Remark blindroutes(b)), Theorem F, Lemma PLG, Lemma PLGlimit,
and Section 18. Results marked † or ‡ are not black boxes. Standard analysis (Lebesgue–Besicovitch differentiation, Helly, elliptic
regularity for pseudodifferential operators with elliptic symbols, Schoenberg's theorem) may be cited with exact hypotheses. Do not open
`constructor_N.md`, `code_N/`, `audit_hostile_N.md`, `AUDIT.md`, `NOTE.md` or `STATE.md`. Report for each statement: PROVED (with your
proof), PROVED WITH CORRECTION (state the correction), NOT RECONSTRUCTED (what is missing), or FALSE (counterexample).

## Setting and notation

$0<\beta<1$, $k(t)=\operatorname{sign}(t)|t|^{-\beta}$, $\kappa_\beta=(1-\beta)^{1/\beta}$, $V(z)=-|z|^{1-\beta}/(1-\beta)$, $\psi(z)=\beta|z|^{-1-\beta}$.
$\nu$ is a $k$-reflectionless measure on $\mathbb R$ (restricted growth, paper §2), **not periodic in general**, not a single atom; no (H1).
A point $e$ has *finite upper density* if $\nu([e-h,e+h])\le Mh$ for $0<h\le h_0$. A *good window* is $\Omega=(a,b]$ with both endpoints of finite
upper density. $c$ is the constant of Proposition WI. For a good window: $U(s)=cs-\int_a^sW^\Omega(u)\,du$ on $[a,b]$ and
$E_\Omega(T)=\frac12\iint_{\Omega^2}V(T(x)-T(y))\,d\nu(x)\,d\nu(y)+\int_\Omega U(T(x))\,d\nu(x)$ for nondecreasing $T:\Omega\to[a,b]$.
$m=\nu(\Omega)$, $F(x)=\nu((a,x])$, $Q$ the quantile function of $\nu|_\Omega$ on $(0,m)$; for an atom $p_j\in\Omega$ of weight $w_j$, $J_j=(F(p_j-),F(p_j))$.
**Discrete window problem** for a partition $\mathcal P$ of $(0,m)$ into intervals $I_1<\dots<I_N$ of lengths $c_i$: minimize
$E_{\mathcal P}(q)=\frac12\sum_{i\ne l}c_ic_lV(q_i-q_l)+\sum_ic_iU(q_i)$ over $K_N=\{a\le q_1\le\dots\le q_N\le b\}$; forces
$F_i(q)=\sum_{l\ne i}c_lk(q_i-q_l)+W^\Omega(q_i)$.

## R1 (window minimality)
For every good window $\Omega$, $W^\Omega$ is finite, continuous and strictly decreasing on $[a,b]$, and for every nondecreasing $T:\Omega\to[a,b]$,
$E_\Omega(T)\ge E_\Omega(\mathrm{id})$, with equality if and only if $T=\mathrm{id}$ $\nu$-a.e. on $\Omega$.

## R2 (discrete window problems)
(a) $E_{\mathcal P}$ has a unique minimizer $q^{\mathcal P}$ on $K_N$; it is strictly ordered; $F_i=c$ if $a<q_i<b$, $F_1\le c$ if $q_1=a$, $F_N\ge c$ if $q_N=b$.
(b) (Comparison without pinning.) If $\rho\in K_N$ is strictly ordered and $F_i(\rho)\ge c$ for every $i$ with $\rho_i>a$, then $\rho\le q^{\mathcal P}$
componentwise; if $F_i(\rho)\le c$ for every $i$ with $\rho_i<b$, then $\rho\ge q^{\mathcal P}$.
(c) (Convergence.) If, for $n\ge j$, $J_j$ is contained in a cell $J^{(n)}_j$ of $\mathcal P_n$ with $|J^{(n)}_j|\to w_j$, and the largest length of the other
cells tends to $0$, then the empirical measures $\sum_ic_i\delta_{q^{\mathcal P_n}_i}$ converge weakly to $\nu|_\Omega$ on $[a,b]$, and the particle carrying
$J^{(n)}_j$ tends to $p_j$.

## R3 (monotone harmonic measure in a window)
Let $N\ge2$, $a<q_1<\dots<q_N<b$, $c\in(0,\infty)^N$, $\lambda\ne0$ a positive measure on $(-\infty,a]\cup[b,\infty)$ with $\int(1+|x|)^{-1-\beta}d\lambda<\infty$, and
$r\in\{1,\dots,N-1\}$. Conductances $C_{\sigma l}=c_\sigma c_l\psi(q_\sigma-q_l)$ ($\sigma\ne l$) and $C_{\sigma G}=c_\sigma\int\psi(q_\sigma-x)\,d\lambda(x)$ to a ground node $G$
with $\eta_G=0$. Let $\eta$ solve $\sum_{l\ne\sigma}C_{\sigma l}(\eta_\sigma-\eta_l)+C_{\sigma G}\eta_\sigma=0$ for $\sigma\ne r,r+1$, $\sum_\sigma C_{\sigma G}\eta_\sigma=0$, and
$\eta_{r+1}-\eta_r=1$. Then $\eta$ exists, is unique, and $\eta_{r+1}>\eta_{r+2}>\dots>\eta_N>0>\eta_1>\eta_2>\dots>\eta_r$.

## R4 (merging never shrinks the other gaps, in a window)
Let $\Omega$ be a good window, $\mathcal P$ a partition with $N\ge3$ cells, $r$ an index, and $\mathcal P'$ the partition with $I_r,I_{r+1}$ merged. Then
every gap between consecutive particles $\sigma,\sigma+1\notin\{r,r+1\}$ is at least as large in $q^{\mathcal P'}$ as in $q^{\mathcal P}$ (no assumption that
particles stay away from $a$ and $b$). Consequently merging a block of consecutive cells does not decrease any gap between consecutive
particles outside the block.

## R5 (the continuum window equilibrium)
$\mathcal E(\mu)=\frac12\iint V(x-y)\,d\mu\,d\mu+\int U\,d\mu$ has a unique minimizer $\mu_{\rm eq}$ among positive measures of mass $m$ on $[a,b]$; it has no
atoms; its support is an interval $[\alpha,\alpha']$ with $\alpha<\alpha'$; on $(\alpha,\alpha')$ it has a $C^\infty$ density; and for partitions with mesh $\to0$
the discrete window minimizers converge to it (their quantile functions converge to that of $\mu_{\rm eq}$ almost everywhere).

## R6 (no singular continuous part)
(a) If $\Omega=(a,b]$ is a good window and $a<a'<b'<b$ with $\nu((a,a'))>0$ and $\nu((b',b])>0$, then $\nu_{\rm na}\le C\,m_1$ on $(a',b')$ for a
finite $C$ (depending on $\nu$, $\Omega$, $a'$, $b'$).
(b) Consequently, for every $k$-reflectionless $\nu$, $\nu_{\rm na}$ is absolutely continuous with respect to $m_1$, with a locally bounded density
near every point $x$ such that $\nu$ charges every left and every right neighbourhood of $x$; in particular no $k$-reflectionless measure
has a nonzero singular continuous part.

## R7 ((H1) near a two-sided point reduced to the atoms)
Let $x$ be a point such that $\nu$ charges every left and every right neighbourhood of $x$. Then (H1) holds on some neighbourhood of $x$
if and only if $\sum_{j\ne l:\,p_j,p_l\in I}w_jw_l|p_j-p_l|^{-\beta}<\infty$ for some open interval $I\ni x$ (the sum over pairs of distinct atoms of $\nu$ in $I$).
