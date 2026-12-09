# Blind reconstruction A — heat-smoothing-real (N213), level 1

**Level.** 1: only `blind_statements_A.md` (R1–R9), `NOTE.md` §1–§3, and published sources were read.
`constructor_A.md`, `code_A/` and all audit files were **not** read. Scratch code and outputs: `code_blind_A/` (single thread, `nice -n 10`).

**Sources used (exact statements are quoted in the relevant sections).**
- [St70] E. M. Stein, *Topics in Harmonic Analysis Related to the Littlewood–Paley Theory*, Ann. of Math. Studies 63, Princeton Univ.
  Press, 1970, Chapter III, Theorem 1 (analytic extension of a symmetric diffusion semigroup to $|\arg z|<\frac\pi2(1-|\frac2p-1|)$).
- [St56] E. M. Stein, *Interpolation of linear operators*, Trans. AMS 83 (1956), 482–492 (interpolation of analytic families).
- [LP95] V. A. Liskevich, M. A. Perelmuter, *Analyticity of sub-Markovian semigroups*, Proc. AMS 123 (1995), no. 4, 1097–1104,
  Lemma 2.2 (two-point sector inequality) and the main estimate (1.1) with $c(p)=\frac{|p-2|}{2\sqrt{p-1}}$.
- [IN22] P. Ivanisvili, F. Nazarov, *On Weissler's conjecture on the Hamming cube I*, IMRN 2022, no. 9, 6991–7020, arXiv:1907.11359
  (TeX `data/src/P125/Weissler_V2.tex`), Corollary 1.3 (label `FFR`).
- [EI20] A. Eskenazis, P. Ivanisvili, *Polynomial inequalities on the Hamming cube*, Probab. Theory Related Fields 178 (2020),
  235–287, arXiv:1902.02406 (last arXiv TeX, Sept. 2020, read in `/tmp`). Theorem numbers below are those of the arXiv TeX
  (single global counter): Thm 1 = `thm:reverseheatgeneral`, Thm 4 = `thm:laplaciangeneral`, Thm 10 = `thm:reversebernsteinKconvex`,
  Thm 14 = `thm:laplacianR`.
- [Cl36] J. A. Clarkson, *Uniformly convex spaces*, Trans. AMS 40 (1936), 396–414, Theorem 2 (Clarkson's inequalities).
- [Bo70]/[Be75] Bonami (Ann. Inst. Fourier 20, 1970), Beckner (Ann. of Math. 102, 1975): $\|T_\rho h\|_q\le\|h\|_p$ for
  $1<p\le q<\infty$, $0\le\rho\le\sqrt{(p-1)/(q-1)}$, real or complex $h$ on $\Omega_n$.

## Summary

| | status | constants / discrepancy |
|---|---|---|
| R1 | **proved** | Claimed $\kappa_p,C_p$ reproduced exactly (Stein angle). Better: Liskevich–Perelmuter angle $\varphi_p$. If $V$ is real, a complexification step is needed (Lemma 1.2). |
| R2 | **proved** | Sharp: equality for $g\equiv1$ and $g=w_{[n]}$. |
| R3 | **proved** | (W) with $c'$ on $d\ge\theta n$ gives (C1) with $c=\theta^{-1}\big[1-(1-(c'\theta)^r)^{1/r}\big]\ge c'^r\theta^{r-1}/r$. All four statements are equivalent; directions and constants are in §R3. |
| R4 | **proved** | As stated. |
| R5 | **proved** | As stated (IN Cor. 1.3 covers complex $g$, so also real $g$). |
| R6 | **proved** | As stated, for real or complex $X$; $2^{n-d}$ can be improved to $2^{n-d-1}$ when $d<n$. |
| R7 | **proved** | As stated, for every real or complex Banach space; no K-convexity needed. |
| R8 | **true, in a stronger form** | The supremum equals $n$ exactly once $k\ge k_*(n):=\pi/(2\arcsin n^{-1/2})$, and $k_*(n)<\frac\pi2\sqrt n$. The "$-\frac14$" matches $k\ge k_*-\frac12$. The literal "$(1+o(1))$" with $k<k_*-\frac12$ is supported only by numerics (an exact LP). |
| R9 | **proved** | As stated, for every $\rho>\sqrt{p-1}$. |

No statement was found false.

## 0. Elementary facts used repeatedly

Throughout, $X$ is a real or complex Banach space, $L^p(X)=L^p(\Omega_n;X)$, $p\in[1,\infty]$, $T_s=\sum_S s^{|S|}\widehat{(\cdot)}(S)w_S$ for $s\in\mathbb R$
(so $e^{-t\Delta}=T_{e^{-t}}$).

**(F1) Contraction for $s\in[-1,1]$.** For $s\in[0,1]$, $T_sf(x)=\mathbb E_\eta f(x\eta)$, with $\eta_j$ i.i.d. $\pm1$ and $\mathbb E\eta_j=s$, because
$\mathbb E w_S(x\eta)=s^{|S|}w_S(x)$. So $T_s$ is an average of translations and, by convexity of the norm,
$\|T_sf\|_{L^p(X)}\le\|f\|_{L^p(X)}$. For $s\in[-1,0)$, $T_sf(x)=(T_{|s|}f)(-x)$, so the same bound holds.

**(F2) Top-character isometry.** $M g:=g\,w_{[n]}$ maps $w_S\mapsto w_{S^c}$. It is an isometry of $L^p(X)$ (since $|w_{[n]}|=1$), maps
$\mathcal P^n_k$ (degree $\le k$) onto $\mathcal T^n_{n-k}$, and satisfies $\Delta M=M(n-\Delta)$. Hence $e^{-t\Delta}M=e^{-nt}Me^{t\Delta}$, i.e.
$\|e^{-t\Delta}(g w_{[n]})\|=e^{-nt}\|e^{t\Delta}g\|$, and $\|\Delta(gw_{[n]})\|=\|(n-\Delta)g\|$.

**(F3) Exponential of a bounded operator on an invariant subspace.** If $W$ is $B$-invariant and $\|Bh\|\le b\|h\|$ on $W$, then
$\|e^{tB}h\|\le\sum_j t^j b^j\|h\|/j!=e^{bt}\|h\|$ for $h\in W$, $t\ge0$. **Duhamel:** if $\widehat f(\varnothing)=0$, then
$f=\int_0^\infty e^{-s\Delta}\Delta f\,ds$. Consequently, for any $\Delta$-invariant class, (C2) with $(C,c)$ implies (W) with $c'=c/C$, because
$\|f\|\le\int_0^\infty Ce^{-cds}\|\Delta f\|ds$.

**(F4) Chebyshev via Lagrange interpolation.** Let $m\ge1$, $s_j=\cos(j\pi/m)$ for $j=0,\dots,m$, and let $\ell_j$ be the Lagrange basis on these nodes.

- For $u>1$, $\ell_j(u)=\prod_{i\ne j}(u-s_i)/(s_j-s_i)$ has sign $(-1)^j$: the numerator is positive, and the denominator has exactly $j$
  negative factors. Since $T_m(s_j)=(-1)^j$, it follows that $\sum_j|\ell_j(u)|=\sum_j\ell_j(u)T_m(s_j)=T_m(u)$.
- By the symmetry $s_{m-j}=-s_j$, $\sum_j|\ell_j(u)|=|T_m(u)|$ for all $|u|\ge1$.
- At $u=1=s_0$ the same sign pattern holds for $\ell_j'(1)$, so $\sum_j|\ell_j'(1)|=T_m'(1)=m^2$.

Hence every polynomial $Q$ of degree $\le m$ with values in a (real or complex) Banach space satisfies
$\|Q(u)\|\le|T_m(u)|\max_{[-1,1]}\|Q\|$ for $|u|\ge1$, and $\|Q'(1)\|\le m^2\max_{[-1,1]}\|Q\|$. This is checked to 40 digits in
`code_blind_A/r6_r7_chebyshev_checks.txt`. It is the classical Chebyshev inequality (Borwein–Erdélyi, *Polynomials and Polynomial
Inequalities*, p. 235, as cited in [EI20]); [EI20] derive the same bound via Hahn–Banach and Riesz representation.

## R1 — weak form implies semigroup form

**Status: proved.** No extra hypothesis is needed; if $V$ is a real subspace, Lemma 1.2 is required.

**Lemma 1.1 (contractivity sector).** Let $1<p<\infty$. Then $\|e^{-z\Delta}\|_{L^p_{\mathbb C}\to L^p_{\mathbb C}}\le1$ for $|\arg z|\le\vartheta$, with either

(a) $\vartheta=\theta_p=\pi\min\{\frac1p,\frac1{p'}\}=\frac\pi2(1-|\frac2p-1|)$ (Stein), or

(b) $\vartheta=\varphi_p=\frac\pi2-\arctan\frac{|p-2|}{2\sqrt{p-1}}=\frac\pi2(2-\alpha_p)$ (Liskevich–Perelmuter).

Numerically, $\varphi_p\ge\theta_p$ with equality only at $p=2$ (grid check in `r1_sector_constants.txt`).

*Where the sector comes from.* It is Stein's complex interpolation between two endpoints:
- on $L^2$, $e^{-z\Delta}$ is a normal operator with eigenvalues $e^{-zk}$, $0\le k\le n$, so it is a contraction for every $\operatorname{Re}z\ge0$, i.e. on the
  angle $\pi/2$;
- on $L^1$ and $L^\infty$, it is a contraction only for real $z=t>0$ (Markov property, (F1)), i.e. on the angle $0$.

Interpolating linearly in $1/p$ gives the angle $\frac\pi2\cdot\frac2{p'}=\frac\pi{p'}$ for $p\le2$, and $\frac\pi p$ for $p\ge2$ by duality.
Exact reference: [St70] Chapter III, Theorem 1, applied to the cube heat semigroup. That semigroup is a symmetric diffusion
semigroup in Stein's sense: it contracts every $L^q$ ($1\le q\le\infty$), is self-adjoint on $L^2$, preserves positivity, and fixes $1$.

*Proof of (a) on the cube (finite-dimensional, so no growth conditions arise).*
- Take $1<p<2$, $t>0$ and $\gamma\in[0,\pi/2]$. On the strip $0\le\operatorname{Re}\zeta\le1$ put $S_\zeta=e^{-te^{i\gamma\zeta}\Delta}$. Since
  $\operatorname{Re}(te^{i\gamma\zeta})=te^{-\gamma\operatorname{Im}\zeta}\cos(\gamma\operatorname{Re}\zeta)\ge0$, every eigenvalue of $S_\zeta$ has modulus $\le1$. So
  $\zeta\mapsto S_\zeta$ is entire and bounded on the strip.
- On the line $\operatorname{Re}\zeta=0$ the time is real and positive, so $\|S_{iy}\|_{1\to1}\le1$. On the line $\operatorname{Re}\zeta=1$, $\operatorname{Re}z\ge0$, so
  $\|S_{1+iy}\|_{2\to2}\le1$.
- Stein's theorem for analytic families [St56] gives $\|S_s\|_{p_s\to p_s}\le1$ with $1/p_s=1-s/2$. (Concretely: the three-lines lemma applied
  to $\zeta\mapsto\mathbb E[S_\zeta(f_\zeta)g_\zeta]$, with $f_\zeta=|f|^{p(1-\zeta/2)}\operatorname{sgn}f$ and $g_\zeta=|g|^{p'\zeta/2}\operatorname{sgn}g$.)
- For the given $p$, $s=2/p'$ and $\arg z=\gamma s$ fills $[0,\pi/p']$. Negative angles follow from $e^{-\bar z\Delta}f=\overline{e^{-z\Delta}\bar f}$.
- For $p>2$ use duality: $\mathbb E[(e^{-z\Delta}f)g]=\mathbb E[f\,e^{-z\Delta}g]$.

*Proof of (b) on the cube.*
- Put $Jf=\bar f|f|^{p-2}$. Pairing $x$ with $\sigma_ix$ gives $\mathbb E[(\Delta f)Jf]=\frac14\sum_i\mathbb E[(u_i-v_i)(\bar u_i|u_i|^{p-2}-\bar v_i|v_i|^{p-2})]$,
  where $u_i=f(x)$ and $v_i=f(\sigma_ix)$.
- [LP95, Lemma 2.2] states that each bracket $z$ satisfies $|\operatorname{Im}z|\le\frac{|p-2|}{2\sqrt{p-1}}\operatorname{Re}z$. The constant is sharp: the numerical
  maximum equals it to 8 digits (`r1_sector_constants.txt`).
- Hence, for $|\psi|\le\varphi_p$ and $g_s=e^{-se^{i\psi}\Delta}f$,
  $\frac{d}{ds}\|g_s\|_p^p=-p\operatorname{Re}\big(e^{i\psi}\mathbb E[(\Delta g_s)Jg_s]\big)\le0$, using that $|u|^p$ is $C^1$ for $p>1$.

$\varphi_p$ is also the half-opening angle at $z=1$ of the lens domain of [IN22]: the interior angle is $\pi(2-\alpha_p)$. So it is the sharp
dimension-free angle on the cube.

**Lemma 1.2 (complexification keeps $a$).** Let $V$ be a real $\Delta$-invariant subspace with $\|\Delta f\|_p\ge a\|f\|_p$ on $V$. Then $B=(\Delta|_V)^{-1}$
exists ($V$ is finite-dimensional and $\Delta|_V$ is injective), with $\|B\|\le1/a$. For $f=g+ih\in V_{\mathbb C}$, let $\gamma_1,\gamma_2$ be i.i.d. $N(0,1)$
and $c_p=\mathbb E|\gamma_1|^p$. Since $\gamma_1u+\gamma_2v\sim N(0,u^2+v^2)$ for real $u,v$,
$$\|B_{\mathbb C}f\|_p^p=c_p^{-1}\mathbb E_\gamma\|B(\gamma_1g+\gamma_2h)\|_p^p\le c_p^{-1}a^{-p}\mathbb E_\gamma\|\gamma_1g+\gamma_2h\|_p^p=a^{-p}\|f\|_p^p.$$
So $\|\Delta f\|_p\ge a\|f\|_p$ holds on $V_{\mathbb C}$ (Marcinkiewicz–Zygmund argument). $V_{\mathbb C}$ is invariant under $\Delta$, $(\lambda-\Delta)^{-1}$ and
$e^{-z\Delta}$, all of which are polynomials in $\Delta$ on a finite-dimensional space.

**Lemma 1.3 (resolvent).** Let $\omega=\frac\pi2-\vartheta$ and $\Sigma_\omega=\{|\arg\lambda|\le\omega\}\cup\{0\}$.
- For $\lambda\notin\Sigma_\omega$: $\|(\lambda-\Delta)^{-1}\|_{p\to p}\le1/\operatorname{dist}(\lambda,\Sigma_\omega)$. Proof: for $|\psi|\le\vartheta$ and $\operatorname{Re}\mu>0$,
  $(\mu+e^{i\psi}\Delta)^{-1}=\int_0^\infty e^{-\mu s}e^{-se^{i\psi}\Delta}ds$ has norm $\le1/\operatorname{Re}\mu$. Taking $\mu=-e^{i\psi}\lambda$ and optimizing over $\psi$ gives
  $\sup_{|\psi|\le\vartheta}\operatorname{Re}(-e^{i\psi}\lambda)=\operatorname{dist}(\lambda,\Sigma_\omega)$.
- On $V_{\mathbb C}$ and for $|\lambda|<a$: $(\lambda-\Delta)^{-1}=-B(I-\lambda B)^{-1}$, with norm $\le1/(a-|\lambda|)$.

**Proof of R1 (contour).** $\sigma(\Delta|_{V_{\mathbb C}})\subset[a,n]$. Fix $\eta\in(0,1)$ and $\omega'\in(\omega,\frac\pi2]$, and let $\Gamma$ be the positively oriented boundary of
$\Sigma_{\omega'}\cap\{|\lambda|\ge\eta a\}$: the arc $|\lambda|=\eta a$, $|\arg\lambda|\le\omega'$, and the two rays $se^{\pm i\omega'}$, $s\ge\eta a$. The integrand decays
exponentially on the rays (and the closing arcs at radius $R\to\infty$ contribute $\to0$), so Dunford's calculus gives
$e^{-t\Delta}f=\frac1{2\pi i}\int_\Gamma e^{-t\lambda}(\lambda-\Delta)^{-1}f\,d\lambda$ for $f\in V_{\mathbb C}$. Bound the two pieces:
- **Arc.** Length $2\omega'\eta a$, $|e^{-t\lambda}|\le e^{-t\eta a\cos\omega'}$, resolvent $\le1/((1-\eta)a)$. Contribution $\le A_1e^{-x}$, with
  $A_1=\frac{\omega'\eta}{\pi(1-\eta)}$ and $x:=\kappa at$, $\kappa:=\eta\cos\omega'$.
- **Rays.** Resolvent $\le1/(s\sin(\omega'-\omega))$. Contribution $\le\frac{1}{\pi\sin(\omega'-\omega)}\int_{\eta a}^\infty e^{-ts\cos\omega'}\frac{ds}s=\frac{E_1(x)}{\pi\sin(\omega'-\omega)}$.

So $\|e^{-t\Delta}f\|\le\min\{1,\ A_1e^{-x}+E_1(x)/(\pi\sin(\omega'-\omega))\}\|f\|$. Two regimes:
- For $x\ge1$, use $E_1(x)\le e^{-x}/x\le e^{-x}$.
- For $x\le1$, use the contraction: $\|e^{-t\Delta}f\|\le\|f\|\le e\cdot e^{-x}\|f\|$.

Hence
$$\|e^{-t\Delta}f\|_p\le C\,e^{-\kappa at}\|f\|_p,\qquad \kappa=\eta\cos\omega',\quad C=\max\Big\{e,\ \frac{\omega'\eta}{\pi(1-\eta)}+\frac1{\pi\sin(\omega'-\omega)}\Big\}.$$

**Constants (my values versus the claimed ones).**
- *Claimed recipe.* $\vartheta=\theta_p$, $\eta=\frac12$, $\omega'=\frac\pi2-\frac{\theta_p}2$. This gives $\kappa_p=\frac12\sin\frac{\theta_p}2$ (**equals the claimed value**) and
  $C_p=\max\{e,\ \frac12-\frac{\theta_p}{2\pi}+\frac1{\pi\sin(\theta_p/2)}\}$, which is $\le$ the claimed $\max\{e,\frac12+\frac1{\pi\sin(\theta_p/2)}\}$ (the claim rounds
  the arc term $\omega'/\pi$ up to $\frac12$). **The claimed constants are correct.**
- *Same $\kappa$, sharper $C$.* Keep the exact $E_1$ instead of rounding: $C=\sup_x\min\{e^x,\ A_1+e^xE_1(x)/(\pi\sin(\theta_p/2))\}$. For example, at $p=1.5$ or $3$,
  $C=1.244$ instead of $e$.
- *My preferred values.* Use the sharp angle $\varphi_p$: $\kappa_p=\frac12\sin\frac{\varphi_p}2$ and $C_p=\max\{e,\frac12+\frac1{\pi\sin(\varphi_p/2)}\}$.

| $p$ | claimed $\kappa_p$ | claimed $C_p$ | $\kappa_p$ with $\varphi_p$ | $C_p$ with $\varphi_p$ |
|---|---|---|---|---|
| 1.1 | 0.0712 | 2.737 | 0.1508 | $e$ |
| 1.5 | 0.2500 | $e$ | 0.2887 | $e$ |
| 3 | 0.2500 | $e$ | 0.2887 | $e$ |
| 4 | 0.1913 | $e$ | 0.2500 | $e$ |
| 10 | 0.0782 | $e$ | 0.1581 | $e$ |
| 100 | 0.0079 | 20.77 | 0.0500 | 3.683 |

All values are in `code_blind_A/r1_sector_constants.txt`. For $p\to1$ or $p\to\infty$: $\kappa_p\sim\frac{\pi}{4}\min\{\frac1p,\frac1{p'}\}$ with Stein's angle, versus
$\kappa_p\sim\frac12\min\{\sqrt{p-1},\frac1{\sqrt{p-1}}\}$ with $\varphi_p$.

**(W) $\Leftrightarrow$ (C2).**
- (W) with $c'$ implies (C2): apply R1 to $V=\mathcal T^n_d$ with $a=c'd$. This gives $C=C_p$ and $c=\kappa_pc'$.
- (C2) with $(C,c)$ implies (W) with $c'=c/C$, by (F3).

## R2 — splitting inequality

**Status: proved, sharp.** Write $\Delta=\sum_i(I-E_i)$ and $n-\Delta=\sum_iE_i$, where $E_ig=\frac{g+g\circ\sigma_i}2$ and $(I-E_i)g=\frac{g-g\circ\sigma_i}2$.

*Step 1 (one coordinate).* Apply Clarkson's inequalities [Cl36, Thm 2] to $u=g$ and $v=g\circ\sigma_i$, which satisfy $\|u\|_p=\|v\|_p$. For $p\ge2$ this
is the right half of Clarkson's (3); for $1<p\le2$ it is Clarkson's (4) reversed, divided by $2^{p'}$. Clarkson's proof covers complex scalars
and any measure space:
- for $p\ge2$: $\|\frac{u+v}2\|^p+\|\frac{u-v}2\|^p\le\frac12(\|u\|^p+\|v\|^p)$;
- for $1<p\le2$: $\|\frac{u+v}2\|^{p'}+\|\frac{u-v}2\|^{p'}\le(\frac12\|u\|^p+\frac12\|v\|^p)^{p'/p}$.

In both cases $b_i^r+a_i^r\le\|g\|^r$, where $b_i=\|E_ig\|$ and $a_i=\|(I-E_i)g\|$.

*Step 2 (sum over coordinates).* By the triangle inequality and then Minkowski in $\ell^r(\mathbb R^2)$:
$$\big(\|\Delta g\|^r+\|(n-\Delta)g\|^r\big)^{1/r}\le\Big\|\Big(\sum_ia_i,\sum_ib_i\Big)\Big\|_{\ell^r}\le\sum_i\|(a_i,b_i)\|_{\ell^r}\le n\|g\|.$$

Equality holds for $g\equiv1$ and for $g=w_{[n]}$. The proof works verbatim for complex $g$. Numerically, adversarial maximization of the ratio over
$n\le6$ and $p\in\{1.1,1.5,3,6\}$ gives exactly $1$ (`r2_r4_cube_checks.txt`).

## R3 — weak form implies constant-one form with a loss

**Status: proved.**
- $\|\Delta\|_{p\to p}\le n$ (each $\|I-E_i\|\le1$), so $a\le n$ automatically.
- By R2, for real $f\in\mathcal T^n_d$: $\|(n-\Delta)f\|^r\le n^r\|f\|^r-\|\Delta f\|^r\le(n^r-a^r)\|f\|^r$.
- $\mathcal T^n_d$ (real) is $(n-\Delta)$-invariant, so (F3) gives $\|e^{t(n-\Delta)}f\|\le e^{(n^r-a^r)^{1/r}t}\|f\|$. Hence $\|e^{-t\Delta}f\|\le e^{-\lambda t}\|f\|$ with
  $\lambda=n-(n^r-a^r)^{1/r}$.
- Bernoulli's inequality $(1-y)^{1/r}\le1-y/r$ (for $y\in[0,1]$, $r\ge1$) gives $\lambda\ge a^r/(rn^{r-1})$.

**Constant in (C1) from (W) with $c'$ on $\{d\ge\theta n\}$.** Put $a=c'd$ and $\Phi(y)=1-(1-y^r)^{1/r}$. Then $\lambda/d=h(d/n)$ with $h(x)=\Phi(c'x)/x$.
$\Phi$ is convex with $\Phi(0)=0$, so $h$ is nondecreasing, and the minimum over $d/n\in[\theta,1]$ is at $\theta$:
$$c=\frac{1-(1-(c'\theta)^r)^{1/r}}{\theta}\ \ \ge\ \frac{c'^r\theta^{r-1}}r .$$
(Note $c'\theta\le1$, since $c'd\le n$.) A brute-force minimum of $\lambda/d$ over $n<200$, $d\ge\theta n$ matches this formula
(`r2_r4_cube_checks.txt`).

**Equivalences on the class $\{d\ge\theta n\}$.** Here (B) is the statement $\|\Delta g\|_p\le(1-c_B)n\|g\|_p$ on $\mathcal P^n_k$ for $k\le(1-\theta)n$. By (F2),
$\mathcal P^n_k\leftrightarrow\mathcal T^n_{n-k}$ exactly matches $k\le(1-\theta)n\leftrightarrow d\ge\theta n$.

| implication | constant obtained | needs $\theta$? |
|---|---|---|
| (C1) $c$ $\Rightarrow$ (C2) | $(C,c)=(1,c)$ | no |
| (C2) $(C,c)$ $\Rightarrow$ (W) | $c'=c/C$ | no (F3) |
| (W) $c'$ $\Rightarrow$ (C2) | $(C_p,\kappa_pc')$ | no (R1) |
| (W) $c'$ $\Rightarrow$ (C1) | $c=\theta^{-1}[1-(1-(c'\theta)^r)^{1/r}]$ | **yes** (R3) |
| (W) $c'$ $\Rightarrow$ (B) | $c_B=1-(1-(c'\theta)^r)^{1/r}\ge(c'\theta)^r/r$ | **yes** |
| (B) $c_B$ $\Rightarrow$ (W) | $c'=c_B$ | no |
| (B) $c_B$ $\Rightarrow$ (C1) | $c=1-(1-c_B^r)^{1/r}\ge c_B^r/r$ | no |

Proofs of the (B) rows:
- (W) $\Rightarrow$ (B): for $g\in\mathcal P^n_k$, put $f=gw_{[n]}$. Then $\|(n-\Delta)g\|=\|\Delta f\|\ge c'd\|g\|\ge c'\theta n\|g\|$, and R2 gives
  $\|\Delta g\|\le n(1-(c'\theta)^r)^{1/r}\|g\|$.
- (B) $\Rightarrow$ (W): $\|\Delta f\|=\|(n-\Delta)g\|\ge n\|g\|-\|\Delta g\|\ge c_Bn\|f\|\ge c_Bd\|f\|$.
- (B) $\Rightarrow$ (C1): apply R3 with $a=c_Bn$ and use $\lambda/d\ge\lambda/n$.

So all four statements are equivalent on the class. The only directions that cost a power $r$ and need $\theta$ are (W) $\Rightarrow$ (C1) and
(W) $\Rightarrow$ (B). Off the class, (C1) $\Rightarrow$ (C2) $\Leftrightarrow$ (W) still holds, but (W) $\Rightarrow$ (C1) only yields
$c\approx c'^r(d/n)^{r-1}/r$, which degenerates as $d/n\to0$.

## R4 — top tails, sharp rate

**Status: proved.** By (F2), with $g=fw_{[n]}\in\mathcal P^n_k$ and $k=n-d$, R4 is equivalent to $\|e^{t\Delta}g\|_p\le(K_pe^t)^k\|g\|_p$.
- **$p\ge2$.** Hypercontractivity with $\rho=1/\sqrt{p-1}$ gives $\|e^{t\Delta}g\|_p=\|T_\rho T_\rho^{-1}e^{t\Delta}g\|_p\le\|T_{1/\rho}e^{t\Delta}g\|_2$. This is
  $\le\rho^{-k}e^{kt}\|g\|_2\le(\sqrt{p-1})^ke^{kt}\|g\|_p$.
- **$1<p<2$.** First, the same argument with $q=p'$ gives $\|g\|_{p'}\le(p'-1)^{k/2}\|g\|_2$. Then $\|g\|_2^2\le\|g\|_p\|g\|_{p'}$ gives
  $\|g\|_2\le(p-1)^{-k/2}\|g\|_p$. Hence $\|e^{t\Delta}g\|_p\le\|e^{t\Delta}g\|_2\le e^{kt}\|g\|_2\le(K_pe^t)^k\|g\|_p$.

Then $\|e^{-t\Delta}f\|_p=e^{-nt}\|e^{t\Delta}g\|_p\le K_p^{n-d}e^{-dt}\|f\|_p$. The rate $e^{-dt}$ is attained by $f=w_S$ with $|S|=d$. Random checks
(`r2_r4_cube_checks.txt`) give ratios $\le0.71$ of the bound.

## R5 — top tails, constant one

**Status: proved.**
- $\mathcal P^n_k$ is $\Delta$-invariant and $\|\Delta h\|\le B_p(k)\|h\|$ there (the definition of $B_p(k)$ includes $N=n$). So (F3) gives
  $\|e^{t\Delta}g\|\le e^{B_p(k)t}\|g\|$.
- By (F2), with $k=n-d$: $\|e^{-t\Delta}f\|\le e^{-(n-B_p(n-d))t}\|f\|$.
- If $k\le(n/20)^{1/\alpha_p}$, then $B_p(k)\le10k^{\alpha_p}\le n/2$. So the rate is $\ge n/2\ge d/2$, which is (C1) with $c=\frac12$. The case $k=0$ is trivial.

**Published result used — [IN22, Corollary 1.3]** (verbatim from the TeX): "For all $p>1$, there exists finite $C_p>0$ such that
$\|\Delta f\|_p\le10d^{\alpha_p}\|f\|_p$, $\|\nabla f\|_p\le\dots$ for all $f=\sum_{|S|\le d}a_Sw_S$ and all $n\ge d$." Here
$f:\{-1,1\}^n\to\mathbb C$ and $\alpha_p=1+\frac2\pi\arctan\frac{|p-2|}{2\sqrt{p-1}}$.
- It is stated for complex $f$, so it covers real $g$. For $N<k$, $\mathcal P^N_k=\mathcal P^N_N$, so $B_p(k)\le10k^{\alpha_p}$ holds for all $k\ge1$.
- It is [EI20] Thm 14 (`thm:laplacianR`, $\|\Delta f\|_p\le10d^{2-\theta_p/\pi}\|f\|_p$ with $\theta_p=2\arcsin\frac{2\sqrt{p-1}}p$) extended by [IN22] to all
  $p>1$. Note that $2-\theta_p/\pi=\alpha_p$.

## R6 — top tails, any Banach space

**Status: proved, for real or complex $X$ and $p\in[1,\infty]$.** By (F2), with $g=fw_{[n]}$ of degree $\le k$, $\|e^{-t\Delta}f\|=e^{-nt}\|e^{t\Delta}g\|$.

- **First bound.** $Q(s)=T_sg$ is an $L^p(X)$-valued polynomial of degree $\le k$ in $s$, with $\|Q(s)\|\le\|g\|$ on $[-1,1]$ by (F1). By (F4),
  $\|e^{t\Delta}g\|=\|Q(e^t)\|\le T_k(e^t)\|g\|$. This is [EI20, Thm 1]. Then
  $T_k(x)=\frac{(x+\sqrt{x^2-1})^k+(x-\sqrt{x^2-1})^k}2\le\frac{(a+a^{-1})^k}2=2^{k-1}x^k$, where $a=x+\sqrt{x^2-1}$.
  So $\|e^{-t\Delta}f\|\le2^{k-1}e^{-(n-k)t}\|f\|\le2^{n-d}e^{-dt}\|f\|$.
- **Second bound.** By (F4), $\Delta g=Q'(1)$ satisfies $\|\Delta g\|\le k^2\|g\|$. This is [EI20, Thm 4]. Then (F3) gives $\|e^{t\Delta}g\|\le e^{k^2t}\|g\|$, hence
  $e^{-(n-k^2)t}$. (Alternatively, $T_k(e^t)\le e^{k^2t}$ [EI20, Remark after Thm 1].)
- The case $k=0$ is an identity.

**Published results (verbatim, [EI20] arXiv TeX; "all Banach spaces ... over the field of complex numbers").**
- *Theorem 1.* "Fix $n,d\in\mathbb N$ with $d\in\{1,\dots,n\}$ and let $(X,\|\cdot\|_X)$ be a Banach space. For every $p\in[1,\infty]$ and every
  function $f:\{-1,1\}^n\to X$ of degree at most $d$, we have $\|e^{-t\Delta}f\|_{L_p(X)}\ge\frac1{T_d(e^t)}\|f\|_{L_p(X)}$ for all $t\ge0$." This is
  equivalent to $\|e^{t\Delta}g\|\le T_d(e^t)\|g\|$, which is the form proved in their text.
- *Theorem 4.* "Fix $n,d\in\mathbb N$ with $d\in\{1,\dots,n\}$ and let $(X,\|\cdot\|_X)$ be a Banach space. For every $p\in[1,\infty]$ and every
  function $f:\{-1,1\}^n\to X$ of degree at most $d$, we have $\|\Delta f\|_{L_p(X)}\le d^2\|f\|_{L_p(X)}$."

Since [EI20] assume complex scalars, I give the field-free proof (F4) above, so R6 also holds for real $X$. Random $\ell^\infty_5$- and
$\ell^1_5$-valued checks never exceed the bound; the ratio is $\approx1$ only when $k=1$ and $t\to0$, where the bound $e^{-(n-1)t}$ is sharp
(`r6_r7_chebyshev_checks.txt`).

## R7 — narrow spectrum, any Banach space

**Status: proved, for real or complex $X$ and $p\in[1,\infty]$.**

*Setup.* Fix $\rho=e^{-t}\in(0,1)$; $t=0$ is trivial because $T_m(3)\ge1$. Write $T_sf=s^dQ(s)$ with $Q(s)=\sum_{j=0}^ms^jf_{d+j}$, a polynomial of degree $\le m$.

*Bound on an interval.* For $s\in[\sqrt\rho,1]$, (F1) gives $\|Q(s)\|=s^{-d}\|T_sf\|\le\rho^{-d/2}\|f\|$.

*Evaluation outside the interval.* The affine map of $[\sqrt\rho,1]$ onto $[-1,1]$ sends $\rho$ to $-(1+2\sqrt\rho)$: with $\sigma=\sqrt\rho$,
$(2\sigma^2-1-\sigma)/(1-\sigma)=-(1+2\sigma)$. So (F4) gives $\|Q(\rho)\|\le T_m(1+2\sqrt\rho)\rho^{-d/2}\|f\|\le T_m(3)\rho^{-d/2}\|f\|$, using that $T_m$
is increasing on $[1,\infty)$.

*Conclusion.* $\|e^{-t\Delta}f\|=\rho^d\|Q(\rho)\|\le T_m(3)e^{-dt/2}\|f\|$. Since $\Delta f$ has the same spectral support, (F3) Duhamel gives
$\|f\|\le\int_0^\infty T_m(3)e^{-ds/2}\|\Delta f\|ds$, i.e. $\|\Delta f\|\ge\frac d{2T_m(3)}\|f\|$. The "hence" part needs $d\ge1$.

**Published result used.** Only Chebyshev's inequality (F4) and the method of [EI20, proof of Thm 1]; no K-convexity.

**Comparison: [EI20, Thm 10]** (verbatim): "Let $(X,\|\cdot\|_X)$ be a K-convex Banach space. For every $p\in(1,\infty)$ there exists
$c(p,X)\in(0,\infty)$ such that for every $n,d,m\in\mathbb N$ with $d+m\le n$ and every function $f:\{-1,1\}^n\to X$ of degree at most $d+m$
which is also in the $d$-th tail space, we have $\|\Delta f\|_{L_p(X)}\ge c(p,X)\frac dm\|f\|_{L_p(X)}$."
- R7 is weaker in $m$, since $T_m(3)\sim\frac12(3+2\sqrt2)^m$.
- But R7 holds for every Banach space, every $p\in[1,\infty]$, with an explicit constant, and gives the semigroup form (C2) for bounded $m$.

Random vector-valued checks give observed/bound $\le0.33$ for $m\ge1$.

## R8 — the $L^\infty$ Bernstein constant

**Status: true; proved in a stronger form under the natural reading. Reading caveat below.**

**Exact reduction.** Let $B_\infty(n,k)=\sup\|\Delta g\|_\infty/\|g\|_\infty$ over $\mathcal P^n_k$. Clearly $B_\infty\le n$, since $\|D_i\|_{\infty\to\infty}\le1$. Reduce to symmetric functions in two steps:
- Translate so that the maximum of $|\Delta g|$ is at $\mathbf 1$: $x\mapsto g(xx_0)$ commutes with $\Delta$.
- Average over coordinate permutations. Both steps preserve the degree and $\|g\|_\infty$.

So $g(x)=G(|x|)$, where $|x|$ is the number of $-1$'s and $\deg G\le k$; symmetric multilinear polynomials of degree $\le k$ are exactly
polynomials of degree $\le k$ in $|x|$ (Krawtchouk basis). Since $\Delta g(\mathbf 1)=\frac n2(G(0)-G(1))$,
$$B_\infty(n,k)=\tfrac n2\,M(n,k),\qquad M(n,k)=\max\{G(0)-G(1):\ \deg G\le k,\ |G(j)|\le1,\ j=0,\dots,n\},$$
which is a finite LP.

**Construction.** For $k\ge k_*(n):=\frac{\pi}{2\arcsin(n^{-1/2})}$, put $\lambda=\frac{2}{1-\cos(\pi/k)}$; then $\lambda\ge n$. Let $G(x)=T_k(1-2x/\lambda)$.
- On $[0,n]$ the argument lies in $[-1,1]$, so $|G|\le1$.
- $G(0)=1$ and $G(1)=T_k(\cos\frac\pi k)=-1$.

Hence **$B_\infty(n,k)=n$ exactly**. Note that $k_*(n)=\frac\pi2\sqrt n-\frac{\pi}{12\sqrt n}+O(n^{-3/2})<\frac\pi2\sqrt n$, so this holds for every $k\ge\frac\pi2\sqrt n$.

**Below $k_*$.** Taking $\lambda=n$ gives $B_\infty(n,k)\ge n-n\sin^2\!\big((k_*-k)\arcsin n^{-1/2}\big)$. For $k\ge k_*-\frac12$ this is
$\ge n-\frac1{2(1+\sqrt{1-1/n})}=n-\frac14-O(1/n)$. This is exactly the claimed $n-\frac14-o(1)$, so the claim's $\frac14$ presumably comes from rounding
$k$ to the nearest integer to $k_*$.

**Discrepancy and reading caveat.**
- (i) Under the reading "$k\ge\frac\pi2\sqrt n$" (or "$k\ge k_*-\frac12$"), R8 holds rigorously, and with $k\ge k_*$ the loss $\frac14$ is unnecessary.
- (ii) Under the literal reading "$k\ge\frac\pi2\sqrt n(1+o(1))$" with a negative $o(1)$ such that $|o(1)|\sqrt n\to\infty$, my construction does not suffice. The exact LP
  (`code_blind_A/r8_linf_bernstein_lp.txt`, `r8_threshold.txt`) shows $B_\infty(n,k)=n$ already for $k\ge k_{\min}(n)$ with
  $k_{\min}/\sqrt n=1.40,1.35,1.333,1.325,1.32,1.314,1.311$ at $n=100,400,900,1600,2500,4900,8100$, i.e. well below $\pi/2\approx1.571$.
  Two LP certificates were rechecked at 40 digits ($n=400,k=27$ and $n=900,k=40$ give ratio $n$ to $10^{-14}$). So R8 is
  **numerically** true under reading (ii) as well, but I have no proof for $k<k_*-\frac12$.

## R9 — barrier for the $L^p\to L^2$ route

**Status: proved (for every $\rho>\sqrt{p-1}$; no restriction $\rho\le1$ is needed).**

*Example.* Let $f=w_{[d]}\prod_{i=d+1}^n(1+ax_i)\in\mathcal T^n_d$, since every monomial contains $w_{[d]}$. Then $|w_{[d]}|=1$ and
$T_\rho f=\rho^dw_{[d]}\prod_{i>d}(1+\rho ax_i)$, so
$$\frac{\|T_\rho f\|_2}{\|f\|_p}=\rho^d\,\phi(a)^{n-d},\qquad \phi(a)=\frac{(1+\rho^2a^2)^{1/2}}{\big(\frac{(1+a)^p+(1-a)^p}2\big)^{1/p}}=1+\frac{\rho^2-(p-1)}2a^2+O(a^4).$$

*Conclusion.* If $\rho^2>p-1$, then $\phi(a)>1$ for small $a>0$, and the ratio tends to $\infty$ as $n\to\infty$ with $d$ fixed.

Brute force matches the closed form to 10 digits (`r2_r4_cube_checks.txt`). Conversely, for $\rho\le\sqrt{p-1}$ the ratio is $\le1$ by
hypercontractivity, so the threshold is exact.

## Files
- `code_blind_A/r1_sector_constants.py` (+`.txt`): angles $\theta_p,\varphi_p$, contour constants, sharpness of the [LP95] two-point inequality.
- `code_blind_A/r2_r4_cube_checks.py` (+`.txt`): Clarkson, R2 adversarial maximization, R3 constant, R4 and R9 brute force.
- `code_blind_A/r6_r7_chebyshev_checks.py` (+`.txt`): Lagrange/Chebyshev identities, $T_k$ bounds, vector-valued R6/R7 checks.
- `code_blind_A/r8_linf_bernstein_lp.py`, `r8_threshold.py` (+`.txt`): exact LP for $B_\infty(n,k)$ and the threshold.

Numerics are evidence only. Every "proved" above rests on the written argument, not on the code.
