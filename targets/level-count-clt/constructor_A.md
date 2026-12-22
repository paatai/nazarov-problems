Curated by Paata Ivanisvili

# Level sets and excursion sets of the random plane wave: exact asymptotics of the variance of the number of components, and a central limit theorem at the levels $\ell\neq0$ (N225 Q2)

Constructor A. Started Tuesday 22 December 2026, 01:14 PT.

**Status: PROVED (audit and blind reconstruction pending).** For the random plane wave $g$ and every level $\ell\ne0$, the number $N(R,\ell)$ of components of $\{g=\ell\}$ (or of $\{g\ge\ell\}$) in the disc of radius $R$ has variance $\frac83\ell^2\nu'(\ell)^2R^3+o(R^3)$, where $\nu(\ell)$ is the mean number of components per unit area; $\nu$ is continuously differentiable off $0$. If $\nu'(\ell)\neq0$, the fluctuations are Gaussian. At $\ell=0$ the variance is $o(R^3)$. This proves Conjecture 2.22 of Beliaev, McAuley and Muirhead (2022) for the random plane wave, except for the finiteness of the exceptional set of levels, which is identified as $\{0\}\cup\{\nu'=0\}$; it answers their Question 2.24 (yes) and, off the exceptional set, Question 2.25 (yes).
**Not claimed:** the order of the variance at the exceptional levels, in particular at the nodal level; that the exceptional set is finite; rates of convergence. The proof uses the theorem of Muirhead, Rivera and Vanneuville that the level lines at levels $\ell\ne0$ are bounded.

---

## 1. Claims

*Notation.* $g$ is the random plane wave: the centred Gaussian random function on $\mathbb R^2$ with covariance $\mathbb Eg(x)g(y)=J_0(|x-y|)$. $\Omega\subset\mathbb R^2$ is a fixed non-empty bounded convex open set, $R\Omega=\{Rx:x\in\Omega\}$. For $\ell\in\mathbb R$ let $N_{LS}(R,\ell)$ and $N_{ES}(R,\ell)$ be the numbers of connected components of $\{g=\ell\}$ and of $\{g\ge\ell\}$ that are contained in $R\Omega$. For $\star\in\{LS,ES\}$ let $\nu_\star(\ell)=\lim_{R\to\infty}\mathbb EN_\star(R,\ell)/(R^2|\Omega|)$; the limit exists and does not depend on $\Omega$. Put
$$\mathcal I(\Omega)=\frac1{2\pi}\iint_{\Omega\times\Omega}\frac{dx\,dy}{|x-y|},\qquad\mathcal I(\text{unit disc})=\frac83 .$$

> **Theorem 1.** Let $\star\in\{LS,ES\}$.
> (a) $\nu_\star$ is continuously differentiable on $\mathbb R\setminus\{0\}$.
> (b) For $\ell\neq0$ put $c_\star(\ell)=-\frac\ell2\nu_\star'(\ell)$, and $c_\star(0)=0$. For every $\ell\in\mathbb R$
> $$\lim_{R\to\infty}R^{-3}\,\mathbb E\Big|N_\star(R,\ell)-\mathbb EN_\star(R,\ell)-c_\star(\ell)\int_{R\Omega}(g(x)^2-1)\,dx\Big|^2=0 .$$
> (c) For $\ell\ne0$: $\displaystyle\lim_{R\to\infty}R^{-3}\operatorname{Var}N_\star(R,\ell)=\mathcal I(\Omega)\,\ell^2\,\nu_\star'(\ell)^2$. For $\ell=0$ the limit is $0$.
> (d) Let $\ell_1,\dots,\ell_m\in\mathbb R$. The vector $R^{-3/2}\big(N_\star(R,\ell_i)-\mathbb EN_\star(R,\ell_i)\big)_{i\le m}$ converges in law to $2\sqrt{\mathcal I(\Omega)}\,(c_\star(\ell_i))_{i\le m}\,Z$ with one standard normal variable $Z$. In particular, if $\ell\ne0$ and $\nu_\star'(\ell)\neq0$, then $N_\star(R,\ell)$ is asymptotically normal.

*Comments.* (i) For which $\ell$ is $\nu_\star'(\ell)\ne0$? By D. Beliaev, M. McAuley, S. Muirhead (Electron. J. Probab. 25 (2020), no. 93, Proposition 2.20, as quoted in arXiv:1908.10708 before Corollary 2.17) the density $\nu_{ES}$ has a positive lower or a negative upper Dini derivative at every $\ell\in(-\infty,0)\cup(0,0.87)\cup[1,\infty)$, and $\nu_{LS}$ at every $\ell$ with $|\ell|\ge1$. By (a) the derivative is then different from $0$. So for these levels the variance is of exact order $R^3$ and the central limit theorem holds. (ii) By (d) the counts at different levels are asymptotically fully correlated: all fluctuations of order $R^{3/2}$ come from the single random variable $\int_{R\Omega}(g^2-1)$, the local energy of the wave.

## 2. Claim ledger and idea

| Claim | Tag |
|---|---|
| Section 3: modes | [proved] |
| Section 4: moments of the length and of the number of small level curves | [proved] |
| Section 5: functionals $\psi^L$, stability | [proved] |
| Section 6: chaos estimates | [proved] |
| Section 7: the derivative of the density | [proved], uses Theorem 1.3 of Muirhead–Rivera–Vanneuville |
| Theorem 1 | [proved] |

*Idea.* A component of $\{g=\ell\}$ or $\{g\geq\ell\}$ is represented by a closed level curve. Split the curves by their length, $L=1,2,4,\dots\le\sqrt R$. The number of curves of length about $L$ is the integral of a local functional $\psi_x^L$ of range $L$, which depends on about $L$ modes of $g$ at $x$. Hence its parts at distance $D$ in the chaos of order $q$ have correlation at most $(CL/\sqrt D)^q$. The length per unit area that is carried by curves of length about $L$ is square summable over dyadic $L$; so there are only $o(L)$ such curves in a disc of radius $L$. It follows that the chaoses of order $\ge3$ and the curves longer than $\sqrt R$ contribute $o(R^{3/2})$ to the standard deviation. The second chaos of the part of size $L$ is, up to $o(R^{3/2})$, $\frac{s_L}2\int(g^2-1)$ with a number $s_L$. By the scaling $g\mapsto\sqrt{1+s}\,g$, $\sum_{L'\le L}s_{L'}=-\ell M_L'(\ell)$, where $M_L$ is the density of the curves of length $\lesssim L$. By the Kac–Rice formula $|M_{L'}'-M_L'|$ is at most $C/L$ plus twice the density of the saddle points at height $\ell$ whose level component is longer than $L$. This tends to $0$, because the level components at $\ell\ne0$ are bounded.

---

## 3. Modes

$C,c$ are positive constants that may depend on $\Omega$ and on the level $\ell$ (locally boundedly on $\mathbb R$), but not on $R$, $L$, $K$. Sums over $L$ are over the powers $1,2,4,\dots$ of $2$. $J_q$ is the projection onto the Wiener chaos of order $q$, $:\cdot:$ the Wick product; the Bessel functions are $J_k(\cdot)$, and there will be no confusion. A *solution* is a real function $u$ on $\mathbb R^2$ with $\Delta u=-u$.

Let $\xi(\vartheta)=(\cos\vartheta,\sin\vartheta)$ and $g(y)=\int e^{iy\cdot\xi(\vartheta)}dW(\vartheta)$ with $\mathbb E\,dW(\vartheta)\overline{dW(\vartheta')}=\delta(\vartheta-\vartheta')\frac{d\vartheta}{2\pi}$. For $x\in\mathbb R^2$, with polar coordinates $y=x+r\xi(\varphi)$, let $E_k^x(y)=J_k(r)e^{ik\varphi}$, $k\in\mathbb Z$. By the Jacobi–Anger formula
$$g=\sum_ka_k(x)E_k^x,\quad a_k(x)=\int e^{ix\cdot\xi(\vartheta)}i^ke^{-ik\vartheta}dW(\vartheta),\quad\mathbb Ea_k(x)\overline{a_l(x)}=\delta_{kl},\quad a_{-k}=(-1)^k\overline{a_k},\quad a_0(x)=g(x). \tag{3.1}$$
Let $\mathcal G_K^x$ be the $\sigma$-field generated by $a_k(x)$, $|k|\le K$, and $g_{\le K}^x=\sum_{|k|\le K}a_k(x)E_k^x$, a random solution. $\mathcal H$ is the (complexified) Hilbert space with the reproducing kernel $J_0(|x-y|)$; $(E_k^x)_k$ is an orthonormal basis of $\mathcal H$ for every $x$.

**Lemma 3.1.** (a) $|J_k(r)|\le\min(1,\frac{(r/2)^{|k|}}{|k|!})$. The functions $E_k^x$ extend to entire functions on $\mathbb C^2$, and $\sum_k|E_k^x(y)|^2=I_0(2|\operatorname{Im}y|)$ for $y\in\mathbb C^2$.
(b) $|\mathbb Ea_k(x)\overline{a_l(y)}|=|J_{k-l}(|x-y|)|$ and $|\mathbb Ea_k(x)a_l(y)|=|J_{k+l}(|x-y|)|$.
(c) There are absolute $c_0\in(0,1)$, $C$ such that for $D\ge1$ and $m\in\mathbb Z$ with $m^2\le c_0D$: $|J_m(D)|\le CD^{-1/2}$ and
$$J_m(D)^2=\frac{1+(-1)^m\sin2D}{\pi D}+O\Big(\frac{1+m^2}{D^2}\Big).\tag{3.2}$$
(d) There is an absolute $C_1$ such that for $K,q\ge1$, $x\ne y$ and $\Phi\in L^2(\mathcal G_K^x)$, $\Phi'\in L^2(\mathcal G_K^y)$ in the chaos of order $q$: $|\mathbb E\Phi\overline{\Phi'}|\le\min(1,C_1K|x-y|^{-1/2})^q\|\Phi\|_2\|\Phi'\|_2$.
(e) For $A\ge1$ and $h\in\mathcal H$: $\int_{|x|<A}|h(x)|^2dx\le CA\|h\|_{\mathcal H}^2$. In particular $\int_{|y|<A}J_m(|y|)^2dy\le CA$ for all $m\in\mathbb Z$.

*Proof.* (a) The first bound is standard. $\mathbb Eg(y)\overline{g(y')}=J_0(((y-\overline{y'})\cdot(y-\overline{y'}))^{1/2})$ for $y,y'\in\mathbb C^2$ by analytic continuation; put $y=y'$. (b) By (3.1), $\mathbb Ea_k(x)\overline{a_l(y)}=i^{k-l}\int e^{i(x-y)\cdot\xi(\vartheta)}e^{-i(k-l)\vartheta}\frac{d\vartheta}{2\pi}$, which has the modulus $|J_{k-l}(|x-y|)|$; and $a_l=(-1)^l\overline{a_{-l}}$. (c) For $m=0,1$ this is the asymptotic formula $J_m(D)=\sqrt{\frac2{\pi D}}\cos(D-\frac{m\pi}2-\frac\pi4)+O(D^{-3/2})$. Let $M=\max_{|m|\le m_0}|J_m(D)|$, $m_0^2\le c_0D$. From $J_{m+1}+J_{m-1}=\frac{2m}DJ_m$ we get $|J_{m+1}+J_{m-1}|\le\frac{2m_0}DM$ for $|m|<m_0$, hence $M\le\max(|J_0|,|J_1|)+\frac{2m_0^2}DM$, so $M\le CD^{-1/2}$ if $c_0\le\frac14$, and $J_m(D)=\sqrt{\frac2{\pi D}}\cos(D-\frac{m\pi}2-\frac\pi4)+O((1+m^2)D^{-3/2})$. Square this. (d) The matrix $(\mathbb Ea_k(x)\overline{a_l(y)})_{|k|,|l|\le K}$ is a contraction, and its Hilbert–Schmidt norm is at most $(2K+1)CD^{-1/2}$ if $4K^2\le c_0D$, $D=|x-y|$; so its operator norm $\tau$ is at most $\min(1,C_1KD^{-1/2})$ if $C_1$ is large. By the singular value decomposition there are orthonormal bases $(\xi_i),(\eta_i)$ of the two real Gaussian spaces spanned by the modes with $\mathbb E\xi_i\eta_{i'}=\tau_i\delta_{ii'}$, $0\le\tau_i\le\tau$; in the bases of products of normalized Hermite polynomials of degree $q$ the form $\mathbb E\Phi\Phi'$ is diagonal with entries $\prod\tau_i^{\beta_i}$, $\sum\beta_i=q$. (e) $h(x)=\int e^{ix\cdot\xi(\vartheta)}\mathsf a(\vartheta)\frac{d\vartheta}{2\pi}$ with $\|\mathsf a\|_{L^2(d\vartheta/2\pi)}=\|h\|$, and $\int_{|x|<A}|h|^2=\iint\widehat{\mathbf 1_A}(\xi(\vartheta)-\xi(\vartheta'))\,\mathsf a\,\overline{\mathsf a}$, $|\widehat{\mathbf 1_A}(\eta)|\le CA^2(1+A|\eta|)^{-3/2}$, $|\xi(\vartheta)-\xi(\vartheta')|\ge\frac2\pi|\vartheta-\vartheta'|$ (mod $2\pi$). By Schur's test the norm of this form is at most $\sup_\vartheta\int CA^2(1+A|\vartheta-\vartheta'|)^{-3/2}d\vartheta'\le CA$. Apply this to the unit vectors $h=E_m^0$. $\square$

---

## 4. Length and small level curves

Fix $\ell$. A *level curve* of a smooth function $u$ is a connected component $\gamma$ of $\{u=\ell\}$ that is a smooth Jordan curve with $\nabla u\neq0$ on $\gamma$; $\operatorname{int}\gamma$ is the bounded component of $\mathbb R^2\setminus\gamma$ and $|\gamma|$ the length. Then $\operatorname{diam}\gamma\le\frac12|\gamma|$. $\Lambda(u;E)$ is the length of $\{u=\ell\}\cap E$. In this section $u$ is one of the fields $g$, $g_{\le K}^x$, and the constants do not depend on $K$, $x$ within the stated ranges.

**Lemma 4.1 (length).** For every $p<\infty$ there is $C_p$ with $\|\Lambda(u;B(z,1))\|_p\le C_p$ for $u=g$ and all $z$, and for $u=g_{\le K}^x$ if $\operatorname{Var}g_{\le K}^x\ge\frac12$ on $B(z,2)$.

*Proof.* Let $\mathbf c(t)=z'+te$, $|e|=1$, $z'\in B(z,1)$, $h(t)=u(\mathbf c(t))-\ell$, an entire function of $t$. By Lemma 3.1(a), $\mathbb E|u(\mathbf c(t))|^2\le I_0(2|\operatorname{Im}t|)$, so by subharmonicity $M=\sup_{|t|\le4}|h(t)|$ has $\mathbb EM^2\le C$. By Jensen's formula $h$ has at most $\frac1{\log2}\log\frac M{|h(0)|}$ zeros in $|t|\le2$, and $h(0)$ is Gaussian with variance in $[\frac12,1]$ and mean $-\ell$. So the number of zeros of $u-\ell$ on $\mathbf c([-2,2])$ has an $L^p$ norm at most $C_p$. By Crofton's formula and Minkowski's inequality the claim follows. $\square$

**Lemma 4.2 (small level curves).** There is $K_1$ such that for $u=g$, and for $u=g_{\le K}^x$ with $K\ge K_1$ and $z=x$, the number $\mathcal C$ of level curves $\gamma$ of $u$ with $|\gamma|\le4$ and $\gamma\cap B(z,3)\ne\emptyset$ satisfies $\|\mathcal C\|_{5/2}\le C$.

*Proof.* Such curves have diameter $\le2$ and lie in $B:=B(z,5)$. If $K_1$ is large, then on $B(z,6)$ the covariances of $(u,\nabla u,\nabla^2u)$ are as close to those of $g$ as we like, by Lemma 3.1(a). For $s=2^{1-i}$, $i\ge0$, let $\mathcal C_s$ be the number of the curves with $\frac s2<\operatorname{diam}\gamma\le s$. *First,* $|\gamma|\ge2\operatorname{diam}\gamma>s$, so $\mathcal C_s\le s^{-1}\Lambda(u;B)$ and $\|\mathcal C_s\|_p\le C_ps^{-1}$ for all $p<\infty$. *Second,* $\mathbb E\mathcal C_s\le Cs^{1.9}$: Let $\Omega_\gamma$ be the component of $\{u\ne\ell\}\cap\operatorname{int}\gamma$ with $\gamma\subset\partial\Omega_\gamma$. The $\Omega_\gamma$ are pairwise disjoint (as in Lemma 4.2 of `targets/nodal-variance-cubic/constructor_A.md`: if $\Omega_\gamma=\Omega_{\gamma'}$, $\gamma\ne\gamma'$, then each curve lies in the interior of the other, which is impossible). $u-\ell$ vanishes on $\partial\Omega_\gamma$, so $\Omega_\gamma$ contains a critical point $z_\gamma$ of $u$, at distance at most $s$ from $\partial\Omega_\gamma$; hence $|u(z_\gamma)-\ell|\le Qs^2$ if $\|\nabla^2u\|\le Q$ on $B$. By the Kac–Rice formula the mean number of critical points $z'\in B$ with $|u(z')-\ell|\le Qs^2$ is at most $CQs^2$ (the density of $(u,\nabla u)(z')$ at $(t,0)$ times $\mathbb E[|\det\nabla^2u(z')|\,|\,u(z')=t,\nabla u(z')=0]$ is bounded in $t$ and $z'$). With $Q=s^{-1/10}$, $\mathbb E\mathcal C_s\le CQs^2+\|\mathcal C_s\|_2\,\mathbb P(\sup_B\|\nabla^2u\|>Q)^{1/2}\le Cs^{1.9}$, since the probability is at most $Ce^{-cQ^2}$. *Third,* by the log-convexity of the moments, with $p=20$ and $\frac52=\theta+(1-\theta)p$, $\theta=\frac{17.5}{19}$,
$$\mathbb E\mathcal C_s^{5/2}\le(\mathbb E\mathcal C_s)^\theta(\mathbb E\mathcal C_s^{20})^{1-\theta}\le Cs^{(1.9\cdot17.5-20\cdot1.5)/19}\le Cs^{0.17}.$$
Sum the norms $\|\mathcal C_s\|_{5/2}\le Cs^{0.06}$ over $s=2,1,\frac12,\dots$ $\square$

---

## 5. The functionals $\psi^L$

For a smooth $u$ and a level curve $\gamma$ of $u$ let $\varsigma(\gamma)=1$ if $\star=LS$; if $\star=ES$ let $\varsigma(\gamma)=1$ if $u>\ell$ in $\operatorname{int}\gamma$ near $\gamma$, and $\varsigma(\gamma)=0$ otherwise. Almost surely $\ell$ is a regular value of $g$. Then the components of $\{g=\ell\}$ contained in $R\Omega$ are level curves. A bounded component $A$ of $\{g\geq\ell\}$ has exactly one boundary curve $\gamma_A$ with $A\subset\overline{\operatorname{int}\gamma_A}$, and $A\mapsto\gamma_A$ is a bijection onto the level curves with $g>\ell$ just inside; $A\subset R\Omega$ if and only if $\gamma_A\subset R\Omega$, since $R\Omega$ is convex. So in both cases, almost surely,
$$N_\star(R,\ell)=\sum_{\gamma\subset R\Omega}\varsigma(\gamma). \tag{5.1}$$

Let $\chi:[0,\infty)\to[0,1]$ be $1$ on $[0,1]$, $0$ on $[2,\infty)$, linear on $[1,2]$; $\chi_1=\chi$, $\chi_L(s)=\chi(s/L)-\chi(2s/L)$ for $L\ge2$. So $0\le\chi_L\le1$, for $L\ge2$ $\chi_L$ vanishes outside $(\frac L2,2L)$, $\chi_L$ has the Lipschitz constant $\le3/L$, and $\sum_{L'\le L}\chi_{L'}(s)=\chi(s/L)$. Let
$$\psi^L_x(u)=\sum_\gamma\varsigma(\gamma)\chi_L(|\gamma|)w_\gamma^L(x),\qquad w_\gamma^L(x)=\frac{(1-d(x,\gamma)/L)_+}{\int_{\mathbb R^2}(1-d(z,\gamma)/L)_+dz},$$
the sum over the level curves of $u$. Curves that contribute satisfy $|\gamma|<2L$, $\operatorname{diam}\gamma<L$, so $\gamma\subset B(x,2L)$; and $w_\gamma^L\le CL^{-2}$. Let $\Lambda_L(E)$ be the length of the part of $\{g=\ell\}\cap E$ that belongs to level curves with $|\gamma|\in(\frac L2,2L)$, and $p_L=\|\Lambda_L(B(0,1))\|_2$.

**Lemma 5.1.** (a) $\psi^L_{\iota x}(u)=\psi_x^L(u\circ\iota)$ for isometries $\iota$ of $\mathbb R^2$. (b) $\sum_Lp_L^2\le C$; so $p_L\le C$ and $p_L\to0$ as $L\to\infty$. (c) $\|\psi_x^L(g)\|_2\le CL^{-1}p_L$ for $L\ge2$, and $\|\psi_x^1(g)\|_{5/2}\le C$. (d) There is $C_2$ such that for $K\ge C_2L$: $\|\psi^L_x(g_{\le K}^x)\|_{5/2}\le C$, $\|\psi_x^L(g)\|_{5/2}\le C$.

*Proof.* (a) is clear. (b) A level curve belongs to at most two classes, so $\sum_L\Lambda_L\le2\Lambda(g;\cdot)$ and $\sum_Lp_L^2\le4\|\Lambda(g;B(0,1))\|_2^2\le C$. (c) For $L\ge2$ the number of the curves that contribute is at most $\frac2L\Lambda_L(B(x,2L))$, and $\|\Lambda_L(B(x,2L))\|_2\le CL^2p_L$ by covering with unit discs. For $L=1$ use Lemma 4.2. (d) If $C_2$ is large, then $\sum_{|k|>K}|E_k^x|^2\le\frac12$ on $B(x,2L+3)$ for $K\ge C_2L$, by Lemma 3.1(a); so Lemma 4.1 applies to $g_{\le K}^x$ on the unit discs that cover $B(x,2L)$, and $\|\psi_x^L\|_{5/2}\le CL^{-2}\cdot L^{-1}\cdot CL^2$ for $L\ge2$. For $L=1$ use Lemma 4.2 ($C_2\ge K_1$). $\square$

**Lemma 5.2 (stability).** Let $L\ge1$, $x\in\mathbb R^2$, $B=B(x,3L+5)$. Let $u$ have the law of $g$ and let $u'$ be a random $C^2$ function on the same probability space with $\|\psi_x^L(u')\|_{5/2}\le Q_0$. Then for $\varepsilon\in(0,1)$
$$\|\psi_x^L(u)-\psi_x^L(u')\|_2\le C(1+Q_0)\Big(\mathbb P(\|u-u'\|_{C^2(B)}>\varepsilon)+L^2\varepsilon^{1/5}\Big)^{1/10}.$$

*Proof.* Let $\varepsilon\le\varepsilon_0$, $Q=\varepsilon^{-1/40}$, $\beta=\varepsilon^{1/4}$. Consider the events (1) $\|u\|_{C^2(B)}\le Q$; (2) $|u-\ell|+|\nabla u|\ge\beta$ on $B(x,3L+3)$; (3) $\|u-u'\|_{C^2(B)}\le\varepsilon$. (1) fails with probability at most $CL^2e^{-cQ^2}\le CL^2\varepsilon$. If (1) holds and (2) fails, then $|u-\ell|,|\nabla u|\le3\beta$ at a point of a net of spacing $\beta/Q$; the probability is at most $CL^2(Q/\beta)^2\beta^3=CL^2\varepsilon^{1/5}$. On (1)–(3) let $u_s=u+s(u'-u)$. On $\{u_s=\ell\}\cap B(x,3L+3)$ we have $|\nabla u_s|\ge\beta/2$, and these sets move by the flow of $V_s=-(u'-u)\nabla u_s/|\nabla u_s|^2$, $|V_s|\le2\varepsilon/\beta=2\varepsilon^{3/4}$. The level curves of $u$ and of $u'$ in $B(x,3L+2)$ that contribute correspond to each other, with the same $\varsigma$, and with Hausdorff distance at most $2\varepsilon^{3/4}$. The curvature of the curves is at most $\|\nabla^2u_s\|/|\nabla u_s|\le4Q/\beta$, so $|\frac d{ds}|\gamma_s||\le|\gamma_s|\cdot\frac{4Q}\beta\cdot\frac{2\varepsilon}\beta\le8\varepsilon^{0.47}|\gamma_s|$. Hence $\chi_L(|\gamma|)w^L_\gamma(x)$ changes by at most $C\varepsilon^{0.4}L^{-2}$, and $|\psi_x^L(u)-\psi_x^L(u')|\le C\varepsilon^{0.4}L^{-2}\mathcal N$, where $\mathcal N$ is the number of level curves of $u$ in $B(x,2L+1)$ with length in $[\frac L4,4L]$ (for $L=1$: with length $\le4$). By Lemmas 4.1 and 4.2, $\|\mathcal N\|_2\le CL$. On the complement of (1)–(3) use Hölder's inequality: $\|\psi\mathbf 1_E\|_2\le\|\psi\|_{5/2}\mathbb P(E)^{1/10}$, and Lemma 5.1(d) for $u$. $\square$

*Remark.* The same proof works if $u$ has the law of $\sqrt{1+s}\,g$, $0\le s\le1$, or of $g-h$ with a constant $|h|\le1$ (this amounts to a change of $\ell$ and, for $\sqrt{1+s}\,g$, nothing else).

**Corollary 5.3.** If $C_2$ is large, then for $K\ge C_2L$: $\|\psi_x^L(g)-\mathbb E[\psi_x^L(g)|\mathcal G_K^x]\|_2\le C2^{-K/70}$.

*Proof.* The left side is at most $\|\psi^L_x(g)-\psi_x^L(g_{\le K}^x)\|_2$. By Lemma 3.1(a) and elliptic estimates $\|E_k^x\|_{C^2(B)}\le C\big(\frac{e(3L+6)}{2|k|}\big)^{|k|}\le C8^{-|k|}$ for $|k|\ge C_2L$, so $\mathbb P(\|g-g^x_{\le K}\|_{C^2(B)}>2^{-K})\le C4^{-K}$. Use Lemma 5.2 with $\varepsilon=2^{-K}$ and Lemma 5.1(d): $(4^{-K}+L^22^{-K/5})^{1/10}\le CK^{1/5}2^{-K/50}$. $\square$

---

## 6. Chaos estimates

Let $\sigma_k^L=\mathbb E[\psi_0^L(g)(|a_k(0)|^2-1)]$, $k\in\mathbb Z$, and $s_L=\sum_k\sigma_k^L$. As in Lemma 7.2 of `targets/nodal-variance-cubic/constructor_A.md`:

**Lemma 6.1.** (a) $J_1\psi_x^L=\mathbb E[\psi_0^La_0(0)]\,g(x)$. (b) $J_2\psi_x^L=\frac12\sum_k\sigma_k^L(|a_k(x)|^2-1)$, $\frac12\sum_k(\sigma_k^L)^2=\|J_2\psi_x^L\|_2^2$. More generally, for real sequences $\sigma,\sigma'$, even in $k$ and summable, $\mathbb E\big[\frac12\sum_k\sigma_k(|a_k(x)|^2-1)\cdot\frac12\sum_l\sigma'_l(|a_l(y)|^2-1)\big]=\frac12\sum_{k,l}\sigma_k\sigma_l'J_{k-l}(|x-y|)^2$. (c) $|\sigma_k^L|\le C2^{-|k|/70}$ for $|k|>C_2L+1$.

*Proof.* By rotation about $x$, $\mathbb E[\psi_x^L\overline{a_k}]=0$ for $k\ne0$, and $\mathbb E[\psi_x^L:\!\overline{a_k}\,\overline{a_{k'}}\!:]=0$ unless $k'=-k$; $\overline{a_k}\,\overline{a_{-k}}=(-1)^k|a_k|^2$. This gives (a) and the first formula of (b). By Lemma 3.1(b), $\operatorname{Cov}(|a_k(x)|^2,|a_l(y)|^2)=J_{k-l}^2+J_{k+l}^2$ at $|x-y|$, which gives the general formula; for $x=y$ it gives the second one. (c) $|a_k|^2-1$ is orthogonal to $L^2(\mathcal G^x_{|k|-1})$; use Corollary 5.3. $\square$

**Proposition 6.2.** Let $R\ge2$, $L\le\sqrt R$ and $\tilde N_L=\int_{R\Omega}\psi_x^L(g)\,dx$. Then
$$\Big\|\tilde N_L-\mathbb E\tilde N_L-\frac{s_L}2\int_{R\Omega}(g^2-1)\,dx\Big\|_2\le CR\Big(\big(L^2+L^{3/2}R^{1/4}\big)\|\psi_0^L(g)\|_2+2^{-cL}R^{1/4}\Big).$$

*Proof.* Write $\|\psi^L\|=\|\psi_0^L(g)\|_2$.
*Order 1.* $\operatorname{Var}\int_{R\Omega}g=\int|\widehat{\mathbf 1_{R\Omega}}(\xi(\vartheta))|^2\frac{d\vartheta}{2\pi}\le CR^2$, because $|\widehat{\mathbf 1_E}(\eta)|\le\operatorname{per}(E)/|\eta|$. So $\|J_1\tilde N_L\|_2\le CR\|\psi^L\|$.
*Orders $\ge3$.* Let $K_0=\lceil C_2L\rceil+1$, $K_i=2^iK_0$, $\Delta_0(x)=\mathbb E[\psi_x^L|\mathcal G_{K_0}^x]$, $\Delta_i(x)=\mathbb E[\psi_x^L|\mathcal G_{K_i}^x]-\mathbb E[\psi_x^L|\mathcal G_{K_{i-1}}^x]$. Then $\psi_x^L=\sum_i\Delta_i(x)$ in $L^2$, $\|\Delta_0\|\le\|\psi^L\|$, $\|\Delta_i\|\le C2^{-K_{i-1}/70}$ for $i\ge1$. By Lemma 3.1(d), $|\mathbb EJ_{\ge3}\Delta_i(x)J_{\ge3}\Delta_i(y)|\le\min(1,C_1K_i|x-y|^{-1/2})^3\|\Delta_i\|^2$, and $\int_{|y|\le CR}\min(1,C_1K|y|^{-1/2})^3dy\le C(K^4+K^3R^{1/2})$. So $\|J_{\ge3}\int_{R\Omega}\Delta_i\|_2\le CR(K_i^2+K_i^{3/2}R^{1/4})\|\Delta_i\|$, and the sum over $i$ is at most $CR\big((L^2+L^{3/2}R^{1/4})\|\psi^L\|+2^{-cL}R^{1/4}\big)$.
*Order 2.* Let $\sigma_k=\sigma_k^L$ and $\mathsf T=\sqrt L\,\|\psi^L\|+2^{-cL}$ with a small $c$. By Lemma 6.1 and Cauchy–Schwarz for $|k|\le K_0$: $\sum_k|\sigma_k|\le C\mathsf T$, $\sum_kk^2|\sigma_k|\le CL^2\mathsf T$, $|s_L|\le C\mathsf T$. Let $\sigma_k^h=\frac{s_L}{2K_0+1}$ for $|k|\le K_0$, $\sigma_k^h=0$ for $|k|>K_0$, $h_x=\frac12\sum_k\sigma_k^h(|a_k(x)|^2-1)$ and $\sigma^\circ=\sigma-\sigma^h$. Then $\sum_k\sigma_k^\circ=0$, $\sigma^\circ$ satisfies the same bounds (with other constants), and $\sum_k(\sigma_k^\circ)^2\le C(\|\psi^L\|^2+2^{-cL})$, since $s_L^2\le2(2K_0+1)\sum_{|k|\le K_0}\sigma_k^2+C2^{-cL}$.
(i) *The term $\int(J_2\psi_x^L-h_x)dx$.* Its variance is $\iint_{(R\Omega)^2}\Gamma(|x-y|)dxdy$, $\Gamma(D)=\frac12\sum_{k,l}\sigma_k^\circ\sigma_l^\circ J_{k-l}(D)^2$. For $D\le D_0:=4K_0^2/c_0$ we use $|\Gamma(D)|\le\Gamma(0)=\frac12\sum(\sigma_k^\circ)^2$. For $D\ge D_0$ let $K$ be the integer part of $\frac12\sqrt{c_0D}$ ($\ge K_0$). The terms with $|k|>K$ or $|l|>K$ are at most $C\mathsf T2^{-K/70}\leq C\mathsf T^2D^{-2}$ in total (if $c$ is small). In the others use (3.2); since $|\sum_{|k|\le K}\sigma_k^\circ|=|\sum_{|k|>K}\sigma^\circ_k|\le C2^{-K/70}$,
$$\Gamma(D)=\frac{\mathsf s^2}{2\pi D}\sin2D+O(L^2\mathsf T^2D^{-2}),\qquad\mathsf s=\sum_k(-1)^k\sigma_k^\circ,\ |\mathsf s|\le C\mathsf T\qquad(D\ge D_0).$$
The part $|x-y|\le D_0$ of the double integral is at most $CR^2L^4(\|\psi^L\|^2+2^{-cL})$. In the part $|x-y|>D_0$ the oscillating term gives at most $CR^2\mathsf T^2$ (polar coordinates around $x$; $R\Omega$ is convex, and $|\int_a^b\sin2r\,dr|\le1$), the error term at most $CR^2L^2\mathsf T^2(1+\log R)$. So $\|\int(J_2\psi_x^L-h_x)dx\|_2\le CR\big(L^2\|\psi^L\|+L^{3/2}(1+\log R)^{1/2}\|\psi^L\|+2^{-cL}(1+\log R)^{1/2}\big)$ with a new $c$.
(ii) *The term $\int(h_x-\frac{s_L}2(g(x)^2-1))dx=\frac{s_L}{2(2K_0+1)}\sum_{|k|\le K_0}\int_{R\Omega}(|a_k(x)|^2-|a_0(x)|^2)dx$.* By Lemma 6.1(b) (polarization), $\operatorname{Var}\int_{R\Omega}(|a_k|^2-|a_0|^2)dx=\iint\gamma_k(|x-y|)$ with $\gamma_k=3J_0^2+J_{2k}^2-4J_k^2$. For $D\ge D_k:=4(1+k^2)/c_0$, (3.2) gives $\gamma_k(D)=\frac{4-4(-1)^k}{\pi D}\sin2D+O((1+k^2)D^{-2})$, because $3+1-4=0$. For $D<D_k$ use $\int_{|y|<D_k}J_m^2\le CD_k$ (Lemma 3.1(e)). So the variance is at most $CR^2(1+k^2)(1+\log R)$, and the norm of the whole term is at most $C|s_L|RL(1+\log R)^{1/2}\le CR(1+\log R)^{1/2}(L^{3/2}\|\psi^L\|+2^{-cL})$.
Finally $(1+\log R)^{1/2}\le CR^{1/4}$. $\square$

---

## 7. The derivative of the density

Now the level varies, and we write $\psi^{L,\ell}$, $s_L(\ell)$, etc. Let $\mu_L(\ell)=\mathbb E\psi_0^{L,\ell}(g)$ and $M_L=\sum_{L'\le L}\mu_{L'}$. By the mass transport principle (all weights $w_\gamma^{L'}$ have total mass $1$ and are translation equivariant)
$$M_L(\ell)=\mathbb E\sum_\gamma\varsigma(\gamma)\,\chi(|\gamma|/L)\,\frac{|\gamma\cap[0,1]^2|}{|\gamma|}\ \uparrow\ \bar\nu(\ell):=\mathbb E\sum_\gamma\varsigma(\gamma)\frac{|\gamma\cap[0,1]^2|}{|\gamma|}\qquad(L\to\infty), \tag{7.1}$$
the sums over the level-$\ell$ curves of $g$. Moreover $\bar\nu=\nu_\star$: By (5.1), $\mathbb EN_\star(R,\ell)$ and $R^2|\Omega|\bar\nu(\ell)=\mathbb E\sum_\gamma\varsigma(\gamma)|\gamma\cap R\Omega|/|\gamma|$ differ by at most the mean number of level curves that meet $\partial(R\Omega)$. Those with $|\gamma|\le4$ are $O(R)$ in the mean by Lemma 4.2; the others have length at least $1$ in the $1$-neighbourhood of $\partial(R\Omega)$, so their number is $O(R)$ in the mean by Lemma 4.1.

**Lemma 7.1.** For every $L$, $s_L$ is continuous on $\mathbb R$, $s_L(0)=0$, $\mu_L$ is continuously differentiable on $\mathbb R\setminus\{0\}$, and $s_L(\ell)=-\ell\mu_L'(\ell)$ for $\ell\ne0$.

*Proof.* $\psi_0^{L,\ell'}(g)=\psi_0^{L,\ell}(g-\ell'+\ell)$. So Lemma 5.2 (with $u=g$, $u'=g-\ell'+\ell$; the bound $\|\psi_0^{L,\ell'}(g)\|_{5/2}\le C$ holds locally uniformly in $\ell'$) shows that $\ell\mapsto\psi_0^{L,\ell}(g)\in L^2$ is continuous. Hence the $\sigma_k^L(\ell)$ are continuous, and by Lemma 6.1(c), which is locally uniform in $\ell$, so is $s_L$. Let $\ell$ be in a compact set, $0<s\le\frac12$. The level-$\ell$ curves of $\sqrt{1+s}\,g$ are the level-$\ell/\sqrt{1+s}$ curves of $g$, with the same $\varsigma$, so $\mathbb E\psi_0^{L,\ell}(\sqrt{1+s}\,g)=\mu_L(\ell/\sqrt{1+s})$. Let $g'$ be an independent copy of $g$, $m\ge C_2L$, $u=g+\sqrt sg'$, $u'=g+\sqrt sg'^{\,0}_{\le m}$. $u$ has the law of $\sqrt{1+s}\,g$. Lemmas 4.1, 4.2 and 5.1(d) hold for $u'$ as well, with the same proof (its covariances and those of its derivatives are bounded, it is non-degenerate because of the independent summand $g$, and $\mathbb E|u'(y)|^2\le2I_0(2|\operatorname{Im}y|)$ on $\mathbb C^2$). By Lemma 5.2 and the remark after it, as in Corollary 5.3, $|\mathbb E\psi_0^{L,\ell}(u)-\mathbb E\psi_0^{L,\ell}(u')|\le C2^{-m/70}$. The law of $u'$ has the density $\varrho_s$ with respect to the law of $g$, where $\varrho_s$ is the product over the $2m+1$ real standard Gaussian coordinates of the modes $|k|\le m$ of the ratios of the densities of $N(0,1+s)$ and $N(0,1)$. The chaos components of $\varrho_s$ of orders $0,1,2$ are $1$, $0$, $\frac s2\sum_{|k|\le m}(|a_k(0)|^2-1)$, and $\|\varrho_s\|_2^2=(1-s^2)^{-(2m+1)/2}$; so $\|\varrho_s-1-\frac s2\sum_{|k|\le m}(|a_k(0)|^2-1)\|_2\le Cms^2$ if $ms^2\le1$. With $m=\lceil140\log_2\frac1s\rceil$ ($s$ small) and Lemma 6.1(c) we get
$$\mu_L\Big(\frac\ell{\sqrt{1+s}}\Big)=\mu_L(\ell)+\frac s2s_L(\ell)+O\big(s^2\log\tfrac1s\big)$$
uniformly for $\ell$ in compact sets. For $\ell=0$ this gives $s_L(0)=0$. For $\ell\neq0$ put $h=\ell-\ell/\sqrt{1+s}=\frac{\ell s}2+O(s^2)$: the difference quotients $(\mu_L(\ell)-\mu_L(\ell-h))/h$ converge to $-s_L(\ell)/\ell$ as $h\to0$, uniformly on compact subsets of $\mathbb R\setminus\{0\}$. A continuous function with this property and a continuous limit is continuously differentiable. $\square$

For $t\in\mathbb R$ let
$$\zeta_L(t)=\frac{\phi(t)}\pi\,\mathbb E\big[|\det\nabla^2g(0)|\,\mathbf 1\{|Z_0|>L\}\ \big|\ g(0)=t,\nabla g(0)=0\big],$$
where $\phi$ is the standard normal density (so $\phi(t)/\pi$ is the density of $(g(0),\nabla g(0))$ at $(t,0)$), $Z_0$ is the connected component of $\{g=t\}$ that contains $0$ and $|Z_0|\in[0,\infty]$ its length. By the Kac–Rice formula with marks and stationarity, $\int_{\ell_1}^{\ell_2}\zeta_L(t)dt$ is the mean number per unit area of the critical points $p$ of $g$ with $g(p)\in(\ell_1,\ell_2)$ whose component $Z_p$ of $\{g=g(p)\}$ is longer than $L$.

**Lemma 7.2.** Let $\ell_1<\ell_2$ and let $L<L'$ be powers of $2$. Then
$$|(M_{L'}-M_L)(\ell_2)-(M_{L'}-M_L)(\ell_1)|\le\int_{\ell_1}^{\ell_2}\Big(\frac CL+2\zeta_L(t)\Big)dt,\qquad|M_L(\ell_2)-M_L(\ell_1)|\le C(\ell_2-\ell_1),$$
with absolute constants $C$.

*Proof.* Let $\eta(s)=\chi(s/L')-\chi(s/L)$. So $0\le\eta\le1$, $\eta=0$ on $[0,L]$, and $\eta$ has the Lipschitz constant $\frac2L$. Let $r>0$ be large and $Y(t)=\sum_{\gamma\subset B_r}\varsigma(\gamma)\eta(|\gamma|)$, the sum over the level-$t$ curves of $g$ that are contained in $B_r=\{|x|<r\}$. As for (5.1), $\mathbb EY(t)=\pi r^2(M_{L'}-M_L)(t)+O_{L'}(r)$. Almost surely $g$ is a Morse function in a neighbourhood of $\overline{B_r}$, $g|_{\partial B_r}$ is a Morse function, the critical points of $g$ do not lie on $\partial B_r$, and all critical values of the two functions are distinct (Bulinskaya's lemma).

*Between critical values* the level curves in $B_r$ move smoothly with $t$, along $\nabla g/|\nabla g|^2$, and $|\frac d{dt}|\gamma_t||\le\int_{\gamma_t}\frac{|\nabla^2g|}{|\nabla g|^2}$, since the curvature of $\gamma_t$ is at most $|\nabla^2g|/|\nabla g|$ in modulus. By the coarea formula
$$\int_{\ell_1}^{\ell_2}|Y'(t)|dt\le\frac2L\int_{B_r}\frac{|\nabla^2g|}{|\nabla g|}\mathbf 1\{\ell_1<g<\ell_2\}\,dx ,$$
which is finite almost surely. Its mean is at most $\frac{C}Lr^2(\ell_2-\ell_1)$, because $\nabla g(x)$ is independent of $(g(x),\nabla^2g(x))$, $\mathbb E|\nabla g(x)|^{-1}<\infty$ and $\mathbb E[|\nabla^2g(x)|\mathbf 1\{\ell_1<g(x)<\ell_2\}]\le C(\ell_2-\ell_1)$.

*At a critical value* $t_0$ of $g$ at $p\in B_r$. If $p$ is a local extremum, a curve of length tending to $0$ appears or disappears; $\eta=0$ near $0$, so $Y$ has no jump. Let $p$ be a saddle point and $Z_p$ the component of $\{g=t_0\}$ through $p$. The other components of $\{g=t_0\}$ in $B_r$ cause no jump. If $Z_p$ is contained in $B_r$, it consists of two simple loops $o_1,o_2$ with the common point $p$, of lengths $l_1,l_2$. For $t$ on one side of $t_0$ the level curves near $Z_p$ are two curves close to $o_1$ and to $o_2$, on the other side one curve close to $o_1\cup o_2$; their lengths converge to $l_1$, $l_2$ and $l_1+l_2$. So the jump of $Y$ is $\pm(\varsigma_1\eta(l_1)+\varsigma_2\eta(l_2)-\varsigma_3\eta(l_1+l_2))$ with $\varsigma_i\in\{0,1\}$. Its modulus is at most $2$, and it is $0$ if $|Z_p|=l_1+l_2\le L$. If $Z_p$ is not contained in $B_r$, then only a loop $o\subset B_r$ of $Z_p$ through $p$ (there is at most one) gives rise to curves in $B_r$, on one side of $t_0$; the jump is at most $\eta(|o|)$ in modulus and vanishes if $|Z_p|\le L$. *At a critical value of $g|_{\partial B_r}$* one level curve in $\overline{B_r}$ touches $\partial B_r$, and $Y$ jumps by at most $1$. The mean number of critical points of $g|_{\partial B_r}$ with values in $(\ell_1,\ell_2)$ is at most $Cr(\ell_2-\ell_1)$ by the Kac–Rice formula.

Altogether $|\mathbb EY(\ell_2)-\mathbb EY(\ell_1)|\le\pi r^2\int_{\ell_1}^{\ell_2}(\frac CL+2\zeta_L(t))dt+Cr(\ell_2-\ell_1)$. Divide by $\pi r^2$ and let $r\to\infty$. The second claim is proved in the same way with $\eta=\chi(\cdot/L)$; now every critical point may cause a jump of at most $2$, and the density of the critical points with values in $(\ell_1,\ell_2)$ is at most $C(\ell_2-\ell_1)$. $\square$

**Lemma 7.3.** For every compact interval $I\subset\mathbb R\setminus\{0\}$, $\sup_{t\in I}\zeta_L(t)\to0$ as $L\to\infty$.

*Proof.* By the symmetry $g\mapsto-g$ let $I\subset(0,\infty)$, $t_0=\frac12\min I$. Let $V(x)=2J_1(|x|)\frac x{|x|}$. By linear regression $g=g(0)J_0(|x|)+\nabla g(0)\cdot V+G_0$, where $G_0$ is a Gaussian field independent of $(g(0),\nabla g(0))$ (note $\mathbb Eg(x)\nabla g(0)=J_1(|x|)\frac x{|x|}$ and $\operatorname{Cov}\nabla g(0)=\frac12\mathrm{Id}$). So, given $g(0)=t$ and $\nabla g(0)=0$, $g$ has the law of $g_t:=tJ_0(|x|)+G_0$.

*Claim: for $t>0$, $\tau>0$, almost surely all components of $\{g_t\ge\tau\}$ are bounded.* By S. Muirhead, A. Rivera, H. Vanneuville (Ann. Probab. 51 (2023) 1785–1829, Theorem 1.3, first part; the random plane wave satisfies its assumptions, Example 1.4 there), almost surely all components of $\{g\geq\tau/2\}$ are bounded. Since $(g(0),\nabla g(0))$ is independent of $G_0$ and has a positive density, for almost every $(a,v)\in\mathbb R\times\mathbb R^2$ almost surely all components of $\{aJ_0(|x|)+v\cdot V+G_0\ge\tau/2\}$ are bounded. Choose such $(a,v)$ with $|a-t|+2|v|\le\tau/2$. As $|J_0|\le1$ and $|V|\le2$, $\{g_t\ge\tau\}\subset\{aJ_0+v\cdot V+G_0\ge\tau/2\}$. This proves the claim.

Cover $I$ by finitely many intervals of length $\le t_0$ with midpoints $t_i\in I$. Let $U_i$ be the component of $\{g_{t_i}\ge t_0\}$ that contains $0$ (note $g_{t_i}(0)=t_i\ge2t_0$); it is almost surely bounded. Let $|t-t_i|\le\frac{t_0}2$, $t\in I$, and let $Z_0(t)$ be the component of $\{g_t=t\}$ that contains $0$. On $Z_0(t)$, $g_{t_i}\ge t-|t-t_i|\ge2t_0-\frac{t_0}2>t_0$. So $Z_0(t)\subset U_i$. Given $\delta>0$ choose $r$ with $\mathbb P(U_i\not\subset B_r)\le\delta$ for all $i$. Then for $t\in I$
$$\mathbb P(|Z_0(t)|>L)\le\delta+\frac1L\mathbb E\,\big|\{g_t=t\}\cap B_r\big| .$$
The last expectation is bounded by a constant $C(r,I)$: by the Kac–Rice formula it is $\int_{B_r}\mathbb E[|\nabla g_t(y)|\,|\,g_t(y)=t]\,\mathsf p_y(t)dy$, $\mathsf p_y$ the density of $g_t(y)$. Here $\operatorname{Var}g_t(y)=\operatorname{Var}G_0(y)=\sum_{|k|\ge2}J_k(|y|)^2\ge c(r)|y|^4$ for $0<|y|\le r$, so $\mathsf p_y\le C|y|^{-2}$. Since $G_0(0)=0$, $\nabla G_0(0)=0$, we have $\operatorname{Var}\nabla G_0(y)\le C|y|^2$, and the conditional mean of $\nabla g_t(y)$ is $t\nabla J_0(|y|)+\frac{\operatorname{Cov}(\nabla G_0(y),G_0(y))}{\operatorname{Var}G_0(y)}\,t\,(1-J_0(|y|))$, which is at most $C|y|+C\frac{|y|}{|y|^2}|y|^2$ in modulus. So the integrand is at most $C|y|\cdot|y|^{-2}$, which is integrable. Hence $\sup_{t\in I}\mathbb P(|Z_0(t)|>L)\to0$ as $L\to\infty$, and $\zeta_L(t)\le\big(\mathbb E|\det\nabla^2g_t(0)|^2\big)^{1/2}\mathbb P(|Z_0(t)|>L)^{1/2}$. $\square$

**Proposition 7.4.** $\nu_\star$ is continuously differentiable on $\mathbb R\setminus\{0\}$, and for $\ell\ne0$, $\sum_{L'\le L}s_{L'}(\ell)=-\ell M_L'(\ell)\to-\ell\nu_\star'(\ell)$ as $L\to\infty$. For $\ell=0$, $\sum_{L'\le L}s_{L'}(0)=0$.

*Proof.* By Lemmas 7.1–7.3, for a compact interval $I\subset\mathbb R\setminus\{0\}$ (with non-empty interior) and $\ell\in I$, $|M_{L'}'(\ell)-M_L'(\ell)|\le\frac CL+2\sup_I\zeta_L\to0$ as $L\to\infty$, uniformly in $L'>L$. So the continuous functions $M_L'$ converge uniformly on $I$, and $M_L\to\nu_\star$ by (7.1). $\square$

---

## 8. Proof of Theorem 1

(a) is Proposition 7.4. *(b)* Fix $\ell\in\mathbb R$, let $R$ be large and $L_1$ the power of $2$ with $L_1\le\sqrt R<2L_1$. By (5.1), $N_\star(R,\ell)=\sum_{L\le L_1}N_L+N_>$ with $N_L=\sum_{\gamma\subset R\Omega}\varsigma(\gamma)\chi_L(|\gamma|)$, $N_>=\sum_{\gamma\subset R\Omega}\varsigma(\gamma)(1-\chi(|\gamma|/L_1))$.

(i) A curve counted in $N_>$ has length $>L_1$, so its length is in $(\frac L2,L]$ for some $L\ge2L_1$. Hence $N_>\le\sum_{L\ge2L_1}\frac2L\Lambda_L(R\Omega)$ and $\|N_>\|_2\le\sum_{L\ge2L_1}\frac2L\,CR^2p_L\le CR^{3/2}\sup_{L>\sqrt R}p_L=o(R^{3/2})$ by Lemma 5.1(b).

(ii) Let $\tilde N_L=\int_{R\Omega}\psi_x^L(g)dx$. $|N_L-\tilde N_L|$ is at most the number of level curves $\gamma$ with $\chi_L(|\gamma|)>0$ in the $2L$-neighbourhood of $\partial(R\Omega)$, which is covered by $CRL$ unit discs. For $L\ge2$ this number is at most $\frac2L$ times the length of the level lines there, so $\|N_L-\tilde N_L\|_2\le CR$ by Lemma 4.1; for $L=1$ by Lemma 4.2. The sum over $L\le L_1$ is $O(R\log R)$.

(iii) By Proposition 6.2 and Lemma 5.1(c),
$$\Big\|\sum_{L\le L_1}(\tilde N_L-\mathbb E\tilde N_L)-\frac12\Big(\sum_{L\le L_1}s_L(\ell)\Big)\int_{R\Omega}(g^2-1)dx\Big\|_2\le CR\sum_{2\le L\le L_1}\big(L+L^{1/2}R^{1/4}\big)p_L+CR^{5/4}.$$
With $L=2^{-i}L_1$ the right side is at most $CR^{3/2}\sum_{i\ge0}2^{-i/2}p_{2^{-i}L_1}+CR^{5/4}$ ($p_L:=0$ for $L<1$), which is $o(R^{3/2})$ by dominated convergence, since $p_L\le C$ and $p_L\to0$.

By (3.2) and convexity of $R\Omega$ (as in the proof of Proposition 6.2),
$$\operatorname{Var}\int_{R\Omega}(g^2-1)dx=2\iint_{(R\Omega)^2}J_0(|x-y|)^2dxdy=\frac2\pi\iint_{(R\Omega)^2}\frac{dxdy}{|x-y|}+O(R^2\log R)=4\mathcal I(\Omega)R^3+O(R^2\log R). \tag{8.1}$$
By Proposition 7.4, $\frac12\sum_{L\le L_1}s_L(\ell)\to c_\star(\ell)$. This and (i)–(iii) prove (b). *(c)* follows from (b) and (8.1): the limit is $4\mathcal I(\Omega)c_\star(\ell)^2=\mathcal I(\Omega)\ell^2\nu_\star'(\ell)^2$. For the unit disc $\iint|x-y|^{-1}dxdy=\frac{16\pi}3$ (the electrostatic energy of a uniformly charged disc).

*(d)* By (b) it is enough to show that $R^{-3/2}\int_{R\Omega}(g^2-1)dx$ converges in law to $N(0,4\mathcal I(\Omega))$. The quadratic form $h\mapsto\int_{R\Omega}h^2dx$ on the real part of $\mathcal H$ is of trace class with trace $R^2|\Omega|$; let $\tau_1\ge\tau_2\ge\dots\geq0$ be its eigenvalues. Diagonalizing, $\int_{R\Omega}(g^2-1)dx=\sum_i\tau_i(\zeta_i^2-1)$ in $L^2$ with independent standard normal $\zeta_i$. By Lemma 3.1(e), $\tau_1\le CR$, and $\sum_i\tau_i^2=\frac12\operatorname{Var}\int_{R\Omega}(g^2-1)\sim2\mathcal I(\Omega)R^3$. So $\tau_1^2/\sum_i\tau_i^2\to0$, and the central limit theorem follows from Lyapunov's condition. $\square$


---

## 9. Remarks (not part of the claims)

**9.1. The nodal level.** At $\ell=0$ Theorem 1 gives only $\operatorname{Var}N_\star(R,0)=o(R^3)$; for $\star=LS$ this is Theorem B of `targets/nodal-variance-cubic/constructor_A.md`. For the components of bounded size the order is $R^2\log R$ or smaller (`targets/nodal-small-components-clt/`, for spherical harmonics).

**9.2. Random spherical harmonics.** The same proof should give for $f_n$ and $\ell\ne0$ that $\operatorname{Var}N(f_n,\ell)\sim4\pi^2\ell^2\nu_{LS}'(\ell)^2n^3$, with a central limit theorem if $\nu_{LS}'(\ell)\neq0$. There $J_2N$ is exactly $\beta_n(|f_n|^2-2n-1)$, by irreducibility. The estimates for components of size up to $\sqrt n$ then need the local convergence of $f_n$ to $g$ together with the boundedness of the level lines of $g$. This is not written out and not claimed.

**9.3. Universality class.** L. Gass, G. Peccati, M. Stecconi (arXiv:2606.07842v3, December 2026) show that many local observables of the random plane wave (squared field, critical points, geometry of level and excursion sets at non-zero levels), after centering and normalization, converge as random distributions to one fractional Gaussian field. By Theorem 1(b), applied to all convex $\Omega$ at once, the component counts at the levels with $\nu_\star'(\ell)\ne0$ behave in the same way at the scale $R^{3/2}$, although they are not local.

**9.4. Numerical check [numerical].** Monte Carlo for excursion sets in the disc of radius $R=40$, 600 samples (`code_A/level_counts_mc.py`, output `code_A/mc_R40.txt`): slope of the regression of $N_{ES}(R,\ell)$ on $\int_{B_R}(g^2-1)$, and the prediction $c_{ES}(\ell)=-\frac\ell2\nu_{ES}'(\ell)$ with $\nu'_{ES}$ from finite differences of the simulated mean density:

| $\ell$ | $0$ | $0.25$ | $0.5$ | $0.75$ | $1$ | $1.5$ | $2$ |
|---|---|---|---|---|---|---|---|
| slope, $\times10^{-3}$ | $0.1\pm0.2$ | $-2.5\pm0.3$ | $-4.4\pm0.3$ | $-3.6\pm0.2$ | $0.1\pm0.2$ | $9.2\pm0.3$ | $12.4\pm0.2$ |
| $-\frac\ell2\nu_{ES}'(\ell)$, $\times10^{-3}$ | $0$ | $-2.7$ | $-5.1$ | $-4.2$ | $-0.8$ | $8.6$ | $12.2$ |

The variance of $\int_{B_R}(g^2-1)$ divided by $R^3$ was $10.4$ (limit $\frac{32}3=10.67$). The correlation of the count with this integral was $0.93$ at $\ell=2$ and $0.02$ at $\ell=0$ and near $\ell=1$, where $\nu_{ES}'$ almost vanishes. This supports the sign and the constants; it is not used in the proof.

## 10. Match with the sheet, literature, novelty

*N225, Question 2* asks for the asymptotics of the variance of the number of components of the zero set; the sheet also treats the levels $\ell\ne0$ of the random plane wave, where it records $cR^3\le\operatorname{Var}\le C_\gamma R^{10/3+\gamma}$ and asks for the order. Theorem 1 gives the exact asymptotics for every $\ell\neq0$ with $\nu_\star'(\ell)\ne0$, and $o(R^3)$ at the remaining levels. No exponential concentration is claimed; the question on the sheet about the upper tail at speed $R$ stays open.

*Comparison with the questions in* D. Beliaev, M. McAuley, S. Muirhead, *Fluctuations of the number of excursion sets of planar Gaussian fields*, Probab. Math. Phys. 3 (2022) 105–144, arXiv:1908.10708. (Conjecture 2.22, last sentence) for the random plane wave there should be a finite set $\mathcal L$ of levels such that $\operatorname{Var}N(R,\ell)\sim c_{var}(\ell)\,\mathrm{Area}^{3/2}R^3$ with $c_{var}(\ell)>0$ for $\ell\notin\mathcal L$, and $\operatorname{Var}\ll R^3$ for $\ell\in\mathcal L$: true with $\mathcal L=\{0\}\cup\{\ell\ne0:\nu_\star'(\ell)=0\}$; finiteness of $\mathcal L$ is not proved here. The constant depends on the shape of the domain, through $\mathcal I(\Omega)$. (Question 2.23(2)) $\mathcal L$ is exactly the set of critical points of the density together with $0$. (Question 2.24) $c_{var}(\ell)$ is proportional to $(\ell\nu_\star'(\ell))^2$: yes. (Question 2.25) asymptotic normality: yes for $\ell\notin\mathcal L$. (Question 2.26) the order at level $0$: only $o(R^3)$ is shown.

*What was known.* The lower bound $cR^3$ under a condition on Dini derivatives (loc. cit., Theorem 2.15); the upper bound $cR^{7/2}$ (D. Beliaev, M. McAuley, S. Muirhead, Ann. Inst. H. Poincaré Probab. Stat. 61 (2025) 713–745, Corollary 2) and $C_\gamma R^{10/3+\gamma}$ (this project). Differentiability of the densities was known under decay of arm probabilities (Electron. J. Probab. 25 (2020), no. 93), which was not available for the plane wave as far as we know. For local functionals (length, area, Euler characteristic, critical points) the analogues of (b)–(d) are known: V. Cammarota, D. Marinucci, I. Wigman (spherical harmonics), L. Gass (arXiv:2501.07356), L. Gass, G. Peccati, M. Stecconi (arXiv:2606.07842). In the introduction of the 2025 paper of Beliaev, McAuley and Muirhead: "one might expect that for the monochromatic random wave the variance has super-volume scaling … for most levels … Again it is unclear whether a CLT holds in this case."

*New as far as we can tell:* Theorem 1. *Searches* (22 December 2026): full texts of arXiv:1908.10708, 2010.11770, 2303.07823, 2601.04002, 2501.07356, 2606.07842; the searches of `catalog/recheck/sweep2_C2.md` for N088, N093, N096, N225 (21 December 2026).

## 11. Steps an auditor should attack hardest

1. Lemma 7.2: the analysis of the jumps at saddle points, for both counts, including components that leave the disc $B_r$, and the use of the *length* (not the diameter) as size, which makes the smooth part of the derivative integrable.
2. Lemma 7.3: the transfer of the theorem of Muirhead, Rivera and Vanneuville to the field conditioned to have a critical point at height $t$, and the uniformity in $t\in I$.
3. Lemma 7.1: the identity $s_L(\ell)=-\ell\mu_L'(\ell)$ and its sign.
4. Proposition 6.2: the second chaos; the comparison of $\int(|a_k|^2-|a_0|^2)$ with $0$; the uniformity in $L\le\sqrt R$.
5. Lemma 5.1(b): $\sum p_L^2<\infty$, which gives $o(L)$ curves of length $\approx L$ in a disc of radius $L$. This does not use the boundedness of the level lines.
6. Lemma 4.2: moments of order $\frac52$ of the number of small level curves (no Faber–Krahn bound for islands).
7. The constants: $\mathcal I(\text{disc})=\frac83$, and (8.1).

## 12. Proposed text for the sheet N225

```latex
\begin{quote}
\textbf{Theorem (Q2, random plane wave, levels $\ell\ne0$).} Let $F$ be the random plane wave, $\mathbb E F(x)F(y)=J_0(|x-y|)$, let
$\Omega$ be a bounded convex open set, and let $N(R,\ell)$ be the number of components of $\{F=\ell\}$, or of $\{F\ge\ell\}$, contained in
$R\Omega$, with mean density $\nu(\ell)$ per unit area. Then $\nu$ is continuously differentiable on $\mathbb R\setminus\{0\}$, and for
$\ell\neq0$, as $R\to\infty$,
\[
N(R,\ell)-\mathbb EN(R,\ell)=-\frac{\ell\,\nu'(\ell)}2\int_{R\Omega}(F^2-1)\,dx+o_{L^2}(R^{3/2}),\qquad
\frac{\operatorname{Var}N(R,\ell)}{R^3}\to\frac{\ell^2\nu'(\ell)^2}{2\pi}\iint_{\Omega\times\Omega}\frac{dx\,dy}{|x-y|}.
\]
For the unit disc the limit is $\frac83\ell^2\nu'(\ell)^2$. If $\nu'(\ell)\ne0$, then $N(R,\ell)$ is asymptotically normal. At $\ell=0$,
$\operatorname{Var}N(R,0)=o(R^3)$.
\end{quote}
\noindent This proves Conjecture~2.22 of \cite{BMM22} for the random plane wave, except for the finiteness of the exceptional set of levels,
which is $\{0\}\cup\{\nu'=0\}$, and answers Questions~2.24 and~2.25 there (yes, for the levels outside this set). By \cite{BMM20,BMM22},
$\nu'(\ell)\ne0$ for $\{F\ge\ell\}$ if $\ell\in(-\infty,0)\cup(0,0.87)\cup[1,\infty)$ and for $\{F=\ell\}$ if $|\ell|\ge1$.
\emph{Mechanism.} The level curves are split by length, $L=1,2,4,\dots$. The part of size $L\le\sqrt R$ depends locally on about $L$
Fourier--Bessel modes, so its chaoses of order $\ge3$ contribute $o(R^{3/2})$ to the standard deviation. The second chaos is a multiple of
$\int(F^2-1)$ up to $o(R^{3/2})$; the coefficients sum up to $-\frac12\ell\nu'(\ell)$ by scaling, and the sum converges by the Kac--Rice formula
for saddle points with long level components and the boundedness of the level lines at $\ell\ne0$ \cite{MRV23}.
\emph{Open:} the order of the variance at the exceptional levels, in particular at the nodal level.
```

---

## 13. Errata after the audit (22 December 2026)

The text above is the audited version (md5 fc31c18348da9b2bc235ded221273866). F = item of `audit_hostile_A.md`, R = found while recording. No proof changes. These corrections replace the sentences in question, also in Section 12; the text on the sheet N225 is a new one.

- **E1 (F1).** *Theorem 1 (a) follows from published results.* D. Beliaev, M. McAuley, S. Muirhead, Electron. J. Probab. 25 (2020), no. 93, Theorem 2.11: if for all $\ell\in(a,b)$ the field conditioned to have a saddle point at the origin at height $\ell$ has almost surely no infinite four-arm saddle there, then $\nu_{ES}$ and $\nu_{LS}$ are continuously differentiable on $(a,b)$. For the plane wave and $\ell\ne0$ this hypothesis follows from Theorem 1.3 of Muirhead, Rivera and Vanneuville (2023) by the argument of Lemma 7.3. The sentence of Section 10 that differentiability was known under decay of arm probabilities describes only Theorem 2.10 of the 2020 paper. In "New as far as we can tell: Theorem 1" read "Theorem 1 (b)–(d)"; we did not find (a) stated.
- **E2 (F2).** *Conjecture 2.22 of the 2022 paper.* It is stated for rectangles $D$ and with the factor $\mathrm{Area}(D)^{3/2}$. By Theorem 1 (c) the constant is $\mathcal I(D)\,\ell^2\nu_\star'(\ell)^2$, and $\mathcal I(D)$ depends on the shape: for rectangles of area $1$ it is $0.473$ (square), $0.423$ (ratio of the sides $4$), $0.317$ (ratio $16$). So this factor is right only for similar domains. The conjecture also says that the exceptional set is finite; this is not proved here.
- **E3 (F3).** *Credit for the mechanism.* That the second chaos is the derivative in the direction of scaling, and that it dominates, is the known explanation of Berry's cancellation for local functionals; for the Euler characteristic on squares the exact asymptotics of the variance and a central limit theorem are in E. Di Bernardino, R. Shevchenko, A. P. Todino (arXiv:2406.01725, Theorem 1.1). For non-local functionals there are two precedents: M. McAuley, S. Muirhead (arXiv:2501.14707, Theorem 1.4) prove $\operatorname{Var}N_R(\ell)\sim\beta\mu'(\ell)^2R^{d+2}$ for the clusters of the Gaussian free field on $\mathbb Z^d$, $d\ge3$, by chaos expansion; L. Gass, D. Marinucci, G. Peccati, F. Pistolato, M. Stecconi (arXiv:2512.17076, Corollary 2.20) prove that the first and the second chaos of Betti numbers vanish for spherical harmonics of unit norm. New here: the splitting by length up to $\sqrt R$, which controls the higher chaoses of a non-local functional of a field with correlations of order $|x|^{-1/2}$.
- **E4 (F4).** *Match with N225.* Question 2 of the source asks for the variance of the number of components of the *zero set*. At $\ell=0$ Theorem 1 gives only $o(R^3)$, so N225 stays partial.
- **E5 (F5).** *Superseded statements of the sheet.* The bound $C_\gamma R^{10/3+\gamma}$ in its items (2) and (6), the display with $cR^3$ and $C_\gamma R^{10/3+\gamma}$ in (6), and the sentences on the exponent $\frac{10}3$ in the head line, in "Previous results" and in "What remains" are replaced. The concentration statements (1), (5), (7) are not affected.
- **E6 (F6).** Section 9.4: the finite differences of the simulated mean density have a bias of order $1/R$, because the mean count was not corrected for the boundary. At $\ell=1$ the value of $-\frac\ell2\nu_{ES}'$ in the table has the wrong sign: by Proposition 2.20 of the 2020 paper and (a), $\nu_{ES}'(1)<0$.
- **E7 (R).** Section 1, comment (i), and Section 12: Proposition 2.20 of the 2020 paper includes the level $0.87$. So $\nu_{ES}'(\ell)\neq0$ for $\ell\in(-\infty,0)\cup(0,0.87]\cup[1,\infty)$. (The interval with $0.87$ excluded is the one quoted in Corollary 2.17 of the 2022 paper.)
- **E8 (R).** *Second proof, second form of the constant.* `blind_reconstruction_A.md` proves Theorem 1 in a different way and gives $c_\star(\ell)=\frac\ell2p_\star(\ell)$ for all $\ell$, including $\ell=0$, where $p_\star(\ell)$ is the density, per unit area and height, of the critical points at height $\ell$, each counted with the change of the count when the critical value increases through $\ell$; $p_\star=-\nu_\star'$ off $0$. The formula for $\nu_\star'$ is that of the 2020 paper (Theorem 2.10 there). It also shows directly that $\operatorname{Var}N_\star(R,\ell)\le CR^3$ at every level, by the restriction estimate for the circle.
