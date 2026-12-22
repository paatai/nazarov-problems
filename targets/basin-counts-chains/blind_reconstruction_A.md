Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): tails of $N_z$ and $M$ for the basins of the Gaussian entire function

Statements: `blind_statements_A.md`. Notation and numbering of the claims as there. $C,c>0$ are absolute constants, $C_1,c_2,\dots$ keep their value.

## 0. Verdicts

| Claim | Verdict | Route |
|---|---|---|
| Theorem 3 (chains) | **VALID**, complete proof (Sections 1–4) | a gradient arc that crosses a large square must cross many unit squares with small change of $U$; "slow" unit squares have small probability, with product bounds for any finite set; count connected sets of squares |
| Theorem 1 ($N_z$) | **VALID** (Section 5) | Theorem 3, star of arcs around the zero |
| Theorem 2, upper bound | **VALID** (Section 5) | Theorem 3, star of arcs around the maximum; Fact 6 |
| Proposition 4 | **VALID** (Section 6) | one line |
| Theorem 2, lower bound | **VALID** (Section 6) | $f\approx e^{\alpha z^2/2}$ on a strip $L\times\sqrt{\log L}$, Šidák's inequality, Proposition 4 |

No correction of the statements is needed. The proof of Theorem 3 uses only Fact 1 and the covariances of $\xi_0(w)$ and of $\xi_1(w)$, which I recomputed. Facts 3, 4 and 6 are used only in Sections 5 and 6.

## 1. Notation and four lemmas

**1.1.** Put $F(z)=|f(z)|e^{-|z|^2/2}=e^{U(z)}$ and $b(z)=|f'(z)-\bar zf(z)|e^{-|z|^2/2}$. Both functions are continuous. Since $\nabla U=2\partial_{\bar z}U=\overline{f'/f}-z$,
$$|\nabla U|=b/F\qquad\text{on }\mathbb C\setminus\mathcal Z_f. \tag{1}$$
Let $f_w=T_wf=\sum\xi_k(w)\zeta^k/\sqrt{k!}$. From $f(w+\zeta)=f_w(\zeta)e^{\zeta\bar w+|w|^2/2}$ we get $f'(w+\zeta)-\overline{(w+\zeta)}f(w+\zeta)=(f_w'(\zeta)-\bar\zeta f_w(\zeta))e^{\zeta\bar w+|w|^2/2}$, hence
$$F(w+\zeta)=|f_w(\zeta)|e^{-|\zeta|^2/2},\quad b(w+\zeta)=|f_w'(\zeta)-\bar\zeta f_w(\zeta)|e^{-|\zeta|^2/2},\quad F(w)=|\xi_0(w)|,\quad b(w)=|\xi_1(w)|. \tag{2}$$

*Cells.* For $j\in\mathbb Z^2\subset\mathbb C$ let $Q_j=j+[0,1)^2$, $c_j$ its centre, $3Q_j$ the closed square with centre $c_j$ and side $3$, and $H_j=\max_{|z-c_j|\le4}F$. Two different cells are adjacent if their closures meet (at most 8 neighbours); "connected" for sets of cells refers to this graph.

(3) *At most $64^m$ connected sets of $m$ cells contain a given cell.* A spanning tree is traversed by a closed walk of $2(m-1)$ steps from this cell, each step has at most 8 choices, and the walk determines the set.

(4) *The cells $Q_j$ that meet a compact connected set $K$ form a finite connected set.* Otherwise they split into two classes without adjacent pairs, and $K$ is the union of two disjoint nonempty closed sets. The same holds for the squares $R(j+[0,1)^2)$.

**Lemma 1.** On $3Q_j$ the functions $F$ and $b$ are Lipschitz with constant $C_1H_j$.

*Proof.* Let $w=c_j$; $3Q_j\subset\{|\zeta|\le3\}$. For $|\zeta|\le4$, $|f_w(\zeta)|\le e^8H_j$. By Cauchy's estimates on discs of radius 1, $|f_w|,|f_w'|,|f_w''|\le2e^8H_j$ for $|\zeta|\le3$. Insert this in (2). $\square$

**Lemma 2 (large values).** For every finite set $T$ of cells, $\mathbb E\exp(c_2\sum_{j\in T}H_j^2)\le e^{25|T|}$ with $c_2=\frac1{242e}$. Hence $\mathbb P\{H_j>\lambda\ \forall j\in T\}\le e^{(25-c_2\lambda^2)|T|}$.

*Proof.* For bounded measurable $A$ let $\Phi_A=\frac1\pi\int_AF^2dm$. Let $e_k=z^k/\sqrt{k!}$ and $a_{kl}=\frac1\pi\int_Ae_k\bar e_le^{-|z|^2}dm$. For the partial sum $f_n=\sum_{k\le n}\xi_ke_k$ we have $\Phi_A(f_n)=\sum_{k,l\le n}a_{kl}\xi_k\bar\xi_l$, and the matrix $(a_{kl})_{k,l\le n}$ has eigenvalues $\lambda_i\in[0,1]$, because the $e_k$ are orthonormal for $\frac1\pi e^{-|z|^2}dm$, and trace at most $\frac1\pi\int_A\sum|e_k|^2e^{-|z|^2}dm=|A|/\pi$. So $\Phi_A(f_n)=\sum\lambda_i|\eta_i|^2$ with independent standard complex Gaussian $\eta_i$, and $\mathbb Ee^{\Phi_A(f_n)/2}=\prod(1-\lambda_i/2)^{-1}\le e^{\sum\lambda_i}\le e^{|A|/\pi}$, since $-\log(1-x/2)\le x$ on $[0,1]$. By Fatou $\mathbb Ee^{\Phi_A/2}\le e^{|A|/\pi}$.

By (2) and subharmonicity $F(z)^2=|f_z(0)|^2\le\frac1\pi\int_{|\zeta|<1}|f_z|^2dm\le e\,\Phi_{B(z,1)}$, so $H_j^2\le e\,\Phi_{B(c_j,5)}$. A point lies in at most $121$ of the discs $B(c_j,5)$. With $A=\bigcup_{j\in T}B(c_j,5)$, $|A|\le25\pi|T|$, we get $c_2\sum_TH_j^2\le\frac12\Phi_A$. The last claim is Markov's inequality. $\square$

**Lemma 3 (small values at separated points).** If $|y_i-y_k|\ge6$ for $i\ne k$, $1\le i,k\le n$, then $(\xi_0(y_i))_i$ and $(\xi_1(y_i))_i$ have densities on $\mathbb C^n$ bounded by $(2/\pi)^n$. Hence $\mathbb P\{F(y_i)\le\varepsilon_i\ \forall i\}\le\prod2\varepsilon_i^2$, and the same for $b$.

*Proof.* These are centred circular complex Gaussian vectors with variances 1. From $\mathbb Ef(w)\overline{f(w')}=e^{w\bar w'}$ and its derivatives, with $d=|w-w'|$: $|\mathbb E\xi_0(w)\bar\xi_0(w')|=e^{-d^2/2}$ and $|\mathbb E\xi_1(w)\bar\xi_1(w')|=|1-d^2|e^{-d^2/2}\le5e^{-d^2/4}$. For fixed $i$ at most $(2\ell+3)^2$ of the points satisfy $6\ell\le|y_i-y_k|<6(\ell+1)$, so $\sum_{k\ne i}|\mathrm{cov}|\le\sum_{\ell\ge1}(2\ell+3)^25e^{-9\ell^2}<\frac12$. By Gershgorin the covariance matrix has all eigenvalues $\ge\frac12$, so its determinant is $\ge2^{-n}$ and the density is $\le\pi^{-n}2^n$. $\square$

Call two cells *congruent* if their indices are congruent mod 9 in both coordinates (81 classes). Points of $3Q_j$ and $3Q_{j'}$, $j\ne j'$ congruent, have distance at least $6$.

**Lemma 4 (segments).** Let $T$ be a set of $n$ pairwise congruent cells, $\ell_j\subset3Q_j$ a segment of length 3 for each $j\in T$, $g\in\{F,b\}$, $0<\varepsilon\le1\le\lambda$. Then
$$\mathbb P\{H_j\le\lambda\text{ and }\min_{\ell_j}g\le\varepsilon\ \ \forall j\in T\}\le(C_4\lambda^2\varepsilon)^n .$$

*Proof.* Choose on $\ell_j$ at most $5/\varepsilon$ points such that every point of $\ell_j$ is within $\varepsilon$ of one of them. On the event, Lemma 1 gives for each $j$ a chosen point $y_j$ with $g(y_j)\le(1+C_1\lambda)\varepsilon$. By the union bound and Lemma 3 the probability is at most $(5/\varepsilon)^n\,(2(1+C_1\lambda)^2\varepsilon^2)^n$. $\square$

(A point where $\nabla U=0$ is a condition of codimension 2; on a fixed segment it costs a factor $\varepsilon$. This is the whole gain.)

## 2. Good cells and wild cells

For $\sigma\in\{1,i,-1,-i\}$ and $\frac12\le t\le\frac32$ let $\ell_j^\sigma(t)=\{c_j+\sigma(t+iy):|y|\le\frac32\}$: the segment in $3Q_j$ perpendicular to $\sigma$ at distance $t$ from $c_j$.

*Definitions.* Let $\lambda\ge1$, $0<s\le\frac12$. The cell $j$ is **good** if $H_j\le\lambda$ and $\int_{1/2}^{3/2}\min_{\ell_j^\sigma(t)}b\;dt\ge s$ for all four $\sigma$. Let $V\ge1$. The cell $j$ is **wild** if $H_j>e^{V/4}$ or $\min_{\ell_j^\sigma(1)}F\le e^{-V}$ for some $\sigma$. (These are measurable events.)

**Lemma 5.** (a) Let $j$ be good and let $\beta\subset3Q_j$ be a compact piece of a gradient curve with one end in $\overline{Q_j}$ and the other on $\partial(3Q_j)$. Then $U$ changes along $\beta$ by at least $s/\lambda$.
(b) If $j$ is not wild, then $U\le V/4$ on $3Q_j$, and no path in $3Q_j\cap\{U\le-V\}$ joins $\overline{Q_j}$ to $\partial(3Q_j)$.

*Proof.* (a) On a gradient curve $\frac{dU}{d\tau}=-|\nabla U|^2$ and $|\frac{dZ}{d\tau}|=|\nabla U|$, so the change of $U$ is $\int_\beta|\nabla U||dz|=\int_\beta\frac bF|dz|\ge\frac1\lambda\int_\beta b|dz|$. For some $\sigma$ the function $x=\mathrm{Re}(\bar\sigma(z-c_j))$ is $\frac32$ at one end and $\le\frac12$ at the other. Hence $\int_\beta b|dz|\ge\int_\beta b|dx|\ge\int_{1/2}^{3/2}\min_{\ell_j^\sigma(t)}b\,dt\ge s$: for each $t$ the arc has a point on $\ell_j^\sigma(t)$, and $\int_\beta b|dx|=\int\sum_{p\in\beta,x(p)=t}b(p)\,dt$.
(b) The first claim is the definition of $H_j$. Such a path meets $\ell_j^\sigma(1)$ for some $\sigma$, at a point with $F\le e^{-V}$. $\square$

**Lemma 6.** (a) For every $q\in(0,1)$ there are $\lambda,s$ such that $\mathbb P\{\text{no cell of }T\text{ is good}\}\le q^{|T|}$ for every finite set $T$ of cells.
(b) $\mathbb P\{\text{all cells of }T\text{ are wild}\}\le(C_6e^{-c_6V})^{|T|}$ for every finite $T$ and $V\ge1$.

*Proof.* (a) Let $T_1=\{j\in T:H_j>\lambda\}$, $T_2=T\setminus T_1$. We sum over the at most $2^{|T|}$ possibilities for $T_1$. One of the two sets has at least $|T|/2$ elements. If it is $T_1$, Lemma 2 gives the bound $e^{(25-c_2\lambda^2)|T|/2}$ (for $c_2\lambda^2\ge25$). If it is $T_2$, choose $n\ge|T_2|/81\ge|T|/162$ congruent cells in $T_2$. For each of them there is $\sigma$ with $\int\min_{\ell_j^\sigma(t)}b\,dt<s$, so $\min_{\ell_j^\sigma(t)}b\le2s$ on a set of $t$ of measure at least $\frac12$. Therefore the indicator of the event is at most
$$\prod_j2\sum_\sigma\int_{1/2}^{3/2}\mathbf 1\{H_j\le\lambda,\ \min_{\ell_j^\sigma(t_j)}b\le2s\}\,dt_j .$$
Expand the product, take expectations and use Lemma 4 for fixed $\sigma_j,t_j$: the probability is at most $(16C_4\lambda^2s)^n$. Choose first $\lambda$ with $e^{(25-c_2\lambda^2)/2}\le q/2$ and then $s$ with $(16C_4\lambda^2s)^{1/162}\le q/2$. The total is at most $2^{|T|}(q/2)^{|T|}$.
(b) The same division, with $\lambda=e^{V/4}$. The first case gives $e^{(25-c_2e^{V/2})|T|/2}$. In the second case each of the $n\ge|T|/162$ congruent cells has a $\sigma$ (4 choices) with $\min_{\ell_j^\sigma(1)}F\le e^{-V}$, and Lemma 4 gives $(4C_4e^{V/2}e^{-V})^n$. If one of the bases exceeds 1, then $V\le C$, and the claim is trivial for large $C_6$. $\square$

## 3. Blocks

Let $R\ge60$ be a multiple of 12. For $J\in\mathbb Z^2$ let $\mathbf Q_J=R(J+[0,1)^2)$ with centre $C_J$, $S_J(\rho)=\{z:\|z-C_J\|_\infty\le\rho\}$, so $\overline{\mathbf Q_J}=S_J(\frac R2)$, and let $\mathbf T_J=S_J(\frac{3R}2)$. It is a union of the closures of $9R^2$ cells ("the cells of $\mathbf T_J$").

*Definition.* The block $J$ is **bad** if
(B1) some cell of $\mathbf T_J$ is wild, or
(B2) there is a connected set $\mathcal V$ of cells of $\mathbf T_J$ with $|\mathcal V|\ge R/6$, at least half of which are not good.

**Lemma 7 (deterministic).** Let $R\ge216V\lambda/s$. Let $z\in\overline{\mathbf Q_J}$, $o\notin\mathbf T_J$, and suppose that there are a point $q$ and gradient arcs from $z$ to $q$ and from $q$ to $o$. Then $J$ is bad.

*Proof.* Write $\nu(\cdot)=\|\cdot-C_J\|_\infty$. If $\nu(q)>R$, the arc from $z$ to $q$ joins $\{\nu\le\frac R2\}$ to $\{\nu>R\}$; put $\rho_0=\frac R2$. If $\nu(q)\le R$, the arc from $q$ to $o$ joins $\{\nu\le R\}$ to $\{\nu>\frac{3R}2\}$; put $\rho_0=R$. Parametrize the arc in question by a continuous injective map $\beta:[0,1]\to\mathbb C$ such that $\beta((0,1))$ is a piece of a gradient curve. Let $b$ be the first time with $\nu(\beta(b))=\rho_0+\frac R2$ and $a<b$ the last time before $b$ with $\nu(\beta(a))=\rho_0$. Let $b'\in(a,b)$ be the first time after $a$ with $\nu(\beta(b'))=\rho_0+\frac R3$ and $a'\in(a,b')$ the last time before $b'$ with $\nu(\beta(a'))=\rho_0+\frac R6$. So $\rho_0\le\nu\circ\beta\le\rho_0+\frac R2$ on $[a,b]$ and $\rho_0+\frac R6\le\nu\circ\beta\le\rho_0+\frac R3$ on $[a',b']$. Let $\beta''=\beta([a',b'])$. This is a compact piece of a gradient curve, since $0<a'<b'<1$. All cells that meet $\beta''$ are cells of $\mathbf T_J$, because $\rho_0+\frac R3+1\le\frac{3R}2$.

Assume that (B1) fails. $U$ is monotone along $\beta$. Let $z_2$ be the end of $\beta''$ with the smaller value of $U$. If $U(z_2)\le-V$, then the part of $\beta([a,b])$ beyond $z_2$ (from $b'$ to $b$ or from $a'$ back to $a$) lies in $\{U\le-V\}$, starts at $z_2$ and reaches a point at $\|\cdot\|_\infty$-distance at least $\frac R6\ge10$ from $z_2$. So it contains a path in $3Q_j\cap\{U\le-V\}$ from $\overline{Q_j}$ to $\partial(3Q_j)$, where $Q_j\ni z_2$. By Lemma 5(b) the cell $j$ is wild, a contradiction. Hence $U>-V$ on $\beta''$. Also $U\le V/4$ there. So $U$ changes along $\beta''$ by at most $2V$.

Let $\mathcal V$ be the set of cells that meet $\beta''$. It is connected by (4), and $|\mathcal V|\ge\frac R6$, because $\nu$ takes on $\beta''$ all values of an interval of length $\frac R6$ and oscillates by at most 1 on a cell. Let $j\in\mathcal V$ be good. As $\beta''$ has $\|\cdot\|_\infty$-diameter at least $\frac R6>3$, it is not contained in $3Q_j$; so it has a sub-arc $\beta_j\subset3Q_j$ from $\overline{Q_j}$ to $\partial(3Q_j)$ which lies in the interior of $3Q_j$ except for its last point. $U$ changes along $\beta_j$ by at least $s/\lambda$. For indices that are congruent mod 3 the interiors of the squares $3Q_j$ are disjoint, so these sub-arcs do not overlap. Hence each of the 9 classes mod 3 contains at most $2V\lambda/s$ good cells of $\mathcal V$, and altogether there are at most $18V\lambda/s\le\frac R{12}\le\frac12|\mathcal V|$. This is (B2). $\square$

**Lemma 8.** For every $\delta\in(0,1)$ one can choose $\lambda,s,V,R$ with $R\ge216V\lambda/s$ such that $\mathbb P\{\text{all blocks of }S\text{ are bad}\}\le\delta^{|S|}$ for every finite $S\subset\mathbb Z^2$.

*Proof.* Take $\lambda,s$ from Lemma 6(a) for $q=2^{-18}$, and $V=V(R)=\frac3{c_6}\log R$. For large $R$ the condition on $R$ holds. Choose $S'\subset S$ with $|S'|\ge|S|/9$ and all indices congruent mod 3; then the sets of cells of $\mathbf T_J$, $J\in S'$, are disjoint. Let $S_1\subset S'$ be the set of $J$ with (B1), and $S_2=S'\setminus S_1$, where (B2) holds; sum over the at most $2^{|S'|}$ possibilities.
If $|S_1|\ge|S'|/2$: choose a wild cell for each $J\in S_1$; by the union bound and Lemma 6(b) the probability is at most $(9R^2C_6R^{-3})^{|S_1|}=(9C_6/R)^{|S_1|}$.
If $|S_2|\ge|S'|/2$: for each $J\in S_2$ choose $\mathcal V_J$ (first a cell, then by (3) one of at most $64^m$ sets of size $m$) and in it a subset of at least $m/2$ cells which are not good (at most $2^m$ choices). All these cells are different for different $J$, so Lemma 6(a) applied to their union gives at most
$$\prod_{J\in S_2}\ \sum_{m\ge R/6}9R^2\,64^m\,2^m\,q^{m/2}=\Big(\sum_{m\ge R/6}9R^2\,4^{-m}\Big)^{|S_2|}\le(12R^24^{-R/6})^{|S_2|}.$$
Let $\varepsilon(R)$ be the larger of the two bases; $\varepsilon(R)\to0$ as $R\to\infty$. If $2\varepsilon(R)^{1/2}\le1$, the probability is at most $2^{|S'|}\varepsilon(R)^{|S'|/2}\le\big(2\varepsilon(R)^{1/2}\big)^{|S|/9}$. Take $R$ so large that $(2\varepsilon(R)^{1/2})^{1/9}\le\delta$. $\square$

## 4. Proof of Theorem 3

**Lemma 9 (zeros).** Let $n_j$ be the number of zeros of $f$ in $Q_j$. Then $\mathbb E\exp(c_9\sum_{j\in T}n_j)\le C_9^{|T|}$ for every finite set $T$ of cells.

*Proof.* Let $w=c_j$; a.s. $f_w(0)=\xi_0(c_j)\ne0$. The zeros in $Q_j$ correspond to zeros $a$ of $f_w$ with $|a|\le1$. By Jensen's formula
$$n_j\log4\le\sum_{|a|<4}\log\frac4{|a|}=\frac1{2\pi}\int_0^{2\pi}\log|f_w(4e^{i\theta})|d\theta-\log|f_w(0)|\le\log H_j+8+\log\frac1{F(c_j)},$$
so $n_j\le8+\log^+H_j+\log^+\frac1{F(c_j)}$. By the Cauchy–Schwarz inequality it suffices to bound $\mathbb E\exp(2c_9\sum\log^+H_j)$ and $\mathbb E\exp(2c_9\sum\log^+\frac1{F(c_j)})$. For $c_9\le c_2$ the first is at most $e^{25|T|}$ by Lemma 2, as $2\log^+x\le x^2$. For the second, divide $T$ into the 81 congruence classes and use Hölder's inequality with $162c_9\le1$. For a set $T'$ of congruent cells, by Lemma 3,
$$\mathbb E\prod_{j\in T'}\max\Big(1,\frac1{|\xi_0(c_j)|}\Big)\le\sum_{T''\subset T'}\Big(\frac2\pi\int_{|u|<1}\frac{dm(u)}{|u|}\Big)^{|T''|}=\sum_{T''\subset T'}4^{|T''|}=5^{|T'|}.\qquad\square$$

*Proof of Theorem 3.* Fix $\lambda,s,V,R$ from Lemma 8 with $\delta=2^{-9}$; these are now absolute constants. Let $K$ be a set as in the definition of $\mathcal K_N$, let $\mathcal C$ be the set of cells that meet $K$ and $\mathcal D$ the set of $J$ with $\mathbf Q_J\cap K\ne\emptyset$. Both are finite and connected by (4). $\mathcal D$ contains $0$, as $[0,1]^2\subset\mathbf Q_0$; $\mathcal C$ contains one of the four cells that meet $[0,1]^2$; and $|\mathcal C|\le R^2|\mathcal D|$.

*Many cells.* Let $J\in\mathcal D$ with $o\notin\mathbf T_J$, and $z\in K\cap\mathbf Q_J$. By (K3) and Lemma 7 the block $J$ is bad. The point $o$ lies in at most 16 of the sets $\mathbf T_J$. So $\mathcal D$ is a connected set of blocks that contains $0$, and all but at most 16 of its elements are bad. By (3) and Lemma 8, for $m_0\ge1$ (the last factor is $\ge1$ for $m\le16$),
$$\mathbb P^*\{\exists K:\ |\mathcal D|\ge m_0\}\le\sum_{m\ge m_0}64^m2^m\,2^{-9(m-16)}=2^{144}\sum_{m\ge m_0}4^{-m}\le C4^{-m_0}. \tag{5}$$

*Few cells, many zeros.* We have $N\le\sum_{j\in\mathcal C}n_j$. By (3) and Lemma 9 the probability that there is a connected set $\mathcal C$ of at most $c_1N$ cells which contains one of four given cells and has $\sum_{\mathcal C}n_j\ge N$ is at most $\sum_{1\le m\le c_1N}4\cdot64^mC_9^me^{-c_9N}\le Ce^{-c_9N/2}$, if $c_1$ is small enough.

On $\mathcal K_N$ either $|\mathcal C|\le c_1N$ and the second event occurs, or $|\mathcal D|\ge c_1N/R^2$. So $\mathbb P^*(\mathcal K_N)\le Ce^{-c_9N/2}+C4^{-c_1N/R^2}$. $\square$

*Remarks.* (i) (5) is a stronger statement: the number of unit squares that meet a set $K$ with (K1), (K3) has an exponential tail, zeros or not. (ii) The number 2 of arcs in (K3) can be replaced by any fixed number $k$ (divide the annulus into $k$ annuli); it cannot be unbounded, see 7.1. (iii) The arcs need not be contained in $K$; this was not used. (iv) Up to the logarithm (5) is sharp: on the event $\mathcal E_L$ of Section 6 a set $K$ with (K1), (K3) meets about $L\sqrt{\log L}$ cells.

## 5. Theorem 1 and the upper bound in Theorem 2

**Theorem 1.** By stationarity let $z=0$. Almost surely $0\in B(a)$ for a zero $a$, $0\ne a$, and Fact 4 holds. Let $N_0\ge N$ and let $B(b_1),\dots,B(b_N)$ be different neighbours of $B(a)$. By Fact 4 there are saddles $s_i$ and gradient curves $\gamma_i$, $\gamma_i'$ that start at $s_i$ and terminate at $a$ and at $b_i$, respectively. Let $\gamma_0$ be the piece of the gradient curve through $0$ from $0$ to $a$, and $K=\bar\gamma_0\cup\bigcup_i(\bar\gamma_i\cup\bar\gamma_i')$. $K$ is compact and connected: $\bar\gamma_0$ and all $\bar\gamma_i$ contain $a$, and $\bar\gamma_i\cap\bar\gamma_i'\ni s_i$. It contains $0$ and the $N+1$ zeros $a,b_i$. (K3) holds with $o=a$: for $z\in\bar\gamma_0\cup\bar\gamma_i$ take $q=z$ and the arc from $z$ to $a$; for $z\in\bar\gamma_i'$ take $q=s_i$, the arc of $\bar\gamma_i'$ from $z$ to $s_i$, and $\bar\gamma_i$. So $\{N_0\ge N\}\subset\mathcal K_N$ up to a null set, and Theorem 3 gives the claim. $\square$

**Theorem 2, upper bound.** Let $p\in[0,1)^2$ be a local maximum with $M(p)\ge m$. By Fact 4 there are $m$ different zeros $a_i$ and gradient curves $\gamma_i$ that start at $p$ and terminate at $a_i$. $K=\bigcup_{i\le m}\bar\gamma_i$ has the properties (K1)–(K3) with $N=m$, $o=p$ (take $q=z$ and the arc from $z$ to $p$). Let $G\supset\mathcal K_m$ be measurable with $\mathbb P(G)=\mathbb P^*(\mathcal K_m)$, and let $X$ be the number of local maxima in $[0,1)^2$. By Fact 6 and the Cauchy–Schwarz inequality
$$\mathbf P^0\{M\ge m\}\le3\pi\,\mathbb E[X\mathbf 1_G]\le3\pi(\mathbb EX^2)^{1/2}\,\mathbb P^*(\mathcal K_m)^{1/2}\le Ce^{-cm}.\qquad\square$$

## 6. Proposition 4 and the lower bound in Theorem 2

**Proposition 4** ($|\cdot|$ is outer measure; if $M(p)=\infty$ there is nothing to prove)**.** Let $z\in A(p)\cap B(a)$. The gradient curve of $z$ starts at $p$, terminates at $a$ and lies in $B(a)$; hence $p\in\overline{B(a)}$. So, up to a null set, $A(p)$ is contained in the union of the $M(p)$ basins whose closure contains $p$. Each has area $\pi$. $\square$

**Lower bound.** Let $L$ be large, $r=\sqrt{\log L}\ge2$, $D=[-L,L]\times[-r,r]$, $\Omega=[-\frac L2,\frac L2]\times[-\frac r2,\frac r2]$, $\alpha=1-L^{-2}$ and $h(\zeta)=e^{\alpha\zeta^2/2}$. Let $w_0=\frac{1+i}2$ and
$$\mathcal E_L=\{|f_{w_0}(\zeta)-h(\zeta)|e^{-|\zeta|^2/2}\le L^{-5}\ \text{ for all }\zeta\in D\}.$$

*Step 1: on $\mathcal E_L$ there is a local maximum $p\in[0,1)^2$ with $|A(p)|\ge L\sqrt{\log L}$.* With $\zeta=x+iy$,
$$U_h:=\log|h|-\tfrac12|\zeta|^2=-\tfrac{x^2}{2L^2}-\big(1-\tfrac1{2L^2}\big)y^2\ge-\tfrac12-\log L\quad\text{on }D .$$
So $\phi=(f_{w_0}-h)/h$ is analytic with $|\phi|\le e^{1/2}L^{-4}\le2L^{-4}$ on $D$, and $|\phi'|\le2L^{-4}$, $|\phi''|\le4L^{-4}$ on $\Omega$ by Cauchy's estimates on discs of radius 1. By Fact 1 $u(\zeta):=U(w_0+\zeta)=U_h(\zeta)+\log|1+\phi(\zeta)|$. The gradient of $\log|1+\phi|$ has length $|\phi'/(1+\phi)|\le4L^{-4}$, and its Hessian has the eigenvalues $\pm|(\phi'/(1+\phi))'|$, at most $10L^{-4}$ in modulus. Therefore on $\Omega$, for large $L$,
$$\nabla u=\big(-\tfrac x{L^2},-(2-\tfrac1{L^2})y\big)+E,\quad|E|\le4L^{-4},\qquad\mathrm{Hess}\,u\le-\tfrac1{2L^2}\mathrm{Id}.$$
On $\partial\Omega$ the vector $\nabla u$ points strictly into $\Omega$, because $\frac1{2L}>4L^{-4}$ and $(2-L^{-2})\frac r2>4L^{-4}$. So $\Omega$ is invariant under the flow $\dot\zeta=\nabla u(\zeta)$; along it $\frac d{dt}|\nabla u|^2=2\langle\mathrm{Hess}\,u\nabla u,\nabla u\rangle\le-L^{-2}|\nabla u|^2$, so every trajectory in $\Omega$ converges to a critical point. There is exactly one critical point $p'$ in $\Omega$, since $u$ is strictly concave there, and it is a local maximum. In other words, for every $\zeta\in\Omega\setminus\{p'\}$ the gradient curve through $w_0+\zeta$ starts at $p=w_0+p'$. ($f$ has no zeros in $w_0+\Omega$.) So $|A(p)|\ge|\Omega|=Lr$. Finally $\nabla u(p')=0$ gives $|\mathrm{Re}\,p'|\le4L^{-2}$, $|\mathrm{Im}\,p'|\le4L^{-4}$, so $p\in[0,1)^2$.

*Step 2: $\mathbb P(\mathcal E_L)\ge\exp(-CL(\log L)^{3/2})$.* $f_{w_0}$ has the law of $f$. Let $h=\sum h_ke_k$; then $\|h\|^2:=\sum|h_k|^2=\frac1\pi\int e^{2U_h}dm=(1-\alpha^2)^{-1/2}\le L$. For a set $B$ of sequences with $B=-B$, the change of variables $\xi\mapsto\xi+h$ gives
$$\mathbb P\{\xi-h\in B\}=e^{-\|h\|^2}\mathbb E\big[\mathbf 1_B(\xi)e^{-2\mathrm{Re}\langle\xi,h\rangle}\big]=e^{-\|h\|^2}\mathbb E\big[\mathbf 1_B(\xi)\cosh(2\mathrm{Re}\langle\xi,h\rangle)\big]\ge e^{-\|h\|^2}\mathbb P\{\xi\in B\}.$$
So $\mathbb P(\mathcal E_L)\ge e^{-L}\,\mathbb P\{F\le L^{-5}\text{ on }D\}$.

Cover $D$ by the discs $B(\kappa_i,2r)$, $\kappa_i=ir$, $i\in\mathbb Z$, $|i|\le L/r+1$; their number is $n_D\le4L/r$. Let $K=\lceil8e^5r^2\rceil$ and $\varepsilon'=L^{-5}/(2\sqrt{K+1})$. Suppose that for all $i$
$$|\xi_k(\kappa_i)|\le\varepsilon'\ (k\le K),\qquad|\xi_k(\kappa_i)|\le2^{k/2}\ (k>K). \tag{6}$$
Then for $|\zeta|\le2r$, by (2), the Cauchy–Schwarz inequality and $k!\ge(k/e)^k$,
$$F(\kappa_i+\zeta)\le\varepsilon'\sqrt{K+1}+\sum_{k>K}\Big(\frac{8er^2}k\Big)^{k/2}\le\tfrac12L^{-5}+\sum_{k>K}e^{-2k}\le L^{-5}.$$
The variables $\sqrt2\,\mathrm{Re}\,\xi_k(\kappa_i)$, $\sqrt2\,\mathrm{Im}\,\xi_k(\kappa_i)$ are jointly Gaussian, centred, with variance 1, and (6) holds if they are at most $\varepsilon'$, respectively $2^{k/2}$, in modulus. By Šidák's inequality ($\mathbb P\{|X_i|\le a_i\ \forall i\}\ge\prod\mathbb P\{|X_i|\le a_i\}$ for every centred Gaussian vector; pass to the limit for countably many variables) and $\mathbb P\{|X|\le a\}\ge a/3$ for $a\le1$, $\mathbb P\{|X|>a\}\le2e^{-a^2/2}$,
$$\mathbb P\{(6)\ \forall i\}\ge\Big[\big(\tfrac{\varepsilon'}3\big)^{2(K+1)}\cdot\tfrac12\Big]^{n_D}\ge\exp\big(-C\tfrac Lr\,r^2\log L\big)=\exp(-CL(\log L)^{3/2}).$$

*Step 3.* For $m\ge m_0$ let $L=8m/\sqrt{\log m}$. Then $\frac12\log m\le\log L\le2\log m$, so $L\sqrt{\log L}\ge\pi m$ and $L(\log L)^{3/2}\le Cm\log m$. By Fact 3 the hypotheses of Proposition 4 hold almost surely, so on $\mathcal E_L$ a.s. $M(p)\ge|A(p)|/\pi\ge m$ for some local maximum $p\in[0,1)^2$. Hence $\mathbf P^0\{M\ge m\}\ge3\pi\,\mathbb P(\mathcal E_L)\ge e^{-Cm\log m}$. For $2\le m<m_0$ use $\mathbf P^0\{M\ge m\}\ge\mathbf P^0\{M\ge m_0\}>0$ and enlarge $C$. $\square$

## 7. Checks

**7.1 Special and degenerate cases.**
* *The hypothesis (K3) is needed.* Without it take a large square: $\mathbb P^*=1$ for every $N$. If a finite but unbounded number of arcs is allowed, the probability is again 1: a generic path between two zeros crosses finitely many boundary curves, so any two basins are joined by a finite sequence of neighbours, and neighbours are joined through a saddle (Fact 4). So the bounded number of arcs is the point of the statement, and it is used exactly once, in Lemma 7.
* *$f=e^{\alpha z^2/2}$, $0<\alpha<1$.* No zeros, $A(0)=\mathbb C\setminus\{0\}$: a set $K$ with (K1), (K3) can meet any number of cells without a zero. Therefore Section 4 counts cells first and zeros afterwards. For $\alpha=1$ the maximum degenerates to the real line and $|A(p)|=0$ for each $p$; so $\alpha<1$ is necessary in Section 6, and $1-\alpha=L^{-2}$ is the size for which $U$ is still $O(\log L)$ on the strip.
* *$f=z^m-c$.* The maximum at $0$ (for $m\ge3$) has $M=m$ by symmetry, in agreement with Proposition 4.
* *Degenerate events.* Lemmas 5 and 7 and Proposition 4 hold for each fixed $f$. Multiple zeros, degenerate critical points, arcs that end at a zero or at a critical point are allowed in Theorem 3: $\beta''$ in Lemma 7 is always a compact piece in the interior of a gradient curve.
* *Constants.* Order of choice: $q=2^{-18}\to\lambda\to s\to\delta=2^{-9}\to R$, $V=\frac3{c_6}\log R\to c_1$. No constant depends on $N$, $K$ or $m$.

**7.2 Numerical test** (small; it is not used in the proofs). Six samples of $f$ (degree 170, $|z|\le8.5$; statistics in $|z|<5$; saddles joined to zeros and maxima by integration of the flow): intensities times $\pi$: zeros $0.99$, saddles $1.31$ (expected $\frac43$), local maxima $0.31$ (expected $\frac13$); $N$ between 1 and 4 with mean $2.61$; $M$ between 3 and 15 with mean $8.7$. For $f=e^{\alpha z^2/2}+\epsilon\cdot$(sample) with $\alpha=0.97$ and $\epsilon=0.02$, $0.002$ there is exactly one local maximum $p$ on the ridge ($|x|<6$), $M(p)=41$ and $44$, and $|A(p)\cap\{|z|<7.6\}|/\pi=28$ and $33$, as Proposition 4 requires.

## 8. Sources and literature

*Checked in the source.* [NSV] (arXiv:math/0510654v3): Lemmas 2.4–2.6 and 3.1, Theorem 1.2 (basins bounded by finitely many gradient curves, area $\pi$, covering up to measure 0) as quoted. The long gradient curve theorem (Theorem 1.4) is not used here. Gass–Stecconi (arXiv:2305.17586v2), Theorem 1.1: if $G:\mathcal U\subset\mathbb R^d\to\mathbb R^d$ is a Gaussian field with $C^p$ paths and $(\partial^\alpha G(x))_{|\alpha|\le p-1}$ is nondegenerate for every $x$, then $\mathbb E\,\#(\{G=0\}\cap K)^p<\infty$ for compact $K$. For $d=p=2$, $G=f'-\bar zf$: in the coordinates of Fact 1 the values $G,\partial_zG,\partial_{\bar z}G$ at $w$ are, up to an invertible linear map, $\xi_1(w),\sqrt2\,\xi_2(w),-\xi_0(w)$, which are independent. So the hypothesis holds, and Fact 6 follows. Šidák's inequality: Z. Šidák, *Rectangular confidence regions for the means of multivariate normal distributions*, J. Amer. Statist. Assoc. 62 (1967), 626–633. Short proof: for a symmetric convex set $A$ and a centred Gaussian vector write $X=X_1v+Y$ with $Y$ independent of $X_1$; by Anderson's inequality $t\mapsto\mathbb P\{tv+Y\in A\}$ is even and nonincreasing in $|t|$, so by Chebyshev's association inequality $\mathbb P\{X\in A,|X_1|\le a\}\ge\mathbb P\{X\in A\}\,\mathbb P\{|X_1|\le a\}$; iterate.

*Literature (searched after the proofs had been saved at 23:46 PT).* [NSV] ask for the order of decay of $\mathbb P\{N_z>N\}$ (Question 12.4) and mention the tail of $M$ without a statement. Searches on the preprint server and on the web found no published result with an exponential bound for $N_z$ or $M$, or with a statement like Theorem 3. For the gravitational allocation of Poisson points only diameters and volumes of cells are treated in the papers that I saw (Chatterjee–Peled–Peres–Romik, Ann. of Math. 172 (2010) and Geom. Funct. Anal. 20 (2010)). A preprint of December 9, 2026 on the mean $\mathbb EN_z$ says that it asserts nothing about tails.

## 9. Disclosures

* The first command of this task printed the rules and, in the same output, a listing of the target folder; I saw file names only. I opened no file there except the statements file. I did not open the companion paper, the sheets, the constructor's text or its code.
* On Monday, December 21, 2026, about 23:58 PT, after the complete proofs had been saved, the third web search returned, as its first result, an excerpt of the progress log of the public web copy of this repository. I stopped the web search, did not open the result and deleted the local copy that the search tool had stored. The excerpt named earlier results of the project on related questions (among them an upper bound for the tail of $N_0$ with exponent $\sqrt N(\log N)^{3/2}$); it contained no part of a proof and nothing about the statements of this task. Nothing in Sections 1–6 was changed after it except the wording of the proof of Lemma 7 (choice of the times $a,a',b',b$), the end of the proof of Lemma 8 (choice of $R$), the parentheses before (5) and in Proposition 4, and remarks (ii)–(iv) of Section 4. The first two web searches and the searches on the preprint server showed nothing from this repository.
* The scripts of 7.2 are in /tmp only.
