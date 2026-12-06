# maximal-lower-bound — Constructor B (independent first pass)

Scope: NOTE.md §1–2 only, the IJN source (data/src/P107), and my own computations. I did not read NOTE §3,
catalog/openness/A2_weights.md, constructor_A.md, or any other agent's files. Code and outputs: `code_B/` (§7).
Tags follow ROLES.md. Here [proved] means a complete written proof in this file, still pending hostile audit and blind reconstruction.
Notation: $c:=p/(p-1)$, $1<p<\infty$. $M$ = uncentered Hardy–Littlewood maximal operator on $\mathbb R$,
$c_n(p)=\inf_{0\le f\in L^p,\,f\ne0}\|M_Sf\|_p^p/\|f\|_p^p$ as in NOTE §2.

## 0. Results

| # | Statement | Tag |
|---|---|---|
| A | $c_1(p)=p/(p-1)$ for every $p\in(1,\infty)$. Explicit sets $E=E(m,\delta,K)$ satisfy $\|M\chi_E\|_p^p\le c\,(1+\delta+\tau_K^{p-1})\,|E|$ with $\tau_K\to0$ as $K\to\infty$ (Thm 2.5). | [proved] |
| B | Exact closed form for $\lvert\{M\chi_E>t\}\rvert$ for these sets (Prop 3.1); as $K=\infty$, $\delta\to0$: ratio $=c\,(1+\tfrac{m+2}{4m}\delta+O(\delta^2))$. | closed form [proved]; expansion [numerical] |
| C | The infimum is not attained: $\|Mf\|_p^p>c\|f\|_p^p$ for every $0\le f\in L^p$, $f\ne0$ (Prop 4.1). | [proved] |
| D | Single interval: ratio $(p+1)/(p-1)$. Truncations of $\lvert x\rvert^{-1/p}$: ratio $\ge c^p>c$ in the limit. Neither is extremal. | [proved] |
| E | $n=2$: for $f(x,y)=g(x+y)$, $M_Sf$ is a 1D maximal operator $M_T$ over trapezoid kernels. Truncated diagonal stripes give $c_2(p)\le$ a 1D quantity for $M_T$ (Prop 6.3). | [proved] |
| F | $n=2$ numerics, with rigorous brackets for the continuous $M_S$ of pixel sets: products $A\times A$ and $45^\circ$-rotated products are strictly worse than diagonal stripes. Stripes track $M_T$; for $M_T$ on hierarchical sets $\sup_t(e_T(t)-1)\approx0.27,0.16,0.10,0.05$ for $\delta=1/4,1/8,1/16,1/32$. | [numerical] |
| G | Conjecture: $c_2(p)=p/(p-1)$, more generally $c_n(p)=p/(p-1)$. It would follow from Conjecture T (§6.6). | [conditional on Conjecture T] / open |

## 1. Notation and classical lemmas

$M_Rf(x)=\sup_{b>x}\frac1{b-x}\int_x^b|f|$ and $M_Lf(x)=\sup_{a<x}\frac1{x-a}\int_a^x|f|$.

**Lemma 1.1.** $Mf=\max(M_Lf,M_Rf)$ pointwise. [proved]
*Proof.* If $a<x<b$, then $\frac1{b-a}\int_a^b|f|=\frac{x-a}{b-a}\,\mathrm{avg}_{[a,x]}|f|+\frac{b-x}{b-a}\,\mathrm{avg}_{[x,b]}|f|\le\max(M_Lf(x),M_Rf(x))$. One-sided intervals at $x$ are admissible for $M$. ∎

**Lemma 1.2 (rising sun, F. Riesz).** Let $0\le f\in L^p(\mathbb R)$ with $1\le p<\infty$, and $t>0$. Put $G(x)=\int_0^xf-tx$. Then
$U_t:=\{M_Rf>t\}=\{x:G(x)<\sup_{y>x}G(y)\}$ is open and has finite measure. Each component $(a,b)$ is bounded with
$G(a)=G(b)$, i.e. $\int_a^bf=t(b-a)$. Hence $t|U_t|=\int_{U_t}f$. [proved, classical]
*Proof.* $|U_t|<\infty$ by the weak type $(p,p)$ bound, so components are bounded. Fix a component $(a,b)$ and $x\in(a,b)$. Since $b\notin U_t$, $G(b)\ge G(y)$ for all $y>b$, hence $\sup_{y>x}G=\sup_{x<y\le b}G$. If this were attained at some $z\in(x,b)$ with $G(z)>G(b)$, then $z\in U_t$ would force $\sup_{y>z}G>G(z)$, which is impossible. So $\sup_{y>x}G=G(b)$, and $G(x)<G(b)$ because $x\in U_t$. Letting $x\downarrow a$ gives $G(a)\le G(b)$, and $a\notin U_t$ gives $G(a)\ge G(b)$. ∎
By reflection, $V_t:=\{M_Lf>t\}=\{x:G(x)>\inf_{y<x}G(y)\}$ satisfies $t|V_t|=\int_{V_t}f$.

**Corollary 1.3 (Lerner's bound).** $\|Mf\|_p^p\ge\|M_Rf\|_p^p=c\int f\,(M_Rf)^{p-1}\ge c\|f\|_p^p$. The middle identity is the layer-cake formula plus Lemma 1.2; the last step uses $M_Rf\ge f$ a.e. [proved; this is the argument of Lerner 2010 §4 and IJN Remark 1]

**Lemma 1.4 (loss formula).** Let $E$ be a finite union of intervals and $0<t<1$. Then $\{M\chi_E>t\}=U_t\cup V_t$ and $|U_t|=|E|/t$, because $E\subset U_t$ up to a null set. Hence
$$\|M\chi_E\|_p^p=c\,|E|+\int_0^1pt^{p-1}\,|V_t\setminus U_t|\,dt.$$
[proved: Lemmas 1.1 and 1.2 plus the layer cake; $\{M\chi_E>t\}=\emptyset$ for $t\ge1$.]

The path picture: with $G=G_t$ built from $f=\chi_E$, $U_t$ is the set of points that are not future-maxima of $G$, and $V_t$ is the set of points that are not running-minima. $G$ rises with slope $1-t$ on $E$ and falls with slope $-t$ on gaps.

## 2. The construction and the proof of Theorem A

**Hierarchical sets.** Fix an integer $m\ge2$, $\delta>0$, $K\ge1$. A level-0 cluster is $[0,1]$, with $\ell_0=1$. A level-$k$ cluster consists of $m$ translates of a level-$(k-1)$ cluster with consecutive translates separated by gaps of length $d_k=\delta\ell_{k-1}$. So $\ell_k=m\ell_{k-1}+(m-1)d_k=(m+(m-1)\delta)\ell_{k-1}$.
$E=E(m,\delta,K)$ is the level-$K$ cluster, so $|E|=m^K$. Put $\mu_k=m^k$ and
$\rho_k=\mu_k/\ell_k=r^k$ with $r=(1+(1-\tfrac1m)\delta)^{-1}$, $\tau_0=1$ and $\tau_k=\mu_{k-1}/(\ell_{k-1}+d_k)=\rho_{k-1}/(1+\delta)$ for $k\ge1$.
Then $1=\tau_0>\tau_1>\tau_2>\dots$, $\tau_k<\rho_k$, and $\tau_{k-1}<\rho_{k-1}$. A gap of level $j$ is one of the $m-1$ gaps between consecutive level-$(j-1)$ sub-clusters of a level-$j$ cluster. There are $(m-1)m^{K-j}$ of them, $d_j$ is increasing in $j$, and $d_{j}\ge 2d_k$ for $j>k$. Every cluster is symmetric under reflection about its midpoint.

For a window $(\alpha,\beta)$ write $\Delta(\alpha,\beta)=G(\beta)-G(\alpha)=|E\cap(\alpha,\beta)|-t(\beta-\alpha)$ (the rise). For $0<t<1$ let $k=k(t)$ be such that $\tau_k\le t<\tau_{k-1}$, with $k=K+1$ if $t<\tau_K$. Put $S:=(\rho_{k-1}-t)\ell_{k-1}>0$.

**Lemma 2.1 (max rise inside a cluster).** Let $R_j$ be the maximal rise $\Delta(\alpha,\mathrm{end}\,C)$ over $\alpha\in C$, for a level-$j$ cluster $C$. Then $R_j=(\rho_j-t)\ell_j$ for $j\le k-1$ and $R_j=R_{k-1}=S$ for $j\ge k-1$. By symmetry the same holds for windows starting at $\mathrm{start}\,C$. [proved]
*Proof.* $R_0=1-t$. Write $C=D_1\,g\,D_2\cdots g\,D_m$. A pair (gap, sub-cluster) has rise $P_j:=\mu_{j-1}-t(\ell_{j-1}+d_j)=(\ell_{j-1}+d_j)(\tau_j-t)$. Starting points inside gaps are dominated by the end of the preceding sub-cluster, since $G$ decreases on gaps. Hence $R_j=R_{j-1}+(m-1)\max(P_j,0)$. For $j\le k-1$ we have $t<\tau_j$, so $P_j>0$. Then $(m-1)P_j=(\mu_j-\mu_{j-1})-t(\ell_j-\ell_{j-1})$, which telescopes to $R_j=\mu_j-t\ell_j$. For $j\ge k$, $P_j\le0$. ∎

**Lemma 2.2 (all windows).** Let $1\le k\le K$ and $D$ a level-$(k-1)$ cluster. Then $\sup_{\alpha<\mathrm{end}D}\Delta(\alpha,\mathrm{end}D)=S$ and $\sup_{\beta>\mathrm{start}D}\Delta(\mathrm{start}D,\beta)=S$. [proved]
*Proof.* WLOG $\alpha$ lies in a level-$(k-1)$ cluster $D'$, since moving $\alpha$ right through a gap increases $\Delta$. Then $\Delta(\alpha,\mathrm{end}D)=\Delta(\alpha,\mathrm{end}D')+\sum(\text{rises of intervening (gap, cluster) pairs})$. Each such gap has level $\ge k$, so its pair rise is $\le\mu_{k-1}-t(\ell_{k-1}+d_k)=(\ell_{k-1}+d_k)(\tau_k-t)\le0$. The first term is $\le S$ by Lemma 2.1, with equality attained in $D$. The second statement follows by the reflection symmetry of $E$. ∎

**Lemma 2.3 (Claim A).** If $t<\tau_{k-1}$, every gap of level $j\le k-1$ lies in $U_t$. Hence $U_t\supset H_{k-1}$, the union of the hulls of the level-$(k-1)$ clusters, up to finitely many points. [proved]
*Proof.* The gap lies in a level-$j$ cluster $C$ after sub-cluster $D_i$, $i\le m-1$. For $x$ in it, $G(\mathrm{end}C)-G(x)\ge G(\mathrm{end}C)-G(\mathrm{end}D_i)=(m-i)P_j>0$, since $t<\tau_{k-1}\le\tau_j$. ∎

**Lemma 2.4 (Claim B).** Let $\tau_k\le t<\tau_{k-1}$ with $1\le k\le K$. Let $g=(e,s)$ be a gap of level $\ge k$. Then $V_t\cap g=(e,e+S/t)$ and $U_t\cap g=(s-S/t,s)$, with $S/t\le d_k\le|g|$. On the outer half-lines, $U_t\cap(-\infty,\mathrm{start}E)$ and $V_t\cap(\mathrm{end}E,\infty)$ have length $S/t$, and the other two pieces are empty. [proved]
*Proof.* For $x\in g$: $G$ decreases on $(e,x)$ and $\inf_{y\le e}G=G(e)-S$ by Lemma 2.2. So $x\in V_t\iff G(x)>G(e)-S\iff x-e<S/t$. Similarly for $U_t$. Finally $S/t=(\rho_{k-1}/t-1)\ell_{k-1}\le(\rho_{k-1}/\tau_k-1)\ell_{k-1}=\delta\ell_{k-1}=d_k$. ∎

**Theorem 2.5.** For all $p\in(1,\infty)$, $m\ge2$, $\delta>0$, $K\ge1$:
$$\|M\chi_{E}\|_p^p\le c\,\bigl(1+\delta+\tau_K^{p-1}\bigr)|E|,\qquad \tau_K=\frac{(1+(1-1/m)\delta)^{-(K-1)}}{1+\delta}. \quad\text{[proved]}$$
*Proof.* Let $t\in[\tau_k,\tau_{k-1})$, $1\le k\le K$. By Lemmas 2.3 and 2.4, $V_t\setminus U_t$ lies in the gaps of level $\ge k$ and the right half-line. Each gap contributes $\min(|g|,2S/t)-S/t\le S/t$, the half-line contributes $S/t$, and there are $m^{K-k+1}-1$ gaps of level $\ge k$. So
$|V_t\setminus U_t|\le m^{K-k+1}S/t\le m^{K-k+1}d_k=\delta\,m^{K-k+1}\ell_{k-1}=\delta|E|/\rho_{k-1}\le\delta|E|/t$, because $t<\tau_{k-1}\le\rho_{k-1}$.
For $t<\tau_K$, use $|V_t\setminus U_t|\le|V_t|=|E|/t$. Lemma 1.4 then gives
$\|M\chi_E\|_p^p\le c|E|+\delta|E|\int_{\tau_K}^1pt^{p-2}dt+|E|\int_0^{\tau_K}pt^{p-2}dt\le c|E|(1+\delta+\tau_K^{p-1})$. ∎

**Corollary 2.6 (Theorem A).** $c_1(p)=p/(p-1)$; equivalently, Lerner's lower operator norm is $\|M\|^l_{L^p(\mathbb R)}=(p/(p-1))^{1/p}$. Given $\varepsilon>0$, take $\delta=\varepsilon/2$ and $K$ with $\tau_K^{p-1}\le\varepsilon/2$; then the ratio is $\le c(1+\varepsilon)$. Combine with Cor. 1.3. The same family works for all $p$ simultaneously. [proved]

*Mechanism.* At level $t\in[\tau_k,\tau_{k-1})$ the level set is the union of the level-$(k-1)$ hulls plus shadows of length $S/t\le\delta\ell_{k-1}$. The right maximal function already pays $|E|/t$ exactly (rising sun). The left maximal function adds only the far-side shadows, which have relative size $O(\delta)$, at every scale at once. Periodic arrays achieve this only for one $t$ at a time, which is why multiscale structure is needed for an $L^p$ statement. [proved for the hierarchical sets; the remark on periodic arrays is an elementary computation, not used]

## 3. Exact closed form and numerical confirmation

**Proposition 3.1.** For $t\in[\tau_k,\tau_{k-1})$ with $1\le k\le K$, put $s=(\rho_{k-1}/t-1)\ell_{k-1}\in(0,d_k]$. Then
$$|\{M\chi_E>t\}|=\frac{|E|}{t}+m^{K-k}\bigl[(m-1)\min(d_k-s,s)+s\bigr],$$
and for $0<t<\tau_K$, $|\{M\chi_E>t\}|=2|E|/t-\ell_K$.
Consequently $\|M\chi_E\|_p^p/|E|=c+X$ with
$X=\frac1m\bigl[J(0)+J(s^*)\sum_{i=1}^{K-1}r^{i(p-1)}\bigr]+c\,\tau_K^{p-1}-\tau_K^p/\rho_K$, where
$J(a)=\int_a^\delta p(1+\sigma)^{-p-1}\bigl[(m-1)\min(\delta-\sigma,\sigma)+\sigma\bigr]d\sigma$ and $s^*=\frac{\delta/m}{1+(1-1/m)\delta}$. [proved]
*Proof.* Lemmas 2.3–2.4 give the exact set. Level-$k$ gaps contribute $\min(d_k,2s)$; gaps of level $>k$ contribute $2s$, since $d_j\ge2d_k\ge2s$. For $t<\tau_K$ all gaps lie in $U_t$, and the outer shadows are $(\rho_K-t)\ell_K/t$ by Lemma 2.1. The formula for $X$ follows from the substitution $t=\rho_{k-1}/(1+\sigma)$ on each $[\tau_k,\tau_{k-1})$. ∎

Checks [numerical]:
- The pointwise formula agrees with the independent exact level-set code (`oned.level_data`) to relative error $\le1.1\cdot10^{-13}$ on about 600 values of $t$ for each of 6 configurations ($m=2,3,4,5$).
- The ratio agrees with direct quadrature to $10^{-5}$ (`closed_form_out.txt` Parts 1–2, `scan1d_out.txt`).
- Direct quadrature agrees with brute-force pointwise evaluation of $M\chi_E$ to 5 digits (`check_bruteforce_out.txt`).

Table [numerical], ratio$/c$ from Prop 3.1 (`closed_form_out.txt`), $m=2$:

| $\delta$ | $p$ | $K=10$ | $K=10^2$ | $K=10^3$ | $K=10^4$ | $K=\infty$ |
|---|---|---|---|---|---|---|
| 0.1 | 1.5 | 1.5323 | 1.1001 | 1.0460 | 1.0460 | 1.045988 |
| 0.01 | 1.5 | 1.6504 | 1.5206 | 1.0596 | 1.0050 | 1.004957 |
| 0.001 | 2 | 1.4975 | 1.4756 | 1.3035 | 1.0039 | 1.000500 |
| 0.001 | 3 | 1.3300 | 1.3017 | 1.1230 | 1.0005 | 1.000499 |

- As $K=\infty$ the excess is $\approx\frac{m+2}{4m}\delta$: $\delta/2$ for $m=2$, $5\delta/12$ for $m=3$. [numerical; leading term from a first-order expansion of $J$]
- For $p=2$, $m=2$, $K\to\infty$ the closed form simplifies exactly to ratio$/c=1+\delta/(2(1+\delta))$ (`p2_identity_check.py`, symbolic). This matches the $p=2$, $m=2$ rows of `closed_form_out.txt` for $\delta=0.4,0.1,0.01,0.001$. [proved by symbolic computation from Prop 3.1]
- Convergence in $K$ is slow, since $\tau_K^{p-1}\approx e^{-(p-1)K\delta/2}$. This is why direct 1D quadrature with $2^K$ intervals ($K\le16$) only shows the trend: ratio$/c=1.269$, $1.162$, $1.133$ at $\delta=0.4$, $K=16$ for $p=1.5,2,3$. [numerical]

## 4. Non-attainment

**Proposition 4.1.** If $0\le f\in L^p(\mathbb R)$ and $f\ne0$, then $\|Mf\|_p^p>c\|f\|_p^p$. [proved]
*Proof.* Equality would make both inequalities in Cor. 1.3 equalities. Since $Mf\ge M_Rf$ with equal finite $L^p$ norms, $Mf=M_Rf$ a.e. The mirror chain gives $Mf=M_Lf$ a.e., hence $M_Lf=M_Rf$ a.e.
Fix $t>0$ and let $G,U_t,V_t$ be as in Lemma 1.2. Let $\mathfrak m(x)=\sup_{y\ge x}G$ and $\mathfrak n(x)=\inf_{y\le x}G$. Then $U_t=\{G<\mathfrak m\}$, $V_t=\{G>\mathfrak n\}$, and $U_t=V_t$ a.e.
Both $\mathfrak m$ and $\mathfrak n$ are nonincreasing and $t$-Lipschitz, because $G(y)-G(x)\ge-t(y-x)$ for $y>x$. They are locally constant on $U_t$ and $V_t$ respectively, and equal $G$ on the complements. Hence $\mathfrak m'=(f-t)1_{U_t^c}=(f-t)1_{V_t^c}=\mathfrak n'$ a.e., so $\mathfrak m-\mathfrak n\equiv\kappa\ge0$.
If $\kappa>0$, every point lies in $U_t\cup V_t$, so $U_t=\mathbb R$ a.e., contradicting $|U_t|<\infty$. If $\kappa=0$, then $G=\mathfrak m$ everywhere, so $U_t=\emptyset$.
Thus $M_Rf\le t$ for every $t>0$, so $f=0$. ∎
(So "$M_Lf=M_Rf$ a.e." already forces $f=0$. Near-extremizers must have nearly coinciding one-sided level sets, which is what the shadows in §2 quantify.)

## 5. Other test functions

- $f=\chi_{[0,1]}$: $M f(x)=1/(1+\mathrm{dist}(x,[0,1]))$, so the ratio is $1+2/(p-1)=(p+1)/(p-1)$. [proved] (Reproduced numerically, `oned_sanity_out.txt`.)
- $f_\varepsilon=x^{-1/p}\chi_{(\varepsilon,1)}$: $\|f_\varepsilon\|_p^p=\log(1/\varepsilon)$ and $M_Lf_\varepsilon(x)\ge\frac{p}{p-1}\frac{x^{1-1/p}-\varepsilon^{1-1/p}}{x-\varepsilon}$. Hence $\liminf\|Mf_\varepsilon\|_p^p/\|f_\varepsilon\|_p^p\ge c^p>c$. Power-type truncations are far from extremal; Hardy's operator alone already costs $c^p$. [proved]
- Extremizing sequences must have gaps at all scales with relative size $\to0$ (Cantor-like sets of dimension $\to1$). [heuristic, consistent with §2–4]

## 6. $n=2$ (strong maximal function)

### 6.1 Known upper bound
$M_S(f\otimes g)=Mf\otimes Mg$, so $c_2(p)\le c_1(p)^2=c^2$. With Theorem A this is exactly NOTE §2's $(p/(p-1))^n$ bound at $n=2$. [proved; known]
For products the loss is genuinely multiplicative. With $e(t):=t|\{M_S\chi_F>t\}|/|F|$, $e\approx1$ for the factors gives $e_{A\times A}(t)\approx1+\log(1/t)$, and $\int_0^1pt^{p-2}(1+\log\tfrac1t)dt=c^2$. [heuristic; consistent with the exact tensorization]

### 6.2 Rigorous numerical bracket (`strong2d.py`)
Let $f$ be constant on unit pixels of an $N\times N$ grid and $0$ outside. For $x$ in pixel $(c,r)$:
$$\mathrm{Low}(c,r)\le M_Sf(x)\le\mathrm{Up}(c,r).$$
- $\mathrm{Low}$ is the maximum, over grid row-intervals $J\ni r$, of $\max(M^d_Lg_J(c),M^d_Rg_J(c))$.
- $\mathrm{Up}$ is the maximum of $\max\bigl(g_J(c),M^d_Rg_J(c+1),M^d_Lg_J(c-1)\bigr)$ over grid $J$ with $J\ni r$, $J=[r+1,\cdot]$, or $J=[\cdot,r-1]$.
- Here $g_J$ is the column average over $J$, and $M^d_R$, $M^d_L$ are discrete one-sided maxima, computed in $O(N)$ by a monotone stack. The total cost is $O(N^3)$. [proved; the proof below is a sketch with routine details omitted]

*Proof sketch.* For fixed $I$, the average over $I\times J$ is a Möbius, hence monotone, function of each endpoint of $J$ inside a pixel row. So the supremum is over $J$ with endpoints in $\mathbb Z\cup\{x_2\}$; the same holds for $I$.
An endpoint at $x_2$ splits $J$ into a convex combination of row $r$ and a grid interval starting at $r+1$ (or ending at $r-1$). Sublinearity of the 1D maximal function then reduces to grid $J$.
In 1D, an endpoint at $x_1$ gives a convex combination of $g(c)$ and an average starting at $c+1$ (or ending at $c-1$).
If $\mathrm{Up}\le t$ on the boundary pixels, then $\{M_Sf>t\}$ lies inside the grid, because shrinking a rectangle to the grid box keeps its mass and decreases its area.
Validation: for an $n\times n$ square, the exact $e(t)$ (from tensorization) lies inside the bracket at all tested $t$, e.g. $t=0.6$, $n=64$: $[2.595,2.682]\ni2.643$ (`test2d_square_out.txt`). [numerical]

### 6.3 Diagonal stripes reduce to a 1D trapezoid operator
For $g\ge0$ on $\mathbb R$ define
$M_Tg(u)=\sup\{\int g\,dT:\ T=\mathrm{law}(X+Y),\ X\sim U[\alpha,\alpha+a],\ Y\sim U[\beta,\beta+b],\ a,b>0,\ u\in\mathrm{supp}\,T\}$.
Then $M_T\ge M$ (let $b\to0$). [proved]

**Proposition 6.3.** Let $A\subset\mathbb R$ be bounded with $|A|>0$ and $L>0$. Let $f_L(x,y)=\chi_A(x+y)\chi_{[0,L]}(x-y)$, so $\|f_L\|_1=|A|L/2$.
(a) $M_Sf_L(x,y)\le M_T\chi_A(x+y)$, with equality for $L=\infty$.
(b) If $x-y\notin[-\Delta,L+\Delta]$, then $M_Sf_L(x,y)\le2|A|/\Delta$.
(c) For $0<t_0<1$,
$$\frac{\|M_Sf_L\|_p^p}{\|f_L\|_p^p}\le\Bigl(1+\tfrac{4|A|}{t_0L}\Bigr)\int_{t_0}^1pt^{p-2}e^A_T(t)\,dt+C_0\int_0^{t_0}pt^{p-2}(1+\log\tfrac1t)\,dt,\qquad e^A_T(t):=\frac{t\,|\{M_T\chi_A>t\}|}{|A|},$$
where $C_0$ is the absolute constant in $|\{M_S\chi_F>t\}|\le C_0|F|t^{-1}(1+\log\frac1t)$. [proved]
*Proof.* (a) The average of $\chi_A(x+y)$ over $R=[\alpha,\alpha+a]\times[\beta,\beta+b]$ is $\int\chi_A\,dT_R$, and $R\ni(x,y)$ forces $x+y\in\mathrm{supp}\,T_R$; monotonicity gives the inequality. (b) A rectangle containing $(x,y)$ and meeting the band has $a+b>\Delta$. The density of $T_R$ is $\le1/\max(a,b)<2/\Delta$. (c) For $t\ge t_0$, (a) and (b) with $\Delta=2|A|/t$ put $\{M_Sf_L>t\}$ inside a set of area $\frac12|\{M_T\chi_A>t\}|(L+4|A|/t)$. For $t<t_0$ use the classical $L\log L$ weak-type bound for $M_S$. ∎

So if sets $A_j$ and $t_j\to0$ satisfy $\sup_{t\in[t_j,1)}e^{A_j}_T(t)\to1$, then $c_2(p)=p/(p-1)$: let $L\to\infty$, then $j\to\infty$. [proved implication]
Any non-axis direction gives the same kernel family, since $a,b$ are free. Useful reformulation: for a center $c$ let $F_c(L)=|A\cap[c-\frac L2,c+\frac L2]|$. Then $M_T\chi_A(u)>t$ iff there exist $c$ and $0\le L_1<L_2$ with $|u-c|\le L_2/2$ and $\int_{L_1}^{L_2}(F_c(L)-tL)\,dL>0$. This uses the layer-cake form $\int\chi_A\,dT=\frac{1}{2ab}\int_{|a-b|}^{a+b}F_c$, where $c$ is the center of $T$, with $L_1=|a-b|$, $L_2=a+b$ and $2ab=\int_{L_1}^{L_2}L\,dL$. It is a rising-sun condition for $\Phi_c(L)=\int_0^L(F_c-tL')\,dL'$. [proved]

### 6.4 Numerical results
(i) $M_T$ vs $M$ on the hierarchical sets, $m=2$. The discrete trapezoid operator equals the grid-rectangle strong maximal function of the infinite pixel-stripe image (`trap1d*.py`). [numerical]

| $\delta$ (K, level-0 cells $q$) | $\sup_t(e_{box}-1)$ (exact) | $\sup_t(e_T-1)$ | mean $(e_T-1)$ | $\sup(e_T-1)/\delta$ |
|---|---|---|---|---|
| 1/4 (4, 48) | 0.112 | 0.268 | 0.215 | 1.07 |
| 1/8 (4, 96) | 0.060 | 0.162 | 0.138 | 1.30 |
| 1/16 (4, 128) | 0.030 | 0.097 | 0.083 | 1.55 |
| 1/32 (6, 32 / 48) | 0.015–0.020 | 0.052–0.058 | 0.042–0.047 | 1.66–1.86 |

- Here $t$ ranges over $[1.02\rho_K,1)$.
- Resolution study at $\delta=1/4$: $q=24\to48$ changes $e_T$ by $\le0.02$, and the discrete box curve converges to the exact one (`trap1d_res_out.txt`).
- More levels do not accumulate loss: at $\delta=1/8$, $K=6$ gives $e_T\in[1.11,1.15]$ on $[0.75,1)$, comparable to $K=4$ ($[1.13,1.16]$ on $[0.8,1)$).
- Fit: $\sup(e_T-1)$ shrinks by a factor 0.61, 0.60, 0.54–0.60 per halving of $\delta$, consistent with $O(\delta\log\frac1\delta)$ and not with a positive limit.

(ii) Direct 2D brackets for the continuous $M_S$ (`exp2d_out.txt`), with $A$ = hierarchical, $\delta=1/4$, $K=4$, $q=24$, and $t\in[0.655,1)$. Values are the bracket for $\int_{t_0}^1pt^{p-2}e\,/\int_{t_0}^1pt^{p-2}$ at $p=1.5$:

| set | bracket |
|---|---|
| 1D box ($A$ itself, exact) | 1.065 |
| 1D trapezoid $M_T$ (discrete) | 1.178 |
| stripes $\{x+y\in A,\ \lvert x-y\rvert\le 2\ell_K\}$ | [1.185, 1.226] |
| product $A\times A$ | [1.352, 1.456] |
| $45^\circ$ product $\{x+y\in A,\ x-y\in A\}$ | [1.441, 1.589] |

- The stripes' lower bracket reproduces the 1D trapezoid curve pointwise, so truncation costs little.
- Products and rotated products are rigorously worse than stripes for this $A$, since the brackets are disjoint.
- Their $e(t)$ grows as $t$ decreases (product $e(0.7)\in[1.63,1.69]$ vs stripes $[1.20,1.22]$). [numerical]

### 6.5 Heuristics
- Products: row sections are copies of $A$, but whole rows are empty. The 2D level set is $\{\phi(x)\phi(y)>t\}$, giving the $\log(1/t)$ loss of §6.1. [heuristic]
- Rotated products: row sections $(A-y)\cap(A+y)$ contain slivers at every scale, which behave like isolated intervals. [heuristic]
- Stripes: every row and column section is a translate of $A$. The only extra loss comes from trapezoid kernels being lighter-tailed than boxes. A triangle centered on a level-$(k-1)$ cluster reaches about $\ell_{k-1}\sqrt\delta$ beyond it, but only near the bottom of the active $t$-window $[\tau_k,\tau_{k-1})$. That covers gaps of about $\frac12\log_2\frac1\delta$ further levels, predicting excess $O(\delta\log\frac1\delta)$, which matches the trend in (i). [heuristic]

### 6.6 Conjecture
**Conjecture T.** For the hierarchical sets $A=E(2,\delta,K)$: $\sup_{t\in[1.02\rho_K,1)}e^A_T(t)\le1+C\delta\log(2/\delta)$, uniformly in $K$.
By Prop. 6.3 with $t_0=1.02\rho_K\to0$, Conjecture T implies **$c_2(p)=p/(p-1)$**. [conditional on Conjecture T; Conjecture T itself: numerical evidence only, §6.4(i)]
The same reduction with $f=\chi_A(x_1+\dots+x_n)$ times a truncation gives kernels that are laws of sums of $n$ uniforms. This suggests $c_n(p)=p/(p-1)$ for all $n$. [conjecture, untested for $n\ge3$]
Answer to Task 2: the numerics do **not** indicate that $c_2(p)$ must exceed $p/(p-1)$. The excess seen in products is an artefact of axis-parallel product structure, and $45^\circ$ stripes over 1D near-extremizers appear to reach $p/(p-1)$. This is unproved.

## 7. Files (`code_B/`) and reproduction
- `oned.py`: exact level sets $|U_t|,|V_t|,|U_t\cup V_t|$ for unions of intervals, hierarchical sets, and quadrature. Sanity output in `oned_sanity_out.txt`.
- `check_bruteforce.py`: pointwise brute force vs level sets (`check_bruteforce_out.txt`).
- `scan1d.py`: direct quadrature for $m=2$, $\delta=0.4$, $K\le16$ (`scan1d_out.txt`).
- `closed_form.py`: Prop 3.1, its validation, and tables (`closed_form_out.txt`). `p2_identity_check.py`: symbolic $p=2$, $m=2$, $K=\infty$ identity (`p2_identity_check_out.txt`; needs sympy).
- `trap1d.py`, `trap1d_res.py`, `trap1d_delta.py`: discrete box vs trapezoid operators (`trap1d_out.txt`, `trap1d_res_out.txt`, `trap1d_delta_out.txt`). Run with `python3 trap1d_res.py <delta> <K> <q list>` and `python3 trap1d_delta.py <delta:K:q> ...`.
- `strong2d.py`: $O(N^3)$ bracket for the continuous $M_S$ of pixel images. `test2d_square.py` validates it (`test2d_square_out.txt`). `exp2d.py` runs product, diamond and stripes experiments (`exp2d_out.txt`): `python3 exp2d.py 0.25 4 24 product,diamond,stripes 2.0`.
- Dependencies: numpy, scipy, numba. All runs take $\le2$ min on 8 cores.
