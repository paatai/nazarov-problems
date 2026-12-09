# Blind reconstruction A — cantor-sums-measure (N190), level 1

Blind reconstructor A, 2026-12-09 (~21:55–22:50 UTC). **Level 1**: only the hypotheses and conclusions of `blind_statements_A.md`.

**Read:** `blind_statements_A.md`; `NOTE.md` §1–§3 (plus the header lines above §1); the data files `code_A/cert_02826_03755.json` and
`code_A/cert_02826_03755_m6.json`; published results (named where used). **Not read:** `constructor_A.md`, every script and every
other output in `code_A/`, any `audit_hostile_*.md`, git history. Because the constructor's proof was not read, this file
gives independent reconstructions only. The comparison with the written proof is left to the coordinator.

Scratch code and outputs: `code_blind_A/` (`run_all.sh` reproduces every `.txt` output; single-threaded, `nice -n 10`, about 4 minutes).
Every decision in the R2/R5 checkers is made in exact rational arithmetic (`fractions.Fraction`). Floating point is used only in the
sanity tests that are explicitly labelled [numerical].

## Summary

| | verdict | extra hypothesis / remark |
|---|---|---|
| R1 | **PROVED** (own proof), together with a finite cell form CF and a parameter-box form CF-B | none (only $0<a,b<1$ is used) |
| R2 | **PROVED** (computer-assisted): own exact checker of CF on the stored family gives **2000 cells, 1 209 834 child images, 0 failures**; the arithmetic facts are proved by hand | the endpoints are read as the exact decimal strings in the JSON (see D1) |
| R3 | **PROVED**, in a stronger form | non-resonance is *not* needed for the stated length; with non-resonance **any** interval $\rho_1<\rho_2$ suffices (see D2) |
| R4 | u.s.c.: **PROVED**. Invariance: **PROVED** in the two-sided form $aZ=Z=b^{-1}Z$, $aP=P=b^{-1}P$. $Z\ne\emptyset\Rightarrow Z$ dense $G_\delta$: **PROVED**. $P\ne\emptyset\Rightarrow P$ dense: **PROVED**. "$P$ open": **NOT PROVED** | for non-resonant pairs, "$P$ open" is equivalent to $P\in\{\emptyset,(0,\infty)\}$; we prove $P$ is either meager or all of $(0,\infty)$ |
| R5 | box argument **VALID** if every quantity is replaced by a rigorous enclosure; own exact box checker on the m6 family gives **0 failures** (both readings of the JSON) | the main (margin $10^{-12}$) family **fails** the same box check (839 uncovered components in 194 cells), so the m6 margins are essential. The box contains resonant pairs (see D4) |

Also proved below (Proposition G, not asked for): for non-resonant pairs with $\tau_a\tau_b<1$, **no** $S(\rho)$ contains an interval $[0,\varepsilon]$.
So the endpoint $0.01$ of R2 cannot be replaced by $0$, and the holes of the stored multi-interval cells are forced.

---

## R1 — recurrent-family criterion

**Status: PROVED.** No extra hypothesis. Only $0<a<1$ and $0<b<1$ are used.

**Proof.** Fix $(\rho_0,x_0)\in\Omega$. Choose children recursively: $(\rho_{k+1},x_{k+1})\in\Omega$ is a child of $(\rho_k,x_k)$ via $(n_k,m_k)\in M$, $u^k\in\{0,1\}^{n_k}$,
$v^k\in\{0,1\}^{m_k}$. Take the first child in a fixed enumeration of the finite candidate set, so no choice principle is needed. Then
$$x_k=t_{u^k}+\rho_k s_{v^k}+a^{n_k}x_{k+1},\qquad \rho_{k+1}=\rho_k b^{m_k}a^{-n_k}.$$
Put $N_K=\sum_{k<K}n_k$, $M_K=\sum_{k<K}m_k$, $U_K=u^0u^1\cdots u^{K-1}$ (length $N_K$) and $V_K=v^0\cdots v^{K-1}$ (length $M_K$). Then $\rho_K=\rho_0b^{M_K}a^{-N_K}$, and by induction on $K$
$$x_0=t_{U_K}+\rho_0\,s_{V_K}+a^{N_K}x_K .$$
For the induction step: $a^{N_K}t_{u^K}=\sum_{j<n_K}u^K_j(1-a)a^{N_K+j}=t_{U_{K+1}}-t_{U_K}$, and $a^{N_K}\rho_K s_{v^K}=\rho_0\sum_{j<m_K}v^K_j(1-b)b^{M_K+j}=\rho_0(s_{V_{K+1}}-s_{V_K})$.

*Both $N_K\to\infty$ and $M_K\to\infty$.* Since $(0,0)\notin M$, we have $N_K+M_K\ge K$. Put $\alpha=\log(1/a)>0$, $\beta=\log(1/b)>0$ and $C=\log(\rho_+/\rho_-)$. Since $\rho_0,\rho_K\in I$,
$N_K\alpha-M_K\beta=\log(\rho_K/\rho_0)\in[-C,C]$. If $N_K$ (non-decreasing) were bounded, then $M_K\le(N_K\alpha+C)/\beta$ would be bounded too, which is impossible.
The same argument applies with the roles exchanged.

*Limit.* Let $U,V\in\{0,1\}^{\mathbb N}$ be the infinite concatenations. These are defined at every position because $N_K,M_K\to\infty$. Then $|t_{U_K}-\pi_a(U)|\le a^{N_K}$
and $|s_{V_K}-\pi_b(V)|\le b^{M_K}$, where $\pi_a(U)=(1-a)\sum_jU_ja^j\in C_a$ and $\pi_b(V)\in C_b$. Also $|a^{N_K}x_K|\le a^{N_K}\sup_\Omega|x|\to0$, because $\Omega$ is bounded.
Hence $x_0=\pi_a(U)+\rho_0\pi_b(V)\in S(\rho_0)$. $\square$

*Remarks.* (i) Boundedness of $\Omega$ is essential: $\Omega=I\times\mathbb R$ has the child property. (ii) The hypotheses $I\subset(0,\infty)$ compact and
$(0,0)\notin M$ are exactly what forces $N_K,M_K\to\infty$. (iii) The identity (R) of `NOTE.md` §2,
$S(\rho)=\bigcup_{u,v}\big(a^nS(\rho b^m/a^n)+t_u+\rho s_v\big)$, follows from $C_a=\bigcup_{|u|=n}(t_u+a^nC_a)$ and $C_b=\bigcup_{|v|=m}(s_v+b^mC_b)$. R1 is the
"recurrent family" form of (R).

### Finite cell form CF

*Data.* Edges $\rho_-=e_0<e_1<\dots<e_N=\rho_+$, cells $Q_i=[e_i,e_{i+1}]$, and bounded sets $F_i$, each a finite union of closed intervals. Put $\Omega=\bigcup_iQ_i\times F_i$.
For $\mu=(n,m)\in M$ put $c_\mu=b^ma^{-n}$. Let $A_i=\{\mu: c_\mu e_i\ge e_0,\ c_\mu e_{i+1}\le e_N\}$ be the admissible moves, $J(i,\mu)=\{j: Q_j\cap c_\mu Q_i\ne\emptyset\}$
(touching counts), and $G(i,\mu)=\bigcap_{j\in J(i,\mu)}F_j$. For a component $[p,q]$ of $G(i,\mu)$ and words $u,v$, the **$\rho$-robust child image** is
$$R_i(\mu,u,v,[p,q])=\big[t_u+e_{i+1}s_v+a^np,\ \ t_u+e_is_v+a^nq\big]\qquad(\text{used only when non-empty}).$$
**CF(i):** every component of $F_i$ lies in $\bigcup_{\mu\in A_i}\bigcup_{[p,q]}\bigcup_{u,v}R_i(\mu,u,v,[p,q])$.

**Lemma CF.** If CF($i$) holds for every $i$, then $\Omega$ satisfies the hypothesis of R1, so $F_i\subset S(\rho)$ for every $\rho\in Q_i$.

*Proof.* Let $\rho\in Q_i$ and $x\in F_i$. By CF($i$), $x\in R_i(\mu,u,v,[p,q])$ for some data. Put $\rho'=c_\mu\rho\in c_\mu Q_i\subset I$. Then $\rho'\in Q_j$ for some $j$,
and $j\in J(i,\mu)$. Since $s_v\ge0$ and $e_i\le\rho\le e_{i+1}$, we get $x-t_u-\rho s_v\ge x-t_u-e_{i+1}s_v\ge a^np$ and $x-t_u-\rho s_v\le x-t_u-e_is_v\le a^nq$. So
$x'=(x-t_u-\rho s_v)/a^n\in[p,q]\subset G(i,\mu)\subset F_j$, and $(\rho',x')\in Q_j\times F_j\subset\Omega$. $\square$

With $a,b,e_i$ and all endpoints rational, CF is a finite list of rational inequalities. Covering a closed interval by finitely many closed intervals
is decided exactly by a sweep. CF is sufficient, not necessary: it asks one child to work for the whole cell.

### Box form CF-B (used in R5)

Let $B=[a_-,a_+]\times[b_-,b_+]\subset(0,\frac12)^2$. Replace $c_\mu Q_i$ by $[c^-_\mu e_i,\,c^+_\mu e_{i+1}]$, where $c^-_\mu=b_-^m/a_+^n$ and $c^+_\mu=b_+^m/a_-^n$. Admissibility and
$J,G$ are defined as before. Replace $R_i$ by
$\big[T^+_u+e_{i+1}S^+_v+\max(a^np),\ T^-_u+e_iS^-_v+\min(a^nq)\big]$, where $[T^-_u,T^+_u]\ni t_u(a)$ and $[S_v^-,S_v^+]\ni s_v(b)$ for all parameters in
$B$, and $\max/\min$ are taken over $a^n\in[a_-^n,a_+^n]$. If CF-B($i$) holds for all $i$, then for **every** $(a,b)\in B$ the same $\Omega$ satisfies the hypothesis
of R1 for that pair. The proof is the one above, with each inequality now uniform over $B$; note $S_v^-\ge0$.

*Enclosures.* $a^n,b^m$ are increasing, and $c_\mu$ is increasing in $b$ and decreasing in $a$. The term $(1-a)$ is decreasing, and $(1-a)a^j$ for $j\ge1$ has derivative
$a^{j-1}(j-(j+1)a)>0$ on $(0,\frac12)$. So termwise endpoint values give valid $T^\pm_u$, and likewise $S^\pm_v$. (In fact $t_u$ itself is monotone on $(0,\frac12)$:
it is increasing if $u_0=0$. If $u_0=1$, its derivative is $\le-1+\sum_{j=1}^{n-1}(ja^{j-1}-(j+1)a^j)=-na^{n-1}<0$. So the "monotonicity of $t_u$" in R5 is
correct. My checker uses only the termwise bounds.)

---

## R2 — the explicit pair $a=\frac{1413}{5000}$, $b=\frac{751}{2000}$

**Status: PROVED** (computer-assisted, with my own checker). Extra hypothesis: none. The JSON floats are read as their exact decimal strings (D1).

1. **$(a,b)\in\mathcal R$.** $d_r>\frac12\iff\log(1/r)<\log4\iff r>\frac14$. Both $a=0.2826$ and $b=0.3755$ exceed $\frac14$, so $d_a+d_b>1$.
   $\tau_a\tau_b=\frac{1413}{2174}\cdot\frac{751}{498}=\frac{353721}{360884}=0.98015\ldots<1$ (`facts.txt`).
2. **Non-resonance.** If $\log b/\log a=p/q$ with $p,q\ge1$ (the ratio is positive), then $a^p=b^q$, i.e.
   $1413^p\,2000^q=751^q\,5000^p$. Here $751$ is prime, $1413=3^2\cdot157$, $2000=2^4 5^3$ and $5000=2^35^4$, so $751$ divides the right side and not the left. Contradiction.
3. **$C_a+C_b\supset[0.01,1.98997]$.** The checker `code_blind_A/blind_check.py`, written from the statement of CF above, applies R1 + Lemma CF to
   the stored family $I=[\frac34,\frac32]$, $M=\{(1,1),(2,2),(2,3),(3,4),(4,5)\}$, 2000 cells, $F_i$ as stored. Output (`check_main_dec.txt`):
   ```
   structure ok: edges strictly increasing, e_0=3/4, e_N=3/2; cells whose interval list needed merging: 0; empty cells: 0
   cells checked: 2000
   child images generated: 1209834  (meeting F_i: 1208771)
   cells where move admissible: {'(1, 1)': 1179, '(2, 2)': 359, '(2, 3)': 813, '(3, 4)': 1634, '(4, 5)': 1545}
   failures: 0 (uncovered components), in 0 distinct cells
   rho=1 lies in cell 830 = [999974007818399/1000000000000000, 5001603162312397/5000000000000000]; F_i = [0.01, 1.989974007818399];
   [1/100,198997/100000] inside F_i: True
   RESULT: PASS
   ```
   So $\rho=1\in Q_{830}$ gives $C_a+C_b=S(1)\supset F_{830}=[\frac1{100},\,1.989974007818399]\supset[0.01,1.98997]$. The checker also passes on the
   exact binary values of the doubles (`check_main_bin.txt`: 0 failures) and on the m6 family (`check_m6_{dec,bin}.txt`: 1 209 722 child images, 0 failures).

**Tests that the checker is not vacuous** (`negative_controls.py`, `negative_controls.txt`). The sweep passes unit tests. Every modified family is rejected
(failures are counted as uncovered components, with the number of cells in brackets): dropping move $(4,5)$ gives 399 (133 cells);
replacing each $F_i$ by its convex hull gives 64 (64); lowering the bottom to $0.005$ gives 65 (65); perturbing $a$ to $0.2827$ gives 340 (166).
The **soundness control** raises every top end to $1+e_{i+1}$. That family contains $(e_i,1+e_{i+1})$, although $1+e_{i+1}>\max S(e_i)$, and it fails at **all 2000** cells,
as any sound checker must. (Raising the top by only $10^{-4}$ still passes; the family is not maximal at the top.)

**Certificate-free soundness tests** (these do not use the child relation):
- `consistency_cover.py`, exact part. For every $\rho$, $S(\rho)$ misses $(a+\rho b,\ \min(1-a,\rho(1-b)))$: a point $c+\rho d$ there with $d\le b$ forces
  $c\in(a,1-a)$, and $d\ge1-b$ is impossible. This gap is non-empty for $\rho\in(\frac{a}{1-2b},\frac{1-2a}{b})=(1.13494,1.15792)$. It is non-empty at 116 of the 4000 (cell, edge) pairs
  (cells 1195–1253), and at none of these does $F_i$ meet it. The stored family has holes exactly there.
- `consistency_cover.py`, exact level-$(4,5)$ test. $S(\rho)$ lies in the level-$(4,5)$ cover $\bigcup_{u,v}[t_u+\rho s_v,\,t_u+\rho s_v+a^4+\rho b^5]$. At both edges of
  every cell, every component of $F_i$ lies inside this cover: 0 exceptions in 4000 (cell, edge) pairs, for both families.
- [numerical, float64, tolerance $10^{-10}$] The same test at deeper levels gives 0 violations: $(7,9)$ on all cells (both families), $(8,10)$ on all cells,
  and $(9,12)$ on the 194 multi-interval cells.
- `chain_follow.py`, exact. This is a pointwise implementation of the child relation (all moves, all words, exact membership in $\Omega$). It follows random child
  chains from 400 exact points of $\Omega$ for 30 steps each (12 000 steps). The points include $(1,0.01)$, $(1,1)$ and $(1,1.98997)$. The m6 family gets 100 points × 25 steps.
  It **never** gets stuck (at least 2 children at every step), and the identity $x_0=t_U+\rho_0s_V+a^{N}x_K$ is verified exactly each time. For $(1,1.98997)$ the remainder is at most
  $a^{94}\cdot2.49\approx6\cdot10^{-52}$. See `chain_follow_main_400x30.txt` and `chain_follow_m6.txt`.
- [numerical] `level_cover.py`: the level-$(10,13)$ cover of $C_a+C_b$ (8.4 million intervals) has no gap in $[0,2]$, so it does not falsify R2. This test is weak,
  because the true gaps of $S(1)$ near $0$ are much smaller (Proposition G).

**Corollary** (with R3 or R4, and K2 of `NOTE.md`). $C_a+\lambda C_b$ has non-empty interior for every $\lambda\ne0$ (see R3). By Proposition G and the
Mendes–Oliveira trichotomy (K2), $C_a+C_b$ is an M-Cantorval. The second statement is conditional on K2, which I did not re-check.

---

## R3 — all dilations

**Status: PROVED**, in a stronger form.

*Scaling lemma.* By (R), $S(\rho)\supset a^nS(\rho b^ma^{-n})+t_u+\rho s_v$ for all $n,m\ge0$ and all words. Hence
$\operatorname{int}S(\sigma)\ne\emptyset\Rightarrow\operatorname{int}S(\sigma a^nb^{-m})\ne\emptyset$. For $\lambda<0$, $C_b=1-C_b$ gives $C_a+\lambda C_b=S(|\lambda|)-|\lambda|$. So
it suffices to treat $\lambda>0$: we need $n,m\ge0$ with $\sigma=\lambda b^ma^{-n}\in[\rho_1,\rho_2]$, i.e. $\log\lambda+n\alpha-m\beta\in[\log\rho_1,\log\rho_2]$.

(a) *As stated, without non-resonance.* Let $\ell=\log(\rho_2/\rho_1)\ge\max(\alpha,\beta)$. If $\lambda<\rho_1$, take $m=0$ and $n$ minimal with $\log\lambda+n\alpha\ge\log\rho_1$;
then the value is $<\log\rho_1+\alpha\le\log\rho_2$. If $\lambda>\rho_2$, take $n=0$ and $m$ minimal with $\log\lambda-m\beta\le\log\rho_2$; then the value is $>\log\rho_2-\beta\ge\log\rho_1$.
**Non-resonance is not used.**

(b) *Non-resonant: any $\rho_1<\rho_2$ suffices.* The set $H=\{n\alpha-m\beta:n,m\in\mathbb N_0\}$ is dense in $\mathbb R$. Let $\theta=\beta/\alpha\notin\mathbb Q$, $y\in\mathbb R$ and $0<\varepsilon<\alpha$. By
Weyl, $(m\theta+y/\alpha)\bmod1$ for $m\ge m_0$ is dense, so pick $m\ge(|y|/\alpha+1)/\theta$ with $m\theta+y/\alpha$ within $\varepsilon/\alpha$ of an integer $n$. Then $n\ge1$ and
$|n\alpha-m\beta-y|<\varepsilon$. So $H$ meets the open interval $(\log\rho_1-\log\lambda,\log\rho_2-\log\lambda)$.

(c) *Resonant, $\alpha/\beta=p/q$ in lowest terms.* Then $H=g\mathbb Z$ with $g=\alpha/p$, because $np-mq$ takes every integer value with $n,m\ge0$. So $\rho_2/\rho_1\ge a^{-1/p}$ suffices.
In general it suffices that $H\cap(0,\ell]\neq\emptyset$: step up by that element and down by $\beta$.

*Needed length.* The stored interval $I=[\frac34,\frac32]$ has ratio $2<1/a=3.538\ldots$, so the **stated** condition of R3 does **not** hold for it (D2).
The conclusion for the R2 pair still follows: by (b), using non-resonance from R2; or, without non-resonance, because $\log(b/a)\in H$ (the move $(1,1)$) and
$b/a=\frac{3755}{2826}=1.3287\le2$. Multiply $\lambda<\frac34$ by $b/a$ until it is $\ge\frac34$, and $\lambda>\frac32$ by $b$ until it is $\le\frac32$, then by $b/a$ if needed. The second
argument holds for every pair of the R5 box, since $(b+d)/(a-d)=1.32873\le2$ there.

---

## R4 — structure in $\lambda$

Let $f(\lambda)=\mathrm{Leb}(S(\lambda))$ and let $G=\{a^nb^m:n,m\in\mathbb Z\}$, acting by multiplication.

1. **u.s.c.: PROVED.** For $|\lambda'-\lambda|\le\delta$, $S(\lambda')\subset\overline{N_\delta}(S(\lambda))$, because $C_b\subset[0,1]$. Moreover
   $\mathrm{Leb}(\overline{N_\delta}(K))\downarrow\mathrm{Leb}(K)$ for compact $K$. So $\limsup_{\lambda'\to\lambda}f(\lambda')\le f(\lambda)$.
2. **Invariance: PROVED, two-sided.** (R) with $(n,m)=(1,0)$ at $a\lambda$, and with $(0,1)$ at $\lambda/b$, gives
   $S(a\lambda)=aS(\lambda)\cup(aS(\lambda)+1-a)$ and $S(\lambda/b)=S(\lambda)\cup(S(\lambda)+\lambda\frac{1-b}{b})$.
   A union of two similar copies of a compact set $K$ is null (resp. has empty interior) iff $K$ is. Hence $aZ=Z=b^{-1}Z$, $aP=P=b^{-1}P$, and both
   sets are $G$-invariant. Also $a\,f(\lambda)\le f(a\lambda)\le 2a\,f(\lambda)$.
3. **$Z$ is always a $G_\delta$, and $Z\ne\emptyset\Rightarrow Z$ is a dense $G_\delta$ (non-resonant): PROVED.** $Z=\bigcap_k\{f<1/k\}$, and each set is open by item 1.
   If $\lambda_0\in Z$, then $Z\supset G\lambda_0$, and $\log(G\lambda_0)=\log\lambda_0+\mathbb Z\alpha+\mathbb Z\beta$ is dense.
4. **$P\ne\emptyset\Rightarrow P$ dense (non-resonant): PROVED,** by the same argument.
5. **"$P$ open": NOT PROVED.** What I can prove for non-resonant pairs:
   - $P$ is $F_\sigma$. Indeed $P=\bigcup_{q<r\in\mathbb Q}K_{q,r}$ with $K_{q,r}=\{\lambda:[q,r]\subset S(\lambda)\}$, and each $K_{q,r}$ is closed by compactness.
   - **$P$ is meager or $P=(0,\infty)$.** If $P$ is non-meager, Baire gives some $K_{q,r}$ with non-empty interior, and then R3(b) gives $P=(0,\infty)$.
   - Hence "$P\ne\emptyset\Rightarrow P$ open" is **equivalent** to the dichotomy $P\in\{\emptyset,(0,\infty)\}$. It would exclude a non-resonant pair with both
     $Z\ne\emptyset$ and $P\ne\emptyset$; for such a pair $P$ is dense and meager. I know no proof of this dichotomy and record it as open.
   - For the R2 pair (and every pair of the R5 box), $P=(0,\infty)$, which is open.

---

## R5 — the parameter box

**Status: the box argument is VALID as an argument; CHECKED, 0 failures.** Extra hypotheses: none, provided the enclosures are as in CF-B.

*Assessment.* R1 is applied pair by pair with a **fixed** $\Omega$. CF-B makes every inequality of Lemma CF uniform over $B$, so for each $(a,b)\in B$ the
child property holds. The quantities used are: monotone $a^n$, $b^m$, $c_\mu$; termwise-monotone $t_u$, $s_v$ (monotone in fact, see above); the sign of $p,q$; and $s_v\ge0$.
The target cells must be taken over the **widened** image $[c^-_\mu e_i,c^+_\mu e_{i+1}]$, not over $c_\mu(a_0,b_0)Q_i$. With these points respected, the argument is sound.

*Check.* `blind_check.py --box 1/10000000` on the m6 family, $B=[\frac{1413}{5000}\pm10^{-7}]\times[\frac{751}{2000}\pm10^{-7}]$ (`box_m6_dec.txt`; `box_m6_bin.txt` agrees):
```
cells checked: 2000
child images generated: 1208881  (meeting F_i: 1207826)
failures: 0 (uncovered components), in 0 distinct cells
rho=1 lies in cell 830 ...; [1/100,198997/100000] inside F_i: True
RESULT: PASS
```
On the whole box: $a_\pm,b_\pm>\frac14$, so $d_a+d_b>1$; and $\tau_a\tau_b\le\tau(a_+)\tau(b_+)=0.9801534<1$ ($\tau$ is increasing; `facts.txt`). So every pair of $B$ lies in $\mathcal R$
and satisfies $C_a+C_b\supset[0.01,1.98997]$, and by R3 $C_a+\lambda C_b$ has non-empty interior for all $\lambda\ne0$.
The main family (search margin $10^{-12}$) **fails** this box check: `box_main_dec.txt` reports 839 uncovered components in 194 distinct cells, the first being cell 371.
So the $10^{-6}$ margins of the m6 file are what make R5 work.

---

## Proposition G (own, not asked for): no $S(\rho)$ contains $[0,\varepsilon]$

**Claim.** Let $0<a,b<\frac12$ with $\log b/\log a\notin\mathbb Q$ and $\tau_a\tau_b<1$. Then for every $\rho_0>0$ and $\varepsilon>0$, $[0,\varepsilon]\not\subset S(\rho_0)$.
In particular $S(\rho)\ne[0,1+\rho]$ for every $\rho$, which is K3 for all dilations.

*Proof.* Suppose $[0,\varepsilon]\subset S(\rho_0)$. Points of $C_a$ below $(1-a)a^{n-1}$ lie in $a^nC_a$, and points of $C_b$ below $(1-b)b^{m-1}$ lie in $b^mC_b$. So
$[0,\delta)\subset a^nS(\rho)$ with $\rho=\rho_0b^ma^{-n}$ and $\delta=\min(\varepsilon,(1-a)a^{n-1},\rho_0(1-b)b^{m-1})$. For large $n$ this gives
$S(\rho)\supset[0,\min(\frac{1-a}{a},\rho\frac{1-b}{b}))$. Such $\rho$ (with $n,m\ge N$) are dense, so by closedness $S(\rho)\supset[0,\min(\frac{1-a}a,\rho\frac{1-b}b)]$ for every
$\rho>0$. Now take $\rho\in(a\tau_b,1-2a)$; this interval is non-empty iff $\tau_a\tau_b<1$. The interval $(a+\rho,1-a)$ misses $S(\rho)$, because $c=x-\rho d$ would lie in the gap $(a,1-a)$ of $C_a$.
But $a+\rho<\min(\frac{1-a}a,\rho\frac{1-b}b)$, because $\rho\frac{1-2b}{b}>a$. Contradiction. $\square$

*Consequences.*
- The endpoint $0.01$ in R2 cannot be lowered to $0$. Concretely, $S(1)$ misses $a^n(a+\rho_{n,m},\min(1-a,\rho_{n,m}\frac{1-b}b))$ whenever
  $\rho_{n,m}=b^m/a^n\in(a\tau_b,1-2a)=(0.42617,0.43480)$. The first such pair is $(n,m)=(97,126)$, giving a gap $\approx(4.157,4.164)\cdot10^{-54}$ (`gap_scales.py`, exact).
  Gaps this small are consistent with the level-$(10,13)$ cover of `level_cover.py` showing no gap at all.
- The stored family's multi-interval cells form three runs: cells 371–435 ($\rho\in[0.8529,0.8723]$), 1192–1255 ($[1.1336,1.1591]$) and 1557–1621 ($[1.2865,1.3158]$).
  Each run matches a range where a gap of $S(\rho)$ is forced by the same mechanism:
  - $(a+\rho b,\min(1-a,\rho(1-b)))$ for $\rho\in(1.13494,1.15792)$ (tested exactly above);
  - its image $a(\cdot)$ near $0.2003$–$0.2027$ for $\rho b/a$ in that range, i.e. $\rho\in(0.85414,0.87145)$;
  - its image $a^3(\cdot)$ near $0.016$ for $\rho b^4/a^3$ in that range, i.e. $\rho\in(1.2884,1.3145)$. Spot checks: in cell 1600 the stored hole $(0.016125,0.016193)$
    contains the predicted gap $(0.016126,0.016191)$.

  So the holes are forced, not artefacts. Each run is a little wider than the forced range, as a sufficient family may be.

---

## Discrepancies and caveats

- **D1 (data reading, minor).** The JSON stores endpoints as floats. Read as exact decimals, $F_{830}\ni\frac1{100}$ and R2 holds verbatim. Read as exact binary doubles,
  the left end is $\mathrm{fl}(0.01)=0.01+2.1\cdot10^{-19}$. The checker still passes (0 failures), but it then proves only $[\mathrm{fl}(0.01),1.98997]$ (`check_main_bin.txt`: "inside F_i: False").
  The certificate should state which reading is meant.
- **D2 (R3).** The non-resonance hypothesis is superfluous for the stated length, and under non-resonance the length condition is superfluous. The stored
  interval $[\frac34,\frac32]$ does **not** satisfy the stated condition $\rho_2/\rho_1\ge\max(1/a,1/b)=3.538$. Deducing "all $\lambda$" for the R2 pair therefore needs R3(b) or
  the $b/a\le2$ step, not R3 verbatim. Both are proved above.
- **D3 (R4).** Invariance holds in the stronger two-sided, group form. "$P$ open" is not proved, and is equivalent to $P\in\{\emptyset,(0,\infty)\}$.
- **D4 (R5).** "The conclusion of R2 holds on the box" is true for membership in $\mathcal R$ and for the containment. It is **false** for the clause $\log b/\log a\notin\mathbb Q$,
  since resonant pairs are dense in the box. The all-$\lambda$ extension holds for **every** box pair, resonant or not. So the restriction "for all non-resonant pairs" in the
  `NOTE.md` header is unnecessary.
- No discrepancy found in the stored data. Edges strictly increase from exactly $\frac34$ to exactly $\frac32$, interval lists are sorted and disjoint, and no claimed point lies in a
  provable gap.

## Files (`code_blind_A/`)
`blind_check.py` (CF / CF-B exact checker); `negative_controls.py`; `consistency_cover.py`; `chain_follow.py`; `level_cover.py`; `gap_scales.py`; `facts.py`;
`run_all.sh` (reproduces all outputs).
Outputs: `check_{main,m6}_{dec,bin}.txt`, `box_m6_{dec,bin}.txt`, `box_main_dec.txt`, `negative_controls.txt`, `consistency_*.txt`,
`chain_follow_*.txt`, `level_cover.txt`, `gap_scales.txt`, `facts.txt`.
