**STATUS: PROVED** — Theorem A (§5): for Kostlan's ensemble on $\mathbb S^m$, every $m\ge1$ and every $\varepsilon>0$,
$\mathbb P\{N(f_n)<(\nu_{BF}-\varepsilon)\operatorname{vol}(\mathbb S^m)n^{m/2}\}\le C e^{-c\,n^{m/2}}$, with a full proof in §§6–12; the speed $n^{m/2}$ is
optimal along even $n$ (Proposition B, §12'). Constructor's claim, audit pending. The upper tail is not addressed.

**Claims ledger.**

| Claim | Statement (short) | Tag | Depends on |
|---|---|---|---|
| Thm A | lower tail at speed $n^{m/2}$, all $m\ge1$, all $n\ge1$ | [proved] | 6.1–11.4, §12 |
| Prop B | $\mathbb P\{N(f_n)=0\}\ge e^{-C'n^{m/2}}$ for even $n\ge n_*$ (speed optimal) | [proved] | 8.1, 8.3, 11.1; Pitt; Esary–Proschan–Walkup |
| Lit | no prior proof found; best known speed $n^{m/(m+2)}$ (BMR20, Cor. 2.18) | literature check (§3) | — |
| 6.1 | exact white-noise representation $f=W(\varphi_x)$ on $L^2(\mathbb C^{m+1},\gamma)$ | [proved] | — |
| 6.2 | $C^3$ versions; $f=F_r+G_r$; homogeneity, parity; $G_r\equiv0$ if $r^2\ge n$ | [proved] | 6.1; planar Lemma 2.1 |
| 6.3 | finite range: $F_r$ on sets at projective distance $>2\arcsin(2r/\sqrt n)$ independent | [proved] | 6.2 |
| 6.4 | $O(m+1)$-invariance of $(f,F_r,G_r)$ | [proved] | 6.1 |
| 7.1 | tilted law; $\sin\delta(x,\ell)\le2\lvert\zeta\rvert/\lvert w\rvert$; $\tilde\gamma_x\{\kappa_x\ge1\}\le(2^m+1)e^{-r^2/16}$ | [proved] | — |
| 7.2 | $\lVert n^{-k/2}\partial^k\Phi_c\rVert^2\le C_me^{-r^2/32}$, $k\le3$, $n\ge12$ (uniform in $n$) | [proved] | 6.2, 7.1 |
| 7.3 | centred-chart variance bounds; $(f,\nabla f)(0)\sim N(0,I_{m+1})$ | [proved] | 7.2 |
| 7.4 | $\lvert\mathbb EG_r(x)G_r(y)\rvert\le3e^{-n\delta(x,y)^2/(2\pi^2)}$ | [proved] | — |
| 8.1–8.4 | charts, transition maps, cells, colouring, row sums, chart invariance of counts | [proved] | 7.3, 9.2(a) |
| 9.1–9.6 | stability lemma, counting facts, Morrey, Hoeffding, few bad cells, convex sets | [proved; transplanted] | planar paper |
| 10.1 | sup bounds on cells, uniform in $n$ | [proved] | 8.2, 9.3 |
| 10.2 | uniform Bulinskaya; a.s. regularity of $f_n$ and $F_{BF}$ | [proved] | 8.2, 10.1 |
| 11.1 | coefficient coupling: $f_n$ in charts $\to F_{BF}$ in $C^2_{loc}$ a.s. | [proved] | 6.4 |
| 11.2 | $\mathbb EN(F_{BF};L(\Lambda^\circ(0,t)))\ge(\nu-\eta/2)\lvert\det L\rvert t^m$ uniformly in $L$ | [proved] | NS16 Thm 1; 9.2, 9.6 |
| 11.3 | uniform lower bound for the means of the cell counts of $f_n$ | [proved] | 8.1, 8.4, 9.2, 10.2, 11.1, 11.2 |
| 11.4 | means of the truncated counts of $F_r$ | [proved] | 9.1, 10.1, 10.2, 11.3 |
| N1–N5 | numerics of §13.4 (truncation, derivative remainders, covariance bound) | [numerical] | `code_A/` |

External inputs used as black boxes: NS16 Theorem 1 (for the Bargmann–Fock field; and Theorem 3 with §2.2 only to identify the task's
$\nu$ with $\nu_{BF}$), Borell–TIS, Hoeffding's lemma, Kolmogorov–Chentsov, Gilbarg–Trudinger Lemma 7.16, Pitt's theorem, Esary–Proschan–Walkup.

Timestamp: Mon Dec 21 1:27 AM PST 2026 (from `TZ=America/Los_Angeles date`). Earlier saves: 12:41 AM PST (readings, plan), 1:06 AM PST
(literature), 1:10–1:27 AM PST (proof §§5–13, numerics, self-review).

# kostlan-lower-tail (N095(b)) — Constructor A

Curated by Paata Ivanisvili. Tags as in `targets/ROLES.md`: [proved] (full proof written here; audit pending),
[conditional on X], [numerical] (evidence only), [failed].

## 0. Target

Let $f_n$ be Kostlan's ensemble of degree $n$ on $\mathbb S^m$ ($\mathbb E f_n(x)f_n(y)=(x\cdot y)^n$), $N(f_n)$ the number of connected
components of $Z(f_n)$, and $\nu$ the Nazarov–Sodin constant of the Bargmann–Fock field on $\mathbb R^m$ with covariance
$e^{-|u-v|^2/2}$ (normalization checked in §3 and §5: NS16, Theorem 3 and §2.2). Target: for every $\varepsilon>0$ there are $c,C>0$ depending on
$m,\varepsilon$ with
$$\mathbb P\{N(f_n)<(\nu-\varepsilon)\operatorname{vol}(\mathbb S^m)\,n^{m/2}\}\le C\exp(-c\,n^{m/2}).$$

## 1. Readings (done 00:31–00:40 PT)

- `targets/ROLES.md` (constructor role), `targets/SIXTH_PASS_CANDIDATES.md` §2 (route and risks), the N095 sheet.
- The verified planar theorem (1): `targets/nodal-concentration-bf/constructor_A.md`, `AUDIT.md`, `audit_hostile.md`, and
  `paper/nodal-concentration-bf/main.tex` (Sections 2–5 and "Open problems" (2), (3)). The scheme: $F=F_r+G_r$ with $F_r$ of finite range;
  stable truncated box counts $X_j$ of $F_r$; Hoeffding over residue classes; Borell–TIS for the number of tiles with
  $\sup|G_r|\ge\mu$ (a single Gaussian supremum, variance proxy = row sum of $|K_{G_r}|$); the flow-box stability lemma transfers
  components of $Z(F_r)$ to $Z(F)$ using only $\sup|G_r|$. Audit fix to carry over: bound $\sup|\nabla G_r|$ by Morrey, not by $H^2\subset C^0$
  applied to a $C^1$ function.
- `targets/kostlan-variance/constructor_A.md`, `AUDIT.md` (read only): one-point covariance $A=I$ in the metric of $\mathbb S^m(\sqrt n)$,
  rotation invariance, antipodal symmetry $f(-x)=(-1)^nf(x)$, two-point structure $K=\cos^n(d/\sqrt n)$.

## 2. Plan

1. Literature (about 30 min): BMR20 (Kostlan lower tail, theorem number), NS09/NS16, Gayet–Welschinger, Diatta–Lerario, Ancona,
   Letendre, Rivera–Vanneuville, Muirhead–Vanneuville, McAuley 2026, recent arXiv listings.
2. Finite-range truncation. Planned mechanism: the **exact** real white-noise representation
   $f(x)=W(\varphi_x)$, $\varphi_x(z)=(n!)^{-1/2}(x\cdot\bar z)^n$, with $W$ isonormal on $L^2(\mathbb C^{m+1},\gamma;\mathbb C)$ viewed as a real
   Hilbert space ($\gamma$ the standard complex Gaussian measure). Since $\{\bar z^\alpha/\sqrt{\alpha!}\}$ is orthonormal, $W(\varphi_x)$ is
   exactly the Kostlan polynomial with coefficients $\xi_\alpha=W(\bar z^\alpha/\sqrt{\alpha!})$. Truncate with a cut-off
   $\chi\big(n(1-(x\cdot\ell(z))^2)/r^2\big)$, $\ell(z)$ a top eigenvector of $\operatorname{Re}z\operatorname{Re}z^{\mathsf T}+\operatorname{Im}z\operatorname{Im}z^{\mathsf T}$.
   Finite range on $\mathbb R\mathbf P^m$ at angular scale $r/\sqrt n$. Remainder bound from an eigenvector perturbation estimate under
   the tilted law $|x\cdot z|^{2n}d\gamma/n!$ (Gamma$(n+1)$ radial part, independent Gaussian transverse part).
3. Transplant: cells = radial projections of small cubes in the faces of the cube $[-1,1]^{m+1}$ (one face from each antipodal
   pair, so the cells tile a fundamental domain $D$ of $x\mapsto-x$); bounded colouring of the conflict graph in the metric of
   $\mathbb R\mathbf P^m$; stability lemma in face coordinates; Hoeffding over colour classes with unequal means; Borell–TIS with the
   Kostlan covariance bound; means via a coefficient coupling of the rescaled Kostlan field with the Bargmann–Fock field.
4. Bookkeeping: $N(f_n)\ge2\sum_{\text{cells }C\subset D}N(f_n;\operatorname{int}C)$ by the antipodal symmetry of $Z(f_n)$.
5. Numerics in `code_A/`: the truncation error $\operatorname{Var}G_r(x)$ versus $r$ and $n$ (Monte Carlo under the tilted law).

## 3. Literature findings (search done 00:42–01:06 PT; second save Mon Dec 21 1:06 AM PST 2026)

Method: arXiv API full-text-of-abstract and author searches (all 2024–2026 listings for: Kostlan; nodal + concentration;
Bargmann–Fock in math.PR; real algebraic in math.PR; number of connected components in math.PR; exponential concentration in
math.PR; authors McAuley, Muirhead, Vanneuville, Rivera, Gayet, Welschinger, Lerario, Diatta, Ancona, Letendre, Beliaev, Sodin,
Nazarov, Wigman, Stecconi, Bayraktar), two general web searches, and reading of the sources below (downloaded to /tmp only).

- **BMR20 (best known rate for the target).** Beliaev–Muirhead–Rivera, *A covariance formula for topological events of smooth
  Gaussian fields*, arXiv:1811.08169 (corrected arXiv version of Ann. Probab. 48(6) (2020) 2845–2893). **Corollary 2.18** of the arXiv
  version ("Lower concentration for topological counts of the Kostlan ensemble"): for the Kostlan ensemble on $\mathbb S^d$ and a
  domain $B$, $\mathbb P[N_n(B)/(n^{d/2}\operatorname{Vol}(B))\le c_N-\varepsilon]\le c_1e^{-c_2n^{d/(d+2)}}$. So the known speed is
  $n^{m/(m+2)}$ (for $m=2$: $e^{-c\sqrt n}$), against the target $n^{m/2}$. The mechanism there is strong mixing
  (Corollary 2.16: $\alpha\le c_1e^{-c_2n}$ for sets in an open hemisphere), which pays additive decorrelation errors.
- **NS16** (Nazarov–Sodin, J. Math. Phys. Anal. Geom. 12 (2016)): Theorem 1 (Euclidean LLN for every bounded open convex $S$ containing 0,
  a.s. and in $L^1$), Theorem 3 (ensembles with translation-invariant local limits), §2.2 (Kostlan: $L=\sqrt n$, local limit the
  Bargmann–Fock field). Consequently $\mathbb EN(f_n)=(\nu_{BF}+o(1))\operatorname{vol}(\mathbb S^m)n^{m/2}$ with $\nu_{BF}$ the
  constant of Theorem 1 for $e^{-|u-v|^2/2}$. This fixes the normalization: **$\nu=\nu_{BF}$**. No concentration for Kostlan there.
- **RV19** (Rivera–Vanneuville, *Quasi-independence for nodal lines*, arXiv:1711.05009, AIHP 2019): Theorem 1.4 is planar
  (stationary fields); the introduction states that for Kostlan polynomials the concentration (1.1) "is not known (neither from below
  nor from above)".
- **McAuley, arXiv:2601.04002 (Jan. 2026)**: concentration bounds for non-local functionals of *stationary Euclidean* fields via
  quasi-association; for exponentially decaying correlations they are super-polynomial (Corollary 2.5). Its introduction describes the
  lower concentration for general fields as "somewhat weaker" [RV19, BMR20]. No spherical/Kostlan statement.
- **Muirhead–Wigman** (arXiv:2406.09659, PTRF 2025): Kostlan on $\mathbb S^2$, giant component of excursion sets at levels $t>0$;
  volume concentration at speed $n^{1/2}$ (optimal for that quantity). Not the component count.
- **Gayet–Welschinger** (Theorem 1 of GW11), **Diatta–Lerario** (Theorem 8, arXiv version), **Ancona** (Theorem 1.5, 2020), **Letendre**
  (Corollary 1.10, 2018): rarefaction / large deviations far from the mean (counts of the order of the maximal count, or no
  component at all); not concentration near $\nu\operatorname{vol}$.
- **Aguirre–Nguyen–Wang**, arXiv:2402.08773 (2024): one variable only. Theorem 2.9 (Elliptic = Kostlan, $m=1$, log-Sobolev
  coefficients): two-sided bound $e^{-(\varepsilon^{D_1}/\log^{D_2}n)\sqrt n}$ for the real roots in $[-C\sqrt n,C\sqrt n]$. Their open question (2)
  asks for higher-dimensional extensions.
- 2025–26 items checked and found unrelated to the target: Azaïs–Dalmao–De Castro (arXiv:2606.17665, 2611.09459; suprema of the
  Kostlan–Shub–Smale field), Kişisel–Bayraktar (arXiv:2604.18350; nests and large components of Kostlan curves), Hegde
  (arXiv:2612.12353; critical point holes), Beliaev–Hegde (arXiv:2606.15630), Ancona–Gass–Letendre–Stecconi (arXiv:2501.10226;
  cumulants of zeros/critical points), Stecconi–Todino, Gass–Peccati, McAuley–Muirhead (arXiv:2501.14707; GFF clusters),
  Lakshmi Priya (arXiv:2012.10302; eigenfunctions only).

**Verdict of the literature check.** No refereed paper or preprint found proves the target or any lower-tail speed better than
$n^{m/(m+2)}$ for Kostlan in $m\ge2$. The target is open as far as we can tell; proceed with the construction.

## 4. Route decided (01:06 PT)

Cells = face-chart cubes of the cube-sphere (exact tiling of a fundamental domain $D$ of $x\mapsto-x$); every estimate that needs
derivatives is proved at the centre of a *centred* gnomonic chart (only tangential derivatives at a unit vector enter) and moved
to the face chart by the chain rule through the explicit projective transition map; the mean of the truncated counts is bounded
below by a compactness argument over the compact family of linear maps with singular values in $[1/(1+m),1]$, with the
coefficient coupling $f_n(e_0+u/\sqrt n)=\sum_{|\beta|\le n}c_{n,\beta}\xi_\beta u^\beta/\sqrt{\beta!}$,
$c_{n,\beta}^2=n!/((n-|\beta|)!\,n^{|\beta|})\to1$. Full write-up follows in the next save.

---------------------------------------------------------------------------------------------------------------------------

# Part II. The proof

## 5. Setting, notation and the statement

$m\ge1$, $n\ge1$; $e_0,\dots,e_m$ is the standard basis of $\mathbb R^{m+1}$. Kostlan's ensemble is
$f_n(x)=\sum_{|\alpha|=n}(n!/\alpha!)^{1/2}\xi_\alpha x^\alpha$ ($\alpha\in\mathbb Z_{\ge0}^{m+1}$, $\xi_\alpha$ i.i.d. $N(0,1)$), so that
$\mathbb Ef_n(x)f_n(y)=(x\cdot y)^n$. For a continuous $g$ on $\mathbb S^m$ and an open $O\subset\mathbb S^m$, $N(g;O)$ is the number of
components of $Z(g)=\{x\in\mathbb S^m:g(x)=0\}$ contained in $O$, and $N(g)=N(g;\mathbb S^m)$. The same notation $N(u;U)$ is used for
$u\in C(\mathbb R^m)$ and $U\subset\mathbb R^m$ open. $\operatorname{vol}$ is Riemannian volume on $\mathbb S^m$ and
$\operatorname{vol}_n=n^{m/2}\operatorname{vol}$ (the volume of $\mathbb S^m(\sqrt n)$).

*Projective angle.* $\delta(x,y)=\arccos\frac{|x\cdot y|}{|x||y|}\in[0,\frac\pi2]$ for $x,y\ne0$; it is a metric on lines (the quotient of the
geodesic metric of $\mathbb S^m$ by $x\sim-x$), and $1-(\hat x\cdot\hat y)^2=\sin^2\delta(x,y)$, $\hat x=x/|x|$. For sets,
$\delta(A,B)=\inf\{\delta(x,y):x\in A,y\in B\}$.

*The Bargmann–Fock field* $F_{BF}$ on $\mathbb R^m$ has covariance $e^{-|u-u'|^2/2}$; $\nu_{BF}>0$ is its Nazarov–Sodin constant
(NS16, Theorem 1: $N_S(R;F_{BF})/\operatorname{vol}S(R)\to\nu_{BF}$ a.s. and in $L^1$ for every bounded open convex $S\ni0$). By NS16,
Theorem 3 and §2.2, $\mathbb EN(f_n)=(\nu_{BF}+o(1))\operatorname{vol}(\mathbb S^m)n^{m/2}$, so the $\nu$ of the task is $\nu_{BF}$.

> **Theorem A.** Let $m\ge1$. For every $\varepsilon>0$ there are $c>0$ and $C<\infty$, depending only on $m$ and $\varepsilon$, such that
> for all $n\ge1$
> $$\mathbb P\bigl\{N(f_n)<(\nu_{BF}-\varepsilon)\operatorname{vol}(\mathbb S^m)\,n^{m/2}\bigr\}\le C\,e^{-c\,n^{m/2}} .$$

Since $\operatorname{vol}(\mathbb S^m)n^{m/2}$ is the volume of $\mathbb S^m(\sqrt n)$, this is the speed $\operatorname{vol}$ of the planar theorem (1).
For $m=2$ it is $e^{-cn}$; the previous best was $e^{-c\sqrt n}$ (BMR20, Cor. 2.18, speed $n^{m/(m+2)}$).

Throughout, $\chi\in C^\infty([0,\infty))$ is fixed with $0\le\chi\le1$, $\chi=1$ on $[0,1]$, $\chi=0$ on $[4,\infty)$, and
$B_\chi=1+\|\chi'\|_\infty+\|\chi''\|_\infty+\|\chi'''\|_\infty$. "$C_m$" denotes constants depending only on $m$ and $\chi$, whose
value may change from line to line.

## 6. The exact white-noise representation and the truncation [proved; new]

Let $\gamma$ be the standard complex Gaussian measure on $\mathbb C^{m+1}$ (density $\pi^{-m-1}e^{-|z|^2}$), and let $H$ be
$L^2(\mathbb C^{m+1},\gamma;\mathbb C)$ regarded as a **real** Hilbert space with $\langle\phi,\psi\rangle=\operatorname{Re}\int\phi\bar\psi\,d\gamma$.
Let $W$ be an isonormal Gaussian process on $H$: $W$ is real-linear, each $W(\phi)$ is real centred Gaussian and
$\mathbb EW(\phi)W(\psi)=\langle\phi,\psi\rangle$. For a Borel set $V\subset\mathbb C^{m+1}$ let $\mathcal F(V)$ be the completed $\sigma$-algebra
generated by the $W(\phi)$ with $\phi=0$ a.e. outside $V$; if $V_1,\dots,V_k$ are pairwise disjoint then $\mathcal F(V_1),\dots,\mathcal F(V_k)$
are independent (the generating Gaussian families are jointly Gaussian and mutually uncorrelated).

For $x\in\mathbb R^{m+1}$ put $\varphi_x(z)=(n!)^{-1/2}(x\cdot\bar z)^n$, where $x\cdot\bar z=\sum_ix_i\bar z_i$.

**Lemma 6.1 (representation).** $f(x):=W(\varphi_x)$ is Kostlan's ensemble: with $\xi_\alpha:=W(\bar z^\alpha/\sqrt{\alpha!})$, which are i.i.d.
$N(0,1)$, $f(x)=\sum_{|\alpha|=n}(n!/\alpha!)^{1/2}\xi_\alpha x^\alpha$ a.s. for every $x$.

*Proof.* For multi-indices $\alpha,\beta$, $\int\bar z^\alpha z^\beta d\gamma=\alpha!\,\delta_{\alpha\beta}$ (the coordinates are independent
$N_{\mathbb C}(0,1)$ and $\int\bar z_1^pz_1^qd\gamma=p!\delta_{pq}$), so $\langle\bar z^\alpha,\bar z^\beta\rangle=\alpha!\delta_{\alpha\beta}$: the
$\bar z^\alpha/\sqrt{\alpha!}$ are orthonormal in $H$ and the $\xi_\alpha$ are i.i.d. $N(0,1)$. By the multinomial formula
$\varphi_x=\sum_{|\alpha|=n}(n!/\alpha!)^{1/2}x^\alpha\,\bar z^\alpha/\sqrt{\alpha!}$, a finite combination with **real** coefficients, and $W$ is
real-linear. $\square$

*The truncation.* For $z\in\mathbb C^{m+1}$ let $M(z)=\operatorname{Re}z\operatorname{Re}z^{\mathsf T}+\operatorname{Im}z\operatorname{Im}z^{\mathsf T}$, a
real symmetric positive semidefinite matrix with $u^{\mathsf T}M(z)u=|u\cdot z|^2$ for real $u$. Let $\Omega_0$ be the set of $z$ for which
the largest eigenvalue of $M(z)$ is simple. Its complement is contained in $\{z:|\operatorname{Re}z|=|\operatorname{Im}z|,\ \operatorname{Re}z\perp\operatorname{Im}z\}$
(the two possibly nonzero eigenvalues of the rank-$\le2$ matrix $M(z)$ coincide only there), a proper real-algebraic set, hence
$\gamma$-null. For $z\in\Omega_0$ let $\ell(z)$ be a unit top eigenvector (its sign is irrelevant below); equivalently $\pm\ell(z)$ are the
maximisers of $|u\cdot z|$ over real unit $u$. For $x\ne0$ and $z\in\Omega_0$ put
$$\kappa_x(z)=\frac n{r^2}\Bigl(1-(\hat x\cdot\ell(z))^2\Bigr)=\frac{n\sin^2\delta(x,\ell(z))}{r^2},\qquad
\Psi_x=\varphi_x\,\chi(\kappa_x),\qquad \Phi_x=\varphi_x\,(1-\chi(\kappa_x))$$
(and $\Psi_x=\Phi_x=0$ off $\Omega_0$), and define
$$F_r(x)=W(\Psi_x),\qquad G_r(x)=W(\Phi_x),\qquad r\ge1 .$$

**Lemma 6.2 (smooth versions).** For each $\Xi\in\{\varphi,\Psi,\Phi\}$ the map $x\mapsto\Xi_x$ is $C^\infty$ from $\mathbb R^{m+1}\setminus\{0\}$ to $H$,
with derivatives equal to the pointwise $x$-derivatives. Hence $W(\Xi_x)$ has a version with $C^3$ paths on $\mathbb R^{m+1}\setminus\{0\}$, and
$\partial^\alpha W(\Xi_\cdot)(x)=W(\partial^\alpha\Xi_x)$ a.s. for $|\alpha|\le3$. With these versions, $f=F_r+G_r$ everywhere a.s.; each of
$f,F_r,G_r$ is $n$-homogeneous ($g(tx)=t^ng(x)$ for $t>0$) and satisfies $g(-x)=(-1)^ng(x)$. If $r^2\ge n$ then $G_r\equiv0$.

*Proof.* Fix $z\in\Omega_0$. Then $x\mapsto\kappa_x(z)$ is $C^\infty$ on $\mathbb R^{m+1}\setminus\{0\}$ with $x$-derivatives of order $k$ bounded on
$\{a\le|x|\le b\}$ by a constant depending on $n,r,k,a,b$ only ($\ell(z)$ is a unit vector), so $x\mapsto\Xi_x(z)$ is $C^\infty$ and its derivatives
of order $\le k$ are bounded on $\{a\le|x|\le b\}$ by $C(1+|z|)^n$, which is in $L^2(\gamma)$. By dominated convergence, difference quotients
converge in $L^2(\gamma)$ and the derivatives are continuous into $H$. The rest is the proof of Lemma wn of the planar paper
(`paper/nodal-concentration-bf/main.tex`, Lemma 2.1), **transplanted unchanged** except for the dimension: Kolmogorov–Chentsov in
dimension $m+1$ applied with moments of order $p>m+1$ (for Gaussian increments
$\mathbb E|Z(x)-Z(y)|^p=c_p(\mathbb E|Z(x)-Z(y)|^2)^{p/2}\le C|x-y|^p$ on compact sets, since the next derivative is bounded into $H$ there),
and the identity $Z_\alpha(x+te_j)-Z_\alpha(x)=\int_0^tZ_{\alpha+e_j}(x+\tau e_j)d\tau$, first a.s. for rational data and then by continuity. Since
$\varphi_x=\Psi_x+\Phi_x$ and $W$ is linear, $f(x)=F_r(x)+G_r(x)$ a.s. for each $x$, hence on a countable dense set, hence everywhere. Since
$\kappa_{tx}=\kappa_x=\kappa_{-x}$ and $\varphi_{tx}=t^n\varphi_x$ ($t\in\mathbb R$), the kernels satisfy $\Xi_{tx}=t^n\Xi_x$ for $t>0$ and
$\Xi_{-x}=(-1)^n\Xi_x$; apply $W$ and continuity. If $r^2\ge n$ then $\kappa_x\le n/r^2\le1$, so $\chi(\kappa_x)=1$ and $\Phi_x=0$. $\square$

**Lemma 6.3 (finite range).** Let $2r\le\sqrt n$ and $\theta_0=\arcsin(2r/\sqrt n)$. For $E\subset\mathbb S^m$ let
$Z(E)=\{z\in\Omega_0:\delta(\ell(z),E)\le\theta_0\}$. If $E$ is compact and is the closure of its interior, the restriction of $F_r$ (with its
derivatives) to $E$ is $\mathcal F(Z(E))$-measurable. If $E_1,\dots,E_k$ are such sets with $\delta(E_a,E_b)>2\theta_0$ for $a\ne b$, then
$F_r|_{E_1},\dots,F_r|_{E_k}$ are independent.

*Proof.* If $\Psi_x(z)\ne0$ then $\chi(\kappa_x(z))\ne0$, so $\kappa_x(z)<4$, i.e. $\sin\delta(x,\ell(z))<2r/\sqrt n$, i.e.
$\delta(x,\ell(z))<\theta_0$. So $F_r(x)\in\mathcal F(Z(E))$ for $x\in E$. The continuous field $F_r|_E$ is determined by its values on a countable
dense subset of $E$, and its derivatives on $E$ are limits of difference quotients of values on $E$ (because $E$ is the closure of its
interior); so $F_r|_E$ is $\mathcal F(Z(E))$-measurable. If $z\in Z(E_a)\cap Z(E_b)$ then by compactness there are $x\in E_a$, $y\in E_b$ with
$\delta(x,\ell(z))\le\theta_0$, $\delta(y,\ell(z))\le\theta_0$, so $\delta(E_a,E_b)\le2\theta_0$ by the triangle inequality. Hence the $Z(E_a)$ are
pairwise disjoint and the $\sigma$-algebras $\mathcal F(Z(E_a))$ are independent. $\square$

**Lemma 6.4 (invariance).** For every $R\in O(m+1)$ the triple of fields $(f\circ R,F_r\circ R,G_r\circ R)$ has the same law as $(f,F_r,G_r)$.

*Proof.* $R$ acts on $\mathbb C^{m+1}$ preserving $\gamma$; $M(Rz)=RM(z)R^{\mathsf T}$, so $\Omega_0$ is invariant and $\ell(Rz)=\pm R\ell(z)$; hence
$\kappa_{Rx}(Rz)=\kappa_x(z)$, $\varphi_{Rx}(Rz)=\varphi_x(z)$, and $\Xi_{Rx}=U\Xi_x$ with $U\phi=\phi\circ R^{-1}$, a linear isometry of $H$. So
$(W(\Xi_{Rx}))=(W'(\Xi_x))$ with $W'=W\circ U$, again an isonormal process; the joint law of the three fields is determined by $W'$. $\square$

## 7. The remainder is small, uniformly in $n$ [proved; new]

**Lemma 7.1 (tilted law; eigenvector bound).** Let $x\in\mathbb S^m$.
(a) $\tilde\gamma_x:=|\varphi_x|^2\gamma=(n!)^{-1}|x\cdot z|^{2n}\,d\gamma(z)$ is a probability measure. Write $z=wx+\zeta$ with $w=x\cdot z\in\mathbb C$ and
$\zeta=z-wx$ (so $\operatorname{Re}\zeta,\operatorname{Im}\zeta\perp x$). Under $\tilde\gamma_x$ the variables $|w|^2$, $\arg w$, $\zeta$ are independent,
$|w|^2\sim\mathrm{Gamma}(n+1,1)$, and $\zeta$ is a standard complex Gaussian vector of the complexification of $x^\perp$; in particular
$|\zeta|^2\sim\mathrm{Gamma}(m,1)$.
(b) For $z\in\Omega_0$ with $w\ne0$: $\ \sin\delta(x,\ell(z))\le2|\zeta|/|w|$.
(c) For all $n\ge1$, $r>0$: $\ \tilde\gamma_x\{\kappa_x\ge1\}\le(2^m+1)e^{-r^2/16}$.

*Proof.* (a) Take an orthonormal basis $x,b_1,\dots,b_m$ of $\mathbb R^{m+1}$. Real orthogonal maps preserve $\gamma$, so
$(w,\zeta_1,\dots,\zeta_m)=(x\cdot z,b_1\cdot z,\dots,b_m\cdot z)$ are i.i.d. $N_{\mathbb C}(0,1)$ under $\gamma$ and $\zeta=\sum\zeta_ib_i$. The density of
$\tilde\gamma_x$ with respect to $\gamma$ is $|w|^{2n}/n!$, which has $\gamma$-integral $\mathbb E\,\mathrm{Exp}(1)^n/n!=1$ and depends on $w$ only; so
$\zeta$ keeps its law and stays independent of $w$, whose density becomes $\propto|w|^{2n}e^{-|w|^2}$.
(b) Let $\ell=\ell(z)$, $\delta=\delta(x,\ell)$; replacing $\ell$ by $-\ell$ we may write $\ell=\cos\delta\,x+\sin\delta\,e$ with $e\perp x$ a real unit
vector. Since $\ell$ maximises $|u\cdot z|$ over real unit $u$,
$|w|=|x\cdot z|\le|\ell\cdot z|=|\cos\delta\,w+\sin\delta\,(e\cdot\zeta)|\le\cos\delta|w|+\sin\delta|\zeta|$. If $\delta>0$ this gives
$|w|\tan(\delta/2)=|w|\frac{1-\cos\delta}{\sin\delta}\le|\zeta|$, and $\tan(\delta/2)=\frac{\sin\delta}{1+\cos\delta}\ge\frac{\sin\delta}2$.
(c) If $r^2>n$ then $\kappa_x\le n/r^2<1$. Let $r^2\le n$. On $\{|w|^2>n/2\}\cap\{|\zeta|^2<r^2/8\}$, (b) gives
$\kappa_x=n\sin^2\delta/r^2\le4n|\zeta|^2/(r^2|w|^2)<1$. By Chernoff, $\mathbb P(\mathrm{Gamma}(n+1)\le n/2)\le e^{n/2}2^{-n-1}\le e^{-n/6}\le e^{-r^2/16}$
and $\mathbb P(\mathrm{Gamma}(m)\ge r^2/8)\le\mathbb Ee^{\mathrm{Gamma}(m)/2}e^{-r^2/16}=2^me^{-r^2/16}$. $\square$

[numerical] `code_A/check_truncation.py` confirms (b) on samples (the ratio $\sin\delta/(2|\zeta|/|w|)$ never exceeded $0.5$) and shows
$\operatorname{Var}G_r(x)=\mathbb E_{\tilde\gamma_x}(1-\chi(\kappa_x))^2$ essentially independent of $n\in\{10^2,10^3,10^4\}$ and falling from
$\approx0.07$ ($r=1$) to $\approx5\cdot10^{-5}$ ($r=2$) and below $10^{-8}$ ($r=3$) for $m=2$.

**Lemma 7.2 (tangential derivatives of the kernels at a point).** Let $n\ge12$, $r\ge1$, $c\in\mathbb S^m$, $0\le k\le3$ and let
$a_1,\dots,a_k\in c^\perp$ be unit vectors. Then
$$\bigl\|n^{-k/2}\partial_{a_1}\cdots\partial_{a_k}\Phi_x\big|_{x=c}\bigr\|_H^2\le C_me^{-r^2/32},\qquad
\bigl\|n^{-k/2}\partial_{a_1}\cdots\partial_{a_k}\Xi_x\big|_{x=c}\bigr\|_H^2\le C_m\quad(\Xi\in\{\varphi,\Psi\}).$$

*Proof.* Fix $z\in\Omega_0$, write $z=wc+\zeta$ as in Lemma 7.1, $\theta=\delta(c,\ell(z))$, and let $q(x)=(\hat x\cdot\ell)^2$, so
$\kappa_x=\frac n{r^2}(1-q(x))$. At $x=c$, for $a,b\perp c$ unit: $\partial_aq(c)=2(c\cdot\ell)(a\cdot\ell)$,
$\partial_a\partial_bq(c)=2(a\cdot\ell)(b\cdot\ell)-2(a\cdot b)(c\cdot\ell)^2$ (differentiate $(x\cdot\ell)^2|x|^{-2}$), and third derivatives of $q$ at unit
points are bounded by an absolute constant $C_0$ ($q(x)=Q(x/|x|)$ with $Q(y)=(y\cdot\ell)^2$). Moreover $|a\cdot\ell|=|a\cdot P_{c^\perp}\ell|\le\sin\theta$.
Every derivative $\chi^{(j)}(\kappa_c)$, $j\ge1$, vanishes unless $1\le\kappa_c\le4$, where $\sqrt n\sin\theta=r\sqrt{\kappa_c}\le2r$. Hence on that set
$|n^{-1/2}\partial_a\kappa|\le2\sqrt n\sin\theta/r^2\le4/r$, $|n^{-1}\partial_a\partial_b\kappa|\le4/r^2$, $|n^{-3/2}\partial^3\kappa|\le C_0/r^2$, and by
the chain rule (Faà di Bruno, orders $\le3$) $|n^{-|T|/2}\partial_{a_T}\chi(\kappa_x)|_{x=c}|\le B:=C(C_0)B_\chi$ for $1\le|T|\le3$, $r\ge1$; these
derivatives vanish unless $\kappa_c\ge1$. For $S\subset\{1,\dots,k\}$, $\partial_{a_S}\varphi_x(z)=(n!)^{-1/2}n(n-1)\cdots(n-|S|+1)(x\cdot\bar z)^{n-|S|}\prod_{i\in S}(a_i\cdot\bar z)$,
and at $x=c$: $|c\cdot z|=|w|$, $|a_i\cdot z|=|a_i\cdot\zeta|\le|\zeta|$; hence $|n^{-|S|/2}\partial_{a_S}\varphi_c(z)|\le|\varphi_c(z)|(\sqrt n|\zeta|/|w|)^{|S|}$.
By the Leibniz rule, for $\Xi=\Phi$ (where $\omega_x=1-\chi(\kappa_x)$ and all its derivatives vanish unless $\kappa_c\ge1$):
$$|n^{-k/2}\partial_{a_1}\cdots\partial_{a_k}\Phi_c(z)|\le2^kB\,|\varphi_c(z)|\sum_{j=0}^k\Bigl(\frac{\sqrt n|\zeta|}{|w|}\Bigr)^j\mathbf 1\{\kappa_c(z)\ge1\}.$$
Square, integrate against $\gamma$, use $(\sum_0^ky_j)^2\le(k+1)\sum y_j^2$, $|\varphi_c|^2\gamma=\tilde\gamma_c$ and Cauchy–Schwarz:
$$\|\cdot\|_H^2\le4^kB^2(k+1)\sum_{j=0}^k\Bigl(\mathbb E_{\tilde\gamma_c}\bigl(n|\zeta|^2/|w|^2\bigr)^{2j}\Bigr)^{1/2}\tilde\gamma_c\{\kappa_c\ge1\}^{1/2}.$$
By Lemma 7.1(a), $\mathbb E(n|\zeta|^2/|w|^2)^{2j}=n^{2j}\,\mathbb E|w|^{-4j}\,\mathbb E|\zeta|^{4j}$, with
$\mathbb E|w|^{-4j}=\Gamma(n+1-2j)/\Gamma(n+1)=\prod_{i<2j}(n-i)^{-1}\le(2/n)^{2j}$ for $n\ge4j$ and $\mathbb E|\zeta|^{4j}=m(m+1)\cdots(m+2j-1)$; so for
$j\le3\le n/4$ it is at most $16^j(m+6)^{6}$. With Lemma 7.1(c) the first bound follows. For $\Xi\in\{\varphi,\Psi\}$ drop the indicator
(for $\varphi$ the factor $B$ is replaced by $1$). $\square$

**Corollary 7.3 (centred charts).** For $c\in\mathbb S^m$ and a linear isometry $O:\mathbb R^m\to c^\perp$ let
$\psi_{c,O}(u)=(c+Ou/\sqrt n)/|c+Ou/\sqrt n|$, $u\in\mathbb R^m$, and for $g\in\{f,F_r,G_r\}$ let $g^{c,O}=g\circ\psi_{c,O}$. For $n\ge12$, $r\ge1$,
$|\beta|\le3$:
$$\operatorname{Var}\partial^\beta G_r^{c,O}(0)\le C_me^{-r^2/32},\qquad\operatorname{Var}\partial^\beta F_r^{c,O}(0)\le C_m,\qquad\operatorname{Var}\partial^\beta f^{c,O}(0)\le C_m ,$$
and $(f^{c,O}(0),\nabla f^{c,O}(0))\sim N(0,I_{m+1})$.

*Proof.* By homogeneity $g^{c,O}(u)=\varrho(u)\,g(c+Ou/\sqrt n)$ with $\varrho(u)=(1+|u|^2/n)^{-n/2}$, an even function with $\varrho(0)=1$,
$\partial_i\partial_j\varrho(0)=-\delta_{ij}$ and vanishing first and third derivatives at $0$. By Leibniz, $\partial^\beta g^{c,O}(0)$ is a sum of at most
four terms $\pm n^{-|\beta'|/2}\partial_{Oe_{\beta'}}g(c)$, $|\beta'|\le|\beta|$, and $n^{-|\beta'|/2}\partial_{Oe_{\beta'}}g(c)=W(n^{-|\beta'|/2}\partial_{Oe_{\beta'}}\Xi_c)$
a.s. (Lemma 6.2). Apply Lemma 7.2 with $a_i=Oe_{j_i}\perp c$. Finally $\mathbb Ef(c)^2=1$,
$\mathbb Ef(c)\partial_af(c)=n(c\cdot a)=0$ and $\mathbb E\partial_af(c)\partial_bf(c)=n(a\cdot b)+n(n-1)(c\cdot a)(c\cdot b)=n(a\cdot b)$ for $a,b\perp c$. $\square$

**Lemma 7.4 (covariance of the remainder).** For $x,y\in\mathbb S^m$: $|\mathbb EG_r(x)G_r(y)|\le3\exp(-n\delta(x,y)^2/(2\pi^2))$.

*Proof.* $|\mathbb EG_r(x)G_r(y)|=|\langle\Phi_x,\Phi_y\rangle|\le\int|\varphi_x||\varphi_y|d\gamma$ since $0\le1-\chi\le1$. Replacing $y$ by $-y$ changes
neither side, so let $t=x\cdot y\ge0$; put $\alpha=\sqrt{(1+t)/2}$, $\beta=\sqrt{(1-t)/2}$ and orthonormal $p,q$ with $x=\alpha p+\beta q$, $y=\alpha p-\beta q$
(if $t=1$ take any $q$). With $P=p\cdot z$, $Q=q\cdot z$ (independent $N_{\mathbb C}(0,1)$): $|x\cdot z||y\cdot z|=|\alpha^2P^2-\beta^2Q^2|\le\alpha^2|P|^2+\beta^2|Q|^2$, so
$$\int|\varphi_x||\varphi_y|d\gamma\le\frac{\mathbb E(\alpha^2|P|^2+\beta^2|Q|^2)^n}{n!}=\sum_{j=0}^na^jb^{n-j},\qquad a=\cos^2\tfrac\delta2,\ b=\sin^2\tfrac\delta2,\ \delta=\delta(x,y).$$
If $\delta\le\pi/3$ then $a-b=t\ge\frac12$ and the sum is $\frac{a^{n+1}-b^{n+1}}{a-b}\le2a^n\le2e^{-n\sin^2(\delta/2)}\le2e^{-n\delta^2/\pi^2}$. If
$\pi/3<\delta\le\pi/2$ then $a\le\frac34$ and the sum is $\le(n+1)(3/4)^n\le3e^{-n/8}\le3e^{-n\delta^2/(2\pi^2)}$ (the function
$(n+1)(3/4)^ne^{n/8}$ is at most $2.7$). $\square$ [numerical: the ratio of the sum to the bound is at most $0.38$ over a grid of $n,\delta$.]

## 8. Charts, cells, colouring [proved; new (elementary)]

**Face charts.** For $i\in\{0,\dots,m\}$ identify $e_i^\perp\subset\mathbb R^{m+1}$ with $\mathbb R^m$ (delete the $i$-th coordinate) and let
$y_i(v)=(e_i+v)/|e_i+v|$, $v\in\mathbb R^m$: a diffeomorphism onto the open hemisphere $\{x_i>0\}$. The *face*
$\mathbb F_i=y_i([-1,1]^m)=\{x\in\mathbb S^m:x_i\ge|x_k|\ \forall k\}$. For a function $g$ on $\mathbb S^m$ put $g^{(i)}(u)=g(y_i(u/\sqrt n))$.

(8.1) $Dy_i(v)\delta=P_{x^\perp}\delta/\varrho$ with $x=y_i(v)$, $\varrho=|e_i+v|=(1+|v|^2)^{1/2}$; for $\delta\perp e_i$,
$|\delta|^2\ge|P_{x^\perp}\delta|^2=|\delta|^2-(v\cdot\delta)^2/\varrho^2\ge|\delta|^2/\varrho^2$. So the singular values of $Dy_i(v)$ lie in
$[\varrho^{-2},\varrho^{-1}]$, $y_i$ is $1$-Lipschitz into $(\mathbb S^m,\text{geodesic})$, and its Jacobian is
$(x\cdot e_i)\varrho^{-m}=\varrho^{-(m+1)}$. On $[-1,1]^m$, $\varrho^2\le1+m$.

(8.2) $\mathcal D:=\bigcup_i\mathbb F_i$ and $-\mathcal D$ cover $\mathbb S^m$; the $2m+2$ sets $\pm\operatorname{int}\mathbb F_i$ are pairwise disjoint, and
$\partial\mathbb F_i$ is a null set. (A point with a unique coordinate of maximal modulus lies in the interior of exactly one $\pm\mathbb F_i$; the other
points form a finite union of great-sphere pieces.)

**Lemma 8.1 (transition to centred charts).** Let $v_0\in[-1,1]^m$, $u_0=\sqrt nv_0$, $\varrho_0=|e_i+v_0|$, $c=y_i(v_0)$, and let
$O:\mathbb R^m\to c^\perp$ be a linear isometry. On the half-space $H=\{u:\varrho_0+c\cdot(u-u_0)/\sqrt n>0\}\supset B(u_0,\sqrt n\varrho_0)$ put
$$T(u)=\frac{O^{-1}P_{c^\perp}(u-u_0)}{\varrho_0+c\cdot(u-u_0)/\sqrt n}\qquad(u-u_0\in e_i^\perp\subset\mathbb R^{m+1}).$$
Then: (a) $y_i(u/\sqrt n)=\psi_{c,O}(T(u))$ on $H$, hence $g^{(i)}=g^{c,O}\circ T$ there. (b) $T(u_0)=0$ and $L:=DT(u_0)=\varrho_0^{-1}O^{-1}P_{c^\perp}|_{e_i^\perp}$ has
singular values in $[\varrho_0^{-2},\varrho_0^{-1}]\subset[(1+m)^{-1},1]$ and $|\det L|=\varrho_0^{-(m+1)}$. (c) $|D^jT(u_0)|\le j!$ for $j\ge1$.
(d) $T$ is a diffeomorphism of $H$ onto $H'=\{u':\varrho_0^{-1}+e_i\cdot Ou'/\sqrt n>0\}\supset B(0,\sqrt n/\varrho_0)$, with inverse
$T^{-1}(u')=u_0+\dfrac{Ou'-\varrho_0(e_i\cdot Ou')c}{\varrho_0^{-1}+e_i\cdot Ou'/\sqrt n}$.
(e) If along a sequence $n\to\infty$ we have $v_0\to v_*$ and $O\to O_*$ (so $c\to c_*=y_i(v_*)$), then $T(u_0+\cdot)\to L_*$ and
$T^{-1}(\cdot)-u_0\to L_*^{-1}$ uniformly on compact sets, where $L_*=\varrho_*^{-1}O_*^{-1}P_{c_*^\perp}|_{e_i^\perp}$.

*Proof.* (a) $e_i+u/\sqrt n=\varrho_0c+(u-u_0)/\sqrt n=\bigl(\varrho_0+c\cdot(u-u_0)/\sqrt n\bigr)c+P_{c^\perp}(u-u_0)/\sqrt n$; divide by the
(positive) coefficient of $c$ and normalise. (b) Differentiate; the singular values are those of $Dy_i(v_0)$ (8.1), and the Jacobian identity
follows likewise. (c) $T(u_0+h)=A h\cdot\sum_{k\ge0}(-b\cdot h)^k$ with $|A|\le\varrho_0^{-1}\le1$, $|b|\le1/(\varrho_0\sqrt n)\le1$; the $j$-th derivative at $0$ of
$h\mapsto Ah\,(b\cdot h)^{j-1}$ has norm $\le j!|A||b|^{j-1}$. (d) Solve (a) for $u$: $e_i\cdot(\text{numerator})=e_i\cdot Ou'-\varrho_0(e_i\cdot Ou')(e_i\cdot c)=0$
as $e_i\cdot c=\varrho_0^{-1}$, so the right side lies in $e_i^\perp$. Both $u\in H$ and $u'\in H'$ describe the same open set of directions,
namely the rays through $\{x\in\mathbb S^m:x_i>0,\ c\cdot x>0\}$ (for $u\in H$: the $e_i$-coordinate of $e_i+u/\sqrt n$ is $1$ and
$c\cdot(e_i+u/\sqrt n)>0$; for $u'\in H'$: the $c$-coordinate of $c+Ou'/\sqrt n$ is $1$ and $e_i\cdot(c+Ou'/\sqrt n)>0$), and $T$, $T^{-1}$ are the
two induced bijections (normalise the $c$-coordinate, resp. the $e_i$-coordinate, to
$1$); a direct substitution verifies the formula. (e) Both formulas converge uniformly on compacts (the denominators tend to $\varrho_*$, resp. $\varrho_*^{-1}$); the limits are
mutually inverse since the identities in (d) pass to the limit. $\square$

**Corollary 8.2 (face-chart bounds).** For $n\ge12$, $r\ge1$, every $i$, every $u\in[-\sqrt n,\sqrt n]^m$ and $|\beta|\le3$:
$\operatorname{Var}\partial^\beta G_r^{(i)}(u)\le C_me^{-r^2/32}$ and $\operatorname{Var}\partial^\beta F_r^{(i)}(u)+\operatorname{Var}\partial^\beta f^{(i)}(u)\le C_m$. The Gaussian
vector $(f^{(i)}(u),\nabla f^{(i)}(u))$ has a density bounded by $D_m:=(2\pi)^{-(m+1)/2}(1+m)^m$.

*Proof.* Apply Lemma 8.1 with $u_0=u$. By Faà di Bruno, $\partial^\beta(g^{c,O}\circ T)(u_0)=\sum_{1\le|\beta'|\le|\beta|}\partial^{\beta'}g^{c,O}(0)P_{\beta\beta'}$ where
$P_{\beta\beta'}$ are universal polynomials in the entries of $D^jT(u_0)$, $j\le3$, hence bounded by $C_m$ (Lemma 8.1(c)). Corollary 7.3 gives the variance
bounds. Also $(f^{(i)}(u),\nabla f^{(i)}(u))=(f^{c,O}(0),L^{\mathsf T}\nabla f^{c,O}(0))\sim N(0,\operatorname{diag}(1,L^{\mathsf T}L))$ and
$\det(L^{\mathsf T}L)^{-1/2}\le(1+m)^m$. $\square$

**Cells.** Fix $s\ge16$ and let $n\ge s^2$. Put $K=\lceil2\sqrt n/s\rceil$ and $s'=2\sqrt n/K\in[s/2,s]$. For $i\in\{0,\dots,m\}$ and
$k\in\{0,\dots,K-1\}^m$ let $Q_{i,k}=-\sqrt n\mathbf 1+s'(k+[0,1]^m)$ (closed cubes tiling $[-\sqrt n,\sqrt n]^m$), let $Q^-_{i,k}$, $Q^{--}_{i,k}$ be the
open concentric cubes of sides $s'-2$, $s'-4$, and let $C_{i,k}=y_i(Q_{i,k}/\sqrt n)\subset\mathbb F_i$. Let $J=\{(i,k)\}$; $|J|=(m+1)K^m$. We write
$\operatorname{vol}_n=n^{m/2}\operatorname{vol}$ (the volume of $\sqrt n\,\mathbb S^m$), $d$ for the geodesic distance on $\mathbb S^m$, and
$\delta(A,B)=\min(d(A,B),d(A,-B))$.

**Lemma 8.3 (cells).** (a) The $2|J|$ sets $\pm C_j$ are compact, have pairwise disjoint interiors and null boundaries, and cover $\mathbb S^m$;
$\sum_{j\in J}\operatorname{vol}_n(C_j)=\frac12\operatorname{vol}(\mathbb S^m)n^{m/2}$. (b) $(1+m)^{-(m+1)/2}(s/2)^m\le\operatorname{vol}_n(C_j)\le s^m$ and
$\operatorname{diam}_dC_j\le\sqrt m\,s'/\sqrt n$. (c) With $A_m=\omega_m(1+m)^{(m+1)/2}$ ($\omega_m$ = a bound for the volume of geodesic balls of radius $\rho$ in
$\mathbb S^m$ divided by $\rho^m$): for $t\ge0$ and $j\in J$, $\#\{k\in J:\delta(C_j,C_k)\le t/\sqrt n\}\le A_m(2t/s+2\sqrt m)^m$.
(d) If $4r^2\le n$ and $\theta_0=\arcsin(2r/\sqrt n)$, then $J$ is the disjoint union of $P\le1+A_m(4\pi r/s+2\sqrt m)^m$ classes $J_1,\dots,J_P$ such
that $\delta(C_j,C_k)>2\theta_0$ for distinct $j,k$ in the same class. (e) For every $j\in J$:
$\sum_{k\in J}e^{-n\delta(C_j,C_k)^2/(2\pi^2)}\le S_m:=A_m\sum_{t\ge0}(2t+2+2\sqrt m)^me^{-t^2/(2\pi^2)}<\infty$.

*Proof.* (a) From (8.2) and the tiling. (b) By (8.1), $\operatorname{vol}_n(C_j)=\int_{Q_j}\varrho(u/\sqrt n)^{-(m+1)}du\in[(1+m)^{-(m+1)/2}s'^m,s'^m]$, and
$y_i$ is 1-Lipschitz. (c) If $\delta(C_j,C_k)\le t/\sqrt n$ there is $\sigma_k=\pm1$ with $\sigma_kC_k\subset B_d(x_j,(t+2\sqrt ms')/\sqrt n)$ for a fixed
$x_j\in C_j$; the sets $\sigma_kC_k$ for distinct $k$ are distinct members of the family in (a), so have disjoint interiors; compare volumes using (b)
and $s'\ge s/2$. (d) $2\theta_0\sqrt n\le2\pi r$; the conflict graph has maximal degree $\le A_m(4\pi r/s+2\sqrt m)^m$ by (c); colour greedily.
(e) Group $k$ by $t=\lfloor\sqrt n\,\delta(C_j,C_k)\rfloor$ and use (c) with $t+1$ and $s\ge1$. $\square$

**Lemma 8.4 (counts are chart-invariant).** Let $V\subset\mathbb R^m$ be open, $Y:V\to\mathbb S^m$ a homeomorphism onto an open set, $g\in C(\mathbb S^m)$,
and $U$ open with $\bar U\subset V$ compact. Then $N(g\circ Y;U)=N(g;Y(U))$, where $N(\cdot;U)$ counts the connected components of the zero set
contained in $U$.

*Proof.* A component of $Z(g)$ contained in the open set $Y(U)$ (whose closure is $Y(\bar U)$) is a component of the compact set
$Z(g)\cap Y(\bar U)$, and conversely a component of $Z(g)\cap Y(\bar U)$ contained in $Y(U)$ is a component of $Z(g)$ (9.2(a) below; the
proof there is purely topological). The same holds for $g\circ Y$ and $U$, and $Y$ maps $Z(g\circ Y)\cap\bar U$ homeomorphically onto
$Z(g)\cap Y(\bar U)$, carrying the components lying in $U$ to those lying in $Y(U)$. $\square$

## 9. Tools transplanted from the planar proof of N095 (1)

References are to `paper/nodal-concentration-bf/main.tex` ("the planar paper"; Lemma 2.1 = `lem:wn`, 2.3 = `lem:morrey`,
2.5 = `lem:hoeffding`, 2.6 = `lem:convex`, 3.1 = `lem:stab`, 3.2 = `cor:count`, 4.1 = `lem:fewbad`, 5.1 = `prop:mean`). For $\mu>0$, $u\in C^1(\mathbb R^m)$ and $A\subset\mathbb R^m$:
$\mathrm{Crit}_\mu(u;A)=\{x\in A:|u(x)|\le\mu,\ |\nabla u(x)|\le\mu\}$. $\Lambda(x,t)=x+[-\frac t2,\frac t2]^m$, $\Lambda^\circ(x,t)$ its interior.

**9.1 Stability lemma in $\mathbb R^m$ [proved; transplanted, one-line change].** *Let $u\in C^2(\mathbb R^m)$, $g\in C(\mathbb R^m)$, $\mu,\lambda>0$,
$\ell=\mu/\lambda$, $\Gamma$ a compact component of $Z(u)$, $W_\Gamma=\{x:\operatorname{dist}(x,\Gamma)<\ell\}$, and assume (a) every $x\in W_\Gamma$
has $|u(x)|>\mu$ or $|\nabla u(x)|>\lambda$; (b) $\sup_{W_\Gamma}|g|<\mu$. Let $A_\Gamma$ be the component of $\{|u|<\mu\}$ containing $\Gamma$.
Then $A_\Gamma\subset W_\Gamma$, $Z(u+g)$ has a component $C_\Gamma\subset A_\Gamma$, and distinct $\Gamma,\Gamma'$ satisfying (a) have disjoint
$A_\Gamma,A_{\Gamma'}$; so $\Gamma\mapsto C_\Gamma$ is injective.*
Proof: the planar proof (Lemma 3.1 of the planar paper) verbatim, with "compact $C^2$ closed curve" replaced by "compact embedded
$C^2$ hypersurface" and "tangent line" by "tangent hyperplane": $\Psi(p,s)=\varphi_p(s)$ on the $m$-manifold $\Gamma\times(-\mu,\mu)$ is $C^1$
and injective, $\partial_s\Psi=X$ is transversal to $\{u=s\}$ ($Xu=1$), and $D_p\Psi(\cdot,s)$ is the differential of the time-$s$ flow map (a
local diffeomorphism) restricted to $T_p\Gamma$, which it maps injectively into $T\{u=s\}$; so $\Psi$ is an injective local diffeomorphism,
hence open. Steps 2 and 3 use only $u$, $g$ and compactness and are dimension-free.

**9.2 Counting facts [proved; transplanted unchanged].** For $U\subset\mathbb R^m$ bounded open (Corollary 3.2 of the planar paper, same
proofs; in (c) "a single $C^2$ arc" becomes "a connected $C^2$ hypersurface patch"): (a) locality — the components of $Z(u)$ contained in $U$
are the components of $Z(u)\cap\bar U$ contained in $U$ (purely topological; holds verbatim for continuous functions on $\mathbb S^m$ and open
$U\subset\mathbb S^m$); (b) superadditivity over disjoint open subsets (also on $\mathbb S^m$); (c) lower semicontinuity: if $u\in C^2$ and
$|u|+|\nabla u|>0$ on $\bar U$ then $N(u;U)<\infty$ and $N(v;U)\ge N(u;U)$ whenever $\sup_{\bar U}|v-u|<\tau(u,U)$; (d) measurability of
$N(\Phi;U)$ for $C^2$ random fields with a.s. $|\Phi|+|\nabla\Phi|>0$ on $\bar U$, and of the truncated counts below (the indicator of
$\{\mathrm{Crit}_\mu=\varnothing\}$ plays the role of $\Omega'$).

**9.3 Morrey in $\mathbb R^m$ [proved; transplanted, exponent changed].** Let $p=2m$. There is $C_{M,m}$ with
$\sup_U|\phi|^p\le C_{M,m}\int_U(|\phi|^p+\sum_{i=1}^m|\partial_i\phi|^p)\,dx$ for every closed unit cube $U\subset\mathbb R^m$ and $\phi\in C^1$.
Proof: as in Lemma 2.3 of the planar paper, from $|\phi(x)-\phi_U|\le\frac{(\sqrt m)^m}{m}\int_U|x-y|^{1-m}|\nabla\phi(y)|dy$ (GT01, Lemma 7.16)
and Hölder with exponents $p/(p-1)$, $p$; the kernel $|x-y|^{(1-m)p/(p-1)}$ is integrable on $U$ because $p>m$.

**9.4 Hoeffding over colour classes, unequal means [proved; transplanted, trivial change].** *Let $(X_j)_{j\in J}$ take values in
$[0,M]$, $J=\bigsqcup_{a=1}^PJ_a$, with $(X_j)_{j\in J_a}$ independent for each $a$. Then for $t>0$,
$\mathbb P\{\sum_JX_j\le\sum_J\mathbb EX_j-t|J|\}\le e^{-2t^2|J|/(PM^2)}$.* Proof: that of Lemma 2.5 of the planar paper with $m_X$ replaced by
$m_j=\mathbb EX_j$: $\mathbb P\{\dots\}\le e^{\theta(\sum m_j-t|J|)}\prod_a(\mathbb Ee^{-\theta P\sum_{J_a}X_j})^{1/P}\le e^{-\theta t|J|+\theta^2PM^2|J|/8}$,
then $\theta=4t/(PM^2)$.

**9.5 Few bad cells (Borell–TIS) [proved; transplanted, stationarity removed].** *Let $(E_j)_{j\in J}$ be compact subsets of a metric
space $T$, $H$ a centred Gaussian field on $T$ with continuous paths and covariance $K_H(x,y)$,
$m_H^2=\max_j\mathbb E\sup_{E_j}H^2$, $\sigma_H^2=\max_j\sum_k\sup_{x\in E_j,y\in E_k}|K_H(x,y)|$. If $\mu>0$, $\delta\in(0,1]$ and
$\mu\sqrt\delta\ge2m_H$, then $\mathbb P\{\#\{j:\sup_{E_j}|H|\ge\mu\}\ge\delta|J|\}\le\exp(-\mu^2\delta|J|/(8\sigma_H^2))$.*
Proof: Lemma 4.1 of the planar paper verbatim (countable dense subsets of $E_j$ instead of rational points; the Schur test is applied to
the symmetric matrix $(K_H(t_j,t_k))_{j,k}$; stationarity was never used there).

**9.6 Convex sets in $\mathbb R^m$ [proved; transplanted].** For a bounded open convex $K\subset\mathbb R^m$ and $\tau>0$:
$\operatorname{vol}\{x\in K:\operatorname{dist}(x,\mathbb R^m\setminus K)\le\tau\}\le\tau\operatorname{per}K$ (coarea formula and monotonicity of
perimeter under inclusion of convex sets, as in Lemma 2.6(a) of the planar paper). Hence the closed cubes $\Lambda(ak,a)$, $k\in\mathbb Z^m$,
contained in $K$ number at least $(\operatorname{vol}K-\sqrt m\,a\operatorname{per}K)/a^m$.

## 10. Uniform one-cell estimates [proved; new]

Throughout this section $s\ge16$, $n\ge\max(12,s^2)$, $r\ge1$, $p=2m$, and the cells are those of §8.

**Lemma 10.1 (suprema).** For $j=(i,k)\in J$, $g\in\{G_r,F_r,f\}$ and $|\alpha|\le2$:
$\mathbb E\sup_{Q_j}|\partial^\alpha g^{(i)}|^p\le C_ms^mV_g^{p/2}$, with $V_{G_r}=e^{-r^2/32}$ and $V_{F_r}=V_f=1$. Consequently:
(a) $m_r(s):=\max_j(\mathbb E\sup_{C_j}G_r^2)^{1/2}\le C_ms^{1/2}e^{-r^2/64}$;
(b) $\mathbb P\{\sup_{Q_j}|G_r^{(i)}|\ge\mu\}+\mathbb P\{\sup_{Q_j}|\nabla G_r^{(i)}|\ge\mu\}\le C_m\mu^{-p}s^me^{-pr^2/64}$;
(c) $\mathbb P\{\sup_{Q_j}|\nabla f^{(i)}|>A\}+\mathbb P\{\sup_{Q_j}\|\nabla^2f^{(i)}\|>A\}\le C_ms^mA^{-p}$.
All bounds are uniform in $n\ge\max(12,s^2)$ and $j$.

*Proof.* $Q_j$ (side $s'\in[s/2,s]$) is the union of at most $\lceil s'\rceil^m\le2^ms^m$ closed unit cubes contained in $Q_j$. Apply 9.3
pathwise to $\phi=\partial^\alpha g^{(i)}\in C^1$ on each of them, take expectations (Fubini), and use
$\mathbb E|Y|^p=c_p(\operatorname{Var}Y)^{p/2}$ for centred Gaussian $Y$ together with Corollary 8.2 (derivatives of order $\le3$, at points of
$Q_j\subset[-\sqrt n,\sqrt n]^m$). (a) $\mathbb E\sup G^2\le(\mathbb E\sup|G|^p)^{2/p}$ and $s^{2m/p}=s$. (b), (c): Markov's inequality, with
$|\nabla\phi|\le\sqrt m\max_l|\partial_l\phi|$ and $\|\nabla^2\phi\|\le m\max_{l,l'}|\partial_l\partial_{l'}\phi|$. $\square$

**Lemma 10.2 (uniform Bulinskaya).** For $j=(i,k)\in J$, $\mu\in(0,1]$ and $A\ge1$:
$$\mathbb P\{\mathrm{Crit}_\mu(f^{(i)};Q_j)\ne\varnothing\}\le2^{m+1}D_m(s+1)^m(1+A\sqrt m)^{m+1}\mu+C_ms^mA^{-p}.$$
Hence for every $\varepsilon'>0$ there is $\mu_*(\varepsilon',s,m)>0$ with $\mathbb P\{\mathrm{Crit}_\mu(f^{(i)};Q_j)\ne\varnothing\}\le\varepsilon'$ for all
$\mu\le\mu_*$, all $n\ge\max(12,s^2)$ and all $j$. Moreover, for every $n\ge1$, almost surely $f_n$ has no point of $\mathbb S^m$ where $f_n$ and
its spherical gradient vanish; and almost surely $F_{BF}$ has no point where $F_{BF}$ and $\nabla F_{BF}$ vanish.

*Proof.* Tile $Q_j$ into at most $(s/\mu+1)^m\le((s+1)/\mu)^m$ closed cubes of side $\le\mu$ with centres $u_l\in Q_j$. On the event
$\{\sup_{Q_j}|\nabla f^{(i)}|\le A,\ \sup_{Q_j}\|\nabla^2f^{(i)}\|\le A\}$, a point of $\mathrm{Crit}_\mu(f^{(i)};Q_j)$ in the cube of $u_l$
forces $|f^{(i)}(u_l)|\le(1+A\sqrt m)\mu$ and $|\nabla f^{(i)}(u_l)|\le(1+A\sqrt m)\mu$, an event of probability at most
$D_m(2(1+A\sqrt m)\mu)^{m+1}$ (Corollary 8.2). Sum over $l$ and add Lemma 10.1(c). For the second claim choose $A$ with
$C_ms^mA^{-p}\le\varepsilon'/2$, then $\mu_*$. For the a.s. statements: the events $\{\mathrm{Crit}_\mu\ne\varnothing\}$ decrease as $\mu\downarrow0$ to
$\{\exists u\in Q_j:f^{(i)}(u)=0,\nabla f^{(i)}(u)=0\}$, whose probability is therefore $\le C_ms^mA^{-p}$ for every $A$, i.e. $0$; the
cells cover $\mathcal D$, and $f(-x)=\pm f(x)$. This covers $n\ge\max(12,s^2)$ with $s=16$; for the finitely many remaining $n$ the same argument
runs with $n$-dependent constants (the variances of derivatives of order $\le3$ are finite and $(f,\nabla_Sf)$ is nondegenerate at every point
by Corollary 7.3's covariance computation, which holds for all $n\ge1$). For $F_{BF}$ the same net argument applies on any cube (stationary,
$(F_{BF}(0),\nabla F_{BF}(0))\sim N(0,I_{m+1})$, derivatives of all orders have bounded variance); this is also NS16, Lemma 6. $\square$

## 11. The local limit and the means of the cell counts [proved; new]

**Lemma 11.1 (coefficient coupling).** Let $(\xi_\beta)_{\beta\in\mathbb Z_{\ge0}^m}$ be i.i.d. $N(0,1)$. For $n\ge1$ let
$c_{n,\beta}=\bigl(n!/((n-|\beta|)!\,n^{|\beta|})\bigr)^{1/2}=\prod_{i<|\beta|}(1-i/n)^{1/2}\in(0,1]$ and
$$h_n(u)=\Bigl(1+\frac{|u|^2}n\Bigr)^{-n/2}\sum_{|\beta|\le n}c_{n,\beta}\,\xi_\beta\frac{u^\beta}{\sqrt{\beta!}},\qquad
F_{BF}(u)=e^{-|u|^2/2}\sum_{\beta}\xi_\beta\frac{u^\beta}{\sqrt{\beta!}}\qquad(u\in\mathbb R^m).$$
(a) For every $n$, $c\in\mathbb S^m$ and linear isometry $O:\mathbb R^m\to c^\perp$, the field $f_n^{c,O}$ (Corollary 7.3) has the law of $h_n$; in
particular so does $f_n^{(0)}=f_n(y_0(\cdot/\sqrt n))$. (b) Almost surely the series for $F_{BF}$ converges in $C^2(\bar B(0,R))$ for every $R$, $F_{BF}$
is a Bargmann–Fock field (covariance $e^{-|u-u'|^2/2}$), and $h_n\to F_{BF}$ in $C^2(\bar B(0,R))$ for every $R$.

*Proof.* (a) Write $\alpha=(\alpha_0,\beta)$, $|\alpha|=n$. For $v\in e_0^\perp\cong\mathbb R^m$, $(e_0+v)^\alpha=v^\beta$ and $n!/\alpha!=n!/((n-|\beta|)!\beta!)$, so
$f_n(e_0+u/\sqrt n)=\sum_{|\beta|\le n}c_{n,\beta}\,\xi_{(n-|\beta|,\beta)}u^\beta/\sqrt{\beta!}$, and by homogeneity
$f_n(y_0(u/\sqrt n))=(1+|u|^2/n)^{-n/2}f_n(e_0+u/\sqrt n)$; the $\xi_{(n-|\beta|,\beta)}$, $|\beta|\le n$, are i.i.d. $N(0,1)$. For general $(c,O)$ take
$R\in O(m+1)$ with $Re_0=c$ and $R|_{e_0^\perp}=O$ (under $e_0^\perp\cong\mathbb R^m$); then $\psi_{c,O}=R\circ y_0(\cdot/\sqrt n)$ and Lemma 6.4 applies.
(b) $\sum_\beta\mathbb P\{|\xi_\beta|>1+|\beta|\}\le\sum_k(k+1)^{m-1}2e^{-(k+1)^2/2}<\infty$, so a.s. $|\xi_\beta|\le K(1+|\beta|)$ for all $\beta$, with $K<\infty$
random. For $R\ge1$, $|u|\le R$, $|\gamma|\le2$: $|\partial^\gamma u^\beta|\le(1+|\beta|)^2R^{|\beta|}$, and $\beta!\ge|\beta|!\,m^{-|\beta|}$. So the
$\gamma$-derivatives of the terms of $g_\infty(u)=\sum_\beta\xi_\beta u^\beta/\sqrt{\beta!}$ are dominated on $\bar B(0,R)$ by
$b_\beta=K(1+|\beta|)^3(R\sqrt m)^{|\beta|}/\sqrt{|\beta|!}$, and $\sum_\beta b_\beta\le\sum_k(k+1)^{m+2}K(R\sqrt m)^k/\sqrt{k!}<\infty$. Hence $g_\infty$ converges in
$C^2(\bar B(0,R))$, and since $0\le1-c_{n,\beta}\mathbf 1_{|\beta|\le n}\le1$ tends to $0$ for each $\beta$, dominated convergence gives
$g_n:=\sum_{|\beta|\le n}c_{n,\beta}\xi_\beta u^\beta/\sqrt{\beta!}\to g_\infty$ in $C^2(\bar B(0,R))$. Also $(1+|u|^2/n)^{-n/2}\to e^{-|u|^2/2}$ in
$C^2(\bar B(0,R))$. Finally $\mathbb Eg_\infty(u)g_\infty(u')=\sum_\beta u^\beta u'^\beta/\beta!=\prod_ie^{u_iu'_i}=e^{u\cdot u'}$, so
$\mathbb EF_{BF}(u)F_{BF}(u')=e^{-|u-u'|^2/2}$. $\square$

Counts of these fields are random variables (9.2(d) and Lemma 10.2), and for a bounded open $U$ the law of $N(g;U)$ depends only on the
law of the $C^1$ field $g|_{\bar U}$ (in 9.2(d), $\{N\ge k\}$ coincides a.s. with the event that $g|_{\bar U}$ lies in an open subset of $C(\bar U)$).

**Lemma 11.2 (Bargmann–Fock counts on linear images of cubes).** Let $\mathcal L_m$ be the compact set of $L\in\mathbb R^{m\times m}$ with
all singular values in $[(1+m)^{-1},1]$. For every $\eta>0$ there is $t_0(\eta,m)$ with
$\mathbb EN(F_{BF};L(\Lambda^\circ(0,t)))\ge(\nu-\eta/2)|\det L|\,t^m$ for all $L\in\mathcal L_m$ and $t\ge t_0$.

*Proof.* By NS16, Theorem 1 ($L^1$ convergence, $S=\Lambda^\circ(0,1)$) there is $a\ge1$ with $\mathbb EN(F_{BF};\Lambda^\circ(0,a))\ge(\nu-\eta/4)a^m$.
$K=L(\Lambda^\circ(0,t))$ is open convex with $\operatorname{vol}K=|\det L|t^m$ and $\operatorname{per}K\le2mt^{m-1}$ ($L$ does not increase
$(m-1)$-volumes as $\|L\|\le1$). By 9.6, $K$ contains at least $(|\det L|t^m-\sqrt m\,a\,2mt^{m-1})/a^m$ cubes $\Lambda(ak,a)$; by superadditivity
(9.2(b)) and stationarity, $\mathbb EN(F_{BF};K)\ge(\nu-\eta/4)|\det L|t^m-2m\sqrt m\,a\,\nu\,t^{m-1}$, which is
$\ge(\nu-\eta/2)|\det L|t^m$ once $t\ge t_0:=8m\sqrt m\,a\nu(1+m)^m/\eta$, because $|\det L|\ge(1+m)^{-m}$. $\square$

**Proposition 11.3 (uniform means of the cell counts of $f_n$).** Let $0<\eta\le\nu/8$. There is $s_0(\eta,m)\ge16$ such that for every
$s\ge s_0$ there is $M_0(s)$, and for every $M\ge M_0(s)$ there is $n_1(s,M)$, with
$$\mathbb E\min\bigl(N(f_n^{(i)};Q_j^{--}),M\bigr)\ge(\nu-2\eta)\operatorname{vol}_n(C_j)\qquad\text{for all }n\ge n_1\text{ and all }j=(i,k)\in J .$$

*Proof.* Choose $s_0\ge\max(16,2t_0+10)$ ($t_0$ from Lemma 11.2) such that $(\nu-\eta/2)(1-10/s)^m>\nu-7\eta/4$ for $s\ge s_0$. Given $s$, choose
$M_0(s)$ with $\mathbb E(N(F_{BF};B(0,\sqrt ms))-M)_+\le\frac\eta4(1+m)^{-(m+1)/2}(s/2)^m$ for $M\ge M_0(s)$ (possible as $\mathbb EN(F_{BF};B(0,\sqrt ms))<\infty$
by NS16, Theorem 1). Suppose the claim fails for some $s\ge s_0$, $M\ge M_0(s)$: there are $n_l\to\infty$ and $j_l=(i_l,k_l)$ with
$\mathbb E\min(N(f_{n_l}^{(i_l)};Q_{j_l}^{--}),M)<(\nu-2\eta)\operatorname{vol}_{n_l}(C_{j_l})$. Let $u_l$ be the centre of $Q_{j_l}$, $v_l=u_l/\sqrt{n_l}$,
$c_l=y_{i_l}(v_l)$, $O_l$ a linear isometry onto $c_l^\perp$, and $T_l$ the map of Lemma 8.1. Passing to a subsequence, $i_l=i$, $v_l\to v_*$,
$O_l\to O_*$ (an isometry onto $c_*^\perp$, $c_*=y_i(v_*)$), $s'_l\to s'_*\in[s/2,s]$. For large $l$, $\bar Q_{j_l}\subset B(u_l,\sqrt{n_l})$ lies in
the domain $H$ of $T_l$. Put $\varrho_*=|e_i+v_*|$ and $L_*=\varrho_*^{-1}O_*^{-1}P_{c_*^\perp}|_{e_i^\perp}\in\mathcal L_m$, so $|\det L_*|=\varrho_*^{-(m+1)}$.
(1) $\operatorname{vol}_{n_l}(C_{j_l})=\int_{Q_{j_l}}|e_i+u/\sqrt{n_l}|^{-(m+1)}du\to|\det L_*|\,s_*'^m$.
(2) By Lemma 8.4 (applied to $Y=y_i(\cdot/\sqrt n)$ and to $Y=\psi_{c_l,O_l}$) and Lemma 8.1(a),
$N(f^{(i)};Q_{j_l}^{--})=N(f;y_i(Q_{j_l}^{--}/\sqrt{n_l}))=N(f^{c_l,O_l};T_l(Q_{j_l}^{--}))$, and by Lemma 11.1(a) the expectation of its minimum with
$M$ equals $\mathbb E\min(N(h_{n_l};T_l(Q_{j_l}^{--})),M)$.
(3) Let $U_*=L_*(\Lambda^\circ(0,s'_*-5))$. By Lemma 8.1(e), $T_l^{-1}(p)-u_l\to L_*^{-1}p$ uniformly on $\bar U_*$, and
$L_*^{-1}\bar U_*=\Lambda(0,s'_*-5)\subset\Lambda^\circ(0,s'_l-4)$ with margin $\ge\frac14$ for large $l$; hence $\bar U_*\subset T_l(Q_{j_l}^{--})$ and
$N(h_{n_l};T_l(Q_{j_l}^{--}))\ge N(h_{n_l};U_*)$ for large $l$.
(4) A.s. $h_{n_l}\to F_{BF}$ uniformly on $\bar U_*$ (Lemma 11.1(b)) and $F_{BF}$ has no singular zero (Lemma 10.2), so
$\liminf_lN(h_{n_l};U_*)\ge N(F_{BF};U_*)$ by 9.2(c); by Fatou, $\liminf_l\mathbb E\min(N(h_{n_l};U_*),M)\ge\mathbb E\min(N(F_{BF};U_*),M)$.
(5) $U_*\subset B(0,\sqrt ms)$ since $\|L_*\|\le1$. With Lemma 11.2 ($t=s'_*-5\ge s/2-5\ge t_0$), $|\det L_*|\ge(1+m)^{-(m+1)/2}$ and $s'_*\ge s/2$:
$$\mathbb E\min(N(F_{BF};U_*),M)\ge\mathbb EN(F_{BF};U_*)-\mathbb E(N(F_{BF};B(0,\sqrt ms))-M)_+\ge|\det L_*|s_*'^m\Bigl[(\nu-\tfrac\eta2)(1-\tfrac{10}s)^m-\tfrac\eta4\Bigr]
>(\nu-2\eta)|\det L_*|s_*'^m .$$
By (1)–(5), $\liminf_l\mathbb E\min(N(f^{(i)};Q_{j_l}^{--}),M)>(\nu-2\eta)\lim_l\operatorname{vol}_{n_l}(C_{j_l})$, a contradiction. $\square$

**Proposition 11.4 (means of the truncated counts).** Let $\eta,s,M,n_1$ be as in Proposition 11.3, $M\ge1$, and
$v_{\min}=(1+m)^{-(m+1)/2}(s/2)^m$. There are $\mu\in(0,1]$ (depending on $m,\eta,s,M$) and then $r_0\ge1$ (depending also on $\mu$) such that for
all $n\ge\max(n_1,12,s^2)$, all $r\ge r_0$ and all $j=(i,k)\in J$, the variable
$$X_j=\min\Bigl(M,\ \mathbf 1\bigl[\mathrm{Crit}_\mu(F_r^{(i)};Q_j)=\varnothing\bigr]\cdot N(F_r^{(i)};Q_j^-)\Bigr)$$
satisfies $\mathbb EX_j\ge(\nu-3\eta)\operatorname{vol}_n(C_j)$. Each $X_j$ is a $[0,M]$-valued random variable and a function of $F_r|_{C_j}$.

*Proof.* By Lemma 10.2 choose $\mu$ with $\mathbb P\{\mathrm{Crit}_{2\mu}(f^{(i)};Q_j)\ne\varnothing\}\le\eta v_{\min}/(2M)$ for all $n\ge\max(12,s^2)$ and
$j$; by Lemma 10.1(b) choose $r_0$ with $\mathbb P\{\sup_{Q_j}|G_r^{(i)}|\ge\mu\}+\mathbb P\{\sup_{Q_j}|\nabla G_r^{(i)}|\ge\mu\}\le\eta v_{\min}/(2M)$ for all
$r\ge r_0$, $n\ge\max(12,s^2)$, $j$. Let $B_j=\{\mathrm{Crit}_{2\mu}(f^{(i)};Q_j)=\varnothing,\ \sup_{Q_j}|G_r^{(i)}|<\mu,\ \sup_{Q_j}|\nabla G_r^{(i)}|<\mu\}$;
$\mathbb P(B_j^c)\le\eta v_{\min}/M$. On $B_j$: (i) $\mathrm{Crit}_\mu(F_r^{(i)};Q_j)=\varnothing$, as $F_r=f-G_r$; (ii) for each component $\Gamma$ of
$Z(f^{(i)})$ contained in $Q_j^{--}$, 9.1 applies with $u=f^{(i)}$, $g=-G_r^{(i)}$, thresholds $2\mu,2\mu$, $\ell=1$ ($W_\Gamma\subset Q_j^-\subset Q_j$; (a)
from $\mathrm{Crit}_{2\mu}(f^{(i)};Q_j)=\varnothing$, (b) from $\sup_{Q_j}|G_r^{(i)}|<\mu$), giving distinct components of $Z(F_r^{(i)})$ in $Q_j^-$. So
$X_j\ge\min(N(f^{(i)};Q_j^{--}),M)$ on $B_j$, and by Proposition 11.3
$\mathbb EX_j\ge(\nu-2\eta)\operatorname{vol}_n(C_j)-M\mathbb P(B_j^c)\ge(\nu-2\eta)\operatorname{vol}_n(C_j)-\eta v_{\min}\ge(\nu-3\eta)\operatorname{vol}_n(C_j)$.
Measurability: 9.2(d); $X_j$ depends on $F_r^{(i)}|_{Q_j}=F_r\circ y_i(\cdot/\sqrt n)|_{Q_j}$ only (9.2(a)). $\square$

## 12. Proof of Theorem A [proved; assembly transplanted from the planar proof, bookkeeping new]

The event $\{N(f_n)<(\nu-\varepsilon)\operatorname{vol}(\mathbb S^m)n^{m/2}\}$ shrinks as $\varepsilon$ grows and is empty for $\varepsilon\ge\nu$; so we may
assume $0<\varepsilon\le\nu/2$. Put $\eta=\varepsilon/4\le\nu/8$. Choose, in this order (each choice depends only on $m$, $\varepsilon$ and the
previous ones):

- (P1) $s\ge s_0(\eta,m)$ (Proposition 11.3); $v_{\min}=(1+m)^{-(m+1)/2}(s/2)^m$; $t=\eta v_{\min}/2$.
- (P2) an integer $M\ge\max(M_0(s),t,1)$.
- (P3) $n_1=n_1(s,M)$ (Proposition 11.3); $\mu\in(0,1]$ (Proposition 11.4); $\delta=t/M\in(0,1]$.
- (P4) $r\ge r_0$ (Proposition 11.4) with $m_r(s)\le\mu\sqrt\delta/2$ (Lemma 10.1(a); uniform in $n$).
- (P5) $P=1+\lfloor A_m(4\pi r/s+2\sqrt m)^m\rfloor$ (Lemma 8.3(d)); $\sigma_*^2=3S_m$ (Lemma 8.3(e)).
- (P6) $n_0=\max(n_1,12,s^2,4r^2)$ and $c=\dfrac{\operatorname{vol}(\mathbb S^m)}{2s^m}\min\Bigl(\dfrac{2t^2}{PM^2},\dfrac{\mu^2t}{8M\sigma_*^2}\Bigr)$.

Let $n\ge n_0$. Build the cells (§8), the colour classes $J_1,\dots,J_P$ (Lemma 8.3(d); $4r^2\le n$), the variables $X_j$ (Proposition 11.4), and
let $D=\#\{j\in J:\sup_{C_j}|G_r|\ge\mu\}$.

*Deterministic step.* Let $j=(i,k)$ satisfy $\sup_{C_j}|G_r|<\mu$ and $\mathrm{Crit}_\mu(F_r^{(i)};Q_j)=\varnothing$. For each component $\Gamma$ of
$Z(F_r^{(i)})$ contained in $Q_j^-$, 9.1 applies with $u=F_r^{(i)}$, $g=G_r^{(i)}$, thresholds $\mu,\mu$, $\ell=1$ ($W_\Gamma\subset\operatorname{int}Q_j$),
and yields distinct components of $Z(F_r^{(i)}+G_r^{(i)})=Z(f^{(i)})$ contained in $\operatorname{int}Q_j$. So
$N(f;\operatorname{int}C_j)=N(f^{(i)};\operatorname{int}Q_j)\ge X_j$ (Lemma 8.4). If $\mathrm{Crit}_\mu(F_r^{(i)};Q_j)\ne\varnothing$ then $X_j=0$; always $X_j\le M$.
The $2|J|$ open sets $\pm\operatorname{int}C_j$ are pairwise disjoint (Lemma 8.3(a)), and $x\mapsto-x$ maps the components of $Z(f)=-Z(f)$
contained in $\operatorname{int}C_j$ onto those contained in $-\operatorname{int}C_j$ (Lemma 6.2). By 9.2(b) on $\mathbb S^m$,
$$N(f)\ \ge\ \sum_{j\in J}\bigl(N(f;\operatorname{int}C_j)+N(f;-\operatorname{int}C_j)\bigr)=2\sum_{j\in J}N(f;\operatorname{int}C_j)\ \ge\ 2\Bigl(\sum_{j\in J}X_j-MD\Bigr).\tag{12.1}$$

*Probabilistic step.* (i) For each class $J_a$ the compact sets $C_j$, $j\in J_a$, are closures of their interiors with pairwise
$\delta(C_j,C_k)>2\theta_0$; by Lemma 6.3 the restrictions $F_r|_{C_j}$ are independent, hence so are the $X_j$ (Proposition 11.4). By 9.4 and
Proposition 11.4,
$$\mathbb P\Bigl\{\sum_JX_j\le(\nu-3\eta)\sum_J\operatorname{vol}_n(C_j)-t|J|\Bigr\}\le\exp\Bigl(-\frac{2t^2|J|}{PM^2}\Bigr).$$
(ii) $G_r$ is a centred Gaussian field on $\mathbb S^m$ with continuous paths; by Lemmas 7.4 and 8.3(e),
$\max_j\sum_k\sup_{x\in C_j,y\in C_k}|\mathbb EG_r(x)G_r(y)|\le3\max_j\sum_ke^{-n\delta(C_j,C_k)^2/(2\pi^2)}\le\sigma_*^2$, and $m_{G_r}=m_r(s)\le\mu\sqrt\delta/2$. By 9.5,
$\mathbb P\{D\ge\delta|J|\}\le\exp(-\mu^2\delta|J|/(8\sigma_*^2))$.

*Conclusion.* Outside these two events, by (12.1), $\sum_J\operatorname{vol}_n(C_j)=\frac12\operatorname{vol}(\mathbb S^m)n^{m/2}$ and $M\delta=t$:
$N(f)\ge(\nu-3\eta)\operatorname{vol}(\mathbb S^m)n^{m/2}-4t|J|$. By Lemma 8.3(b), $v_{\min}|J|\le\frac12\operatorname{vol}(\mathbb S^m)n^{m/2}$, so
$4t|J|\le\eta\operatorname{vol}(\mathbb S^m)n^{m/2}$ and $N(f)\ge(\nu-\varepsilon)\operatorname{vol}(\mathbb S^m)n^{m/2}$. Also $|J|\ge\operatorname{vol}(\mathbb S^m)n^{m/2}/(2s^m)$.
Hence, for $n\ge n_0$,
$$\mathbb P\bigl\{N(f_n)<(\nu-\varepsilon)\operatorname{vol}(\mathbb S^m)n^{m/2}\bigr\}\le e^{-2t^2|J|/(PM^2)}+e^{-\mu^2t|J|/(8M\sigma_*^2)}\le2e^{-cn^{m/2}}$$
(the event is contained in the union of the two exceptional events, so no separate measurability argument for $N(f_n)$ is needed). For
$n<n_0$ the probability is at most $1\le e^{cn_0^{m/2}}e^{-cn^{m/2}}$. Theorem A holds with $C=\max(2,e^{cn_0^{m/2}})$. $\blacksquare$

**Remarks 12.2.** (a) As in the plane, the speed comes from the fact that the cells interact only through $G_r$, whose supremum is
controlled on all but a $\delta$-fraction of the cells by one Borell–TIS inequality with a variance proxy bounded uniformly in $n$
(Lemma 7.4). The truncation radius $r$ is a constant depending on $\varepsilon$ only; nothing grows with $n$. The mixing route of BMR20 pays
additive decorrelation errors and reaches only the speed $n^{m/(m+2)}$.
(b) $c$ is not explicit: $s$ comes from the unquantified convergence in NS16, Theorem 1, $M$ from the tail of $N(F_{BF};B(0,\sqrt ms))$, and
$\mu$ from Lemma 10.2.
(c) For $m=1$ the theorem holds as stated (components are zeros; $\nu_{BF}=1/\pi$); it is a special case of the two-sided bound of
Aguirre–Nguyen–Wang (arXiv:2402.08773, Theorem 2.9) up to their polylogarithmic loss, and here without that loss. No novelty is claimed
for $m=1$ (we did not check whether the log-free lower tail for $m=1$ appears elsewhere).

## 12'. Optimality of the speed along even degrees [proved; new, adapted from the planar Proposition 1.2 (`prop:optimal`)]

**Proposition B.** For every $m\ge1$ there are $C'<\infty$ and $n_*$ such that $\mathbb P\{N(f_n)=0\}\ge e^{-C'n^{m/2}}$ for every even $n\ge n_*$.
Consequently, for $0<\varepsilon<\nu$, Theorem A fails (along even $n$) if $n^{m/2}$ in the exponent is replaced by any $g(n)$ with
$g(n)/n^{m/2}\to\infty$.

*Proof.* Take $s=16$ and $n\ge256m$, so the cells of §8 exist, and for $\delta'\in\Lambda(0,s')$ Lemma 8.1 gives
$|T(u_j+\delta')|\le|\delta'|/(1-|\delta'|/\sqrt n)\le\sqrt m\,s$; i.e. $T_j(Q_j)\subset\bar B:=\bar B(0,\sqrt m s)$ for every $j$.
*Step 1.* $p_0:=\mathbb P\{\min_{\bar B}F_{BF}>0\}>0$: with the notation of Lemma 11.1, $F_{BF}=e^{-|u|^2/2}g_\infty$. By the domination in
Lemma 11.1(b) the tails $\sum_{|\beta|>N}\xi_\beta u^\beta/\sqrt{\beta!}$ tend to $0$ uniformly on $\bar B$ a.s., so there is $N$ with
$\mathbb P\{\sup_{\bar B}|\sum_{|\beta|>N}\xi_\beta u^\beta/\sqrt{\beta!}|<\frac12\}\ge\frac12$; choose $\varepsilon'>0$ with
$\varepsilon'\sup_{\bar B}\sum_{0<|\beta|\le N}|u^\beta|/\sqrt{\beta!}<\frac12$. By independence,
$p_0\ge\mathbb P\{\xi_0>1\}\,\mathbb P\{|\xi_\beta|<\varepsilon'\ \forall\,0<|\beta|\le N\}\cdot\frac12>0$.
*Step 2.* $f^{(i)}=f^{c_j,O_j}\circ T_j$ on $Q_j$, so by Lemma 11.1(a),
$\mathbb P\{\min_{C_j}f>0\}\ge\mathbb P\{\min_{\bar B}h_n>0\}$, and by Lemma 11.1(b) and Fatou, $\liminf_n\mathbb P\{\min_{\bar B}h_n>0\}\ge p_0$. Fix $n_*\ge256m$
with $\mathbb P\{\min_{C_j}f_n>0\}\ge p_0/2$ for all $n\ge n_*$ and all $j$.
*Step 3.* For even $n$, $\mathbb Ef(x)f(y)=(x\cdot y)^n\ge0$, so every finite vector $(f(x))_{x\in\Delta}$ is associated (L. D. Pitt, Ann.
Probab. 10 (1982), as in the planar proof). Let
$\Delta_L=\bigcup_iy_i(2^{-L}\mathbb Z^m\cap[-1,1]^m)$. For $\eta'>0$ the events $\{f>\eta'\text{ on }C_j\cap\Delta_L\}$ are increasing, so (Esary–Proschan–Walkup 1967)
$\mathbb P\{f>\eta'\text{ on }\mathcal D\cap\Delta_L\}\ge\prod_j\mathbb P\{\min_{C_j}f>\eta'\}$. Let $L\to\infty$ (the $C_j\cap\bigcup_L\Delta_L$ are dense in
$C_j$) and then $\eta'\downarrow0$: $\mathbb P\{\min_{\mathcal D}f>0\}\ge\prod_j\mathbb P\{\min_{C_j}f>0\}\ge(p_0/2)^{|J|}$. For even $n$, $f(-x)=f(x)$, so
$\min_{\mathbb S^m}f=\min_{\mathcal D}f$, and $\{\min f>0\}\subset\{N(f)=0\}$. Finally $|J|=(m+1)K^m\le(m+1)(3\sqrt n/s)^m$ for $n\ge s^2$. The last
sentence follows since $\{N=0\}\subset\{N<(\nu-\varepsilon)\operatorname{vol}(\mathbb S^m)n^{m/2}\}$. $\square$

For odd $n$, $f$ is odd and $N(f_n)\ge1$; the matching lower bound for odd $n$ is not addressed here.

## 13. Transplanted versus new; the N095 sheet; attack points; numerics

**13.1 What is transplanted unchanged from N095 (1) (planar paper) and what is new.**

| Ingredient | Source | Status here |
|---|---|---|
| Smooth versions / derivative exchange (Lemma 6.2) | planar Lemma 2.1 (`lem:wn`) | transplanted; dimension $m+1$ in Kolmogorov–Chentsov |
| Stability lemma (9.1) | planar Lemma 3.1 (`lem:stab`) | transplanted; "curve" → "hypersurface" |
| Locality, superadditivity, l.s.c., measurability (9.2) | planar Cor. 3.2 (`cor:count`) | transplanted unchanged |
| Morrey (9.3) | planar Lemma 2.3 (`lem:morrey`) | transplanted; exponent $p=2m$ |
| Hoeffding over classes (9.4) | planar Lemma 2.5 (`lem:hoeffding`) | transplanted; unequal means (same proof) |
| Few bad cells via Borell–TIS (9.5) | planar Lemma 4.1 (`lem:fewbad`) | transplanted; stationarity removed (never used) |
| Convex geometry (9.6) | planar Lemma 2.6 (`lem:convex`) | transplanted to $\mathbb R^m$ |
| Truncated-count mean (Prop. 11.4) | planar Prop. 5.1 (`prop:mean`) | same argument, uniform over cells |
| Assembly (§12) | planar proof of Thm 1.1 | same two exceptional events; factor 2 from antipodes |
| White-noise representation on $L^2(\mathbb C^{m+1},\gamma)$, eigenvector cut-off (§6) | — | **new** |
| Remainder bounds uniform in $n$ (Lemmas 7.1–7.3) | — | **new** |
| Remainder covariance bound (Lemma 7.4) | — | **new** (elementary) |
| Cube-sphere cells, projective transition maps, colouring (§8) | — | **new** (elementary) |
| Uniform Bulinskaya on cells (Lemma 10.2) | replaces planar Lemma 2.2(b) | **new** (quantitative) |
| Coupling with Bargmann–Fock, uniform cell means (Lemma 11.1, Prop. 11.3) | replaces planar use of NS16 Thm 1 on one square | **new** |
| Optimality along even $n$ (Prop. B) | planar Prop. 1.2 (`prop:optimal`) | adapted (association for even $n$) |

**13.2 What would change on the N095 sheet (if the audit confirms).** Part (b), lower tail: for Kostlan's ensemble on $\mathbb S^m$, every
$m\ge1$, $\mathbb P\{N(f_n)<(\nu_{BF}-\varepsilon)\operatorname{vol}(\mathbb S^m)n^{m/2}\}\le Ce^{-cn^{m/2}}$ — the lower tail at the speed
"volume of $\mathbb S^m(\sqrt n)$", which is optimal along even $n$ (Prop. B). Previous best: $e^{-cn^{m/(m+2)}}$ (BMR20, Cor. 2.18, arXiv
numbering). The sheet's target in (b) is two-sided, $\mathbb P\{|N(f_n)/n^{m/2}-n_\infty|>\varepsilon\}\le Ce^{-cn^{m/2}}$ with
$n_\infty=\nu_{BF}\operatorname{vol}(\mathbb S^m)$; this report gives the lower half only. The upper tail for Kostlan stays open (as in the
plane, it needs an input of the type of Lemma U). Random trigonometric polynomials on $\mathbb T^m$, the other example of (b), are not
addressed: the construction uses the Fock-space structure of Kostlan's covariance $(x\cdot y)^n$ (the kernel $\varphi_x$ and the
eigenvector cut-off). Suggested sheet line: "(b), lower tail, Kostlan, all $m\ge1$: speed $n^{m/2}$, optimal along even $n$
(constructor report `targets/kostlan-lower-tail/constructor_A.md`; audit pending)".

**13.3 Steps an auditor should attack hardest.**
1. Lemma 7.1(b) and Lemma 7.2: the eigenvector bound $\sin\delta(x,\ell(z))\le2|\zeta|/|w|$ under the tilted law and the Leibniz/Faà di Bruno
   bookkeeping, in particular that every derivative of $\chi(\kappa_x)$ at $x=c$ is supported where $\sqrt n\sin\theta\le2r$, and the moment
   bound $n^{2j}\mathbb E|w|^{-4j}\le4^j$ for $n\ge4j$ (this is where $n\ge12$ enters).
2. Lemma 6.3 (finite range): independence uses that the kernel $\Psi_x$ is supported in $\{z:\delta(x,\ell(z))<\theta_0\}$, *as elements of
   $H=L^2(\gamma)$*, and that the cells of one colour class have pairwise projective distance $>2\theta_0$ (Lemma 8.3(d)); the projective (not
   geodesic) distance is essential because $\ell(z)$ is only defined up to sign.
3. The transfer from centred charts to face charts (Lemma 8.1(c), Corollary 8.2): the bound $|D^jT(u_0)|\le j!$ and the use of Faà di Bruno
   for derivatives up to order 3 at every point of $[-\sqrt n,\sqrt n]^m$.
4. Proposition 11.3 (the compactness argument): uniformity over all cells and all large $n$ at once; the inner approximation
   $\bar U_*\subset T_l(Q_{j_l}^{--})$; the use of lower semicontinuity (9.2(c)) for the limit field only; the choice of $M_0(s)$ before $n$.
5. Lemma 10.2 (uniform Bulinskaya): the joint density bound $D_m$ on the face charts and its use at net points; the order of choices $A$,
   then $\mu$.
6. Parameter order in §12: $r$ is chosen after $\mu$ and $\delta$, and every bound used afterwards (Proposition 11.4, Lemma 10.1(a)) is uniform in
   $r\ge r_0$ and in $n\ge\max(12,s^2)$; $P$ depends on $r$ and $s$ only.
7. The antipodal bookkeeping (12.1): the $2|J|$ open cells are pairwise disjoint and $Z(f)=-Z(f)$ for every $n$.

**13.4 Numerical evidence [numerical].** `code_A/check_truncation.py` (output in `code_A/check_truncation.out`; run with
`OMP_NUM_THREADS=1 nice -n 10 python3 check_truncation.py`):
(1) the ratio $\sin\delta(x,\ell(z))/(2|\zeta|/|w|)$ never exceeded $0.50$ ($m=2,3$; tilted and untilted samples), consistent with Lemma 7.1(b);
(2) $\operatorname{Var}G_r(x)=\mathbb E_{\tilde\gamma_x}(1-\chi(\kappa_x))^2$ is essentially independent of $n\in\{10^2,10^3,10^4\}$:
for $m=2$ about $0.067$ ($r=1$), $4$–$6\cdot10^{-5}$ ($r=2$), $\le10^{-8}$ ($r=3$), $0$ in the sample ($r\ge4$); for $m=3$ about $0.14$, $1$–$2\cdot10^{-4}$,
$\le10^{-9}$; the frequency of $\{\kappa_x\ge1\}$ is below the proved bound $(2^m+1)e^{-r^2/16}$;
(3) the ratio of $\sum_ja^jb^{n-j}$ to $3e^{-n\delta^2/(2\pi^2)}$ (Lemma 7.4) is at most $0.38$ for $n\in\{1,\dots,59,100,300,1000,5000\}$ and
400 values of $\delta\in[0,\pi/2]$;
(4) $n^{2j}\mathbb E|w|^{-4j}/16^j\le0.084$ for $j\le3$, $4j\le n<400$.
`code_A/check_derivative.py` (output `code_A/check_derivative.out`): (5) the variances $V_k$ of the rescaled tangential derivatives of order
$k=1,2$ of $G_r$ at a point (Lemma 7.2), estimated by Monte Carlo under the tilted law with derivatives taken by finite differences (so
independently of the formulas in the proof), are uniform in $n\in\{10^2,10^3,10^4\}$ and decay fast in $r$: for $m=2$, $V_1\approx0.21$, $V_2\approx3.4$
at $r=1$; $V_1\approx1\cdot10^{-4}$, $V_2\approx1.5\cdot10^{-3}$ at $r=2$; $\le3\cdot10^{-9}$, $\le4\cdot10^{-8}$ at $r=3$; similar for $m=3$.
