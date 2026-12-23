Curated by Paata Ivanisvili

# Constructor D — `natural-upper-tail-tube` (N095): the upper tail at natural speed for fields analytic in a tube

**STATUS: PROVED** (claimed; audit pending). Role: constructor, row D of `targets/NATURAL_SPEED_BRIEF.md` (the brief is a plan and is not used as a source).
Tags as in `targets/ROLES.md`: **[proved]** = complete proof in this file (with the cited theorems), not yet audited.

References inside the repository (all verified, see their `AUDIT.md`): **[CB]** = `targets/nodal-concentration-bf/constructor_B.md`;
**[AU]** = `targets/analytic-upper-tail/constructor_A.md`; **[RU]** = `targets/rm-upper-tail/constructor_A.md`; **[KL]** = `targets/kostlan-lower-tail/constructor_A.md`;
**the sheet** = `problems/N095-*/problem.tex`. From them only the following is used: [RU] Lemmas 2.1, 2.3, 2.4 (§2) and 2.10 (identification of $\nu(0)$),
lower semicontinuity and measurability of component counts ([KL] 9.2(c), (d)), and sheet item (11): its lower tail in Corollary 5, and the existence and finiteness of $\nu(\ell)$ in Proposition 6 when (L) is not assumed.
Everything else is proved here.

## 0. Statements

**Hypotheses.** $m\ge2$; $q:\mathbb R^m\to\mathbb R$, $q\not\equiv0$; $W$ white noise on $\mathbb R^m$; $F=q*W$; $\hat q(\xi)=\int q(x)e^{-i\xi\cdot x}dx$; $T_r=\{x+iy\in\mathbb C^m:|y|<r\}$.
- **(H)** $q$ extends holomorphically to $T_\tau$ for some $\tau>0$, with $|q(x+iy)|\le A(1+|x|)^{-\beta}$ there, for some $A<\infty$, $\beta>m$. (The class $\mathcal A_m$ of [RU].)
- **(L)** $I_b:=\int_{\mathbb R^m}e^{-b|\xi|}\,|\hat q(\xi)|^{-2}d\xi<\infty$ for some $b\in(0,\infty)$ (with $1/0=\infty$).

(L) follows from the pointwise bound **(L$_0$)** $|\hat q(\xi)|^2\ge c_0e^{-a|\xi|}$ for all $\xi$, with any $b>a$. (L) also allows zeros of $\hat q$ with $|\hat q|^{-2}$ locally integrable.

**Examples** (checked in §1): $q=(1+|x|^2)^{-\gamma}$ with $\gamma>m/2$ (for $m=2$: $\gamma>1$), and $q=\prod_j\operatorname{sech}x_j$. Not covered: the Bargmann–Fock kernel, for
which (H) holds and (L) fails for every $b$.

**Notation.** $\ell\in\mathbb R$ is a level, $f:=F-\ell$. $Z(u)$ is the zero set of $u$. $N(u;A)$ is the number of components of $Z(u)$ contained in $A$; $N^{\ge\delta}(u;A)$ counts those of
diameter $\ge\delta$; $N_S(R;f)=N(f;RS)$. $\nu(\ell):=\lim_{t\to\infty}t^{-m}\mathbb EN(f;(0,t)^m)=\sup_{t>0}t^{-m}\mathbb EN(f;(0,t)^m)$ (exists and is finite: Lemma 8.1); $\nu(0)=\nu$ is the
Nazarov–Sodin constant. A *$d$-cell* ($1\le d\le m$) is a closed cube $\sigma=\{c_\sigma+\sum_{i\in I_\sigma}t_ie_i:|t_i|\le h_\sigma/2\}$, $I_\sigma\subset\{1,\dots,m\}$, $|I_\sigma|=d$, of
side $h_\sigma\in(0,h_0]$; $\operatorname{aff}\sigma=c_\sigma+\operatorname{span}(e_i)_{i\in I_\sigma}\cong\mathbb R^d$; $u_\sigma:=f|_{\operatorname{aff}\sigma}$. Put
$$N^*(\sigma):=\#\{\text{components }\Omega\text{ of }\{u_\sigma\ne0\}:\ \Omega\cap\sigma\text{ contains a critical point of }u_\sigma\}\ (d\ge2),\qquad N^*(\sigma):=\#(Z(u_\sigma)\cap\sigma)\ (d=1).$$
$R_0:=\min(1,\tau/4)$, $h_0:=1/\lceil16\sqrt m/R_0\rceil$ (so $1/h_0\in\mathbb N$ and $\sqrt m\,h_0\le R_0/16$). $\mathbb P$, $\mathbb E$ denote outer probability and outer expectation where
measurability is not checked; only inclusion, countable subadditivity, Markov's inequality and Fatou's lemma for measurable majorants are used for them.

> **Theorem 1 (core estimate: joint tails in cells of every dimension).** Assume (H), (L), $\ell\in\mathbb R$. There are $D_1,C_1\in[1,\infty)$, $c_1>0$, depending only on $m,q,\ell$, such that for
> every $1\le d\le m$, every finite family $\mathcal T$ of $d$-cells with centres pairwise at distance $\ge D_1$, and all integers $\kappa_\sigma\ge1$,
> $$\mathbb P\{N^*(\sigma)\ge\kappa_\sigma\ \ \forall\sigma\in\mathcal T\}\le\prod_{\sigma\in\mathcal T}C_1\exp(-c_1\kappa_\sigma^{p_d}),\qquad p_1=1,\quad p_d=2/d\ (d\ge2).$$

> **Theorem 2 (joint one-box tails; for $m=2$ the statement (OBT) of [CB] §10).** Assume (H), (L), $\ell\in\mathbb R$. For every $L\ge1$ there are $D_{\rm O},C_{\rm O}<\infty$, $c_{\rm O}>0$ such that for every
> finite $\mathcal C\subset\mathbb R^m$ with $|c-c'|\ge D_{\rm O}$ ($c\ne c'$) and all integers $k_c\ge1$,
> $$\mathbb P\{N(F-\ell;\,c+[-\tfrac L2,\tfrac L2]^m)\ge k_c\ \ \forall c\in\mathcal C\}\le\prod_{c\in\mathcal C}C_{\rm O}\exp(-c_{\rm O}k_c^{2/m}).$$

> **Theorem 3 (the upper tail).** Assume (H), (L). Let $S\subset\mathbb R^m$ be bounded, open, convex, $0\in S$, $\ell\in\mathbb R$, $\varepsilon>0$. There are $c>0$, $C,R_*<\infty$ with
> $$\mathbb P\{N_S(R;F-\ell)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^2}\qquad(R\ge R_*).$$
> For $m=2$ this is the natural speed $\operatorname{vol}(RS)$.

> **Theorem 4 (components of diameter $\ge\delta$).** In the setting of Theorem 3, for every $\delta\in(0,1]$ there are $c>0$, $C,R_*<\infty$ with
> $$\mathbb P\{N^{\ge\delta}(F-\ell;RS)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}\le C\exp\big(-cR^{\min(m,\,2m/(m-1))}\big)\qquad(R\ge R_*).$$
> For $m=3$ this is the natural speed $R^3$. ($\nu(\ell)$ counts all components, as in [AU] Theorem AL and [RU] Theorem L.)

> **Corollary 5 (two-sided).** In the setting of Theorem 3, $\mathbb P\{|N_S(R;F-\ell)-\nu(\ell)\operatorname{vol}(RS)|>\varepsilon\operatorname{vol}(RS)\}\le Ce^{-cR^2}$ for $R\ge R_*$. For $m=2$: two-sided
> exponential concentration at the natural speed $R^2$.

> **Proposition 6 (the speed cannot exceed the volume).** Assume (H) and $\hat q(\xi)\ne0$ for all $\xi$ (true under (L$_0$)). For every $\varepsilon>0$ there are $C,R_*$ with
> $\mathbb P\{N_S(R;F-\ell)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}\ge e^{-CR^m}$, $R\ge R_*$. So for $m=2$, under (H) and (L$_0$), $-\log$ of the upper-tail probability is of the exact order $R^2$.

**Theorem 7** (§11): Theorems 1–4 and Corollary 5 hold with (L) replaced by $\int e^{-b|\xi|}|Q|^2|\hat q|^{-2}d\xi<\infty$ for some polynomial $Q\not\equiv0$; so they hold also for $\mathsf R(\partial)F$, $\mathsf R\not\equiv0$ a real polynomial.

**Claim ledger.**

| claim | tag | where |
|---|---|---|
| Examples (E1)–(E3): (H) and (L$_0$) for $(1+\lvert x\rvert^2)^{-\gamma}$, $\gamma>m/2$, and $\prod\operatorname{sech}x_j$ | [proved] | §1 |
| Lemma 3.1: density of $(F,\nabla F)$ at all finite point sets | [proved] | §3 |
| Lemma 4.5, Lemmas 5.1, 5.2: half of the peaks are low; averaging; choice of $k\asymp\kappa^{1/d}$ points | [proved] | §§4, 5 |
| Theorem 1 (joint tails in separated cells of every dimension) | [proved] | §6 |
| Theorem 2 (joint one-box tails; (OBT) for $m=2$) | [proved] | §7 |
| Theorem 3 (upper tail at speed $R^2$, natural for $m=2$; all levels) | [proved] | §§8, 9 |
| Theorem 4 (diameter $\ge\delta$; natural speed $R^3$ for $m=3$) | [proved] | §10 |
| Corollary 5 (two-sided) | [proved], with the verified lower tail of sheet item (11) | §10 |
| Proposition 6 (lower bound $e^{-CR^m}$ for the upper tail) | [proved] | §10 |
| Theorem 7 (algebraic zeros of $\hat q$ allowed) | [proved] | §11 |
| one-box tail $e^{-c\kappa^{2/m}\log\kappa}$ for this class | not obtained | §13 |
| natural speed $R^m$ in Theorem 3 for $m\ge3$; Bargmann–Fock | not claimed, open here | §13 |

**Order of the constants.** $m,q$ (hence $\tau,A,\beta,b$) and $\ell$ are fixed. Then $R_0,h_0,\alpha=\pi/(2b)$; $C_D$ (Lemma 3.1); $B=4(m+1)$; $\theta,c_S$ (Lemma 5.2); $c_3=c_S/(8(m+1))$;
$D_1$; $\kappa_0$; $C_1,c_1$. For Theorem 3: $\varepsilon$, $\eta=\varepsilon/10$; $P,M_1,M_2$; $s$; $M$; $\bar\delta$; $\mu$; $\varrho$; $R_*$. No constant depends on a later one.

## 1. The examples

**(E1)** $q(x)=(1+|x|^2)^{-\gamma}$, $\gamma>m/2$. *(H):* let $0<\tau<1$. On $T_\tau$, $\operatorname{Re}(1+z\cdot z)=1+|x|^2-|y|^2\ge(1-\tau^2)(1+|x|^2)>0$, so $(1+z\cdot z)^{-\gamma}$ (principal branch) is
holomorphic with modulus $\le(1-\tau^2)^{-\gamma}(1+|x|^2)^{-\gamma}\le(2/(1-\tau^2))^\gamma(1+|x|)^{-2\gamma}$, and $\beta=2\gamma>m$. *(L$_0$):* from
$(1+|x|^2)^{-\gamma}=\Gamma(\gamma)^{-1}\int_0^\infty t^{\gamma-1}e^{-t(1+|x|^2)}dt$, Fubini (legitimate as $\int_0^\infty t^{\gamma-1-m/2}e^{-t}dt<\infty$) and the Gaussian integral,
$$\hat q(\xi)=\frac{\pi^{m/2}}{\Gamma(\gamma)}\int_0^\infty t^{\gamma-1-m/2}\exp\Big(-t-\frac{|\xi|^2}{4t}\Big)dt>0 .$$
$\hat q$ is continuous ($q\in L^1$) and positive, so it is bounded below on $\{|\xi|\le1\}$. For $|\xi|\ge1$ keep only $t\in[|\xi|/2,|\xi|/2+1]$: there $t+|\xi|^2/(4t)\le|\xi|+1$ and
$t^{\gamma-1-m/2}\ge c(1+|\xi|)^{-|\gamma-1-m/2|}$. Hence $|\hat q(\xi)|^2\ge c(1+|\xi|)^{-2|\gamma-1-m/2|}e^{-2|\xi|}\ge c_0e^{-3|\xi|}$: (L$_0$) holds with $a=3$, and (L) with $b=4$.

**(E2)** $q=\prod_j\operatorname{sech}x_j$. *(H)* with any $\tau<\pi/2$: [AU] (E2), [RU] (E3). *(L$_0$):* $\hat q(\xi)=\prod_j\pi\operatorname{sech}(\pi\xi_j/2)$, so $|\hat q(\xi)|^2\ge\pi^{2m}e^{-\pi\sum|\xi_j|}\ge e^{-\pi\sqrt m|\xi|}$.

**(E3)** If $q$ satisfies (H), (L) and $B$ is an invertible real matrix, so does $q\circ B$: $|\operatorname{Im}Bz|\le\|B\||\operatorname{Im}z|$ and $\widehat{q\circ B}(\xi)=|\det B|^{-1}\hat q(B^{-\mathsf T}\xi)$.

**Non-example.** $q=ce^{-|x|^2}$: $|\hat q(\xi)|^{-2}=c'e^{|\xi|^2/2}$, so $I_b=\infty$ for all $b$.

## 2. Field inputs

For $F=q*W$ under (H), from [RU] Lemmas 2.1, 2.3, 2.4 (complete proofs there; [AU] Lemmas 0, A1, A2 for $m=2$):
- **(F1)** $|\partial^\alpha q(z)|\le A_\alpha(1+|\operatorname{Re}z|)^{-\beta}$ on $T_{\tau/2}$ for every multi-index $\alpha$. In particular $\partial^\alpha q|_{\mathbb R^m}\in L^1\cap L^2$.
- **(F2)** $F$ has a version (used from now on) that is the restriction to $\mathbb R^m$ of a random holomorphic function $\Psi$ on $T_{\tau/2}$, whose law is invariant under real translations. For each
  $x$ and $\alpha$, $\partial^\alpha F(x)=W((\partial^\alpha q)(x-\cdot))$ a.s. The process $X(z,\varphi)=\operatorname{Re}(e^{i\varphi}\Psi(z))$ is centred Gaussian, $\sup_\varphi X(z,\varphi)=|\Psi(z)|$, and
  $|\operatorname{Cov}(X(z,\varphi),X(w,\psi))|\le K_0(1+|\operatorname{Re}z-\operatorname{Re}w|)^{-\beta}$.
- **(F3)** $(F(x),\nabla F(x))$ is a nondegenerate Gaussian vector whose law does not depend on $x$; $K(x):=\mathbb EF(x)F(0)\to0$ as $|x|\to\infty$.
- **(BTIS)** (Borell–TIS; Adler–Taylor, *Random Fields and Geometry*, Thm 2.1.1) If $X$ is the supremum of a countable centred Gaussian family with $\sup\operatorname{Var}\le\sigma^2$ and $X<\infty$ a.s., then
  $\mathbb E|X|<\infty$ and $\mathbb P\{X>\mathbb EX+u\}\le e^{-u^2/(2\sigma^2)}$, $u>0$.
- **(Sep)** If $D\ge1$, $\mathcal X\subset\mathbb R^m$ has pairwise distances $\ge D$, $x\in\mathcal X$ and $\phi\ge0$ is non-increasing, then
  $\sum_{y\in\mathcal X\setminus x}\phi(|x-y|)\le5^m\sum_{n\ge0}2^{nm}\phi(D2^n)$: the $y$ with $D2^n\le|x-y|<D2^{n+1}$ have disjoint balls $B(y,D/2)\subset B(x,D2^{n+1}+D/2)$, so there are at most $(2^{n+2}+1)^m\le5^m2^{nm}$ of them.

**Lemma 2.1 (regularity) [proved].** Let $\Pi$ be an affine coordinate plane of dimension $d\in\{1,\dots,m\}$ and $u=f|_\Pi$. Almost surely: (i) $u\ne0$ on a given countable set; (ii) there is no
$x\in\Pi$ with $u(x)=0$, $\nabla u(x)=0$; (iii) every critical point of $u$ is nondegenerate ($\det D^2u\ne0$).
*Proof.* (i) is clear from (F3). Let $U\subset\Pi$ be a closed unit cube, $U^+$ its closed $2$-neighbourhood in $\Pi$, and $K\ge1$; it suffices to bound the probability that (ii) or (iii) fails at some
$x_0\in U$ while $\|u\|_{C^3(U^+)}\le K$, since the latter event has probability tending to $1$ as $K\to\infty$. By (F3) the densities of $(u(x),\nabla u(x))\in\mathbb R^{d+1}$ and of $\nabla u(x)\in\mathbb R^d$ are bounded
uniformly in $x$. Let $0<\epsilon\le1$; $C$ depends on $d$ and the field only.
(ii) If (ii) fails at $x_0$, then $|u|+|\nabla u|\le CK\epsilon$ on $B(x_0,\epsilon)$, so $\{x\in U^+:|u(x)|+|\nabla u(x)|\le CK\epsilon\}$ has $d$-volume $\ge c_d\epsilon^d$. Its expected volume is $\le C(K\epsilon)^{d+1}$. By Markov
the probability is $\le CK^{d+1}\epsilon\to0$.
(iii) If $\nabla u(x_0)=0$ and $D^2u(x_0)w=0$, $|w|=1$, then for $x=x_0+rw+z$, $z\perp w$, $|r|\le\epsilon^{1/2}$, $|z|\le\epsilon$, Taylor's formula gives
$|\nabla u(x)|\le|D^2u(x_0)z|+CK|x-x_0|^2\le CK\epsilon$. So $\{x\in U^+:|\nabla u(x)|\le CK\epsilon\}$ has volume $\ge c_d\epsilon^{1/2+(d-1)}$, while its expected volume is $\le C(K\epsilon)^d$. The probability is
$\le CK^d\epsilon^{1/2}\to0$. $\square$

## 3. The density at all finite point sets

Put $\alpha:=\pi/(2b)$ and, for $x\ne y$ in $\mathbb R^m$, $\mathsf L(x,y):=-\log\tanh(\alpha|x-y|)>0$.

**Lemma 3.1 [proved].** Assume (H), (L). There is $C_D\ge1$, depending only on $m,b,I_b$, such that for all $n\ge1$, all distinct $x_1,\dots,x_n\in\mathbb R^m$ and all $I_1,\dots,I_n\subset\{1,\dots,m\}$ the
Gaussian vector $\mathcal X=(F(x_j),(\partial_iF(x_j))_{i\in I_j})_{j\le n}$ is nondegenerate, and its density is bounded everywhere by
$$C_D^{\,n}\exp\Big(2(m+1)\sum_{1\le i<j\le n}\mathsf L(x_i,x_j)\Big).$$

*Proof.* *Step 1 (functions in the Cameron–Martin space).* Let $h$ be holomorphic on $T_b$, real on $\mathbb R^m$, and suppose that for some $b'\in(b/2,b)$ and $x_*\in\mathbb R^m$, $|h(x+iy)|\le C_he^{-|x-x_*|^2/2}$ on $T_{b'}$. Let
$\mathcal N(h)=\sup_{|y|\le b/2}\int|h(x+iy)|dx$. *Claim: there is a real $g\in L^2(\mathbb R^m)$ with $h=q*g$ on $\mathbb R^m$ and $\|g\|_2\le(2\pi)^{-m/2}I_b^{1/2}\mathcal N(h)$.*
Cauchy's estimates on small polydiscs bound $\nabla h$ on $\overline{T_{b/2}}$ by $C(1+|x|)^{-m-1}$. So for fixed $\xi$ and $|y|\le b/2$ the function $J(r)=\int h(x+iry)e^{-i\xi\cdot(x+iry)}dx$, $r\in[0,1]$, may be
differentiated under the integral, and $J'(r)=\int\sum_kiy_k\,\partial_{x_k}\big[h(x+iry)e^{-i\xi\cdot(x+iry)}\big]dx=0$. Hence $|\hat h(\xi)|=|J(1)|\le e^{\xi\cdot y}\mathcal N(h)$, and $y=-\frac b2\xi/|\xi|$ gives
$|\hat h(\xi)|\le e^{-b|\xi|/2}\mathcal N(h)$. By (L), $\hat q\ne0$ a.e. and $\int|\hat h/\hat q|^2d\xi\le\mathcal N(h)^2I_b$. Let $g\in L^2$ have $\hat g=\hat h/\hat q$; Plancherel gives the norm bound, and $g$ is real because
$\hat h(-\xi)=\overline{\hat h(\xi)}$ and $\hat q(-\xi)=\overline{\hat q(\xi)}$. As $q\in L^1\cap L^2$, $q*g$ is continuous, lies in $L^2$ and has transform $\hat q\hat g=\hat h$; so $q*g=h$ on $\mathbb R^m$.

*Step 2 (test functions).* For $\zeta=u+iv$, $|\tanh\zeta|^2=\frac{\sinh^2u+\sin^2v}{\sinh^2u+\cos^2v}$. So $|\tanh\zeta|\le1$ for $|v|\le\frac\pi4$, and $\tanh$ is holomorphic for $|v|<\frac\pi2$ and bounded on
$|v|\le v_0$ for every $v_0<\frac\pi2$. For $i<j$ let $e_{ij}=(x_j-x_i)/|x_j-x_i|$ and
$$\psi_{ij}(z)=\tanh^2\big(\alpha\,(z-x_i)\cdot e_{ij}\big),\qquad\psi_{ij}(x_j)=\tanh^2(\alpha|x_j-x_i|)=e^{-2\mathsf L(x_i,x_j)}.$$
Since $|\operatorname{Im}((z-x_i)\cdot e_{ij})|\le|\operatorname{Im}z|$ and $\alpha b=\frac\pi2$, $\psi_{ij}$ is holomorphic on $T_b$, bounded on $T_{b'}$ for $b'<b$, and $|\psi_{ij}|\le1$ on $\overline{T_{b/2}}$. It is real on $\mathbb R^m$, and
$\psi_{ij}(x_i)=0$, $\nabla\psi_{ij}(x_i)=0$. Put $\Pi_j=\prod_{i<j}\psi_{ij}(x_j)\in(0,1]$ and
$$h_{j,0}(z)=\Pi_j^{-1}e^{-(z-x_j)\cdot(z-x_j)}\prod_{i<j}\psi_{ij}(z),\qquad h_{j,l}(z)=(z-x_j)_l\,h_{j,0}(z)\quad(l\in I_j).$$
As $|e^{-(z-x_j)\cdot(z-x_j)}|=e^{-|x-x_j|^2+|y|^2}$, these functions satisfy the hypotheses of Step 1 and $\mathcal N(h_{j,l})\le C_W\Pi_j^{-1}$ with $C_W=e^{b^2/4}\int(1+|x|+b)e^{-|x|^2}dx$. So $h_{j,l}=q*g_{j,l}$ with
$\|g_{j,l}\|_2\le C_g\Pi_j^{-1}$, $C_g=\max(1,(2\pi)^{-m/2}I_b^{1/2}C_W)$.

*Step 3 (determinants).* Let $\mathcal I=\{(j,l):1\le j\le n,\ l\in\{0\}\cup I_j\}$, ordered lexicographically. Put $v_{j,0}=q(x_j-\cdot)$ and $v_{j,l}=(\partial_lq)(x_j-\cdot)$, which lie in $L^2$ by (F1). By (F2) the entries of
$\mathcal X$ are $W(v_{j,l})$, so $\operatorname{Cov}\mathcal X=\operatorname{Gram}(v)$. For $g\in L^2$: $(q*g)(x_j)=\langle v_{j,0},g\rangle$, $\partial_l(q*g)(x_j)=\langle v_{j,l},g\rangle$ (the difference quotients of
$x\mapsto q(x-\cdot)$ converge in $L^2$ by (F1)). Consider the square matrix $\mathcal M=(\langle v_{i,l'},g_{j,l}\rangle)_{(i,l'),(j,l)\in\mathcal I}$: its entries are the values ($l'=0$) and the derivatives $\partial_{l'}$ ($l'\ge1$) of
$h_{j,l}$ at $x_i$. For $i<j$ they vanish, because $h_{j,l}$ contains the factor $\psi_{ij}$. For $i=j$: $h_{j,0}(x_j)=1$, $h_{j,l}(x_j)=0$ and $\partial_{l'}h_{j,l}(x_j)=\delta_{ll'}$ for $l,l'\in I_j$. So
$\mathcal M$ is lower triangular with unit diagonal and $\det\mathcal M=1$. The Cauchy–Schwarz inequality in the exterior power $\Lambda^{|\mathcal I|}L^2$ and Hadamard's inequality give
$$1=(\det\mathcal M)^2\le\det\operatorname{Gram}(v)\,\det\operatorname{Gram}(g)\le\det\operatorname{Cov}\mathcal X\ \prod_{(j,l)\in\mathcal I}\|g_{j,l}\|_2^2\le\det\operatorname{Cov}\mathcal X\ \prod_{j}(C_g\Pi_j^{-1})^{2(1+|I_j|)}.$$
So $\det\operatorname{Cov}\mathcal X>0$, and the density is at most $(2\pi)^{-|\mathcal I|/2}(\det\operatorname{Cov}\mathcal X)^{-1/2}\le\prod_j(C_g\Pi_j^{-1})^{1+|I_j|}\le\prod_jC_g^{m+1}\Pi_j^{-(m+1)}$, because $C_g\Pi_j^{-1}\ge1$. Finally
$\Pi_j^{-(m+1)}=\exp(2(m+1)\sum_{i<j}\mathsf L(x_i,x_j))$. Take $C_D=C_g^{m+1}$. $\square$

*Remarks.* (i) The bound holds for all configurations of points at once; no separation is needed. (ii) The only property of the field used is that the Cameron–Martin space contains functions holomorphic in a strip of
half-width slightly more than $b/2$ with Gaussian decay; this is where (L) enters. (iii) $\mathsf L(x,y)\le\log(1+\frac1{\alpha|x-y|})$, since $\tanh r\ge1-e^{-r}\ge\frac r{1+r}$; and $\mathsf L(x,y)\le C_\alpha e^{-2\alpha|x-y|}$ for
$|x-y|\ge1$, since $-\log\tanh r=\log\frac{1+e^{-2r}}{1-e^{-2r}}\le\frac{2e^{-2r}}{1-e^{-2r}}$.

## 4. Deterministic lemmas

**Lemma 4.1 (collar) [proved].** Let $d\ge1$, $u\in C^2(\mathbb R^d)$, $\Gamma$ a compact component of $Z(u)$, $\mu,r>0$, and suppose $|\nabla u(x)|>\mu/r$ whenever $d(x,\Gamma)<r$ and $|u(x)|<\mu$. There is a homeomorphism $\Phi$ from
$\Gamma\times(-\mu,\mu)$ onto an open set $A_\Gamma\subset\{x:d(x,\Gamma)<r\}$ with $\Phi(p,0)=p$, $u(\Phi(p,s))=s$. If $\Gamma'\ne\Gamma$ is another compact component satisfying the hypothesis with the same $\mu,r$, then $A_\Gamma\cap A_{\Gamma'}=\varnothing$.
*Proof.* $\nabla u\ne0$ on $\Gamma$; by the implicit function theorem $\Gamma$ is a compact embedded $C^2$ hypersurface, relatively open in $Z(u)$. The field $\mathsf v=\nabla u/|\nabla u|^2$ is $C^1$ where $\nabla u\ne0$. For $p\in\Gamma$ let $x(s)$ be
the maximal solution of $\dot x=\mathsf v(x)$, $x(0)=p$. Then $u(x(s))=s$. As long as $|s|<\mu$ and the solution has stayed in $\{d(\cdot,\Gamma)<r\}$ its speed is $1/|\nabla u|<r/\mu$, so $|x(s)-p|\le r|s|/\mu<r$; hence the
solution stays in a compact part of this set on which $|\nabla u|\ge\mu/r$, and it exists for all $|s|<\mu$. Put $\Phi(p,s)=x(s)$; it is continuous. If $\Phi(p,s)=\Phi(p',s')$ with $p\in\Gamma$, $p'\in\Gamma'$ ($\Gamma'=\Gamma$ allowed), then
$s=u=s'$, and flowing back for time $-s$ gives $p=p'$. So $\Phi$ is injective and the sets $A_\Gamma$ are disjoint. By invariance of domain $\Phi$ is open. $\square$

**Lemma 4.2 (stability) [proved; the standard shell lemma, cf. [KL] 9.1].** Let $u\in C^2(\mathbb R^m)$, $g\in C(\mathbb R^m)$, $\mu>0$. Call a compact component $\Gamma$ of $Z(u)$ *stable* if at every $x$ with $d(x,\Gamma)<1$ we have $|u(x)|>\mu$ or $|\nabla u(x)|>\mu$,
and if $\sup_{d(x,\Gamma)<1}|g(x)|<\mu$. Then for each stable $\Gamma$, $Z(u-g)$ has a component $\Gamma^g\subset\{d(\cdot,\Gamma)<1\}$, and $\Gamma\mapsto\Gamma^g$ is injective.
*Proof.* Lemma 4.1 with $r=1$. Let $\sup_{d(\cdot,\Gamma)<1}|g|<s_0<\mu$ and $\mathcal R=\Phi(\Gamma\times[-s_0,s_0])$, a compact set with topological boundary contained in $\Phi(\Gamma\times\{\pm s_0\})$, where $u-g=\pm s_0-g\ne0$. For
$p\in\Gamma$, $s\mapsto(u-g)(\Phi(p,s))$ is negative at $-s_0$ and positive at $s_0$, so $u-g$ has a zero in the interior of $\mathcal R$. The component of $Z(u-g)$ through it does not meet $\partial\mathcal R$, so it lies in
$\mathcal R\subset A_\Gamma$. The $A_\Gamma$ are disjoint. $\square$

**Lemma 4.3 (peaks) [proved].** Let $d\ge2$, $u\in C^\infty(\mathbb R^d)$ with $\nabla u\ne0$ on $Z(u)$, and $Q\subset\mathbb R^d$ compact and convex. (It is applied only to restrictions of the real-analytic function $f$.) The number of components of $Z(u)$ contained in $Q$ is at most
$N^*(u;Q):=\#\{\Omega:\Omega$ a component of $\{u\ne0\}$, $\Omega\cap Q$ contains a critical point of $u\}$.
*Proof.* Let $\Gamma\subset Q$ be a component of $Z(u)$: a compact connected $C^\infty$ hypersurface. By the Jordan–Brouwer theorem (Guillemin–Pollack, *Differential Topology*, Ch. 2 §5; Lima, Amer. Math. Monthly 95 (1988), 39–42) $\mathbb R^d\setminus\Gamma$ has
exactly two components, $D_\Gamma$ bounded and $E_\Gamma$ unbounded, and $\partial D_\Gamma=\partial E_\Gamma=\Gamma$. A point outside $\operatorname{conv}\Gamma$ lies in an open half-space disjoint from $\Gamma$, hence in $E_\Gamma$; so
$D_\Gamma\subset\operatorname{conv}\Gamma\subset Q$. By compactness Lemma 4.1 applies to $\Gamma$ for some $\mu,r>0$. The sets $A^\pm=\Phi(\Gamma\times(0,\pm\mu))$ are connected, disjoint from $\Gamma$, $u\ne0$ on them, $A_\Gamma\setminus\Gamma=A^+\cup A^-$, and
both $D_\Gamma$ and $E_\Gamma$ meet $A_\Gamma\setminus\Gamma$. So one of $A^\pm$, call it $A^{\rm in}$, lies in $D_\Gamma$, and the other in $E_\Gamma$. Let $\Omega_\Gamma$ be the component of $\{u\ne0\}$ containing $A^{\rm in}$. It is connected and disjoint from $\Gamma$, so
$\Omega_\Gamma\subset D_\Gamma\subset Q$, and $\Gamma\subset\overline{\Omega_\Gamma}$. As $u=0$ on $\partial\Omega_\Gamma$ and $\overline{\Omega_\Gamma}$ is compact, $|u|$ attains its maximum over $\overline{\Omega_\Gamma}$ at a point of $\Omega_\Gamma$, a critical point of $u$ in $Q$. So $\Omega_\Gamma$ is
counted by $N^*(u;Q)$. *Injectivity:* suppose $\Omega_\Gamma=\Omega_{\Gamma'}$, $\Gamma\ne\Gamma'$. Then $\Gamma'\subset\overline{\Omega_\Gamma}\subset D_\Gamma\cup\Gamma$, so $\Gamma'\subset D_\Gamma$, and likewise $\Gamma\subset D_{\Gamma'}$. But $E_\Gamma\cup\Gamma$ is connected, unbounded and
disjoint from $\Gamma'$, so it lies in $E_{\Gamma'}$; thus $\Gamma\subset E_{\Gamma'}$, a contradiction. $\square$

**Lemma 4.4 (smallest face) [proved].** Let $\mathcal Q$ be a finite family of closed cubes of the lattice $h\mathbb Z^m$ ($h>0$), with disjoint interiors. Let $f\ne0$ at all vertices of these cubes. Let $\mathcal F$ be a set of components of $Z(f)$, each contained in
$\bigcup\mathcal Q$ and in no $\operatorname{int}Q$, $Q\in\mathcal Q$. Then $\#\mathcal F\le\sum_\tau N^\circ(\tau)$, where $\tau$ runs over the faces of dimension $1,\dots,m-1$ of the cubes in $\mathcal Q$ and $N^\circ(\tau)$ is the number of components of
$Z(f|_{\operatorname{aff}\tau})$ contained in $\operatorname{relint}\tau$.
*Proof.* Let $\Gamma\in\mathcal F$. The interiors are disjoint open sets and $\Gamma$ is connected, so $\Gamma$ meets some $\partial Q$. Among the faces of the cubes of $\mathcal Q$ which $\Gamma$ meets choose $\tau$ of smallest dimension; $1\le\dim\tau\le m-1$, and
$\Gamma$ does not meet the relative boundary of $\tau$, a union of faces of smaller dimension. Let $p\in\Gamma\cap\tau$ and let $\Lambda$ be the component of $Z(f)\cap\operatorname{aff}\tau$ through $p$. It is a connected subset of $Z(f)$ meeting $\Gamma$, so
$\Lambda\subset\Gamma$. If $\Lambda\not\subset\operatorname{relint}\tau$, then $\Lambda$ would meet the relative boundary of $\tau$, which is impossible. So $\Lambda$ is counted by $N^\circ(\tau)$, and $\Gamma\mapsto(\tau,\Lambda)$ is injective because $\Lambda\subset\Gamma$ and distinct $\Gamma$ are
disjoint. $\square$

For a $d$-cell $\sigma$ let $\sigma_+$ be the closed cube in $\operatorname{aff}\sigma$ with the same centre and axes and side $2h_0$, $\mathcal U(\sigma)=\{z\in\mathbb C^m:\operatorname{dist}(z,\sigma_+)\le R_0\}$ and $M_\sigma=\max_{\mathcal U(\sigma)}|\Psi-\ell|$. Note $|\operatorname{Im}z|\le R_0\le\tau/4$
and $|\operatorname{Re}z-c_\sigma|\le R_0+\sqrt mh_0\le2$ on $\mathcal U(\sigma)$, so $\mathcal U(\sigma)$ is a compact subset of $T_{\tau/2}$. For $x\in\sigma_+$ and a unit vector $\mathsf w\in\mathbb R^m$ the disc $\{x+\zeta\mathsf w:|\zeta|\le R_0\}$ lies in $\mathcal U(\sigma)$, so by Cauchy
$$\Big|\frac{d^j}{dr^j}F(x+r\mathsf w)\Big|_{r=0}\Big|\le j!\,M_\sigma R_0^{-j}\ (j\ge1),\qquad\text{in particular }|\mathsf w^{\mathsf T}D^2F(x)\mathsf w|\le2M_\sigma/R_0^2 .\tag{4.1}$$

**Lemma 4.5 (half of the peaks are low) [proved].** Let $2\le d\le m$, $\sigma$ a $d$-cell, $\rho_0:=R_0/16$ (so $\operatorname{diam}\sigma\le\rho_0$). Let $Y\subset\sigma$ be a finite set of critical points of $u_\sigma$ with $u_\sigma\ne0$, lying in pairwise different components of $\{u_\sigma\ne0\}$. Let
$M_*\ge M_\sigma$ and $G(y)=\log(M_*/|u_\sigma(y)|)\ge0$. Then for all $x\in Y$ and $0<\rho\le\rho_0$ with $n:=\#(Y\cap\bar B(x,\rho))\ge2$, at least half of the points $y\in Y\cap\bar B(x,\rho)$ satisfy
$$G(y)\ge\tfrac1{20}\,n^{1/d}\log(R_0/\rho).\tag{H$_d$}$$
*Proof.* Balls are taken in $\operatorname{aff}\sigma\cong\mathbb R^d$; write $u=u_\sigma$.
(a) *Let $D\ge1$ be an integer. At most $(5D)^d$ points of $Y\cap\bar B(x,\rho)$ have $|u|>4M_*(\rho/R_0)^{D+1}$.* Let $P$ be the Taylor polynomial of $u$ at $x$ of degree $\le D$. For $y\in\operatorname{aff}\sigma$, $|y-x|\le\rho$, (4.1) along the line through $x$ and $y$
gives $|u(y)-P(y)|\le\sum_{j>D}M_*(\rho/R_0)^j\le\tau':=2M_*(\rho/R_0)^{D+1}$ (the Taylor series of the holomorphic function $\zeta\mapsto\Psi(x+\zeta\mathsf w)$ converges to it for $|\zeta|<R_0$, and $\rho/R_0\le\frac1{16}$). Fix a sign
$\varsigma=\pm1$ and let $y_1,\dots,y_N$ be the points of $Y\cap\bar B(x,\rho)$ with $\varsigma u>2\tau'$. Then $\varsigma P(y_i)>\tau'$; choose $\epsilon>0$ with $\varsigma P(y_i)\ge\tau'+\epsilon$ for all $i$, and let
$X=\{y\in\mathbb R^d:\varsigma P(y)-\tau'-\epsilon\ge0,\ \rho^2-|y-x|^2\ge0\}$. On $X$, $\varsigma u\ge\varsigma P-\tau'\ge\epsilon>0$; so each component of $X$ lies in one component of $\{u\ne0\}$, and $y_1,\dots,y_N$ lie in different components of $X$. By Milnor's theorem (Proc. Amer. Math.
Soc. 15 (1964), 275–280, Theorem 3: a set in $\mathbb R^d$ defined by polynomial inequalities $f_1\ge0,\dots,f_p\ge0$ of total degree $\mathsf d=\sum\deg f_i$ has sum of Betti numbers $\le\frac12(2+\mathsf d)(1+\mathsf d)^{d-1}$) $N\le\frac12(4+D)(3+D)^{d-1}$. Adding both signs, the number is
$\le(4+D)^d\le(5D)^d$.
(b) *If $n\ge2$, all $y\in Y\cap\bar B(x,\rho)$ satisfy $|u(y)|\le4M_*(\rho/R_0)^2$.* Take $y'\ne y$ in $Y\cap\bar B(x,\rho)$. The segment $[y,y']\subset\sigma$ is connected and joins different components of $\{u\ne0\}$, so it contains a zero $z$ of $u$, $|z-y|\le2\rho$. As
$\nabla u(y)=0$, Taylor's formula and (4.1) give $|u(y)|=|u(y)-u(z)|\le\frac12\cdot2M_*R_0^{-2}(2\rho)^2$.
(c) Let $n\ge2$ and $D=\lfloor\frac15(n/2)^{1/d}\rfloor$. *Case $D\ge1$:* $(5D)^d\le n/2$, so by (a) at least $n/2$ of the points have $|u(y)|\le4M_*(\rho/R_0)^{D+1}$, i.e. $G(y)\ge(D+1)\log(R_0/\rho)-\log4\ge\frac12(D+1)\log(R_0/\rho)$, because
$(D+1)\log(R_0/\rho)\ge\log16=2\log4$; and $D+1\ge\frac15(n/2)^{1/d}\ge\frac1{10}n^{1/d}$. *Case $D=0$:* $n<2\cdot5^d$, so $n^{1/d}<10$, and by (b) every point has $G(y)\ge2\log(R_0/\rho)-\log4\ge\log(R_0/\rho)\ge\frac1{10}n^{1/d}\log(R_0/\rho)$. $\square$

## 5. Averaging, and the choice of $k$ points

**Lemma 5.1 (averaging) [proved].** Let $d\ge2$, $R_0>0$, $\rho_0=R_0/16$. Let $Y\subset\mathbb R^d$ be finite, $\kappa=|Y|\ge2$, $\operatorname{diam}Y\le\rho_0$, and let $G:Y\to[0,\infty)$ have the property: for $x\in Y$, $0<\rho\le\rho_0$ with $n(x,\rho):=\#(Y\cap\bar B(x,\rho))\ge2$, at least half of
the $y\in Y\cap\bar B(x,\rho)$ satisfy $G(y)\ge c_H\,n(x,\rho)^{1/d}\log(R_0/\rho)$. Then, with averages over $Y$ and over ordered pairs of distinct points of $Y$, and a constant $C_A$ depending only on $d$ and $c_H$,
$$\operatorname{avg}G\ge C_A^{-1}\kappa^{1/d},\qquad\operatorname{avg}_{x\ne y}\log\frac{\rho_0}{|x-y|}\le C_A\,\kappa^{-1/d}\operatorname{avg}G.\tag{5.1}$$
*Proof.* For $t=0,1,2,\dots$ let $\rho_t=2^{-t}\rho_0$, $\lambda_t=\log(R_0/\rho_t)=\log16+t\log2$, $n_t(x)=n(x,\rho_t)$, $\eta_t(x)=\frac{n_t(x)-1}{\kappa-1}\in[0,1]$, $g(t)=\operatorname{avg}_x\eta_t(x)$. Then $\eta_0\equiv1$, and $\eta_t(x)$, $g(t)$ are non-increasing in $t$.

*Step 1.* *For $y\in Y$ and $\rho>0$: $\sum_{x\in Y\cap\bar B(y,\rho)}n(x,\rho)^{-1}\le C_d:=\lceil2\sqrt d\rceil^d$.* Cover $\bar B(y,\rho)$ by $C_d$ closed cubes of diameter $\le\rho$. If $x\in Y$ lies in such a cube $\mathsf q$, then $\mathsf q\subset\bar B(x,\rho)$ and $n(x,\rho)\ge\#(Y\cap\mathsf q)$; so
the $x\in Y\cap\mathsf q$ contribute at most $1$. Now fix $t$. If $n_t(x)\ge2$, the hypothesis and $G\ge0$ give $\sum_{y\in Y\cap\bar B(x,\rho_t)}G(y)\ge\frac{n_t(x)}2c_Hn_t(x)^{1/d}\lambda_t$. Divide by $n_t(x)$, sum over these $x$ and exchange the sums:
$$\sum_{x:\,n_t(x)\ge2}n_t(x)^{1/d}\le\frac2{c_H\lambda_t}\sum_{y\in Y}G(y)\sum_{x\in Y\cap\bar B(y,\rho_t)}\frac1{n_t(x)}\le\frac{2C_d}{c_H\lambda_t}\sum_{y\in Y}G(y).$$
Since $\eta_t(x)=0$ if $n_t(x)=1$ and $((\kappa-1)\eta_t(x))^{1/d}\le n_t(x)^{1/d}$ otherwise, we get, for every $t\ge0$,
$$\operatorname{avg}_x\eta_t(x)^{1/d}\le w_t:=\frac{\mathsf s}{\lambda_t},\qquad\mathsf s:=\frac{2C_d}{c_H}(\kappa-1)^{-1/d}\operatorname{avg}G.\tag{5.2}$$
At $t=0$ this says $\mathsf s\ge\lambda_0=\log16>1$, which is the first part of (5.1) (as $\kappa-1\ge\kappa/2$).

*Step 2.* *$\max_x\eta_{t+1}(x)\le g(t)^{1/2}$.* Let $n'=n_{t+1}(x)$. Every $y\in Y\cap\bar B(x,\rho_{t+1})$ has $\bar B(y,\rho_t)\supset\bar B(x,\rho_{t+1})$, so $n_t(y)\ge n'$. Hence $g(t)\ge\frac{n'}\kappa\cdot\frac{n'-1}{\kappa-1}\ge\big(\frac{n'-1}{\kappa-1}\big)^2$, because $n'\le\kappa$. Consequently, with
$\vartheta:=\frac{d-1}{2d}\in[\frac14,\frac12)$,
$$g(t+1)=\operatorname{avg}\big[\eta_{t+1}^{1-1/d}\,\eta_{t+1}^{1/d}\big]\le g(t)^{\frac12(1-\frac1d)}\,w_{t+1}=w_{t+1}\,g(t)^\vartheta.\tag{5.3}$$

*Step 3.* Let $p=\frac1{1-\vartheta}=\frac{2d}{d+1}$; $p>1$ because $d\ge2$. We have $w_0\ge1$, $w_t\downarrow0$, and $w_t\le2w_{t+1}$ since $\lambda_{t+1}\le2\lambda_t$. Let $T=\min\{t:w_t\le1\}$; then $w_T\ge\frac12$. *Claim: $g(t)\le C_pw_t^p$ for $t\ge T$, $C_p:=2^{p^2}$.* For $t=T$:
$g(T)\le1\le2^pw_T^p\le C_pw_T^p$. If the claim holds for $t$, then by (5.3) $g(t+1)\le w_{t+1}C_p^\vartheta w_t^{p\vartheta}\le C_p^\vartheta2^{p\vartheta}w_{t+1}^{1+p\vartheta}$; here $1+p\vartheta=p$, and $C_p^\vartheta2^{p\vartheta}\le C_p$ because $C_p^{1-\vartheta}=2^p\ge2^{p\vartheta}$.
If $T\ge1$ then $\lambda_{T-1}<\mathsf s$, so $T\le1+\mathsf s/\log2$. Also $\lambda_T\ge\mathsf s$. As $g\le1$,
$$\sum_{t\ge0}g(t)\le T+C_p\mathsf s^p\sum_{t\ge T}\lambda_t^{-p}\le T+C_p\mathsf s^p\Big(\lambda_T^{-p}+\frac1{\log2}\int_{\lambda_T}^\infty\lambda^{-p}d\lambda\Big)\le T+C_p\Big(1+\frac{\mathsf s}{(p-1)\log2}\Big)\le C\,\mathsf s,$$
with $C=C(d)$, using $\mathsf s>1$.

*Step 4.* For $x\ne y$ in $Y$, $\#\{t\ge0:|x-y|\le\rho_t\}=\lfloor\log_2(\rho_0/|x-y|)\rfloor+1\ge\log_2(\rho_0/|x-y|)$, and $\operatorname{avg}_{x\ne y}\mathbf 1[|x-y|\le\rho_t]=\frac1{\kappa(\kappa-1)}\sum_x(n_t(x)-1)=g(t)$. So the second average in (5.1) is $\le\log2\sum_tg(t)\le C\mathsf s$. $\square$

*Remark.* For $d=1$ the exponent is $p=1$ and the argument fails; segments are treated separately in §6 (they do not need it).

**Lemma 5.2 (choice of $k$ points) [proved].** In the situation of Lemma 5.1, let $B\ge1$, $\alpha>0$, $\mathsf L(x,y)=-\log\tanh(\alpha|x-y|)$. There are $c_S>0$, depending only on $d,c_H$, and $\theta\in(0,1]$, depending only on $d,c_H,B,\alpha,R_0$, such that for $k:=\lceil\theta\kappa^{1/d}\rceil$ some $S\subset Y$ with $|S|=k$ satisfies
$$\sum_{x\in S}G(x)-B\sum_{\{x,y\}\subset S}\mathsf L(x,y)\ \ge\ c_S\,k\,\kappa^{1/d}.$$
*Proof.* $1\le k\le\kappa$. For $0<|x-y|\le\rho_0$, Remark (iii) of §3 gives $\mathsf L(x,y)\le\log\frac{1+\alpha|x-y|}{\alpha|x-y|}\le\log\frac{\rho_0}{|x-y|}+\log\big(1+\frac1{\alpha\rho_0}\big)$. By (5.1), and since $1\le C_A\kappa^{-1/d}\operatorname{avg}G$, $\operatorname{avg}_{x\ne y}\mathsf L\le C_L\kappa^{-1/d}\operatorname{avg}G$ with
$C_L=C_A(1+\log(1+\frac1{\alpha\rho_0}))$. Let $S$ be a uniformly random $k$-subset of $Y$. The expectation of the left side is
$k\operatorname{avg}G-B\frac{k(k-1)}2\operatorname{avg}_{x\ne y}\mathsf L\ge k\operatorname{avg}G\,\big(1-\frac B2(k-1)C_L\kappa^{-1/d}\big)\ge k\operatorname{avg}G\,(1-\tfrac12BC_L\theta)$, because $k-1<\theta\kappa^{1/d}$. With $\theta=\min(1,1/(BC_L))$ this is $\ge\frac k2\operatorname{avg}G\ge\frac1{2C_A}k\kappa^{1/d}$; take $c_S=1/(2C_A)$. $\square$

## 6. Kac–Rice as an inequality; proof of Theorem 1

**Lemma 6.1 [proved].** Let $2\le d\le m$, $\mathcal T$ a finite family of $d$-cells, $k_\sigma\ge1$ integers, $n=\sum_{\mathcal T}k_\sigma$, $M_{*,\sigma}>0$. Points of $\mathcal V:=\prod_\sigma(\operatorname{relint}\sigma_+)^{k_\sigma}\subset\mathbb R^{dn}$ are written $\mathbf x=(x_{\sigma,i})$. Let
$O\subset\mathcal V\times\mathbb R^n$ be open and such that $(\mathbf x,\mathbf v)\in O$ implies that the $n$ points $x_{\sigma,i}$ are distinct; $O_{\mathbf x}=\{\mathbf v:(\mathbf x,\mathbf v)\in O\}$. Let $\mathcal E$ be the event that $M_\sigma\le M_{*,\sigma}$ for all $\sigma$ and there is
$\mathbf x\in\mathcal V$ such that every $x_{\sigma,i}$ is a nondegenerate critical point of $u_\sigma$ and $(\mathbf x,(u_\sigma(x_{\sigma,i})))\in O$. Then
$$\mathbb P(\mathcal E)\le\prod_\sigma\Big(\frac{2M_{*,\sigma}}{R_0^2}\Big)^{dk_\sigma}C_D^{\,n}\int_{\mathcal V}\operatorname{vol}_n(O_{\mathbf x})\exp\Big(2(m+1)\sum\mathsf L\Big)d\mathbf x,$$
where the sum in the exponent is over all unordered pairs of the $n$ points of $\mathbf x$.
*Proof.* Let $\mathsf f(\mathbf x)=(\nabla u_\sigma(x_{\sigma,i}))\in\mathbb R^{dn}$ and $\mathsf V(\mathbf x)=(u_\sigma(x_{\sigma,i}))\in\mathbb R^n$ ($\nabla$ in $\operatorname{aff}\sigma$). $D\mathsf f(\mathbf x)$ is block diagonal, $\det D\mathsf f=\prod\det D^2u_\sigma(x_{\sigma,i})$. For $\epsilon>0$ put
$$\mathcal Z_\epsilon=\frac1{|B_\epsilon|}\int_{\mathcal V}\mathbf 1[|\mathsf f(\mathbf x)|<\epsilon]\,\mathbf 1[(\mathbf x,\mathsf V(\mathbf x))\in O]\,|\det D\mathsf f(\mathbf x)|\,d\mathbf x,\qquad B_\epsilon=\{\mathbf u\in\mathbb R^{dn}:|\mathbf u|<\epsilon\}.$$
On $\mathcal E$, let $\mathbf x^0$ be as in the definition. By the inverse function theorem and the openness of $O$ there is a neighbourhood $\mathcal V'$ of $\mathbf x^0$ which $\mathsf f$ maps diffeomorphically onto a neighbourhood of $0$ and on which $(\mathbf x,\mathsf V(\mathbf x))\in O$. The change
of variables $\mathbf u=\mathsf f(\mathbf x)$ gives $\mathcal Z_\epsilon\ge1$ for all small $\epsilon$. By (4.1), on $\{M_\sigma\le M_{*,\sigma}\ \forall\sigma\}$ the eigenvalues of the symmetric matrices $D^2u_\sigma(x_{\sigma,i})$ are at most $2M_{*,\sigma}/R_0^2$ in modulus. So by Fatou's lemma ($\epsilon=1/j$) and
Fubini
$$\mathbb P(\mathcal E)\le\mathbb E\liminf_\epsilon\mathbf 1[M_\sigma\le M_{*,\sigma}\,\forall\sigma]\,\mathcal Z_\epsilon\le\prod_\sigma\Big(\frac{2M_{*,\sigma}}{R_0^2}\Big)^{dk_\sigma}\liminf_\epsilon\int_{\mathcal V}\frac{\mathbb P\{|\mathsf f(\mathbf x)|<\epsilon,\ (\mathbf x,\mathsf V(\mathbf x))\in O\}}{|B_\epsilon|}d\mathbf x .$$
For fixed $\mathbf x$ with $O_{\mathbf x}\ne\varnothing$ the points are distinct, and $(\mathsf V(\mathbf x),\mathsf f(\mathbf x))$ is the vector of Lemma 3.1 with $I_{(\sigma,i)}=I_\sigma$, shifted by a constant ($-\ell$ in the values). So the probability is at most
$|B_\epsilon|\operatorname{vol}_n(O_{\mathbf x})C_D^n\exp(2(m+1)\sum\mathsf L)$. $\square$

**Lemma 6.2 (joint suprema) [proved].** There are $\sigma_*<\infty$, $\bar m<\infty$, depending only on $m,q$, such that for every finite family $\mathcal T$ of cells of one dimension with centres pairwise at distance $\ge1$ and all numbers $a_\sigma\ge\max(4\bar m,2|\ell|)$:
$\mathbb P\{M_\sigma>a_\sigma\ \forall\sigma\in\mathcal T\}\le\prod_{\mathcal T}\exp(-a_\sigma^2/(32\sigma_*^2))$.
*Proof.* Let $M^0_\sigma=\max_{\mathcal U(\sigma)}|\Psi|\ge M_\sigma-|\ell|$ and $\bar m=\max\mathbb EM^0_\sigma$, the maximum over the finitely many direction sets $I_\sigma$; by translation invariance $\mathbb EM^0_\sigma$ depends on $I_\sigma$ only, and it is finite by (BTIS). Put
$a'_\sigma=a_\sigma-|\ell|\ge a_\sigma/2\ge2\bar m$, $|a'|=(\sum a_\sigma'^2)^{1/2}$, $\Upsilon=\sum_\sigma\frac{a'_\sigma}{|a'|}M^0_\sigma$. $\Upsilon$ is the supremum of the countable centred Gaussian family $\sum_\sigma\frac{a'_\sigma}{|a'|}X(z_\sigma,\varphi_\sigma)$, $z_\sigma$ in a countable dense
subset of $\mathcal U(\sigma)$, $\varphi_\sigma\in\mathbb Q$. Since $|\operatorname{Re}z_\sigma-c_\sigma|\le2$, (F2) and Schur's test bound the variances by $\sigma_*^2:=K_0\sup\sum_{\sigma'\in\mathcal T}(1+(|c_\sigma-c_{\sigma'}|-4)_+)^{-\beta}$, the supremum over all $1$-separated families, which is finite by (Sep)
because $\beta>m$. $\mathbb E\Upsilon\le\bar m\sum a'_\sigma/|a'|\le|a'|/2$, and $\Upsilon>|a'|$ on the event in question. (BTIS): the probability is $\le\exp(-|a'|^2/(8\sigma_*^2))\le\prod\exp(-a_\sigma^2/(32\sigma_*^2))$. $\square$

**Proof of Theorem 1 for $2\le d\le m$.** We prove the bound for each $d\in\{1,\dots,m\}$ separately; at the end take the largest $D_1,C_1$ and the smallest $c_1$ over $d$. Fix $d\ge2$. Let $B=4(m+1)$, let $\theta,c_S$ be the constants of Lemma 5.2 for $c_H=\frac1{20}$, this $B$, $\alpha=\pi/(2b)$ and $R_0$, and $c_3=c_S/(8(m+1))$.
For cells $\sigma\ne\sigma'$ with $|c_\sigma-c_{\sigma'}|\ge2$ and $x\in\sigma_+$, $y\in\sigma'_+$ we have $|x-y|\ge|c_\sigma-c_{\sigma'}|-2\sqrt mh_0\ge\frac12|c_\sigma-c_{\sigma'}|$. So by (Sep) and Remark (iii) of §3
$$\varepsilon(D):=\sup\Big\{\sum_{\sigma'\in\mathcal T\setminus\sigma}\ \sup_{x\in\sigma_+,\,y\in\sigma'_+}\mathsf L(x,y):\ \mathcal T\ D\text{-separated},\ \sigma\in\mathcal T\Big\}\le5^m\sum_{j\ge0}2^{jm}C_\alpha e^{-\alpha D2^j}\longrightarrow0\quad(D\to\infty).\tag{6.1}$$
Choose $D_1\ge2$ with $2(m+1)\varepsilon(D_1)\le c_S/8$. Let $\mathcal T$ be $D_1$-separated.

*Step 0.* Let $\kappa_0\ge2$ be an integer to be chosen, depending on the constants so far. It suffices to prove $\mathbb P\{N^*(\sigma)\ge\kappa_\sigma\ \forall\sigma\in\mathcal T\}\le\prod2e^{-c_1\kappa_\sigma^{2/d}}$ when all $\kappa_\sigma\ge\kappa_0$: in general drop the cells with $\kappa_\sigma<\kappa_0$ and take
$C_1\ge2e^{c_1\kappa_0^{2/d}}$. Put $k_\sigma=\lceil\theta\kappa_\sigma^{1/d}\rceil$, $M_{*,\sigma}=\exp(c_3\kappa_\sigma^{1/d})$, $\mathsf Y_\sigma=c_Sk_\sigma\kappa_\sigma^{1/d}$.

*Step 1 (bounded suprema).* *For $\mathcal T'\subset\mathcal T$: $\ \mathbb P\{N^*(\sigma)\ge\kappa_\sigma,\ M_\sigma\le M_{*,\sigma}\ \forall\sigma\in\mathcal T'\}\le\prod_{\mathcal T'}e^{-\mathsf Y_\sigma/8}$.*
Off a null set (Lemma 2.1(iii) for the finitely many planes $\operatorname{aff}\sigma$) all critical points of all $u_\sigma$ are nondegenerate. On the event choose for each $\sigma\in\mathcal T'$ a set $Y_\sigma\subset\sigma$ of $\kappa_\sigma$ critical points of $u_\sigma$ with $u_\sigma\ne0$ in pairwise different
components of $\{u_\sigma\ne0\}$. By Lemma 4.5 (with $M_*=M_{*,\sigma}$) and Lemma 5.2 there is $S_\sigma=\{x_{\sigma,1},\dots,x_{\sigma,k_\sigma}\}\subset Y_\sigma$ with $\sum_i\log\frac{M_{*,\sigma}}{|u_\sigma(x_{\sigma,i})|}-B\sum_{i<i'}\mathsf L(x_{\sigma,i},x_{\sigma,i'})\ge\mathsf Y_\sigma$. Hence the event lies, up to a null
set, in the event $\mathcal E$ of Lemma 6.1 for $\mathcal T'$ and
$$O=\Big\{(\mathbf x,\mathbf v):x_{\sigma,i}\text{ distinct},\ 0<|v_{\sigma,i}|<2M_{*,\sigma},\ \sum_i\log\frac{2M_{*,\sigma}}{|v_{\sigma,i}|}>\mathsf Y_\sigma+B\sum_{i<i'}\mathsf L(x_{\sigma,i},x_{\sigma,i'})\ \ \forall\sigma\in\mathcal T'\Big\},$$
which is open. For $T,Y'>0$, $\operatorname{vol}\{v\in(-T,T)^k:\sum\log(T/|v_i|)>Y'\}\le e^{-Y'/2}\int_{(-T,T)^k}\prod(T/|v_i|)^{1/2}dv=(4T)^ke^{-Y'/2}$. So
$$\operatorname{vol}(O_{\mathbf x})\le\prod_\sigma(8M_{*,\sigma})^{k_\sigma}\exp\Big(-\frac{\mathsf Y_\sigma}2-2(m+1)\sum_{i<i'}\mathsf L(x_{\sigma,i},x_{\sigma,i'})\Big),$$
and the last sum cancels the contribution of the pairs inside $\sigma$ in Lemma 6.1. The pairs in different cells contribute at most
$$2(m+1)\sum_{\{\sigma,\sigma'\}}k_\sigma k_{\sigma'}\sup_{\sigma_+\times\sigma'_+}\mathsf L\le(m+1)\sum_{\{\sigma,\sigma'\}}(k_\sigma^2+k_{\sigma'}^2)\sup_{\sigma_+\times\sigma'_+}\mathsf L\le(m+1)\varepsilon(D_1)\sum_\sigma k_\sigma^2\le\sum_\sigma\tfrac18\mathsf Y_\sigma,$$
because $k_\sigma\le\theta\kappa_\sigma^{1/d}+1\le2\kappa_\sigma^{1/d}$, so $(m+1)\varepsilon(D_1)k_\sigma^2\le2(m+1)\varepsilon(D_1)k_\sigma\kappa_\sigma^{1/d}\le\frac{c_S}8k_\sigma\kappa_\sigma^{1/d}$. The volume of $\mathcal V$ is $\prod(2h_0)^{dk_\sigma}$. Altogether, with a constant $C_4\ge1$ (depending on $m,q$),
$$\mathbb P(\mathcal E)\le\prod_{\sigma\in\mathcal T'}\big(C_4M_{*,\sigma}^{d+1}\big)^{k_\sigma}e^{-\frac12\mathsf Y_\sigma+\frac18\mathsf Y_\sigma}\le\prod_{\sigma\in\mathcal T'}e^{-\mathsf Y_\sigma/8}.$$
Indeed $M_{*,\sigma}^{(d+1)k_\sigma}\le\exp((m+1)c_3k_\sigma\kappa_\sigma^{1/d})=e^{\mathsf Y_\sigma/8}$, and $C_4^{k_\sigma}\le e^{\mathsf Y_\sigma/8}$ if $c_S\kappa_0^{1/d}\ge8\log C_4$.

*Step 2 (large suprema).* Let $\kappa_0$ be so large that for $\kappa\ge\kappa_0$: $e^{c_3\kappa^{1/d}}\ge\max(4\bar m,2|\ell|)$ and $e^{2c_3\kappa^{1/d}}\ge32\sigma_*^2\kappa^{2/d}$. By Lemma 6.2, $\mathbb P\{M_\sigma>M_{*,\sigma}\ \forall\sigma\in\mathcal T''\}\le\prod_{\mathcal T''}e^{-\kappa_\sigma^{2/d}}$ for $\mathcal T''\subset\mathcal T$.

*Step 3.* $\{N^*(\sigma)\ge\kappa_\sigma\ \forall\sigma\}$ is contained in the union over partitions $\mathcal T=\mathcal T'\sqcup\mathcal T''$ of the intersections of the events of Steps 1 and 2. With $\mathbb P(E'\cap E'')\le\mathbb P(E')^{1/2}\mathbb P(E'')^{1/2}$ and $\mathsf Y_\sigma\ge c_S\theta\kappa_\sigma^{2/d}$,
$$\mathbb P\{N^*(\sigma)\ge\kappa_\sigma\ \forall\sigma\in\mathcal T\}\le\sum_{\mathcal T'\sqcup\mathcal T''}\prod_{\mathcal T'}e^{-\mathsf Y_\sigma/16}\prod_{\mathcal T''}e^{-\kappa_\sigma^{2/d}/2}=\prod_{\mathcal T}\big(e^{-\mathsf Y_\sigma/16}+e^{-\kappa_\sigma^{2/d}/2}\big)\le\prod_{\mathcal T}2e^{-c_1\kappa_\sigma^{2/d}},$$
$c_1=\min(\frac12,\frac{c_S\theta}{16})$. $\square$

**Proof of Theorem 1 for $d=1$.** Let $\sigma$ be a segment of length $\le h_0$ with midpoint $c_\sigma$ and direction $e$, containing at least $\kappa$ distinct zeros $c_\sigma+\zeta_ie$, $|\zeta_i|\le h_0/2$, $i\le\kappa$, of $f$. The function $\phi(\zeta)=\Psi(c_\sigma+\zeta e)-\ell$ is
holomorphic near $\{|\zeta|\le R_0\}$ and bounded there by $M_\sigma$. Dividing by the Blaschke product $\prod_i\frac{R_0(\zeta-\zeta_i)}{R_0^2-\zeta_i\zeta}$, which has modulus $1$ on $|\zeta|=R_0$, the maximum principle gives
$|f(c_\sigma)|=|\phi(0)|\le M_\sigma\prod|\zeta_i|/R_0\le M_\sigma32^{-\kappa}$. For $d=1$ take $D_1=2$; $\varepsilon(2)<\infty$ by (6.1). Let $\mathcal T$ be $D_1$-separated. For $\mathcal T'\subset\mathcal T$,
$$\mathbb P\{N^*(\sigma)\ge\kappa_\sigma,\ M_\sigma\le2^{\kappa_\sigma}\ \forall\sigma\in\mathcal T'\}\le\mathbb P\{|F(c_\sigma)-\ell|\le16^{-\kappa_\sigma}\ \forall\sigma\in\mathcal T'\}\le\prod_{\mathcal T'}2C_De^{(m+1)\varepsilon(D_1)}16^{-\kappa_\sigma}$$
by Lemma 3.1 (all $I_j=\varnothing$) and (6.1). By Lemma 6.2, $\mathbb P\{M_\sigma>2^{\kappa_\sigma}\ \forall\sigma\in\mathcal T''\}\le\prod_{\mathcal T''}\exp(-4^{\kappa_\sigma}/(32\sigma_*^2))$ if all $\kappa_\sigma\ge\kappa_0$. Here
$\kappa_0$ is chosen such that $2^\kappa\ge\max(4\bar m,2|\ell|)$, $4^\kappa\ge32\sigma_*^2\kappa$ and $2C_De^{(m+1)\varepsilon(2)}16^{-\kappa}\le e^{-\kappa}$ for all $\kappa\ge\kappa_0$; so both products are $\le\prod e^{-\kappa_\sigma}$. Combine as in Step 3, and remove $\kappa_\sigma\ge\kappa_0$
as in Step 0: $c_1=\frac12$, $C_1=2e^{\kappa_0/2}$. $\square$

## 7. Proof of Theorem 2 (joint one-box tails; (OBT) for $m=2$)

Let $L\ge1$, $\mathsf n=\lceil L/h_0\rceil$, $\Lambda(c,L)=c+[-\frac L2,\frac L2]^m$. The cube $c+[-\frac{\mathsf nh_0}2,\frac{\mathsf nh_0}2]^m\supset\Lambda(c,L)$ is tiled by $\mathsf n^m$ $m$-cells $\sigma_{c,i}$ of side $h_0$ with centres at distance $\le\frac{\sqrt m}2(L+1)$ from $c$.
By Lemma 2.1(ii) a.s. $\nabla f\ne0$ on $Z(f)$, so Lemma 4.3 ($d=m$, $u=f$, $Q=\Lambda(c,L)$) gives a.s.
$$N(f;\Lambda(c,L))\le N^*(f;\Lambda(c,L))\le\sum_iN^*(\sigma_{c,i}),$$
since a component of $\{f\ne0\}$ with a critical point in $\Lambda(c,L)$ has a critical point in one of the cells. If $N(f;\Lambda(c,L))\ge k_c$, some $i$ has $N^*(\sigma_{c,i})\ge\lceil k_c/\mathsf n^m\rceil$. Let $D_{\rm O}=D_1+\sqrt m(L+1)$; for $D_{\rm O}$-separated
$\mathcal C$ and any choice $c\mapsto i(c)$ the centres of the cells $\sigma_{c,i(c)}$ are $\ge D_1$ apart. A union bound over the $\mathsf n^{m|\mathcal C|}$ choices and Theorem 1 ($d=m$) give the bound $\prod_c\mathsf n^mC_1\exp(-c_1\mathsf n^{-2}k_c^{2/m})$. $\square$

*Remark 7.1 (a second proof of Theorem 3 for $m=2$, $\ell=0$).* For $m=2$ this is (OBT) of [CB] §10 for the field $F$, in the form used there. In the proof of [AU] Theorem AU (§7 there) the grid term (Proposition E$^\tau$), the truncated counts (step (a)) and the four events for bad tiles (step (c)) have probabilities
$\le e^{-c|J^+|}$; the only slower event is the truncation tail (step (b)). Replace there Proposition J$^\tau$ and [CB] Lemma H by Theorem 2 ($L=s+4$, classes modulo $\lceil D_{\rm O}/s\rceil$) and [CB] Lemma H$'$, as in [CB] Theorem 10.2: its probability becomes $\le Pe^{-c|J^+|}$ too. This gives Theorem 3 for $m=2$, $\ell=0$. For
$m\ge3$ the cited proof is not sufficient (§12, item 6). Section 9 gives a self-contained proof for all $m\ge2$ and all levels, which does not use this remark.

## 8. Four tools for the bulk

**Lemma 8.1 (density of components) [proved].** For $t>0$ let $\mathsf n(t)=\mathbb EN(f;(0,t)^m)$. Then $\mathsf n(t)\le C(1+t)^m$, $\nu(\ell):=\lim_{t\to\infty}t^{-m}\mathsf n(t)$ exists, and $\mathsf n(t)\le\nu(\ell)t^m$ for every $t>0$. For $\ell=0$, $\nu(0)$ is the Nazarov–Sodin constant.
*Proof.* $N(f;U)$ is a random variable for bounded open $U$ ([KL] 9.2(d), with Lemma 2.1(ii)). Cover $[0,t]^m$ by at most $C(1+t)^m$ $m$-cells of side $h_0$; Lemma 4.3 and Theorem 1 (one cell, summed over $\kappa$) give the first claim. If $0<t'\le t$, $(0,t)^m$ contains
$\lfloor t/t'\rfloor^m$ disjoint translates of $(0,t')^m$, and components contained in disjoint sets are different; so by stationarity $\mathsf n(t)\ge\lfloor t/t'\rfloor^m\mathsf n(t')$, hence $\liminf_{t\to\infty}t^{-m}\mathsf n(t)\ge t'^{-m}\mathsf n(t')$ for every $t'$. For $\ell=0$ use
Nazarov–Sodin (arXiv:1507.02017, Theorem 1; hypotheses checked in [RU] Lemma 2.10): $t^{-m}N(F;(-\frac t2,\frac t2)^m)\to\nu$ in $L^1$. $\square$

**Lemma 8.2 (weak law) [proved].** Let $U\subset\mathbb R^m$ be bounded and open, $s\in\mathbb N$, $M<\infty$, $Z_j=\min(N(f;sj+U),M)$, $j\in\mathbb Z^m$. For finite $J\subset\mathbb Z^m$ and $\eta>0$, $\mathbb P\{\sum_JZ_j>(\mathbb EZ_0+\eta)|J|\}\le\omega(|J|)$ with $\omega(n)\to0$ as $n\to\infty$.
*Proof.* $Z_0$ is bounded and measurable with respect to $(F(x))_{x\in\mathbb Q^m}$. Given $\epsilon>0$ there are $x_1,\dots,x_r$ and a bounded continuous $\varphi$ with $\mathbb E|Z_0-\varphi(F(x_1),\dots,F(x_r))|^2\le\epsilon$; by stationarity the same holds for $Z_j$ and the points $x_i+sj$. As
$K(x)\to0$, the Gaussian vector $(F(x_i),F(x_i+sj))_{i\le r}$ converges in law to two independent copies of $(F(x_i))_{i\le r}$ as $|j|\to\infty$. Hence $\varsigma(j):=\operatorname{Cov}(Z_0,Z_j)\to0$. By stationarity,
$\operatorname{Var}(|J|^{-1}\sum_JZ_j)\le|J|^{-1}M^2\#\{|i|\le r'\}+\sup_{|i|>r'}|\varsigma(i)|$ for every $r'$; use Chebyshev's inequality. $\square$

**Lemma 8.3 (summing joint tails) [proved; cf. [CB] Lemma H, [AU] Lemma H$_\gamma$].** Let $a\in(0,1]$, $C\ge1$, $c>0$, $\eta>0$, $P\in\mathbb N$. There is $M_1=M_1(a,C,c,\eta,P)\in\mathbb N$ with the following property. Let $J=J_1\sqcup\dots\sqcup J_P$ be finite, $|J|\ge P/\eta$, and let $(S_j)_{j\in J}$ be
$\mathbb Z_{\ge0}$-valued with $\mathbb P\{S_j\ge\kappa_j\ \forall j\in J'\}\le\prod_{J'}Ce^{-c\kappa_j^a}$ for every $J'$ contained in one class and all integers $\kappa_j\ge1$. Then
$$\mathbb P\Big\{\sum_{j\in J}(S_j-M_1)_+\ge\eta|J|\Big\}\le P\exp\Big(-\frac c8\Big(\frac{\eta|J|}P\Big)^a\Big),$$
and the same holds with any larger integer in place of $M_1$ (the event becomes smaller).
*Proof.* Put $x=\eta|J|/P\ge1$, $Y_j=(S_j-M_1)_+$, $\vartheta=\frac c4x^{a-1}$. If $\sum_JY_j\ge\eta|J|$, then $\sum_{J_b}Y_j\ge x$ for some $b$, hence $\sum_{J_b}\min(Y_j,x)\ge x$. For integers $y\ge0$, $e^{\vartheta\min(y,x)}=1+\sum_{i\ge1}\omega_i\mathbf 1[y\ge i]$ with
$0\le\omega_i=e^{\vartheta\min(i,x)}-e^{\vartheta\min(i-1,x)}\le\vartheta e^{\vartheta\min(i,x)}$, and $\vartheta\min(i,x)=\frac c4x^{a-1}\min(i,x)\le\frac c4\min(i,x)^a\le\frac c4i^a$ because $a\le1$. Expand the product over $J_b$ and use the hypothesis ($Y_j\ge i\ge1$ means $S_j\ge M_1+i$) and $(M_1+i)^a\ge\frac12(M_1^a+i^a)$:
$$\mathbb E\prod_{j\in J_b}e^{\vartheta\min(Y_j,x)}\le\Big(1+\sum_{i\ge1}\omega_iCe^{-c(M_1+i)^a}\Big)^{|J_b|}\le(1+\vartheta\mathsf A)^{|J|},\qquad\mathsf A=Ce^{-\frac c2M_1^a}\sum_{i\ge1}e^{-\frac c4i^a}.$$
Choose $M_1$ with $\mathsf A\le\eta/(2P)$. The right side is $\le e^{\vartheta\eta|J|/(2P)}=e^{\vartheta x/2}$, and Markov's inequality gives $\mathbb P\{\sum_{J_b}\min(Y_j,x)\ge x\}\le e^{-\vartheta x/2}=e^{-\frac c8x^a}$. Sum over $b$. $\square$

**Lemma 8.4 (Gaussian isoperimetry for $F$) [cited].** Let $\mathcal B=\{q*g:g\in L^2(\mathbb R^m),\|g\|_2\le1\}$ and let $\mathcal A\subset C^2(\mathbb R^m)$ be measurable for the law of $F$ (completed) with $\mathbb P\{F\in\mathcal A\}\ge\frac12$. Then $\mathbb P\{F\notin\mathcal A+r\mathcal B\}\le e^{-r^2/2}$, $r\ge0$.
*Source.* The law $\gamma$ of $F$ on the separable Fréchet space $C^2(\mathbb R^m)$ is a centred Radon Gaussian measure. Its Cameron–Martin space consists of the functions $h(x)=\mathbb E[\xi F(x)]$, $\xi$ in the $L^2$-closure of the linear functionals of $F$; as $\xi=W(g)$ for some
$g\in L^2$ with $\|g\|_2=\|\xi\|_{L^2}$, $h=q*g$, and its closed unit ball lies in $\mathcal B$. The Gaussian isoperimetric inequality (C. Borell, Invent. Math. 30 (1975), Theorem 3.1; V. Sudakov, B. Tsirelson 1974; Bogachev, *Gaussian Measures*, Theorem 4.3.3) gives
$\gamma_*(\mathcal A+r\mathcal B)\ge\Phi_{\mathcal N}(r)\ge1-e^{-r^2/2}$ ($\Phi_{\mathcal N}$ the normal distribution function). $\square$

## 9. Proof of Theorem 3

*Constants.* $\eta:=\varepsilon/10$. $P:=2^m\lceil D_1/h_0\rceil^m$. $M_1$: from Lemma 8.3 with $(\frac2m,C_1,c_1,\eta h_0^m,P)$. $M_2$: the maximum over $1\le d\le m-1$ of the numbers from Lemma 8.3 with $(p_d,C_1,c_1,1,P)$. (Here $p_d\in(0,1]$: $p_1=p_2=1$, $p_d=2/d$.) $s\in\mathbb N$ with
$$\text{(s1)}\ \ 3^m(M_2+1)h_0^{-(m-1)}s^{m-1}\le\eta s^m,\qquad\text{(s2)}\ \ \nu(\ell)(s+2)^m\le(\nu(\ell)+\eta)s^m .$$
$M:=(s/h_0)^mM_1$. The remaining constants $\bar\delta,\mu,\varrho$ are chosen in Step 4, and $R_*$ last.

*Step 1 (tiles and cells).* For $j\in\mathbb Z^m$ let $Q_j=sj+[0,s]^m$, and $J=J_R=\{j:Q_j\cap RS\ne\varnothing\}$. Let $r_S>0$ with $\bar B(0,r_S)\subset S$. As $S$ is convex, $RS+\bar B(0,\sqrt ms)\subset RS+\frac{\sqrt ms}{r_SR}RS=(1+\frac{\sqrt ms}{r_SR})RS$; so
$$\operatorname{vol}(RS)\le s^m|J|\le\Big(1+\frac{\sqrt ms}{r_SR}\Big)^m\operatorname{vol}(RS).\tag{9.1}$$
For $1\le d\le m$ let $\mathcal S_d$ be the set of $d$-cells of side $h_0$ with vertices in $h_0\mathbb Z^m$ that are contained in a $d$-face of some $Q_j$, $j\in J$. As $s/h_0\in\mathbb N$, every $d$-face of a tile is the union of the $(s/h_0)^d$ cells of $\mathcal S_d$ it contains. A cube has $\binom md2^{m-d}$ $d$-faces, and a
$d$-cell lies in at most $2^{m-d}$ tiles; so
$$2^{-m}|J|\le|\mathcal S_d|\le\tbinom md2^{m-d}(s/h_0)^d|J|,\qquad|\mathcal S_m|=(s/h_0)^m|J|,\qquad\sum_{d=1}^{m-1}|\mathcal S_d|\le3^m(s/h_0)^{m-1}|J|.\tag{9.2}$$
$\mathcal S_d$ splits into at most $P$ classes, according to the direction set of the cell and the residue modulo $\lceil D_1/h_0\rceil$ of ($1/h_0$ times) its lowest vertex; two centres in one class differ by a nonzero vector of $h_0\lceil D_1/h_0\rceil\mathbb Z^m$, so they are $\ge D_1$ apart. By Theorem 1
the variables $N^*(\sigma)$, $\sigma\in\mathcal S_d$, satisfy the hypothesis of Lemma 8.3 with $a=p_d$, $C_1$, $c_1$.

*Step 2 (deterministic decomposition).* By Lemma 2.1, almost surely $f\ne0$ on $h_0\mathbb Z^m$ and, for each of the countably many coordinate planes $\Pi$ through points of $h_0\mathbb Z^m$, $\nabla(f|_\Pi)\ne0$ on $Z(f|_\Pi)$. *Then*
$$N_S(R;f)\le\sum_{j\in J}\min\big(N(f;\operatorname{int}Q_j),M\big)+\sum_{\sigma\in\mathcal S_m}(N^*(\sigma)-M_1)_++\sum_{d=1}^{m-1}\sum_{\sigma\in\mathcal S_d}N^*(\sigma).\tag{9.3}$$
The components of $Z(f)$ contained in $RS\subset\bigcup_JQ_j$ either lie in some $\operatorname{int}Q_j$, $j\in J$, or satisfy the hypothesis of Lemma 4.4 for $\mathcal Q=\{Q_j\}_{j\in J}$; the number of the latter is at most $\sum_\tau N^\circ(\tau)$, $\tau$ over the faces of dimension $1,\dots,m-1$ of the tiles
$Q_j$, $j\in J$. If $\dim\tau=d\ge2$, then by Lemma 4.3 in $\operatorname{aff}\tau$, $N^\circ(\tau)\le N^*(f|_{\operatorname{aff}\tau};\tau)\le\sum_{\sigma\in\mathcal S_d,\sigma\subset\tau}N^*(\sigma)$; if $d=1$ this is trivial. Each $\sigma\in\mathcal S_d$ lies in exactly one such $\tau$. This gives the last sum. Next, by Lemma 4.3,
$N(f;\operatorname{int}Q_j)\le N^*(f;Q_j)\le\sum_{\sigma\in\mathcal S_m,\sigma\subset Q_j}N^*(\sigma)$, a sum of $(s/h_0)^m=M/M_1$ terms. So
$N(f;\operatorname{int}Q_j)\le\min(N(f;\operatorname{int}Q_j),M)+(N^*(f;Q_j)-M)_+$ and $(N^*(f;Q_j)-M)_+\le\sum_{\sigma\subset Q_j}(N^*(\sigma)-M_1)_+$.

*Step 3 (cells: the only slow term).* Let $R$ be so large that $|J|\ge2^mP$ and $(s/h_0)^m|J|\ge P/(\eta h_0^m)$. By Lemma 8.3, applied to $\mathcal S_m$ with $\eta h_0^m$ in place of $\eta$, and to each $\mathcal S_d$, $d<m$, with $\eta=1$:
$$\mathbb P\Big\{\sum_{\mathcal S_m}(N^*(\sigma)-M_1)_+\ge\eta s^m|J|\Big\}\le P\exp\Big(-\frac{c_1}8\Big(\frac{\eta s^m|J|}P\Big)^{2/m}\Big),\qquad
\mathbb P\Big\{\sum_{\mathcal S_d}(N^*(\sigma)-M_2)_+\ge|\mathcal S_d|\Big\}\le P\exp\Big(-\frac{c_1}8\Big(\frac{|\mathcal S_d|}P\Big)^{p_d}\Big).$$
Off the second events, by (9.2) and (s1), $\sum_{d<m}\sum_{\mathcal S_d}N^*(\sigma)\le(M_2+1)\sum_{d<m}|\mathcal S_d|\le\eta s^m|J|$.

*Step 4 (truncated counts at volume speed).* *Claim: there are $c>0$, $R_1$ with*
$$\mathbb P\Big\{\sum_{j\in J}\min(N(f;\operatorname{int}Q_j),M)>(\nu(\ell)+3\eta)s^m|J|\Big\}\le e^{-c|J|}\qquad(R\ge R_1).\tag{9.4}$$
Let $Q_j^{+1}=sj+(-1,s+1)^m$, $Q_j^{+2}=sj+[-2,s+2]^m$, $\bar\delta=\min(1,\frac{\eta s^m}{2M})$. By Lemma 2.1(ii) and compactness there is $\mu\in(0,1]$ such that with probability $\ge1-\bar\delta/4$ there is no $x\in Q_0^{+2}$ with $|f(x)|\le2\mu$ and $|\nabla f(x)|\le2\mu$. Let $\mathcal A=\mathcal A_R$ be the set of
$u\in C^2(\mathbb R^m)$ such that
- (A1) $\sum_{j\in J}\min(N(u-\ell;Q_j^{+1}),M)\le(\nu(\ell)+2\eta)s^m|J|$;
- (A2) for at most $\bar\delta|J|$ of the $j\in J$ there is $x\in Q_j^{+2}$ with $|u(x)-\ell|\le2\mu$ and $|\nabla u(x)|\le2\mu$.

By Lemma 8.1 and (s2), $\mathbb E\min(N(f;Q_j^{+1}),M)\le\nu(\ell)(s+2)^m\le(\nu(\ell)+\eta)s^m$. So by Lemma 8.2, $\mathbb P\{F\text{ violates (A1)}\}\le\frac14$ for $R\ge R_1$. By Markov's inequality and stationarity $\mathbb P\{F\text{ violates (A2)}\}\le\frac14$. Hence $\mathbb P\{F\in\mathcal A\}\ge\frac12$.
$\mathcal A$ is measurable for the completed law of $F$: by compactness the set of $u$ for which a point $x\in Q_j^{+2}$ as in (A2) exists is closed in $C^2(\mathbb R^m)$, and by [KL] 9.2(c) and Lemma 2.1(ii) the set $\{u:N(u-\ell;Q_j^{+1})\ge i\}$ differs from an open set by a null set.
*A bound for Cameron–Martin functions.* There is $A_H=A_H(m,q,s)$ with
$$\sum_{j\in\mathbb Z^m}\ \sup_{Q_j^{+2}}(|h|+|\nabla h|)^2\le A_H\|g\|_2^2\qquad(h=q*g,\ g\in L^2).\tag{9.5}$$
For $x\in Q_j^{+2}$ and $y\in\mathbb R^m$, $1+|sj-y|\le(1+\sqrt m(s+2))(1+|x-y|)$, so by (F1) $|q(x-y)|+|\nabla q(x-y)|\le A'_s(1+|sj-y|)^{-\beta}$. By the Cauchy–Schwarz inequality
$\sup_{Q_j^{+2}}(|h|+|\nabla h|)^2\le A_s'^2\int(1+|sj-y|)^{-\beta}dy\int(1+|sj-y|)^{-\beta}g(y)^2dy$; sum over $j$, using $\beta>m$ twice.
Let $\varrho\in(0,1]$ with $A_H\varrho^2\mu^{-2}\le\frac{\eta s^m}{2M}$. By Lemma 8.4, off an event of probability $\le e^{-\varrho^2|J|/2}$ we have $F=u+h$ with $u\in\mathcal A$, $h=q*g$, $\|g\|_2\le\varrho|J|^{1/2}$. Call $j\in J$ *bad* if $\sup_{Q_j^{+2}}(|h|+|\nabla h|)\ge\mu$ or if $j$ is one of the exceptional indices in (A2). By
(9.5) there are at most $A_H\varrho^2\mu^{-2}|J|+\bar\delta|J|\le\frac{\eta s^m}M|J|$ bad indices. Let $j$ be not bad. If $x\in Q_j^{+2}$ had $|f(x)|\le\mu$ and $|\nabla f(x)|\le\mu$, then $|u(x)-\ell|\le2\mu$, $|\nabla u(x)|\le2\mu$, a contradiction. A component $\Gamma$ of $Z(f)$ contained in $\operatorname{int}Q_j$ has
$\{d(\cdot,\Gamma)<1\}\subset Q_j^{+1}$, so it is stable for $(f,g)=(f,h)$ in the sense of Lemma 4.2, and that lemma gives $N(f;\operatorname{int}Q_j)\le N(f-h;Q_j^{+1})=N(u-\ell;Q_j^{+1})$. Bounding the terms with bad $j$ by $M$ and using (A1),
$$\sum_J\min(N(f;\operatorname{int}Q_j),M)\le(\nu(\ell)+2\eta)s^m|J|+M\cdot\frac{\eta s^m}M|J|=(\nu(\ell)+3\eta)s^m|J| .$$

*Step 5 (conclusion).* Off the events of Steps 3 and 4, (9.3) gives $N_S(R;f)\le(\nu(\ell)+3\eta)s^m|J|+\eta s^m|J|+\eta s^m|J|=(\nu(\ell)+5\eta)s^m|J|$, which by (9.1) is $\le(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)$ for $R\ge R_*$, since $5\eta<\varepsilon$. As $p_d\ge\frac2m$ for all $d\le m$, and $|J|$, $|\mathcal S_d|\ge2^{-m}|J|$ with
$|J|\ge s^{-m}\operatorname{vol}(S)R^m$, the sum of the exceptional probabilities is $\le C\exp(-c|J|^{2/m})\le C\exp(-c'R^2)$. $\square$

**Remark 9.1 (which term is slow).** Every exceptional event has probability $\le Ce^{-cR^m}$ except the cell sums over $\mathcal S_d$, $d\ge3$, with exponent $R^{2m/d}$; the slowest is $d=m$. For $m=2$ all terms are at the speed of the volume.

**Remark 9.2 (convexity of $S$).** Convexity was used only for (9.1). The theorem holds for nonempty bounded open $S$ with $\operatorname{vol}(\partial S)=0$, with the same proof ($s^m|J_R|/\operatorname{vol}(RS)\to1$).

## 10. Theorem 4, Corollary 5, Proposition 6

**Proof of Theorem 4.** For $m=2$, $\ell=0$ this repeats [AU] Theorem AL (which needs no lower bound (L)). Let $\eta=\varepsilon/10$, $n_1\in\mathbb N$ and $h_1=h_0/n_1$ with $\sqrt mh_1<\delta$, $P'=2^m\lceil D_1/h_1\rceil^m$. For $1\le d\le m-1$ let $\mathcal S_d'$ be the set of all $d$-cells of side $h_1$ with vertices in $h_1\mathbb Z^m$ contained in
$\bigcup_JQ_j$. A tile contains $\mathsf n':=\sum_{d=1}^{m-1}\binom md(s/h_1)^d(s/h_1+1)^{m-d}\le3^m(s/h_1)^m$ of them, and each lies in at most $2^m$ tiles; so $2^{-m}|J|\le|\mathcal S'_d|$ and $\sum_{d<m}|\mathcal S'_d|\le3^m(s/h_1)^m|J|$. Put $\eta''=6^{-m}h_1^m\eta$, let $M_1'$ be the maximum over $1\le d\le m-1$ of the
numbers from Lemma 8.3 with $(p_d,C_1,c_1,\eta'',P')$ (independent of $s$), choose $s$ by (s1), (s2), and put $M=\mathsf n'M_1'$.
*Decomposition.* Let $\Gamma\subset\operatorname{int}Q_j$ be a component of $Z(f)$ with $\operatorname{diam}\Gamma\ge\delta$. It is not contained in the interior of a cube of side $h_1$. Lemma 4.4, applied to the $h_1$-cubes that make up $Q_j$, and Lemma 4.3 give a.s. $N^{\ge\delta}(f;\operatorname{int}Q_j)\le S_j:=\sum_{d<m}\sum_{\sigma\in\mathcal S'_d,\sigma\subset Q_j}N^*(\sigma)$. Hence
$N^{\ge\delta}(f;\operatorname{int}Q_j)\le\min(N(f;\operatorname{int}Q_j),M)+(S_j-M)_+$ (use $N^{\ge\delta}\le N$ if $N\le M$, and $N^{\ge\delta}\le S_j$ otherwise), and $\sum_J(S_j-M)_+\le2^m\sum_{d<m}\sum_{\mathcal S'_d}(N^*(\sigma)-M_1')_+$. The components that meet the tile boundaries are bounded as in (9.3).
*Probabilities.* Let $R$ be so large that $2^{-m}|J|\ge P'/\eta''$. By Theorem 1 and Lemma 8.3, off events of probability $\le P'\exp(-\frac{c_1}8(\eta''|\mathcal S'_d|/P')^{p_d})$ we have $2^m\sum_{d<m}\sum_{\mathcal S'_d}(N^*(\sigma)-M_1')_+\le2^m\eta''3^m(s/h_1)^m|J|=\eta s^m|J|$. The other terms are as in §9 (Step 3 for $d<m$, Step 4). Since $p_d\ge\min(1,\frac2{m-1})$ for $1\le d\le m-1$,
the exceptional probabilities add up to at most $C\exp(-c|J|^{\min(1,2/(m-1))})$. $\square$

**Proof of Corollary 5.** Theorem 3 and the lower tail of sheet item (11) (`targets/rm-lower-tail/`, verified): $\mathbb P\{N_S(R;F-\ell)<(\nu(\ell)-\varepsilon)\operatorname{vol}(RS)\}\le2e^{-c\operatorname{vol}(RS)}$ for all large $R$, with the same $\nu(\ell)$, for every $q$ satisfying (W1$_m$) $q\in C^3$, $\partial^\alpha q\in L^2$ ($|\alpha|\le3$),
(W2$_m$) $|q|\le A(1+|x|)^{-\beta}$, $\beta>m$, (W3) $q\not\equiv0$; these follow from (H) and (F1). $\square$

**Proof of Proposition 6.** $\nu(\ell)$ exists and is finite: under (L) by Lemma 8.1, and under (H) alone by sheet item (11), whose hypotheses follow from (H) and (F1). Let $\Lambda_0=\nu(\ell)+2\varepsilon$, $\omega>0$ with $(\omega/2\pi)^m\ge4\Lambda_0$, $w(x)=\sum_{i=1}^m\cos(\omega x_i)-(m-\frac12)$, $\mathsf P=[-\frac\pi\omega,\frac\pi\omega]^m$, $\mathsf P'=\frac12\mathsf P$. Then $w(0)=\frac12$, and on $\partial\mathsf P'$ some $\cos(\omega x_i)=0$, so $w\le(m-1)-(m-\frac12)=-\frac12$. Hence *if
$\tilde w$ is continuous and $|\tilde w-w|<\frac12$ on $\mathsf P'$, then $Z(\tilde w)$ has a component contained in $\operatorname{int}\mathsf P'$*: $\tilde w(0)>0$ and $\tilde w<0$ on $\partial\mathsf P'$, so $Z(\tilde w)\cap\operatorname{int}\mathsf P'\ne\varnothing$ and $Z(\tilde w)\cap\partial\mathsf P'=\varnothing$. The same holds for the translates of $\mathsf P'$ by $\frac{2\pi}\omega\mathbb Z^m$.
*The shift.* As $q$ is real and $q*e^{i\xi\cdot x}=\hat q(\xi)e^{i\xi\cdot x}$, $w=q*g_\infty$ with the bounded function $g_\infty=\sum_i\operatorname{Re}(\hat q(\omega e_i)^{-1}e^{i\omega x_i})-(m-\frac12)/\hat q(0)$. Let $C_0$ with $S\subset B(0,C_0/2)$, $T\ge1$, $g_R=T\mathbf 1_{B(0,C_0R)}g_\infty$, $h_R=q*g_R$. For $x\in RS$,
$|h_R(x)/T-w(x)|\le\|g_\infty\|_\infty\int_{|y|\ge C_0R/2}|q(y)|dy\to0$ as $R\to\infty$, and $\|g_R\|_2^2\le C_TR^m$. Let $T$ be so large that $\mathbb P\{\sup_{\mathsf P}|F|+|\ell|\ge T/4\}\le\frac14$. For $R$ large, $RS$ contains at least $2\Lambda_0\operatorname{vol}(RS)$ of the cubes $\frac{2\pi}\omega k+\mathsf P$; by Markov's inequality and stationarity,
with probability $\ge\frac12$ at least half of them satisfy $\sup|F|+|\ell|<T/4$, and then $(F+h_R-\ell)/T$ differs from $w$ by less than $\frac12$ on them. So $\mathbb P\{N_S(R;F+h_R-\ell)\ge\Lambda_0\operatorname{vol}(RS)\}\ge\frac12$. *Cameron–Martin:* under the measure with density
$e^{-W(g_R)-\|g_R\|_2^2/2}$ the field $F+h_R$ has the law of $F$. Hence, with the event $\{W(g_R)\le2\|g_R\|_2\}$, of probability $\ge\frac34$,
$$\mathbb P\{N_S(R;F-\ell)\ge\Lambda_0\operatorname{vol}(RS)\}\ge\tfrac14e^{-2\|g_R\|_2-\|g_R\|_2^2/2}\ge e^{-CR^m}\qquad(R\ge R_*).\ \square$$

## 11. A wider lower bound: spectral densities with algebraic zeros

> **Theorem 7.** Theorems 1–4 and Corollary 5 remain true if (L) is replaced by the weaker hypothesis
> **(L$_Q$)** there are $b<\infty$ and a polynomial $Q\not\equiv0$ on $\mathbb R^m$ (complex coefficients) with $\int_{\mathbb R^m}e^{-b|\xi|}|Q(\xi)|^2|\hat q(\xi)|^{-2}d\xi<\infty$.

*Example.* If $q_0$ satisfies (H) and (L) and $\mathsf R\not\equiv0$ is a real polynomial, then $q=\mathsf R(\partial)q_0$ satisfies (H) (with $\tau/2$, by (F1)) and (L$_Q$) with $Q(\xi)=\mathsf R(i\xi)$, since $\hat q=Q\hat q_0$. So the results hold for $\mathsf R(\partial)F$, for instance for
$\partial_1F$ and $\Delta F$ with $F=(1+|x|^2)^{-\gamma}*W$, $\gamma>m/2$; there $\hat q$ vanishes on a hyperplane or at $0$ and (L) can fail.

*Proof.* Only Lemma 3.1 used (L). We prove it again with the constant $2(m+1)$ in the exponent replaced by some $E=E(m,Q)$; then §§6–10 apply with $B=2E$, $c_3=c_S/(8(m+1))$ and $D_1$ chosen by $E\,\varepsilon(D_1)\le c_S/8$. (In §6 the constant $2(m+1)$ occurs only as the
exponent of Lemma 3.1 and as $B/2$; for $d=1$ the factor $e^{(m+1)\varepsilon(D_1)}$ becomes $e^{E\varepsilon(D_1)/2}$. The factor $m+1$ in $c_3$ comes from $d+1\le m+1$ and stays.)

*Reduction.* Let $Q^*$ have the complex conjugate coefficients and $Q_1(\xi)=Q(\xi)Q^*(-\xi)$. For real $\xi$, $\overline{Q_1(\xi)}=Q^*(\xi)Q(-\xi)=Q_1(-\xi)$, so $Q_1(\xi)=\mathsf R(i\xi)$ with a real polynomial $\mathsf R\not\equiv0$. As $|Q_1(\xi)|^2\le C(1+|\xi|)^{2\deg Q}|Q(\xi)|^2$, (L$_Q$) holds for
$Q_1$ and any larger $b$. So let $Q(\xi)=\mathsf R(i\xi)$, $\mathsf g=\deg\mathsf R$. Again $\hat q\ne0$ a.e.

*Step 1′.* If $h$ is as in Step 1 of Lemma 3.1, then $\mathsf R(\partial)h=q*g$ with a real $g$, $\|g\|_2\le C\mathcal N(h)$: the transform of $\mathsf R(\partial)h$ is $Q\hat h$, $|\hat h(\xi)|\le e^{-b|\xi|/2}\mathcal N(h)$, and $\hat g:=Q\hat h/\hat q$ has $\|\hat g\|_2^2\le\mathcal N(h)^2\int e^{-b|\xi|}|Q|^2|\hat q|^{-2}$.

*Step 2′.* The functionals $P\mapsto\mathsf R(\partial)P(0)$ and $P\mapsto\partial_l\mathsf R(\partial)P(0)$, $1\le l\le m$, on the real polynomials of degree $\le\mathsf g+1$ are linearly independent: a relation would give $(c_0+\sum c_l\eta_l)\mathsf R(\eta)\equiv0$. So there are polynomials $P_0,\dots,P_m$ of degree
$\le\mathsf g+1$, depending on $\mathsf R$ only, with $\mathsf R(\partial)P_l(0)=\delta_{l0}$ and $\partial_{l'}\mathsf R(\partial)P_l(0)=\delta_{ll'}$ ($1\le l'\le m$). With $\alpha=\pi/(2b)$ and $e_{ij}$ as before put
$$\psi_{ij}(z)=\tanh^{\mathsf g+2}(\alpha(z-x_i)\cdot e_{ij}),\quad\Pi_j=\prod_{i<j}\psi_{ij}(x_j)=e^{-(\mathsf g+2)\sum_{i<j}\mathsf L(x_i,x_j)},\quad\mathcal W_j(z)=\Pi_j^{-1}e^{-(z-x_j)\cdot(z-x_j)}\prod_{i<j}\psi_{ij}(z).$$
Then $\mathcal W_j(x_j)=1$ and $|\mathcal W_j(z)|\le\Pi_j^{-1}e^{b^2/4-|\operatorname{Re}z-x_j|^2}$ for $|\operatorname{Im}z|\le b/2$. By Cauchy's estimates on the polydisc of radius $b/(2\sqrt m)$ the Taylor coefficients of $\mathcal W_j$ at $x_j$ of order $\le\mathsf g+1$ are $\le C\Pi_j^{-1}$; those of $1/\mathcal W_j$, polynomials of degree
$\le\mathsf g+1$ in them, are $\le C\Pi_j^{-(\mathsf g+1)}$. Let $S_{j,l}$ be the Taylor polynomial of degree $\le\mathsf g+1$ at $x_j$ of $P_l(\cdot-x_j)/\mathcal W_j$, $k_{j,l}=S_{j,l}\mathcal W_j$ and $h_{j,l}=\mathsf R(\partial)k_{j,l}$, $l\in\{0\}\cup I_j$. The functions $k_{j,l}$ satisfy the hypotheses of Step 1 and
$\mathcal N(k_{j,l})\le C\Pi_j^{-(\mathsf g+2)}$; so $h_{j,l}=q*g_{j,l}$, $\|g_{j,l}\|_2\le C_g\Pi_j^{-(\mathsf g+2)}$, $C_g\ge1$. All derivatives of $k_{j,l}$ of order $\le\mathsf g+1$ vanish at $x_i$, $i<j$, so $h_{j,l}(x_i)=0$, $\nabla h_{j,l}(x_i)=0$. The $(\mathsf g+1)$-jets of $k_{j,l}$ and of
$P_l(\cdot-x_j)$ at $x_j$ agree, so $h_{j,l}(x_j)=\delta_{l0}$, $\partial_{l'}h_{j,l}(x_j)=\delta_{ll'}$.

*Step 3′.* The matrix of Step 3 is again lower triangular with unit diagonal, and the same computation bounds the density by $\prod_j(C_g\Pi_j^{-(\mathsf g+2)})^{m+1}=C_D^n\exp(E\sum_{i<j}\mathsf L(x_i,x_j))$, $E=(m+1)(\mathsf g+2)^2$. $\square$

## 12. The brief: what was kept, what was changed, what is false

1. **Strip and norm (§9-D).** Kept, made precise. With $\rho\ge c_0e^{-a|\xi|}$ the test functions must be controlled in $|\operatorname{Im}z|\le b/2$ with $b>a$, and $\alpha=\pi/(2b)$ makes $|\tanh|\le1$ exactly there. The norm is handled by $L^1$-norms on horizontal planes (Lemma 3.1, Step 1), which also gives the
   weaker integrated hypothesis (L).
2. **"The interaction between cells is $\le C\sum_{a\ne a'}k_ak_{a'}e^{-2\alpha|a-a'|}$" (§9-D): false for touching cells.** Two peaks $x\in a$, $y\in a'$ on the two sides of a common wall with $|x-y|=\epsilon$ interact by $\mathsf L(x,y)\sim\log(1/(\alpha\epsilon))$, which is unbounded, while the right side stays bounded; and
   the density of $((F,\nabla F)(x),(F,\nabla F)(y))$ does blow up as $\epsilon\to0$. Repair: use cells that are $D_1$-separated (residue classes, or one cell per box in (OBT)). Then the interaction is $\le\varepsilon(D_1)\sum k_a^2$ and is absorbed because $D_1$ is large; $\theta$ need not be decreased for it.
3. **Small cells (§9-D).** Not needed: the side $h_0$ is a fixed fraction of $\tau$. The additive constant $\log(1+1/(\alpha\rho_0))$ per pair is absorbed by the choice of $\theta$ (Lemma 5.2).
4. **Averaging lemma (§4).** Correct in the form (5.1). Since $\log(R_0/\rho_t)$ grows with $t$ whatever $n_t$ is, the restriction $\eta_t\ge e^{-\beta mt}$ of the brief is not needed; the recursion is $g(t+1)\le w_{t+1}g(t)^\vartheta$. Clusters at tiny distances and $n_t$ between $2$ and a constant are covered by Lemma 4.5(b), (c). It fails for
   $d=1$ ($p=1$); edges are treated by a Blaschke product.
5. **Kac–Rice with restrictions (§§6, 10.5).** Proved as an inequality without conditioning (Lemma 6.1), with the interaction built into the open set $O$.
6. **Bulk.** The proof of [RU] Theorem U cannot be used as it stands for $m\ge3$: its events (E1$_k$), $2\le k\le m-1$, have speed $R^{m/k}$, for instance $R^{3/2}<R^2$ for $m=3$, $k=2$. Here all faces are treated by Theorem 1 (tails $e^{-c\kappa^{2/d}}$ on $d$-faces), which also gives Theorem 4. The truncated counts are handled by the
   isoperimetric argument of §8 of the brief, written out in §9 Step 4; it needs no finite-range truncation of the field. The variables $b_C$ of the brief (components with peak in $C$ that meet the grid) are not needed: components are assigned by position, and only the counts inside cells use peaks.
7. **Boxes of variable size, Vitali covering (§7), Kergin interpolation and the many-box determinant (§5).** Not used.

## 13. What does not come for free

- *The factor $\log\kappa$.* In a cell the gain per chosen point is $\asymp\kappa^{1/m}\log(R_0/h)$, where $R_0$ is limited by the width of the strip and $h$ is the side of the cell. Shrinking $h$ leaves only $\kappa h^m$ peaks in one cell, and $(\kappa h^m)^{2/m}\log(1/h)=\kappa^{2/m}h^2\log(1/h)$ is smaller. So the bound
  $e^{-c\kappa^{2/m}\log\kappa}$ is natural for entire fields and is not obtained here.
- *Lower bounds that decay faster than every exponential* (Bargmann–Fock and $e^{-|\xi|^s}$, $s>1$): the functions $\tanh$ have poles, so for no $\alpha$ do they lie in the Cameron–Martin space. Row A of the brief.
- *The natural speed $R^m$ for $m\ge3$.* One needs $k\kappa^{1/m}\gtrsim\kappa$, i.e. $k\gtrsim\kappa^{1-1/m}$ points in a cell with $\kappa$ peaks, whereas the pairwise bound of Lemma 3.1 costs $\asymp k^2$ and allows only $k\lesssim\kappa^{1/m}$. The two conditions meet exactly for $m=2$. Missing: a subset of $k\asymp\kappa^{1-1/m}$ of the
  peaks whose covariance determinant is $\ge e^{-\theta k\kappa^{1/m}}$ with small $\theta$ (for points in general position one expects $e^{-Ck^{1+1/m}}$, which would suffice). [open]
  *A possible route* **[idea only, not checked, not used]**: take test functions (window) $\times$ (polynomial $\mathsf Q$ of degree $\asymp k^{1/m}$ vanishing to second order at the earlier points), which exist by counting dimensions; a new point $x$ then costs $\lesssim k^{1/m}+\log(1/|\mathsf Q(x)|)$. The selection
  can only stop when all remaining peaks lie where $|\mathsf Q|\le e^{-\theta\kappa^{1/m}}$, i.e. very close to a hypersurface of low degree, and then one expects still smaller values of $|F|$ at the peaks. A useful fact: if $z$ is a nondegenerate critical point of $P$, then
  $x\mapsto\det\int_0^1D^2P(z+r(x-z))dr/\det D^2P(z)$ equals $1$ at $z$ and vanishes at every other critical point of $P$. What is missing is a quantitative form of the monotonicity of $t\mapsto h(t)/\binom{t+m}m$ for the Hilbert function $h$ of a finite set.

## 14. For the auditor: where to attack

1. **Lemma 3.1** (all later exponents rest on it): the contour shift and the use of (L); $|\tanh|\le1$ on the closed strip $|\operatorname{Im}|\le b/2$; the triangular structure with gradients; Cauchy–Schwarz in $\Lambda^NL^2$; uniformity in the number and position of the points.
2. **Lemmas 4.5, 5.1, 5.2**: the constants for small $n$; the double counting in Step 1; the recursion (5.3) and the sum over scales; the order of the constants ($c_S$ depends on $d,c_H$ only; $B=4(m+1)$ is fixed before $\theta$).
3. **Lemma 6.1 and Step 1 of the proof of Theorem 1**: persistence of nondegenerate critical points and openness of $O$; exact cancellation of the pairs inside a cell; absorption of the pairs in different cells by the choice of $D_1$ (chosen after $c_S$); the roles of $c_3$ and $\kappa_0$.
4. **§9 Step 4**: isoperimetry on $C^2(\mathbb R^m)$, (9.5), and that $M$, $s$ are fixed before $\mu,\varrho$ and $R$.

*Numerics (evidence only; `code_A/check_lemmas.py`, output `code_A/check_lemmas_output.txt`, 25 s).* (1) For $m=2$, $q=(1+|x|^2)^{-3/2}$ ($\hat q=2\pi e^{-|\xi|}$, $b=4$) the inequality $\log\det\operatorname{Cov}+6n\log C_g+12\sum\mathsf L\ge0$ of Lemma 3.1 was checked in 120-digit arithmetic for 19 configurations of $2$ to $16$ points (clusters of
scale $1$ to $10^{-6}$, grids, collinear and geometric sequences, two far clusters): it holds with room. For two points at distance of order $10^{-6}$ the determinant is about $e^{-145}$ (item 2 of §12). (2) For $d=2$ and sets of $50$, $200$, $800$ points (uniform, clusters of scale $10^{-6}$ and $10^{-9}$, log-uniform and power-law radii, Cantor dust, many
clusters), a greedy small function $G$ with the property of Lemma 5.1 ($c_H=1$) gives $\kappa^{1/2}/\operatorname{avg}G\le0.52$ and $\kappa^{1/2}\operatorname{avg}\log(\rho_0/|x-y|)/\operatorname{avg}G\le1.70$, without growth in $\kappa$.

## 15. Literature (2026-12-21)

Searches: arXiv API (nodal components and upper tail; nodal and exponential concentration; nodal domains and large deviation; component count and Gaussian; overcrowding of zeros; nodal, concentration, Gaussian; critical points and exponential or factorial moments; connected components of Gaussian fields and concentration), one web search, and the checks recorded in
[CB] §2, [AU] §2, [RU] §8 (same week).
- No upper tail at the speed of the volume was found for the component count of any planar stationary field, nor any exponential upper tail beyond this repository's items (5)–(12) for fields that are not eigenfunction fields. M. McAuley (arXiv:2601.04002v2, Corollary 2.5) gives $O(R^{-N})$ for every $N$, for covariances decaying faster than every power, on boxes; for the
  kernels (E1) with fixed $\gamma$ only polynomial bounds follow. Beliaev–Muirhead–Rivera (arXiv:1811.08169) and Rivera–Vanneuville (arXiv:1711.05009): lower tails.
- Lakshmi Priya (arXiv:2012.10302, Theorems 1.6, 1.8): two-sided bounds for spectral measures on the unit circle, where the speed $R$ is sharp for bounded densities; a different class ((H) and (L) fail). Overcrowding for zeros and nodal length in one box: Lakshmi Priya (arXiv:2012.10857), Feldheim–Feldheim–Lakshmi Priya (arXiv:2303.14808).
- Moments of critical points: Gass–Stecconi (arXiv:2305.17586), Ancona–Letendre (arXiv:2307.10659), Ladgham–Lachièze-Rey (arXiv:2209.04150): finiteness or second moments, no growth rate in the order.
- *Credit for ingredients:* the low-degree approximation with a Milnor-type bound is the mechanism of Gayet–Welschinger, Diatta–Lerario (arXiv:1812.10137) and Ancona (arXiv:2009.11951); Kac–Rice for $k$-tuples and Gaussian isoperimetry are standard (isoperimetry for nodal counts: Nazarov–Sodin, arXiv:0706.2409). New as far as we can tell: the determinant bound
  at all finite point sets by products of $\tanh^2$, the averaging lemma with the choice of $\asymp\kappa^{1/m}$ points, and the resulting joint tails.

**Verdict: NEW AS FAR AS WE CAN TELL** (Theorems 1–4, 7, Corollary 5). For $m=2$ they answer, for this class of fields, the question of part (a) of the sheet at every level.

## 16. Proposed text for the N095 sheet

*New item (after (24)):*

```latex
\item[(25)] \emph{The natural speed for fields analytic in a strip.} Let $m\ge2$ and $F=q*W$ as in (12): $q$ is real, $q\not\equiv0$, and extends
holomorphically to $T_\tau$ with $|q(x+iy)|\le A(1+|x|)^{-\beta}$ there, $\beta>m$. Assume in addition that $\int_{\R^m}e^{-b|\xi|}|\hat q(\xi)|^{-2}\,d\xi<\infty$ for
some $b<\infty$; this holds if $|\hat q(\xi)|^2\ge c_0e^{-a|\xi|}$ for all $\xi$, for instance for $q=(1+|x|^2)^{-\gamma}$, $\gamma>m/2$, and
$q=\prod_j\operatorname{sech}x_j$, but not for the Bargmann--Fock field. Let $\nu(\ell)$ be as in (11). For every bounded open convex $S\ni0$, $\ell\in\R$ and
$\varepsilon>0$ there are $c>0$ and $C,R_0<\infty$ with
\[
\P\{N_S(R;F-\ell)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^2}\qquad(R\ge R_0).
\]
For $m=2$ this is the natural speed: with (11), $\P\{|N_S(R;F-\ell)-\nu(\ell)\operatorname{vol}(RS)|>\varepsilon\operatorname{vol}(RS)\}\le Ce^{-cR^2}$, which
settles part (a) for these planar fields, at every level; if $\hat q$ has no zeros, the upper-tail probability is also at least $e^{-CR^m}$, so for $m=2$ the order
$R^2$ is exact. For $m\ge3$ and $\delta\in(0,1]$ more than $(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)$ components of diameter at least $\delta$ occur with
probability at most $Ce^{-cR^{\min(m,2m/(m-1))}}$, which is the natural speed $R^3$ for $m=3$. The counts in cubes of a fixed side $L$ whose centres are pairwise at
distance at least $D(L)$ satisfy $\P\{N(F-\ell;Q_i)\ge k_i\ \forall i\}\le\prod_iCe^{-ck_i^{2/m}}$. The factor $|\hat q|^{-2}$ in the hypothesis may be replaced by
$|Q|^2|\hat q|^{-2}$ with a polynomial $Q\not\equiv0$; so the bounds also hold for the derivatives of these fields.
```

*Proof in brief:*

```latex
(25): every component contained in a cube has a \emph{peak} there, a critical point in the nodal domain adjacent to it from inside, and different components have
different nodal domains. Approximate $F$ near a peak by its Taylor polynomial of degree $D$; Cauchy's estimates in the strip and Milnor's bound for the number of
components show that among $n$ peaks in a ball of radius $\rho$ at least half have $|F|\le M(\rho/R_0)^{cn^{1/m}}$, $M$ a local complex supremum. The new
ingredient is a bound for the density of $(F,\nabla F)$ at \emph{all} finite point sets, $\le C^n\prod_{i<j}\tanh(\alpha|x_i-x_j|)^{-2(m+1)}$. It is proved by
duality with test functions in the Cameron--Martin space: a Gaussian window at $x_j$ times $\prod_{i<j}\tanh^2(\alpha\langle x-x_i,e_{ij}\rangle)$, which vanishes
to second order at the earlier points and is bounded in the strip because $\tanh$ maps $|\operatorname{Im}\zeta|\le\pi/4$ into the unit disc. If a cube has
$\kappa$ peaks, an averaging argument over dyadic scales selects $k\asymp\kappa^{1/m}$ of them for which $\sum\log(M/|F|)$ exceeds the pair interaction
$\sum\log(1/|x_i-x_j|)$ by $ck\kappa^{1/m}$, also when the peaks cluster. The Kac--Rice bound for $k$-tuples then gives the tail $e^{-c\kappa^{2/m}}$, jointly for
separated cubes, since points in different cubes interact only through $e^{-2\alpha|x-y|}$. The same holds on faces of dimension $d$ with exponent $2/d$, which
controls the components that meet the walls of the tiles. The truncated counts concentrate at the speed of the volume by Gaussian isoperimetry and the stability
lemma. In dimension two all terms have the speed $R^2$.
```

*Changes to "Still open":* the upper tail at speed $R^2$ for planar fields is open for the Bargmann–Fock field and, more generally, for spectral densities without an exponential lower bound (unless settled by the other rows of the brief), and for non-analytic kernels; for $m\ge3$ the natural speed $R^m$ is open also for the class of (25) (it would follow from a determinant
bound $e^{-\theta k\kappa^{1/m}}$ for a suitable choice of $k\asymp\kappa^{1-1/m}$ of the $\kappa$ peaks in a cube). *Audit record:* item (25): `targets/natural-upper-tail-tube/AUDIT.md`. *Progress label:* "claimed, audit pending". *Bibliography:* add J. Milnor, *On the Betti numbers of real varieties*, Proc. Amer. Math. Soc. 15 (1964), 275–280, and C. Borell, *The Brunn–Minkowski
inequality in Gauss space*, Invent. Math. 30 (1975), 207–216.

## 17. Status log (PT)

- 13:32 Started; read `targets/ROLES.md`, the brief, [CB], [AU], [RU], the sheet.
- 13:48 §§0–6 written (core estimate, all $m\ge2$). 13:51 §§7–10 written (Theorems 2–4, Corollary 5, Proposition 6). 13:51–13:54 numerics and literature search. 13:58 §§11–17 written. 14:02 second reading; the statements of Milnor's Theorem 3, Borell's Theorem 3.1 and
  Bogachev's Theorem 4.3.3 compared with the sources.
- 14:03–14:15 Two internal adversarial readings by fresh agents (§§0–6 and 11; §§7–10). No wrong step was found; their small corrections were applied: finiteness of $\nu(\ell)$ in Proposition 6 without (L) (now from sheet item (11)); the choice of $D_1,\kappa_0$ for $d=1$; a condition on $R$ in Theorem 4; measurability of
  $\mathcal A$ in §9 Step 4; $C^\infty$ in Lemma 4.3; the dependence of $c_S$; wording. **These readings are part of the construction. They do not replace the hostile audit and the blind reconstruction required by `targets/ROLES.md`, which are pending.**
