# N223 — constructor B2 (second pass): the missing lemma ML-B is false; unions of convex sets and rectilinear sets

Curated by Paata Ivanisvili

Version 2 (2026-12-09). Target `targets/lattice-lebesgue`; paper `paper/lattice-lebesgue/main.tex` (version 2): Problem `prob:MLB`
(ML-B), statement (Q*₂), Theorems `thm:A0`, `thm:A`, `thm:B`, Lemmas `lem:Q`, `lem:W`, `lem:yudin-step`, `lem:free`, `lem:coset`.
Tags: [proved], [sketch], [conjecture], [numerical], [failed]. Code in `code_B2/`.

**Notation** (paper §9). $L_1=2^a$, $L_2=2^b$; admissible pairs: $3\le a,b\le\log_2N$, so there are $n_s^2$ of them, $n_s=\lfloor\log_2N\rfloor-2$.
$w_{a,b}(k)=\hat\beta(k_1/L_1)\hat\beta(k_2/L_2)$, $\hat\beta(\xi)=(\frac{\sin(\pi\xi/8)}{\pi\xi/8})^2$, $D_{a,b}=S_a\times S_b$, $E_{a,b}=S'_a\times S'_b$,
$S_a=\{2^{-a-1}\le\|s\|<2^{-a}\}$, $S'_a=\{\frac382^{-a}\le\|s\|<\frac982^{-a}\}$, $\mu_{a,b}=\rho_{L_1}\otimes\rho_{L_2}$, $P_L=\rho_L$ (vanishes for
$\|s\|>\frac1{8L}$, $0\le P_L\le8L$, $\int P_L=1$). For $f:\mathbb Z^2\to\mathbb C$ bounded, $v\in\mathbb Z^2$, $\theta\in\mathbb T^2$ the **piece** is
$$\Pi_{a,b}(f;v,\theta)=\int_{\theta+D_{a,b}}|G_f(t)|\,dt,\qquad G_f(t)=\sum_kf(k)\,w_{a,b}(k-v)\,e(k\cdot t),$$
and $\Pi_{a,b}(R;\cdot)=\Pi_{a,b}(1_R;\cdot)$. ML-B asks for $\ge c\ln^2N$ pairs with (i) $\Pi_{a,b}(R;v_{a,b},\theta_{a,b})\ge c$ and (ii) the sets
$\theta_{a,b}+E_{a,b}$ covering each point of $\mathbb T^2$ at most $K$ times. A pair satisfying (i) is called *good*.

---

## 0. Results in one page

1. **ML-B (Problem `prob:MLB`) has a negative answer** [proved]. Two independent counterexamples, with $C=2$:
   - **(A) Theorem 1: the diamond** $R^\diamond_N=\{k\in\mathbb Z^2:|k_1-\frac{N-1}2|+|k_2-\frac{N-1}2|\le N-1\}$ ($Q_N\subset R^\diamond_N\subset[-N,2N]^2$,
     convex, $\|R^\diamond_N\|\asymp\ln^2N$ classically). More generally every $\Lambda$-*doubly Lipschitz* set (rows and columns are intervals
     whose endpoints are $\Lambda$-Lipschitz), e.g. $\mathbb Z^2\cap(NP+b)$ for every convex polygon $P$ without horizontal or vertical edges.
     For every $c\in(0,1]$, $K\ge1$ and every choice of centres satisfying (ii), the number of good pairs is at most
     $n_s\,[\,2\lceil\log_2\Gamma\rceil-1+2K(\frac{44}{3c}+2)\,]$, $\Gamma=4(28\Lambda+1.34)/c^2$, which is $O_{c,K,\Lambda}(\log N)=o(\ln^2N)$.
     *Mechanism:* in an elongated window a slanted edge looks like a function of one variable; its transform lives on a coordinate axis of
     frequency space, and (ii) lets only $O(K/c)$ pairs per scale put their box on an axis.
   - **(B) Theorem 2: random halos with a smooth density profile.** $P(k\in R)=\phi(k/N)$ independently, $\phi$ smooth, $\phi=1$ on $[0,1]^2$,
     $\operatorname{supp}\phi\subset(-1,2)^2$. With probability $\ge0.4$: $Q_N\subset R\subset[-N,2N]^2$, $\|R\|\ge c_\phi N$, and every piece with
     $0\notin\theta+E_{a,b}$ is at most $A_\phi\frac{\max(L_1,L_2)}N+26.2\sqrt{\frac{\ln N}{L_1L_2}}$; hence at most $K+O_{c,\phi}(\log N)$ good pairs.
     *Mechanism:* a fuzzy set has no matched witness away from the origin, in any frame.
   Neither is a counterexample to (Q*₂) or Conjecture C: the diamond satisfies (Q*₂) classically, and the halo has norm $\asymp N$. They
   show that the route "ML-B ⇒ (Q*₂)" is closed, and what a repair would need (§6): frames adapted to the boundary (A), and certificates
   that are not one matched piece per scale (B).
2. **Theorem 3 [proved]: (Q*₂) for unions of boundedly many convex sets.** If $K_1,\dots,K_m\subset[-CN,CN]^2$ are convex and
   $Q_N\subset R=\mathbb Z^2\cap(K_1\cup\dots\cup K_m)$, then $\|R\|\ge\frac{C_0^2}{1728\cdot9^m}\ln^2N$ for $N\ge(1344\,m\sqrt C)^{4\cdot3^{m+1}}$.
   Proof: width pigeonhole; the thin pieces lie on $O(N^{1-\epsilon})$ lines and are removed by one coset; Yudin's fibre argument runs
   from the extreme point of the fat part, and needs no cleanness because fibres of a union contain those of the extreme piece.
3. **Theorem 4 [proved]: (Q*₂) with an absolute constant for rectilinear sets.** If $Q_N\subset R$, $R$ finite, and $1_R$ is constant on
   the cells of a grid of $\le m$ vertical and $\le m$ horizontal lines, then
   $\|R\|\ge0.00218\,(\log_2N-3-(m-1)(2\log_2m+35.3))_+^2$. So $\|R\|\ge(0.0045-o(1))\ln^2N$ for fixed $m$, and the constant stays absolute
   for $m\le c_0\log N/\log\log N$. No upper containment is needed. ML-B holds for this class with all $\theta_{a,b}=0$, $K=4$.
4. Minor: thin frames ($R$ reaches at most $N^{1-\epsilon}$ beyond one side of $Q_N$) are trivial by Hanson ($\|R\|\ge C_0^2\epsilon\ln^2N-O(\ln N)$) [proved].
5. Numerics [numerical] (§7): $\theta=0$ pieces maximized over all centres. For the square every pair has $\max_v T_{a,b}\approx0.05$–$0.07$;
   for the diamond the diagonal pairs have $\approx0.37$–$0.42$, and off the diagonal the values are $0.097,0.029,0.013,0.0076$ for
   $|a-b|=1,\dots,4$, stable in $N$ (N = 64, 128, 256), i.e. roughly $\propto L_1/L_2$. Over all frequency centres whose box avoids both
   axes (§7.2), the diamond's best piece is $0.184,\,0.088,\,0.049$ at $L_2/L_1=4,8,16$ ($\approx0.75\,L_1/L_2$), while the square's stays
   at $0.15$: the decay behind Theorem 1, at a linear rate instead of the proved $\sqrt{L_1/L_2}$.
6. Openness re-check (§8): nothing after 2026-12-06 addresses Conjecture C or (Q*₂); both remain open.

---

## 1. Three elementary lemmas

**Lemma 1.1 (L² control; the estimate in the proof of `thm:B`)** [proved]. If $|f-g|\le1_E$ pointwise, then for all $a,b,v,\theta$,
$|\Pi_{a,b}(f;v,\theta)-\Pi_{a,b}(g;v,\theta)|\le\delta_{a,b}(E,v)^{1/2}$, where $\delta_{a,b}(E,v)=\frac1{L_1L_2}\sum_{k\in E}w_{a,b}(k-v)^2$.

*Proof.* Cauchy–Schwarz on $\theta+D_{a,b}$ (measure $\frac1{L_1L_2}$) and Parseval; translation by $\theta$ does not change $L^2$ norms. ∎

**Lemma 1.2 (functions of one variable)** [proved]. Let $J\subset\mathbb Z$ be an interval (finite, half-infinite, a point or empty) and
$f=1_{\mathbb Z\times J}$. Then $G_f(t)=e(v_1t_1)P_{L_1}(t_1)\psi(t_2)$ with $\psi(t_2)=\sum_{k_2\in J}\hat\beta(\frac{k_2-v_2}{L_2})e(k_2t_2)$, and
$$|\psi(t_2)|\le\min\Big\{8L_2,\ \frac{11}{6\|t_2\|}\Big\}.$$
In particular $G_f(t)=0$ when $\|t_1\|>\frac1{8L_1}$.

*Proof.* $\sum_{k_1}\hat\beta(\frac{k_1-v_1}{L_1})e(k_1t_1)=e(v_1t_1)P_{L_1}(t_1)$. Next, $\sum_{j\in\mathbb Z}\hat\beta(j/L)=\sum_mL\beta(Lm)=L\beta(0)=8L$ by Poisson
summation ($\beta(x)=8(1-8|x|)_+$, $L\ge8$), and $\hat\beta\ge0$. For the second bound, Abel summation with $|\sum_{j=\alpha}^ke(jt)|\le\frac1{2\|t\|}$
gives $|\psi(t)|\le\frac1{2\|t\|}(\max\hat\beta+\operatorname{TV}(\hat\beta))$; $\hat\beta$ decreases from 1 to 0 on $[0,8]$ and on each $[8j,8j+8]$ rises
and falls with maximum $\le(\pi j)^{-2}$, so $\operatorname{TV}(\hat\beta)\le2(1+2\sum_j(\pi j)^{-2})=\frac83$. Half-infinite $J$: take limits. ∎

**Lemma 1.3 (axis lemma)** [proved]. In the setting of Lemma 1.2, suppose $\Pi_{a,b}(f;v,\theta)\ge\eta>0$. Then $\theta+E_{a,b}$ contains a
segment $\{0\}\times I$, where $I$ is an interval of length $\frac1{2L_2}$ contained in $\{\|t_2\|\le\frac1{L_2}(\frac{11}{6\eta}+\frac12)\}$.

*Proof.* Write $\theta+D_{a,b}=(\theta_1+S_a)\times(\theta_2+S_b)$. By Lemma 1.2, $\Pi\le\int_{\theta_1+S_a}P_{L_1}\cdot\int_{\theta_2+S_b}|\psi|$.
Since $\Pi>0$, some $t_1^*\in\theta_1+S_a$ has $\|t_1^*\|\le\frac1{8L_1}$. Since $\int P_{L_1}\le1$ and $|S_b|=\frac1{L_2}$, if every $t_2\in\theta_2+S_b$ had
$\|t_2\|>r:=\frac{11}{6\eta L_2}$ we would get $\Pi<\frac1{L_2}\cdot\frac{11}{6r}=\eta$. So one of the two components of $\theta_2+S_b$ (intervals of length
$\frac1{2L_2}$) — call it $I$ — meets $\{\|t_2\|\le r\}$, hence lies in $\{\|t_2\|\le r+\frac1{2L_2}\}$. Finally $(t_1^*,0)\in\operatorname{supp}\mu_{a,b}$, and
$(\theta+D_{a,b})-\operatorname{supp}\mu_{a,b}\subset\theta+E_{a,b}$ (proof of `thm:A`); so $(t_1^*,t_2)-(t_1^*,0)=(0,t_2)\in\theta+E_{a,b}$ for $t_2\in I$. ∎

The mirror statements (for $f=1_{J\times\mathbb Z}$, with the roles of the coordinates exchanged) hold as well.

---

## 2. Theorem 1: doubly Lipschitz sets defeat ML-B

**Definition.** $R\subset\mathbb Z^2$ is *$\Lambda$-doubly Lipschitz* if there are $\Lambda$-Lipschitz functions $\ell_1,u_1,\ell_2,u_2:\mathbb R\to\mathbb R$ with
$R=\{k:\ell_1(k_1)\le k_2\le u_1(k_1)\}=\{k:\ell_2(k_2)\le k_1\le u_2(k_2)\}$ (a column or row may be empty).

*Examples.* (a) The diamond $R^\diamond_N$: $\ell_1,u_1=\frac{N-1}2\mp(N-1-|x-\frac{N-1}2|)$ and the same for rows; $\Lambda=1$. (b) $\mathbb Z^2\cap(NP+b)$
for a convex polygon $P$ with no horizontal and no vertical edge, with $\Lambda=\max$ over the edges of $\max(|\text{slope}|,|\text{slope}|^{-1})$:
the boundary is a union of two graphs over each axis, and beyond the two extreme vertices one extends $\ell_i,u_i$ linearly with slopes
$\pm\Lambda$ so that $\ell_i>u_i$ there. (c) Non-convex examples: any orthogonally convex set whose four boundary arcs are $\Lambda$-Lipschitz
graphs over both axes.

**Theorem 1** [proved]. Let $c\in(0,1]$, $K\ge1$, $\Lambda>0$, $N\ge8$, and let $R$ be $\Lambda$-doubly Lipschitz. For every choice of
$v_{a,b}\in\mathbb Z^2$, $\theta_{a,b}\in\mathbb T^2$ (one per admissible pair) such that the sets $\theta_{a,b}+E_{a,b}$ cover each point of
the two axes $\{0\}\times\mathbb T$ and $\mathbb T\times\{0\}$ at most $K$ times, the number of pairs with $\Pi_{a,b}(R;v_{a,b},\theta_{a,b})\ge c$ is at most
$$n_s\Big[\,2\lceil\log_2\Gamma\rceil-1+2K\Big(\frac{44}{3c}+2\Big)\Big],\qquad\Gamma=\frac{4(28\Lambda+1.34)}{c^2}.$$
Consequently ML-B fails for $R=R^\diamond_N$ ($C=2$): for any $c,K$ it would require $c\ln^2N$ good pairs, more than this bound once
$\ln N>\frac1{c\ln 2}[2\lceil\log_2(117.4/c^2)\rceil-1+2K(\frac{44}{3c}+2)]$.

*Proof.* Fix a pair with $L_2\ge\Gamma L_1$ ("tall" windows) and write $v=v_{a,b}$. Let $J=\{k_2:\ell_1(v_1)\le k_2\le u_1(v_1)\}$ and
$E=R\triangle(\mathbb Z\times J)$. In the column $k_1=v_1+j$, $E$ is contained in the set of integers lying between $\ell_1(k_1)$ and $\ell_1(v_1)$
or between $u_1(k_1)$ and $u_1(v_1)$ (this holds also when one of the two intervals is empty), so it has at most $2\Lambda|j|+2$ points.
With $\hat\beta\le1$ and Lemma W(a),(d) (`lem:W`: $\sum_j\hat\beta(j/L)^2=\frac{16}3L$, $\sum_j\hat\beta(j/L)^2|j|\le14L^2$):
$$\delta_{a,b}(E,v)\le\frac1{L_1L_2}\Big(2\Lambda\cdot14L_1^2+2\cdot\tfrac{16}3L_1\Big)\le\frac{(28\Lambda+1.34)L_1}{L_2}\le\frac{c^2}4 ,$$
using $L_1\ge8$. By Lemma 1.1, if the pair is good then $\Pi_{a,b}(1_{\mathbb Z\times J};v,\theta_{a,b})\ge c/2$, and by Lemma 1.3 (with $\eta=c/2$)
$\theta_{a,b}+E_{a,b}\supset\{0\}\times I_{a,b}$, with $|I_{a,b}|=\frac1{2L_2}$ and $I_{a,b}\subset\{\|t_2\|\le\rho_b\}$, $\rho_b=\frac1{L_2}(\frac{11}{3c}+\frac12)$.
Fix $b$. The segments $\{0\}\times I_{a,b}$ of the good tall pairs $(a,b)$ lie in a segment of length $2\rho_b$ and cover each of its points
at most $K$ times, so their number is at most $2K\rho_b\cdot2L_2=K(\frac{44}{3c}+2)$. Summing over $b$: at most $n_sK(\frac{44}{3c}+2)$ good tall pairs.
"Wide" pairs ($L_1\ge\Gamma L_2$) are treated in the same way with rows and the axis $\mathbb T\times\{0\}$. The remaining pairs have
$|a-b|<\log_2\Gamma$, at most $2\lceil\log_2\Gamma\rceil-1$ for each $a$. For the diamond, $\Lambda=1$ and $\Gamma=117.4/c^2$. ∎

**Remarks.**
1. (ii) is used only on the two axes (pointwise, as stated in ML-B). Under an a.e. reading the same count works: each $\theta+E$ that
   contains $\{0\}\times I$ is a finite union of products of half-open intervals, so it contains $[0,\epsilon)\times I$ or $(-\epsilon,0]\times I$ for
   some $\epsilon>0$; integrate the overlap over such strips.
2. (Q*₂) holds for $R^\diamond_N$ (Yudin, `cor:yudin`; Theorem 3 below with $m=1$). So ML-B fails in a case where the conjecture is classical.
   In the frame of its edges the diamond is harmless: the sublattice $\mathcal L=\{k_1+k_2\text{ even}\}=U\mathbb Z^2$, $U(x,y)=(x+y,x-y)$, has index 2,
   $\|A\cap\mathcal L\|\le\|A\|$ (`lem:coset`) and $\|A\cap\mathcal L\|=\|U^{-1}(A\cap\mathcal L)\|$ (since $t\mapsto U^{\mathsf T}t$ is a 2-to-1 measure-preserving cover of $\mathbb T^2$); and
   $U^{-1}(R^\diamond_N\cap\mathcal L)=\{(x,y):\max(|x-\frac{N-1}2|,|y|)\le\frac{N-1}2\}$ is a lattice rectangle of size $N\times N$ ($N$ odd) or $N\times(N-1)$ ($N$ even) (from $|x+y-c|+|x-y-c|=2\max(|x-c|,|y|)$), to which
   Theorem A with $\theta=0$ and corner centres applies at all $\asymp\ln^2N$ pairs. Axis-parallel boxes only see corners with axis-parallel edges.
3. The octagon (square with corners cut at 45°) is *not* doubly Lipschitz; its corners between an axis-parallel and a slanted edge look
   like quadrant corners in elongated windows (the slanted edge looks vertical in a wide window), and numerically its elongated pieces
   are as large as those of the square (§7). So the obstruction really is the absence of axis-parallel edges.
4. Even with θ arbitrary, the elongated pieces are controlled: if $\theta+E_{a,b}$ misses the axis $\{t_1=0\}$, then $\Pi_{a,b}(1_{\mathbb Z\times J})=0$
   exactly (contrapositive of Lemma 1.3), so $\Pi_{a,b}(R)\le\sqrt{(28\Lambda+1.34)L_1/L_2}$.

---

## 3. Theorem 2: random halos defeat ML-B

Let $\phi\in C_c^\infty(\mathbb R^2)$, $0\le\phi\le1$, $\phi=1$ on $[0,1]^2$, $\operatorname{supp}\phi\subset(-1,2)^2$, $\Lambda_\phi=\|\nabla\phi\|_\infty$,
$B_\phi=\|\hat\phi\|_{L^1(\mathbb R^2)}<\infty$, and $\sigma_\phi^2=\int\phi(1-\phi)>0$ (positive because $\phi$ is continuous and takes the values 0 and 1).
Let $(X_k)_{k\in\mathbb Z^2}$ be independent with $P(X_k=1)=\phi(k/N)=1-P(X_k=0)$, and $R=\{k:X_k=1\}$. Then $Q_N\subset R\subset[-N,2N]^2$ surely.
Put $A_\phi=\max\{22.4\Lambda_\phi,\,104\}$.

**Theorem 2** [proved]. There is $N_0(\phi)\ge2^{12}$ such that for $N\ge N_0(\phi)$, with probability at least $0.4$, simultaneously:
(a) for all admissible $(a,b)$, all $v\in\mathbb Z^2$ and all $\theta$ with $0\notin\theta+E_{a,b}$,
$$\Pi_{a,b}(R;v,\theta)\le A_\phi\,\frac{\max(L_1,L_2)}N+26.2\sqrt{\frac{\ln N}{L_1L_2}};$$
(b) $\|R\|\ge\frac{\sigma_\phi}4N$.
Consequently, for every $c\in(0,1]$, $K\ge1$ and every choice of centres satisfying (ii), the number of good pairs is at most
$$K+2n_s\Big(\log_2\frac{2A_\phi}c+1\Big)+\frac12\log_2^2\frac{2746\ln N}{c^2}=O_{c,\phi}(\log N)+K,$$
and ML-B fails for these $R$.

*Proof.* Write $1_R(k)=\phi_k+\xi_k$, $\phi_k=\phi(k/N)$; the $\xi_k$ are independent, mean zero, with values in an interval of length $\le1$,
and $\xi_k=0$ unless $0<\phi_k<1$. Fix a pair, $v$, $\theta$ with $0\notin\theta+E_{a,b}$; write $w(k)=w_{a,b}(k-v)$.

*Constant part.* $G_{\phi(v/N)}(t)=\phi(v/N)e(v\cdot t)P_{L_1}(t_1)P_{L_2}(t_2)$ vanishes on $\theta+D_{a,b}$: otherwise some $s\in\operatorname{supp}\mu_{a,b}$ would lie in
$\theta+D_{a,b}$ and $0=s-s\in\theta+E_{a,b}$.

*Smooth remainder.* $h_k=\phi_k-\phi(v/N)$ satisfies $|h_k|\le\Lambda_\phi|k-v|/N$. By Lemma 1.1 (its proof applies to any bounded $h$) and Lemma W(a),(e)
($\sum_j\hat\beta(j/L)^2j^2\le47L^3$): $\Pi(h)\le(L_1L_2)^{-1/2}\frac{\Lambda_\phi}N(\sum_k|k-v|^2w(k)^2)^{1/2}$ and
$\sum_k|k-v|^2w(k)^2\le47\cdot\frac{16}3L_1L_2(L_1^2+L_2^2)$, so $\Pi(h)\le22.4\Lambda_\phi\max(L_1,L_2)/N$.

*Far centres.* If $v\notin V:=[-2N,3N]^2$, every $k\in R$ has $|k_i-v_i|>N$ for some fixed $i$, say $i=1$, and
$|G_R|\le\sum_{|j_1|>N}\hat\beta(j_1/L_1)\cdot\sum_{j_2}\hat\beta(j_2/L_2)\le\frac{12.97L_1^2}N\cdot8L_2$ (using $\hat\beta(\xi)\le6.485\xi^{-2}$); so
$\Pi_{a,b}(R;v,\theta)\le|D_{a,b}|\sup|G_R|\le104L_1/N$.

*Fluctuations, $v\in V$.* $G_\xi(t)=\sum_k\xi_kw(k)e(k\cdot t)$. For fixed $t$, Hoeffding applied to $\operatorname{Re}G_\xi$ and $\operatorname{Im}G_\xi$
(summands in intervals of length $\le w(k)$, $\sum_kw(k)^2=(\frac{16}3)^2L_1L_2\le28.45L_1L_2$) gives $P(|\operatorname{Re}G_\xi(t)|\ge s)\le2e^{-2s^2/(28.45L_1L_2)}$, and
the same for $\operatorname{Im}$. The frequencies of $e(-\frac N2(t_1+t_2))G_\xi$ lie in $[-\frac{3N}2,\frac{3N}2]^2$, so by Bernstein's inequality in each variable its
partial derivatives are at most $3\pi N\|G_\xi\|_\infty$; on the grid $(M^{-1}\mathbb Z/\mathbb Z)^2$ with $M=\lceil6\pi N\rceil$ every point is within
$\frac1{2M}$ of a grid point in each coordinate, hence $\|G_\xi\|_\infty\le2\max_{\rm grid}|G_\xi|$. The number $\mathcal N$ of events (Re/Im, pairs, $v\in V$, grid
points) is at most $2\log_2^2N\,(5N+1)^2M^2$, and $4\mathcal N\le N^6$ for $N\ge2^{12}$. With $s^2=14.23L_1L_2\ln(4\mathcal N)$ each event fails with
probability $\le\frac1{2\mathcal N}$, so with probability $\ge\frac12$, for all pairs and $v\in V$: $\|G_\xi\|_\infty\le2\sqrt2\,s\le26.2\sqrt{L_1L_2\ln N}$, and
$\Pi(\xi)\le|D_{a,b}|\,\|G_\xi\|_\infty\le26.2\sqrt{\ln N/(L_1L_2)}$. Adding the three parts gives (a) for $v\in V$; the far-centre bound $104L_1/N\le A_\phi\max L_i/N$
gives it for $v\notin V$.

*Norm.* $\|R\|\ge\|F_\xi\|_1-\|F_\phi\|_1$ with $F_\phi(t)=\sum_k\phi(k/N)e(k\cdot t)$, and $\|F_\phi\|_{L^1(\mathbb T^2)}\le B_\phi$ by Poisson summation (this is
`prop:F`). Put $\sigma^2=\sum_kE\xi_k^2=\sum_k\phi_k(1-\phi_k)\ge\frac12\sigma_\phi^2N^2$ for $N\ge N_0$. For fixed $t$, $E|F_\xi(t)|^2=\sigma^2$ and
$E|F_\xi(t)|^4\le3\sigma^4+\sigma^2$, so by Hölder $E|F_\xi(t)|\ge\sigma^3/(3\sigma^4+\sigma^2)^{1/2}\ge\sigma/2$; integrate over $t$. The map
$\xi\mapsto\|F_\xi\|_{L^1}$ is convex and 1-Lipschitz for the Euclidean norm ($\|F_\xi-F_{\xi'}\|_1\le\|F_{\xi-\xi'}\|_2=|\xi-\xi'|$), so Talagrand's convex
concentration inequality gives $P(\|F_\xi\|_1\le E\|F_\xi\|_1-7.1-s)\le4e^{-s^2/4}$; with $s=4$ this is $<0.08$. Hence with probability $\ge0.92$,
$\|R\|\ge\frac\sigma2-11.1-B_\phi\ge\frac{\sigma_\phi}4N$ for large $N$. Both events hold with probability $\ge0.42$.

*Count.* By (ii) at most $K$ pairs have $0\in\theta_{a,b}+E_{a,b}$. For the others, by (a) a good pair needs $A_\phi\frac{\max L_i}N\ge\frac c2$ or
$26.2\sqrt{\ln N/(L_1L_2)}\ge\frac c2$. The first forces $\max(a,b)\ge\log_2N-\log_2\frac{2A_\phi}c$, at most $2n_s(\log_2\frac{2A_\phi}c+1)$ pairs; the
second forces $2^{a+b}\le2746\ln N/c^2$, at most $\frac12\log_2^2(2746\ln N/c^2)$ pairs. ∎

**Remarks.**
1. The paper says (before `prob:MLB`) that random protrusions are not plausible counterexamples to (Q*₂), since their norm is of order $N$;
   Theorem 2(b) confirms this. But they are counterexamples to ML-B.
2. *Frames do not help* [sketch]. The proof uses only: the window is a Fourier transform of a probability measure $\mu$ with
   $(\theta+D)-\operatorname{supp}\mu\subset E$ (so the constant part is visible only if $0\in E$), $|D|^{1/2}(\sum_j|j|^2|\hat\mu(j)|^2)^{1/2}=o(N)$, and
   $|D|\,(\sum_j|\hat\mu(j)|^2\ln N)^{1/2}=o(1)$ ("matched witnesses at scales $o(N)$"). For any family of such witnesses drawn from $N^{O(1)}$
   windows (for example, dyadic boxes in boundedly many frames $U\in\mathrm{GL}_2(\mathbb R)$), the union bound is unchanged, and at most
   $K+O(\log N)$ witnesses have piece $\ge c$.
3. Smoothness of $\phi$ is used only for (b). For (a), Lipschitz $\phi$ suffices.

---

## 4. Theorem 3: (Q*₂) for unions of boundedly many convex sets

**Lemma 4.1 (thin convex sets lie on few lines)** [proved]. Let $K\subset\mathbb R^2$ be convex with minimal width $w\ge0$ and diameter $\le D$
($D\ge w$). Then $\mathbb Z^2\cap K$ is contained in at most $3\sqrt{wD}+1$ lines.

*Proof.* If $w=0$, $K$ lies in a line, and its lattice points (if there are at least two) lie on a lattice line. Let $w>0$ and $\nu$ be a unit
normal of a strip of width $w$ containing $K$. Then $K$ lies in a rectangle with sides $w$ (along $\nu$) and $D$ (along $\nu^\perp$). For
$Q\ge1$, Minkowski's theorem applied to $\{x:|x\cdot\nu|\le Q,\ |x\cdot\nu^\perp|\le1/Q\}$ (area 4) gives a primitive $\xi\in\mathbb Z^2$ with
$|\xi\cdot\nu|\le Q$, $|\xi\cdot\nu^\perp|\le1/Q$, so $|\xi|\le\sqrt2Q$. Each $k\in\mathbb Z^2\cap K$ lies on the line $\{\xi\cdot x=\xi\cdot k\}$, $\xi\cdot k\in\mathbb Z$, and
the projection of the rectangle onto $\xi$ is an interval of length $\le|\xi\cdot\nu|w+|\xi\cdot\nu^\perp|D\le Qw+D/Q$; so at most $Qw+D/Q+1$
lines are needed. Take $Q=\sqrt{D/w}$. ∎

**Lemma 4.2 (Yudin's step for supersets, $n=2$)** [proved]. Let $K\subset\mathbb R^2$ be bounded convex, $\bar B(x_0,\rho)\subset K$, $\rho\ge64$, $u=\inf_Kx_1$.
Let $A\subset\mathbb Z^2$ be finite with $k_1\ge u$ for all $k\in A$ and $A_m\supset\mathbb Z\cap K_m$ for every integer $m<x_{0,1}$. Then
$\|A\|\ge a_2\ln^2(\rho/64)$, $a_2=C_0^2/12$.

*Proof.* The proof of `lem:yudin-step` with $n=2$ uses the hypothesis $A_m=\mathbb Z\cap K_m$ only through
$\|A_m\|\ge\phi_1(\rho i/(2D'))$, which for $n=2$ is proved by $\|A_m\|\ge C_0\ln(1+|A_m|)$ (`eq:mps-sets`) and $|A_m|\ge|\mathbb Z\cap K_m|$; this is
monotone in $A_m$. ∎

**Theorem 3** [proved]. Let $m\ge1$, $C\ge1$, $N\ge(1344\,m\sqrt C)^{4\cdot3^{m+1}}$, and let $K_1,\dots,K_m\subset[-CN,CN]^2$ be convex with
$Q_N\subset R:=\mathbb Z^2\cap(K_1\cup\dots\cup K_m)$. Then
$$\|R\|\ge\frac{C_0^2}{1728\cdot9^m}\ln^2N .$$

*Proof.* Let $w_i$ be the minimal width of $K_i$. The $m+1$ intervals $J_j=(N^{1-3^{1-j}},N^{1-3^{-j}})$, $1\le j\le m+1$, are disjoint, so one of them
contains no $w_i$; let $\delta=3^{-j}\ge3^{-m-1}$ for such $j$. Call $K_i$ *thin* if $w_i\le N^{1-3\delta}$ and *fat* otherwise; fat pieces have
$w_i\ge N^{1-\delta}$. By Lemma 4.1 with $D=2\sqrt2CN$, the lattice points of the thin pieces lie on $p\le m(5.05\sqrt CN^{1-1.5\delta}+1)$ lines. Let
$q=p+1\le7m\sqrt CN^{1-1.5\delta}$ and, by `lem:free`, $a\in\mathbb Z^2$ with $a+q\mathbb Z^2$ disjoint from these lines. Since $p<N$, the thin pieces do
not cover $Q_N$ (each line meets $Q_N$ in at most $N$ points), so a fat piece exists. Then
$A:=\{k:a+qk\in R\}=\mathbb Z^2\cap\bigcup_{K_i\text{ fat}}K'_i$, $K'_i=q^{-1}(K_i-a)$, and $\|R\|\ge\|A\|$ by `lem:coset`. Let $K_*$ be a fat piece with the
least $\inf_{K_i}x_1$. In the plane the inradius is at least a third of the minimal width, so $K'_*$ contains a closed ball of radius
$\rho$ arbitrarily close to $\frac{N^{1-\delta}}{3q}\ge\frac{N^{\delta/2}}{21m\sqrt C}$. Every $k\in A$ lies in some fat $K'_i$, so $k_1\ge\inf_{K'_*}x_1$, and $A_m\supset\mathbb Z\cap K'_{*,m}$.
Lemma 4.2 gives $\|A\|\ge a_2\ln^2\frac{N^{\delta/2}}{1344m\sqrt C}\ge a_2\frac{\delta^2}{16}\ln^2N$, since $N^{\delta/4}\ge1344m\sqrt C$ by the hypothesis on $N$
(this also gives $\rho\ge64$ and $p<N$). Finally $\frac{a_2\delta^2}{16}\ge\frac{C_0^2}{192\cdot9^{m+1}}$. ∎

**Remarks.**
1. The pieces may depend on $N$ arbitrarily, overlap, and be degenerate. The class contains unions of $m$ boxes, of $m$ polygons, $Q_N$ with
   $m-1$ arbitrary convex protrusions of any width, etc. Novelty is modest: Theorem 3 combines `thm:protrusions` with Yudin's step. For a
   *fixed* configuration it would follow from `cor:protrusions` (pieces of width $\le N^{1-\epsilon}$ lie on $O(N^{1-\epsilon/2})$ lines) together with a
   uniform form of `thm:slab` at an extreme where only one fat piece reaches. The new points are Lemma 4.2 (at the extreme no cleanness or
   local convexity is needed, since fibres of the union contain those of the extreme piece) and the width pigeonhole, which make the
   bound uniform over all configurations of $m$ convex pieces, including pieces of width $N^{1-o(1)}$ that are neither on few lines nor part
   of one convex body. Protrusions of this kind can have positive weighted density near every corner of $Q_N$ at all scales below their
   width, so `thm:B` does not apply to them.
2. The factor $9^{-m}$ comes from nested widths $N^{1-3^{-j}}$; whether an absolute constant holds for unions of $m$ convex sets is open
   [conjecture: yes]. Theorem 4 gives an absolute constant in the rectilinear case.
3. [failed] Extension to $n\ge3$ by the same route: fibres of a union are unions of convex sets, but near the extreme the fibre of $K_*$ is
   small while fibres of other pieces can be large, so the induction would need (Q*_{n-1}) for unbounded aspect ratio. Not pursued.

---

## 5. Theorem 4: rectilinear sets, absolute constant

**Theorem 4** [proved]. Let $R\subset\mathbb Z^2$ be finite with $Q_N\subset R$, and suppose there are sets $X,Y\subset\mathbb Z+\frac12$ with $|X|,|Y|\le m$
($m\ge2$) such that $1_R$ is constant on $\mathbb Z^2\cap(I\times I')$ for every pair of components $I$ of $\mathbb R\setminus X$ and $I'$ of $\mathbb R\setminus Y$.
Then
$$\|R\|\ge0.00218\,\big(\log_2N-3-(m-1)(2\log_2m+35.3)\big)_+^2 .$$
Moreover, for each of the counted pairs $(a,b)$ there is $v_{a,b}$ with $\Pi_{a,b}(R;v_{a,b},0)\ge0.00875$; so ML-B holds for this class with
$\theta_{a,b}=0$, $K=4$ and $c$ absolute, as long as $m\le c_0\log N/\log\log N$.

*Proof.* Let $\epsilon'=7\cdot10^{-6}/m$. Call $a$ *good* if no gap $g$ between consecutive points of $X$ lies in $(\epsilon'L_1,L_1/\epsilon')$; each of the
$\le m-1$ gaps excludes the integers $a$ in an open interval of length $2\log_2(1/\epsilon')=2\log_2m+34.25$, so at most
$(m-1)(2\log_2m+35.3)$ values of $a$ are not good. The same for $b$ and $Y$. Fix good $a,b$.

*Coarse grid.* Group $X$ into clusters: maximal runs with consecutive gaps $\le\epsilon'L_1$. Each cluster has diameter $\le(m-1)\epsilon'L_1$, and
distinct clusters are $\ge L_1/\epsilon'$ apart. Let $C_1<\dots<C_P$ be the clusters and coarse column $I\in\{0,\dots,P\}$ the set of integers
strictly between $C_I$ and $C_{I+1}$ ($C_0=-\infty$, $C_{P+1}=+\infty$). Do the same for $Y$ (clusters $C'_1,\dots,C'_{P'}$, coarse rows $0,\dots,P'$). The
value $M_{IJ}$ of $1_R$ on (coarse column $I$)×(coarse row $J$) is well defined, and $M_{IJ}=0$ if $I\in\{0,P\}$ or $J\in\{0,P'\}$ (unbounded cells,
$R$ finite). The cluster strips contain at most $(m-1)\epsilon'L_1<N$ columns in total, so some column of $Q_N$ and likewise some row of
$Q_N$ avoid them; their intersection lies in $R$, so $M_{I_0J_0}=1$ for some $I_0,J_0$.

*A corner vertex.* With $\Delta_{IJ}=M_{IJ}-M_{I-1,J}-M_{I,J-1}+M_{I-1,J-1}$ we have $1=M_{I_0J_0}=\sum_{1\le I\le I_0,1\le J\le J_0}\Delta_{IJ}$, so some
$\Delta_{IJ}\ne0$, $|\Delta_{IJ}|\ge1$. Let $v_1=\max C_I+\frac12$, $v_2=\max C'_J+\frac12$, and $S(k)=M_{I-1+[k_1\ge v_1],\,J-1+[k_2\ge v_2]}$. Then $S$ is a
constant plus two windowed half-planes plus $\Delta_{IJ}1_{S(v,(+,+))}$; the first three have transforms vanishing on $D_{a,b}$ (`lem:Q`), so
$\Pi_{a,b}(S;v,0)=|\Delta_{IJ}|\,T_{a,b}(S(v,(+,+)),v)\ge0.1321^2>\tau_0=0.0174$.

*Error.* $1_R(k)\ne S(k)$ only if $k_1$ lies strictly inside the strip of $C_I$, or $k_2$ inside that of $C'_J$, or $|k_1-v_1|\ge L_1/\epsilon'$, or
$|k_2-v_2|\ge L_2/\epsilon'$ (outside these sets, $k_1$ lies in coarse column $I-1$ or $I$ and $k_2$ in coarse row $J-1$ or $J$, where $1_R=S$). With
$\hat\beta\le1$ and Lemma W(a),(b) (with $T=L_i/\epsilon'\ge10^6$; each strip has at most $(m-1)\epsilon'L_i$ lines):
$$\delta_{a,b}\le2\cdot\tfrac{16}3(m-1)\epsilon'+2\cdot\tfrac{16}3\cdot28.04\,(1+\tfrac3T)\epsilon'^3<7.47\cdot10^{-5},\qquad\delta_{a,b}^{1/2}<0.00865 .$$
By `thm:B` (Lemma 1.1 and `thm:A`) the pair contributes at least $\frac14(0.0174-0.00865)>0.00218$ to $\|R\|$, and $\Pi_{a,b}(R;v,0)\ge0.00875$.
There are at least $(n_s-(m-1)(2\log_2m+35.3))_+^2$ good pairs and $n_s\ge\log_2N-3$. For the last claim: if
$(m-1)(2\log_2m+35.3)\le\frac12\log_2N-3$, the bound is $\ge0.00218\cdot\frac14\log_2^2N>0.0011\ln^2N$. ∎

**Remarks.**
1. Compared with `cor:B1`–`cor:B4`, no corner of $Q_N$ needs to be clean: the corner used is a vertex of the coarse grid of $R$ at the scale in
   question, and it moves with the scale. Cuts that are close at scale $L$ merge into one cluster, which costs only $O(m\epsilon')$ in $\delta$.
2. Robust version [proved, same proof]: with $\epsilon'=3.5\cdot10^{-6}/m$ the strip error is $<3.74\cdot10^{-5}$, so one may add to $R_0$ (rectilinear,
   $Q_N\subset R_0$) a symmetric difference $E$ of weighted density $<3.6\cdot10^{-5}$ at the pairs used, e.g. $E$ contained in $m'$ lines with
   $\min L_i\ge1.5\cdot10^5m'$ (as in `cor:B2`), at the price of $O(\log m')$ more bad scales.
3. Images under $\mathrm{GL}_2(\mathbb Z)$ and coset restrictions are covered by invariance of the norm.

---

## 6. Consequences for the route; what a repair would need

1. **ML-B is false**, by two mechanisms that are independent of each other:
   (A) *frame mismatch*: axis-parallel dyadic boxes see only axis-parallel corners; (B) *fuzziness*: matched pieces do not see random fine
   structure, in any frame. Theorem A0 itself is unaffected.
2. **Restricted versions.** (a) "ML-B for sets with $\|R\|\le A\ln^2N$" is still false for $A$ larger than the constant of the diamond.
   (b) "ML-B with boundedly many frames": still false by Theorem 2 with Remark 2 of §3 [sketch], although the diamond is then fine.
   (c) "ML-B with many small pieces per pair whose sum is $\ge c$": this is the hypothesis of Theorem A0 itself, i.e. no reduction.
   So no "one matched witness per scale" statement can prove (Q*₂). A proof along Theorem A0 has to choose frames adapted to $R$ and,
   for sets whose fine structure is fuzzy at many scales, has to use the 0/1 structure of $1_R$ in a non-local way (compare `prop:F`).
3. **Where positive results stand after this pass.** (Q*₂) now holds for: (i) sets with a fat extreme (`thm:fat`), clean corners or caps
   (`thm:corner`, `thm:cap`), Example O; (ii) $W_0$ convex or (H) plus few lines (`cor:protrusions`); (iii) weighted-sparse or wedge
   protrusions at a corner (`cor:B1`–`cor:B4`); quasi-periodic concave dithering (`prop:E`); (iv) unions of $m$ convex sets (Theorem 3,
   constant $9^{-m}$); (v) rectilinear sets with $m$ cuts (Theorem 4, absolute constant, $m\le c_0\log N/\log\log N$); (vi) thin frames.
4. **Thin frames** [proved, elementary]. If $Q_N\subset R$ and $R$ has no point with $k_1<-w$ ($1\le w\le N$; a thin frame on one side
   suffices, the other sides are arbitrary), then by `lem:levels` in the direction $e_1$ with $\mu=-w$, each column $0\le k_1<N$ contains
   $\{0,\dots,N-1\}$, so has norm $\ge C_0\ln(N+1)$ by `eq:mps-sets`, and sits at level $w+k_1$; hence
   $\|R\|\ge C_0^2\ln(N+1)\sum_{j=0}^{N-1}\frac1{w+j+1}\ge C_0^2\ln(N+1)\ln\frac{N+w+1}{w+1}$. For $w\le N^{1-\epsilon}$ this is $\ge C_0^2\epsilon\ln^2N-O(\ln N)$.
   For $N^{1-o(1)}\le w=o(N)$ it gives only $\ln N\ln(N/w)$; this is the regime of `rem:fibreloss`, and it remains open.
5. **Remaining gap.** (Q*₂) for sets whose protrusions are fuzzy (positive density, non-quasi-periodic, not on few lines, not a bounded
   union of convex or rectilinear pieces) at almost all scales near every corner, with norm possibly $o(N)$ — the content of
   `prob:density` — is untouched by this pass. ML-B should no longer be listed as a route to it.

---

## 7. Numerics [numerical]

Script `code_B2/mlb_pieces.py` (method of `code_B/maxcentre.py`): for each pair $3\le a,b\le\log_2N-1$ it computes $\max_vT_{a,b}(R,v)$ at
$\theta=0$ ($T$ = piece with $\theta=0$), as a Riemann sum with $n$ samples per half-shell and coordinate, all centres $v$ at once (one inverse
FFT per sample $t$, periodized windows, period $4\times$ side). Sets: `square` ($Q_N$), `diamond` ($R^\diamond_N$), `octagon` (the square
$[-\frac{N-1}4,\frac{5(N-1)}4]^2$ with its corners cut at 45° by $|k_1-\frac{N-1}2|+|k_2-\frac{N-1}2|\le\frac54(N-1)$, which still contains $Q_N$; as in
Remark 3 of §2), `halo` (Theorem 2 with $\phi=\chi(\operatorname{dist}(x,[0,1]^2)/0.45)$, seed 1). Outputs `code_B2/pieces_N*.txt`.

**7.1. $\theta=0$, maximum over all centres.** $\max_vT_{a,b}$ along the row $a=3$ ($b=3,\dots$) and on the diagonal ($a=b=4,5,6,7$);
$n=8$ for $N=64,128$ and $n=4$ for $N=256$. Sampling check (diamond, $N=128$, `code_B2/pieces_N128_n4.txt`): $n=4$ and $n=8$ differ by
at most $0.0063$ on the diagonal and $0.0028$ off it. With equal $n=4$, the off-diagonal values at $N=128$ and $N=256$ agree to $\pm0.0002$
for $b\le\log_2N-2$, while a pair at the largest scale $b=\log_2N-1$ matches the pair $(a+1,b+1)$ at $2N$ instead (e.g. $(5,6)$ at $N=128$:
$0.1107$; $(6,7)$ at $N=256$: $0.1108$), as it should for a dilated set seen through a window of comparable size.

| set, $N$ | (3,3) | (3,4) | (3,5) | (3,6) | (3,7) | (4,4) | (5,5) | (6,6) | (7,7) |
|---|---|---|---|---|---|---|---|---|---|
| square, 64 | 0.0505 | 0.0529 | 0.0593 | | | 0.0554 | 0.0695 | | |
| square, 128 | 0.0505 | 0.0500 | 0.0528 | 0.0592 | | 0.0495 | 0.0552 | 0.0694 | |
| diamond, 64 | 0.3688 | 0.0999 | 0.0298 | | | 0.3825 | 0.4162 | | |
| diamond, 128 | 0.3687 | 0.0999 | 0.0290 | 0.0139 | | 0.3649 | 0.3811 | 0.4163 | |
| diamond, 256 | 0.3741 | 0.0971 | 0.0288 | 0.0134 | 0.0076 | 0.3703 | 0.3694 | 0.3740 | 0.4094 |
| octagon, 64 | 0.1849 | 0.1106 | 0.0702 | | | 0.1569 | 0.1357 | | |
| octagon, 128 | 0.2255 | 0.0837 | 0.0610 | 0.0623 | | 0.1839 | 0.1574 | 0.1357 | |
| halo, 128 | 0.2597 | 0.1790 | 0.0916 | 0.0558 | | 0.0943 | 0.0380 | 0.0663 | |
| halo, 256 | 0.3082 | 0.2097 | 0.1293 | 0.1088 | 0.0595 | 0.1212 | 0.0412 | 0.0217 | 0.0521 |

The square, diamond and octagon matrices are symmetric (to $\pm0.001$); the halo's is not (one random sample); full matrices with the
maximizing centres are in `code_B2/pieces_N64.txt`, `pieces_N128.txt`, `pieces_N256.txt` (about 5 minutes in total on two cores).

*Reading.* The square's value is the quadrant constant $\approx0.05$ (`lem:Q` numerics: 0.049–0.051) at every pair, attained at a corner,
rising slightly at the largest scales. The diamond's diagonal pairs are large ($0.36$–$0.42$): the transform of a 45°-rotated corner
concentrates on the frequency diagonals $t_1=\pm t_2$, which pass through $D_{a,a}$. Off the diagonal the values are stable in $N$ and decay
like $0.097,\,0.029,\,0.013,\,0.0076$ for $|a-b|=1,2,3,4$ (row $a=3$ at $N=256$; the last pair is at the largest scale, where values run
slightly high) — successive ratios $3.3,\,2.2,\,1.8$, so roughly like $L_1/L_2$, faster than the rate $\sqrt{L_1/L_2}$ of the proof of
Theorem 1 — and they are below the square's level from $|a-b|=2$ on. The octagon's off-diagonal values stay at or above the square's
level, as predicted in Remark 3 of §2. The halo's values follow $\approx(2\text{–}2.5)/\sqrt{L_1L_2}$ (noise, maximized over $\sim N^2$ centres) at
small and middle scales and rise again at the largest scales (smooth profile), as in Theorem 2(a). At $N\le256$ most pairs are still
noise-dominated, so the logarithmic count of Theorem 2 is not visible yet; the pairs with $L_1L_2\ge2^{10}$ and $\max L_i\le N/4$ are already
below the square's level.

**7.2. All frequency centres, one elongated pair.** Script `code_B2/mlb_theta.py`: for a fixed pair it computes $G_v=|G_{1_R}|$ exactly on
a $P\times P$ frequency grid (the DFT of the finitely supported $1_Rw_{a,b}(\cdot-v)$) and the piece $\Pi_{a,b}(R;v,\theta)$ for every
$\theta$ on the grid at once (Riemann sums; one FFT correlation with $1_{D_{a,b}}$), for centres $v$ on a grid of steps $(2,L_2/4)$
(at $N=128$, $P=2048$: steps $(4,L_2/2)$). The pairs $(3,6)$ at $N=64$ and $(3,7)$ at $N=128$ have $L_2=N$, the largest admissible scale.
Columns: $U$ = maximum over all $(v,\theta)$; $A$ = maximum over $(v,\theta)$ with $\theta+E_{a,b}$ disjoint from both coordinate axes
(equivalently, up to boundary points, $\theta+D_{a,b}$ misses the strips $\|t_1\|\le\frac1{8L_1}$ and $\|t_2\|\le\frac1{8L_2}$; this is the
hypothesis of Remark 4 of §2); $Z$ = maximum over $v$ at $\theta=0$. Outputs `code_B2/theta_N64.txt`, `theta_N128.txt`,
`theta_N128_Pcheck.txt`.

| $N$, pair, $L_2/L_1$ | square $U$ / $A$ / $Z$ | diamond $U$ / $A$ / $Z$ | octagon $U$ / $A$ / $Z$ |
|---|---|---|---|
| 64, (3,5), 4 | 1.126 / 0.151 / 0.059 | 1.249 / 0.184 / 0.030 | 1.342 / 0.201 / 0.070 |
| 64, (3,6), 8 | 0.701 / 0.146 / 0.079 | 0.928 / 0.088 / 0.016 | 0.871 / 0.168 / 0.081 |
| 128, (3,7), 16 | 0.699 / 0.146 / 0.078 | 0.944 / 0.049 / 0.0077 | not run |

Grids: $P=1024$ at $N=64$ and $P=2048$ at $N=128$, so that in both cases $S_b$ spans 8 grid points per component (`theta_N64.txt`,
`theta_N128_Pcheck.txt`). Checks at $N=128$: with $P=1024$, doubling both $v$-grid steps changes nothing in the third decimal
(`theta_N128.txt`); going from $P=1024$ to $P=2048$ changes $A$ by at most $3\%$ for both sets and the diamond's $Z$ by $3\%$, but the
square's $Z$ by $11\%$ ($0.0875\to0.0782$; at $P=1024$, $S_7$ spans only 4 grid points, too few for the oscillating transform of the square).

*Reading.* (1) $U\approx0.7$–$1.3$ for every set: some box always reaches the origin, where the transform has its mass. This is why
condition (ii) of ML-B is needed, and why Theorem 1 handles axis-touching boxes through (ii) rather than through smallness. (2) Boxes
that avoid the axes but hug them capture more than $\theta=0$ for all three sets. For the square and the octagon $A$ stays level
($0.15$–$0.20$) as the pair elongates (a quadrant corner is seen in every window), while for the diamond $A\approx0.75\,L_1/L_2$
($0.184,\,0.088,\,0.049$), the same law as its $\theta=0$ values ($Z\approx0.12\,L_1/L_2$). (3) The proved bound of Remark 4 of §2,
$\sqrt{29.34\,L_1/L_2}\ge1.35$ here, is vacuous at these ratios; the numerics indicate a linear decay with a small constant. So, on the
computed grids, at the pairs with $L_2/L_1\ge8$ and threshold $c=0.1$ the diamond's only pieces $\ge c$ have boxes touching an axis, and
those are limited by (ii).

---

## 8. Openness re-check (2026-12-09)

Web searches (Nazarov's conjecture / Lebesgue constants of dilates of sets containing a box; Wiener norm of supersets of squares;
non-convex generating sets; December 2026 preprints) found nothing after 2026-12-06 that addresses Conjecture C, (Q*₂) or ML-B. Items
seen: Liflyand's survey (problem 4.2 still listed as open), the 2026 paper on matrix summation of Fourier series (anisotropic upper bounds;
it notes that sharp lower bounds are open even for the ball), the 2026 paper on hyperbolic Lebesgue constants (power growth), and the
2026 preprints on sets with small Fourier $L^1$ norm (arXiv:2609.26619, already in `NOTE.md`) and on the one-dimensional strong and
inverse Littlewood conjectures (arXiv:2612.03970, submitted 2026-12-02; one-dimensional, does not treat supersets of boxes in $\mathbb Z^2$).
A second search at the end of the session (Lebesgue constants of dilates of sets containing a box; Wiener norm of lattice supersets of
squares) returned only the works above and older ones (convex polyhedra between two boxes, simplices), none after 2026-12-06.
Status: Conjecture C for $n=2$ and (Q*₂) remain open. The negative answer to ML-B is, as far as we can tell, new; ML-B was formulated
in our own paper.

---

## 9. Claims ledger

| id | claim | status |
|---|---|---|
| B2-1 | Lemma 1.3 (axis lemma): a piece $\ge\eta$ of a windowed $1_{\mathbb Z\times J}$ forces $\theta+E_{a,b}\supset\{0\}\times I$, $I$ within $O(1/(\eta L_2))$ of 0 | [proved] |
| B2-2 | Theorem 1: $\Lambda$-doubly Lipschitz $R$ (e.g. the diamond, polygons without axis-parallel edges) have $\le n_s[2\lceil\log_2\Gamma\rceil-1+2K(\frac{44}{3c}+2)]$ good pairs; ML-B fails for $R^\diamond_N$ | [proved] |
| B2-3 | Theorem 2: random smooth-profile halos: with probability $\ge0.4$ all pieces with $0\notin\theta+E_{a,b}$ are $\le\frac{A_\phi\max L_i}{N}+26.2\sqrt{\ln N/(L_1L_2)}$, there are $\le K+O(\log N)$ good pairs, and $\|R\|\ge\frac{\sigma_\phi}4N$; ML-B fails | [proved] |
| B2-4 | Theorem 2 extends to matched witnesses in $N^{O(1)}$ frames | [sketch] |
| B2-5 | Theorem 3: (Q*₂) for unions of $m$ convex sets, $\|R\|\ge\frac{C_0^2}{1728\cdot9^m}\ln^2N$, $N\ge(1344m\sqrt C)^{4\cdot3^{m+1}}$ | [proved] |
| B2-6 | Absolute constant for unions of $m$ convex sets | [conjecture] |
| B2-7 | Theorem 4: rectilinear $R\supset Q_N$ with $\le m$ cuts per axis: $\|R\|\ge0.00218(\log_2N-3-(m-1)(2\log_2m+35.3))_+^2$; ML-B holds there with $\theta=0$, $K=4$ | [proved] |
| B2-8 | Robust version of Theorem 4 (plus few lines / weighted-sparse errors) | [proved] (same proof) |
| B2-9 | Thin frame on one side ($R\cap\{k_1<-w\}=\emptyset$): $\|R\|\ge C_0^2\ln(N+1)\ln\frac{N+w+1}{w+1}$ | [proved] (elementary) |
| B2-10 | Restricted versions of ML-B: (a) for sets with $\|R\|\le A\ln^2N$ it still fails (diamond); (b) with boundedly many frames it still fails (halos); (c) with many pieces per pair summing to $\ge c$ it is just the hypothesis of Theorem A0 | (a) [proved] via B2-2; (b) [sketch] via B2-3 and B2-4; (c) remark |
| B2-11 | Extension of Theorem 3 to $n\ge3$ by induction | [failed] (fibres of other pieces are not controlled) |
| B2-12 | $\theta=0$ pieces: square $\approx0.05$ at all pairs; diamond $\approx0.4$ on the diagonal and $0.097,0.029,0.013,0.0076$ at $|a-b|=1..4$ (stable in $N$); octagon $\ge$ square off the diagonal; halo $\approx(2\text{–}2.5)(L_1L_2)^{-1/2}$ | [numerical] |
| B2-13 | Openness: no work after 2026-12-06 on Conjecture C / (Q*₂) | re-checked 2026-12-09 |
| B2-14 | All frequency centres with axis-avoiding boxes: diamond's best piece $0.184,0.088,0.049$ at $L_2/L_1=4,8,16$ ($\approx0.75L_1/L_2$); square $0.151,0.146,0.146$ | [numerical] |
