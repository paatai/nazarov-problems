Curated by Paata Ivanisvili

# d = 3 for N160, N159(b), N219: the missing inequality, an obstruction to its L² form, and a weaker form that would be enough

**Role:** constructor B, item 3 of the task. **Started** 00:38 PT, Tuesday 22 December 2026. Notation of `constructor_B.md` (called [B] below); "the manuscript" is X. Lai's preprint quoted there.

## 0. Answer in brief

| | Statement | Tag |
|---|---|---|
| 1 | The L² estimate for distant spheres which the method uses for $d=3$ (Proposition 7.2 of [B] = Lemma 8.2 of the manuscript), **without** the product hypothesis, is **false**. Density $\le2$, one scale, no masks are enough for a counterexample: spheres whose centres follow a planar random walk along a light ray. | [proved], Proposition 2, Corollary 3 |
| 2 | Exact formula for scalar products of smoothed spheres in $\mathbb R^3$ | [proved], Proposition 1 |
| 3 | A **weak-type** version (W) of the same estimate would give N160 ($1\le p<\frac43$), N159(b) ($1<p<\frac43$) and N219 ($q>4$) for $d=3$, and the ranges up to $\frac32$, $q>3$ under (LS)$_3$, (RS)$_3$ | [proved] implication, Lemma 4; (W) itself [open] |
| 4 | In the counterexample of 1 the weak-type bound holds with a constant, and $\|\cdot\|_p$ for $p=\frac43,\frac32$ does not grow | [numerical] |

**Is the product structure really essential?** For the L² step of the method: yes, some structure beyond the density is necessary in $d=3$ (it is not needed for $d\ge4$). For the theorems themselves: not known. The counterexample does not contradict $\mathrm{Sph}(p,3)$; it shows that the L² step must be replaced by a statement about level sets. The smallest missing statement is (M) in Section 4.

---

## 1. Where $d=3$ needs more than density

In the proof of Proposition 7.1 of [B] the scalar products of distant spheres are bounded by $\mathcal K(P,P')\le C(rr')^s(1+|P-P'|)^{-s}$, $s=\frac{d-1}2$, near contacts. With at most $CuV$ parameters at distance $\asymp V$ the row sums are $CuL^{2s}\sum_VV^{1-s}$ (one scale), and $CuL^{2s}t^{1-s}$ for each smaller scale $t$. For $s>1$ ($d\ge4$) both are summable. For $d=3$, $s=1$: a factor $\log L$ from one scale, and a factor equal to the number of scales. The manuscript replaces absolute values by incidence estimates (Appendix A of [B]); they use that the parameters form a product $Y\times\mathcal R$ with coefficients $g(y)h(r)$. Without the product hypothesis the missing inequality is

**(L)** *For $d=3$ and the hypotheses of Proposition 7.1 of [B] (separated sets $\mathcal S_L$, density (7.1) with $u$, amplitudes with $\|\mathbf a(P,\cdot)\|_{C^j}\le C_1D^j$, local control (7.2) with constant $A_*$ on cubes of side $X=K_d(UD)^B$, $L\ge L_0\ge X^{B_1}$):*
$$\Big\|\sum_{L\ge L_0}\sum_{P\in\mathcal S_L}a_PK_{P,\mathbf a(P,\cdot)}\Big\|_2^2\le C(A_*+C_1^2)\sum_{L\ge L_0}L^2\#\mathcal S_L .$$

Before trying to prove (L) one should note that row sums of absolute values are useless: on a light ray $P_n=(n\theta,L+n)$ all pairs are in contact and the row sums are $\asymp L^2\log N$. But on a light ray the scalar products themselves are small (Section 2), so this example does not refute (L).

---

## 2. An exact formula in $\mathbb R^3$

Let $\chi\in C_c^\infty(\mathbb R^3\setminus0)$ be radial, $\chi\not\equiv0$; write $\chi(\rho)$ for its value on $|\xi|=\rho$. $F_P=\check\chi*\sigma_r(\cdot-y)$ for $P=(y,r)$. Put
$$S(x)=\int_0^\infty|\chi(\rho)|^2\rho^{-1}\sin(2\pi\rho x)\,d\rho .$$
$S$ is odd, bounded and smooth, $S(0)=0$, and $S(x)=O(|x|^{-k})$ for every $k$.

**Proposition 1.** For $P=(y,r)$, $P'=(y',r')$, $D=|y-y'|>0$,
$$\langle F_P,F_{P'}\rangle=\frac{2rr'}D\Big[S(r+r'-D)+S(D+r-r')+S(D-r+r')-S(r+r'+D)\Big].$$

*Proof.* In $\mathbb R^3$ the number $\langle e,\omega\rangle$ is uniformly distributed on $[-1,1]$ for $\omega\in S^2$ and a unit vector $e$, so $\int_{S^2}e^{-2\pi i\langle\eta,\omega\rangle}d\sigma(\omega)=\frac{2\sin(2\pi|\eta|)}{|\eta|}$ and $\hat\sigma_r(\xi)=\frac{2r\sin(2\pi r|\xi|)}{|\xi|}$. By Plancherel
$$\langle F_P,F_{P'}\rangle=\int|\chi|^2\hat\sigma_r\hat\sigma_{r'}e^{-2\pi i\langle y-y',\xi\rangle}d\xi=\frac{8rr'}D\int_0^\infty|\chi(\rho)|^2\rho^{-1}\sin(2\pi r\rho)\sin(2\pi r'\rho)\sin(2\pi D\rho)\,d\rho,$$
and $4\sin a\sin b\sin c=\sin(a+b-c)+\sin(a-b+c)+\sin(-a+b+c)-\sin(a+b+c)$. $\square$

The first three arguments are the gaps in the triangle inequalities for $(r,r',D)$. So the scalar product is large only near tangency (one gap $O(1)$), and it is *zero to leading order at exact tangency* ($S(0)=0$). On a light ray, $D=|r-r'|$: all terms are $O(L^2|n-m|^{-k})$. So the light ray causes no loss, and exactly tangent pairs (as in the families of a Dupin cyclide) contribute nothing to leading order. A loss needs contacts with a *consistent non-zero gap*. (For the half-wave packets of `constructor_A.md` the scalar product near a contact is $\frac{rr'}D(S(t)-i\,\mathrm{sgn}(r-r')A(t))$, $t$ the small gap, $A(t)=\int|\chi|^2\rho^{-1}\cos(2\pi\rho t)d\rho$. The antisymmetric part is a Hilbert matrix on a light ray, bounded on $\ell^2$, and drops out of $\|\sum F_P\|_2^2$ when all coefficients are 1; the symmetric part is half of that in Proposition 1. So Proposition 2 holds for these packets too.)

---

## 3. The L² form (L) is false

**Proposition 2.** There are $c>0$ and $C$, depending only on $\chi$, such that for all $N\ge2$ and $L\ge2N$ there is a set $\mathcal S=\{P_1,\dots,P_N\}\subset\mathbb R^3\times[L,2L)$ with
(i) $|P_n-P_m|\ge\sqrt2|n-m|$; so $\mathcal S$ is separated and a ball of radius $H\ge1$ contains at most $4H$ points of $\mathcal S$;
(ii) $\big\|\sum_{n\le N}F_{P_n}\big\|_2^2\ge(c\log N-C)\,L^2N$, while $\sum_n\|F_{P_n}\|_2^2\le CL^2N$.

*Proof.* Let $\theta\in S^2$, let $\xi_1,\xi_2,\dots$ be independent and uniformly distributed on the unit circle of $\theta^\perp$, $W(n)=\xi_1+\dots+\xi_n$, and $P_n=(n\theta+W(n),\,L+n)$. (i) holds since both $|\langle y_n-y_m,\theta\rangle|$ and $|r_n-r_m|$ equal $|n-m|$.
Let $n>m$, $V=n-m$, $w=W(n)-W(m)$, so $|w|\le V$, $D=(V^2+|w|^2)^{1/2}\in[V,\sqrt2V]$, $r_n-r_m=V$. The gaps are $D+V\ge2V$, $r_n+r_m\pm D\ge2L-\sqrt2N\ge L$, and
$$t=D-V=\frac{|w|^2}{D+V}\ge0 .$$
By Proposition 1, $\langle F_{P_n},F_{P_m}\rangle=\frac{2r_nr_m}V\big(\frac VDS(t)+O(V^{-2})\big)$ (note $V\le L$).
The steps have covariance $\frac12I$ in $\theta^\perp\cong\mathbb R^2$. By the central limit theorem $|w|^2/V$ converges in law to an exponential variable with mean 1; hence $D/V\to1$ and $t\to T$ in law, $T$ exponential with mean $\frac12$. As $E\,e^{2\pi i\rho T}=(1-\pi i\rho)^{-1}$ and $S$ is bounded and continuous,
$$E\Big[\frac VDS(t)\Big]\longrightarrow E\,S(T)=\int_0^\infty\frac{|\chi(\rho)|^2}\rho\,\frac{\pi\rho}{1+\pi^2\rho^2}\,d\rho=\pi\int_0^\infty\frac{|\chi(\rho)|^2}{1+\pi^2\rho^2}\,d\rho=:4c_1>0\qquad(V\to\infty).$$
So there is $V_0$ with $E\langle F_{P_n},F_{P_m}\rangle\ge c_1L^2/V$ for $V\ge V_0$; for $V<V_0$ it is $\ge-CL^2/V$. Summing over the ordered pairs,
$$E\Big\|\sum_nF_{P_n}\Big\|_2^2\ge c_1L^2\sum_{|n-m|\ge V_0}\frac1{|n-m|}-CL^2N\ge(c\log N-C)L^2N .$$
Some realization is at least as large as the expectation. $\|F_P\|_2^2\le Cr^2$ gives the last assertion. $\square$

**Corollary 3.** (L) is false. *Proof.* Take $u=2$, $U=4$, $D=C_1=1$, amplitudes $\equiv1$, $a_P=1$; then $X$ and $L_0$ are absolute constants (for fixed $B$, $B_1$), and (7.1) holds by (i). Local control (7.2) holds with $A_*\le C(1+\log X)$: in the flat model the scalar product of two terms is $\int_{S^2}\psi(\Delta r+\langle\Delta y,\omega\rangle)d\sigma(\omega)=\frac{2\pi}{|\Delta y|}\int_{\Delta r-|\Delta y|}^{\Delta r+|\Delta y|}\psi$ with a Schwartz function $\psi$ of integral 0, hence $O\big((1+|\Delta y|)^{-1}(1+||\Delta r|-|\Delta y||)^{-2}\big)$ for $|\Delta y|\ge1$ and $O((1+|\Delta r|)^{-2})$ for $|\Delta y|<1$. So it is $O(V^{-1})$ for a pair at distance $\asymp V$, there are at most $8V$ such partners, and row sums over a cube of side $X$ are $O(1+\log X)$. By Lemma 6.1(a) of [B], $\|K_{P,1}-F_P\|_2\le C$, so $\|\sum_nK_{P_n,1}\|_2\ge L((c\log N-C)N)^{1/2}-CN$. With $L\ge N$ and $N\to\infty$ this contradicts (L), whose right side is $\le C'L^2N$ with $C'$ independent of $N$, $L$. $\square$

The same argument refutes Lemma 8.2 of the manuscript if its product hypothesis is dropped. The loss $\log N$ can be as large as $\log L$; it is not bounded by any function of $u$, $U$, $D$, $X$.

**Why the product hypothesis excludes this.** The centres $n\theta+W(n)$ and radii $L+n$ form the "diagonal" of the product $\{n\theta+W(n)\}\times\{L+n\}$, which has $N^2$ points in a ball of radius $CN$, so density $\asymp N$, not 2.

**Numerics** (exact formula of Proposition 1; $\chi(\rho)=e^{-((\rho-0.5)/0.1)^2}$; $L=10^6$; the formula was checked against direct quadrature, error $<10^{-8}$). $Q=\|\sum F_{P_n}\|_2^2/\sum\|F_{P_n}\|_2^2$; $\lambda_{\max}$ = largest eigenvalue of the normalized Gram matrix.

| $N$ | 125 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---|---|---|---|---|---|
| light ray: $Q$, $\lambda_{\max}$ | 0.97, 1.01 | 0.97, 1.01 | 0.97, 1.01 | 0.97, 1.01 | 0.97, 1.01 | 0.97 |
| tilted line (slope 0.3): $Q$, $\lambda_{\max}$ | 1.48, 1.50 | 1.49, 1.50 | 1.49, 1.50 | 1.49, 1.50 | 1.49, 1.50 | 1.50 |
| random walk (mean of 3 samples): $Q$ | 1.96 | 2.05 | 2.16 | 2.23 | 2.33 | 2.43 |
| random walk: $\lambda_{\max}$ | 1.99 | 2.10 | 2.20 | 2.30 | 2.42 | – |

Predicted increase of $Q$ per doubling of $N$: $0.146\ln2=0.101$ (from $E\,S(T)$); observed increase of $\lambda_{\max}$: $0.10$–$0.12$.

---

## 4. A weak-type form is enough

**(W)** *Under the hypotheses of (L), for every $\delta>0$ and $\lambda>0$*
$$\Big|\Big\{x\in\mathbb R^3:\Big|\sum_{L\ge L_0}\sum_{P\in\mathcal S_L}a_PK_{P,\mathbf a(P,\cdot)}(x)\Big|>\lambda\Big\}\Big|\le C_\delta U^\delta(A_*+C_1^2)\lambda^{-2}\sum_{L\ge L_0}L^2\#\mathcal S_L .$$

**Lemma 4.** If (W) holds, then for $d=3$: $\mathrm{Sph}(p,3)$ for $1\le p<\frac43$ (N160), the weak-type endpoint N159(b) for $1<p<\frac43$, and N219 for $q>4$. Under (LS)$_3$, (RS)$_3$ in addition: $1\le p<\frac32$, $1<p<\frac32$, $q>3$.

*Proof.* In [B] the product hypothesis enters only through Proposition 7.2, and Proposition 7.2 is used only in step (e) of the proof of Proposition 8.1. There only the consequence $|\{|G_i|\ge\frac\lambda{4k}\}|\le CU^{2\delta'}\lambda^{-p_\sharp}M$ of the L² bound is used. By (W) with $A_*=CU^{\delta'}E$ and (8.4), $|\{|G_i|\ge\frac\lambda{4k}\}|\le C_\delta U^{\delta'}(U^{\delta'}E+C)\frac{16k^2}{\lambda^2}M\le CU^{2\delta'}E\lambda^{-2}M=CU^{2\delta'}\lambda^{-p_\sharp}M$, as $E\ge1$. So Proposition 8.1, Theorem 8.2, Corollary 8.3 and Proposition 9.1 hold for $d=3$ without the product hypothesis. The local estimates are Propositions 4.1 ($q_1=4$ for $d=3$) and 4.2 ($q_c=3$). The rest is dimension independent: Section 11 (N160; N159(b) by [HNS II, Corollary 1.3], valid for $d\ge2$) and Section 12 (N219: general $h$ enters only through Proposition 9.1(a)). $\square$

**The example of Section 3 satisfies (W).** Level sets of $G=\sum_nF_{P_n}$ were sampled in physical space from the exact formula $F_P(x)=\frac{2r}{|x-y|}\big[\phi_c(|x-y|-r)-\phi_c(|x-y|+r)\big]$, $\phi_c(s)=\int\chi(\rho)\cos(2\pi\rho s)d\rho$ (importance sampling near the common tangent plane, $3\cdot10^4$ points per sample; statistical error of the $L^2$ column about $0.04$; the values agree with the Gram matrix of Proposition 1, and for the light ray the same code gives $0.95\pm0.03$ against $0.97$).

| $N$ | $\|G\|_2^2/\sum\|F_{P_n}\|_2^2$ | $\|G\|_p^p/\sum\|F_{P_n}\|_p^p$, $p=\frac43$ / $\frac32$ | $\lambda^2|\{|G|>\lambda\}|/\sum\|F_{P_n}\|_2^2$ for $\lambda=2,8,32,128$ |
|---|---|---|---|
| 300 | 2.11, 2.01 | 0.59, 0.58 / 0.76, 0.75 | 0.10, 0.11, 0.13, – |
| 1200 | 2.33, 2.24 | 0.57, 0.57 / 0.73, 0.73 | 0.11, 0.09, 0.10, 0.13 |
| 4800 (one sample) | 2.47 | 0.56 / 0.73 | 0.10, 0.08, 0.07, 0.11; also 0.13 at $\lambda=512$ |

Each dyadic level contributes the same amount to $\|G\|_2^2$; this is the logarithm. At the same time $\|G\|_p$, $p<2$, stays bounded, so the example does not contradict $\mathrm{Sph}(p,3)$. *Reason:* pairs at distance $V$ are nearly tangent on a disc of angular radius $\asymp V^{-1/2}$ around the common contact direction; there about $V$ spheres overlap coherently, $|G|\asymp V$ on a set of measure $\asymp L^2N/V^2$.

**(M), the smallest open case.** *Let $p<\frac43$ (or $p<\frac32$). For separated $\mathcal S\subset\mathbb R^3\times[L,2L)$ with at most $4H$ points in every ball of radius $H\in[1,L]$, $|a_P|\le1$ and $\lambda\ge1$: $|\{|\sum_{P\in\mathcal S}a_PF_P|>\lambda\}|\le C_p\lambda^{-p}L^2\#\mathcal S$, with $C_p$ independent of $L$ and $\mathcal S$.*
No masks and one scale. (M) for $p<p'$ follows from $\mathrm{Sph}(p',3)$ (test $h=\sum_Pa_P\eta_0(y-y_P)\eta_1(r-r_P)$ with small bumps, $\eta_1$ even: up to relative errors $O(L^{-1})$ this gives packets with another radial cutoff $\chi$, rapidly decreasing and vanishing to high order at 0, for which Propositions 1, 2 also hold; then use Chebyshev's inequality), so it is necessary. By Proposition 1 and Schur's test, $\|\sum a_PF_P\|_2^2\le C\log L\cdot L^2\#\mathcal S$; so (M) is trivial for $\lambda\ge(C\log L)^{1/(2-p)}$. **Only the levels $1\le\lambda\le(C\log L)^{1/(2-p)}$ are open.**

---

## 5. Why (W) may be true, and what a proof must handle [heuristic, not verified]

**Lemma 5 (alignment).** Let $P_0,P_1,P_2\in\mathbb R^3\times\mathbb R$ have mutual distances in $[V,CV]$, and let $||y_i-y_j|-|r_i-r_j||\le1$ for all pairs. Then the lines spanned by $y_1-y_0$ and $y_2-y_0$ make an angle $\le C'V^{-1/2}$.
*Proof.* Let $\langle(v,s),(v',s')\rangle_M=\langle v,v'\rangle-ss'$. Then $\langle P_i-P_j,P_i-P_j\rangle_M=(|y_i-y_j|-|r_i-r_j|)(|y_i-y_j|+|r_i-r_j|)=O(V)$, so $2\langle P_1-P_0,P_2-P_0\rangle_M=O(V)$ by polarization. With $v_i=y_i-y_0$, $|v_i|=|r_i-r_0|+O(1)\asymp V$: $\langle v_1,v_2\rangle=\pm|v_1||v_2|+O(V)$, i.e. $1\mp\cos\angle(v_1,v_2)=O(V^{-1})$. $\square$

*Accounting.* Let $P$ and $P'$ be at distance $\asymp V$, in contact with gap $t=O(1)$. Then the two shells are within distance $O(1)$ of each other only on a disc of angular radius $CV^{-1/2}$ on the sphere of $P$, near the direction $\pm\frac{y'-y}{|y'-y|}$. (In Section 3 these discs carry the whole logarithm.) Let $m_V(P)$ be the least number of discs of radius $V^{-1/2}$ in $S^2$ that cover the directions $\frac{y'-y}{|y'-y|}$ of all $P'\in\mathcal S$ with $|P-P'|\asymp V$ in contact with $P$. The union of the corresponding discs on the sphere of $P$, over all $V\ge V_0$, has measure $\le CL^2\sum_{V\ge V_0}m_V(P)V^{-1}$. If $m_V(P)\le Cu^CV^{1-c}$, the union over all $P$ has measure $\le Cu^CV_0^{-c}\sum_PL^2$. This is an admissible exceptional set if $V_0$ is a large power of $\lambda$, while the pairs at distance $\le V_0$ lose only $\log V_0\le C_\delta\lambda^\delta$ in L². So one would need

**(Inc)** *There is $c>0$ such that, for sets of density $\le u$ and every $V\ge1$, $\sum_{P\in\mathcal S}m_V(P)\le Cu^CV^{1-c}\#\mathcal S$.*

The trivial bound is $m_V(P)\le CuV$ (number of points). (Inc) asks for a power gain *on average*. For a single $P$ there is no gain: $V$ points on the light cone of $P$ at distance $\asymp V$, with mutual distances $\ge V^{1/2}$, have density $\le C$ and $m_V(P)\asymp V$. Examples where the gain holds: light rays and their perturbations ($m_V=O(1)$; this includes the example of Section 3), stars of $\le u$ light rays through a point ($m_V\le u$), families of mutually tangent spheres (the contact directions vary slowly along the family). By Lemma 5, points in contact with $P$ in different directions are not in contact with each other. So a set with $m_V(P)\asymp V$ for many $P$ must contain many triples of pairwise non-null pairs. I do not see why this would be impossible. For products, the incidence bounds of Appendix A of [B] (exponent $\frac{53}{60}$) play the role of (Inc).
A second difficulty: removing discs of radius $V^{-1/2}$ from a sphere destroys the cancellation in transversal intersections with spheres at distance $\le V^{1/2}$. The cut must be smooth at scale 1 across the shell and at scale $LV^{-1/2}$ along it, and the scalar products of the cut spheres must be re-estimated. I have no proof of (Inc), and no proof that (Inc) implies (W).

---

## 6. What was not done

* No proof and no counterexample for (W), (M), (Inc).
* The interaction of different scales was not studied separately; Proposition 2 already refutes (L) with one scale.
* No literature search was made for (M) or (Inc); incidence problems for light cones and tangent spheres have a large literature.

**Finished** 00:54 PT, Tuesday 22 December 2026.
