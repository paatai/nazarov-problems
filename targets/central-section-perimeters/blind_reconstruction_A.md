# Blind reconstruction A — central-section-perimeters (N114; relevant to N115)

**Level reached: 1** (hypotheses and conclusions only).

Inputs read: `targets/ROLES.md`, `blind_statements_A.md`, `problems/N114-*/problem.tex` and `problems/N115-*/problem.tex` (up to
"Our progress"). Not read: `constructor_A.md`, `NOTE.md`, any audit file, `code_A/`. Literature used: Peter–Weyl for $SO(3)$,
Funk–Hecke, the addition theorem for spherical harmonics, the value of $P_l^k(0)$ (DLMF 14.5.1), Wallis-type bounds for central
binomial coefficients (proved below). Code and outputs: `code_blind_A/` (each `*.py` has a matching `*_out.txt`).

## Verdicts

| | Verdict | Extra hypotheses / corrections |
|---|---|---|
| R1 | **[proved]** | None. Sharp form: $\|IF\|_{H^{1/2}}^2\le 4\pi^2K(\|F\|^2+\|\partial_\psi F\|^2)$ with $K=\sup_l T_l\in[\coth\frac\pi2,\,1.10297]$, so $C_X=2\pi\sqrt K\le 6.599$ works. The claimed $14.57$ is valid but not sharp. |
| R2 | **[proved]** (with 0.1, as stated) | Hessian means the covariant Hessian on $S^2$. The closing inequality holds with a wide margin: $K\delta^2\le0.0501<2/\pi$. It also closes with the claimed $C_X=14.57$: $4.54<5.01$. Stability: $\|\rho_1-\rho_2\|_{L^2(\bar\sigma)}\le 0.2772\,\|\mathrm{per}_{\rho_1}-\mathrm{per}_{\rho_2}\|_{H^{1/2}}$. **The "in particular" sentence is false as literally worded** ("is $rB$"; counterexample $\rho\equiv1.05$, $r=1$). It is true with the fix "is a ball $cB$, $c=\mathrm{per}/2\pi$" (and then $\lvert c/r-1\rvert\le0.09$). |
| R3 | **[proved]** | Parameter set connected (an interval); uses the corrected corollary of R2. |
| R4 | **[proved]** | Axis of revolution through the origin (automatic for origin-symmetric bodies). In the $C^1$ case, $C^1$ away from the poles suffices. |
| R5 | **[proved]** | Explicit construction (Volterra fixed point) with all central sections of perimeter exactly $2\pi$; numerically confirmed. |

The proofs in brief:
- **R1.** The X-ray transform takes the weight-0 coordinate in each Peter–Weyl block. Fibre regularity gains $\tfrac12$ derivative because the weight-0 vector has $\partial_\psi$-spectrum spread over $|k|\le l$ with weights $\approx 2/(\pi l)$.
- **R2.** Integrate by parts along each great circle *before* applying R1. The weight becomes $\rho\times$(curvature of the section curve), which involves only $\rho,\nabla\rho,\nabla^2\rho$ at the base point. Its fibre derivative $\partial_\psi$ therefore needs no third derivatives.
- **R4/R5.** For bodies of revolution, Abel inversion turns "constant perimeter" into the exact identity $g(y)=g(0)-\frac y\pi\int_0^y g'(z)^2\Theta(y,z)\,dz$ with $\Theta>0$. $C^1$ forces $g'\equiv0$ through a quadratic estimate. Convexity plus $g\le g(0)$ gives a ball. Without $C^1$, the *other* root of the quadratic produces the R5 bodies.

---

## 0. Conventions

* $S^2$ with normalized measure $\bar\sigma$; $\mathcal H_l$ = spherical harmonics of degree $l$; $h_l$ = component of $h$ in $\mathcal H_l$.
* $R_i(t)$ = rotation by angle $t$ about $e_i$ (right-handed), $L_i=R_i'(0)$, and $E_if(g)=\frac{d}{dt}f(gR_i(t))|_{t=0}$.
* $SS^2\cong SO(3)$ via $g\mapsto(\theta,\tau)=(ge_1,ge_2)$, so $\theta\times\tau=ge_3$. The left $SO(3)$-action on $SS^2$ is simply
  transitive and preserves the Liouville measure, so normalized Liouville measure = normalized Haar measure $\bar\mu$.
* $gR_3(t)=[\cos t\,\theta+\sin t\,\tau,\ -\sin t\,\theta+\cos t\,\tau,\ ge_3]$ is the geodesic flow. $gR_1(\psi)=[\theta,\ \cos\psi\,\tau+
  \sin\psi\,\theta\times\tau,\ \cdot\,]$ is the fibre rotation, so $\partial_\psi=E_1$.
* Orientation: $\gamma_u\times\dot\gamma_u=u$. Then for any $g$ with $ge_3=u$, $IF(u)=\int_0^{2\pi}F(gR_3(t))\,dt$. The opposite
  orientation replaces $IF(u)$ by $IF(-u)$ and changes no norm used below.
* $\nabla\rho,\nabla^2\rho$: Riemannian gradient and covariant Hessian on $S^2$ (equivalently the tangential parts of the Euclidean
  derivatives of the 0-homogeneous extension). Along a unit-speed great circle, $\frac{d}{dt}\rho(\gamma)=\langle\nabla\rho,\dot\gamma\rangle$
  and $\frac{d^2}{dt^2}\rho(\gamma)=\nabla^2\rho(\dot\gamma,\dot\gamma)$.
* Funk transform: $Rh(u)=\int_0^{2\pi}h(\gamma_u(t))\,dt=I(h\circ\pi)(u)$, where $\pi(\theta,\tau)=\theta$.
* $w_a:=\binom{2a}{a}4^{-a}=\frac{(2a-1)!!}{(2a)!!}$, $a\ge0$.

---

## R1 — smoothing of the X-ray transform on $SS^2$: **[proved]**

**Theorem R1.** For $F\in L^2(SS^2)$ with distributional $\partial_\psi F\in L^2$,
$$\|IF\|_{H^{1/2}}^2\le 4\pi^2K\,\big(\|F\|_{L^2(\bar\mu)}^2+\|\partial_\psi F\|_{L^2(\bar\mu)}^2\big),\qquad
K=\sup_{l\ge0}T_l,\quad T_l=\sqrt{1+l(l+1)}\,\kappa_l,\quad \kappa_l=\sum_{a+b=l}\frac{w_aw_b}{1+(a-b)^2}.$$
The constant is sharp, and $\coth\frac\pi2=1.090331\le K\le 1.102967$. Hence $\|IF\|_{H^{1/2}}\le 2\pi\sqrt K(\|F\|+\|\partial_\psi F\|)$ with
$2\pi\sqrt K\le 6.5988<14.5725=4\sqrt{\pi(2\zeta(3/2)-1)}$.

**Step 1 (Peter–Weyl; exact multipliers).** Let $(\pi_l,V_l)$, $\dim V_l=2l+1$, be the irreducible unitary representations. Fix an
orthonormal weight basis $e_{-l},\dots,e_l$ with $\pi_l(R_3(t))e_n=e^{int}e_n$, and put
$\phi^l_{mn}(g)=\sqrt{2l+1}\,\langle\pi_l(g)e_n,e_m\rangle$. By Peter–Weyl and Schur orthogonality, $\{\phi^l_{mn}\}$ is an orthonormal
basis of $L^2(\bar\mu)$. Write $F=\sum c^l_{mn}\phi^l_{mn}$ and $c^l_m=(c^l_{mn})_n\in\mathbb C^{2l+1}$.

* *X-ray transform.* $\phi^l_{mn}(gR_3(t))=e^{int}\phi^l_{mn}(g)$, so $I\phi^l_{mn}=2\pi\delta_{n0}\phi^l_{m0}$. Each $\phi^l_{m0}$ is
  right-$R_3$-invariant, hence a function of $u=ge_3$. The push-forward of $\bar\mu$ under $g\mapsto ge_3$ is $\bar\sigma$, so these
  $2l+1$ functions are orthonormal in $L^2(\bar\sigma)$. They span a left-invariant subspace carrying a representation equivalent to
  $\pi_l$; since $L^2(S^2)=\bigoplus\mathcal H_l$ is multiplicity-free, that subspace is $\mathcal H_l$. Also
  $\|IF\|_{L^2(\bar\sigma)}\le2\pi\|F\|_{L^2(\bar\mu)}$ (Cauchy–Schwarz and Fubini). Therefore
  $$ (IF)_l=2\pi\sum_m c^l_{m0}\phi^l_{m0},\qquad \|(IF)_l\|^2_{L^2(\bar\sigma)}=4\pi^2\sum_m|c^l_{m0}|^2 .$$
* *Fibre derivative.* $E_1\phi^l_{mn}=\sum_{n'}(A_l)_{n'n}\phi^l_{mn'}$, where $A_l=d\pi_l(L_1)$ is skew-Hermitian. Since $E_1^*=-E_1$
  (Haar measure is invariant under the flow of $E_1$), the distributional $E_1F$ has coefficient vectors $A_lc^l_m$, so
  $\|\partial_\psi F\|^2=\sum_{l,m}|A_lc^l_m|^2$.
* *Multipliers in fibre-Fourier modes.* $L_1$ is conjugate to $L_3$, so $A_l$ has simple eigenvalues $ik$, $|k|\le l$, with unit
  eigenvectors $f_k$. Put $\Psi^l_{mk}(g)=\sqrt{2l+1}\langle\pi_l(g)f_k,e_m\rangle$. Then $\partial_\psi\Psi^l_{mk}=ik\,\Psi^l_{mk}$ and
  $I\Psi^l_{mk}=2\pi\langle f_k,e_0\rangle\,\phi^l_{m0}$: on the $(l,k)$ block, $I$ is $2\pi\langle f_k,e_0\rangle$ times an isometry
  onto $\mathcal H_l$. By Step 2, $|\langle f_k,e_0\rangle|^2=w_{(l+k)/2}\,w_{(l-k)/2}$ if $l+k$ is even, and $0$ otherwise. For
  $k=0$ this is the Funk–Hecke multiplier $2\pi|P_l(0)|$.

**Step 2 (overlaps).** Model $V_l=\mathcal H_l$ with $(\pi_l(g)Y)(x)=Y(g^{-1}x)$ and the $L^2(\bar\sigma)$ inner product. Then
$e_0=\sqrt{2l+1}P_l(x_3)$, and $f_k=\sqrt{4\pi}\,Y^k_l$ are the harmonics with polar axis $e_1$ (orthonormal in $d\sigma$, area
$4\pi$). The addition theorem $P_l(\langle x,e_3\rangle)=\frac{4\pi}{2l+1}\sum_kY_l^k(x)\overline{Y_l^k(e_3)}$ gives
$|\langle e_0,f_k\rangle|^2=\frac{4\pi}{2l+1}|Y^k_l(e_3)|^2$. Relative to the axis $e_1$, the point $e_3$ has polar angle $\pi/2$, so
this equals $\frac{(l-|k|)!}{(l+|k|)!}P_l^{|k|}(0)^2$. Now use $P_l^k(0)=0$ for $l+k$ odd and $|P_l^k(0)|=\frac{(l+k-1)!!}{(l-k)!!}$
for $l+k$ even, together with $(2b)!=(2b)!!(2b-1)!!$. With $a=\frac{l+k}2$ and $b=\frac{l-k}2$ this becomes
$\frac{(2b-1)!!}{(2b)!!}\cdot\frac{(2a-1)!!}{(2a)!!}=w_aw_b$. This was checked against explicit matrices
$J_1=\frac12(J_++J_-)$ for $l\le30$; the error is $\le10^{-15}$ (`r1_multipliers_out.txt`, part (a)).

**Step 3 (block inequality).** Put $J=iA_l$ (Hermitian). Then $|c|^2+|A_lc|^2=\langle(1+J^2)c,c\rangle$, and by Cauchy–Schwarz
$$|c_0|^2=|\langle(1+J^2)^{1/2}c,(1+J^2)^{-1/2}e_0\rangle|^2\le\kappa_l\,(|c|^2+|A_lc|^2),\qquad
\kappa_l=\langle(1+J^2)^{-1}e_0,e_0\rangle=\sum_k\frac{|\langle e_0,f_k\rangle|^2}{1+k^2}=\sum_{a+b=l}\frac{w_aw_b}{1+(a-b)^2},$$
with equality for $c=(1+J^2)^{-1}e_0$.

**Step 4 (summation; sharpness).**
$\|IF\|^2_{H^{1/2}}=4\pi^2\sum_l\sqrt{1+l(l+1)}\sum_m|c^l_{m0}|^2\le4\pi^2\sum_lT_l\sum_m(|c^l_m|^2+|A_lc^l_m|^2)\le4\pi^2K(\|F\|^2+\|\partial_\psi F\|^2)$.
Taking $F=\sum_n c_n\phi^l_{0n}$ with the extremal $c$ shows the factor $T_l$ is attained for each $l$, so $4\pi^2K$ is the best
constant in this form.

**Step 5 (bounds for $K$).**
1. *Wallis-type bounds:* $\frac1{\pi(a+1/2)}\le w_a^2\le\frac1{\pi(a+1/4)}$. The sequence $\pi w_a^2(a+\tfrac14)$ increases, because
   its ratio is $\frac{16a^3+36a^2+24a+5}{16a^3+36a^2+24a+4}>1$. The sequence $\pi w_a^2(a+\tfrac12)$ decreases, with ratio
   $\frac{(2a+1)(2a+3)}{(2a+2)^2}<1$. Both tend to $1$ (Wallis).
2. *Tail bound.* Write $k=a-b$ and $L=l+\frac12$. Then $(a+\frac14)(b+\frac14)=\frac{L^2-k^2}4$, so
   $w_aw_b\le\frac{2}{\pi\sqrt{L^2-k^2}}$. Using $\sqrt{1+x}\le1+\frac x2$ with $x=\frac{k^2+3/4}{L^2-k^2}$, and $k^2+\frac34\le1+k^2$,
   $$T_l\le\frac2\pi\sum_{|k|\le l,\ k\equiv l\,(2)}\frac{1}{1+k^2}+\frac1\pi\sum_{|k|\le l}\frac{1}{L^2-k^2}
   \le\coth\tfrac\pi2+\frac{2+\ln(2l+1)}{\pi(l+\frac12)} .$$
   Here $\sum_{k\ \mathrm{even}}\frac1{1+k^2}=\frac\pi2\coth\frac\pi2$ and $\sum_{k\ \mathrm{odd}}\frac1{1+k^2}=\frac\pi2\tanh\frac\pi2$. Also
   $\sum_{|k|\le l}\frac1{L^2-k^2}=\frac1L\sum_{j=0}^{2l}\frac1{j+1/2}\le\frac{2+\ln(2l+1)}{L}$, by convexity of $1/x$. The right side
   decreases in $l$; for $l\ge201$ it is $\le1.102967$.
3. *Small $l$:* exact rational arithmetic gives $T_l^2\le(1.1030)^2$ for all $l\le200$, with $\max_{l\le200}T_l=1.0903246$ at $l=200$.
   Along even $l$ the values increase toward $\coth\frac\pi2$; along odd $l$ toward $\tanh\frac\pi2$.
4. *Lower bound.* By (1) and AM–GM, $w_aw_b\ge\frac{2}{\pi(l+1)}$, so for even $l$:
   $T_l\ge\frac{2\sqrt{1+l(l+1)}}{\pi(l+1)}\sum_{|k|\le l,\ k\ \mathrm{even}}\frac1{1+k^2}\to\coth\frac\pi2$.

So $K\in[1.090331,1.102967]$; numerically $K=\coth\frac\pi2$ (not attained), and the sharp $\ell^2$-form constant is
$2\pi\sqrt{\coth(\pi/2)}=6.5608$.

**Numerical cross-check of normalizations** (`r1_quadrature_check_out.txt`). Exact quadrature on $SO(3)$ for the extremizers
in degrees 1 and 2 reproduces $\|IF\|^2_{H^{1/2}}/(4\pi^2(\|F\|^2+\|\partial_\psi F\|^2))=0.866025=T_1$ and $1.058301=T_2$.
Non-extremal right vectors give smaller ratios.

### Funk lower bound (used in R2)

**Lemma F.** For even $h\in L^2(S^2)$: $\|Rh\|_{H^{1/2}}\ge2\pi\sqrt{c_0}\,\|h\|_{L^2(\bar\sigma)}$ with $c_0=\frac2\pi$ (best possible; an infimum, not attained).

*Proof.* By Funk–Hecke, $(Rh)_l=2\pi P_l(0)h_l$, and $h_l=0$ for odd $l$. With $l=2a$, $P_l(0)^2=w_a^2$, so it suffices to show
$s_a:=\sqrt{4a^2+2a+1}\,w_a^2\ge\frac2\pi$. Let $f(a)=\pi w_a^2\big(a+\frac14+\frac3{16(2a+1)}\big)$. Then $f(a+1)<f(a)$ is
equivalent to $-(32a^2+46a+21)/(16(2a+1)(2a+3))<0$ (sympy, `r1_multipliers_out.txt` (c)), and $f(a)\to1$; hence $f\ge1$. Also
$4a^2+2a+1-\big(2a+\frac12+\frac3{8(2a+1)}\big)^2=\frac{3(16a+5)}{64(2a+1)^2}>0$. Therefore
$s_a\ge 2\big(a+\frac14+\frac{3}{16(2a+1)}\big)w_a^2=\frac{2f(a)}\pi\ge\frac2\pi$. Since $s_a\to\frac2\pi$, the constant is best
possible. ∎

---

## R2 — $C^2$-local uniqueness: **[proved]** (main claim and stability; the "in particular" sentence needs a one-word fix)

**Theorem R2.** Let $\rho_1,\rho_2\in C^2(S^2)$ be even and positive, $m=\min(\min\rho_1,\min\rho_2)$, and
$\|\nabla\rho_i\|_\infty\le\varepsilon m$, $\|\nabla^2\rho_i\|_\infty\le\varepsilon m$ with $\varepsilon=0.1$. Then
$$\|\rho_1-\rho_2\|_{L^2(\bar\sigma)}\le C\,\|\mathrm{per}_{\rho_1}-\mathrm{per}_{\rho_2}\|_{H^{1/2}},\qquad
C=\frac{1}{2\pi(\sqrt{2/\pi}-\sqrt K\,\delta)}\le0.2772,\quad \delta=0.2130 .$$
In particular, equal perimeters imply $\rho_1=\rho_2$.

**Step 1 (exact identity, no derivative of $h$).** Put $\rho_s=(1-s)\rho_2+s\rho_1$ and $h=\rho_1-\rho_2$ (even, $C^2$). Fix $u$ and write
dots for $d/dt$ along $\gamma_u$, and $\Phi_s=\sqrt{\rho_s^2+\dot\rho_s^2}$ ($\rho_s\ge m>0$). Differentiating under the integral,
$$\frac{d}{ds}\mathrm{per}_{\rho_s}(u)=\int_0^{2\pi}\frac{\rho_sh+\dot\rho_s\dot h}{\Phi_s}\,dt=\int_0^{2\pi}\Big(\frac{\rho_s}{\Phi_s}-\frac{d}{dt}\frac{\dot\rho_s}{\Phi_s}\Big)h\,dt
=\int_0^{2\pi}k_s\,h\,dt,\qquad k_s=\frac{\rho_s(\rho_s^2+2\dot\rho_s^2-\rho_s\ddot\rho_s)}{(\rho_s^2+\dot\rho_s^2)^{3/2}}.$$
The integration by parts is legitimate: $t\mapsto\dot\rho_s/\Phi_s$ is $C^1$ and periodic. The identity was checked symbolically (`r2_check_out.txt` (1)).
So $k_s$ is $\rho_s$ times the curvature of the section curve. Since $\dot\rho_s=\langle\nabla\rho_s,\dot\gamma\rangle$ and
$\ddot\rho_s=\nabla^2\rho_s(\dot\gamma,\dot\gamma)$, $k_s$ is the restriction to the lift of $\gamma_u$ of the continuous function
$$k_s(\theta,\tau)=\frac{1+2p^2-q}{(1+p^2)^{3/2}},\qquad p=\frac{\langle\nabla\rho_s(\theta),\tau\rangle}{\rho_s(\theta)},\quad q=\frac{\nabla^2\rho_s(\theta)(\tau,\tau)}{\rho_s(\theta)}.$$
Integrating in $s$ gives, with $W:=\int_0^1k_s\,ds\in C(SS^2)$,
$$\boxed{\ \mathrm{per}_{\rho_1}-\mathrm{per}_{\rho_2}=I\big(W\cdot h\circ\pi\big)\ }\qquad(\text{checked numerically to }2\cdot10^{-15},\ \texttt{r2\_check\_out.txt}\ (3)).$$

**Why no derivative is lost.** For fixed $\theta$, $W(\theta,\cdot)$ depends on $\tau$ only through $\langle\nabla\rho_s(\theta),\tau\rangle$
and $\nabla^2\rho_s(\theta)(\tau,\tau)$. The fibre derivative $\partial_\psi$ keeps the base point fixed, so $\partial_\psi W$ involves
only $\nabla\rho_s(\theta)$ and $\nabla^2\rho_s(\theta)$. The naive route avoids the integration by parts and applies R1 to
$(a-1)h+b\dot h$, where $a=\int_0^1\rho_s/\Phi_s\,ds$ and $b=\int_0^1\dot\rho_s/\Phi_s\,ds$. Then $\partial_\psi F$ contains $\nabla h$,
and one derivative is lost. (Equivalently, one might fear that $\partial_\psi X b$ contains third derivatives; it does not, since $Xb$
is an explicit function of $(\rho_s,\nabla\rho_s,\nabla^2\rho_s)(\theta)$ and $\tau$.)

**Step 2 (pointwise bounds).** At $(\theta,\tau)$ put $\tau^\perp=\theta\times\tau$, $g=\nabla\rho_s/\rho_s$, $H=\nabla^2\rho_s/\rho_s$,
$p=\langle g,\tau\rangle$, $p'=\langle g,\tau^\perp\rangle$, $q=H(\tau,\tau)$, $r=H(\tau,\tau^\perp)$. By linearity in $s$ and
$\rho_s\ge m$: $p^2+p'^2=|g|^2\le\varepsilon^2$ and $q^2+r^2=|H\tau|^2\le\|H\|^2\le\varepsilon^2$. Since $\partial_\psi\tau=\tau^\perp$ and
$\partial_\psi\tau^\perp=-\tau$, we have $\partial_\psi p=p'$ and $\partial_\psi q=2r$, and (sympy-verified)
$$\partial_\psi k_s=\frac{pp'(1-2p^2+3q)-2r(1+p^2)}{(1+p^2)^{5/2}} .$$
With $\varepsilon=0.1$: the map $x\mapsto\frac{1+2x}{(1+x)^{3/2}}$ increases on $[0,0.01]$ from $1$ to $1.004889$, so
$|k_s-1|\le0.0049+|q|\le0.1049$. Also $|\partial_\psi k_s|\le|pp'|(1+2p^2+3|q|)+2|r|\le0.005\cdot1.32+2|r|\le0.0066+2|r|\le0.2066$.
Writing $q=0.1\cos\phi$ and $r=0.1\sin\phi$ (the bound is monotone in $|q|,|r|$),
$$(k_s-1)^2+(\partial_\psi k_s)^2\le(0.0049+|q|)^2+(0.0066+2|r|)^2\le0.04-0.03\cos^2\phi+0.00098|\cos\phi|+0.00528+0.0000676\le0.045356=:\delta^2 .$$
The numerical supremum is $0.041476$ ($\delta\approx0.2037$). By Jensen in $\mathbb R^2$,
$(W-1)^2+(\partial_\psi W)^2=|\int_0^1(k_s-1,\partial_\psi k_s)ds|^2\le\delta^2$ pointwise on $SS^2$. Differentiation under $\int ds$ is fine because
$\partial_\psi k_s$ is jointly continuous.

**Step 3 (closing).** Put $F=(W-1)\,h\circ\pi$. Then $\partial_\psi F=(\partial_\psi W)\,h\circ\pi$ (since $\partial_\psi(h\circ\pi)=0$),
and both are continuous. Also $Rh=I(h\circ\pi)=(\mathrm{per}_{\rho_1}-\mathrm{per}_{\rho_2})-IF$. Since the push-forward of $\bar\mu$
under $\pi$ is $\bar\sigma$, $\|F\|^2+\|\partial_\psi F\|^2=\int[(W-1)^2+(\partial_\psi W)^2]h^2\le\delta^2\|h\|^2$. Lemma F and Theorem R1 give
$$2\pi\sqrt{2/\pi}\,\|h\|\le\|Rh\|_{H^{1/2}}\le\|\mathrm{per}_{\rho_1}-\mathrm{per}_{\rho_2}\|_{H^{1/2}}+2\pi\sqrt K\,\delta\,\|h\| .$$
With $\sqrt K\delta\le1.050222\cdot0.212970=0.22367<0.797885=\sqrt{2/\pi}$, this gives the theorem with $C\le0.27717$. ∎

*Margin checks:*
* Sharp form: $K\delta^2\le0.0501$ versus $c_0=0.6366$.
* With the claimed constant in its sum form, $\|IF\|\le C_X(\|F\|+\|\partial_\psi F\|)\le C_X(\sup|W-1|+\sup|\partial_\psi W|)\|h\|$, the
  closing condition is $14.5725\cdot(0.1049+0.2066)=4.539<\sqrt{8\pi}=5.013$. It holds, with about 9% margin.
* Numerically (sharp $K$, pointwise supremum of $\delta(\varepsilon)$), the argument closes for $\varepsilon$ up to about $0.367$.
* Random pairs of perturbed spheres satisfying the hypotheses gave ratios $\|h\|/\|\Delta\mathrm{per}\|_{H^{1/2}}\le0.195$. That is below
  $C=0.277$ and close to the linearized value $1/(2\pi\sqrt{c_0})=0.1995$ (`r2_check_out.txt` (4)).

**Corollary (corrected "in particular").** Let $K$ be an origin-symmetric star body with constant section perimeter $P$, and suppose
$\|\rho/r-1\|_{C^2}\le0.09$ for some $r>0$, where $\|f\|_{C^2}\ge\max(\|f\|_\infty,\|\nabla f\|_\infty,\|\nabla^2f\|_\infty)$ for any
standard $C^2$ norm. Then $K=cB$ with $c=P/2\pi$ and $|c/r-1|\le0.09$.

*Proof.* Take $\rho_1=\rho$ and $\rho_2\equiv c$. Since $P\ge\int_{C_u}\rho\ge2\pi\cdot0.91r$, we have $m\ge0.91r$. Then
$\|\nabla\rho\|,\|\nabla^2\rho\|\le0.09r\le0.1\cdot0.91r\le0.1m$, so Theorem R2 gives $\rho\equiv c$. ∎

As literally written ("is $rB$") the sentence is **false**: $\rho\equiv1.05$ and $r=1$ satisfy the hypotheses, but $K=1.05B\ne rB$.

---

## R3 — families: **[proved]**

Let $\Lambda$ be an interval and $\lambda\mapsto\rho_\lambda\in C^2(S^2)$ continuous, with $\rho_{\lambda_0}\equiv1$ and
$\mathrm{per}_{\rho_\lambda}$ constant for each $\lambda$. Let $S=\{\lambda:\rho_\lambda\ \text{is constant}\}\ni\lambda_0$.

* $S$ is closed: $C^0$ limits of constants are constant.
* $S$ is open: if $\rho_\lambda\equiv c$, then $\|\rho_{\lambda'}/c-1\|_{C^2}=\|\rho_{\lambda'}-\rho_\lambda\|_{C^2}/c\le0.09$ for
  $\lambda'$ near $\lambda$, and the corrected Corollary gives $\rho_{\lambda'}$ constant.

$\Lambda$ is connected, so $S=\Lambda$: every member is a ball centered at the origin (the radius may vary with $\lambda$). ∎

---

## R4 — bodies of revolution: **[proved]**

Setting: the axis is $\mathbb Re_3$ (an axis of revolution of an origin-symmetric body passes through its center), and
$\rho(\theta)=g(\theta_3)$ with $g$ even, positive and continuous on $[-1,1]$. For $u\in S^2$ put $s=\sqrt{1-u_3^2}\in[0,1]$.

**Lemma 4.1 (reduction).** If $g$ is Lipschitz on $[0,s]$, then
$$\mathrm{per}(u)=P(s):=4\int_0^{\pi/2}\!\sqrt{g(s\sin t)^2+s^2\cos^2t\,g'(s\sin t)^2}\,dt=4\int_0^s\Big(\frac{g(z)}{\sqrt{s^2-z^2}}+E_s(z)\Big)dz,$$
where $E_s=\sqrt{\frac{g^2}{s^2-z^2}+g'^2}-\frac{g}{\sqrt{s^2-z^2}}=\frac{g'^2\sqrt{s^2-z^2}}{g+\sqrt{g^2+g'^2(s^2-z^2)}}\in[0,|g'|]$.

*Proof.* For $u=(s,0,\sqrt{1-s^2})$ the circle $\gamma(t)=\cos t\,e_2+\sin t\,(u\times e_2)$ has $\gamma_3=s\sin t$. The four quarter arcs
contribute equally ($g$ is even), and $z=s\sin t$ gives the second form. This was checked against direct 3D integration to
$2\cdot10^{-15}$ (`r4_check_out.txt` (a)). ∎

**Lemma 4.2 (Abel identity).** If $g$ is Lipschitz on $[0,y]$ and $c\in\mathbb R$, then
$$\Lambda_c(y):=\int_0^y\frac{s\,(P(s)-2\pi c)}{4\sqrt{y^2-s^2}}\,ds=\frac\pi2\int_0^y(g-c)\,dz+\int_0^yQ(y,z)\,dz,$$
$$Q(y,z)=\int_z^y\frac{sE_s(z)}{\sqrt{y^2-s^2}}ds=\frac{g'(z)^2(y^2-z^2)}2\int_0^1\sqrt{\tfrac v{1-v}}\,\frac{dv}{g(z)+\sqrt{g(z)^2+g'(z)^2(y^2-z^2)v}} .$$
Moreover $\Lambda_c\in C^1$ and
$$\Lambda_c'(y)=\frac\pi2\,(g(y)-c)+\frac y2\int_0^yg'(z)^2\,\Theta(y,z)\,dz,\qquad
\Theta(y,z)=\int_0^1\sqrt{\tfrac v{1-v}}\,\frac{dv}{\sqrt{g(z)^2+g'(z)^2(y^2-z^2)v}}\in\big(0,\tfrac{\pi}{2g(z)}\big].$$

*Proof.*
* The substitution $s^2=z^2+(y^2-z^2)v$ gives $\int_z^y\frac{s\,ds}{\sqrt{(y^2-s^2)(s^2-z^2)}}=\frac\pi2$.
* Fubini (the integrands are absolutely integrable) and $4\int_0^s\frac{dz}{\sqrt{s^2-z^2}}=2\pi$ give the identity. The same
  substitution gives the formula for $Q$.
* With $\lambda=y^2-z^2$ and $R=\sqrt{g^2+g'^2\lambda v}$, one has $\partial_\lambda\frac{\lambda}{g+R}=\frac1{g+R}-\frac{R-g}{2R(g+R)}=\frac1{2R}$.
  Hence $\partial_yQ=\frac y2g'(z)^2\Theta(y,z)$.
* $0\le Q(y,z)\le\frac{\pi g'(z)^2}{8g(z)}(y^2-z^2)$, so $Q(y,y)=0$, and $\partial_yQ$ is bounded. Differentiating under the integral
  sign therefore yields $\Lambda_c'$, which is continuous by dominated convergence. ∎

Both formulas were checked numerically for a random non-constant $g$: the identity to $10^{-16}$, the derivative to $10^{-9}$ (`r4_check_out.txt` (b),(c)).

**Proposition 4.3 (key formula).** Suppose $g$ is Lipschitz on $[0,y_0]$ and $\mathrm{per}(u)=2\pi c$ whenever $s(u)\le y_0$. Then
$c=g(0)$, and for $y\in[0,y_0]$
$$g(y)=g(0)-\frac y\pi\int_0^yg'(z)^2\,\Theta(y,z)\,dz\qquad\text{(in particular } g\le g(0)\text{, i.e. }K\subset g(0)B).$$

*Proof.* $P(0)=2\pi g(0)$ (the equator), so $c=g(0)$. Then $\Lambda_c\equiv0$ on $[0,y_0]$; differentiate using Lemma 4.2. ∎

**Theorem 4.4 ($C^1$ star bodies).** If $\rho\in C^1(S^2)$ (indeed $g\in C^1([0,1))$ suffices) and all central sections have the same
perimeter, then $K$ is a ball.

*Proof.* Differentiating 4.3 (all terms are now continuous), with $\Xi:=\Theta+y\partial_y\Theta$:
$$g'(y)=-\frac{y}{2g(y)}g'(y)^2-\frac1\pi\int_0^yg'(z)^2\,\Xi(y,z)\,dz,\qquad
\Xi(y,z)=\int_0^1\sqrt{\tfrac v{1-v}}\,\frac{g(z)^2-g'(z)^2z^2v}{(g(z)^2+g'(z)^2(y^2-z^2)v)^{3/2}}dv .$$
This gives the bound $|\Xi|\le\frac{\pi}{2g}+\frac{3\pi g'^2z^2}{8g^3}$. Let $y_*=\sup\{y<1:\ g'\equiv0\text{ on }[0,y]\}$; the set
contains $0$ because $g'(0)=0$ by evenness. Suppose $y_*<1$. Then $g'(y_*)=0$. For small $h>0$ let
$M=\max_{[y_*,y_*+h]}|g'|\le1$ and $\mu=\min_{[0,y_*+h]}g$. Because $g'=0$ on $[0,y_*]$, for $y\in[y_*,y_*+h]$
$$|g'(y)|\le M^2\Big[\frac1{2\mu}+h\Big(\frac1{2\mu}+\frac{3}{8\mu^3}\Big)\Big]=:C_hM^2 .$$
So $M\le C_hM^2$. Since $M=M(h)\to0$ while $C_h$ stays bounded, $M(h)=0$ for small $h$, contradicting the definition of $y_*$.
Hence $g'\equiv0$ on $[0,1)$, so $g\equiv g(0)$ by continuity, and $K=g(0)B$. ∎

**Theorem 4.5 (convex bodies, no smoothness).** An origin-symmetric convex body of revolution with all central sections of equal
perimeter is a ball.

*Proof.* The origin is interior, so $\rho$ is Lipschitz on $S^2$ and $g$ is Lipschitz on $[-1,1]$. Proposition 4.3 with $y_0=1$
gives $K\subset cB$ with $c=g(0)$. Each section $K\cap u^\perp$ is then a planar convex body inside the disc $cB\cap u^\perp$, with
the same perimeter $2\pi c$. By Cauchy's formula $\mathrm{per}=\int_0^{2\pi}h_{(\cdot)}$, where support functions satisfy
$h_{K\cap u^\perp}\le h_{cB\cap u^\perp}$ and differ on an open set unless the bodies coincide; so perimeter is strictly monotone under
strict inclusion of convex bodies. Hence $K\cap u^\perp=cB\cap u^\perp$ for every $u$, and $K=cB$. ∎

*Where smoothness enters.* The identity in 4.3 holds for every Lipschitz $g$; the quadratic relation for $g'$ above has the two roots
$\approx -B$ and $\approx-2g/y$. $C^1$ forces the small root, and convexity is used only through $K\subset g(0)B$. Dropping both
allows switching to the large root, which is R5.

---

## R5 — convexity is needed: **[proved]** (explicit construction)

**Lemma 5.1 (converse of 4.3).** Let $g$ be Lipschitz on $[0,1]$, extended evenly, with $g(0)=1$ and
$g(y)=1-\frac y\pi\int_0^yg'^2\Theta(y,z)dz$ for all $y\in[0,1]$. Then every central section has perimeter $2\pi$.

*Proof.* By Lemma 4.2 with $c=1$ (valid up to $y=1$), $\Lambda_1'\equiv0$ and $\Lambda_1(0)=0$, so $\Lambda_1\equiv0$. $P$ is
continuous: $P(s)=4\int_0^{\pi/2}g(s\sin t)dt+4\int_0^sE_s$, with $0\le E_s\le|g'|$, continuous by dominated convergence.
Abel uniqueness then applies: multiply $\Lambda_1(y)=0$ by $\frac{y}{\sqrt{x^2-y^2}}$, integrate over $y\in[0,x]$ and use
$\int_s^x\frac{y\,dy}{\sqrt{(x^2-y^2)(y^2-s^2)}}=\frac\pi2$ to get $\int_0^x s\phi(s)\,ds=0$ for all $x$, where $\phi(s)=P(s)-2\pi$.
Hence $P\equiv2\pi$. ∎

**Lemma 5.2 (equation with memory).** Let $X=g'$ be continuous on each of finitely many intervals partitioning $[0,1]$, let $g(0)=1$,
and suppose that off finitely many points
$$\frac{y}{2g(y)}X(y)^2+X(y)+B(y)=0,\qquad B(y)=\frac1\pi\int_0^yX(z)^2\,\Xi(y,z)\,dz .$$
Then the hypothesis of 5.1 holds.

*Proof.* $D(y)=g(y)-1+\frac y\pi\int_0^yX^2\Theta$ is Lipschitz with $D(0)=0$. At every continuity point of $X$,
$D'=X+\frac y{2g}X^2+B=0$, using $\Theta(y,y)=\frac\pi{2g(y)}$ and $\Theta+y\partial_y\Theta=\Xi$. Hence $D\equiv0$. ∎

The two roots are $\Phi_\pm(y,g,B)=\frac gy\big(-1\pm\sqrt{1-2yB/g}\big)$; note $\Phi_+=\frac{-2B}{1+\sqrt{1-2yB/g}}$.

**Construction.** Fix $\varepsilon\in(0,1)$, $z_0=\frac12$, $\eta=\min(4\cdot10^{-4},\varepsilon/60)$, $y_1=\frac12+\eta$,
$\delta=110\eta$, $I_1=(\frac12,y_1]$, $I_2=(y_1,1]$. For $X\in L^\infty(0,1)$ let $g_X=1+\int_0^yX$, let $B_X$ be as above, and define
$$\mathcal TX=0\ \text{on }[0,\tfrac12],\qquad \mathcal TX=\Phi_-(y,g_X,B_X)\ \text{on }I_1\ (\text{steep root}),\qquad \mathcal TX=\Phi_+(y,g_X,B_X)\ \text{on }I_2\ (\text{small root}).$$
Let $\mathcal S=\{X:\ X=0\text{ on }[0,\frac12],\ |X|\le5\text{ on }I_1,\ |X|\le\delta\text{ on }I_2\}$.

*Invariance* (arithmetic in `r5_constants_out.txt`). For $X\in\mathcal S$:
* $|g_X-1|\le5\eta+\delta/2=60\eta\le0.024$, so $g\in[0.9,1.1]$.
* $|\Xi|\le\frac\pi{2g}+\frac{3\pi X^2z^2}{8g^3}$, which is $\le12.254$ on $I_1$ and $\le1.749$ on $I_2$.
* $|B_X|\le97.51\eta+0.2783\delta^2\le98.86\eta\le0.0396$.
* On $I_1$: $|2yB/g|\le0.045$ and $|\Phi_-|\le\frac{1.1}{0.5}(1+\sqrt{1.045})\le4.45\le5$.
* On $I_2$: $|2yB/g|\le0.088$ and $|\Phi_+|\le\frac{2|B|}{1+\sqrt{0.912}}\le101.2\eta\le\delta$.

So $\mathcal T\mathcal S\subset\mathcal S$.

*Contraction.* On the relevant compact range, $\Phi_\pm$ is smooth in $(g,B)$ (discriminant $\ge0.9$, $y\ge\frac12$), and
$(x,\gamma)\mapsto x^2\Xi(y,z;\gamma,x)$ is $C^1$ with bounded derivatives (differentiate under $\int dv$). Hence
$|\mathcal TX(y)-\mathcal TY(y)|\le L\int_0^y|X-Y|$ for some finite $L$. In the Bielecki norm $\|X\|_*=\operatorname{ess\,sup}e^{-2Ly}|X(y)|$,
$\mathcal T$ is a $\frac12$-contraction of the complete set $\mathcal S$. The unique fixed point $X$ is continuous on $[0,\frac12]$,
$I_1$ and $I_2$, because $g_X$ and $B_X$ are continuous in $y$.

*Conclusion.* Let $g=g_X$ and $K_\varepsilon=\{r\theta:0\le r\le g(|\theta_3|)\}$. By 5.2 and 5.1, **every central section of
$K_\varepsilon$ has perimeter $2\pi$**. Further:
* $\rho$ is even, Lipschitz ($|g'|\le5$) and positive.
* $1-\varepsilon\le1-60\eta\le g\le1$, the upper bound by 4.3. Hence $(1-\varepsilon)B\subset K_\varepsilon\subset B$.
* $g'$ jumps at $y_1$ by $X(y_1^+)-X(y_1^-)=\frac{2g(y_1)}{y_1}\sqrt{1-2y_1B(y_1)/g(y_1)}\ge3.81>0$. So $g$ is not constant, and
  $K_\varepsilon$ is not a ball.

*Non-convexity.* Let $M$ be the meridian section, with radial function $m(\varphi)=g(\sin\varphi)$, and put $u=1/m$ and
$\varphi_1=\arcsin y_1$. If $K_\varepsilon$ were convex, the gauge of $M$ would be convex. Restricted to the line tangent to the
direction $\varphi_1$, it is $t\mapsto\sqrt{1+t^2}\,u(\varphi_1+\arctan t)$, whose one-sided derivatives at $0$ are $u'(\varphi_1^\pm)$;
convexity would require $u'(\varphi_1^+)\ge u'(\varphi_1^-)$. But $u'=-m'/m^2$ and $m'(\varphi_1^\pm)=X(y_1^\pm)\cos\varphi_1$, so the
upward jump of $X$ gives $u'(\varphi_1^+)<u'(\varphi_1^-)$. So $K_\varepsilon$ is not convex: there is a reflex circle of latitude
$\theta_3=\pm y_1$. ∎

**Numerical confirmation** (`r5_construct.py`, `r5_construct_out.txt`, profile in `r5_profile_z0_0.5_eta_0.01.txt`). The scheme is
second-order trapezoid collocation. Perimeters were then recomputed independently: by the 1D formula at 302 values of $s$, and by
direct 3D great-circle integrals over 40 random planes.

| Case | min $g$ | max deviation of per from $2\pi$ | Jump of $g'$ at $y_1$ |
|---|---|---|---|
| $z_0=0.5$, $\eta=0.01$, grids $\times1,\times2,\times4$ | 0.96042 | $1.26\cdot10^{-6}\to3.15\cdot10^{-7}\to7.87\cdot10^{-8}$ ($O(h^2)$) | $+4.06$ |
| $z_0=0.5$, $\eta=10^{-3}$ | 0.99600 | $6.9\cdot10^{-9}$ | $+4.01$ |
| $z_0=0.5$, $\eta=4\cdot10^{-4}$ (rigorous regime) | 0.99840 | $2.8\cdot10^{-9}$ | $+4.00$ |
| $z_0=0.3$, $\eta=0.02$ | 0.87170 | $2.1\cdot10^{-6}$ | $+6.84$ |

In every case $\max g=1$ to machine precision. As a control, scaling the phase-2 slope by $1.5$ gives deviations $2.4\cdot10^{-2}$,
so the check is sensitive. In the meridian gauge, $u'(\varphi_1^-)=3.65>u'(\varphi_1^+)=-0.14$, confirming non-convexity.

---

## Notes for the coordinator

* No comparison with the written proof was made (this was a blind task; `constructor_A.md` was not read). The comparison belongs to the audit.
* All five statements were reconstructed at level 1. The only defect found is the wording of the "in particular" sentence in R2
  ("is $rB$" should read "is a ball").
* Two outcomes beyond the statements:
  1. The R2 argument closes far beyond $\varepsilon=0.1$ (numerically up to $\approx0.367$ with the sharp $K$).
  2. Every Lipschitz origin-symmetric star body of revolution with constant section perimeter $P$ lies inside the ball of radius
     $P/2\pi$ spanned by its equator (Prop. 4.3).
