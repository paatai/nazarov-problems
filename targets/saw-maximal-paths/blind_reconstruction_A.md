# Blind reconstruction A — target `saw-maximal-paths` (level 1: statements only)

Role: blind reconstructor A, level 1 (only the hypotheses and the claimed statements A1–A5 were given).
Read: `targets/ROLES.md`; the source paper DKNPS (H. Duminil-Copin, H. Kesten, F. Nazarov, Y. Peres, V. Sidoravicius,
*On the number of maximal paths in directed last-passage percolation*, Ann. Probab. 48 (2020), arXiv:1801.05777),
TeX in `data/src/P121/`. Not read: any other file of this target folder, PROGRESS/STATE/REPORT, problems entries.
Scratch code: `targets/saw-maximal-paths/code_blindA/`. Numerics below are evidence only, never proof.

**Status: complete.** Verdicts at the end (section 7).

---

## 0. Conventions used throughout

* $d\ge 2$; $\omega=(\omega_x)$ i.i.d. with law $\nu$ supported on the finite set $\Theta\subset[0,1]$, $\min\Theta=0$,
  $\max\Theta=1$, $p_\theta=\nu(\{\theta\})>0$ for $\theta\in\Theta$ (i.e. $\Theta$ is the support), $|\Theta|\ge 2$.
  $p_1:=\nu(\{1\})\ge p_{\min}>0$, $c_\Theta:=1-\max(\Theta\setminus\{1\})\in(0,1]$.
* All events below depend only on $\omega|_{\Lambda_n}$, $\Lambda_n:=\{x:\|x\|_1\le n+1\}$ (every site of a path in
  $\mathrm{SAW}_n$ and every $y^*$ lies in $\Lambda_n$). So we work on the finite space $\Omega_n=\Theta^{\Lambda_n}$ with the
  product measure; every configuration has positive probability.
* Paths are sequences; $\pi$ also denotes its set of sites when no confusion is possible. Since $\pi$ is self-avoiding, a
  turn (a site) determines its index. For a turn $y=\pi_k$ write $y^*=\pi_{k-1}+\pi_{k+1}-\pi_k$. Note that at a turn the
  two steps $a=\pi_k-\pi_{k-1}$, $b=\pi_{k+1}-\pi_k$ are orthogonal unit vectors ($b\neq a$ by definition, $b\ne -a$ by
  self-avoidance), so $\pi_{k-1},\pi_k,\pi_{k+1},y^*$ are the corners of a unit square and
  $y^*-\pi_{k-1}=b$, $\pi_{k+1}-y^*=a$.
* $\mathrm{Free}(\pi)$: free turns; $\mathrm{Bif}_\omega(\pi)$: bifurcations of $\pi\in\Pi_{\max}(\omega)$.
* $H(x)=-x\log x-(1-x)\log(1-x)$ (natural logarithms). Standard fact: $\sum_{j\le xN}\binom Nj\le e^{NH(x)}$ for
  $0\le x\le 1/2$ (Chernoff), and $H$ is increasing on $[0,1/2]$, $H(x)\to0$ as $x\to0$.
* **Hoeffding's inequality** (Hoeffding 1963, Thm 2). If $X_1,\dots,X_N$ are independent, $X_i\in[a_i,b_i]$, $S=\sum X_i$,
  then for $t>0$: $P(S-ES\le -t)\le \exp(-2t^2/\sum_i(b_i-a_i)^2)$ and $P(S-ES\ge t)\le\exp(-2t^2/\sum_i(b_i-a_i)^2)$.
  Hypotheses: independence and almost-sure boundedness only. Used below with $[a_i,b_i]=[0,1]$.

---

## 1. Claim A1

### A1, first part: $P(M_n<\mu n)\le \exp(-\Delta^2 n/16)$ for $n\ge 8$.

$\Delta=E\max(\omega_0,\omega_0')-E\omega_0>0$: indeed $\max(\omega_0,\omega_0')-\omega_0\ge0$ and it is $>0$ on
$\{\omega_0'>\omega_0\}$, which has positive probability since $\nu$ is non-degenerate. Also $\mu\le E\max(\omega_0,\omega_0')\le1$.

**The staircase.** Let $\pi_{2a}=(a,a,0,\dots,0)$, $\pi_{2a+1}=(a+1,a,0,\dots,0)$ ($a\ge0$), truncated to $(\pi_0,\dots,\pi_n)$.
All sites lie in the plane of the first two coordinates and satisfy $x_1-x_2\in\{0,1\}$; they are distinct, so
$\pi\in\mathrm{SAW}_n$, and every $\pi_k$, $0<k<n$, is a turn (steps alternate $e_1,e_2$).
For the odd indices $k=2a+1$ ($1\le k\le n-1$): $\pi_{k-1}=(a,a)$, $\pi_{k+1}=(a+1,a+1)$, so $y_k^*=(a,a+1)$, which has
$x_1-x_2=-1$, hence $y_k^*\notin\pi$; and $a\mapsto (a,a+1)$ is injective. Let $K:=\{k\in[1,n-1]: k\text{ odd}\}$,
$|K|=\lfloor n/2\rfloor\ge (n-1)/2$.

For $T\subset K$ let $\pi^T$ be $\pi$ with $\pi_k$ replaced by $y_k^*$ for $k\in T$. Since the indices of $K$ are pairwise
at distance $\ge2$, the neighbours $\pi_{k\pm1}$ of a replaced site are not replaced, and $y_k^*$ is adjacent to both
($y_k^*-\pi_{k-1}=\pi_{k+1}-\pi_k$, $\pi_{k+1}-y_k^*=\pi_k-\pi_{k-1}$); the sites of $\pi^T$ are $\{\pi_j:j\notin T\}\cup\{y^*_k:k\in T\}$,
pairwise distinct ($y^*_k\notin\pi$, $y^*$'s distinct). So $\pi^T\in\mathrm{SAW}_n$. Choosing $T=\{k\in K:\omega_{y_k^*}>\omega_{\pi_k}\}$:
$$M_n\ \ge\ \Sigma:=\sum_{k\in K}\max(\omega_{\pi_k},\omega_{y_k^*})+\sum_{j\in[0,n]\setminus K}\omega_{\pi_j}.$$
The $n+1$ summands involve pairwise disjoint sets of sites, so they are independent, each in $[0,1]$, and
$E\Sigma=(n+1)E\omega_0+|K|\Delta$. Hence
$$E\Sigma-\mu n=E\omega_0+(|K|-\tfrac n8)\Delta\ \ge\ (\tfrac{n-1}2-\tfrac n8)\Delta=(\tfrac{3n}8-\tfrac12)\Delta\ \ge\ \tfrac{5n}{16}\Delta\quad(n\ge 8).$$
By Hoeffding with $N=n+1$, $t=\tfrac{5n}{16}\Delta$:
$$P(M_n<\mu n)\le P(\Sigma-E\Sigma\le -t)\le \exp\Big(-\frac{2\cdot 25 n^2\Delta^2}{256(n+1)}\Big)\le \exp\Big(-\frac{50}{256}\cdot\frac89\, n\Delta^2\Big)
=\exp(-0.1736\ldots\,\Delta^2 n)\le e^{-\Delta^2n/16},$$
using $n/(n+1)\ge 8/9$ for $n\ge8$. (Valid in every $d\ge2$; the constant $1/16$ is not sharp for this argument.) $\square$

### A1, second part: few turns.

For a fixed (deterministic) $\pi\in\mathrm{SAW}_n$, $W_\pi$ is a sum of $n+1$ i.i.d. $[0,1]$ variables with mean
$(n+1)E\omega_0$, and $\mu n-(n+1)E\omega_0=n\Delta/8-E\omega_0\ge n\Delta/8-1\ge n\Delta/16$ for $n\ge16/\Delta$. Hoeffding:
$$P(W_\pi\ge\mu n)\le \exp\big(-2(n\Delta/16)^2/(n+1)\big)\le e^{-c_1n},\qquad c_1:=\Delta^2/256\quad(\text{as }2n/(n+1)\ge1).$$
A path in $\mathrm{SAW}_n$ is determined by its first step ($2d$ choices), its set of turn indices $J\subset\{1,\dots,n-1\}$,
and the new direction at each turn ($\le 2d-2$ choices: not straight, not backwards). Hence for $\kappa\le1/2$
$$\#\{\pi\in\mathrm{SAW}_n:\ |\mathrm{turn}_\pi|<\kappa n\}\le 2d\sum_{j<\kappa n}\binom{n-1}{j}(2d-2)^j\le 2d\,(2d)^{\kappa n}e^{nH(\kappa)} .$$
Fix $\kappa\in(0,1/2]$ with $\kappa\log(2d)+H(\kappa)\le c_1/2$. Union bound:
$P(\exists\pi\in\mathrm{SAW}_n:|\mathrm{turn}_\pi|<\kappa n,\ W_\pi\ge\mu n)\le 2d\,e^{-c_1n/2}$. If some $\pi\in\Pi_{\max}$ has
$<\kappa n$ turns then either $M_n<\mu n$ or this event occurs, so for $n\ge\max(8,16/\Delta)$
$$P(\exists\pi\in\Pi_{\max}:|\mathrm{turn}_\pi|<\kappa n)\le e^{-\Delta^2n/16}+2d\,e^{-\Delta^2 n/512}\le (2d+1)e^{-\Delta^2n/512}.$$
With $\kappa_0:=\min(\kappa,\Delta^2/1024)$ and $n$ so large that $(2d+1)e^{-\Delta^2n/1024}\le1$, the left side with $\kappa_0$ in
place of $\kappa$ is $\le e^{-\Delta^2n/1024}\le e^{-\kappa_0n}$. $\square$

**A1: VALID** (first part even holds with $e^{-0.17\Delta^2 n}$).

---

## 2. Claim A2

**Lemma 2.1 (when a set of switches is legal).** Let $\pi\in\mathrm{SAW}_n$ and $T$ a set of free turns of $\pi$ whose indices
are pairwise non-consecutive and whose $y^*$ are pairwise distinct. Then $\pi^T$ (all $y\in T$ switched simultaneously)
lies in $\mathrm{SAW}_n$.

*Proof.* Sites of $\pi^T$: $\{\pi_j: \pi_j\notin T\}\cup\{y^*:y\in T\}$; the $\pi_j$ are distinct, the $y^*$ are distinct, and
$y^*\notin\pi$ (free), so all $n+1$ sites are distinct. Steps: if neither $j$ nor $j+1$ is switched the step is a step of $\pi$;
if $\pi_j=y\in T$ then $\pi_{j\pm1}$ are not switched and $y^*-\pi_{j-1}=\pi_{j+1}-\pi_j$, $\pi_{j+1}-y^*=\pi_j-\pi_{j-1}$ are unit
vectors. Turn indices lie in $(0,n)$, so $\pi^T_0=0$. $\square$

**Conflict graph.** On a set $B$ of free turns put an edge between $y=\pi_k$ and $y'=\pi_{k'}$ ($k\ne k'$) iff $|k-k'|=1$ or
$y^*=y'^*$.

**Lemma 2.2.** Every vertex has degree $\le 2d$.

*Proof.* At most 2 neighbours with $|k-k'|=1$. Fix $z=y^*$ for $y=\pi_k$; $z\notin\pi$. If $y'=\pi_{k'}$ is a turn with
$y'^*=z$ then $z-\pi_{k'-1}=\pi_{k'+1}-\pi_{k'}$ and $\pi_{k'+1}-z=\pi_{k'}-\pi_{k'-1}$, i.e. $\pi_{k'-1}$ and $\pi_{k'+1}$ are both
neighbours of $z$. Let $J=\{j:\pi_j\sim z\}$; $|J|\le 2d$ (distinct sites among the $2d$ neighbours of $z$). The map
$k'\mapsto k'-1$ is injective from $K_z:=\{k':y'^*=z\}$ into $J\setminus\{\max J\}$ (because $k'+1\in J$ too), so
$|K_z|\le 2d-1$ and at most $2d-2$ turns $y'\neq y$ share $y^*$. Total degree $\le 2+(2d-2)=2d$. $\square$

(Remark, not needed: two *consecutive* free turns can never be switched together. With steps $a,b,c$ at
$\pi_{k-1}\to\pi_k\to\pi_{k+1}\to\pi_{k+2}$: $y_{k+1}^*-y_k^*=a-b+c$; $c=-a$ would give $y_{k+1}^*=\pi_{k-1}\in\pi$ (not free);
otherwise $|a-b+c|^2\in\{3,5\}$, not a unit vector.)

**Proof of A2.** Greedy: repeatedly pick a remaining vertex of the conflict graph on $B$ and delete it together with its
$\le 2d$ neighbours. Each pick deletes $\le 2d+1$ vertices, so the set $B'$ of picked vertices is independent and
$|B'|\ge\lceil |B|/(2d+1)\rceil$. Independence means pairwise non-consecutive indices and distinct $y^*$, and these properties pass to
every $T\subset B'$, so Lemma 2.1 gives $\pi^T\in\mathrm{SAW}_n$ for all $T\subset B'$.

*Consequence.* Let $\pi\in\Pi_{\max}$ with $k$ bifurcations; apply the above to $B=\mathrm{Bif}(\pi)$. For $T\subset B'$,
$W_{\pi^T}=W_\pi-\sum_{y\in T}\omega_y+\sum_{y\in T}\omega_{y^*}=W_\pi=M_n$ (the removed sites are distinct, the added sites are
distinct and outside $\pi$), so $\pi^T\in\Pi_{\max}$. If $T\ne T'$, pick $y=\pi_j\in T\triangle T'$; then $\pi^T_j\ne\pi^{T'}_j$
($y^*\ne y$). Hence $|\Pi_{\max}|\ge 2^{|B'|}\ge 2^{\lceil k/(2d+1)\rceil}$. $\square$

**A2: VALID.**

---

## 3. Claim A3

### A3(a): multi-valued map principle (DKNPS Lemma 6).

Implicit hypotheses that the formula needs (also implicit in DKNPS): $\varepsilon>0$, and for every $\omega\in\mathcal E$ the set
$\mathcal S(\omega)$ is finite and **non-empty** (otherwise $\min|\mathcal S|=0$ and the right side is $x/0$; e.g. if all
$\mathcal S(\omega)=\emptyset$ and $\mathcal E'=\emptyset$ it is $0/0$ while $P(\mathcal E)$ may be positive). With
these, the statement is true:

*Proof.* Write $D=\{(\omega,F):\omega\in\mathcal E,\ F\in\mathcal S(\omega)\}$ (finite) and, for $\omega'\in\mathcal E'$,
$F\in\mathcal F$, $A(\omega',F):=\{\omega\in\mathcal E: F\in\mathcal S(\omega),\ T(\omega,F)=\omega'\}$. Then
$$P(\mathcal E)=\sum_{\omega\in\mathcal E}\sum_{F\in\mathcal S(\omega)}\frac{P(\omega)}{|\mathcal S(\omega)|}
\le\frac{1}{\min_{\mathcal E}|\mathcal S|}\sum_{(\omega,F)\in D}P(\omega)
=\frac{1}{\min_{\mathcal E}|\mathcal S|}\sum_{\omega'\in\mathcal E'}\ \sum_{F\in\mathcal T(\omega')}P\big(A(\omega',F)\big),$$
where the last equality partitions $D$ according to the value $\omega'=T(\omega,F)\in\mathcal E'$ and then according to $F$;
$A(\omega',F)\ne\emptyset$ iff $F\in\mathcal T(\omega')$. By hypothesis $P(A(\omega',F))\le P(\omega')/\varepsilon$, so
$$P(\mathcal E)\le\frac{1}{\varepsilon\min_{\mathcal E}|\mathcal S|}\sum_{\omega'\in\mathcal E'}|\mathcal T(\omega')|P(\omega')
\le\frac{\max_{\omega'\in\mathcal E'}|\mathcal T(\omega')|}{\varepsilon\min_{\mathcal E}|\mathcal S|}P(\mathcal E').\qquad\square$$

### A3(b): counting $\mathcal T(\omega')$ for SAW-local maps.

Implicit hypothesis: $K\ge1$ ("$K$ options"). (If $K<1$ were allowed, (L2) forces $S=\emptyset$ for all triples in the domain
— otherwise $\mathfrak M=\emptyset$ and $\pi\in\Pi_{\max}(\omega')$ could not be represented — and then $|\mathcal T(\omega')|$ can
be $\ge1>2^{(2d+3+\log_2K)\delta n}$ for small $K$; so $K\ge1$ is needed for the formula as written. Trivial.)

*Proof.* Fix $\omega'$ with $\mathcal T(\omega')\ne\emptyset$ (else nothing to prove).

*Step 1 (the path).* If $(\pi,S)\in\mathcal T(\omega')$ then by (L1) $\pi\in\Pi_{\max}(\omega')$. Fix one triple
$(\omega^0,\pi^0,S^0)$ with $\omega^0\in\mathcal E$, $(\pi^0,S^0)\in\mathcal S(\omega^0)$, $T(\omega^0,\pi^0,S^0)=\omega'$. By (L2),
$\Pi_{\max}(\omega')\subset\{\Psi(\tilde\sigma):\tilde\sigma\in\Pi_{\max}(\omega^0),\ \Psi\in\mathfrak M(\omega^0,\pi^0,S^0)\}$, so
$$|\Pi_{\max}(\omega')|\le |\Pi_{\max}(\omega^0)|\,K^{|S^0|}\le 2^{\delta n}K^{\delta n}\qquad(K\ge1,\ |S^0|\le\delta n).$$

*Step 2 (the set $S$, given $\pi$).* Fix $\pi$ and one $(\omega^1,S^1)$ with $\omega^1\in\mathcal E$, $(\pi,S^1)\in\mathcal S(\omega^1)$,
$T(\omega^1,\pi,S^1)=\omega'$. By (L1) (applied to this triple), $\mathrm{Bif}_{\omega'}(\pi)\subset S^1\cup\mathrm{Bif}_{\omega^1}(\pi)$.
Since $\pi\in\Pi_{\max}(\omega^1)$, A2 gives $2^{\lceil|\mathrm{Bif}_{\omega^1}(\pi)|/(2d+1)\rceil}\le|\Pi_{\max}(\omega^1)|\le 2^{\delta n}$, so
$|\mathrm{Bif}_{\omega^1}(\pi)|\le(2d+1)\delta n$ and $|\mathrm{Bif}_{\omega'}(\pi)|\le(2d+2)\delta n$. For any $(\pi,S)\in\mathcal T(\omega')$,
(L1) applied to *its own* preimage triple gives $S\subset\mathrm{Bif}_{\omega'}(\pi)$ — a set depending only on $(\omega',\pi)$.
Hence at most $2^{(2d+2)\delta n}$ choices of $S$.

Together: $|\mathcal T(\omega')|\le 2^{\delta n}K^{\delta n}\cdot 2^{(2d+2)\delta n}=2^{(2d+3+\log_2K)\delta n}$. $\square$

(Consistency check with DKNPS Lemma 7: the same count gives in general $2^{(1+\log_2K)\delta n}\cdot2^{(1+c)\delta n}$, where $c$ is
the constant of A2. In the directed case $c=2$ (every other bifurcation can be switched, all $y^*$ are distinct) and $K=2$,
giving their $2^{5\delta n}$; for SAW $c=2d+1$ gives the claimed exponent $2d+3+\log_2K$.)

**A3: VALID** (with the implicit non-degeneracy hypotheses $\mathcal S(\omega)\neq\emptyset$ finite, $\varepsilon>0$, $K\ge1$
made explicit; they hold in every intended application).

---

## 4. Claim A4: (Sat) $\Rightarrow$ the near-saturated regime

Assume (Sat) with constant $\delta_1\in(0,1]$, valid for $n\ge n_1$. Let $\delta\in(0,1)$ be fixed below and apply A3(a) with

* $\mathcal E:=\{M_n>(1-\delta)n\}\cap\{|\Pi_{\max}|\le2^{\delta n}\}$;
* $\mathcal E':=\mathcal A_n\cap\{|\Pi_{\max}|\le 2^{\delta_1n}\}$, so $P(\mathcal E')\le e^{-\delta_1n}$ for $n\ge n_1$;
* $\mathcal F:=\{(\pi,S):\pi\in\mathrm{SAW}_n,\ S\subset\pi\}$, $\mathcal S(\omega):=\{(\pi,S_\pi(\omega)):\pi\in\Pi_{\max}(\omega)\}$ with
  $S_\pi(\omega):=\{z\in\pi:\omega_z<1\}$; $|\mathcal S(\omega)|=|\Pi_{\max}(\omega)|\ge1$;
* $T(\omega,\pi,S)_z:=1$ for $z\in S$, $:=\omega_z$ otherwise.

(Here $S$ is not a set of turns, so A3(b) is not used; the count is done directly, as in DKNPS Lemma 9.)

**(i) Size of $S$.** For $\omega\in\mathcal E$ and $\pi\in\Pi_{\max}(\omega)$, every $z\in S=S_\pi(\omega)$ has $\omega_z\le1-c_\Theta$, so
$(1-\delta)n<W_\pi\le n+1-c_\Theta|S|$, i.e. $|S|<s_n:=(\delta n+1)/c_\Theta$.

**(ii) $T$ maps into $\mathcal E'$, and $\Pi_{\max}(\omega')\subset\Pi_{\max}(\omega)$.** Let $\omega'=T(\omega,\pi,S)$. All sites of $\pi$ have
$\omega'$-weight 1, so $M_n(\omega')=n+1$ and $\Pi_{\max}(\omega')=\{\sigma:\omega'\equiv1\text{ on }\sigma\}$. For such $\sigma$, since
$\omega'-\omega=\sum_{z\in S}(1-\omega_z)\mathbf 1_z\ge0$,
$$W_\sigma=W'_\sigma-\sum_{z\in\sigma\cap S}(1-\omega_z)\ \ge\ (n+1)-\sum_{z\in S}(1-\omega_z)=W'_\pi-(W'_\pi-W_\pi)=W_\pi=M_n(\omega).$$
So $\sigma\in\Pi_{\max}(\omega)$; hence $|\Pi_{\max}(\omega')|\le|\Pi_{\max}(\omega)|\le2^{\delta n}\le2^{\delta_1n}$ if $\delta\le\delta_1$. Thus $\omega'\in\mathcal E'$.

**(iii) The $\varepsilon$-condition.** For fixed $\omega'$ and $F=(\pi,S)$, the set $A(\omega',F)$ of A3(a) is contained in
$\{\omega:\omega|_{\Lambda_n\setminus S}=\omega'|_{\Lambda_n\setminus S}\}$ and is empty unless $\omega'\equiv1$ on $S$ and $|S|<s_n$. In the
non-empty case $P(\omega')=P(\omega|_{\Lambda_n\setminus S}=\omega'|_{\Lambda_n\setminus S})\,p_1^{|S|}\ge p_1^{s_n}P(A(\omega',F))$. So
$\varepsilon:=p_1^{s_n}$ works.

**(iv) $|\mathcal T(\omega')|$.** If $(\pi,S)\in\mathcal T(\omega')$ with preimage $\omega\in\mathcal E$, then $\pi\in\Pi_{\max}(\omega')$, and
by (ii) (applied to any one preimage) $|\Pi_{\max}(\omega')|\le2^{\delta n}$; $S$ is a subset of the $n+1$ sites of $\pi$ of size $<s_n$.
Hence $|\mathcal T(\omega')|\le 2^{\delta n}\sum_{j<s_n}\binom{n+1}{j}$.

**(v) Conclusion.** Let $n\ge\max(n_1,1/\delta)$ so that $s_n\le 2\delta n/c_\Theta$, and assume $\delta\le c_\Theta/4$ so that
$2\delta n/(c_\Theta(n+1))\le 2\delta/c_\Theta\le1/2$. Then $\sum_{j<s_n}\binom{n+1}j\le e^{(n+1)H(2\delta/c_\Theta)}$ and A3(a) gives
$$P(\mathcal E)\le 2^{\delta n}e^{(n+1)H(2\delta/c_\Theta)}\,p_1^{-2\delta n/c_\Theta}\,e^{-\delta_1n}
\le\exp\Big(-n\Big[\delta_1-\delta\log2-2H(2\delta/c_\Theta)-\tfrac{2\delta}{c_\Theta}\log\tfrac1{p_1}\Big]\Big).$$
Choose $\delta_2:=\delta\in(0,\min(\delta_1/2,c_\Theta/4)]$ so small that $\delta\log2+2H(2\delta/c_\Theta)+\frac{2\delta}{c_\Theta}\log\frac1{p_1}\le\delta_1/2$
(possible since the left side $\to0$ as $\delta\to0$). Then $P(\mathcal E)\le e^{-\delta_1n/2}\le e^{-\delta_2n}$ for all
$n\ge\max(n_1,1/\delta_2)$, which is the claim. $\square$

**A4: VALID** (for every $d\ge2$ and every $\nu$ as in the setting; $\delta_2$ depends on $\delta_1,c_\Theta,p_1$).

---

## 5. Claim A5 ($d=2$, $\varepsilon:=1-\nu(\{1\})\le 1/100$)

Call $x$ *open* if $\omega_x=1$ and *closed* otherwise; sites are independently closed with probability $\varepsilon$. We work in
infinite volume (the event $\{M_n\le n+1-m\}$ is local, so its probability is the same). Since $\omega\ge0$, the weight of any
path is at least its number of open sites.

### 5.1 First-passage reduction

For a finite nearest-neighbour walk $\gamma=(\gamma_0,\dots,\gamma_\ell)$ let $N(\gamma):=\sum_{i=0}^{\ell}\mathbf 1\{\gamma_i\text{ closed}\}$;
$T(x):=\min\{N(\gamma):\gamma\text{ walk from }0\text{ to }x\}$ (a minimiser exists; loop-erasure shows it may be taken
self-avoiding); $B_j:=\{x:T(x)\le j\}$. Basic facts: $T(y)\le T(x)+\mathbf 1\{y\text{ closed}\}$ for $x\sim y$; and if $\gamma$ is a
minimiser for $x$ then $T(\gamma_i)\le N(\gamma_0..\gamma_i)\le T(x)$, so $B_j$ is connected and contains $0$ when non-empty;
$B_j=\emptyset$ iff $j=0$ and $0$ is closed.

**Lemma 5.1.** If $B_{m-1}$ is infinite then $M_n\ge n+2-m$ for every $n\ge1$. Hence $\{M_n\le n+1-m\}\subset\{|B_{m-1}|<\infty\}$.

*Proof.* Let $L(x)$ be the minimal length of a minimising walk for $x$. For $x\ne0$ take a minimising walk $\gamma$ of length
$L(x)$ and set $p(x):=\gamma_{L(x)-1}\sim x$. Then $T(p(x))\le N(\gamma_0..\gamma_{L(x)-1})=T(x)-\mathbf 1\{x\text{ closed}\}\le T(p(x))$, so
equality holds, the truncated walk is minimising for $p(x)$, $L(p(x))\le L(x)-1$, and $L(p(x))<L(x)-1$ is impossible (appending
$x$ would give a shorter minimiser for $x$). So $L(p(x))=L(x)-1$ and $T(p(x))=T(x)-\mathbf 1\{x\text{ closed}\}\le T(x)$. Iterating $p$
from $x\in B_{m-1}$ reaches $0$ after $L(x)$ steps, staying in $B_{m-1}$. Thus $p$ makes $B_{m-1}$ a tree rooted at $0$ in which each
vertex has $\le4$ children (children are neighbours). If $B_{m-1}$ is infinite, König's lemma gives a ray $v_0=0,v_1,\dots$ with
$p(v_{i+1})=v_i$; then $L(v_i)=i$ (so the $v_i$ are distinct), $v_i\sim v_{i+1}$, and by induction $N(v_0..v_i)=T(v_i)\le m-1$. So
$(v_0,\dots,v_n)\in\mathrm{SAW}_n$ has at least $n+1-(m-1)$ open sites and $M_n\ge n+2-m$. $\square$

### 5.2 The outer boundary lemma

For finite non-empty connected $A\subset\mathbb Z^2$ let $U$ be the unbounded component of $\mathbb Z^2\setminus A$ (unique: if
$A\subset[-R,R]^2$ the connected set $\mathbb Z^2\setminus[-R,R]^2$ lies in one component, all others are inside $[-R,R]^2$) and
$\partial A:=\{y\in U: y\sim x\text{ for some }x\in A\}$. "$*$-adjacent" means $\ell^\infty$-distance 1.

**Lemma 5.2.** (i) $\partial A$ is $*$-connected. (ii) $|\partial A|\ge4$. (iii) If $0\in A$ then $\partial A$ contains sites $(k_+,0)$ and
$(-k_-,0)$ with $k_\pm\ge1$.

(i) is a known lemma (outer boundaries of connected sets are $*$-connected: Deuschel–Pisztora, PTRF 104 (1996), Lemma 2.1;
Timár, Proc. AMS 141 (2013), via the argument below). Self-contained proof, using only the standard fact **(C)**: every
finite edge set $Z\subset E(\mathbb Z^2)$ in which every vertex has even degree is a mod-2 sum of boundaries $\partial Q$ of unit
squares. (This is the case "face boundaries of a 2-connected plane graph generate its cycle space", cf. Diestel, *Graph Theory*,
§4.5, for a box $[-R,R]^2$. Direct proof for the grid: for $Q=[i,i+1]\times[j,j+1]$ let $f(Q)$ be the parity of the number of
vertical edges $\{(a,j),(a,j+1)\}\in Z$ with $a\ge i+1$. Every horizontal line $y=j+\frac12$ is crossed by an even number of edges of
$Z$ (it is a cut), so $f(Q)=0$ far to the left and only finitely many $Q$ have $f(Q)=1$. For a vertical edge $e=\{(a,j),(a,j+1)\}$
the two squares beside it have $f$-values summing to $\mathbf 1\{e\in Z\}$ mod 2 (their counts differ exactly by $e$), so
$Z':=Z+\sum_{f(Q)=1}\partial Q$ has no vertical edge; $Z'$ is still even, and an even set of horizontal edges is empty (the
leftmost vertex of a row meeting $Z'$ would have degree 1). So $Z=\sum_{f(Q)=1}\partial Q$.)

*Proof of (i).* Suppose $\partial A=D_1\sqcup D_2$, both non-empty, no point of $D_1$ $*$-adjacent to a point of $D_2$. Pick
$b_i\in D_i$, $a_i\in A$ with $a_i\sim b_i$, a path $P_A\subset A$ from $a_1$ to $a_2$, a path $P_U\subset U$ from $b_2$ to $b_1$, and the
closed walk $b_1a_1P_Aa_2b_2P_Ub_1$. Let $E_1$ be the set of edges between $A$ and $D_1$. The walk uses exactly one edge of $E_1$
($a_1b_1$; the edges of $P_A$, $P_U$ have both ends in $A$, resp. $U$, and $b_2\in D_2$), so its mod-2 edge set $Z$ has
$|Z\cap E_1|$ odd. By (C), $Z=\sum_{Q}\partial Q$, so some unit square $Q$ has $|\partial Q\cap E_1|$ odd. But if $\partial Q$ contains an
edge $ab$ with $a\in A$, $b\in D_1$, then every edge $a'b'$ of $\partial Q$ with $a'\in A$, $b'\in U$ has $b'\in\partial A$ and $b'$ equal or
$*$-adjacent to $b$ (corners of a unit square), hence $b'\in D_1$; so $\partial Q\cap E_1$ is the set of edges of $\partial Q$ joining $A$
to $U$, which (as neighbours of $U$-vertices lie in $A\cup U$) is the set of edges of the 4-cycle $\partial Q$ with exactly one end in
$U$ — an even number. Contradiction. $\square$

*(ii)* With $x_R,x_L,x_T,x_B\in A$ of maximal/minimal first and maximal/minimal second coordinate, the sites $x_R+e_1$,
$x_L-e_1$, $x_T+e_2$, $x_B-e_2$ are outside $A$, adjacent to $A$, and joined to infinity by straight rays avoiding $A$, so they
are in $\partial A$; they are pairwise distinct by comparing coordinates. *(iii)* Let $k_*=\max\{k\ge0:(k,0)\in A\}$; then
$(k_*+1,0)\in\partial A$ (the ray $\{(k,0):k>k_*\}$ avoids $A$); same on the negative axis. $\square$

### 5.3 Disjoint closed barriers and the bound

Let $\mathfrak B$ be the family of finite $G\subset\mathbb Z^2$ such that $G=\{0\}$, or $G$ is $*$-connected, $|G|\ge4$ and
$(k,0)\in G$ for some $1\le k\le|G|-2$.

**Lemma 5.3.** If $B_{m-1}$ is finite, there are pairwise disjoint $G_0,\dots,G_{m-1}\in\mathfrak B$ all of whose sites are closed.

*Proof.* For $0\le j\le m-1$ put $G_j:=\{0\}$ if $B_j=\emptyset$ (then $j=0$, $0$ closed, $T(0)=1$) and $G_j:=\partial B_j$ otherwise
($B_j\subset B_{m-1}$ finite, connected, $\ni0$). If $y\in\partial B_j$, $y\sim x\in B_j$: $T(y)\ge j+1$ (as $y\notin B_j$) and
$T(y)\le j+\mathbf 1\{y\text{ closed}\}$, so $y$ is closed and $T(y)=j+1$. Thus $G_j\subset\{\text{closed}\}\cap\{T=j+1\}$ and the $G_j$ are
pairwise disjoint. Membership in $\mathfrak B$: by Lemma 5.2, $G_j$ is $*$-connected, $|G_j|\ge4$, and contains $(k_+,0)$,
$(-k_-,0)$; a $*$-path inside $G_j$ between them has $\le|G_j|-1$ steps, each moving the first coordinate by $\le1$, so
$k_++k_-\le|G_j|-1$ and $1\le k_+\le|G_j|-2$. $\square$

By Lemmas 5.1, 5.3 and a union bound over ordered $m$-tuples of pairwise disjoint members of $\mathfrak B$ (for disjoint sets the
closedness events are independent):
$$P(M_n\le n+1-m)\le P(|B_{m-1}|<\infty)\le\sum_{\substack{(G_0,\dots,G_{m-1})\in\mathfrak B^m\\ \text{pairwise disjoint}}}\ \prod_j\varepsilon^{|G_j|}
\le q(\varepsilon)^m,\qquad q(\varepsilon):=\sum_{G\in\mathfrak B}\varepsilon^{|G|}.$$

**Lemma 5.4 (counting).** Let $a_L$ be the number of $*$-connected $G\ni0$ with $|G|=L$. Then $a_L\le\binom{8L}{L-1}\le e(8e)^{L-1}$,
and $\#\{G\in\mathfrak B:|G|=L\}\le(L-2)a_L$ for $L\ge4$.

*Proof.* Fix an order of the 8 $*$-neighbours of each site. Explore a $*$-connected $G\ni0$ breadth-first from $0$: when a site is
processed, write one bit per $*$-neighbour (in order), $1$ iff that neighbour is in $G$ and not yet discovered (it is then
discovered and queued). All $L$ sites get processed, giving a word of length $8L$ with exactly $L-1$ ones, from which $G$ is
recovered by replaying. So $a_L\le\binom{8L}{L-1}\le\frac{(8L)^{L-1}}{(L-1)!}\le\big(\frac{8eL}{L-1}\big)^{L-1}\le e(8e)^{L-1}$
(using $(L-1)!\ge((L-1)/e)^{L-1}$, $(1+\frac1{L-1})^{L-1}\le e$). A set in $\mathfrak B$ of size $L\ge4$ contains $(k,0)$ for one of
$L-2$ values of $k$, and by translation invariance there are $a_L$ $*$-connected sets of size $L$ containing a given site. $\square$

Hence, with $x:=8e\varepsilon<1$,
$$q(\varepsilon)\le\varepsilon+\sum_{L\ge4}(L-2)\,e(8e)^{L-1}\varepsilon^L=\varepsilon+e\varepsilon\,x^3\,\frac{2-x}{(1-x)^2}.$$
This is increasing in $\varepsilon$; at $\varepsilon=1/100$: $x=0.21746$, $x^3=0.010284$, $(2-x)/(1-x)^2=2.9109$, so
$q\le0.01+0.000814=0.010814<1/92$ (recomputed in `code_blindA/a5_constants.py`).

**A5(a).** For $\varepsilon\le1/100$ and all $n,m\ge1$: $P(M_n\le n+1-m)\le q(\varepsilon)^m\le 92^{-m}\le 40^{-(m-1)}$. $\square$
(So (a) holds with room; the true $q(1/100)$ is $\approx0.0100$, dominated by the barrier $\{0\}$, see section 6.)

### 5.4 A5(b)

*Q1 $\Rightarrow$ (Sat)* (any $d$, any $\nu$): $P(\mathcal A_n\cap\{|\Pi_{\max}|\le2^{\delta n}\})\le P(|\Pi_{\max}|\le2^{\delta n})\le e^{-\delta n}$, so
(Sat) holds with $\delta_1=\delta$.

*(Sat) $\Rightarrow$ Q1* ($d=2$, $\varepsilon\le1/100$): let $\delta_2$ be given by A4. With $m:=\lfloor\delta_2n\rfloor+1$ we have
$(1-\delta_2)n\le n-\lfloor\delta_2n\rfloor=n+1-m$, so by A5(a) $P(M_n\le(1-\delta_2)n)\le40^{-\lfloor\delta_2n\rfloor}\le40\cdot40^{-\delta_2n}$.
Therefore, for $\delta\le\delta_2$,
$$P(|\Pi_{\max}|\le2^{\delta n})\le P(M_n\le(1-\delta_2)n)+P\big(M_n>(1-\delta_2)n,\ |\Pi_{\max}|\le2^{\delta_2n}\big)\le40^{1-\delta_2n}+e^{-\delta_2n}
\le e^{-\delta_2n/2}$$
for all large $n$; Q1 holds with $\delta=\delta_2/2$. $\square$

**A5: VALID** ((a) holds with the stronger bound $92^{-m}$; (b) uses only A4 and (a)).

---

## 6. Numerics (evidence only; code in `code_blindA/`)

* `a5_constants.py`: A1 exponent coefficient $\frac{50}{256}\cdot\frac89=0.1736>\frac1{16}$. A5: proof bound $q(1/100)\le0.010814$
  ($1/q=92.5$); with the binomial sum instead of $e(8e)^{L-1}$: $0.010136$. Exact $*$-animal counts (Redelmeier enumeration)
  $1,4,20,110,638,3832,23592,147941$ fixed polyplets for $L=1..8$ (agrees with the known sequence), so
  $a_L=1,8,60,440,3190,22992,165144,1183528$ and $q(1/100)\approx0.0100099$ (tail $<1.1\cdot10^{-7}$): the barrier
  $\{0\}$ dominates. The proof bound needs $8e\varepsilon<1$; it gives $q<1/40$ up to $\varepsilon\approx0.0166$ (binomial
  form: up to $\varepsilon\approx0.0209$), so the hypothesis $\varepsilon\le1/100$ has room.
* `check_a2.py`: exhaustive over all $120{,}292$ SAWs with $n=11$, $d=2$ and all $81{,}390$ with $n=7$, $d=3$; random SAWs
  ($n=300$, $d=2,3$; $n=200$, $d=4$). Max conflict degree observed $3,4$ (exhaustive) and $3,5,6$ (random) $\le2d$; max $|K_z|$
  $=3=2d-1$ ($d=2$), $5=2d-1$ ($d=4$), so Lemma 2.2's bound on shared $y^*$ is attained; no two consecutive free turns were ever
  jointly switchable; greedy $B'$ always had $|B'|\ge|B|/(2d+1)$ and every tested subset switch was a SAW.
* `check_a5.py`: 3000 random finite percolation clusters (with holes): outer boundary always $*$-connected, $\ge4$ sites, with an
  axis site $(k,0)$, $1\le k\le|\partial A|-2$. Finite-volume form of Lemma 5.1 (if the box first-passage ball $B_{m-1}$ reaches
  $\ell^1$-distance $\ge n$ then $M_n\ge n+2-m$; exact $M_8$ by branch-and-bound) and the barrier facts of Lemma 5.3: no
  violation in 6000 configurations at $\varepsilon=0.35,0.45$. At $\varepsilon=0.45$, $P(M_8\le7)\approx0.077>1/40$: smallness of
  $\varepsilon$ is genuinely needed for (a) (as expected; this does not concern $\varepsilon\le1/100$).
* `check_a2_a4_random.py`: 150 random environments ($d=2$, $n=9$, $\Theta=\{0,\frac12,1\}$, all of $\mathrm{SAW}_9$ enumerated,
  exact rational weights): the A2 consequence $|\Pi_{\max}|\ge2^{\lceil k/5\rceil}$ held for every maximal path, and the A4 inclusion
  $\Pi_{\max}(\omega')\subset\Pi_{\max}(\omega)$ (with $M_n(\omega')=n+1$) held every time.

---

## 7. Verdicts

| Claim | Verdict | Remarks |
|---|---|---|
| A1 | VALID | First part holds with $e^{-0.1736\,\Delta^2n}$ ($n\ge8$, any $d\ge2$); $\kappa_0=\min(\kappa,\Delta^2/1024)$ with $\kappa\log(2d)+H(\kappa)\le\Delta^2/512$. |
| A2 | VALID | Conflict degree $\le2d$ (2 consecutive + $\le2d-2$ sharing $y^*$), greedy independent set. |
| A3 | VALID | (a) needs $\varepsilon>0$ and $\mathcal S(\omega)$ finite non-empty on $\mathcal E$ (implicit in the formula); (b) needs $K\ge1$. Exponent $2d+3+\log_2K$ reproduced exactly. |
| A4 | VALID | Any $d$, any $\nu$; $\delta_2\le\min(\delta_1/2,c_\Theta/4)$ with $\delta\log2+2H(2\delta/c_\Theta)+\frac{2\delta}{c_\Theta}\log\frac1{p_1}\le\delta_1/2$. |
| A5 | VALID | (a) holds in the stronger form $P(M_n\le n+1-m)\le q^m\le92^{-m}$ via a first-passage/Peierls argument (outer boundary $*$-connected); (b) = A4 + (a); the converse direction is trivial. |

No constant or hypothesis had to be weakened. The only additions are the implicit non-degeneracy conditions of A3
($\mathcal S(\omega)\ne\emptyset$, $\varepsilon>0$, $K\ge1$) and, in the setting, that $\Theta$ is the support of $\nu$ (all $p_\theta>0$).

Comparison with the project's written proofs was **not** done: by the blindness rules of this task no other file of the
target folder was opened. The comparison step of the protocol is left to the coordinator.
