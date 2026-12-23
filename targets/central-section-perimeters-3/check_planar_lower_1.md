Curated by Paata Ivanisvili

# Check 1 of `PLANAR_LOWER.md`, Theorem PL (a) (N114, lower planar bound)

22 December 2026, **final version, 13:37 PT** (start 12:10 PT). Own programs: `code_check_PL1/`. The author's files were not changed.
Checked file: `PLANAR_LOWER.md`. I read the version cdf7f835bef0376a927fcd99375504a1 at 12:10 PT, and at 13:01 PT the complete text again in the version 0debe1657150233b28e2ae6dd9bc2867 (last edit of the author at 12:11 PT, the version named in `ERRATA_A4.md`, item 7). The verdict refers to the second one.

## 1. Verdict

| Claim | Verdict |
|---|---|
| **(P-lower) with −0.10** (enough for Theorem 10 with `certificate_56d.txt`): a(S) ≥ L₅₆(ρ₀) − 0.10 for all ρ₀ ∈ [0.56, M_*], S ∈ 𝒮(ρ₀), μ_* = 0.56 | **TRUE, proved again** with an own program in ball arithmetic (all 224 854 cells accepted; Sections 3–5) |
| **Theorem PL (a) as stated:** a(S) ≥ L₅₆(ρ₀) − 0.06 (the main line with `certificate_56c.txt` needs −0.08) | **TRUE, proved again** with the same program (all cells accepted; 477 of them only after one refinement; Section 5) |
| Sections 1–3 (bounds (a)–(d), Lemma 1, Proposition 2) | **VALID**, every step derived again. One case is not mentioned in the proof of Proposition 2; it is excluded in one line (Remark 1; also in `ERRATA_A4.md`, item 7) |
| Section 4 (rounding of the angles) | **VALID**; two sentences should be added for type (C) (Remarks 2 and 3). The program already contains what is needed |
| Section 5 (reduction to a finite computation) | **VALID** |
| Section 6 (rounding errors of the machine) | plausible (`run_lower.sh` uses no fast-math option), not checked operation by operation; my proof does not use it |
| Is the bound true with room? | yes: the smallest value of a(S) − L₅₆ that I found is −0.0123 (parallelogram, ρ₀ = 1.144). So the true room is about 0.088 for −0.10, 0.068 for −0.08 and 0.048 for −0.06 |

No theorem, lemma or number has to be changed. The text has three small omissions and one inexact sentence in a proof; each is repaired by one or two sentences (Remarks 1–4). The two proofs have the reduction (Sections 1–3) in common; the rounding argument, the grids, the error terms, the arithmetic and the programs are different. So the lower planar bound no longer depends on the double-precision program `code_PL/lower.cpp`, neither for the main line (`code_Q2/certificate_56c.txt`, which needs −0.08) nor for the variant (`certificate_56d.txt`, which needs −0.10).

## 2. The reduction (Sections 1–3 of the author), line by line

Everything below was derived on paper before the program of the author was opened.

- *Formula for a(S), (1.1).* ρ dr/sin r = (V×V′)du/z on an edge; the two ends give ρ₀ ln(z₁/2ρ₀), ρ₀ ln(z_k/2ρ₀). Correct.
- *(a)–(d).* (a) length ≤ 2πR in a disc; (b) class condition for the farthest point; β is increasing (cos α ≤ 1 ≤ (π/2b)cot(α/2)); (c) the strip |s − tz| ≤ ρ₀, the bound t_m (the disc of radius μ_* lies in S), and t ≥ −1 from R(cos r*+ sin r*) ≥ R ≥ ρ₀; (d) chord from −P to V*. Correct. The reduction to 0 ≤ r* ≤ π/2 by S = −S and s ↦ −s is correct.
- *Lemma 1.* 1, 3 and (2.1) also numerically for random triples, second derivatives included (deviation 2·10⁻³⁰). In 3 the case distinction is right: if the second summand is negative, Q ≤ P/z, then P ≤ 1/z; otherwise T ≥ 0, because the angles increase. 4: ℓ″ = −ℓ_aℓ_b/ℓ ≥ −ℓ/4. 5: correct, also in type (C), where V moves with −A₀.
- *Proposition 2.* Existence of a maximizer: compactness by (∗), (∗∗). Step 1: strict corners allow small moves in both directions; a corner on (∗∗) is the first corner, a corner on (∗) is the last one, and there −a″ = d_z·(positive)·Q > 0. Step 2: correct. Step 3: from F′ = 0, F″ ≤ 0 and Q ≤ P/z one gets (1+cos ω)z ≤ |d_z||e|, then sin θ₂ ≤ −cos θ₂, so θ₂ ≥ 3π/4 and (3.1). The three positions of U₂, Y relative to the axis s = 0 are complete; Y is not a circle vertex, not free (Step 1), so Y = −A₀, and with (∗) U₂ lies on the line. The reflected case is correct, too; there (∗) is not needed. Step 4: F_λ is convex in ζ on (0,∞) for the formula (1.1), also where the product P×V is negative; it is used that P satisfies (∗). The limit ζ → 0 is the arc U, P, −A₀.
- *Exceptional positions.* U₂ = −A₀ belongs to type (A); U₂ = A₀ only if V* = A₀; d_z = 0 is covered (the length is strictly convex); for r* = π/2 the condition at P is void because ρ₀ ≥ β′ by (d); V* is never in the interior of an edge, because |V*| is maximal.
- *The case that an edge lies on the line s = −ρ₀ − z.* If P is not on it, Step 1 excludes it. If P is on it, see Remark 1.

## 3. My version of the rounding (proof)

Notation as in `PLANAR_LOWER.md`. Nodes φ₀ = b₁ < … < φ_N = π − b₁, symmetric about π/2 (a node); δ = largest gap; δ_J = width of the interval J. *Cell:* ρ₀ ∈ [ρ⁻,ρ⁺], R ∈ [R⁻,R⁺], r* ∈ [r⁻,r⁺] = [φ_a,φ_{a+1}] or [0,b₁]; β′ = max(β(R⁻),μ_*), w₁ = r⁻+π/2, w₂ = r⁺+π/2, d = r⁺−r⁻ ≤ δ. In a cell with r⁻ ≥ b₁ I may also drop the condition at P; then only circle vertices occur (Proposition 2, Step 1). In the cell [0,b₁] the condition at P is always used (without it the arc could degenerate to the segment from A₀ to −A₀).

For a node p let ζ(p) be an upper bound of ζ_U for all positions of U in the two intervals at p, all w ∈ [w₁,w₂] and the whole cell; the same for "U = A₀ or a circle vertex with an angle < b₁". An arc of type (C) with r_U in the interval J with the ends p′, p″ is taken with ζ = min(ζ(p′),ζ(p″)) ≥ ζ_U; this is allowed by Proposition 2. Such an arc is still convex between A₀ and P.

**3.1 Vertices near the axis.** Remove the circle vertices with angles < b₁ or > π−b₁. As in the author's 4.1, −a increases. A removed path A₀,V₁,…,V_m has the length ≤ |A₀V₁|+Rb₁, |A₀V₁| ≤ Rb₁(1+t_m) by (∗∗), and by the triangle inequality the total length drops by at most twice the length of this path: ≤ 2Rb₁(2+t_m); near −A₀ by (∗) ≤ 6Rb₁. Together F_λ drops by at most 2λRb₁(5+t_m).

**3.2 Thinning.** In each interval J keep the first and the last circle vertex (and V*). The region becomes smaller, the length drops by at most ΣRδ_J³/24 ≤ Rπδ²/24.

**3.3 Moves.** For a vertex with angle r on an interval of length ≤ δ_J, F_λ″ ≥ −C implies F_λ(r) ≤ max(ends) + Cδ_J²/8. I move the vertices one after the other to an end of their node interval, or until two circle vertices meet (then they are one vertex). By Lemma 1.4 and (2.1), C = (λ/4)(ℓ₋+ℓ₊) + (terms (2.1)), ℓ_± the lengths of the two edges at the vertex.
- *Length terms.* Between circle vertices ℓ₋+ℓ₊ ≤ R(r₊−r₋). There are at most 2 (in one interval 3) moves for each J; the neighbours of a vertex in J lie in J or in the next occupied intervals, so every angle is counted for at most three intervals J, and the sum of all r₊−r₋ over the moves is at most 7π. This costs at most (7π/32)λRδ² ≤ 0.69 λRδ². The edges at ±A₀, P, V have the length ≤ 2R; at most 11 moves of their ends cost ≤ (11/16)λRδ² ≤ 0.69 λRδ². With 3.2 (0.14 λRδ²): **the total cost of all length terms is at most 2λRδ²**, a single number for every arc.
- *Terms (2.1).* They vanish between circle vertices, and at a circle vertex after P. For the first circle vertex the term is (R cos r−ρ₀)₊/sin²r with the numerator ≤ min(R⁺cos φ_lo−ρ⁻, t_mR⁺ sin φ_hi+R⁺(cos φ_lo−cos φ_hi)) on J = [φ_lo,φ_hi], by (∗∗) for the original position; for the last one the same with π−r and 1 in place of t_m; for the neighbour U before P: (R|cos r|−β′|cos w|)₊/sin²r; for P: (R|cos r_U|−β′|cos w|)₊/sin²w from the left, (β′|cos w|−ρ₀)₊/sin²w from −A₀ or V on the right.
  (2.1) needs increasing angles. The only exception that can occur is V = (ζ,−ρ₀−ζ) with P×V < 0 (ζ much larger than ζ_U). Then either the second summand of T₊ is negative, and the proof of (2.1) is unchanged, or T₊ ≥ −|P×V|/z_P = −(ζ(|cot w|−1)−ρ₀). The program adds this term for type (C).
  If the vertices of an interval are moved in the right order (first the middle one of three), each term is paid at most twice; the program adds twice their suprema.
- *No collisions with P.* If P is a vertex, it lies above the chord from U to −A₀. The radius of this chord at the angle w increases with r_U, so the admissible positions of U are bounded by a threshold; the program proves that all node intervals of admissible U lie before w₁ and those of admissible right neighbours after w₂. If it cannot prove this, it drops the condition at P in this cell. So P and its neighbours never exchange their order.
- *Type (C).* First treat the vertices in the interval of U, with P and ζ fixed, until U is at a node p. P is still at its original place, so (∗) holds for P, and F_λ is convex in ζ. Since ζ ≤ ζ(p), the value is at most the maximum of the one for ζ → 0 (type (B) with −A₀) and the one for ζ(p). Then move all other vertices, with ζ = ζ(p) fixed.

**3.4 Admitted node arcs.** A circle vertex at the node p comes from [φ_{p−1},φ_{p+1}]. By monotonicity of the chord radius X in both end angles, and since 1/X is concave in w ((1/X)″ = −1/X), it suffices to compare at the extreme positions and at w₁, w₂ (for the infimum of X with the factor 1−d²/8). An edge over w that ends at ±A₀ is tested with all positions of a removed vertex. Two circle vertices next to w that are rounded to the same node give an arc with a vertex there; it is included. An edge whose two ends come from the interval that contains w is always admitted.

**3.5 Corners.** For a fixed node arc F_λ is convex in R and in ρ₀ (Lemma 1.5), and L₅₆ is linear in ρ₀ on the cell. So λπ − costs − max F_λ ≥ L₅₆ − e has to be checked for one λ at the four corners only. ∎

## 4. My program

`pl_check.cpp`: C++ with Arb (FLINT 3), 128 bits. All sines, cosines, logarithms, roots, β(R), and the comparisons that decide which edges are admitted, are done in ball arithmetic; the results are converted to upper or lower bounds in double precision; the maxima over chains are sums of such bounds with the rounding mode "upward". (If the compiler moved an operation across the change of the rounding mode, the effect would be below 10⁻¹²; every accepted cell has a slack above 10⁻⁶.) Every table entry is tested to be finite. A cell counts as accepted only if one λ gives all four corners.

After the first version of this report I read the program once more against Section 3 and changed two points: the extra term for P×V < 0 was missing, and the condition at P could have been dropped in the cell [0,b₁]. Neither changes a result: the numbers of cells and the smallest slacks in the three output files for −0.10 are the same before and after the change.

## 5. Result

**Level −0.10** (`pl_check.cpp`, command `bash run.sh`):

| run | ρ₀ | width in ρ₀ | cells (ρ₀,R,r*) | empty | **not accepted** | smallest slack |
|---|---|---|---|---|---|---|
| `out/e10_low_0.txt` (half of the R-cells) | [0.56, 1.08] | 0.01 | 47 400 | 62 080 | **0** | 0.000003 |
| `out/e10_low_1.txt` (the other half) | [0.56, 1.08] | 0.01 | 45 185 | 58 583 | **0** | 0.000010 |
| `out/e10_high.txt` | [1.08, 1.2113637] ∋ M_* | 0.0025 | 132 269 | 56 822 | **0** | 0.000014 |

237 nodes, largest gap 0.026; b₁ = 10⁻⁴; 49 values of λ in [0.3, 5.2]; R-cells of width ≤ 0.02, finer where β(R) changes by more than 0.02. The breakpoints of ρ₀ contain the 33 nodes of `code_Q2/lower_target_56.txt`, the last one is 1.2113637 > M_*. "Smallest slack" belongs to the first λ that works, so it says nothing about the room.

**Level −0.06** (`pl_refine.cpp`, command `bash run06.sh`). This is the same program with a filter: a coarse run writes the cells that are not accepted to a file, and the next, finer run treats exactly the cells that meet them.

| run | ρ₀ | width in ρ₀ | largest gap of the nodes | cells | empty | **not accepted** | smallest slack |
|---|---|---|---|---|---|---|---|
| `out/e06_low.txt` | [0.56, 1.08] | 0.01 | 0.026 | 92 585 | 120 663 | **0** | 0.000010 |
| `out/e06_high1.txt` | [1.08, 1.2113637] | 0.0025 | 0.026 | 132 269 | 56 822 | 477, listed in `out/e06_high_left1.txt` | |
| `out/e06_high2.txt` | the 477 cells | 0.00125 | 0.018 | 1812 | 0 | **0** | 0.000163 |

The 477 cells all have R and ρ₀ in the same interval of width 0.0025, ρ₀ ≥ 1.135. That the 1812 finer cells cover them (except for the parts with R < ρ₀, which are impossible) was checked exactly from a list of these cells (`check_cover.py`).

## 6. Direct minimization (floating point)

`minimize.cpp`: symmetric polygons with up to 8 free vertices, penalty method, random starts, all conditions of the class (0.56 ≤ ρ_S ≤ M_*, β ≤ ρ_S(V^⊥) ≤ b); `parallelogram.py`: all parallelograms ±A₀, ±V.

| ρ₀ | 0.58 | 0.60 | 0.62 | 0.64 | 0.70 | 0.76 | 0.82 | 0.88 | 0.94 |
|---|---|---|---|---|---|---|---|---|---|
| min a | 1.0214 | 0.9317 | 0.8749 | 0.8154 | 0.6178 | 0.3858 | 0.1118 | −0.2140 | −0.5964 |
| min a − L₅₆ | 0.279 | 0.241 | 0.240 | 0.238 | 0.230 | 0.210 | 0.158 | 0.138 | 0.089 |

| ρ₀ | 1.00 | 1.06 | 1.10 | 1.12 | 1.13 | 1.14 | 1.144 | 1.15 | 1.16 | 1.18 | 1.20 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| min a | −1.0028 | −1.3325 | −1.5780 | −1.7076 | −1.7741 | −1.8418 | −1.8692 | −1.8922 | −1.9230 | −1.9939 | −2.0817 |
| min a − L₅₆ | 0.009 | 0.019 | 0.0015 | −0.0078 | −0.0087 | −0.0107 | **−0.0123** | 0.003 | 0.037 | 0.073 | 0.050 |

The values agree with `code_Q2/search_lower.out` up to 10⁻³, except ρ₀ = 0.58, 0.82, 0.88, 0.94, where that search is lower by 0.003–0.013 (0.1033 at 0.82, −0.2266 at 0.88, −0.5998 at 0.94). For ρ₀ ≥ 1 the best curve is a parallelogram; V = (1.0108, 0.5402) at ρ₀ = 1.144. At ρ₀ = 0.565 no admissible polygon was found. The bound is nearly attained only for ρ₀ ≈ 1.12–1.15.

## 7. The author's Sections 4–6 and his program

- *4.1.* The constant is (7+3t_m)Rb₁ + 2ρ₀b₁² ≤ 15.45 b₁ < 16 b₁ (t_m ≤ 1.9181, R ≤ M_*). Correct.
- *4.2, pairs of circle vertices.* η″ = ½ sin(x/2); T is the tangent at the distance of the midpoints, so η − T ≥ 0; at the nodes η − T ≤ ¼h² sup sin(·/2), and x³/24 if T = 0 (then j − i ≤ 2). Correct. (The program uses sin(min(π/2,(x+2h)/2)), as it should.)
- *4.2, special neighbours.* The list of terms (2.1) is complete; β′(R−β′)/(z_U sin w) comes from Q ≤ 1/(z_Uz_P). The added parabola is ≥ 0 and equals CΔ²/8 at the nodes. If two circle vertices meet, F^♭ is continuous, since T = 0 in one interval. If U and P are in the same interval, the terms β′δ/sin r_U and Rδ/sin w of the program cover the change of their order. See Remarks 2 and 3 for type (C).
- *4.3.* Formula for X, monotonicity, removed positions near ±A₀: correct. ζ_U = z_P − τ(z_U − z_P): correct.
- *Section 5.* Separate convexity in ρ₀ and R, the convex combination over ρ^±, and "one list of node arcs for the whole cell": correct; L is linear on the cells: the file `cells_56.txt` contains all 33 nodes of L₅₆, and its values are L₅₆ − 0.06 up to 10⁻¹⁰. β′ = max(β(R⁻),μ_*) is allowed since β increases. (5.1) is what has to be checked.
- *`lower.cpp`.* Read after my own program had worked. β, the crossing radii, ζ, `voidP`, the edges over w, the terms for P and the dynamic program agree with the text. No error found. I compiled it and repeated the complete run (a): the three output files are identical to the author's (291 of 291 cells accepted, smallest slack 0.0010).

## 8. Tests (evidence only)

- *End to end* (`test_curves.cpp`): admissible polygons with small a(S) and prescribed position of the farthest point, compared with the bound that the program claims for their own cell (ρ₀,R,r*). This tests the reduction and the program together.
  - with the program before the two changes of Section 4 (its bounds are at least as large): ρ₀ ∈ [1.13,1.14], [0.95,0.96], [0.70,0.71]: 573, 469, 412 polygons, none below the bound, smallest difference 0.0069, 0.0253, 0.0348;
  - with the final program: ρ₀ ∈ [1.14,1.145], [1.05,1.06], [1.00,1.01], [0.86,0.87]: 570, 571, 566, 460 polygons, none below the bound, smallest difference 0.0047, 0.0032, 0.0016, 0.0221. So on some cells the bound of the program is nearly sharp.
- *Rounding* (`check_rounding.py`): removal near A₀: loss/bound ≤ 0.35; 28 335 random arcs moved to the nodes: loss/bound ≤ 0.006.
- *Type (C)* (`check_type_C.py`): 4000 random cases, 420 of them with P×V < 0: the bound for T₊ in Section 3.3 and the convexity in ζ hold in all.
- *Lemma 1* (1), (3), (2.1): deviation ≤ 2·10⁻³⁰.

## 9. Remarks for the author (none changes a theorem, a lemma or a number)

1. **Proposition 2, Step 4.** The case that E itself lies on the line s = −ρ₀ − z (E = [V,−A₀] with P inside) is not mentioned. It does not occur for a maximizer: move V along the line; d_z > 0, d×e₂ = 0, d×e₁ > 0, P stays on E, so F_λ is strictly convex. (`ERRATA_A4.md`, item 7, has the same argument.)
2. **4.2 and 4.3, type (C).** "β′, R, ζ are fixed", but node p is evaluated with a number ζ(p) that depends on the final node of U. Add: *start with the smaller one of the two numbers ζ(p) at the ends of the interval of U; move U first; when it is at p, use once more that F_λ is convex in ζ (P is still at its original place and satisfies (∗)); the limit ζ → 0 is the arc of type (B) that ends with P, −A₀.* The program always evaluates both arcs, so nothing has to be computed again.
3. **4.2, the term of P with the right neighbour V in type (C).** (2.1) is proved for increasing angles, but ζ(p) may be so large that P×V < 0. Then T₊ ≥ −|P×V|/z_P ≥ −ζ|cot w| ≥ −β′/sin w, because ζ ≤ (√(2R²−ρ₀²)−ρ₀)/2 ≤ 0.53 < μ_* ≤ β′. The program uses β′(sup sin w+|w−w′|)/inf sin²w for V, which is larger. So only a sentence is missing.
4. **Proposition 2, Step 3.** "Along a convex arc z is concave" is not correct as a function of the arc length (an edge may have a direction with θ > π/2). What is used is correct: the directions of the edges after U₂ satisfy θ₁ < θ < π (the closing segment from −A₀ to A₀ has θ = π), so z decreases up to −A₀.

## 10. Files, and what was read

Read completely: `PLANAR_LOWER.md`, `PLANAR_INTERFACE.md`, `Q_CHECK.md`, `ERRATA_A4.md`, `ASSEMBLY.md`, `code_PL/lower.cpp`, `run_lower.sh`. Of `constructor_A4.md` only what concerns the class 𝒮(ρ₀) and Theorem 10. Not opened: `audit_hostile_A4.md` and all files `blind_*`.

| File in `code_check_PL1/` | md5 | Content |
|---|---|---|
| `pl_check.cpp` | `4ec280ec77755fd4c0e164eb9e0827a7` | the program of Section 4 |
| `run.sh` | `16cff9ab14b37b8736740d31794b91dc` | the run for −0.10; outputs `out/e10_*.txt` |
| `pl_refine.cpp` | `a3bce0eeab90aca3e5063c464713725b` | the same program with the filter |
| `run06.sh` | `5c337a5cfde113a65fd4ed90e8e26e89` | the runs for −0.06; outputs `out/e06_*.txt` |
| `minimize.cpp` | `b2dc7ba1cd0edbe26b30cabbe357444f` | direct minimization; output `minimize.txt` |
| `parallelogram.py` | `f6fe8d46ae984226f2c257d5036a4e3d` | parallelograms; output `parallelogram.txt` |
| `test_curves.cpp` | `f9149e2c2a4bc47bb624e42f4885c7e2` | end-to-end test; output `test_curves.txt` |
| `check_rounding.py` | `177cc322dd1396f6ccf550000c1c6d6a` | test of Section 3; output `check_rounding.txt` |
| `check_type_C.py` | `55d4c066286f1a42cbb4de565f10fe5a` | test for type (C); output `check_type_C.txt` |
| `check_cover.py` | `4372cd01bd9db55d5543bd7c56ebb534` | cover of the 477 cells; output `check_cover.txt` |

Input of my program: only `code_Q2/lower_target_56.txt` (md5 f7b344e74fa7f9e6b2c25ec9eb390869). After the runs only comments in the two C++ files were changed; the compiled programs are identical.
