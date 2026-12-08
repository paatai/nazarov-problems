STATUS (2026-12-08, constructor A, IN PROGRESS: §0–§3 written; §4–§7 being added): claims a full proof of S1 and S1' of NOTE.md. All claims [proved] here are audit pending.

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
So in Theorem 1.4 of the ICM survey the assumption $t\log^2r/r\to0$ can be replaced by $t/r\to0$.

**Corollary 3 (the boundary regime $t=\kappa r$).** [proved] With $c_\pm(\kappa)=\liminf_r r^{-2}(-\log\mathbb P\{\pm Z_r>\kappa r\})$ and
$C_\pm(\kappa)=\limsup_r r^{-2}(-\log\mathbb P\{\pm Z_r>\kappa r\})$: $\lim_{\kappa\downarrow0}c_\pm(\kappa)/\kappa^2=\lim_{\kappa\downarrow0}C_\pm(\kappa)/\kappa^2=\frac12$.
In the units of `paper/gef-deviations` ($\mathbb P\{\pm r\bar n>\kappa r\}$) the constants are $\sim\kappa^2/(2\sigma^2\|\Delta h\|_2^2)$; this
removes the factor $\log(e/\kappa)$ in Theorem 1.1(b) there (listed as open in its §7).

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
