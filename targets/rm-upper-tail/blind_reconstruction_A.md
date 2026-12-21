# Blind reconstruction A — target `rm-upper-tail` (problem N095(a), upper tail in dimensions m ≥ 3)

Curated by Paata Ivanisvili.

Level 1 (statements only). Started Mon Dec 21 2026, 06:00 PT. Written incrementally; each section carries its save time.

## 0. Verdicts (provisional, 06:10 PT; the final table is §13)
| claim | verdict | where |
|---|---|---|
| V1 (upper tail at speed R, class 𝒜_m) | VALID (own proof) | §§3–7 |
| V2 (diameter ≥ δ, speed R^{m/(m−1)}) | VALID (own proof; measurability proved in §8.1) | §8 |
| V3 (two-sided at speed R under \|K(x)\| ≤ Ce^{−b\|x\|^α}, α ≥ m/(m−1)) | VALID (V1 + BMR20 Cor. 1.6, hypotheses checked) | §9 |
| V4 (examples) | VALID | §10 |
| V5 (literature) | NEW AS FAR AS WE CAN TELL | §11 |

## 1. Reading record (times PT)
- 06:00 `targets/rm-upper-tail/blind_statements_A.md` (my brief), `targets/ROLES.md`.
- 06:01 `problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex` (whole sheet).
- 06:02 File-name listings of the whitelisted folders `targets/analytic-upper-tail/`, `targets/kostlan-upper-tail/`,
  `targets/kostlan-lower-tail/`, `targets/nodal-concentration-bf/`, `paper/nodal-concentration-bf/` (names only).
- 06:03 `targets/analytic-upper-tail/blind_statements_A.md`, `targets/analytic-upper-tail/blind_reconstruction_A.md` (cited below as
  **AUT**), `targets/kostlan-upper-tail/blind_reconstruction_A.md` (cited as **KUT**).
- 06:05 `targets/kostlan-lower-tail/constructor_A.md` §9 (tools 9.1–9.6, cited as **KLT 9.x**) and `paper/nodal-concentration-bf/main.tex`
  lines 170–400 (lemmas `lem:wn`, `lem:NS`, `lem:morrey`, `lem:remainder`, `lem:hoeffding`, `lem:convex`, `lem:stab`, `cor:count`,
  `lem:fewbad`, `lem:sigma`, `prop:mean`; cited as **P-…**).
- 06:06–06:09 third-party sources, downloaded to `/tmp/blindA_rm/` only: the arXiv sources of BMR20 (arXiv:1811.08169; Corollary 1.6 =
  `c:con_euc`, its proof, Condition `cond:non_degeneracy` of their §2; one shared counter gives Cor. 1.1 crossings, Cor. 1.2 mixing, Remarks
  1.3–1.5, Cor. 1.6)
  and of NS16 (arXiv:1507.02017; Theorem 1, condition (ρ4), Appendix C.1, Lemma 6 = `lemma:Bulinskaya`). Literature search for V5: §11.
- 06:11–06:30, re-reads while writing: `paper/nodal-concentration-bf/main.tex` lines 96–175 (main theorem, Lemma U, `prop:necessary`, known results);
  KUT Lemmas 4.1, 4.2, 7.1, Proposition 6.1, Corollary 6.3 and its weak-points list; BMR20 source around Cor. 1.6 and its proof; McA26 (arXiv:2601.04002, source in
  /tmp) introduction and Cor. `c:concentration`.
- 06:33, proofreading pass: KLT 9.1–9.6 re-read to re-check the hypotheses used in Lemma 7.2, $E_1$, $E_3$–$E_5$ and Lemma 8.2.

**Not opened:** every file of `targets/rm-upper-tail/` other than my brief (no listing of that folder either; I created only
`code_blind_A/` and this file), `targets/rm-lower-tail/`, `STATE.md`, `PROGRESS.md`, `problems.yaml`, `catalog/`, the `*_PASS_CANDIDATES.md`
notes, and, inside the whitelisted folders, everything not named above. No git command of any kind was run. (At 06:36 one search for company names was run
with the folder as search path but a file filter restricted to this file and `code_blind_A/`; it showed no other file's name or content.)

## 2. Setting, notation, and the verified inputs I use

### 2.1 Notation
$m\ge3$ throughout (most of the argument works for $m\ge2$). $\Lambda(x,t)=x+[-\frac t2,\frac t2]^m$ is the closed cube, $\Lambda^\circ(x,t)$ its
interior. For a continuous $u$ and a set $A$ (open or compact), $N(u;A)$ is the number of components of $Z(u)=u^{-1}(0)$ contained in $A$;
$N_S(R;F)=N(F;RS)$. $N^{\ge\delta}(u;A)$ counts those of diameter $\ge\delta$. For $\mu>0$: $\mathrm{Crit}_\mu(u;A)=\{x\in A:|u(x)|\le\mu,\ |\nabla u(x)|\le\mu\}$;
$E_\eta(u;Q)$ = number of local extrema $x\in Q$ of $u$ with $0<|u(x)|\le\eta$. $\mathcal A_m$ is the class of the brief (constants $\tau,A,\beta$,
$\beta>m$). Constants are not tracked.

### 2.2 Verified inputs (all from the whitelisted verified material, or published), with hypothesis checks
- **[P-wn] in $\mathbb R^m$.** If $k\in C^3(\mathbb R^m)$ with $\partial^\alpha k\in L^2$ for $|\alpha|\le3$, then $k*W$ has a $C^2$ version and
  $\partial^\alpha(k*W)$ is a version of $(\partial^\alpha k)*W$ ($|\alpha|\le2$); if $\operatorname{supp}k\subset\bar B(0,a)$ then $(k*W)|_E$ is measurable w.r.t.
  the noise on $E+\bar B(0,a)$. The planar proof (`lem:wn`) is dimension-free except for Kolmogorov–Chentsov, which in $\mathbb R^m$ needs
  $\mathbb E|Z(x)-Z(y)|^{2p}\le C|x-y|^{m+\epsilon}$; Gaussian increments with $\mathbb E|Z(x)-Z(y)|^2\le|x-y|^2\|\nabla\partial^\alpha k\|_2^2$ give this
  with $2p>m$.
- **KLT 9.1 (stability lemma in $\mathbb R^m$)**, **KLT 9.2 (locality, superadditivity, lower semicontinuity, measurability of $N(\Phi;U)$
  in $\mathbb R^m$)**, **KLT 9.3 (Morrey, $p=2m$)**, **KLT 9.4 (Hoeffding over colour classes, unequal means, for $X_j\in[0,M]$; the upper form
  $\mathbb P\{\sum X_j\ge\sum\mathbb EX_j+t|J|\}\le e^{-2t^2|J|/(PM^2)}$ is 9.4 applied to $M-X_j\in[0,M]$)**, **KLT 9.5 (few bad
  cells: a centred Gaussian field with continuous paths on a metric space, Borell–TIS for one supremum)**, **KLT 9.6 (convex sets)**.
  All are deterministic or abstract; I checked that they are stated for $\mathbb R^m$ (9.1–9.3) or for arbitrary index sets (9.4–9.5).
- **KUT Lemma 4.1 (tall and short components, dimension $k\ge2$).** $K\subset\mathbb R^k$ compact convex, $O\supset K$ open, $u\in C^2(O)$ with
  $\nabla u\ne0$ on $Z(u)$, $P$ a real polynomial of degree $\le D$ ($D\ge1$) with $|u-P|\le\tau'$ on $K$. Then
  $N(u;K)\le2(D-1)^k+E_{2\tau'}(u;K)$, and every extremum counted by $E$ is an interior critical point lying in $K$ (it lies in the bounded
  domain enclosed by a component contained in $K$; Jordan–Brouwer). Deterministic; refined Bézout (Fulton, Example 8.4.6) is used inside.
- **KUT Lemma 7.1 (truncated sums with exponent $a$; = AUT Lemma 10.6).** $a\in(0,1]$, $S_j\in\mathbb Z_{\ge0}$, $J=J_1\sqcup\dots\sqcup J_P$, and
  $\mathbb P\{S_j\ge k_j\ \forall j\in B\}\le\prod_BCe^{-ck_j^a}$ for $B$ inside one class. (i) There is $M_0(C,c,a,\eta,P)$, non-increasing in $\eta$,
  with $\mathbb P\{\sum_J(S_j-M)_+\ge\eta|J|\}\le P\exp(-\frac c8(\eta|J|/P)^a)$ for integers $M\ge M_0$ and $|J|\ge P/\eta$. (ii) If
  $\eta\ge\eta_0(C,c,a,P)$ and $|J|\ge P/\eta$, then $\mathbb P\{\sum_JS_j\ge\eta|J|\}\le P\exp(-\frac c8(\eta|J|/P)^a)$. Abstract.
- **[P-BTIS]** the Borell–TIS inequality for a countable centred Gaussian family with a.s. finite supremum.
- **NS16** (arXiv:1507.02017, read in /tmp). *Theorem 1:* if the spectral measure $\rho$ of a continuous translation-invariant Gaussian $F$ on
  $\mathbb R^m$ satisfies (ρ1) $\int|\lambda|^4d\rho<\infty$, (ρ2) no atoms, (ρ3) not supported on a linear hyperplane, then there is $\nu\ge0$ with
  $N_S(R;F)/\operatorname{vol}S(R)\to\nu$ a.s. and in $L^1$ for **every** bounded open convex $S\ni0$; and $\nu>0$ under (ρ4). *Appendix C.1
  (quadratic hypersurface criterion):* if (ρ4) fails, $\operatorname{spt}\rho$ lies in a quadratic hypersurface. *Lemma 6 (Bulinskaya):* for a
  normalised continuous Gaussian $f$ on an open $U\subset\mathbb R^k$ (any $k$) with $C^{2,2}$ kernel and non-degenerate gradient, a.s. $0$ is not a
  critical value of $f$.
- **BMR20** Corollary 1.6: hypotheses quoted and checked in §9.

Not used in any proof: anything about Kostlan's ensemble itself; Lemma U (§12 only formulates an $\mathbb R^m$ analogue); the Gevrey route.

(Saved 06:11 PT.)

## 3. The class 𝒜_m

Fix $q\in\mathcal A_m$ with constants $\tau,A,\beta$ ($\beta>m$). Put $\rho_0=\tau/(4\sqrt m)$, $c_\beta=\int_{\mathbb R^m}(1+|w|)^{-\beta}dw$ (**finite because $\beta>m$**),
$K_*=2^{\beta+1}c_\beta$, $K_0=A^2K_*$.

**Lemma 3.1.** (a) For $z_0=x_0+iy_0$ with $|y_0|\le\tau/2$ and every multi-index α: $|\partial^\alpha q(z_0)|\le A_\alpha(1+|x_0|)^{-\beta}$, where
$A_\alpha=\alpha!\,\rho_0^{-|\alpha|}A(1+\tau/4)^\beta$.
(b) $q\in C^\infty(\mathbb R^m)$ and $\partial^\alpha q\in L^1\cap L^2$ for all α. Hence $F$ has a $C^\infty$ version, $\partial^\alpha F$ is a version of
$(\partial^\alpha q)*W$, and $F$ is stationary.
(c) For all α, α′ and $x,y\in\mathbb R^m$: $|\operatorname{Cov}(\partial^\alpha F(x),\partial^{\alpha'}F(y))|\le A_\alpha A_{\alpha'}K_*(1+|x-y|)^{-\beta}$, and
$|K(x-y)|=|\operatorname{Cov}(F(x),F(y))|\le K_0(1+|x-y|)^{-\beta}$.
(d) The spectral measure $\rho=|\hat q|^2d\lambda$ satisfies (ρ1)–(ρ4). Hence $\nu>0$, and $\mathbb EN(F;\Lambda^\circ(0,t))/t^m\to\nu$ as $t\to\infty$.
(e) $\Sigma=(\langle\partial_iq,\partial_jq\rangle)_{i,j\le m}$ is positive definite and $\operatorname{Cov}((F,\nabla F)(0))=\operatorname{diag}(\|q\|_2^2,\Sigma)=:\Sigma_{m+1}$;
put $\lambda_*=\lambda_{\min}(\Sigma_{m+1})>0$. For every $I\subset\{1,\dots,m\}$ the vector $(F,(\partial_iF)_{i\in I})(x)$ has covariance
$\operatorname{diag}(\|q\|_2^2,\Sigma_{II})\succeq\lambda_*I$.
(f) Let $h>0$. Almost surely, simultaneously for all $I\ne\varnothing$ and all affine planes $\Pi=x_0+\operatorname{span}\{e_i:i\in I\}$ with
$x_0\in\frac h2\mathbb Z^m$: there is no $x\in\Pi$ with $F(x)=0$ and $\nabla_\Pi F(x)=0$ ($\nabla_\Pi$ = gradient along Π); and $F\ne0$ on $\frac h2\mathbb Z^m$.

*Proof.* (a) The closed polydisc $P=\{z:|z_k-z_{0,k}|\le\rho_0\}$ consists of points with $|\operatorname{Im}z-y_0|\le\sqrt m\rho_0=\tau/4$, so
$|\operatorname{Im}z|\le3\tau/4<\tau$, and $|\operatorname{Re}z-x_0|\le\tau/4$. Cauchy's estimate on $P$ and $1+|x_0|\le(1+|x|)(1+|x-x_0|)$ give the claim.
(b) Restriction of a holomorphic function; $(1+|x|)^{-\beta}\in L^1\cap L^2$ because $\beta>m$. Apply [P-wn] to every $\partial^\gamma q$ (continuous versions
of the same process are indistinguishable). Stationarity: white noise is translation invariant.
(c) By (b), the covariance is $\int\partial^\alpha q(x-w)\partial^{\alpha'}q(y-w)dw$. Split $\mathbb R^m$ into $\{|x-w|\ge|x-y|/2\}$ and its complement,
where $|y-w|\ge|x-y|/2$; on each part one factor is $\le2^\beta(1+|x-y|)^{-\beta}$ and the other integrates to $\le c_\beta$.
(d) (ρ1): $\int|\lambda|^4|\hat q|^2d\lambda=(2\pi)^{-4}\sum_{i,j}\|\partial_i\partial_jq\|_2^2<\infty$. (ρ2): ρ is absolutely continuous. (ρ3), (ρ4): ρ is a
nonzero absolutely continuous measure ($q\not\equiv0$), so $\operatorname{spt}\rho$ has positive Lebesgue measure and is contained neither in a
hyperplane nor in a quadratic hypersurface (both are null sets); NS16 Appendix C.1 gives (ρ4). NS16 Theorem 1 with $S=\Lambda^\circ(0,1)$ (bounded,
open, convex, $\ni0$) and its $L^1$ convergence give the limit of the means.
(e) If $a^{\mathsf T}\Sigma a=\|a\cdot\nabla q\|_2^2=0$ for a unit vector $a$, then $q$ is constant on lines parallel to $a$ and the decay forces $q\equiv0$.
$\operatorname{Cov}(F(0),\partial_iF(0))=\int q\,\partial_iq=\frac12\int\partial_i(q^2)=0$ (Fubini; $q^2\to0$ along lines and $\partial_i(q^2)\in L^1$).
Principal sub-matrices of $\Sigma_{m+1}$ have smallest eigenvalue $\ge\lambda_*$ (interlacing).
(f) Countably many planes and points. For one plane with $|I|=k$, $u(t)=F(x_0+\sum_{l}t_le_{i_l})$ is a stationary Gaussian field on $\mathbb R^k$ with
$C^\infty$ covariance (all derivatives bounded, by (c)) and gradient covariance $\Sigma_{II}$, non-degenerate by (e); NS16 Lemma 6 (in dimension $k$,
applied to $u/\|q\|_2$ on balls exhausting $\mathbb R^k$) shows that a.s. $0$ is not a critical value of $u$. $F(x)\sim N(0,\|q\|_2^2)$ with
$\|q\|_2>0$. $\square$

**Truncation.** Fix a radial $\chi\in C_c^\infty(\mathbb R^m)$, $0\le\chi\le1$, $\chi=1$ on $B(0,1)$, $\operatorname{supp}\chi\subset B(0,2)$; $\chi_r=\chi(\cdot/r)$,
$q_r=q\chi_r$, $k_r=q(1-\chi_r)$, $F_r=q_r*W$, $G_r=k_r*W$. By [P-wn], $F=F_r+G_r$ (all $C^\infty$ versions), $F_r$ is stationary and has **range $4r$**
(restrictions to closed sets at mutual distance $>4r$ are independent), and $\|\partial^\alpha k_r\|_2\to0$ as $r\to\infty$ for every α (dominated
convergence). Since $0\le1-\chi_r\le1$ and $|\partial_ik_r|\le|\partial_iq|+\|\nabla\chi\|_\infty|q|$:
$$|K_{G_r}(y)|\le K_0(1+|y|)^{-\beta},\qquad|K_{\partial_iG_r}(y)|\le A'^2K_*(1+|y|)^{-\beta},\quad A'=\max_iA_{e_i}+\|\nabla\chi\|_\infty A,\tag{3.1}$$
uniformly in $r\ge1$ (the computation of (c)).

**Lemma 3.2 (remainder on one cube; P-`lem:remainder` in $\mathbb R^m$).** For a closed cube $Q$ of side $\ell\ge1$:
$\mathbb E\sup_Q|G_r|^{2m}+\sum_i\mathbb E\sup_Q|\partial_iG_r|^{2m}\le C_m\lceil\ell\rceil^m\sum_{|\alpha|\le2}\|\partial^\alpha k_r\|_2^{2m}\to0$ ($r\to\infty$). Hence
$m_r(\ell):=\max_{H\in\{G_r,\partial_1G_r,\dots,\partial_mG_r\}}(\mathbb E\sup_QH^2)^{1/2}\to0$, and for every $\mu>0$,
$\mathbb P\{\sup_Q|G_r|\ge\mu\}+\mathbb P\{\sup_Q|\nabla G_r|\ge\mu\}\to0$.

*Proof.* Cover $Q$ by $\lceil\ell\rceil^m$ closed unit cubes, apply KLT 9.3 pathwise to $G_r$ and $\partial_iG_r$, take expectations (Fubini) and use
$\mathbb E|\partial^\alpha G_r(x)|^{2m}=c_m\|\partial^\alpha k_r\|_2^{2m}$; then Hölder and Markov. $\square$

## 4. Complexification on the tube

**Lemma 4.1.** Almost surely $F$ extends to a holomorphic function $\Psi$ on $T_\tau$, with $\Psi(z)=W(\operatorname{Re}k_z)+iW(\operatorname{Im}k_z)$ a.s. for each
$z$, where $k_z=q(z-\cdot)\in L^2(\mathbb R^m;\mathbb C)$. For $z=a+ib$, $w=c+id\in T_\tau$:
$$|\mathbb E\Psi(z)\overline{\Psi(w)}|\le K_0(1+|a-c|)^{-\beta},\qquad|\mathbb E\Psi(z)\Psi(w)|\le K_0(1+|a-c|)^{-\beta}.$$
$\Psi(\cdot+x)$ has the law of $\Psi$ for real $x$; $\mathbb E\max_K|\Psi|^2<\infty$ for every compact $K\subset T_\tau$. With $X(z,\varphi)=\operatorname{Re}(e^{i\varphi}\Psi(z))$:
$\sup_\varphi X(z,\varphi)=|\Psi(z)|$ and $|\operatorname{Cov}(X(z,\varphi),X(w,\psi))|\le K_0(1+|a-c|)^{-\beta}$.

*Proof.* AUT Lemma 3.1 is this statement for $m=2$; its proof uses the dimension only in two places, which I redo. (1) $|k_z(y)|=|q((a-y)+ib)|\le A(1+|a-y|)^{-\beta}$,
so $k_z\in L^2$ ($\beta>m/2$); for $\zeta$ in a closed polydisc $P(z_0,2r_0)\subset T_\tau$, $|k_\zeta(y)|\le A(1+2\sqrt mr_0)^\beta(1+|a_0-y|)^{-\beta}\in L^2$, so
$\zeta\mapsto k_\zeta\in L^2$ is continuous (dominated convergence) and, by the iterated Cauchy formula over the distinguished boundary of
$P(z_0,2r_0)$ (a Bochner integral in $L^2$), holomorphic and locally Lipschitz. Gaussian moments of $W$ give $\mathbb E|\Psi_0(z)-\Psi_0(w)|^{2p}\le C_p|z-w|^{2p}$,
and Kolmogorov–Chentsov in $\mathbb R^{2m}$ ($2p>2m$) on each $P(z_0,r_0)$ and a countable cover give a continuous version. The Cauchy-integral identity
holds a.s. on every rational polydisc with closure in $T_\tau$ ($W$ is a complex-linear isometry commuting with Bochner integrals; Riemann sums converge in
$L^2(\mathbb P)$ and, by continuity, a.s.), so the version is holomorphic; on $\mathbb R^m$ it equals $F$ (both continuous, a.s. equal at each point).
(2) Covariances: $\mathbb E\Psi(z)\overline{\Psi(w)}=\int q(z-y)\overline{q(w-y)}dy$, $\mathbb E\Psi(z)\Psi(w)=\int q(z-y)q(w-y)dy$, both bounded by
$A^2\int(1+|a-y|)^{-\beta}(1+|c-y|)^{-\beta}dy\le K_0(1+|a-c|)^{-\beta}$ (Lemma 3.1(c), which uses $\beta>m$). Translation: $k_{z+x}=k_z(\cdot-x)$. Moments
of $\max_K|\Psi|$: it is the supremum of $X$ over a countable dense subset of $K\times\mathbb R$, a.s. finite, so Borell–TIS gives all moments. Finally
$\mathbb E[\operatorname{Re}U\operatorname{Re}V]=\frac12\operatorname{Re}(\mathbb EU\bar V+\mathbb EUV)$. $\square$

The bounds are uniform in the imaginary parts, but there is no continuation beyond $|\operatorname{Im}z|<\tau$: every complex-analytic estimate below is
made on polydiscs of radius $\le2h$ with $h\le h_0:=\tau/(8\sqrt m)$.

## 5. Separated sets in $\mathbb R^m$ (the place where $\beta>m$ is used)

$X\subset\mathbb R^m$ is **$D$-separated** if $|x-x'|\ge D$ for distinct $x,x'\in X$.

**Lemma 5.1.** Let $D>0$ and let $X$ be $D$-separated.
(i) For $x\in\mathbb R^m$ and $r\ge0$: $\#\{x'\in X:r\le|x'-x|<r+1\}\le\nu_m(r,D):=[(2r+2+D)^m-((2r-D)_+)^m]/D^m\le2m(1+D)(2r+2+D)^{m-1}/D^m$. Hence for $a\ge0$
$$\sum_{x'\in X}(1+(|x-x'|-a)_+)^{-\beta}\le\Gamma_m(a,D):=\sum_{n\ge0}\nu_m(n,D)(1+(n-a)_+)^{-\beta}<\infty\quad\text{because }\beta>m\ \ (\text{terms }O(n^{m-1-\beta})).$$
(ii) For $x\in X$: $\sum_{x'\in X\setminus\{x\}}(1+|x-x'|)^{-\beta}\le\varepsilon_m(D):=D^{-\beta}\sum_{l\ge1}[(2l+3)^m-(2l-1)^m]\,l^{-\beta}$, and $\varepsilon_m(D)\to0$ as $D\to\infty$
(the series converges because $(2l+3)^m-(2l-1)^m\le4m(2l+3)^{m-1}$ and $\beta>m$).
(iii) (Block Gershgorin.) Let $(Y_x)_{x\in X'}$, $X'\subset X$ finite, be centred jointly Gaussian vectors, $Y_x\in\mathbb R^{p_x}$, $p_x\le m+1$, with
$\operatorname{Cov}(Y_x)\succeq\lambda I$ and all entries of $\operatorname{Cov}(Y_x,Y_{x'})$ ($x\ne x'$) bounded by $K(1+|x-x'|)^{-\beta}$. If $(m+1)K\varepsilon_m(D)\le\lambda/2$, then
every sub-vector of the concatenation $(Y_x)_{x\in X'}$, of dimension $n$, has a density bounded by $(\pi\lambda)^{-n/2}$.

*Proof.* (i) The balls $B(x',D/2)$ of the points in the shell are disjoint and lie in the annulus $\{(r-D/2)_+\le|y-x|<r+1+D/2\}$; compare volumes, and use
$a^m-b^m\le m(a-b)a^{m-1}$. Group $x'$ by $n=\lfloor|x-x'|\rfloor$; the $n$-th term is $O(n^{m-1-\beta})$. (ii) The points with $lD\le|x'-x|<(l+1)D$ have disjoint balls $B(x',D/2)$
inside $\{(l-\frac12)D\le|y-x|<(l+\frac32)D\}$, so there are at most $(2l+3)^m-(2l-1)^m$ of them, each contributing $\le(lD)^{-\beta}$; the $l$-th term is $O(l^{m-1-\beta})$.
(With the cruder ball count $(2l+3)^m$ the series would need $\beta>m+1$; the shell count is what makes $\beta>m$ suffice.) (iii) Off-diagonal blocks have operator norm $\le(m+1)K(1+|x-x'|)^{-\beta}$; for a unit vector
$v=(v_x)$, $v^{\mathsf T}Cv\ge\lambda-\sum_{x\ne x'}\|C_{xx'}\||v_x||v_{x'}|\ge\lambda-(m+1)K\varepsilon_m(D)\ge\lambda/2$ (Schur test and (ii)); the same holds for
principal sub-matrices, and a centred Gaussian density in $\mathbb R^n$ with smallest covariance eigenvalue $\ge\lambda/2$ is $\le(\pi\lambda)^{-n/2}$. $\square$

(§§3–5 saved 06:11 PT.)

## 6. Counts on faces, edges and boxes

WLOG $\tau\le1$ (shrinking τ keeps $q\in\mathcal A_m$ with the same $A,\beta$). Put $h_0=\tau/(8\sqrt m)$.

### 6.1 Faces
For $h\le h_0$ with $1/h\in\mathbb N$, $\mathcal K_h$ is the set of closed faces $\sigma=p+\sum_{l\in I}[0,h]e_l$, $p\in h\mathbb Z^m$, $I\subset\{1,\dots,m\}$, $\dim\sigma=|I|$.
The centre $c_\sigma=p+\frac h2\sum_{l\in I}e_l$ lies in $\frac h2\mathbb Z^m$ and determines σ (its coordinates in $h\mathbb Z+\frac h2$ give $I$), so distinct faces have centres
at distance $\ge h/2$. For $\dim\sigma=k\ge1$ and $I=\{i_1<\dots<i_k\}$ put $u_\sigma(t)=F(c_\sigma+\sum_lt_le_{i_l})$ ($t\in\mathbb R^k$), $K_\sigma=[-\frac h2,\frac h2]^k$ (the image of σ),
$$N_\sigma=N(u_\sigma;K_\sigma)=\#\{\text{components of }Z(F)\cap\operatorname{aff}\sigma\text{ contained in }\sigma\},$$
$\Phi_\sigma(\zeta)=\Psi(c_\sigma+\sum_l\zeta_le_{i_l})$ for $\zeta\in\mathbb C^k$, $|\operatorname{Im}\zeta|<\tau$, and $\Psi^*_\sigma=\max_{D_k(2h)}|\Phi_\sigma|$, where $D_k(\rho)=\{\zeta:|\zeta_l|\le\rho\ \forall l\}$.
Points of $D_k(2h)$ have $|\operatorname{Im}\zeta|\le2h\sqrt m\le\tau/4$, so $\Phi_\sigma$ is holomorphic near $D_k(2h)$ and $\Psi^*_\sigma$ is a supremum of $X$ over a countable dense
set (a random variable). By stationarity, $m_2:=\max_\sigma\mathbb E(\Psi^*_\sigma)^2$ is a maximum over the $2^m-1$ direction sets, finite by Lemma 4.1.
*Regular event* $\Omega_h$: $F\ne0$ on $\frac h2\mathbb Z^m$, and no $u_\sigma$ has a zero with $\nabla u_\sigma=0$ (on all of $\mathbb R^k$); $\mathbb P(\Omega_h)=1$ by Lemma 3.1(f).
On $\Omega_h$ each $N_\sigma$ is finite, and $N_\sigma=\lim_nN(u_\sigma;\{\operatorname{dist}(\cdot,K_\sigma)<1/n\})$ (KLT 9.2(c) gives finiteness of the open counts, and a
component contained in every neighbourhood of $K_\sigma$ is contained in $K_\sigma$), so $N_\sigma$ is a random variable by KLT 9.2(d) in dimension $k$.

**Lemma 6.1 (Taylor on a face).** Let $\dim\sigma=k\ge1$ and $P_{\sigma,d}$ the Taylor polynomial of $u_\sigma$ at $0$ of degree $\le d$. Then
$\sup_{K_\sigma}|u_\sigma-P_{\sigma,d}|\le C_k2^{-d}\Psi^*_\sigma$ with $C_k=\sum_{j\ge0}(j+1)^{k-1}2^{-j}$, and $\|D^2u_\sigma(t)\|\le2kh^{-2}\Psi^*_\sigma$ for $t\in[-h,h]^k$.

*Proof.* Cauchy on $D_k(2h)$: $|\partial^\alpha\Phi_\sigma(0)|/\alpha!\le\Psi^*_\sigma(2h)^{-|\alpha|}$, so the Taylor series converges on the interior of $D_k(2h)$ and, for $t\in K_\sigma$, its
terms of degree $j$ are bounded in sum by $\binom{j+k-1}{k-1}4^{-j}\Psi^*_\sigma\le(j+1)^{k-1}2^{-j}2^{-d}\Psi^*_\sigma$ when $j>d$. For $t\in[-h,h]^k$ the polydisc $t+D_k(h)$ lies in $D_k(2h)$,
so $|\partial_l\partial_{l'}\Phi_\sigma(t)|\le2h^{-2}\Psi^*_\sigma$, and the operator norm is at most $k$ times the largest entry. $\square$

**Lemma 6.2 (minimal faces in $\mathbb R^m$).** Let $\mathfrak F$ be a set of faces of $\mathcal K_h$ (of various dimensions $\ge1$) that is closed under taking faces of
dimension $\ge1$, let $u\in C(\mathbb R^m)$ with $u\ne0$ on $h\mathbb Z^m$, and let $\mathcal G$ be a set of components of $Z(u)$ each of which meets $\bigcup\mathfrak F$. For $\Gamma\in\mathcal G$ let
$\sigma_\Gamma\in\mathfrak F$ be of minimal dimension with $\Gamma\cap\sigma_\Gamma\ne\varnothing$. Then $\Gamma\cap\sigma_\Gamma\subset\operatorname{relint}\sigma_\Gamma$; the component $K_\Gamma$ of
$Z(u)\cap\operatorname{aff}\sigma_\Gamma$ through a point of $\Gamma\cap\sigma_\Gamma$ satisfies $K_\Gamma\subset\Gamma\cap\operatorname{relint}\sigma_\Gamma$; $\Gamma\mapsto(\sigma_\Gamma,K_\Gamma)$ is injective. Hence
$\#\mathcal G\le\sum_{\sigma\in\mathfrak F}N(u|_{\operatorname{aff}\sigma};\sigma)$ (for $u=F$: $\le\sum_{\mathfrak F}N_\sigma$).

*Proof.* The relative boundary of σ is the union of its proper faces, i.e. vertices (excluded, $u\ne0$ there) and faces of dimension $1,\dots,\dim\sigma-1$, which
lie in $\mathfrak F$; so minimality gives $\Gamma\cap\sigma_\Gamma\subset\operatorname{relint}\sigma_\Gamma$. $K_\Gamma$ is a connected subset of $Z(u)$ through a point of Γ, so $K_\Gamma\subset\Gamma$. If
$K_\Gamma\not\subset\operatorname{relint}\sigma_\Gamma$, then, since $\operatorname{relint}\sigma_\Gamma$ and $\operatorname{aff}\sigma_\Gamma\setminus\sigma_\Gamma$ are disjoint relatively open subsets of $\operatorname{aff}\sigma_\Gamma$,
the connected set $K_\Gamma$ meets the relative boundary of $\sigma_\Gamma$, so Γ meets a proper face of $\sigma_\Gamma$ — excluded. Distinct Γ are disjoint, so the $K_\Gamma$
are distinct. $\square$

Two uses: (a) $\mathfrak F$ = all faces of dimension $\ge1$ inside a closed box $\Lambda$ with corners in $h\mathbb Z^m$ and $\mathcal G$ = components contained in Λ (every
point of Λ lies in a closed cell); (b) $\mathfrak F$ = faces of dimension $1,\dots,m-1$ lying in a union of cube boundaries (§7).

### 6.2 Edges: exponential moments via Jensen

**Proposition 6.3.** Let $h\le h_0$, $1/h\in\mathbb N$. There are $\theta_1>0$, $C_1<\infty$ (depending on $q,h$) such that for every finite set $E$ of edges of $\mathcal K_h$:
$\mathbb E\exp(\theta_1\sum_{\sigma\in E}N_\sigma)\le C_1^{|E|}$. Consequently $\mathbb P\{N_\sigma\ge k_\sigma\ \forall\sigma\in E\}\le\prod_EC_1e^{-\theta_1k_\sigma}$.

*Proof.* On $\Omega_h$, $u_\sigma(0)=F(c_\sigma)\ne0$; the zeros of $u_\sigma$ in $K_\sigma$ are zeros of $\Phi_\sigma$ in $\{|\zeta|\le h/2\}=\{|\zeta|\le\rho/4\}$, $\rho=2h$, and Jensen's formula on
$\{|\zeta|\le\rho\}$ gives $N_\sigma\le\#\{\text{zeros in }|\zeta|\le\rho/4\}\le\log_4(\Psi^*_\sigma/|F(c_\sigma)|)$ (with $\Psi^*_\sigma$ here the maximum over the disc $D_1(2h)$). With
$a=\theta/\log4$, $n=|E|$ and Cauchy–Schwarz: $\mathbb Ee^{\theta\sum N_\sigma}\le(\mathbb E\prod(\Psi^*_\sigma)^{2a})^{1/2}(\mathbb E\prod|F(c_\sigma)|^{-2a})^{1/2}$.
*First factor.* AM–GM and the power-mean inequality give $\prod(\Psi^*_\sigma)^{2a}\le(\Phi^2/n)^{an}$ with $\Phi=(\sum_E(\Psi^*_\sigma)^2)^{1/2}$, the supremum of the countable centred Gaussian
family $\sum_Ea_\sigma X(z_\sigma,\varphi_\sigma)$ (unit $a\in\mathbb Q^E$, $z_\sigma$ in a countable dense subset of $c_\sigma+e_{i_\sigma}D_1(2h)$, rational φ). Its variances are at most
$\sigma_E^2:=K_0\Gamma_m(4h,h/2)$ (Lemma 4.1 and the Schur test with Lemma 5.1(i): $|\operatorname{Re}z_\sigma-\operatorname{Re}z_{\sigma'}|\ge|c_\sigma-c_{\sigma'}|-4h$ and the centres are
$h/2$-separated), and $\mathbb E\Phi\le\sqrt{nm_2}$. With $Y=(\Phi-\mathbb E\Phi)_+$: $\Phi^2/n\le2m_2+2Y^2/n$, so $(\Phi^2/n)^{an}\le(2m_2)^{an}e^{aY^2/m_2}$, and Borell–TIS gives
$\mathbb Ee^{bY^2}\le(1-2b\sigma_E^2)^{-1}\le2$ for $b\le1/(4\sigma_E^2)$. So the first factor is $\le\sqrt2(2m_2)^{an/2}$ if $a\le m_2/(4\sigma_E^2)$.
*Second factor.* Choose $D_*$ with $(m+1)K_0\varepsilon_m(D_*)\le\|q\|_2^2/2$, $p=\lceil2D_*/h\rceil$, and colour $E$ by the residue of $2c_\sigma/h\in\mathbb Z^m$ mod $p$: $P=p^m$ classes
$E_1,\dots,E_P$, each with $D_*$-separated centres. Hölder: $\mathbb E\prod_E|F(c_\sigma)|^{-2a}\le\prod_l(\mathbb E\prod_{E_l}|F(c_\sigma)|^{-2aP})^{1/P}$. Within a class, Lemma 5.1(iii) (blocks of
size 1, $\lambda=\|q\|_2^2$, $K=K_0$) bounds the density of every sub-vector of $(F(c_\sigma))_{E_l}$ by $(\pi\|q\|_2^2)^{-n'/2}$; splitting each factor according to $|F(c_\sigma)|\le1$ or $>1$,
$\mathbb E\prod_{E_l}|F(c_\sigma)|^{-b}\le\sum_{T\subset E_l}\prod_{T}\bigl((\pi\|q\|_2^2)^{-1/2}\int_{-1}^1|y|^{-b}dy\bigr)\le(1+4(\pi\|q\|_2^2)^{-1/2})^{|E_l|}$ for $b=2aP\le\frac12$.
So for $\theta_1=\log4\cdot\min(m_2/(4\sigma_E^2),1/(4P))$ (then $a\le1$) the claim holds with $C_1=(2(2m_2+1)(1+4(\pi\|q\|_2^2)^{-1/2}))^{1/2}$ (for $n\ge1$,
$\sqrt2\le2^{n/2}$ and $(2m_2)^{an/2}\le(2m_2+1)^{n/2}$). Markov gives the tail. $\square$

### 6.3 Faces of dimension $k\in\{2,\dots,m\}$: joint stretched-exponential tails

Constants: $K_1=\max_{|\alpha|,|\alpha'|\le1}A_\alpha A_{\alpha'}K_*$ (Lemma 3.1(c)); choose $D_F\ge2\sqrt m$ with $(m+1)K_1\varepsilon_m(D_F/2)\le\lambda_*/2$;
$\sigma_\alpha^2=K_0\Gamma_m(4\sqrt mh,D_F)$.

**Proposition 6.4.** Let $h\le h_0$, $1/h\in\mathbb N$, $k\in\{2,\dots,m\}$. There are $C,c>0$ (depending on $q,h,k$) such that for every finite set $B$ of $k$-faces of $\mathcal K_h$
with $D_F$-separated centres and all integers $k_\sigma\ge1$: $\mathbb P\{N_\sigma\ge k_\sigma\ \forall\sigma\in B\}\le\prod_BC\exp(-ck_\sigma^{1/k})$.

*Proof.* *Reduction.* There is $k_0(q,h,k)$ such that we may assume $k_\sigma\ge k_0$ for all σ (drop the others; take $C\ge e^{ck_0^{1/k}}$).
*Step 1 (deterministic).* Let $d_\sigma=2+\lfloor(k_\sigma/4)^{1/k}\rfloor$, so $2(d_\sigma-2)^k\le k_\sigma/2<k_\sigma$. By Lemma 6.1 with $d=d_\sigma-1$, $|u_\sigma-P_{\sigma,d_\sigma-1}|\le\tau_\sigma:=2C_k2^{-d_\sigma}\Psi^*_\sigma$ on
$K_\sigma$. On $\Omega_h$, KUT Lemma 4.1(ii) ($K=K_\sigma$, $O=\mathbb R^k$, $D=d_\sigma-1\ge1$) gives $N_\sigma\le k_\sigma/2+E_{2\tau_\sigma}(u_\sigma;K_\sigma)$; so on $\{N_\sigma\ge k_\sigma\}$ there is a local
extremum $x\in K_\sigma$ of $u_\sigma$, hence $\nabla u_\sigma(x)=0$, with $0<|u_\sigma(x)|\le2\tau_\sigma$.
*Step 2 (two events).* Put $t_\sigma=2^{d_\sigma/(2(k+1))}$, $\eta_\sigma=2C_k2^{-d_\sigma}t_\sigma$, $\Lambda_\sigma=2kh^{-2}t_\sigma$, $\vartheta_\sigma=\eta_\sigma/(\Lambda_\sigma\sqrt k)$; then
$\eta_\sigma/\Lambda_\sigma=C_k2^{-d_\sigma}h^2/k$, so for $k_0$ large $\vartheta_\sigma\le h$ and $\eta_\sigma\le\Lambda_\sigma$. Let $n_\sigma=\lceil h/\vartheta_\sigma\rceil$ and $G_\sigma\subset K_\sigma$ the $n_\sigma^k\le(2h/\vartheta_\sigma)^k$ centres of the subcubes of side $h/n_\sigma$. Events:
$\alpha_\sigma=\{\Psi^*_\sigma>t_\sigma\}$, $\gamma_\sigma=\{\exists g\in G_\sigma:|u_\sigma(g)|\le3\eta_\sigma,\ |\nabla u_\sigma(g)|\le\eta_\sigma\}$. If $N_\sigma\ge k_\sigma$ and $\alpha_\sigma$ fails, take $x$ from Step 1
and $g\in G_\sigma$ with $|g-x|\le\sqrt k\vartheta_\sigma/2$; by Lemma 6.1, $|\nabla u_\sigma(g)|\le\Lambda_\sigma|g-x|\le\eta_\sigma$ and $|u_\sigma(g)|\le2\eta_\sigma+\Lambda_\sigma k\vartheta_\sigma^2/8\le3\eta_\sigma$. So
$\{N_\sigma\ge k_\sigma\}\cap\Omega_h\subset\alpha_\sigma\cup\gamma_\sigma$.
*Step 3 (α).* For $B'\subset B$, on $\bigcap_{B'}\alpha_\sigma$ the supremum $\Phi_{B'}=(\sum_{B'}(\Psi^*_\sigma)^2)^{1/2}$ is $\ge T:=(\sum_{B'}t_\sigma^2)^{1/2}$. As in Proposition 6.3, $\Phi_{B'}$ is the supremum of a
countable centred Gaussian family with variances $\le\sigma_\alpha^2$ (now $|\operatorname{Re}z_\sigma-c_\sigma|\le2\sqrt kh$ and the centres are $D_F$-separated) and $\mathbb E\Phi_{B'}\le\sqrt{|B'|m_2}$. If
$k_0$ is so large that $t_\sigma\ge2\sqrt{m_2}$, then $T\ge2\mathbb E\Phi_{B'}$ and Borell–TIS gives $\mathbb P(\bigcap_{B'}\alpha_\sigma)\le e^{-T^2/(8\sigma_\alpha^2)}=\prod_{B'}a_\sigma$, $a_\sigma=e^{-2^{d_\sigma/(k+1)}/(8\sigma_\alpha^2)}$.
*Step 4 (γ).* For $B''\subset B$, a union bound over the choices $(g_\sigma)\in\prod_{B''}G_\sigma$. For one choice, the points $x_\sigma=c_\sigma+\sum_lg_{\sigma,l}e_{i_l}\in\sigma$ are $D_F/2$-separated
($|x_\sigma-c_\sigma|\le\sqrt mh/2$, $D_F\ge2\sqrt mh$), and $Y_\sigma=(F,(\partial_iF)_{i\in I_\sigma})(x_\sigma)\in\mathbb R^{k+1}$ has $\operatorname{Cov}Y_\sigma\succeq\lambda_*I$ (Lemma 3.1(e)) and cross-covariance
entries $\le K_1(1+|x_\sigma-x_{\sigma'}|)^{-\beta}$; Lemma 5.1(iii) bounds the density of $(Y_\sigma)_{B''}$ by $(\pi\lambda_*)^{-(k+1)|B''|/2}$. Hence
$\mathbb P(\bigcap_{B''}\gamma_\sigma)\le\prod_{B''}(2h/\vartheta_\sigma)^k(\pi\lambda_*)^{-(k+1)/2}6\cdot2^k\eta_\sigma^{k+1}=\prod_{B''}g_\sigma$, $g_\sigma=C_\gamma\Lambda_\sigma^k\eta_\sigma=C'_\gamma t_\sigma^{k+1}2^{-d_\sigma}=C'_\gamma2^{-d_\sigma/2}$.
*Step 5 (min trick).* $\mathbb P(\bigcap_B\{N_\sigma\ge k_\sigma\})\le\sum_{B'\subset B}\min\bigl(\mathbb P(\bigcap_{B'}\alpha_\sigma),\mathbb P(\bigcap_{B\setminus B'}\gamma_\sigma)\bigr)\le\prod_B(a_\sigma^{1/2}+g_\sigma^{1/2})$, and
$a_\sigma\le C_\alpha2^{-d_\sigma/2}$, so each factor is $\le C2^{-d_\sigma/4}\le C\exp(-\frac{\log2}4(k_\sigma/4)^{1/k})$. $\square$

**Corollary 6.5 (mixed dimensions).** Let $h\le h_0$, $1/h\in\mathbb N$, $k_{\max}\in\{1,\dots,m\}$. There are $C_F,c_F>0$ such that for every finite set $B$ of faces of $\mathcal K_h$ with
$1\le\dim\sigma\le k_{\max}$ and $D_F$-separated centres, and all integers $k_\sigma\ge1$: $\mathbb P\{N_\sigma\ge k_\sigma\ \forall\sigma\in B\}\le\prod_BC_F\exp(-c_Fk_\sigma^{1/k_{\max}})$.

*Proof.* Split $B=\bigsqcup_{d\le k_{\max}}B_d$ by dimension; $\mathbb P(\bigcap_dE_d)\le\min_d\mathbb P(E_d)\le\prod_d\mathbb P(E_d)^{1/m}$; use Propositions 6.3 and 6.4 and
$k^{1/d}\ge k^{1/k_{\max}}$, $k\ge k^{1/k_{\max}}$ for integers $k\ge1$. $\square$

### 6.4 Boxes

**Proposition 6.6.** Let $h\le h_0$, $1/h\in\mathbb N$, $L\in h\mathbb N$, and let $\mathcal B$ be a finite family of closed boxes $\Lambda_j=\Lambda(c_j,L)$ with corners in $h\mathbb Z^m$ and centres
$D_0$-separated, $D_0:=D_F+\sqrt mL$. Put $F_L=2^m(L/h+1)^m$ (a bound for the number of faces of $\mathcal K_h$ in $\Lambda_j$). For all integers $k_j\ge1$:
(a) $\mathbb P\{N(F;\Lambda_j)\ge k_j\ \forall j\}\le\prod_jF_LC_F\exp(-c_FF_L^{-1/m}k_j^{1/m})$ (constants of Corollary 6.5 with $k_{\max}=m$);
(b) with $S^{\partial}(\Lambda_j):=\sum\{N_\sigma:\sigma\in\mathcal K_h,\ \sigma\subset\Lambda_j,\ 1\le\dim\sigma\le m-1\}$:
$\mathbb P\{S^\partial(\Lambda_j)\ge k_j\ \forall j\}\le\prod_jF_LC_F\exp(-c_FF_L^{-1/(m-1)}k_j^{1/(m-1)})$ (constants with $k_{\max}=m-1$).

*Proof.* (a) On $\Omega_h$, Lemma 6.2(a) gives $N(F;\Lambda_j)\le\sum_{\sigma\subset\Lambda_j,\dim\sigma\ge1}N_\sigma$, so $N(F;\Lambda_j)\ge k_j$ forces some face $\sigma_j\subset\Lambda_j$ with
$N_{\sigma_j}\ge\lceil k_j/F_L\rceil$. Faces in different boxes have centres at distance $\ge D_0-\sqrt mL=D_F$. A union bound over the $\le F_L^{|\mathcal B|}$ choices and
Corollary 6.5 give the claim. (b) Identical, with only faces of dimension $\le m-1$. $\square$

(§6 saved 06:18 PT.)

## 7. Proof of V1

Fix $S$, $\varepsilon>0$, and put $\eta=\varepsilon/8$, $h_1=1/\lceil1/h_0\rceil$. Below, KUT 7.1(i)/(ii) is the truncated-sum lemma quoted in §2.2.

**Tiles.** For $s\in2\mathbb N$ and $j\in\mathbb Z^m$: $Q_j=\Lambda(sj,s)$, $Q_j^{+1}=\Lambda(sj,s+2)$, $Q_j^{+2}=\Lambda(sj,s+4)$ (corners in $\mathbb Z^m\subset h\mathbb Z^m$ whenever $1/h\in\mathbb N$);
$J^+=\{j:Q_j\cap RS\ne\varnothing\}$. The tiles cover $RS$, and those in $J^+$ lie in $R\bar S+\bar B(0,\sqrt ms)$, so by Steiner's formula (mixed volumes of $R\bar S$ scale like
$R^{m-i}$)
$$\operatorname{vol}(RS)\le s^m|J^+|\le\operatorname{vol}(RS)+C_SsR^{m-1}\qquad(R\ge s).\tag{7.1}$$

**Lemma 7.1 (decomposition).** Let $\mathfrak F_\partial$ be the set of faces $\sigma\in\mathcal K_{h_1}$ with $1\le\dim\sigma\le m-1$ and $\sigma\subset\partial Q_j$ for some $j\in J^+$; then
$|\mathfrak F_\partial|\le C_m(s/h_1)^{m-1}|J^+|$, and on $\Omega_{h_1}$
$$N_S(R;F)\le\sum_{j\in J^+}N(F;\operatorname{int}Q_j)+\sum_{\sigma\in\mathfrak F_\partial}N_\sigma.\tag{7.2}$$

*Proof.* Let Γ be a component of $Z(F)$ contained in $RS$. If Γ misses $\bigcup_j\partial Q_j$, it lies in the disjoint union of the open sets $\operatorname{int}Q_j$, hence in one of them,
and that $j$ is in $J^+$. Otherwise Γ meets $\partial Q_j$ at a point of $RS$, so with $j\in J^+$; thus Γ meets $\bigcup\mathfrak F_\partial$ (each $\partial Q_j$ is the union of its
$(m-1)$-faces in $\mathcal K_{h_1}$). $\mathfrak F_\partial$ is closed under taking faces of dimension $\ge1$, and Lemma 6.2 with $\mathfrak F=\mathfrak F_\partial$ bounds the number of such Γ by
$\sum_{\mathfrak F_\partial}N_\sigma$. Each $\partial Q_j$ contains at most $2m\cdot2^{m-1}(s/h_1+1)^{m-1}$ faces. $\square$

**Lemma 7.2 (one tile).** Let $\mu\in(0,1]$, $r\ge1$, $M\in\mathbb N$, and
$S_j=N(F;Q_j^{+2})$, $\tilde X_j=\min(N(F_r;\operatorname{int}Q_j^{+1}),M)\cdot\mathbf 1[\mathrm{Crit}_\mu(F_r;Q_j^{+2})=\varnothing]$,
$\mathrm{Good}_j=\{\mathrm{Crit}_{2\mu}(F;Q_j^{+2})=\varnothing,\ \sup_{Q_j^{+2}}|G_r|<\mu,\ \sup_{Q_j^{+2}}|\nabla G_r|<\mu\}$. Then
$$N(F;\operatorname{int}Q_j)\le\tilde X_j+(S_j-M)_++M\,\mathbf 1[\mathrm{Good}_j^c],\tag{7.3}$$
$$\mathbb E\tilde X_j\le\mathbb EN(F;\operatorname{int}Q_j^{+2})+M\,\mathbb P\{\sup_{Q_j^{+2}}|G_r|\ge\mu\}.\tag{7.4}$$
$\tilde X_j$ and $b_j:=\mathbf 1[\mathrm{Crit}_{3\mu}(F_r;Q_j^{+2})\ne\varnothing]$ are random variables and functions of $F_r|_{Q_j^{+2}}$.

*Proof.* Always $N(F;\operatorname{int}Q_j)\le S_j\le M+(S_j-M)_+$, which gives (7.3) off $\mathrm{Good}_j$. On $\mathrm{Good}_j$, apply KLT 9.1 with $u=F$, $g=-G_r$ ($u+g=F_r$),
$\lambda=\mu$, $\ell=1$, to each component $\Gamma\subset\operatorname{int}Q_j$ of $Z(F)$: $W_\Gamma\subset\operatorname{int}Q_j^{+1}$, (a) holds because $\mathrm{Crit}_{2\mu}(F;Q_j^{+2})=\varnothing$, (b) because
$\sup|G_r|<\mu$. So $N(F;\operatorname{int}Q_j)\le N(F_r;\operatorname{int}Q_j^{+1})$. Also $\mathrm{Crit}_\mu(F_r;Q_j^{+2})=\varnothing$ on $\mathrm{Good}_j$ (a point with $|F_r|,|\nabla F_r|\le\mu$ would have
$|F|,|\nabla F|<2\mu$). If $N(F_r;\operatorname{int}Q_j^{+1})\le M$ this gives $N(F;\operatorname{int}Q_j)\le\tilde X_j$; otherwise $\tilde X_j=M$ and $N(F;\operatorname{int}Q_j)\le S_j\le\tilde X_j+(S_j-M)_+$.
For (7.4): on $\{\mathrm{Crit}_\mu(F_r;Q_j^{+2})=\varnothing,\ \sup_{Q_j^{+2}}|G_r|<\mu\}$, KLT 9.1 with $u=F_r$, $g=G_r$, $\lambda=\mu$, $\ell=1$ maps the components of $Z(F_r)$ in
$\operatorname{int}Q_j^{+1}$ injectively to components of $Z(F)$ in $\operatorname{int}Q_j^{+2}$; so $\tilde X_j\le N(F;\operatorname{int}Q_j^{+2})+M\mathbf 1[\sup|G_r|\ge\mu]$. Measurability: as in P-`cor:count`
(the indicator forces $|F_r|+|\nabla F_r|>0$ on $Q_j^{+2}$, and $\{\mathrm{Crit}_\mu=\varnothing\}$ is an event since $\min_{Q_j^{+2}}\max(|F_r|,|\nabla F_r|)$ is a minimum over a countable dense
set); dependence on $F_r|_{Q_j^{+2}}$ only: KLT 9.2(a). $\square$

**Choice of parameters** (in this order; each depends only on the previous ones, $q$, $S$, $\varepsilon$):
1. $D_F$; the constants $C_F,c_F$ of Corollary 6.5 for $h=h_1$ and for $k_{\max}\in\{m-1,m\}$; $p_F=\lceil2D_F/h_1\rceil$, $P_F=p_F^m$; $\eta_0^F=\eta_0(C_F,c_F,\frac1{m-1},P_F)$ (KUT 7.1(ii)).
2. $s\in2\mathbb N$ with: $\mathbb EN(F;\Lambda^\circ(0,s+4))\le(\nu+\eta/2)(s+4)^m\le(\nu+\eta)s^m$ (Lemma 3.1(d)), and $\eta sh_1^{m-1}/C_m\ge\eta_0^F$.
3. $L=s+4$, $F_L=2^m(L/h_1+1)^m$, $p_2=\lceil(D_F+\sqrt mL)/s\rceil$, $P_2=p_2^m$; $M\ge M_0(F_LC_F,c_FF_L^{-1/m},\frac1m,\eta s^m,P_2)$ (KUT 7.1(i)).
4. $\bar\delta=\min(1,\eta s^m/((m+2)M))$.
5. $\mu\in(0,1]$ with $\mathbb P\{\mathrm{Crit}_{4\mu}(F;\Lambda(0,s+4))\ne\varnothing\}\le\bar\delta/4$ (these events decrease, as $\mu\downarrow0$, to the event that $F$ has a singular zero in
   $\Lambda(0,s+4)$, which is null by Lemma 3.1(f)).
6. $r\ge1$ with $\mathbb P\{\sup_{\Lambda(0,s+4)}|G_r|\ge\mu\}+\mathbb P\{\sup_{\Lambda(0,s+4)}|\nabla G_r|\ge\mu\}\le\min(\bar\delta/4,\eta s^m/(2M))$ and $m_r(s+4)\le\mu\sqrt{\bar\delta}/(2\sqrt m)$ (Lemma 3.2).
7. $p=\lceil(4r+4)/s\rceil+2$, $P=p^m$; colour $J^+$ by $j\bmod p$. For $j\ne j'$ in one class, $\operatorname{dist}(Q_j^{+2},Q_{j'}^{+2})\ge sp-s-4>4r$, so the families
   $(\tilde X_j,b_j)$, $j$ in one class, are independent (range $4r$ of $F_r$).

By stationarity and the choices, $\mathbb E\tilde X_j\le(\nu+\eta)s^m+\eta s^m/2\le(\nu+2\eta)s^m$ by (7.4), and
$\mathbb Eb_j\le\mathbb P\{\mathrm{Crit}_{4\mu}(F;Q_j^{+2})\ne\varnothing\}+\mathbb P\{\sup|G_r|\ge\mu\}+\mathbb P\{\sup|\nabla G_r|\ge\mu\}\le\bar\delta/2$ (a point of $\mathrm{Crit}_{3\mu}(F_r)$ is in $\mathrm{Crit}_{4\mu}(F)$
when both suprema are $<\mu$).

**Exceptional events.** $E_0=\Omega_{h_1}^c$ (null), and
- $E_1=\{\sum_{J^+}\tilde X_j\ge(\nu+3\eta)s^m|J^+|\}$: Hoeffding over the $P$ classes (KLT 9.4, upper form, $t=\eta s^m$): $\mathbb P(E_1)\le e^{-2\eta^2s^{2m}|J^+|/(PM^2)}$.
- $E_2=\{\sum_{J^+}(S_j-M)_+\ge\eta s^m|J^+|\}$: classes $j\bmod p_2$ have $D_0$-separated centres ($s|j-j'|\ge sp_2\ge D_F+\sqrt mL$), so Proposition 6.6(a) ($h=h_1$) gives the
  hypothesis of KUT 7.1 with $a=1/m$; by KUT 7.1(i), $\mathbb P(E_2)\le P_2\exp(-\frac{c_FF_L^{-1/m}}8(\eta s^m|J^+|/P_2)^{1/m})$ once $|J^+|\ge P_2/(\eta s^m)$.
- $E_3=\{\sum_{J^+}b_j\ge\bar\delta|J^+|\}$: KLT 9.4 (upper form, $t=\bar\delta/2$): $\mathbb P(E_3)\le e^{-\bar\delta^2|J^+|/(2P)}$.
- $E_4=\{\#\{j\in J^+:\sup_{Q_j^{+2}}|G_r|\ge\mu\}\ge\bar\delta|J^+|\}$: KLT 9.5 with $H=G_r$, $E_j=Q_j^{+2}$; $m_H\le m_r(s+4)\le\mu\sqrt{\bar\delta}/2$, and by (3.1) and Lemma 5.1(i)
  ($sj$ is $s$-separated; $|x-y|\ge s|j-k|-\sqrt m(s+4)$ for $x\in Q_j^{+2}$, $y\in Q_k^{+2}$), $\sigma_H^2\le\sigma_s^2:=K_0\Gamma_m(\sqrt m(s+4),s)<\infty$ (**β > m**), uniformly in $r$. So
  $\mathbb P(E_4)\le e^{-\mu^2\bar\delta|J^+|/(8\sigma_s^2)}$.
- $E_5^{(i)}$ ($i\le m$): the same with $H=\partial_iG_r$ and threshold $\mu/\sqrt m$; $\sigma_H^2\le A'^2K_*\Gamma_m(\sqrt m(s+4),s)$ by (3.1). $\mathbb P(E_5^{(i)})\le e^{-c_5|J^+|}$.
- $E_6=\{\sum_{\mathfrak F_\partial}N_\sigma\ge\eta s^m|J^+|\}$: colour $\mathfrak F_\partial$ by $2c_\sigma/h_1\bmod p_F$ ($P_F$ classes with $D_F$-separated centres). Corollary 6.5 ($k_{\max}=m-1$) gives
  the hypothesis of KUT 7.1 with $a=\frac1{m-1}$, and $\eta':=\eta s^m|J^+|/|\mathfrak F_\partial|\ge\eta sh_1^{m-1}/C_m\ge\eta_0^F$ by Lemma 7.1 and step 2. KUT 7.1(ii) with $\eta'$ gives
  $\mathbb P(E_6)\le P_F\exp(-\frac{c_F}8(\eta s^m|J^+|/P_F)^{1/(m-1)})$ once $\eta s^m|J^+|\ge P_F$.

**Conclusion.** Off $E_0\cup\dots\cup E_6$: if $\mathrm{Good}_j$ fails then $\sup_{Q_j^{+2}}|G_r|\ge\mu$, or some $\sup_{Q_j^{+2}}|\partial_iG_r|\ge\mu/\sqrt m$, or (both suprema $<\mu$ and)
$\mathrm{Crit}_{2\mu}(F;Q_j^{+2})\ne\varnothing$, which gives $b_j=1$. Hence $M\#\{j\in J^+:\mathrm{Good}_j^c\}<M(m+2)\bar\delta|J^+|\le\eta s^m|J^+|$, and (7.2), (7.3) give
$$N_S(R;F)<(\nu+3\eta)s^m|J^+|+\eta s^m|J^+|+\eta s^m|J^+|+\eta s^m|J^+|=(\nu+6\eta)s^m|J^+|\le(\nu+7\eta)\operatorname{vol}(RS)$$
for $R\ge R_0$ by (7.1). Since $|J^+|\ge\operatorname{vol}(S)R^m/s^m$, the six probabilities are $\le Ce^{-cR}$, the slowest being $E_2$ (speed $|J^+|^{1/m}\asymp R$) — next $E_6$ (speed
$R^{m/(m-1)}$), and $E_1,E_3,E_4,E_5$ (speed $R^m$). As $7\eta<\varepsilon$:
$$\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR}\qquad(R\ge R_0).\qquad\blacksquare$$
$N_S(R;F)=N(F;RS)$ is a random variable by KLT 9.2(d) (no singular zeros, Lemma 3.1(f)); so is $S_j=N(F;Q_j^{+2})$, as the limit of the counts in the open
neighbourhoods $\{\operatorname{dist}(\cdot,Q_j^{+2})<1/n\}$ (as for $N_\sigma$ in §6.1); every exceptional event is measurable (sums of the random variables above;
$E_4,E_5$ are events about countable suprema).

(§7 saved 06:22 PT.)

## 8. Proof of V2 (components of diameter ≥ δ), with measurability

Fix $\delta\in(0,1]$ (any $\delta>0$ works) and put $h_\delta=1/\lceil\max(2\sqrt m/\delta,1/h_0)\rceil$, so $h_\delta\le h_0$, $1/h_\delta\in\mathbb N$, $\sqrt mh_\delta\le\delta/2$.

**Lemma 8.1.** Let $\Lambda$ be a closed box with corners in $h_\delta\mathbb Z^m$ and $S^\partial_\delta(\Lambda)=\sum\{N_\sigma:\sigma\in\mathcal K_{h_\delta},\ \sigma\subset\Lambda,\ 1\le\dim\sigma\le m-1\}$. On $\Omega_{h_\delta}$, the
number of components of $Z(F)$ of diameter $\ge\delta$ contained in Λ is at most $S^\partial_\delta(\Lambda)$.

*Proof.* Lemma 6.2(a) with $\mathfrak F$ = faces of dimension $\ge1$ in Λ. If the minimal face $\sigma_\Gamma$ of such a Γ were an $m$-cell, Γ would miss $\partial\sigma_\Gamma$ and meet
$\operatorname{int}\sigma_\Gamma$, so $\Gamma\subset\operatorname{int}\sigma_\Gamma$ (connectedness) and $\operatorname{diam}\Gamma\le\sqrt mh_\delta<\delta$. So $\dim\sigma_\Gamma\le m-1$, and injectivity of $\Gamma\mapsto(\sigma_\Gamma,K_\Gamma)$ gives the bound. $\square$

**Proof of V2.** Keep §7 verbatim except: (i) $S_j$ is replaced by $S^{(\delta)}_j:=S^\partial_\delta(Q_j^{+2})$; (ii) in step 3, $M$ is chosen $\ge M_0(F_L^\delta C^\delta_F,c^\delta_F(F^\delta_L)^{-1/(m-1)},\frac1{m-1},\eta s^m,P_2)$,
where $F^\delta_L=2^m(L/h_\delta+1)^m$ and $C^\delta_F,c^\delta_F$ are the constants of Corollary 6.5 for $h=h_\delta$, $k_{\max}=m-1$; (iii) $E_2$ becomes
$E_2^\delta=\{\sum_{J^+}(S^{(\delta)}_j-M)_+\ge\eta s^m|J^+|\}$. Then:
- (7.2) holds with $N^{\ge\delta}$ on the left and $N^{\ge\delta}(F;\operatorname{int}Q_j)$ in the sum (a component of diameter $\ge\delta$ contained in $RS$ is either inside some $\operatorname{int}Q_j$ or
  charged to $\mathfrak F_\partial$ exactly as before).
- (7.3) becomes $N^{\ge\delta}(F;\operatorname{int}Q_j)\le\tilde X_j+(S^{(\delta)}_j-M)_++M\mathbf 1[\mathrm{Good}_j^c]$: by Lemma 8.1, $N^{\ge\delta}(F;\operatorname{int}Q_j)\le S^{(\delta)}_j\le M+(S^{(\delta)}_j-M)_+$ always;
  on $\mathrm{Good}_j$ with $N(F_r;\operatorname{int}Q_j^{+1})\le M$, $N^{\ge\delta}(F;\operatorname{int}Q_j)\le N(F;\operatorname{int}Q_j)\le\tilde X_j$ as in Lemma 7.2.
- $\mathbb P(E_2^\delta)\le P_2\exp(-\frac{c_F^\delta(F_L^\delta)^{-1/(m-1)}}8(\eta s^m|J^+|/P_2)^{1/(m-1)})$ by Proposition 6.6(b) ($h=h_\delta$) and KUT 7.1(i) with $a=\frac1{m-1}$.
- $\tilde X_j$, $E_1,E_3,E_4,E_5,E_6$ are unchanged.
Off $E_0\cup\Omega_{h_\delta}^c\cup E_1\cup E_2^\delta\cup E_3\cup\dots\cup E_6$, $N^{\ge\delta}_S(R;F)<(\nu+7\eta)\operatorname{vol}(RS)$ for $R\ge R_0$; the slowest probabilities are now $E_2^\delta$ and $E_6$, both
of speed $|J^+|^{1/(m-1)}\asymp R^{m/(m-1)}$. Hence $\mathbb P\{N^{\ge\delta}_S(R;F)>(\nu+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^{m/(m-1)}}$. $\blacksquare$

(For $m=2$ this reads speed $R^2$, the planar statement of the problem sheet.) The same argument bounds $N^{\ge\delta}$ by sums of counts on faces of dimension $\le m-1$ only;
the $m$-dimensional cells, whose tails are the weakest, never enter.

### 8.1 Measurability of $N^{\ge\delta}$

**Lemma 8.2.** For bounded open $U\subset\mathbb R^m$ and $\delta>0$, $N^{\ge\delta}(F;U)$ is a random variable. So V2 bounds a true probability, not an outer one.

*Proof.* *Step 1 (Hausdorff stability).* Let $u\in C^2(\mathbb R^m)$ with $|u|+|\nabla u|>0$ on $\bar U$, and $\Gamma_1,\dots,\Gamma_n$ the components of $Z(u)$ contained in $U$ (finitely many, KLT 9.2(c)).
Choose $\kappa>0$ with $\max(|u|,|\nabla u|)\ge2\kappa$ on $\bar U$, $\ell_0=\min_i\operatorname{dist}(\Gamma_i,\mathbb R^m\setminus U)>0$, $\lambda=\kappa$, $\ell=\min(1,\ell_0/2)$, $\mu=\kappa\ell$. Then hypothesis (a)
of KLT 9.1 holds on each $W_{\Gamma_i}\subset U$. Let $v\in C^1$ near $\bar U$ with $g=v-u$, $\|g\|_{C^0(\bar U)}<\mu$ and $\|\nabla g\|_{C^0(\bar U)}<\lambda$. In the flow box $\Psi:\Gamma_i\times(-\mu,\mu)\to A_{\Gamma_i}$
of KLT 9.1, $\frac d{ds}v(\Psi(p,s))=1+\nabla g\cdot X>0$ ($|X|<1/\lambda$), and $v(\Psi(p,s))$ is positive for $s>\|g\|_\infty$ and negative for $s<-\|g\|_\infty$; so each flow line carries
exactly one zero $\Psi(p,s_v(p))$, $|s_v(p)|\le\|g\|_\infty$, and $s_v$ is continuous (implicit function theorem). Ψ is onto $A_{\Gamma_i}$: its image is open, connected, contains
$\Gamma_i$ and lies in $\{|u|<\mu\}$, and it is relatively closed in $A_{\Gamma_i}$ (if $\Psi(p_n,s_n)\to x\in A_{\Gamma_i}$, pass to $p_n\to p$, $s_n\to s=u(x)\in(-\mu,\mu)$; the flow line of $p$
stays in $A_{\Gamma_i}\subset W_{\Gamma_i}$, where $|X|<1/\lambda$, so it exists on $(-\mu,\mu)$ and $x=\Psi(p,s)$). Hence $Z(v)\cap A_{\Gamma_i}=\{\Psi(p,s_v(p)):p\in\Gamma_i\}$, a continuous image
of $\Gamma_i$, is connected. On $\partial A_{\Gamma_i}\subset\bar W_{\Gamma_i}\subset\bar U$ we have $|u|=\mu>|g|$, so $v\ne0$ there, and every connected subset of $Z(v)$ meeting $A_{\Gamma_i}$ lies in
$A_{\Gamma_i}$. So $Z(v)\cap A_{\Gamma_i}$ is a single component $C_i\subset U$ of $Z(v)$. Since $|\Psi(p,s)-p|\le|s|/\lambda$, the Hausdorff
distance between $C_i$ and $\Gamma_i$ is $\le\|g\|_\infty/\lambda$, so $\operatorname{diam}C_i\ge\operatorname{diam}\Gamma_i-2\|g\|_\infty/\lambda$; the $C_i$ are distinct.
*Step 2 (openness).* Fix a closed ball $\bar B\supset\bar U$ and work in the separable Banach space $C^1(\bar B)$; for $v\in C^1(\bar B)$, $N^{>\delta'}(v;U)$ (components of diameter $>\delta'$)
depends only on $v|_{\bar U}$ (KLT 9.2(a)). By Step 1, if $u$ is $C^2$ with $|u|+|\nabla u|>0$ on $\bar U$ and $N^{>\delta'}(u;U)\ge k$, then $N^{>\delta'}(v;U)\ge k$ for all $v$ in a $C^1(\bar B)$-ball around
$u$. So on the full-measure event $\Omega'=\{|F|+|\nabla F|>0\text{ on }\bar U\}$, $\{N^{>\delta'}(F;U)\ge k\}=\{F|_{\bar B}\in\operatorname{int}L_k\}$ with $L_k=\{v:N^{>\delta'}(v;U)\ge k\}$; and $\omega\mapsto F|_{\bar B}$
is measurable into $C^1(\bar B)$ (point evaluations of $v,\partial_iv$ on a countable dense set are a norming family). *Step 3.* On $\Omega'$, $N(F;U)<\infty$, so
$\{N^{\ge\delta}(F;U)\ge k\}=\bigcap_n\{N^{>\delta-1/n}(F;U)\ge k\}$ (a decreasing sequence of finite sets of components, each of size $\ge k$, has an intersection of size $\ge k$). $\square$

(§8 saved 06:23 PT.)

## 9. V3: two-sided concentration at speed R under stretched-exponential covariance decay

The upper half is V1. For the lower half I use BMR20 Corollary 1.6 (`c:con_euc`, read in the arXiv source, with its proof in their §5). **Its statement:** let $f$
be an a.s. $C^2$ stationary Gaussian field on $\mathbb R^d$ with covariance κ such that $(f(x),\nabla f(x),f(y),\nabla f(y))$ is non-degenerate for all $x\ne y$; let $N$ be a
super-additive topological count (integer-valued random variables $N(B)$ indexed by affine stratified sets $B$, each $\sigma_{\rm top}(B)$-measurable, with
$N(B)\ge\sum N(B_i)$ for disjoint affine stratified $B_i\subset B$) satisfying the LLN $N(sB)/(s^d\operatorname{Vol}B)\to c_N>0$ in probability for every affine stratified $B$;
assume (e:decay) $\partial^\alpha\kappa(x)\to0$ for $|\alpha|\le2$. Then for every affine stratified $B$ and $\varepsilon,C>0$ there are $c_1,c_B$ with, for all $s\ge1$,
$$\mathbb P\Bigl[\tfrac{N(sB)}{s^d\operatorname{Vol}B}\le c_N-\varepsilon\Bigr]\le c_1\inf_{r\in[1,s]}\bigl(e^{-C(s/r)^d}+e^{c_B(s/r)^d}(rs)^d\bar\kappa(r)\bigr),\qquad\bar\kappa(r)=\sup_{|x|\ge r}|\kappa(x)|.$$

**Hypothesis checks for $F=q*W$, $q\in\mathcal A_m$, $d=m$.**
1. *$C^2$, stationary:* Lemma 3.1(b).
2. *Non-degeneracy for $x\ne y$.* If $a F(x)+b\cdot\nabla F(x)+cF(y)+d\cdot\nabla F(y)=0$ a.s., its variance $\|\varphi\|_2^2$ vanishes, where
   $\varphi(u)=aq(x-u)+b\cdot\nabla q(x-u)+cq(y-u)+d\cdot\nabla q(y-u)$. Taking Fourier transforms, $\hat q(-\lambda)\,P(\lambda)=0$ a.e. with
   $P(\lambda)=(a+2\pi i\,b\cdot\lambda)e^{-2\pi ix\cdot\lambda}+(c+2\pi i\,d\cdot\lambda)e^{-2\pi iy\cdot\lambda}$ (up to the sign convention, which does not matter). $\hat q$ is continuous and not a.e. zero,
   so $P$ vanishes on a set of positive measure; $P$ is real-analytic, so $P\equiv0$. On each line $\lambda=\lambda_0+tw/|w|^2$, $w=y-x\ne0$: $(\alpha+\beta t)e^{2\pi it}=-(\gamma+\delta t)$ for all
   real $t$, with $\alpha+\beta t=(a+2\pi ib\cdot\lambda)e^{2\pi iw\cdot\lambda_0}$. Evaluating at $t\in\mathbb Z$ and $t\in\mathbb Z+\frac12$ forces $\alpha+\beta t\equiv0$. So $a+2\pi ib\cdot\lambda\equiv0$, i.e.
   $a=0,b=0$, and then $c=0,d=0$.
3. *(e:decay):* $|\partial^\alpha K(x)|\le A_\alpha A_0K_*(1+|x|)^{-\beta}\to0$ (Lemma 3.1(c)).
4. *The count.* $N(B)$ := number of components of $Z(F)$ contained in $\operatorname{int}B$. Super-additive (disjoint $B_i\subset B$ have disjoint interiors inside $\operatorname{int}B$).
   *Topological measurability:* fix $B$; a.s. $F$ restricted to the affine hull of each stratum of dimension $\ge1$ has no singular zero (Bulinskaya, NS16 Lemma 6, finitely many
   planes) and $F\ne0$ on the 0-strata; then every zero of $F$ in $B$ is a limit of points of $B$ with $F>0$, so $Z(F)\cap B=\operatorname{Fr}_B(\{F>0\}\cap B)$. A stratified homeomorphism
   of $B$ preserves $\operatorname{int}B$ (invariance of domain), so the number of components of $\operatorname{Fr}_B(E)$ contained in $\operatorname{int}B$ is the same for all $E\in[\{F>0\}]_B$; by
   KLT 9.2(a) it equals $N(B)$. So $N(B)$ is a.s. equal to a function of the class $[\{F>0\}]_B$, whose measurability BMR20 prove (their Cor. `c:measurability`).
5. *LLN, $c_N=\nu>0$.* For every compact convex $B$ with interior point $x_0$: by stationarity $N(sB)$ has the law of $N(F;s(\operatorname{int}B-x_0))$, and NS16 Theorem 1
   (with $S=\operatorname{int}B-x_0$, bounded open convex $\ni0$; hypotheses (ρ1)–(ρ4) by Lemma 3.1(d)) gives a.s. convergence of the latter, so convergence in probability of
   $N(sB)/(s^m\operatorname{Vol}B)$ to ν. This covers cubes and convex polytopes. **Caveat (checked by reading the proof):** BMR20 state the LLN for every affine stratified set,
   which I do not verify for non-convex ones; their proof of Cor. 1.6 (lines 1632–1660 of the source) uses the LLN only for the cubes $rB_0$ ("by stationarity and the law of
   large numbers"), super-additivity for $sB$ and the disjoint cubes inside it, and Cor. 1.2 for finite unions of cubes. So the conclusion holds for $B$ a convex polytope.
6. *Decay rate:* $|K(x)|\le Ce^{-b|x|^\alpha}$ for $|x|\ge1$ gives $\bar\kappa(r)\le Ce^{-br^\alpha}$ ($r\ge1$). With $r=c_3s^{m/(m+\alpha)}$, $(s/r)^m=c_3^{-m}s^{m\alpha/(m+\alpha)}$ and
   $e^{c_B(s/r)^m}(rs)^m\bar\kappa(r)\le C's^{2m}\exp((c_Bc_3^{-m}-bc_3^\alpha)s^{m\alpha/(m+\alpha)})$. Since $c_B$ depends on the constant $C$ of the first term, fix $C=1$ first;
   then take $c_3$ so large that $bc_3^\alpha\ge2c_Bc_3^{-m}$ (and $r\in[1,s]$ for $s\ge s_0$). This gives $\mathbb P[\dots]\le c_4e^{-\gamma_0s^{m\alpha/(m+\alpha)}}$ with
   $\gamma_0=\min(c_3^{-m},bc_3^\alpha/4)>0$ (the factor $s^{2m}$ absorbed). I redid this step from the displayed inequality; only some $\gamma_0>0$ is needed.

**Conclusion.** Let $0<\varepsilon<\nu$ (for $\varepsilon\ge\nu$ the lower event is empty). Pick a convex polytope $P\subset S$ (convex hull of finitely many points of $S$) with
$\operatorname{Vol}P\ge\operatorname{Vol}S\,(\nu-\varepsilon)/(\nu-\varepsilon/2)$. Then $N_S(R;F)\ge N(RP)$, and $N_S<(\nu-\varepsilon)\operatorname{vol}(RS)$ forces $N(RP)/(R^m\operatorname{Vol}P)<\nu-\varepsilon/2$. Hence
$\mathbb P\{N_S<(\nu-\varepsilon)\operatorname{vol}(RS)\}\le c_4e^{-\gamma_0R^{m\alpha/(m+\alpha)}}\le c_4e^{-\gamma_0R}$ for $R\ge1$ (item 6 with $B=P$ and $\varepsilon/2$), because $\frac{m\alpha}{m+\alpha}\ge1\iff\alpha\ge\frac m{m-1}$. With V1,
$\mathbb P\{|N_S-\nu\operatorname{vol}(RS)|>\varepsilon\operatorname{vol}(RS)\}\le Ce^{-cR}$ for $R\ge R_0$. **V3 VALID.** For Bargmann–Fock, $K(x)=e^{-|x|^2/2}$, $\alpha=2\ge\frac m{m-1}$ for all $m\ge2$.

## 10. V4: the examples

*(a) Bargmann–Fock.* $q(z)=(2/\pi)^{m/4}e^{-z\cdot z}$ is entire and real on $\mathbb R^m$, and $|q(x+iy)|=(2/\pi)^{m/4}e^{-|x|^2+|y|^2}\le(2/\pi)^{m/4}e^{\tau^2}e^{-|x|^2}\le A_{\tau,\beta}(1+|x|)^{-\beta}$ on
$T_\tau$, for every $\tau>0$ and $\beta>m$. Covariance: $|x-u|^2+|y-u|^2=2|u-\frac{x+y}2|^2+\frac12|x-y|^2$ and $\int e^{-2|v|^2}dv=(\pi/2)^{m/2}$, so
$\mathbb EF(x)F(y)=(2/\pi)^{m/2}(\pi/2)^{m/2}e^{-|x-y|^2/2}=e^{-|x-y|^2/2}$.
*(b) $q(x)=(1+|x|^2)^{-\gamma}$, $\gamma>m/2$, $\tau<1$.* With $w(z)=1+z\cdot z=1+|x|^2-|y|^2+2i\,x\cdot y$, on $T_\tau$:
$\operatorname{Re}w\ge1+|x|^2-\tau^2\ge(1-\tau^2)(1+|x|^2)>0$. So $q(z)=\exp(-\gamma\operatorname{Log}w(z))$ (principal branch) is holomorphic on $T_\tau$, equals $(1+|x|^2)^{-\gamma}$ on $\mathbb R^m$, and
$|q(z)|=|w|^{-\gamma}\le(\operatorname{Re}w)^{-\gamma}\le(1-\tau^2)^{-\gamma}(1+|x|^2)^{-\gamma}\le2^\gamma(1-\tau^2)^{-\gamma}(1+|x|)^{-2\gamma}$. So $q\in\mathcal A_m$ with $\beta=2\gamma>m$, $A=2^\gamma(1-\tau^2)^{-\gamma}$.
*Polynomial covariance.* $q>0$, so for $|x|\ge1$, $K(x)\ge\int_{B(0,1)}q(x-u)q(u)du\ge|B(0,1)|\,2^{-\gamma}(1+(|x|+1)^2)^{-\gamma}\ge c(1+|x|)^{-2\gamma}$, while $K(x)\le K_0(1+|x|)^{-2\gamma}$ by
Lemma 3.1(c). So $K(x)\asymp(1+|x|)^{-2\gamma}$: polynomial, not stretched-exponential; V1 and V2 apply, V3's covariance hypothesis fails. (For (b) with $\tau\ge1$ the
function has singularities where $w=0$, e.g. $x=0$, $|y|=1$; so $\tau<1$ is needed.) **V4 VALID.** Numerical sanity checks: §14.

(§§9–10 saved 06:26 PT.)

## 11. V5: literature

**Searches** (06:09–06:27 PT; downloads in /tmp only): arXiv API, 31 abstract/title queries (e.g. "nodal components"+"upper tail", "nodal"+"large deviation",
"number of nodal domains"+"exponential", "Nazarov-Sodin"+"concentration", "Bargmann-Fock"+"components", "Betti numbers"+"Gaussian"+"concentration", "component count"+
"Gaussian", "quasi-association", "number of nodal components", "nodal components"+"exponential", "exponential concentration"+"Gaussian field", "nodal"+"Kostlan"+
"concentration", titles with nodal+concentration/deviations); OpenAlex, 4 free-text queries (published versions); the known-results paragraphs of the problem sheet,
of `paper/nodal-concentration-bf/main.tex` (§1.3) and of McA26 (its introduction, "Concentration bounds", lines 139–145 of the source); BMR20 §1.3.

**What is in print, by type** (none of it is an exponential or stretched-exponential upper tail for component counts of a non-eigenfunction stationary field on $\mathbb R^m$, $m\ge3$):
- *Exponential concentration of nodal component counts, eigenfunction fields, dimension 2:* Nazarov–Sodin 2009 (random spherical harmonics); Rozenshein (arithmetic
  random waves, arXiv:1604.00638, IMRN 2016); Lakshmi Priya (monochromatic random waves on growing balls, RSH and ARW on small balls; arXiv:2012.10302, AIHP 2026).
- *General stationary fields, lower tail only:* Rivera–Vanneuville (planar, AIHP 2019); BMR20 Cor. 1.6 (any $d$, speed $s^{d\alpha/(d+\alpha)}$).
- *Two-sided but super-polynomial only:* McAuley (arXiv:2601.04002, Cor. `c:concentration`: $\mathbb P(|\bar\Phi(\Lambda_R)|>\epsilon R^d)=O(R^{-N})$ for every $N$, from moment
  bounds $\mathbb E\bar\Phi^{2n}=O(R^{nd}\log^{(m)}R)$); its introduction states the same state of the art (exponential only for eigenfunctions, lower bounds only otherwise).
- *Dimension one / local functionals:* Basu–Dembo–Feldheim–Zeitouni (zeros, IMRN 2018), Nguyen–Zeitouni (trigonometric polynomials, AIHP 2024), overcrowding for zero
  counts and planar nodal length (arXiv:2012.10857), zero over/undercrowding transitions (2025).
- *LLN / variance / CLT / other functionals:* NS16; Lin (arXiv:2205.01065, asymptotic laws for topology of zero sets incl. Bargmann–Fock); Beliaev–McAuley–Muirhead (CLT,
  AOP 2024; covariance formula, AIHP 2025; planar excursion counts, PTRF 2020); Nazarov–Sodin (variance on $\mathbb S^2$, JMP 2020); Muirhead–Wigman (giant-component
  volume, arXiv:2406.09659); Cheng–Liu–Shao–Xu (CLTs for the unbounded excursion component, arXiv:2610.37240).
- *Kostlan / compact manifolds:* exponential rarefaction results concern counts of the order of the maximal (Harnack-type) bound, far above the mean, not concentration
  at the Nazarov–Sodin scale; and they are not stationary fields on $\mathbb R^m$.

**Verdict V5: NEW AS FAR AS WE CAN TELL.** Limits: arXiv and OpenAlex only (no MathSciNet/zbMATH); a result stated as a by-product inside a paper on another topic, or
not indexed by these services, could be missed. Within this project, the planar class (`targets/analytic-upper-tail/`) and the Kostlan case are not "in print".

## 12. Answers to the brief's questions

**(1) What limits the speed to $R$ in V1, and to $R^{m/(m-1)}$ in V2? What would give $R^m$?**
In V1 every exceptional event has speed $R^m$ except two: $E_6$ (boundary faces, speed $R^{m/(m-1)}$) and $E_2$, the truncated sum $\sum_{J^+}(S_j-M)_+$ of box counts, whose only
input is the one-box tail $\mathbb P\{N(F;\Lambda)\ge k\}\le Ce^{-ck^{1/m}}$ (Proposition 6.6(a)). That exponent $1/m$ comes from refined Bézout on the $m$-dimensional cells: a
Taylor polynomial of degree $D$ allows $\approx D^m$ components, and degree $D$ costs only $\approx2^{-D/4}$ (Proposition 6.4), i.e. $e^{-ck^{1/m}}$ for $k$ components. With
such tails, KUT 7.1 is sharp in its scenario: one tile carrying $\asymp\eta|J^+|\asymp R^m$ extra components has probability $\approx e^{-c(R^m)^{1/m}}=e^{-cR}$. So speed $R$
reflects the stretched-exponential one-box tail the method proves; I proved no lower bound for the true upper-tail probability.
In V2, Lemma 8.1 charges every component of diameter $\ge\delta$ to a face of dimension $\le m-1$, whose tails are $e^{-ck^{1/(m-1)}}$; the same one-big-tile scenario gives
$e^{-c(R^m)^{1/(m-1)}}=e^{-cR^{m/(m-1)}}$, which is also the speed of $E_6$.
*Speed $R^m$* would follow from an $\mathbb R^m$ **Lemma U**: there are $\theta_0>0$, $C_U$ and $D$ with $\mathbb E\exp(\theta_0\sum_{i\in I}T_i)\le C_U^{|I|}$ for every finite family $I$ of
unit cubes $U_i$ with corners in $\mathbb Z^m$ and $D$-separated centres, where $T_i=N(F;\operatorname{int}U_i)+\sum\{N_\sigma:\sigma\subset\partial U_i,\ 1\le\dim\sigma\le m-1\}$ (face counts replace the
planar $\#(Z\cap\partial U_i)$, which is infinite when $m\ge3$). Then KUT 7.1 with $a=1$ (or Chernoff directly) gives $E_2$ and $E_6$ speed $R^m$, and V1 holds at speed $R^m$.
For V2 at speed $R^m$ it suffices to have exponential joint tails for $N_\sigma$ with $2\le\dim\sigma\le m-1$ (edges already have them, Proposition 6.3); for $m=3$ this is an
exponential joint tail for nodal-component counts of the planar restrictions $F|_\Pi$ on small squares. (For finite-range fields the planar paper's Proposition
`prop:necessary` shows that an exponential one-box tail is necessary for speed $R^2$; I did not check its $m$-dimensional version.)

**(2) What replaces the polynomial structure the Kostlan proof has on its faces?** (I know the Kostlan argument only through KUT.) There, the restriction of the field to a
face is, in a chart, a polynomial of degree $n$ (a Kostlan polynomial on a great subsphere), so it is entire with explicit growth, its regularity on faces is algebraic, and
its counts are capped by Bézout. Here $F$ is neither polynomial nor entire. The replacements are: (i) the complexification $\Psi$ on the tube $T_\tau$ with covariance bounds
$K_0(1+|\operatorname{Re}z-\operatorname{Re}w|)^{-\beta}$ uniform in the imaginary parts (Lemma 4.1); (ii) faces of side $h\le\tau/(8\sqrt m)$, so that the Cauchy polydiscs $D_k(2h)$ stay inside
the tube, with **local Taylor polynomials of adaptive degree** $d_\sigma\approx k_\sigma^{1/k}$ (Lemma 6.1) fed into refined Bézout (KUT 4.1), so there is no deterministic cap on any
face count; (iii) probabilistic control of the Taylor error and of near-critical values by Borell–TIS (α-events, Schur-test row sums) and Gershgorin (γ-events), in place of
explicit Kostlan covariances; (iv) Jensen's formula on edges (exponential moments); (v) stationarity plus Bulinskaya on the coordinate $k$-planes of the grid, with
$\operatorname{Cov}(F,(\partial_iF)_{i\in I})\succeq\lambda_*I$ (Lemma 3.1(e),(f)), in place of the algebraic genericity of face restrictions.

**(3) Where exactly is $\beta>m$ used?** Only through summability of $(1+|x|)^{-\beta}$ over $\mathbb R^m$:
(a) $c_\beta=\int_{\mathbb R^m}(1+|w|)^{-\beta}dw<\infty$ in Lemma 3.1(c) — all covariance bounds for $F,\partial^\alpha F,\Psi$ (Lemma 4.1) and for $G_r,\partial_iG_r$ uniformly in $r$ (3.1);
(b) $\Gamma_m(a,D)<\infty$ (Lemma 5.1(i)) — the Borell–TIS variance proxies $\sigma_E^2$ (edges, Proposition 6.3), $\sigma_\alpha^2$ (α-events, Proposition 6.4) and $\sigma_s^2$ (few bad
tiles, $E_4$, $E_5$);
(c) $\varepsilon_m(D)\to0$ (Lemma 5.1(ii),(iii)) — the Gershgorin density bounds (second factor of Proposition 6.3; γ-events of Proposition 6.4), i.e. the existence of finite
separations $D_*,D_F$.
Not needed there: NS16 (LLN and $\nu>0$), the existence of the holomorphic extension $\Psi$ ($k_z\in L^2$) and the remainder bounds of Lemma 3.2 need only
$\partial^\alpha q\in L^2$, i.e. $\beta>m/2$. With $\beta\le m$ the row sums over a separated set diverge, so
joint suprema, joint densities and the few-bad-tiles bound fail as proved here.

## 13. Final verdicts and weakest points

| claim | verdict | route |
|---|---|---|
| V1 | **VALID** | tube complexification; Jensen on edges and Taylor + refined Bézout + Borell–TIS/Gershgorin on $k$-faces; minimal faces give box tails $e^{-ck^{1/m}}$; truncation $F=F_r+G_r$, stability lemma, Hoeffding over residue classes, few bad tiles; truncated sums (KUT 7.1, $a=1/m$) |
| V2 | **VALID** (true probability: measurability proved, Lemma 8.2) | as V1, with large components charged to faces of dimension $\le m-1$ (Lemma 8.1); KUT 7.1 with $a=1/(m-1)$ |
| V3 | **VALID** | V1 + BMR20 Cor. 1.6 (hypotheses checked; LLN caveat in §9 item 5) |
| V4 | **VALID** | direct computation (§10), numerics (§14) |
| V5 | **NEW AS FAR AS WE CAN TELL** | §11 |

Weakest points (for an auditor):
1. Verified inputs used without re-proof: KUT Lemma 4.1 (tall/short components via refined Bézout in dimension $k$), KUT Lemma 7.1 (truncated sums), KLT 9.1–9.5
   (stability, counting facts, Morrey, Hoeffding, few bad cells), [P-wn]. Their hypotheses were checked where they are applied.
2. BMR20's LLN hypothesis is stated for every affine stratified set; I verify it for compact convex sets only and rely on having read their proof, which uses cubes only.
3. NS16 Lemma 6 is applied to restrictions of $F$ to coordinate $k$-planes (and, in §9 item 4, to the affine hulls of the strata of $B$); its hypotheses (unit variance after
   normalisation, $C^{2,2}$ kernel, non-degenerate gradient covariance, here a compression of $\Sigma\succ0$) are checked in Lemma 3.1(f).
4. Measurability of face counts on closed faces is obtained as a limit of counts in open neighbourhoods (§6.1); the exceptional events are measurable.
5. The answers in §12(1) about what "limits" the speed describe the method; no lower bound on the true upper-tail probability is proved.
6. Constants are not tracked; $R_0$ depends on $q,S,\varepsilon$ (and δ).
7. Lemma 5.1 is where $\beta>m$ enters; it needs the shell (annulus) count, not the ball count (my first draft had the ball count, which would need $\beta>m+1$;
   corrected at 06:30 PT). §14 checks the two series numerically.

(§§11–13 saved 06:30 PT.)

## 14. Numerics (`code_blind_A/check_examples.py`, output `check_examples_out.txt`, 3.5 KB; run with `nice -n 10`, ≤ 2 threads, < 2 s)

Sanity checks only; no claim depends on them.
- **(A) V4(b) tube bound, $m=3$**, $\gamma\in\{1.6,2,3\}$, $\tau\in\{0.5,0.9,0.99\}$, $4\cdot10^5$ random points with $|x|\le80$, $|y|<\tau$, plus adversarial points ($x=0$, $|y|\to\tau$):
  $\min\operatorname{Re}w/((1-\tau^2)(1+|x|^2))=1.000000$ (equality at $x=0$, $|y|\to\tau$) and $\max|q|/(2^\gamma(1-\tau^2)^{-\gamma}(1+|x|)^{-2\gamma})\in[0.13,0.81]$, i.e. $\le1$ throughout.
- **(B) Polynomial covariance, $m=3$** (exact radial reduction to a 1-D integral): for $\gamma=2$, $K(R)(1+R)^4$ runs between 12.6 and 30.4 for $R\in[1,500]$ and
  $K(R)R^4\to19.7386$ versus $2\int q=2\pi^2=19.7392$ (the regions $u\approx0$ and $u\approx x$ both contribute $q(R)\int q$); for $\gamma=1.6$ ($\beta=3.2$), $K(R)(1+R)^{3.2}$ grows
  slowly from 14 to 83, consistent with $\to2\int q=118.6$ at rate $R^{-0.2}$. So $K\asymp(1+|x|)^{-2\gamma}$, as proved in §10.
- **(C) Bargmann–Fock identity, $m=3$:** relative error $\le2\cdot10^{-16}$ for $R\in\{0.1,0.5,1,2,3,4,5\}$.
- **(D) Lemma 5.1 series, $m=3$:** shell count $\sum_{l\le L}[(2l+3)^3-(2l-1)^3]l^{-\beta}$ for $L=10^2,10^4,10^6$: β = 3 gives 361, 582, 803 (logarithmic divergence); β = 3.5
  gives 211.7, 220.4, 221.2; β = 4 gives 166.48, 166.96, 166.96. The ball count $\sum(2l+3)^3l^{-\beta}$ still diverges at β = 4 (194, 232, 268) and converges only for β > 4 = m + 1 (β = 4.5:
  156.9, 158.35, 158.50). $\varepsilon_3(D)$ at β = 4: 10.4, 0.267, 0.0167, 0.00104 for $D=2,5,10,20$.

(§14 saved 06:36 PT. Proofreading pass 06:31–06:37 PT: sign in Lemma 3.1(e), KLT 9.4 upper form via $M-X_j$, measurability of $S_j$ in §7, onto-ness of the flow box
and $v\ne0$ on $\partial A_\Gamma$ in Lemma 8.2, order of constants in §9 item 6, §12(3) wording, weak point 3, reading record, §14 ranges. No verdict changed.
File final at 06:37 PT.)

## Addendum: item (11) and the class 𝒜_m

Requested by the coordinator after the main report; started 06:43 PT. Read for it: `problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex`
lines 195–254 (items (9)–(11) and the start of the proof sketch), and the Setting of my brief again. Nothing else was opened. I take item (11) as the verified
sheet item. I did not re-prove it; I only matched its hypotheses and its objects with the class 𝒜_m and with V1.

**Answer: YES.** Let $q\in\mathcal A_m$: $q:\mathbb R^m\to\mathbb R$, $q\not\equiv0$, holomorphic on $T_\tau$, $|q(x+iy)|\le A(1+|x|)^{-\beta}$ there, $\beta>m$.
- **(W1$_m$).** $q$ is the restriction of a holomorphic function, so $q\in C^\infty(\mathbb R^m)$. By Lemma 3.1(a) (Cauchy estimates on polydiscs of radius $\tau/(4\sqrt m)$
  inside $T_\tau$), $|\partial^\alpha q(x)|\le A_\alpha(1+|x|)^{-\beta}$ for every α, and $(1+|x|)^{-\beta}\in L^2(\mathbb R^m)$ because $2\beta>m$. So $\partial^\alpha q\in L^2$ for $|\alpha|\le3$, indeed for all α.
- **(W2$_m$).** The tube bound at $y=0$, with the same $A$ and the same $\beta>m$.
- **(W3).** $q\not\equiv0$ is part of the definition of $\mathcal A_m$; $q$ is real-valued, so $F=q*W$ is the same real field in both statements.
- **Same objects.** Take $\ell=0$ in (11). The field is the same: any two continuous versions of $q*W$ are indistinguishable, so the counts agree almost surely. The
  set $S$ is the same (bounded, open, convex, containing 0). And $N_S(R;F-0)=N(F;RS)$ is the number of components of $F^{-1}(0)$ contained in $RS$, which is my
  $N_S(R;F)$ (§2.1). Item (11) defines $\nu(0)=\lim_tt^{-m}\mathbb EN(F;(-\frac t2,\frac t2)^m)$ and identifies it with the Nazarov–Sodin constant of NS16 Theorem 1. My ν is
  that constant, and Lemma 3.1(d) identifies it with the same limit of means over the open cubes $\Lambda^\circ(0,t)=(-\frac t2,\frac t2)^m$. So $\nu(0)=\nu$.

**Consequence.** For $m\ge3$, every $q\in\mathcal A_m$, every such $S$ and every $\varepsilon>0$, V1 and item (11) give, for $R\ge R_0$,
$$\mathbb P\{|N_S(R;F)-\nu\operatorname{vol}(RS)|>\varepsilon\operatorname{vol}(RS)\}\le Ce^{-cR}+2e^{-c\operatorname{vol}(RS)}\le C'e^{-c'R},$$
with no hypothesis on the covariance $K$. For $m=2$, $\mathcal A_2$ is exactly the class of item (9) of the sheet, which states the same two-sided bound at speed $R$.
My V1 proof is written for $m\ge3$, and I did not redo the case $m=2$. The two-sided speed $R$ comes from the upper tail; the lower tail of item (11) is much faster,
with speed $\operatorname{vol}(RS)\asymp R^m$.

**Effect on my verdicts: none changes.** V3 stays VALID. For $q\in\mathcal A_m$ it is now a corollary of V1 and item (11), and that route gives more:
- a lower tail at speed $R^m$ instead of BMR20's $R^{m\alpha/(m+\alpha)}$;
- no covariance hypothesis;
- no dependence on the BMR20 law-of-large-numbers caveat (§9 item 5, weak point 2).

Item (11)'s sharpness statement (its lower tail fails at speed $R^m$ for kernels with $\beta\in(\frac m2,m]$) is consistent with §12(3), where $\beta>m$ enters only
through summability of $(1+|x|)^{-\beta}$ over $\mathbb R^m$.

(Addendum saved 06:45 PT.)
