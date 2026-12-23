Curated by Paata Ivanisvili

# Blind reconstruction (level 1), statements A: s-Riesz transforms, 1 < s < d

Written on 21 December 2026 (PT). Input: only `blind_statements_A.md` and published papers. Code: `code_blind_A/`.

## 0. Verdict table

| Statement | Verdict | Route |
|---|---|---|
| Theorem 2(a) | **VALID** | the four extra terms are antisymmetric under $x\leftrightarrow y$, resp. $x\leftrightarrow z$, and absolutely integrable |
| Theorem 2(b) | **VALID**, $c(s,d)=\pi^{\frac d2-1}\,\Gamma(\frac{d-s+1}2)/\Gamma(\frac{s-1}2)$ | $B=J+J^{T}$, $J=\lvert y\rvert^{-s-1}[(1-y\cdot\nabla_y)\lvert y-z\rvert^{1-s}-\lvert z\rvert^{1-s}]$; multiplier of a Riesz potential on $\lvert z\rvert^{-\gamma}Y_l$ |
| Theorem 2(c) | **VALID** | $k_l(-\tau)=\overline{k_l(\tau)}$; simple pole of $\Gamma$ for $l=1$ |
| Theorem 1 | **VALID**, complete proof by hand, no computer needed; for integer $s$ all good pairs are determined (§3.1) | $\arg k_l$ is an integral of a positive function; monotonicity reduces $d\le 11$ to $(d,s)=(11,\frac{11}2)$; there one elementary comparison of arctangents |
| Theorem 3 | **VALID**; for the degenerate good pairs of §4 the direct argument does not suffice for $l=0$ and Theorem 4(a) is used | Mellin–Plancherel in $r$, domination by $b_l$, mollification |
| Theorem 4 | **VALID** | self-contained compactness proof; second route: Jaye–Nazarov–Tolsa, Theorem 3.1 |
| Theorem 5 | **VALID** | Jaye–Nazarov–Tolsa, Theorem 3.2; David–Semmes; Azzam–Tolsa, Theorem 7.1 with $p=1$; second, independent route for (a): Chousionis–Garnett–Le–Tolsa |

**Remarks on the statements.** (i) $c(s,d)$ above is for $Y_{lm}$ orthonormal with respect to the unnormalised surface measure. (ii) In Theorem 5(b) $E$ has to be $\mathcal H^n$-measurable. (iii) The definition of *good* does not exclude pairs for which $b_0(\tau)\sim c\,\tau^4$ instead of $c\,\tau^2$ at $\tau=0$ (§4); numerically such good pairs exist, e.g. $d=12$, $s^*=5.3547\ldots$ Theorem 3 is true for them too, but not by comparison of multipliers alone. Such $s$ are never integers (proved in §4), and no pair of Theorem 1 with $\min(s,d-s)\le3$ or $d\le11$ is of this kind.

## 1. Conventions and imported facts

$S=S^{d-1}$ with surface measure $\sigma$; $\hat y=y/|y|$; $\mathcal H_l$ = spherical harmonics of degree $l$; $\{Y_{lm}\}_m$ a real orthonormal basis of $\mathcal H_l$ in $L^2(\sigma)$. A *measure* is a non-negative Borel measure, finite on compact sets. $C$ depends only on $d,s$ unless indicated. $B(x,r)$ is open.

Facts used, with the place where the statement was checked:

* **(F)** For $0<\operatorname{Re}\gamma<d$ and $Y\in\mathcal H_l$ the Fourier transform (kernel $e^{-2\pi i x\xi}$) of $|x|^{-\gamma}Y(\hat x)$ is $i^{-l}\pi^{\gamma-d/2}\,\Gamma(\frac{l+d-\gamma}2)\Gamma(\frac{l+\gamma}2)^{-1}|\xi|^{\gamma-d}Y(\hat\xi)$. Classical (Stein, *Singular Integrals*, Ch. III); proof: for $P(x)=|x|^lY(\hat x)$ multiply the Bochner–Hecke formula $(Pe^{-\pi\lambda|x|^2})^\wedge=i^{-l}\lambda^{-l-d/2}Pe^{-\pi|\xi|^2/\lambda}$ by $\lambda^{\frac{l+\gamma}2-1}$ and integrate over $\lambda\in(0,\infty)$.
* **(JNT)** Jaye–Nazarov–Tolsa, Adv. Math. 339 (2018), checked in arXiv:1612.04754v1. Fix $\varphi\in C^\infty([0,\infty))$ non-negative, non-increasing, $\operatorname{supp}\varphi\subset[0,2)$, $\varphi=1$ on $[0,1)$. With $B_Q=B(x_Q,4\sqrt d\,\ell(Q))$, $\varphi_Q=\varphi(|\cdot-x_Q|/(2\sqrt d\,\ell(Q)))$, $\mathcal I_\mu(Q)=\int\varphi_Qd\mu$, $D_\mu(Q)=\ell(Q)^{-s}\mathcal I_\mu(Q)$, $\beta_\mu(Q)^2=\mathcal I_\mu(Q)^{-1}\inf_L\int(\operatorname{dist}(y,L)/\ell(Q))^2\varphi_Qd\mu$ and
$$\mathcal S^A_\mu(Q)=\int_{AB_Q}\int_{\ell(Q)/A}^{A\ell(Q)}\Bigl|\int\tfrac{x-y}{t^{s+1}}\varphi\bigl(\tfrac{|x-y|}t\bigr)d\mu(y)\Bigr|^2\tfrac{dt}t\,d\mu(x):$$
 *Theorem 3.1:* if $s\notin\mathbb Z$ there are $C,A$ such that every measure with $\sup_{Q\in\mathcal D}D_\mu(Q)<\infty$ satisfies $\sum_{\mathcal D}D_\mu(Q)^2\mathcal I_\mu(Q)\le C\sum_{\mathcal D}\mathcal S^A_\mu(Q)$. *Theorem 3.2:* if $s\in\mathbb Z$, the same with $\sum_{\mathcal D}\beta_\mu(Q)^2D_\mu(Q)^2\mathcal I_\mu(Q)$ on the left. *(2.2), (2.3):* for finite $\mu$ these left sides dominate, up to $C$, $\int\!\int_0^\infty\beta_\mu(B(x,r))^2\bigl(\frac{\mu(B(x,r))}{r^s}\bigr)^2\frac{dr}rd\mu$ and $\int\!\int_0^\infty\bigl(\frac{\mu(B(x,r))}{r^s}\bigr)^2\frac{dr}rd\mu$. There $\beta_\mu(B(x,r))^2=\mu(B(x,r))^{-1}\inf_L\int_{B(x,r)}(\operatorname{dist}(y,L)/r)^2d\mu$, so $\beta_\mu(B(x,r))^2\frac{\mu(B(x,r))}{r^n}=\beta_{\mu,2}(x,r)^2$ in the notation of Theorem 5(c).
 These are estimates for one measure, not for an operator norm; this is what makes them applicable to Theorem 4(a).
* **(DS)** David–Semmes (Astérisque 193, 1991; AMS Surveys 38, 1993), checked as quoted in Azzam–Tolsa, arXiv:1501.01572v2, Section 1, and in the survey arXiv:2607.16457, Theorem 3.2: an $n$-AD-regular $\mu$ is uniformly $n$-rectifiable iff $\int_B\int_0^{r(B)}\beta_{\mu,2}(x,r)^2\frac{dr}rd\mu(x)\le C\mu(B)$ for all balls $B$ centred on $\operatorname{supp}\mu$ (for bounded supports, $r(B)\le\operatorname{diam}\operatorname{supp}\mu$).
* **(AT)** Azzam–Tolsa, GAFA 25 (2015), Theorem 7.1 (arXiv:1501.01572v2, p. 28): let $p\ge0$, $\mu$ a finite Borel measure with $0<\Theta^{n,*}(x,\mu)<\infty$ $\mu$-a.e.; if $\int_0^1\beta_{\mu,2}(x,r)^2\bigl(\frac{\mu(B(x,r))}{r^n}\bigr)^p\frac{dr}r<\infty$ $\mu$-a.e., then $\mu$ is $n$-rectifiable.
* **(CGLT)** Chousionis–Garnett–Le–Tolsa, *Square functions and uniform rectifiability*, Theorem 1.2, checked in arXiv:1401.3382v1 (used only for a second proof of 5(a)): let $\phi(x)=e^{-|x|^2}$ (or $e^{-|x|^{2N}}$, or $(1+|x|^2)^{-a}$, $a>\frac n2$), $\phi_r=r^{-n}\phi(\cdot/r)$, and let $\mu$ be $n$-AD-regular; $\mu$ is uniformly $n$-rectifiable iff $\int_0^R\int_{B(x_0,R)}|\phi_r*\mu-\phi_{2r}*\mu|^2d\mu\frac{dr}r\le cR^n$ for all balls centred on $\operatorname{supp}\mu$.
* Elementary: density theorems for Hausdorff measures (Mattila, *Geometry of Sets and Measures*, Thms 6.2, 6.9); vague compactness.

## 2. Theorem 2

### 2(a)
Let $\mu=h\,dx$, $h\ge0$ bounded with compact support in $B(0,R)$. Since $s<d$, $\sup_x\int|x-y|^{-s}d\mu(y)<\infty$. Hence $\iiint|K(x-y)||K(x-z)|d\mu^3<\infty$ and
$$\int|R^s\mu|^2d\mu=\iiint K(x-y)\cdot K(x-z)\,d\mu^3=\iiint K(y-x)\cdot K(y-z)\,d\mu^3=\iiint K(z-x)\cdot K(z-y)\,d\mu^3 .$$
*Claim:* $\iiint p^{-s-1}|r^{1-s}-q^{1-s}|\,d\mu^3<\infty$. Fix $x\ne y$. On $\{|z-x|\le2p\}$ the integral in $z$ of $q^{1-s}+r^{1-s}$ is $\le Cp^{d+1-s}\le C_Rp$. On $\{2p<|z-x|\}$ every point $\xi$ of $[x,y]$ has $|z-\xi|\ge q/2$, so $|r^{1-s}-q^{1-s}|\le Cpq^{-s}$, with integral $\le C_Rp$. So the triple integral is $\le C\iint_{B(0,R)^2}|x-y|^{-s}dxdy<\infty$.
The map $(x,y,z)\mapsto(y,x,z)$ preserves $\mu^3$, fixes $p$ and exchanges $q,r$; so $\iiint p^{-s-1}(r^{1-s}-q^{1-s})d\mu^3=0$. In the same way (exchange $x,z$) $\iiint q^{-s-1}(r^{1-s}-p^{1-s})d\mu^3=0$. Therefore $\iiint B_x\,d\mu^3=2(s-1)\int|R^s\mu|^2d\mu$, and Fubini applies. ∎

### 2(b)
Translate so that $x=0$; write $B(y,z)=B_0(y,z)$, $p=|y|,q=|z|,r=|y-z|$. Since $y\cdot\nabla_y|y-z|^{1-s}=(1-s)|y-z|^{-s-1}y\cdot(y-z)$,
$$B(y,z)=J(y,z)+J(z,y),\qquad J(y,z)=|y|^{-s-1}\bigl\{(1-y\cdot\nabla_y)|y-z|^{1-s}-|z|^{1-s}\bigr\}.\tag{2.1}$$

**Step 1, size of $J$.** Taylor's formula at $y=0$: $|y-z|^{1-s}=|z|^{1-s}+(s-1)|z|^{-s-1}y\cdot z+O(|y|^2|z|^{-s-1})$ and $(s-1)y\cdot(y-z)|y-z|^{-s-1}=-(s-1)|z|^{-s-1}y\cdot z+O(|y|^2|z|^{-s-1})$ for $|z|\ge2|y|$. The linear terms cancel, so
$$|J|\le C|y|^{1-s}|z|^{-s-1}\ (|z|\ge2|y|),\quad |J|\le C|y|^{-s-1}|z|^{1-s}\ (|y|\ge2|z|),\quad |J|\le C|y|^{-s}|y-z|^{-s}\ (\text{otherwise});$$
the second bound uses $s>1$. $J$ is rotation invariant and homogeneous of degree $-2s$, so
$$J(e^t\omega,e^{t'}\eta)=e^{-s(t+t')}j(t-t',\omega\cdot\eta),\qquad \sup_\omega\int_{\mathbb R}\int_Se^{\kappa|t|}|j(t,\omega\cdot\eta)|\,d\sigma(\eta)dt<\infty\quad(\kappa<1),\tag{2.2}$$
because $|j|\le Ce^{-|t|}$ for $|t|\ge\log2$, and near $t=0$ the singularity is $|\omega-z|^{-s}$, integrable since $s<d$.

**Step 2, multiplier.** By Funk–Hecke $\int_Sj(t,\omega\cdot\eta)Y(\eta)d\sigma(\eta)=j_l(t)Y(\omega)$ for $Y\in\mathcal H_l$. Put $m_l(\tau)=\int_{\mathbb R}j_l(t)e^{-i\tau t}dt$, analytic in $|\operatorname{Im}\tau|<1$.

**Lemma 2.1.** $m_l(\tau)=-i\tau\,C_0\,k_l(\tau)$ for $|\operatorname{Im}\tau|<1$, where $C_0=\pi^{d/2}\Gamma(\frac{d-s+1}2)/\Gamma(\frac{s-1}2)$ (the pole of $k_1$ at $\tau=0$ is cancelled).

*Proof.* Let $|\omega|=1$ and $\gamma=d-s-i\tau$. With $z=e^{t'}\eta$, (2.2) gives
$$m_l(\tau)Y(\omega)=\int_{\mathbb R^d}J(\omega,z)|z|^{-\gamma}Y(\hat z)dz,\qquad \gamma\in\Sigma=\{d-s-1<\operatorname{Re}\gamma<d-s+1\}.$$
*A classical formula.* Let $\beta=s-1\in(0,d)$ and $\gamma\in\Sigma'=\{d-s+1<\operatorname{Re}\gamma<d\}$ (non-empty since $s>1$). Then
$$\int|y-z|^{1-s}|z|^{-\gamma}Y(\hat z)dz=c_l(\gamma)|y|^{d+1-s-\gamma}Y(\hat y),\quad c_l(\gamma)=C_0\,\frac{\Gamma(\frac{l+d-\gamma}2)\,\Gamma(\frac{l+\gamma+s-1-d}2)}{\Gamma(\frac{l+\gamma}2)\,\Gamma(\frac{l+2d+1-s-\gamma}2)} .\tag{2.3}$$
Indeed the integral converges absolutely for $y\ne0$. Let $u=|x|^{-\gamma}Y$, $k=|x|^{1-s}$. For $\phi\in C_c^\infty(\mathbb R^d\setminus0)$, Fubini and $k*\hat\phi=(\hat k\phi)^\wedge$ give $\int(k*u)\hat\phi=\int\hat u\,\hat k\,\phi$. By (F) both sides of (2.3) have the same Fourier transform off the origin, so they differ by a polynomial. The difference is homogeneous of degree $d+1-s-\gamma$, whose real part is in $(-d,0)$; so it is $0$.
Let $N(z)=(1-y\cdot\nabla_y)|y-z|^{1-s}|_{y=\omega}$, so $J(\omega,z)=N(z)-|z|^{1-s}=O(|z|^{-s-1})$ at infinity. Differentiating (2.3) (the differentiated kernel is $O(|y-z|^{-s})$, locally integrable), for $\gamma\in\Sigma'$
$$\int N(z)|z|^{-\gamma}Y(\hat z)dz=(\gamma+s-d)\,c_l(\gamma)Y(\omega).$$
Put $A_1(\gamma)=\int_{|z|<2}N|z|^{-\gamma}Y$, analytic for $\operatorname{Re}\gamma<d$, and $A_2(\gamma)=\int_{|z|>2}[N-|z|^{1-s}]|z|^{-\gamma}Y$, analytic for $\operatorname{Re}\gamma>d-s-1$. For $\gamma\in\Sigma$, $m_lY(\omega)=A_1+A_2-\int_{|z|<2}|z|^{1-s-\gamma}Y(\hat z)dz$; for $\gamma\in\Sigma'$, $(\gamma+s-d)c_lY(\omega)=A_1+A_2+\int_{|z|>2}|z|^{1-s-\gamma}Y(\hat z)dz$. The last integrals vanish for $l\ge1$, and for $l=0$ both expressions equal $A_1+A_2-Y\sigma(S)\frac{2^{d+1-s-\gamma}}{d+1-s-\gamma}$. So $m_l$ and $(\gamma+s-d)c_l(\gamma)$ are restrictions of one meromorphic function on $\{d-s-1<\operatorname{Re}\gamma<d\}$. For $\gamma=d-s-i\tau$: $\gamma+s-d=-i\tau$ and $c_l(\gamma)=C_0k_l(\tau)$. ∎

**Step 3, Plancherel.** The kernel $J(z,y)$ has profile $j(-t,\cdot)$. So $F(t,u):=j(t,u)+j(-t,u)$, the profile of $B$, has the multiplier $m_l(\tau)+m_l(-\tau)=2\operatorname{Re}m_l(\tau)=2C_0\,\tau\operatorname{Im}k_l(\tau)$ for real $\tau$ ($j$ is real). Let $\mu=h\,dx$, $h\in C_c^\infty$, and $G(t,\omega)=e^{(d-s)t}h(x+e^t\omega)$; then $G\in L^2(\mathbb R\times S)$ and
$$\iint B_x\,d\mu d\mu=\iint F(t-t',\omega\cdot\eta)G(t,\omega)G(t',\eta)\,dt\,d\sigma\,dt'd\sigma ,$$
absolutely convergent by (2.2) and Young's inequality. The bounded operator with kernel $F(t-t',\omega\cdot\eta)$ acts on $g(t)Y_{lm}(\omega)$ as convolution with $F_l$ in $t$. With $G_{lm}(t)=\int_SGY_{lm}d\sigma$ one has $\widehat{G_{lm}}(\tau)=\int G_{lm}e^{-i\tau t}dt=\int|y-x|^{-s-i\tau}Y_{lm}(\widehat{y-x})d\mu(y)=:M_{lm}(x,\tau)$. Plancherel in $t$ and Parseval on $S$ give
$$\iint B_xd\mu d\mu=\sum_{l,m}\frac1{2\pi}\int2C_0\tau\operatorname{Im}k_l(\tau)\,|M_{lm}(x,\tau)|^2d\tau,\qquad b_l(\tau)=c(s,d)\,\tau\operatorname{Im}k_l(\tau),\quad c(s,d)=\frac{C_0}\pi=\pi^{\frac d2-1}\frac{\Gamma(\frac{d-s+1}2)}{\Gamma(\frac{s-1}2)}>0.$$
The sum converges absolutely ($|\widehat{F_l}|\le\|F\|_1$, $\sum\|G_{lm}\|_2^2=\|G\|_2^2$). No positivity was used: the identity holds for all $1<s<d$. ∎

### 2(c)
$k_l(-\tau)=\overline{k_l(\tau)}$, so $\tau\operatorname{Im}k_l(\tau)$ is even, and positive for $\tau\ne0$ if $(s,d)$ is good. For $l\ne1$ all Gamma factors are finite, real and non-zero at $\tau=0$ ($\Gamma(-\frac12)$ occurs for $l=0$), so $b_l(0)=0$. For $l=1$, $\Gamma(-\frac{i\tau}2)=\frac{2i}\tau\Gamma(1-\frac{i\tau}2)$, so $b_1(0)=2c(s,d)\,\Gamma(\frac{1+s}2)/[\Gamma(\frac{d-s+1}2)\Gamma(\frac{d+2}2)]>0$. ∎

## 3. Theorem 1 (by hand)

For $t>0$, $a\in\mathbb R$ let $\Theta(a,t)=\operatorname{Im}\psi(a+it)=\sum_{n\ge0}\frac t{(a+n)^2+t^2}>0$, $\psi=\Gamma'/\Gamma$. Since $\Gamma(b+it)/\Gamma(a+it)=\exp\int_a^b\psi(u+it)du$, the number $\int_a^b\Theta(u,t)du$ is an argument of this quotient. Put
$$a_0=\tfrac{l-1}2\ge-\tfrac12,\quad A=\tfrac{s+1}2,\quad B=\tfrac{d-s+1}2,\quad A+B=\tfrac{d+2}2,\quad \tau=2t .$$
Then $k_l(2t)=\dfrac{\Gamma(a_0+A+it)\,\overline{\Gamma(a_0+it)}}{\overline{\Gamma(a_0+B+it)}\,\Gamma(a_0+A+B+it)}=|k_l(2t)|e^{i\theta}$ with
$$\theta=\theta(a_0;A,B;t)=\int_0^A\bigl[\Theta(a_0+u,t)-\Theta(a_0+B+u,t)\bigr]du,\quad\text{symmetric in }A,B.\tag{3.1}$$
So it suffices to show $0<\theta<\pi$.

* **(P1)** $\Theta(\cdot,t)$ is strictly decreasing on $[0,\infty)$ and tends to $0$.
* **(P2)** If $a>-\frac12$ and $b\ge a+1$, then $\Theta(b,t)<\Theta(a,t)$: termwise, $b>|a|$ for $n=0$ and $b+n>a+n>0$ for $n\ge1$.
* **(P3)** $\int_a^{a+1}\Theta(u,t)du=\arg(a+it)\in(0,\pi)$ for all real $a$: both sides have $a$-derivative $-t/(a^2+t^2)$ and tend to $0$ as $a\to\infty$.

* **(P4)** For $u>v>0$ the ratio $\arctan\frac tu/\arctan\frac tv$ is strictly increasing in $t>0$. Indeed $t\frac{d}{dt}\log\arctan\frac tu=g(\frac tu)$ with $g(y)=\frac y{(1+y^2)\arctan y}$, and $g$ is decreasing because $(1-y^2)\arctan y<y$. Consequently, if $c_i,c'_j>0$, all $u_i>$ all $v_j>0$ and $\sum_i\frac{c_i}{u_i}\ge\sum_j\frac{c'_j}{v_j}$, then $\sum_ic_i\arctan\frac t{u_i}>\sum_jc'_j\arctan\frac t{v_j}$ for all $t>0$: the quotient of the two sums is increasing and is $\ge1$ at $t\to0$.

**Lemma 3.1.** For $a_0\ge-\frac12$, $A>0$, $B\ge1$: $\theta>0$; $\theta$ increases in $A$ for fixed $B\geq 1$, and increases in $B\in[1,\infty)$ for fixed $A$.
*Proof.* The integrand is positive by (P2), so $\theta>0$ and $\theta$ increases with $A$. Since $a_0+B+u\ge\frac12$, (P1) gives the monotonicity in $B$. ∎

As $A>1$, $B>\frac12$, $A+B\ge2$, after exchanging names we may assume $A\le B$, and then $B\ge1$. So $\theta>0$ always.

**Case I: $\min(s,d-s)\le3$, i.e. $A\le2$.** By Lemma 3.1 and (P3)
$$\theta\le\theta(a_0;2,B;t)=\int_{a_0}^{a_0+2}\Theta-\int_0^2\Theta(a_0+B+u,t)du<\arg(a_0+it)+\arg(a_0+1+it)\le\arg(-\tfrac12+it)+\arg(\tfrac12+it)=\pi,$$
because $-\frac12+it$ and $\frac12+it$ are mirror images. This proves the first two statements of Theorem 1 for every $d$.

**Case II: $d\le11$, $2<A\le B$.** Let $D=\frac{13}2\ge A+B$. Then $A\le\frac D2$, $B\le D-A$ and $\theta(a_0;A,B;t)\le\theta(a_0;A,D-A;t)=\int_{a_0}^{a_0+A}\Theta-\int_{a_0+D-A}^{a_0+D}\Theta$. The $A$-derivative of the right side is $\Theta(a_0+A,t)-\Theta(a_0+D-A,t)\ge0$ by (P1). Hence
$$\theta(a_0;A,B;t)\le\theta(a_0;\tfrac{13}4,\tfrac{13}4;t),$$
which is the pair $d=11$, $s=\frac{11}2$. It remains to bound this by $\pi$ for $a_0=-\frac12,0,\frac12,1,\dots$

*$l\ge1$.* By Lemma 3.1 and (P3), $\theta(a_0;\frac{13}4,\frac{13}4;t)\le\theta(a_0;4,4;t)=\sum_{j=0}^3[\arg(a_0+j+it)-\arg(a_0+j+4+it)]$. For $x>0$
$$\arg(x+it)-\arg(x+4+it)=\arctan\frac{4t}{x(x+4)+t^2}\le\arctan\frac2{\sqrt{x(x+4)}} ,$$
decreasing in $x$. For $l\ge2$ ($a_0\ge\frac12$) the sum is $\le\arctan\frac43+\frac4{\sqrt{33}}+\frac4{\sqrt{65}}+\frac4{\sqrt{105}}<2.52<\pi$. For $l=1$ the term $j=0$ is $\frac\pi2-\arctan\frac t4$, and the terms $j=1,2,3$ have $x(x+4)=5,12,21$. If $t\le\frac12$ they add up to at most $4t(\frac15+\frac1{12}+\frac1{21})<0.67$, so $\theta<\frac\pi2+0.67<\pi$. If $t\ge\frac12$, then $\theta\le\frac\pi2-\arctan\frac18+\arctan\frac2{\sqrt5}+\frac\pi6+\arctan\frac2{\sqrt{21}}<\frac\pi2+1.541<\pi$, since $\frac\pi2>1.5707$.

*$l=0$.* By (P3) $\int_{-1/2}^{3/2}\Theta=\arg(-\frac12+it)+\arg(\frac12+it)=\pi$, so
$$\pi-\theta(-\tfrac12;\tfrac{13}4,\tfrac{13}4;t)=\int_{11/4}^6\Theta(u,t)du-\int_{3/2}^{11/4}\Theta(u,t)du .$$
As $\Theta$ is decreasing in $u$, $\int_{3/2}^{11/4}\Theta\le\frac54\int_{3/2}^{5/2}\Theta=\frac54\arctan\frac{2t}3$ and $\int_{11/4}^{4}\Theta\ge\frac54\int_3^4\Theta=\frac54\arctan\frac t3$. Therefore
$$\pi-\theta\ \ge\ \arctan\frac t4+\arctan\frac t5-\frac54\Bigl(\arctan\frac{2t}3-\arctan\frac t3\Bigr).$$
Now $\frac14+\frac15+\frac54\cdot\frac13=\frac{52}{60}>\frac{50}{60}=\frac54\cdot\frac23$ and $3,4,5>\frac32$. So the right side is positive for all $t>0$ by (P4), $\theta<\pi$, and Theorem 1 is proved. ∎

*Second check of the last inequality, without (P4).* $\arctan\frac{2t}3-\arctan\frac t3=\arctan\frac{3t}{9+2t^2}\le\frac{3t}{9+2t^2}$, and $\arctan x\ge\frac{3x}{3+x^2}$ for $x\ge0$ (the derivative of the difference is $\frac{4x^4}{(1+x^2)(3+x^2)^2}\ge0$). With $X=t^2$ the right side is at least $t$ times
$$\frac{12}{48+X}+\frac{15}{75+X}-\frac{15}{4(9+2X)}=\frac{4320+12087X+201X^2}{4(9+2X)(48+X)(75+X)}>0 .$$

**$(12,6)$ is not good.** Here $\pi-\theta_0(t)=\int_3^{13/2}\Theta-\int_{3/2}^3\Theta$ and $\Theta(u,t)/t\to\psi'(u)$ as $t\to0$. So $\lim_{t\to0}(\pi-\theta_0(t))/t=\psi(\frac{13}2)+\psi(\frac32)-2\psi(3)=-4\log2-1+2(1+\frac13+\frac15+\frac17+\frac19+\frac1{11})=-0.0161\ldots<0$, and $\operatorname{Im}k_0(\tau)<0$ for small $\tau>0$.

### 3.1 Addition (not part of the statements): all good pairs with integer $s=n$
**Proposition 3.2.** For integers $1<n<d$ the pair $(n,d)$ is good if and only if $\min(n,d-n)\le3$, or $d\le11$, or $(\min(n,d-n),d)\in\{(4,12),(5,12),(4,13),(4,14),(4,15)\}$.
*Proof.* Write $a(u)=\arctan\frac tu=\int_u^{u+1}\Theta$ for $u>0$. By symmetry let $n\le d-n$, and by Theorem 1 let $n\ge4$, $d\ge12$. With $\beta=\frac{d-n}2$, (P3) gives for $l=0$
$$\pi-\theta_0(t)=\int_\beta^{\beta+\frac{n+1}2}\Theta-\int_{3/2}^{n/2}\Theta,\qquad \lim_{t\to0}\frac{\pi-\theta_0(t)}t=\kappa(n,d):=\psi(\tfrac32)+\psi(\tfrac{d+1}2)-\psi(\tfrac n2)-\psi(\tfrac{d-n}2).$$
*Not good.* If $\kappa(n,d)<0$ then $\operatorname{Im}k_0(\tau)<0$ for small $\tau>0$. $\kappa(n,d)$ decreases in $n\le\frac d2$ and in $d$, because $\psi'$ is positive and decreasing. Now $\kappa(6,12)<0$, $\kappa(5,13)=\frac14+\frac15+\frac16-\frac23=-\frac1{20}$, and $\kappa(4,16)=-4\log2+1+2\sum_{j=1}^8\frac1{2j-1}-\sum_{j=1}^5\frac1j=-0.0123\ldots$ So only the five listed pairs remain.
*Good, $l\ge1$.* $(5,12)$: $(A,B)=(3,4)$ and $\theta\le\theta(a_0;4,4;t)<\pi$ by §3. $(4,d)$, $12\le d\le15$: $A=\frac52$, $B\le6$, so $\theta\le\theta(a_0;3,6;t)=\sum_{j=0}^2[\arg(a_0+j+it)-\arg(a_0+j+6+it)]$, where each term with $x=a_0+j>0$ is at most $\arctan\frac3{\sqrt{x(x+6)}}$. For $l\ge2$ the sum is $<2.34$; for $l=1$ it is $<\frac\pi2+\arctan\frac3{\sqrt7}+\arctan\frac34<\frac\pi2+1.50<\pi$.
*Good, $l=0$.* $(5,12)$: $\pi-\theta_0=a(\frac72)+a(\frac92)+a(\frac{11}2)-a(\frac32)>0$ by (P4), as $\frac27+\frac29+\frac2{11}>\frac23$. For $n=4$: as $\Theta$ is decreasing, $\int_\beta^{\beta+5/2}\Theta\ge a(\beta)+a(\beta+1)+\frac12a(\beta+2)$ and $\int_{3/2}^2\Theta=a(\frac32)-\int_2^{5/2}\Theta\le a(\frac32)-\frac12a(2)$. By (P4) $\pi-\theta_0>0$ if $\frac1\beta+\frac1{\beta+1}+\frac1{2(\beta+2)}+\frac14>\frac23$; this holds for $\beta=4,\frac92,5$, i.e. $d=12,13,14$. For $d=15$ ($\beta=\frac{11}2$) use the sharper $\int_2^{5/2}\Theta\ge a(2)-a(\frac52)+\frac12a(3)$. Then $\pi-\theta_0\ge f(t):=a(\frac{11}2)+a(\frac{13}2)+\frac12a(\frac{15}2)+a(2)+\frac12a(3)-a(\frac32)-a(\frac52)$, $f(0)=0$, and the numerator of $f'(t)$ is a polynomial in $t^2$ all of whose coefficients are positive (exact rational arithmetic, `check_integer_pairs.py`). ∎

So Theorem 5 holds in addition for $(n,d)=(4,12),(8,12),(5,12),(7,12),(4,13),(9,13),(4,14),(10,14),(4,15),(11,15)$.

## 4. Size of $b_l$; degenerate good pairs

Let $\kappa(s,d)=\psi(\frac32)+\psi(\frac{d+1}2)-\psi(\frac s2)-\psi(\frac{d-s}2)$ for real $s$, as in §3.1.

**Lemma 4.1.** Let $(s,d)$ be good. Each $b_l$ is continuous, even, positive off $0$, and
(i) $|\tau|^{d+1-s}b_l(\tau)$ has a finite positive limit as $|\tau|\to\infty$; (ii) $b_1(0)>0$; (iii) for $l\ge2$, $b_l(\tau)/\tau^2$ has a finite positive limit at $0$;
(iv) $\kappa\ge0$; if $\kappa>0$ then $b_0(\tau)/\tau^2$ has a finite positive limit at $0$, and if $\kappa=0$ then $b_0(\tau)/\tau^4$ has one;
(v) if $s\in\mathbb Z$, then $\kappa\ne0$.

*Proof.* (i) By Stirling $|k_l(2t)|\sim t^{s-d-1}$, and $\Theta(a,t)=\frac\pi2-\frac at+\frac1{2t}+O(t^{-2})$ uniformly for bounded $a$, so $\theta=\frac{AB}t+O(t^{-2})$ and $\tau\operatorname{Im}k_l=2t|k_l|\sin\theta\sim2AB\,t^{s-d-1}$. (ii) is 2(c). (iii) $k_l(0)>0$ and $\theta/t\to\int_0^A[\psi'(a_0+u)-\psi'(a_0+B+u)]du>0$ as $t\to0$.
(iv) Let $\alpha=\frac s2,\beta=\frac{d-s}2$ and $\Delta(t)=\pi-\theta_0(t)=\int_\beta^{\alpha+\beta+1/2}\Theta-\int_{3/2}^\alpha\Theta$ (by (P3) as above). This is a real-analytic odd function of $t$ with $\Delta'(0)=\kappa$. Also $k_0(0)<0$ and $\operatorname{Im}k_0(2t)=|k_0(2t)|\sin\Delta(t)$. As the pair is good, $\Delta>0$ for small $t>0$, so $\kappa\ge0$, and the claim for $\kappa>0$ follows. Let $\kappa=0$. In Case I of §3, $\Delta(t)\ge\int_0^2\Theta(B-\frac12+u,t)du$, which gives $\kappa>0$; so now $\alpha,\beta>\frac32$. From $\psi(b)-\psi(a)=\int_0^\infty\frac{e^{-au}-e^{-bu}}{1-e^{-u}}du$ and $-\psi''(a)=\int_0^\infty\frac{u^2e^{-au}}{1-e^{-u}}du$,
$$\kappa=\int_0^\infty w\,du,\quad \Delta'''(0)=-\int_0^\infty u^2w\,du,\quad w(u)=\frac{e^{-\alpha u}+e^{-\beta u}-e^{-3u/2}-e^{-(\alpha+\beta+1/2)u}}{1-e^{-u}} .$$
*$w$ changes sign exactly once on $(0,\infty)$, from $+$ to $-$:* with $a=\alpha-\frac32>0$, $b=\beta-\frac32>0$, $c=\alpha+\beta-1=a+b+2$, the numerator times $e^{3u/2}$ is $N(u)=e^{-au}+e^{-bu}-1-e^{-cu}$, and $e^{cu}N'(u)=c-ae^{(c-a)u}-be^{(c-b)u}$ decreases strictly from $c-a-b=2$ to $-\infty$. So $N$ first increases from $N(0)=0$ and then decreases to $-1$; it has exactly one zero $u_0>0$. Hence $\int(u^2-u_0^2)w\,du<0$, and $\int w=0$ gives $\Delta'''(0)>0$.
(v) Let $O_k=\sum_{j=1}^k\frac1{2j-1}$, $H_k=\sum_{j=1}^k\frac1j$; $\psi(k)=-\gamma_E+H_{k-1}$, $\psi(k+\frac12)=-\gamma_E-2\log2+2O_k$. *Both $s,d-s$ even:* $\kappa=-4\log2+$ rational $\ne0$. *$\{s,d-s\}=\{2m,2k+1\}$:* $\kappa=0$ means $2O_k-2=\sum_{j=m}^{m+k}\frac1j$. For $k=0$ the left side is negative. For $k\ge1$ the right side has negative 2-adic valuation (among at least two consecutive integers exactly one has the maximal power of 2), while the left side is $2\cdot\frac{\text{integer}}{\text{odd}}$. *$s=2m+1$, $d-s=2k+1$:* $\kappa=0$ means $O_m+O_k=1+O_{m+k+1}$; let $m\ge k$. For $k\le1$ the left side is smaller. For $k=2$ it reads $\frac13=\frac1{2m+1}+\frac1{2m+3}+\frac1{2m+5}$ with $m\ge2$; the right side is $>\frac13$ for $m\le3$ and $<0.28$ for $m\ge4$. For $k\ge3$, $O_{m+k+1}-O_m\le O_{2k+1}-O_k<O_k-1$: indeed $2O_k-1-O_{2k+1}$ is $0.11\ldots>0$ for $k=3$ and increases with $k$, as $\frac2{2k+1}>\frac1{4k+3}+\frac1{4k+5}$. ∎

**Degenerate pairs (numerical; not used).** For $d=12$ the equation $\kappa(s,12)=0$ has the root $s^*=5.35471260\ldots$. For the pair $(s^*,12)$ one has $A,B\le4$, so $0<\theta_l<\pi$ for $l\ge1$ by §3; for $l=0$ it is confirmed on a grid, with $b_0(\tau)/\tau^4$ tending to a positive constant. The same is seen for the other $d\ge12$ tested. For the pairs of Theorem 1, $\kappa>0$: in Case I by the proof of (iv), and in Case II by the strict inequality $\frac{52}{60}>\frac{50}{60}$ in §3. Necessarily $\kappa\ge0$ for a good pair; numerically ($12\le d\le200$) a pair is good exactly when $\kappa(s,d)\ge0$. This converse is an observation and is not used.

## 5. Theorem 3

For $\varphi$ on $(0,\infty)$ let $\Phi(\tau)=\int_0^\infty\varphi(u)u^{s-1+i\tau}du$. Call $\varphi$ *admissible for $l$* if $\sup_\tau|\Phi(\tau)|^2/b_l(\tau)<\infty$. If $\varphi\in C_c^\infty(0,\infty)$, then $\Phi$ is smooth and decays faster than any power. So by Lemma 4.1:
* $l=1$: every $\varphi\in C_c^\infty(0,\infty)$ is admissible. So is $\varphi(u)=u\eta(u)$ with $\eta\in C_c^\infty([0,\infty))$, since $\Phi(\tau)=\frac{(-1)^N}{(s+1+i\tau)\cdots(s+N+i\tau)}\int\eta^{(N)}(u)u^{s+N+i\tau}du$ for every $N$;
* $l\ge2$, and $l=0$ if $\kappa>0$: every $\varphi\in C_c^\infty(0,\infty)$ with $\int\varphi u^{s-1}du=\Phi(0)=0$;
* $l=0$ if $\kappa=0$: every $\varphi\in C_c^\infty(0,\infty)$ with $\int\varphi u^{s-1}du=\int\varphi u^{s-1}\log u\,du=0$.

Let $\mathcal A_l$ be the set of these $\varphi\in C_c^\infty(0,\infty)$. For $\psi(u)=\varphi(|u|)Y(\hat u)$, $Y\in\mathcal H_l$, put $W_\mu(x,r)=r^{-s}\int\psi(\frac{y-x}r)d\mu(y)$.

**Proposition 5.1.** Let $(s,d)$ be good, $\varphi$ admissible for $l$, and $\nu=h\,dx$ with $0\le h\in C_c^\infty$. Then $\int\!\int_0^\infty|W_\nu|^2\frac{dr}rd\nu\le C_\psi\int|R^s\nu|^2d\nu$.
*Proof.* Let $\|Y\|_{L^2(\sigma)}=1$ and complete $Y$ to an orthonormal basis. Substituting $u=|y-x|/r$, $\int_0^\infty W_\nu(x,r)r^{-i\tau}\frac{dr}r=\Phi(\tau)M_Y(x,\tau)$ with $M_Y(x,\tau)=\int|y-x|^{-s-i\tau}Y(\widehat{y-x})d\nu(y)$; the double integral is absolutely convergent because $s<d$. By Plancherel in $\log r$, the hypothesis, $b_{l'}\ge0$ for all $l'$, and Theorem 2(b),
$$\int_0^\infty|W_\nu|^2\frac{dr}r=\frac1{2\pi}\int|\Phi|^2|M_Y|^2d\tau\le C_\psi\int b_l|M_Y|^2d\tau\le C_\psi\iint B_x\,d\nu d\nu .$$
Integrate in $d\nu(x)$ and use Theorem 2(a). ∎

**Proposition 5.2.** Let $\mu$ be finite with $\mu(B(x,r))\le r^s$ and $\mathcal R(\mu)=\sup_\varepsilon\int|R^s_\varepsilon\mu|^2d\mu<\infty$. There are $\nu_i=h_idx$, $0\le h_i\in C_c^\infty$, with $\nu_i\to\mu$ weakly (against bounded continuous functions), $\nu_i(B(x,r))\le r^s$, and $\limsup_i\int|R^s\nu_i|^2d\nu_i\le2\mathcal R(\mu)+C\mu(\mathbb R^d)$.
*Proof.* Let $0\le\eta\in C_c^\infty(B(0,1))$, $\int\eta=1$, $\eta_\delta=\delta^{-d}\eta(\cdot/\delta)$, $\mu_M=\mu|_{B(0,M)}$, $\nu=\mu_M*\eta_\delta$. Then $R^s\nu(x)=\int K_\delta(x-y)d\mu_M(y)$ with $K_\delta=K*\eta_\delta=\delta^{-s}K_1(\cdot/\delta)$. Since $K\in L^1_{loc}$ and $|\nabla K(u)|\le C|u|^{-s-1}$, scaling gives $|K_\delta(u)|\le C(|u|+\delta)^{-s}$, $|\nabla K_\delta(u)|\le C(|u|+\delta)^{-s-1}$, and $|K_\delta-K|(u)\le C\delta|u|^{-s-1}$ for $|u|\ge2\delta$. The growth of $\mu$ gives $\int\delta(|x-y|+\delta)^{-s-1}d\mu(y)\le C$ for every $x$ (dyadic annuli). Hence $|R^s\nu(x)-R^s_\delta\mu_M(x)|\le C$, and $|R^s\nu(x+v)-R^s\nu(x)|\le C$ for $|v|\le\delta$. So
$$\int|R^s\nu|^2d\nu=\iint|R^s\nu(x+v)|^2\eta_\delta(v)dv\,d\mu_M(x)\le2\int|R^s_\delta\mu_M|^2d\mu_M+C\mu(\mathbb R^d).$$
For fixed $\delta$, as $M\to\infty$, $R^s_\delta\mu_M\to R^s_\delta\mu$ boundedly (by $\delta^{-s}\mu(\mathbb R^d)$), so $\int|R^s_\delta\mu_M|^2d\mu_M\to\int|R^s_\delta\mu|^2d\mu\le\mathcal R(\mu)$. Take $\delta_i\to0$ and then $M_i$ large. ∎

**Proof of Theorem 3 for admissible $\varphi$.** Also for $\psi(u)=u_j\eta(|u|)$ the function $\psi((y-x)/r)$ is bounded and continuous in $(x,y)$. So for each $r$, $\int|W_{\nu_i}(x,r)|^2d\nu_i(x)=r^{-2s}\iiint\psi(\frac{y-x}r)\psi(\frac{z-x}r)d\nu_i^{\otimes3}\to\int|W_\mu(x,r)|^2d\mu(x)$. Fatou in $\frac{dr}r$ and Propositions 5.1, 5.2 give
$$\int\!\int_0^\infty|W_\mu|^2\frac{dr}rd\mu\le C_\psi\bigl(2\mathcal R(\mu)+C\mu(\mathbb R^d)\bigr).\tag{5.1}$$
By the list above this is Theorem 3, except in the case $l=0$, $\kappa=0$, $\int\varphi u^{s-1}\log u\,du\ne0$. In that case $s\notin\mathbb Z$ by Lemma 4.1(v). If $\operatorname{supp}\varphi\subset(0,R_0)$, then $|W_\mu(x,r)|\le C_\psi r^{-s}\mu(B(x,R_0r))$, so the left side of (5.1) is at most $C_\psi\int\!\int_0^\infty(\mu(B(x,r))/r^s)^2\frac{dr}rd\mu$. This is bounded by Theorem 4(a), whose proof uses only admissible functions. ∎

The moment condition cannot be dropped for even $l$ and $s=n\in\mathbb Z$. Let $\mu=c\,\mathcal H^n|_{L\cap B(0,1)}$ with an $n$-plane $L\ni0$. For $x\in L$, $|x|<\frac12$ and small $r$, $W_\mu(x,r)=c\int\varphi u^{n-1}du\int_{S\cap L}Y$ does not depend on $r$. If it is not $0$, the left side of the inequality is infinite, while $R^n$ is bounded on $L^2(\mu)$.

## 6. Theorem 4

### 6.1 Rigidity
**Lemma 6.1.** Let $(s,d)$ be good, $s\notin\mathbb Z$, and let $\nu\ne0$ be a measure such that $\int\varphi(|y-x|)Y(\widehat{y-x})d\nu(y)=0$ for all $x\in\operatorname{supp}\nu$, all $l\ge0$, $Y\in\mathcal H_l$, $\varphi\in\mathcal A_l$. Then $\nu=c\,\delta_{x_0}$.
*Proof.* Fix $x\in\operatorname{supp}\nu$ and let $L(\varphi,g)=\int\varphi(|y-x|)g(\widehat{y-x})d\nu(y)$. For $l=1$, $L(\cdot,Y)=0$. For $l\ge2$ (and $l=0$, $\kappa>0$) $L(\cdot,Y)$ vanishes on the kernel of $\varphi\mapsto\int\varphi u^{s-1}$, so $L(\varphi,Y)=c(Y)\int\varphi u^{s-1}du$. For $l=0$, $\kappa=0$, $L(\varphi,1)=\int\varphi(u)u^{s-1}(c+c'\log u)du$; since $L(\varphi,1)\ge0$ for $\varphi\ge0$, $c+c'\log u\ge0$ on $(0,\infty)$, so $c'=0$. Hence $L(\varphi,g)=c(g)\int\varphi u^{s-1}du$ for all $\varphi\in C_c^\infty(0,\infty)$ and all finite sums $g$ of spherical harmonics. Taking a fixed $\varphi_0\ge0$ with $\int\varphi_0u^{s-1}=1$ shows that $c$ extends to a positive functional on $C(S)$, i.e. to a finite measure $\sigma_x$. So in polar coordinates around $x$, $\nu|_{\mathbb R^d\setminus\{x\}}=u^{s-1}du\otimes\sigma_x$, and
$$\nu(x+\lambda E)=\lambda^s\nu(x+E)\qquad(\lambda>0,\ E\subset\mathbb R^d\setminus\{0\}\text{ Borel}).\tag{6.1}$$
Suppose $V=\operatorname{supp}\nu$ has at least two points. By (6.1) $V$ is invariant under all dilations centred at any of its points. If $x\ne y$ are in $V$, then $x+\lambda(y-x)\in V$ and $y+\lambda(x-y)\in V$ for all $\lambda>0$, so $V$ contains the line through $x,y$. Being closed, $V$ is an affine subspace, $k=\dim V\ge1$. $\nu$ has no atom: if $\nu(\{x_0\})>0$, take $x\in V\setminus\{x_0\}$; by (6.1) all points $x+\lambda(x_0-x)$, $1\le\lambda\le2$, are atoms of mass $\ge\nu(\{x_0\})$, which contradicts local finiteness. So $\nu(B(x,r))=c(x)r^s$ with $0<c(x)<\infty$ for all $x\in V$, $r>0$, and $B(x,r)\subset B(y,r+|x-y|)$, $r\to\infty$, shows that $c(x)=c$ is constant. For $\rho<1$, the trace on $V$ of a unit ball centred on $V$ contains the traces of at least $c_k\rho^{-k}$ disjoint $\rho$-balls centred on $V$, and is covered by $C_k\rho^{-k}$ such balls. So $c_k\rho^{s-k}\le1\le C_k\rho^{s-k}$ for all $\rho<1$, i.e. $s=k\in\mathbb Z$, a contradiction. ∎

(For $s\in\mathbb Z$ the same proof, with the uniqueness of uniformly distributed measures (Mattila, Thm 3.4), gives $\nu=c\delta_{x_0}$ or $\nu=c\mathcal H^s|_V$ with an $s$-plane $V$. Not used.)

### 6.2 The energy estimate
Let $\mathcal D$ be a dyadic lattice of half-open cubes, $D_\nu(Q)=\nu(3Q)\ell(Q)^{-s}$, $\mathcal D_m(Q)$ the $2^{md}$ subcubes of side $2^{-m}\ell(Q)$, $Q^{(m)}$ the $m$-th ancestor, $x_Q$ the centre, $NQ$ the concentric dilate.

**Proposition 6.2.** Let $(s,d)$ be good, $s\notin\mathbb Z$. For all $\nu=h\,dx$, $0\le h\in C_c^\infty$: $\ \Sigma:=\sum_{Q\in\mathcal D}D_\nu(Q)^2\nu(Q)\le C(d,s)\int|R^s\nu|^2d\nu$.

*Step 1, good cubes.* $\Sigma<\infty$: for $\ell(Q)\le1$, $D_\nu(Q)\le C\|h\|_\infty\ell(Q)^{d-s}$; for $\ell(Q)\ge1$, $D_\nu(Q)\le\nu(\mathbb R^d)\ell(Q)^{-s}$. Let $\eta=\frac143^{-4d}$. Call $Q$ good for $\nu$ if $\nu(Q)>0$ and
(i) $\nu(Q)\ge\eta\,\nu(3Q)$; (ii) $\nu(B(x_Q,2^m\ell(Q)))\le4\cdot2^{(s+1)m}\nu(3Q)$ for all $m\ge1$; (iii) $\sum_{Q'\in\mathcal D_m(Q)}D_\nu(Q')^2\nu(Q')\le4\cdot2^mD_\nu(Q)^2\nu(Q)$ for all $m\ge1$.
*The cubes that are not good contribute at most $\frac34\Sigma$.*
If (i) fails, one of the $3^d$ cubes of the same size in $3Q$, say $\tilde Q$, has $\nu(\tilde Q)\ge3^{-d}\nu(3Q)$, so $D_\nu(Q)\le3^dD_\nu(\tilde Q)$, $\nu(Q)\le\eta3^d\nu(\tilde Q)$ and $D_\nu(Q)^2\nu(Q)\le\eta3^{3d}D_\nu(\tilde Q)^2\nu(\tilde Q)$. Each $\tilde Q$ serves at most $3^d$ cubes: total $\le\frac14\Sigma$.
If (ii) fails for some $m$, then, since $B(x_Q,2^m\ell(Q))\subset3Q^{(m)}$, $D_\nu(Q^{(m)})>4\cdot2^mD_\nu(Q)$. Summing $D_\nu(Q)^2\nu(Q)<\frac1{16}4^{-m}D_\nu(Q^{(m)})^2\nu(Q)$ over the $Q$ with $Q^{(m)}=P$, then over $P$ and $m$: total $\le\frac14\Sigma$.
If (iii) fails for some $m$, $D_\nu(Q)^2\nu(Q)<\frac142^{-m}\sum_{\mathcal D_m(Q)}D_\nu(Q')^2\nu(Q')$; summing over $Q$ and $m$: total $\le\frac14\Sigma$.

*Step 2, a countable family.* For every $l$ choose a countable $\mathcal C_l\subset\mathcal A_l$ such that each $\varphi\in\mathcal A_l$ is a uniform limit of $\varphi_i\in\mathcal C_l$ with supports in one compact subset of $(0,\infty)$. Enumerate all $\psi_j=\varphi_j(|u|)Y_j(\hat u)$, $\varphi_j\in\mathcal C_l$, $Y_j\in\{Y_{lm}\}$, let $C_j$ be the constant of Proposition 5.1 for $\psi_j$, $w_j=2^{-j}/(1+C_j)$, and
$$\mathcal S_N(Q;\nu)=\sum_{j\le N}w_j\int_{NQ}\int_{\ell(Q)/N}^{N\ell(Q)}|W^j_\nu(x,r)|^2\frac{dr}rd\nu(x).$$
By Proposition 5.1 and bounded overlap, $\sum_{Q\in\mathcal D}\mathcal S_N(Q;\nu)\le C(N)\int|R^s\nu|^2d\nu$ for smooth $\nu$.

*Step 3, claim: there are $N,\delta>0$ depending on $d,s$ (and on the fixed family) with $\mathcal S_N(Q;\nu)\ge\delta D_\nu(Q)^2\nu(Q)$ for every measure $\nu$ and every cube $Q$ good for $\nu$.* Otherwise for every $N$ there is a counterexample with $\delta=\frac1N$. Both sides scale in the same way under $\nu\mapsto c\,\nu(x_0+\ell\,\cdot)$, namely by $c^3\ell^{2s}$. So we may assume $Q=Q_0=[0,1)^d$, $\nu_N(3Q_0)=1$, $\nu_N(Q_0)\ge\eta$ and $\mathcal S_N(Q_0;\nu_N)<\frac1N$. By (ii) $\sup_N\nu_N(B(0,R))<\infty$ for all $R$; pass to a subsequence with $\nu_N\to\nu$ vaguely. Then $\nu(\overline{Q_0})\ge\eta$. For fixed $j$, $W^j_{\nu_N}\to W^j_\nu$ locally uniformly on $\mathbb R^d\times(0,\infty)$. So $\int g\int_a^b|W^j_\nu|^2\frac{dr}rd\nu=\lim\int g\int_a^b|W^j_{\nu_N}|^2\frac{dr}rd\nu_N=0$ for $0\le g\in C_c(\mathbb R^d)$, $0<a<b$. By continuity $W^j_\nu(x,r)=0$ for all $x\in\operatorname{supp}\nu$, $r>0$, all $j$, and by the choice of $\mathcal C_l$ Lemma 6.1 applies: $\nu=c\delta_{x_0}$, $x_0\in\overline{Q_0}$, $c\ge\eta$. Fix $m\ge1$. The compact set $\overline{Q_0}\setminus B(x_0,2^{-m})$ is $\nu$-null, so $\nu_N(Q_0\cap B(x_0,2^{-m}))\ge\frac\eta2$ for large $N$. This set meets at most $3^d$ cubes of $\mathcal D_m(Q_0)$, so some $Q'\in\mathcal D_m(Q_0)$ has $\nu_N(Q')\ge3^{-d}\frac\eta2$ and $D_{\nu_N}(Q')\ge2^{ms}\nu_N(Q')$. By (iii) $2^{2ms}(3^{-d}\eta/2)^3\le4\cdot2^m$ for every $m\ge1$. As $2s>1$ this is false for large $m$.

*Conclusion.* $\frac14\Sigma\le\sum_{Q\text{ good}}D_\nu(Q)^2\nu(Q)\le\delta^{-1}\sum_{\mathcal D}\mathcal S_N(Q;\nu)\le C\int|R^s\nu|^2d\nu$. ∎

### 6.3 Theorem 4(a)
Let $\mathcal W(\mu)=\int\!\int_0^\infty(\mu(B(x,r))/r^s)^2\frac{dr}rd\mu(x)$; we may assume $\mathcal R(\mu)<\infty$. If $2^{k-1}\le r<2^k$, $x\in Q\in\mathcal D$, $\ell(Q)=2^k$, then $B(x,r)\subset3Q$; so $\mathcal W(\nu)\le C\sum_{\mathcal D}D_\nu(Q)^2\nu(Q)$. Take $\nu_i\to\mu$ from Proposition 5.2. For each $r$, $\int\mu(B(x,r))^2d\mu(x)$ is the $\mu^{\otimes3}$-measure of the open set $\{|x-y|<r,|x-z|<r\}$, hence lower semicontinuous under weak convergence. Fatou in $r$ and Proposition 6.2 give $\mathcal W(\mu)\le\liminf\mathcal W(\nu_i)\le C\liminf\int|R^s\nu_i|^2d\nu_i\le C(\mathcal R(\mu)+\mu(\mathbb R^d))$. ∎

*Second route (independent of 6.1–6.2).* Apply (5.1) to the components of $\psi(u)=u\varphi(|u|)$, $\varphi$ from (JNT) ($l=1$, admissible for every good pair). By bounded overlap $\sum_{\mathcal D}\mathcal S^A_\mu(Q)\le C(A)(\mathcal R(\mu)+\mu(\mathbb R^d))$, and (JNT), Theorem 3.1 with (2.3), gives (a).

### 6.4 Growth (David) and Theorem 4(b)
**Lemma 6.3.** Let $\mu$ be a non-atomic measure and $\|R^s_\varepsilon(f\mu)\|_{L^2(\mu)}\le N_0\|f\|_{L^2(\mu)}$ for all $\varepsilon>0$. Then $\mu(B(x,r))\le C(d,s)N_0r^s$ for all balls.
*Proof.* Let $Q$ be a closed cube, $\ell=\ell(Q)$, $\lambda=\mu(Q)\ell^{-s}>0$. Divide it into $M^d$ closed cubes of side $\ell/M$, $M=M(d)\ge16\sqrt d+2$, and let $Q_1$ (centre $c_1$) be one with $\mu(Q_1)\ge M^{-d}\mu(Q)$. Let $Q_2$ (centre $c_2$) be another with $|c_1-c_2|\ge4\sqrt d\,\ell/M$, and $e=\frac{c_1-c_2}{|c_1-c_2|}$. For $x\in Q_1$, $y\in Q_2$, $x-y$ differs from $c_1-c_2$ by at most $\frac14|c_1-c_2|$, so $K(x-y)\cdot e\ge\frac35|x-y|^{-s}\ge c\ell^{-s}$. For $\varepsilon<\ell/M$ testing with $1_{Q_2}$ on $Q_1$ gives $c\,\ell^{-s}\mu(Q_1)\mu(Q_2)\le N_0(\mu(Q_1)\mu(Q_2))^{1/2}$, so $\mu(Q_2)\le CN_0^2\ell^{2s}/\mu(Q_1)\le C\frac{N_0^2}{\lambda^2}\mu(Q)$. The remaining subcubes lie in the closed cube $Q'$ with centre $c_1$ and side $\ell/2$. So $\mu(Q')\ge(1-C_1\frac{N_0^2}{\lambda^2})\mu(Q)$. If $\lambda\ge C_2N_0$ with $C_1/C_2^2\le1-2^{-s/2}$, then $\mu(Q')\ell(Q')^{-s}\ge2^{s/2}\lambda$. Iterating we get cubes $Q^k$ of side $2^{-k}\ell$, centres converging to some $x_\infty$, $\mu(Q^k)\ge\mu(Q)\prod_{i<k}(1-\frac{C_1}{C_2^2}2^{-si})\ge c\,\mu(Q)$. So $\mu(\{x_\infty\})>0$, a contradiction. Hence $\lambda<C_2N_0$. ∎

**(b)** Let $\Lambda=CN_0$ be the growth constant (we may take $N_0>0$), $\nu=\Lambda^{-1}\mu|_Q$. Then $\nu(B(x,r))\le r^s$, and $\sup_\varepsilon\int|R^s_\varepsilon\nu|^2d\nu=\Lambda^{-3}\sup_\varepsilon\int_Q|R^s_\varepsilon(1_Q\mu)|^2d\mu\le\Lambda^{-3}N_0^2\mu(Q)$. By (a) $\int_Q\int_0^\infty(\mu(Q\cap B(x,r))/r^s)^2\frac{dr}rd\mu=\Lambda^3\mathcal W(\nu)\le C(N_0^2+\Lambda^2)\mu(Q)$. ∎

### 6.5 Theorem 4(c)
$1\in L^2(\mu)$, so $\mathcal R(\mu)\le N_0^2\mu(\mathbb R^d)<\infty$, and (a) for $\Lambda^{-1}\mu$ gives $\mathcal W(\mu)<\infty$. So for $\mu$-a.e. $x$, $\int_0^1(\mu(B(x,r))/r^s)^2\frac{dr}r<\infty$. Since $\mu(B(x,r))/r^s\le2^s\mu(B(x,\rho))/\rho^s$ for $r\le\rho\le2r$, $\mu(B(x,r))/r^s\to0$ as $r\to0$. By the density theorem (Mattila, Thm 6.9) $\mu(\operatorname{supp}\mu)\le C\lambda\mathcal H^s(\operatorname{supp}\mu)$ for every $\lambda>0$; so $\mu=0$. ∎

## 7. Theorem 5

**(c)** By Lemma 6.3 $\mu(B(x,r))\le\Lambda r^n$, $\Lambda=CN_0$. Apply (5.1) to $\Lambda^{-1}\mu|_Q$ and the components of $\psi(u)=u\varphi(|u|)$, $\varphi$ from (JNT); this needs only $l=1$, so $\kappa$ plays no role. Rescaling as in 6.4,
$$\int_Q\int_0^\infty\Bigl|\int_Q\tfrac{x-y}{t^{n+1}}\varphi\bigl(\tfrac{|x-y|}t\bigr)d\mu(y)\Bigr|^2\frac{dt}td\mu(x)\le C(N_0^2+\Lambda^2)\mu(Q).$$
The measure $\mu|_Q$ is finite with $\sup_PD_{\mu|_Q}(P)<\infty$. (JNT), Theorem 3.2, bounded overlap, and (2.2) give
$$\int_Q\int_0^\infty\beta_{\mu|Q,2}(x,r)^2\,\frac{\mu(Q\cap B(x,r))}{r^n}\,\frac{dr}rd\mu(x)\le C(N_0^2+\Lambda^2)\mu(Q).\qquad∎$$

**(a)** An $n$-AD-regular measure, $n\ge1$, has no atoms, so (c) applies. Let $x_0\in\operatorname{supp}\mu$, $R\le\operatorname{diam}\operatorname{supp}\mu$, $B=B(x_0,R)$, and let $Q$ be the cube centred at $x_0$ of side $4R$. For $x\in B\cap\operatorname{supp}\mu$ and $r\le R$, $B(x,r)\subset Q$, so $\beta_{\mu|Q,2}(x,r)=\beta_{\mu,2}(x,r)$ and $\mu(Q\cap B(x,r))\ge C_0^{-1}r^n$. Hence $\int_B\int_0^R\beta_{\mu,2}(x,r)^2\frac{dr}rd\mu\le C\mu(Q)\le C'\mu(B)$, which is the criterion (DS). ∎

*Second route for (a), by $l=0$ instead of $l=1$ and without (JNT).* Let $\varphi(u)=e^{-u^2}-2^{-n}e^{-u^2/4}$, $\psi(u)=\varphi(|u|)$. Its transform $\Phi(\tau)=\int_0^\infty\varphi u^{n-1+i\tau}du=\frac12(1-2^{i\tau})\Gamma(\frac{n+i\tau}2)$ converges absolutely, decays exponentially and vanishes at $0$. Since $\kappa(n,d)>0$ by Lemma 4.1(iv),(v), $\sup|\Phi|^2/b_0<\infty$; $\psi$ is bounded and continuous, so the proof of (5.1) applies. With $W_\mu=\phi_r*\mu-\phi_{2r}*\mu$, $\phi=e^{-|x|^2}$, (5.1) for $\Lambda^{-1}\mu|_Q$ gives $\int_Q\int_0^\infty|W_{\mu|Q}|^2\frac{dr}rd\mu\le C\mu(Q)\le CR^n$. For $x\in B$, $r\le R$, $|W_\mu-W_{\mu|Q}|(x,r)\le C\int_{|y-x|\ge R}r|y-x|^{-n-1}d\mu(y)\le C\frac rR$, whose square integrates to at most $CR^n$ over $B\times(0,R]$ with respect to $d\mu\frac{dr}r$. So $\int_B\int_0^R|W_\mu|^2\frac{dr}rd\mu\le CR^n$, and (CGLT) gives the uniform rectifiability. ∎

**(b)** $\mu=\mathcal H^n|_E$ is finite and non-atomic. The argument of (c) with $\mu$ in place of $\mu|_Q$ gives $\int\!\int_0^\infty\beta_{\mu,2}(x,r)^2\frac{\mu(B(x,r))}{r^n}\frac{dr}rd\mu<\infty$, so the inner integral is finite for $\mu$-a.e. $x$. Moreover $0<\Theta^{n,*}(x,\mu)<\infty$ for $\mu$-a.e. $x$ (Mattila, Thm 6.2). (AT) with $p=1$ shows that $\mu$, i.e. $E$, is $n$-rectifiable. ∎

The weight $\mu(B(x,r))/r^n$ matters: the lower density of $\mathcal H^n|_E$ may vanish a priori, so the unweighted Theorem 1.1 of Azzam–Tolsa is not directly applicable.

## 8. Numerical checks (own code, `code_blind_A/`, outputs in `results.txt`)

| Check | Result |
|---|---|
| `check_multiplier.py`: brute-force quadrature of $\int\!\int F(t,\omega\cdot e)P_l\,e^{i\tau t}$ against $2C_0\tau\operatorname{Im}k_l(\tau)$; $(d,s)=(3,1.5),(4,2),(5,2.5),(3,2.4),(2,1.3),(6,3)$, $l=0,1,2,3,6$, $\tau=0.3,1,2.7$ | 90 comparisons: median relative error $1.3\cdot10^{-12}$, 90 % below $1.3\cdot10^{-9}$, largest $2.1\cdot10^{-7}$ (at a value of size $10^{-3}$) |
| `check_identity_radial.py`: Theorem 2(a)+(b) for the density $e^{-\lvert y\rvert^2/2}$; $(3,1.5),(4,2),(5,2.5),(2,1.5),(3,2.5),(6,3)$ and the non-good $(12,6)$ | relative difference $\le3\cdot10^{-11}$ in all seven cases |
| `check_identity_nonradial.py`: two different Gaussians; (a) by 2-d quadrature, (b) at two points by Monte Carlo; $(3,1.5),(4,2),(5,2.5)$ | (a): $3.7\cdot10^{-6}$, $5\cdot10^{-7}$, $4\cdot10^{-7}$; (b): six comparisons, all within $1.5$ standard errors (standard error $0.14$–$0.33\,\%$) |
| `check_good_pairs.py`: $0<\theta_l<\pi$ on a grid in $t$ for all pairs of Theorem 1 tested ($d\le11$ with about 40 values of $s$ each, $12\le d\le1000$ with $\min(s,d-s)\le3$), every inequality of §3, failure of $(12,6)$ | no violation; $\max_t\theta_l=2.21,1.78,1.51,\dots$ for $l=1,2,3,\dots$ at $(11,5.5)$; $\kappa(6,12)=-0.0161674$ |
| `check_integer_pairs.py`: Proposition 3.2 against the grid test for all integer pairs with $d\le40$; exact values used in its proof | complete agreement |
| `check_degenerate.py`: exact arithmetic for Lemma 4.1(v), $d\le160$; the roots $s^*(d)$, $\Delta'''(0)>0$, $b_0\sim\tau^4$ | no integer pair with $\kappa=0$; as stated in §4 |
| `check_theorem3.py`: direct computation of the square function for the Gaussian density, $l=0,1,2,3$, against its Mellin form and the bound of Proposition 5.1 | Mellin form confirmed to $10^{-5}$ or better; inequality holds, ratio at most $0.27$ |
| `check_theorem4.py`: smoothed Cantor measures, up to 10 generations, $(3,1.5),(3,2.4),(4,2.5)$, and a flat 2-plane in $\mathbb R^3$ | $\int\lvert R^s\mu_N\rvert^2d\mu_N$ and $\mathcal W(\mu_N)$ both grow about linearly in $N$ for the Cantor measures; for the plane $\mathcal W$ grows linearly and the first energy saturates |

## 9. Special cases
* $\mu=\mathcal H^n|_L$: $M_{lm}(x,\cdot)$ is concentrated at $\tau=0$ and vanishes for odd $l$; $b_l(0)=0$ for even $l$ is exactly what is needed for $R^n\mu=0$ on $L$.
* $s\to1^+$: $\frac{c(s,d)}{2(s-1)}\to\frac14\pi^{\frac d2-1}\Gamma(\frac d2)$, a finite non-zero limit, so the identity does not degenerate at $s=1$.
* $d-1\le s<d$ is in Case I for every $d$, so the known results for $s=d-1$ and $d-1<s<d$ are recovered.
* The identity holds also for non-good pairs; only the positivity of $b_0$ near $\tau=0$ fails.

## 10. Literature verdict (search of 21 December 2026, not exhaustive)
* **5(a)**: known for $n=1$ (Mattila–Melnikov–Verdera 1996) and $n=d-1$ (Nazarov–Tolsa–Volberg 2014). For $2\le n\le d-2$ it was still listed as open in July 2026 (arXiv:2607.16457, Question 4.4), but a preprint dated 24 September 2026, *Riesz transforms and uniform rectifiability in higher codimension* (reference [47] of arXiv:2612.21895), claims it for all integers $2\le n\le d-2$ (arXiv:2610.32534 also says that a solution "has recently been claimed" there). So 5(a) is **not new as a statement**. I read only the statement of that preprint, not its proof, and did not verify it. It treats AD-regular measures and integer $n$; a keyword search of its text finds no Wolff energy, no non-integer $s$ and no square function identity.
* **5(b)**: known for $n=1$ (David, Léger) and $n=d-1$ (Nazarov–Tolsa–Volberg). **5(c)**: known for $n=1$ in the plane (Azzam–Tolsa) and $n=d-1$ (Dąbrowski–Tolsa). I found no source for $2\le n\le d-2$.
* **4**: known for $s\in(0,1)$ (Mateu–Prat–Verdera) and $s\in(d-1,d)$ (Jaye–Nazarov–Reguera–Tolsa); $s\in(1,d-1)\setminus\mathbb Z$ is called open in arXiv:1602.02821 and arXiv:1612.04754. I found no later source. (arXiv:2609.32179, September 2026, on the rigidity of reflectionless measures, concerns integer dimension under extra assumptions.)
* **1, 2, 3**: I found no source for the identity of Theorem 2 or for the positivity criterion.

## 11. Status
All five theorems are proved above. Black boxes: 5(c) uses (JNT) Theorem 3.2; 5(a) uses this and (DS), or alternatively only (CGLT); 5(b) uses (JNT) Theorem 3.2 and (AT) Theorem 7.1. For the latter the paper gives a sketch, based on its detailed proof of its Theorem 1.1; this is the only imported result whose published proof is a sketch. Theorems 1–4 use only textbook facts. (JNT) Theorem 3.1 appears only in the second route to 4(a).
