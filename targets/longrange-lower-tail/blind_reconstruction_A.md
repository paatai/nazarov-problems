Curated by Paata Ivanisvili

# Blind reconstruction A — target `longrange-lower-tail` (N095), level 1

**Level: 1** (statements only: `blind_statements_A.md`). Read: the brief, `targets/ROLES.md`, the N095 and N225 sheets,
`targets/rm-lower-tail/` (`constructor_A.md`, `AUDIT.md`), `targets/kostlan-lower-tail/constructor_A.md` §9, and the
literature (all third-party sources in `/tmp`). No forbidden file was opened and no git history was consulted. Constants are not chased.

## Verdicts

| Claim | Verdict | Main route (section) |
|---|---|---|
| Q1 | **VALID** | `rm-lower-tail` statements that use only $\partial^\alpha q\in L^2$ (superadditivity, NS16 positivity and finiteness); $m=1$ and an independent finiteness bound by a Kac–Rice upper bound (§1, §5) |
| Q2 | **VALID** | the `rm-lower-tail` scheme (truncation $F=F_r+G_r$, stability, Hoeffding over residue classes, Borell–TIS "few bad cubes"); the only change is the variance proxy of the long-range remainder, $\tau_{G_r}^2\lesssim R^m/\Psi_\beta(R)$ (Lemmas 2.1–2.2); $\beta$ enters only there (§2, §3) |
| Q3 | **VALID** | same scheme with a new stability lemma for compact excursion components (Lemma 4.1) and $\nu^+$ by superadditivity, positivity via NS16 Lemma 11 (§4) |
| Q4 | **VALID** | Cameron–Martin in one Gaussian direction (Lemma 5.2) for the flat shift $h=b\mathbf 1_{B(0,2R\rho_S)}$, which raises $F$ by a fixed $H$ on $RS$ at cost $\asymp H^2\Psi_\beta(R)$; Markov with a Kac–Rice bound at the shifted level (Lemma 5.1, Sard on the Gauss map) (§5, §6) |
| Q5 | **VALID** | Q2 + Q4 (§7) |
| Q6 | **VALID** | $q=\mathcal F^{-1}\sqrt p$; variance proxy from a positive spectral majorant (Riesz–Gauss plus Bessel kernels, Schur test); lower bound by a band-limited shift built in Fourier space (§8) |
| Q7 | **VALID** | Borell–TIS: positivity on $R\bar S$ needs a shift of height $\asymp\sqrt{\log R}$, cost $\asymp\Psi_\beta\log R$; the other side from Q2 (§9) |
| Q8 | **INVALID** as stated | published lower tails for non-integrable covariances: Priya (random plane wave, speed $R$), Basu–Dembo–Feldheim–Zeitouni ($m=1$, bounded spectral density), and polynomial lower tails from the Beliaev–McAuley–Muirhead variance bound for regularly varying (long-range) covariances. A restricted version (no stretched-exponential lower tail published for fields with a spectral singularity at $0$) is consistent with my search (§10) |

Nothing found contradicts Q1–Q7. Caveat on Q2: its bound is sharp (Q4, Q5, Q6) for kernels $q\ge a(1+|x|)^{-\beta}$ and for spectral
densities $\asymp|\lambda|^{2\beta-2m}$ near $0$, but not for every kernel satisfying the upper bound (H$_\beta$) (a Gaussian kernel has speed $R^m$).

---

## 0. Setting, notation, and the statements imported from `targets/rm-lower-tail/`

Notation as in the brief: $W$ white noise on $\mathbb R^m$, $F=q*W$, $F(x)=W(q(x-\cdot))$, $\Lambda_t=(-\frac t2,\frac t2)^m$,
$N(g;U)$ = number of components of $g^{-1}(0)$ contained in $U$, $N_S(R;g)=N(g;RS)$. $\Lambda(x,t)=x+[-\frac t2,\frac t2]^m$ (closed),
$\Lambda^\circ(x,t)$ its interior. $\|\cdot\|$ is the $L^2(\mathbb R^m)$ norm, $\sigma^2=\|q\|^2=\operatorname{Var}F(0)$. $\rho_S=\sup_{x\in S}|x|$,
so $R\bar S\subset\bar B(0,R\rho_S)$. $\mathrm{Crit}_\mu(u;A)=\{x\in A:|u(x)|\le\mu,\ |\nabla u(x)|\le\mu\}$. We write
$$\Phi_\beta(R):=R^m/\Psi_\beta(R)=\begin{cases}R^{2m-2\beta},&\frac m2<\beta<m,\\ \log^2R,&\beta=m,\end{cases}\qquad (R\ge e).$$
Throughout, $C,c$ denote constants that may depend on $m,\beta,A,q,\ell,\kappa,S$ but never on $R$; they are not tracked.

**(H$_\beta$) implies the hypotheses of `rm-lower-tail` except the decay.** `rm-lower-tail/constructor_A.md` (verified according to
`rm-lower-tail/AUDIT.md`) works under (W1$_m$) $q\in C^3$, $\partial^\alpha q\in L^2$ for $|\alpha|\le3$; (W2$_m$) $|q|\le A(1+|x|)^{-\beta}$ with
$\beta>m$; (W3) $q\not\equiv0$; and $m\ge2$. Under (H$_\beta$): $q\in C^3$ and $|\partial^\alpha q(x)|^2\le A^2(1+|x|)^{-2\beta}$, which is integrable
because $2\beta>m$; so **(W1$_m$) and (W3) hold**, while (W2$_m$) fails for $\beta\le m$. By the rm file's own accounting (and its audit
record), (W2$_m$) enters only through its covariance estimate (3.2) and its Lemma 5.1 (the row-sum variance proxy). So every statement
listed below, whose proof in the rm file uses only (W1$_m$) and (W3), holds for our $q$. I re-read each of these proofs and found no use
of (W2$_m$), of (3.2) or of the integrability of $q$:

- **[rm 3.1]** (white noise) If $k\in C^{j+1}$ with $\partial^\alpha k\in L^2$ ($|\alpha|\le j+1$), then $k*W$ has a $C^j$ version with
  $\partial^\alpha(k*W)=(\partial^\alpha k)*W$; if $\operatorname{supp}k\subset\bar B(0,a)$, $(k*W)|_E$ is $\mathcal F(E+\bar B(0,a))$-measurable. With the
  cut-off $\chi_r$ ($\chi_r=1$ on $B(0,r)$, supported in $B(0,2r)$): $q_r=q\chi_r$, $k_r=q(1-\chi_r)$, $F_r=q_r*W$, $G_r=k_r*W$; $F=F_r+G_r$;
  restrictions of $F_r$ to closed sets at mutual distance $>4r$ are independent; $K_{G_r}(y)=\int k_r(y+w)k_r(w)\,dw$.
- **[rm 3.2(b)]** $F(x)$ and $\nabla F(x)$ are independent, $\Sigma=\operatorname{Cov}\nabla F(0)=(\langle\partial_iq,\partial_jq\rangle)$ is positive definite, and
  $(F(x),\nabla F(x))$ has a density bounded by $D=(2\pi)^{-(m+1)/2}(\sigma^2\det\Sigma)^{-1/2}$ (only $q\in L^2$, $q\not\equiv0$ is used).
- **[rm 3.3]** (Bulinskaya) for a closed cube $Q$ of side $s\ge1$, $\mu\in(0,1]$, $A_0\ge1$, $\ell\in\mathbb R$:
  $\mathbb P\{\mathrm{Crit}_\mu(F-\ell;Q)\ne\varnothing\}\le\mathbb P\{\sup_Q|\nabla F|>A_0\}+\mathbb P\{\sup_Q\|\nabla^2F\|>A_0\}+2^{m+1}D(s+1)^m(1+A_0\sqrt m)^{m+1}\mu$;
  hence a.s. $\ell$ is a regular value of $F$. *Its proof uses only the density bound $D$ at the centres of small cubes and sup bounds
  for $\nabla F,\nabla^2F$; both are unchanged if $F-\ell$ is replaced by $F+g-\ell$ with a deterministic $g\in C^2$ (a translate of
  $(F(x),\nabla F(x))$ has the same maximal density, and $\nabla g,\nabla^2g$ are bounded on $Q$). So a.s. $0$ is a regular value of
  $F+g-\ell$ on $\mathbb R^m$ for every fixed $g\in C^2(\mathbb R^m)$.* I use it in this extended form ("rm 3.3$'$").
- **[rm 3.5]** For a closed cube $Q$ of side $s\ge1$: $m_r(s):=(\mathbb E\sup_QG_r^2)^{1/2}\to0$ and $\mathbb P\{\sup_Q|G_r|\ge\mu\}+\mathbb P\{\sup_Q|\nabla G_r|\ge\mu\}\to0$
  as $r\to\infty$ (Morrey with $p=2m$; only $\|\partial^\alpha k_r\|\to0$ is used, an $L^2$-tail statement).
- **[rm 3.6]** (Hoeffding over $P$ classes) $X_j\in[0,M]$ with common mean $m_X$, independent within each of $P$ classes:
  $\mathbb P\{\sum_JX_j\le|J|(m_X-t)\}\le e^{-2t^2|J|/(PM^2)}$.
- **[rm 3.7] = Kostlan 9.5** (few bad cubes) in the following form, which is what its proof gives: let $(E_j)_{j\in J}$ be compact sets, $H$ a
  centred Gaussian field with continuous paths, $m_H^2=\max_j\mathbb E\sup_{E_j}H^2$, and
  $$\tau_H^2:=\sup\Bigl\{\operatorname{Var}\sum_{j\in J}a_jH(t_j):\ t_j\in E_j,\ \textstyle\sum_ja_j^2\le1\Bigr\}.$$
  If $\mu\sqrt\delta\ge2m_H$, $\delta\in(0,1]$, then $\mathbb P\{\#\{j:\sup_{E_j}|H|\ge\mu\}\ge\delta|J|\}\le\exp(-\mu^2\delta|J|/(8\tau_H^2))$.
  *Check:* $\Phi=(\sum_j\sup_{E_j}H^2)^{1/2}$ is the supremum of the centred Gaussian process $(a,t)\mapsto\sum_ja_jH(t_j)$ over a
  countable set ($a$ in a countable dense subset of the unit sphere of $\mathbb R^J$, $t_j$ in countable dense subsets of $E_j$), whose
  variance proxy is $\tau_H^2$; Borell–TIS gives $\mathbb P\{\Phi>\mathbb E\Phi+u\}\le e^{-u^2/(2\tau_H^2)}$, $\mathbb E\Phi\le\sqrt{|J|}m_H$, and on the event
  $\Phi\ge\mu\sqrt{\delta|J|}\ge\mathbb E\Phi+\mu\sqrt{\delta|J|}/2$. The rm file then bounds $\tau_H^2$ by the row sum
  $\sigma_H^2=\max_j\sum_k\sup_{E_j\times E_k}|K_H|$ (Schur test); here I bound $\tau_H^2$ directly (§2, §8).
- **[rm 3.8(b)]** $s^m\#\{j:\Lambda(sj,s)\subset K\}\ge\operatorname{vol}K-\sqrt m\,s\operatorname{per}K$ for bounded open convex $K$.
- **[rm 3.9] = Kostlan 9.1** (stability) $u\in C^2$, $g\in C$, $\mu,\lambda>0$, $l=\mu/\lambda$, $\Gamma$ a compact component of $Z(u)$,
  $W_\Gamma=\{\operatorname{dist}(\cdot,\Gamma)<l\}$; if (a) every $x\in W_\Gamma$ has $|u(x)|>\mu$ or $|\nabla u(x)|>\lambda$, and (b) $\sup_{W_\Gamma}|g|<\mu$,
  then the component $A_\Gamma$ of $\{|u|<\mu\}$ containing $\Gamma$ lies in $W_\Gamma$, $Z(u+g)$ has a component $C_\Gamma\subset A_\Gamma$, and
  distinct $\Gamma,\Gamma'$ satisfying (a) have disjoint $A_\Gamma,A_{\Gamma'}$.
- **[rm 3.10]** (counting) for bounded open $U$: (a) locality, $N(u;U)$ depends only on $u|_{\bar U}$; (b) superadditivity over pairwise
  disjoint open subsets; (c) lower semicontinuity of $N(\cdot;U)$ at $u\in C^2$ with $|u|+|\nabla u|>0$ on $\bar U$; (d) measurability of
  $N(\Phi;U)$ for $C^2$ fields with a.s. $|\Phi|+|\nabla\Phi|>0$ on $\bar U$, and of the truncated counts below.
- **[rm 6.1]** $a_\ell(t)=\mathbb EN(F-\ell;\Lambda_t)$ satisfies $a_\ell(t')\ge\lfloor t'/t\rfloor^ma_\ell(t)$; hence
  $\lim_tt^{-m}a_\ell(t)=\sup_tt^{-m}a_\ell(t)\in[0,\infty]$.
- **[rm 6.2]** (mean of truncated counts) for $s\ge8$, $Q=\Lambda(0,s)$, $Q^-=\Lambda^\circ(0,s-2)$,
  $Y=\mathbf 1[\mathrm{Crit}_\mu(F_r-\ell;Q)=\varnothing]\,N(F_r-\ell;Q^-)$, $X=\min(Y,M)$: if $\kappa+7\eta<\nu(\ell)$ there are $s,M\ge\eta s^m,\mu\in(0,\frac12],r_0$
  with $\mathbb EX\ge(\kappa+4\eta)s^m$ for all $r\ge r_0$.
- **[rm 8.1]** $\nu(\ell)>0$. Imported from NS16 (arXiv:1507.02017), for a continuous stationary Gaussian $F$ with spectral measure $\rho$:
  the conditions of its Theorem 1, $(\rho1)$ $\int|\lambda|^4d\rho<\infty$, $(\rho2)$ $\rho$ has no atoms, $(\rho3)$ $\rho$ is not supported on a
  linear hyperplane, $(\rho4)$ there are a finite compactly supported Hermitian measure $\mu$ with $\operatorname{spt}\mu\subset\operatorname{spt}\rho$ and a
  bounded domain $D$ with $\mathcal F\mu<0$ on $\partial D$ and $\mathcal F\mu(u_0)>0$ for some $u_0\in D$; its Appendix C: if $(\rho4)$ fails then
  $\operatorname{spt}\rho$ lies in a quadratic hypersurface; its Lemma 11: if $\mu$ is a compactly supported Hermitian measure with
  $\operatorname{spt}\mu\subset\operatorname{spt}\rho$, then $\mathbb P\{\|F-\mathcal F\mu\|_{C(\bar B)}<\varepsilon\}>0$ for every closed ball $\bar B$ and $\varepsilon>0$.
  *Check:* $d\rho=c|\hat q|^2d\lambda$, $\int|\lambda|^4d\rho=c'\sum_{i,j}\|\partial_i\partial_jq\|^2<\infty$ by (W1$_m$); $\rho$ is absolutely continuous, so $(\rho2)$;
  $\rho\ne0$ by (W3), so $\operatorname{spt}\rho$ has positive Lebesgue measure and lies neither in a hyperplane nor in a quadric: $(\rho3)$, $(\rho4)$.
  Only (W1$_m$), (W3) are used.
- **[rm 8.2]** $\nu(\ell)\le C(q)<\infty$ (NS16 Lemmas 8, 10, §5.8 at level $\ell$; only (W1$_m$), (W3)). I also give an independent proof of
  finiteness, valid for every $m\ge1$, in Lemma 5.1 below.

**The case $m=1$.** The rm file assumes $m\ge2$. I checked that the proofs of rm 3.1–3.10, 6.1, 6.2 are dimension-free for $m=1$: the only
dimension-dependent inputs are Kolmogorov–Chentsov with Gaussian moments of order $2m=2$ (increment bound $|x-y|^{2}=|x-y|^{1+1}$, enough),
Morrey with $p=2m=2>m=1$ (on a unit interval $\sup|\phi|^2\le C\int(\phi^2+\phi'^2)$), and the cube/convex bookkeeping ($S$ is an open interval,
$\operatorname{per}S=2$); for $m=1$ a component of $Z(u)$ of a $C^1$ function with $0$ a regular value is a single point, and the stability lemma is the
statement that a simple zero $x_0$ with $|u'|>\lambda$ on $\{|u|<\mu\}\cap(x_0-l,x_0+l)$ survives a perturbation smaller than $\mu$, which is the
intermediate value theorem plus monotonicity. For rm 8.1, 8.2 with $m=1$ I give direct proofs (§1).

**Classical results used, with their hypotheses.** (i) Borell–TIS (Borell 1975; Tsirelson–Ibragimov–Sudakov 1976): if $(X_t)_{t\in T}$ is
a centred Gaussian process on a countable set $T$ with $\sup_TX<\infty$ a.s., then $\mathbb E\sup_TX<\infty$ and
$\mathbb P\{\sup_TX>\mathbb E\sup_TX+u\}\le e^{-u^2/(2\sigma_T^2)}$, $\sigma_T^2=\sup_T\mathbb EX_t^2$. Used in rm 3.7 and in §9, each time on a countable
index set with a.s. finite supremum by continuity of paths on compacts; it is the only consequence of Gaussian isoperimetry used.
(ii) Sard (equal dimensions): the critical values of a $C^1$ map between $C^1$ manifolds of the same dimension form a null set; used in
Lemma 5.1 for the Gauss map of a $C^2$ hypersurface. (iii) Area formula (Federer 3.2.3; Evans–Gariepy Thm 3.9): for a locally Lipschitz
$\Phi$ on an open $U\subset\mathbb R^m$ with values in $\mathbb R^m$ and Borel $f\ge0$,
$\int_Uf(x)|\det D\Phi(x)|dx=\int_{\mathbb R^m}\sum_{x\in U\cap\Phi^{-1}(y)}f(x)\,dy$; used for $C^1$ maps in Lemma 5.1. (iv) Hadamard's inequality
$|\det M|\le\prod_i|\mathrm{row}_iM|$, Fubini–Tonelli, Fatou, Plancherel, the implicit and inverse function theorems. No Cameron–Martin
theorem is imported: the one-dimensional version needed is proved in Lemma 5.2.

---

## 1. Q1 — VALID

**Claim.** Under (H$_\beta$), for every $\ell$ and bounded open $U$, $N(F-\ell;U)$ is a random variable,
$\nu(\ell)=\lim_tt^{-m}\mathbb EN(F-\ell;\Lambda_t)$ exists, and $0<\nu(\ell)<\infty$.

*Proof.* Measurability: rm 3.3 (a.s. $\ell$ is a regular value of $F$) and rm 3.10(d). Existence of the limit and $\nu(\ell)=\sup_t$:
rm 6.1 (superadditivity and stationarity; no law of large numbers). Finiteness: rm 8.2 for $m\ge2$; independently for all $m\ge1$,
Lemma 5.1 below (with $g\equiv0$) gives $\mathbb EN(F-\ell;U)\le C_q(2+|\ell|)^m\varphi_\sigma((|\ell|-1)_+)\operatorname{vol}U$ ($\varphi_\sigma$ the
$N(0,\sigma^2)$ density), so $\nu(\ell)\le C_q(2+|\ell|)^m\varphi_\sigma((|\ell|-1)_+)<\infty$. Positivity: rm 8.1 for $m\ge2$. For $m=1$: $(F(0),F(1))$ is a nondegenerate
Gaussian vector (if $F(1)=\pm F(0)$ a.s. then $\int|e^{2\pi i\lambda}\mp1|^2|\hat q|^2d\lambda=0$, so $\hat q=0$ a.e., contradicting $q\not\equiv0$),
so $p_1=\mathbb P\{F(0)>\ell>F(1)\}>0$; on this event $F-\ell$ has a zero in $(0,1)\subset\Lambda_3$, so $a_\ell(3)\ge p_1$ and
$\nu(\ell)\ge p_1/3>0$. $\square$

Integrability of $q$ or of the covariance is never used: all inputs are $L^2$ statements about $q$ and its derivatives.

---

## 2. The covariance of the long-range remainder, and the variance proxy

**Lemma 2.1.** Let $\frac m2<\beta\le m$ and $I_\beta(y)=\int_{\mathbb R^m}(1+|y+w|)^{-\beta}(1+|w|)^{-\beta}dw$. There is $C_I=C_I(m,\beta)$ with
$$I_\beta(y)\le C_I\,\kappa_\beta(|y|),\qquad \kappa_\beta(\rho)=\begin{cases}(1+\rho)^{m-2\beta},&\beta<m,\\(1+\rho)^{-m}\log(2+\rho),&\beta=m.\end{cases}$$
Consequently, under (H$_\beta$), $|K_{G_r}(y)|\le A^2C_I\kappa_\beta(|y|)$ for every $r\ge1$ (because $|k_r|\le|q|$).

*Proof.* By Cauchy–Schwarz $I_\beta(y)\le c_{2\beta}:=\int(1+|w|)^{-2\beta}dw<\infty$ ($2\beta>m$), which settles $|y|\le2$. Let $|y|\ge2$ and split
$\mathbb R^m=D_1\cup D_2\cup D_3$, $D_1=\{|w|\le|y|/2\}$, $D_2=\{|y+w|\le|y|/2\}$, $D_3$ the rest. On $D_1$, $|y+w|\ge|y|/2$, so the integral over
$D_1$ is at most $2^\beta(1+|y|)^{-\beta}\int_{|w|\le|y|/2}(1+|w|)^{-\beta}dw$, and the last integral is at most
$|\mathbb S^{m-1}|\int_0^{|y|}(1+\rho)^{m-1-\beta}d\rho\le|\mathbb S^{m-1}|(1+|y|)^{m-\beta}/(m-\beta)$ if $\beta<m$, and $\le|\mathbb S^{m-1}|\log(1+|y|)$ if
$\beta=m$. $D_2$ is the image of $D_1$ under $w\mapsto-y-w$, which preserves the integrand. On $D_3\cap\{|w|\ge2|y|\}$: $|y+w|\ge|w|/2$ and the
integral is at most $2^\beta\int_{|w|\ge2|y|}(1+|w|)^{-2\beta}dw\le2^\beta|\mathbb S^{m-1}|(1+2|y|)^{m-2\beta}/(2\beta-m)$. On $D_3\cap\{|w|<2|y|\}$ the
integrand is at most $(1+|y|/2)^{-2\beta}\le2^{2\beta}(1+|y|)^{-2\beta}$ on a set of volume $\le\omega_m2^m|y|^m$. Summing, and using
$(1+|y|)^{-m}\le(1+|y|)^{-m}\log(2+|y|)/\log2$ in the case $\beta=m$, gives the claim. $\square$

**Lemma 2.2 (variance proxy).** Assume (H$_\beta$). Let $s\ge1$, $R\ge e$, $J\subset\{j\in\mathbb Z^m:\Lambda(sj,s)\subset RS\}$, $E_j=\Lambda(sj,s)$, $r\ge1$.
Then $\tau_{G_r}^2\le\sigma_{G_r}^2:=\max_j\sum_{k\in J}\sup_{x\in E_j,y\in E_k}|K_{G_r}(x-y)|\le C_{RS}\,\Phi_\beta(R)$ with $C_{RS}$ depending on
$m,\beta,A,s,\rho_S$ only (not on $r$, $R$).

*Proof.* $\tau^2\le\sigma^2$ is the Schur test. If $|j-k|_\infty=t\ge2$ then $|x-y|\ge|x-y|_\infty\ge st-s\ge t/2$ for $x\in E_j,y\in E_k$; all centres
$sj$ lie in $B(0,R\rho_S)$, so $t\le T:=2R\rho_S/s$. There are $\le3^m$ indices with $t\le1$ and $n_m(t)\le2m3^{m-1}t^{m-1}$ with
$|j-k|_\infty=t$. Since $\kappa_\beta$ is nonincreasing, Lemma 2.1 gives
$\sigma^2\le A^2C_I\bigl(3^m\kappa_\beta(0)+2m3^{m-1}\sum_{2\le t\le T}t^{m-1}\kappa_\beta(t/2)\bigr)$. For $\beta<m$ the sum is
$\le2^{2\beta-m}\sum_{t\le T}t^{2m-2\beta-1}\le C(1+T)^{2m-2\beta}\le CR^{2m-2\beta}$; for $\beta=m$ it is
$\le2^m\log(2+T)\sum_{t\le T}t^{-1}\le C\log^2R$. $\square$

*Remark (this is where $\beta$ enters).* For $\beta>m$ the same row sum is bounded uniformly in $R$ (rm Lemma 5.1). For $\beta\le m$ it grows
like $\Phi_\beta(R)$, and nothing else in the proof of Q2 changes. The order is exact for $q\ge a(1+|x|)^{-\beta}$: then
$K_{G_r}(y)\ge a^2\int_{|w|,|y+w|\ge2r}(1+|y+w|)^{-\beta}(1+|w|)^{-\beta}dw\ge c\,\kappa_\beta(|y|)$ for $|y|\ge C(r)$, so the row sum (and, by the
numerics of §11, the operator norm) is $\asymp\Phi_\beta(R)$; this Borell–TIS step cannot give more than speed $R^m/\Phi_\beta(R)=\Psi_\beta(R)$, and
Q4 shows that for such $q$ no proof can.

---

## 3. Q2 — VALID

**Theorem 3.1.** Assume (H$_\beta$), $m\ge1$, $\ell\in\mathbb R$, $0<\kappa<\nu(\ell)$ and $S$ bounded open convex with $0\in S$. There are $c>0$, $R_0$ with
$$\mathbb P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\le\tfrac12\exp(-c\,\Psi_\beta(R))\qquad(R\ge R_0).$$
(For $\kappa\le0$ the event is empty.)

*Proof.* This is rm Theorem 7.1 with its Lemma 5.1 replaced by Lemma 2.2; I write it out. Put $\eta=(\nu(\ell)-\kappa)/8>0$ ($\nu(\ell)<\infty$ by Q1)
and take $s,M,\mu,r_0$ from rm 6.2. Put $\delta=\eta s^m/M\in(0,1]$, fix $r\ge r_0$ with $m_r(s)\le\mu\sqrt\delta/2$ (rm 3.5), and $p=\lceil4r/s\rceil+2$.
Let $Q_j=\Lambda(sj,s)$, $Q_j^-=\Lambda^\circ(sj,s-2)$, $J=\{j:Q_j\subset RS\}$, $Y_j=\mathbf 1[\mathrm{Crit}_\mu(F_r-\ell;Q_j)=\varnothing]N(F_r-\ell;Q_j^-)$,
$X_j=\min(Y_j,M)$, $D=\#\{j\in J:\sup_{Q_j}|G_r|\ge\mu\}$. By rm 3.8(b), $\operatorname{vol}(RS)\ge|J|s^m\ge\operatorname{vol}(RS)-\sqrt m\,sR^{m-1}\operatorname{per}S$.

*Deterministic step.* If $\mathrm{Crit}_\mu(F_r-\ell;Q_j)=\varnothing$ and $\sup_{Q_j}|G_r|<\mu$, each component $\Gamma\subset Q_j^-$ of $Z(F_r-\ell)$ satisfies
(a), (b) of rm 3.9 with $u=F_r-\ell$, $g=G_r$, $\lambda=\mu$, $l=1$ ($W_\Gamma\subset\Lambda^\circ(sj,s)$), giving distinct components
$C_\Gamma\subset\Lambda^\circ(sj,s)$ of $Z(F-\ell)$; tiles have disjoint interiors inside $RS$. Hence
$N_S(R;F-\ell)\ge\sum_JX_j-MD$.

*Probabilistic step.* $X_j\in[0,M]$ has mean $\mathbb EX\ge(\kappa+4\eta)s^m$ (rm 6.2, stationarity of $F_r$) and is a function of $F_r|_{Q_j}$; in each
of the $p^m$ residue classes mod $p$ the cubes are at mutual distance $>4r$, so the $X_j$ are independent there (rm 3.1). rm 3.6 with
$t=\eta s^m$: $\mathbb P\{\sum_JX_j\le|J|(\mathbb EX-\eta s^m)\}\le\exp(-2\eta^2s^{2m}|J|/(p^mM^2))$. rm 3.7 with $H=G_r$ ($m_H=m_r(s)$ by
stationarity, $\mu\sqrt\delta\ge2m_H$) and Lemma 2.2: $\mathbb P\{D\ge\delta|J|\}\le\exp(-\mu^2\delta|J|/(8C_{RS}\Phi_\beta(R)))$.

*Conclusion.* Outside both events, $N_S(R;F-\ell)\ge|J|(\kappa+3\eta)s^m-M\delta|J|=(\kappa+2\eta)|J|s^m\ge\kappa\operatorname{vol}(RS)$ once
$R\ge R_2=(\kappa+2\eta)\sqrt m\,s\operatorname{per}S/(2\eta\operatorname{vol}S)$; and $|J|\ge\operatorname{vol}(RS)/(2s^m)$ for $R\ge R_1=2\sqrt m\,s\operatorname{per}S/\operatorname{vol}S$. Hence
for $R\ge\max(R_1,R_2,e)$
$$\mathbb P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\le e^{-c_1R^m}+e^{-c_2R^m/\Phi_\beta(R)}\le2e^{-c_3\Psi_\beta(R)},$$
$c_1=\eta^2s^m\operatorname{vol}S/(p^mM^2)$, $c_2=\mu^2\delta\operatorname{vol}S/(16s^mC_{RS})$, $c_3=\min(c_1,c_2)$, using $\Psi_\beta(R)\le R^m$. Once
$e^{-c_3\Psi_\beta(R)/2}\le\frac14$, the right side is $\le\frac12e^{-(c_3/2)\Psi_\beta(R)}$. $\square$

**Where $\beta$ enters, and sharpness.** Only through Lemma 2.1 in Lemma 2.2, i.e. in the Borell–TIS bound for the number of tiles on
which the long-range remainder $G_r$ is not small. The Hoeffding term has speed $R^m$; the remainder term has speed
$R^m/\Phi_\beta(R)=\Psi_\beta(R)$, which is the bottleneck for every $\beta\le m$. For kernels with $q\ge a(1+|x|)^{-\beta}$ the bound is sharp
up to the constant in the exponent (Q4, Q5), and likewise for spectral densities $\asymp|\lambda|^{2\beta-2m}$ near $0$ (Q6). It is not sharp for
every kernel satisfying (H$_\beta$), which is only an upper bound: a Gaussian kernel satisfies (H$_\beta$) and has speed $R^m$ by `rm-lower-tail`.

---

## 4. Q3 — VALID (excursion sets)

For continuous $u$ and bounded open $U$ let $N^+(u;U)$ be the number of components of $\{u\ge0\}$ contained in $U$, and
$\nu^+(\ell)=\sup_{t>0}t^{-m}\mathbb EN^+(F-\ell;\Lambda_t)$.

**Lemma 4.1 (excursion stability).** Let $u\in C^2(\mathbb R^m)$, $g\in C(\mathbb R^m)$, $\mu,\lambda>0$, $l=\mu/\lambda$, $E$ a compact component of
$\{u\ge0\}$, $W=\{\operatorname{dist}(\cdot,E)<l\}$, $\bar W=\{\operatorname{dist}(\cdot,E)\le l\}$, and assume (a) every $x\in\bar W$ has $|u(x)|>\mu$ or
$|\nabla u(x)|>\lambda$; (b) $\sup_{\bar W}|g|<\mu$. Then the component $A_E$ of $\{u>-\mu\}$ containing $E$ satisfies $A_E\subset W$ and
$A_E\cap\{u\ge0\}=E$; there is $z\in E$ with $u(z)>\mu$; the component $C_E$ of $\{u+g\ge0\}$ containing $z$ is contained in $A_E$; and for two
distinct $E,E'$ satisfying (a), (b), $A_E\cap A_{E'}=\varnothing$, so $C_E\ne C_{E'}$.

*Proof.* *Step 0.* Points of $E$ with $u>0$ are interior to $E$ (a small ball lies in $\{u>0\}$, is connected and meets $E$). So
$\varnothing\ne\partial E\subset Z(u)$ ($E$ is compact and nonempty, $\mathbb R^m$ connected). A component of $Z(u)$ meeting $E$ is a connected subset of
$\{u\ge0\}$ meeting $E$, hence lies in $E$. By (a), $\nabla u\ne0$ on $Z(u)\cap E$, so $Z(u)\cap E$ is a compact $C^2$ hypersurface (a finite set
if $m=1$) with finitely many components $\Gamma_1,\dots,\Gamma_k$, $k\ge1$, each a compact component of $Z(u)$.
*Step 1 (flow).* $O=\{x:|u(x)|<\mu,\ |\nabla u(x)|>\lambda\}$ is open and $X=\nabla u/|\nabla u|^2$ is $C^1$ on $O$, with $Xu=1$, $|X|<1/\lambda$. By rm 3.9
(its (a) holds on $W_{\Gamma_i}\subset W$), $A_i:=A_{\Gamma_i}\subset W_{\Gamma_i}\subset W$, and by (a) $A_i\subset O$. For $x\in A_i$ the maximal integral curve
$\varphi_x$ is defined on $(-\mu-u(x),\mu-u(x))$ and stays in $A_i$: while defined it has $u(\varphi_x(t))=u(x)+t\in(-\mu,\mu)$, it is a connected subset
of $\{|u|<\mu\}$ through $x$, hence in $A_i\subset W$; if it stopped at a finite time $t_+<\mu-u(x)$, then (bounded speed) $\varphi_x(t)\to y$ with
$|u(y)|<\mu$ and $y\in\bar W$, so $|\nabla u(y)|>\lambda$ by (a), $y\in O$, and the curve could be continued — a contradiction; likewise for $t_-$.
*Step 2.* $\pi(x)=\varphi_x(-u(x))$ is a continuous retraction of $A_i$ onto $Z_i:=A_i\cap Z(u)$; so $Z_i$ is connected, contains $\Gamma_i$ and lies in
$Z(u)$, hence $Z_i=\Gamma_i$. For $x\in A_i$ with $u(x)\ge0$, the arc $\{\varphi_x(t):-u(x)\le t\le0\}$ is connected, lies in $\{u\ge0\}$ and contains
$\pi(x)\in\Gamma_i\subset E$, so $x\in E$: $A_i\cap\{u\ge0\}\subset E$. If $x_n\in A_i$, $x_n\to x$ and $u(x)>-\mu$, then $x\in A_i\cup E$: if $|u(x)|<\mu$ a
ball around $x$ lies in $\{|u|<\mu\}$ and meets $A_i$, so $x\in A_i$; if $u(x)\ge\mu$ then eventually $x_n\in A_i\cap\{u\ge0\}\subset E$ and $E$ is closed.
*Step 3.* $B=E\cup A_1\cup\dots\cup A_k$ is open (Step 0: points of $E$ with $u=0$ lie in some $\Gamma_i\subset A_i$), connected, contained in
$\{u>-\mu\}$, and relatively closed there (Step 2). So $B=A_E$; $A_E\subset W$ and $A_E\cap\{u\ge0\}=E$; and $\bar A_E\subset A_E\cup\{u\le-\mu\}$, $\bar A_E\subset\bar W$.
*Step 4.* Let $z$ maximise $u$ on $E$. If $u(z)\le0$ then $E\subset Z(u)$, impossible since by Step 1 points $\varphi_p(t)$, $p\in\Gamma_1$, $0<t<\mu$, have
$u>0$ and lie in $E$. If $0<u(z)\le\mu$, $z$ is interior to $E$, hence a local maximum of $u$, $\nabla u(z)=0$, contradicting (a). So $u(z)>\mu$ and,
by (b), $u(z)+g(z)>0$. *Step 5.* $C_E\cap A_E\ni z$ is open in $C_E$; it is closed in $C_E$: a limit point $x\in C_E$ of $C_E\cap A_E$ lies in
$\bar A_E\subset\bar W$; if $u(x)>-\mu$ then $x\in A_E$; if $u(x)\le-\mu$ then $u(x)+g(x)<0$ by (b), contradicting $x\in C_E$. So $C_E\subset A_E$.
*Step 6.* If $A_E\cap A_{E'}\ne\varnothing$ they are the same component of $\{u>-\mu\}$ and $E=A_E\cap\{u\ge0\}=E'$. $\square$

**Lemma 4.2.** Assume (H$_\beta$) (or only (W1$_m$), (W3)). (i) $N^+(F-\ell;U)$ is a random variable, and if $0$ is a regular value of $u$,
$N^+(u;U)\le N(u;U)$. (ii) $\nu^+(\ell)=\lim_tt^{-m}\mathbb EN^+(F-\ell;\Lambda_t)$ and $0<\nu^+(\ell)\le\nu(\ell)$.

*Proof.* (i) Measurability: as for rm 3.10(c),(d), with Lemma 4.1 in place of rm 3.9: if $u\in C^2$ and $|u|+|\nabla u|>0$ on a compact
neighbourhood of $\bar U$, then by compactness (a) holds there for some $\mu,\lambda$, and for $l\le$ the width of the neighbourhood every
component $E\subset U$ of $\{u\ge0\}$ with $\operatorname{dist}(E,\partial U)>l$ yields a component of $\{v\ge0\}$ inside $U$ whenever
$\sup_{\bar U+\bar B(0,l)}|v-u|<\mu$; letting $l\downarrow0$, $N^+(\cdot;U)$ is lower semicontinuous (sup norm on a compact neighbourhood) at such $u$, so
$N^+(F-\ell;U)$ is measurable on the full-measure event of rm 3.3. Comparison: if $0$ is regular, each component $E\subset U$ of $\{u\ge0\}$ has
$\partial E\ne\varnothing$, and the component of $Z(u)$ through a point of $\partial E$ lies in $E\subset U$; distinct $E$ are disjoint, so this is an
injection into the components of $Z(u)$ contained in $U$. (ii) Superadditivity holds verbatim for $N^+$ (components of $\{u\ge0\}$ contained
in disjoint open subcubes are distinct components contained in the big cube), so the proof of rm 6.1 gives $\lim=\sup$; $\nu^+\le\nu$ by (i).
Positivity, $m\ge2$: in the proof of rm 8.1 take the sign $+$ for every $\ell$: with $h=\mathcal F\mu$, $h(u_0)=a>0$, $h|_{\partial D}\le b<0$ from
NS16 App. C.1, and $\lambda>(|\ell|+1)/\min(a,|b|)$, every continuous $G$ with $\|G-\lambda h\|_{C(\bar D)}<1$ has $G-\ell>0$ at $u_0$ and $<0$ on
$\partial D$, so the component of $\{G\ge\ell\}$ through $u_0$ misses $\partial D$ and lies in $D$; NS16 Lemma 11 makes this event positive for $G=F$, so
$\mathbb EN^+(F-\ell;\Lambda_t)>0$ for $\bar D\subset\Lambda_t$. For $m=1$: $(F(-1),F(0),F(1))$ is nondegenerate (a linear relation would force
$\int|a e^{-2\pi i\lambda}+b+ce^{2\pi i\lambda}|^2|\hat q|^2d\lambda=0$, impossible since the trigonometric polynomial has countably many zeros and $|\hat q|^2d\lambda$ is
absolutely continuous and nonzero), so $\mathbb P\{F(\pm1)<\ell<F(0)\}>0$, and on this event $\{F\ge\ell\}$ has a component in $(-1,1)$. $\square$

**Theorem 4.3 (Q3).** Under the hypotheses of Theorem 3.1, with $0<\kappa<\nu^+(\ell)$:
$\mathbb P\{N^+(F-\ell;RS)<\kappa\operatorname{vol}(RS)\}\le\frac12e^{-c\Psi_\beta(R)}$ for $R\ge R_0$.

*Proof.* Identical to Theorem 3.1 with $N$ replaced by $N^+$, $\nu(\ell)$ by $\nu^+(\ell)$, and rm 3.9 replaced by Lemma 4.1:
- *Mean (rm 6.2 with $N^+$).* Steps (1)–(4) of its proof are unchanged (superadditivity gives $s$; monotone convergence gives $M$; rm 3.3$'$ gives $\mu$;
  rm 3.5 gives $r_0$). On $B=\{\mathrm{Crit}_{2\mu}(F-\ell;Q)=\varnothing,\sup_Q|G_r|<\mu,\sup_Q|\nabla G_r|<\mu\}$, every component $E$ of $\{F\ge\ell\}$ contained in
  $\Lambda^\circ(0,s-4)$ satisfies Lemma 4.1 with $u=F-\ell$, $g=-G_r$, $\mu'=\lambda'=2\mu$, $l=1$ ($\bar W\subset\Lambda(0,s-2)\subset Q$), giving distinct
  components $C_E\subset W\subset Q^-$ of $\{F_r\ge\ell\}$; and $\mathrm{Crit}_\mu(F_r-\ell;Q)=\varnothing$ on $B$. So $\mathbb EX^+\ge(\kappa+4\eta)s^m$.
- *Deterministic step.* Lemma 4.1 with $u=F_r-\ell$, $g=G_r$, $\mu=\lambda$, $l=1$, for components $E\subset Q_j^-$ of $\{F_r\ge\ell\}$ ($\bar W\subset Q_j$) gives
  distinct components $C_E\subset\Lambda^\circ(sj,s)$ of $\{F\ge\ell\}$.
- *Probabilistic step:* verbatim (the $X^+_j$ are functions of $F_r|_{Q_j}$; Lemma 2.2 is about $G_r$ only). $\square$

---

## 5. Two tools for the lower bounds: a Kac–Rice bound at a shifted level, and a one-dimensional Cameron–Martin bound

In this section $q$ only has to satisfy (W1$_m$) and (W3) (so the lemmas apply under (H$_\beta$) and in the setting of Q6).

**Lemma 5.1 (Kac–Rice upper bound at a non-constant level).** Let $U$ be bounded open, $\ell\in\mathbb R$, $g\in C^2(\mathbb R^m)$ deterministic with
$\sup_U(|\nabla g|+\|\nabla^2g\|)\le L$. Then $N(F+g-\ell;U)$ is a random variable and
$$\mathbb EN(F+g-\ell;U)\le C_q\,\bigl(1+L+\sup_U|g-\ell|\bigr)^m\int_U\varphi_\sigma\bigl((|g(x)-\ell|-1)_+\bigr)\,dx,$$
with $C_q$ depending only on $m$, $\sigma$, $\lambda_{\min}(\Sigma)$ and $\mathbb E|\nabla^2F(0)|^2$.

*Proof.* Put $u=F+g-\ell\in C^2$. By rm 3.3$'$, a.s. $0$ is a regular value of $u$; fix such a sample. Measurability: rm 3.10(d).
*Step 1 (tangency points).* For $m=1$ put $\Phi=u$; components are points and $N(u;U)=\#(\Phi^{-1}(0)\cap U)$. For $m\ge2$ and
$e\in\mathbb S^{m-1}$ pick an orthonormal basis $f_2,\dots,f_m$ of $e^\perp$ and put $\Phi_e=(u,\langle f_2,\nabla u\rangle,\dots,\langle f_m,\nabla u\rangle)$,
a $C^1$ map $\mathbb R^m\to\mathbb R^m$. A component $\Gamma\subset U$ of $Z(u)$ is a compact $C^2$ hypersurface (implicit function theorem, and
$\Gamma$ is open in the locally connected $Z(u)$). At a point of $\Gamma$ maximising $\langle x,e\rangle$ over $\Gamma$, $e\perp T_x\Gamma=\nabla u(x)^\perp$,
i.e. $\Phi_e(x)=0$. Components are disjoint, so $N(u;U)\le\#(\Phi_e^{-1}(0)\cap U)$ for every $e$.
*Step 2 (non-degeneracy for almost every direction).* The Gauss map $\mathsf n=\nabla u/|\nabla u|:Z(u)\to\mathbb S^{m-1}$ is $C^1$ on the
$(m-1)$-dimensional $C^2$ manifold $Z(u)$. By Sard's theorem ($C^1$ suffices for maps between manifolds of the same dimension) its
critical values form a null set for the normalised surface measure $\varsigma$, so for $\varsigma$-a.e. $e$ both $\pm e$ are regular values.
For such $e$ and $x\in\Phi_e^{-1}(0)$: $\mathsf n(x)=\pm e$, and in the orthonormal frame $(e,f_2,\dots,f_m)$ the matrix of $D\Phi_e(x)$ is
block lower triangular with diagonal blocks $\partial_eu(x)=\pm|\nabla u(x)|\ne0$ and $(\langle f_i,\nabla^2u(x)f_j\rangle)_{i,j\ge2}$; the latter is
$|\nabla u(x)|$ times the matrix of $d\mathsf n_x:e^\perp\to e^\perp$ ($d\mathsf n_x v=P_{e^\perp}\nabla^2u(x)v/|\nabla u(x)|$ for $v\perp\nabla u(x)$),
which is invertible. So $0$ is a regular value of $\Phi_e$. (For $m=1$, regularity of $0$ for $\Phi=u$ is rm 3.3$'$.)
*Step 3 (area formula).* For a $C^1$ (hence locally Lipschitz) map $\Phi$ on the open set $U$, the area formula (Federer 3.2.3; Evans–Gariepy,
Thm 3.9, applied on an exhaustion of $U$ by compacts) gives $\int_U|\det D\Phi|\mathbf 1\{|\Phi|<\delta\}dx=\int_{|y|<\delta}\#(\Phi^{-1}(y)\cap U)dy$. If $0$
is a regular value, any $k$ zeros in $U$ have disjoint neighbourhoods mapped diffeomorphically onto neighbourhoods of $0$, so
$\#(\Phi^{-1}(y)\cap U)\ge k$ for small $|y|$; hence $\#(\Phi^{-1}(0)\cap U)\le\liminf_nI_n$, $I_n=|B_{1/n}|^{-1}\int_U|\det D\Phi|\mathbf 1\{|\Phi|<\frac1n\}dx$.
*Step 4 (averaging over $e$, Fatou).* $|\det D\Phi_e|$ and $|\Phi_e|$ do not depend on the choice of $f_i$ and are continuous in $(e,x)$, so $I_n(e)$ is
lower semicontinuous in $e$ and jointly measurable in $(\omega,e)$. By Steps 1–3, $N(u;U)\le\liminf_nI_n(e)$ for $\varsigma$-a.e. $e$. Integrating
in $e$ and applying Fatou in $e$ and then in $\omega$ (and Tonelli):
$\mathbb EN(u;U)\le\liminf_n\int\varsigma(de)\int_U|B_{1/n}|^{-1}\mathbb E\bigl[|\det D\Phi_e(x)|\mathbf 1\{|\Phi_e(x)|<\tfrac1n\}\bigr]dx.$
*Step 5 (Gaussian regression).* Fix $e,x$. $V=(F(x),\langle f_i,\nabla F(x)\rangle_{i\ge2})$ is centred Gaussian with covariance
$\operatorname{diag}(\sigma^2,(\langle f_i,\Sigma f_j\rangle))$ (rm 3.2(b)), so its density is at most $(2\pi\lambda_{\min}(\Sigma))^{-(m-1)/2}\varphi_\sigma(v_1)$. Write
$D\Phi_e(x)=M_0+D_g$ with $D_g$ deterministic (rows $\nabla g(x)$, $\langle f_i,\nabla^2g(x)\,\cdot\rangle$), $\|D_g\|\le\sqrt mL$, and $M_0$ the
corresponding matrix built from $\nabla F(x),\nabla^2F(x)$. Gaussian regression: $M_0=\Pi+B(V)$ with $\Pi$ a centred Gaussian matrix independent
of $V$ and $B$ linear, $\|B\|\le C_q$, $\mathbb E\|\Pi\|^2\le C_q$ (by stationarity these do not depend on $x$; they are uniform in $e$). With
$w=(g(x)-\ell,\langle f_i,\nabla g(x)\rangle)$ we have $\Phi_e(x)=V+w$ and
$\mathbb E[|\det D\Phi_e(x)|\mathbf 1\{|\Phi_e(x)|<\delta\}]=\int_{|v+w|<\delta}\mathbb E|\det(\Pi+B(v)+D_g)|\,p_V(v)\,dv.$
By Hadamard's inequality and Hölder with $m$ factors, $\mathbb E|\det(\Pi+M)|\le\prod_i(\mathbb E|\mathrm{row}_i(\Pi+M)|^m)^{1/m}\le C(1+\|M\|)^m$. For
$|v+w|<\delta\le1$: $|v|\le1+|g(x)-\ell|+L$ and $|v_1|\ge(|g(x)-\ell|-1)_+$. Hence the inner quantity in Step 4 is at most
$C_q(1+L+|g(x)-\ell|)^m\varphi_\sigma((|g(x)-\ell|-1)_+)$. $\square$

**Lemma 5.2 (Cameron–Martin in one direction).** Let $h\in L^2(\mathbb R^m)$ be real and $g=q*h$ (a bounded $C^3$ function,
$\partial^\alpha g=(\partial^\alpha q)*h$). Let $\mathcal E$ be a Borel subset of $C^2(\mathbb R^m)$ (topology of local uniform convergence of derivatives
of order $\le2$; a Polish space whose Borel $\sigma$-field is generated by point evaluations). Then
$$\mathbb P\{F\in\mathcal E\}\ \ge\ \mathbb P\{F+g\in\mathcal E\}^2\,e^{-\|h\|^2}.$$

*Proof.* Let $h\ne0$, $\tau=\|h\|$, $e=h/\tau$, $\xi=W(e)\sim N(0,1)$, $g_1=q*e$, so $g=\tau g_1$. Put $F'=F-\xi g_1$, a random element of
$C^2(\mathbb R^m)$. For every $x$, $\operatorname{Cov}(F'(x),\xi)=\langle q(x-\cdot),e\rangle-g_1(x)=0$, and $(F'(x_1),\dots,F'(x_n),\xi)$ is Gaussian; so $F'$ is
independent of $\xi$. Let $A(t)=\mathbf 1_{\mathcal E}(F'+tg_1)$, jointly measurable in $(\omega,t)$. By independence and Fubini,
$\mathbb P\{F\in\mathcal E\}=\mathbb E\int A(t)\varphi(t)dt$ and $\mathbb P\{F+g\in\mathcal E\}=\mathbb E\int A(t)\varphi(t-\tau)dt$ ($\varphi$ the standard normal density).
By Cauchy–Schwarz in $L^2(\varphi\,dt)$, $\int A\varphi(t-\tau)dt\le(\int A\varphi)^{1/2}(\int\varphi(t-\tau)^2/\varphi(t)\,dt)^{1/2}=(\int A\varphi)^{1/2}e^{\tau^2/2}$;
take expectations and use $\mathbb E\sqrt X\le\sqrt{\mathbb EX}$. $\square$

*How the infinite-dimensional white noise is handled.* Only the one Gaussian coordinate $\xi=W(h/\|h\|)$ is shifted; the rest of the noise,
$F'$, is independent of it. No Cameron–Martin theorem on a path space and no isoperimetric inequality are used in the lower bounds. In
the upper bound (Q2) the only Gaussian concentration input is Borell–TIS for the countable family in rm 3.7.

*Events used.* For bounded open $U$ the map $u\mapsto N(u;U)$ is lower semicontinuous on the open set
$\mathcal G_U=\{u:|u|+|\nabla u|>0\text{ on }\bar U\}$ (rm 3.10(c)), so $\tilde N_U:=N(\cdot;U)\mathbf 1_{\mathcal G_U}$ is Borel, and by rm 3.3$'$,
$\tilde N_U(F+g-\ell)=N(F+g-\ell;U)$ a.s. for every fixed $g\in C^2$. So $\{u:\tilde N_{RS}(u-\ell)<k\}$ and $\{u:u>\ell\text{ on }R\bar S\}$ (open) are
admissible sets $\mathcal E$.

---

## 6. Q4 — VALID

**Theorem 6.1.** Assume (H$_\beta$) and $q(x)\ge a(1+|x|)^{-\beta}$ for all $x$. For every $\ell\in\mathbb R$, $\kappa>0$ and $S$ there are $C<\infty$, $R_0$ with
$\mathbb P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\ge\frac14\exp(-C\Psi_\beta(R))$ for $R\ge R_0$.

*Proof.* Let $\rho=\rho_S>0$, $J(t)=\int_{|z|\le t}(1+|z|)^{-\beta}dz$, $L_\beta(t)=t^{m-\beta}$ ($\beta<m$), $\log t$ ($\beta=m$). Polar coordinates give
$cL_\beta(t)\le J(t)\le CL_\beta(t)$ and $J(3t)\le CJ(t)$ for $t\ge4$; note $R^m/L_\beta(R)^2=\Psi_\beta(R)$.
For $H\ge1$ and $R\rho\ge4$ put $h_R=b_R\mathbf 1_{B(0,2R\rho)}$, $b_R=H/(aJ(R\rho))$, $g_R=q*h_R$. For $x\in R\bar S$ ($|x|\le R\rho$):
1. $g_R(x)=b_R\int_{B(x,2R\rho)}q\ge b_R\,a\,J(R\rho)=H$, because $q>0$ and $B(x,2R\rho)\supset B(0,R\rho)$ (the only use of the lower bound on $q$);
2. $|\partial^\alpha g_R(x)|\le b_R\int_{B(0,3R\rho)}|\partial^\alpha q|\le b_RAJ(3R\rho)\le C_3H$ for $|\alpha|\le2$;
3. $\|h_R\|^2=b_R^2\,\omega_m(2R\rho)^m\le C_4H^2R^m/L_\beta(R)^2=C_4H^2\Psi_\beta(R)$ for $R\ge R_1$.

Lemma 5.1 with $U=RS$, $g=g_R$, $L\le C_5H$: since $g_R-\ell\ge H-|\ell|$ on $RS$,
$\mathbb EN(F+g_R-\ell;RS)\le C_q(1+C_6H+|\ell|)^m\varphi_\sigma(H-|\ell|-1)\operatorname{vol}(RS)$ for $H\ge|\ell|+1$. Fix $H=H(\ell,\kappa,q)$ with
$C_q(1+C_6H+|\ell|)^m\varphi_\sigma(H-|\ell|-1)\le\kappa/2$ (possible: polynomial times Gaussian). Markov: $\mathbb P\{N(F+g_R-\ell;RS)<\kappa\operatorname{vol}(RS)\}\ge\frac12$.
Lemma 5.2 with $\mathcal E=\{u:\tilde N_{RS}(u-\ell)<\kappa\operatorname{vol}(RS)\}$: $\mathbb P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\ge\frac14e^{-C_4H^2\Psi_\beta(R)}$. $\square$

*Mechanism.* Raising the field by a constant $H$ on $RS$, with $H$ independent of $R$, makes the expected count an arbitrarily small
multiple of the volume; the Cameron–Martin price of such a raise is $\asymp H^2R^m/L_\beta(R)^2=H^2\Psi_\beta(R)$, because a positive kernel
spreads a flat input over distance $R$ with gain $J(R)\asymp L_\beta(R)$. For $\beta>m$ the gain saturates ($J(\infty)=\int q<\infty$) and the price is
$\asymp R^m$, recovering the volume speed of `rm-lower-tail`.

---

## 7. Q5 — VALID

For $q$ as in Q4 and $0<\kappa<\nu(\ell)$, Theorems 3.1 and 6.1 give, for $R\ge R_0$,
$c\,\Psi_\beta(R)+\log2\le-\log\mathbb P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\le C\Psi_\beta(R)+\log4$; since $\Psi_\beta(R)\to\infty$, $-\log\mathbb P\asymp\Psi_\beta(R)$,
with no logarithmic gap (for $\beta=m$ the logarithm sits inside $\Psi_m(R)=R^m/\log^2R$ on both sides). $\square$

---

## 8. Q6 — VALID (spectral densities)

Setting of Q6: $m/2<\beta<m$, $F$ centred stationary with spectral density $p\ge0$, $p\not\equiv0$, $p\le A|\lambda|^{2\beta-2m}$ on $0<|\lambda|\le1$,
$p\le A|\lambda|^{-2m-7}$ on $|\lambda|\ge1$. Convention: $\hat f(\lambda)=\int f(x)e^{-2\pi i\langle\lambda,x\rangle}dx$, $K(x)=\mathbb EF(x)F(0)=\int p(\lambda)e^{2\pi i\langle\lambda,x\rangle}d\lambda$.

**Lemma 8.1.** $p$ may be taken even. Let $q=\mathcal F^{-1}\sqrt p$. Then $q$ is real, satisfies (W1$_m$) and (W3), and $q*W$ has the law of $F$.

*Proof.* $K$ is real, so $p(-\lambda)=p(\lambda)$ a.e.; then $q$ is real and even. $|\lambda|^k\sqrt p\in L^1\cap L^2$ for $k\le3$: near $0$,
$|\lambda|^k\sqrt p\le\sqrt A|\lambda|^{\beta-m}$ and $p\le A|\lambda|^{2\beta-2m}$ are integrable ($\beta-m>-m$, $2\beta-2m>-m$); at infinity,
$|\lambda|^3\sqrt p\le\sqrt A|\lambda|^{-m-1/2}$ and $|\lambda|^6p\le A|\lambda|^{-2m-1}$. So $q\in C^3$ with bounded $\partial^\alpha q=\mathcal F^{-1}[(2\pi i\lambda)^\alpha\sqrt p]\in L^2$,
and $q\not\equiv0$. The covariance of $q*W$ is $\langle q(x-\cdot),q(y-\cdot)\rangle=\int|\hat q|^2e^{2\pi i\langle\lambda,x-y\rangle}d\lambda=K(x-y)$. $\square$

So all of §0 (rm 3.1–3.10, 6.1, 6.2, 8.1, 8.2), §1, Lemma 4.1–4.2, and §5 apply; only the variance proxy (Lemma 2.2) used (H$_\beta$).

**Lemma 8.2 (variance proxy from a spectral majorant).** Let $s_0=2m-2\beta\in(0,m)$, $N_0=m+\frac72$, and
$$P(\lambda)=eA\,|\lambda|^{-s_0}e^{-|\lambda|^2}+(1+4\pi^2)^{N_0}A\,(1+4\pi^2|\lambda|^2)^{-N_0}.$$
(i) $p\le P$ a.e. (ii) $K_P:=\mathcal F^{-1}P$ satisfies $0<K_P(y)\le C_P(1+|y|)^{m-2\beta}$. (iii) For $r,s\ge1$, $R\ge e$ and $J$, $E_j$ as in Lemma 2.2,
$\tau_{G_r}^2\le C(1+R)^{2m-2\beta}+2\|q\|^2(8r/s+3)^m$.

*Proof.* (i) On $0<|\lambda|\le1$: $p\le A|\lambda|^{-s_0}\le eA|\lambda|^{-s_0}e^{-|\lambda|^2}$. On $|\lambda|\ge1$: $1+4\pi^2|\lambda|^2\le(1+4\pi^2)|\lambda|^2$, so
$A|\lambda|^{-2N_0}\le(1+4\pi^2)^{N_0}A(1+4\pi^2|\lambda|^2)^{-N_0}$.
(ii) Subordination: $|\lambda|^{-s_0}=\Gamma(\frac{s_0}2)^{-1}\int_0^\infty t^{s_0/2-1}e^{-t|\lambda|^2}dt$ and $\mathcal F^{-1}[e^{-u|\lambda|^2}](y)=(\pi/u)^{m/2}e^{-\pi^2|y|^2/u}$. Fubini
is legitimate because $\int_0^\infty t^{s_0/2-1}(1+t)^{-m/2}dt<\infty$ ($s_0<m$), and gives
$k_1(y):=\mathcal F^{-1}[|\lambda|^{-s_0}e^{-|\lambda|^2}](y)=\Gamma(\frac{s_0}2)^{-1}\int_0^\infty t^{s_0/2-1}(\frac\pi{1+t})^{m/2}e^{-\pi^2|y|^2/(1+t)}dt>0$. Splitting at $t=1$ and
using $1+t\le2t$ for $t\ge1$, then substituting $t=|y|^2v$: $k_1(y)\le C(e^{-\pi^2|y|^2/2}+|y|^{s_0-m}\int_0^\infty v^{(s_0-m)/2-1}e^{-\pi^2/(2v)}dv)\le C|y|^{m-2\beta}$
for $|y|\ge1$, and $k_1\le k_1(0)<\infty$. Likewise $(1+4\pi^2|\lambda|^2)^{-N_0}=\Gamma(N_0)^{-1}\int_0^\infty t^{N_0-1}e^{-t}e^{-4\pi^2t|\lambda|^2}dt$ gives
$k_2(y)=\Gamma(N_0)^{-1}(4\pi)^{-m/2}\int_0^\infty t^{N_0-1-m/2}e^{-t-|y|^2/(4t)}dt\in(0,Ce^{-|y|/2}]$ (since $t+|y|^2/(4t)\ge|y|$).
(iii) $G_r=F-F_r$, so $\operatorname{Var}\sum a_jG_r(t_j)\le2\operatorname{Var}\sum a_jF(t_j)+2\operatorname{Var}\sum a_jF_r(t_j)$. First term:
$\operatorname{Var}\sum_ja_jF(t_j)=\int p|\sum_ja_je^{2\pi i\langle\lambda,t_j\rangle}|^2d\lambda\le\int P|\cdots|^2d\lambda=\sum_{j,k}a_ja_kK_P(t_j-t_k)\le\max_j\sum_k\sup_{E_j\times E_k}K_P$
(Schur test, $K_P\ge0$), and the row sum is $\le C(1+R)^{2m-2\beta}$ exactly as in Lemma 2.2. Second term: $K_{F_r}=q_r*\tilde q_r$ vanishes on
$|y|\ge4r$ and $|K_{F_r}|\le\|q\|^2$, so the row sum is $\le\|q\|^2(8r/s+3)^m$. $\square$

**Theorem 8.3 (Q6: Q1, Q2, Q3 with speed $R^{2\beta-m}$).** In the setting of Q6: $0<\nu^+(\ell)\le\nu(\ell)<\infty$, $\nu(\ell)$ is a limit, and for
$\kappa<\nu(\ell)$ (resp. $\kappa<\nu^+(\ell)$) $\mathbb P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\le\frac12e^{-cR^{2\beta-m}}$ (resp. the same for $N^+$), $R\ge R_0$.

*Proof.* Lemma 8.1, §1 and Lemma 4.2 give the constants. In the proofs of Theorems 3.1 and 4.3 replace Lemma 2.2 by Lemma 8.2(iii); $r$ and $s$
are fixed before $R$, so the Borell–TIS exponent is $\ge\mu^2\delta|J|/(16C(1+R)^{2m-2\beta})\ge cR^{2\beta-m}$ for large $R$. $\square$

**Theorem 8.4 (Q6: Q4 with speed $R^{2\beta-m}$).** If moreover $p(\lambda)\ge a|\lambda|^{2\beta-2m}$ for $0<|\lambda|\le\lambda_0$, then for every $\ell$, $\kappa>0$ and $S$,
$\mathbb P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\ge\frac14e^{-CR^{2\beta-m}}$ for $R\ge R_0$. Hence $-\log\mathbb P\asymp R^{2\beta-m}$ for $0<\kappa<\nu(\ell)$.

*Proof.* Now $q$ need not be positive, so the shift is built in Fourier space. Fix $\theta\in C_c^\infty$ real, even, $\theta\ge0$, $\theta\not\equiv0$, with support
in $B(0,\lambda_0/2)$; let $\hat\psi=\theta*\theta$ and $\psi=\mathcal F^{-1}\hat\psi=(\mathcal F^{-1}\theta)^2$: a real Schwartz function with $\psi\ge0$, $\psi(0)=(\int\theta)^2>0$,
$\operatorname{supp}\hat\psi\subset B(0,\lambda_0)$. Take $\varepsilon_0>0$ with $\psi\ge\psi(0)/2$ on $B(0,\varepsilon_0)$, $T=\max(\rho_S/\varepsilon_0,1)$, and for $H\ge1$, $R\ge1$
$$\psi_R(x)=\tfrac{2H}{\psi(0)}\psi\bigl(\tfrac x{RT}\bigr),\qquad \hat h_R=\hat\psi_R/\sqrt p\ \ (:=0\text{ off }\operatorname{supp}\hat\psi_R).$$
$\hat\psi_R$ is supported in $B(0,\lambda_0/(RT))$, where $p\ge a|\lambda|^{2\beta-2m}>0$, so
$\|h_R\|^2\le a^{-1}\int|\hat\psi_R|^2|\lambda|^{2m-2\beta}d\lambda=a^{-1}(\frac{2H}{\psi(0)})^2(RT)^{2\beta-m}\int|\hat\psi(\mu)|^2|\mu|^{2m-2\beta}d\mu=C_6H^2R^{2\beta-m}$.
$h_R$ is real (even real transform), and $q*h_R=\mathcal F^{-1}(\sqrt p\,\hat h_R)=\psi_R$ (Parseval). On $R\bar S$, $|x/(RT)|\le\varepsilon_0$, so $\psi_R\ge H$; and
$|\partial^\alpha\psi_R|\le C_7H$ for $|\alpha|\le2$. Now conclude exactly as in Theorem 6.1 (Lemma 5.1, Markov, Lemma 5.2). $\square$

*Remark.* Theorem 8.4 needs only the lower bound on $p$ near $0$ (no positivity of $q$); conversely Theorem 6.1's positive kernels have
$p=|\hat q|^2$ blowing up at $0$. For sign-changing $q$ under (H$_\beta$) whose $|\hat q|^2$ is bounded near $0$, neither lower bound applies and
I make no claim about sharpness of Q2.

---

## 9. Q7 — VALID

**Theorem 9.1.** For $q$ as in Q4 and every $\ell$: $\mathbb P\{F>\ell\text{ on }R\bar S\}\ge\frac14\exp(-C\Psi_\beta(R)\log R)$ for $R\ge R_0$; hence
$c\Psi_\beta(R)\le-\log\mathbb P\{N_S(R;F-\ell)=0\}\le C\Psi_\beta(R)\log R$.

*Proof.* *Step 1 (the cost of positivity is $\sqrt{\log R}$).* Cover $R\bar S\subset[-R\rho,R\rho]^m$ by $n_R\le(2R\rho+2)^m$ closed unit cubes $Q_i$. By
stationarity and $-F\overset d=F$, $Y_i=\sup_{Q_i}(-F)\overset d=Y_0=\sup_{[0,1]^m}F$. Borell–TIS (centred Gaussian process, a.s. bounded on a countable dense
subset of $[0,1]^m$; conclusion $\mathbb EY_0=:\mu_0<\infty$ and $\mathbb P\{Y_0\ge\mu_0+u\}\le e^{-u^2/(2\sigma^2)}$) and a union bound give
$\mathbb E\max_iY_i\le\mu_0+t+n_R\int_t^\infty e^{-u^2/(2\sigma^2)}du\le\mu_0+\sigma\sqrt{2\log n_R}+\sigma$ with $t=\sigma\sqrt{2\log n_R}$. Let $M_R=\sup_{R\bar S}(-F)\le\max_iY_i$.
Borell–TIS for $M_R$: $\mathbb P\{M_R\ge\mathbb EM_R+\sigma\sqrt{2\log2}\}\le\frac12$. With $H_R=|\ell|+\mu_0+\sigma+\sigma\sqrt{2\log n_R}+\sigma\sqrt{2\log2}\le C\sqrt{\log R}$, any
$g\ge H_R$ on $R\bar S$ gives $\mathbb P\{F+g>\ell\text{ on }R\bar S\}\ge\mathbb P\{M_R<H_R-|\ell|\}\ge\frac12$.
*Step 2.* Take $g=g_R=q*h_R$ from the proof of Theorem 6.1 with $H=H_R$: $g_R\ge H_R$ on $R\bar S$ and $\|h_R\|^2\le C_4H_R^2\Psi_\beta(R)\le C\Psi_\beta(R)\log R$.
Lemma 5.2 with the open set $\mathcal E=\{u:u>\ell\text{ on }R\bar S\}$ gives the first claim.
*Step 3.* $\{F>\ell\text{ on }R\bar S\}\subset\{N_S(R;F-\ell)=0\}\subset\{N_S(R;F-\ell)<\frac12\nu(\ell)\operatorname{vol}(RS)\}$; the last event has probability
$\le\frac12e^{-c\Psi_\beta(R)}$ by Theorem 3.1 ($\nu(\ell)>0$ by Q1). $\square$

*Comparison with the persistence theory of Feldheim–Feldheim–Muirhead (not used).* arXiv:2605.20587 (abstract read; theorems not
checked by me) computes the exact log-asymptotics of persistence for fields with a spectral singularity of order $\alpha\in[0,d)$ at the origin;
our positive kernels have $p=|\hat q|^2$ with singularity order $2m-2\beta\in[0,m)$, and the `rm-lower-tail` audit record reports that
FFM's Theorem 3 with their Example 2(1) gives the exact persistence order $R^{2\beta-m}\log R$ for $\beta<m$ (not checked by me). This matches
Step 2 above. If so, the persistence probability decays at speed $\Psi_\beta\log R$, a factor $\log R$ faster than the
lower tail of the count (speed $\Psi_\beta$, Q5): the cheapest way to lose components is a bounded level shift (Q4), not persistence, which
needs a shift of height $\asymp\sqrt{\log R}$ (entropic repulsion). Whether $\mathbb P\{N_S(R;F-\ell)=0\}$ itself decays at speed $\Psi_\beta$, $\Psi_\beta\log R$
or in between is not decided here; Q7 claims only the two-sided bound with the logarithmic gap.

---

## 10. Q8 — INVALID as stated (literature check)

**Claim.** "No lower-tail bound at any speed for component counts of Gaussian fields with non-integrable covariance was published."

**Counterexamples (published lower-tail bounds, non-integrable covariance).**
1. L. Priya M.E., *Concentration for the nodal component count of Gaussian Laplace eigenfunctions*, arXiv:2012.10302 (journal version
   Ann. Inst. H. Poincaré Probab. Statist. 62 (2026) 1926–1968, as cited in the N225 sheet), **Theorem 1.6**: for a centred stationary
   Gaussian field $F_\nu$ on $\mathbb R^2$ whose spectral measure $\nu$ is a probability measure on the unit circle without atoms,
   $\mathbb P(|N_R(F_\nu)/(\pi R^2)-c_{NS}(\nu)|>\varepsilon)\le Ae^{-a_\nu\varepsilon^{16}/\omega_\nu(1/R)}$, and $\omega_\nu(\delta)\lesssim\delta$ for a bounded density (Remark 1.7):
   a two-sided, hence lower-tail, bound at speed $R$ for the nodal component count. Theorem 1.8 there shows the speed $R$ is sharp for the
   lower tail. The random plane wave (covariance $J_0(2\pi|x|)$, $|J_0(r)|\asymp r^{-1/2}$ on average) has $\int_{\mathbb R^2}|K|=\infty$.
2. R. Basu, A. Dembo, N. Feldheim, O. Zeitouni, arXiv:1709.06760, **Proposition 1.3** ($m=1$, components of the zero set are zeros):
   absolutely continuous paths and a bounded continuous spectral density $p$ with $\int\lambda^2p<\infty$ give
   $\mathbb P(N_X([0,T])-\alpha T\le-\eta T)\le Ce^{-c(\eta)T}$. Integrability of the covariance is not among the hypotheses.
3. D. Beliaev, M. McAuley, S. Muirhead, *A covariance formula for the number of excursion set components of Gaussian fields and
   applications*, Ann. Inst. H. Poincaré Probab. Statist. 61 (2025) 713–745 (arXiv:2303.07823), **Corollary 2(1)**: under their Assumption 1
   ($C^3$ paths; $\partial^\alpha K\to0$ for $|\alpha|\le2$; spectral support containing an open set or a sphere), if the covariance is regularly
   varying with index $\beta'\in(0,d)$ — e.g. the Cauchy covariances $(1+|x|^2)^{-\beta'/2}$, exactly the non-oscillating long-range class of
   this target — then $\operatorname{Var}N_\star(R)\le cR^{2d-\beta'}L(R)$ for level- and excursion-set counts. With the Nazarov–Sodin law of large
   numbers in mean, Chebyshev gives $\mathbb P\{N_\star(R)<(c_\star-\varepsilon)\operatorname{vol}\}\le C_\varepsilon R^{-\beta'}L(R)$: a published lower-tail bound at
   polynomial speed (an immediate consequence of published results rather than a stated theorem).
4. Context: NS16 §1.6.3 notes that the exponential concentration of NS09 for random spherical harmonics "is interesting since this model
   has slowly decaying correlations" (a field on $\mathbb S^2$, not on $\mathbb R^m$).

**Bounds that do need fast (integrable) decay**, for contrast: Beliaev–Muirhead–Rivera arXiv:1811.08169, Corollary 1.6 (lower concentration
for super-additive topological counts; under $|K(x)|\le c|x|^{-\alpha}$ the bound is $c_4s^{2d-\alpha+\delta}$, informative only for $\alpha>2d$);
Rivera–Vanneuville (1711.05009), Theorem 1.4, and the discussion in Beliaev–Muirhead–Wigman (1901.09000, after Definition 1.4: decay
$|x|^{-3d-\delta}$ suffices); McAuley arXiv:2601.04002, §1 ("Concentration bounds"), summarises the same picture; Ancona–Letendre
arXiv:2007.03240 (EJP 26 (2021)), Theorem 1.6 (central moments of order $R^{p/2}$ for the zeros of a stationary process on $\mathbb R$, hence
polynomial tails by Markov) assumes $\sup_{|x|\ge\eta,\,l\le p}|\kappa^{(l)}(x)|=o(\eta^{-4p})$, an integrable decay.

**What survives.** For stationary fields on $\mathbb R^m$ with non-oscillating, non-integrable covariance (spectral singularity at $0$, as in
Q2–Q7), I found only the polynomial lower tail of item 3; no stretched-exponential lower-tail bound (speed $R^{2\beta-m}$ or any power) for
a component count in this class. So the restricted statement "no lower-tail bound at a stretched-exponential speed was published for
component counts of fields with a spectral singularity at the origin" is consistent with my searches, but the claim as written (any speed,
any non-integrable covariance) is false.

**Searches done** (arXiv API, 21 Dec 2026): identifier look-ups 1709.06760, 2012.10302, 2007.03240, 2303.07823, 1908.10708, 2601.04002,
2605.20587; full-text abstract queries `abs:"long-range" AND abs:"nodal" AND abs:"components"`; `abs:"spectral singularity" AND abs:Gaussian`;
`abs:"long-range dependence" AND abs:"zeros" AND abs:"Gaussian"`; `abs:"long range" AND abs:"excursion" AND abs:"components"`;
`abs:"number of zeros" AND abs:"long-range"`; `abs:"lower tail" AND abs:"nodal"` (no hits); `abs:"component count" AND abs:"Gaussian"`;
`abs:"non-integrable" AND abs:"Gaussian field"`; `abs:"crossings" AND abs:"long memory"`; `abs:"fluctuations" AND abs:"excursion sets" AND
abs:"planar"`. Read in full or in the relevant sections: 2012.10302 (§1), 1709.06760 (§1–2.1), 2303.07823 (§1), 1811.08169 (§1.3),
1901.09000 (§1), 1507.02017 (§1.6), 2601.04002 (§1), 2007.03240 (abstract, §1.2). Not checked: 2005.11830 (title hit only), the journal
versions of 1709.06760 and 2012.10302, the theorems of 2605.20587 (abstract only).

---

## 11. Numerics (evidence only)

`code_blind_A/covariance_checks.py` (numpy/scipy, $m=1$, $q=(1+|x|)^{-\beta}$, run with `nice -n 10`, 2 threads, about 7 s); output in
`code_blind_A/output.txt`. Three checks, for $\beta\in\{0.6,0.75,0.9,1\}$:
1. Lemma 2.1: $I_\beta(y)/\kappa_\beta(y)$ for $y=10,\dots,10^4$ increases to the exact limit $\int|t|^{-\beta}|1+t|^{-\beta}dt=2B(1-\beta,2\beta-1)+B(1-\beta,1-\beta)$
   (and $4$ for $\beta=1$), e.g. $17.65$ vs $17.90$ at $\beta=0.6$; bounded, as claimed. Convergence is slow for $\beta$ near $1$ ($24.5$ vs $40.4$ at
   $\beta=0.9$), as expected from the correction $y^{-(1-\beta)}$.
2. Lemma 2.2 and its sharpness: for the matrix $(K(j-k))_{|j|,|k|\le R}$, $R=125,\dots,2000$, both the largest eigenvalue (power iteration
   with Toeplitz products) and the maximal row sum, divided by $\Phi_\beta(R)$, are bounded and increase towards the predicted row-sum
   constant (e.g. $\beta=1$: $3.86/4.06$, limit $4$; $\beta=0.6$: $41.2/42.4$, limit $44.8$). The largest eigenvalue is $\approx0.95$ times the row sum:
   for a positive kernel the variance proxy is really of order $\Phi_\beta(R)$, so the Borell–TIS step cannot give more than speed $\Psi_\beta$.
3. Theorem 6.1: the Cameron–Martin cost of the flat shift that makes $q*h_R\ge1$ on $[-R,R]$, divided by $\Psi_\beta(R)$, converges to
   $4(1-\beta)^2/(3^{1-\beta}+1)^2$ ($\beta<1$) and to $1$ ($\beta=1$) for $R=10^2,\dots,10^6$.

---

## Progress log (PT)
- 09:14 skeleton created (brief, ROLES.md, N095 sheet, rm-lower-tail constructor and audit read).
- 09:14–09:20 literature fetched into /tmp (BDFZ, Ancona–Letendre, BMM; FFM abstract only; Priya, McAuley and NS16 already there);
  arXiv searches for Q8; counterexamples found.
- 09:28 sections 0–4 (imports, Q1, covariance lemma, Q2, Q3) written and saved.
- 09:28–09:32 re-read the exact statements used for Q8 (Priya Thm 1.6/1.8, BDFZ Prop 1.3, BMM Assumption 1 and Cor 2, BMR Cor 1.6,
  BMW Def 1.4, NS16 §1.6.3, McAuley §1) and the N225 sheet.
- 09:33 sections 5–9 (Kac–Rice and Cameron–Martin lemmas, Q4, Q5, Q6, Q7) saved.
- 09:35 section 10 (Q8) saved.
- 09:36 numerics run (`code_blind_A/`, 7 s, 2 threads, nice 10); section 11 saved.
- 09:38 verdict table filled in; proof-reading pass started.
- 09:40–09:44 proof-reading done: exact statements of the NS16 conditions and Lemma 11 and of the classical results added to §0;
  Ancona–Letendre hypothesis and the FFM comparison made precise; read-access record checked (only allowed files opened). Finished.
