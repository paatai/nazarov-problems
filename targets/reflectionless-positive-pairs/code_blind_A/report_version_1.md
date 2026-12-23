Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of `blind_statements_A.md` (N051, N052(b))

Tuesday 22 December 2026, times in Pacific time. Started 08:06; first version 08:19; final version 08:21.
Statements file: md5 8b9fde42509dbb1eea4aca5492824d78.

## 1. Verdicts

| Statement | Verdict | Uses |
|---|---|---|
| 1(i) (diagonalization of $\mathsf K_{\alpha,\beta}$) | **VALID** | nothing from [P]; explicit formula for $b_l$ in (2.3) |
| 1(ii) (sign of the $b_l$) | **VALID** | nothing from [P] |
| 2 (cones, $(n-1,d-1)$ good) | **VALID** | [P]: Lemma 2.3(i), Lemma 5.3, Theorem 3(i) for the pair $(n-1,d-1)$ |
| 3 (cones over minimal submanifolds) | **VALID** | [P]: (3.1), Section 3.2, Lemma 5.3, (F5). Holds for all pairs; no quadratic form |
| 4(a), (b), (c) (good pairs) | **VALID** | [P]: Proposition 5.1(i), Lemmas 5.2 and 5.4(ii), Theorem 3(ii), (F3), (5.2), (5.6) |

No correction of a statement is necessary.

**What I read.** `blind_statements_A.md`, the rules, and `paper/reflectionless-higher-codimension/main.tex` = [P] (md5 6c44dd35d8df12f56497da89d95ffb22), which the statements file allows. I did not list or open anything else in the target folder, no other target or sheet on reflectionless measures, and no git history. Numbers of theorems and formulas refer to [P].

## 2. Statement 1

$\omega,\omega'$ are points of $S^{d-1}$, $C$ depends on $s,d,\alpha,\beta$.

### 2.1 Proof of (i)

$\mathsf K=\mathsf K_{\alpha,\beta}$ is symmetric, invariant under simultaneous rotations and homogeneous of degree $-2s$. With $y=|y|\omega$, $z=|z|\omega'$, $t=\log(|z|/|y|)$ we have $\mathsf K(y,z)=|y|^{-s}|z|^{-s}k(t,\omega\cdot\omega')$ and $k(-t,\cdot)=k(t,\cdot)$.

**(2.1)** $|k|\le C(|t|+|\omega-\omega'|)^{1-s}$ if $|t|\le\log2$, and $|k|\le Ce^{-|t|}$ if $|t|\ge\log2$.

*Proof.* Let $|t|\le\log2$. As $|K(y)-K(z)|\le C|y-z||y|^{-s-1}$, $|y-z|\le3|y|$ and $s>1$, every term of $\mathsf K$ is at most $C|y|^{-s-1}|y-z|^{1-s}$, and $|y-z|\ge c|y|(|t|+|\omega-\omega'|)$. Let $|t|\ge\log2$; by symmetry $|y|\le|z|/2$. By Taylor's formula $K(y-z)=-K(z)+O(|y||z|^{-s-1})$ and $\Phi(y-z)=\Phi(z)-y\cdot K(z)+O(|y|^2|z|^{-s-1})$. So, up to errors $O(|y|^{1-s}|z|^{-s-1})=|y|^{-s}|z|^{-s}O(e^{-|t|})$, the term with $\alpha$ is $-\alpha K(y)\cdot K(z)$, the first term with $\beta$ is $-\beta K(y)\cdot K(z)$, and the second one is $0$ (here $s>1$ is used for the terms of size $|z|^{-2s}$). These terms cancel with $(\alpha+\beta)K(y)\cdot K(z)$. $\square$

Since $s<d$, (2.1) gives $\varkappa(t):=\sup_\omega\int_{S^{d-1}}|k(t,\omega\cdot\omega')|d\omega'\le Ce^{-|t|}$. By the Funk–Hecke theorem $\int k(t,\omega\cdot\omega')Y(\omega')d\omega'=k_l(t)Y(\omega)$ for spherical harmonics $Y$ of degree $l$, where $k_l$ is real and even and $|k_l|\le\varkappa$. Put
$$b_l(\tau)=\frac1{2\pi}\int_{\mathbb R}k_l(t)e^{-i\tau t}dt .$$
So $b_l$ is continuous, bounded, real and even. Let $G(v,\omega)=e^{(d-s)v}\rho(e^v\omega)$. As $\rho$ is bounded with compact support and $s<d$, $|G|\le Ce^{(d-s)v}\mathbf 1_{v\le v_0}$, so $G\in L^1\cap L^2(\mathbb R\times S^{d-1})$. In polar coordinates
$$\iint\mathsf K\rho\rho=\iiiint k(v'-v,\omega\cdot\omega')G(v,\omega)G(v',\omega')\,d\omega d\omega'dvdv',$$
absolutely convergent by the bound for $\varkappa$, and the operator with this kernel is bounded on $L^2$. Expand $G(v,\cdot)=\sum G_{lm}(v)Y_{lm}$ and use Plancherel's theorem in $v$: the integral is $\sum_{l,m}\int b_l(\tau)|\widehat G_{lm}(\tau)|^2d\tau$ with $\widehat G_{lm}(\tau)=\int e^{-i\tau v}G_{lm}dv=\int|y|^{-s-i\tau}Y_{lm}(y/|y|)\rho(y)dy$. $\square$

### 2.2 The functions $b_l$

Let $C_0=\pi^{d/2}\Gamma(\frac{d-s+1}2)/\Gamma(\frac{s-1}2)>0$ and
$$R_l(\tau)=\frac{\Gamma(\frac{l+s-i\tau}2)\,\Gamma(\frac{l-1+i\tau}2)}{\Gamma(\frac{l+d-s+i\tau}2)\,\Gamma(\frac{l+d+1-i\tau}2)},\qquad e_l=-\frac{C_0}{s-1}R_l .\tag{2.2}$$

**Proposition.** For real $\tau$ ($\tau\neq0$ if $l=1$)
$$b_l(\tau)=\frac1\pi\operatorname{Re}\{(\alpha+\beta-i\alpha\tau)\,e_l(\tau)\}.\tag{2.3}$$

*Proof.* The classical formula for Riesz potentials (Stein, *Singular Integrals*, Ch. III, Theorem 5): if $Y$ has degree $l$, $0<\lambda<d$, $0<\operatorname{Re}a<d$, $\operatorname{Re}a+\lambda>d$, then
$$\int|y-z|^{-\lambda}|z|^{-a}Y(\tfrac z{|z|})dz=\pi^{\frac d2}\frac{\Gamma(\frac{d-\lambda}2)}{\Gamma(\frac\lambda2)}\cdot\frac{\Gamma(\frac{l+d-a}2)\Gamma(\frac{l+a+\lambda-d}2)}{\Gamma(\frac{l+a}2)\Gamma(\frac{l+2d-a-\lambda}2)}\,|y|^{d-\lambda-a}Y(\tfrac y{|y|}).\tag{2.4}$$
With $\lambda=s-1$ and $a=d-s+i\tau$ this gives, for $1<\operatorname{Re}(i\tau)<s$,
$$\Phi*\big(|z|^{s-d-i\tau}Y\big)=e_l(\tau)\,|y|^{1-i\tau}Y,\qquad\nabla_y\text{ of it}=\int K(y-z)|z|^{s-d-i\tau}Y\,dz .\tag{2.5}$$

For a rotation invariant kernel $\kappa(y,z)$, homogeneous of degree $-2s$, define $\kappa_l(t)$ by $\int\kappa(\omega,e^t\omega')e^{st}Y(\omega')d\omega'=\kappa_l(t)Y(\omega)$. In polar coordinates $\int\kappa(y,z)|z|^{s-d-i\tau}Y(\frac z{|z|})dz=|y|^{-s-i\tau}Y(\frac y{|y|})\int\kappa_l(t)e^{-i\tau t}dt$ if the integral converges absolutely. Suppose that $\kappa_l$ is locally integrable and equals a finite sum of exponentials $A_je^{\mu_jt}$ plus $O(e^{-|t|})$ at $+\infty$, and the same (with other exponentials) at $-\infty$. Then $M_+=\int_0^\infty\kappa_le^{-i\tau t}dt$, defined for large $\operatorname{Re}(i\tau)$, continues meromorphically to $\operatorname{Re}(i\tau)>-1$, and $M_-=\int_{-\infty}^0\kappa_le^{-i\tau t}dt$, defined for $\operatorname{Re}(i\tau)\ll0$, continues meromorphically to $\operatorname{Re}(i\tau)<1$. Let $M[\kappa](\tau)=M_++M_-$ for $|\operatorname{Re}(i\tau)|<1$. $M$ is linear; $M[\kappa]=\int\kappa_le^{-i\tau t}dt$ if $\kappa_l=O(e^{-|t|})$; and $M[\kappa]=0$ if $\kappa_l=Ae^{\mu t}$ on all of $\mathbb R$. If moreover $\kappa_l=O(e^{-s|t|})$ at $-\infty$ (recall $s>1$), then $M_-$ converges for $\operatorname{Re}(i\tau)<s$; so if $\int\kappa_le^{-i\tau t}dt$ converges absolutely in the strip $1<\operatorname{Re}(i\tau)<s$, then $M[\kappa]$ is its meromorphic continuation from this strip.

Write $\mathsf K=\alpha(\kappa^1+\kappa^{1*})+\beta(\kappa^2+\kappa^{2*})+(\text{pure terms})$ with $\kappa^1=K(y)\cdot K(y-z)$, $\kappa^2=|y|^{-s-1}\Phi(y-z)$, $\kappa^*(y,z)=\kappa(z,y)$. The pure terms are multiples of $|y|^{-s-1}\Phi(z)$, $|z|^{-s-1}\Phi(y)$, $K(y)\cdot K(z)$; for them $\kappa_l$ is a multiple of $e^t$, $e^{-t}$, $1$, so $M=0$. For $\kappa^1$, $\kappa^2$ the function $\kappa_l$ is $O(e^{-s|t|})$ at $-\infty$ and a combination of $e^t$, $1$ plus $O(e^{-t})$ at $+\infty$ (Taylor's formula); it is locally integrable as $s<d$. In the strip $1<\operatorname{Re}(i\tau)<s$ (2.5) gives the transforms: $e_l(\tau)$ for $\kappa^2$, and $|y|^{s+i\tau}\,|y|^{-s-1}\,y\cdot\nabla(e_l|y|^{1-i\tau}Y)=(1-i\tau)e_l(\tau)Y$ for $\kappa^1$. As $\kappa^*_l(t)=\kappa_l(-t)$, $M[\kappa^*](\tau)=M[\kappa](-\tau)$. So
$$2\pi b_l(\tau)=\alpha\big[(1-i\tau)e_l(\tau)+(1+i\tau)e_l(-\tau)\big]+\beta\big[e_l(\tau)+e_l(-\tau)\big],$$
and $e_l(-\tau)=\overline{e_l(\tau)}$ for real $\tau$. $\square$

(Test: direct quadrature of the kernel against (2.3) for $(s,d)=(2.5,4),(1.4,2),(3.7,6),(5,12)$, $l\le3$, two choices of $(\alpha,\beta)$, $\tau=0,0.3,1,3$: agreement to $10^{-3}$ or better, the accuracy of the quadrature.)

### 2.3 Phases

Let $\tau=2y$, $y>0$, $f(w)=f_y(w)=\arctan(y/w)$ for $w>0$, and $H(x)=\operatorname{Im}\log\Gamma(x+iy)$ for $x>0$ (the branch that is real for $y=0$). Then
$$H(x)-H(x')=\sum_{k\ge0}\big[f(k+x')-f(k+x)\big],\qquad H(x+1)=H(x)+f(x),\qquad H(x)=y\log y-y+(x-\tfrac12)\tfrac\pi2+O(\tfrac1y)\ (y\to\infty).\tag{2.6}$$
$f$ is positive, decreasing and strictly convex on $(0,\infty)$ ($f''=2yw(w^2+y^2)^{-2}$), $f(0+)=\frac\pi2$. As $\Gamma(iy)=\Gamma(1+iy)/(iy)$ and $\Gamma(-\frac12+iy)=\Gamma(\frac12+iy)/(-\frac12+iy)$, we have $R_l(2y)=|R_l|e^{-iD_l(y)}$ with
$$D_l=H(\tfrac{l+s}2)+H(\tfrac{l+d-s}2)-H(\tfrac{l-1}2)-H(\tfrac{l+d+1}2),\qquad H(0):=H(1)-\tfrac\pi2,\quad H(-\tfrac12):=H(\tfrac12)-\pi+\arctan2y .\tag{2.7}$$
By (2.6) $D_l(y)\to0$ as $y\to\infty$ for every $l$. For $\alpha+\beta=0$, (2.3) says
$$b_l(\tau)=\frac{C_0\,\alpha}{\pi(s-1)}\,\tau\,|R_l(\tau)|\,\sin D_l(\tfrac\tau2)\qquad(\tau>0).\tag{2.8}$$

**(2.9)** *$D_l>0$ and $D_{l+2}\le D_l$ for $l\ge1$, and $D_2\le D_0$.* Proof: Let $x_2=\frac{l-1}2$, $x_4=\frac{l+d+1}2$ and $x_1,x_3=\frac{l+s}2,\frac{l+d-s}2$. Then $x_2<x_1,x_3<x_4$ and $x_1+x_3=x_2+x_4$. For $l\ge2$ (2.6) gives $D_l=\sum_{k\ge0}[f(k+x_2)+f(k+x_4)-f(k+x_1)-f(k+x_3)]$, all terms are positive by strict convexity, and $D_l-D_{l+2}$ is the term $k=0$. For $l=1$ the same holds with $f(0)=\frac\pi2$. Finally $D_0-D_2=\pi-\big[\arctan2y+f(\tfrac s2)+f(\tfrac{d-s}2)-f(\tfrac{d+1}2)\big]=g(1)+g(s)+g(d-s)-g(d+1)\ge0$ with $g(x)=\arctan\frac x{2y}$, which is concave with $g(0)=0$, hence subadditive. $\square$

Let $\vartheta=\pi-D_0=\arctan2y+H(\frac12)+H(\frac{d+1}2)-H(\frac s2)-H(\frac{d-s}2)$, and
$$F=\psi(\tfrac32)+\psi(\tfrac{d+1}2)-\psi(\tfrac s2)-\psi(\tfrac{d-s}2).$$
As $\operatorname{Re}\psi(-\frac12+iy)=\operatorname{Re}\psi(\frac32+iy)$ (both are $\operatorname{Re}\psi(\frac12+iy)+\frac12/(\frac14+y^2)$),
$$\vartheta(0+)=0,\qquad\vartheta'(y)=\Theta(y):=\operatorname{Re}\big[\psi(\tfrac32+iy)+\psi(\tfrac{d+1}2+iy)-\psi(\tfrac s2+iy)-\psi(\tfrac{d-s}2+iy)\big],\qquad\Theta(0)=F .\tag{2.10}$$

### 2.4 Proof of (ii): the condition is necessary

Let all $b_l\ge0$. We have $R_0(0)<0$, because $\Gamma(-\frac12)<0$, and $R_2(0)>0$. By (2.3) $\pi b_l(0)=(\alpha+\beta)e_l(0)$ with $e_0(0)>0>e_2(0)$. So $\alpha+\beta=0$. By (2.9) $D_2>0$, and $D_2\to0$ as $y\to\infty$; so $\sin D_2>0$ for large $y$, and (2.8) gives $\alpha\ge0$. Let $\alpha>0$. If $F<0$, then by (2.10) $\vartheta<0$ for small $y>0$, so $\sin D_0=\sin\vartheta<0$ and $b_0(\tau)<0$ for small $\tau>0$. So $F\ge0$. $\square$

### 2.5 Proof of (ii): the condition is sufficient

If $\alpha=\beta=0$, there is nothing to prove. Let $\alpha>0$, $\beta=-\alpha$, $F\ge0$. By (2.8) and (2.9) it is enough to show
$$D_0\le\pi\ (\text{that is }\vartheta\ge0)\qquad\text{and}\qquad D_1\le\pi\qquad\text{for all }y>0.\tag{2.11}$$
Indeed, then $D_0\ge D_2\ge0$, and all $D_l\in[0,\pi]$. Let $\sigma=\min(s,d-s)$, $\sigma'=d-\sigma$.

**Case $\sigma\le3$.** By (2.6)
$$\vartheta=\arctan2y-\sum_k\big[f(k+\tfrac12)-f(k+\tfrac\sigma2)\big]+\sum_k\big[f(k+\tfrac{\sigma'}2)-f(k+\tfrac{d+1}2)\big].$$
The last sum is $\ge0$, and as $f$ is decreasing and $\sigma\le3$ the first sum is at most $\sum_k[f(k+\frac12)-f(k+\frac32)]=f(\frac12)=\arctan2y$. So $\vartheta\ge0$. In the same way
$$D_1=\tfrac\pi2+\sum_k\big[f(k+1)-f(k+\tfrac{1+\sigma}2)\big]-\sum_k\big[f(k+\tfrac{1+\sigma'}2)-f(k+\tfrac{d+2}2)\big]\le\tfrac\pi2+f(1)<\pi .$$

**Case $\sigma>3$.** *A formula for $\psi$.* Let $p(u)=\frac\pi2\cosh^{-2}(\pi u)$; its Fourier transform is $\int p(u)e^{-iut}du=\frac{t/2}{\sinh(t/2)}$. For $\operatorname{Re}z>\frac12$ we have $\psi'(z)=\int_0^\infty\frac{te^{-zt}}{1-e^{-t}}dt=\int_0^\infty\frac{t/2}{\sinh(t/2)}e^{-(z-\frac12)t}dt=\int p(u)\frac{du}{z-\frac12+iu}$. Since $\psi(z)-\log z\to0$ as $z\to+\infty$ and $p$ is even,
$$\operatorname{Re}\psi(x+iy)=\frac12\int_{\mathbb R}p(u)\log\big((x-\tfrac12)^2+(y-u)^2\big)du\qquad(x>\tfrac12).\tag{2.12}$$

*$p$ does not increase the number of changes of sign.* As $\frac{t/2}{\sinh(t/2)}=\prod_{j\ge1}(1+\frac{t^2}{4\pi^2j^2})^{-1}$, $p$ is the density of $\sum_jX_j$ with independent $X_j$ with the densities $\frac{\lambda_j}2e^{-\lambda_j|u|}$, $\lambda_j=2\pi j$. For a function $w$ let $Z(w)$ be the largest $k$ such that there are $x_0<\dots<x_k$ with $w(x_{i-1})w(x_i)<0$ for $1\le i\le k$.

**Lemma 2.1.** *If $\rho$ is bounded and uniformly continuous, then $Z(p*\rho)\le Z(\rho)$.*

*Proof.* Convolution with $\frac\lambda2e^{-\lambda|u|}$ is $T_\lambda^+T_\lambda^-$, $T^+_\lambda w(x)=\lambda\int_{-\infty}^xe^{-\lambda(x-a)}w(a)da$, $T_\lambda^-$ its mirror image. Let $w$ be bounded and continuous, and let $q=T_\lambda^+w$ alternate in sign at $x_0<\dots<x_k$. The function $e^{\lambda x}q(x)$ tends to $0$ at $-\infty$ and has the derivative $\lambda e^{\lambda x}w(x)$. So in $(-\infty,x_0)$, $(x_0,x_1)$, …, $(x_{k-1},x_k)$ there are points at which $w$ has the sign of $q(x_0),q(x_1),\dots,q(x_k)$. Hence $Z(q)\le Z(w)$. So the claim holds for the density $p_J$ of $X_1+\dots+X_J$. As $J\to\infty$, $\sum_{j>J}X_j\to0$ in probability, so $p_J*\rho\to p*\rho$ uniformly, and a finite pattern of signs of $p*\rho$ occurs for $p_J*\rho$ with large $J$. $\square$

*$\Theta\ge0$.* As $\frac s2,\frac{d-s}2>\frac12$, (2.12) gives $\Theta=p*\rho$ with
$$\rho(v)=\frac12\log\frac{(4+Z)(d^2+Z)}{((s-1)^2+Z)((d-s-1)^2+Z)},\qquad Z=4v^2 .$$
Numerator minus denominator is $aZ+a_0$ with $a=2+2d+2s(d-s)>0$. So either $\rho\ge0$ on $\mathbb R$, and then $\Theta\ge0$; or $\rho<0$ on an interval $(-v_0,v_0)$ and $\rho>0$ for $|v|>v_0$, so $Z(\rho)=2$. In the second case $\rho$ is bounded, and $\rho(v)\ge c\,v^{-2}$ for $|v|\ge2v_0+1$; since $p$ decays exponentially, $\Theta(y)>0$ for all large $|y|$. Suppose first $F=\Theta(0)>0$. If $\Theta(y_1)<0$ for some $y_1>0$, then the even function $\Theta$ has the signs $+,-,+,-,+$ at $-Y,-y_1,0,y_1,Y$ for large $Y$, so $Z(\Theta)\ge4>Z(\rho)$, which contradicts Lemma 2.1. So $\Theta\ge0$. If $F=0$, replace $(\sigma,\sigma')$ by $(\sigma-\varepsilon,\sigma'+\varepsilon)$ with the same $d$: by strict concavity of $\psi$ this makes $F>0$. So $\Theta_\varepsilon\ge0$, and $\Theta\ge0$ in the limit.

By (2.10) $\vartheta$ is nondecreasing and $\vartheta\ge0$. This is the first part of (2.11).

*$D_1<D_0$.* Let $E=D_0-D_1$. By (2.7) and as $\operatorname{Re}\psi(iy)=\operatorname{Re}\psi(1+iy)$, (2.12) gives
$$E'=\operatorname{Re}\big[\psi(1+iy)+\psi(\tfrac{d+2}2+iy)-\psi(\tfrac{1+s}2+iy)-\psi(\tfrac{1+d-s}2+iy)\big]-\Theta(y)=\frac12\int p(u)\log\frac{N(4(y-u)^2)}{N_1(4(y-u)^2)}du,$$
$$N(Z)=(1+Z)((d+1)^2+Z)((s-1)^2+Z)((d-s-1)^2+Z),\qquad N_1(Z)=(4+Z)(d^2+Z)(s^2+Z)((d-s)^2+Z).$$
We show $N<N_1$ for $Z\ge0$ by comparing coefficients; write $\bar s=d-s$, so $s,\bar s>3$. *$Z^3$:* $1+(d+1)^2+(s-1)^2+(\bar s-1)^2=4+d^2+s^2+\bar s^2$, equal. *$Z^2$:* as the sums are equal, compare the sums of the squares of the four roots: the one for $N$ minus the one for $N_1$ is $12s\bar sd+6(d^2+s^2+\bar s^2)-12>0$, so the coefficient of $N$ is smaller. *$Z^1$ and $Z^0$:* $(d+1)(s-1)(\bar s-1)=ds\bar s-(d^2-s\bar s-1)$ and $d^2-s\bar s-1=s^2+\bar s^2+s\bar s-1>0$, so $(d+1)^2(s-1)^2(\bar s-1)^2<d^2s^2\bar s^2$; moreover $(d+1)^2\le4d^2$. So each product of three or four constants for $N$ is smaller than the corresponding one for $N_1$. Hence $N<N_1$, $E'<0$, and $E(\infty)=0$ gives $E>0$. So $D_1<D_0\le\pi$. $\square$

**Remark (good pairs).** $F$ is strictly decreasing in $\sigma$ and in $\sigma'$ (as functions of two variables, $d=\sigma+\sigma'$), $F>0$ for $\sigma\le3$, and $F(4,11)=0.018$, $F(4,12)=-0.012$, $F(5,7)=0.023$, $F(5,8)=-0.050$, $F(6,6)=-0.016$. So for integers $F\ge0$ is the definition of a good pair in the statements file. For $s=n$ the kernel $\mathsf B$ of [P, (5.1)] is $(n-1)\mathsf K_{1,-1}$; so 1(ii) contains the positivity in [P, Proposition 5.1(i)].

## 3. Statement 2

**Lemma 3.1 (products).** *Let $2\le n-1<d-1$, and let $\nu\in\mathcal R(d,n,c_0,C_0)$ be invariant under the translations by $te_d$, $t\in\mathbb R$. Then $\nu=\nu'\otimes\mathcal L^1$ on $\mathbb R^{d-1}\times\mathbb R$, $\nu'\in\mathcal R(d-1,n-1,c_0',C_0')$ with some constants, and $u_\nu(z,t)=c_*u_{\nu'}(z)+\text{const}$, $c_*=\int_{\mathbb R}(1+\tau^2)^{-(n+1)/2}d\tau$.*

*Proof.* The product structure is clear. For $z\in\operatorname{supp}\nu'$ let $B'(z,r)$ be the ball in $\mathbb R^{d-1}$. From $B((z,0),r)\subset B'(z,r)\times(-r,r)\subset B((z,0),\sqrt2r)$ we get $\frac12c_0r^{n-1}\le\nu'(B'(z,r))\le2^{n/2-1}C_0r^{n-1}$. Let $K'(z)=z|z|^{-n}$ be the kernel for the pair $(n-1,d-1)$, and $K_h$ the first $d-1$ components of $K$. Then
$$\int_{\mathbb R}K_h(z,r)\,dr=c_*K'(z)\qquad(z\ne0).\tag{3.1}$$
Let $f$ be a Lipschitz function on $\mathbb R^{d-1}$ with compact support in $B'_{N/2}$, $g$ a Lipschitz function on $\mathbb R$ with compact support and $\int g=1$, $\varphi(z,t)=f(z)g(t)$, and let $x=(z_0,0)\notin\operatorname{supp}\nu$. We use [P, (2.3)] for $\nu$, $\varphi$ and $G_M=B'_N\times(-M,M)$, and let $M\to\infty$; the right side of (2.3) does not depend on $M$.
*First term.* $\int\varphi\,d\nu\int_{G_M}K_h(x-\cdot)d\nu\to c_*\int f\,d\nu'\int_{B'_N}K'(z_0-w)d\nu'(w)$ by (3.1) and dominated convergence, because $|z_0-w|\ge c>0$ on $\operatorname{supp}\nu'$.
*Second term.* The integrand of $I_{G_M}(\varphi)$ is at most $C\frac{|z-w|\,(|z-w|+|t-r|)}{(|z-w|^2+(t-r)^2)^{(n+1)/2}}$ in the first $d-1$ components, and it vanishes if $t,r\notin\operatorname{supp}g$. The integral over $|t-r|\le1$ is at most $C|z-w|^{2-n}(1+|\log|z-w||)$, and for $|t-r|>1$ the integrand is at most $C|z-w||t-r|^{-n-1}$. Both are integrable with respect to $\nu'\otimes\nu'$ on $B'_N\times B'_N$, since $\nu'$ has dimension $n-1$. So we may pass to $M=\infty$ and integrate first over $t,r$: by (3.1) the limit is $\frac{c_*}2\iint_{B'_N\times B'_N}K'(z-w)(f(w)-f(z))d\nu'd\nu'$.
*Third term.* $|K(x-y)-K(\xi-y)|\le C|y|^{-n-1}$ for $\xi\in\operatorname{supp}\varphi$ and $y\notin G_M$, $N$ large. So the part of $\mathbb R^d\setminus G_M$ with $|w|<N$ contributes $o(1)$, and by (3.1) the rest gives $c_*\int f(\zeta)\int_{|w|\ge N}[K'(z_0-w)-K'(\zeta-w)]d\nu'(w)d\nu'(\zeta)$.
Altogether, if $P'_{z_0}(f)$ is the right side of (2.3) for $\nu'$, $f$ and $G=B'_N$, then
$$(\nabla u_\nu)_h(z_0,0)\int f\,d\nu'=c_*P'_{z_0}(f)\tag{3.2}$$
for all $f$ and all $z_0\notin\operatorname{supp}\nu'$ (such points exist, since $n-1<d-1$). If $\int f\,d\nu'=0$, then $P'_{z_0}(f)=0$; and in this case $P'_{z_0}(f)$ is the pairing $\langle R'(f\nu'),1\rangle_{\nu'}$ of [P, (1.2)] for every AD-regular measure $\nu'$: the first term is $0$, and in the third term $\int f(\zeta)K'(z_0-w)d\nu'(\zeta)=0$ for every $w$, while $-K'(\zeta-w)=K'(w-\zeta)$. So $\nu'$ is reflectionless. Now (3.2) and (2.3) for $\nu'$ give $\nabla_zu_\nu(\cdot,0)=c_*\nabla u_{\nu'}$ off $\operatorname{supp}\nu'$, and $u_\nu$ does not depend on $t$ by [P, Section 2.2(d)]. $\square$

**Proof of Statement 2.** $\Sigma$ is closed and invariant under dilations, so $0\in\Sigma$. By [P, Lemma 5.3], which holds for all pairs, $u=u(0)$ on $\Sigma$.

*$S(\mu)\subset\{0\}$.* Suppose $x\in S(\mu)$, $x\ne0$. By [P, Lemma 2.3(i)] there is a blow-up $\nu=\lim\mu_{x,s_j}$ that is not flat. As $\mu$ is conical, $\mu_{x,s}(A+\tau x)=\mu_{x,s'}(A)$ with $s'=s/(1+s\tau)$; so $\nu$ is invariant under translations by $\tau x$, $\tau\in\mathbb R$. The potential $u_\nu$ with $u_\nu(0)=0$ is the locally uniform limit of $(u(x+s_j\cdot)-u(x))/s_j$, and every point of $\operatorname{supp}\nu$ is a limit of points $y_j$ with $x+s_jy_j\in\Sigma$, where $u(x+s_jy_j)=u(x)$. So $u_\nu=0$ on $\operatorname{supp}\nu$. Rotate so that $x$ is parallel to $e_d$. By Lemma 3.1 $\nu=\nu'\otimes\mathcal L^1$, $\nu'\in\mathcal R(d-1,n-1,\cdot,\cdot)$, and $u_{\nu'}$ is constant on $\operatorname{supp}\nu'$. As $(n-1,d-1)$ is good, [P, Theorem 3(i)] with a constant $\ell$ shows that $\nu'$ is flat. So $\nu$ is flat, a contradiction.

*$0\in S(\mu)$.* All $\mu_{0,r}$ are equal to $\mu$. If $0$ were regular, then $\mu$ would be flat by [P, Lemma 2.3(i)]. $\square$

## 4. Statement 3

Let $M=\Sigma\setminus\{0\}$. It is a nonempty $C^2$ submanifold of dimension $n$, closed in $\mathbb R^d\setminus\{0\}$ and invariant under dilations. For $x\in M$ let $P_x$ be its tangent space. We consider $\mu$ as a measure in $\mathcal R(d+1,n,c_0,C_0)$, as in [P, Section 3.2]; let $\widetilde u$ be its potential on $\mathbb R^{d+1}$ with $\widetilde u(0)=0$. Then $\widetilde u(x,0)=u(x)$ is the potential on $\mathbb R^d$, and $\widetilde u$ is smooth off $\Sigma\times\{0\}$ and Lipschitz with a constant $\Lambda$. As $\mu_{0,\lambda}=\mu$, $\widetilde u(\lambda X)=\lambda\widetilde u(X)$ for $\lambda>0$ [P, Section 2.2(a)].

On the $(n+1)$-dimensional $C^2$ cone $\mathcal C=M\times(0,\infty)$ let $v(x,s)=\widetilde u(x,s)$, and let $\mathsf L=\Delta_M+\partial_s^2$ be its Laplacian.

*Equation.* For a $C^2$ function $F$ on $\mathbb R^d$, $\Delta_M(F|_M)(x)=\operatorname{tr}_{P_x}D^2F(x)+\mathbf h(x)\cdot\nabla F(x)$, where $\mathbf h$ is the mean curvature vector (write $M$ near $x$ as a graph over $P_x$ with vanishing first derivatives at $x$). By hypothesis $\mathbf h=0$. With [P, (2.7) and (3.1)] in $\mathbb R^{d+1}$ for the $(n+1)$-dimensional space $P_x\oplus\mathbb Re_{d+1}$
$$\mathsf Lv(x,s)=\operatorname{tr}_{P_x\oplus\mathbb Re_{d+1}}D^2\widetilde u(x,s)=g(x,s):=(n+1)\int\frac{|(x-y)_{P_x^\perp}|^2}{(|x-y|^2+s^2)^{(n+3)/2}}d\mu(y)\ge0 .\tag{4.1}$$

*Boundary values.* By [P, Lemma 5.3] $u=u(0)=0$ on $\Sigma$. So $|v(x,s)|\le\Lambda s$, and $|\nabla v|\le\Lambda$.

*Comparison with the function $s$.* We have $\mathsf Ls=0$. Let $r=(|x|^2+s^2)^{1/2}$, $0\le\chi\in C_c^\infty(0,\infty)$, let $\kappa_\varepsilon(s)$ be $0$ for $s\le\varepsilon$, $1$ for $s\ge2\varepsilon$ and $|\kappa_\varepsilon'|\le C/\varepsilon$, and let $\lambda_\eta(|x|)$ be $0$ for $|x|\le\eta$, $1$ for $|x|\ge2\eta$ and $|\lambda_\eta'|\le C/\eta$ (all smooth). The function $\chi(r)\kappa_\varepsilon\lambda_\eta$ has compact support in $\mathcal C$. By the divergence theorem
$$\int_{\mathcal C}\chi\kappa_\varepsilon\lambda_\eta\,s\,g\,d\mathcal H^{n+1}=\int_{\mathcal C}\chi\kappa_\varepsilon\lambda_\eta(s\,\mathsf Lv-v\,\mathsf Ls)=-\int_{\mathcal C}\nabla(\chi\kappa_\varepsilon\lambda_\eta)\cdot(s\nabla v-v\nabla s).$$
Since $v$ and $s$ are homogeneous of degree $1$, $\nabla r\cdot(s\nabla v-v\nabla s)=s\,\frac vr-v\,\frac sr=0$; so the part with $\nabla\chi$ vanishes. Moreover $|s\nabla v-v\nabla s|\le2\Lambda s$. The part with $\nabla\kappa_\varepsilon$ is at most $C\varepsilon\cdot\varepsilon^{-1}\cdot\mathcal H^{n+1}(\{\varepsilon<s<2\varepsilon,\ r\in\operatorname{supp}\chi\})\le C\varepsilon$, and the part with $\nabla\lambda_\eta$ is at most $C\eta^{-1}\mathcal H^{n+1}(\{\eta<|x|<2\eta,\ r\in\operatorname{supp}\chi\})\le C\eta^{n-1}$. As $n\ge2$, both tend to $0$. So $\int_{\mathcal C}\chi\,s\,g=0$ for every $\chi$, and $g=0$ on $\mathcal C$, since $g$ is continuous and nonnegative.

*End.* Let $x\in M$. By (4.1) $(x-y)_{P_x^\perp}=0$ for $\mu$-almost every $y$, so $\Sigma\subset x+P_x$, an $n$-plane. By (F5) $\mu$ is flat. $\square$

## 5. Statement 4

Let $(n,d)$ be good. $C$ depends only on $d,n,c_0,C_0$. Put $h_b=h_{0,b,1}$; it is $1$ on $[0,b]$, $0$ outside $[-1,b+1]$. By [P, Lemma 5.2] for $\mu_{x,1}$, [P, (5.6)] with $L=1$ and $\int|h_b'|^2=2$,
$$F_x(b)=-2(n-1)\int h_b(\log|y-x|)^2\,\frac{u(y)-u(x)}{|y-x|^{n+1}}\,d\mu(y)+O(C)\qquad(x\in\Sigma,\ b\ge0).\tag{5.a}$$

**(a)** Let $0\le b\le b'$ and $g=h_{b'}-h_b$. This is a Lipschitz function with values in $[0,1]$ and support in $[b,b'+1]$. By [P, Proposition 5.1(i)] $\mathcal Q_x[g]\ge0$, so $F_x(b')=\mathcal Q_x[h_b+g]\ge F_x(b)+2\mathcal Q_x(h_b,g)$ with the polarized form. Let $S_i=\{e^i\le|y-x|<e^{i+1}\}$. By [P, (5.2) and (2.1)] $\iint_{S_i\times S_j}|\mathsf B(y-x,z-x)|d\mu d\mu\le Ce^{-|i-j|}$. So $|\mathcal Q_x(h_b,g)|\le C\sum_{i\le b+1}\sum_{j\ge b-1}e^{-|i-j|}\le C$. This is the first claim.
If $F_x(b)$ does not tend to $\infty$, there are $b_j\to\infty$ with $F_x(b_j)$ bounded (the form is nonnegative). By [P, Lemma 5.4(ii)] every blow-down of $\mu$ at $x$ is conical, by [P, Theorem 3(ii)] it is flat, and then $\mu$ is flat [P, Section 2.1, after (F7)], a contradiction. $\square$

**(b)** Let $b\ge0$, $L=e^{b+1}$, $m(R)=\mu(B_R)$. There are arbitrarily large $R$ with $m(R)-m(R-L)\le m(R)/(b+2)$; otherwise $m(R_0+kL)\ge(1-\frac1{b+2})^{-k}m(R_0)$ for some $R_0$ and all $k$, which contradicts $m(R)\le C_0R^n$. Fix such an $R$. If $h_b(\log|y-x|)\neq0$, then $e^{-1}\le|y-x|\le L$, and the integrand in (5.a) is at most $\Lambda|y-x|^{-n}$. So all integrals converge absolutely. The function $h_b(\log|y-x|)^2(u(y)-u(x))|y-x|^{-n-1}$ is antisymmetric in $(x,y)$, so its integral over $B_R\times B_R$ is $0$. For $x\in B_R$, $y\notin B_R$ it vanishes unless $x\in B_R\setminus B_{R-L}$. Hence by (5.a)
$$\int_{B_R}F_x(b)d\mu(x)\le C\int_{B_R\setminus B_{R-L}}\int_{e^{-1}\le|y-x|\le L}\frac{d\mu(y)}{|y-x|^n}d\mu(x)+C\,m(R)\le C(b+2)\big(m(R)-m(R-L)\big)+C\,m(R)\le C\,m(R),$$
with $C$ independent of $b$. $\square$

**(c)** Suppose that the integral is finite for some $x\in\Sigma$ and $l\in\mathbb R^d$, and let $q(y)=u(y)-u(x)-l\cdot(y-x)$. By (5.a)
$$F_x(b)\le2(n-1)\int h_b^2\,\frac{\max(0,-q(y))}{|y-x|^{n+1}}d\mu(y)-2(n-1)\,l\cdot\int h_b(\log|y-x|)^2K(y-x)d\mu(y)+C .$$
The first integral is at most the assumed finite integral plus $\int_{e^{-1}\le|y-x|\le1}(\Lambda+|l|)|y-x|^{-n}d\mu\le C(1+|l|)$. The sets $\{y:h_b(\log|y-x|)^2>\tau\}$, $0<\tau<1$, are annuli with centre $x$, so by (F3) the second integral is at most $C$ in norm. So $F_x(b)$ is bounded for $b\ge0$, which contradicts (a). $\square$

## 6. Remarks

1. Statement 1(ii): for $\alpha=-\beta>0$ the proof shows that $F\ge0$ is equivalent to $b_0\ge0$ alone; the obstruction sits in the radial part at low frequencies. The two steps that need an idea are Lemma 2.1 (the logistic density is a Pólya frequency function, so $\operatorname{Re}\psi$-differences have few changes of sign) and the comparison of the degrees $0$ and $1$.
2. Statement 2 with Statement 3: if $(n-1,d-1)$ is good, a conical measure in $\mathcal R(d,n,c_0,C_0)$ that is not flat has a cone over a compact $(n-1)$-dimensional $C^1$ submanifold of $S^{d-1}$ as support, and this cone is not a minimal submanifold of class $C^2$. For $n=4$ all pairs are covered, since $(3,d-1)$ is always good.
3. Statement 4 is a statement about measures that perhaps do not exist; (a)–(c) use positivity of the form only through [P, Proposition 5.1(i)], Lemma 5.4 and Theorem 3(ii).
4. In (b) the constant $C$ does not depend on $b$, but $R$ does.

## 7. Numerical tests (evidence only)

- (2.3) against quadrature of the kernel: see Section 2.2.
- Phases on a grid of 2419 pairs $(s,d)$, $2\le d\le300$, real $s$: (2.9), the monotonicity of $\vartheta$ and (2.11) hold in all 1081 cases with $F\ge0$; $\max D_0>\pi$ in all 1338 cases with $F<0$; $D_1<D_0$ whenever $d-s\ge1$.
- (2.12) at four points: ten digits. The signs of the coefficients of $N_1-N$: 200000 random pairs.
- (4.1) with $\mu=\mathcal H^3$ on the minimal cone $x_1^2+x_2^2=x_3^2+x_4^2$ in $\mathbb R^4$ (not flat, not reflectionless), $s=0.7$: left side $10.7323$, right side $10.7322$. So the equation holds for minimal cones in general, and flatness comes from $u=0$ on $\Sigma$.

## 8. Literature (searched after the proofs were written)

I found none of the four statements. Close in method to Statement 1: the positivity of a quadratic form of the Riesz transforms by spherical harmonics and the Mellin transform (A. Balodis, A. Córdoba, *An inequality for Riesz transforms implying blow-up for some nonlinear and nonlocal transport equations*, Adv. Math. 2007), a different form. That the symmetrized Riesz kernels of dimension $>1$ change sign is classical (H. Farag; L. Prat). For Statements 2–4 the question of Jaye and Nazarov is open for $2\le n\le d-2$ (survey of Tolsa, ICM 2026, Question 4.10), and I found nothing on conical reflectionless measures. **Verdict:** new as far as I can tell. No result from a copy of this repository appeared in the searches.
