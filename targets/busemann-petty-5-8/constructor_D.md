# Constructor D (fourth pass): interior non-oscillation, endpoint finiteness, odd n

Curated by Paata Ivanisvili

STATUS (2026-12-10 13:32 UTC; complete draft; nothing here is audited). Tags: [proved] (proof written here), [conditional on X],
[numerical], [failed]. If the proofs below survive a hostile audit and a blind reconstruction, they settle (BP5) for bodies of
revolution in every even dimension $n\ge6$. Problem N112 itself (general bodies, odd $n$, and $n=4$ without extra regularity)
remains OPEN.

## Summary
1. **Lemma D1 (same-angle crossing lemma)** [proved] (§1). For a planar convex body $M$ with $0\in\operatorname{int}M$ and every open
   interval $U$ of angles: $S^-_U(h_M-1)\ge S^-_U(\rho_M-1)-2$ and $S^-_U(\rho_M-1)\ge S^-_U(h_M-1)-2$. In particular the sign
   changes of $h-1$ accumulate at an angle $\theta^*$ iff those of $\rho-1$ do.
2. **Theorem D2 (Lemma $N_n$, interior non-oscillation)** [proved] (§2). $n=2k+2\ge6$, $R=Z=1$: the sign changes of $h-1$ (equivalently
   $\rho-1$) do not accumulate at any point of $(0,\pi/2)$. Mechanism: at an accumulation point $a$, D1 + C Prop. 4.5 give contact of
   order $k$ with the circle at $a$ and at $b=\frac\pi2-a$; the Euler form then gives a Taylor gain $\nu^k$ per reflection, while the
   only nonlinear defect (the polar angle of a boundary point differs from its normal angle by $\theta\approx\eta'$) shifts windows
   by $O(\nu^{k-1}F)$; a shrinking-window iteration forces $h\equiv1$ near $a$.
3. **Theorem D3 (endpoints)** [proved] (§3). $n=2k+2\ge6$, $R=Z=1$: if $\partial_q^j[1/H(\sqrt{1-q})-1]_{q=0}=0$ for $j<k$ (contact of
   order $2k-1$ at the equatorial normal; for $n=6$ this is just $r_e=1$), then $h\equiv1$ near the polar and the equatorial
   normals. Mechanism: the cycle polar normal $\to$ (Fuchsian end, weight-preserving) $\to$ equatorial direction $\to$ equatorial
   normal $\to$ (regular end, gains $x^k$) $\to$ polar direction $\to$ polar normal gains $\nu^k$; same iteration.
4. **Theorem D4** [proved, given D1–D3 and the verified C1] (§4). For every even $n\ge6$, every origin-symmetric convex body of
   revolution solving (BP5) is an ellipsoid. In particular Lemma $M_6$ holds, and B's (3.1) holds for every even $n\ge6$.
5. **$n=4$** [conditional on $h\in C^2$ near accumulation points, resp. extra regularity at the ends] (§5). **Odd $n$** [failed] (§6).

Notation: `constructor_B.md` §0, `constructor_C.md` §0: $n=2k+2$, $R=Z=1$, $g(z)=\rho(\arccos z)^{n-1}$, $H(s)=h(\arcsin s)$,
$u=1/H$, $\eta=h-1$, $\varphi=\rho-1$, $t=s^2$, $\delta=t\,\frac d{dt}=\frac12\tan\alpha\,\frac d{d\alpha}$, $P_k(x)=\prod_{j<k}(x+j+\frac12)$,
$e(\theta)=(\sin\theta,\cos\theta)$ (angle $\theta$ from the axis); $h(\theta)=h_M(e(\theta))$, $\rho(\theta)=\rho_M(e(\theta))$.
Verified inputs used: B Prop. 1.2 (Euler form (1.1) and $H\in C^k(0,1]$, $h\in C^k(0,\pi)$), C Lemma 1.2, C Theorem C1, C Prop. 4.5.
Normalized Euler form ($2\beta_k=(k-1)!/P_k(0)$):
$$P_k(\delta)[u-1](s)=P_k(0)\,\big(g(s)-1\big)\quad(0<s\le1),\qquad\text{i.e.}\quad P_k(\delta)\Big[\tfrac1{1+\eta}-1\Big](\alpha)=P_k(0)\big((1+\varphi(\tfrac\pi2-\alpha))^{n-1}-1\big).\tag{0.1}$$
Integrated form (C Lemma 2.1, blind C (3.2)): with $x=s^2$,
$$u(\sqrt x)-1=P_k(0)\,x^{-(k-\frac12)}J^k\big[y^{-1/2}(g(\sqrt y)-1)\big](x),\qquad J^kF(x)=\tfrac1{(k-1)!}\int_0^x(x-y)^{k-1}F(y)\,dy.\tag{0.2}$$

## 1. Lemma D1 (same-angle crossing lemma) [proved]

**Lemma D1.** Let $M\subset\mathbb R^2$ be a convex body, $0\in\operatorname{int}M$, and $U$ an open interval of angles. Then
$S^-_U(h-1)\ge S^-_U(\rho-1)-2$ and $S^-_U(\rho-1)\ge S^-_U(h-1)-2$ (with $\infty-2=\infty$).

*Proof.* (i) $h\ge\rho$ pointwise: $h(\theta)\ge\langle\rho(\theta)e(\theta),e(\theta)\rangle=\rho(\theta)$.
(ii) If $x^*\in\partial M$ is a local minimum of $|\cdot|$ on $\partial M$, then $e^*=x^*/|x^*|$ is an outer normal at $x^*$, so
$h(e^*)=|x^*|$. Indeed, let $T$ be the tangent cone of $M$ at $x^*$; it is a closed convex cone $\ne\mathbb R^2$ with $-x^*\in T$
($0\in M$). Its boundary rays are the one-sided tangent directions $r=\lim(y-x^*)/|y-x^*|$, $y\in\partial M$, $y\to x^*$, and
$\langle y-x^*,x^*\rangle=\frac12(|y|^2-|x^*|^2-|y-x^*|^2)\ge-\frac12|y-x^*|^2$ gives $\langle r,x^*\rangle\ge0$. If the angle of $T$ were
$<\pi$, every element $ar_1+br_2$ ($a,b\ge0$) would have $\langle\cdot,x^*\rangle\ge0$, contradicting $-x^*\in T$. So $T$ is a half-plane,
$r_2=-r_1$, hence $\langle r_1,x^*\rangle=0$ and $T=\{v:\langle v,x^*\rangle\le0\}$; the normal cone is $\mathbb R_+x^*$.
(iii) Let $\psi_1<\dots<\psi_m$ in $U$ with $\sigma_i=\operatorname{sign}(\rho(\psi_i)-1)\ne0$ alternating. For $2\le i\le m-1$ let $E_i$ be the
component of $\{\psi\in U:\sigma_i(\rho(\psi)-1)>0\}$ containing $\psi_i$; then $E_i\subset(\psi_{i-1},\psi_{i+1})$, $\rho=1$ at its endpoints,
and $E_2<E_3<\dots<E_{m-1}$ are disjoint intervals. If $\sigma_i=+1$ put $p_i=\psi_i$: $h(p_i)\ge\rho(p_i)>1$ by (i). If $\sigma_i=-1$ let
$p_i$ minimize $\rho$ on $\bar E_i$; $\rho(p_i)<1$, so $p_i\in E_i$, the point $\rho(p_i)e(p_i)$ is a local minimum of $|\cdot|$ on $\partial M$,
and $h(p_i)=\rho(p_i)<1$ by (ii). The $p_i$ increase and $h-1$ alternates on them: $S^-_U(h-1)\ge m-3$. Take $m=S^-_U(\rho-1)+1$ (or $m$
arbitrary). (iv) Apply this to $M^\circ$: $\operatorname{sign}(h_{M^\circ}-1)=-\operatorname{sign}(\rho_M-1)$, $\operatorname{sign}(\rho_{M^\circ}-1)=-\operatorname{sign}(h_M-1)$. ∎

D1 is the local converse asked for in C §4 ("plausible from a local form of Lemma 1.1"). With C Prop. 4.5 it gives:

**Corollary D1'.** [proved] $n=2k+2\ge4$, $R=Z=1$. Let $\mathcal A\subset[0,\frac\pi2]$ be the set of accumulation points of sign
changes of $h-1$ (normal angles); by D1 it is also that of $\rho-1$ (directions). Then $\mathcal A$ is closed and invariant under
$\alpha\mapsto\frac\pi2-\alpha$. For $a\in\mathcal A\cap(0,\frac\pi2)$: $\eta^{(j)}(a)=\eta^{(j)}(\frac\pi2-a)=0$ for $0\le j\le k$.
*Proof.* $a\in\mathcal A$ interior $\Rightarrow$ (C Prop. 4.5(b)) $\rho-1$ accumulates at $\frac\pi2-a$ $\Rightarrow$ (D1) $h-1$ accumulates at
$\frac\pi2-a$. The derivatives: C Prop. 4.5(a) at $a$ and at $\frac\pi2-a$ (Rolle, $h\in C^k(0,\pi)$). For the endpoints see §4. ∎

## 2. Theorem D2 (Lemma $N_n$: no interior accumulation), $n=2k+2\ge6$ [proved]

**Theorem D2.** Let $n=2k+2\ge6$ and let $K$ be a (BP5) body of revolution with $R=Z=1$. Then $\mathcal A\cap(0,\frac\pi2)=\emptyset$.

*Proof.* Suppose $a\in\mathcal A\cap(0,\frac\pi2)$, $b=\frac\pi2-a$ (possibly $b=a$). By D1', $\eta\in C^k$ near $a,b$ and
$\eta^{(j)}(a)=\eta^{(j)}(b)=0$, $j\le k$. Fix $\nu_*>0$ with $[a-2\nu_*,a+2\nu_*],[b-2\nu_*,b+2\nu_*]\subset(0,\frac\pi2)$, and for $0<\nu\le\nu_*$ put
$$F_c(\nu)=\sup_{|\alpha-c|\le\nu}|\eta^{(k)}(\alpha)|\ (c=a,b),\qquad F(\nu)=\max(F_a(\nu),F_b(\nu)).$$
$F$ is nondecreasing and $F(\nu)\to0$ ($\eta^{(k)}$ continuous, $=0$ at $a,b$). Taylor at $c$: for $|\alpha-c|\le\nu$, $j\le k$,
$$|\eta^{(j)}(\alpha)|\le\frac{\nu^{k-j}}{(k-j)!}F_c(\nu).\tag{2.1}$$
Shrinking $\nu_*$ we may assume $|\eta|,|\eta'|,|\eta''|\le\frac1{10}$ on the windows $|\alpha-c|\le2\nu_*$ (continuity, (2.1)),
hence $|\varphi|\le\frac15$ on the direction windows by (2.3) below, and $\nu_*^{k-2}F(\nu_*)\le1$.

*Step 1 (Euler step).* $P_k(\delta)=\sum_{i\le k}c_i(\alpha)\frac{d^i}{d\alpha^i}$ with $c_k=(\frac12\tan\alpha)^k$; on the windows
$c_k\ge\gamma>0$ and $|c_i|\le\Gamma$. Put $w=\frac1{1+\eta}-1$. By Faà di Bruno and (2.1), for $|\alpha-c|\le\mu$: $|w^{(i)}(\alpha)|\le C\mu F_c(\mu)$
for $i<k$; and since $w^{(k)}=-(1+\eta)^{-2}\eta^{(k)}+(\text{products of}\ge2\text{ derivatives of order}<k)$, each product being
$\le C\mu^kF_c^2\le C\mu F_c$, we get $|\eta^{(k)}|\le(1+|\eta|)^2\big(|w^{(k)}|+C\mu F_c(\mu)\big)\le2|w^{(k)}|+C\mu F_c(\mu)$. From (0.1) and $|(1+\varphi)^{n-1}-1|\le2(n-1)|\varphi|$:
$$|\eta^{(k)}(\alpha)|\le C_0\,|\varphi(\tfrac\pi2-\alpha)|+C_0\,\mu F_c(\mu)\qquad(|\alpha-c|\le\mu,\ c\in\{a,b\}),\tag{2.2}$$
with $C_0$ depending on $n,\gamma,\Gamma$ only. Note $\frac\pi2-\alpha$ ranges over $|\psi-c'|\le\mu$, $c'=\frac\pi2-c\in\{b,a\}$.

*Step 2 (Legendre step).* Near $c'$, $h\in C^2$ with $h+h''\ge1-\frac2{10}>0$, so $\beta\mapsto x(\beta)=h\,e(\beta)+h'e'(\beta)$ is a $C^1$
regular parametrization of $\partial M$ by the normal angle, the point $x(\beta)$ has polar angle $\psi(\beta)=\beta+\vartheta(\beta)$,
$\vartheta=\arctan\frac{h'}h$, $\psi'=\frac{h(h+h'')}{h^2+h'^2}>0$, and $\rho(\psi(\beta))=\sqrt{h^2+h'^2}(\beta)$. Hence
$$|\vartheta(\beta)|\le2|\eta'(\beta)|,\qquad|\varphi(\psi(\beta))|\le|\eta(\beta)|+\eta'(\beta)^2 .\tag{2.3}$$
Let $0<\mu<\nu\le\nu_*$ with $\nu-\mu\ge2\nu^{k-1}F(\nu)$. By (2.1) with $j=1$, $|\vartheta|\le2\nu^{k-1}F(\nu)$ on $|\beta-c'|\le\nu$, so
$\psi(c'+\nu)\ge c'+\mu$, $\psi(c'-\nu)\le c'-\mu$; by monotonicity every direction $\psi$ with $|\psi-c'|\le\mu$ is $\psi(\beta)$ for some
$|\beta-c'|\le\nu$. By (2.3) and (2.1): $|\varphi(\psi)|\le\nu^kF(\nu)+\nu^{2k-2}F(\nu)^2\le2\nu^kF(\nu)$ (as $\nu^{k-2}F(\nu)\le1$).

*Step 3.* Insert into (2.2), take the sup over $|\alpha-c|\le\mu$, and absorb $C_0\mu F_c(\mu)\le\frac12F_c(\mu)$ ($\mu\le\nu_*\le\frac1{2C_0}$):
$$F(\mu)\le C_1\,\nu^k\,F(\nu)\qquad\text{whenever }0<\mu<\nu\le\nu_*,\ \ \nu-\mu\ge2\nu^{k-1}F(\nu),\qquad C_1=4C_0.\tag{2.4}$$
*Step 4 (shrinking windows).* Choose $\nu_0\le\nu_*$ with $C_1\nu_0^k\le\frac12$ and $8\nu_0^{k-2}F(\nu_0)\le1$ (possible: $k\ge2$, $F\to0$).
Put $\nu_{i+1}=\nu_i-2\nu_i^{k-1}F(\nu_i)$. Inductively $F(\nu_{i})\le2^{-i}F(\nu_0)$ by (2.4), and
$\nu_0-\nu_i\le2\nu_0^{k-1}\sum_j2^{-j}F(\nu_0)\le4\nu_0^{k-1}F(\nu_0)\le\frac{\nu_0}2$. So $\nu_i\ge\nu_0/2$ and $F(\nu_0/2)\le F(\nu_i)\le2^{-i}F(\nu_0)\to0$.
Thus $\eta^{(k)}\equiv0$ on $|\alpha-a|\le\nu_0/2$, and with $\eta^{(j)}(a)=0$ ($j<k$), $\eta\equiv0$ there: $h\equiv1$ near $a$, so $a\notin\mathcal A$.
Contradiction. ∎

*Remarks.* (1) Where $k\ge2$ is used: $h\in C^2$ with $\eta''(c')=0$ (curvature radius $\to1$, Step 2), and $\nu^{k-2}F(\nu)\to0$
(Step 4). (2) The argument is a uniqueness theorem for the local system (0.1)+(2.3) near the pair $\{a,b\}$ with zero
"initial data" ($k$-jets at $a$ and $b$); at the linear level this is ODE uniqueness for the order-$2k$ system of B Remark 4.2. The
only non-ODE feature, the state-dependent deviation $\vartheta$, is controlled because it is itself $O(\nu^{k-1}F)$.
(3) No smoothness beyond B Prop. 1.2 is assumed. (4) With C Prop. 4.4: if $r_e\ne1$ then $\mathcal A=\emptyset$, so by C1
$K=B^n$, contradicting $r_e\ne1$. **Hence $r_e=1$ for every (BP5) body of revolution with $R=Z=1$ in every even $n\ge6$; for $n=6$
this is Lemma $M_6$.** [proved, given D2]

## 3. Theorem D3 (the two ends), $n=2k+2\ge6$ [proved]

Four functions of $x\in[0,x_0]$ ($x$ = squared sine of the angle to the relevant axis):
- $W_p(x)=u(\sqrt x)-1$: support side at the polar normal (normal angle $\alpha$, $\sin^2\alpha=x$);
- $G_e(x)=g(\sqrt x)-1$: radial side at the equatorial direction (elevation $e$ from the equator, $\sin^2e=x$);
- $W_e(x)=u(\sqrt{1-x})-1$: support side at the equatorial normal (normal elevation $\beta$, $\sin^2\beta=x$);
- $G_p(x)=g(\sqrt{1-x})-1$: radial side at the polar direction (polar angle $\psi$, $\sin^2\psi=x$).

By (0.2), (0.1) (with $\delta=-(1-x)\partial_x$ in the variable $x=1-t$) and B Prop. 1.2:
$$\text{(E1)}\ \ W_p=P_k(0)\,P_k(x\partial_x)^{-1}G_e,\qquad\text{(E2)}\ \ P_k(-(1-x)\partial_x)W_e=P_k(0)\,G_p,\qquad W_e\in C^k[0,x_0],$$
where $P_k(x\partial_x)^{-1}=\prod_{j<k}(x\partial_x+c_j)^{-1}$, $c_j=j+\frac12$, $(x\partial_x+c)^{-1}F(x)=x^{-c}\int_0^xy^{c-1}F(y)\,dy$. [The operator in
(0.2) and this product agree: both send bounded continuous $F$ to bounded solutions $V$ of $P_k(x\partial_x)V=F$ (B Lemma 1.1:
$\partial_x^k[x^{k-\frac12}V]=x^{-\frac12}P_k(x\partial_x)V$), and $\ker P_k(x\partial_x)=\operatorname{span}\{x^{-c_j}\}$ has no bounded element.]

**Theorem D3.** $n=2k+2\ge6$, (BP5), $R=Z=1$. If $\partial_x^jW_e(0)=0$ for $0\le j\le k-1$, then $h\equiv1$ near $\alpha=0$ and near
$\alpha=\frac\pi2$. (For $n=6$ the hypothesis is $W_e(0)=W_e'(0)=0$, i.e. $R=1$ and $H'(1)=0$, i.e. $r_e=R-H'(1)=1$.)

*Proof.* For $0<\nu\le x_0$ define the nondecreasing quantities
$$a(\nu)=\sup_{0<x\le\nu}\frac{|G_e(x)|}{x^k},\quad f(\nu)=\sup_{x\le\nu}|\partial_x^kW_e|,\quad p(\nu)=\sup_{x\le\nu}|G_p|,\quad
b(\nu)=\sup_{0<x\le\nu}\max_{i\le2}\frac{|(x\partial_x)^iW_p(x)|}{x^k}.$$
*(S3) Regular end.* $P_k(-(1-x)\partial_x)=\sum_{i\le k}a_i(x)\partial_x^i$, $a_k=(-1)^k(1-x)^k$, $a_i$ polynomials, $A:=\sum_i\sup_{[0,1/2]}|a_i|$.
Taylor at $0$ with $\partial^j_xW_e(0)=0$ ($j<k$): $|\partial_x^jW_e(x)|\le x^{k-j}f(\nu)$ ($x\le\nu$). From (E2), for $\nu\le\nu_3:=\min(\frac12,2^{-k-1}/A)$:
$f(\nu)\le2^k(P_k(0)p(\nu)+A\nu f(\nu))$, so $f(\nu)\le c_3\,p(\nu)$, $c_3=2^{k+1}P_k(0)$; and $|W_e(x)|\le x^kf(\nu)/k!$.
*(S1) Fuchsian end.* $(x\partial_x+c)^{-1}$ maps $\{|F|\le Ax^m\}$ into $\{|V|\le\frac A{c+m}x^m\}$, and $x\partial_x(x\partial_x+c)^{-1}F=F-c(x\partial_x+c)^{-1}F$. By
partial fractions of $z^i/P_k(z)$ ($i\le2\le k$, distinct $c_j$), $(x\partial_x)^iP_k(x\partial_x)^{-1}=[i=k]\,\mathrm{Id}+\sum_jA_{ij}(x\partial_x+c_j)^{-1}$, so
by (E1): $b(\nu)\le c_1\,a(\nu)$. (For $i=0$: $|W_p|\le\frac{P_k(0)}{P_k(k)}a(\nu)x^k$.)
*(S2) Legendre at the equator.* By (S3) and the hypothesis, $\eta_e(\beta):=h(\frac\pi2-\beta)-1=-W_e/(1+W_e)$ at $x=\sin^2\beta$ satisfies
$|\eta_e|\le2x^kf$, $|\eta_e'|\le6f\sin^{2k-1}\beta$, $|\eta_e''|\le Cf\sin^{2k-2}\beta\to0$ ($k\ge2$). So near the equator point the
boundary is a $C^1$ regular curve parametrized by $\beta$, the direction elevation of $x(\frac\pi2-\beta)$ is $e(\beta)=\beta+\vartheta_e$,
$|\vartheta_e|\le12f(\nu)\sin^{2k-1}\beta$, $e(\cdot)$ increasing and odd. If $\mu\le\nu(1-24\nu^{k-1}f(\nu))$, every direction with
$\sin^2e\le\mu$ is attained at some $\sin^2\beta\le\nu$, and $\sin\beta\le\sin e\,(1+24\nu^{k-1}f(\nu))$. With (2.3):
$|G_e|\le2(n-1)(|\eta_e|+\eta_e'^2)$, hence $a(\mu)\le c_2\,f(\nu)$.
*(S4) Legendre at the pole.* By (S1), $\eta_p(\alpha):=h(\alpha)-1$ satisfies, with $\frac d{d\alpha}=2\cot\alpha\,x\partial_x$:
$|\eta_p|\le2b\,x^k$, $|\eta_p'|\le6b\sin^{2k-1}\alpha$, $|\eta_p''|\le Cb\sin^{2k-2}\alpha\to0$. As in (S2): if $\mu\le\nu(1-24\nu^{k-1}b(\nu))$, every
polar direction with $\sin^2\psi\le\mu$ is $x(\alpha)$ for some $\sin^2\alpha\le\nu$, and $p(\mu)\le2(n-1)(2b\nu^k+36b^2\nu^{2k-1})\le c_4\,\nu^k\,b(\nu)$.
*Cycle.* Given $\nu$, put $\nu_1=\nu(1-24\nu^{k-1}b(\nu))$ and $\mu=\nu_1(1-24c_3c_4\nu^{2k-1}b(\nu))$. Then $f(\nu_1)\le c_3p(\nu_1)\le c_3c_4\nu^kb(\nu)$,
so $\mu\le\nu_1(1-24\nu_1^{k-1}f(\nu_1))$, and
$$b(\mu)\le c_1a(\mu)\le c_1c_2f(\nu_1)\le c_1c_2c_3p(\nu_1)\le C\,\nu^k\,b(\nu),\qquad \mu\ge\nu\,(1-C'\nu^{k-1}b(\nu)).\tag{3.1}$$
*Iteration.* $b(\nu)<\infty$ and $\nu^{k-1}b(\nu)\to0$ (by (S1),(S2),(S3), $b\le c_1c_2f\le C$). Choose $\nu_0$ with $C\nu_0^k\le\frac12$,
$4C'\nu_0^{k-1}b(\nu_0)\le1$, and iterate (3.1): $b(\nu_i)\le2^{-i}b(\nu_0)$ and $\prod_i(1-C'\nu_i^{k-1}b(\nu_i))\ge1-2C'\nu_0^{k-1}b(\nu_0)\ge\frac12$, so
$\nu_i\ge\nu_0/2$ and $b(\nu_0/2)=0$: $W_p\equiv0$, $h\equiv1$ near the polar normal. Then $G_p\equiv0$ near $x=0$ by (S4), so $f\equiv0$
by (S3), and $W_e\equiv0$ near $0$ (Taylor): $h\equiv1$ near the equatorial normal. ∎

*Remarks.* (1) The gain: (E1) preserves the weight $x^k$ (factor $P_k(0)/P_k(k)$), (E2) turns weight $0$ into weight $k$, so one
cycle gains $\nu^k$. At the linear level this is the statement that the Fuchsian ODE of B Remark 4.2 (indicial roots
$0,..,k-1,\frac12,..,k-\frac12$ at $x=0$) has no nonzero solution that is $O(x^k)$. (2) The hypothesis is exactly B's condition
"$E_1=\dots=E_{k-1}$ take the ball values" (contact of order $2k-1$ at the equator); D3 removes the flat perturbations that B's
formal Theorem 3.2 cannot see. (3) $k\ge2$ is used for $(x\partial_x)^2W_p$ in (S1) and for $\eta''\to0$ in (S2), (S4).

## 4. Theorem D4: (BP5) bodies of revolution in even dimensions $n\ge6$ are ellipsoids [proved, given D1–D3]

**Theorem D4.** Let $n\ge6$ be even and let $K\subset\mathbb R^n$ be an origin-symmetric convex body of revolution solving (BP5).
Then $K=E_{R,Z}$ is an ellipsoid. No smoothness is assumed.

*Proof.* By $GL(n)$-invariance (B Remark 3.5, blind C Lemma 4.1) assume $R=Z=1$ and suppose $K\ne B^n$. By C1,
$S^-_Q(h-1)=\infty$, so by compactness $\mathcal A\ne\emptyset$; by D2, $\mathcal A\subset\{0,\frac\pi2\}$.
- If $0\in\mathcal A$: $\Phi(x):=x^{k-\frac12}W_p(x)\in C^k(0,1]$ has sign changes accumulating at $0^+$. The mean value theorem between
  consecutive alternating witnesses, applied $k$ times, carries this to $\Phi^{(k)}=P_k(0)\,x^{-1/2}G_e$ (B Lemma 1.1 and (0.1)). So
  $\rho-1$ accumulates at the equatorial direction, and by D1 $h-1$ accumulates at the equatorial normal: $\frac\pi2\in\mathcal A$.
- So $\frac\pi2\in\mathcal A$: $W_e\in C^k[0,x_0]$ has sign changes accumulating at $0^+$; Rolle and continuity give
  $\partial_x^jW_e(0)=0$ for $j\le k$. By D3, $h\equiv1$ near $\frac\pi2$, so $\frac\pi2\notin\mathcal A$. Contradiction. ∎

**Corollaries.** [proved, given D4] Lemma $M_6$; B's identities (3.1) for every even $n\ge6$; B's T4.1(c), C3.3 and Paper 95
Theorem E(c) hold unconditionally for even $n\ge6$ (the body is an ellipsoid). C Prop. 4.4 is not needed.

What D4 uses: B Prop. 1.2 (verified), C1 (verified), C Prop. 4.5 (hostile pass only), D1–D3 (new, unaudited).

## 5. $n=4$ ($k=1$) [open; partial]

D1 holds in every dimension. The proof of D2 goes through for $k=1$ if $h\in C^2$ near the interior accumulation points: then
$F(\nu)=\sup|\eta'|=o(\nu)$, (2.4) reads $F(\mu)\le C_1\nu F(\nu)$ for $\nu-\mu\ge2F(\nu)$, the quadratic term $\eta'^2\le\nu F$ is
absorbed, and Step 4 works with $F(\nu_0)\le\nu_0/8$. So: [conditional on $h\in C^2(0,\frac\pi2)$] no interior accumulation in
$\mathbb R^4$. D3 for $k=1$ needs $(x\partial_x)^2W_p$, i.e. a bound on $x\partial_xG_e$, so extra regularity at the ends; not written
out [open]. If both hold for $C^\infty$ meridians, Paper 95 Lemma F follows; this was not checked within the time box.

## 6. Odd $n$ [failed]

D1 is dimension-free, but D2 and D3 use the local Euler form (0.1), and D4 uses C1. For odd $n$ (BP5) is
$\int_0^sf(z)(s^2-z^2)^{(n-4)/2}dz=\beta s^{n-3}(u-1)$ with a half-integer exponent; its inverse contains a half-order
Riemann–Liouville derivative, which is nonlocal, so the radial function at one direction is not a local function of the support
function at the reflected normal, and neither the Taylor-gain iteration nor the Rolle chain applies. The half-order Abel step
is not variation diminishing (hostile C §2.12). No sign-change-diminishing substitute was found in the time box.

## 6a. Numerics [numerical]

`code_D/test_D1.py` (output `test_D1.txt`, 13 s, one thread): 300 random convex polygons (6–60 vertices at radii
$1\pm(0.01$–$0.2)$, so many crossings), with exact $h$ and $\rho$ on a grid of $2\cdot10^5$ angles, 20 random arcs each (5980 arcs):
no violation of $|S^-_U(h-1)-S^-_U(\rho-1)|\le2$; histogram of the difference $\{-2:60,-1:796,0:4380,1:703,2:41\}$, so the constant
$2$ in D1 is attained. D2–D4 are uniqueness statements and were not tested numerically; C's numerics (only the ball is found in
$\mathbb R^6$, `code_C/`) are consistent with D4.

## 7. Ledger

| # | claim | dimension | tag |
|---|---|---|---|
| D1 | same-angle crossing lemma $\lvert S^-_U(h-1)-S^-_U(\rho-1)\rvert\le2$ on every interval $U$ | plane | [proved] |
| D1' | accumulation set $\mathcal A$ closed, reflection-invariant; $k$-jet of $h-1$ vanishes on $\mathcal A\cap(0,\frac\pi2)$ | even $n\ge4$ | [proved] |
| D2 | Lemma $N_n$: no interior accumulation | even $n\ge6$ | [proved] |
| D2' | $r_e=1$ (Lemma $M_6$ for $n=6$) | even $n\ge6$ | [proved, given D2 + C1 + C Prop. 4.4] |
| D3 | contact of order $2k-1$ at the equatorial normal $\Rightarrow h\equiv1$ near both ends | even $n\ge6$ | [proved] |
| D4 | every (BP5) body of revolution is an ellipsoid | even $n\ge6$ | [proved, given D1–D3] |
| §5 | no interior accumulation | $n=4$ | [conditional on $h\in C^2$] |
| §5 | ends, Lemma F | $n=4$ | [open] |
| §6 | odd $n$ | odd $n$ | [failed] |

## 8. Points for the auditors (where an error would most likely hide)
1. D1(ii): the tangent cone at a local minimum of $|\cdot|$ on $\partial M$ (one-sided tangents as limits of chords).
2. D2 Step 2: $h\in C^2$ with $h+h''>0$ near $b$ (uses $k\ge2$ and $\eta''(b)=0$), monotonicity of $\psi(\beta)$, and the window
   covering condition $\nu-\mu\ge2\nu^{k-1}F(\nu)$.
3. D2 Step 1: the absorption of all lower-order terms uses only (2.1), i.e. the vanishing of the $(k-1)$-jet at $a$ and $b$.
4. D3 (S1): identification of (0.2) with $\prod_j(x\partial_x+c_j)^{-1}$ and the partial-fraction bound for $(x\partial_x)^i$, $i\le2$.
5. D3 (S2), (S4): the Legendre steps at the equator point and the pole point, and the weight comparison $\sin\beta\le\sin e(1+\dots)$.
6. D3 iteration (3.1): the shrink factors depend on $b(\nu)$ at the larger window only.
7. D4: the transfer of accumulation from the polar normal to the equatorial normal (Rolle on $(0,\varepsilon)$, then D1).
