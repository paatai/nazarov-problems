Curated by Paata Ivanisvili

# Independent check B of the additions in `audit_hostile_A.md` (N068)

Monday 21 December 2026, 23:45 PT. Object: Sections 5.1, 5.3, 6.3 and 7 of `audit_hostile_A.md`, third version, md5 070edf8a127bd4b6d28bb8011a53a906, compared afterwards with the fourth version, md5 e5fffe71c549b62ad6b001617a1309a9: in 5.1, 5.3 and in Theorem U with its Steps 0–6 I found no change; 6.3 now contains the bulb with two zeros and the general construction, which are covered below. Written by the author of `blind_reconstruction_A.md`, after that report was finished. Own code: `code_check_B/`; from the audit's code folder only numerical data were used (`bulb4.json`, `bulb2.json`, `beta300.txt`).

## Verdicts

| Item | Verdict | Remarks |
|---|---|---|
| **§7, Theorem U** (every finite plane multigraph occurs as an unmarked finite subgraph; no restriction in that reading) | **VALID** | all six steps checked; five small clarifications below, none changes the argument |
| §5.1, sum-of-squares form | **VALID** | equals the identity (I) of the blind report |
| §5.3, necessary condition on the zeros in a bulb | **VALID** | one citation to be made precise (C6) |
| §6.3, bulbs with exactly four and exactly two zeros | **VALID** (both verified independently) | not checked: the case n = 3 and the searches for n = 1, which the audit itself labels numerical |

So the sentence "[which stays open]" in the proposed sheet text can be replaced by "there every finite plane multigraph occurs with positive probability".

## Section 7, step by step

*Step 0.* Finite plane graphs are tame, so the normal form exists. For the discs D(v,4ρ) to be disjoint every edge, loops included, has length > 8ρ, which Step 1 needs. Correct.

*Step 1.* For |z−v| = r ≤ 3ρ: κ = 1+(rγ′)′/(2r) ≥ 1−ε/(2ρ) on [ρ,3ρ] and κ = 0 on [0,ρ). rγ′ rises from −ρ² to −2ρε on [ρ,2ρ] (possible for 2ε < ρ) and equals −εr afterwards, so γ′ < 0 and |γ′| ≥ ε on [ρ,2ρ]. G is C^{1,1} because γ′ is continuous at ρ. (c): near the vertices ∂_yG = γ′(r)y/r; in the zone of interpolation F = χ(t)(√(t²+y²)−2ρ)+(1−χ(t))(t−2ρ), so y∂_yF ≥ 0; elsewhere ∂_yG = 0. (d) follows from the sign of φ_e′. Correct.

*Step 2.* q_η ≥ 0 by superharmonicity. {q_η > ε′} has compact closure in O_η, so Kato's inequality applies and gives Δq_η ≥ −2κ1_{O_η}. In O_η: ΔW_η = ΔG−2κ = −2. Off O_η: ΔW_η ≥ ΔG = 2κ−2 ≥ −2. The rest of ν_η is a positive measure on ∂O_η. Correct.

*Step 3.* (i) With τ the exit time from O_η∩D(z_0,4η): M = q(z_0) ≤ C E τ + P(exit through ∂D(z_0,4η))·M, and the complement of O_η in D(z_0,4η) contains, also at the mouth of a disc D(v,ρ), a region of size comparable to η next to the strip; so p_0 > 0 is uniform. (ii) standard. (iii) In the coordinates (t,y) the Laplacian of κ(e(t))(η²−y²) is −2κ(e(t))+O(η), because the curvature term is −k/(1−ky)·∂_y and ∂_y of the function is O(η); so Δr_η = O(η) with bounded first derivatives, |r_η| ≤ C_ςη³, and interior estimates on discs of radius η/8 give |∇r_η| = O(η²), D²r_η = O(η). Correct.

*Step 4.* In D(v,ρ/2): D²q_η = O(η²), so W_η is strictly concave there. For ρ/2 ≤ r ≤ ρ−η/2: ∂_rW_η = −r+O(η) < 0, so D(v,ρ−η/2) is invariant under the ascending flow and everything in it converges to m_v. In the strips the sign of y∂_yW_η for η/8 ≤ |y| ≤ η/2 is right because −2κy² ≤ −y² dominates C_ςη²|y|. In the box: the signs of ∂_tW_η and ∂_yW_η on the sides give a zero, and the field (∂_tW_η, −∂_yW_η) is strictly monotone, so the zero is unique; the cone |y−y′| ≤ |t−t′| is invariant. Between t = ρ(1+ς) and t = ρ−η the constants c and C′ do not depend on ς, so ς may be fixed first. At t = ρ−η, |y| ≤ η/4 one has |z−v| ≤ ρ−η+O(η²) < ρ−η/2. *Equivalence of Γ_η and Γ:* the branches at m_v are different trajectories, hence disjoint, and cross ∂D(v,ρ/2) near the radii in the same cyclic order; with the Schoenflies theorem in each D(v,ρ/2) and the graphs over t outside this gives the homeomorphism. Correct.

*Steps 5, 6.* R^{−2}U_{g_M}(Rz) = Re h(z)+(ν(D_0)/M)Σlog|z−w_j|−½|z|²: scaling correct. supp ν is disjoint from the open set O_η, so the kernels are smooth on E. Multiplicities of the w_j do not matter, since only a neighbourhood of R·E is used. The persistence of finitely many saddles, maxima and connecting trajectories, and the infinitely many occurrences, are as in the main theorems. Correct.

*Clarifications to add (optional).* (C1) F should be constant outside a large disc, so that ΔF is bounded. (C2) The order of choice is ε, then ς, then η. (C3) In Step 3(i) the closed strip has to include the small caps between the chord t = const and the circle |z−v| = ρ. (C4) Give the reason for "strictly concave": D²q_η = O(η²) in D(v,ρ/2), q_η being harmonic in D(v,ρ). (C5) An isolated vertex is covered: there q_η = 0 and m_v = v.

*Independent numerical test* (`ridge_check.py`), for the graph that matters most, **a loop with a pendant edge inside** (excluded as a patch): G as in Step 1 with ε = 0.1, ρ = 0.3, the Poisson problem for q_η solved on a grid. For η = 0.1 and η = 0.05: max q_η = 1.32η² and 1.33η²; O_η contains exactly two maxima (within 0.007 and 0.003 of the vertices) and two saddles (at the midpoints up to the mesh size); both ascending branches of the saddle on the loop end at v_0, those of the saddle on the pendant edge at v_0 and v_1; they stay within 0.003 and 0.0014 of the edges.

## Section 5.1

Expanding, the coefficient of |a_m|² on the right is m+½(m+1)+½(m−1) = 2m and the mixed terms add up to −(2n+1)Re(a_{n+1}ā_n), so the identity is correct; all series converge absolutely because Σn|a_n|² < ∞. If the right side vanishes, all a_n are 0. With c_m = a_m−a_{m−1} each pair of squares is ½n(|c_n|²+|c_{n+1}|²), so the right side is **Σ_{m≥1}(m−½)|c_m|²**, the shorter form in `blind_reconstruction_A.md`, §1.3. It also gives |∇V(z)| ≥ ½·(conformal radius of D at z). The second derivation, the monotonicity along geodesics and the extension to Σ_k|Φ_k′|² (with Σ_k∫|Φ_k′|² < ∞) are correct.

## Section 5.3

The formula for w_j(iy) is right: |iy−ω|²|iy−ω̄|² = y⁴+2y²(p²−q²)+(p²+q²)². Since v(iy) increases to U(s), the coefficient c−Σ(p_j²−q_j²) of y^{−2} is ≤ 0; c = ½·(normal second derivative of U at s)·|derivative of Ψ(−1/·) at 0|² > 0, because ∂Ω is analytic at s. The distance of p+iq to the imaginary axis satisfies sinh d = |p|/q (curvature −1). Correct.
(C6) If the two separatrices reach a from the same direction, w_j∘Ψ^{−1} need not be O(1+|log|z−a||), so Theorem 1′ cannot be quoted literally. The uniqueness argument still works in the disc, where |w_j| = O(1+log(1/(1−|ζ|))). "Uniqueness as in the proof of Theorem 1′" is the right wording.
(C7) The symmetric case needs only that Ω is symmetric: the tangential derivative of U at s is that of the symmetric function v, which is 0, plus 2Σp_j (in the coordinate −1/x), so Σp_j = 0. For n = 1 this gives p_1 = 0, against |p_1| > q_1.

## Section 6.3

`small_bulb_check.py` recomputes the examples from the coefficients rounded to four decimals, with an own formula for the derivative of U along the boundary and interval arithmetic for its sign.
- `bulb4.json` (n = 4, |Ω| = 4.5π): U is strictly monotone along both boundary arcs from s = Φ(−1) to a = Φ(1) (proved on a partition of [−1,1]); F(−1)−2Φ′(−1)² = 0.0575 > 0, so s is a nondegenerate saddle; Φ is univalent on the closed disc (grid value 0.118 against a Lipschitz error 0.033). The four zeros are inside. Since Φ is univalent in a neighbourhood of the closed disc, g is analytic near the closed bulb, and Runge's theorem with the persistence lemma gives the statement for the Gaussian entire function. **Verified.**
- `bulb2.json` (n = 2, |Ω| = 2.5π): the same three conditions hold, with F(−1)−2Φ′(−1)² = 0.0063 > 0 and 0.178 against 0.042. **Verified: a bulb may contain exactly two zeros.** For n = 1 only the symmetric case is excluded by a proof (§5.3).
- The general construction in the fourth version is right: on |ζ| = 1, Re(ζG_0′/G_0) = ½+n+Re ΣT_mζ^m = Re(ζΦ′Φ̄), so the normal derivative of U_g vanishes on ∂Φ(𝔻); the second condition −q′(π) > 2Φ′(−1)² says that the tangential second derivative of U at s is < −2.
- Both examples satisfy the condition of §5.3: sinh of the distance to the geodesic is 3.12, 2.77 and 3.23.
- `beta300.txt`: 300 zeros, symmetric; on a grid of 4·10⁵ points u′/sin θ ≥ 7.67, and −u″(π) = 868.85 > 601, as stated. (Checked in floating point only.)
