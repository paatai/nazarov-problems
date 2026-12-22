Curated by Paata Ivanisvili

# Multi-scale dust in the quantitative Zygmund theorem, II: any number of scales

Problem N133. Target `zygmund-exponent-4`, constructor A, second report. It strengthens Theorem 2 of `constructor_A.md` (md5 0ab722f300847d65e66a4d826f675eec): the term $L$, the number of scales, disappears. The facts (F1)–(F3), inequality (3.1) and Lemma 1 are those of `constructor_A.md`, Sections 3 and 4; everything else is proved here. This version 11:42 PT, 22 December 2026.

**Status: PARTIAL.** $1\le\beta^*\le2$ is unchanged. Proved: for multi-scale dust with holes at arbitrary positions, at *any number* of scales,
$$\log C(E,\Lambda)\le C\,\frac R\mu\Bigl(1+A\sum_{j\le L}\rho_j+A\sum_{j<L}\frac{d_{j+1}}{d_j}\Bigr)\log\frac{2AR}\mu,\qquad A=\frac{|I|}\mu .$$
So the exponent is $1$, up to one logarithm, whenever the total relative size of the holes and the sum of the ratios $d_{j+1}/d_j$ are bounded, whatever the number of scales. The first report needed $L\lesssim R/\mu$ in addition.

## 1. Claims

Notation as in `constructor_A.md`, Section 1.

**Theorem 6.** *There is an absolute constant $C$ with the following property. Let $L\ge1$, $d_1>\dots>d_L>0$ with $1/d_1\in\mathbb N$ and $Q_j:=d_j/d_{j+1}\in\mathbb N$ for $1\le j<L$; let $M\in\mathbb N$, $Md_1\le1$ and $I=[0,Md_1)\subset\mathbb T$. For each $1\le j\le L$ let at most one hole be given in every cell $[kd_j,(k+1)d_j)\subset I$: an interval contained in the cell, at an arbitrary position, of length at most $\rho_jd_j$, $0\le\rho_j\le\frac1{64}$. Let $E$ be $I$ without all these holes, $\mu=|E|>0$, $A=|I|/\mu$, $R\ge1$ and $R(\Lambda)\le R$. If $d_1\le\frac\mu4$ and $Q_j\ge16A$ for $1\le j<L$, then*
$$\log C(E,\Lambda)\le C\,\frac R\mu\Bigl(1+A\sum_{j=1}^L\rho_j+A\sum_{j=1}^{L-1}\frac1{Q_j}\Bigr)\log\frac{2AR}\mu .$$

**Corollary 7.** *If moreover $\sum_j\rho_j\le\frac12$, $\sum_{j<L}Q_j^{-1}\le1$ and $Q_j\ge32$ for all $j<L$, then $\log C(E,\Lambda)\le C\frac R\mu\log\frac{2R}\mu$, whatever the number $L$ of scales and the positions of the holes.*

For instance: $L\le N^2$ scales with holes of relative size at most $\frac1{2N^2}$ and ratios $Q_j\ge\max(32,N^2)$, for any $N$.

## 2. Claim ledger

Theorem 6 and Corollary 7: **[proved]**, Sections 3–5. The count of excluded steps in 4.2 was also tested on random configurations (`code_A/check_steps.py`); evidence only. The bound for ratios $Q_j$ of order $n$ and $L\gg n$ scales, where $\sum1/Q_j\approx L/n$, is still of order $L\log n$: **[open]** whether this can be improved.

## 3. Batches and clusters

Assume the hypotheses of Theorem 6. Let $n=\lfloor8R/\mu\rfloor\ge8$, $C_1=128$, $c_2=\frac1{6000}$, $Q_L:=\infty$, $d_{L+1}:=0$ and
$$\eta_j=\rho_j+\frac1{Q_j}\qquad(1\le j\le L).$$

*Batches.* A scale $j$ is *thick* if $\eta_j>\frac{c_2}{2An}$, otherwise *thin*. We divide $1,\dots,L$ into batches of consecutive scales. Each thick scale is a batch by itself. Every maximal run of thin scales is divided from left to right into batches that are as long as possible with $\sum_{j\in B}\eta_j\le\frac{c_2}{An}$. As $\eta_j\le\frac{c_2}{2An}$ for thin scales, every batch of a run except its last one has sum larger than $\frac{c_2}{2An}$. There are at most $\frac{2An}{c_2}\sum_j\eta_j$ thick scales, hence at most one more run than that, and at most $\frac{2An}{c_2}\sum_j\eta_j$ batches that are not the last of their run. So the number of batches is at most
$$1+\frac{6An}{c_2}\sum_{j=1}^L\eta_j .\tag{3.1$'$}$$
For a batch $B=\{a,\dots,b\}$ let $d_B=d_a$ and $d_B^+=d_{b+1}$, the largest scale of the next batch ($0$ if $b=L$). Then $d_B^+\le\frac{d_a}{16}$, and $d_B^+\le d_j/Q_j$ for all $j\in B$. The batches are ordered from coarse to fine; "earlier" means coarser. The complement $Y_0$ of $I$ (as in `constructor_A.md`, Section 5; empty if $I=\mathbb T$) is batch $0$, with $d_0^+:=d_1$. Holes are replaced by their closures.

*Clusters.* We go through the batches from coarse to fine. At the start the only cluster is $\{Y_0\}$ (none if $Y_0=\emptyset$). For a batch $B=\{a,\dots,b\}$ we take every hole $h$ of a scale in $B$. If $\operatorname{dist}(h,c)\le\frac{d_a}4$ for a component $c$ of a cluster that exists before $B$, we add $h$ to one such cluster; we say that $h$ is *attached*. Otherwise $h$ is *free*, and it starts a new cluster with root $h$. Holes of the same batch are not compared with each other. At the end every hole belongs to exactly one cluster. The components of a cluster are $Y_0$ or holes, and each belongs to a batch.

**Lemma 8.** (C1) *Let $B$ be a batch (or batch $0$) and $K$ a cluster whose root is in a batch $\le B$. Every point of a component of $K$ from a batch $>B$ has distance at most $0.31\,d_B^+$ from a component of $K$ from a batch $\le B$.*

(C2) *Let $h$ be a free hole of scale $j\in B$ and $\hat H_h=\{y:\operatorname{dist}(y,h)\le0.35\,d_B^+\}$. The cluster with root $h$ lies in $\hat H_h$, and $|\hat H_h|\le d_j\eta_j$.*

(C3) *Let $h$ be a free hole of a batch $B=\{a,\dots,b\}$ and $\operatorname{dist}(y,\hat H_h)\le\frac{d_a}{10}$. Then $y$ has distance larger than $0.31\,d_B^+$ from every component from a batch $<B$, in particular from $Y_0$.*

(C4) *Let $U_B$ be the union of all clusters with roots in batches $\le B$ (including $Y_0$), and $V_B$ the union of the closed $0.35\,d_B^+$-neighbourhoods $J_{h'}$ of all holes $h'$ of scales in $B$. If $y\in U_B$ and $\operatorname{dist}(y,\hat H_h)\le\frac{d_a}{10}$ for a free hole $h$ of $B$, then $y\in V_B$.*

*Proof.* (C1) Let $y$ belong to a hole $h_1$ of a scale in a batch $B_1=\{a_1,\dots\}>B$, which was attached to a component from an earlier batch at distance at most $\frac{d_{a_1}}4$. As $|h_1|\le\frac{d_{a_1}}{64}$, $y$ has distance at most $0.266\,d_{a_1}$ from that component. If this component is still from a batch $>B$, we repeat the argument. The batches decrease, and the largest scales of the batches $>B$ are at most $d_B^+,\frac{d_B^+}{16},\dots$; so the total distance is at most $0.266\cdot\frac{16}{15}d_B^+\le0.31\,d_B^+$. (C2) After $B$ only holes of later batches are added to the cluster of $h$; use (C1) with this $B$. $|\hat H_h|\le\rho_jd_j+0.7\,d_B^+\le\rho_jd_j+0.7\frac{d_j}{Q_j}$. (C3) Otherwise $\operatorname{dist}(h,c)\le0.35\,d_B^++\frac{d_a}{10}+0.31\,d_B^+\le0.15\,d_a<\frac{d_a}4$ for a component $c$ of a cluster that exists before $B$, and $h$ would be attached. (C4) Let $y$ belong to a component $c$ of a cluster $K\subset U_B$. If $c$ is from a batch $<B$, then (C3) gives a contradiction. If $c$ is from $B$, then $y\in V_B$. If $c$ is from a batch $>B$, then by (C1) $y$ has distance at most $0.31\,d_B^+$ from a component from a batch $\le B$; by (C3) this component is a hole of $B$, and $y\in V_B$. $\square$

## 4. Filling the batches

Let $f\in L^2_\Lambda$, $f\ne0$. We fill the batches from fine to coarse. For a batch $B$ let $\hat H_B$ be the union of the sets $\hat H_h$ over all free holes $h$ of $B$. Let $A'_B$ be $E$ together with $\hat H_{B'}$ for all batches $B'>B$, and $A_B=A'_B\cup\hat H_B$.

**Lemma 9.** *Up to null sets, $A'_B\supset I\setminus U_B$, and $A'_B$ does not meet the components from batches $\le B$. If $B$ is the coarsest batch, then $A_B\supset I\setminus U_0$, where $U_0$ is the cluster with root $Y_0$ (empty if $Y_0=\emptyset$).*

*Proof.* $E=I\setminus(\text{all holes})$ up to a null set, and every component of $U_{B'}\setminus U_B$, $B'$ the batch after $B$, belongs to a cluster with a root in $B'$, hence to $\hat H_{B'}$ by (C2). This gives the first claim by induction, starting from the finest batch, and the last one in the same way. For the second claim, $E$ meets no hole and $Y_0$ only in a null set. Let $h$ be a free hole of a batch $B''>B$ and $c$ a component from a batch $\le B$. Then $c$ exists before $B''$, so $\operatorname{dist}(h,c)>\frac{d_{B''}}4>0.35\,d_{B''}^+$, and $\hat H_h$ does not meet $c$. $\square$

**4.1 Relations.** Let $B=\{a,\dots,b\}$ and $t_B=\frac{d_a}{C_1An}$. For $0<t\le t_B$ let $E_t'=\bigcap_{k=0}^n(A'_B-kt)$. *Then $|E_t'|\ge\frac\mu2$.* Let $x\in A'_B\setminus E'_t$; up to a null set $x+kt\in U_B$ for some $1\le k\le n$ (if $Md_1<1$, then $\mathbb T\setminus I\subset Y_0$ up to a null set). By (C1), $U_B$ lies in the closed $0.31\,d_B^+$-neighbourhood of $Z\cup Z_B$, where $Z$ is the union of all components from batches $<B$ and $Z_B$ the union of all holes of $B$. By Lemma 9, $x\notin Z\cup Z_B$.

- *Near $Z$.* $\operatorname{dist}(x,Z)\le0.31\,d_B^++nt_B$. $Z$ consists of $Y_0$ and holes of scales $<a$, so of at most $1+\sum_{j<a}\frac{|I|}{d_j}$ arcs. If $a\ge2$, then $d_a\le\frac{d_{a-1}}{16A}$ and $\sum_{j<a}\frac1{d_j}\le\frac{16}{15d_{a-1}}$, so the measure of these $x$ is at most $2\bigl(\frac{0.31}{16}+\frac1{128}\bigr)\frac{d_{a-1}}{16A}\bigl(1+\frac{16}{15}\frac{|I|}{d_{a-1}}\bigr)\le0.01\,\mu$, because $d_{a-1}\le\frac\mu4$ and $|I|=A\mu$. If $a=1$, it is at most $2\bigl(\frac{0.31}{16}+\frac1{128}\bigr)d_1\le0.02\,\mu$.
- *Near $Z_B$, $B$ thin.* For an arc $J$ and any $t$ the set of all $x$ with $x+kt\in J$ for some $1\le k\le n$ has measure at most $n|J|$. There are at most $\frac{|I|}{d_j}$ holes of scale $j$; so the measure is at most $n\sum_{j\in B}\frac{|I|}{d_j}(\rho_jd_j+0.62\,d_B^+)\le n|I|\sum_{j\in B}\eta_j\le c_2\mu$.
- *Near $Z_B$, $B=\{j\}$ thick.* $\operatorname{dist}(x,h')\le0.31\,d_{j+1}+nt_B$ for a hole $h'$ of scale $j$, and $x\notin h'$. The measure is at most $2\bigl(\frac{0.31}{16A}+\frac1{128A}\bigr)|I|\le0.06\,\mu$.

Altogether at most $\frac\mu2$. As in Step 2 of `constructor_A.md`, $\dim V\le n$ for the space $V$ of (F1) for $E_t'$, and by (3.1) there is for every $t\in(0,t_B]$ a unit vector $a^{(t)}\in\mathbb C^{n+1}$ such that $g_t=\sum_ka_k^{(t)}f(\cdot+kt)$ satisfies
$$\|g_t\|^2\le\kappa_B^2:=\frac{4(n+1)}\mu\int_{A'_B}|f|^2 .\tag{4.1}$$

**4.2 Thin batches.** *For a thin batch $\int_{A_B}|f|^2\le\frac{Cn^3}\mu\int_{A'_B}|f|^2$.*

Let $h$ be a free hole of $B$ and $x\in\hat H_h$, and let $T_x$ be the set of all $t\in[\frac{t_B}2,t_B]$ such that $x+lt\notin V_B$ for all $l\in\mathbb Z$ with $0<|l|\le n$.

*Claim: $|T_x|\ge\frac{t_B}4$.* Let $J_{h'}$ be one of the arcs in $V_B$, $h'$ of scale $j'\in B$, and $s=|J_{h'}|$. By (C2) $s\le d_{j'}\eta_{j'}\le d_a\frac{c_2}{An}=C_1c_2t_B\le\frac{t_B}4$. If $x\in J_{h'}$, then $x+lt\notin J_{h'}$ for all $l\ne0$ and $t\ge\frac{t_B}2$, because $|lt|\ge\frac{t_B}2>s$. Otherwise let $J_{h'}$ lie to the right of $x$ (the left side is the same with $l<0$), at distance $y$. If $y<\frac{t_B}4$, then $y+s<\frac{t_B}2\le lt$ for all $l\ge1$, so $x+lt\notin J_{h'}$. If $y\ge\frac{t_B}4$, then $y\ge s$. Only those $l\ge1$ with $\frac y{t_B}\le l\le\frac{2(y+s)}{t_B}\le\frac{4y}{t_B}$ matter, and for each of them the set of $t$ with $x+lt\in J_{h'}$ has measure at most $\frac sl$. The sum of $\frac1l$ over these $l$ is at most $1+\log4\le2.4$ if $y\ge t_B$, and at most $1+\frac12+\frac13\le2.4$ if $y<t_B$. So $J_{h'}$ excludes a set of $t$ of measure at most $2.4\,s\le2.4\,d_{j'}\eta_{j'}$. Only arcs $J_{h'}$ at distance at most $nt_B$ from $x$ matter; as each cell contains at most one hole, there are at most $\frac{2nt_B}{d_{j'}}+3$ of them for each scale $j'\in B$. So
$$\Bigl|\bigl[\tfrac{t_B}2,t_B\bigr]\setminus T_x\Bigr|\le2.4\sum_{j'\in B}(2nt_B+3d_{j'})\eta_{j'}\le2.4\,t_B(2n+3C_1An)\frac{c_2}{An}\le2.4\cdot\frac{2+3C_1}{6000}\,t_B\le\frac{t_B}4 .$$

*Filling.* Let $t\in T_x$ and $0<|l|\le n$. The distance of $x+lt$ from $\hat H_h$ is at most $nt_B\le\frac{d_a}{128}$, so $x+lt\notin V_B$ and (C4) give $x+lt\notin U_B$, hence $x+lt\in A'_B$ by Lemma 9 (for almost all $x$ and $t$). So Lemma 1 for $u_l=f(x+lt)$ with $G=\{0\}$, $N=1$, gives
$$|f(x)|^2\le C_0(n+1)\Bigl(\sum_{-n\le l\le0}|g_t(x+lt)|^2+(n+1)\sum_{0<|l|\le n}\mathbf 1_{A'_B}(x+lt)|f(x+lt)|^2\Bigr).\tag{4.2}$$
We may choose $a^{(t)}$ as a piecewise constant, Borel measurable function of $t$ if we allow $\|g_t\|\le2\kappa_B$: if a unit vector $a$ gives $\|\sum_ka_kf(\cdot+kt)\|\le\kappa_B$, then $\|\sum_ka_kf(\cdot+kt')\|\le2\kappa_B$ for $t'$ near $t$, because translations are continuous in $L^2$; countably many of these neighbourhoods cover $[\frac{t_B}2,t_B]$. (Here $\kappa_B>0$; otherwise $f=0$ almost everywhere on $E$, so $f=0$, since $C(E,\Lambda)<\infty$ by Nazarov's theorem.) We integrate (4.2) over $t\in T_x$, use $|T_x|\ge\frac{t_B}4$, and integrate over $x\in\hat H_B$; for fixed $t$ and $l$ the map $x\mapsto x+lt$ preserves the measure. This gives
$$\int_{\hat H_B}|f|^2\le\frac4{t_B}\cdot\frac{t_B}2\,C_0(n+1)^2\Bigl(4\kappa_B^2+2n\int_{A'_B}|f|^2\Bigr)\le\frac{Cn^3}\mu\int_{A'_B}|f|^2 .$$

**4.3 Thick batches.** *For a thick batch $B=\{j\}$, with $N_j:=2C_1An\eta_j+2$,*
$$\int_{A_B}|f|^2\le\Bigl[1+\bigl(C_0(n+1)\bigr)^{2N_j-1}\cdot60An\Bigl(\frac{4(n+1)}\mu+n+1\Bigr)\Bigr]\int_{A'_B}|f|^2 .$$

Let $t=t_B=\frac{d_j}{C_1An}$, let $h$ be a free hole of scale $j$ and $x\in\hat H_h=J_h$, with a null set of $x$ omitted. Let $G$ be the set of all $l\in\mathbb Z$ that can be reached from $0$ by a chain $0=l_0,l_1,\dots,l_m=l$ with $x+l_it\in V_B$ and $|l_i-l_{i-1}|\le n$. (Here $V_B$ is the union of the arcs $J_{h'}$ of scale $j$.)

*The chain stays in two arcs.* Consecutive points of a chain have distance at most $nt=\frac{d_j}{128A}\le\frac{d_j}{128}$. If the chain goes from $J_{h'}$ to $J_{h''}$ with $h'\ne h''$, then $\operatorname{dist}(h',h'')\le\frac{d_j}{128}+0.7\,d_{j+1}\le0.052\,d_j$, so $h'$ and $h''$ lie in neighbouring cells. If the chain visits three arcs, then some hole $h'$ of scale $j$ has distance at most $0.052\,d_j$ from holes in both neighbouring cells, so $|h'|\ge0.89\,d_j$, which contradicts $\rho_j\le\frac1{64}$. So $G$ corresponds to positions in $J_h$ and at most one further arc $J_{h'}$, and $|J_h|,|J_{h'}|\le d_j\eta_j\le0.079\,d_j$. By induction along the chain, all its points have distance at most $|J_h|+|J_{h'}|+\frac{d_j}{128}\le\frac{d_j}5$ from $x$, so there is no wrapping around the circle. Hence $|l|t\le\frac{d_j}5$ for $l\in G$, and $|G|\le\frac{|J_h|+|J_{h'}|}t+2\le N_j$.

*The neighbours are known.* Let $l\in\partial G$. Then $x+lt\notin V_B$, since otherwise $l\in G$. Its distance from $\hat H_h$ is at most $nt+|J_{h'}|+nt\le0.095\,d_j$. By (C4) $x+lt\notin U_B$, so $x+lt\in A'_B$ by Lemma 9. All $l\in W\cup\partial G$ satisfy $|l|\le\frac{d_j}{5t}+n\le27An$. Lemma 1 and (4.1) give, as in Step 3 of `constructor_A.md`,
$$\int_{\hat H_B}|f|^2\le\bigl(C_0(n+1)\bigr)^{2N_j-1}(54An+1)\Bigl(\kappa_B^2+(n+1)\int_{A'_B}|f|^2\Bigr).\qquad\square$$

## 5. End of the proof of Theorem 6

By 4.2, 4.3 and $n\le\frac{8R}\mu$, $\frac1\mu\le\frac R\mu$, the factor of a thin batch has logarithm at most $C\log\frac{2AR}\mu$, and that of a thick batch $\{j\}$ at most $C(An\eta_j+1)\log\frac{2AR}\mu$. By (3.1$'$) the product over all batches satisfies
$$\log\frac{\int_{A_{B_1}}|f|^2}{\int_E|f|^2}\le C\Bigl(1+An\sum_{j\le L}\eta_j\Bigr)\log\frac{2AR}\mu\le C\frac R\mu\Bigl(1+A\sum_{j\le L}\rho_j+A\sum_{j<L}\frac1{Q_j}\Bigr)\log\frac{2AR}\mu,$$
where $B_1$ is the coarsest batch; here $1\le\frac R\mu$. By Lemma 9 and (C1) for batch $0$, $A_{B_1}$ contains $I$ (if $I=\mathbb T$), or the arc $J=(0.31\,d_1,Md_1-0.31\,d_1)$ with $|J|\ge|I|-0.62\,d_1\ge\frac\mu2$. (F3) for $J$ costs a factor $e^{CR/\mu}$. $\square$

*Corollary 7.* As in Corollary 3 (a), $\sum_j\rho_j\le\frac12$ gives $A\le2$, so $Q_j\ge32\ge16A$, and Theorem 6 gives the claim.

*Remarks.* 1. For thin batches Lemma 1 is only used with one unknown position, where it is a jump over the hole with a polynomial loss. What makes a jump possible at irregular positions is the average over a real step $t\in[\frac{t_B}2,t_B]$: most steps avoid all other holes of the batch at once. In the periodic case the step was averaged over multiples of a lattice step instead (sheet N133, small periodic holes). 2. For thick scales the progression must hit the hole, and Lemma 1 pays $(Cn)^{2N}$ for the $N\asymp An\eta_j$ positions in it. 3. The attachment radius $\frac{d_a}4$ of a batch is measured by its *coarsest* scale. So holes of all scales of the batch that lie near a coarser hole are filled together with that hole; this is where $1/Q_j$ enters.

## 6. Bearing on the question, and what stays open

1. *Multi-scale dust is not an obstruction to β\* = 1*, at any number of scales, as long as the holes have bounded total relative size and the ratios of consecutive scales grow so that $\sum_j d_{j+1}/d_j$ is bounded. Problem 8.4 of the paper `zygmund-exponent` (holes at random positions) is the special case $L\le n$, $Q_j\ge n$ of Corollary 3 of `constructor_A.md`; Theorem 6 covers any number of scales. For periodic positions the sheet has a bound of the same order for small holes, $\max_j\rho_j\le c_0/n$ (Proposition A, with a condition on $Q$ and $\sum\rho_j\le1$; Theorem A⁺ in `zygmund-exponent-3/second_reading_AB.md` drops both conditions); Theorem 6 needs no periodicity and allows $\rho_j$ up to $\frac1{64}$, but it needs $\sum_jQ_j^{-1}$ bounded.
2. *The factor $\log(2K)$.* A dust set of Theorem 6 is a union of $K\approx|I|/d_L$ arcs, so $\log K\approx\sum_j\log Q_j$, which is not bounded. For these sets $\log C(E,\Lambda)\le C\frac R\mu\log\frac{2R}\mu$; the factor $\log(2K)$ is replaced by $\log\frac{2R}\mu$.
3. *What remains.* (a) Bounded ratios: a hole of scale $d_r$ carries the finer holes next to it, about $An/Q_r$ positions in Lemma 1, so $L\asymp n$ scales with $Q\asymp1$ cost $\exp(Cn^2\log n)$ again. Here is the remaining multi-scale obstruction: holes of comparable sizes at many consecutive scales next to each other, as in Cantor sets with bounded ratios. (b) General sets: by Proposition 4 of `constructor_A.md` a growth step needs many points outside $E$ whose missing positions along a progression with an admissible step form small clusters. (c) β\* > 1: no candidate.

## 7. Literature

As in `constructor_A.md`, Section 9. Theorem 6: **new as far as we can tell.** The batches of thin scales and the average over steps are those of the periodic case on the sheet (Proposition A), with real steps in place of lattice steps; the attachment of holes to coarser holes and Lemma 1 are new here.

## 8. Steps an auditor should attack hardest

1. **(C1)–(C4)**: the chain bound across batches, which uses that the largest scales of consecutive batches differ by a factor at least $16$; and (C4), which says that near a free hole every point of an earlier cluster lies in $V_B$.
2. **4.1**: the three measure bounds; the thin case uses only $n|J|$ per arc and the batch sum $\sum_B\eta_j\le\frac{c_2}{An}$.
3. **4.2**: the count of the bad steps $t$, in particular the arcs close to $x$ and the case $y<t_B$; the measurable choice of $a^{(t)}$.
4. **4.3**: the chain of positions stays in two arcs, and its neighbours are known.
5. **Counting batches** (3.1$'$) and the final sum.

## 9. Proposed text for the sheet

This replaces the text proposed in `constructor_A.md`, Section 11 (same place on the sheet; in "Still open" replace "in particular sets with structure at many scales and no periodicity ("multi-scale dust"), for which a bound $\log C(E,\Lambda)=o(n^2)$ is necessary for $\beta^*<2$" by "in particular multi-scale dust whose consecutive scales have bounded ratios").

```latex
\subsection*{Multi-scale dust with holes at arbitrary positions}
\begin{theorem*}
There is an absolute constant $C$ with the following property. Let $d_1>\dots>d_L$ with $1/d_1\in\N$ and integer ratios $Q_j=d_j/d_{j+1}$, let $I$ be an arc that is a union of cells of length $d_1$, and for every $j$ remove from every cell of length
$d_j$ at most one interval, at an arbitrary position in the cell, of length at most $\rho_jd_j$, $\rho_j\le\frac1{64}$. Let $E$ be the remaining set, $\mu=\mu(E)>0$, $A=|I|/\mu$, $d_1\le\frac\mu4$, $Q_j\ge16A$ and $R(\Lambda)\le R$, $R\ge1$. Then
\[
\log C(E,\Lambda)\le C\,\frac R\mu\Bigl(1+A\sum_j\rho_j+A\sum_{j<L}\frac1{Q_j}\Bigr)\log\frac{2AR}\mu .
\]
\end{theorem*}
So if $\sum_j\rho_j\le\frac12$, $\sum_{j<L}Q_j^{-1}\le1$ and $Q_j\ge32$, then $\log C(E,\Lambda)\le C\frac R\mu\log\frac{2R}\mu$, whatever the number of scales and the positions of the holes; for these sets the factor $\log(2K)$ in \eqref{eq:arcs} is not needed.
The dust of Problem~8.4 of the paper quoted at the end of this section has holes of relative size $\frac1{n+1}$ at $L\le n\asymp R/\mu$ scales. If the ratios are at least $\max(n,16A)$, then $\log C(E,\Lambda)=O(An\log(2An))$ for every placement. If the positions are independent and uniform, $n\ge96$
and $d_1\le|I|/24$, then $A\le6$ with probability at least $1-9d_1/|I|$, and the bound is $O(n\log n)$. Holes at irregular positions were open before.

\noindent\emph{Gap filling.} The proof uses the following consequence of Tur\'an's lemma. Let $a_0,\dots,a_n$ satisfy $\sum|a_k|^2=1$ and let $g_l=\sum_ka_ku_{l+k}$ for a sequence $(u_l)_{l\in\Z}$. For a set $G$ of $N$ integers, anywhere on the line,
\[
\sum_{l\in G}|u_l|^2\le(Cn)^{2N}\Bigl(\sum_l|g_l|^2+n\sum_{l\notin G}|u_l|^2\Bigr),
\]
where both sums on the right run only over positions within distance $n$ of $G$. So the values of an approximate recurrence at $N$ unknown positions are controlled at a cost that depends on their number, not on their arrangement. \emph{Proof:} let $v$ be $u$ on $G$ and
$0$ elsewhere. The convolution of $a$ with $v$ differs from $g$ only by the known values near $G$. By Parseval its norm is $\int|q|^2|V|^2$, where $V$ is an exponential sum with $N$ terms and $q$ the polynomial with coefficients $a_k$. The set where $|q|^2\ge\frac12$
has measure at least $\frac1{2(n+1)}$, and Tur\'an's lemma \cite[Theorem~1.4]{N93} for $V$ on this set gives the claim. $\square$

\noindent\emph{Idea of the proof of the theorem.} Group the scales into batches: a scale with $\rho_j+1/Q_j$ larger than $\frac c{An}$ forms a batch of its own, and the other scales are grouped into runs of consecutive scales with $\sum(\rho_j+1/Q_j)\le\frac c{An}$; there are
$O(1+An\sum_j(\rho_j+1/Q_j))$ batches. Attach each hole that is closer than a quarter of the largest scale of its batch to holes of coarser batches to them, and fill the remaining clusters from the finest batch to the coarsest. For a batch with largest
scale $d$ the set that is already filled loses at most half of its measure under $n\asymp R/\mu$ shifts by any $t\le d/(CAn)$, so Step~2 of the first proof gives a relation of order $n$ between the shifts of $f$ by multiples of $t$. In a batch of small holes most
steps $t\in[d/(2CAn),d/(CAn)]$ jump over all holes of the batch, and the gap filling with $N=1$ costs a power of $n$. In a batch of one scale with larger holes the progression meets a cluster in $N\le CAn(\rho_j+1/Q_j)+2$ positions, and the gap filling costs $(Cn)^{2N}$. An
arc of measure at least $\mu/2$ remains, for which \eqref{eq:arcs} is used. $\square$

\noindent\emph{Credit and novelty.} The relation step and the filling scheme are Nazarov's \cite{N93}; batches of small holes and the average over steps are those of the periodic case above. As far as we can tell, the gap filling and the theorem are new.
```

## Errata after the audit (22 December 2026)

Added by the recorder; the text above is unchanged. No proof is affected. Details: `audit_hostile_A2.md`, Section 5.

- **E1.** In 4.2, "By (C2) $s\le d_{j'}\eta_{j'}$" should read "as in the proof of (C2)": the hole $h'$ need not be free. The computation is the same.
- **E2 (G1).** In Section 9, "the factor $\log(2K)$ … is not needed" should read "is replaced by $\log\frac{2R}\mu$".
- **E3 (G2).** In Section 9 the sentence on Problem 8.4 omits hypotheses ($d_1\le\frac\mu4$, $n\mu\ge8$, $n\ge63$ for a fixed placement; $n|I|\ge48$ for random positions), and it must say that the problem puts no lower bound on the ratios.
- **E4 (G3).** For the probability see erratum E4 of `constructor_A.md`.
- **E5.** The question marked "open" in Section 2 (ratios of order $n$ and $L\gg n$ scales) and the obstruction in Section 6, item 3 (a), are settled for small holes, $\rho_j\le c_0/A$, by `theorem_X.md` (checked in `check_theorem_X.md`), where neither $L$ nor the ratios occur.
- The sheet does not use the text of Section 9 literally.
