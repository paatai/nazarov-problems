# Constructor C — `maximal-lower-bound`, round 2: $c_n(p)=p/(p-1)$ in every dimension

*Constructor C, round 2 (cross-talk allowed), 2026-12-06. Files: this note and `code_C/` (Python 3 with numpy, scipy, numba; index in §11). Nothing in this file has been audited or blindly reconstructed yet.*

**Tags.**
- **[proved]**: a complete proof is written in this file.
- **[conditional]**, **[numerical]**, **[failed]**: as in `ROLES.md`.
- Results imported from other files carry their status in `AUDIT.md`. Constructor A's Part I (M1) and Part II lemmas are audited; constructor B's Proposition 4.1 is not.

Notation:
- $M_S$ is the uncentered maximal operator over axis-parallel boxes in $\mathbb R^n$.
- $M$ is the uncentered Hardy–Littlewood maximal operator on $\mathbb R$.
- $c_n(p)=\inf\{\|M_Sf\|_p^p/\|f\|_p^p:\ 0\le f\in L^p(\mathbb R^n),\ f\ne0\}$.

---

## 0. Summary and claim ledger

**Main theorem (C8)** [proved]. For every $n\ge1$ and every $1<p<\infty$,
$$c_n(p)=\frac p{p-1}.$$
The same holds for the maximal operator over parallelepipeds with sides parallel to $n$ fixed independent vectors (Lemma 1.1). So the constant $(p/(p-1))^{1/p}$ in IJN Corollary 1 is sharp in every dimension. This supersedes $c_n(p)\le(p/(p-1))^{\lceil n/2\rceil}$ (constructor A, Corollary II.9), and the near-extremizers are finite unions of cubes.

The lower bound is classical (§2). I give **two independent proofs of the upper bound** $c_n(p)\le p/(p-1)$.

1. **Route (i): an $n$-dimensional Swiss cheese (§3–§7). Self-contained.**
   - Construction: $k$ levels. At level $i$, every surviving cell of side $\ell_i$ is cut into $m^n$ subcubes, and the subcubes whose index sum $a_1+\dots+a_n$ is $\equiv0\pmod m$ are removed.
   - Line property: every axis-parallel line through a cell meets exactly one removed subcube of that cell (a Latin-hypercube property). So every line sees the same relative loss $1/m$ as in one dimension.
   - `blind_reconstruction.md` treats the plane with the main-diagonal pattern and sketches this pattern for general $n$ (its §6). §4–§7 supply the proof for all $n$.
2. **Route (ii): constructor A's diagonal slabs plus the missing lemmas (§9).**
   - Lemma 9.2 states and proves the localization lemma (L$_n$): truncate $g(x_1+\dots+x_n)$ to a large cube. This is the step A left open.
   - Lemma 9.4 proves the $n$-dimensional hull estimate $T_n1_E\le(1+\eta_{m,n})M1_E$.
   - The route uses A's audited Part I and Lemmas II.5–II.6. Together these turn A's conditional claim A12 into a theorem.

**How the main difficulty, boxes of arbitrary aspect ratio, is handled.**
- *Route (i)* never compares $M_S$ with one-dimensional maximal functions. The counting lemma (Lemma 4.1) integrates along lines parallel to the **longest** side of the box $R$.
  - Along each line, every cell crossed completely loses exactly the fraction $1/m$ at each level. Only the two cells at the ends of the segment can deviate, together by at most $2\rho\ell_j$ per line at level $j$. Integrated over the cross-section, this costs at most $2\rho\ell_j|R|/w_{\max}(R)$.
  - Hence the density of $E$ in any box that meets an active level-$i$ hole is at most $D_i+\lambda_i/w_{\max}(R)$. Here $D_i=|E|/|E_i|$ is the density of $E$ inside the level-$i$ survivors, and $\lambda_i=2\rho\sum_{j>i}\ell_j$.
  - A box through a point $x$ of a hole either stays inside the hole (density $0$) or has $w_{\max}\ge d_H(x)$, the distance from $x$ to the boundary of the hole. So a box that is thin in one direction must be long in another, and arbitrarily thin boxes cost nothing.
  - On the bulk of every hole, $M_S\chi_E\le D_i(1+o(1))$, which is the one-dimensional value. On the boundary layers $M_S\chi_E\le1$, and these layers have negligible measure. Outside the unit cube, $M_S\chi_E\lesssim|E|\prod_j(1+\mathrm{dist}(x_j,[0,1]))^{-1}$, whose $p$-th power integrates to $O(|E|^p)=o(|E|)$.
- *Route (ii):* a box average of $g(\sum x_i)$ is the integral of $g$ against the law of $\sigma+\sum\lambda_iU_i$. Only $b=\max\lambda_i$ and the support length $\sum\lambda_i\le nb$ matter.
  - On the hull, $T_n\le(1+O(\log(mn)/m))M$. Everywhere else, $T_n\le nM$, and A's Part I makes the off-hull part negligible.

**Numerics in $n=3$** [numerical] (§10):
- Exact brute-force $M_S$ on pixelized Swiss cheeses, validated against product sets to $3\cdot10^{-11}$.
- No violation of the counting lemma in 68,135 boxes (49,590 of them in $n=3$; aspect ratios up to $10^3$), nor of the pointwise bounds at 2,840 points. At points well inside holes, $M_S\chi_E<D_i$.
- The 3D Swiss cheese beats the product set $E_1^3$ by a factor of 1.1–2.7 in total ratio ($p=1.5,2,3$). Its interior ratio is 7–38% above the one-dimensional Swiss cheese's interior ratio; the product's is 2.2–4.6 times the 1D value.
- For route (ii), the search maximum of $T_3/M$ on the hull falls from 1.32 to 1.02 as $m$ goes from 2 to 64. This is below the proven constants in every row.

**Smallest missing lemma: none for the main theorem.** Still open: (a) audits; (b) non-attainment for $n\ge2$ [conditional on constructor B's 1D Proposition 4.1]; (c) quantitative rates (§12).

### Claim ledger

| ID | Claim | Tag | Where |
|---|---|---|---|
| C1 | $c_n(p)\ge p/(p-1)$ (1D Lerner-type inequality plus slicing) | [proved] (classical; IJN Cor. 1) | Lemmas 2.1–2.2 |
| C2 | Parallelepiped families have the same constant as boxes | [proved] | Lemma 1.1 |
| C3 | Swiss cheese: nesting, line property, measures, hole decomposition | [proved] | Lemma 3.1 |
| C4 | Counting lemma for every box, every aspect ratio | [proved] | Lemma 4.1, Cor. 4.2 |
| C5 | Pointwise bounds (B0)–(B2) | [proved] | Prop. 5.1 |
| C6 | Integrated bounds (C1)–(C3) | [proved] | Prop. 6.1 |
| C7 | Explicit bound for $\lVert M_S\chi_E\rVert_p^p/\lvert E\rvert$ | [proved] | Thm 7.1 |
| C8 | **$c_n(p)=p/(p-1)$ for all $n\ge1$, $1<p<\infty$** | [proved] | Thm 7.2 |
| C9 | One sequence of sets is near-extremal for all $p$, uniformly on compact $p$-ranges | [proved] | Rem. 7.3 |
| C10 | The infimum is not attained for any $n\ge1$ | [conditional on constructor B, Prop. 4.1 (1D), unaudited] | Rem. 8.3 |
| C11 | Diagonal reduction $M_S[g(\sum x_i)]=T_ng(\sum x_i)$ | [proved] | Lemma 9.1 |
| C12 | (L$_n$): $c_n(p)\le\lVert T_ng\rVert_p^p/\lVert g\rVert_p^p$ for bounded compactly supported $g\ge0$ | [proved] | Lemma 9.2 |
| C13 | $Mg\le T_ng\le n\,Mg$ | [proved] | Lemma 9.3 |
| C14 | $T_n1_E\le(1+\eta_{m,n})M1_E$ on the hull of A's $E_{m,K}$, with $1+\eta_{m,n}=(1+\frac2m)(1+\frac1{2m})^{2+\log_2(mn)}$ | [proved; uses A's Lemmas I.5, II.5, II.6] | Lemma 9.4 |
| C15 | Second proof of $c_n(p)\le p/(p-1)$; A12 becomes a theorem | [proved; uses A's Thm I.8] | Thm 9.5 |
| C16 | Brute-force checks in $n=3$ | [numerical] | §10 |

---

## 1. Setting

- A **box** is $R=\prod_{j=1}^n[a_j,b_j]$ with $a_j<b_j$. Its side lengths are $w_j(R)=b_j-a_j$, and $w_{\max}(R)=\max_jw_j(R)$.
- $M_Sf(x)=\sup_{R\ni x}|R|^{-1}\int_R|f|$. Open or closed boxes give the same operator.
- For $f\in L^1_{\rm loc}$, $M_Sf$ is lower semicontinuous: if $x\in R$ and $|R|^{-1}\int_R|f|>t$, then a slightly enlarged box contains a neighbourhood of $x$ and still has average $>t$. In particular $M_Sf$ is Borel.

**Lemma 1.1 (parallelepipeds)** [proved]. Let $B\in GL_n(\mathbb R)$, and let $M_B$ be the maximal operator over the parallelepipeds $B(R)$, $R$ a box. These are exactly the parallelepipeds with sides parallel to the columns of $B$, up to translation. Then $M_Bf=(M_S(f\circ B))\circ B^{-1}$, and $\|M_Bf\|_p^p/\|f\|_p^p=\|M_S(f\circ B)\|_p^p/\|f\circ B\|_p^p$. Hence the best constant for $M_B$ is $c_n(p)$.

*Proof.* The average of $f$ over $B(R)$ equals the average of $f\circ B$ over $R$, and $x\in B(R)$ iff $B^{-1}x\in R$. Both $L^p$ norms change by the factor $|\det B|$. ∎

## 2. The lower bound (known)

**Lemma 2.1** [proved; classical, as in IJN]. For $0\le h\in L^p(\mathbb R)$: $\|Mh\|_p^p\ge\frac p{p-1}\|h\|_p^p$.

*Proof.* Fix $t>0$.
- The set $\{Mh>t\}$ is open, with finite measure by the weak-type $(p,p)$ bound. So it is a disjoint union of bounded open intervals $I=(\alpha,\beta)$.
- Since $\alpha\notin\{Mh>t\}$ and $\alpha\in[\alpha,\beta]$, we have $|I|^{-1}\int_Ih\le Mh(\alpha)\le t$.
- Summing over the intervals, and using $Mh\ge h$ a.e., gives $t|\{Mh>t\}|\ge\int_{\{Mh>t\}}h\ge\int_{\{h>t\}}h$.

Multiply by $pt^{p-2}$ and integrate over $t>0$: $\|Mh\|_p^p\ge p\int_0^\infty t^{p-2}\int_{\{h>t\}}h\,dt=\frac p{p-1}\|h\|_p^p$. ∎

**Lemma 2.2 (slicing)** [proved]. Let $0\le f\in L^p(\mathbb R^n)$ and write $x=(x_1,x')$. For a.e. $x'\in\mathbb R^{n-1}$ and every $x_1$: $M_Sf(x_1,x')\ge M[f(\cdot,x')](x_1)$. Consequently $\|M_Sf\|_p^p\ge\frac p{p-1}\|f\|_p^p$, and $c_n(p)\ge\frac p{p-1}$.

*Proof.*
1. For a compact interval $I$ with rational endpoints, let $F_I(y'):=\int_If(s,y')\,ds$. By Hölder and Fubini, $F_I\in L^1_{\rm loc}(\mathbb R^{n-1})$.
2. Let $x'$ be a common Lebesgue point of the countably many $F_I$ with $f(\cdot,x')\in L^p(\mathbb R)$. Almost every $x'$ qualifies.
3. Let $I\ni x_1$ be rational and let $Q'_\delta$ be the cube of side $\delta$ centred at $x'$. The box $I\times Q'_\delta$ contains $x$, and its average $|I|^{-1}|Q'_\delta|^{-1}\int_{Q'_\delta}F_I$ tends to $|I|^{-1}F_I(x')$ as $\delta\to0$.
4. Every compact interval $J\ni x_1$ is the limit of rational intervals $I_k\ni x_1$ with $|I_k\triangle J|\to0$. The averages of $f(\cdot,x')\in L^1_{\rm loc}$ converge along this sequence. This proves the pointwise inequality.
5. Integrate in $x_1$, apply Lemma 2.1, then integrate in $x'$. ∎

## 3. The $n$-dimensional Swiss cheese

**Parameters.**
- $n\ge1$; integers $m\ge2$, $k\ge1$, $N_1,\dots,N_k\ge1$; $\rho:=1/m$.
- Scales:
$$\ell_1=\frac1{N_1},\qquad g_i=\frac{\ell_i}m\quad(1\le i\le k),\qquad \ell_{i+1}=\frac{g_i}{N_{i+1}}\quad(1\le i<k).$$
- So $1/\ell_i=N_1m^{i-1}N_2\cdots N_i\in\mathbb N$, $\ell_i/g_i=m$ and $g_i/\ell_{i+1}=N_{i+1}\in\mathbb N$.

**Cells, subcubes, holes.**
- $Q_0=[0,1)^n$.
- A *level-$i$ cell* is $C=\prod_j[c_j\ell_i,(c_j+1)\ell_i)$ with $c\in\{0,\dots,1/\ell_i-1\}^n$. The level-$i$ cells tile $Q_0$.
- The *level-$i$ subcubes* of $C$ are $C(a)=\prod_j[c_j\ell_i+a_jg_i,\;c_j\ell_i+(a_j+1)g_i)$ for $a\in\{0,\dots,m-1\}^n$.
- The *hole set* of $C$ is
$$H(C)=\bigcup\{C(a):\ a_1+\dots+a_n\equiv0\ (\mathrm{mod}\ m)\}.$$
- $P_i:=\bigcup_CH(C)$, the union over all level-$i$ cells.
- $E_0=Q_0$, $E_i=E_{i-1}\setminus P_i$, and
$$E=E(n;m,k,N):=E_k,$$
a finite union of cubes.
- Set
$$D_i:=(1-\rho)^{k-i}\ \ (0\le i\le k),\qquad\lambda_i:=2\rho\sum_{j=i+1}^k\ell_j\ \ (\lambda_k=0),\qquad A_i:=P_i\cap E_{i-1}\ \ (1\le i\le k).$$
- *Convention:* for $i=k$, "level-$(k+1)$ cells" means level-$k$ subcubes.

**Lemma 3.1** [proved].
- (a) *(Nesting.)* Every level-$i$ cell and every level-$i$ subcube is a union of level-$(i+1)$ cells. For $i<j$, every level-$j$ cell lies in a single level-$i$ subcube. Hence $P_1,\dots,P_{i-1}$ and $E_{i-1}$ are unions of level-$i$ cells, and $P_i\cap C=H(C)$ for every level-$i$ cell $C$.
- (b) *(Line property.)* Let $C$ be a level-$i$ cell and $L$ an axis-parallel line meeting $C$. Then $L\cap H(C)$ is a single interval of length $g_i=\rho\,|L\cap C|$.
- (c) $|E_i|=(1-\rho)^i$. Hence $|E|=(1-\rho)^k=D_0$ and $D_i=|E|/|E_i|$.
- (d) $Q_0=E\sqcup A_1\sqcup\dots\sqcup A_k$, a disjoint union.
  - $A_i$ is the union of the sets $H(C)$ over the level-$i$ cells $C\subset E_{i-1}$, so it is a union of level-$i$ subcubes. These are the *active holes*.
  - $|A_i|=\rho(1-\rho)^{i-1}$, and $A_i\cap E=\emptyset$.

*Proof.*
- (a) A level-$i$ subcube has side $g_i=N_{i+1}\ell_{i+1}$ and corners on $\ell_{i+1}\mathbb Z^n$, so it is a union of level-$(i+1)$ cells. A level-$i$ cell is a union of level-$i$ subcubes. The second claim follows by induction on $j-i$. The remaining claims follow because $H(C)\subset C$ and cells of one level are disjoint.
- (b) Let $L=\{y+te_q:t\in\mathbb R\}$. The coordinates $y_j$, $j\ne q$, fix the indices $a_j$, $j\ne q$, of the subcubes that $L$ meets. Along $L$ the index $a_q$ runs through $0,\dots,m-1$, and exactly one value satisfies $a_q\equiv-\sum_{j\ne q}a_j\pmod m$.
- (c) By (a), $E_{i-1}$ is a union of level-$i$ cells $C$. Each loses $H(C)$, and $|H(C)|=\rho|C|$ by (b) and Fubini.
- (d) Each $x\in Q_0\setminus E$ lies in $A_i$ for the least $i$ with $x\in P_i$, and the $A_i$ are pairwise disjoint. Also $A_i\cap E\subset P_i\cap E_i=\emptyset$. The description of $A_i$ follows from (a), since a level-$i$ cell is either contained in $E_{i-1}$ or disjoint from it. Finally $|A_i|=\rho|E_{i-1}|$. ∎

## 4. The counting lemma (all boxes, all aspect ratios)

**Lemma 4.1** [proved]. Let $0\le i\le k$, let $G$ be a (possibly empty) union of level-$(i+1)$ cells, and put
$$A^{(i)}_G:=Q_0\setminus(G\cup P_{i+1}\cup\dots\cup P_k).$$
Then for every box $R$, with $R\cap Q_0=I_1\times\dots\times I_n$, and every direction $q\in\{1,\dots,n\}$,
$$|R\cap A^{(i)}_G|\ \le\ D_i\,\big|(R\cap Q_0)\setminus G\big|+\lambda_i\prod_{l\ne q}|I_l|.$$

*Proof.* Downward induction on $i$.

*Base case $i=k$.* Here $A^{(k)}_G=Q_0\setminus G$, $D_k=1$ and $\lambda_k=0$, so the inequality is an equality.

*Step from $i$ to $i-1$, where $1\le i\le k$.* Let $G$ be a union of level-$i$ cells and set $G':=G\cup P_i$.
1. By Lemma 3.1(a), $G'$ is a union of level-$(i+1)$ cells, and $A^{(i-1)}_G=A^{(i)}_{G'}$. With $J:=R\cap Q_0$, the induction hypothesis gives
$$|R\cap A^{(i-1)}_G|\le D_i\,|J\setminus(G\cup P_i)|+\lambda_i\prod_{l\ne q}|I_l|.\tag{4.1}$$
2. Write points as $(t,y)$, where $t$ is the $q$-th coordinate. By Fubini, $|J\setminus(G\cup P_i)|=\int_{\prod_{l\ne q}I_l}|\{t\in I_q:(t,y)\notin G\cup P_i\}|\,dy$.
3. Fix $y$. The line $L_y$ crosses consecutive level-$i$ cells in segments of length $\ell_i$, and each cell is either contained in $G$ or disjoint from it.
   - If a cell $C\not\subset G$ has its whole segment over $I_q$, that segment loses exactly $g_i=\rho\ell_i$ to $P_i$, by Lemma 3.1(a),(b).
   - At most two cells contain an endpoint of $I_q$. For each of them, the part $\sigma$ of the segment over $I_q$ satisfies $|\sigma\setminus P_i|\le|\sigma|\le(1-\rho)|\sigma|+\rho\ell_i$.
   - Summing over the cells,
$$|\{t\in I_q:(t,y)\notin G\cup P_i\}|\le(1-\rho)\,|\{t\in I_q:(t,y)\notin G\}|+2\rho\ell_i .$$
4. Integrating over $y$,
$$|J\setminus(G\cup P_i)|\le(1-\rho)\,|J\setminus G|+2\rho\ell_i\prod_{l\ne q}|I_l|.$$
5. Insert this into (4.1). Use $D_i(1-\rho)=D_{i-1}$, then $D_i\le1$ and $2\rho\ell_i+\lambda_i=\lambda_{i-1}$. ∎

**Corollary 4.2** [proved].
- (a) For every box $R$ and every $q$: $|R\cap E|\le|E|\,|R\cap Q_0|+\lambda_0\prod_{l\ne q}|I_l|$. In particular
$$\frac{|R\cap E|}{|R|}\le|E|\,\frac{|R\cap Q_0|}{|R|}+\frac{\lambda_0}{w_{\max}(R)}.$$
- (b) Let $S=\prod_j[s_j,s_j+g_i)$ be an active level-$i$ hole subcube ($1\le i\le k$), let $x\in S$, and let $d_H(x):=\min_j\min(x_j-s_j,\ s_j+g_i-x_j)$. Then for every box $R\ni x$,
$$\frac{|R\cap E|}{|R|}\le D_i+\frac{\lambda_i}{d_H(x)}.$$

*Proof.*
- (a) Take $i=0$ and $G=\emptyset$ in Lemma 4.1; then $A^{(0)}_\emptyset=E$. For the second form choose $q$ with $w_q=w_{\max}$ and use $|I_l|\le w_l$.
- (b) $S$ is a union of level-$(i+1)$ cells and $E\cap S=\emptyset$, so $E\subset A^{(i)}_S$.
  - If $R\subset S$, then $R\cap E=\emptyset$.
  - Otherwise $R$ contains a point $y\notin S$. Some $y_j\notin[s_j,s_j+g_i)$, so $w_j\ge|y_j-x_j|\ge d_H(x)$.
  - Lemma 4.1 with $q$ a longest side gives $|R\cap E|\le D_i|R|+\lambda_i|R|/w_{\max}(R)\le(D_i+\lambda_i/d_H(x))|R|$. ∎

*Remark.* The free choice of $q$ in Lemma 4.1 matters in (B2) below: there $q$ is the direction in which $x$ is farthest from $Q_0$, which need not be the longest side of $R$.

## 5. Pointwise bounds

**Proposition 5.1** [proved]. Let $X_j:=\mathrm{dist}(x_j,[0,1])$ and $W(x):=\prod_{j=1}^n(1+X_j)^{-1}$.
- (B0) $M_S\chi_E\le1$.
- (B1) On every active level-$i$ hole subcube $S$: $M_S\chi_E(x)\le\min\{1,\ D_i+\lambda_i/d_H(x)\}$.
- (B2) If $x\notin\overline{Q_0}$ and $\max_jX_j\ge r>0$, then $M_S\chi_E(x)\le\big(|E|+\lambda_0(1+\frac1r)\big)\,W(x)$.

*Proof.* (B1) is Corollary 4.2(b). For (B2), let $R\ni x$ meet $Q_0$; otherwise the average is $0$.
1. Each side $[a_j,b_j]$ contains $x_j$ and the interval $I_j$, which lies in $[0,1]$ and has length at most 1. So $w_j\ge|I_j|+X_j$ and $\frac{|I_j|}{w_j}\le\frac{|I_j|}{|I_j|+X_j}\le\frac1{1+X_j}$. Hence $|R\cap Q_0|/|R|\le W(x)$.
2. Choose $q$ with $X_q=\max_jX_j\ge r$ in the first form of Corollary 4.2(a). Since $w_q\ge X_q$,
$$\frac{\lambda_0\prod_{l\ne q}|I_l|}{|R|}=\frac{\lambda_0}{w_q}\prod_{l\ne q}\frac{|I_l|}{w_l}\le\lambda_0\,\frac{1+X_q}{w_q}\,W(x)\le\lambda_0\Big(1+\frac1{X_q}\Big)W(x)\le\lambda_0\Big(1+\frac1r\Big)W(x).\qquad ∎$$

## 6. Integrated bounds

Let $\varphi(x):=x\,(1+\log^+(1/x))$. It is nondecreasing on $(0,\infty)$ and $\varphi(x)\to0$ as $x\downarrow0$. Put
$$\theta_i:=4np\,D_i^{-p}\,\varphi(\lambda_i/g_i),\qquad\bar\theta:=\max_{1\le i\le k}\theta_i,\qquad K_{n,p}:=\Big(\frac{p+1}{p-1}\Big)^n-1 .$$

**Proposition 6.1** [proved]. Let $1<p<\infty$.
- (C1) For every active level-$i$ hole subcube $S$: $\int_S(M_S\chi_E)^p\le\big(D_i^p+4np\,\varphi(\lambda_i/g_i)\big)|S|=(1+\theta_i)D_i^p|S|$.
- (C2) $\int_{Q_0}(M_S\chi_E)^p\le|E|+(1+\bar\theta)\,(1-\rho)^{-p}\,\dfrac{|E|}{p-1}$.
- (C3) For $0<r_0\le1$: $\int_{\mathbb R^n\setminus Q_0}(M_S\chi_E)^p\le2n3^{n-1}r_0+\big(|E|+\lambda_0(1+\frac1{r_0})\big)^pK_{n,p}$.

*Proof of (C1).* Write $u=\lambda_i$, $g=g_i$, $D=D_i$, $d=d_H$, and $F=\min\{1,D+u/d\}$.
1. Since $D\le F\le1$, the mean value theorem gives $F^p-D^p\le p(F-D)\le p\min\{1,u/d\}$.
2. On $S$ we have $d\le g/2$, and $|\{x\in S:d(x)<t\}|\le2ntg^{n-1}$ (a union of $2n$ slabs).
3. If $u\ge g/2$: $\int_S\min\{1,u/d\}\le|S|\le4n\varphi(u/g)|S|$, because $\varphi(u/g)\ge\frac12$.
4. If $u<g/2$, by the layer-cake formula,
$$\int_S\min\{1,\tfrac ud\}\le|\{d<u\}|+u\int_0^{1/u}|\{u\le d<1/s\}|\,ds\le2nug^{n-1}+u\Big[\frac2g|S|+\int_{2/g}^{1/u}\frac{2n}s\,g^{n-1}ds\Big]$$
$$=ug^{n-1}\big[2n+2+2n\log\tfrac g{2u}\big]\le4n\,\varphi(u/g)\,|S|.$$
5. By (B1), $\int_S(M_S\chi_E)^p\le\int_SF^p\le D^p|S|+4np\,\varphi(u/g)|S|$.

*Proof of (C2).*
1. By Lemma 3.1(d), (B0) on $E$, and (C1):
$$\int_{Q_0}(M_S\chi_E)^p\le|E|+\sum_{i=1}^k(1+\theta_i)D_i^p|A_i|.$$
2. Here
$$\sum_{i=1}^kD_i^p|A_i|=|E|\,\frac\rho{1-\rho}\sum_{i=1}^k(1-\rho)^{(p-1)(k-i)}\le\frac{\rho\,|E|}{(1-\rho)\big(1-(1-\rho)^{p-1}\big)}\le\frac{(1-\rho)^{-p}}{p-1}\,|E| .$$
3. The last step uses $1-(1-\rho)^{p-1}=(p-1)\xi^{p-2}\rho\ge(p-1)\rho(1-\rho)^{p-1}$ for some $\xi\in(1-\rho,1)$; this holds both for $p\ge2$ and for $p<2$.

*Proof of (C3).* Up to the null set $\partial Q_0$, split $\mathbb R^n\setminus Q_0$ into two parts.
- On $\{\max_jX_j<r_0\}$, use $M_S\chi_E\le1$. This set has measure $\le(1+2r_0)^n-1\le2nr_0(1+2r_0)^{n-1}\le2n3^{n-1}r_0$.
- On $\{\max_jX_j\ge r_0\}$, (B2) applies. Moreover
$$\int_{\mathbb R^n\setminus Q_0}W^p=\Big(\int_{\mathbb R}(1+\mathrm{dist}(t,[0,1]))^{-p}dt\Big)^n-1=\Big(1+\frac2{p-1}\Big)^n-1=K_{n,p}.\qquad ∎$$

## 7. The theorem

**Theorem 7.1** [proved]. For $E=E(n;m,k,N)$, $1<p<\infty$ and $0<r_0\le1$,
$$\frac{\|M_S\chi_E\|_p^p}{|E|}\ \le\ 1+\frac{(1+\bar\theta)(1-\frac1m)^{-p}}{p-1}+\frac{2n3^{n-1}r_0}{|E|}+\frac{\big(|E|+\lambda_0(1+\frac1{r_0})\big)^p}{|E|}\,K_{n,p}.$$

*Proof.* Add (C2) and (C3). ∎

**Theorem 7.2** [proved]. $c_n(p)=\frac p{p-1}$ for every $n\ge1$ and $1<p<\infty$.

*Proof.* The bound $\ge$ is Lemma 2.2. For $\le$, fix $\varepsilon\in(0,1]$ and choose the parameters in this order:
1. $m\ge2$ and $\eta\in(0,1]$ with $(1+\eta)(1-\frac1m)^{-p}\le1+\frac{(p-1)\varepsilon}4$;
2. $k\ge1$ such that $\delta:=(1-\frac1m)^k$ satisfies $2^pK_{n,p}\,\delta^{p-1}\le\frac\varepsilon4$;
3. $r_0:=\varepsilon\delta/(8n3^{n-1})\le1$;
4. $N_1=\dots=N_k=N$ with $N\ge\frac8{m\delta r_0}$ and $4np\,\delta^{-p}\varphi(4/N)\le\eta$.

Since $\ell_{j+1}=\ell_j/(mN)\le\ell_j/2$, we have $\sum_{j>i}\ell_j\le2\ell_{i+1}$. Hence $\lambda_0\le4\rho\ell_1=\frac4{mN}$, and for $i\ge1$, $\lambda_i\le4\rho\ell_{i+1}=4\rho g_i/N$, so $\lambda_i/g_i<4/N$. Now bound the four terms of Theorem 7.1:
- $D_i\ge D_0=\delta$ and $\varphi$ is nondecreasing, so $\bar\theta\le4np\,\delta^{-p}\varphi(4/N)\le\eta$. Then $1$ plus the second term is $\le1+\frac1{p-1}+\frac\varepsilon4=\frac p{p-1}+\frac\varepsilon4$.
- The third term equals $\varepsilon/4$.
- $\lambda_0(1+\frac1{r_0})\le\frac{2\lambda_0}{r_0}\le\frac8{mNr_0}\le\delta$. So the fourth term is $\le(2\delta)^pK_{n,p}/\delta\le\frac\varepsilon4$.

In total $\|M_S\chi_E\|_p^p/|E|\le\frac p{p-1}+\frac34\varepsilon$. ∎

**Remark 7.3 (one sequence for all $p$)** [proved]. Let $E_j:=E\big(n;\ m=j,\ k=j^2,\ N_1=\dots=N_k=\lceil e^{j^3}\rceil\big)$. Then $\|M_S\chi_{E_j}\|_p^p/|E_j|\to\frac p{p-1}$ for every $p\in(1,\infty)$, uniformly on compact subsets of $(1,\infty)$.

*Proof.* Apply Theorem 7.1 with $r_0=\delta_j/j$, where $\delta_j:=(1-\frac1j)^{j^2}$. Using $x\le-\log(1-x)\le2x$ for $0\le x\le\frac12$, we have $e^{-2j}\le\delta_j\le e^{-j}$. Then:
- The third term is $2n3^{n-1}/j$.
- For $j\ge3$: $\lambda_0(1+\frac1{r_0})\le\frac{8}{N\delta_j}\le8e^{2j-j^3}\le e^{-2j}\le\delta_j$. So the fourth term is $\le2^pK_{n,p}e^{-(p-1)j}$.
- $\bar\theta\le4np\,e^{2pj}\varphi(4e^{-j^3})\le16np\,e^{2pj}(1+j^3)e^{-j^3}$.
- $(1-\frac1j)^{-p}\to1$.

All these bounds are uniform for $p$ in a compact subset of $(1,\infty)$. ∎

## 8. Remarks

**8.1 Why products fail and the Swiss cheese works.**
- **Products.** For tensor products, $M_S(f_1\otimes f_2)=M_Sf_1\otimes M_Sf_2$, so the ratio of a product is the product of the factors' ratios. Consequences:
  - Any nontrivial product has ratio $\ge(p/(p-1))^2$.
  - A product of $n$ one-dimensional sets has ratio $\ge(p/(p-1))^n$.
  - Corollary II.9 of constructor A is the best that products of the 1D and 2D near-extremizers can give.
  - In a product, the one-dimensional excess over $p/(p-1)$ is paid once per factor.
- **The Swiss cheese.** It has the same level structure as a one-dimensional near-extremal set: active holes of measure $\rho(1-\rho)^{i-1}$, on which $M_S\chi_E\approx D_i$.
  - Lemma 4.1 shows that $n$-dimensional boxes gain nothing beyond the error $\lambda_i/w_{\max}$. The reason is the line property: every axis-parallel line sees the one-dimensional proportion at every level.
  - Numerically (§10, Table 10.4), the 3D Swiss cheese's interior ratio is close to the one-dimensional value, while the product set's is the cube of it.

**8.2 Other dimensions and other constructions.**
- **Only the line property matters.** The only property of the hole pattern used in §4–§7 is Lemma 3.1(b): every axis-parallel line of subcubes of a cell contains exactly one hole. Any such "Latin" pattern works.
- **$n=1$.** The construction gives another proof of M1 (constructor A, Theorem I.8), with a different near-extremal set: the hole is the left end of each cell.
- **$n=2$.** `blind_reconstruction.md` uses the main diagonal $a_1=a_2$; my pattern $a_1+a_2\equiv0$ is a broken anti-diagonal. Both are Latin, so Theorem 7.2 covers both. For general $n$, the reconstructor proposed exactly the pattern $a_1+\dots+a_n\equiv0\pmod m$ (its §6), as a sketch. Theorem 7.2 completes that sketch.
- **Independence.** Route (i) does not use constructor A's or B's results.

**8.3 Non-attainment** [conditional on constructor B, Proposition 4.1: in 1D, $\|Mh\|_p^p=\frac p{p-1}\|h\|_p^p$ only for $h=0$; unaudited]. Suppose $0\le f\in L^p(\mathbb R^n)$ satisfies $\|M_Sf\|_p^p=\frac p{p-1}\|f\|_p^p$. The chain in Lemma 2.2,
$$\tfrac p{p-1}\|f\|_p^p=\|M_Sf\|_p^p\ge\int\|M[f(\cdot,x')]\|_p^p\,dx'\ge\tfrac p{p-1}\int\|f(\cdot,x')\|_p^p\,dx'=\tfrac p{p-1}\|f\|_p^p,$$
forces $\|M[f(\cdot,x')]\|_p^p=\frac p{p-1}\|f(\cdot,x')\|_p^p$ for a.e. $x'$. By the 1D statement, $f(\cdot,x')=0$ for a.e. $x'$, so $f=0$. So $c_n(p)$ is never attained, given B's Proposition 4.1.

**8.4 Rates.** The proof is quantitative but wasteful. For the ratio to be within $\varepsilon$ of $p/(p-1)$, Theorem 7.2 takes:
- $m$ of order $p/((p-1)\varepsilon)$;
- $\delta$ of order $(\varepsilon/(2^pK_{n,p}))^{1/(p-1)}$, so $k\approx m\log(1/\delta)$;
- $N$ polynomial in $1/(\eta\delta^p)$ and $1/(\varepsilon\delta^2)$, up to a logarithm.

The finest scale is $\ell_k\approx(mN)^{-k}$, so the number of cubes in $E$ grows exponentially in $1/\varepsilon$. I make no claim about optimal rates.

## 9. Route (ii): constructor A's diagonal slabs in dimension $n$

**Definitions.**
- $\mathcal K_n$ is the set of laws $\mu$ of $\sigma+\lambda_1U_1+\dots+\lambda_nU_n$, with $\sigma\in\mathbb R$, $\lambda_i>0$, and $U_i$ i.i.d. uniform on $[0,1]$.
- $\Lambda:=\sum_i\lambda_i$; the support of $\mu$ is $[\sigma,\sigma+\Lambda]$.
- For $0\le g\in L^1_{\rm loc}(\mathbb R)$:
$$T_ng(u):=\sup\Big\{\int g\,d\mu:\ \mu\in\mathcal K_n,\ u\in[\sigma,\sigma+\Lambda]\Big\}.$$
- $T_1=M$. For $n=2$, $T_2$ is A's operator $T$ after the reflection $x\mapsto-x$; A works with $g(y-x)$.

**Lemma 9.1 (diagonal reduction)** [proved]. Let $G(x):=g(x_1+\dots+x_n)$. Then $M_SG(x)=T_ng(x_1+\dots+x_n)$ for every $x\in\mathbb R^n$.

*Proof.*
- The uniform probability on $R=\prod[a_i,a_i+\lambda_i]$, pushed forward by $s(y)=\sum y_i$, is the law of $\sum a_i+\sum\lambda_iU_i$. So the average of $G$ over $R$ is $\int g\,d\mu_R$. If $x\in R$, then $s(x)\in[\sum a_i,\sum a_i+\Lambda]$.
- Conversely, let $\mu\in\mathcal K_n$ have parameters $(\sigma,\lambda)$ with $s(x)\in[\sigma,\sigma+\Lambda]$. The admissible corners $\{a:\ x_i-\lambda_i\le a_i\le x_i\}$ form a box. On it, $\sum a_i$ takes every value in $[s(x)-\Lambda,s(x)]\ni\sigma$. So some box with side lengths $\lambda_i$ contains $x$ and has $\sum a_i=\sigma$. ∎

**Lemma 9.2 (localization (L$_n$))** [proved]. Let $n\ge2$, $1<p<\infty$, and let $0\le g\in L^\infty(\mathbb R)$, $g\not\equiv0$, vanish outside $[0,w]$. Then
$$c_n(p)\le\frac{\|T_ng\|_p^p}{\|g\|_p^p}.$$
(The right side is finite by Lemma 9.3.)

*Proof.*
**Setup.** By homogeneity, assume $\|g\|_\infty=1$. For large $N$ let:
- $Q_N:=[0,N]^n$ and $u(x):=x_1+\dots+x_n-\frac{nN}2$;
- $F_N(x):=g(u(x))\,1_{Q_N}(x)$ and $G(x):=g(u(x))$;
- $S_N:=\{y\in Q_N:u(y)\in[0,w]\}\supset\{F_N\ne0\}$;
- $\alpha_i(x):=\mathrm{dist}(x_i,[0,N])$ and $A_0:=\sqrt N$;
- $h_n$ the Irwin–Hall density, i.e. the density of $U_1+\dots+U_n$. It is continuous for $n\ge2$, symmetric about $n/2$, and maximal there.

Two pointwise bounds:
- **(P1)** $M_SF_N\le M_SG=T_ng(u(x))$, by $F_N\le G$ and Lemma 9.1.
- **(P2)** For every $x$ and every $j$: $M_SF_N(x)\le\frac w{w+\alpha_j}\prod_{i\ne j}\frac N{N+\alpha_i}$.

*Proof of (P2).* Let $R=\prod[a_i,b_i]\ni x$ meet $Q_N$, put $\beta_i:=|[a_i,b_i]\cap[0,N]|$, and fix $(y_i)_{i\ne j}$. The $y_j$-section of $S_N$ is an interval of length $\le w$. Hence $|R\cap S_N|\le\min(w,\beta_j)\prod_{i\ne j}\beta_i$. Moreover $b_i-a_i\ge\beta_i+\alpha_i$, so $\frac{\beta_i}{b_i-a_i}\le\frac N{N+\alpha_i}$ and $\frac{\min(w,\beta_j)}{b_j-a_j}\le\frac w{w+\alpha_j}$.

**Step 1 (the cube).**
- For Borel $\phi\ge0$, substituting $x=Ny$ gives
$$\int_{Q_N}\phi(u(x))\,dx=N^{n-1}\int_{\mathbb R}\phi(u)\,h_n\big(\tfrac n2+\tfrac uN\big)du .$$
- By (P1), $\int_{Q_N}(M_SF_N)^p\le N^{n-1}h_n(\frac n2)\|T_ng\|_p^p$.
- Likewise $\|F_N\|_p^p=N^{n-1}\int_0^wg^p\,h_n(\frac n2+\frac uN)\,du\ge N^{n-1}\kappa_N\|g\|_p^p$, where $\kappa_N:=\min_{0\le s\le w/N}h_n(\frac n2+s)\to h_n(\frac n2)>0$.

**Step 2 (far region).** Let $\Omega_{\rm far}:=\{x:\max_i\alpha_i(x)>A_0\}$.
- Apply (P2) with $j$ an index where $\alpha_j=\max_i\alpha_i$:
$$(M_SF_N)^p\le\sum_j1[\alpha_j>A_0]\Big(\frac w{w+\alpha_j}\Big)^p\prod_{i\ne j}\Big(\frac N{N+\alpha_i}\Big)^p .$$
- The integral of each summand factorizes into one-dimensional integrals:
  - $\int1[\alpha(t)>A_0](\frac w{w+\alpha(t)})^pdt\le\frac{2w^p}{p-1}A_0^{1-p}$;
  - $\int(\frac N{N+\alpha(t)})^pdt=N\frac{p+1}{p-1}$.
- Hence $\int_{\Omega_{\rm far}}(M_SF_N)^p\le n\frac{2w^p}{p-1}A_0^{1-p}(N\frac{p+1}{p-1})^{n-1}=O(N^{\,n-1-(p-1)/2})=o(N^{n-1})$.

**Step 3 (near region).** Let $\Omega_{\rm near}:=\{x\notin Q_N:\max_i\alpha_i(x)\le A_0\}\subset[-A_0,N+A_0]^n\setminus Q_N$, and let $d(x):=\mathrm{dist}(u(x),[0,w])$.
1. A one-dimensional interval containing $u$ and meeting $[0,w]$ has length $\ge|I\cap[0,w]|+d$. So $Mg(u)\le\frac w{w+d}$, and by (P1) and Lemma 9.3, $(M_SF_N)^p\le\Phi(d):=\min\{1,\frac{nw}{w+d}\}^p$.
2. For $\tau\in(0,1]$, $\Phi(d)>\tau$ forces $d<D_\tau:=nw\tau^{-1/p}$.
3. A point of $\Omega_{\rm near}$ has some coordinate $x_j\notin[0,N]$ (a set of measure $2A_0$ in that coordinate). Fix another coordinate $j'\ne j$. For fixed remaining coordinates, the condition $u(x)\in(-D_\tau,w+D_\tau)$ confines $x_{j'}$ to an interval of length $w+2D_\tau\le3D_\tau$. Hence
$$|\{x\in\Omega_{\rm near}:\Phi(d(x))>\tau\}|\le n\cdot2A_0\cdot3nw\tau^{-1/p}\,(N+2A_0)^{n-2}.$$
4. By the layer-cake formula, $\int_{\Omega_{\rm near}}(M_SF_N)^p\le6n^2w\frac p{p-1}A_0(N+2A_0)^{n-2}=O(N^{\,n-3/2})=o(N^{n-1})$.

**Conclusion.** $\|M_SF_N\|_p^p\le N^{n-1}h_n(\frac n2)\|T_ng\|_p^p+o(N^{n-1})$ and $\|F_N\|_p^p\ge N^{n-1}\kappa_N\|g\|_p^p$, with $\kappa_N\to h_n(\frac n2)$. Let $N\to\infty$. ∎

*Remark.* This answers A's concern in §II.7, that points outside the truncation can have all their coordinates inside the projections of the support. Truncating to a cube rather than a cylinder lets (P2) decouple the coordinates. Each coordinate distance $\alpha_i$ is then charged separately, the $j$-th through the thin factor $w/(w+\alpha_j)$ and the others through $N/(N+\alpha_i)$. For $n=2$, Lemma 9.2 gives another proof of A's Lemma II.3.

**Lemma 9.3** [proved]. For $0\le g\in L^1_{\rm loc}(\mathbb R)$: $Mg\le T_ng\le n\,Mg$.

*Proof.*
- *Upper bound.* Let $u\in[\sigma,\sigma+\Lambda]$ and $b:=\max\lambda_i$. The density of $\mu$ is the convolution of the uniform density on an interval of length $b$ with a probability measure, so it is $\le1/b$. It vanishes off $[\sigma,\sigma+\Lambda]$. Hence $\int g\,d\mu\le\frac1b\int_\sigma^{\sigma+\Lambda}g\le\frac\Lambda b\,Mg(u)\le n\,Mg(u)$.
- *Lower bound.* Let the $\lambda_i$, $i\ge2$, tend to $0$. The kernels are mixtures of windows $[\sigma+v,\sigma+v+\lambda_1]$ with $v\in[0,\sum_{i\ge2}\lambda_i]$, and window averages depend continuously on $v$. So the averages converge to the plain interval average. ∎

**Lemma 9.4 ($n$-dimensional hull estimate)** [proved; uses constructor A's Lemmas I.5(d),(e), II.5 and II.6, all audited].

Let $n\ge2$, $m\ge1$, $K\ge1$, and let $E=E_{m,K}=F_K$ be A's hierarchical set, with A's notation:
- $L_j=(2+\frac1m)^j$ and $d_j=(1+\frac1{2m})^{-j}$;
- $\rho'=\frac{m+1}{m+2}$;
- $\psi$ and $q(\ell)=\psi(\ell)/\ell$ from A's §II.4;
- $\varphi_j(w)=|F_j\cap[0,w]|$.

Then for every $x\in[0,L_K]\setminus\partial E$,
$$T_n1_E(x)\le(1+\eta_{m,n})\,M1_E(x),\qquad 1+\eta_{m,n}:=\Big(1+\frac2m\Big)\Big(1+\frac1{2m}\Big)^{2+\log_2(mn)}\le e^{(6+\log_2(mn))/(2m)}.$$
For $n=2$ this is exactly A's constant $1+\eta_m$ of Lemma II.7.

*Proof.* If $x\in\mathrm{int}\,E$, then $T_n1_E(x)\le1=M1_E(x)$. Otherwise:
1. **The gap.** By A's Lemma I.5(e), $x$ lies in a gap $(\alpha,\beta)$ of some order $j$, of length $L_j/m$. Its neighbours are $C^+=F_j+\beta$ and, by the reflection symmetry $F_K=L_K-F_K$, the mirror copy ending at $\alpha$.
2. **Reduction to the right side.** The reflection $y\mapsto L_K-y$ preserves $E$, the orders of gaps, $M$, and the family $\mathcal K_n$: it sends $\sigma+\sum\lambda_iU_i$ to $(L_K-\sigma-\Lambda)+\sum\lambda_i(1-U_i)$. So we may assume $r:=\beta-x\le x-\alpha$. Then $r=\mathrm{dist}(x,E)$ and $r<L_j/m$.
3. Fix $\mu\in\mathcal K_n$ with $x\in[\sigma,\sigma+\Lambda]$ and $\mu(E)>0$. Put $b:=\max\lambda_i$, say $b=\lambda_1$. Two facts:
   - **(U)** Write $\mu$ as the law of $\sigma+bU_1+V$, with $V=\sum_{i\ge2}\lambda_iU_i$ independent of $U_1$. Conditioned on $V$, the law is uniform on a window of length $b$. By A's Lemma II.5, every window satisfies $|E\cap I|\le\psi(b)$. Hence $\mu(E)\le q(b)$.
   - **(S)** Since $\mu(E)>0$, the support $[\sigma,\sigma+\Lambda]\ni x$ meets $E$ in positive measure, so $\Lambda\ge r$. Hence $b\ge\Lambda/n\ge r/n$.
4. **The lower bound (L)** (A's (L)). For $0<\ell\le L_j$, the interval $[x,\beta+\ell]$ gives
$$M1_E(x)\ge\frac{\varphi_j(\ell)}{r+\ell}\ge\frac{\rho'\psi(\ell)}{r+\ell}=\rho'q(\ell)\frac{\ell}{r+\ell},$$
by A's Lemma II.6(a).
5. **Three cases.** Note $\rho'\frac m{m+1}=\frac m{m+2}$.
   - *Case $b\le mr$.* By (U), (S) and the monotonicity of $q$, $\mu(E)\le q(b)\le q(r/n)$. By (L) with $\ell=mr<L_j$, $M1_E(x)\ge\frac m{m+2}q(mr)$. By A's Lemma II.6(b) with $\ell_2/\ell_1=mn$, the ratio is $\le(1+\frac2m)(1+\frac1{2m})^{2+\log_2(mn)}$.
   - *Case $mr<b\le L_j$.* By (U), $\mu(E)\le q(b)$. By (L) with $\ell=b$ and $r<b/m$, $M1_E(x)\ge\rho'q(b)\frac m{m+1}=\frac m{m+2}q(b)$. The ratio is $\le1+\frac2m$.
   - *Case $b>L_j$.* Here $\mu(E)\le q(b)\le q(L_j)=d_j$. By (L) with $\ell=L_j$, $M1_E(x)\ge\rho'\frac{2^j}{L_j(1+1/m)}=\frac m{m+2}d_j$. The ratio is $\le1+\frac2m$.
6. Take the supremum over $\mu$. The exponential bound follows from $1+t\le e^t$. ∎

*Remark.* A's Case 2 refinement in Lemma II.7 is not needed: the bound (U) already gives the factor $1+\frac2m$. The constant used in the earlier numerics (with a redundant extra branch) coincides with $1+\eta_{m,3}$ above in every row of Table 10.6.

**Theorem 9.5 (route (ii))** [proved; uses A's Theorem I.8 and the off-hull estimate in the proof of A's Theorem II.8, which uses only Part I]. Let $n\ge2$, $1<p<\infty$, $m\ge1$, $K\ge1$ and $E=E_{m,K}$. Then
$$\frac{\|T_n1_E\|_p^p}{|E|}\le\frac p{p-1}\Big[(1+\eta_{m,n})^p\Big(1+\frac1{m+1}+d_K^{\,p-1}\Big)+2n^p\Big(\frac1{m+1}+d_K^{\,p-1}\Big)\Big].$$
Consequently $c_n(p)\le p/(p-1)$. The functions
$$F_{m,N}(x)=1_{E_{m,m^2}}\big(x_1+\dots+x_n-\tfrac{nN}2\big)\,1_{[0,N]^n}(x)$$
satisfy $\lim_{m\to\infty}\limsup_{N\to\infty}\|M_SF_{m,N}\|_p^p/\|F_{m,N}\|_p^p=\frac p{p-1}$.

*Proof.* Let $H=[0,L_K]$.
- *On $H$:* by Lemma 9.4 and A's Theorem I.8, $\int_H(T_n1_E)^p\le(1+\eta_{m,n})^p\|M1_E\|_p^p\le(1+\eta_{m,n})^p\frac p{p-1}|E|(1+\frac1{m+1}+d_K^{p-1})$.
- *Off $H$:* by Lemma 9.3, $T_n1_E\le nM1_E$. By A's level-set estimate in the proof of Theorem II.8, $\int_{\mathbb R\setminus H}(M1_E)^p\le\frac{2p}{p-1}|E|(\frac1{m+1}+d_K^{p-1})$.
- *Limit:* with $K=m^2$ we have $d_K\le e^{-K/(2m+1)}\le e^{-m/3}$, so the bound tends to $p/(p-1)$ as $m\to\infty$. Apply Lemma 9.2 with $g=1_E$ and $w=L_K$, and use the last part of its proof for the explicit $F_{m,N}$. ∎

The dependence on $p$ is poor. The term $2n^p/(m+1)$ needs $m\gg n^p$, compared with $m\gg(3/2)^p$ in A's planar bound. Route (i) has no such factor.

## 10. Numerical evidence (all $n=3$ unless stated) [numerical]

Everything below is computed exactly up to floating-point rounding, except where Monte Carlo is stated. The sets are pixel sets on a $P^n$ grid that represent $E(n;m,k,N)$ exactly (§3 with $\ell$'s in pixel units).

**Exact $M_S$ in 3D** (`ms3d.py`). For a pixel set and a point $z$:
- In directions 1 and 2, an optimal box can be taken with edges in $\{$grid points$\}\cup\{z_j\}$. With the other edges fixed, the box average is a Möbius function of each edge, monotone between consecutive grid points, because the integrand is constant on pixels. So each edge can be moved to a breakpoint without decreasing the average.
- In direction 3, with the other four edges fixed, the average over $[a_3,b_3]\ni z_3$ is a convex combination of the averages over $[a_3,z_3]$ and $[z_3,b_3]$. So it suffices to maximize the two one-sided averages, and by the same Möbius argument their free endpoint can be taken at grid points.
- The candidates are enumerated with exact trilinear prefix sums.

Validation:
- On product sets $A_1\times A_2\times A_3$ ($P=24$, 800 points), $\max|M_S-\prod_jM\chi_{A_j}|=2.8\cdot10^{-11}$.
- For random boxes $R\ni z$, the average never exceeds $M_S(z)$ by more than $1.5\cdot10^{-9}$. That worst excess is floating-point rounding on tiny boxes at points where $M_S=1$.

**Table 10.1 — structure** (`swiss_nd.py`, output in `swiss_nd_out.txt`). For $n=1,2,3,4$ and seven parameter sets, the following agree exactly with Lemma 3.1(b)–(d): the measures of $E$ and of the active holes $A_i$, and the line property (every axis line meets exactly $g_i$ pixels of holes per cell; maximal deviation 0 pixels). Example: $n=3$, $m=2$, $N=(1,2,2)$, $P=32$: $|E|=0.125$, $|A_i|=0.5,0.25,0.125$.

**Table 10.2 — counting lemma** (`lemmaA_nd.py`, output in `lemmaA_nd_out.txt`). Setup:
- Boxes: random, with log-uniform side lengths in $[10^{-3},1.3]$ (aspect ratios up to $10^3$), partly outside $Q_0$, alternating with grid-aligned boxes.
- $G$: empty, an active level-$i$ subcube, or a random union of level-$(i+1)$ cells.
- Each case is tested with the strongest $q$, the longest side of $R\cap Q_0$.

"Usage" is the largest observed $(|R\cap A^{(i)}_G|-D_i|(R\cap Q_0)\setminus G|)/(\lambda_i\prod_{l\ne q}|I_l|)$; the lemma says it is $\le1$.

| $n$ | $m$ | $N$ | boxes | violations | max usage of error term |
|---|---|---|---|---|---|
| 3 | 2 | (1,2,2) | 8321 | 0 | 0.250 |
| 3 | 2 | (2,2,2) | 8280 | 0 | 0.250 |
| 3 | 3 | (1,2) | 8319 | 0 | 0.333 |
| 3 | 4 | (1,2) | 8311 | 0 | 0.375 |
| 3 | 2 | (1,4,2) | 8217 | 0 | 0.250 |
| 3 | 3 | (1,1,2) | 8142 | 0 | 0.333 |
| 2 | 2 | (2,2,2) | 9254 | 0 | 0.250 |
| 2 | 3 | (2,3) | 9291 | 0 | 0.333 |

Over all 68,135 boxes (49,590 in $n=3$) there is no violation. In every configuration the observed maximal usage is exactly $(m-1)/(2m)$, so the constant 2 in $\lambda_i$ is not attained in these samples.

**Table 10.3 — pointwise bounds (B1), (B2) with exact $M_S$** (`pointwise3d.py`, $p=2$, outputs in `pointwise3d_small_out.txt` and `pointwise3d_large_out.txt`). Sampling:
- Per level: hole points uniform in the active holes, plus "inner" points with $d_H>\lambda_i/(1-D_i)$, where the bound in (B1) is $<1$.
- Outside: points near $Q_0$ and far from it.

Over 9 configurations there are 1,640 hole points and 1,200 outside points, with **no violation**. The four small configurations have bound $=1$ at every hole point, so they are only sanity checks. The five large ones:

| $m$, $N$ | $P$ | level-1 points with bound $<1$ | max $M_S/$(B1) bound | max over inner points of $M_S$, vs $D_1$ | max $M_S/$(B2) bound |
|---|---|---|---|---|---|
| 2, (1,8) | 32 | 45/80 | 0.946 | 0.418 vs 0.5 | 0.165 |
| 2, (1,16) | 64 | 53/80 | 0.823 | 0.444 vs 0.5 | 0.162 |
| 3, (1,6) | 54 | 41/80 | 0.939 | 0.623 vs 0.667 | 0.321 |
| 2, (1,4,4) | 128 | 40/80 | 0.764 | 0.202 vs 0.25 | 0.086 |
| 4, (1,8) | 128 | 44/80 | 0.956 | 0.737 vs 0.75 | 0.450 |

At every inner point $M_S\chi_E<D_i$, so (B1) holds with room to spare. The mean of $M_S^p$ over level-1 holes tracks $D_1^p$; for example $0.569\pm0.014$ vs $0.5625$ for $m=4$, $N=(1,8)$.

**Table 10.4 — interior ratio $\int_{Q_0}(M_S\chi_E)^2/|E|$** (same runs, Monte Carlo over holes with exact $M_S$). Columns:
- "level model" is $1+\sum_iD_i^2|A_i|/|E|$, i.e. $M_S=D_i$ on level-$i$ holes. It is a reference value, not a bound.
- "1D" is the interior ratio of the one-dimensional Swiss cheese $E(1;m,k,N)$.
- "product" is that of $E(1;m,k,N)^3$, which equals the cube of the 1D ratio.

| $m$, $N$ | 3D Swiss cheese | level model | 1D | product |
|---|---|---|---|---|
| 2, (1,2,2) | 2.89 | 2.75 | 2.09 | 9.19 |
| 3, (1,1,2) | 2.24 | 2.06 | 1.80 | 5.82 |
| 2, (1,8) | 2.26 | 2.50 | 1.90 | 6.81 |
| 2, (1,16) | 2.15 | 2.50 | 1.91 | 6.93 |
| 3, (1,6) | 1.81 | 1.83 | 1.62 | 4.23 |
| 2, (1,4,4) | 2.91 | 2.75 | 2.13 | 9.72 |
| 4, (1,8) | 1.58 | 1.58 | 1.47 | 3.19 |

**Table 10.5 — full ratio $\|M_S\chi_E\|_p^p/|E|$** (`fullratio3d.py`, output in `fullratio3d_out.txt`). Method:
- Interior: stratified Monte Carlo over holes, 150 points per level.
- Exterior: importance sampling with density $\propto\prod_j(1+X_j)^{-3/2}$, 400 points.
- Exact $M_S$ at every point; $\pm$ is one standard error.

These sets are far from the asymptotic regime: $|E|\ge1/8$, and $N_1=1$ makes $\lambda_0$ comparable to or larger than $|E|$ ($\lambda_0/|E|$ between 0.92 and 9.1). The exterior term dominates the total for small $p$. Compared with the far-field value $|E|^{p-1}K_{3,p}$, the integral of $(|E|W)^p$ outside $Q_0$, it is 1–5% larger at $p=1.5$, 4–29% larger at $p=2$, and 22–170% larger at $p=3$, where the near field matters. The point of the table is the comparison with the product set.

| $m$, $N$, $\lvert E\rvert$ | $p$ | interior | exterior | total | product $E_1^3$ | $p/(p-1)$ |
|---|---|---|---|---|---|---|
| 2, (1,8), 1/4 | 1.5 | 2.47 ± .02 | 65.2 ± .7 | 67.7 | 98.4 | 3 |
| | 2 | 2.24 ± .03 | 8.4 ± .7 | 10.6 | 19.9 | 2 |
| | 3 | 1.95 ± .03 | 1.18 ± .26 | 3.13 | 6.13 | 1.5 |
| 3, (1,6), 4/9 | 1.5 | 1.89 ± .01 | 84.3 ± .4 | 86.2 | 104.8 | 3 |
| | 2 | 1.81 ± .01 | 12.9 ± .9 | 14.7 | 20.9 | 2 |
| | 3 | 1.69 ± .01 | 2.32 ± .48 | 4.01 | 6.04 | 1.5 |
| 4, (1,8), 9/16 | 1.5 | 1.615 ± .002 | 93.9 ± .2 | 95.5 | 108.6 | 3 |
| | 2 | 1.575 ± .003 | 15.3 ± .9 | 16.8 | 21.8 | 2 |
| | 3 | 1.510 ± .003 | 2.71 ± .40 | 4.22 | 6.18 | 1.5 |
| 2, (1,4,4), 1/8 | 1.5 | 3.22 ± .04 | 45.4 ± .4 | 48.6 | 85.3 | 3 |
| | 2 | 2.75 ± .04 | 3.81 ± .33 | 6.56 | 17.6 | 2 |
| | 3 | 2.24 ± .04 | 0.24 ± .06 | 2.48 | 5.93 | 1.5 |

**Table 10.6 — route (ii)** (`trap_nd.py`, output in `trap_nd_out.txt`).
- Kernel averages $\int1_E\,d\mu$ are computed exactly with the B-spline formula for sums of uniforms.
- $T_n$ is estimated *from below* by random search plus Nelder–Mead over $(\sigma,\lambda)$.
- Checks:
  - the single-strip formula $T_21_{[0,1]}(-r)=\frac{2r+1}{2r^2+2r+1}$ (constructor A) is reproduced to $2\cdot10^{-16}$;
  - Monte Carlo box averages of $1_E(x_1+x_2+x_3)$ match the kernel formula, with largest deviation $2.3$ standard errors over 20 boxes.

| $m$ | $K$ | max $T_3/M$ on hull (gaps) | max $T_2/M$ (same points) | proven $1+\eta_{m,3}$ (Lemma 9.4) | max $T_3/M$ off hull (proven $\le3$) |
|---|---|---|---|---|---|
| 2 | 6 | 1.320 | 1.199 | 5.564 | 1.322 |
| 4 | 6 | 1.219 | 1.145 | 2.896 | 1.364 |
| 8 | 5 | 1.151 | 1.100 | 1.863 | 1.370 |
| 16 | 5 | 1.093 | 1.067 | 1.421 | 1.362 |
| 64 | 4 | 1.019 | 1.018 | 1.111 | 1.387 |

The observed hull ratio $T_3/M$ decays at a rate comparable to the planar ratio $T_2/M$ at the same points. The proven $\eta_{m,3}$ is 4.5–14 times the observed excess.

## 11. Code index (`code_C/`)

All files are small. Runtimes are on 8 cores.

| file | content | output |
|---|---|---|
| `swiss_nd.py` | builds $E(n;m,k,N)$ on a pixel grid, any $n$; checks Lemma 3.1 | `swiss_nd_out.txt` |
| `ms3d.py` | exact $M_S$ in 3D for pixel sets (numba); exact 1D $M$; self-validation | `ms3d_out.txt` |
| `lemmaA_nd.py` | random tests of Lemma 4.1, $n=2,3$, exact box integrals | `lemmaA_nd_out.txt` |
| `pointwise3d.py` | (B1), (B2) and interior ratios with exact $M_S$ | `pointwise3d_small_out.txt`, `pointwise3d_large_out.txt` (4 min) |
| `fullratio3d.py` | full ratio for $p=1.5,2,3$, interior plus importance-sampled exterior | `fullratio3d_out.txt` (4 min) |
| `trap_nd.py` | route (ii): exact kernels, lower estimates of $T_n$, $1+\eta_{m,n}$ | `trap_nd_out.txt` (3 min) |

## 12. Status and what is not claimed

- **Main theorem:** proved twice, along independent routes. Route (i) is self-contained. Route (ii) uses A's audited 1D lemmas. No missing lemma.
- **Suggested audit order:**
  1. Lemma 4.1. Check the two-partial-cells count and that $G'=G\cup P_i$ is a union of level-$(i+1)$ cells.
  2. Proposition 6.1 (C1): the layer-cake computation.
  3. The parameter order in Theorem 7.2.
  4. Lemma 9.2, Step 3: the choice of a second coordinate $j'$, which needs $n\ge2$.
- **Conditional:** non-attainment (Remark 8.3) depends on constructor B's unaudited 1D Proposition 4.1.
- **Not claimed:** rates of convergence or the optimal shape of near-extremizers. Also not claimed: anything about families of boxes that are not of the form $B(R)$ (e.g. rotated boxes, or boxes with some side lengths tied together).
