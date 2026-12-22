Curated by Paata Ivanisvili

# Check of the planar upper bound (Theorem U), of (Q), and of their fit in Theorem 9/10

Second reader, 22 December 2026, from 12:10 PT. Checked files: `PLANAR_UPPER.md` (md5 6c4c62b64b3a8ea095470e3893956ecf), `constructor_A4.md` (md5 b3e27777e28de28585e3a8bb67743f33), Sections 1, 2, 4, 5, `Q_CHECK.md` (f27223f2a966cb239490bc872a02382f), `PLANAR_LOWER.md` (cdf7f835bef0376a927fcd99375504a1; only its statement, its tables and outputs). Own code: `code_check_Q/`. **First version, 12:55 PT; the numerical part is still running.**

## Verdict (first version)

1. **Theorem U (PLANAR_UPPER.md): CORRECT.** Every formula of Section 2 was derived again (details in Section 1 below). No restriction on $\rho_0$ is used; it holds for every support slope $x$ and every $\lambda>0$ with $\Sigma>2A$ (case a) or $A<\Sigma\le2A$ (case b).
2. **(Q): the reduction to pointwise inequalities (Theorem 9, Step 1) is CORRECT** (signs, weights, the formula for $N$, $\beta\in[0,\pi/2]$, the region $\Omega$, $X\to0$, $\rho_0\to M_*$; Section 2). **The inequalities themselves: verified with an own program only at points**, not on cells: `code_check_Q/qpoint.py` gives rigorous lower bounds (ball arithmetic, exact upper bound of Theorem U with one $\lambda\in[0.3,4]$ per $\varphi$-cell, $L=L_{56}-0.06$) of the three left sides at single points $(\rho,X)$; so far all are positive (Section 3). The covering of $\Omega$ by cells I have NOT done; it rests on `code_Q2/qcheck.cpp` and `code_A4/verify_q.py`.
3. **Fit of the constants: consistent, with one finding.** The recorded output of `qcheck.cpp` for the main certificate (`run_56c.out`) was produced with $\mu_*=0.5601$ and $L_{56}-0.08001$, not with the documented arguments $0.56$, $0.08$. So as recorded it covers only $\Omega(0.5601)\subsetneq\Omega(0.56)$. The run of `verify_q.py` (`verify_q_56c.out`) covers $\Omega(0.56)$ with $L=L_{56}-0.06$. A rerun of `qcheck.cpp` with the documented arguments is pending. (Section 4.)

## 1. Theorem U, line by line

Notation of `PLANAR_UPPER.md`; $x\ge0$, $\alpha=\arctan x$, $E(m)=e^{\lambda\sin m}$. Derived again:
- $G_+(m)+G_-(\pi-m)=\Sigma$: substitution $m'\mapsto\pi-m'$ in $G_-$; then $\lambda\int_{-\alpha}^{\pi-\alpha}E\sin+2x\sinh(\lambda\sin\alpha)$, and $\int_{-\alpha}^{\pi-\alpha}E\sin=\int_0^\pi E\sin-2\int_0^\alpha\cosh(\lambda\sin u)\sin u\,du$; the $\alpha$-derivative of the rest is $2\sec^2\alpha\,\sinh(\lambda\sin\alpha)$, equal to the derivative of $2\int_0^{\tan\alpha}\sinh\frac{\lambda\tau}{\sqrt{1+\tau^2}}d\tau$; both vanish at $\alpha=0$. ✓
- Case (a): $G_+(0)\le0$ because $\sin<0$ on $(-\alpha,0)$; $G_+$ increases on $[0,\pi-\alpha]$; $G_+(\pi-\alpha)=\Sigma-A>\Sigma/2$. So $m_+\in(0,\pi-\alpha)$ and $m_-=\pi-m_+\in(\alpha,\pi)$ with $G_\pm(m_\pm)=\Sigma/2$. Case (b) needs $x>0$ (for $x=0$, $A=0$), so $m_+=\pi-\alpha<\pi$. ✓
- The arcs: $z'=\lambda z\cos m$, $s'=-\lambda z\sin m$ give the normal $(\sin m,\cos m)$ and radius of curvature $\lambda z$. $s(-\alpha)=\rho_0+xz_+$ and the normal $(-\sin\alpha,\cos\alpha)$ at the start: the arc is tangent to the support line. Left arc: $s(\alpha)=\rho_0-xz_-$, normal $(\sin\alpha,\cos\alpha)$. ✓
- $H(m)=s\cos m+z\sin m$: both integral formulas checked by differentiation; $H>0$ on the arcs (the end value $m_\pm\in(0,\pi)$ is essential; at $m=0$ the integral is positive; for $-\alpha\le m\le0$ the first two terms are $\rho_0\cos m+z_+\sin(m+\alpha)/\cos\alpha>0$). $\frac{dr}{dm}=\lambda zH/\rho^2>0$. ✓
- Slope functions: on the support line $\zeta=r\pm\alpha$, on an arc $\zeta=r-m(r)$; continuous at $r_\pm$. $(\sin\zeta)'=\cos\zeta-\frac1{\lambda\sin r}$ on the arcs, from $m'=\rho^2/(\lambda zH)$, $z=\rho\sin r$, $H=\rho\cos\zeta$. ✓
- Calibration $\sqrt{\rho^2+\rho'^2}\ge\rho\cos\zeta+\rho'\sin\zeta$ and integration by parts for the Lipschitz function $\rho$: the displayed lower bound for $\lambda\ell_+$ and its analogue for the left half (with $+\lambda\rho_0\sin\alpha$). ✓
- $\int_0^{r_+}\frac{\rho_\ell-\rho_0}{\sin r}dr-\rho_0\int_{r_+}^{\pi/2}\frac{dr}{\sin r}=\rho_0\ln\frac{z_+}{2\rho_0}$: from $\frac{\rho_\ell-\rho_0}{\sin r}=\rho_0\frac d{dr}\big[\ln\frac{\sin r}{\cos(r+\alpha)}-\ln\tan\frac r2\big]$ and $z_+=\rho_0\cos\alpha\sin r_+/\cos(r_++\alpha)$. The denominator is positive for $r\le r_+$, since the start point lies on the support line. In case (b), left half: $\rho_0\ln\frac1{2x}$, and the calibration with an empty arc gives $\lambda\ell_-\ge\lambda\rho(\frac\pi2)\cos\alpha+\lambda\rho_0\sin\alpha$, which is needed. ✓
- Sum: the terms $\pm\lambda\rho_0\sin\alpha$ cancel; $\sin\zeta_+(\frac\pi2)+\sin\zeta_-(\frac\pi2)=\cos m_++\cos m_-=0$; $\rho(\frac\pi2)=\rho(-\frac\pi2)$; $\ell_++\ell_-=\pi$. Result $\lambda\pi-\rho_0\ln(4G_+G_-)$, i.e. (a) and (b). ✓
- **Equality.** In case (a) $z_+/E(-\alpha)=z_-/E(\alpha)=2\rho_0/\Sigma$; so both arcs end at the same height $2\rho_0E(m_+)/\Sigma$ on the axis $s=0$, and the normals there are opposite. The segment of the support line between the two starting points contains $A_0$. So the curve (arcs, segment, reflection) is closed, convex and $C^1$, and all inequalities above are equalities for it. Its perimeter is $2\pi$ exactly for critical $\lambda$; so $\min_\lambda$ is attained if such a $\lambda$ exists. The remark in 2.4 is right (and not needed).
- **Range of $\rho_0$.** None is used: Theorem U holds for every origin-symmetric convex curve of perimeter $2\pi$, every point $A_0$ of it and every support slope. The restriction to $0.3\le\lambda\le4$ in the definition of $U$ in 3.2 only makes the minimum over a smaller set; so $U$ is still an upper bound.
- 2.5: $\partial_x(\Sigma-2A)=-2\cosh(\lambda\hat x)-2\lambda x(1+x^2)^{-3/2}e^{\lambda\hat x}<0$ ✓. (b) with $\Sigma=2A$ equals (a); the formula (b) is $\ge$ (a) for $\Sigma\ge2A$, so it is valid for all $\Sigma>A$.

## 2. (Q): which inequalities are needed

From (2.6) with $\mathrm{per}_K\equiv2\pi$ ($K$ smooth): the right side is $2\pi(1+\mu)\int k-(1+\mu)\int w=0$, because $\int\Delta k=0$ and $\int_{S^2}Rk=2\pi\int k$. So
$$0=\int_{S^2}\Big\{(1+\mu)(\rho-1)^2+X\big[l_0+E_0+\langle l+E,Q\rangle+(l_d+E_d)\det Q\big]\Big\}d\sigma .$$
1. *$Q$-terms.* $Q\ge0$; with eigenvalues $\lambda_k\ge0$ and eigenvectors $(\cos\beta_k,\sin\beta_k)$, $\langle l+E,Q\rangle=\sum_k\lambda_k\big[l_{11}\cos^2\beta_k+l_{22}\sin^2\beta_k+E(z_{11}\cos^2\beta_k+z_{22}\sin^2\beta_k+z_{12}\sin\beta_k\cos\beta_k)\big]$ (there is no $l_{12}$; $E$ is linear). So (Q1) for all $\beta$ is what is needed, and (Q2) because $\det Q\ge0$.
2. *$N$.* $E(z)=\frac1\pi\int_0^\pi A_\theta\,\widehat z\,d\varphi$, and $A_\theta(\varphi)=a(S_\varphi)$, $S_\varphi$ the section by the plane of $\theta,e_\varphi$; it lies in $\mathcal S(\rho(\theta))$ and its support slope at $A_0$ is $\partial_\varphi\log\rho=\sqrt X\cos\varphi$. As $\int_0^\pi\widehat z=0$ and $L$ does not depend on $\varphi$: $E(z)=\frac1\pi\int(A_\theta-L)\widehat z\ge-\frac1\pi\int(A_\theta-L)(\widehat z)_-\ge-\frac1\pi\int(U-L)(\widehat z)_-=N(z)$. ✓ $N$ decreases if $U$ increases or $L$ decreases.
3. *Weights and (Q0).* The $X$-bracket is divided by $X$; what remains of $(1+\mu)(\rho-1)^2$ is the term $(1+\mu)(\rho-1)^2/X$ in (Q0). At points with $X=0$ the integrand is $(1+\mu)(\rho-1)^2\ge0$ (as $\mu=0.2737>-1$), and nothing else is needed there; the choice of $e_1$ is irrelevant. For $X\to0$ the term tends to $+\infty$ except at $\rho=1$, where the limit requires $l_0(1,0)+N(z_0)(1,0)\ge t$; all $l_\bullet,z_\bullet$ are analytic in $X$ at $X=0$ ($C=\sqrt{1+Xc^2}$).
4. *$\beta$.* Under $\varphi\mapsto\pi-\varphi$ the function $U(\rho,\sqrt X\cos\varphi)$ and $\widehat{z_{11}},\widehat{z_{22}}$ do not change, $\widehat{z_{12}}$ changes its sign ($z_{12}$ is $\sin2\psi$ times a function of $\cos^2\psi$). So the left side of (Q1) is even and $\pi$-periodic in $\beta$, and $0\le\beta\le\frac\pi2$ suffices.
5. *Region.* $X=\max_\varphi(\text{slope})^2$; by (1.4) $X\le\rho^2/\mu_*^2-1$ and, for $\rho\ge1$, $X\le\rho^2/\beta(\rho)^2$. At $\rho=\mu_*$ only $X=0$ remains. At $\rho=M_*$: $\beta(M_*)=1$, $X_{\max}=M_*^2=1.4674$; there $\mathcal S(M_*)$ consists of one curve, the rhombus with half diagonals $M_*$ and $1$ (perimeter $4\sqrt{M_*^2+1}=2\pi$). The tables have the last node $1.2113637>M_*$, so nothing is extrapolated.
6. *Conclusion.* (Q0)–(Q2) give $0\ge t\int X$, so $\nabla\rho=0$. ✓ In Theorem 9, Step 2, only the positivity of the margins and continuity in $(L,U)$ (uniform norm) and in $(\rho,X)$ up to $X=0$ are used. ✓

## 3. Own program

`code_check_Q/qpoint.py` (python-flint, 120 bits). For a point $(\rho,X)$: the functions of Section 2.4, written from the text; Fourier coefficients from 128 samples in $2\psi$ with an aliasing bound from analyticity in $|\mathrm{Im}\,2\psi|\le\ln2$ (there $|c^2|,|s^2|\le\frac98$, $\mathrm{Re}(1+Xc^2)\ge1-\frac X8$); $\int_0^\pi W^+(\widehat z)_-\,d\varphi$ on 512 cells by the product of linear interpolants plus $\frac{d^2}8\sup|\partial_\varphi^2|$ terms; (Q1) at 91 nodes $\beta$ plus $\frac{h^2}2\sup(|\gamma|+|\kappa|)$ for the second derivative in $\beta$. $\Sigma$ by series with remainder; in every $\varphi$-cell $\Sigma>2A$ is proved at the larger end. (Results: to be completed.)

## 4. Fit

| item | where stated | value used | agrees |
|---|---|---|---|
| $\mu_*$ | constructor (1.2), $\Omega$ | $0.56$ | PL (a): class $\mathcal S_{0.56}$ ✓; `verify_q` parts from $0.56$ ✓; `run_56c.out`: $0.5601$ ✗ (see verdict) |
| $L$ | constructor 3.1 | $L_{56}-0.06$ | PL (a) proves exactly this; `cells_56.txt` = $L_{56}-0.06$ at all cell ends (deviation $\le10^{-10}$), all table nodes are cell ends, 291 contiguous cells from $0.56$ to $1.2113637$, all accepted, smallest slack $0.0010$ ✓ |
| (Q) with `qcheck` | Section 5 | $L_{56}-0.08$ (smaller $L$: stronger) | ✓ in $L$ |
| (Q) with `verify_q` | Section 5 | $L_{56}-0.06$, $U^\sharp$ = `planar_tables_56.txt` $+0.003$ | ✓; `upper_56.out`: $a(S)\le U_{\rm bil}+0.0026035$ on the admissible set with $\mu_*=0.56$ |
| $0.10$ | `lower_target_56.txt` header, `Q_CHECK.md` | only for `certificate_56d` | not used in Theorem 10 |
| $U$ | 3.2 | $\min_{0.3\le\lambda\le4}$ of Theorem U | ✓ |
