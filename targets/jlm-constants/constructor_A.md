# Constructor A — target `jlm-constants` (P067-Q6): the exact constant in the JLM law for $\tfrac12<\alpha<1$

First pass, 2026-12-06. Constructor A; no other role's file was read.

**Tags.**
- **[proved]**: a complete proof is written in this file. Per `targets/ROLES.md` this means *claimed, audit pending*; nothing counts as proved until a hostile audit and a blind reconstruction both rate it VALID.
- **[cited]**: a published result, quoted with its hypotheses and its location in the TeX sources under `data/src/`.
- **[numerical]**: evidence only; never used in a proof.
- **[heuristic]**: not a claim.

**Notation clash.** The ICM question writes $r$ for the radius and $\delta$ for the deviation parameter. NSV write $R$ for the radius, $r$ for arc lengths, and $\delta(f,\gamma)$ for centred argument increments. Here the radius is always $R$, and $\delta(f,\gamma)$ is as in NSV. The deviation parameter is $x$, except in Corollary 2, where it is the question's $\delta$.

Throughout,
$$c_1:=\frac{\zeta(3/2)}{4\sqrt\pi}=0.36846\,87400\,11322\ldots,\qquad \frac1{2c_1}=\frac{2\sqrt\pi}{\zeta(3/2)}=1.35696\,72151\,41875\ldots$$

---------------------------------------------------------------------------------------------------------------------

## 0. Results

**Theorem 1** [proved]. Let $t_R>0$ satisfy
$$\text{(H)}\qquad \frac{t_R}{\sqrt R}\to\infty\quad\text{and}\quad \frac{t_R(\log R)^{15}}{R}\to0\qquad(R\to\infty),$$
and put $a_R:=t_R^2/R$. Then for every $x>0$
$$\lim_{R\to\infty}\frac1{a_R}\log\mathbb P\{n(R)-R^2>x\,t_R\}=\lim_{R\to\infty}\frac1{a_R}\log\mathbb P\{n(R)-R^2<-x\,t_R\}=-\frac{x^2}{2c_1},$$
and the same holds with $\ge,\le$ in place of $>,<$. Moreover, as $R\to\infty$ the variable $(n(R)-R^2)/t_R$ satisfies the large deviation principle with speed $a_R$ and good rate function $I(z)=z^2/(2c_1)$.

**Corollary 2** [proved, from Theorem 1]. For every $\alpha\in(\frac12,1)$ and every $\delta>0$,
$$\lim_{R\to\infty}\frac{\log\mathbb P\{|n(R)-R^2|>\delta R^\alpha\}}{R^{2\alpha-1}}=-\frac{\delta^2}{2c_1}=-\frac{2\sqrt\pi}{\zeta(3/2)}\,\delta^2=-1.35696\ldots\,\delta^2 .$$
- Each one-sided probability ($n(R)-R^2>\delta R^\alpha$, or $<-\delta R^\alpha$) has the same limit.
- So for $\alpha\in(\frac12,1)$ the limit asked for in the ICM question exists. Its value does not depend on $\alpha$, and it is the value one would get if $n(R)$ were Gaussian with variance $c_1R\sim\operatorname{Var}n(R)$.
- On this range, the corollary also removes the $R^{\pm\epsilon}$ loss in NSV's Theorem 1 ($e^{-R^{\phi+\epsilon}}<\mathbb P<e^{-R^{\phi-\epsilon}}$).

**Auxiliary results:**
- Proposition 3 (variance, $\operatorname{Var}n(R)=c_1R+O(1)$) [proved, from the cited NS variance theorem].
- Lemma 4 (circular arcs are good curves) [proved].
- Lemma 5 (moments of arc increments) [proved, from NSV Lemma 10].
- Lemma 6 (decoupling for long arcs separated by short gaps) [proved, from NSV Lemmas 5, 8, 11].
- Proposition 7 (variance of the long-arc sum) [proved].

**What is new relative to NSV** (to be checked by the literature role):
- The exact constant on $(\frac12,1)$.
- The block geometry: long arcs of length $(\log R)^3$ separated by gaps of length $\asymp\sqrt{\log R}$, instead of unit arcs separated by gaps of length $R^\epsilon$.
- Lemma 6: an extension of NSV Lemma 12 to arcs of polylogarithmic length, with an $L^2$ bound.
- Identifying the constant through the exact NS variance formula plus $L^2$ decoupling, with no cumulant bounds.

I did not search for prior moderate-deviation results for GEF zero counts.

---------------------------------------------------------------------------------------------------------------------

## 1. Setting and cited results

### 1.1 Notation and elementary facts

$f(z)=\sum_{k\ge0}\zeta_kz^k/\sqrt{k!}$, where the $\zeta_k$ are i.i.d. standard complex Gaussians (density $\pi^{-1}e^{-|w|^2}$). A *GEF* is any random entire function with this law. Write $f^*(z):=|f(z)|e^{-|z|^2/2}$.

- **(F1) Translations** (NSV §2.2). For $w\in\mathbb C$, $T_wf(z):=f(z+w)e^{-z\bar w-|w|^2/2}$ is a GEF, since its covariance kernel is $e^{z\bar z'}$. Also $|T_wf(z)|e^{-|z|^2/2}=f^*(z+w)$.
- **(F2) Rotations.** For $|\omega|=1$, $z\mapsto f(\omega z)$ is a GEF.
- **(F3) Zeros on curves.** The zero set is a point process with first intensity $\pi^{-1}dA$ (Edelman–Kostlan). So for a fixed rectifiable curve $\gamma$, a.s. $f$ has no zero on $\gamma$. Write $n(R):=\#\{f=0\}\cap\{|z|\le R\}$; then $\mathbb En(R)=R^2$.
- **Argument increments.** For a fixed oriented piecewise-$C^1$ compact curve $\gamma$, $\Delta_\gamma\arg f$ is the increment of a continuous branch of $\arg f$ along $\gamma$. Set $\delta(f,\gamma):=\Delta_\gamma\arg f-\mathbb E\Delta_\gamma\arg f$. The expectation is finite for all curves used below, by [N10].
- **(F4) Mean increment and argument principle** (NSV, Outline item 1, TeX lines 271–281). For an arc $I\subset R\mathbb T$ oriented counterclockwise, $\mathbb E\Delta_I\arg f=|I|\,R$, where $|I|$ is the length. If $R\mathbb T$ is partitioned into finitely many arcs $I$, then a.s.
$$\textstyle\sum_I\delta(f,I)=2\pi\,(n(R)-R^2).$$
- **(F5) Re-centring** (NSV, Outline item 2, TeX lines 294–297). If $w$ is the midpoint of $I$ and $\tilde I:=I-w$, then $\delta(f,I)=\delta(T_wf,\tilde I)$. Indeed $\arg T_wf(z)=\arg f(z+w)-\operatorname{Im}(z\bar w)+\mathrm{const}$, and the deterministic term cancels after centring.
- **(F6) Geometry.** Let $I\subset R\mathbb T$ be an arc of length $s<2\pi R$ with midpoint $w$.
  - The point of $I$ at arc-distance $u\le s/2$ from $w$ is at distance $2R\sin\frac u{2R}$ from $w$, which increases in $u$.
  - So $\tilde I\subset\{|z|\le2R\sin\frac s{4R}\}\subset\{|z|<\frac s2\}$.
- **(F7) Equal laws.** Let $I\subset R\mathbb T$ be an arc and $|\omega|=1$. By (F2), $\delta(f,\omega I)\overset d=\delta(f,I)$. By (F1) and (F5), both have the law of $\delta(g,\tilde I)$ for any GEF $g$. Moreover $\widetilde{\omega I}=\omega\tilde I$.

### 1.2 Cited results (with hypotheses)

**[NS-Var]** [cited]. F. Nazarov, M. Sodin, *Fluctuations in random complex zeroes: asymptotic normality revisited*, IMRN 2011, no. 24, 5720–5759, arXiv:1003.4251, Theorem 1.1. TeX: `data/src/P064/main.tex`, lines 290–302; this is also Theorem 1.1 of the ICM survey, `data/src/P067/ICM2010-final.tex`, lines 198–212.

For every non-zero real $h\in L^1\cap L^2(\mathbb R^2)$ and $R>0$, set $n(R,h):=\sum_{f(a)=0}h(a/R)$ and $\hat h(\lambda):=\int h(x)e^{-2\pi i\langle\lambda,x\rangle}dA(x)$. Then
$$\operatorname{Var}n(R,h)=R^2\!\int_{\mathbb R^2}|\hat h(\lambda)|^2M(\lambda/R)\,dA(\lambda),\qquad M(\lambda)=\pi^3|\lambda|^4\sum_{a\ge1}a^{-3}e^{-\pi^2|\lambda|^2/a},$$
and $M(\lambda)\simeq\min(|\lambda|^4,1)$ (ibid. line 304).

The NS proof is written for $h\in C^2_0$, followed by "it is possible to show that both sides … are continuous functionals in $L^1\cap L^2$" (line 608). §2 gives this extension for the only function used here, $h=\mathbf 1_{\mathbb D}$.

**[N5] almost independence** [cited]. NSV (CMP 284 (2008), arXiv:0707.3863 v2) Lemma 5, TeX `data/src/P042/JLM_15.tex` lines 738–755.

There is a numerical constant $A>1$ with the following property. Take a finite family of pairwise disjoint disks $D(w_j,r_j+A\rho_j)$ with $r_j\ge1$ and $\rho_j\ge\max(1,\sqrt{\log r_j})$. Then one can write $T_{w_j}f=f_j+h_j$, where the $f_j$ are independent GEFs and
$$\mathbb P\{\max_{z\in r_j\mathbb D}|h_j(z)|e^{-|z|^2/2}\ge e^{-\rho_j^2}\}\le2\exp(-\tfrac12e^{\rho_j^2}).$$

The coupling is built in NSV's Appendix (lines 2144–2172). It may use extra independent Gaussians ("we choose $\zeta_{ik}$, $k>R_i^2$, in such a way that the whole family … is independent"). So $f$ and all the $f_j$ live on one, possibly enlarged, probability space. Probabilities of events depending only on $f$ are unaffected.

**[N8]** [cited]. NSV Lemma 8, lines 827–833. Let $f$ be a GEF and $\gamma$ a curve of length at most $r$, with $r\ge1$. Then for $0<\epsilon\le\frac14$,
$$\mathbb P\{\min_\gamma f^*<\epsilon\}<100\,r\,\epsilon\sqrt{\log(1/\epsilon)}.$$

**[N10]** [cited]. NSV Lemma 10, lines 997–1010, with the numerical constant $B>1$ of NSV Lemma 9 (lines 924–933).

A piecewise-$C^1$ curve $\gamma\subset r\mathbb D$ is *good* (lines 918–921) if its length is at most $r$ and $|\Delta_\gamma\arg(z-\zeta)|\le2\pi$ for every $\zeta\in\mathbb C\setminus\gamma$.

Statement: let $r\ge1$, let $\gamma\subset r\mathbb D$ be a good curve, let $m\ge25B$, and let $f$ be a GEF. Then
$$\mathbb P\{|\delta(f,\gamma)|\ge mr^2\}\le2\exp\Big(-\frac{m^2r^4}{16B^2\log m}\Big).$$

**[N11] few arcs with large increments** [cited]. NSV Lemma 11, lines 1133–1164.

Setting. Fix $r\ge1$ and a collection of $N\le2\pi R/r$ disjoint arcs $\{I_j\}_{j\le N}$ of length $r$ on $R\mathbb T$. Given $\Lambda\ge1$ and an integer $L$, define two events:
- $\Omega_1(r,R,\Lambda,L)$: some sub-collection $\{I_j\}_{j\in J}$ of $L$ arcs has $\sum_J|\delta(f,I_j)|\ge\Lambda$.
- $\Omega_2(r,R,\Lambda,L)$: the same with $\sum_J|\delta(f_j,\tilde I_j)|$, where $f_1,\dots,f_N$ are independent GEFs and $\tilde I_j=I_j-w_j$.

Statement: if $R$ is sufficiently big, $R^{1/2}\le\Lambda\le R^2$ and $1<L<b\Lambda/(r^2+\log R)$ with a small numerical constant $b>0$, then $\mathbb P(\Omega_i)\le e^{-b_1r^2\Lambda}$ for $i=1,2$, with a numerical constant $b_1>0$.

What I checked in the proof (lines 1167–1477):
1. "$R$ sufficiently big" means $R\ge R_*$ with $R_*$ numerical, depending only on $A$ and $B$. The proof uses only:
   - $\Lambda\ge R^{1/2}$;
   - $r^2<b\Lambda$, which follows from the hypothesis on $L$;
   - the count $e^{C''L\log R}$ of the data $(J,\{m_j\})$, where $C''$ is numerical because $N\le2\pi R$ and $m_jr^2\le\Lambda\le R^2$.
2. The only geometric input is line 1390, $|w_j-w_k|=2R\sin\frac{|j-k|_*r}{2R}$, written for a tiling, with $|j-k|_*$ the cyclic distance mod $N$.
   - For any collection of disjoint arcs of length $r$ listed in cyclic order, the arcs strictly between $I_j$ and $I_k$ on either side are whole arcs of length $r$. So the shorter arc between $w_j$ and $w_k$ has length in $[|j-k|_*r,\pi R]$.
   - Hence $|w_j-w_k|\ge2R\sin\frac{|j-k|_*r}{2R}$, and this inequality is all the proof uses.
3. [N10] is applied to the curves $\tilde I_j$, which are good by Lemma 4 below.

So [N11] holds as stated for every such collection, not only for tilings.

**[GE] Gärtner–Ellis** [cited]. Dembo–Zeitouni, *Large Deviations Techniques and Applications*, 2nd ed. (1998), Thm 2.3.6, specialised to $d=1$ and speed $1/\epsilon=a_R$.

Let $Z_R$ be real random variables and $a_R\to\infty$. Suppose $\Lambda(\lambda):=\lim_R a_R^{-1}\log\mathbb Ee^{\lambda a_RZ_R}$ exists in $\mathbb R$ for every $\lambda\in\mathbb R$, and $\Lambda$ is differentiable. Then $\Lambda$ is essentially smooth and lower semicontinuous, and $Z_R$ satisfies the LDP with speed $a_R$ and good rate function $\Lambda^*(z)=\sup_\lambda(\lambda z-\Lambda(\lambda))$:
- $\limsup a_R^{-1}\log\mathbb P(Z_R\in F)\le-\inf_F\Lambda^*$ for closed $F$;
- $\liminf a_R^{-1}\log\mathbb P(Z_R\in G)\ge-\inf_G\Lambda^*$ for open $G$.

**[EE] Exponential equivalence** [cited]. Dembo–Zeitouni Thm 4.2.13. Suppose $Z_R$ satisfies an LDP with good rate function $I$ at speed $a_R$, and $Z'_R$ (on the same space) satisfies $\lim a_R^{-1}\log\mathbb P(|Z_R-Z'_R|>\eta)=-\infty$ for every $\eta>0$. Then $Z'_R$ satisfies the same LDP.

**[Bessel]** [cited]. DLMF 10.14.4 gives $|J_1(u)|\le u/2$ for $u\ge0$. The Hankel expansion (DLMF 10.17.3, with the remainder bounds of §10.17(iii)) gives $J_1(u)=\sqrt{2/(\pi u)}\,(\cos(u-\frac{3\pi}4)+O(u^{-1}))$ uniformly for $u\ge1$. Hence
$$uJ_1(u)^2=\tfrac1\pi(1-\sin2u)+e_1(u),\qquad |e_1(u)|\le C_J/u\quad(u\ge1),$$
with $C_J$ numerical. The disk transform is $\hat{\mathbf 1}_{\mathbb D}(\lambda)=J_1(2\pi|\lambda|)/|\lambda|$, from $(tJ_1(t))'=tJ_0(t)$.

---------------------------------------------------------------------------------------------------------------------

## 2. The variance

**Proposition 3** [proved, from NS-Var]. $|\operatorname{Var}n(R)-c_1R|\le C$ for all $R\ge1$, with $C$ numerical.

*Proof.*

*(i) Extension of [NS-Var] to $h=\mathbf 1_{\mathbb D}$.*
- Let $\phi\ge0$ be smooth, supported in $\mathbb D$, with $\int\phi=1$. Set $\phi_\epsilon=\epsilon^{-2}\phi(\cdot/\epsilon)$ and $h_\epsilon=\mathbf 1_{\mathbb D}*\phi_\epsilon\in C_0^\infty$, for $\epsilon<1$.
- Then $0\le h_\epsilon\le\mathbf 1_{2\mathbb D}$, and $h_\epsilon(x)\to\mathbf 1_{\mathbb D}(x)$ for $|x|\ne1$.
- By (F3), a.s. no zero lies on $|z|=R$. So $n(R,h_\epsilon)\to n(R)$ a.s., with $0\le n(R,h_\epsilon)\le n(2R)$.
- $\mathbb En(2R)^2<\infty$. By Jensen's formula, $n(2R)\log2\le\log\max_{|z|=4R}|f|-\log|\zeta_0|$, and both terms on the right have all moments.
- By dominated convergence, $\operatorname{Var}n(R,h_\epsilon)\to\operatorname{Var}n(R)$.
- On the Fourier side, $\hat h_\epsilon=\hat{\mathbf 1}_{\mathbb D}\cdot\hat\phi(\epsilon\,\cdot)$, with $|\hat\phi|\le1$ and $\hat\phi(\epsilon\lambda)\to1$. Also $M$ is bounded and $\hat{\mathbf 1}_{\mathbb D}\in L^2$. So the right-hand side converges by dominated convergence too.

*(ii) Reduction to one variable.* Write $\mathsf m(\sigma):=\pi^3\sigma^4\sum_{a\ge1}a^{-3}e^{-\pi^2\sigma^2/a}$ and $q(\sigma):=\mathsf m(\sigma)/\sigma^2$. Polar coordinates and $u=2\pi|\lambda|$ give
$$V(R):=\operatorname{Var}n(R)=2\pi R^2\!\int_0^\infty\frac{J_1(u)^2}{u}\,\mathsf m\Big(\frac u{2\pi R}\Big)du=\frac1{2\pi}\int_0^\infty uJ_1(u)^2\,q\Big(\frac u{2\pi R}\Big)du .$$

*(iii) Properties of $q$.* Each $q_a(\sigma):=\pi^3a^{-3}\sigma^2e^{-\pi^2\sigma^2/a}$ is unimodal, rising from $0$ and falling back to $0$, with maximum $\pi/(ea^2)$.
- (q1) $0\le q(\sigma)\le\min(\pi^3\zeta(3)\sigma^2,\ \pi^3/(6e))$. The second bound uses $e^{-y}\le1/(ey)$.
- (q2) $\int_0^\infty q=\pi^3\sum_aa^{-3}\cdot\frac{\sqrt\pi}4(a/\pi^2)^{3/2}=\frac{\sqrt\pi}4\zeta(\frac32)=\pi c_1$.
- (q3) $\int_0^\infty|q'|\le\sum_a2\max q_a=\frac{2\pi}e\zeta(2)=\frac{\pi^3}{3e}$.
- (q4) $q(\sigma)\le\frac8{\pi\sigma^2}$ for $\pi^2\sigma^2\ge2$. Proof: for $c\ge2$,
$$\sum_aa^{-3}e^{-c/a}\le\sum_{a\le c}\frac6{c^3}+\sum_{a>c}a^{-3}\le\frac6{c^2}+\frac2{c^2}.$$
Hence $q\to0$ at $\infty$, and $\int_0^\infty q(\sigma)\sigma^{-1}d\sigma<\infty$.

*(iv) Estimate.* Put $g(u):=q(u/(2\pi R))$ and split the integral using [Bessel]:
$$V(R)=\underbrace{\tfrac1{2\pi}\!\int_0^1\!uJ_1^2g}_{V_0}+\underbrace{\tfrac1{2\pi^2}\!\int_1^\infty\! g}_{V_1}\ \underbrace{-\tfrac1{2\pi^2}\!\int_1^\infty\!\sin(2u)\,g}_{V_2}+\underbrace{\tfrac1{2\pi}\!\int_1^\infty\! e_1g}_{V_3}.$$
- $V_0$: by $|J_1(u)|\le u/2$ and (q1), $0\le V_0\le\frac{\zeta(3)}{192R^2}$.
- $V_1$: by (q2) and (q1),
$$V_1=\frac R\pi\Big(\int_0^\infty q-\int_0^{1/(2\pi R)}q\Big)=c_1R-\theta,\qquad 0\le\theta\le\frac{\zeta(3)}{24\pi R^2}.$$
- $V_2$: integrate by parts. The boundary term at $\infty$ vanishes by (q4). Then
$$\Big|\int_1^\infty\sin(2u)g\Big|\le\tfrac12g(1)+\tfrac12\int|g'|\le\frac{\pi^3}{12e}+\frac{\pi^3}{6e},$$
so $|V_2|\le\frac\pi{8e}$.
- $V_3$: $|V_3|\le\frac{C_J}{2\pi}\int_{1/(2\pi R)}^\infty q(\sigma)\sigma^{-1}d\sigma\le\frac{C_J}{2\pi}\int_0^\infty q(\sigma)\sigma^{-1}d\sigma<\infty$.

Adding the four pieces proves the proposition. $\square$

[numerical] `code_A/variance_formula.py` evaluates (ii) by quadrature:

| $R$ | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|
| $V(R)-c_1R$ | 0.0199 | 0.0091 | 0.0045 | 0.0023 | 0.0012 | 0.0007 |

This is roughly $0.04/R$, and $\pi^{-1}\int q$ reproduces $c_1$ to $10^{-11}$.

---------------------------------------------------------------------------------------------------------------------

## 3. Arc increments

**Lemma 4** [proved]. Let $\gamma$ be a closed arc of a circle, not the whole circle, with either orientation. Then $|\Delta_\gamma\arg(z-\zeta)|\le2\pi$ for every $\zeta\in\mathbb C\setminus\gamma$. Consequently, if $I\subset R\mathbb T$ is an arc of length $r\in[1,2\pi R)$, then $\tilde I=I-w$ is a good curve in $r\mathbb D$ in the sense of [N10].

*Proof.* Let $c$ be the chord joining the endpoints of $\gamma$, and $S$ the closed circular segment bounded by $\gamma\cup c$, which is a Jordan curve. Orient $\gamma\cup c$ positively around $S$. Reversing the orientation of $\gamma$ only changes signs.

From a point $\zeta\notin c$, the segment $c$ is seen under an angle in $(0,\pi)$. Three cases:
- $\zeta\in\operatorname{int}S$. Then $\Delta_c\arg(z-\zeta)\in(0,\pi)$, because $\zeta$ lies to the left of the positively oriented $c$. Since the winding number is 1, $\Delta_\gamma=2\pi-\Delta_c\in(\pi,2\pi)$.
- $\zeta\notin S$. Then $\Delta_\gamma=-\Delta_c\in(-\pi,\pi)$.
- $\zeta\in c\setminus\gamma$, i.e. on the open chord. The map $\zeta\mapsto\Delta_\gamma\arg(z-\zeta)$ is continuous on $\mathbb C\setminus\gamma$, and such $\zeta$ are limits of points of $\operatorname{int}S$. So $|\Delta_\gamma|\le2\pi$.

For the consequence: $\tilde I$ is an arc of the circle $\{|z+w|=R\}$, of length $r$, contained in $r\mathbb D$ by (F6). $\square$

**Lemma 5** [proved, from N10]. There is a numerical constant $K_0\ge\frac43$ with the following property. Let $r\ge1$, let $\gamma\subset r\mathbb D$ be good, let $g$ be a GEF, and put $X:=\delta(g,\gamma)$. Then:
- (a) $\mathbb EX^2\le K_0r^4$ and $\mathbb EX^4\le K_0r^8$;
- (b) $\mathbb Ee^{\theta X}\le\exp(\frac{K_0}2\theta^2r^4)$ for $|\theta|\le r^{-2}$;
- (c) $|\log\mathbb Ee^{\theta X}-\frac{\theta^2}2\mathbb EX^2|\le K_0|\theta|^3r^6$ for $|\theta|\le(K_0r^2)^{-1}$.

By (F5), (F7) and Lemma 4, these hold for $X=\delta(f,I)$ whenever $I\subset R\mathbb T$ is an arc of length $r\in[1,2\pi R)$.

*Proof.* Put $W:=X/r^2$, so $\mathbb EW=0$. By [N10] and $r\ge1$, $\mathbb P(|W|\ge m)\le2\exp(-m^2/(16B^2\log m))$ for $m\ge25B$. This tail is uniform in $(r,\gamma,g)$ and super-exponential. Let $\Phi(t)=(1+t)^4e^{2t}$. Then
$$\mathbb E\Phi(|W|)\le\Phi(25B)+\int_{25B}^\infty\Phi'(t)\,2e^{-t^2/(16B^2\log t)}dt=:K_0'<\infty.$$
Set $K_0:=\max(\frac43,K_0')$.

- (a) is immediate from $\Phi(t)\ge t^4$ and $\Phi(t)\ge t^2$.
- (b) Write $s=\theta r^2\in[-1,1]$. Using $|e^y-1-y|\le\frac{y^2}2e^{|y|}$,
$$\mathbb Ee^{sW}\le1+\tfrac{s^2}2\mathbb E[W^2e^{|W|}]\le1+\tfrac{K_0}2s^2\le e^{K_0s^2/2}.$$
- (c) Write $\mathbb Ee^{sW}=1+u$ with $u=\frac{s^2}2\mathbb EW^2+v$. Using $|e^y-1-y-\frac{y^2}2|\le\frac{|y|^3}6e^{|y|}$, we get $|v|\le\frac{K_0}6|s|^3$.
  - Then $|u|\le\frac23K_0s^2$, and for $|s|\le1/K_0$ this gives $|u|\le\frac2{3K_0}\le\frac12$.
  - So $|\log(1+u)-u|\le u^2\le\frac49K_0^2s^4\le\frac49K_0|s|^3$.
  - Altogether $|\log\mathbb Ee^{sW}-\frac{s^2}2\mathbb EW^2|\le(\frac16+\frac49)K_0|s|^3\le K_0|s|^3$.

$\square$

---------------------------------------------------------------------------------------------------------------------

## 4. The block decomposition

Fix the numerical constants $A$ ([N5]), $B$ ([N10]), $b,b_1$ ([N11]) and $K_0$ (Lemma 5). "For $R\ge R_0$" always means for $R$ larger than a numerical constant depending only on these. Dependence on the sequence $t_R$ is written explicitly. Set
$$\rho:=\sqrt{40\log R},\qquad \ell:=\lceil2A\rho\rceil+2,\qquad L_0:=(\log R)^3,\qquad N:=\Big\lfloor\frac{2\pi R}{L_0+\ell}\Big\rfloor,\qquad L:=\frac{2\pi R}N-\ell .$$

For $R\ge R_0$:
- (P1) $L_0\le L\le L_0+1$. Indeed $L+\ell=2\pi R/N\ge L_0+\ell$, and $2\pi R/N<(L_0+\ell)(N+1)/N\le L_0+\ell+1$.
- (P2) $2\le\ell\le L\le(\log R)^4$. Also $\ell\le3A\rho$, so $\ell^2\le360A^2\log R$ and $\ell^4\le(360A^2)^2(\log R)^2$.
- (P3) $R/L_0\le N\le2\pi R/L_0$.

Going counterclockwise from the point $R\in R\mathbb T$, let $I_1,J_1,I_2,J_2,\dots,I_N,J_N$ be consecutive arcs with $|I_j|=L$ and $|J_j|=\ell$. They tile $R\mathbb T$, since $N(L+\ell)=2\pi R$. Let $w_j$ and $w'_j$ be the midpoints of $I_j$ and $J_j$.

**(P4) Separation.** For $j\ne k$: $|w_j-w_k|>L+2A\rho$ and $|w'_j-w'_k|>\ell+2A\rho$.

*Proof.* The shorter arc between $w_j$ and $w_k$ has length $\vartheta\in[L+\ell,\pi R]$. So
$$|w_j-w_k|=2R\sin\frac\vartheta{2R}\ge(L+\ell)-\frac{(L+\ell)^3}{24R^2}>L+2A\rho+1,$$
using $\ell\ge2A\rho+2$ and $(L+\ell)^3<24R^2$. The same argument gives $|w'_j-w'_k|>L+\ell-1$, and $L+\ell-1>\ell+2A\rho$ because $L\ge(\log R)^3>2A\rho+1$. $\square$

Put
$$X_j:=\delta(f,I_j),\quad Y_j:=\delta(f,J_j),\quad S_X:=\textstyle\sum_jX_j,\quad S_Y:=\sum_jY_j .$$
By (F4), $2\pi(n(R)-R^2)=S_X+S_Y$ a.s. By (F7), $X_j\overset d=X_1$ for all $j$. Write $\sigma_L^2:=\mathbb EX_1^2$; it depends on $R$.

---------------------------------------------------------------------------------------------------------------------

## 5. Decoupling: long arcs, short gaps

**Lemma 6** [proved, from N5, N8, N11; generalises NSV Lemma 12]. Let $R\ge R_0$ and $2\le r\le(\log R)^4$, with $\rho=\sqrt{40\log R}$. Let $I_1,\dots,I_n$ be disjoint arcs of $R\mathbb T$ of length $r$, listed counterclockwise, whose midpoints satisfy $|w_j-w_k|>r+2A\rho$ for $j\ne k$. Then there are independent GEFs $f_1,\dots,f_n$, on a common probability space with $f$, such that the errors $E_j:=\delta(f,I_j)-\delta(f_j,\tilde I_j)$ satisfy:
- **(a)** $\mathbb EE_j^2\le R^{-9}$ for every $j$;
- **(b)** for every $\Lambda$ with $3\sqrt R\le\Lambda\le R$ and $\Lambda\le\frac{3n}b(r^2+\log R)$,
$$\mathbb P\Big\{\Big|\sum_{j=1}^nE_j\Big|\ge\Lambda\Big\}\le4\pi R\,e^{-R^{40}/2}+2e^{-b_1r^2\Lambda/3}+R^{-\frac{3b\Lambda}{r^2+\log R}} .$$

*Proof.*

*Step 0 (almost independence).*
- The disks $D(w_j,\frac r2+A\rho)$ are pairwise disjoint.
- Apply [N5] with $r_j=r/2\ge1$ and $\rho_j=\rho$. The hypothesis $\rho\ge\max(1,\sqrt{\log(r/2)})$ holds because $r\le(\log R)^4$.
- This gives $T_{w_j}f=f_j+h_j$ with the $f_j$ independent GEFs. Let $G_j:=\{\max_{|z|\le r/2}|h_j|e^{-|z|^2/2}<R^{-40}\}$; then $\mathbb P(G_j^c)\le2e^{-R^{40}/2}$, since $e^{\rho^2}=R^{40}$.

*Step 1 (comparison off bad events).* Let $\Omega_j:=\{\min_{\tilde I_j}f_j^*<R^{-20}\}$; recall $\tilde I_j\subset\{|z|<r/2\}$ by (F6). On $G_j\setminus\Omega_j$:
- On $\tilde I_j$ we have $|h_j/f_j|<R^{-20}$. So the curve $1+h_j/f_j$, $z\in\tilde I_j$, stays in $D(1,R^{-20})$, and $|\Delta_{\tilde I_j}\arg(1+h_j/f_j)|\le2\arcsin R^{-20}\le\pi R^{-20}$.
- Since $T_{w_j}f=f_j(1+h_j/f_j)$ with both factors zero-free on $\tilde I_j$, the increments add.
- $\mathbb E\Delta_{\tilde I_j}\arg T_{w_j}f=\mathbb E\Delta_{\tilde I_j}\arg f_j$, because both functions are GEFs.
- With (F5), this gives $|E_j|=|\delta(T_{w_j}f,\tilde I_j)-\delta(f_j,\tilde I_j)|\le\pi R^{-20}$.

*Step 2 (bad events).*
- By [N8] (curve $\tilde I_j$ of length $r\ge1$, $\epsilon=R^{-20}$): $p:=\mathbb P(\Omega_j)<100rR^{-20}\sqrt{20\log R}\le R^{-19}$.
- The events $\Omega_j$ are independent, because the $f_j$ are.

*Step 3 (part (a)).* Let $F_j:=G_j^c\cup\Omega_j$, so $\mathbb P(F_j)\le2R^{-19}$, and $|E_j|\le\pi R^{-20}$ off $F_j$.
- By (F7), $\delta(f,I_j)$ and $\delta(f_j,\tilde I_j)$ both have the law of $\delta(g,\tilde I_j)$. So Lemma 5(a) gives $\mathbb EE_j^4\le8(\mathbb E\delta(f,I_j)^4+\mathbb E\delta(f_j,\tilde I_j)^4)\le16K_0r^8$.
- By Cauchy–Schwarz,
$$\mathbb EE_j^2\le\pi^2R^{-40}+(16K_0r^8)^{1/2}(2R^{-19})^{1/2}\le\pi^2R^{-40}+4\sqrt{2K_0}(\log R)^{16}R^{-9.5}\le R^{-9}.$$

*Step 4 (part (b)).* Let $\mathcal G:=\bigcap_jG_j$. Since $n\le2\pi R/r\le2\pi R$, $\mathbb P(\mathcal G^c)\le4\pi Re^{-R^{40}/2}$. Let $\mathcal B:=\{j:\Omega_j\text{ occurs}\}$ and
$$Q:=\Big\lceil\frac{b\Lambda}{6(r^2+\log R)}\Big\rceil .$$
- *Range of $Q$.* First, $\frac{b\Lambda}{6(r^2+\log R)}\ge\frac{3b\sqrt R}{6((\log R)^8+\log R)}>1$, so $Q\ge2$. Second, the hypothesis $\Lambda\le\frac{3n}b(r^2+\log R)$ gives $\frac{b\Lambda}{6(r^2+\log R)}\le\frac n2$, so $Q\le\frac n2+1\le n$; this forces $n\ge3$.
- *Reduction to the bad set.* On $\mathcal G$, by Step 1,
$$|\textstyle\sum_jE_j|\le\pi nR^{-20}+\sum_{\mathcal B}|\delta(f,I_j)|+\sum_{\mathcal B}|\delta(f_j,\tilde I_j)|,$$
and $\pi nR^{-20}<\Lambda/3$. So if $|\sum E_j|\ge\Lambda$ on $\mathcal G$, one of the two sums over $\mathcal B$ is $>\Lambda/3$.
- *Case $|\mathcal B|\le Q$.* Enlarge $\mathcal B$ to exactly $Q$ indices; this only increases the sums. Then $\Omega_1(r,R,\Lambda/3,Q)$ or $\Omega_2(r,R,\Lambda/3,Q)$ of [N11] occurs, for the collection $\{I_j\}$ and the independent GEFs $f_j$. The hypotheses of [N11] hold:
  - $R^{1/2}\le\Lambda/3\le R^2$;
  - $n\le2\pi R/r$;
  - $1<Q<\frac{b\Lambda}{6(r^2+\log R)}+1\le\frac{b(\Lambda/3)}{r^2+\log R}$.

  So this case has probability at most $2e^{-b_1r^2\Lambda/3}$.
- *Case $|\mathcal B|>Q$.* By independence of the $\Omega_j$,
$$\mathbb P\{|\mathcal B|\ge Q+1\}\le\binom n{Q+1}p^{Q+1}\le(np)^{Q+1}\le R^{-18Q}\le R^{-3b\Lambda/(r^2+\log R)},$$
using $np\le2\pi R\cdot R^{-19}\le R^{-18}$.

Summing $\mathbb P(\mathcal G^c)$ and the two cases gives (b). $\square$

---------------------------------------------------------------------------------------------------------------------

## 6. Variance of the long-arc sum

**Proposition 7** [proved]. With the parameters of §4, $N\sigma_L^2=4\pi^2c_1R\,(1+O((\log R)^{-1/2}))$.

*Proof.*

*Long arcs.* By (P2) and (P4), Lemma 6 applies to $\{I_j\}$ with $r=L$ and $n=N$. Let $f_j$ be the GEFs it produces, and put $\tilde X_j:=\delta(f_j,\tilde I_j)$.
- The $\tilde X_j$ are independent and centred. By (F7), with $\tilde I_j=\omega_j\tilde I_1$, they are i.i.d. with the law of $X_1$.
- $X_j=\tilde X_j+E_j$, with $\|E_j\|_2\le R^{-4.5}$ (Lemma 6(a)) and $\|\tilde X_j\|_2\le\sqrt{K_0}L^2$ (Lemma 5(a)).
- So for $j\ne k$,
$$|\operatorname{Cov}(X_j,X_k)|=|\mathbb E[\tilde X_jE_k]+\mathbb E[E_j\tilde X_k]+\mathbb E[E_jE_k]|\le3\sqrt{K_0}L^2R^{-4.5}.$$
- Summing over pairs, $|\operatorname{Var}S_X-N\sigma_L^2|\le N^2\cdot3\sqrt{K_0}L^2R^{-4.5}=O((\log R)^6R^{-2.5})=o(1)$.

*Short arcs.* By (P2) and (P4), Lemma 6 also applies to $\{J_j\}$ with $r=\ell$. The same covariance computation then gives $|\operatorname{Cov}(Y_j,Y_k)|\le3\sqrt{K_0}\ell^2R^{-4.5}$ for $j\ne k$. Lemma 5(a) with (F5) and (F7) gives $\mathbb EY_j^2\le K_0\ell^4$. Hence
$$\operatorname{Var}S_Y\le K_0N\ell^4+N^2\cdot3\sqrt{K_0}\ell^2R^{-4.5}\le K_0N\ell^4+1=O(R/\log R),$$
by (P2) and (P3).

*Conclusion.* By Proposition 3, $\|S_X+S_Y\|_2=2\pi\sqrt{\operatorname{Var}n(R)}=2\pi\sqrt{c_1R}\,(1+O(R^{-1}))$. By the triangle inequality in $L^2$, $|\|S_X\|_2-\|S_X+S_Y\|_2|\le\|S_Y\|_2=O(\sqrt{R/\log R})$. Hence $\operatorname{Var}S_X=4\pi^2c_1R(1+O((\log R)^{-1/2}))$, and the same holds for $N\sigma_L^2$. $\square$

---------------------------------------------------------------------------------------------------------------------

## 7. Proof of Theorem 1 and Corollary 2

Let $t_R$ satisfy (H), so $a_R=t_R^2/R\to\infty$, and eventually $t_R\le R(\log R)^{-15}$ and $a_R\le R$.

Use the families of §4. Let $f_j$ be the GEFs given by Lemma 6 for the long arcs $\{I_j\}$, and $g_j$ those for the short arcs $\{J_j\}$; the two families need not be independent of each other. Define
$$\tilde X_j:=\delta(f_j,\tilde I_j),\quad \tilde Y_j:=\delta(g_j,\tilde J_j),\quad E_X:=S_X-\textstyle\sum_j\tilde X_j,\quad E_Y:=S_Y-\sum_j\tilde Y_j,\quad \tilde S_Y:=\sum_j\tilde Y_j,$$
$$Z_R:=\frac{\sum_j\tilde X_j}{2\pi t_R},\qquad D:=E_X+\tilde S_Y+E_Y,\qquad\text{so}\quad n(R)-R^2=t_R\,Z_R+\frac D{2\pi}.$$
Fix $\epsilon>0$.

**Step 1: $E_X$ is negligible.** Claim: $a_R^{-1}\log\mathbb P\{|E_X|\ge2\pi\epsilon t_R\}\to-\infty$.

Apply Lemma 6(b) with $r=L$, $n=N$ and $\Lambda=2\pi\epsilon t_R$.
- *Admissibility.* $3\sqrt R\le\Lambda\le R$ eventually, by (H). Also $\frac{3N}b(L^2+\log R)\ge\frac{3NL^2}b\ge cRL\gg R\ge\Lambda$, by (P1) and (P3).
- *First term.* $\log(4\pi Re^{-R^{40}/2})\le-R^{40}/4$ and $a_R\le R$, so $a_R^{-1}\log(\cdot)\le-R^{39}/4\to-\infty$.
- *Second term.* $\frac{b_1L^2\Lambda}{3a_R}=\frac{2\pi b_1\epsilon L^2R}{3t_R}\to\infty$.
- *Third term.* Using $L^2\ge\log R$ and (P1),
$$\frac{3b\Lambda\log R}{(L^2+\log R)a_R}\ge\frac{3\pi b\epsilon R\log R}{L^2t_R}\ge c\,\epsilon\,\frac R{t_R(\log R)^5}\to\infty.$$

Each of the three terms has $a_R^{-1}\log(\cdot)\to-\infty$, hence so does their sum.

**Step 2: $E_Y$ is negligible.** The same argument applies with $r=\ell$.
- *Admissibility.* We need $\Lambda\le\frac{3N}b(\ell^2+\log R)$. The right side is at least $\frac{3R}{b(\log R)^2}$, by (P3), and $t_R(\log R)^2/R\to0$.
- *Second term.* $\frac{b_1\ell^2\Lambda}{3a_R}=c\epsilon\ell^2R/t_R\to\infty$.
- *Third term.* Since $\ell^2\le360A^2\log R$, we have $\log R/(\ell^2+\log R)\ge c'$, so the term is at least $c''\epsilon R/t_R\to\infty$.

**Step 3: $\tilde S_Y$ is negligible.** The $\tilde Y_j$ are independent and centred. Each has the law of $\delta(g,\tilde J_1)$ with $\tilde J_1$ good in $\ell\mathbb D$, by (F7) and Lemma 4. So Lemma 5(b) gives $\mathbb Ee^{\theta\tilde Y_j}\le e^{K_0\theta^2\ell^4/2}$ for $|\theta|\le\ell^{-2}$.
- Let $s=2\pi\epsilon t_R$ and $\theta=s/(NK_0\ell^4)$. Then $\theta\le\ell^{-2}$ eventually, because $\theta\ell^2\le\frac{2\pi\epsilon t_RL_0}{K_0R\ell^2}\to0$.
- Chernoff gives $\mathbb P\{\tilde S_Y\ge s\}\le\exp(-s^2/(2NK_0\ell^4))$, and
$$\frac{s^2}{2NK_0\ell^4a_R}=\frac{2\pi^2\epsilon^2R}{K_0N\ell^4}=\frac{\pi\epsilon^2(L+\ell)}{K_0\ell^4}\ge c\,\epsilon^2\log R\to\infty,$$
by (P1) and (P2).
- The lower tail is handled the same way.

**Step 4: Gärtner–Ellis for $Z_R$.** Fix $\lambda\in\mathbb R$ and put $\theta:=\frac{\lambda a_R}{2\pi t_R}=\frac{\lambda t_R}{2\pi R}$.
- By independence and equal laws, $a_R^{-1}\log\mathbb Ee^{\lambda a_RZ_R}=\frac N{a_R}\log\mathbb Ee^{\theta X_1}$.
- Eventually $|\theta|\le(K_0L^2)^{-1}$, since $t_RL^2/R\to0$. So Lemma 5(c), with $r=L$, gives
$$\frac N{a_R}\log\mathbb Ee^{\theta X_1}=\frac{\lambda^2N\sigma_L^2}{8\pi^2R}+O\Big(\frac{|\lambda|^3Nt_RL^6}{R^2}\Big)=\frac{\lambda^2N\sigma_L^2}{8\pi^2R}+O\Big(\frac{|\lambda|^3t_RL^5}R\Big).$$
- The first term tends to $c_1\lambda^2/2$ by Proposition 7. The error is $O(|\lambda|^3t_R(\log R)^{15}/R)\to0$, by (P1), $N\le2\pi R/L$ and (H).

So $\Lambda(\lambda)=c_1\lambda^2/2$ for every $\lambda$; it is finite and differentiable. By [GE], $Z_R$ satisfies the LDP with speed $a_R$ and rate $\Lambda^*(z)=z^2/(2c_1)$. Since $\Lambda^*$ is continuous, for every $y>0$
$$\lim_R a_R^{-1}\log\mathbb P\{Z_R\ge y\}=\lim_R a_R^{-1}\log\mathbb P\{Z_R>y\}=-\frac{y^2}{2c_1},$$
and the same holds for $\{Z_R\le-y\}$ and $\{Z_R<-y\}$.

**Step 5: assembly.** By Steps 1–3 and a union bound, $a_R^{-1}\log\mathbb P\{|D|\ge6\pi\epsilon t_R\}\to-\infty$.

*Upper bound.* For $3\epsilon<x$,
$$\mathbb P\{n(R)-R^2\ge xt_R\}\le\mathbb P\{Z_R\ge x-3\epsilon\}+\mathbb P\{|D|\ge6\pi\epsilon t_R\},$$
so $\limsup a_R^{-1}\log\mathbb P\{n(R)-R^2\ge xt_R\}\le-(x-3\epsilon)^2/(2c_1)$.

*Lower bound.* $\{Z_R>x+3\epsilon\}\cap\{|D|<6\pi\epsilon t_R\}\subset\{n(R)-R^2>xt_R\}$. The first event has rate $-(x+3\epsilon)^2/(2c_1)>-\infty$, while $\mathbb P\{|D|\ge6\pi\epsilon t_R\}$ decays faster than every exponential at speed $a_R$. So eventually $\mathbb P\{|D|\ge6\pi\epsilon t_R\}\le\frac12\mathbb P\{Z_R>x+3\epsilon\}$, and
$$\liminf a_R^{-1}\log\mathbb P\{n(R)-R^2>xt_R\}\ge-(x+3\epsilon)^2/(2c_1).$$

Let $\epsilon\downarrow0$. The lower tail is identical. The LDP statement follows from [EE], because $(n(R)-R^2)/t_R-Z_R=D/(2\pi t_R)$ is exponentially negligible at speed $a_R$. $\square$

**Proof of Corollary 2.**
- $t_R=R^\alpha$ with $\alpha\in(\frac12,1)$ satisfies (H), and $a_R=R^{2\alpha-1}$.
- Write $P_\pm$ for the two one-sided probabilities. Then $\max(P_+,P_-)\le P_++P_-\le2\max(P_+,P_-)$, and both $P_\pm$ have rate $-\delta^2/(2c_1)$ by Theorem 1.
- So the two-sided limit equals $-\delta^2/(2c_1)$.

$\square$

---------------------------------------------------------------------------------------------------------------------

## 8. Remarks

**8.1 Where NSV lose the constant, and why this proof keeps it.**
- *NSV upper bound* on $(\frac12,1)$ (TeX 1637–1711):
  - unit arcs, split into $2R^\epsilon$ arithmetic progressions, a pigeonhole step, Lemma 12 on each progression, then Bernstein;
  - the pigeonhole costs a factor $R^\epsilon$ in the exponent, and Bernstein does not see the exact variance.
- *NSV lower bound* (TeX 1713–1906): a change of the coefficient variances, which gives $e^{-3R^{2\alpha-1}}$ with a non-optimal deviation constant.
- *Here*:
  - The long arcs cover all of $R\mathbb T$ except a fraction $\ell/(L+\ell)=O((\log R)^{-5/2})$. The gaps contribute $o(\operatorname{Var})$ (Proposition 7) and are negligible at speed $a_R$ (Step 3).
  - The decoupling error $\exp(-c\Lambda\log R/(L^2+\log R))$ beats $e^{-Ma_R}$ whenever $t_R\ll R/\mathrm{polylog}(R)$.
  - The constant enters only through $\operatorname{Var}n(R)\sim c_1R$; the long-arc variance $\sigma_L^2$ is never computed.
- [numerical] Unit arcs alone would give the wrong constant. The variance per unit length of $\delta(f,I)$ is about $1.54$ for $|I|=1$, against the limit $2\pi c_1=2.315$, because neighbouring increments are negatively correlated (§9).

**8.2 Range of $t_R$** [proved, same proof]. The exponent 15 is not optimised. Take $L_0=(\log R)^{2+\eta}$ with $0<\eta\le2$ and re-check each step:
- Step 3: $L/\ell^4\gtrsim(\log R)^\eta\to\infty$.
- Steps 1–2 and Proposition 7: unchanged, except that $\operatorname{Var}S_Y=O(R(\log R)^{-\eta})$.
- Step 4: needs $t_RL^5/R\to0$.

So (H) can be weakened to $t_R(\log R)^{10+5\eta}/R\to0$. Reaching the full range $\sqrt R\ll t_R\ll R$ would need $\log\mathbb Ee^{\theta\delta(f,I_L)}=\frac{\theta^2}2\sigma_L^2(1+o(1))$ for $|\theta|\lesssim t_R/R$, with a third-cumulant bound $O(L)$ instead of $O(L^6)$. That is a local version of the result itself, and is not done here.

**8.3 $\alpha=1$: the main gap** [heuristic; not claimed]. At $t_R=R$ the speed is $R$, and two things change.
- *Decoupling errors.* At gap length $\asymp\sqrt{\log R}$, the error is only $e^{-c\epsilon R/\mathrm{polylog}}$, which is not $\ll e^{-MR}$. Shrinking the arcs and gaps to fixed lengths makes [N5]'s failure probabilities $2\exp(-\frac12e^{\rho^2})$ constants, so a positive density of blocks fails.
- *The rate is presumably not quadratic.* The natural guess is
$$\lim\tfrac1R\log\mathbb P\{n(R)-R^2>xR\}=-2\pi F^*(x),\qquad F(\theta)=\lim_{L\to\infty}\tfrac1L\log\mathbb Ee^{\theta\delta(f,[0,L])},$$
a free energy per unit boundary length.
  - Consistency with Corollary 2: $F(\theta)\approx\pi c_1\theta^2$ for small $\theta$, so $2\pi F^*(x)\approx x^2/(2c_1)$.
  - Consistency with the $3\alpha-2$ regime: one expects $F(\theta)\asymp\theta^{3/2}$ for large $\theta$.

The smallest missing input is an exponential-scale decoupling lemma:

> **(M)** For all $\epsilon>0$ and $M<\infty$ there are fixed $\ell\ll L$ such that, for the alternating partition of §4 with these fixed lengths, there exist independent GEFs $f_j$ with $\limsup_R\frac1R\log\mathbb P\{|\sum_j(\delta(f,I_j)-\delta(f_j,\tilde I_j))|\ge\epsilon R\}\le-M$, and the same for the gaps.

A plausible route, not carried out:
- Replace the union bounds in [N5]'s error control by Gaussian concentration for the joint vector of the $h_j$.
- Count failing blocks with binomial bounds $\binom N{\eta N}\le e^{NH(\eta)}$.
- Redo [N11] with thresholds independent of $\log R$.

Then (M), together with a lower bound $\mathbb P\{n(R)-R^2\ge yR\}\ge e^{-C(y)R}$, would give existence of the $\alpha=1$ limit through the fixed-block Cramér rates. Separately, $\alpha\in(1,\frac43]$ needs an upper bound matching Ghosh–Nishry's lower bound; this is untouched here.

**8.4 The cumulant route suggested by the openness check** [cited from memory; not verified here; not used].
- Döring–Eichelsbacher (J. Theoret. Probab. 2013, Thm 1.1; going back to Rudzkis–Saulis–Statulevičius) prove the following. Suppose $Z_R$ is centred with unit variance and $|\kappa_m(Z_R)|\le(m!)^{1+\gamma}\Delta_R^{-(m-2)}$ for all $m\ge3$. Then $Z_R/a_R$ satisfies the Gaussian moderate deviation principle for $1\ll a_R\ll\Delta_R^{1/(1+2\gamma)}$.
- For $n(R)$, a bound $|\kappa_m(n(R))|\le(m!)^{1+\gamma}C^mR$ gives $\Delta_R\asymp\sqrt R$. It therefore covers $t_R\ll R^{(1+\gamma)/(1+2\gamma)}$, which is all of $\alpha<1$ only when $\gamma=0$.
- No such bound with explicit $m$-dependence is available: the clustering constants of Nazarov–Sodin are not explicit in $k$. The block argument above avoids cumulants altogether.

**8.5 Other domains** [heuristic; not claimed]. For a bounded $C^2$ Jordan domain $G$, the same scheme on $\partial(RG)$ should give the rate $x^2/(2\kappa L(\partial G))$ for $n(RG)-R^2|G|/\pi$, where $\kappa=\zeta(3/2)/(8\pi^{3/2})$ is the variance per unit boundary length (ICM (1.2)). It would need analogues of (F4)–(F6) and Lemma 4 for short arcs of $C^2$ curves; I have not checked these.

**8.6 Hole-probability constant.** The ICM survey (TeX line 507) prints $\frac{3e^2}4$; the correct constant is $\frac{e^2}4$ (Nishry). See NOTE §3. This is not used here.

---------------------------------------------------------------------------------------------------------------------

## 9. Numerical evidence [numerical; not used in any proof]

**`code_A/variance_formula.py`** evaluates the variance formula of §2(ii) with composite Gauss–Legendre quadrature and an exact tail for $q$.
- $c_1$ is reproduced to $10^{-11}$.
- $\operatorname{Var}n(R)-c_1R$ is in the table in §2: positive, of order $0.04/R$.

**`code_A/mc_arcs.py`**, output in `mc_arcs_out.txt`.
- *Method.* 3000 independent samples per radius, seed 7. Each sample computes $f$ on $R\mathbb T$ by FFT of the truncated Taylor series, unwraps the phase, and forms the increments over arcs.
- *Variance of $n(R)$.* $\operatorname{Var}n(R)/R=0.3588$ at $R=8$, $0.3673$ at $R=16$ and $0.3547$ at $R=24$, against $c_1=0.3685$. The standard error is about $0.0095$. Skewness and excess kurtosis are $\approx0$.
- *Arc increments.* $\operatorname{Var}\delta(f,I)/|I|$ is about $1.54,1.91,2.11,2.21,2.25,2.30$ for $|I|=1,2,4,8,16,32$, the same for all three $R$. It approaches $2\pi c_1=2.315$, roughly like $2\pi c_1-0.75/|I|$. This is consistent with Proposition 7 and with the negative short-range correlation of increments.
- *Fourth cumulants* per unit length are $O(1)$ but noisy.
- A direct Monte Carlo check of the rate in Corollary 2 is out of reach, because the events are too rare.

---------------------------------------------------------------------------------------------------------------------

## 10. Claims ledger (constructor A)

| id | statement | tag | depends on |
|---|---|---|---|
| J0 | $\operatorname{Var}n(R)=c_1R+O(1)$ (Prop. 3) | [proved], audit pending | NS-Var, Bessel |
| L4 | circular arcs are good curves (Lemma 4) | [proved], audit pending | — |
| L5 | moment / mgf bounds for arc increments (Lemma 5) | [proved], audit pending | N10 |
| J1 | decoupling, long arcs with short gaps (Lemma 6) | [proved], audit pending | N5, N8, N11 (hypotheses re-checked, §1.2) |
| J2 | $N\sigma_L^2=4\pi^2c_1R(1+o(1))$ (Prop. 7) | [proved], audit pending | J0, J1, L5 |
| J3 | Theorem 1 under (H), $K=15$; LDP | [proved], audit pending | J1, J2, L5, GE, EE |
| J3′ | (H) weakened to $t_R(\log R)^{10+5\eta}/R\to0$ (§8.2) | [proved, same proof], audit pending | J3 |
| J4 | Corollary 2: limit $=-2\sqrt\pi\,\delta^2/\zeta(3/2)$ on $(\frac12,1)$ | [proved], audit pending | J3 |
| G1 | $\alpha=1$: lemma (M) and free-energy formula | [heuristic], open | — |


## Post-audit fixes (applied by the coordinator, 2026-12-06 02:15 PT; verbatim from audit_hostile.md §8, verdict VALID WITH FIXES; none affects any proof)

### Fixes (from audit_hostile.md §8) (all minor, fully specified; none affects any proof)

- **Fix 1** (Issue I1).
  - In §8.1, 4th bullet (line 378), replace "because neighbouring increments are negatively correlated (§9)" with: "because the covariance density of $\delta$ along a line, $K(x)=-\frac12\log(1-e^{-x^2})$, is positive with $\int_{\mathbb R}K=2\pi c_1$. Hence $\operatorname{Var}\delta(f,I)=2\pi c_1|I|-\frac{\pi^2}{12}+o(1)$, and short arcs miss the positive correlation with their neighbours."
  - In §9 (line 426), replace "the negative short-range correlation of increments" with "the positive short-range correlation of increments", and replace "$2\pi c_1-0.75/|I|$" with "$2\pi c_1-0.822/|I|$ (exact coefficient $\pi^2/12$)".
- **Fix 2.**
  - In the §2 table (line 169), replace the row with $V(R)-c_1R=0.019892,\ 0.009098,\ 0.004462,\ 0.002221,\ 0.001109,\ 0.000554$ for $R=2,4,8,16,32,64$.
  - In NOTE §3 (line 45), replace "$+0.0199,+0.0045,+0.0012,+0.0007$ at $R=2,8,32,64$" with "$+0.019892,+0.004462,+0.001109,+0.000554$ at $R=2,8,32,64$".
  - At lines 171 and 421, replace "roughly $0.04/R$" / "of order $0.04/R$" with "$\frac{3\zeta(5/2)}{64\sqrt\pi}R^{-1}+O(R^{-3})=0.035477/R+O(R^{-3})$ [numerical]".
  - In `code_A/variance_formula.py`, `var_n`, replace the grid interpolation `m_vals = np.interp(rho, grid, mg)` with `m_vals = m_func(rho)`. This reproduces the corrected values.
- **Fix 3.** In Prop. 7 (line 295), replace $O((\log R)^6R^{-2.5})$ with $O(R^{-2.5})$.
- **Fix 4 (optional).**
  - In §8.2, note that the cases $\eta\ge1$ follow from Theorem 1 itself.
  - At $\eta=2$, $L\le(\log R)^4+1$ can exceed Lemma 6's hypothesis $r\le(\log R)^4$. Either restrict to $\eta\in(0,1]$, or state Lemma 6 for $2\le r\le2(\log R)^4$; its estimates hold verbatim ($p\le R^{-19}$, $\mathbb EE_j^2\le R^{-9}$, $Q\ge2$).
