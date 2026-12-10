# Hostile audit E (fifth pass) — reflectionless-products (N060)

Curated by Paata Ivanisvili

Auditor: hostile auditor, fifth pass, 2026-12-10. Audited: `constructor_E.md` (version 2, 509 lines, md5 `c25d0d56cb0ed7d8960d0cab63dce48b`) and
`code_E/`, against the paper `paper/reflectionless-products/main.tex` (version 4), `NOTE.md`, `AUDIT.md` and `constructor_D.md` §6. Code of this
audit: `code_hostile_E/` (mpmath and numpy, one core). Third-party sources were read in `/tmp` only. Following the owner directive, no explicit
constants were chased.

STATUS: COMPLETE.

## 0. Verdict

**Overall: VALID WITH FIXES.** No fatal, serious or moderate error was found. Every [proved] item survived a line-by-line check of signs, limit
interchanges, null sets and the hypotheses of the cited results. The six fixes (m1–m6) are minor and fully specified in §1. Only m5 changes a
statement: it adds the zero measure to one sentence of §0. The mechanism is sound. Displacement convexity, together with the concave exterior
potential, turns the $\nu$-a.e. identity $W_\nu=c$ into minimality of $\nu|_I$. Minimality gives the Frostman inequality, and on an atom-free
interval inside the support the Frostman inequality gives $W_\nu=c$ Lebesgue-a.e. The tags are accurate: no [proved] item depends on numerics or
on the open lemma (AC-atom).

Numerically, the signs and the vanishing first variation were confirmed on an explicit reflectionless configuration (the 3-periodic measure of
Theorem C). The three stored outputs of `code_E/` were reproduced byte for byte, and three table entries of §6 were recomputed with independent code.

| # | Claim in `constructor_E.md` | Verdict |
|---|---|---|
| 1 | Theorem MP (§2, Steps 1–5): $V=\max_{\bar I}V$ at $\nu$-a.e. point of an atom-free $I$; $\nu_I$ minimizes $\Phi$ on $\mathcal K$ | **VALID** |
| 2 | Theorem MP, Remark (ii): uniqueness of the minimizer | **VALID** |
| 3 | Theorem MP, Remarks (i), (iii), (iv) | **VALID**; wording and credits in (iii), (iv): m6 |
| 4 | Theorem AC0 | **VALID** |
| 5 | Lemma 3.1 (strict cusp minimum of $V$ at an atom) | **VALID** |
| 6 | Theorem S (a)–(d) | **VALID** |
| 7 | Corollary W′ | **VALID** in §4; the §0 restatement **VALID WITH FIXES** (m5) |
| 8 | Corollary FS: `prob:full` under (H1) when $\bar A$ is countable | **VALID** |
| 9 | Theorem HL′′ | **VALID** |
| 10 | Corollary T′ | **VALID WITH FIXES** (m3; inherits the dagger of `lem:dirichlet`(c), m4) |
| 11 | Theorem G′ | **VALID** (inherits the paper's daggers on Theorem X(ii), density bound, and X(iii); m4) |
| 12 | Lemma AC in full when $\bar A$ is countable ("finitely many atoms") | **VALID** |
| 13 | Proposition TH | **VALID** |
| 14 | Corollary AC1 | **VALID** |
| 15 | Proposition FAT | **VALID** |
| 16 | Proposition E | **VALID** |
| 17 | §5.1, closing description of a counterexample | **VALID WITH FIXES** (m1) |
| 18 | §5.3, monotone minimality (every reflectionless $\nu$ with (H1) minimizes $\Phi$ among its monotone rearrangements) | **VALID** |
| 19 | §5.3, "no contradiction from the potential alone" (untagged) | **VALID WITH FIXES** (m2) |
| 20 | (AC-atom) $\Leftrightarrow$ Lemma AC (§5); (AC-atom⁺) $\Leftrightarrow$ polynomial lower bound (§5.4) | **VALID** (the second is a direct reformulation of Proposition TH) |
| 21 | §6, numerics | **VALID** as evidence: reproduced; three entries confirmed independently |
| 22 | §0, §2 Remark (iv), §7: novelty and credits | **VALID WITH FIXES** (m6) |

## 1. Findings by severity

### Fatal, serious, moderate

None.

### Minor (all fully specified)

**m1 (§5.1, closing paragraph).** "Correspondingly, $V$ has a strict local minimum at a dense set of points of $J$ (Lemma 3.1)" is false as
written. The complementary intervals of $\bar A$ in $J$ contain no atom, and $V$ is constant on each of them (Theorem AC0). Replace by:
"Correspondingly, $V$ has a strict local minimum at every atom, hence on a dense subset of $\bar A\cap J$ (Lemma 3.1)."

**m2 (§5.3, second bullet).** The function $\sum_jw_j|x-q_j|^{1-\beta}$ does have a strict cusp minimum at every $q_j$ once
$\sum_{i>j}w_i<w_j/2$. Near $q_j$ the sum over $i<j$ is Lipschitz, and the sum over $i>j$ changes by at most $\sum_{i>j}w_i|x-q_j|^{1-\beta}$.
But its derivative does not vanish on intervals, so it does not exhibit the other stated property, "$V'$ supported in a fat nowhere dense set".
Replace the example by the following one.

Let $K$ be a nowhere dense compact set of positive length every nonempty portion of which has positive length (a Smith–Volterra–Cantor set),
and let $\Lambda(x)=|K\cap(-\infty,x]|$. Let $\{q_j\}$ be dense in $K$, consisting of points that are limits of $K$ from both sides, and choose
$w_j>0$ with $\sum_{i>j}w_i<w_j/2$. Then $V(x)=\sum_jw_j|\Lambda(x)-\Lambda(q_j)|^{1-\beta}$ has the following properties:
* $V$ is absolutely continuous (an absolutely continuous function of the Lipschitz nondecreasing $\Lambda$);
* $V$ is constant on each complementary interval of $K$, so $V'=0$ off $K$;
* $V$ has a strict local minimum at every $q_j$: $\Lambda$ is continuous and strictly increasing at $q_j$, and the outer function has strict
  minima at the distinct points $\Lambda(q_j)$.

The conclusion of the bullet stands.

**m3 (Corollary T′: §0 bullet and the statement in §4).** Two phrases need rewording:
* "unless atoms accumulate at $b$ from inside the support" should read "unless atoms accumulate at $b$ from the side of the support (from the
  right at a right endpoint $b$)";
* "a one-sided limit of atoms from inside the support" should read "a limit of atoms from the side of the support".

The accumulating atoms need not be interior points of $\operatorname{supp}\nu$; in Theorem L they are isolated points of the support. The proof
is unaffected, since it only uses an atom-free interval $(b,b+\delta)$.

**m4 (inherited markers).** The paper's rule (l. 403) is that statements resting on marked statements carry the same qualification. Two items
are affected:
* Corollary T′ applies `lem:dirichlet`(c), which the paper marks with a dagger (l. 1745). In §0, §4 and the ledger it should read "Corollary T′
  [proved; rests on the dagger-marked `lem:dirichlet`(c)]".
* Theorem G′ reuses the proofs of Theorem X(ii), whose density bound is dagger-marked at l. 355, and of X(iii), dagger-marked at l. 356. It
  should read "Theorem G′ [proved; the parts corresponding to X(ii) (density bound) and X(iii) carry the dagger]".

The other paper results used in §§2–5 carry no marker: `lem:pointwise`, `lem:field`, `lem:derivative`, `lem:gap`, `lem:weyl`, `lem:edge`,
Proposition M, and Theorems F, T and U. Remark `rem:V`(b) is dagger-marked but is not used: Corollary W′ and Theorem HL′′ go through Theorem U
directly.

**m5 (§0, Corollary W′ bullet, product form).** "... that charges no hyperplane parallel to $\mathbb R^{d-1}\times\{0\}$ is $c\,m_d$ or a rigid
image of ..." should read "is $0$, $c\,m_d$, or a rigid image of ...", as in §4. The zero measure is reflectionless and charges no hyperplane.

**m6 (credits: §2 Remarks (iii), (iv) and §7).** §7 says that no literature search was done. The search of this audit (§4) supports "new as far
as we can tell" for the application, but the following should be credited or added:
* **One-dimensional displacement convexity.** The criterion that convexity of the pair potential on $(0,\infty)$ suffices for displacement
  convexity in one dimension appears in Carrillo–Chipot–Huang (2014), Remark 3.4, citing Carrillo–Ferreira–Precioso (2012).
* **The equilibrium problem for this kernel.** The equilibrium problem for $-|x-y|^{1-\beta}$ (the Riesz kernel with $s=\beta-1\in(-2,0)$) in
  an external field is classical. This covers strict convexity under linear interpolation (conditional strict positive definiteness) and the
  Frostman conditions. References: Landkof's monograph (Ch. VI); Borodachov–Hardin–Saff, *Discrete Energy on Rectifiable Sets* (2019),
  Th. 4.4.8; Chafaï–Saff–Womersley (J. Math. Anal. Appl., 2022); Dragnev–Orive–Saff–Wielonsky (Constr. Approx., 2023). This supports the
  constructor's own point in §7: the reflectionless identity is a first-order condition for transport, not for linear interpolation.
* **The closest known analogue of Theorem AC0.** This is the maximum-principle argument of Jaye–Nazarov, *Reflectionless measures for
  Calderón–Zygmund operators II*, §9.1 (Lemma 9.1 and the proof of Proposition 3.3).
  * What it proves: for 3-nice reflectionless measures with $s\in(d-1,d)$, the field is constant $m_d$-a.e., and then $\mu=0$.
  * What it needs: niceness, which gives bounded fields and compactness.
  * Theorem MP needs neither, allows atoms outside $I$, and works with unbounded fields. One sentence in §7 should say this.
* **Remark (iii).** The "convex well $-G$" contains the uniform-force term $c'(x-x_0)$, because $G$ includes $-c'(x-x_0)$. This term is not a
  Lagrange multiplier for the mass constraint, since it depends on the first moment. It is harmless (it is affine), but the physical reading
  should mention it.

## 2. The requested attack points

### 2.1 The energy functional on $I$ with the exterior mass fixed: finiteness and renormalisation

* **Finiteness.** On $\mathcal K$, $|x-y|^{1-\beta}\le|I|^{1-\beta}$, and $G$ is continuous on $\bar I$ (§2.3). So $\Phi$ is finite and
  weak-* continuous on $\mathcal K$. Atoms of competitors cause no trouble: the kernel is bounded, and the convention $k(0)=0$ does not enter
  $\Phi$.
* **Renormalisation.** At every admissible $x\in I$, (eq:field) splits as $W^i(x)+W^e(x)-C_I$ into three absolutely convergent pieces
  ($\tau$ inside or outside $I$, and $|\tau|\le1$ or $|\tau|>1$). $C_I$ is finite because $|k(-\tau)|\le1$ for $|\tau|>1$ and $\nu(I)<\infty$.
  Lebesgue-a.e. and $\nu$-a.e. point is admissible (`lem:derivative`(b), `lem:pointwise`). The constant $c'=c+C_I$ is the right one: (2.1)
  holds $\nu$-a.e. on $I$.
* **Integrability.**
  * $W^i\in L^1(I,dt)$ and $W^i\in L^1(\nu_I)$, by (H1) and Tonelli.
  * $W_\nu\in L^1_{\rm loc}(dt)$ and $W_\nu\in L^1_{\rm loc}(\nu)$.
  * Hence $W^e\in L^1(I,dt)$ and $W^e\in L^1(\nu_I)$.

  This covers atoms of $\nu$ at $a$ or $b$ and exterior mass accumulating at an endpoint. For example, an atom $w\delta_a$ gives
  $W^e\sim w(x-a)^{-\beta}$ near $a$, which is integrable.

### 2.2 Displacement convexity along the monotone interpolation (signs)

* **The pair term.** $\phi(r)=-r^{1-\beta}/(2(1-\beta))$ has $\phi'(r)=-\frac12r^{-\beta}$ and $\phi''(r)=\frac\beta2r^{-1-\beta}>0$ on
  $(0,\infty)$, and it is continuous at $0$. So $\phi$ is strictly convex on $[0,\infty)$.
* **Order preservation.** For $u>v$, $D_s(u,v)=Q_s(u)-Q_s(v)=(1-s)D_0+sD_1$ with $D_0,D_1\ge0$, so $\phi\circ D_s$ is convex in $s$. Order
  preservation is exactly what keeps $|Q_s(u)-Q_s(v)|$ affine. Without it, the difference can pass through $0$, where $\phi(|\cdot|)$ has a
  cusp maximum, and convexity fails; this is the obstruction recorded in §5.3.
* **The exterior term.** $-G$ is convex on $\bar I$ and $Q_s(u)\in\bar I$ is affine in $s$, so $s\mapsto-G(Q_s(u))$ is convex. Integrating
  gives convexity of $s\mapsto\Phi(\mu_s)$.
* **Numerical check.** None of 180 order-preserving paths (§3), including paths with collisions, shows a negative second difference.

### 2.3 Concavity of the exterior potential via `lem:gap` (hypotheses; mass near the endpoints)

* **Applying `lem:gap`.** It is applied to $\nu^e=\nu|_{\mathbb R\setminus I}$, not to $\nu$. Its proof uses only restricted growth and a
  positive distance from the support, locally uniformly. Both hold for $x\in I$: $|x-\tau|\ge\operatorname{dist}(x,\partial I)$ for
  $\tau\notin I$, and $|x-\tau|^{-1-\beta}\le C_x(1+|\tau|)^{-1-\beta}$. So $W^e\in C^1(I)$, and
  $(W^e)'=-\beta\int_{\mathbb R\setminus I}|x-\tau|^{-1-\beta}d\nu<0$, since $\nu^e\ne0$ by Theorem F.
* **Mass near the endpoints.** $G$ is concave on $I$ with $G'=W^e-c'\in L^1(I)$, so $G$ is absolutely continuous and concave on $\bar I$. $G'$
  may blow up at $a$ or $b$, for example when there is an atom at an endpoint. This is harmless: Step 4 differentiates $G$ only at points
  $Q_0(u)\in I$, and the bound $|r_1|\le2\sup_{\bar I}|G|$ uses only continuity.
* **Numerical check.** $G''$, computed by second differences, agrees with $-\beta\sum_{\tau\notin I}w_\tau|x-\tau|^{-1-\beta}$ (exact lattice
  sums) to within $2.4\cdot10^{-6}$, and it is $\le-0.55$ on $I$ (§3).

### 2.4 Differentiability at $s=0$ and the first variation, with the reflectionless condition only $\nu$-a.e.

* **Existence of the right derivative.**
  * By convexity, the difference quotients $q_s$, $r_s$ are nondecreasing in $s$ and bounded above by bounded functions (their values at
    $s=1$).
  * As $s\downarrow0$ they decrease to the pointwise derivatives.
  * Monotone convergence applies to $q_1-q_s$ and $r_1-r_s$, which increase to limits that are integrable by (H1) and by
    $W^e\in L^1(\nu_I)$.

  So the right derivative exists and equals the integral of the pointwise derivatives. The argument does not assume the derivative is finite.
* **Pointwise derivatives.**
  * Off the diagonal, $D_0>0$ because $Q_0$ is strictly increasing ($\nu_I$ has no atoms).
  * The formula $-\frac12k(Q_0(u)-Q_0(v))(g(u)-g(v))$ is correct for both orders of $u$, $v$.
  * $Q_0(u)\in I$ for every $u\in(0,m)$, since $\nu_I$ is carried by the open interval.
* **Change of variables.**
  * $\tilde g=g\circ F_0$ is Borel; set it to $0$ on the $\nu_I$-null set where $F_0\in\{0,m\}$.
  * $\tilde g\circ Q_0=g$ because $F_0$ is continuous.
  * The double integral $\iint k(x-y)(\tilde g(x)-\tilde g(y))\,d\nu_I\,d\nu_I$ converges absolutely by (H1). So antisymmetry and Fubini give
    $2\int\tilde gW^i\,d\nu_I$ without principal values, where $W^i(x)$ is the absolutely convergent integral for $\nu_I$-a.e. $x$.
* **Only $\nu$-a.e. information is used.** The right derivative is $-\int\tilde g\,(W^i+W^e-c')\,d\nu_I$, and the integrand vanishes $\nu$-a.e.
  by (2.1). No Lebesgue-a.e. or everywhere identity is needed. This is the crux of the argument, and it is correct.
* **Numerical check.** For the Theorem C configuration, the gradient of $\Phi$ in the positions of the atoms vanishes to within $10^{-9}$.
  Moving atoms rigidly is a monotone competitor (§5.3), so this is the same first variation.

### 2.5 "A critical point of a convex functional is a minimizer"

The proof uses only convexity of each path $s\mapsto\Phi(\mu_s)$ on $[0,1]$ and the vanishing right derivative at $s=0$. Fact (C) then gives
$\Phi(\mu_1)-\Phi(\mu_0)\ge0$. No convexity on the whole space, no metric structure and no lower semicontinuity are needed. The endpoint $\mu_1$
may have atoms; (C) is applied to finite convex functions on $[0,1]$. Correct.

### 2.6 Existence of the monotone transport

No transport theorem is needed. The interpolation is between quantile functions, $\mu_s=(Q_s)_*\mathcal L|_{(0,m)}$, and every $\mu_1\in\mathcal K$
has a quantile function. Atoms of $\mu_1$ (flat pieces of $Q_1$) and gaps of its support (jumps of $Q_1$) are harmless.

### 2.7 Passage to the Frostman inequality and to maximality of $V$

* **The linear competitors.** The interpolation $(1-t)\nu_I+t\,m\delta_x$ stays in $\mathcal K$ for every $x\in\bar I$, endpoints included.
  Along it, $\Phi$ is a quadratic polynomial whose derivative at $t=0$ is $-(mV_0(x)-\int V_0\,d\nu_I)$; the factor $2$ from the quadratic term
  cancels the $\frac12$.
* **The inequality.** Minimality at $t=0$ gives $V_0\le\bar V$ on $\bar I$, and averaging gives $V_0=\bar V$ $\nu_I$-a.e.
* **From $V_0$ to $V$.** $V-V_0$ is constant, because both functions are absolutely continuous with a.e. derivative $W_\nu-c$.
* **Consistency check.** Take $\nu=t_+^{\beta/2}dt$ and $I=(-1,1)$. On the gap, $W_\nu>c$ (by `lem:gap` and $W_\nu(0-)=c$), so $V$ increases
  on $(-1,0)$ and is constant on $[0,1]$, as Theorem MP requires.

### 2.8 Lebesgue-a.e. constancy of $W_\nu$; continuous positive density

* **Constancy.** In AC0, $E=\{V=\max_{\bar I}V\}$ is closed and has full $\nu_I$-measure, so $E\supseteq\operatorname{supp}\nu_I=\bar I$ (every
  point of $I$ lies in $\operatorname{supp}\nu$). So $V$ is constant on $\bar I$, and $W_\nu=c$ a.e. on $I$.
* **Density.** σ-harmonicity follows from `lem:derivative`(b). The continuous density and the Poisson formula follow from `lem:weyl`, whose only
  hypothesis is σ-harmonicity on an open interval.
* **Positivity.** $P_I(x,\cdot)>0$ off $\bar I$, and $\nu(J\setminus\bar I)>0$.

`lem:edge` is not needed for AC0. Correct.

### 2.9 Theorem S(b) and S(c)

* **(a)** The connectedness argument via Theorem T(iii) is right: both endpoints of the gap lie in $O$, so neither is an atom. The alternative
  argument via Theorem MP is also right.
* **(b)** follows from (a): $\nu|_{\mathbb R\setminus\bar A}$ is absolutely continuous, and a continuous measure does not charge a countable set.
* **(c)**
  * Suppose an interior atom $p$ had an atom-free right neighbourhood inside the support. AC0 makes $\nu$ σ-harmonic there, and `lem:edge`
    (hypothesis: σ-harmonic on $(p,p+\ell)$, which is met) gives $\nu(\{p\})=0$, a contradiction.
  * An isolated point of $F=\bar A\cap\operatorname{int}\operatorname{supp}\nu$ would be an atom that is not a limit of atoms, which was just
    excluded.
  * $F$ is locally compact without isolated points, hence uncountable (Baire).

### 2.10 Each consequence against the exact hypotheses of the paper

* **Corollary W′.**
  * The first part of Corollary W needs only Theorems T and F; no absolute continuity is involved.
  * Theorem U (l. 331–333) needs restricted growth, $\nu((-\infty,0))=0$ and σ-harmonicity on $(0,\infty)$. All three are supplied.
  * (H1) excludes $t_+^{\sigma-1}dt$, whose self-energy diverges logarithmically at $0$ (Remark G(a)).
* **Corollary FS and Theorem HL′′.** These follow via Theorem S(c) and AC0. HL′′'s parenthetical ("it suffices that the closure of
  $A\cap(0,\infty)$ is countable") is right, because $\bar A\cap(0,\infty)=\overline{A\cap(0,\infty)}\cap(0,\infty)$.
* **Theorem G′.**
  * The paper's proofs of X, Y, AH(a) and Z(i) use absolute continuity only to obtain σ-harmonicity on the interiors of components
    (l. 1816–1825; Theorem V for $n=0$). AC0 and HL′′ supply it.
  * G′'s hypothesis is implied by the paper's. Under $m_1|_{\operatorname{supp}\nu}\ll\nu$, $W_\nu=c$ Lebesgue-a.e. on
    $\operatorname{int}\operatorname{supp}\nu$, so by Theorem S(d) there is no interior atom. So G′ is a genuine generalization.
  * Markers: m4.
* **Corollary T′.**
  * The proof that $(b,b+\delta')\subset\operatorname{supp}\nu$ is correct: otherwise a component of the complement inside $(b,b+\delta)$ would be
    a bounded gap with no atom at either endpoint, against Theorem T(iii).
  * `lem:dirichlet`(c) is applied with $O=(b,b+\delta'/2)$ and $U=(b,b+\delta')$. The endpoint $b$ is a gap endpoint and the other endpoint lies
    in $U$, so its hypotheses are met.
  * The paper's Remark `rem:T`(b) already says that equality holds when $\nu$ is σ-harmonic on $(b,b+\delta)$; T′ supplies the σ-harmonicity
    through AC0.
  * Wording and markers: m3, m4.

### 2.11 Corollary AC1 and Propositions TH, FAT and E

* **Proposition TH.** The following were all rechecked and are correct:
  * the split of (eq:field) at $\nu'$-a.e. $q\in(0,r]$;
  * $\int S\,d\nu'=0$, by Fubini and antisymmetry under (H1);
  * inequality (5.1);
  * the window average over $r\in[s,2s]$: the length bound $\min(s,\tau-q)$ and the two regimes $\tau\le4s$ and $\tau>4s$;
  * $s^\beta N(4s)\to0$.

  Then $\varepsilon(s)\to0$, and the iteration $m(2^{-j}s_a)\le2^{-ja}m(s_a)$ gives $m(s)=O(s^a)$ for every $a$.
* **Corollary AC1.** At an interior atom both one-sided masses are positive, hence $O(s^{a+1})$, which contradicts the lower bound along $s_n$.
  The remark that the hypothesis is not comparable with $m_1|_J\ll\nu$ is right. A positive density that behaves like $e^{-1/|t-x|}$ near $x$
  violates the hypothesis. A singular measure whose lower local dimension is finite everywhere satisfies it.
* **Proposition FAT.** Theorem S(d) gives $W_\nu=c$ a.e. on $J'\setminus\bar A$, with the constant equal to $c$ by AC0. If $W_\nu=c$ also held
  a.e. on $J'\cap\bar A$, $V$ would be constant near $p$, against Lemma 3.1. Correct, and so is the clause about every open interval meeting
  $\bar A\cap J$.
* **Proposition E.** It follows from AC0 and `lem:edge`. Correct.

### 2.12 Attempts to break the argument that failed

* *Hidden use of absolute continuity or a lower density bound.* There is none. The only properties of $\nu_I$ used are the absence of atoms
  (strict monotonicity of $Q_0$, continuity of $F_0$) and (H1).
* *Does Theorem MP prove too much?* It would contradict the singular measures $\nu_{\lambda,\kappa}$ of Theorem L(ii) if it applied to them.
  But these are purely atomic with isolated atoms, so every interval $I$ with $\nu(I)>0$ contains an atom, and MP says nothing. Theorem S(a)
  correctly gives $\operatorname{supp}\nu\cap O=\emptyset$ on the components $O$ of $\mathbb R\setminus\bar A$. All known examples (Theorems C,
  D, J, L, X, Z, AH and Proposition B) are consistent with Theorem S.
* *Atomic $\nu_I$.* Remark (i) says the Frostman conclusion fails. This was confirmed numerically:
  * $V_0$ has strict cusp minima at the atoms, with the coefficient $w/(1-\beta)$ of Lemma 3.1;
  * splitting an atom lowers $\Phi$ like $-w^22^{1-\beta}\varepsilon^{1-\beta}/(4(1-\beta))$ (§3).

## 3. Numerics

**`code_hostile_E/test_energy_discrete.py`** (output in `test_energy_discrete_output.txt`).
* Configuration: the 3-periodic measure of Theorem C, with atoms at $0$, $1+\delta$, $2-\delta$ modulo $3$ and $\delta=\frac14$.
* Weights: $a=-A_2$ and $b=A_1$, computed from mpmath's Hurwitz zeta, independently of `code_E/`.
* The interval is $I=(-0.4,5.6)$, which contains six atoms.
* $G=V_0-U^i$, where $V_0$ is the periodic antiderivative of $F=W_\nu-c$ (a closed form in $\zeta(\beta-1,\cdot)$).

Results:

| Check | β = 0.3 | β = 0.5 | β = 0.8 |
|---|---|---|---|
| (1) $F$ at the atoms (largest modulus) | $2.1\cdot10^{-18}$ | $2.5\cdot10^{-18}$ | $1.6\cdot10^{-17}$ |
| (2) $\max_IG''$ (must be $<0$); relative difference from $-\beta\sum_{\rm ext}$ | $-0.651$; $9\cdot10^{-7}$ | $-0.620$; $1.5\cdot10^{-6}$ | $-0.558$; $2.4\cdot10^{-6}$ |
| (3) gradient of $\Phi$ in the positions; smallest Hessian eigenvalue | $1\cdot10^{-10}$; $0.196$ | $3\cdot10^{-10}$; $0.259$ | $9\cdot10^{-10}$; $0.362$ |
| (4) least gain over 60 monotone competitors; paths with a negative second difference | $0$ (a clamp that leaves $\nu_I$ unchanged); 0 | $0.0216$; 0 | $0.0256$; 0 |
| (5) splitting the heavy atom: ratio of $\Delta\Phi$ to the prediction at $\varepsilon=10^{-4}$ | 1.0000 | 1.0000 | 1.0000 |
| (6) $V_0(t\pm h)-V_0(t)$ against $wh^{1-\beta}/(1-\beta)$ at $h=10^{-4}$ | agree to 4 digits | agree to 4 digits | agree to 4 digits |

In every column the least gain from moving the whole mass to one point is positive (4.7, 9.0 and 32.1).

**The δ = 0.2 artifact.** A first run with $\delta=0.2$ showed, at $\beta=0.8$, two paths with negative second differences and two spurious Hessian
eigenvalues near 47. `debug_convexity.py` (output in `debug_convexity_output.txt`) traced this to rounding, not to the claim.
* The positions $1.2+3m$ and $1.8+3m$ are not exact in binary.
* As a result, the cusps of $V_0$ (on the mpmath lattice) and of $U^i$ (at float positions) are about $10^{-16}$ apart.
* $|y|^{0.2}$ amplifies this offset to an error of about $10^{-3}$ in $G$ at the atoms.

The exterior term alone showed the negative second differences, although $G''<-0.5$ at every visited point. With dyadic positions ($\delta=\frac14$)
all checks pass, as in the table.

**`code_hostile_E/check_periodic_gap.py`** (output in `check_periodic_gap_output.txt`). An independent mpmath Newton solve of the §6 model with
$N=8$:

| β | $W_0$ | $x_1$ (this audit) | §6 table |
|---|---|---|---|
| 0.5 | 1.0 | 0.2611928923 | 0.26119 |
| 0.3 | 0.2 | 0.1344088419 | 0.13441 |
| 0.8 | 1.0 | 0.249340128 | 0.24934 |

In all three solves the residuals are below $10^{-30}$, the symmetry is exact, and the field at the heavy atom is zero.

**Reruns of `code_E/`** (in `/tmp`). `periodic_gap.py`, `extrapolate.py` (with the regenerated input file) and `gap_vs_weight.py` reproduce the
stored outputs byte for byte.

Each run took under five minutes on one core. The §6 numerics are evidence only, no statement uses them, and the §6 reading (gap linear in
the weight, edge exponent $\beta/2$) is labelled as evidence. Nothing to fix.

## 4. Novelty

**Searches done (2026-12-10):**
* web searches on:
  * reflectionless measures for Riesz transforms with $s\in(d-1,d)$ and no growth condition;
  * "reflectionless" together with "displacement convex" or "monotone rearrangement";
  * regularity of minimizers of interaction energies via obstacle problems;
  * Riesz equilibrium problems with $s<0$ and external fields;
* OpenAlex lists of the works citing the Jaye–Nazarov–Reguera–Tolsa memoir (14 works) and *Reflectionless measures for Calderón–Zygmund
  operators II* (15 works);
* the text of the latter, §9, which was read.

**KNOWN** (to be credited; m6):
* displacement convexity (McCann 1997), and in one dimension the sufficiency of convexity of the pair potential on $(0,\infty)$
  (Carrillo–Ferreira–Precioso 2012; Carrillo–Chipot–Huang 2014, Remark 3.4);
* that critical points of geodesically convex functionals are minimizers (standard; Ambrosio–Gigli–Savaré);
* the Riesz $s<0$ equilibrium problem in external fields, its strict convexity under linear interpolation, and the Frostman conditions
  (Frostman; Landkof; Saff–Totik; Borodachov–Hardin–Saff, Th. 4.4.8; Chafaï–Saff–Womersley; Dragnev–Orive–Saff–Wielonsky);
* that minimality implies regularity of the minimizer for interaction energies (Carrillo–Delgadino–Mellet 2016, via fractional obstacle
  problems). This is related in spirit, with different kernels and conclusions, and is not needed;
* the fractional Weyl lemma, the half-line Martin representation, and the window-averaging device from the proof of Theorem T (already credited);
* for nice reflectionless measures with $s\in(d-1,d)$: constancy of the field $m_d$-a.e. via a bounded-field maximum principle, and
  nonexistence (Jaye–Nazarov II, §9.1; Eiderman–Nazarov–Volberg). This does not apply here: there is no growth condition, the fields are
  unbounded, and atoms occur.

**NEW AS FAR AS WE CAN TELL:**
* reading $k$-reflectionlessness under (H1) as criticality, for monotone transport, of the interaction energy in the concave exterior well; and
  the resulting Theorem MP;
* Theorem AC0, Theorem S, Proposition TH, Corollary AC1, and Propositions FAT and E; the reduction of Lemma AC to (AC-atom);
* the unconditional Corollary W′, Corollary FS (`prob:full` under (H1) when $\bar A$ is countable), Theorem HL′′, Theorem G′ and Corollary T′;
* Lemma 3.1, an elementary computation: new in this context, but not significant on its own.

No work found treats growth-free reflectionless measures (product or not) for $s\in(d-1,d)$. Recent work (2025–2026) on reflectionless Riesz
measures assumes polynomial growth and integer dimension.

## 5. Status of N060 after this pass

The literature status of N060 is unchanged: STILL OPEN. What this pass adds, all under (H1):
* Lemma AC holds on every atom-free open interval of the support, and fails on every interval containing an atom (Theorem S(d)).
* So absolute continuity is removed from the paper's full-line, half-line and finite-gap classifications whenever no atom lies in the interior of
  the support.
* Non-atomic reflectionless measures are classified unconditionally (Corollary W′).

What remains open:
* (AC-atom), equivalently Lemma AC in full;
* the classification of supports with infinitely many gaps, as before;
* everything without (H1).
