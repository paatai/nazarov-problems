Curated by Paata Ivanisvili

# Second check of the optional additions of the two paper audits

Reader: the writer of the paper. Items 1 and 2: every step was derived again. Items 3 and 4, which are not used: read completely, the estimates listed below were recomputed. 04:11 PT, 22 December 2026.

| Diff | md5 | Verdict | In the paper? |
|---|---|---|---|
| `code_audit1/optional_plane.diff` | 69892034433e2ad068df1db342048e76 | **correct and complete** | **yes**: Proposition 8.1 (b) for every L, and (c) |
| `code_audit2/optional_plane.diff` | c7907c609a42eee3e81a154929282faf | correct and complete | no: same conclusion as (c), other construction |
| `code_audit1/optional_sharpness.diff` | e0507d6e75caad7d8b0df8bd74c26f90 | correct and complete | no: three pages; a stronger statement is in `targets/boundary-sign-change-lipschitz`, which waits for its checks |
| `code_audit2/optional_dimension.diff` | 1d2f9c6d321bf90e75a90eb7453254b8 | correct and complete (one choice to be said, see below) | no: more than three pages |

## 1. `code_audit1/optional_plane.diff` (used)

- **(b), every L.** With c' = 2^(-J) the largest power of 2 not exceeding c_L (so J ≥ 7) and M the supremum of N(p,ρ) over c' ≤ ρ < 1/16: N(p,1/16) ≤ M by continuity. (8.1) gives m(B(p,1/9))² ≤ C H(p,1/8) and H(p,c') ≤ H(p,c_L) ≤ C m(B(p,c_L))². The sum of N(p,2^(-j)) over j = 4,…,J is log(H(p,1/8)/H(p,2^(-J))), at most JM. Insert this in (a) for r ≤ c_L; for r ≥ c' the claim is trivial. The bound holds at each point p separately, as stated.
- **(c), L = 1200.** Checked: f(±b) = 2, b = 1/300, f = 0 for |t| ≤ b/2 and |t| ≥ 3b/2, slope 4/b. The slit at height 3/2 is outside B_1. The slit from (δ,3/2) to (b,3/2) has length b−δ > b/2, so the disc of radius b/2 about its end point is slit along a radius; the square root bound follows from the conformal map of the slit disc. The part V has only zero boundary values except in the hole. For |t| < b the point t' = ±(2b−|t|) (if |t| ≥ b/2) or ±3b/2 (if |t| ≤ b/2) has f(t') = f(t) and |t'−t| ≤ 3b/2 = 1/200 < 1/64. The minimum m_0 is positive, because B(p,1/64) meets W for every p in the compact set. N ≤ log(16π(2ρ)²/m_0) ≤ log(π/(4m_0)) for ρ < 1/16. H(0,b/2) → 0, while H(0,2b) stays bounded below. Correct.
- One word added at the merge: "for all small δ > 0".

## 2. `code_audit2/optional_plane.diff` (not used)

Fixed domain (L = 150, two teeth of height 1/2 over ±1/300) and h_n = Im P_n(Φ), P_n = (z−x_0)^n Q_n from Runge's theorem. Checked: |y_1| = w does not occur in B_(3/8), so V splits into two compact parts; the complement of the union of their images and reflections is connected; Q_n can be taken with real coefficients; the lower bound (2n+2) log 2 at 0 because the opening of the wedge is less than π; the distance 2w−2|s| of a wall point to V_1. Correct. The constant 150 is better than 1200, but the proof in (c) needs only the maximum principle, and constants are not the point.

## 3. `code_audit1/optional_sharpness.diff` (not used)

(a) For every bound of the Lipschitz constant dim_H 𝒵(h) can be larger than d−2; (b) in C¹ domains 𝒵(h) need not have σ-finite (d−2)-dimensional measure. Checked: the periodic model (first Fourier coefficient by the Bessel function K_1; length gain 3c_0ε²); the initial state (|a| = 1/4, |D²W| ≤ 2); the estimate for P[β] (exponent −3+1/2+5/4 < 0); the compactness lemma; the four state conditions for the new curve, with the same constants; disjoint supports; Γ ⊂ 𝒵(h); the measure and the counting of children. Correct.
It is an independent proof of the qualitative part of Theorems 1 and 2 of `targets/boundary-sign-change-lipschitz` (there: dimension at least d−2+cτ², and every modulus with ∫ω²dr/r = ∞), written by the auditor before he had seen that target. The converse (finite measure under the square Dini condition) is in `targets/boundary-sign-change-square-dini`. Proposal: a separate paper on the set 𝒵(h) after the checks of these two targets. The present paper therefore does not call the two questions open; Section 1.5 says that they are not discussed.

## 4. `code_audit2/optional_dimension.diff` (not used)

For every d ≥ 3 the set of boundary points with N_h(p,r) → ∞ can have upper Minkowski dimension d−2, in C¹ domains with arbitrarily small constant. Checked:
- *Control in the ring:* linear independence of the forms ζ ↦ ∫ζ(e_3·n)∂_n h ∂_n W_Y^q by uniqueness in the Cauchy problem.
- *Step lemma with several vertices:* all coefficients of the leading part are free parameters; the map (P,π) is a self-map for |π| ≤ K_f b, b = |β|s^(1/2).
- *Clusters:* s = t^(1+6A), M = ⌊t^(-A)⌋: closeness C t^(A+1); ι = M^(1/2) b t^(-N-1/2) ≤ C t^(6AN+2A); interaction M(s/ρ')^(3/2) → 0; quadratic error M^(1/2)|P|² ≤ t^(3A/2) = o(t^A) for |P| ≤ t^A. Part (iv) at 0 from exponents > N inside B_(t/4) and from ι t^(1-N) → 0 outside.
- *Rounds:* the degree at every vertex is raised infinitely often, all other leading parts are kept, f ∈ C¹; at least M_k points with distances ≥ t_k/(2M_k), so the dimension is limsup A_k/(A_k+1) = 1.
- To be said: the radius ρ_q has to be chosen smaller than half the distance to the other vertices (in flat parts it is not determined by f), and smaller again after each step.
Correct. It answers the question of Section 1.5 on the largest dimension for the Minkowski dimension; for the Hausdorff dimension the question stays open, as printed. It would fit into the separate paper proposed in item 3, or a target of its own.
