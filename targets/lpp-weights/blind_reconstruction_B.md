# Blind reconstruction B — target `lpp-weights` (problem N211), second pass

**Level 1.** I received only the hypothesis (H) and the claimed conclusions H1–H3. As allowed, I read the published
first-pass paper `paper/lpp-weights/main.tex` (setting, Lemma `chernoff`, Question `q:lower`, Remark `rem:reduction`, Theorem A
and its proof, Corollary `cor:turns`, Sections 3–6). I did **not** read `constructor_B.md`, `audit_hostile_B.md`, `code_B/`,
`NOTE.md` or `AUDIT.md` (I did not open the last two at all, so no second-pass part of them was seen). Scratch code is in
`code_blind_B/`.

**Verdicts (details in Section 8).** H1: **VALID**. H2: **VALID**. H3: **VALID** (given H1 and H2).
All three were reconstructed from scratch with complete proofs (Sections 1–5). I could not compare them with the written
second-pass proof, because the blindness rules forbid reading it; that comparison is left to the coordinator (Section 7).

---

## 0. Setting, hypothesis, notation

$d\ge2$, $(\omega_z)_{z\in\mathbb Z^d}$ i.i.d. with law $\nu$, and **(H)**: $\nu$ is non-degenerate,
$\mathbb E e^{t_0\omega_0^+}<\infty$ for some $t_0>0$, and $\mathbb E\omega_0^-<\infty$. Atoms are not assumed in H1–H2.
Under (H), $\mathbb E|\omega_0|<\infty$. Put
$$\mu_0=\mathbb E\omega_0,\qquad M=\max(\omega,\omega')\ \ (\omega,\omega'\text{ independent copies}),\qquad
\Delta=\mathbb EM-\mu_0=\tfrac12\mathbb E|\omega-\omega'|>0,\qquad \varepsilon=\Delta/8 .$$
Paths, $\|x\|$, $C_\beta$, $\Pi^{(x)}_{\max}$, $\Pi^{(n)}_{\max}$, turns, and partners $y^*$ are as in the paper. A path from
$0$ to $x$ is $\pi=(\pi_0,\dots,\pi_n)$ with $n=\|x\|$ and $\|\pi_k\|=k$ (index = level). A path of length $n$ from $0$ is
$(\pi_0,\dots,\pi_{n-1})$. $H(s)=-s\ln s-(1-s)\ln(1-s)$.

**The walk of a path.** Fix a direction $i_0\in\{1,\dots,d\}$ and put $t(z)=z_{i_0}-\sum_{i\ne i_0}z_i=2z_{i_0}-\|z\|$ for
$z\in\mathbb Z^d$. Along a path, $t_k:=t(\pi_k)$ is a $\pm1$ walk: the step $k\to k+1$ is $+1$ if
$\pi_{k+1}-\pi_k=e_{i_0}$ ("A-step") and $-1$ otherwise ("B-step"). Two facts are used throughout:

* (W1) If two sites $z,z'$ have $(\|z\|,t(z))\neq(\|z'\|,t(z'))$, then $z\neq z'$.
* (W2) A *direction change* of the walk at time $k$ (an A-step followed by a B-step or vice versa) is a turn of $\pi$ at
  $\pi_k$, because the two steps of $\pi$ at $\pi_k$ are different vectors. So the number $T_w$ of direction changes of the
  walk is at most $|\mathrm{turn}_\pi|$. (Turns inside the B-directions, e.g. $e_2$ then $e_3$, are not direction changes.
  The argument only needs $T_w$ to be small.)

---

## 1. Three probabilistic lemmas (no lower exponential moment)

**Lemma 1 (upper Chernoff bound).** Assume $\mathbb Ee^{t_0\omega^+}<\infty$ and $\mathbb E|\omega|<\infty$. For every $\tau>0$
there is $c(\tau)>0$ such that for every $N\ge1$ and i.i.d. copies $\omega_1,\dots,\omega_N$,
$\mathbb P\bigl(\sum_{i=1}^N(\omega_i-\mu_0)\ge\tau N\bigr)\le e^{-c(\tau)N}$.

*Proof* (as in the last part of the paper's Lemma `chernoff`). For $0<\lambda\le t_0/2$:
$|e^{\lambda\omega}-1|/\lambda\le|\omega|$ if $\omega\le0$, and $(e^{\lambda\omega}-1)/\lambda\le\omega e^{\lambda\omega}\le
\omega e^{t_0\omega/2}\le(2/t_0)e^{t_0\omega}$ if $\omega>0$ (because $u\le e^u$). By dominated convergence,
$(\mathbb Ee^{\lambda\omega}-1)/\lambda\to\mu_0$ as $\lambda\downarrow0$. Fix $\lambda>0$ with
$\ln\mathbb Ee^{\lambda\omega}\le\mathbb Ee^{\lambda\omega}-1\le\lambda(\mu_0+\tau/2)$. Markov's inequality gives
$\mathbb P(\sum\omega_i\ge N(\mu_0+\tau))\le e^{-\lambda N(\mu_0+\tau)}(\mathbb Ee^{\lambda\omega})^N\le e^{-\lambda\tau N/2}$, for
every $N$. $\square$

Put $c_H:=c(\varepsilon)$ (with $\varepsilon=\Delta/8$).

**Lemma 2 (one zigzag beats a non-heavy portion with probability at least 1/2).** For integers $N\ge1$ and $r$ with
$(N-2)/2\le r\le N/2$, let
$$Y_{N,r}=\sum_{i=1}^{N-r}\omega_i+\sum_{j=1}^{r}\max(\omega'_j,\omega''_j),$$
all variables independent copies of $\omega$. There is an integer $L_1\ge8$, depending only on $\nu$, such that
$\mathbb P\bigl(Y_{N,r}\le N(\mu_0+\varepsilon)\bigr)\le\tfrac12$ for all $N\ge L_1$ and all such $r$.

*Proof.* $\mathbb EY_{N,r}=N\mu_0+r\Delta\ge N\mu_0+(N-2)\Delta/2$. For $N\ge8$,
$\mathbb EY_{N,r}-N(\mu_0+\varepsilon)\ge(N-2)\Delta/2-N\Delta/8=(3N/8-1)\Delta\ge N\Delta/4$. Hence
$$\mathbb P(Y_{N,r}\le N(\mu_0+\varepsilon))\le\mathbb P\Bigl(\sum_{i\le N-r}(\omega_i-\mu_0)\le-\tfrac{N\Delta}8\Bigr)
+\mathbb P\Bigl(\sum_{j\le r}(M_j-\mathbb EM)\le-\tfrac{N\Delta}8\Bigr).$$
Here $N-r\ge N/2$, $r\ge(N-2)/2\ge N/4$ (for $N\ge4$), and $N\ge\max(N-r,r)$. So the first term is at most
$\mathbb P(|S^\omega_j/j-\mu_0|\ge\Delta/8)$ with $j=N-r\ge N/2$, and the second is at most
$\mathbb P(|S^M_j/j-\mathbb EM|\ge\Delta/8)$ with $j=r\ge N/4$. Both $\omega$ and $M$ are integrable ($|M|\le|\omega'|+|\omega''|$).
By the weak law of large numbers there is $j_0$ such that both probabilities are at most $1/4$ for all $j\ge j_0$. Take
$L_1=\max(8,4j_0)$. $\square$

No exponential lower-tail bound is used. Under heavy lower tails, $\mathbb P(Y_{N,r}\le N(\mu_0+\varepsilon))$ does not decay
exponentially; it is only at most $1/2$. The exponential decay below comes from having $\asymp n$ independent zigzags.

**Fix $L_0$** as an integer with $L_0\ge L_1$ and $e^{-c_HL_0/2}\le c_H/2$. It depends only on $\nu$.

**Lemma 3 (heavy portions in a laminar family).** Let $(X_z)_{z\in\pi}$ be i.i.d. with law $\nu$, indexed by the sites of a
fixed path. Let $g\in\{4,8\}$. Let $\mathcal I$ be a finite family of sets of sites of $\pi$ such that:

* (a) $\mathcal I$ is *laminar*: any two members are nested or disjoint;
* (b) $|P|\ge L_0$ for every $P\in\mathcal I$ (note $L_0\ge8\ge g$);
* (c) for every $P\in\mathcal I$, if $C_1,\dots,C_r$ are its children (the maximal members of $\mathcal I$ strictly
  contained in $P$), then $\sum_i|C_i|\le|P|-g$.

Call $P$ *heavy* if $\sum_{z\in P}(X_z-\mu_0)>\varepsilon|P|$, and let $m=|\mathcal I|$. Then
$\mathbb P(\#\{P\in\mathcal I\text{ heavy}\}\ge m/2)\le e^{-c_Hgm/8}$.

*Proof.* By laminarity, the children of $P$ are pairwise disjoint. For $P\in\mathcal I$ let $\mathrm{sub}(P)=\{Q\in\mathcal I:Q\subset P\}$.
By induction from the leaves, $|\mathrm{sub}(P)|\le|P|/g$: a leaf has $1\le|P|/g$ by (b), and in general
$|\mathrm{sub}(P)|=1+\sum_i|\mathrm{sub}(C_i)|\le1+\sum_i|C_i|/g\le1+(|P|-g)/g$ by (c).

Let $\mathcal H$ be the set of heavy members and $\mathcal H_{\max}$ its maximal elements. $\mathcal H_{\max}$ is an antichain,
hence a family of pairwise disjoint sets. Every heavy member lies in $\mathrm{sub}(P)$ for some $P\in\mathcal H_{\max}$, so
$|\mathcal H|\le\sum_{P\in\mathcal H_{\max}}|P|/g$. If $|\mathcal H|\ge m/2$, there is therefore an antichain $\mathcal A$ of heavy
members with $\sum_{P\in\mathcal A}|P|\ge gm/2$.

For a fixed antichain $\mathcal A$, the events $\{P\text{ heavy}\}$, $P\in\mathcal A$, depend on disjoint sets of variables, so
they are independent. Lemma 1 gives each a probability at most $e^{-c_H|P|}$. If $\sum_{\mathcal A}|P|\ge gm/2$, then
$\prod_{P\in\mathcal A}e^{-c_H|P|}\le e^{-c_Hgm/4}\prod_{P\in\mathcal A}e^{-c_H|P|/2}$. Summing over all antichains,
$$\mathbb P(|\mathcal H|\ge m/2)\le e^{-c_Hgm/4}\sum_{\mathcal A\subset\mathcal I}\prod_{P\in\mathcal A}e^{-c_H|P|/2}
\le e^{-c_Hgm/4}\prod_{P\in\mathcal I}\bigl(1+e^{-c_H|P|/2}\bigr)\le e^{-c_Hgm/4}\exp\bigl(me^{-c_HL_0/2}\bigr).$$
Since $e^{-c_HL_0/2}\le c_H/2\le c_Hg/8$, this is at most $e^{-c_Hgm/8}$. $\square$

---

## 2. The comparison principle for one fixed path

Let $\pi$ be a fixed path and $\Gamma$ its class of competitors. $\Gamma$ is either all paths from $0$ to $x$ (for H1) or all
paths of length $n$ from $0$ (for H2). Write "$\pi$ optimal" for $\pi\in\Pi^{(x)}_{\max}$, resp. $\pi\in\Pi^{(n)}_{\max}$.

**Definition (detour system).** A *detour system* for $\pi$ with growth $g\in\{4,8\}$ is a finite index set $I$ and, for each
$v\in I$:

* a set $P_v\subset\pi$ of $N_v:=|P_v|\ge L_0$ consecutive sites of $\pi$ (the *portion*);
* a finite set $S_v\subset\mathbb Z^d\setminus\pi$ (the *detour sites*);
* a family $\Gamma_v\subset\Gamma$ of competitors, each of the form $\gamma=(\pi\setminus P_v)\cup\sigma$ with $\sigma\subset S_v$
  (so $\gamma\cap P_v=\emptyset$ and $\gamma\setminus\pi=\sigma\subset S_v$);

such that

* (D1) the sets $S_v$, $v\in I$, are pairwise disjoint;
* (D2) $W^*_v:=\max_{\gamma\in\Gamma_v}\sum_{z\in\gamma\setminus\pi}\omega_z$ is a function of $(\omega_z)_{z\in S_v}$ with the
  law of $Y_{N_v,r_v}$ (Lemma 2), for some $r_v$ with $(N_v-2)/2\le r_v\le N_v/2$;
* (D3) the family $\{P_v\}_{v\in I}$ satisfies (a)–(c) of Lemma 3 with this $g$.

**Lemma 4 (comparison principle).** If $\pi$ admits a detour system with $|I|=m$, then, with $c_*:=\min(\tfrac12\ln2,\tfrac12c_H)$,
$$\mathbb P(\pi\text{ optimal})\le2^{-m/2}+e^{-c_Hgm/8}\le2e^{-c_*m}.$$

*Proof.* If $\pi$ is optimal, then for every $v$ and every $\gamma\in\Gamma_v$,
$0\ge W_\gamma-W_\pi=\sum_{\gamma\setminus\pi}\omega-\sum_{P_v}\omega$. Hence $W^*_v\le W(P_v):=\sum_{z\in P_v}\omega_z$ for all
$v\in I$. By (D1), (D2) and $S_v\cap\pi=\emptyset$, the variables $W^*_v$, $v\in I$, are independent of each other and of
$(\omega_z)_{z\in\pi}$. Conditioning on $(\omega_z)_{z\in\pi}$ gives
$$\mathbb P(\pi\text{ optimal})\le\mathbb E\prod_{v\in I}f_v\bigl(W(P_v)\bigr),\qquad f_v(w):=\mathbb P(Y_{N_v,r_v}\le w).$$
Each $f_v$ is non-decreasing with $f_v\le1$, and by Lemma 2 ($N_v\ge L_0\ge L_1$), $f_v(w)\le\frac12$ whenever
$w\le N_v(\mu_0+\varepsilon)$, that is, whenever $P_v$ is not heavy. So the product is at most $2^{-(m-\#\text{heavy})}$, and
$$\mathbb E\prod_vf_v(W(P_v))\le2^{-m/2}+\mathbb P(\#\text{heavy}\ge m/2)\le2^{-m/2}+e^{-c_Hgm/8}$$
by Lemma 3 and (D3). For $g\ge4$ the last term is at most $e^{-c_Hm/2}$. $\square$

This is the relative comparison: only the **upper** tail of the weights on $\pi$ is used (Lemma 1, through heaviness). The
lower tail of the detours is used only through the weak law (Lemma 2). Exponential smallness comes from the number $m$ of
detours with disjoint supports. So it remains, for each fixed path with few turns (H1) or ending outside a cone (H2), to
build a detour system with $m\ge cn$, where $c$ does not depend on the number of turns.

---

## 3. Proof of H1 (Lemma (M))

Fix $x\in C_\beta$, $n=\|x\|$, and a path $\pi$ from $0$ to $x$. Choose $i_0$ with $x_{i_0}=\max_ix_i$, and let $t_k$ be the
walk of Section 0. Then $x_{i_0}\ge n/d$ and $n-x_{i_0}\ge\beta n$ (as $x_{i_0}\le(1-\beta)n$). Put $\beta'=\min(\beta,1/d)$.

### 3.1 Excursions of the walk

For $h\in4\mathbb Z$, a *complete excursion at height $h$* is a pair $(k_1,k_2)$ with $0\le k_1<k_2\le n$, $t_{k_1}=t_{k_2}=h$
and $t_k\ne h$ for $k_1<k<k_2$. Since the walk moves by $\pm1$, either $t_k>h$ for all $k\in(k_1,k_2)$ (*upper*
excursion) or $t_k<h$ for all of them (*lower* excursion). Its *portion* is $P=\{\pi_k:k_1<k<k_2\}$, with
$|P|=k_2-k_1-1$. It is *long* if $|P|\ge L_0$. Let $\mathcal I_{\rm up}$ and $\mathcal I_{\rm low}$ be the sets of long upper and
long lower complete excursions (at heights in $4\mathbb Z$).

**Nesting.** Let $v=(k_1,k_2)$ at height $h$ and $v'=(k'_1,k'_2)$ at height $h'$ be distinct upper complete excursions.

* If $h=h'$, the open intervals $(k_1,k_2)$ and $(k'_1,k'_2)$ are disjoint (they lie between consecutive visits of $h$).
* If $h<h'$: on the integer interval $[k'_1,k'_2]$ we have $t\ge h'>h$. Moreover $(k_1,k_2)$ is a maximal integer interval on
  which $t>h$, because $t=h$ at $k_1$ and at $k_2$. So either $[k'_1,k'_2]\subset(k_1,k_2)$ or
  $[k'_1,k'_2]\cap(k_1,k_2)=\emptyset$.

Hence the portions of $\mathcal I_{\rm up}$ form a laminar family, and nested members have heights differing by at least
$4$. The same holds for $\mathcal I_{\rm low}$.

### 3.2 Zigzag detours

Let $v=(k_1,k_2)$ be an upper complete excursion at height $h$. As $t_{k_2}=t_{k_1}$, $k_2-k_1=2s$, and $\pi$ makes $s$
A-steps and $s$ B-steps in $(k_1,k_2]$. Let $b_1,\dots,b_s$ be its B-steps in order. Define
$$z^0=\pi_{k_1},\qquad z^{2j-1}=z^{2j-2}+b_j,\qquad z^{2j}=z^{2j-1}+e_{i_0}\quad(1\le j\le s),$$
$$y_j=z^{2j-1}+b_{j+1}\quad(1\le j\le s-1).$$
Then $z^{2s}=\pi_{k_2}$ (same multiset of steps), $\|z^q\|=k_1+q$, $t(z^{2j-1})=h-1$, $t(z^{2j})=h$, $\|y_j\|=k_1+2j$ and
$t(y_j)=h-2$.

* For $1\le j\le s-1$, $z^{2j}$ is entered by $e_{i_0}$ and left by $b_{j+1}\ne e_{i_0}$, so it is a turn of the zigzag. Its
  partner is $z^{2j-1}+z^{2j+1}-z^{2j}=y_j$. Indeed $y_j-z^{2j-1}=b_{j+1}$ and $z^{2j+1}-y_j=e_{i_0}$ are unit steps.
* Let $S_v=\{z^1,\dots,z^{2s-1}\}\cup\{y_1,\dots,y_{s-1}\}$. These $3s-2$ sites are distinct by (W1).
* Let $\Gamma_v$ be the set of the $2^{s-1}$ paths $\pi_0,\dots,\pi_{k_1},z^1,\dots,z^{2s-1},\pi_{k_2},\dots,\pi_n$ in which
  $z^{2j}$ is replaced by $y_j$ for $j$ in an arbitrary subset of $\{1,\dots,s-1\}$. All are directed paths from $0$ to $x$.
* The choices at different $j$ are independent, because the neighbours $z^{2j\pm1}$ of a choice site are never replaced. So
  $$W^*_v=\sum_{j=1}^{s}\omega_{z^{2j-1}}+\sum_{j=1}^{s-1}\max(\omega_{z^{2j}},\omega_{y_j}),$$
  which has the law of $Y_{N,r}$ with $N=2s-1=|P_v|$ and $r=s-1=(N-1)/2$. This is (D2).
* $S_v\subset R_v:=\{z:k_1<\|z\|<k_2,\ t(z)\in\{h-2,h-1,h\}\}$, and $R_v\cap\pi=\emptyset$, since $t_k\ge h+1$ for
  $k_1<k<k_2$.

For a lower excursion, use the mirror construction: $z^{2j-1}=z^{2j-2}+e_{i_0}$, $z^{2j}=z^{2j-1}+b_j$, $y_j=z^{2j-1}+e_{i_0}$.
Then $t\in\{h+1,h\}$ on the zigzag, $t(y_j)=h+2$, and $R_v=\{k_1<\|z\|<k_2,\ t\in\{h,h+1,h+2\}\}$, which is disjoint from
$\pi$ because $t_k\le h-1$ there.

**(D1).** Take two distinct members of $\mathcal I_{\rm up}$. If their open level ranges are disjoint, $R_v\cap R_{v'}=\emptyset$.
Otherwise, by the nesting facts, they are nested with $|h-h'|\ge4$, so the $t$-ranges $\{h-2,h-1,h\}$ and
$\{h'-2,h'-1,h'\}$ are disjoint, and again $R_v\cap R_{v'}=\emptyset$ by (W1). The same holds for $\mathcal I_{\rm low}$.

**(D3) with $g=8$.** Laminarity and (b) hold by 3.1 and the definition of "long". For (c), let $v=(k_1,k_2)\in\mathcal I_{\rm up}$
at height $h$, and let $u=(j,j')\in\mathcal I_{\rm up}$ at height $h_u$ with $P_u\subsetneq P_v$.

* Then $h_u\ge h+4$. (If $h_u<h$ and they are nested, $v$'s interval lies inside $u$'s, not conversely. If $h_u=h$ they are
  disjoint.)
* If $h_u>h+4$, let $a<j$ be the last time before $j$ with $t_a=h+4$, and $b>j'$ the first time after $j'$ with $t_b=h+4$. Both
  exist inside $(k_1,k_2)$, because the walk passes from $h$ to $h_u$ and back. Then $(a,b)$ is an upper complete excursion
  at height $h+4$ with $P_u\subsetneq P_{(a,b)}\subsetneq P_v$. It is long since $|P_{(a,b)}|>|P_u|$, so $u$ is not a child of $v$.
* Hence the children of $v$ are long upper excursions at height $h+4$ inside $(k_1,k_2)$. They are pairwise disjoint.
* The walk needs at least $4$ steps to climb from $h$ to $h+4$, so the first child starts at a time $\ge k_1+4$. The sites
  $\pi_{k_1+1},\dots,\pi_{k_1+4}$ therefore lie in $P_v$ but in no child. Symmetrically, $\pi_{k_2-4},\dots,\pi_{k_2-1}$ lie in
  no child.
* So $\sum|C_i|\le|P_v|-8$ when $v$ has children. When it has none, this is (b) with $L_0\ge8$. The lower family is
  symmetric.

So **each of $\mathcal I_{\rm up}$, $\mathcal I_{\rm low}$, with the zigzags above, is a detour system for $\pi$ with growth
$g=8$.**

### 3.3 Counting long excursions

**Lemma 5.** Let $T_w$ be the number of direction changes of the walk. Then
$|\mathcal I_{\rm up}|+|\mathcal I_{\rm low}|\ge\beta'n/4-T_w(L_0/8+2)-2$.

*Proof.* For $h\in4\mathbb Z$ let $V_h=\{k\in\{0,\dots,n-1\}:t_k=h\}$.

(i) Let $V_h\ne\emptyset$, and let $v_1<\dots<v_q$ be the visits of $h$ in $\{0,\dots,n\}$, so $q\ge|V_h|$. The complete
excursions at height $h$ are exactly the $q-1$ pairs $(v_i,v_{i+1})$. So there are at least $|V_h|-1$ of them.

(ii) The steps $1,\dots,n$ split into $T_w+1$ maximal monotone stretches. Assign to a stretch of $\ell$ steps, from time
$k_s$ to $k_s+\ell$, the times $k_s,\dots,k_s+\ell-1$. These sets partition $\{0,\dots,n-1\}$. The values of $t$ at these
times are $\ell$ consecutive integers, of which at least $\lfloor\ell/4\rfloor\ge(\ell-3)/4$ lie in $4\mathbb Z$. Hence
$\sum_h|V_h|\ge(n-3(T_w+1))/4$.

(iii) Let $k^*$ and $k_*$ be times of the maximum and minimum of $t$. The range $t_{k^*}-t_{k_*}$ is at most the number of
A-steps between them if $k_*<k^*$, and at most the number of B-steps if $k^*<k_*$. So the range is at most
$\max(x_{i_0},n-x_{i_0})\le n-\min(n/d,\beta n)=(1-\beta')n$, and
$\#\{h\in4\mathbb Z:V_h\ne\emptyset\}\le(1-\beta')n/4+1$.

(iv) *Short* complete excursions ($|P|<L_0$). An upper one contains a peak of the walk in its interior: at the first time
$j$ where its maximum is attained, step $j-1\to j$ is $+1$ and step $j\to j+1$ is $-1$. A peak is a direction change. The upper
complete excursions containing a given peak $j$ are at distinct heights $h<t_j$, and a short one has
$2(t_j-h)\le k_2-k_1\le L_0$. So at most $L_0/8+1$ short upper excursions contain a given peak. Lower ones and valleys are
symmetric. Hence there are at most $T_w(L_0/8+1)$ short complete excursions.

Combining (i)–(iv), the number of long complete excursions is at least
$$\frac{n-3(T_w+1)}4-\Bigl(\frac{(1-\beta')n}4+1\Bigr)-T_w\Bigl(\frac{L_0}8+1\Bigr)\ \ge\ \frac{\beta'n}4-T_w\Bigl(\frac{L_0}8+2\Bigr)-2.\ \square$$

### 3.4 Per-path bound, union bound, conclusion

Given $\beta\in(0,1)$, set $\beta'=\min(\beta,1/d)$, and choose $\kappa\in(0,\frac12]$ with

1. $\kappa(L_0+16)\le\beta'$;
2. $\kappa\ln(d-1)+H(\kappa)\le c_*\beta'/64$;
3. $\kappa\le c_*\beta'/64$.

This is possible since $H(\kappa)\to0$ as $\kappa\downarrow0$. The constants $c_*$ and $L_0$ depend only on $\nu$, so $\kappa$
depends only on $\beta,d,\nu$.

Let $\pi$ go from $0$ to $x\in C_\beta$ with $|\mathrm{turn}_\pi|<\kappa n$. By (W2), $T_w<\kappa n$, so by 1.,
$T_w(L_0/8+2)<\kappa n(L_0+16)/8\le\beta'n/8$. Lemma 5 gives $|\mathcal I_{\rm up}|+|\mathcal I_{\rm low}|\ge\beta'n/8-2$, and the
larger of the two families has $m\ge\beta'n/16-1$ members. By 3.2 it is a detour system with $g=8$, and Lemma 4 gives
$$\mathbb P(\pi\in\Pi^{(x)}_{\max})\le2e^{-c_*m}\le2e^{c_*}e^{-c_*\beta'n/16}.$$
**The rate $c_*\beta'/16$ depends on $\beta,d,\nu$ only, not on $\kappa$.** This is exactly what the union bound needs.

A path from $0$ to $x$ with $j$ turns is determined by its first step, the set of its turn indices, and the new direction at
each turn. So the number of paths with fewer than $\kappa n$ turns is at most
$d(d-1)^{\kappa n}\sum_{j\le\kappa n}\binom{n-1}j\le d(d-1)^{\kappa n}\sum_{j\le\kappa n}\binom nj\le d(d-1)^{\kappa n}e^{nH(\kappa)}$
(here $\kappa\le\frac12$). By 2.,
$$\mathbb P\bigl(\exists\pi\in\Pi^{(x)}_{\max}:|\mathrm{turn}_\pi|<\kappa n\bigr)\le2de^{c_*}\exp\Bigl(n\Bigl[\kappa\ln(d-1)+H(\kappa)-\frac{c_*\beta'}{16}\Bigr]\Bigr)\le2de^{c_*}e^{-3c_*\beta'n/64}.$$
By 3., $e^{-\kappa n}\ge e^{-c_*\beta'n/64}$. So the right side is at most $e^{-\kappa n}$ as soon as
$n\ge n_0:=\lceil32\ln(2de^{c_*})/(c_*\beta')\rceil$. Here $n_0$ depends on $\beta,d,\nu$ only, not on $x$. This proves H1. $\blacksquare$

**Remarks on H1.**

* No atom is used, and $\mathbb E\omega^-<\infty$ is used only to have $\mu_0$ finite: in Lemma 1 (dominated convergence) and in
  Lemma 2 (weak law).
* Why this beats the local $\ell^{-1/2}$ comparison of Remark `rem:reduction`. The detours are not parallel copies of a run.
  They are zigzags across whole excursions of the walk, so each detour has a mean gain $\asymp\Delta|P_v|$ that is linear in
  its length. This beats the upper large deviations of the portion it replaces (heaviness, rate $c_H$) and the weak-law
  fluctuations of the detour itself. Every visit of the walk to $4\mathbb Z$ that is not "wasted" in (iii)–(iv) yields one
  such detour. In particular a run of length $\ell$ produces about $\ell/4$ nested detours, not one.
* Heavy lower tails of the detours cost only a factor $\le\frac12$ per detour (Lemma 2). They never enter an exponential
  estimate.

---

## 4. Proof of H2 ((M′))

Let $\beta\in(0,\frac18]$, and let $\pi=(\pi_0,\dots,\pi_{n-1})$ be a path of length $n$ from $0$ whose endpoint
$x=\pi_{n-1}$ (with $\|x\|=n-1$) is not in $C_\beta$. Then some $i_0$ has $x_{i_0}>(1-\beta)(n-1)$. Fix it and use the walk
$t_k=t(\pi_k)$ with this $i_0$, for $0\le k\le n-1$. Then $\pi$ has fewer than $\beta(n-1)$ B-steps, and
$t_{n-1}=2x_{i_0}-(n-1)>(1-2\beta)(n-1)\ge\frac34(n-1)$.

Competitors are now all paths of length $n$ from $0$, with free endpoint. So detours may leave $\pi$ and never come back.
Let
$$K=\bigl\{k\in\{0,\dots,n-1-L_0\}:\ t_k\in4\mathbb Z\ \text{and}\ t_j>t_k\ \text{for all }k<j\le n-1\bigr\}$$
(strict future minima at heights in $4\mathbb Z$).

**Lemma 6.** $|K|\ge t_{n-1}/4-L_0/4-1>(1-2\beta)(n-1)/4-L_0/4-1$. Distinct $k<k'$ in $K$ satisfy $t_{k'}\ge t_k+4$ and
$k'-k\ge4$.

*Proof.* The walk starts at $0$ and ends at $t_{n-1}$, so it visits every $v\in4\mathbb Z\cap[0,t_{n-1}-1]$, and there are at
least $t_{n-1}/4$ such $v$. Let $k_v$ be the last visit of $v$. Then $k_v\le n-2$, and $t_j\ne v$ for $j>k_v$. Since
$t_{n-1}>v$ and steps are $\pm1$, $t_j>v$ for all $j>k_v$, so $k_v$ is a strict future minimum.

For $v<v'$, the walk stays above $v'$ after $k_{v'}$, so $k_v<k_{v'}$, and $k_{v'}-k_v\ge v'-v\ge4$. Conversely, every
$k\in K$ is the last visit of its own height. Hence the elements of $K$ have pairwise $t$-differences and time differences at
least $4$. At most $\lceil(L_0-1)/4\rceil\le L_0/4+1$ of the $k_v$ fall in $\{n-L_0,\dots,n-2\}$, and the remaining ones belong
to $K$. $\square$

**Detours.** Fix a B-direction $b=e_{j_0}$, $j_0\ne i_0$. For $k\in K$ let $N_k=n-1-k\ge L_0$ and define
$$z^0=\pi_k,\qquad z^q=z^{q-1}+b\ (q\text{ odd}),\qquad z^q=z^{q-1}+e_{i_0}\ (q\text{ even}),\qquad1\le q\le N_k.$$
Then $\|z^q\|=k+q$, $t(z^q)=t_k-1$ for odd $q$, and $t(z^q)=t_k$ for even $q$.

* For even $q\le N_k-1$, $z^q$ is entered by $e_{i_0}$ and left by $b$, so it is a turn of the zigzag, with partner
  $y_q=z^{q-1}+b$ and $t(y_q)=t_k-2$.
* There are $r_k=\lfloor(N_k-1)/2\rfloor\in[(N_k-2)/2,N_k/2]$ choice points.
* $\Gamma_k$ consists of the paths $\pi_0,\dots,\pi_k,z^1,\dots,z^{N_k}$ with any subset of the choice points replaced by their
  partners. These are paths of length $n$ from $0$.
* $S_k=\{z^q\}\cup\{y_q\}$ (distinct by (W1)), and $W^*_k$ has the law of $Y_{N_k,r_k}$. This is (D2).
* The portion is $Q_k=\{\pi_{k+1},\dots,\pi_{n-1}\}$, with $|Q_k|=N_k\ge L_0$.

**(D1).** $S_k\subset\{z:\|z\|>k,\ t(z)\in\{t_k-2,t_k-1,t_k\}\}$, while $t_j>t_k$ for $j>k$, so $S_k\cap\pi=\emptyset$. For
$k<k'$ in $K$, $t_{k'}\ge t_k+4$, so the $t$-ranges of $S_k$ and $S_{k'}$ are disjoint, and so are the sets by (W1).

**(D3) with $g=4$.** For $k<k'$ in $K$, $Q_{k'}\subsetneq Q_k$ and $|Q_k|-|Q_{k'}|=k'-k\ge4$. So $\{Q_k\}$ is a chain, which
is laminar. Each member has at most one child, the next one, and (c) holds with $g=4$; (b) holds since $L_0\ge8$.

**Conclusion.** By Lemmas 4 and 6, with $m=|K|\ge\frac3{16}(n-1)-L_0/4-1$,
$$\mathbb P(\pi\in\Pi^{(n)}_{\max})\le2e^{-c_*m}\le C_1e^{-3c_*n/16},\qquad C_1=2e^{c_*(L_0/4+1+3/16)}.$$
A path of length $n$ ending outside $C_\beta$ has, for some $i$, fewer than $\beta(n-1)$ steps $\ne e_i$. There are at most
$d\sum_{j<\beta(n-1)}\binom{n-1}j(d-1)^j\le d(d-1)^{\beta n}e^{nH(\beta)}$ such paths. Choose $\beta\in(0,\frac18]$ with
$\beta\ln(d-1)+H(\beta)\le c_*/16$ and $\beta\le c_*/16$. Then
$$\mathbb P\bigl(\exists\pi\in\Pi^{(n)}_{\max}\text{ ending outside }C_\beta\bigr)\le dC_1e^{n(c_*/16-3c_*/16)}=dC_1e^{-c_*n/8}\le e^{-c_*n/16}\le e^{-\beta n}$$
for $n\ge n_0:=\lceil16\ln(dC_1)/c_*\rceil$. This proves H2. $\blacksquare$

(Compare the paper's Proposition `prop:T1`: there, part (a) needs the absolute bound $W^{(n)}_{\max}\ge\mu(n-1)$, which fails
under heavy lower tails because $\omega_0$ lies on every path. The detours above are relative: they share $\pi_0,\dots,\pi_k$
with $\pi$.)

---

## 5. H3: (T1) and (T2) for purely atomic laws under (H)

Assume in addition that $\nu$ is purely atomic. I re-read the proof of Theorem A in `main.tex` and record, for each
ingredient, which property of $\nu$ it uses.

| ingredient (paper label) | properties of $\nu$ used |
|---|---|
| Lemma `chain` (chain bound) | none (independent indicators) |
| Lemma `principle`, Lemma `cost`, Def. `local`, Lemma `local`, Lemma `geom` | purely atomic (countable $\Theta^V$, $\mathbb P(\omega)>0$); no moments |
| Lemma `surgery` + Claim `local` | atoms $a<b$, $p_*=\min(p_a,p_b)$; deterministic otherwise; no moments |
| Lemma `goodI` (Case I) | **Cor. `cor:turns`** (event $G_1$); chain bound with $\mathbb P(\omega>a_0)$ small and $\mathbb P(\omega<-K)$ small (events $G_2,G_3$); atoms near $s^*$ |
| Theorem `caseI` | Lemma `goodI`, Lemma `surgery` |
| Lemma `9` (Case II) | **Cor. `cor:turns`** (with the given $\beta$); principle/cost/local; $\omega\le1$ |
| Lemma `10` | (i) union bound with $\rho_0=\mathbb P(\omega>1-\eta_0)<1$; (ii) chain bound ($H_\eta$), Lemma `9` at $\beta_*$, hence **Cor. `cor:turns`** at $\beta_*$ |
| Lemma `12` | **Cor. `cor:turns`** ($G_1$), Lemma `10`, chain bound ($G_3$), independence of slabs |
| Theorem `caseII` | Lemma `12`, Lemma `surgery` |
| Prop. `prop:T1` ((T2)⇒(T1)) | **Prop. `prop:mu`** (for $C_{1/3}$, lower exponential moment) and Prop. `prop:fewturns` |

So for **(T2)**, the hypothesis $\mathbb Ee^{t_0|\omega_0|}<\infty$ enters only through Corollary `cor:turns`. The other
properties used ($\mathbb P(\omega_0<-K)\to0$; $\mathbb P(\omega_0>s)\to0$ as $s\uparrow s^*$ in Case I;
$\mathbb P(1-\eta<\omega_0<1)\to0$ and $\mathbb P(\omega_0>1-\eta)\to p_1<1$ in Case II) hold for every law. This confirms
Remark `rem:reduction`. For **(T1)**, the paper uses the lower moment a second time, in Proposition `prop:T1` (through
Proposition `prop:mu`), as the paper itself says in Section 1.3 and Remark `rem:lowertail`. So the task's phrase "only
through Corollary `cor:turns`" is exact for (T2), while for (T1) the extra use in Section `sec:T1` must also be replaced. H2
does that.

**(T2).** H1 gives, for every $\beta\in(0,1)$, a $\kappa\in(0,\frac12]$ with
$\mathbb P(\exists\pi\in\Pi^{(x)}_{\max}:|\mathrm{turn}_\pi|<\kappa\|x\|)\le e^{-\kappa\|x\|}$ for $x\in C_\beta$, $\|x\|\ge n_0$.

* This is the conclusion of Corollary `cor:turns`, with the same range $\kappa\in(0,\frac12]$. For $\beta\ge1$, $C_\beta=\{0\}$ and
  there is nothing to prove.
* Every use of the corollary (Lemmas `goodI`, `9`, `12`, and Lemma `10` through Lemma `9` at $\beta_*\in(0,\frac12]$) applies it
  for one fixed $\beta$ and only for $\|x\|$ large, which is what H1 provides.
* Hence Theorems `caseI` and `caseII` hold verbatim under (H)+purely atomic, i.e. (T2) holds for every $\beta>0$.

**(T1).** Let $\beta_2\in(0,\frac18]$ and $n_2$ be given by H2, let $\delta'=\delta(\beta_2)$ be given by (T2), and put
$\delta=\min(\delta'/2,\beta_2/2)$.

1. If $|\Pi^{(n)}_{\max}|\le2^{\delta n}$ and every $\pi\in\Pi^{(n)}_{\max}$ ends in $C_{\beta_2}$, take one such $\pi$ with
   endpoint $x$ ($\|x\|=n-1$).
2. Every path to $x$ has weight at most $W^{(n)}_{\max}=W_\pi$, so $W^{(x)}_{\max}=W_\pi$ and
   $\Pi^{(x)}_{\max}\subset\Pi^{(n)}_{\max}$. Hence $|\Pi^{(x)}_{\max}|\le2^{\delta n}\le2^{\delta'(n-1)}$ for $n\ge2$.
3. Hence $\{|\Pi^{(n)}_{\max}|\le2^{\delta n}\}$ is contained in the union of the H2-event (some maximal path of length $n$
   ends outside $C_{\beta_2}$) and of the events $\{|\Pi^{(x)}_{\max}|\le2^{\delta'\|x\|}\}$, $x\in C_{\beta_2}$, $\|x\|=n-1$.
   There are at most $\binom{n+d-2}{d-1}\le n^{d-1}$ points at level $n-1$. By H2 ($n\ge n_2$) and (T2) at $\beta_2$ (for
   $n-1$ large), for $n$ large
   $$\mathbb P(|\Pi^{(n)}_{\max}|\le2^{\delta n})\le e^{-\beta_2n}+n^{d-1}e^{-\delta'(n-1)}\le(1+n^{d-1}e^{\delta'})e^{-2\delta n}\le e^{-\delta n}.$$

This is (T1), and it is exactly the argument of Remark `rem:reduction`.

So H1 and H2 supply exactly what the paper's proof of Theorem A uses: (M) in place of Corollary `cor:turns`, and (M′) in
place of Proposition `prop:T1`. Question `q:lower` therefore has a positive answer: for purely atomic non-degenerate laws with
$\mathbb Ee^{t_0\omega_0^+}<\infty$ and $\mathbb E\omega_0^-<\infty$, (T1) and (T2) hold. Together with Proposition `prop:B` (and
since $\mathbb E|\omega_0|<\infty$ under these assumptions), this upgrades Corollary `cor:iff` as follows. For purely atomic,
non-degenerate laws with $\mathbb E|\omega_0|<\infty$, each of (T1), (T2) holds **iff** $\mathbb Ee^{t\omega_0^+}<\infty$ for
some $t>0$. No lower exponential moment is needed. (This last sentence is my consequence; it was not asked for.)

---

## 6. Numerical sanity checks (evidence only; no proof uses them)

**Deterministic combinatorics** (`code_blind_B/check_combinatorics.py`, output in `check_combinatorics_out.txt`). For 1193
random few-turn paths from $0$ to $x$, I built the detour systems of Section 3 explicitly and checked every claim exactly.

* Paths: $d\in\{2,3,4\}$, $n\in\{200,400,800\}$, $L_0\in\{8,16,40\}$, with multi-scale run structures: heavy-tailed run lengths,
  long runs separated by tiny zigzags, and runs confined to two directions in $d\ge3$.
* Claims checked: Lemma 5; validity of every zigzag (unit steps, endpoint $\pi_{k_2}$, partner steps); (D1) for both families;
  laminarity; the growth condition (c) with $g=8$.
* For 200 random paths of length $n\in\{200,500,1000\}$ ending outside $C_{1/8}$, I checked Lemma 6, (D1), validity, and the
  chain growth $g=4$.
* Result: all checks passed; 57,246 detours in total. The minimal slack in Lemma 5 was $4$. The growth condition (c) was
  attained with equality ($\sum|C_i|=|P|-8$) in some cases, so the constant $8$ is sharp for this construction.

**Monte Carlo of the per-path probability** (`code_blind_B/mc_fixed_path.py`, output in `mc_fixed_path_out.txt`).

* Setup: $d=2$, $x=(n/2,n/2)$, $\pi$ the fixed staircase with runs of length $\ell$, $10^6$ samples per entry.
* Two laws. The first is $\omega=G-Y$ with $G\sim$Bernoulli$(\frac12)$ and $\mathbb P(Y\ge k)=(k+1)^{-3/2}$: here
  $\mathbb E\omega^-<\infty$, the variance is infinite, and there is no lower exponential moment. The second is fair Bernoulli.
* Estimated $-\ln\mathbb P(\pi\in\Pi^{(x)}_{\max})/n$ for the heavy-lower-tail law:

| $n$ | $\ell=1$ | $2$ | $3$ | $4$ | $6$ | $8$ | $12$ |
|---|---|---|---|---|---|---|---|
| 16 | 0.489 | 0.462 | 0.450 | 0.418 | 0.401 | 0.345 | – |
| 20 | 0.505 | 0.492 | 0.469 | 0.446 | 0.420 | 0.398 | – |
| 24 | 0.501 | 0.476 | 0.463 | 0.458 | 0.434 | 0.417 | 0.355 |

* Reading: for each $\ell$ the rate grows with $n$, and at fixed $n$ it decreases only mildly in $\ell$. This is consistent with
  a rate bounded below uniformly in $\ell$ (i.e. in $\kappa\approx1/\ell$), which is what the proof gives (with a much smaller
  constant). The entropy per site of paths with $n/\ell$ turns is about $H(1/\ell)$ ($0.377$ for $\ell=8$, $0.287$ for
  $\ell=12$), and it tends to $0$.
* Bernoulli gives similar, slightly smaller rates ($0.35$–$0.41$ at $n=24$).
* These are small sizes, and the numerics prove nothing.

---

## 7. Comparison with the written proof

Not performed. The blindness rules for this task forbid reading `constructor_B.md` (and `code_B/`, `audit_hostile_B.md`), so
I cannot say whether the written second-pass proof uses the same mechanism. For the coordinator's comparison, the features
of my reconstruction a written proof should be checked against are:

1. **Detours.** Zigzag detours across complete excursions of the $\pm1$ walk $t=2z_{i_0}-\|z\|$ (heights in $4\mathbb Z$),
   rather than local or parallel detours.
2. **Gain.** Each detour has a max-of-two gain linear in its length; only the weak law is used for it (Lemma 2).
3. **Independence.** Detour supports are pairwise disjoint and off $\pi$, giving conditional independence given $\omega|_\pi$
   (Lemma 4).
4. **Heaviness.** Upper-tail heaviness of the nested portions is controlled by the laminar-family/antichain bound (Lemma 3).
   This is the step where nesting, which is unavoidable because a run of length $\ell$ yields $\asymp\ell$ nested detours, is
   handled.
5. **Counting.** The count of long excursions (Lemma 5) is $\ge\beta'n/4-O(L_0)\,T_w$, uniform in $\kappa$.
6. **H2.** The same scheme with free-end detours from strict future minima (Lemma 6).

If the written proof differs, the most delicate points to compare are items 4 and 5.

---

## 8. Verdicts (level 1)

* **H1 (Lemma (M)) — VALID.**
  * Complete proof in Sections 1–3, with explicit dependence of constants: $\kappa=\kappa(\beta,d,\nu)$ and $n_0=n_0(\beta,d,\nu)$.
  * Key idea: for a fixed path with $<\kappa n$ turns, the walk $t_k=2(\pi_k)_{i_0}-k$ has $\ge\beta'n/16-1$ long complete
    excursions of one type (upper or lower) at heights in $4\mathbb Z$, because each monotone run of length $\ell$ visits
    $\approx\ell/4$ such heights and the range is at most $(1-\beta')n$.
  * Each such excursion carries a zigzag detour with pairwise disjoint supports, and the best detour of its max-of-two family
    beats the replaced portion with probability $\ge\frac12$ unless that portion is upper-heavy.
  * Heavy portions are rare by the laminar antichain bound. This gives $\mathbb P(\pi\in\Pi^{(x)}_{\max})\le2e^{c_*}e^{-c_*\beta'n/16}$
    with a rate independent of $\kappa$, and a union bound over $d(d-1)^{\kappa n}e^{nH(\kappa)}$ paths finishes the proof.
* **H2 ((M′)) — VALID.**
  * Complete proof in Section 4.
  * Key idea: a path of length $n$ ending outside $C_\beta$ has a walk (in the dominant direction) ending above
    $(1-2\beta)(n-1)$. So it has $\ge\frac3{16}(n-1)-O(L_0)$ strict future minima at heights in $4\mathbb Z$, each the root of a
    free-end zigzag detour.
  * The portions form a chain, and the same comparison principle gives $\mathbb P(\pi\in\Pi^{(n)}_{\max})\le C_1e^{-3c_*n/16}$.
    A union bound over $d(d-1)^{\beta n}e^{nH(\beta)}$ paths gives $e^{-\beta n}$ for $\beta\le\min(\frac18,c_*/16)$ small.
* **H3 — VALID (given H1, H2).**
  * The proof of Theorem A uses $\mathbb Ee^{t_0|\omega_0|}<\infty$ for (T2) only through Corollary `cor:turns`, whose
    conclusion is exactly H1. Everything else uses either no moment or properties valid for every law (Section 5 table).
  * For (T1), the paper additionally uses Proposition `prop:mu` inside Proposition `prop:T1`. That use is replaced by H2 and
    the argument of Remark `rem:reduction`, written out in Section 5.
  * Hence Question `q:lower` is answered positively for purely atomic non-degenerate laws.

**Caveats (not gaps).**

* $L_1$ in Lemma 2 comes from the weak law and is not explicit. It could be made explicit by truncation plus Chebyshev, but
  the proof does not need that.
* All rates are tiny, of order $c_*\beta'/16$ with $c_*\le c_H/2$.
* H1 and H2 use neither atoms nor more than $\mathbb E\omega^-<\infty$ on the lower side; atoms enter only in H3, through the
  paper's surgery machinery.
