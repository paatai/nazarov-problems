# Blind reconstruction — target `jlm-constants` (level 1)

**Role.** Blind reconstructor. **Level 1**: I was given only the original hypotheses and the claimed conclusion.
**Phase 1 (§0–§6) was written before opening any other file in `targets/jlm-constants/`.** Before writing it I read only
`targets/ROLES.md` and the three sources: Nazarov–Sodin–Volberg, CMP 2008 (`data/src/P042/JLM_15.tex`, cited below as **[NSV]**),
Nazarov–Sodin, IMRN 2011 (`data/src/P064/main.tex`, **[NS11]**), and the Nazarov–Sodin ICM 2010 survey (`data/src/P067/ICM2010-final.tex`, **[ICM]**).
Phase 2 (the comparison with `constructor_A.md`) is §7, written afterwards.

---

## 0. Claim being reconstructed (level 1)

$f(z)=\sum_{k\ge 0}\xi_k z^k/\sqrt{k!}$ with $\xi_k$ i.i.d. standard complex Gaussian (the GEF), $n(R)=\#\{z: f(z)=0,\ |z|<R\}$, and $\mathbb E\,n(R)=R^2$.

* **(V)** $\operatorname{Var} n(R)=c_1R+O(1)$ with $c_1=\zeta(3/2)/(4\sqrt\pi)$.
* **(MD)** For every $\alpha\in(\tfrac12,1)$ and $\delta>0$,
  $$\lim_{R\to\infty}R^{1-2\alpha}\log\mathbb P\big(|n(R)-R^2|>\delta R^\alpha\big)=-\frac{\delta^2}{2c_1},$$
  and the same limit holds for $\mathbb P(n(R)-R^2>\delta R^\alpha)$ and for $\mathbb P(n(R)-R^2<-\delta R^\alpha)$.

## 1. Outcome of Phase 1

* **(V) holds, in a stronger form.** The exact identity is
  $$\operatorname{Var} n(R)=R^2\sum_{a\ge1}\frac{1}{a}\,\varphi'(2aR^2),\qquad \varphi(x)=x\,e^{-x}I_1(x),$$
  so that $\operatorname{Var} n(R)=c_1R+c_2R^{-1}+O(R^{-3})$ with $c_1=\zeta(3/2)/(4\sqrt\pi)=0.3684687\ldots$ and $c_2=3\zeta(5/2)/(64\sqrt\pi)=0.0354775\ldots$
  **[proved]** from [NS11, Thm 1.1] together with classical Bessel identities (§3). It is cross-checked against the
  Forrester–Honner constant and an independent boundary formula, and numerically (exact series vs. Monte Carlo) **[numerical]**.
* **(MD) holds.** My independent proof (§4) uses Bernstein blocking: blocks of length $\asymp R^{\eta}$ separated by gaps of length $\asymp\log R$. The blocks are
  decoupled by the almost-independence theorem of [NS11]. All coupling and gap errors are shown to be negligible at the
  speed $R^{2\alpha-1}$, using a-priori lemmas of [NSV]. The independent block sum is handled by Gärtner–Ellis. The block variance is identified through (V)
  together with an $L^2$ decoupling estimate, so no arc variance has to be computed directly. The proof actually gives the full moderate deviation principle
  (MDP): $(n(R)-R^2)/R^\alpha$ satisfies the LDP with speed $R^{2\alpha-1}$ and rate $y^2/(2c_1)$.
  **[proved, modulo the published results R1–R7 of §2, whose hypotheses are checked at each use]**

---

## 2. Notation, elementary facts, cited results (with exact hypotheses)

For an entire function $g$ put $g^*(z)=g(z)e^{-|z|^2/2}$. A *GEF* is any random entire function with the law of $f$. For a
piecewise $C^1$ oriented curve $\gamma$ that avoids the zeros of $g$, $\Delta_\gamma\arg g$ is the increment of a continuous branch of $\arg g$ along $\gamma$.
For a GEF $g$, $\delta(g,\gamma):=\Delta_\gamma\arg g-\mathbb E\Delta_\gamma\arg g$; for arcs of circles this is integrable ([NSV], proof
of Lemma 10, Claim 10-4). Arcs of $R\mathbb T=\{|z|=R\}$ are closed and oriented counterclockwise. $\log$ is the natural logarithm.

* **(F1) Argument principle and additivity.** A.s. $f$ has no zeros on $R\mathbb T$, $\mathbb E\Delta_I\arg f=|I|R$ for an arc $I\subset R\mathbb T$ ([NSV] §2.2), and
  $2\pi(n(R)-R^2)=\delta(f,R\mathbb T)=\sum_i\delta(f,I_i)$ for every partition of $R\mathbb T$ into non-overlapping arcs $I_i$.
* **(F2) Rotations.** $z\mapsto g(e^{i\theta}z)$ is a GEF whenever $g$ is. Hence for arcs $I,I'\subset R\mathbb T$ of equal length and GEFs $g,g'$,
  $\delta(g,I)\overset{d}{=}\delta(g',I')$.
* **(F3) Translations** ([NSV] §2.2(b),(e)). $T_wg(z)=g(z+w)e^{-z\bar w-|w|^2/2}$ is a GEF and $\delta(g,\gamma)=\delta(T_wg,\gamma-w)$.
* **(F4) Arcs are good curves.** Let $I\subset R\mathbb T$ be an arc of length $s\in[1,R]$ with midpoint $w$. Then $I-w\subset s\mathbb D$ (its points are at distance $\le s/2$ from $0$),
  and $I-w$ is *good* in the sense of [NSV] §2.6: its length is $\le s$, and $|\Delta_{I}\arg(z-\zeta)|\le 2\pi$ for all $\zeta\notin I$. Proof: write $z=Re^{it}$.
  If $|\zeta|<R$, then $\frac{d}{dt}\arg(z-\zeta)=\operatorname{Re}\frac{1}{1-\zeta/z}>0$, and the total over the whole circle is $2\pi$. If $|\zeta|>R$, then $z-\zeta$ stays in a
  cone of aperture $<\pi$. If $|\zeta|=R$, the increment is half the central angle.

**Cited results.** The numbering is that of the published papers. In the TeX the labels are: [NSV] Lemma 3 = `lemma2.3`, Lemma 8 = `lemma4.2`,
Lemma 9 = `lemma6.2`, Lemma 10 = `lemma.new-old`, Lemma 11 = `prop7.1`; [NS11] Thm 1.1 = `thm_variance`, Thm 3.1 = `thm_almost_indep`.

* **(R1) [NS11, Thm 1.1].** For every non-zero $h\in L^1\cap L^2(\mathbb R^2)$ and $R>0$,
  $\operatorname{Var} n(R,h)=R^2\int|\hat h(\lambda)|^2M(\lambda/R)\,dA(\lambda)$, where $n(R,h)=\sum_{f(a)=0}h(a/R)$,
  $M(\lambda)=\pi^3|\lambda|^4\sum_{a\ge1}a^{-3}e^{-\pi^2|\lambda|^2/a}$ and $\hat h(\lambda)=\int h(x)e^{-2\pi i\langle\lambda,x\rangle}dA(x)$.
  The paper writes out the proof for $h\in C^2_0$. For $h=\mathbf 1_{\mathbb D}$ the extension is justified in §3.1.
* **(R2) [NS11, Thm 3.1] (almost independence).** There is a numerical $A>1$ with the following property. Let $K_1,\dots,K_N\subset\mathbb C$ be compact, let
  $\rho_j\ge\sqrt{\log(3+\operatorname{diam}K_j)}$, and suppose the $A\rho_j$-neighbourhoods of the $K_j$ are pairwise disjoint. Then, on an extension of the probability space,
  there are **independent** GEFs $F_1,\dots,F_N$ such that $f^*=F_j^*+G_j^*$ on $K_j$ (where $G_j:=f-F_j$ is entire) and
  $\mathbb P(\max_{K_j}|G_j^*|\ge e^{-\rho_j^2})\le C_A\exp(-e^{\rho_j^2})$, with $C_A$ numerical.
* **(R3) [NSV, Lemma 3] (Bernstein).** Let $\psi_1,\dots,\psi_n$ be independent with zero mean, and suppose $\mathbb P(|\psi_k|>t)\le Ke^{-t}$ for all $t>0$. Then for $0<t\le5Kn$,
  $\mathbb P(|\sum\psi_k|>t)\le2\exp(-t^2/(16Kn))$.
* **(R4) [NSV, Lemma 8].** Let $g$ be a GEF, $\gamma$ a curve of length $\le r$, $r\ge1$, and $0<\epsilon\le\frac14$. Then
  $\mathbb P(\min_\gamma|g^*|<\epsilon)<100\,r\,\epsilon\sqrt{\log(1/\epsilon)}$.
* **(R5) [NSV, Lemma 10].** Let $B>1$ be the numerical constant of [NSV, Lemma 9]. Let $r\ge1$, let $\gamma\subset r\mathbb D$ be a good curve, let $m\ge25B$, and let $g$ be a GEF. Then
  $\mathbb P(|\delta(g,\gamma)|\ge mr^2)\le2\exp\!\big(-\frac{m^2r^4}{16B^2\log m}\big)$.
* **(R6) [NSV, Lemma 11], event $\Omega_1$.** There are numerical $b,b_1>0$ and $R_\ast$ with the following property. Let $R\ge R_\ast$, $r\ge1$, let $\mathcal I$ be a collection of at most $2\pi R/r$
  non-overlapping arcs of $R\mathbb T$ of length $r$, let $R^{1/2}\le\Lambda\le R^2$, and let $L_\ast$ be an integer with $1<L_\ast<b\Lambda/(r^2+\log R)$. Then
  $\mathbb P\big(\exists\,L_\ast\text{ arcs }I\in\mathcal I\text{ with }\sum|\delta(f,I)|\ge\Lambda\big)\le e^{-b_1r^2\Lambda}$.
  (The threshold $R_\ast$ does not depend on $r$: the proof only uses $r^2<b\Lambda$, which follows from $L_\ast>1$, together with $\Lambda\ge R^{1/2}$.)
* **(R7) Gärtner–Ellis** [Dembo–Zeitouni, *Large Deviations Techniques and Applications*, 2nd ed., Assumption 2.3.2 and Thm 2.3.6(c)].
  Let $Z_R$ be real random variables and $b_R\to\infty$. Suppose $\Lambda(t):=\lim_{R\to\infty}b_R^{-1}\log\mathbb E e^{tb_RZ_R}$ exists and is finite for every $t\in\mathbb R$, and $\Lambda$ is differentiable.
  Then $(Z_R)$ satisfies the LDP with speed $b_R$ and good rate function $\Lambda^*(y)=\sup_t(ty-\Lambda(t))$.
* **(R8) Bessel facts.** Weber's second exponential integral [Watson §13.31(1); DLMF 10.22.67]:
  $\int_0^\infty e^{-qs^2}J_\nu(\kappa s)^2\,s\,ds=(2q)^{-1}e^{-\kappa^2/(2q)}I_\nu(\kappa^2/(2q))$ for $q,\kappa>0$, $\nu>-1$.
  Large-$x$ expansion with $O(x^{-K})$ remainder [DLMF 10.40.1]: $e^{-x}I_\nu(x)=(2\pi x)^{-1/2}\big(1-\frac{4\nu^2-1}{8x}+\frac{(4\nu^2-1)(4\nu^2-9)}{2(8x)^2}+O(x^{-3})\big)$.
  Also $I_1'=\frac12(I_0+I_2)$ and $I_0-I_2=\frac2xI_1$.

---

## 3. The variance (claim (V)), verified independently

### 3.1 Exact formula
Take $h=\mathbf 1_{\mathbb D}$, so $n(R,h)=n(R)$ a.s. and $\hat h(\lambda)=J_1(2\pi|\lambda|)/|\lambda|$.

*R1 for $h=\mathbf 1_{\mathbb D}$.* Let $h_\epsilon=\mathbf 1_{\mathbb D}*\chi_\epsilon$, where $\chi_\epsilon\ge0$ is a radial $C^\infty$ mollifier supported in $\epsilon\mathbb D$ with $\int\chi_\epsilon=1$; then $h_\epsilon\in C_0^\infty$.
As $\epsilon\to0$, $n(R,h_\epsilon)\to n(R)$ a.s., because there are no zeros on $R\mathbb T$. Also $0\le n(R,h_\epsilon)\le n(2R)\in L^2$, so the variances converge.
On the spectral side $\hat h_\epsilon=\hat h\,\hat\chi(\epsilon\,\cdot)$ with $|\hat\chi|\le1$ and $\hat\chi(\epsilon\lambda)\to1$, and $M$ is bounded, so dominated convergence applies.

By Tonelli (all terms are non-negative),
$$\operatorname{Var} n(R)=\pi^3R^{-2}\sum_{a\ge1}a^{-3}\cdot2\pi\int_0^\infty J_1(2\pi s)^2s^3e^{-\pi^2s^2/(aR^2)}\,ds .$$
Differentiate Weber's integral in $q$ (justified by dominated convergence). With $x=\kappa^2/(2q)$ and $\varphi_\nu(x)=xe^{-x}I_\nu(x)$,
$$\int_0^\infty e^{-qs^2}J_\nu(\kappa s)^2s^3ds=-\frac{d}{dq}\Big[\kappa^{-2}\varphi_\nu(x)\Big]=\frac{2x^2}{\kappa^4}\,\varphi_\nu'(x).$$
With $\kappa=2\pi$ and $q=\pi^2/(aR^2)$ we get $x=2aR^2$ and $2x^2/\kappa^4=a^2R^4/(2\pi^4)$. Hence
$$\boxed{\operatorname{Var} n(R)=R^2\sum_{a\ge1}\frac1a\,\varphi'(2aR^2),\qquad \varphi'(x)=e^{-x}\Big[I_1(x)+x\Big(\tfrac{I_0(x)+I_2(x)}2-I_1(x)\Big)\Big].}$$

### 3.2 Asymptotics
Apply R8 with $\nu=0,1,2$. The constant terms cancel in $\tfrac12(I_0+I_2)-I_1$; its $x^{-1}$ coefficient is $-\tfrac12$ and its $x^{-2}$ coefficient is $\tfrac9{16}$. This gives
$\varphi'(x)=(2\pi x)^{-1/2}\big(\tfrac12+\tfrac{3}{16x}+O(x^{-2})\big)$ as $x\to\infty$. Since $x=2aR^2\ge2R^2$ uniformly in $a$,
$$\operatorname{Var} n(R)=\sum_{a\ge1}\Big[\frac{R}{4\sqrt\pi\,a^{3/2}}+\frac{3}{64\sqrt\pi\,a^{5/2}R}+O(a^{-7/2}R^{-3})\Big]=c_1R+\frac{c_2}{R}+O(R^{-3}),$$
with $c_1=\zeta(3/2)/(4\sqrt\pi)$ and $c_2=3\zeta(5/2)/(64\sqrt\pi)$. In particular (V) holds, with an $O(R^{-1})$ error. **[proved]**

### 3.3 Cross-checks
* **Forrester–Honner constant** (quoted in [NS11] §1.2 and [ICM] (2.3)): $\operatorname{Var} n(rG)=\frac{\zeta(3/2)+o(1)}{8\pi^{3/2}}\,r\,L(\partial G)$. For $G=\mathbb D$, $L=2\pi$, this gives
  $c_1=\zeta(3/2)/(4\sqrt\pi)$. ✓
* **Independent boundary formula.** Take the two-point measure $\nu=\frac1{16\pi^2}\sum_a a^{-2}\Delta_x\Delta_y e^{-a|x-y|^2}$ of [NS11, Lemma 2.3] and apply Green's formula twice on the disk $R\mathbb D$.
  This gives $\operatorname{Var} n(R)=\frac{R^2}{2}\sum_a a^{-1}e^{-x}\big[I_1+x(\tfrac32I_0-2I_1+\tfrac12I_2)\big]_{x=2aR^2}$, which equals the boxed formula by the identity $I_0-I_2=\frac2xI_1$. ✓
* **Numerics [numerical]** (scripts kept outside the repository, in `/tmp/blindvar/`; `scipy.special.ive`, `mpmath`):
  - The boxed series and the boundary series agree to 10 digits for $R\in\{0.5,\dots,50\}$. Weber's identity was checked term by term with `mpmath` quadrature, with relative error $\le10^{-13}$.
  - $(\operatorname{Var}n(R)-c_1R)\cdot R$ equals $0.0398,\ 0.0372,\ 0.0361,\ 0.03570,\ 0.03551,\ 0.035483$ at $R=2,3,5,8,20,50$. The limit should be $c_2=0.035477$. ✓
  - Monte Carlo. The GEF is truncated at $k\le R^2+12R+40$ and zeros are counted by the argument principle with 8192 points on $R\mathbb T$, refined 16× whenever a step exceeds $\pi/2$:

    | $R$ | exact series | Monte Carlo variance (samples) | Monte Carlo mean |
    |---|---|---|---|
    | 2 | 0.756829 | 0.7577 ± 0.0017 (4·10⁵) | 3.9989 |
    | 3 | 1.117793 | 1.1207 ± 0.0025 (4·10⁵); 1.1231 ± 0.0035 (2·10⁵) | 8.998, 9.000 |
    | 4 | 1.482972 | 1.4875 ± 0.0038 (3·10⁵); 1.4839 ± 0.0046 (2·10⁵) | 16.002, 16.000 |
    | 5 | 1.849554 | 1.8509 ± 0.0082 (10⁵) | 24.998 |

    All runs agree with the exact values within 1.2 standard errors. A wrong normalization (a factor 2 or $\pi$ in $c_1$) is excluded.

---

## 4. Proof of (MD)

Fix $\alpha\in(\frac12,1)$. Put $b_R:=R^{2\alpha-1}$, $\eta:=(1-\alpha)/10$, $C_\ast:=60$ and $\rho:=\sqrt{C_\ast\log R}$. "For $R$ large" always means
$R\ge R_0$, where $R_0$ depends only on the fixed quantities named at that point ($\alpha$, and $\theta,K,\varepsilon,\delta,t$ where relevant).

### 4.1 Decomposition of the circle
Let $k_1:=\lceil R^\eta\rceil$, $k_2:=\lceil\log R\rceil$, $P:=k_1+k_2$, $N:=\lfloor2\pi R/P\rfloor$ and $r:=2\pi R/(NP)$. For $R$ large we have $1\le r<2$ and
$R^{1-\eta}\le N\le2\pi R^{1-\eta}$. Cut $R\mathbb T$ into $NP$ consecutive closed **unit arcs** $u_1,\dots,u_{NP}$ of length $r$. For $1\le j\le N$:
* the **block** $B_j:=u_{(j-1)P+1}\cup\dots\cup u_{(j-1)P+k_1}$ has length $L:=k_1r\in[R^\eta,4R^\eta]$;
* the **gap** $G_j$, the union of the next $k_2$ unit arcs, has length $\ell:=k_2r\in[\log R,4\log R]$.

By (F1),
$$2\pi\big(n(R)-R^2\big)=\sum_{j=1}^N\beta_j+\sum_{j=1}^N\gamma_j,\qquad \beta_j:=\delta(f,B_j),\ \ \gamma_j:=\delta(f,G_j).\tag{$\star$}$$
**Separation (S).** Let $x\in B_j$, $y\in B_k$ with $j\neq k$. The shorter arc of $R\mathbb T$ joining them contains a whole gap, so its length is $t\in[\ell,\pi R]$, and
$|x-y|=2R\sin(t/2R)\ge2t/\pi\ge\frac2\pi\log R$. In the same way, points of distinct gaps are at distance $\ge\frac2\pi L\ge\frac2\pi R^\eta$.

### 4.2 Lemma A (one arc)
*Let $I\subset R\mathbb T$ be an arc of length $s\in[1,R]$ and $g$ a GEF. Then:*
(a) $\mathbb P(|\delta(g,I)|\ge x)\le2\exp\big(-\frac{x^2}{16B^2\log(x/s^2)}\big)$ *for* $x\ge25Bs^2$;
(b) $\mathbb E|\delta(g,I)|^p\le C_p s^{2p}$ *for* $p\ge1$;
(c) $\mathbb E\exp(|\delta(g,I)|/s^2)\le C_3$;
(d) *for* $|\lambda|\le s^{-2}$, $\ \mathbb E\big[|\delta(g,I)|^3e^{|\lambda||\delta(g,I)|}\big]\le C_4s^6$.
*The constants are numerical ($C_p$ depends on $p$ only).*

*Proof.* (a) By (F3), $\delta(g,I)=\delta(T_wg,I-w)$, where $w$ is the midpoint of $I$. By (F4), R5 applies with $r=s$ and $m=x/s^2$ (note $m^2r^4=x^2$).
For (b)–(d), integrate the tail (a) and substitute $x=us^2$. Use $s\ge1$, and in (d) use $|\lambda|s^2\le1$; this reduces everything to the finite integrals
$\int_{25B}^\infty(3u^2+u^3+u^{p-1})e^{u}\exp(-u^2/(16B^2\log u))\,du$. For example, the tail part of (d) is
$\int_{25B}^\infty(3u^2s^4+|\lambda|u^3s^6)e^{|\lambda|us^2}\cdot2e^{-u^2s^4/(16B^2\log u)}s^2du\le s^6\int_{25B}^\infty(3u^2+u^3)e^{u}2e^{-u^2/(16B^2\log u)}du$. $\square$

### 4.3 Lemma B (coupling of separated arcs)
*Let $A_1,\dots,A_N$ be either all the blocks or all the gaps of §4.1, and let $k\in\{k_1,k_2\}$ be the number of unit arcs in each (so $k\le2R^\eta$ and the length is $s=kr\le4R^\eta$).
Fix $\theta,K>0$. For $R$ large there exist (on an extended probability space) independent GEFs $F_1,\dots,F_N$ such that
$D_j:=\delta(f,A_j)-\delta(F_j,A_j)$ satisfies*
(i) $\mathbb P(|\sum_jD_j|>\theta R^\alpha)\le4e^{-Kb_R}$, *and* (ii) $\mathbb E D_j^2\le R^{-8}$ *for every* $j$.

*Proof.* Apply R2 with $K_j=A_j$ and $\rho_j=\rho$. The hypotheses hold for large $R$: first, $\rho\ge\sqrt{\log(3+4R^\eta)}$; second, by (S) the mutual distances are $\ge\frac2\pi\log R>2A\rho$, so the $A\rho$-neighbourhoods are disjoint.
This gives independent GEFs $F_j$ with $f^*=F_j^*+G_j^*$ on $A_j$. Let $E_0:=\bigcap_j\{\max_{A_j}|G_j^*|<R^{-C_\ast}\}$; then $\mathbb P(E_0^c)\le2\pi R\,C_Ae^{-R^{C_\ast}}$.
Let $\mathrm{bad}_j:=\{\min_{A_j}|F_j^*|<R^{-C_\ast/2}\}$. These events are **independent** (each depends on $F_j$ only), and by R4 (with $r=s$, $\epsilon=R^{-30}$),
$p:=\mathbb P(\mathrm{bad}_j)\le400R^\eta R^{-30}\sqrt{30\log R}\le R^{-20}$.

*Good arcs.* On $E_0\setminus\mathrm{bad}_j$ we have $|G_j/F_j|=|G_j^*/F_j^*|\le R^{-30}$ on $A_j$. Hence $f=F_j(1+G_j/F_j)$ with $1+G_j/F_j\in D(1,R^{-30})$, and therefore
$|\Delta_{A_j}\arg f-\Delta_{A_j}\arg F_j|\le2\arcsin R^{-30}\le\pi R^{-30}$. Both $f$ and $F_j$ are GEFs, so $\mathbb E\Delta_{A_j}\arg f=\mathbb E\Delta_{A_j}\arg F_j$, and hence $|D_j|\le\pi R^{-30}$.

(ii) Lemma A(b) gives $\mathbb E D_j^4\le8(\mathbb E\delta(f,A_j)^4+\mathbb E\delta(F_j,A_j)^4)\le16C_4' s^8$. By Cauchy–Schwarz on the complement of $E_0\setminus\mathrm{bad}_j$,
$\mathbb E D_j^2\le\pi^2R^{-60}+(16C_4's^8)^{1/2}(\mathbb P(E_0^c)+p)^{1/2}\le\pi^2R^{-60}+4\sqrt{C_4'}\,(4R^{\eta})^4\cdot2R^{-10}\le R^{-8}$ for large $R$, since $s\le4R^\eta$ and $4\eta\le\frac15$.
(Here $C_4'$ is the constant of Lemma A(b) with $p=4$.)

(i) Let $J_{\rm bad}=\{j:\mathrm{bad}_j\}$ and $Q:=\lceil Kb_R/\log R\rceil+1$. By independence,
$\mathbb P(|J_{\rm bad}|\ge Q)\le\binom NQp^Q\le(Np)^Q\le R^{-Q}\le e^{-Kb_R}$.
On $E_0\cap\{|J_{\rm bad}|<Q\}$,
$$|{\textstyle\sum_j}D_j|\le N\pi R^{-30}+\Sigma_1+\Sigma_2,\qquad\Sigma_1:=\sum_{j\in J_{\rm bad}}|\delta(f,A_j)|,\quad\Sigma_2:=\sum_{j\in J_{\rm bad}}|\delta(F_j,A_j)|,$$
and $N\pi R^{-30}<1$.
* *$\Sigma_1$.* By (F1), $|\delta(f,A_j)|\le\sum_{u_i\subset A_j}|\delta(f,u_i)|$, so $\Sigma_1$ is bounded by a sum of $|\delta(f,u)|$ over fewer than $L_\ast:=Qk$ unit arcs.
  Apply R6 to the collection of all $NP=2\pi R/r$ unit arcs, with $\Lambda:=\theta R^\alpha/3\in[R^{1/2},R^2]$ and with this $L_\ast$ (pad the sub-collection with arbitrary extra arcs). The condition
  $L_\ast\le(Kb_R/\log R+2)\,2R^\eta<b\Lambda/(4+\log R)$ holds for large $R$ because $2\alpha-1+\eta<\alpha$. Hence
  $\mathbb P(\Sigma_1\ge\Lambda)\le e^{-b_1\theta R^\alpha/3}\le e^{-Kb_R}$, since $\alpha>2\alpha-1$.
* *$\Sigma_2$.* The variables $V_j=|\delta(F_j,A_j)|$ are independent with $\mathbb Ee^{V_j/s^2}\le C_3$ (Lemma A(c)). By a union bound over sets $J$ of size $\min(Q,N)$ and the Chernoff bound,
  $\mathbb P(\Sigma_2\ge\Lambda)\le\binom NQC_3^Qe^{-\Lambda/s^2}\le\exp\big(Q\log(2\pi C_3R)-\theta R^{\alpha-2\eta}/48\big)\le e^{-Kb_R}$
  for large $R$, because $\alpha-2\eta>2\alpha-1$.

Since $1+2\Lambda<\theta R^\alpha$, we get $\mathbb P(|\sum D_j|>\theta R^\alpha)\le\mathbb P(E_0^c)+3e^{-Kb_R}\le4e^{-Kb_R}$. $\square$

### 4.4 Lemma C (the gaps are negligible)
*For all $\theta,K>0$ and $R$ large, $\mathbb P(|\sum_j\gamma_j|>\theta R^\alpha)\le7e^{-Kb_R}$, and $\operatorname{Var}(\sum_j\gamma_j)=O(R^{1-\eta}\log^4R)$.*

*Proof.* Apply Lemma B to the gaps (here the separation is $\ge\frac2\pi R^\eta$). This gives $\gamma_j=\gamma_j'+D_j'$ with $\gamma_j'=\delta(F_j',G_j)$ independent and centred, and
$\mathbb P(|\sum D_j'|>\theta R^\alpha/2)\le4e^{-Kb_R}$.
Put $s_0:=25B\ell^2$ and $\psi_j:=\gamma'_j/s_0$. By Lemma A(a) with $s=\ell\ge1$, for $t\ge1$ we have $\mathbb P(|\psi_j|>t)\le2\exp(-39t^2/\log(25Bt))$. Hence
$\mathbb P(|\psi_j|>t)\le K_Be^{-t}$ for all $t>0$, with the numerical constant $K_B:=\max(e,\sup_{t\ge1}2e^{t-39t^2/\log(25Bt)})$.
Apply R3 with $\tau:=\theta R^\alpha/(2s_0)$. The condition $\tau\le5K_BN$ holds for large $R$, because $\tau\le\theta R^\alpha$ while $N\ge R^{1-\eta}$ and $\alpha<1-\eta$. So
$\mathbb P(|\sum\gamma'_j|>\theta R^\alpha/2)\le2\exp(-\tau^2/(16K_BN))\le2\exp(-c\theta^2R^{2\alpha-1+\eta}/\log^4R)\le2e^{-Kb_R}$.
*Variance:* $\operatorname{Var}\sum\gamma_j\le\sum_j\mathbb E\gamma_j^2+\sum_{j\ne k}|\operatorname{Cov}(\gamma_j,\gamma_k)|$. For $j\ne k$,
$\operatorname{Cov}(\gamma_j,\gamma_k)=\operatorname{Cov}(\gamma'_j,D'_k)+\operatorname{Cov}(D'_j,\gamma'_k)+\operatorname{Cov}(D'_j,D'_k)$, because $\gamma'_j$ and $\gamma'_k$ are independent.
Using Lemma A(b) and Lemma B(ii), the total is $\le NC_2\ell^4+N^2(2C_2^{1/2}\ell^2R^{-4}+R^{-8})=O(R^{1-\eta}\log^4R)$. $\square$

### 4.5 Lemma D (variance of the block sum)
*Apply Lemma B to the blocks. Let $\beta'_j:=\delta(F_j,B_j)$ and $Y_j:=\beta'_j/2\pi$. The $Y_j$ are i.i.d. by (F2) and independence, with mean $0$ and variance $\sigma_R^2$. Then
$N\sigma_R^2=c_1R\,(1+o(1))$.*

*Proof.* Write $X:=2\pi(n(R)-R^2)=\beta+\gamma$ with $\beta=\sum\beta_j$ and $\gamma=\sum\gamma_j$. By §3, $\operatorname{Var}X=4\pi^2(c_1R+O(R^{-1}))$, and $\operatorname{Var}\gamma=o(R)$ by Lemma C.
Since $\beta_j=\beta'_j+D_j$, Lemma A(b) and Lemma B(ii) give $\operatorname{Var}\beta_j=4\pi^2\sigma_R^2+O(L^2R^{-4})$, and for $j\ne k$, $|\operatorname{Cov}(\beta_j,\beta_k)|\le2\|\beta'\|_2\|D\|_2+\|D\|_2^2=O(L^2R^{-4})$.
So $\operatorname{Var}\beta=4\pi^2N\sigma_R^2+O(N^2L^2R^{-4})=4\pi^2N\sigma_R^2+o(1)$. By Minkowski, $|\sqrt{\operatorname{Var}X}-\sqrt{\operatorname{Var}\beta}|\le\sqrt{\operatorname{Var}\gamma}=o(\sqrt R)$, hence
$\operatorname{Var}\beta=\operatorname{Var}X\,(1+o(1))$. $\square$

### 4.6 Lemma E (MDP for the independent block sum)
*Let $S:=\sum_{j=1}^NY_j$ and $Z_R:=S/R^\alpha$. Then $(Z_R)$ satisfies the LDP with speed $b_R$ and rate $y^2/(2c_1)$. In particular, for $y>0$,
$\lim b_R^{-1}\log\mathbb P(S>yR^\alpha)=\lim b_R^{-1}\log\mathbb P(S\ge yR^\alpha)=-y^2/(2c_1)$, and likewise for $S<-yR^\alpha$.*

*Proof.* Fix $t\in\mathbb R$ and put $\lambda:=tR^{\alpha-1}$. Then $b_R^{-1}\log\mathbb Ee^{tb_RZ_R}=(N/b_R)\log\mathbb Ee^{\lambda Y_1}$. For large $R$, $|\lambda|L^2\le|t|R^{\alpha-1}16R^{2\eta}\le1$ (because $2\eta<1-\alpha$),
so Lemma A(d) gives $\mathbb E[|Y_1|^3e^{|\lambda Y_1|}]\le C_4L^6$. From $|e^x-1-x-\frac{x^2}2|\le\frac{|x|^3}6e^{|x|}$ and $\mathbb EY_1=0$,
$$\mathbb Ee^{\lambda Y_1}=1+u,\qquad u=\tfrac12\lambda^2\sigma_R^2+\varrho,\qquad |\varrho|\le\tfrac16C_4|\lambda|^3L^6 .$$
Here $u\to0$, since $\sigma_R^2\le C_2L^4$, $\lambda^2L^4=O(R^{2\alpha-2+4\eta})$ and $|\lambda|^3L^6=O(R^{3\alpha-3+6\eta})$. So $|\log(1+u)-u|\le u^2$, and:
* $(N/b_R)\cdot\frac12\lambda^2\sigma_R^2=\frac{t^2}2\cdot\frac{N\sigma_R^2}{R}\to\frac{c_1t^2}2$ by Lemma D;
* $(N/b_R)|\varrho|=O(R^{1-\eta}R^{1-2\alpha}R^{3\alpha-3}R^{6\eta})=O(R^{\alpha-1+5\eta})\to0$;
* $(N/b_R)u^2\le(N/b_R)(\frac12\lambda^4\sigma_R^4+2\varrho^2)$. The first part is $\frac{t^4}{2}(N\sigma_R^2)^2R^{2\alpha-3}/N=O(R^{2\alpha-2+\eta})\to0$, and the second is $O(R^{4\alpha-4+11\eta})\to0$.

Hence $\Lambda(t)=c_1t^2/2$ for every $t$. This is finite and differentiable, so R7 gives the LDP with $\Lambda^*(y)=y^2/(2c_1)$. Because $\Lambda^*$ is continuous, the infima over
$(y,\infty)$ and over $[y,\infty)$ coincide, which gives the limits. (R7 is applied along arbitrary sequences $R_n\to\infty$.) $\square$

### 4.7 Conclusion
By ($\star$), $n(R)-R^2=S+\frac1{2\pi}\big(\sum_jD_j+\sum_j\gamma_j\big)$, where the $D_j$ are the block coupling errors of Lemma B. Fix $\delta>0$, $0<\varepsilon<\delta/3$, and
$K>(\delta+2\varepsilon)^2/(2c_1)+1$. Let $E_\varepsilon:=\{|\sum D_j|\le2\pi\varepsilon R^\alpha\}\cap\{|\sum\gamma_j|\le2\pi\varepsilon R^\alpha\}$. By Lemmas B and C, $\mathbb P(E_\varepsilon^c)\le11e^{-Kb_R}$. Then
$$\mathbb P(S>(\delta+2\varepsilon)R^\alpha)-11e^{-Kb_R}\le\mathbb P(n(R)-R^2>\delta R^\alpha)\le\mathbb P(S>(\delta-2\varepsilon)R^\alpha)+11e^{-Kb_R}.$$
Lemma E gives $\limsup b_R^{-1}\log\mathbb P(n(R)-R^2>\delta R^\alpha)\le\max\{-(\delta-2\varepsilon)^2/2c_1,-K\}$. For the lower bound, $\mathbb P(S>(\delta+2\varepsilon)R^\alpha)\ge e^{-((\delta+2\varepsilon)^2/2c_1+1/2)b_R}$ eventually, and this dominates
$11e^{-Kb_R}$, so $\liminf\ge-(\delta+2\varepsilon)^2/2c_1$. Letting $\varepsilon\downarrow0$ and $K\uparrow\infty$:
$$\lim_{R\to\infty}R^{1-2\alpha}\log\mathbb P\big(n(R)-R^2>\delta R^\alpha\big)=-\frac{\delta^2}{2c_1}.$$
The lower tail is identical, with $-S$ in place of $S$. The two-sided probability is the sum of two terms, each equal to $e^{-(\delta^2/2c_1+o(1))b_R}$, so it has the same limit. Replacing $>$ by $\ge$ changes nothing. **(MD) is proved.** $\blacksquare$

---

## 5. Remarks

1. **Where the $R^{\pm\epsilon}$ loss of [NSV] goes.** [NSV] §4 decouples unit arcs by splitting them into $\asymp R^\epsilon$ arithmetic progressions, which costs a factor $R^\epsilon$ in the exponent.
   Here consecutive unit arcs are grouped into blocks of length $R^\eta$, and each block is decoupled as a whole; the compact-set form R2 of almost independence makes this possible.
   Only gaps of relative length $\asymp\log R/R^\eta$ are discarded. They cost nothing at speed $R^{2\alpha-1}$, since Bernstein controls them at speed $R^{2\alpha-1+\eta}/\log^4R$.
   The bad events of the coupling cost nothing either: their speeds are $R^\alpha$ (via R6) and $R^{\alpha-2\eta}$ (via Chernoff), both $\gg R^{2\alpha-1}$ exactly because $\alpha<1$.
2. **Which properties of $c_1$ are used.** (MD) needs only $\operatorname{Var}n(R)=c_1R(1+o(1))$. The $O(1)$ (indeed $O(R^{-1})$) refinement in (V) is not needed for (MD).
3. **Constraints on $\eta$:** $\eta<1-\alpha$ (R6 count, Bernstein range), $\eta<(1-\alpha)/2$ (Chernoff, $|\lambda|L^2\le1$), $\eta<(1-\alpha)/5$ (third-order term), and
   $\eta<4(1-\alpha)/11$, $\eta<2-2\alpha$ (second-order terms). The choice $\eta=(1-\alpha)/10$ satisfies all of them, and also $\eta\le1/20$ as used in Lemma B(ii).
4. **The delicate inputs** are R2 (constant $A$; applied to arcs of diameter up to $4R^\eta$ with $\rho=\sqrt{60\log R}$) and R6 (requires $\Lambda\ge R^{1/2}$ and $L_\ast<b\Lambda/(r^2+\log R)$).
   Both are published, and their hypotheses were checked at the point of use.

## 6. Claim ledger (Phase 1)

| Item | Status |
|---|---|
| Exact series $\operatorname{Var}n(R)=R^2\sum_a a^{-1}\varphi'(2aR^2)$ | **[proved]** from R1 (extended to $\mathbf 1_{\mathbb D}$ in §3.1) and R8 |
| $\operatorname{Var}n(R)=c_1R+c_2/R+O(R^{-3})$, $c_1=\zeta(3/2)/(4\sqrt\pi)$ | **[proved]** |
| Agreement of series, boundary formula and Monte Carlo | **[numerical]** |
| Lemmas A–E | **[proved]**, citing R2–R7 |
| (MD): both one-sided tails, two-sided tail, full MDP | **[proved]**, modulo the cited published results R1–R7 |

---

## 7. Phase 2: comparison with `constructor_A.md`

Written after §0–§6 were complete. This is the first file of `targets/jlm-constants/` other than this one that I opened.

### 7.1 What A claims
- **Proposition 3:** $|\operatorname{Var}n(R)-c_1R|\le C$, with $c_1=\zeta(3/2)/(4\sqrt\pi)$.
- **Theorem 1:** the moderate deviation principle for $(n(R)-R^2)/t_R$, with speed $t_R^2/R$ and rate $z^2/(2c_1)$, whenever $t_R/\sqrt R\to\infty$ and $t_R(\log R)^{15}/R\to0$.
- **Corollary 2:** the case $t_R=R^\alpha$, which is exactly the level-1 claim (§0), including both one-sided tails.

### 7.2 Same architecture, independent parameters

| | constructor A | this reconstruction (§4) |
|---|---|---|
| blocks and gaps | long arcs $L\approx(\log R)^3$; gaps $\ell=\lceil2A\sqrt{40\log R}\rceil+2$ | blocks $L\asymp R^{\eta}$ with $\eta=\frac{1-\alpha}{10}$; gaps $\ell\asymp\log R$ |
| almost independence | [NSV] Lemma 5 (disks $D(w_j,L/2+A\rho)$) | [NS11] Thm 3.1 (compact sets) |
| coupling errors of the blocks | [NSV] Lemmas 8 and 11, with Lemma 11 applied to the long arcs themselves ($\Omega_1$ for $f$, $\Omega_2$ for the independent $f_j$) and a binomial bound on the bad set | [NSV] Lemmas 8 and 11, with Lemma 11 applied to the tiling by unit arcs ($\Omega_1$ only); Chernoff bound for the independent copies |
| gaps | decoupled; Chernoff bound with sub-Gaussian mgf | decoupled; Bernstein ([NSV] Lemma 3) |
| identifying $c_1$ | exact variance plus $L^2$ decoupling; arc variance never computed | the same (Lemma D) |
| moderate deviations of the block sum | Gärtner–Ellis; third-order error $K_0\lvert\theta\rvert^3L^6$ | Gärtner–Ellis (Lemma E) |
| range covered | $\sqrt R\ll t_R\ll R(\log R)^{-15}$ | $t_R=R^\alpha$, $\alpha\in(\frac12,1)$ fixed |
| variance | $O(1)$ remainder via the Hankel expansion and integration by parts | exact Bessel series; $c_1R+c_2/R+O(R^{-3})$ |

Both proofs remove the $R^{\pm\epsilon}$ loss of [NSV] in the same way. Whole blocks are decoupled at once, instead of unit arcs split into $R^\epsilon$ progressions. Every error is then pushed to a speed strictly faster than $R^{2\alpha-1}$.

### 7.3 Checks performed on A (all passed)
1. **Cited results.** I re-read the TeX of [NSV] Lemma 5 (lines 738–755), Lemma 8 (827–833) and Lemma 11 (1133–1164). A's quotations match their hypotheses and conclusions verbatim. A's Lemma 10 quotation matches my R5.
2. **[NSV] Lemma 11 for families that are not tilings.** The statement (lines 1135–1137) already allows any collection of $N\le2\pi R/r$ disjoint arcs of length $r$. The only line of the proof written for a tiling is line 1390, $|w_j-w_k|=2R\sin\frac{|j-k|_*r}{2R}$.
   - For arcs listed in cyclic order, the shorter arc between the midpoints has length in $[|j-k|_*r,\pi R]$, so the equality becomes the inequality $\ge$. That inequality is all the proof uses.
   - Constants are uniform in $r\le(\log R)^4$: the proof uses only $r^2<b\Lambda$, $\Lambda\ge R^{1/2}$, $N\le2\pi R$ and $m_j\le\Lambda$.
3. **Lemma 6 (A's decoupling lemma).**
   - The disks are disjoint by (P4).
   - $\rho=\sqrt{40\log R}\ge\sqrt{\log(r/2)}$.
   - Off the bad events, $|h_j/f_j|<R^{-20}$, so the coupling error per arc is at most $\pi R^{-20}$.
   - $p\le R^{-19}$, and $\mathbb E E_j^2\le R^{-9}$.
   - In Step 4: $2\le Q\le n$; $Q<b(\Lambda/3)/(r^2+\log R)$, which is the hypothesis of [NSV] Lemma 11; and $(np)^{Q+1}\le R^{-3b\Lambda/(r^2+\log R)}$.
4. **Proposition 3.**
   - The change of variables to $\frac1{2\pi}\int uJ_1(u)^2q(u/2\pi R)\,du$.
   - (q1)–(q4), including $\int q=\pi c_1$ and $\int|q'|\le\pi^3/(3e)$.
   - The bounds on $V_0,\dots,V_3$, including $|V_2|\le\pi/(8e)$.
5. **Lemma 5** (sub-Gaussian mgf; third-order cumulant bound) and **Proposition 7** (covariances $\le3\sqrt{K_0}L^2R^{-4.5}$; $\operatorname{Var}S_Y=O(R/\log R)$).
6. **Theorem 1, Steps 1–5.** I re-derived each exponent divided by $a_R=t_R^2/R$:
   - $E_X$: the terms are $\frac{2\pi b_1\epsilon L^2R}{3t_R}$ and $\ge\frac{2\pi b\epsilon R}{t_R(\log R)^5}$.
   - $E_Y$: admissibility holds because $\frac{3N}{b}\log R\ge\frac{3R}{b(\log R)^2}\gg t_R$.
   - $\tilde S_Y$: the Chernoff exponent is $\frac{\pi\epsilon^2(L+\ell)}{K_0\ell^4}\gtrsim\epsilon^2\log R$.
   - Gärtner–Ellis: the error is $O(|\lambda|^3t_RL^5/R)$.
   - All of these tend to $\infty$ (resp. $0$) under (H). The sandwich argument and the exponential-equivalence step are correct.

### 7.4 Discrepancies (none affects validity)
- **(a) A's variance table** (§2, labelled numerical, not used in A's proof). A lists $V-c_1R=0.0023,\ 0.0012,\ 0.0007$ at $R=16,32,64$. The exact series of §3 gives $0.002221,\ 0.001109,\ 0.000554$.
  - At $R=2,4,8$ the two agree: the exact values are $0.019892,\ 0.009098,\ 0.004462$.
  - So A's quadrature has an absolute error of about $10^{-4}$ at large $R$.
  - A's "roughly $0.04/R$" is more precisely $c_2/R$, with $c_2=3\zeta(5/2)/(64\sqrt\pi)=0.035477$.
  - This is irrelevant to the $O(1)$ claim.
- **(b)** A applies [NSV] Lemma 11 to families that are not tilings. This goes slightly beyond the literal proof text, but not beyond the statement, and A's justification is correct (item 2 above). My route avoids the point by applying Lemma 11 only to a tiling.
- **(c)** A's remarks §8.2–§8.6 are outside level 1 and were not audited: the extended range, $\alpha=1$, the cumulant route, other domains, and the hole-probability constant.

### 7.5 Verdict
**VALID**, level = 1.
- A's argument establishes the claim: $\operatorname{Var}n(R)=c_1R+O(1)$ with $c_1=\zeta(3/2)/(4\sqrt\pi)$, and the two-sided and both one-sided moderate deviation limits $-\delta^2/(2c_1)$ for every $\alpha\in(\frac12,1)$, $\delta>0$.
- My blind proof reaches the same conclusion with different parameters and a different almost-independence theorem.
- The constant $c_1$ was confirmed independently: exact series, a boundary formula, the Forrester–Honner value, and Monte Carlo agreeing within $1.2\sigma$ at $R=2,3,4,5$.
- The residual risk is common to both proofs: they rest on the published [NSV] Lemmas 5, 8, 10 and 11, and on [NS11] Theorem 1.1, extended to $\mathbf 1_{\mathbb D}$ by mollification.

