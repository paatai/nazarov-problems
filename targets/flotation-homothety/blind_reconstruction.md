# Blind reconstruction — flotation-homothety (level 1: statements only)

Role: blind reconstructor (see `targets/ROLES.md`). Level 1: only the hypotheses and conclusions of G1–G6 (as given in the task
message) were used. Files read: `targets/ROLES.md`; `NOTE.md` §§1–3 only (source quotes, definitions, known results);
`catalog/papers/P144.md`; the project paper `paper/flotation-continuum/main.tex`. Not opened: `constructor_A.md`, `audit_hostile.md`,
`AUDIT.md`, `code_*` folders of other roles, `NOTE.md` §4 onwards, PROGRESS/STATE/REPORT, problems entries. Scratch code:
`code_blind/`. Numerics are evidence only and are not used in any proof.

Status: COMPLETE (2026-12-08). Level 1 sufficed; level 2 was not needed.

## 0. Verdicts (summary)

| claim | verdict | changes needed |
|---|---|---|
| G1 | VALID | None of substance. Key step: for symmetric $K$ the cap reflected through the chord midpoint stays in $K$, so $h_{K_\delta}=t_\delta$ (Prop. 2.3). Parenthetical: read with $\lambda\in(0,1)$ and $D:=A(\theta,\lambda h(\theta))/\lvert K\rvert$ (the midpoint condition does not involve $D$); strict convexity suffices, $C^1$ not needed. |
| G2 | VALID | (a) holds in the stronger form $\|\Phi_\lambda-\Phi_0\|_\infty\le\frac\lambda2\|\Phi_0\|_\infty\le\frac\lambda2R^2$ for **all** $\lambda\in(0,1)$; the restriction $\lambda\le r/(2R)$ is not needed for (a). (b) quantitative: $\frac{r^2}{\pi R^2}\lambda\le\frac12-D\le\frac{2R^2}{\pi r^2}\lambda$. |
| G3 | VALID | Hypothesis made precise: $\omega$ is a common modulus of $u\mapsto\partial_u^2b(\theta,u)$ on $\lvert u\rvert\le r/2$, and $\lambda\le r/(2R)$. Explicit constants: $\frac{R^3}6\lambda^2\omega(R\lambda)$, and $\frac{M_2R^3(1+M_1)}2\lambda^2+\frac{R^3}2\lambda\omega(R\lambda)$ for the derivative. No separate modulus for mixed derivatives is needed. |
| G4 | VALID | None. By-product: $\Psi_2(K)=-\frac16\Phi_0(K)^3\,k(y(\theta))$ for every $C^2_+$ symmetric body. |
| G5 | VALID | None. Explicit $C_*=r_{\max}R^7/(2r_{\min}^2r^8c_1^2)$, $c_1=\sin(2\gamma_0)/(2\gamma_0)$, $\gamma_0=\arccos(r/R)$. |
| G6 | VALID | None. Proof: G1 + G2(b) + G3 + G5 applied to $A_nK_n$, then the limit, then G4 at $K_0$ gives $k\equiv c^{-2}$, then the Ermakov–Pinney ODE gives an ellipse. $C^2$ convergence is used to get the uniform class and the common modulus. |

## 1. Conventions and elementary facts

A *convex body* is a compact convex $K\subset\mathbb R^2$ with nonempty interior; $|\cdot|$ is area. $K$ is origin-symmetric
($K=-K$) throughout unless said otherwise. $e(\theta)=(\cos\theta,\sin\theta)$, $e'(\theta)=e(\theta+\frac\pi2)=R_{\pi/2}e(\theta)$,
$\det(v,w)=v_1w_2-v_2w_1=\langle R_{\pi/2}v,w\rangle$. For fixed $\theta$ write $x=ue(\theta)+we'(\theta)$.

**(P1) Chords (Brunn).** For $u\in[-h(\theta+\pi),h(\theta)]$, $K\cap\{\langle x,e(\theta)\rangle=u\}=\{ue+we':a_\theta(u)\le w\le b_\theta(u)\}$
with $b_\theta=\max\{w\}$ concave and $a_\theta=\min\{w\}$ convex (convexity of $K$), so $\ell(\theta,\cdot)=b_\theta-a_\theta$ is concave and
$\ge0$. If $\ell(\theta,u_0)=0$ at an interior $u_0$, concavity forces $\ell(\theta,\cdot)\equiv0$, impossible ($|K|>0$); so $\ell>0$ on
the open interval. For symmetric $K$: $h(\theta+\pi)=h(\theta)$; the section at level $-u$ is minus the section at level $u$, so
$a_\theta(u)=-b_\theta(-u)$ and $\ell(\theta,-u)=\ell(\theta,u)$; an even concave function is maximal at $0$, so
$\ell(\theta,u)\le\ell(\theta,0)=2\rho(\theta+\frac\pi2)$ for $|u|\le h(\theta)$.

**(P2) Levels.** $A(\theta,t)=\int_t^{h(\theta)}\ell(\theta,u)\,du$ (Cavalieri) is continuous and strictly decreasing on
$[-h(\theta+\pi),h(\theta)]$, from $|K|$ to $0$. Hence for $0<\delta<|K|$ there is a unique $t_\delta(\theta)$ with
$A(\theta,t_\delta(\theta))=\delta$, and the closed half-plane with outer normal $e(\theta)$ whose complement cuts off area $\delta$ is
$W^-_\theta:=\{\langle x,e(\theta)\rangle\le t_\delta(\theta)\}$. For symmetric $K$, $A(\theta,0)=|K|/2$, so $0<\delta<|K|/2$ gives
$0<t_\delta(\theta)<h(\theta)$. $K_\delta=\bigcap_\theta W^-_\theta$ is closed and convex, and $h_{K_\delta}\le t_\delta$ trivially.

**(P3) $\Phi_\lambda$ via caps.** For symmetric $K$ and $\lambda\in(0,1)$, substituting $u=\lambda v$,
$$\Phi_\lambda(K)(\theta)=\frac1{2\lambda}\int_0^{\lambda h(\theta)}\ell(\theta,u)\,du=\frac{|K|/2-A(\theta,\lambda h(\theta))}{2\lambda}.\tag{1.1}$$

## 2. G1 — VALID (proof)

**Lemma 2.1 (reflected cap).** Let $K$ be symmetric, $\theta$ fixed, $0<t<h=h(\theta)$, $m=te+\mu e'$ the midpoint of the chord
$K\cap\{\langle x,e\rangle=t\}$ (so $\mu=\frac{a(t)+b(t)}2$, $a=a_\theta$, $b=b_\theta$), and $Q=K\cap\{\langle x,e\rangle\ge t\}$. Then
$\sigma_m(Q)\subset K\cap\{\langle x,e\rangle\le t\}$, where $\sigma_m(x)=2m-x$.

*Proof.* $\sigma_m(u,w)=(2t-u,2\mu-w)$. A point of $Q$ has $u=t+s$, $0\le s\le h-t$, $a(t+s)\le w\le b(t+s)$; its image has first
coordinate $t-s\in[2t-h,t]\subset(-h,t]$ and second coordinate in $[2\mu-b(t+s),\,2\mu-a(t+s)]$. We need this interval inside
$[a(t-s),b(t-s)]$. Using $a(v)=-b(-v)$:

(i) $2\mu-b(t+s)\ge a(t-s)\iff b(s-t)-b(-t)\ge b(t+s)-b(t)$;
(ii) $2\mu-a(t+s)\le b(t-s)\iff b(-t)-b(-t-s)\ge b(t)-b(t-s)$.

All points lie in $[-h,h]$ ($-t-s\ge-h$, $s-t\le h-2t$, $t+s\le h$). For a concave $b$ the increment over an interval of fixed length
$s$ is non-increasing when the interval is moved to the right; in (i) and (ii) the right-hand interval is the left-hand one shifted by
$2t>0$. $\square$

**Lemma 2.2 (lines through the midpoint).** In the setting of Lemma 2.1, every line $L\ni m$ has $|K\cap H_j|\ge|Q|$ for both closed
half-planes $H_1,H_2$ of $L$.

*Proof.* $\sigma_m$ fixes $L$ and swaps $H_1,H_2$. By Lemma 2.1, $\sigma_m(Q\cap H_2)\subset K\cap H_1\cap\{\langle x,e\rangle\le t\}$, which
meets $Q\cap H_1\subset\{\langle x,e\rangle\ge t\}$ in a null set. Hence $|K\cap H_1|\ge|Q\cap H_1|+|Q\cap H_2|=|Q|$ (the two pieces of
$Q$ overlap only on $L$). Symmetrically for $H_2$. $\square$

**Proposition 2.3 (convex floating body = Dupin, symmetric planar case).** Let $K$ be symmetric and $0<\delta<|K|/2$. For every
$\theta$ the midpoint $m_\delta(\theta)$ of the chord $K\cap\{\langle x,e(\theta)\rangle=t_\delta(\theta)\}$ lies in $K_\delta$; hence
$h_{K_\delta}=t_\delta$.

*Proof.* Apply Lemma 2.2 with $t=t_\delta(\theta)\in(0,h(\theta))$ and $|Q|=\delta$. For any $\varphi$, the line through $m=m_\delta(\theta)$
with normal $e(\varphi)$ is $\{\langle x,e(\varphi)\rangle=s\}$, $s=\langle m,e(\varphi)\rangle\in[-h(\varphi+\pi),h(\varphi)]$ (as $m\in K$), and
Lemma 2.2 gives $A(\varphi,s)\ge\delta=A(\varphi,t_\delta(\varphi))$; by strict monotonicity (P2), $s\le t_\delta(\varphi)$. So
$m\in\bigcap_\varphi W^-_\varphi=K_\delta$, and $\langle m,e(\theta)\rangle=t_\delta(\theta)$ gives $h_{K_\delta}(\theta)\ge t_\delta(\theta)$. With
(P2), equality. $\square$

**Theorem G1.** Let $K$ be symmetric, $D\in(0,\frac12)$, $\lambda>0$, $\delta=D|K|$. Then $K^D=\lambda K$ iff $\lambda<1$ and
$A(\theta,\lambda h(\theta))=D|K|$ for all $\theta$; equivalently (for $\lambda\in(0,1)$) $\Phi_\lambda(K)\equiv(\frac12-D)|K|/(2\lambda)$.

*Proof.* ($\Rightarrow$) By Proposition 2.3, $\lambda h=h_{\lambda K}=h_{K^D}=t_\delta$. Thus $A(\theta,\lambda h(\theta))=\delta$ for all
$\theta$, and $\lambda h(\theta)=t_\delta(\theta)<h(\theta)$ gives $\lambda<1$. ($\Leftarrow$) $0<\lambda h(\theta)<h(\theta)$ and uniqueness of
the level give $t_\delta=\lambda h$, so $K^D=\bigcap_\theta\{\langle x,e(\theta)\rangle\le\lambda h(\theta)\}=\lambda K$. The last equivalence is
(1.1). $\square$

**Proposition 2.4 (the parenthetical).** Let $K$ be symmetric and strictly convex (so $x(\theta)$, the unique point of $K$ with
$\langle x,e(\theta)\rangle=h(\theta)$, is defined), and $\lambda\in(0,1)$. Then the following are equivalent: (a) $A(\theta,\lambda h(\theta))$ is
independent of $\theta$ (then, with $D:=A(\theta,\lambda h(\theta))/|K|\in(0,\frac12)$, $K^D=\lambda K$ by G1); (b) for every $\theta$ the chord
$K\cap\{\langle x,e(\theta)\rangle=\lambda h(\theta)\}$ has midpoint $\lambda x(\theta)$.

*Proof.* (a)$\Rightarrow$(b): $K^D=\lambda K$, so by G1 and Proposition 2.3 the midpoint of the chord at level $t_\delta(\theta)=\lambda h(\theta)$
lies in $\lambda K$ and on the support line $\{\langle x,e(\theta)\rangle=\lambda h(\theta)\}$ of $\lambda K$, whose intersection with $\lambda K$ is
$\{\lambda x(\theta)\}$. (b)$\Rightarrow$(a): put $g(\theta)=A(\theta,\lambda h(\theta))$, fix $\theta_0$, $m_0=\lambda x(\theta_0)\in\operatorname{int}K$, and let
$R_0$ be the (continuous) radial function of $K-m_0$. The cap cut by the line through $m_0$ with normal $e(\theta)$ has area
$C(\theta)=\frac12\int_{\theta-\pi/2}^{\theta+\pi/2}R_0(\alpha)^2d\alpha$, so $C\in C^1$ with $C'(\theta_0)=\frac12(R_0(\theta_0+\frac\pi2)^2-R_0(\theta_0-\frac\pi2)^2)=0$,
because $m_0$ is the midpoint of the chord in direction $e'(\theta_0)$ through it. Let $s(\theta)=\langle m_0,e(\theta)\rangle$. Since
$\langle x(\theta),e(\theta_0)\rangle\le h(\theta_0)=\langle x(\theta_0),e(\theta_0)\rangle$,
$$0\le h(\theta)-\langle x(\theta_0),e(\theta)\rangle=\langle x(\theta)-x(\theta_0),e(\theta)-e(\theta_0)\rangle+\langle x(\theta)-x(\theta_0),e(\theta_0)\rangle\le|x(\theta)-x(\theta_0)|\,|\theta-\theta_0|,$$
and $x(\theta)\to x(\theta_0)$ (unique maximizer, compactness). So $0\le\lambda h(\theta)-s(\theta)=o(|\theta-\theta_0|)$ and
$0\le C(\theta)-g(\theta)=\int_{s(\theta)}^{\lambda h(\theta)}\ell(\theta,u)du\le\operatorname{diam}(K)\,o(|\theta-\theta_0|)$. As $C(\theta_0)=g(\theta_0)$, $g'(\theta_0)=0$.
Hence $g$ is constant. $\square$

*Remarks on G1.* (1) Only strict convexity is used in Proposition 2.4 ($C^1$ is not needed). (2) The parenthetical must be read as in
Proposition 2.4 (with $\lambda\in(0,1)$ and $D$ *defined* by $D=A(\theta,\lambda h(\theta))/|K|$): the midpoint condition does not involve
$D$; e.g. for the disc it holds for every $\lambda\in(0,1)$, while $B^D=\lambda B$ only for one $D=D(\lambda)$. For $\lambda=1$ the
"chord" degenerates to $\{x(\theta)\}$ and (b) holds trivially. These are wording points only.

## 3. G2 — VALID (proof; (a) holds with a better constant and without the restriction on $\lambda$)

**Lemma 3.1.** For every symmetric convex body $K$, $\lambda\in(0,1)$ and $\theta$:
$0\le\Phi_0(K)(\theta)-\Phi_\lambda(K)(\theta)\le\frac\lambda2\Phi_0(K)(\theta)$.

*Proof.* $\Phi_0-\Phi_\lambda=\frac12\int_0^{h}[\ell(\theta,0)-\ell(\theta,\lambda v)]dv$, $h=h(\theta)$. By (P1), $\ell(\theta,\lambda v)\le\ell(\theta,0)$.
By concavity on $[0,h]$ and $\ell(\theta,h)\ge0$: $\ell(\theta,u)\ge(1-\frac uh)\ell(\theta,0)$, so $\ell(\theta,0)-\ell(\theta,\lambda v)\le\frac{\lambda v}h\ell(\theta,0)$
and $\Phi_0-\Phi_\lambda\le\frac12\cdot\frac{\lambda h}2\ell(\theta,0)=\frac\lambda2\cdot\frac12h\ell(\theta,0)=\frac\lambda2\Phi_0$. $\square$

**G2(a).** If $rB\subset K\subset RB$ then $\Phi_0=h\,\rho(\cdot+\frac\pi2)\le R^2$, so for **every** $\lambda\in(0,1)$
$$\|\Phi_\lambda(K)-\Phi_0(K)\|_\infty\le\tfrac{\lambda}{2}R^2\le\frac{R^3\lambda}{r}.$$
The claimed bound follows (with room to spare); the hypothesis $\lambda\le r/(2R)$ is not needed for (a). [It is the natural range for
G3, where it keeps the chord levels $|u|\le\lambda R\le r/2$.]

**G2(b) (with arbitrary uniform bounds).** Let $K_n$ be symmetric with $rB\subset K_n\subset RB$ (e.g. $r=1,R=\sqrt2$, which is no loss
of generality by John's theorem and $(AK)^D=A(K^D)$ for $A\in GL(2)$), and $K_n^{D_n}=\lambda_nK_n$, $D_n\in(0,\frac12)$. By G1,
$\lambda_n\in(0,1)$ and $\Phi_{\lambda_n}(K_n)\equiv c_n:=(\frac12-D_n)|K_n|/(2\lambda_n)$. By Lemma 3.1, $(1-\frac{\lambda_n}2)\Phi_0(K_n)\le c_n\le\Phi_0(K_n)$
pointwise, and $r^2\le\Phi_0(K_n)\le R^2$; hence $c_n\in[r^2/2,R^2]$ and, as $\pi r^2\le|K_n|\le\pi R^2$,
$$\frac{r^2}{\pi R^2}\,\lambda_n\ \le\ \tfrac12-D_n=\frac{2\lambda_nc_n}{|K_n|}\ \le\ \frac{2R^2}{\pi r^2}\,\lambda_n .$$
So $D_n\to\frac12\iff\lambda_n\to0$. If $\lambda_n\to0$ and $K_{n_j}\to K_\infty$ in the Hausdorff metric, then $K_\infty$ is symmetric with
$rB\subset K_\infty\subset RB$; $h_{K_{n_j}}\to h_{K_\infty}$ uniformly, and $\rho_{K_{n_j}}\to\rho_{K_\infty}$ uniformly (if $d_H\le\varepsilon$ and both bodies
contain $rB$, each lies in $(1+\varepsilon/r)$ times the other). So $\Phi_0(K_{n_j})\to\Phi_0(K_\infty)$ uniformly, while
$\|\Phi_0(K_{n_j})-c_{n_j}\|_\infty\le\lambda_{n_j}R^2/2\to0$. Hence $c_{n_j}$ converges (to $\Phi_0(K_\infty)(0)$) and $\Phi_0(K_\infty)$ is constant:
$K_\infty$ is a Radon body. $\square$

## 4. The class $\mathcal K(r,R,r_{\min},r_{\max})$ and the chord-endpoint functions

**Definition.** $\mathcal K=\mathcal K(r,R,r_{\min},r_{\max})$ ($0<r\le R$, $0<r_{\min}\le r_{\max}$) is the set of symmetric convex bodies whose
support function $h$ is $C^2$ with $r\le h\le R$ and $r_{\min}\le h+h''\le r_{\max}$ (for symmetric $K$, $rB\subset K\subset RB\iff r\le h\le R$).
This is exactly "$C^2_+$ symmetric with the uniform bounds". Write $\mathsf r=h+h''$ (radius of curvature).

**(F1) Boundary.** $x(\beta)=h(\beta)e(\beta)+h'(\beta)e'(\beta)$ is $C^1$ with $x'=\mathsf r\,e'(\beta)\neq0$; $x(\beta)$ is the unique point of $K$ on its
support line with normal $e(\beta)$ (the support set is $\{\nabla h(e(\beta))\}$ for the $1$-homogeneous extension, which is
differentiable). Every $p\in\partial K$ equals $x(\beta)$ for exactly one $\beta$ mod $2\pi$: some $\beta$ in the normal cone of $p$ gives
$p=x(\beta)$; two distinct ones would give $x\equiv p$ on an arc of normals, contradicting $x'\neq0$. So $e(\beta)$ is the unique outer
normal at $x(\beta)$ and the curvature there is $d\beta/ds=1/\mathsf r(\beta)$. Also $|x|^2=h^2+h'^2\le R^2$, so $|h'|\le R$, and $|x|\ge r$.
By symmetry $x(\beta+\pi)=-x(\beta)$.

**(F2) Polar angle.** Since $\langle x(\beta),e(\beta)\rangle=h(\beta)>0$, $\phi(\beta):=\beta+\arctan(h'(\beta)/h(\beta))$ is a continuous determination of
$\arg x(\beta)$, with $|\phi(\beta)-\beta|\le\gamma_0:=\arccos(r/R)<\frac\pi2$ (as $\cos(\phi-\beta)=h/|x|\ge r/R$). It is $C^1$ with
$\phi'=\det(x,x')/|x|^2=\mathsf r h/|x|^2\in[r_{\min}r/R^2,\ r_{\max}R/r^2]$, $\phi(\beta+\pi)=\phi(\beta)+\pi$; so $\phi$ is an increasing
$C^1$-diffeomorphism of $\mathbb R$ and $\rho(\phi(\beta))=|x(\beta)|$.

**(F3) The map $\psi$.** $\psi(\theta):=\phi^{-1}(\theta+\frac\pi2)$ is the normal angle at $y(\theta)=\rho(\theta+\frac\pi2)e'(\theta)$, i.e.
$y(\theta)=x(\psi(\theta))$. It is $C^1$, $\psi'(\theta)=|y(\theta)|^2/(\mathsf r(\psi(\theta))h(\psi(\theta)))$, $|\psi(\theta)-\theta-\frac\pi2|\le\gamma_0$, and
$\psi(\theta+\pi)=\psi(\theta)+\pi$. We use the real lift $\psi:\mathbb R\to\mathbb R$; then $\psi^2(\theta)=\psi(\psi(\theta))\in[\theta+\pi-2\gamma_0,\theta+\pi+2\gamma_0]$.

**Lemma 4.1 (chord-endpoint function).** Let $K\in\mathcal K$, $\Omega=\{(\theta,u):|u|<h(\theta)\}$.
1. For $(\theta,u)\in\Omega$ there is a unique $\beta_+=\beta_+(\theta,u)\in(\theta,\theta+\pi)$ with $\langle x(\beta_+),e(\theta)\rangle=u$, and $x(\beta_+)$ is the
endpoint of the chord $K\cap\{\langle x,e(\theta)\rangle=u\}$ with the larger $e'(\theta)$-coordinate $b(\theta,u):=\langle x(\beta_+),e'(\theta)\rangle$.
2. $\beta_+,b\in C^1(\Omega)$, $\ \partial_u b=-\cot(\beta_+-\theta)$, $\ \partial_\theta b=-u-b\,\partial_ub$; hence $\partial_ub,\partial_\theta b\in C^1(\Omega)$ and
$$\partial_u^2b=-\frac1{\mathsf r(\beta_+)\sin^3(\beta_+-\theta)},\qquad \partial_u\partial_\theta b=-1-(\partial_ub)^2-b\,\partial_u^2b .$$
3. The other endpoint has $e'$-coordinate $-b(\theta,-u)$; so $\ell(\theta,u)=b(\theta,u)+b(\theta,-u)$, $\rho(\theta+\frac\pi2)=b(\theta,0)$,
$\psi(\theta)=\beta_+(\theta,0)$, and, with the notation of the claims, $\kappa_y(\theta)=1/\mathsf r(\psi(\theta))$,
$a(\theta)=\langle e(\psi(\theta)),e'(\theta)\rangle=\sin(\psi(\theta)-\theta)$, so $\partial_u^2b(\theta,0)=-\kappa_y(\theta)/a(\theta)^3$.
4. If $|u|\le r/2$: $\sin(\beta_+-\theta)\ge r/(2R)$, $0<b\le R$, $|\partial_ub|\le M_1:=2R/r$, $|\partial_u^2b|\le M_2:=8R^3/(r_{\min}r^3)$.

*Proof.* $G(\theta,\beta):=\langle x(\beta),e(\theta)\rangle$ is $C^1$, $\partial_\beta G=\mathsf r(\beta)\langle e'(\beta),e(\theta)\rangle=-\mathsf r(\beta)\sin(\beta-\theta)$,
$\partial_\theta G=\langle x(\beta),e'(\theta)\rangle$. On $[\theta,\theta+\pi]$, $G(\theta,\cdot)$ decreases strictly from $h(\theta)$ to $-h(\theta+\pi)=-h(\theta)$, and on
$[\theta-\pi,\theta]$ it increases strictly; so the line meets $\partial K=\{x(\beta)\}$ in exactly two points $x(\beta_\pm)$,
$\beta_-\in(\theta-\pi,\theta)$. At the endpoint $P$ with larger $e'$-coordinate, $P-se'\in K$ for small $s>0$, so the outer normal $n$ has
$\langle n,e'\rangle\ge0$, and $\ne0$ since the line is not a support line; as $\langle e(\beta_-),e'(\theta)\rangle=\sin(\beta_--\theta)<0$, $P=x(\beta_+)$.
The implicit function theorem gives $\beta_+\in C^1$, $\partial_u\beta_+=-1/(\mathsf r\sin(\beta_+-\theta))$, $\partial_\theta\beta_+=b/(\mathsf r\sin(\beta_+-\theta))$.
Then $\partial_ub=\mathsf r\cos(\beta_+-\theta)\partial_u\beta_+=-\cot(\beta_+-\theta)$ and
$\partial_\theta b=\mathsf r\cos(\beta_+-\theta)\partial_\theta\beta_+-\langle x(\beta_+),e(\theta)\rangle=b\cot(\beta_+-\theta)-u$. Differentiating
$-\cot(\beta_+-\theta)$ in $u$ gives $\partial_u^2b$, and $\partial_u$ of $-u-b\partial_ub$ gives the mixed derivative. (3) is symmetry
(the section at $-u$ is minus the section at $u$) and the definitions. (4): $rB\subset K$ gives $b\ge\sqrt{r^2-u^2}>0$, and $b\le|x|\le R$;
from $r\le h(\beta_+)=\langle x(\beta_+),e(\beta_+)\rangle=u\cos(\beta_+-\theta)+b\sin(\beta_+-\theta)$ we get $b\sin(\beta_+-\theta)\ge r-|u|\ge r/2$, so
$\sin(\beta_+-\theta)\ge r/(2R)$, $|\cot|\le1/\sin$, and $|\partial_u^2b|\le(2R/r)^3/r_{\min}$. $\square$

## 5. G3 — VALID (proof, with the hypotheses made precise)

**Precise reading of the hypothesis.** $\mathcal G\subset\mathcal K(r,R,r_{\min},r_{\max})$, and $\omega:[0,r]\to[0,\infty)$ is non-decreasing with
$\omega(s)\to0$ as $s\to0$, such that $|\partial_u^2b(\theta,u)-\partial_u^2b(\theta,u')|\le\omega(|u-u'|)$ for all $K\in\mathcal G$, all $\theta$, and all
$|u|,|u'|\le r/2$ ($b$ = right chord-endpoint function of $K$; the left one is $-b(\theta,-u)$, so it has the same modulus).

**Theorem G3.** For $K\in\mathcal G$, $0<\lambda\le r/(2R)$ and all $\theta$:
$$\text{(i)}\ \ \bigl|\Phi_\lambda(K)(\theta)-\Phi_0(K)(\theta)-\lambda^2\Psi_2(K)(\theta)\bigr|\le\tfrac{R^3}{6}\,\lambda^2\omega(R\lambda);$$
$$\text{(ii)}\ \ \Phi_\lambda(K),\Phi_0(K)\in C^1,\qquad\bigl|(\Phi_\lambda(K)-\Phi_0(K))'(\theta)\bigr|\le\tfrac{M_2R^3(1+M_1)}{2}\,\lambda^2+\tfrac{R^3}2\,\lambda\,\omega(R\lambda).$$

*Proof.* For $v\in[0,h(\theta)]$, $|\lambda v|\le\lambda R\le r/2$, so Lemma 4.1(4) applies on the whole range. Let
$\mathcal D(\theta)=\Phi_\lambda-\Phi_0=\frac12\int_0^{h(\theta)}[\ell(\theta,\lambda v)-\ell(\theta,0)]dv$.

(i) $\ell(\theta,\cdot)=b(\theta,\cdot)+b(\theta,-\cdot)$ is $C^2$ on $[-r/2,r/2]$ and even, so $\partial_u\ell(\theta,0)=0$ and for $0\le s\le r/2$
$$\ell(\theta,s)-\ell(\theta,0)-\tfrac{s^2}2\partial_u^2\ell(\theta,0)=\int_0^s(s-\sigma)[\partial_u^2\ell(\theta,\sigma)-\partial_u^2\ell(\theta,0)]d\sigma,$$
and $|\partial_u^2\ell(\theta,\sigma)-\partial_u^2\ell(\theta,0)|\le|b_{uu}(\theta,\sigma)-b_{uu}(\theta,0)|+|b_{uu}(\theta,-\sigma)-b_{uu}(\theta,0)|\le2\omega(\sigma)\le2\omega(s)$;
so the remainder is at most $s^2\omega(s)$. With $s=\lambda v$ and $\partial_u^2\ell(\theta,0)=2b_{uu}(\theta,0)=-2\kappa_y/a^3$ (Lemma 4.1(3)):
$$\Bigl|\mathcal D(\theta)-\frac{\lambda^2h^3}{12}\Bigl(-\frac{2\kappa_y}{a^3}\Bigr)\Bigr|\le\frac12\int_0^h\lambda^2v^2\omega(\lambda v)dv\le\frac{\lambda^2h^3\omega(\lambda h)}6\le\frac{R^3}6\lambda^2\omega(R\lambda),$$
and $\frac{\lambda^2h^3}{12}\cdot(-\frac{2\kappa_y}{a^3})=-\frac{\lambda^2h^3\kappa_y}{6a^3}=\lambda^2\Psi_2(K)(\theta)$.

(ii) $\Phi_0=h\,b(\cdot,0)$ is $C^1$. The integrand $\ell(\theta,\lambda v)$ has the continuous partial derivative $(\partial_\theta\ell)(\theta,\lambda v)$ and $h\in C^1$,
so (Leibniz)
$$\mathcal D'(\theta)=\tfrac12h'(\theta)[\ell(\theta,\lambda h)-\ell(\theta,0)]+\tfrac12\int_0^{h}[(\partial_\theta\ell)(\theta,\lambda v)-(\partial_\theta\ell)(\theta,0)]dv .$$
First term: $|h'|\le R$ and $|\ell(\theta,s)-\ell(\theta,0)|\le\frac{s^2}2\sup|\partial_u^2\ell|\le M_2s^2\le M_2R^2\lambda^2$; total $\le\frac12M_2R^3\lambda^2$.
Second term: by Lemma 4.1(2), $\partial_\theta\ell(\theta,u)=(\partial_\theta b)(\theta,u)+(\partial_\theta b)(\theta,-u)=-[g(u)+g(-u)]$ with $g:=b\,\partial_ub$ (the $\mp u$ cancel).
$g\in C^1$, $g'=(\partial_ub)^2+b\,\partial_u^2b$, and $g(s)+g(-s)-2g(0)=\int_0^s[g'(\sigma)-g'(-\sigma)]d\sigma$, where
$$|g'(\sigma)-g'(-\sigma)|\le|b_u(\sigma)-b_u(-\sigma)|\,|b_u(\sigma)+b_u(-\sigma)|+|b(\sigma)-b(-\sigma)|\,|b_{uu}(\sigma)|+|b(-\sigma)|\,|b_{uu}(\sigma)-b_{uu}(-\sigma)|$$
$$\le 2M_2\sigma\cdot2M_1+2M_1\sigma\cdot M_2+R\cdot2\omega(\sigma)=6M_1M_2\sigma+2R\,\omega(\sigma).$$
Hence $|\partial_\theta\ell(\theta,s)-\partial_\theta\ell(\theta,0)|\le3M_1M_2s^2+2Rs\,\omega(s)$, and the second term is
$\le\frac12\int_0^h[3M_1M_2\lambda^2v^2+2R\lambda v\,\omega(\lambda v)]dv\le\frac12M_1M_2R^3\lambda^2+\frac12R^3\lambda\,\omega(R\lambda)$. $\square$

*Remarks on G3.* (1) The $O$-constants depend only on $(r,R,r_{\min},r_{\max})$; the result needs $\lambda\le r/(2R)$ (any fixed fraction
of $r/R$ would do) so that all chord levels stay in the region $|u|\le r/2$ where the endpoint functions are uniformly controlled.
(2) No modulus for $\partial_u\partial_\theta b$ needs to be assumed: it follows from the identity $\partial_\theta b=-u-b\,\partial_ub$. (3) A useful
by-product (used below): for every $K\in\mathcal K$, $\Psi_2(K)(\theta)=-\frac16\Phi_0(K)(\theta)^3\,k(y(\theta))$ (Proposition 6.2).

## 6. G4 — VALID (proof)

**Lemma 6.1 (centro-affine curvature in polar form).** If an arc of $\partial K$ is $p(\varphi)=\rho(\varphi)e(\varphi)$ with $\rho>0$ of class $C^2$ (traversed
counterclockwise), then $\kappa=\frac{\rho^2+2\rho'^2-\rho\rho''}{(\rho^2+\rho'^2)^{3/2}}$, the distance from $0$ to the tangent is
$\langle p,n\rangle=\frac{|\det(p,p')|}{|p'|}=\frac{\rho^2}{(\rho^2+\rho'^2)^{1/2}}$, hence $k=\kappa/\langle p,n\rangle^3=\frac{\rho^2+2\rho'^2-\rho\rho''}{\rho^6}$. Also, at
$x(\beta)$: $k(x(\beta))=\frac{1}{\mathsf r(\beta)h(\beta)^3}$ ($\kappa=1/\mathsf r$, $\langle x(\beta),e(\beta)\rangle=h(\beta)$). (Standard formulas.)

**Proposition 6.2 (general identity).** For every $K\in\mathcal K$ and $\theta$, with $F=\Phi_0(K)$:
$\Psi_2(K)(\theta)=-\frac16F(\theta)^3k(y(\theta))=-\dfrac{F(\theta)^3}{6\,\mathsf r(\psi(\theta))\,h(\psi(\theta))^3}$.

*Proof.* $y(\theta)=x(\psi(\theta))$ has outer normal $e(\psi(\theta))$ and $\langle y(\theta),e(\psi(\theta))\rangle=\rho(\theta+\frac\pi2)\langle e'(\theta),e(\psi(\theta))\rangle=\rho(\theta+\frac\pi2)a(\theta)$.
So $k(y(\theta))=\kappa_y(\theta)/(\rho(\theta+\frac\pi2)a(\theta))^3$ and $-\frac{h^3\kappa_y}{6a^3}=-\frac16(h(\theta)\rho(\theta+\frac\pi2))^3k(y(\theta))$. The second form is
Lemma 6.1 at $\beta=\psi(\theta)$. $\square$

**Theorem G4.** Let $K\in\mathcal K$ (i.e. $C^2_+$, symmetric) with $\Phi_0(K)\equiv c$. Then for every $\theta$:
(a) the counterclockwise tangent at $y(\theta)$ points in the direction of $-x(\theta)$; hence $e(\psi(\theta))=R_{\pi/2}x(\theta)/|x(\theta)|$,
$x(\theta)^*=y(\theta)$, $y(\theta)^*=-x(\theta)$, and $p^{**}=-p$ for every $p\in\partial K$;
(b) $k(x(\theta))\,k(y(\theta))=c^{-4}$, i.e. $k(p)k(p^*)=c^{-4}$ for every $p\in\partial K$;
(c) $\Psi_2(K)(\theta)=-\frac{c^3}6k(y(\theta))$ and $\Psi_2(K)(\psi(\theta))=-\frac{c^3}6k(x(\theta))$.

*Proof.* $\Phi_0\equiv c$ means $\rho(\varphi)=c/H(\varphi)$ with $H(\varphi):=h(\varphi-\frac\pi2)\in C^2$, so $\partial K$ is the $C^2$ curve
$p(\varphi)=\frac{c}{H(\varphi)}e(\varphi)$, and $y(\theta)=p(\theta+\frac\pi2)$.
(a) $p'=-\frac{cH'}{H^2}e(\varphi)+\frac cHe'(\varphi)$. At $\varphi=\theta+\frac\pi2$: $e(\varphi)=e'(\theta)$, $e'(\varphi)=-e(\theta)$, $H=h(\theta)$, $H'=h'(\theta)$, so
$p'=-\frac{c}{h(\theta)^2}\bigl(h(\theta)e(\theta)+h'(\theta)e'(\theta)\bigr)=-\frac{c}{h(\theta)^2}x(\theta)$. Increasing $\varphi$ is the counterclockwise orientation, so the ccw tangent at
$y(\theta)$ is $-x(\theta)/|x(\theta)|$; the outer normal is this rotated by $-\frac\pi2$, i.e. $R_{\pi/2}x(\theta)/|x(\theta)|$. The boundary point in direction
$-x(\theta)$ is $-x(\theta)$ (symmetry), so $y(\theta)^*=-x(\theta)$. The ccw tangent at $x(\theta)$ is $x'(\theta)/|x'(\theta)|=e'(\theta)$, so $x(\theta)^*=y(\theta)$.
By (F1) every $p\in\partial K$ is some $x(\theta)$, so $p^{**}=-p$.
(b) With $\rho=c/H$: $\rho'=-cH'/H^2$, $\rho''=-cH''/H^2+2cH'^2/H^3$, hence $\rho^2+2\rho'^2-\rho\rho''=c^2(H+H'')/H^3$ and, by Lemma 6.1,
$k(p(\varphi))=(H+H'')H^3/c^4$. At $\varphi=\theta+\frac\pi2$: $k(y(\theta))=\mathsf r(\theta)h(\theta)^3/c^4=1/(c^4k(x(\theta)))$.
(c) The first identity is Proposition 6.2 with $F\equiv c$. Applying it at $\psi(\theta)$: $y(\psi(\theta))=x(\psi(\theta))^*=y(\theta)^*=-x(\theta)$ by (a), and
$k(-x)=k(x)$ by symmetry. $\square$

(Consistency: for the disc of radius $s$, $c=s^2$, $k\equiv s^{-4}$, $\Psi_2\equiv-s^2/6$, and directly $\Phi_\lambda(sB)=s^2\int_0^1\sqrt{1-\lambda^2v^2}dv=s^2(1-\lambda^2/6+\dots)$.)

## 7. G5 — VALID (proof, explicit $C_*$)

**Theorem G5.** Let $K\in\mathcal K(r,R,r_{\min},r_{\max})$ and $F=\Phi_0(K)$. Then for all $\theta$,
$$0\le F(\theta)-F(\psi(\theta))\le C_*F'(\theta)^2,\qquad C_*=\frac{r_{\max}R^7}{2\,r_{\min}^2\,r^8\,c_1^2},\quad c_1=\frac{\sin2\gamma_0}{2\gamma_0}\ (c_1:=1\text{ if }\gamma_0=0),\ \gamma_0=\arccos\frac rR .$$

*Proof.* **Step 1 (a determinant formula).** $F(\theta)=h(\theta)\rho(\theta+\frac\pi2)=\det(x(\theta),y(\theta))$, since
$\det(he+h'e',\rho e')=h\rho$. For any $w\in K$, $\det(y(\theta),w)=\langle R_{\pi/2}y(\theta),w\rangle=\rho(\theta+\frac\pi2)\langle e(\theta+\pi),w\rangle\le\rho(\theta+\frac\pi2)h(\theta+\pi)=F(\theta)$,
with equality at $w=x(\theta+\pi)=-x(\theta)$. Since $x(\psi(\theta))=y(\theta)$ and $y(\psi(\theta))=x(\psi^2(\theta))$,
$$F(\theta)-F(\psi(\theta))=\det(y(\theta),-x(\theta))-\det(y(\theta),x(\psi^2(\theta)))=\rho(\theta+\tfrac\pi2)\,\bigl[h(\gamma)-\langle x(\beta),e(\gamma)\rangle\bigr],\quad \gamma=\theta+\pi,\ \beta=\psi^2(\theta).$$
This is $\ge0$ (support function), which is the left inequality.

**Step 2 (quadratic upper bound in the angle).** For fixed $\beta$, $g(\gamma):=h(\gamma)-h(\beta)\cos(\gamma-\beta)-h'(\beta)\sin(\gamma-\beta)=h(\gamma)-\langle x(\beta),e(\gamma)\rangle$
satisfies $g+g''=\mathsf r$, $g(\beta)=g'(\beta)=0$, so $g(\gamma)=\int_\beta^\gamma\sin(\gamma-s)\mathsf r(s)ds\le r_{\max}(1-\cos(\gamma-\beta))\le\frac{r_{\max}}2(\gamma-\beta)^2$
for $|\gamma-\beta|\le\pi$. By (F3), $|\gamma-\beta|=|\theta+\pi-\psi^2(\theta)|\le2\gamma_0<\pi$. Hence $F(\theta)-F(\psi(\theta))\le\frac{Rr_{\max}}2(\gamma-\beta)^2$.

**Step 3 (the angle is controlled by $F'$).** Let $\Delta:=\psi(\theta)-\phi(\theta)-\frac\pi2$ (the polar angle of $y(\psi(\theta))$, namely
$\psi(\theta)+\frac\pi2$, minus that of $-x(\theta)$, namely $\phi(\theta)+\pi$). Since $\gamma=\theta+\pi=\phi^{-1}(\phi(\theta)+\pi)$ and
$\beta=\phi^{-1}(\psi(\theta)+\frac\pi2)$, (F2) gives $|\gamma-\beta|\le\sup(1/\phi')\,|\Delta|\le\frac{R^2}{r_{\min}r}|\Delta|$. Next,
$F'=\det(x',y)+\det(x,y')$, with $x'(\theta)=\mathsf r e'(\theta)\parallel y(\theta)$ and $y'=\mathsf r(\psi)\psi'e'(\psi)$; as $\det(v,e'(\psi))=\langle v,e(\psi)\rangle$
and $\mathsf r(\psi)\psi'=|y|^2/h(\psi)$ by (F3),
$$F'(\theta)=\frac{|y(\theta)|^2}{h(\psi(\theta))}\langle x(\theta),e(\psi(\theta))\rangle=-\frac{|y(\theta)|^2|x(\theta)|}{h(\psi(\theta))}\sin\Delta ,$$
because $\langle x,e(\psi)\rangle=|x|\cos(\psi-\phi(\theta))=|x|\cos(\Delta+\frac\pi2)$. So $|F'(\theta)|\ge\frac{r^3}R|\sin\Delta|$. Finally
$|\Delta|\le|\psi(\theta)-\theta-\frac\pi2|+|\phi(\theta)-\theta|\le2\gamma_0<\pi$, and by concavity of $\sin$ on $[0,\pi]$, $|\sin\Delta|\ge c_1|\Delta|$. Therefore
$|\gamma-\beta|\le\frac{R^2}{r_{\min}r}\cdot\frac{R}{r^3c_1}|F'(\theta)|$ and Step 2 gives the claim. $\square$

*Remarks on G5.* (1) Geometrically, with $J(p)=p^*$ (point in the direction of the ccw tangent at $p$) and $G(p)=\det(p,Jp)$,
$F(\theta)=G(x(\theta))$ and $F(\psi(\theta))=G(Jx(\theta))$; the left inequality says $G\circ J\le G$ on $\partial K$ for **every** smooth strictly
convex symmetric body, with equality iff $J^2p=-p$ iff $F'(\theta)=0$. (2) The analytic formula for $F'$ was also checked numerically
(finite differences, `code_blind/blind_checks.py`).

## 8. G6 — VALID (proof)

**Lemma 8.1 (constant centro-affine curvature).** If $K\in\mathcal K$ and $k\equiv k_0$ on $\partial K$, then $K=M^{1/2}B$ for a positive definite
symmetric $M$ (an ellipse centred at $0$).

*Proof.* By Lemma 6.1, $(h+h'')h^3=m:=1/k_0$, i.e. $h''+h=mh^{-3}$, $h\in C^2$, $h>0$. Multiplying by $2h'$: $(h'^2+h^2+mh^{-2})'=0$, so
$h'^2+h^2+mh^{-2}=E$. For $u=h^2$: $u''=2h'^2+2hh''=2h'^2+2mh^{-2}-2h^2=2E-4u$. Hence $u=\frac E2+\alpha\cos2\theta+\beta\sin2\theta=\langle Me(\theta),e(\theta)\rangle$
with $M=\begin{pmatrix}E/2+\alpha&\beta\\\beta&E/2-\alpha\end{pmatrix}$, positive definite because $u>0$ on the circle. So $h(\theta)=|M^{1/2}e(\theta)|=h_{M^{1/2}B}(\theta)$,
and a convex body is determined by its support function. $\square$

**Lemma 8.2 ($C^2$ convergence).** Let $K_n$ ($n\ge1$) and $K_0$ be symmetric convex bodies with $C^2$ support functions, $h_n\to h_0$ in $C^2$,
and $K_0$ $C^2_+$. Put $r=\frac12\min h_0$, $R=2\max h_0$, $r_{\min}=\frac12\min\mathsf r_0$, $r_{\max}=2\max\mathsf r_0$ ($\mathsf r_n=h_n+h_n''$). Then:
(a) $K_n\in\mathcal K(r,R,r_{\min},r_{\max})$ for $n\ge n_0$ (and $K_0$ too).
(b) $\{K_n\}_{n\ge n_0}$ has a common modulus $\omega$ in the sense of §5.
(c) $F_n:=\Phi_0(K_n)\to F_0$, $\psi_n\to\psi_0$, $\Psi_2(K_n)\to\Psi_2(K_0)$ and $\Psi_2(K_n)\circ\psi_n\to\Psi_2(K_0)\circ\psi_0$, all uniformly.

*Proof.* (a) Uniform convergence of $h_n$ and $\mathsf r_n$. (b) $\{\mathsf r_n\}_{n\ge n_0}$ is uniformly equicontinuous (a uniformly convergent
sequence of continuous functions on a compact set: given $\varepsilon$, take $N$ with $\|\mathsf r_n-\mathsf r_0\|<\varepsilon$ for $n\ge N$ and $\eta$ working for the
finitely many $\mathsf r_0,\mathsf r_{n_0},\dots,\mathsf r_{N-1}$; then $|\mathsf r_n(\beta)-\mathsf r_n(\beta')|<3\varepsilon$ for all $n$ if $|\beta-\beta'|<\eta$). Let
$\omega_{\mathsf r}(s)=\sup\{|\mathsf r_n(\beta)-\mathsf r_n(\beta')|:n\ge n_0,|\beta-\beta'|\le s\}$, so $\omega_{\mathsf r}(s)\to0$. By Lemma 4.1, for $|u|\le r/2$,
$\partial_u^2b_n(\theta,u)=\Xi(\mathsf r_n(\beta),\sin(\beta-\theta))$ with $\beta=\beta_{n,+}(\theta,u)$, $\Xi(\varrho,\sigma)=-1/(\varrho\sigma^3)$, and $|\partial_u\beta_{n,+}|\le L_\beta:=2R/(r_{\min}r)$.
On the rectangle $[r_{\min},r_{\max}]\times[r/(2R),1]$, $\Xi$ is Lipschitz with constant $L_\Xi:=(2R/r)^3r_{\min}^{-2}+3(2R/r)^4r_{\min}^{-1}$. Hence
$|\partial_u^2b_n(\theta,u)-\partial_u^2b_n(\theta,u')|\le\omega(|u-u'|):=L_\Xi\bigl(\omega_{\mathsf r}(L_\beta|u-u'|)+L_\beta|u-u'|\bigr)$.
(c) $\|h_n-h_0\|_\infty=d_H(K_n,K_0)\to0$, so $\rho_n\to\rho_0$ uniformly (as in §3) and $F_n=h_n\rho_n(\cdot+\frac\pi2)\to F_0$. By (F2),
$\phi_n=\mathrm{id}+\arctan(h_n'/h_n)\to\phi_0$ uniformly, and $\phi_n'\ge c_0:=r_{\min}r/R^2$; if $\beta_n=\psi_n(\theta)$, $\beta_0=\psi_0(\theta)$, then
$c_0|\beta_n-\beta_0|\le|\phi_n(\beta_n)-\phi_n(\beta_0)|=|\phi_0(\beta_0)-\phi_n(\beta_0)|\le\|\phi_n-\phi_0\|_\infty$, so $\psi_n\to\psi_0$ uniformly. By
Proposition 6.2, $\Psi_2(K_n)=-F_n^3/(6\,\mathsf r_n(\psi_n)h_n(\psi_n)^3)$; numerators and denominators converge uniformly (e.g.
$|\mathsf r_n(\psi_n)-\mathsf r_0(\psi_0)|\le\|\mathsf r_n-\mathsf r_0\|+\omega_{\mathsf r_0}(\|\psi_n-\psi_0\|)$) and denominators are $\ge6r_{\min}r^3>0$; so $\Psi_2(K_n)\to\Psi_2(K_0)$
uniformly. Finally $|\Psi_2(K_n)(\psi_n)-\Psi_2(K_0)(\psi_0)|\le\|\Psi_2(K_n)-\Psi_2(K_0)\|+|\Psi_2(K_0)(\psi_n)-\Psi_2(K_0)(\psi_0)|\to0$ uniformly, by uniform
continuity of $\Psi_2(K_0)$. $\square$

**Theorem G6.** Let $K_n$ be origin-symmetric with $K_n^{D_n}=\lambda_nK_n$, $D_n\to\frac12$, and $A_n\in GL(2)$ with $h_{A_nK_n}\to h_0$ in $C^2$, $h_0$
the support function of a $C^2_+$ body $K_0$. Then $K_0$ is an ellipse centred at $0$.

*Proof.* *Step 0.* $K_n':=A_nK_n$ is symmetric and $(K_n')^{D_n}=A_n(K_n^{D_n})=\lambda_nK_n'$, because an affine bijection maps half-planes to
half-planes and multiplies all areas by $|\det A_n|$. So we may assume $A_n=I$. Let $r,R,r_{\min},r_{\max},n_0,\omega$ be as in Lemma 8.2.

*Step 1.* By G2(b) (with the bounds $r,R$), $\lambda_n\to0$. By G1, $\Phi_{\lambda_n}(K_n)\equiv c_n$, and by Lemma 3.1 $\|F_n-c_n\|_\infty\le\lambda_nR^2/2$.
As $F_n\to F_0$ uniformly, $c_n\to c:=F_0(0)$ and $F_0\equiv c>0$: $K_0$ is a $C^2_+$ Radon body.

*Step 2.* For $n\ge n_1$ we have $n\ge n_0$ and $\lambda_n\le r/(2R)$, and G3 applies to $\{K_n\}_{n\ge n_0}$ with $\omega$. Since $\Phi_{\lambda_n}(K_n)$ is
constant, G3 gives, uniformly in $\theta$,
$$F_n(\theta)=c_n-\lambda_n^2\Psi_2(K_n)(\theta)+\epsilon_n(\theta),\quad|\epsilon_n|\le\tfrac{R^3}6\lambda_n^2\omega(R\lambda_n);\qquad
|F_n'(\theta)|\le C\lambda_n^2+\tfrac{R^3}2\lambda_n\omega(R\lambda_n)=:\lambda_n\eta_n,\ \ \eta_n\to0 .$$

*Step 3.* By G5 (uniform $C_*$), $0\le F_n(\theta)-F_n(\psi_n(\theta))\le C_*\lambda_n^2\eta_n^2$. Subtracting the expansions at $\theta$ and $\psi_n(\theta)$:
$$\lambda_n^2\bigl|\Psi_2(K_n)(\psi_n(\theta))-\Psi_2(K_n)(\theta)\bigr|\le C_*\lambda_n^2\eta_n^2+\tfrac{R^3}3\lambda_n^2\omega(R\lambda_n),$$
so $\sup_\theta|\Psi_2(K_n)\circ\psi_n-\Psi_2(K_n)|\to0$.

*Step 4.* By Lemma 8.2(c), $\Psi_2(K_0)(\psi_0(\theta))=\Psi_2(K_0)(\theta)$ for all $\theta$.

*Step 5.* By G4(c) for the Radon body $K_0$: $k(x_0(\theta))=k(y_0(\theta))=k(x_0(\theta)^*)$; by G4(b), $k(x_0(\theta))^2=c^{-4}$, so $k\equiv c^{-2}$ on
$\partial K_0$ ((F1): every boundary point is some $x_0(\theta)$). By Lemma 8.1, $K_0$ is an ellipse centred at $0$. $\square$

**Corollary.** A non-elliptic $C^2_+$ Radon body $K_0$ is not the $C^2$ limit of $A_nK_n$ for any symmetric solutions $K_n^{D_n}=\lambda_nK_n$
with $D_n\to\frac12$ and any $A_n\in GL(2)$: otherwise Theorem G6 makes it an ellipse.

*Remarks on G6.* (1) What the proof really uses is: the linearization of G5 at a Radon body forces every admissible first-order
change of $\Phi_0$ to be $\psi_0$-invariant, while the $\lambda^2$-forcing term $-\lambda^2\Psi_2$ is $\psi_0$-invariant only if $k(p)=k(p^*)$. Sanity
check at the disc: the linearization of $\Phi_0$ is $\eta\mapsto\eta(\theta)+\eta(\theta+\frac\pi2)$, which is indeed invariant under
$\psi_0(\theta)=\theta+\frac\pi2$ for $\pi$-periodic $\eta$. (2) The hypotheses are used in full: $C^2$ convergence gives the uniform class and the
common modulus of continuity (needed for the $o(\lambda^2)$ and $o(\lambda)$ errors in Step 2), and $C^2_+$ of the limit is needed for G4
and Lemma 8.1. Nothing is claimed about solutions that converge only in Hausdorff distance or in $C^1$, or to non-$C^2_+$ Radon bodies
(e.g. the affine-regular hexagon or the $\ell_p/\ell_q$ Radon curves); in particular this does **not** settle the symmetric case of the
homothety conjecture near $D=\frac12$.

## 9. Numerical evidence (not used in any proof)

`code_blind/blind_checks.py` (output `blind_checks.out`): three random origin-symmetric $C^2_+$ bodies (trigonometric support functions,
curvature radii down to $0.02$), double precision, chords by root finding, cap areas by boundary integrals.
- Lemma 2.1/Prop. 2.3: for 12 random chords, $\max_q\max_\beta(\langle 2m-q,e(\beta)\rangle-h(\beta))$ over 400 points $q$ of the cap boundary was
negative in every case (between $-2\cdot10^{-7}$ and $-6\cdot10^{-10}$). It is $\approx0$ rather than clearly negative because $\sigma_m$ swaps
the two chord endpoints, which lie on $\partial K$. The minimum cap area over 721 lines through $m$ equals $\delta$ to grid accuracy, attained
at $\varphi\approx\theta$.
- Lemma 3.1: $\max_\theta(\Phi_0-\Phi_\lambda)/(\lambda\Phi_0)\in[0.013,0.12]\le\frac12$, and $\Phi_0-\Phi_\lambda>0$, for $\lambda=0.3,0.1,0.03$.
- G3: $\max_\theta|(\Phi_\lambda-\Phi_0)/\lambda^2-\Psi_2|$ tends to $0$, roughly like $\lambda^2$ once $\lambda$ is small (e.g. $8.6\cdot10^{-3}\to2.0\cdot10^{-3}$
for $\lambda=0.02\to0.01$; for the body with $r_{\min}=0.024$ the decrease starts only at $\lambda\le0.04$). $\max|(\Phi_\lambda-\Phi_0)'|/\lambda^2$ stays
bounded (smooth bodies, so $\omega(s)=O(s)$).
- G5: $\min_\theta(F-F\circ\psi)\ge10^{-6}>0$ and $\max(F-F\circ\psi)/F'^2\in[4.5,6.8]$; the analytic formula for $F'$ agrees with finite
differences to $10^{-6}$.
- G4 (`code_blind/radon_check.py`): a Radon curve built by rotated polarity from the arc with $h_1=1+0.03\cos4\beta+0.004\cos8\beta$:
$\max|h\rho(\cdot+\frac\pi2)-c|=1.3\cdot10^{-9}$; the tangent at $y(\theta)$ is antiparallel to $x(\theta)$ (to $4\cdot10^{-9}$);
$\max|k(x)k(y)c^4-1|=3\cdot10^{-7}$.

## 10. Comparison with the written proof; what changed

Under the blindness rules of this task, the constructor's written proof was not opened, so the "compare with the written proof" step of
`ROLES.md` is left to the coordinator. This file is self-contained. Changes relative to the claims as stated:
1. G1, parenthetical: a wording point. The equivalence holds with $\lambda\in(0,1)$ and $D$ defined as $A(\theta,\lambda h(\theta))/|K|$.
Strict convexity suffices.
2. G2(a): the claimed bound is true but weak. The correct bound is $\frac\lambda2\Phi_0\le\frac\lambda2R^2$, for all $\lambda\in(0,1)$.
3. G3: the hypothesis "common modulus of continuity of the second derivatives of the chord-endpoint functions" is read as in §5
(modulus of $\partial_u^2b$ on $|u|\le r/2$, with $\lambda\le r/(2R)$). Under this reading the statement holds with explicit constants, and no
assumption on mixed derivatives is needed.
4. No claim needed a substantive repair. The load-bearing new ingredients are: Prop. 2.3 (planar symmetric convex floating body equals the
Dupin body), the identity $\Psi_2=-\frac16F^3k(y)$, and the Lyapunov-type inequality G5 ($G\circ J\le G$ for $G(p)=\det(p,p^*)$).
