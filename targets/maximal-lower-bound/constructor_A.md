# Constructor A — target `maximal-lower-bound` (P089-Q2 / P107-Q2)

Constructor A, first pass, 2026-12-06. Files: this note and `code_A/` (Python 3 + numpy/scipy/sympy; index in Part III).

Sources:
- Paata Ivanisvili, B. Jaye, F. Nazarov, *Lower bounds for uncentered maximal functions in any dimension*, IMRN 2017 no. 8, arXiv:1602.05895 ("IJN").
- A. K. Lerner, J. Anal. Math. 112 (2010) ("Lerner").
- The checker's sketch: `catalog/openness/A2_weights.md`, block P089-Q2 / P107-Q2.

Tags as in `ROLES.md`. **[proved]** means a complete proof is written in this file. Nothing here has yet been audited or blindly reconstructed. The novelty of Part II has not been checked (that is the literature role's job).

---

## 0. Summary

**M1 (done).** $c_1(p)=p/(p-1)$ for every $1<p<\infty$ **[proved]** (Theorem I.8). Every step of the checker's sketch is correct; §I.11 gives a verdict for each step. Write $d_K=(1+\frac1{2m})^{-K}$ for the hull density of the hierarchical set $E_{m,K}$. Then

$$\frac p{p-1}\Big(1+\frac{d_K^{\,p-1}}p\Big)\ \le\ \frac{\|M1_{E_{m,K}}\|_p^p}{|E_{m,K}|}\ \le\ \frac p{p-1}\Big(1+\frac1{m+1}+d_K^{\,p-1}\Big).$$

So the sets $E_{m,m^2}$ with $m\to\infty$ are near-extremal for every $p$ at once, uniformly on $p\ge1+\delta$. As $p\to1$, the condition $(p-1)K/m\to\infty$ is necessary, and together with $m\to\infty$ it is sufficient.

**M2 (answered for $n=2$, pending audit).** $c_2(p)=p/(p-1)$ for every $1<p<\infty$ **[proved]** (Theorem II.8). So the constant $(p/(p-1))^{1/p}$ in IJN Corollary 1 is sharp for the strong maximal function in the plane. The proof has three steps:

1. **Diagonal reduction.** For $G(x,y)=g(y-x)$ one has $M_SG=Tg(y-x)$. Here $T$ is the one-dimensional maximal operator over trapezoid kernels whose support contains the point, and $T=\max(M,K_L,K_R)$ (Lemmas II.1–II.2).
2. **Localization.** $c_2(p)\le\|Tg\|_p^p/\|g\|_p^p$ for every bounded compactly supported $0\le g\ne0$ (Lemma II.3).
3. **Pointwise comparison.** For the hierarchical sets of M1, two sharp density estimates (Lemmas II.5–II.6) give $T1_E\le(1+\eta_m)M1_E$ on $\mathrm{conv}\,E$, with $\eta_m=O(\log m/m)$ (Lemma II.7). Outside the hull, $T\le\frac32M$, and Part I shows the level sets there are small.

Consequences and side results:
- $c_n(p)\le(p/(p-1))^{\lceil n/2\rceil}$ for all $n$ **[proved]**; the previous bound was $(p/(p-1))^n$.
- $c_n(p)=p/(p-1)$ for $n\ge3$ **[conditional]** on an $n$-dimensional localization lemma (§II.7).
- Sharp pointwise bounds $Tg\le\frac32Mg$ and $T1_E\le\Phi(M1_E)$ with $\Phi(s)=\frac{s(3-2s)}{2-s}$ **[proved]**.
- An explicit non-asymptotic bound $c_2(p)\le B_2(p)<\frac32\cdot\frac p{p-1}$ **[proved]**. It came before the main theorem and is now superseded (Appendix II.A).

### Claim ledger

| ID | Claim | Tag | Where |
|---|---|---|---|
| A1 | $Mf=\max(M_Lf,M_Rf)$ for $0\le f\in L^1_{\rm loc}(\mathbb R)$ | [proved] | Lemma I.1 |
| A2 | Rising sun with equality; $\lvert\{M_R1_E>s\}\rvert=\lvert\{M_L1_E>s\}\rvert=\lvert E\rvert/s$ for $0<s<1$ | [proved] (classical) | Lemma I.2, Cor. I.3 |
| A3 | $c_1(p)=p/(p-1)$ for all $1<p<\infty$, with explicit rate | [proved] | Thm I.8 |
| A4 | For any set of hull density $d$: ratio $\ge\frac p{p-1}(1+d^{p-1}/p)$ | [proved] | Prop. I.9 |
| A5 | $M_S[g(y-x)]=Tg(y-x)$ and $T=\max(M,K_L,K_R)$ | [proved] | Lemmas II.1–II.2 |
| A6 | $c_2(p)\le\lVert Tg\rVert_p^p/\lVert g\rVert_p^p$ | [proved] | Lemma II.3 |
| A7 | $Tg\le\frac32Mg$, sharp | [proved] | Lemma II.4 |
| A8 | $\lvert E\cap I\rvert\le\psi(\lvert I\rvert)$; $\lvert F_K\cap[0,w]\rvert\ge\frac{m+1}{m+2}\psi(w)$ (both sharp) | [proved] | Lemmas II.5–II.6 |
| A9 | $T1_E\le(1+\eta_m)M1_E$ on $\mathrm{conv}E_{m,K}$, with $1+\eta_m=(1+\frac2m)(1+\frac1{2m})^{3+\log_2m}$ | [proved] | Lemma II.7 |
| A10 | **$c_2(p)=p/(p-1)$ for all $1<p<\infty$** | [proved] | Thm II.8 |
| A11 | $c_{n_1+n_2}\le c_{n_1}c_{n_2}$; $c_n(p)\le(p/(p-1))^{\lceil n/2\rceil}$ | [proved] | Cor. II.9 |
| A12 | $c_n(p)=p/(p-1)$ for $n\ge3$ | [conditional on the $n$-dim. localization (L$_n$)] | §II.7 |
| A13 | $T1_E\le\Phi(M1_E)$ for every set $E$, $\Phi(s)=s(3-2s)/(2-s)$, sharp | [proved] | Lemma II.A1 |
| A14 | $c_2(p)\le B_2(p)=1+\int_0^1s^{p-2}(\frac{3-2s}{2-s})^pds<\frac32\frac p{p-1}$ (superseded by A10) | [proved] | Prop. II.A2 |
| A15 | Single diagonal strip: $T1_{[0,1]}(-r)=\frac{2r+1}{2r^2+2r+1}$ | "$\ge$" [proved]; "$=$" [numerical] | §II.A |

---

# Part I. $n=1$: $c_1(p)=p/(p-1)$

## I.0 Conventions

For $0\le f\in L^1_{\rm loc}(\mathbb R)$ and $x\in\mathbb R$, define

$$Mf(x)=\sup_{I\ni x}\frac1{|I|}\int_If,\qquad M_Rf(x)=\sup_{h>0}\frac1h\int_x^{x+h}f,\qquad M_Lf(x)=\sup_{h>0}\frac1h\int_{x-h}^{x}f.$$

Here $I$ runs over compact intervals of positive length containing $x$. Open or half-open intervals give the same values, because $\int_a^bf$ is continuous in $(a,b)$.

Further conventions:
- $c_1(p):=\inf\{\|Mf\|_p^p/\|f\|_p^p:\ 0\le f\in L^p(\mathbb R),\ f\ne0\}$.
- $|A|$ is Lebesgue measure.
- All integrands are nonnegative, so Tonelli's theorem is used freely.

## I.1 $M=\max(M_L,M_R)$

**Lemma I.1** [proved]. For $0\le f\in L^1_{\rm loc}(\mathbb R)$, $Mf(x)=\max(M_Lf(x),M_Rf(x))$ for every $x$.

*Proof.*
- ($\ge$) The intervals $[x,x+h]$ and $[x-h,x]$ contain $x$.
- ($\le$) Let $I=[a,b]\ni x$ with $a<b$. If $x=a$ (resp. $x=b$), the average over $I$ is a right (resp. left) average at $x$. If $a<x<b$, the average is a convex combination:

$$\frac1{b-a}\int_a^bf=\frac{x-a}{b-a}\Big(\frac1{x-a}\int_a^xf\Big)+\frac{b-x}{b-a}\Big(\frac1{b-x}\int_x^bf\Big)\le\max(M_Lf(x),M_Rf(x)).$$

Take the supremum over $I$. ∎

## I.2 Rising sun lemma (precise form)

**Lemma I.2** [proved; classical, F. Riesz]. Let $0\le g\in L^1_{\rm loc}(\mathbb R)$ satisfy

**(H)** $\frac1h\int_0^hg\to0$ and $\frac1h\int_{-h}^0g\to0$ as $h\to\infty$.

(H) holds, for example, if $g\in L^r$ for some $1\le r<\infty$, by Hölder: $\frac1{|I|}\int_Ig\le|I|^{-1/r}\|g\|_r$. Let $s>0$ and $U:=\{M_Rg>s\}$. Then:
- $U$ is open;
- every connected component of $U$ is a bounded open interval $(a,b)$ with $\int_a^bg=s(b-a)$;
- consequently $\int_Ug=s\,|U|$ (both sides in $[0,\infty]$).

The same holds for $M_L$: apply the lemma to $g(-\,\cdot)$.

*Proof.* Let $G(x):=\int_0^x(g-s)$ (oriented integral); $G$ is continuous. For $x<y$ we have $\frac1{y-x}\int_x^yg>s\iff G(y)>G(x)$. Hence $x\in U$ if and only if $G(y)>G(x)$ for some $y>x$.

*Openness.* If $G(y)>G(x)$ with $y>x$, then $G(y)>G(x')$ for every $x'<y$ close enough to $x$.

*Behaviour at infinity.* By (H), $G(y)=\int_0^yg-sy\to-\infty$ as $y\to+\infty$, and $G(x)=s|x|-\int_x^0g\to+\infty$ as $x\to-\infty$.

Let $(a,b)$ be a component of $U$, with $-\infty\le a<b\le+\infty$; finite endpoints are not in $U$.

1. *$b<\infty$, and $G(x)<G(b)$ for $x\in(a,b)$.* Fix $x\in(a,b)$. Since $G$ is continuous and $G(+\infty)=-\infty$, $\max_{[x,\infty)}G$ is attained at some $x^*$. No $y>x^*$ has $G(y)>G(x^*)$, so $x^*\notin U$. As $[x,b)\subset U$, this forces $x^*\ge b$; in particular $b<\infty$. Since $b\notin U$, $G\le G(b)$ on $[b,\infty)$, so $\max_{[x,\infty)}G=G(b)$. Since $x\in U$, $G(x)<\max_{[x,\infty)}G=G(b)$.
2. *$a>-\infty$.* Otherwise step 1 gives $G<G(b)$ on $(-\infty,b)$, contradicting $G(-\infty)=+\infty$.
3. *$G(a)=G(b)$.* Since $a\notin U$, $G(y)\le G(a)$ for all $y>a$; in particular $G(b)\le G(a)$. Step 1 and continuity give $G(a)\le G(b)$. Hence $\int_a^bg=s(b-a)$.

$U$ is the disjoint union of its countably many components; summing gives $\int_Ug=s|U|$. ∎

**Corollary I.3** [proved]. Let $E\subset\mathbb R$ be measurable with $0<|E|<\infty$, and let $0<s<1$. Then

$$|\{M_R1_E>s\}|=|\{M_L1_E>s\}|=\frac{|E|}s,$$

and both sets are empty for $s\ge1$.

*Proof.* $1_E\in L^1$ satisfies (H). By the Lebesgue density theorem, a.e. $x\in E$ has $M_R1_E(x)\ge\lim_{h\downarrow0}\frac1h|E\cap[x,x+h]|=1>s$. So $|E\setminus U|=0$ and $\int_U1_E=|E|$, and Lemma I.2 gives $s|U|=|E|$. The same argument works for $M_L$. Finally $M_R1_E\le1$. ∎

For the sets used below (finite unions of disjoint nondegenerate compact intervals), every interior point of $E$ has $M_L1_E=M_R1_E=1$, and the exceptional set is the finite set $\partial E$.

## I.3 Lerner's lower bound

**Lemma I.4** [proved; Lerner 2010]. For $1<p<\infty$ and $0\le f\in L^p(\mathbb R)$,

$$\|Mf\|_p^p\ \ge\ \|M_Rf\|_p^p\ =\ \frac p{p-1}\int f\,(M_Rf)^{p-1}\ \ge\ \frac p{p-1}\|f\|_p^p.$$

Hence $c_1(p)\ge p/(p-1)$. Moreover $\|M_R1_E\|_p^p=\frac p{p-1}|E|$ whenever $0<|E|<\infty$.

*Proof.* $f$ satisfies (H), so the superlevel sets of $M_Rf$ are open (Lemma I.2). Thus $M_Rf$ is lower semicontinuous, hence Borel. By the layer-cake formula, Lemma I.2 and Tonelli,

$$\int(M_Rf)^p=p\!\int_0^\infty\!s^{p-1}|\{M_Rf>s\}|\,ds=p\!\int_0^\infty\!s^{p-2}\!\!\int_{\{M_Rf>s\}}\!\!f\,dx\,ds=p\!\int\!f(x)\!\int_0^{M_Rf(x)}\!s^{p-2}ds\,dx=\frac p{p-1}\!\int\! f(M_Rf)^{p-1}.$$

By the Lebesgue differentiation theorem, $M_Rf\ge f$ a.e.; and $Mf\ge M_Rf$ by definition. For $f=1_E$ we have $M_R1_E=1$ a.e. on $E$. ∎

So for indicators the only loss is the gap between $M$ and $M_R$. We need sets on which $\{M_L1_E>s\}$ and $\{M_R1_E>s\}$ almost coincide for most levels $s$.

## I.4 The hierarchical set

Parameters: a real $m>0$ and an integer $K\ge1$. We use two children per cluster; general $N$ is treated in Remark I.10(d). Set $\rho:=\frac m{m+1}$ and

$$F_0=[0,1],\ L_0=1;\qquad F_{i+1}=F_i\cup\big(F_i+(1+\tfrac1m)L_i\big),\quad L_{i+1}=(2+\tfrac1m)L_i;\qquad E=E_{m,K}:=F_K.$$

**Lemma I.5** [proved].
- (a) $F_i$ is a disjoint union of $2^i$ compact unit intervals, $\mathrm{conv}F_i=[0,L_i]$, $|F_i|=2^i$, and $F_i=L_i-F_i$ (symmetric).
- (b) $d_i:=|F_i|/L_i=(1+\frac1{2m})^{-i}$, so $1=d_0>d_1>\dots>d_K$.
- (c) *Clusters.* Let $\mathcal C_K=\{E\}$. Recursively, for $C=F_{i+1}+\tau\in\mathcal C_{i+1}$, put its two *children* $F_i+\tau$ and $F_i+\tau+(1+\frac1m)L_i$ into $\mathcal C_i$. Then $\mathcal C_i$ consists of $2^{K-i}$ translates of $F_i$ ("clusters of order $i$") with pairwise disjoint hulls. The union of hulls $H_i:=\bigcup_{C\in\mathcal C_i}\mathrm{conv}C$ satisfies $E=H_0\subset H_1\subset\dots\subset H_K=[0,L_K]$ and $|H_i|=2^{K-i}L_i=|E|/d_i$.
- (d) *Gaps.* Let $C=F_{i+1}+\tau\in\mathcal C_{i+1}$ with $0\le i<K$. The open interval $\Gamma_C=(\tau+L_i,\ \tau+(1+\frac1m)L_i)$ between the hulls of its children is a *gap of order $i$*; it has length $L_i/m$. Its left neighbour is $C^-=F_i+\tau$, whose hull ends at the left endpoint of $\Gamma_C$. Its right neighbour is $C^+=F_i+\tau+(1+\frac1m)L_i$, whose hull (of length $L_i$) starts at the right endpoint of $\Gamma_C$.
- (e) For $C\in\mathcal C_i$, $\mathrm{conv}C\setminus C$ is the union of the gaps of orders $0,\dots,i-1$ contained in $\mathrm{conv}C$.

*Proof.*
- (a) By induction. $F_i+(1+\frac1m)L_i\subset[(1+\frac1m)L_i,(2+\frac1m)L_i]$ is separated from $[0,L_i]$ by $(L_i,(1+\frac1m)L_i)$. For symmetry: $L_{i+1}-F_i=(1+\frac1m)L_i+(L_i-F_i)=(1+\frac1m)L_i+F_i$.
- (b) $d_{i+1}=\frac{2|F_i|}{(2+1/m)L_i}=\frac{d_i}{1+1/(2m)}$.
- (c) By induction from $i=K$ downward: the children's hulls are disjoint subintervals of the parent's hull. Also $|E|/d_i=2^KL_i/2^i$.
- (d) Immediate from the definitions and (a).
- (e) By induction on $i$: $\mathrm{conv}(F_{i+1}+\tau)=\mathrm{conv}C^-\cup\overline{\Gamma_C}\cup\mathrm{conv}C^+$ and $C=C^-\cup C^+$. ∎

## I.5 Covering lemma

Let $t_0:=1$ and $t_i:=\rho d_{i-1}$ for $1\le i\le K+1$, so that $1=t_0>t_1>\dots>t_{K+1}=\rho d_K>0$. Put

$$A_s:=\{M_L1_E>s\}\cap\{M_R1_E>s\}.$$

**Lemma I.6** [proved].
- (i) If $x$ lies in a gap of order $j$, then $M_R1_E(x)>\rho d_j$ and $M_L1_E(x)>\rho d_j$.
- (ii) If $0\le i\le K$ and $0<s<t_i$, then $H_i\setminus A_s\subset\partial E$. Hence $|A_s|\ge|E|/d_i$.

*Proof.*
(i) Let the gap be $(\alpha,\beta)$, with $\beta-\alpha=L_j/m$. Its right neighbour $C^+$ has hull $[\beta,\beta+L_j]$ and mass $|C^+|=d_jL_j$. For $x\in(\alpha,\beta)$ put $h=\beta+L_j-x\in(L_j,(1+\frac1m)L_j)$. Then

$$M_R1_E(x)\ \ge\ \frac{|E\cap[x,x+h]|}h\ \ge\ \frac{d_jL_j}{h}\ >\ \frac{d_jL_j}{(1+1/m)L_j}=\rho d_j .$$

The left side is the mirror image, using $C^-$ with hull $[\alpha-L_j,\alpha]$.

(ii) Let $x\in H_i\setminus\partial E$, say $x\in\mathrm{conv}C$ with $C\in\mathcal C_i$.
- If $x\in\mathrm{int}E$, then $M_L1_E(x)=M_R1_E(x)=1>s$.
- Otherwise $x\in\mathrm{conv}C\setminus C$. By Lemma I.5(e), $i\ge1$ and $x$ lies in a gap of order $j\le i-1$. By (i) and since $d$ is decreasing, $M_L1_E(x),M_R1_E(x)>\rho d_j\ge\rho d_{i-1}=t_i>s$.

So $H_i\setminus\partial E\subset A_s$, and $|A_s|\ge|H_i|=|E|/d_i$. ∎

## I.6 Level sets

**Proposition I.7** [proved]. For $0<s<1$,

$$|\{M1_E>s\}|=\frac{2|E|}s-|A_s|\ \le\ \begin{cases}\dfrac{2|E|}s-\dfrac{|E|}{d_i}\ \le\ (2-\rho)\dfrac{|E|}s, & t_{i+1}\le s<t_i\ \ (0\le i\le K),\\[3mm] \dfrac{2|E|}s, & 0<s<t_{K+1}=\rho d_K,\end{cases}$$

and $\{M1_E>s\}=\emptyset$ for $s\ge1$. The intervals $[t_{i+1},t_i)$, $0\le i\le K$, partition $[\rho d_K,1)$.

*Proof.* By Lemma I.1, $\{M1_E>s\}=\{M_L1_E>s\}\cup\{M_R1_E>s\}$. Inclusion–exclusion and Corollary I.3 give the identity. For $t_{i+1}\le s<t_i$, Lemma I.6(ii) gives $|A_s|\ge|E|/d_i$, and $s\ge t_{i+1}=\rho d_i$ gives $|E|/d_i\ge\rho|E|/s$. Finally $M1_E\le1$. ∎

## I.7 Integration and the limit

**Theorem I.8** [proved]. Let $1<p<\infty$, $m>0$, $K\ge1$ an integer, and $\theta:=\rho d_K$. Then

$$\frac p{p-1}\ \le\ \frac{\|M1_{E_{m,K}}\|_p^p}{|E_{m,K}|}\ \le\ \frac p{p-1}\Big[(2-\rho)+\rho\,\theta^{p-1}\Big]\ \le\ \frac p{p-1}\Big[1+\frac1{m+1}+e^{-(p-1)K/(2m+1)}\Big].$$

Consequently $c_1(p)=p/(p-1)$ for every $1<p<\infty$.

*Proof.* The lower bound is Lemma I.4. For the upper bound, combine the layer-cake formula with Proposition I.7:

$$\int(M1_E)^p=p\int_0^1s^{p-1}|\{M1_E>s\}|\,ds\le p|E|\Big[2\!\int_0^\theta\! s^{p-2}ds+(2-\rho)\!\int_\theta^1\! s^{p-2}ds\Big]=\frac{p|E|}{p-1}\big[2\theta^{p-1}+(2-\rho)(1-\theta^{p-1})\big].$$

The right side equals the middle expression. Next:
- $2-\rho=1+\frac1{m+1}$;
- $\rho\,\theta^{p-1}\le d_K^{p-1}$;
- $d_K=(1+\frac1{2m})^{-K}\le e^{-K/(2m+1)}$, because $\log(1+x)\ge\frac x{1+x}$.

Given $p$ and $\varepsilon>0$, choose $m$ with $\frac1{m+1}<\frac\varepsilon2$, then $K$ with $e^{-(p-1)K/(2m+1)}<\frac\varepsilon2$. This gives $c_1(p)\le\|M1_E\|_p^p/\|1_E\|_p^p<\frac p{p-1}(1+\varepsilon)$. ∎

*Explicit choice.* Take $m\in\mathbb N$ and $K=m^2$. Since $m^2/(2m+1)\ge m/3$, the relative error $\varepsilon_m(p):=\frac{p-1}p\cdot\frac{\|M1_E\|_p^p}{|E|}-1$ satisfies

$$0\le\varepsilon_m(p)\le\frac1{m+1}+e^{-(p-1)m/3}.$$

## I.8 $p$ close to $1$, large $p$, and necessity of $K/m\to\infty$

**Proposition I.9** [proved]. Let $E\subset\mathbb R$ be measurable with $0<|E|<\infty$ and bounded hull $[\alpha,\beta]$, and let $d:=|E|/(\beta-\alpha)$. Then

$$\frac{\|M1_E\|_p^p}{|E|}\ \ge\ \frac p{p-1}\Big(1+\frac{d^{\,p-1}}p\Big).$$

*Proof.* We have $M\ge M_R$ and $M\ge M_L$ everywhere, and $M_R1_E=0$ on $(\beta,\infty)$. Hence

$$\|M1_E\|_p^p\ge\int_{(-\infty,\beta]}(M_R1_E)^p+\int_\beta^\infty(M_L1_E)^p=\frac p{p-1}|E|+\int_\beta^\infty(M_L1_E)^p,$$

using Lemma I.4. For $x>\beta$, $M_L1_E(x)\ge|E|/(x-\alpha)$, and

$$\int_\beta^\infty|E|^p(x-\alpha)^{-p}dx=\frac{|E|^p(\beta-\alpha)^{1-p}}{p-1}=\frac{|E|\,d^{p-1}}{p-1}.\qquad ∎$$

**Remark I.10.**
- (a) *Two-sided rate for $E_{m,K}$.* Since $d_K\ge e^{-K/(2m)}$, the relative error satisfies $\frac1pe^{-(p-1)K/(2m)}\le\varepsilon\le\frac1{m+1}+e^{-(p-1)K/(2m+1)}$. So $(p-1)K/m\to\infty$ is necessary for near-extremality, and with $m\to\infty$ it is sufficient. That $m\to\infty$ is also necessary is only [numerical] (Table I.2: the ratio stays far from the target at fixed $m$).
- (b) *$p\to1$.* Along any $p_k\downarrow1$ we may take $m_k\to\infty$ with $(p_k-1)K_k/m_k\to\infty$; for instance $K=m^2$ works whenever $(p-1)m\to\infty$. For each fixed $p>1$, $K=m^2$ works. Uniformly, $\sup_{p\ge1+\delta}\varepsilon_m(p)\le\frac1{m+1}+e^{-\delta m/3}\to0$.
- (c) *Large $p$.* Uniformly in $p\ge2$, $\varepsilon_m(p)\le\frac1{m+1}+e^{-m/3}$. Since $c_1(p)-1=\frac1{p-1}\to0$, it is natural to ask for the excess over 1. The bound gives $\frac{\|M1_E\|_p^p}{|E|}-1\le\frac1{p-1}\big(1+p\,\varepsilon_m(p)\big)$, so the excess is captured to relative accuracy $\vartheta$ once $m\gtrsim p/\vartheta$. Nothing degenerates for any fixed $p$.
- (d) *General $N\ge2$ children per cluster* (the checker's version). Take $F_{i+1}=\bigcup_{r=0}^{N-1}\big(F_i+r(1+\frac1m)L_i\big)$, $L_{i+1}=(N+\frac{N-1}m)L_i$ and $d_i=(1+\frac{N-1}{Nm})^{-i}$. Every gap of order $j$ still has length $L_j/m$ and order-$j$ neighbours on both sides. So Lemmas I.5–I.6, Proposition I.7 and Theorem I.8 hold verbatim with this $d_K$.
- (e) The far field $s<\rho d_K$ is controlled only by the crude bound $2|E|/s$. By Proposition I.9 this is unavoidable in order of magnitude.

## I.11 Verdict on each step of the checker's sketch

*Dictionary* (checker's notation ↔ ours):
- level $k$ ↔ order $i=K-k$;
- $\ell_k$ ↔ $L_{K-k}$, and $D_k$ ↔ $d_{K-k}$;
- "level-$j$ gap" (between level-$j$ clusters, length $\ell_j/m$) ↔ gap of order $K-j$;
- $[\rho D_k,\rho D_{k+1})$ ↔ $[t_{i+1},t_i)$;
- $\rho D_{K+1}:=1$ ↔ $t_0=1$, and $\rho D_0$ ↔ $\theta=t_{K+1}$.

*Verdicts:*
1. Hierarchical set, $\ell_k=(N+(N-1)/m)\ell_{k+1}$: **correct** (Lemma I.5, Remark I.10(d)).
2. $D_K=1$, $D_0=(1+\frac{N-1}{Nm})^{-K}$, $D_k$ increasing in $k$: **correct** (Lemma I.5(b)).
3. Covering claim: **correct**; precise form in Lemma I.6. Three details had to be added. First, the average exceeds $\rho D_j$ *strictly* at every point of an open level-$j$ gap; the interval used runs from $x$ to the far end of the adjacent cluster and has length $<(1+1/m)\ell_j$. Second, "up to a null set" means the finite set $\partial E$, since interior points of $E$ have $M_L=M_R=1$. Third, $M=\max(M_L,M_R)$ needs proof (Lemma I.1).
4. Rising sun $|\{M_R1_E>s\}|\le|E|/s$: **correct**. In fact equality holds for $0<s<1$ (Corollary I.3), under the hypothesis $0<|E|<\infty$; only "$\le$" is used.
5. Inclusion–exclusion $|\{M1_E>s\}|\le2|E|/s-|E|/D_k$: **correct** (Proposition I.7). The union of level-$k$ cluster hulls has measure $|E|/D_k$ and lies in $\{M_L1_E>s\}\cap\{M_R1_E>s\}$ up to $\partial E$.
6. $s|\{M1_E>s\}|/|E|\le2-s/D_k\le2-\rho$ on $[\rho D_k,\rho D_{k+1})$, and $\le2$ below $\rho D_0$: **correct**.
7. Integration: **correct**; identical to Theorem I.8. One also uses $M1_E\le1$, so levels $s\ge1$ contribute nothing.
8. Limit $m\to\infty$, $K/m\to\infty$: **correct**, with the explicit rate above. $K/m\to\infty$ is also necessary (Proposition I.9).

No step is wrong. The lower bound is Lerner's (Lemma I.4).

## I.12 Numerical confirmation [numerical]

Code:
- `code_A/hier.py`: exact level sets of $M_R1_E$, $M_L1_E$, $M1_E$ for finite unions of intervals, via the rising-sun structure (prefix sums), and $\|M1_E\|_p^p$ (exact on the far-field range, Simpson in $\log s$ elsewhere).
- `code_A/m1_verify.py`: the checks below.

**Table I.1** — step checks. Sampling: 400 random levels; 60 levels in each $[t_{i+1},t_i)$; brute force at 300 random gap points × 4 levels.

| $(m,K)$ | rising-sun rel. error | $\min\lvert A_s\rvert\,d_i/\lvert E\rvert$ (claim $\ge1$) | $\max\lvert\{M1_E>s\}\rvert/(2\lvert E\rvert/s-\lvert E\rvert/d_i)$ (claim $\le1$) | brute-force mismatches |
|---|---|---|---|---|
| (1,6) | 1.0e-14 | 1.000000 | 1.000000 | 0 |
| (2,8) | 1.4e-14 | 1.000000 | 1.000000 | 0 |
| (4,10) | 5.2e-14 | 1.000000 | 1.000000 | 0 |
| (9,12) | 4.1e-14 | 1.000000 | 1.000000 | 0 |

Values exactly 1 mean that the inequalities are attained: for $s$ just below $t_i$, $A_s=H_i$ up to a finite set.

**Table I.2** — $\|M1_E\|_p^p/|E|$ / the bound of Theorem I.8 (middle expression).

| $(m,K)$, $d_K$ | $p=1.25$ | $p=2$ | $p=3$ | $p=5$ | $p=10$ |
|---|---|---|---|---|---|
| (4,10), 0.308 | 8.112 / 8.818 | 2.446 / 2.794 | 1.676 / 1.873 | 1.358 / 1.504 | 1.186 / 1.333 |
| (9,12), 0.523 | 8.439 / 9.227 | 2.570 / 3.047 | 1.690 / 1.949 | 1.322 / 1.430 | 1.157 / 1.223 |
| (16,11), 0.713 | 8.688 / 9.553 | 2.730 / 3.381 | 1.775 / 2.224 | 1.341 / 1.562 | 1.144 / 1.205 |
| target $p/(p-1)$ | 5 | 2 | 1.5 | 1.25 | 1.111 |

With at most $2^{12}$ intervals, $d_K$ is far from 0, so the far-field term dominates for small $p$. The limit comes from the proven bound, not from these numbers.

---

# Part II. $n=2$: $c_2(p)=p/(p-1)$

## II.0 Setting

For $f\in L^1_{\rm loc}(\mathbb R^2)$, $M_Sf(P)=\sup_{Q\ni P}\frac1{|Q|}\int_Q|f|$. The supremum runs over closed axis-parallel rectangles $Q$ of positive area containing $P$. Parallelograms with sides parallel to two fixed independent vectors reduce to this case by a linear change of variables, which preserves $\|Mf\|_p^p/\|f\|_p^p$. Define $c_2(p):=\inf\{\|M_Sf\|_p^p/\|f\|_p^p:\ 0\le f\in L^p(\mathbb R^2),\ f\ne0\}$.

- **Lower bound** [proved; IJN Cor. 1]: $c_2(p)\ge\frac p{p-1}$. Direct proof: let $0\le f\in L^p(\mathbb R^2)$. Apply Lebesgue differentiation in $y$ to $y\mapsto\int_{x_1}^{x_2}f(s,y)\,ds$ for all rational $x_1<x_2$, and approximate arbitrary intervals by rational ones. This gives $M_Sf(x,y)\ge M[f(\cdot,y)](x)$ for a.e. $y$ and all $x$. Integrating Lemma I.4 over $y$ finishes the proof.
- **Product upper bound** (known): $M_S(f_1\otimes f_2)=Mf_1\otimes Mf_2$, so $c_2\le c_1^2=(p/(p-1))^2$.

## II.1 Diagonal functions and the trapezoid operator

For $0\le g\in L^1_{\rm loc}(\mathbb R)$, $\sigma\in\mathbb R$ and $\lambda,\mu>0$, put

$$\mathcal A(g;\sigma,\lambda,\mu):=\frac1{\lambda\mu}\int_0^\lambda\!\!\int_0^\mu g(\sigma+a+b)\,db\,da=\int g\,k_{\sigma,\lambda,\mu}.$$

Here $k_{\sigma,\lambda,\mu}$ is the density of $\sigma+\lambda U+\mu V$, with $U,V$ independent and uniform on $[0,1]$. It is a trapezoid on $[\sigma,\sigma+\lambda+\mu]$ with ramps of length $\min(\lambda,\mu)$ and plateau height $1/\max(\lambda,\mu)$; note that $\mathcal A$ is symmetric in $(\lambda,\mu)$. Define

$$Tg(u):=\sup\{\mathcal A(g;\sigma,\lambda,\mu):\ \lambda,\mu>0,\ \sigma\le u\le\sigma+\lambda+\mu\},$$
$$K_Lg(u):=\sup_{\lambda,\mu>0}\mathcal A(g;u,\lambda,\mu),\qquad K_Rg(u):=\sup_{\lambda,\mu>0}\mathcal A(g;u-\lambda-\mu,\lambda,\mu).$$

**Lemma II.1 (diagonal reduction)** [proved]. Let $G(x,y):=g(y-x)$. Then $M_SG(x_0,y_0)=Tg(y_0-x_0)$ for every $(x_0,y_0)$.

*Proof.* Let $Q=[x_1,x_2]\times[y_1,y_2]$ with $\lambda=x_2-x_1$ and $\mu=y_2-y_1$. Substituting $x=x_2-a$ and $y=y_1+b$,

$$\frac1{|Q|}\int_QG=\frac1{\lambda\mu}\int_0^\lambda\!\!\int_0^\mu g(y_1-x_2+a+b)\,db\,da=\mathcal A(g;\sigma,\lambda,\mu),\qquad \sigma:=y_1-x_2.$$

If $(x_0,y_0)\in Q$, then $u_0:=y_0-x_0\in[y_1-x_2,\,y_2-x_1]=[\sigma,\sigma+\lambda+\mu]$.

Conversely, let $(\sigma,\lambda,\mu)$ satisfy $u_0\in[\sigma,\sigma+\lambda+\mu]$. Then the intervals $[u_0-\sigma-\mu,\,u_0-\sigma]$ and $[0,\lambda]$ intersect; pick $c$ in both. Set $x_2:=x_0+c$, $x_1:=x_2-\lambda$, $y_1:=\sigma+x_2$ and $y_2:=y_1+\mu$. Then $x_1\le x_0\le x_2$ because $0\le c\le\lambda$, and $y_0-y_1=u_0-\sigma-c\in[0,\mu]$. So $(x_0,y_0)\in Q$ and $\frac1{|Q|}\int_QG=\mathcal A(g;\sigma,\lambda,\mu)$. ∎

**Lemma II.2** [proved]. $Tg=\max(Mg,K_Lg,K_Rg)$ pointwise.

*Proof.*
($\ge$) $K_L$ and $K_R$ are suprema over subfamilies. For $M$: let $[\sigma,\sigma+\lambda]\ni u$. Then

$$\mathcal A(g;\sigma,\lambda,\mu)=\frac1\mu\int_0^\mu\Big(\frac1\lambda\int_{\sigma+b}^{\sigma+b+\lambda}g\Big)db\ \longrightarrow\ \frac1\lambda\int_\sigma^{\sigma+\lambda}g\qquad(\mu\downarrow0),$$

because the inner average is continuous in $b$; and $u\in[\sigma,\sigma+\lambda+\mu]$ for every $\mu$.

($\le$) Fix $(\sigma,\lambda,\mu)$ admissible for $u$; by symmetry assume $\lambda\ge\mu$. With $h(c):=\frac1\lambda\int_c^{c+\lambda}g$ we have $\mathcal A=\frac1\mu\int_\sigma^{\sigma+\mu}h(c)\,dc$, a uniform mixture of windows $[c,c+\lambda]$. If $c\le u\le c+\lambda$, then $h(c)\le Mg(u)$.
- *Plateau, $u\in[\sigma+\mu,\sigma+\lambda]$.* Every window contains $u$, so $\mathcal A\le Mg(u)$.
- *Left ramp, $u\in[\sigma,\sigma+\mu)$.* Windows with $c\le u$ contain $u$, since $c+\lambda\ge\sigma+\lambda\ge\sigma+\mu>u$. Put $\mu':=\sigma+\mu-u$ and $\theta=(u-\sigma)/\mu$. The windows with $c\in(u,\sigma+\mu]$ average to $\frac1{\mu'}\int_u^{\sigma+\mu}h=\mathcal A(g;u,\lambda,\mu')\le K_Lg(u)$. Hence $\mathcal A\le\theta\,Mg(u)+(1-\theta)K_Lg(u)$.
- *Right ramp, $u\in(\sigma+\lambda,\sigma+\lambda+\mu]$.* Windows with $c\ge u-\lambda$ contain $u$. Those with $c<u-\lambda$ average to $\mathcal A(g;\sigma,\lambda,u-\lambda-\sigma)$, a kernel whose support ends at $u$, hence at most $K_Rg(u)$. ∎

## II.2 Localization

**Lemma II.3** [proved]. Let $1<p<\infty$, and let $0\le g\in L^\infty(\mathbb R)$, $g\ne0$, vanish outside $[0,w]$. Then

$$c_2(p)\le\frac{\|Tg\|_p^p}{\|g\|_p^p}.$$

If $\|Tg\|_p=\infty$ there is nothing to prove; in fact $Tg\le\frac32Mg\in L^p$ by Lemma II.4.

*Proof.* By homogeneity assume $g\le1_{[0,w]}$. For $n\ge1$ let $F_n(x,y):=g(y-x)\,1[0\le x+y\le2n]$. Use the coordinates $u=y-x$, $t=(x+y)/2$ (Jacobian 1); then $\|F_n\|_p^p=n\|g\|_p^p$. Fix $R>w/4$ and split $\mathbb R^2$ into the slab $S=\{-R\le t\le n+R\}$ and the regions $\Omega_-=\{t<-R\}$, $\Omega_+=\{t>n+R\}$.

*The slab.* $F_n\le G$, so $M_SF_n\le M_SG=Tg(u)$ by Lemma II.1. Hence $\int_S(M_SF_n)^p\le(n+2R)\|Tg\|_p^p$.

*Reduction to $\Omega_-$.* The map $\iota(x,y)=(n-y,n-x)$ is an isometry that maps axis-parallel rectangles to axis-parallel rectangles. It preserves $u$, sends $t\mapsto n-t$, and satisfies $F_n\circ\iota=F_n$. So $M_SF_n\circ\iota=M_SF_n$ and $\int_{\Omega_+}=\int_{\Omega_-}$.

*Pointwise bound on $\Omega_-$.* We have $F_n\le1_{D_n}$ with $D_n:=\{0\le u\le w,\ 0\le t\le n\}$, whose projections are $\pi_x(D_n)=[-\frac w2,n]$ and $\pi_y(D_n)=[0,n+\frac w2]$. For $P=(x_0,y_0)$ put $\alpha:=\mathrm{dist}(x_0,\pi_xD_n)$ and $\beta:=\mathrm{dist}(y_0,\pi_yD_n)$. *Claim:*

$$M_SF_n(P)\le\Gamma(\alpha,\beta):=\min\Big\{1,\ \frac w{w+\max(\alpha,\beta)},\ \frac{w(n+w)}{\alpha\beta}\Big\}.$$

*Proof of the claim.* Let $Q=[x_1,x_2]\times[y_1,y_2]\ni P$, with $X=x_2-x_1$ and $Y=y_2-y_1$.
- The first bound holds because $F_n\le1$.
- For each $x$, the section $J(x):=\{y:(x,y)\in D_n\}$ is an interval of length $\le w$ contained in $\pi_yD_n$. Suppose $\ell:=|J(x)\cap[y_1,y_2]|>0$. The interval $[y_1,y_2]$ contains $y_0$ and the set $J(x)\cap[y_1,y_2]$, which lies at distance $\ge\mathrm{dist}(y_0,J(x))\ge\beta$ from $y_0$. Hence $Y\ge\ell+\beta$ and $\ell/Y\le\ell/(\ell+\beta)\le w/(w+\beta)$. Averaging over $x\in[x_1,x_2]$ gives $\frac1{|Q|}\int_Q1_{D_n}\le\frac w{w+\beta}$. The same argument with $x$-sections gives $\le\frac w{w+\alpha}$.
- Each section of $D_n$ has length $\le w$, and $|[x_1,x_2]\cap\pi_xD_n|\le n+\frac w2$. So $|Q\cap D_n|\le w(n+w)$. If $Q\cap D_n\ne\emptyset$, then $X\ge\alpha$ and $Y\ge\beta$.

*Regions.* If $x_0\ge-\frac w2$ and $y_0\ge0$, then $t_0\ge-\frac w4>-R$. Also, on $\Omega_-$: $x_0>n$ forces $y_0<-2R-n$, and $y_0>n+\frac w2$ forces $x_0<-2R-n-\frac w2$. Hence $\Omega_-\subset\mathrm{I}\cup\mathrm{II}\cup\mathrm{III}$, where:
- $\mathrm{I}=\{x_0\in[-\frac w2,n],\ y_0<-2R-x_0\}$; here $\alpha=0$ and $\beta=-y_0>2R+x_0$;
- $\mathrm{II}=\{y_0\in[0,n+\frac w2],\ x_0<-2R-y_0\}$; here $\beta=0$ and $\alpha>2R+y_0-\frac w2$;
- $\mathrm{III}=\{\alpha>0,\ \beta>0\}$, the four corner regions of the box $\pi_xD_n\times\pi_yD_n$.

*Integrals.*
- Region I:

$$\int_{\mathrm I}\Gamma^p\le\int_{-w/2}^n\int_{2R+x_0}^\infty\Big(\frac w{w+\beta}\Big)^pd\beta\,dx_0=\frac{w^p}{p-1}\int_{-w/2}^n(w+2R+x_0)^{1-p}dx_0.$$

This is $O(n^{2-p})$ for $p<2$, $O(\log n)$ for $p=2$, and $O(1)$ for $p>2$; in every case it is $o(n)$.
- Region II: the same bound, with $\frac w2+2R+y_0$ in place of $w+2R+x_0$.
- Region III: $P\mapsto(\alpha,\beta)$ is a measure-preserving injection of each corner region into $(0,\infty)^2$. By symmetry it suffices to integrate over $\alpha\ge\beta$:
  - for $\beta\le n+w$, using $\frac w{w+\alpha}$: $\frac{w^p}{p-1}\int_0^{n+w}(w+\beta)^{1-p}d\beta=o(n)$;
  - for $\beta>n+w$, using $\frac{w(n+w)}{\alpha\beta}$: $\frac{w^p(n+w)^p}{p-1}\int_{n+w}^\infty\beta^{1-2p}d\beta=\frac{w^p(n+w)^{2-p}}{2(p-1)^2}=o(n)$.

Altogether $\|M_SF_n\|_p^p\le(n+2R)\|Tg\|_p^p+o(n)$. Hence

$$c_2(p)\le\liminf_n\frac{\|M_SF_n\|_p^p}{\|F_n\|_p^p}\le\frac{\|Tg\|_p^p}{\|g\|_p^p}.\qquad ∎$$

## II.3 General comparison of $T$ and $M$

**Lemma II.4** [proved]. For $0\le g\in L^1_{\rm loc}(\mathbb R)$ and every $u$,

$$K_Lg(u)\le\tfrac32M_Rg(u),\qquad K_Rg(u)\le\tfrac32M_Lg(u),\qquad\text{hence}\qquad Mg\le Tg\le\tfrac32\,Mg .$$

The constant $\frac32$ is best possible. Even the cruder bound $Tg\le2Mg$ is immediate: $k_{\sigma,\lambda,\mu}\le1/\max(\lambda,\mu)\le2/(\lambda+\mu)$ on its support, which contains $u$.

*Proof.* Fix $u$ and $a\le b$. Put $F(v):=\int_0^vg(u+r)\,dr$ for $v\ge0$, and $s:=M_Rg(u)=\sup_{v>0}F(v)/v$. Writing the kernel as a mixture of windows,

$$\mathcal A(g;u,a,b)=\frac1{ab}\int_0^a\big(F(r+b)-F(r)\big)dr=\frac1{ab}\Big[\int_b^{a+b}F-\int_0^aF\Big].\tag{$*$}$$

Since $F\ge0$ and $F(v)\le sv$, this gives $\mathcal A\le\frac1{ab}\int_b^{a+b}sv\,dv=s(1+\frac a{2b})\le\frac32s$. The case of $K_R$ is the mirror image.

*Sharpness.* Let $g_\varepsilon=\varepsilon^{-1}1_{[1,1+\varepsilon]}+1_{[1,2]}$ and $u=0$. Then $F(v)\le v$ for all $v$, so $M_Rg_\varepsilon(0)=1=Mg_\varepsilon(0)$. On the other hand $\mathcal A(g_\varepsilon;0,1,1)=(1-\frac\varepsilon2)+\frac12\to\frac32$. ∎

## II.4 Density estimates for $E_{m,K}$

**Notation.**
- Let $L_i=(2+\frac1m)^i$ and $d_i=2^i/L_i=(1+\frac1{2m})^{-i}$ for all integers $i\ge0$, and $\rho=\frac m{m+1}$, $\rho'=\frac{m+1}{m+2}$.
- Let $\psi:[0,\infty)\to[0,\infty)$ be the piecewise-linear interpolant of $(0,0),(L_0,2^0),(L_1,2^1),(L_2,2^2),\dots$:

$$\psi(\ell)=\ell\ \ (0\le\ell\le1),\qquad \psi(\ell)=2^i+\rho d_i(\ell-L_i)\ \ (L_i\le\ell\le L_{i+1}).$$

It is continuous, because $\rho d_i(L_{i+1}-L_i)=\rho d_iL_i(1+\frac1m)=2^i$. Its slopes $1>\rho d_0>\rho d_1>\cdots$ decrease, so $\psi$ is concave and nondecreasing with $\psi(0)=0$. Hence $q(\ell):=\psi(\ell)/\ell$ is nonincreasing on $(0,\infty)$, with $q=1$ on $(0,1]$ and $q(L_i)=d_i$.
- Let $\varphi_j(w):=|F_j\cap[0,w]|$ for $0\le w\le L_j$. By the symmetry $F_j=L_j-F_j$, also $|F_j\cap[L_j-w,L_j]|=\varphi_j(w)$.

**Lemma II.5 (upper density)** [proved]. For every $K\ge0$ and every interval $I\subset\mathbb R$, $|F_K\cap I|\le\psi(|I|)$. This bound is sharp: equality holds for $I=\mathrm{conv}F_i$.

*Proof.* Induction on $K$.

*Base $K=0$.* $|[0,1]\cap I|\le\min(1,|I|)\le\psi(|I|)$.

*Step $K-1\to K$.* $F_K=C^-\cup C^+$, with $C^-=F_{K-1}$ and $C^+=F_{K-1}+(1+\frac1m)L_{K-1}$, separated by a gap of length $\gamma:=L_{K-1}/m$.
- If $I$ meets only one of $C^\pm$, the induction hypothesis applies to a translate.
- Otherwise $I$ contains the gap. Let $I$ meet $\mathrm{conv}C^-$ in a final segment of length $u\le L_{K-1}$ and $\mathrm{conv}C^+$ in an initial segment of length $v\le L_{K-1}$; then $|I|\ge u+v+\gamma$. By symmetry and the induction hypothesis, the two pieces carry masses $\varphi_{K-1}(u)\le\psi(u)$ and $\varphi_{K-1}(v)\le\psi(v)$. By concavity,

$$|F_K\cap I|\le\psi(u)+\psi(v)\le2\psi\Big(\frac{u+v}2\Big)\le\psi(u+v+\gamma)\le\psi(|I|).$$

The third inequality is the claim $2\psi(y)\le\psi(2y+\gamma)$ for $0\le y\le L_{K-1}$. To see it, note that $h(y):=\psi(2y+\gamma)-2\psi(y)$ is absolutely continuous with $h'(y)=2\psi'(2y+\gamma)-2\psi'(y)\le0$ a.e., because $\psi'$ is nonincreasing and $2y+\gamma\ge y$. So $h$ is nonincreasing, and

$$h(y)\ge h(L_{K-1})=\psi(L_K)-2\psi(L_{K-1})=2^K-2\cdot2^{K-1}=0,$$

since $2L_{K-1}+\gamma=L_K$. ∎

**Lemma II.6 (lower profile; density ratios)** [proved].
- (a) For every $K\ge0$ and $0\le w\le L_K$: $\varphi_K(w)\ge\rho'\psi(w)$. This is sharp; it is attained at $w=(1+\frac1m)L_i$.
- (b) For $0<\ell_1\le\ell_2$: $\dfrac{q(\ell_1)}{q(\ell_2)}\le\big(1+\frac1{2m}\big)^{2+\log_2(\ell_2/\ell_1)}$.

*Proof of (a).* Induction on $K$. For $K=0$, $\varphi_0(w)=w=\psi(w)$. For the step $K-1\to K$:
- $w\le L_{K-1}$: $\varphi_K=\varphi_{K-1}$, and the induction hypothesis applies.
- $L_{K-1}\le w\le(1+\frac1m)L_{K-1}$: $\varphi_K(w)=2^{K-1}$, while

$$\psi(w)\le\psi\big((1+\tfrac1m)L_{K-1}\big)=2^{K-1}\big(1+\tfrac\rho m\big)=2^{K-1}\tfrac{m+2}{m+1}.$$

- $(1+\frac1m)L_{K-1}\le w\le L_K$: put $w'=w-(1+\frac1m)L_{K-1}\in[0,L_{K-1}]$. By the induction hypothesis and $q(w')\ge q(L_{K-1})=d_{K-1}$, we get $\varphi_K(w)=2^{K-1}+\varphi_{K-1}(w')\ge2^{K-1}+\rho'd_{K-1}w'$. On the other hand $\psi(w)=2^{K-1}+\rho d_{K-1}(w'+L_{K-1}/m)=2^{K-1}\frac{m+2}{m+1}+\rho d_{K-1}w'$. So $\rho'\psi(w)=2^{K-1}+\rho'\rho d_{K-1}w'\le\varphi_K(w)$.

*Proof of (b).*
- If $\ell_2\le1$, both values are 1.
- Otherwise let $L_{i_2}\le\ell_2<L_{i_2+1}$; then $q(\ell_2)\ge q(L_{i_2+1})=d_{i_2+1}$.
  - If $\ell_1<1$: $q(\ell_1)=1=d_0$, and $(2+\frac1m)^{i_2}\le\ell_2<\ell_2/\ell_1$ gives $i_2<\log_2(\ell_2/\ell_1)$.
  - If $\ell_1\ge1$: let $L_{i_1}\le\ell_1<L_{i_1+1}$; then $q(\ell_1)\le d_{i_1}$, and $(2+\frac1m)^{i_2-i_1-1}=L_{i_2}/L_{i_1+1}<\ell_2/\ell_1$ gives $i_2-i_1-1<\log_2(\ell_2/\ell_1)$.
- In both cases $q(\ell_1)/q(\ell_2)\le(1+\frac1{2m})^{i_2+1-i_1}\le(1+\frac1{2m})^{2+\log_2(\ell_2/\ell_1)}$. ∎

## II.5 Pointwise comparison of $T1_E$ and $M1_E$ on the hull

**Lemma II.7** [proved]. Let $m\ge1$, $K\ge1$ and $E=E_{m,K}$. For every $x\in[0,L_K]\setminus\partial E$,

$$T1_E(x)\le(1+\eta_m)\,M1_E(x),\qquad 1+\eta_m:=\Big(1+\frac2m\Big)\Big(1+\frac1{2m}\Big)^{3+\log_2m}\le e^{(7+\log_2m)/(2m)}.$$

*Proof.* If $x\in\mathrm{int}E$, then $T1_E(x)\le1=M1_E(x)$. Otherwise $x$ lies in a gap $(\alpha,\beta)$ of order $j$ (Lemma I.5(e)). By Lemma I.5(d), its right neighbour is $C^+=F_j+\beta$, with hull $[\beta,\beta+L_j]$. Put $r:=\beta-x\in(0,L_j/m)$. By Lemma II.2 it suffices to bound $K_L1_E(x)$ and $K_R1_E(x)$. The reflection $y\mapsto L_K-y$ maps $E$ onto itself and gaps of order $j$ onto gaps of order $j$; it swaps $K_L$ and $K_R$ and fixes $M$. So it suffices to treat $K_L$.

Fix $a\le b$ (WLOG, since $\mathcal A$ is symmetric) and write

$$\mathcal A:=\mathcal A(1_E;x,a,b)=\frac1a\int_0^aD(w)\,dw,\qquad D(w):=\frac{|E\cap[x+w,x+w+b]|}b,\qquad F(v):=|E\cap[x,x+v]|.$$

Four basic facts:
- **(U)** $D(w)\le\psi(b)/b=q(b)$ for every $w$, by Lemma II.5. Hence $\mathcal A\le q(b)$.
- **(Z)** If $a+b\le r$, then $\mathcal A=0$. So we may assume $b>r/2$.
- **(L)** For $0<\ell\le L_j$: $M1_E(x)\ge M_R1_E(x)\ge\frac{|C^+\cap[\beta,\beta+\ell]|}{r+\ell}=\frac{\varphi_j(\ell)}{r+\ell}\ge\frac{\rho'\psi(\ell)}{r+\ell}$, by Lemma II.6(a).
- **(L$_j$)** In particular, with $\ell=L_j$ and $r<L_j/m$: $M1_E(x)\ge\rho'\frac m{m+1}d_j$.

*Case 1: $r/2<b\le mr$.* By (U) and monotonicity of $q$, $\mathcal A\le q(r/2)$. Apply (L) with $\ell=mr\le L_j$: $M1_E(x)\ge\rho'\frac m{m+1}q(mr)$. By Lemma II.6(b),

$$\frac{\mathcal A}{M1_E(x)}\le\Big(1+\frac2m\Big)\frac{q(r/2)}{q(mr)}\le\Big(1+\frac2m\Big)\Big(1+\frac1{2m}\Big)^{3+\log_2m}.$$

*Case 2: $b>mr$ and $a\le r+L_j$.*
- Upper bound for $F(w+b)$: by Lemma II.5 and since $\psi(t)/t$ is nonincreasing, $F(w+b)\le\psi(w+b)\le q(b)(w+b)$.
- Lower bound for $F(w)$, $r<w\le a$: we have $w-r\le L_j$ and $w-r<b$, so $F(w)\ge\varphi_j(w-r)\ge\rho'\psi(w-r)\ge\rho'q(b)(w-r)$.
- Combining, for $0\le w\le a$, and using $w-\rho'(w-r)_+\le r+(1-\rho')w$:

$$D(w)=\frac{F(w+b)-F(w)}b\le q(b)\Big[1+\frac{w-\rho'(w-r)_+}b\Big]\le q(b)\Big[1+\frac rb+(1-\rho')\frac wb\Big].$$

- Averaging over $w\in[0,a]$ gives $\frac1a\int_0^a\frac wb\,dw=\frac a{2b}\le\frac12$. With $r/b<1/m$ and $1-\rho'=\frac1{m+2}$, this yields $\mathcal A\le q(b)\big[1+\frac1m+\frac1{2(m+2)}\big]$.
- Lower bound for $M$: if $b\le L_j$, (L) with $\ell=b$ gives $M1_E(x)\ge\rho'q(b)\frac b{r+b}\ge\rho'\frac m{m+1}q(b)$. If $b>L_j$, (L$_j$) and $q(b)\le q(L_j)=d_j$ give the same bound.
- Therefore $\frac{\mathcal A}{M1_E(x)}\le\big(1+\frac2m\big)\big(1+\frac1m+\frac1{2m+4}\big)\le\big(1+\frac2m\big)\big(1+\frac1{2m}\big)^{3+\log_2m}$. The last inequality holds because $(1+\frac1{2m})^{3+\log_2m}\ge1+\frac3{2m}$ for $m\ge1$.

*Case 3: $a>r+L_j$.* Then $b\ge a>L_j$, so $\mathcal A\le q(b)\le d_j\le(1+\frac2m)M1_E(x)$ by (U) and (L$_j$).

Taking the supremum over $a,b$ gives $K_L1_E(x)\le(1+\eta_m)M1_E(x)$. Finally, $1+\frac2m\le e^{2/m}$ and $(1+\frac1{2m})^{3+\log_2m}\le e^{(3+\log_2m)/(2m)}$. ∎

## II.6 Main theorem

**Theorem II.8** [proved]. Let $1<p<\infty$, $m\ge1$, $K\ge1$ and $E=E_{m,K}$. Then

$$\frac{\|T1_E\|_p^p}{|E|}\ \le\ \frac p{p-1}\Big[(1+\eta_m)^p\Big(1+\frac1{m+1}+d_K^{\,p-1}\Big)+2\Big(\frac32\Big)^p\Big(\frac1{m+1}+d_K^{\,p-1}\Big)\Big].$$

Consequently $c_2(p)=p/(p-1)$ for every $1<p<\infty$.

*Proof.* Let $H:=\mathrm{conv}E=[0,L_K]$.

*On $H$.* By Lemma II.7, outside the finite set $\partial E$ we have $T1_E\le(1+\eta_m)M1_E$. So $\int_H(T1_E)^p\le(1+\eta_m)^p\|M1_E\|_p^p$, and Theorem I.8 bounds the right side by $(1+\eta_m)^p\frac p{p-1}|E|(1+\frac1{m+1}+d_K^{p-1})$.

*Off $H$.* By Lemma II.4, $T1_E\le\frac32M1_E$. We bound the level sets outside $H$.
- For $s\in[t_{i+1},t_i)$ with $0\le i\le K$: $H\supset H_i$, and $H_i\setminus\partial E\subset A_s\subset\{M1_E>s\}$ by Lemma I.6(ii). Proposition I.7 gives $|\{M1_E>s\}|=2|E|/s-|A_s|$; Lemma I.6(ii) gives $|A_s|\ge|H_i|=|E|/d_i$; and $1/d_i\ge\rho/s$. Hence

$$|\{M1_E>s\}\setminus H|\le|\{M1_E>s\}|-|H_i|=\frac{2|E|}s-|A_s|-|H_i|\le\frac{2|E|}s-\frac{2|E|}{d_i}\le\frac{2(1-\rho)|E|}s.$$

- For $s<\rho d_K$: $|\{M1_E>s\}\setminus H|\le2|E|/s$.
- Hence, by the layer-cake formula,

$$\int_{\mathbb R\setminus H}(M1_E)^p\le\frac p{p-1}|E|\cdot2\big[(1-\rho)+(\rho d_K)^{p-1}\big]\le\frac{2p}{p-1}|E|\Big[\frac1{m+1}+d_K^{p-1}\Big].$$

Adding the two parts gives the displayed bound. Take $K=m^2$ and let $m\to\infty$. Then $\eta_m\to0$ and $d_K\le e^{-m/3}\to0$, so the right side tends to $p/(p-1)$. By Lemma II.3 (with $g=1_E$ and $w=L_K$), $c_2(p)\le p/(p-1)$. The reverse inequality is the lower bound in II.0. ∎

**Explicit near-extremizers.** Let $F_{m,n}(x,y)=1_{E_{m,m^2}}(y-x)\,1[0\le x+y\le2n]$, a union of $2^{m^2}$ parallel diagonal strips of width $1/\sqrt2$, cut off at the ends. Then

$$\lim_{m\to\infty}\limsup_{n\to\infty}\frac{\|M_SF_{m,n}\|_p^p}{\|F_{m,n}\|_p^p}=\frac p{p-1}.$$

With $K=m^2$ the relative error is $O_p(\log m/m)$. The dependence on $p$ is poor: the factor $(1+\eta_m)^p$ needs $m\gg p\log m$, and the tail term needs $m\gg(3/2)^p$. Using $T1_E\le\Phi(M1_E)$ in the tails (Lemma II.A1) does not change the exponential dependence on $p$.

## II.7 Consequences and the case $n\ge3$

**Corollary II.9** [proved]. Let $c_n(p)$ be the constant for the strong maximal function on $\mathbb R^n$. Then $c_{n_1+n_2}(p)\le c_{n_1}(p)\,c_{n_2}(p)$. Hence, for every $n\ge1$,

$$\frac p{p-1}\le c_n(p)\le\Big(\frac p{p-1}\Big)^{\lceil n/2\rceil}.$$

*Proof.* Rectangles in $\mathbb R^{n_1+n_2}$ are products of rectangles in $\mathbb R^{n_1}$ and $\mathbb R^{n_2}$. Averages of $f_1\otimes f_2$ factor, and suprema over the two independent factors of products of nonnegative numbers factor. So $M_S(f_1\otimes f_2)=M_Sf_1\otimes M_Sf_2$, and the ratio for $f_1\otimes f_2$ is the product of the two ratios. Combine with Theorems I.8 and II.8. ∎

**Remark II.10.**
- (a) The checker suggested looking for a two-parameter rising-sun or Bellman lower bound $c_2(p)\ge(p/(p-1))^{1+\delta}$. Theorem II.8 shows that no such bound exists.
- (b) Diagonal functions along any non-axis direction, $g(y-\lambda x)$ with $\lambda>0$, lead to the same operator $T$. A rectangle with sides $X,Y$ gives the kernel of $\sigma+\lambda XU+YV$, and the two widths range independently.

**Conditional extension to $n\ge3$** [conditional on (L$_n$) below]. Let $G(x)=g(x_1+\dots+x_n)$. The proof of Lemma II.1 shows $M_SG=T_ng(x_1+\dots+x_n)$. Here $T_ng(u)$ is the supremum of $\int g\,k$ over the densities $k$ of $\sigma+\sum_i\lambda_iU_i$ whose support contains $u$. The remaining steps adapt as follows (sketch):
- Let $\lambda_1=\max\lambda_i$. Such a $k$ is a mixture of windows of length $b=\lambda_1$ whose starts are spread over an interval of length $\le(n-1)b$.
- The windows that contain $u$ contribute at most $Mg(u)$.
- The windows lying to one side of $u$ are handled exactly as in Lemma II.7: Case 2 there uses only the pointwise window bound $D(w)\le q(b)[1+\frac rb+(1-\rho')\frac wb]$; and in Case 3, $b>L_j/(n-1)$ costs a factor $(1+\frac1{2m})^{2+\log_2(n-1)}$.
- So $T_n1_E\le(1+O(\frac{\log m+\log n}m))M1_E$ on $\mathrm{conv}E$, and $T_n\le n\,M$ everywhere.

The missing piece is:

**(L$_n$)** $c_n(p)\le\|T_ng\|_p^p/\|g\|_p^p$ for bounded compactly supported $0\le g\ne0$.

This would follow from truncating $G$ to a large cylinder in the hyperplane directions, but the off-cylinder estimate is more delicate than in Lemma II.3: points outside the cylinder can have all coordinates inside the coordinate projections of the support. Given (L$_n$), $c_n(p)=p/(p-1)$ for all $n$.

## II.8 Numerical evidence [numerical]

Code:
- `code_A/trap.py`: exact closed form of $\mathcal A(1_E;u,a,b)$ for finite unions of intervals; $K_L$ by a logarithmic grid search plus Nelder–Mead, which gives a *lower* estimate of the supremum; exact $M$; and $T=\max(M,K_L,K_R)$.
- `code_A/m2_diag.py`, `code_A/m2_orders.py`: Gauss–Legendre nodes (12 per gap), log-Gauss nodes in the tails up to $10^3\cdot L_K$, and an analytic far tail.
- `code_A/m2_lemmas_check.py`, `code_A/trap_tests.py`.

**Sanity checks.**
- Monte Carlo averages over random rectangles agree with the trapezoid formula of Lemma II.1: 0.3189 vs 0.3174, and 0.1016 vs 0.1011 (MC error about $10^{-3}$).
- Random trapezoids never exceed the computed $T$; the worst excess is $-8.9\cdot10^{-3}$.
- For a single interval, the computed $T$ reproduces $\frac{2r+1}{2r^2+2r+1}$ (§II.A).
- $K_L1_E\le\Phi(M_R1_E)$ at 150 random gap points of $E_{4,6}$: the maximum of $K_L-\Phi$ is $-7\cdot10^{-7}$.

**Lemmas II.5–II.7 checked directly** (`m2_lemmas_check.py`):
- For $m=1,2,4,9,16$ ($K=10$) and $m=64$ ($K=9$): $\max_I|E\cap I|/\psi(|I|)=1.000000$, and $\min_w\varphi_K(w)/\psi(w)=(m+1)/(m+2)$ exactly. So both lemmas are sharp.
- The observed $\max T/M$ at random gap points was 1.19, 1.15 and 1.07 for $m=2,4,16$, against the proven constants $1+\eta_m=4.88$, 2.70 and 1.40.

**Table II.1** — $\|T1_E\|_p^p/|E|$ (an estimate of the upper bound for $c_2(p)$ from Lemma II.3) / the 1D ratio $\|M1_E\|_p^p/|E|$.

| $p$ | $(2,4)$, $d_K=0.41$ | $(4,8)$, $d_K=0.39$ | $(8,8)$, $d_K=0.62$ | $p/(p-1)$ | $(p/(p-1))^2$ |
|---|---|---|---|---|---|
| 1.25 | 9.000 / 8.379 | 8.857 / 8.270 | 9.167 / 8.576 | 5 | 25 |
| 1.5 | 4.991 / 4.469 | 4.840 / 4.364 | 5.112 / 4.606 | 3 | 9 |
| 2 | 3.008 / 2.606 | 2.849 / 2.512 | 3.041 / 2.658 | 2 | 4 |
| 3 | 2.079 / 1.774 | 1.919 / 1.697 | 1.983 / 1.740 | 1.5 | 2.25 |
| 5 | 1.679 / 1.413 | 1.537 / 1.360 | 1.483 / 1.341 | 1.25 | 1.5625 |

**Where $T$ exceeds $M$.** The table below gives the $M^p$-weighted mean of $T/M-1$ over the gaps of the top orders, and the maximum of $T/M$ over the quadrature nodes inside the hull (from `m2_orders.py`).

| $m$ (with $K$) | 2 | 4 (8) | 8 (8) | 16 (7) | 32 (6) | 64 (6) |
|---|---|---|---|---|---|---|
| mean $T/M-1$ (bulk) | ≈0.12 | – | ≈0.07 | 0.048 | 0.031 | 0.019 |
| $\max T/M$ on the hull | 1.19 | 1.153 | – | 1.067 | – | 1.024 |

Both rows decay roughly like $\ln m/m$: the mean is about $0.28\ln m/m$ and the maximum about $0.4\ln m/m$, consistent with $\eta_m=O(\log m/m)$ in Lemma II.7. In the tails, outside the hull, $T/M$ goes up to about 1.20, close to the single-interval maximum $\frac{1+\sqrt2}2$. For these small $(m,K)$ the tail term dominates the gap between the 2D and 1D ratios in Table II.1; for example, at $(8,8)$, $p=2$, it accounts for 0.33 of the total excess 0.38. Theorem II.8 shows that this term vanishes as $m\to\infty$, $K/m\to\infty$.

---

## Appendix II.A (not needed for Theorem II.8): sharp bound for arbitrary sets, the explicit bound $B_2$, a single strip

**Lemma II.A1** [proved]. For every measurable $E\subset\mathbb R$,

$$K_L1_E\le\Phi(M_R1_E),\qquad K_R1_E\le\Phi(M_L1_E),\qquad\text{hence}\qquad T1_E\le\Phi(M1_E),\qquad \Phi(s)=\frac{s(3-2s)}{2-s}\ \ (0\le s\le1).$$

Properties of $\Phi$:
- $\Phi'(s)=\frac{2(1-s)(3-s)}{(2-s)^2}\ge0$;
- $\Phi(s)-s=\frac{s(1-s)}{2-s}\ge0$;
- $1-\Phi(s)=\frac{2(1-s)^2}{2-s}\ge0$;
- $\Phi(s)\le\frac32s$.

$\Phi$ is the best possible function here: see the sharpness paragraph at the end of the proof.

*Proof.* Use $(*)$ with $g=1_E$ and $a\le b$, and rescale to $b=1$, $t:=a\in(0,1]$. The profile $F$ is nondecreasing and 1-Lipschitz, with $F(0)=0$ and $F(v)\le sv$, where $s=M_R1_E(u)$. The cases $s=0$ and $s=1$ are trivial; let $0<s<1$.

Let $\phi:=F(t)\in[0,st]$. Since $F$ is 1-Lipschitz, $\int_0^tF\ge\phi^2/2$, and $F(v)\le\min(sv,\phi+v-t)$ for $v\ge t$. Hence $\mathcal A\le j(t,\phi)$, where

$$j(t,\phi):=\frac1t\Big[\int_1^{1+t}\min(sv,\phi+v-t)\,dv-\frac{\phi^2}2\Big].$$

The two lines cross at $v^*=\frac{t-\phi}{1-s}$. The function $j(t,\cdot)$ is concave, with $\partial_\phi j=\frac1t\big[\mathrm{clamp}(v^*-1;0,t)-\phi\big]$.

*Case $t\le1-s$.* Then $\partial_\phi j\le0$, so $\max_\phi j=j(t,0)=s(1+\frac t2)\le\frac{s(3-s)}2\le\Phi(s)$. The last inequality is equivalent to $s^2\le s$.

*Case $1-s<t\le1$.* The stationary point is $\phi_0=\frac{t-(1-s)}{2-s}\in[0,st]$, and $v^*=1+\phi_0$ lies in $(1,1+t)$. Set $j^*(t):=j(t,\phi_0)$; explicitly,

$$t\,j^*(t)=(1-t+\phi_0)\phi_0+\frac s2\big[(1+t)^2-(1+\phi_0)^2\big].$$

$j$ is $C^1$ near $(t,\phi_0(t))$ and $\partial_\phi j=0$ there. Using $\partial_t\!\int_1^{1+t}\min(\cdot)\,dv=s(1+t)-\phi_0$, the chain rule gives

$$t^2\frac{dj^*}{dt}=\frac s2t^2-(1-s)\phi_0-\Big(1-\frac s2\Big)\phi_0^2=\frac{(1-s)^2(1-t^2)}{2(2-s)}\ \ge0 .$$

So $j^*(t)\le j^*(1)$. At $t=1$ we have $\phi_0=\frac s{2-s}$, and

$$j^*(1)=\phi_0^2+\frac s2\Big(4-\frac4{(2-s)^2}\Big)=\frac{s(2-s)(3-2s)}{(2-s)^2}=\Phi(s).$$

$K_R$ follows by reflection. The final inequality follows from Lemma II.2, monotonicity of $\Phi$, and $\Phi(s)\ge s$.

*Sharpness.* Consider the profile $F^*=0$ on $[0,1-\phi_0]$, slope 1 on $[1-\phi_0,1+\phi_0]$, and $F^*(v)=sv$ beyond. Realize it by a block followed by a fine periodic set of density $s$. Along such sets $E_\varepsilon\subset(0,\infty)$ at $u=0$ we get $M1_{E_\varepsilon}(0)\to s$, while $\mathcal A(1_{E_\varepsilon};0,1,1)\to\Phi(s)$. ∎

**Proposition II.A2** [proved; superseded by Theorem II.8]. For all $p>1$,

$$c_2(p)\le B_2(p):=1+\int_0^1\Phi(s)^ps^{-2}ds=1+\int_0^1s^{p-2}\Big(\frac{3-2s}{2-s}\Big)^pds<\frac32\cdot\frac p{p-1}.$$

*Proof.* For $E=E_{m,K}$ we have $T1_E\le\min(1,\Phi(M1_E))$. Integrate $\chi:=\Phi^p$ against the level sets of Proposition I.7: $\int_{\mathbb R\setminus E}\chi(M1_E)=\int_0^1\chi'(s)\big(|\{M1_E>s\}|-|E|\big)ds$, and $\int_0^1\chi'(s)s^{-1}ds=1+I_p$ by parts. This gives

$$\frac{\|T1_E\|_p^p}{|E|}\le(2-\rho)(1+I_p)+\rho\big(\tfrac32\big)^p\tfrac p{p-1}(\rho d_K)^{p-1},\qquad I_p=\int_0^1\Phi^ps^{-2}.$$

Let $m\to\infty$ with $K=m^2$. Finally, $\Phi<\min(1,\frac32s)$ on $(0,1)$ gives $I_p<\frac{3/2}{p-1}+\frac12$. ∎

Properties of $B_2$:
- *Exact values* for integer $p$ (sympy, `code_A/b2_exact.py`):
  - $B_2(2)=\frac{11}2-4\ln2\approx2.72741$;
  - $B_2(3)=\frac{91}4-30\ln2\approx1.95558$;
  - $B_2(4)=\frac{325}2-232\ln2\approx1.68985$;
  - $B_2(5)=\frac{10271}8-1850\ln2\approx1.55272$;
  - $B_2(6)=\frac{104569}{10}-15084\ln2\approx1.46793$.
- $B_2(p)<(p/(p-1))^2$ for $p\le3$ [proved] and for $p=4,5$ [proved by these exact values].
- The crossover with $(p/(p-1))^2$ is at $p_c\approx5.2031$ [numerical; adaptive quadrature, error below $10^{-12}$].
- $(p-1)B_2(p)\to\frac32$ as $p\to1$ [proved]. The probability measures $(p-1)s^{p-2}ds$ on $(0,1]$ concentrate at $0$, and $\big(\frac{3-2s}{2-s}\big)^p\to\frac{3-2s}{2-s}$ uniformly, with value $\frac32$ at $s=0$.
- $B_2(p)-1\sim\sqrt{\pi/(8p)}$ as $p\to\infty$ [numerical: the ratio is 1.13, 1.04, 1.012, 1.004 at $p=10^2,\dots,10^5$; it is the standard Laplace asymptotics of $1-\Phi(s)\approx2(1-s)^2$, not written out]. So for large $p$ the product bound is better.

*Limits of this method* [proved]. For every set $E$ with $0<|E|<\infty$, $|\{x\notin E:M1_E(x)>s\}|\ge|E|(\frac1s-1)$ by Corollary I.3. Hence $\int_{\mathbb R\setminus E}\Phi(M1_E)^p\ge I_p|E|$. So pointwise bounds through $M1_E$ alone never beat $B_2(p)$. Theorem II.8 goes further by using the structure of the set (Lemmas II.5–II.7).

**A single diagonal strip** ($E=[0,1]$, point $u=-r<0$).
- The triangle kernel with $a=b=\frac{2r^2+2r+1}{2(r+1)}$ starting at $u$ gives $\mathcal A=\frac{2r+1}{2r^2+2r+1}$. So $T1_{[0,1]}(-r)\ge\frac{2r+1}{2r^2+2r+1}$ [proved].
- Equality holds [numerical; optimizer over all kernels].
- Then $T/M=1+\frac r{2r^2+2r+1}\le\frac{1+\sqrt2}2\approx1.207$.
- The ratio $1+2\int_0^\infty\big(\frac{2r+1}{2r^2+2r+1}\big)^pdr$ beats $(p/(p-1))^2$ only for $p<2.359$ [numerical]. Multiscale structure is necessary.

## II.B Routes that failed or were abandoned

- **Products** [failed, known]: they give exactly $(p/(p-1))^2$ in the limit.
- **A single strip** [failed]: since $T\ge M$, its ratio is at least $\|M1_{[0,1]}\|_p^p=1+\frac2{p-1}=\frac{p+1}{p-1}$. Multiscale sets are needed, as in 1D.
- **Pointwise bounds of $T1_E$ in terms of $M1_E$ alone** [failed]: they cannot go below $B_2(p)$ (Appendix II.A). The structure of $E_{m,K}$ is essential.
- **A genuinely two-dimensional lower bound above $p/(p-1)$**: impossible, by Theorem II.8.

---

# Part III. Code index (`code_A/`)

| file | purpose |
|---|---|
| `hier.py` | builds $E_{m,K}$ (general $N$); exact level sets of $M_L1_E$, $M_R1_E$, $M1_E$; $\lVert M1_E\rVert_p^p$ |
| `m1_verify.py` | Tables I.1–I.2: rising sun, covering lemma, level bound, brute force, ratios vs. proven bound |
| `trap.py` | exact trapezoid averages $\mathcal A(1_E;u,a,b)$; $K_L$, $K_R$, $M$, $T$ at a point |
| `trap_tests.py` | Monte Carlo check of Lemma II.1; random trapezoids $\le T$; single-strip profile |
| `m2_diag.py` | Table II.1: $\lVert T1_E\rVert_p^p/\lvert E\rvert$ vs. the 1D ratio |
| `m2_orders.py` | per-order excess of $T$ over $M$; pointwise maxima on the hull and in the tails |
| `m2_lemmas_check.py` | direct checks of Lemmas II.5, II.6(a), II.7 |
| `phi_bound.py`, `phi_grid.npy` | numerical maximization confirming the closed form of $\Phi$ (its $B_2$ printout is inaccurate for $p<1.5$; superseded by `m2_checks.py`) |
| `m2_checks.py` | $K_L\le\Phi(M_R)$ at random points; accurate $B_2(p)$, crossover $p_c$, strip ratio, $(p-1)B_2(p)$ as $p\to1$ |
| `b2_exact.py` | exact $B_2(p)$ for integer $p$ |

Typical run times on this machine are seconds to a few minutes (`m1_verify.py` about 1.5 min; `m2_diag.py 2,4 4,8 8,8` a few minutes with 8 processes).
