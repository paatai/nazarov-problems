STATUS (2026-12-09 07:53 PT): closed for now — constructor A (audited: valid, nothing substantive new) and constructor B (unaudited reformulations; ML1 failed). N174 'no progress'. Missing: MLB or ML1.
# N174 / P096-Q1 — A probabilistic proof of the conditional-gauge upper bound (reverse Jensen)

Author: Curated by Paata Ivanisvili. Status of this note: first pass by the note-writer (December 2026). Literature status of the
question: STILL OPEN (openness check 2026-12-06, re-checked 2026-12-09, see §3.5). The claims ledger is in §8; every claim is tagged.
Nothing here is audited yet.

## 1. Source (verbatim, exact location)
M. Frazier, F. Nazarov, I. Verbitsky (FNV), *Global estimates for kernels of Neumann series and Green's functions*, J. London Math.
Soc. (2) 90 (2014), 903–918, DOI 10.1112/jlms/jdu057, arXiv:1403.3945 (OpenAlex W2128340447). §1, after Theorem 1.2, pp. 5–6 of
arXiv v1; source TeX `data/src/P096/main.tex`, lines 270–290. In the quote (1.7) = lower bound, (1.8) = upper bound, (1.9) = the
probabilistic formula, (1.10) = the displayed inequality.

> When $\alpha=2$, there is a precise probabilistic formula $\mathcal G(x,y)/G(x,y)=E_{x,y}[e^{\int_0^\zeta q(X_t)dt}]$ (1.9), where
> $X_t$ is the Brownian path, with properly rescaled time, starting at $x$, and $E_{x,y}$ is the conditional expectation conditioned
> on the event that $X_t$ hits $y$ before exiting $\Omega$, and $\zeta$ is the time when $X_t$ first hits $y$. [...] This
> probabilistic approach yields the lower bound (1.7) with $c=1$, by applying Jensen's inequality in (1.9). On the other hand, the
> upper estimate (1.8), which can be rewritten as
> $$E_{x,y}\big[e^{\int_0^\zeta q(X_t)dt}\big]\le e^{C\,E_{x,y}[\int_0^\zeta q(X_t)dt]},\qquad(1.10)$$
> seems to be new. It would be interesting to see if it has a probabilistic proof.

FNV also write (p. 5): "Our upper estimate is new even in the classical case $\alpha=2$; the lower estimate is known for
$0<\alpha\le 2$ in the cases (1)–(4)".

## 2. Precise statement, notation, normalisations
* $\Omega\subseteq\mathbb R^n$ open connected, $n\ge2$, with a Green function. $G$ = Green function of $-\Delta$ on $\Omega$ (FNV's
  $G^{(2)}$). $X$ = Brownian motion with generator $\Delta$ (i.e. $X_t=B_{2t}$, $B$ standard), killed on leaving $\Omega$; then
  $E_x\int_0^{\tau_\Omega}f(X_t)dt=\int_\Omega G(x,z)f(z)dz$. (This is FNV's "properly rescaled time".)
* $q\ge0$, $q\in L^1_{\rm loc}(\Omega)$, $d\omega=q\,dx$, $Tf=\int G(\cdot,z)f(z)\,d\omega(z)$, $\|T\|=\|T\|_{L^2(\omega)\to L^2(\omega)}$.
  Equivalently $\|T\|$ is the best constant in the trace inequality $\int\varphi^2q\le\|T\|\int|\nabla\varphi|^2$,
  $\varphi\in C_c^\infty(\Omega)$; so $\|T\|<1$ iff $-\Delta-q\ge(1-\|T\|)(-\Delta)$ in the form sense.
* $G_1=G$, $G_{j+1}(x,y)=\int G_j(x,z)G(z,y)\,d\omega(z)$, $\mathcal G=\sum_{j\ge1}G_j$ (minimal Green function of $-\Delta-q$).
* $P^y_x$, $E^y_x$ ($=E_{x,y}$): Doob $h$-transform of $X$ with $h=G(\cdot,y)$ started at $x\ne y$ ("Brownian motion conditioned to
  converge to $y$"); lifetime $\zeta<\infty$ a.s., $X_{\zeta-}=y$. Transition density $p^\Omega_t(x,z)G(z,y)/G(x,y)$; occupation density
  $G(x,z)G(z,y)/G(x,y)$.
* $Y:=\int_0^\zeta q(X_t)dt$ (FNV's "$X$"; we write $Y$ to avoid a clash with the path). $m=m(x,y):=E^y_xY$.
* Conditional gauge $u_y(x):=E^y_x[e^Y]$. Unconditioned gauge $g(x):=E_x[e^{\int_0^{\tau_\Omega}q(X_t)dt}]$.
* Kato-type quantities: $\theta:=\sup_x E_x\int_0^{\tau_\Omega}q(X_t)dt=\sup_x Gq(x)=\|T1\|_\infty$ (unconditioned);
  $M_y:=\sup_xE^y_xY$, $M:=\sup_yM_y=\sup_{x,y}G_2(x,y)/G(x,y)$ (conditional).

**Target statement (S).** If $G$ is quasi-metrically modifiable with constant $\kappa$ and $\|T\|<1$, then for all $x\ne y$
$$E^y_x[e^Y]\le\exp\big(C\,E^y_xY\big),\qquad C=C(\Omega,\|T\|)\ \ (\text{really }C(\kappa,\|T\|)).$$
Equivalently $\mathcal G\le G\exp(CG_2/G)$. The question asks for a *probabilistic proof* of (S). (S) itself is a theorem (FNV).

**Interpretation fixed here.** "Depending only on $\Omega,\alpha,\|T\|$" is read as: uniform over all $q\ge0$ with a given bound
$\|T\|\le\rho<1$, and over all $x,y$. Partial targets (weaker): (S$_\theta$) the same with $C=C(\Omega,\theta)$ under $\theta<1$
(note $\theta<1\Rightarrow\|T\|\le\theta$ by Schur's test, since $T1\le\theta$ and $T$ is symmetric); (S$_q$) with $C=C(\Omega,q)$.

## 3. Known results
### 3.1 Analytic theorems (FNV), verified in the TeX
* **Thm 1.1** ($\sigma$-finite $(\Omega,\omega)$, quasi-metric kernel $K$, i.e. $K$ symmetric and $d=1/K$ satisfies
  $d(x,y)\le\kappa(d(x,z)+d(z,y))$): $K e^{cK_2/K}\le\sum_jK_j$ with $c=(4\kappa^2)^{-1}$ (Lemma 2.3, no norm assumption), and, if
  $\|T\|<1$, $\sum_jK_j\le Ke^{CK_2/K}$ with $C=C(\kappa,\|T\|)$. Proof: Ptolemy and inverse-Ptolemy inequalities, a pointwise
  estimate for chains $z_1,\dots,z_{j-1}$ via the future minima $\Phi(m)=\min_{k\ge m}F(z_k)$ of $F(z)=D(x,z)/D(y,z)$ ($D$ a
  quasi-metric with constant 1, $D^\beta\le d\le CD^\beta$), and the $L^2$ bound $\langle f,T^kf\rangle\le\|T\|^k\|f\|^2$ with
  $f=(d(x,\cdot)d(y,\cdot))^{-1/2}$, $\|f\|^2_{L^2(\omega)}=K_2(x,y)$. Explicitly
  $K_j\le(2\kappa)^2K_2\sum_{\ell=0}^{j-2}\binom{j-2}{\ell}(\tau^\beta\alpha^{-1})^{j-2-\ell}\frac{C(\tau,\kappa)^\ell}{\ell!}(K_2/K)^\ell$,
  $1<\alpha<\|T\|^{-1}$, $\tau^\beta<\alpha$.
* **Cor 3.3**: same for quasi-metrically modifiable kernels ($K/(m(x)m(y))$ quasi-metric). **Thm 1.2**: hence (1.7), (1.8) for
  $G^{(\alpha)}$ on $\mathbb R^n$ ($\alpha<n$), balls and half-spaces, bounded $C^{1,1}$ domains ($\alpha\le2$, $\alpha<n$), bounded
  domains with boundary Harnack principle incl. Lipschitz/NTA ($0<\alpha\le2$).
* **Thm 3.1**: $u_0=1+\sum_jT^j1$ satisfies $e^{cT1}\le u_0$ and, if $\|T\|<1$, $u_0\le e^{CT1}$ (unconditioned version; for
  $K=G$, $u_0=g$ and $T1=Gq$). **Thm 3.2**: for quasi-metric $K$, $\sum_jK_j\le C_1K$ $\iff$ ($\|T\|<1$ and $\sup T1<\infty$)
  $\iff\sup u_0<\infty$; also $K_2\le\kappa K(T1(x)+T1(y))$. Cor 3.4, 3.5: modifiable versions.
* Lemma 2.1: $\|T\|>1\Rightarrow\sum_jK_j\equiv\infty$. At $\|T\|=1$ both behaviours occur.

### 3.2 Probabilistic identities (standard; proofs in constructor_A.md §1)
* $E^y_x\int_0^\zeta f(X_t)dt=\int G(x,z)f(z)G(z,y)dz/G(x,y)$; so $m=G_2(x,y)/G(x,y)$.
* Kac's moment formula: $E^y_x[Y^k]=k!\,G_{k+1}(x,y)/G(x,y)$; hence $E^y_x[e^Y]=\mathcal G(x,y)/G(x,y)$ (1.9).
* Jensen gives (1.7) with $c=1$; FNV's analytic lower bound has $c=(4\kappa^2)^{-1}$.
* Reverse Jensen in moment form: (S) follows from $E^y_x[Y^k]/k!\le A\,m\sum_{\ell<k}\binom{k-1}{\ell}\rho^{k-1-\ell}(Bm)^\ell/\ell!$
  ($\rho<1$), which is exactly FNV's chain bound. Note it is **linear in $m$** for small $m$.

### 3.3 Khasminskii and conditional gauge theory (exact hypotheses as far as checked)
* **Khasminskii's lemma.** For a (sub-)Markov process and $A_t=\int_0^tq(X_s)ds$: if $\beta=\sup_zE_zA_\zeta<1$ then
  $\sup_zE_ze^{A_\zeta}\le(1-\beta)^{-1}$, and $E_z[A_\zeta^k]\le k!\beta^k$. Applies verbatim to $P^y$ with $\beta=M_y$.
* **3G inequality.** $\mathbb R^n$, $n\ge3$: $G(x,z)G(z,y)/G(x,y)\le2^{n-3}(G(x,z)+G(z,y))$ (constant sharp at the midpoint;
  equals 1 for $n=3$). Bounded $C^{1,1}$ and Lipschitz domains ($n\ge3$; $n=2$ with the logarithmic kernel for $C^{1,1}$):
  $G_D(x,z)G_D(z,y)/G_D(x,y)\le c_3(|x-z|^{2-n}+|z-y|^{2-n})$ with the **free** kernel on the right (Cranston–Fabes–Zhao 1988;
  Chung–Zhao 1995); the version with $G_D$ on the right is false near $\partial D$. General planar domains: logarithmic 3G
  (Bass–Burdzy 1995). Consequence: in $\mathbb R^n$, $M\le2^{n-2}\theta$; in bounded domains $M\le2c_3\sup_x\int c_n|x-z|^{2-n}q(z)dz$
  (or $M\le2\kappa\sup G_D(qm)/m$ with the modifier $m$), but the domain's own Kato norm $\theta_D=\sup G_Dq$ does **not** control
  $M$: in a half-space or ball $\theta_D$ small and $M=\infty$ coexist (constructor_A §6.2).
* **Conditional gauge theorems (CGT).** Zhao, Z. Wahrsch. 65 (1983) 13–18 (bounded domains, $q$ in the Kato class $K_n$, interior
  poles): gauge $\not\equiv\infty$ $\Rightarrow\sup_{x,y}E^y_x[e^Y]<\infty$. Falkner, Z. Wahrsch. 65 (1983) 19–33 (boundary poles,
  smooth domains). Aizenman–Simon, CPAM 35 (1982) (Harnack inequality for Schrödinger operators with Kato potentials, via Brownian
  motion). Cranston–Fabes–Zhao, TAMS 307 (1988) (bounded Lipschitz domains, $K_n$ potentials, boundary poles). Chung–Zhao, *From
  Brownian Motion to Schrödinger's Equation*, Springer 1995 (book account; gauge theorem and conditional gauge theorem for bounded
  Lipschitz domains). Chen, TAMS 354 (2002) 4639–4679 (new Kato classes for transient right processes; gaugeability
  $\iff$ conditional gaugeability $\iff$ subcriticality, with analytic/spectral characterisations for symmetric processes).
  Chen–Song, Ann. Probab. 30 (2002) 1313–1339 (general gauge and CGT for non-symmetric processes, classes larger than Kato for
  bounded $C^{1,1}$ domains). **Conclusions are qualitative**: finiteness and two-sided boundedness of the conditional gauge,
  constants depending on $q$ (through gauge size and Kato modulus / Green-tightness), never the bound (1.10) with
  $C=C(\|T\|)$, and never for potentials with $M=\infty$. (Exact theorem numbers in these works were not re-checked for this note.)
* For Kato-class $q$ on bounded domains, gaugeability $\iff$ $\lambda_1(-\Delta-q)>0$ $\Leftarrow$ $\|T\|<1$.
* Frazier–Verbitsky, arXiv:2011.04083 (uniform domains): "the so-called Conditional Gauge Theorem fails in this setup" (there $q$ is
  a general measure; $\mathcal G\approx G$ fails while two-sided exponential bounds hold).

### 3.4 Later work using (S)
Grigor'yan–Verbitsky (J. Anal. Math. 2019), Frazier–Verbitsky (AIF 2017; arXiv:2011.04083; J. Geom. Anal. 2021), Frazier (2024,
Poisson/Martin kernels), Marcus (AIHP 2018, Lipschitz domains), and an unrefereed 2026 preprint on boosted loop-erased random walk
(which applies FNV Cor 3.3 to constant potentials $q<\lambda_1$ on planar domains together with the Bass–Burdzy 3G bound to get
$G_U\le G^{(m)}_U\le C_mG_U$ uniformly in $U$; analytic, no probabilistic proof).

### 3.5 Openness
24–25 citing works (OpenAlex `cites:W2128340447`, re-run 2026-12-09: 25 records) scanned by title/abstract; none gives a
probabilistic proof. Earlier full-text/arXiv/zbMATH/web searches: none (catalog/openness/F_operators_pde.md).

## 4. The difficulty
1. $m=E^y_xY$ is unbounded in $(x,y)$ in general (e.g. $q$ not in the conditional Kato class; FNV allow any $q$ with $\|T\|<1$),
   so Khasminskii, which needs $\sup E^y_zY<1$, does not apply; and $E^y_x[e^Y]$ itself is unbounded (it is $\ge e^m$).
2. Even when $M<\infty$, Khasminskii needs $M<1$; under $\theta<1$ one only has $M\le2^{n-2}\theta$ in $\mathbb R^n$, and $M>\theta$
   does occur (constructor_A §6, numerics), so the full range $\theta<1$ is not covered by a direct argument.
3. Small $m$: one needs $E[e^Y]-1\lesssim m$, i.e. all moments $E[Y^k]$ linear in $m$. (constructor_A shows this part is not a real
   obstruction once the conditional gauge is bounded: renewal identity, §2 there.)
4. Uniformity: the constant must depend on $q$ only through $\|T\|$. Classical CGT constants depend on the Kato modulus of $q$.
5. The $L^2(\omega)$ condition has no direct pathwise meaning; FNV use it only through $\langle f,T^kf\rangle\le\|T\|^k\|f\|^2$.

## 5. Case split
* (K) Kato-type smallness $\theta<1$ vs (L) $\|T\|<1$ only. (K)$\Rightarrow$(L). Constant potentials $q=c\,1_\Omega$ on a bounded
  domain: $\|T\|=c/\lambda_1(\Omega)$, $\theta=c\sup_xE_x\tau_\Omega$; on a ball $\theta/\|T\|=\lambda_1\sup E\tau=j_{n/2-1,1}^2/(2n)$
  ($\approx1.45$ for $n=2$, $\pi^2/6\approx1.64$ for $n=3$), so (L) without (K) occurs already for constants.
* (K$'$) conditional Kato smallness $M<1$ (Khasminskii applies to $P^y$ directly) $\subsetneq$ (K) for the full range.
* Bounded regime $M<\infty$ (then (S) $\iff$ $\sup u_y<\infty$ uniformly, see constructor_A §2) vs unbounded regime $M=\infty$.
  On $\mathbb R^n$, (K) puts one in the bounded regime ($M\le2^{n-2}\theta$); on a half-space or ball it does **not**: $\theta_D$
  small with $M=\infty$ occurs (constructor_A §6.2), so the model case with boundary already needs an unbounded-regime argument.
* $\Omega=\mathbb R^n$ ($n\ge3$; Kelvin transform available: conditioned problem $\iff$ unconditioned problem, constructor_A §3)
  vs ball/half-space (Möbius images of each other) vs bounded Lipschitz/NTA domains (only quasi-metric modifiability).
* $n\ge3$ vs $n=2$ (no Green function on $\mathbb R^2$; logarithmic kernels; conformal invariance: for simply connected planar
  $\Omega$, $G$, $P^y_x$, $Y$ and $\|T\|$ transform covariantly under conformal maps, so WLOG $\Omega=$ unit disc and $y=0$).
* Tractable first: (K$'$) any domain [done]; (K) on $\mathbb R^n$ with $C=C(n,\theta)$ [reduced to ML1, constructor_A §4]; then
  (L) on $\mathbb R^n$ with $M<\infty$; the unbounded regime (balls under (K); general (L)) last.

## 6. What counts as a probabilistic proof
Counts: arguments whose steps are path decompositions (stopping times, last-exit times, time reversal of $h$-processes), the strong
Markov property, $h$-transforms and their comparison, martingale/supermartingale arguments, Khasminskii-type lemmas, couplings,
occupation-measure identities, Newton/mean-value facts used as statements about exit distributions. Explicit Green-function formulas
or classical comparison estimates (3G, Harnack, boundary Harnack) may be *cited as inputs*, but the proof should not reduce to
summing the Neumann series kernel by kernel. Does **not** count: Kac's formula followed by FNV's chain estimate (that is the analytic
proof in disguise); citing FNV Thm 1.1 / 3.2 at any step (circular); De Giorgi–Nash–Moser or Littman–Stampacchia–Weinberger Green
bounds as the main step (analytic). Borderline (state explicitly when used): Harnack inequalities proved probabilistically
(Aizenman–Simon, Chung–Zhao) — admissible, but their constants must then be shown to depend only on the allowed parameters.

## 7. Forbidden / false routes
* Khasminskii for $P^y$ under $\theta<1$ alone: fails when $M\ge1$ (possible for $\theta<1$; §4.2).
* Hölder splitting $E[e^{Y_1+Y_2}]\le(Ee^{pY_1})^{1/p}(Ee^{p'Y_2})^{1/p'}$: multiplies the potential by $p'>1$; useless near the
  threshold.
* Iterating the strong Markov property at hitting times of spheres $S(y,2^{-k}|x-y|)$: each step costs a factor $\ge c>1$
  (domination constant), the product over infinitely many scales diverges; the near-pole part must be handled in one piece
  (time reversal: the final descent into $y$ is a reversed Brownian motion from $y$, dominated with one factor $2^{n-2}$).
* Any one-step decomposition "pre-$\sigma$ / post-$\sigma$" with $\sigma$ a hitting time returns the conditional gauge between
  two new points at comparable distance (circular) — a contraction ($\beta<1$) is needed, not just boundedness of pieces.
* Doob transform by a Schur test function $\varphi$ ($G(q\varphi)\le\rho\varphi$, exists iff $\|T\|<\rho$) gives
  $E^\varphi_x[e^Y]\le(1-\rho)^{-1}$, but transferring to $h=G(\cdot,y)$ needs $\varphi\asymp G(\cdot,y)$, which is (S) for $q/\rho$
  (circular).
* Functions of the potential, $\varphi=f(Gq)$, are never supersolutions of $-\Delta\varphi\ge\rho^{-1}q\varphi$ (where $q=0$,
  $\nabla Gq\ne0$ they would need $f''\le0$ and $f'\ge f/\rho$).
* Pointwise monotonicity of Green functions in the coefficient (to compare $G_{g^2}$ with $G$ after the ground-state transform):
  false in general.

## 8. Claims ledger
| id | claim | tag |
|----|-------|-----|
| L1 | $m=G_2/G$; Kac: $E^y_xY^k=k!G_{k+1}/G$; (1.9) | [proved] (standard; constructor_A §1) |
| L2 | Renewal identity $E^y_x[e^Y]=1+E^y_x\int_0^\zeta q(X_t)u_y(X_t)dt$; hence $E^y_x[e^Y]\le\exp(m\sup u_y)$ and $E^y_xY^k\le k!\,m\,M_y^{k-1}$ (small $m$ handled) | [proved] (constructor_A §2) |
| L3 | (K$'$) $M<1$ $\Rightarrow$ (S) with $C=(1-M)^{-1}$, any domain; $\mathbb R^n$: $\theta<2^{2-n}$ suffices, $C=(1-2^{n-2}\theta)^{-1}$ | [proved] (constructor_A §2) |
| L4 | (S$_q$) on bounded Lipschitz domains for Kato-class $q$ with $\|T\|<1$ (and (S) for constant potentials) from CGT + L2 | [proved, citing CGT] (constructor_A §2.4) |
| L5 | Kelvin transform: on $\mathbb R^n$, $n\ge3$, $(P^y_x,Y)\mapsto(P_{x^*},\int_0^\infty q^*(B_s)ds)$ with $\|T_{q^*}\|=\|T_q\|$; (S) on $\mathbb R^n$ $\iff$ unconditioned bound $E_z e^{\int p}\le e^{CGp(z)}$ | [proved] (constructor_A §3) |
| L6 | Averaged gauge: $\int\mathcal G(y,z)\nu(dz)\le\|G\nu\|_\infty g(y)$; spherical means of $u_y$ over $S(y,R)$ are $\le(1-\theta)^{-1}$ | [proved] (constructor_A §4) |
| L7 | Reduction: $\mathbb R^n$, $\theta<1$: $u_y(x)\le2^{n-2}(1-\theta)^{-1}\sup_{w}E_x[e^{\int_0^{\tau}q}\mid X_\tau=w]$ (ball $B(x,|x-y|/2)$) | [proved] (constructor_A §4) |
| L8 | Energy (probabilistic) form of $\|T\|<1$: $\langle\mu,\mathcal G\mu\rangle\le(1-\|T\|)^{-1}\langle\mu,G\mu\rangle$ for all $\mu\ge0$, and conversely; Doob-transform (Schur) reading | [proved] (constructor_A §5) |
| L9 | $\mathbb R^3$, $q=\lambda1_{B(0,1)}$: $M/\theta\ge1.26$, so Khasminskii for $P^y$ fails for $\theta\in(0.793,1)$ | [numerical] (constructor_A §6.1) |
| L10 | Half-space (and ball): $q=b\sum_ks_k^{-2}1_{B(s_ke_n,s_k/4)}$ has $\theta_H\le A_nb$ but $M_H=\infty$ — the model case on domains with boundary lies in the unbounded regime | [proved] (constructor_A §6.2; ball via the standard two-sided Green estimate) |
| S$_\theta$ | (S) on $\mathbb R^n$ with $C=C(n,\theta)$ for all $\theta<1$, probabilistically | open — reduced to missing lemma ML1 (constructor_A §4, §7) [conditional on ML1] |
| S | (S) under $\|T\|<1$ (or on balls under $\theta_B<1$) probabilistically | open — missing lemma ML2 (constructor_A §7) |
