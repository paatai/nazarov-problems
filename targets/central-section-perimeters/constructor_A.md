STATUS (2026-12-09, constructor A, first pass): all [proved] claims are UNAUDITED. Main results:
- C^2-local uniqueness and rigidity with explicit constants (Theorem A);
- bodies of revolution: every convex one (no smoothness) or C^1 one with constant section perimeters is a ball (Theorem B);
- without convexity the answer is no: Lipschitz star bodies of revolution, arbitrarily close to the ball, with constant section perimeters (Theorem C).
The Hausdorff-local problem for convex bodies stays open; the missing estimate is stated in §6 and must use convexity (Theorem C).

# Constructor A — Gardner's Problem 7.6, existence (N114): rigidity near the ball, bodies of revolution, non-convex counterexamples, numerics

Curated by Paata Ivanisvili

Tags: [proved] (proof written here; unaudited), [conditional on X], [numerical] (evidence only), [failed], [open].
Novelty: KNOWN (with source) / NEW AS FAR AS WE CAN TELL (searches recorded in `NOTE.md` §3).

## 0. Results

| # | Claim | Tag | Novelty |
|---|---|---|---|
| A1 | Exact formulas: $\mathrm{per}=2\pi+Rf+N(f)$ with $N\ge0$; $N(f)=\int_{C_u}m(f,f_t,f_{tt})\,f$; first variation $\int_{C_u}\rho\kappa h$; $N_2(f)=C[\lvert\nabla f\rvert^2-\det\nabla^2f]$ (§1) | [proved] + [numerical] | first variation classical; the other three NEW AS FAR AS WE CAN TELL (elementary) |
| A2 | Families: analytic families through the ball are trivial; $C^\infty$ families are flat; **every $C^2$-continuous family is trivial** (§4) | [proved] | analytic: KNOWN (Rusu 2008, Thm 7); $C^2$ families: NEW AS FAR AS WE CAN TELL |
| A3 | Finite-dimensional theorem in $E_L=\bigoplus_{k\le L,\ k\text{ even}}H_k$, radius $\delta_L\ge c\,L^{-3}$; no convexity needed (§5) | [proved] | NEW AS FAR AS WE CAN TELL (corollary of A5) |
| A4 | **Lemma X:** $\lVert IF\rVert_{H^{1/2}(S^2)}\le 14.57\,\lVert(1+\lvert D_\psi\rvert)F\rVert_{L^2(SS^2)}$ for the X-ray transform $I$ on the unit tangent bundle (§2) | [proved] + [numerical] | multiplier computation standard (Peter–Weyl); the estimate NEW AS FAR AS WE CAN TELL |
| A5 | **Theorem A ($C^2$-local uniqueness):** even $\rho_1,\rho_2$ with $\lVert\nabla\rho_i\rVert_\infty\le0.1m$, $\lVert\nabla^2\rho_i\rVert_\infty\le0.1m$ ($m=\min\rho_i$) and equal section perimeters coincide; a stability estimate. **Corollary:** a star body with $\lVert\rho/r-1\rVert_{C^2}\le0.09$ and constant section perimeters is $rB$ (§3) | [proved, unaudited] + [numerical] | NEW AS FAR AS WE CAN TELL |
| A6 | Hausdorff-local problem (ANRY23's question): open. Solved inside every $C^{2,\alpha}$-bounded class (Cor. A.3). Missing estimate (ML), a priori curvature control, implied by any uniform $C^{2,\alpha}$ bound. Convexity gives the gauge-path weight $\tilde W\ge\frac12(1-C\varepsilon)$ with circle averages $\le1+C\varepsilon$ (Lemma 6.1). Infinitesimal rigidity at any body implies $C^2$-local rigidity there (Prop. 6.2) (§6) | [open]; Cor. A.3, Prop. 6.2 [proved, unaudited]; Lemma 6.1 [proved] | Cor. A.3, Lemma 6.1, Prop. 6.2 NEW AS FAR AS WE CAN TELL |
| A7 | **Theorem B (bodies of revolution, zone-local):** if $R\in C^1$, or $R$ is Lipschitz with $zR'\ge-(2-c)R$ (e.g. **any convex body of revolution, no smoothness**), and every central section within angle $\arcsin s_1$ of the equatorial plane has perimeter $2\pi R(0)$, then $R\equiv R(0)$ on $\lvert z\rvert<s_1$. Exact Abel identity $R-1=-\frac{2z}{\pi}\int_0^zR'^2M$ (§7) | [proved, unaudited] + [numerical] | $C^1$ global statement KNOWN (HNRZ, unpublished preprint; reported as uniqueness for $C^1$ star bodies of revolution); non-smooth convex case, zone-local form and this proof NEW AS FAR AS WE CAN TELL |
| A7' | **Theorem B′:** zone-local uniqueness among $C^1$ bodies of revolution with $(zR_1)'\ne0$ in the zone, e.g. strictly convex ones (§7.4) | [proved, unaudited] | statement KNOWN in a stronger form (HNRZ, unpublished, all $C^1$ star bodies of revolution); this proof NEW AS FAR AS WE CAN TELL |
| A7'' | **Theorem C (star bodies: the answer is no without convexity):** for every $z_*\in(0,1)$ and small $\varepsilon>0$ there is a non-convex, origin-symmetric Lipschitz star body of revolution $K_\varepsilon\ne$ ball with all central sections of perimeter $2\pi$ and $(1-C\varepsilon)B\subset K_\varepsilon\subset(1+C\varepsilon)B$. It is the unit sphere for $\lvert x_3\rvert\le z_*$, with a fold (two corner circles) above. So (Q-loc-H) fails for star bodies, and $C^1$ or convexity is needed in Theorem B (§7) | [proved, unaudited] + [numerical] ($\max_s\lvert\mathrm{per}-2\pi\rvert\le4\times10^{-7}$) | NEW AS FAR AS WE CAN TELL |
| A8 | Numerics: the bilinear estimate needs $C^2$, not $C^1$; stability constant 0.16–0.20; constrained search in $E_L$, $L\le16$, finds no convex near-solution (ratio $\ge0.79$); the (ML-X) operator stays uniformly injective (ratio $\ge0.61$) at corrugated convex bodies up to the edge of convexity (§10) | [numerical] | — |
| A9 | No origin-symmetric convex polytope has constant section perimeters (§8) | [conditional on Yaskin's Case 1 using only analyticity of $\xi\mapsto S(Q\cap\xi^\perp)$] | not stated in the literature as far as we can tell |
| A10 | False routes: indefinite energy identity, sectionwise isoperimetry with Funk, Busemann's intersection inequality, Crofton averaging, Taylor induction alone, positivity of the weight alone (§9) | [failed] | — |

## 1. Notation and exact formulas

$S^2$ carries normalized measure $\bar\sigma$; $SS^2=\{(\theta,\tau):\theta\in S^2,\ \tau\in T_\theta S^2,\ |\tau|=1\}\cong SO(3)$ carries normalized
Liouville (= Haar) measure $\bar\mu$. For $u\in S^2$, $C_u=S^2\cap u^\perp$, parametrized by $\gamma_u(t)=\cos t\,e_1+\sin t\,e_2$ with
$(e_1,e_2,u)$ a positive orthonormal frame. For a function $h$ on $S^2$ we write $h_t=\frac{d}{dt}h(\gamma_u(t))=\nabla h(\dot\gamma)$ and
$h_{tt}=\nabla^2h(\dot\gamma,\dot\gamma)$; the second identity holds because $\gamma_u$ is a geodesic. Norms:
$\lVert\nabla h\rVert_\infty=\sup|\nabla h|$, $\lVert\nabla^2h\rVert_\infty=\sup_\theta\lVert\nabla^2h(\theta)\rVert_{op}=\sup_{(\theta,\tau)}|\nabla^2h(\tau,\tau)|$,
and $\lVert h\rVert_{H^s}^2=\sum_l(1+l(l+1))^s\lVert h_l\rVert_{L^2(\bar\sigma)}^2$, where $h_l$ is the component in $H_l$.

For a star body with even radial function $\rho>0$ that is $C^1$ along great circles,
$$\mathrm{per}_\rho(u)=\int_0^{2\pi}\sqrt{\rho^2+\rho_t^2}\,dt\qquad(\text{length of the polar curve }r=\rho(\gamma_u(t))\text{ in }u^\perp).$$
- **X-ray transform on $SS^2$:** $IF(u)=\int_0^{2\pi}F(\gamma_u(t),\dot\gamma_u(t))\,dt$.
- **Funk transform:** $R=I$ on functions of $\theta$ alone; multiplier $2\pi P_k(0)$ on $H_k$.
- **Cosine transform:** $C h(u)=\frac12\int_{S^2}|\langle u,\theta\rangle|h(\theta)\,d\theta$, with $C1=\pi$; then $R=C(\Delta+2)$.

**Lemma 1.1 (decomposition, sign).** For $\rho=1+f$: $\mathrm{per}_\rho=2\pi+Rf+N(f)$, where
$N(f)(u)=\int_{C_u}G(f,f_t)\,dt$ and $G(a,b)=\sqrt{(1+a)^2+b^2}-(1+a)=b^2/(S+1+a)\ge0$, with $S=\sqrt{(1+a)^2+b^2}$. [proved: algebra]
In particular, if $\mathrm{per}_\rho\equiv2\pi$ then $Rf=-N(f)\le0$ everywhere.

**Lemma 1.2 (integration by parts along great circles).** If $f$ is $C^2$ along great circles and $f>-1$, then
$$N(f)(u)=\int_{C_u}m(f,f_t,f_{tt})\,f\,dt,\qquad m(a,b,c)=\frac{b^2-(1+a)c}{S\,(S+1+a)}.$$
*Proof.* Write $G=b\,A$ with $A(a,b)=b/(S+1+a)$. Then $A_a=-b/(S(S+1+a))$ and $A_b=(1+a)/(S(S+1+a))$; for the second, use
$(S+1+a)-b^2/S=(1+a)(S+1+a)/S$. Hence $\frac{d}{dt}A(f,f_t)=(-f_t^2+(1+f)f_{tt})/(S(S+1+f))$, and
$\int G(f,f_t)\,dt=\int f_tA\,dt=-\int f\,\frac{d}{dt}A\,dt$ on the closed curve. ∎ [proved]
[numerical] `code_A/estimate_check.py` (I1): $\max_u|N(f)-\int mf|=1.5\times10^{-16}$.
*Meaning.* The derivative loss in $N(f)$ is apparent only: $N(f)$ is a weighted X-ray transform of $f$ itself. The weight $m$ is bounded
by $C(|f_{tt}|+f_t^2)$, i.e. by the $C^2$ norm, and depends on the direction $\dot\gamma$ only through $\nabla f(\dot\gamma)$ and
$\nabla^2f(\dot\gamma,\dot\gamma)$.

**Lemma 1.3 (first variation; difference identity).** For $\rho\in C^2$ and $h\in C^1$ along great circles,
$\frac{d}{ds}\mathrm{per}_{\rho+sh}(u)\big|_{s=0}=\int_{C_u}\rho\,\kappa\,h\,dt$, with
$\kappa=(\rho^2+2\rho_t^2-\rho\rho_{tt})/(\rho^2+\rho_t^2)^{3/2}$, the curvature of $\partial(K\cap u^\perp)$. Hence, for two such even radial
functions, with $g=\rho_1-\rho_2$ and $\rho_s=\rho_2+sg$,
$$\mathrm{per}_{\rho_1}-\mathrm{per}_{\rho_2}=I[Wg],\qquad W(\theta,\tau)=\int_0^1\Phi\big(\rho_s,\nabla\rho_s(\tau),\nabla^2\rho_s(\tau,\tau)\big)\,ds,\qquad
\Phi(a,b,c)=\frac{a(a^2+2b^2-ac)}{(a^2+b^2)^{3/2}}.$$
*Proof.* With $L=\sqrt{\rho^2+\rho_t^2}$, $\frac{d}{ds}\int L=\int(\rho h+\rho_th_t)/L$, and $\int(\rho_t/L)h_t=-\int(\rho_t/L)_th$ with
$(\rho_t/L)_t=\rho(\rho\rho_{tt}-\rho_t^2)/L^3$. So the derivative is $\int h\,\rho(\rho^2+2\rho_t^2-\rho\rho_{tt})/L^3$. Integrate in $s$. ∎ [proved]
[numerical] (I2): agreement with a finite difference to $1.2\times10^{-9}$.
*Note.* $\Phi(a,0,0)=1$ for every $a>0$, so $W-1$ is controlled by the scale-free slopes and curvatures alone.

**Lemma 1.4 (quadratic part).** With $N_2(f)=\frac12\int_{C_u}f_t^2$ (the quadratic part of $N$):
$$N_2(f)=C\big[\,|\nabla f|^2-\det\nabla^2f\,\big],\qquad\text{equivalently}\quad R^{-1}N_2(f)=(\Delta+2)^{-1}\big(|\nabla f|^2-\det\nabla^2f\big)\ \text{on even functions}.$$
*Proof.* Use the tensor Funk identity of the companion target (`targets/bonnesen-constant-sections/constructor_A.md`, Lemma 7.1):
$\int_{C_u}T(u,u)=C[\operatorname{div}\operatorname{div}T+\operatorname{tr}T]$, where $u$ is the unit normal of $C_u$ inside $S^2$. Since
$T(\dot\gamma,\dot\gamma)=\operatorname{tr}T-T(u,u)$ and $R=C(\Delta+2)$,
$$\int_{C_u}T(\dot\gamma,\dot\gamma)\,dt=C\big[(\Delta+1)\operatorname{tr}T-\operatorname{div}\operatorname{div}T\big].$$
For $T=\nabla f\otimes\nabla f$, the identity $\operatorname{div}\operatorname{div}T=(\Delta f)^2+|\nabla^2f|^2+2\langle\nabla f,\nabla\Delta f\rangle+|\nabla f|^2$
(using $\operatorname{div}\nabla^2f=\nabla\Delta f+\nabla f$) and Bochner's formula $\frac12\Delta|\nabla f|^2=|\nabla^2f|^2+\langle\nabla f,\nabla\Delta f\rangle+|\nabla f|^2$
give $(\Delta+1)|\nabla f|^2-\operatorname{div}\operatorname{div}T=|\nabla^2f|^2-(\Delta f)^2+2|\nabla f|^2=2|\nabla f|^2-2\det\nabla^2f$. ∎
[proved] [numerical] (I3): coefficient error $9\times10^{-12}$ for random even $f$ of degree $\le8$.
*Use.* $\det\nabla^2f$ is a null form (Piola: $\det\nabla^2f=\frac12\operatorname{div}(\operatorname{cof}\nabla^2f\,\nabla f)$ in flat charts). This route gives
$\lVert N_2(f)\rVert_{H^{1/2}}\lesssim\lVert f\rVert_{C^2}\lVert f\rVert_{H^1}$ only. The sharper bound with $\lVert f\rVert_{L^2}$ needed below comes from
Lemma 1.2 and Lemma X.

**Remark 1.5 (what convexity is).** $K$ (star-shaped, $C^2$) is convex iff every central section is convex, iff $\rho\kappa\ge0$ on $SS^2$, iff
$\nabla^2(1/\rho)+(1/\rho)g\ge0$. Indeed $(1/\rho)_{tt}+1/\rho=(\rho^2+2\rho_t^2-\rho\rho_{tt})/\rho^3$, and the central sections through $x$ realize
every tangent direction at $x$. So convexity is exactly positivity of the first-variation weight. Along the radial path $\rho_s$ of Lemma 1.3 the
weight $W$ need not be positive. Along the gauge path $1/\rho_s=(1-s)/\rho_2+s/\rho_1$ (Minkowski combination of the polars, convexity preserved)
one gets $\mathrm{per}_{\rho_1}-\mathrm{per}_{\rho_2}=I[\tilde Wg]$ with $\tilde W=\int_0^1\rho_s^3\kappa_s\,ds/(\rho_1\rho_2)\ge0$. [proved: chain rule]

## 2. Lemma X: the X-ray transform on $SS^2$ gains half a derivative

Identify $g\in SO(3)$ with $(\theta,\tau,u)=(ge_1,ge_2,ge_3)$, so $u=\theta\times\tau$. Right multiplication by $R_z(t)$ (rotation about $e_3$) moves $g$
along the geodesic flow: $gR_z(t)e_1=\cos t\,\theta+\sin t\,\tau=\gamma_u(t)$ and $gR_z(t)e_2=\dot\gamma_u(t)$. Right multiplication by $R_x(\psi)$
(rotation about $e_1$) rotates the fibre: $\theta$ is fixed and $\tau\mapsto\cos\psi\,\tau+\sin\psi\,u$. Hence $IF(ge_3)=\int_0^{2\pi}F(gR_z(t))\,dt$, and
$\partial_\psi$ (the fibre derivative) is the right-invariant derivative along $R_x$. [numerical] `code_A/lemmaX_check.py` (4) confirms these.

**Lemma X.** For $F\in L^2(SS^2,\bar\mu)$ with $\partial_\psi F\in L^2$,
$$\lVert IF\rVert_{H^{1/2}(S^2)}\le C_X\,\lVert(1+|D_\psi|)F\rVert_{L^2(\bar\mu)}\le C_X\big(\lVert F\rVert_{L^2(\bar\mu)}+\lVert\partial_\psi F\rVert_{L^2(\bar\mu)}\big),\qquad
C_X=4\sqrt{\pi(2\zeta(3/2)-1)}=14.57\ldots$$
More generally $\lVert IF\rVert_{H^{1/2}}\le C_s\lVert(1+|D_\psi|)^sF\rVert$ for every $s>3/4$. [proved]

*Proof.* By Peter–Weyl, $L^2(SO(3))$ is the orthogonal sum over $l\ge0$ and $q\in\{-l,\dots,l\}$ of the spaces
$\mathcal F_{l,q}=\{F_{w}(g)=\langle\pi_l(g)e^{(1)}_q,w\rangle:w\in V_l\}$. Here $\pi_l$ is the spin-$l$ representation and $e^{(1)}_q$ is the
$J_x$-eigenvector with eigenvalue $q$, so $F_w(gR_x(\psi))=e^{-iq\psi}F_w(g)$. Thus $q$ is the fibre mode: $\lVert(1+|D_\psi|)F\rVert^2=\sum(1+|q|)^2\lVert F_{l,q}\rVert^2$.
By Schur orthogonality, $\lVert F_w\rVert^2_{L^2(\bar\mu)}=|w|^2/(2l+1)$. Averaging over right $R_z$-translations projects $e^{(1)}_q$ onto the $J_z$-weight-0
vector $e^{(3)}_0$:
$$IF_w(ge_3)=2\pi\,c_{l,q}\,\langle\pi_l(g)e^{(3)}_0,w\rangle,\qquad c_{l,q}=\langle e^{(1)}_q,e^{(3)}_0\rangle .$$
The function $ge_3\mapsto\langle\pi_l(g)e^{(3)}_0,w\rangle$ lies in $H_l$ and has the same $L^2$ norm $|w|/\sqrt{2l+1}$. Hence
$\lVert(IF)_{l}\rVert_{L^2(\bar\sigma)}\le2\pi\sum_q|c_{l,q}|\,\lVert F_{l,q}\rVert$, and by Cauchy–Schwarz with weights $(1+|q|)^{\mp1}$,
$$(1+l(l+1))^{1/2}\lVert(IF)_l\rVert^2\le4\pi^2\,(l+1)\sum_q\frac{|c_{l,q}|^2}{(1+|q|)^2}\ \sum_q(1+|q|)^2\lVert F_{l,q}\rVert^2 .$$
*Multipliers.* $e^{(1)}_q=\pi_l(R_y(\pi/2))e^{(3)}_q$ up to a phase, so $|c_{l,q}|=|d^l_{q0}(\pi/2)|$. Using
$d^l_{q0}(\beta)^2=\frac{(l-q)!}{(l+q)!}P^q_l(\cos\beta)^2$ and $P^q_l(0)=(-1)^{(l+q)/2}(l+q-1)!!/(l-q)!!$ for $l-q$ even, and $0$ otherwise,
$$|c_{l,q}|^2=\beta_a\beta_b,\qquad a=\tfrac{l-|q|}2,\ b=\tfrac{l+|q|}2,\qquad\beta_j=\binom{2j}{j}4^{-j}\qquad(l-q\text{ even}),$$
and $c_{l,q}=0$ if $l-q$ is odd. By $\frac1{\sqrt{\pi(j+1/2)}}\le\beta_j\le\frac1{\sqrt{\pi(j+1/4)}}$,
$(l+1)\beta_a\beta_b\le\frac2\pi\,\frac{l+1}{\sqrt{(l-|q|+\frac12)(l+|q|+\frac12)}}$. Write $l=|q|+2n$. Then
$\frac{(l+1)^2}{(2n+\frac12)(2|q|+2n+\frac12)}\le\frac{2(|q|+2n+1)}{2n+\frac12}\le4(1+|q|)$, so
$$(l+1)\,|c_{l,q}|^2\le\tfrac4\pi\sqrt{1+|q|}.$$
Therefore $(l+1)\sum_q|c_{l,q}|^2(1+|q|)^{-2}\le\frac4\pi\sum_{q\in\mathbb Z}(1+|q|)^{-3/2}=\frac4\pi(2\zeta(3/2)-1)$. Summing over $l$ gives the
claim with $C_X^2=16\pi(2\zeta(3/2)-1)$. For general $s$, use the weights $(1+|q|)^{\mp s}$; the sum $\sum(1+|q|)^{1/2-2s}$ converges iff $s>3/4$. ∎
[numerical] `code_A/lemmaX_check.py`:
- $|c_{l,q}|^2=\beta_a\beta_b$ to $5\times10^{-15}$ for $l\le40$;
- $\max_{l\le400,q}(l+1)\beta_a\beta_b/\sqrt{1+|q|}=1.000\le4/\pi$;
- both binomial bounds hold for $j\le2000$;
- direct quadrature of $IF$ matches the formula to $1.4\times10^{-14}$.

*Remark.* The loss in $q$ is real: $\sup_l(l+1)|c_{l,q}|^2\asymp|q|^{1/2}$ (numerically 3.65 at $q=40$). So weights with unbounded fibre frequencies
are not admissible in $L^2$ alone. For the weights below, the fibre dependence enters only through $\nabla\rho(\tau)$ and $\nabla^2\rho(\tau,\tau)$, so
one fibre derivative costs no regularity in $\theta$.

## 3. Theorem A: $C^2$-local uniqueness and rigidity

**Lemma 3.1 (Funk inversion).** For even $g\in L^2(S^2)$: $\lVert g\rVert_{L^2(\bar\sigma)}\le C_1\lVert Rg\rVert_{H^{1/2}}$, where
$C_1=\sup_{k\text{ even}}\big(2\pi|P_k(0)|(1+k(k+1))^{1/4}\big)^{-1}\le0.2125$. [proved]
*Proof.* For $k=0$ the quantity is $2\pi$. For even $k\ge2$, $|P_k(0)|=\beta_{k/2}\ge(\pi(k+1)/2)^{-1/2}$. Also
$(1+k(k+1))/(k+1)^2=1-k/(k+1)^2\ge7/9$, since $k/(k+1)^2$ decreases for $k\ge1$. Together these give
$2\pi|P_k(0)|(1+k(k+1))^{1/4}\ge2\sqrt{2\pi}\,(7/9)^{1/4}=4.7079\ldots>4.707$. ∎
(Numerically the supremum over even $k\le4000$ is $0.1995$, essentially the limit $1/(2\sqrt{2\pi})$. Only the proved bound $0.2125$ is used below.)

**Lemma 3.2 (the weight).** Let $\rho_1,\rho_2\in C^2(S^2)$ be positive, $m=\min(\min\rho_1,\min\rho_2)$,
$\lambda_1=\max_i\lVert\nabla\rho_i\rVert_\infty/m\le1$ and $\lambda_2=\max_i\lVert\nabla^2\rho_i\rVert_\infty/m$. Then $V=W-1$ from Lemma 1.3 satisfies
$$\lVert V\rVert_\infty\le\tfrac12\lambda_1^2+\lambda_2,\qquad\lVert\partial_\psi V\rVert_\infty\le\lambda_1^2(1+3\lambda_2)+2\lambda_2 .$$
*Proof.* With $\beta=b/a$ and $\gamma=c/a$, $\Phi=(1+2\beta^2-\gamma)/(1+\beta^2)^{3/2}$. For $\beta^2\le1$:
- $0\le1+2\beta^2-(1+\beta^2)^{3/2}\le\beta^2/2$, so $|\Phi-1|\le\beta^2/2+|\gamma|$;
- $\Phi_\gamma=-(1+\beta^2)^{-3/2}$, so $|\Phi_\gamma|\le1$;
- $\Phi_\beta=\beta(1-2\beta^2+3\gamma)/(1+\beta^2)^{5/2}$, so $|\Phi_\beta|\le|\beta|(1+3|\gamma|)$.

Along the path, $\rho_s\ge m$, $|\nabla\rho_s|\le\lambda_1m$ and $\lVert\nabla^2\rho_s\rVert\le\lambda_2m$. Under $\tau\mapsto\cos\psi\,\tau+\sin\psi\,u$, the
fibre derivatives are $\partial_\psi\nabla\rho(\tau)=\nabla\rho(u)$ and $\partial_\psi\nabla^2\rho(\tau,\tau)=2\nabla^2\rho(\tau,u)$; neither involves a derivative in
$\theta$. ∎ [proved]

**Theorem A.** Let $\rho_1,\rho_2\in C^2(S^2)$ be even and positive, with $\lambda_1\le0.1$ and $\lambda_2\le0.1$ as in Lemma 3.2. If
$\mathrm{per}_{\rho_1}=\mathrm{per}_{\rho_2}$ on $S^2$, then $\rho_1=\rho_2$. More generally, with
$\eta=\frac32\lambda_1^2+3\lambda_2+3\lambda_1^2\lambda_2$ (so $\eta\le0.318$),
$$\lVert\rho_1-\rho_2\rVert_{L^2(\bar\sigma)}\le\frac{C_1}{1-C_1C_X\,\eta}\,\lVert\mathrm{per}_{\rho_1}-\mathrm{per}_{\rho_2}\rVert_{H^{1/2}},\qquad C_1\le0.2125,\quad C_1C_X\le3.097 .$$
[proved, unaudited]
*Proof.* Let $g=\rho_1-\rho_2$, which is even. By Lemma 1.3, $\mathrm{per}_{\rho_1}-\mathrm{per}_{\rho_2}=Rg+I[Vg]$. By Lemma 3.1 and Lemma X, applied to $F=Vg$ (a
continuous function on $SS^2$ with $\partial_\psi F=(\partial_\psi V)g$, since $g$ does not depend on the fibre):
$$\lVert g\rVert\le C_1\lVert Rg\rVert_{H^{1/2}}\le C_1\lVert\mathrm{per}_{\rho_1}-\mathrm{per}_{\rho_2}\rVert_{H^{1/2}}+C_1C_X\big(\lVert V\rVert_\infty+\lVert\partial_\psi V\rVert_\infty\big)\lVert g\rVert .$$
By Lemma 3.2, $\lVert V\rVert_\infty+\lVert\partial_\psi V\rVert_\infty\le\eta$, and $C_1C_X\eta\le3.097\times0.318<0.985$. ∎

**Corollary A.1 (N114 in $C^2$ neighbourhoods).** Let $K$ be an origin-symmetric star body with $\rho=\rho_K\in C^2$,
$\lVert\nabla\rho\rVert_\infty\le0.1\min\rho$ and $\lVert\nabla^2\rho\rVert_\infty\le0.1\min\rho$. If $\mathrm{per}_K\equiv c$, then $K=\frac c{2\pi}B$. In particular, this
holds whenever $\lVert\rho/r-1\rVert_{C^2}\le0.09$ for some $r>0$, since then $\lVert\nabla^j\rho\rVert_\infty\le0.09r\le0.1(1-0.09)r\le0.1\min\rho$.
[proved, unaudited]
*Proof.* $c\ge\int_{C_u}\rho\ge2\pi\min\rho$, so $r=c/2\pi\ge\min\rho$. Apply Theorem A to $\rho_1=\rho$ and $\rho_2\equiv r$; then $m=\min\rho$. ∎
Convexity is not assumed. Every body in this class is convex anyway, since $\rho^2+2\rho_t^2-\rho\rho_{tt}\ge\rho(\rho-|\rho_{tt}|)>0$.

**Corollary A.2 (N115 in $C^2$ neighbourhoods of balls).** Two origin-symmetric star bodies whose radial functions satisfy the hypotheses of Theorem A and
whose central sections have equal perimeters coincide. [proved, unaudited]

**Corollary A.3 (Hausdorff-local rigidity in $C^{2,\alpha}$-bounded classes).** For every $\alpha\in(0,1]$ and $M<\infty$ there is $\varepsilon=\varepsilon(\alpha,M)>0$
with the following property. If $K$ is an origin-symmetric star body, $\lVert\rho_K\rVert_{C^{2,\alpha}(S^2)}\le M$, $\lVert\rho_K-1\rVert_\infty\le\varepsilon$ (for convex $K$, this is
Hausdorff distance $\le\varepsilon$ from $B$) and $\mathrm{per}_K$ is constant, then $K$ is a ball. [proved, unaudited]
*Proof.* Hölder interpolation on $S^2$ gives
$\lVert\nabla^j(\rho-1)\rVert_\infty\le C(\alpha)\big(\lVert\rho-1\rVert_\infty^{1-j/(2+\alpha)}(M+1)^{j/(2+\alpha)}+\lVert\rho-1\rVert_\infty\big)$ for $j=1,2$, which tends to $0$ as $\varepsilon\to0$.
Apply Corollary A.1. ∎
So the ball is isolated, in the Hausdorff metric, among constant-perimeter bodies with a uniform $C^{2,\alpha}$ bound. Corrugated bodies of the kind in §6
are excluded from such classes. (ANRY23's question has no regularity bound.)

**Remarks.**
(i) *Regularity.* The proof uses only $L^\infty$ bounds on $\nabla\rho_i$ and $\nabla^2\rho_i$. For $\rho_i\in W^{2,\infty}=C^{1,1}$, Lemma 1.3 holds on
almost every great circle, and the argument goes through. [proved modulo routine measure-theoretic details]
(ii) *Why $C^2$ is the natural threshold for this method.* For single-degree $f\in H_k$ the bilinear quantity
$\lVert P_{\ge1}N(f)\rVert_{H^{1/2}}/(\lVert f\rVert_{C^2}\lVert f\rVert_{L^2})$ stays in $[0.78,1.0]$ for $k=2,\dots,20$, while with $\lVert f\rVert_{C^1}$ in place of
$\lVert f\rVert_{C^2}$ it grows linearly in $k$ (§10.2). So no $C^{1,\alpha}$ version, $\alpha<1$, follows from this perturbation argument.
(iii) *Answer to "derivative loss".* $R$ gains half a derivative and $N(f)$ contains $f_t$. Lemma 1.2 moves all derivatives onto a bounded weight;
Lemma X gives the half derivative back on $SS^2$, at the cost of one fibre derivative of the weight, which is free (Lemma 3.2). So the bad term is not
the derivative of $f$ but the size of the curvature deviation $W-1$. This is what fails in Hausdorff neighbourhoods (§6).

## 4. One-parameter families (A2)

**Proposition 4.1 (Taylor induction).** Let $\rho_t\in C^2(S^2)$ be even, $\rho_0\equiv1$, with $\mathrm{per}_{\rho_t}$ constant in $u$ for each $t$, and
suppose $\rho_t$ has a Taylor expansion $1+\sum_{j\le n}t^j\rho_j+o(t^n)$ in $C^1$. Then $\rho_1,\dots,\rho_n$ are constants. So analytic families are
trivial, and $C^\infty$ families satisfy $\rho_t=r(t)+O(t^\infty)$ with $r(t)$ constant. [proved]
*Proof.* Induction: if $\rho_1,\dots,\rho_{j-1}$ are constants, then $\rho_t=r_j(t)+t^j\rho_j+o(t^j)$ with $r_j$ constant on $S^2$. By Lemma 1.1,
rescaled by $r_j(t)$, $\mathrm{per}_{\rho_t}=2\pi r_j(t)+t^jR\rho_j+O(t^{2j})+o(t^j)$, so $R\rho_j$ is constant and $\rho_j$ (even) is constant. ∎
The analytic case is KNOWN (Rusu 2008, Theorem 7, for $C^1$-analytic families and all $k$-dimensional sections). Induction alone cannot exclude flat
$C^\infty$ families.

**Proposition 4.2 ($C^2$ families).** Let $I\ni0$ be an interval and $t\mapsto\rho_t\in C^2(S^2)$ continuous, with $\rho_t$ even and positive,
$\rho_0\equiv1$, and each $\mathrm{per}_{\rho_t}$ constant in $u$. Then every $\rho_t$ is constant. [proved, unaudited; NEW AS FAR AS WE CAN TELL]
*Proof.* The set $\{t:\rho_t\text{ constant}\}$ is closed, by continuity. It is open: if $\rho_{t_0}\equiv r$, then for $t$ near $t_0$ the hypotheses of
Corollary A.1 hold. ∎

## 5. Finite-dimensional theorem (A3) and what convexity requires

**Proposition 5.1.** Let $L\ge2$ be even and $d_L=\dim E_L=(L+1)(L+2)/2$. If $f=f_0+f'\in E_L$ with $|f_0|\le\frac12$,
$\lVert f'\rVert_{L^2(\bar\sigma)}\le\delta_L:=0.04/((L^2+1)\sqrt{d_L})$ and $\mathrm{per}_{1+f}$ constant, then $f'=0$. [proved, unaudited]
*Proof.* $\lVert f'\rVert_\infty\le\sqrt{d_L}\lVert f'\rVert$ (addition theorem). Restricted to great circles, $f'$ is a trigonometric polynomial of degree $\le L$,
so Bernstein gives $\lVert\nabla f\rVert_\infty\le L\lVert f'\rVert_\infty$ and $\lVert\nabla^2f\rVert_\infty\le L^2\lVert f'\rVert_\infty$. With $a=\sqrt{d_L}\lVert f'\rVert\le0.04/(L^2+1)$:
$\min\rho\ge\frac12-a\ge0.46$, $\lVert\nabla^2f\rVert_\infty\le0.04<0.1\cdot0.46$, and $\lVert\nabla f\rVert_\infty\le0.04/L<0.1\cdot0.46$. Apply Corollary A.1. ∎
A direct proof ($\lVert f'\rVert\le C_L\lVert f'\rVert^2$ from $Rf=c-2\pi-N(f)$ and invertibility of $R$ on $E_L$) gives a worse radius.

*Convexity.* In the regime of Theorem A convexity is automatic (Corollary A.1), so it plays no role in Proposition 5.1. In $E_L$ the convex
bodies form a thin set at the top degree: for $f\in H_L$ with $\lVert f\rVert_{L^2(\bar\sigma)}=\delta$, convexity requires roughly
$\delta\lesssim L^{-2}d_L^{-1/2}$. In the numerics the constraint becomes active at $\delta\approx0.01$–$0.02$ for $L=6$, $\delta\approx0.002$–$0.005$ for $L=12$,
and already at $\delta=0.001$ for $L=16$ (§10.4). Convexity buys nonnegativity of the curvature weights (Remark 1.5), and in fact $\tilde W\ge\frac12$ for the
gauge-path weight (Lemma 6.1). A Hausdorff-local argument would have to exploit this, and Theorem C shows that it cannot do without it.

## 6. The Hausdorff-local problem: what is missing (A6)

ANRY23 (§7, Problem 3 and the sentence after Problem 5) ask the question in Hausdorff neighbourhoods:
$(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$. Three things are known or easily checked here.
- **Slopes.** For convex $K$ in this neighbourhood, the angle between $x\in\partial K$ and the normal at $x$ is at most $\arccos\frac{1-\varepsilon}{1+\varepsilon}$.
  So $|\nabla\rho|/\rho\le2\sqrt\varepsilon/(1-\varepsilon)$, i.e. $\lambda_1\lesssim\sqrt\varepsilon$, which is fine for Theorem A. [proved: elementary]
- **Curvatures.** These are not controlled. Take $\rho=1+aZ$ with $Z\in H_k$, $\lVert Z\rVert_\infty=1$ and $a=c/k^2$. Then $K$ is convex, within
  Hausdorff distance $c/k^2$ of $B$, and its section curvatures deviate by $O(1)$. For such bodies $\lVert V\rVert_\infty\asymp1$, and the linear part
  $Rf$ and the nonlinear part $N(f)=I[mf]$ are of the same order $\lVert f\rVert_{L^2}$ in $H^{1/2}$: there is no small parameter. [proved: scaling]
  What survives is weak control: the section curvature measures $\rho\kappa\,dt$ are positive, with total mass $2\pi(1+O(\varepsilon))$ (close to the
  turning angle), and their distribution functions are within $O(\sqrt\varepsilon)$ of uniform.
- **Positivity alone is not enough in general.** Smooth positive weights can destroy injectivity of weighted Radon transforms:
  - Boman's planar counterexample: J. Boman, *An example of non-uniqueness for a generalized Radon transform*, J. Anal. Math. 61 (1993) 395–401,
    DOI 10.1007/BF02788850;
  - in $\mathbb R^3$, with continuous positive rotation-invariant weights: F. Goncharov, J. Geom. Anal., arXiv:1709.09954.

  Any argument must use the specific form $W=\int_0^1\rho_s\kappa_s\,ds$. [failed route, KNOWN obstruction for general weights]

**Missing estimate (ML), a priori curvature control.** *There are $\varepsilon_1>0$ and a function $\omega$ with $\omega(\varepsilon)\to0$ as
$\varepsilon\to0$ such that every origin-symmetric convex body $K$ with $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$, $\varepsilon\le\varepsilon_1$, and
$\mathrm{per}_K$ constant has $\rho_K\in C^{1,1}(S^2)$ and $\lVert\nabla^2\rho_K\rVert_{L^\infty}\le\omega(\varepsilon)$.*

Convexity cannot be dropped from (ML). The star bodies $K_\varepsilon$ of Theorem C have constant section perimeters, lie within Hausdorff distance $C\varepsilon$
of $B$, and have unbounded curvature (corners).
(ML) together with Theorem A (in its $C^{1,1}$ form, Remark (i)) and the slope bound gives Hausdorff-local rigidity: for $\varepsilon$ small,
$\lambda_1\le2\sqrt\varepsilon\,(1+\varepsilon)/(1-\varepsilon)^2\le0.1$ and $\lambda_2\le\omega(\varepsilon)/(1-\varepsilon)\le0.1$. [proved: the implication]

(ML) is equivalent to: whenever constant-perimeter convex bodies $K_j\to B$ in the Hausdorff metric, $\nabla^2\rho_{K_j}\to0$ uniformly. By Corollary A.3,
(ML) follows from any non-quantitative regularity bound: *there are $\varepsilon_1,\alpha>0$ and $M$ such that constant-perimeter origin-symmetric
convex bodies within Hausdorff distance $\varepsilon_1$ of $B$ have $\lVert\rho_K\rVert_{C^{2,\alpha}}\le M$.* This is an a priori estimate for the
nonlinear integral-geometric equation $\mathrm{per}_K\equiv c$. We know no regularity theory for it: $R$ gains half a derivative, but
$N(f)=I[mf]$ gains nothing once $m$ is not small.

**Equivalent weaker target (ML-X), weighted X-ray inequality.** It suffices that
$\lVert g\rVert_{L^2}\le C\lVert I[\tilde Wg]\rVert_{H^{1/2}}$ for $g=\rho_1-\rho_2$, uniformly over pairs of convex bodies $\varepsilon$-close to $B$, where
$\tilde W\ge0$ is the gauge-path weight of Remark 1.5. Our proof gives this when $\tilde W-1$ is small in $L^\infty$ together with one fibre derivative.
What is needed is the same inequality when $\tilde W$ is only known to satisfy Lemma 6.1 below. For general positive weights the inequality is false
(Boman-type weights), so (ML-X) must use the geometric origin of $\tilde W$. We regard (ML) as the smallest missing lemma.

**Lemma 6.1 (what convexity gives the gauge-path weight).** Let $K$ be convex and origin-symmetric with $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$, $\varepsilon\le\frac1{10}$,
$\rho_1=\rho_K\in C^2$, $\rho_2\equiv1$, and $1/\rho_s=(1-s)+s/\rho_1$. Put $q_s=(1/\rho_s)_{tt}+1/\rho_s$ along great circles. Then:
1. $q_s=(1-s)+s\,q_1$ with $q_1\ge0$, so the section-curvature function is affine along the path;
2. $\tilde W=\int_0^1\rho_s^3\kappa_s\,ds/\rho_1\ \ge\ \tfrac12(1-C\varepsilon)$ on $SS^2$;
3. $\int_{C_u}\tilde W\,dt\le2\pi(1+C\varepsilon)$ for every $u$, with an absolute constant $C$.

[proved: elementary] *Proof.* Part 1 is linearity of $1/\rho_s$ in $s$, and $q_1\ge0$ is convexity (Remark 1.5). By Remark 1.5, $\rho\kappa=\rho^4q/(\rho^2+\rho_t^2)^{3/2}$, so
$\tilde W=\int_0^1q_s\,a_s\,ds$ with $a_s=\rho_s^6/((\rho_s^2+\rho_{s,t}^2)^{3/2}\rho_1)$. Here $\rho_s\in[1-\varepsilon,1+\varepsilon]$, and $|\nabla\rho_s|/\rho_s\le\rho_s|\nabla\rho_1|/\rho_1^2\le C\sqrt\varepsilon$
by the slope bound above, so $a_s=1+O(\varepsilon)$. Part 2 follows from $q_s\ge1-s$. For part 3, $\int_{C_u}q_s\,dt=\int_{C_u}\rho_s^{-1}dt\le2\pi/(1-\varepsilon)$, because
$(1/\rho_s)_{tt}$ integrates to zero on a closed curve, and $q_s\ge0$. ∎

So, compared with the ball, convexity buys a uniform lower bound $\tilde W\ge\frac12$ and an upper bound for the circle averages. Only pointwise upper
bounds are missing, since curvature can be large. More precisely, the proof gives $\tilde W=(1+O(\varepsilon))\cdot\frac12(1+q_1)$ pointwise, where
$q_1\ge0$ has circle averages $\frac1{2\pi}\int_{C_u}q_1\,dt=1+O(\varepsilon)$; to first order $q_1=1-g_{tt}-g$ with $g=\rho_1-1$. Whether these one-sided bounds
suffice for (ML-X) is the open question; we found neither a proof nor a counterexample.

**Proposition 6.2 (infinitesimal rigidity implies local rigidity).** Let $\rho_0\in C^2(S^2)$ be even and positive, $w_0=\rho_0\kappa_0$ on $SS^2$, and
assume $\lVert h\rVert_{L^2}\le C_0\lVert I[w_0h]\rVert_{H^{1/2}}$ for all even $h\in L^2$. There is $\eta_0=\eta_0(C_0,\lVert\rho_0\rVert_{C^2},\min\rho_0)>0$ such that even
$\rho_1,\rho_2$ with $\lVert\rho_i-\rho_0\rVert_{C^2}\le\eta_0$ and $\mathrm{per}_{\rho_1}=\mathrm{per}_{\rho_2}$ coincide. [proved, unaudited]
*Proof.* As in Theorem A, $\mathrm{per}_{\rho_1}-\mathrm{per}_{\rho_2}=I[Wg]$ with $W=\int_0^1\Phi(\rho_s,\nabla\rho_s(\tau),\nabla^2\rho_s(\tau,\tau))\,ds$. Also
$w_0=\Phi(\rho_0,\nabla\rho_0(\tau),\nabla^2\rho_0(\tau,\tau))$. Since $\Phi$ is smooth for $a>0$ and $\partial_\psi$ acts on its arguments without $\theta$-derivatives
(Lemma 3.2), $\lVert W-w_0\rVert_\infty+\lVert\partial_\psi(W-w_0)\rVert_\infty\le C(\rho_0)\eta_0$. By Lemma X,
$\lVert g\rVert\le C_0\lVert I[(w_0-W)g]\rVert_{H^{1/2}}\le C_0C_XC(\rho_0)\eta_0\lVert g\rVert$. ∎
Theorem A is the case $\rho_0\equiv1$, $w_0\equiv1$, $I[w_0\,\cdot\,]=R$. *Remark* [sketch, standard FIO calculus, not checked in detail]: for $C^\infty$
strictly convex $K_0$ the weight $w_0$ is smooth and positive, so $h\mapsto I[w_0h]$ on even functions is an elliptic Fourier integral operator with the
same canonical relation as $R$. It is Fredholm $L^2_{\rm even}\to H^{1/2}_{\rm even}$ of index $0$, by the homotopy $(1-s)+sw_0$ to $R$. So the hypothesis
of Proposition 6.2 is equivalent to injectivity of the linearization at $K_0$. A non-ball solution with injective linearization would be isolated
modulo dilation, so local arguments near the ball cannot rule out distant solutions.

## 7. Bodies of revolution (A7)

Let $\rho_K(x)=R(x_3)$ with $R$ even, positive and Lipschitz on $(-s_1,s_1)$; this covers all convex bodies of revolution. Let $\alpha$ be the
angle between $u$ and the axis and $s=\sin\alpha$ ($s=0$: equatorial plane; $s=1$: planes through the axis). On $C_u$ one has $x_3=s\sin t$, so
$$\mathrm{per}(s)=\int_0^{2\pi}\sqrt{R(s\sin t)^2+s^2\cos^2t\,R'(s\sin t)^2}\,dt=4\int_0^s\sqrt{\frac{R(z)^2}{s^2-z^2}+R'(z)^2}\,dz,\qquad\mathrm{per}(0)=2\pi R(0).$$
The equation is of Volterra type: $\mathrm{per}(s)$ depends only on $R|_{[0,s]}$. [proved]
[numerical] `code_A/revolution_check.py` (R1): agreement with the 3-D great-circle computation to $10^{-12}$.

**Lemma 7.1 (exact Abel identity).** Normalize $R(0)=1$ and put $h(s)=\mathrm{per}(s)/4-\pi/2$. For $0\le z<s_1$,
$$R(z)-1=\frac2\pi\frac{d}{dz}\int_0^z\frac{s\,h(s)}{\sqrt{z^2-s^2}}\,ds-\frac{2z}{\pi}\int_0^zR'(w)^2M(w,z)\,dw,\qquad
M(w,z)=\int_0^{\pi/2}\frac{\sin^2\psi\,d\psi}{\sqrt{R(w)^2+R'(w)^2(z^2-w^2)\sin^2\psi}}\in\Big(0,\frac{\pi}{4R(w)}\Big].$$
[proved, unaudited] Conversely, by injectivity of the Abel transform, $\mathrm{per}\equiv2\pi$ on $[0,s_1)$ iff
$G[R](z):=R(z)-1+\frac{2z}\pi\int_0^zR'^2M\,dw$ vanishes on $[0,s_1)$.
*Proof.* Write $\sqrt{R^2+\xi R'^2}=R+\xi R'^2/(\sqrt{R^2+\xi R'^2}+R)$ with $\xi=s^2-z^2$. Then
$\mathrm{per}(s)/4=A[R](s)+B(s)$, where
$$A[\varphi](s)=\int_0^s\frac{\varphi(z)\,dz}{\sqrt{s^2-z^2}},\qquad B(s)=\int_0^s\frac{R'^2\sqrt{s^2-z^2}}{\sqrt{R^2+(s^2-z^2)R'^2}+R}\,dz\ \ (\ge0).$$
Abel's identity $\int_0^z\frac{s\,A[\varphi](s)}{\sqrt{z^2-s^2}}ds=\frac\pi2\int_0^z\varphi$ follows from Fubini and
$\int_w^z\frac{s\,ds}{\sqrt{(s^2-w^2)(z^2-s^2)}}=\frac\pi2$; also $A[1]=\pi/2$. Substituting $s^2=w^2+(z^2-w^2)\sigma$ gives
$$\int_0^z\frac{sB(s)}{\sqrt{z^2-s^2}}ds=\int_0^zR'(w)^2\,\tfrac12\xi\Lambda(w,\xi)\big|_{\xi=z^2-w^2}dw,\qquad\Lambda(w,\xi)=\int_0^1\sqrt{\tfrac{\sigma}{1-\sigma}}\,\frac{d\sigma}{\sqrt{R^2+R'^2\xi\sigma}+R}.$$
With $S=\sqrt{R^2+R'^2\xi\sigma}$ one has $\partial_\xi[\xi/(S+R)]=1/(2S)$, because $\xi R'^2\sigma=(S-R)(S+R)$. Differentiating in $z$ (the boundary
term vanishes at $w=z$), and using $\sigma=\sin^2\psi$, gives the formula. ∎
[numerical] (R2): for a non-constant profile, both sides agree to $10^{-9}$ at $z=0.1,\dots,0.9$.

**Theorem B (zone-local rigidity).** Let $0<s_1\le1$ and let $R$ be even, positive and Lipschitz on $(-s_1,s_1)$. Assume either
(i) $R\in C^1(-s_1,s_1)$, or (ii) $zR'(z)\ge-(2-c)R(z)$ for a.e. $z\in(0,s_1)$, for some $c>0$. If $\mathrm{per}(s)=2\pi R(0)$ for all
$s\in[0,s_1)$, i.e. all central sections by planes within angle $\arcsin s_1$ of the equatorial plane have the perimeter of the equator, then
$R\equiv R(0)$ on $(-s_1,s_1)$. [proved, unaudited]
In particular ($s_1=1$): a star body of revolution with $C^1$ radial function and constant section perimeters is a ball, and so is **every
origin-symmetric convex body of revolution, with no smoothness assumption**. For convex bodies (ii) holds with $c=1$: in a meridian half-plane the
boundary is a convex curve symmetric in both axes, so its height $zR(z)$ is nondecreasing in $z\in[0,1)$, i.e. $zR'\ge-R$ a.e. Neither $C^2$ nor
convexity is needed in case (i). Theorem C below shows that (i) and (ii) cannot simply be dropped.
*Proof.* Normalize $R(0)=1$. Then $h\equiv0$, so by Lemma 7.1
$$R(z)-1=-\tfrac{2z}\pi\int_0^zR'^2M\,dw\le0 .$$
Let $z_*=\sup\{z<s_1:R\equiv1\text{ on }[0,z]\}$ and suppose $z_*<s_1$. Fix $z_1\in(z_*,s_1)$, let $R_{\min}=\min_{[0,z_1]}R>0$, and for
$0<\delta\le z_1-z_*$ let $\mu(\delta)=\operatorname{ess\,sup}_{[z_*,z_*+\delta]}|R'|\le\mathrm{Lip}(R)$. For a.e. $z\in[z_*,z_*+\delta]$, differentiating the identity
(the integrals start at $z_*$) and using $M(z,z)=\pi/(4R(z))$ gives
$$R'(z)\Big(1+\frac{zR'(z)}{2R(z)}\Big)=-\tfrac2\pi\int_{z_*}^zR'^2M\,dw-\tfrac{2z}\pi\int_{z_*}^zR'(w)^2\partial_zM(w,z)\,dw .$$
Since $|M|\le\pi/(4R_{\min})$ and $|\partial_zM(w,z)|\le\frac\pi4zR'(w)^2/R_{\min}^3$, the right side is at most $C_1\delta\mu^2$, with
$C_1=C_1(R_{\min},\mathrm{Lip}R)$.
- Case (ii): the bracket is at least $c/2$, so $\mu\le(2C_1/c)\,\delta\mu^2\le(2C_1\mathrm{Lip}(R)/c)\,\delta\mu$, hence $\mu=0$ once $\delta<c/(2C_1\mathrm{Lip}R)$.
- Case (i): $R'(z_*)=0$, by evenness if $z_*=0$ and by $C^1$ otherwise. So $\mu(\delta)\to0$, the bracket tends to $1$, and $\mu\le2C_1\delta\mu^2$ forces
  $\mu=0$ for small $\delta$.

Either way $R\equiv1$ on $[z_*,z_*+\delta]$, contradicting the choice of $z_*$. ∎

**Theorem C (non-convex Lipschitz bodies of revolution with constant section perimeters).** For every $z_*\in(0,1)$ there is $\varepsilon_0>0$ such
that for every $\varepsilon\in(0,\varepsilon_0)$ there is an even Lipschitz function $R$ on $[-1,1]$ with the following properties:
- $R\equiv1$ on $[-z_*,z_*]$;
- $R'\approx-2R/z$ on $z_*<|z|<z_*+\varepsilon$ (a "fold": $R$ drops by about $2\varepsilon/z_*$);
- $|R'|=O(\varepsilon)$ on $z_*+\varepsilon<|z|\le1$;
- $R$ is $C^1$ except at $|z|\in\{z_*,z_*+\varepsilon\}$;
- $\mathrm{per}(s)=2\pi$ for every $s\in[0,1]$.

So $\rho(x)=R(x_3)$ is the radial function of an origin-symmetric Lipschitz star body $K_\varepsilon$, not a ball and not convex, with all central
sections of perimeter $2\pi$ and $(1-C\varepsilon)B\subset K_\varepsilon\subset(1+C\varepsilon)B$, $C=C(z_*)$. [proved, unaudited] + [numerical]
*Proof.* By Lemma 7.1 and its converse, it suffices to solve $G[R]=0$ on $[0,1]$. With $R\equiv1$ on $[0,z_*]$ we have $G(z_*)=0$, and $G$ is
absolutely continuous for piecewise $C^1$ $R$, so $G\equiv0$ on $[z_*,1]$ iff $\frac d{dz}G=0$ a.e., i.e.
$$\frac z{2R}R'^2+R'+E=0,\qquad E(z)=\tfrac2\pi\int_{z_*}^zR'^2M\,dw+\tfrac{2z}\pi\int_{z_*}^zR'^2\partial_zM\,dw .$$
This quadratic in $R'$ has the roots $\Phi_\pm=\frac Rz\big(-1\pm\sqrt{1-2zE/R}\big)$: $\Phi_+\approx-E$ is the smooth branch of Theorem B, and
$\Phi_-\approx-2R/z$ is the fold branch. Theorem B(i) selects $\Phi_+$ at a $C^1$ point; at a corner either root may be taken.
- *Fold, $[z_*,z_*+\varepsilon]$:* solve $R'=\Phi_-(z,R,E)$ with $R(z_*)=1$, $E(z_*)=0$. The map $p\mapsto\Phi_-(z,1+\int_{z_*}p,E[p])$ sends
  $\{\lVert p+2/z_*\rVert_\infty\le1\}$ into itself and is a contraction for small $\varepsilon$. Indeed $E[p]$ is an integral over an interval of length
  $\le\varepsilon$ of functions smooth in $(R(w),p(w))$, so $E$ and its Lipschitz constant in $p$ are $O(\varepsilon)$, and $\Phi_-(z,1,0)=-2/z$.
- *Smooth part, $[z_*+\varepsilon,1]$:* solve $R'=\Phi_+(z,R,E)$, where $E$ now contains the fold. Local existence is as before. For the a priori
  bound, let $P=2/z_*+1$. As long as $|R'|\le K\varepsilon\le1$ there, we have $R\ge1-(P+K)\varepsilon\ge\frac12$ and
  $|E|\le C(P)\,\varepsilon$, with $C(P)$ independent of $K$ (the fold contributes $O(P^4\varepsilon)$, the rest $O(K^2\varepsilon^2)$). Hence
  $1-2zE/R\ge\frac12$, and by $|\sqrt{1-x}-1|\le|x|$ for $|x|\le\frac12$ we get $|R'|=|\Phi_+|\le2|E|\le2C(P)\varepsilon$. With $K=4C(P)$ this
  improves the assumed bound to $K\varepsilon/2$. By continuity the bound holds on the whole interval of existence, and with it the uniform local
  existence step, so the solution continues to $z=1$ once $\varepsilon$ is small.

Then $G\equiv0$ on $[0,1]$, and $R$ is not constant since $R'\approx-2/z_*$ on the fold. On the fold $(zR)'=R+zR'\approx-R<0$, so the meridian
curve turns back towards the axis and $K_\varepsilon$ is not convex. ∎
*Structure.* The same computation shows that every Lipschitz solution has $R'(z)\in\{\Phi_+,\Phi_-\}$ for a.e. $z$. It is the ball iff $R'=\Phi_+$ a.e.,
by uniqueness for the smooth branch. So Lipschitz solutions are plentiful: the branch may switch at any point where both roots are real. Convexity
($zR'\ge-R$) rules out $\Phi_-$, since $z\Phi_-\le-R$ with equality only when the roots merge. [proved, unaudited]
[numerical] `code_A/revolution_branches.py` / `.out` solves both phases by cellwise collocation and recomputes $\mathrm{per}(s)$ directly from
the profile with Gauss quadrature split at all slope jumps:

| $z_*$ | $\varepsilon$ | $N$ | $\max_s\lvert\mathrm{per}(s)-2\pi\rvert$ | $\sup\lvert R-1\rvert$ | $\min(zR)'$ |
|---|---|---|---|---|---|
| 0.5 | 0.05 | 400 | $2.8\times10^{-6}$ | 0.188 | $-1.13$ |
| 0.5 | 0.05 | 1600 | $1.7\times10^{-7}$ | 0.188 | $-1.12$ |
| 0.3 | 0.01 | 1600 | $4.0\times10^{-7}$ | 0.063 | $-1.06$ |
| 0.5 | 0.01 | 1600 | $5.7\times10^{-8}$ | 0.040 | $-1.04$ |
| 0.8 | 0.01 | 1600 | $2.8\times10^{-9}$ | 0.025 | $-1.02$ |
| 0.5 | 0.002 | 1600 | $1.4\times10^{-8}$ | 0.0075 | $-1.01$ |
| 0.5 | 0.1 | 1600 | $3.1\times10^{-7}$ | 0.352 | $-1.17$ |

The maximum is over 400 values of $s\in(0,1]$. The error decreases like $N^{-2}$ (first two rows), and the profiles exist up to the pole even for
$\varepsilon=0.1$, beyond the perturbative range of the proof. An independent check (`fold_3d_check.py` / `.out`) uses neither the $s$-reduction nor
derivatives. For the body with $z_*=0.5$, $\varepsilon=0.05$ ($\sup|R-1|=0.19$) it measures polygonal lengths of 20 central sections in $\mathbb R^3$. The
worst $|\mathrm{per}-2\pi|$ is $5.4\times10^{-5}$ with $4\cdot10^5$ vertices and $1.1\times10^{-5}$ with $1.6\cdot10^6$. This decrease like $1/M$ is what chords
cutting the corner circles produce.
*Consequences.*
(1) The $C^1$ hypothesis in the HNRZ theorem and in Theorem B(i), and convexity in Theorem B(ii), cannot be replaced by "Lipschitz".
(2) Among star bodies, constant section perimeters do **not** force a ball, even arbitrarily close to $B$ in the Hausdorff metric. So the
Hausdorff-local question (Q-loc-H) is false for star bodies, and any proof of (Q) or (Q-loc-H) must use convexity. In particular (ML) must use convexity.
The bodies $K_\varepsilon$ have $\rho\in W^{1,\infty}$ but not $C^1$, and $\lVert\nabla\rho\rVert_\infty/\rho\approx2\sqrt{1-z_*^2}/z_*$ is not small, so there is no conflict with
Theorem A.
(3) Convexity is exactly what excludes the fold branch: Theorem B(ii) holds for convex bodies, while $(zR)'<0$ on the fold. In terms of Remark 1.5,
at the upper corner circle $|z|=z_*+\varepsilon$ the meridian curve turns clockwise. So the section-curvature measure $\rho\kappa\,dt$ of every central
section crossing that circle has a negative atom there.
(4) Some problem lists state Gardner's question for star bodies: an AIM workshop problem list (item 20, attributed to Gardner, as reproduced in
an online problem archive, seen 2026-12-09) asks it for "origin-symmetric star bodies". Read literally, with Lipschitz radial functions allowed,
$K_\varepsilon$ and $B$ answer that formulation in the negative. Gardner's book states the question for convex bodies (N114), and Rusu's thesis states
the starlike conjecture in a $C^1$ class. Neither is affected.

**7.4 Remarks.**
(a) *Literature.* The global statement for $C^1$ star bodies of revolution is attributed to Howard–Nazarov–Ryabogin–Zvavitch (unpublished
preprint). The sources describe it differently:
- Gardner's update V3.0 (report on Problem 7.6) and the 2013 Ryabogin–Yaskin–Zvavitch survey (§3) say they answer the uniqueness question.
- Yaskin 2010 (§1) describes the special case where one body is the ball.

Their proof is not available to us. The zone-local statement and the exact identity of Lemma 7.1 are NEW AS FAR AS WE CAN TELL.
(b) **Theorem B′ (uniqueness, zone-local).** Let $R_1,R_2\in C^1(-s_1,s_1)$ be even and positive, with $\mathrm{per}_1=\mathrm{per}_2$ on $[0,s_1)$, and assume
$(zR_1)'\ne0$ on $[0,s_1)$. Then $R_1=R_2$ on $(-s_1,s_1)$. [proved, unaudited]

Theorem B is the case $R_2\equiv R(0)$, since $(z\cdot1)'=1$. The hypothesis says that the height $zR(z)$ of the boundary point has no critical point in the
zone, i.e. there is no horizontal tangent plane. It holds for every strictly convex $C^1$ body of revolution with $s_1=1$, and fails on a flat top face.

*Proof.* $\mathrm{per}(0)$ gives $R_1(0)=R_2(0)$; normalize this to $1$, and let $g=R_1-R_2$. Lemma 7.1 for both profiles gives
$$g(z)=\tfrac{2z}\pi\int_0^z(\Psi_2-\Psi_1)(w,z)\,dw,\qquad\Psi_i=R_i'(w)^2M_i(w,z),$$
with $M_i$ built from $R_i$. Let $z_*$ be the first deviation point, so $g'(z_*)=0$ and the integrals start at $z_*$. Fix $z_1\in(z_*,s_1)$. On $[0,z_1]$ the
functions $M_i$ and $\partial_zM_i$ are smooth in $(R_i(w),R_i'(w))$, since $R_i\ge R_{\min}>0$. Hence $|\Psi_2-\Psi_1|$ and
$|\partial_z\Psi_2-\partial_z\Psi_1|$ are at most $C_L(|g(w)|+|g'(w)|)$. Differentiate, use $M_i(z,z)=\pi/(4R_i(z))$, $R_2'=R_1'-g'$ and $R_2=R_1-g$:
$$g'(z)\Big(1+\frac{zR_1'(z)}{R_2(z)}\Big)=\tfrac2\pi\int_{z_*}^z(\Psi_2-\Psi_1)+\tfrac{2z}\pi\int_{z_*}^z(\partial_z\Psi_2-\partial_z\Psi_1)+\frac z2\frac{R_1'^2g}{R_1R_2}+\frac z2\frac{g'^2}{R_2}.$$
On $[z_*,z_*+\delta]$, put $\mu(\delta)=\max|g'|$, so $|g|\le\delta\mu$ and the right side is at most $C(\delta+\mu)\mu$. As $\delta\to0$, the bracket on the left
tends to $(zR_1)'(z_*)/R_1(z_*)\ne0$. So $c\,\mu\le C(\delta+\mu(\delta))\mu$, with $\mu(\delta)\to0$; hence $\mu=0$ for small $\delta$, contradicting the choice
of $z_*$. ∎

*Novelty.* Gardner's update and the RYZ survey report the uniqueness statement for all $C^1$ star bodies of revolution (HNRZ, unpublished), so the
statement is KNOWN (claimed) in a stronger form. This proof and its zone-local form are NEW AS FAR AS WE CAN TELL.
(c) *Other symmetries.* Invariance under a finite group (prism, cube or icosahedral symmetry) removes the Volterra structure. It only restricts the
harmonic spaces in the numerics (degree-2 harmonics vanish for cube symmetry). Nothing is proved for these classes. [open]

## 8. Polytopes (A9)

Yaskin's proof (JMAA 371 (2010), §2, Case 1) takes a vertex $u$ of $P$ such that the line $\mathbb Ru$ contains no vertex of $Q$. It works in a small
cap $\Lambda$ around a direction $\xi_0$ with $u\in\xi_0^\perp$, chosen so that for $\xi\in\Lambda$ the plane $\xi^\perp$ contains no vertex of $P$ or $Q$
other than possibly $\pm u$. It uses that on $\Lambda$, $S(Q\cap\xi^\perp)$ is given by one analytic formula, while $S(P\cap\xi^\perp)$ switches between
two formulas across the great circle $\{\xi\perp u\}$. The contradiction
(Lemma 2.1 and the determinant sign Lemma 2.2) concerns only $P$. For $Q=$ ball, $S(Q\cap\xi^\perp)$ is constant and Case 1 applies to every vertex.
So no origin-symmetric convex polytope has constant section perimeters. [conditional on: Case 1 uses $Q$ only through the analyticity of
$\xi\mapsto S(Q\cap\xi^\perp)$ on $\Lambda$; checked from the proof outline, not line by line]

## 9. False routes (A10)

- *Energy identity.* $\langle Rf,f\rangle=\sum2\pi P_k(0)\lVert f_k\rVert^2$ is indefinite, since $\mathrm{sgn}P_k(0)=(-1)^{k/2}$. Testing $Rf=-N(f)$ against $f$
  gives nothing; one must invert $R$, as in Lemma 3.1. [failed]
- *Sign of $N$.* With $\mathrm{per}\equiv2\pi$: $Rf=-N(f)\le0$, so $\int f\,d\bar\sigma\le0$, i.e. the mean of $\rho$ is at most $c/2\pi$. This is consistent with the
  ball, and with any small $f$ satisfying the linearized equation; it gives no contradiction. [failed]
- *Sectionwise isoperimetry with Funk.* $\mathrm{per}^2\ge4\pi\,\mathrm{area}=2\pi R(\rho^2)$ and $R\rho\le\mathrm{per}\le Rh_K$ give $R(\rho^2)\le c^2/2\pi$ and $R\rho\le c$.
  Integrating, $\int\rho^2\le c^2/(4\pi^2)$ and $\int\rho\le c/2\pi$, which are satisfied by the ball with equality. No rigidity follows. [failed]
- *Busemann.* The Busemann intersection inequality bounds $\int_{S^2}\mathrm{area}(K\cap u^\perp)^3du$ above by a multiple of $\mathrm{vol}(K)^2$, with equality
  exactly for origin-symmetric ellipsoids (Gardner's book, Ch. 9). Sectionwise isoperimetry gives $\mathrm{area}(K\cap u^\perp)\le c^2/4\pi$. Both bounds are
  sharp at the ball and point the same way. A contradiction would need a reverse inequality, a lower bound on section areas in terms of $c$, which is
  as hard as the problem. The same holds for the Funk-type section inequalities. Stability versions (Bonnesen in each section) only bound
  $\int(\mathrm{per}^2-4\pi\,\mathrm{area})$ by the same unknown quantity. [failed]
- *Crofton.* $\int_{S^2}\mathrm{per}_K$ equals an integral over lines meeting $K$, weighted by $\mathrm{dist}(o,\ell)^{-1}$, which is Cauchy's formula in disguise. No
  extremal property singles out the ball under the constraint. [failed]
- *Projections are linear.* $\mathrm{per}(K|u^\perp)=Rh_K(u)$ (Cauchy), so the projection analogue is linear: constant width. The section problem
  differs exactly by $N(f)$; no duality transfers the linear answer. [KNOWN, context]

## 10. Numerics (A8; evidence only; all runs at nice 10 with at most 2 threads)

**10.1 Identities.** (I1) $1.5\times10^{-16}$; (I2) $1.2\times10^{-9}$; (I3) $9\times10^{-12}$; (R1) $10^{-12}$; (R2) $10^{-9}$; Lemma X checks
$5\times10^{-15}$ and $1.4\times10^{-14}$. Files: `estimate_check.out`, `revolution_check.out`, `lemmaX_check.out`.

**10.2 The bilinear estimate.** For random single-degree $f\in H_k$ normalized to $\lVert f\rVert_{C^2}=0.02$ (`estimate_check.out`):

| $k$ | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|
| $\lVert P_{\ge1}N\rVert_{H^{1/2}}/(\lVert f\rVert_{C^2}\lVert f\rVert_{L^2})$ | 0.78 | 0.98 | 0.99 | 0.95 | 0.93 | 1.00 | 0.96 | 0.96 | 0.87 | 0.91 |
| same with $\lVert f\rVert_{C^1}$ | 1.76 | 3.81 | 5.52 | 6.65 | 7.84 | 10.24 | 11.90 | 13.10 | 13.08 | 16.43 |

For mixed $f=a(Y_2+Y_k)$, the $C^2$-ratio is 0.63–0.68 for $k=6$–$18$. This is consistent with the proof of Theorem A, which gives
$\lVert N(f)\rVert_{H^{1/2}}\le C_X(\lVert m\rVert_\infty+\lVert\partial_\psi m\rVert_\infty)\lVert f\rVert_{L^2}$, and shows that $C^1$ smallness does not suffice for this
estimate.

**10.3 Stability.** For random pairs with $\lambda_2\in[0.01,0.09]$ (`stability_check.out`), the observed ratio
$\lVert\rho_1-\rho_2\rVert_{L^2}/\lVert\mathrm{per}_1-\mathrm{per}_2\rVert_{H^{1/2}}$ is between 0.159 and 0.197. The proved bound $0.2125/(1-3.097\eta)$ ranges from 0.23 to
1.49. The value $1/2\pi=0.159$ is the constant mode.

**10.4 Search in $E_L$ (convex bodies).** `harmonic_search.py` minimizes the scale-free defect
$J=\lVert\mathrm{per}-\overline{\mathrm{per}}\rVert_{L^2}/\overline{\mathrm{per}}$ over $f\in\bigoplus_{2\le k\le L,\,k\text{ even}}H_k$ with $\lVert f\rVert_{L^2(\bar\sigma)}=\delta$. It adds a penalty
$10^4\cdot\mathrm{mean}(\max(0,-(\rho^2+2\rho_t^2-\rho\rho_{tt})))^2$ for non-convexity, uses L-BFGS with 2–3 starts (one in the top degree), and
reports $\text{ratio}=J/(|P_L(0)|\delta)$. The ratio is about 1 in the linear regime; a non-ball solution would drive it to 0.
"Margin" is the minimum of $\rho^2+2\rho_t^2-\rho\rho_{tt}$ over sampled $(\theta,\tau)$ (here $\rho\approx1$), so $0$ means the convexity constraint is
active. "$C^2$" is $\max|f_t|+\max|f_{tt}|$ over the samples, i.e. about $\lVert\nabla f\rVert_\infty+\lVert\nabla^2f\rVert_\infty$. Results (best start; files `search_L6.out`, `search_L12a.out`, `search_L12b.out`, `search_L16.out`):

| $L$ | $\delta$ | min ratio | margin | $C^2$ | dominant degree (mass) |
|---|---|---|---|---|---|
| 6 | 0.002 | 0.976 | +0.89 | 0.12 | 6 (1.00) |
| 6 | 0.005 | 0.940 | +0.73 | 0.30 | 6 (1.00) |
| 6 | 0.010 | 0.870 | +0.14 | 0.96 | 6 (0.89) |
| 6 | 0.020 | 0.805 | 0.00 | 1.22 | 6 (0.97) |
| 6 | 0.050 | 0.921 | 0.00 | 1.52 | 4 (0.78) |
| 12 | 0.001 | 0.959 | +0.51 | 0.53 | 12 (0.89) |
| 12 | 0.002 | 0.870 | +0.01 | 1.07 | 12 (0.74) |
| 12 | 0.005 | 0.794 | 0.00 | 1.09 | 12 (0.92) |
| 12 | 0.010 | 0.947 | 0.00 | 1.28 | 8 (0.86) |
| 12 | 0.020 | 0.941 | 0.00 | 2.23 | 6 (0.78) |
| 16 | 0.001 | 0.875 | 0.00 | 1.07 | 16 (0.67) |
| 16 | 0.002 | 0.840 | 0.00 | 1.13 | 16 (0.80) |
| 16 | 0.004 | 0.961 | 0.00 | 1.21 | 14 (0.63) |

*Reading.* The ratio dips by about 20% where convexity first becomes active, and recovers for larger $\delta$, where the convexity constraint pushes
mass to lower degrees. It never drops below 0.79. A non-ball solution in $E_L$ at these sizes would need ratio 0. At the dip the minimizers sit on
the convexity boundary, so $\max f_{tt}\approx1$, far outside the hypotheses of Theorem A ($\lVert\nabla^2f\rVert_\infty\le0.1$). So the evidence for rigidity reaches beyond the proved
regime, in finite dimensions only. The L-BFGS runs are local, with 1–3 starts per $\delta$ (the $L=12$, $\delta=0.005$ row has one start); this is
evidence, not a certificate. [numerical]

**10.5 Weighted injectivity at corrugated convex bodies (evidence for (ML-X)).** `weighted_injectivity.py` / `.out`. Take $\rho=1+aZ_k$ ($Z_k$ a
random harmonic of degree $k$, $\lVert Z_k\rVert_\infty=1$), with $a$ chosen so that $\max|\rho\kappa-1|=$ dev. The body is convex, at Hausdorff distance
$\le a$ from $B$, and outside Theorem A once dev is not small. On even functions of degree $\le L_p$ it compares smallest singular values, from
$L^2$ to $H^{1/2}$, of three operators:
- $R$;
- the linearization $L_K h=\int_{C_u}\rho\kappa\,h$;
- the (ML-X) operator $T_Kh=\int_{C_u}\tilde Wh$, with $\tilde W$ the gauge-path weight between $B$ and $K$.

| $k$ | dev | $a$ | $\min\tilde W$ | $L_K/R$ ($L_p=8$) | $T_K/R$ ($L_p=8$) | $L_K/R$ ($L_p=16$) | $T_K/R$ ($L_p=16$) |
|---|---|---|---|---|---|---|---|
| 4 | 0.60 | 0.047 | 0.70 | 0.62 | 0.81 | 0.52 | 0.76 |
| 4 | 0.99 | 0.075 | 0.51 | 0.40 | 0.69 | 0.23 | 0.61 |
| 8 | 0.60 | 0.013 | 0.70 | 0.79 | 0.90 | 0.62 | 0.81 |
| 8 | 0.99 | 0.022 | 0.51 | 0.66 | 0.83 | 0.39 | 0.69 |
| 12 | 0.60 | 0.0063 | 0.71 | 0.93 | 0.96 | 0.76 | 0.88 |
| 12 | 0.99 | 0.010 | 0.52 | 0.88 | 0.94 | 0.61 | 0.80 |

*Reading.*
- $\min\tilde W\approx\frac12$ at the edge of convexity, as Lemma 6.1 predicts.
- $T_K$ stays uniformly injective in all runs, ratio $\ge0.61$. The ratio decreases with $L_p$, consistent with a high-frequency limit near
  $\min\tilde W\approx\frac12$ (ellipticity).
- $L_K$ degrades as $\min\rho\kappa\to0$, since ellipticity is lost at flat points. This is why the argument should use $\tilde W$, not $\rho\kappa$.

This supports the uniform version of (ML-X), but only for single-harmonic corrugations and finite $L_p$. It is not a test over all convex bodies.
[numerical]

## 11. Novelty summary

- KNOWN: the first-variation formula (classical). Analytic families (Rusu 2008). Bodies of revolution, global, uniqueness form (HNRZ, unpublished).
  Polytope uniqueness (Yaskin 2010). Boman's non-injectivity example for positive weights.
- NEW AS FAR AS WE CAN TELL:
  - Lemma 1.2 (integration-by-parts representation) and Lemma 1.4 (quadratic part as $C[|\nabla f|^2-\det\nabla^2f]$);
  - Lemma X with explicit constant;
  - Theorem A and Corollaries A.1–A.3 (first local uniqueness and rigidity theorem for individual bodies, with explicit $C^2$ thresholds; Hausdorff-local
    rigidity in $C^{2,\alpha}$-bounded classes);
  - Proposition 4.2 ($C^2$ families);
  - Proposition 5.1;
  - Lemma 7.1, Theorem B (including convex bodies of revolution without smoothness) and Theorem B′ (zone-local forms and proofs);
  - Theorem C: non-convex Lipschitz star bodies of revolution, arbitrarily Hausdorff-close to $B$, with constant section perimeters;
  - the polytope consequence (conditional).
  The searches are recorded in `NOTE.md` §3. A hostile audit should check in particular:
  - the Wigner-$d$ identity and the $(l+1)|c_{l,q}|^2$ bound in Lemma X;
  - the claim that the fibre derivative of $Vg$ involves no $\theta$-derivative;
  - the differentiation step in Theorem B, and the a.e. version for Lipschitz profiles;
  - the converse direction of Lemma 7.1 and the bootstrap in Theorem C.

## 12. Code index (`code_A/`)

- `sphere_tools.py`: real spherical harmonics, $S^2$ quadrature, great circles, Funk and cosine multipliers.
- `lemmaX_check.py` / `.out`: Lemma X multipliers, bounds, quadrature, geometry.
- `estimate_check.py` / `.out`: identities (I1)–(I3) and the bilinear estimate (§10.2).
- `stability_check.py` / `.out`: the stability inequality of Theorem A (§10.3).
- `revolution_check.py` / `.out`: bodies of revolution, (R1)–(R2).
- `revolution_branches.py` / `.out`: the fold solutions of Theorem C. Arguments: `z_star fold_length N [profile.npz]` (save profiles to /tmp).
- `fold_3d_check.py` / `.out`: polygonal perimeters of central sections of a saved fold body in $\mathbb R^3$.
- `weighted_injectivity.py` / `.out`: smallest singular values of weighted Funk transforms at corrugated convex bodies (§10.5).
- `harmonic_search.py`, `search_L6.out`, `search_L12a.out`, `search_L12b.out`, `search_L16.out`: constrained search (§10.4).
  Arguments: `L deltas nstarts maxiter`.
