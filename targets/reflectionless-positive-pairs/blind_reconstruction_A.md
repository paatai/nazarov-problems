Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of `blind_statements_A.md` (N051, N052(b))

Tuesday 22 December 2026, times in Pacific time. **Version 2, for the statements file of 08:26**, md5 d0fb618cdb617aee82ed0a2beeb22f27. Started 08:36; this version 08:59.
Version 1 (08:21) belongs to the first statements file, md5 8b9fde42509dbb1eea4aca5492824d78. A copy is `code_blind_A/report_version_1.md`, md5 05aed6d32ff84c527c9fe09cb7c4d883. Section 10 lists the changes and corrects four remarks of version 1.

## 1. Verdicts

| Statement (new file) | Verdict | Compared with the first file | Used |
|---|---|---|---|
| 1(i), (ii) kernels | **VALID** | same statement | nothing from [P] |
| 2 cones, $(n-1,d-1)$ good | **VALID** | same statement | [P]: Sections 2.1, 2.2, Lemma 2.3(i), Lemma 5.3; Theorem 3(i) for $(n-1,d-1)$ |
| 3(a) stationary weight on a part of a level set of $u$ | **VALID** | new | [P]: Section 2, (3.1), Section 3.2; monotonicity formula |
| 3(b) stationary weight on $\Sigma$ | **VALID** | new; contains the old Statement 3 | 3(a); [P]: (3.2), (3.4) |
| 3(c) lower bound for the first variation at $S$ | **VALID** | new | 3(b); [P]: (F1), (F2), (F7), Lemma 2.3 |
| 3(d) small first variation at infinity | **VALID** | new | 3(b); [P]: Section 2 |
| 4(a) finite first variation | **VALID** | new | 3(b), 3(c); [P]: (F2), (F3), (F5), Lemma 2.3(iii); differentiation of Radon measures |
| 4(b) mean curvature and boundary | **VALID** | new | 4(a), 3(c), 3(d) |
| 5(a), (b), (c) good pairs | **VALID** | old Statement 4; (c) is written differently | [P]: Proposition 5.1(i), Lemmas 5.2, 5.4(ii), Theorem 3(ii), (F3), (5.2), (5.6) |

No correction of a statement is necessary. Statements 3 and 4 hold for all pairs $2\le n<d$; no quadratic form is used there.

**What I read.** Both versions of `blind_statements_A.md`, the rules, and `paper/reflectionless-higher-codimension/main.tex` = [P] (md5 6c44dd35d8df12f56497da89d95ffb22). I did not list the target folder or open any other file in it (in particular not the text of the constructor), no other target or sheet on reflectionless measures, and no git history. After the proofs were written I searched the web (Section 9). Numbers of theorems and formulas with [P] refer to that paper; (F1)–(F7) are the facts in its Section 2.1.

## 2. Statement 1 (unchanged)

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

*Proof.* The classical formula for Riesz potentials (apply twice the formula for the Fourier transform of $|z|^{-a}Y(z/|z|)$, Stein, *Singular Integrals*, Ch. III, §3): if $Y$ has degree $l$, $0<\lambda<d$, $0<\operatorname{Re}a<d$, $\operatorname{Re}a+\lambda>d$, then
$$\int|y-z|^{-\lambda}|z|^{-a}Y(\tfrac z{|z|})dz=\pi^{\frac d2}\frac{\Gamma(\frac{d-\lambda}2)}{\Gamma(\frac\lambda2)}\cdot\frac{\Gamma(\frac{l+d-a}2)\Gamma(\frac{l+a+\lambda-d}2)}{\Gamma(\frac{l+a}2)\Gamma(\frac{l+2d-a-\lambda}2)}\,|y|^{d-\lambda-a}Y(\tfrac y{|y|}).\tag{2.4}$$
With $\lambda=s-1$ and $a=d-s+i\tau$ this gives, for $1<\operatorname{Re}(i\tau)<s$,
$$\Phi*\big(|z|^{s-d-i\tau}Y\big)=e_l(\tau)\,|y|^{1-i\tau}Y,\qquad\nabla_y\text{ of it}=\int K(y-z)|z|^{s-d-i\tau}Y\,dz .\tag{2.5}$$

For a rotation invariant kernel $\kappa(y,z)$, homogeneous of degree $-2s$, define $\kappa_l(t)$ by $\int\kappa(\omega,e^t\omega')e^{st}Y(\omega')d\omega'=\kappa_l(t)Y(\omega)$. In polar coordinates $\int\kappa(y,z)|z|^{s-d-i\tau}Y(\frac z{|z|})dz=|y|^{-s-i\tau}Y(\frac y{|y|})\int\kappa_l(t)e^{-i\tau t}dt$ if the integral converges absolutely. Suppose that $\kappa_l$ is locally integrable and equals a finite sum of exponentials $A_je^{\mu_jt}$ plus $O(e^{-|t|})$ at $+\infty$, and the same (with other exponentials) at $-\infty$. Then $M_+=\int_0^\infty\kappa_le^{-i\tau t}dt$, defined for large $\operatorname{Re}(i\tau)$, continues meromorphically to $\operatorname{Re}(i\tau)>-1$, and $M_-=\int_{-\infty}^0\kappa_le^{-i\tau t}dt$, defined for $\operatorname{Re}(i\tau)\ll0$, continues meromorphically to $\operatorname{Re}(i\tau)<1$. Let $M[\kappa](\tau)=M_++M_-$ for $|\operatorname{Re}(i\tau)|<1$. $M$ is linear; $M[\kappa]=\int\kappa_le^{-i\tau t}dt$ if $\kappa_l=O(e^{-|t|})$; and $M[\kappa]=0$ if $\kappa_l=Ae^{\mu t}$ on all of $\mathbb R$. If moreover $\kappa_l=O(e^{-s|t|})$ at $-\infty$ (recall $s>1$), then $M_-$ converges for $\operatorname{Re}(i\tau)<s$; so if $\int\kappa_le^{-i\tau t}dt$ converges absolutely in the strip $1<\operatorname{Re}(i\tau)<s$, then $M[\kappa]$ is its meromorphic continuation from this strip.

Write $\mathsf K=\alpha(\kappa^1+\kappa^{1*})+\beta(\kappa^2+\kappa^{2*})+(\text{pure terms})$ with $\kappa^1=K(y)\cdot K(y-z)$, $\kappa^2=|y|^{-s-1}\Phi(y-z)$, $\kappa^*(y,z)=\kappa(z,y)$. The pure terms are multiples of $|y|^{-s-1}\Phi(z)$, $|z|^{-s-1}\Phi(y)$, $K(y)\cdot K(z)$; for them $\kappa_l$ is a multiple of $e^t$, $e^{-t}$, $1$, so $M=0$. For $\kappa^1$, $\kappa^2$ the function $\kappa_l$ is $O(e^{-s|t|})$ at $-\infty$ and a combination of $e^t$, $1$ plus $O(e^{-t})$ at $+\infty$ (Taylor's formula); it is locally integrable as $s<d$. In the strip $1<\operatorname{Re}(i\tau)<s$ (2.5) gives the transforms: $e_l(\tau)$ for $\kappa^2$, and $|y|^{s+i\tau}\,|y|^{-s-1}\,y\cdot\nabla(e_l|y|^{1-i\tau}Y)=(1-i\tau)e_l(\tau)Y$ for $\kappa^1$. As $\kappa^*_l(t)=\kappa_l(-t)$, $M[\kappa^*](\tau)=M[\kappa](-\tau)$. So
$$2\pi b_l(\tau)=\alpha\big[(1-i\tau)e_l(\tau)+(1+i\tau)e_l(-\tau)\big]+\beta\big[e_l(\tau)+e_l(-\tau)\big],$$
and $e_l(-\tau)=\overline{e_l(\tau)}$ for real $\tau$. $\square$

(Numerical test: Section 8.)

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

**Remark (good pairs).** $F$ is strictly decreasing in $\sigma$ and in $\sigma'$ (as functions of two variables, $d=\sigma+\sigma'$), $F>0$ for $\sigma\le3$, and $F(4,11)=0.018$, $F(4,12)=-0.012$, $F(5,7)=0.023$, $F(5,8)=-0.050$, $F(6,6)=-0.016$. So for integers $F\ge0$ is the definition of a good pair in the statements file. For $s=n$ the kernel $\mathsf B$ of [P, (5.1)] is $(n-1)\mathsf K_{1,-1}$; so 1(ii) gives $\mathcal Q_x[h]\ge0$ of [P, Proposition 5.1(i)] for bounded densities, and by mollification for the measures $h\mu$ there.

## 3. Statement 2 (unchanged)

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

## 4. Statement 3 (new)

**Conventions for Sections 4 and 5.** $C,c>0$ depend only on $d,n,c_0,C_0,c_1,C_1$. $G(d,n)$ is the set of linear $n$-planes in $\mathbb R^d$, and $|Q-Q'|$ is the norm of the difference of the orthogonal projections to $Q$, $Q'$. We have $\mathcal H^n(S)=0$ [P, Lemma 2.4(i)]. A weighted set $V=\varpi\mathcal H^n\llcorner G$ is identified with the measure $F\mapsto\int F(x,T_x)dV(x)$ on $\mathbb R^d\times G(d,n)$, and *convergence as varifolds* is weak convergence of these measures. As $\mathcal H^n\llcorner\Sigma\le C\mu$, $V(B(x,r))\le Cr^n$ for all $x\in\mathbb R^d$, $r>0$. Let $V_{x,r}=\varpi(x+r\,\cdot)\mathcal H^n\llcorner r^{-1}(G-x)$; this is a weighted subset of $\operatorname{supp}\mu_{x,r}$, and $\delta V_{x,r}(Z)=r^{1-n}\delta V(Z(\frac{\cdot-x}r))$. So
$$|\delta V_{x,r}|(O)=r^{1-n}|\delta V|(x+rO)\qquad(O\text{ open}).\tag{4.1}$$

### 4.1 Compactness of weighted supports

**Lemma 4.1.** *Let $\mu_j\to\mu$ in $\mathcal R$, and let $\varpi_j:\Sigma_j\to[c_1,C_1]$ be weights, $V_j=\varpi_j\mathcal H^n\llcorner\Sigma_j$.*
*(i) If $x\in\Sigma\setminus S(\mu)$, $y_j\in\Sigma_j$ and $y_j\to x$, then $T_{y_j}\Sigma_j\to T_x\Sigma$.*
*(ii) For a subsequence there is a weight $\varpi:\Sigma\to[c_1,C_1]$ with $V_j\to V=\varpi\mathcal H^n\llcorner\Sigma$ as varifolds. So $\delta V_j(Z)\to\delta V(Z)$ for $Z\in C^1_c$, and $|\delta V|(O)\le\liminf_j|\delta V_j|(O)$ for open $O$.*

*Proof.* (i) By [P, Lemma 2.3(iii)] $y_j\notin S(\mu_j)$ for large $j$. Let $P=T_x\Sigma$, let $\varepsilon'>0$ be small and $\varepsilon,\delta$ as in (F7). By [P, Lemma 2.3(ii)] $r^{-n-2}\int_{B(x,r)}\operatorname{dist}(y,x+P)^2d\mu\to0$ as $r\to0$. So we can fix $r$ such that for all large $j$
$$r^{-n-2}\int_{B(y_j,r)}\operatorname{dist}(y,y_j+P)^2d\mu_j(y)\le\min(\varepsilon,\delta^{(n+2)/2}\varepsilon')^2 .$$
By (F7) $E_{\mu_j}(y_j,s)\le\varepsilon'(s/(\delta r))^{1/2}$ for $s\le\delta r$. Let $Q(s)$ be the direction of an optimal plane for $E_{\mu_j}(y_j,s)$. The second part of (F7), on $B(y_j,\frac s2)$ and on $B(y_j,\delta r)$, gives $|Q(s)-Q(\frac s2)|\le C\varepsilon'(s/(\delta r))^{1/2}$ and $|Q(\delta r)-P|\le C\varepsilon'$; and $Q(s)\to T_{y_j}\Sigma_j$ as $s\to0$, because $y_j$ is regular. We add these inequalities and get $|T_{y_j}\Sigma_j-P|\le C\varepsilon'$ for large $j$.

(ii) Let $x\in\Sigma\setminus S(\mu)$ and take $\varrho,\Delta,g_j,g$ from [P, Lemma 2.3(iii)]. Let $G_j(p)=p+g_j(p)$, $G(p)=p+g(p)$, with Jacobians $J_j$, $J$. For $F\in C_c(B(x,\varrho)\times G(d,n))$
$$\int F\,dV_j=\int_\Delta F\big(G_j(p),T_{G_j(p)}\Sigma_j\big)J_j(p)\,\varpi_j(G_j(p))\,dp .$$
If $G(p)\in B(x,\varrho)$, then $T_{G_j(p)}\Sigma_j\to T_{G(p)}\Sigma$ by (i), hence $J_j(p)\to J(p)$; for the other $p$ the integrand is $0$ for large $j$. So the factor in front of $\varpi_j\circ G_j$ converges pointwise and boundedly, and $\varpi_j\circ G_j$ converges weak-$*$ in $L^\infty(\Delta)$ along a subsequence, to a function with values in $[c_1,C_1]$. This is the claim in $B(x,\varrho)$. Countably many such balls cover $\Sigma\setminus S(\mu)$; take a diagonal sequence. For $F\in C_c(\mathbb R^d\times G(d,n))$ and $\eta>0$ the compact $\mu$-null set $S(\mu)\cap\operatorname{supp}F$ has a bounded open neighbourhood $\mathcal N$ with $\mu(\overline{\mathcal N})<\eta$; so $V_j(\mathcal N)\le C\eta$ for large $j$, and by (F2) the rest of $\Sigma_j\cap\operatorname{supp}F$ is covered by finitely many of the balls. $\square$

### 4.2 Proof of (a)

Let $V=\varpi\mathcal H^n\llcorner G$ be as in (a), and let $u=0$ on $G$. For $\mathcal H^n$-almost every $x_0\in G$ we have $r^{-n}V(B(x_0,r))\to\omega_n\varpi(x_0)$ as $r\to0$. Fix such a point and let $x_0=0$. By the monotonicity formula for the stationary varifold $V$
$$V(B(0,r))\ge\omega_nc_1r^n\qquad\text{for all }r>0.\tag{4.2}$$

*The potential on $\mathbb R^{d+1}$.* Let $\widetilde u$ be the potential of $\mu$ on $\mathbb R^{d+1}$ with $\widetilde u(x,0)=u(x)$ [P, Section 3.2]; it has a Lipschitz constant $\Lambda=C$ and is smooth for $s\ne0$. By [P, (2.7), (3.1)] in $\mathbb R^{d+1}$ and by the last component of [P, (2.3)] in $\mathbb R^{d+1}$, for $x\in\mathbb R^d$, $s>0$, $T\in G(d,n)$
$$\operatorname{tr}_TD_x^2\widetilde u+\partial_s^2\widetilde u=g(x,T,s):=(n+1)\int\frac{|(x-y)_{T^\perp}|^2}{(|x-y|^2+s^2)^{\frac{n+3}2}}d\mu(y)\ge0,\qquad\partial_s\widetilde u=\int\frac{s\,d\mu(y)}{(|x-y|^2+s^2)^{\frac{n+1}2}}>0.\tag{4.3}$$
So $sg\le C$, and $0<\widetilde u(x,s)\le\Lambda s$ for $x\in G$, $s>0$.

*Notation.* $M=V\otimes ds$ on $\mathbb R^d\times(0,\infty)$, $\mathbf x=(x,s)$, $\rho=|\mathbf x|$, $T'=T_x\oplus\mathbb Re_{d+1}$, $\mathbf x'$ is the projection of $\mathbf x$ to $T'$; so $|\mathbf x|^2-|\mathbf x'|^2=|x_{T_x^\perp}|^2$. Let $Y=(Y_1,Y_2)$ be a $C^1$ field on $\mathbb R^d\times(0,\infty)$ with bounded support, $\operatorname{div}_{T'}Y\in L^1(M)$ and $\sup_{x\in G}|Y_2(x,s)|\to0$ as $s\to0$. Then
$$\int\operatorname{div}_{T'}Y\,dM=0,\tag{4.4}$$
because $\delta V(Y_1(\cdot,s))=0$ for each $s>0$, and $\int_{s>\varepsilon}\partial_sY_2\,dM=-\int Y_2(x,\varepsilon)dV\to0$.
Fix $\varphi\in C^\infty(\mathbb R)$ with $\varphi=1$ on $(-\infty,\frac12]$, $\varphi=0$ on $[1,\infty)$, $\varphi'\le0$; let $\psi(t)=-\int_t^\infty\tau^2\varphi'(\tau)d\tau\ge0$, and
$$I(R)=R^{-n-3}\int\varphi(\tfrac\rho R)\,s\,\widetilde u\,dM,\qquad A(R)=\int\varphi(\tfrac\rho R)\,s\,(\mathbf x'\cdot\nabla\widetilde u-\widetilde u)\,dM .$$

*Two identities:*
$$A'(R)=R\int s\,\psi(\tfrac\rho R)\,g(x,T_x,s)\,dM\ge0,\tag{4.5}$$
$$R\,I'(R)=R^{-n-3}\big(A(R)+B(R)\big),\qquad B(R)=-\int s\,\widetilde u\,\varphi'(\tfrac\rho R)\frac{|x_{T_x^\perp}|^2}{\rho R}dM\ge0.\tag{4.6}$$
For (4.5) use (4.4) with $Y=s\psi(\frac\rho R)\nabla\widetilde u$ and $Y=\psi(\frac\rho R)\widetilde ue_{d+1}$. As $\nabla\psi(\frac\rho R)=\varphi'(\frac\rho R)\rho R^{-3}\mathbf x$, this gives
$$\int s\psi g\,dM=-\int\big[\psi\,\partial_s\widetilde u+s\varphi'\rho R^{-3}\,\mathbf x'\cdot\nabla\widetilde u\big]dM,\qquad\int\psi\,\partial_s\widetilde u\,dM=-\int\widetilde u\,s\,\varphi'\rho R^{-3}dM,$$
so $\int s\psi g\,dM=-\int s\varphi'(\frac\rho R)\rho R^{-3}(\mathbf x'\cdot\nabla\widetilde u-\widetilde u)dM=A'(R)/R$. For (4.6) use $Y=\varphi(\frac\rho R)s\widetilde u\,\mathbf x$. Since $\mathbf x'\cdot\nabla s=s$,
$$0=\int\Big\{(n+3)\varphi s\widetilde u+\varphi s(\mathbf x'\cdot\nabla\widetilde u-\widetilde u)+s\widetilde u\,\varphi'\frac{|\mathbf x'|^2}{\rho R}\Big\}dM,\qquad R\,I'(R)=R^{-n-3}\Big\{-(n+3)\int\varphi s\widetilde u\,dM-\int s\widetilde u\,\varphi'\frac\rho R\,dM\Big\},$$
and (4.6) follows.

*Conclusion.* $|A(R)|\le CR^{n+3}$, so $A(0+)=0$ and $A\ge0$. By (4.6) $I$ is nondecreasing, and $0\le I\le C$. So $\int_0^\infty R^{-n-4}A(R)dR\le C$. Insert $A(R)=\int_0^Rt\int s\psi(\frac\rho t)g\,dM\,dt$. As $\int_0^\infty t^{-n-2}\psi(\frac\rho t)dt=c'\rho^{-n-1}$ with $0<c'<\infty$,
$$\iint s\,g(x,T_x,s)\,|\mathbf x|^{-n-1}\,dV(x)\,ds\le C.\tag{4.7}$$
Let $R_j\to\infty$ such that $\mu_{0,R_j}\to\mu'\in\mathcal R$ and $V_{0,R_j}\to V'$ weakly as measures on $\mathbb R^d\times G(d,n)$. By (4.2) $V'\ne0$. The functions $g_j(x,T,s)=R_jg(R_jx,T,R_js)$, which belong to $\mu_{0,R_j}$, converge to the function $g'$ of $\mu'$ locally uniformly on $\mathbb R^d\times G(d,n)\times(0,\infty)$, because by [P, (2.1)] the tails of the integrals are uniformly small. The integral (4.7) is invariant under scaling. So for $0\le\chi\in C_c(\mathbb R^d\times(0,\infty))$ with support in $\{|\mathbf x|>\frac1N\}$
$$\iint\chi\,s\,g'\,dV'ds=\lim_j\iint\chi\,s\,g_j\,dV_{0,R_j}ds\le C_\chi\lim_j\iint_{|\mathbf x|>R_j/N}s\,g\,|\mathbf x|^{-n-1}dVds=0 .$$
Hence $g'=0$ on $\operatorname{supp}V'\times(0,\infty)$. Take one $(x,T)\in\operatorname{supp}V'$. By (4.3) $(x-y)_{T^\perp}=0$ for $\mu'$-almost every $y$, so $\operatorname{supp}\mu'\subset x+T$, and $\mu'$ is flat by (F5). It is a blow-down of $\mu$ at $0\in\Sigma$, so $\mu$ is flat [P, end of Section 2.1]. $\square$

### 4.3 Proof of (b), (c), (d)

**(b)** Let $V=\varpi\mathcal H^n\llcorner\Sigma$ be stationary, $Z\in C_c^1(\mathbb R^d;\mathbb R^d)$, and let $f\in C^1(\mathbb R)$ have bounded $f,f'$. Let $u_\varepsilon=\widetilde u(\cdot,\varepsilon)$. Then $|u_\varepsilon-u|\le\Lambda\varepsilon$, $|\nabla u_\varepsilon|\le\Lambda$, and $\nabla u_\varepsilon(x)\to0$ for every $x\in\Sigma\setminus S$ [P, (3.2), (3.4)]. By dominated convergence
$$0=\delta V(f(u_\varepsilon)Z)=\int f(u_\varepsilon)\operatorname{tr}_{T_x}(DZ)\,dV+\int f'(u_\varepsilon)(\nabla u_\varepsilon)_{T_x}\cdot Z\,dV\longrightarrow\int f(u)\operatorname{tr}_{T_x}(DZ)\,dV .$$
So the image under $u$ of the finite signed measure $\operatorname{tr}_{T_x}(DZ)V$ is $0$, and $V\llcorner\{u=\tau\}$ is stationary for every $\tau$. Let $x_1\in\Sigma\setminus S$, $\tau=u(x_1)$ and $G=\{x\in\Sigma\setminus S:u(x)=\tau\}$. As $u$ is locally constant on $\Sigma\setminus S$ [P, Lemma 2.3(i)], $G$ contains a neighbourhood of $x_1$ in $\Sigma$, and $\mathcal H^n(G)>0$. By (a) $\mu$ is flat. $\square$

**(c)** Otherwise there are, by (4.1) and (F1), $\mu_j\in\mathcal R$ with $0\in S(\mu_j)$ and weights $\varpi_j$ on $\Sigma_j$ with $|\delta V_j|(B_1)\to0$. By (F2) and Lemma 4.1 we may assume $\mu_j\to\mu$ and $V_j\to V=\varpi\mathcal H^n\llcorner\Sigma$; then $|\delta V|(B_1)=0$, and $0\in S(\mu)$ by [P, Lemma 2.3(iii)]. Let $\nu=\lim\mu_{0,\rho_i}$ be any blow-up of $\mu$ at $0$. By Lemma 4.1, for a subsequence $V_{0,\rho_i}\to V_\nu=\varpi_\nu\mathcal H^n\llcorner\operatorname{supp}\nu$, and by (4.1) $|\delta V_\nu|(B_R)\le\liminf_i\rho_i^{1-n}|\delta V|(B_{\rho_iR})=0$ for every $R$. So $\nu$ is flat by (b). Hence all blow-ups of $\mu$ at $0$ are flat and $0\notin S(\mu)$ [P, Lemma 2.3(i)], a contradiction. $\square$

**(d)** Let $R_j\to\infty$ with $\mu_{0,R_j}\to\mu'$; this is also a blow-down of $\mu$ at the points of $\Sigma$. By Lemma 4.1, for a subsequence $V_{0,R_j}\to V'=\varpi'\mathcal H^n\llcorner\operatorname{supp}\mu'$, and $|\delta V'|(B_\varrho)\le\liminf_jR_j^{1-n}|\delta V|(B_{\varrho R_j})=0$ for every $\varrho$. By (b) $\mu'$ is flat, so $\mu$ is flat. $\square$

## 5. Statement 4 (new)

### 5.1 Proof of (a): reduction

Let $|\delta V|(U)<\infty$. Then $\delta V(Z)=\int Z\cdot\xi\,d|\delta V|$ for $Z\in C_c^1(U;\mathbb R^d)$, with a finite Borel measure $|\delta V|$ on $U$ and $|\xi|=1$. Let $K\subset S\cap U$ be compact, $r>0$ small, and $\{x_i\}$ a maximal $2r$-separated subset of $K$. The balls $B(x_i,r)$ are disjoint, $\bigcup_i\overline{B(x_i,2r)}\supset K$, and $|\delta V|(B(x_i,r))\ge c_*r^{n-1}$ by 3(c). So $\sum_ir^{n-1}\le C|\delta V|(\{\operatorname{dist}(\cdot,K)<r\})$, and as $r\to0$
$$\mathcal H^{n-1}(K)\le C\,|\delta V|(K)\qquad(K\subset S\cap U\text{ compact}).\tag{5.1}$$
Hence it is enough to show $|\delta V|(S\cap U)=0$. **Suppose that $|\delta V|(S\cap U)>0$.**

### 5.2 Blow-ups at a typical point

By the differentiation theorem for Radon measures there is $x\in S\cap U$ such that with $e:=\xi(x)$, $|e|=1$,
$$|\delta V|(B(x,r)\setminus S)+\int_{B(x,r)}|\xi-e|\,d|\delta V|=o\big(|\delta V|(B(x,r))\big)\qquad(r\to0).\tag{5.2}$$
*Upper bound.* Let $q(r)=r^{1-n}|\delta V|(B(x,r))$, and let $\eta\in C_c^1(B(x,2r))$, $0\le\eta\le1$, $\eta=1$ on $B(x,r)$, $|\nabla\eta|\le C/r$. Then
$$|\delta V|(B(x,r))\le\int\eta\,d|\delta V|=\delta V(\eta e)+\int\eta(1-\xi\cdot e)\,d|\delta V|\le Cr^{n-1}+o(1)\,|\delta V|(B(x,2r)),$$
so $q(r)\le C+\frac12q(2r)$ for small $r$, and $\limsup_{r\to0}q(r)\le2C$.

*The class $\mathcal X$.* Let $\mathcal X$ be the set of all $(\nu,V,\lambda)$, where $\nu\in\mathcal R$, $V=\varpi\mathcal H^n\llcorner\operatorname{supp}\nu$ with a weight $\varpi$ with values in $[c_1,C_1]$, and $\lambda$ is a measure, with
$$\delta V(Z)=\int Z\cdot e\,d\lambda\quad\text{for all }Z\in C_c^1(\mathbb R^d;\mathbb R^d),\qquad0\in S(\nu)=\operatorname{supp}\lambda .\tag{5.3}$$
*$\mathcal X\neq\emptyset$.* Let $r_j\to0$. By (F2), Lemma 4.1 and the upper bound we may assume $\mu_{x,r_j}\to\nu$, $V_{x,r_j}\to V_0=\varpi_0\mathcal H^n\llcorner\operatorname{supp}\nu$ as varifolds and $|\delta V_{x,r_j}|\to\lambda$ weakly. By (5.2) $\delta V_0(Z)=\int Z\cdot e\,d\lambda$, and $|\delta V_{x,r_j}|(B_R\setminus S(\mu_{x,r_j}))\to0$ for all $R$. So each $y\in\operatorname{supp}\lambda$ is a limit of points of $S(\mu_{x,r_j})$, and $y\in S(\nu)$ by [P, Lemma 2.3(iii)]; also $0\in S(\nu)$. If $y\in S(\nu)$, then $\lambda(B(y,r))=|\delta V_0|(B(y,r))\ge c_*r^{n-1}$ by 3(c), so $y\in\operatorname{supp}\lambda$.

*Properties.* For $(\nu,V,\lambda)\in\mathcal X$
$$\lambda(B(y,r))\ge c_*r^{n-1}\ (y\in S(\nu)),\qquad\lambda(B(y,r))\le Cr^{n-1}\ (y\in\mathbb R^d),\qquad r>0;\tag{5.4}$$
the first is 3(c), the second follows from $\int\eta\,d\lambda=\delta V(\eta e)$ with $\eta$ as above. If $y\in S(\nu)$ and $r>0$, then $(\nu_{y,r},V_{y,r},\lambda_{y,r})\in\mathcal X$ with $\lambda_{y,r}(A)=r^{1-n}\lambda(y+rA)$. Every sequence in $\mathcal X$ has a subsequence that converges to an element of $\mathcal X$: use (F2), Lemma 4.1, (5.4), and for $S(\nu)=\operatorname{supp}\lambda$ the argument above.

### 5.3 An element that is conical at every point of $\operatorname{supp}\lambda$

For $(\nu,V,\lambda)\in\mathcal X$, $y\in\mathbb R^d$ and $r>0$ let
$$J_y(r)=r^{-n}\int\varphi(\tfrac{|x-y|}r)dV(x)\in[0,C],\qquad D_y(r)=-r^{-n}\int\varphi'(\tfrac{|x-y|}r)\frac{|(x-y)_{T_x^\perp}|^2}{|x-y|\,r}dV(x)\ge0 .$$
(5.3) with $Z(x)=\varphi(\frac{|x-y|}r)(x-y)$ gives the monotonicity identity
$$r\,J_y'(r)=D_y(r)-r^{-n}\int\varphi(\tfrac{|x-y|}r)\,(x-y)\cdot e\;d\lambda(x).\tag{5.5}$$
The last term has no sign, but **its kernel is antisymmetric in $(x,y)$, because $e$ is constant**. So its integral over $B_R\times B_R$ with respect to $\lambda\otimes\lambda$ is $0$. Let $K\ge e^2$ and $R>K$, and integrate (5.5) over $y\in B_R$ and $1\le r\le K$ with respect to $d\lambda(y)\frac{dr}r$. Only pairs with $y\in B_R\setminus B_{R-r}$, $x\notin B_R$, $|x-y|<r$ remain, and by (5.4)
$$\int_{B_R}\int_1^KD_y(r)\frac{dr}r\,d\lambda(y)\le C\lambda(B_R)+C\log K\;\lambda(B_R\setminus B_{R-K}).\tag{5.6}$$
As $0<\lambda(B_R)\le CR^{n-1}$ for $R>0$, there are arbitrarily large $R$ with $\lambda(B_R\setminus B_{R-K})\le\lambda(B_R)/\log K$ (otherwise $\lambda(B_R)$ grows exponentially). Fix such an $R$. Then the right side of (5.6) is at most $C\lambda(B_R)$, with $C$ independent of $K$, and $\lambda(B_{R-K})\ge\frac12\lambda(B_R)$.

Let $N\ge2$, $K>N^2$, and for $y_0\in B_{R-K}$, $N\le r_0\le K/N$ let $\mathsf q(y_0,r_0)=r_0^{1-n}\int_{B(y_0,Nr_0)}\int_{r_0/N}^{Nr_0}D_y(r)\frac{dr}rd\lambda(y)$. By Fubini's theorem and (5.4)
$$\int_{B_{R-K}}\int_N^{K/N}\mathsf q(y_0,r_0)\frac{dr_0}{r_0}d\lambda(y_0)\le\int_{B_R}\int_1^KD_y(r)\Big[\int_{r/N}^{Nr}r_0^{1-n}\lambda(B(y,Nr_0))\frac{dr_0}{r_0}\Big]\frac{dr}rd\lambda(y)\le C_N\lambda(B_R).$$
So there are $y_0\in S(\nu)$ and $r_0$ with $\mathsf q(y_0,r_0)\le2C_N/\log(K/N^2)$, and this is at most $\frac1N$ if $K=K(N)$ is large. Since $D$ is invariant under scaling, the triple $(\nu_N,V_N,\lambda_N):=(\nu_{y_0,r_0},V_{y_0,r_0},\lambda_{y_0,r_0})\in\mathcal X$ satisfies
$$\int_{B_N}\int_{1/N}^ND^{(N)}_y(r)\frac{dr}r\,d\lambda_N(y)\le\frac1N .$$
Let $(\nu_*,V_*,\lambda_*)\in\mathcal X$ be a limit of a subsequence as $N\to\infty$. The integrand of $D_y(r)$ is a continuous function of $(x,T,y,r)$ with compact support in $x$. So $D_y^{(N)}(r)\to D_y^*(r)$ locally uniformly in $(y,r)$, and $D^*_y(r)=0$ for all $r>0$ and all $y\in S_*:=S(\nu_*)=\operatorname{supp}\lambda_*$. Therefore
$$\text{for every }y\in S_*:\quad x-y\in T_x\ \text{ for }V_*\text{-almost every }x.\tag{5.7}$$

### 5.4 The contradiction

Let $\Sigma_*=\operatorname{supp}\nu_*=\operatorname{supp}V_*$ and let $W$ be the linear span of $S_*\ni0$. We use (5.7) for $0$ and for finitely many points of $S_*$ that span $W$: for $V_*$-almost every $x$ we have $x\in T_x$ and $W\subset T_x$. So $\dim W\le n$. The set $S_*\cap B_1\subset W$ is covered by $Cr^{-\dim W}$ balls of radius $r$, so $c_*\le\lambda_*(B_1)\le Cr^{n-1-\dim W}$ for $0<r<1$ by (5.4), and $\dim W\ge n-1$.

*Case $\dim W=n$.* Then $x\in T_x=W$ almost everywhere, $\Sigma_*\subset W$, $\nu_*$ is flat by (F5) and $S_*=\emptyset$, a contradiction.

*Case $\dim W=n-1$.* As $W\subset T_x$ almost everywhere, (5.3) with $Z=fw$ gives
$$\int\nabla f\cdot w\,dV_*=(w\cdot e)\int f\,d\lambda_*\qquad(w\in W,\ f\in C_c^1(\mathbb R^d)).\tag{5.8}$$

*$e\perp W$.* Otherwise let $w_1$ be the unit vector in the direction of the projection $e_W$ of $e$ to $W$, and $W_0=W\cap w_1^\perp=W\cap e^\perp$. By (5.8) $V_*$ is invariant under the translations by $w\in W_0$, and then by (5.8) with $w=w_1$ so is $\lambda_*$. As $\operatorname{supp}\lambda_*\subset W$, $\lambda_*=\mathcal L^{n-2}_{W_0}\otimes\ell$ with a measure $\ell$ on $\mathbb Rw_1$, and (5.4) gives $c_*t^{n-1}\le\lambda_*(B_t)\le Ct^{n-2}\ell([-t,t])$, so $\ell([-t,t])\ge ct$ for $t>0$. For $t\ge1$ let $f(x)=\varphi(|x-(x\cdot w_1)w_1|)\,\varphi(\frac{|x\cdot w_1|}{2t})$. The left side of (5.8) with $w=w_1$ is at most $\frac Ct$ times the $V_*$-measure of a tube of length $4t$ and radius $1$, so at most $C$. The right side is at least $|e_W|\,c\,\ell([-t,t])\ge c\,|e_W|\,t$. This is impossible for large $t$.

*Structure of $\Sigma_*$.* By (5.8) $V_*$ is invariant under translations by $W$. For $f\in C_c^1(\mathbb R^d)$, since $x\in T_x$ almost everywhere, $\int(nf+\nabla f\cdot x)dV_*=\delta V_*(f(x)x)=\int f(x)\,x\cdot e\,d\lambda_*(x)=0$, because $\operatorname{supp}\lambda_*\subset W\subset e^\perp$. So $V_*(\kappa A)=\kappa^nV_*(A)$ for $\kappa>0$. Hence $\Sigma_*$ is a union of half-planes $H_\theta=\{w+t\theta:w\in W,t\ge0\}$ with unit vectors $\theta\in W^\perp$. Different ones meet only in $W$, and each contributes the same amount to $\mathcal H^n(\Sigma_*\cap B_1)\le C$. So $\Sigma_*=H_{\theta_1}\cup\dots\cup H_{\theta_k}$, $1\le k<\infty$.

*A stationary weight.* By (F3) at $0\in\Sigma_*$ the $W^\perp$-component of $\int_{1\le|y|<R}K(y)d\nu_*(y)$ is bounded:
$$\Big|\sum_{i=1}^km_i(R)\,\theta_i\Big|\le C\quad(R>1),\qquad m_i(R)=\int_{H_{\theta_i}\cap\{1\le|y|<R\}}\frac{y\cdot\theta_i}{|y|^{n+1}}d\nu_*(y).$$
By AD-regularity there is $a>0$ (depending on $\Sigma_*$) with $a\log R\le m_i(R)\le a^{-1}\log R$ for $R\ge4$: each annulus $2^l\le|y|<2^{l+1}$ contains a ball with centre $\frac32\,2^l\theta_i$ and radius $\ge a'2^l$ that meets no other $H_{\theta_j}$. For a sequence $R\to\infty$ we get $m_i(R)/\log R\to\kappa_i\in(0,\infty)$ and $\sum_i\kappa_i\theta_i=0$. Let $\varpi=\kappa_i$ on $H_{\theta_i}\setminus W$ and $\varpi=\kappa_1$ on $W$. This is a weight on $\Sigma_*$ (with other constants), and by the divergence theorem on the half-planes
$$\delta(\varpi\mathcal H^n\llcorner\Sigma_*)(Z)=-\sum_i\kappa_i\int_WZ\cdot\theta_i\,d\mathcal H^{n-1}=0 .$$
By 3(b) $\nu_*$ is flat, so $S(\nu_*)=\emptyset$. This contradicts $0\in S_*$. So $|\delta V|(S\cap U)=0$. Since $S\cap U$ is a countable union of compact sets, $\mathcal H^{n-1}(S\cap U)=0$ by (5.1). $\square$

### 5.5 Proof of (b)

Let $O$ be open with compact closure in $U$. Then $|\delta V|(O)\le\int_O|h|dV+|\beta|(O)<\infty$, so $|\delta V|(S\cap O)=0$ by (a). On $O$ the vector measure $\delta V$ is $-hV+\beta$; as $V(S)=0$ and $|\beta|(U\setminus S)=0$, its restriction to $S\cap O$ is $\beta\llcorner O$. So $\beta=0$.

Let $h\in L^n_{\rm loc}(V\llcorner U)$ and suppose $x\in S\cap U$. By 3(c) and Hölder's inequality for small $r$
$$c_*r^{n-1}\le|\delta V|(B(x,r))=\int_{B(x,r)}|h|\,dV\le\Big(\int_{B(x,r)}|h|^ndV\Big)^{1/n}(Cr^n)^{1-1/n},$$
and the first factor tends to $0$ as $r\to0$, a contradiction. So $S\cap U=\emptyset$.

Let $U=\mathbb R^d$ and $h\in L^n(V)$. For $0<\varrho<R$, in the same way,
$$R^{1-n}|\delta V|(B_R)\le R^{1-n}\int_{B_\varrho}|h|\,dV+C\Big(\int_{|x|\ge\varrho}|h|^ndV\Big)^{1/n}.$$
Let $R\to\infty$ and then $\varrho\to\infty$. By 3(d) $\mu$ is flat. $\square$

## 6. Statement 5 (Statement 4 of the first file)

Let $(n,d)$ be good. $C$ depends only on $d,n,c_0,C_0$. Put $h_b=h_{0,b,1}$; it is $1$ on $[0,b]$, $0$ outside $[-1,b+1]$. By [P, Lemma 5.2] for $\mu_{x,1}$, [P, (5.6)] with $L=1$ and $\int|h_b'|^2=2$,
$$F_x(b)=-2(n-1)\int h_b(\log|y-x|)^2\,\frac{u(y)-u(x)}{|y-x|^{n+1}}\,d\mu(y)+O(C)\qquad(x\in\Sigma,\ b\ge0).\tag{6.1}$$

**(a)** Let $0\le b\le b'$ and $g=h_{b'}-h_b$. This is a Lipschitz function with values in $[0,1]$ and support in $[b,b'+1]$. By [P, Proposition 5.1(i)] $\mathcal Q_x[g]\ge0$, so $F_x(b')=\mathcal Q_x[h_b+g]\ge F_x(b)+2\mathcal Q_x(h_b,g)$ with the polarized form. Let $S_i=\{e^i\le|y-x|<e^{i+1}\}$. By [P, (5.2) and (2.1)] $\iint_{S_i\times S_j}|\mathsf B(y-x,z-x)|d\mu d\mu\le Ce^{-|i-j|}$. So $|\mathcal Q_x(h_b,g)|\le C\sum_{i\le b+1}\sum_{j\ge b-1}e^{-|i-j|}\le C$. This is the first claim.
If $F_x(b)$ does not tend to $\infty$, there are $b_j\to\infty$ with $F_x(b_j)$ bounded (the form is nonnegative). By [P, Lemma 5.4(ii)] every blow-down of $\mu$ at $x$ is conical, by [P, Theorem 3(ii)] it is flat, and then $\mu$ is flat [P, Section 2.1, after (F7)], a contradiction. $\square$

**(b)** Let $b\ge0$, $L=e^{b+1}$, $m(R)=\mu(B_R)$. There are arbitrarily large $R$ with $m(R)-m(R-L)\le m(R)/(b+2)$; otherwise $m(R_0+kL)\ge(1-\frac1{b+2})^{-k}m(R_0)$ for some $R_0$ and all $k$, which contradicts $m(R)\le C_0R^n$. Fix such an $R$. If $h_b(\log|y-x|)\neq0$, then $e^{-1}\le|y-x|\le L$, and the integrand in (6.1) is at most $\Lambda|y-x|^{-n}$. So all integrals converge absolutely. The function $h_b(\log|y-x|)^2(u(y)-u(x))|y-x|^{-n-1}$ is antisymmetric in $(x,y)$, so its integral over $B_R\times B_R$ is $0$. For $x\in B_R$, $y\notin B_R$ it vanishes unless $x\in B_R\setminus B_{R-L}$. Hence by (6.1)
$$\int_{B_R}F_x(b)d\mu(x)\le C\int_{B_R\setminus B_{R-L}}\int_{e^{-1}\le|y-x|\le L}\frac{d\mu(y)}{|y-x|^n}d\mu(x)+C\,m(R)\le C(b+2)\big(m(R)-m(R-L)\big)+C\,m(R)\le C\,m(R),$$
with $C$ independent of $b$. $\square$

**(c)** Suppose that the integral is finite for some $x\in\Sigma$ and $l\in\mathbb R^d$, and let $q(y)=u(y)-u(x)-l\cdot(y-x)$; so $\max(0,l\cdot(y-x)-u(y)+u(x))=\max(0,-q(y))$. By (6.1)
$$F_x(b)\le2(n-1)\int h_b^2\,\frac{\max(0,-q(y))}{|y-x|^{n+1}}d\mu(y)-2(n-1)\,l\cdot\int h_b(\log|y-x|)^2K(y-x)d\mu(y)+C .$$
The first integral is at most the assumed finite integral plus $\int_{e^{-1}\le|y-x|\le1}(\Lambda+|l|)|y-x|^{-n}d\mu\le C(1+|l|)$. The sets $\{y:h_b(\log|y-x|)^2>\tau\}$, $0<\tau<1$, are annuli with centre $x$, so by (F3) the second integral is at most $C$ in norm. So $F_x(b)$ is bounded for $b\ge0$, which contradicts (a). $\square$

## 7. Remarks

1. *Statement 1(ii).* For $\alpha=-\beta>0$ the proof shows that $F\ge0$ is equivalent to $b_0\ge0$ alone; the obstruction sits in the radial part at low frequencies.
2. *The old Statement 3.* Let $\mu\in\mathcal R$ be conical, and let $\Sigma\setminus\{0\}$ be a $C^2$ submanifold with mean curvature $0$. Then $\mathcal H^n\llcorner\Sigma$ is stationary: a cut-off function at $0$ costs at most $C\varepsilon^{-1}\varepsilon^n$, and $n\ge2$. So $\mu$ is flat by 3(b).
3. *Statements 2 and 3 together.* If $(n-1,d-1)$ is good and $\mu\in\mathcal R$ is conical and not flat, then $\Sigma$ is a cone over a compact $C^1$ submanifold of $S^{d-1}$, and $\varpi\mathcal H^n\llcorner\Sigma$ is stationary for no weight $\varpi$. For $n=4$ this covers all pairs, since $(3,d-1)$ is always good.
4. *Statement 4(a).* The reflectionless condition enters only through 3(b), 3(c), (F3) and (F5). For good pairs one gets more: $\mathcal H^{n-1}(S\cap U)=0$ and [P, Theorem 4(i)] give $S\cap U=\emptyset$.
5. *Statement 5(b).* The constant $C$ does not depend on $b$, but $R$ does.
6. Statements 2, 3(c), 4(a) and 5 have content only for measures that are not flat. Perhaps there are none; then these statements are empty.
7. The constant $c_*$ in 3(c) comes from a compactness argument and is not explicit.

## 8. Numerical tests (evidence only; no proof uses them)

Scripts and outputs are in `code_blind_A/`.
- `kernel_check.py`: $2\pi b_l$ from (2.3) against quadrature of the kernel, $(s,d)=(2.5,4),(1.4,2),(3.7,6),(5,12)$, $l\le3$, $(\alpha,\beta)=(1,-1),(1,\frac12)$, $\tau=0,0.3,1,3$. The quadrature drops $|z|>r_{\max}|y|$. Largest deviation: $1.1\cdot10^{-3}$, $1.1\cdot10^{-4}$, $1.1\cdot10^{-5}$ for $r_{\max}=3\cdot10^4,3\cdot10^5,3\cdot10^6$; so it is the dropped tail.
- `phases_check.py`: 2419 pairs $(s,d)$, $2\le d\le300$, real $s$, tolerance $10^{-9}$, $l\le4$. No failure of: $D_l\ge0$, $D_{l+2}\le D_l$ for $l=0,1,2$ (all pairs); $D_1\le D_0$ (2190 pairs with $d-s\ge1$); $\vartheta$ nondecreasing and $D_0,D_1\le\pi$ (1081 pairs with $F\ge0$); $\max D_0>\pi$ (1338 pairs with $F<0$).
- `first_variation_check.py`: the identities (4.5), (4.6) on the catenoid in $\mathbb R^3$, with a smooth test function $s\,p(x,s)$ in place of $\widetilde u$, and (5.5) with the term $\int\varphi\,(x-y)\cdot d(\delta V)$ for a piece of the catenoid with boundary. Three cases each, relative deviation below $3\cdot10^{-6}$. This tests the algebra only.
- `formulas_check.py`: (2.12) at four points, ten digits; the comparison of the coefficients of $N$ and $N_1$ for 200000 random $(s,d)$; and $\Delta_M+\partial_s^2=g$ as in (4.3) for $\mathcal H^3$ on the minimal cone $x_1^2+x_2^2=x_3^2+x_4^2$ (truncated at $|y|=64$): $10.7323$ against $10.7322$.

## 9. Literature (searched after the proofs were written)

I found none of the statements in print. What is close:
- *Statement 1.* P. Balodis and A. Córdoba, *An inequality for Riesz transforms implying blow-up for some nonlinear and nonlocal transport equations*, Adv. Math. (doi 10.1016/j.aim.2006.07.021), prove the positivity of another quadratic form of the Riesz transforms with spherical harmonics and the Mellin transform. That a direct analogue of the Menger curvature formula fails for Riesz kernels of integer dimension greater than $1$ is due to H. M. Farag, Publ. Mat. 43 (1999).
- *Statements 2, 3 and 5.* The question of Jaye and Nazarov is open for $2\le n\le d-2$ (survey of Tolsa, ICM 2026, Question 4.10). The recent preprint arXiv:2609.32179 proves that the support lies in a translate of an $n$-plane if the interaction energy orthogonal to this plane is finite; it does not mention varifolds, minimal surfaces or cones. For locally uniform measures, vanishing of the mean curvature at one point already implies that the component of the support is a plane (thesis of I. Guillén-Mola, Barcelona 2025, Theorem V.0.2; joint work with Engelstein, quoted in [P]). That is the closest relative of 3(b), for another class of measures.
- *Statement 4(a).* L. De Masi, *Rectifiability of the free boundary for varifolds*, also studies blow-ups at typical points of the boundary part of the first variation and shows that they are carried by planes. There the boundary lies in a given hypersurface; so in a blow-up it lies in $e^\perp$ and the last term of (5.5) vanishes. Here this is not known, and the antisymmetry argument in Section 5.3 replaces it. I did not find this argument elsewhere.

**Verdict:** Statements 1–5 are new as far as I can tell. The search was short, and it cannot exclude an earlier source. None of the pages that I saved contains text from this repository.

## 10. Changes against version 1

New: Sections 4 and 5. Unchanged proofs: Sections 2, 3 and 6. The direct proof for minimal cones (old Section 4) is replaced by Remark 2 of Section 7. Four remarks of version 1 were wrong or incomplete; no proof depends on them.
1. The kernel test was said to agree "to $10^{-3}$ or better, the accuracy of the quadrature". The largest deviation was $1.07\cdot10^{-3}$, and it came from my cut-off at $|z|=3\cdot10^4|y|$, not from the quadrature.
2. The phase test was said to cover all of (2.9). The inequality $D_2\le D_0$ had not been tested, and $D_l>0$ only for $F\ge0$. Both are tested now.
3. The first author of the paper quoted in Section 9 is P. Balodis, not "A. Balodis".
4. The scripts of version 1 had been run in `/tmp` and were not saved. They are now in `code_blind_A/`.
