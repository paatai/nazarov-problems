# Hostile audit of constructor A — uncentered-maximal-dimension (N029)

Audited version: `constructor_A.md` (359 lines, 2026-12-09) and `code_A/`, read against `NOTE.md` and the verified project paper
`paper/maximal-lower-bound/main.tex` (N024: Lemma `lem:lerner`, Lemma `lem:slice`, Corollary `cor:1d`). The blind files
(`blind_statements_A.md`, `blind_reconstruction_A.md`, `code_blind_A/`) were not read. Scratch code and outputs: `code_hostile_A/` (index in §6).

## 0. Bottom line

- **No [proved] claim is false.** I re-derived every proof line by line: Prop. 2.1, Lemma 3.1, Thm 3.3 (as an implication),
  Props 4.1, 4.3, 5.1, 5.2, Lemma 7.2 and Prop. 7.3. The required fixes are labels, wording, two short missing arguments,
  and two wrong approximations in an aside.
- **One SERIOUS finding (novelty and framing; it changes how the "missing lemma" should be read).** The constructor's partition
  lemma is the *Bennett–Sharpley tiling problem*, which Trotter studied in 1985:
  - the exact version (PL) is **false** for squares in ℝ² (a square with two tiny square holes; it is a voxel set after scaling);
  - it is **false** for cubes in ℝⁿ, n ≥ 3 (a polycube homeomorphic to a ball);
  - it is true for simply connected and annular planar sets and for boxes in every dimension.

  The constructor's claim "no statement of (FPL)/(PL) or of Thm 3.3 found" and the NEW label on the reduction must be
  corrected. Only the fractional relaxation (FPL) survives as the missing lemma. Trotter's fault-line argument does not
  touch it, and I could not break it.
- **(FPL) under attack.** I tested 134 further voxel sets in dimensions 2, 3 and 4 (115 adversarial, 13 deep, 6 scaled-down
  Trotter sets), plus 9 reruns of the constructor's cases. They include deep sets, many holes and multiscale holes. The LP
  value equals |V| in every case (relative excess at most 10⁻¹¹ in absolute value). Exact partitions were found in 133 of
  134 sets; the remaining one hit the MILP time limit. Seven partitions were checked independently in exact integer
  arithmetic. One further Trotter-type instance did not finish within the time box.

## 1. Verdict table

| Claim (constructor's label) | Verdict | Finding |
|---|---|---|
| Prop. 2.1, $c_{\rm cube}(n+1,p)\le c_{\rm cube}(n,p)\le\frac p{p-1}$ [proved] | VALID | — |
| Remark 2.1(ii) and §4.2, exact reduction for functions of fewer variables [proved] | VALID WITH FIXES | m1 |
| Lemma 3.1 [proved] and the indicator bound $1+\frac{C^{-p}}{p-1}$ | VALID | i1 |
| Thm 3.3, (FPL$_{n,C}$) ⟹ (LSA$_C$), norm bound, restricted bound [proved, conditional] | VALID as an implication | S1 (novelty), m2 |
| Remark 3.3(i) | VALID | — |
| Remark 3.3(ii), duality [heuristic] | correctly labelled; the easy direction is VALID | i3 |
| Remark 3.3(iii), (LSA$_1$) for $M_S$ by slicing | VALID (N024 `lem:slice` plus 1D rising sun on each slice) | — |
| §3.4, status of (FPL) | VALID WITH FIXES | S1, m3 |
| §3.5 and §6.5, KLS set [KNOWN plus numerical] | VALID (KLS example confirmed in the arXiv text; numbers reproduced) | i4 |
| Prop. 4.1, $K$-radial non-increasing $f$ [proved] | VALID | — |
| Prop. 4.3, products and $\rho(1_{[0,1]})=\frac{p+3}{p+1}$ [proved] | VALID | — |
| §4.4, cross-polytope [heuristic] | correctly labelled; constants VALID | m10 |
| Prop. 5.1 [proved] | VALID | — |
| Prop. 5.2 [proved] | VALID | — |
| §5.2, exact level-set formula (unlabelled) and $C(p)$ [heuristic] | formula VALID WITH FIXES; asymptotics correctly labelled | m5 |
| §5.3, ball-indicator formula [proved formula] | VALID WITH FIXES | m6 |
| Lemma 7.2 [proved; standard] | VALID; the asides on thresholds are wrong as $p\to1$ | m7 |
| Prop. 7.3, $\kappa_n(\lambda)$ [proved] | VALID | m8 |
| §7.1 [KNOWN] | VALID (citations checked) | — |
| §6, numerics | VALID WITH FIXES (labels; exactness of the MILP certificates) | m4, m9 |
| Summary items 1–8 | VALID WITH FIXES | S1, m2, m9 |
| §9, novelty labels | INVALID for Thm 3.3 and (PL); otherwise acceptable | S1, §5 |

## 2. Findings by severity

### FATAL
None.

### SERIOUS

**S1. Missed literature: the partition lemma is the Bennett–Sharpley tiling problem, and its exact form is false (Trotter 1985).**
Source: W. T. Trotter, *Tiling bounded open sets with squares that touch the boundary*, in *Discrete Geometry and Convexity*,
Ann. New York Acad. Sci. 440 (1985), 304–322. It is freely available on the author's page; I read it from a copy in /tmp, not
stored in the repository. Trotter's tilings are exactly the constructor's (PL): closed squares or cubes inside $\bar S$, with
disjoint interiors, covering ${\rm int}\,S$, each meeting $\partial S$. His results:
- **Thm 1 and Thm 2.** Every planar open set homeomorphic to a disc or to an annulus can be tiled by squares touching the boundary.
- **Thm 3.** Let $S=(-100,100)^2$ minus the two closed squares of side $\varepsilon=0.01$ centred at $(\mp(\frac12+\frac\varepsilon2),0)$.
  This $S$ has **no** tiling by squares each touching $\partial S$. All coordinates are multiples of $0.005$, so after scaling by
  200 the closure $\bar S$ is a voxel set: $40000^2$ voxels with two $2\times2$ holes 200 voxels apart. **Hence (PL) is false
  for voxel sets in $\mathbb R^2$.**
- **Thm 6.** For every $n\ge3$ some open set homeomorphic to a ball has no tiling by cubes touching its boundary. For $n=3$ it
  is ${\rm int}\big((\bar S\times[0,1000])\cup([-100,100]^2\times[1000,1001])\big)$, the 2D set above drilled as two deep holes
  into a box, so again a voxel set after scaling. Trotter also states, without proof, that the open octahedron in $\mathbb R^3$
  has no such tiling.
- **Thm 4 and Thm 5.** Every bounded open set in $\mathbb R^n$ ($n\ge2$) can be tiled by **boxes** touching the boundary. This
  is the global counterpart of KLS for rectangles and of N024's slicing for $M_S$.
- **§4 (concluding remarks).** The problems "were proposed by Bennett and Sharpley [C. Bennett, R. Sharpley, *Weak-type
  inequalities for $H^p$ and BMO*, Proc. Sympos. Pure Math. 35 (1979), 201–229], who tried to extend the elementary argument
  that every bounded open subset of $\mathbb R^1$ can be tiled by closed intervals each of which touches the boundary." That
  one-dimensional argument is precisely the rising-sun proof behind Lemma 3.1 and Thm 3.3. I did not obtain the Bennett–Sharpley
  paper itself, so the exact maximal-function statement they targeted should be checked before it is quoted.

  Also relevant: A. Spillner, *Minimum boundary touching tilings of polyominoes*, Math. Logic Quart. 52 (2006), an algorithm for
  simply connected polyominoes.

Consequences for the audited text. No [proved] statement uses (PL). Thm 3.3 assumes (FPL$_{n,C}$), and Trotter's proof (fault
lines of an *exact* tiling, "Tunnel" and "Tangent" properties) says nothing about fractional covers. In the §3.2 definition the
cubes may even leave $V$: for Thm 3's set, tiling the one-hole square (Thm 2) gives an admissible cover with excess mass only
$\varepsilon^2$. So the theorem stands. However:
- the reduction "partition ⟹ sharp lower bound" is not new in substance;
- the integral version of the "smallest missing lemma" has been known to be false since 1985;
- the evidence in Summary item 3 and §6.4 ("exact partitions in all 93 MILP runs") cannot support a general (PL). Trotter's
  obstruction lives at scale ratios of about 1 : 100 : 20000 (hole : gap : outer side), far beyond the tested grids (at most
  $48^2$ and $10^3$). My scaled-down versions (§3) also all partition.

Exact fixes:
1. §9 last bullet, Summary item 2 and the Thm 3.3 label: replace "NEW AS FAR AS WE CAN TELL" for the reduction with:
   "The implication 'boundary-touching tilings of level sets ⟹ sharp level-set inequality' is the motivation of the
   Bennett–Sharpley tiling problem (Bennett–Sharpley 1979, as recorded in Trotter 1985, §4): KNOWN IN SUBSTANCE.
   NEW AS FAR AS WE CAN TELL: the fractional, approximate relaxation (FPL$_C$) with cubes allowed to leave $V$, the reduction to
   voxel sets with the constant $C$ carried through, the written proof, and the LP formulation."
2. §3.4: add the bullet "(PL) is false in general. Trotter (1985, Thm 3): [the set above] has no tiling by squares touching the
   boundary, and it is a voxel set after scaling by 200. Trotter (Thm 6): a polycube homeomorphic to a ball in $\mathbb R^3$ has
   no tiling by cubes touching the boundary, and the same holds for every $n\ge3$. (PL) is true for simply connected and annular
   planar sets (Thms 1, 2) and, for boxes in place of cubes, in every dimension (Thms 4, 5)." Replace the bullet "Hand
   constructions … L-shapes and polyominoes [heuristic …]" with "Simply connected planar sets (square, triangle, disc,
   L-shapes, simply connected polyominoes): (PL) holds by Trotter's Thm 1 [KNOWN]."
3. Summary item 3, §6.4 and §10: after "exact partitions … in all 93 …" add "These sets are far smaller than Trotter's
   counterexamples to (PL), so they are evidence only for the fractional statement and only at these scales."
4. §10: state the missing lemma as the §3.2 statement (FPL$_{n}$) = (FPL$_{n,1}$), not as the exact fractional partition
   (see m2). Add one sentence on why the fractional version can survive Trotter's examples: fractional covers have no fault
   lines, and cubes may cross small holes at small cost. Add "test (FPL) on Trotter's set" as the obvious next computation;
   the true set needs about $1.6\cdot10^9$ voxels, so it requires a structured, not brute-force, LP.
5. §8: add "[known failure] exact tilings (PL): Trotter 1985".

### MINOR (each with its exact fix)

**m1. Remark 2.1(ii) and §4.2: the [proved] justification is only the untruncated identity $M^{(n)}(g\otimes1)=M^{(k)}g\otimes1$
(and $g\otimes1\notin L^p$).** Fix: append "Let $f_R=g\otimes1_{[0,R]^m}$, $m=n-k$, with $g$ bounded and compactly supported.
- Upper bound. On the slab, $M^{(n)}f_R\le M^{(k)}g\otimes1$. If $y$ is at $\ell^\infty$-distance $d\in(0,R]$ from $[0,R]^m$, the
  $y$-shell has measure $\lesssim R^{m-1}\,dd$ and the $x$-integral is $\lesssim\min(\|M^{(k)}g\|_p^p,d^{k(1-p)})$, which
  contributes $R^{m-1}o(R)$. For $d>R$, $\langle f_R\rangle_Q\le R^m\|g\|_1\ell^{-n}$ with $\ell\ge\max(d,|x|_\infty-\rho)$, which
  contributes $\lesssim R^{mp}\int_R^\infty d^{\,m-1+k-np}dd=O(R^{n-kp})=o(R^{n-k})$.
- Lower bound. If $y$ is at distance $\ge L$ from the complement of $[0,R]^m$, then $M^{(n)}f_R(x,y)\ge M^{(k)}_{\le L}g(x)$
  (cubes of side $\le L$). So $\liminf_R R_p(f_R)\ge\|M_{\le L}g\|_p^p/\|g\|_p^p\to R_p(g)$ as $L\to\infty$.
- General $g\in L^p$ by density, since $\|M((g-g')\otimes1_{[0,R]^m})\|_p\le C_{n,p}R^{m/p}\|g-g'\|_p$."

**m2. "FPL$_n$" names two different statements.** In Summary item 2 and §10, "FPL$_n$" is an *exact* fractional partition
($\sum\lambda_i1_{Q_i}=1$ a.e., cubes $\subset V$ meeting $\partial V$). In §3.2, (FPL$_n$) = (FPL$_{n,1}$) is an *approximate*
cover (cubes $\not\subset{\rm int}V$, mass $\le(1+\eta)|V|$ for every $\eta>0$). The first implies the second, and Thm 3.3
needs only the second. Fix: in Summary item 2 and §10, call the exact statement (FPL$^=_n$) and add "(FPL$^=_n$) ⟹
(FPL$_{n,1}$), which is all Thm 3.3 uses"; state the §10 lemma as (FPL$_{n,1}$). (This matters after S1, since the weaker
statement is the safer target.)

**m3. §3.4, "polyominoes" overclaims.** This is covered by S1 fix 2. Without that fix, write "a few small polyominoes".

**m4. The "exact certificates" were not verified exactly in `code_A`.** The MILP returns a floating-point solution;
`fpl_lp_nd.py` does not round it or re-check coverage, containment and boundary contact in integer arithmetic. Fix: add that
check, or say "MILP solutions (exactness verified on a sample)". I did this independently for 7 sets
(`code_hostile_A/verify_partitions.py`): the 101-piece disc ($48^2$), two $20^2$ squares with a hole, a $16^2$ square with
two holes, a 3D ball, an $8^3$ cube with a hole, and a $6^4$ cube minus its centre (620 pieces). All are exact partitions,
and my independent enumeration of admissible grid cubes agrees with `cubes()` on 60 of 60 sets.

**m5. §5.2: the "exact level sets … $R_p=\int_0^1pt^{p-1}2R_t\,dt$" step is unlabelled and its limit $R\to\infty$ is not
argued.** The formula is correct. Fix: label it "[proved; sketch]" and add:
- for fixed $t$, $\{Mf_R>t\}$ lies between $\{|x_1-\frac12|<R_t\}\times B'(0,R-D_t)$ and
  $\{|x_1-\frac12|<R_t\}\times B'(0,R+D_t)$;
- here $D_t=2\omega_{n-1}/(\omega_nt)$, because a ball of radius $r$ has slab density $\le\omega_{n-1}/(\omega_nr)$, so every
  ball of density $>t$ has radius $<D_t/2$ (and $\{Mf_R>t\}\subset\{Mf_\infty>t\}$ for the untruncated slab $f_\infty$);
- conclude by dominated convergence on $[t_0,1]$, together with the weak-(1,1) bound $|\{Mf_R>t\}|\le C_n\omega_{n-1}R^{n-1}/t$
  on $(0,t_0)$.

**m6. §5.3: the justification "the union of their rotations is a ball" is false as written.** The rotations of
$B(ae_1,r)$ form the annulus $\{\max(a-r,0)\le|x|\le a+r\}$. Fix: "Under rotations, $B(ae_1,r)$ sweeps the annulus
$\{\max(a-r,0)\le|x|\le a+r\}$. A ball of density $>t>0$ meets $B$, so $a-r<1$. Since $B\subset\{M1_B>t\}$, the union of
these annuli with $B$ is the open ball $B(0,R_t)$."

**m7. The asides after Lemma 7.2 give the wrong thresholds as $p\to1$.**
- With IJN, $(1+\varepsilon^*)^p\ge1+\frac1{(p-1)B(n)}$. The bound exceeds 1 iff
  $((1+\lambda)/2)^{np}(1+\frac1{(p-1)B(n)})>1$, i.e. for $\lambda>1-\frac{2+o(1)}{np(p-1)B(n)}$. Replace
  "$1-O(\frac1{np^2B(n)})$" with this; the stated form is wrong as $p\to1$.
- With Thm 3.3, the exact threshold $2(1-\frac1p)^{1/(np)}-1$ is correct, but it equals $1-\frac2{np}\log\frac p{p-1}+O(n^{-2})$.
  Replace "$\approx1-\frac2{np^2}$" with this; the old form is right only for large $p$ (at $p=2$ it gives $0.5/n$ instead of
  $0.693/n$).

**m8. Prop. 7.3: the second term of $\kappa_n$ is redundant, and the expansion can be made exact.** The case-2 expression at
$v=\lambda$ equals $\frac n2\lambda^{n-2}$, so $\kappa_n(\lambda)=\max_{\lambda\le v\le1+\lambda}\frac12v^{n-2}(n-(n-2)(v-\lambda)^2)$.
Optionally add $\kappa_n(\lambda)=1+(n-2)\lambda+c_2\lambda^2+O(\lambda^3)$ with $c_2=\frac{(n-2)(n^2-3n+1)}{2n}$ and maximiser
$v=1+\frac{n-1}n\lambda+O(\lambda^2)$. I checked this numerically for $n=3,5,10,20$ (`check_constants.out`).

**m9. Numerics labels.**
- The §6.1 headers $R_{1/2}$, $R_{1/10}$ (and "$1.4159$ at $n=320$" in §5.3) are evaluated at the nearest points of the
  $L=\log(1/t)$ grid in `ball_indicator.py`, namely $t=e^{-0.6835}=0.5048$ and $t=e^{-2.2785}=0.1024$. Relabel them, or
  evaluate at $t=\frac12,\frac1{10}$ exactly.
- Summary item 5: "Balls: every family grows" should read "Balls: every *tested* family (radial non-increasing, slabs, ball
  indicator) grows".
- §3.5: "(lower bounds)" should read "(numerical lower bounds up to the quadrature of the level-set area)".

**m10. §8, the [failed] bullet saying product, cube and cross-polytope indicators "all grow exponentially".** Cross-polytope
growth is only heuristic (§4.4). Fix: append "(cross-polytope: heuristic, §4.4)".

**m11. §10, last sentence ("an IJN-type cover … at most $B$ … gives $c_{\rm cube}\ge1+\frac1{(p-1)B}$") is unlabelled.** Fix:
cite the exact IJN statement that is being re-run with $B$ in place of $B(n)$, or label it [heuristic].

### INFO

**i1.** Lemma 3.1 needs less than (LSA$_C$). The bound $\int_{\{f>t\}}f\le Ct|\{Mf>t\}|$ already gives
$\|Mf\|_p^p\ge\frac pC\int_0^\infty t^{p-2}\int_{\{f>t\}}f=\frac p{(p-1)C}\|f\|_p^p$, with no use of $Mf\ge f$. So the covers in
Step 2 need only cover $\{f>t\}\cap U_k$. This is consistent with Remark 3.3(i) and could simplify a final write-up.

**i2.** (FPL$_{n,B(n)}$) holds unconditionally (Besicovitch covering with the largest centred cubes inside $V$), and the
classical reverse weak type with constant $2^n$ (Calderón–Zygmund) is of the same form. Both are useless for the dimension
question because the constant must be $<\frac p{p-1}$. The constructor's §3.4 says this in substance; cite it explicitly.

**i3.** Remark 3.3(ii), easy direction, checked. If every cube meeting $U^c$ has average $\le t$, then $\{Mf>t\}\subset U$ and
$f\le Mf\le t$ a.e. on $U\setminus\{Mf>t\}$. So $\int_Uf>t|U|$ forces $\int_{\{Mf>t\}}f>t|\{Mf>t\}|$.

**i4.** KLS (arXiv math/0308211) indeed uses $f=1-\chi_{[1/2,1]^2}$, $Q_0=[0,1]^2$, $A=7/8$. I recomputed the §6.5 ratios
independently (`kls_check.py`):
- local operator at $t=0.8$: $1.0255$ ($h=1/64$) and $1.027$ ($h=1/128$), against the constructor's $1.026$;
- global operator, coarser search: $\ge1.419/1.287/1.100$ at $t=0.8/0.875/0.95$, against $1.430/1.271/1.144$.

  These are consistent, given that both computations take the sup over sampled squares only.

## 3. Attack on (FPL) and (PL)

The LP is the constructor's: grid-aligned cubes inside $V$ that touch $\partial V$, with coverage $\ge1$ on every voxel. I used
`code_A`'s `tau()` read-only, cross-checked by my own enumeration. The MILP uses equalities and 0/1 variables. All runs were
single-threaded at `nice -n 10`.

| Run (file) | Sets | Worst LP excess | Exact partitions |
|---|---|---|---|
| Reruns of constructor cases (`rerun_fpl.*`): discs ($24^2$, $48^2$), triangle, plus, 3D ball and shell, 3 random 3D sets | 9 | $8.9\cdot10^{-16}$ | 5 of 5 MILP runs |
| Adversarial (`fpl_adversarial.*`): every single-hole position in $12^2$ (up to symmetry); $18^2$–$20^2$ with 1–4 holes and block holes; Swiss cheese; Sierpiński carpet; stripes, staircase, T, rooms, corridor, neck; 3D cubes with holes, jack, octahedron, cube minus a corner, sum-mod-3 patterns; 4D $4^4$–$6^4$ with holes, cross-polytope | 115 (76 2D, 25 3D, 14 4D) | $2.0\cdot10^{-14}$ | 115 of 115 |
| Deep sets (`fpl_deep.*`): $32^2$, $40^2$ with one hole; $36^2$ with 4 holes; $11^3$, $13^3$ with a centre or off-centre hole; $12^3$ with 3 holes; $7^4$, $8^4$ minus the centre; $7^4$ with 2 holes | 13 | $7.7\cdot10^{-12}$ | 12 of 13 ($13^3$ with centre hole: MILP time limit; LP value equal to the volume) |
| Scaled-down Trotter sets (`trotter_test.*`): $L^2$ square with two single-voxel holes $g$ apart, $(L,g)$ = (32,6), (32,12), (48,8), (48,16), (48,24), (64,16) | 6 | $1.0\cdot10^{-11}$ in absolute value | 6 of 6 |
| The same with $(L,g)=(64,32)$ (`trotter_test.py`; LP alone in `trotter_test_lp64.out`) | 1 | not finished (LP alone ran over 9 min, stopped at the time box) | — |
| Exact integer verification (`verify_partitions.*`) | 7 partitions | — | 7 of 7 exact |

Observations:
- The deep sets partition by "pinwheels". For example, the $20^2$ square with a centre hole uses four squares of side 8–9 placed
  around the hole, plus boundary strips. This is why depth alone does not break (PL).
- I also considered a Helly-type two-point obstruction and the KLS corner-overlap argument. The KLS argument works only for the
  *local* operator, where cubes are confined to $Q_0$. Globally, every deep point can use a cube that reaches the outer boundary.
- Trotter's two-hole mechanism is the only known obstruction to (PL), and it needs extreme scale ratios.

Status: **(PL) is false (Trotter), and the fractional (FPL) is open.** No counterexample to (FPL) is known to me, and none of the
attacks above produced positive LP excess.

## 4. Numerical claims re-checked (`check_constants.py`, `kls_check.py`)

- $\kappa_n(\lambda)$ table (§6.6): reproduced to all printed digits, e.g. $\kappa_3(0.1)=1.10163$, $\kappa_5(0.3)=2.23956$,
  $\kappa_{10}(0.1)=2.15117$.
- $(\kappa-1)/\lambda\to n-2$: checked for $n=3,5,10,20$.
- Monte Carlo for $n=3$, $\lambda=0.1$ and $0.3$: the largest sampled ratio $M_\lambda f/f$ is $1.061$ and $1.160$, against
  $\kappa_3=1.102$ and $1.314$. No violation.
- Cross-polytope (§4.4): $\operatorname{argmin}\phi=1.09158$, $\min\phi=-0.237049$, $\rho^*=1.3107$; a Monte Carlo value of
  $\phi$ at the argmin agrees ($-0.2367$).
- Slab constants: $C(1.5)=2.22778$, $C(2)=1.40647$, $C(4)=0.81864$ (§5.2).
- $\rho$ values (§6.3): exact indicator values $1.8/1.6667/1.4$; Gaussian $1.769/1.694/1.606$; Laplace $1.714/1.643/1.565$.
  The constructor has $1.768/1.693/1.604$ and $1.714/1.642/1.563$, an agreement within $0.15\%$.
- Reverse Hardy: equality $\frac p{p-1}$ for indicators.
- Labels: no numerical result is presented as proved, except the MILP "exact certificates" (m4) and the unlabelled §5.2 formula (m5).

## 5. Novelty

Searches in this audit:
- the IJN text (Lemma 5 is for parallelepipeds with arbitrary side lengths; dyadic cubes are only $2^n$-dense, so IJN does
  **not** give $c_{\rm cube}\ge\frac p{p-1}$, which confirms the constructor's §8 Bellman bullet);
- Lerner, arXiv 2601.19272 (2026);
- arXiv 2608.10892 (2026; sharp one-sided John–Nirenberg; remarks that exact rising-sun decompositions exist only for rectangles
  and that the cube case "requires additional ideas");
- Pan–Dong, arXiv 2210.00526 (lower bounds on metric measure spaces with the Besicovitch property; the constants depend on the
  Besicovitch constant);
- Zbarsky; Ivanisvili–Zbarsky;
- Pérez Lázaro, JMAA 486 (2020) 123928 = arXiv 1908.08425 (centred operator on $\mathbb R$, all $p$; matches §7.1);
- KLS 2005;
- web searches on boundary-touching tilings, which found Trotter 1985 and Spillner 2006;
- reverse Hardy (Bergh–Burenkov–Persson 1994; Renaud 1986).

Aldaz (dimension growth of weak-type constants) and Melas (sharp 1D weak-type constant) concern upper bounds. They were not
re-read and do not bear on the audited claims. The Bennett–Sharpley paper itself was not obtained.

| Item | Verdict |
|---|---|
| $c_{\rm cube}(n,p)\le\frac p{p-1}$ (no growth in $n$) | KNOWN IN SUBSTANCE. In-project: N024 gives $\inf R_p^{M_S}=\frac p{p-1}$, and $M_{\rm cube}\le M_S$. Not found as a statement in the published literature searched; the slab/tensorization argument is standard. |
| Prop. 2.1, monotonicity $c(n+1)\le c(n)$ | NEW AS FAR AS WE CAN TELL (statement); standard technique |
| Lemma 3.1 | KNOWN (Lerner 2010 §4; IJN §2) |
| Thm 3.3: partition ⟹ sharp level-set and norm bounds | KNOWN IN SUBSTANCE (Bennett–Sharpley problem, Trotter 1985 §4). The (FPL$_C$) relaxation, the voxel/LP formulation and the written proof are NEW AS FAR AS WE CAN TELL. |
| (PL), exact boundary-touching tilings by cubes | KNOWN: false for squares (Trotter Thm 3) and for cubes, $n\ge3$ (Thm 6); true for simply connected and annular planar sets (Thms 1–2) and for boxes (Thms 4–5) |
| (FPL), fractional | NEW AS FAR AS WE CAN TELL; OPEN |
| Prop. 4.1 | KNOWN ingredient (reverse Hardy); the application to $M_K$ is NEW AS FAR AS WE CAN TELL and elementary |
| Prop. 4.3 | KNOWN IN SUBSTANCE (exponential growth on products is folklore-level); the exact $\rho(1_{[0,1]})$ is NEW AS FAR AS WE CAN TELL, elementary |
| §4.4, cross-polytope | heuristic; NEW AS FAR AS WE CAN TELL |
| Props 5.1, 5.2; §5.3 formula | NEW AS FAR AS WE CAN TELL, elementary |
| Lemma 7.2 | KNOWN IN SUBSTANCE (standard enlargement argument) |
| Prop. 7.3 | NEW AS FAR AS WE CAN TELL (the fixed point $\min(1,\lvert x\rvert^{2-n})$ and Newton's theorem are KNOWN; the bound $\kappa_n$ is new) |
| §7.1 | KNOWN (citations verified) |
| Restricted inequality $\lvert\{M_{\rm cube}1_E>t\}\rvert\ge\lvert E\rvert/t$ (constant 1) | not found. Lerner 2026 proves local versions with Besicovitch constants and says the behaviour of $C_n(\lambda)$ as $\lambda\to1^-$ "has not been investigated, even in the cubic case"; arXiv 2608.10892 says the sharp cube case "requires additional ideas". The exact tiling route to it is blocked (Trotter). |

Answer to the specific question. "Is $c_{\rm cube}(n,p)\le\frac p{p-1}$ known?" Not as a published statement in anything I
found. It is KNOWN in-project (N024 via $M_S$), and it follows from the standard slab argument, so KNOWN IN SUBSTANCE. The
monotonicity in $n$ (Prop. 2.1) appears new but is elementary.

## 6. Files (`code_hostile_A/`)

| File | Purpose |
|---|---|
| `rerun_fpl.py` | reruns of constructor LP/MILP cases, imports `code_A` read-only; output `rerun_fpl.out`, `rerun_fpl.json` |
| `fpl_adversarial.py` | 115 adversarial voxel sets in 2D/3D/4D; output `fpl_adversarial.out`, `fpl_adversarial.json` |
| `fpl_deep.py` | 13 deep and large sets; output `fpl_deep.out`, `fpl_deep.json` |
| `trotter_test.py` | scaled-down Trotter two-hole sets; output `trotter_test.out`, `trotter_test.json` |
| `verify_partitions.py` | independent cube enumeration (60 sets) and exact integer verification of 7 MILP partitions; output `verify_partitions.out`, `verify_partitions.json` |
| `check_constants.py` | $\kappa_n$ table, expansion and Monte Carlo; cross-polytope; $C(p)$; $\rho$; reverse Hardy; output `check_constants.out`, `check_constants.json` |
| `kls_check.py`, `kls_check_refined.py` | independent KLS local and global ratios; output `kls_check.out`, `kls_check.json`, `kls_check_refined.out` |
