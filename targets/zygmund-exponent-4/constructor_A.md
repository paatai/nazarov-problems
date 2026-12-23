Curated by Paata Ivanisvili

# Multi-scale dust in the quantitative Zygmund theorem

Problem N133 (F. L. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type*, Algebra i Analiz 5 (1993), no. 4, §3.4, remark after Corollary 3.7: the optimal exponent β\* in $\log C(E,\Lambda)\le B\mu(E)^{-\beta}$ for spectra with $R(\Lambda)\le R$). Target `zygmund-exponent-4`, constructor A. Started 09:00 PT (interrupted, resumed 11:00 PT), this version 11:27 PT, 22 December 2026.

**Status: PARTIAL.** β\* is not determined; $1\le\beta^*\le2$ is unchanged. Proved: for *multi-scale dust* (an arc from which holes are removed at $L$ scales $d_1>\dots>d_L$, at most one hole in each cell of each scale, **at arbitrary positions**) we have
$$\log C(E,\Lambda)\le C\Bigl[\frac R\mu\Bigl(1+A\sum_j\rho_j+A\sum_{j<L}\frac{d_{j+1}}{d_j}\Bigr)+L\Bigr]\log\frac{2AR}\mu ,\qquad A=\frac{|I|}\mu ,$$
where $\rho_j$ is the relative size of the holes at the scale $d_j$. So the exponent is $1$ up to a logarithm if $L\lesssim R/\mu$ and the scales are separated by a factor $\gtrsim R/\mu$. This settles Problem 8.4 of the paper `zygmund-exponent` ("multi-scale dust with random positions: is $\log C=o(n^2)$?") in the positive, even for every placement of the holes, for scale ratios at least $n\asymp R/\mu$ (Corollary 3). Before this, holes at irregular positions were open already for random positions; periodic positions were known (Proposition A on the sheet; Theorem A⁺ in `zygmund-exponent-3/second_reading_AB.md`). Not claimed: any bound with exponent below 2 for general sets, nor for dust with $L\gg R/\mu$ irregular scales or with bounded ratios of consecutive scales. The new tool is a gap-filling lemma for approximate recurrences (Lemma 1): unknown values at $N$ arbitrary positions cost a factor $(Cn)^{2N}$, whatever the arrangement of the positions.

## 1. Claims

**Notation.** $\mathbb T=\mathbb R/\mathbb Z$, $|\cdot|$ is Lebesgue measure. For $\Lambda\subset\mathbb Z$, $R(\Lambda)=\sup_{r\ne0}\#\{(\lambda,\lambda')\in\Lambda^2:\lambda-\lambda'=r\}$; $L^2_\Lambda=\{f\in L^2(\mathbb T):\hat f=0\text{ outside }\Lambda\}$; for measurable $E$ with $|E|>0$, $C(E,\Lambda)$ is the best constant in $\|f\|_2^2\le C(E,\Lambda)\int_E|f|^2$, $f\in L^2_\Lambda$. $C$ denotes positive absolute constants, $C_0=64e/\pi$.

**Lemma 1 (filling arbitrary positions of an approximate recurrence).** *Let $n\ge1$, $a\in\mathbb C^{n+1}$ with $\sum_{k=0}^n|a_k|^2=1$, let $u:\mathbb Z\to\mathbb C$ and $g_l=\sum_{k=0}^na_ku_{l+k}$. Let $G\subset\mathbb Z$ be finite with $N\ge1$ elements, $W=\{l:\{l,\dots,l+n\}\cap G\ne\emptyset\}$ and $\partial G=\{l\notin G:|l-j|\le n\text{ for some }j\in G\}$. Then*
$$\sum_{l\in G}|u_l|^2\le\bigl(C_0(n+1)\bigr)^{2N-1}\Bigl(\sum_{l\in W}|g_l|^2+(n+1)\sum_{l\in\partial G}|u_l|^2\Bigr).$$

**Theorem 2 (dust with holes at arbitrary positions).** *There is an absolute constant $C$ with the following property. Let $L\ge1$, $d_1>\dots>d_L>0$ with $1/d_1\in\mathbb N$ and $Q_j:=d_j/d_{j+1}\in\mathbb N$ for $1\le j<L$; let $M\in\mathbb N$, $Md_1\le1$ and $I=[0,Md_1)\subset\mathbb T$. For each $1\le j\le L$ let at most one hole be given in every cell $[kd_j,(k+1)d_j)\subset I$: an interval contained in the cell, at an arbitrary position, of length at most $\rho_jd_j$, where $0\le\rho_j\le\frac1{64}$. Let $E$ be $I$ without all these holes, $\mu=|E|>0$, $A=|I|/\mu$, and let $R\ge1$, $R(\Lambda)\le R$. If $d_1\le\frac\mu4$ and $Q_j\ge8A$ for $1\le j<L$, then*
$$\log C(E,\Lambda)\le C\Bigl[\frac R\mu\Bigl(1+A\sum_{j=1}^L\rho_j+A\sum_{j=1}^{L-1}\frac1{Q_j}\Bigr)+L\Bigr]\log\frac{2AR}\mu .$$

**Corollary 3.** (a) *If moreover $\sum_j\rho_j\le\frac12$ (then $A\le2$) and $Q_j\ge\max(16,L)$ for all $j<L$, then $\log C(E,\Lambda)\le C\bigl(\frac R\mu+L\bigr)\log\frac{2R}\mu$; for $L\le\frac R\mu$ this is $C\frac R\mu\log\frac{2R}\mu$, the exponent $1$ up to a logarithm.*
(b) *(Problem 8.4 of the paper `zygmund-exponent`.) Let $n\ge63$, $n\mu\ge8$, $1\le L\le n$, $\rho_j\le\frac1{n+1}$ and $Q_j\ge\max(n,8A)$ for all $j$, and $d_1\le\frac\mu4$. Then for every placement of the holes and every $\Lambda$ with $8R(\Lambda)\le n\mu$ we have $\log C(E,\Lambda)\le CA\,n\log(2An)$. If the positions of the holes are independent and uniform in their cells and $d_1\le|I|/24$, $n|I|\ge48$, then with probability at least $1-9d_1/|I|$ we have $A\le6$, $n\mu\ge8$ and $\log C(E,\Lambda)\le C\,n\log n$ for all these $\Lambda$, uniformly in the ratios $Q_j\ge n$.*

**Proposition 4 (general sets).** *Let $E\subset\mathbb T$ be measurable, $\mu=|E|>0$, $R\ge1$, $R(\Lambda)\le R$, $n=\lfloor8R/\mu\rfloor$, and let $t>0$ satisfy $\bigl|\bigcap_{k=0}^n(E-kt)\bigr|\ge\frac\mu2$. For $x\in\mathbb T\setminus E$ let $G_x$ be the set of all $l\in\mathbb Z$ that can be reached from $0$ by a finite chain $0=l_0,l_1,\dots,l_m=l$ with $x+l_it\notin E$ and $|l_i-l_{i-1}|\le n$ for all $i$. Let $N,w\in\mathbb N$ and $F=\{x\notin E:|G_x|\le N,\ G_x\subset[-w,w]\}$. Then for all $f\in L^2_\Lambda$*
$$\int_F|f|^2\le\bigl(C_0(n+1)\bigr)^{2N-1}(2w+2n+1)\Bigl(\frac{4(n+1)}\mu+n+1\Bigr)\int_E|f|^2 .$$
*So all points $x\notin E$ whose cluster of missing positions in the progression $x+\mathbb Zt$ has at most $N$ elements can be filled at the cost of a factor $(Cn)^{2N}$ and polynomial factors.*

## 2. Claim ledger

- Lemma 1, Theorem 2, Corollary 3, Proposition 4: **[proved]**, Sections 3–7. Inputs from the literature: Turán's lemma on the circle (Nazarov 1993, Theorem 1.4). Inputs from the sheet N133: Step 4 of the proof of the power 2 (few bad directions) and the bound for one arc. The combinatorial part (Lemma 5) was also tested by machine on 120 random and adversarial placements (`code_A/check_dust.py`), Lemma 1 on 400 random instances (`code_A/check_lemma_G.py`).
- β\* < 2 for all sets; dust with $L\gg R/\mu$ irregular scales; dust with bounded scale ratios: **[open]**.
- Section 8, items 2 and 3: **[heuristic]** remarks.

## 3. Facts used

Write $v_s=f(\cdot+s)$.

**(F1) Few bad directions** (sheet N133, Step 4 of the proof of the power 2; Nazarov 1993). *If $E'\subset\mathbb T$ is measurable, $|E'|>0$ and $R(\Lambda)\le R$, there is a subspace $V\subset L^2_\Lambda$ with $\dim V\le4R/|E'|$ and $\int_{E'}|h|^2\ge\frac12|E'|\,\|h\|^2$ for all $h\in L^2_\Lambda$, $h\perp V$.*

*Consequence.* Let $B\subset\mathbb T$ be measurable, $n\ge1$, $t>0$, $E'=\bigcap_{k=0}^n(B-kt)$, and suppose that the space $V$ of (F1) for $E'$ has $\dim V\le n$; for this it is enough that $4R/|E'|<n+1$, because the dimension is an integer. Then for every $f\in L^2_\Lambda$ there is $a\in\mathbb C^{n+1}$ with $\sum|a_k|^2=1$ such that $g=\sum_{k=0}^na_kv_{kt}$ satisfies
$$\|g\|^2\le\frac{2(n+1)}{|E'|}\int_B|f|^2 .\tag{3.1}$$
Indeed, $\dim V\le n$ allows us to choose $a$ with $g\perp V$, and $g\in L^2_\Lambda$; $|g(x)|^2\le\sum_k|f(x+kt)|^2$ by Cauchy–Schwarz, and $E'+kt\subset B$, so $\|g\|^2\le\frac2{|E'|}\int_{E'}|g|^2\le\frac2{|E'|}(n+1)\int_B|f|^2$.

**(F2) Turán's lemma on the circle** (Nazarov 1993, Theorem 1.4). *Let $p(z)=\sum_{m\in G}c_mz^m$ with a finite set $G\subset\mathbb Z$ of $N\ge1$ elements, and let $S\subset\mathbb T$ be measurable, $|S|>0$. Then $\sum_m|c_m|\le\bigl(\frac{16e}{\pi|S|}\bigr)^{N-1}\sup_{\theta\in S}|p(e^{2\pi i\theta})|$.*

**(F3) One arc** (sheet N133, the bound $C\frac R{\mu(E)}\log(2K)$ for unions of $K$ arcs, with $K=1$). *For an arc $J$ and $R(\Lambda)\le R$, $R\ge1$, $\log C(J,\Lambda)\le C\frac R{|J|}$.*

## 4. Proof of Lemma 1

Let $v_l=u_l$ for $l\in G$ and $v_l=0$ otherwise, and let $(a\star v)_l=\sum_ka_kv_{l+k}$. If $l\notin W$, then $(a\star v)_l=0$. If $l\in W$, then every $l+k$, $0\le k\le n$, has distance at most $n$ from an element of $G$. So
$$(a\star v)_l=g_l-\sum_ka_kw_{l+k},\qquad w_j=u_j\text{ for }j\in\partial G,\ w_j=0\text{ otherwise},$$
and $|\sum_ka_kw_{l+k}|^2\le\sum_k|w_{l+k}|^2$, because $a$ is a unit vector. Summing over $l$ (each $j\in\partial G$ occurs at most $n+1$ times),
$$\|a\star v\|_{\ell^2}^2\le2\sum_{l\in W}|g_l|^2+2(n+1)\sum_{l\in\partial G}|u_l|^2 .\tag{4.1}$$
Let $V(\theta)=\sum_{m\in G}v_me^{2\pi im\theta}$ and $q(z)=\sum_ka_kz^k$. Since $\sum_l(a\star v)_le^{2\pi il\theta}=q(e^{-2\pi i\theta})V(\theta)$, Parseval's formula gives $\|a\star v\|^2=\int_0^1|q(e^{-2\pi i\theta})|^2|V(\theta)|^2d\theta$. Let $S=\{\theta:|q(e^{-2\pi i\theta})|^2\ge\frac12\}$. As $\int_0^1|q(e^{-2\pi i\theta})|^2d\theta=\sum|a_k|^2=1$ and $|q|^2\le(\sum|a_k|)^2\le n+1$, we get $1\le(n+1)|S|+\frac12$, so $|S|\ge\frac1{2(n+1)}$, and
$$\int_S|V|^2\le2\|a\star v\|^2 .\tag{4.2}$$
Let $S'=\{\theta\in S:|V(\theta)|^2\le\frac2{|S|}\int_S|V|^2\}$. By Chebyshev's inequality $|S'|\ge\frac12|S|\ge\frac1{4(n+1)}$. By (F2) for $V$ on $S'$, with $\frac{16e}{\pi|S'|}\le C_0(n+1)$,
$$\sum_{l\in G}|u_l|^2\le\Bigl(\sum_{m\in G}|v_m|\Bigr)^2\le\bigl(C_0(n+1)\bigr)^{2N-2}\cdot\frac2{|S|}\int_S|V|^2\le\bigl(C_0(n+1)\bigr)^{2N-2}\cdot8(n+1)\,\|a\star v\|^2 .$$
With (4.1) this is at most $16(n+1)(C_0(n+1))^{2N-2}\bigl(\sum_W|g_l|^2+(n+1)\sum_{\partial G}|u_l|^2\bigr)$, and $16\le C_0$. $\square$

*Remark.* For one missing position ($N=1$) the loss is polynomial in $n$. Earlier arguments for holes (jumps over a hole by a progression, `zygmund-exponent/constructor_B.md`, Lemma B8) needed all other positions of a progression through the hole to be known, and this is impossible for the points in the middle part of a periodic hole of relative size larger than $\frac2{n+1}$: by Dirichlet's theorem for every step $t$ one of $t,2t,\dots,nt$ lies within $\frac1{n+1}$ of a period of a multiple of the period. Lemma 1 allows the progression to meet the hole at $N$ positions, at the cost $(Cn)^{2N}$.

## 5. Clusters of holes

We use the hypotheses of Theorem 2. Then $\mu\le1$, $d_1\le\frac14$, and if $Md_1=1$ (that is, $I=\mathbb T$), then $M\ge4$. Put $d_{L+1}:=0$ and $Q_L:=\infty$. As $Q_j\ge8$, for $1\le s\le L$
$$\sum_{i>s}d_i\le\tfrac87d_{s+1},\qquad\sum_{j\le s}\frac1{d_j}\le\frac87\cdot\frac1{d_s} .\tag{5.1}$$
Holes are replaced by their closures; this does not change $E$ up to a null set. Let $Y_0=\mathbb T\setminus(0,Md_1)$ if $Md_1<1$, and $Y_0=\emptyset$ if $Md_1=1$. Let $\delta_j=d_j/4$.

*Groups.* Two level-$j$ holes (holes of the scale $d_j$) are *linked* if their distance is at most $\delta_j$. A *group* of level $j$ is a connected component of the graph of linked level-$j$ holes.

*Clusters.* We build clusters for $j=1,\dots,L$. A cluster has a *root level* and finitely many *components*, each with a level. At the start there is one cluster, with root level $0$ and the component $Y_0$ of level $0$ (none if $Y_0=\emptyset$). In step $j$ we take every group $g$ of level $j$. If $g$ has distance at most $\delta_j$ from a component of a cluster that exists after step $j-1$, we choose one such cluster and add the holes of $g$ to it, as components of level $j$. Otherwise $g$ becomes a new cluster with root level $j$ and *root group* $g$. (Groups of the same level are not compared with each other in this step.) After step $L$ every hole belongs to exactly one cluster.

**Lemma 5.** (i) *Every group has at most two holes, and then they lie in neighbouring cells. So a group lies in an arc of length at most $\delta_j+\frac{d_j}{32}$.*

(ii) *Let $K$ be a cluster with root level $r$ and $r\le s\le L$. Every point of a component of $K$ of level $>s$ has distance at most $0.61\,d_{s+1}$ from the union of the components of $K$ of level at most $s$. In particular, if $r\ge1$, then $K$ lies in $\hat H_K:=\{y:\operatorname{dist}(y,g_K)\le0.65\,d_{r+1}\}$, where $g_K$ is the root group of $K$; and the cluster with root level $0$ lies in the closed $0.61\,d_1$-neighbourhood of $Y_0$.*

(iii) *Let $K$ be a cluster with root level $r\ge1$. A point $y$ with $\operatorname{dist}(y,g_K)\le0.16\,d_r$ belongs neither to a cluster with root level smaller than $r$ nor to another cluster with root level $r$. It does not belong to $\hat H_{K'}$ for another cluster $K'$ with root level $r$ either.*

(iv) *Let $1\le r\le L$, let $U_r$ be the union of all clusters with root level at most $r$, and $\lambda>0$. Then*
$$\bigl|\{x\notin U_r:(x,x+\lambda]\cap U_r\ne\emptyset\}\bigr|\le2\bigl(0.61\,d_{r+1}+\lambda\bigr)\Bigl(1+\sum_{j\le r}\frac{|I|}{d_j}\Bigr).$$

*Proof.* (i) Let $h$ be a level-$j$ hole that is linked to two others. Since each cell contains at most one hole and different cells that are not neighbours have distance at least $d_j$ (there are at least four cells on $\mathbb T$ if $I=\mathbb T$), $h$ is linked to holes in the two neighbouring cells. Let $[kd_j,(k+1)d_j)$ be the cell of $h$. The left end of $h$ is at most $kd_j+\delta_j$ and its right end at least $(k+1)d_j-\delta_j$, so $|h|\ge\frac12d_j>\rho_jd_j$, a contradiction. So every group has at most two holes, which lie in neighbouring cells and have distance at most $\delta_j$; and each has length at most $\frac{d_j}{64}$.

(ii) Let $y$ be a point of a component of $K$ of level $j>s$. This component is a hole of a group $g$ that was added to $K$ in step $j$ (it is not in $g_K$, since $j>s\ge r$), because $\operatorname{dist}(g,c)\le\delta_j$ for some component $c$ of $K$ of level less than $j$. All points of $g$ have distance at most $2\delta_j+2\rho_jd_j\le0.532\,d_j$ from $c$. So $y$ has distance at most $0.532\,d_j$ from a point $y'$ of a component of $K$ of level $j'<j$. If $j'>s$, we repeat this with $y'$. The levels decrease, so by (5.1) the total distance is at most $0.532\sum_{i>s}d_i\le0.61\,d_{s+1}$. For $s=r\ge1$ the components of level at most $r$ are the holes of $g_K$, and for $s=r=0$ it is $Y_0$.

(iii) Suppose that $\operatorname{dist}(y,g_K)\le0.16\,d_r$ and that $y$ belongs to a component of a cluster $K'\ne K$ with root level $r'\le r$. By (ii) with $s=r$ (or trivially, if this component has level at most $r$) there is a component $c$ of $K'$ of level at most $r$ with
$$\operatorname{dist}(g_K,c)\le0.16\,d_r+0.61\,d_{r+1}\le0.24\,d_r<\delta_r .$$
If the level of $c$ is less than $r$ (in particular if $c=Y_0$), then $c$ belonged to a cluster after step $r-1$. So in step $r$ the group $g_K$ was added to some cluster and is not a root group, a contradiction. If the level of $c$ is $r$, then $c$ is a level-$r$ hole linked to a hole of $g_K$, so $c$ lies in the group $g_K$ and hence in $K$, a contradiction. If $y\in\hat H_{K'}$ for another cluster $K'$ with root level $r$, then $\operatorname{dist}(g_K,g_{K'})\le0.16\,d_r+0.65\,d_{r+1}\le0.25\,d_r$, so holes of $g_K$ and $g_{K'}$ are linked, a contradiction.

(iv) Let $Z_r$ be the union of $Y_0$ and of all holes of level at most $r$. The components of level at most $r$ of the clusters with root level at most $r$ are exactly $Y_0$ and these holes. So $Z_r\subset U_r$, and $U_r$ lies in the closed $0.61\,d_{r+1}$-neighbourhood of $Z_r$ by (ii). $Z_r$ is a union of at most $1+\sum_{j\le r}|I|/d_j$ closed arcs. If $x\notin U_r$ and $(x,x+\lambda]\cap U_r\ne\emptyset$, then $x\notin Z_r$ and $\operatorname{dist}(x,Z_r)\le0.61\,d_{r+1}+\lambda$. For one closed arc $Z$ the set of all $x\notin Z$ with $\operatorname{dist}(x,Z)\le\eta$ has measure at most $2\eta$. $\square$

## 6. Proof of Theorem 2

Let $n=\lfloor8R/\mu\rfloor$, so $n\ge8$. Let $f\in L^2_\Lambda$, $f\ne0$. We fill the clusters with root levels $L,L-1,\dots,1$ one after another, starting from the finest scale. Let
$$A_{L+1}=E,\qquad A_r=A_{r+1}\cup\bigcup\{\hat H_K:K\text{ a cluster with root level }r\}\qquad(r=L,\dots,1).$$

**Step 1.** *$A_{r+1}\supset I\setminus U_r$ and $|A_{r+1}\cap U_r|=0$ for $1\le r\le L$, and $A_1\supset I\setminus U_0$, all up to null sets.* Up to null sets $E=I\setminus U_L$, since $U_L$ is the union of $Y_0$ and all holes. If $A_{r+1}\supset I\setminus U_r$, then $A_r\supset I\setminus U_{r-1}$, since by Lemma 5 (ii) the clusters with root level $r$ lie in the sets $\hat H_K$. So the first claim follows by induction. The second one: $E\cap U_r$ is a null set, and for $s>r$ and a cluster $K$ with root level $s$, every point of $\hat H_K$ has distance at most $0.65\,d_{s+1}\le0.16\,d_s$ from $g_K$, so it is not in $U_r$ by Lemma 5 (iii).

**Step 2 (one relation).** Let $1\le r\le L$ and suppose that there is a cluster with root level $r$ (otherwise $A_r=A_{r+1}$). Let
$$t=\frac{d_r}{128An},\qquad\lambda=nt=\frac{d_r}{128A},\qquad E'=\bigcap_{k=0}^n(A_{r+1}-kt).$$
If $x\in A_{r+1}\setminus E'$, then $x+kt\notin A_{r+1}$ for some $1\le k\le n$, so by Step 1, up to null sets, $x\notin U_r$ and $x+kt\in U_r$. (If $Md_1<1$, then $\mathbb T\setminus I\subset Y_0\subset U_r$ up to a null set.) By Lemma 5 (iv), (5.1), $d_r\le d_1\le\frac\mu4$, $|I|=A\mu$ and $A\ge1$
$$|A_{r+1}\setminus E'|\le2\Bigl(\frac{0.61}{Q_r}+\frac1{128A}\Bigr)\Bigl(d_r+\frac87|I|\Bigr)\le2\Bigl(\frac{0.61}{8A}+\frac1{128A}\Bigr)\cdot1.4A\mu\le\frac\mu2 .$$
So $|E'|\ge|A_{r+1}|-\frac\mu2\ge\frac\mu2$ and $4R/|E'|\le\frac{8R}\mu$. As the dimension in (F1) is an integer, it is at most $n$. By (3.1) there is a unit vector $a\in\mathbb C^{n+1}$ such that $g=\sum_ka_kv_{kt}$ satisfies
$$\|g\|^2\le\frac{4(n+1)}\mu\int_{A_{r+1}}|f|^2 .\tag{6.1}$$

**Step 3 (filling the clusters with root level $r$).** Let $K$ be such a cluster and $x\in\hat H_K$, where we omit a null set of $x$, so that $f$ is defined at all points $x+lt$, $l\in\mathbb Z$, and $g(x+lt)=\sum_ka_kf(x+(l+k)t)$. By Lemma 5 (i) $\hat H_K$ lies in an arc of length at most $\delta_r+\frac{d_r}{32}+1.3\,d_{r+1}\le0.444\,d_r$. Let
$$G=\{l\in\mathbb Z:|l|t\le\tfrac12d_r,\ x+lt\in\hat H_K\}.$$
As $\frac12d_r<\frac12$, $|l|t\le0.444\,d_r$ for all $l\in G$. $0\in G$. $\hat H_K$ is contained in at most two arcs of total length at most $2(\rho_rd_r+1.3\,d_{r+1})$, so
$$|G|\le\frac{2(\rho_rd_r+1.3\,d_{r+1})}t+2\le N_r:=256An\Bigl(\rho_r+\frac{1.3}{Q_r}\Bigr)+2 .$$
Let $l\in\partial G$ (Lemma 1). Then $|l|t\le0.444\,d_r+\lambda<\frac12d_r$ and $l\notin G$, so $x+lt\notin\hat H_K$. But $x+lt$ has distance at most $\lambda\le\frac{d_r}{128}$ from $\hat H_K$, so at most $0.65\,d_{r+1}+\frac{d_r}{128}\le0.16\,d_r$ from $g_K$. As $K\subset\hat H_K$, and by Lemma 5 (iii) for the other clusters with root level at most $r$, $x+lt\notin U_r$; for almost every $x$ this gives $x+lt\in I\setminus U_r$ (if $Md_1<1$, then $\mathbb T\setminus I\subset U_r$ up to a null set), and so $x+lt\in A_{r+1}$ by Step 1. All $l\in W\cup\partial G$ satisfy $|l|\le w:=\lfloor0.444\,d_r/t\rfloor+n\le58An$. So Lemma 1 for $u_l=f(x+lt)$ gives
$$|f(x)|^2\le\bigl(C_0(n+1)\bigr)^{2N_r-1}\sum_{|l|\le w}\Bigl(|g(x+lt)|^2+(n+1)\mathbf 1_{A_{r+1}}(x+lt)|f(x+lt)|^2\Bigr).$$
(As $C_0(n+1)\ge1$, we may replace $2|G|-1$ by $2N_r-1$.) We integrate over all $x$ in the union of the sets $\hat H_K$, and use that $x\mapsto x+lt$ preserves the measure. With (6.1) this gives
$$\int_{A_r}|f|^2\le\Bigl[1+\bigl(C_0(n+1)\bigr)^{2N_r-1}(2w+1)\Bigl(\frac{4(n+1)}\mu+n+1\Bigr)\Bigr]\int_{A_{r+1}}|f|^2 .\tag{6.2}$$
As $n\le\frac{8R}\mu$ and $\frac1\mu\le\frac R\mu$, the logarithm of the bracket is at most $C(N_r+1)\log\frac{2AR}\mu$.

**Step 4 (end).** Multiplying (6.2) for $r=L,\dots,1$ and using $n\le\frac{8R}\mu$ we get
$$\log\frac{\int_{A_1}|f|^2}{\int_E|f|^2}\le C\sum_{r=1}^L(N_r+1)\log\frac{2AR}\mu\le C\Bigl[A\frac R\mu\Bigl(\sum_{j\le L}\rho_j+\sum_{j<L}\frac1{Q_j}\Bigr)+L\Bigr]\log\frac{2AR}\mu .$$
By Step 1 $A_1\supset I\setminus U_0$ up to a null set. If $Md_1=1$, then $U_0=\emptyset$ and $\|f\|^2=\int_{A_1}|f|^2$. If $Md_1<1$, then by Lemma 5 (ii) $A_1$ contains the arc $J=(0.61\,d_1,Md_1-0.61\,d_1)$ up to a null set, $|J|\ge|I|-1.22\,d_1\ge\frac\mu2$, and by (F3) $\|f\|^2\le e^{CR/\mu}\int_J|f|^2\le e^{CR/\mu}\int_{A_1}|f|^2$. Together this is the theorem. $\square$

*Remarks.* 1. Each scale is filled once, using one relation of order $n$ at the step $t\asymp d_r/(An)$, taken from the set that is already filled. A hole of relative size $\rho_r$ meets $\asymp An\rho_r$ positions of this progression, and these are the unknowns in Lemma 1. 2. The term $L$ is the cost of the polynomial losses, one per scale. For $L\gg R/\mu$ it dominates. 3. The term $1/Q_r$ comes from finer holes close to a hole of scale $d_r$, which cannot be filled before it. 4. No alignment of the holes is used, only that each cell contains at most one hole of its scale.

## 7. Proofs of Corollary 3 and Proposition 4

*Corollary 3 (a).* The holes of level $j$ have total measure at most $\frac{|I|}{d_j}\rho_jd_j=\rho_j|I|$. So $|E|\ge\frac12|I|$ and $A\le2$; then $Q_j\ge16\ge8A$, $\sum_{j<L}\frac1{Q_j}\le\frac{L-1}L\le1$, and $\log\frac{2AR}\mu\le2\log\frac{2R}\mu$. Theorem 2 gives the claim.

*Corollary 3 (b).* Let $R=\frac{n\mu}8\ge1$; then $R(\Lambda)\le R$ and $\frac R\mu=\frac n8$. As $\rho_j\le\frac1{n+1}\le\frac1{64}$, $\sum_j\rho_j\le1$ and $\sum_{j<L}\frac1{Q_j}\le1$, Theorem 2 gives $\log C(E,\Lambda)\le C[\frac n8(1+2A)+n]\log\frac{2An}8\le CAn\log(2An)$.

*Random positions.* For a hole of length $\le\rho_jd_j$ with uniform position the probability that it covers a given point of its cell is at most $\frac{\rho_j}{1-\rho_j}\le\frac{64}{63(n+1)}$. The levels are independent, so for every $x\in I$
$$\mathbb P(x\in E)\ge\Bigl(1-\frac{64}{63(n+1)}\Bigr)^n\ge e^{-1.04}\ge\tfrac13,$$
because $\log(1-y)\ge-y-y^2$ for $0\le y\le\frac12$ and $n\bigl(y+y^2\bigr)\le1.04$ for $y=\frac{64}{63(n+1)}$, $n\ge63$. So $\mathbb E|E|\ge\frac13|I|$. The parts of $E$ in different cells of length $d_1$ are independent and have measures in $[0,d_1]$, so $\operatorname{Var}|E|\le\frac{|I|}{d_1}\cdot\frac{d_1^2}4$, and by Chebyshev's inequality $\mathbb P(|E|<\frac16|I|)\le\frac{9d_1}{|I|}$. If $|E|\ge\frac16|I|$, then $A\le6$, $n\mu\ge\frac{n|I|}6\ge8$, $d_1\le\frac{|I|}{24}\le\frac\mu4$ and $\max(n,8A)=n$, so (b) applies and gives $\log C(E,\Lambda)\le Cn\log n$. $\square$

*Proposition 4.* By (3.1) with $B=E$ (as in Step 2, the dimension is at most $n$) there is a unit vector $a$ such that $g=\sum_ka_kv_{kt}$ satisfies $\|g\|^2\le\frac{4(n+1)}\mu\int_E|f|^2$. Let $x\in F$ (omit a null set) and $u_l=f(x+lt)$. If $l\in\partial G_x$ and $x+lt\notin E$, then $l$ can be reached from $0$ through a neighbour in $G_x$ at distance at most $n$, so $l\in G_x$, a contradiction. So $x+lt\in E$ for all $l\in\partial G_x$. As $W\cup\partial G_x\subset[-w-n,w+n]$, Lemma 1 with $G=G_x$ gives
$$|f(x)|^2\le\bigl(C_0(n+1)\bigr)^{2N-1}\sum_{|l|\le w+n}\bigl(|g(x+lt)|^2+(n+1)\mathbf 1_E(x+lt)|f(x+lt)|^2\bigr),$$
and we integrate over $x\in F$ as in Step 3. $\square$

## 8. Bearing on the question, and what stays open

1. *The dust test.* A bound $\log C(E,\Lambda)=o(n^2)$, $n\asymp R/\mu$, for multi-scale dust is necessary for β\* < 2; for holes at random positions it was the open Problem 8.4 of the paper `zygmund-exponent`. Corollary 3 (b) gives $O(n\log n)$ for every placement if the scale ratios are at least $n$. So this family is not an obstruction to β\* = 1. For these sets the factor $\log(2K)$ in the bound for unions of $K$ arcs, which is about $L\log Q$, is not needed. The periodic case (Theorem A⁺ in `zygmund-exponent-3/second_reading_AB.md`) is still stronger in one respect: there the number $L$ of levels is arbitrary.
2. *Which side is more likely (heuristic).* Dust with $L\lesssim n$ well-separated scales cannot give β\* > 1. By Dirichlet's theorem the "jump" device of the earlier passes fails for holes of relative size larger than $\frac2{n+1}$ (remark after Lemma 1), which could have been a hint for a lower bound at such holes; Lemma 1 shows that these holes are cheap too. We know no family that points to β\* > 1.
3. *What the method does not reach.* (a) Dust with $L\gg n$ irregular scales: every scale costs at least a polynomial factor, so the bound is $CL\log n$. A combination with the batching of `zygmund-exponent-3` (many levels with total hole size $\lesssim\frac1n$ filled by one relation) is the natural next step; the attached holes near coarser holes are the difficulty. (b) Bounded ratios $Q_j$: the finer holes next to a hole of scale $d_r$ occupy about $An/Q_r$ positions, so one scale costs $\exp(C\frac nQ\log n)$; for $L\asymp n$ this is $n^2$ again. (c) General sets, with holes and components of comparable size at every scale. Proposition 4 reduces a growth step for a general set to a geometric question: is there a step $t\le\tau_E$ such that a set of measure $\ge c\mu(\mu/R)^\alpha$ of points outside $E$ has clusters of missing positions with $O(R/\mu)$ elements along $x+\mathbb Zt$? For $\alpha<1$ this would give $\beta^*\le1+\alpha$ by Proposition 7.1 (b) of the paper `zygmund-exponent` (condition (ML2)). It fails for sets whose complement contains thick gaps at the scale $\tau_E$; those gaps are filled by the growth lemma of `zygmund-exponent-3`, not by Lemma 1.
4. β\* is unchanged: $1\le\beta^*\le2$.

## 9. Literature and verdict

*Used or read:* Nazarov 1993 (Theorem 1.4, Section 3.4) and the sheets N133, N132, N127, N234; the paper `zygmund-exponent` and the targets `zygmund-exponent`, `zygmund-exponent-3`, `zygmund-special-classes`; Kovrizhkin, J. Math. Anal. Appl. 288 (2003) and Saucedo–Tikhonov, arXiv:2603.21950 (through the sheet). *Searched on 22 December 2026* (arXiv: Turán lemma and lacunary, Zygmund and lacunary and quantitative, Turán–Nazarov, Logvinenko–Sereda and lacunary, uncertainty principle and Sidon): nothing on multi-scale sets for Zygmund spectra.

- Lemma 1: elementary, from Turán's lemma and Parseval's formula. We did not find it in this form. **New as far as we can tell** as a tool in this problem.
- Theorem 2, Corollary 3: **new as far as we can tell.** The scheme (one relation of order $\asymp R/\mu$ per scale, filling from fine to coarse) is Nazarov's in spirit; the relation step is the one of the sheet.
- Proposition 4: elementary consequence of Lemma 1 and (F1); it replaces the "progression form" of `zygmund-exponent/constructor_B.md`, §3.7 (CB9), where all other positions had to be known.

## 10. Steps an auditor should attack hardest

1. **Lemma 1**: the index bookkeeping in (4.1), in particular that $W$ and $\partial G$ contain all positions that occur; the use of (F2) for the exponential sum $V$ with $N$ terms on the small set $S'$, whose measure is only $\gtrsim\frac1{n+1}$.
2. **Lemma 5 (iii)**: the case of a level-$r$ hole of another cluster, and that groups of the same level are not compared in step $r$. A root-level-$r$ hole may lie close to a level-$r$ hole that was attached to a coarser cluster only if they are in the same group.
3. **Step 1**: $A_{r+1}$ does not meet $U_r$, although the sets $\hat H_K$ of finer clusters lie close to coarser holes.
4. **Step 3**: the positions in $\partial G$ lie in $A_{r+1}$; $G$ is finite and does not wrap around the circle; the bound for $|G|$.
5. **Step 2**: the measure bound, which uses $Q_j\ge8A$ and $d_1\le\frac\mu4$; for $\mu$ close to $1$ it uses $A\ge1$.
6. The dependence on $A$ in the final bound, in particular in Corollary 3 (b), where $A$ depends on the placement.
7. The numerical checks in `code_A/` test Lemma 1 on random data and Lemma 5 together with the measure bound of Step 2 on random and adversarial placements; they are evidence, not proof.

## 11. Proposed text for the sheet

To be inserted in "Our progress" of N133 after the subsection on small periodic holes. In the paragraph "Still open" replace "in particular sets with structure at many scales and no periodicity ("multi-scale dust"), for which a bound $\log C(E,\Lambda)=o(n^2)$ is necessary for $\beta^*<2$" by "in particular dust with more than about $n$ irregular scales or with bounded ratios of consecutive scales".

```latex
\subsection*{Multi-scale dust with holes at arbitrary positions}
\begin{theorem*}
There is an absolute constant $C$ with the following property. Let $d_1>\dots>d_L$ with $1/d_1\in\N$ and integer ratios $Q_j=d_j/d_{j+1}$, let $I$ be an arc that is a union of cells of length $d_1$, and for every $j$ remove from every cell of length
$d_j$ at most one interval, at an arbitrary position in the cell, of length at most $\rho_jd_j$, $\rho_j\le\frac1{64}$. Let $E$ be the remaining set, $\mu=\mu(E)>0$, $A=|I|/\mu$, $d_1\le\frac\mu4$, $Q_j\ge8A$ and $R(\Lambda)\le R$, $R\ge1$. Then
\[
\log C(E,\Lambda)\le C\Bigl[\frac R\mu\Bigl(1+A\sum_j\rho_j+A\sum_{j<L}\frac1{Q_j}\Bigr)+L\Bigr]\log\frac{2AR}\mu .
\]
\end{theorem*}
So for $\sum_j\rho_j\le\frac12$, $L\le R/\mu$ and $Q_j\ge\max(16,L)$ the power $1$ holds up to one logarithm. In particular the dust of Problem~8.4 of the paper quoted at the end of this section (one hole of relative size $\frac1{n+1}$ in each cell of
each of $L\le n\asymp R/\mu$ scales, at random positions, ratios of the scales at least $n$) satisfies $\log C(E,\Lambda)=O(n\log n)$ with probability at least $1-9d_1/|I|$, uniformly in $\Lambda$ and in the ratios; for every fixed placement with
$|E|\ge|I|/A$ the bound is $O(An\log(2An))$. Holes at irregular positions were open before.

\noindent\emph{Gap filling.} The proof uses the following consequence of Tur\'an's lemma. Let $a_0,\dots,a_n$ satisfy $\sum|a_k|^2=1$ and let $g_l=\sum_ka_ku_{l+k}$ for a sequence $(u_l)_{l\in\Z}$. For a set $G$ of $N$ integers, anywhere on the line,
\[
\sum_{l\in G}|u_l|^2\le(Cn)^{2N}\Bigl(\sum_l|g_l|^2+n\sum_{l\notin G}|u_l|^2\Bigr),
\]
where both sums on the right run only over positions within distance $n$ of $G$. So the values of an approximate recurrence at $N$ unknown positions are controlled at a cost that depends on their number, not on their arrangement. \emph{Proof:} let $v$ be $u$ on $G$ and
$0$ elsewhere. The convolution of $a$ with $v$ differs from $g$ only by the known values near $G$. By Parseval its norm is $\int|q|^2|V|^2$, where $V$ is an exponential sum with $N$ terms and $q$ the polynomial with coefficients $a_k$. The set where $|q|^2\ge\frac12$
has measure at least $\frac1{2(n+1)}$, and Tur\'an's lemma \cite[Theorem~1.4]{N93} for $V$ on this set gives the claim. $\square$

\noindent\emph{Idea of the proof of the theorem.} Attach each hole that is closer than $d_j/4$ to coarser holes to them, and fill the remaining clusters from the finest scale to the coarsest. At the scale $d_r$ take one relation of order $n\asymp R/\mu$ between the shifts of $f$ by
multiples of $t\asymp d_r/(An)$, as in Step~2 of the first proof, from the set that is already filled; this set loses at most half of its measure under the $n$ shifts, because at this scale only coarser holes are left. Along a progression with step $t$ the points of a
cluster occupy at most $CAn(\rho_r+1/Q_r)+2$ positions, and the positions around them are already filled. By the gap-filling estimate the scale costs a factor $(Cn)^{2N_r}$ times a power of $n$. An arc remains, for which \eqref{eq:arcs} is used. $\square$

\noindent\emph{Credit and novelty.} The relation step and the filling scheme are Nazarov's \cite{N93} and those of the theorems above. As far as we can tell, the gap-filling estimate and the theorem are new. For periodic positions and any number $L$ of scales see the preceding subsection.
```

## Errata after the audit (22 December 2026)

Added by the recorder; the text above is unchanged. No proof is affected. Details: `audit_hostile_A.md`, Section 6.

- **E1 (F1).** "This settles Problem 8.4 … in the positive" (status paragraph) and the same claim in Section 8, item 1, are too strong. The problem puts no lower bound on the ratio $Q$ of the scales and asks for uniformity in $Q$. Corollary 3 (b) answers it for ratios at least $\max(n,8A)$ only. For all ratios $\ge2$ see `theorem_X.md` (checked in `check_theorem_X.md`).
- **E2 (F2).** The sheet text in Section 11 omits hypotheses. The bound for a fixed placement needs $Q_j\ge\max(n,8A)$, $d_1\le\frac\mu4$, $n\ge63$, $n\mu\ge8$; the statement on random positions needs $n\ge63$, $d_1\le|I|/24$, $n|I|\ge48$.
- **E3 (F3).** The new wording of "Still open" in Section 11 is superseded by the later results of this target.
- **E4.** The probability $1-9d_1/|I|$ in Corollary 3 (b) is correct, but it does not tend to $1$ for a fixed ratio $|I|/d_1$. A better bound, $1-\frac{13\,d_1}{(n+1)^2|I|}\ge1-\frac{13}{(n+1)^2}$, is in `theorem_X.md`, Corollary X2.
- The sheet does not use the text of Section 11, but a new one.
