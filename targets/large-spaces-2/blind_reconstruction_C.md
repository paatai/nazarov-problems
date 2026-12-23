Curated by Paata Ivanisvili

# Blind reconstruction C (level 1): Theorem A of `audit_hostile_A.md`, Section 6 (`large-spaces-2`; N141, N142)

Tuesday 22 December 2026. Start 01:02 PT; complete proof saved at 01:07 PT; numerics and last reading until 01:09 PT. This file was closed before anything else of Section 6 was opened.

**What was read.** The rules, and of `audit_hostile_A.md` (md5 9754edd8842b541754f14767432975a6) only the lines 113-122: the setting, the box "Theorem A" and the paragraph "Consequences". The lemma and the proof that follow, and all other sections, were not displayed. Of this folder I had read before only `blind_statements_A.md` and my own `blind_reconstruction_B.md`.

**What I knew.** (1) The task mentions that the printed proof uses the little Grothendieck theorem, so I had this hint. The proof below does not use the theorem; Lemma 3 is a self-contained substitute (Maurey's change of density, proved here by a separation argument). (2) My report B contains the case of a dual space $X=Y^*$ with $Y$ 2-uniformly PL-convex (Theorem 1 there).
(3) After report B was written I read Nazarov's paper of 1997. The device of Step 3 in Proposition 1 (a sum $\sum\frac1{m(m+1)}\Phi_m$ of functionals that belong to better and better approximations, whose loss is absorbed by an $\ell^2$ weight) is his device for $C(\mathbb T)$, and the function with $\varphi''(t)=(1+t^2)^{-1}$ in Section 4 is also his.

## 0. Verdict

| Claim | Verdict | Constant from the proof |
|---|---|---|
| Theorem A (a), complex, 2-uniformly PL-convex | **VALID** | $\|F\|\le4\sqrt2\,C_0^4M\,k^{-1}\beta^{-2}$ |
| Theorem A (b), real, 2-uniformly convex | **VALID** | $\|F\|\le4\sqrt2\,C_0^4M\,s^{-1}\beta^{-2}$ |
| Theorem A (b), real, subspace of $L^1(\nu)$ | **VALID** | $\|F\|\le2\pi C_0^3(1+6C_0^2M^2)\beta^{-2}$ |
| Consequences | **VALID** (the lists of spaces use known theorems, see Section 5) | |

*Conventions.* "$Z$ is isomorphic to $Y$ with constant $C_0$" means: there is a linear bijection $T:Z\to Y$ with $\|z\|/C_0\le\|Tz\|_Y\le C_0\|z\|$. 2-uniformly PL-convex with constant $k$: $\frac1{2\pi}\int\|z+e^{it}h\|^2dt\ge\|z\|^2+k\|h\|^2$. 2-uniformly convex with constant $s$ (real scalars):
$\frac12(\|z+h\|^2+\|z-h\|^2)\ge\|z\|^2+s\|h\|^2$. The family $(x_j)$ is finite or countable. For $c\in\ell^2$ the series $\sum c_jx_j$ converges in $Z$, and $\|\sum c_jx_j\|\le M\|c\|$.

**Route.** Bang's method needs a convex functional $\Phi$ on $Z$ with a quadratic gain; the "gradient" of $\Phi$ at an extremal choice of signs is a functional on $Z$, hence an element of $X^{**}$. To obtain an element of $X$ one replaces $\Phi$ on a norm compact set by finite maxima of affine functions given by elements of $X$ (Goldstine's theorem). A fixed accuracy serves only finitely many $j$.
A weighted sum over all accuracies serves all $j$, with a loss that tends to infinity as slowly as we like; an $\ell^2$ sequence can pay for it.

## 1. The main proposition

Let $\mathbb S=\{\zeta\in\mathbb C:|\zeta|=1\}$, $\mathbb D=\{|\zeta|\le1\}$ for complex scalars, and $\mathbb S=\{-1,1\}$, $\mathbb D=[-1,1]$ for real scalars; $\sigma$ is the invariant probability measure on $\mathbb S$. Real parts can be ignored for real scalars.

**Proposition 1.** *Let $a_j>0$, $\sum a_j^2<\infty$, and $S(\varepsilon)=\sum_ja_j\varepsilon_jx_j$, $\varepsilon\in\mathbb D^{\mathbb N}$, $K=\{S(\varepsilon):\varepsilon\in\mathbb D^{\mathbb N}\}\subset Z$. Let $\mathcal A\subset Z^*\times\mathbb R$ be a set with $\|\phi\|_{Z^*}\le\Lambda$ for $(\phi,c)\in\mathcal A$ and*
$$\Phi(S)=\sup_{(\phi,c)\in\mathcal A}(\mathrm{Re}\,\phi(S)-c)<\infty\qquad(S\in K).$$
*Suppose that there are $\kappa_j>0$ such that for every $j$ and every $z=S(\varepsilon)$ with $\varepsilon_j=0$ and $\varepsilon_i\in\mathbb S$ for $i\ne j$*

(1.1) $\quad\int_{\mathbb S}\Phi(z+\zeta a_jx_j)\,d\sigma(\zeta)\ge\Phi(z)+\kappa_j.$

*Let $\theta_j\ge1$; if the family is infinite, let $\theta_j\to\infty$. Then there is $F\in X$ with $\|F\|\le\Lambda$ and $a_j|x_j(F)|\ge\kappa_j/(2\theta_j)$ for all $j$.*

*Proof.* **Step 1 (compactness).** The map $\varepsilon\mapsto S(\varepsilon)$ from $\mathbb D^{\mathbb N}$ with the product topology to $Z$ is continuous, because $\|\sum_{j>n}a_j\varepsilon_jx_j\|\le M(\sum_{j>n}a_j^2)^{1/2}$. So $K$ is norm compact, and it is convex. $\Phi$ is convex and $\Lambda$-Lipschitz on $K$.

**Step 2 (approximation by elements of $X$).** *For every $\delta\in(0,1]$ there is a finite set $\mathcal A_\delta\subset X\times\mathbb R$ with $\|F\|\le\Lambda$ for $(F,c)\in\mathcal A_\delta$ such that $\Phi_\delta(S)=\max_{(F,c)\in\mathcal A_\delta}(\mathrm{Re}\,S(F)-c)$, $S\in X^*$, satisfies $|\Phi_\delta-\Phi|\le\delta$ on $K$.*
We may assume $\Lambda>0$. Let $S_1,\dots,S_r$ be an $\eta$-net of $K$, $\eta=\delta/(8\Lambda)$. Choose $(\phi_i,c_i)\in\mathcal A$ with $\mathrm{Re}\,\phi_i(S_i)-c_i\ge\Phi(S_i)-\frac\delta4$. By the Hahn-Banach theorem $\phi_i$ extends to an element of $X^{**}$ of norm at most $\Lambda$, and by Goldstine's theorem there is $F_i\in X$, $\|F_i\|\le\Lambda$, with $|S_l(F_i)-\phi_i(S_l)|\le\frac\delta4$ for $l=1,\dots,r$. If $S\in K$ and
$\|S-S_l\|\le\eta$, then $|S(F_i)-\phi_i(S)|\le\frac\delta4+2\Lambda\eta=\frac\delta2$ for all $i$. Hence $\mathrm{Re}\,S(F_i)-c_i\le\Phi(S)+\frac\delta2$, and
$$\mathrm{Re}\,S(F_l)-c_l\ge\mathrm{Re}\,\phi_l(S)-c_l-\tfrac\delta2\ge\mathrm{Re}\,\phi_l(S_l)-c_l-\Lambda\eta-\tfrac\delta2\ge\Phi(S_l)-\tfrac\delta4-\tfrac\delta8-\tfrac\delta2\ge\Phi(S)-\delta .$$
So $\mathcal A_\delta=\{(F_i,c_i)\}$ has the required property.

**Step 3 (all accuracies at once).** Choose numbers $1\ge\delta_1\ge\delta_2\ge\dots>0$ such that

(1.2) $\quad\delta_m\le\kappa_j/4$ for all $j$ with $\theta_j<m+1$.

This is possible because for every $m$ only finitely many $j$ are concerned. Let $\Phi_m=\Phi_{\delta_m}$, $w_m=\frac1{m(m+1)}$, so $\sum_{m\ge l}w_m=\frac1l$, and $\Psi=\sum_{m\ge1}w_m\Phi_m$. Since $|\Phi_m-\Phi|\le1$ on $K$ and $\Phi$ is bounded on $K$, the series converges uniformly on $K$, and $\Psi$ is continuous on $K$. So $\Psi(S(\varepsilon))$ attains its maximum over the compact set $\mathbb S^{\mathbb N}$ at some $\varepsilon$. Let $S=S(\varepsilon)$, choose
$(F_m,c_m)\in\mathcal A_{\delta_m}$ with $\Phi_m(S)=\mathrm{Re}\,S(F_m)-c_m$, and let $F=\sum_mw_mF_m\in X$. Then $\|F\|\le\Lambda$.

**Step 4 (the lower bound).** Fix $j$ and let $h=a_j\varepsilon_jx_j$, $z=S-h$. For $\zeta\in\mathbb S$ the vector $z+\zeta h$ is $S(\varepsilon')$ for some $\varepsilon'\in\mathbb S^{\mathbb N}$, so $\Psi(z+\zeta h)\le\Psi(S)$ and
$$\Psi(S)\ge\sum_mw_m\int_{\mathbb S}\Phi_m(z+\zeta h)\,d\sigma(\zeta).$$
For every $m$ the integral is at least $\Phi_m(z)$, since $\Phi_m$ is convex and $\int\zeta d\sigma=0$. If $\delta_m\le\kappa_j/4$, then by (1.1) (and the invariance of $\sigma$ under $\zeta\mapsto\varepsilon_j\zeta$) it is at least $\int\Phi(z+\zeta h)d\sigma-\delta_m\ge\Phi(z)+\kappa_j-\delta_m\ge\Phi_m(z)+\kappa_j-2\delta_m\ge\Phi_m(z)+\frac{\kappa_j}2$. By (1.2) with $m=\lfloor\theta_j\rfloor$ and the monotonicity of $(\delta_m)$, this applies to
all $m\ge\lfloor\theta_j\rfloor$. Moreover $\Phi_m(z)\ge\mathrm{Re}\,z(F_m)-c_m=\Phi_m(S)-\mathrm{Re}\,h(F_m)$ for every $m$. Altogether
$$\Psi(S)\ge\Psi(S)-\mathrm{Re}\,h(F)+\frac{\kappa_j}2\sum_{m\ge\lfloor\theta_j\rfloor}w_m\ge\Psi(S)-\mathrm{Re}\,h(F)+\frac{\kappa_j}{2\theta_j}.$$
So $a_j|x_j(F)|\ge\mathrm{Re}\,h(F)\ge\kappa_j/(2\theta_j)$. $\square$

**Corollary 2.** *Suppose that there are constants $\kappa,\Lambda>0$ such that for every sequence $a_j>0$ with $\sum a_j^2\le2$, indexed by a subset of the index set, there is a functional $\Phi$ as in Proposition 1, with this $\Lambda$ and with $\kappa_j=\kappa a_j^2$. Then for all $b_j\ge0$ with $\sum b_j^2\le1$ there is $F\in X$ with $|x_j(F)|\ge b_j$ for all $j$ and $\|F\|\le2\Lambda/\kappa$.*

*Proof.* Omit the indices with $b_j=0$. If infinitely many remain, we number them by $1,2,\dots$, choose $0=n_0<n_1<\dots$ with $\sum_{j>n_i}b_j^2\le4^{-i}$ and let $\theta_j^2=1+i$ for $n_i<j\le n_{i+1}$. Then $\theta_j\to\infty$ and $\sum\theta_j^2b_j^2\le1+\sum_{i\ge1}i4^{-i}=\frac{13}9<2$. If only finitely many remain, let $\theta_j=1$. Apply Proposition 1 with $a_j=\theta_jb_j$: there is $F_0\in X$,
$\|F_0\|\le\Lambda$, with $|x_j(F_0)|\ge\frac{\kappa a_j^2}{2\theta_ja_j}=\frac\kappa2b_j$. Let $F=\frac2\kappa F_0$. $\square$

## 2. Case (a), and case (b) for 2-uniformly convex norms

Let $T:Z\to Y$ be the isomorphism and $|z|=\|Tz\|_Y$, a norm on $Z$ with $\|z\|/C_0\le|z|\le C_0\|z\|$. Let $\sum a_j^2\le2$. For $S\in K$ we have $|S|\le C_0\|S\|\le D:=\sqrt2C_0M$. Let $\Phi(S)=|S|^2$. For $S\in K$
$$\Phi(S)=\sup\{2t\,\mathrm{Re}\,\phi(S)-t^2:\ 0\le t\le D,\ \phi\in Z^*,\ |\phi(z)|\le|z|\ \forall z\in Z\},$$
because $2t\,\mathrm{Re}\,\phi(S)-t^2\le2t|S|-t^2\le|S|^2$, with equality for $t=|S|$ and a functional $\phi$ that norms $S$ for $|\cdot|$. The functionals $2t\phi$ have norm at most $\Lambda=2C_0D=2\sqrt2C_0^2M$ on $(Z,\|\cdot\|)$. The definition of 2-uniform PL-convexity (complex scalars), respectively of 2-uniform convexity (real scalars), gives (1.1) with
$\kappa_j=k|a_jx_j|^2\ge\frac{k\beta^2}{C_0^2}a_j^2$ (with $s$ instead of $k$ in the real case). Corollary 2 with $\kappa=k\beta^2/C_0^2$ yields $\|F\|\le\frac{2\Lambda}\kappa=\frac{4\sqrt2C_0^4M}{k\beta^2}$. $\square$

## 3. A change of density in $L^1$

**Lemma 3.** *Let $y_j\in L^1(\nu)$, $\|\sum c_jy_j\|_1\le M_1\|c\|$ for finitely supported scalar $c$. There is $w\in L^2(\nu)$, $w\ge0$, $\|w\|_2\le1$, such that*
$$\int\Bigl|\sum c_jy_j\Bigr|^2w^{-2}d\nu\le3M_1^2\|c\|^2\qquad\text{for all finitely supported }c.$$
*Here $0\cdot0^{-2}=0$ and $t\cdot0^{-2}=\infty$ for $t>0$; so $y_j=0$ almost everywhere on $\{w=0\}$.*

*Proof.* We may assume that $\nu$ is $\sigma$-finite (all $y_j$ live on a $\sigma$-finite set). Let $u(c)=\sum c_jy_j$ and let $\mathcal H$ be the set of all functions $h=\sum_{i\le r}|u(c^i)|^2$ with finitely supported $c^i$, $\sum_i\|c^i\|^2\le1$. $\mathcal H$ is convex (put the factors $\sqrt\lambda$, $\sqrt{1-\lambda}$ into the sequences).

*(i) $\int h^{1/2}d\nu\le\sqrt3M_1=:K_1$ for $h\in\mathcal H$.* For independent signs $r_i$ and scalars $\alpha_i$ we have $E|\sum r_i\alpha_i|^4\le3(\sum|\alpha_i|^2)^2$, and by Hölder's inequality $(\sum|\alpha_i|^2)^{1/2}\le\sqrt3\,E|\sum r_i\alpha_i|$. So
$\int h^{1/2}\le\sqrt3E\|u(\sum r_ic^i)\|_1\le\sqrt3M_1(E\|\sum r_ic^i\|^2)^{1/2}=\sqrt3M_1(\sum\|c^i\|^2)^{1/2}$.

*(ii)* Let $\mathcal W=\{w\in L^2(\nu):w\ge0,\|w\|_2\le1\}$, a weakly compact convex set, and $L(h,w)=\int hw^{-2}d\nu\in[0,\infty]$. For fixed $h$ the function $L(h,\cdot)$ is convex, because $t\mapsto t^{-2}$ is convex on $[0,\infty)$ (with the value $\infty$ at $0$), and it is lower semicontinuous for the norm of $L^2$ by Fatou's lemma. So its sublevel sets are weakly closed. For $h\in\mathcal H$, $h\ne0$, and
$I=\int h^{1/2}$ the function $w=(h^{1/2}/I)^{1/2}\in\mathcal W$ gives $L(h,w)=I^2\le K_1^2$.

*(iii) For $\eta>0$ and $h_1,\dots,h_r\in\mathcal H$ there is $w\in\mathcal W$ with $L(h_i,w)\le K_1^2+\eta$ for all $i$.* Let $\mathcal E=\{v\in\mathbb R^r:\exists w\in\mathcal W\ \forall i\ L(h_i,w)\le v_i\}$. This set is convex, and it is not empty: for a $w_0$ that belongs by (ii) to $\frac1r\sum h_i\in\mathcal H$ all $L(h_i,w_0)$ are finite. If the claim is false, $\mathcal E$ is disjoint from
$\{v:v_i\le K_1^2+\eta\ \forall i\}$, and there is $\lambda\ne0$ with $\inf_{\mathcal E}\lambda\cdot v\ge\sup\{\lambda\cdot v:v_i\le K_1^2+\eta\}$. So $\lambda_i\ge0$, we may assume $\sum\lambda_i=1$, and $\inf_{\mathcal E}\lambda\cdot v\ge K_1^2+\eta$. Let $h=\sum\lambda_ih_i\in\mathcal H$ and let $w\in\mathcal W$ be such that $L(h,w)\le K_1^2$. For $0<t<1$ let
$w_t=(1-t)w+tw_0\in\mathcal W$. Then $L(h_i,w_t)\le t^{-2}L(h_i,w_0)<\infty$ for all $i$, so $(L(h_i,w_t))_i\in\mathcal E$, and $\sum\lambda_iL(h_i,w_t)=L(h,w_t)\le(1-t)^{-2}K_1^2<K_1^2+\eta$ for small $t$. This is a contradiction.

*(iv)* By (iii) and weak compactness there is for every $\eta>0$ a $w\in\mathcal W$ with $L(h,w)\le K_1^2+\eta$ for all $h\in\mathcal H$; the sets of these $w$ are weakly compact and decrease with $\eta$. So there is $w\in\mathcal W$ with $L(h,w)\le K_1^2$ for all $h\in\mathcal H$. Take $h=|u(c)|^2$, $\|c\|=1$. $\square$

## 4. Case (b) for subspaces of $L^1$

Real scalars. Let $T:Z\to L^1(\nu)$ with $\|z\|/C_0\le\|Tz\|_1\le C_0\|z\|$, $y_j=Tx_j$. Then $\|\sum c_jy_j\|_1\le C_0M\|c\|$ and $\|y_j\|_1\ge\beta/C_0$. Let $w$ be as in Lemma 3 with $M_1=C_0M$, $g=w^2$, so $\int g\,d\nu\le1$. Let $\sum a_j^2\le2$. For $S\in K$, $TS=\sum a_j\varepsilon_jy_j$, Lemma 3 and Fatou's lemma (finite partial sums, a subsequence that converges almost everywhere) give

(4.1) $\quad\int(TS)^2g^{-1}d\nu\le Q^2:=6C_0^2M^2\qquad(S\in K).$

All functions $TS$, $S\in Z$, vanish almost everywhere on $\{g=0\}$; integrals below are over $\{g>0\}$. Let
$$\varphi(t)=\int_0^t\arctan r\,dr,\qquad\varphi''(t)=\frac1{1+t^2},\qquad\varphi^*(\tau)=-\log\cos\tau\ \ (|\tau|<\tfrac\pi2),\qquad\Phi(S)=\int g\,\varphi(TS/g)\,d\nu .$$
We have $0\le\varphi(t)\le\frac\pi2|t|$, so $\Phi$ is finite on $Z$.

*$\Phi$ is a supremum of affine functions.* For $|\tau|<\frac\pi2$ and $t\in\mathbb R$, $\varphi(t)\ge\tau t-\varphi^*(\tau)$, with equality for $\tau=\arctan t$, and $\varphi^*(\arctan t)=\frac12\log(1+t^2)\le|t|$. So for measurable $G$ with $|G|<\frac\pi2$ and $c_G=\int g\varphi^*(G)d\nu<\infty$ we have $\Phi(S)\ge\int G\,TS\,d\nu-c_G$, with equality for $G=\arctan(TS/g)$,
for which $c_G\le\|TS\|_1<\infty$. The functionals $S\mapsto\int G\,TS\,d\nu$ have norm at most $\Lambda=\frac\pi2C_0$ on $Z$.

*Gain.* Let $z$ be as in (1.1), $h=a_jx_j$, $p=Tz/g$, $t=Th/g$. By Taylor's formula with integral remainder
$$\tfrac12(\Phi(z+h)+\Phi(z-h))-\Phi(z)=\frac12\int_{-1}^1(1-|r|)\int\frac{g\,t^2}{1+(p+rt)^2}\,d\nu\,dr .$$
For $|r|\le1$ the vector $z+rh$ is in $K$. By the Cauchy-Schwarz inequality and (4.1)
$$\|Th\|_1^2=\Bigl(\int g|t|\,d\nu\Bigr)^2\le\int\frac{g\,t^2}{1+(p+rt)^2}\,d\nu\cdot\int g\,(1+(p+rt)^2)\,d\nu\le(1+Q^2)\int\frac{g\,t^2}{1+(p+rt)^2}\,d\nu .$$
So the gain is at least $\frac{\|Th\|_1^2}{2(1+Q^2)}\ge\kappa a_j^2$ with $\kappa=\frac{\beta^2}{2C_0^2(1+Q^2)}$. Corollary 2 gives $\|F\|\le\frac{2\Lambda}\kappa=\frac{2\pi C_0^3(1+6C_0^2M^2)}{\beta^2}$. $\square$

## 5. The consequences

Let $X\subset L^2(m)$, $\|f\|_2\le\|f\|_X$, $(\psi_j)$ a Bessel system, $x_j(f)=(f,\psi_j)$. Then $\|\sum c_jx_j\|_{X^*}\le\|\sum c_j\psi_j\|_2\le\|c\|$, so $M=1$.

- *Equivalences.* If $X$ is $C$-large, it satisfies (D) with $c=1/C$; (D) with $c$ and a one-point $b$ gives $\|x_j\|_{X^*}\ge c$; if $\inf_j\|x_j\|_{X^*}>0$ and $Z$ is as in (a) or (b), Theorem A says that $X$ is large. If $X$ is $C$-large for all finite subsystems, then $\|x_j\|\ge1/C$, so $X$ is large. So in these cases the questions N141 and N142 have a positive answer. **Correct.**
- *Complex scalars.* A closed subspace of a 2-uniformly PL-convex space is 2-uniformly PL-convex; so it is enough that $X^*$ is isomorphic to such a space. $C(\mathbb T)^*=M(\mathbb T)$ is an $L^1(\nu)$ space, and $L^1$ has the constant $\frac12$ (short proof in report B, 9.3). For duals of C*-algebras this is a theorem of Haagerup, for complex Banach lattices of cotype 2 (after renorming) a theorem of Davis, Garling and
Tomczak-Jaegermann (J. Funct. Anal. 55 (1984)); both known to me from the review of this paper. **Correct, given these theorems.**
- *Real scalars.* The dual of a quotient $C(K)/N$ is $N^\perp\subset M(K)$, and $M(K)$ is isometric to an $L^1(\nu)$ space. If $X$ is an $L^1$-predual, $X^*$ is an $L^1$ space. **Correct.**
- *$L^p$, $2\le p\le\infty$.* $L^p(m)^*=L^q(m)$, $1<q\le2$, embeds isometrically into an $L^1$ space ($q$-stable variables); $L^\infty(m)^*$ is an abstract $L$-space, hence an $L^1(\nu)$ space by Kakutani's theorem. So $C_0=1$, $M=1$ and the constant does not depend on $p$. **Correct.**

What is not covered: spaces $X$ for which the span $Z$ is not of this type, in particular (as far as the statement goes) $U(\mathbb T)$, the disc algebra (its dual contains $L^1/H^1_0$, which has no equivalent uniformly PL-convex norm by a theorem of Pisier), and general $X$.

## 6. Special and degenerate cases

1. *$X$ reflexive or a dual space.* Then weak* compactness would replace Steps 2 and 3 of Proposition 1.
2. *$X=c_0$.* $X^*=\ell^1$ has the Schur property, and $x_j\to0$ weakly (the $x_j$ are the images of the unit vectors of $\ell^2$ under a bounded operator). So $\|x_j\|\ge\beta$ is possible only for finite families, and nothing has to be proved for infinite ones.
3. *Necessity of an $\ell^2$ condition.* $F\in X$ always has $\sum|x_j(F)|^2\le M^2\|F\|^2$. So $\sum b_j^2<\infty$ is necessary.
4. *Order $\beta^{-2}$.* It cannot be improved in general already for $X=L^\infty$ on two points (example of Nazarov, 1997, Section 2, Remark 1).
5. *$Z$ need not be reflexive in case (b).* For $X^*\supset L^1\oplus_1\ell^1$ the elements $r_j\oplus0$ and $r_j\oplus2^{-j}e_j$ ($r_j$ Rademacher functions) satisfy the hypotheses, and $Z$ contains $\ell^1$. So the case of subspaces of $L^1$ is not contained in the case of 2-uniformly convex norms.
6. *One element.* $x_1$ with $\|x_1\|=\beta\le M$: the best $F$ has norm about $b_1/\beta\le b_1M\beta^{-2}$.

## 7. Remark on the scope of the method

Proposition 1 does not use convexity properties of $X^*$. It uses only that for the given sequence $(a_j)$ there is a convex functional on the compact set $K$ with bounded gradients and with the gain (1.1). If such functionals exist with constants that do not depend on $(a_j)$, then $X$ is large, for countable families as well as for finite ones. So for spaces that can be treated by Bang's method in this form the passage from
finite to countable systems (N142) causes no loss except in the constant. This says nothing about spaces for which finite largeness is known by other methods.

## 8. Numerical sanity checks (evidence only)

40 random families of 2 to 7 vectors in $\ell^1_d$, $3\le d\le10$, scratch program outside the repository. Lemma 3: the best density gives at most $1.05\,\|u\|^2$ (proved: $3\|u\|^2$), where $\|u\|$ is the norm of $c\mapsto\sum c_jy_j$, $\ell^2\to\ell^1_d$. Section 4 with this density and $\sum a_j^2=2$: the gain in (1.1) divided by $\frac{\|Th\|_1^2}{2(1+Q^2)}$ is at least $2.11$; at the signs that maximize
$\Phi$ the quotient $a_jx_j(F)/\kappa_j$ with $F=\arctan(TS/g)$ is at least $7.2$ (both must be $\ge1$).
