Curated by Paata Ivanisvili

# Blind reconstruction A — target `analytic-upper-tail` (N095(a), upper tail beyond Bargmann–Fock)

Level 1 (hypotheses and claimed conclusions only). Started Mon Dec 21 2026, 03:57 PT.

## Reading record
(updated as I go; times Pacific)
- 03:57 `targets/ROLES.md` (role "Blind reconstructor", owner directive on constants, writing rule).
- 03:57 `targets/analytic-upper-tail/blind_statements_A.md` (my brief).
- 03:57 `problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex` (items (1)–(8) of "Our progress").
- Directory listing of `targets/analytic-upper-tail/` (file names only: `blind_statements_A.md`, `code_A`, `constructor_A.md`);
  I did not open `constructor_A.md` or anything in `code_A/`.
- 04:00 `paper/nodal-concentration-bf/main.tex` (items (1)–(4); all lemmas used below: `lem:wn`, `lem:NS`, `lem:morrey`,
  `lem:remainder`, `lem:hoeffding`, `lem:convex`, `lem:stab`, `cor:count`, `lem:fewbad`, `lem:sigma`, Theorem 1.1, §7.2).
- 04:05 `targets/nodal-concentration-bf/constructor_B.md` (version 2; §§1–12: (B1)–(B11), Lemma T, Proposition E, Lemma C,
  Proposition J, Lemmas H, H′, Theorem B, Theorem B′, Lemma S) and `targets/nodal-concentration-bf/AUDIT.md`.
  Not read: the other files of `targets/nodal-concentration-bf/` (allowed, but not needed).
- 04:16–04:22 re-reads while writing §§7–11 (same allowed files): `constructor_B.md` §§8–9 and the statements (B3), (B6)–(B8), Lemma T,
  Lemma C, Lemmas H, H′; `main.tex` statements of (W1)–(W3), `lem:morrey`, `lem:fewbad`, `lem:sigma`; `problem.tex` lines 100–113 and the
  credit paragraph (lines 226–242).
- External (published literature only, via public APIs; nothing stored in the repository): see §11.
- 04:26 a read-only `git status --short` (to confirm I changed only my two paths) listed names of files other agents created since I started,
  among them `targets/analytic-upper-tail/audit_hostile_A.md` and `code_audit_A/`; I saw names only and opened none of them.

Not read (forbidden): every other file in `targets/analytic-upper-tail/`, `targets/kostlan-upper-tail/`,
`targets/SEVENTH_PASS_CANDIDATES.md`, `targets/SIXTH_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of
these. No git command that writes was run.

## 0. Verdicts (provisional, 04:10 PT; final table in §13)
| claim | verdict | own proof |
|---|---|---|
| Y1 (upper tail at speed $R$, class 𝒜) | VALID | §7 (complex route); second proof §10 at $\mathfrak s=1$ |
| Y2 (components of diameter $\ge\delta$ at speed $R^2$, class 𝒜) | VALID | §8; second proof §10 at $\mathfrak s=1$ |
| Y3 (two-sided at speed $R$, class 𝒜) | VALID | §9 |
| Y4 (Gevrey $\mathfrak s\ge1$: speeds $R^{1/\mathfrak s}$, $R^{2/\mathfrak s}$) | VALID | §10 |
| Y5 (novelty) | see §11 | §11 |

## 1. What I use, and where the Bargmann–Fock-specific inputs enter
Notation as in the paper: $\Lambda(x,t)=x+[-\frac t2,\frac t2]^2$, $\Lambda^\circ(x,t)$ its interior, $N(u;A)$ = number of components of
$Z(u)$ contained in $A$, $\mathrm{Crit}_\mu$, $\chi_r$, $q_r=q\chi_r$, $k_r=q(1-\chi_r)$, $F_r=q_r*W$, $G_r=k_r*W$; $\mathcal E_h$ = set of closed
edges $[hk,h(k+e_i)]$ of the lattice $h\mathbb Z^2$; $\#(Z(F)\cap e)$ = number of zeros of $F$ on a segment $e$. Constants are not tracked.

**Verified statements used** (hypotheses checked in §2 for $q\in\mathcal A$ and in §10.1 for $q\in\mathcal G^{\mathfrak s}$):
- from the paper: Lemma `lem:wn` [P-wn]; Lemma `lem:NS` [P-NS] (needs (W1)–(W3)); Lemma `lem:morrey` [P-M]; Lemma `lem:remainder`
  [P-rem] (needs (W1)); Lemma `lem:hoeffding` [P-Hoe]; Lemma `lem:convex`; Lemma `lem:stab` [P-stab] and Corollary `cor:count`
  (deterministic); Lemma `lem:fewbad` [P-few] (any centred stationary Gaussian field with continuous paths); Lemma `lem:sigma` [P-σ]
  (needs (W2); for $H=\partial_iG_r$ also $|\partial_iq(x)|\le A(1+|x|)^{-\beta}$); Theorem 1.1 (lower tail; needs (W1)–(W3)).
- from constructor B (version 2, verified): (B6) Jensen, (B7) Bezout, (B8) Sard, (B11) measurability (uses only $C^2$ paths and that a.s.
  $0$ is a regular value), **Lemma T** (deterministic), **Lemma C** (deterministic), **Lemmas H, H′** (abstract), and the proofs of
  **Theorem B** (§8) and **Theorem B′** (§9).

**Audit of the BF-specific inputs in §§8–9 of constructor B.** I went through the proofs of Theorem B and Theorem B′ line by line.
Besides statements that hold for every $q$ with (W1)–(W3) (the stability lemma, Hoeffding over residue classes for the finite-range
field $F_r$, the law of large numbers of Nazarov–Sodin in (s2), [P-NS(b)] in (μ), [P-rem] in (r), measurability (B11)), they use
exactly three facts about the Bargmann–Fock field:
1. **Proposition E** (joint exponential moments of the zeros on lattice edges): in Change 1 (unit edges) and in Theorem B′(iii) (mesh $\delta/2$);
2. **Proposition J** (joint tails $\prod_cC_Je^{-c_J\sqrt{k_c}}$ for $N(F;\Lambda(c,s+4))$ over $D_0$-separated centres), in Change 3 through Lemma H;
3. [P-σ] for $H=\partial_iG_r$ in step (c), which needs $|\partial_iq(x)|\le A(1+|x|)^{-\beta}$.

The four BF-specific inputs named in the brief (entire continuation, Gaussian decay of correlations, rotation invariance, unit variances)
are used **only inside the proofs of Propositions E and J**. So:
**Y1 for $q$ ⇐ (W1)–(W3) + item 3 + Propositions E and J for $q$; Y2 for $q$ ⇐ (W1)–(W3) + item 3 + Proposition E for $q$.**
For $q\in\mathcal A$ these are Lemma 2.1, Proposition 5.1 and Proposition 6.1 below. The replacements:

| BF input | where it is used | replacement for $q\in\mathcal A$ |
|---|---|---|
| entire continuation $\Psi$ on $\mathbb C^2$ | Jensen on discs of radius 1 around unit edges (Prop. E); Cauchy estimates on polydiscs of radius $L$ around a box of side $L$ (Prop. J) | continuation only to the tube $T_\tau$ (Lemma 3.1). Jensen on discs of radius $h\le\tau/4$ around edges of mesh $h$; a unit edge is a union of $1/h$ such edges. Cauchy estimates on polydiscs of radius $h\le\tau/8$ around **sub-squares** of side $h$; Lemma T is applied sub-square by sub-square, and the components that cross the sub-grid are counted by the zeros on the sub-grid edges (Proposition 5.1 again) |
| correlations $e^{-\lvert x\rvert^2/2}$; $\lvert\mathbb E\Psi(z)\overline{\Psi(w)}\rvert\le e^{-\lvert a-c\rvert^2/2+\lvert b\rvert^2+\lvert d\rvert^2}$ | Schur row sums (Borell–TIS for weighted suprema); Gershgorin (densities at separated points) | $\lvert\mathbb E\Psi(z)\overline{\Psi(w)}\rvert,\lvert\mathbb E\Psi(z)\Psi(w)\rvert\le K_0(1+\lvert\operatorname{Re}z-\operatorname{Re}w\rvert)^{-\beta}$ uniformly in the tube (no growth in $\operatorname{Im}$); row sums are finite because $\beta>2$ (Lemma 4.1(i)); off-diagonal row sums over $D$-separated sets are $\le K\varepsilon(D)$ with $\varepsilon(D)\to0$ (Lemma 4.1(ii)), so Gershgorin works after a separation $D$ that depends on $q$ |
| rotation invariance | $m_h=\mathbb E(\Psi^*_e)^2$ the same for all edges $e$ | stationarity under real translations only: $\mathbb E(\Psi^*_e)^2$ depends only on the direction of $e$ (two values; take the larger) |
| unit variances, $(F,\nabla F)(x)\sim N(0,I_3)$ | densities $\le\pi^{-\lvert S\rvert/2}$, $\pi^{-3\lvert S\rvert/2}$ | $\Sigma_3=\operatorname{Cov}(F,\partial_1F,\partial_2F)(0)=\operatorname{diag}(\lVert q\rVert_2^2,\Sigma)$ is positive definite (Lemma 2.1(d)); block Gershgorin with $\lambda_3=\lambda_{\min}(\Sigma_3)$ (Lemma 4.1(iii)) gives densities $\le(\pi\lambda_3)^{-3\lvert S\rvert/2}$ and $\le(\pi\lVert q\rVert_2^2)^{-\lvert S\rvert/2}$ |

**How the finite-range approximation $F_r=(q\chi_r)*W$ is used when $q$ decays only like a power.** Exactly as in the verified proofs, and
only there: $F_r$ has range $4r$, so the truncated tile counts $\tilde X_j$ and the indicators $b_j$ (functions of $F_r|_{Q_j^{+2}}$) are
independent within residue classes mod $p=\lceil(4r+4)/s\rceil+2$, and Hoeffding applies. The remainder $G_r=((1-\chi_r)q)*W$ is **not**
of finite range and does not decay faster than $F$ itself when $q$ has a power tail; it enters only through (1) [P-rem]: on one fixed
square, $\mathbb E\sup|G_r|^4,\ \mathbb E\sup|\nabla G_r|^4\to0$ as $r\to\infty$, because $\lVert\partial^\alpha k_r\rVert_2\to0$ for
$|\alpha|\le2$ (dominated convergence; only $\partial^\alpha q\in L^2$ is needed), and (2) [P-few]+[P-σ]: the number of tiles where
$\sup|G_r|\ge\mu$ or $\sup|\partial_iG_r|\ge\mu/\sqrt2$ exceeds $\delta|J|$ with probability $\le e^{-c|J|}$; this is one Borell–TIS
inequality whose variance proxy is a row sum of $|K_{G_r}|\le2^{\beta+1}c_\beta A^2(1+|y|)^{-\beta}$ (uniformly in $r$), finite **because
$\beta>2$**. The joint estimates for $F$ itself (Propositions 5.1, 6.1) use no truncation and no independence: only Borell–TIS for
one weighted supremum (row sums, $\beta>2$) and Gershgorin at large separation (decay to $0$).

## 2. The class 𝒜
Fix $q\in\mathcal A$ with constants $\tau,A,\beta$, and put $\rho_0=\tau/4$, $c_\beta=\int_{\mathbb R^2}(1+|x|)^{-\beta}dx=\frac{2\pi}{(\beta-1)(\beta-2)}$,
$K_0=2^{\beta+1}c_\beta A^2$.

**Lemma 2.1.** (a) For $z_0=x_0+iy_0$ with $|y_0|\le\tau/2$ and every multi-index α,
$|\partial^\alpha q(z_0)|\le A_\alpha(1+|x_0|)^{-\beta}$ with $A_\alpha=\alpha!\,\rho_0^{-|\alpha|}A(1+\sqrt2\rho_0)^\beta$.
(b) $q\in C^\infty(\mathbb R^2)$, $\partial^\alpha q\in L^2$ for all α; hence (W1)–(W3) hold, and $|\nabla q(x)|\le A'(1+|x|)^{-\beta}$.
Moreover $\mathcal A=\mathcal G^1$ (with different constants): $q\in\mathcal A\Rightarrow|\partial^\alpha q(x)|\le A(1+\sqrt2\rho_0)^\beta\rho_0^{-|\alpha|}|\alpha|!(1+|x|)^{-\beta}$;
conversely, if $|\partial^\alpha q(x)|\le AB^{|\alpha|}|\alpha|!(1+|x|)^{-\beta}$ for all α, then $q$ extends holomorphically to $T_{1/(2B)}$ with
$|q(x+iy)|\le 3.5A(1+|x|)^{-\beta}$ there.
(c) For all multi-indices $\alpha,\alpha'$ and $x,y\in\mathbb R^2$: $|\operatorname{Cov}(\partial^\alpha F(x),\partial^{\alpha'}F(y))|\le A_\alpha A_{\alpha'}2^{\beta+1}c_\beta(1+|x-y|)^{-\beta}$,
and $|\operatorname{Cov}(F(x),F(y))|\le K_0(1+|x-y|)^{-\beta}$.
(d) $\Sigma_3:=\operatorname{Cov}((F,\partial_1F,\partial_2F)(0))=\operatorname{diag}(\lVert q\rVert_2^2,\Sigma)$, $\Sigma=(\langle\partial_iq,\partial_jq\rangle)$, is positive
definite; put $\lambda_3=\lambda_{\min}(\Sigma_3)>0$.

*Proof.* (a) The closed polydisc $P=\{z:|z_k-z_{0,k}|\le\rho_0\}$ consists of points $x+iy$ with $|y-y_0|\le\sqrt2\rho_0<\tau/2$, so $|y|<\tau$, and
$|x-x_0|\le\sqrt2\rho_0$. Cauchy's estimates give $|\partial^\alpha q(z_0)|\le\alpha!\rho_0^{-|\alpha|}\max_P|q|$, and
$\max_P|q|\le A\max_{|x-x_0|\le\sqrt2\rho_0}(1+|x|)^{-\beta}\le A(1+\sqrt2\rho_0)^\beta(1+|x_0|)^{-\beta}$ by $1+|x_0|\le(1+|x|)(1+|x-x_0|)$.
(b) $q$ is the restriction of a holomorphic function, hence $C^\infty$; $(1+|x|)^{-\beta}\in L^2$ as $\beta>1$. (W2) is the hypothesis at
$y=0$, (W3) is assumed. $\alpha!\le|\alpha|!$ gives the $\mathcal G^1$ bound. Conversely, for real $x$ and $y\in\mathbb R^2$, since
$\sum_{|\alpha|=n}\frac{n!}{\alpha!}|y^\alpha|=(|y_1|+|y_2|)^n$,
$\sum_\alpha|\partial^\alpha q(x)||y^\alpha|/\alpha!\le A(1+|x|)^{-\beta}\sum_n(B(|y_1|+|y_2|))^n$. For $|y|<1/(2B)$, $|y_1|+|y_2|\le\sqrt2|y|<1/(\sqrt2B)$,
so the sum is $\le A(1+|x|)^{-\beta}/(1-2^{-1/2})\le3.5A(1+|x|)^{-\beta}$. The same computation shows that the Taylor series of $q$ at any real
$x_0$ converges absolutely on the open polydisc of radius $1/(2B)$ around $x_0$ and (Taylor's formula with the $\mathcal G^1$ bounds) equals $q$
on its real points; two such local extensions agree on the (convex, hence connected) intersection of their polydiscs, which contains a
real open set. They define a holomorphic extension to the union of these polydiscs, which contains $T_{1/(2B)}$, and at $x+iy$ its value
is the Taylor series at $x$, bounded as above.
(c) By [P-wn] (applied to $\partial^\gamma q$ for all γ, so $F$ has a $C^\infty$ version and $\partial^\alpha F$ is a version of $(\partial^\alpha q)*W$),
$\operatorname{Cov}(\partial^\alpha F(x),\partial^{\alpha'}F(y))=\int\partial^\alpha q(x-w)\partial^{\alpha'}q(y-w)dw$, and
$\int(1+|u-w|)^{-\beta}(1+|w|)^{-\beta}dw\le2^{\beta+1}c_\beta(1+|u|)^{-\beta}$ (split at $|w|=|u|/2$, as in [P-σ]). For $F$ use (W2) directly.
(d) $\operatorname{Cov}(F(0),\partial_iF(0))=\int q\,\partial_iq=\frac12\int\partial_i(q^2)=0$ (Fubini; $q^2\to0$ at infinity along lines and
$\partial_i(q^2)=2q\partial_iq\in L^1$). $\Sigma$ is positive definite by [P-NS(b)], and $\lVert q\rVert_2>0$. $\square$

## 3. Complexification on the tube
**Lemma 3.1.** Let $q\in\mathcal A$. Almost surely $F$ extends to a holomorphic function $\Psi$ on $T_\tau$, with
$\Psi(z)=W(\operatorname{Re}k_z)+iW(\operatorname{Im}k_z)$ a.s. for each $z$, where $k_z=q(z-\cdot)\in L^2(\mathbb R^2;\mathbb C)$. For $z=a+ib$, $w=c+id\in T_\tau$,
$$|\mathbb E\Psi(z)\overline{\Psi(w)}|\le K_0(1+|a-c|)^{-\beta},\qquad|\mathbb E\Psi(z)\Psi(w)|\le K_0(1+|a-c|)^{-\beta}.$$
$\Psi(\cdot+x)$ has the law of $\Psi$ for real $x$, and $\mathbb E\max_K|\Psi|^2<\infty$ for every compact $K\subset T_\tau$. With
$X(z,\varphi)=\operatorname{Re}(e^{i\varphi}\Psi(z))$ we have $\sup_\varphi X(z,\varphi)=|\Psi(z)|$ and $|\operatorname{Cov}(X(z,\varphi),X(w,\psi))|\le K_0(1+|a-c|)^{-\beta}$.

*Proof.* This is (B1)–(B2) of constructor B with the tube in place of $\mathbb C^2$; I list the points that change. $|k_z(y)|=|q((a-y)+ib)|\le A(1+|a-y|)^{-\beta}$,
so $k_z\in L^2$. *Holomorphy of $z\mapsto k_z$ into $L^2_{\mathbb C}$:* for $z_0\in T_\tau$ take $r_0>0$ with the closed polydisc $P(z_0,2r_0)\subset T_\tau$.
For $\zeta\in P(z_0,2r_0)$, $|k_\zeta(y)|\le A(1+2\sqrt2r_0)^\beta(1+|a_0-y|)^{-\beta}=:g(y)\in L^2$, and $\zeta\mapsto k_\zeta(y)$ is continuous, so
$\zeta\mapsto k_\zeta$ is continuous into $L^2$ (dominated convergence). For $z\in\operatorname{int}P(z_0,2r_0)$ Cauchy's formula
$k_z=(2\pi i)^{-2}\oint_{\partial_0P(z_0,2r_0)}k_\zeta\,\frac{d\zeta_1d\zeta_2}{(\zeta_1-z_1)(\zeta_2-z_2)}$ holds pointwise in $y$, hence as a Bochner integral in
$L^2$; so $z\mapsto k_z$ is holomorphic there and $\lVert k_z-k_w\rVert_2\le C|z-w|$ on $P(z_0,r_0)$. Then $\mathbb E|\Psi_0(z)-\Psi_0(w)|^6\le15C^6|z-w|^6$
(Gaussian moments), Kolmogorov–Chentsov in $\mathbb R^4$ on each $P(z_0,r_0)$ and a countable cover give a continuous version $\Psi$ on $T_\tau$; the
Cauchy-integral identity holds a.s. on every rational polydisc with closure in $T_\tau$ (the complex-linear $W$ is an isometry and commutes with
Bochner integrals; Riemann sums converge in $L^2(\mathbb P)$ and, by continuity, a.s.), so $\Psi$ is holomorphic; on $\mathbb R^2$, $\Psi=F$
(both continuous, a.s. equal at each point). Covariances: $\mathbb E\Psi(z)\overline{\Psi(w)}=\int q(z-y)\overline{q(w-y)}dy$ and $\mathbb E\Psi(z)\Psi(w)=\int q(z-y)q(w-y)dy$;
both are bounded by $A^2\int(1+|a-y|)^{-\beta}(1+|c-y|)^{-\beta}dy\le K_0(1+|a-c|)^{-\beta}$. Translation: $k_{z+x}=k_z(\cdot-x)$ and white noise is
translation invariant. $\max_K|\Psi|=\sup X(z,\varphi)$ over a countable dense set of $(z,\varphi)\in K\times\mathbb R$, a.s. finite, so it has all
moments (Borell–TIS). The covariance of $X$: $\mathbb E[\operatorname{Re}U\operatorname{Re}V]=\frac12\operatorname{Re}(\mathbb EU\bar V+\mathbb EUV)$. $\square$

Remark: unlike BF, there is no factor $e^{|b|^2+|d|^2}$, but also no continuation beyond $|\operatorname{Im}z|<\tau$; this is why every
complex-analytic estimate below is made at a scale $h\le\tau/4$.

## 4. Separated sets: row sums and Gershgorin
Call $X\subset\mathbb R^2$ **$D$-separated** if $|x-x'|\ge D$ for distinct $x,x'\in X$.

**Lemma 4.1.** Let $D>0$ and $X$ be $D$-separated.
(i) For $r\ge0$ and $x\in\mathbb R^2$, $\#\{x'\in X:r\le|x'-x|<r+1\}\le4(1+D)(2r+1+D)/D^2$. Hence for every $a\ge0$
$$\sum_{x'\in X}(1+(|x-x'|-a)_+)^{-\beta}\le\Gamma(a,D):=\sum_{n\ge0}\frac{4(1+D)(2n+1+D)}{D^2}(1+(n-a)_+)^{-\beta}<\infty\qquad(\beta>2).$$
(ii) For $x\in X$: $\sum_{x'\in X\setminus\{x\}}(1+|x-x'|)^{-\beta}\le\varepsilon(D):=8D^{-\beta}\sum_{m\ge1}(2m+1)m^{-\beta}$, and $\varepsilon(D)\to0$ as $D\to\infty$.
(iii) (Block Gershgorin.) Let $p\in\{1,3\}$ and let $(Y_x)_{x\in X'}$, $X'\subset X$ finite, be centred jointly Gaussian vectors in $\mathbb R^p$ with
$\operatorname{Cov}(Y_x)=\Sigma_p$, $\lambda_{\min}(\Sigma_p)=\lambda_p>0$, and all entries of $\operatorname{Cov}(Y_x,Y_{x'})$ bounded by $K(1+|x-x'|)^{-\beta}$ for
$x\ne x'$. If $pK\varepsilon(D)\le\lambda_p/2$, then every sub-vector $(Y_x)_{x\in S}$ has a density bounded by $(\pi\lambda_p)^{-p|S|/2}$.

*Proof.* (i) The discs $B(x',D/2)$ are disjoint and lie in $\{(r-\frac D2)_+\le|y-x|<r+1+\frac D2\}$, of area $\le\pi(1+D)(2r+1+D)$ (direct
computation in the two cases $r\ge D/2$, $r<D/2$); divide by $\pi D^2/4$. Group $x'$ by $n=\lfloor|x-x'|\rfloor$; $\beta>2$ makes the series converge.
(ii) Shells $mD\le|x'-x|<(m+1)D$, $m\ge1$: the discs $B(x',D/2)$ lie in an annulus of area $2\pi D^2(2m+1)$, so there are at most $8(2m+1)$
points, each contributing $\le(mD)^{-\beta}$; $\beta>2$. (iii) Off-diagonal blocks have operator norm $\le pK(1+|x-x'|)^{-\beta}$. For a unit
vector $v=(v_x)$, $v^{\mathsf T}Cv\ge\lambda_p\sum|v_x|^2-\sum_{x\ne x'}\lVert C_{xx'}\rVert|v_x||v_{x'}|\ge\lambda_p-pK\varepsilon(D)\ge\lambda_p/2$ (Schur test for
the matrix $(\lVert C_{xx'}\rVert)$ and (ii)); the same holds for every principal sub-matrix, and a centred Gaussian density in $\mathbb R^n$ with
$\lambda_{\min}\ge\lambda_p/2$ is $\le(2\pi)^{-n/2}(\lambda_p/2)^{-n/2}$. $\square$

## 5. Proposition E for 𝒜: joint exponential moments of zeros on edges of mesh $h\le\tau/4$
**Proposition 5.1.** Let $q\in\mathcal A$ and $0<h\le\tau/4$. There are $\theta_h>0$, $C_h<\infty$ (depending on $q,h$) such that for every finite
$E\subset\mathcal E_h$
$$\mathbb E\exp\Big(\theta_h\sum_{e\in E}\#(Z(F)\cap e)\Big)\le C_h^{|E|}.$$
By Hölder the same holds for every $\theta\in(0,\theta_h]$.

*Proof* (constructor B's Proposition E, with the replacements of §1). Let $n=|E|$; for $e\in E$ let $c_e$ be its midpoint, $v_e\in\{e_1,e_2\}$ its
direction, $\varphi_e(\zeta)=\Psi(c_e+\zeta v_e)$, holomorphic on $\{|\operatorname{Im}\zeta|<\tau\}\supset\{|\zeta|\le h\}$ (Lemma 3.1), and $\Psi^*_e=\max_{|\zeta|\le h}|\varphi_e|$.
A.s. $F(c_e)\ne0$ for all $e$. The zeros of $F$ on $e$ are real zeros of $\varphi_e$ in $[-\frac h2,\frac h2]\subset\{|\zeta|\le\frac h2\}$, so Jensen (B6) with radius
$\rho=h$ gives $\#(Z(F)\cap e)\le\log_2(\Psi^*_e/|F(c_e)|)$ a.s. With $a=\theta/\log2$ and Cauchy–Schwarz,
$\mathbb Ee^{\theta\sum\#}\le(\mathbb E\prod_e(\Psi^*_e)^{2a})^{1/2}(\mathbb E\prod_e|F(c_e)|^{-2a})^{1/2}$.
*First factor.* $\prod_e(\Psi^*_e)^{2a}\le(\Phi^2/n)^{an}$, $\Phi=(\sum_e(\Psi_e^*)^2)^{1/2}=\sup\sum_e\beta_eX(c_e+\zeta_ev_e,\varphi_e)$ over rational $\beta\ge0$ with
$|\beta|\le1$, rational $|\zeta_e|\le h$ and $\varphi_e$: a countable centred Gaussian family. For $z=c_e+\zeta v_e$, $|\operatorname{Re}z-c_e|\le h$, so by Lemma 3.1
and the Schur test every member has variance $\le\sigma_h^2:=\sup_e\sum_{e'\in\mathcal E_h}K_0(1+(|c_e-c_{e'}|-2h)_+)^{-\beta}\le2K_0\Gamma(2h,h)$ (the
midpoints of horizontal, resp. vertical, edges form an $h$-separated set; Lemma 4.1(i)). By translation invariance, $\mathbb E(\Psi^*_e)^2$
takes only two values (one per direction); let $m_h^2$ be the larger (finite by Lemma 3.1). From here the computation is verbatim that of
constructor B: $\mathbb E\Phi\le\sqrt n\,m_h$, $Y=(\Phi-\mathbb E\Phi)_+$, $\Phi^2/n\le2m_h^2e^{Y^2/(nm_h^2)}$, Borell–TIS $\mathbb P\{Y>u\}\le e^{-u^2/(2\sigma_h^2)}$,
$\mathbb Ee^{\lambda Y^2}\le2$ for $\lambda\le1/(4\sigma_h^2)$; so for $a\le m_h^2/(4\sigma_h^2)$ the first expectation is $\le2(2m_h^2)^{an}\le A_h^n$.
*Second factor.* Let $D_*$ be such that $K_0\varepsilon(D_*)\le\lVert q\rVert_2^2/2$ (Lemma 4.1(ii)), $p=\lceil D_*/h\rceil$, and give the edge
$[hk,h(k+e_i)]$ the class $(k\bmod p,i)$: $P=2p^2$ classes, midpoints in one class are $hp\ge D_*$ apart. Hölder with $P$ factors reduces to
one class with points $x_1,\dots,x_l$. By Lemma 2.1(c) and Lemma 4.1(iii) ($p=1$, $\Sigma_1=\lVert q\rVert_2^2$, $K=K_0$), every sub-vector of
$(F(x_i))$ has density $\le(\pi\lVert q\rVert_2^2)^{-|S|/2}$, and with $b=2aP\le\frac12$, $|t|^{-b}\le1+|t|^{-b}\mathbf 1_{|t|<1}$ and expansion,
$\mathbb E\prod_{i\le l}|F(x_i)|^{-b}\le(1+4(\pi\lVert q\rVert_2^2)^{-1/2})^l$. So the second factor is $\le(1+4(\pi\lVert q\rVert_2^2)^{-1/2})^{n/2}$.
Take $\theta_h=\log2\cdot\min(m_h^2/(4\sigma_h^2),1/(4P))$. $\square$

**Corollary 5.2 (unit edges).** Let $n_1=\lceil4/\tau\rceil$ and $h_1=1/n_1\le\tau/4$. Every unit edge of $\mathbb Z^2$ is the union of $n_1$ edges of
$\mathcal E_{h_1}$, so for every finite set $E$ of unit edges, $\sum_{e\in E}\#(Z(F)\cap e)\le\sum_{e'\in E'}\#(Z(F)\cap e')$ with $E'\subset\mathcal E_{h_1}$,
$|E'|=n_1|E|$, and $\mathbb E\exp(\theta_{h_1}\sum_{e\in E}\#(Z(F)\cap e))\le C_{h_1}^{n_1|E|}$.

## 6. Proposition J for 𝒜: joint tails of the counts in separated boxes
**Proposition 6.1.** Let $q\in\mathcal A$ and $L\in\mathbb N$. There are $D_0,C_J<\infty$ and $c_J>0$ (depending on $q,L$) such that for every finite
set $\mathcal C$ of centres $c$ for which $\Lambda(c,L)$ has integer corners and $|c-c'|\ge D_0$ for distinct $c,c'\in\mathcal C$, and all integers
$k_c\ge1$,
$$\mathbb P\{N(F;\Lambda(c,L))\ge k_c\ \ \forall c\in\mathcal C\}\le\prod_{c\in\mathcal C}C_Je^{-c_J\sqrt{k_c}}.$$
(These are the only boxes needed: in Theorem B the boxes are $Q_j^{+2}=\Lambda(sj,s+4)$ with $s$ even, which have integer corners. The counts in
closed squares are random variables by (B11).)

*Proof.* Put $n_0=\lceil8/\tau\rceil$, $h=1/n_0\le\tau/8$. Each $\Lambda(c,L)$ is the union of $n_L:=(Ln_0)^2$ closed **sub-squares** $b$ of side $h$
(the cells of $h\mathbb Z^2$ inside it); let $c_b$ be their centres and $E_c\subset\mathcal E_h$ the set of the $2Ln_0(Ln_0+1)$ edges of $\mathcal E_h$ contained in
$\Lambda(c,L)$ (the sub-grid, including $\partial\Lambda(c,L)$).

*Step 0* (as in constructor B): it suffices to treat $k_c\ge k_0$, with $k_0$ chosen below.

*Step 1 (deterministic).* (D1) $N(F;\Lambda(c,L))\le\sum_bN(F;b)+\sum_{e\in E_c}\#(Z(F)\cap e)$. Indeed a component $\Gamma\subset\Lambda(c,L)$ either meets
an edge of $E_c$, and then contains a zero of $F$ on it (distinct components are disjoint), or lies in $\Lambda(c,L)\setminus\bigcup E_c$, the disjoint
union of the open cells, and being connected lies in one $\operatorname{int}b\subset b$. Let $d_c=\lceil\sqrt{k_c/(4n_L)}\rceil+1$, so
$2(d_c-2)^2<k_c/(2n_L)$ and $d_c\ge\sqrt{k_c/(4n_L)}+1$. If $N(F;\Lambda(c,L))\ge k_c$, then either
$\zeta_c:=\{\sum_{e\in E_c}\#(Z(F)\cap e)\ge k_c/2\}$ occurs, or some $b$ has $N(F;b)>k_c/(2n_L)>2(d_c-2)^2$. In the latter case Lemma T(ii)
($Q=b$, $P=T^{(b)}_{d_c}$ the Taylor polynomial of $F$ at $c_b$ of degree $\le d_c-1$, $m=d_c-1$; a.s. $0$ is a regular value by [P-NS(b)]) gives
a local extremum $x\in b$ with $0<|F(x)|\le2\sup_b|F-T^{(b)}_{d_c}|$. *Taylor bound:* the polydisc $D(c_b,h)=\{z:|z_k-c_{b,k}|\le h\}$ has
$|\operatorname{Im}z|\le\sqrt2h<\tau$, so it lies in $T_\tau$; Cauchy's estimates give $|\partial^\alpha F(c_b)|\le\alpha!\,\Psi^*_c\,h^{-|\alpha|}$ with
$\Psi^*_c:=\max_{K_c}|\Psi|$, $K_c:=\bigcup_bD(c_b,h)$ (compact in $T_\tau$), and since $|x_k-c_{b,k}|\le h/2$ on $b$, (B3) gives
$\sup_b|F-T^{(b)}_{d}|\le\Psi^*_c(d+2)2^{1-d}$. So $0<|F(x)|\le4(d_c+2)2^{-d_c}\Psi^*_c$.

*Step 2 (four events).* $t_c=2^{d_c/4}$, $K_c'=2^{d_c/8}$, $\eta_c=4(d_c+2)2^{-3d_c/4}$, $\delta_c=\eta_c/K_c'$;
$\alpha_c=\{\Psi^*_c>t_c\}$, $\kappa_c=\{\sup_{\Lambda(c,L+2)}\lVert D^2F\rVert_{\rm op}>K_c'\}$,
$\gamma_c=\{\exists y\in\delta_c\mathbb Z^2\cap\Lambda(c,L+2):|F(y)|\le2\eta_c,|\partial_1F(y)|\le\eta_c,|\partial_2F(y)|\le\eta_c\}$, and $\zeta_c$ as above. On
$\alpha_c^c$ the extremum of Step 1 has $|F(x)|\le\eta_c$; on $\kappa_c^c$, Lemma C (with $\delta_c\le1$ for $k_c\ge k_0$) gives $\gamma_c$. Hence a.s.
$\{N(F;\Lambda(c,L))\ge k_c\}\subset\alpha_c\cup\kappa_c\cup\gamma_c\cup\zeta_c$.

*Step 3 (joint bounds; $S\subset\mathcal C$).* Choose $D_0\ge\max(1,2\sqrt2(L+2))$ so large that $3K_1\varepsilon(D_0/2)\le\lambda_3/2$, where
$K_1=\max_{|\alpha|,|\alpha'|\le1}A_\alpha A_{\alpha'}2^{\beta+1}c_\beta$. Then the boxes are disjoint, and points $y_c\in\Lambda(c,L+2)$, $c\in S$, are $D_0/2$-separated.
(α) For $z\in K_c$, $|\operatorname{Re}z-c|\le\sqrt2(L/2+h)$, so for $z\in K_c$, $w\in K_{c'}$: $|\operatorname{Cov}(X(z,\varphi),X(w,\psi))|\le K_0(1+(|c-c'|-\sqrt2(L+2h))_+)^{-\beta}$
(Lemma 3.1). With weights $t_c/T$, $T=(\sum_St_c^2)^{1/2}$, the argument of constructor B's Proposition J(α) (Borell–TIS for one weighted supremum,
variance $\le\sigma_\alpha^2:=K_0\Gamma(\sqrt2(L+2h),1)$ by the Schur test and Lemma 4.1(i)) gives $\mathbb P(\bigcap_S\alpha_c)\le\prod_Se^{-t_c^2/(8\sigma_\alpha^2)}$ when
$t_c\ge2m_\alpha$, $m_\alpha:=\mathbb E\Psi^*_c$ (independent of $c$: the sets $K_c$ are integer translates of each other).
(κ) $\lVert D^2F\rVert_{\rm op}\le2\max_{|\alpha|=2}|\partial^\alpha F|$; by Lemma 2.1(c) the second derivatives have covariances
$\le K_2(1+|x-y|)^{-\beta}$, $K_2=\max_{|\alpha|=|\alpha'|=2}A_\alpha A_{\alpha'}2^{\beta+1}c_\beta$; the same argument with $\sigma_\kappa^2=K_2\Gamma(\sqrt2(L+2),1)$,
$m_\kappa=\mathbb E\sup_{\Lambda(c,L+2),|\alpha|=2}|\partial^\alpha F|$ gives $\mathbb P(\bigcap_S\kappa_c)\le\prod_Se^{-K_c'^2/(32\sigma_\kappa^2)}$ when $K_c'\ge4m_\kappa$.
(γ) Union over the choices $y_c\in\delta_c\mathbb Z^2\cap\Lambda(c,L+2)$ (at most $4(L+2)^2K_c'^2/\eta_c^2$ each). For a fixed choice the vectors
$(F,\partial_1F,\partial_2F)(y_c)$ satisfy Lemma 4.1(iii) with $p=3$, $\Sigma_3$, $K=K_1$, $D=D_0/2$, so the probability is
$\le\prod_S(\pi\lambda_3)^{-3/2}16\eta_c^3$. Hence $\mathbb P(\bigcap_S\gamma_c)\le\prod_Sg_c$, $g_c=64(\pi\lambda_3)^{-3/2}(L+2)^2K_c'^2\eta_c$.
(ζ) The sets $E_c$, $c\in S$, are disjoint subsets of $\mathcal E_h$, $h\le\tau/4$; Proposition 5.1 and Chebyshev give
$\mathbb P(\bigcap_S\zeta_c)\le e^{-\theta_h\sum_Sk_c/2}C_h^{\sum_S|E_c|}=\prod_Sz_c$, $z_c=C_h^{2Ln_0(Ln_0+1)}e^{-\theta_hk_c/2}$.

*Step 4.* Assigning to each $c$ one of the four events that occurs and using $\mathbb P(\bigcap_{i\le4}B_i)\le(\prod_i\mathbb P(B_i))^{1/4}$,
$$\mathbb P\Big\{\bigcap_c(\alpha_c\cup\kappa_c\cup\gamma_c\cup\zeta_c)\Big\}\le\prod_c\big(a_c^{1/4}+b_c^{1/4}+g_c^{1/4}+z_c^{1/4}\big),$$
with $a_c=e^{-2^{d_c/2}/(8\sigma_\alpha^2)}$, $b_c=e^{-2^{d_c/4}/(32\sigma_\kappa^2)}$, $g_c=C(L)(d_c+2)2^{-d_c/2}$, $z_c=C(L)e^{-\theta_hk_c/2}$. Since
$d_c\ge\sqrt{k_c/(4n_L)}+1$, each is $\le C(q,L)e^{-c(q,L)\sqrt{k_c}}$. Choose $k_0$ so that $t_c\ge2m_\alpha$, $K'_c\ge4m_\kappa$ and $\delta_c\le1$
whenever $k_c\ge k_0$. $\square$

*Remark 6.2.* Compared with BF, the exponent $c_J$ now depends on $L/\tau$ through $n_L$; this is harmless because $L=s+4$ is fixed before $M$
and $R$ in Theorem B. The sub-grid zeros cost $e^{-ck_c}$, better than needed.

## 7. Y1: the upper tail at speed $R$ for $q\in\mathcal A$ (§§7–10 saved by 04:15 PT)
**Theorem 7.1 (Y1).** Let $q\in\mathcal A$, $F=q*W$, $S$ a bounded open convex set containing $0$, $\nu$ the Nazarov–Sodin constant of $F$.
For every $\varepsilon>0$ there are $c>0$ and $C,R_0<\infty$ with
$$\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le C\exp\big(-c\sqrt{\operatorname{vol}S(R)}\big)=C\exp(-c\sqrt{\operatorname{vol}S}\,R)\qquad(R\ge R_0).$$

*Proof.* I run the proof of Theorem B of constructor B (§8, version 2; closed tiles $Q_j=\Lambda(sj,s)$, $Q_j^{+1}=\Lambda(sj,s+2)$,
$Q_j^{+2}=\Lambda(sj,s+4)$, $J^+=\{j:Q_j\cap S(R)\ne\varnothing\}$, $\eta=\varepsilon/16$, $s\in2\mathbb N$, $s\ge8$) and list every step with the reason it holds
for $q$. By Lemma 2.1(b), $q$ satisfies (W1)–(W3), so [P-wn], [P-NS], [P-rem], [P-stab], (B11) and Theorem 1.1 apply, and $F$ is $C^\infty$
with $0$ a.s. a regular value.

*Parameters* (in this order).
- (s1′) $s\ge8n_1\log C_{h_1}/(\theta_{h_1}\eta)$, with $n_1,h_1$ of Corollary 5.2 (replaces (s1), which used Proposition E at $h=1$).
- (s2) $\mathbb EN(F;\Lambda^\circ(0,s+5))\le(\nu+\eta)s^2$: possible by [P-NS(a)] and $(s+5)^2/s^2\to1$. Put $L=s+4\in\mathbb N$; take $D_0,C_J,c_J$ from
  Proposition 6.1 for this $L$, and $p_1=\lceil D_0/s\rceil$.
- (M) $M\in\mathbb N$, $M\ge\max(\eta s^2,M_0(C_J,c_J,\eta s^2,p_1^2))$ ($M_0$ of Lemma H); $\bar\delta:=\eta s^2/(3M)\in(0,1]$.
- (μ) $\mu\in(0,1]$ with $\mathbb P\{\mathrm{Crit}_{6\mu}(F;Q_0^{+2})\ne\varnothing\}\le\eta s^2/(4M)$ ([P-NS(b)]).
- (r) $r\ge1$ with $M\mathbb P\{\sup_{Q_0^{+2}}|G_r|\ge\mu\}\le\eta s^2$, $\mathbb P\{\sup_{Q_0^{+2}}|G_r|\ge3\mu\}+\mathbb P\{\sup_{Q_0^{+2}}|\nabla G_r|\ge3\mu\}\le\eta s^2/(4M)$ and
  $(\mathbb E\sup_{Q_0^{+2}}H^2)^{1/2}\le\mu\sqrt{\bar\delta}/(2\sqrt2)$ for $H\in\{G_r,\partial_1G_r,\partial_2G_r\}$ ([P-rem], which needs only (W1)); $p=\lceil(4r+4)/s\rceil+2$.
- (R) $R_0$ with $|J^+|\ge p_1^2/(\eta s^2)$ and $(\nu+7\eta)(\operatorname{vol}S(R)+\sqrt2sR\operatorname{per}S+2\pi s^2)\le(\nu+\varepsilon)\operatorname{vol}S(R)$ for $R\ge R_0$.

*Deterministic part (no change).* (8.0) $\operatorname{vol}S(R)\le|J^+|s^2\le\operatorname{vol}S(R)+\sqrt2sR\operatorname{per}S+2\pi s^2$ (Steiner). (8.0′) and (8.2) come from
[P-stab] applied with $u=F,g=-G_r$ and $u=F_r,g=G_r$ (thresholds $2\mu$, resp. $\mu$, $\ell=1$); [P-stab] is deterministic and needs
only $C^2$ functions. (8.1): $N_S(R;F)\le\sum_{j\in J^+}N(F;Q_j)+\sum_{e\in E_{\rm grid}}\#(Z(F)\cap e)$, $E_{\rm grid}$ = unit edges of $\mathbb Z^2$ in $\bigcup_{J^+}\partial Q_j$,
$|E_{\rm grid}|\le4s|J^+|$ (corners integer as $s$ is even). (8.2): $N(F;Q_j)\le\tilde X_j+(S_j-M)_++M\mathbf 1[\mathrm{Good}_j^c]$ with $S_j=N(F;Q_j^{+2})$,
$\tilde X_j=\min(N(F_r;Q_j^{+1}),M)\mathbf 1[\mathrm{Crit}_\mu(F_r;Q_j^{+2})=\varnothing]$.

*Change 1 (grid term).* By Corollary 5.2 and Chebyshev,
$\mathbb P\{\sum_{E_{\rm grid}}\#(Z\cap e)>\eta s^2|J^+|\}\le e^{-\theta_{h_1}\eta s^2|J^+|}C_{h_1}^{4sn_1|J^+|}\le e^{-\theta_{h_1}\eta s^2|J^+|/2}$ by (s1′).

*(a) Truncated counts (no change).* $\mathbb E\tilde X_j\le\mathbb EN(F;\Lambda(0,s+4))+M\mathbb P\{\sup_{Q_0^{+2}}|G_r|\ge\mu\}\le(\nu+2\eta)s^2$ by (8.0′),
stationarity, (s2), (r). $F_r$ has range $4r$ ([P-wn]: $\operatorname{supp}q\chi_r\subset\bar B(0,2r)$ for **any** $q$), so the $\tilde X_j$ in one residue
class mod $p$ are independent and [P-Hoe] gives $\mathbb P\{\sum\tilde X_j\ge|J^+|(\nu+3\eta)s^2\}\le e^{-2\eta^2s^4|J^+|/(p^2M^2)}$.

*Change 3 (truncation tails).* The boxes $Q_j^{+2}=\Lambda(sj,s+4)$ have integer corners; centres in one class mod $p_1$ are $\ge p_1s\ge D_0$
apart. Proposition 6.1 (with $L=s+4$) gives, for every class $J_a^+$ and $B\subset J^+_a$, $\mathbb P\{S_j\ge k_j\ \forall j\in B\}\le\prod_BC_Je^{-c_J\sqrt{k_j}}$,
and Lemma H (with $P=p_1^2$, $\eta s^2$ in place of η; admissible by (M), (R)) gives
$\mathbb P\{\sum_{J^+}(S_j-M)_+\ge\eta s^2|J^+|\}\le p_1^2\exp(-\frac{c_J}{8p_1}\sqrt{\eta s^2|J^+|})\le p_1^2\exp(-\frac{c_J\sqrt\eta}{8p_1}\sqrt{\operatorname{vol}S(R)})$.

*(c) Bad tiles (no change in the argument).* $\#\{j:\mathrm{Good}_j^c\}\le\sum b_j+D^+$; [P-Hoe] for the $b_j$ (functions of $F_r|_{Q_j^{+2}}$, mean $\le\eta s^2/(2M)$
by (μ), (r)); [P-few] for $H=G_r,\partial_1G_r,\partial_2G_r$ on the squares $Q_j^{+2}$ (side $s+4\in[s,s+4]$) with fraction $\bar\delta$ — its
variance constants are finite by [P-σ], whose hypotheses $|q|,|\partial_iq|\le A'(1+|x|)^{-\beta}$, $\beta>2$, hold by Lemma 2.1(b).

*Conclusion (no change).* Outside the seven exceptional events, $N_S(R;F)\le(\nu+7\eta)|J^+|s^2\le(\nu+\varepsilon)\operatorname{vol}S(R)$. Six of them have
probability $\le e^{-c_0|J^+|}\le e^{-c_0\operatorname{vol}S(R)/s^2}$ and the truncation one $\le p_1^2e^{-c'\sqrt{\operatorname{vol}S(R)}}$. $\square$

## 8. Y2: components of diameter $\ge\delta$ at speed $R^2$ for $q\in\mathcal A$
**Theorem 8.1 (Y2).** Let $q\in\mathcal A$, $\varepsilon>0$, $\delta\in(0,1]$. There are $c>0$, $R_0<\infty$ with
$$\mathbb P\{N^{\ge\delta}_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le7e^{-c\operatorname{vol}S(R)}\qquad(R\ge R_0)$$
(outer probability, as in constructor B: the event is contained in a union of seven measurable events whose probabilities are bounded).
Here ν is the constant of **all** components.

*Proof.* Constructor B's proof of Theorem B′ (§9) with $h:=h_\delta=1/\lceil\max(2/\delta,4/\tau)\rceil$, so $h\le\delta/2$, $h\le\tau/4$, $h\le\frac12$.
(i) (8.1) with $N^{\ge\delta}$: same proof. (ii) A connected set of diameter $\ge\delta\ge2h$ meets the lines $h\mathbb Z\times\mathbb R\cup\mathbb R\times h\mathbb Z$ (a connected
subset of the complement lies in one open cell, of diameter $\sqrt2h<2h$); so $N^{\ge\delta}(F;Q_j^{+2})\le S_j^{(\delta)}:=\sum_{e\in\mathcal E_h,\,e\cap Q_j^{+2}\ne\varnothing}\#(Z(F)\cap e)$,
and (9.1) $N^{\ge\delta}(F;Q_j)\le\tilde X_j+(S_j^{(\delta)}-M)_++M\mathbf 1[\mathrm{Good}_j^c]$ holds deterministically, as there.
(iii) Each edge of $\mathcal E_h$ meets $Q_j^{+2}$ for at most 4 indices $j$; with $n_h=\max_j\#\{e\in\mathcal E_h:e\cap\Lambda(sj,s+4)\ne\varnothing\}$,
$\theta'=\theta_h/4$ ($\theta_h,C_h$ from **Proposition 5.1**, admissible since $h\le\tau/4$), expansion of $\prod_j(1+e^{\theta'(S_j^{(\delta)}-M)})$ gives
$\mathbb Ee^{\theta'\sum_{J^+}(S^{(\delta)}_j-M)_+}\le(1+e^{-\theta'M}C_h^{n_h})^{|J^+|}$, and $M$ with $e^{-\theta'M}C_h^{n_h}\le\theta'\eta s^2/2$ (and $M\ge\eta s^2$)
gives $\mathbb P\{\sum_{J^+}(S_j^{(\delta)}-M)_+>\eta s^2|J^+|\}\le e^{-\theta'\eta s^2|J^+|/2}$.
Grid term: Corollary 5.2 as in Theorem 7.1. Steps (a), (c): as in Theorem 7.1. All seven exceptional probabilities are $\le e^{-c_0|J^+|}$. $\square$

## 9. Y3: two-sided concentration at speed $R$ for $q\in\mathcal A$
**Corollary 9.1 (Y3).** For $q\in\mathcal A$, $\varepsilon>0$: $\mathbb P\{|N_S(R;F)-\nu\operatorname{vol}S(R)|>\varepsilon\operatorname{vol}S(R)\}\le Ce^{-c\sqrt{\operatorname{vol}S(R)}}+2e^{-c\operatorname{vol}S(R)}\le C'e^{-c'R}$
for $R\ge R_0$. *Proof.* Theorem 7.1 for the upper deviation; the paper's Theorem 1.1 for the lower one, whose hypotheses (W1)–(W3) hold by
Lemma 2.1(b). $\square$

## 10. Y4: Gevrey kernels — a real-variable route
Here no complexification is used. The two analytic inputs of §§5–6 are replaced by real-variable ones: Jensen's formula on an edge by the
**interpolation (Rolle) bound** for a function with many zeros (Lemma 10.2), and Cauchy estimates on polydiscs by the **Gevrey norm** of $F$
on a box (Lemma 10.1) together with Taylor's formula on sub-squares whose side shrinks with the degree (Lemma 10.3). Since $\mathcal A=\mathcal G^1$
(Lemma 2.1(b)), the case $\mathfrak s=1$ is a **second proof of Y1 and Y2**, independent of §§3, 5, 6.

### 10.1 Setting
$q\in\mathcal G^{\mathfrak s}$, $\mathfrak s\ge1$: real, $C^\infty$, $q\not\equiv0$, $|\partial^\alpha q(x)|\le AB^{|\alpha|}(|\alpha|!)^{\mathfrak s}(1+|x|)^{-\beta}$, $\beta>2$; w.l.o.g. $B\ge1$.
Then (W1)–(W3) hold and $|\nabla q|\le AB(1+|x|)^{-\beta}$, so [P-wn], [P-NS], [P-rem], [P-σ] (also for $\partial_iG_r$), [P-few], Theorem 1.1 apply;
$F$ has a $C^\infty$ version with $\partial^\alpha F$ a version of $(\partial^\alpha q)*W$ (apply [P-wn] to every $\partial^\gamma q$; continuous versions of the same
process are indistinguishable), and Lemma 2.1(c), (d) hold with $A_\alpha:=AB^{|\alpha|}(|\alpha|!)^{\mathfrak s}$ (same proofs). So $\lambda_3>0$, $K_0$, $K_1$ are as before.

**Lemma 10.1 (Gevrey norm).** For compact $Q$ let $w_\alpha=(2B)^{|\alpha|}((|\alpha|+1)!)^{\mathfrak s}$ and $Z(Q)=\sup_\alpha\sup_{x\in Q}|\partial^\alpha F(x)|/w_\alpha$.
(a) For $\ell\ge1$ and every $c$: $\mathbb EZ(\Lambda(c,\ell))\le C_G(\ell):=4\lceil\ell\rceil^2(9C_M)^{1/4}Ac_{2\beta}^{1/2}B$, $c_{2\beta}=\int(1+|x|)^{-2\beta}dx$, $C_M$ of [P-M].
(b) $|\operatorname{Cov}(\partial^\alpha F(x)/w_\alpha,\partial^{\alpha'}F(y)/w_{\alpha'})|\le K_G(1+|x-y|)^{-\beta}$, $K_G=2^{\beta+1}c_\beta A^2$ (all $x,y$, including $x=y$).
(c) If $\mathcal C$ is $D$-separated ($D\ge1$), $S\subset\mathcal C$ and $t_c\ge2C_G(\ell)$, then $\mathbb P(\bigcap_{c\in S}\{Z(\Lambda(c,\ell))>t_c\})\le\prod_Se^{-t_c^2/(8\sigma_Z^2)}$,
$\sigma_Z^2=K_G\Gamma(\sqrt2\ell,1)$.

*Proof.* (b) Lemma 2.1(c) with these $A_\alpha$, and $w_\alpha w_{\alpha'}\ge2^{|\alpha|+|\alpha'|}A_\alpha A_{\alpha'}/A^2$. (a) $Z(Q)\le\sum_\alpha\sup_Q|\partial^\alpha F|/w_\alpha$.
Cover $Q$ by $\lceil\ell\rceil^2$ closed unit squares $U$; [P-M] with $\varphi=\partial^\alpha F$ and Fubini give
$\mathbb E\sup_U|\partial^\alpha F|^4\le C_M\sum_{\gamma\in\{0,e_1,e_2\}}3\lVert\partial^{\alpha+\gamma}q\rVert_2^4\le9C_MA^4c_{2\beta}^2B^{4(|\alpha|+1)}((|\alpha|+1)!)^{4\mathfrak s}$.
Hence $\mathbb E\sup_Q|\partial^\alpha F|/w_\alpha\le\lceil\ell\rceil^2(9C_M)^{1/4}Ac_{2\beta}^{1/2}B\,2^{-|\alpha|}$, and $\sum_\alpha2^{-|\alpha|}=\sum_n(n+1)2^{-n}=4$.
(c) $Z(\Lambda(c,\ell))$ is the supremum of the countable centred Gaussian family $\pm\partial^\alpha F(x)/w_\alpha$ ($x\in\Lambda(c,\ell)\cap\mathbb Q^2$, all α), finite a.s.
by (a). With $T=(\sum_St_c^2)^{1/2}$, $\Upsilon=\sum_S(t_c/T)Z(\Lambda(c,\ell))$ is again such a supremum; by (b), the Schur test and Lemma 4.1(i)
($|x_c-x_{c'}|\ge|c-c'|-\sqrt2\ell$) its members have variance $\le\sigma_Z^2$; $\mathbb E\Upsilon\le T/2$, and $\Upsilon>T$ on the event. Borell–TIS. $\square$

### 10.2 Two deterministic lemmas
(In §10, $e=2.718\ldots$ in expressions such as $2eB\lambda$ and $e^{-k}$; segments are called $I$ in Lemma 10.2.)
**Lemma 10.2 (many zeros on a segment force a small value).** Let $I\subset Q$ be a closed axis-parallel segment of length $\lambda_I\le\lambda$, and
suppose $Z(Q)\le t$. If $F$ has at least $N\ge2eB\lambda+1$ zeros on $I$, put $k=\lfloor(N/(2eB\lambda+1))^{1/\mathfrak s}\rfloor\ge1$ and
$m=\lceil2eB\lambda k^{\mathfrak s-1}\rceil$. Then one of the $m$ closed pieces of $I$ of length $\lambda_I/m$ has a midpoint $x$ with
$|F(x)|\le t(k+1)^{\mathfrak s}e^{-k}$.

*Proof.* With $a$ an endpoint of $I$ and $e_i$ its direction, $f(\xi)=F(a+\xi e_i)$ satisfies $|f^{(n)}|\le t(2B)^n((n+1)!)^{\mathfrak s}$ on $[0,\lambda_I]$ ($f^{(n)}=\partial_i^nF$, one multi-index). As
$mk\le(2eB\lambda k^{\mathfrak s-1}+1)k\le(2eB\lambda+1)k^{\mathfrak s}\le N$, some piece $I'$ contains $\ge\lceil N/m\rceil\ge k$ distinct zeros $x_1<\dots<x_k$. For
$x\in I'$ (not a zero) the interpolation error formula for the interpolant $0$ of $f$ at $x_1,\dots,x_k$ gives $f(x)=\frac{f^{(k)}(\xi)}{k!}\prod_j(x-x_j)$,
$\xi\in I'$, so $|f(x)|\le(\lambda/m)^k\,t(2B)^k((k+1)!)^{\mathfrak s}/k!=t(k+1)^{\mathfrak s}(k!)^{\mathfrak s-1}(2B\lambda/m)^k\le t(k+1)^{\mathfrak s}(2B\lambda k^{\mathfrak s-1}/m)^k\le t(k+1)^{\mathfrak s}e^{-k}$. $\square$

**Lemma 10.3 (Taylor on a small square).** Let $b\subset Q$ be a closed square of side $h'$ with centre $c_b$, $Z(Q)\le t$, $d\ge1$, and $T_d^{(b)}$
the Taylor polynomial of $F$ at $c_b$ of degree $\le d-1$. Then $\sup_b|F-T^{(b)}_d|\le t(d+1)^{\mathfrak s}(2Bh'd^{\mathfrak s-1})^d$; if $h'\le1/(2eBd^{\mathfrak s-1})$
this is $\le t(d+1)^{\mathfrak s}e^{-d}$.

*Proof.* For $x=c_b+v\in b$: $F(x)-T_d^{(b)}(x)=\sum_{|\alpha|=d}\frac d{\alpha!}v^\alpha\int_0^1(1-\theta)^{d-1}\partial^\alpha F(c_b+\theta v)d\theta$, so
$|F(x)-T^{(b)}_d(x)|\le t\,w_{(d)}\sum_{|\alpha|=d}|v^\alpha|/\alpha!=t(2B)^d((d+1)!)^{\mathfrak s}(|v_1|+|v_2|)^d/d!$ with $|v_1|+|v_2|\le h'$; and
$((d+1)!)^{\mathfrak s}/d!=(d+1)^{\mathfrak s}(d!)^{\mathfrak s-1}\le(d+1)^{\mathfrak s}d^{(\mathfrak s-1)d}$. $\square$

### 10.3 Joint tails
**Proposition 10.4 (zeros on segments).** Let $\lambda>0$, $\ell\ge1$, $n_*\in\mathbb N$. There are $D_G,C_E<\infty$, $c_E>0$ such that: if $\mathcal C$ is
$D_G$-separated and, for $c\in\mathcal C$, $E_c$ is a set of at most $n_*$ closed axis-parallel segments of length $\le\lambda$ contained in $\Lambda(c,\ell)$,
then for all integers $k_c\ge1$: $\mathbb P\{\sum_{e\in E_c}\#(Z(F)\cap e)\ge k_c\ \forall c\in\mathcal C\}\le\prod_cC_Ee^{-c_Ek_c^{1/\mathfrak s}}$.

*Proof.* Take $D_G\ge\max(1,2\sqrt2\ell)$ with $K_0\varepsilon(D_G/2)\le\lVert q\rVert_2^2/2$. Reduce to $k_c\ge k_0$ (Step 0). Some $e\in E_c$ has
$\ge N_c=\lceil k_c/n_*\rceil$ zeros; let $k'_c,m_c$ be the $k,m$ of Lemma 10.2 for $N=N_c$ and put $t_c=e^{k'_c/2}$. Then
$\alpha_c=\{Z(\Lambda(c,\ell))>t_c\}$ or $\gamma_c=\{$one of the $\le n_*m_c$ piece midpoints $x$ of the segments of $E_c$ has $|F(x)|\le\varepsilon_c\}$,
$\varepsilon_c=(k_c'+1)^{\mathfrak s}e^{-k'_c/2}$. Joint: Lemma 10.1(c) gives $\mathbb P(\bigcap_S\alpha_c)\le\prod_Se^{-e^{k'_c}/(8\sigma_Z^2)}$ (for $k_0$ large,
$t_c\ge2C_G(\ell)$); a union over the choices of one candidate point per $c$ (they are $D_G/2$-separated) and Lemma 4.1(iii) with $p=1$ give
$\mathbb P(\bigcap_S\gamma_c)\le\prod_Sn_*m_c\cdot2\varepsilon_c(\pi\lVert q\rVert_2^2)^{-1/2}$. The two-type min trick gives $\prod_c(a_c^{1/2}+g_c^{1/2})$, and since
$k'_c\ge(k_c/(n_*(2eB\lambda+1)))^{1/\mathfrak s}-1$, $m_c\le2eB\lambda k_c'^{\mathfrak s-1}+1$, each factor is $\le Ce^{-ck_c^{1/\mathfrak s}}$. $\square$

**Proposition 10.5 (counts in separated boxes).** Let $L\in\mathbb N$. There are $D_0,C_J<\infty$, $c_J>0$ such that for every finite $D_0$-separated set
$\mathcal C$ of centres of integer-cornered boxes $\Lambda(c,L)$ and all integers $k_c\ge1$:
$\mathbb P\{N(F;\Lambda(c,L))\ge k_c\ \forall c\}\le\prod_cC_J\exp(-c_Jk_c^{1/(2\mathfrak s)})$.

*Proof.* $D_0\ge\max(1,2\sqrt2(L+2))$ with $3K_1\varepsilon(D_0/2)\le\lambda_3/2$ and $K_0\varepsilon(D_0/2)\le\lVert q\rVert_2^2/2$; reduce to $k_c\ge k_0$. Let
$d_c=\max\{d\ge2:2L^2(2eB+1)^2d^{2\mathfrak s}<k_c/2\}$, $n_c=\lceil2eBd_c^{\mathfrak s-1}\rceil$, $h_c=1/n_c$; so $d_c+1\ge(k_c/(4L^2(2eB+1)^2))^{1/(2\mathfrak s)}$.
The cells $b$ of $h_c\mathbb Z^2$ in $\Lambda(c,L)$ number $n_L(c)=(Ln_c)^2\le L^2(2eB+1)^2d_c^{2(\mathfrak s-1)}$; the sub-grid consists of $2(Ln_c+1)$ segments
("lines") of length $L$. As in (D1) of Proposition 6.1, $N(F;\Lambda(c,L))\le\sum_bN(F;b)+\sum_{\rm lines}\#(Z(F)\cap{\rm line})$. If $N(F;\Lambda(c,L))\ge k_c$:
- either some line has $\ge N_c:=\lceil k_c/(4(Ln_c+1))\rceil$ zeros. Since $Ln_c+1\le2L(2eB+1)d_c^{\mathfrak s-1}$, $N_c\ge c(L,B)k_c^{(\mathfrak s+1)/(2\mathfrak s)}$; Lemma 10.2
  ($\lambda=L$; $k'_c,m'_c$ its $k,m$; $t'_c=e^{k_c'/2}$) gives $\{Z(\Lambda(c,L))>t'_c\}$ or $\gamma'_c=\{$one of $\le2(Ln_c+1)m'_c$ piece midpoints has
  $|F|\le\varepsilon'_c=(k_c'+1)^{\mathfrak s}e^{-k'_c/2}\}$; here $k'_c\ge c'k_c^{(\mathfrak s+1)/(2\mathfrak s^2)}-1\ge c''k_c^{1/(2\mathfrak s)}$ because $(\mathfrak s+1)/(2\mathfrak s^2)\ge1/(2\mathfrak s)$;
- or $\sum_bN(F;b)>k_c/2>n_L(c)\cdot2(d_c-2)^2$, so some $b$ has $N(F;b)>2(d_c-2)^2$, and Lemma T(ii) with Lemma 10.3 ($h_c\le1/(2eBd_c^{\mathfrak s-1})$)
  gives a local extremum $x\in\Lambda(c,L)$ with $0<|F(x)|\le2Z(\Lambda(c,L+2))(d_c+1)^{\mathfrak s}e^{-d_c}$. With $t_c=e^{d_c/4}$: on $\{Z(\Lambda(c,L+2))\le t_c\}$,
  $|F(x)|\le\eta_c:=2(d_c+1)^{\mathfrak s}e^{-3d_c/4}$ and $\sup_{\Lambda(c,L+2)}\lVert D^2F\rVert_{\rm op}\le2t_c(2B)^26^{\mathfrak s}=:K_c$ (**the Gevrey norm also bounds
  the Hessian**, so no separate κ-event is needed); Lemma C with $\delta_c=\eta_c/K_c\le1$ gives
  $\gamma_c=\{\exists y\in\delta_c\mathbb Z^2\cap\Lambda(c,L+2):|F(y)|\le2\eta_c,|\partial_iF(y)|\le\eta_c\}$.

So $\{N(F;\Lambda(c,L))\ge k_c\}\subset\alpha''_c\cup\gamma_c\cup\gamma'_c$ with $\alpha''_c=\{Z(\Lambda(c,L+2))>\min(t_c,t'_c)\}$. Joint bounds: Lemma 10.1(c)
($\ell=L+2$) for $\alpha''$; for γ as in Proposition 6.1(γ) (Lemma 4.1(iii), $p=3$): $\prod_S64(\pi\lambda_3)^{-3/2}(L+2)^2K_c^2\eta_c=\prod_SC(L)(d_c+1)^{\mathfrak s}e^{-d_c/4}$;
for γ′ (one candidate per $c$, $p=1$): $\prod_S2(Ln_c+1)m'_c\cdot2\varepsilon'_c(\pi\lVert q\rVert_2^2)^{-1/2}$. The three-type min trick gives a product of factors each
$\le C\exp(-ck_c^{1/(2\mathfrak s)})$ (all prefactors are polynomial in $k_c$). $\square$

### 10.4 Summing stretched-exponential joint tails
**Lemma 10.6 (Lemma H for exponent $a$).** Let $a\in(0,1]$, $(S_j)_{j\in J}$ $\mathbb Z_{\ge0}$-valued, $J=\bigsqcup_{i=1}^PJ_i$, and suppose that for every $i$,
every $B\subset J_i$ and all integers $k_j\ge1$: $\mathbb P\{S_j\ge k_j\ \forall j\in B\}\le\prod_BCe^{-ck_j^a}$. Let $\eta>0$. There is $M_0(C,c,a,\eta,P)$,
non-increasing in η, such that for integers $M\ge M_0$ and $|J|\ge P/\eta$:
$\mathbb P\{\sum_J(S_j-M)_+\ge\eta|J|\}\le P\exp(-\frac c{32}(\eta|J|/P)^a)$.

*Proof* (constructor B's Lemma H with $\sqrt{\cdot}$ replaced by $(\cdot)^a$). $x=\eta|J|/P\ge1$; for some $i$, $\sum_{J_i}\min(Y_j,x)\ge x$, $Y_j=(S_j-M)_+$.
$\theta=c/(16x^{1-a})$, $w_k=e^{\theta\min(k,x)}-e^{\theta\min(k-1,x)}$: $w_k=0$ for $k>x+1$ and $w_k\le\theta e^{\theta k}\le\theta e^{ck^a/8}$ for $k\le x+1\le2x$
(as $\theta k=\frac c{16}k^a(k/x)^{1-a}$). Expanding $\prod_{J_i}(1+\sum_kw_k\mathbf 1\{Y_j\ge k\})$ and using the hypothesis,
$\mathbb E\prod_{J_i}e^{\theta\min(Y_j,x)}\le(1+\beta_M)^{|J_i|}$, $\beta_M=\sum_kw_kCe^{-c(M+k)^a}\le\theta A_M$, $A_M=Ce^{-cM^a/2}\sum_{k\ge1}e^{-3ck^a/8}$ (using
$(M+k)^a\ge(M^a+k^a)/2$). With $A_{M_0}\le\eta/(2P)$, Chebyshev gives $\le e^{-\theta x+\theta A_M|J|}\le e^{-\theta x/2}=e^{-cx^a/32}$; union over $i$. $\square$

### 10.5 The theorem
**Theorem 10.7 (Y4).** Let $q\in\mathcal G^{\mathfrak s}$, $\mathfrak s\ge1$, $\varepsilon>0$, $\delta\in(0,1]$. There are $c>0$, $C,R_0<\infty$ with, for $R\ge R_0$,
$$\text{(a) }\ \mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le C\exp\big(-c(\operatorname{vol}S(R))^{1/(2\mathfrak s)}\big)=C\exp(-c'R^{1/\mathfrak s}),$$
$$\text{(b) }\ \mathbb P\{N^{\ge\delta}_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le C\exp\big(-c(\operatorname{vol}S(R))^{1/\mathfrak s}\big)=C\exp(-c'R^{2/\mathfrak s})\quad\text{(outer probability)}.$$
In particular, for every real compactly supported $q\not\equiv0$ with $|\partial^\alpha q|\le AB^{|\alpha|}(|\alpha|!)^{\mathfrak s}$ for some $\mathfrak s>1$ (it lies in $\mathcal G^{\mathfrak s}$
with every β, since $\operatorname{supp}q$ is bounded), the finite-range field $q*W$ has the upper tail (a) at the stretched-exponential speed $R^{1/\mathfrak s}$.

*Proof of (a).* The proof of Theorem 7.1, with these changes.
- *Grid term* (replaces Change 1, since exponential moments of edge zeros are not available for $\mathfrak s>1$). Let $X_e=\#(Z(F)\cap e)$ for
  $e\in E_{\rm grid}$ and $M_E=\lfloor\eta s/8\rfloor$. As $2s|J^+|\le|E_{\rm grid}|\le4s|J^+|$ (each tile has $4s$ boundary unit edges, each shared by $\le2$ tiles),
  $\sum_{E_{\rm grid}}X_e\le\eta s^2|J^+|/2+\sum(X_e-M_E)_+$, and $\{\sum(X_e-M_E)_+\ge\eta s^2|J^+|/2\}\subset\{\sum(X_e-M_E)_+\ge\eta_E|E_{\rm grid}|\}$ with $\eta_E=\eta s/8$.
  Proposition 10.4 (clusters $\{e\}$, $n_*=1$, $\lambda=\ell=1$; classes (midpoint mod $p_E$, direction), $p_E=\lceil D_G\rceil$, $P_E=2p_E^2$) and Lemma 10.6
  ($a=1/\mathfrak s$; parameter condition (s3), which replaces (s1′): $s$ so large that $\lfloor\eta s/8\rfloor\ge M_0(C_E,c_E,1/\mathfrak s,\eta s/8,P_E)$, possible as $M_0$ is non-increasing in
  its η-argument) give probability $\le P_E\exp(-\frac{c_E}{32}(\eta s^2|J^+|/(4P_E))^{1/\mathfrak s})$.
- *Truncation tails* (Change 3): Proposition 10.5 with $L=s+4$, classes mod $p_1=\lceil D_0/s\rceil$, Lemma 10.6 with $a=1/(2\mathfrak s)$ and (M):
  $M\ge\max(\eta s^2,M_0(C_J,c_J,1/(2\mathfrak s),\eta s^2,p_1^2))$: probability $\le p_1^2\exp(-\frac{c_J}{32}(\eta s^2|J^+|/p_1^2)^{1/(2\mathfrak s)})$.
- Steps (a), (c), the deterministic part and the conclusion: unchanged ([P-σ] for $\partial_iG_r$ holds as $|\partial_iq|\le AB(1+|x|)^{-\beta}$).
- (R) additionally requires $2s|J^+|\ge P_E/\eta_E$ (so $|E_{\rm grid}|\ge P_E/\eta_E$, as Lemma 10.6 needs); true for large $R$.
The slowest of the seven exceptional probabilities is the truncation one, of order $\exp(-c|J^+|^{1/(2\mathfrak s)})$, and $|J^+|\asymp R^2$. $\square$

*Proof of (b).* The proof of Theorem 8.1 with $h=1/\lceil2/\delta\rceil$ (no tube constraint now), the grid term as in (a), and (iii) replaced by:
$S_j^{(\delta)}=\sum_{e\in E_j}\#(Z(F)\cap e)$, $E_j=\{e\in\mathcal E_h:e\cap Q_j^{+2}\ne\varnothing\}\subset\Lambda(sj,s+5)$, $|E_j|\le n_h$; Proposition 10.4 ($\lambda=h$,
$\ell=s+5$, $n_*=n_h$, classes mod $p_2=\lceil D_G/s\rceil$) and Lemma 10.6 ($a=1/\mathfrak s$, $P=p_2^2$, $\eta s^2$ in place of η;
$M\ge\max(\eta s^2,M_0)$; (R) with $|J^+|\ge p_2^2/(\eta s^2)$) give
$\mathbb P\{\sum(S_j^{(\delta)}-M)_+\ge\eta s^2|J^+|\}\le p_2^2\exp(-\frac c{32}(\eta s^2|J^+|/p_2^2)^{1/\mathfrak s})$. (9.1) is deterministic. $\square$

*Remarks.* (1) For $\mathfrak s=1$, Lemma 10.6 with $a=1$ and $a=\frac12$ gives exactly speeds $R^2$ and $R$, so Theorem 10.7 with $\mathcal A=\mathcal G^1$ re-proves Y1 and
Y2 without complex analysis. (2) Where the exponents come from: a box count $k$ forces, via Bezout on sub-squares, a polynomial approximation of
degree $d$ with $(\#\text{sub-squares})\cdot d^2\asymp d^{2(\mathfrak s-1)}d^2\gtrsim k$, i.e. $d\asymp k^{1/(2\mathfrak s)}$, and an extremum with value $\le e^{-d}$;
an edge with $N$ zeros forces a value $\le e^{-cN^{1/\mathfrak s}}$. Summing $|J|\asymp R^2$ such tails costs $e^{-c|J|^{a}}$. No optimality is claimed.
(3) Existence of compactly supported Gevrey kernels for $\mathfrak s>1$ (not needed for the proof): Hörmander, ALPDO I, Theorem 1.3.5, with
$a_j\propto(j+1)^{-\mathfrak s}$ (summable iff $\mathfrak s>1$), gives $u\in C_0^\infty(\mathbb R)$, $u\ge0$, $\int u=1$, $|u^{(k)}|\le C^{k+1}((k+1)!)^{\mathfrak s}$; then
$q(x)=u(x_1)u(x_2)$ is in $\mathcal G^{\mathfrak s}$ ($\alpha_1!\alpha_2!\le|\alpha|!$, $(k+1)!\le2^kk!$). I did not re-derive that theorem.

## 11. Y5: novelty (literature check, 04:21 PT)
**Searches** (scripts and raw output in `/tmp/blindA_aut/`, outside the repository). 38 queries to the arXiv API (abstract and title fields,
newest first, up to 60 hits each), e.g. "nodal"+"concentration"+"Gaussian", "nodal"+"upper tail", "nodal"+"large deviations",
"Nazarov-Sodin constant", "component count"+"Gaussian", "number of nodal domains"+"concentration"/"exponential", "Bargmann-Fock"+"concentration",
"overcrowding"+"Gaussian", "zeros"+"stationary Gaussian"+"overcrowding"/"concentration", "Gevrey"+"Gaussian"+"zeros", "white noise"+"nodal",
"finite range"+"nodal", "smooth Gaussian fields"+"concentration", "Betti numbers"+"Gaussian"+"concentration", "excursion"+"Gaussian"+"large
deviation", "random plane wave"+"concentration", ti:"nodal"+ti:"concentration"/"deviations". Citing works (from a public citation index) of Lakshmi Priya,
arXiv:2012.10302 (7 citing works) and of McAuley, arXiv:2601.04002 (2 citing works); a second citation index refused the lookup (rate limit),
and the citing works of arXiv:2303.14808 could not be retrieved. Abstracts read: arXiv:2303.14808, arXiv:1709.06760.

**Findings.**
- Upper tails for the nodal component count at any exponential or stretched-exponential speed are known only for eigenfunction ensembles
  (Nazarov–Sodin 2009; Rozenshein; Lakshmi Priya, arXiv:2012.10302, Theorems 1.6, 1.8 — speed $R$, sharp, for the monochromatic wave). Those
  fields have spectral measure on a circle; they are not of the form $q*W$ with $q\in L^2$, and none of Y1–Y4 is a special case.
- For general smooth planar fields, McAuley (arXiv:2601.04002, Cor. 2.5) gives super-polynomial two-sided bounds; the two works citing it
  (arXiv:2610.37240, 2610.04452) are central limit theorems. The works citing arXiv:2012.10302 are CLTs and covariance formulas
  (Beliaev–McAuley–Muirhead), McAuley's paper, and the one-dimensional overcrowding papers below. None gives a stretched-exponential upper tail
  for a planar non-eigenfunction field.
- One dimension: Basu–Dembo–Feldheim–Zeitouni (arXiv:1709.06760) prove exponential concentration (speed $T$) for the **number of zeros** of
  stationary processes whose spectral measure has compact support or **finite exponential moments** — the one-dimensional counterpart of the
  tube condition of $\mathcal A$ (for $q\in\mathcal A$, $|\hat q|^2$ decays exponentially). Feldheim–Feldheim–Lakshmi Priya (arXiv:2303.14808) study
  zero overcrowding for compactly supported spectral measures. These concern zeros of processes, not nodal components in the plane. The joint
  bound for zeros on segments (Proposition 5.1) is the planar version of the mechanism of Basu–Dembo–Feldheim–Zeitouni, as the problem sheet
  already records for the Bargmann–Fock case.
- Kostlan rarefaction (Gayet–Welschinger; Diatta–Lerario; Ancona) concerns counts of the order of the maximal count, not $(\nu+\varepsilon)\operatorname{vol}$.
- Gevrey classes: no hit relates Gevrey kernels to nodal statistics.

**Verdict for Y5: NEW AS FAR AS WE CAN TELL**, for Y1, Y2, Y4 and for Y3 (which, where both apply, improves McAuley's super-polynomial
two-sided bound to speed $R$ for the component count on convex $S\ni0$; I did not check how much of $\mathcal A$ his hypotheses cover). Limits of the check: keyword search of arXiv abstracts and citation lists only, no full-text
search, no review-database search. Within the repository, the Bargmann–Fock cases are items (5), (6) of the problem sheet; Y1–Y4 extend them.

## 12. Weakest points
1. **Transplanted proofs.** §§7–8 rerun the verified proofs of constructor B's Theorems B and B′, and use the paper's lemmas as stated. I
   re-read those proofs and checked that the Bargmann–Fock field enters only through Propositions E and J and [P-σ] for $\partial_iG_r$ (§1), but I did
   not re-derive Lemma T, Lemma C, the stability lemma, Hoeffding over residue classes, or (B11) measurability. If one of these were wrong, Y1–Y2
   would fall with the BF results.
2. **Lemma 3.1 (holomorphic version on the tube)** is the only place where a.s. holomorphy is constructed; the argument (continuity in $L^2$,
   Cauchy integral as a Bochner integral, Kolmogorov–Chentsov on a countable cover) is standard but written briefly. The Gevrey route (§10)
   does not use it, so Y1–Y2 have a second proof that avoids it (at $\mathfrak s=1$).
3. **Proposition 6.1** (joint box tails for 𝒜) is the heart of Y1: it replaces BF's Cauchy estimate on one polydisc of radius $L$ by estimates on
   $n_L=(Ln_0)^2$ polydiscs of radius $h\le\tau/8$ and adds the sub-grid event ζ. The bookkeeping (four-type min trick, separation $D_0/2$ of
   candidate points, Gershgorin with $\lambda_3$) is mine and has not been checked by anyone else.
4. **Lemma 10.6** (Lemma H with exponent $a$) and the grid term of Theorem 10.7(a) (truncation $(X_e-M_E)_+$ with $M_E\asymp s$, needed because
   exponential moments of edge zeros fail for $\mathfrak s>1$) are new arguments of mine.
5. **Outer probability** for $N^{\ge\delta}$ (Y2, Y4(b)): as in constructor B, measurability of $N^{\ge\delta}$ is not proved; the event is contained in a
   union of seven measurable events.
6. **Literature (Y5):** keyword-based; a result phrased in other terms (e.g. "Betti numbers of excursion sets", "level-set topology") could be missed.
7. I could not compare my proof with the written one (`constructor_A.md` is forbidden to me); that comparison is left to the coordinator.

## 13. Final verdicts (level-1 reconstruction)
| claim | verdict | mechanism |
|---|---|---|
| Y1 | **VALID** | Theorem 7.1: constructor B's Theorem B with Proposition E replaced by Proposition 5.1 (Jensen on discs of radius $h\le\tau/4$ inside the tube; Schur row sums finite as β>2; Gershgorin after a $q$-dependent separation; $\lambda_3$ instead of unit variances) and Proposition J by Proposition 6.1 (Lemma T on sub-squares of side $\le\tau/8$, Cauchy estimates on small polydiscs, sub-grid zeros by Proposition 5.1). Second proof: Theorem 10.7(a) with $\mathfrak s=1$. |
| Y2 | **VALID** | Theorem 8.1: Theorem B′ with mesh $h_\delta\le\min(\delta/2,\tau/4)$ and Proposition 5.1. Second proof: Theorem 10.7(b) with $\mathfrak s=1$. |
| Y3 | **VALID** | Corollary 9.1: Y1 plus the paper's Theorem 1.1, whose hypotheses (W1)–(W3) hold on 𝒜. |
| Y4 | **VALID** | Theorem 10.7: Gevrey norm of $F$ on boxes (Borell–TIS, Morrey), interpolation bound for many zeros on a segment, Taylor on sub-squares of side $\asymp d^{1-\mathfrak s}$, Lemma 10.6 with $a=1/\mathfrak s$ and $a=1/(2\mathfrak s)$. Covers compactly supported Gevrey kernels, $\mathfrak s>1$. |
| Y5 | **NEW AS FAR AS WE CAN TELL** | §11. |

## 14. Numerics (evidence only, not used in any proof)
`code_blind_A/check_tube_cov.py` (output `check_tube_cov.out`; 2 cores, `nice -n 10`): for the power-law kernel
$q(x)=(1+|x|^2)^{-3/2}\in\mathcal A$ ($\beta=3$, $\tau=\frac12$, principal branch) it samples $A=\sup_{|y|\le\tau}|q(x+iy)|(1+|x|)^3\approx3.46$ and computes
$|\mathbb E\Psi(z)\Psi(w)|$, $|\mathbb E\Psi(z)\overline{\Psi(w)}|$ by quadrature for $|\operatorname{Re}z-\operatorname{Re}w|=r\in\{0,1,2,5,10,20,40\}$ and several imaginary parts up to $0.495$.
The largest ratio to the bound $K_0(1+r)^{-3}$ of Lemma 3.1 is $0.03$; $(1+r)^3\cdot$covariance stays near $13$–$18$ for $r\ge2$ (power-law decay, as
the proof assumes, with no growth in the imaginary parts). This only checks one explicit inequality on one example.

Completed Mon Dec 21 2026, 04:26 PT.
