# Hostile audit B — constructor B (second pass), uncentered-maximal-dimension (N029)

Curated by Paata Ivanisvili.

**Status: FINAL (2026-12-10).**
- Audited: `constructor_B.md` (485 lines, dated 2026-12-09) and `code_B/`.
- Context read: `NOTE.md`, `AUDIT.md`, `audit_hostile_A.md`, `constructor_A.md` §3 and §7, Paper 93 (`paper/uncentered-maximal-dimension/main.tex`, the FPL definition and Problem).
- Not read: `blind_statements_B.md` and the blind reconstructions.
- Scratch code and outputs: `code_hostile_B/`.

## 0. Bottom line

- **The main claim stands.** \((\mathrm{FPL}_{2,1})\) is false. The voxel set \(V_*=[0,128]^2\) minus the two open unit holes \((55,56)\times(63,64)\) and \((72,73)\times(63,64)\) is not 1-coverable.
- **Independent confirmation.** My exact checker, written from the definitions and sharing no code with `code_B/`, finds zero violations for both shipped certificates. It reproduces the exact sums. Mutation tests show that it and the constructor's verifier detect violations of size \(10^{-8}\).
- **Two proofs of Theorem B5.** There are two independent routes:
  - the inside certificate plus Lemmas B1 and B2;
  - the crossing certificate plus three lines of weak duality, with no compactness argument at all.

  The second route gives the explicit statement: every fractional cover of \(V_*\) by cubes \(\not\subset{\rm int}\,V_*\) has mass \(\ge|V_*|+0.2382\). So \(V_*\) violates \((\mathrm{FPL}_C)\) for every \(C<1+1.454\cdot10^{-5}\).
- **No FATAL or SERIOUS finding.** There are 10 MINOR findings, each with an exact fix below. They concern the measure class in B1/B7, a truncation step in B9, a prism threshold in B6 that is 0.012% too small, wording in B3, a continuity remark, the comparisons in B12, and novelty labels.
- **Overall verdict: VALID WITH FIXES.** All fixes are minor and fully specified.

## 1. Verdict table

| Claim (`constructor_B.md`) | Verdict | Notes |
|---|---|---|
| Definitions, §1: C-coverable, \(\mathcal Q_{cr}\), \(\mathcal Q_{in}\) | VALID | \(\tau({\rm int}\,V)\le C\) is exactly Paper 93's definition: cubes \(Q_i\not\subset{\rm int}\,V\), \(\sum\lambda_i1_{Q_i}\ge1\) a.e. on \(V\), mass \(\le(C+\eta)\lvert V\rvert\) for all \(\eta>0\). It uses \(\lvert\partial V\rvert=0\). It matches `AUDIT.md`. Measure class: m2. |
| Lemma B1 (crossing cubes useless in the limit) | VALID WITH FIXES | m2, m3, m4 |
| Lemma B2 (certificates, weak duality) | VALID | — |
| Lemma B3 (finite exact check) | VALID WITH FIXES | Re-proved; the fix is wording only (m5). |
| Lemma B4 (cell-averaged relaxation) | VALID | Only weak duality is used; the strong-duality sentence is unproved but unused (i4). |
| Theorem B5 (\((\mathrm{FPL}_{2,1})\) false; inside certificate) | **VALID** | Rerun, independent exact re-implementation, mutations, random real squares (§3). |
| §3.5 crossing certificate | **VALID** | Same checks. |
| Lemma B6 (tensorization) | VALID WITH FIXES | m1 (threshold for R) |
| Lemma B7 (slicing; polycube ball) | VALID WITH FIXES | m6 |
| Lemma B8 (crossing certificate ⟹ LSA\(_1\) fails) | VALID | Add the continuity remark (m8). |
| Lemma B9 (crossing certificates exist) | VALID WITH FIXES | m7. Not load-bearing after §3.5. |
| Corollary B10 (LSA\(_1\) fails for all \(n\ge2\); \(C_{\rm LSA}\) non-decreasing in \(n\)) | VALID | Crossing threshold for R correct as stated (§3.6). |
| Corollary B11 (restricted constant 1 fails for \(t\in(0,3/4]\); \(C_n(\lambda)<1/\lambda\)) | VALID | All constants rechecked exactly (§3.6). |
| Proposition B12 (\((\mathrm{FPL}_{n,2^{n/2}})\), LSA\(_{2^{n/2}}\), local version, comparisons) | VALID | Comparisons need context (m9); labels (m10). |
| Consistency with the first pass | CONSISTENT | §4. The conjectured sharp value is **not** refuted, as B says. |

## 2. Findings by severity

### FATAL
None.

### SERIOUS
None.

### MINOR

**m1. Lemma B6: the stated prism threshold is slightly too small (lines 167–168).**
- B writes "any \(R>256(n-2)/(1.757\cdot10^{-4})\approx1.46\cdot10^6(n-2)\) works".
- Exact data: \(\delta=\int w/\lvert V_*\rvert-1=1.7570998\cdot10^{-4}\). For \(n=3\) the condition \((1+\delta)(1-256/R)>1\) needs \(R>256(1+\delta)/\delta=1457202.26\).
- The stated threshold is 1457029.03. So, e.g., \(R=1457100\) satisfies B's condition, but \((1+\delta)(1-256/R)<1\).
- The same failure occurs for \(n=4,5,10\) (`numbers_check.out`).
- Not affected:
  - the Summary's \(R>1.5\cdot10^6(n-2)\);
  - the crossing threshold \(256(n-2)/(1.454\cdot10^{-5})\) in Cor. B10. There, rounding \(\delta_{cr}=1.4541176\cdot10^{-5}\) down to \(1.454\cdot10^{-5}\) more than compensates for every \(n\), by Bernoulli: \((1+\delta_{cr})(1-1.454\cdot10^{-5})>1\).
- *Fix:* replace the sentence by "any \(R>256(n-2)(1+\delta)/\delta\), \(\delta=1.7571\cdot10^{-4}\), works by Bernoulli's inequality, e.g. \(R\ge1.5\cdot10^6(n-2)\)".

**m2. Lemma B1 and §1: the limit measure need not be finite (lines 77, 79, 86, 98).**
- In B1 step 4, \(\mu=\lvert Q\rvert^{-1}\nu\) on non-degenerate cubes. Here \(\nu\) is finite, but \(\lvert Q\rvert^{-1}\) is unbounded near side 0. So \(\mu\) can have infinite total mass, though it is σ-finite with \(\int\lvert Q\rvert\,d\mu\le\nu(K)<\infty\).
- The statement "there is a finite measure \(\mu\) on \(\mathcal Q_{in}(U)\)" is therefore not justified, and \(\tau^\mu_{in}\) is defined with finite measures only.
- *Fix:* in §1, define \(\tau^\mu_{cr}\) and \(\tau^\mu_{in}\) as infima over Borel measures \(\mu\) on the cube family with \(\int\lvert Q\rvert\,d\mu(Q)<\infty\) (σ-finite allowed). In B1, replace "finite measure" by "Borel measure with \(\int\lvert Q\rvert\,d\mu\le\lvert U\rvert\)".
- Nothing else changes:
  - B2 uses Tonelli, valid for σ-finite measures;
  - \(1\le\tau^\mu_{cr}\le\min(\tau,\tau^\mu_{in})\) still holds;
  - the Paper's countable families are now covered too.

**m3. Lemma B1 step 4 uses the untruncated coverage (lines 96–98).**
- After step 2 drops the large cubes, the coverage is \(\mathrm{cov}'_j\le\mathrm{cov}_j\), and \(\mathrm{cov}'_j\ge1\) can fail. So "\(\int_U\varphi\le\int_U\varphi\,\mathrm{cov}_j\)" does not literally apply to the measures whose limit is taken.
- *Fix:* replace the inequality chain by: \(\int_U\lvert\mathrm{cov}'_j-1\rvert\le\int_U(\mathrm{cov}_j-1)+\int(\mathrm{cov}_j-\mathrm{cov}'_j)\to0\), hence \(\int_U\varphi\,\mathrm{cov}'_j\to\int_U\varphi\) for every bounded \(\varphi\).

**m4. Lemma B1 step 5: the role of \(\lvert\partial U\rvert=0\) is misplaced (lines 99–100).**
- The argument needs only two facts:
  - \(g(Q)=\lvert{\rm int}\,Q\setminus\bar U\rvert/\lvert Q\rvert\) is lower semicontinuous on \(K\);
  - \(\lvert{\rm int}\,Q\setminus\bar U\rvert\le\lvert Q\setminus U\rvert\).

  Then \(\int g\,d\nu\le\liminf\int\lvert Q\setminus U\rvert\,d\mu_j=0\), so \({\rm int}\,Q\setminus\bar U\) is an open null set, hence empty. Therefore \(Q\subset\bar U\), and since \(Q\not\subset U\), \(Q\cap\partial U\neq\emptyset\).
- The parenthetical "equals \(\lvert Q\setminus U\rvert/\lvert Q\rvert\) (\(\lvert\partial U\rvert=0\))" is true but unused.
- \(\lvert\partial U\rvert=0\) is actually used elsewhere:
  - to identify "a.e. on \(U\)" with "a.e. on \(V\)" and \(\lvert U\rvert\) with \(\lvert V\rvert\) in Paper 93's definition (B2's conclusion "V is not 1-coverable");
  - for the cost of the pushed-forward partition in B7 (m6);
  - in the mollification remark (m8).
- *Fix:* delete the parenthetical, and add one sentence in §1 listing these three uses.

**m5. Lemma B3(b): "the \((m+2)\times(m+2)\) block around it" is ambiguous (line 119).**
- The block that decides touching is one-sided. In oriented coordinates with the corner \(P\) at the low corner, it consists of the cells with indices \(P-1,\dots,P+m\) in each coordinate, i.e. the closed cells met by \([P,P+m+\theta]^2\) for \(\theta\in(0,1)\). For \(\theta=1\) the indices run over \(P-1,\dots,P+m+1\).
- `certify_dual.py` implements exactly this (padded indices \(p_0..p_0+m+1\)).
- My direct geometric test selects the same squares. The counts in the inside run agree exactly: 65528 open-\(\theta\), 130012 at \(\theta=1\), 64484 at \(\theta=0\) (`count_block_rule_inside.out` vs `exact_inside_L128.out`).
- *Fix:* replace "the (m+2)×(m+2) block around it" by "the \((m+2)\times(m+2)\) block of cells with indices \(P-1,\dots,P+m\) in each oriented coordinate (the closed cells met by the square)". In the next bullet, replace "the (m+3)×(m+3) block around it" by "the block with indices \(P-1,\dots,P+m+1\)".

**m6. Lemma B7: three omitted details (lines 171–176).**
- (i) Measure class as in m2.
- (ii) The pushed-forward measures must have finite cost for a.e. \(z_0\). This follows from Tonelli: \(\int\big(\int_{Q\text{ meets }z_0}s^{n-1}\,d\mu\big)dz_0=\int\lvert Q\rvert\,d\mu<\infty\).
- (iii) The pushed-forward measure has cost exactly \(\lvert V\rvert\), because its cubes lie in \(\bar V\) and \(\lvert\partial V\rvert=0\).
- The two facts used tacitly are \(\bar S\cap(\mathbb R^{n-1}\times(a,b))=\bar V\times(a,b)\) and \(\partial S\cap(\mathbb R^{n-1}\times(a,b))=\partial V\times(a,b)\).
- *Fix:* add (i)–(iii) and the two identities in one short paragraph after the proof.
- The polycube application is correct: \(b-a=385>2d=256\), and the top slab turns the tunnels into wells, giving a ball.

**m7. Lemma B9 step 3: the B1 limit argument needs a truncation of large cubes (line 198).**
- B1 kills large cubes using cost \(\to\lvert U\rvert\). In B9 the costs only satisfy \(\mathrm{val}(P_j)\le L\) with \(L>\lvert U\rvert\), so large cubes can carry mass and escape to infinity.
- *Fix (complete):* fix \(S\) and write \(\mu_j^{>S}\) for \(\mu_j\) restricted to cubes of side \(>S\). For \(\varphi\in C_c(U)\), \(\varphi\ge0\), these cubes contribute to \(\int_U\varphi\,\mathrm{cov}_j\) at most
  \[\int\Big(\int_Q\varphi\Big)\,d\mu_j^{>S}(Q)\le\lVert\varphi\rVert_{L^1}\,\mu_j^{>S}(\text{all cubes})\le\lVert\varphi\rVert_{L^1}\,\frac{L+1}{S^n}.\] Take weak-* limits of the rest, as in B1:
  - degenerate limits lie in \(\mathbb R^n\setminus U\), where \(\varphi=0\);
  - the cell-averaged coverage gives \(\int_U\varphi\,\mathrm{cov}_j\ge\sum_c\min_c\varphi\,\lvert c\rvert\to\int\varphi\).

  The result is a measure \(\mu^S\) on \(\mathcal Q_{cr}(U)\) with \(\mathrm{cov}_{\mu^S}\ge1-(L+1)/S^n\) a.e. on \(U\) and cost \(\le L\). Rescale and let \(S\to\infty\). This gives \(\liminf_j\mathrm{val}(P_j)\ge\tau^\mu_{cr}(U)\lvert U\rvert\).
- Steps 1–2 are fine:
  - \(A_j\) is compact: small cubes realise the degenerate limits by local conicity, and far cubes realise the limit 0;
  - the polar of \(\mathrm{conv}(A_j)-\mathbb R^N_+\) is \(\{w\ge0:a\cdot w\le1\ \forall a\in A_j\}\), which is compact, so the maximum is attained.

**m8. Lemma B8 and Cor. B10: the counterexample is a step function.**
- If the target class is continuous \(f\) with compact support, as in Paper 93's Theorem B(i), add the remark below.
- Let \(f_\varepsilon=f*\phi_\varepsilon\) with \(\mathrm{supp}\,\phi_\varepsilon\subset[-\varepsilon,\varepsilon]^n\). Any cube containing a point at \(\ell^\infty\)-distance \(\ge\varepsilon\) from \(U\) satisfies \(\int_Qf_\varepsilon\le\lvert Q\rvert\). Hence \(\{Mf_\varepsilon>1\}\subset U+(-\varepsilon,\varepsilon)^n\).
- Then \(\int_{Mf_\varepsilon>1}f_\varepsilon-\lvert\{Mf_\varepsilon>1\}\rvert\ge\int f-\lvert U+(-\varepsilon,\varepsilon)^n\rvert\to\int f-\lvert U\rvert>0\) as \(\varepsilon\to0\), using \(\lvert\partial U\rvert=0\).
- *Fix:* add these three sentences after B8.

**m9. Proposition B12: the comparisons need context (lines 404–413).**
- (a) Lerner's \(B_n\) in \(C_n(\lambda)\ge1+(1-\lambda)/(B_n\lambda)\) is the overlap constant of the covering lemma used in his proof. It is not a priori \(\ge2^n\). B's comparison is correctly conditional ("If \(B_n\ge2^n\)"); keep it so.
- For IJN the claim \(B(n)\ge2^n\) is right. IJN's \(B(n)\) is the Besicovitch overlap constant for cubes, and the \(2^n\) closed cubes of radius 1 centred at \((\pm1,\dots,\pm1)\) each contain only their own centre and all share the origin.
- (b) In the plane, positivity of \(\varepsilon^*_{\rm cube}(2,p,1)\) for **all** \(p\) is already known qualitatively. Zbarsky (J. Geom. Anal. 31 (2021)) proves the centred inequality in the plane, and \(M_{\rm cube}\ge M_0\) (`NOTE.md`, `constructor_A.md` 7.1).
- *Fix:* after "in the plane, \(c_{\rm cube}(2,p)\ge p/(2(p-1))\)", add: "positivity for all \(p\) is known from the planar centred inequality (Zbarsky 2021) since \(M_{\rm cube}\ge M_0\); the new content is the explicit constant".

**m10. Novelty labels in §8 are inconsistent (lines 460–471).**
- B8 and B9 are labelled NEW, but the same section labels the duality "certificate ⟺ level-set counterexample" KNOWN IN SUBSTANCE.
- *Fix:* label B2, B8 and B9 KNOWN IN SUBSTANCE (weak LP duality, bipolar theorem). Label B1, B3 and B6 "new in this form; routine methods". Keep the real results (Thm B5, Cor. B10, Cor. B11, Prop. B12) as NEW AS FAR AS WE CAN TELL. See §5.

### INFORMATIONAL (no change needed)

- **i1. Shorter dependency chain.** Theorem B5 can be stated primarily through the crossing certificate. For any cover by cubes \(Q_i\not\subset{\rm int}\,V_*\) with \(\sum\lambda_i1_{Q_i}\ge1\) a.e. on \(V_*\):
  \[\sum\lambda_i\lvert Q_i\rvert\ge\sum\lambda_i\int_{Q_i}f\ge\int f=\lvert V_*\rvert+0.2382.\]
  This makes Lemma B1 necessary only for the larger inside margin and for B7.
- **i2. Early return in the constructor's verifier.** `max_violation_int` returns at the first violation. So for an *invalid* input, its reported "worst" is the worst value seen so far, not the global maximum.

  Mutation (56,63) of the crossing certificate:

  | | Violations found | Reported worst |
  |---|---|---|
  | Constructor's verifier | stops at the first, orientation (+1,+1) | \(3.2394\cdot10^{-8}\) |
  | My checker | 2: \(3.2394\cdot10^{-8}\) at orientation (+1,+1), \(4.7517\cdot10^{-8}\) at orientation (+1,−1) | \(4.7517\cdot10^{-8}\) |

  For valid inputs the scan always completes, so this is harmless.
- **i3. Degenerate square.** The constructor's `worst_scaled = 0.0` comes from the degenerate square (\(m=0,\theta=0\)). Over genuine squares, the tightest constraints are \(-865589/1051117748224\approx-8.2\cdot10^{-7}\) (inside) and \(-24797/50385125376\approx-4.9\cdot10^{-7}\) (crossing). That is about one rounding unit \(2^{-20}\), as expected for rounded-down optimal dual solutions.
- **i4. Lemma B4.** The sentence "Its dual is maximise \(\sum w\) over cell-constant inside certificates" asserts strong duality for a semi-infinite LP. This is not proved, but it is not used: B5 needs only weak duality.
- **i5. Consistency with boxes.** \((\mathrm{FPL}_1)\) holds for boxes of arbitrary shape, so the crossing certificate must violate the box condition. It does. The strip \([50,55]\times[63,64]\) ends at the left hole and has average \(f\) equal to 1.1164 (`rectangle_consistency_cross.out`). Also, 83 grid lines have \(\int_{\rm line}f>\lvert{\rm line}\cap V_*\rvert\). Hence the obstruction is specific to squares, as it must be.

## 3. Independent checks

### 3.1 The constructor's verifier, rerun
Run with `nice -n 10`, single-threaded, and without writing bytecode into `code_B/`.

| | Inside | Crossing |
|---|---|---|
| Output | `rerun_verify_inside_L128.out` | `rerun_verify_cross_L128.out` |
| Valid | yes, `all_constraints_exact: true` | yes |
| Sum | \(\int w=8590395169/524288\) | \(\int f=17178021817/1048576\) |
| Margin | 2.878480911 | 0.238213539 |
| Time | 0.41 s | 5.7 s |

I also read `certify_dual.py` and `verify_certificate.py` line by line:
- int64 magnitudes stay below \(1.7\cdot10^{17}\), far from \(9.2\cdot10^{18}\);
- the floating-point vertex test has a relative margin \(10^{-9}\), far above the rounding error of about \(10^{-16}\), and falls back to exact integers when undecided;
- the `break` (inside mode) and the `continue` (no \(\theta=1\) admissible square, which implies none in the open interval either) are safe;
- crossing mode pads with 130 non-V cells on each side, and sides \(\ge128\) are trivial since \(\int f<128^2\).

### 3.2 My exact checker (`code_hostile_B/exact_check.py`)
Design, independent of `code_B/`:
- its own parser of the shipped text files, with \(w=w_{\rm int}\,2^E/(2^K T)\);
- pure Python integers and fractions, with no imports from `code_B/`.

Method:
- *Geometry.* Admissibility is decided directly from the definitions, in doubled coordinates, at \(\theta=1/2\) (admissibility is constant on \(\theta\in(0,1)\)), \(\theta=1\) and \(\theta=0\). The constructor's block rule is not used. The tests are:
  - \(Q\subset V_*\) iff \(Q\subset[0,128]^2\) and \(Q\) misses each open hole;
  - \(Q\not\subset{\rm int}\,V_*\) iff \(Q\) meets the complement of the open box or a closed hole.
- *Quadratic in \(\theta\).* The coefficients come from its own prefix sums. They were checked against brute-force cell-overlap sums at 400 random rational \(\theta\) in each run.
- *Exact maximum over \(\theta\).* The checker evaluates both endpoints and, when \(C<0\) and \(0<B<-2C\), the vertex value \((4AC-B^2)/(4C)\), all exactly.
- *Coverage.*
  - Inside mode: all four orientations, every lattice corner in \([-2,131)^2\), every \(m\).
  - Crossing mode: every \(m<128\) and every corner whose square meets the closed box. Sides \(\ge128\) are trivial since \(\int f<128^2\).

Results:

| | Inside L128 | Crossing L128 |
|---|---|---|
| Output | `exact_inside_L128.out` | `exact_cross_L128.out` |
| Violations | **0** | **0** |
| Lattice-corner families | 2063876 | 19869440 |
| Admissible: open \(\theta\) / \(\theta=1\) / \(\theta=0\) | 65528 / 130012 / 64484 | 17941848 / 18006332 / 17938732 |
| Vertex tests | 7313 | 75351 |
| Exact sum | \(8590395169/524288\) (margin 2.8785) | \(17178021817/1048576\) (margin 0.2382) |
| Largest \(\int_Qw-\lvert Q\rvert\) over genuine squares | \(-865589/1051117748224\approx-8.23\cdot10^{-7}\), corner (72,64), \(m=1\), vertex \(\theta=125365/501212\) | \(-24797/50385125376\approx-4.92\cdot10^{-7}\), corner (55,64), orientation (−1,−1), \(m=1\), vertex \(\theta=17600/48051\) |
| \(\max w\) | 4.6858 | 1.3323 |
| Time | 5.1 s | 118 s |

Unit tests (`test_exact_check.py`, `test_exact_check.out`): **ALL UNIT TESTS PASSED**.
- \(w\equiv1\) gives 0 violations, in both inside and crossing modes.
- Bumps are caught: 73 violations inside, 95 crossing next to a hole, 54 inside next to a hole.
- A non-integer-side violation of size 0.625 agrees with brute force.

### 3.3 Block rule versus direct geometry
`count_block_rule.py` re-implements Lemma B3(b)'s block rule as B states it. On \(V_*\) it gives exactly the counts of the direct geometric test (65528 / 130012 / 64484).

### 3.4 Mutation tests (`mutation_and_random.py`)
Each mutation adds integer units of \(2^{-20}\) to one cell. Both checkers were run on each.

| Certificate | Mutation | My checker | Constructor's verifier |
|---|---|---|---|
| Inside | +1 at (72,64) | 1 violation, vertex-only, \(1.3018046763\cdot10^{-7}\) | invalid, \(1.3018046763\cdot10^{-7}\) |
| Inside | +3 at (73,65) | valid (\(-6.4\cdot10^{-7}\)) | valid |
| Inside | \(+2^{20}\) at (0,0) | 426 violations (0.99999905) | invalid (0.99999905) |
| Crossing | +1 at (56,63), next to a hole | 2 violations (\(3.24\cdot10^{-8}\), \(4.75\cdot10^{-8}\)) | invalid (\(3.24\cdot10^{-8}\), early exit, i2) |
| Crossing | +1 at (72,64) | valid (\(-1.7\cdot10^{-7}\)) | valid |
| Crossing | +1 at (64,64) | valid | valid |

The two checkers agree on every case, including a violation that occurs only at an interior vertex of the quadratic in \(\theta\).

### 3.5 Random real squares (no lattice-corner restriction)
Squares were placed in edge contact with a hole, corner-to-corner with a hole, at the outer boundary (sticking out in crossing mode), and arbitrarily.

| | Floating point | Exact rationals (denominator up to \(10^9\)) |
|---|---|---|
| Inside | 400000 samples, 281628 admissible, max \(\int_Qw-\lvert Q\rvert=-7.7\cdot10^{-17}\) | 4000 samples, 2810 admissible, max \(-7.7\cdot10^{-11}\) (sign −1) |
| Crossing | 400000 admissible, max \(-1.5\cdot10^{-14}\) | 4000 admissible, max \(-1.8\cdot10^{-9}\) |

These tests check Lemma B3(a) in practice as well.

### 3.6 Constants (`numbers_check.py`, `numbers_check.out`)
- Margins: \(\delta_{in}=1.7570998\cdot10^{-4}\), \(\delta_{cr}=1.4541176\cdot10^{-5}\).
- B6, inside route: the stated threshold fails (m1). The Summary's \(1.5\cdot10^6(n-2)\) works.
- B10, crossing route: the stated threshold works for all \(n\).
- B11:
  - \(s_0=6.063\cdot10^{-7}<7\cdot10^{-7}\);
  - \(\rho_c\le0.75\cdot1.3324/(1+10^{-6})=0.99930\), using the certificate's \(\max f=1.33233\);
  - removed layer area \(\le520s_0+8s_0^2=3.15\cdot10^{-4}<4\cdot10^{-4}\);
  - \(\lvert E\rvert\ge12286.66606>t\lvert V_*\rvert=12286.5\), margin 0.166.
- The stripe estimate \(\lvert R\cap E_0\rvert\le\rho_c\lvert R\rvert+(\delta/4)\,\mathrm{height}(R)\) holds because the periodic discrepancy lies in \([0,\rho(1-\rho)\delta]\).
- Since \(\max f=1.33233\), the construction works only for \(t\le0.7505\). B claims only \(t\le3/4\), which is correct.

## 4. Proof checks and consistency

### 4.1 Lemma B3, item by item
- (a) Bilinearity: \(\ell_i(a)=\lvert[a,a+s]\cap[i,i+1]\rvert\) has breakpoints \(\{i-s,\,i+1-s,\,i,\,i+1\}\).
- (a) Inclusion: \(Q\subset V\) iff \(Q\) misses the open non-V cells. This holds because a closed square of positive side meeting \(\mathbb R^2\setminus V\) meets the interior of a non-V cell. Equivalently, \((a,b)\) avoids the open rectangles \((c_x-s,c_x+1)\times(c_y-s,c_y+1)\).
- (a) Touching: "meets the closed cell \(c\)" is the closed rectangle \([c_x-s,c_x+1]\times[c_y-s,c_y+1]\). So both admissible sets are unions of closed faces, edges and vertices of the grid \((\mathbb Z\cup(\mathbb Z-s))^2\). Grid vertices are squares with a lattice corner in one of 4 orientations.
- (b) Formula: \(\int_Qw-s^2=(S_m-m^2)+\theta(\mathrm{col}_m+\mathrm{row}_m-2m)+\theta^2(w_{\rm corner}-1)\) is correct. Both checkers verify it, mine against brute force.
- Admissibility on \((0,1)\): the conditions are constant on the open interval. The endpoints inherit admissibility, and \(\theta=0\) of family \(m\) is \(\theta=1\) of family \(m-1\) with the same condition.
- Convex case: when \(C>0\), only the endpoints matter, and they are always checked.
- Coverage: sides \(<1\) are \(m=0\). Boundary squares, squares near holes and corner contacts are all lattice-corner configurations, and all orientations are enumerated.

### 4.2 Remaining lemmas
B1 (with m2–m4), B2, B6 (m1), B7 (m6), B8 (m8), B9 (m7), B11 and B12 were each re-derived line by line.

B12 in detail:
- every point of \(U\) lies in a maximal dense dyadic cube;
- \(d\ge\ell\) would make the parent cube \(\subset U\);
- the corner cube of side \(\ell+d\) lies in \(\hat P\cap U\), giving \((\ell+d)^n<\alpha2^n\ell^n\);
- the extension toward \(z\) gives \(Q_P\not\subset U\);
- the total is \(\max(1/\alpha,\alpha2^n)=2^{n/2}\);
- for voxel sets the maximal cubes have side \(\ge1\), so the family is finite: exactly Paper 93's \((\mathrm{FPL}_{n,2^{n/2}})\) with \(\eta=0\);
- the local version is also correct.

B10's monotonicity \(C_{\rm LSA}(n)\ge C_{\rm LSA}(n-1)\) holds via \(f\otimes1_{[0,R]}\). Cubes with average \(>t\) have side \(O(R^{1/n})=o(R)\).

### 4.3 Consistency with the verified first pass
- **No proved first-pass statement is contradicted.** The first pass proved the implication "\((\mathrm{FPL}_{n,C})\) ⟹ LSA\(_C\) ⟹ \(c_{\rm cube}(n,p)\ge p/((p-1)C)\)", with FPL left open, and the upper bound \(c\le p/(p-1)\).
- **What B changes.**
  - B refutes the hypothesis for \(C=1\), so Theorem B with \(C=1\) is vacuous.
  - B supplies \(C=2^{n/2}\) (B12), which gives an unconditional explicit bound.
  - Paper 93's Problem ("does \((\mathrm{FPL}_{n,1})\) hold? for \(n=2\)?") is answered **negatively** for every \(n\ge2\). Its third question, a constant \(C<p/(p-1)\) independent of \(n\), remains open.
  - The first-pass audit row "restricted inequality with constant 1: not found" is superseded by Cor. B11.
- **The first-pass numerics do not conflict.**
  - The first pass's two-hole tests were \((L,g)=(32,6),(32,12),(48,8),(48,16),(48,24),(64,16)\), all with single-voxel holes, and all partition exactly.
  - B's scan (`twohole_scan.jsonl`) shows exact lattice partitions at \((48,8),(64,16),(72,12),(80,16)\), and the first lattice excess at \((80,12)\) and \((96,16)\).
  - B's numerical thresholds (\(L\le6g\) when \(h/g\ge1/12\), \(L\le5g\) when \(h/g=1/16\)) cover five of the six first-pass sets. The sixth, \((48,24)\) with \(h/g=1/24\) and \(L/g=2\), is not in B's data, and nothing in B contradicts the first pass's exact partition there.
  - The largest first-pass two-hole set is \(64^2\); B's smallest certified counterexample is \(V(96,12,1)\).
- **The conjectured sharp value is not refuted.** \(\varepsilon^*_{\rm cube}(n,p,1)=(p/(p-1))^{1/p}-1\) still stands. B8 gives a failure at a single level \(t\), while the \(L^p\) bound integrates over all levels. B states this explicitly (§5 item 2) and labels its explanation [heuristic]. I agree; nothing in B's material decides the sharp value.
- **Comparisons with the literature are consistent.**
  - Lerner's lower bound \(1+(1-\lambda)/(B_n\lambda)<1/\lambda\) agrees with B11.
  - B12's \(1/(2^{n/2}\lambda)<1/\lambda\) agrees with B11.
  - At \(n=2\), \(\lambda=3/4\): \(\tfrac23\le C_2(3/4)<16382/12286.666=1.33331<4/3\).

## 5. Novelty

Searches done in this audit, in addition to those in B's §8, which I spot-checked:
- citing works of Trotter 1985;
- "fractional tiling / covering by squares touching the boundary", with Spillner 2006 (algorithmic, simply connected polyominoes);
- Bennett–Sharpley 1979, as recorded in Trotter;
- Lerner, arXiv 2601.19272 (2026), read: the definition of \(C_n(\lambda)\), Thm 1.1, and the remark that the classical bound is \(1/(2^n\lambda)\) and the behaviour as \(\lambda\to1^-\) "has not been investigated";
- arXiv 2608.10892 (one-dimensional, not about covers);
- the sharp Herz constant \(f^{**}\le D(Mf)^*\): Asekritova–Krugljak–Maligranda–Persson, Studia Math. 124 (1997), and Lorentz-space rearrangement papers, with no sharp constant for cubes in \(n\ge2\);
- the Stein reverse weak-type constant: Andersen–Young, Pacific J. Math. 112 (1984), which states the same \(2^{-n}\) factor; Aldaz 2011 (forward weak type); nothing better than \(2^{-n}\);
- Korenovskii, Mat. Zametki 77 (2005), and Korenovskyy–Lerner–Stokolos, Proc. AMS 133 (2005): the exact rising-sun decomposition holds for rectangles and fails for cubes, which is a different statement;
- "reverse weak type \(2^{n/2}\)": nothing.

| Claim | Label |
|---|---|
| Exact boundary-touching tilings fail (Trotter Thms 3, 6) | KNOWN |
| \((\mathrm{FPL}_1)\) for boxes; \(n=1\) | KNOWN (IJN 2016 Cor. 1; Trotter Thms 4–5; rising sun) |
| Thm B5: the *fractional* tiling lemma \((\mathrm{FPL}_{2,1})\) fails, with an explicit voxel set and an exact certificate; B6/B7: it fails in all \(n\ge2\) | NEW AS FAR AS WE CAN TELL |
| Cor. B10: LSA\(_1\) fails for the uncentered cube maximal function, \(n\ge2\) | NEW AS FAR AS WE CAN TELL |
| Cor. B11: \(\lvert\{M1_E>t\}\rvert\ge\lvert E\rvert/t\) fails for \(t\le3/4\), \(n\ge2\). Equivalently, Herz's inequality with \(D=1\) fails for indicators, and \(C_n(\lambda)<1/\lambda\) | NEW AS FAR AS WE CAN TELL |
| \(C_1(\lambda)=1/\lambda\) | KNOWN IN SUBSTANCE (rising sun lemma; not stated by Lerner) |
| Prop. B12: covering constant \(2^{n/2}\), LSA\(_{2^{n/2}}\), \(C_n(\lambda)\ge1/(2^{n/2}\lambda)\) | NEW AS FAR AS WE CAN TELL. Elementary, so possibly folklore; every source found states \(2^{-n}\). Planar positivity of \(\varepsilon^*_{\rm cube}\) is KNOWN qualitatively (Zbarsky 2021, via \(M_{\rm cube}\ge M_0\)). |
| B2, B8, B9 (certificate duality, bipolar existence) | KNOWN IN SUBSTANCE |
| B1, B3, B6 (compactness, vertex reduction, tensorization) | New in this form; routine methods |

## 6. Files in `code_hostile_B/`

| File | Content |
|---|---|
| `exact_check.py` | Independent exact checker |
| `test_exact_check.py`, `test_exact_check.out` | Unit tests |
| `exact_inside_L128.out`, `exact_cross_L128.out` | Full exact runs |
| `rerun_verify_inside_L128.out`, `rerun_verify_cross_L128.out` | The constructor's verifier, rerun |
| `mutation_and_random.py`, `mutrand_inside_L128.out`, `mutrand_cross_L128.out` | Mutation tests and random real squares |
| `count_block_rule.py`, `count_block_rule_inside.out` | B3(b) block rule versus direct geometry |
| `numbers_check.py`, `numbers_check.out` | Exact constants for B6, B10, B11 |
| `rectangle_consistency.py`, `rectangle_consistency_cross.out` | Box-condition consistency check (i5) |
