# Blind reconstruction C — `maximal-lower-bound` (level 1)

Role: blind reconstructor C. Level: **1**. I was given only the original hypotheses and the claimed conclusion.
Phase 1 below was written before I opened any other file in `targets/maximal-lower-bound/`. The only sources I used were
`targets/ROLES.md` and the TeX of Ivanisvili–Jaye–Nazarov (arXiv:1602.05895, `data/src/P107/main.tex`, cited as "IJN").
Scratch code is in `/tmp/blindC/` (not in the repository).

**Statement checked.** For $1<p<\infty$ and $n\ge 1$,
$$c_n(p)=\inf\Big\{\tfrac{\|M_Sf\|_p^p}{\|f\|_p^p}:\ 0\le f\in L^p(\mathbb R^n),\ f\ne0\Big\},\qquad
M_Sf(x)=\sup_{B\ni x}\frac1{|B|}\int_B|f| ,$$
where $B$ runs over axis-parallel boxes with arbitrary side lengths. **Claim:** $c_n(p)=\frac p{p-1}$ for every $n\ge1$.

## Phase 1 verdict

**The claim is true; I reconstructed a complete proof.** [proved, §§1–7 of this file]

* $c_n(p)\ge \frac p{p-1}$ is IJN Corollary 1.4 (parallelepipeds with fixed edge directions, here the coordinate directions).
  §1 re-derives it independently in a few lines from the 1D case.
* $c_n(p)\le\frac p{p-1}$: for parameters $m\to\infty$, $K=m^2$, $N=m\lceil e^{3m}\rceil$, I construct sets
  $E=E(n,m,N,K)\subset[0,1]^n$ with $\|M_S\mathbf 1_E\|_p^p\le(\frac p{p-1}+o(1))|E|$ (Theorem 6, Corollary 7).
  The removal rule is new compared with the 1D construction. In every cell, the subcube with index $a\in\{0,\dots,N-1\}^n$ is
  removed iff $a_1+\dots+a_n\equiv0 \pmod m$. Then every axis-parallel line sees exactly the 1D Cantor-type structure with
  relative gaps $1/m$, and **every axis-parallel crossing of a cell carries exactly the bulk density** (Lemma 1). That exact
  balance is what makes thin, eccentric boxes harmless.

IJN write, right after Corollary 1.4, "We wonder if the constant $(\frac p{p-1})^{1/p}$ is the best possible". The construction
answers this positively for axis-parallel boxes, and by a linear change of variables for every family of parallelepipeds with
fixed edge directions. I did not check novelty; that is the literature role's job.

---

## 0. Notation

For a box $B=\prod_{k=1}^n I_k$, $w_k=|I_k|>0$ and $w_{\max}=\max_k w_k$. $M$ is the 1D uncentered maximal operator, and
$M^{(k)}$ is $M$ acting in the variable $x_k$. $\mathcal H^1$ is length on a line. Null sets (cell boundaries, lines lying in grid
hyperplanes) are ignored without comment. $M_S\mathbf 1_E$ is lower semicontinuous, hence measurable.

## 1. Lower bound (given; independent check) [proved]

Let $0\le f\in L^p(\mathbb R^n)$ and write $x=(x_1,x')$. Take an interval $I$ with rational endpoints. The function
$g_I(x')=\int_I f(s,x')\,ds$ is in $L^1_{loc}(\mathbb R^{n-1})$. By Lebesgue differentiation with centered cubes
$Q_r(x')$, for a.e. $x'$ (simultaneously for all rational $I$):
$$M_Sf(x_1,x')\ \ge\ \lim_{r\to0}\frac{1}{|I||Q_r|}\int_{I\times Q_r(x')}f=\frac{g_I(x')}{|I|}\qquad\text{for all }x_1\in I.$$
Approximating arbitrary intervals by rational ones gives $M_Sf(x_1,x')\ge M[f(\cdot,x')](x_1)$ for a.e. $x'$ and all $x_1$.
The given 1D bound $\|Mg\|_p^p\ge\frac p{p-1}\|g\|_p^p$ (Lerner's rising-sun argument, IJN Remark 1) and Fubini then give
$\|M_Sf\|_p^p\ge\frac p{p-1}\|f\|_p^p$.

## 2. What a near-extremizer must look like (heuristic, not used in the proof)

* **Tensor products fail.** Box averages factor, so $M_S(g_1\otimes\dots\otimes g_n)=Mg_1\otimes\dots\otimes Mg_n$. The ratio is
  therefore $\prod_k\|Mg_k\|_p^p/\|g_k\|_p^p\ge(\frac p{p-1})^n$. The same factorization shows that $g(x_1)\mathbf 1_{[0,L]^{n-1}}(x')$
  costs an extra factor $(\frac{p+1}{p-1})^{n-1}$.
* **What is needed.** $\int\max_k(M^{(k)}\mathbf 1_E)^p\le\int(M_S\mathbf 1_E)^p$, and each $\int(M^{(k)}\mathbf 1_E)^p\ge\frac p{p-1}|E|$.
  So a near-extremizer needs $M_S\mathbf 1_E\approx M^{(k)}\mathbf 1_E$ for **all** $k$ at once. Holes must be 1D gaps in every
  coordinate direction simultaneously. Also no axis-parallel line may carry more than the bulk density, because thin boxes
  detect line densities.
* **Streets fail.** Holes shaped as a grid of "streets" violate both requirements: a street point is a gap in one direction only,
  and lines between streets have density $\approx\sqrt{\text{bulk}}$ per level. This gives a heuristic ratio $\frac{p+1}{p-1}$ in 2D.
* **The fix.** Removing subcubes with $a_1+\dots+a_n\equiv0\pmod m$ (a "Latin" pattern) satisfies both requirements exactly.

## 3. The construction

Fix integers $m\ge2$, $N\ge48$ with $m\mid N$, and $K\ge2$. Put
$$q=1-\tfrac1m,\qquad \ell_j=N^{-j},\qquad \rho_j=q^{K-j}\ (0\le j\le K),\qquad c=\frac{6}{qN},\qquad \eta=4c=\frac{24}{qN}\le1 .$$

**Cells and holes.** $Q_0=[0,1)^n$ is the only level-0 cell. A level-$j$ cell $Q=z+[0,\ell_j)^n$ ($j<K$) has the $N^n$ children
$Q^{(a)}=z+\ell_{j+1}(a+[0,1)^n)$, $a\in\{0,\dots,N-1\}^n$:

* if $a_1+\dots+a_n\not\equiv0\pmod m$, then $Q^{(a)}$ is a **level-$(j+1)$ cell**;
* if $a_1+\dots+a_n\equiv0\pmod m$, then $Q^{(a)}$ is a **hole of level $j$** (a cube of side $\ell_{j+1}$).

Let $E_j$ be the union of the level-$j$ cells, $H_j=E_j\setminus E_{j+1}$ the union of the holes of level $j$, and $E=E_K$.

**Basic facts.**

* **(F1)** Fix $k$ and the indices $a_i$, $i\ne k$. Along this row of $N$ children, the holes are exactly those with $a_k$ in one
  residue class mod $m$. Hence each row contains exactly $N/m$ holes, periodically, every $m$-th child. Each level-$j$ cell has
  $qN^n$ child cells, so $|E_j|=q^j$, $|H_j|=q^j/m$, and $|E|=q^K=\rho_0$.
* **(F2)** $|E\cap Q|=\rho_j|Q|$ for every level-$j$ cell $Q$.
* **(F3)** $\mathbb R^n=E\sqcup H_0\sqcup\dots\sqcup H_{K-1}\sqcup(\mathbb R^n\setminus Q_0)$.
* For $n=1$ this is exactly the given 1D hierarchical Cantor-type set with relative gaps $1/m$.

## 4. Crossings, segments, boxes [proved]

A line $L$ parallel to $e_k$ is in *general position* if it lies in no hyperplane $\{x_i=t\}$ with $i\ne k$, $t\in\ell_K\mathbb Z$.
Almost every line parallel to $e_k$ is in general position.

**Lemma 1 (exact crossings).** Let $Q$ be a level-$j$ cell ($0\le j\le K$) and $L\parallel e_k$ a line in general position meeting
$Q$. Then $\mathcal H^1(E\cap L\cap Q)=\rho_j\ell_j$.

*Proof.* Downward induction on $j$. For $j=K$: $E\cap Q=Q$, so the mass is $\ell_K=\rho_K\ell_K$. For $j<K$: $L\cap Q$ is the union
of the crossings of the $N$ children in one row (F1). Exactly $N/m$ of them are holes. The other $qN$ are level-$(j+1)$ cells,
each contributing $\rho_{j+1}\ell_{j+1}$. The total is $qN\rho_{j+1}\ell_j/N=\rho_j\ell_j$. $\square$

**Lemma 2 (segments).** Let $0\le i\le K-1$, $L\parallel e_k$ in general position, and $S\subset L$ a segment. Then
$$\mathcal H^1(E\cap S)\le\rho_i\,\mathcal H^1(S\cap E_i)+6\rho_{i+1}\ell_{i+1}.$$

*Proof.* Split $S\cap E_i$ over the level-$i$ cells $Q$ that $S$ meets.

* If $L\cap Q\subset S$, Lemma 1 gives exactly $\rho_i\,\mathcal H^1(S\cap Q)$.
* At most two cells contain an endpoint of $S$. For such a cell, $T=S\cap Q$ is a segment in the row $L\cap Q$ of $N$ consecutive
  child crossings. Let $\kappa$ be the number of child crossings contained in $T$. They are consecutive, so by (F1) at least
  $\lfloor\kappa/m\rfloor$ of them are holes. Hence at most $\kappa-\lfloor\kappa/m\rfloor\le q\kappa+1$ are cells, each carrying
  $\rho_{i+1}\ell_{i+1}$ (Lemma 1).
* At most two further children meet $T$ partially. Each carries at most the mass of its full crossing, so at most
  $\rho_{i+1}\ell_{i+1}$.

So $\mathcal H^1(E\cap T)\le(q\kappa+3)\rho_{i+1}\ell_{i+1}\le\rho_i\mathcal H^1(T)+3\rho_{i+1}\ell_{i+1}$, using
$q\rho_{i+1}=\rho_i$ and $\kappa\ell_{i+1}\le\mathcal H^1(T)$. Summing over the cells gives the claim. $\square$

**Lemma 3 (boxes).** For every box $B$, every direction $k_0$, and every $0\le i\le K-1$,
$$|E\cap B|\le\rho_i|E_i\cap B|+6\rho_{i+1}\ell_{i+1}\,\frac{|B|}{w_{k_0}} .$$

*Proof.* Apply Fubini over the lines parallel to $e_{k_0}$. Each slice is a segment of length $w_{k_0}$, the slices form a set of
$(n-1)$-measure $|B|/w_{k_0}$, and Lemma 2 applies to a.e. slice. $\square$

The point of Lemma 3: thin or eccentric boxes pay only an additive error proportional to $|B|/w_{\max}$. This is because no line
carries more than the bulk density, which is exactly where product or street constructions break.

## 5. $M_S\mathbf 1_E$ on the holes [proved]

For a hole $R$ of level $j$ and $x\in\operatorname{int}R$, let $a_k(x)\in(0,\ell_{j+1}/2]$ be the distance from $x_k$ to the
nearer endpoint of the $k$-th side of $R$.

**Proposition 4.** Let $0\le j\le K-1$, $R$ a hole of level $j$, and $x\in\operatorname{int}R$ with
$\prod_{k=1}^n\min\{1,4a_k(x)/\ell_{j+1}\}\ge\eta$. Then $M_S\mathbf 1_E(x)\le(1+\eta)\rho_{j+1}$.

*Proof.* If $j=K-1$ the claim is trivial since $\rho_K=1$. Let $j\le K-2$ and $B\ni x$. Lemma 3 with $i=j+1$ and $k_0$ a
longest side gives
$$|E\cap B|\le\rho_{j+1}A+\mathrm{Err},\qquad A=|E_{j+1}\cap B|,\qquad
\mathrm{Err}=6\rho_{j+2}\ell_{j+2}\frac{|B|}{w_{\max}}=\frac{6}{qN}\,\rho_{j+1}\,\ell_{j+1}\frac{|B|}{w_{\max}} .$$

*Case 1: $w_{\max}\ge\ell_{j+1}/4$.* Then $\mathrm{Err}\le\frac{24}{qN}\rho_{j+1}|B|=\eta\rho_{j+1}|B|$, so
$|E\cap B|\le(1+\eta)\rho_{j+1}|B|$.

*Case 2: $w_{\max}<\ell_{j+1}/4$.* Since $R\cap E_{j+1}=\emptyset$,
$$|B|-A\ge|B\cap R|\ge\prod_k\min(w_k,a_k),$$
because the $k$-th side of $B$ contains $x_k$ and meets $[x_k-a_k,x_k+a_k]$ in length $\ge\min(w_k,a_k)$.

* If $w_k\le a_k$ for all $k$, then $B\subset\bar R$ and $|E\cap B|=0$.
* Otherwise $S=\{k:w_k>a_k\}\neq\emptyset$. For $k\in S$, $a_k<w_{\max}<\ell_{j+1}/4$, so $4a_k/\ell_{j+1}<1$. Therefore
$$\frac{|B\cap R|}{|B|}\ge\prod_{k\in S}\frac{a_k}{w_k}\ge\prod_{k\in S}\frac{a_k}{w_{\max}}
=\Big(\frac{\ell_{j+1}}{4w_{\max}}\Big)^{|S|}\prod_{k\in S}\frac{4a_k}{\ell_{j+1}}
\ge\frac{\ell_{j+1}}{4w_{\max}}\prod_{k=1}^n\min\Big\{1,\frac{4a_k}{\ell_{j+1}}\Big\}\ge\frac{\eta\,\ell_{j+1}}{4w_{\max}}
=\frac{\mathrm{Err}}{\rho_{j+1}|B|}.$$

So $\mathrm{Err}\le\rho_{j+1}(|B|-A)$ and $|E\cap B|\le\rho_{j+1}|B|$. $\square$

**Exceptional set.** Let $H_j^{\rm bad}=\{x\in H_j:\prod_k\min\{1,4a_k/\ell_{j+1}\}<\eta\}$. If $x$ is uniform on a hole, the numbers
$U_k=2a_k/\ell_{j+1}$ are i.i.d. uniform on $(0,1]$, and $\min\{1,2U_k\}\ge U_k$. Hence
$$\frac{|H_j^{\rm bad}|}{|H_j|}\le\mathbb P\Big(\prod_{k=1}^nU_k<\eta\Big)=\eta\sum_{r=0}^{n-1}\frac{(\ln\frac1\eta)^r}{r!}
\le\beta:=\eta\,(1+\ln\tfrac1\eta)^{n-1},$$
using that $-\sum\ln U_k$ is Gamma$(n,1)$ distributed.

## 6. $M_S\mathbf 1_E$ outside $Q_0$ [proved]

For $x\notin\bar Q_0$ let $d_k=\operatorname{dist}(x_k,[0,1])$, $D=\{k:d_k>0\}\ne\emptyset$, and $d(x)=\max_kd_k$. Recall
$M_S\mathbf 1_{Q_0}(x)=\prod_k(1+d_k)^{-1}$, by factorization of box averages.

**Proposition 5.** Let $x\notin\bar Q_0$.

* If $d(x)\ge c$, then $M_S\mathbf 1_E(x)\le(1+\eta)\rho_0\,M_S\mathbf 1_{Q_0}(x)$.
* If $d(x)<c$, then $M_S\mathbf 1_E(x)\le\max\{(1+\eta)\rho_0M_S\mathbf 1_{Q_0}(x),\ \min(1,c\rho_0/d(x))\}$.

*Proof.* Let $B\ni x$ with $B'=B\cap Q_0$ of positive measure, and let $w'_k\le w_k$ be the sides of $B'$. For $k\in D$,
$w_k\ge d_k+w'_k$. Lemma 3 applied to the box $B'$ with $i=0$ (note $E_0\cap B'=B'$ and $6\rho_1\ell_1=c\rho_0$) gives, for
every $k_0$,
$$|E\cap B|\le\rho_0|B'|\,(1+c/w'_{k_0}).$$

* *(a) $\max_kw'_k\ge1/4$.* Take $k_0$ to be the argmax. Then
  $\operatorname{avg}_B\mathbf 1_E\le(1+4c)\rho_0|B'|/|B|\le(1+\eta)\rho_0M_S\mathbf 1_{Q_0}(x)$.
* *(b) $\max_kw'_k<1/4$.* Take $k_0\in D$ with $d_{k_0}=d(x)$. Then
$$\operatorname{avg}_B\mathbf 1_E\le\rho_0\,\frac{w'_{k_0}+c}{d_{k_0}+w'_{k_0}}\prod_{k\in D\setminus\{k_0\}}\frac{w'_k}{d_k+w'_k}.$$
  Here $\frac{w'}{d+w'}\le\frac{1/4}{d+1/4}\le\frac1{1+d}$. Also $t\mapsto\frac{t+c}{d+t}$ is increasing if $d\ge c$ (giving
  $\le\frac{1+4c}{1+4d}\le\frac{1+\eta}{1+d}$) and non-increasing if $d<c$ (giving $\le c/d$).

Finally $\operatorname{avg}\le1$ always. $\square$

## 7. Summation and conclusion [proved]

**Theorem 6.** For all admissible $(n,m,N,K)$:
$$\frac{\|M_S\mathbf 1_E\|_p^p}{|E|}\le1+\frac{(1+\eta)^p}{q^p(p-1)}+\frac{\beta}{q^{K}}
+(1+\eta)^p\Big(\frac{p+1}{p-1}\Big)^nq^{K(p-1)}+2n(1+2c)^{n-1}\frac{p\,c}{p-1}.$$

*Proof.* Use the decomposition (F3).

**On $E$.** $M_S\mathbf 1_E\le1$, contributing at most $|E|$.

**On $H_j$.** Proposition 4 and the exceptional-set bound give
$\int_{H_j}(M_S\mathbf 1_E)^p\le(1+\eta)^p\rho_{j+1}^p|H_j|+\beta|H_j|$. Since $\sum_j|H_j|\le1$, the exceptional sets contribute
at most $\beta$ in total. For the main term,
$$\sum_{j=0}^{K-1}|H_j|\rho_{j+1}^p=\frac{q^{p(K-1)}}m\sum_{j=0}^{K-1}q^{-j(p-1)}
\le\frac{q^{K-p}}{m\,(q^{-(p-1)}-1)}\le\frac{q^{K-p}}{p-1}=\frac{|E|}{q^p(p-1)},$$
using Bernoulli's inequality $q^{-(p-1)}\ge1+\frac{p-1}m$.

**Outside $Q_0$.** Use Proposition 5 and $\max(u,v)^p\le u^p+v^p$. First,
$\int_{\mathbb R^n}(M_S\mathbf 1_{Q_0})^p=(\frac{p+1}{p-1})^n$. Second, $|\{d<t\}|=(1+2t)^n$, so
$$\int_{0<d<c}\min(1,c\rho_0/d)^p\le2n(1+2c)^{n-1}\int_0^\infty\min(1,c\rho_0/t)^pdt=2n(1+2c)^{n-1}\frac{p\,c\rho_0}{p-1}.$$

Divide everything by $|E|=\rho_0=q^K$. $\square$

**Corollary 7.** Let $m\to\infty$ with $K=m^2$ and $N=m\lceil e^{3m}\rceil$. Then:

* $q^{-K}\le e^{m+1}$ and $q^{K(p-1)}\le e^{-m(p-1)}\to0$;
* $\eta\le 48e^{-3m}/m$ and $\ln(1/\eta)\le\ln N\le4m$, so $\beta q^{-K}\le48e^{-2m+1}(1+4m)^{n-1}/m\to0$;
* $c\to0$ and $(1+\eta)^pq^{-p}\to1$.

Hence the right-hand side of Theorem 6 tends to $1+\frac1{p-1}=\frac p{p-1}$. So $c_n(p)\le\frac p{p-1}$, and with §1,
$$c_n(p)=\frac p{p-1}\qquad(n\ge1,\ 1<p<\infty).\qquad\blacksquare$$

**Remarks.**

1. The rate is $\frac p{p-1}+O(\frac{p}{(p-1)m})$ plus exponentially small terms. The huge $N$ is only a convenience: on the
   exceptional edge layers I use the trivial bound $M_S\le1$. A multi-level edge analysis, as in 1D, would allow polynomial $N$.
2. For a family of parallelepipeds with edges parallel to fixed independent vectors, $M_{\mathcal Q}f=(M_S(f\circ T))\circ T^{-1}$
   for a linear map $T$, and the ratio is invariant. So IJN Corollary 1.4 is sharp for every such family.
3. Since the cube maximal function is at most $M_S$, the same sets show $\inf\|M_{\rm cube}f\|_p^p/\|f\|_p^p\le\frac p{p-1}$.
   This says nothing about lower bounds for cubes.

## 8. Numerical sanity checks [numerical — evidence only]

Code is in `/tmp/blindC/latin.py`, `/tmp/blindC/exhaustive.py` and `/tmp/blindC/bound.py`.

* **Lemma 1** (exact crossing mass): checked on every row of every level, for $(n,m,N,K)\in\{(1,3,6,4),(2,3,6,3),(2,4,8,2),(2,2,4,4),(3,3,6,2),(3,2,4,3)\}$.
  The error was at machine precision ($\le1.1\cdot10^{-16}$).
* **Lemma 3**: tested on $10^5$ random boxes ($4\cdot10^4$ in 3D) with log-uniform sides in $[10^{-4},1.5]$, exact multilinear
  integration, all levels, and **all** slicing directions $k_0$ (stronger than needed). No violation.
* **Lemma 2**, exhaustively: every finest row and every segment with grid endpoints. Extremes of the piecewise-linear difference
  occur at grid points, so this covers all segments in those rows. The maximal excess was $\approx0.8\,\rho_{i+1}\ell_{i+1}$,
  against the proven $6\,\rho_{i+1}\ell_{i+1}$.
* **Exact $M_S$** inside a level-0 hole for $(n,m,N,K)=(2,3,12,2)$, with exact search over all candidate boxes:
  $M_S/\rho_1=0.889$ at the centre and $\le0.985$ at distance $\ge0.15\,\ell_1$ from $\partial R$. It exceeds 1 only within
  $\approx\ell_2$ of $\partial R$, consistent with Proposition 4, whose constants are far from sharp.
* **Theorem 6**, evaluated as a function of $m$ (Corollary 7 parameters, $n=2,3,5$, $p=1.2,2,4$), decreases to $\frac p{p-1}$.

---

## Phase 2 — comparison with `constructor_C.md` (read only after Phase 1 above was written)

Files read in Phase 2: `constructor_C.md`. To check the results that route (ii) imports, I also read `AUDIT.md` and the
relevant parts of `constructor_A.md` (§§I.4–I.7 and II.3–II.6). Level: **1**.

### Route (i): $n$-dimensional Swiss cheese (C §§3–7). Verdict: **VALID**

**Same mechanism as my Phase 1.**

* Both use the Latin removal rule $a_1+\dots+a_n\equiv0\pmod m$.
* The bookkeeping differs but is equivalent:
  * C cuts each cell into $m^n$ subcubes with one hole per row, then refines the survivors $N$-fold.
  * I cut each cell into $N^n$ subcubes, with $N/m$ periodic holes per row.
* The analysis matches step for step:
  * Fubini along the longest side of the box.
  * Density $\le D_i(1+o(1))$ on the bulk of level-$i$ holes. C's $D_i$ is my $\rho_{j+1}$, with $i=j+1$.
  * The trivial bound $M_S\le1$ on boundary layers, made negligible by a huge $N$.
  * Exterior contribution $O(|E|^p)=o(|E|)$.

**Line-by-line check.**

* **Lemma 3.1** ✓: nesting, line property, $|E_i|$, decomposition $Q_0=E\sqcup A_1\sqcup\dots\sqcup A_k$.
* **Lemma 4.1** ✓.
  * In the induction step, $G'=G\cup P_i$ is a union of level-$(i+1)$ cells, so $A^{(i-1)}_G=A^{(i)}_{G'}$.
  * Every level-$i$ cell crossed completely and not contained in $G$ loses exactly $g_i=\rho\ell_i$ on the line.
  * At most two partial cells occur, each contributing $\le(1-\rho)|\sigma|+\rho\ell_i$.
  * Then $D_i(1-\rho)=D_{i-1}$ and $D_i\le1$.
  * This is a slicker version of my Lemmas 1–3: errors accumulate additively in $\lambda_i=2\rho\sum_{j>i}\ell_j$, instead of
    exact crossing masses plus a one-level error.
* **Corollary 4.2(b)** ✓. The observation that a box leaving the hole has $w_{\max}\ge d_H(x)$ replaces my two-case argument.
* **(B2)** ✓, including the free choice of the slicing direction $q$ (direction of largest $X_q$, with $w_q\ge X_q$ and
  $|I_l|/w_l\le(1+X_l)^{-1}$).
* **(C1)** ✓. I re-derived $\int_S\min\{1,u/d\}\le ug^{n-1}[2n+2+2n\log\frac g{2u}]\le4n\varphi(u/g)|S|$ for $u<g/2$, and the
  bound $|S|\le4n\varphi(u/g)|S|$ for $u\ge g/2$.
* **(C2)** ✓. The mean-value step $1-(1-\rho)^{p-1}\ge(p-1)\rho(1-\rho)^{p-1}$ is valid for both $p\ge2$ and $p<2$.
* **(C3)** ✓.
* **Theorems 7.1–7.2** ✓. Each parameter depends only on earlier choices. The terms are bounded by $\frac p{p-1}+\frac\varepsilon4$,
  $\frac\varepsilon4$ and $\frac\varepsilon4$, using $\lambda_0\le\frac4{mN}$ and $\lambda_i/g_i<\frac4N$.
* **Remark 7.3** ✓ (one sequence works for all $p$, uniformly on compact sets). My parameters are also $p$-independent.

**Only a cosmetic point.** Lemma 3.1(b) should be stated for lines not lying in subcube faces. The exceptions form a null set,
which is irrelevant under Fubini.

### Route (ii): diagonal slabs (C §9). Verdict: **VALID**

Route (ii) relies on constructor A's audited lemmas. I re-checked each one it uses, so this is not a hidden condition, but the
route is not independent of A.

* **Lemma 9.1** ✓. The pushforward of a box under $s(y)=\sum y_i$ is the law of $\sum a_i+\sum\lambda_iU_i$. Conversely, the
  admissible corners form a box on which $\sum a_i$ covers all of $[s(x)-\Lambda,s(x)]$.
* **Lemma 9.2 ($L_n$)** ✓.
  * Irwin–Hall change of variables on $Q_N$; $h_n$ is maximal at $n/2$.
  * (P2) holds, since each $y_j$-section of $S_N$ has length $\le w$.
  * Far region: $O(N^{n-1-(p-1)/2})$.
  * Near region: $O(N^{n-3/2})$. This uses $n\ge2$ to choose $j'\ne j$, and $D_\tau\ge w$.
  * The cube, far and near regions cover $\mathbb R^n$.
* **Lemma 9.3** ✓. The density of $\mu$ is at most $1/b$ and supported on $[\sigma,\sigma+\Lambda]\ni u$, so $T_n\le(\Lambda/b)M\le nM$.
* **Lemma 9.4** ✓.
  * (U) follows by conditioning on $V$ and applying A's Lemma II.5 (window bound $\psi$).
  * (S): $\mu(E)>0$ forces $\Lambda\ge r$, so $b\ge r/n$.
  * The three cases $b\le mr$, $mr<b\le L_j$, $b>L_j$ each check out with A's Lemma II.6(a), and with Lemma II.6(b) at
    $\ell_2/\ell_1=mn$.
  * The reflection reduction is legitimate: $\mathcal K_n$ is invariant under $u\mapsto L_K-u$, and $E$ and the gap orders are
    symmetric.
  * This is indeed simpler than A's Lemma II.7. For $n=2$ the constant equals A's.
* **Theorem 9.5** ✓.
  * Hull part: Lemma 9.4 plus A's Theorem I.8.
  * Off-hull part: $T_n\le nM$ plus A's level-set estimate from the proof of A's Theorem II.8,
    $\int_{\mathbb R\setminus H}(M1_E)^p\le\frac{2p}{p-1}|E|(\frac1{m+1}+d_K^{p-1})$.
  * With $K=m^2$ and $m\to\infty$ at fixed $n,p$, the bound tends to $\frac p{p-1}$, then Lemma 9.2 applies. Convergence is slow
    (it needs $m\gg n^p$), as C states.
* **A's lemmas re-checked:** II.5 (concavity and $2\psi(y)\le\psi(2y+\gamma)$), II.6(a), II.6(b) (including the case
  $i_2=i_1$), and the statements of I.6–I.8.

### Agreement

Both routes reach my conclusion, $c_n(p)=\frac p{p-1}$ for all $n\ge1$ and $1<p<\infty$.

* Route (i) is in substance my Phase 1 proof, found independently.
* Route (ii) is a genuinely different second proof. It reduces the problem to the 1D operator $T_n$.
* Not assessed, since it is outside the claim: C10 (non-attainment), which is conditional on constructor B's unaudited
  Proposition 4.1.
