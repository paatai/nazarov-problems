Curated by Paata Ivanisvili

# Bounded orthonormal bases for arbitrary frequency sets (problem N187, full question) — constructor A2

Written 23:23–23:36 PT, 21 December 2026, including a second reading of the whole text (no change of the claims). This file continues `constructor_A.md` (called "part A" below; not changed).

**Status: PROVED (not yet audited) for the question with a general inner product; PARTIAL for the version with a weight.** The question of Nazarov, Oberlin and Thiele asks for "a perturbation of the inner product of $H$ which permits an orthonormal basis consisting of functions with universally bounded $L^\infty$ norm, independent of $N$". Theorem 5 below gives this for *every* finite set (multiset) of real frequencies, with an absolute constant: the perturbed inner product lies between $C^{-1}\|\cdot\|^2_{L^2(I)}$ and $C\|\cdot\|^2_{L^2(3I)}$. This is the second (parenthetical) form of the question on the sheet. The first form on the sheet asks for an inner product given by a weight $w$ with $C^{-1}\mathbf 1_I\le w\le C\mathbf 1_{3I}$; for this form we prove Theorem 7 (constant $C(K)k$ if the frequencies lie in $k$ intervals of total length $\le KN$; in particular two polynomial clusters of any sizes at any distance), and the general case stays open.

## 1. Claims

> **Conventions.** $I=[0,1]$, $3I=[-1,2]$, Lebesgue measure. $\Xi$ is a multiset of $N\ge1$ real numbers with multiplicities $m(\xi)$, $H(\Xi)=\operatorname{span}_{\mathbb C}\{x^re^{i\xi x}:\xi\in\Xi,0\le r<m(\xi)\}$. If $\Xi=\Xi_1\cup\dots\cup\Xi_r$ is a partition in which equal numbers belong to the same part, $v=\sum_iv_i$ denotes the decomposition of $v\in H(\Xi)=\bigoplus_iH(\Xi_i)$. $J^\varepsilon=J+[-\varepsilon,\varepsilon]$.
>
> **Theorem 5.** There is an absolute constant $C_5$ such that for every $N\ge1$ and every multiset $\Xi$ of $N$ real numbers there are an inner product $\langle\cdot,\cdot\rangle_*$ on $H(\Xi)$ with
> $$C_5^{-1}\|v\|^2_{L^2(I)}\le\langle v,v\rangle_*\le C_5\|v\|^2_{L^2(3I)}\qquad(v\in H(\Xi))$$
> and a $\langle\cdot,\cdot\rangle_*$-orthonormal basis $u_1,\dots,u_N$ of $H(\Xi)$ with $\sup_I|u_j|\le C_5$ for all $j$. One can take $\langle v,u\rangle_*=\sum_{i=1}^r\int_{I_1}v_i\bar u_i\,dx$ with $I_1=[-\frac34,\frac74]$ and a partition $\Xi=\Xi_1\cup\dots\cup\Xi_r$ with $\max\Xi_i<\min\Xi_{i+1}$.
>
> **Theorem 6.** There is an absolute constant $C_6$ such that for every $0<\varepsilon\le1$ every multiset $\Xi$ of $N\ge1$ real numbers has a partition $\Xi=\Xi_1\cup\dots\cup\Xi_r$, $\max\Xi_i<\min\Xi_{i+1}$, with
> (a) $\sum_i\operatorname{diam}\Xi_i\le C_6N/\varepsilon$, and
> (b) for all Borel sets $J\subset\mathbb R$ and all $v\in H(\Xi)$
> $$\sum_i\int_J|v_i|^2\le C_6\int_{J^\varepsilon}|v|^2,\qquad\int_J|v|^2\le C_6\sum_i\int_{J^\varepsilon}|v_i|^2 .$$
>
> **Theorem 7.** For every $K\ge1$ there is $C_7(K)$ such that: if $\Xi$ has $N$ points and lies in a union of $k\ge1$ intervals of total length $\le KN$, then $H(\Xi)$ has a basis $u_1,\dots,u_N$, orthonormal in $L^2(3I)$, with $\sup_I|u_j|\le C_7(K)k$.
>
> **Corollary 8.** There is an absolute constant $C_8$ such that for all $n,m\ge1$ and all real $D\ne0$ the space $\mathcal P_{n-1}\oplus e^{iDx}\mathcal P_{m-1}$ has a basis, orthonormal in $L^2(3I)$ and bounded by $C_8$ on $I$.

**Claim ledger.** Theorems 5, 6, 7 and Corollary 8 [proved; they use Theorems 1, 2, 3 of part A]. The weighted form of Theorem 5 for arbitrary $\Xi$ [not claimed, open]. Numerical illustrations in §7 [numerical, not used].

**Idea in three lines.** (1) The largest subharmonic minorant of $a|\mathrm{Im}\,\zeta|-\log\prod|\zeta-\xi|$ (an obstacle problem) singles out a closed set $E\subset\mathbb R$ of places at which the frequency set can be cut without any loss, and $|\mathbb R\setminus E|\le\pi N/a$. (2) The corresponding entire function $\Theta$ of exponential type $2a$ vanishes on $\Xi$, is bounded on $\mathbb R$ and large on the vertical lines over $E$; dividing by it gives exact multipliers $m_i$ ($1$ on $\Xi_i$, $0$ on the other groups) with $\sum|m_i|^2\le C$ on $\mathbb R$ and with kernels supported in $[-2a,2a]$. (3) So the direct sum of the $L^2$ inner products of the groups is admissible; each group has a basis with $\sup^2\lesssim1+\operatorname{diam}\Xi_i/\#\Xi_i$ by part A, the average over the whole basis is bounded because $\sum\operatorname{diam}\Xi_i\lesssim N$, and the absorption theorem of part A finishes.

**Used from part A.**

(A1) Theorem 1 with $C_1(B)\le C(1+\log B)^4$. *This bound is contained in part A:* there $C_1(B)=(4+\sqrt2)F(B)^{1/2}$, $F=F_1+F_2$, $x_0=\log_2(32B)\ge5$, $F_1(B)=C_8\sum_{k\ge0}2^{-k}(x_0+k+1)(1+(x_0+k+1)^3/c_7)$ and $F_2(B)=18C_7^2\sup_{x\ge x_0}x^82^{-(x-x_0)}$ (constants $C_7,C_8,c_7$ of part A). Since $x_0+k+1\le x_0(k+2)$, $F_1(B)\le Cx_0^4$; writing $x=x_0+\tau$, $x\le x_0(1+\tau)$, $F_2(B)\le Cx_0^8$. So $C_1(B)\le Cx_0^4\le C'(1+\log B)^4$.

(A2) Theorem 2 (absorption) with $C_2=4+\sqrt2$.

(A3) The net of part A, §7: *let $\Xi'$ have $n$ points, $\operatorname{diam}\Xi'\le Kn$, $K\ge1$, and let $\mathcal H'=H(\Xi')$ with the inner product of $L^2(3I)$, $d(x)=\min(x+1,2-x)$. There are a finite set $Y$ and vectors $a_y\in\mathcal H'$ $(y\in Y)$ with $\|a_y\|\le1$, $\sum_y|\langle f,a_y\rangle|^2\le C(K+1)\|f\|^2$ and $\max_{x\in3I}d(x)|f(x)|\le\max\{\|f\|,3n^{1/2}\max_y|\langle f,a_y\rangle|\}$ for all $f\in\mathcal H'$.* Together with (A1): $\mathcal H'$ has an orthonormal basis $(u_j)$ with $d(x)|u_j(x)|\le C_3(K)$ on $3I$, $C_3(K)\le C(1+\log K)^4$ (Theorem 3 of part A and the remark after its proof).

**Standard facts used** (T. Ransford, *Potential Theory in the Complex Plane*, Cambridge 1995, abbreviated [R]; P. Koosis, *Introduction to $H_p$ Spaces*). (S1) If a family of subharmonic functions is locally uniformly bounded above, the upper semicontinuous regularization of its supremum is subharmonic ([R], §3.4, Brelot–Cartan theorem, part (a)). (S2) If $s$ is subharmonic on $\mathbb C$, $B$ an open disc, then the function equal to $s$ off $B$ and to the Poisson integral of $s|_{\partial B}$ in $B$ is subharmonic and $\ge s$ (Poisson modification; [R], §2.4). (S3) Riesz measure $\sigma=\frac1{2\pi}\Delta s$, and for $0<r_1<r_2$, $\mathcal M_s(r_2)-\mathcal M_s(r_1)=\int_{r_1}^{r_2}\sigma(\overline D(z,t))\frac{dt}t$ for the mean $\mathcal M_s(r)$ of $s$ over the circle $|\zeta-z|=r$; also with $r_1=0$, $\mathcal M_s(0)=s(z)$, if $s(z)>-\infty$. (S4) Herglotz: a positive harmonic function on $\{\mathrm{Im}\,\zeta>0\}$ is $\kappa y+\frac y\pi\int\frac{d\mu(s)}{(x-s)^2+y^2}$ with $\kappa\ge0$ and a positive measure $\mu$. (S5) Paley–Wiener: an entire $m$ with $|m(\zeta)|\le Ce^{b|\mathrm{Im}\,\zeta|}$ and $m|_{\mathbb R}\in L^2$ is $m(\zeta)=\int_{-b}^bk(y)e^{-i\zeta y}dy$ with $k\in L^2(-b,b)$. (S6) If $f$ is bounded and integrable on $\mathbb C$, then $u(\zeta)=\frac1\pi\int\frac{f(z)}{\zeta-z}dA(z)$ is continuous and $\bar\partial u=f$ as a distribution; a continuous function with $\bar\partial=0$ is holomorphic (Weyl).

$C,c$ are absolute constants which may change from line to line. $\zeta=x+iy$.

## 2. The obstacle problem

Let $a>0$ and let $\Xi$ be a multiset of $N\ge1$ real numbers. Put $P(\zeta)=\prod_{\xi\in\Xi}(\zeta-\xi)$ (factors repeated according to multiplicity) and
$$\Psi(\zeta)=a|\mathrm{Im}\,\zeta|-\log|P(\zeta)|\in(-\infty,+\infty],\qquad\zeta\in\mathbb C .$$
$\Psi$ is continuous as a map to $(-\infty,+\infty]$, and $\Psi=+\infty$ exactly on $\Xi$.

**Proposition 2.1.** There are a subharmonic function $s_*$ on $\mathbb C$ and a closed set $E\subset\mathbb R\setminus\Xi$ such that, with $V:=\Psi-s_*$,

(i) $V\ge0$ on $\mathbb C$, $V(\bar\zeta)=V(\zeta)$, $V$ is harmonic on $\mathbb C\setminus\mathbb R$ and $V=0$ on $E$;

(ii) $V(\beta+iy)\le a|y|$ for all $\beta\in E$ and $y\in\mathbb R$;

(iii) the Riesz measure of $s_*$ is $g(t)\,dt$ on $\mathbb R$ with a measurable $g$, $0\le g\le\frac a\pi$ a.e., $g=0$ a.e. on $\mathbb R\setminus E$;

(iv) $|\mathbb R\setminus E|\le\pi N/a$.

*Proof.* **Step 1 (definition).** Let $\mathcal S$ be the set of all subharmonic $s:\mathbb C\to[-\infty,\infty)$, $s\not\equiv-\infty$, with $s\le\Psi$. It is not empty: let $b=a/N$, $F(\zeta)=\prod_{\xi\in\Xi}\sin(b(\zeta-\xi))$ and $s_0=\log|F/P|$. $F/P$ is entire, and $|\sin w|\le e^{|\mathrm{Im}\,w|}$ gives $\log|F(\zeta)|\le Nb|y|=a|y|$, so $s_0\in\mathcal S$. The family $\mathcal S$ is locally uniformly bounded above: on compact subsets of $\mathbb C\setminus\Xi$ because $s\le\Psi$, and near $\xi\in\Xi$ by the maximum principle on a small disc about $\xi$ whose boundary does not meet $\Xi$. Let $s_*$ be the upper semicontinuous regularization of $\sup\mathcal S$. It is subharmonic by (S1). Since $\Psi$ is continuous on $\mathbb C\setminus\Xi$, $s_*\le\Psi$ there, and on $\Xi$ this is trivial. So $s_*\in\mathcal S$ is the largest element of $\mathcal S$. Since $\Psi(\bar\zeta)=\Psi(\zeta)$, the function $s_*(\bar\zeta)$ belongs to $\mathcal S$, hence $s_*(\bar\zeta)\le s_*(\zeta)$ for all $\zeta$, i.e. $s_*(\bar\zeta)=s_*(\zeta)$. Let $V=\Psi-s_*\ge0$ (with $V=+\infty$ where $\Psi=+\infty$ or $s_*=-\infty$). $V$ is lower semicontinuous, so $\{V>0\}$ is open.

**Step 2 ($s_*$ is harmonic on $\{V>0\}$).** Let $V(z_0)>0$. By semicontinuity there are $\lambda\in\mathbb R$ and an open disc $B\ni z_0$ with $s_*<\lambda<\Psi$ on $\overline B$. Let $s_B$ be the Poisson modification of $s_*$ in $B$ (S2). It is subharmonic, $s_B\ge s_*$, $s_B=s_*\le\Psi$ off $B$ and $s_B\le\lambda<\Psi$ in $B$. So $s_B\in\mathcal S$, hence $s_B\le s_*$, and $s_*=s_B$ is harmonic in $B$ ($s_B\not\equiv-\infty$ because $s_*$ is integrable on circles).

**Step 3 ($V>0$ off the real line).** On $\{y>0\}$ the function $\Psi$ is harmonic, so $V\geq 0$ is superharmonic there. If $V$ vanished at one point, then $V\equiv0$ on $\{y>0\}$ by the minimum principle, i.e. $s_*=\Psi$ there; but $\Psi(\zeta)\to+\infty$ as $\zeta\to\xi\in\Xi$, while $s_*$ is locally bounded above. So $V>0$ on $\{y>0\}$, and on $\{y<0\}$ by symmetry. Put $E=\{t\in\mathbb R:V(t)=0\}$. $E$ is closed, $E\cap\Xi=\emptyset$, and by Step 2 $s_*$ is harmonic on $\mathbb C\setminus E$; so $V$ is harmonic on $\mathbb C\setminus\mathbb R$. This proves (i).

**Step 4 (proof of (ii)).** Let $\beta\in E$, $r>0$. Then $s_*(\beta)=\Psi(\beta)=-\log|P(\beta)|$ is finite. By the sub-mean value property of $s_*$ and of $\log|P|$,
$$\frac1{2\pi}\int_0^{2\pi}V(\beta+re^{i\theta})d\theta\le\frac{ar}{2\pi}\int_0^{2\pi}|\sin\theta|d\theta-\log|P(\beta)|-s_*(\beta)=\frac{2ar}\pi .\tag{2.1}$$
$V$ is positive and harmonic on $\{y>0\}$; let $\kappa,\mu$ be as in (S4). For $0<\theta<\pi$ and $s\in\mathbb R$ we have $|\beta+re^{i\theta}-s|\le r+|s-\beta|$, so
$$V(\beta+re^{i\theta})\ge r\sin\theta\,\Bigl[\kappa+\frac1\pi\int\frac{d\mu(s)}{(r+|s-\beta|)^2}\Bigr].$$
By symmetry the mean value on the left of (2.1) is at least $\frac{2r}\pi[\dots]$. Hence $[\dots]\le a$ for every $r>0$, and $r\to0$ gives, by monotone convergence, $\kappa+\frac1\pi\int(s-\beta)^{-2}d\mu(s)\le a$. Therefore $V(\beta+iy)=y\,[\kappa+\frac1\pi\int\frac{d\mu(s)}{(s-\beta)^2+y^2}]\le ay$ for $y>0$. For $y<0$ use the symmetry, for $y=0$ $V(\beta)=0$.

**Step 5 (proof of (iii)).** Let $\sigma=\frac1{2\pi}\Delta s_*\ge0$. By Step 3, $\sigma(\mathbb C\setminus E)=0$. If $E=\emptyset$, take $g=0$. Otherwise let $\delta_0=\operatorname{dist}(E,\Xi)>0$, $\beta\in E$ and $0<r<\delta_0$. $\log|P|$ is harmonic on $D(\beta,\delta_0)$, so the mean of $\Psi$ over $|\zeta-\beta|=r$ is $\frac{2ar}\pi+\Psi(\beta)$. With (S3), $s_*\le\Psi$ and $s_*(\beta)=\Psi(\beta)$,
$$\int_0^r\sigma([\beta-t,\beta+t])\frac{dt}t\le\frac{2ar}\pi .\tag{2.2}$$
In particular $\sigma([\beta-t,\beta+t])\le\int_t^{et}\sigma([\beta-\tau,\beta+\tau])\frac{d\tau}\tau\le\frac{2aet}\pi\le2at$ if $et<\delta_0$. So $\sigma$ vanishes on Lebesgue null sets: if $A\subset E$ is null and $\eta>0$, cover $A$ by countably many intervals $A_j$ with $|A_j|<\delta_0/3$, $\sum|A_j|<\eta$, each of which contains a point $\beta_j\in A$; then $A_j\subset[\beta_j-|A_j|,\beta_j+|A_j|]$ and $\sigma(A)\le\sum_j2a|A_j|\le2a\eta$. Hence $\sigma=g\,dt$, $g\ge0$, $g=0$ a.e. off $E$. For almost every $\beta\in E$ we have $\sigma([\beta-t,\beta+t])=2tg(\beta)+o(t)$; divide (2.2) by $r$ and let $r\to0$: $2g(\beta)\le\frac{2a}\pi$.

**Step 6 (proof of (iv)).** Let $q=\frac a\pi-g$; so $0\le q\le\frac a\pi$ and $q=\frac a\pi$ a.e. on $\mathbb R\setminus E$. We show $\int_{\mathbb R}q\,dt\le N$; this gives $\frac a\pi|\mathbb R\setminus E|\le N$, which is (iv). Let $M(r)$ be the mean of $V$ over $|\zeta|=r$ (finite for every $r>0$, since $\log|P|$ and $s_*$ are integrable on circles). Since $\frac1{2\pi}\Delta(a|y|)=\frac a\pi dt$ on $\mathbb R$ and $\frac1{2\pi}\Delta\log|P|=\sum_{\xi\in\Xi}\delta_\xi$, (S3) for $a|y|$, $\log|P|$ and $s_*$ gives for $0<r_1<r_2$
$$M(r_2)-M(r_1)=\int_{r_1}^{r_2}\Bigl[\int_{-t}^tq(\tau)d\tau-\#(\Xi\cap[-t,t])\Bigr]\frac{dt}t .\tag{2.3}$$
*Upper bound for $M$.* By $s_*\ge s_0$, $V\le\Psi-s_0=a|y|-\log|F|=\sum_{\xi\in\Xi}(b|y|-\log|\sin b(\zeta-\xi)|)$. Since $|\sin(u+iv)|^2=\sin^2u+\sinh^2v\ge\sinh^2v$, $V(\zeta)\le N\mathfrak h(b|y|)$ for $y\ne0$, where $\mathfrak h(v)=v-\log\sinh v$ is decreasing on $(0,\infty)$ ($\mathfrak h'=1-\coth v<0$) and $\mathfrak h(v)=\log\frac1v+O(1)$ as $v\to0$. So for $br\ge1$, $M(r)\le\frac N{2\pi}\int_0^{2\pi}\mathfrak h(br|\sin\theta|)d\theta\le M_1:=\frac N{2\pi}\int_0^{2\pi}\mathfrak h(|\sin\theta|)d\theta<\infty$.

*Conclusion.* By (2.3) with $r_1=1/b$ and $M\ge0$, the right-hand side of (2.3) is at most $M_1$ for all $r_2>1/b$. If $\int_{\mathbb R}q\,dt>N$, there were $\eta>0$ and $t_0$ with $[\dots]\ge\eta$ for $t\ge t_0$, and the right-hand side of (2.3) would tend to $+\infty$ as $r_2\to\infty$. So $\int q\,dt\le N$. $\square$

*Remark.* In particular $E\ne\emptyset$ and $|\mathbb R\setminus E|<\infty$. For $\Xi=\{0\text{ with multiplicity }n\}$ one has $\mathbb R\setminus E=(-\frac na,\frac na)$ and $V=n\log\frac{n+\sqrt{n^2-a^2t^2}}{a|t|}-\sqrt{n^2-a^2t^2}$ on it; compare §7.

## 3. The entire function

**Proposition 3.1.** Let $a$, $\Xi$, $E$ be as in Proposition 2.1. There are an entire function $\Theta\not\equiv0$ and real numbers $\lambda_k$ $(k\in\mathbb Z)$ with $\lambda_{k+1}-\lambda_k\ge\frac\pi{2a}$ such that, with an absolute constant $C_9\ge1$,

(i) $\Theta$ has a zero of order at least $m(\xi)$ at every $\xi\in\Xi$;

(ii) $|\Theta(\zeta)|\le C_9e^{2a|\mathrm{Im}\,\zeta|}$ for all $\zeta\in\mathbb C$;

(iii) $|\Theta(\beta+iy)|\ge C_9^{-1}e^{a|y|}$ for all $y\in\mathbb R$, if $\beta\in E$ and $|\beta-\lambda_k|\ge\frac1{8a}$ for all $k$.

*Proof.* Let $W=s_*+a|y|$, a subharmonic function whose Riesz measure is $\omega=(g+\frac a\pi)dt$ on $\mathbb R$; by Proposition 2.1(iii) the density of $\omega$ lies in $[\frac a\pi,\frac{2a}\pi]$ a.e.

*Atomization.* Let $t_0=0$ and let $(t_k)_{k\in\mathbb Z}$ be the increasing sequence with $\omega([t_k,t_{k+1}])=1$. Let $T_k=[t_k,t_{k+1})$; then $|T_k|\in[\frac\pi{2a},\frac\pi a]$, and $t_k\to\pm\infty$ as $k\to\pm\infty$. Let $\lambda_k=\int_{T_k}t\,d\omega(t)$ be the centre of mass. Since the density of $\omega$ is at most $\frac{2a}\pi$ and $\omega(T_k)=1$, $\lambda_k-t_k=\int_{T_k}(t-t_k)d\omega(t)\ge\int_0^{\pi/2a}\tau\frac{2a}\pi d\tau=\frac\pi{4a}$, and in the same way $t_{k+1}-\lambda_k\ge\frac\pi{4a}$. So $\lambda_{k+1}-\lambda_k\ge\frac\pi{2a}$. Put
$$L_k(\zeta)=\log|\zeta-\lambda_k|-\int_{T_k}\log|\zeta-t|d\omega(t),\qquad L=\sum_{k\in\mathbb Z}L_k .$$

($\alpha$) *If $|\zeta-\lambda_k|\ge2\pi/a$, then $|L_k(\zeta)|\le(\pi/a)^2|\zeta-\lambda_k|^{-2}$.* For $t\in T_k$ and $w=\frac{t-\lambda_k}{\zeta-\lambda_k}$ we have $|w|\le\frac12$, $\log|\zeta-t|-\log|\zeta-\lambda_k|=\log|1-w|=-\mathrm{Re}\,w+\varrho$, $|\varrho|\le|w|^2$, and $\int_{T_k}(t-\lambda_k)d\omega(t)=0$.

($\beta$) *If $|\zeta-\lambda_k|<2\pi/a$, then $\log(a|\zeta-\lambda_k|)-\log3\pi\le L_k(\zeta)\le\log2\pi+\frac4\pi$.* Since $\omega(T_k)=1$, $L_k(\zeta)=\log(a|\zeta-\lambda_k|)-\int_{T_k}\log(a|\zeta-t|)d\omega(t)$. Here $a|\zeta-t|\le3\pi$ for $t\in T_k$, and $\int_{T_k}\log(a|\zeta-t|)d\omega(t)\ge-\frac{2a}\pi\int_{|t-x|<1/a}\log\frac1{a|t-x|}dt=-\frac4\pi$.

For given $\zeta$ at most $9$ indices $k$ satisfy $|x-\lambda_k|<2\pi/a$, because of the separation of the $\lambda_k$; these include all $k$ in case ($\beta$). In case ($\alpha$), $|\zeta-\lambda_k|\ge\max(|x-\lambda_k|,2\pi/a)$, so the sum of the bounds in ($\alpha$) is at most $\frac94+2\sum_{j\ge0}(2+\frac j2)^{-2}\le5$. So the series $L$ converges absolutely, and locally uniformly after removal of finitely many terms, and with an absolute constant $C$
$$L\le C\ \text{ on }\mathbb C,\qquad L(\zeta)\ge-C\ \text{ if }a|\zeta-\lambda_k|\ge\tfrac18\text{ for all }k .\tag{3.1}$$
In the sense of distributions $\frac1{2\pi}\Delta L=\sum_k\delta_{\lambda_k}-\omega$. $L$ is continuous on $\mathbb C\setminus\{\lambda_k\}$.

*Definition of $\Theta$.* Let $E_0$ be an entire function whose zeros are exactly the $\lambda_k$, all simple. The locally integrable function $W+L-\log|E_0|$ has distributional Laplacian $2\pi(\omega+\sum\delta_{\lambda_k}-\omega-\sum\delta_{\lambda_k})=0$, so it equals a.e. a harmonic function $\mathrm{Re}\,G$ with $G$ entire. Let $\Theta=PE_0e^G$. (i) is clear. Almost everywhere
$$\log|\Theta|=\log|P|+s_*+a|y|+L=2a|y|-V+L ,\tag{3.2}$$
because $V=a|y|-\log|P|-s_*$. Off the real line all functions in (3.2) are continuous (Proposition 2.1(i)), so (3.2) holds at every point of $\mathbb C\setminus\mathbb R$. Since $V\ge0$, (3.1) gives $|\Theta(\zeta)|\le e^Ce^{2a|y|}$ for $y\ne0$, and for $y=0$ by continuity: (ii). If $\beta$ is as in (iii) and $y\ne0$, then $|\beta+iy-\lambda_k|\ge\frac1{8a}$ for all $k$, and Proposition 2.1(ii) and (3.1) give $\log|\Theta(\beta+iy)|\ge2a|y|-a|y|-C$; for $y=0$ let $y\to0$. $\square$

## 4. Groups and exact multipliers; proof of Theorem 6

Let $0<\varepsilon\le1$, $a=\varepsilon/2$, and let $\Xi$ be a multiset of $N$ points. Take $E$, $\Theta$, $(\lambda_k)$ from §§2, 3 and let
$$E^0=E\setminus\bigcup_k\Bigl(\lambda_k-\frac1{8a},\lambda_k+\frac1{8a}\Bigr),$$
a closed set. By Proposition 3.1(iii), $|\Theta(z)|\ge C_9^{-1}e^{a|\mathrm{Im}\,z|}$ if $\mathrm{Re}\,z\in E^0$. The removed intervals have length $\frac1{4a}$ and their centres have mutual distances $\ge\frac\pi{2a}$. An interval $Q$ meets at most $\frac{2a}\pi(|Q|+\frac1{4a})+1$ of them, so for every bounded interval $Q$
$$|Q\setminus E^0|\le|Q\setminus E|+\frac{|Q|}6+\frac1{3a}.\tag{4.1}$$

**The groups.** Let $\xi_1<\dots<\xi_p$ be the different points of $\Xi$ $(p\le N)$. Call the gap $(\xi_i,\xi_{i+1})$ *open* if $|E^0\cap(\xi_i,\xi_{i+1})|>\frac1a$. Cut $\Xi$ at the open gaps: $\Xi_1,\dots,\Xi_r$ are the maximal sets of consecutive points (with their multiplicities in $\Xi$) which are not separated by an open gap. So $\max\Xi_j<\min\Xi_{j+1}$, and the gap between them is open.

*Proof of (a).* Let $Q_j=[\min\Xi_j,\max\Xi_j]$, and let $p_j$ be the number of different points of $\Xi_j$. Inside $Q_j$ there are $p_j-1$ gaps, none of them open, so $|Q_j\cap E^0|\le(p_j-1)/a$. With (4.1), $|Q_j|\le\frac{p_j-1}a+|Q_j\setminus E|+\frac{|Q_j|}6+\frac1{3a}$, so $\frac56|Q_j|\le\frac{p_j}a+|Q_j\setminus E|$. The $Q_j$ are disjoint, $\sum p_j\le N$, and $|\mathbb R\setminus E|\le\pi N/a$. So
$$\sum_j\operatorname{diam}\Xi_j\le\frac65(1+\pi)\frac Na\le\frac{5N}a=\frac{10N}\varepsilon .\tag{4.2}$$

**The multipliers.** For $1\le j\le r-1$ choose a compact set $E_j\subset E^0\cap(\max\Xi_j,\min\Xi_{j+1})$ with $|E_j|=\frac1a$; this is possible because the gap is open. By (4.1) and $|\mathbb R\setminus E|<\infty$, $E^0$ has infinite measure on each half-line; choose compact sets $E_0\subset E^0\cap(-\infty,\min\Xi_1)$ and $E_r\subset E^0\cap(\max\Xi_r,\infty)$ of measure $\frac1a$. For $0\le j\le r$ let
$$\chi_j(x)=a\,|E_j\cap(x,\infty)|,\qquad u_j(\zeta)=\frac1\pi\int_{\mathbb C}\frac{\bar\partial\chi_j(z)}{\Theta(z)(\zeta-z)}dA(z),\qquad M_j(\zeta)=\chi_j(\mathrm{Re}\,\zeta)-\Theta(\zeta)u_j(\zeta),$$
where $\chi_j$ is also regarded as a function of $z$ through $\mathrm{Re}\,z$. $\chi_j$ is Lipschitz and non-increasing with values in $[0,1]$, $\chi_j'=-a\mathbf 1_{E_j}$ a.e., $\bar\partial\chi_j(z)=-\frac a2\mathbf 1_{E_j}(\mathrm{Re}\,z)$ a.e.; $\chi_j=1$ in a neighbourhood of $\Xi_1\cup\dots\cup\Xi_j$ and $\chi_j=0$ in a neighbourhood of $\Xi_{j+1}\cup\dots\cup\Xi_r$. By the lower bound for $\Theta$,
$$\Bigl|\frac{\bar\partial\chi_j(z)}{\Theta(z)}\Bigr|\le\frac{C_9a}2\mathbf 1_{E_j}(\mathrm{Re}\,z)e^{-a|\mathrm{Im}\,z|},\tag{4.3}$$
a bounded integrable function. By (S6), $u_j$ is continuous and $\bar\partial u_j=\bar\partial\chi_j/\Theta$. Hence $M_j$ is continuous and $\bar\partial M_j=\bar\partial\chi_j-\Theta\bar\partial u_j=0$: **$M_j$ is entire.**

*Zeros.* Let $\xi\in\Xi_l$. In a neighbourhood of $\xi$ in $\mathbb C$, $\bar\partial\chi_j=0$, so $u_j$ is holomorphic there, and $M_j=\mathbf 1_{l\le j}-\Theta u_j$. By Proposition 3.1(i), $M_j-\mathbf 1_{l\le j}$ vanishes at $\xi$ to order at least $m(\xi)$. So for
$$m_j:=M_j-M_{j-1}\quad(1\le j\le r):\qquad m_j-\mathbf 1_{l=j}\text{ vanishes to order}\ge m(\xi)\text{ at every }\xi\in\Xi_l .\tag{4.4}$$

*Exponential type.* By (4.3), for every $\zeta$: $|u_j(\zeta)|\le\frac{C_9a}{2\pi}\bigl[\int_{|z-\zeta|<1/a}\frac{dA(z)}{|z-\zeta|}+a\int_{E_j\times\mathbb R}e^{-a|\mathrm{Im}\,z|}dA(z)\bigr]=\frac{C_9a}{2\pi}\bigl[\frac{2\pi}a+a\cdot\frac1a\cdot\frac2a\bigr]\le2C_9$. So $|M_j(\zeta)|\le1+2C_9^2e^{2a|\mathrm{Im}\,\zeta|}$ and $m_j$ has the same type of bound.

*Bounds on $\mathbb R$.* Let $\varphi(s)=\int_{\mathbb R}\frac{e^{-|y|}dy}{(s^2+y^2)^{1/2}}$. Then $\varphi(s)\le\frac2{|s|}$, and $\varphi(s)\le4+2\log\frac1{|s|}$ for $|s|\le1$ (split at $|y|=|s|$ and $|y|=1$); so $\|\varphi\|_{L^2(\mathbb R)}<\infty$. For $t\in\mathbb R$, (4.3), Proposition 3.1(ii) and the substitution $y\to y/a$ give
$$|M_j(t)-\chi_j(t)|\le C_9|u_j(t)|\le e_j(t):=\frac{C_9^2a}{2\pi}\int_{E_j}\varphi(a(t-x))dx .\tag{4.5}$$
By the Cauchy–Schwarz inequality and $|E_j|=\frac1a$, $e_j(t)^2\le\frac{C_9^4a}{4\pi^2}\int_{E_j}\varphi(a(t-x))^2dx$. The sets $E_j$ are disjoint, so $\sum_{j=0}^re_j(t)^2\le\frac{C_9^4a}{4\pi^2}\int_{\mathbb R}\varphi(a(t-x))^2dx=\frac{C_9^4}{4\pi^2}\|\varphi\|_2^2$. Moreover $\chi_j\ge\chi_{j-1}$ (if $\chi_{j-1}(x)>0$, then $x<\max E_{j-1}<\min E_j$ and $\chi_j(x)=1$), and $\sum_{j=1}^r(\chi_j-\chi_{j-1})=\chi_r-\chi_0\le1$, so $\sum_j(\chi_j-\chi_{j-1})^2\le1$. Since $|m_j|\le(\chi_j-\chi_{j-1})+e_j+e_{j-1}$ on $\mathbb R$,
$$\sum_{j=1}^r|m_j(t)|^2\le C_{10}\qquad(t\in\mathbb R)\tag{4.6}$$
with an absolute constant $C_{10}$. Finally $m_j\in L^2(\mathbb R)$: $\chi_j-\chi_{j-1}$ has compact support, and $e_j(t)\le C_9^2/(\pi a\operatorname{dist}(t,E_j))$.

**The kernels.** By (S5) with $b=2a=\varepsilon$ there are $k_j\in L^2(-\varepsilon,\varepsilon)$ with $m_j(\zeta)=\int_{-\varepsilon}^\varepsilon k_j(y)e^{-i\zeta y}dy$. *Claim:*
$$k_j*v=v_j\ \text{ on }\mathbb R\qquad\text{for all }v\in H(\Xi).\tag{4.7}$$
It is enough to take $v=x^\varrho e^{i\xi x}=(-i\partial_\xi)^\varrho e^{i\xi x}$, $\xi\in\Xi_l$, $\varrho<m(\xi)$. Then $(k_j*v)(x)=(-i\partial_\xi)^\varrho\int k_j(y)e^{i\xi(x-y)}dy=(-i\partial_\xi)^\varrho\bigl[m_j(\xi)e^{i\xi x}\bigr]$, and by (4.4) $m_j(\xi)=\mathbf 1_{l=j}$ and $m_j^{(\nu)}(\xi)=0$ for $1\le\nu\le\varrho$. So the result is $\mathbf 1_{l=j}v$.

*Proof of (b).* Let $J$ be a Borel set. We may assume that the right-hand sides are finite. If $x\in J$ and $|y|\le\varepsilon$, then $x-y\in J^\varepsilon$. So on $J$, $v_j=k_j*(v\mathbf 1_{J^\varepsilon})$ and $v=\sum_jv_j=\sum_jk_j*(v_j\mathbf 1_{J^\varepsilon})$ (apply (4.7) to $v$ and to $v_j$). Let $\hat f(t)=\int f(x)e^{-itx}dx$; then $\widehat{k_j*f}=m_j\hat f$ for $f\in L^2(\mathbb R)$. By Plancherel's theorem and (4.6)
$$\sum_j\int_J|v_j|^2\le\frac1{2\pi}\int_{\mathbb R}\sum_j|m_j|^2|\widehat{v\mathbf 1_{J^\varepsilon}}|^2dt\le C_{10}\int_{J^\varepsilon}|v|^2,$$
$$\int_J|v|^2\le\frac1{2\pi}\int_{\mathbb R}\Bigl|\sum_jm_j\widehat{v_j\mathbf 1_{J^\varepsilon}}\Bigr|^2dt\le\frac1{2\pi}\int_{\mathbb R}\Bigl(\sum_j|m_j|^2\Bigr)\Bigl(\sum_j|\widehat{v_j\mathbf 1_{J^\varepsilon}}|^2\Bigr)dt\le C_{10}\sum_j\int_{J^\varepsilon}|v_j|^2 .$$
This proves Theorem 6 with $C_6=\max(10,C_{10})$. ($J^\varepsilon$ is an analytic set, hence measurable.) $\square$

*Remark 4.1 (coarser partitions).* If the partition $(\Xi_j)$ satisfies (b) and consecutive groups are united to larger groups $G_1,\dots,G_{r'}$, then for the components $v_{G}=\sum_{j\in G}v_j$: $\sum_G\int_J|v_G|^2\le C_6^2\int_{J^{2\varepsilon}}|v|^2$ and $\int_J|v|^2\le C_6^2\sum_G\int_{J^{2\varepsilon}}|v_G|^2$. (Apply the second inequality of (b) to each $v_G$ and then the first to $v$; and the second to $v$, then the first to each $v_G$.)

## 5. Proof of Theorem 5

Apply Theorem 6 with $\varepsilon=\frac14$: $\Xi=\Xi_1\cup\dots\cup\Xi_r$, $n_i=\#\Xi_i$, $L_i=\operatorname{diam}\Xi_i$, $\sum n_i=N$, $\sum L_i\le40N$. Let $I_1=[-\frac34,\frac74]$; then $I_1^\varepsilon=3I$ and $I^\varepsilon=[-\frac14,\frac54]\subset I_1$. Put
$$\langle v,u\rangle_*=\sum_{i=1}^r\int_{I_1}v_i\bar u_i\,dx\qquad(v,u\in H(\Xi)).$$
This is an inner product on $H(\Xi)=\bigoplus H(\Xi_i)$, the subspaces $H(\Xi_i)$ are mutually orthogonal for it, and Theorem 6(b) with $J=I_1$ and with $J=I$ gives
$$C_6^{-1}\|v\|_{L^2(I)}^2\le\sum_i\|v_i\|^2_{L^2(I^\varepsilon)}\le\langle v,v\rangle_*\le C_6\|v\|^2_{L^2(3I)} .$$

*Bases of the groups.* The affine map $x'=\frac12+\frac65(x-\frac12)$ takes $I_1$ onto $3I$. If $f'(x')=(\frac56)^{1/2}f(x)$, then $f\mapsto f'$ is an isometry from $H(\Xi_i)\subset L^2(I_1)$ onto $H(\frac56\Xi_i)\subset L^2(3I)$, and $\operatorname{diam}(\frac56\Xi_i)\le L_i\le K_in_i$ with $K_i:=\max(1,L_i/n_i)$. By (A3) there is an orthonormal basis $(f_{i,l})_{l\le n_i}$ of $H(\Xi_i)$ in $L^2(I_1)$ with $d(x')|f_{i,l}(x)|\le(\frac65)^{1/2}C_3(K_i)$ for $x\in I_1$. For $x\in I$ the distance from $x$ to the end points of $I_1$ is at least $\frac34$, so $d(x')\ge\frac65\cdot\frac34=\frac9{10}$ and
$$\sup_I|f_{i,l}|\le\tfrac{10}9(\tfrac65)^{1/2}C_3(K_i)\le2C_3(K_i).$$

*Average and absorption.* The $N$ functions $f_{i,l}$ together form an orthonormal basis of $(H(\Xi),\langle\cdot,\cdot\rangle_*)$. By (A3), $C_3(K)^2\le C(1+\log K)^8\le C_{11}K$ for $K\ge1$. So
$$\sum_{i,l}\sup_I|f_{i,l}|^2\le\sum_in_i\cdot4C_{11}K_i\le4C_{11}\sum_i(n_i+L_i)\le4C_{11}\cdot41N .$$
Theorem 2 of part A (absorption), applied to the inner product space $(H(\Xi),\langle\cdot,\cdot\rangle_*)$ of functions restricted to $X=I$ (the restriction is injective), gives an orthonormal basis $u_1,\dots,u_N$ of the same space with $\sup_I|u_j|\le(4+\sqrt2)(164C_{11})^{1/2}$ for all $j$. $\square$

*Remark 5.1.* The same proof with $X=[-\frac34+\eta,\frac74-\eta]$ $(0<\eta\le\frac34)$ in the absorption step gives bases that are bounded by $C/\eta$ on this larger interval. By an affine change of variables the theorem holds for every bounded interval $I$ (with $\sup_I|u_j|\le C|I|^{-1/2}$). As noted on the sheet, such a basis gives the Nikolskii-type inequality $\|v\|_{L^\infty(I)}\le C(N/|I|)^{1/2}\|v\|_{L^2(3I)}$ of Borwein and Erdélyi, with a worse constant; note that the proof of Theorem 3 of part A uses this inequality, so this is not a new proof of it.

## 6. Proof of Theorem 7 and Corollary 8 (the inner product of $L^2(3I)$)

Let $\Xi$ have $N$ points and lie in $A_1\cup\dots\cup A_k$, intervals of total length $\le KN$. We may assume that the $A_l$ are disjoint, closed and ordered from left to right, and that each of them meets $\Xi$ (replace overlapping intervals by their union, and drop empty ones; $k$ does not increase). Apply Theorem 6 with $\varepsilon=\frac18$ and let $\Xi_1,\dots,\Xi_r$ be the groups. For every $l$ unite all groups which are contained in $A_l$ (they are consecutive) to one group. The other groups meet at least two of the $A_l$; since the groups are ordered, there are at most $k-1$ of them. We obtain a partition into groups $G_1,\dots,G_{r'}$ with $r'\le2k-1$. The sum of their diameters is at most $\sum_l|A_l|+\sum_i\operatorname{diam}\Xi_i\le(K+8C_6)N$. Let $n_i=\#G_i$, $L_i=\operatorname{diam}G_i$, $K_i=\max(1,L_i/n_i)$ and $v=\sum_iv_i$, $v_i\in H(G_i)$. By Remark 4.1 with $J=I_1:=[-\frac34,\frac74]$ and $2\varepsilon=\frac14$,
$$\sum_i\|v_i\|^2_{L^2(I_1)}\le C_6^2\|v\|^2_{L^2(3I)}\qquad(v\in H(\Xi)).\tag{6.1}$$
By (A3) and the isometry of §5 there are for every $i$ a finite set $Y_i$ and vectors $a_{i,y}\in(H(G_i),L^2(I_1))$ with norm at most $1$ such that for all $f\in H(G_i)$
$$\sum_{y\in Y_i}|\langle f,a_{i,y}\rangle|^2\le C(K_i+1)\|f\|^2_{L^2(I_1)},\qquad\sup_I|f|\le2\max\Bigl\{\|f\|_{L^2(I_1)},3n_i^{1/2}\max_{y\in Y_i}|\langle f,a_{i,y}\rangle|\Bigr\}.\tag{6.2}$$
Let $\mathcal H=H(\Xi)$ with the inner product of $L^2(3I)$, and let $b_{i,y}\in\mathcal H$ be the vector with
$$\langle v,b_{i,y}\rangle_{L^2(3I)}=C_6^{-1}\Bigl(\frac{n_i}N\Bigr)^{1/2}\langle v_i,a_{i,y}\rangle_{L^2(I_1)}\qquad(v\in\mathcal H).$$
By (6.1), $\|b_{i,y}\|\le1$, and
$$\sum_{i,y}|\langle v,b_{i,y}\rangle|^2\le C_6^{-2}\sum_i\frac{n_i}NC(K_i+1)\|v_i\|^2_{L^2(I_1)}\le C\max_i\frac{2n_i+L_i}N\,\|v\|^2\le C(K+1)\|v\|^2 .$$
By (A1) $\mathcal H$ has an orthonormal basis $u_1,\dots,u_N$ with $|\langle u_j,b_{i,y}\rangle|\le C(K)N^{-1/2}$ for all $i,y,j$, i.e. $n_i^{1/2}|\langle(u_j)_i,a_{i,y}\rangle|\le C_6C(K)$. By (6.1) also $\|(u_j)_i\|_{L^2(I_1)}\le C_6$. So (6.2) gives $\sup_I|(u_j)_i|\le C'(K)$ for all $i$, and $\sup_I|u_j|\le r'C'(K)\le2kC'(K)$. This proves Theorem 7. Corollary 8 is the case $k=2$, $A_1=\{0\}$, $A_2=\{D\}$, $K=1$, $N=n+m$. $\square$

*Remark 6.1.* The same proof with $b_{i,y}$ normalized by $C_6^{-1}(K_i+1)^{-1/2}$ instead of $C_6^{-1}(n_i/N)^{1/2}$ gives, for every $\Xi$ and the partition of Theorem 6 into $r$ groups, an orthonormal basis in $L^2(3I)$ with $\sup_I|u_j|\le C\sum_i(\|(u_j)_i\|_{L^2(I_1)}+((n_i+L_i)/N)^{1/2})\le C'\sqrt r$. This is not bounded when there are many groups; for the inner product of $L^2(3I)$ the basis functions would have to be localized in few groups.

## 7. Edge cases and sanity checks

- $N=1$, $r=1$: $M_0$, $M_1$ come from the sets $E_0$, $E_1$ to the left and to the right of $\Xi$; $m_1=M_1-M_0$; everything is as in the general case.
- *Multiple points.* They are treated exactly: $\Theta$ vanishes to order $\ge m(\xi)$, and (4.4), (4.7) are statements about jets. No limit argument is used.
- *One multiple point.* $\Xi=\{0\}$ with multiplicity $n$: $\mathbb R\setminus E=(-\frac na,\frac na)$, of length $\frac{2n}a\le\frac{\pi n}a$; the density $g=\frac a\pi(1-\frac{n^2}{a^2t^2})^{1/2}$ for $|t|>\frac na$ satisfies (iii) and $\int q\,dt=\frac{2n}\pi+\frac{2n}\pi\int_1^\infty(1-(1-\tau^{-2})^{1/2})d\tau=\frac{2n}\pi+\frac{2n}\pi(\frac\pi2-1)=n$, in agreement with Step 6 of Proposition 2.1. Up to elementary factors $\Theta$ is then a Bessel function $J_n(a\zeta)$ times a function without influence on the picture. This is the phase-space picture of $\mathcal P_{n-1}$: local frequencies $\lesssim n$ in the interior of the interval.
- *Two clusters $n=m$, $D=Kn$.* For $K\ge K_0$ the theorem gives the groups $\{0^{(n)}\}$, $\{D^{(n)}\}$ and the inequality $\|v_1\|^2_{L^2(I_1)}+\|v_2\|^2_{L^2(I_1)}\le C\|v_1+v_2\|^2_{L^2(3I)}$ with an absolute constant. The interval on the left cannot be replaced by $3I$: numerically the cosine of the angle between the two summands in $L^2(3I)$ tends to $1$ as $n\to\infty$ with $K$ fixed (boundary layers of width $\sim K^{-2}$ at the end points). So the loss of $\varepsilon$ in (b) is necessary.
- *Why a naive rule for the cuts fails.* Let $\Xi=\{0\}\cup\{2^i\text{ with multiplicity }m_i=\lfloor2^i/K\rfloor,\ i_0\le i\le M\}$, $2^{i_0}\ge20K$. Every gap is $\ge cK$ times the number of all points in its neighbourhood of comparable size, but for fixed $K$ the distance $\delta$ in $L^2(3I)$ from the function $1$ to the span of the other functions tends to $0$ as $M\to\infty$. *Proof.* There is $h\in L^2(3I)$, $\|h\|=1/\delta$, orthogonal to the other functions, with $\int h=1$. $F(\zeta)=\int_{3I}h(x)e^{-i\zeta x}dx$ (up to conjugation) satisfies $F(0)=1$, $|F|\le A:=\sqrt3/\delta$ on $\mathbb R$, has exponential type $\le2$ and vanishes at $2^i$ to order $m_i$. By Bernstein's inequality and Taylor's formula $|F(t)|\le A(2e|t-2^i|/m_i)^{m_i}\le A2^{-m_i}$ for $|t-2^i|\le m_i/(4e)$. By the Poisson majorization of $\log|F|$ in the half-plane, the function $\log(Ae^{2|y|}/|F|)\ge0$ is at least $c\sum_im_i^2/4^i\ge c'(M-i_0)/K^2$ on the disc $D(i,\frac12)$. Since $\log|F|$ is subharmonic, $0=\log|F(0)|\le\frac1{4\pi}\int_{D(0,2)}\log|F|\,dA\le\log A+4-c''(M-i_0)/K^2$. So $A\to\infty$. $\square$ So a rule that cuts at every gap that is long compared with the neighbouring groups is wrong. The obstacle problem does the bookkeeping: (4.2) bounds only the *sum* of the diameters, and single groups may have $\operatorname{diam}\Xi_i\gg\#\Xi_i$; these are compensated by the slow growth of $C_3(K)$ and by absorption.
- *Numerics* (`code_A2/split_check.py`, not used). The obstacle problem was solved numerically for $a=\frac18$ ($\varepsilon=\frac14$), $\Xi$ was cut at the open gaps (without the correction by the $\lambda_k$), and the best constants in (b) were computed with 60 digits: for two clusters of 8 points at distances 200 and 400, for 26 random points in $[0,2600]$ and for 9 clusters of sizes $6,1,4,1,1,7,2,1,3$ with random gaps the constants for $J=I_1$ and $J=I$ were at most $1.000$, and $|\mathbb R\setminus E|$ was between $0.63$ and $0.68$ times the bound $\pi N/a$. For one point of multiplicity 12 the computed length of $\mathbb R\setminus E$ is $191.8$ (exact value $192$).

## 8. Match with the sheet and what stays open

Sheet N187, "Precise restatement": *Is there an absolute constant $C$ such that for every $N$ and all $\xi_1<\dots<\xi_N$ there exist a weight $w$ with $C^{-1}\mathbf 1_I\le w\le C\mathbf 1_{3I}$ and a basis of $H$ that is orthonormal in $L^2(w)$ and bounded by $C$ on $I$? (More generally one may allow any inner product $\langle\cdot,\cdot\rangle_*$ on $H$ with $C^{-1}\|v\|^2_{L^2(I)}\le\langle v,v\rangle_*\le C\|v\|^2_{L^2(3I)}$.)*

- **Second form (any inner product): answered, yes** (Theorem 5), for all multisets. The source only speaks of "a perturbation of the inner product of $H$ which permits an orthonormal basis consisting of functions with universally bounded $L^\infty$ norm", and it uses only the two inequalities; Theorem 5 gives exactly this. Same normalization ($e^{i\xi x}$, $I=[0,1]$).
- **First form (a weight):** proved for frequency sets in $k$ intervals of total length $\le KN$ with constant $C(K)k$ and $w=\mathbf 1_{3I}$ (Theorem 7; $k=1$ is Theorem 3 of part A). In particular the "smallest open test case" of the sheet, two polynomial clusters, is settled for all sizes and all distances (Corollary 8). *Open:* a weight for general $\Xi$ (many groups).
- The general inner product here is far from exotic: it is $\int_{I_1}|v|^2$ with the cross terms between different groups removed.

## 9. Literature and novelty

- The question: F. Nazarov, R. Oberlin, C. Thiele, Math. Res. Lett. 17 (2010), 529–545, §1. No later paper that treats it was found (searches of the first and second sweep in `catalog/recheck/`; see also part A, §10).
- The obstacle problem for subharmonic functions/partial balayage is classical (for example B. Gustafsson, M. Sakai, and the theory of quadrature domains). Its use for entire functions of exponential type with a majorant is in the circle of ideas of the Beurling–Malliavin multiplier theorem (P. Koosis, *The Logarithmic Integral* I, II). Entire functions with prescribed zeros and a $\bar\partial$-correction are standard in interpolation theory (K. Seip, *Interpolation and Sampling in Spaces of Analytic Functions*, AMS 2004).
- "Clustered" Ingham inequalities with divided differences (C. Baiocchi, V. Komornik, P. Loreti, *Ingham–Beurling type theorems with weakened gap conditions*, Acta Math. Hungar. 97 (2002), 55–95; S. Avdonin, W. Moran, *Ingham-type inequalities and Riesz bases of divided differences*, Int. J. Appl. Math. Comput. Sci. 11 (2001), 803–820) assume a uniform bound for the number of points per unit length and have constants depending on it. We did not find a statement like Theorem 6, in which the constant is independent of the multiplicities and of $N$.
- Theorem 1 and Theorem 2 of part A: see part A, §10.

## 10. Steps an auditor should attack hardest

1. Proposition 2.1, Step 4: the inequality $V(\beta+iy)\le a|y|$ at every contact point (sub-mean value property in circles of all radii plus the Herglotz formula). Everything rests on it.
2. Proposition 2.1, Step 6: $\int q\,dt\le N$ (the only place where maximality of $s_*$ is used quantitatively, through the competitor $s_0$).
3. Proposition 2.1, Step 5: absolute continuity and the bound $g\le a/\pi$ (needed for the lower bound of the density of $\omega$ and for the uniform atomization).
4. Proposition 3.1: the identity (3.2) off the real line and its use on vertical lines.
5. §4: $M_j$ is entire although $\chi_j'$ is only a bounded measurable function; the zeros of $M_j-\mathbf 1_{l\le j}$ with multiplicity; the bound (4.6) uses that all $|E_j|$ are equal to $1/a$ and that the $E_j$ are disjoint.
6. (4.2): only the sum of the diameters is bounded; §5 uses it only through $\sum_in_i\max(1,L_i/n_i)\le41N$.
7. (A1): the growth $C_1(B)=O(\log^4B)$ claimed in a remark of part A; §5 needs only $C_1(B)^2\le CB$.

## 11. Proposed sheet text (LaTeX)

```latex
\textbf{Answer: yes, if a general inner product is allowed (constructor, audit pending).}
There is an absolute constant $C$ such that for every $N$ and every multiset $\Xi$ of $N$ real
frequencies the space $H(\Xi)$ carries an inner product with
$C^{-1}\|v\|^2_{L^2(I)}\le\langle v,v\rangle_*\le C\|v\|^2_{L^2(3I)}$ and an orthonormal basis for it that is
bounded by $C$ on $I$. This is the perturbation of the inner product asked for in the source. The inner
product is $\sum_i\int_{I_1}v_i\bar u_i$, $I\subset I_1\subset3I$, for a partition of $\Xi$ into consecutive
groups $\Xi_i$ with $\sum_i\operatorname{diam}\Xi_i\le CN$ for which
$\sum_i\|v_i\|^2_{L^2(J)}\le C\|v\|^2_{L^2(J^\varepsilon)}$ and
$\|v\|^2_{L^2(J)}\le C\sum_i\|v_i\|^2_{L^2(J^\varepsilon)}$, $\varepsilon=\frac14$.
The groups come from the largest subharmonic minorant of $a|\mathrm{Im}\,\zeta|-\sum_{\xi\in\Xi}\log|\zeta-\xi|$.
For the version with a weight: if $\Xi$ lies in $k$ intervals of total length $\le KN$, then $L^2(3I)$ itself has
an orthonormal basis of $H(\Xi)$ bounded by $C(K)k$ on $I$; in particular two polynomial clusters of any sizes at
any distance have a $C$-good pair with $w=\mathbf 1_{3I}$. A weight for general $\Xi$ is still open.
```

## 12. Errata after the audit (22 December 2026, 00:21 PT; credits, wording and one proof added; no statement and no proof is changed)

The hostile audit (`audit_hostile_A2.md`) and the blind reconstruction of level 2 (`blind_reconstruction_B.md`, own complete proofs) found Theorems 5, 6, 7 and Corollary 8 correct as stated. The following texts replace or complete the places named in them.

**F1 (§8, what the source asks).** The published version (p. 530), where $H$ is a subspace of $L^2(3I)$, says: "find an (almost) orthonormal basis of the Hilbert space - or an appropriate perturbation of the Hilbert space - which consists of functions with universally bounded $L^\infty$ norm, independent of $N$". No version fixes the class of perturbations; the weight is a reading of this project. Instead of "it uses only the two inequalities" read: "its purpose needs only the upper inequality and the bound on $I$". Theorem 5 gives existence; it is not a construction.

**F2 (§9, literature to be added).** P. Koosis, *La plus petite majorante surharmonique et son rapport avec l'existence des fonctions entières de type exponentiel jouant le rôle de multiplicateurs*, Ann. Inst. Fourier 33 (1983), no. 1, 67–107 (the closest precedent for §§2–3); Y. Domar, Ark. Mat. 3 (1958), 429–440 (largest subharmonic minorants); V. I. Vasyunin, Trudy Mat. Inst. Steklov 130 (1978), 5–49, and S. A. Avdonin, S. A. Ivanov, St. Petersburg Math. J. 13 (2002), 339–351, arXiv:math/0103160 (groups of close frequencies, finite unions of separated sets); D. Cai, X. Chen, X. Shao, Y. Wang, arXiv:2608.06385 (2026), Theorem 5.2 and Claim 5.4 (almost orthogonal groups of arbitrary frequencies, diameters bounded by powers of the number of frequencies). The credits of F1 in §13 of `constructor_A.md` belong to Theorem 1 of part A.

**F3 (§7, angle).** The angle between the two clusters in $L^2(3I)$ does tend to $0$ for fixed $K$: numbers and a short proof are in `audit_hostile_A2.md`, §7. The statement is not used.

**F4 (notation).** The entire function $E_0$ in the proof of Proposition 3.1 is not the compact set $E_0$ of §4.

**F5 (§11).** The proposed text is replaced by the text on the sheet N187.

**Remark.** In Theorem 7 the bound can be improved to $C((1+K)k)^{1/2}$ with an absolute constant $C$ (audit, §1, and blind reconstruction, Section 6, by two different arguments). Theorem 6 holds for every $\varepsilon>0$, by scaling.
