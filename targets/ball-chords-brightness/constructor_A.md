Curated by Paata Ivanisvili

# Convex bodies in $\mathbb R^3$ with constant projections and constant chords (or sections) through a point are balls

Problem id: N110 (Bonnesen's question on constant maximal sections and constant projections, Question 10 of the survey [RYZ12]); the results answer the companion question of Gardner
in the same section of the survey, Question 13. Constructor A, 22 December 2026, 04:17–07:10 PT.

Version 2. Sections 3–7.2 (Theorems 1 and 2) are identical with the version of 06:47 PT (md5 4fb66dbdac9caceb9272611837c5e14c); new are Proposition 3 in all dimensions (7.3) and Theorem 4 (7.4), and a factor in Section 9 is corrected.

**Status: PROVED** (Theorems 1, 2 and 4, Proposition 3). N110 itself and Lemma V stay open; Section 9 says where the attempts stopped.

## 1. Claims

A *convex body* is a compact convex set with interior points; $S^2$ is the unit sphere of $\mathbb R^3$, $\sigma$ its surface measure, $o$ the origin.

> **Theorem 1.** Let $K\subset\mathbb R^3$ be a convex body with $o\in\operatorname{int}K$. If all chords of $K$ through $o$ have the same length and all orthogonal projections of $K$ on planes have the same area, then $K$ is a ball centred at $o$.

> **Theorem 2.** Let $K\subset\mathbb R^3$ be a convex body with $o\in\operatorname{int}K$. If all sections of $K$ by planes through $o$ have the same area and all orthogonal projections of $K$ on planes have the same area, then $K$ is a ball centred at $o$.

No smoothness and no closeness to a ball is assumed. Theorem 1 is the affirmative answer to [RYZ12, Question 13].

> **Proposition 3** (Lemma V without the mean term, all dimensions). Let $d\ge3$. For $u\in S^{d-1}$ let $C_u=S^{d-1}\cap u^\perp$, and let $\partial_u$ be the derivative in direction $u$. If $\varphi\in C^3(S^{d-1})$ is odd and $\int_{C_u}(\partial_u\varphi)^2$ does not depend on $u$, then $\varphi=0$.

> **Theorem 4** (all dimensions, near a ball). Let $d\ge3$ and let $k$ be an integer, $\frac{d-1}2<k\le d-1$. There is $\varepsilon>0$, depending only on $d$, with the following property. If $K\subset\mathbb R^d$ is a convex body between $(1-\varepsilon)B$ and $(1+\varepsilon)B$ ($B$ the unit ball), if all $k$-dimensional sections of $K$ through $o$ have the same $k$-volume and all projections of $K$ on hyperplanes have the same volume, then $K$ is a ball centred at $o$.
> For $k=d-1$ it is enough, instead of the closeness to $B$, that $K$ contains a ball with centre $o$ whose central sections have at least $\frac{4d}{(d+1)^2}$ times the volume of the central sections of $K$.

## 2. Ledger

| Statement | Tag |
|---|---|
| Theorem 1 | [proved]; for $\frac94\le Q\le80$ one inequality between elementary functions of two real variables, (7.2), is checked in two ways: with a pocket calculator (Table 1, 23 lines) and by interval arithmetic (`code_A/verify_boxes.py`) |
| Theorem 2 | [proved]; for $\frac{100}{81}\le Q\le80$ the corresponding inequality (7.3) is checked by interval arithmetic (same program) |
| Proposition 3, Theorem 4 | [proved], no computation |
| Tests of all lemmas on explicit bodies of revolution (Section 8) | [numerical], not part of the proof |
| The same statement for the condition $\rho(\theta)^p+\rho(-\theta)^p=$ const, $1<p<2$ | [numerical], not claimed |
| Lemma V, N110 | [failed], Section 9 |

## 3. Setting, regularity

Let $p\in\{1,2\}$; $p=1$ is Theorem 1, $p=2$ is Theorem 2. $\rho_K$ and $h_K$ are the radial and the support function of $K$ on $S^2$, $L:=-K$, so $\rho_L(\theta)=\rho_K(-\theta)$, $h_L(n)=h_K(-n)$. After a dilatation the hypotheses are
$$\rho_K^p+\rho_L^p=2\ \text{ on }S^2,\qquad(\mathrm{H1})\qquad\qquad \text{area of }K|u^\perp=\pi r^2\ \text{ for all }u\in S^2.\qquad(\mathrm{H2})$$
For $p=2$: the area of $K\cap u^\perp$ is $\frac14\int_{C_u}(\rho_K^2+\rho_L^2)ds$, and the Funk transform is injective on even continuous functions. We have to show $\rho_K\equiv1$. Since $h\ge\rho$ on $S^2$,
$$h_K(n)^p+h_L(n)^p\ge2\qquad(n\in S^2).\tag{3.1}$$

**Lemma 1.** (a) $\rho_K\in C^{1,1}(S^2)$. (b) The surface area measures are $S_K=s_K\sigma$, $S_L=s_L\sigma$ with $s_L(n)=s_K(-n)$, and for almost every $n$: $s_K(n)+s_L(n)=2r^2$, $s_K(n)>0$, $s_L(n)>0$.
(c) Let $f=\log\rho_K$, $v=\nabla f$ (gradient on $S^2$), $x=|v|^2$. The outer unit normal of $K$ at $\rho_K(\theta)\theta$ is $N(\theta)=(\theta-v)/\sqrt{1+x}$, and $h_K(N(\theta))=\rho_K(\theta)/\sqrt{1+x}$. The map $N:S^2\to S^2$ is Lipschitz and onto, and $N^{-1}$ maps null sets to null sets.
(d) For almost every $\theta$ the second derivatives of $f$ exist at $\theta$, the symmetric matrix $B:=I+v\otimes v-\nabla^2f$ on $T_\theta S^2$ is positive definite, and
$$s_K(N(\theta))=\frac{\rho_K^2(1+x)^2}{\det B}.\tag{3.2}$$
*The same holds for $L$*; we write $\tilde f=\log\rho_L$, $\tilde v=\nabla\tilde f$, $\tilde N$, $\tilde B$.

*Proof.* (a) In the chart $y\mapsto(\theta_0+y)/|\theta_0+y|$, $y\perp\theta_0$, we have $\rho_K=\sqrt{1+|y|^2}/c(y)$ with $c(y)=\|\theta_0+y\|_K$ convex, positive and Lipschitz near $0$. Since $D^2(1/c)=-c^{-2}D^2c+2c^{-3}Dc\otimes Dc$ (for smooth $c$, and then by approximation),
$1/c$ is semiconcave, and so are $\rho_K$ and $\rho_K^2$. The same holds for $L$. By (H1), $\rho_K^p=2-\rho_L^p$ is semiconcave and semiconvex, hence $C^{1,1}$.

(b) By Cauchy's formula, $\int|\langle u,n\rangle|\,d(S_K+S_L)(n)=4\pi r^2=\int|\langle u,n\rangle|\,2r^2d\sigma(n)$ for all $u$. The cosine transform is injective on even measures, so $S_K+S_L=2r^2\sigma$. This gives (b) except for the positivity.

(c) The formulas for $N$ and $h_K(N)$ are elementary; $N$ is Lipschitz by (a), and onto because every $n$ is an outer normal at some boundary point. For a Borel set $\omega\subset S^2$
$$\int_\omega s_K\,d\sigma=S_K(\omega)=\int_{N^{-1}(\omega)}m\,d\sigma,\qquad m=\rho_K^2\sqrt{1+x}\,;\tag{3.3}$$
$m\,d\sigma$ is the area element of $\partial K$. As $m$ is bounded from below, $|\omega|=0$ implies $|N^{-1}(\omega)|=0$. For $\omega=\{s_K=0\}$, (3.3) gives $|N^{-1}(\omega)|=0$, hence $|\omega|=|N(N^{-1}(\omega))|=0$. So $s_K>0$ almost everywhere, and the same for $s_L$.

(d) Let $J=|\det DN|$. The support function $h_K$ is differentiable at almost every $n$, so $N^{-1}(n)$ is one point for almost every $n$. By the area formula and (3.3), for Borel $E\subset S^2$:
$\int_Es_K(N)J\,d\sigma=\int_{N(E)}s_K\,d\sigma=\int_{N^{-1}(N(E))}m\,d\sigma=\int_Em\,d\sigma$, because $N^{-1}(N(E))\setminus E$ lies in the $N$-preimage of a null set. Hence $m=s_K(N)J$ and $J>0$ almost everywhere.
At a point where $f$ is twice differentiable, the surface $\rho_K(\theta)\theta$ has the first fundamental form $\rho_K^2(\delta_{ij}+f_if_j)$ and the second fundamental form $\rho_K(\delta_{ij}+f_if_j-f_{ij})/\sqrt{1+x}$ (positive for convex bodies). So $B\ge0$, the Gauss curvature is
$\kappa=\det B/(\rho_K^2(1+x)^2)$, and $J=\kappa m$. This gives (3.2) and $\det B>0$. $\square$

**Lemma 2 (the two ends of a chord).** Let $a=\rho_K(\theta)^p$, $b=\rho_L(\theta)^p=2-a$, $\kappa=a/b$. Then $\tilde v=-\kappa v$, and for almost every $\theta$
$$\tfrac12aB+\tfrac12b\tilde B=I+(1+p)\,\kappa\,v\otimes v.\tag{3.4}$$
*Proof.* Differentiate $e^{pf}+e^{p\tilde f}=2$: $av+b\tilde v=0$ and $a(\nabla^2f+p\,v\otimes v)+b(\nabla^2\tilde f+p\,\tilde v\otimes\tilde v)=0$. So $aB+b\tilde B=2I+(1+p)(a\,v\otimes v+b\,\tilde v\otimes\tilde v)$, and $a+b\kappa^2=a(1+\frac ab)=2\kappa$. $\square$

**From now on we assume that $\rho_K\not\equiv1$ and look for a contradiction.** Put
$$\Omega=\{\rho_K<1\},\qquad F=-\log\rho_K,\qquad U=\{n\in S^2:h_K(n)<1\},\qquad Q=\operatorname*{ess\,sup}_{U}\frac{s_K}{h_K^2},\qquad q=Q^{-1/2},\qquad d=\min\rho_K .$$
By (H1) $\Omega\ne\emptyset$ and $-\Omega=\{\rho_K>1\}$, so $|\Omega|\le2\pi$. If $\theta\in\Omega$, then $h_K(N(\theta))\le\rho_K(\theta)<1$, so $U$ is open and non-empty. $Q\le2r^2/d^2<\infty$.

## 4. Upper bound for $r$

**Lemma 3.** Almost everywhere in $\Omega$
$$\operatorname{tr}B\ge2q(1+x)^{3/2},\qquad-\Delta F\le2\eta,\qquad\text{where }\ \eta=1-q\ \text{ if }Q\le9,\qquad\eta=\tfrac12+\tfrac Q{54}\ \text{ if }Q\ge9.\tag{4.1}$$
*Moreover $Q>1$.*

*Proof.* Let $\theta\in\Omega$. Then $N(\theta)\in U$, and for almost every such $\theta$, $s_K(N(\theta))\le Q\,h_K(N(\theta))^2=Q\rho_K^2/(1+x)$. With (3.2): $\det B\ge q^2(1+x)^3$, and $\operatorname{tr}B\ge2\sqrt{\det B}$. As $\operatorname{tr}B=2+x+\Delta F$, we get
$-\Delta F\le2+x-2q(1+x)^{3/2}$. The maximum of the right side over $x\ge0$ is $2-2q$ if $3q\ge1$ (at $x=0$); if $3q<1$, it is attained at $1+x=(3q)^{-2}=Q/9$ and equals $1+Q/27$. If $Q\le1$, then $-\Delta F\le0$ in $\Omega$ and $F=0$ on $\partial\Omega$, so $F\le0$ in $\Omega$ by the maximum principle, a contradiction. $\square$

**Lemma 4.** Let $G\in C^{1,1}(S^2)$, $\Omega=\{G>0\}$, $|\Omega|\le2\pi$, $\mu(\tau)=|\{G>\tau\}|$. For $0\le\tau_1<\tau_2\le\max G$
$$\mu(\tau_1)-\mu(\tau_2)\ \ge\ \int_{\tau_1}^{\tau_2}\frac{\mu(\tau)(4\pi-\mu(\tau))}{M(\tau)}\,d\tau,\qquad M(\tau)=\int_{\{G>\tau\}}(-\Delta G)\,d\sigma .\tag{4.2}$$
*If $-\Delta G\le k$ in $\Omega$ with a constant $k>0$, then $\mu(\tau)\le2\pi(2-e^{\tau/k})_+$ for $\tau\ge0$. So $G\le k\log2$, and for every non-decreasing Lipschitz function $H$ with $H(0)=0$*
$$\int_\Omega H(G)\,d\sigma\le2\pi\int_1^2H(k\log t)\,dt .\tag{4.3}$$
*Proof.* By the coarea formula the left side of (4.2) is at least $\int_{\tau_1}^{\tau_2}\int_{\{G=\tau\}}|\nabla G|^{-1}d\mathcal H^1d\tau$. For almost every $\tau$: $\mathcal H^1(\{G=\tau\})^2\le\int_{\{G=\tau\}}|\nabla G|\cdot\int_{\{G=\tau\}}|\nabla G|^{-1}$; $\int_{\{G=\tau\}}|\nabla G|\,d\mathcal H^1=M(\tau)$ (test $-\Delta G$ with
$\min(1,(G-\tau)_+/\varepsilon)$ and let $\varepsilon\to0$); and $\mathcal H^1(\{G=\tau\})^2\ge\mu(4\pi-\mu)$ by the isoperimetric inequality on $S^2$. This proves (4.2). If $-\Delta G\le k$, then $M\le k\mu$, and (4.2) says that $w=4\pi-\mu$ satisfies $w(\tau_2)-w(\tau_1)\ge\frac1k\int_{\tau_1}^{\tau_2}w$. So
$w(\tau)\ge w(0)e^{\tau/k}\ge2\pi e^{\tau/k}$ as long as $\mu(\tau)>0$. Finally $\int_\Omega H(G)=\int_0^\infty H'(\tau)\mu(\tau)d\tau$, and $(2-e^{\tau/k})_+$ is the length of $\{t\in[1,2]:k\log t>\tau\}$. $\square$

By (4.1) we can apply the lemma to $F$ with $k=2\eta$. In particular
$$d=\min\rho_K\ge4^{-\eta}.\tag{4.4}$$

**Lemma 5.** $r^2-1\le D_p(\eta)$, where
$$D_1(\eta)=\int_1^2\Big[(1-t^{-2\eta})^2+\frac\eta2(1-t^{-4\eta})\Big]dt,\qquad D_2(\eta)=\frac\eta2\int_1^2\log(2-t^{-4\eta})\,dt .$$
*Proof.* By (3.3) $4\pi r^2=S_K(S^2)=\int\rho_K\sqrt{\rho_K^2+|\nabla\rho_K|^2}\,d\sigma\le\int(\rho_K^2+\frac12|\nabla\rho_K|^2)\,d\sigma$. We collect the values at $\theta\in\Omega$ and at $-\theta$; on $\{\rho_K=1\}$ the gradient vanishes almost everywhere. Write $\rho=\rho_K(\theta)$, $\theta\in\Omega$.

$p=1$: $\rho_K(-\theta)=2-\rho$, so $4\pi r^2\le4\pi+\int_\Omega[2(1-\rho)^2+|\nabla\rho|^2]$. With $\rho=e^{-F}$ and $\Psi=\frac12(1-e^{-2F})$: $\int_\Omega|\nabla\rho|^2=\int_\Omega\nabla\Psi\cdot\nabla F=\int_\Omega\Psi\,(-\Delta F)\le\eta\int_\Omega(1-\rho^2)$ (integrate by parts on $S^2$ with $\Psi$ extended by $0$).
So $4\pi(r^2-1)\le\int_\Omega[2(1-\rho)^2+\eta(1-\rho^2)]$, a non-decreasing function of $F$. Apply (4.3).

$p=2$: $\rho_K(-\theta)=\sqrt{2-\rho^2}$, so $\int\rho_K^2=4\pi$, and the two values of $\frac12|\nabla\rho_K|^2$ add up to $|\nabla\rho|^2/(2-\rho^2)=\nabla\Psi\cdot\nabla F$ with $\Psi=\frac12\log(2-e^{-2F})$. So $4\pi(r^2-1)\le\int_\Omega\Psi(-\Delta F)\le\eta\int_\Omega\log(2-\rho^2)$. Apply (4.3). $\square$

## 5. Lower bound for $r$

For $0<a\le1$, $b=2-a$, $w\ge1$ put $\varrho_1=1-\frac12qa$ and
$$J_1=(2-3q)(1-a)-\tfrac14qa^2,\qquad J_2=3(1-q)-(\tfrac52-3q)a-\tfrac14qa^2,\qquad\varrho_3=J_p/b,$$
$$f_1(a,w)=Qa^2\Big(\frac{1+w}2\Big)^2+\frac{b^4}{4(\varrho_1+(w-1)\varrho_3^+)^2},\qquad f_2(a,w)=Qaw+\frac{b^3}{4(\varrho_1+(w-1)\varrho_3^+)^2}.\tag{5.1}$$

**Lemma 6.** $2r^2\ge\min\{f_p(a,w):d^p\le a\le1,\ w\ge1\}$.

*Proof.* Let $\varepsilon>0$ and $E=\{n\in U:s_K(n)\ge(Q-\varepsilon)h_K(n)^2\}$, a set of positive measure. As $s_L>0$ almost everywhere, $S_L(E)>0$, and by (3.3) for $L$ the set $\tilde N^{-1}(E)$ has positive measure. Choose $\theta$ in it such that all almost-everywhere statements above hold at $\theta$, $N(\theta)$ and $n_1:=\tilde N(\theta)$. Let $a,b,\kappa,x$ be as in Lemma 2 and
$$\tilde t=1+|\tilde v|^2=1+\kappa^2x,\qquad\ell=h_L(n_1)=\rho_L(\theta)\tilde t^{-1/2},\qquad A=2-\ell^p=2-b\,\tilde t^{-p/2}.$$
By (3.1) $h_K(n_1)^p\ge A$. Since $n_1\in U$, $A<1$; hence $b\ge\ell^p>1$, $a<1$, $\theta\in\Omega$; also $A\ge2-b=a>0$. Therefore
$$2r^2=s_K(n_1)+s_L(n_1)\ge(Q-\varepsilon)A^{2/p}+s_L(n_1).\tag{5.2}$$
By (3.2) for $L$, $s_L(n_1)=\rho_L^2\tilde t^2/\det\tilde B$. The trace of (3.4), (4.1) and Bernoulli's inequality give
$$b\sqrt{\det\tilde B}\le\tfrac12b\operatorname{tr}\tilde B=2+(1+p)\kappa x-\tfrac12a\operatorname{tr}B\le2W,\qquad W:=1+\tfrac{1+p}2\kappa x-\tfrac12qa(1+\tfrac32x).$$
So
$$\sqrt{s_L(n_1)}\ge\frac{b^{1+1/p}\,\tilde t}{2W}.\tag{5.3}$$
Now $x=(\tilde t-1)/\kappa^2$, so $W=\varrho_1+c(\tilde t-1)$ with $c=\frac ba\varrho_2$, $\varrho_2=\frac{1+p}2-\frac34qb$, and $W/\tilde t=\varrho_1+(c-\varrho_1)(1-\tilde t^{-1})$. Define $w\ge1$ by $A=a\frac{1+w}2$ for $p=1$ and by $A=aw$ for $p=2$. For $p=1$, $A-a=b(1-\tilde t^{-1/2})$ and $1-\tilde t^{-1}\le2(1-\tilde t^{-1/2})=(w-1)\frac ab$;
for $p=2$, $A-a=b(1-\tilde t^{-1})$ and $1-\tilde t^{-1}=(w-1)\frac ab$. In both cases $W/\tilde t\le\varrho_1+(w-1)(\varrho_2-\frac ab\varrho_1)^+$, and $b\varrho_2-a\varrho_1=J_p$ (insert $b=2-a$). So (5.2), (5.3) give $2r^2\ge f_p(a,w)-\varepsilon$. As $a=\rho_K(\theta)^p\ge d^p$ and $f_p\to\infty$ for $w\to\infty$, the lemma follows for $\varepsilon\to0$. $\square$

*Two remarks used below.* For all $z,\mu>0$ we have $z^{-2}\ge3\mu^{-2}-2z\mu^{-3}$. With $(\frac{1+w}2)^2\ge w$ this gives for every $\mu>0$
$$2\mu^3Qa^2\ge b^3J_1^+\ \Longrightarrow\ f_1(a,w)\ge Qa^2+\frac{b^4(3\mu-2\varrho_1)}{4\mu^3};\qquad2\mu^3Qa\ge b^2J_2^+\ \Longrightarrow\ f_2(a,w)\ge Qa+\frac{b^3(3\mu-2\varrho_1)}{4\mu^3}\tag{5.4}$$
for all $w\ge1$. And for $p=1$, $\varrho_3\le\varrho_2=1-\frac34qb\le\varrho_1\le1$ (as $b\ge1\ge a$), so by the inequality of the arithmetic and geometric means ($\frac12Qa^2w$ twice and the last term)
$$f_1(a,w)\ge Qa^2w+\frac{b^4}{4\varrho_1^2w^2}\ge3\Big(\frac{Qa^2b^2}{4\varrho_1}\Big)^{2/3}.\tag{5.5}$$

## 6. An a priori bound for $r$, and a lower bound for $d$ when $Q$ is large

**Lemma 7.** (a) If $p=1$, then $2r^2\le U(d):=(2-d)^2+\frac4\pi d(2-d)<4$, and $U$ is decreasing on $[0,1]$. If $p=2$, then $2r^2<2.62$.

(b) Let $Q>9$, $\gamma=1-3q\in(0,1)$, $\lambda=2\gamma(1-q)\in(0,2)$. Then
$$d\ \ge\ m_2(Q):=\Big(1+\lambda\log2+\frac{\lambda^2}{2-\lambda}\Big)^{-1/\gamma}.$$

*Proof.* (a) Let $\rho_K(-e)=d$. The ball $dB$ lies in $K$ and touches $\partial K$ at $-de$, so $K\subset\{y:\langle y,e\rangle\ge-d\}$. By (H1) $K\subset RB$ with $R=2-d$ for $p=1$ and $R=\sqrt{2-d^2}$ for $p=2$. For $u\perp e$ this gives $\pi r^2\le\frac\pi2R^2+2Rd$.
For $p=1$ this is $2r^2\le U(d)$, and $U(d)=4-(4-\frac8\pi)d-(\frac4\pi-1)d^2$. For $p=2$, with $d=\sqrt2\sin\phi$: $2r^2\le2-d^2+\frac4\pi d\sqrt{2-d^2}=1+\cos2\phi+\frac4\pi\sin2\phi\le1+\sqrt{1+16/\pi^2}<2.62$.

(b) By the proof of Lemma 3 and Bernoulli's inequality, $-\Delta F\le2+x-2q(1+x)^{3/2}\le2(1-q)+\gamma x$ in $\Omega$, $x=|\nabla F|^2$. Let $V=\rho_K^{-\gamma}=e^{\gamma F}$. Then $-\Delta V=\gamma V(-\Delta F-\gamma x)\le\lambda V$ in $\Omega$. Put $G=V-1$, so $\Omega=\{G>0\}$ and $-\Delta G\le\lambda(1+G)$ in $\Omega$.

*Rearrangement.* Let $\mu(\tau)=|\{G>\tau\}|$ and $v(t)=\sup\{\tau\ge0:\mu(\tau)>2\pi(1-t)\}$ for $0\le t\le1$ (with $\sup\emptyset=0$). $\mu$ is strictly decreasing on $[0,\max G]$ because $G$ is continuous on the connected set $S^2$ and $G\le0$ somewhere; so $v$ is continuous and non-decreasing, $v(0)=0$, $v(1)=\max G$, and
$\mu(v(t))\le2\pi(1-t)\le\mu(\tau)$ for $\tau<v(t)$. By (4.2), for $t_1<t_2$, $2\pi(t_2-t_1)\ge\int_{v(t_1)}^{v(t_2)}\frac{\mu(4\pi-\mu)}{M}d\tau$, and $M(\tau)\le\lambda\int_{\{G>\tau\}}(1+G)d\sigma$. So $v$ is locally Lipschitz on $[0,1)$. At a point $t$ with $v'(t)>0$ we have $\mu(v(t))=2\pi(1-t)$ (otherwise $v$ is constant to the right of $t$) and
$\int_{\{G>v(t)\}}(1+G)d\sigma=2\pi\int_t^1(1+v)ds$. Divide by $t_2-t_1$ and let $t_2\downarrow t_1=t$:
$$(1-t^2)\,v'(t)\le\lambda\int_t^1(1+v(s))\,ds\qquad\text{for almost every }t\in(0,1);\tag{6.1}$$
the right side is $O(1-t)$, so $v$ is Lipschitz on $[0,1]$.

*Comparison.* Let $\phi(t)=\lambda\log(1+t)+\frac{\lambda^2t}{2-\lambda}$. As $\log(1+s)\le s$,
$$\lambda\int_t^1(1+\phi)ds\le\lambda(1-t)+\lambda^2\Big(1+\frac\lambda{2-\lambda}\Big)\frac{1-t^2}2=\lambda(1-t)+\frac{\lambda^2(1-t^2)}{2-\lambda}=(1-t^2)\phi'(t).$$
So $z=v-\phi$ satisfies $(1-t^2)z'\le Y:=\lambda\int_t^1z\,ds$, with $z(0)=0$, $Y(1)=0$, $Y'=-\lambda z$. Multiply by $Y^+/(1-t^2)$ and integrate by parts:
$$\int_0^1\frac{(Y^+)^2}{1-t^2}dt\ \ge\ \int_0^1z'Y^+dt=-\int_0^1z\,(Y^+)'dt=\frac1\lambda\int_0^1((Y^+)')^2dt .$$
For every Lipschitz function $y$ on $[0,1]$ with $y(1)=0$ we have $\int_0^1y'^2\ge2\int_0^1\frac{y^2}{1-t^2}$: with $y=(1-t^2)k$ an integration by parts gives $\int y'^2=\int(1-t^2)^2k'^2+2\int(1-t^2)k^2$. As $\lambda<2$, both facts together give $Y^+=0$. So $z'\le0$, $z\le0$, and $d^{-\gamma}=1+v(1)\le1+\phi(1)$. $\square$

## 7. End of the proofs

By Lemmas 5 and 6
$$2+2D_p(\eta)\ \ge\ 2r^2\ \ge\ \min\{f_p(a,w):d^p\le a\le1,\ w\ge1\}.\tag{7.1}$$
By (4.4) and Lemma 7(b), $d\ge m(Q)$ with $m(Q):=4^{-\eta}$ for $Q\le9$ and $m(Q):=\max(4^{-\eta},m_2(Q))$ for $Q>9$.

**Lemma 8.** *If $Q\ge80$, then $d\ge1.34\,q$.*

*Proof.* Here $\lambda=2-8q+6q^2$, $2-\lambda=2q(4-3q)$ and $\frac{\lambda^2}{2-\lambda}=\frac4{2-\lambda}-2-\lambda$. So $m_2(Q)=(R(q)/q)^{-1/(1-3q)}$ with $R(q)=\frac2{4-3q}-(3-2\log2)q+(1-\log2)(8q^2-6q^3)$, and
$$(1-3q)\log\frac{m_2(Q)}{1.34\,q}=g(q):=-\log R(q)-3q\log\tfrac1q-(1-3q)\log1.34 .$$
Let $q_0=80^{-1/2}=0.1118\ldots$ On $[0,q_0]$ we have $R''\ge4$ and $R'\ge R'(0)=-1.2387\ldots$, so $R'+2.48R$ is increasing; it is positive at $0$. Hence $-R'/R\le2.48$, $R>0$, and for $0<q\le q_0$
$g'(q)\le2.48+3+3\log1.34-3\log\frac1{q_0}\le2.48+3+0.88-6.57<0$. As $R(q_0)=0.39345\ldots$, $g(q_0)=0.0033\ldots>0$. So $g>0$ on $(0,q_0]$. $\square$

### 7.1 Theorem 1 ($p=1$)

**Case $1<Q\le9/4$.** Here $q\ge\frac23$, $0<\eta\le\frac13$, and $J_1\le-\frac14qa^2<0$. So $f_1\ge\alpha^2+\beta^2$, $\alpha=\frac aq$, $\beta=\frac{(2-a)^2}{2-qa}$. Let $u=2-qa$, $\omega=\frac75\eta$. Then $\alpha=q^{-2}(2-u)$, $\beta=q^{-2}(u-4\eta+4\eta^2/u)$, and by the inequalities of Cauchy and of the arithmetic and geometric means
$$\sqrt{(1-\omega^2)^2+1}\,\sqrt{\alpha^2+\beta^2}\ \ge(1-\omega^2)\alpha+\beta=q^{-2}\Big[2(1-\omega^2)-4\eta+\omega^2u+\frac{4\eta^2}u\Big]\ge\frac2{q^2}\big[q^2-(\omega-\eta)^2\big].$$
So
$$\tfrac12f_1-1\ \ge\ \frac{\big(1-\frac{4\eta^2}{25(1-\eta)^2}\big)^2}{1-\omega^2+\frac12\omega^4}-1\ \ge\ \eta^2\big(1.6335-1.4319\,\eta+1.0512\,\eta^2\big).$$
For the last step let $y=\omega^2=1.96\eta^2\le0.2178$: $\frac1{1-y+y^2/2}=\frac{1+y+y^2/2}{1+y^4/4}\ge1+0.9967y+\frac12y^2$, $(1-\eta)^{-2}\le1+\frac{15}4\eta$ and $1+y+\frac12y^2\le1+0.7246\,\eta$ for $0\le\eta\le\frac13$; multiply out.
On the other hand, $(1-e^{-s})^2\le s^2-s^3+\frac7{12}s^4$ for $0\le s\le1$ and $1-e^{-2s}\le2s-2s^2+\frac43s^3$ for $s\ge0$; with $s=2\eta\log t\le\frac12$ and $L_k=\int_1^2(\log t)^kdt$ ($L_1=0.386294\ldots$, $L_2=0.188317\ldots$, $L_3=0.101097\ldots$, $L_4=0.057280\ldots$)
$$D_1(\eta)\le(4L_2+2L_1)\eta^2-(8L_3+4L_2)\eta^3+\big(\tfrac{28}3L_4+\tfrac{16}3L_3\big)\eta^4<\eta^2(1.526-1.562\,\eta+1.074\,\eta^2).$$
The difference of the two bounds is $\eta^2(0.1075+0.1301\eta-0.0228\eta^2)>0$. This contradicts (7.1).

**Case $9/4\le Q\le80$.** By Lemma 7(a), $2r^2<4$. So the inequality
$$f_1(a,w)>\min\{2+2D_1(\eta),\,4\}\qquad(\tfrac94\le Q\le80,\ m(Q)\le a\le1,\ w\ge1)\tag{7.2}$$
contradicts (7.1). It is verified in interval arithmetic by `code_A/verify_boxes.py`: the program covers the set of the $(Q,a)$ by boxes, chooses a number $\mu$ on each box, and checks the condition and the bound of (5.4) on the whole box. (It treats all $Q\le10^6$, with 4508 boxes.) $D_1(\eta)=1-2I(2\eta)+I(4\eta)+\frac\eta2(1-I(4\eta))$ with $I(m)=\int_1^2t^{-m}dt=\frac{1-2^{1-m}}{m-1}$.

Table 1 gives a second verification that needs only a calculator. *How to read it.* (4.1), Lemma 5 and Lemma 7(b) use only the inequality $s_K\le Qh_K^2$ on $U$, so they remain true if $Q$ is replaced there by a larger number. Let $Q_0\le Q\le Q_1$, $q_1=Q_1^{-1/2}$, $a_1=m(Q_1)$. Then $d\ge a_1$, the last column, $\min\{2+2D_1(\eta(Q_1)),U(a_1)\}$, is an upper bound of $2r^2$, and in Lemma 6 we may write $q_1$ for $q$ and $Q_0$ for the factor $Q$ in front of $a^2$.
*Lines with $\mu$:* for $a_1\le a\le1$ the condition in (5.4) holds, because $c(a)=2\mu^3Q_0a^2-(2-a)^3J_1(q_1,a)^+$ is increasing in $a$ ($J_1$ is decreasing in $a$ for $q<\frac23$) and positive at $a_1$. So $f_1\ge R(a):=Q_0a^2+\frac{(2-a)^4(3\mu-2+q_1a)}{4\mu^3}$. As $R''\ge2Q_0$ on $[a_1,1]$
(this holds if $9\mu-6-4q_1+5q_1a_1\ge0$), $R\ge R(a_1)-\frac{(R'(a_1)^-)^2}{4Q_0}$; this is the entry "lower bound". *Lines without $\mu$:* the lower bound is $3\big(\frac{Q_0a_1^2(2-a_1)^2}{4-2q_1a_1}\big)^{2/3}$, from (5.5), because $a(2-a)$ and $1/(4-2q_1a)$ increase with $a$.

**Table 1** (lower bounds are rounded down, the last column is rounded up; `code_A/table1.py`).

| $Q_0$ | $Q_1$ | $\mu$ | $a_1$ | $c(a_1)$ | lower bound of $f_1$ | upper bound of $2r^2$ |
|---|---|---|---|---|---|---|
| 2.25 | 2.4 | .79 | 0.6117 | 0.8302 | 2.2788 | 2.2728 |
| 2.4 | 2.6 | .80 | 0.5906 | 0.8489 | 2.3108 | 2.3061 |
| 2.6 | 2.85 | .82 | 0.5682 | 0.7838 | 2.3549 | 2.3439 |
| 2.85 | 3.2 | .84 | 0.5426 | 0.6649 | 2.4039 | 2.3909 |
| 3.2 | 3.75 | .86 | 0.5114 | 0.4501 | 2.465 | 2.453 |
| 3.75 | 4.75 | .89 | 0.4722 | 0.0971 | 2.549 | 2.5401 |
| 4.75 | 6.5 | 1 | 0.4306 | 0.0198 | 2.6534 | 2.6445 |
| 6.5 | 7.9 | 1 | 0.4093 | 0.0221 | 2.9227 | 2.7028 |
| 7.9 | 9 | 1 | 0.3968 | 0.0572 | 3.1139 | 2.7391 |
| 9 | 10 |  | 0.3867 |  | 2.8646 | 2.7693 |
| 10 | 12 |  | 0.3674 |  | 2.899 | 2.8299 |
| 12 | 15 |  | 0.3401 |  | 3.0009 | 2.9216 |
| 15 | 17.5 |  | 0.319 |  | 3.238 | 2.9985 |
| 17.5 | 21 |  | 0.2916 |  | 3.2386 | 3.1066 |
| 21 | 27.5 | 1.32 | 0.2468 | 0.1045 | 3.3403 | 3.3071 |
| 27.5 | 32.5 | 1.34 | 0.2214 | 0.0486 | 3.4892 | 3.4603 |
| 32.5 | 37 | 1.34 | 0.2092 | 0.0199 | 3.6185 | 3.5969 |
| 37 | 40.5 | 1.34 | 0.2012 | 0.1152 | 3.7301 | 3.6965 |
| 40.5 | 45.5 | 1.36 | 0.1914 | 0.0329 | 3.7257 | 3.7118 |
| 45.5 | 52 | 1.38 | 0.1807 | 0.0078 | 3.7426 | 3.7284 |
| 52 | 60 | 1.40 | 0.17 | 0.0582 | 3.774 | 3.7449 |
| 60 | 71.5 | 1.43 | 0.1578 | 0.0923 | 3.7685 | 3.7637 |
| 71.5 | 80 | 1.41 | 0.1505 | 0.1494 | 3.9654 | 3.775 |

**Case $Q\ge80$.** By Lemma 8, $1.34q\le a\le1$. The functions $a(2-a)$ and $\frac1{4-2qa}$ increase with $a$, so
$$\frac{Qa^2b^2}{4\varrho_1}\ \ge\ \frac{1.34^2(2-1.34\,q)^2}{4-2.68\,q^2}\ \ge\ 1.549\ >\ \big(\tfrac43\big)^{3/2}=1.5396\ldots$$
(the quotient in the middle decreases with $q$; put $q=q_0$). By (5.5) $f_1>4>2r^2$, a contradiction.

So $\rho_K\equiv1$. $\square$ (Theorem 1)

### 7.2 Theorem 2 ($p=2$)

Now $a\ge d^2\ge m(Q)^2$; in particular $a\ge16^{-\eta}$ for $Q\le9$.

**Case $1<Q\le100/81$** ($\eta\le\frac1{10}$). We go back to (5.2), (5.3). There $a\ge16^{-1/10}>\frac34$, so $\kappa=\frac ab>\frac35$. We claim $\tilde t^{5/2}(1-\frac12qA)\ge W$. As $A=2-b/\tilde t$, the left side is $(1-q)\tilde t^{5/2}+\frac12qb\,\tilde t^{3/2}\ge(1-q)(1+\frac52\kappa^2x)+\frac12qb(1+\frac32\kappa^2x)$. Subtract $W=1+\frac32\kappa x-\frac12qa(1+\frac32x)$ and use $a+b=2$,
$b\kappa^2+a=2\kappa$: the difference is at least $\eta\kappa x(\frac52\kappa-\frac32)\ge0$. Since $b=\ell^2\tilde t$ and $\ell^2=2-A$, (5.3) becomes $s_L(n_1)\ge\frac{(2-A)^3}{(2-qA)^2}$. Put $A'=2-A$, so $2-qA=A'+\eta A$. With $(1+z)^{-2}\ge1-2z+3z^2-4z^3$ $(z\ge0)$ and $Q\ge1+2\eta+3\eta^2$
$$QA+\frac{A'^3}{(A'+\eta A)^2}\ \ge\ 2+6\eta^2\frac A{A'}-4\eta^3\frac{A^3}{A'^2}\ \ge\ 2+3.6\,\eta^2-0.4\,\eta^2,$$
because $\frac34<A<1$. So $2r^2\ge2+3.2\eta^2$. But $\log(2-s)\le1-s$ and $1-t^{-4\eta}\le4\eta\log t$ give $D_2(\eta)\le2\eta^2(2\log2-1)<0.773\,\eta^2$. This contradicts Lemma 5.

**Case $100/81\le Q\le80$.** By Lemma 7(a), $2r^2<2.62$. So the inequality
$$f_2(a,w)>\min\{2+2D_2(\eta),\,2.62\}\qquad(\tfrac{100}{81}\le Q\le80,\ m(Q)^2\le a\le1,\ w\ge1)\tag{7.3}$$
contradicts (7.1). It is verified with (5.4) in interval arithmetic by `code_A/verify_boxes.py` (all $Q\le10^6$, 3265 boxes); there $D_2$ is replaced by the larger function obtained from $\log(1+y)\le y-\frac{y^2}2+\frac{y^3}3$. There is much room: the quotient of $\min f_2-2$ and $2D_2$ is at least $1.38$; it is smallest near $Q=3$.

**Case $Q\ge80$.** By Lemma 8, $a\ge a_0:=1.34^2q^2$. As $\varrho_1\le1$ and $\varrho_3\le\varrho_2\le\frac32$, the number $z=1+\frac32(w-1)$ satisfies $w=\frac{2z+1}3$ and $f_2\ge\frac13Qa+\frac23Qaz+\frac{b^3}{4z^2}\ge\frac13Qa+3\big(\frac{Q^2a^2b^3}{36}\big)^{1/3}$.
On $[a_0,1]$ the function $a^2(2-a)^3$ is at least $\min(a_0^2(2-a_0)^3,1)$, and $Qa_0=1.34^2$, $a_0<0.03$. So $f_2\ge\frac{1.34^2}3+3\big(\frac{1.34^4\cdot1.97^3}{36}\big)^{1/3}>3>2.62>2r^2$, a contradiction.

So $\rho_K\equiv1$. $\square$ (Theorem 2)

### 7.3 Proposition 3

(In 7.3 and 7.4 the letter $n$ is the dimension of the sphere; $n_1$ is a normal vector, as before.) Let $n=d-1$, $S=S^n$. For $\theta\in S$ let $G(\theta)=|\langle u,\theta\rangle|$. In the sense of distributions $\nabla^2G+G\,g=2\,\delta_{C_u}\,u\otimes u$ ($g$ is the metric; for a smooth function $\gamma(\langle u,\theta\rangle)$ the left side is $\gamma''\,\nabla s\otimes\nabla s+(\gamma-s\gamma')g$, $s=\langle u,\theta\rangle$). So for every symmetric tangential $C^2$ tensor field $T$
$$\int_{C_u}T(u,u)=\frac12\int_S|\langle u,\theta\rangle|\,(\operatorname{div}\operatorname{div}T+\operatorname{tr}T)\,d\sigma(\theta).$$
Take $T=\nabla\varphi\otimes\nabla\varphi$ and $X=\Delta\varphi\in C^1$. By Bochner's formula $\frac12\Delta|\nabla\varphi|^2=|\nabla^2\varphi|^2+\langle\nabla\varphi,\nabla X\rangle+(n-1)|\nabla\varphi|^2$
$$D:=\operatorname{div}\operatorname{div}T+\operatorname{tr}T=\langle\nabla X,\nabla\varphi\rangle+X^2+\tfrac12\Delta|\nabla\varphi|^2+|\nabla\varphi|^2=2\langle\nabla\varphi,\nabla X\rangle+X^2+|\nabla^2\varphi|^2+n|\nabla\varphi|^2 .$$
$D$ is even and continuous, and the cosine transform is injective on even functions; so $D\equiv c$, and $c$ is the mean value of $|\nabla\varphi|^2$. At a point where $|X|$ is maximal, $\nabla X=0$ and $c\ge X^2+|\nabla^2\varphi|^2\ge(1+\frac1n)\max X^2$.
On the other hand $n\int\varphi^2\le\int|\nabla\varphi|^2=-\int\varphi X$ because $\varphi$ is odd, so $\int|\nabla\varphi|^2\le\frac1n\int X^2$ and $c\le\frac1n\max X^2$. Hence $X=0$ and $\varphi=0$. $\square$

(For $d=3$ also $D=\Delta|\nabla\varphi|^2+2\det\nabla^2\varphi$, and one can look at the maximum of $|\nabla\varphi|$ instead, where the determinant vanishes.)

### 7.4 Theorem 4

This is the same method in its shortest form: near a ball (and for $k=d-1$) the spectral gap of the sphere replaces the isoperimetric inequality.

Let $n=d-1$, $p=k$, $m=n/p\in[1,2)$, $\omega=\sigma(S^n)$; $C$ stands for constants that depend only on $d$.

**Setting.** The $k$-volume of $K\cap H$ is $\frac1{2k}\int_{S^n\cap H}(\rho_K^k+\rho_L^k)$, and the Radon transform over the $k$-dimensional subspaces is injective on even continuous functions. So after a dilatation (H1) holds: $\rho_K^p+\rho_L^p=2$. If $K$ is close to $B$, we have (with a new $\varepsilon$) $e^{-\varepsilon}\le\rho_K\le e^\varepsilon$. Lemmas 1 and 2 hold in $\mathbb R^d$ with the same proofs:
$\rho_K\in C^{1,1}$, $s_K+s_L=2\varrho$ almost everywhere with a constant $\varrho$, $s_K,s_L>0$ almost everywhere, and with $a=\rho_K^p$, $b=2-a$, $\kappa=\frac ab$
$$h_K(N)=\frac{\rho_K}{\sqrt{1+x}},\qquad s_K(N)=\frac{\rho_K^n(1+x)^{(n+2)/2}}{\det B},\qquad\tfrac12aB+\tfrac12b\tilde B=I+(1+p)\kappa\,v\otimes v .$$
$\omega\varrho=S_K(S^n)=\int\rho_K^n\sqrt{1+x}\,d\sigma$ is the surface area of $K$. Assume $\rho_K\not\equiv1$, and define $\Omega$, $F=-\log\rho_K$, $U$, $q=Q^{-1/n}$, $\eta=1-q$ as before, with $Q=\operatorname{ess\,sup}_Us_K/h_K^n$. We claim that
$$(n+1)\,q>1.\tag{7.4}$$
Near the ball: $\varrho\le e^{n\varepsilon}$ and $s_K\le2\varrho$, so $Q\le3$ for small $\varepsilon$. For $k=d-1$ and $a_0:=\min\rho_K^n\ge\frac{4(n+1)}{(n+2)^2}$ (this is the hypothesis in the last sentence of the theorem): $K\subset2^{1/n}B$, so $\varrho\le2$ and $Q\le\frac{2\varrho}{a_0}\le\frac{(n+2)^2}{n+1}<(n+1)^n$.
As in Lemma 3, $\det B\ge(1+x)^{n+1}/Q$ almost everywhere in $\Omega$, so $\operatorname{tr}B\ge nq(1+x)^{(n+1)/n}\ge nq+(n+1)qx$ and
$$-\Delta F=n+x-\operatorname{tr}B\le n\eta-((n+1)q-1)x\le n\eta\quad\text{in }\Omega;\qquad Q>1 .$$

**Upper bound.** The function that is $F$ on $\Omega$, $-F(-\theta)$ on $-\Omega$ and $0$ elsewhere is Lipschitz and odd. So $n\int_\Omega F^2\le\int_\Omega|\nabla F|^2=\int_\Omega F(-\Delta F)\le n\eta\int_\Omega F$, and with $|\Omega|\le\frac\omega2$: $\int_\Omega F^2\le\frac12\eta^2\omega$, $\int_\Omega|\nabla F|^2\le\frac12n\eta^2\omega$. Next
$$2\varrho-2=\frac2\omega\int_\Omega\Big(\rho_K^n\sqrt{1+x}+\rho_L^n\sqrt{1+\kappa^2x}-2\Big)d\sigma .$$
For $p=n$ the integrand is at most $\frac12(ax+b\kappa^2x)=\kappa x\le x$. For $p<n$ and $K$ near $B$ it is at most $(1+C\varepsilon)[n(n-p)F^2+x]$, because $e^{-nF}+(2-e^{-pF})^{n/p}=2+n(n-p)F^2+O(F^3)$. So
$$2\varrho\le2+n\eta^2\ \ (p=n),\qquad2\varrho\le2+(1+C\varepsilon)\,n(1+n-p)\,\eta^2\ \ (p<n).\tag{7.5}$$

**Lower bound.** Choose $\theta$ and $n_1=\tilde N(\theta)$ as in the proof of Lemma 6, and let $\tilde t=1+\kappa^2x$, $A=2-b\,\tilde t^{-p/2}\in[a,1)$. As there, $h_K(n_1)^p\ge A$, and the trace of the matrix identity gives $\frac12b(\det\tilde B)^{1/n}\le W:=1+\frac{1+p}n\kappa x-\frac12qa(1+\frac{n+1}nx)$. Hence (up to an arbitrarily small error, from the choice of $\theta$)
$$2\varrho\ \ge\ \Phi:=QA^m+\frac{b^{n+m}\,\tilde t^{(n+2)/2}}{(2W)^n}.\tag{7.6}$$

*Case $p=n$.* Let $\kappa_n=\frac{2(n+1)}{n^2+2n+2}$. We have $\kappa\ge\kappa_n$: near the ball this is clear, and in the other case $\kappa\ge\frac{a_0}{2-a_0}\ge\kappa_n$. Let $e=\frac n2+1+\frac1n$. Then $W\le\tilde t^e(1-\frac12qA)$. Indeed the right side is $(1-q)\tilde t^e+\frac12qb\,\tilde t^{1+1/n}\ge(1-q)(1+e\kappa^2x)+\frac12qb(1+\frac{n+1}n\kappa^2x)$, and by $a+b=2$, $b\kappa^2+a=2\kappa$ this exceeds $W$ by at least $\eta\kappa x(e\kappa-\frac{n+1}n)\ge0$.
Since $b=(2-A)\tilde t^{n/2}$, the second term of $\Phi$ is at least $\frac{(2-A)^{n+1}}{(2-qA)^n}=(2-A)(1+\eta z)^{-n}$, $z=\frac A{2-A}\le1$. With $c=\frac{n(n+1)(n+2)}6$,
$$(1-\eta)^{-n}\ge1+n\eta+\tfrac{n(n+1)}2\eta^2+c\,\eta^3,\qquad(1+\eta z)^{-n}\ge1-n\eta z+\tfrac{n(n+1)}2\eta^2z^2-c\,\eta^3z^3,$$
so $2\varrho\ge2+n(n+1)\eta^2z+c\,\eta^3A(1-z^2)\ge2+n(n+1)\kappa_n\eta^2$, because $z\ge\kappa$. But $(n+1)\kappa_n>1$. This contradicts (7.5).

*Case $\frac n2<p<n$, $K$ near $B$.* Here $a$, $b$, $\kappa$, $\tilde t$ are $1+O(\varepsilon)$ and $x=O(\varepsilon)$ (as $1+x=\rho_K^2/h_K(N)^2$). First, $\Phi$ increases with $x$: since $mp=n$,
$$\partial_x\Phi=\tfrac n2Q+(2-q)^{-n}\Big[\frac{n+2}2-\frac{2(1+p)-(n+1)q}{2-q}\Big]+O(\varepsilon)\ \ge\ \tfrac n2\big(Q-(2-q)^{-n}\big)+2(2-q)^{-n-1}-C\varepsilon>0,$$
because $1+p\le n$ and $\frac{2n-(n+1)q}{2-q}=n+1-\frac2{2-q}$. So $\Phi\ge\Phi|_{x=0}=Qa^m+b^m(1+\eta\frac ab)^{-n}$. Let $a=1-\alpha$, $b=1+\alpha$. The two inequalities for $(1-\eta)^{-n}$ and $(1+\eta z)^{-n}$ (now $z=\frac ab\le1$), together with
$a^m+b^m\ge2+m(m-1)\alpha^2$ and $b^{m-1}-a^{m-1}\le2(1+C\varepsilon)(m-1)\alpha$, give
$$2\varrho\ge2+(m-1)\big[m\alpha^2-2(1+C\varepsilon)n\eta\alpha\big]+(1-C\varepsilon)n(n+1)\eta^2\ \ge\ 2+(1-C\varepsilon)\,n(1+p)\,\eta^2,$$
since $n(n+1)-\frac{m-1}mn^2=n(1+p)$. As $2p\ge n+1$, we have $1+p>1+n-p$, and this contradicts (7.5) if $\varepsilon$ is small.

So $\rho_K\equiv1$. $\square$

## 8. Numerical tests (not part of the proof)

* (3.2), (3.4), $h_K(N)$ and (3.1) for bodies without symmetry, against the curvature of the level set $\|y\|_K=1$ computed by finite differences: agreement to $10^{-5}$ or better.
* The inequalities (4.1) and (5.3) and the estimate of $W/\tilde t$, at 400 random points of such bodies: no violation, the smallest slack about $10^{-5}$.
* For 19 bodies of revolution that satisfy (H1) (not (H2)): $d\ge4^{-\eta}$, $\frac1{4\pi}S_K(S^2)-1\le D_p(\eta)$ and $s_K(n_1)+s_L(n_1)\ge\min f_p$ hold; the last one with equality when the extremal normal is the axis. So Lemma 6 is sharp, and the two sides of (7.1) are far apart for every non-trivial body that satisfies (H1).
* The inequalities $\Phi\ge2+n(1+p)\eta^2(1-O(\varepsilon))$ and $\Phi\ge2+n(n+1)\kappa_n\eta^2$ of Section 7.4 on grids for $n\le40$ (`code_A/higher_dimension.py`): correct, with these constants.

## 9. Bearing on N110, and Lemma V

**What the theorems say for N110.** Let $\mathrm IK$, $\mathrm CK$, $\Pi K$ be the intersection body, the cross-section body (radial function $M_K$) and the projection body of $K\subset\mathbb R^3$, $o\in\operatorname{int}K$; $\mathrm IK\subset\mathrm CK\subset\Pi K$. If $\mathrm IK$ and $\mathrm CK$ are balls centred at $o$, then $K$ is a ball [MM96, Theorem 3].
If $\mathrm IK$ and $\Pi K$ are balls, then $K$ is a ball (Theorem 2). The third pair, $\mathrm CK$ and $\Pi K$, is Bonnesen's question N110. Consequence: a body $K\subset\mathbb R^3$, not a ball, with $M_K\equiv c_1$, $P_K\equiv c_2$ has no interior point through which all plane sections have the same area, and no equichordal point.

**Why the method does not reach N110.** The proof uses that both hypotheses are pointwise relations between antipodal points (of the radial function, of the curvature as a function of the normal). The position of the maximal section in direction $u$ depends on the whole circle $C_u$, and there is no such relation for $M_K$.
At second order at the ball one has $V_\varphi(u)=\int_{C_u}(\partial_u\varphi)^2-2\pi m_u^2$, $m_u$ the mean of $\partial_u\varphi$ over $C_u$. Proposition 3 settles the case without the mean term. The mean term adds to $D$ the function $-4\pi\,\mathcal C^{-1}[m^2]$ ($\mathcal C$ the cosine transform), a non-local term of the same order: on the part of $\varphi$ of high frequency it acts as a first-order
operator with the symbol $-2i|\xi|m(\xi/|\xi|)$, which is not a vector field, and the maximum principle fails.

**Attempts on Lemma V that failed.**
1. *Multiplier.* Without the mean term $\int_{S^2}(D-\bar D)(\Delta\varphi)^2\ge\frac34\int(\Delta\varphi)^4$ for odd $\varphi\perp H_1$. With the mean term the corresponding quartic form is negative for some $\varphi$ of degree 15: the first-order non-local operator does not cancel on triads of frequencies.
2. *Quantitative version.* The infimum of $\|\mathcal C^{-1}(V_\varphi-\bar V_\varphi)\|_{L^2}\,\|\Delta\varphi\|_{L^2}^{-2}$ over odd $\varphi\perp H_1$ of degree $\le L$ was computed for $L\le25$ [numerical]; its square times $4\pi$ is $0.39$ for $L=25$ and fits $0.247+3.57/L$; the minimizers are zonal. This suggests that Lemma V is true, even for $\varphi\in H^2(S^2)$. We have no proof.
3. *Non-linear solutions.* A new wave added to $\varphi$ is seen by $\mathcal C^{-1}V$ at first order unless its direction $\nu$ satisfies $\partial_\nu\varphi=m_\nu$; so convex integration is possible at most in low regularity, and smooth solutions are overdetermined (they have to be smooth at both ends of the characteristics).

Smallest missing step: Lemma V, unchanged.

**Still open near the new theorems.** (a) The global statements for $d\ge4$. For hyperplane sections ($k=d-1$) the two bounds of the method contradict each other also for $d=4,5,6$ without any extra hypothesis, at least for $Q\le d^{\,d-1}$, but not for $d=7$ [numerical, `code_A/higher_dimension.py`, not claimed].
(b) Chords ($k=1$) and sections of dimension $k\le\frac{d-1}2$ in $\mathbb R^d$, $d\ge4$, even near the ball: for $k=1$, $d=4$ the leading terms of the two bounds compare the wrong way.

## 10. Literature and novelty

* [RYZ12, Question 13] (text checked in the authors' file on the home page of V. Yaskin): "Let $K$ in $\mathbb R^3$ be a convex body containing the origin in its interior. If all one-dimensional central sections of $K$ have constant length and $K$ is of constant brightness, does it follow that $K$ is a ball?" (introduced by "We would like to add one more suggested to us by Gardner"). We found no answer: the paper of Ryabogin and Yaskin (Proc. AMS 141 (2013), arXiv:1201.0544) contains counterexamples to other questions of the survey;
Gardner's update of *Geometric Tomography* (version 3.0, September 2026) does not mention the question; searches for "constant brightness" and "equichordal" on arXiv and in OpenAlex (22 December 2026) gave nothing. The related papers on equichordal points (arXiv:2501.02159, 2308.02956, 2108.12753, 2010.09864) treat other questions.
* Constant width and constant brightness: Nakajima 1926 (smooth), Howard 2006. Constant width and an equichordal point (the difference body and the chordal symmetral are balls): [MM96]. $\mathrm IK$ and $\mathrm CK$ balls: [MM96, Theorem 3].
* For two arbitrary bodies, equal central sections and equal projections do not imply congruence (Ryabogin–Yaskin 2013). Bodies with only one of the properties (H1), (H2) exist in abundance.

Verdict: Theorem 1 NEW AS FAR AS WE CAN TELL (answers a printed question of Gardner). Theorems 2 and 4 NEW AS FAR AS WE CAN TELL (we did not find these questions printed). Proposition 3 NEW AS FAR AS WE CAN TELL, short.
Standard tools: Talenti's method of level sets, the isoperimetric inequality and the spectral gap of the sphere, Cauchy's formula, injectivity of the Radon and cosine transforms.

## 11. Steps an auditor should attack hardest

1. Lemma 1(c), (d): the change between normals and directions for $C^{1,1}$ bodies, null sets, $s_L>0$ almost everywhere, and the choice of $\theta$ in Lemma 6 (all almost-everywhere statements at $\theta$, $N(\theta)$, $\tilde N(\theta)$ at once).
2. Lemma 6: $h_K(n_1)^p\ge2-h_L(n_1)^p$, $a<1$, the use of (4.1) at $\theta\in\Omega$, and the algebra from $W/\tilde t$ to $J_p$.
3. Lemma 3 for $Q\ge9$ and the definition of $Q$ as a supremum over $U$ only.
4. Lemma 7(b): the rearranged inequality (6.1), the comparison argument, the weighted inequality; Lemma 4 for $C^{1,1}$ functions.
5. Lemma 8 and the final inequalities (7.2), (7.3): the code, and Table 1.
6. Theorem 4: the exponents in dimension $n=d-1$, the sign of $\partial_x\Phi$, and the algebra for $p=n$.

## 12. Proposed text for the sheet N110 (section "Our progress")

```latex
\item[(iv)] \emph{Sections or chords through a fixed point.} If the sections through a fixed point replace the maximal sections, the answer is yes in $\R^3$, and also for chords through a point; the
latter is a companion question of Gardner \cite[Question~13]{RYZ12}.
\begin{thm} Let $K\subset\R^3$ be a convex body with $o$ in its interior and with $P_K$ constant. If all chords of $K$ through $o$ have the same length,
or if all sections of $K$ by planes through $o$ have the same area, then $K$ is a ball centred at $o$.
\end{thm}
\noindent So a counterexample to Bonnesen's question in $\R^3$ has no equichordal point and no point through which all plane sections have the same area.
\emph{Idea of the proof.} Let $\rho$ be the radial function, $s$ the product of the principal radii of curvature as a function of the outer normal, $h$ the
support function, $K\ne$ ball, and $Q$ the essential supremum of $s/h^2$ over the normals with $h<1$ (the chords have length $2$). On $\{\rho<1\}$ one gets
$\Delta\log\rho\le2(1-Q^{-1/2})$ for $Q\le9$, and the isoperimetric inequality on the sphere bounds the surface area of $K$ from above. At a normal where $Q$ is attained, the
relation between the curvatures at the two ends of a chord bounds the sum of the values of $s$ at two opposite normals, which is constant, from below. The
two bounds contradict each other for every $Q>1$; for $Q$ in a compact interval this is an inequality between elementary functions, checked with a table (chords) and by interval arithmetic (both cases).
\item[(v)] \emph{Higher dimension.} Near a ball the same holds in $\R^d$, $d\ge3$, for sections of dimension $k$ through a point, $\frac{d-1}2<k\le d-1$: there is $\eps_d>0$ such that a convex body
between $(1-\eps_d)B$ and $(1+\eps_d)B$, with constant $P_K$ and with $k$-dimensional sections through $o$ of constant $k$-volume, is a ball centred at $o$. For $k=d-1$ it is enough that $K$ contains a ball
with centre $o$ whose central sections have at least $4d/(d+1)^2$ times the volume of those of $K$.
\item[(vi)] \emph{Lemma V without the mean term.} If $\varphi\in C^3(S^{d-1})$ is odd, $d\ge3$, and $\int_{C_u}(\partial_u\varphi)^2$ is constant, then $\varphi=0$: the integral is the cosine
transform of $\langle\nabla\varphi,\nabla X\rangle+\frac12X^2+\frac12|\nabla^2\varphi|^2+\frac{d-1}2|\nabla\varphi|^2$, $X=\Delta\varphi$, and one looks at the maximum of $|X|$.
```

Bibliography: [RYZ12] D. Ryabogin, V. Yaskin, A. Zvavitch, *Harmonic analysis and uniqueness questions in convex geometry*, in: Recent Advances in Harmonic Analysis and Applications, Springer Proc. Math. Stat. 25 (2013), 327–337. [MM96] E. Makai Jr., H. Martini, *On bodies associated with a given convex body*, Canad. Math. Bull. 39 (1996), 448–459.
[Tal76] G. Talenti, *Elliptic equations and rearrangements*, Ann. Scuola Norm. Sup. Pisa 3 (1976), 697–718. [Gar06] R. J. Gardner, *Geometric Tomography*, 2nd ed., Cambridge 2006.

## 13. Code

`code_A/verify_boxes.py`: the interval-arithmetic verification (output `verify_boxes.out`; about two seconds). `code_A/table1.py`: Table 1 (output `table1.out`). `code_A/test_bodies.py`: tests on bodies of revolution (output `test_bodies.out`). `code_A/higher_dimension.py`: floating point tests for Theorem 4 and for higher dimension (output `higher_dimension.out`).

## Errata after the audit (22 December 2026, 09:18 PT)

Added when the results were recorded; the text above is unchanged (audited version: md5 5474f02ba8b419a8f3e02fb14b0c1e31). References: `audit_hostile_A.md`, Section 8; `audit_hostile_A2.md`, Sections 4 and 5.

* **E1 (credit; fix F1).** Section 9, "Consequence", and Section 12: that a body $K\subset\mathbb R^3$, not a ball, with $M_K\equiv c_1$, $P_K\equiv c_2$ has no interior point through which all plane sections have the same area is contained in [MM96, Theorem 3], in every dimension, because $M_K$ is constant. Theorem 2 is not needed for it. Only the statement on equichordal points (Theorem 1) is new.
* **E2 (fixes F2, F3).** Section 12 is replaced by the text of the sheet N110, Part A. There the chords are normalized to length $2$ *or* the sections to area $\pi$, the point is an interior point, and no macros are used that the sheet does not define.
* **E3 (superseded).** `constructor_A2.md`, Theorem 2′, contains the last sentence of Theorem 4 (with $\frac2d$ in place of $\frac{4d}{(d+1)^2}$) and answers point (a) of "Still open near the new theorems" in Section 9 for $d=4,5,6$.
