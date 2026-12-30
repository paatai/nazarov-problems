Curated by Paata Ivanisvili

# N121, planar table: hostile audit 2 (last three planar cases (1), (5), (7); text PLANE_1.md)

Started 29 December 2026, 21:56 PT; finished 23:08 PT. **Audited version: `targets/centres-table-complete/PLANE_1.md`, md5 d6e70995600d6f2d70e639b883dd6bd7 (READY.txt, 23:01 PT)**, with the programs centroid.py 0bd430e8…, ds.py 8b86c9e0…, centroid_boxes.cpp 0e40d3d1…, plane_diam.py d751060d…. I read the versions of 22:12 (Part A) and 22:28 (Part B) line by line and then every change up to the final version; the final programs were run again (all "proved").

## Verdict
| Claim | Verdict |
|---|---|
| (1) \|c(K)−o(K)\| ≤ C_*·w̄(K), C_* = 0.26349020013…, equality only for the bodies similar to K_* (Theorem A) | **VALID** (computer-assisted) |
| (5) \|s(K)−c(∂K)\| ≤ C_D·diam K, C_D = 0.0405778812…, equality only for the bodies similar to K_D (Theorem B) | **VALID** (small computer part) |
| (7) \|s(K)−c(∂K)\| ≤ 2C_D·R(K), the same equality case (Theorem B) | **VALID** |

Every statement that the text takes from a program has been **proved a second time by my own programs** (other formulas or other variables, other subdivision; section 4). No fatal issue; no open issue in the final version.

## 1. Issues
1. *(Formal; found in the version of 22:12, repaired in the final version.)* The box program for Lemma A14 started at G = 4·0.26349020013/π in floating point, while Part 0 encloses 4m only up to 8·10^{-12}; so a strip of width < 10^{-11} was not covered as proved. Repair: start at that number minus 10^{-9}. The final program does this. (My own enclosure C_* = 0.263490200131 ± 6·10^{-13} shows that the strip was empty.)
2. *(Rounding, repaired.)* Lemma A12 (c): 0.298 had to be 0.2979; the discriminant is still negative.
3. *(Cosmetic, to be done by the editor.)* The status line of the text should now name the audits.

## 2. The points that I attacked hardest
- **Existence of maximizers.** Neither theorem uses one: both are direct inequalities for every K. Only Lemma A8 needs a maximum, over polygons with at most N vertices in 𝒦(χ); there compactness is trivial. The largest height Y is kept fixed in that step; this is correct, because the vertex that moves is never a highest one.
- **Uniqueness.** It comes from strict inequalities: W = 0 only at (S,G,Y) = (0,G_*,1) (Part A), V/t = Γ only at χ_D (Part B), and then from the equality cases of Cauchy–Schwarz and of Lemma B2. Correct.
- **Reduction to symmetric position.** (Part A) contact points p, q become antipodal by moving q along the circle: I derived (4.1) again (section 3) and tested it. The comparison bodies need not have circumradius 1; this is not used. (Part B) No symmetrisation; asymmetry is absorbed by the number μ (Lemma B4).
- **Thin bodies.** Part A: G < 4m is trivial by L ≥ 4, and thin bodies (S small, Y small) are Lemma A11 and the box program; thin triangles give 0.2618 < C_*. Part B: diam K ≥ w̄(K) = 1/π and N(π/2) ≤ 0.372 (Case I) or a point of the path; for thin K the arc D has length up to ½ (piece IV). Tested on thin polygons.
- **Boundary of the parameter domain.** The only zero of W lies in a corner (S = 0, Y = 1). It is removed by Lemma A13: monotone in Y (needs y_2^+ > G+2τ, proved), W even in S. The left-out sets of Lemma A14 are those of Lemmas A11, A13. The slices S = 0.05 and 0.30 lose nothing.
- **Rounding.** Balls: a comparison counts only for the whole ball. C++: one ulp outwards after each operation; acos with 10^{-14} (assumption stated in 0.5). My program uses the rounding mode "upward" and gives the same result.
- **Part B, condition with Γ.** Γβ sin q ≤ P(S−sin q) needs an upper bound of Γ; the program uses Γ_2 ≥ Γ there and a lower bound in −Γ[…]. Correct.

## 3. Decisive points, own derivation
**(a) Part B, formula.** With N(θ) = 2π·S_K([θ_0,θ))−θ (L = 1, θ = angle of the normal from e_2) my formula of audit 1 reads W = 2π⟨c(∂K)−s(K),e_2⟩ = −(1/4π)∫N²cos θ dθ. For K_D: N = k tan θ for |θ| ≤ φ and N = X−θ for φ ≤ θ < π, X = π(1−t). Integration gives 4π²⟨c−s,e_2⟩ = k²(S/C²+artanh S)−2S+2π(1−k)t = 2πV, the V(χ) of (B.1); maximising V/t gave C_D before I saw the text.
**(b) Part B, the point on the path.** N(q) = length of {|φ| ≤ q} is nondecreasing and right-continuous; along the path t grows and q falls. At s_0 = sup{t(s) < N(q(s))} one gets t_0 ≤ N(q_0) (from the left, right-continuity) and t_0 ≥ N(q_0−) (from the right, both if q moves and if q rests). The edges with φ = ±q fill the gap. So D exists for every K; no genericity is used.
**(c) Part B, Lemma B7.** With a = 2cos b sin δ the integrand is 2sin δ·[P cos²b sin δ−PS cos b+Γβ sin δ], convex in cos b; at b = 0 it is ≤ PS(sin δ/sin q−1) ≤ 0, at b = q−δ it is ≤ −P[sin²b sin δ+S cot q sin b] ≤ 0.
**(d) Part A, (4.1).** P∪(qq'T) = P_δ∪(pqq') gives d/dδ∫∫(y−G') = cos²n(3G'+S−2c)/3−½|qT|sin ζ(G'−(2c+T_2)/3), and dL/dδ = −cos ζ+sin n. In case (iii) h(a−h/3) ≤ 3a²/4 and Y−c ≥ D_1/2, so D ≥ 0.3201D_1−1.5a²/D_1−0.1987τ ≥ 0.4603G'−0.0994 > 0.05.
**(e) Part A, dual bound.** τ√(1+t²) ≥ √(τ²−g²)+gt, one integration by parts and y−G+g' = 0 on [y_1,e]; on the first piece ∫(y−G)(ξ−x_0) ≤ 0 by concavity, because y_1−s = 3(G−s)/2. On [e,Y] the coefficient y−G−τ is ≥ 0, so ξ ≤ √(1−y²) may be used.

## 4. Own programs (folder `n121_audit2_code`)
| Program | Statement | Result |
|---|---|---|
| `own_partA_constants.py` | A.3(d): existence, directly from (E1)–(E3), Krawczyk test | proved; C_* = 0.263490200131 ± 6·10^{-13} |
| `own_partA_center.py` | last step of Lemma A13: W_GG(0,G) < −4.5; W_SS < 0 (S ≤ 0.15), W_S < 0 (0.15 ≤ S ≤ 0.3); y_2^+ > G+2τ, y_2^± < 1 | proved, 8210 boxes |
| `own_partA_theta.py` | Θ < 0 (Prop. A9), Ω < 0 (Prop. A10) | proved |
| `own_partA.cpp` | Lemma A14 on 0 ≤ S ≤ 0.93, 4m−10^{-9} ≤ G ≤ 0.42788, own variables and search | proved, 26714 boxes, 0 failures, 32 s |
| `own_partB_iv.py` (mpmath) | (P1)–(P5) with Γ_2 = 0.2549583472, q_2 = 0.746 | proved, 5 s |
| `own_partA_bodies.py` | (4.1) against difference quotients (400 polygons); Lemma A5 on 36000 polygons; Lemma A4 against a concave maximisation | error 2·10^{-10}; no violation, slack down to 10^{-5} |
| `own_partB_bodies.py` | about 73000 polygons (random, thin, near K_D): point of the path, admissible D, (B.3)–(B.6), W ≤ Γ diam | no violation; largest quotient 0.0405778203 < C_D |

## 5. Own values of the three constants, before the text was seen (`n121_audit2_code/own_constants.py`)
From first order conditions only (so: candidates, no proof):
- **(5)** chord of length D = 1 below, upper arc with radius of curvature L/(2π)+B/cos²θ, |θ| ≤ φ. The two closing conditions are linear in (L,B); maximising over φ gives φ = 58.74605705…°, |s−b|/D = **0.04057788123052318…**, L/D = 2.2361555…. **(7)** twice this: **0.08115576246104636…** (the body lies over its longest chord, so D = 2R).
- **(1)** R = 1, o = 0: chord [−1,1], a segment from (1,0) to a point P at the height 3g/2 (condition: ∫ t(y(t)−g)dt = 0 along the segment), then an elastica with curvature λ(y−g), λ = L/(Ag), tangent to the circle, then the circle. Solving for (g,λ,a): g = 0.4266568714…, a = 0.6292212903…, |g−o|/w̄ = **0.26349020013107…**.
They agree with the values announced (0.2634902001…, 0.0405778812…).

## 6. Searches without assumed structure (`cma_search.py`, `results_search.txt`)
Hull of n free points, evolution strategy, restarts, refinement up to about 22 vertices: nothing above the announced constants. Best values: (1) 0.262123, (5) 0.040340, (7) 0.080496. In case (1) thin triangles are a strong local maximum (0.2618 = π/12), only 0.0017 below the constant: thin bodies must be treated carefully.

## 7. Part A, line by line (draft of 22:12 PT)
| Step | What I checked | Result |
|---|---|---|
| 0.4 quoted results | Cauchy, monotonicity, Blaschke, Krawczyk/Moore | correct |
| Lemma A1, corollary | (z−2h/3)z changes sign once; φ(z) = w(z)/z decreases | correct |
| A.1 (a)–(d) | contact points, −e₂ ∉ K because G ≥ 4m > 1/3, \|χ\| ≤ ψ, (1.1) | correct |
| Lemma A2 | heights of 𝔻∩H⁻ ≤ c; centroid of K∩H⁻ ≤ (2c−S)/3 < 1/3 | correct |
| Lemma A3 | slices, P_χ, P_ψ = (2/3)S²cos ψ | correct |
| Lemma A4 | (F), (C), (A); boundary term; E = −(3/8)a²x₀ by Lemma A1 | correct |
| Lemmas A5, A6 | end term \|g_r−g_l\|√(1−Y²); τ = 0 | correct |
| Lemma A7 | all three derivatives recomputed; B = J(K) if κ₀ = 0 | correct |
| A.3 (c), (e) | equivalence with F = 0; K_* ⊂ 𝔻 by the sign of f | correct |
| Lemma A8 | (4.1) recomputed; cases (i)–(iii), min{k(0),k(1)} = 0.4603, D > 0.05; semicontinuity argument | correct |
| Prop. A9, A10 | reduction to the two programs | correct (programs: section 4) |
| Lemma A11 | w(S) > 1.6; both cases of Ψ; 1/κ = 1.84332 | correct |
| Lemma A12 | (a), (b), (c) | correct; one rounding: 0.0189−0.0023+3.9744·0.0708 = 0.29799, not ≥ 0.298 (write 0.2979; 4·14.897·0.2979 = 17.75 > 15.88 still) |
| A.7, Lemma A13 | ranges of τ(G), g₀, radicand; W(S,G,Y) ≤ W(S,G,1); W₁(G_*) = W₁'(G_*) = 0 by (E3); formula (7.2) recomputed term by term and compared with `WS` in the program | correct |
| Lemma A14 | meaning of S, u, λ; conditions of the modes; left-out sets; both formulas at S = G | correct; issue 1 (repaired) |
| A.8 | chain (8.1), equality case | correct |

## 8. Part B, line by line (version md5 dcbc4e0081231088569a24e3dc8d0411)
| Step | What I checked | Result |
|---|---|---|
| B.0 | identities for k(χ), t(χ), V(χ); K_D closed and convex; V = 2πL⟨c−s,e_2⟩ recomputed with my formula −½∫M²cos θ of audit 1 | correct |
| B1 | Stieltjes form 2πs = ∫z dφ, boundary term, invariance | correct |
| B2 | derivative cos χ(x−χ−k tan χ), value k/cos−cos, C¹, (sin χ_k)' = C³/(C²+k) decreasing for x ≥ 0, k = 0 | correct |
| B3 | min Δ = 2cos q'[(π/2−q')tan q'−(1−k)]; y/tan y; q = 0 and q = π/2 | correct |
| B4 | sign of μ, Φ even, Φ' ≤ μS/π by concavity and midpoint X, \|μ\| ≤ πt ≤ π/2 ≤ X, U_k = H_k/π, U_0 | correct |
| B5, B6 | double integral = 4∫σς; ℓ nondecreasing (numerator (1+c)²c[2tan(θ/2)−θ]); 𝐄ς²−(𝐄ς)² = ½𝐄a²; a ≤ 2sin q ≤ 2S | correct |
| B7 | chord ≥ t𝐄cos(θ−θ'); M = 2sin δ[…]; convex in cos b, both ends | correct |
| B.6(a),(c) | N right-continuous; crossing point: N(q_0−) ≤ t_0 ≤ N(q_0) in both cases (path vertical or not); s_0 < 1 since N(0) < ½ | correct |
| B8 | ∂E/∂k = 0, m = (1+cos χ)(1−k/cos χ), 𝒟' = tm', numbers on [1.02,1.03] | correct |
| (e) | Cases I, II (five pieces); all strict except χ = χ_D | correct |
| B9, B10, equality | \|z\|² increasing; three equality steps; circumradius | correct |
| Program (P1)–(P5) | each comparison is certain; monotone enclosure of χ_k(X); β = lower end; ends of intervals outside | correct; run at 22:32 PT: "all parts proved" |

## 9. Closing paragraphs
**Bearing on the sheet, what stays open.** With Theorems A and B all 40 entries of the planar table (ten pairs of centres, four sizes) have a sharp constant (`n121_planar_table.md`). In the three cases audited here the extremal body is unique up to similarity; the proof of (1) needs a computer, the computer part of (5), (7) is short. Open for N121 are the higher dimensions, except the entries listed on the sheet. The constant C_* is not given in closed form; it is defined by three equations with elliptic integrals.

**Novelty and credit.** A short search (29 December 2026) found no earlier result on these three cases. Known neighbours to be cited: the general question is Problem A25 in Croft–Falconer–Guy; g, o relative to D: Eggleston 1969 (Pal 1937, Grünbaum); g, o relative to R: Dutkevich 1976, Scott 1989 (0.42787…); g, b: Nazarov–Ryabogin–Yaskin (arXiv 2305.15646), all dimensions Myroshnychenko–Ryabogin–Tatarko–Yaskin (arXiv 2611.11635, November 2026). Perimeter centroid and curvature centroid (Steiner point) occur together in Chakerian–Stein (Michigan Math. J.), without a distance estimate.
