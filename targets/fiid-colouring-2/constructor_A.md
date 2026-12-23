Curated by Paata Ivanisvili

# N193: factor-of-iid colourings of the trees of degree 7 and 10

Problem N193 (Lyons and Nazarov 2011, Section 5). Start 02:20 PT, main proof complete 04:20 PT, 22 December 2026.

**Status: PROVED** (with a computer certificate in interval arithmetic). We prove $\chi_{\mathrm{IID}}(T_7)=4$ and $\chi_{\mathrm{IID}}(T_{10})=5$. Before, the values were known to lie in $\{4,5\}$ and $\{5,6\}$. The upper bounds are new; the lower bounds were known. The proof consists of a criterion (Theorem 2, proved without computer) and a verification of its hypothesis in two cases (Proposition 3, finite computation with directed rounding). Not claimed: the values for $d=5,8,9,11,12,13$ and $d\ge14$.

## Claims

> $T_d$ is the $d$-regular tree with vertex set $V$; $\omega=(\omega_v)_{v\in V}$ are independent labels, uniform on $[0,1]$. An FIID $k$-colouring is a measurable $\mathrm{Aut}(T_d)$-equivariant map, defined on an invariant set of labellings of probability one, whose values are proper colourings of $T_d$ with $k$ colours. $\chi_{\mathrm{IID}}(T_d)$ is the least $k$ for which there is one. For a group $\Gamma$ that acts simply transitively on $V$ by automorphisms, $\chi^\Gamma_{\mathrm{IID}}(T_d)\le\chi_{\mathrm{IID}}(T_d)$ is the number for $\Gamma$-equivariant maps.
>
> **Theorem 1.** $\chi_{\mathrm{IID}}(T_7)=\chi^\Gamma_{\mathrm{IID}}(T_7)=4$ and $\chi_{\mathrm{IID}}(T_{10})=\chi^\Gamma_{\mathrm{IID}}(T_{10})=5$ for every $\Gamma$ as above. In particular the Schreier graph of the Bernoulli shift $F_5\curvearrowright(K,\kappa)^{F_5}$ with respect to the free generators has measurable chromatic number $5$, for every standard probability space $(K,\kappa)$ that is not one atom, and also approximate measurable chromatic number $5$.
>
> **Theorem 2 (criterion).** Let $d\ge3$, $q\ge3$, $J\ge1$, let $c_1,\dots,c_J\in[1,d+1]$, and let $\mathcal K$, $G\colon[0,1]^{\mathcal K}\times[0,1)\to[0,1]^{\mathcal K}$ be the finite set and the polynomial map that are defined by (2.1)–(2.3), (3.1)–(3.4) and (4.1) below; we assume that the numbers $\sigma_1,\dots,\sigma_J$ in (2.2) are positive. $G$ is nondecreasing in $x$. Let $x(t)$ be the largest solution of $x=G(x,t)$. Suppose that
> $$\text{(C)}\qquad\text{for every }t\in[0,1)\text{ there is }v\in(0,\infty)^{\mathcal K}\text{ with }\ \sum_{\lambda\in\mathcal K}\frac{\partial G_\kappa}{\partial x_\lambda}(x(t),t)\,v_\lambda<v_\kappa\ \text{ for all }\kappa\in\mathcal K .$$
> Then $T_d$ has an FIID $(q+1)$-colouring.
>
> **Proposition 3.** Condition (C) holds for $(d,q)=(7,3)$ and for $(d,q)=(10,4)$, with $J=100$ and the thresholds listed in Section 7.

## Claim ledger

| claim | tag |
|---|---|
| Theorem 2 | [proved] |
| Proposition 3 | [proved] by a finite computation in interval arithmetic; second program with the same result |
| Theorem 1, upper bounds | [proved] from Theorem 2 and Proposition 3 |
| Theorem 1, lower bounds | [proved] in `paper/fiid-three-colouring`, Theorem 1.5; known in substance (Molloy and Reed for random graphs) |
| the same rule does not work for $(d,k)=(8,4),(11,5),(14,6)$ | [numerical], no claim |
| comparison of the formulas with simulations | [numerical], not used |

---

## 1. The rule

Fix $d\ge3$, $q\ge3$, $J\ge1$ and *thresholds* $c_1,\dots,c_J\in[1,d+1]$. Every vertex $v$ has independent random variables $Y_{v,1},\dots,Y_{v,J}$, $U'_v$, uniform on $[0,1]$, and a uniformly random order $\varsigma_v=(\varsigma_v(1),\dots,\varsigma_v(q))$ of the colours $1,\dots,q$; all of them are functions of $\omega_v$.

**Phase 1: one colour class.** Let $A_0=V$. In round $n=1,\dots,J$ let $D_{n-1}(v)$ be the number of the neighbours of $v$ in $A_{n-1}$. A vertex $v\in A_{n-1}$ is *activated* in round $n$ if $Y_{v,n}<c_n-D_{n-1}(v)$. So a vertex with $i$ available neighbours is activated with probability
$$\pi_n(i)=\min(1,\max(0,c_n-i)).\tag{1.1}$$
Let $R_n$ be the set of the activated vertices, let $I_n$ be the set of the $v\in R_n$ without a neighbour in $R_n$, and let $A_n$ be the set of the $v\in A_{n-1}\setminus R_n$ without a neighbour in $I_n$. The vertices of $A_n$ are called *available* after round $n$. Put $I=I_1\cup\dots\cup I_J$ and $F=V\setminus I$.

*$I$ is independent.* Let $v\in I_n$ and $w\in I_m$ be adjacent, $m\le n$. The case $m=n$ is impossible because $w\in R_n$. If $m<n$, then $v\in A_{n-1}\subset A_m$ has no neighbour in $I_m$, a contradiction.

The vertices of $I$ get the colour $q+1$.

**Phase 2: greedy colouring of $F$ with forced colours.** For $v\in F$ let $D(v)$ be the number of its neighbours in $F$, and
$$U_v=1-(1-U'_v)^{1/\max(1,3D(v)-2)} .$$
So, given phase 1, the times $U_v$, $v\in F$, are independent, and $\mathbb P(U_v>t)=(1-t)^{\max(1,3D(v)-2)}$: vertices with many neighbours in $F$ tend to come first. The vertices of $F$ are treated in the order of the times $U_v$. If $v$ has no colour at its time, it gets the first colour in its order $\varsigma_v$ that does not occur at its neighbours. As soon as the neighbours of an uncoloured vertex show $q-1$ different colours, this vertex gets the last colour at once (*forced*). Section 4 gives the precise definition. For $J=0$ this is, up to a change of time, the rule of the paper on N193.

The idea is this. The known obstruction for the forced greedy rule with $k$ colours is that chains of forced colourings become supercritical. Phase 1 prefers vertices with few available neighbours, so it finds a denser independent set than a colour class of the greedy rule, and what remains is thin enough for $k-1$ colours. Phase 1 has finitely many rounds, so it leaves a branching structure with finitely many classes of directed edges.

## 2. Phase 1: the two sides of an edge

For a directed edge $(u,v)$ let $V(u,v)$ be the set of the vertices $w$ such that the path from $u$ to $w$ contains $v$. The sets $V(u,v)$ and $V(v,u)$ are disjoint, their union is $V$, and $V(u,v)=\{v\}\cup\bigcup_{w\sim v,\,w\ne u}V(v,w)$ is a disjoint union. Let $\mathcal L(u,v)$ be the $\sigma$-field of the labels in $V(u,v)$.

**Processes on one side.** For $0\le n\le J$ let $\mathcal P_n(u,v)$ be the process on $V(u,v)$ given by the rule of phase 1 with the following convention: in the rounds $1,\dots,n$ the vertex $u$ counts as an available neighbour of $v$ that is not activated; in the rounds $n+1,\dots,J$ the vertex $u$ does not count at all. For $1\le n\le J$ let $\mathcal P^*_n(u,v)$ be the same process, except that $u$ counts as activated in round $n$ (so $v\notin I_n$). These processes are functions of the labels in $V(u,v)$. We write $A_m^{uv},R_m^{uv},I_m^{uv}\subset V(u,v)$ for the sets of $\mathcal P_J(u,v)$. For $m\le n$ they are also the sets of $\mathcal P_n(u,v)$. For one of these processes $\mathcal P$ let $I[\mathcal P]$ be the union of its $J$ sets "$I_m$", and $F[\mathcal P]=V(u,v)\setminus I[\mathcal P]$.

**Lemma 1.** Let $(u,v)$ be a directed edge.

(a) Let $1\le n\le J$ and $u\in A_{n-1}\setminus R_n$. Then $A_m\cap V(u,v)=A_m^{uv}$, $R_m\cap V(u,v)=R_m^{uv}$ and $I_m\cap V(u,v)=I_m^{uv}$ for $1\le m\le n$.

(b) For $0\le n\le J$: $u,v\in A_n$ if and only if $v\in A_n^{uv}$ and $u\in A_n^{vu}$.

(c) Let $1\le n\le J$ and $u,v\in A_{n-1}$. Then $R_n\cap V(u,v)=R_n^{uv}$. If moreover $v\notin R_n$, then $I_n\cap V(u,v)=I_n^{uv}$. If moreover $u\notin I_n$, then also $A_n\cap V(u,v)=A_n^{uv}$.

*Proof.* The only neighbour of $u$ in $V(u,v)$ is $v$. (a) We have $u\in A_{m-1}\setminus R_m$ for all $m\le n$. Let $A_{m-1}\cap V(u,v)=A_{m-1}^{uv}$; this is true for $m=1$. In both processes $u$ counts as available at the beginning of round $m$, so all vertices of $V(u,v)$ have the same numbers of available neighbours, and the same vertices are activated. Since $u$ is not activated in round $m$, it is not in $I_m$, and the sets $I_m$ and $A_m$ agree in $V(u,v)$. Induction on $m$ gives (a).

(b) If $n\ge1$ and $u,v\in A_n$, then $u\in A_{n-1}\setminus R_n$, and (a) gives $v\in A_n^{uv}$; in the same way $u\in A_n^{vu}$. Conversely let $v\in A_n^{uv}$ and $u\in A_n^{vu}$. We show $u,v\in A_m$ by induction on $m\le n$. Let $u,v\in A_{m-1}$, $1\le m\le n$. By (a) for $m-1$ (nothing is needed for $m=1$) the sets $A_{m-1}$ agree on both sides with those of $\mathcal P_J(u,v)$ and $\mathcal P_J(v,u)$. So $u$ and $v$ have the same numbers of available neighbours there, and they are not activated in round $m$, because $v\in A_m^{uv}$ and $u\in A_m^{vu}$. So $u\in A_{m-1}\setminus R_m$, and (a) gives $A_m\cap V(u,v)=A_m^{uv}\ni v$. In the same way $u\in A_m$.

(c) By (a) for $n-1$, $A_{n-1}\cap V(u,v)=A_{n-1}^{uv}$. The numbers of available neighbours agree, and so do the sets of activated vertices. Only the vertex $v$ of $V(u,v)$ is adjacent to $u$. So if $v\notin R_n$, it plays no role for $I_n\cap V(u,v)$ whether $u$ is activated. If also $u\notin I_n$, then $u$ plays no role for $A_n\cap V(u,v)$. $\square$

**Classes.** For $v\in F$ let $\ell(v)=n$ if $v\in A_{n-1}\setminus A_n$, and $\ell(v)=J+1$ if $v\in A_J$. Let $u,v\in F$ be adjacent and $n=\min(\ell(u),\ell(v))$. If $n=J+1$, the directed edge $(u,v)$ has the class $\mathsf L$. If $n\le J$, then $u,v\in A_{n-1}$, and $(u,v)$ has the class

* $\mathsf a_n$, if $\ell(v)=n$ and $v\notin R_n$ (a neighbour of $v$ has joined $I$);
* $\mathsf b_n$, if $\ell(v)=n$, $v\in R_n$ and $u\notin R_n$;
* $\mathsf c_n$, if $u,v\in R_n$;
* $\mathsf d_n$, if $\ell(v)>n$ (so $\ell(u)=n$).

Every directed edge of $F$ has exactly one class. Let $\mathcal K_0$ be the set of these $4J+1$ classes. We put
$$\mathcal P^{\kappa}(u,v)=\mathcal P_n(u,v)\ \ (\kappa=\mathsf a_n,\mathsf b_n,\mathsf d_n),\qquad \mathcal P^{\mathsf c_n}(u,v)=\mathcal P^*_n(u,v),\qquad \mathcal P^{\mathsf L}(u,v)=\mathcal P_J(u,v),$$
and define events $V_\kappa(u,v)\in\mathcal L(u,v)$:

* $V_{\mathsf a_n}(u,v)$: $v\in A_{n-1}^{uv}\setminus R_n^{uv}$, and $v$ has a neighbour in $I_n^{uv}$;
* $V_{\mathsf b_n}(u,v)$: $v\in R_n^{uv}$, and $v$ has a neighbour in $R_n^{uv}$;
* $V_{\mathsf c_n}(u,v)$: $v\in R_n^{uv}$;
* $V_{\mathsf d_n}(u,v)$: $v\in A_n^{uv}$ and $v\notin I[\mathcal P_n(u,v)]$;
* $V_{\mathsf L}(u,v)$: $v\in A_J^{uv}$.

On $V_\kappa(u,v)$ we have $v\in F[\mathcal P^\kappa(u,v)]$.

**Lemma 2.** For every directed edge $(u,v)$ and every $\kappa\in\mathcal K_0$ there is an event $U_\kappa(u,v)\in\mathcal L(v,u)$ such that
$$\{u,v\in F,\ (u,v)\text{ has the class }\kappa\}=U_\kappa(u,v)\cap V_\kappa(u,v),$$
and on this event $F\cap V(u,v)=F[\mathcal P^\kappa(u,v)]$.

*Proof.* We put
$$\begin{aligned}
U_{\mathsf b_n}(u,v)&=\{u\in A^{vu}_{n-1}\setminus R^{vu}_n,\ u\notin I[\mathcal P_n(v,u)]\},\\
U_{\mathsf a_n}(u,v)&=U_{\mathsf b_n}(u,v)\cup\{u\in R_n^{vu},\ u\text{ has a neighbour in }R_n^{vu}\},\\
U_{\mathsf c_n}(u,v)&=\{u\in R_n^{vu}\},\qquad U_{\mathsf d_n}(u,v)=V_{\mathsf a_n}(v,u)\cup V_{\mathsf b_n}(v,u),\qquad U_{\mathsf L}(u,v)=\{u\in A_J^{vu}\}.
\end{aligned}$$
*Class $\mathsf L$.* By Lemma 1(b) both sides say that $u,v\in A_J$, and then $u,v\in F$. As $u\in A_J\subset A_{J-1}\setminus R_J$, Lemma 1(a) with $n=J$ gives the second claim.

*The other classes.* For $n\le J$ both sides imply $u,v\in A_{n-1}$ (for the right side by Lemma 1(b)). So we suppose $u,v\in A_{n-1}$. By Lemma 1(c) $R_n\cap V(u,v)=R_n^{uv}$ and $R_n\cap V(v,u)=R_n^{vu}$. We use the following remark.

(∗) Let $\mathcal P$ be $\mathcal P_n(u,v)$ or $\mathcal P_n^*(u,v)$, and suppose that the sets $I_n\cap V(u,v)$ and $A_n\cap V(u,v)$ are those of $\mathcal P$, and that $u\notin A_n$ or $v\notin A_n$. Then $I\cap V(u,v)=I[\mathcal P]$. Indeed, the sets of the rounds $m<n$ agree by Lemma 1(a). After round $n$ the vertex $u$ has no influence on $V(u,v)$: either $u$ is not available, as in $\mathcal P$, or its only neighbour $v$ in $V(u,v)$ is not available.

*$\kappa=\mathsf a_n$.* Both sides imply $v\notin R_n$, so $I_n\cap V(u,v)=I_n^{uv}$ by Lemma 1(c). Suppose first that $u,v\in F$ and that $(u,v)$ has the class $\mathsf a_n$. Then $v\in A_{n-1}\setminus(R_n\cup A_n)$ has a neighbour in $I_n$. It is not $u$, because $u\in F$. So $V_{\mathsf a_n}(u,v)$ occurs. If $u\notin R_n$, Lemma 1(c) for $(v,u)$ and (∗) for $(v,u)$ (we have $v\notin A_n$) give $I\cap V(v,u)=I[\mathcal P_n(v,u)]$; so $u\notin I[\mathcal P_n(v,u)]$, and $U_{\mathsf b_n}(u,v)$ occurs. If $u\in R_n$, then $u\notin I_n$ has a neighbour in $R_n$, and it is not $v$. So $U_{\mathsf a_n}(u,v)$ occurs. Conversely suppose that $U_{\mathsf a_n}(u,v)\cap V_{\mathsf a_n}(u,v)$ occurs. Then $v\notin R_n$ has a neighbour in $I_n$. So $v\in F$ and $\ell(v)=n$. If $u\notin R_n$, then as before $I\cap V(v,u)=I[\mathcal P_n(v,u)]$, and $u\in F$. If $u\in R_n$ has a neighbour in $R_n$, then $u\notin I$. So $(u,v)$ has the class $\mathsf a_n$. On this event $v\notin R_n$ and $u\notin I_n$. Lemma 1(c) and (∗) give $I\cap V(u,v)=I[\mathcal P_n(u,v)]$.

*$\kappa=\mathsf b_n$.* Both sides imply $v\in R_n$, $u\notin R_n$ and that $v$ has a neighbour in $R_n$; since $u\notin R_n$, this neighbour lies in $V(u,v)$. So $v\notin I_n$, $v\in F$, $\ell(v)=n$. Neither the passive vertex $u$ of $\mathcal P_n(u,v)$ nor the real vertex $u$ is in $R_n$ or $I_n$. So the sets $I_n$ and $A_n$ in $V(u,v)$ are those of $\mathcal P_n(u,v)$, and (∗) gives the second claim. In $V(v,u)$ only $u$ is adjacent to $v$, $u\notin R_n$ and $v\notin I_n$; so the sets $I_n$ and $A_n$ in $V(v,u)$ are those of $\mathcal P_n(v,u)$, and $I\cap V(v,u)=I[\mathcal P_n(v,u)]$ by (∗). So $u\in F$ if and only if $u\notin I[\mathcal P_n(v,u)]$.

*$\kappa=\mathsf c_n$.* Both sides say that $u,v\in R_n$; then $u,v\in F$. In $V(u,v)$ the sets $I_n$ and $A_n$ are those of $\mathcal P_n^*(u,v)$, since $u\in R_n\setminus I_n$. Now use (∗).

*$\kappa=\mathsf d_n$.* Suppose that $u,v\in F$ and $\ell(u)=n<\ell(v)$. So $v\in A_n$, $v\notin R_n$. If $u\notin R_n$, then $u\in A_{n-1}\setminus A_n$ has a neighbour in $I_n$. It is not $v$, and $I_n\cap V(v,u)=I_n^{vu}$ by Lemma 1(c). So $V_{\mathsf a_n}(v,u)$ occurs. If $u\in R_n$, then $u\notin I_n$ has a neighbour in $R_n$, which is not $v$. So $V_{\mathsf b_n}(v,u)$ occurs. Since $v\notin R_n$ and $u\notin I_n$, Lemma 1(c) gives $v\in A_n^{uv}$, and (∗) (with $u\notin A_n$) gives $I\cap V(u,v)=I[\mathcal P_n(u,v)]$, which is the second claim, and $v\notin I[\mathcal P_n(u,v)]$. Conversely suppose that $U_{\mathsf d_n}(u,v)\cap V_{\mathsf d_n}(u,v)$ occurs. Then $v\in A_n^{uv}$, so $v\notin R_n^{uv}$ and $v\notin R_n$. On $V_{\mathsf a_n}(v,u)$ we have $u\notin R_n$, and $u$ has a neighbour in $I_n^{vu}=I_n\cap V(v,u)$; on $V_{\mathsf b_n}(v,u)$ we have $u\in R_n$, and $u$ has a neighbour in $R_n$. In both cases $u\in F$ and $\ell(u)=n$. By Lemma 1(c) $A_n\cap V(u,v)=A_n^{uv}\ni v$, so $\ell(v)>n$, and by (∗) $v\notin I$. $\square$

*The same statements inside a process on one side.* Let $w\sim v$, $w\ne u$, and let $\mathcal P$ be one of the processes $\mathcal P^\kappa(u,v)$. For the directed edge $(v,w)$ Lemmas 1 and 2 hold with $\mathcal P$ in place of the process on $V$, with the same proof; the side of $v$ is now $V(u,v)\setminus V(v,w)$, together with the convention on $u$. In particular, if $v,w\in F[\mathcal P]$, then $(v,w)$ has a class $\lambda$ with respect to $\mathcal P$, the event $V_\lambda(v,w)\in\mathcal L(v,w)$ occurs, and $F[\mathcal P]\cap V(v,w)=F[\mathcal P^\lambda(v,w)]$.

**The numbers of phase 1.** Let $p_0(d)=1$, $p_0(i)=0$ for $1\le i<d$. For $n=1,\dots,J$ let $P_{n-1}=\sum_ip_{n-1}(i)$, $l_n(i)=p_{n-1}(i)/P_{n-1}$ (all sums over $1\le i\le d$) and
$$\alpha_n=\sum_il_n(i)\pi_n(i),\qquad \gamma_n=\sum_il_n(i)\pi_n(i)(1-\alpha_n)^{i-1},\qquad \beta_n=\alpha_n-\gamma_n,\tag{2.1}$$
$$\sigma_n=\sum_il_n(i)(1-\pi_n(i))(1-\gamma_n)^{i-1},\qquad \delta_n=1-\alpha_n-\sigma_n,\tag{2.2}$$
$$p_n(k)=\sum_{i=k}^dp_{n-1}(i)(1-\pi_n(i))\binom{i-1}{k-1}\sigma_n^{k-1}(\beta_n+\delta_n)^{i-k}.\tag{2.3}$$
(We have $\sigma_n+\beta_n+\delta_n=1-\gamma_n$, so $P_n=\sum_kp_n(k)=P_{n-1}\sigma_n$. We assume that all $\sigma_n$ are positive; then all $P_n$ are positive.) Lemma 3 shows their meaning: $p_n(i)$ is the probability that $v\in A_n^{uv}$ and that $v$ has $i$ available neighbours after round $n$, with $u$ included; and if $v$ and its neighbour $w$ are available before round $n$ and $v$ is not activated, then $w$ joins $I_n$ with probability $\gamma_n$, is activated but blocked with probability $\beta_n$, is not activated and leaves with probability $\delta_n$, and stays available with probability $\sigma_n$.

## 3. The generating functions

For $y\in[0,1]^{\mathcal K_0}$ and numbers $\varphi_1,\dots,\varphi_J\in[0,1]$ let
$$e_n=\delta_ny_{\mathsf a_n}+\beta_ny_{\mathsf b_n},\quad h_n=1-\varphi_n+\varphi_ny_{\mathsf d_n},\quad s_n=\sigma_nh_n+e_n,\quad m_n=\sigma_nh_n+\delta_ny_{\mathsf a_n},\quad z_n=\alpha_ny_{\mathsf c_n},\tag{3.1}$$
$$W_0=p_0,\qquad W_n(k)=\sum_{i=k}^dW_{n-1}(i)(1-\pi_n(i))\binom{i-1}{k-1}\sigma_n^{k-1}e_n^{i-k}\qquad(1\le k\le d),\tag{3.2}$$
$$\begin{aligned}B_J(i)&=y_{\mathsf L}^i,\\ B_{n-1}(i)&=\pi_n(i)\bigl[(m_n+z_n)^i-m_n^i\bigr]+(1-\pi_n(i))\Bigl[(s_n+\gamma_n)^i-s_n^i+\sum_{k=0}^i\binom ik\sigma_n^ke_n^{i-k}B_n(k)\Bigr]\end{aligned}\qquad(0\le i\le d),\tag{3.3}$$
$$\begin{aligned}
H_{\mathsf a_n}(y)&=\sum_iW_{n-1}(i)(1-\pi_n(i))\bigl[(s_n+\gamma_n)^{i-1}-s_n^{i-1}\bigr],&
H_{\mathsf b_n}(y)&=\sum_iW_{n-1}(i)\pi_n(i)\bigl[(m_n+z_n)^{i-1}-m_n^{i-1}\bigr],\\
H_{\mathsf c_n}(y)&=\sum_iW_{n-1}(i)\pi_n(i)(m_n+z_n)^{i-1},&
H_{\mathsf d_n}(y)&=\sum_iW_n(i)B_n(i-1),\qquad H_{\mathsf L}(y)=\sum_iW_J(i)y_{\mathsf L}^{i-1}.
\end{aligned}\tag{3.4}$$
For $y=1$ all $h_n$ are $1$, so $H_\kappa(1)$ does not depend on the $\varphi_n$, and we fix $\varphi_n=H_{\mathsf d_n}(1)/P_n$. These are polynomials in $y$ with nonnegative coefficients. Let $\mathcal K$ be the set of the $\kappa\in\mathcal K_0$ with $H_\kappa(1)>0$, and $\Phi_\kappa=H_\kappa/H_\kappa(1)$ for $\kappa\in\mathcal K$. By Lemma 3 a class $\kappa\notin\mathcal K$ has probability zero. Then the coefficient of $y_\kappa$ in (3.1) is zero ($\delta_n$, $\beta_n$, $\alpha_n$ or $\varphi_n$), so $y_\kappa$ does not occur.

**Lemma 3.** Let $(u,v)$ be a directed edge, $N'=\{w\sim v:w\ne u\}$ and $\kappa\in\mathcal K_0$.

(a) $\mathbb P(V_\kappa(u,v))=H_\kappa(1)$, $\mathbb P(v\in A_n^{uv})=P_n$, and $\varphi_n=\mathbb P(v\notin I[\mathcal P_n(u,v)]\mid v\in A_n^{uv})$.

(b) Let $\kappa\in\mathcal K$. On $V_\kappa(u,v)$ let $\lambda(w)$, for $w\in N'\cap F[\mathcal P^\kappa(u,v)]$, be the class of $(v,w)$ with respect to $\mathcal P^\kappa(u,v)$, and $\lambda(w)=\varnothing$ for $w\in N'\cap I[\mathcal P^\kappa(u,v)]$. Under $\mathbb P(\,\cdot\mid V_\kappa(u,v))$ and given $(\lambda(w))_{w\in N'}$, the labels in the branches $V(v,w)$, $w\in N'$, $\lambda(w)\ne\varnothing$, are independent of each other and of $(U'_v,\varsigma_v)$, and the labels in $V(v,w)$ have the law $\mathbb P(\,\cdot\mid V_{\lambda(w)}(v,w))$. Moreover
$$\mathbb E\Bigl[\prod_{w\in N',\,\lambda(w)\ne\varnothing}y_{\lambda(w)}\Bigm|V_\kappa(u,v)\Bigr]=\Phi_\kappa(y).\tag{3.5}$$

*Proof.* For every $w\in N'$ and $\lambda\in\mathcal K_0$ let $\psi_{\lambda,w}\ge0$ be a bounded $\mathcal L(v,w)$-measurable variable on $V_\lambda(v,w)$. We compute $\mathbb E\bigl[\mathbf 1_{V_\kappa(u,v)}\prod_{w:\lambda(w)\ne\varnothing}\psi_{\lambda(w),w}\bigr]$. All steps below use only the conditional expectations $\bar\psi_{\lambda,w}=\mathbb E[\psi_{\lambda,w}\mid V_\lambda(v,w)]$, separately for every pattern $(\lambda(w))_w$; this proves the independence in (b). To keep the formulas short we write them for the case that $\bar\psi_{\lambda,w}=y_\lambda$ does not depend on $w$. The proof is by induction on the rounds, for all directed edges at the same time.

*Step 1: $v$ stays available.* Consider $\mathcal P_J(u,v)$. By Lemma 1(a) for the edges $(v,w)$, as long as $v$ is available and not activated, the process in $V(v,w)$ is $\mathcal P_J(v,w)$; so these processes are independent for different $w$, and independent of the variables $Y_{v,m}$. For $S\subset N'$ let $E_n(S)$ be the event that $v\in A_n^{uv}$ and that $S$ is the set of the $w\in N'$ that are available after round $n$. On $E_n(S)$ every $w\in N'\setminus S$ has left in some round $m\le n$ without joining $I$, while $v$ was available and not activated. So $(v,w)$ has the class $\mathsf a_m$ or $\mathsf b_m$, and this is decided in round $m$. We claim: if $|S|=i-1$ and $\chi_w$, $w\in S$, are bounded $\mathcal L(v,w)$-measurable variables, then
$$\mathbb E\Bigl[\mathbf 1_{E_n(S)}\prod_{w\in N'\setminus S}\psi_{\lambda(w),w}\prod_{w\in S}\chi_w\Bigr]=\binom{d-1}{i-1}^{-1}W_n(i)\prod_{w\in S}\mathbb E[\chi_w\mid w\in A_n^{vw}].\tag{3.6}$$
For $n=0$ this is clear, since $E_0(S)$ is empty unless $S=N'$. Let (3.6) hold for $n-1$ and for all directed edges. With $\psi=\chi=1$ and $y=1$ it says that $p_{n-1}(i)$ has the meaning stated after (2.3), so $\mathbb P(w\in A_{n-1}^{vw})=P_{n-1}$, and given $w\in A_{n-1}^{vw}$ the number of available neighbours of $w$ (with $v$) has the law $l_n$; given this number and the set of available neighbours $x\ne v$ of $w$, the branches $V(w,x)$ are independent, each with its law given $x\in A_{n-1}^{wx}$. So under $\mathbb P(\,\cdot\mid w\in A_{n-1}^{vw})$ there are four disjoint possibilities in round $n$ of $\mathcal P_J(v,w)$:

* (J) $w\in I_n^{vw}$: $w$ is activated, none of its available neighbours $x\ne v$ is. The probability is $\gamma_n$, because each $x$ is activated with probability $\alpha_n$, independently (by Lemma 1(c) it is activated if and only if $x\in R_n^{wx}$).
* (B) $w\in R_n^{vw}\setminus I_n^{vw}$, probability $\beta_n=\alpha_n-\gamma_n$. This is the event $V_{\mathsf b_n}(v,w)$.
* (S) $w\in A_n^{vw}$: $w$ is not activated, and no $x$ joins $I$. If $w$ is not activated, then $x$ joins if and only if $x\in I_n^{wx}$ (Lemma 1(a)), which has the probability $\gamma_n$. So the probability of (S) is $\sigma_n$.
* (D) $w$ is not activated and has a neighbour in $I_n^{vw}$. This is $V_{\mathsf a_n}(v,w)$, and its probability is $1-\alpha_n-\sigma_n=\delta_n$.

Now $E_n(S)$ is the disjoint union, over $S'\supset S$, of the events that $E_{n-1}(S')$ occurs, $v$ is not activated in round $n$, all $w\in S$ are in the case (S), and all $w\in S'\setminus S$ in the cases (B) or (D). Let $|S'|=i'-1$. The variable $Y_{v,n}$ is independent of everything before; $v$ is not activated with probability $1-\pi_n(i')$. We use (3.6) for $n-1$, $S'$, with the variables $\chi_w\mathbf 1_{(\mathrm S)}$ for $w\in S$ and $\psi_{\mathsf b_n,w}\mathbf 1_{(\mathrm B)}+\psi_{\mathsf a_n,w}\mathbf 1_{(\mathrm D)}$ for $w\in S'\setminus S$. Their conditional expectations given $w\in A_{n-1}^{vw}$ are $\sigma_n\mathbb E[\chi_w\mid w\in A_n^{vw}]$ and $\beta_ny_{\mathsf b_n}+\delta_ny_{\mathsf a_n}=e_n$. There are $\binom{d-i}{i'-i}$ sets $S'$ with $i'-1$ elements, and $\binom{d-i}{i'-i}\binom{d-1}{i'-1}^{-1}=\binom{i'-1}{i-1}\binom{d-1}{i-1}^{-1}$. The sum over $S'$ is the right side of (3.6), by (3.2).

*Step 2: after $u$ has gone.* Let $0\le n\le J$ and $S\subset N'$, $|S|=i$. Suppose that the branches $V(v,w)$, $w\in S$, are independent with their laws given $w\in A_n^{vw}$, and that the variables $Y_{v,m}$, $m>n$, are independent of them. We run the rounds $n+1,\dots,J$, where $v$ is available after round $n$, $S$ is the set of its available neighbours, and $u$ does not count. Let $B'_n(i)$ be the expectation of $\mathbf 1\{v\notin I\}\prod\psi_{\lambda(w),w}$, where the product is over the $w\in S$ that do not join $I$. We claim $B'_n(i)=B_n(i)$ if $\varphi_n$ is replaced by $\varphi'_n:=\mathbb P(w\notin I[\mathcal P_n(v,w)]\mid w\in A_n^{vw})$ in (3.1). For $n=J$ all $(v,w)$, $w\in S$, have the class $\mathsf L$, and $V_{\mathsf L}(v,w)=\{w\in A_J^{vw}\}$; so $B'_J(i)=y_{\mathsf L}^i$. Let the claim hold for $n$, and consider round $n$ starting from $i$ available neighbours.

First let $v$ be activated in round $n$; the probability is $\pi_n(i)$. If no $w\in S$ is activated, then $v$ joins $I$, and the contribution is $0$. Otherwise $v\in F$ leaves in round $n$. Every $w\in S$ is activated with probability $\alpha_n$; then $(v,w)$ has the class $\mathsf c_n$, and $V_{\mathsf c_n}(v,w)=\{w\in R_n^{vw}\}$, so this contributes the factor $\alpha_ny_{\mathsf c_n}=z_n$. Or $w$ is in the case (D), and $(v,w)$ has the class $\mathsf a_n$: factor $\delta_ny_{\mathsf a_n}$. Or $w$ is in the case (S). Since $v$ is not available after round $n$, the process in $V(v,w)$ is $\mathcal P_n(v,w)$. With conditional probability $1-\varphi'_n$ the vertex $w$ joins $I$ later; then there is no factor. With conditional probability $\varphi'_n$ we have $w\in F$, and $(v,w)$ has the class $\mathsf d_n$, with $V_{\mathsf d_n}(v,w)=\{w\in A_n^{vw},w\notin I[\mathcal P_n(v,w)]\}$. So the case (S) gives the factor $\sigma_nh_n$. (Here the cases (J) and (B) together are "$w$ activated".) The sum over all patterns with at least one activated $w$ is $(m_n+z_n)^i-m_n^i$.

Now let $v$ not be activated. In the case (J) $w$ joins $I$: factor $\gamma_n$. The cases (B) and (D) give together $e_n$. If at least one $w$ is in the case (J), then $v\in F$ leaves in round $n$, and the case (S) gives $\sigma_nh_n$ as before. The sum is $(\gamma_n+s_n)^i-s_n^i$. If no $w$ is in the case (J), then $v$ stays available, and the set of the $w$ in the case (S) is the new set of available neighbours. The sum is $\sum_k\binom ik\sigma_n^ke_n^{i-k}B'_n(k)$. This is (3.3) for $B_{n-1}(i)$.

*Step 3: the classes.* The event $V_{\mathsf d_n}(u,v)$ is: some $E_n(S)$ occurs, and $v\notin I$ after $u$ has gone. By (3.6) and Step 2 its contribution is $\sum_iW_n(i)B_n(i-1)=H_{\mathsf d_n}(y)$. With $\psi=1$ this gives $\mathbb P(V_{\mathsf d_n}(u,v))=H_{\mathsf d_n}(1)$. Hence $\varphi'_n=H_{\mathsf d_n}(1)/P_n=\varphi_n$. The event $V_{\mathsf a_n}(u,v)$ is: some $E_{n-1}(S')$ occurs, $v$ is not activated in round $n$, and at least one $w\in S'$ is in the case (J). With the factors of Step 2 we obtain $H_{\mathsf a_n}(y)$. The event $V_{\mathsf b_n}(u,v)$ is: some $E_{n-1}(S')$ occurs, and $v$ and at least one $w\in S'$ are activated; this gives $H_{\mathsf b_n}(y)$. In $\mathcal P_n^*(u,v)$ the vertex $u$ is activated in round $n$. So $V_{\mathsf c_n}(u,v)$ is the event that some $E_{n-1}(S')$ occurs and $v$ is activated, without a condition on $S'$. This gives $H_{\mathsf c_n}(y)$. Finally $V_{\mathsf L}(u,v)$ gives $H_{\mathsf L}(y)$. $\square$

## 4. The messages

**A local rule.** A *signal* is a pair $(t,c)\in(0,1)\times[q]$, with the time $t$ and the colour $c$. For a finite set $E$ of signals with pairwise different times let $N_E(t)$ be the set of the colours of the signals with times at most $t$, and let $t_E$ be the smallest $t$ with $|N_E(t)|\ge q-1$ ($t_E=\infty$ if there is none). For $U\in(0,1)$ different from all times in $E$ and an order $\varsigma$ of $[q]$ let $\Psi(U,\varsigma;E)=(\tau,c)$ with $\tau=\min(U,t_E)$, where $c$ is the first colour of $\varsigma$ outside $N_E(U)$ if $U<t_E$, and the only colour outside $N_E(t_E)$ if $t_E<U$. Then

* (R1) $c\notin N_E(\tau)$ and $\tau\le U$.
* (R2) Let $E$ and $E'$ contain the same signals with times at most $t$. If one of $\Psi(U,\varsigma;E)$, $\Psi(U,\varsigma;E')$ has a time at most $t$, then they are equal.
* (R3) If a permutation $\rho$ of $[q]$ is applied to all colours in $E$ and in $\varsigma$, then the time of $\Psi(U,\varsigma;E)$ does not change and $\rho$ is applied to its colour.

(R1) and (R3) are clear. For (R2) let $\min(U,t_E)\le t$. The sets $N_E(s)$ and $N_{E'}(s)$ agree for $s\le t$. If $t_E<U$, then $t_{E'}=t_E$ and the colours agree. If $U<t_E$, then $|N_{E'}(U)|\le q-2$, so $U<t_{E'}$, and the colours agree.

**Messages.** We remove a null set and assume that the $U_v$, $v\in F$, lie in $(0,1)$ and are pairwise different. For adjacent $u,v\in F$ let $Z_0(u,v)=\varnothing$ and
$$Z_n(u,v)=\Psi\bigl(U_v,\varsigma_v;\{Z_{n-1}(v,w):w\in F,\ w\sim v,\ w\ne u\}\bigr)\qquad(n\ge1),$$
where the messages $\varnothing$ are omitted. By induction, for $n\ge1$ the message $Z_n(u,v)$ is a signal whose time is at most $U_v$ and is one of the numbers $U_w$, $w\in F\cap V(u,v)$. So the times are pairwise different, as required. We put $\mathrm{time}(\varnothing)=\infty$.

Let $\kappa\in\mathcal K$. On $V_\kappa(u,v)$ we define $Z_n^\kappa(u,v)$ in the same way, with the set $F[\mathcal P^\kappa(u,v)]$ in place of $F\cap V(u,v)$; here $D(v)$ is $1$ plus the number of the neighbours of $v$ in $F[\mathcal P^\kappa(u,v)]$, and for the other vertices of $F[\mathcal P^\kappa(u,v)]$ the number $D$ is the number of neighbours in this set. So $Z^\kappa_n(u,v)$ is $\mathcal L(u,v)$-measurable. By Lemma 2, $Z_n(u,v)=Z_n^\kappa(u,v)$ if $u,v\in F$ and $(u,v)$ has the class $\kappa$. Since $U_\kappa(u,v)\in\mathcal L(v,u)$ is independent of $\mathcal L(u,v)$, the law of the sequence $(Z_n(u,v))_n$ given that $(u,v)$ is an edge of $F$ of class $\kappa$ is the law of $(Z_n^\kappa(u,v))_n$ under $\mathbb P(\,\cdot\mid V_\kappa(u,v))$. It does not depend on $(u,v)$. By the last remark after Lemma 2
$$Z_n^\kappa(u,v)=\Psi\bigl(U_v,\varsigma_v;\{Z_{n-1}^{\lambda(w)}(v,w):w\in N',\ \lambda(w)\ne\varnothing\}\bigr),$$
and by Lemma 3(b), given $V_\kappa(u,v)$ and the classes $\lambda(w)$, the sequences $(Z_n^{\lambda(w)}(v,w))_n$ are independent of each other and of $(U'_v,\varsigma_v)$, with laws that depend only on $\lambda(w)$. Given the classes, $D(v)-1$ is the number of the $w$ with $\lambda(w)\ne\varnothing$.

**The map $G$.** Let $\vartheta(t)=(1-t)^3$. For $x\in[0,1]^{\mathcal K}$, $0\le t<1$ and $\kappa\in\mathcal K$ let
$$G_\kappa(x,t)=(1-t)\sum_{j=2}^q(-1)^j(j-1)\binom qj\,\Phi_\kappa\bigl(y^{(j)}\bigr),\qquad y^{(j)}_\lambda=\vartheta(t)\Bigl(1-\frac jq(1-x_\lambda)\Bigr).\tag{4.1}$$

**Lemma 4.** (a) Let $\kappa\in\mathcal K$, and let the classes $\lambda(w)$ be distributed as in Lemma 3(b). Given the classes let every $w\in N'$ with $\lambda(w)\ne\varnothing$ independently show no colour with probability $x_{\lambda(w)}$ and each colour $c\in[q]$ with probability $(1-x_{\lambda(w)})/q$. Let $N$ be the set of the colours shown, $N^{(w)}$ the set of the colours shown by the vertices other than $w$, and $m$ the number of the $w$ with $\lambda(w)\ne\varnothing$. Then
$$G_\kappa(x,t)=\mathbb E\bigl[(1-t)\vartheta(t)^m\,\mathbf 1\{|N|\le q-2\}\bigr],\tag{4.2}$$
$$M_{\kappa\lambda}(x,t):=\frac{\partial G_\kappa}{\partial x_\lambda}(x,t)=\mathbb E\Bigl[\sum_{w:\lambda(w)=\lambda}(1-t)\vartheta(t)^m\cdot\frac2q\,\mathbf 1\{|N^{(w)}|=q-2\}\Bigr]\ge0 .\tag{4.3}$$
In particular $0\le G\le1$, $G$ is nondecreasing in $x$ and nonincreasing in $t$, and $G_\kappa(x,t)>0$.

(b) Let $x_{n,\kappa}(t)=\mathbb P(\mathrm{time}(Z_n^\kappa(u,v))>t\mid V_\kappa(u,v))$. Then $x_0=1$ and $x_n(t)=G(x_{n-1}(t),t)$ for $n\ge1$. Given $V_\kappa(u,v)$ and the time of $Z_n^\kappa(u,v)$, $n\ge1$, its colour is uniform on $[q]$.

*Proof.* (a) For $N\subset[q]$ we have
$$\mathbf 1\{|N|\le q-2\}=\sum_{j=2}^q(-1)^j(j-1)\,\#\{A\subset[q]:|A|=j,\ A\cap N=\emptyset\}.$$
Indeed, let $a=q-|N|$. The right side is $\sum_{j=2}^a(-1)^j(j-1)\binom aj$. It is an empty sum for $a\le1$. For $a\ge2$ we have $\sum_{j=0}^a(-1)^j(j-1)\binom aj=0$, and the terms with $j=0$ and $j=1$ are $-1$ and $0$; so the sum is $1$. Given the classes, a set $A$ of $j$ colours satisfies $A\cap N=\emptyset$ with probability $\prod_w(1-\frac jq(1-x_{\lambda(w)}))$. So (4.2) follows from (3.5). Given the classes, the probability of $|N|\le q-2$ is an affine function of the parameter $x_{\lambda(w)}$ of each single $w$. Its derivative is the probability of this event if $w$ shows no colour minus the probability if $w$ shows a uniform colour, that is, the probability that $|N^{(w)}|=q-2$ and that a uniform colour is not in $N^{(w)}$. This gives (4.3). The monotonicity is clear from (4.2), (4.3). If all $w$ show the same colour, then $|N|\le1\le q-2$; so $G_\kappa>0$.

(b) If a permutation $\rho$ is applied to all orders $\varsigma_w$, then the law of the labels and the events $V_\kappa$ do not change. By (R3) and induction the time of $Z_n^\kappa(u,v)$ does not change, and $\rho$ is applied to its colour. This proves the last claim. The time of $Z_n^\kappa(u,v)$ is larger than $t$ if and only if $U_v>t$ and the messages $Z_{n-1}^{\lambda(w)}(v,w)$ with times at most $t$ show at most $q-2$ colours. Given the classes, $\mathbb P(U_v>t)=(1-t)^{3(m+1)-2}=(1-t)\vartheta(t)^m$. So the recursion follows from (4.2). $\square$

By induction $x_n(t)\le x_{n-1}(t)$, and every solution $z\in[0,1]^{\mathcal K}$ of $z=G(z,t)$, and more generally every $z$ with $z\le G(z,t)$, satisfies $z\le x_n(t)$ for all $n$. So $x_n(t)$ decreases to the largest solution $x(t)$ of $x=G(x,t)$.

## 5. Convergence

In this section (C) holds. $|\cdot|$ is the maximum norm on $\mathbb R^{\mathcal K}$.

**Lemma 5.** The function $x$ is continuous on $[0,1)$. For every $T<1$ we have $x_n\to x$ uniformly on $[0,T]$, and there is $L\ge1$ with $|x_n(t)-x_n(s)|\le L|t-s|$ for all $n$ and $s,t\in[0,T]$.

*Proof.* The functions $x_{n,\kappa}$ are polynomials in $t$ and nonincreasing. So $x=\inf_nx_n$ is nonincreasing and upper semicontinuous, hence continuous from the left. Let $0\le t_0<1$, let $v$ be as in (C) for $t_0$, and let $\eta<1$ with $M(x(t_0),t_0)v\le\eta v$. All components of $x(t_0)=G(x(t_0),t_0)$ are positive. For small $\varepsilon>0$ let $z=x(t_0)-\varepsilon v\in(0,1]^{\mathcal K}$. Then
$$G(z,t_0)=x(t_0)-\varepsilon M(x(t_0),t_0)v+O(\varepsilon^2)\ge z+\varepsilon(1-\eta)v-O(\varepsilon^2),$$
which is larger than $z$ in all components if $\varepsilon$ is small. For such $\varepsilon$ we have $G(z,t)\ge z$ for all $t$ in an interval $[t_0,t_0+\tau]$, $\tau>0$, and so $x(t)\ge z=x(t_0)-\varepsilon v$ there. So $x$ is continuous from the right. By Dini's theorem $x_n\to x$ uniformly on $[0,T]$.

For the last claim we first choose vectors that work on small intervals. For $s\in[0,T]$ let $v^{(s)}$ be as in (C) for $t=s$, normalized such that its smallest component is $1$, and let $\eta_s<1$ with $M(x(s),s)v^{(s)}\le\eta_sv^{(s)}$. By the continuity of $M$ and $x$ and the uniform convergence there are $\varepsilon_s>0$ and $n_s$ such that the matrix with the entries $\sup\{M_{\kappa\lambda}(x_j(s'),s'):s'\in[0,T],|s'-s|\le\varepsilon_s,j\ge n_s\}$ maps $v^{(s)}$ to a vector $\le\frac{1+\eta_s}2v^{(s)}$. Finitely many intervals $(s-\varepsilon_s/2,s+\varepsilon_s/2)$ cover $[0,T]$. So there are $h_0>0$, $n_*$, $\eta<1$ and $R<\infty$ and finitely many vectors $v^{(1)},\dots,v^{(K)}$ with smallest component $1$ and largest component at most $R$ such that the following holds:

(5.1) for every interval $\mathcal I\subset[0,T]$ of length at most $h_0$ there is $v=v^{(i)}$ such that the matrix with the entries $\sup\{M_{\kappa\lambda}(x_j(s),s):s\in\mathcal I,j\ge n_*\}$ maps $v$ to a vector $\le\eta v$.

Let $\|x\|_v=\max_\kappa|x_\kappa|/v_\kappa$. Then $\|x\|_v\le|x|\le R\|x\|_v$. We have $x_n'(t)=\partial_tG(x_{n-1}(t),t)+M(x_{n-1}(t),t)x_{n-1}'(t)$. Let $C_0$ be the maximum of $|\partial_tG|$ on $[0,1]^{\mathcal K}\times[0,T]$. For $t\in[0,T]$ and $v$ as in (5.1) for an interval that contains $t$ we get $\|x_n'(t)\|_v\le C_0+\eta\|x_{n-1}'(t)\|_v$ for $n>n_*$. So $|x_n'(t)|$ is bounded uniformly in $n$ and $t\in[0,T]$. $\square$

For $\kappa\in\mathcal K$, $n\ge0$, $0\le t<1$ let
$$\rho_{n,\kappa}(t)=\mathbb E\bigl[\mathbf 1\{\mathrm{time}(Z)\le t,Z\ne Z'\}+\mathbf 1\{\mathrm{time}(Z')\le t,Z\ne Z'\}\bigm|V_\kappa(u,v)\bigr],\quad Z=Z_n^\kappa(u,v),\ Z'=Z_{n+1}^\kappa(u,v).$$

**Lemma 6.** Let $T<1$, and let $L$ be as in Lemma 5. There is $K_1$ such that for $n\ge1$, $0\le t_0<t_1\le T$ and $\kappa\in\mathcal K$
$$\rho_{n,\kappa}(t_1)\le\sum_\lambda\overline M_{\kappa\lambda}\,\rho_{n-1,\lambda}(t_1)+K_1|\rho_{n-1}(t_0)|+K_1(t_1-t_0)|\rho_{n-1}(t_1)|+K_1|\rho_{n-1}(t_1)|^2,\tag{5.2}$$
where $\overline M_{\kappa\lambda}$ is the maximum of $M_{\kappa\lambda}(x_j(s),s)$ over $s\in[t_0,t_1]$ and $j\in\{n-1,n\}$.

*Proof.* We work under $\mathbb P(\,\cdot\mid V_\kappa(u,v))$. Let $w_1,\dots,w_m$ be the $w\in N'$ with $\lambda(w)\ne\varnothing$, $m\le d-1$, and $\lambda_i=\lambda(w_i)$. Let $A_i=Z^{\lambda_i}_{n-1}(v,w_i)$, $B_i=Z_n^{\lambda_i}(v,w_i)$, $A=\Psi(U_v,\varsigma_v;\{A_i\})=Z_n^\kappa(u,v)$, $B=\Psi(U_v,\varsigma_v;\{B_i\})=Z^\kappa_{n+1}(u,v)$, and let $X\in\{0,1,2\}$ be the sum of the two indicators for $Z=A$, $Z'=B$, $t=t_1$. So $\rho_{n,\kappa}(t_1)=\mathbb E X$. Given the classes, the pairs $(A_i,B_i)$ are independent of each other and of $(U_v,\varsigma_v)$. Let $D_i=\min(\mathrm{time}(A_i),\mathrm{time}(B_i))$ if $A_i\ne B_i$, and $D_i=\infty$ otherwise. Given the classes, $\mathbb P(D_i\le t)\le\rho_{n-1,\lambda_i}(t)$.

*Case 0: $D_i>t_1$ for all $i$.* The sets $\{A_i\}$ and $\{B_i\}$ contain the same signals with times at most $t_1$. By (R2), $X=0$.

*Case 1: $D_i\le t_1$ for exactly one $i$.* The part with $D_i\le t_0$ contributes at most $2(d-1)|\rho_{n-1}(t_0)|$. Let $s=D_i\in(t_0,t_1]$. For $j\ne i$ either $A_j=B_j$, or both times are larger than $t_1$. For $r\le t_1$ let $N(r)$ be the set of the colours of those $A_j$, $j\ne i$, whose times are at most $r$; it does not change if we replace $A_j$ by $B_j$. Let $Q_i$ be the event that $U_v\in(s,t_1]$ or $\mathrm{time}(A_j)\in(s,t_1]$ for some $j\ne i$. Given the classes, $U_v$ has a density at most $3d$. So by Lemma 5 the conditional probability of $Q_i$, given the classes and $(A_i,B_i)$, is at most $(3d+dL)(t_1-t_0)$. The part of $Q_i$ contributes at most $2(d-1)(3d+dL)(t_1-t_0)|\rho_{n-1}(t_1)|$.

Suppose that $Q_i$ does not occur. The number $s$ is the time of a message from the branch $V(v,w_i)$, so it is one of the $U_w$, $w\in V(v,w_i)$. Hence $s\ne U_v$ and $s\ne\mathrm{time}(A_j)$ for $j\ne i$. So $N$ is constant on $[s,t_1]$, and $U_v<s$ or $U_v>t_1$. The times of $A_i$ and $B_i$ are at least $s$. If $U_v<s$, or if $|N(s)|\ge q-1$ (then $|N(r)|\ge q-1$ for some $r<s$), then $A$ and $B$ have times less than $s$, and the sets $\{A_j\}$ and $\{B_j\}$ contain the same signals with times less than $s$; so $A=B$ by (R2), and $X=0$. If $U_v>t_1$ and $|N(s)|\le q-2$, then $\mathrm{time}(A)\le t_1$ if and only if $\mathrm{time}(A_i)\le t_1$, $|N(s)|=q-2$ and the colour of $A_i$ is not in $N(s)$; the same is true for $B$ and $B_i$. So $X\le\mathbf 1_{F_i}+\mathbf 1_{F'_i}$. Here $F_i$ is the event that $A_i\ne B_i$, $r:=\mathrm{time}(A_i)\in(t_0,t_1]$, $U_v>r$, the messages $A_j$, $j\ne i$, with times at most $r$ show exactly $q-2$ colours, and the colour of $A_i$ is not among them; and $F'_i$ is the same event with $A$ and $B$ interchanged.

We condition on the classes and on $(A_i,B_i)$. By Lemma 4(b) the set of the colours of the $A_j$, $j\ne i$, with times at most $r$ has the law of $N^{(w_i)}$ in Lemma 4(a) for $x=x_{n-1}(r)$, given the classes; it is independent of $U_v$ and $(A_i,B_i)$, and its law is invariant under permutations of the colours. So on $\{A_i\ne B_i,\ r\in(t_0,t_1]\}$ the conditional probability of $F_i$ is $f_i(r):=(1-r)\vartheta(r)^m\,\frac2q\,\mathbb P(|N^{(w_i)}|=q-2)$, a function of $r$ and the classes. Given the classes, the law of $(A_i,B_i)$ depends only on $\lambda_i$. Let $\mu_\lambda(S)=\mathbb P(\mathrm{time}(Z)\in S,Z\ne Z'\mid V_\lambda)$ for $Z=Z_{n-1}^\lambda$, $Z'=Z_n^\lambda$. We take expectations and use (4.3):
$$\sum_i\mathbb P(F_i)=\sum_\lambda\int_{(t_0,t_1]}\mathbb E\Bigl[\sum_{i:\lambda_i=\lambda}f_i(r)\Bigr]\mu_\lambda(dr)=\sum_\lambda\int_{(t_0,t_1]}M_{\kappa\lambda}(x_{n-1}(r),r)\,\mu_\lambda(dr)\le\sum_\lambda\overline M_{\kappa\lambda}\,\mu_\lambda((0,t_1]).$$
In the same way $\sum_i\mathbb P(F'_i)\le\sum_\lambda\overline M_{\kappa\lambda}\mu'_\lambda((0,t_1])$, where $\mu'_\lambda$ is defined with $\mathrm{time}(Z')$ in place of $\mathrm{time}(Z)$, and $x_n$ replaces $x_{n-1}$. Since $\mu_\lambda((0,t_1])+\mu'_\lambda((0,t_1])=\rho_{n-1,\lambda}(t_1)$, this gives the first term in (5.2).

*Case 2: $D_i\le t_1$ for at least two $i$.* This contributes at most $2\binom{d-1}2|\rho_{n-1}(t_1)|^2$. $\square$

**Lemma 7.** $\sum_n|\rho_n(T)|<\infty$ for every $T<1$.

*Proof.* Let $h_0,n_*,\eta,R$ be as in (5.1). Let $h\in(0,h_0]$ be so small that $\eta+K_1R(1+3L)h\le\eta':=\frac{1+\eta}2$. We show: if $|\rho_n(t_0)|\to0$ exponentially fast and $t_1=\min(t_0+h,T)$, then $|\rho_n(t_1)|\to0$ exponentially fast. As $\rho_n(0)=0$, we reach $T$ after finitely many steps.

By Lemma 5, $\rho_{n,\kappa}(t_1)\le\rho_{n,\kappa}(t_0)+[x_{n,\kappa}(t_0)-x_{n,\kappa}(t_1)]+[x_{n+1,\kappa}(t_0)-x_{n+1,\kappa}(t_1)]\le\rho_{n,\kappa}(t_0)+2Lh\le3Lh$ for all large $n$. Let $v$ be as in (5.1) for the interval $[t_0,t_1]$. For large $n$, (5.2) gives
$$\|\rho_n(t_1)\|_v\le\eta\|\rho_{n-1}(t_1)\|_v+K_1|\rho_{n-1}(t_0)|+K_1(h+3Lh)R\|\rho_{n-1}(t_1)\|_v\le\eta'\|\rho_{n-1}(t_1)\|_v+K_1|\rho_{n-1}(t_0)| .$$
The last term decays exponentially, and $\eta'<1$. $\square$

## 6. Proof of Theorem 2

*The messages become constant.* Let $u,v$ be adjacent and $T_j=1-\frac1j$. By Lemma 2 the probability that $u,v\in F$, $\mathrm{time}(Z_n(u,v))\le T_j$ and $Z_n(u,v)\ne Z_{n+1}(u,v)$ is at most $\sum_\kappa\rho_{n,\kappa}(T_j)$. By Lemma 7 and the Borel–Cantelli lemma, almost surely this happens for all $u,v,j$ only for finitely many $n$. For $n\ge1$ the time of $Z_n(u,v)$ is at most $U_v<1$; we choose $j$ with $T_j\ge U_v$. So almost surely every sequence $Z_n(u,v)$, $u,v\in F$ adjacent, is constant for large $n$. Let $\Omega_1$ be the set of the labellings for which this is true and the $U_v$, $v\in F$, are pairwise different and in $(0,1)$. For $\omega\in\Omega_1$ let $Z(u,v)$ be the final values. Then
$$Z(u,v)=\Psi(U_v,\varsigma_v;\{Z(v,w):w\in F,w\sim v,w\ne u\}).\tag{6.1}$$

*The colouring.* For $v\in I$ let $\phi_v=q+1$. For $v\in F$ let
$$(\tau_v,\phi_v)=\Psi(U_v,\varsigma_v;\{Z(v,w):w\in F,w\sim v\}).\tag{6.2}$$
The times of the signals $Z(v,w)$ are numbers $U_{w'}$ with $w'$ in disjoint sets $V(v,w)$, so they are pairwise different and different from $U_v$.

*It is proper.* $I$ is independent, and the vertices of $F$ have colours in $[q]$. Let $u,v\in F$ be adjacent, $Z(u,v)=(a,\alpha)$ and $Z(v,u)=(b,\beta)$. The numbers $a$ and $b$ are times of vertices in the disjoint sets $V(u,v)$ and $V(v,u)$. So $a\ne b$, and by symmetry we may suppose that $a<b$. The sets of signals in (6.1) and (6.2) differ only by the signal $Z(v,u)$, whose time is $b>a$. The signal in (6.1) has the time $a$. By (R2) with $t=a$ the signal in (6.2) is also $(a,\alpha)$. So $\phi_v=\alpha$. Now let $E=\{Z(u,w):w\in F,w\sim u,w\ne v\}$. By (6.1) for $(v,u)$ the signal $\Psi(U_u,\varsigma_u;E)=Z(v,u)$ has the time $b>a$. The set in (6.2) for $u$ is $E\cup\{(a,\alpha)\}$. For $t<a$ it contains the same signals with times at most $t$ as $E$. By (R2), $\tau_u>t$ for every $t<a$. So $\tau_u\ge a$. Then $\alpha$ is among the colours with times at most $\tau_u$, and $\phi_u\ne\alpha$ by (R1).

*Equivariance and measurability.* The rules of both phases do not distinguish between vertices. So for $\gamma\in\mathrm{Aut}(T_d)$ the sets $A_n,R_n,I_n,F$, the numbers $D(v)$, $U_v$ and the messages for the labelling $\gamma\omega$ are the images under $\gamma$ of those for $\omega$. Hence $\Omega_1$ is invariant and $\phi(\gamma\omega)=\gamma\phi(\omega)$. All these objects for finite $n$ are measurable functions of finitely many labels. So $\phi$ is a measurable map on $\Omega_1$, and $\mathbb P(\Omega_1)=1$. $\square$

## 7. Proposition 3: the certificate

**Lemma 8.** Let $0=t_0<t_1<\dots<t_K=1$, and let vectors $v_0,\dots,v_{K-1}\in(0,\infty)^{\mathcal K}$, $\underline x_1,\dots,\underline x_{K-1},\hat x_1,\dots,\hat x_{K-1}\in[0,1]^{\mathcal K}$ be given. Put $\overline x_0=1$, $\overline x_k=\min(\hat x_k,\overline x_{k-1})$ and $\underline x_K=0$. Suppose that for some $\eta<1$

* (i) $\underline x_{k+1}\le\overline x_k$, and $M(x,s)v_k\le\eta v_k$ whenever $\underline x_{k+1}\le x\le\overline x_k$, $t_k\le s\le t_{k+1}$, $s<1$ $(0\le k<K)$;
* (ii) $\underline x_k\le\hat x_k$, $G(\underline x_k,t_k)\ge\underline x_k$ and $G(\hat x_k,t_k)\le\hat x_k$ $(1\le k<K)$.

Then (C) holds.

*Proof.* We show $x(t_k)\le\overline x_k$ and $G(\overline x_k,t_k)\le\overline x_k$ by induction. For $k=0$ this is clear. Let it be true for $k<K-1$, and let $\mathcal B=\{x:\underline x_{k+1}\le x\le\overline x_k\}$. By (ii) and the remark after Lemma 4, $\underline x_{k+1}\le x(t_{k+1})\le x(t_k)\le\overline x_k$. So $x(t_{k+1})\in\mathcal B$. By (i) and the mean value theorem $G(\cdot,t_{k+1})$ is a contraction on the convex set $\mathcal B$ in the norm $\|\cdot\|_{v_k}$; so it has at most one fixed point in $\mathcal B$. Since $G$ is nondecreasing in $x$ and nonincreasing in $t$, $G(\overline x_{k+1},t_{k+1})\le\min(G(\hat x_{k+1},t_{k+1}),G(\overline x_k,t_k))\le\overline x_{k+1}$. The iterates of $G(\cdot,t_{k+1})$ that start at $\overline x_{k+1}\in\mathcal B$ are nonincreasing and stay $\ge\underline x_{k+1}$, so they converge to a fixed point in $\mathcal B$, which is $x(t_{k+1})$. Hence $x(t_{k+1})\le\overline x_{k+1}$. So for $t_k\le s\le t_{k+1}$, $s<1$, we have $\underline x_{k+1}\le x(s)\le\overline x_k$: the upper bound because $x(s)\le x(t_k)$, the lower bound because $x(s)\ge x(t_{k+1})\ge\underline x_{k+1}$ (it is trivial for $k=K-1$). Now (i) gives (C) for $t=s$ with $v=v_k$. $\square$

**The data.** $J=100$. The thresholds $1000\,c_1,\dots,1000\,c_{100}$ are as follows (files `code_A/thresholds_7.txt`, `code_A/thresholds_10.txt`).

$d=7$, $q=3$:

7010 5188 4654 4218 4051 3828 3484 3266 3148 3082 3043 3018 3002 2872 2679 2506 2378 2286 2221 2174 2140 2114 2095 2080 2067 2058 2050 2043 2038 2033 2030 2026 2023 2021 2019 2017 2015 2014 2013 2012 2010 2010 2009 2008 2008 2007 2006 2006 2006 2005 2005 2004 2004 2004 2003 2004 2003 2003 2002 2003 2002 2002 2002 2002 2002 2002 2002 2001 2002 2001 2001 2001 2002 2001 2001 2001 2001 2001 2001 2001 1990 2001 2001 1988 2001 1998 2001 1999 2001 1993 2001 1979 2001 1961 1985 2001 1958 1979 2001 1946

$d=10$, $q=4$:

10010 7240 6246 5570 5117 4698 4291 4095 4003 3666 3381 3215 3122 3068 3034 3013 2968 2808 2621 2464 2349 2267 2208 2165 2133 2110 2091 2077 2065 2056 2048 2042 2037 2032 2029 2026 2023 2020 2019 2016 2015 2014 2012 2012 2010 2010 2008 2008 2008 2006 2007 2005 2006 2005 2004 2005 2004 2003 2004 2003 2003 2003 2003 2002 2002 2002 2002 2002 2002 2002 2001 2002 2001 2002 2001 2001 2001 2001 2001 2001 2001 2001 2001 2001 2001 1987 2001 2001 1977 2001 1981 2001 1978 2001 1967 1995 2001 1975 1999 2001

They were chosen such that in every round about one percent of the available neighbours of an available vertex are activated, those with the fewest available neighbours first (`thresholds.py`). The proof does not use this.

**The computation.**

1. `phase1.py` computes enclosures of $\alpha_n,\gamma_n,\beta_n,\delta_n,\sigma_n,P_n,p_n(i)$. It uses only integers (fixed point numbers with 700 binary digits, every operation rounded outwards). The widths grow by a factor of about $5$ per round on average, because the recursion amplifies perturbations and because of the dependencies in interval arithmetic; with 700 digits the final relative widths are below $10^{-140}$ (in double precision the intervals would become useless after about 15 rounds). The bounds are rounded outwards to double numbers. $P_{100}=0.0413\ldots$ and $0.0298\ldots$, so all $P_n$ and $\sigma_n$ are positive.
2. `certificate.cpp` evaluates $H_\kappa$, $G$ and the products $M(x,s)v$ (by automatic differentiation in the direction $v$) with intervals of double numbers and outward rounding after every operation. All sums and products in (3.1)–(3.4) have nonnegative terms if the differences of powers are written as $(y+z)^m-y^m=z\sum_{i<m}(y+z)^iy^{m-1-i}$; the only differences are $1-\varphi_n$ and the alternating sum over $j$ in (4.1). For a box $\underline x\le x\le\overline x$ and $s\in[t_k,t_{k+1}]$ the terms with even $j$ are evaluated from above and those with odd $j$ from below. This gives an upper bound of $M(x,s)v$ on the box.
3. The candidates $\underline x_k=\tilde x_k-10^{-7}v$ and $\hat x_k=\tilde x_k+10^{-7}v$ (cut off at $0$ and $1$) come from an approximate solution $\tilde x_k$ of $x=G(x,t_k)$; $v_k$ is an approximate solution of $v=1+M(\tilde x_k,t_k)v$. The step length is chosen automatically. Conditions (i) and (ii) of Lemma 8 are then checked with intervals.

| | $(d,q)=(7,3)$ | $(d,q)=(10,4)$ |
|---|---|---|
| classes of positive probability | 390 of 401 | 393 of 401 |
| time intervals $K$ | 116 | 306 |
| largest $\eta$ | 0.994491 | 0.994957 |
| largest component of the $v_k$ | 23.2 | 47.3 |
| result | (i) and (ii) verified | (i) and (ii) verified |

The bound $0.995$ for $\eta$ was prescribed for the step length; the spectral radius of $M(x(t),t)$ itself is at most about $0.945$ for $(7,3)$ and $0.973$ for $(10,4)$ (floating point). The outputs are in `certificate_7.out` and `certificate_10.out`.

4. `verify2.py` is a second program for the same check. It was written separately, encloses phase 1 with another interval library, treats all time intervals at the same time, and does not pass the upper bounds $\overline x_k$ from one interval to the next (it uses $\hat x_k$ in place of $\overline x_k$; Lemma 8 holds with the same proof). It takes only the grid $(t_k)$ from the first program. Its results are the same: all conditions are verified, with largest $\eta$ equal to $0.994455$ for $(7,3)$ and $0.994963$ for $(10,4)$ (`verify2_7.out`, `verify2_10.out`).

This proves Proposition 3. $\square$

## 8. Proof of Theorem 1

*Upper bounds.* By Theorem 2 and Proposition 3, $T_7$ has an FIID $4$-colouring and $T_{10}$ has an FIID $5$-colouring. An $\mathrm{Aut}(T_d)$-equivariant map is $\Gamma$-equivariant.

*Lower bounds.* If $T_d$ has a $\Gamma$-FIID $k$-colouring, or only approximate ones, then $k(1-1/k)^{d/2}\ge1$ (`paper/fiid-three-colouring`, Theorem 1.5, with a complete proof for all groups $\Gamma$; for random regular graphs the condition is due to Molloy and Reed). The left side is nondecreasing in $k$. For $(k,d)=(3,7)$ it is $3(2/3)^{7/2}=0.725\ldots$, and for $(4,10)$ it is $4(3/4)^5=\frac{243}{256}$. So at least $4$ and $5$ colours are necessary.

*The shift of $F_5$.* Let $\Gamma=F_5$, $d=10$. The measurable chromatic number of the Schreier graph of $F_5\curvearrowright[0,1]^{F_5}$ is $\chi^\Gamma_{\mathrm{IID}}(T_{10})=5$, the approximate number is at most this and at least $5$ by the lower bound for approximate colourings, and by Bowen's theorem all shifts with nontrivial base spaces have the same numbers; see the proof of Corollary 1.4 in `paper/fiid-three-colouring`, which applies word by word. $\square$

## 9. Checks that are not part of the proof

* `formulas.py` (floating point, written independently of the certificate) computes the density of $I$, frequencies of classes and the fraction of uncoloured vertices at given times. `simulate_rule.cpp` runs the two-phase rule on a random regular multigraph with $3\cdot10^6$ vertices. For $(d,q,J)=(4,3,3)$ and $(6,4,4)$ with some thresholds all numbers agree up to errors of about $5\cdot10^{-4}$; for $(7,3,5)$, where (C) fails, the numbers of phase 1 agree. The outputs are in `formulas_check.out`.
* For the thresholds of Proposition 3 the density of $I$ is $0.2986$ for $d=7$ and $0.2496$ for $d=10$, and the fraction of the vertices that belong to $F$ and are uncoloured at time $0.03$ is $0.1367$ and $0.0873$. Simulations on random regular multigraphs with $10^6$ vertices (`simulate_adaptive.cpp`) gave $0.2986$, $0.2496$, $0.1372$ and $0.0871$. In this simulation the thresholds were recomputed in every round from the current law of the numbers of available neighbours, because on a finite graph fixed thresholds amplify the random fluctuations of the first rounds, for the same reason for which the interval widths grow. On the infinite tree there are no such fluctuations.

## 10. What this means for the question, and what stays open

The table of the values is now

| $d$ | 3, 4 | 5 | 6, 7 | 8, 9 | 10 | 11, 12, 13 |
|---|---|---|---|---|---|---|
| $\chi_{\mathrm{IID}}(T_d)$ | 3 | 3 or 4 | 4 | 4 or 5 | 5 | 5 or 6 |

Open: $d=5,8,9,11,12,13$ and all $d\ge14$. In all decided cases the lower bound $k(1-1/k)^{d/2}\ge1$ gives the right value.

*Other degrees.* The same rule, also with more rounds, fails numerically for $(d,k)=(8,4)$, $(11,5)$ and $(14,6)$: chains of forced colourings become supercritical early. Taking out two colour classes at the same time by a greedy rule does not help for $d=11$: the rest has average degree at least $4.6$, and the forced greedy rule with three colours needs about $4.05$. For $d=8$ and four colours one class has density at most about $0.29$ with greedy rules, and the rest has average degree about $4.7$. So new ideas are necessary for these degrees.

*Lower bounds.* The entropy inequality for edges and vertices holds for the free $k$-colouring with positive margin for $(d,k)=(5,3),(9,4),(13,5)$. So it cannot exclude the smaller values (see `SKETCH.md`).

*Finite graphs.* By the argument in the proof of Theorem 1.5 of `paper/fiid-three-colouring` (Steps 1 and 2), an FIID $4$-colouring of $T_7$ yields for every $\varepsilon>0$ asymptotically almost surely a map from the vertices of a random $7$-regular graph to four colours with at most $\varepsilon n$ monochromatic edges. We do not claim that random $7$-regular graphs are asymptotically almost surely $4$-colourable. In the literature that we know it is $4$ or $5$ (see Section 11).

## 11. Literature

Read or searched on 22 December 2026: arXiv listings for "factor(s) of iid" with colouring or chromatic, "measurable chromatic number", "chromatic number" with "random regular graphs", "local algorithms" with girth; the paper and the audit record of this project on N193.

* *The values.* No source for $\chi_{\mathrm{IID}}(T_7)=4$ or $\chi_{\mathrm{IID}}(T_{10})=5$ was found. The September 2026 preprint of Hsu, Sium and Thornton on FIID colourings (arXiv:2609.33890) treats percolation clusters and planar graphs, not regular trees. Verdict: Theorem 1 (upper bounds), Theorem 2 and Proposition 3 are NEW AS FAR AS WE CAN TELL; the lower bounds are KNOWN in substance.
* *Random regular graphs.* Shi and Wormald: chromatic number $4$ or $5$ for $d=7$ and $5$ or $6$ for $d=10$. Kemkes, Pérez-Giménez and Wormald (Theorem 1): it is $5$ asymptotically almost surely for $d=10$; for $d=7$ their theorem gives $4$ or $5$. Their proof is a second moment argument; it gives no local rule. According to the table of Ayre, Coja-Oghlan and Greenhill (Combinatorica 42 (2022), 617–658, Table 1) the known bounds for small degrees are: at most $4$ colours for $d\le6$, more than $4$ for $d\ge10$, at most $5$ for $d\le11$, more than $5$ for $d\ge15$. So for random $7$-regular graphs the value is open in the literature that we know.
* *Methods.* Independent sets by rules that prefer vertices of small current degree, with differential equations: Wormald (1995), Duckworth and Zito (2009), with density $0.31068$ for $d=7$. Hoppen and Wormald (2018) turned such rules into local rules with finitely many rounds on graphs of large girth, with random activation of vertices and removal of clashes. Our phase 1 is a rule of this type. Greedy colouring with forced colours: Achlioptas and Molloy (1997). The passage from the forced greedy rule to exact FIID colourings by messages is from the paper on N193. New here are the combination, the class structure of the remaining forest that makes the second phase computable, the criterion for several classes, and the certificate.

## 12. Where an auditor should attack

1. Lemma 2: every case of the product structure, in particular $\mathsf a_n$ (where $u$ may be activated) and $\mathsf d_n$.
2. Lemma 3, Step 2: the factors in the cases "activated" and "(S)"; the meaning of $\varphi_n$ (no circularity: $H_\kappa(1)$ does not depend on it).
3. Lemma 6, Case 1: the clock $U_v$ depends on $D(v)$, so everything has to be done given the classes; the average over the classes gives exactly $M_{\kappa\lambda}$.
4. Lemma 5: continuity from the right of the largest solution under (C).
5. Lemma 8 and its implementation: the box in (i) uses the upper bound at $t_k$ and the lower bound at $t_{k+1}$.
6. The interval arithmetic: outward rounding, treatment of exact zeros, compiler flags (`-ffp-contract=off`, double precision arithmetic of the processor), input of the enclosures.

## 13. Proposed text for the sheet

```latex
\item[(4)] \emph{Exact values for $d=7$ and $d=10$.} $\chi_{\mathrm{IID}}(T_7)=\chi^\Gamma_{\mathrm{IID}}(T_7)=4$ and $\chi_{\mathrm{IID}}(T_{10})=\chi^\Gamma_{\mathrm{IID}}(T_{10})=5$. In particular the Schreier graph of the Bernoulli shift of the free group $F_5$ has measurable chromatic number $5$.
```

*Proof in brief.*

```latex
The lower bounds are those of (2). For the upper bounds the colouring is built in two phases. Phase~1 constructs an independent set $I$ by a local rule with $100$ rounds: in round $n$ an available vertex with $i$ available neighbours is activated with probability $\min(1,\max(0,c_n-i))$; an activated vertex without activated neighbours joins $I$, and its neighbours and all other activated vertices are no longer available. So vertices with few available neighbours are preferred, as in the algorithms of Wormald \cite{Wor}, Duckworth and Zito \cite{DZ} and Hoppen and Wormald \cite{HW}. Phase~2 colours the forest $F=T_d\setminus I$ with $k-1$ colours by the greedy rule with forced colours of (1), where vertices with many neighbours in $F$ tend to come first. Phase~1 leaves a branching structure with finitely many classes of directed edges: for every class the two sides of the edge are independent. So the scalar equation for the probability that a vertex is still uncoloured becomes a system $x=G(x,t)$ with explicit polynomials. If the matrix $\partial G/\partial x$ at the largest solution $x(t)$ has spectral radius less than $1$ for all $t\in[0,1)$, then the messages of phase~2 become constant almost surely, and the limit is an exact proper colouring. For $(d,k)=(7,4)$ and $(10,5)$ this condition was verified with interval arithmetic for explicit thresholds $c_n$. The densities of $I$ are about $0.2986$ and $0.2496$.
```

*Still open.*

```latex
whether $\chi_{\mathrm{IID}}(T_5)$ is $3$ or $4$, which of the two values is right for $d=8,9$ and for $d=11,12,13$, and the exact values for $d\ge14$.
```

*Bibliography* (data checked with Crossref).

```latex
\bibitem{Wor} N.~C.~Wormald, \emph{Differential equations for random processes and random graphs}, Ann. Appl. Probab. \textbf{5} (1995), no.~4, 1217--1235.
\bibitem{DZ} W.~Duckworth and M.~Zito, \emph{Large independent sets in random regular graphs}, Theoret. Comput. Sci. \textbf{410} (2009), no.~50, 5236--5243.
\bibitem{HW} C.~Hoppen and N.~Wormald, \emph{Local algorithms, regular graphs of large girth, and random regular graphs}, Combinatorica \textbf{38} (2018), no.~3, 619--664; arXiv:1308.0266.
\bibitem{KPW} G.~Kemkes, X.~P\'erez-Gim\'enez and N.~Wormald, \emph{On the chromatic number of random $d$-regular graphs}, Adv. Math. \textbf{223} (2010), no.~1, 300--328; arXiv:0812.2937.
```

---

## Errata after the audit (22 December 2026)

The text above is frozen (md5 d5fbecb97a1cf4ae9f67ac4c3200f703). No statement and no proof changes.

* **F1** (Section 7, after the table). The largest spectral radius of $M(x(t),t)$ for $(d,q)=(10,4)$ is about $0.976$ (at $t\approx0.0139$), not $0.973$. This is a floating point value that the proof does not use. Both checks found it independently. For $(7,3)$ the value is about $0.944$ (at $t\approx0.0140$), in agreement with the text.
* **F2** (Section 11, "Random regular graphs", last sentence, and Section 10, "Finite graphs"). The sentence "So for random $7$-regular graphs the value is open in the literature that we know" is replaced by: "So for random $7$-regular graphs we know no explicit statement that decides between $4$ and $5$. By a preprint of Z. Chen, C. Wang and X. Zhang (arXiv:2610.40510v2, 3 November 2026, Theorem 4.3) the value is $4$ if $7<d_{\mathrm{RSB}}(4)$, for a threshold $d_{\mathrm{RSB}}(q)$ that is defined there by a variational problem; its value for four colours is not computed there. A. Galanis, D. Štefankovič and X. Zhang (arXiv:2612.35408v1, 21 December 2026, Theorem 1.6) sample uniform proper colourings of random $d$-regular graphs if the colouring broadcast on $T_d$ is strictly non-reconstructible; their explicit condition (Corollary 1.7) does not cover four colours and $d=7$. Both preprints concern finite graphs and do not give FIID colourings of $T_d$." (Both preprints disclose automated assistance.)
