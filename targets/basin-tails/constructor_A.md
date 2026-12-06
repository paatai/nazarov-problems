# Constructor A — tails of $N_0$ (NSV Question 12.4)

Author role: constructor A (also note-writer). Status: in progress; sections are saved as they are completed.
Tags: [proved] = complete proof written here (pending hostile audit + blind reconstruction), [conditional on X],
[numerical] (evidence only), [failed], [heuristic].

## 0. Summary of results (updated at the end)
- **Theorem U** [proved, given NSV's long gradient curve theorem] There are absolute constants $C,c>0$ with
  $\mathbb P(N_0\ge N)\le C\exp\big(-c\sqrt N(\log N)^{3/2}\big)$ for all $N\ge2$.
- **Theorem L** [proved] There is an absolute constant $C$ with
  $\mathbb P(N_0\ge N)\ge\exp\big(-\tfrac12N^2\log N-CN^2\big)$ for all $N\ge2$. (Section 3–5.)
- Hence $c\sqrt N(\log N)^{3/2}\le-\log\mathbb P(N_0\ge N)\le\frac12N^2\log N+CN^2$. The order of decay remains open.

## 1. Conventions
We use the definitions and the almost sure structure theory of `paper/gef-basins/main.tex` (cited as [P]):
$f$ is the GEF, $U=U_f=\log|f|-\frac12|z|^2$, $X=-\nabla U=z-\overline{f'/f}$, gradient curves are integral curves of $X$,
$B(a)$ is the basin of the zero $a$, $a_0$ is the sink of the basin containing $0$, $N(a)$ is the number of basins neighbouring
$B(a)$ ("two basins are neighbours if they have a common gradient curve on the boundary", NSV §12.3), $N_0=N(a_0)$.
$\mathcal P_0$ is the full-measure, translation- and phase-invariant set of [P, §6] (all zeros simple, critical points
nondegenerate and isolated, every gradient curve bounded, no saddle–saddle connection, every basin open, simply connected,
bounded by finitely many gradient curves, of area $\pi$, the basins disjoint and covering $\mathbb C$ up to a null set, $0$ in a basin).
$N_0$ is a random variable [P, Lemma 6.7 ("Nmeas")].

Facts from [P] used below (all for $f\in\mathcal P_0$):
- (F1) [P, Lemma "NS", eq. (6.1)] For every zero $a$:
  $N(a)=\#\{b\in\mathcal Z_f\setminus\{a\}:\ n(s,a)\,n(s,b)\ge1\text{ for some saddle }s\}$, where $n(s,a)\in\{0,1,2\}$ is the number of
  descending separatrices of $s$ that terminate at $a$. In particular: **if $s_1,\dots,s_N$ are saddles such that $s_k$ has one
  descending separatrix terminating at $a$ and the other at $b_k$, with $b_1,\dots,b_N$ distinct and different from $a$, then $N(a)\ge N$.**
- (F2) [P, Lemmas "flow", "sink", "zerodisk", "trap", "box"] deterministic tools, restated where used.
- (F3) [P, Lemma "support"] and translation covariance $T_wf(z)=f(z+w)e^{-z\bar w-|w|^2/2}$, $U_{T_wf}=U_f(\cdot+w)$, $T_w$ preserves the law.

NSV results used (verified in `data/src/P037/intro_a.tex`):
- (NSV-LC) [NSV, Theorem "long gradient curve", label `th.longcurve`] There are absolute $C_0,c_0>0$ such that for $R\ge1$ the
  probability of the event that there exists a gradient curve joining $\partial Q(0,R)$ with $\partial Q(0,2R)$ is at most
  $C_0e^{-c_0R(\log R)^{3/2}}$; $Q(w,s)$ is the closed square of centre $w$ and side $2s$. (If the event is not measurable, read
  outer probability $\mathbb P^*$, as in [P, Prop. 4.1].) By translation invariance the same bound holds for $Q(w,R),Q(w,2R)$, any $w$.
- (NSV-P) [NSV, Theorem "partition"] almost surely all basins have area $\pi$ (included in $\mathcal P_0$).

## 2. Theorem U (upper bound) [proved, given NSV-LC]

**Lemma U1 (deterministic).** Let $f\in\mathcal P_0$ and $\rho>0$. Suppose every basin $B$ with $\overline B\cap\bar D(0,\rho)\ne\emptyset$
has $\operatorname{diam}B\le\rho$. Then $N_0\le4\rho^2-1$.

*Proof.* $0\in B(a_0)$ and $\overline{B(a_0)}\ni0$, so by hypothesis $\operatorname{diam}B(a_0)\le\rho$ and $\overline{B(a_0)}\subset\bar D(0,\rho)$.
If $B(b)$ is a neighbour of $B(a_0)$, they have a common gradient curve $\gamma\subset\partial B(a_0)\cap\partial B(b)$, so
$\overline{B(b)}$ meets $\overline{B(a_0)}\subset\bar D(0,\rho)$; by hypothesis $\operatorname{diam}B(b)\le\rho$, hence
$B(b)\subset\bar D(0,2\rho)$. The $N_0+1$ sets $B(a_0)$ and its neighbours are pairwise disjoint (distinct basins are disjoint),
each has area $\pi$, and all lie in $\bar D(0,2\rho)$. Hence $(N_0+1)\pi\le4\pi\rho^2$. $\square$

**Lemma U2 (probabilistic).** There are absolute $C_1,c_1>0$ such that for $\rho\ge256$
$$\mathbb P^*\big(\exists\text{ basin }B:\ \overline B\cap\bar D(0,\rho)\ne\emptyset,\ \operatorname{diam}B>\rho\big)\le C_1e^{-c_1\rho(\log\rho)^{3/2}}.$$

*Proof.* Work on $\mathcal P_0$ (its complement is null). Let $B=B(b)$ be such a basin and $d=\operatorname{diam}B$; $d<\infty$ since
basins are bounded. Choose $j\ge0$ with $2^j\rho<d\le2^{j+1}\rho$. Since $d\le2\sup_{z\in B}|z-b|$, there is $z\in B$ with
$|z-b|>2^{j-1}\rho$; $z\ne b$, and the gradient curve $\Gamma$ through $z$ terminates at $b$. Put $R_j=2^j\rho/16\ (\ge16)$.
Since $\overline B$ meets $\bar D(0,\rho)$ and has diameter $d$, $|b|\le\rho+2^{j+1}\rho\le2^{j+2}\rho=64R_j$. Choose
$w\in R_j\mathbb Z^2$ with $|b-w|_\infty\le R_j/2$; then $b$ is an interior point of $Q(w,R_j)$, and
$$|z-w|_\infty\ge\frac{|z-b|}{\sqrt2}-\frac{R_j}2>\Big(\frac{8}{\sqrt2}-\frac12\Big)R_j>2R_j ,$$
so $z\notin Q(w,2R_j)$. As $\Gamma$ passes through $z$ and converges to $b$, it enters the interior of $Q(w,R_j)$; hence an arc of
$\Gamma$ joins $\partial Q(w,2R_j)$ with $\partial Q(w,R_j)$. The point $w$ ranges over the grid points with $|w|_\infty\le64.5R_j$,
at most $129^2$ of them. By (NSV-LC) and translation invariance, the outer probability of the event is at most
$$\sum_{j\ge0}129^2C_0e^{-c_0R_j(\log R_j)^{3/2}}\le129^2C_0\sum_{j\ge0}e^{-c_02^jA},\qquad A=R_0(\log R_0)^{3/2},\ R_0=\rho/16,$$
using $R_j(\log R_j)^{3/2}\ge2^jR_0(\log R_0)^{3/2}$. For $\rho\ge256$ we have $R_0\ge16$, $A\ge16$, and
$\sum_je^{-c_02^jA}\le e^{-c_0A}\sum_{j\ge0}e^{-c_0jA}\le e^{-c_0A}/(1-e^{-16c_0})$; also $\log R_0=\log\rho-\log16\ge\frac12\log\rho$, so
$A\ge\frac{\rho}{16}(\tfrac12\log\rho)^{3/2}$. $\square$

**Theorem U.** For all $N\ge2$, $\mathbb P(N_0\ge N)\le C\exp(-c\sqrt N(\log N)^{3/2})$ with absolute $C,c>0$.

*Proof.* For $N\ge4\cdot256^2$ put $\rho=\sqrt N/2\ge256$. Then $N\ge4\rho^2>4\rho^2-1$, so by Lemma U1, on $\mathcal P_0$ the event
$\{N_0\ge N\}$ is contained in the event of Lemma U2. Hence $\mathbb P(N_0\ge N)\le C_1e^{-c_1(\sqrt N/2)(\log(\sqrt N/2))^{3/2}}$, and
$\log(\sqrt N/2)\ge\frac14\log N$ for $N\ge16$. For $2\le N<4\cdot256^2$ enlarge $C$. $\square$

*Remarks.* (i) No saddle counting is needed; the proof uses only that the $N_0$ neighbours are disjoint sets of area $\pi$
touching $B(a_0)$. The bound $\mathbb P(N_0\ge N)\le\mathbb P(\text{some basin near }0\text{ has diameter}\gtrsim\sqrt N)$ is the
best this argument can give: a basin of diameter $\rho$ and area $\pi$ can, as far as area alone is concerned, be within distance
$1$ of $\asymp\rho^2$ unit cells (a space-filling tentacle). (ii) The open-problem paragraph of [P, §10.3] proposed the same rate
via a (missing) large-deviation bound for saddle counts; Lemma U1 removes the need for it.
