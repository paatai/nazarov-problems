# Paper audit 1: `paper/uncentered-maximal-dimension/` (N029), version 2

Paper Auditor 1, working independently. Date: 2026-12-10.

**Audited files (md5 checked before starting; both match the values given in the task and in `STATUS.md`):**

| file | md5 | notes |
|---|---|---|
| `main.tex` | `d14b82cdc8ad0a9afdf3181d1fb3ec11` | 686 lines; identical to the copy in commit `52f3a58d` |
| `main.pdf` (working tree, not committed) | `c5363898da4a3176d3250f59ec051263` | 20 pages (PDF metadata) |

Source commit: `52f3a58d`. Version 1 for comparison: commit `9247108e` (final version 1, 12 pages).

**Read:** `STATUS.md` (version 2 section and the version 1 record); `main.tex` (all 686 lines, and a word-level
comparison with version 1); `AUDIT_paper_1.md` and `AUDIT_paper_2.md` (version 1 audits); in
`targets/uncentered-maximal-dimension/`: `AUDIT.md` (all, in particular "Second pass" and "Coordinator's verdict, second
pass"), `constructor_B.md`, `audit_hostile_B.md` (fixes m1–m10 and the count tables), `blind_statements_B.md` (R1–R6),
`blind_reconstruction_B.md`, `NOTE.md`; the certificate files in `code/`, and the paper's checkers in `code/` (read only
to interpret their output, after my own verifier was written).

**Scratch folder:** `code_audit1_v2/` (my own exact verifier, count and constant checks, the Table 2 spot-check, the fix
checker, and all outputs; file list at the end). Builds and reruns were done in fresh directories under `/tmp`; no build
product was written into the repository.

I made no version-control writes of any kind (no add, commit, push, checkout, stash or reset), did not edit `main.tex`,
`main.pdf` or `STATUS.md`, and did not read the other auditor's report or scratch folder.

## Verdict: PASS WITH FIXES

Every theorem of version 2 is correct as stated, and both certificates are valid. Every lemma and remark is correct too,
apart from one sentence in the statement of Lemma 5.6(b) (F8); the conclusion that the paper uses from it is right. I
found no mathematical error that changes a theorem.

* **Certificates.** My own exact verifier, written from the statements of the paper alone, confirms both certificates.
  The inside certificate has excess 1509153/2^19 = 2.878480911…, which matches the paper's 2.878 and 2.878480… and the
  record's 2.8785…. The
  crossing certificate has excess 249785/2^20 = 0.238213539…, a relative excess of 1.4541176·10⁻⁵. Every count quoted
  in §5.5 is reproduced by my own enumeration. The paper's three checkers, rerun from copies in `/tmp`, give output
  identical to the stored version-2 reruns.
* **Mathematics.** I re-derived all new and changed material: Theorem C(a)–(e) with every constant, §5.2, Lemmas 5.2–5.6,
  Remark 5.5, Lemma 6.1, Theorem D(a)–(d), Remarks 4.1 and 4.2, and the new sentence of Remark 9.1. Cross-references
  are correct after the renumbering.

The eight required fixes concern claims, descriptions, labels and one sentence of a lemma statement, not theorems:

* F1 (line 150): the lower bound 1 + 1.454·10⁻⁵ is claimed for both inequalities of Theorem D(b). For the indicator
  inequality, Theorem C(e) only gives 1/(1 − 9·10⁻⁶).
* F2 (line 381, Remark 5.5): "only if" must be "if and only if"; as written, the sentence does not give the conclusion
  that is drawn from it.
* F3 (lines 415–416, §5.5): "64484 at θ = 0" misdescribes what the hostile checker counts (130012 families are
  admissible at θ = 0). "The largest value of Φ" holds only over squares of side at least 1; over all admissible
  squares the supremum is 0.
* F4 (line 621, open problem 2): "only the bounds of [IJN] and Theorem D(c) are known, and both decay exponentially in
  n" omits [Zb], [PD] and [IZ], which the paper itself cites. Also, Theorem D(c) does not decay; it becomes trivial.
* F5 (line 622, open problem 3): the open range of t should start at 1/W = 0.750564…, not 0.7506, since line 441 says the
  construction works for t ≤ 1/W. The known lower bound for C_n(λ) should include Lerner's bound.
* F6 (line 202): the finite reduction should be labelled "new in this form, routine methods", as in the verified record
  (fix m10), not "known in substance". This is my ruling on flagged item 2.
* F7 (line 53, abstract): "the conjectured sharp value" has no referent. No conjecture for cubes is stated in, or
  attributed by, the paper.
* F8 (lines 394 and 399, Lemma 5.6(b)): the lemma says that membership in 𝒜 depends only on which closed cells met by
  Q_θ are cells of V, and that these cells are the same for all θ ∈ [0,1). Together these say that membership is the
  same at θ = 0 as on (0,1), which is false for inside squares: containment in V depends on the open cells met, which
  change at θ = 0. The conclusion actually used (constancy on (0,1)), the proof, and all three checkers are correct.

The formal requirements are met: author line, `pdfauthor`, acknowledgment; no e-mail addresses, affiliations, or company
or AI-product names; a clean 20-page rebuild. One item is for the coordinator to decide: lines 415, 416, 634 and 642 name
a programming language and numerical libraries, as version 1 did (§6).

`code_audit1_v2/check_fixes.py` checks that every old text in "Required fixes" occurs exactly once in `main.tex`. It then
applies all fixes to a copy in a fresh `/tmp` directory and rebuilds it: 20 pages, no undefined references, no overfull
boxes, no "??" (`check_fixes_output.txt`).

## 1. Mathematics

### 1.1 New and changed material

I checked each of these line by line and recomputed every constant in exact rational arithmetic
(`code_audit1_v2/audit1_constants.py`: 31 of 31 checks pass).

* **Definition 1.1, eq. (1.2), Theorem B** (lines 97–124). (FPL_{n,C}) now allows countable families of cubes Q ⊄ int V,
  which may leave V. Eq. (1.2) agrees with Lerner's definition of C_n(λ) in [Le26]. Theorem B is unchanged in substance
  from version 1.
* **Theorem C(a), (b)** (lines 127–129; proof at line 420). These are correct once w and f are certificates (§2) and
  Lemma 5.2 is applied. The constants are exact: ∫w − |V_*| = 1509153/2^19 > 2.878, ∫f − |V_*| = 249785/2^20 > 0.2382,
  and ∫f/|V_*| − 1 = 249785/(2^20·16382) = 1.45411756·10⁻⁵ > 1.454·10⁻⁵.
* **Theorem C(c)** (line 130).
  * Products V_* × [0,L]^k via Lemma 5.4: the ratio 1 + (1 − 256/L)^k·1.4541·10⁻⁵ exceeds any C < 1 + 1.454·10⁻⁵ for
    large L.
  * Polycube S_*: |S_*| = 16382·385 + 16384 = 6323454. Lemma 5.4 applies with A = (0,385), Y = [128,257], |Y| = 129 and
    dist(Y, ℝ∖A) = 128 = D. The excess is 129·249785/2^20 = 30.7295… > 30.72, and 30.7295…/6323454 = 4.8596·10⁻⁶ >
    4.85·10⁻⁶.
  * S_* is the box with two square wells drilled from its bottom face up to height 385, as in Trotter's Theorem 6, so it
    is homeomorphic to a ball.
* **Theorem C(d)** (line 131): Lemma 5.3(b) (mollification, fix m8) gives f ∈ C_c^+ with the stated strict
  inequalities.
* **Theorem C(e)** (lines 427–447). Every step checks:
  * E_P ⊂ P uses only t(1−κ)W ≤ 1, so the closing remark "works for t ≤ 1/W" (line 441) is right. The remark writes
    1/W = 0.75056; the value is 0.750564…, see F5.
  * Boundary term: 8ε(s+2ε) ≤ 16εs ≤ (2/3)tκD_0·s ≤ tκs², using s ≥ D_0 > 24ε.
  * Layer: 512r + 2((1+2r)² − 1) ≤ 522r exactly when r ≤ 1/4; D_0 + ε < 10⁻⁴.
  * Volume: (1−κ)(∫f − 522·10⁻⁴·W) = 16382.1522… ≥ 16382.152, and 16382/16382.152 = 1 − 9.278·10⁻⁶ ≤ 1 − 9.2·10⁻⁶.
  * n ≥ 3: the product step with the factor (1 + 2ℓ/L)^{n−2} → 1 is correct, and so is the passage to the local operator
    in (1.2).
* **§5.2** (lines 320–325). Filling one hole of V_* leaves a set whose interior is homeomorphic to an annulus. Its tiling
  by Trotter's Theorem 2 consists of squares touching ∂V_*, which therefore lie in 𝒬(V_*), with total mass |V_*| + 1.
  Then 1/16382 = 6.1043·10⁻⁵ < 6.105·10⁻⁵. The ‡ mark is right: this is new in the write-up.
* **Definition 5.1, Lemmas 5.2–5.4** (lines 327–378). All correct:
  * weak duality for σ-finite Borel measures on the set of cubes, via Tonelli (fix m2);
  * Lemma 5.3(a): Mw ≤ 1 off int V, hence the failure of the level-set inequality;
  * Lemma 5.3(b): mollification;
  * Lemma 5.4: slicing.
* **Remark 5.5** (lines 380–382). With D = 128, the threshold 2D(1+δ)/δ is 1457202.26 for the inside certificate
  (stated: below 1.4573·10⁶, and 1.5·10⁶ suffices) and 17605435.01 for the crossing certificate (stated: 1.7606·10⁷).
  The values are right, but the logic of the sentence is not: see F2.
* **Lemma 5.6 and the paragraph after it** (lines 386–404).
  * (a) On each face of the arrangement the overlap function is bilinear in the lower-left corner, so its maximum is
    at a vertex, which is a square with a vertex in ℤ².
  * (b) The formula for Φ is correct, and so is the conclusion that membership in 𝒜 is constant for θ ∈ (0,1). The
    proof is correct too: it uses the closed cells for "not contained in int V" and the open cells for "contained in
    V". One sentence of the statement is wrong (F8). For instance, with P = (54,62), σ = (1,1) and m = 1:
    * Q_0 = [54,55]×[62,63] lies in V_* and touches the hole at (55,63), so it is admissible.
    * Q_θ enters the open hole for every θ ∈ (0,1), so it is not admissible.
    * Yet both meet the same closed cells.

    My verifier computes admissibility both from the geometry and from the corrected cell rule; the two agree on all
    76484100 families of every run.
  * The quadratic Φ, the vertex test 4(1−c)(Σ−m²) + (ρ−2m)² ≤ 0 and the finite ranges are correct (§2.1).
* **Lemma 6.1 and Theorem D** (lines 497–525). The stopping time is correct: inner and dense dyadic cubes with threshold
  2^{−n/2}, and cubes N(P) of side √2·ℓ(P). |P̂∖N(P)| = (2^n − 2^{n/2})ℓ^n < |P̂∖U| forces N(P) ⊄ U. The two kinds of
  cubes cover disjoint parts of U, giving total measure at most 2^{n/2}|U|. Parts (a)–(d) are correct, including the
  openness of {Mf > t}, the relative openness in Q_0 for (d), and the case |U| ≥ 2^{−n/2}|Q_0|.
* **Remark 4.1** (lines 300–302).
  * B(n) ≥ 2^n, by the 2^n cubes of side 2 centred at (±1,…,±1).
  * Comparison with [IJN]: p/((p−1)2^{n/2}) > 1 + 1/((p−1)B(n)) if and only if (p−1)(1−2^{−n/2}) < 2^{−n/2} − B(n)^{−1}.
    This holds for 1 < p < 1 + 2^{−n/2} and fails for p ≥ 2^{n/2}/(2^{n/2}−1).
  * Comparison with Lerner: 1/(2^{n/2}λ) > 1 + (1−λ)/(B_nλ) if and only if λ < (2^{−n/2} − B_n^{−1})/(1 − B_n^{−1}).
* **Remark 4.2** (lines 304–306): correct; see S6.
* **Remark 9.1, new sentence** (line 598). Theorem G(a) with Theorem D(c) gives positivity exactly for
  λ > 2(2^{n/2}(p−1)/p)^{1/(np)} − 1. Also 2(1 − 1/p)^{1/(np)} − 1 = 1 − (2/(np))·log(p/(p−1)) + O(n⁻²).
* **§5.5 descriptive statements** (lines 409–418), checked exactly (`audit1_cert_stats.py`):
  * Σw_int = 17180790338 and 17178021817; max w = 4913403/2^20; 0.615 ≤ f ≤ 698525/2^19.
  * The cell counts 7047, 450, 332 and 12969.
  * On the cells with a vertex on ∂V_* both certificates are at most 1 − 2^{−20}. Every cell met by an admissible square
    of side less than 1 is such a cell, so line 418 is right.
  * The largest 24 values of w lie on the lines through the holes.
  * The descriptions "about 0.99" and "nearly symmetric" are loose (S1, S2).
* **§5.7** (lines 451–490): the column-generation excesses 2.8864, 0.2463 and 0.6969, and "about 0" for V(80,12,1), match
  the stored logs `cg*_log.txt`. The exact V(96,12,1) certificate has excess 603894075/2^16 − 9214 = 45371/2^16 =
  0.6923…, confirmed by my verifier. Table 2: see flagged item 4.

### 1.2 Carried-over material and cross-references

The following are unchanged from version 1 apart from the renaming of labels (word-level comparison of the two sources),
and both version-1 audits verified them: Theorems A, E (natural classes), F (balls) and G (small λ), Lemmas 2.1–2.2,
Remark 2.3, §§7–9, and the Trotter subsection apart from the end of line 318 (§5). Re-reading them, I found no new
issue.

The renaming (old C, D, E → new E, F, G) is consistent. Every reference resolves, and every reference to a part points
to an existing part with the intended content: B(ii), B(iii), C(a), C(b), C(d), C(e), D(c), D(d), E(a)–(c), F(a)–(c),
G(a) and G(b).

## 2. Certificate verification

### 2.1 The exact inequality and the finite set

A certificate is w = 2^{−20}·w_int with w_int ≥ 0 an integer on each unit cell of [0,128]², w = 0 on the two holes, and
w = 0 outside [0,128]². It is an **inside certificate** if

  Φ(Q) := ∫_Q w − |Q| ≤ 0 for every closed square Q ⊂ V_* that meets ∂V_*,

and a **crossing certificate** if Φ(Q) ≤ 0 for every closed square Q ⊄ int V_*. By Lemma 5.2, every fractional cover of
the kind in Theorem C(a), respectively C(b), then has mass at least ∫w.

Lemma 5.6 and the paragraph after it make this infinite set of inequalities finite:

1. It suffices to test squares with a vertex in ℤ²: on each face of the arrangement of a fixed side s, Φ is bilinear in
   the corner.
2. Such a square is Q_θ = P + σ[0, m+θ]² with P ∈ ℤ², σ ∈ {±1}², m ∈ ℤ_{≥0} and θ ∈ [0,1]. Here
   Φ(Q_θ) = (Σ − m²) + (ρ − 2m)θ + (c − 1)θ², where Σ, ρ and c are integer multiples of 2^{−20} obtained from cell sums.
3. Admissibility of Q_θ is constant for θ ∈ (0,1) by the cell rule. Each family therefore needs at most three exact
   tests:
   * max over [0,1] of the quadratic ≤ 0 if Q_θ is admissible on (0,1): the values at θ = 0 and θ = 1, plus, when
     c < 1 and θ* = (ρ−2m)/(2(1−c)) ∈ (0,1), the integer test 4(1−c)(Σ−m²) + (ρ−2m)² ≤ 0;
   * Φ(Q_0) ≤ 0 if Q_0 is admissible;
   * Φ(Q_1) ≤ 0 if Q_1 is admissible.
4. The range is finite.
   * Inside: admissible squares lie in [0,128]², so P ∈ [0,128]² and m ≤ 127.
   * Crossing: squares that miss int V_* have Φ = −s² < 0. Squares of side s ≥ 128 have ∫_Q f ≤ ∫f =
     17178021817/2^20 < 16384 ≤ s². All other admissible squares have side less than 128 and meet [0,128]², so
     P ∈ [−128,256]² and m ≤ 127.

### 2.2 My verifier

`code_audit1_v2/audit1_exact_verify.py` was written from the statements of the paper only (Definition 5.1, Lemma 5.6 and
the paragraph after it), before I looked at any existing checker. It uses no code of the paper's checkers.

* **Enumeration.** P ∈ [−128,256]², all four σ and m ∈ [0,128], for both certificates and both modes: 76484100 families
  per run. This is a superset of both finite sets of §2.1, so the enumeration covers them.
* **Arithmetic.** Cell sums are exact integers, below 2^40 (asserted). Every decision is an integer comparison, and the
  values at interior vertices use exact rationals. No floating point enters any decision.
* **Admissibility is computed twice.**
  * (G) Directly from the geometry, with coordinates scaled by 6 so that θ = 1/6, 1/2 and 5/6 are integers, separately
    for θ = 0, θ ∈ (0,1) and θ = 1.
  * (R) By the cell rule of Lemma 5.6(b), in the form of F8: closed cells decide "not contained in int V", and open
    cells decide "contained in V".

  The two agree on every family, and (G) gives the same answer at θ = 1/6, 1/2 and 5/6 for every family, so
  admissibility is constant on (0,1) as the lemma says.
* **Independent random exact tests.**
  * 3000 random rational θ: the quadratic agrees with a brute-force overlap computation (0 mismatches).
  * 6000 random squares with rational, generally non-lattice corners: exact ∫_Q w ≤ |Q| for every admissible one
    (0 violations).
  * Bilinearity on faces: 0 mismatches.

### 2.3 Results

All runs found **0 violations**, and all four checks are valid. The excesses are exact:

* **Inside certificate** `cert_inside_L128_g16_h1.txt`: ∫w − |V_*| = **1509153/2^19 = 2.878480911255…**, a relative
  excess of 1.7571·10⁻⁴. This matches the paper's 2.878 (Theorem C(a)) and 2.878480… (line 409), and the value
  2.8785… of the record (R2).
* **Crossing certificate** `cert_cross_L128_g16_h1.txt`: ∫f − |V_*| = **249785/2^20 = 0.238213539124…**, a relative
  excess of 1.4541176·10⁻⁵. This matches 0.2382 and 1.454·10⁻⁵ in Theorem C(b).

The table gives the details of each run; the crossing certificate is also checked in inside mode.

| run | admissible: θ∈(0,1) / θ=1 / θ=0 with m≥1 | interior vertices | largest Φ over squares of side ≥ 1 |
|---|---|---|---|
| inside cert., inside mode | 65528 / 130012 / 130012 | 7313 | −865589/1051117748224 ≈ −8.2349·10⁻⁷ at P=(72,64), σ=(1,1), m=1, θ*=125365/501212 |
| crossing cert., crossing mode | 74556508 / 74620992 / 74028092 ¹ | 75351 | −24797/50385125376 ≈ −4.9215·10⁻⁷ at P=(55,64), σ=(−1,−1), m=1, θ*=17600/48051 |
| crossing cert., inside mode | 65528 / 130012 / 130012 | 8820 | −24797/50385125376 (same square) |
| `cert_inside_L96_g12_h1`, inside mode | 36856 / 72924 / 72924 | 3741 | −386159/2^40 ≈ −3.5121·10⁻⁷ |

¹ Counted over my larger range P ∈ [−128,256]², m ≤ 128. On the checkers' own ranges, see §2.4.

The L = 96 certificate is a check on V(96,12,1), with excess 45371/2^16 = 0.692306518555….

Further checks:

* The header sums and Σw_int agree with the files.
* min w_int = 0, and w_int = 0 on the two hole cells.
* The largest values of Φ and the squares where they occur agree with lines 415–416.
* On the 524 cells with a vertex on ∂V_*, both certificates are at most (2^20 − 1)/2^20.

**Run time:** 31.0 s for all four runs on an unloaded machine (enumeration 9.1 s for the inside certificate and 7.2 s for
the crossing certificate); output in `audit1_exact_verify_output.txt`. A final rerun after editing comments gave
identical output in 147.1 s on the then heavily shared machine.

### 2.4 The counts quoted in §5.5

`audit1_counts.py` recomputes the counts on the two stored checkers' own enumeration ranges, with my geometry and none of
their code. Every number quoted in §5.5 is reproduced:

* **Hostile checker, crossing range.** That program takes m ≤ 127 and every corner for which the square of side m + 1
  meets the closed box [0,128]². This gives 19869440 families. Of these, 17941848 are admissible for θ ∈ (0,1), 18006332
  at θ = 1, and 17938732 at θ = 0 with m ≥ 1.
* **Hostile checker, inside.**
  * 65528, 130012 and 7313 as quoted.
  * The quoted 2063876 is the number of tuples the hostile program visits. Its loop stops at the first m whose half-way
    square leaves V_*.
  * The quoted "64484 at θ = 0" is 65528 − 1044: the families with m ≥ 1 among those admissible for θ ∈ (0,1). The
    program tests θ = 0 only on these, because it skips the rest of a family once the half-way square leaves V_*. The
    number of families admissible at θ = 0 with m ≥ 1 is 130012, the same squares as at θ = 1 (F3).
* **Blind checker.**
  * 52288872 families = 65528 inside V_* + 835936 crossing a hole + 51387408 leaving [0,128]².
  * 32503 squares of integer side, which is 130012/4: each square is counted once from each of its vertices.
  * The largest Φ by category, over squares of side at least 1: −24797/50385125376, −1/262144 = −2^{−18} and
    −1/1048576 = −2^{−20}. Over all admissible squares the supremum is 0 in each category (F3).

### 2.5 Reruns of the paper's checkers

I copied `code/` to a fresh directory under `/tmp` and reran the three exact checkers of §5.5 there:
`verify_certificate.py` (with `certify_dual.py`), `exact_check.py` and `blind_check.py`. All exited with status 0. Their
outputs are identical to the stored version-2 reruns: all three certificates valid, the exact integrals
8590395169/2^19, 17178021817/2^20 and 603894075/2^16, and the same counts and maxima as above. The blind checker's output
is byte-identical to the stored `blind_check_out.txt`. My verifier agrees with all three on every quantity they share.

## 3. Claims against the verified record

I compared the claims with the second-pass record: `AUDIT.md` ("Coordinator's verdict, second pass"), `audit_hostile_B.md`
(m1–m10 and its tables), `blind_statements_B.md` and `blind_reconstruction_B.md` (R1–R6), and `constructor_B.md`.

* **Abstract (line 53).** Each claim matches a theorem and the record:
  * the upper bound and monotonicity (Theorem A);
  * the fractional relaxation is false, with an exact integer certificate checked by three separately written programs
    (§5.5), and every cover has mass at least (1 + 1.45·10⁻⁵)|V| (Theorem C(b));
  * every n ≥ 2 and a polycube ball (C(c));
  * failure of the level-set inequality (C(d)), and of |{M1_E > t}| ≥ |E|/t for t ≤ 3/4 (C(e));
  * the 2^{n/2} cover and the bound p/((p−1)2^{n/2}) (D);
  * the radial results and ball bounds (E, F), the ball conjecture labelled as a conjecture, and the λ → 0 bound (G).

  Only "the conjectured sharp value" is unsupported (F7).
* **Introduction and theorem statements (lines 60–200).** Correct and consistent with the record, except line 150 (F1).
  Line 156 ("a dimension-free C would give c_cube(n,p) ≥ p/((p−1)C), non-trivial for p < C/(C−1)") is correct. The
  known-results paragraph (line 82) is as in version 1.
* **Credits and labels (lines 202–204).** These agree with the coordinator's second-pass verdict and with m10, except
  for the finite reduction (F6). In particular:
  * Theorem C: "new as far as we can tell".
  * Weak duality and the passage from a certificate to the failure of the level-set inequality: "known in substance".
  * Slicing: "routine methods, new in this form".
  * Theorem D: "new as far as we can tell … may be folklore, but every source we found states the constant 2^n". A
    search of my own for the 2^{n/2} constant found only the 2^n of the standard Calderón–Zygmund decomposition, so the
    hedged label stands.
  * C_1(λ) = 1/λ: "known in substance (rising sun)".
  * The restricted inequality with constant 1: "not found in the literature".
* **"The conjectured sharp value is not refuted".** Line 136 states it correctly: Theorem C "closes the route of Theorem B
  with C = 1 to the value (p/(p−1))^{1/p} − 1, but it does not refute that value: whether c_cube(n,p) = p/(p−1) for some
  n ≥ 2 is open". Open problem 2 (line 621) agrees, and rightly adds that a proof must combine different levels while a
  disproof needs a function, not a single level set. The abstract's wording needs F7.
* **Version 1's "(FPL_{n,1}) is open" is fully replaced.**
  * The version-1 sentence (version 1, line 169) is gone.
  * Line 204 says the first version presented the fractional version as open.
  * Problem 1.3 now asks for a dimension-free covering constant, with 1 + 1.454·10⁻⁵ ≤ C^cov_n ≤ 2^{n/2}.
  * Line 156 says what a dimension-free C would give.
  * The only remaining "is open" next to FPL (line 321) concerns Trotter's own set, which Theorem C does not settle; it
    agrees with Problem 10.1.
  * I searched every occurrence of FPL near "open"; no passage still treats (FPL_{n,1}) as open.
* **Open problems (lines 620–630).** Problem 1 is correct; its bounds on κ(V_*)/|V_*| are those of §5.2. Problems 2 and 3
  need F4 and F5. Problem 10.1 and item 4 are unchanged and correct.
* **Evidence-only material.** §5.7 and Tables 1–3 are labelled evidence only, and no proof uses them.

## 4. The four flagged items

**Item 1. Fixes m3, m4, m6 and m7 not applied, because B1, B7 and B9 were replaced; are m1, m2, m5, m8, m9 and m10
applied?**

Confirmed. Theorem C is proved from explicit certificates and Lemmas 5.2–5.6 only. Version 2 uses neither the
compactness lemma (B1), nor the slicing of measure partitions (B7), nor the existence of crossing certificates (B9); line
204 says so correctly. So m3, m4, m6 and m7 are moot. The other six fixes:

| fix | where | status |
|---|---|---|
| m1 (threshold for products) | Remark 5.5, line 381 | applied, numbers right; "only if" must be "if and only if" (F2) |
| m2 (weak duality for measures on cubes) | Lemma 5.2 | applied, correct |
| m5 (cells met by a square) | Lemma 5.6(b), line 394 | applied; the cell lists are right; the sentence around them needs F8 |
| m8 (mollification) | Lemma 5.3(b), Theorem C(d) | applied, correct |
| m9 (comparisons with [IJN], [Le26], [Zb]) | Remark 4.1, line 150, Theorem D(d) | applied, correct |
| m10 (novelty labels) | line 202 | applied, except the finite reduction (F6) |

**Item 2. The finite reduction: "known in substance" (line 202) or "new in this form" (m10)?**

My ruling is to follow m10 (F6), for three reasons:

* The label in the verified record is m10's. The coordinator's second-pass verdict calls the duality lemmas known in
  substance; that covers Lemmas 5.2 and 5.3, not the reduction.
* Neither the paper nor the record cites a source in which this reduction appears, and I know of none. The reduction
  consists of the lattice-vertex reduction by bilinearity on the faces of an arrangement, the per-side quadratic, and the
  cell rule. Its ingredients are standard, which is what "routine methods" says.
* Elsewhere the paper uses "known in substance" only where a prior source or a named standard mechanism exists: the
  upper bound of Theorem A via [N24] and the slab argument, and C_1(λ) via the rising sun lemma.

If the coordinator prefers to keep "known in substance", the sentence should name the mechanism, for example
"maximisation of a piecewise bilinear function at the vertices of an arrangement".

**Item 3. The ‡ and † marks.**

The marks are defined at line 204, render as (†), (∗) and (‡) (macros at lines 36–38), and are consistent with the
record:

* † means checked by the hostile audit of the relevant pass only;
* ∗ means checked by its blind reconstruction only;
* ‡ means new in this write-up;
* unmarked statements were established by both.

The marks new in version 2:

* **‡** on:
  * C(c), the polycube constant 4.85·10⁻⁶ (line 130). The record has only "not 1-coverable", from the construction and
    hostile m6; the explicit constant via Lemma 5.4 is new.
  * C(d), the version for every C < 1 + 1.454·10⁻⁵ (line 131). The record has C = 1.
  * C(e), the constant 1 − 9·10⁻⁶ (line 132). The record has the qualitative C_n(λ) < 1/λ.
  * §5.2, the cover of mass |V_*| + 1 (line 321).
  * Remark 9.1, the new sentence (line 598).

  The ‡ marks at lines 583 and 587 are carried over from version 1. I verified every ‡ statement myself (§1.1).
* **†** on D(d) (line 146), Remark 4.1 (line 301), Remark 5.5 (line 381) and the mutation tests (line 418), all hostile
  only in the record. The other † marks are carried over from version 1.
* **∗** on line 418: boundary cells with w ≤ 1 − 2^{−20} settle the squares of side less than 1. This is in the blind
  reconstruction only, and correct (§1.1).

**Item 4. The Table 2 linear programs were not rerun.**

* **Not carried over.** Table 2 (lines 471–490) is new in version 2. Version 1 had no two-hole table; its only
  linear-programming table is the present Table 1.
* **Matches the stored output.** Every entry agrees with the second construction's stored output: `twohole_*_jsonl.txt`,
  and the first iteration of `cg_L128_g16_h1_log.txt` for V(128,16,1). Every "excess 0" entry has stored lattice excess
  below 4·10⁻⁵ cells.
* **Nothing depends on it.** Only the evidence-only paragraph of §5.7 (line 469) and the caption use Table 2. No theorem,
  lemma or exact certificate does: the certificates come from column generation over real squares and are verified
  exactly.
* **Spot-check.** I reran the paper's `run_twohole.py` from a copy in `/tmp` on three entries, V(64,16,1), V(80,12,1)
  and V(96,12,1). The stored values were reproduced exactly (`paper_run_twohole_rerun_output.txt`).
* **Independent check.** I also solved the same lattice linear program with my own formulation code
  (`audit1_twohole_lp.py`; floating point, evidence only). The optima, minus |V|, are −3.5·10⁻⁹, 0.285714285679 and
  1.399999970, that is 0, 2/7 and 7/5 up to solver tolerance. These match the table's 0, 0.286 and 1.40.
* **Run times.** My solver took 56 s, 233 s and 840 s on the three sets (`audit1_twohole_lp_output.txt`). A final rerun
  of the smallest set after editing comments gave the identical optimum.

## 5. Literature and attribution

* **Lerner [Le26].** I checked three points against Lerner's paper:
  * the definition of C_n(λ), which matches eq. (1.2);
  * his Theorem 1.1, C_n(λ) ≥ 1 + (1−λ)/(B_nλ), with B_n the overlap constant of the covering lemma in his proof;
  * that he records 1/(2^nλ) as the classical bound.

  These are stated correctly at lines 82, 150 and 301. The remark at line 301 that Lerner's B_n "is not a priori at
  least 2^n" is a fair reading. The bibliographic entry is correct.
* **Trotter [Tr85] and Bennett–Sharpley [BS79].** The Trotter subsection (lines 310–318) is unchanged from version 1
  except at the end of line 318. The remark that no statement of the paper uses the tiling version is dropped, and
  "Theorem C(a) is their fractional analogue" is added. Both changes are correct. All version-1 attribution fixes are
  preserved:
  * the verbatim quotation and "Trotter records that the problems were proposed by Bennett and Sharpley … he states no
    maximal inequality" (lines 117, 312);
  * "We have not seen [BS79]" (line 312);
  * the Ganter–Sands credit (line 314);
  * the omitted proof of Trotter's Theorem 5 (line 316);
  * the credits sentence (line 202).

  The version-1 sentence "we do not know whether milder ratios can also obstruct exact tilings" (version 1, line 288)
  is removed. Rightly so: by Theorem C(a), V_* (ratios 1:16:128, line 136) has no exact fractional partition by squares
  touching its boundary, hence no such tiling.
* **Other references.** The bibliography (lines 652–684) is identical to version 1, which both version-1 audits checked.
  The new uses in version 2 are accurate: [Zb] for positivity in the plane (lines 150, 301), [IJN] and [Le26] in
  Remark 4.1. F4 asks open problem 2 to cite [Zb], [PD] and [IZ] consistently with line 82.

## 6. Build and formalities

* **Build.** I copied the sources to a fresh `/tmp` directory and ran four passes in nonstop mode with halt on error; every
  pass exited with status 0.
  * 20 pages, as in the working-tree `main.pdf`.
  * No undefined references or citations, no multiply defined labels, no overfull boxes, and no "??" in the PDF text.
  * One underfull \vbox, on page 5: cosmetic (S9).
  * No build product was written into the repository.
* **Author.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 47), and the PDF metadata author is exactly
  "Curated by Paata Ivanisvili" (`pdfauthor`, line 6).
* **Acknowledgment.** Line 650 is exactly: "This work was done with Grok Bot and Cursor agents."
* **E-mail addresses and affiliations.** I searched `main.tex`, the PDF text and `code/`: no e-mail address and no
  affiliation (no address, affiliation, e-mail or thanks fields, and no institution names).
* **Company and AI-product names.** None appear outside the acknowledgment, in `main.tex`, the PDF text or `code/`.
* **For the coordinator.** Lines 415, 416, 634 and 642 name a programming language and two numerical libraries when
  describing the checkers and the code. Version 1 did the same, and both version-1 audits passed it.
  * If the house rule on tool names covers scientific software, these four places need neutral wording, for example
    "in exact integer and rational arithmetic", "with 64-bit integer arrays" or "a floating-point linear-programming
    solver".
  * Otherwise no change is needed.

## Required fixes

Each old text below occurs exactly once in `main.tex` (checked by `code_audit1_v2/check_fixes.py`). With all fixes
applied, the copy rebuilds cleanly at 20 pages.

### F1. Line 150: the bound 1 + 1.454·10⁻⁵ is claimed for the indicator inequality of Theorem D(b)

Theorem D(b) has two inequalities. The first is the level-set inequality for functions; Theorem C(d) shows that its best
constant is at least 1 + 1.454·10⁻⁵. The second is |{M1_E > t}| ≥ |E|/(2^{n/2}t). For it, Theorem C(e) only gives sets
with |{M1_E > t}| ≤ (1 − 9·10⁻⁶)|E|/t. So its best constant is only known to be at least 1/(1 − 9·10⁻⁶) = 1 +
9.00008·10⁻⁶, below 1 + 1.454·10⁻⁵. Nothing in the paper gives the larger value for indicators.

**Old**
```
by Theorem~\ref{thmCE}, for $n\ge2$ the best constants in (a) and (b) are at least $1+1.454\cdot10^{-5}$.
```
**New**
```
by Theorem~\ref{thmCE}, for $n\ge2$ the best constants in (a) and in the first inequality of (b) are at least $1+1.454\cdot10^{-5}$, and the best constant in the second inequality of (b) is at least $1/(1-9\cdot10^{-6})$.
```

### F2. Line 381 (Remark 5.5): "only if" must be "if and only if"

The sentence says that the integral exceeds |S| "only if" (1 − 2D/L)^k(1 + δ) > 1, which holds by Bernoulli's inequality
whenever L > 2Dk(1+δ)/δ. The next sentence concludes that the integral exceeds |S| for these L, but a necessary
condition does not give that. The condition is in fact equivalent: divide by L^k|V|. The thresholds are only sufficient
conditions, so "this means" should say so too. The numbers themselves are right (§1.1).

**Old**
```
exceeds $|S|=L^k|V|$ only if $(1-2D/L)^k(1+\delta)>1$, where $\delta=\int w/|V|-1$, and by Bernoulli's inequality this holds whenever $L>2Dk(1+\delta)/\delta$. For $V_*$, with $D=128$, this means $L>1.7606\cdot10^7k$
```
**New**
```
exceeds $|S|=L^k|V|$ if and only if $(1-2D/L)^k(1+\delta)>1$, where $\delta=\int w/|V|-1$, and by Bernoulli's inequality this holds whenever $L>2Dk(1+\delta)/\delta$. For $V_*$, with $D=128$, this sufficient condition reads $L>1.7606\cdot10^7k$
```

### F3. Lines 415–416 (§5.5): what "64484 at θ = 0" counts, and "the largest value of Φ"

* **The θ = 0 count.** 130012 families are admissible at θ = 0 with m ≥ 1, the same squares as at θ = 1. The quoted 64484
  = 65528 − 1044 is the number of families with m ≥ 1 among the 65528 admissible for θ ∈ (0,1). The hostile program
  tests θ = 0 only on these, because it leaves a family as soon as the half-way square leaves V_*. The number 64484
  comes from the hostile audit's own count table and its note m5. Every other admissible Q_0 is the square Q_1 of the
  family m − 1, so nothing is missed. Still, the sentence as written misstates the count.
* **The largest value of Φ.** Over all admissible squares the supremum of Φ is 0: take squares shrinking to a point of
  ∂V_*. The quoted maxima, all reproduced exactly (§2.4), are maxima over the squares of side at least 1. This applies
  to both maxima of item (2) and to the category maxima of item (3). The squares of side less than 1 are settled
  separately at line 418.

**Old** (line 415)
```
Inside: $2063876$ families $(P,\sigma,m)$, of which $65528$ are admissible for $\theta\in(0,1)$, $130012$ at $\theta=1$ and $64484$ at $\theta=0$; $7313$ interior vertices $\theta^*$; no violation; the largest value of $\Phi$ is
```
**New**
```
Inside: $2063876$ families $(P,\sigma,m)$ visited, of which $65528$ are admissible for $\theta\in(0,1)$ and $130012$ at $\theta=1$ (the $32503$ squares of integer side, once for each vertex); the $64484$ families with $m\ge1$ among the former are also tested at $\theta=0$, and every other admissible $Q_0$ is the square $Q_1$ of the family $m-1$; $7313$ interior vertices $\theta^*$; no violation; over the squares of side at least $1$ the largest value of $\Phi$ is
```
**Old** (line 415)
```
no violation; the largest value is $-24797/50385125376\approx-4.92\cdot10^{-7}$
```
**New**
```
no violation; over the squares of side at least $1$ the largest value is $-24797/50385125376\approx-4.92\cdot10^{-7}$
```
**Old** (line 416)
```
by category, the largest values of $\Phi$ are $-4.92\cdot10^{-7}$, $-2^{-18}$ and $-2^{-20}$.
```
**New**
```
by category, the largest values of $\Phi$ over the squares of side at least $1$ are $-4.92\cdot10^{-7}$, $-2^{-18}$ and $-2^{-20}$.
```

### F4. Line 621 (open problem 2): the state of lower bounds

"Only the bounds of [IJN] and Theorem D(c) are known, and both decay exponentially in n" has two problems.

* It contradicts the paper's own line 82 and Remark 4.1, which also cite:
  * Pan–Dong [PD], whose bounds go through the Besicovitch constant;
  * Zbarsky's centred inequality for n ≤ 2 [Zb], which gives positivity for every p in the plane;
  * the centred inequality for p close to 1 in every dimension [IZ, §1].
* Theorem D(c) does not decay: p/((p−1)2^{n/2}) is simply below 1 once p ≥ 2^{n/2}/(2^{n/2}−1).

The replacement says what line 82 says.

**Old**
```
Below that value, only the bounds of \cite{IJN} and Theorem~\ref{thmCov}(c) are known, and both decay exponentially in $n$.
```
**New**
```
Below that value, as far as we know, there is no lower bound independent of $n$: the gain over $1$ in the bound of \cite{IJN} is at most $\frac1{(p-1)2^n}$ (Remark~\ref{rem:besicovitch}), the bounds of \cite{PD} also go through the Besicovitch constant, Theorem~\ref{thmCov}(c) is non-trivial only for $p<\frac{2^{n/2}}{2^{n/2}-1}$, and the centered inequality is known only for $n\le2$ \cite{Zb} and for $p$ close to $1$ \cite[\S1]{IZ}.
```

### F5. Line 622 (open problem 3): the open range of t, and the known lower bound for C_n(λ)

* **The range of t.** Line 441 says the construction of C(e) works for t ≤ 1/W, where 1/W = 2^19/698525 = 0.7505644….
  This is right: the proof uses t ≤ 3/4 only through tW ≤ 1, and the blind reconstruction's R5 proves the same range.
  So the open range is (1/W, 1). The stated interval (0.7506, 1) leaves out t ∈ (0.750564…, 0.7506], where the question
  is just as open.
* **The lower bound for C_n(λ).** "Lies between 1/(2^{n/2}λ) and …" gives a lower bound that is below the trivial
  bound 1 once λ ≥ 2^{−n/2}. It also omits Lerner's C_n(λ) ≥ 1 + (1−λ)/(B_nλ), which the paper itself quotes at line
  150.

**Old**
```
hold in the plane for $t\in(0.7506,1)$?
```
**New**
```
hold in the plane for $t\in(2^{19}/698525,1)=(0.75056\ldots,1)$?
```
**Old**
```
which lies between $1/(2^{n/2}\lambda)$ and $(1-9\cdot10^{-6})/\lambda$ for $\lambda\le\frac34$?
```
**New**
```
which is at least $\max\{1/(2^{n/2}\lambda),\,1+\frac{1-\lambda}{B_n\lambda}\}$ and at most $(1-9\cdot10^{-6})/\lambda$ for $\lambda\le\frac34$?
```

### F6. Line 202: novelty label of the finite reduction (flagged item 2)

The verified record labels the finite reduction "new in this form; routine methods" (m10). No source for "known in
substance" is given or known; see §4, item 2.

**Old**
```
In its proof, weak duality (Lemma~\ref{lem:duality}), the passage from a certificate to a failure of the level-set inequality (Lemma~\ref{lem:lsa}) and the finite reduction (Lemma~\ref{lem:finite}) are known in substance; the slicing of certificates (Lemma~\ref{lem:slicing}) uses routine methods and is new in this form.
```
**New**
```
In its proof, weak duality (Lemma~\ref{lem:duality}) and the passage from a certificate to a failure of the level-set inequality (Lemma~\ref{lem:lsa}) are known in substance; the finite reduction (Lemma~\ref{lem:finite}) and the slicing of certificates (Lemma~\ref{lem:slicing}) use routine methods and are new in this form.
```

### F7. Line 53 (abstract): "the conjectured sharp value"

The paper states no conjecture for cubes; its only conjecture, Conjecture 1.4 (`conj:ball`), is about balls. It cites no
conjecture by others either. The body states the point precisely (line 136: "whether c_cube(n,p) = p/(p−1) for some
n ≥ 2 is open"), and the abstract should match it. As written, a reader may take "conjectured" to refer to the ball
conjecture stated later in the abstract, or to a published conjecture.

**Old**
```
The conjectured sharp value is not refuted, but this route to it is closed.
```
**New**
```
Whether the one-dimensional value is sharp for $n\ge2$ remains open, but this route to it is closed.
```

### F8. Lines 394 and 399 (Lemma 5.6(b) and its proof): the cells that decide membership

The statement says that membership of Q_θ in 𝒜 "depends only on which of the closed cells met by Q_θ are cells of V",
and that for 0 ≤ θ < 1 these closed cells are the same (indices −1, …, m). Taken together, this says that membership is
the same for all θ ∈ [0,1). That is false when 𝒜 is the set of squares inside V that meet ∂V. For V_* take P = (54,62),
σ = (1,1) and m = 1:

* Q_0 = [54,55]×[62,63] lies in V_* and touches the hole at (55,63), so it is in 𝒜.
* Q_θ = [54,55+θ]×[62,63+θ] meets the open hole (55,56)×(63,64) for every θ ∈ (0,1), so it is not in 𝒜.
* Both meet the same closed cells.

The proof is right: containment in V is decided by the open cells met, and these change at θ = 0. The statement should
say so. The conclusion used later (constancy on (0,1)) and the paragraph after the lemma, which treats θ = 0 separately,
are correct. All three checkers, and mine, handle θ = 0 correctly, either separately or as θ = 1 of the family m − 1.
My verifier's counts show the difference: 65528 families are admissible on (0,1), and 132092 at θ = 0, including the
2080 degenerate points with m = 0.

**Old** (line 394)
```
Whether $Q_\theta\in\mathcal A$ depends only on which of the closed cells met by $Q_\theta$ are cells of $V$. For $0\le\theta<1$ these are the $(m+2)^2$ cells with indices $i,j\in\{-1,0,\dots,m\}$; for $\theta=1$ the indices run over $\{-1,\dots,m+1\}$. In particular, membership in $\mathcal A$ is the same for all $\theta\in(0,1)$.
```
**New**
```
Whether $Q_\theta\in\mathcal A$ depends only on which of the closed cells met by $Q_\theta$, and which of the open cells met by $Q_\theta$, are cells of $V$. For $0\le\theta<1$ the closed cells met are the $(m+2)^2$ cells with indices $i,j\in\{-1,0,\dots,m\}$, and for $\theta=1$ the indices run over $\{-1,\dots,m+1\}$; the open cells met have indices in $\{0,\dots,m-1\}$ for $\theta=0$ and in $\{0,\dots,m\}$ for $0<\theta\le1$. In particular, membership in $\mathcal A$ is the same for all $\theta\in(0,1)$.
```
**Old** (line 399, proof of (b))
```
The closed cells met by $Q_\theta$ are those listed, and the open cells met by $Q_\theta$ are among them.
```
**New**
```
The closed and the open cells met by $Q_\theta$ are those listed.
```

## Optional suggestions

These are not errors. Where a replacement is given, `check_fixes.py` confirms that its old text is unique, and the copy
with all fixes and suggestions applied rebuilds cleanly at 20 pages.

* **S1. Line 410: "about 0.99 on the cells next to the holes".** This holds for the edge neighbours (0.9855–0.9940), but
  the diagonal neighbours have 0.932–0.952 (`audit1_cert_stats_output.txt`).

  Old: `and about $0.99$ on the cells next to the holes.`

  New: `and between $0.985$ and $0.995$ on the cells that share an edge with a hole and between $0.93$ and $0.96$ on the cells that share only a vertex with a hole.`
* **S2. Line 412: "nearly symmetric".** Quantify it: only 2336 (for w) and 2136 (for f) of the 16384 cells match their
  mirror cell exactly.

  Old: `Both are nearly symmetric under $x_1\mapsto128-x_1$.`

  New: `Both are nearly symmetric under $x_1\mapsto128-x_1$: the values on mirror cells differ by $2.4\cdot10^{-3}$ for $w$ and $1.2\cdot10^{-3}$ for $f$ on average, and by at most $0.24$ and $0.071$.`
* **S3. Line 441: "1/W = 0.75056" is a truncation of 0.750564….**

  Old: `The same construction works for $t\le1/W=0.75056$.`

  New: `The same construction works for $t\le1/W=0.75056\ldots$.`

  Independently of this, Theorem C(e) could be stated for 0 < t ≤ 2^19/698525, since the proof gives that range. Keeping
  3/4 is also fine.
* **S4. Line 404: say why squares that miss int V_* can be ignored in the crossing range.** They have ∫_Q w = 0, since w
  vanishes off V_* and Q ∩ V_* ⊂ ∂V_*.

  Old: `and squares that meet $\interior V_*$ and have side less than $128$ have $P\in[-128,256]^2$.`

  New: `squares that miss $\interior V_*$ have $\Phi=-s^2$, and squares that meet $\interior V_*$ and have side less than $128$ have $P\in[-128,256]^2$.`
* **S5. Notation clashes.**
  * κ denotes three things: κ(V), the infimum of cover masses (§5.2 and open problem 1); the constant κ = 10⁻⁶ in the
    proof of Theorem C(e); and κ_n(λ) (Theorem G).
  * f is the crossing certificate (§5.5) and also the mollified function f = w∗φ_ε of Lemma 5.3(b). The proof of
    Theorem C(d) then applies Lemma 5.3(b) to the certificate f.

  Renaming the constant in C(e) (say γ = 10⁻⁶) and the mollified function (say g) would remove both clashes.
* **S6. Remark 4.2 (line 305): "if C = 1" is unnecessarily restrictive.** By Lemma 5.3, a crossing certificate with
  ∫w > C|V| violates the level-set inequality with constant C, for every C ≥ 1.

  Old: `and if $C=1$ it violates the level-set inequality~(i) (Lemma~\ref{lem:lsa})`

  New: `and it violates the level-set inequality~(i) with constant $C$ (Lemma~\ref{lem:lsa})`
* **S7. Line 204: "reproved all of them".** The second-pass blind reconstruction was given the statements R1–R6. These
  did not include the parts of Theorems C and D marked † or ‡: D(d), the polycube constant, and the constants of C(d)
  and C(e). The marks already say this, but the sentence reads as if they were included.

  Old: `A blind reconstruction, given only the statements, reproved all of them, found none false, and wrote a third exact checker.`

  New: `A blind reconstruction, given only the statements, reproved all of them, found none false, and wrote a third exact checker; the parts of Theorems~\ref{thmCE} and~\ref{thmCov} marked \auditonly{} or \newinpaper{} were not among these statements.`
* **S8. Table 2, line 480: "56–80" suggests that every L between 56 and 80 was tested.** Only 56, 64, 72 and 80 were.

  Old: `$10$ & $1$ & $56$--$80$ & \\`

  New: `$10$ & $1$ & $56,64,72,80$ & \\`
* **S9. Build.** There is one underfull \vbox (badness 10000) while the page builder is active, on page 5. It is
  cosmetic.

## Files in `code_audit1_v2/`

| file | purpose |
|---|---|
| `audit1_exact_verify.py`, `audit1_exact_verify_output.txt` | my exact verifier (§2.2–2.3); 31.0 s for four runs |
| `audit1_counts.py`, `audit1_counts_output.txt` | the counts of §5.5 on the stored checkers' ranges (§2.4) |
| `audit1_cert_stats.py`, `audit1_cert_stats_output.txt` | exact checks of the descriptive statements of §5.5 (§1.1, S1, S2) |
| `audit1_constants.py`, `audit1_constants_output.txt` | exact rational checks of the constants of §5 (31 of 31 pass) |
| `audit1_twohole_lp.py`, `audit1_twohole_lp_output.txt` | own lattice linear program for three Table 2 entries (flagged item 4) |
| `paper_run_twohole_rerun_output.txt` | rerun of the paper's `run_twohole.py` on the same three entries |
| `check_fixes.py`, `check_fixes_output.txt` | uniqueness of every old text, and rebuilds with the fixes and with the fixes and suggestions |

To rerun the scripts that read certificates, pass a directory containing the three `cert_*.txt` files as the first
argument. The other scratch material (copies of `code/`, build directories, comparison files) is under `/tmp` only.

## Confirmation round (version 2, revision 1)

**Verdict: FAIL, for one clause only.** All eight of my required fixes are applied correctly: F2, F3, F4, F6 and F7
verbatim, and F1, F5 and F8 in merged edits that are equivalent. The other audit's eight required fixes are applied,
every point the writer flagged is correct, and the build and the formalities are in order. The exception is one clause
on line 418, taken verbatim from the other audit's F3. It says that the blind reconstruction tested random squares in
exact arithmetic for inside squares only, but the record shows that it tested crossing squares in the same way. The
clause understates the evidence; no theorem, proof or number depends on it. One phrase must change (R1 below), and
nothing else is needed.

### Files and method

* Checked: `main.tex` md5 `e354fdc7669151708dfc4f93cdf39143` (686 lines, the same file as in commit `aee23b5f`) and the
  working-tree `main.pdf` md5 `967bce901bc7c595017bb08ac63d57a9`, 20 pages. Both match the task and `STATUS.md`. I
  checked them at the start and again before writing this section.
* Compared word by word with version 2 (commit `52f3a58d`, md5 `d14b82cdc8ad0a9afdf3181d1fb3ec11`). Both files have 686
  lines, and 32 lines are replaced in place: 53, 150, 202, 204, 305, 350, 359, 361, 363, 365, 381, 394, 399, 404, 410,
  412, 415, 416, 418, 423, 425, 427, 429, 433, 439, 441, 452, 480, 489, 493, 621 and 622. Each change is accounted for
  by an entry of the fix table in `STATUS.md`.
* Between the two commits nothing else in the paper folder changed except `STATUS.md`, the two audit reports and the
  two audit scratch folders. `code/` and the certificate files (md5 `c07bf27255b91bdb29600939e0f7aef1` and
  `9c9bbc0744f1727c15418dadfee95192`) are unchanged, so the first-round verification of the certificates stands and was
  not rerun.
* Read: the new top section of `STATUS.md`, and `AUDIT_paper_2_v2.md`. Not read: `code_audit2_v2/`.
* New script `code_audit1_v2/confirm_r1.py`, with output `confirm_r1_output.txt` (under 1 s). Its arguments are the
  version-2 source, a directory containing the two certificate files, and the output path. It checks:
  * the two md5s;
  * that every old text of my fixes and suggestions is gone and every new or merged text occurs exactly once;
  * the cell lists of Lemma 5.6(b);
  * the new statistics of §5.5;
  * the entries 0 of Table 2;
  * the stored output of the blind reconstruction's exact brute-force test.

  All checks pass.
* No version-control writes. `main.tex`, `main.pdf` and `STATUS.md` were not modified.

### My required fixes F1–F8

| fix | place | status |
|---|---|---|
| F1 | l. 150 | merged with the other audit's F4 and weakened per the ruling; correct (below) |
| F2 | Remark 5.5, l. 381 | verbatim; merged with the other audit's S2 ("For an integer $L>2D$") |
| F3a–c | §5.5 (2), (3), ll. 415–416 | verbatim |
| F4 | open problem 2, l. 621 | verbatim |
| F5a | open problem 3, l. 622 | equivalent, in the other audit's form (below) |
| F5b | l. 622 | verbatim, with the sources "(Theorem D(d) and [Le26])" added; both attributions are right |
| F6 | l. 202 | verbatim; the same as the other audit's F5 and the ruling |
| F7 | abstract, l. 53 | verbatim |
| F8a | Lemma 5.6(b), l. 394 | merged with the other audit's F1; correct (flagged point 3) |
| F8b | proof of Lemma 5.6(b), l. 399 | verbatim |

**F1.** The new text is: by Theorem C(c),(d) the best constants in (a) and in the first inequality of (b) are at least
1 + 1.454·10⁻⁵, and by the proof of Theorem C(e) the best constant in the second inequality of (b) is at least
1/(1 − 9·10⁻⁶). This is true.
* The first inequality of Theorem D(b) is stated for 0 ≤ f ∈ L^q, a class that contains the continuous functions of
  C(d).
* The second is the restricted inequality. For every t ≤ 3/4, the proof of C(e) gives compact sets with
  t|{M1_E > t}| ≤ (1 − 9.2·10⁻⁶)|E| in the plane (line 441). For n ≥ 3 it gives
  t|{M1_E' > t}| ≤ (1 − 9.2·10⁻⁶)(1 + 2ℓ/L)^{n−2}|E'|, which is less than (1 − 9·10⁻⁶)|E'| for large L (lines 443–447).
* No limit argument was added.

**F5a.** The text now reads "$t\in(2^{19}/698525,1)$? For $t\le2^{19}/698525=0.75056\ldots$ it fails, by the proof of
Theorem C(e)." This is the value of my fix, with the decimal given in the next sentence.

### The other audit's fixes and the merged edits

* **F1, F2, F4, F5 and F6** (Lemma 5.6(b), the maxima of §5.5, line 150, line 202, open problem 3) coincide with or
  are merged into my fixes, as shown above and in the flagged points. No new error.
* **F7** (line 423) is correct. "For $n=2$ the first statement of (c) is (b)" matches the last sentence of (b). L must
  be an integer for S to be a voxel set, as Lemma 5.4 requires.
* **F8** (line 493) is correct: the statement concerns sets, and for sets the result is C(e).
* **F3** (line 418, the tests). I checked it against the record: §3.2, §3.4 and §3.5 of `audit_hostile_B.md`, the
  cross-checks of both certificates in `constructor_B.md`, and R2 and R4 of `blind_reconstruction_B.md`. These parts
  are correct:
  * the unit tests of the hostile checker;
  * the mutation tests of the hostile checker and of the construction's verifier. Each adds whole units of 2⁻²⁰ to one
    cell, and the two programs agree in every case, including the violation of size 1.3018·10⁻⁷ that appears only at
    an interior vertex;
  * random squares with real corners in floating point, by the construction and by the hostile audit;
  * random squares with rational corners in exact arithmetic, by the hostile audit;
  * the last sentence: over sides at least 1, the maxima −8.23·10⁻⁷ and −4.92·10⁻⁷ lie within
    2⁻²⁰ ≈ 9.54·10⁻⁷ of the bound.

  **Not correct: "the blind reconstruction for inside squares".**
  * The blind reconstruction's exact brute-force test (`code_blind_B/blind_check_details.py`, function `brute`) ran in
    both modes, on 67,048 squares each: 27,048 squares on a 1/8-grid near the holes and the outer boundary, and 40,000
    random squares whose rational corners are generally not lattice points. `confirm_r1.py` recounts the grid.
  * In crossing mode, 37,393 of these squares are admissible and none has Φ > 0; the largest value is −9/2²⁶.
  * R4 of `blind_reconstruction_B.md` reports this: "Brute force: 37,393 crossing-admissible squares out of 67,048
    tested, none positive".
  * Only the blind reconstruction's additional targeted test of the reduction (`blind_check_offlattice.py`, 200,000
    squares with a side on a lattice line through ∂V_*) is limited to inside squares.

  As written, the parenthesis limits the blind reconstruction's exact random tests to inside squares, which misstates
  the record. The clause is new in this revision; version 2 said "by all three passes". The correction is R1.

### The writer's flagged points

1. **The ‡ sentence on line 418 is correct.**
   * Φ ≤ 0 on the admissible squares because the certificates are valid.
   * The squares [0,s]² in the corner cell (0,0) are admissible in both classes. Both certificates take the value
     1048575/1048576 there, so Φ = −2⁻²⁰s², which tends to 0 as s → 0.
   * The supremum is not attained. Φ ≤ −8.23·10⁻⁷ (inside) and Φ ≤ −4.92·10⁻⁷ (crossing) on squares of side at
     least 1, and Φ ≤ −2⁻²⁰s² on squares of side s < 1 (next point).
   * The sentence says "approached by", not "only by". This matters for the crossing class, where small squares far
     from V_* (Φ = −s²) also approach 0.
   * The mark ‡ is conservative but acceptable. R2 of the blind reconstruction states the inside half ("The supremum 0
     is approached only by squares shrinking to a point"); the crossing half is not in the record.
2. **"Both certificates are at most 1 − 2⁻²⁰ on the cells with a vertex on ∂V_*", marked ∗, is correct.**
   * There are 524 such cells, and both certificates have maximum 1048575/1048576 on them (`confirm_r1_output.txt`,
     `audit1_cert_stats_output.txt`).
   * The mark ∗ is right. The blind reconstruction states the bound for the inside certificate (R2) and for the
     crossing certificate (R4: "all 524 cells sharing a vertex with a non-V cell"), and its stored output gives the
     maximum 1048575/1048576 for both files. The hostile audit does not state it.
   * The argument works for both classes. An admissible square of side s < 1 that meets V_* in positive measure
     contains a point y of ∂V_*, and y lies on a unit lattice edge of ∂V_*. Every cell the square meets in positive
     measure is within ℓ^∞-distance s < 1 of y. A closed unit cell within ℓ^∞-distance less than 1 of a unit lattice
     edge touches that edge, so it has a vertex on ∂V_*. Hence Φ ≤ (1 − 2⁻²⁰)s² − s² < 0.
3. **The merged Lemma 5.6(b) is correct.**
   * The closed cells [i,i+1]×[j,j+1] met by [0,m+θ]² are the (m+2)² cells with i, j ∈ {−1,…,m} for 0 ≤ θ < 1, and
     the cells with i, j ∈ {−1,…,m+1} for θ = 1.
   * The open cells met have i, j ∈ {0,…,m−1} for θ = 0, and i, j ∈ {0,…,m} for 0 < θ ≤ 1.
   * I checked these lists by hand, and `confirm_r1.py` checks them for m ≤ 7 and θ ∈ {0, ¼, ½, ¾, 1}.
   * The other audit's added clause "for 𝒜 = 𝒬(V) only the closed cells matter, and membership is the same for all
     θ ∈ [0,1)" is right. A square fails to lie in int V if and only if it meets a closed cell that is not a cell of
     V, and the closed cells met do not change on [0,1).
   * Both audits' examples (P = (54,62) and P = (54,63), with σ = (1,1) and m = 1) agree with the new text.
   * The proof now ends "The closed and the open cells met by $Q_\theta$ are those listed", which matches the
     statement.
4. **The labels of the three crossing counts in §5.5(2) are correct.** "$17941848$ admissible for $\theta\in(0,1)$,
   $18006332$ at $\theta=1$ and $17938732$ at $\theta=0$ with $m\ge1$" is exactly my recount on the hostile checker's
   range (`audit1_counts_output.txt`: 19869440 families, and no family admissible at θ = 0 but not on (0,1)). The other
   audit gives the same three numbers under the same headings.
5. **The renames are correct.**
   * κ → γ: γ occurs only in the proof of C(e), 11 times on lines 427, 429, 433 and 439, and nowhere else in the
     paper. I re-read each inequality: ε ≤ tγD₀/24 gives 16εs ≤ (2/3)tγD₀s ≤ tγs² for s ≥ D₀. The letter κ now denotes
     only κ(V) (lines 321, 323, 620) and κ_n(λ).
   * f → g in Lemma 5.3(b) and its proof (lines 350–365): the rename is consistent, and no Mf is left.
   * The added sentence in the proof of C(d) (line 425) is correct.
     * f and F are crossing certificates whose integrals exceed |V|. For C ≥ 1, the choice of ε gives |V_ε| < ∫w.
     * Lemma 5.3(b) then gives ∫_{Mg>1} g ≥ (∫w/|V_ε|)|{Mg>1}| > C|{Mg>1}| > 0, which is what (d) requires.
     * The case C < 1 follows from the case C = 1, as in version 2.
     * The lemma's letter w is also the name of the inside certificate in (a) and (b) of the same proof, but "to
       $w=f$, respectively $w=F$" is clear in context (optional O1).
6. **Remark 4.2 is correct.**
   * Definition 1.1 assumes C ≥ 1, so a dual solution with ∫w > C|V| has ∫w > |V| and satisfies the hypothesis of
     Lemma 5.3.
   * Theorem B(i) is stated for continuous compactly supported f, so the violation comes from Lemma 5.3(b). For small
     ε, |V_ε| < ∫w/C, and then g = w∗φ_ε has ∫_{Mg>1} g > C|{Mg>1}| with |{Mg>1}| > 0. So (i) fails at t = 1 with this
     C. The remark cites the whole lemma, which covers this.
   * Lemma 5.3 is stated for bounded w, but its proof uses only w ∈ L¹. A dual solution is in L¹, because a large cube
     containing V belongs to 𝒬(V). This was already so in version 2.
7. **Line 150 and open problems 2 and 3** are covered by F1, F4 and F5 above.

### Suggestions applied

All of S1–S8 are applied. S9 no longer applies, since the build has no underfull box. I checked every suggestion that
changes or adds content:
* **S1, merged with the other audit's S4** (line 410). The crossing certificate is 0.9855–0.9940 on the cells that share
  an edge with a hole and 0.9323–0.9523 on those that share only a vertex. Both ranges lie inside the stated ones,
  [0.985, 0.995] and [0.93, 0.96].
* **S2, merged with the other audit's S8** (line 412). Over the 16382 cells, the mirror differences have mean
  2.4494·10⁻³ (w) and 1.1970·10⁻³ (f), medians 3.93·10⁻⁴ and 2.64·10⁻⁴ (below 5·10⁻⁴), and maxima 0.2341 and 0.0708
  (at most 0.24 and 0.071).
* **S6** (Remark 4.2) strengthens the claim, correctly (flagged point 6).
* **S7** (line 204) is correct. The † and ‡ parts of Theorems C and D are not among the blind statements R1–R6: the
  threshold for S_*, the quantitative half of C(d), the constant of C(e), and D(d).
* **S8** (line 480): for g = 10 the logs contain exactly L = 56, 64, 72 and 80.
* **S3, S4 and S5** do not change the meaning. S4's "squares that miss int V_* have Φ = −s²" holds because the
  certificate vanishes off V_* and ∂V_* has measure zero.
* **The other audit's S2, S6, S9 and S10** are correct:
  * S2: L is an integer in Remark 5.5;
  * S6 (line 204): the proof of Theorem C rests on the exact integer checks of the two certificates;
  * S9 (line 452): every positive entry of Table 2 has L ≥ 80, and Table 2 also has larger sets with excess 0, hence
    "some";
  * S10 (Table 2 caption): the largest entry shown as 0 is 3.756·10⁻⁵, at g = 12, L = 72.
* **Not applied:** the other audit's S1 and S11 (by the rulings), S5 (a new citation) and S7 (superseded by my F3a).
  Nothing depends on them.

### Build and formalities

* **Build.** `main.tex` alone was copied into a fresh directory under `/tmp` and compiled four times, in non-stop mode
  with halt on error. All four passes exit with status 0.
  * The final log has no warnings, no undefined or multiply defined references, no overfull or underfull boxes, and
    no rerun request.
  * The PDF has 20 pages, and its extracted text has no "??" and is identical to that of the working-tree `main.pdf`.
  * PDF metadata: Author "Curated by Paata Ivanisvili"; the title is unchanged.
* **Author.** The author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 47) and pdfauthor (line 6)
  are unchanged.
* **Acknowledgment.** It reads exactly "This work was done with Grok Bot and Cursor agents." (line 650), once in the
  source and once in the PDF text.
* **Other names, e-mails, affiliations.** The source and the PDF text contain no other company or AI-product name, no
  e-mail address and no affiliation. The only "@" signs are in three table column specifications. The software names
  in §5.5 and §11 are kept, per the ruling.
* **R1 applied.** A copy with R1 applied, built the same way in another fresh directory, has 20 pages and a clean log.

### Required change

**R1 (line 418).** The blind reconstruction tested random rational squares in exact arithmetic for both certificates.
The old text occurs exactly once.

Old:
```
and with rational corners in exact arithmetic (hostile audit, and the blind reconstruction for inside squares).
```
New:
```
and with rational corners in exact arithmetic (hostile audit and blind reconstruction).
```

### Optional

* **O1 (line 425).** This avoids reusing the letter of the inside certificate.

  Old:
  ```
  Apply Lemma~\ref{lem:lsa}(b) to $w=f$, respectively $w=F$, with $\eps$ so small that $\int f/|(V_*)_\eps|>C$, respectively $\int F/|S_\eps|>C$; the function $g=w*\varphi_\eps$ has the required property.
  ```
  New:
  ```
  Apply Lemma~\ref{lem:lsa}(b) with $f$, respectively $F$, in place of $w$, and with $\eps$ so small that $\int f/|(V_*)_\eps|>C$, respectively $\int F/|S_\eps|>C$; the function $g=f*\varphi_\eps$, respectively $g=F*\varphi_\eps$, has the required property.
  ```

### Files added in `code_audit1_v2/`

| file | purpose |
|---|---|
| `confirm_r1.py`, `confirm_r1_output.txt` | the checks of this section |

## Confirmation round (version 2, revision 2)

**Verdict: PASS.** Revision 2 makes exactly the four announced changes, and all four are correct. My R1 is applied
verbatim, so nothing remains from my revision-1 confirmation. The build is clean and the formalities are unchanged.
Nothing further is needed in `main.tex`.

### Files and method

* **Checked files.**
  * `main.tex`: md5 `512dbe8c52cf0969084da84646d5708d`, 686 lines, the same file as in commit `6e0ffdaa`.
  * Working-tree `main.pdf`: md5 `c9ec21589c64c185f46244be63cfee68`, 20 pages.

  Both match the task and `STATUS.md`. I checked them at the start and again before writing this section.
* **Comparison with revision 1.** I compared the file with revision 1 (commit `aee23b5f`, md5
  `e354fdc7669151708dfc4f93cdf39143`) line by line and word by word.
  * Only lines 418 and 425 differ.
  * Applying the four announced old/new pairs to revision 1 reproduces revision 2 byte for byte, so there is no other
    change.
  * The "four lines" of `STATUS.md` are four changes on these two source lines.
* **Other files.** Besides `main.tex`, only `STATUS.md`, the audit reports and the audit scratch folders changed
  between the two commits. `code/` and the certificate files are unchanged.
* **Reading.** I read the top section of `STATUS.md` and the confirmation section of `AUDIT_paper_2_v2.md`, for the
  exact texts of its R1 and O1. I did not read `code_audit2_v2/`.
* **Script.** The new script `code_audit1_v2/confirm_r2.py` (output `confirm_r2_output.txt`) checks:
  * the md5s;
  * the changed lines;
  * each of the four pairs, and that applying them reproduces revision 2;
  * the marker counts;
  * the legend;
  * the quoted lines of the second-pass reports.

  Its arguments are the revision-1 source and the output path. All checks pass.
* **Version control and protected files.** No version-control writes. `main.tex`, `main.pdf` and `STATUS.md` were not
  modified.

### The four changes

| # | line | change | source | status |
|---|---|---|---|---|
| 1 | 418 | "(hostile audit and blind reconstruction)" | my R1, verbatim | correct |
| 2 | 418 | marker of the supremum clause ‡ → ∗ | the other audit's R1, verbatim | correct (below) |
| 3 | 425 | "Let $1\le C<1+1.454\cdot10^{-5}$" | the other audit's O1, verbatim | correct (below) |
| 4 | 425 | "with $f$, respectively $F$, in place of $w$, … $g=f*\varphi_\eps$, respectively $g=F*\varphi_\eps$" | my O1, verbatim | correct |

**Change 2: the marker.** The legend on line 204 reserves ∗ for statements checked by the blind reconstruction of the
relevant pass only, ‡ for statements new in this write-up, and no mark for statements established by both. ∗ is right
for this sentence.
* **The blind reconstruction states it.** Lines 87–88 of `blind_reconstruction_B.md`, for the inside certificate:
  "The supremum 0 is approached only by squares shrinking to a point". Lines 184–185, for both certificates: "For both
  stored certificates the overall supremum over admissible squares is 0 and is not attained by any nondegenerate
  square", with the boundary-cell bound and the maxima over sides at least 1 as reasons.
* **It also checks it.** Its stored output gives the maximum 1048575/1048576 on the 524 boundary cells of each
  certificate.
* **The hostile audit does not state it.** Its note i3 only attributes the construction's computed value 0 to the
  degenerate square, and its report uses neither "supremum" nor "shrink".

This corrects my revision-1 remark that the crossing half of the statement was not in the record: lines 184–185 cover
both certificates. After the change:
* The sentence carries ∗ twice in a row; the following clause, on the boundary cells, is also ∗. The two marks are
  consistent.
* ‡ now occurs 10 times (11 before) and ∗ 7 times (6 before).
* No other passage lists or counts the ‡ statements. The sentence added to line 204 in revision 1 concerns only
  Theorems C and D.

**Changes 3 and 4: the proof of Theorem C(d).** It now reads: "Let $1\le C<1+1.454\cdot10^{-5}$. … Apply
Lemma~\ref{lem:lsa}(b) with $f$, respectively $F$, in place of $w$, and with $\eps$ so small that
$\int f/|(V_*)_\eps|>C$, respectively $\int F/|S_\eps|>C$; the function $g=f*\varphi_\eps$, respectively
$g=F*\varphi_\eps$, has the required property." This is correct.
* For n = 2, ∫f/|V_*| = 1 + 1.45412·10⁻⁵ > C.
* For n ≥ 3, ∫F/|S| ≥ 1 + (1 − 256/L)^{n−2}·1.4541·10⁻⁵ > C for large integer L.
* f and F are crossing certificates with integral above |V|, as Lemma 5.3(b) requires.
* Since C ≥ 1, the choice of ε gives |V_ε| < ∫f, respectively |S_ε| < ∫F, which is the lemma's other hypothesis. The
  lemma then gives ∫_{Mg>1} g > C|{Mg>1}| ≥ |{Mg>1}| > 0.
* The case C = 1 is the first statement of (d), and every C < 1 follows from it.

### Build and formalities

* **Build.** `main.tex` alone was compiled four times in a fresh directory under `/tmp`, in non-stop mode with halt on
  error. All four passes exit with status 0.
  * The final log has no warnings, no undefined or multiply defined references, no overfull or underfull boxes, and no
    rerun request.
  * The PDF has 20 pages, and its extracted text has no "??" and is identical to that of the working-tree `main.pdf`.
  * The new wordings of lines 418 and 425 appear in the text as intended.
  * PDF metadata: Author "Curated by Paata Ivanisvili"; the title is unchanged.
* **Author.** The author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 47) and pdfauthor are
  unchanged.
* **Acknowledgment.** It reads exactly "This work was done with Grok Bot and Cursor agents.", once in the source and
  once in the PDF text.
* **Other names, e-mails, affiliations.** The source and the PDF text contain no other company or AI-product name, no
  e-mail address and no affiliation command. The "@" signs occur only in the column specifications on lines 457, 474
  and 572.

### Remaining changes

None in the paper. Two sentences of `STATUS.md` are now out of date, for the coordinator (no effect on the paper):
* The revision-1 section says "The only new statement is the ‡ sentence on the supremum of Φ". After change 2 that
  sentence carries ∗, as the other audit also notes.
* "Exactly four lines changed" means four changes on two lines.

### Files added in `code_audit1_v2/`

| file | purpose |
|---|---|
| `confirm_r2.py`, `confirm_r2_output.txt` | the checks of this section |
