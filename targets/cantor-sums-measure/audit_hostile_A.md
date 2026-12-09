# Hostile audit of constructor A — cantor-sums-measure (N190 = P058-Q3)

Curated by Paata Ivanisvili

Hostile auditor A, 2026-12-09. Audited version: `constructor_A.md` (275 lines), `NOTE.md` v1 (~21:55 UTC) and `code_A/` as
found at ~21:55 UTC. The blind reconstruction was not read. Scratch code and outputs are in `code_hostile_A/` (listed in §5).

## 0. Bottom line
- **No fatal or major error in any [proved] claim.** Lemma 2.1, the cell form (V), Theorem 3.1, Corollary 3.2, the
  certificate for $(\frac{283}{1000},\frac38)$ and Theorem 3.3 are correct.
  - All four verifier runs reproduce exactly.
  - An independently written exact checker, using a different algorithm, confirms all three certificates and the box.
- **One real defect, in the tool rather than the results** (finding M1). `verify_cert.py` and `verify_box.py` do not enforce
  the hypothesis $(n,m)\neq(0,0)$ of Lemma 2.1, and `verify_cert.py` provably accepts a false certificate.
  - The shipped certificates use only moves with $n,m\ge1$, so the theorems stand.
- **Novelty.** The explicit certified pairs and the explicit box are NEW AS FAR AS WE CAN TELL, but only as explicit
  instances. The phenomenon is KNOWN in kind: Pourbarat 2015 gives a non-explicit open set, and the "every $\lambda$" upgrade
  is the folklore invariance.
  - **Recommendation:** not a partial answer to (a). Do not grant "partial (modest/incremental)" status for N190(a); record
    the result as a verified side result (§4.4).

## 1. Verdict table
| item | claim | verdict |
|---|---|---|
| Lemma 2.1 (C1) | recurrent family $\Rightarrow F(\rho)\subset S(\rho)$ | VALID (KNOWN in substance, as stated) |
| cell form (V) | (V) $\Rightarrow$ hypothesis of Lemma 2.1 for every $\rho\in Q_i$ | VALID |
| Theorem 3.1 (C2) | $(\frac{1413}{5000},\frac{751}{2000})$: $S(\rho)\supset F_i$ on $[\frac34,\frac32]$; $C_a+C_b\supset[0.01,1.98997]$ | VALID (computer-assisted, exact) |
| admissibility, non-resonance | $\tau_a\tau_b=\frac{353721}{360884}=0.980152$, $d_a+d_b=1.256153$, factorizations | VALID |
| Corollary 3.2 (C3) | interior for every $\lambda\ne0$ | VALID |
| C4 | $(\frac{283}{1000},\frac38)$, $\tau\tau'=\frac{849}{868}$: same conclusions | VALID (computer-assisted, exact) |
| Theorem 3.3 (C3b) | one family for every $(a,b)\in B=[\frac{1413}{5000}\pm10^{-7}]\times[\frac{751}{2000}\pm10^{-7}]\subset\mathcal R$ | VALID (computer-assisted, exact); can be strengthened (m2) |
| §3.3 | gaps of $S(1)$ confined to $[0,0.01)\cup(1.99,2]$ | VALID |
| §3.4, C4′ | search succeeds only near Pourbarat's point | VALID as [numerical]; wording overstated (m4) |
| §4, C6, C9 | $(\frac14,\frac13)$ not certified | VALID as [failed]; one sentence is [heuristic], one run unlogged (m3) |
| §5, C5 | upper semicontinuity, invariance, dense $G_\delta$ | VALID WITH FIXES (m1) |
| §6, C7, C8 | part (b) numerics | VALID as [numerical] (not re-run; no proof claimed) |
| §8 | smallest missing lemma | VALID WITH FIXES (m3, item 3) |
| `verify_cert.py`, `verify_box.py` | exact verifiers | VALID WITH FIXES (M1, m5) |
| novelty of C2–C4 | explicit instances in $\mathcal R$ | NEW AS FAR AS WE CAN TELL (explicit only); KNOWN in kind; ETDS 2023 caveat stands but is weaker |
| status for (a) | — | not a partial answer (§4.3–4.4) |

## 2. What was checked, and how

### 2.1 Lemma 2.1
- **Growth of $N_k$.** $\rho_k\in I$ makes $N_k\log\frac1a-M_k\log\frac1b$ bounded. Since each move has $n+m\ge1$, $N_k+M_k\ge k$,
  so both $N_k$ and $M_k$ tend to infinity. Only $N_k\to\infty$ is used.
- **Unwinding.** Uses $x_{i-1}=a^{n_i}x_i+t_{u^{(i)}}+\rho_{i-1}s_{v^{(i)}}$ and $a^{N_{i-1}}\rho_{i-1}=\rho b^{M_{i-1}}$.
  - Block $i$ of $U$ occupies digits $N_{i-1},\dots,N_i-1$, so $\sum_ia^{N_{i-1}}t_{u^{(i)}}=t_U$. Likewise for $s_V$.
- **Limit.** $y_k\in S(\rho)$ (pad the words with zeros). Then $|x-y_k|\le a^{N_k}\sup_\Omega|x|\to0$, and $S(\rho)$ is compact.
- **Why $(0,0)$ must be excluded.** If $(0,0)$ were allowed, every bounded $\Omega$ would qualify, since each point is its own
  child. This exclusion is exactly what the verifiers fail to enforce (M1).

### 2.2 Cell form (V)
- **Interval bound.** Since $s_v\ge0$ and $r_i\le\rho\le r_{i+1}$,
  $a^n[p,q]+t_u+\rho s_v\supset[a^np+t_u+r_{i+1}s_v,\,a^nq+t_u+r_is_v]$.
- **Child stays in $\Omega$.** Then $x'\in[p,q]\subset G\subset F_j$ for the cell $j\ni\rho'=\kappa\rho$, and $\rho'\in\kappa Q_i\subset I$.
- **Cell boundaries.** Every point of $\Omega=\bigcup_iQ_i\times F_i$ lies in some $Q_i\times F_i$, and (V) is checked for every $i$.
  - A point with $\rho=r_{i+1}$ and $x\in F_{i+1}\setminus F_i$ is handled by cell $i+1$.
  - In $G$ only a cell containing $\rho'$ is needed. Dropping a cell that meets $\kappa Q_i$ only at an endpoint (as the code
    does) is therefore sound: that endpoint lies in the neighbouring cell, which is kept.
- **Merged components.** For a closed interval $J$, "inside one component of a finite union of closed intervals" is the same
  as "inside the union". So every point of $J$ lies in some child image, which is all Lemma 2.1 needs.
- **Union over moves.** The code takes the union over all moves at once, which matches (V) as written in §2 of the write-up.
  Lemma 2.1 lets each point use its own move.

### 2.3 Theorem 3.1, Corollary 3.2, C4
- **Re-runs.** Single-threaded, `nice -n 10`: `verify_cert.py` on the three certificates, and `verify_box.py ... 1/10000000`.
  - All give 0 failing cells, with child-image counts 1,209,834 / 1,287,696 / 1,209,722 / 1,208,881.
  - These are identical to the recorded outputs (`rerun_*.out`).
- **Verifier read line by line.**
  - $a,b$ are read from strings into `Fraction`. JSON doubles (edges and $F$ endpoints) become `Fraction(float)`, which is exact.
  - The words $t_u,s_v$ are computed exactly, $\kappa Q_i\subset I$ is enforced, and every comparison is between exact rationals.
  - `merge` joins touching intervals. The coverage test (last merged component starting at or before $s$ must end at or after
    $e$) is correct.
  - The certificates' edges are strictly increasing, from exactly $3/4$ to exactly $3/2$, and 2000/2000 cells are non-empty.
- **Independent exact checker** (`indep_verify.py`). It differs from the constructor's verifier as follows:
  - it conservatively includes touching cells;
  - it intersects pairwise and checks coverage by a greedy sweep;
  - it asserts that moves are integers with $n,m\ge0$ and $\neq(0,0)$, that edges are strictly increasing, that no cell is
    empty, and that components are well-formed.

  It reports 0 failing cells for all three certificates (`indep_verify.out`).
- **Robustness radius.** This is the largest $r$ such that coverage survives shrinking every child image by $r$ at both ends; it
  is a float-bisection diagnostic.
  - It is $1.0\cdot10^{-12}$ for both Theorem 3.1 certificates (cells 422 and 1197) and $1.0\cdot10^{-6}$ for the m6 family
    (cell 413).
  - So Theorem 3.1 and C4 hold only with about $10^{-12}$ to spare. Exact arithmetic, which is what is used, is essential.
- **Mutation tests** (`mutation_test.out`).

  | mutation | `verify_cert.py` | `indep_verify.py` |
  |---|---|---|
  | add a component $[2.5,2.6]$ outside the hull | rejected (1 cell) | rejected (1 cell) |
  | same family with $a=\frac14$ | rejected (960 cells) | rejected (960 cells) |
  | drop the move $(1,1)$ | rejected (100 cells) | rejected (100 cells) |
  | add the move $(0,0)$, with full hulls | **accepted (false)** | rejected |
- **Necessary-condition cross-check** (`outer_check.py`). $X_{n,m}(\rho)=\bigcup_{u,v}[t_u+\rho s_v,\,t_u+\rho s_v+a^n+\rho b^m]$ is
  an outer approximation of $S(\rho)$, so a correct certificate must satisfy $F_i\subset X_{n,m}(\rho)$.
  - At depth $(10,13)$, tested at $\rho=r_i$, the cell midpoint and $r_{i+1}$ for all cells: no violation for either pair.
  - At depth $(20,26)$, on 231 and 258 cells respectively: no violation.
- **Consistency with K3** (`k3_gaps.py`). For $\rho$ in the window $W=(\frac a{1-2b},\frac{1-2a}b)$, $S(\rho)$ has the genuine gap
  $(a+\rho b,\min(\rho(1-b),1-a))$. Copies near 0 come from every $(n,m)$ with $b^m/a^n\in W$.
  - Main pair: $W=(1.13494,1.15792)$, and the first hit is $(n,m)=(97,125)$, giving a gap of $S(1)$ near $10^{-53.4}$ of width
    about $10^{-56}$.
  - $(\frac{283}{1000},\frac38)$: the first hit is $(4,5)$, giving the gap $(4.596146,\,4.599016)\cdot10^{-3}$, which the outer
    approximation resolves.
  - Both gaps lie below 0.01, as Theorem 3.1 requires. This is consistent with the write-up's §3.3, which explains why the
    search must start away from the endpoints.
- **Admissibility and non-resonance** (`admissibility.out`, exact rationals and 50-digit logs).
  - $\tau_a\tau_b=\frac{353721}{360884}=0.980152$ and $\frac{849}{868}=0.978111$; $d_a+d_b=1.256153$ and $1.255806$.
  - The exponent vectors over the primes $\{2,3,5,157,751\}$ and $\{2,3,5,283\}$ are linearly independent, so $a^p=b^q$
    forces $p=q=0$.
  - The distances to Pourbarat's point $(\gamma^{-40},\gamma^{-31})=(0.2825718,0.3755129)$ are $2.8\cdot10^{-5}$ and
    $5.1\cdot10^{-4}$ (sup norm). All $\kappa$ values match.
- **Corollary 3.2.**
  - $\log\sigma=\log\frac32-\theta$ with $\theta=(j\alpha-A)\bmod\beta\in[0,\log2]$, so $\sigma\in[\frac34,\frac32]$.
  - The exponents satisfy $i,j\ge0$, as forward invariance requires. Any tail of an irrational rotation orbit is dense.
  - Any $\rho$-interval of positive length would suffice for non-resonant pairs; here $w=\log2<\beta=1.2637$.
  - The case $\lambda<0$ uses $C_b=1-C_b$.

### 2.4 Theorem 3.3
- **Digit weights.** $w_0(a)=1-a$ is decreasing. For $j\ge1$, $w_j(a)=a^j(1-a)$ has $w_j'(a)=a^{j-1}(j-(j+1)a)>0$ for
  $a<\frac j{j+1}$, hence on $(0,\frac12)$. So digit-wise endpoint choices bound $t_u$ and $s_v$.
- **Worst endpoints.** $L=a_1^np+t_u^{\max}+r_{i+1}s_v^{\max}$ and $R=a_0^nq+t_u^{\min}+r_is_v^{\min}$. These are valid because
  $p,q\ge0$ (asserted in the code) and $s_v\ge0$.
- **Enlarged child range.** The range is $[\kappa_{\min}r_i,\kappa_{\max}r_{i+1}]$ with $\kappa_{\min}=b_0^m/a_1^n$ and
  $\kappa_{\max}=b_1^m/a_0^n$.
  - Admissibility is checked on the enlarged range.
  - $G$ computed on it is contained in the $G$ of every fixed $(a,b)\in B$, because more cells are intersected.
- **Common sub-interval.** For each fixed $(a,b)\in B$, the true child image contains $[L,R]$. So (V) holds at $(a,b)$, and
  Lemma 2.1 applies with the same $\Omega$.
- **$B\subset\mathcal R$.** $\tau$ and $d$ are increasing in each variable. The maximum of $\tau_a\tau_b$ is $0.98015336$ at
  $(a_1,b_1)$, and the minimum of $d_a+d_b$ is $1.2561523$ at $(a_0,b_0)$. So the stated bounds 0.9802 and 1.256 hold.
- **My own box implementation**, with independent term bounds: 0 failing cells.
- **Pointwise exact checks of the m6 family.**
  - The 4 corners of $B$ and 3 interior rational points: 0 failures.
  - $\pm3\cdot10^{-7}$ outside $B$: 0 failures.
  - $(+10^{-6},+10^{-6})$ and $(-10^{-6},+10^{-6})$: 65 and 141 failing cells. The test is discriminating, not vacuous.

### 2.5 §5
- **Upper semicontinuity.** $d_H(S(\lambda),S(\lambda'))\le|\lambda-\lambda'|$ because $C_b\subset[0,1]$, and Lebesgue measures of
  shrinking closed neighbourhoods decrease to $\mathrm{Leb}\,S(\lambda)$.
- **Invariance.** $g(a\sigma)\le2a\,g(\sigma)$ and $g(\sigma/b)\le2g(\sigma)$ both hold.
  - In fact $Z$ and $P$ are fully invariant: $g(a\sigma)\ge a\,g(\sigma)$ and $g(\sigma/b)\ge g(\sigma)$; for $P$, a union of two
    closed sets with interior has a piece with interior.
- **Item 3.** The density step needs non-resonance (m1).
- **(b) for one $\lambda$ versus a dense $G_\delta$.** The equivalence is correct for $(\frac14,\frac13)$. So is the criterion
  "$\inf_Jg=0$ on every open $J$", since each $\{g<1/q\}$ is then open and dense, and Baire applies.

### 2.6 Labels
- §4 is tagged [failed] and §6 is tagged [numerical], as required. The heuristic paragraph in §6 is clearly marked.
- Three sentences are stated more strongly than their evidence supports (m3, m4).

## 3. Findings by severity
There are no FATAL or MAJOR findings against the mathematics.

**M1 (MEDIUM: tool soundness; theorems unaffected).**
- **Defect.** Neither `code_A/verify_cert.py` nor `code_A/verify_box.py` checks:
  - that moves are pairs of non-negative integers other than $(0,0)$;
  - that the edges are strictly increasing and span `rho_range`.

  Empty cells are skipped (`if not F[i]: continue`) instead of rejected.
- **Demonstration** (`code_hostile_A/mutation_test.py`). Add the move $(0,0)$ to `cert_02826_03755.json` and replace every
  $F_i$ by the full hull $[0,1+r_i]$. `verify_cert.py` then reports `cells_failing_V = 0, nonempty_cells = 2000`.
  - In effect it "proves" $C_a+\rho C_b\supset[0,1+r_i]$ for every $\rho\in Q_i$, that is, no gaps at all on
    $[\frac34,\frac32]$.
  - This is false by K3. It is also false directly: for $\rho\in W=(1.1349,1.1579)$ the first-level gap
    $(a+\rho b,\min(\rho(1-b),1-a))\approx(0.71,0.72)$ is genuine and lies inside $[0,1+r_i]$.
- **Why the theorems stand.** The shipped certificates use only $(1,1),(2,2),(2,3),(3,4),(4,5)$, have strictly increasing edges
  from exactly $3/4$ to exactly $3/2$, and have no empty cell. `indep_verify.py` checks all of this and asserts it.
- **Exact fix.** In both verifiers, directly after `moves = ...` and `F = ...`, insert:
  ```python
  assert all(type(n) is int and type(m) is int and n >= 0 and m >= 0 and (n, m) != (0, 0) for n, m in moves)
  assert all(edges[k] < edges[k + 1] for k in range(N))
  assert (edges[0], edges[-1]) == (Fr(C["rho_range"][0]), Fr(C["rho_range"][1]))
  assert all(s <= e for cell in F for s, e in cell)
  ```
  Then replace `if not F[i]: continue` by `if not F[i]: bad.append(i); continue`. An empty cell makes the "for every
  $\rho\in[\frac34,\frac32]$" statements vacuous on that cell, so it should count as a failure.

**m1 (MINOR: §5 item 3 needs non-resonance).** The sentence "$Z\neq\emptyset$ implies $Z\supset\{a^ib^{-j}\sigma_0\}$, which is
dense by the argument of Cor. 3.2" is false for resonant pairs, whose orbit is discrete on the log scale. The same applies to
"$P\neq\emptyset$ implies $P$ is dense". Fix: begin item 3 with "If $\log b/\log a\notin\mathbb Q$ (e.g. for
$(\frac14,\frac13)$), …". Make the same change in C5.

**m2 (MINOR: Theorem 3.3 is understated).** The restriction "For every non-resonant $(a,b)\in B$ (… Lebesgue-almost every pair
in $B$)" is unnecessary.
- On $B$, $\log b/\log a\in[0.7750879,\,0.7750888]$, and every rational in this range has denominator $q\ge1694$
  (the first is $1313/1694$).
- If $b=a^{p/q}$ with $\gcd(p,q)=1$, then $\{a^ib^{-j}:i,j\ge0\}=\{a^{k/q}:k\in\mathbb Z\}$ and $a^{1/q}>0.9992>\frac12$. So the
  translates $a^{k/q}[\frac34,\frac32]$ cover $(0,\infty)$.
- Exact fix: replace the last sentence of Theorem 3.3 by "For every $(a,b)\in B$, $C_a+\lambda C_b$ has non-empty interior for
  every $\lambda\neq0$. For non-resonant pairs this is Cor. 3.2. If $b=a^{p/q}$ with $\gcd(p,q)=1$, then $q\ge1694$ on $B$,
  $\{a^ib^{-j}\}=\{a^{k/q}:k\in\mathbb Z\}$ and $a^{1/q}\ge\frac12$, so the same invariance argument applies."
- Make the same change in C3b and in the `NOTE.md` bottom line.

**m3 (MINOR: labels and overstatement).**
1. Summary item 3 and §4 say "The failure is diagnosed (erosion cascade), so it is not evidence against intervals". This is a
   heuristic inference. Fix: "The failure has a plausible mechanism (erosion cascade) [heuristic]; it is weak evidence either
   way."
2. "Cells of relative width down to $3.5\cdot10^{-5}$" rests on the 300/3000/20000-cell runs, whose "logs [were] not kept".
   Fix: rerun the 20000-cell case and save the log, or append "(unlogged runs)" in the Summary, the §4 table, §8 and C6.
3. §8 says "Up to pruning and rounding, the greatest-fixed-point search would find any family that is uniform on ρ-cells".
   Fix: "… would find any family that satisfies (V) on the same cell grid with the same move set, is contained in the initial
   sets (hulls, or $[\delta_0,1+r_i-\delta_0]$), and has no component shorter than the pruning threshold (up to the child
   margin)." Pruning short components is not monotone-safe, so the qualifier is needed.

**m4 (MINOR: §3.4 and C4′ wording).** "Success is governed by $|\log b/\log a-\frac{31}{40}|$, not by closeness to the thickness
curve" is drawn from two successes and the nine failures listed in §3.4 (plus those in `code_A/gfp_runs.txt`), all in one
search configuration. Fix: "In these runs, success tracks
$|\log b/\log a-\frac{31}{40}|$ rather than closeness to the thickness curve."

**m5 (MINOR: code documentation).**
- The `verify_cert.py` docstring says "(V) … there is one move $(n,m)$ … such that J is contained in a single component of the
  union over all words". The code, correctly, takes the union over all moves and words. Fix: replace the docstring's (V) by the
  (V) of `constructor_A.md` §2.
- `code_A/README.md` says only `verify_cert.py` produces a proof, while `verify_box.py` is the proof tool for Theorem 3.3.
  Fix: "Only `verify_cert.py` and `verify_box.py` produce proofs."

**Note (optional).** State the robustness radius (about $10^{-12}$) in §3.2. A float re-implementation of the check would then
not be mistaken for a proof.

## 4. Novelty

### 4.1 Sources checked, in addition to the constructor's §7
- **Pourbarat, CCM 17(5) 2015** (arXiv:1306.5879, TeX read).
  - Theorem 2 covers the pair $p=1.0321^{40}$, $q=1.0321^{31}$ ($\tau\tau'=0.98006$). It states that this pair has stable
    intersection and so answers affirmatively the problem of finding a non-empty open set of affine pairs with both lateral
    thickness products below 1 and stable intersection.
  - The final Proposition gives an interval in $C_\alpha-\lambda C_\beta$ for every $\lambda\neq0$ for that pair.
- **Pourbarat, DCDS 38 (2018)** (arXiv:1306.5880, TeX of v6–v10). Theorem 7(II): an irrational log ratio and $\tau\tau'<1$
  imply that the sum is not the full interval, for every $\lambda$.
- **Pourbarat, arXiv:1306.5880 v12 (2026)**, "Measure theoretic structure of the sum of two affine Cantor sets". This is a
  later paper posted under the same arXiv number; TeX read.
  - Its closing section summarises what is known in region II ($\mathcal R$ together with the arc $d_a+d_b=1$): a.e. positive
    measure on lines, plus the resonant curves. Nothing is listed for explicit non-resonant pairs.
  - It restates the ETDS 2023 results for middle homogeneous sets: irrational log ratio implies not the full interval;
    rational log ratio gives an exact criterion; and resonant 2-middle pairs with full-interval sums.
- **Pourbarat, ETDS 43(5) 2023.** Abstract only (closed access, not on arXiv, zbMATH has no details). The "explicitly
  present[ed] pairs … with stable intersection while not satisfying the generalized thickness test" are, by the restatement
  above, most likely resonant. This is not confirmed.
- **Pourbarat, arXiv:2411.14861 v4.**
  - A recurrent set implies that $K-sK'$ contains an interval.
  - Lemma A1 is the invariance used in Cor. 3.2.
  - Theorem D is an abstract criterion; no explicit middle-$\alpha$ pairs are given.
- **Pourbarat, DCDS 45(6) 2025**, "On the sum of two homogeneous Cantor sets". Abstract: dimensions of sums, plus
  $f(C_\alpha)+g(C_\beta)$ and products. Not in `NOTE.md`; add it to the map.
- **Honary–Moreira–Pourbarat 2005** (zbMATH review, and the account in CCM 2015). Pairs with only one lateral product below 1.
  For middle-$\alpha$ pairs both lateral products equal $\tau\tau'$, so such pairs cannot be middle-$\alpha$ pairs.
- **Pourbarat, JDE 2019.** Assumes both lateral products are at least 1.
- **Moreira–Yoccoz 2001.** Open dense set in the $C^\infty$ topology; nothing explicit for affine pairs.
- **Mendes–Oliveira 1994** (text).
  - Theorem D characterises when $C(\lambda)+C(\lambda^\theta)=[0,2]$. The irrational case (interval iff $\tau\tau'\ge1$) is
    completed in Cabrelli–Hare–Molter 2002.
  - The Cantorval examples are multi-interval homogeneous sets.
  - Theorem C is a trichotomy on a dense set of resonant parameters and does not decide which case occurs.
- **Muñoz–Vera–Plaza, Proyecciones 1995** (full text). In the "dark region" ($=\mathcal R$) there are always gaps for
  irrational log ratio. The paper says explicitly that the sum "may be an M-Cantorval", without deciding.
- **Anisca–Chlebovec, Nonlinearity 2009** (text). Topological classification only (five types, including for every irrational
  log ratio); no interior criterion in $\mathcal R$.
- **Cabrelli–Hare–Molter 2002** (text). For irrational $s$, $C_a+C_{a^s}$ is an interval iff $\tau\tau'\ge1$.
- **Solomyak, 2014 lecture notes.** For a.e. pair in $\mathcal R$ the measure is positive, "but the question of interior
  remains open".
- **Citing-work screens** (titles and abstracts): works citing CCM 2015 (11), ETDS 2023 (9) and DCDS 2018 (16). The relevant
  ones are:
  - Nowakowski, TMNA 2024: same base, hence resonant.
  - Nowakowski, Indag. Math. 2025: $C(a)-C(a)$.
  - Jung–Lai, JLMS 2026: existence of some Cantor set.
  - Nassiri–Zareh Bidaki 2025: higher dimensions.
  - Gorodetski–Northrup: almost-everywhere results.

  None gives explicit non-resonant middle-$\alpha$ pairs in $\mathcal R$ with interior.
- **Not re-read in full:**
  - Takahashi 2017 (products, a different problem) and Takahashi 2019 (read by the constructor);
  - Hare–Mendivil–Zuberman 2013 (gap rearrangements, a different family);
  - Astels 2000 (normalized thickness reduces to $\tau\tau'\ge1$ for symmetric middle sets);
  - Anisca–Ilie and Anisca–Chlebovec–Ilie (abstracts only: structure of sums).
- **Targeted search result.** No source states that non-resonant pairs near $(\gamma^{-40},\gamma^{-31})$ have sums containing
  intervals. The only route found is the openness of stable intersection in CCM 2015, which is non-explicit.

### 4.2 Assessment
- **NEW AS FAR AS WE CAN TELL.** C2, C4 (explicit pairs) and C3b (explicit box) are, to our knowledge, the first explicit
  non-resonant middle-$\alpha$ pairs in $\mathcal R$ with intervals in $C_a+\lambda C_b$.
  - The ETDS 2023 caveat remains, but Pourbarat's 2026 restatement of that paper (arXiv:1306.5880 v12) makes an overlap
    unlikely.
- **KNOWN in kind.** CCM 2015 gives a non-explicit open neighbourhood $U$ of $(\gamma^{-40},\gamma^{-31})$ in which every pair
  has stable intersection, hence intervals for $\lambda$ in an interval.
  - For every non-resonant pair in $U$, the folklore invariance (Lemma A1 of arXiv:2411.14861) then gives interior for every
    $\lambda\ne0$.
  - So "an open set of non-resonant pairs in $\mathcal R$ whose sums have interior for every $\lambda$" has been available
    since 2015.
  - The certified points lie $3\cdot10^{-5}$ and $5\cdot10^{-4}$ from that point. The certified box has side $2\cdot10^{-7}$.
- **What is genuinely added.**
  - Explicit coordinates and a quantified box.
  - An exact, reproducible verification pipeline.
  - [numerical] evidence that this method certifies only a small neighbourhood of the resonant point.

### 4.3 Is it a partial answer to (a)?
No. (a) asks for positive measure for **every** pair with $d_a+d_b>1$ and irrational $\log b/\log a$.
- Before this work, the answer was already known to be yes:
  - with interior, on a non-empty open set (Pourbarat 2015);
  - for Lebesgue-almost every pair (Solomyak 1997).
- The certified set lies within $3\cdot10^{-5}$ of a point around which the answer was already known to be yes on an open
  set (of unknown radius). It adds no new class of pairs and no reduction of the question.
- The constructor's own §3.4 and §4 show that the method collapses away from the resonant point, including on the test pair
  $(\frac14,\frac13)$ and on the 31/40 curve deeper in $\mathcal R$.

### 4.4 Recommendation
- **Do not grant "partial (modest/incremental)" status for N190(a).**
- Record C2, C3, C3b and C4 as a verified side result: "explicit computer-certified instances. NEW AS FAR AS WE CAN TELL as
  explicit instances; KNOWN in kind (K8 plus the folklore invariance)." Apply the fixes M1 and m1–m5.
- What would upgrade it to partial: a certificate for a pair that is not tied to a known stable-intersection point. Examples
  are the test pair $(\frac14,\frac13)$, a pair on the 31/40 curve with $\tau\tau'\le0.9$, or a certified region of
  macroscopic size.

## 5. Files in `code_hostile_A/`
| file | content |
|---|---|
| `rerun_verify_*.out`, `rerun_verify_box_1e-7.out`, `rerun_done.flag` | re-runs of the constructor's verifiers (identical to the recorded outputs) |
| `indep_verify.py`, `run_indep.sh`, `indep_verify.out` | independent exact checker (assertions, `--box`, `--point`, robustness radius) and its outputs |
| `mutation_test.py`, `mutation_test.out` | 4 mutated certificates (written to /tmp) against both verifiers; M1 demonstration |
| `outer_check.py`, `outer_check.out` | necessary-condition cross-check $F_i\subset X_{n,m}(\rho)$; gaps of $X(1)$ |
| `k3_gaps.py`, `k3_gaps.out` | exact K3 windows and the first genuine gaps of $S(1)$ for both pairs |
| `admissibility.py`, `admissibility.out` | exact $\tau\tau'$, $d_a+d_b$, factorizations, box $\subset\mathcal R$, distances to Pourbarat's point, $\kappa$ |

Third-party sources were downloaded to /tmp only. No git writes were made, and no constructor file was edited.
