Curated by Paata Ivanisvili

# N181: backward uniqueness fails for $C^\infty$ and Gevrey nonlinearities (constructor A)

Problem: N181 (F. Nazarov, K. Zumbrun, Kinet. Relat. Models 15 (2022), Section 5, second paragraph; arXiv:2203.14862, p. 18).
Started 19:15 PT, Monday 21 December 2026. Main text finished: see `MAIN_READY.txt`. Later additions are in `constructor_A2.md`.

**Status: PROVED** (audit pending). For every $\gamma\in(0,\frac14]$ and every $s>1$ there are a compact, injective, positive self-adjoint operator $A$ on $\ell^2$ and a map
$G\in C^\infty(\ell^2;\ell^2)$, Gevrey of order $s$ with uniform constants, with $G(0)=0$, $\sup\|DG\|\le\gamma$ and all derivatives bounded, such that $\frac{d}{dt}(Ax)=-x+G(x)$ has two bounded
$C^\infty$ solutions on $[0,\infty)$ which coincide for $t\ge t_*$ and are different at every $t\in[0,t_*)$. So the answer to the question of Nazarov and Zumbrun is **negative** under their
condition (1.2). The linear version (a $C^\infty$, Gevrey, non-self-adjoint coupling $P(t)$ with $\sup\|P\|\le\gamma$) also fails, and this gives a negative answer to Problem 3.4 of Lions and
Malgrange (1960) on parabolic equations with non-symmetric coercive forms (Corollary 4).
*Not claimed:* that this happens for every $A$; anything about $DG$ symmetric; anything about the Boltzmann nonlinearity (which is quadratic, hence analytic, and for which
backward uniqueness of small solutions is known, see the sheet); that the mechanism is new. The mechanism (nilpotent blocks, slow decay first and fast decay later, an exponentially small coupling
to the next block, infinitely many steps in finite time) is due to A. Pliś (1960), see Section 6.

The sketch of the coordinator is correct. No step had to be repaired; small changes: one Cauchy estimate on discs of radius comparable with the switching time replaces the finer
estimate of $e^{D}$, and the windows of the cut-offs were moved so that all cut-offs of a block live where its state is good.

---

## 1. Claims

**Setting.** $H$ is a separable real Hilbert space, $A$ a bounded self-adjoint operator on $H$, and

$$\tfrac{d}{dt}(Ax)=-x+G(x),\qquad t>0. \tag{1.1}$$

$$G\in C^\infty(H;H),\quad G(0)=0,\quad \sup_x\|D_xG\|\le\tfrac14,\quad \sup_x\|D_x^mG\|<\infty\ \text{ for every }m\ge1. \tag{1.2}$$

$\mathcal L(H)$ carries the operator norm; norms of multilinear maps are the usual ones.

> **Theorem 1 (linear, smooth coupling).** For every $\gamma>0$ there are a bounded, injective, positive self-adjoint operator $A$ on $\ell^2$, a map $P\in C^\infty(\mathbb R;\mathcal L(\ell^2))$, constant
> outside a compact interval, with $\sup_t\|P(t)\|\le\gamma$, a time $t_*>0$ and a function $e\in C^\infty([0,\infty);\ell^2)$, bounded with all its derivatives, such that
> $$(Ae)'=-(I-P(t))e\ \text{ on }[0,\infty),\qquad e(t)\ne0\ \ (0\le t<t_*),\qquad e(t)=0\ \ (t\ge t_*).$$
>
> **Theorem 2 (the question).** For every $\gamma\in(0,\frac14]$ there are a bounded, injective, positive self-adjoint operator $A$ on $\ell^2$ and a map $G\in C^\infty(\ell^2;\ell^2)$ with $G(0)=0$,
> $\sup\|DG\|\le\gamma$ and $\sup\|D^mG\|<\infty$ for every $m\ge1$, for which (1.1) has two bounded $C^\infty$ solutions $x_1,x_2$ on $[0,\infty)$, both in $H^1((0,\infty);\ell^2)$ and exponentially decaying,
> with $x_1(t)=x_2(t)$ for $t\ge t_*$ and $x_1(t)\ne x_2(t)$ for $0\le t<t_*$.
>
> **Theorem 3 (Gevrey classes).** For every $s>1$ the maps $P$ and $G$ in Theorems 1 and 2 can be chosen so that, with some constant $C$,
> $\|P^{(m)}(t)\|\le C^{m+1}(m!)^s$ for all $t\in\mathbb R$, $m\ge0$, and $\|D^mG(x)\|\le C^{m+1}(m!)^s$ for all $x$, $m\ge1$.
>
> **Corollary 4 (Problem 3.4 of Lions and Malgrange; addition to the blind statements).** For all $\gamma\in(0,1)$ and $s>1$ there are Hilbert spaces $V\subset H$, with dense and compact embedding, bounded bilinear forms
> $a(t;\cdot,\cdot)$ on $V$ $(t\in\mathbb R)$, Gevrey of order $s$ (in particular $C^\infty$) in $t$ in the norm of bounded bilinear forms, with
> $|a(t;v,w)-\langle v,w\rangle_V|\le\gamma\|v\|_V\|w\|_V$ (so $a(t;v,v)\ge(1-\gamma)\|v\|_V^2$), and a function $w\in C^\infty([0,\infty);V)$ with
> $\langle w'(t),\psi\rangle_H+a(t;w(t),\psi)=0$ for all $\psi\in V$, $t\ge0$, such that $w(t)\neq0$ for $0\le t<t_*$ and $w(t)=0$ for $t\ge t_*$.

In all statements the operator $A$ that we construct is compact.

## 2. Claim ledger

| Claim | Tag | Where |
|---|---|---|
| Theorem 1 | [proved] | §3.8 |
| Theorem 2 | [proved] | §3.9 |
| Theorem 3 | [proved] | §3.8 for $P$, §3.9 for $G$ |
| Corollary 4 | [proved] | §3.10 |
| Remarks 3.11 (small solutions, any $t_*$, Schatten classes) | [proved], one line each | §3.11 |
| Truncated example satisfies the equation, $\|R\|\le e^{-d_k/4}$ | [numerical], a check only, not used | §4 |
| Which other $A$, sharp classes, symmetric $DG$ | not treated here, see `constructor_A2.md` | |

---

## 3. Proofs

### 3.1 Conventions and three elementary lemmas

For $u,\phi$ in a Hilbert space $u\otimes\phi$ is the operator $x\mapsto\langle x,\phi\rangle u$; its norm is $|u||\phi|$. $0^0=1$. $\|f\|_\infty$ is the supremum of the norm over the domain of $f$.

**Lemma A (Gevrey step functions).** For every $s'>1$ there are a nondecreasing $h\in C^\infty(\mathbb R)$ and $C_h\ge1$ with $h=0$ on $(-\infty,0]$, $h=1$ on $[1,\infty)$ and
$|h^{(m)}(x)|\le C_h^{m+1}(m!)^{s'}$ for all $x\in\mathbb R$, $m\ge0$.

*Proof.* Let $a=1/(s'-1)$ and $g_0(x)=\exp(-x^{-a})$ for $x>0$, $g_0(x)=0$ for $x\le0$. The function $z^{-a}$ (principal branch) is holomorphic in $\operatorname{Re}z>0$ and $z^{-a}/x^{-a}=(z/x)^{-a}\to1$
as $z/x\to1$. So there is $\varepsilon=\varepsilon(a)\in(0,1)$ with $\operatorname{Re}z^{-a}\ge\frac12x^{-a}$ for $x>0$, $|z-x|\le\varepsilon x$. Cauchy's estimate on this disc gives, for $m\ge1$,
$$|g_0^{(m)}(x)|\le m!\,(\varepsilon x)^{-m}e^{-\frac12x^{-a}}\le m!\,\varepsilon^{-m}\sup_{y>0}y^{m/a}e^{-y/2}=m!\,\varepsilon^{-m}\Bigl(\frac{2m}{ae}\Bigr)^{m/a}\le K^{m+1}(m!)^{1+1/a}=K^{m+1}(m!)^{s'},$$
since $(m/e)^m\le m!$. In particular all derivatives tend to $0$ as $x\to0+$, so $g_0\in C^\infty(\mathbb R)$ and the bound holds on $\mathbb R$. By Leibniz' rule and
$\binom mj(j!(m-j)!)^{s'}\le(m!)^{s'}$ the function $g(x)=g_0(x)g_0(1-x)$ satisfies the same kind of bound; it is $\ge0$, not identically zero, and supported in $[0,1]$. Put $h(x)=\int_{-\infty}^xg/\int_{\mathbb R}g$. $\square$

**Lemma B (composition).** Let $s\ge1$, let $X$ be a Banach space, $I,J\subset\mathbb R$ intervals, $f\in C^\infty(I;X)$ with $\|f^{(k)}\|_\infty\le KB^k(k!)^s$ for all $k\ge0$, $g\in C^\infty(J;I)$, and suppose that at a point $y\in J$
one has $|g^{(j)}(y)|\le A_1B_1^jj!$ for all $j\ge1$. Then $\|(f\circ g)^{(m)}(y)\|\le K\,(B_1(1+A_1B))^m(m!)^s$ for all $m\ge0$.

*Proof.* The case $m=0$ is trivial. For $m\ge1$ Faà di Bruno's formula reads
$$(f\circ g)^{(m)}(y)=\sum_{k=1}^m f^{(k)}(g(y))\,\frac{m!}{k!}\sum_{j_1+\dots+j_k=m,\ j_i\ge1}\ \prod_{i=1}^k\frac{g^{(j_i)}(y)}{j_i!}.$$
There are $\binom{m-1}{k-1}$ tuples in the inner sum and each product is at most $A_1^kB_1^m$. So the norm is at most
$K m!\,B_1^m\sum_{k=1}^m(k!)^{s-1}\binom{m-1}{k-1}(A_1B)^k\le K(m!)^sB_1^m\,A_1B(1+A_1B)^{m-1}$. $\square$

**Lemma C (Hermite quotients).** Let $d\ge1$, $L=64d$, $F(\varsigma)=e^{-\varsigma^2/(2L)}$ and, for $0\le i\le d$, $Q_i=F^{(i)}/F$. Then $Q_i$ is a polynomial of degree $i$ and, for all complex $\varsigma$,
$$|Q_i(\varsigma)|\le\Bigl(\frac{|\varsigma|}L+\sqrt{\frac iL}\Bigr)^i\le\Bigl(\frac{|\varsigma|}L+\frac18\Bigr)^i .$$

*Proof.* Let $Z$ be a standard Gaussian variable. For complex $\varsigma,\xi$, since $\mathbb E\,e^{\mathrm i\xi Z/\sqrt L}=e^{-\xi^2/(2L)}$,
$$\sum_{i\ge0}\frac{\xi^i}{i!}Q_i(\varsigma)=\frac{F(\varsigma+\xi)}{F(\varsigma)}=e^{-\varsigma\xi/L-\xi^2/(2L)}=\mathbb E\exp\Bigl(\xi\Bigl(-\frac{\varsigma}L+\frac{\mathrm iZ}{\sqrt L}\Bigr)\Bigr).$$
The expectation and the exponential series may be exchanged because $\mathbb E\exp(|\xi|(|\varsigma|/L+|Z|/\sqrt L))<\infty$. Hence $Q_i(\varsigma)=\mathbb E\bigl(-\frac{\varsigma}L+\frac{\mathrm iZ}{\sqrt L}\bigr)^i$, a polynomial of degree $i$. For $i\ge1$
Minkowski's inequality in $L^i$ of the probability space gives $|Q_i(\varsigma)|^{1/i}\le\frac{|\varsigma|}L+L^{-1/2}(\mathbb E|Z|^i)^{1/i}$. If $i$ is even, $\mathbb E Z^i=1\cdot3\cdots(i-1)\le i^{i/2}$. If $i$ is odd,
$(\mathbb E|Z|^i)^{1/i}\le(\mathbb EZ^{i+1})^{1/(i+1)}=(1\cdot3\cdots i)^{1/(i+1)}\le\sqrt i$, because the product has $(i+1)/2$ factors. So $(\mathbb E|Z|^i)^{1/i}\le\sqrt i$. Finally $i/L\le d/L=\frac1{64}$. $\square$

### 3.2 One block

Fix $c\in(0,\frac18]$. Let $E$ be a Hilbert space with orthonormal basis $\phi_1,\dots,\phi_d$, and let $S$ be the shift $S\phi_j=\phi_{j+1}$ $(j<d)$, $S\phi_d=0$. Let $\mu>0$, $\tau\in\mathbb R$, $L=64d$,
$T=L/(c\mu)$, $\varsigma(t)=c\mu(t-\tau)$, so that $\varsigma(t)/L=(t-\tau)/T$. With $F,Q_i$ from Lemma C put
$$\ell(t)=e^{-\mu(t-\tau)}F(\varsigma(t)),\qquad \hat v(t)=\sum_{j=1}^dQ_{d-j}(\varsigma(t))\,\phi_j,\qquad v=\ell\hat v .$$

**Lemma D.**
(a) $\mu^{-1}v'=-(I-cS)v+c\,Q_d(\varsigma(t))\,\ell\,\phi_1$ and $\langle v,\phi_d\rangle=\ell>0$.
(b) $-\ell'/\ell=\rho(t):=\mu\bigl(1+c\frac{t-\tau}T\bigr)$.
(c) For real $t$ with $|t-\tau|\le\frac12T$ and all $m\ge0$: $\ \|\hat v^{(m)}(t)\|\le2\,m!\,(8/T)^m$ and $|\partial_t^m[Q_d(\varsigma(t))]|\le m!\,(8/T)^m(\frac34)^d$.

*Proof.* (a) $v=e^{-\mu(t-\tau)}\sum_{j=1}^dF^{(d-j)}(\varsigma)\phi_j$ and $\varsigma'=c\mu$, so
$\mu^{-1}v'=-v+c\,e^{-\mu(t-\tau)}\sum_{j=1}^dF^{(d-j+1)}(\varsigma)\phi_j$. The terms with $j\ge2$ are $cSv$, because $Sv=e^{-\mu(t-\tau)}\sum_{j=1}^{d-1}F^{(d-j)}(\varsigma)\phi_{j+1}$. The term with $j=1$ is
$c\,e^{-\mu(t-\tau)}F^{(d)}(\varsigma)\phi_1=c\,Q_d(\varsigma)\ell\phi_1$. Since $Q_0=1$, $\langle v,\phi_d\rangle=\ell$.
(b) $\log\ell=-\mu(t-\tau)-\varsigma^2/(2L)$ has derivative $-\mu-c\mu\varsigma/L$.
(c) For complex $z$ with $|z-t|\le T/8$ we have $|\varsigma(z)|/L=|z-\tau|/T\le\frac58$, so $|Q_i(\varsigma(z))|\le(\frac34)^i$ by Lemma C. Cauchy's estimate gives $|\partial^m_tQ_i(\varsigma(t))|\le m!(8/T)^m(\frac34)^i$ for $0\le i\le d$,
and $\sum_{i\ge0}(\frac34)^{2i}=\frac{16}7<4$. $\square$

### 3.3 Parameters and timeline

Fix $\alpha\in(0,1)$ and put, for all integers $k\ge0$,
$$q=1+\frac c8,\quad \mu_k=q^k,\quad d_k=\lceil\mu_k^\alpha\rceil,\quad L_k=64d_k,\quad T_k=\frac{L_k}{c\mu_k},\quad \theta_k=\tfrac18\min(T_k,T_{k+1}),\quad N_k=\mu_k^{1-\alpha}.$$
Then $1\le d_k\le d_{k+1}$ and $\mu_k^\alpha\le d_k\le2\mu_k^\alpha$. Consequently $T_{k+1}\ge T_k/q$, $\sum_kT_k\le\frac{128}c\sum_kq^{-(1-\alpha)k}<\infty$, and
$$\frac{8}{T_k},\ \frac8{T_{k+1}},\ \frac1{\theta_{k-1}},\ \frac1{\theta_k}\ \le\ N_k\quad(k\ge1),\qquad \theta_k\ge\frac{T_k}{8q},\qquad c\,\mu_k\theta_k\ge\frac{L_k}{8q}=\frac{8d_k}q . \tag{3.1}$$
(Indeed $\frac8{T_j}=\frac{c\mu_j}{8d_j}\le\frac c8\mu_j^{1-\alpha}$ for all $j$, and $\frac c8\mu_{k+1}^{1-\alpha}\le\frac{cq}8\mu_k^{1-\alpha}\le N_k$; and $\frac1{\theta_k}=\max(\frac8{T_k},\frac8{T_{k+1}})$.)

Let $k_0\ge1$ be an integer (chosen at the end). Put $\tau_{k_0}=0$ and, for $k\ge k_0$,
$$\tau_{k+1}=\tau_k+\tfrac38(T_k+T_{k+1}),\qquad \sigma_k=\tau_k+\tfrac38T_k=\tau_{k+1}-\tfrac38T_{k+1},\qquad \sigma_{k_0-1}=-\tfrac38T_{k_0}.$$
So $\sigma_k-\sigma_{k-1}=\frac34T_k$ for all $k\ge k_0$, $\sigma_{k_0-1}+\theta_{k_0-1}<0<\sigma_{k_0}-\theta_{k_0}$, and
$$t_*:=\lim_{k\to\infty}\sigma_k<\infty .$$
Let $J_k=[\tau_k-\frac12T_k,\tau_k+\frac12T_k]$. As $\theta_{k-1},\theta_k\le\frac18T_k$, we have for $k\ge k_0$
$$[\sigma_{k-1}-\theta_{k-1},\ \sigma_k+\theta_k]\subset J_k, \tag{3.2}$$
and the intervals $[\sigma_k-\theta_k,\sigma_k+\theta_k]$, $k\ge k_0-1$, are pairwise disjoint and increase with $k$ (since $\theta_{k-1}+\theta_k\le\frac14T_k<\frac34T_k$).

**Spaces and operators.** $H_0=\bigoplus_{k\ge k_0}E_k$, where $E_k$ has the orthonormal basis $\phi_{k,1},\dots,\phi_{k,d_k}$; $S=\bigoplus S_k$ with $S_k$ the shift of $E_k$, so $\|S\|\le1$; $A=\bigoplus\mu_k^{-1}I_{E_k}$.
$A$ is self-adjoint, positive, injective, $\|A\|=\mu_{k_0}^{-1}<1$, and $A$ is compact because $\dim E_k<\infty$ and $\mu_k\to\infty$.

**States.** For $k\ge k_0$ let $\ell_k,\hat v_k,v_k,\rho_k$ be the objects of Section 3.2 for $E=E_k$, $d=d_k$, $\mu=\mu_k$, $\tau=\tau_k$ (so $T=T_k$), and $Q^{[k]}(t):=Q_{d_k}(c\mu_k(t-\tau_k))$ (with $L=L_k$).

**Amplitudes.** $a_{k_0}=1$, $a_{k+1}=a_k\,\ell_k(\sigma_k)/\ell_{k+1}(\sigma_k)$. All $a_k>0$. Put
$$D_k(t)=\log\frac{a_{k+1}\ell_{k+1}(t)}{a_k\ell_k(t)},$$
a real polynomial of degree at most $2$ in $t$ with $D_k(\sigma_k)=0$.

### 3.4 Passing from one block to the next

**Lemma E.** Let $k\ge k_0$, $W_k^+=[\sigma_k-\frac12\theta_k,\sigma_k-\frac14\theta_k]$, $W_k^-=[\sigma_k+\frac14\theta_k,\sigma_k+\frac12\theta_k]$.
(a) For real $t\in[\sigma_k-\theta_k,\sigma_k+\theta_k]$: $\ \frac{3c}8\mu_k\le D_k'(t)\le c\mu_k$. If moreover $z$ is complex and $|z-t|\le T_k$, then $|D_k(z)-D_k(t)|\le2c\mu_k|z-t|$.
(b) For all $m\ge0$: $\ |\partial_t^me^{D_k(t)}|\le m!\,(64N_k)^me^{-d_k/3}$ on $W_k^+$, and $|\partial_t^me^{-D_k(t)}|\le m!\,(64N_k)^me^{-d_k/3}$ on $W_k^-$.

*Proof.* (a) By Lemma D(b), $D_k'=\rho_k-\rho_{k+1}$. For the given $t$, $|t-\sigma_k|\le\theta_k\le\frac18\min(T_k,T_{k+1})$, so $\frac{t-\tau_k}{T_k}=\frac38+\frac{t-\sigma_k}{T_k}\in[\frac14,\frac12]$ and
$\frac{t-\tau_{k+1}}{T_{k+1}}=-\frac38+\frac{t-\sigma_k}{T_{k+1}}\in[-\frac12,-\frac14]$. Hence
$$D_k'(t)\ge\mu_k\Bigl[1+\frac c4-\Bigl(1+\frac c8\Bigr)\Bigl(1-\frac c4\Bigr)\Bigr]=\mu_k\Bigl[\frac{3c}8+\frac{c^2}{32}\Bigr]\ge\frac{3c}8\mu_k,$$
$$D_k'(t)\le\mu_k\Bigl(1+\frac c2\Bigr)-\mu_{k+1}\Bigl(1-\frac c2\Bigr)\le\mu_k\Bigl(1+\frac c2\Bigr)-\mu_k\Bigl(1-\frac c2\Bigr)=c\mu_k .$$
Next, $D_k''=\frac{c\mu_k}{T_k}-\frac{c\mu_{k+1}}{T_{k+1}}$ is constant, and $\frac{\mu_{k+1}}{T_{k+1}}\le\frac{q\mu_k}{T_k/q}\le\frac{2\mu_k}{T_k}$ since $q^2\le(1+\frac1{64})^2<2$. So $|D_k''|\le\frac{2c\mu_k}{T_k}$, and Taylor's formula (exact, degree $2$) gives
$|D_k(z)-D_k(t)|\le c\mu_k|z-t|+\frac{c\mu_k}{T_k}|z-t|^2\le2c\mu_k|z-t|$ for $|z-t|\le T_k$.
(b) Let $t\in W_k^+$. Then $D_k(t)=-\int_t^{\sigma_k}D_k'\le-\frac{3c}8\mu_k\cdot\frac{\theta_k}4=-\frac{3}{32}c\mu_k\theta_k$. On the disc $|z-t|\le\theta_k/64$ we get
$|e^{D_k(z)}|\le\exp(-\frac3{32}c\mu_k\theta_k+\frac{2}{64}c\mu_k\theta_k)=\exp(-\frac1{16}c\mu_k\theta_k)\le\exp(-\frac{d_k}{2q})\le e^{-d_k/3}$ by (3.1). Cauchy's estimate and $1/\theta_k\le N_k$ give the claim. On $W_k^-$ the proof is the same with
$-D_k(t)=-\int_{\sigma_k}^tD_k'\le-\frac3{32}c\mu_k\theta_k$. $\square$

### 3.5 Cut-offs, the coupling and the solution

Let $s'>1$ and $h$ as in Lemma A. For $k\ge k_0$ define functions on $\mathbb R$:
$$\chi_k^{\rm on}(t)=h\Bigl(\frac{t-\sigma_{k-1}+\frac12\theta_{k-1}}{\frac14\theta_{k-1}}\Bigr)\ (k>k_0),\qquad \chi_{k_0}^{\rm on}=1,\qquad \chi_k^{\rm off}(t)=h\Bigl(\frac{\sigma_k+\frac12\theta_k-t}{\frac14\theta_k}\Bigr),\qquad \chi_k=\chi_k^{\rm on}\chi_k^{\rm off},$$
$$\eta_k(t)=h\Bigl(\frac{t-\sigma_{k-1}+\theta_{k-1}}{\frac12\theta_{k-1}}\Bigr)\,h\Bigl(\frac{\sigma_k+\theta_k-t}{\frac12\theta_k}\Bigr).$$
From the properties of $h$ and the disjointness of the intervals $[\sigma_j-\theta_j,\sigma_j+\theta_j]$ we read off, on $[0,\infty)$:

* (i) $\chi_k^{\rm on}$ $(k>k_0)$ is $0$ to the left of $W_{k-1}^+$ and $1$ to the right of it; $\chi_k^{\rm off}$ is $1$ to the left of $W_k^-$ and $0$ to the right of it. So $\operatorname{supp}\chi_k\subset[\sigma_{k-1}-\frac12\theta_{k-1},\sigma_k+\frac12\theta_k]\subset J_k$
for $k>k_0$ and $\operatorname{supp}\chi_{k_0}\cap[0,\infty)\subset[0,\sigma_{k_0}+\frac12\theta_{k_0}]\subset J_{k_0}$.
* (ii) $\chi_k=1$ on $[\sigma_{k-1}-\frac14\theta_{k-1},\sigma_k+\frac14\theta_k]\cap[0,\infty)$. These intervals $(k\ge k_0)$ cover $[0,t_*)$. In particular $\chi_k=1$ on $W_k^+$ and $\chi_{k+1}=1$ on $W_k^-$.
* (iii) $\chi_k'=(\chi_k^{\rm on})'+(\chi_k^{\rm off})'$, because where one factor is not locally constant the other one is $1$.
* (iv) $\eta_k=1$ on $\operatorname{supp}\chi_k\cap[0,\infty)$, and (on all of $\mathbb R$) $\operatorname{supp}\eta_k\subset[\sigma_{k-1}-\theta_{k-1},\sigma_k+\theta_k]\subset J_k$.

**Definition of $R$ and $e$.** For $k\ge k_0$ and $t\in\mathbb R$ let
$$R_k^0=c\,\eta_k(t)\,Q^{[k]}(t)\ \phi_{k,1}\otimes\phi_{k,d_k},$$
$$R_k^+=(\chi_{k+1}^{\rm on})'(t)\,e^{D_k(t)}\,\mu_{k+1}^{-1}\ \hat v_{k+1}(t)\otimes\phi_{k,d_k},\qquad
R_k^-=(\chi_k^{\rm off})'(t)\,e^{-D_k(t)}\,\mu_k^{-1}\ \hat v_k(t)\otimes\phi_{k+1,d_{k+1}},$$
$$R(t)=\sum_{k\ge k_0}\bigl(R_k^0+R_k^++R_k^-\bigr)(t)\quad(t\in\mathbb R),\qquad e(t)=\sum_{k\ge k_0}a_k\chi_k(t)v_k(t)\quad(t\ge0).$$
$R_k^+$ is supported in $W_k^+$ and $R_k^-$ in $W_k^-$. Every term of the two series vanishes for $t\ge t_*$, and every term of the first one vanishes for $t\le-t_0$, $t_0:=\frac12T_{k_0}$. Both series are locally finite on $(-\infty,t_*)$, resp. $[0,t_*)$.

### 3.6 Estimates

**Lemma F (the coupling is small and smooth).** Put $b=\frac{1-\alpha}\alpha$. There is a constant $C_2\ge1$ depending only on $c,\alpha,h,s'$, and not on $k_0$, such that $R\in C^\infty(\mathbb R;\mathcal L(H_0))$ and
$$\|R^{(m)}(t)\|\le\epsilon(k_0)\,C_2^{m+1}(m!)^{s'+b}\quad(t\in\mathbb R,\ m\ge0),\qquad \epsilon(k_0):=3\sum_{k\ge k_0}e^{-d_k/8}\ \xrightarrow[k_0\to\infty]{}\ 0 .$$

*Proof.* We claim that for $R_k^\bullet\in\{R_k^0,R_k^+,R_k^-\}$, all $m\ge0$, $k\ge k_0$, with a constant $C_1$ depending only on $h,s'$,
$$\|\partial^mR_k^\bullet\|_\infty\le C_1^{m+1}(m!)^{s'}N_k^m\,e^{-d_k/4}. \tag{3.3}$$
Each $R_k^\bullet$ is a product of at most three scalar or vector valued factors times a constant unit vector, and on its support we have, for all $j\ge0$, by Lemma A, Lemma D(c), Lemma E(b), (3.1) and (3.2):

* each of the two factors of $\eta_k$: $\ |\partial^j(\cdot)|\le(2N_k)^jC_h^{j+1}(j!)^{s'}$;
* $|c\,\partial^jQ^{[k]}|\le j!\,N_k^j(\frac34)^{d_k}\le j!\,N_k^je^{-d_k/4}$ on $J_k$ (as $\log\frac43>\frac14$);
* $\mu_{k+1}^{-1}|\partial^j(\chi^{\rm on}_{k+1})'|\le\frac{4}{\mu_{k+1}\theta_k}\bigl(\frac4{\theta_k}\bigr)^jC_h^{j+2}((j+1)!)^{s'}\le(4\cdot2^{s'}N_k)^jC_h^{j+2}(j!)^{s'}$, because $j+1\le2^j$ and
$\mu_{k+1}\theta_k\ge\mu_k\theta_k\ge\frac{8d_k}{cq}\ge4$ by (3.1); the same bound holds for $\mu_k^{-1}|\partial^j(\chi_k^{\rm off})'|$;
* $|\partial^je^{D_k}|\le j!(64N_k)^je^{-d_k/3}$ on $W_k^+$, $|\partial^je^{-D_k}|\le j!(64N_k)^je^{-d_k/3}$ on $W_k^-$;
* $\|\partial^j\hat v_{k+1}\|\le2j!(8/T_{k+1})^j\le2j!N_k^j$ on $W_k^+\subset J_{k+1}$, and $\|\partial^j\hat v_k\|\le2j!N_k^j$ on $W_k^-\subset J_k$.

By Leibniz' rule for three factors and $\frac{m!}{j_1!j_2!j_3!}(j_1!j_2!j_3!)^{s'}\le(m!)^{s'}$ for $j_1+j_2+j_3=m$ (there are $\binom{m+2}2\le3^{m+1}$ such triples) we get (3.3).

Now $e^{-d_k/8}\le e^{-\mu_k^\alpha/8}$, and with $x=\mu_k^\alpha$ we have $N_k=x^b$. For $m\ge1$
$$N_k^me^{-d_k/8}\le\sup_{x>0}x^{bm}e^{-x/8}=\Bigl(\frac{8bm}e\Bigr)^{bm}\le(8b)^{bm}(m!)^b,$$
since $(m/e)^m\le m!$; for $m=0$ the left side is $\le1$. So $\|\partial^mR_k^\bullet\|_\infty\le C_2^{m+1}(m!)^{s'+b}e^{-d_k/8}$ with $C_2=C_1\max(1,(8b)^b)$. Summing over $k$ and over the three types of terms, the series for $R$ and all the series of its
derivatives converge uniformly on $\mathbb R$ in $\mathcal L(H_0)$. This gives $R\in C^\infty$ and the bound. $\epsilon(k_0)\to0$ because $\sum_k\exp(-q^{\alpha k}/8)<\infty$. $\square$

**Lemma G (the solution).** $e\in C^\infty([0,\infty);H_0)$, every derivative of $e$ is bounded, $e(t)=0$ for $t\ge t_*$, and $e(t)\ne0$ for $0\le t<t_*$.

*Proof.* *Size of the amplitudes.* On $J_k$ we have $\rho_k\ge\mu_k(1-\frac c2)>0$, so $a_k\ell_k$ is decreasing on $J_k$ (Lemma D(b)). Put $\lambda_{k_0-1}=1$ and $\lambda_k=a_k\ell_k(\sigma_k)=a_{k+1}\ell_{k+1}(\sigma_k)$ for $k\ge k_0$. Then $\lambda_{k_0}\le\ell_{k_0}(0)=1$, and for $k>k_0$
$$\lambda_k=\lambda_{k-1}\exp\Bigl(-\int_{\sigma_{k-1}}^{\sigma_k}\rho_k\Bigr)\le\lambda_{k-1}\exp\Bigl(-\mu_k\Bigl(1-\frac c2\Bigr)\frac34T_k\Bigr)=\lambda_{k-1}\exp\Bigl(-\frac{48}c\Bigl(1-\frac c2\Bigr)d_k\Bigr)\le\lambda_{k-1}e^{-d_k}.$$
We claim $a_k\ell_k(t)\le\lambda_{k-2}$ for $k>k_0$, $t\in\operatorname{supp}\chi_k$. If $t\ge\sigma_{k-1}$, then $a_k\ell_k(t)\le\lambda_{k-1}\le\lambda_{k-2}$. If $\sigma_{k-1}-\frac12\theta_{k-1}\le t<\sigma_{k-1}$, then $D_{k-1}(t)\le0$ by Lemma E(a), so
$a_k\ell_k(t)\le a_{k-1}\ell_{k-1}(t)$; for $k-1>k_0$ this is at most $a_{k-1}\ell_{k-1}(\sigma_{k-2})=\lambda_{k-2}$ since $\sigma_{k-2}<t$, and for $k-1=k_0$ it is at most $\ell_{k_0}(0)=1=\lambda_{k_0-1}$ since $t>0$. So
$$\sup_{\operatorname{supp}\chi_k\cap[0,\infty)}a_k\ell_k\le B_k,\qquad B_k:=1\ (k\le k_0+2),\quad B_k:=e^{-d_{k-2}}\ (k\ge k_0+3). \tag{3.4}$$

*Derivatives.* Let $t\in J_k$ and let $z$ be complex with $|z-t|\le1/\mu_k$. As $\mu_kT_k=64d_k/c>2$, all points $\zeta$ of the segment $[t,z]$ satisfy $|\zeta-\tau_k|\le T_k$, hence $|\rho_k(\zeta)|\le\mu_k(1+c)\le2\mu_k$ and
$|\ell_k(z)|\le\ell_k(t)e^{2}$. By Cauchy's estimate $|\ell_k^{(j)}(t)|\le e^2j!\,\mu_k^j\,\ell_k(t)$. Also $\|\hat v_k^{(j)}(t)\|\le2j!\,\mu_k^j$ and $|\chi_k^{(j)}(t)|\le C(j)\mu_k^j$, because $8/T_k,1/\theta_k,1/\theta_{k-1}\le N_k\le\mu_k$. By Leibniz' rule and (3.4),
$$\sup_{t\ge0}\|\partial^m(a_k\chi_kv_k)(t)\|\le C'(m)\,\mu_k^m\,B_k\qquad(m\ge0,\ k\ge k_0),$$
and $\sum_k\mu_k^mB_k<\infty$ for every $m$, since $B_k\le\exp(-q^{\alpha(k-2)})$ for $k\ge k_0+3$ while $\mu_k^m=q^{mk}$. Hence the series for $e$ converges uniformly on $[0,\infty)$ with all derivatives. All terms vanish for $t\ge t_*$.

*Non-vanishing.* If $0\le t<t_*$, then $\chi_k(t)=1$ for some $k$ by (ii), and $\langle e(t),\phi_{k,d_k}\rangle=a_k\chi_k(t)\ell_k(t)=a_k\ell_k(t)>0$. $\square$

### 3.7 The equation

**Lemma H.** $(Ae)'=-(I-cS-R(t))\,e$ on $[0,\infty)$.

*Proof.* For $t\ge t_*$ both sides are $0$ ($e$ is $C^\infty$ and vanishes on $[t_*,\infty)$). Let $0\le t<t_*$; near $t$ all sums are finite. Since $Av_k=\mu_k^{-1}v_k$, Lemma D(a) gives
$$(Ae)'+(I-cS)e=\sum_{k\ge k_0}a_k\chi_k'\,Av_k+\sum_{k\ge k_0}a_k\chi_k\,c\,Q^{[k]}\ell_k\,\phi_{k,1}. \tag{3.5}$$
On the other hand $\langle e,\phi_{k,d_k}\rangle=a_k\chi_k\ell_k$ for every $k$. Therefore, using $\eta_k\chi_k=\chi_k$ (iv),
$$R_k^0e=c\,Q^{[k]}a_k\chi_k\ell_k\,\phi_{k,1};$$
using that $\chi_k=1$ on $W_k^+\supset\operatorname{supp}(\chi_{k+1}^{\rm on})'$ and $e^{D_k}a_k\ell_k=a_{k+1}\ell_{k+1}$,
$$R_k^+e=(\chi^{\rm on}_{k+1})'\,\mu_{k+1}^{-1}\,a_{k+1}\ell_{k+1}\hat v_{k+1}=(\chi^{\rm on}_{k+1})'\,a_{k+1}\,Av_{k+1};$$
and using that $\chi_{k+1}=1$ on $W_k^-\supset\operatorname{supp}(\chi_k^{\rm off})'$ and $e^{-D_k}a_{k+1}\ell_{k+1}=a_k\ell_k$,
$$R_k^-e=(\chi_k^{\rm off})'\,\mu_k^{-1}a_k\ell_k\hat v_k=(\chi_k^{\rm off})'\,a_k\,Av_k .$$
Adding up and using (iii) (and $(\chi_{k_0}^{\rm on})'=0$), $Re$ equals the right side of (3.5). $\square$

### 3.8 Proof of Theorem 1, and of Theorem 3 for $P$

Let $\gamma>0$ and $s>1$ (for Theorem 1 alone take $s=2$). We may assume $\gamma\le\frac14$. Put
$$c=\frac\gamma2,\qquad \alpha=\frac2{1+s},\qquad s'=\frac{1+s}2 .$$
Then $0<c\le\frac18$, $0<\alpha<1$, $s'>1$, $b=\frac1\alpha-1=\frac{s-1}2$ and $s'+b=s$. By Lemma F choose $k_0\ge1$ with $\epsilon(k_0)C_2\le\frac\gamma2$ and $\epsilon(k_0)\le1$, and put $P(t)=cS+R(t)$ on $H_0$. Then
$\sup\|P\|\le c+\frac\gamma2=\gamma$; $P=cS$ outside $[-t_0,t_*]$; and $\|P^{(m)}(t)\|\le C_2^{m+1}(m!)^s$ for all $m\ge0$. With $e$ from Section 3.5, Lemmas G and H give all the other statements. $H_0$ is a separable infinite
dimensional real Hilbert space; transport everything to $\ell^2$ by a unitary map. $\square$

### 3.9 Proof of Theorem 2, and of Theorem 3 for $G$

Let $\gamma\in(0,\frac14]$ and $s>1$ (for Theorem 2 alone take $s=2$).

**A cut-off on Hilbert space.** Let $\beta(x)=h\bigl(\frac{4-x}3\bigr)$ with $h$ from Lemma A for the exponent $s'=\frac{1+s}2\le s$. So $\beta=1$ for $x\le1$, $\beta=0$ for $x\ge4$, $0\le\beta\le1$. For $u\in H_0$ (any real Hilbert space) let
$\Theta(u)=\beta(|u|^2)\,u$. Then $\Theta\in C^\infty(H_0;H_0)$, $\Theta(u)=u$ for $|u|\le1$, $\Theta(u)=0$ for $|u|\ge2$, $|\Theta|\le2$, and
$$\|D^m\Theta(u)\|\le C_3^{m+1}(m!)^s\qquad(u\in H_0,\ m\ge0), \tag{3.6}$$
with $C_3$ depending only on $h,s$. *Proof of (3.6).* For a bounded symmetric $m$-linear map $M$ the polarization formula gives $\|M\|\le\frac{m^m}{m!}\sup_{|w|=1}|M(w,\dots,w)|\le e^m\sup_{|w|=1}|M(w,\dots,w)|$. So it suffices to bound
$D^m\Theta(u)[w,\dots,w]=\partial_\tau^m|_{\tau=0}\Theta(u+\tau w)$ for $|w|=1$. If $|u|>2$, this is $0$, and by continuity also if $|u|=2$. If $|u|<2$, let $g(\tau)=|u+\tau w|^2=|u|^2+2\tau\langle u,w\rangle+\tau^2$. Then $|g'(0)|\le4$, $g''(0)=2$, $g^{(j)}=0$ for $j\ge3$,
so $|g^{(j)}(0)|\le4\,j!$ for all $j\ge1$, and Lemma B gives $|\partial^m_\tau|_{\tau=0}\beta(g(\tau))|\le K^{m+1}(m!)^s$ with some $K\ge1$. Since $u+\tau w$ is affine in $\tau$,
$|\partial_\tau^m|_{\tau=0}\Theta(u+\tau w)|\le2K^{m+1}(m!)^s+mK^m((m-1)!)^s\le3K^{m+1}(m!)^s$. $\square$

Let $\Lambda=\sup_u\|D\Theta(u)\|$; $1\le\Lambda<\infty$, and $\Lambda$ depends only on $h$.

**The linear example.** Apply Section 3.8 with $\gamma_1=\gamma/(2\Lambda)$ in place of $\gamma$ and the given $s$. We get $H_0,A,P,e,t_*,t_0$ with $\sup\|P\|\le\gamma_1$. Let
$$\Psi(y)=P(-\log y)\ \ (y>0),\qquad \Psi(y)=cS\ \ (y\le0).$$
Since $P(t)=cS$ for $t\ge t_*$ and for $t\le-t_0$, we have $\Psi=cS$ on $(-\infty,e^{-t_*}]$ and on $[e^{t_0},\infty)$. So $\Psi\in C^\infty(\mathbb R;\mathcal L(H_0))$, $\sup\|\Psi\|\le\gamma_1$, and
$\|\Psi^{(m)}(y)\|\le C_4^{m+1}(m!)^s$ for all $y$ and $m$: for $y\in[e^{-t_*},e^{t_0}]$ this is Lemma B with $g(y)=-\log y$, $|g^{(j)}(y)|=(j-1)!\,y^{-j}\le j!\,e^{jt_*}$; for other $y$ it is trivial.

**The nonlinear example.** Let $r\in(0,1]$ be so small that $2r\sup\|\Psi'\|\le\frac\gamma2$. On $H=\mathbb R\oplus H_0$ let
$$\mathcal A(y,u)=(y,Au),\qquad G(y,u)=\bigl(0,\ \Psi(y)[\,r\,\Theta(u/r)\,]\bigr).$$
$\mathcal A$ is bounded, self-adjoint, injective, positive (and compact), and $H$ is unitarily equivalent to $\ell^2$. $G$ is $C^\infty$, as a composition of $C^\infty$ maps with the bounded bilinear map $(M,u)\mapsto Mu$; $G(0)=0$ because $\Theta(0)=0$.

*First derivative.* $DG(y,u)[\kappa,w]=(0,\ \kappa\,\Psi'(y)r\Theta(u/r)+\Psi(y)D\Theta(u/r)w)$ for $(\kappa,w)\in\mathbb R\oplus H_0$. As $|\kappa|,|w|\le|(\kappa,w)|$,
$$\|DG(y,u)\|\le2r\sup\|\Psi'\|+\Lambda\sup\|\Psi\|\le\frac\gamma2+\Lambda\gamma_1=\gamma .$$

*All derivatives.* By the polarization inequality it is enough to bound, for $\kappa^2+|w|^2=1$,
$$\partial_\tau^m|_{\tau=0}\,\Psi(y+\tau\kappa)\,r\Theta\bigl(\tfrac{u+\tau w}r\bigr)=\sum_{j=0}^m\binom mj\kappa^j\,\Psi^{(j)}(y)\ r^{1-(m-j)}D^{m-j}\Theta(u/r)[w,\dots,w].$$
Its norm is at most $\sum_j\binom mjC_4^{j+1}(j!)^s\,r^{-m}C_3^{m-j+1}((m-j)!)^s\le C_5^{m+1}(m!)^s$. So $\|D^mG(x)\|\le C_6^{m+1}(m!)^s$ for all $x\in H$, $m\ge1$. In particular all $D^mG$, $m\ge1$, are bounded ($G$ itself is bounded too), and $G$ satisfies (1.2), with $\gamma$ in place of $\frac14$.

*Two solutions.* Let $\delta>0$ with $\delta\sup_{t\ge0}|e(t)|\le r$, and for $t\ge0$
$$x_1(t)=(e^{-t},\delta e(t)),\qquad x_2(t)=(e^{-t},0).$$
For $t\ge0$ we have $\Psi(e^{-t})=P(t)$ and $r\Theta(\delta e(t)/r)=\delta e(t)$. So $G(x_1(t))=(0,\delta P(t)e(t))$, $G(x_2(t))=0$, and
$$(\mathcal Ax_1)'=(-e^{-t},\ \delta(Ae)')=(-e^{-t},\ -\delta e+\delta P(t)e)=-x_1+G(x_1),\qquad (\mathcal Ax_2)'=(-e^{-t},0)=-x_2+G(x_2).$$
Both are $C^\infty$ on $[0,\infty)$. As $e$ is smooth and vanishes for $t\ge t_*$, $|x_i^{(m)}(t)|\le C_me^{-t}$ for all $m\ge0$; so they are bounded, exponentially decaying and in $H^1((0,\infty);H)$, and they are weak $L^2_{loc}$ solutions in the sense of Nazarov and Zumbrun.
Finally $x_1(t)-x_2(t)=(0,\delta e(t))$ vanishes for $t\ge t_*$ and does not vanish for $0\le t<t_*$. $\square$

### 3.10 Proof of Corollary 4

We may assume $\gamma\le\frac14$. Take $A,P,e$ on $H_0$ from Section 3.8. Let $V=\operatorname{Ran}A^{1/2}$ with $\langle v,w\rangle_V=\langle A^{-1/2}v,A^{-1/2}w\rangle$. As $A^{1/2}$ is injective, self-adjoint and compact, $V$ is a Hilbert space, dense in $H_0$, and
the embedding $V\subset H_0$ is compact. Put $a(t;v,w)=\langle(I-P(t))A^{-1/2}v,A^{-1/2}w\rangle$. Then $|a(t;v,w)-\langle v,w\rangle_V|\le\gamma\|v\|_V\|w\|_V$, and $\|\partial_t^m a(t;\cdot,\cdot)\|\le\|P^{(m)}(t)\|$ for $m\ge1$. Let $w(t)=A^{1/2}e(t)$. Since $A^{-1/2}w=e$,
$w\in C^\infty([0,\infty);V)$, and for $\psi\in V$
$$\langle w'(t),\psi\rangle_{H_0}=\langle A^{1/2}e',\psi\rangle=\langle Ae',A^{-1/2}\psi\rangle=-\langle(I-P(t))e,A^{-1/2}\psi\rangle=-a(t;w(t),\psi).$$
$w(t)=0$ if and only if $e(t)=0$. $\square$

(In complex notation: extend $P$, $A$ and $a$ to the complexified spaces, $a$ sesquilinearly. $\|P(t)\|$ does not change, so $\operatorname{Re}a(t;v,v)\ge(1-\gamma)\|v\|_V^2$, which is the hypothesis of Problem 3.4 in Lions–Malgrange with $\lambda=0$.)

### 3.11 Remarks (one-line proofs)

1. *Small solutions.* If $x$ solves (1.1) with $G$, then $\varepsilon x$ solves it with $G_\varepsilon(z)=\varepsilon G(z/\varepsilon)$, and $\sup\|DG_\varepsilon\|=\sup\|DG\|$. So in Theorems 2 and 3 the norms of $x_1,x_2$ in $L^\infty$ and in $H^1$ can be made as small as we like.
2. *Any extinction time.* If $x$ solves (1.1) with $A$, then $x(t/\lambda)$ solves it with $\lambda A$. So $t_*$ can be prescribed.
3. *Schatten classes.* $\operatorname{tr}A^p=\sum_kd_k\mu_k^{-p}<\infty$ for $p>\alpha$. For a given $p>0$ one may use any $\alpha<\min(p,1)$ if one is content with Gevrey order $s'+\frac1\alpha-1$; for orders $s$ close to $1$, $\alpha$ is close to $1$. In all cases $A$ is of trace class.
4. *Structure.* $P(t)-cS$ has rank at most $3$ for every $t$, and $P$ is constant in the past and in the future. $G(y,u)$ is linear in $u$ for $|u|\le r$.
5. *Consistency with the positive results.* $P$ is constant for $t\ge t_*$ but on no interval $(t_*-\varepsilon,t_*)$, so $P$ is not analytic at $t_*$, and $G$ is not analytic in any neighbourhood of the point $(e^{-t_*},0)$
   of the common trajectory. This agrees with the uniqueness theorem for analytic (and quasi-analytic) $G$ of the sheet. $P(t)$ is not self-adjoint, in agreement with the log-convexity theorem for symmetric couplings.

---

## 4. Numerical check (not part of the proof)

`code_A/check_construction.py` (80-digit arithmetic; everything computed from the definitions, not from the identities of the proof). Main run: $\gamma=\frac14$, $c=\frac18$, $q=\frac{65}{64}$, $\alpha=\frac12$, five blocks $k=410,\dots,414$,
$\mu_k\approx576,\dots,613$, $d_k=25$ (command `python3 check_construction.py 0.25 24 4`).

* Relative residual $|Ae'+e-(cS+R)e|/|e|$ at 32 sample times, including times inside all switching windows: at most $1.7\cdot10^{-70}$ ($e'$ by a central difference of order 12).
* $\|R(t)\|_{HS}\le1.5\cdot10^{-10}$ on a grid of 51 points per block; the bound $e^{-d_k/4}$ of (3.3) is $1.9\cdot10^{-3}$. $\|R'\|,\|R''\|,\|R'''\|$ (differences) are below $5\cdot10^{-10}$, $2\cdot10^{-9}$, $3\cdot10^{-8}$.
* With $d_k=13,25,49,97$ the grid maximum of $\|R\|$ on the second block is $2\cdot10^{-6}$, $1.4\cdot10^{-10}$, $8\cdot10^{-19}$, $2\cdot10^{-35}$: exponentially small in $d_k$, as claimed. With $\gamma=0.05$, $d_k=25$ it is $3\cdot10^{-11}$.
* $\log|e|$ falls by $48d_k/c=9600$ between $\tau_k$ and $\tau_{k+1}$, and $e\neq0$. (At $\tau_k$ the value $\|R\|=0$ is due to $He_{25}(0)=0$.)
* The nonlinear equation for $x_1=(e^{-t},\delta e)$ holds with relative residual below $2\cdot10^{-70}$ at four times.

## 5. How this bears on the question, and what stays open

* The question (must two $L^\infty(0,\infty)$ solutions of (1.1) that agree on $[t',\infty)$ agree on $(0,\infty)$, for bounded self-adjoint $A$ and $G$ as in (1.2)?) is answered: **no**, for some compact positive injective $A$ and some $G$ in every Gevrey class of order $s>1$, with $\sup\|DG\|$ as small as we like and
  solutions as small and as smooth as we like. The missing lemma ML$_\infty$ of the earlier passes (backward uniqueness for the linear equation with $C^\infty$ non-self-adjoint coupling) is false.
* Together with the positive theorem of the sheet (uniqueness for real-analytic $G$ and for $G$ in quasi-analytic classes $C\{M\}$ with $(M_l/l!)$ log-convex) the boundary runs, on the Gevrey scale, exactly between $s=1$ and $s>1$. The non-quasi-analytic classes between are treated in `constructor_A2.md`.
* Which $A$ admit a counterexample is a further question (`constructor_A2.md`). For $A$ with closed range, for $A\le0$, and for $A\ge0$ with $DG$ symmetric, uniqueness holds.

## 6. Literature (short version; details, sources read and query log in `constructor_A2.md`)

* **Problem 3.4 of J.-L. Lions and B. Malgrange**, *Sur l'unicité rétrograde dans les problèmes mixtes paraboliques*, Math. Scand. 8 (1960), 277–286, p. 285 (page read): among the unsolved problems they ask whether their backward uniqueness theorem is still true if $a(t;u,v)$ is "suffisamment
  régulière en $t$" and only satisfies $\operatorname{Re}a(t;v,v)+\lambda|v|^2\ge\alpha\|v\|^2$. Corollary 4 answers this in the negative.
* **A. Pliś**, *Non-uniqueness in Cauchy's problem for differential equations of elliptic type*, J. Math. Mech. 9 (1960), 557–562 (read in full). For each finite $m$ he constructs an elliptic first order system in two variables, with constant leading coefficients that are Jordan blocks of size $m+3$ and lower
  order coefficients of class $C^m$, with a non-trivial $C^\infty$ solution vanishing for $t\ge0$. All frequencies in $x$ that occur are positive, so the example is, after a short reformulation (written out in `constructor_A2.md`), a parabolic example of class $C^m$ in time. **The mechanism is the same as here**: in each Jordan block the solution first decays
  slowly (because of a small corner entry) and then fast, it is passed to the next, faster block by a coupling that is exponentially small, and this is repeated infinitely often in finite time. What is different here: blocks of growing size, Gaussian states, hence $C^\infty$ and Gevrey regularity in time; a small non-symmetric part;
  the abstract form; the nonlinear equation (1.1). A second paper of Pliś (Comm. Pure Appl. Math. 14 (1961), 599–617), which we could not read, contains by later accounts an elliptic example with $C^\infty$ coefficients and six-fold characteristics.
* The step from a linear equation with coefficients $P(t)$ to an autonomous nonlinear one by making the coefficient a function of an additional unknown is standard; compare G. Métivier, Invent. Math. 112 (1993), 217–222.
* Backward non-uniqueness for *symmetric* couplings that are only Hölder in time: K. Miller, Arch. Rational Mech. Anal. 54 (1974), 105–117, and later work of Del Santo and Prizzi.

**Verdict.** Theorems 2 and 3 (answer to the question of Nazarov and Zumbrun): NEW AS FAR AS WE CAN TELL; no work citing the source was found. Theorem 1 and Corollary 4: the mechanism is KNOWN (Pliś 1960) and a $C^m$ version, for every finite $m$, can be deduced from his paper; the statement for coercive forms,
its $C^\infty$ and Gevrey regularity, and the answer to Problem 3.4 of Lions and Malgrange were not found in the literature.

## 7. What an auditor should attack hardest

1. Lemma E: the two inequalities for $D_k'$ (they fix $q=1+\frac c8$), and the balance $\frac3{32}-\frac2{64}=\frac1{16}$ in (b).
2. Lemma F: independence of the constants of $k_0$, and the inequality $1/\theta_{k-1},1/\theta_k,8/T_k,8/T_{k+1}\le N_k$.
3. The bookkeeping of supports in 3.5: that $\chi_k=1$ on $W_k^+$, $\chi_{k+1}=1$ on $W_k^-$, $\eta_k=1$ on $\operatorname{supp}\chi_k$, and that all supports lie in $J_k$, where $|Q_i|\le(\frac34)^i$ also in the complex neighbourhood.
4. Lemma G: the bound $a_k\ell_k\le\lambda_{k-2}$ on $\operatorname{supp}\chi_k$.
5. Section 3.9: that $\Psi$ is smooth across $y=e^{-t_*}$ and that $\Lambda$ is fixed before $P$ is chosen.

## 8. Proposed sheet text (LaTeX)

```latex
\begin{quote}
\textbf{Answer: no} (proved in this project). For every $\gamma\in(0,\frac14]$ and every $s>1$ there are a compact, injective, positive self-adjoint operator $A$ on $\ell^2$ and
$\mathcal G\in C^\infty(\ell^2;\ell^2)$ with $\mathcal G(0)=0$, $\sup\|D\mathcal G\|\le\gamma$ and $\|D^m\mathcal G(x)\|\le C^{m+1}(m!)^s$ for all $x$ and $m\ge1$, for which
$\frac{d}{dt}(Ax)=-x+\mathcal G(x)$ has two $C^\infty$, exponentially decaying solutions on $[0,\infty)$ that coincide for $t\ge t_*$ and differ at every $t<t_*$. The norms of the
solutions can be made arbitrarily small. The linear equation $\frac{d}{dt}(Ae)=-(I-P(t))e$ with a Gevrey coupling, $\sup\|P\|\le\gamma$, has a solution with $e(t)\ne0$ for $t<t_*$ and
$e=0$ for $t\ge t_*$; this also answers Problem~3.4 of Lions and Malgrange \cite{LM} in the negative.
\end{quote}
\noindent\emph{Proof in brief.} $A=\bigoplus\mu_k^{-1}I_{d_k}$ with $\mu_k=q^k$, $d_k\approx\mu_k^\alpha$, and $P(t)=cS+R(t)$, where $S$ is the direct sum of the nilpotent shifts. In a
block of size $d$ the vector with components $e^{-\mu t}F^{(d-j)}(c\mu t)$, $F$ a Gaussian of variance $64d$, solves the equation up to an error $e^{-\delta d}$, while its decay rate grows from
$\mu(1-\frac c2)$ to $\mu(1+\frac c2)$ in time $\approx d/\mu$. So the solution can be passed from block $k$ to block $k+1$ by a coupling of size $e^{-\delta d_k}$, all of whose derivatives are controlled by
powers of $\mu_k/d_k$. As $\sum d_k/\mu_k<\infty$, infinitely many steps take finite time. For the nonlinear equation one adds the component $y=e^{-t}$ and puts
$\mathcal G(y,u)=(0,P(-\log y)\,\theta(u))$ with a cut-off $\theta(u)=u$ near $0$.

\noindent\emph{Credit.} The mechanism (nilpotent blocks, transfer to faster blocks by tiny couplings) is that of Pli\'s \cite{P60}, who obtained non-uniqueness for elliptic systems with $C^m$
coefficients. As far as we can tell the $C^\infty$ and Gevrey version for coercive forms and the application to (1.1) are new.
```

Bibliography entries: `\bibitem{LM} J.-L. Lions, B. Malgrange, \emph{Sur l'unicit\'e r\'etrograde dans les probl\`emes mixtes paraboliques}, Math. Scand. \textbf{8} (1960), 277--286.`
`\bibitem{P60} A. Pli\'s, \emph{Non-uniqueness in Cauchy's problem for differential equations of elliptic type}, J. Math. Mech. \textbf{9} (1960), 557--562.`

## Errata after the audit (21 December 2026)

Required by `audit_hostile_A.md`, Section 7. No statement and no proof in Sections 1–4 changes, except for the line that item 3 adds to Corollary 4. The sheet text proposed in Section 8 is superseded by the sheet N181, where all points below are applied. The same corrections, and those to `constructor_A2.md`, are listed by the author in `constructor_A3.md`.

1. *Section 8, "The norms of the solutions can be made arbitrarily small".* The nonlinearity changes with the norm: $G_\varepsilon(z)=\varepsilon G(z/\varepsilon)$ has the same $\sup\|DG\|$, but $\sup\|D^mG_\varepsilon\|=\varepsilon^{1-m}\sup\|D^mG\|$ grows for $m\ge2$ as $\varepsilon\to0$.
2. *Section 8, credit.* Add A. Pliś, *A smooth linear elliptic differential equation without any solution in a sphere*, Comm. Pure Appl. Math. 14 (1961), 599–617: elliptic operators with $C^\infty$ coefficients and characteristics of high multiplicity without uniqueness in the Cauchy problem (not consulted; known from
   later papers). The $C^\infty$ part (not the Gevrey part) of Theorem 1 and Corollary 4 may be implicit there. The novelty claim is restricted to the Gevrey version, the coercive forms with small non-symmetric part, the answer to Problem 3.4 of Lions and Malgrange and the application to (1.1).
3. *Corollary 4.* To answer Problem 3.4 literally, add: with $T=t_*$ the function $w$ satisfies (1.1)–(1.4) of Lions–Malgrange, that is, $w\in L^2(0,T;V)$, $w'\in L^2(0,T;V)\subset L^2(0,T;H)$, the form $\psi\mapsto a(t;w(t),\psi)=-\langle w'(t),\psi\rangle_H$ is continuous for the norm of $H$, so
   $w(t)\in D[A(t)]$ and $w'+A(t)w=0$, and $w(T)=0$.
4. *Section 5, last line.* "For $A\ge0$ with $DG$ symmetric, uniqueness holds" was verified before for injective $A$ (`paper/backward-uniqueness`, Theorem 1.3(d)); for $A\ge0$ that is not injective see Part III of `constructor_A2.md`.
5. $DG(0)=0$ is not claimed, and it is false for the map $G$ of Section 3.9: $DG(0)=0\oplus cS$. It can be had, even $G=0$ near the origin: change $\Psi(y)$ for $y<e^{-t_*}$, where $e(-\log y)=0$ (audit, Remark M1).
6. *Section 6.* The later accounts of Pliś 1961 differ in the form of the operator: Matsumoto (Proc. Japan Acad. 50 (1974), p. 101) and Alinhac (Journées EDP 1981, exp. 7, p. 3; a fourth order operator in three variables).
