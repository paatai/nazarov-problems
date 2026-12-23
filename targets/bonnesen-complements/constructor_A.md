Curated by Paata Ivanisvili

# Complements to the negative answer to Bonnesen's question (N109): all dimensions of sections, real-analytic bodies, and three functions

Problem id: N109 (complements; the stronger version with central sections). Role: Constructor A. Started 02:10 PT, written 02:25–02:30 PT, 22 December 2026.

**Status: PROVED (four statements).** Theorems 1 and 2 extend the counterexample of `targets/constant-sections-projections` (below: [CSP]) and depend on its Theorem 1, which is under audit. Theorems 3 and 4 do not depend on it.
Theorem 3 says that the smoothness class in the counterexample is sharp: real-analytic bodies of revolution are determined by $M_K$ and $P_K$, in every dimension. Theorem 4 concerns the stronger version of N109 (equal central sections in addition): in odd dimensions no such pair exists among smooth
bodies of revolution near the ball whose differences do not oscillate more and more; in particular none in smooth one-parameter families that start at the ball. The stronger version itself stays open: pairs with uncontrolled oscillation, bodies far from the ball and bodies without rotational symmetry are not excluded.

## 0. Claims

Notation: $M_K,P_K$ as usual, $A_K(u)=\mathrm{vol}_{d-1}(K\cap u^\perp)$ (origin in the interior of $K$). For $1\le k\le d-1$ and a $k$-dimensional subspace $H$ of $\mathbb R^d$: $M_{k,K}(H)=\max_x\mathrm{vol}_k(K\cap(H+x))$, $P_{k,K}(H)=\mathrm{vol}_k(K|H)$. "Congruent" = equal up to an isometry $x\mapsto Rx+z$, $R\in O(d)$.
A *smooth body of revolution* about $\mathbb Re$ has $h_K(v)=H(\langle v,e\rangle)$, $H\in C^\infty[-1,1]$, and positive curvature. $H_o,H_e$: odd and even part of $H$; $\|\cdot\|_k$: $C^k$ norm on $[-1,1]$.

> **Theorem 1.** Let $d\ge3$, $1\le k\le d-1$. There are non-congruent convex bodies $K_1,K_2\subset\mathbb R^d$ with $M_{k,K_1}=M_{k,K_2}$ and $P_{k,K_1}=P_{k,K_2}$.

> **Theorem 2.** Let $d\ge3$, $d\ne4$. In every $C^\infty$-neighbourhood of the unit ball there is a family $K(c)$, $|c|<c_0$, of pairwise non-congruent smooth convex bodies of revolution with the same $M$ and the same $P$.

> **Theorem 3.** Let $d\ge3$ and let $K_1,K_2\subset\mathbb R^d$ be smooth bodies of revolution about $\mathbb Re$ with functions $H_1,H_2$. If $P_{K_1}=P_{K_2}$ on $S^{d-1}$ and $M_{K_1}=M_{K_2}$ in a neighbourhood of $e$, then there are $\sigma\in\{1,-1\}$, $b\in\mathbb R$ such that
> $H_2(y)-H_1(\sigma y)-by$ vanishes to infinite order at $y=0$. In particular, if $h_{K_1},h_{K_2}$ are real-analytic, then $K_2=\sigma K_1+be$.

> **Theorem 4.** Let $d\ge3$ be odd and let $(C_k)_{k\ge0}$ be positive numbers. There are $r_1=r_1(d)$ and $\delta>0$ such that: if $K_1,K_2$ are smooth bodies of revolution about $\mathbb Re$, $\|H_i-1\|_{r_1}<\delta$, $A_{K_1}=A_{K_2}$, $M_{K_1}=M_{K_2}$, $P_{K_1}=P_{K_2}$, and
> $a=H_{1,o}-H_{2,o}$, $b=H_{1,o}+H_{2,o}$ satisfy $\|a\|_k\le C_k\|a\|_0$, $\|b\|_k\le C_k\|b\|_0$ for all $k$, then $K_2=K_1$ or $K_2=-K_1$.
>
> *Corollary.* Let $d$ be odd, $H_i(\varepsilon,y)\in C^\infty((-\varepsilon_0,\varepsilon_0)\times[-1,1])$, $H_i(0,\cdot)=1$, and suppose that the bodies $K_1(\varepsilon),K_2(\varepsilon)$ have equal $A$, equal $M$ and equal $P$ for every $\varepsilon$. Then $H_2(\varepsilon,y)-H_1(\varepsilon,\sigma y)$ vanishes to infinite order at
> $\varepsilon=0$ for one sign $\sigma$.

**Ledger.** Theorem 1: $k=1$ [proved]; $k=3$ [proved, from the published theorem of Nazarov–Ryabogin–Zvavitch in $\mathbb R^4$]; $k=2$ and $k\ge4$ [conditional on Theorem 1 of [CSP]]. Theorem 2 [conditional on Theorem 1 of [CSP]]. Theorem 3 [proved]. Theorem 4 and its corollary [proved].
The leading coefficient in the proof of Theorem 3 and the identity (4.4) were also checked numerically / symbolically (`code_A/equator_check.py`).

**Comparison.** For pairs $(M,P)$ in odd dimension: a counterexample exists arbitrarily close to the ball ([CSP]); by Theorem 4 the same class of pairs cannot have equal central sections. In even dimensions $d\ge4$ all three functions can agree ([NRZ13, Theorem 2]).

---

## 1. Formulas for bodies of revolution

We use the notation and the elementary Lemmas 1.1–1.5 of [CSP]; the statements needed are repeated. $m=\frac{d-2}2$, $\kappa$ = volume of the unit ball in $\mathbb R^{d-2}$, $p=H-yH'$, $q=p+(1-y^2)H''$, $X=yH+(1-y^2)H'$; $p,q>0$. The boundary point with normal $ye+\sqrt{1-y^2}\,\omega$ is $Xe+\sqrt{1-y^2}\,p\,\omega$, and $X'=q$. For
$x\in(0,1]$, $\tau\in\mathbb R$,
$$N=x(1-y^2)p^2-(1-x)(\tau-X)^2,\qquad A_H(x,\tau)=\kappa x^{\frac{1-d}2}\int N_+^m\,q\,dy=\mathrm{vol}_{d-1}(K\cap(u^\perp+s\tau u)),\quad s=\langle u,e\rangle\in(0,1),\ x=1-s^2 .\tag{1.1}$$
By the Brunn–Minkowski theorem a critical point $\tau$ of $A_H(x,\cdot)$ with $A_H>0$ is a global maximum, so then $M_K(u)=A_H(x,\tau)$. The first variation is
$$D_HA_H(x,\tau)[G]=2m\kappa x^{\frac{3-d}2}\int N_+^{m-1}p\,q\,G\,dy .\tag{1.2}$$
The density of the surface area measure is $f=p^{d-2}q=\Theta-\frac{(1-y^2)\Theta'}{(d-1)y}$ with $\Theta=p^{d-1}$. *If $P_{K_1}=P_{K_2}$, then $\Theta_1,\Theta_2$ have the same even part:* the cosine transform is injective on even functions, so $f_1,f_2$ have the same even part, and the even part of $\Theta$ is the only even
solution of the equation for given even part of $f$, because the solutions of the homogeneous equation are multiples of $(1-y^2)^{-(d-1)/2}$, unbounded at $y=1$. So
$$p_1(y)^{d-1}+p_1(-y)^{d-1}=p_2(y)^{d-1}+p_2(-y)^{d-1}\qquad(P_{K_1}=P_{K_2}).\tag{1.3}$$
Write $H_i=e_i+o_i$ (even and odd part), $a=o_1-o_2$, $b=o_1+o_2$, and $\varpi_g=g-yg'$. The even and odd parts of $p_i$ are $e_i-ye_i'$ and $\varpi_{o_i}$. Since $(P+\varpi)^{d-1}+(P-\varpi)^{d-1}=g(P,\varpi^2)$ with $g$ smooth, $\partial_Pg>0$, and $\varpi_{o_1}^2-\varpi_{o_2}^2=\varpi_a\varpi_b$, (1.3) gives
$$(e_1-e_2)-y(e_1-e_2)'=-\Gamma\,\varpi_a\varpi_b,\qquad\Gamma=\frac{\int_0^1\partial_wg}{\int_0^1\partial_Pg}\ (\text{along the segment between the two arguments}),\quad\Gamma=\tfrac{d-2}2\ \text{for the ball}.\tag{1.4}$$

## 2. Proofs of Theorems 1 and 2

*Theorem 2.* In [CSP, section 6] the bodies $K(0)=K_1$ and $K(c)=K_{\zeta_c}$, $0<|c|<c_0$, all have the same $M$ and $P$, their functions $H^{(c)}$ are pairwise different, coincide with $H_1$ on $[-y_0,y_0]$, and the odd part of $H_1$ is not linear there. Suppose $K(c')=gK(c)$ with an isometry $g$ and $c\neq c'$. As in [CSP, section 6], $K(c)$ is not a ball, so $g$ maps the axis to itself
and $H^{(c')}(y)=H^{(c)}(\pm y)+ty$ for some $t\in\mathbb R$. On $[-y_0,y_0]$ this reads $H_1(y)=H_1(\pm y)+ty$. The sign $+$ gives $t=0$ and $H^{(c')}=H^{(c)}$; the sign $-$ makes the odd part of $H_1$ linear on $[-y_0,y_0]$. Both are impossible. ∎

*Theorem 1.* **$k=1$.** $M_{1,K}(\mathbb Rv)$ is the length of a longest chord of $K$ in the direction $v$, that is the radial function of $K-K$, and $P_{1,K}(\mathbb Rv)=h_{K-K}(v)$. For the unit ball $K_1$ and a non-spherical body $K_2$ of constant width $2$ we have $K_2-K_2=2B=K_1-K_1$.

**$k\ge2$: reduction to hyperplanes.** Let $K\subset\mathbb R^d$ be a convex body of revolution about $\mathbb Re$, and let $H$ be a $k$-dimensional subspace, $2\le k\le d-1$. Choose a $(k+1)$-dimensional subspace $F\ni e$, $F\supset H$, and let $K_F=K\cap F$, a body of revolution in $F\cong\mathbb R^{k+1}$ with the same meridian. Let $r(X)$ be the radius of the slice of $K$ at the axial
coordinate $X$. If $w\in F$, $z\in F^\perp$ and $w+z\in K$, then, as $z\perp e$, $|w-\langle w,e\rangle e|^2+|z|^2\le r(\langle w,e\rangle)^2$, so $w\in K_F$. Hence $K|F=K_F$ and $P_{k,K}(H)=\mathrm{vol}_k(K_F|H)$; and for $x=x_F+z$, $K\cap(H+x)\subset z+(K_F\cap(H+x_F))$, so the maximum in $M_{k,K}(H)$ is attained for $x\in F$:
$M_{k,K}(H)=\max_{x\in F}\mathrm{vol}_k(K_F\cap(H+x))$. So $M_{k,K},P_{k,K}$ are determined by the functions $M,P$ of the body of revolution in $\mathbb R^{k+1}$ with the same meridian.

Let $k=2$ or $k\ge4$, and let $K_1',K_2'\subset\mathbb R^{k+1}$ be the bodies of [CSP, Theorem 1]; for $k=3$ let $K_1',K_2'\subset\mathbb R^4$ be the bodies of revolution of [NRZ13, Theorem 2]. Let $K_i\subset\mathbb R^d$ be the body of revolution with the meridian of $K_i'$. Then $M_{k,K_1}=M_{k,K_2}$ and $P_{k,K_1}=P_{k,K_2}$. If $K_2=gK_1$ for an isometry $g$ of
$\mathbb R^d$, then (the bodies are not balls) $g$ maps the axis to itself, so the meridians coincide up to a translation along the axis and a reflection, and $K_1',K_2'$ would be congruent. ∎

## 3. Proof of Theorem 3

**Step 0: normalization.** Translations along $\mathbb Re$ add linear terms to $H_i$ and do not change $M,P$. So we assume $H_1'(0)=H_2'(0)=0$. Let $a,b,e_1,e_2$ be as in section 1. We have to show that $a$ or $b$ is flat at $0$ (has vanishing Taylor series); then by (1.4) $(e_1-e_2)-y(e_1-e_2)'$ is flat, so the even function $e_1-e_2$ is flat (a term $cy^{2n}$, $2n\ne1$, in its
Taylor series would contribute $(1-2n)cy^{2n}$), and the claim holds with $\sigma=1$ or $\sigma=-1$. Suppose that neither is flat:
$$a(y)=y^{2i+1}\hat a(y),\quad b(y)=y^{2j+1}\hat b(y),\qquad\hat a(0)=\alpha\neq0,\ \hat b(0)=\beta\neq0,\quad i,j\ge1 .$$
By (1.4) and the previous argument $e_1-e_2=O(y^{2i+2j+2})$. Put $e=e_2$, $R=e(0)>0$, $Q=e(0)+e''(0)>0$.

**Step 1: rescaling.** Let $r=\sqrt x$ and substitute $y=rt$, $\tau=r\varsigma$ in (1.1). For a smooth $H$ with $H'(0)=0$ (so $X(0)=0$) let $Z(r,t)=X(rt)/r$; then $\partial_tZ=q(rt)$, and, as $\frac{1-d}2+m+\frac12=0$,
$$A_H(r^2,r\varsigma)=\kappa\int\tilde N_+^m\,\partial_tZ\,dt=:\mathfrak A_H(r,\varsigma),\qquad\tilde N=(1-r^2t^2)p(rt)^2-(1-r^2)(\varsigma-Z)^2 .\tag{3.1}$$
We apply this to $H=e+\lambda r^{1-2i}a+\mu r^{1-2j}b$ with parameters $\lambda,\mu$ near $0$. Because
$$r^{1-2i}\varpi_a(rt)=r^2P_a(r,t),\qquad r^{1-2i}\,\tfrac1r\big(ya+(1-y^2)a'\big)(rt)=Z_a(r,t),\quad Z_a(0,t)=(2i+1)\alpha t^{2i},\ P_a(0,t)=-2i\alpha t^{2i+1},$$
with $P_a,Z_a$ smooth up to $r=0$ (and similarly for $b$), we have $p(rt)=\varpi_e(rt)+r^2(\lambda P_a+\mu P_b)$ and $Z=Z_e+\lambda Z_a+\mu Z_b$, $Z_e(0,t)=Qt$. All functions of $r$ here are even in $r$. So $\mathfrak A(r,\varsigma,\lambda,\mu)$, the integral (3.1) between the two simple zeros $t_\pm$ of $\tilde N$ near $\pm R/Q$, is a smooth function of
$(r^2,\varsigma,\lambda,\mu)$ near $(0,0,0,0)$ (write the integral over $[0,t_+]$ as $t_+^{m+1}\int_0^1(1-\theta)^m[\dots](\theta t_+)d\theta$, as in [CSP, (1.3)]). For $r=0$ we have $\tilde N=R^2-(\varsigma-Z)^2$, and with $Z$ as a variable
$$\mathfrak A(0,\varsigma,\lambda,\mu)=\kappa\int(R^2-(\varsigma-Z)^2)_+^m\,dZ=\text{const} .$$
Hence $\mathfrak A=\mathfrak A_0+r^2\,\mathfrak B(r^2,\varsigma,\lambda,\mu)$ with a constant $\mathfrak A_0$ and a smooth $\mathfrak B$.

**Step 2: $\mathfrak B$ at $r=0$.** Write $p(rt)=R+r^2p_2(t)+O(r^4)$, $Z=Z_0(t)+r^2Z_2(t)+O(r^4)$. Differentiating (3.1) in $r^2$ at $0$ and integrating by parts the term with $\partial_tZ_2$, the contributions of $Z_2$ cancel, and
$$\mathfrak B(0,\varsigma,\lambda,\mu)=\kappa m\int(R^2-(\varsigma-Z_0)^2)_+^{m-1}\big[-R^2t^2+2Rp_2(t)+(\varsigma-Z_0)^2\big]\partial_tZ_0\,dt .$$
Here $p_2=-\frac12e''(0)t^2-2i\alpha\lambda t^{2i+1}-2j\beta\mu t^{2j+1}$, $R^2+Re''(0)=RQ$, and $Z_0=Qt+\xi(t)$ with $\xi(t)=(2i+1)\alpha\lambda t^{2i}+(2j+1)\beta\mu t^{2j}$. Put $\eta(t)=i\alpha\lambda t^{2i+1}+j\beta\mu t^{2j+1}$, so $\eta'=\frac12t\xi'$. The bracket is $-RQt^2-4R\eta(t)+(\varsigma-Z_0)^2$. Use $Z=Z_0$ as the variable, $v=Z/Q$; then $t=v-\frac1Q\xi(v)+\frac1{Q^2}\xi(v)\xi'(v)+O(3)$, where
$O(3)$ denotes terms of order $\ge3$ in $(\lambda,\mu)$, and
$$-RQt^2=-\frac RQZ^2+2Rv\,\xi(v)-\frac RQ\big(\xi^2+2v\xi\xi'\big)(v)+O(3),\qquad-4R\eta(t)=-4R\eta(v)+\frac{2R}Q\,v\,\xi\xi'(v)+O(3).$$
Adding, and using $2v\xi(v)-4\eta(v)=2(\alpha\lambda v^{2i+1}+\beta\mu v^{2j+1})=:2\omega(v)$, $\omega'=\xi$, we get with $Y=Z-\varsigma$, $W_0=\int(R^2-Y^2)_+^{m-1}dY$:
$$\frac{\mathfrak B(0,\varsigma,\lambda,\mu)}{\kappa m}=\int(R^2-Y^2)_+^{m-1}\Big[-\frac RQ(\varsigma+Y)^2+Y^2+2R\,\omega\Big(\frac{\varsigma+Y}Q\Big)-\frac RQ\,\xi\Big(\frac{\varsigma+Y}Q\Big)^2\Big]dY+O(3).\tag{3.2}$$

**Step 3: the maximum over $\varsigma$.** For $\lambda=\mu=0$ the right side is $\mathrm{const}-\frac RQW_0\varsigma^2$, with a non-degenerate maximum at $\varsigma=0$. So for small $(r,\lambda,\mu)$ there is exactly one critical point $\varsigma(r^2,\lambda,\mu)$ of $\mathfrak B$ near $0$; it is a maximum, it depends smoothly on the parameters, and
$\mathfrak m(r^2,\lambda,\mu):=\mathfrak B(r^2,\varsigma(\cdot),\lambda,\mu)$ is smooth. Let $\langle g\rangle=W_0^{-1}\int(R^2-Y^2)_+^{m-1}g(Y/Q)dY$. The term linear in $\varsigma$ in (3.2) is $\frac{2R}QW_0\langle\xi\rangle\varsigma$ up to terms of order $\ge3$ in $(\varsigma,\lambda,\mu)$; so
$$\mathfrak m(0,\lambda,\mu)=\mathrm{const}-\kappa m\frac RQW_0\big(\langle\xi^2\rangle-\langle\xi\rangle^2\big)+O(3).$$
With $c_n=\langle t^{2n}\rangle(Q/R)^{2n}$, the moments of the probability density proportional to $(1-t^2)^{m-1}$ on $[-1,1]$,
$$\partial_\lambda\partial_\mu\mathfrak m(0,0,0)=-2\kappa m\,W_0\Big(\frac RQ\Big)^{2i+2j+1}(2i+1)(2j+1)\,\alpha\beta\,(c_{i+j}-c_ic_j)\neq0,\tag{3.3}$$
because $c_{i+j}-c_ic_j$ is the covariance of $t^{2i}$ and $t^{2j}$, two strictly increasing functions of $|t|$, and so it is positive.

**Step 4: parity.** Replacing $t$ by $-t$ in (3.1) shows $\mathfrak A(r,-\varsigma,-\lambda,-\mu)=\mathfrak A(r,\varsigma,\lambda,\mu)$. So $\mathfrak m(r^2,\lambda,\mu)=\mathfrak m(r^2,-\lambda,-\mu)$, and $\mathfrak m(r^2,\lambda,\mu)-\mathfrak m(r^2,-\lambda,\mu)$ is odd in $\lambda$ and odd in $\mu$; hence it equals $2\lambda\mu\,(\partial_\lambda\partial_\mu\mathfrak m(0,0,0)+o(1))$ as
$(r,\lambda,\mu)\to0$.

**Step 5: conclusion.** For a function $H$ near $y=0$ with $H'(0)=0$, $H(0),q(0)>0$, let $\mathfrak M_H(r)=\max_{|\varsigma|\le\varsigma_*}\mathfrak A_H(r,\varsigma)$, $r$ small. By (1.1) and the remark after it, $M_{K_i}(u)=\mathfrak M_{H_i}(r)$, $r^2=1-\langle u,e\rangle^2$ small. We have $H_1=e_1+o_1$, $H_2=e+o_2$, $o_1=\frac12(a+b)$, $o_2=\frac12(b-a)$. The functions $e+o_1$ and $e+o_2$ correspond to
$(\lambda,\mu)=(\frac12r^{2i-1},\frac12r^{2j-1})$ and $(-\frac12r^{2i-1},\frac12r^{2j-1})$, so by Step 4
$$\mathfrak M_{e+o_1}(r)-\mathfrak M_{e+o_2}(r)=r^2\cdot2\cdot\tfrac14r^{2i+2j-2}\big(\partial_\lambda\partial_\mu\mathfrak m(0)+o(1)\big)=\tfrac12r^{2i+2j}\big(\partial_\lambda\partial_\mu\mathfrak m(0)+o(1)\big).$$
On the other hand, with $G=e_1-e$, (1.2) in the variables of Step 1 reads $\frac d{ds}\mathfrak M_{e+o_1+sG}(r)=2m\kappa\int\tilde N_+^{m-1}(pq)(rt)\,G(rt)\,dt$ (at the maximal $\varsigma$ the derivative in $\varsigma$ does not contribute), and this is $O(r^{2i+2j+2})$. So $M_{K_1}(u)-M_{K_2}(u)=\frac12r^{2i+2j}(\partial_\lambda\partial_\mu\mathfrak m(0)+o(1))$, which is not zero for small $r>0$ by (3.3): a contradiction. This proves the first
statement.

**Step 6: analytic case.** If $h_{K_i}$ is real-analytic on the sphere, then $H_i(y)=h_{K_i}(ye+\sqrt{1-y^2}\,\omega)$ is real-analytic on $(-1,1)$. So $H_2(y)-H_1(\sigma y)-by$ is real-analytic on $(-1,1)$ and flat at $0$, hence zero, and $h_{K_2}(v)=h_{\sigma K_1+be}(v)$. ∎

*Remark.* By [N109, Theorem on partners of bodies of revolution] (paper `paper/bonnesen-klee-uniqueness`), a convex body with positive curvature that has the same $M$ and $P$ as a body of revolution is, after a translation, a body of revolution about a parallel axis. So: *if $K_1$ is a body of revolution, both $K_1$ and $K_2$ have real-analytic boundaries with positive curvature, and $M_{K_1}=M_{K_2}$,
$P_{K_1}=P_{K_2}$, then $K_1$ and $K_2$ are congruent.* In the counterexample of [CSP] $K_1$ is real-analytic; so none of its partners $K_2(c)$, $c\ne0$, has a real-analytic boundary.

## 4. Proof of Theorem 4

**4.1 A lemma on Abel integrals.** For even $f\in C[-1,1]$ let $Jf(\varrho)=\int_0^\varrho f(y)(\varrho^2-y^2)^{m-1}dy$, $0<\varrho\le1$.

**Lemma 4.1.** Let $d$ be odd (so $m-1=\frac{d-4}2$ is not an integer), and let $f,g\in C^\infty[-1,1]$ be even with $fg\equiv0$ and $Jf\cdot Jg\equiv0$ on $(0,1)$. Then $f\equiv0$ or $g\equiv0$.
*Proof.* Two facts. (F1) *If $0<\alpha<\beta\le1$ and $f=0$, $Jf=0$ on $(\alpha,\beta)$, then $f=0$ on $[0,\alpha]$.* Indeed $\int_0^\alpha f(y)(\varrho^2-y^2)^{m-1}dy$ is a real-analytic function of $\varrho>\alpha$ that vanishes on $(\alpha,\beta)$, so everywhere; expanding for $\varrho\to\infty$, and since no binomial coefficient $\binom{m-1}n$ vanishes, $\int_0^\alpha f(y)y^{2n}dy=0$ for all
$n\ge0$, so $f=0$ on $[0,\alpha]$ by Weierstrass' theorem. (F2) *If $Jf=0$ on $(\alpha,\beta)$, $0<\alpha<\beta<1$, then $f|_{(\alpha,\beta)}$ is the restriction of a real-analytic function on $(\alpha,\infty)$.* With $w=y^2$, $\varphi(w)=f(\sqrt w)/(2\sqrt w)$ and $G(t)=\int_0^{\alpha^2}\varphi(w)(t-w)^{m-1}dw$ the hypothesis is
$\int_{\alpha^2}^t\varphi(w)(t-w)^{m-1}dw=-G(t)$ for $\alpha^2<t<\beta^2$. $G$ is real-analytic for $t>\alpha^2$ and integrable near $\alpha^2$, and the solution of this Abel equation is $\varphi=-\Gamma(m)^{-1}D^mG$, where $D^m=\frac{d^n}{dt^n}I^{n-m}$ (base point $\alpha^2$, $n=\lceil m\rceil$) maps such functions to functions that are real-analytic for $t>\alpha^2$.

Suppose $f\not\equiv0$ and $g\not\equiv0$. Let $y_f=\max\{y:f=0\text{ on }[0,y]\}$, $y_g$ similarly, and let $y_f\le y_g$ (otherwise exchange $f$ and $g$); $y_g<1$. By (F1):
(i) on no interval $(\alpha,\beta)\subset(y_g,1)$ do $f$ and $Jf$ both vanish (they would vanish on $[0,\beta)$, against $y_f\le y_g\le\alpha$), and the same holds for $g$ and $Jg$.
Let $W_f=\{\varrho\in(y_g,1):Jf(\varrho)\ne0\}$, $W_g=\{\varrho\in(y_g,1):Jg(\varrho)\neq0\}$; these open sets are disjoint. On $W_g$ we have $Jf=0$, so by (i) $f\ne0$ on a dense subset of $W_g$, and $fg=0$ gives $g=0$ on $W_g$. In the same way $f=0$ on $W_f$. An interval in $(y_g,1)$ on which $Jf=Jg=0$ would contain, by (i), a point with $fg\ne0$. So
(ii) $f=0$ on $W_f$, $g=0$ on $W_g$, and $W_f\cup W_g$ is dense in $(y_g,1)$.
(iii) *$W_f$ and $W_g$ meet $(y_g,y_g+\eta)$ for every $\eta>0$.* If $W_f$ does not, then $W_g$ is dense there and $g=0$ on $(y_g,y_g+\eta)$, against the definition of $y_g$. If $W_g$ does not, then $Jg=0$ on $(y_g,y_g+\eta)$ and $g=0$ on $[0,y_g]$, so $g=0$ on $[0,y_g+\eta)$ by the uniqueness for Abel's equation, again a contradiction.
By (iii) there are $\varrho_0\in W_g$ and $\varrho_1\in W_f$ with $\varrho_0<\varrho_1$. Let $(\alpha,\beta)\ni\varrho_0$ be the largest open interval in $(y_g,1)$ on which $Jf=0$. We have $\alpha>0$: otherwise $y_f=y_g=0$ and $Jf=0$ on $(0,\beta)$, so $f=0$ on $(0,\beta)$ and $y_f\ge\beta$. Also $\beta\le\varrho_1<1$, and by maximality every interval $(\beta,\beta+\eta)$ meets $W_f$. As $f=0$ on the open set $W_f$, all derivatives of $f$ vanish on $W_f$, and by continuity $f^{(n)}(\beta)=0$ for all $n$. By (F2) $f=F$ on
$(\alpha,\beta)$ with $F$ real-analytic near $\beta$; so all derivatives of $F$ vanish at $\beta$, $F=0$, and $f=Jf=0$ on $(\alpha,\beta)$, which contradicts (i). ∎

**4.2 Limits.** Below, finitely many types of functionals $\mathcal S(H)$ occur: $A_K(u)$ for fixed $u$, and $A_H(x,0)$, $\max_\tau A_H(x,\tau)$ for fixed $x\in(0,1)$. By the implicit function theorem there is $r_2=r_2(d)$ such that each of them is twice continuously differentiable in a neighbourhood (which may depend on $u$, $x$) of $1$ in $C^{r_2}[-1,1]$. We take $r_1=r_2+3$. Suppose the theorem is false for some $(C_k)$. Then there are pairs $K_1^{(n)},K_2^{(n)}$ as in the theorem with $\delta=\delta_n\to0$ and $K_2^{(n)}\neq\pm K_1^{(n)}$. If $a=0$ or $b=0$, then (1.4) gives $e_1=e_2$ (the only even solution of $g-yg'=0$ is $0$), so $K_2=K_1$ or $K_2=-K_1$. So $a_n,b_n\ne0$. Replacing $K_2^{(n)}$ by $-K_2^{(n)}$, which keeps all hypotheses and exchanges
$a_n$ and $b_n$, we may assume $\alpha_n:=\|a_n\|_0\le\beta_n:=\|b_n\|_0$. By hypothesis $a_n/\alpha_n$, $b_n/\beta_n$ are bounded in every $C^k$; passing to a subsequence, $a_n/\alpha_n\to a^*$, $b_n/\beta_n\to b^*$ in $C^\infty$, where $a^*,b^*$ are odd and $\|a^*\|_0=\|b^*\|_0=1$.

*Projections.* In (1.4) $\Gamma\to\frac{d-2}2$ in $C^{r_1-1}$. The even function $g$ with $g-yg'=F$ ($F$ even) is $g(y)=F(0)-y\int_0^y(F(t)-F(0))t^{-2}dt$, and $\|g\|_{k-1}\le C\|F\|_k$. So $\frac{e_1-e_2}{\alpha_n\beta_n}\to e^*$ in $C^{r_2}$, with
$$e^*-y(e^*)'=-\tfrac{d-2}2\,\varpi_{a^*}\varpi_{b^*}.\tag{4.1}$$

*A general expansion.* Let $\mathcal S$ be a real function of $H$, twice continuously differentiable in a neighbourhood of $1$ in $C^{r_2}[-1,1]$, with $\mathcal S(H)=\mathcal S(H(-\cdot))$. If $\mathcal S(H_1^{(n)})=\mathcal S(H_2^{(n)})$ for all $n$, then
$$D\mathcal S_1[e^*]+\tfrac12D^2\mathcal S_1[a^*,b^*]=0\tag{4.2}$$
(derivatives at $H=1$). Indeed, $\mathcal S(e_1+o_1)-\mathcal S(e_2+o_1)=\alpha_n\beta_n(D\mathcal S_1[e^*]+o(1))$. For the other part put $o_s=\frac12b_n+(s-\frac12)a_n$, $0\le s\le1$, so $o_1=o_{s=1}$, $o_2=o_{s=0}$. Since $\mathcal S(e_2+o)$ is even in $o$, $D\mathcal S_{e_2}[a_n]=0$ and
$$\mathcal S(e_2+o_1)-\mathcal S(e_2+o_2)=\int_0^1D\mathcal S_{e_2+o_s}[a_n]ds=\int_0^1\!\!\int_0^1D^2\mathcal S_{e_2+\theta o_s}[o_s,a_n]\,d\theta ds .$$
As $\theta$-, $s$-uniformly $D^2\mathcal S_{e_2+\theta o_s}=D^2\mathcal S_1+o(1)$ and $\|o_s\|_{r_2}\|a_n\|_{r_2}\le C(\beta_n+\alpha_n)\alpha_n\le2C\alpha_n\beta_n$, this is $\int_0^1D^2\mathcal S_1[o_s,a_n]ds+o(\alpha_n\beta_n)=\frac12D^2\mathcal S_1[b_n,a_n]+o(\alpha_n\beta_n)$. Divide by $\alpha_n\beta_n$.

*Central sections.* For $f$ small in $C^2$ the radial function of the body with support function $1+f$ is $\varrho=\min_v\frac{1+f(v)}{\langle\cdot,v\rangle}=1+f-\frac12|\nabla f|^2+O(\text{third order})$, and $A_K(u)=\frac1{d-1}\int_{S^{d-1}\cap u^\perp}\varrho^{d-1}$. So for $\mathcal S(H)=A_K(u)$ (even in the odd part, because $A_{-K}=A_K$), (4.2) reads
$$\int_{S^{d-1}\cap u^\perp}\Big[e^*+\tfrac{d-2}2a^*b^*-\tfrac12(1-y^2)(a^*)'(b^*)'\Big]=0\qquad(u\in S^{d-1}),$$
since $\nabla f\cdot\nabla g=(1-y^2)f'g'$ for functions of $y$. The integrand is an even function on the sphere; by the injectivity of the spherical Radon transform on even functions
$$e^*=\tfrac12(1-y^2)(a^*)'(b^*)'-\tfrac{d-2}2a^*b^* .\tag{4.3}$$

*Consequence of (4.1) and (4.3).* Put $w=(a^*)'(b^*)'$. Inserting (4.3) into (4.1), the terms with $a^*b^*$ and $y(a^*b^*)'$ cancel, and
$$y(1-y^2)\,w'=\big(1+(d-1)y^2\big)w .\tag{4.4}$$
On $(0,1)$ the solutions are $w=C\,y(1-y^2)^{-d/2}$, unbounded at $y=1$ unless $C=0$. So $(a^*)'(b^*)'\equiv0$.

*Maximal sections.* Fix $x\in(0,1)$. For $H$ near $1$ let $\mathcal S(H)=\max_\tau A_H(x,\tau)=M_K(u)$, $1-\langle u,e\rangle^2=x$. For the ball $N=x-(y-(1-x)\tau)^2-x(1-x)\tau^2$, the maximum is at $\tau=0$ and is non-degenerate, so $\mathcal S$ is $C^2$ near $H=1$ and
$$D\mathcal S_1=DA_1(x,0),\qquad D^2\mathcal S_1[G_1,G_2]=D^2A_1(x,0)[G_1,G_2]+\frac{\partial_\tau DA_1(x,0)[G_1]\;\partial_\tau DA_1(x,0)[G_2]}{-\partial_\tau^2A_1(x,0)} .$$
By (1.2), translating $y$ by $(1-x)\tau$, $\partial_\tau DA_1(x,0)[G]=2m\kappa x^{\frac{3-d}2}(1-x)\int(x-y^2)_+^{m-1}G'(y)dy$. We apply (4.2) to $\mathcal S$ and to the central section $A_H(x,0)$ and subtract: $\int(x-y^2)_+^{m-1}(a^*)'dy\cdot\int(x-y^2)_+^{m-1}(b^*)'dy=0$ for all $x\in(0,1)$, that is $J(a^*)'\cdot J(b^*)'\equiv0$ on $(0,1)$.

By Lemma 4.1 with $f=(a^*)'$, $g=(b^*)'$, one of them vanishes; so $a^*=0$ or $b^*=0$, against $\|a^*\|_0=\|b^*\|_0=1$. ∎

*Proof of the corollary.* Suppose that neither $a(\varepsilon,\cdot)=H_{1,o}-H_{2,o}$ nor $b(\varepsilon,\cdot)=H_{1,o}+H_{2,o}$ is flat at $\varepsilon=0$. Then $a=\varepsilon^{\mu}(a^0+O(\varepsilon))$, $b=\varepsilon^\nu(b^0+O(\varepsilon))$ in $C^\infty[-1,1]$ with $a^0,b^0\ne0$. So the bounds of Theorem 4 hold with $C_k=2\max(\|a^0\|_k/\|a^0\|_0,\|b^0\|_k/\|b^0\|_0)+1$ for $\varepsilon$ in a
neighbourhood of $0$ that depends on $k$; the proof of Theorem 4 uses them only along a sequence $\varepsilon_n\to0$ and only for $n\ge n(k)$, and gives $a(\varepsilon_n,\cdot)=0$ or $b(\varepsilon_n,\cdot)=0$ for large $n$, a contradiction. So one of them is flat, and then $e_1-e_2$ is flat by (1.4). ∎

## 5. What this says about the problem, and what stays open

* The stronger version of N109 (equal $A$, $M$, $P$, odd $d$) stays open. By Theorem 4 a counterexample among bodies of revolution near the ball would need differences $a$ or $b$ that oscillate more and more as the bodies approach the ball. The method of [CSP] cannot give one: for its pairs, for fixed $\varepsilon$, $a_c/\|a_c\|$ and $b_c$ converge in $C^\infty$ as $c\to0$.
* In Theorem 3 only the behaviour at the equator is used. Two smooth bodies of revolution with equal $M,P$ and with $H_i$ not flat-equivalent at the equator do not exist; the pairs of [CSP] coincide near the equator, in accordance with Theorem 3.
* Not treated: real-analytic pairs without rotational symmetry.
* N112, N114, N115: the mechanism of [CSP] uses that the normals at the two ends of a section are at different latitudes. For origin-symmetric bodies and central sections they are antipodal, so the functional equation degenerates to $T=\mathrm{id}$; and for bodies of revolution these problems have positive answers (see the sheets). So it gives nothing there.

## 6. Literature

Theorem 1 for $k=d-1$: [NRZ13] (even $d$) and [CSP]. We did not find the intermediate dimensions, Theorem 3 or Theorem 4 in the literature known to us (searches of 22 December 2026 listed in [CSP]; the sheet of N109). Verdict: NEW AS FAR AS WE CAN TELL; Theorem 1 for $k=1$ and the reduction in section 2 are elementary and surely known in substance. The second-order formulas near the ball for $d=3$ are in the N109 and N110 papers of this
collection; Lemma 4.1 uses only classical facts on Abel's equation.

[CSP] `targets/constant-sections-projections/constructor_A.md` (N109, under audit).
[NRZ13] F. Nazarov, D. Ryabogin, A. Zvavitch, Non-uniqueness of convex bodies with prescribed volumes of sections and projections, Mathematika 59 (2013), 213–221, Theorem 2.

## 7. Steps an auditor should attack hardest

1. Theorem 3, Step 2: formula (3.2), in particular the cancellation of the terms $v\xi\xi'$, and Step 4 (parity).
2. Theorem 4: the general expansion (4.2) when $\alpha_n$ and $\beta_n$ are of different size, and the derivation of (4.4).
3. Lemma 4.1, the last paragraph (accumulation of $W_f$ at $\beta$ from the right).
4. Theorem 1: the reduction to $\mathbb R^{k+1}$ for subspaces $H$ that do not contain the axis.

## 8. Proposed addition to the sheet of N109 (LaTeX)

```latex
\emph{Complements.} (a) For $1\le k\le d-1$ there are non-congruent convex bodies in $\mathbb R^d$ with equal volumes of maximal $k$-dimensional sections and of
projections on $k$-dimensional subspaces. (b) Real-analytic bodies of revolution (positive curvature) are determined by $M_K$ and $P_K$ up to isometries: equal data force
$H_2(y)=H_1(\pm y)+by$ to infinite order at the equator, because the leading term of $M_{K_1}-M_{K_2}$ is a non-zero multiple of the covariance of two even powers. So
the smoothness $C^\infty$ of the counterexample cannot be replaced by real-analyticity of both bodies. (c) For odd $d$, let $K_1,K_2$ be smooth bodies of revolution close
to the ball with equal central sections, maximal sections and projections, whose odd parts have a difference $a$ and a sum $b$ with $\|a\|_{C^k}\le C_k\|a\|_{C^0}$,
$\|b\|_{C^k}\le C_k\|b\|_{C^0}$; then $K_2=\pm K_1$. In particular there are no non-trivial pairs in smooth one-parameter families through the ball. The question for all three
functions remains open in odd dimensions.
```

---

## Errata after the audit (22 December 2026)

Text above: md5 cd422922d22f4d7330a6902b01553231 (the audited version). No step of a proof changes. F1–F5 are the numbers of `audit_hostile_A.md`.

* **E1 (F1).** Status paragraph, last words of the sentence on Theorem 4, and Section 8, (c), last but one sentence: the Corollary does not exclude non-trivial pairs in smooth one-parameter families. It says: *in a one-parameter family of such pairs that is smooth in (ε,y) and starts at the ball, K₂(ε) agrees with K₁(ε) or with −K₁(ε) to infinite order at ε = 0; if the family is real-analytic in ε, then K₂(ε) = ±K₁(ε), with one sign, for all small ε.* The same correction applies to claim 4 in `MAIN_READY.txt`.
* **E2 (F2).** Section 8, (c): the neighbourhood of the ball depends on the sequence (C_k), as in Theorem 4.
* **E3 (F3).** Ledger and Section 2: for odd k ≥ 3 the bodies of revolution of [NRZ13, Theorem 2] in ℝ^{k+1} suffice, so only even k uses [CSP]. The pair of bodies depends on k. [CSP, Theorem 1] is verified (`targets/constant-sections-projections/AUDIT.md`), so nothing in this file is conditional any more.
* **E4 (F4).** Section 0, "Comparison", second half of the first sentence, and Section 5, first item, last sentence, are not proved here. For the pairs of [CSP] see remark R1 of the audit: they have different central sections if y₀ is close to 1.
* **E5 (F5).** Lemma 4.1: y_f = sup{y ∈ [0,1] : f = 0 on [0,y)}, and y_g in the same way. "Sharp" in the status paragraph means: C^∞ cannot be replaced by real-analytic.
* **E6 (from the blind reconstruction).** Theorem 4 holds with r₁ = 8 for every odd d. In the proof of the Corollary the constants C_k can be chosen independently of ε for |ε| ≤ ε₁, so Theorem 4 applies directly.
