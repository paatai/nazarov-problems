Curated by Paata Ivanisvili

# Hostile audit of `constructor_A_part4.md` (N121, Theorems 7, 8, 9: the circumcentre and the directional width; the Steiner point and the circumcentre in the plane)

**Object:** `constructor_A_part4.md`, md5 eb9d497345980dec100d3d18d270fd9e. Started 22 December 2026, 10:09 PT; first version with the verdict saved 10:23 PT; final 10:25 PT. I opened no `blind_*` file of this part. The files of `centroid-circumcentre-3` were opened only after the verdict had been saved.

## 1. Verdict

| Claim | Verdict |
|---|---|
| **Theorem 7** (boundary centroid and circumcentre, directional width, constant (2d−3)/(2d−2), every d ≥ 2, sharp) | **VALID** |
| **Theorem 8** (a) centroid and circumcentre (d−1)/d, every d ≥ 2, sharp; (b) incentre and circumcentre: 1 for d ≥ 3 (sharp), ½ for d = 2 (attained); (c) Steiner point and circumcentre: 1 for d ≥ 3 (sharp), ½ for d = 2 (sharp, strict) | **VALID** |
| **Theorem 9** (plane: \|s(K)−o\| ≤ R/π and ≤ diam K/(2π), equality exactly for half-discs) | **VALID** |

No error in a proof. All proofs are by hand; no computation is used. **One required fix (F1, credit):** a related sharp planar result on the Steiner point is missing in the literature section. Three remarks on wording (Section 5).

## 2. The proofs, line by line

| Place | What was checked | Result |
|---|---|---|
| (2.1) | ∫φα dS = −\|K\| (divergence of φu); equality case | correct |
| Lemma 3 | X is tangent to F; divergence tr(I−N)−⟨(I−N)ν,ν⟩; gradient −(u−αν); sum of the two conormals; Nx ∈ K gives the sign on the ridges; d = 2 with the counting measure | correct |
| (3.1), Lemma 4 | Nx is a convex combination of the p_j; ⟨Nx,u⟩ ≤ a uses \|x\| ≤ 1 and Σλ_jp_j = 0; N_uu ≤ ab; d\|K\| ≤ \|∂K\| | correct |
| Lemma 5 | the expansion of Γ; the three integrals ∫κ, ∫φα, ∫φ⟨Nu,ν⟩; sign of −N_uu\|K\|; Γ ≥ (1+α)(d−3+N_uu) from \|u+ν\|² = 2(1+α) | correct; d ≥ 3 is needed for Γ ≥ 0 |
| (3.2), (3.3) | the factor 2d−4−1/d > 0 for d ≥ 3; the case a = 0: Nu = 0, ⟨Nν,ν⟩ ≤ 1−α², Γ ≥ (1+α)²; Cauchy–Schwarz | correct |
| General bodies | inner polytopes keep o, R, p_j; a = 0 is inherited because 0 ∈ conv{p_j} ⊂ K_k ⊂ K; both limits are strictly positive | correct |
| d = 2, case b ≤ 3a | Theorem 5 of part 3 at a lowest point, and (2.1) | correct |
| d = 2, case 3a < b, (i) | the exit point of the ray lies on a segment between two contact points; its height is −sin τ/cos δ, so τ_1+τ_2 ≥ 0; \|s_i\| ≤ a, x_i ≥ C_a; needs only a < 1 | correct |
| (ii) | x_R is nonincreasing on [a,b]; C and D lie under concave graphs over their bases; the surface areas of the rotated bodies are 2π∫(y−m)dS; vertical parts are counted correctly | correct |
| (iii) | three arcs; all points of the lower arc have height at most max(s_1,s_2) ≤ a < m; the chord bound; the last inequality | correct |
| (iv) | Q > 0 in both ranges of b; all numbers recomputed (b² = 16/17: m²/2 > .117, ½(1/b−1) < .016) | correct |
| Section 5 | P_ε = {\|z\| ≤ ε, \|t\| ≤ 1−\|z\|}; f_1 = ε\|z\|, f_2 = min(ε²,ε(1−\|t\|)); no vertical part of the boundary; limit ½((d−2)/(d−1)+1) | correct |
| Theorem 8 (a) | \|g\| < 1; the equality case a = 0: all ν are orthogonal to p_1, so K would be unbounded; limit body {\|t\| ≤ 1, \|z\| ≤ y ≤ 1} | correct |
| Theorem 8 (b) | d ≥ 3: unique incentre (the slab \|x_3\| ≤ ε² is touched in single points); d = 2: ⟨i,u⟩ ≤ r+a by the contact normals of the inscribed disc; equality for conv({(±1,0)}∪B((0,r),r)) | correct |
| Theorem 8 (c) | the Steiner point as the mean of the points x_K(θ); first ε → 0, then δ → 0; the plane quadrilaterals (exterior angles → π/2) | correct |
| (7.1)–(7.3) | both integrals recomputed; θ* = π/2+δ ∈ [τ,π−τ]; cos δ+δ sin δ ≥ 1; the case that −u is a contact point | correct |
| Theorem 9 | equality only if β = π/2, τ = δ = 0 and h(−θ) = \|cos θ\|; diameter: \|P_1−P_2\| = 2cos τ, D ≥ √3 for an acute triangle, convexity of G in cos τ | correct |

*Definitions.* The theorems are stated for bodies with interior points. This is necessary for the strict inequalities: if K lies in a hyperplane orthogonal to u, both sides are 0. All bodies in the optimality sequences have interior points; only their limits are degenerate. The incentre is unique in each example where it matters; the upper bounds hold for every incentre. R and o are those of the unit ball in all examples, because the contact points stay in the bodies.

## 3. Own tests (`code_audit_A_part4/`, no proof uses them)

* `lemma_tests.py`: 400 random polytopes, d = 2, …, 6. Facet integral against ridge sum (Lemma 3): error 10⁻¹²; identity of Lemma 5: 10⁻¹⁴; all signs as claimed.
* `plane_search.cpp`: local search over polygons, 60 starts for each of the six planar quantities. Largest values .499999…, .499999…, .49975, .499999999998 (incentre; the bound is attained) against ½; .31726 against 1/π = .31831; .15868 against 1/(2π) = .15915. (With a tolerance of 10⁻⁹ in my inradius routine the third-last value first came out above ½ in the 7th digit; without the tolerance it does not.)
* `width_search.py`: d = 3, 4, 5, Theorem 7: largest values .742, .785, .750 (claimed .75, .8333, .875); Theorem 8 (a): .664, .719, .734 (claimed .6667, .75, .8). No violation. (The search is weak for d ≥ 4; the extremal bodies are very thin.)

## 4. Known and new

* **F1 (required).** S. Durocher, D. Kirkpatrick, *The Steiner centre of a set of points: stability, eccentricity, and applications to mobile facility location*, Internat. J. Comput. Geom. Appl. 16 (2006), 345–371, DOI 10.1142/S0218195906002075, prove for the plane that K lies in the disc with centre s(K) and radius 1.1153…·R, and that this is best possible (an arc and an isolated point are extremal); for d = 3 they conjecture 1.2017 in place of 1.1153 (I read the version in Durocher's thesis, University of British Columbia, 2006, Theorem 4.20, Conjecture 4.23; the scan of the paper has no text layer). This is a bound for max_{x∈K}|x−s(K)|, not for |s(K)−o|. It implies only |s(K)−o| < .4939R, because some contact point p has ⟨p−o,s(K)−o⟩ ≤ 0. So Theorem 9 is not contained in it, but the paper must be cited: it is the closest known result.
* Searches on 22 December 2026, 10:19–10:23 PT (web, arXiv, Crossref; Steiner point, Chebyshev centre, circumcentre, boundary centroid, width): nothing on the pairs of Theorems 7–9. **Novelty: Theorems 7, 8 (a), the plane cases of 8 (b), (c), and 9: new as far as I can tell.** Theorem 8 (b), (c) for d ≥ 3 say that a trivial bound is sharp. The second author has found the same reference and draws the same conclusion.

## 5. Remarks (wording)

* **R1.** Section 8, table: the entry "open (numerically 1/2)" for the Steiner point and an incentre in the plane is settled by the second author (`centroid-circumcentre-3/constructor_A.md`, Theorem 3 (a): ½).
* **R2.** Section 2: "∂K would lie in two parallel hyperplanes" up to a null set.
* **R3.** The text says that the directional width is "the size of the printed question". This is right for Nazarov, Ryabogin and Yaskin; Problem A25 speaks of "a natural linear size".

## 6. Wording that I accept for the sheet

The two theorems of Section 14 of the text, with the addition "for $d=2$ the first of these bounds is attained", and with the citation F1 next to the second theorem.
