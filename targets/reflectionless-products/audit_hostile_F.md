# Hostile audit F (sixth pass) — reflectionless-products (N060)

Curated by Paata Ivanisvili

Auditor: hostile auditor, sixth pass, 2026-12-10. Audited: `constructor_F.md` (321 lines, md5 `4c3d5e23364d2cbc956162adcf27555a`, checked) and
`code_F/`, against the paper `paper/reflectionless-products/main.tex` (version 5), `NOTE.md`, `AUDIT.md`, `constructor_E.md`, `audit_hostile_E.md` and
`blind_reconstruction_E.md`. Code of this audit: `code_hostile_F/check_hostile_F.py`, output `code_hostile_F/check_hostile_F_output.txt` (numpy, scipy,
mpmath; one thread per run; under two minutes in total). Third-party sources were read in `/tmp` only. Following the owner directive, no explicit constant was
chased; the constants of §2 and §4 were only checked for correctness.

STATUS: COMPLETE.

## 0. Verdict

**Overall: VALID WITH FIXES.** No fatal, serious or moderate error was found. Theorem I survived a line-by-line attack on every point listed in the
task: null sets, admissibility of the atom, Fubini and the diagonal, the signs, the independence of $C_1$ from $r$, the pointwise bound by $P(r)$, the
division by the window mass, the reflection, Tonelli, and the arithmetic of (2.6). The four fixes (F1–F4, §5) are wording fixes; none changes a
statement that is used later. All corollaries were checked against the exact hypotheses of the results they invoke, as stated in the paper (Theorems
T, AC, R, V′, X′, Corollaries W′, M′, T′, Proposition M, Theorem A).

| # | Claim in `constructor_F.md` | Verdict |
|---|---|---|
| 1 | Theorem I (§2): under (H1), every atom of a $k$-reflectionless $\nu$ is an isolated point of $\operatorname{supp}\nu$ | **VALID** |
| 2 | Corollary I.1 (atoms = isolated points of $S$; $\bar A\cap\operatorname{int}S=\emptyset$; Lemma AC in full) | **VALID** |
| 3 | Corollary I.2 (`prob:full` under (H1); full-support product measures in $\mathbb R^d$) | **VALID** |
| 4 | Corollary I.3 (half-lines; half-spaces) | **VALID** |
| 5 | Corollary I.4 (Theorems X, AH(a), Z(i), Corollary Y under (H1) alone) | **VALID**, conditional on Theorem X′ (one pass) and inheriting the markers of X(ii)–(iii), as the constructor states |
| 6 | Corollary I.5 (structure) | **VALID WITH FIXES** (F1, wording of (d)) |
| 7 | Remark I.6 (gap bound (4.1)) | **VALID WITH FIXES** (F2: one heuristic sentence replaced by a precise consequence) |
| 8 | Corollary I.7 (every bounded gap has an isolated endpoint) | **VALID** |
| 9 | §5 numerics | **VALID** (reproduced byte for byte; confirmed by independent code with an exact far field) |
| 10 | §6 Missing Lemma NS (statement, known cases, status) | **VALID WITH FIXES** (F3, one vacuous clause) |
| 11 | §7 novelty | **VALID WITH FIXES** (F4: the "no literature search" sentence is replaced by the result of §4 below) |

**Novelty: NEW AS FAR AS WE CAN TELL** (§4).

**Most dangerous step:** Step 3 of §2, the division of the window identity by $m(r)=\nu((0,r])$. It is the one new idea: Proposition TH of the
fifth pass averaged the same identity in $r$ without dividing and got only $m(s)=o(m(2s))$. It is correct for two reasons: the bound
$R_r(q)\le P(r)$ is pointwise and uniform in $q\in(0,r]$, so averaging over the window costs nothing; and $m(r)>0$ for every $r>0$ is exactly the
hypothesis "the atom is a limit of the support from the right". The second most dangerous ingredient is the admissibility of the atom
($N_0<\infty$), the only place where (H1) is used at a single point rather than $\nu$-a.e. It is true under (H1), and without it the $O(1)$ term of
Step 4 is lost.

## 1. Theorem I: the attack, point by point

Notation as in `constructor_F.md` §2: the atom $p=0$ has weight $w$; $m(r)=\nu((0,r])$; $N_0=\int_{(0,1/2]}\tau^{-\beta}d\nu$;
$C_1=|c|+C_F$; $P(r)=\int_{(r,1/2]}(\tau-r)^{-\beta}d\nu(\tau)$.

**1.1 Reductions (translation, reflection).** A translation changes $W_\nu$ by a finite constant: the normalizations differ by an absolutely
convergent integral, by restricted growth for large $|\tau|$ and because the integrands are bounded on bounded sets. The reflection
$t\mapsto-t$ maps $W_\nu$ to $-W_\nu(-\cdot)$ because $k$ is odd and the normalization set $\{|\tau|>1\}$ is symmetric. So $c\mapsto -c$, and
(H1), restricted growth and the atoms are preserved. If $0$ is not isolated in $S$, it is a limit of $S$ from at least one side, and after a
reflection, from the right. Then every $(0,r)$ contains a point of $S$, hence an open neighbourhood of positive mass inside $(0,r)$, so $m(r)>0$
for every $r>0$. One-sided accumulation from the left is therefore covered. **Holds.**

**1.2 $W_\nu=c$ only $\nu$-a.e.** By `lem:pointwise`, under (H1), reflectionlessness is $W_\nu=c$ at $\nu$-a.e. admissible point, and (H1) makes
$\nu$-a.e. point admissible (Fubini on $\iint_{I\times I}|k|\,d\nu\,d\nu<\infty$). The proof only integrates the identity (2.1) against
$\nu|_{(0,r]}$, so the exceptional $\nu$-null set is irrelevant. The window $(0,r]$ is open at $0$, so the value of $W_\nu$ at the atom itself is never
used. **Holds.**

**1.3 Admissibility of the atom ($N_0<\infty$).** Here (H1) is needed at one point:
$w\int_{0<|\tau|<1}|\tau|^{-\beta}d\nu\le\iint_{(-1,1)^2}|k(t-\tau)|\,d\nu(t)\,d\nu(\tau)<\infty$. This gives the integrability of $wq^{-\beta}$ on
the window, the bound $L(q)\le\nu([-\tfrac12,0))\,q^{-\beta}$, and the term $2^\beta N_0 s$ of (2.4). **Holds.**

**1.4 The split.** The five sets $\{0\}$, $(0,r]$, $[-\frac12,0)$, $(r,\frac12]$ and $\{|\tau|>\frac12\}$ partition $\mathbb R$ for $r\le\frac14$. The
normalization $k(-\tau)\mathbf 1_{|\tau|>1}$ touches only the last set. **Holds.**

**1.5 Self-interaction of the window.** By (H1) on $I=(0,r]$, $(q,q')\mapsto k(q-q')$ is $\nu\otimes\nu$-integrable on $(0,r]^2$, so $S_r(q)$
converges absolutely for $\nu$-a.e. $q$ and Fubini applies. The integrand is odd under $(q,q')\mapsto(q',q)$, so
$\int_{(0,r]}S_r\,d\nu=0$. The diagonal carries $\nu\otimes\nu$-mass $\sum_a\nu(\{a\})^2$ when the window contains atoms (it does in Theorem C
and in the heavy-atom configurations), and there the convention $k(0)=0$ gives zero. The constructor states this explicitly. Numerically,
$\sum_qw_qS_r(q)$ is below $10^{-14}$ in every configuration (§3). **Holds.**

**1.6 Signs, for $q\in(0,r]$, $r\le\frac14$.** The atom contributes $k(q)=q^{-\beta}>0$ (to the right). The mass in $[-\frac12,0)$ contributes
$k(q-\tau)>0$, so $L\ge0$ and it may be discarded in a lower bound. The mass in $(r,\frac12]$ contributes $k(q-\tau)=-(\tau-q)^{-\beta}<0$,
which is the term $-R_r(q)$. For $\frac12<|\tau|\le1$, $|q-\tau|\ge\frac14$, so $|k|\le4^\beta$. For $|\tau|>1$, the points $q-\tau$ and $-\tau$ lie on the
same side of $0$, and the mean value theorem gives $|k(q-\tau)-k(-\tau)|\le\frac\beta4(|\tau|-\frac14)^{-1-\beta}\le\frac\beta4(\frac43)^{1+\beta}|\tau|^{-1-\beta}$,
which is integrable by restricted growth. So $|F(q)|\le C_F$ for all $q\in(0,\frac14]$. $C_F$ and $c$ depend only on $\nu$ and $\beta$, so **$C_1$ is
independent of $r$.** The exact-far-field check (§3) confirms that the five pieces sum to $c$ at every window atom, to $2.4\times10^{-13}$, in 14
reflectionless configurations, which checks every sign. **Holds.**

**1.7 Integrability and (2.2).** Every term of (2.1) except $R_r$ is in $L^1(\nu|_{(0,r]})$ (1.3, 1.5, and $F$ is bounded). Since $R_r\ge0$, it equals
an integrable function $\nu$-a.e. on the window. Integration gives (2.2), with $q^{-\beta}\ge r^{-\beta}$, $L\ge0$ and $F-c\ge-C_1$. **Holds.**

**1.8 The bound by $P(r)$.** For $q\le r<\tau$ we have $\tau-q\ge\tau-r>0$, and $x\mapsto x^{-\beta}$ is decreasing, so
$R_r(q)\le P(r)$ for every $q$ in the window. The value $P(r)=+\infty$ is allowed, and then (2.3) is trivial. **Holds.**

**1.9 Division by $m(r)$.** $0<m(r)\le\nu((0,\frac12])<\infty$, so (2.3) $P(r)\ge wr^{-\beta}-C_1$ holds for every $r\in(0,\frac14]$. Numerically, the
sharp form $P(r)\ge Q(r)$ (before the crude bounds) has minimum ratio $1$ to 12 digits, attained at $r=g$, where the window holds one atom and the
inequality is an identity. It is never violated. **Holds.**

**1.10 Averaging (Step 4).** $(r,\tau)\mapsto\mathbf 1_{\tau>r}(\tau-r)^{-\beta}$ is a nonnegative Borel function, so $P$ is Borel and Tonelli gives
$\int_0^sP=\int h_s\,d\nu$ with $h_s(\tau)=[\tau^{1-\beta}-(\tau-\min(s,\tau))^{1-\beta}]/(1-\beta)$. Two bounds hold:
* For $\tau\le2s$: $h_s(\tau)\le\tau^{1-\beta}/(1-\beta)\le(2s)^{1-\beta}/(1-\beta)$.
* For $\tau>2s$: $\tau-r>\tau/2$, so $h_s(\tau)\le2^\beta s\tau^{-\beta}$.

Together they give (2.4). (2.5) uses (2.3) at every $r\in(0,s]$, which 1.9 allows. Combining them,
$w\le2^{1-\beta}m(2s)+(1-\beta)(C_1+2^\beta N_0)s^\beta$. I redid this arithmetic by hand and it is correct. Dividing (2.4) and (2.5) by $s$ gives the
form in the task: the average of $P$ is $O(s^{-\beta}m(2s))+O(1)$, against the lower bound $ws^{-\beta}/(1-\beta)-C_1$. Since $\nu((0,\frac12])<\infty$,
$m(2s)\to\nu(\emptyset)=0$, which gives $w\le0$, a contradiction. A random test of Step 4 alone (600 atomic measures clustered at $0$) confirms
the Tonelli identity to $4\times10^{-8}$ relative and (2.4), with ratio at most $0.82$. **Holds.**

**1.11 Hidden assumptions.** None found. The proof uses only `lem:pointwise`, (H1) (in 1.2, 1.3, 1.5), restricted growth (in 1.1 and 1.6) and the
invariances. The ledger's dependency column is accurate. Remark (i) of §2 correctly lists where (H1) enters, so the claim that nothing is proved
without (H1) is correctly scoped.

**Verdict on Theorem I: VALID.**

## 2. Consequences, checked against the exact hypotheses

**Corollary I.1 — VALID.**
* (a) The converse uses $\nu(\mathbb R\setminus S)=0$: an isolated point $x$ of $S$ has $0<\nu((x-\varepsilon,x+\varepsilon))=\nu(\{x\})$.
* (b) Follows from (a).
* (c) Theorem AC (paper, l. 395) assumes exactly "$J\subset\operatorname{supp}\nu$ an open interval containing no atom" and allows unbounded $J$; (b)
  supplies the hypothesis. On bounded $I$ with $\bar I\subset J$, $\rho$ is continuous on $\bar I$, hence bounded, and `lem:contfield` gives
  admissibility and continuity of $W_\nu$ on $I$. A continuous function equal to $c$ a.e. equals $c$ everywhere.

**Corollary I.2 — VALID.** This is the same chain as the paper's proof of Corollary M′ (l. 2122): Theorem AC on $J=\mathbb R$, then Proposition M.
The alternative route also holds: $\mathbb R$ has no isolated points, so $\nu$ is non-atomic, and Corollary W′ (l. 410) leaves only $b\,m_1$ when
the support is $\mathbb R$. In $\mathbb R^d$, $\operatorname{supp}(m_{d-1}\otimes\nu)=\mathbb R^{d-1}\times\operatorname{supp}\nu$, and Theorem A
applies.

**Corollary I.3 — VALID.** Theorem V′ (l. 420) assumes $\operatorname{supp}\nu=[0,\infty)$ and no atom in $(0,\infty)$. I.1(b) supplies the second,
since $(0,\infty)=\operatorname{int}S$. For the half-space version: a support $\mathbb R^{d-1}\times\operatorname{supp}\nu$ that is a closed half-space
forces $\operatorname{supp}\nu$ to be a closed half-line, and "rigid image" covers the translation and the reflection.

**Corollary I.4 — VALID** (conditional on Theorem X′, one pass). Theorem X′ (l. 424) replaces $m_1|_{\operatorname{supp}\nu}\ll\nu$ by "no atom in
$\operatorname{int}\operatorname{supp}\nu$" (in Z(i): in $(q,\infty)$, which is contained in $\operatorname{int}S$ for $S=\{p_0,p_1\}\cup[q,\infty)$).
I.1(b) supplies this. The constructor states the markers correctly.

**Corollary I.5 — VALID WITH FIXES.**
* (a) $A$ is relatively open in $\bar A$ because each atom has a neighbourhood $U$ with $U\cap\bar A\subset U\cap S=\{a\}$.
  A closed set contained in $S$ and disjoint from $\operatorname{int}S$ has empty interior.
* (b) Theorem R(a) (l. 401) is used correctly. $\operatorname{int}S\cap O=\operatorname{int}\Lambda_O$ for open $O$, and
  $\operatorname{int}S=\bigcup_O(\operatorname{int}S\cap O)$ because $\operatorname{int}S\cap\bar A=\emptyset$.
* (c) Correct. $\nu|_{A'}$ may also have an absolutely continuous part if $A'$ has positive length; the statement does not deny this.
* (d) Correct except for the parenthesis "one of them possibly unbounded". For $\nu=w\delta_a$, which is $k$-reflectionless with (H1) because the
  $\nu$-a.e. condition is a single equation, both components are unbounded. Fix F1.

**Remark I.6 — VALID WITH FIXES.** I re-derived the proof:
* For $r\in(g,\frac14]$, $m(r)>0$, so (2.3) holds. The integral over $(g,2g)$ is justified by Tonelli.
* For $g<\tau\le4g$: $h\le(3g)^{1-\beta}/(1-\beta)$. For $\tau>4g$: $h\le2^\beta g\tau^{-\beta}$.
* The lower bound is $g(w(2g)^{-\beta}-C_1)$.
* The three coefficients after multiplication by $2^\beta g^{\beta-1}$ are $2^\beta4^\beta3^{1-\beta}/(1-\beta)$ (using $\min\ge4^{-\beta}$ on
  $(g,4g]$), $4^\beta$ and $2^\beta$. All are at most $K_\beta$.

So (4.1) holds. If the first support point to the right is an atom at $g$ (Theorem C), it belongs to every window $(0,r]$, $r>g$, and is correctly
excluded from the pressure integral over $(g,\frac12]$.

The sentence "The right side tends to $0$ as $g\to0$ with the rest of $\nu$ fixed (dominated convergence)" has no literal meaning, because $g$ is
determined by $\nu$. It can be replaced by a precise and stronger consequence. On $(g,\frac12]$, $\tau>g$, so the minimum in (4.1) is always
$(g/\tau)^\beta$, and (4.1) is equivalent to
$$w\le K_\beta\,g^\beta\Big(\int_{(g,1/2]}\tau^{-\beta}d\nu+C_1\Big)\le K_\beta(N_0+C_1)\,g^\beta .$$
Fix F2. The "$\min\{1,\cdot\}$" is therefore redundant (optional simplification).

**Corollary I.7 — VALID.** Theorem T (l. 319) assumes $\nu\ne0$, $k$-reflectionlessness and (H1). Part (iii) gives an atom at one endpoint of a
bounded gap, and Theorem I makes it isolated. Second statement: two disjoint nondegenerate closed intervals, the left one $I_1$ and the right one
$I_2$, leave the bounded nonempty gap $(\sup I_1,\inf I_2)$, whose endpoints are not isolated in $S$.

**Optional strengthening (not required).** Corollary I.1(a) and Corollary W′ give, in one line: *if $\operatorname{supp}\nu$ has no isolated points,
then $\nu$ is non-atomic, so $\nu$ is $b\,m_1$, $b\,(t-p)_+^{\beta/2}dt$ or $b\,(p-t)_+^{\beta/2}dt$.* This contains Corollary I.2, Corollary I.3 and
the second statement of Corollary I.7. It also excludes every other perfect support, for example Cantor sets, or $[0,\infty)$ minus infinitely many
gaps with no isolated points left. The constructor may wish to state it.

**§6, Missing Lemma NS — VALID WITH FIXES.** The statement is correctly marked open. The known case "$A'$ countable" is correct ($\nu|_{A'}$ is
non-atomic). The "Status of the companion statements" item ends with "would follow from Lemma NS in the cases where $b$ then has an atom-free
one-sided neighbourhood in the support". That set of cases is empty: a point $b\in A'$ that is a limit of atoms from the side of the support has no
atom-free one-sided neighbourhood on that side, and where such a neighbourhood exists, Corollary T′ (l. 430) already applies. Fix F3.

**§7, "superseded or vacuous".**
* Theorem R(c) and Proposition TH assume an atom in the interior of the support, respectively an atom that is a limit of the support from the right.
  Neither occurs under (H1), so both are vacuous.
* Corollary AC1 is superseded by I.1(c).
* Propositions FAT and E were not rechecked individually; the claim is plausible and is not used.

## 3. Numerics

**Reproduction.** `code_F/check_window.py` was rerun; its output is identical byte for byte to `code_F/check_window_output.txt` (under one second).

**Independent check** (`code_hostile_F/check_hostile_F.py`). Unlike `code_F`, the far field of the periodic configurations is summed exactly, by
Hurwitz zeta tails (analytic continuation, mpmath) beyond $|\tau|=2$ and direct sums inside, so there is no truncation error. The Theorem C weights
were also checked to be reflectionless through the periodic kernel: the field takes equal values at the three atom classes, to $4\times10^{-16}$.

| Configuration | (2.1) at window atoms, max error | (2.2), relative | $\sum_qw_qS_r(q)$ | $\min_rP/Q$ (sharp (2.3)) | (2.3) crude, $\min[P-(wr^{-\beta}-C_1)]$ | (4.1), right side vs $w$ |
|---|---|---|---|---|---|---|
| Theorem C, $\beta\in\{0.3,0.5,0.8\}$, $\delta\in\{\frac14,-\frac15\}$, dilated by $\frac1{40}$ | $\le3.2\times10^{-14}$ | $\le5.4\times10^{-16}$ | $\le8\times10^{-15}$ | $1.000000000000$ at $r=g$ | $\ge47.8$ | $94$–$318$ vs $0.08$–$1.53$ |
| Heavy-atom periodic equilibria (fifth-pass solver), $\beta\in\{0.5,0.8\}$, $W_0\in\{1,0.2\}$, $N\in\{16,64\}$, dilated by $\frac18$ | $\le2.4\times10^{-13}$ | $\le1.2\times10^{-15}$ | $\le7\times10^{-15}$ | $1.000000000000$ at $r=g$ | $\ge33.9$ | $37.6$–$172$ vs $0.2$–$1$ |
| Theorem J (atom of weight 1 and density on $(g,\infty)$), $\beta\in\{0.3,0.5,0.8\}$, $g=\frac1{32}$ | reflectionless residual $\le1.3\times10^{-7}$ (quadrature) | $\le1.3\times10^{-9}$ | — | $P(r)\ge m(r)^{-1}\!\int R_r$ at $r\in\{0.05,0.1,0.25\}$ | trivial | $143$–$289$ vs $1$ |

Step 4 alone, on 600 random atomic measures: the Tonelli identity holds to $4\times10^{-8}$ relative, and the ratio $\int_0^sP\,/\,$(right side of
(2.4)) is at most $0.82$.

As the constructor says, the crude constant $C_1$ (about 27–111 here) makes (2.3) trivially true in these configurations. The informative checks
are the identities (2.1) and (2.2) and the sharp ratio $P/Q$. Everything is evidence only; no verdict above rests on it.

## 4. Novelty: NEW AS FAR AS WE CAN TELL

Question: is it known that atoms of reflectionless measures, for one-dimensional Riesz-type kernels or for Riesz transforms, are isolated points
of the support, or that full support forces Lebesgue measure under an energy condition such as (H1)?

**Searches** (this pass, in addition to those of `audit_hostile_E.md` §4):
* OpenAlex lists of citing works for:
  * Jaye–Nazarov, *Reflectionless measures for Calderón–Zygmund operators I* (two records, 11 and 4 works) and *II: Wolff potentials and
    rectifiability* (15);
  * Jaye–Nazarov–Reguera–Tolsa, the memoir (14);
  * Jaye–Nazarov, *Reflectionless measures and the Mattila–Melnikov–Verdera uniform rectifiability theorem* (8);
  * Prat–Tolsa, *Non-existence of reflectionless measures for the s-Riesz transform when 0 < s < 1* (1);
  * Melnikov–Poltoratski–Volberg, *Uniqueness theorems for Cauchy integrals* (2008; 16).
* arXiv API queries and web searches on: reflectionless measures with atoms; Riesz transform reflectionless discrete measures; isolated support
  points of critical points and equilibria of one-dimensional interaction energies with power-law repulsion.

**Findings, none overlapping with Theorem I or Corollaries I.1–I.7:**
* *Prat–Tolsa* (Ann. Acad. Sci. Fenn. Math. 40 (2015); arXiv:1502.01483). The setting is $s\in(0,1)$ in every dimension, so for $d=1$ the kernel is
  ours. They assume $L^2(\mu)$-boundedness, hence $s$-growth and no atoms. That excludes $b\,m_1$ and every measure considered here.
* *Jaye–Nazarov I/II and Jaye–Nazarov–Reguera–Tolsa.* Reflectionless measures there are non-atomic by definition, with growth or niceness
  assumptions. *Melnikov–Poltoratski–Volberg* concerns reflectionlessness for the Cauchy (Hilbert) kernel in spectral theory, for continuous
  measures, which is a different problem.
* *A 2026 preprint (arXiv:2609.32179)* on reflectionless measures for Riesz transforms of integer order on Lipschitz graphs, with polynomial growth.
  *Eiderman–Nazarov (arXiv:1701.04500)*, a maximum principle for Riesz transforms. Neither concerns atoms.
* Interaction energies, where the condition is a force balance (equilibrium) in a uniform field with pair potential $-|x|^{1-\beta}$:
  * Carrillo–Figalli–Patacchini (arXiv:1607.08660): *local minimizers* for mildly repulsive $C^2$ potentials have isolated support points. This is the
    opposite regime, and it concerns minimizers, not critical points.
  * Fellner–Raoul: finite sums of Dirac masses for analytic potentials.
  * Carazzato–Fusco–Pratelli (arXiv:2507.22721): *bounded* critical densities in one dimension are continuous inside the support for repulsive
    exponents that include $-|x|^{1-\beta}$. Bounded density is assumed, so atoms are excluded from the start. This is relevant to Theorem AC and
    I.1(c), not to Theorem I, and is an optional related credit for the paper's Theorem AC.
* The antisymmetric cancellation of the window's self-interaction is standard. The paper already credits it for Theorem T; the constructor
  credits it correctly.

**Conclusion.** Theorem I, Corollaries I.1–I.7 and the positive answer to Problem `prob:full` under (H1) are **NEW AS FAR AS WE CAN TELL**.
Caveat: a statement about critical points (not minimizers) of one-dimensional Riesz energies with negative exponent could exist under a
different name; the closest results found assume minimality or a bounded density.

## 5. Required fixes (all minor, fully specified)

* **F1 (Corollary I.5(d)).** Replace "(one of them possibly unbounded)" by "(possibly unbounded; both are unbounded only when
  $\nu=\nu(\{a\})\,\delta_a$)".
* **F2 (Remark I.6).** Replace the sentence "The right side tends to $0$ as $g\to0$ with the rest of $\nu$ fixed (dominated convergence), so (4.1) is
  a lower bound for the gap next to an atom in terms of its weight and of the mass and field around it." by:
  > Since $\tau>g$ on $(g,\frac12]$, the minimum in (4.1) equals $(g/\tau)^\beta$, so (4.1) reads
  > $w\le K_\beta g^\beta(\int_{(g,1/2]}\tau^{-\beta}d\nu+C_1)\le K_\beta(N_0+C_1)g^\beta$, with $N_0=\int_{(0,1/2]}\tau^{-\beta}d\nu<\infty$ as in §2.
  > That is, $g\ge(w/(K_\beta(N_0+C_1)))^{1/\beta}$, a lower bound for the gap next to an atom in terms of its weight, of the field integral $N_0$
  > at the atom and of $C_1$.
* **F3 (§6, "Status of the companion statements").** Replace "equality there is open and would follow from Lemma NS in the cases where $b$ then has
  an atom-free one-sided neighbourhood in the support" by "equality there is open; Lemma NS would not decide it by itself, since such a $b$ is a
  limit of atoms from the side of the support".
* **F4 (§7).** Replace "No literature search beyond the paper and the project files was made; third-party sources were not consulted." by "A
  literature search was made by the sixth-pass hostile audit (`audit_hostile_F.md` §4): new as far as we can tell."

Optional: state the strengthening of §2 (no isolated points in the support implies the classification of Corollary W′), and drop the redundant
$\min\{1,\cdot\}$ in (4.1).
