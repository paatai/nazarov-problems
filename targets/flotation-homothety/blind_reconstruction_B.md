# Blind reconstruction B (second pass) — target `flotation-homothety` (N123)

**Role:** blind reconstructor. **Level: 1** (only the hypotheses and the claimed conclusions were given; no lemma statements).

**Read:** `targets/ROLES.md`; the published first-pass paper `paper/flotation-homothety/main.tex`; the journal version of
ANRSY (M. A. Alfonseca, F. Nazarov, D. Ryabogin, A. Stancu, V. Yaskin, *Two results on the homothety conjecture for convex
bodies of flotation on the plane*, Rev. Un. Mat. Argentina 69 (2026) 93–108; downloaded to `/tmp`, not saved in the repo).
**Not read:** `constructor_B.md`, `audit_hostile_B.md`, `code_B/`, `NOTE.md`, `AUDIT.md`, and the other first-pass target files.
So I cannot compare my proof with the written one; Section 9 lists the structure of my proof so the coordinator can compare.

Scratch code (evidence only, not used in any proof): `code_blind_B/checks.py`, `code_blind_B/checks2.py`, with outputs
`checks.out`, `checks2.out`.

---

## Verdicts

| Statement | Verdict | What I obtain |
|---|---|---|
| **H1** (Problem `prob:local`, positive answer) | **VALID** | $m=5$ (so $m=9$ holds a fortiori); $\varepsilon=\frac1{25}$ (the direct argument covers every $\varepsilon\le\frac19$; with ANRSY, every $\varepsilon<\frac12$); $\gamma$ an absolute constant of the form $\gamma=\min\{\gamma_2,\ \gamma_1/C_n,\ c_0\,C_n^{-1}(2C_AC_K)^{-3/2}\}$ with $c_0=\frac1{30}$, non-explicit only because the Lipschitz/Faà di Bruno/Kolmogorov constants $C_E,C_G,C_A,C_n,C_K$ below were not evaluated numerically |
| **H2** (uniform neighbourhood on $[D_0,\frac12)$) | **VALID** | $\gamma(D_0)=\min\{\gamma_{\rm H1},\ \gamma_{\rm ANRSY}([D_0,\frac12-\varepsilon_1])\}$; ANRSY Thm 1.1 is used exactly as stated (it needs only $(1-\gamma)B\subset K\subset(1+\gamma)B$) |

**The key idea (H1).** Do not linearise at the disc first. Use two *exact* facts about the body itself, which hold whatever the
size of the perturbation compared with $\lambda$:

* (paper, Lemma `lem:FFpsi` + Remark `rem:defect`) $0\le F-F\circ\psi\le C_*(F')^2$ for every body in $\mathcal K$, where
  $F=\Phi_0(K)$; on a solution $F=c-R_\lambda$ with $R_\lambda=\Phi_\lambda-\Phi_0=\lambda^2\Psi_2+E_\lambda$;
* (new here, Lemma I) the exact identity $q\cdot(q\circ\psi)=F^4/(1+e_1)$, $q=\mathsf r h^3$,
  $e_1=(2hF'^2-hFF''-2h'FF')/(F^2\mathsf r)$, valid for every $K$ with $h\in C^3$ (the Radon identity $q\,(q\circ\psi)=c^4$
  of the paper is the case $F\equiv c$).

With $Q:=-6\Psi_2=F^3/(q\circ\psi)$ these give $|Q-Q\circ\psi|=O(\lambda^2)$ and $Q\cdot Q\circ\psi=c'^2+O(\lambda^2)$, hence
$Q\approx c'$, $q\approx c'^2$, and (stability of the ODE $\mathsf r h^3=$ const) the **expansion estimate**
$$d_2\le C\lambda^2(d_4+d_3^2),\qquad d_j:=\|h-1\|_{C^j}\ \text{(normalised body)}.$$
No multiplier is inverted in this step. Interpolation with the a priori bound $d_5\le C\gamma$ gives $d_2\le C\lambda^3\gamma$.
Only then do we linearise at the disc, with a **derivative-free** remainder bound $\|N\|_{L^2}\le C(d_2+d_1/\lambda)\|v\|_{L^2}$
and the multiplier bound $|m_k(\lambda)|\ge 1.4\lambda^2$ ($k\ge4$ even): the remainder is $O(\gamma)\cdot\lambda^2\|v\|$, so
$v=0$. The degenerate multiplier is inverted only after the body is known to be $O(\gamma\lambda^3)$-close to the disc in $C^2$.

---

## 0. Notation and conventions

As in the paper: $e(\theta)=(\cos\theta,\sin\theta)$, $e'=e(\theta+\frac\pi2)$, $J$ = rotation by $\frac\pi2$, $\det(a,b)=\langle Ja,b\rangle$,
$h=h_K$, $\rho=\rho_K$, $\mathsf r=h+h''$, $x(\beta)=h(\beta)e(\beta)+h'(\beta)e'(\beta)$, $\phi(\beta)=\beta+\arctan(h'/h)$,
$\psi(\theta)=\phi^{-1}(\theta+\frac\pi2)$, $y(\theta)=\rho(\theta+\frac\pi2)e'(\theta)=x(\psi(\theta))$,
$F=\Phi_0(K)=h\,\rho(\cdot+\frac\pi2)=\det(x,y)$, $\ell(\theta,u)$ = length of the chord $K\cap\{\langle x,e(\theta)\rangle=u\}$,
$\Phi_\lambda(\theta)=\frac12\int_0^{h(\theta)}\ell(\theta,\lambda s)\,ds$, $q=\mathsf r h^3$, $\|f\|=\sup|f|$,
$\|f\|_{C^m}=\sum_{j\le m}\|f^{(j)}\|$. Fourier coefficients $\hat f_k=\frac1{2\pi}\int_0^{2\pi}f e^{-ik\theta}d\theta$ and
$\|f\|_{L^2}^2=\frac1{2\pi}\int|f|^2=\sum|\hat f_k|^2$. $P_S$ = Fourier projection onto the frequencies in $S$.

For a normalised body (Section 2) we write $h=1+v$ and
$$d_j:=\|v\|_{C^j}\qquad(j=0,\dots,5).$$
$C,c$ denote **absolute** constants (pure numbers; $m=5$ is fixed), which may change from line to line; named constants
($C_E,C_N,C_*,C_n,C_K,C_A,c_0,\dots$) are fixed once introduced. "Standing smallness" means $d_5\le\gamma_1$ for a suitable
absolute $\gamma_1\le\frac1{100}$; then $d_j\le\gamma_1$ for $j\le5$, $0.99\le h\le1.01$, $0.97\le\mathsf r\le1.03$.
All statements are for $0<\lambda\le\lambda_0:=0.4$.

Facts quoted from the paper and used (all re-checked line by line): Prop. `prop:reform` ($K^D=\lambda K$ iff $\lambda<1$ and
$\Phi_\lambda\equiv c:=\frac{(1/2-D)|K|}{2\lambda}$), Prop. `prop:limit`(b) ($\frac{r^2}{\pi R^2}\lambda\le\frac12-D$ when
$r\le h\le R$), (S1)–(S3), (K1)–(K3), Lemma `lem:chord` (formulas
$\partial_u\beta_+=-1/(\mathsf r(\beta_+)\sin(\beta_+-\theta))$, $\partial_ub=-\cot(\beta_+-\theta)$,
$\partial_u^2b=-1/(\mathsf r(\beta_+)\sin^3(\beta_+-\theta))$, $\ell(\theta,u)=b(\theta,u)+b(\theta,-u)$), Lemma `lem:psi2`
($\Psi_2:=\frac1{12}h^3\partial_u^2\ell(\theta,0)=-F^3/(6\,q\circ\psi)$), Lemma `lem:FFpsi` ($F\ge F\circ\psi$) and the
argument of Remark `rem:defect` (re-derived in Lemma D below, because the paper marks it as unused).

---

## 1. What ANRSY prove (checked in the journal version)

**ANRSY, Theorem 1.1 (p. 94), verbatim content.** *For every compact interval $I\subset(0,\frac12)$ there exists $\gamma>0$ such
that if $K^D=\lambda K$ for some $D\in I$ and $\lambda>0$, $K\subset\mathbb R^2$ is origin-symmetric, and
$(1-\gamma)B\subset K\subset(1+\gamma)B$, then $K$ is an ellipse.* (Bodies may even be star-shaped; closeness is only in the
radial sup-norm; they remark that, by affine invariance, "$(1-\gamma)B\subset K\subset(1+\gamma)B$" may be replaced by
"Banach–Mazur distance to $B$ less than $\gamma$".)

Proof structure (Sections 2–3 there): the floating-body map $\rho\mapsto\rho_\delta$ is *quasi-differentiable* in $C^0$ near the disc
(Lemma 2.3: error $L(\Gamma\|\rho_1-\rho_2\|_{L^1}+Q_{L\sqrt\Gamma}|\rho_1-\rho_2|)$, $L=L(I)$); isotropic position gives
$\|\varphi_2\|_{L^2}\le3\Gamma\|\varphi\|_{L^2}$; the multipliers $\mu_k(\alpha)=\cos\alpha-\frac{\sin k\alpha}{k\sin\alpha}$ satisfy
$c(\alpha)=\min_{k\ge4\text{ even}}\mu_k^2>0$. I checked $c(\alpha)>0$ on all of $(0,\frac\pi2)$: with $\alpha=\frac\pi2-\beta$,
$\mu_k=\sin\beta\mp\frac{\sin k\beta}{k\cos\beta}$ ($k\equiv2$ resp. $0\bmod 4$) vanishes iff $\sin k\beta=\pm\frac k2\sin2\beta$,
impossible for $k\ge4$ since $|\sin(\frac k2\cdot2\beta)|<\frac k2|\sin2\beta|$ for $\beta\in(0,\frac\pi2)$; and
$\mu_k\to\cos\alpha$ uniformly on compacts as $k\to\infty$. So $c$ is continuous and positive, hence bounded below on compact
$\alpha$-intervals, which is what their proof needs.

**What ANRSY do not give.** Their constants degenerate as $D\to\frac12$ ($\alpha\to\frac\pi2$, $\lambda=\cos\alpha\to0$) in two ways:
$c(\alpha)\le\mu_6^2\sim\frac{256}9\beta^6$ (paper, Remark `rem:multipliers`), and Claim 2.1/Lemma 2.3 need
$\pi\Gamma\frac{1+\Gamma}{2\sin\alpha}<\cos\alpha$, i.e. $\Gamma\lesssim\lambda$, with a minimisation window $|\theta-\theta'|\lesssim\sqrt{\Gamma/\lambda}$.
So their argument by itself needs $\Gamma\ll\lambda^{7}$ near $D=\frac12$ — far from uniform. They are used below only on compact
$D$-intervals (H2, and optionally to enlarge $\varepsilon$ in H1).

---

## 2. Set-up and normalisation

**2.1 From $D$ to $\lambda$.** If $L$ is origin-symmetric with $r\le h_L\le R$ and $L^D=\lambda L$, Prop. `prop:limit`(b) gives
$\lambda\le\frac{\pi R^2}{r^2}(\frac12-D)$. Under the standing smallness $R/r\le1.03$, so $D\in(\frac12-\varepsilon,\frac12)$ with
$\varepsilon\le\frac19$ gives $\lambda<\pi(1.03)^2/9<0.38<\lambda_0$. For $\varepsilon=\frac1{25}$: $\lambda<0.14$.
Also $(AK)^D=\lambda AK$ for $A\in\mathrm{GL}(2)$, with the same $D,\lambda$.

**Lemma N0 (normalisation).** There are absolute $\gamma_2>0$, $C_n\ge1$ such that: if $K$ is origin-symmetric and
$\|h_{A_0K}-1\|_{C^5}<\gamma\le\gamma_2$ for some $A_0\in\mathrm{GL}(2)$, then there are $A\in\mathrm{GL}(2)$ and $s>0$ such that
$L=sAK$ satisfies
$$\text{(i) } \|h_L-1\|_{C^5}\le C_n\gamma,\qquad\text{(ii) } \widehat{(h_L)}_0=1,\qquad\text{(iii) } P_{\pm2}(h_L^{-4})=0 .$$
Consequently, with $v=h_L-1$: $\hat v_0=0$ and
$$\|P_{\pm2}v\|_{L^2}\le C_0\,d_0\,\|v\|_{L^2},\qquad C_0=4.7. \tag{2.1}$$

*Proof.* Let $K_1=A_0K$, $h_1=h_{K_1}$. Then $(1+\gamma)^{-1}B\subset K_1^\circ\subset(1-\gamma)^{-1}B$, so the inertia matrix
$M=\int_{K_1^\circ}y\otimes y\,dy$ satisfies $\frac\pi4(1+\gamma)^{-4}I\le M\le\frac\pi4(1-\gamma)^{-4}I$. Put
$S=(\det M)^{1/4}M^{-1/2}$ (symmetric, $\|S-I\|\le C\gamma$). As in ANRSY p. 101, $\int_{SK_1^\circ}\langle x,y\rangle^2dy$ is a
multiple of $|x|^2$, so $\rho_{SK_1^\circ}^4\perp\cos2\theta,\sin2\theta$. Since $(SK_1^\circ)^\circ=S^{-1}K_1$ and
$\rho_{L^\circ}=1/h_L$, the body $S^{-1}K_1$ has $h^{-4}\perp\cos2\theta,\sin2\theta$. Next
$h_{S^{-1}K_1}(\theta)=|S^{-1}e(\theta)|\,h_1(\theta_S)$ with $\theta_S=\arg S^{-1}e(\theta)$; the maps $\theta\mapsto\theta_S-\theta$ and
$\theta\mapsto|S^{-1}e(\theta)|-1$ are real-analytic with $C^5$ norms $\le C\|S-I\|$, so by the Faà di Bruno formula
$\|h_{S^{-1}K_1}-1\|_{C^5}\le C(\|h_1-1\|_{C^5}+\|S-I\|)\le C\gamma$. Finally scale by $s=1/\widehat{(h_{S^{-1}K_1})}_0$,
$|s-1|\le C\gamma$; scaling does not affect (iii). Take $A=S^{-1}A_0$.
For (2.1): $(1+v)^{-4}=1-4v+R_4$ with $|R_4|\le\frac12\cdot20(0.99)^{-6}v^2\le 18.8\,d_0|v|$, so
$0=P_{\pm2}h_L^{-4}=-4P_{\pm2}v+P_{\pm2}R_4$ gives $4\|P_{\pm2}v\|_{L^2}\le\|R_4\|_{L^2}\le18.8\,d_0\|v\|_{L^2}$. $\square$

From now on $L$ is normalised, $h=h_L=1+v$, and (standing smallness) $d_5\le C_n\gamma\le\gamma_1$. In particular
$L\in\mathcal K(r,R,\mathsf r_-,\mathsf r_+)$ with $r\ge0.99$, $R\le1.02$ (bound for $|x|$), $\mathsf r_\pm\in[0.97,1.03]$.

---

## 3. Chord geometry and the $\lambda$-expansion bounds (no solution property used)

**Lemma G (comparison with the disc).** Let $L$ be normalised with standing smallness, $\theta\in\mathbb R$, $|u|\le\frac12$, and
let $\beta_+=\beta_+^L(\theta,u)\in(\theta,\theta+\pi)$, $b=b^L(\theta,u)$ be as in Lemma `lem:chord`. Then

(a) $|\beta_+-\theta-\arccos u|\le1.2\,d_1$, $\ \sin(\beta_+-\theta)\ge0.8$, $\ |b-\sqrt{1-u^2}|\le2.2\,d_1$.

(b) There is an absolute $C_G$ with, for all such $(\theta,u)$ (here $\ell^B(u)=2\sqrt{1-u^2}$ is the disc's chord length),
$$|\partial_u^2\ell^L-\partial_u^2\ell^B|\le C_Gd_2,\quad |\partial_\theta\partial_u^2\ell^L|\le C_Gd_3,\quad
|\partial_\theta^2\partial_u^2\ell^L|\le C_Gd_4,\quad |\partial_u^4\ell^L-\partial_u^4\ell^B|\le C_Gd_4 .$$

*Proof.* (a) $G(\beta)=\langle x_L(\beta),e(\theta)\rangle$ satisfies $|G(\beta)-\cos(\beta-\theta)|\le|x_L(\beta)-e(\beta)|=\sqrt{v^2+v'^2}\le d_1$.
Since $G(\beta_+)=u$, $\cos(\beta_+-\theta)=u+\delta$ with $|\delta|\le d_1$, and $\beta_+-\theta\in(0,\pi)$; $\arccos$ is $1.2$-Lipschitz
on $[-0.51,0.51]$. The other two bounds follow ($b=\langle x_L(\beta_+),e'(\theta)\rangle$, $|b-\sin(\beta_+-\theta)|\le d_1$).

(b) Write $s=\sin(\beta_+-\theta)$, $\kappa=\cos(\beta_+-\theta)$, $\varrho_j=\mathsf r^{(j)}(\beta_+)$. Differentiating
$\langle x(\beta_+),e(\theta)\rangle=u$ and $b=\langle x(\beta_+),e'(\theta)\rangle$ (with $x'=\mathsf re'$) gives the closed system
$$\partial_u\beta_+=-\frac1{\varrho_0s},\quad \partial_\theta\beta_+=\frac b{\varrho_0s},\quad \partial_ub=-\frac\kappa s,\quad
\partial_\theta b=\frac{b\kappa}s-u,$$
$\partial s=\kappa\,(\partial\beta_+-\partial\theta)$, $\partial\kappa=-s\,(\partial\beta_+-\partial\theta)$, $\partial\varrho_j=\varrho_{j+1}\partial\beta_+$
for $\partial\in\{\partial_u,\partial_\theta\}$. Hence every mixed derivative of $b$ is a universal polynomial in
$(s^{-1},\kappa,s,\varrho_0^{-1},\varrho_0,\varrho_1,\varrho_2,\dots,b,u)$, and each differentiation raises the highest $\varrho_j$ by at
most one. Starting from $\partial_u^2b=-1/(\varrho_0s^3)$: $\partial_\theta\partial_u^2b$ and $\partial_u^3b$ involve at most $\varrho_1$, and
$\partial_\theta^2\partial_u^2b$, $\partial_u^4b$ at most $\varrho_2$. So each quantity in (b) is $\Gamma(\mathcal J(\theta,\pm u))$ for a universal
smooth $\Gamma$ of the jet $\mathcal J=(\beta_+-\theta,b,\varrho_0,\varrho_1,\varrho_2,u)$. For the disc,
$\mathcal J_B(u)=(\arccos u,\sqrt{1-u^2},1,0,0,u)$ and the $\theta$-derivatives vanish identically ($b^B=\sqrt{1-u^2}$), so
$\Gamma(\mathcal J_B)$ is the disc value ($0$ for the $\theta$-derivatives). By (a), $|\mathcal J-\mathcal J_B|\le 2.2d_1+d_2+d_3+d_4$, and
$\Gamma$ is $C^1$ on the compact set $\{|\mathcal J-\mathcal J_B(u)|\le0.1,\ |u|\le\frac12\}$, where $s\ge0.8$, $\varrho_0\ge0.9$; the bound
counts which $\varrho_j$ occur. $\square$

**Lemma E (expansion bounds).** Let $L$ be normalised with standing smallness and $0<\lambda\le\lambda_0$. Put
$R_\lambda=\Phi_\lambda-\Phi_0$ and $E_\lambda=R_\lambda-\lambda^2\Psi_2$. Then
$$\operatorname{osc}R_\lambda\le C_E\lambda^2d_2,\qquad \|R_\lambda'\|\le C_E\lambda^2d_3,\qquad \|R_\lambda''\|\le C_E\lambda^2d_4,
\qquad \operatorname{osc}E_\lambda\le C_E\lambda^4d_4 .$$

*Proof.* $\ell(\theta,\cdot)$ is even and $C^4$ on $[-\frac12,\frac12]\supset[-\lambda h,\lambda h]$ ($\lambda h\le0.41$). Taylor's formula with
integral remainder ($\partial_u\ell(\theta,0)=\partial_u^3\ell(\theta,0)=0$), the substitution $\tau=\lambda\sigma$ and Fubini give the exact
formulas, with $g=\partial_u^2\ell$,
$$R_\lambda(\theta)=\frac{\lambda^2}2\int_0^{h(\theta)}\frac{(h(\theta)-\sigma)^2}2\,g(\theta,\lambda\sigma)\,d\sigma,\qquad
E_\lambda(\theta)=\frac{\lambda^4}2\int_0^{h(\theta)}\frac{(h(\theta)-\sigma)^4}{24}\,\partial_u^4\ell(\theta,\lambda\sigma)\,d\sigma ,$$
and $\lambda^2\Psi_2=\frac{\lambda^2}{12}h^3g(\theta,0)$ as in Lemma `lem:psi2`. For the disc both are constants (the integrands
depend on $\sigma$ only). Comparing integrands with Lemma G(b) and the upper limit $h(\theta)$ with $1$ ($|h-1|\le d_0$):
$|R_\lambda(L)(\theta)-R_\lambda(B)|\le C\lambda^2(d_2+d_0)$ and $|E_\lambda(L)(\theta)-E_\lambda(B)|\le C\lambda^4(d_4+d_0)$, which gives the two
oscillation bounds. Differentiating under the integral (the boundary terms at $\sigma=h$ vanish):
$$\frac{R_\lambda'}{\lambda^2}=\frac12\Big[h'\!\int_0^h(h-\sigma)g\,d\sigma+\int_0^h\frac{(h-\sigma)^2}2\partial_\theta g\,d\sigma\Big],$$
$$\frac{R_\lambda''}{\lambda^2}=\frac12\Big[h''\!\int_0^h(h-\sigma)g+h'^2\!\int_0^hg+2h'\!\int_0^h(h-\sigma)\partial_\theta g+\int_0^h\frac{(h-\sigma)^2}2\partial_\theta^2g\Big],$$
(all $g$'s at $(\theta,\lambda\sigma)$), so $\|R_\lambda'\|\le C\lambda^2(d_1+d_3)$ and $\|R_\lambda''\|\le C\lambda^2(d_2+d_1^2+d_1d_3+d_4)$ by Lemma G(b). $\square$

---

## 4. The expansion estimate (uses the solution property, inverts no multiplier)

**Lemma D (two-sided defect inequality).** For every $K\in\mathcal K(r,R,\mathsf r_-,\mathsf r_+)$,
$0\le F-F\circ\psi\le C_*(F')^2$ with $C_*=\frac{R\,\mathsf r_+\Lambda^2}{2c_1^2r^4}$, $\Lambda=\frac{R^2}{\mathsf r_-r}$,
$c_1=\frac{\sin2\gamma_0}{2\gamma_0}$, $\gamma_0=\arccos\frac rR$. For normalised $L$ with standing smallness, $C_*\le0.75$.

*Proof (re-derivation of Remark `rem:defect`).* Fix $\theta$, put $\gamma=\theta+\pi$, $\beta=\psi(\psi(\theta))$. By (K3) and
$F(\theta)=\max_{p\in K}\det(y(\theta),p)$ (attained at $p=x(\gamma)=-x(\theta)$) and $y(\psi\theta)=x(\beta)$,
$F(\theta)-F(\psi\theta)=\det(y(\theta),x(\gamma)-x(\beta))=\rho(\theta+\frac\pi2)\,(h(\gamma)-\langle x(\beta),e(\gamma)\rangle)$, since
$Jy(\theta)=\rho(\theta+\frac\pi2)e(\gamma)$. By (S2) this is $\rho(\theta+\frac\pi2)\int_\beta^\gamma\sin(\gamma-s)\mathsf r(s)ds\in[0,\frac R2\mathsf r_+(\gamma-\beta)^2]$
($|\gamma-\beta|\le2\gamma_0<\pi$ by (K3)). Next $\phi(\gamma)=\phi(\theta)+\pi$ and $\phi(\beta)=\psi(\theta)+\frac\pi2$, so
$|\phi(\gamma)-\phi(\beta)|=|\Delta|$ with $\Delta=\psi(\theta)-\phi(\theta)-\frac\pi2$, and $|\gamma-\beta|\le\Lambda|\Delta|$ by (K2). Finally
$F'=\det(x,y')$ (as $\det(x',y)=0$), $y'=\mathsf r(\psi)\psi'e'(\psi)$ and $\langle x,e(\psi)\rangle=-|x|\sin\Delta$, so
$|F'|=|x|\,|y'|\,|\sin\Delta|$ with $|y'|=|y|^2/h(\psi)\ge|y|\ge r$; and $|\sin\Delta|\ge c_1|\Delta|$ for $|\Delta|\le2\gamma_0$.
Numerically for the normalised class ($r\ge0.99$, $R\le1.02$, $\mathsf r_\pm\in[0.97,1.03]$): $\gamma_0\le0.25$, $c_1\ge0.96$,
$\Lambda\le1.09$, $C_*\le0.75$. (Numerical check on a
non-Radon test body: $\min(F-F\circ\psi)\ge0$, $\max(F-F\circ\psi)/F'^2=0.553$, `checks2.out`.) $\square$

**Lemma I (exact curvature identity; new).** Let $K\in\mathcal K$ with $h\in C^3$. Then $F\in C^2$, and for all $\theta$
$$q(\theta)\,q(\psi(\theta))=\frac{F(\theta)^4}{1+e_1(\theta)},\qquad e_1=\frac{2hF'^2-hFF''-2h'FF'}{F^2\mathsf r},\qquad 1+e_1>0 .$$

*Proof.* For a $C^2$ curve $z$ with $\det(z,z')>0$, $\varkappa[z]=\det(z',z'')/\det(z,z')^3$ is invariant under increasing
reparametrisation. For $z=x(\beta)$: $x'=\mathsf re'$, $x''=\mathsf r'e'-\mathsf re$, $\det(x,x')=\mathsf rh$, $\det(x',x'')=\mathsf r^2$, so
$\varkappa[x]=1/(\mathsf rh^3)=1/q$ at the point $x(\beta)$. The curve $y=x\circ\psi$ ($\psi\in C^2$, $\psi'>0$, because
$\phi\in C^2$ with $\phi'>0$ when $h\in C^3$) is the same boundary curve, so $\varkappa[y](\theta)=1/q(\psi(\theta))$. On the other
hand $y=\frac Fhe'$ gives $y'=\frac{F'}he'-\frac F{h^2}x$, $\det(y,y')=\frac{F^2}{h^2}$, and a direct computation (using
$\det(e',e)=-1$, $\det(e',x)=-h$, $\det(x,e')=h$, $\det(x,e)=-h'$, $x'=\mathsf re'$) gives
$$\det(y',y'')=\frac{F^2\mathsf r}{h^3}+\frac{2F'^2}{h^2}-\frac{FF''}{h^2}-\frac{2FF'h'}{h^3}=\frac{F^2\mathsf r}{h^3}(1+e_1).$$
Hence $1/q(\psi)=\varkappa[y]=\frac{F^2\mathsf r(1+e_1)/h^3}{F^6/h^6}=\frac{q(1+e_1)}{F^4}$. Positivity: $\det(y',y'')=\mathsf r(\psi)^2\psi'^3>0$.
If $F\equiv c$ this is Lemma `lem:radon`(iv). (Numerical check on a non-Radon body with $\operatorname{osc}F=0.010$,
$\max|e_1|=0.128$: identity holds to $2\cdot10^{-11}$, `checks.out`.) $\square$

**Lemma S (stability of $\mathsf rh^3=$ const).** Let $L$ be normalised, i.e. $\hat v_0=0$ and (2.1), with $d_2\le\frac1{10}$ and
$(42+14C_0)d_0\le\frac12$. Then for every constant $\kappa$, $\ d_2\le12\,\|q-\kappa\|$.

*Proof.* $q=(1+v+v'')(1+v)^3=1+4v+v''+Q_{nl}$, $|Q_{nl}|\le7d_0d_2$. Let $w=P_{\ne0,\pm2}v$ and $g=q-\kappa-Q_{nl}$; then
$4w+w''=f:=P_{\ne0,\pm2}g$. By Cauchy–Schwarz, $\|w\|\le\sigma_0\|f\|_{L^2}$ and $\|w'\|\le\sigma_1\|f\|_{L^2}$ with
$\sigma_0^2=\sum_{|k|\ge4,\text{ even}}(k^2-4)^{-2}<0.02$, $\sigma_1^2=\sum k^2(k^2-4)^{-2}<0.5$; $\|w''\|\le\|f\|+4\|w\|$ and
$\|f\|\le4\|g\|$, $\|f\|_{L^2}\le\|g\|$. So $\|w\|_{C^2}\le6\|g\|\le6\|q-\kappa\|+42d_0d_2$. Also $P_{\pm2}v=2\operatorname{Re}(\hat v_2e^{2i\theta})$ has
$\|P_{\pm2}v\|_{C^2}\le14|\hat v_2|\le14C_0d_0\|v\|_{L^2}\le14C_0d_0d_2$ by (2.1). Since $v=w+P_{\pm2}v$,
$d_2\le6\|q-\kappa\|+(42+14C_0)d_0d_2$. $\square$

**Proposition A (expansion estimate).** There is an absolute $C_A$ such that every normalised solution ($\Phi_\lambda(L)\equiv c$,
$0<\lambda\le\lambda_0$, standing smallness) satisfies
$$d_2\le C_A\,\lambda^2\,(d_4+d_3^2).$$

*Proof.* On a solution $F=c-R_\lambda$, hence $F'=-R_\lambda'$, $F''=-R_\lambda''$, $\operatorname{osc}F=\operatorname{osc}R_\lambda$ and
$R_\lambda\circ\psi-R_\lambda=F-F\circ\psi$. Let $Q:=-6\Psi_2=F^3/(q\circ\psi)$ (Lemma `lem:psi2`); near the disc $\frac12\le Q,F\le2$.

*Step 1 ($Q$ is almost $\psi$-invariant).* $\lambda^2(\Psi_2\circ\psi-\Psi_2)=(R_\lambda\circ\psi-R_\lambda)-(E_\lambda\circ\psi-E_\lambda)$, so by
Lemma D and Lemma E
$$\|Q-Q\circ\psi\|\le\frac6{\lambda^2}\big(C_*\|F'\|^2+\operatorname{osc}E_\lambda\big)\le6\lambda^2\big(C_E^2d_3^2+C_Ed_4\big).$$
*Step 2 ($Q\cdot Q\circ\psi$ is almost constant).* Lemma I at the point $\psi(\theta)$ gives
$q(\psi\theta)q(\psi^2\theta)=F(\psi\theta)^4/(1+e_1(\psi\theta))$, hence exactly
$$Q\cdot(Q\circ\psi)=\frac{F^3\,(F\circ\psi)^3}{q\circ\psi\cdot q\circ\psi^2}=\frac{F^3\,(1+e_1\circ\psi)}{F\circ\psi}.$$
With $c'=F(\theta_0)$ (any fixed $\theta_0$): $|F-c'|\le\operatorname{osc}F\le C_E\lambda^2d_2$, and
$\|e_1\|\le C(\|F'\|^2+\|F''\|+d_1\|F'\|)\le C\lambda^2(d_4+d_3^2)$ (Lemma E). Hence $\|Q\cdot Q\circ\psi-c'^2\|\le C\lambda^2(d_4+d_3^2)$.

*Step 3.* $Q^2-c'^2=(Q\cdot Q\circ\psi-c'^2)+Q(Q-Q\circ\psi)$, so $|Q-c'|\le|Q^2-c'^2|/(Q+c')\le C\lambda^2(d_4+d_3^2)$.
Since $q(\psi(\theta))=F(\theta)^3/Q(\theta)$ and $\psi$ is onto, $\|q-c'^2\|\le C(\operatorname{osc}F+\|Q-c'\|)\le C\lambda^2(d_4+d_3^2)$.

*Step 4.* Lemma S with $\kappa=c'^2$. $\square$

*Remark.* No Fourier multiplier is inverted here, and $\psi$ is the body's own map, so no "transport" error
$\sim d\cdot\|v\|_{C^1}$ (which is what defeats a disc-centred linearisation when $d\gg\lambda^2$) appears. The price is the loss of two
derivatives with gain $\lambda^2$; this is harmless for frequencies $\ll1/\lambda$ and is paid for by interpolation (Section 6).

---

## 5. Direct linearisation at the disc with a derivative-free remainder

**Lemma L (first variation).** Let $h_t=1+tv$, $t\in[0,1]$ ($K_t$ is an origin-symmetric convex body by (S3), with
$\|h_t-1\|_{C^5}\le d_5$, so the standing-smallness bounds hold for it; it need not satisfy N0(ii)–(iii)). Then $t\mapsto\Phi_\lambda(K_t)(\theta)$ is $C^1$ and
$$\frac{d}{dt}\Phi_\lambda(K_t)(\theta)=\tfrac12\,\ell_t(\theta,\lambda h_t(\theta))\,v(\theta)+\frac1{2\lambda}\int_{a_t(\theta)}^{b_t(\theta)}v(\beta)\,\mathsf r_t(\beta)\,d\beta,
\qquad a_t=\beta_+^t(\theta,\lambda h_t(\theta)),\ b_t=\beta_+^t(\theta,-\lambda h_t(\theta)).$$
*Proof.* $\partial_tx_t=ve+v'e'$. Differentiating $\langle x_t(\beta_+),e(\theta)\rangle=u$ (implicit function theorem) and
$b_t=\langle x_t(\beta_+),e'(\theta)\rangle$ gives $\partial_tb_t(\theta,u)=\langle\partial_tx_t(\beta_+),e(\beta_+)\rangle/\sin(\beta_+-\theta)=v(\beta_+)/\sin(\beta_+-\theta)$.
Differentiate $\Phi_\lambda(K_t)=\frac12\int_0^{h_t}[b_t(\theta,\lambda s)+b_t(\theta,-\lambda s)]ds$ and substitute $\beta=\beta_+^t(\theta,\pm\lambda s)$,
$d\beta=\mp\lambda\,ds/(\mathsf r_t(\beta)\sin(\beta-\theta))$. (Numerical check against finite differences: agreement to $3\cdot10^{-11}$,
`checks.out`.) $\square$

At $t=0$: $D\Phi_\lambda(B)v=\cos\beta_0\,v+\frac1{2\sin\beta_0}\int_{\theta+\pi/2-\beta_0}^{\theta+\pi/2+\beta_0}v$, $\sin\beta_0=\lambda$, i.e. the Fourier multiplier
$$m_k(\lambda)=\cos\beta_0+(-1)^{k/2}\frac{\sin k\beta_0}{k\sin\beta_0}\qquad(k\text{ even}),$$
which is $\cot\beta_0$ times the ANRSY multiplier $\mu_k(\frac\pi2-\beta_0)$ (consistent with Remark `rem:multipliers`); $m_{\pm2}=0$.

**Lemma M (multiplier bounds).** For $0<\beta_0\le\frac12$ (so for all $\lambda\le0.47$) and even $k\ge4$: $|m_k(\lambda)|\ge1.4\lambda^2$;
for $k\equiv0\pmod4$ even $m_k\ge0.37$.

*Proof.* $k\equiv2\ (4)$, $k\beta_0\le\pi$: $m_k=f(\beta_0)/(k\sin\beta_0)$ with $f(\beta)=\frac k2\sin2\beta-\sin k\beta$, $f(0)=0$,
$f'(\beta)=2k\sin\frac{(k+2)\beta}2\sin\frac{(k-2)\beta}2\ge2k\cdot\frac{3\sqrt3}{4\pi}\frac{(k+2)\beta}2\cdot\frac2\pi\frac{(k-2)\beta}2\ge0.1316\,k(k^2-4)\beta^2$
(the arguments lie in $[0,\frac{2\pi}3]$ and $[0,\frac\pi2]$ since $k\ge6$). So $m_k\ge0.0438(k^2-4)\beta_0^3/\sin\beta_0\ge1.40\beta_0^2\ge1.4\lambda^2$.
$k\equiv2\ (4)$, $k\beta_0>\pi$: $|\sin k\beta_0|/(k\sin\beta_0)<\beta_0/(\pi\sin\beta_0)\le0.333$, so $m_k\ge\cos\frac12-0.333>0.54>1.4\lambda^2$.
$k\equiv0\ (4)$: if $k\sin\beta_0\ge2$ then $m_k\ge\cos\frac12-\frac12>0.37$; otherwise $k\beta_0<2\beta_0/\sin\beta_0<\pi$, $\sin k\beta_0>0$ and
$m_k\ge\cos\beta_0>0.87$. (Numerically: $\min_{\beta_0\le1/2}\min_{k\ge4}|m_k|/\lambda^2=2.96$, and $m_k\ge0.68$ for $k\equiv0\ (4)$.) $\square$

**Lemma R (derivative-free remainder).** Let $L$ be normalised (standing smallness), $0<\lambda\le\lambda_0$, $d_1\le\lambda/10$, and
$N:=\Phi_\lambda(L)-\Phi_\lambda(B)-D\Phi_\lambda(B)v$. Then $\|N\|_{L^2}\le C_N\,(d_2+d_1/\lambda)\,\|v\|_{L^2}$ with $C_N=6$.

*Proof.* $N=\int_0^1\big(\frac d{dt}\Phi_\lambda(K_t)-D\Phi_\lambda(B)v\big)dt$, and by Lemma L the integrand is $T_1+T_2+T_3$ with
$T_1=\frac12(\ell_t(\theta,\lambda h_t)-2\cos\beta_0)v(\theta)$, $T_2=\frac1{2\lambda}\int_{a_t}^{b_t}v(\mathsf r_t-1)$,
$T_3=\frac1{2\lambda}\big(\int_{a_t}^{b_t}-\int_{a_0^B}^{b_0^B}\big)v$, where $a_0^B=\theta+\frac\pi2-\beta_0$, $b_0^B=\theta+\frac\pi2+\beta_0$. The proof
of Lemma G(a) uses only $\|h-1\|_{C^1}\le d_1\le\frac1{100}$ and $|u|\le\frac12$, so it applies to $K_t$ at $u=\pm\lambda h_t$ ($|u|\le0.41$).
With $|\arccos(\lambda h_t)-\arccos\lambda|\le1.2\lambda d_0$ and $|\sqrt{1-\lambda^2h_t^2}-\sqrt{1-\lambda^2}|\le0.2d_0$ this gives
$|\ell_t(\theta,\lambda h_t)-2\cos\beta_0|\le4.8d_1$ and $|a_t-a_0^B|,|b_t-b_0^B|\le2.4d_1$. Hence $\|T_1\|_{L^2}\le2.4d_1\|v\|_{L^2}$.
For $T_2$: $[a_t,b_t]\subset[\theta+\frac\pi2-2\lambda,\theta+\frac\pi2+2\lambda]$ ($\beta_0\le1.03\lambda$, $2.4d_1\le0.24\lambda$) and
$|\mathsf r_t-1|\le d_2$, so $|T_2|\le\frac{d_2}{2\lambda}\int_{-2\lambda}^{2\lambda}|v(\theta+\frac\pi2+s)|ds$ and, by Minkowski's integral
inequality, $\|T_2\|_{L^2}\le2d_2\|v\|_{L^2}$. For $T_3$: the symmetric difference of $[a_t,b_t]$ and $[a_0^B,b_0^B]$ lies in the
$2.4d_1$-neighbourhoods of $a_0^B,b_0^B$, which are translates of $\theta$, so $\|T_3\|_{L^2}\le\frac1{2\lambda}\cdot2\cdot4.8d_1\|v\|_{L^2}=4.8\frac{d_1}\lambda\|v\|_{L^2}$.
Altogether $\|N\|_{L^2}\le(2d_2+(4.8+0.96)d_1/\lambda)\|v\|_{L^2}$ (using $\lambda\le0.4$). No derivative of $v$ enters. $\square$

**Proposition C (rigidity very close to the disc).** Let $L$ be a normalised solution, $0<\lambda\le\lambda_0$, $C_0d_0\le\frac14$, and
$$d_2\le c_0\lambda^2,\qquad d_1\le c_0\lambda^3,\qquad c_0:=\tfrac1{5C_N}=\tfrac1{30}.$$
Then $v=0$, i.e. $L=B$.

*Proof.* $\Phi_\lambda(L)\equiv c$ and $\Phi_\lambda(B)\equiv c_B$, so $P_{\ne0}(D\Phi_\lambda(B)v+N)=0$, i.e. $m_k\hat v_k=-\hat N_k$ for $k\ne0$.
As $\hat v_0=0$ and $v$ has only even frequencies, Lemma M, Lemma R and (2.1) give
$$\|v\|_{L^2}\le\frac{\|N\|_{L^2}}{1.4\lambda^2}+\|P_{\pm2}v\|_{L^2}\le\Big(\frac{C_N\cdot2c_0\lambda^2}{1.4\lambda^2}+\frac14\Big)\|v\|_{L^2}\le0.54\,\|v\|_{L^2}. \qquad\square$$

*Remark.* Here the degenerate multiplier ($\sim\lambda^2$) *is* inverted, but only against a remainder whose size relative to
$\|v\|_{L^2}$ is $d_2+d_1/\lambda=O(\lambda^2)$; the hypothesis of Proposition C is exactly what makes this legitimate. Without
Section 4 one would need the hypothesis for the given body, i.e. a $\lambda$-dependent neighbourhood $\gamma\lesssim\lambda^3$.

---

## 6. Proof of H1

**Interpolation.** Kolmogorov's inequality on $\mathbb R$ (valid for every $g\in C^3(\mathbb R)$ with $g,g'''$ bounded, in particular
periodic $g$): $\|g'\|\le K_1\|g\|^{2/3}\|g'''\|^{1/3}$, $\|g''\|\le K_2\|g\|^{1/3}\|g'''\|^{2/3}$, absolute $K_1,K_2$. Applied to $g=v''$
(and using $d_2\le d_5$):
$$d_4\le(1+K_1+K_2)\,d_2^{1/3}d_5^{2/3},\qquad d_3^2\le(1+K_1)^2d_2^{4/3}d_5^{2/3},\qquad\text{so}\quad d_4+d_3^2\le2C_K\,d_2^{1/3}d_5^{2/3}$$
with $C_K=(1+K_1+K_2)^2$ (if $d_2\le1$).

**Theorem (H1, my constants).** Let $m=5$. There is an absolute $\gamma>0$ such that every origin-symmetric planar convex body $K$
with $K^D=\lambda K$ for some $D\in(\frac12-\frac19,\frac12)$ and $\lambda>0$, and with $\|h_{AK}-1\|_{C^5}<\gamma$ for some
$A\in\mathrm{GL}(2)$, is an ellipse. In particular this holds for $\varepsilon=\frac1{25}$ and, since $\|\cdot\|_{C^5}\le\|\cdot\|_{C^9}$,
for $m=9$ with the same $\gamma$.

*Proof.* Let $\gamma\le\gamma_2$ and let $L=sA'K$ be given by Lemma N0, $h_L=1+v$, $d_5\le C_n\gamma$. Choose $\gamma$ so small that
$C_n\gamma\le\gamma_1$ (standing smallness, which includes $d_2\le\frac1{10}$, $(42+14C_0)d_0\le\frac12$, $C_0d_0\le\frac14$). $L$ is
origin-symmetric, $L^D=\lambda L$, so by 2.1 $\lambda<0.38\le\lambda_0$ and $\Phi_\lambda(L)\equiv c$. If $d_2=0$ we are done. Otherwise
Proposition A and the interpolation give $d_2\le C_A\lambda^2\cdot2C_Kd_2^{1/3}d_5^{2/3}$, i.e.
$$d_2\le(2C_AC_K)^{3/2}\,\lambda^3\,d_5\le(2C_AC_K)^{3/2}C_n\,\gamma\,\lambda^3 .$$
If also $\gamma\le c_0/\big(C_n(2C_AC_K)^{3/2}\big)$, then $d_1\le d_2\le c_0\lambda^3\le c_0\lambda^2$ (and $d_1\le\lambda/10$), so
Proposition C gives $v=0$: $L=B$ and $K=(sA')^{-1}B$ is an ellipse. $\square$

**Form of $\gamma$.** $\gamma=\min\big\{\gamma_2,\ \gamma_1/C_n,\ c_0\,C_n^{-1}(2C_AC_K)^{-3/2}\big\}$, all constants absolute. $C_0=4.7$,
$C_*\le0.75$, $C_N=6$, $c_0=\frac1{30}$, and the multiplier constant $1.4$ are explicit; $C_E,C_G,C_n,C_A,\gamma_1,\gamma_2$
(Lipschitz constants of smooth universal expressions on explicit compact sets, and a Faà di Bruno constant) and the Kolmogorov
constants $K_1,K_2$ are finite but were not evaluated. Nothing depends on $\lambda$ or $D$.

**Range of $\varepsilon$.** The argument works whenever $\lambda\le\lambda_0=0.4$, which by 2.1 is guaranteed for every $\varepsilon\le\frac19$. For
$\varepsilon\in(\frac19,\frac12)$ combine with ANRSY Theorem 1.1 on $I=[\frac12-\varepsilon,\frac12-\frac19]$ (then $\gamma$ also involves the
non-explicit $\gamma_{\rm ANRSY}(I)$).

**Why $m=5$.** The expansion step loses two derivatives with gain $\lambda^2$ ($d_2\lesssim\lambda^2d_4$); Proposition C needs
$d_1\lesssim\lambda^3$. Interpolating $d_4$ between $d_2$ and $d_m$ gives $d_2\lesssim\lambda^{m-2}\gamma$, so $m=5$ is the least integer
for which this route closes (with $m=4$ one only gets $d_2\lesssim\lambda^2\gamma$). The claimed $m=9$ is implied.

---

## 7. Proof of H2

ANRSY and the paper use the same definition of $K^D$ (half-planes cutting off area $D|K|$, $D\in(0,\frac12)$; ANRSY p. 93,
paper line 59), so Theorem 1.1 applies verbatim.

**Theorem (H2).** Let $m\ge5$ (in particular $m=9$), $\varepsilon_1=\frac19$, and $D_0\in(0,\frac12)$. Put
$\gamma(D_0)=\gamma_{\rm H1}$ if $D_0\ge\frac12-\varepsilon_1$, and otherwise
$$\gamma(D_0)=\min\{\gamma_{\rm H1},\ \gamma_{\rm ANRSY}(I)\},\qquad I=[D_0,\tfrac12-\varepsilon_1].$$
Then every origin-symmetric $K$ with $K^D=\lambda K$ for some $D\in[D_0,\frac12)$, $\lambda>0$, and
$\|h_{AK}-1\|_{C^m}<\gamma(D_0)$ for some $A\in\mathrm{GL}(2)$, is an ellipse.

*Proof.* If $D>\frac12-\varepsilon_1$, apply H1 (Section 6). Otherwise $D\in I$, a compact subinterval of $(0,\frac12)$. Put $K'=AK$:
it is origin-symmetric, $(K')^D=\lambda K'$, and $\|h_{K'}-1\|_\infty<\gamma:=\gamma_{\rm ANRSY}(I)$. Then $K'\subset(1+\gamma)B$
(since $h_{K'}\le1+\gamma$) and $(1-\gamma)B\subset K'$ (if $y\notin K'$, separation gives $\theta$ with $\langle y,e(\theta)\rangle>h_{K'}(\theta)\ge1-\gamma$, so $|y|>1-\gamma$).
ANRSY Theorem 1.1 shows $K'$ is an ellipse, hence so is $K=A^{-1}K'$. $\square$

What is used from ANRSY is exactly their Theorem 1.1 as stated: a $C^0$ (radial sup-norm) neighbourhood, for a compact
$D$-interval, with a non-explicit $\gamma(I)$ that tends to $0$ as $I$ approaches $\frac12$ (Section 1). The $C^m$-closeness in H2
is needed only for the part $D>\frac12-\varepsilon_1$. $\gamma(D_0)$ is non-explicit because $\gamma_{\rm ANRSY}(I)$ is.

---

## 8. Relation to the recorded obstruction

The obstruction: on modes $k\equiv2\ (4)$ the multipliers are $\sim\lambda^2$ (Lemma M; $m_6\approx\frac{16}3\lambda^2$), so linearising at
the disc and inverting loses $\lambda^{-2}$, and a $C^0$-small perturbation of size $\gamma$ only gives $\|v\|\lesssim\lambda^{-2}\gamma\|v\|$.
The argument above inverts the degenerate multiplier only in Proposition C, after Sections 4 and 6 have shown that every
normalised solution in a fixed $C^5$ neighbourhood is already $O(\gamma\lambda^3)$-close to the disc in $C^2$. Section 4 uses no multiplier: it uses the exact
structure of the $\lambda^2$ term $\Psi_2=-F^3/(6q\circ\psi)$, the exact identity $q\cdot q\circ\psi=F^4/(1+e_1)$ (Lemma I), the
two-sided defect bound $0\le F-F\circ\psi\le C_*F'^2$ and the ODE stability of $\mathsf rh^3=\mathrm{const}$ off the modes $0,\pm2$
(Lemma S). In other words, the $\lambda^2$-part of the equation forces $\mathsf rh^3$ (centro-affine curvature) to be nearly constant
*nonlinearly*; this step costs two derivatives but no power of $\lambda$.

---

## 9. Proof structure (for comparison) and weak points for auditors

Structure: (1) normalisation N0; (2) $\lambda$-expansion bounds (Lemmas G, E) with exact Taylor remainders, no solution property
used; (3) Proposition A: $d_2\le C_A\lambda^2(d_4+d_3^2)$, by Lemmas D, I, S; (4) Kolmogorov interpolation with $m=5$:
$d_2\le C\lambda^3\gamma$; (5) Proposition C: direct $L^2$ linearisation at the disc with the derivative-free remainder (Lemma R) and
the multiplier bound $|m_k|\ge1.4\lambda^2$ (Lemma M); (6) H2 = H1 + ANRSY Theorem 1.1 on $[D_0,\frac12-\frac19]$.

Points an auditor should check first (where I am least sure of the details, not of the truth):
1. **Lemma I** (new exact identity). Algebra done by hand via the centro-affine curvature $\det(z',z'')/\det(z,z')^3$; numerically
   verified to $2\cdot10^{-11}$ on a random body (`code_blind_B/checks.out`). If it failed, Step 2 of Proposition A would only
   give an error $O(d_0d_2)$ instead of $O(\lambda^2(d_4+d_3^2))$, and the argument would not close.
2. **Lemma G(b)**: the bounds on $\theta$-derivatives of $\partial_u^2\ell$ are via a "universal smooth expression in a jet" argument;
   it is standard but I did not write the explicit formulas. Lemma E depends on it (only through the exponents of $d_j$, not through
   explicit constants).
3. **Lemma N0(i)**: control of $\|h_L-1\|_{C^5}$ after the linear normalisation. The linear map is $O(\gamma)$-close to a rotation
   times a scaling; the support function of a linear image is $h_{TK}(\theta)=|T^{\!\top}e(\theta)|\,h_K(\arg T^{\!\top}e(\theta))$, and
   Faà di Bruno gives the $C^5$ bound. Routine; sketched in the proof of N0, not written out in full.
4. **Lemma R/Proposition C**: uses only Lemma G(a) (explicit constants) and Lemma L (checked numerically). I consider this the
   most robust part.
5. **Lemma `lem:psi2` and Lemma `lem:FFpsi` of the paper**: used as black boxes after checking their proofs; Lemma `lem:psi2`
   also agrees numerically with $(\Phi_\lambda-\Phi_0)/\lambda^2$ as $\lambda\to0$ (`checks2.out`: relative error $\sim\lambda^2$).
6. Interpolation: Kolmogorov's inequality on $\mathbb R$, applied to periodic functions (standard; the periodic constants are at
   most those on $\mathbb R$).

Things that are **not** gaps but are left non-explicit: $C_E,C_G,C_A,C_n,C_K,\gamma_1,\gamma_2$. Making $\gamma$ fully explicit
would need these Lipschitz constants evaluated on the explicit compact jet sets; nothing in the argument depends on $\lambda$.

**Level 1** (blind reconstruction: done without reading the constructor's write-up, the hostile audit, or their code).

