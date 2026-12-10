# Hostile audit A — triangle-dissection (W001-Q2 / N230), constructor A

Auditor: hostile auditor A, 2026-12-10.

**Version audited.** `constructor_A.md` (298 lines, 2026-12-06/07), `code_A/` (files dated 2026-12-06), and the
claims ledger in `NOTE.md` Section 6.

**Independence.** I did not read `blind_reconstruction_A.md` or `code_blind_A/`.

**Where things are.** My code and logs are in `code_hostile_A/`. CNFs and DRAT proofs were kept in `/tmp` only, and every
proof was deleted right after it was checked.

## 0. Verdict in brief

**Overall: VALID WITH FIXES.**

- **The constructor's results.** Every mathematical and computational claim is valid after minor, fully specified fixes.
  These are: restate two claims, relabel the solver-only results, add one assertion to the exact checker, and add missing
  test and log files.
- **The literature statements.** These are a separate matter: INVALID as written, a serious finding (F1).
  - **What is wrong.** `NOTE.md` Sections 3, 4(B) and P1, and `constructor_A.md` Sections 8 and 11, describe M. Reid's
    straight-heptiamond claim as "unverified and unpublished", with "no tiling … public".
  - **What is actually public.** Explicit straight-heptiamond tilings of equilateral triangles have been public since 2021.
    By November 2026 every triangle whose side is a multiple of 7 and at least 252 is reported tiled. So
    $7j^2\in S$ for every $j\ge36$, from public but unrefereed sources.
  - **What follows.** The replacement text is given in F1. It changes no proof, but it changes the status of infinitely many
    $n$ that `NOTE.md` treats as open (item 4(B)).

None of the constructor's results settles $n\in S$ for any open $n$; they are statements about precisely defined finite
search families.

**What I re-checked independently:**
- **Model correctness (Lemma 2.1).** Checked line by line against `sat_model.py` and `kgrid.py`.
- **DRAT re-certification.** I regenerated the CNFs with the constructor's code (md5 sums match `cert_log.txt`), produced
  DRAT proofs with CaDiCaL, and checked them with drat-trim in backward mode: F_unit(7,7), F_bary(7,7), F_bary(7,42),
  F_unit(11,11), F_bary(7,14), F_bary(7,21). All six verified; none was skipped.
- **A second, independent SAT encoding.** It shares no code with `code_A/`, uses no library cardinality encodings, and builds
  the isometries by a different method. It agrees on all six main instances.
- **Brute force.** Exhaustive enumeration agrees with both encodings on 28 small instances.
- **Polyiamond corner tests.** I rebuilt the heptiamond and 11-iamond corner tests in my own code. They leave the same two
  survivors in each case. The direct triangle tilings for the survivors (side $\le42$ for $k=7$, side $\le33$ for
  $k=11$) also reproduce.
- **Re-runs.** The calibrations, the exact checker (with negative tests), Lemma 9.1, and ten Section 5 instances.

## 1. Model correctness (Lemma 2.1)

**Definitions.** Units are the $6s^2$ barycentric tiles of $\Delta_s$ (for $F_{\rm bary}$) or its $s^2$ unit cells (for
$F_{\rm unit}$). A member of $F(s,n)$ is a partition of the units into $n$ sets $P_i=\varphi_i(S)$ with $\varphi_i\in G$
($G$ = the p6m group of the triangular grid). Pieces may be disconnected; no connectivity is imposed anywhere, as the
problem requires.

**The set $G'$ is complete.**
- $G$ acts simply transitively on tiles. It is transitive because the 12 tiles around a lattice point form one orbit of
  the point group $D_6$, and lattice translations are transitive on lattice points. The tile stabiliser is trivial
  because a 30-60-90 triangle has no non-trivial isometry.
- Every $g\in G$ preserves the vertex types (lattice point $V$, edge midpoint $M$, cell centre $C$). So
  $g(V,M,C)=(V',M',C')$ in order.
- If $g\in G$ maps a non-empty union of units of $\Delta$ into $\Delta$, it maps some tile $t\subseteq\Delta$ onto a tile
  $t'\subseteq\Delta$. Hence $g=f_{t'}f_t^{-1}\in G'=\{f_jf_i^{-1}\}$.
- For $F_{\rm unit}$ the same $G'$ is the right set. A $g$ that maps a cell of $\Delta$ onto a cell of $\Delta$ maps a tile
  of $\Delta$ onto a tile of $\Delta$. Conversely, if $g$ maps a tile $t$ of $\Delta$ onto a tile of $\Delta$, it maps the
  cell containing $t$ onto the cell containing $g(t)$, which is a cell of $\Delta$.

**Independent check of $G'$** (`code_hostile_A/test_encodings.py`).
- I computed $G'$ without any $D_6$ table: for every ordered pair of tiles (or of cells, times the 6 vertex permutations), I
  solved for the affine map sending one vertex frame to the other and kept it if its Gram matrix is that of an isometry.
- The resulting sets equal `code_A`'s $G'$ exactly: $|G'|=582$ (bary, $s=5$), 1230 (bary, $s=7$), 1230 (unit, $s=7$),
  3246 (unit, $s=11$).

**The clauses.**
- **Variables.** $x_a$ (unit $a\in S$), $u_g$ ($g$ is one of the $\varphi_i$), and auxiliaries $z_{g,a}\leftrightarrow u_g\wedge x_a$.
- **Containment.** $u_g\wedge x_a\to g(a)\in\Delta$.
- **Exact cover.** Exactly one $z_{g,a}$ with $g(a)=b$, for each unit $b$.
- **Cardinalities.** $\sum x=N/n$ and $\sum u=n$.
- **Symmetry breaking.** $u_{\rm id}=1$ and $x_{a_0}=1$ ($a_0$ = the corner unit).

**Soundness.** The exact cover makes the sets $g(S)$ ($u_g=1$) pairwise disjoint (since $S\neq\emptyset$) and makes them
cover $\Delta$. There are $n$ of them, each congruent to $S$ via $g\in G$. The constraint $\sum x=N/n$ is then implied,
which is redundant but harmless.

**Completeness, including the symmetry breaking.** Take a member $P_i=\varphi_i(P_1)$ and let $P_j\ni a_0$. Put $S=P_j$
and $\psi_i=\varphi_i\varphi_j^{-1}$. Then:
- $\psi_i(S)=P_i$, $\psi_j={\rm id}$, and $\psi_i\in G'$;
- the $\psi_i$ are distinct, since $\psi_i=\psi_k$ would force $P_i=P_k$;
- so $x=\mathbf 1_S$, $u=\mathbf 1_{\{\psi_i\}}$ satisfies every clause.

**The code matches the text.** I read `sat_model.py` and `kgrid.py` line by line.
- `kgrid.py`: `tile_frame` and `tile_key` are correct (the key is $3\times$ the centroid, which is injective on tiles).
- `sat_model.py`: `Model` builds $G'$ from all ordered tile pairs with de-duplication. It builds the image table with
  exact integer arithmetic. It encodes the at-most-one constraints and the two cardinality equalities with pysat's
  sequential counter, a standard and correct encoding. It adds the two symmetry-breaking units. `dimacs` writes the CNF.

**Verdict: Lemma 2.1 VALID.**

## 2. Certification

### 2.1 DRAT re-certification (`code_hostile_A/recertify.sh`, log `recert_log.txt`)

**Procedure.**
- **CNF.** Regenerated with the constructor's unmodified `sat_model.py dimacs`, and its md5 compared with `code_A/cert_log.txt`.
- **Proof.** Standalone CaDiCaL 3.1.0, built from source, writing a DRAT proof.
- **Check.** drat-trim (built from source) in backward mode, with a 25-minute limit per command.

| instance | CNF header | md5 vs `cert_log.txt` | CaDiCaL | proof | drat-trim (backward) |
|---|---|---|---|---|---|
| $F_{\rm unit}(7,7)$ | 47703 vars, 167428 clauses | match (19d39bf2…) | UNSAT, 2 s | 7 056 176 B | **s VERIFIED** (3 s) |
| $F_{\rm bary}(7,7)$ | 212098 / 868618 | match (9e4bb751…) | UNSAT, 216 s | 174 407 426 B | **s VERIFIED** (327 s) |
| $F_{\rm bary}(7,42)$ | 277618 / 999658 | match (9d662f08…) | UNSAT, 300 s | 139 377 331 B | **s VERIFIED** (520 s) |
| $F_{\rm unit}(11,11)$ | 252407 / 978452 | match (350d4f01…) | UNSAT, 340 s | 375 500 528 B | **s VERIFIED** (768 s) |
| $F_{\rm bary}(7,14)$ | 219322 / 883066 | match (0a341a9a…) | UNSAT, 528 s | 383 652 527 B | **s VERIFIED** (966 s) |
| $F_{\rm bary}(7,21)$ | 232426 / 909274 | match (29ddb818…) | UNSAT, 441 s | 342 338 797 B | **s VERIFIED** (884 s) |

The proof sizes equal those in `cert_log.txt` to the byte, which indicates that CaDiCaL reproduced the constructor's runs
deterministically. A DRAT check certifies the CNF only. The link from the CNF to the mathematical statement is Lemma 2.1 (Section 1) together with the
independent encoding and the brute force below.

The constructor's own DRAT attempt for $F_{\rm bary}(14,7)$ in mode `c3_1` is honestly reported as not verified.

### 2.2 Independent encoding (`code_hostile_A/my_model.py`, log `mine_log.txt`)

**How it differs from `code_A`.**
- **Coordinates.** $(u,v)$ with Euclidean point $(u/12,\,v\sqrt3/12)$.
- **Units.** Cells found by scanning a window. The isometries are the affine maps between vertex frames, computed exactly
  in integers (no $D_6$ tables).
- **Encodings.** A hand-written totalizer for the cardinalities and a recursive product encoding for at-most-one. No
  library encodings are used.
- **Tests.** The encodings are tested exhaustively: product at-most-one for $m\le12$, and totalizer "exactly $k$" for
  $m\le7$ and all $k$ (`test_encodings.py`: ALL OK).
- **Solver.** CaDiCaL, without proofs. The independence is in the encoding, not in the solver.

| instance | vars / clauses | result |
|---|---|---|
| $F_{\rm unit}(7,7)$ | 23333 / 157066 | UNSAT (1 s) |
| $F_{\rm bary}(7,7)$ | 110007 / 801431 | UNSAT (102 s) |
| $F_{\rm bary}(7,14)$ | 110837 / 810522 | UNSAT (398 s) |
| $F_{\rm bary}(7,21)$ | 111389 / 828112 | UNSAT (324 s) |
| $F_{\rm bary}(7,42)$ | 112311 / 886745 | UNSAT (195 s) |
| $F_{\rm unit}(11,11)$ | 117054 / 892201 | UNSAT (364 s) |

### 2.3 Brute force (`code_hostile_A/crossval_small.py`, log `crossval_small_log.txt`)

**Method.** Enumerate every candidate piece $S\ni a_0$ of size $N/n$ (all subsets; no connectivity assumed), then solve
the exact cover of $\Delta_s$ by the images $g(S)$, $g\in G'$. The result is compared with `code_A`'s `Model` and with my
encoding.

**Instances.** 28 instances: $F_{\rm unit}(s,n)$ for $s=2,\dots,6$ and $F_{\rm bary}(s,n)$ for $s=1,2,3$, with $n$
chosen so that brute force is feasible. Four are UNSAT: $F_{\rm unit}(2,2)$, $F_{\rm unit}(4,2)$, $F_{\rm unit}(5,5)$
and $F_{\rm unit}(6,18)$.

**Result.** All three methods agree on all 28.

### 2.4 The constructor's `indep_model.py`

**It is correct.** It uses different coordinates, finds isometries by matching $(V,M,C)$ triples, and solves with Glucose 4.

**But it is only partly independent.** It uses pysat's ladder and totalizer encodings, the same library as the main model
(F7).

**Logs.**
- `log_indep_s7_n7.txt`: UNSAT, 1230 isometries.
- `log_indep_calib.txt`: has no instance labels. My labelled re-run (`rerun_indep_calib_log.txt`) gives SAT for
  $F_{\rm bary}(5,n)$, $n=5,10,15,30$, and UNSAT for $F_{\rm unit}(5,5)$, as claimed.

## 3. Exact checker (`code_A/check_exact.py`)

**What it does.** Arithmetic is exact in $\mathbb Q(\sqrt3)$ (class `Q3`). It checks:
1. the number of pieces equals $n$;
2. each piece has area $|\Delta|/n$, exactly;
3. the triangles are pairwise interior-disjoint and contained in $\Delta$, and their total area is $|\Delta|$, so their union
   is $\Delta$;
4. each $\varphi_i$ is an isometry with $\varphi_i(P_1)=P_i$.

**Runs** (`code_hostile_A/test_check_exact.py`, log `test_check_exact_log.txt`).
- **Records accepted.** All five calibration records ($s=5$, $n=5,10,15,30$, and the `c3_0` record with $n=15$). The
  straight-pentiamond tiling of the side-30 triangle ($n=180$, converted with `poly_record.py`) is also accepted, and I
  confirmed separately that it lists 180 isometries (`extras_log.txt`).
- **Negative tests, rejected as they should be:** a tile swapped between two pieces; a duplicated tile (overlap plus hole);
  a wrong isometry; a vertex outside $\Delta$; a declared $n$ different from the number of pieces.
- **Bug: an invalid record is accepted.** Line 187 loops over `rec["isometries"]` without checking that there are $n$ of
  them. I swapped a tile between pieces $n-1$ and $n$, which makes them non-congruent to $P_1$, and deleted their two
  isometries. The checker accepts the result (demonstrated for $n=5$ and $n=30$).
- **Why the verdicts survive.** Every calibration record has exactly $n$ isometries, so its verdict stands. Fix in F4.

**Missing tests.** The negative tests claimed in Section 3 ("swapped tile, duplicated tile, wrong isometry") are not in
`code_A/` (F5).

**Calibration structure.** I checked the structure claimed for the 5-piece dissection. Each piece is 4 whole cells plus 2
"propellers" (3 alternate tiles of one cell), as Patrakeev's construction has. The isometries have rotation parts 0°,
240°, 240° and 120°, plus one reflection, and all preserve cell orientation.

**Verdict: VALID WITH FIXES (F4, F5).**

## 4. Sections 5, 6, 8, 9

**Section 5 (tilted families).**
- **The model is correct.**
  - The arrangement (kisrhombille lines plus all lines in the $D_6$-orbit of the tilted directions, with offsets in
    $\frac1d\mathbb Z$) is $G$-invariant, so $G$ permutes faces.
  - The sides of $T_v$ lie on arrangement lines, so $T_v$ is a union of faces.
  - Restricting the isometries to $G$ is the stated family.
  - The orbit-count condition (a necessary condition) is proved correctly.
- **Re-run** with `code_A/run_tilted.py`, ten instances, all UNSAT, with the face, $|G'|$ and orbit counts of the text
  (`rerun_tilted_log.txt`): $T(2,1)$ with $n=7,14,21,42$; $T(2,1)$ with $n=7$, $d=2,3$; $T(3,1)$ with $n=13,26$; $T(3,2)$
  with $n=19$; $T(4,1)$ with $n=21$.
- **Not certified.** These are solver results only, with no proofs.
- **No code or logs** for the "not purely local" remark (line 103) or for the validation runs (F6).

**Section 6 (symmetric modes; `sym_model.py`).**
- **The modes are correct.**
  - `c3_1` encodes $r$-invariant dissections with exactly one $r$-invariant piece; the restriction is stated in the text.
  - `c3_0` encodes $r$-invariant dissections in which all pieces lie in orbits of size 3.
  - $r$ is the $120^\circ$ rotation about the centre and $\sigma$ the mirror through the corner $0$. One rotation and one
    mirror suffice, up to conjugation.
- **`m_1` is narrower than claimed.** It encodes only $\sigma$-invariant dissections with exactly one $\sigma$-invariant piece.
  For odd $n$ a $\sigma$-invariant dissection can have 1, 3, 5, … invariant pieces, so "no mirror-symmetric dissection"
  (`NOTE.md` C2', C5; `constructor_A.md` Section 11, items 2 and 3) is an overclaim (F2).
- **Not certified.** All Section 6 UNSAT results are solver-only (F3).

**Lemma 8.1 (no colouring obstruction for straight $(2m+1)$-iamonds): VALID.**
- I checked each periodicity relation:
  - $f(a,b)=g(a+m,b)$ and $g(a,b)=f(a+m+1,b)$ (horizontal strips);
  - $f(a,b)=g(a,b+m)$ and $g(a,b)=f(a,b+m+1)$ (strips along $e_2$);
  - $f(a,b)=g(a-m-1,b+m)$ (strips along $e_2-e_1$; position $2m+1$ in that strip is $D_{a-1-m,b+m}$).
- Hence $g(a,b)=f(a-m,b)=f(a,b-m)=f(a+m+1,b-m)$.
- The two gcd steps hold: period $m+1$ and period $2m+1$ in $a$ give no dependence on $a$; then period $m$ and period
  $2m+1$ in $b$ make $f$ constant.
- The sentence "Consequently the UNSAT results above are boundary effects" is a heuristic, not a consequence (F8).

**Lemma 8.2 (corner test): VALID WITH FIXES (F8).** The proof is correct for tilings by copies that are images of $P$
under $G$. Those are exactly what the SAT placements and `wedge_test.py` use, but the statement does not say "grid-aligned".
- **Why the proof works.** A tile containing a cell of index $\le r-1$ has $k$ edge-connected cells, all of index $\le r+k-2$.
  So it lies in $\Delta_{r+k-1}\subseteq\Delta_L$.
- **Re-check in my own code** (`code_hostile_A/my_corner_test.py`). It has its own free-polyiamond enumeration (counts
  1, 1, 1, 3, 4, 12, 24, 66 and 1186), its own placements and at-most-one encoding, and MiniSat 2.2.
  - $W(P,7)$ leaves 2 of the 24 heptiamonds: the straight and the zigzag one.
  - $W(P,12)$ leaves 2 of the 1186 11-iamonds. They coincide, as free polyiamonds, with the constructor's survivors #1106
    (straight) and #1185 (zigzag) (`extras_log.txt`).

**Corollary 8.3 and the 11-iamond claims: VALID WITH FIXES (F3, F8).**
- The deductions are correct: corner test for $L\ge r+k-1$, plus $F_{\rm unit}(7,7)=\emptyset$ or
  $F_{\rm unit}(11,11)=\emptyset$ for the one remaining side, plus direct tilings for the survivors.
- **Direct tilings re-run in my own code** (`my_triangle_tiling.py`, log `my_triangle_tiling_log.txt`). This uses my
  placements and encoding with CaDiCaL 1.9.5 as a library.
  - Controls: the straight triamond tiles $\Delta_6$ (SAT); the straight pentiamond does not tile $\Delta_{10}$,
    $\Delta_{15}$, $\Delta_{20}$, $\Delta_{25}$ (UNSAT, as known).
  - All UNSAT: the straight heptiamond for sides 14, 21, 28, 35, 42 (side 42 in 97 s); the zigzag heptiamond for sides
    14–42; the straight and the zigzag 11-iamond for sides 22 and 33.
  - I did not re-run the zigzag heptiamond for sides 49–84.
  - Side 49 for the straight heptiamond (Sirgedas's reported bound) was unresolved after 15 minutes and was skipped.
- **Still not certified.** Apart from the two DRAT-certified side-7 and side-11 instances, every step is a solver result
  without a proof, in my runs as well as the constructor's.

**Lemma 9.1 (character identities): VALID.**
- **Proof checked.** $\varepsilon_\chi(gt)=\chi(g)\varepsilon_\chi(t)$. The tiles of a cell alternate in handedness. For the
  2-dimensional irreducible representations, each cell contributes $\rho$ summed over a coset of the cell stabiliser $D_3$,
  and that sum vanishes.
- **Numerical check** (`check_lemma91.py`): the three identities hold exactly on the four calibration dissections. For
  $n=5$: $E_{\chi_c}(\Delta)=30=5\cdot6$, with $p_c-q_c=5$.
- **One minor point.** In the side-7 consequence the signs of the pairs are tied together (F9).

## 5. Literature and novelty

**Searched.** `NOTE.md` Section 3 sources; MathOverflow 267095 and its comments; Math.SE 1838617 and 2215781; G.
Sicherman, "Tiling a Triangle with a Polyiamond" (sicherman.net/mtriangle, revised 2026-11-29); G. Damásdi's 2025 blog
post; citations of Patrakeev (Monthly 2017; none found); Snover–Waiveris–Williams, Beeson, Laczkovich, and Guzenko as
cited in `NOTE.md`.

**New facts that contradict `NOTE.md` and `constructor_A.md`:**
- **Sirgedas, 2021.** In an answer to Math.SE 2215781, T. Sirgedas posted a straight-heptiamond tiling of a trapezium with
  21 rows and bases 203 and 224. He explained that it can be padded with $21\times1$ parallelograms and stacked to tile a
  1-1-1-2 trapezoid, three of which tile an equilateral triangle. In a second answer he reports (SAT solver, no
  certificate) that no triangle of side $\le49$ is tiled by straight heptiamonds.
- **Sicherman's page.** It shows shorter trapezia (C. and J. Schwenke, 2024 and 2026). It reports that in November 2026
  C. Cain tiled triamonds at scales 98 and 84 and showed that every triangle whose side is a multiple of 7 and at least
  252 can be tiled. The page also states, without proof, that the straight heptiamond is the only heptiamond that tiles a
  triangle.
- **Consequence.** Hence $7j^2\in S$ for every $j\ge36$, from public, unrefereed sources with explicit figures. The values
  $7j^2$ with $j\le35$ (for example 7, 28, 63) remain open.
- **Earlier comments.** The MathOverflow 267095 comments (2019) already report no straight-heptiamond tiling of side
  $\le35$ and no straight 11-iamond tiling of sides 33 and 44. The question in Math.SE 2215781 states that the tile
  homotopy group of the straight pentiamond, computed by Reid's method, is $\mathbb Z/5$, which subsumes all colouring
  arguments for $K=5$.

**Novelty labels:**

| result | label |
|---|---|
| Lemma 2.1 (model) | standard reduction; nothing to claim |
| Prop. 4.1 / C1, C2 (side 7, both grid families) | NEW AS FAR AS WE CAN TELL (Damásdi reports unsuccessful SAT runs without details) |
| C5: $F_{\rm unit}(11,11)=\emptyset$; side-11 mirror result | NEW AS FAR AS WE CAN TELL |
| C2', C6 (symmetric side-13/14 modes; tilted families) | NEW AS FAR AS WE CAN TELL (solver only) |
| C3, C4 (calibrations 5, 10, 15, 30; pentiamond side 30 and side 25) | KNOWN (Patrakeev; Guzenko; MathOverflow 267095; Math.SE 2215781) |
| Lemma 8.1 / P2 | KNOWN IN SUBSTANCE for $K=5$ (tile homotopy group $\mathbb Z/5$); the general odd-$K$ proof is elementary and new as far as we can tell |
| Lemma 8.2 (corner test) | KNOWN IN SUBSTANCE (standard corner-filling argument) |
| Cor. 8.3, straight heptiamond, side $\le42$ | KNOWN IN SUBSTANCE (side $\le49$ by Sirgedas's solver run; side $\le35$ in MathOverflow 267095 comments) |
| Cor. 8.3 / P1, the other 23 heptiamonds | KNOWN IN SUBSTANCE as an unproved public statement (Sicherman). The corner-test computer proof for 22 of them, and the zigzag heptiamond up to side 84, are NEW AS FAR AS WE CAN TELL |
| 11-iamonds: 1184 of 1186 tile no triangle; zigzag 11-iamond side $\le33$ | NEW AS FAR AS WE CAN TELL |
| 11-iamonds: straight 11-iamond, side 33 | KNOWN IN SUBSTANCE (MathOverflow 267095 comments) |
| Lemma 9.1 / L1 | KNOWN IN SUBSTANCE (classical up/down cell count); the barycentric character versions are routine and new as far as we can tell |

None of these settles any open $n$.

## 6. Per-claim verdicts

| claim | verdict |
|---|---|
| Lemma 2.1 (both families, $G'$, clauses, symmetry breaking) | VALID |
| Prop. 4.1, C1, C2 (side 7) | VALID (all five DRAT re-certified; my encoding agrees) |
| C5, first half: $F_{\rm unit}(11,11)=\emptyset$ | VALID (DRAT re-certified; my encoding agrees) |
| C3 / Section 3 exact checker | VALID WITH FIXES (F4, F5) |
| C4 calibrations | VALID |
| Section 6 `c3_1` / `c3_0` results (C2' first half, C6) | VALID WITH FIXES (F3) |
| Section 6 `m_1` results (C2', C5 second half; Section 11 items 2 and 3) | VALID WITH FIXES (F2, F3) |
| Section 5 tilted families (C2' second half; Section 11 item 4) | VALID WITH FIXES (F3, F6) |
| Lemma 8.1 / P2 | VALID (F8 is wording only) |
| Lemma 8.2 | VALID WITH FIXES (F8) |
| Cor. 8.3, P1, the 11-iamond claims (Section 11 item 5) | VALID WITH FIXES (F1, F3, F8) |
| Lemma 9.1 / L1 | VALID (F9 is wording only) |
| `indep_model.py` cross-check (Section 7(ii)) | VALID WITH FIXES (F7) |
| Literature statements on Reid's heptiamond claim | INVALID as written (F1) |

## 7. Findings with exact fixes

**F1 (serious; literature only; no proof affected).**

*Problem.* The following statements are outdated. Reid's own claim is unpublished, but the existence of straight-heptiamond
tilings of equilateral triangles has been publicly checkable since 2021 (unrefereed), and by November 2026 such tilings
are reported for every side $7j\ge252$:
- `NOTE.md` lines 51–54: "… heptiamond tiles some equilateral triangle (smallest unknown) … **Unverified and unpublished.**"
- `NOTE.md` line 74, item (B).
- `NOTE.md` P1 (line 118): "Reid's unpublished claim".
- `constructor_A.md` lines 166–168: "Reid's unpublished claim … no tiling seems to be public".
- `constructor_A.md` line 297: "Reid's heptiamond tiling … was not found: it needs side $\ge49$ if it exists".

*Fix 1.* Replace `NOTE.md` lines 52–54, from "the straight **heptiamond**" to "**Unverified and unpublished.**", with:

> the straight heptiamond tiles some equilateral triangle. Explicit tilings are now public (unrefereed): T. Sirgedas
> (Math.SE 2215781, 2021) tiled a 21-row trapezium (bases 203, 224) that pads and stacks to a 1-1-1-2 trapezoid, three
> of which form a triangle. G. Sicherman's page "Tiling a Triangle with a Polyiamond" (revised 2026-11-29) reports that
> C. Cain (Nov. 2026) tiled every triangle whose side is a multiple of 7 and $\ge252$. Hence $7j^2\in S$ for all
> $j\ge36$. Sirgedas also reports, by SAT solver, no straight-heptiamond tiling of side $\le49$. The same page confirms
> the pentiamond statement (every side $\ge30$ divisible by 5).

*Fix 2.* In the `NOTE.md` Status line, after "plus Laczkovich multiples", add:

> , plus $7j^2$ for $j\ge36$ (public unrefereed straight-heptiamond tilings)

*Fix 3.* Replace item (B) with:

> (B) Squarefree part 7: $7j^2$ with $2\le j\le35$ (e.g. 28, 63) is open; $7j^2$ for $j\ge36$ is in $S$ by public
> (unrefereed) straight-heptiamond tilings (Section 3).

*Fix 4.* In P1 and `constructor_A.md` Section 8, replace "Reid's unpublished claim" by:

> (which tiles all triangles of side $7j\ge252$, see NOTE.md Section 3)

and delete "no tiling seems to be public".

*Fix 5.* Replace the last sentence of Section 11 with:

> Straight-heptiamond tilings exist for every side $7j\ge252$ (NOTE.md Section 3); no grid-aligned one has side
> $\le42$ (Section 8; side $\le49$ by Sirgedas's solver run), and the $120^\circ$-symmetric searches at sides 63, 84
> and 105 were inconclusive.

**F2 (moderate; overclaim).**

*Problem.* `m_1` covers only mirror-symmetric dissections with exactly one mirror-invariant piece.

*Fix.* Wherever the result is stated, replace "mirror-symmetric" by:

> mirror-symmetric with exactly one mirror-invariant piece

This applies to `NOTE.md` C2' and C5 and to `constructor_A.md` Section 11, items 2 and 3. Also add after the Section 6
note:

> Likewise `m_1` covers $\sigma$-invariant dissections with exactly one $\sigma$-invariant piece; those with 3, 5, …
> invariant pieces are not covered.

Alternatively, extend the encoding to allow any odd number of invariant pieces and re-run.

**F3 (moderate; labels).**

*Problem.* Solver-only UNSAT results carry "[proved, computer]": `NOTE.md` P1, C5 (second half) and C6;
`constructor_A.md` Section 6, the Section 8 heptiamond and 11-iamond results, Cor. 8.3, and Section 11 items 2–5.

*Fix.* Relabel every UNSAT claim without a checked proof as "[computer, solver only, uncertified]". Keep
"[proved, computer, DRAT-certified]" only for Prop. 4.1 and $F_{\rm unit}(11,11)=\emptyset$. Keep "[proved, computer]"
for SAT results that passed the exact checker.

**F4 (minor; checker bug).**

*Problem.* `code_A/check_exact.py` does not check that there are $n$ isometries.

*Fix.* Insert after line 186:

```python
assert len(rec["isometries"]) == n, "wrong number of isometries"
```

Then re-run the calibration records. All have $n$ isometries, so all still pass.

**F5 (minor; missing tests).**

*Problem.* `constructor_A.md` line 43 claims negative tests that are not in `code_A/`.

*Fix.* Add them, with their log. `code_hostile_A/test_check_exact.py` can be reused; it also covers the case of omitted
isometries.

**F6 (minor; missing logs).**

*Problem.* `code_A/` lacks the logs or driver commands for the Section 5 results and validations, and the script for the
"not purely local" remark (line 103).

*Fix.* Add them, or delete the remark. `code_hostile_A/rerun_tilted_log.txt` reproduces ten Section 5 instances.

**F7 (minor; partial independence).**

*Problem.* Section 7(ii) presents `indep_model.py` as independent, but it shares pysat's cardinality encodings and solver
interface with the main model. Also, `log_indep_calib.txt` lacks instance labels.

*Fix.* Add after "different solver":

> it shares pysat's cardinality encodings with the main model

Then regenerate the calibration log with the instance printed on each line.

**F8 (minor; scope and wording).**

*Problem.* The corner test and the polyiamond statements concern grid-aligned tilings, but their statements do not say so.
Alignment is not automatic: offsets along fault lines are locally consistent in a three-cluster "pinwheel".

*Fix.*
- In Lemma 8.2, Cor. 8.3, P1 and Section 11 item 5, write "copies of $P$ that are images of $P$ under $G$ (grid-aligned)".
- Replace line 206, "Consequently the UNSAT results above are boundary effects.", with:

> Consequently no weighting (colouring) argument explains the UNSAT results above.

**F9 (minor; signs).**

*Problem.* `constructor_A.md` line 256 lists the side-7 options without saying the signs are tied.

*Fix.* Replace with:

> $(p_c-q_c,\,n_U-n_D)\in\{(1,42),(3,14),(7,6),(-1,-42),(-3,-14),(-7,-6)\}$

The product is $+42$, so the signs agree.

## 8. Reproduction

All in `code_hostile_A/`:
- **`recertify.sh LIMIT s n mode …`**: regenerates the CNF, compares md5, runs CaDiCaL with DRAT and drat-trim backward;
  writes `recert_log.txt`. F_bary(7,21) ran on the second core with a copy that differs only in its `/tmp` work directory.
- **`my_model.py s n mode out.cnf`** and **`run_mine.sh`**: the independent encoding; log `mine_log.txt`.
- **`test_encodings.py`**: encoding unit tests and $G'$ set equality.
- **`crossval_small.py`**: brute force against both encodings.
- **`test_check_exact.py`**: checker acceptance and negative tests.
- **`check_lemma91.py`**: Lemma 9.1 identities and the calibration structure.
- **`my_corner_test.py K r`**: the corner test in my own code.
- **`my_triangle_tiling.py SOLVER shape:L …`**: direct triangle tilings by one polyiamond.

Logs of the re-runs of the constructor's code: `rerun_tilted_log.txt`, `rerun_indep_calib_log.txt`, `extras_log.txt`.

**Compute.** Solver work ran on at most 2 cores at `nice -n 10`. Some short re-runs ran at `nice -n 19` alongside them:
the ten tilted instances (about 11 minutes) and the indep calibration (25 s).
