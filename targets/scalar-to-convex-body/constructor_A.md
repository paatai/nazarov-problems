Curated by Paata Ivanisvili

# N032, constructor A: scalar pointwise sparse domination implies pointwise convex body domination

**Problem id:** N032 (`problems/N032-does-scalar-sparse-domination-imply-convex-body`).
**Times (Pacific):** started Mon Dec 21, 2026, 19:30; finished Mon Dec 21, 2026 (time in `MAIN_READY.txt`).
**Independence:** this report was written before the preprint of Laukkarinen and Lorist was opened. The only information about it that was
available is the summary on the problem sheet (they claim the statement, for forms "by randomization", with the sharp dependence on the
dimension $d$).

**Status: PROVED.** Theorem 1 and Proposition 2 are proved exactly as they are stated in `blind_statements_A.md`: for a *linear* operator $T$
on bounded compactly supported functions on $\mathbb R^N$, scalar pointwise sparse domination of $Tg$ for all scalar $g\in L^\infty_c$ implies
pointwise convex body domination of $(T\otimes I_d)f$ for all $f\in L^\infty_c(\mathbb R^N;\mathbb F^d)$. No kernel, locality, size or
smoothness of $T$ is used. The core is Sections 3–7. Supplements, also proved: (Theorem 3) the constant can be taken linear in $d$ and in
$C/\eta$; (Theorem 4) for a fixed sparseness constant, growth slower than linear in $d$ is impossible, also for the Hilbert transform; (Theorem 5) a scalar
$(1,1)$ sparse *form* bound is enough, and it also gives the convex body $(1,1)$ form bound, linear in $d$; (Theorem 6) the pointwise principle within one
single lattice, for an arbitrary atomic filtration and an arbitrary measure.
**Not claimed:** anything for non-linear $T$; $(r,s)$ forms or $L^r$ averages with $(r,s)\ne(1,1)$; the best constant when the sparseness constant of the convex body
families may tend to $0$ with $d$.

---

## 1. Claims

**Setting.** $\mathbb F=\mathbb R$ or $\mathbb C$. Cubes are half-open with sides parallel to the axes; $\ell(Q)$ is the side length, $\lambda Q$
the concentric cube with $\ell(\lambda Q)=\lambda\ell(Q)$, $\langle g\rangle_Q=|Q|^{-1}\int_Qg$. A *dyadic lattice* is a family
$D=\bigcup_{k\in\mathbb Z}D^{(k)}$ where every $D^{(k)}$ is a partition of $\mathbb R^N$ into cubes of one side length $2^{-k}s$ and every cube of
$D^{(k)}$ is the union of $2^N$ cubes of $D^{(k+1)}$. $D_1,\dots,D_J$ are dyadic lattices such that every cube $Q\subset\mathbb R^N$ is contained in a
cube $\widetilde Q\in\bigcup_jD_j$ with $\ell(\widetilde Q)\le6\,\ell(Q)$. A family $S$ of cubes is *$\eta$-sparse* if there are pairwise disjoint measurable sets
$E_Q\subset Q$, $Q\in S$, with $|E_Q|\ge\eta|Q|$. $A_Sh=\sum_{Q\in S}\langle h\rangle_Q\mathbf 1_Q$. For
$f\in L^1_{loc}(\mathbb R^N;\mathbb F^d)$ let
$\langle\!\langle f\rangle\!\rangle_Q=\{\langle\varphi f\rangle_Q:\varphi:Q\to\mathbb F\text{ measurable},|\varphi|\le1\}$ and
$L_Sf(x)=\sum_{Q\in S}\langle\!\langle f\rangle\!\rangle_Q\mathbf 1_Q(x)$ (Minkowski sum; for $f\in L^1$ and sparse $S\subset D_j$ it converges absolutely for
a.e. $x$, see Section 3). $L^\infty_c$ is the space of bounded measurable functions with compact support. For $\theta,v\in\mathbb F^d$,
$\theta\cdot v=\sum\theta_iv_i$ (no conjugation), and $|v|$ is the Euclidean norm.

**Hypothesis (H).** $T$ is a linear operator from $L^\infty_c(\mathbb R^N;\mathbb F)$ to measurable functions, and there are $C\ge0$, $\eta\in(0,1]$ such that
for every $g\in L^\infty_c(\mathbb R^N;\mathbb F)$ there are $\eta$-sparse families $S_j=S_j(g)\subset D_j$ $(1\le j\le J)$ with
$|Tg|\le C\sum_{j=1}^JA_{S_j}|g|$ almost everywhere.

> **Theorem 1.** Assume (H). For every $d\ge1$ there are $C'$ and $\eta'>0$, depending only on $C,\eta,N,J,d$, such that for every
> $f\in L^\infty_c(\mathbb R^N;\mathbb F^d)$ there are $\eta'$-sparse families $S'_j\subset D_j$ with
> $$(T\otimes I_d)f(x)\in C'\sum_{j=1}^JL_{S'_j}f(x)\qquad\text{for almost every }x.$$
> One can take $\eta'=\tfrac12\,18^{-N}$.

> **Proposition 2.** Assume (H). For a cube $P$ let $\mathcal D(P)$ be the family of its dyadic subcubes ($P$ included) and
> $$M_{T,P}\,g(x)=\sup_{W\in\mathcal D(P),\,W\ni x}\ \operatorname*{ess\,sup}_{y\in W}\,|T(g\mathbf 1_{3P\setminus3W})(y)|,\qquad x\in P.$$
> Then $|\{x\in P:M_{T,P}\,g(x)>\lambda\}|\le\dfrac{C''}{\lambda}\displaystyle\int_{3P}|g|$ for all $g\in L^\infty_c$, all cubes $P\subset\mathbb R^N$ and all $\lambda>0$, with
> $C''=c(N)J^3C/\eta$.

> **Theorem 3 (linear dependence on $d$).** In Theorem 1 one can take $\eta'=\tfrac12\,18^{-N}$ and $C'=c(N)\,J^3\,\dfrac C\eta\,d$, where $c(N)$ depends only on $N$.

> **Theorem 4 (for fixed sparseness linear growth is necessary).** Let $N,J\ge1$ and $\eta'\in(0,1]$. There are $M\in\mathbb N$, $d_0\in\mathbb N$ depending only on $N,J,\eta'$, and
> $c=c(N)\,\eta'^2J^{-2}>0$ with the following properties.
> (a) There is one positive linear operator $T$ (a locally finite sum of dyadic averaging operators) such that $|Tg|\le A_S|g|$ for all
> $g\in L^\infty_c$, with one fixed $\frac1M$-sparse family $S$ of standard dyadic cubes; but for every $d\ge d_0$ there is $f\in L^\infty_c(\mathbb R^N;\mathbb F^d)$
> such that the inclusion $(T\otimes I_d)f\in C'\sum_{j=1}^JL_{S_j}f$ a.e. with $\eta'$-sparse families $S_1,\dots,S_J$ of arbitrary cubes is possible only
> if $C'\ge c\,d$.
> (b) The same lower bound ($N=1$) holds for the Hilbert transform $T=H$ on $\mathbb R$.

> **Theorem 5 (sparse forms).** Let $T$ be linear from $L^\infty_c(\mathbb R^N;\mathbb F)$ to $L^1_{loc}(\mathbb R^N;\mathbb F)$ and suppose:
> **(H′)** there are $C\ge0,\eta\in(0,1]$ such that for all $g,\psi\in L^\infty_c(\mathbb R^N;\mathbb F)$ there are $\eta$-sparse families $S_j\subset D_j$ with
> $\big|\int(Tg)\,\psi\big|\le C\sum_{j=1}^J\sum_{Q\in S_j}|Q|\,\langle|g|\rangle_Q\langle|\psi|\rangle_Q$. (Hypothesis (H) implies (H′).)
> (a) The conclusions of Proposition 2, Theorem 1 and Theorem 3 hold for $T$: the scalar $(1,1)$ sparse form bound implies pointwise convex body domination with $\eta'=\tfrac12\,18^{-N}$, $C'=c(N)J^3\frac C\eta d$.
> (b) For all $d$ and $f,g\in L^\infty_c(\mathbb R^N;\mathbb F^d)$ there are $\tfrac12\,18^{-N}$-sparse families $S'_j\subset D_j$ with
> $$\Big|\int(T\otimes I_d)f\cdot g\Big|\le c(N)J^3\,\frac C\eta\,d\ \sum_{j=1}^J\sum_{Q\in S'_j}|Q|\,\sup\big\{|v\cdot w|:v\in\langle\!\langle f\rangle\!\rangle_Q,\ w\in\langle\!\langle g\rangle\!\rangle_Q\big\}.$$

> **Theorem 6 (martingale version: one lattice, any measure).** Let $(X,\mathcal A,\mu)$ be a measure space with an atomic filtration: for each $k\in\mathbb Z$ a countable partition
> $D_k$ of $X$ into sets of positive finite measure ("cubes"), $D_{k+1}$ refining $D_k$, such that $D=\bigcup_kD_k$ generates $\mathcal A$ up to
> null sets. Averages are taken with respect to $\mu$. Call $S\subset D$ $\Lambda$-Carleson if $\sum_{Q\in S,Q\subset Q_0}\mu(Q)\le\Lambda\mu(Q_0)$ for all $Q_0\in D$. Let $T$ be linear from
> $L^\infty_c(X;\mathbb F)$ (bounded functions vanishing outside finitely many cubes) to measurable functions, and suppose that for every
> $g\in L^\infty_c(X;\mathbb F)$ there is a $\Lambda$-Carleson family $S(g)\subset D$ with
> $|Tg|\le C\sum_{Q\in S(g)}\langle|g|\rangle_Q\mathbf 1_Q$ a.e. Then for all $d\ge1$ and $f\in L^\infty_c(X;\mathbb F^d)$ there is a $6$-Carleson family $S'\subset D$ with
> $$(T\otimes I_d)f(x)\in3480\,C\Lambda\,d\,\sum_{Q\in S'}\langle\!\langle f\rangle\!\rangle_Q\mathbf 1_Q(x)\qquad\text{for a.e. }x.$$
> No regularity (doubling) of $\mu$ or of the filtration is assumed.

> **Corollary 7.** For a linear $T:L^\infty_c(\mathbb R^N;\mathbb F)\to L^1_{loc}$ the following are equivalent (each with some constants, and with the lattices $D_1,\dots,D_J$): (i) scalar pointwise sparse domination (H);
> (ii) the scalar $(1,1)$ sparse form bound (H′); (iii) $T$ is of weak type $(1,1)$ on $L^\infty_c$ and $M_{T,P}$ is of weak type $(1,1)$ in the sense of Proposition 2, uniformly in $P$; (iv) for every $d$, pointwise
> convex body domination; (v) for every $d$, the convex body $(1,1)$ sparse form bound.

---

## 2. Claim ledger

| claim | tag | where |
|---|---|---|
| Proposition 2 | [proved] (two proofs: Section 5, Section 10.1) | Sections 5, 10 |
| Theorem 1 | [proved] | Sections 6–7 |
| Theorem 3 (pointwise, upper bound linear in $d$) | [proved] | Section 8 |
| Theorem 4 (pointwise, lower bound linear in $d$ for fixed $\eta'$) | [proved]; that $H$ satisfies (H) is a cited theorem and is not needed for the lower bound | Section 9 |
| Theorem 5 (form hypothesis, form conclusion) | [proved]; (b) uses Grothendieck's inequality (cited) | Section 10 |
| Theorem 6 (one lattice, any measure) | [proved] | Section 11 |
| Corollary 7 | [proved] | Section 10.4 |
| $(r,s)\ne(1,1)$; best constant for $\eta'\to0$ | not claimed | – |

Theorem 1 uses only Sections 3–7. Theorems 3–6 are supplements; an error in one of them would not affect Theorem 1.

---

## 3. Notation and elementary facts

$Tf=(Tf_1,\dots,Tf_d)$ stands for $(T\otimes I_d)f$. By linearity $T(\theta\cdot f)=\theta\cdot Tf$ a.e. for each fixed $\theta\in\mathbb F^d$. Functions that agree a.e. are identified; if one prefers to regard $T$ as acting on
functions, (H) gives $|T(g-h)|\le C\sum A_{S_j}|g-h|=0$ a.e. when $g=h$ a.e. In particular
$$g=0\ \text{a.e.}\ \Longrightarrow\ Tg=0\ \text{a.e.}\tag{3.1}$$

**(E1)** *If $R,W$ are cubes with $R\cap W\ne\emptyset$ and $\ell(R)\le\ell(W)$, then $R\subset3W$.* Let $W=\prod[a_i,a_i+\ell)$, so $3W=\prod[a_i-\ell,a_i+2\ell)$, and $y\in R\cap W$.
Every $z\in R$ has $|z_i-y_i|<\ell(R)\le\ell$, so $a_i-\ell<z_i<a_i+2\ell$.
*If $W\in\mathcal D(P)$, then $3W\subset3P$:* with $P=\prod[p_i,p_i+\ell(P))$ we have $a_i-\ell(W)\ge p_i-\ell(P)$ and $(a_i+\ell(W))+\ell(W)\le p_i+2\ell(P)$.

**(E2)** For every cube $R$ fix once and for all an index $\iota(R)\in\{1,\dots,J\}$ and a cube $R^*\in D_{\iota(R)}$ with
$$3R\subset R^*,\qquad\ell(R^*)\le18\,\ell(R).\tag{3.2}$$
This is the covering property of the lattices applied to the cube $3R$.

**(E3)** An $\eta$-sparse family $S\subset D_j$ satisfies $\sum_{Q\in S,Q\subset Q_0}|Q|\le\eta^{-1}\sum_{Q\in S,Q\subset Q_0}|E_Q|\le\eta^{-1}|Q_0|$ for every cube $Q_0$.

**Convergence of $L_Sf$.** Let $S\subset D_j$ be sparse and $f\in L^1$. By (E3) a.e. $x$ lies in only finitely many $Q\in S$ with $\ell(Q)\le1$, and for the cubes with $\ell(Q)>1$
that contain $x$ (at most one for each generation) $\sum_Q\langle|f|\rangle_Q\le\|f\|_1\sum_Q|Q|^{-1}<\infty$. So for a.e. $x$ the Minkowski sum $L_Sf(x)$ is a sum of
compact convex sets with summable radii; it is the set of all sums $\sum_Qv_Q$, $v_Q\in\langle\!\langle f\rangle\!\rangle_Q$. As every summand contains $0$, $L_Sf(x)$ contains every finite
partial sum. In the proofs below we always end in a finite partial sum.

**Lemma A (convex body averages).** Let $f\in L^1(Q;\mathbb F^d)$.
(i) $\langle\!\langle f\rangle\!\rangle_Q$ is convex, compact, and $\zeta v\in\langle\!\langle f\rangle\!\rangle_Q$ whenever $v\in\langle\!\langle f\rangle\!\rangle_Q$, $\zeta\in\mathbb F$, $|\zeta|\le1$.
(ii) For $v\in\mathbb F^d$ and $A\ge0$: $v\in A\langle\!\langle f\rangle\!\rangle_Q$ if and only if $|\theta\cdot v|\le A\,\langle|\theta\cdot f|\rangle_Q$ for all $\theta\in\mathbb F^d$.
(iii) If $f\in L^1(Q')$ and $Q\subset Q'$, then $\langle\!\langle f\rangle\!\rangle_Q\subset\frac{|Q'|}{|Q|}\langle\!\langle f\rangle\!\rangle_{Q'}$.

*Proof.* (i) The unit ball of $L^\infty(Q;\mathbb F)$ is convex, invariant under multiplication by $\zeta$, and weak-$*$ compact; $\varphi\mapsto\langle\varphi f\rangle_Q$ is linear and weak-$*$ continuous.
(ii) "Only if": $|\theta\cdot\langle\varphi f\rangle_Q|=|\langle\varphi\,(\theta\cdot f)\rangle_Q|\le\langle|\theta\cdot f|\rangle_Q$. "If": suppose $v\notin B:=A\langle\!\langle f\rangle\!\rangle_Q$. As $B$ is compact and convex,
there is a real-linear functional, which has the form $w\mapsto\operatorname{Re}(\theta\cdot w)$, with $\operatorname{Re}(\theta\cdot v)>\sup_{w\in B}\operatorname{Re}(\theta\cdot w)$. Taking $\varphi=\overline{\theta\cdot f}/|\theta\cdot f|$
($0$ where $\theta\cdot f=0$) we see that the supremum is $\ge A\langle|\theta\cdot f|\rangle_Q$. So $|\theta\cdot v|>A\langle|\theta\cdot f|\rangle_Q$. (iii) If $\varphi$ is defined on $Q$, extend it by $0$ to
$Q'$; then $\langle\varphi f\rangle_Q=\frac{|Q'|}{|Q|}\langle\varphi f\rangle_{Q'}$. $\square$

---

## 4. The weak type inequality for Carleson sums

Let $D$ be a dyadic lattice in $\mathbb R^N$. We say that $a=(a_Q)_{Q\in D}$, $a_Q\ge0$, is *$\Lambda$-Carleson* if $\sum_{Q\in D,Q\subset Q_0}a_Q|Q|\le\Lambda|Q_0|$ for all $Q_0\in D$. Let $M^Dv(x)=\sup_{x\in Q\in D}\langle|v|\rangle_Q$; it is of weak type
$(1,1)$ with constant $1$ and $\|M^Dv\|_2\le2\|v\|_2$ (Doob).

**(4.1) Carleson embedding.** *If $a$ is $\Lambda$-Carleson and $0\le F\in L^1$, then $\sum_Qa_Q|Q|\inf_QF\le\Lambda\int F$.* For $s>0$ let $\mathcal Q_s=\{Q\in D:\inf_QF>s\}$. All these cubes lie in $\{F>s\}$, a set of finite measure, so every
cube of $\mathcal Q_s$ lies in a maximal one; the maximal ones are disjoint; hence $\sum_{Q\in\mathcal Q_s}a_Q|Q|\le\Lambda\sum_{Q_0\text{ maximal}}|Q_0|\le\Lambda|\{F>s\}|$. Integrate over $s\in(0,\infty)$.

**(4.2)** *If $a$ is $\Lambda$-Carleson, $0\le h\in L^1$, $0\le u\in L^2$, $t>0$, then* $\displaystyle\sum_{Q\in D:\,\langle h\rangle_Q\le t}a_Q|Q|\,\langle h\rangle_Q\langle u\rangle_Q\le\Lambda\,(8t\|h\|_1)^{1/2}\|u\|_2.$
For these $Q$ we have $\langle h\rangle_Q\le\inf_Q\min(M^Dh,t)$ and $\langle u\rangle_Q\le\inf_QM^Du$, so by (4.1) with $F=\min(M^Dh,t)M^Du$ the sum is at most $\Lambda\|\min(M^Dh,t)\|_2\,2\|u\|_2$, and
$\|\min(M^Dh,t)\|_2^2=\int_0^t2s\,|\{M^Dh>s\}|\,ds\le2t\|h\|_1$.

**Lemma B.** Let $a$ be $\Lambda$-Carleson and $0\le h\in L^1(\mathbb R^N)$. Put $A_ah=\sum_{Q\in D}a_Q\langle h\rangle_Q\mathbf 1_Q$. Then $|\{A_ah>t\}|\le9\Lambda\,\|h\|_1/t$ for all $t>0$.

*Proof.* If $\Lambda=0$, then $A_ah=0$. Otherwise replace $a$ by $a/\Lambda$ and $t$ by $t/\Lambda$: we may assume $\Lambda=1$. Let $\Omega=\{M^Dh>t\}$; $|\Omega|\le\|h\|_1/t$. Let $0\le u\in L^2$ vanish on $\Omega$. If $\langle u\rangle_Q\ne0$, then $Q\not\subset\Omega$, so $Q$ contains a point where $M^Dh\le t$, and
$\langle h\rangle_Q\le t$. So $\int(A_ah)\,u=\sum_Qa_Q|Q|\langle h\rangle_Q\langle u\rangle_Q\le(8t\|h\|_1)^{1/2}\|u\|_2$ by (4.2). Taking $u=\min(A_ah,m)\mathbf 1_{\{|x|<m\}\setminus\Omega}$, so that $\|u\|_2^2\le\int(A_ah)u$, and letting $m\to\infty$ we get
$\int_{\Omega^c}(A_ah)^2\le8t\|h\|_1$, so $|\{A_ah>t\}\setminus\Omega|\le8\|h\|_1/t$. Add $|\Omega|$. $\square$

*Remark (general measures).* Only the following was used: two cubes are nested or disjoint, and every cube of $\mathcal Q_s$ lies in a maximal one. The doubling property was not used. So (4.1), (4.2) and Lemma B hold for every measure and every atomic
filtration as in Theorem 6. (If increasing chains of cubes may have bounded measures, prove them first for sequences $a$ that vanish outside $\bigcup_{k\ge k_0}D_k$; then every cube of $\mathcal Q_s\cap\bigcup_{k\ge k_0}D_k$ lies in a maximal cube of this family. Let $k_0\to-\infty$ and use monotone convergence. In the proof of Lemma B the sets $\{|x|<m\}$ are replaced by an increasing sequence of sets of finite measure with union $X$.)

**Corollary B′.** Under (H), $|\{|Tg|>\lambda\}|\le C_1\|g\|_1/\lambda$ for $g\in L^\infty_c$, $\lambda>0$, with $C_1=9J^2C/\eta$.

*Proof.* Let $C>0$. If $|Tg(x)|>\lambda$, then (for a.e. such $x$) $A_{S_j}|g|(x)>\lambda/(CJ)$ for some $j$. By (E3) Lemma B applies to $a_Q=\mathbf 1_{Q\in S_j}$ with $\Lambda=1/\eta$. Sum over $j$. $\square$

---

## 5. Proof of Proposition 2

*The difficulty.* The sparse families in (H) depend on the function. For each cube $W$ the hypothesis can be applied to $g\mathbf 1_{3P\setminus3W}$, but the families obtained for different $W$ are unrelated. The idea is
to apply (H) to functions that do not know $W$: remove a *random* union of triples.

Fix $g,P,\lambda$, and assume $C>0$ (if $C=0$, then $T=0$). Neither side changes if $g$ is replaced by $g\mathbf 1_{3P}$; so let $g=0$ outside $3P$. By (E1) $3W\subset3P$, so $g\mathbf 1_{3P\setminus3W}=g\mathbf 1_{(3W)^c}$ for $W\in\mathcal D(P)$. Let
$$\mathcal W=\{W\in\mathcal D(P):\operatorname*{ess\,sup}_W|T(g\mathbf 1_{(3W)^c})|>\lambda\}.$$
Then $\{x\in P:M_{T,P}\,g(x)>\lambda\}=\bigcup_{W\in\mathcal W}W$; it is a countable union of cubes, so it is measurable. It suffices to prove $|\bigcup_{W\in\mathcal W_0}W|\le C''\lambda^{-1}\|g\|_1$ for every finite
non-empty $\mathcal W_0\subset\mathcal W$.

**Step 1 (Vitali).** At step $k=1,2,\dots$ choose $W_k\in\mathcal W_0$ with the largest side length among the $W\in\mathcal W_0$ with $3W\cap3W_i=\emptyset$
for all $i<k$. The process stops with $W_1,\dots,W_m$; the cubes $3W_1,\dots,3W_m$ are pairwise disjoint. If $W\in\mathcal W_0$, let $k$ be the smallest index with $3W\cap3W_k\ne\emptyset$ (it exists, otherwise the process would not have stopped). Then $W$ was a candidate at step $k$, so $\ell(W)\le\ell(W_k)$ and by (E1)
$3W\subset3(3W_k)=9W_k$. Hence $|\bigcup_{W\in\mathcal W_0}W|\le9^N\sum_{k=1}^m|W_k|$.

**Step 2 (removing random unions of triples).** Let $[m]=\{1,\dots,m\}$ and for $G\subset[m]$ let
$$g_G=g\,\mathbf 1_{\mathbb R^N\setminus\bigcup_{k\in G}3W_k}\in L^\infty_c .$$
Fix $k\in[m]$. Then pointwise
$$g\mathbf 1_{(3W_k)^c}=2\cdot\frac1{2^{m-1}}\sum_{G\subset[m],\,G\ni k}g_G\;-\;g_{[m]}.\tag{5.1}$$
Indeed, on $3W_k$ both sides vanish. If $x\in3W_i$ with $i\ne k$ ($i$ is unique), then $g_G(x)=g(x)$ for the $G\ni k$ with $i\notin G$, i.e. for half of the sets $G\ni k$, and $g_G(x)=0$ for the other half; $g_{[m]}(x)=0$: the right side is $2\cdot\frac12g(x)$. If $x\notin\bigcup_i3W_i$, all $g_G(x)=g(x)$ and the right side is $2g(x)-g(x)$.
By linearity, a.e.
$$T(g\mathbf 1_{(3W_k)^c})=2^{2-m}\sum_{G\ni k}Tg_G-Tg_{[m]}.\tag{5.2}$$

**Step 3 (the sparse bound is constant on $W_k$).** For every $G\subset[m]$ let $S_j(g_G)$ be the families from (H). For $1\le i\le J$ and $Q\in D_i$ let
$$n^i_G(Q)=\#\{(j,R):1\le j\le J,\ R\in S_j(g_G),\ \iota(R)=i,\ R^*=Q\}.$$
Let $k\in G$. For a.e. $y\in W_k$
$$|Tg_G(y)|\le C\sum_j\sum_{R\in S_j(g_G),R\ni y}\langle|g_G|\rangle_R .$$
Let $R$ be a cube of this sum with $\langle|g_G|\rangle_R\ne0$. As $g_G=0$ on $3W_k$, $R\not\subset3W_k$. As $y\in R\cap W_k$, (E1) gives $\ell(R)>\ell(W_k)$, and then, again by (E1), $W_k\subset3R\subset R^*$. Moreover $\langle|g_G|\rangle_R\le\frac{|R^*|}{|R|}\langle|g|\rangle_{R^*}\le18^N\langle|g|\rangle_{R^*}$. Therefore
$$\operatorname*{ess\,sup}_{W_k}|Tg_G|\le18^NC\sum_{i=1}^J\ \sum_{Q\in D_i,\,Q\supset W_k}n^i_G(Q)\,\langle|g|\rangle_Q\qquad(k\in G).\tag{5.3}$$
The right side does not depend on the point $y\in W_k$. In (5.2) only sets $G\ni k$ occur, including $[m]$. So (5.2), (5.3) give, extending the sum over $G\ni k$ to all $G\subset[m]$,
$$\operatorname*{ess\,sup}_{W_k}|T(g\mathbf 1_{(3W_k)^c})|\le18^NC\sum_{i=1}^J\ \sum_{Q\in D_i,\,Q\supset W_k}a^i_Q\,\langle|g|\rangle_Q,\qquad a^i_Q:=2^{2-m}\sum_{G\subset[m]}n^i_G(Q)+n^i_{[m]}(Q).\tag{5.4}$$
The coefficients $a^i_Q$ do not depend on $k$. This is the point of the argument.

**Step 4 (Carleson condition).** Let $Q_0\in D_i$ and $G\subset[m]$. If $R^*=Q\subset Q_0$, then $R\subset Q_0$ and $|Q|\le18^N|R|$. So by (E3)
$$\sum_{Q\in D_i,Q\subset Q_0}n^i_G(Q)|Q|\le18^N\sum_{j=1}^J\ \sum_{R\in S_j(g_G),R\subset Q_0}|R|\le18^NJ\eta^{-1}|Q_0| .$$
As $2^{2-m}\cdot2^m=4$, $\ \sum_{Q\in D_i,Q\subset Q_0}a^i_Q|Q|\le\Lambda|Q_0|$ with $\Lambda=5\cdot18^NJ/\eta$, for every $i$.

**Step 5 (conclusion).** Since $W_k\in\mathcal W$, (5.4) shows that *every* point $y$ of $W_k$ satisfies $\sum_{i=1}^JA_{a^i}|g|(y)>\lambda/(18^NC)$. The $W_k$ are disjoint. By Lemma B
$$\sum_{k=1}^m|W_k|\le\sum_{i=1}^J\Big|\Big\{A_{a^i}|g|>\frac{\lambda}{18^NCJ}\Big\}\Big|\le J\cdot9\Lambda\cdot\frac{18^NCJ}{\lambda}\,\|g\|_1=45\cdot18^{2N}J^3\,\frac C\eta\,\frac{\|g\|_1}\lambda .$$
With Step 1 this proves Proposition 2 with $C''=45\cdot9^N18^{2N}J^3C/\eta$. $\square$

---

## 6. One step of the recursion

**Lemma C (Auerbach basis for a seminorm).** Let $h$ be a seminorm on $\mathbb F^d$. There are $n\in\{0,\dots,d\}$ and a basis $\theta_1,\dots,\theta_d$ of $\mathbb F^d$ with $h(\theta_i)=1$ for $i\le n$, $h(\theta_i)=0$ for $i>n$, and
such that $|c_i|\le h(\theta)$ for $i\le n$ and every $\theta=\sum_{i=1}^dc_i\theta_i$. Consequently, if $v\in\mathbb F^d$, $A\ge0$ and $|\theta_i\cdot v|\le A\,h(\theta_i)$ for $i=1,\dots,d$, then $|\theta\cdot v|\le nA\,h(\theta)$ for all $\theta\in\mathbb F^d$.

*Proof.* Let $\mathcal N=\{h=0\}$, a subspace, $V$ a complement of $\mathcal N$, $n=\dim V$, and $\theta_{n+1},\dots,\theta_d$ a basis of $\mathcal N$. On $V$ $h$ is a norm. Let $\theta_1,\dots,\theta_n\in V$ maximize $|\det(\theta_1,\dots,\theta_n)|$ (determinant in a fixed basis of $V$)
over the compact set $(V\cap\{h\le1\})^n$. The maximum is positive, so $\theta_1,\dots,\theta_n$ is a basis of $V$, and $h(\theta_i)=1$ (otherwise enlarge $\theta_i$). If $\theta'=\sum_{i\le n}c_i\theta_i$, $h(\theta')\le1$, then replacing $\theta_i$ by $\theta'$
multiplies the determinant by $c_i$, so $|c_i|\le1$; by homogeneity $|c_i|\le h(\theta')$ for all $\theta'\in V$. For $\theta=\theta'+\nu$, $\nu\in\mathcal N$, $h(\theta)=h(\theta')$. For the last statement, $\theta_i\cdot v=0$ for $i>n$ and
$|\theta\cdot v|\le\sum_{i\le n}|c_i|A\le nA\,h(\theta)$. $\square$

**Lemma D0 (selection of the stopping cubes).** Let $P$ be a cube and $\mathcal E\subset P$ measurable with $|\mathcal E|\le2^{-N-2}|P|$. Let $\mathrm{ch}$ be the family of the maximal cubes among the $W\in\mathcal D(P)$ with $|W\cap\mathcal E|>2^{-N-1}|W|$. Then: (i) the cubes of $\mathrm{ch}$ are pairwise
disjoint, $P\notin\mathrm{ch}$, and $\sum_{W\in\mathrm{ch}}|W|\le\frac12|P|$; (ii) $|\mathcal E\setminus\bigcup_{W\in\mathrm{ch}}W|=0$; (iii) every $W\in\mathrm{ch}$ contains a point of $P\setminus\mathcal E$.

*Proof.* (i) Disjointness is clear from maximality; $P$ does not satisfy the inequality; $\sum|W|\le2^{N+1}\sum|W\cap\mathcal E|\le2^{N+1}|\mathcal E|\le\frac12|P|$. (ii) By Lebesgue's theorem for a.e. $x\in\mathcal E$ the ratio $|W\cap\mathcal E|/|W|$ tends to $1$ along the cubes
$W\in\mathcal D(P)$ that shrink to $x$; so $x$ lies in a cube with ratio $>2^{-N-1}$ and hence in a maximal one. (iii) Let $\widehat W\in\mathcal D(P)$ be the dyadic parent of $W$ (it exists since $W\ne P$). By maximality $|\widehat W\cap\mathcal E|\le2^{-N-1}|\widehat W|=\frac12|W|$. So $|W\cap\mathcal E|\le\frac12|W|<|W|$. $\square$

**Lemma D (one step).** Assume (H). There is $\kappa=\kappa(C,\eta,N,J,d)$ such that for every $f\in L^\infty_c(\mathbb R^N;\mathbb F^d)$ and every cube $P$ there is a family $\mathrm{ch}(P)\subset\mathcal D(P)\setminus\{P\}$ of pairwise disjoint cubes with
$\sum_{W\in\mathrm{ch}(P)}|W|\le\frac12|P|$ and
$$T(f\mathbf 1_{3P})(x)-\sum_{W\in\mathrm{ch}(P)}\mathbf 1_W(x)\,T(f\mathbf 1_{3W})(x)\ \in\ \kappa\,\langle\!\langle f\rangle\!\rangle_{3P}\qquad\text{for a.e. }x\in P.\tag{6.1}$$
One can take $\kappa=4\cdot6^N(C_1+C'')\,d^2$.

*Proof.* Let $h(\theta)=\langle|\theta\cdot f|\rangle_{3P}$, a seminorm on $\mathbb F^d$; take $n$ and $\theta_1,\dots,\theta_d$ from Lemma C, and put $K=2^{N+2}3^N(C_1+C'')d$ (if $C_1+C''=0$, then $T=0$ and there is nothing to prove). Let
$$\mathcal E=\bigcup_{i=1}^n\Big(\{x\in P:|T(\theta_i\cdot f\,\mathbf 1_{3P})(x)|>K\}\cup\{x\in P:M_{T,P}(\theta_i\cdot f)(x)>K\}\Big).$$
Since $\int_{3P}|\theta_i\cdot f|=3^N|P|\,h(\theta_i)=3^N|P|$ for $i\le n$, Corollary B′ and Proposition 2 give $|\mathcal E|\le n\,\dfrac{C_1+C''}K\,3^N|P|\le2^{-N-2}|P|$. Let $\mathrm{ch}(P)$ be the family of Lemma D0.

*On a stopping cube.* Let $W\in\mathrm{ch}(P)$, and let $x_W\in W\setminus\mathcal E$ be a point from Lemma D0 (iii). By the definition of $M_{T,P}$ as a supremum over all dyadic cubes that contain the point,
$$\operatorname*{ess\,sup}_{y\in W}|T(\theta_i\cdot f\,\mathbf 1_{3P\setminus3W})(y)|\le M_{T,P}(\theta_i\cdot f)(x_W)\le K=K\,h(\theta_i)\qquad(i\le n).$$
For $i>n$ we have $\langle|\theta_i\cdot f|\rangle_{3P}=0$, so $\theta_i\cdot f\,\mathbf 1_{3P\setminus3W}=0$ a.e. and $T(\theta_i\cdot f\,\mathbf 1_{3P\setminus3W})=0$ a.e. by (3.1). So for a.e. $y\in W$ the vector $v=T(f\mathbf 1_{3P\setminus3W})(y)$ satisfies $|\theta_i\cdot v|\le K\,h(\theta_i)$ for all $i\le d$. By Lemma C
$|\theta\cdot v|\le dK\,h(\theta)$ for all $\theta$, and by Lemma A (ii) $v\in dK\langle\!\langle f\rangle\!\rangle_{3P}$. Since $3W\subset3P$, $T(f\mathbf 1_{3P})-T(f\mathbf 1_{3W})=T(f\mathbf 1_{3P\setminus3W})$ a.e. This is (6.1) on $W$ (the cubes of $\mathrm{ch}(P)$ are disjoint).

*Off the stopping cubes.* By Lemma D0 (ii) a.e. $x\in P\setminus\bigcup\mathrm{ch}(P)$ is not in $\mathcal E$, so $|\theta_i\cdot T(f\mathbf 1_{3P})(x)|\le K=K\,h(\theta_i)$ for $i\le n$ and, by (3.1), $=0$ for $i>n$ (a.e.). As before $T(f\mathbf 1_{3P})(x)\in dK\langle\!\langle f\rangle\!\rangle_{3P}$.

Only countably many exceptional null sets occur. $\kappa=dK$. $\square$

*Remark (the parent).* The sketch asks how to pass from a stopping cube $W$ to its parent. Here the parent is used only to see that $W$ is not covered by $\mathcal E$ (Lemma D0 (iii)); this is Lerner's device, also used in the source paper (Nazarov–Petermichl–Treil–Volberg, §3.2.2). A second way,
which works without doubling, is to estimate the shell between $W$ and $\widehat W$ directly by the hypothesis; it is used in Section 11.

---

## 7. Proof of Theorem 1

**Lemma E (iteration in one cube).** Assume (H), let $\kappa$ be as in Lemma D, $f\in L^\infty_c(\mathbb R^N;\mathbb F^d)$ and $P_0$ a cube. There are a family $\mathcal F(P_0)\subset\mathcal D(P_0)$ and pairwise disjoint measurable sets $E_P\subset P$, $P\in\mathcal F(P_0)$, with $|E_P|\ge\frac12|P|$, such that for a.e.
$x\in P_0$ the set $\{P\in\mathcal F(P_0):P\ni x\}$ is finite and
$$T(f\mathbf 1_{3P_0})(x)\in\kappa\sum_{P\in\mathcal F(P_0),\,P\ni x}\langle\!\langle f\rangle\!\rangle_{3P}.\tag{7.1}$$

*Proof.* Let $\mathcal F_0=\{P_0\}$, $\mathcal F_{k+1}=\bigcup_{P\in\mathcal F_k}\mathrm{ch}(P)$, $\Omega_k=\bigcup_{P\in\mathcal F_k}P$, $\mathcal F(P_0)=\bigcup_k\mathcal F_k$. By induction the cubes of $\mathcal F_k$ are pairwise disjoint and $\Omega_{k+1}\subset\Omega_k$, $|\Omega_{k+1}|\le\frac12|\Omega_k|$. Every cube of $\mathcal F_{k+1}$ is a proper
subcube of a cube of $\mathcal F_k$; so no cube belongs to two different $\mathcal F_k$ (if $P\in\mathcal F_k\cap\mathcal F_l$, $k<l$, then $P\subsetneq P'$ for some $P'\in\mathcal F_k$, but cubes of $\mathcal F_k$ are disjoint or equal). For $P\in\mathcal F_k$ let $E_P=P\setminus\bigcup_{W\in\mathrm{ch}(P)}W$. Then $|E_P|\ge\frac12|P|$ and $E_P\subset\Omega_k\setminus\Omega_{k+1}$;
hence the sets $E_P$ are pairwise disjoint.
By induction on $k$, for a.e. $x\in P_0$,
$$T(f\mathbf 1_{3P_0})(x)-\sum_{P\in\mathcal F_k}\mathbf 1_P(x)T(f\mathbf 1_{3P})(x)\ \in\ \kappa\sum_{l<k}\ \sum_{P\in\mathcal F_l,P\ni x}\langle\!\langle f\rangle\!\rangle_{3P}.\tag{7.2}$$
For $k=0$ both sides are $\{0\}$. The step from $k$ to $k+1$: if $x\notin\Omega_k$ nothing changes; if $x\in P\in\mathcal F_k$, apply (6.1) to $P$ (the cubes of $\mathcal F_{k+1}$ that meet $P$ are those of $\mathrm{ch}(P)$). Finally $|\Omega_k|\le2^{-k}|P_0|\to0$ and the $\Omega_k$ decrease, so for a.e. $x$ there is $k$ with $x\notin\Omega_k$; for this $k$ the
sum on the left of (7.2) is $0$, and only cubes of $\mathcal F_0,\dots,\mathcal F_{k-1}$ contain $x$. $\square$

**Proof of Theorem 1.** *Start of the recursion and the region outside the support.* Let $f\in L^\infty_c(\mathbb R^N;\mathbb F^d)$ and let $Q_0$ be a cube with $f=0$ outside $Q_0$. For $k\ge0$ the set $3^{k+1}Q_0\setminus3^kQ_0$ is the disjoint union of the $3^N-1$ cubes $R=3^kQ_0+3^k\ell(Q_0)e$, $e\in\{-1,0,1\}^N\setminus\{0\}$, and
$Q_0\subset3^kQ_0\subset3R$ for each of them. Let $\mathcal R$ be the family that consists of $Q_0$ and of all these cubes, $k=0,1,2,\dots$. Then $\mathcal R$ is a partition of $\mathbb R^N$ into cubes and
$$f\mathbf 1_{3R}=f\qquad\text{for every }R\in\mathcal R.$$
Apply Lemma E to every $P_0=R\in\mathcal R$, and let $\mathcal F=\bigcup_{R\in\mathcal R}\mathcal F(R)$. Since the cubes $R$ are disjoint, the sets $E_P$, $P\in\mathcal F$, are pairwise disjoint, and for a.e. $x\in\mathbb R^N$
$$Tf(x)\in\kappa\sum_{P\in\mathcal F,\,P\ni x}\langle\!\langle f\rangle\!\rangle_{3P}\qquad\text{(a finite sum).}\tag{7.3}$$
So no separate estimate outside the support of $f$ is needed.

*Passage to the lattices.* For $P\in\mathcal F$ let $\iota(P)$, $P^*$ be as in (3.2), and $S'_j=\{P^*:P\in\mathcal F,\ \iota(P)=j\}\subset D_j$.
(a) *$S'_j$ is $\eta'$-sparse, $\eta'=\tfrac12\,18^{-N}$.* For $Q\in S'_j$ choose one $P_Q\in\mathcal F$ with $\iota(P_Q)=j$, $P_Q^*=Q$ and put $E'_Q=E_{P_Q}\subset P_Q\subset Q$. The map $Q\mapsto P_Q$ is injective, so the sets $E'_Q$ are pairwise disjoint, and $|E'_Q|\ge\frac12|P_Q|\ge\tfrac12\,18^{-N}|Q|$.
(b) *Multiplicity.* Fix $x$ and $Q\in S'_j$. The cubes $P\in\mathcal F$ with $x\in P$, $\iota(P)=j$, $P^*=Q$ belong to $\mathcal D(R)$ for the one $R\in\mathcal R$ that contains $x$; they are nested, their side lengths are different numbers of the form $2^{-s}\ell(R)$ in the interval $[\ell(Q)/18,\ell(Q)/3]$. As $\log_26<3$, there are at most $3$ of them.
(c) By Lemma A (iii) $\langle\!\langle f\rangle\!\rangle_{3P}\subset\frac{|P^*|}{|3P|}\langle\!\langle f\rangle\!\rangle_{P^*}\subset6^N\langle\!\langle f\rangle\!\rangle_{P^*}$. If $B$ is convex and $0\in B$, then the sum of at most $3$ copies of $B$ lies in $3B$. So (7.3) gives for a.e. $x$
$$Tf(x)\in3\cdot6^N\kappa\sum_{j=1}^J\ \sum_{Q\in S'_j,\,Q\ni x}\langle\!\langle f\rangle\!\rangle_Q=C'\sum_{j=1}^JL_{S'_j}f(x),\qquad C'=3\cdot6^N\kappa .$$
(The cubes $Q\in S_j'$ with $x\in Q$ that are not of the form $P^*$ with $x\in P$ only enlarge the right side because $0\in\langle\!\langle f\rangle\!\rangle_Q$.) With $\kappa$ from Lemma D, $C'=12\cdot36^N(C_1+C'')d^2$ depends only on $C,\eta,N,J,d$. $\square$

*Remark (what was used).* Sections 6 and 7 use the linearity of $T$ and (H) only through (3.1), Corollary B′ and Proposition 2, and (3.1) follows from Corollary B′. If $T$ is defined on $L^1_c$ (integrable functions with compact support) and (H) holds for all $g\in L^1_c$, the same proof gives Theorem 1 for $f\in L^1_c(\mathbb R^N;\mathbb F^d)$: boundedness of $g$ was never used.

---

## 8. Theorem 3: linear dependence on $d$

Only the one-step Lemma D is changed: instead of $d$ scalar functions $\theta_i\cdot f$ we use one $\mathbb F^n$-valued function in a good position. For $u\in L^\infty_c(\mathbb R^N;\mathbb F^n)$ define $M_{T,P}\,u$ as in Proposition 2 with the Euclidean norm of $\mathbb F^n$ in the place of the modulus.

**Lemma F (vector-valued weak type, constants independent of $n$).** Let Corollary B′ and Proposition 2 hold with constants $C_1$, $C''$. For $u\in L^\infty_c(\mathbb R^N;\mathbb F^n)$, $\lambda>0$ and every cube $P$
$$|\{|Tu|>\lambda\}|\le\tfrac{32}3\,\tfrac{C_1}\lambda\int|u|,\qquad|\{x\in P:M_{T,P}\,u(x)>\lambda\}|\le\tfrac{32}3\,\tfrac{C''}\lambda\int_{3P}|u| .$$

*Proof.* Let $\varepsilon=(\varepsilon_1,\dots,\varepsilon_n)$ be independent uniform random signs (a finite probability space). For $v\in\mathbb F^n$ let $Z=|\varepsilon\cdot v|^2$. Then $\mathbb EZ=|v|^2$ and $\mathbb EZ^2\le3|v|^4$: for real $v$ this is
$\mathbb E(\varepsilon\cdot v)^4=3|v|^4-2\sum v_i^4$; for complex $v=a+ib$, $\|Z\|_{L^2}\le\|(\varepsilon\cdot a)^2\|_{L^2}+\|(\varepsilon\cdot b)^2\|_{L^2}\le\sqrt3(|a|^2+|b|^2)$. By the Paley–Zygmund inequality, for $v\ne0$,
$$\mathbb P\big(|\varepsilon\cdot v|>\tfrac12|v|\big)=\mathbb P(Z>\tfrac14\mathbb EZ)\ge\tfrac9{16}\,\frac{(\mathbb EZ)^2}{\mathbb EZ^2}\ge\tfrac3{16}.\tag{8.1}$$
Also $\mathbb E|\varepsilon\cdot v|\le(\mathbb EZ)^{1/2}=|v|$.
*First inequality.* Let $A\subset\{|Tu|>\lambda\}$ have finite measure. For each $\varepsilon$ we have $\varepsilon\cdot Tu=T(\varepsilon\cdot u)$ a.e. By (8.1), Fubini and Corollary B′,
$\frac3{16}|A|\le\mathbb E|\{x\in A:|\varepsilon\cdot Tu(x)|>\frac\lambda2\}|\le\mathbb E\frac{2C_1}\lambda\int|\varepsilon\cdot u|\le\frac{2C_1}\lambda\int|u|$.
*Second inequality.* The set $\{x\in P:M_{T,P}\,u>\lambda\}$ is the disjoint union of the maximal cubes $W\in\mathcal D(P)$ for which $A_W=\{y\in W:|v_W(y)|>\lambda\}$, $v_W=T(u\mathbf 1_{3P\setminus3W})$, has positive measure. Fix such a $W$. By (8.1) $\mathbb E|\{y\in A_W:|\varepsilon\cdot v_W(y)|>\frac\lambda2\}|\ge\frac3{16}|A_W|$. The random variable
under the expectation is at most $|A_W|$, so it is positive with probability at least $\frac3{16}$. When it is positive, $\operatorname{ess\,sup}_W|T((\varepsilon\cdot u)\mathbf 1_{3P\setminus3W})|>\frac\lambda2$, so $W\subset\{x\in P:M_{T,P}(\varepsilon\cdot u)>\frac\lambda2\}$. Summing over the disjoint cubes $W$ and using Proposition 2 for the scalar functions $\varepsilon\cdot u$,
$$\tfrac3{16}\sum_W|W|\le\mathbb E\sum_W|W|\,\mathbf 1\big[W\subset\{M_{T,P}(\varepsilon\cdot u)>\tfrac\lambda2\}\big]\le\mathbb E\big|\{x\in P:M_{T,P}(\varepsilon\cdot u)>\tfrac\lambda2\}\big|\le\frac{2C''}\lambda\int_{3P}\mathbb E|\varepsilon\cdot u|\le\frac{2C''}\lambda\int_{3P}|u| .\qquad\square$$

**Lemma G (position; Lewis' lemma).** Let $(Y,\nu)$ be a probability space, $u_0\in L^1(Y;\mathbb F^n)$, and suppose that $\theta\cdot u_0$ is not a.e. zero for any $\theta\in\mathbb F^n\setminus\{0\}$. There is an invertible $n\times n$ matrix $A$ over $\mathbb F$ such that $u=Au_0$ satisfies
$$\int|u|\,d\nu=n\qquad\text{and}\qquad\int|\omega\cdot u|\,d\nu\ge|\omega|\quad\text{for all }\omega\in\mathbb F^n.$$

*Proof.* $\Phi(B)=\int|Bu_0|\,d\nu$ is a norm on the space of $n\times n$ matrices over $\mathbb F$ (if $\Phi(B)=0$, all rows of $B$ vanish by the hypothesis). Let $A$ maximize $|\det|$ on the compact set $\{\Phi\le n\}$. Then $\det A\ne0$, $\Phi(A)=n$, and by homogeneity $|\det A'|\le|\det A|\,(\Phi(A')/n)^n$ for every matrix $A'$. Let $B$ be a matrix and $t\downarrow0$. As $\Phi(A+tB)\le n+t\Phi(B)$,
$$1+t\operatorname{Re}\operatorname{tr}(BA^{-1})-O(t^2)\le|\det(I+tBA^{-1})|=\frac{|\det(A+tB)|}{|\det A|}\le\Big(1+\frac{t\Phi(B)}n\Big)^n=1+t\Phi(B)+O(t^2),$$
so $\operatorname{Re}\operatorname{tr}(BA^{-1})\le\Phi(B)$. For $\omega\ne0$ take $B=|\omega|^{-1}\,\overline\omega\,\omega^{\mathsf T}A$. Then $\operatorname{tr}(BA^{-1})=|\omega|^{-1}\omega^{\mathsf T}\overline\omega=|\omega|$ and $Bu_0=|\omega|^{-1}\overline\omega\,(\omega\cdot u)$, so $\Phi(B)=\int|\omega\cdot u|\,d\nu$. $\square$

**Lemma D′ (one step, linear in $d$).** Lemma D holds with $\kappa=43\cdot6^N(C_1+C'')\,d$.

*Proof.* Let $h$, $\mathcal N=\{h=0\}$, $V$, $n=\dim V$ be as in Lemma C. If $n=0$, then $f=0$ a.e. on $3P$, and we take $\mathrm{ch}(P)=\emptyset$. Let $n\ge1$, let $\zeta^0_1,\dots,\zeta^0_n$ be a basis of $V$ and $u_0=(\zeta_1^0\cdot f,\dots,\zeta^0_n\cdot f)$. On $3P$ with normalized Lebesgue measure $u_0$ satisfies the hypothesis of Lemma G. With $A$ from Lemma G put
$\zeta_i=\sum_kA_{ik}\zeta^0_k$ (again a basis of $V$) and $u=(\zeta_1\cdot f,\dots,\zeta_n\cdot f)=Au_0$. Then
$$\langle|u|\rangle_{3P}=n,\qquad\langle|\omega\cdot u|\rangle_{3P}\ge|\omega|\quad(\omega\in\mathbb F^n).\tag{8.2}$$
Let $K=\frac{32}{3}\,2^{N+2}3^N(C_1+C'')$ and $\mathcal E=\{x\in P:|T(u\mathbf 1_{3P})(x)|>Kn\}\cup\{x\in P:M_{T,P}\,u(x)>Kn\}$. By Lemma F and (8.2) $|\mathcal E|\le\frac{32}3\frac{C_1+C''}{Kn}\,3^N|P|\,n=2^{-N-2}|P|$. Define $\mathrm{ch}(P)$ by Lemma D0. As in the proof of Lemma D: for $W\in\mathrm{ch}(P)$ we have $|T(u\mathbf 1_{3P\setminus3W})|\le Kn$ a.e. on $W$ (compare with a point $x_W\in W\setminus\mathcal E$), and
$|T(u\mathbf 1_{3P})|\le Kn$ a.e. on $P\setminus\bigcup\mathrm{ch}(P)$. It remains to see that, for $B=3P\setminus3W$ or $B=3P$ and a.e. $y$ in the respective set,
$$|T(u\mathbf 1_B)(y)|\le Kn\ \Longrightarrow\ T(f\mathbf 1_B)(y)\in Kn\,\langle\!\langle f\rangle\!\rangle_{3P}.$$
Let $\theta\in\mathbb F^d$, $\theta=\sum_{i\le n}\omega_i\zeta_i+\nu$ with $\nu\in\mathcal N$. For a.e. $y$ (a null set that does not depend on $\theta$: apply (3.1) to a basis of $\mathcal N$) $\nu\cdot T(f\mathbf 1_B)(y)=0$, so by (8.2)
$$|\theta\cdot T(f\mathbf 1_B)(y)|=|\omega\cdot T(u\mathbf 1_B)(y)|\le Kn|\omega|\le Kn\,\langle|\omega\cdot u|\rangle_{3P}=Kn\,\langle|\theta\cdot f|\rangle_{3P} .$$
Now use Lemma A (ii). So $\kappa=Kd$ works, and $\frac{32}3\cdot4\le43$. $\square$

**Proof of Theorem 3.** Section 7 with $\kappa$ from Lemma D′: $C'=3\cdot6^N\kappa\le129\cdot36^N(C_1+C'')d$, and $C_1+C''\le54\cdot9^N18^{2N}J^3C/\eta$. $\square$

---

## 9. Theorem 4: for fixed sparseness the growth is at least linear in $d$

**The example.** Let $M,r\ge1$ be integers, $m_k=k(r+2)$ for $k=1,\dots,M$. For $t\in[0,1)$ let $\beta_s(t)\in\{0,1\}$, $s\ge1$, be the binary digits of $t$ (the expansion that does not end in ones) and
$$i_k(t)=\sum_{s=1}^r\beta_{m_k-r+s}(t)\,2^{r-s}\in\{0,\dots,2^r-1\}.$$
So $i_k(t)$ is the position of the dyadic interval of length $2^{-m_k}$ that contains $t$ inside its ancestor of length $2^{-(m_k-r)}$. Let
$$Z_{k,i}=\{t\in[0,1):i_k(t)=i,\ \beta_{m_k+1}(t)=0\}.$$
$Z_{k,i}$ consists of $2^{m_k-r}$ intervals of length $2^{-m_k-1}$, one in each dyadic interval of length $2^{-(m_k-r)}$ of $[0,1)$, always at the same relative position; $|Z_{k,i}|=2^{-r-1}$. Consider the $M2^r$ functions on $\mathbb R^N$
$$f_{k,i}(y)=2\cdot\mathbf 1_{[0,1)^N}(y)\,\mathbf 1_{Z_{k,i}}(y_1),\qquad1\le k\le M,\ 0\le i<2^r,$$
and, for $M2^r\le d$, let $f=(f_{k,i})_{k,i}$, regarded as an $\mathbb F^d$-valued function (the remaining coordinates are $0$).

For $k\in\{1,\dots,M\}$ let $\mathcal I_k=[2^{-m_k-2},2^{-m_k+r})$. Since $m_{k+1}-r=m_k+2$, these intervals are pairwise disjoint, and they lie in $(0,\frac14)$.

**Lemma H.** Let $x\in[0,1)^N$, $\beta_{m_k+1}(x_1)=\beta_{m_k+2}(x_1)=1$, $i=i_k(x_1)$, and let $R$ be a cube with $x\in R$.
(1) If $\ell(R)<2^{-m_k-2}$, then $\langle f_{k,i}\rangle_R=0$. (2) If $2^{-m_k+r}\le\ell(R)\le1$, then $\langle f_{k,i}\rangle_R\le3\cdot2^{-r}$. (3) If $\ell(R)>1$, then $\langle f_{k,i}\rangle_R\le2^{-r}|R|^{-1}$.

*Proof.* Let $I_R\ni x_1$ be the projection of $R$ to the first axis, an interval of length $\ell(R)$. (1) Let $I=[a,a+2^{-m_k})$ be the dyadic interval that contains $x_1$; $x_1$ is in its last quarter. So $I_R\subset(a+\tfrac12\,2^{-m_k},a+\tfrac54\,2^{-m_k})$. In $I$ the set $Z_{k,i}$ is the left half $[a,a+\tfrac12\,2^{-m_k})$. In the next dyadic interval of length $2^{-m_k}$ the value of
$i_k$ is $i+1$ modulo $2^r$ (or we are outside $[0,1)$), which is different from $i$ as $2^r\ge2$. So $I_R\cap Z_{k,i}=\emptyset$. (2) $I_R$ meets at most $\ell(R)2^{m_k-r}+2\le3\ell(R)2^{m_k-r}$ dyadic intervals of length $2^{-(m_k-r)}$, and each contributes at most $2^{-m_k-1}$ to $|I_R\cap Z_{k,i}|$. So
$\langle f_{k,i}\rangle_R\le2|I_R\cap Z_{k,i}|/\ell(R)\le3\cdot2^{-r}$. (3) $\int f_{k,i}=2|Z_{k,i}|=2^{-r}$. $\square$

**Lemma I (counting).** Let $S_1,\dots,S_J$ be $\eta'$-sparse families of cubes in $\mathbb R^N$, $\Lambda_0=3^NJ/\eta'$, and $M\ge16\Lambda_0$. For $x\in[0,1)^N$ let $\mathcal N(x)$ be the number of pairs $(j,R)$ with $x\in R\in S_j$, $\ell(R)\le1$. Choose $x$ uniformly in $[0,1)^N$ and, independently, $k$ uniformly in $\{1,\dots,M\}$. Then with probability at least $\frac18$ the following three
things hold: $\beta_{m_k+1}(x_1)=\beta_{m_k+2}(x_1)=1$; no cube $R\in\bigcup_jS_j$ with $x\in R$ has $\ell(R)\in\mathcal I_k$; $\mathcal N(x)\le16\Lambda_0$.
If they hold and $i=i_k(x_1)$, then $\displaystyle\sum_{j=1}^J\sum_{R\in S_j,R\ni x}\langle f_{k,i}\rangle_R\le50\cdot4^N\,\frac J{\eta'}\,2^{-r}$.

*Proof.* Cubes with $\ell(R)\le1$ that meet $[0,1)^N$ lie in $[-1,2)^N$, so $\int_{[0,1)^N}\mathcal N\le\sum_j\sum_R|R|\le\sum_j\eta'^{-1}\sum_R|E_R|\le\Lambda_0$. The first event has probability $\frac14$. As the $\mathcal I_k$ are disjoint subsets of $(0,1]$, for fixed $x$ the number of $k$ for which some $R\ni x$ from the families has $\ell(R)\in\mathcal I_k$ is at most $\mathcal N(x)$; so the second event
fails with probability at most $\Lambda_0/M\le\frac1{16}$. The third fails with probability at most $\frac1{16}$ (Markov). $\frac14-\frac1{16}-\frac1{16}=\frac18$.
Now let the three events hold. Cubes with $\ell(R)\le1$: by Lemma H and the second event each contributes at most $3\cdot2^{-r}$; together at most $48\Lambda_02^{-r}$. Cubes with $\ell(R)>1$: for $a=0,1,2,\dots$ the cubes $R\in S_j$ with $x\in R$, $2^a<\ell(R)\le2^{a+1}$ lie in a cube with centre $x$ and side $2^{a+2}$ and contain disjoint sets $E_R$ of measure $\ge\eta'2^{aN}$; so there are at most $4^N/\eta'$ of them, each contributes at most $2^{-r}2^{-aN}$, and
the sum over $a$ and $j$ is at most $2\cdot4^NJ\eta'^{-1}2^{-r}$. Altogether $\le(48\cdot3^N+2\cdot4^N)J\eta'^{-1}2^{-r}$. $\square$

**Proof of Theorem 4 (a).** Fix $N,J,\eta'$ and let $M=\lceil16\cdot3^NJ/\eta'\rceil$. Let $\mathbb E_mg=\sum_{Q\in D^{(m)}}\langle g\rangle_Q\mathbf 1_Q$, where $D^{(m)}$ are the standard dyadic cubes of side $2^{-m}$. For $r\ge1$ let $T_rg=\sum_{k=1}^M\mathbb E_{m_k}g$ with $m_k=k(r+2)$, and let
$$Tg=\sum_{r=1}^\infty\mathbf 1_{Q^{[r]}}\,T_r(g\mathbf 1_{Q^{[r]}}),\qquad Q^{[r]}=[0,1)^N+r\,e_1 .$$
Since $m_k\ge1$, $T_r$ maps functions supported in the unit cube $Q^{[r]}$ to functions supported in $Q^{[r]}$. Clearly $T$ is linear and positive and $|Tg|\le A_S|g|$, where $S$ is the union over $r$ of the $M$ generations $\{Q\in D^{(m_k)}:Q\subset Q^{[r]}\}$, $k\le M$. $S$ is $\frac1M$-sparse: divide every cube of the last generation $m_M$ in $Q^{[r]}$ into $M$ measurable
pieces of equal measure and give to $E_Q$, for $Q$ of the $k$-th generation, the $k$-th pieces of all the smallest cubes in $Q$. So (H) holds with $C=1$, $\eta=1/M$ (if the standard lattice is one of the $D_j$; otherwise carry out the construction in the generations of one of the $D_j$ below fixed disjoint cubes of $D_j$, which changes only the notation).

Let $d\ge d_0=2M$ and let $r\ge1$ be the largest integer with $M2^r\le d$; then $2^r>\frac d{2M}$. Let $f$ be the function above for this $r$, translated by $re_1$ to $Q^{[r]}$; for the notation we translate back and assume $Q^{[r]}=[0,1)^N$, $Tf=T_rf$. Suppose $Tf\in C'\sum_jL_{S_j}f$ a.e. with $\eta'$-sparse families $S_j$. The event of Lemma I has positive probability, so there are $k$ and $x$ with the three properties for which in addition the inclusion holds at $x$. Let
$i=i_k(x_1)$. All functions are nonnegative; if $Q\in D^{(m_k)}$ contains $x$, then $i_k=i$ on $Q$ and $\beta_{m_k+1}=0$ on half of $Q$, so
$$(Tf)_{k,i}(x)\ge\mathbb E_{m_k}f_{k,i}(x)=\langle f_{k,i}\rangle_Q=2\cdot\tfrac12=1 .$$
On the other side the coordinate $(k,i)$ of a vector of $\langle\!\langle f\rangle\!\rangle_R$ has modulus at most $\langle f_{k,i}\rangle_R$. By Lemma I $1\le C'\,50\cdot4^NJ\eta'^{-1}2^{-r}$, so
$$C'\ge\frac{\eta'2^r}{50\cdot4^NJ}\ge\frac{\eta'd}{100\cdot4^NJM}\ge\frac{\eta'^2}{1700\cdot12^N\,J^2}\,d,$$
because $M\le17\cdot3^NJ/\eta'$. $\square$

**Proof of Theorem 4 (b).** Let $N=1$, $M=\lceil16\cdot3J/\eta'\rceil$, $Hg(x)=\frac1\pi\,\mathrm{p.v.}\!\int\frac{g(y)}{x-y}dy$, $d\ge d_0=16M$, $r\ge4$ the largest integer with $M2^r\le d$, and $f=(f_{k,i})$ as above.
*Claim.* If $x\in[\frac1{32},\frac{31}{32}]$, $\beta_{m_k+1}(x)=\beta_{m_k+2}(x)=1$ and $i=i_k(x)$, then $|Hf_{k,i}(x)|\ge\frac13$.
Let $h=2^{-m_k-1}$, $\rho=2^{-(m_k-r)}=2^{r+1}h$ and $L=1/\rho$. Then $Z_{k,i}=\bigcup_{\tau=0}^{L-1}(z+\tau\rho+[0,h))$ with $z=2hi$, and $x=z+\tau_0\rho+s$ with $\tau_0=\lfloor x/\rho\rfloor$, $s\in[\frac32h,2h)$. So
$$Hf_{k,i}(x)=\frac2\pi\sum_{\tau=0}^{L-1}\int_0^h\frac{dy}{(\tau_0-\tau)\rho+s-y}.$$
The term $\tau=\tau_0$ equals $\frac2\pi\log\frac s{s-h}\ge\frac2\pi\log2>0.441$. For $q=\tau_0-\tau\ne0$ and $v=s-y\in(\frac h2,2h)$ we have $|v|\le2h\le\frac\rho2$, so $\big|\frac1{q\rho+v}-\frac1{q\rho}\big|\le\frac{2h}{|q|\rho\cdot|q|\rho/2}=\frac{4h}{q^2\rho^2}$, and these errors contribute at most $h\cdot\frac{4h}{\rho^2}\cdot\frac{\pi^2}3=\frac{\pi^2}{3}\,4^{-r}$ to the sum of the integrals.
The main terms contribute $\frac h\rho\big|\sum_{q=1}^{\tau_0}\frac1q-\sum_{q=1}^{L-1-\tau_0}\frac1q\big|\le2^{-r-1}\big(1+\log\frac1{\min(x,1-x)}\big)$: for integers $a>b\ge0$, $\sum_{q=b+1}^a\frac1q\le1+\log\frac{a+1}{b+1}$, here $a+1\le L$, and $\tau_0+1\ge x/\rho=xL$, $L-\tau_0\ge(1-x)L$. For $x\in[\frac1{32},\frac{31}{32}]$ and $r\ge4$ the terms with
$q\ne0$ are at most $\frac2\pi\big(\frac{1+\log32}{32}+\frac{\pi^2}{3\cdot256}\big)<0.098$. So $|Hf_{k,i}(x)|\ge0.441-0.098>\frac13$.
Now argue as in (a). Lemma I and $\mathbb P(x\notin[\frac1{32},\frac{31}{32}])=\frac1{16}<\frac18$ give $x$ and $k$ with all properties for which the inclusion $Hf(x)\in C'\sum_jL_{S_j}f(x)$ holds; so $\frac13\le C'\,200J\eta'^{-1}2^{-r}$, and $C'\ge c\,\eta'^2J^{-2}d$ as before. $\square$

*Remarks.* 1. $H$ satisfies (H) (pointwise sparse domination of Dini Calderón–Zygmund operators: Lerner, New York J. Math. 22 (2016), Theorem 3.1, for compactly supported $f\in L^1$; pass from the sparse family there to the lattices as in Section 7). So by Theorems 3 and 4, for the Hilbert transform and any fixed sparseness constant $\eta'\le\frac1{36}$ the best constant $C'$ in pointwise convex body domination grows exactly
linearly in $d$. 2. In Theorem 4 the constant deteriorates as $\eta'\to0$. If the sparseness constant is allowed to depend on $d$, only $C'\ge c\,\eta'^2d$ is proved here; nothing is claimed about $\inf_{\eta'}C'/\eta'$. For this normalization the lower bound $C'/\eta'\ge c\sqrt d$ was proved earlier in this project (`targets/convex-body-domination`).

---

## 10. Theorem 5: sparse forms

(H) implies (H′) with the same $C,\eta$ and the families $S_j(g)$: multiply $|Tg|\le C\sum_jA_{S_j}|g|$ by $|\psi|$ and integrate. ($Tg\in L^1_{loc}$ because $\int(A_{S_j}|g|)|\psi|=\sum_{Q\in S_j}|Q|\langle|g|\rangle_Q\langle|\psi|\rangle_Q\le4\eta^{-1}\|g\|_2\|\psi\|_2$ by (4.1) with $F=M^{D_j}g\,M^{D_j}\psi$.) By the same estimate, under (H′)
$$\|Tg\|_2\le\tfrac{4JC}\eta\|g\|_2\qquad(g\in L^\infty_c).\tag{10.1}$$

### 10.1 Weak type estimates from (H′); second proof of Proposition 2

Assume (H′), $C>0$. (3.1) is clear. Let $g\in L^\infty_c$, $\|g\|_1>0$, $\lambda>0$.

**Weak type of $T$.** Let $F\subset\{|Tg|>\lambda\}$ be bounded, $|F|>0$, $t=2J\|g\|_1/|F|$, $\Omega=\bigcup_j\{M^{D_j}g>t\}$. Then $|\Omega|\le J\|g\|_1/t=\frac12|F|$. Let $F'=F\setminus\Omega$, $\psi=\mathbf 1_{F'}\overline{Tg}/|Tg|$. In (H′) for $(g,\psi)$ only cubes $Q\not\subset\Omega$ contribute, and for these $\langle|g|\rangle_Q\le t$. By (4.2)
$$\tfrac12\lambda|F|\le\lambda|F'|\le\int(Tg)\psi\le CJ\eta^{-1}(8t\|g\|_1)^{1/2}|F|^{1/2}=4J^{3/2}\tfrac C\eta\|g\|_1 .$$
So Corollary B′ holds with $C_1=8J^{3/2}C/\eta$.

**Proposition 2 under (H′).** Let $P,\mathcal W,\mathcal W_0,W_1,\dots,W_m$ be as in Section 5 up to Step 1 ($g=0$ outside $3P$; $3W_k$ disjoint; $\operatorname{ess\,sup}_{W_k}|T(g\mathbf 1_{(3W_k)^c})|>\lambda$). Let $F_0=\bigcup_{k\le m}W_k$, $t=2J\|g\|_1/|F_0|$, $\Omega=\bigcup_j\{M^{D_j}g>t\}$, so $|\Omega|\le\frac12|F_0|$, and $\mathcal K=\{k\le m:W_k\not\subset\Omega\}$. Then
$\sum_{k\in\mathcal K}|W_k|\ge\frac12|F_0|$. For $k\in\mathcal K$ let $A_k=\{y\in W_k:|T(g\mathbf 1_{(3W_k)^c})(y)|>\lambda\}$ (positive measure) and
$$\psi_k=\frac{|W_k|}{|A_k|}\,\mathbf 1_{A_k}\,\frac{\overline{T(g\mathbf 1_{(3W_k)^c})}}{|T(g\mathbf 1_{(3W_k)^c})|}\in L^\infty_c,\qquad\int|\psi_k|=|W_k|,\qquad\int T(g\mathbf 1_{(3W_k)^c})\psi_k\ge\lambda|W_k| .$$
For $G\subset\mathcal K$ let $g_G=g\mathbf 1_{(\bigcup_{k\in G}3W_k)^c}$, $\psi_G=\sum_{k\in G}\psi_k$. By (5.1) for the index set $\mathcal K$, $\frac1{2^{|\mathcal K|}}\sum_{G\ni k}g_G=\frac14\big(g\mathbf 1_{(3W_k)^c}+g_{\mathcal K}\big)$, so
$$\sum_{k\in\mathcal K}\int T(g\mathbf 1_{(3W_k)^c})\psi_k=\frac4{2^{|\mathcal K|}}\sum_{G\subset\mathcal K}\int(Tg_G)\psi_G-\int(Tg_{\mathcal K})\psi_{\mathcal K}\le5\max_{G\subset\mathcal K}\Big|\int(Tg_G)\psi_G\Big| .\tag{10.2}$$
Fix $G$ and the families $S_j$ of (H′) for $(g_G,\psi_G)$. Let $R\in S_j$ with $\langle|g_G|\rangle_R\langle|\psi_G|\rangle_R\ne0$. Then $R\not\subset3W_k$ for every $k\in G$. For each $k\in G$ with $W_k\cap R\ne\emptyset$ (there is at least one) (E1) gives $\ell(R)>\ell(W_k)$ and $W_k\subset3R\subset R^*$. Hence $\int_R|\psi_G|\le\sum_{k\in G,W_k\cap R\ne\emptyset}|W_k|\le|R^*\cap F_0|$,
and, as $R^*$ contains such a $W_k\not\subset\Omega$, $\langle|g|\rangle_{R^*}\le t$. So
$$|R|\langle|g_G|\rangle_R\langle|\psi_G|\rangle_R\le\frac{|R^*|}{|R|}\,|R^*|\,\langle|g|\rangle_{R^*}\langle\mathbf 1_{F_0}\rangle_{R^*}\le18^N|R^*|\langle|g|\rangle_{R^*}\langle\mathbf 1_{F_0}\rangle_{R^*},\qquad\langle|g|\rangle_{R^*}\le t .$$
By Step 4 of Section 5 the counting numbers $n^i(Q)=\#\{(j,R):R\in S_j,\iota(R)=i,R^*=Q\}$ are $18^NJ\eta^{-1}$-Carleson in $D_i$. By (4.2)
$$\Big|\int(Tg_G)\psi_G\Big|\le18^NC\cdot J\cdot18^NJ\eta^{-1}(8t\|g\|_1)^{1/2}|F_0|^{1/2}=4\cdot18^{2N}J^{5/2}\tfrac C\eta\|g\|_1 .$$
With (10.2): $\frac12\lambda|F_0|\le\lambda\sum_{k\in\mathcal K}|W_k|\le20\cdot18^{2N}J^{5/2}\frac C\eta\|g\|_1$. With Step 1 of Section 5, Proposition 2 holds with $C''=40\cdot9^N18^{2N}J^{5/2}C/\eta$. $\square$

**Proof of Theorem 5 (a).** Sections 6, 7 and 8 use only linearity, (3.1), Corollary B′ and Proposition 2. $\square$

### 10.2 A position for a pair

**Lemma P.** Let $(Y,\nu)$, $(Y',\nu')$ be probability spaces, $u_0\in L^1(Y;\mathbb F^n)$, $w_0\in L^1(Y';\mathbb F^n)$, $n\ge1$, such that for $\theta\in\mathbb F^n\setminus\{0\}$ neither $\theta\cdot u_0$ nor $\theta\cdot w_0$ is a.e. zero, and
$$\beta=\sup\Big\{\Big|\int\varphi u_0\,d\nu\cdot\int\psi w_0\,d\nu'\Big|:|\varphi|\le1,|\psi|\le1\Big\}.$$
There is an invertible matrix $A$ with $\int|Au_0|\,d\nu\le(K_Gn\beta)^{1/2}$ and $\int|A^{-\mathsf T}w_0|\,d\nu'\le(K_Gn\beta)^{1/2}$, where $K_G$ is the Grothendieck constant of $\mathbb F$.

*Proof.* *Simple functions.* Let $u_0=\sum_ip_i\mathbf 1_{Y_i}$, $w_0=\sum_jq_j\mathbf 1_{Y'_j}$ with finite partitions into sets of positive measure, and $b_{ij}=\nu(Y_i)\nu'(Y'_j)\,p_i\cdot q_j$. Then $|\sum b_{ij}s_it_j|\le\beta\max|s_i|\max|t_j|$. By Grothendieck's theorem (Pisier, *Grothendieck's theorem, past and present*, Bull. Amer. Math. Soc. 49 (2012), Theorem 2.1, for finite sets) there are probability vectors $(\alpha_i)$, $(\alpha'_j)$ with
$|\sum b_{ij}s_it_j|\le K_G\beta(\sum\alpha_i|s_i|^2)^{1/2}(\sum\alpha'_j|t_j|^2)^{1/2}$. In particular $b_{ij}=0$ if $\alpha_i\alpha'_j=0$. Let $\tilde b_{ij}=b_{ij}(\alpha_i\alpha'_j)^{-1/2}$ ($0$ if $\alpha_i\alpha_j'=0$). This matrix has $\ell^2$ operator norm at most $K_G\beta$. The vectors $p_i$ span $\mathbb F^n$, and so do the $q_j$; hence $(b_{ij})$ has rank $n$, and $\tilde b$ has rank $n$ too (it is obtained from $b$ by
multiplying rows and columns by non-zero numbers and omitting zero rows and columns). Its singular value decomposition is $\tilde b_{ij}=\sum_{l=1}^ns_lx_{il}y_{jl}$ with $0<s_l\le K_G\beta$ and orthonormal columns $x_{\cdot l}$, and $y_{\cdot l}$. So $b_{ij}=X_i\cdot Y_j$ with $X_i=\big(\alpha_i^{1/2}s_l^{1/2}x_{il}\big)_l$, $Y_j=\big(\alpha_j'^{1/2}s_l^{1/2}y_{jl}\big)_l$ in $\mathbb F^n$. Also $b_{ij}=(\nu(Y_i)p_i)\cdot(\nu'(Y_j')q_j)$. Two factorizations of a matrix of rank $n$ through
$\mathbb F^n$ differ by an invertible matrix: there is $A$ with $X_i=\nu(Y_i)Ap_i$ and $Y_j=\nu'(Y'_j)A^{-\mathsf T}q_j$. Therefore
$$\int|Au_0|\,d\nu=\sum_i|X_i|=\sum_i\alpha_i^{1/2}\Big(\sum_ls_l|x_{il}|^2\Big)^{1/2}\le\Big(\sum_i\alpha_i\Big)^{1/2}\Big(\sum_ls_l\sum_i|x_{il}|^2\Big)^{1/2}\le(nK_G\beta)^{1/2},$$
and in the same way for $w_0$.
*General case.* There are finite partitions such that the conditional expectations $u_m$ of $u_0$ and $w_m$ of $w_0$ converge to $u_0,w_0$ in $L^1$. Their quantities $\beta_m$ are at most $\beta$ (move the conditional expectation to $\varphi$, $\psi$). $B\mapsto\int|Bu_0|\,d\nu$ and $B\mapsto\int|Bw_0|\,d\nu'$ are norms on the space of matrices, so for some $c>0$ and large $m$ we have $\int|Bu_m|\ge c\|B\|$, $\int|Bw_m|\ge c\|B\|$ for all $B$; in particular
$u_m,w_m$ satisfy the hypothesis. For the matrices $A_m$ of the first part $\|A_m\|$ and $\|A_m^{-\mathsf T}\|$ are bounded, so a subsequence converges to an invertible $A$, and the inequalities pass to the limit. $\square$

### 10.3 Proof of Theorem 5 (b)

Let $f,g\in L^\infty_c(\mathbb R^N;\mathbb F^d)$, and for a cube $P$ let $\beta_P=\sup\{|\langle\varphi f\rangle_{3P}\cdot\langle\psi g\rangle_P|:|\varphi|\le1,|\psi|\le1\}$. Let $K=\frac{32}{3}\,2^{N+2}3^N(C_1+C'')>0$.

**Lemma Q (one step for forms).** Assume (H) or (H′). For every cube $P$ there is a family $\mathrm{ch}(P)\subset\mathcal D(P)\setminus\{P\}$ of disjoint cubes with $\sum_{W\in\mathrm{ch}(P)}|W|\le\frac12|P|$ and
$$\Big|\int_PT(f\mathbf 1_{3P})\cdot g-\sum_{W\in\mathrm{ch}(P)}\int_WT(f\mathbf 1_{3W})\cdot g\Big|\le K\,K_G\,d\,\beta_P\,|P| .$$

*Proof.* Let $E_f\subset\mathbb F^d$ be the annihilator of $\{\theta:\theta\cdot f=0\text{ a.e. on }3P\}$ and $E_g$ the annihilator of $\{\theta:\theta\cdot g=0\text{ a.e. on }P\}$. Then $f\in E_f$ a.e. on $3P$, $g\in E_g$ a.e. on $P$, and by (3.1) $T(f\mathbf 1_B)\in E_f$ a.e. for every measurable $B\subset3P$. Let $n$ be the rank of the bilinear form $v\cdot w$ on $E_f\times E_g$. If $n=0$, then $T(f\mathbf 1_{3P})\cdot g=0$ a.e. on $P$, and $\mathrm{ch}(P)=\emptyset$ will do. Let
$n\ge1$ and choose $v_1,\dots,v_n\in E_f$, $w_1,\dots,w_n\in E_g$ with $v_i\cdot w_l=\delta_{il}$. Then
$$v\cdot w=\sum_{i=1}^n(w_i\cdot v)(v_i\cdot w)\qquad(v\in E_f,\ w\in E_g).\tag{10.3}$$
Indeed $E_f=\operatorname{span}(v_i)\oplus\{v\in E_f:w_i\cdot v=0\ \forall i\}$, similarly for $E_g$; in bases adapted to these decompositions the form has the matrix $I_n\oplus B_0$, and $B_0=0$ since the rank is $n$; so (10.3) holds. Let $u_0=(w_i\cdot f)_{i\le n}$ on $3P$ and $w_0=(v_i\cdot g)_{i\le n}$ on $P$ (normalized Lebesgue measures). If $(\sum c_iw_i)\cdot f=0$ a.e. on $3P$, then $\sum c_iw_i$ annihilates
$E_f$, so $c_l=(\sum c_iw_i)\cdot v_l=0$; similarly for $w_0$. By (10.3) the number $\beta$ of Lemma P for $u_0,w_0$ is $\beta_P$. Take $A$ from Lemma P and let $u=A(w_i\cdot f)_i$ (on $\mathbb R^N$), $w=A^{-\mathsf T}(v_i\cdot g)_i$. Then
$$\langle|u|\rangle_{3P}\,\langle|w|\rangle_P\le K_Gn\beta_P .$$
Let $\mathcal E=\{x\in P:|T(u\mathbf 1_{3P})|>K\langle|u|\rangle_{3P}\}\cup\{x\in P:M_{T,P}\,u>K\langle|u|\rangle_{3P}\}$. By Lemma F $|\mathcal E|\le2^{-N-2}|P|$. Let $\mathrm{ch}(P)$ be given by Lemma D0, and let $V=T(f\mathbf 1_{3P})-\sum_{W\in\mathrm{ch}(P)}\mathbf 1_WT(f\mathbf 1_{3W})$ on $P$ and $V_u$ the same expression with $u$ in the place of $f$. As in the proof of Lemma D′, $|V_u|\le K\langle|u|\rangle_{3P}$ a.e. on $P$. By
linearity $V_u=A(w_i\cdot V)_i$, and $V\in E_f$, $g\in E_g$ a.e. So (10.3) gives $V\cdot g=\sum_i(w_i\cdot V)(v_i\cdot g)=V_u\cdot w$ a.e. on $P$, and
$$\Big|\int_PV\cdot g\Big|\le K\langle|u|\rangle_{3P}\int_P|w|=K\langle|u|\rangle_{3P}\langle|w|\rangle_P|P|\le KK_Gn\beta_P|P| .$$
All functions are integrable on $P$ by (10.1), so the left side is the difference in the lemma. ($\sum_W\int_W|T(f\mathbf 1_{3W})\cdot g|<\infty$, see the next estimate.) $\square$

*Iteration.* For $W \in\mathcal D(P_0)$, by (10.1) for the coordinates, $\int_W|T(f\mathbf 1_{3W})\cdot g|\le\frac{4JC}\eta\|f\mathbf 1_{3W}\|_2\|g\mathbf 1_W\|_2\le c_0|W|$ with $c_0=\frac{4JC}\eta3^{N/2}\|f\|_\infty\|g\|_\infty$. Construct $\mathcal F_k$, $\Omega_k$, $\mathcal F(P_0)$, $E_P$ from $\mathrm{ch}$ as in Lemma E. After $k$ steps
$$\Big|\int_{P_0}T(f\mathbf 1_{3P_0})\cdot g\Big|\le KK_Gd\sum_{l<k}\sum_{P\in\mathcal F_l}\beta_P|P|+c_0|\Omega_k|,\qquad|\Omega_k|\le2^{-k}|P_0|\to0 .$$
Apply this to the cubes $P_0=R\in\mathcal R$ of the partition of Section 7 ($f\mathbf 1_{3R}=f$); only finitely many $R$ meet the support of $g$. With $\mathcal F=\bigcup_R\mathcal F(R)$ (we may omit the $R$ that do not meet $\operatorname{supp}g$),
$$\Big|\int Tf\cdot g\Big|\le KK_Gd\sum_{P\in\mathcal F}\beta_P|P| .$$
*Passage to the lattices.* As $3P\subset P^*$, $|P|\beta_P=\frac1{|3P|}\sup|\int_{3P}\varphi f\cdot\int_P\psi g|\le\frac{|P^*|^2}{|3P|}\|f,g\|_{P^*}\le6^N|P^*|\,\|f,g\|_{P^*}$ with $\|f,g\|_Q=\sup\{|v\cdot w|:v\in\langle\!\langle f\rangle\!\rangle_Q,w\in\langle\!\langle g\rangle\!\rangle_Q\}$. The families $S'_j$ of Section 7 are $\tfrac12\,18^{-N}$-sparse, and for given $(j,Q)$ the number of $P\in\mathcal F$ with $\iota(P)=j$, $P^*=Q$ is at most $2\cdot18^N$, because the sets
$E_P\subset Q$ are disjoint and $|E_P|\ge\frac12|P|\ge\tfrac12\,18^{-N}|Q|$. So Theorem 5 (b) holds with the constant $2\cdot108^NKK_G\,d$. $\square$

### 10.4 Proof of Corollary 7

(i)⇒(ii): beginning of Section 10. (ii)⇒(iii): Section 10.1. (iii)⇒(iv): Remark at the end of Section 7. (iv)⇒(i): $d=1$; then $\langle\!\langle f\rangle\!\rangle_Q=\{v\in\mathbb F:|v|\le\langle|f|\rangle_Q\}$. (ii)⇒(v): Theorem 5 (b). (v)⇒(ii): $d=1$. $\square$

*Remark.* The factor $d$ in Theorem 5 (b) cannot be replaced by $o(d)$, in the stronger normalization $C'/\eta'$: this is the lower bound $\gamma^{1,1}_d(H)\ge0.049\,d$ proved earlier in this project (`targets/convex-body-domination`, verified there; not used here).

---

## 11. Theorem 6: one lattice, arbitrary measure

Two elements of $D$ are nested or disjoint. If $W\in D_k$ and $R\in D$ strictly contains $W$, then $R\in D_l$ with $l<k$ and $R$ is the element of $D_l$ that contains $W$. So the cubes that strictly contain $W$ form an increasing (finite or infinite, possibly empty) sequence; its smallest element is the *parent* $\widehat W$. Between two cubes $W\subset P$ there are only finitely many cubes. We may assume $\Lambda\ge1$ (a
non-empty Carleson family has $\Lambda\ge1$; if all $S(g)$ are empty, then $T=0$) and $C>0$.

**Lemma J (chains).** If $S\subset D$ is $\Lambda$-Carleson and $Q_0\in D$, then $\displaystyle\sum_{R\in S,R\supset Q_0}\frac{\mu(Q_0)}{\mu(R)}\le2\Lambda$.

*Proof.* Let $R_1\subsetneq R_2\subsetneq\dots$ be the cubes of $S$ that contain $Q_0$, and $\Sigma_i=\sum_{l\le i}\mu(R_l)$. The Carleson condition for $R_i$ gives $\Sigma_i\le\Lambda\mu(R_i)=\Lambda(\Sigma_i-\Sigma_{i-1})$, so $\Sigma_{i-1}\le q\,\Sigma_i$, $q=1-\frac1\Lambda$. If $q=0$, there is only one cube $R_1$. Let $q>0$, $i_0=\lceil\Lambda\rceil$. For $i\le i_0$ we use $\mu(R_i)\ge\mu(Q_0)$. For $i>i_0$, $\mu(R_i)\ge\frac{\Sigma_i}\Lambda\ge\frac{q^{-(i-i_0)}\Sigma_{i_0}}\Lambda\ge q^{-(i-i_0)}\mu(Q_0)$,
because $\Sigma_{i_0}\ge i_0\mu(Q_0)\ge\Lambda\mu(Q_0)$. So the sum is at most $i_0+\sum_{s\ge1}q^s=i_0+\Lambda-1\le2\Lambda$. $\square$

**Lemma K (shells).** Let $Q_0\in D$, $u\in L^\infty_c(X;\mathbb F^n)$ with $u=0$ outside $Q_0$, and let $Z\subset Q_0$ be a measurable set such that every $R\in D$ that meets both $Z$ and $\{u\ne0\}$ contains $Q_0$. Then $|Tu|\le2C\Lambda\,\langle|u|\rangle_{Q_0}$ a.e. on $Z$.

*Proof.* Let first $n=1$. For a.e. $x\in Z$, $|Tu(x)|\le C\sum_{R\in S(u),R\ni x}\langle|u|\rangle_R$, only cubes $R\supset Q_0$ contribute, and $\langle|u|\rangle_R=\frac{\mu(Q_0)}{\mu(R)}\langle|u|\rangle_{Q_0}$. Use Lemma J. For general $n$ let $\varepsilon$ be random signs as in Lemma F. For a.e. $x\in Z$ and all $\varepsilon$, $|\varepsilon\cdot Tu(x)|\le2C\Lambda\langle|\varepsilon\cdot u|\rangle_{Q_0}$; taking the $L^2(\varepsilon)$ norm
and using Minkowski's inequality, $|Tu(x)|\le2C\Lambda\langle(\mathbb E|\varepsilon\cdot u|^2)^{1/2}\rangle_{Q_0}=2C\Lambda\langle|u|\rangle_{Q_0}$. $\square$

**Lemma L (weak type).** For $P\in D$ let $\mathcal D(P)=\{W\in D:W\subset P\}$ and $M_{T,P}\,u(x)=\sup_{x\in W\in\mathcal D(P)}\operatorname{ess\,sup}_W|T(u\mathbf 1_{P\setminus W})|$. Then for $u\in L^\infty_c(X;\mathbb F^n)$: $\mu(|Tu|>\lambda)\le\frac{96C\Lambda}\lambda\int|u|\,d\mu$ and $\mu(\{x\in P:M_{T,P}\,u>\lambda\})\le\frac{480C\Lambda}\lambda\int_P|u|\,d\mu$.

*Proof.* Let $n=1$. The first inequality holds with $9C\Lambda$ by Lemma B and its remark. For the second let $u=g$ vanish outside $P$ and let $W_1,\dots,W_m$ be finitely many of the maximal cubes $W\in\mathcal D(P)$ with $\operatorname{ess\,sup}_W|T(g\mathbf 1_{W^c})|>\lambda$ (they are disjoint, and every cube with this property lies in a maximal one, because there are only finitely many cubes between $W$ and $P$). Define $g_G=g\mathbf 1_{(\bigcup_{k\in G}W_k)^c}$; the identities
(5.1), (5.2) hold with $W_k$ instead of $3W_k$. If $k\in G$, $y\in W_k$, $y\in R\in S(g_G)$ and $\langle|g_G|\rangle_R\ne0$, then $R\not\subset W_k$, so $R\supset W_k$. Hence $\operatorname{ess\,sup}_{W_k}|T(g\mathbf 1_{W_k^c})|\le C\sum_{Q\in D,Q\supset W_k}a_Q\langle|g|\rangle_Q$ with $a_Q=2^{2-m}\#\{G\subset[m]:Q\in S(g_G)\}+\mathbf 1_{Q\in S(g_{[m]})}$, which is $5\Lambda$-Carleson.
By Lemma B $\sum_k\mu(W_k)\le\mu(A_a|g|>\lambda/C)\le45C\Lambda\|g\|_1/\lambda$; the number of cubes $W_k$ is arbitrary. For general $n$ repeat the proof of Lemma F (factor $\frac{32}3$). $\square$

**Lemma M (one step).** For $f\in L^\infty_c(X;\mathbb F^d)$ and $P\in D$ there is a family $\mathrm{ch}(P)\subset\mathcal D(P)\setminus\{P\}$ of disjoint cubes, $\sum_{W\in\mathrm{ch}(P)}\mu(W)\le\frac12\mu(P)$, with $T(f\mathbf 1_P)-\sum_{W\in\mathrm{ch}(P)}\mathbf 1_WT(f\mathbf 1_W)\in3480\,C\Lambda d\,\langle\!\langle f\rangle\!\rangle_P$ a.e. on $P$.

*Proof.* If $f=0$ a.e. on $P$, take $\mathrm{ch}(P)=\emptyset$. Otherwise let $u=(\zeta_1\cdot f,\dots,\zeta_n\cdot f)$ be in the position of Lemma G on $P$ with the measure $\mu/\mu(P)$: $\langle|u|\rangle_P=n$, $\langle|\omega\cdot u|\rangle_P\ge|\omega|$, as in the proof of Lemma D′. Let $K=3456\,C\Lambda$ and
$$\mathcal E=\{x\in P:|T(u\mathbf 1_P)|>Kn\}\cup\{x\in P:M_{T,P}\,u>Kn\}\cup\{x\in P:\sup_{x\in Q\in\mathcal D(P)}\langle|u|\rangle_Q>12n\}.$$
By Lemma L and the weak type of the martingale maximal function $\mu(\mathcal E)\le(\frac{576C\Lambda}K+\frac1{12})\mu(P)=\frac14\mu(P)$. Let $\mathrm{ch}(P)$ be the maximal $W\in\mathcal D(P)$ with $\mu(W\cap\mathcal E)>\frac12\mu(W)$. Then $P\notin\mathrm{ch}(P)$, $\sum\mu(W)\le2\mu(\mathcal E)\le\frac12\mu(P)$, and by the martingale convergence theorem a.e. point of $\mathcal E$ lies in $\bigcup\mathrm{ch}(P)$. So
$|T(u\mathbf 1_P)|\le Kn$ a.e. on $P\setminus\bigcup\mathrm{ch}(P)$. Let $W\in\mathrm{ch}(P)$. Its parent $\widehat W$ lies in $\mathcal D(P)$, and by maximality $\mu(\widehat W\cap\mathcal E)\le\frac12\mu(\widehat W)$; so $\widehat W$ contains a point outside $\mathcal E$. Therefore $|T(u\mathbf 1_{P\setminus\widehat W})|\le Kn$ a.e. on $\widehat W$, and $\langle|u|\rangle_{\widehat W}\le12n$. Lemma K with $Q_0=\widehat W$, $Z=W$ and the function
$u\mathbf 1_{\widehat W\setminus W}$ (a cube that meets $W$ and $\widehat W\setminus W$ strictly contains $W$, hence contains $\widehat W$) gives $|T(u\mathbf 1_{\widehat W\setminus W})|\le24C\Lambda n$ a.e. on $W$. Together $|T(u\mathbf 1_{P\setminus W})|\le(3456+24)C\Lambda n$ a.e. on $W$. Pass from $u$ to $f$ as in the proof of Lemma D′. $\square$

**Proof of Theorem 6.** *One cube.* Suppose $f=0$ outside $P_0\in D$. Iterating Lemma M as in Lemma E we get a family $\mathcal F(P_0)\subset\mathcal D(P_0)$ with disjoint sets $E_Q\subset Q$, $\mu(E_Q)\ge\frac12\mu(Q)$, hence $2$-Carleson, and $Tf\in3480\,C\Lambda d\sum_{Q\in\mathcal F(P_0)}\langle\!\langle f\rangle\!\rangle_Q\mathbf 1_Q$ a.e. on $P_0$. Let $P_0\subsetneq P_1\subsetneq\dots$ be all cubes that contain $P_0$ (finitely or infinitely many) and $X_0$ their union. If
$i\ge1$, then Lemma K with $Q_0=P_i$, $Z=P_i\setminus P_{i-1}$ (a cube that meets $P_0$ and $P_i\setminus P_{i-1}$ strictly contains $P_{i-1}$, hence contains $P_i$), applied to $u$ in the position of Lemma G on $P_i$, gives
$$Tf(x)\in2C\Lambda d\,\langle\!\langle f\rangle\!\rangle_{P_i}\qquad\text{for a.e. }x\in P_i\setminus P_{i-1}.\tag{11.1}$$
Outside $X_0$ we have $Tf=0$ a.e., since no cube meets both $P_0$ and $X\setminus X_0$. Now we select a Carleson subfamily of the chain. Let $i_0=0$ and $i_{j+1}=\min\{i>i_j:\mu(P_i)\ge2\mu(P_{i_j})\}$ as long as this exists; then put $R_j=P_{i_{j+1}-1}$. If $i_{j+1}$ does not exist, stop with this $j$ and let $R_j$ be the last cube of the chain if the chain is finite; if the chain is
infinite, its measures are bounded by $2\mu(P_{i_j})$, so each of the Carleson families $S(f_1),\dots,S(f_d)$ contains only finitely many $P_i$ (if it contains $s$ of them, then $s\,\mu(P_0)\le\Lambda\cdot2\mu(P_{i_j})$), so $Tf=0$ a.e. outside some $P_{i^*}$, $i^*\ge i_j$, and we let $R_j=P_{i^*}$. In all cases, if $i\ge1$, $i_j\le i$ and $P_i\subset R_j$, then $\mu(R_j)\le2\mu(P_{i_j})\le2\mu(P_i)$, so
$\langle\!\langle f\rangle\!\rangle_{P_i}\subset2\langle\!\langle f\rangle\!\rangle_{R_j}$, and (11.1) gives $Tf(x)\in4C\Lambda d\,\langle\!\langle f\rangle\!\rangle_{R_j}$ for a.e. $x\in P_i\setminus P_{i-1}$. Since $\mu(R_{j+2})\ge\mu(P_{i_{j+2}})\ge2\mu(P_{i_{j+1}})\ge2\mu(R_j)$, we have $\sum_{l\le j}\mu(R_l)\le4\mu(R_j)$, so $\{R_j\}$ is $4$-Carleson. The family
$S'=\mathcal F(P_0)\cup\{R_j\}$ is $6$-Carleson and has the required property.
*General $f$.* Say that two cubes are in the same quadrant if some cube contains both. Finitely many cubes in one quadrant lie in one cube. So $f=\sum_{q=1}^{q_0}f\mathbf 1_{P^q}$ a.e., with cubes $P^q$ in different quadrants $X_q$, which are disjoint sets. $T(f\mathbf 1_{P^q})=0$ a.e. outside $X_q$, so the first part applied to each $f\mathbf 1_{P^q}$ and the union of the families give the theorem. $\square$

*Remarks.* 1. For Lebesgue measure and dyadic lattices, $\Lambda$-Carleson families are $\Lambda^{-1}$-sparse and conversely (Lerner–Nazarov, *Intuitive dyadic calculus*, Lemma 6.3), so Theorem 6 may be stated with sparse families. 2. The case of $\mathbb R^N$ with Lebesgue measure and one dyadic lattice covers the dyadic operators (big Haar shifts, paraproducts) of the source paper as soon as the scalar bound is known.

---

## 12. What was repaired in the sketch

1. *Step 1 of the sketch* is correct with these precisions: the inclusion $W_k\subset3R$ needs the lattice cube $R^*\supset3R$ (side at most $18\,\ell(R)$), not the cube $\widetilde R\supset R$; several $R$ may have the same $R^*$, hence the counting numbers $n_G^i(Q)$; the families in the $J$ lattices are treated separately. No maximality of the cubes $W$ is needed, only a finite subfamily with disjoint triples.
2. *The stopping rule of the sketch* ("$M_{T,P}(\theta_i\cdot f)>Kh_P(\theta_i)$ on $W$") gives no information on the stopping cube itself. It is replaced by the density rule of Lemma D0: each stopping cube contains a point where $M_{T,P}\le K$, and this controls $T(f\mathbf 1_{3P\setminus3W})$ on all of $W$. The condition on $\langle\!\langle f\rangle\!\rangle_{3W}$ is not needed. The parent problem disappears.
3. *Points off the stopping cubes:* the argument with approximate continuity is not needed; the set $\{|T(\theta_i\cdot f\mathbf 1_{3P})|>K\}$ is put into the exceptional set.
4. *Start and exterior:* the partition $\mathcal R$ of $\mathbb R^N$ into cubes $R$ with $\operatorname{supp}f\subset3R$ replaces the chain of dilates.
5. *Kernel of the seminorm:* directions $\theta$ with $\theta\cdot f=0$ a.e. on $3P$ are harmless by (3.1). The union bound runs over the $n$ directions with $h(\theta_i)=1$ only.
6. *Measurability:* $\{M_{T,P}>\lambda\}$ is a countable union of dyadic cubes. All inclusions are tested on finitely many functionals, so only countably many null sets occur.

---

## 13. How the result bears on the question of the sheet, and what stays open

* The source says: "if a scalar operator can be dominated by a sparse operator, then its vector version (…) can be dominated by our convex body valued sparse operator. We were not able to prove the result in such generality". In the pointwise sense, in which the source defines domination, Theorem 1 proves exactly this for every linear operator, with $C'$ depending only on $C,\eta,N,J,d$ (the "abstract principle" of the
precise restatement). Theorem 5 covers the $(1,1)$ sparse form bound as hypothesis and as conclusion. Theorem 6 does the same for martingale operators, with the same lattice and without doubling.
* Optimal dependence on $d$ (second question of the restatement): pointwise it is linear for a fixed sparseness constant (Theorems 3 and 4); for $(1,1)$ forms the upper bound is linear (Theorem 5 (b)), and the matching lower bound is the earlier verified result of this project. In particular the logarithm in the earlier upper bound $\gamma_n^{1,1}(T)\le C_Tn\log(n+1)$ for Calderón–Zygmund operators is not needed.
* Not treated here: $(r,s)$ forms and $L^r$ averages with $(r,s)\ne(1,1)$; the pointwise constant in the normalization $\inf C'/\eta'$ when $\eta'$ may tend to $0$ (between $\sqrt d$ and $d$).

---

## 14. Literature

**Read for this report:** F. Nazarov, S. Petermichl, S. Treil, A. Volberg, *Convex body domination and weighted estimates with matrix weights*, Adv. Math. 318 (2017), 279–306, arXiv:1701.01907 (Sections 1–3; Lemma 3.2 is the reduction from a scalar induction step, Remark 3.3 atomic filtrations, §3.2.2 the density stopping rule); T. Hytönen, *Some remarks on convex body domination*, J. Math. Anal. Appl. 529 (2024), no. 2,
127565, arXiv:2301.00617 (Introduction, statements of Proposition 4.6 and Corollary 5.4); A. Lerner, *On pointwise estimates involving sparse operators*, New York J. Math. 22 (2016), 341–349, arXiv:1512.07247 (Theorem 3.1; Theorem 4.2: weak type of $T$ and of $M_T$ imply sparse domination); A. Lerner, S. Ombrosi, *Some remarks on the pointwise sparse domination*, J. Geom. Anal. 30 (2020), 1011–1027, arXiv:1901.00195
(Theorem 1.1); M. Lacey, *An elementary proof of the $A_2$ bound*, Israel J. Math. 217 (2017), 181–195, arXiv:1501.05818 (Theorem 2.4, martingale transforms); G. Pisier, *Grothendieck's theorem, past and present*, Bull. Amer. Math. Soc. 49 (2012), no. 2, 237–323, arXiv:1101.4195v3 (Theorem 2.1). **Not read** before this report was finished: A. Laukkarinen, E. Lorist, *Sparse domination implies convex body domination*, arXiv:2608.24802.

**Verdicts.** Theorem 1, the upper bounds of Theorem 3 and Theorem 5, and the sharpness of the linear dependence: KNOWN as claims of an unrefereed preprint (Laukkarinen–Lorist, version 2 of 10 December 2026, according to the sheet); the credit for the theorem is theirs if their proof is correct. The proofs here are independent of it. Proposition 2 (sparse domination implies weak type of the grand maximal truncation, a converse of Lerner's
theorem) and Corollary 7: not found in the papers read; no systematic search was made for this report, so no claim of novelty. Theorem 4 (b) for the Hilbert transform and Theorem 6 for arbitrary measures: not on the sheet; novelty to be checked against the preprint.

**Credit for the methods.** Stopping cubes with the grand maximal truncated operator: Lacey, Lerner, Lerner–Ombrosi. Convex bodies and the reduction to one induction step: Nazarov–Petermichl–Treil–Volberg. Lemma G: D. R. Lewis, *Ellipsoids defined by Banach ideal norms*, Mathematika 26 (1979), 18–29. Lemma F is the usual Marcinkiewicz–Zygmund argument with random signs. Lemma P is a consequence of Grothendieck's theorem. The new ingredient is the
decoupling in Sections 5 and 10.1: the hypothesis is applied to $g$ with a random union of triples removed, so that the sparse families do not depend on the cube $W_k$ that is examined.

---

## 15. What an auditor should attack hardest

1. Section 5, (5.1)–(5.4): the averages are over $G\ni k$ but the coefficients $a^i_Q$ must not depend on $k$; the number of functions is $2^m$ with $m$ arbitrary, and the Carleson constant must not depend on $m$. The use of (H) for each $g_G$ and the claim that (5.3) holds for all cubes $R$ with a non-zero average.
2. Lemma B with constants independent of the sequence $a$.
3. Lemma D: a single point $x_W\in W\setminus\mathcal E$ controls $T(f\mathbf 1_{3P\setminus3W})$ on all of $W$ (definition of $M_{T,P}$ by a supremum over all dyadic cubes that contain the point).
4. Section 7: the partition $\mathcal R$, the sparseness and the multiplicity after $P\mapsto P^*$.
5. Section 8: probability $\frac3{16}$ that the essential supremum over $W$ stays large; Lemma G in the complex case.
6. Section 9: Lemma H (1) and Lemma I; the claim about $H$.
7. Section 10: (10.2); Lemma P (rank and limit argument); (10.3).
8. Section 11: Lemma J, and the case of infinite chains with bounded measure.

---

## 16. Sanity checks (evidence only)

`code_A/sanity.py` checks with random data: the identities (5.1) and (10.2) (error $<10^{-14}$); the position of Lemma G, real and complex, computed by the fixed point iteration for Lewis weights (smallest value of $\int|\omega\cdot u|/|\omega|$ found: $1.004\ge1$); the claim about the Hilbert transform in Section 9 (smallest $|Hf_{k,i}(x)|$ found: $0.384\ge\frac13$); Lemma H (1), (2) for random intervals; Lemma P for random and for nearly extremal finite data, with $\beta$ computed by brute force over signs (largest value of
$\int|Au_0|\int|A^{-\mathsf T}w_0|/(n\beta)$ after minimizing over $A$: $1.04\le K_G<1.783$); Lemma J for random and extremal chains (largest ratio $0.991\le1$). No proof depends on them.

---

## 17. Proposed sheet text (LaTeX)

```latex
\begin{quote}
\textbf{Theorem.} Let $T$ be a linear operator from $L^\infty_c(\R^N;\mathbb F)$ to measurable functions such that for every $g$ there are
$\eta$-sparse families $\mathcal S_j\subset\mathcal D_j$ with $|Tg|\le C\sum_{j\le J}\mathcal A_{\mathcal S_j}|g|$ a.e. Then for every $d$ and every
$f\in L^\infty_c(\R^N;\mathbb F^d)$ there are $\eta'$-sparse families $\mathcal S'_j\subset\mathcal D_j$, $\eta'=\tfrac12\,18^{-N}$, with
\[(T\otimes\mathbf I_d)f(x)\in C'\sum_{j\le J}\mathbf L_{\mathcal S'_j}f(x)\ \text{ a.e.},\qquad C'=c(N)J^3\,\frac C\eta\,d .\]
It is enough to assume the scalar $(1,1)$ sparse form bound, and then the convex body $(1,1)$ sparse form bound holds as well, also with
constant $c(N)J^3\frac C\eta d$. For a fixed sparseness constant $\eta'$ the linear growth in $d$ of the pointwise constant is necessary, for a
finite sum of dyadic averaging operators and for the Hilbert transform.
\end{quote}
\emph{Proof in brief.} (1) The localized grand maximal truncation $M_{T,P}g(x)=\sup_{W\ni x}\operatorname{ess\,sup}_W|T(g\mathbf 1_{3P\setminus3W})|$ is of
weak type $(1,1)$: if $W_1,\dots,W_m$ are bad cubes with disjoint triples, apply the hypothesis to $g_G=g\mathbf 1_{(\bigcup_{k\in G}3W_k)^c}$ for all
$G\subset\{1,\dots,m\}$. The identity $g\mathbf 1_{(3W_k)^c}=2\,\mathrm{avg}_{G\ni k}\,g_G-g_{\{1,\dots,m\}}$ bounds $T(g\mathbf 1_{(3W_k)^c})$ on $W_k$ by a
Carleson sum over cubes containing $W_k$, whose coefficients do not depend on $k$. (2) Lerner's stopping time is run once for the vector function
$u=Af$, where $A$ puts $\langle\!\langle f\rangle\!\rangle_{3P}$ in Lewis' position ($\langle|u|\rangle_{3P}=n$, $\langle|\omega\cdot u|\rangle_{3P}\ge|\omega|$);
random signs give the vector-valued weak type bounds with constants independent of $d$. For forms, Grothendieck's inequality gives a position with
$\langle|Af|\rangle_{3P}\langle|A^{-\mathsf T}g|\rangle_P\le K_Gd\,\sup|\langle\varphi f\rangle_{3P}\cdot\langle\psi g\rangle_P|$. (3) For the lower bound put
$M\sim1/\eta'$ groups of $d/M$ coordinates at separated scales.
\emph{Credit.} The theorem with the linear dependence on $d$ is claimed in \cite{LL} (version 2, unrefereed); the proof above is independent of it.
\emph{What remains.} $(r,s)$ forms with $(r,s)\ne(1,1)$ rest on \cite{LL}; the pointwise constant when the sparseness constant may tend to $0$ with $d$.

\bibitem{Le} A.~K. Lerner, \emph{On pointwise estimates involving sparse operators}, New York J. Math.\ \textbf{22} (2016), 341--349; arXiv:1512.07247.
\bibitem{LO} A.~K. Lerner and S.~Ombrosi, \emph{Some remarks on the pointwise sparse domination}, J. Geom.\ Anal.\ \textbf{30} (2020), 1011--1027;
DOI 10.1007/s12220-019-00172-9; arXiv:1901.00195.
\bibitem{Lew} D.~R. Lewis, \emph{Ellipsoids defined by Banach ideal norms}, Mathematika \textbf{26} (1979), 18--29; DOI 10.1112/S0025579300009566.
\bibitem{Pi} G.~Pisier, \emph{Grothendieck's theorem, past and present}, Bull.\ Amer.\ Math.\ Soc.\ \textbf{49} (2012), no.~2, 237--323;
DOI 10.1090/S0273-0979-2011-01348-9; arXiv:1101.4195.
```

---

## Errata after the audit (21 December 2026, PT)

The text above is unchanged (its md5 was 409cace8c8327d8f1b4f070016acf7ed). The fixes F1–F5 of `audit_hostile_A.md` concern credit and wording, not the proofs.

* **E1 (F1, credit).** Withdrawn: the paragraph "Independence" at the top; in Section 14 the sentences "The proofs here are independent of it" and "The new ingredient is the decoupling in Sections 5 and 10.1 …"; in Section 17 the clause "the proof above is independent of it". Correct is:
  The decoupling (a random subfamily of the bad cubes is removed from the function) is the randomization lemma of Laukkarinen and Lorist (Lemma 2.4 of version 1, 25 August 2026; Lemma 3.4 of version 2), which was known in this project since 7 December 2026 (`targets/convex-body-domination/NOTE.md`, Section 3). Identity (10.2) is that lemma, and (5.2) is its pointwise reading.
  What is added is its use in pointwise form: the averaged multiplicities of the sparse families form one Carleson sequence that does not depend on the bad cube, and the weak type (1,1) of positive dyadic operators bounds the measure of the bad cubes. The credit for the theorem belongs to Laukkarinen and Lorist; the proof here is a second write-up.
* **E2 (F2, statement in Section 17).** The lattices $\mathcal D_1,\dots,\mathcal D_J$ are those of Section 1: every cube $Q$ lies in a cube of $\bigcup_j\mathcal D_j$ of side at most $6\ell(Q)$. A given finite collection of lattices can be enlarged to have this property (with $S_j=\emptyset$ for the new ones).
* **E3 (F3, sharpness).** In Section 17 read "for a locally finite sum of dyadic averaging operators" instead of "for a finite sum …". The construction of Theorem 4 (groups of coordinates at separated scales) is that of Remark 4.6 of Laukkarinen–Lorist, version 2, case $r<2$. Only the statement for the Hilbert transform, and that one positive operator serves all $d$, is additional.
* **E4 (F4, missing citations in Section 14).** That bounds for $T$ and for its grand maximal truncation imply convex body domination (Sections 6–7) is known: G. Claro, P. A. Muller, L. Nowak, A. Perini, I. P. Rivera-Ríos, Rend. Circ. Mat. Palermo (2) 75 (2026), no. 4, 107, Theorem 1 (pointwise); P. A. Muller, I. P. Rivera-Ríos, J. Math. Anal. Appl. 509 (2022), 125939, Theorem 11, and T. Hytönen, J. Math. Anal. Appl. 529 (2024), 127565, Example 5.11 (forms).
* **E5 (F5, "a converse of Lerner's theorem", Section 14).** Lerner's theorem uses the truncation operator over all cubes and all of $\mathbb R^N$. The corresponding form of Proposition 2, also for sublinear $T$, is proved in `blind_reconstruction_A.md` (Proposition 2′ with Remarks (a), (c)) and in `audit_hostile_A.md` (Proposition 2⁺).
* **Status of the claims.** Both checks (hostile audit and blind reconstruction): Proposition 2, Theorem 1. Hostile audit only: Theorems 3–6, Corollary 7. Section 17 is superseded by the sheet `problems/N032-*/problem.tex`.
