STATUS (2026-12-08, constructor A, complete for this pass): claims full proofs of S1 (Theorem 2) and S1' (Theorem 1) of NOTE.md, plus the boundary-regime Corollary 3. All [proved] claims are audit pending; literature check pending.

# Constructor A — N077 (P067-Q7): Tsirelson's moderate deviations under t/r → 0

## 0. Results and strategy

Notation is that of `NOTE.md` §2: $\hat F=e^{-|z|^2/2}F$, $K(z,w)=\mathbb E\hat F(z)\overline{\hat F(w)}$, $|K(z,w)|=e^{-|z-w|^2/2}$,
$\bar u=\log|\hat F|+\frac\gamma2$, $h\in C^2_0(\mathbb C)$ real, $h\not\equiv0$, $\operatorname{supp}h\subset D(0,R_0)$, $G=\|\Delta h\|_\infty$,
$g=g_r=\Delta h(\cdot/r)$, $X_r=\int g_r\bar u\,dm=2\pi r^2\bar n(r,h)$, $V_r=\operatorname{Var}X_r$, $\sigma_X^2=\pi\zeta(3)/4$,
$s_h:=\sigma_X\|\Delta h\|_2>0$, $Z_r=X_r/(s_hr)=r\bar n(r,h)/(\sigma\|\Delta h\|_2)$.

**Theorem 1 (linear response without logarithms).** [proved] For every $\eta>0$ there are $\lambda_1>0$ and $r_1<\infty$ (depending on
$h,\eta$) such that for all $r\ge r_1$ and all real $\lambda$ with $0<|\lambda|\le\lambda_1$,
$$\Bigl|\frac{\log\mathbb E e^{\lambda X_r}}{\frac{\lambda^2}2V_r}-1\Bigr|\le\eta .$$
Since $V_r/r^2\to s_h^2$, this gives $\lim_{r\to\infty,\ \lambda\to0}\frac{1}{\lambda^2r^2}\log\mathbb Ee^{\lambda X_r}=\frac{\sigma_X^2}2\|\Delta h\|_2^2$ with no
relation between $\lambda$ and $r$, i.e. Tsirelson V (1.5) without "$\lambda\log^2r\to0$".

**Theorem 2 (answer to P067-Q7).** [proved] For every function $t=t(r)>0$ with $t(r)/r\to0$ as $r\to\infty$,
$$\log\mathbb P\bigl\{r\,\bar n(r,h)>t\sigma\|\Delta h\|_2\bigr\}=(1+o(1))\log\bar\Phi(t),\qquad
\log\mathbb P\bigl\{r\,\bar n(r,h)<-t\sigma\|\Delta h\|_2\bigr\}=(1+o(1))\log\bar\Phi(t).$$
So in Theorem 1.4 of the ICM survey the assumption $t\log^2r/r\to0$ can be replaced by $t/r\to0$. This also answers Problem 7.4
("The intermediate range") of `paper/gef-deviations` (TeX l. 746–748) affirmatively.

**Corollary 3 (the boundary regime $t=\kappa r$).** [proved] With $c_\pm(\kappa)=\liminf_r r^{-2}(-\log\mathbb P\{\pm Z_r>\kappa r\})$ and
$C_\pm(\kappa)=\limsup_r r^{-2}(-\log\mathbb P\{\pm Z_r>\kappa r\})$: $\lim_{\kappa\downarrow0}c_\pm(\kappa)/\kappa^2=\lim_{\kappa\downarrow0}C_\pm(\kappa)/\kappa^2=\frac12$.
In the units of `paper/gef-deviations` ($\mathbb P\{\pm r\bar n>\kappa r\}$) the constants are $\sim\kappa^2/(2\sigma^2\|\Delta h\|_2^2)$; this
removes the factor $\log(e/\kappa)$ in Theorem 1.1(b) there and answers its Problem 7.2 ("Small $\kappa$", TeX l. 738–740) affirmatively.

**Strategy (why no logarithm appears).** Bernstein blocks of side $L=\lambda^{-1/2}$ separated by corridors of width
$w=\sqrt{24\log(1/\lambda)}$. Three ingredients, all uniform in $r$:
1. *Regularization.* Replace $\log|v|$ by $\psi_\varepsilon(v)=\frac12\log(|v|^2+\varepsilon^2)$, $\varepsilon=\lambda$. The error
   $-\frac12\int g\log(1+\varepsilon^2/|\hat F|^2)$ is tiny in exponential moments (Lemma 3(b)).
2. *Decoupling by Gaussian interpolation.* Interpolate between $\hat F$ and a field whose restrictions to different blocks are
   independent copies. The derivative only involves cross-block covariances ($\le e^{-w^2/2}$) and first derivatives of $\psi_\varepsilon$
   ($\le1/(2\varepsilon)$), so no tilted negative moments of $\hat F$ are needed (Lemma 5).
3. *A-priori bounds* for the corridors and the regularization error, via Jensen's inequality over a lattice cell and the
   Gaussian density bound for lattice values (both from `paper/gef-deviations`), with lattice spacing
   $\ell=\sqrt{6\log(1/\lambda)}$, so that the Gram-matrix defect $\varepsilon_\ell\le4.05\lambda^3$ is negligible (Lemma 3(a)).

Every error is $\lambda^2r^2\cdot o_{\lambda\to0}(1)$, with $o(1)$ depending on $\lambda$ only. The $\log^2r$ in Tsirelson's theorem comes
from his general hierarchical scheme for arbitrary splittable fields (NOTE §3). It is not an obstruction for the GEF.

## 1. Standard facts used (with exact hypotheses)

- (F1) *Identity.* For every $r>0$, a.s., $X_r=2\pi r^2(n(r,h)-\frac{r^2}\pi\int h)=\int g_r\bar u\,dm$; $\mathbb E|X_r|<\infty$, $\mathbb EX_r=0$
  [cited: `paper/gef-deviations/main.tex` Lemma 2.2 (lem:identity), with $u+\frac\gamma2=\bar u$].
- (F2) *One point, invariance.* $|\hat F(z)|^2\sim\mathrm{Exp}(1)$, $\mathbb E\bar u(z)=0$; the law of $(|\hat F(z+z_0)|)_{z}$ equals that of
  $(|\hat F(z)|)_z$ [cited: ibid. Lemma 2.1]. Hence $\mathbb E\Psi(\hat F(z))$ does not depend on $z$ for radial $\Psi$.
- (F3) *Covariance.* $\mathrm{Cov}(\bar u(z),\bar u(w))=k(z-w)$, $k(y)=\frac14\mathrm{Li}_2(e^{-|y|^2})=\frac14\sum_{n\ge1}n^{-2}e^{-n|y|^2}$
  [cited: Nazarov–Sodin, IMRN 2011, arXiv:1003.4251, Lemma `lemma_covar` (TeX `data/src/P064/main.tex` l. 509–530): for
  standard complex Gaussians with $|\mathbb E\zeta_1\bar\zeta_2|=\rho$, $\mathbb E(\log|\zeta_1|-c_0)(\log|\zeta_2|-c_0)=\frac14\sum_\alpha\rho^{2\alpha}/\alpha^2$].
  Consequences: $0\le k(y)\le\frac{\pi^2}{24}e^{-|y|^2}$ (as $\mathrm{Li}_2(x)\le x\,\mathrm{Li}_2(1)$ on $[0,1]$), and
  $\int k\,dm=\frac\pi4\int_0^\infty\mathrm{Li}_2(e^{-s})ds=\frac\pi4\zeta(3)=\sigma_X^2$ (also checked numerically, `code_A/check_constants.py`).
  For bounded $f$ with compact support, $X_f:=\int f\bar u\,dm$ satisfies $\operatorname{Var}X_f=\iint f(z)f(w)k(z-w)\le\|f\|_\infty^2\,m(\operatorname{supp}f)\,\sigma_X^2$.
- (F4) *Variance asymptotics.* $V_r=r^2\iint\Delta h(x)\Delta h(x+y/r)k(y)\,dm(x)dm(y)$; the inner integral tends to $\|\Delta h\|_2^2$ for each
  $y$ (uniform continuity of $\Delta h$) and is bounded by $\|\Delta h\|_2^2$; dominated convergence ($k\in L^1$) gives $V_r/r^2\to s_h^2$.
  $s_h>0$ since $h\not\equiv0$ forces $\Delta h\not\equiv0$. Fix $r_0\ge1$ with $V_r\ge\frac12s_h^2r^2$ for $r\ge r_0$.
- (F5) *Lattice Gram matrices* [cited: gef-deviations Lemma 3.4(a)]. For $\ell\ge3$, $y\in\mathbb C$ and distinct $z_1,\dots,z_N\in y+\ell\mathbb Z^2$,
  the covariance matrix $\Sigma=(K(z_j,z_k))$ of $(\hat F(z_j))_j$ has unit diagonal and all eigenvalues in $[1-\varepsilon_\ell,1+\varepsilon_\ell]$,
  where $\varepsilon_\ell=\sum_{m\in\mathbb Z^2\setminus0}e^{-\ell^2|m|^2/2}\le4.05e^{-\ell^2/2}$, and $\varepsilon_3\le0.045$ (Gershgorin). Numerically
  $\varepsilon_\ell e^{\ell^2/2}\in[4.000,4.045]$ for $\ell\ge3$.
- (F6) *Density bound* [cited: gef-deviations Lemma 3.2; same proof]. If $V\in\mathbb C^N$ is centred circular Gaussian with unit
  diagonal covariance with eigenvalues in $[\nu_-,\nu_+]$, $\nu_->0$, then for all Borel $f_j\ge0$:
  $\mathbb E\prod_jf_j(V_j)\le(\nu_+/\nu_-)^N\prod_j\mathbb Ef_j(\sqrt{\nu_+}\zeta)$. (Density $\le\pi^{-N}\nu_-^{-N}e^{-|v|^2/\nu_+}$.)
  With (F5): $\nu_\pm=1\pm\varepsilon_\ell$ and $(\nu_+/\nu_-)^N\le e^{3\varepsilon_\ell N}$ (as $\log\frac{1+x}{1-x}\le\frac{2x}{1-x^2}\le3x$ for $x\le0.045$).
- (F7) *Gaussian interpolation (smart path)* [cited: M. Talagrand, *Mean field models for spin glasses I*, Springer 2011, Lemma 1.3.1;
  J.-P. Kahane 1986]. Let $Y^0,Y^1$ be independent centred Gaussian vectors in $\mathbb R^n$ with covariances $C^0,C^1$,
  $Y_s=\sqrt sY^1+\sqrt{1-s}Y^0$, and $f\in C^2(\mathbb R^n)$ such that $f$ and its derivatives of order $\le2$ have moderate growth
  ($|\partial^\alpha f(y)|e^{-a|y|^2}\to0$ for every $a>0$; polynomial growth suffices). Then
  $\frac{d}{ds}\mathbb Ef(Y_s)=\frac12\sum_{a,b}(C^1_{ab}-C^0_{ab})\,\mathbb E\,\partial_a\partial_bf(Y_s)$ on $(0,1)$, and $s\mapsto\mathbb Ef(Y_s)$ is
  continuous on $[0,1]$.
- (F8) *Kolmogorov–Rozanov* [cited: A. N. Kolmogorov, Yu. A. Rozanov, Theory Probab. Appl. 5 (1960) 204–208]: for jointly Gaussian
  families the maximal correlation of the generated $\sigma$-algebras equals that of their closed linear spans. For
  $(\Re\hat F(z),\Im\hat F(z))$ and $(\Re\hat F(w),\Im\hat F(w))$ the cross-covariance is $\frac12\bigl(\begin{smallmatrix}\Re K&-\Im K\\ \Im K&\Re K\end{smallmatrix}\bigr)$
  up to the sign convention of $\Im K$ (with $K=K(z,w)$) and the auto-covariances are $\frac12I$, so the maximal linear correlation is $|K(z,w)|$. Hence
  $|\mathrm{Cov}(\Psi_1(\hat F(z)),\Psi_2(\hat F(w)))|\le e^{-|z-w|^2/2}\sqrt{\operatorname{Var}\Psi_1(\zeta)\operatorname{Var}\Psi_2(\zeta)}$ for Borel $\Psi_i$ with $\Psi_i(\zeta)\in L^2$.
- (F9) *Gärtner–Ellis* [cited: Dembo–Zeitouni, *Large deviations techniques and applications*, 2nd ed., Thm 2.3.6: if
  $\Lambda(\theta)=\lim\epsilon\log\mathbb Ee^{\theta Y_\epsilon/\epsilon}$ exists in $\mathbb R$ for all $\theta\in\mathbb R$ and is differentiable, then $Y_\epsilon$
  satisfies the LDP with speed $1/\epsilon$ and rate $\Lambda^*$]. *Curtiss's theorem*: convergence of moment generating functions on a
  neighbourhood of $0$ implies convergence in law. *Pólya*: convergence in law to a continuous law is uniform in the argument.
- (F10) $\phi(x)=\log\Gamma(1+x)+\gamma x\in[0,\zeta(2)x^2]$ for $|x|\le\frac12$ [cited: gef-deviations Lemma 2.4; numerically
  $\max\phi/(\zeta(2)x^2)=0.69$ there]; $\mathbb E|\zeta|^\beta=\Gamma(1+\beta/2)$ for $\beta>-2$.

## 2. A-priori bounds

Throughout, $\rho_\varepsilon(v):=\log(1+\varepsilon^2/|v|^2)\ge0$ and $\psi_\varepsilon(v):=\frac12\log(|v|^2+\varepsilon^2)$, so
$\log|v|=\psi_\varepsilon(v)-\frac12\rho_\varepsilon(v)$. For bounded measurable $f$ with compact support put
$$X_f:=\int f\,\bar u\,dm,\qquad R^\varepsilon_f:=-\frac12\int f\,\rho_\varepsilon(\hat F)\,dm,\qquad X^\varepsilon_f:=\int f\,(\psi_\varepsilon(\hat F)+\tfrac\gamma2)\,dm=X_f-R^\varepsilon_f .$$
All three integrals converge absolutely a.s. ($\mathbb E|\bar u(z)|$, $\mathbb E\rho_\varepsilon(\hat F(z))$, $\mathbb E|\psi_\varepsilon(\hat F(z))|$ are finite constants).
For a bounded Borel set $A$ and $\ell>0$ let $N_\ell(A):=\sup_{y\in\mathbb C}\#\bigl(A\cap(y+\ell\mathbb Z^2)\bigr)$. Since the cells $z+[0,\ell)^2$,
$z\in A\cap(y+\ell\mathbb Z^2)$, are disjoint subsets of $A+[0,\ell)^2$, $N_\ell(A)\le m(A+[0,\ell)^2)/\ell^2$.

**Lemma 1 (one-site facts).** [proved] Let $X\sim\mathrm{Exp}(1)$, $0<\varepsilon\le\frac12$, $0<a\le\frac14$. Then
(a) $c_\varepsilon:=\mathbb E\log(1+\varepsilon^2/X)\le\varepsilon^2(2\log\frac1\varepsilon+2)$; (b) $\mathbb E\log^2(1+\varepsilon^2/X)\le5\varepsilon^2$;
(c) $\log\mathbb E(1+a/X)^{1/2}\le a(\frac12\log\frac1a+2.07)$; (d) $|\partial_{x_i}\psi_\varepsilon(x)|\le\frac1{2\varepsilon}$ on $\mathbb R^2\cong\mathbb C$;
(e) $|\psi_\varepsilon(v)|\le\log\frac1\varepsilon+\frac12|v|^2$.

*Proof.* Let $E_1(a)=\int_a^\infty e^{-x}x^{-1}dx\le\log\frac1a+E_1(1)\le\log\frac1a+0.22$ for $a\le1$.
(a) On $\{X\ge\varepsilon^2\}$, $\log(1+\varepsilon^2/X)\le\varepsilon^2/X$; on $\{X<\varepsilon^2\}$, $1+\varepsilon^2/X\le2\varepsilon^2/X$. So
$c_\varepsilon\le\varepsilon^2E_1(\varepsilon^2)+\int_0^{\varepsilon^2}\log(2\varepsilon^2/x)dx\le\varepsilon^2(2\log\frac1\varepsilon+0.22)+\varepsilon^2(1+\log2)$.
(b) Similarly $\le\varepsilon^4\int_{\varepsilon^2}^\infty x^{-2}dx+\varepsilon^2\int_0^1\log^2(2/u)du=\varepsilon^2(1+\log^22+2\log2+2)\le4.87\varepsilon^2$.
(c) On $\{X\ge a\}$ use $(1+x)^{1/2}\le1+x/2$; on $\{X<a\}$, $(1+a/X)^{1/2}\le(2a/X)^{1/2}$. Then
$\mathbb E(1+a/X)^{1/2}\le e^{-a}+\frac a2E_1(a)+\sqrt{2a}\int_0^ax^{-1/2}dx\le1-0.875a+\frac a2(\log\frac1a+0.22)+2\sqrt2a$
(using $e^{-a}\le1-a+a^2/2\le1-0.875a$ for $a\le\frac14$), i.e. $\le1+a(\frac12\log\frac1a+2.064)$; take logarithms.
(d) $|\partial_{x_i}\psi_\varepsilon|=|x_i|/(|x|^2+\varepsilon^2)\le|x|/(2\varepsilon|x|)$. (e) $\log\varepsilon\le\psi_\varepsilon(v)\le\frac12\log(1+|v|^2)\le\frac12|v|^2$. ∎
(Numerical check of (a)–(c): `code_A/check_constants.py`; e.g. $\varepsilon=0.01$: $c_\varepsilon=9.6\cdot10^{-4}$ vs bound $1.12\cdot10^{-3}$.) [numerical]

**Lemma 2 (Jensen over a lattice cell).** [proved; = gef-deviations Lemma 3.1 with a general integrand] Let $f$ be bounded
measurable with compact support, $\Psi:\mathbb C\to[-\infty,\infty)$ Borel, finite on $\mathbb C\setminus\{0\}$, with $\int|f||\Psi(\hat F)|dm<\infty$ a.s.,
and $Y:=\int f\Psi(\hat F)dm$. Then for $\ell>0$, $\theta\in\mathbb R$:
$\ \mathbb Ee^{\theta Y}\le\sup_{y\in[0,\ell)^2}\mathbb E\exp\bigl(\theta\ell^2\sum_{k\in\mathbb Z^2}f(y+\ell k)\Psi(\hat F(y+\ell k))\bigr)$.

*Proof.* Let $Q=[0,\ell)^2$ and $S(y)=\sum_kf(y+\ell k)\Psi(\hat F(y+\ell k))$ (finitely many nonzero terms). A.s. $\hat F\not\equiv0$ has countably
many zeros, so $S(y)$ is finite for $y$ outside a countable set; $\int_Q|S|\le\int|f||\Psi(\hat F)|<\infty$ and $Y=\int_QS\,dm$ (the plane is the disjoint
union of the $Q+\ell k$). Thus $\theta Y$ is the average of $\theta\ell^2S$ for the probability $\ell^{-2}m|_Q$; Jensen for $\exp$ and Tonelli
(joint measurability from the continuity of $\hat F$) give $\mathbb Ee^{\theta Y}\le\ell^{-2}\int_Q\mathbb Ee^{\theta\ell^2S(y)}dm(y)\le\sup_y\mathbb Ee^{\theta\ell^2S(y)}$. ∎

**Lemma 3 (a-priori exponential moments).** [proved] Let $|f|\le M$, $f=0$ outside a bounded Borel set $A$, $\ell\ge3$, $N=N_\ell(A)$.
(a) If $|\theta|\ell^2M\le\frac12$: $\ \log\mathbb Ee^{\theta X_f}\le N\bigl[3\varepsilon_\ell+\frac{\zeta(2)}4\theta^2\ell^4M^2+\frac{\varepsilon_\ell}2|\theta|\ell^2M\bigr]$.
(b) If $0<\varepsilon\le\frac12$ and $|\theta|\ell^2M\le1$: $\ \log\mathbb Ee^{\theta R^\varepsilon_f}\le N\bigl[3\varepsilon_\ell+|\theta|\ell^2M\varepsilon^2(\log\frac1\varepsilon+2.1)\bigr]$.

*Proof.* (a) Lemma 2 with $\Psi=\log|\cdot|+\frac\gamma2$. Fix $y$; let $z_1,\dots,z_n$ ($n\le N$) be the points of $A\cap(y+\ell\mathbb Z^2)$, $V_j=\hat F(z_j)$,
$\beta_j=\theta\ell^2f(z_j)\in[-\frac12,\frac12]$. By (F5)–(F6) with $f_j(v)=|v|^{\beta_j}$ and (F10):
$$\mathbb Ee^{\theta\ell^2S(y)}=e^{\frac\gamma2\sum\beta_j}\mathbb E\prod_j|V_j|^{\beta_j}\le e^{3\varepsilon_\ell n}\prod_j\nu_+^{\beta_j/2}\Gamma(1+\tfrac{\beta_j}2)e^{\gamma\beta_j/2}
=e^{3\varepsilon_\ell n}\exp\sum_j\bigl[\phi(\tfrac{\beta_j}2)+\tfrac{\beta_j}2\log\nu_+\bigr],$$
and $\phi(\beta_j/2)\le\frac{\zeta(2)}4\beta_j^2\le\frac{\zeta(2)}4\theta^2\ell^4M^2$, $\frac{\beta_j}2\log\nu_+\le\frac{|\beta_j|}2\varepsilon_\ell$.
(b) Lemma 2 with $\Psi=-\frac12\rho_\varepsilon$. With $b_j=-\theta\ell^2f(z_j)/2\in[-\frac12,\frac12]$, (F6) gives
$\mathbb E\exp\sum_jb_j\rho_\varepsilon(V_j)\le e^{3\varepsilon_\ell n}\prod_j\mathbb Ee^{b_j\rho_\varepsilon(\sqrt{\nu_+}\zeta)}$. If $b_j\le0$ the factor is $\le1$. If
$0<b_j\le\frac12$: $b\mapsto\log\mathbb Ee^{b\rho}$ is convex and vanishes at $0$, so $\log\mathbb Ee^{b_j\rho}\le2b_j\log\mathbb Ee^{\rho/2}$; and
$\rho_\varepsilon(\sqrt{\nu_+}\zeta)=\log(1+a/|\zeta|^2)$ with $a=\varepsilon^2/\nu_+\le\varepsilon^2\le\frac14$. By Lemma 1(c) and monotonicity of $a\log\frac1a$ on
$(0,e^{-1})$: $\log\mathbb Ee^{b_j\rho}\le b_j(a\log\frac1a+4.14a)\le2b_j\varepsilon^2(\log\frac1\varepsilon+2.07)\le|\theta|\ell^2M\varepsilon^2(\log\frac1\varepsilon+2.07)$. ∎

**Lemma 4 (variances).** [proved] For $|f|\le M$ supported in $A$: (a) $\operatorname{Var}X_f\le M^2m(A)\sigma_X^2$;
(b) $\operatorname{Var}R^\varepsilon_f\le\frac{5\pi}2M^2m(A)\varepsilon^2\le8M^2m(A)\varepsilon^2$; (c) $\mathbb ER^\varepsilon_f=-\frac{c_\varepsilon}2\int f\,dm$, $\mathbb EX_f=0$.

*Proof.* (a) is (F3). (b) $\operatorname{Var}R^\varepsilon_f=\frac14\iint f(z)f(w)\mathrm{Cov}(\rho_\varepsilon(\hat F(z)),\rho_\varepsilon(\hat F(w)))$; by (F8) and Lemma 1(b),
$|\mathrm{Cov}|\le5\varepsilon^2e^{-|z-w|^2/2}$, and $\int e^{-|y|^2/2}dm=2\pi$. (c) (F2). ∎

## 3. Decoupling of separated blocks

**Lemma 5 (decoupling).** [proved] Let $Q'_1,\dots,Q'_n$ be pairwise disjoint closed squares, $f_k:Q'_k\to\mathbb R$ continuous with
$|f_k|\le M$, $0<\varepsilon\le\frac12$, $|\lambda|M\le\frac1{16}$, and $Y_k:=\int_{Q'_k}f_k(\psi_\varepsilon(\hat F)+\frac\gamma2)dm$. Then all the exponential moments
below are finite and
$$\Bigl|\log\mathbb Ee^{\lambda\sum_kY_k}-\sum_k\log\mathbb Ee^{\lambda Y_k}\Bigr|\le\frac{\lambda^2M^2}{4\varepsilon^2}\,I,\qquad I:=\sum_{k\ne k'}\int_{Q'_k}\int_{Q'_{k'}}e^{-|z-w|^2/2}dm(w)\,dm(z).$$

*Proof.* *Discretization.* For $\eta>0$ partition each $Q'_k$ into squares of side $\le\eta$ with centres $z_p$ and areas $a_p$; put
$w_p=f_k(z_p)a_p$ and $T^\eta_k=\sum_{p\in k}w_p(\psi_\varepsilon(\hat F(z_p))+\frac\gamma2)$. Since $f_k\,\psi_\varepsilon(\hat F)$ is a.s. continuous on $Q'_k$,
$T^\eta_k\to Y_k$ a.s. as $\eta\to0$. *Uniform integrability.* By Lemma 1(e), $|T^\eta_k|\le M\sum_{p\in k}a_p(\log\frac1\varepsilon+\frac\gamma2+\frac12|\hat F(z_p)|^2)$. Let
$\Gamma=(K(z_p,z_q))_{p,q}$ (all blocks) and $D=\mathrm{diag}(a_p)$. Then $\sum_pa_p|\hat F(z_p)|^2=\sum_j\mu_j|\xi_j|^2$ with $\xi_j$ i.i.d. standard
complex Gaussian and $\mu_j\ge0$ the eigenvalues of $D^{1/2}\Gamma D^{1/2}$. By Schur's test with weights $\sqrt{a_p}$,
$\mu_j\le\max_p\sum_qa_qe^{-|z_p-z_q|^2/2}\le\int e^{-(|y|-\eta)_+^2/2}dm(y)=\pi\eta^2+2\pi(1+\eta\sqrt{\pi/2})\le9$ for $\eta\le0.3$ (each term is
dominated by the integral of $e^{-(|z_p-w|-\eta)_+^2/2}$ over the cell of $z_q$), and $\sum_j\mu_j=\sum_pa_p=m(\cup Q'_k)$. Hence for
$b=|\lambda|M\le\frac1{16}$ (so $b\mu_j\le\frac9{16}$ and $-\log(1-x)\le2x$): $\mathbb E\exp(b\sum_pa_p|\hat F(z_p)|^2)=\prod_j(1-b\mu_j)^{-1}\le\exp(2b\,m(\cup Q'_k))$,
uniformly in $\eta$. So
$\sup_\eta\mathbb E\exp(2|\lambda|\sum_k|T^\eta_k|)<\infty$, the families $e^{\lambda\sum_kT_k^\eta}$, $e^{\lambda T_k^\eta}$ are uniformly integrable, and their expectations
converge to $\mathbb Ee^{\lambda\sum Y_k}$, $\mathbb Ee^{\lambda Y_k}$ (finite, by Fatou). The same bound holds for the interpolated vectors below, whose
complex covariance has entries of modulus $\le|K(z_p,z_q)|$.

*Interpolation.* Let $Y^1\in\mathbb R^{2P}$ be the vector $(\Re\hat F(z_p),\Im\hat F(z_p))_p$, $C^1$ its covariance, and $Y^0$ an independent vector
whose sub-vectors for different blocks are independent and each distributed as the corresponding sub-vector of $Y^1$ (e.g.
built from independent GEFs $F_k$); its covariance $C^0$ is the block-diagonal truncation of $C^1$. Let
$f(y)=\exp(\lambda\sum_pw_p(\psi_\varepsilon(y_p)+\frac\gamma2))$, $y_p\in\mathbb R^2$. Since $e^{\lambda w\psi_\varepsilon(y)}=(|y|^2+\varepsilon^2)^{\lambda w/2}$, $f$ is $C^\infty$
with $f$ and $\partial^\alpha f$, $|\alpha|\le2$, of polynomial growth, so (F7) applies. $C^1_{ab}-C^0_{ab}\ne0$ only if the coordinates $a,b$ belong
to points $z_p,z_q$ in different blocks; then $p\ne q$ and $\partial_a\partial_bf=f\,\lambda^2w_pw_q\,\partial_a\psi_\varepsilon(y_p)\partial_b\psi_\varepsilon(y_q)$, so by Lemma 1(d)
$|\mathbb E\partial_a\partial_bf(Y_s)|\le\frac{\lambda^2|w_pw_q|}{4\varepsilon^2}\mathbb Ef(Y_s)$. For fixed $p,q$ the four real covariances between
$(\Re,\Im)\hat F(z_p)$ and $(\Re,\Im)\hat F(z_q)$ are $\pm\frac12\Re K,\pm\frac12\Im K$ ($K=K(z_p,z_q)$; circularity), with absolute sum $\le2|K|$. Hence
$$\Bigl|\frac d{ds}\log\mathbb Ef(Y_s)\Bigr|\le\frac12\sum_{p,q\ \text{diff. blocks}}2|K(z_p,z_q)|\frac{\lambda^2|w_pw_q|}{4\varepsilon^2}=\frac{\lambda^2}{4\varepsilon^2}\sum_{p,q\ \text{diff. blocks}}|w_p||w_q|e^{-|z_p-z_q|^2/2}$$
(ordered pairs). Integrating over $s\in[0,1]$ and using $\mathbb Ef(Y_0)=\prod_k\mathbb Ee^{\lambda T^\eta_k}$, $\mathbb Ef(Y_1)=\mathbb Ee^{\lambda\sum_kT^\eta_k}$:
$|\log\mathbb Ee^{\lambda\sum_kT^\eta_k}-\sum_k\log\mathbb Ee^{\lambda T^\eta_k}|\le\frac{\lambda^2}{4\varepsilon^2}\sum_{p,q}|w_pw_q|e^{-|z_p-z_q|^2/2}$. *Limit* $\eta\to0$: the left side
converges by uniform integrability; the right side is a Riemann sum of $\sum_{k\ne k'}\iint|f_k(z)f_{k'}(w)|e^{-|z-w|^2/2}\le M^2I$. ∎

**Lemma 6 (geometry of blocks).** [proved] Let $0<w<L$, $Q_k=Lk+[0,L)^2$ and $Q'_k=Lk+[\frac w2,L-\frac w2]^2$ ($k\in\mathbb Z^2$), and let
$\mathcal B\subset\mathbb Z^2$ be finite. Then
$\sum_{k\ne k'\in\mathcal B}\int_{Q'_k}\int_{Q'_{k'}}e^{-|z-w'|^2/2}dm\,dm\le|\mathcal B|\cdot8\pi L\,e^{-w^2/2}/w$, and the same with $e^{-|z-w'|^2}$ in place
of $e^{-|z-w'|^2/2}$. Moreover $m(Q_k\setminus Q'_k)\le2Lw$, and $N_\ell(Q_k\setminus Q'_k)\le4L(w+2\ell)/\ell^2$, $N_\ell(Q'_k)\le4L^2/\ell^2$ when $\ell\le L$.

*Proof.* For $z\in Q'_k$ let $d(z)=\operatorname{dist}(z,\partial Q_k)\ge\frac w2$. If $w'\in Q'_{k'}$, $k'\ne k$, let $p'$ be the first point of the segment
$[z,w']$ lying in $\overline{Q_{k'}}$. Then $p'\in\partial Q_{k'}$, so $|p'-w'|\ge\frac w2$; and $p'\notin\operatorname{int}Q_k$, so $[z,p']$ meets $\partial Q_k$ and
$|z-p'|\ge d(z)$. Thus $|z-w'|=|z-p'|+|p'-w'|\ge d(z)+\frac w2$. Hence the inner integral is
$\le\int_{|y|\ge d(z)+w/2}e^{-|y|^2/2}dm(y)=2\pi e^{-(d(z)+w/2)^2/2}$. The set $\{z\in Q'_k:d(z)\le x\}$ has measure $\le$ that of a frame whose
$x$-derivative is $4(L-2x)\le4L$, so $\int_{Q'_k}2\pi e^{-(d+w/2)^2/2}\le8\pi L\int_{w/2}^\infty e^{-(x+w/2)^2/2}dx\le8\pi L\,e^{-w^2/2}/w$ (Mills).
The same argument works for $e^{-|y|^2}$ (with $\pi e^{-\rho^2}\le2\pi e^{-\rho^2/2}$). The frame $Q_k\setminus Q'_k$ is a union of four
$L\times\frac w2$ rectangles, each meeting a lattice $y+\ell\mathbb Z^2$ in at most $(\frac L\ell+1)(\frac w{2\ell}+1)\le\frac{2L}\ell\cdot\frac{w+2\ell}{2\ell}$ points; and
$Q'_k$ has side $\le L$, so it contains at most $(\frac L\ell+1)^2\le4L^2/\ell^2$ lattice points. ∎

**Lemma 7 (cubic Taylor remainder).** [proved] Let $Y$ be a real random variable with $\mathbb Ee^{a|Y|}\le c$ for some $a>0$ (so $c\ge1$),
and $\Lambda(\mu)=\log\mathbb Ee^{\mu Y}$. Then for $|\mu|\le a/4$: $\ |\Lambda(\mu)-\mu\,\mathbb EY-\frac{\mu^2}2\operatorname{Var}Y|\le4.3\,c^{5/4}(|\mu|/a)^3$.

*Proof.* $\Lambda$ is $C^\infty$ on $(-a,a)$ and $\Lambda'''(\mu)$ is the third central moment of $Y$ under the tilted law $\mathbb P_\mu$
($d\mathbb P_\mu\propto e^{\mu Y}d\mathbb P$), so $|\Lambda'''(\mu)|\le8\,\mathbb E_\mu|Y|^3$. For $|\mu|\le a/4$: $\mathbb E|Y|^3e^{\mu Y}\le\sup_{x\ge0}x^3e^{-3ax/4}\cdot\mathbb Ee^{a|Y|}\le(\frac4{ae})^3c$,
and $\mathbb Ee^{\mu Y}\ge e^{\mu\mathbb EY}\ge e^{-\frac a4\mathbb E|Y|}\ge c^{-1/4}$ (Jensen twice). So $|\Lambda'''|\le8(4/e)^3c^{5/4}a^{-3}\le25.5\,c^{5/4}a^{-3}$; Taylor's formula
with Lagrange remainder ($\Lambda(0)=0$, $\Lambda'(0)=\mathbb EY$, $\Lambda''(0)=\operatorname{Var}Y$) gives the claim. ∎

## 4. Proof of Theorem 1

Replacing $h$ by $-h$ changes $X_r$ into $-X_r$ and leaves $V_r,s_h,G,R_0$ unchanged, so we take $\lambda>0$. Write $\Lambda_r(\lambda)=\log\mathbb Ee^{\lambda X_r}$
(finite by Lemma 3(a) for small $\lambda$).

**Parameters.** For $0<\lambda<1$:
$$\varepsilon=\lambda,\quad \ell=\sqrt{6\log(1/\lambda)},\quad w=2\ell,\quad L=\lambda^{-1/2},\quad \delta=\lambda^{1/8},\quad p=1+\delta,\quad q=\tfrac{1+\delta}\delta .$$
Then $\varepsilon_\ell\le4.05\lambda^3$ (F5) and $e^{-w^2/2}=\lambda^{12}$; also $1/p+1/q=1$, $q\le2\lambda^{-1/8}$, $p\le2$. Fix $\lambda_0=\lambda_0(h)\in(0,e^{-2}]$ such
that for $0<\lambda\le\lambda_0$: $\ell\ge3$, $4\ell\le L$, and
(V1) $2q\lambda\ell^2G\le\frac12$; (V2) $2\lambda G\le\frac1{16}$; (V3) $\ell G/L\le\frac12$; (V4) $16\lambda^{1/2}\ell\le1$;
(V5) $12\varepsilon_\ell L^2/\ell^2+2\varepsilon_\ell LG/\ell\le\frac12$ and $12\varepsilon_\ell L^2/\ell^2+4LG\lambda^2(\log\frac1\lambda+2.1)/\ell\le\frac12$.
(All left sides tend to $0$ as $\lambda\to0$: they are $O(\lambda^{7/8}\log\frac1\lambda)$, $O(\lambda)$, $O(\lambda^{1/2}\log^{1/2}\frac1\lambda)$, $O(\lambda^{1/2}\log^{1/2}\frac1\lambda)$, $O(\lambda^{3/2}\log^{1/2}\frac1\lambda)$.)

Constants: $C_1:=\pi(R_0+\sqrt2)^2$; $c_4:=2\exp(\frac{\zeta(2)G^2+1}2)$; $r_0$ from (F4).

### 4.1 Regime I: $r\ge\max(r_0,L)$

**Blocks.** $Q_k=Lk+[0,L)^2$, $Q'_k=Lk+[\frac w2,L-\frac w2]^2$, $\mathcal B=\{k:Q_k\cap D(0,R_0r)\ne\emptyset\}$, $n_B=|\mathcal B|$. A square of diameter $\sqrt2L$
meeting $D(0,R_0r)$ lies in $D(0,R_0r+\sqrt2L)$, so $n_B\le\pi(R_0r+\sqrt2L)^2/L^2\le C_1r^2/L^2$. Put $A_C=\bigcup_{k\in\mathcal B}(Q_k\setminus Q'_k)$ and
$$X_k=X_{g1_{Q'_k}},\quad R_k=R^\varepsilon_{g1_{Q'_k}},\quad X^\varepsilon_k=X_k-R_k=\int_{Q'_k}g\,(\psi_\varepsilon(\hat F)+\tfrac\gamma2),\quad X_C=X_{g1_{A_C}},\quad R_B=\sum_kR_k .$$
Since $\operatorname{supp}g\subset D(0,R_0r)\subset\bigcup_{k\in\mathcal B}Q_k$: $X_r=\mathcal A+\mathcal R$ with $\mathcal A:=\sum_{k\in\mathcal B}X^\varepsilon_k$, $\mathcal R:=X_C+R_B$.
Let $\Lambda_k(\mu)=\log\mathbb Ee^{\mu X^\varepsilon_k}$, $m_k=\mathbb EX^\varepsilon_k$, $v_k=\operatorname{Var}X^\varepsilon_k$.
*Counting* (Lemma 6, $r\ge L\ge\ell$): $N_\ell(A_C)\le n_B\cdot4L(w+2\ell)/\ell^2=16n_BL/\ell\le16C_1r^2/(L\ell)$;
$N_\ell(D(0,R_0r))\le\pi(R_0r+\sqrt2\ell)^2/\ell^2\le C_1r^2/\ell^2$; $N_\ell(Q'_k)\le4L^2/\ell^2$; $m(A_C)\le2Lw\,n_B\le2C_1r^2w/L$.

**Hölder splitting.** For any random variables with finite exponential moments and $\frac1p+\frac1q=1$, $\delta=p-1$:
$$\Lambda_r(\lambda)\le\tfrac1p\log\mathbb Ee^{p\lambda\mathcal A}+\tfrac1q\log\mathbb Ee^{q\lambda\mathcal R},\qquad
\Lambda_r(\lambda)\ge p\log\mathbb Ee^{(\lambda/p)\mathcal A}-\delta\log\mathbb Ee^{-(\lambda/\delta)\mathcal R}. \tag{4.1}$$
(The second: Hölder gives $\mathbb Ee^{\mu\mathcal A}=\mathbb E[e^{\mu X_r}e^{-\mu\mathcal R}]\le(\mathbb Ee^{p\mu X_r})^{1/p}(\mathbb Ee^{-q\mu\mathcal R})^{1/q}$; put $\mu=\lambda/p$, multiply by $p$,
and use $p/q=\delta$, $q/p=1/\delta$.)

**(E1) The remainder $\mathcal R$.** By Cauchy–Schwarz, $\frac1q\log\mathbb Ee^{q\lambda\mathcal R}\le\frac1{2q}[\log\mathbb Ee^{2q\lambda X_C}+\log\mathbb Ee^{2q\lambda R_B}]$.
Lemma 3(a) with $\theta=2q\lambda$, $f=g1_{A_C}$, $M=G$ (valid by (V1)) and the counting bound:
$$\tfrac1{2q}\log\mathbb Ee^{2q\lambda X_C}\le\tfrac{8C_1r^2}{L\ell}\Bigl[\tfrac{3\varepsilon_\ell}q+\zeta(2)q\lambda^2\ell^4G^2+\varepsilon_\ell\lambda\ell^2G\Bigr]\le\lambda^2r^2\,\eta_1,\quad
\eta_1:=8C_1\Bigl[\tfrac{12.15\lambda^{3/2}}\ell+2\zeta(2)G^2\lambda^{3/8}\ell^3+4.05\lambda^{5/2}\ell G\Bigr].$$
Lemma 3(b) with $\theta=2q\lambda$, $f=g1_{\cup Q'_k}$ (supported in $D(0,R_0r)$), $M=G$, $\varepsilon=\lambda$ (valid by (V1)):
$$\tfrac1{2q}\log\mathbb Ee^{2q\lambda R_B}\le\tfrac{C_1r^2}{2q\ell^2}\bigl[3\varepsilon_\ell+2q\lambda\ell^2G\lambda^2(\log\tfrac1\lambda+2.1)\bigr]\le\lambda^2r^2\eta_2,\quad
\eta_2:=C_1\bigl[6.1\lambda/\ell^2+G\lambda(\log\tfrac1\lambda+2.1)\bigr].$$
So $\frac1q\log\mathbb Ee^{q\lambda\mathcal R}\le\lambda^2r^2(\eta_1+\eta_2)$. For the lower bound, $\delta\log\mathbb Ee^{-(\lambda/\delta)\mathcal R}\le\frac\delta2[\log\mathbb Ee^{-(2\lambda/\delta)X_C}+\log\mathbb Ee^{-(2\lambda/\delta)R_B}]$;
Lemma 3 holds for $\theta$ of either sign, its bounds increase with $|\theta|$, $2\lambda/\delta\le2q\lambda$, and $\frac\delta2=\frac1{2(q-1)}\le\frac1q$; hence
$\delta\log\mathbb Ee^{-(\lambda/\delta)\mathcal R}\le2\lambda^2r^2(\eta_1+\eta_2)$.

**(E2) Decoupling.** Lemma 5 with $f_k=g|_{Q'_k}$, $M=G$, $\varepsilon=\lambda$, and $\mu\in\{p\lambda,\lambda/p\}$ ($|\mu|G\le2\lambda G\le\frac1{16}$ by (V2)), together with
Lemma 6 ($I\le n_B8\pi L\lambda^{12}/w$):
$|\log\mathbb Ee^{\mu\mathcal A}-\sum_k\Lambda_k(\mu)|\le\frac{\mu^2G^2}{4\lambda^2}\cdot\frac{8\pi C_1r^2\lambda^{12}}{Lw}$. Hence
$\frac1p|\log\mathbb Ee^{p\lambda\mathcal A}-\sum_k\Lambda_k(p\lambda)|\le\lambda^2r^2\eta_3$ and $p|\log\mathbb Ee^{(\lambda/p)\mathcal A}-\sum_k\Lambda_k(\lambda/p)|\le\lambda^2r^2\eta_3$, with $\eta_3:=4\pi G^2C_1\lambda^{10}/(Lw)$.

**(E3) Cubic terms.** Let $a=1/(2L\ell)$. By Cauchy–Schwarz, $\mathbb Ee^{\pm aX^\varepsilon_k}\le(\mathbb Ee^{\pm X_k/(L\ell)})^{1/2}(\mathbb Ee^{\mp R_k/(L\ell)})^{1/2}$. Lemma 3(a) with
$\theta=\pm1/(L\ell)$, $N\le4L^2/\ell^2$ (valid by (V3)) gives $\log\mathbb Ee^{\pm X_k/(L\ell)}\le12\varepsilon_\ell L^2/\ell^2+\zeta(2)G^2+2\varepsilon_\ell LG/\ell\le\zeta(2)G^2+\frac12$, and
Lemma 3(b) gives $\log\mathbb Ee^{\mp R_k/(L\ell)}\le12\varepsilon_\ell L^2/\ell^2+4LG\lambda^2(\log\frac1\lambda+2.1)/\ell\le\frac12$ (both by (V5)). So
$\mathbb Ee^{a|X^\varepsilon_k|}\le c_4$. For $\mu\in\{p\lambda,\lambda/p\}$ we have $|\mu|\le2\lambda\le a/4$ by (V4), and Lemma 7 gives
$|\Lambda_k(\mu)-\mu m_k-\frac{\mu^2}2v_k|\le4.3c_4^{5/4}(2|\mu|L\ell)^3$. Summing over $n_B\le C_1r^2/L^2$ blocks, with $L=\lambda^{-1/2}$:
$$\tfrac1p\sum_k|\Lambda_k(p\lambda)-p\lambda m_k-\tfrac{p^2\lambda^2}2v_k|\le\lambda^2r^2\eta_4,\quad p\sum_k|\Lambda_k(\tfrac\lambda p)-\tfrac\lambda pm_k-\tfrac{\lambda^2}{2p^2}v_k|\le\lambda^2r^2\eta_4,\quad\eta_4:=138\,c_4^{5/4}C_1\lambda^{1/2}\ell^3 .$$

**(E4) Means.** By Lemma 4(c), $m_k=\mathbb EX_k-\mathbb ER_k=\frac{c_\varepsilon}2\int_{Q'_k}g$. As $\int g=r^2\int\Delta h=0$, $\sum_km_k=-\frac{c_\varepsilon}2\int_{A_C}g$, so by Lemma 1(a)
$|\lambda\sum_km_k|\le\lambda\frac{c_\varepsilon}2G\,m(A_C)\le\lambda^2r^2\eta_5$, $\eta_5:=(2\log\frac1\lambda+2)GC_1w\lambda^{3/2}$.

**(E5) Variances.** Let $X_{\mathcal B}=\sum_kX_k$, so $X_r=X_{\mathcal B}+X_C$. By Lemma 4(a): $\operatorname{Var}X_{\mathcal B}\le G^2\sigma_X^2\pi R_0^2r^2$ and $\operatorname{Var}X_C\le G^2\sigma_X^2m(A_C)$;
hence $|V_r-\operatorname{Var}X_{\mathcal B}|\le2\sqrt{\operatorname{Var}X_{\mathcal B}\operatorname{Var}X_C}+\operatorname{Var}X_C\le r^2G^2\sigma_X^2[2\sqrt{2\pi R_0^2C_1w/L}+2C_1w/L]$. By (F3) and Lemma 6 (with
$e^{-|z-w|^2}$), $|\operatorname{Var}X_{\mathcal B}-\sum_k\operatorname{Var}X_k|\le G^2\frac{\pi^2}{24}\sum_{k\ne k'}\iint_{Q'_k\times Q'_{k'}}e^{-|z-w|^2}\le r^2G^2\frac{\pi^3}3C_1\lambda^{12}/(Lw)$. By Lemma 4(a),(b),
$|v_k-\operatorname{Var}X_k|\le2\sqrt{\operatorname{Var}X_k\operatorname{Var}R_k}+\operatorname{Var}R_k\le G^2L^2(6\sigma_X\lambda+8\lambda^2)$. Altogether $|\sum_kv_k-V_r|\le r^2\eta_6$ with
$$\eta_6:=G^2\sigma_X^2\bigl[2\sqrt{2\pi R_0^2C_1w/L}+2C_1w/L\bigr]+\tfrac{\pi^3}3G^2C_1\lambda^{12}/(Lw)+C_1G^2(6\sigma_X\lambda+8\lambda^2).$$

**Assembly.** From (4.1), (E1)–(E5), and $V_r\ge\frac12s_h^2r^2$:
$$\Lambda_r(\lambda)\le\lambda\sum m_k+\tfrac{p\lambda^2}2\sum v_k+\lambda^2r^2(\eta_1+\eta_2+\eta_3+\eta_4)\le\tfrac{p\lambda^2}2V_r+\lambda^2r^2(\eta_1+\dots+\eta_5+\eta_6),$$
$$\Lambda_r(\lambda)\ge\lambda\sum m_k+\tfrac{\lambda^2}{2p}\sum v_k-\lambda^2r^2(2\eta_1+2\eta_2+\eta_3+\eta_4)\ge\tfrac{\lambda^2}{2p}V_r-\lambda^2r^2(2\eta_1+2\eta_2+\eta_3+\eta_4+\eta_5+\eta_6).$$
Dividing by $\frac{\lambda^2}2V_r\ge\frac{\lambda^2}4s_h^2r^2$, and using $p\le1+\delta$, $1/p\ge1-\delta$:
$$\Bigl|\frac{\Lambda_r(\lambda)}{\frac{\lambda^2}2V_r}-1\Bigr|\le\eta_I(\lambda):=\lambda^{1/8}+\frac8{s_h^2}\sum_{i=1}^6\eta_i(\lambda)\qquad(0<\lambda\le\lambda_0,\ r\ge\max(r_0,\lambda^{-1/2})). \tag{4.2}$$
Each $\eta_i(\lambda)\to0$ as $\lambda\to0$, at the polynomial rates $\eta_1=O(\lambda^{3/8}\log^{3/2}\frac1\lambda)$, $\eta_2=O(\lambda\log\frac1\lambda)$, $\eta_3=O(\lambda^{21/2})$,
$\eta_4=O(\lambda^{1/2}\log^{3/2}\frac1\lambda)$, $\eta_5=O(\lambda^{3/2}\log^{3/2}\frac1\lambda)$, $\eta_6=O(\lambda^{1/4}\log^{1/4}\frac1\lambda)$. **Nothing depends on $r$.** [proved]

### 4.2 Regime II: $r<\lambda^{-1/2}$ (i.e. $0<\lambda<r^{-2}$)

Let $\ell'=\sqrt{6\log r}$ and $a=1/(2r\ell')$; let $r_0'\ge r_0$ be such that for $r\ge r_0'$: $\ell'\ge3$, $r\ge8\ell'$, $\ell'G/r\le\frac12$, and
$3C_1\varepsilon_{\ell'}r^2/\ell'^2+C_1\varepsilon_{\ell'}Gr/(2\ell')\le1$. Lemma 3(a) with $\theta=\pm1/(r\ell')$,
$f=g$, $A=D(0,R_0r)$, $N\le C_1r^2/\ell'^2$ ($\varepsilon_{\ell'}\le4.05r^{-3}$) gives $\log\mathbb Ee^{\pm X_r/(r\ell')}\le\frac{\zeta(2)}4C_1G^2+1$; so
$\mathbb Ee^{a|X_r|}\le c_5:=2\exp(\frac{\zeta(2)}8C_1G^2+\frac12)$. Since $\lambda<r^{-2}\le a/4$ (as $r\ge8\ell'$), Lemma 7 with $\mathbb EX_r=0$ gives
$$\Bigl|\frac{\Lambda_r(\lambda)}{\frac{\lambda^2}2V_r}-1\Bigr|\le\frac{4.3c_5^{5/4}(2\lambda r\ell')^3}{\frac{\lambda^2}4s_h^2r^2}=\frac{138\,c_5^{5/4}\lambda r\ell'^3}{s_h^2}\le\eta_{II}(r):=\frac{138\,c_5^{5/4}(6\log r)^{3/2}}{s_h^2\,r}. \tag{4.3}$$

### 4.3 Conclusion

Given $\eta>0$ choose $\lambda_1\le\lambda_0$ with $\eta_I\le\eta$ on $(0,\lambda_1]$, and $r_1\ge r_0'$ with $\eta_{II}\le\eta$ on $[r_1,\infty)$. For $r\ge r_1$ and $0<\lambda\le\lambda_1$, either
$r\ge\lambda^{-1/2}$ and (4.2) applies, or $r<\lambda^{-1/2}$ and (4.3) applies. This proves Theorem 1. [proved] ∎

*Remark (rate).* The proof gives $|\Lambda_r(\lambda)/(\frac{\lambda^2}2V_r)-1|\le C_h(\lambda^{1/8}+r^{-1}\log^{3/2}r)$ for $0<|\lambda|\le\lambda_0$, $r\ge r_0'$; the exponent $1/8$
comes from balancing the Hölder loss $\delta$ against the corridor term $\eta_1\sim q\lambda^{1/2}$ and was not optimized. [proved]

## 5. Proof of Theorem 2 (the MDP under $t/r\to0$)

The events are $\{Z_r>t\}$ and $\{Z_r<-t\}$; the second is the first for $-h$ ($Z_r(-h)=-Z_r(h)$, $s_{-h}=s_h$), so we treat $\{Z_r>t\}$.
Let $t=t(r)>0$ with $t/r\to0$. It suffices to show that every sequence $r_n\to\infty$ has a subsequence along which
$\log\mathbb P\{Z_{r_n}>t_n\}/\log\bar\Phi(t_n)\to1$ ($t_n=t(r_n)$). Pass to a subsequence with $t_n\to t_\infty\in[0,\infty]$.

*Case $t_\infty<\infty$ (CLT).* For fixed $\theta\in\mathbb R$, $\lambda=\theta/(s_hr)\to0$, so Theorem 1 and $V_r/(s_h^2r^2)\to1$ give
$\log\mathbb Ee^{\theta Z_r}=\Lambda_r(\lambda)=\frac{\lambda^2}2V_r(1+o(1))\to\frac{\theta^2}2$. By Curtiss's theorem $Z_r\Rightarrow N(0,1)$, and by Pólya
$\sup_x|\mathbb P\{Z_r>x\}-\bar\Phi(x)|\to0$. As $\bar\Phi(t_n)\to\bar\Phi(t_\infty)\in(0,\frac12]$, $\log\mathbb P\{Z_{r_n}>t_n\}-\log\bar\Phi(t_n)\to0$, and $|\log\bar\Phi(t_n)|\ge\log2$; the
ratio tends to $1$.

*Case $t_\infty=\infty$ (Gärtner–Ellis at speed $t_n^2$).* Let $W_n=Z_{r_n}/t_n$. For $\theta\ne0$,
$t_n^{-2}\log\mathbb Ee^{\theta t_n^2W_n}=t_n^{-2}\Lambda_{r_n}(\lambda_n)$ with $\lambda_n=\theta t_n/(s_hr_n)\to0$ **because $t_n/r_n\to0$**; Theorem 1 (which needs no relation between
$\lambda_n$ and $r_n$) gives $t_n^{-2}\Lambda_{r_n}(\lambda_n)=\frac{\theta^2}2\frac{V_{r_n}}{s_h^2r_n^2}(1+o(1))\to\frac{\theta^2}2$. By (F9) $(W_n)$ satisfies the LDP with speed $t_n^2$ and
rate $x^2/2$, so $\lim t_n^{-2}\log\mathbb P\{W_n>1\}=-\frac12$ (upper bound for $[1,\infty)$, lower bound for $(1,\infty)$). Since
$\log\bar\Phi(t)=-\frac{t^2}2(1+o(1))$ as $t\to\infty$, the ratio tends to $1$. ∎ [proved]

*Uniform form.* Equivalently: for every $\eta>0$ there are $c_\eta>0$, $r_\eta$ with
$|\log\mathbb P\{\pm Z_r>t\}/\log\bar\Phi(t)-1|\le\eta$ for all $r\ge r_\eta$ and all $0<t\le c_\eta r$ (otherwise pick $r_n\to\infty$, $t_n\le r_n/n$ violating it, and apply the above to
any function $t(\cdot)$ through these points). [proved]

*Sharpness.* For $t=Kr$ with $K$ large the Gaussian asymptotics fail (`paper/gef-deviations` Corollary 1.4), so "$t=o(r)$" is the
natural range; Corollary 3 shows the Gaussian constant is still asymptotically correct as $t/r=\kappa\to0$ in the boundary regime.

## 6. Proof of Corollary 3 ($t=\kappa r$, $\kappa\to0$)

Fix $\eta\in(0,10^{-4})$. By Theorem 1 and (F4) there are $\lambda_1>0$, $r_1$ such that, with $\eta'=3\eta$,
$$(1-\eta')\tfrac{\lambda^2}2s_h^2r^2\le\Lambda_r(\lambda)\le(1+\eta')\tfrac{\lambda^2}2s_h^2r^2\qquad(r\ge r_1,\ 0<\lambda\le\lambda_1). \tag{6.1}$$
$\{Z_r>\kappa r\}=\{X_r>\kappa s_hr^2\}$.
*Upper bound for the probability.* If $\kappa\le s_h\lambda_1$, Chernoff with $\lambda=\kappa/s_h$ gives
$\log\mathbb P\{X_r>\kappa s_hr^2\}\le-\kappa^2r^2+(1+\eta')\frac{\kappa^2r^2}2$, so $c_+(\kappa)\ge(1-\eta')\frac{\kappa^2}2$.
*Lower bound.* Let $\tau=4\sqrt{\eta'}\ (<1)$, $\lambda=(1+\tau)\kappa/s_h$, $\mu=\tau\kappa/s_h$, $a=\kappa s_hr^2$, $b=(1+3\tau)\kappa s_hr^2$, and assume
$(1+2\tau)\kappa\le s_h\lambda_1$. Let $d\mathbb Q=e^{\lambda X_r-\Lambda_r(\lambda)}d\mathbb P$. By Chebyshev's exponential inequality and (6.1),
$$\log\mathbb Q\{X_r\le a\}\le\mu a+\Lambda_r(\lambda-\mu)-\Lambda_r(\lambda)\le\kappa^2r^2\Bigl[\tau+\tfrac12\bigl((1+\eta')-(1-\eta')(1+\tau)^2\bigr)\Bigr]\le\kappa^2r^2\bigl[-\tfrac{\tau^2}2+\tfrac52\eta'\bigr]=-5.5\eta'\kappa^2r^2,$$
$$\log\mathbb Q\{X_r>b\}\le-\mu b+\Lambda_r(\lambda+\mu)-\Lambda_r(\lambda)\le\kappa^2r^2\Bigl[-\tau(1+3\tau)+\tfrac12\bigl((1+\eta')(1+2\tau)^2-(1-\eta')(1+\tau)^2\bigr)\Bigr]\le\kappa^2r^2\bigl[-\tfrac32\tau^2+\tfrac{13}2\eta'\bigr]<0 .$$
So $\mathbb Q\{a<X_r\le b\}\ge\frac12$ for large $r$, and $\mathbb P\{X_r>a\}\ge\mathbb E_{\mathbb Q}[e^{-\lambda X_r+\Lambda_r(\lambda)};a<X_r\le b]\ge\frac12e^{-\lambda b+\Lambda_r(\lambda)}$. With (6.1):
$C_+(\kappa)\le\kappa^2[(1+\tau)(1+3\tau)-(1-\eta')\frac{(1+\tau)^2}2]\le\kappa^2[\frac12+3\tau+2.5\tau^2+2\eta']\le\kappa^2(\frac12+12\sqrt{\eta'}+42\eta')$.
Hence $(1-\eta')\frac12\le c_+(\kappa)/\kappa^2\le C_+(\kappa)/\kappa^2\le\frac12+12\sqrt{\eta'}+42\eta'$ for $0<\kappa\le s_h\lambda_1/(1+2\tau)$; let $\eta\to0$. The lower tail is the
case $-h$. In the notation of `paper/gef-deviations` Theorem 1.1, $c^{\rm gd}_\pm(\kappa)=c_\pm(\kappa/(\sigma\|\Delta h\|_2))$, so
$c^{\rm gd}_\pm(\kappa)\sim C^{\rm gd}_\pm(\kappa)\sim\frac{\kappa^2}{2\sigma^2\|\Delta h\|_2^2}=\frac{8\pi\kappa^2}{\zeta(3)\|\Delta h\|_2^2}$ as $\kappa\to0$: this answers its Problem 7.2
(TeX l. 738–740) affirmatively. ∎ [proved]

## 7. Points for the auditor

1. **Uniformity in $r$** is the whole point: in (4.2) every $\eta_i$ depends only on $\lambda$ (and $h$); $r$ enters only through $n_B\le C_1r^2/L^2$ and
   $N_\ell(\cdot)\lesssim r^2/\ell^2$, which are both $\propto r^2$, the same order as the main term. Check that no hidden $r$-dependence enters (e.g. via $r_0$, which
   depends only on $h$).
2. **Why regularize before decoupling.** For the raw block functionals $X_k$ the interpolation derivative contains
   $\mathbb E_s[|\hat F(z_p)|^{-1}|\hat F(z_q)|^{-1}]$ under tilted laws, which is where my earlier attempts failed (NOTE §5). With $\psi_\varepsilon$ the derivative is
   bounded by $1/(4\varepsilon^2)$ deterministically, and the price $e^{-w^2/2}/\varepsilon^2=\lambda^{10}$ is harmless. The regularization error is controlled
   only through exponential moments of $R^\varepsilon$ (Lemma 3(b)), which are of relative size $\lambda\log\frac1\lambda$.
3. **Signs of $\lambda$ in Lemma 3.** (E1) uses Lemma 3 for both signs of $\theta$; both (a) and (b) are proved for $\theta\in\mathbb R$ (for (b), $b_j\le0$ is trivial).
4. **(F6) for many points.** The factor $(\nu_+/\nu_-)^N\le e^{3\varepsilon_\ell N}$ with $N\asymp r^2/\ell^2$ costs $\lesssim\lambda^3r^2/\ell^2=o(\lambda^2r^2)$; this is why $\ell^2=6\log\frac1\lambda$ (any
   $\ell^2\ge(4+\epsilon)\log\frac1\lambda$ works for this term).
5. **Discretization in Lemma 5.** Uniform integrability uses $|\lambda|M\le\frac1{16}$ and Schur's test; the interpolated vectors $Y_s$ are circular with
   covariance $s\Gamma+(1-s)\Gamma^{\rm bd}$ ($\Gamma^{\rm bd}$ the block-diagonal truncation, positive semidefinite), entries of modulus $\le|K|$.
6. **Mean shift.** $\mathbb EX^\varepsilon_k\ne0$, but $\sum_km_k$ is a corridor integral of order $\lambda^2\log\frac1\lambda\cdot r^2w/L$ (E4).
7. **Where Tsirelson loses $\log^2r$.** His Theorem (IV, Thm 1.5/Cor 1.6) applies to every splittable field, where only a fixed exponential moment
   of the leaks is available; the leaks are paid at each of $\asymp\log r$ dyadic levels. Here the leaks (corridors) are paid once, at a single scale
   $L=\lambda^{-1/2}$, and their size is controlled by Lemma 3 with the logarithmic lattice spacing.
8. **Not proved / not attempted.** Cumulant bounds $|\kappa_j(Z_r)|\le(j!)^{1+\gamma}\Delta^{2-j}$ (Statulevičius type) and analyticity of $\Lambda_r$ in a complex
   disc of radius $\asymp1$ around $0$ (NOTE C6). The present method gives real-$\lambda$ asymptotics only.
9. **Literature check pending.** I did not find this statement in the sources read (Tsirelson I–V, Sodin–Tsirelson, Nazarov–Sodin), but a
   literature search (role L of `targets/ROLES.md`) has not been done.

## 8. Claim tags

| id | claim | tag | where |
|---|---|---|---|
| A1 | One-site bounds, Lemma 1 | [proved] + [numerical] check | §2 |
| A2 | Jensen over a lattice cell, Lemma 2 | [proved] (= gef-deviations Lemma 3.1) | §2 |
| A3 | A-priori exponential moments, Lemma 3(a),(b) | [proved] | §2 |
| A4 | Variance bounds, Lemma 4 | [proved] (uses F3, F8) | §2 |
| A5 | Decoupling by interpolation, Lemma 5 | [proved] (uses F7) | §3 |
| A6 | Block geometry, Lemma 6 | [proved] | §3 |
| A7 | Cubic Taylor remainder, Lemma 7 | [proved] | §3 |
| T1 | Theorem 1 (linear response, no relation between $\lambda$ and $r$) | [proved] (audit pending) | §4 |
| T2 | Theorem 2 (MDP for all $t=o(r)$, both tails) — the target S1 | [proved] (audit pending) | §5 |
| T3 | Corollary 3 ($c_\pm(\kappa)\sim\kappa^2/2$ in $Z$-units as $\kappa\to0$) | [proved] (audit pending) | §6 |
| T4 | Rate $C_h(\lambda^{1/8}+r^{-1}\log^{3/2}r)$ in Theorem 1 | [proved] (not optimized) | §4.3 |
| O1 | Cumulant bounds / complex analyticity of $\Lambda_r$ | open, not attempted | §7.8 |
