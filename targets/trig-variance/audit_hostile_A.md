Curated by Paata Ivanisvili

# trig-variance (N094, trigonometric ensembles on 𝕋^m) — Hostile audit A

**Version audited:** `targets/trig-variance/constructor_A.md`, md5 `faf2ef8b72adf579b6326824e1f87c98`, 823 lines (final save
Mon Dec 21 02:04 AM PST 2026), and `targets/trig-variance/code_A/`. "§x", "Lemma x.y", "F1"… refer to that file; "Kostlan" is
`targets/kostlan-variance/constructor_A.md`; "N096" is `targets/nodal-variance/constructor_A.md`. My code and outputs are in
`targets/trig-variance/code_audit_A/`.

## Status

FINAL (Mon Dec 21 03:22 AM PST 2026; started 02:07 AM PST). The mathematics (items 1–7), literature (item 8), sheet text (item 9) and
independent numerics (§6) are complete, and the verdicts below are final. Result: Theorems A, 1, 2 and Prop. 11.1 are VALID. The sheet
text needs fixes F1–F5. The record needs fixes R1–R4. Novelty: NEW AS FAR AS WE CAN TELL for the cube and ball ensembles; the
constructor's wider clause about all periodic ensembles is wrong (arithmetic random waves, $d\ge5$).

Not read (independence rule): `blind_statements_A.md`, any `blind_reconstruction*` file, any `code_blind*` directory,
`targets/SIXTH_PASS_CANDIDATES.md`, `targets/SEVENTH_PASS_CANDIDATES.md`.

---

## 0. Verdict

| Item | Verdict |
|---|---|
| 1. Lemma 6.5 (jump $\le1$), with Lemma 6.1(b) (stability of $\Delta_{reg}$), Lemma 6.4, Ehresmann and port labelling with one sphere | **VALID** |
| 2. Theorem 6.7 and Lemma 6.6 (nothing manifold-specific) | **VALID** |
| 3. §8: Lemmas 8.1–8.6, Cor. 8.7 | **VALID** (each lemma checked; see §3 below). Lemma 8.3 bounds only $\tilde\sigma_2$, which is exactly what Lemma 7.4 needs. $c_3$ is not effective; this is allowed. Numerics agree (§6.3). |
| 4. Normalizations (Lemma 6.2, Prop. 7.2, Lemmas 7.3–7.4) | **VALID**. The constants are exact; no power of $L$ appears. |
| 5. §9 (Lemmas 9.1–9.3) | **VALID** |
| 6. §10 (final integration, change of variables on $\mathbf M^2$, case $L=1$) | **VALID** |
| 7. Prop. 11.1 ($o(L^{2m})$ from NS16) | **VALID**. Record fix R1: the STATUS line's "NS16 Theorem 3 alone" is wrong; the almost-sure bound $N\le(2mL)^m+m-1$ is a second, necessary ingredient. |
| 8. Novelty | **NEW AS FAR AS WE CAN TELL** for the cube (NS16) and ball cutoffs. The constructor's wider claim ("nor of any periodic stationary ensemble along a sequence") is **wrong in substance**. For arithmetic random waves on $\mathbb T^d$, $d\ge5$, a power-saving variance bound follows in two lines from Rozenshein's Theorem 1.3. It is not stated there. Sheet fix F4. |
| 9. §14 proposed sheet text | **VALID WITH FIXES** (F1–F5 below) |
| Numerics (`code_A/`) | **Corroborated** by independent code (§6). The kernel norms and two-point tables are reproduced to the printed digits. My Monte Carlo gives $\operatorname{Var}N/L^2\approx0.13$–$0.15$ (cube) and $0.09$–$0.10$ (ball) for $4\le L\le64$, with growth exponents $1.95$ and $2.02$. Two record-level points: the cube $L=8$ variance in the table is a $2.5\sigma$ fluctuation (the code is correct, §6.2), and the "min" rows of §12.2 are grid minima that overstate the true minima (R4). |

**Overall.** Theorem A: **VALID**. Theorem 1: **VALID**. Theorem 2: **VALID**. Prop. 11.1: **VALID**. I found no mathematical gap. I
re-derived every step of §§5–11 by hand, and independent numerics agree with every numerical claim the proofs or the sheet rely on.
Before being adopted, the sheet text needs the five minor fixes below. They correct an
overstatement of uniformity, an "is" that should be "is at most", the scope of the "natural guess", the novelty sentence (arithmetic
random waves), and the bibliography and record line.

---

## 1. Required fixes for the sheet text (§14 of the constructor; all minor, fully specified)

**F1 (§14 item 3, last sentence).** Replace
> Since $\mathbb EN\asymp L^m$, the first bound is the upper half of the natural guess up to $(\log L)^m$.

by
> Since $\mathbb EN\asymp L^m$, the first bound is within a factor $(\log L)^m$ of the volume order $L^m$. (The natural guess of the
> problem statement is stated for short-range ensembles; the trigonometric kernels decay only like a power of the distance.)

Reason: the sheet states its guess for short-range ensembles such as Kostlan's (problem.tex, lines 67–68). The cube kernel decays only
like $1/|w|$ along the axes (Remark 8.8), and the ball kernel like $|w|^{-(m+1)/2}$.

**F2 (§14 item 4, uniformity).** Replace
> the two-point covariance of $(f_L,\nabla f_L)$ has full rank off the diagonal, uniformly in $L$ (near the diagonal by a fourth-moment
> computation, in the middle by the limit field, far away by …)

by
> the two-point covariance of $(f_L,\nabla f_L)$ has full rank off the diagonal for every $L\ge2$. Quantitatively, uniformly in $L$ and
> in the rescaled distance $|w|=L\cdot\mathrm{dist}$, the second-smallest eigenvalue of the normalized conditional covariance is at
> least $c\min(|w|,1)^2$, and the smallest is at least $c$ for $|w|\ge\rho_0$ (near the diagonal by a fourth-moment computation, in the
> middle by the limit field and compactness, far away by …)

Reason: the smallest eigenvalue $\tilde\sigma_1(w)$ tends to $0$ like $|w|^6$ at the diagonal, for every $L$ (constructor §12.2;
confirmed in §6 below). So "full rank uniformly in $L$" is false near the diagonal. The proof bounds only $\tilde\sigma_2$ there
(Lemma 8.3), and that is all Lemma 7.4 uses.

**F3 (§14 item 4, "is" versus "is at most").** Replace
> the far-range integral is $L^{2m}\|K_L\|_1$, which is $\asymp(\log L)^m$ times $L^m$ for the cube and $\asymp L^{(3m-1)/2}$ for the ball

by
> the far-range contribution is at most $CL^{2m}\|K_L\|_1$, and $L^{2m}\|K_L\|_1$ is $\asymp L^m(\log L)^m$ for the cube (Lebesgue
> constants of the Dirichlet kernel) and $\asymp L^{(3m-1)/2}$ for the ball (spherical Lebesgue constants)

Reason: the route gives an upper bound. Equality is not proved, and §4 of the constructor itself marks the lower bound on the route as
heuristic.

**F4 (novelty; §14 items 2 and 5).** Rozenshein proves exponential concentration for arithmetic random waves on $\mathbb T^d$ with an
explicit rate. Together with Courant's bound, this gives a power-saving variance bound for that (different) ensemble in dimensions
$d\ge5$. The sheet already counts the analogous consequence of [NS09] for spherical harmonics as a previous result
($n^{4-2/15}$), so it must count this one too. Derivation and source check: §4.2 below.
- (a) "Previous results", second bullet: after "… for spherical harmonics, from \cite{NS09}." insert
  > For arithmetic random waves on $\mathbb T^d$ (random Laplace eigenfunctions, frequencies on the sphere $|k|=L$), the exponential
  > concentration of \cite[Thm 1.3]{Roz} with its rate $c(\varepsilon)\gg\varepsilon^{(d+2)^2-1}$ and Courant's bound give
  > $\operatorname{Var}N\lesssim L^{2d-2(d-2)/((d+2)^2-1)}(\log L)^{2/((d+2)^2-1)}$ for $d\ge5$; this consequence is not stated there.
- (b) §14 item 5: replace "We found no variance bound for component counts of random trigonometric polynomials on $\mathbb T^m$,
  $m\ge2$, in the literature;" by
  > We found no variance bound with a power saving for the component count of the NS16 trigonometric ensemble or of the ball cutoff on
  > $\mathbb T^m$, $m\ge2$, stated in or derivable from the literature (only $o(L^{2m})$; see Previous results). Power savings derivable
  > from the literature exist only for arithmetic random waves on $\mathbb T^d$, $d\ge5$, a different ensemble (Previous results);
  
  and keep the rest of item 5 ("[BMM25, Theorem 4] does not apply …"), which is accurate.
- (c) Bibliography: add
  > \bibitem{Roz} Y.~Rozenshein, \emph{The number of nodal components of arithmetic random waves}, Int.\ Math.\ Res.\ Not.\ IMRN,
  > doi:10.1093/imrn/rnw226; arXiv:1604.00638.

**F5 (§14 item 8, bibliography and record).** Besides [Lif] and [Ful], add [Roz] (F4(c)). The audit-record line should name
`targets/trig-variance/AUDIT.md` only after it records both this audit and the blind reconstruction. Until then the label stays
**claimed, audit pending** (§14 item 1 is right as proposed).

**Checked and accurate as proposed (no change):** §14 item 1 (label), item 2 (the added sentence names both ingredients:
[NS16, Thm 3] and the a.s. bound), the two bounds and Theorem A in item 3, the jump and summation-by-parts parts of item 4, the
BMM25 sentence of item 5, item 6, and item 8 apart from F5. Item 7 (numerics) agrees with my independent Monte Carlo (§6.5).

**Recommended, not required.**
- In item 3, after "for every $L\ge1$", add "(with a constant $C_m$ that is finite but not effective)". The Kostlan item in the same
  block advertises an effective constant; here $c_3$ (Lemma 8.6) and $\gamma_*$ (Lemma 8.3) come from compactness or limits.
- In "Previous results", after the sentence of item 2, add: "For the ball cutoff, the same $o(L^{2m})$ follows from the law of large
  numbers for cut-off Gaussian fields on closed manifolds [Riv19] (flat torus, $s=0$; that field omits the constant term)." [Riv19]
  A. Rivera, *Expected number of nodal components for cut-off fractional Gaussian fields*, J. Lond. Math. Soc. (2) 99 (2019), no. 3,
  629–652; arXiv:1801.06999.

## 2. Record fixes (constructor file only; not sheet text)

- **R1** (STATUS line, line 8). "NS16 Theorem 3 alone gives only $o(L^{2m})$" → "NS16 Theorem 3 together with the a.s. bound
  $N\le(2mL)^m+m-1$ (Prop. 11.1) gives only $o(L^{2m})$". Without an a.s. bound of order $L^m$, convergence in mean of $N/L^m$ gives
  no variance bound at all. F4's Milnor bound $M_L\asymp L^{2m}$ is too weak, since then $(N/L^m)^2$ is not uniformly bounded.
  Optional: [Roz, Prop. 4.6] ($N(T)\lesssim D^d$ for trigonometric polynomials of $\ell^1$-degree $\le D$ with stable nodal set) is a
  published source for this a.s. bound, with $D=mL$.
- **R2** (§3 item 7). Gass arXiv:2005.06389 is "Almost sure asymptotics for Riemannian random waves". It treats almost-sure nodal
  volume asymptotics for band-limited and monochromatic random waves on compact manifolds of any dimension, not zeros for $m=1$. It is
  still not a component count, so the conclusion of item 7 stands.
- **R3** (§3 item 6 and the novelty sentence, lines 114–116 and 132–134). Replace "no variance rate stated" by "no variance rate
  stated, but for $d\ge5$ a power-saving variance bound follows (audit_hostile_A §4.2)". Replace the clause "nor of any periodic
  stationary ensemble along a sequence" by "(for arithmetic random waves on $\mathbb T^d$, $d\ge5$, a power saving is derivable from
  [Roz, Thm 1.3]; a different ensemble)".
- **R4** (§12.2 rows "$\min_{|w|\ge2}\tilde\sigma_1$" and "$\min_{|w|\ge5}\tilde\sigma_1$", and the [numerical] remark closing Remark 8.8).
  These are minima over the grid of step $\pi/4$, not over the stated regions, and they overstate the true minima. Either add "on
  the grid of step $\pi/4$", or use the off-grid values of §6.3(F, G):
  - $\min_{|w|\ge2}\tilde\sigma_1\approx0.011$ (cube) and $0.007$ (ball) for large $L$;
  - $\min_{|w|\ge1}\tilde\sigma_1\approx1.7\cdot10^{-4}$ (cube) and $1.1\cdot10^{-4}$ (ball);
  - $\min_{|w|\ge1}\tilde\sigma_2\approx0.126$ (cube) and $0.154$ (ball), attained at $|w|=1$.

  No proof and no sheet sentence uses these numbers.

---

## 3. Mathematics, item by item

### Item 1. Lemma 6.5 (jump $\le1$), Lemma 6.1, Lemma 6.4 — VALID

- **Lemma 6.1(b), stability of $\Delta_{reg}$.** The IFT applied to $G(p,\xi)=\nabla f_\xi(p)$ gives the unique critical point $p(\xi)$ in
  $\mathcal V$. Compactness of $\mathbf M$ excludes level-0 critical points outside $\mathcal V$: a limit point would lie in
  $C_0(\xi_0)\setminus\mathcal V=\emptyset$. Hence $\Delta\cap\mathcal U=\{c=0\}\cap\mathcal U\subset\Delta_{reg}$, and $\nabla c=Y(p(\xi))$ by the
  envelope identity ($\nabla f_\xi(p(\xi))=0$). I tried the attack "a second level-0 critical point far away, appearing for $\xi$ near
  $\xi_0$": it is excluded by exactly this compactness step. $\Delta_{reg}$ is relatively open in the closed set $\Delta$, so
  $\Delta_{sing}$ is closed.
- **Lemma 6.4.** Suppose $\xi\in\Delta\setminus\Delta_{deg}$. Then $C_0(\xi)$ is a compact set of non-degenerate (isolated) points, so
  it is finite. If it has one point, $\xi\in\Delta_{reg}$; if it has at least two, $\xi\in\pi_3(W_2)$. So the inclusion holds.
  - $W_2$ is the kernel bundle of the constant-rank family $\binom{M(p)}{M(q)}$, which has rank $2m+2$ for every $p\ne q$ (Lemma 8.1,
    $L\ge2$). So $W_2$ is a $(D-2)$-manifold, and its smooth image is $H^{D-1}$-null.
  - $\Delta_{deg}$ is null by (★) with $g=\mathbf 1\{\det H=0\}$: the integrand carries the factor $|\det H|=0$.
- **Lemma 6.5.**
  - **Step 1.** Since $f_{\xi_0}$ and $\nabla f_{\xi_0}$ vanish at $p_0$ and $k_0(p_0)=1$, $\operatorname{Hess}(f_{\xi_0}/k_0)(p_0)=H_{\xi_0}(p_0)$, which
    is non-degenerate. The model facts (M1)–(M3) concern $Q$ only.
  - **Step 2.** For small $|\kappa|$, $f_\kappa$ has no level-0 critical point on $M'=\mathbf M\setminus\operatorname{int}E$, again by
    compactness. Transversality to $\partial E$ is (M1). Kostlan 3.5′.E (Ehresmann with boundary) is a general statement about a proper
    submersion transverse to the boundary, and nothing in it uses two spheres. With one sphere $\partial E$, the ports are the
    components of $\{Q=-\kappa\}\cap S_\delta\cong S^{k-1}\times S^{m-k-1}$. Each has its model continuation through $\kappa=0$ by (M2),
    so the labelling is unambiguous.
  - **Steps 3–4.** The gluing lemma (Kostlan 3.5′.G) is general. Kostlan's cases ($\alpha$)–($\delta$) bound the change of $b_0$
    caused by switching the inner part of **one** ball, for arbitrary outside data. Here there is one ball, so $|J|\le1$.
  - I checked the cases directly.
    - Index $0$ or $m$: a small sphere appears or disappears, so $J=\pm1$.
    - Index $1$ or $m-1$: a saddle surgery. $J\in\{-1,0,1\}$; $J=0$ happens on the torus when the surgery acts on a non-separating
      curve.
    - $2\le k\le m-2$: the ports and inner parts are connected, so $J=0$.

  So $|J|\le1$ is sharp and correct. Only $|J|\le1$ is used later.

### Item 2. Theorem 6.7 and Lemma 6.6 — VALID

N096 Lemma 3.6 and §4, and Kostlan §4, are arguments about a bounded function on $\mathbb R^D$. They use only the following facts.
- $\Delta$ is closed and Lebesgue-null, and $N$ is locally constant off $\Delta$ (Lemmas 6.1(a), 6.5(a)).
- $|N|\le M_L$ (F4).
- $DN=J\mathbf vH^{D-1}\llcorner\Delta_{reg}$ with $|J|\le1$, and $\Delta_{sing}$ is closed and $H^{D-1}$-null (6.1, 6.4).
- $|DN|(B_R)\le C_LR^{D-1}$ (Cor. 6.3(a)).
- The Gaussian heat identity and Mehler's formula, which are facts about $\gamma_t$ on $\mathbb R^{2D}$.

No property of the sphere or the torus enters. The identity $\langle\mathbf v(\xi),\mathbf v(\eta)\rangle=\langle Y(p(\xi)),Y(p(\eta))\rangle=k_L(p(\xi)-p(\eta))$
is correct ($|Y|=1$, $k_L$ even). $\Phi(0)=(\mathbb EN)^2$ by independence and $\Phi(1)=\mathbb EN^2$, so $\int_0^1\Phi'=\operatorname{Var}N$.

### Item 3. §8 — VALID

- **Lemma 8.1.** $h(s)=g(se_j)$ for $s\in\{-1,0,1,2\}$ needs $-e_j,2e_j\in\Lambda_L$, which holds for $L\ge2$ for both cutoffs.
  - $h$ is a combination of $1,s,\omega^s,s\omega^s$, so it satisfies the order-4 recurrence with constant term $\omega^2\ne0$. Four
    consecutive zeros therefore give $h\equiv0$ on $\mathbb Z$.
  - The independence argument ($\omega^s$ would converge, forcing $\omega=1$) is right.
  - Step 4: $g(e_{j'})=i(a'_{j'}+b'_{j'})$ and $g(e_j+e_{j'})=ia'_{j'}(1-\omega)$, with $e_j+e_{j'}\in\Lambda_L$ ($|e_j+e_{j'}|=\sqrt2\le L$).
  - The remark that the lemma fails for the ball with $L=1$ is right ($D=2m+1<2m+2$). $L=1$ is not used in §§6–8.
- **Lemma 8.2.** (a) Riemann sums on a Jordan-measurable body. The family $(i\lambda)^\alpha e^{i\lambda\cdot w}$, $|w|\le R$, $|\alpha|\le2$, is
  bounded by $1$ and uniformly Lipschitz on $[-1,1]^m$, so weak convergence is uniform on it. The entries of $\tilde S$ are polynomials in
  $\partial^\alpha k$ and $\kappa^{-1/2}$ with $\kappa\ge\kappa_*>0$.
  (b) Analyticity reduces to $\phi_z\equiv0$. On the lines $s\hat w$ and $v+s\hat w$ ($v\perp w$), the independence of
  $1,s,e^{is|w|},se^{is|w|}$ on $\mathbb R$ gives $z=0$.
- **Lemma 8.3.** All four points listed in §15 hold.
  - $\gamma_*>0$: if $\operatorname{Var}_{\mu_L}q=0$, then $q\equiv q(0)=0$ on $\Lambda_L/L$, so the quadratic form $\frac12(\hat a\hat b^T+\hat b\hat a^T)$
    vanishes on $e_i$ and $e_i+e_j$ (in $\Lambda_L$ for $L\ge2$), hence is $0$. That is impossible for unit vectors: $\hat b$ would equal
    $-(\hat a\cdot\hat b)\hat a=\pm\hat a$, and then the form is $\pm\hat a\hat a^T\ne0$. Uniform convergence of the order-2 and order-4
    moments gives $\gamma_L\to\gamma_\infty>0$.
  - Remainder: Taylor's formula for $s\mapsto v\cdot\nabla F(sw)$, then Minkowski and F2, give
    $\|R\|_2\le\frac12\big(\sup\int(\lambda\cdot w)^4(\lambda\cdot v)^2d\mu\big)^{1/2}\le\frac12m^{3/2}|w|^2|v|$.
  - Regression: $\operatorname{Cov}(Q,\partial_lF(0))=0$ (odd order), and the projection onto $\operatorname{span}\{F(0),\nabla F(0)\}$ splits. So
    $\|(I-\mathcal P)Q\|_2^2=\int q^2d\mu-(\int q\,d\mu)^2$.
  - Courant–Fischer on the $m$-dimensional subspace $\{0\}\times\mathbb R^m$ (with $A^{1/2}V=V$) bounds $\tilde\sigma_2$ from below.
  - **Is $\tilde\sigma_2$ what Lemma 7.4 needs?** Yes. In
    $\prod_i(1-t^2+t^2\tilde\sigma_i)^{-1/2}\le(1-t^2)^{-1/2}(1-t^2+t^2\tilde\sigma_2)^{-m/2}$, only $\tilde\sigma_2$ appears. The substitution
    $1-t\asymp u\tilde\sigma_2$ gives $\int_0^1\le C\tilde\sigma_2^{-(m-1)/2}$, finite for $m\ge2$. With $\tilde\sigma_2\ge c|w|^2$ this is
    $|w|^{1-m}$, which is integrable in $\mathbb R^m$.
- **Lemma 8.4.** Every axis fibre is a symmetric integer interval: for the cube it is $\{|k_1|\le L\}$; for the ball it is
  $\{|k_1|\le\lfloor(L^2-|k'|^2)^{1/2}\rfloor\}$ or empty.
  - The summation-by-parts formula is right.
  - $|E_t|\le1/|\sin(\theta/2)|\le\pi/|\theta|$ needs $|\theta|\le\pi$, which holds because $w\in Q_L$.
  - $c_s=(is/L)^{\alpha_1}$ is constant ($\alpha_1=0$), monotone imaginary ($\alpha_1=1$, total variation $2a/L$) or real and monotone on
    each side of $0$ ($\alpha_1=2$, total variation $2a^2/L^2$). In all cases $\sum|c_{s+1}-c_s|\le2$ and $|c_a|\le1$.
  - The number of $k'$ is at most $(2L+1)^{m-1}$, and $D\ge(L/\sqrt m)^m$ for every $L\ge1$, since $2\lfloor x\rfloor+1\ge x$.
  - So the bound holds uniformly in $L\ge1$.
- **Lemma 8.5.** Each entry of $\tilde B$ is at most $\kappa_*^{-1}C_2\sqrt m/|w|$ (using $\kappa_L^{-1/2}\le\kappa_L^{-1}$). The Frobenius norm is at
  most $(m+1)\max|\text{entry}|$, and $R_0$ makes $\|\tilde B\|\le\frac12$.
- **Lemma 8.6.** For $L\ge L_2$, the uniform convergence on the fixed annulus (Lemma 8.2(a)) and Weyl's inequality apply. For each of
  the finitely many $2\le L<L_2$, $\tilde\sigma_1$ is continuous and positive on the compact set $\{w\in Q_L:|w|\ge\rho_0\}$ of non-zero
  torus points (Lemma 8.1). So $c_3$ is uniform in $L\ge2$ but not effective. That is allowed: only powers of $L$ matter.
- **Cor. 8.7.** The three ranges cover $Q_L\setminus\{0\}$, and the bound is uniform for $L\ge2$. $L=1$ is handled by F4 in §10.
- **Remark 8.8**, "$K_L$ small but derivatives not": correct. The far range uses Lemma 8.4 for **all** of $k_L,\nabla k_L,\nabla^2k_L$, never
  smallness of $k_L$ alone. The middle range uses non-degeneracy, not decay.

### Item 4. Normalizations — VALID

- **Lemma 6.2.** The basis $(\partial_jY/\sqrt{\kappa_L},Y,b_i)$ is orthonormal by F1. $w_v\perp Y$ and $\langle w_v,\partial_iY\rangle=-H(v,e_i)$ (flat:
  no connection term). Hence $J_F=|\det H|\kappa_L^{-m/2}$.
- **Lemma 7.1.** Checked on $W\sim N(0,I)$ with $T=c\cdot$(coordinate projection): both sides equal $(2\pi)^{-b/2}\mathbb E[\varphi\mid\cdot]$.
- **Prop. 7.2.** The factor is $\kappa_L^{-m/2}$ for each of the two applications of (★), and $\sqrt{\det TT^*}=\det A=\kappa_L^m$, so the product is
  $1$. $p_{TW}(0)=(2\pi)^{-(m+1)}(\det\Sigma_t)^{-1/2}$ ($TW\in\mathbb R^{2m+2}$).
- **Lemma 7.3.** Conditioning lowers variances. F2 gives $\operatorname{Var}\partial_{ij}F\le1$ because $|\lambda_j|\le1$ on the support. Then
  $\mathbb E(\det H)^2\le(m!)^2(2m-1)!!$ by Cauchy–Schwarz and Hölder.
- **Lemma 7.4.** $\Sigma_t=\operatorname{diag}(A^{1/2},A^{1/2})\big(\begin{smallmatrix}I&t\tilde B\\t\tilde B^T&I\end{smallmatrix}\big)\operatorname{diag}(A^{1/2},A^{1/2})$ and
  $\tilde S=A^{-1/2}(A-B^TA^{-1}B)A^{-1/2}=I-\tilde B^T\tilde B$. So $\det\Sigma_t=\kappa_L^{2m}\prod(1-t^2+t^2\tilde\sigma_i)>0$ for $t<1$.
- **Conclusion.** The only $L$-dependence is through $\kappa_L\in[\kappa_*,1]$ and $\operatorname{Vol}\mathbf M=(2\pi L)^m$. No negative power of $L$
  and no non-integrable singularity can arise.

### Item 5. §9 — VALID

- **Lemma 9.1.** $\int_{-\pi}^\pi|d_L|\le\frac2{2L+1}\big(\pi+\pi\log(2L+1)\big)$.
- **Lemma 9.2.**
  - Yudin's identity: $\widehat{\chi_{A_L}}=\mathcal D_L\Pi$ with $\Pi\ge(2/\pi)^m$ on $[-\pi,\pi]^m$.
  - Boundary layer: $A_L\triangle B_L$ lies in $\{L-\frac{\sqrt m}2<|u|\le L+\frac{\sqrt m}2\}$. Cauchy–Schwarz and Plancherel give
    $(2\pi)^m|A_L\triangle B_L|^{1/2}$.
  - Ball: $\int_1^{\pi\sqrt mL}r^{(m-3)/2}dr\asymp L^{(m-1)/2}$ for $m\ge2$.
  - Division by $D\ge(L/\sqrt m)^m$.
- **Lemma 9.3.** Parseval.

### Item 6. §10 — VALID

- $(p,q)\mapsto(p,q-p)$ preserves $dV\otimes dV$ on the torus group $\mathbf M^2$, and $Q_L$ is a fundamental domain, so
  $\iint g(q-p)=(2\pi L)^m\int_{Q_L}g$.
- $\max(1,|w|^{1-m})\le|w|^{1-m}\mathbf 1_{|w|\le1}+1$ and $|k_L|\le1$ give $|\mathbb S^{m-1}|+\int_{Q_L}|k_L|$.
- $\int_{Q_L}|k_L(w)|dw=L^m\int_{[-\pi,\pi]^m}|K_L|$.
- The case $L=1$ follows from F4, a deterministic bound on $N$ off the null set $\Delta$.
- The final constants do not depend on $L$.

### Item 7. Prop. 11.1 — VALID (record fix R1)

- **(1) Almost-sure Morse.** For each $x$, $\xi\mapsto\nabla f_\xi(x)$ is onto (F1), so parametric transversality applies.
- **Each nodal domain contains a critical point.** $|f|$ has an interior maximum on the closure; if $Z=\emptyset$ the whole torus is one
  domain.
- **Mayer–Vietoris.** Every component of $Z$ is two-sided, so $U\setminus Z$ has $2N$ components and $N=\mathcal V-1+r$ with
  $r\le b_1=m$.
- **Bézout.** The equations have degrees $\le mL$ (differentiation keeps the frequency) and $2$. Non-degenerate real critical points
  are isolated in $\mathbb C^{2m}$, so the refined Bézout bound gives at most $(mL)^m2^m$ of them.
- **(2) NS16 Theorem 3(i).** It applies with $\phi\equiv1$: the trigonometric ensemble is NS16's own example in §2.1, which I
  re-checked in the source. $\mathbb E^*=\mathbb E$ because $N$ is measurable.
- **(3)** is immediate.
- **No rate.** NS16 gives no rate (ergodic-theorem argument). I agree.

### Item 8. Novelty — see §4.

### Item 9. Sheet text — VALID WITH FIXES F1–F5 (§1).

---

## 4. Novelty

### 4.1 Verdict

- **Cube (NS16) and ball cutoffs on $\mathbb T^m$, $m\ge2$: NEW AS FAR AS WE CAN TELL.** No paper or preprint found states a
  variance bound for the component count of these ensembles. The only one derivable from the literature is the qualitative
  $o(L^{2m})$: from [NS16, Thm 3] for the cube (Prop. 11.1), and from Rivera's $L^1$ law [Riv19] for the ball cutoff without the
  constant term. Neither has a rate.
- **Other periodic ensembles.** For arithmetic random waves (ARW) on $\mathbb T^d$, a power-saving variance bound is derivable from
  [Roz, Thm 1.3] when $d\ge5$ (§4.2). It is not stated there. This does not touch Theorems 1–2, which concern different ensembles,
  but it falsifies the constructor's clause "nor of any periodic stationary ensemble along a sequence" (fixes F4, R3).
- **No variance or concentration bound for component counts of the cube or ball cutoffs is known.** Rozenshein's and Priya's proofs
  use eigenfunction structure (Faber–Krahn, elliptic local bounds). McAuley's survey paragraph agrees that exponential concentration
  of component counts is known only for Laplace eigenfunctions.

### 4.2 The ARW consequence

**Source check: [Roz, Thm 1.3 and §6]** (arXiv:1604.00638, source in /tmp).
- For every $\varepsilon>0$ and every $L$,
  $\mathbb P\{|N_L/L^d-\operatorname{med}|>\varepsilon\}\le C(\varepsilon)e^{-c(\varepsilon)\dim\mathcal H_L}$. "In all cases, our proof yields
  $c(\varepsilon)\gg\varepsilon^{(d+2)^2-1}$."
- In the proof (Prop. "exceptional set implies theorem" and the bound on $\mathbb P(\tilde E)$), $C(\varepsilon)$ is an absolute constant
  coming from the Gaussian isoperimetric inequality, plus the term $e^{-c\dim\mathcal H_L}$.
- Courant's theorem gives $N_L\le C_dL^d$; Rozenshein uses this to bound $N_L/L^d$ uniformly.

**Derivation.** Put $X=N_L/L^d$, $a=(d+2)^2-1$ and $D_L=\dim\mathcal H_L$. Then
$\operatorname{Var}X\le\mathbb E(X-\operatorname{med})^2\le\varepsilon^2+C_d^2\,C\,e^{-c\varepsilon^aD_L}$. Choose
$\varepsilon^a=(2d+1)\log L/(cD_L)$:
$$\operatorname{Var}N_L\lesssim L^{2d}\big(\log L/D_L\big)^{2/a}+L^{-1}.$$
- **$d\ge5$.** $D_L=r_d(L^2)\asymp L^{d-2}$, so $\operatorname{Var}N_L\lesssim L^{2d-2(d-2)/a}(\log L)^{2/a}$, a power saving. For $d=5$ the
  exponent is $10-1/8$.
- **$d=3,4$.** $D_L$ can stay bounded ($r_3(4^k)=6$, $r_4(4^k)=24$), so the saving holds only along sequences with $D_L\ge L^c$.
- **$d=2$.** $D_L=L^{o(1)}$, so there is no power saving. Priya (arXiv:2012.10302, Result 1.4) restates Rozenshein's $d=2$ case as
  concentration around $c_{NS}(\nu)$ at rate $e^{-c\varepsilon^{15}|\Lambda_n|}$, with $15=(2+2)^2-1$. Priya's own theorems concern balls
  slightly above the wavelength scale and planar waves on growing balls, so they give nothing further for the torus count.

### 4.3 Searches done (Mon Dec 21 2026; scripts and title lists in `code_audit_A/lit_search/`; paper sources only in /tmp)

1. **Sources read** (in /tmp):
   - BMM25 (arXiv:2303.07823): Assumption 1, item 2 (decay of $\partial^\alpha K$, $|\alpha|\le2$), which fails for periodic fields; and
     Theorem 4 (box counts, one fixed field; "Theorem 4" in the arXiv source numbering, Theorem 1.10 in the journal version).
   - BMM24 (arXiv:2205.09085): white-noise convolutions on $\mathbb R^d$ with decay.
   - McAuley (arXiv:2601.04002): stationary fields on $\mathbb R^d$, $K=O(|x|^{-\beta})$.
   - NS16 §2.1 and Theorem 3.
   - NS20 (S² only; a lower bound).
   - Rozenshein (arXiv:1604.00638): Theorem 1.3 and its proof.
   - Priya (arXiv:2012.10302).
   - Abstracts of Rivera (1801.06999), Gass (2005.06389, 2112.08247), Angst–Poly (1912.09928), Coutin–Peralta (2611.33436), Stecconi–Todino
     (2607.09946, nodal volume), Enciso–Peralta-Salas–Romaniega (1910.14622), 2610.16986 ($m=1$ zeros), 2511.02784 (graphs),
     2402.18219 (nodal points).
2. **arXiv API, 20 title/abstract queries** (output: `lit_search/arxiv_results.txt`):
   - "trigonometric polynomials" with nodal / connected components; "trigonometric" with "nodal domains".
   - "nodal domains" & torus & variance; "nodal components" with torus / variance; "number of nodal domains" & fluctuations.
   - "band-limited" / "band limited" & nodal.
   - "excursion set" & components & variance; "connected components" & "zero set" & variance & Gaussian.
   - "Betti numbers" & random & variance & nodal.
   - "random waves" & "nodal domains" & concentration; "arithmetic random waves" & "nodal domains".
   - "Nazarov-Sodin" & variance; "Nazarov-Sodin constant".
   - "component count" & Gaussian; periodic & "Gaussian field" & nodal & components.
   - "Riemannian random waves" & components; "nodal set" & "connected components" & variance.

   Nothing relevant beyond the items above.
3. **OpenAlex citation sweep** (`lit_search/oa_citing_full.txt`):
   - All works citing NS16 (164), NS09 (201), BMR20 (23), BMM25 (5) and Rozenshein (18): 291 distinct.
   - 82 titles matched variance / fluctuation / concentration / torus / trigonometric / periodic / components / Betti, and I screened
     them by title, plus abstracts where unclear.
   - None states a variance bound for component counts on $\mathbb T^m$. The torus items are expectation results, deterministic
     results, or nodal length or volume.
4. **Web search, 2 queries.** The machine-generated summaries asserted a torus variance result attributed to NS20. Checked against
   NS20's text: false. NS20 is about isometry-invariant ensembles on $\mathbb S^2$, and its $n^{4-2/15}$ upper bound concerns spherical
   harmonics.
5. **All 21 arXiv identifiers cited in constructor §3 exist and match their titles.** Only Gass 2005.06389 is mis-described (R2).

---

## 5. Code of the constructor (`code_A/`)

I read `two_point.py`, `nodal_count.py`, `mc_var.py`, `kernel_l1.py` and their outputs.
- **Sampler.** `sample_pair` takes $\operatorname{Re}$ and $\operatorname{Im}$ of $\sum c_ke^{ik\cdot x}$ with $c_k$ i.i.d. standard complex Gaussians.
  The two parts are independent copies of the field: since $\Lambda_L=-\Lambda_L$, their cross-covariance $\frac12\sum_k\sin k\cdot(x-y)=0$.
- **Counter.** Marching squares, with each saddle cell resolved by the sign at the cell centre.
- **Re-runs** (from a copy in /tmp). `test_count.py` reproduces its recorded output exactly. `mc_var.py` with fresh seeds agrees with
  my code (§6.2).
- **Verdict.** Appropriate and correct. Independent checks: §6.

---

## 6. Independent numerics (`code_audit_A/`) [numerical — evidence only]

All runs use $m=2$, Python 3 with numpy/scipy, `nice -n 10`, one thread per process and at most two processes at a time. I wrote my
code from the formulas of the constructor's file, not from `code_A/`. I ran `code_A/` only from a copy in /tmp.

### 6.1 Counter

`tri_count.py` splits each grid cell into four triangles at its centre. It samples the field at the nodes and centres (FFT with a
half-cell phase) and counts the components of the zero set of the piecewise-linear interpolant through the graph of crossed edges.
- **Tests** (`out/test_tri_count.txt`). Ten functions with known counts (1 to 16 components, including the nearly degenerate
  $\cos x+0.999$ and $\sin x+\sin y+1.9$) are counted correctly at $n=64,128,256,512$.
- **Same fields, two counters** (`cross_counter.py`, `out/cross_counter.txt`; 1200 fields, cube and ball, $L=8,16$, $n=32L$). My
  count and the constructor's marching-squares count differ only on cells whose four corners have one sign and whose centre has the
  other. There my interpolant has a small oval and marching squares has none, so mine minus theirs is $0$, $1$ or $2$. This happens
  in 0.25–2.5% of the samples, with mean difference at most $0.03$.
- **Resolution** (`resolution_check.py`, `out/resolution_check.txt`). I counted the same fields at $n=gL$ for $g=16,32,64,128$.
  - At the Monte Carlo grid $g=32$, the share of samples whose count differs from $g=128$ is 2% (cube, $L=8$), 2.7% (ball, $L=8$),
    16% (cube, $L=16$) and 10% (ball, $L=16$).
  - The mean differences are at most $0.07$.
  - The sample variances at $g=32$ and $g=128$ differ by at most 2.2%, which is below the Monte Carlo error.
- The constructor's `test_count.py`, re-run from a copy, reproduces `code_A/out/test_count.txt` exactly.

### 6.2 Monte Carlo

`mc_audit.py`, `out/mc_cube.txt`, `out/mc_ball.txt`. Real coefficients on a half-set, grid $n=32L$, 4000 samples for $L\le32$ and
2000 for $L=64$. The constructor's values are from `code_A/out/mc_*.jsonl`.

| cutoff | $L$ | $\mathbb EN$ (mine) | $\mathbb EN$ (constructor) | $\operatorname{Var}N$ (mine) | $\operatorname{Var}N$ (constructor) | $\operatorname{Var}N/L^2$ (mine) | (constructor) |
|---|---|---|---|---|---|---|---|
| cube | 4 | 4.197 ± 0.024 | 4.243 ± 0.025 | 2.384 ± 0.052 | 2.551 ± 0.059 | 0.149 | 0.159 |
| cube | 8 | 12.220 ± 0.047 | 12.308 ± 0.049 | 8.870 ± 0.206 | 9.683 ± 0.220 | 0.139 | 0.151 |
| cube | 16 | 43.063 ± 0.095 | 43.095 ± 0.092 | 35.95 ± 0.82 | 34.09 ± 0.79 | 0.140 | 0.133 |
| cube | 32 | 163.86 ± 0.19 | 163.97 ± 0.19 | 136.8 ± 3.0 | 140.1 ± 3.0 | 0.134 | 0.137 |
| cube | 64 | 641.89 ± 0.51 | 643.07 ± 0.37 | 517.7 ± 16.7 | 541.8 ± 12.2 | 0.126 | 0.132 |
| ball | 4 | 2.991 ± 0.019 | 3.032 ± 0.019 | 1.466 ± 0.033 | 1.473 ± 0.033 | 0.092 | 0.092 |
| ball | 8 | 8.510 ± 0.039 | 8.543 ± 0.039 | 6.084 ± 0.141 | 5.957 ± 0.136 | 0.095 | 0.093 |
| ball | 16 | 30.782 ± 0.080 | 30.834 ± 0.077 | 25.38 ± 0.58 | 24.02 ± 0.53 | 0.099 | 0.094 |
| ball | 32 | 120.79 ± 0.16 | 120.57 ± 0.16 | 96.1 ± 2.2 | 97.9 ± 2.2 | 0.094 | 0.096 |
| ball | 64 | 477.99 ± 0.46 | 478.48 ± 0.31 | 414.7 ± 12.9 | 395.3 ± 8.8 | 0.101 | 0.097 |

- **Growth.**
  - A weighted fit of $\log\operatorname{Var}N$ against $\log L$ over $4\le L\le64$ gives exponent $1.95\pm0.01$ (cube) and $2.02\pm0.01$ (ball).
  - $\operatorname{Var}N/(L^2\log^2L)$ falls from $0.078$ to $0.0073$ (cube), and $\operatorname{Var}N/L^{5/2}$ from $0.046$ to $0.013$ (ball).
  - This supports the constructor's reading that $\operatorname{Var}N\asymp L^m$ for both cutoffs, so the factors $(\log L)^m$ and
    $L^{(m-1)/2}$ are losses of the route.
- **Agreement with the constructor's tables (§12.4–12.5).**
  - The mean counts agree within noise ($\chi^2=11.8$ on 10 degrees of freedom).
  - The variances show mild tension ($\chi^2=21.6$ on 10), driven by the cube at $L=4$ and $L=8$ ($z=-2.1$ and $-2.7$). The two
    counters agree on the same fields (§6.1), and the two samplers have the same law: $\operatorname{Re}$ of the full complex sum is
    $\sqrt2$ times my half-set field, with the constant term included.
  - Fresh-seed reruns (`out/rerun_cube_fresh_seeds.txt`) resolve the tension. At cube $L=8$ with 20000 samples each, the
    constructor's own code gives $\operatorname{Var}N=9.08\pm0.09$ and mine gives $9.05\pm0.09$; the means are $12.185$ and $12.204$.
  - So the tabulated $9.68\pm0.22$ is a $2.5\sigma$ upward fluctuation, not a code error. The true $\operatorname{Var}N/L^2$ at $L=8$
    is $\approx0.142$.

### 6.3 Two-point quantities

`two_point_audit.py`, `out/two_point_audit_{ABCDE,F,G}.txt`. The conditional covariance comes from a QR factorization, so there is
no cancellation near the diagonal.
- **(A) Normalizations.** The Gram matrices of the explicit basis agree with (5.1) and F1 to $10^{-15}$. For the cube,
  $\kappa_L=(L+1)/(3L)$ exactly. The ball values of $\kappa_L$ are those of §12.2.
- **(B) Lemma 8.1 and its hypothesis $L\ge2$.**
  - $\tilde\sigma_1>0$ at all test points (half periods, axes, diagonals, generic points) for $L=2,3$ and both cutoffs.
  - For $L=1$, $\tilde\sigma_1\equiv0$ for the ball, since $D=5<6$. For the cube, $\tilde\sigma_1=0$ on the coordinate axes: the
    restriction of $f$ to an axis lies in a 3-dimensional space, so $f,\partial_1f$ at $0$ and at $w$ are dependent.
  - So $L=1$ has to be handled without the identity, as §10 does by F4.
- **(C) Near the diagonal (Lemma 8.3).**
  - $\min_{0.02\le|w|\le1}\tilde\sigma_2/|w|^2$ for $L=2,4,\dots,64$ is $0.160,0.148,0.138,0.131,0.128,0.126$ (cube) and
    $0.069,0.140,0.148,0.151,0.153,0.154$ (ball). This is identical to §12.2 to three digits.
  - The log-slope of $\tilde\sigma_1$ on $[0.05,0.2]$ is $6.000$–$6.001$ in every direction and for every $L$. So
    $\tilde\sigma_1\asymp|w|^6$, which is the basis of fix F2.
- **(D) Lemma 8.4.** $\max|w|_\infty\max_{|\alpha|\le2}|\partial^\alpha k_L|$ for $L=1,2,4,\dots,64$ is $2.094,1.885,1.745,1.663,1.618,1.595,1.583$
  (cube) and $1.885,2.417,1.478,1.337,1.168,1.164,1.164$ (ball). It is computed on the FFT grid plus a fine grid near $0$. All values are far below
  $C_2=3\pi/2\approx4.71$ (cube) and $18\pi\approx56.5$ (ball).
- **(E) Far range and time integral.**
  - $\max_{|w|\ge40}\|\tilde B\|=0.094,0.076$ (cube, $L=16,32$) and $0.042,0.031$ (ball), as in §12.2.
  - $\max\mathcal J_0(w)\min(|w|,1)$ is $2.77$–$3.17$ (cube) and $3.60$–$3.76$ (ball), bounded uniformly in $L$, as Cor. 8.7 with
    Lemma 7.4 asserts.
- **(F, G) Off-grid minima.** The rows "$\min_{|w|\ge2}\tilde\sigma_1$" and "$\min_{|w|\ge5}\tilde\sigma_1$" of §12.2, and the [numerical]
  remark closing Remark 8.8, are minima over a grid of step $\pi/4$. They overstate the true minima.
  - On $2\le|w|\le3$, the true $\min\tilde\sigma_1$ is $0.020,0.017,0.014,0.012,0.011,0.011$ (cube, $L=2,\dots,64$), against $0.053$–$0.028$ in
    §12.2. For the ball it is $0.0021,0.0056,0.0065,0.0067,0.0069,0.0070$, against $0.004$–$0.013$. The minimum is at $|w|=2$ on an
    axis, or on the diagonal for the ball at $L=2,4$.
  - On $5\le|w|\le6$ ($L\ge8$): $0.76$–$0.82$ (cube) against $0.83$; $0.64$–$0.67$ (ball) against $0.68$–$0.69$.
  - On $1\le|w|\le2$ ($L=16,32,64$): $\min\tilde\sigma_1=1.7$–$1.9\cdot10^{-4}$ (cube) and $1.1\cdot10^{-4}$ (ball), against
    "$\approx10^{-3}$" and "$2\cdot10^{-4}$".
  - On $1\le|w|\le5$: $\min\tilde\sigma_2=0.126$–$0.131$ (cube) and $0.151$–$0.154$ (ball), attained at $|w|=1$, against "$0.15$" and
    "$0.18$". The latter values also contradict the constructor's own near-diagonal row, since $\tilde\sigma_2/|w|^2$ at $|w|=1$ is
    $\tilde\sigma_2$.
  - No proof uses these numbers: Lemma 8.6 claims only $c_3>0$. The sheet text does not quote them. Record fix R4.

### 6.4 Kernel norms

`kernel_l1_audit.py`, `out/kernel_l1_audit.txt`. For the cube I use Gauss–Legendre quadrature between consecutive zeros of the
Dirichlet kernel; for the ball, Riemann sums at $N=8L,16L,32L$.
- Every entry of the constructor's §12.1 table is reproduced to the printed digits:
  - cube, $m=2$: $L^2\|K_L\|_1=27.56,\dots,164.11$ for $L=4,\dots,1024$;
  - cube, $m=3$: the ratio is $54.32,\dots,6.31$;
  - ball, $m=2$: $23.3,\dots,25.6$, stable under grid refinement to $0.05\%$;
  - ball, $m=3$: $111.2,109.6,108.9$.
- Lemma 9.1's bound holds with room: for the cube with $m=2$ and $L=1024$, the value is $164.1$ against the bound $733.5$.

### 6.5 Item 7 of §14

The proposed sentence says "$\operatorname{Var}N/L^2\approx0.13$–$0.16$ for the NS16 ensemble ($4\le L\le64$) and $\approx0.09$–$0.10$ for the
ball cutoff". It is consistent with my independent values: cube $0.126$–$0.157$ and ball $0.092$–$0.101$, fresh seeds included. No
change is needed.

---

## 7. Progress log (Pacific time, from `TZ=America/Los_Angeles date`)

- Mon Dec 21 02:07 AM PST 2026 — file created; constructor_A.md read in full (823 lines).
- Mon Dec 21 02:36 AM PST 2026 — items 1–9 audited by hand. Literature: Rozenshein Thm 1.3 and its proof read, arXiv and OpenAlex
  sweeps done (scripts and title lists copied to `code_audit_A/lit_search/`). Provisional verdicts and fixes F1–F5, R1–R3 saved;
  numerics next.
- Mon Dec 21 03:22 AM PST 2026 — numerics done (§6).
  - Monte Carlo for both cutoffs, $L=4$–$64$.
  - Same-field comparison of the two counters, and a resolution check.
  - Fresh-seed reruns of both Monte Carlo codes; these settle the cube $L=8$ tension.
  - Two-point checks A–G and kernel norms.

  Added R4 (grid minima in §12.2). Corrected the Priya attribution in §4.2. Status set to FINAL.
