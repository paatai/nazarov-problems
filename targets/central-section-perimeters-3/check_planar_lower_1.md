Curated by Paata Ivanisvili

# Check 1 of `PLANAR_LOWER.md`, Theorem PL (a) (N114, lower planar bound)

22 December 2026, **first version, 12:58 PT** (start 12:10 PT). Checked file: `PLANAR_LOWER.md`, md5 cdf7f835bef0376a927fcd99375504a1. Own programs: `code_check_PL1/`. The author's files were not changed.

## 1. Verdict

| Claim | Verdict |
|---|---|
| **(P-lower), the statement that Theorem 10 needs:** a(S) ≥ L₅₆(ρ₀) − 0.10 for all ρ₀ ∈ [0.56, M_*], S ∈ 𝒮(ρ₀), μ_* = 0.56 | **TRUE, proved again** with an own program in ball arithmetic (all cells accepted; Sections 3–5) |
| Sections 1–3 (reduction: bounds (a)–(d), Lemma 1, Proposition 2) | **VALID**, every step derived again; no gap |
| Section 4 (rounding of the angles) | the argument is **VALID**; I use another, simpler version of it for my proof |
| Section 5, Theorem PL (a) with −0.06 | not yet decided by my own program (run in progress) |
| Is the bound true with room? | yes: my direct minimization agrees with `Q_CHECK.md`: min a(S) − L₅₆ ≈ −0.011, at ρ₀ = 1.14 |

So the first statement no longer depends on the double-precision program `code_PL/lower.cpp` and its error estimates.

## 2. The reduction, line by line

Everything below was derived on paper before the program of the author was opened.

- *Formula for a(S), (1.1).* ρ dr/sin r = (V×V′)du/z on an edge; the two ends give ρ₀ ln(z₁/2ρ₀), ρ₀ ln(z_k/2ρ₀). Correct.
- *(a)–(d).* (a) length ≤ 2πR in a disc; (b) class condition for the farthest point; (c) the strip |s − tz| ≤ ρ₀, the bound t_m, and t ≥ −1 from R(cos r*+ sin r*) ≥ R ≥ ρ₀; (d) chord from −P to V*. Correct. The reduction to 0 ≤ r* ≤ π/2 by S = −S and s ↦ −s is correct.
- *Lemma 1.* 1, 3 and (2.1) also numerically for random triples, second derivatives included (deviation 2·10⁻³⁰). In 3 the case distinction is right: if the second summand is negative, Q ≤ P/z, then P ≤ 1/z. 4: ℓ″ = −ℓ_aℓ_b/ℓ ≥ −ℓ/4. 5: correct, also in type (C), where V moves with −A₀.
- *Proposition 2.* Existence of a maximizer: compactness by (∗), (∗∗). Step 1: strict corners allow small moves in both directions; a corner on (∗∗) is the first corner, a corner on (∗) is the last one, and there −a″ = d_z·(positive)·Q > 0. Step 2: correct. Step 3: from F′ = 0, F″ ≤ 0 and Q ≤ P/z one gets (1+cos ω)z ≤ |d_z||e|, then sin θ₂ ≤ −cos θ₂, so θ₂ ≥ 3π/4 and (3.1). The three positions of U₂, Y relative to the axis s = 0 are complete; Y is not a circle vertex, not free (Step 1), so Y = −A₀, and with (∗) U₂ lies on the line. The reflected case is correct, too; there (∗) is not needed. Step 4: convexity in ζ holds on (0,∞) for the formula (1.1), also where the product P×V is negative; the limit ζ → 0 is the arc U, P, −A₀.
- *Exceptional positions.* U₂ = −A₀ belongs to type (A); U₂ = A₀ only if V* = A₀; d_z = 0 is covered; for r* = π/2 the condition at P is void because ρ₀ ≥ β′ by (d).

## 3. My version of the rounding (proof)

Notation as in `PLANAR_LOWER.md`. Nodes φ₀ = b₁ < … < φ_N = π − b₁, symmetric about π/2 (a node); δ = largest gap; δ_J = width of the interval J. *Cell:* ρ₀ ∈ [ρ⁻,ρ⁺], R ∈ [R⁻,R⁺], r* ∈ [r⁻,r⁺] = [φ_a,φ_{a+1}] or [0,b₁]; β′ = max(β(R⁻),μ_*), w₁ = r⁻+π/2, w₂ = r⁺+π/2, d = r⁺−r⁻ ≤ δ. In every cell I may also drop the condition at P; then only circle vertices occur (Proposition 2, Step 1).

**3.1 Vertices near the axis.** Remove the circle vertices with angles < b₁ or > π−b₁. As in the author's 4.1, −a increases. A removed path A₀,V₁,…,V_m has the length ≤ |A₀V₁|+Rb₁, |A₀V₁| ≤ Rb₁(1+t_m) by (∗∗), and by the triangle inequality the total length drops by at most twice the length of this path: ≤ 2Rb₁(2+t_m); near −A₀ by (∗) ≤ 6Rb₁. Together F_λ drops by at most 2λRb₁(5+t_m).

**3.2 Thinning.** In each interval J keep the first and the last circle vertex (and V*). The region becomes smaller, the length drops by at most ΣRδ_J³/24 ≤ Rπδ²/24.

**3.3 Moves.** For a vertex with angle r on an interval of length ≤ δ_J, F_λ″ ≥ −C implies F_λ(r) ≤ max(ends) + Cδ_J²/8. I move the vertices one after the other to an end of their node interval, or until two circle vertices meet (then they are one vertex). By Lemma 1.4 and (2.1), C = (λ/4)(ℓ₋+ℓ₊) + (terms (2.1)), ℓ_± the lengths of the two edges at the vertex.
- *Length terms.* Between circle vertices ℓ₋+ℓ₊ ≤ R(r₊−r₋). There are at most 2 (in one interval 3) moves for each J; the sum of all r₊−r₋ over the moves is at most 9π+2δ (every gap is seen from at most two intervals, and neighbours are displaced by at most their δ_J). This costs at most 0.89 λRδ². The edges at ±A₀, P, V have the length ≤ 2R; at most 11 moves of their ends cost ≤ 0.69 λRδ². With 3.2: **the total cost of all length terms is at most 2λRδ²**, a single number for every arc.
- *Terms (2.1).* They vanish between circle vertices, and at a circle vertex after P. For the first circle vertex the term is (R cos r−ρ₀)₊/sin²r with the numerator ≤ min(R⁺cos φ_lo−ρ⁻, t_mR⁺ sin φ_hi+R⁺(cos φ_lo−cos φ_hi)) on J = [φ_lo,φ_hi], by (∗∗) for the original position; for the last one the same with π−r and 1 in place of t_m; for the neighbour U before P: (R|cos r|−β′|cos w|)₊/sin²r; for P: (R|cos r_U|−β′|cos w|)₊/sin²w from the left, (β′|cos w|−ρ₀)₊/sin²w from −A₀ or V. If the vertices of an interval are moved in the right order, each term is paid at most twice; the program adds twice their suprema.
- *No collisions with P.* If P is a vertex, it lies above the chord from U to −A₀. The radius of this chord at the angle w increases with r_U, so the admissible positions of U are bounded by a threshold; the program proves that all node intervals of admissible U lie before w₁ and those of admissible right neighbours after w₂. If it cannot prove this, it drops the condition at P in this cell. So P and its neighbours never exchange their order.
- *Type (C).* Before the moves replace ζ by ζ_J = sup ζ_U over r_U ∈ J and the cell. After the moves U is at a node p; by convexity in ζ (arc U_p,P,V,−A₀) the value is at most the maximum of the one for ζ → 0 (type (B) with −A₀) and the one for ζ(p) = the larger of the two ζ_J at p. The program uses this ζ(p), computed as an enclosure of (z_PD_U−z_UD_P)/(D_U−D_P), D = ρ₀+z+s.

**3.4 Admitted node arcs.** A circle vertex at the node p comes from [φ_{p−1},φ_{p+1}]. By monotonicity of the chord radius X in both end angles, and since 1/X is concave in w ((1/X)″ = −1/X), it suffices to compare at the extreme positions and at w₁, w₂ (for the infimum of X with the factor 1−d²/8). An edge over w that ends at ±A₀ is tested with all positions of a removed vertex. Two circle vertices next to w that are rounded to the same node give an arc with a vertex there; it is included.

**3.5 Corners.** For a fixed node arc F_λ is convex in R and in ρ₀ (Lemma 1.5), and L₅₆ is linear in ρ₀ on the cell. So λπ − costs − max F_λ ≥ L₅₆ − e has to be checked for one λ at the four corners only. ∎

## 4. My program

`pl_check.cpp`: C++ with Arb (FLINT 3), 128 bits. All sines, cosines, logarithms, roots, β(R), and the comparisons that decide which edges are admitted, are done in ball arithmetic; the results are converted to upper or lower bounds in double precision; the maxima over chains are sums of such bounds with the rounding mode "upward".

## 5. Result

| run | ρ₀ | cells of ρ₀ (width) | cells (ρ₀,R,r*) | not accepted |
|---|---|---|---|---|
| `out/e10_low_0.txt`, `e10_low_1.txt` | [0.56, 1.08] | 0.01 | 92 585 (and 120 663 empty) | **0** |
| `out/e10_high.txt` | [1.08, 1.2113637] ∋ M_* | 0.0025 | 132 269 (and 56 822 empty) | **0** |

237 nodes, largest gap 0.026; 49 values of λ in [0.3, 5.2]; R-cells of width ≤ 0.02, finer where β(R) changes by more than 0.02.

## 6. Direct minimization (floating point)

`minimize.cpp`: symmetric polygons with up to 8 free vertices, penalty method, random starts. First values: a = 0.9317 (ρ₀ = 0.60), 0.8749 (0.62), 0.8154 (0.64), −1.8418 (1.14); `Q_CHECK.md` has 0.93166, 0.87495, 0.81547, −1.8418. (Complete table in the final version.)
