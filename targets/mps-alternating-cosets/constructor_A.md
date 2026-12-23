Curated by Paata Ivanisvili

# N138: the inequality at length 1 for chains of lattice runs in arbitrary cosets (in particular dyadic blocks alternating between $\mathbb Z$ and $\frac12+\mathbb Z$)

**Status: PROVED (Theorem 1, Corollary 2), audit pending. N138 itself stays PARTIAL.** Theorem 1 gives Nazarov's inequality on an interval of length exactly 1, for all complex coefficients, for unions of lattice runs in arbitrary cosets whose starting ranks grow geometrically. The constant does not depend on the number of runs, on their lengths or on the cosets. This decides the simplest open case of the sheet (alternating dyadic blocks), and Question 9.2 of `paper/mps-inequality` for arbitrary twists. Not claimed: sets with unboundedly many long runs of comparable rank (Section 7).

Time: started 09:01 PT, this text about 12:00 PT, 22 December 2026.

## 0. Claims

$e(x)=e^{2\pi ix}$, $I=[-\frac12,\frac12]$. A finite set $\Lambda=\{\lambda_1<\dots<\lambda_N\}\subset\mathbb R$ is *1-separated* if $\lambda_{j+1}-\lambda_j\ge1$; $j$ is the *rank* of $\lambda_j$. A *lattice run* of $\Lambda$ is a non-empty set of consecutive elements of $\Lambda$ that lies in one coset of $\mathbb Z$ (it may have gaps $2,3,\dots$).

> **Theorem 1.** For all $Q\ge1$ and $0<\kappa\le1$ there is $c=c(Q,\kappa)>0$ with the following property. Let $\Lambda=\{\lambda_1<\dots<\lambda_N\}$ be 1-separated with $\lambda_j-\lambda_1\le Qj$ for all $j$. Suppose that $\Lambda$ is the union of lattice runs $\Gamma_1,\dots,\Gamma_s$, in increasing order and disjoint, such that the ranks $r_i$ of $\min\Gamma_i$ satisfy $r_{i+1}\ge(1+\kappa)r_i$ for $2\le i<s$. Then
> $$\int_{-1/2}^{1/2}\Bigl|\sum_{j=1}^Na_je(\lambda_jt)\Bigr|dt\ \ge\ c\sum_{j=1}^N\frac{|a_j|}j\qquad\text{for all }a_1,\dots,a_N\in\mathbb C .$$

The number $s$, the lengths of the runs and their cosets are arbitrary.

> **Corollary 2.** There is an absolute constant $c>0$ such that this inequality holds for all sets $\Lambda=\bigcup_{i=1}^m\bigl(\theta_i+\{2^i,2^i+1,\dots,2^{i+1}-2\}\bigr)$, for all $m\ge1$, all $\theta_1,\dots,\theta_m\in[0,1)$ and all complex coefficients. In particular it holds for $\theta_i$ alternating between $0$ and $\frac12$.

*Proof of Corollary 2.* The gaps between blocks are $2+\theta_{i+1}-\theta_i>1$. The rank of the first element of block $i$ is $r_i=2^i-i$, and $r_{i+1}-2r_i=i-1\ge0$. For $\lambda=\theta_i+2^i+l$ in block $i$, of rank $j=2^i-i+l$, we have $\lambda-\lambda_1\le2^i+l-1=j+i-1\le3j$, because $i\le2^i-i+1$. So $Q=3$, $\kappa=1$. $\square$

**Claim ledger.** Theorem 1, Corollary 2, Lemmas 3–8: [proved]. Section 6: [numerical]. Section 7: open.

## 1. The idea

The dual function of McGehee, Pigno and Smith is $F=\sum_kT_kG_k$, where $T_k$ has the prescribed pairings with the dyadic block $J_k$ and none with the other elements of $\Lambda$, and $G_k$ is a damping factor. Earlier attempts (`targets/mps-critical-length`) looked for $T_k$ with $\ell^2\to L^2$ bounds for arbitrary data on $J_k$ and with frequencies in the free lattice points of the run. For the jump $\frac12$ both are critical. Two observations remove the problem.

1. **Only flat data occur.** The data are $|b_\lambda|\le2^{-k}$ on $J_k$, and the errors of the method are pointwise $O(2^{-k})$ again. Let $S$ be a generating function (zeros on $\Lambda$) which behaves like $|y-p|^\alpha$ near a junction $p$. For flat data one needs $S\in L^2_{\rm loc}$ and $1/S'$ summable, that is $-\frac12<\alpha<1$. This interval is longer than $1$, and $\alpha$ is free modulo $1$ (one can add a zero in the gap at the junction). So no jump is critical: we always take $\alpha\in[-\frac14,\frac34)$.
2. **The half-axis below $\lambda_1$ is free.** The exponents of the junctions add up and would destroy the bounds at other scales. They are compensated, scale by scale, by displacing the zeros of $S$ on the negative half-axis. The same device gives the decay above $J_k$.

(Why there is no counterexample here: near $t=\pm\frac12$ a null vector of the problem would be a pair with $g_0=\operatorname{sgn}(x)g_1$; then $g_0+g_1$ has its spectrum in a half-line and vanishes on a half-line, so it is $0$. One-sidedness is essential: Ingham's example is two-sided.)

## 2. Notation and reductions

Multiplying $f=\sum a_je(\lambda_jt)$ by $e(-(\lambda_1-1)t)$ we may assume $\lambda_1=1$. Then
$$j\le\lambda_j\le(Q+1)j. \tag{2.1}$$
$C,c>0$ denote constants that depend only on $Q,\kappa$, possibly different at each place; $A\asymp B$ means $cB\le A\le CB$. For $u\in L^1(I)$ let $\hat u(y)=\int_Iu(t)e(yt)dt$. $J_k=\{\lambda_j:2^k\le j<2^{k+1}\}\subset[2^k,(Q+1)2^{k+1})$; $r(\lambda)$ is the rank.

**Junctions.** Let $p_1=1$ and $p_i=\min\Gamma_i$ for $2\le i\le s$. By (2.1), $r_i\le p_i\le(Q+1)r_i$, and $p_{i+1}-p_i\ge r_{i+1}-r_i\ge\max(1,\kappa r_i)$. With $\kappa_1=\kappa/(Q+1)$:
$$p_2\ge2,\qquad p_{i+1}-p_i\ge\max(1,\kappa_1p_i)\quad(2\le i<s). \tag{2.2}$$
Consequently, for all $R>0$ and $y\in\mathbb R$
$$\#\{i\ge2:R\le p_i\le2R\}\le C,\qquad\sum_{i\ge2}\frac1{1+|y-p_i|}\le C,\qquad\sum_{i\ge2}\min\Bigl(\frac{1+|y|}{p_i},\frac{1+p_i}{1+|y|}\Bigr)\le C. \tag{2.3}$$
(The second sum: at most $C$ of the $p_i$ lie in $[\frac{|y|}2,2|y|]$, and each term is $\le1$; the others contribute at most $\sum_i\frac2{1+p_i}\le C$.)

**Zeros on the positive axis.** For $i\ge2$ let $G_i=p_i-\max\Gamma_{i-1}\ge1$, $q_i=\lceil G_i-\frac54\rceil\ge0$, $g_i=G_i-q_i\in(\frac14,\frac54]$, $\alpha_i=1-g_i\in[-\frac14,\frac34)$. Let $Z_i=(p_i+\mathbb Z)\cap[p_i,p_{i+1}-g_{i+1}]$ for $i<s$ and $Z_s=p_s+\{0,1,2,\dots\}$. As $p_{i+1}-g_{i+1}=\max\Gamma_i+q_{i+1}\in p_i+\mathbb Z$, we have $\Gamma_i\subset Z_i$. So $Z_+=\bigcup_iZ_i\supset\Lambda$ is a sequence with consecutive distances $1$ or $g_i$; it is $\frac14$-separated.

## 3. The generating function

### 3.1. The positive axis
Let $J_i(z)=\Gamma(z-p_i+1)/\Gamma(z-p_i+g_i)$ and
$$S_0(z)=\sin(\pi(z-p_s))\prod_{i=2}^sJ_i(z).$$

**Lemma 3.** $S_0$ is entire, its zeros are simple, and they are the points of $Z_+\cup\{0,-1,-2,\dots\}$. For real $y$, with $\delta_0(y)=\operatorname{dist}(y,Z_+\cup\{0,-1,\dots\})$,
$$|S_0(y)|\asymp\delta_0(y)\prod_{i=2}^s(1+|y-p_i|)^{\alpha_i}.$$

*Proof.* If $g_i\ne1$ then $g_i\notin\mathbb Z$, and $J_i$ has simple poles at $p_i-1-n$ and simple zeros at $p_i-g_i-n$, $n=0,1,\dots$; if $g_i=1$, $J_i=1$. We multiply $\sin(\pi(z-p_s))$ successively by $J_s,J_{s-1},\dots,J_2$. By induction the zeros of $\sin(\pi(z-p_s))\prod_{i>m}J_i$ are the points of $Z_{m+1}\cup\dots\cup Z_s$ and of $\{p_{m+1}-g_{m+1}-n:n\ge0\}$, and the last set lies in $p_m+\mathbb Z$; the factor $J_m$ removes its points below $p_m$ and adds $p_m-g_m-n$. At the end we get the first claim, since $p_2-g_2\in p_1+\mathbb Z=\mathbb Z$.

Let $y$ be real, not a zero, and let $m$ be the largest index with $p_m\le y$ ($m=1$ if $y<p_2$). For $i>m$ put $w=p_i-y>0$. By $\Gamma(x)\Gamma(1-x)=\pi/\sin\pi x$,
$$J_i(y)=\frac{\Gamma(1-w)}{\Gamma(g_i-w)}=\frac{\sin(\pi(g_i-w))}{\sin(\pi w)}\cdot\frac{\Gamma(w+\alpha_i)}{\Gamma(w)},\qquad|\sin(\pi(g_i-w))|=|\sin(\pi(y-p_{i-1}))| ,$$
because $p_i-g_i\in p_{i-1}+\mathbb Z$. The sines telescope, and
$$|S_0(y)|=|\sin(\pi(y-p_m))|\prod_{2\le i\le m}\frac{\Gamma(y-p_i+1)}{\Gamma(y-p_i+g_i)}\prod_{i>m}\Bigl|\frac{\Gamma(p_i-y+\alpha_i)}{\Gamma(p_i-y)}\Bigr|. \tag{3.1}$$
By Stirling's formula and continuity, $\frac{\Gamma(w+1)}{\Gamma(w+g)}=(1+w)^{1-g}e^{O(1/(1+w))}$ for $w\ge0$, $\frac14\le g\le\frac54$, and $\frac{\Gamma(w+\alpha)}{\Gamma(w)}=(1+w)^\alpha e^{O(1/(1+w))}$ for $w\ge1$, $-\frac14\le\alpha\le\frac34$. The product of the exponentials is $\asymp1$ by (2.3). By (2.2) at most the index $i=m+1$ can have $w=p_i-y<1$. If this does not happen, the lemma follows, since then $|\sin(\pi(y-p_m))|\asymp\operatorname{dist}(y,p_m+\mathbb Z)=\delta_0(y)$: now $p_m\le y\le p_{m+1}-1$ (only $y\le p_2-1$ if $m=1$), the zeros between $p_m$ and $p_{m+1}-g_{m+1}$ are the points of $p_m+\mathbb Z$ there, and $p_{m+1}-g_{m+1}\ge p_{m+1}-\frac54$. If $w=p_{m+1}-y<1$, then with $\alpha=\alpha_{m+1}$
$$|\sin(\pi(y-p_m))|\Bigl|\frac{\Gamma(w+\alpha)}{\Gamma(w)}\Bigr|=\Bigl|\frac{\sin(\pi(w+\alpha))\Gamma(w+\alpha)}{\Gamma(w)}\Bigr|=\frac\pi{|\Gamma(1-w-\alpha)|\,\Gamma(w)} .$$
The function $\frac1{\Gamma(1-w-\alpha)\Gamma(w)}$ has simple zeros at $w=0$ and at $w=1-\alpha=g_{m+1}\in[\frac14,\frac54]$, and its other zeros $g_{m+1}+1,g_{m+1}+2,\dots$ and $-1,-2,\dots$ are not in $[0,1]$. So its quotient by $w(w-g_{m+1})$ is continuous and different from $0$ on the compact set $0\le w\le1$, $-\frac14\le\alpha\le\frac34$, and it is $\asymp w|w-g_{m+1}|\asymp\min(w,|w-g_{m+1}|)$. This is $\asymp\delta_0(y)$: $w$ and $|w-g_{m+1}|$ are the distances of $y$ from the zeros $p_{m+1}$ and $p_{m+1}-g_{m+1}$, and all other zeros have distance $\ge\frac14$ from $y$. $\square$

### 3.2. The negative axis
For $P>0$ let $\chi_P(s)=\frac1{2\log2}\cdot\frac1s$ for $\frac P2\le s\le2P$, and $\chi_P(s)=0$ otherwise. Then $\int\chi_P=1$ and $\int\chi_P(s)\log s\,ds=\log P$. Let $A_0=A_0(Q,\kappa)\ge4$ be large, $P_i=\max(p_i,A_0)$, $D_k=\max(2^k,A_0)$, and for $k\ge0$
$$h(s)=\sum_{i=2}^s\alpha_i\chi_{P_i}(s)+2\chi_{D_k}(s),\qquad\beta(s)=\int_0^sh,\qquad x(s)=s+\beta(s)\qquad(s\ge0).$$
$h=0$ on $[0,\frac{A_0}2]$. By (2.3), at most $C$ of the $P_i$ lie in $[\frac s2,2s]$ if $s>2A_0$, and at most $C(1+\log A_0)$ if $s\le2A_0$. So $|h(s)|\le C(1+\log A_0)/A_0\le\frac14$ if $A_0$ is large enough. We fix such an $A_0$; from now on $C,c$ may depend on it. Then
$$|h(s)|\le\min\Bigl(\tfrac14,\frac C{1+s}\Bigr),\qquad\tfrac34\le x'(s)\le\tfrac54\ \text{(a.e.)},\qquad|\beta(s)|\le\min\bigl(\tfrac s4,C\log(1+s)\bigr). \tag{3.2}$$
$\beta$ is constant, $=\beta_\infty$, for $s\ge M$ with some integer $M$. Let $y_n=x(n)=n+\beta(n)$, $n=0,1,\dots$ ($y_0=0$), and
$$V(z)=\lim_{R\to\infty}R^{-\beta_\infty}\prod_{n=0}^R\frac{z+y_n}{z+n}=\frac{\Gamma(z+M)}{\Gamma(z+M+\beta_\infty)}\prod_{n=0}^{M-1}\frac{z+y_n}{z+n} .$$

**Lemma 4.** For real $y\ge0$: $V(y)\asymp\exp\bigl(-\int_0^\infty h(s)\log(1+y+s)ds\bigr)$. For $y<0$, $y\notin\{-n\},\{-y_n\}$:
$$|V(y)|\asymp\frac{\operatorname{dist}(y,\{-y_n\})}{\operatorname{dist}(y,\{-n\})}\exp\Bigl(-\int_0^\infty h(s)\log(1+|y|+s)ds\Bigr).$$

*Proof.* Let $Y=-y$. For $n\ge0$ put $\Delta_n=\log|x(n)-Y|-\int_{n-1/2}^{n+1/2}\log|x(s)-Y|ds$ ($x(s)=s$ for $s<0$).

*(i)* If $|x(n)-Y|\ge2$, or if $y\ge0$ and $n\ge1$, then for $|s-n|\le\frac12$ we have $|x(s)-x(n)|\le\frac58$ and $|x(s)-Y|\ge c|x(n)-Y|\ge c$, so
$$\log|x(s)-Y|-\log|x(n)-Y|=\frac{x(s)-x(n)}{x(n)-Y}+O(|x(n)-Y|^{-2}).$$
As $x(s)-x(n)=(s-n)+O(\sup_{|\sigma-n|\le1/2}|h(\sigma)|)$ and $\int_{n-1/2}^{n+1/2}(s-n)ds=0$, (3.2) gives $|\Delta_n|\le\frac C{(1+n)|x(n)-Y|}+\frac C{|x(n)-Y|^2}\le\frac C{(1+n)^2}+\frac C{|x(n)-Y|^2}$. The sum over these $n$ is at most $C$, because $x(n+1)-x(n)\ge\frac34$.

*(ii)* Let $y<0$. At most six $n$ have $|x(n)-Y|<2$, and there is at least one, with $|x(n)-Y|\le\frac58$. For these $n$ the integrals in $\Delta_n$ are $O(1)$, all $|x(n)-Y|$ except the smallest one are $\ge\frac38$, and so $\sum\log|x(n)-Y|=\log\operatorname{dist}(Y,\{x(n)\})+O(1)$.

The same holds for $x(s)=s$ (the case $h=0$). Subtracting, for $y<0$ and integers $R$, $R'=R+\frac12$,
$$\sum_{n=0}^R\log\Bigl|\frac{x(n)-Y}{n-Y}\Bigr|=\log\frac{\operatorname{dist}(y,\{-y_n\})}{\operatorname{dist}(y,\{-n\})}+\int_0^{R'}\bigl(\log|x(s)-Y|-\log|s-Y|\bigr)ds+O(C)$$
(the integrals over $[-\frac12,0]$ cancel). For $y\ge0$ the term $n=0$ is $0$, and the same formula holds without the first term on the right. Since $x'=1+h$, $\int_0^{R'}\log|x(s)-Y|ds=\int_0^{x(R')}\log|u-Y|du-\int_0^{R'}h(s)\log|x(s)-Y|ds$. So the integral on the right is $\int_{R'}^{R'+\beta_\infty}\log|u-Y|du-\int_0^{R'}h(s)\log|x(s)-Y|ds$ for $R\ge M$. Subtract $\beta_\infty\log R$ and let $R\to\infty$: up to $O(C)$ and the first term, $\log|V(y)|$ equals $-\int_0^\infty h(s)\log|x(s)-Y|ds$.

It remains to replace $|x(s)-Y|$ by $1+|y|+s$. If $y\ge0$, then for $s\ge\frac{A_0}2$ the quotient of $x(s)+y$ and $1+y+s$ is $1+O(\frac{\log(2+s)}{1+s})$ and lies in $[c,C]$; with $|h|\le\frac C{1+s}$ the error is $\le C$. If $y<0$, the error is at most $C\int_0^\infty\frac1{1+s}\bigl|\log\frac{|x(s)-Y|}{1+Y+s}\bigr|ds$. Replacing $1+Y+s$ by $1+Y+x(s)$ costs $C\int\frac{\log(2+s)}{(1+s)^2}ds\le C$, and with $u=x(s)$ there remains $C\int_0^\infty\frac1{1+u}\bigl|\log\frac{|u-Y|}{1+Y+u}\bigr|du$. This is bounded uniformly in $Y>0$: for $Y\le1$ consider $u\le4$ and $u\ge4$ (integrand $\le\frac C{u^2}$); for $Y>1$ the parts $u\le\frac Y2$, $\frac Y2\le u\le2Y$, $u\ge2Y$ are at most $\int\frac1{1+u}\cdot\frac{C(1+u)}Ydu$, $\frac CY\int_{Y/2}^{2Y}\bigl|\log\frac{|u-Y|}{1+Y+u}\bigr|du$ and $\int\frac1{1+u}\cdot\frac{CY}udu$. $\square$

### 3.3. The main estimate
Let $S_k=4^kS_0V$. By Lemma 3 and the definition of $V$, $S_k$ is entire with simple zeros, exactly at $Z_+\cup\{-y_n:n\ge0\}$. Let $\delta(y)$ be the distance from $y$ to this set. For $y>0$ let
$$w(y)=\prod_{i\ge2:\ y/2\le p_i\le2y}\Bigl(\frac{1+|y-p_i|}{1+y}\Bigr)^{\alpha_i},\qquad w(y)=1\ \text{for}\ y\le0 .$$

**Lemma 5.** For real $y$: $|S_k(y)|\asymp\delta(y)\,w(y)\,(1+2^{-k}|y|)^{-2}$. For every zero $\zeta$: $|S_k'(\zeta)|\asymp w(\zeta)(1+2^{-k}|\zeta|)^{-2}$.

*Proof.* If $y<0$, then $\delta_0(y)=\operatorname{dist}(y,\{-n\})$ and $\delta(y)=\operatorname{dist}(y,\{-y_n\})$; if $y\ge0$, then $\delta(y)=\delta_0(y)$. By Lemmas 3 and 4
$$4^{-k}|S_k(y)|\asymp\delta(y)\exp\Bigl(\sum_{i\ge2}\alpha_i\tau_i(y)-2\int\chi_{D_k}(s)\log(1+|y|+s)ds\Bigr),\quad\tau_i(y)=\log(1+|y-p_i|)-\int\chi_{P_i}(s)\log(1+|y|+s)ds .$$
The last integral is $\log(2^k+|y|)+O(C)$. Let $p_i\ge A_0$, so $P_i=p_i$. If $|y|\le\frac{p_i}2$, both terms of $\tau_i(y)$ are $\log p_i+O(\frac{1+|y|}{p_i})$ — here $\int\chi_{p_i}\log s\,ds=\log p_i$ is used. If $|y|\ge2p_i$, both are $\log|y|+O(\frac{1+p_i}{|y|})$. If $-2p_i<y<-\frac{p_i}2$, then $\tau_i(y)=O(1)$. If $\frac{p_i}2\le y\le2p_i$, then $\tau_i(y)=\log\frac{1+|y-p_i|}{1+y}+O(1)$. The at most $C$ indices with $p_i<A_0$ have $\tau_i(y)=O(C)$ for all $y$, and their factors in $w$ are $\asymp1$. So by (2.3) $\exp(\sum\alpha_i\tau_i(y))\asymp w(y)$. This is the first claim. The second one follows by letting $y\to\zeta$ (near $\zeta$ the values of $w$ are $\asymp w(\zeta)$). $\square$

**Remark on $w$.** By (2.2) different $p_i,p_{i'}\in[\frac y2,2y]$ have distance $\ge cy$. So at most one factor of $w(y)$ is not $\asymp1$: the one for the $p_i$ nearest to $y$. As $-\frac14\le\alpha_i<\frac34$ and there are at most $C$ junctions in $[\frac R2,4R]$, for $R\ge1$ and every $y_0\in\mathbb R$
$$\int_R^{2R}w^2\,dy\le CR,\qquad\sum_{y\in(y_0+\mathbb Z)\cap[R,2R)}w(y)^2\le CR,\qquad\sum_{\lambda\in\Lambda\cap[R,2R)}w(\lambda)^{-1}\le CR. \tag{3.3}$$
Indeed $w(y)^2\le C(1+\sum_i(\frac{1+y}{1+|y-p_i|})^{1/2})$ and $w(y)^{-1}\le C(1+\sum_i(\frac{1+y}{1+|y-p_i|})^{3/4})$. **This is the place where flat data are used: the exponents may lie anywhere in $(-\frac12,1)$.**

## 4. The functions $T_k$

**Proposition 6.** Let $b_\lambda$, $\lambda\in J_k$, be complex numbers with $|b_\lambda|\le2^{-k}$. There is a $C^1$ function $T_k$ on $\mathbb R$ with support in $I$ such that $\hat T_k(\lambda)=b_\lambda$ for $\lambda\in J_k$, $\hat T_k(\lambda)=0$ for $\lambda\in\Lambda\setminus J_k$, and
$$|T_k|\le C,\qquad\|T_k\|_2\le C2^{-k/2},\qquad\Bigl(\sum_{l=0}^\infty|\hat T_k(y+l)|^2\Bigr)^{1/2}\le C2^{2k}Y^{-5/2}\quad\text{for }y\ge Y\ge(Q+1)2^{k+2}. \tag{4.1}$$

*Proof.* Let $\beta_\lambda=b_\lambda/S_k'(\lambda)$ and
$$E(z)=S_k(z)\sum_{\lambda\in J_k}\frac{\beta_\lambda}{z-\lambda}.$$
$E$ is entire, $E(\lambda)=b_\lambda$ on $J_k$, and $E=0$ at all other zeros of $S_k$, in particular on $\Lambda\setminus J_k$. On the real axis $E(y)=O(|y|^{-3})$ as $|y|\to\infty$ (Lemma 5; $w(y)=1$ for $|y|>2p_s$). $E$ has exponential type at most $\pi$: for $|\operatorname{Im}z|\ge1$ Stirling's formula, for $\operatorname{Re}z<0$ together with the reflection formula, gives $|J_i(z)|+|V(z)|\le C_\Lambda(1+|z|)^{C_\Lambda}$, so $|E(z)|\le C_\Lambda(1+|z|)^{C_\Lambda}e^{\pi|\operatorname{Im}z|}$ there; in the strip $|\operatorname{Im}z|\le1$ this follows from the Phragmén–Lindelöf principle, as $E$ has finite order. By the Paley–Wiener theorem $E=\hat T_k$ with $T_k(t)=\int_{\mathbb R}E(y)e(-yt)dy$ supported in $I$, and $T_k\in C^1(\mathbb R)$, since $yE(y)$ is integrable.

For $\lambda\in J_k$ we have $\lambda\asymp2^k$, so $|\beta_\lambda|\le C2^{-k}w(\lambda)^{-1}$, and $\sum_{\lambda\in J_k}|\beta_\lambda|\le C$ by (3.3).

*Far from $J_k$.* Let $H=[2^{k-1},(Q+1)2^{k+2}]$. If $y\notin H$, then $|y-\lambda|\ge\frac14(2^k+|y|)$ for $\lambda\in J_k$. By Lemma 5
$$|E(y)|\le C2^{-k}w(y)(1+2^{-k}|y|)^{-3}\qquad(y\notin H). \tag{4.2}$$
With (3.3) (dyadic decomposition) this gives the last bound in (4.1): the square of the left side is at most $C2^{-2k}2^{6k}\sum_{R=Y,2Y,4Y,\dots}R^{-6}\cdot R\le C2^{4k}Y^{-5}$. It also gives $\int_{\mathbb R\setminus H}|E|\le C$ and $\int_{\mathbb R\setminus H}|E|^2\le C2^{-k}$.

*Near $J_k$.* We claim
$$\int_H|E(y)|^2dy\le C2^{-k}. \tag{4.3}$$
Then $\|T_k\|_2=\|E\|_{L^2(\mathbb R)}\le C2^{-k/2}$ and $|T_k|\le\int_{\mathbb R}|E|\le|H|^{1/2}(C2^{-k})^{1/2}+C\le C$, and the proposition is proved.

For $y\in H$ let $d(y)=\min(2^k,1+\min_{i\ge2}|y-p_i|)$. The junctions in $[2^{k-2},(Q+1)2^{k+3}]$ have mutual distances at least $c_02^k$, with $0<c_0<1$. If $p$ is the junction nearest to $y$ and $\alpha$ its exponent, then $w(y)\asymp(d(y)/2^k)^\alpha$ if $|y-p|<\frac{c_0}42^k$, and $w(y)\asymp1$ otherwise. The same holds for $\lambda\in J_k$ in place of $y$. We split $\sum_\lambda\frac{\beta_\lambda}{y-\lambda}$ into the parts $|\lambda-y|>\frac14d(y)$ and $|\lambda-y|\le\frac14d(y)$.

*Far part.* Let $\Phi(y)=w(y)\sum_{|\lambda-y|>d(y)/4}\frac{2^{-k}w(\lambda)^{-1}}{|y-\lambda|}$ and $d=d(y)$. If $d\ge\frac{c_0}82^k$, then $w(y)\le C$, $|y-\lambda|\ge c2^k$ and $\Phi(y)\le C2^{-k}$ by (3.3). Let $d<\frac{c_0}82^k$, and let $p,\alpha$ be as above. The $\lambda$ with $|\lambda-p|\ge\frac{c_0}42^k$ have $|y-\lambda|\ge c2^k$ and contribute at most $Cw(y)2^{-k}\le C2^{-k}(2^k/d)^{1/4}$. The $\lambda$ with $|\lambda-p|\le2d$ contribute at most
$$C\Bigl(\frac d{2^k}\Bigr)^\alpha\frac1d\,2^{-k}\sum_{|\lambda-p|\le2d}\Bigl(\frac{1+|\lambda-p|}{2^k}\Bigr)^{-\alpha}\le C2^{-k},$$
as $\alpha<\frac34$. The $\lambda$ with $2d<|\lambda-p|<\frac{c_0}42^k$ satisfy $|y-\lambda|\ge\frac12|\lambda-p|$ and contribute at most
$$C\Bigl(\frac d{2^k}\Bigr)^\alpha2^{-k}\sum_{2d<|\lambda-p|<2^k}\Bigl(\frac{|\lambda-p|}{2^k}\Bigr)^{-\alpha}\frac1{|\lambda-p|}\le C2^{-k}\max\Bigl\{1,\Bigl(\frac d{2^k}\Bigr)^\alpha\Bigr\}\Bigl(1+\log\frac{2^k}d\Bigr).$$
As $\alpha\ge-\frac14$, altogether $\Phi(y)\le C2^{-k}(2^k/d(y))^{1/3}$. Hence $\int_H\Phi^2\le C2^{-2k}\cdot2^k$.

*Near part.* For $0\le j\le k$ let $H_j=\{y\in H:2^j\le d(y)<2^{j+1}\}$. It is a union of at most $C$ intervals; their lengths are at most $C2^j$. Divide them into at most $C$ intervals $K$ of length at most $2^{j-3}$. Fix $K$, and let $\Lambda_K=\{\lambda\in J_k:\operatorname{dist}(\lambda,K)\le2^{j-1}\}$. For $y\in K$, every $\lambda$ with $|\lambda-y|\le\frac14d(y)$ belongs to $\Lambda_K$. For $\lambda\in\Lambda_K$ we have $d(\lambda)\ge\frac382^j$ and $d(\lambda)\le3\cdot2^j$, so $w(\lambda)\asymp w(y)\asymp w_K$ with one number $w_K$. The $\lambda\in\Lambda_K$ with $|\lambda-y|>\frac14d(y)$ contribute at most $Cw_K\cdot2^{-j}\cdot\#\Lambda_K\cdot2^{-k}w_K^{-1}\le C2^{-k}$. So on $K$ the near part of $|E|$ is at most $C2^{-k}+Cw_K\delta(y)|\sum_{\lambda\in\Lambda_K}\frac{\beta_\lambda}{y-\lambda}|$, and $\delta(y)\le\min(1,\operatorname{dist}(y,\Lambda_K))$. By Lemma 7 below its square has an integral over $K$ of at most $C2^{-2k}2^j+Cw_K^2\sum_{\lambda\in\Lambda_K}|\beta_\lambda|^2\le C2^{-2k}2^j$. Summing over the at most $C$ intervals $K$ for each $j$ and over $j\le k$ we get $C2^{-k}$. This proves (4.3). $\square$

**Lemma 7.** Let $\Lambda'\subset\mathbb R$ be finite and 1-separated. Then $\int_{\mathbb R}\min(1,\operatorname{dist}(y,\Lambda'))^2\bigl|\sum_{\lambda\in\Lambda'}\frac{\gamma_\lambda}{y-\lambda}\bigr|^2dy\le C_0\sum_\lambda|\gamma_\lambda|^2$ with an absolute constant $C_0$.

*Proof.* For given $y$ at most one $\lambda$ has $|y-\lambda|<\frac12$; its term is at most $|\gamma_\lambda|$ after multiplication by the distance. For the other $\lambda$ let $\varphi\ge0$ be a smooth even function with support in $[-\frac14,\frac14]$ and $\int\varphi=1$, and $K=\bigl(\text{p.v.}\frac1x\bigr)*\varphi$. Then $\frac1x\mathbf 1_{|x|\ge1/2}=K(x)+O(\frac1{1+x^2})$. The function $\sum_\lambda\gamma_\lambda K(y-\lambda)$ is $\pi$ times the Hilbert transform of $\sum_\lambda\gamma_\lambda\varphi(y-\lambda)$, whose squared $L^2$ norm is $\|\varphi\|_2^2\sum|\gamma_\lambda|^2$ (disjoint supports). The remainder is estimated by the Cauchy–Schwarz inequality and $\sum_\lambda\frac1{1+(y-\lambda)^2}\le C_0$. $\square$

## 5. The dual function: end of the proof

**Lemma 8** (McGehee, Pigno, Smith; in the form of `paper/mps-critical-length`, Lemma 2.1). Let $v_0,\dots,v_q$ be Lipschitz functions on $\mathbb R/\mathbb Z$, $0\le v_k\le1$, $\|v_k\|_2\le B2^{-k/2}$. For $0<\varepsilon\le1$ there are continuous functions $G_k$ on $\mathbb R/\mathbb Z$ whose Fourier series contain only $e(lt)$, $l\ge0$, with $|G_k|\le1$, $\sum_kv_k|G_k|\le\frac2\varepsilon$ and $\|G_k-1\|_2\le4B\varepsilon2^{-k/2}$.

*Proof.* If $v_l=\sum_nc_ne(nt)$, let $h_l=c_0+2\sum_{n\ge1}c_ne(nt)$ (absolutely convergent); then $\operatorname{Re}h_l=v_l$, $\|h_l\|_2\le\sqrt2\|v_l\|_2$, and the harmonic extension of $\operatorname{Re}h_l$ to the disc is $\ge0$. Put $G_k=\exp(-\varepsilon\sum_{l>k}h_l)$. Then $|G_k|=\exp(-\varepsilon\sum_{l>k}v_l)\le1$, and $|e^{-\omega}-1|\le|\omega|$ for $\operatorname{Re}\omega\ge0$ gives $\|G_k-1\|_2\le\varepsilon\sqrt2B\sum_{l>k}2^{-l/2}\le4B\varepsilon2^{-k/2}$. By concavity $x\le\frac{1-e^{-\varepsilon x}}{1-e^{-\varepsilon}}$ on $[0,1]$, so $\sum_kv_ke^{-\varepsilon\sum_{l>k}v_l}\le\frac1{1-e^{-\varepsilon}}\le\frac2\varepsilon$ (telescoping sum). $\square$

*Proof of Theorem 1.* Let $u_j=\bar a_j/|a_j|$ ($u_j=1$ if $a_j=0$) and $b_{\lambda_j}=u_j/j$. On $J_k$ we have $|b_\lambda|\le2^{-k}$. Let $T_k$ be the function of Proposition 6 and $B\ge1$ a constant $C$ with $|T_k|\le B$, $\|T_k\|_2\le B2^{-k/2}$. As $T_k\in C^1(\mathbb R)$ vanishes outside $I$, $|T_k|$ is a Lipschitz function on $\mathbb R/\mathbb Z$. Apply Lemma 8 to $v_k=|T_k|/B$ and put $F=\sum_kT_kG_k$. Then $|F|\le\frac{2B}\varepsilon$.

Let $\lambda\in J_m$. Then $\hat F(\lambda)-b_\lambda=\sum_kd_k$ with $d_k=\int_IT_k(G_k-1)e(\lambda t)dt$. Let $M_1=M_1(Q)$ be an integer with $2^{M_1}\ge4(Q+1)$.
- If $k>m-M_1$, then $|d_k|\le\|T_k\|_2\|G_k-1\|_2\le C\varepsilon2^{-k}$. These terms add up to at most $C\varepsilon2^{-m}$.
- If $k\le m-M_1$, then $\lambda\ge2^m\ge(Q+1)2^{k+2}$. With $G_k-1=\sum_{l\ge0}\omega_le(lt)$ we get $d_k=\sum_{l\ge0}\omega_l\hat T_k(\lambda+l)$, so by (4.1) $|d_k|\le\|G_k-1\|_2\cdot C2^{2k}2^{-5m/2}\le C\varepsilon2^{-m}2^{-\frac32(m-k)}$. These terms add up to at most $C\varepsilon2^{-m}$.

So $|\hat F(\lambda)-b_\lambda|\le C_1\varepsilon2^{-m}\le2C_1\varepsilon/r(\lambda)$. Take $\varepsilon=\min(1,\frac1{4C_1})$. Then, with $f=\sum_ja_je(\lambda_jt)$,
$$\frac12\sum_j\frac{|a_j|}j\le\operatorname{Re}\sum_ja_j\hat F(\lambda_j)=\operatorname{Re}\int_IFf\,dt\le\frac{2B}\varepsilon\int_I|f|\,dt.\qquad\blacksquare$$

## 6. Numerics (evidence only)
`code_A/chain_dual_test.py`, output `chain_dual_test.out`: for the alternating chain (jump $\frac12$) the functions $T_k$ were computed for $k\le9$, with an ascent over flat data. The largest values found of $2^{k/2}\|T_k\|_2$ and of $\max|T_k|$ do not grow with $k$: with the choice of the proof $7.0,6.6,6.4\cdot10^3$ for $k=6,7,8$; with a gentler compensation on the negative axis $280,400,454,464$ for $k=6,\dots,9$. The size of the constant comes from the compensating zeros near $-2^k$. (The functions used in `targets/mps-critical-length` grow like $\log L$ here.) No attempt was made to improve constants.

## 7. What this does for N138, and what stays open
- Decided: the "simplest case that we cannot decide" on the sheet; Question 9.2 (dyadic twists) of `paper/mps-inequality` for arbitrary $\theta_i$; the question at the end of `paper/mps-critical-length`.
- Hypotheses used: (a) geometric growth of the starting ranks $r_i$ — it makes every junction isolated at its own scale; (b) $\lambda_j-\lambda_1\le Qj$ — ranks and positions are comparable.
- Not covered: unboundedly many long runs of comparable rank. There the exponents of several junctions add up at intermediate scales. For periodic patterns of runs of length $\ell$ in $\mathbb Z$ and $\frac12+\mathbb Z$ (rank $\gg\ell$) functions $T_k$ with $\|T_k\|_2\le C2^{-k/2}$ do not exist for all flat data: test with coefficients $\sim|\sin(\pi\xi/\ell)|^{-1/2}$, cut off logarithmically near the junctions; the loss is $(\log\ell)^{1/2}$. One has to replace $L^2$ by $L^p$ (see `SKETCH.md`, Idea C).

## 8. Literature and credit
The dual function is that of McGehee, Pigno and Smith (Ann. of Math. 113 (1981)) in Nazarov's form (Algebra i Analiz 7 (1995)). Interpolation by generating functions with weights $|y-p|^\alpha$ is standard in the theory of Paley–Wiener spaces (Lyubarskii, Seip, Rev. Mat. Iberoamericana 13 (1997): complete interpolating sequences and the $A_p$ condition). New, as far as I can tell: the use of flat data to move away from the critical exponent $\frac12$, and of the free half-axis to compensate the junctions. The search recorded on the sheet (22 December 2026) found no result at length 1 for these sets.

## 9. For the auditor: the steps to attack first
1. Lemma 4 for $y<0$ (points $-y_n$ and $-n$ are far apart when $\beta$ is large; the comparison is with integrals, not term by term).
2. Lemma 5: the compensation is exact up to a *summable* error because $\int\chi_P\log s\,ds=\log P$; and $\alpha_i$ has either sign.
3. The far part in Proposition 6 for $\alpha$ near $0$ and for $\alpha<0$.
4. The claim $E=\hat T_k$ with $\operatorname{supp}T_k\subset I$ exactly (type exactly $\pi$).
5. (2.2) when $p_2$ is small and when several $p_i$ are below $A_0$.

## 10. Proposed sheet text
\textbf{Theorem E.} \emph{For all $Q\ge1$ and $0<\kappa\le1$ there is $c=c(Q,\kappa)>0$ such that $\int_{-1/2}^{1/2}|\sum_ja_je(\lambda_jt)|\,dt\ge c\sum_j|a_j|/j$ for all complex $a_j$, whenever $\lambda_1<\dots<\lambda_N$ are 1-separated, $\lambda_j-\lambda_1\le Qj$, and $\{\lambda_j\}$ is a union of consecutive lattice runs (in arbitrary cosets of $\mathbb Z$) whose starting ranks satisfy $r_{i+1}\ge(1+\kappa)r_i$ for $i\ge2$.} In particular this holds with an absolute constant for $\bigcup_{i\le m}(\theta_i+\{2^i,\dots,2^{i+1}-2\})$ with arbitrary $\theta_i\in[0,1)$.
