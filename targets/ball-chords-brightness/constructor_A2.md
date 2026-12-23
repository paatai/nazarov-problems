Curated by Paata Ivanisvili

# Supplement to constructor_A.md: Theorem 2 in higher dimension, and proofs without a computer

Problem id: N110 and [RYZ12, Question 13]. Constructor A, 22 December 2026, 07:12–08:08 PT. `constructor_A.md` (version 2) is not changed. This file (i) extends Theorem 2 from $\mathbb R^3$ to $\mathbb R^d$ and (ii) replaces
the last step of the proofs of Theorems 1 and 2 (interval arithmetic, Table 1, Lemmas 7(b), 8) by a proof by hand. The new idea is one line: $h_K\ge\min\rho_K$ at the normal of every point.

## 1. Claims

> **Theorem 2′.** Let $d\ge3$, and let $K\subset\mathbb R^d$ be a convex body with $o\in\operatorname{int}K$. Suppose that all sections of $K$ by hyperplanes through $o$ have the same $(d-1)$-volume $V$, and that all orthogonal projections of $K$ on hyperplanes have the same $(d-1)$-volume. If $d\ge7$, suppose in addition that $K$ contains a ball with centre $o$ whose central hyperplane sections have at least the $(d-1)$-volume $\frac2dV$. Then $K$ is a ball with centre $o$.

So for $3\le d\le6$ there is no extra hypothesis. For $d=3$ this is Theorem 2 of `constructor_A.md`; for $k=d-1$ it contains Theorem 4 there (with $\frac2d$ instead of $\frac{4d}{(d+1)^2}$).

> **Theorem 1** (unchanged). $K\subset\mathbb R^3$, all chords through $o\in\operatorname{int}K$ of equal length, all projections of equal area $\Rightarrow$ $K$ is a ball centred at $o$. *New: a proof without a computer (Section 6).*

## 2. Notation and facts for $p=n$

(The lemmas of this file are numbered anew; "Lemma … of `constructor_A.md`" refers to the audited file.)

$n=d-1\ge2$, $S=S^n$, $\omega=\sigma(S^n)$, $\omega_n$ = volume of the unit ball of $\mathbb R^n$, $L=-K$. After a dilatation $\rho_K^n+\rho_L^n=2$ (H1) and $s_K+s_L=2\varrho$ a.e. (H2); every projection of $K$ has the volume $\varrho\,\omega_n$. From `constructor_A.md`, Lemmas 1, 2 and Section 7.4: $\rho_K\in C^{1,1}$, and with
$a=\rho_K(\theta)^n$, $b=2-a=\rho_L(\theta)^n$, $\kappa=\frac ab$, $v=\nabla\log\rho_K$, $x=|v|^2$, $B=I+v\otimes v-\nabla^2\log\rho_K$, for almost every $\theta$
$$h_K(N)=\frac{\rho_K}{\sqrt{1+x}},\quad s_K(N)=\frac{\rho_K^n(1+x)^{(n+2)/2}}{\det B},\quad\tilde v=-\kappa v,\quad\tfrac12aB+\tfrac12b\tilde B=I+(1+n)\kappa\,v\otimes v,\quad\omega\varrho=\int_S\rho_K^n\sqrt{1+x}\,d\sigma.\tag{2.1}$$
Suppose $\rho_K\not\equiv1$. $\Omega=\{\rho_K<1\}$ (so $|\Omega|\le\frac\omega2$), $F=-\log\rho_K$, $U=\{h_K<1\}$, $Q=\operatorname{ess\,sup}_Us_K/h_K^n$, $q=Q^{-1/n}$, $\eta=1-q$, $d_*=\min\rho_K=\min h_K$, $D=d_*^{\,n}$. In $\Omega$ we have $\det B\ge(1+x)^{n+1}/Q$, so $\operatorname{tr}B\ge nq(1+x)^{(n+1)/n}$ and
$$-\Delta F=n+x-\operatorname{tr}B\le\ n\eta\ \text{ if }(n+1)q\ge1,\qquad-\Delta F\le n-1+\frac Q{(n+1)^{n+1}}\ \text{ always}\tag{2.2}$$
(maximum over $x\ge0$, resp. $x\ge-1$). $Q>1$ by the maximum principle.

Let $c_n=n\int_0^{\pi/2}\frac{\int_0^t\sin^{n-1}}{\sin^{n-1}t}dt$. Then $c_2=2\log2$, $c_3=\frac32$, $c_4=\frac23(1+2\log2)=1.5908\ldots$, $c_5=\frac53$; and $c_n\le\frac n3$ for $n\ge5$, $c_n\le\frac{2\log2}3(n+1)$ for all $n\ge2$ (the integrand $\int_0^t(\sin s/\sin t)^{n-1}ds$ decreases in $n$, so $c_n/n$ decreases: $c_n\le\frac n5c_5$ for $n\ge5$; $n=2,3,4$ directly).

**Lemma 1 (lower bound for $D$).** If $-\Delta F\le nc$ in $\Omega$ with a constant $c>0$, then $\max F\le c\,c_n$, so $D\ge e^{-nc_nc}$. In particular
$$D\ge e^{-nc_n\eta}\ \text{ if }(n+1)q\ge1;\qquad D\ge\exp\Big(-c_n\big(n-1+\tfrac Q{(n+1)^{n+1}}\big)\Big)\ \text{ always}.$$
*Proof.* For $0\le\tau<\max F$ let $\vartheta(\tau)\in(0,\frac\pi2]$ be the radius of the cap of measure $|\{F>\tau\}|$, $V(\vartheta)=\omega'\int_0^\vartheta\sin^{n-1}$, $\omega'=\mathcal H^{n-1}(S^{n-1})$. As in Lemma 4 of `constructor_A.md`, coarea formula, Cauchy–Schwarz and the isoperimetric inequality on $S^n$ give, for a.e. $\tau$, $-\frac d{d\tau}V(\vartheta(\tau))\ge V'(\vartheta)^2/(nc\,V(\vartheta))$.
So the monotone function $\tau\mapsto\int_0^{\vartheta(\tau)}\frac V{V'}$ has a derivative $\le-\frac1{nc}$ a.e., and $\frac{\max F}{nc}\le\int_0^{\pi/2}\frac V{V'}=\frac{c_n}n$. $\square$

**Lemma 2 (upper bound for $\varrho$).** If $(n+1)q\ge1$, then $2\varrho-2\le\eta\log(2-e^{-n\eta})\le\dfrac{n\eta^2}{1+n\eta}$.

*Proof.* We collect the values of the integrand in (2.1) at $\theta\in\Omega$ and $-\theta$ and use $\sqrt{1+x}\le1+\frac x2$, $a+b\kappa^2=2\kappa$: $2\varrho-2\le\frac1\omega\int_\Omega(ax+b\kappa^2x)=\frac2\omega\int_\Omega\kappa|\nabla F|^2$, $\kappa=\frac1{2e^{nF}-1}$. With $\Psi(\tau)=\int_0^\tau\frac{ds}{2e^{ns}-1}=\frac1n\log(2-e^{-n\tau})$ this is
$\frac2\omega\int_\Omega\Psi(F)(-\Delta F)\le\frac{2n\eta}\omega\int_\Omega\Psi(F)$. The function equal to $F$ on $\Omega$, to $-F(-\cdot)$ on $-\Omega$ and to $0$ elsewhere is odd and Lipschitz, so $n\int_\Omega F^2\le\int_\Omega|\nabla F|^2=\int_\Omega F(-\Delta F)\le n\eta\int_\Omega F$, and by Cauchy–Schwarz $\int_\Omega F\le|\Omega|\eta\le\frac\omega2\eta$.
$\Psi$ is concave, increasing, $\Psi(0)=0$: by Jensen $\int_\Omega\Psi(F)\le|\Omega|\Psi(\eta)\le\frac\omega2\Psi(\eta)$. This is the first inequality. For the second: $\log(2-e^{-y})\le\frac y{1+y}$ for $y\ge0$, because at $0$ both sides vanish and $\frac1{2e^y-1}\le\frac1{(1+y)^2}$. $\square$

## 3. The reduction lemma

For $\alpha\in(0,1)$ put $g(\alpha)=Q\alpha+\frac{(2-\alpha)^{n+1}}{(2-q\alpha)^n}$, $k=\frac\alpha{2-\alpha}\in(0,1)$. For $k\in(0,1)$ let
$$s=\frac{\eta(1+k)}{1-\eta},\qquad M=\sum_{j=1}^n(1+s)^j,\qquad\beta=\frac{2(n+1)}n,\qquad P_k(\kappa)=(M-n)k\,\frac{1+\kappa}\kappa+M\kappa(1+\kappa)+\beta k\kappa .$$

**Lemma 3.** *Suppose that $k_1\in(0,1)$, $k_1\le\frac D{2-D}$, and*
$$P_{k_1}(\kappa)\ge\beta\qquad\text{for all }\kappa\in[k_1,1].\tag{C}$$
*Then $2\varrho\ \ge\ \inf_{D\le\alpha<1}g(\alpha)$, and therefore $2\varrho-2\ge D\,(Q-1-n\eta)$.*

*Proof.* Let $\varepsilon>0$. As in Lemma 6 of `constructor_A.md` there is $\theta\in\Omega$ such that all formulas hold at $\theta$, and with $n_1=\tilde N(\theta)\in U$, $\tilde t=1+\kappa^2x$, $A=2-b\,\tilde t^{-n/2}$, $W=1+\frac{n+1}n\kappa x-\frac12qa\big(1+\frac{n+1}nx\big)$ [there: $s_K(n_1)\ge(Q-\varepsilon)h_K(n_1)^n$, $h_K(n_1)^n\ge2-h_L(n_1)^n=A$, $\frac1n\operatorname{tr}(\frac12b\tilde B)\le W$]
$$2\varrho+\varepsilon\ \ge\ QA+\frac{b^{n+1}\,\tilde t^{(n+2)/2}}{(2W)^n}=:\Phi .$$
**New:** $h:=h_K(N(\theta))=\rho_K(\theta)/\sqrt{1+x}\ge d_*$. Put $\alpha=h^n=a(1+x)^{-n/2}\in[D,1)$, $k=\frac\alpha{2-\alpha}$; then $k\ge k_1$ and $\kappa\ge k$. We show $\Phi\ge g(\alpha)$.

Let $m=\frac1{1+\eta k}=\frac{2-\alpha}{2-q\alpha}$. The function $u^{n+1}/w^n$ is convex and homogeneous of degree 1 for $u,w>0$, so $u^{n+1}/w^n\ge(n+1)m^nu-nm^{n+1}w$. With $u=b\,\tilde t^{1-n/2}$, $w=2W\tilde t^{-n/2}$ this is a bound for the second term of $\Phi$:
$$\tilde t^{n/2}\Phi\ \ge\ 2Q\tilde t^{n/2}-Qb+(n+1)m^nb\,\tilde t-2nm^{n+1}W .$$
Multiply by $\frac{1+\kappa}2$ and use $b=\frac2{1+\kappa}$, $a=\frac{2\kappa}{1+\kappa}$, $(1+\kappa)W=1+\eta\kappa+\frac{n+1}n\kappa(\kappa+\eta)x$, $g(\alpha)=\frac2{1+k}(Qk+m^n)$. We have to show $Z\ge0$ for
$$Z=\frac{1+\kappa}{1+k}(Q-m^n)\,\tilde t^{n/2}-Q+(n+1)m^n\tilde t-nm^{n+1}\Big[1+\eta\kappa+\tfrac{n+1}n\kappa(\kappa+\eta)x\Big].$$
Let $\delta=\kappa-k\ge0$. Insert $\tilde t^{n/2}\ge1+\frac n2\kappa^2x$. The terms without $\delta$ and $x$ cancel, because $m(1+\eta k)=1$; and $m^n\kappa^2-m^{n+1}\kappa(\kappa+\eta)=-m^{n+1}\eta\kappa(1-k\kappa)$. So
$$Z\ \ge\ \frac{Q-m^n}{1+k}\Big[\delta+\tfrac n2(1+\kappa)\kappa^2x\Big]-m^{n+1}\eta\Big[n\delta+(n+1)\kappa(1-k\kappa)x\Big].$$
Since $\frac{1+\eta k}{1-\eta}=1+s$, we have $\frac{Q-m^n}{(1+k)m^{n+1}\eta}=\frac{(1+\eta k)((1+s)^n-1)}{(1+k)\eta}=(1+s)\frac{(1+s)^n-1}s=M\ge n$. Finally $1+x=(a/\alpha)^{2/n}$ and $\frac a\alpha=1+\frac\delta{k(1+\kappa)}$, so $x\le\frac2n\cdot\frac\delta{k(1+\kappa)}$, i.e. $\delta\ge\frac n2k(1+\kappa)x$. Therefore
$$\frac Z{m^{n+1}\eta}\ \ge\ (M-n)\delta+x\Big[\tfrac n2M(1+\kappa)\kappa^2-(n+1)\kappa(1-k\kappa)\Big]\ \ge\ \tfrac n2\kappa x\,\big[P_k(\kappa)-\beta\big]\ \ge\ 0;$$
for the last step note that $P_k(\kappa)$ is non-decreasing in $k$, so (C) gives $P_k(\kappa)\ge P_{k_1}(\kappa)\ge\beta$. This proves the first claim ($\varepsilon\to0$).

By Bernoulli's inequality $\frac{(2-\alpha)^{n+1}}{(2-q\alpha)^n}=(2-\alpha)(1+\eta k)^{-n}\ge(2-\alpha)(1-n\eta k)=2-\alpha-n\eta\alpha$. So $g(\alpha)-2\ge\alpha(Q-1-n\eta)$, and $Q\ge1+n\eta$. $\square$

## 4. When is (C) true?

By the inequality of the arithmetic and geometric means $P_k(\kappa)\ge2\sqrt{M(M-n)k}+(M-n)k$; so (C) holds if
$$M(M-n)k_1\ge(1+\tfrac1n)^2 .\tag{4.1}$$

**Lemma 4.** *Let $(n+1)q\ge1$ and $k_0=k_0(\eta)=\big(2e^{nc_n\eta}-1\big)^{-1}$; so $k_0\le\frac D{2-D}$ by Lemma 1. (C) holds for $k_1=k_0$ if $n\le5$, and for $k_1=\max(k_0,\frac1n)$ if $n\ge6$.*

*Proof.* **Case 1: $e^{nc_n\eta}\le2$.** Then $k:=k_0\ge\frac13$; it is enough to prove (C) for $k_1=k_0$ ($P$ is monotone in $k$). $e^{nc_n\eta}=1+\frac{1-k}{2k}$ and $\log(1+y)\ge y\log2$ on $[0,1]$ give $\eta\ge\frac{\log2}{nc_n}\cdot\frac{1-k}{2k}\ge\frac{3(1-k)}{4n(n+1)k}$. So
$M-n\ge\frac{n(n+1)}2s\ge\frac{n(n+1)}2\eta(1+k)\ge\frac wk$ with $w=\frac38(1-k^2)$. As $n\ge2$ and $\beta\le3$, (C) follows from
$$p(\kappa):=w\frac{1+\kappa}\kappa+\Big(2+\frac wk\Big)\kappa(1+\kappa)+3k\kappa\ \ge\ 3\qquad(\tfrac13\le k\le\kappa\le1).$$
For $\kappa\ge k$: $p'(\kappa)\ge-\frac w{k^2}+\big(2+\frac wk\big)(1+2k)+3k=2+7k+2w-\frac{w(1-k)}{k^2}>0$, because $\frac{w(1-k)}{k^2}\le2$ for $k\ge\frac13$. And
$8k\,(p(k)-3)=3(1-k^2)(1+k)^2+16k^2+40k^3-24k=(3k-1)(-k^3+11k^2+9k-3)\ge0$, since the last factor increases on $[\frac13,1]$ and is positive at $\frac13$.

**Case 2: $e^{nc_n\eta}>2$**, i.e. $\eta>\eta_n:=\frac{\log2}{nc_n}$, $k_0<\frac13$. Let $\sigma=\frac\eta{1-\eta}$, so $s=\sigma(1+k)$.

*$n\ge6$.* $k_1\ge\frac1n$, $M\ge n$, so $M(M-n)k_1\ge M-n\ge\frac{n(n+1)}2\eta_n(1+\frac1n)=\frac{(n+1)^2\log2}{2nc_n}\ge\frac{3\log2}2(1+\frac1n)^2$ as $c_n\le\frac n3$; and $\frac{3\log2}2>1$. So (4.1) holds.

*$n=3,4,5$.* Write $E=e^{nc_n\eta}$; $k=k_0$ satisfies $k=\frac{1+k}{2E}$. $M\ge n(1+s)^{(n+1)/2}\ge n(1-\eta)^{-(n+1)/2}\ge n\exp\big((n+1)(\frac\eta2+\frac{\eta^2}4)\big)$ and $M-n\ge\frac{n(n+1)}2\sigma(1+k)$. Hence
$$M(M-n)k\ \ge\ (1+k)^2\,Y_n(\eta),\qquad Y_n(\eta)=\frac{n^2(n+1)}4\,\sigma\,\exp\Big(\frac{n+1}2\eta+\frac{n+1}4\eta^2-nc_n\eta\Big).$$
$(\log Y_n)'=\frac1{\eta(1-\eta)}+\frac{n+1}2(1+\eta)-nc_n$, where $nc_n=\frac92$, $6.3634\ldots$, $\frac{25}3$. This is $>0$ on $(0,1)$: for $n=3,4$ because $\frac1{\eta(1-\eta)}\ge4$; for $n=5$ it is $\frac1{\eta(1-\eta)}+3\eta-\frac{16}3$, with the minimum $0.030\ldots$ (near $\eta=0.413$).
So $Y_n$ increases. $n=5$: $Y_5(\eta_5)=2.20\ldots>1.44$. $n=4$: $Y_4(\eta_4)=1.62\ldots>1.5625$. $n=3$ (we need $\frac{16}9$; $\eta_3=0.1540\ldots$): for $\eta_3\le\eta\le0.2$, $(1+k_0(0.2))^2\,Y_3(\eta_3)\ge1.575\cdot1.141>1.79$; for $0.2\le\eta\le0.27$, $(1+k_0(0.27))^2\,Y_3(0.2)\ge1.378\cdot1.42>1.95$; for $\eta\ge0.27$, $Y_3(0.27)>1.82$. So (4.1) holds.

*$n=2$.* $M=(1+s)(2+s)$, $M-2=s(3+s)$, $k=k_0=(2\cdot16^\eta-1)^{-1}$, $\eta>\frac14$, $\beta=3$. Let $Y(\eta)=M(M-2)k=s(1+s)(2+s)(3+s)k$. From $k'=-(\log16)k(1+k)$: $\frac{s'}s=\frac1{\eta(1-\eta)}-k\log16\ge4-\frac13\log16>3.07$. So $s$ increases, $s\ge s(\frac14)=\frac49$, and
$\frac{Y'}Y=\frac{s'}s\big(1+\frac s{1+s}+\frac s{2+s}+\frac s{3+s}\big)-(1+k)\log16\ge3.07\cdot1.61-\frac43\log16>0$. $Y(\frac14)=1.801\ldots$, $Y(0.35)=2.52\ldots$ If $\eta\ge0.35$, then (4.1) holds ($2.52>\frac94$). If $\frac14\le\eta\le0.35$, then $(M-2)k\ge\frac49\cdot\frac{31}9\cdot k_0(0.35)>0.357$ and $P_k\ge2\sqrt{1.80}+0.357>3$. $\square$

## 5. Proof of Theorem 2′

**(a) $(n+1)q\ge1$.** By Lemmas 3 and 4, $2\varrho-2\ge D(Q-1-n\eta)$; for $n\ge6$ the hypothesis is $D\ge\frac2{n+1}$, i.e. $\frac D{2-D}\ge\frac1n$. Compare with Lemma 2.

*$n\ge6$:* $Q-1-n\eta>\frac{n(n+1)}2\eta^2$, so $2\varrho-2>n\eta^2$, a contradiction. (Here $(n+1)q\ge1$ is automatic: $\varrho\le2$ because $K\subset2^{1/n}B$, so $Q\le\frac{2\varrho}D\le2(n+1)<(n+1)^n$.)

*$n\le5$:* $D\ge e^{-nc_n\eta}$, and we get a contradiction from
$$(1+n\eta)\big((1-\eta)^{-n}-1-n\eta\big)\ >\ n\eta^2\,e^{nc_n\eta}\qquad(0<\eta<1).\tag{5.1}$$
Compare the coefficients of $\eta^j$, $j\ge2$. Left: $\binom{n+1}2$ for $j=2$, $\binom{n+j-1}j+n\binom{n+j-2}{j-1}$ for $j\ge3$. Right: $n(nc_n)^{j-2}/(j-2)!$.

| $n$ | left, $j=2,3,\ldots$ | right (rounded up) |
|---|---|---|
| 2 | 3, 10, 13, 16, 19, … ($3j+1$) | 2, 5.6, 7.7, 7.2, 5, then decreasing |
| 3 | 6, 28, 45, 66, 91, 120, … | 3, 13.5, 30.4, 45.6, 51.3, 46.2, then decreasing |
| 4 | 10, 60, 115, 196, 308, 456, 645, … | 4, 25.5, 81, 171.8, 273.4, 348, 369, then decreasing |
| 5 | 15, 110, 245, 476, 840, 1380, 2145, 3190, 4576, … | 5, 41.7, 173.7, 482.3, 1004.7, 1674.5, 2325.7, 2768.7, 2884.1, then decreasing |

The left coefficients increase. So for $n\le4$ the difference is a power series with positive coefficients. For $n=5$ only the coefficients for $j=5,6,7,8$ are negative, and the difference divided by $\eta^2$ is at least
$$10+68.3\,\eta+71.3\,\eta^2+421\,\eta^7+1691\,\eta^8-R,\qquad R=6.3\,\eta^3+164.7\,\eta^4+294.5\,\eta^5+180.7\,\eta^6 .$$
For $\eta\le0.6$: $R\le R(0.6)\,\frac\eta{0.6}<91\,\eta$, and $10+71.3\eta^2>22.7\,\eta$ (discriminant $<0$). For $0.6\le\eta<1$: $\frac R{\eta^2}$ and $71.3+421\eta^5+1691\eta^6$ are $<151$ and $>182$ at $\eta=0.6$, and the derivative of the second is larger than that of the first (at $0.6$: $>1060$ against $<680$; the quotient of the derivatives increases, because they are polynomials with exponents $\ge4$ and $\le3$). This proves (5.1).

**(b) $(n+1)q<1$, i.e. $Q>(n+1)^n$; then $n\le5$.** Here $M\ge(1+s)^n\ge(1-\eta)^{-n}=Q$. Let $\delta_2=0.62$, $\delta_3=\delta_4=\delta_5=2$. We show below that
$$D\,(Q-1-n)>\delta_n.\tag{5.2}$$
Then with $k_1=\frac D{2-D}\ge\frac D2$: $M(M-n)k_1\ge\frac Q2D(Q-n)>\frac{(n+1)^n}2\delta_n>(1+\frac1n)^2$, so (4.1) and Lemma 3 give $2\varrho-2\ge D(Q-1-n\eta)>\delta_n$. But $2\varrho\le4$, and $2\varrho<2.62$ for $n=2$ (Lemma 7(a) of `constructor_A.md`): a contradiction.

*Proof of (5.2).* By Lemma 1, $D(Q-1-n)\ge f_n(Q):=(Q-1-n)\exp\big(-c_n(n-1+\frac Q{(n+1)^{n+1}})\big)$, a function that increases up to some point and then decreases. For larger $Q$ we use

*A fixed lower bound: $d_*>\frac15$ for $n=2,3,4$, and $d_*>\frac16$ for $n=5$.* Let $\rho_K(-e)=d_*$. The ball $d_*B$ touches $\partial K$ at $-d_*e$, so $K\subset\{\langle y,e\rangle\ge-d_*\}$. If $\langle\theta,e\rangle=\frac25$, then $\rho_K(-\theta)\le\frac52d_*$, so $\rho_K(\theta)^n\ge2-(\frac52d_*)^n$: the projection of $K$ on $e^\perp$ contains the ball of radius $\sqrt{0.84}\,(2-(\frac52d_*)^n)^{1/n}$.
For $u\perp e$ the projection on $u^\perp$ lies in $\{|y|\le(2-D)^{1/n},\ \langle y,e\rangle\ge-d_*\}$. Hence
$$0.84^{n/2}\big(2-(\tfrac52d_*)^n\big)\le\varrho\le1+\frac{\omega_{n-1}}{\omega_n}2^{(n-1)/n}d_* .$$
For $n=2,3,4$, $d_*=\frac15$ the left side is $1.47$, $1.44\ldots$, $1.367\ldots$ and the right side $1.180\ldots$, $1.238\ldots$, $1.285\ldots$; for $n=5$, $d_*=\frac16$: $1.2852\ldots$ and $1.2720\ldots$. The left side decreases and the right side increases in $d_*$.

| $n$ | range of $Q$ | values of $f_n$ at the ends | for larger $Q$ |
|---|---|---|---|
| 2 | $9\le Q\le60$ | $0.94$, $0.65$ | $D(Q-3)\ge\frac{57}{25}$ |
| 3 | $64\le Q\le380$ | $2.05$, $2.01$ | $D(Q-4)\ge\frac{376}{125}$ |
| 4 | $625\le Q\le6000$ | $3.81$, $2.39$ | $D(Q-5)\ge\frac{5995}{625}$ |
| 5 | $7776\le Q\le10^5$ | $7.49$, $3.57$ | $D(Q-6)\ge\frac{99994}{7776}$ |

This proves (5.2). So $\rho_K\equiv1$. $\square$

*Remark (not claimed).* Numerically the two bounds of the method still contradict each other for $d=7$ if Lemma 2 is replaced by the bound from level sets, but not for $d=8$.

## 6. Theorem 1: the last step by hand

Notation of `constructor_A.md` with $p=1$, $n=2$: $a=\rho_K(\theta)$, $b=2-a$, $\kappa=\frac ab$, $\tilde t=1+\kappa^2x$, $A=2-b\,\tilde t^{-1/2}\in(0,1)$, $W=1+\kappa x-\frac12qa(1+\frac32x)$, $2r^2\ge QA^2+\frac{b^4\tilde t^2}{4W^2}$ (up to $\varepsilon$), $2r^2\le2+2D_1(\eta)$, $\min\rho_K\ge4^{-\eta}$, where $\eta=1-q$ for $Q\le9$ and $\eta=\frac12+\frac Q{54}$ for $Q\ge9$.

**Step 1: $1<Q\le4.9$** ($\eta\le0.549$). *Claim: $W\le\tilde t^2(1-\frac12qA)$.* The right side is $\eta\,\tilde t^2+\frac12qb\,\tilde t^{3/2}\ge\eta(1+2\kappa^2x)+\frac12qb(1+\frac32\kappa^2x)$. Subtract $W$ and use $a+b=2$, $b\kappa^2+a=2\kappa$: the difference is at least $\frac12\kappa x\,(4\eta\kappa+1-3\eta)$. This is $\ge0$ if $\eta\le\frac13$. If $\frac13<\eta\le0.549$, we use
$\kappa\ge\frac{4^{-\eta}}{2-4^{-\eta}}=\frac1{2\cdot4^\eta-1}\ge\frac1{2\cdot4^{0.549}-1}>0.304$ and $\frac{3\eta-1}{4\eta}\le0.296$.

As $b^4\tilde t^2=(2-A)^4\tilde t^4$, the claim gives $2r^2\ge QA^2+\frac{(2-A)^4}{(2-qA)^2}=\frac4{(1+z)^2}\big[Qz^2+(1+\eta z)^{-2}\big]$, $z=\frac A{2-A}\in(0,1)$. The function $\big((1+y)^{-2}-1+2y\big)y^{-2}=\frac{3+2y}{(1+y)^2}$ decreases, so $(1+\eta z)^{-2}\ge1-2\eta z+(P-Q)z^2$ with $P-Q=(1+\eta)^{-2}-1+2\eta$.
The minimum of $\frac{1-2\eta z+Pz^2}{(1+z)^2}$ over $z>0$ is at least $\frac{P-\eta^2}{P+1+2\eta}$ (Cauchy–Schwarz for the quadratic form with the matrix $\begin{pmatrix}1&-\eta\\-\eta&P\end{pmatrix}$). With $(1-\eta)^{-2}+(1+\eta)^{-2}=\frac{2(1+\eta^2)}{(1-\eta^2)^2}$ we get
$$2r^2-2\ \ge\ \frac{2(P-1-2\eta-2\eta^2)}{P+1+2\eta}=\frac{2\eta^2(2-\eta^2)(1+\eta^2)}{1+\eta^2+2\eta(1-\eta^2)^2}.\tag{6.1}$$
*Upper bound.* With $\phi(u)=\frac{1-e^{-u}}u=\int_0^1e^{-u\tau}d\tau$: $\frac{D_1(\eta)}{\eta^2}=\int_1^2\big[4s^2\phi(2\eta s)^2+2s\,\phi(4\eta s)\big]dt$, $s=\log t$. $\phi$ is positive, decreasing and convex, and so is $\phi^2$. So $D_1(\eta)/\eta^2$ is convex, and on $(0,\frac23]$ it lies below its chord; the values at $0$ and $\frac23$ are $4L_2+2L_1=1.5258\ldots$ and $0.83147\ldots$:
$$D_1(\eta)\le\eta^2(1.526-1.041\,\eta)\qquad(0<\eta\le\tfrac23).\tag{6.2}$$
(6.1) and (6.2) contradict $2r^2-2\le2D_1(\eta)$, because for $0\le\eta\le0.55$
$$(2-\eta^2)(1+\eta^2)-(1.526-1.041\eta)(1+2\eta+\eta^2-4\eta^3+2\eta^5)\ \ge\ 0.474-2.011\eta+1.556\eta^2+3.38\eta^3\ >\ 0 .$$
(The left side is $0.474-2.011\eta+1.556\eta^2+7.145\eta^3-5.164\eta^4-3.052\eta^5+2.082\eta^6$; the cubic has its minimum on $[0,\infty)$ near $0.3176$, with the value $0.100\ldots$)

**Step 2: $Q\ge4.9$.** *A fixed lower bound: $d:=\min\rho_K>d_0:=0.2189$.* As in Section 5(b): if $\langle\theta,e\rangle=\cos\vartheta$, then $\rho_K(\theta)\ge2-\frac d{\cos\vartheta}$. With $\cos\vartheta=(\frac d2)^{1/3}$ the projection on $e^\perp$ contains the disc of radius $2(1-(\frac d2)^{2/3})^{3/2}$, so $4(1-(\frac d2)^{2/3})^3\le r^2\le\frac12U(d)$, $U(d)=(2-d)^2+\frac4\pi d(2-d)$ (Lemma 7(a) of `constructor_A.md`).
The difference of the outer terms decreases on $(0,d_0]$ and is $0.0002\ldots>0$ at $d_0$.

So $a\ge a_Q:=\max(4^{-\eta},d_0)$; $a_Q=d_0$ for $Q\ge Q_s=32.17\ldots$ By (5.4) of `constructor_A.md`: if $\mu>0$ and $2\mu^3Qa^2\ge b^3J_1^+$, $J_1=(2-3q)(1-a)-\frac14qa^2$, then
$$2r^2\ge T_\mu(Q,a):=Qa^2+\frac{b^4(3\mu-2+qa)}{4\mu^3}.$$
We use $\mu=1$ for $Q\le10.5$ and $\mu=1.3$ for $Q\ge10.5$.

* $b^3J_1^+$ decreases in $a$ ($q<\frac23$), so the condition needs to be checked at $a=a_Q$ only; and $R(Q):=b^3J_1$ at $a=a_Q$ increases with $Q$.
* $T_\mu$ increases in $a$ for $a\ge a_Q$: $a\,\partial_aT_\mu\ge2Qa^2-\frac{ab^3(3\mu-2+qa)}{\mu^3}$; for $\mu=1$ the subtracted term is $\le\max_{0<a<1}a(2-a)^3(1+0.452a)<2.1<2Qa_Q^2$; for $\mu=1.3$ it is $\le\frac{27}{16}\cdot\frac{1.9+0.31}{2.197}<1.7$, and $2Qa_Q^2>3$.
* $Qa_Q^2$ increases for $Q\le\frac{27}{2\log2}=19.4\ldots$ (for $Q\le9$ it is $(4^{q-1}/q)^2$, decreasing in $q<\frac1{\log4}$; for $9\le Q\le Q_s$ it is $\frac Q42^{-2Q/27}$), then it decreases up to $Q_s$, then it increases. The second term of $T_\mu(Q,a_Q)$ increases for $Q\le Q_s$: its derivative along the curve has the sign of $(4(3\mu-2)-2q+5qa)|a'|\,-ab|q'|$ with $|a'|=a|q'|\log4$ for $Q\le9$, and $|a'|=\frac{a\log4}{54}$, $|q'|=\frac q{2Q}$ for $Q\ge9$; for $Q\ge Q_s$ it is at least $(2-d_0)^4\frac{3\mu-2}{4\mu^3}$.

So for each interval $[Q_0,Q_1]$ it is enough to compare four numbers: $L$ = minimum of $2\mu^3Qa_Q^2$, $R=R(Q_1)$, $T$ = minimum of the first term plus minimum of the second term, $u=\min\{2+2D_1(\eta(Q_1)),U(d_0)\}\ge2r^2$. ($L$, $T$ rounded down, $R$, $u$ rounded up; `code_A2/table_chords.py`; a pocket calculator is enough.)

| $Q_0$ | $Q_1$ | $\mu$ | $L$ | $R$ | $T$ | $u$ |
|---|---|---|---|---|---|---|
| 4.9 | 7 | 1 | 2.1432 | 1.8997 | 2.7412 | 2.6672 |
| 7 | 9 | 1 | 2.4952 | 2.4311 | 3.0443 | 2.7391 |
| 9 | 10.5 | 1 | 2.8348 | 2.7657 | 3.2871 | 2.7844 |
| 10.5 | 20 | 1.3 | 6.7275 | 4.5581 | 3.1052 | 3.0757 |
| 20 | 28 | 1.3 | 7.3046 | 5.8570 | 3.5352 | 3.3225 |
| 28 | 36 | 1.3 | 6.7743 | 6.6088 | 3.6488 | 3.5666 |
| 36 | 45 | 1.3 | 7.5797 | 6.8430 | 3.9008 | 3.6688 |
| 45 | $\infty$ | 1.3 | 9.4746 | 8.8268 | 4.3320 | 3.6688 |

In every line $L>R$ and $T>u$. So $\rho_K\equiv1$. $\square$

## 7. Tests (not part of the proof)

* `code_A2/check_reduction.py`: Lemma 3 at $4\cdot10^5$ random parameters with $n\le6$ (no violation); (C) for $k_1=k_0(\eta)$, $n\le5$, on a grid: the minimum of $P-\beta$ is $0.91$, $1.99$, $2.91$, $3.76$ for $n=2,3,4,5$; (5.1): the quotient of the two sides is at least $1.50$, $1.83$, $1.60$, $1.23$.
* `code_A2/test_bodies_dimension.py`: 32 bodies of revolution in $\mathbb R^3,\dots,\mathbb R^6$ that satisfy (H1), not (H2): Lemma 1, Lemma 2 (as an inequality for $\frac1\omega S_K(S)$) and $s_K(n_1)+s_K(-n_1)\ge\inf g$ hold; the last one with equality when the extremal normal is the axis.
* `code_A2/verify_numbers.py`: every number used above.

## 8. What an auditor should attack

1. Lemma 3: the choice of $u,w$, the cancellation of the constant terms in $Z$, the identity for $M$, and $\alpha\ge D$.
2. Lemma 1 in dimension $n$ (monotone functions, isoperimetric inequality), and the values $c_4$, $c_5$.
3. Lemma 4, Case 1 (equality at $k=\frac13$ in the last inequality), and the numbers in Case 2.
4. Section 6, Step 2: monotonicity statements and the table.
