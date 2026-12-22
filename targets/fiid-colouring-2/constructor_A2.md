Curated by Paata Ivanisvili

# N193: further degrees and infinitely many degrees (second report)

Problem N193 (Lyons and Nazarov 2011, Section 5). Start 05:17 PT, this version 07:20 PT, 22 December 2026. This report continues `constructor_A.md` (exact values for $d=7$ and $d=10$), which is not changed.

**Status: OBSTRUCTION.** No further value of $\chi_{\mathrm{IID}}(T_d)$ is decided. The report contains three small proved statements (Theorem 1, Propositions 2 and 3), an account of all rules that were tried, and a precise missing statement (Section 5). If that statement is true and its hypotheses hold where the numerical evidence says so, then $\chi_{\mathrm{IID}}(T_d)$ is $4$ for $d=8$, $5$ for $d=11,12$, $6$ for $d=15,16$ and $7$ for $d=20$ (Section 6).

Question of this report: can a refined rule (two classes in the first phase, thresholds with more information, a better second phase) decide $d=8,9$ or $11$, or can one prove a statement for infinitely many $d$?

## Claims

> $T_d$ is the $d$-regular tree with vertex set $V$ and a root $o$. A random colouring of $T_d$ is *invariant* if its law is invariant under $\mathrm{Aut}(T_d)$, or under a group $\Gamma$ that acts simply transitively on $V$ by automorphisms. FIID colourings are invariant.
>
> **Theorem 1.** Let $d\ge3$, $k\ge2$, and let $\varphi$ be an invariant random proper $k$-colouring of $T_d$. There are two colours $a\ne b$ with $\mathbb P(\varphi(o)\in\{a,b\})>0$ such that a vertex with a colour in $\{a,b\}$ has on average at least $d/(k-1)$ neighbours with a colour in $\{a,b\}$. If $k\le1+d/2$, then the subgraph induced by the vertices of these two colours has an infinite component with positive probability.
>
> **Proposition 2.** Let $(d,k)$ be one of the pairs $(5,3),(8,4),(9,4),(11,5),(12,5),(13,5)$ and let $m\in\{2,3\}$. For $s\in(0,1]$ let $D(x)=\#\{i<j:x_i\ne x_j\}$ for $x\in[k]^m$, let $\nu_s$ be the probability measure on $([k]^m)^2$ that is proportional to $s^{D(x)+D(x')}\prod_i\mathbf 1\{x_i\ne x'_i\}$, and let $\mu_s$ be its first marginal. Then
> $$\frac d2H(\nu_s)-(d-1)H(\mu_s)\ \ge\ \frac12\Bigl(\log k+\frac d2\log\Bigl(1-\frac1k\Bigr)\Bigr)>0\qquad\text{for all }s\in(0,1].$$
> The probability $\mu_s(x_1=x_2)$ is equal to $\frac1k$ for $s=1$, tends to $1$ for $s\to0$, and takes every value in $[\frac1k,1)$.
>
> **Proposition 3.** Let $d$ be one of the numbers $5,7,8,9,10,11,12,13$. An $\mathrm{Aut}(T_d)$-FIID independent set $I$ of $T_d$ has density less than $\beta_d$, and the average degree of the vertices of the forest $T_d\setminus I$ in this forest is larger than $D_d$, where
>
> | $d$ | 5 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
> |---|---|---|---|---|---|---|---|---|
> | $\beta_d$ | 0.38869 | 0.33944 | 0.32002 | 0.30310 | 0.28821 | 0.27497 | 0.26311 | 0.25241 |
> | $D_d$ | 1.820 | 3.402 | 4.234 | 5.085 | 5.950 | 6.828 | 7.715 | 8.610 |
>
> **Not claimed:** any value or bound of $\chi_{\mathrm{IID}}(T_d)$ beyond the earlier results; the missing statement of Section 5; anything marked numerical.

## Claim ledger

| claim | tag |
|---|---|
| Theorem 1 | [proved], elementary |
| Proposition 2 | [proved] by a finite computation in interval arithmetic (`code_A2/entropy_curve.py`) |
| Proposition 3 | [proved]; the numbers with interval arithmetic (`code_A2/first_class.py`); uses the entropy inequality for FIID processes |
| failure of the rules in Section 4 for $(8,4)$, $(11,5)$, $(5,3)$ | [numerical] |
| behaviour of the planted model in Section 5 | [numerical] |
| values in Section 6 under statement (A) | [conditional on (A) and on the numerical hypotheses] |

---

## 1. Proof of Theorem 1

Let $p_c=\mathbb P(\varphi(o)=c)$, and for $a\ne b$ let $e_{ab}=\mathbb E\,\#\{u\sim o:\{\varphi(o),\varphi(u)\}=\{a,b\}\}$. Adjacent vertices have different colours. So every neighbour of $o$ is counted for exactly one pair, and $\sum_{a<b}e_{ab}=d$. On the other hand $\sum_{a<b}(p_a+p_b)=(k-1)\sum_cp_c=k-1$, and $e_{ab}=0$ if $p_a+p_b=0$. So there is a pair with $p_a+p_b>0$ and $e_{ab}\ge\frac d{k-1}(p_a+p_b)$. Let $F$ be the subgraph induced by the vertices with colours $a$ and $b$. If $\varphi(o)\in\{a,b\}$, then the number of the neighbours of $o$ in $F$ is the number counted in $e_{ab}$, because no neighbour has the same colour as $o$. This proves the first claim.

Now let $k\le1+\frac d2$, so that $e_{ab}\ge2(p_a+p_b)>0$. Suppose that all components of $F$ are finite almost surely. For $u\in F$ let $C(u)$ be its component. We put $M(u,v)=\deg_F(u)/|C(u)|$ if $v\in C(u)$, and $M(u,v)=0$ otherwise. The law of $F$ is invariant under a unimodular group that acts transitively on $V$, so the mass transport principle gives $\mathbb E\sum_vM(o,v)=\mathbb E\sum_uM(u,o)$. The left side is $\mathbb E[\deg_F(o);o\in F]=e_{ab}$. In the right side, $\sum_{u\in C(o)}\deg_F(u)=2(|C(o)|-1)$, because a finite tree with $n$ vertices has $n-1$ edges. So
$$e_{ab}=\mathbb E\Bigl[2-\frac2{|C(o)|};\,o\in F\Bigr]<2\,\mathbb P(o\in F)=2(p_a+p_b),$$
a contradiction. $\square$

*Remarks.* (1) For a colouring whose law is invariant under permutations of the colours, every pair has the average $\frac d{k-1}$ exactly.
(2) The assumption $k\le1+\frac d2$ holds for $(5,3)$, $(8,4)$, $(9,4)$, $(11,5)$, $(12,5)$, $(13,5)$, and also for the solved cases $(4,3)$, $(7,4)$, $(10,5)$. So in every such colouring some two colour classes contain an infinite connected set of alternately coloured vertices. In particular one cannot hope to reach such a colouring from a colouring with few errors by exchanging two colours inside finite connected sets only.

## 2. Proof of Proposition 2

*The meaning.* Let $\varphi$ be an FIID $k$-colouring and let $\omega^{(1)},\dots,\omega^{(m)}$ be copies of the labels that agree at each vertex with probability $p$ and are independent otherwise (for instance with one common i.i.d. field and $m$ private ones). Then $(\varphi(\omega^{(1)}),\dots,\varphi(\omega^{(m)}))$ is an FIID process with values in $[k]^m$. So the entropies of its edge law $\nu$ and its vertex law $\mu$ satisfy $\frac d2H(\nu)\ge(d-1)H(\mu)$ [Backhausz, Gerencsér and Harangi, inequality (1), for $\mathrm{Aut}(T_d)$-FIID processes with finitely many states]. The overlap $\mu(x_1=x_2)$ varies continuously from $1$ to $\sum_cp_c^2$ when $p$ goes from $1$ to $0$. This is the method of Gamarnik and Sudan; with many copies Rahman and Virág proved the sharp asymptotic bound for the density of FIID independent sets. It excludes $\varphi$ if there is an overlap that is not possible for any pair (or $m$-tuple) of colourings that satisfies the entropy inequality ("overlap gap"). Proposition 2 says that for these pairs $(d,k)$ and for $m=2,3$ every overlap in $[\frac1k,1)$ is possible, even with laws that are symmetric in the colours and in the copies. So this method with two or three copies and with this inequality cannot exclude $k$ colours. It cannot decide $\chi_{\mathrm{IID}}(T_9)=5$ or $\chi_{\mathrm{IID}}(T_{13})=6$, for example. (Inequalities for larger patterns and many copies are not covered.)

*The proof.* The states $x\in[k]^m$ fall into types according to the sizes of their classes of equal coordinates. $D$ is constant on each type, and for the types $T_i,T_j$ the numbers $N_{ij}=\#\{(x,x'):x\in T_i,x'\in T_j,x_l\ne x'_l\ \forall l\}$ are integers. With $Z(s)=\sum_{ij}N_{ij}s^{D_i+D_j}$ the type probabilities of $\mu_s$ are $\mu_i=\sum_jN_{ij}s^{D_i+D_j}/Z(s)$, uniform inside a type. For the edge law, $\log\nu_s(x,x')=(D(x)+D(x'))\log s-\log Z(s)$ on its support, so
$$H(\nu_s)=\log Z(s)-2\log s\sum_i\mu_iD_i,\qquad H(\mu_s)=\sum_i\Bigl(-\mu_i\log\mu_i+\mu_i\log|T_i|\Bigr).$$
The program computes all $N_{ij}$ exactly and evaluates the left side of the claim with interval arithmetic for $s=e^{-u}$, $0\le u\le14$, on subintervals found by bisection. For $0<s\le e^{-14}$ it uses the following bounds. The type of equal coordinates (index $0$) has $D_0=0$, and $Z(s)\ge N_{00}=k(k-1)$ (pairs of constant tuples). For $i\ge1$ we have $\mu_i\le q_i:=\sum_jN_{ij}s_0^{D_i+D_j}/N_{00}$ with $s_0=e^{-14}$. The function $-x\log x$ is increasing on $[0,1/e]$, and $-\log(1-Q)\,(1-Q)\le Q$ for $Q=\sum_{i\ge1}\mu_i$. So $H(\mu_s)\le\log k+\sum_{i\ge1}(-q_i\log q_i+q_i\log|T_i|)+\sum_{i\ge1}q_i$. Finally $-2\log s\sum_i\mu_iD_i\ge0$. These bounds are evaluated with interval arithmetic as well. The output is `entropy_curve.out`; it reports the bound for all twelve cases.

The overlap $\mu_s(x_1=x_2)$ is a continuous function of $s\in(0,1]$. For $s=1$ the law $\nu_1$ is uniform on the allowed pairs of states, and for every $x$ the number of allowed $x'$ is $(k-1)^m$; so $\mu_1$ is uniform and the overlap is $\frac1k$. For $s\to0$ the measure $\mu_s$ converges to the uniform measure on $\{x:x_1=\dots=x_m\}$. So the overlap takes all values in $[\frac1k,1)$. $\square$

## 3. Proof of Proposition 3, and what it says about the first phase

Let $I$ be an FIID independent set of density $x$. The process of its indicators has the edge law with the masses $x,x,1-2x$ on $(1,0),(0,1),(0,0)$. The entropy inequality says $f_d(x)\ge0$ with
$$f_d(x)=\frac d2\bigl(-2x\log x-(1-2x)\log(1-2x)\bigr)+(d-1)\bigl(x\log x+(1-x)\log(1-x)\bigr).$$
We have $f_d(0)=0$, $f_d'(0+)=\infty$ and $f_d''(x)=-\frac1x-\frac{2d}{1-2x}+\frac{d-1}{1-x}<0$ on $(0,\frac12)$, because $\frac{d-1}{1-x}<2(d-1)<\frac{2d}{1-2x}$. Moreover $f_d(\frac12)=(1-\frac d2)\log2<0$. So $f_d\ge0$ exactly on an interval $[0,x_d]$, and `first_class.py` verifies $f_d(\beta_d)<0$ with interval arithmetic. Hence $x<\beta_d$. For every invariant independent set of density $x$ the average degree of a vertex outside $I$ in $T_d\setminus I$ is $\frac{d(1-2x)}{1-x}$: a vertex outside $I$ has $d$ neighbours, and by the mass transport principle $\mathbb E[\#(I\text{-neighbours of }o);o\notin I]=\mathbb E[\#(\text{neighbours of }o\text{ outside }I);o\in I]=dx$. This function is decreasing in $x$, and its value at $\beta_d$ is larger than $D_d$. $\square$

*Consequence for the rules of `constructor_A.md`.* There one colour class is chosen first, and the rest is coloured with $k-1$ colours by the greedy rule with forced colours. For $d=7$ the rest had average degree $4.02$ (three colours), for $d=10$ it had $6.67$ (four colours). In numerical experiments the forced greedy rule breaks down when the rest has average degree above about $4.1$ (three colours) and about $7$ (four colours). By Proposition 3 the rest has average degree at least $4.23$ for $d=8$ and at least $5.08$ for $d=9$, whatever the first phase is. With independent sets that are actually known the numbers are worse: for $d=8$ about $4.8$ (density $0.288$), for $d=11$ about $7.4$ (density $0.245$). So for $d=8,9$ no refinement of the first phase can save this approach; for $d=11$ the bound $6.83$ alone does not exclude it, but no known independent set comes close.

## 4. Rules that were tried (numerical, random regular graphs with $5\cdot10^4$ to $4\cdot10^5$ vertices)

"Conflicts" is the fraction of vertices without admissible colour. A rule that gives an FIID colouring has conflicts only at the rare short cycles, and its largest chain of forced colourings stays small.

| rule | (8,4) | (11,5) | (5,3) |
|---|---|---|---|
| forced greedy, uniform times (`constructor_A`, companion paper) | 4.6 % | 3.5 % | 5.2 % |
| one class with ideal density first, then forced greedy with priorities by list size and degree | 1.8–2.3 % | 0.7–1.5 % | – |
| two classes at the same time (potential rule), then forced greedy with $k-2$ colours | – | 0.8–3 % | – |
| first-fit (smallest free colour) with forced colours, also with biased preferences | 4.8–5.1 % | 3.8–4.1 % | 5.1–5.2 % |
| forced greedy where the colour is chosen with look-ahead (belief propagation of depth 2, 3, 4 on the uncoloured part) | 4.7 / 4.0 / 3.4 % | 3.2 / 2.6 % (depth 2, 3) | 5.1 / 4.9 % (depth 2, 3) |
| colour with the least damage to the neighbours' lists, vertices ordered by this cost | 3.5–5.4 % | 2.3–3.5 % | 5.4–5.6 % |
| an FIID field of Potts type (negative correlation between neighbours, at the threshold $(d-1)\theta^2=1$) as first choices | 4.5–4.6 % | 3.3 % | 4.8–5.1 % |
| 40 rounds of local improvement of a random colouring | 1.5 % of the edges still monochromatic, decreasing slowly | 0.9 % | – |
| colourings that minimize i.i.d. random costs (messages: preferred colour and strength) | unstable: the influence of a far vertex does not decay | – | unstable |

For comparison: the rule of `constructor_A.md` has essentially no conflicts for $(7,4)$ and $(10,5)$. The failure for $(8,4)$ and $(11,5)$ is not a matter of fine tuning: in all these cases a chain of forced colourings that contains a positive fraction of all vertices appears long before all vertices are coloured.

## 5. The missing statement

**The free colouring.** The free $q$-colouring $\sigma$ of $T_d$ is the tree-indexed Markov chain with $\sigma_o$ uniform on $[q]$ and with $\mathbb P(\sigma_w=b\mid\sigma_v=a)=\frac1{q-1}\mathbf 1\{b\ne a\}$ for neighbours $v,w$; it is invariant under $\mathrm{Aut}(T_d)$. If it is FIID, then $\chi_{\mathrm{IID}}(T_d)\le q$.

**The planted erasure model.** Let $t\in[0,1)$ and let every vertex belong to a random set $R$ with probability $t$, independently of everything else. The colours in $R$ are revealed. For a directed edge $(u,v)$ and $n\ge0$ let $m^{(n)}_{v\to u}\in\Delta_q$ be the conditional law of $\sigma_v$ given the revealed colours in the branch $V(u,v)$ within distance $n$ of $v$. So $m^{(0)}$ is uniform or a point mass (if $v\in R$) and
$$m^{(n)}_{v\to u}(a)=\frac1{Z}\,h_v(a)\prod_{w\sim v,\,w\ne u}\bigl(1-m^{(n-1)}_{w\to v}(a)\bigr),\qquad h_v(a)=\mathbf 1\{a=\sigma_v\}\text{ if }v\in R,\ h_v=1\text{ otherwise}.\tag{5.1}$$

**Hypotheses.**

* (N) *No reconstruction with side information.* For every $t\in[0,1)$ the messages $m^{(n)}_{v\to u}$ converge in probability as $n\to\infty$, and the limit does not change if the recursion (5.1) is started with the true colours $m^{(0)}_{w\to v}=\delta_{\sigma_w}$ at the vertices at distance $n$.
* (C) *Contraction in mean square.* Let $y_0$ be a random unit vector (in the norm $\|y\|_m^2=\sum_ay(a)^2/m(a)$) at a vertex at distance $r$ from the root, let $y_1,\dots,y_r$ be its images under the derivatives of (5.1) along the path to the root, with all other messages at their limits in the planted model. Then $(d-1)^r\,\mathbb E\|y_r\|^2$ decays exponentially, with a rate that is bounded away from $1$ uniformly in $t\in[0,1)$.

For $t=0$ all messages are uniform, each derivative multiplies $y$ by $-\frac1{q-1}$, and the factor in (C) is $\frac{d-1}{(q-1)^2}$, the Kesten–Stigum number.

> **Statement (A) (open).** *If (N) and (C) hold for $(d,q)$, then the free $q$-colouring of $T_d$ is an $\mathrm{Aut}(T_d)$-FIID process.*

**Why this is plausible.** The analogous statement for the Ising model is claimed in an unrefereed preprint of October 2026 (DOI 10.83295/uj5s-f2rq): the free Ising measure on $T_d$ is FIID exactly when $(d-1)\tanh^2\beta\le1$. The proof observes the spins through independent Brownian motions, shows that the innovations of this observation determine the spins, and builds the spins as a measurable function of the innovations. In the Ising model the influence of a vertex on its neighbour is at most $\tanh\beta$ in every external field. So for $(d-1)\tanh^2\beta<1$ the bound (C) holds automatically, with side information of any kind (at equality the factor is $1$; this critical case needs an extra argument). For colourings, an external field can leave two possible colours at a vertex, and then the influence of one neighbour can be equal to $1$. So only averaged bounds are possible, and the two steps "no loss of energy to the boundary" and "two solutions with the same innovations are equal" would have to be proved with averaged bounds in the planted model. We did not find a way to do this. We also did not find an approach in discrete time: revealing one colour after the other, each with its conditional law, needs the conditional laws in the infinite tree, and a version with conditional laws computed in balls of radius $2,3,4$ is the look-ahead rule of Section 4, which fails.

**Numerical evidence for the hypotheses** (`code_A2/planted.cpp`: population dynamics with $4\cdot10^4$ to $8\cdot10^4$ messages and $50$ to $80$ iterations, erasures, finer runs for $(12,5)$; the raw output is `code_A2/planted.out`; this is not a proof). An entry "$p$ / $p'$, $f$" means: $p$ is the average mass that the message (5.1) after the last iteration gives to the true colour, when the recursion is started from the uniform law; $p'$ is the same number when it is started from the true colours; and $f$ is the growth factor in (C) per generation, measured along paths weighted by the size of the influence. More information cannot decrease the expected mass of the true colour. So in the limit of large populations $p\le p'$, and differences with the wrong sign show the size of the statistical error: about $0.004$ in general, and up to about $0.012$ where the factor $f$ is close to its maximum. A difference that is clearly larger indicates that (N) fails at this $t$. A dash means "not computed".

| $t$ | $(8,4)$ | $(9,4)$ | $(11,5)$ | $(12,5)$ | $(13,5)$ |
|---|---|---|---|---|---|
| 0.00 | 0.250 / 0.250, 0.778 | 0.250 / 0.862, 0.889 | 0.200 / 0.200, 0.625 | 0.200 / 0.200, 0.688 | 0.200 / 0.200, 0.750 |
| 0.03 | 0.353 / 0.350, 0.794 | 0.766 / 0.884, 1.021 | 0.267 / 0.266, 0.652 | 0.283 / 0.283, 0.733 | 0.311 / 0.709, 0.828 |
| 0.06 | 0.461 / 0.462, 0.827 | 0.896 / 0.895, 0.728 | 0.336 / 0.336, 0.683 | 0.377 / 0.376, 0.786 | 0.542 / 0.868, 0.989 |
| 0.09 | 0.584 / 0.584, 0.870 | 0.904 / 0.905, 0.687 | 0.409 / 0.410, 0.714 | 0.495 / 0.494, 0.850 | 0.886 / 0.886, 0.779 |
| 0.12 | 0.700 / 0.702, 0.895 | 0.912 / 0.913, 0.627 | 0.487 / 0.485, 0.747 | 0.648 / 0.657, 0.921 | 0.897 / 0.896, 0.728 |
| 0.15 | 0.784 / 0.784, 0.862 | 0.918 / 0.919, 0.585 | 0.566 / 0.566, 0.780 | 0.782 / 0.781, 0.901 | 0.906 / 0.906, 0.688 |
| 0.18 | 0.826 / 0.825, 0.804 | 0.922 / 0.924, 0.552 | 0.644 / 0.641, 0.795 | 0.839 / 0.838, 0.826 | 0.915 / 0.914, 0.609 |
| 0.22 | 0.857 / 0.859, 0.737 | 0.931 / 0.931, 0.497 | 0.732 / 0.733, 0.785 | 0.869 / 0.868, 0.737 | 0.921 / 0.922, 0.546 |
| 0.32 | 0.900 / 0.901, 0.575 | 0.943 / 0.945, 0.402 | 0.849 / 0.848, 0.673 | 0.905 / 0.908, 0.597 | 0.939 / 0.939, 0.449 |
| 0.55 | 0.948 / 0.949, 0.311 | 0.969 / 0.969, 0.228 | 0.931 / 0.931, 0.377 | 0.951 / 0.952, 0.306 | 0.966 / 0.966, 0.249 |

| $t$ | $(5,3)$ | $(15,6)$ | $(17,6)$ |
|---|---|---|---|
| 0.00 | 0.333 / 0.437, 1.000 | 0.167 / 0.167, 0.560 | 0.167 / 0.167, 0.640 |
| 0.03 | 0.805 / 0.822, 0.954 | – | – |
| 0.06 | 0.861 / 0.861, 0.841 | – | – |
| 0.10 | – | 0.382 / 0.383, 0.695 | 0.579 / 0.820, 0.969 |
| 0.12 | 0.892 / 0.891, 0.731 | – | – |
| 0.15 | 0.900 / 0.902, 0.662 | 0.514 / 0.513, 0.764 | 0.878 / 0.881, 0.783 |
| 0.20 | – | 0.658 / 0.655, 0.818 | 0.900 / 0.901, 0.664 |
| 0.25 | – | 0.772 / 0.770, 0.798 | 0.914 / 0.913, 0.594 |
| 0.30 | – | 0.831 / 0.832, 0.728 | 0.925 / 0.926, 0.523 |
| 0.40 | 0.946 / 0.947, 0.372 | 0.890 / 0.890, 0.575 | 0.941 / 0.942, 0.415 |

Finer runs near the maximum of the factor, for $(12,5)$ with $1.5\cdot10^5$ messages and $250$ iterations:

| $(12,5)$, $t$ | 0.100 | 0.115 | 0.130 | 0.145 |
|---|---|---|---|---|
| | 0.542 / 0.539, 0.878 | 0.617 / 0.625, 0.910 | 0.708 / 0.703, 0.932 | 0.774 / 0.769, 0.904 |

| $(16,6)$, $t$ | 0.05 | 0.10 | 0.15 | 0.20 |
|---|---|---|---|---|
| | 0.283 / 0.282, 0.689 | 0.432 / 0.428, 0.789 | 0.658 / 0.646, 0.906 | 0.823 / 0.820, 0.843 |

| $(20,7)$, $t$ | 0 | 0.10 | 0.15 | 0.20 | 0.25 |
|---|---|---|---|---|---|
| | 0.143 / 0.143, 0.528 | 0.363 / 0.362, 0.707 | 0.517 / 0.519, 0.820 | 0.731 / 0.733, 0.900 | 0.837 / 0.838, 0.794 |

* $(8,4)$, $(11,5)$, $(12,5)$, $(15,6)$, $(16,6)$, $(20,7)$: at every computed $t$ the two starts agree up to the statistical error, and the factor stays below $1$. Its largest computed value is $0.90$, $0.80$, $0.93$, $0.82$, $0.91$ and $0.90$. So the hypotheses (N) and (C) seem to hold; the case $(12,5)$ is the closest to criticality. The corresponding factor for the total variation norm is larger than $1$ for small $t$ (between $2.3$ and $3.2$ at $t=0$). So a proof by coupling in total variation cannot work at small $t$, and the mean square version of the argument is essential.
* $(9,4)$: already without side information the recursion started from the true colours does not forget them. This indicates that the free $4$-colouring of $T_9$ is reconstructible, so that (N) fails. This agrees with the physics literature: in the table of Zdeborová and Krząkała, 4-colourings of random regular graphs cluster at degree $9$.
* $(13,5)$, $(17,6)$: without side information the two limits agree, but with a small density of revealed colours ($3$ to $6$ percent for $(13,5)$, $10$ percent for $(17,6)$) they differ strongly. This indicates that (N) fails: the free colouring does not seem to be reconstructible from far away, but it becomes so if a few colours are revealed. This is what one expects near a discontinuous transition.
* $(5,3)$: at $t=0$ the factor is exactly $1$. This is the critical case; the slow decay explains the difference of the two starts there. The preprint on the Ising model includes its critical case, but here the hypotheses (N) and (C) would have to be weakened.

*Gaussian side information.* With the channel $X_v=t\,e_{\sigma_v}+B_v(t)$ with independent $q$-dimensional Brownian motions, which corresponds to the preprint on the Ising model, the same experiment for $(8,4)$ gave equal limits for both starts at $t=0,0.3,0.6,1,1.5,2,2.5,3,4,6$ and a factor of at most $0.87$ (at $t=0.3$).

## 6. What Statement (A) would give, and infinitely many degrees

*Further values.* The lower bound $k(1-\frac1k)^{d/2}\ge1$ (companion paper, Theorem 1.5) shows that at least $4$ colours are necessary for $d\ge6$, $5$ for $d\ge10$, $6$ for $d\ge15$ and $7$ for $d\ge20$. So Statement (A) together with its hypotheses for the pairs $(8,4)$, $(11,5)$, $(12,5)$, $(15,6)$, $(16,6)$ and $(20,7)$ gives the exact values $4,5,5,6,6,7$ of $\chi_{\mathrm{IID}}(T_d)$ for $d=8,11,12,15,16,20$. No larger degree was tested. The pairs $(9,4)$, $(13,5)$ and $(17,6)$ are not covered: there (N) seems to fail. The free colouring is then not the right process, and it is not clear whether these trees have FIID colourings with $4$, $5$ and $6$ colours at all. In the physics literature the clustering thresholds for $q$-colourings of random regular graphs are $9,14,18,23,29$ for $q=4,\dots,8$ (Zdeborová and Krząkała, Table I); by the experiments above (N) can fail already slightly below these degrees. For large $q$ these thresholds are $(1+o(1))q\log q$, and the lower bound needs $d>(2+o(1))q\log q$. So this route can decide only finitely many degrees.

*Infinitely many degrees.* The known bounds are $\chi_{\mathrm{IID}}(T_d)\le k$ if $k\log k\ge d-1$ (companion paper, Theorem 1.2), and $\chi_{\mathrm{IID}}(T_d)\ge(1-o(1))\frac d{\log d}$ (Rahman and Virág). The quotient of the two bounds tends to $1$, but the difference between them tends to infinity; it is at least of order $\frac{d\log\log d}{(\log d)^2}$. So a statement of the form "for all large $d$ the value is one of two consecutive numbers" is out of reach of these methods. For a lower bound through the density of one colour class one would need the largest density of an FIID independent set up to a relative error of order $\frac{\log d}d$, and only the leading term is known. Taking out some classes before the forced greedy rule changes the number of colours only in lower order terms.

## 7. Literature

Searched on 22 December 2026 (arXiv listings and Crossref, as in `constructor_A.md`): no result on FIID colourings of $T_8$, $T_9$ or $T_{11}$ to $T_{13}$ beyond the project's own papers. Read for this report: Zdeborová and Krząkała, arXiv:0704.1269 (Table I and the definitions of the thresholds), and the unrefereed preprint on the free Ising model (statement and structure of the proof). The theorem of Rahman and Virág and the method of Gamarnik and Sudan are used as in the companion paper; today only their bibliographic data were checked. Theorem 1 is elementary and probably known; we did not find it stated. The proof of Proposition 2 follows the standard first moment formula for coupled copies; the statement for these small degrees was not found.

## 8. Hints for the checkers

1. Theorem 1: the mass transport principle for $\mathrm{Aut}(T_d)$ (unimodular) and for discrete groups; the strict inequality $\mathbb E[2-2/|C(o)|]<2\mathbb P(o\in F)$.
2. Proposition 2: the formula for $H(\nu_s)$ (each edge law is a product of weights and the constraint), the tail bound for small $s$, the bisection in `entropy_curve.py`.
3. Proposition 3: concavity of $f_d$, and the source of the entropy inequality (for $\mathrm{Aut}(T_d)$-FIID processes).
4. Section 5 is a conjecture with numerical evidence. An auditor could test (N) and (C) for $(8,4)$ with an independent program and with a Gaussian channel in place of erasures.

## 9. Proposed text for the sheet (only the paragraph "Still open")

```latex
\smallskip\noindent\emph{Still open:} whether $\chi_{\mathrm{IID}}(T_5)$ is $3$ or $4$, which of the two values is right for $d=8,9$ and for $d=11,12,13$, and the exact values for $d\ge14$. For $d=8$ and $d=9$ one cannot take one colour class with a local rule and colour the rest with three colours by the greedy rule with forced colours: by the entropy inequality for factors of i.i.d.\ every FIID independent set of $T_8$ has density less than $0.3201$, so the rest has average degree more than $4.23$ (for $d=9$: more than $5.08$), and in experiments that greedy rule needs an average degree below about $4.1$. The overlap method with two or three coupled copies and the edge--vertex entropy inequality cannot exclude three colours for $d=5$, four colours for $d=8,9$, or five colours for $d=11,12,13$. A possible route to $\chi_{\mathrm{IID}}(T_8)=4$ and $\chi_{\mathrm{IID}}(T_{11})=\chi_{\mathrm{IID}}(T_{12})=5$ would be a proof that the uniform proper colourings of these trees with $4$ and $5$ colours are factors of i.i.d. In numerical experiments these colourings cannot be reconstructed from far away, also if a random set of colours is revealed; for $4$ colours on $T_9$ and for $5$ colours on $T_{13}$ they can.
```

## Errata after the audit

22 December 2026. The text above is not changed. Sources: `audit_hostile_A2.md` (F1–F8), `blind_reconstruction_A2.md`. Theorem 1 and Propositions 2 and 3 with their proofs stay as they are.

- **F1** (Section 1, Remark (2)). Read: "So in every such colouring, with positive probability, some two colour classes contain an infinite connected set of alternately coloured vertices; if the law is ergodic, for instance for an FIID colouring, this holds almost surely. In particular, for these $(d,k)$ there is no invariant proper colouring for which all components of two colour classes are finite." The last sentence of the remark ("In particular one cannot hope to reach …") is deleted; it does not follow and is false as it stands. *Warning:* Theorem 1 is stated for $\mathrm{Aut}(T_d)$ and for groups $\Gamma$ that act simply transitively. It is false for some transitive groups that are not unimodular. Example: the stabilizer of an end, and the colouring by (level with respect to this end $+\,U$) mod $3$ with $U$ uniform, for $d\ge4$, $k=3$; every component of two colour classes is a star.
- **F2** (credit for Theorem 1; Section 7, "we did not find it stated"). The second half is a known theorem on invariant forests, applied to one pair of colours: Häggström, Ann. Probab. 25 (1997), 1423–1436; Benjamini, Lyons, Peres and Schramm, Geom. Funct. Anal. 9 (1999), 29–66, Theorem 2.4, Remarks 2.7 and 4.3; Lyons and Peres, *Probability on Trees and Networks* (2016), Exercise 8.10 (authors' online version). The count over pairs of colours is known for acyclic colourings of finite graphs: Fertin, Godard and Raspaud, Inform. Process. Lett. 87 (2003), 51–58.
- **F3** (`code_A2/entropy_curve.py`). The function `eta` rounds interval end points to nearest with 53 bits (`mpf(...)`), so its values are not enclosures; the defect is at most about $4\cdot10^{-17}$. With `from mpmath import mp; mp.prec=200` at the top the conversions are exact and the output is the same. Proposition 2 was also certified by three other programs (`code_audit_A2/entropy_check.py`, `code_blind_A2/prop2_arb.py`, `code_blind_A2/prop2_iv.py`). The file is not changed.
- **F4** (Proposition 3, Section 3). The bound $x_d$ is the classical first moment bound for random $d$-regular graphs (Bollobás 1981). Better bounds are published: McKay (1987), Lelarge and Oulamara (J. Stat. Phys. 173 (2018), 917–940), Harangi (J. Stat. Phys. 190 (2023), no. 3, Paper 60). By Harangi's table the density is less than $0.31193$ for $d=8$, $0.29552$ for $d=9$ and $0.26832$ for $d=11$, so the rest has average degree more than $4.373$, $5.224$ and $6.966$.
- **F5** (status line; end of Section 3; text after the table in Section 4). The values "about $4.1$" and "about $7$" for the breakdown depend on the choice of the colour: in the audit about $4.1$ and $6.75$ with random free colours, about $4.4$ and $7.4$ with the rule "least damage" (`audit_hostile_A2.md`, Section 2). So "The failure … is not a matter of fine tuning" is withdrawn for $(11,5)$. "No refinement of the first phase can save this approach" is supported by the experiments for $d=9$ only. The status is: no further value decided; for $(11,5)$ simulations with another choice of the colour succeed (numerical, not proved).
- **F6** (Section 9). The proposed text is replaced by the text on the sheet N193. For $5$ colours on $T_{13}$ reconstruction is seen only after a few percent of the colours are revealed.
- **F7** (Section 5, "Why this is plausible"). The observation of the spins through independent Brownian motions and the conjecture are due to Nam, Sly and Zhang, Comm. Math. Phys. 389 (2022), 1009–1046.
- **Addition from the blind reconstruction** (one check): in Proposition 2 the factor $\frac12$ on the right side can be replaced by $1$, with strict inequality for all $s\in(0,1]$, and this is best possible. The left side is not monotone in $s$ in general.
