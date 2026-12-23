Curated by Paata Ivanisvili

# Hostile audit A of `targets/centroid-circumcentre-3/constructor_A.md` (N121; Theorems 1, 2, 3, Proposition 4)

File audited: md5 7314ff625bcba3144b23208711109015. Tuesday 22 December 2026, start 10:10 PT, first version 10:16 PT, **FINAL 10:32 PT**. No `blind_*` file of the target was opened (I saw their names in folder listings). Programs: `code_audit_A/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (boundary centroid and incentre: directional width, diameter, circumradius, mean width; every d ≥ 2, every incentre) | **VALID**, all four constants optimal |
| Theorem 2 (Steiner point and every point of K, mean width; every d ≥ 2) | **VALID**, optimal for incentres |
| Theorem 3 (a), (b) (plane), (c) (d ≥ 3) | **VALID** |
| Proposition 4 (i), (ii), (iii) (diameter) | **VALID**; (iii) confirmed by an independent program in ball arithmetic |

No required fix. Section 6 has optional remarks. Novelty: new as far as I can tell (Section 5). Status of N121: stays partial.

## 2. Line-by-line notes

**Theorem 1.**
- *Step 1.* The tangential divergence of Y = φx in a facet is (d−1)h_K(v)−d⟨x,v⟩+⟨v,ν⟩⟨x,ν⟩: recomputed. The normal part of Y does not contribute, since ν is constant on F. η_{F,G}+η_{F',G} = tan(α/2)(ν+ν') with α ∈ (0,π): checked with coordinates, the sign is right. The boundary terms are ≥ 0 because 0 ∈ K gives ⟨x,ν⟩ ≥ 0 on F and ⟨x,ν'⟩ ≥ 0 on F'. Passage to general K: the integrands are continuous in (x,ν), and the support measure Θ_{d−1}(K,·) depends weakly continuously on K; the approximating polytopes can be chosen with 0 inside. Fine for d = 2 (facets are edges, G vertices).
- *Step 2.* Uses only B(0,r) ⊂ K, 1−⟨v,ν⟩ ≥ 0, ∫ν dS = 0, ∫⟨x,ν⟩dS = d|K|.
- *Step 3.* Here, and only here, the maximality of r is used (no point of K has a distance > r from ∂K). Strictness: |∂K_t| < |∂K| for 0 < t < r (strict monotonicity of the surface area). So the inequality is strict for every convex body.
- *Uniqueness of the incentre.* Not needed: i is any centre of a ball of maximal radius. In the extremal sequence K_ε the incentre is unique (the plane y = ε² meets K_ε only in (0,ε²,0), because the other generators have |y| ≤ (1−ε)ε²), so the constants are optimal also for bodies with a unique incentre.
- *Extremal sequence.* r = ε² (slab), |∂K_ε| = 2|Q_ε|(1+O(ε)) for d = 2, d = 3 and d ≥ 4 separately, limit of the first coordinate ∫t^{d−1}/∫t^{d−2} = (d−1)/d. The denominators tend to 1, 1, ½, γ_d.

**Theorem 2.** (4.1) is equivalent to the claim, with λ = 1/(dγ_d) = (d−1)J_{d−2}/d. The averaged body contains 0 and is not a point; H'' + H ≥ 0 as a measure, with H'(0+) ≥ 0 ≥ H'(π−). (4.2) recomputed. G'(0) = 0, G(0) = (π/2−1)/d, G'(π) > 0, G > 0 off π/2: checked; the argument on (0,t_0) with the test function sin(π(β−α_1)/ℓ) needs ℓ < π, which holds. The case of equality forces K ⊂ {tv: t ≥ 0}, impossible for a body. The proof covers boundary points x and d = 2.

**Theorem 3.**
- *Lemma A.* H_++H_− = aω is right; H_− is nondecreasing up to its maximum point, so H_+ is nonincreasing on [T,t_1], and by concavity on [T,h]. For almost every u the maximum points are unique. Strictness by u → v.
- *(a)* The slopes: the lines ⟨x,n_k⟩ = r support the graphs of R and L at the height rb_k ≤ r, so the bounds hold beyond the height r. Both signs of a_k occur because n_k = v is excluded for h > r. 0 = Σμ_kb_k ≤ m(c_++c_−) is right. Rectangles and stadiums (several incentres) are covered. If h = r, T = r is allowed in Lemma A.
- *(b), directional width.* (5.1): sin(α_1+α_2) ≤ 0 leaves only α_1+α_2 ≤ 0 (the sum π would mean p_1 = p_2 = e_2, height 1). The contradiction with an increasing ω is right in both orders of the heights. The case h_K(−v) = 0, where Lemma A is not strict, is treated separately and correctly (t ≤ sin 2ψ).
- *(b), diameter.* Central angle π−2δ, |p_1−p_2| = 2cos δ, the decision θ ≤ π/2−ψ, and (5.2) recomputed. ψ/tan ψ decreases, so the minimum in ψ is at an end point. The three numerical comparisons are right (1.5708, 1.1340, 2.517). A grid of 1501×1501 points has the minimum 0 of V−2+D_min/2 at δ = ψ = 0, the half-disc.
- *(c)* Right; for d = 2 the argument fails, as it must, because u' is then always parallel to p.

**Proposition 4.** (i) Jung. (ii) K_ε is convex because Q is the region under a concave function; o = 0 and R = 1 because of the points q_j; diam K_ε → diam Q. The double limit (first d → ∞ for fixed a, k) is right. (iii) The sections of Q, its diameter √3 and r_d are right; r_d is nondecreasing by Cauchy–Schwarz; c_d < d/(d+1) is part of the definition in `targets/centroid-circumcentre/`.

## 3. Numerical tests (`code_audit_A/`; evidence only, except item 4)

1. `check_part1.py`: (3.1), |K| < r|∂K| and (3.3) for about 1300 random polytopes, d = 2,…,5, also flat and needle-like ones: no violation. K_ε for ε = 0.3,…,0.01, d = 2, 3, 4: 0.4999, 0.6615, 0.7454 (limits 0.5, 0.6667, 0.75).
2. `check_plane.py`: stochastic ascent over polygons for all seven planar inequalities. Largest quotients (claimed bound 1): 1−8·10^{−6}, 1−1·10^{−5}, 1−5·10^{−6} for (a); 0.864 (directional width), 0.964, 0.953 for (b); regular subdivisions of the half-disc give 0.9994; Theorem 2: 1−3·10^{−14} (needles).
3. `check_thm2.py`: G ≥ 0 for d = 2, 3, 4, 7, 15, 40, 100. In d = 3 an ascent with a quadrature on the sphere gave 1.0002; this is an error of the quadrature (it gives 0.99965 for a segment, exact value 1). With exact formulas (normal cones, edges) the largest value is 1−5·10^{−12}. The values 1.0003 and 1.0033 that `code_A/check_theorems.py` prints ("sampled directions") have the same harmless reason.
4. `check_prop4.py` (ball arithmetic, own formulas): c_d from its definition by proved signs, c_3 = 0.59708, c_4 = 0.68964, c_5 = 0.74812; r_d/√3 > c_d/2 for d = 5,…,19, r_20 > √3/2: **proved again**. A true convex body in R⁵ (ε = 0.1 in the construction) has |g−o|/diam ≥ 0.387 > c_5/2 = 0.3741. For d = 3, 4 this Q gives less than c_d/2.
5. `check_table.py`: the table of Section 6 with an own family of bodies: k = 2: equal to four digits; k = 3: within 0.001; k = 4: slightly larger values (0.271, 0.368, 0.418, 0.4725, 0.5035 for d = 4, 5, 6, 8, 10), in agreement with "not fully optimised".

## 4. Comparison with parts 3, 4, 5 of `targets/centroid-circumcentre-2` (statements only)

| Pair, size | here | there | agree? |
|---|---|---|---|
| boundary centroid, incentre; all four sizes, d ≥ 2 | Theorem 1: (d−1)/d, (d−1)/d, 2(d−1)/d, (d−1)/(dγ_d), strict, optimal | part 3, Theorem 6: the same | yes, identical |
| Steiner point, circumcentre; directional width | Theorem 3 (b), (c): ½ (d = 2), 1 (d ≥ 3), strict, optimal | part 4, Theorem 8 (c): the same | yes, identical |
| Steiner point, circumcentre; R and diameter, d = 2 | Theorem 3 (b): R/π, diam K/(2π), equality for the half-disc | part 4, Theorem 9: the same, and equality *only* for half-discs | yes; part 4 says more |
| Steiner point, incentre; plane | Theorem 3 (a): ½, ½, 1 | part 4, Section 8: directional width "open (numerically ½)" | consistent; **Theorem 3 (a) fills the only gap of that table** |
| Steiner point, mean width | Theorem 2 | not treated | – |
| centroid, circumcentre; diameter, d ≥ 3 | Proposition 4 | not treated ("open") | consistent |
| centroid, circumcentre; mean width | see `audit_hostile_A2.md` | part 5, Theorem 11 | yes |

Part 4 also settles the directional width for (boundary centroid, circumcentre) with (2d−3)/(2d−2), for (centroid, circumcentre) and for (incentre, circumcentre). So the lists "still open" in Section 7 here (written earlier) are partly out of date; this concerns only the record. I compared statements and did not audit parts 3–5.

## 5. Literature and novelty

Checked in the sources: arXiv:2401.03593, Proposition 2 (|K| ≤ r|∂K|); Durocher–Kirkpatrick 2006 (abstract: 1.1153 and 4/π, as quoted); arXiv:2305.15646 and 2611.11635 (centroid and boundary centroid only). Searches on arXiv, Crossref and the web (10:20–10:29 PT) for the pairs of this file: nothing. For d = 2 the best constant for (centroid, circumcentre) and the diameter is known: H. G. Eggleston, Compositio Math. 21 (1969), 125–136 (about 0.214; c_2/2 = 0.21394 by my computation); it is on the sheet, and Proposition 4 does not contradict it.
*Verdict:* Theorems 1–3 and Proposition 4 (ii), (iii): new as far as I can tell; (i) is immediate from Jung's theorem. Theorem 1 and Theorem 3 (b), (c) were found twice in this project, with different proofs.

## 6. Optional remarks (no fix required)

1. *A simpler body for Proposition 4 (iii)* (mine): Q = {(ξ,y): ξ ∈ P, y ≥ 0, |ξ|²+y² ≤ 1}. Its diameter is √3, because |x−x'|² ≤ 2−2⟨ξ,ξ'⟩ and ⟨ξ,ξ'⟩ ≥ −½ on P×P (bilinear, minimum at vertices). No description of sections is needed, and ∫_Qy^q = (6/((q+1)(q+3)))∫_0^{π/3}[1−(1−1/(4cos²φ))^{(q+3)/2}]dφ. `check_simple_body.py` (ball arithmetic): Δ_d > c_d/2 for 5 ≤ d ≤ 23 and r_23 > √3/2, so for all d ≥ 5; Δ_5 > 0.3894.
2. Theorem 3 (b): if Theorem 9 of part 4 is verified, add "equality only for half-discs".
3. Proposition 4: mention Eggleston's value for d = 2.

## 7. Accepted wording for the sheet

The LaTeX text of Section 10 is correct as it stands, including the short proof of the first theorem. For the diameter I accept: "Let Δ_d = sup|g−o|/diam K. Then Δ_d < 1/√2, Δ_d → 1/√2, and Δ_d > c_d/2 for every d ≥ 5; the value of Δ_d is open for every d ≥ 3 (for d = 2 it is known: Eggleston, about 0.214)." Still open for these pairs after this file and parts 3–5: the Steiner point against the incentre relative to the diameter and the circumradius, d ≥ 3; the Steiner point against the circumcentre relative to the mean width, and to the diameter and the circumradius for d ≥ 3; the boundary centroid against the circumcentre, except for the directional width.
