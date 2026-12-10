# Constructor F (sixth pass) — reflectionless-products (N060): (AC-atom)

Curated by Paata Ivanisvili

Sixth pass, 2026-12-10. Version 2 (final of this pass). Tags: **[proved]** (complete proof written here; audit pending),
**[conditional on X]**, **[numerical]** (evidence only), **[failed]**. "Proved" allows citing results of the paper
`paper/reflectionless-products/main.tex` (version 5) that were verified in earlier passes (`AUDIT.md`); one-pass (†) results are marked.

Notation as in the paper: $\beta\in(0,1)$, $\sigma=\beta/2$, $k(t)=\operatorname{sign}(t)|t|^{-\beta}$, $k(0)=0$; restricted growth
$\int(1+|t|)^{-1-\beta}d\nu<\infty$; (H1) $\iint_{I\times I}|k(t-\tau)|\,d\nu\,d\nu<\infty$ for bounded intervals $I$; $W_\nu$ the field (eq:field);
$A$ the set of atoms, $\bar A$ its closure, $S=\operatorname{supp}\nu$.

## 0. Summary

**Main result.** (AC-atom) is true, in the sharper form (AC-atom⁺).

* **Theorem I (atoms are isolated)** [proved, §2]. Let $\nu$ be $k$-reflectionless with (H1). Then every atom of $\nu$ is an isolated point of
  $\operatorname{supp}\nu$: for every atom $p$ there is $\varepsilon>0$ with $\nu\big((p-\varepsilon,p+\varepsilon)\setminus\{p\}\big)=0$.
  No lower mass bound, no condition on $\bar A$ and no absolute continuity is assumed.

  *Mechanism (one line).* Integrate $W_\nu=c$ over a window $(p,p+r]$ to the right of the atom: the self-interaction cancels, the atom pushes the
  window to the right with total force $\ge w\,r^{-\beta}\nu((p,p+r])$, and on each particle of the window the only leftward force, that of the mass
  beyond $p+r$, is at most the one-sided pressure $P(r)=\int_{(p+r,p+1/2]}(\tau-p-r)^{-\beta}d\nu(\tau)$ at the right end of the window. **Dividing by the window
  mass** gives $P(r)\ge w\,r^{-\beta}-C$ for **every** small $r>0$. But $P$ is a one-sided Riesz potential with a locally integrable kernel, so its
  Lebesgue average over $r\in(0,s)$ is $O\big(s^{-\beta}\nu((p,p+2s])\big)+O(1)$, while the average of $w\,r^{-\beta}$ is $\frac{w}{1-\beta}s^{-\beta}$. Since
  $\nu((p,p+2s])\to0$, this is impossible. (Proposition TH of the fifth pass averaged the same identity without dividing by the window mass, which
  only gives $m(s)=o(m(2s))$.)
* **Corollary I.1 ((AC-atom) and Lemma AC in full)** [proved, §3]. No atom lies in the interior of $\operatorname{supp}\nu$. Hence, for every open
  interval $J\subset\operatorname{supp}\nu$: $W_\nu=c$ Lebesgue-a.e. on $J$ (in fact everywhere on $J$), $\nu$ is $\sigma$-harmonic on $J$, and $\nu|_J$ has a continuous,
  strictly positive density given by the Poisson formula. (Theorem AC of the paper, now without the no-atom hypothesis.)
* **Corollary I.2 (Problem `prob:full` under (H1): positive answer)** [proved, §3]. If $\nu$ is $k$-reflectionless with (H1) and
  $\operatorname{supp}\nu=\mathbb R$, then $\nu=b\,m_1$, $b>0$. In $\mathbb R^d$: a reflectionless product measure $m_{d-1}\otimes\nu$ with full support and $\nu$
  satisfying (H1) is $b\,m_d$.
* **Corollary I.3 (half-lines)** [proved, §3]. If $\operatorname{supp}\nu=[0,\infty)$ (and (H1)), then $\nu=b\,t_+^{\beta/2}dt$. (Theorem V′ of the paper without its
  hypothesis that no atom lies in $(0,\infty)$.)
* **Corollary I.4 (finitely many gaps under (H1) alone)** [proved; inherits the one-pass markers of Theorem X′ and of Theorem X(ii) (bounded
  components) and X(iii)]. Theorem X, Corollary Y, Theorem AH(a) and Theorem Z(i) of the paper hold with the hypothesis $m_1|_{\operatorname{supp}\nu}\ll\nu$
  deleted. In particular Conjecture `conj:growth` holds for every $k$-reflectionless $\nu$ with (H1) whose support is $[0,\infty)$ minus finitely many
  bounded open intervals.
* **Corollary I.5 (structure under (H1))** [proved, §3]. $\nu=\sum_{a\in A}\nu(\{a\})\delta_a+\rho\,\mathbf 1_{\operatorname{int}S}\,dt+\nu|_{A'}$, where the atoms are
  exactly the isolated points of $S$, $\rho$ is continuous, positive and $\sigma$-harmonic on $\operatorname{int}S$, and $A'=\bar A\setminus A$ (the accumulation points
  of atoms) is a closed set disjoint from $\operatorname{int}S$, carrying the singular continuous part; $\nu|_{A'}$ is non-atomic and vanishes if $A'$ is countable.
* **Remark I.6 (quantitative form: an atom clears a gap)** [proved, §4]. If $p=0$ is an atom of weight $w$ and $g\in(0,\frac1{16}]$ is the length of the gap of
  $\operatorname{supp}\nu$ to its right, then $w\le K_\beta\big(\int_{(g,1/2]}\min\{1,(g/\tau)^\beta\}\,d\nu(\tau)+C_1g^\beta\big)$, with $K_\beta$ depending only on $\beta$ and $C_1$ only on
  $c$ and on $\nu$ outside $[-\frac12,\frac12]$. The right side tends to $0$ as $g\to0$, so this is a lower bound for the gap next to an atom. It is not sharp; it is
  qualitatively consistent with the fifth-pass numerics (gaps around heavy atoms that do not close).
* **Numerics** [numerical, §5]: sign and bookkeeping check of the window identity and of the pressure inequality on the exact 3-periodic configuration of
  Theorem C (rescaled).
* **What remains open** (§6): whether $\nu(A')$ can be positive (a non-atomic part carried by an uncountable closed nowhere dense set of
  accumulation points of atoms; the smallest missing lemma, Lemma NS); equality $W_\nu(b-)=c$ at a non-atom gap endpoint that is a limit of atoms; supports
  with infinitely many gaps; everything without (H1).
* **Corollary I.7** [proved, §3]: every bounded gap of $\operatorname{supp}\nu$ has an isolated endpoint; no union of finitely many (at least two) pairwise
  disjoint nondegenerate closed intervals is the support of a $k$-reflectionless measure with (H1).

---

## 1. Facts used

From the paper (version 5), all verified by two passes unless marked:
* **`lem:pointwise`** (restricted growth + (H1)): $\nu$-a.e. point is admissible, $W_\nu\in L^1_{\rm loc}(\nu)$, and $\nu$ is $k$-reflectionless iff $W_\nu=c$ $\nu$-a.e.
* **Field (§`subsec:field`).** At an admissible $t$, (eq:field) converges absolutely.
* **Atoms are admissible** (§`sec:atomfree`, first paragraph): if $p$ is an atom and $I\supset(p-1,p+1)$ is bounded, then
  $\nu(\{p\})\int_I|k(p-\tau)|\,d\nu(\tau)\le\iint_{I\times I}|k|\,d\nu\,d\nu<\infty$.
* **Invariances** (Remark `rem:dilation`, Remark `rem:K`(a)): translations and $t\mapsto-t$ preserve $k$-reflectionlessness, (H1) and restricted growth.
* For the corollaries only: Theorem AC (= AC0), Remark `rem:AC` (†), Theorem R, Corollaries W′, M′, Theorem V′, Theorem X′ (†), Lemma `lem:contfield`,
  Theorem T.

Theorem I itself uses only the first four items.

---

## 2. Theorem I

**Theorem I** [proved]. *Let $\nu$ be a $k$-reflectionless measure with (H1). Then every atom of $\nu$ is an isolated point of $\operatorname{supp}\nu$.*

The proof is by contradiction. Let $p$ be an atom of weight $w>0$ that is not isolated in $\operatorname{supp}\nu$. Then infinitely many points of
$\operatorname{supp}\nu\setminus\{p\}$ accumulate at $p$ from one side; after the reflection $t\mapsto-t$ we may assume from the right, and after a translation
$p=0$. Put
$$m(r)=\nu((0,r])\qquad(r>0).$$
**$m(r)>0$ for every $r>0$:** there is $x\in\operatorname{supp}\nu\cap(0,r)$, and the open set $(0,r)$ is a neighbourhood of $x$, so $\nu((0,r))>0$.
Also $m(r)<\infty$ (local finiteness) and $m(r)\downarrow\nu(\emptyset)=0$ as $r\downarrow0$ (continuity from above; $m(1)<\infty$).

**Constants.** Let $c$ be the $\nu$-a.e. value of $W_\nu$ (`lem:pointwise`), and
$$N_0=\int_{(0,1/2]}\tau^{-\beta}\,d\nu(\tau)<\infty,\qquad
C_F=4^{\beta}\,\nu\big(\{\tfrac12<|\tau|\le1\}\big)+\frac\beta4\Big(\frac43\Big)^{1+\beta}\int_{|\tau|>1}|\tau|^{-1-\beta}d\nu(\tau)<\infty,\qquad C_1=|c|+C_F .$$
$N_0<\infty$ because the atom $0$ is admissible ($N_0\le\int_{|\tau|<1}|k(0-\tau)|\,d\nu(\tau)$); $C_F<\infty$ by local finiteness and restricted growth.

**Step 1 (splitting the field on a window).** Fix $r\in(0,\frac14]$ and let $\Omega_r=(0,r]$. For every admissible $q\in\Omega_r$, splitting the absolutely convergent
integral (eq:field) over the disjoint sets $\{0\}$, $\Omega_r$, $[-\frac12,0)$, $(r,\frac12]$ and $\{|\tau|>\frac12\}$ gives
$$W_\nu(q)=w\,q^{-\beta}+S_r(q)+L(q)-R_r(q)+F(q),\tag{2.1}$$
$$S_r(q)=\int_{\Omega_r}k(q-\tau)\,d\nu(\tau),\quad L(q)=\int_{[-1/2,0)}(q-\tau)^{-\beta}d\nu(\tau),\quad R_r(q)=\int_{(r,1/2]}(\tau-q)^{-\beta}d\nu(\tau),$$
$$F(q)=\int_{\{|\tau|>1/2\}}\big[k(q-\tau)-k(-\tau)\mathbf 1_{\{|\tau|>1\}}\big]\,d\nu(\tau).$$
Each piece converges absolutely, being part of an absolutely convergent integral. The normalizing term $k(-\tau)\mathbf 1_{\{|\tau|>1\}}$ vanishes on the first four sets
($|\tau|\le\frac12$), the atom contributes $w\,k(q)=w\,q^{-\beta}$ ($q>0$), and $k(q-\tau)=(q-\tau)^{-\beta}$ for $\tau<0<q$, $k(q-\tau)=-(\tau-q)^{-\beta}$ for $\tau>r\ge q$.
*Bound on $F$:* for $q\in(0,\frac14]$ and $\frac12<|\tau|\le1$, $|q-\tau|\ge\frac14$, so $|k(q-\tau)|\le4^\beta$; for $|\tau|>1$, $q-\tau$ and $-\tau$ have the same sign and every point
between them has modulus $\ge|\tau|-\frac14\ge\frac34|\tau|$, so by the mean value theorem $|k(q-\tau)-k(-\tau)|\le\frac\beta4(\frac34|\tau|)^{-1-\beta}$. Hence $|F(q)|\le C_F$.

**Step 2 (the window identity).** Every piece of (2.1) is $\nu$-integrable over $\Omega_r$:
* $\int_{\Omega_r}q^{-\beta}d\nu(q)\le N_0$;
* $\int_{\Omega_r}|S_r|\,d\nu\le\iint_{\Omega_r\times\Omega_r}|k(q-\tau)|\,d\nu\,d\nu<\infty$ and $\int_{\Omega_r}L\,d\nu,\ \int_{\Omega_r}R_r\,d\nu\le\iint_{[-1/2,1/2]^2}|k(q-\tau)|\,d\nu\,d\nu<\infty$, by (H1)
  (with the convention $k(0)=0$ the diagonal, which carries the atoms of $\nu|_{\Omega_r}$, contributes nothing);
* $|F|\le C_F$ and $\nu(\Omega_r)<\infty$.

By Fubini's theorem (absolute convergence by (H1)) and $k(q-\tau)=-k(\tau-q)$, $\int_{\Omega_r}S_r\,d\nu=0$. By `lem:pointwise`, $\nu$-a.e. $q\in\Omega_r$ is admissible with
$W_\nu(q)=c$, so $\int_{\Omega_r}(W_\nu-c)\,d\nu=0$. Integrating (2.1):
$$\int_{\Omega_r}R_r\,d\nu=w\int_{\Omega_r}q^{-\beta}d\nu(q)+\int_{\Omega_r}L\,d\nu+\int_{\Omega_r}(F-c)\,d\nu\ \ge\ \big(w\,r^{-\beta}-C_1\big)\,m(r),\tag{2.2}$$
using $q^{-\beta}\ge r^{-\beta}$ on $\Omega_r$, $L\ge0$, and $F-c\ge-C_1$. (This is (eq:THone) of the paper.)

**Step 3 (divide by the window mass: a pointwise pressure bound).** For $r\in(0,\frac14]$ let
$$P(r)=\int_{(r,1/2]}(\tau-r)^{-\beta}\,d\nu(\tau)\in[0,\infty].$$
For $q\in\Omega_r$ and $\tau\in(r,\frac12]$ we have $\tau-q\ge\tau-r>0$, hence $(\tau-q)^{-\beta}\le(\tau-r)^{-\beta}$ and $R_r(q)\le P(r)$. So the left side of (2.2) is at most
$P(r)\,m(r)$, and since $0<m(r)<\infty$,
$$P(r)\ \ge\ w\,r^{-\beta}-C_1\qquad\text{for every }r\in(0,\tfrac14].\tag{2.3}$$

**Step 4 (Lebesgue average of the pressure).** The function $(r,\tau)\mapsto\mathbf 1_{\{0<r<\tau\le1/2\}}(\tau-r)^{-\beta}$ is nonnegative and Borel, so $P$ is Borel on
$(0,\frac14]$ and, for $0<s\le\frac18$, Tonelli's theorem gives
$$\int_0^sP(r)\,dr=\int_{(0,1/2]}h_s(\tau)\,d\nu(\tau),\qquad h_s(\tau)=\int_0^{\min(s,\tau)}(\tau-r)^{-\beta}dr .$$
* If $0<\tau\le2s$: $h_s(\tau)\le\int_0^\tau(\tau-r)^{-\beta}dr=\frac{\tau^{1-\beta}}{1-\beta}\le\frac{(2s)^{1-\beta}}{1-\beta}$.
* If $2s<\tau\le\frac12$: for $0<r<s$, $\tau-r>\tau-s>\frac\tau2$, so $h_s(\tau)\le2^\beta s\,\tau^{-\beta}$.

Hence
$$\int_0^sP(r)\,dr\ \le\ \frac{(2s)^{1-\beta}}{1-\beta}\,m(2s)+2^\beta N_0\,s .\tag{2.4}$$
On the other hand, by (2.3),
$$\int_0^sP(r)\,dr\ \ge\ \int_0^s\big(w\,r^{-\beta}-C_1\big)\,dr=\frac{w\,s^{1-\beta}}{1-\beta}-C_1s .\tag{2.5}$$

**Step 5 (contradiction).** Combining (2.4) and (2.5) and multiplying by $(1-\beta)s^{\beta-1}$:
$$w\ \le\ 2^{1-\beta}\,m(2s)+(1-\beta)\big(C_1+2^\beta N_0\big)\,s^\beta\qquad(0<s\le\tfrac18).\tag{2.6}$$
As $s\downarrow0$, $m(2s)\to0$ and $s^\beta\to0$, so $w\le0$, contradicting $w>0$. $\blacksquare$

**Remarks on the proof.**
* (i) **Where the hypotheses enter.** (H1): `lem:pointwise` ($W_\nu=c$ $\nu$-a.e., $W_\nu\in L^1_{\rm loc}(\nu)$), admissibility of the atom ($N_0<\infty$), the antisymmetry
  $\int_{\Omega_r}S_r\,d\nu=0$ and the integrability of $L$, $R_r$ on the window. Reflectionlessness: only through $W_\nu=c$ $\nu$-a.e. on $(0,\frac14]$. Restricted growth:
  for $C_F$ and inside `lem:pointwise`. No property of $\nu$ to the left of $0$ is used beyond $L\ge0$ (mass on the left pushes the window to the right too).
* (ii) **Physical reading.** (2.2) is the force balance of the window $(0,r]$: internal forces cancel; the atom and all the mass on the left push it to the
  right; only the mass beyond $r$ pushes back, and on each particle of the window by at most the pressure $P(r)$ felt at the right end. So the pressure
  $P(r)$ must exceed the push $w\,r^{-\beta}$ of the atom at distance $r$, **for every $r$**. A measure whose one-sided potential with the locally integrable kernel
  $|x|^{-\beta}$ dominates the potential $w|x|^{-\beta}$ of a point mass on a whole interval $(0,s)$, in Lebesgue average, must carry mass comparable to $w$ in
  $(0,2s]$; near the atom there is no such mass.
* (iii) **Relation to Proposition TH (fifth pass, †).** The fifth pass averaged (2.2) over $r\in[s,2s]$ with $m(r)$ kept on both sides; bounding $m(r)$ by
  $m(2s)$ on the left and by $m(s)$ on the right only gives $m(s)\le\varepsilon(s)m(2s)$. Dividing (2.2) by $m(r)$ **before** averaging (Step 3) removes the mass of the
  window from the comparison and leaves the full weight $w$ on the right side. Theorem I contains Proposition TH (the one-sided mass is eventually $0$)
  and Corollary AC1.
* (iv) **The chain heuristic made rigorous.** For a one-sided chain $q_n\downarrow0$ of atoms of weights $w_n$ (and nothing else in $(0,q_1]$), (2.3) for
  $r\in(q_{n+1},q_n)$ is, heuristically, the nearest-neighbour balance $w_n(q_n-r)^{-\beta}\gtrsim w\,r^{-\beta}$, and (2.6) with $s=q_N/2$ reads
  $w\le2^{1-\beta}\sum_{n\ge N}w_n+O(q_N^\beta)$, impossible for large $N$. This is the heuristic of `constructor_E.md` §5.2, now for arbitrary measures (clusters,
  densities, singular parts, atoms at all scales).

---

## 3. Consequences

Throughout, $\nu$ is $k$-reflectionless with (H1), $c$ the $\nu$-a.e. value of $W_\nu$, $S=\operatorname{supp}\nu$.

**Corollary I.1 ((AC-atom), (AC-atom⁺), Lemma AC in full)** [proved].
* (a) Every atom is an isolated point of $S$ (Theorem I), and the isolated points of $S$ are exactly the atoms.
* (b) No atom lies in $\operatorname{int}S$; more strongly, $\bar A\cap\operatorname{int}S=\emptyset$.
* (c) For every open interval $J\subset S$: $W_\nu=c$ at every point of $J$ (every point of $J$ is admissible), $\nu$ is $\sigma$-harmonic on $J$, and
  $\nu|_J=\rho\,dt$ with $\rho$ continuous and strictly positive on $J$, given on every bounded open $I$ with $\bar I\subset J$ by the Poisson formula (eq:Poisson).

*Proof.* (a) Theorem I. Conversely, if $x$ is isolated in $S$, then $(x-\varepsilon,x+\varepsilon)\cap S=\{x\}$ for some $\varepsilon>0$ and $0<\nu((x-\varepsilon,x+\varepsilon))=\nu(\{x\})$.
(b) A point $x\in\operatorname{int}S$ has a neighbourhood contained in $S$, so it is not isolated in $S$, hence not an atom by (a). If $x\in\bar A\cap\operatorname{int}S$, pick
$\varepsilon>0$ with $(x-\varepsilon,x+\varepsilon)\subset S$; this neighbourhood of $x\in\bar A$ contains an atom, which lies in $\operatorname{int}S$: impossible.
(c) $J$ contains no atom by (b), so Theorem AC (two passes) gives $W_\nu=c$ Lebesgue-a.e. on $J$, $\sigma$-harmonicity, the continuous positive density and the
Poisson formula. On every bounded open $I$ with $\bar I\subset J$ the density is bounded, so by `lem:contfield` every point of $I$ is admissible and $W_\nu$ is
continuous on $I$; being $c$ a.e., it is $c$ everywhere on $I$, hence on $J$. (This is the argument of Remark `rem:AC`, written out.) $\square$

By Theorem R(d) of the paper, (c) is exactly the statement that the fourth version listed as missing ("$W_\nu$ is Lebesgue-a.e. constant on every open
interval $J\subset\operatorname{supp}\nu$"), and (b) is (AC-atom) of the fifth pass.

**Corollary I.2 (Problem `prob:full` under (H1))** [proved]. *If $\nu$ is $k$-reflectionless, satisfies (H1) and $\operatorname{supp}\nu=\mathbb R$, then $\nu=b\,m_1$
for some $b>0$.* Equivalently (Theorem A), if $m_{d-1}\otimes\nu$ is a reflectionless product measure for the $s$-Riesz transform, $s\in(d-1,d)$, with
$\operatorname{supp}(m_{d-1}\otimes\nu)=\mathbb R^d$ and $\nu$ satisfying (H1), then $m_{d-1}\otimes\nu=b\,m_d$.

*Proof.* Corollary I.1(c) with $J=\mathbb R$ gives $W_\nu=c$ a.e. on $\mathbb R$; Proposition M gives $\nu=b\,m_1$, and $b>0$ since $\nu\ne0$. (Alternatively: $\mathbb R$ has no isolated
points, so $\nu$ has no atoms by I.1(a), and Corollary W′ applies.) In $\mathbb R^d$: $\operatorname{supp}(m_{d-1}\otimes\nu)=\mathbb R^{d-1}\times\operatorname{supp}\nu$, and
$m_{d-1}\otimes m_1=m_d$. $\square$

This answers Problem `prob:full` positively under (H1). Before this pass it was known under (H1) only when the closure of the atoms is Lebesgue-null
(Corollary M′); without (H1) the problem stays open.

**Corollary I.3 (half-lines)** [proved]. *If $\operatorname{supp}\nu=[0,\infty)$, then $\nu=b\,t_+^{\beta/2}dt$ for some $b>0$.* In $\mathbb R^d$: a reflectionless
product measure whose support is a closed half-space, with $\nu$ satisfying (H1), is a rigid image of $b\,(x_d)_+^{(s-d+1)/2}dm_d$.

*Proof.* No atom lies in $(0,\infty)=\operatorname{int}S$ (Corollary I.1(b)); Theorem V′ (two passes) applies. (Theorem V′ itself excludes an atom at $0$; so does
Theorem I, since $0$ is a limit of $S$ from the right.) The case $(-\infty,0]$ follows by reflection. $\square$

**Corollary I.4 (finitely many gaps)** [proved; it inherits the one-pass marker of Theorem X′ and the markers of Theorem X(ii) (representation on the
bounded components, density bound) and X(iii)]. *Theorem X, Corollary Y, Theorem AH(a) and Theorem Z(i) hold with the hypothesis
$m_1|_{\operatorname{supp}\nu}\ll\nu$ deleted (only (H1) and $k$-reflectionlessness remain).*

*Proof.* Theorem X′ proves these statements under the hypothesis that no atom lies in the interior of $\operatorname{supp}\nu$ (in Z(i): in $(q,\infty)$), which
always holds by Corollary I.1(b). $\square$

In particular, for every $k$-reflectionless $\nu$ with (H1) whose support is $[0,\infty)$ minus finitely many bounded open intervals,
$\nu([0,R])=\frac b{1+\beta/2}R^{1+\beta/2}+O(R^{\beta/2})$ and Conjecture `conj:growth` holds; no support $[0,p]\cup[q,\infty)$ ($0<p<q$) occurs; and
$\{p_0,p_1\}\cup[q,\infty)$ is the support of such a measure iff $(q-p_0)/(q-p_1)>r_*(\beta)$, the measure then being unique up to a positive factor.

**Corollary I.5 (structure under (H1))** [proved]. Let $A'=\bar A\setminus A$ (the set of accumulation points of atoms). Then:
* (a) $A'$ is closed, $A'\cap\operatorname{int}S=\emptyset$ (so $A'$ has empty interior), $A'\subset S$, and $A'$ contains no atom;
* (b) $\nu=\sum_{a\in A}\nu(\{a\})\,\delta_a+\rho\,\mathbf 1_{\operatorname{int}S}\,dt+\nu|_{A'}$, with $\rho$ as in Corollary I.1(c) on each component of $\operatorname{int}S$;
* (c) $\nu|_{A'}$ is non-atomic, it carries the singular continuous part of $\nu$, and it vanishes if $A'$ is countable;
* (d) every atom $a$ is the common endpoint of two components of $\mathbb R\setminus S$ (one of them possibly unbounded), and every bounded component of
  $\mathbb R\setminus S$ has an atom at one of its endpoints (Theorem T(iii)).

*Proof.* (a) Each atom is isolated in $S\supseteq\bar A$, hence isolated in $\bar A$; so $A$ is open in $\bar A$ and $A'=\bar A\setminus A$ is closed. A point of $A'$ is a limit of
atoms different from it, and $A'\cap A=\emptyset$ by definition. $A'\cap\operatorname{int}S\subset\bar A\cap\operatorname{int}S=\emptyset$ by Corollary I.1(b); a closed set disjoint from
$\operatorname{int}S$ and contained in $S$ has empty interior.
(b) $\mathbb R$ is the disjoint union of $\mathbb R\setminus\bar A$, $A$ and $A'$. By Theorem R(a), on each component $O$ of $\mathbb R\setminus\bar A$, $\nu|_O$ is carried by
$\Lambda_O=S\cap O$, it is absolutely continuous, and its density is continuous and positive on $\operatorname{int}\Lambda_O=(\operatorname{int}S)\cap O$; the at most two
endpoints of $\Lambda_O$ in $O$ are not atoms and carry no mass. Since $\operatorname{int}S\cap\bar A=\emptyset$, $\operatorname{int}S=\bigcup_O(\operatorname{int}S\cap O)$, so
$\nu|_{\mathbb R\setminus\bar A}=\rho\,\mathbf 1_{\operatorname{int}S}\,dt$.
(c) By (b), $\nu-\nu|_{A'}$ is the sum of a purely atomic and an absolutely continuous measure, so the singular continuous part of $\nu$ is that of $\nu|_{A'}$; a
non-atomic measure on a countable set is $0$.
(d) An atom $a$ is isolated in $S$, so $(a-\varepsilon,a)$ and $(a,a+\varepsilon)$ lie in $\mathbb R\setminus S$ for some $\varepsilon>0$. The second statement is Theorem T(iii). $\square$

So, under (H1), a reflectionless product measure consists of isolated hyperplanes, slabs or half-spaces with continuous positive $\sigma$-harmonic
densities on their interiors, and possibly a non-atomic part carried by the closed nowhere dense set of hyperplane positions at which hyperplanes
accumulate. In the examples of the paper that we checked (Theorems C, J, L, X, Z), $A'=\emptyset$ or $A'=\{0\}$ (Theorem L), so $\nu|_{A'}=0$.

---

## 4. A quantitative form: an atom clears a gap

**Remark I.6** [proved]. Let $p$ be an atom of weight $w$, translate to $p=0$, and let $g=\inf\{r>0:\nu((0,r])>0\}$, the length of the gap of $S$ to the right of
$p$ ($g>0$ by Theorem I). Suppose $g\le\frac1{16}$. Then, with $C_1$ as in §2 and $K_\beta=2^\beta\max\{4^\beta3^{1-\beta}/(1-\beta),\,2^\beta\}$,
$$w\ \le\ K_\beta\Big(\int_{(g,1/2]}\min\Big\{1,\Big(\frac g\tau\Big)^\beta\Big\}\,d\nu(\tau)+C_1\,g^\beta\Big).\tag{4.1}$$
The right side tends to $0$ as $g\to0$ with the rest of $\nu$ fixed (dominated convergence), so (4.1) is a lower bound for the gap next to an atom in terms
of its weight and of the mass and field around it. It is not sharp (owner directive: constants not pursued).

*Proof.* For $r\in(g,\frac14]$, $\nu((0,r])>0$, so (2.3) holds (Steps 1–3 of §2 use only $m(r)>0$ for the given $r$). Integrate over $r\in(g,2g)$. By Tonelli,
$\int_g^{2g}P(r)\,dr=\int_{(g,1/2]}h(\tau)\,d\nu(\tau)$ with $h(\tau)=\int_g^{\min(2g,\tau)}(\tau-r)^{-\beta}dr$. For $g<\tau\le4g$, $h(\tau)\le(\tau-g)^{1-\beta}/(1-\beta)\le(3g)^{1-\beta}/(1-\beta)$; for
$\tau>4g$, $\tau-r\ge\tau-2g\ge\tau/2$, so $h(\tau)\le2^\beta g\,\tau^{-\beta}$. The lower bound is $\int_g^{2g}(wr^{-\beta}-C_1)dr\ge g\big(w(2g)^{-\beta}-C_1\big)$. Hence
$$w\,2^{-\beta}g^{1-\beta}-C_1g\le\frac{(3g)^{1-\beta}}{1-\beta}\nu((g,4g])+2^\beta g\int_{(4g,1/2]}\tau^{-\beta}d\nu(\tau),$$
and multiplying by $2^\beta g^{\beta-1}$ and using $\min\{1,(g/\tau)^\beta\}\ge4^{-\beta}$ on $(g,4g]$ gives (4.1). $\square$

**Corollary I.7 (gaps are flanked by isolated points)** [proved]. *Every bounded component $(u,v)$ of $\mathbb R\setminus\operatorname{supp}\nu$ has an endpoint that is an
isolated point of $\operatorname{supp}\nu$ (an atom). In particular $\operatorname{supp}\nu$ is not a union of at least two, but finitely many, pairwise disjoint
nondegenerate closed intervals (bounded or unbounded).*

*Proof.* Theorem T(iii) gives an atom at $u$ or $v$; it is isolated by Theorem I. A union of finitely many pairwise disjoint nondegenerate closed intervals has no
isolated points, and if there are at least two of them, it has a bounded gap. $\square$

The paper proves the first statement inside the class of Theorem X (Theorem X(iv): "every bounded gap of $\operatorname{supp}\nu$ has an isolated atom of $\nu$ at one
of its endpoints", under $m_1|_{\operatorname{supp}\nu}\ll\nu$ and finitely many gaps); Corollary I.7 removes both restrictions. Its second statement contains the part of
Corollary Y that excludes supports $[0,p]\cup[q,\infty)$, now under (H1) alone and for any number of components.

---

## 5. Numerics [numerical]

Evidence only; no statement above uses it. Script `code_F/check_window.py`, output `code_F/check_window_output.txt` (one thread, under one second).
The configuration is the exact 3-periodic reflectionless measure of Theorem C ($\delta=\frac14$, weights $a=-A_2(\delta)$, $b=A_1(\delta)$ from Hurwitz zeta values, as in
`code_hostile_E/test_energy_discrete.py`), rescaled by $\lambda=\frac1{40}$ so that the atom $p=0$ of weight $w=a$ has its first neighbour at $g=\frac1{32}$ and nine atoms lie
in $(0,\frac14]$; far sums are truncated at $|\tau|\le150$ with a continuum tail correction. For $\beta\in\{0.3,0.5,0.8\}$:
* (A) **decomposition (2.1)**: at every atom $q$ of the windows $(0,r]$, $r\in\{0.05,0.1,0.25\}$, the five pieces add up to $c=W(0)$, computed independently, within
  $1\times10^{-4}$ (truncation error). This checks the signs of the pieces ($-R_r$, $+L$, the atom term). Here $c=0$ by the symmetry $t\mapsto-t$ of the configuration.
* (B) **antisymmetry and (2.2)**: $\sum_qw_qS_r(q)=0$ to $10^{-14}$; both sides of (2.2) agree to $10^{-5}$ relative.
* (C) **pressure inequality (2.3)**: holds on a grid of about 6000 values of $r\in[g,\frac14]$ (where $m(r)>0$). In this configuration the crude constant $C_1$ (about
  $40$–$110$) exceeds $w\,r^{-\beta}$ for all $r\ge g$, so (2.3) is trivially true; the meaningful checks are $\min_rP(r)/(w\,r^{-\beta})=5.38,\ 3.91,\ 2.62$ and the
  sharp form $P(r)\ge Q(r)=m(r)^{-1}\sum_{q\le r}w_q\,(w\,q^{-\beta}+L+F-c)(q)$ (before the crude bounds), whose minimum ratio is $1.0000009$, $1.0000004$, $1.0000001$, attained at
  $r=g$ (one-atom window, where (2.3) before the crude bounds is an identity).
* (D) **gap bound (4.1)**: holds with a large margin ($w\approx1$ against a right side of order $10^2$); it is far from sharp, as stated.

The first run of the script had a bug (it evaluated $k(0)$ as `nan`, which silently voided check (A)); it was fixed before the recorded output.

---

## 6. What remains open; the smallest missing lemmas

The target (AC-atom) is reached, in the sharper form (AC-atom⁺), under (H1). What remains of Problem N060 under (H1) is the part of the measure carried
by the accumulation points of atoms.

**Missing Lemma NS (no mass on accumulation points of atoms).** *If $\nu$ is $k$-reflectionless with (H1), then $\nu(A')=0$, where $A'=\bar A\setminus A$.*
Equivalently (Corollary I.5): $\nu=\sum_a\nu(\{a\})\delta_a+\rho\,\mathbf 1_{\operatorname{int}\operatorname{supp}\nu}\,dt$, with $\rho$ continuous, positive and $\sigma$-harmonic on
$\operatorname{int}\operatorname{supp}\nu$.
* *Known cases* [proved]: $A'$ countable (Corollary I.5(c)); in particular finitely many atoms, or atoms accumulating at finitely many points (Theorem L).
* *Evidence for*: the examples of the paper that we checked (Theorems C, J, L, X, Z: $A'=\emptyset$ or $\{0\}$). Near a point of $A'$, every atom is isolated, and by (4.1) its weight is controlled by the
  mass around it at the scale of its gaps, so near $A'$ the atoms are light compared with that mass.
* *Evidence against*: none found; no construction attempted. No result of the paper or of this pass excludes a closed nowhere dense set $C$ (possibly of
  positive Lebesgue measure) carrying a non-atomic part of $\nu$, with isolated atoms in the complementary intervals of $C$ accumulating at every point of $C$.
  The pressure argument of §2 needs the singular push $w\,r^{-\beta}$ of an atom, which a non-atomic part of $\nu$ on $C$ does not provide.
* *Status of the companion statements*: Corollary T′ (one pass) gives $W_\nu(b-)=c$ at a non-atom gap endpoint $b$ unless $b$ is a limit of atoms from the side
  of the support, i.e. unless $b\in A'$; equality there is open and would follow from Lemma NS in the cases where $b$ then has an atom-free one-sided
  neighbourhood in the support.

**Other open items.** Supports with infinitely many gaps (they occur: Theorems C and L) are not classified. Everything without (H1) is outside this
pass: the proof of Theorem I uses (H1) through `lem:pointwise`, the admissibility of the atom ($N_0<\infty$), the antisymmetry $\int_{\Omega_r}S_r\,d\nu=0$ and the
integrability of $L$ and $R_r$ on the window (Remark (i) of §2). Problem `prob:full` without (H1) remains open.

---

## 7. Novelty

* As far as we can tell, Theorem I and its corollaries are new. No literature search beyond the paper and the project files was made; third-party
  sources were not consulted. Within the project, (AC-atom) was the open statement singled out after the fifth pass (paper, discussion after Corollary
  T′; `constructor_E.md` §5.4, which reduced (AC-atom⁺) to a polynomial lower mass bound and noted that window averaging gives "an upper bound but no lower
  bound").
* The window identity (2.2) is (eq:THone) of Proposition TH (fifth pass, one pass); its window-averaging device is that of the proof of Theorem T, which the
  paper attributes to the blind reconstruction of the fourth pass. The new step is elementary: bound the leftward force on every particle of the window by
  the one-sided pressure $P(r)$ at the right end of the window, divide by the window mass (Step 3), and only then average in $r$ (Step 4). This removes the
  need for any lower mass bound: the pointwise inequality (2.3) is incompatible with the local integrability of the kernel $|x|^{-\beta}$ against $\nu$ near the atom.
* Theorem I makes rigorous the chain heuristic of `constructor_E.md` §5.2 for arbitrary measures, and it makes Theorem R(c), Proposition FAT, Proposition E,
  Proposition TH and Corollary AC1 vacuous or superseded.

---

## 8. Ledger

| # | Statement | Tag | Depends on |
|---|---|---|---|
| I | Under (H1), every atom of a $k$-reflectionless $\nu$ is an isolated point of $\operatorname{supp}\nu$ (AC-atom⁺) | [proved] §2 | `lem:pointwise`, admissibility of atoms, invariances |
| I.1 | (AC-atom); $\bar A\cap\operatorname{int}S=\emptyset$; Lemma AC in full ($W_\nu=c$ everywhere on open $J\subset S$, continuous positive $\sigma$-harmonic density) | [proved] §3 | I, Theorem AC, `lem:contfield` |
| I.2 | `prob:full` under (H1): $\operatorname{supp}\nu=\mathbb R\Rightarrow\nu=b\,m_1$; full-support product measures are $b\,m_d$ | [proved] §3 | I.1, Proposition M, Theorem A |
| I.3 | $\operatorname{supp}\nu=[0,\infty)\Rightarrow\nu=b\,t_+^{\beta/2}dt$; half-space version | [proved] §3 | I.1, Theorem V′ |
| I.4 | Theorems X, AH(a), Z(i) and Corollary Y under (H1) alone; `conj:growth` for finitely many gaps | [proved], one-pass markers of Theorem X′ and X(ii)–(iii) inherited | I.1, Theorem X′ |
| I.5 | Structure: atoms = isolated points of $S$; $\nu=$ atoms $+\rho\mathbf 1_{\operatorname{int}S}dt+\nu|_{A'}$; $A'$ closed, nowhere dense | [proved] §3 | I, Theorem R(a), T(iii) |
| I.6 | Quantitative gap bound (4.1) next to an atom | [proved] §4 | Steps 1–3 of §2 |
| I.7 | Every bounded gap has an isolated endpoint; no union of finitely many ($\ge2$) disjoint nondegenerate closed intervals is a support | [proved] §3 | I, Theorem T(iii) |
| N | Sign/bookkeeping checks of (2.1)–(2.3), (4.1) on Theorem C's configuration | [numerical] §5 | `code_F/` |
| NS | $\nu(A')=0$ (no mass on accumulation points of atoms) | open; [proved] if $A'$ countable | §6 |
| — | Everything without (H1), including `prob:full` | open | — |
