Curated by Paata Ivanisvili

# Hostile audit of the supplement for d = 3 (`blind_reconstruction_A.md`, Section 11b: Theorem 18)

**Audited text:** `blind_reconstruction_A.md`, md5 `491b58e95b4522b289db2881b5c2ce3b` (final version of 00:23 PT, 22 December 2026), Section 11b, together with everything it uses: Sections 1–5, 7.3–7.5, 8, 9, 11. Read twice, line by line, between 00:27 and 00:46 PT, Tuesday, December 22, 2026. The auditor is the author of `audit_hostile_A1.md` and the recorder of the target.

**Claim (Theorem 18).** For d = 3, 1 < p < 4/3 and *arbitrary* finite 1-separated sets of parameters and arbitrary coefficients, ‖Σc_PF_P‖_p^p ≤ CΣ|c_P|^p r². Hence for d = 3: Sph(p,3) for 1 ≤ p < 4/3 (N160), N159(b) for 1 < p < 4/3, N219 for 4 < q < ∞. Only deep input: ℓ² decoupling for the cone.

## 1. Verdict

**VALID.** No gap found. This is **one** check. By the rule of two checks nothing of it may be recorded before a second, independent one (blind reconstruction of "Theorem S for d = 3", or another hostile audit).

**Full range (my remark, checked):** the global part (Section 11b with 7.3–7.5) does not contain the exponent p. The exponent enters only through Lemmas 3 and 4 there and the relations E = λ^{2−p₀}, 1/(q₀−2) = (p₀−1)/(2−p₀), which hold for every pair of dual exponents. With Proposition 4.2 of `constructor_B.md` in place of Lemmas 3 and 4 the claim holds for d = 3 and 1 < p < 3/2 under (LS)₃ and (RS)₃, that is, on the basis of the manuscript of N158 and of Temur's estimate. Consequence, if the second check is positive: **N159, N160 and N219 are answered completely, for all d ≥ 2, in the whole conjectured ranges.**

## 2. Why d = 3 was open, and how the proof avoids the obstruction

For d = 3 the row sums Σ_{|P−P′|~R}|⟨F_P,F_{P′}⟩| ≲ u·rr′ have no decay in R, and with absolute values this is sharp (light ray; circle and hyperbola). The new step: contacts at distance ~H are *deleted* in phase space, at the resolution H^{−1/2} in angle and H^{2κ} in position. In every cell of phase space only the contributions of one cube of the previous scale are kept. This costs nothing in L² (constant exactly 1, plus H^{−1}), and the cost in L¹ is the proportion of deleted (parameter, direction) pairs. Lemma 20 bounds this proportion by H^{−1/100}. The steps H_{j−1} ≈ H_j^{1−γ} are repeated from X up to the radii; the product of the L² constants and the sum of the L¹ costs converge although the number of steps is unbounded.

## 3. What was checked

**Lemma 20 (the decisive count).** (1) From |t+⟨v,θ⟩| ≤ H^{3κ}, |v^θ| ≤ AH^{3κ}, |(v,t)| ≥ H^{1−4γ}: |v| ≥ H^{1−4γ}/3, ||v|−|t|| ≤ H^{0.002}, |ω(P,P′)−θ| ≤ H^{−1/2+0.001}; so a pair (P,P′) blocks at most CH^{0.002} directions. Hence a parameter that loses A²H^{−0.01} directions has at least n₀ = cA²H^{−0.012} ≥ H^{0.987} partners, almost all of the at most H^{1+η} points. (2) Good quadruples: at most CH^{−0.02}A² partners lie over a cap or near a circle, a fraction H^{−0.008}. (3) *At most H^{0.32} parameters P for a given good quadruple:* subtracting the four light-cone equations for P₀ and P = P₀+δ gives π_{ω_i}δ = μ_iξ+O(H^{0.0024}) with ξ = 𝗊(δ)/H and μ_i = H/(2t_i); the 4×4 determinant is ≥ cσ⁵ = cH^{−0.1}; so δ = ξw+e, |w| ≤ H^{0.101}, |e| ≤ H^{0.103}; inserted in Hξ = 𝗊(δ) this leaves two balls of radius H^{0.31}. Recomputed, correct; only the nondegeneracy at P₀ is used. (4) cNH^{−0.01}n₀⁴ ≤ N⁴H^{0.32} contradicts n₀⁴ ≥ H^{3.94}, N ≤ CH^{1.0001}. The margin is large (H^{3.33} against H^{3.94}).

**Lemma 21 (one merging step).** (a) In the cell (θ,𝗊) only the child 𝖢(θ,𝗊) survives; the sum over the cells of the squares is at most Σ_𝖢‖Σ_{P∈𝖢}g_P[h_P]‖² because 𝒱 is an isometry and 0 ≤ 𝖻 ≤ 1. Contributions with β_{P,θ} ∈ 100𝗊 from other children are killed since 10𝗊 ⊂ Ω_{𝖢,θ}; those with β_{P,θ} ∉ 100𝗊 are tails, ≤ H^{−20} by the H^J norm. (b) 𝖬_θ commutes with derivatives in (ρ,w) and is an L² contraction; interpolation between L² and H^J with μ = (N₃+4)/J keeps the error H^{−κ/2} although the H^J norms may grow. (c) The matching argument: a maximal matching between different children leaves unmatched points only in one child, so it has at least (n−n_*)/2 edges; every edge satisfies (11.2) because points of different children have distance ≥ H^{1−4γ}. The cost of a lost pair is Cr²A^{−2} by Lemma 1(a), which needs A² ≤ r. (d) as Lemma 12(iii).

**The ladder (Proposition 19).** H_j^{1−2γ} ≤ H_{j−1} ≤ H_j^{1−γ/2}; H_j ≤ r/8 for j < m; density ≤ H_j^η h in cubes of side H_j because U ≤ X^{1/C_*}; A_j ≥ 2A_{j−1}, also at the last step, since τ ≤ γ/100. The S_J norms grow at most like C^j ≤ (log H_j)^C. B_{N₃}(A_j,h^{(j)}) stays bounded: in a derivative of ∏𝗆_l at most |α| factors are differentiated, the others are in [0,1], and ΣA_l ≤ 2A_j. The points near the boundaries of the grid cubes are removed after a random translation; expected loss ≤ C_γkX₁^{−γ}M ≤ V^{−10}M; this is why C_* may depend on k, and k is fixed before C_*. One translation serves all X_i and all groups. (O1): ΣΣCH_j^{−κ/2}Σr² ≤ V^{−10}M. (O2): iteration of (a).

**Different groups (7.3–7.5).** Lemma 11: four slabs in general position meet in a set of diameter ≤ Cσ^{−5}T^{1/10}; so the rich entries of a list cover at most A²T^{−c₂} directions, whatever the list is; the bound is linear in the length of the list. Σ_Q T²𝗆_Q ≤ CΣr′², since P′ is in the lists of ≤ C(r′/T)² cubes. (7.15), (7.16): at a contact the amplitude of the small sphere is O(T^{−N₃}) on the relevant arc |ω−ω_*| ≤ 2T/√𝖽 ≤ 1/A; elsewhere stationary phase; the sum over 𝒢 is ≤ CT^{−1}r′². Step 3: different cubes of side T of one colour have |y−y′| ≥ 50T against |r−r′| ≤ T.

**Local part and level sets (Sections 3–5, 8).** Lemma 3: successive decoupling with loss D_i^ε at each scale, power −(d−1)/4+(d+1)/(2q₀) = 0. Proposition 5: L² step on cubes of side D², where the third coordinate a is bounded, so no curvature is needed and the kernel decays rapidly. Proposition 6 with the variant O^♯: the removed points cost λ^{−1}V^{−10}M ≤ λ^{−p₀}M. Order of the constants: δ → k → C_*(k) → B → X_i → B₀. No circle.

**Consequences.** Section 9 does not use d ≥ 4. [HNS2, Corollary 1.3] is stated for d ≥ 2. In [HNS, §10] the hypothesis d ≥ 4 is used only through Lemma 6.2, which is replaced by (11.1).

## 4. Attempts to break it

* *Light ray:* every parameter is in contact with all others, but in one direction only: nothing to pay. *Circle and hyperbola:* all pairs are light-like and all scalar products have size r²/R with the same argument; each parameter loses about √R of the ~R directions.
* *Numerics for Lemma 20.* Share of the pairs (P,θ) that are lost, resolution 1.5, density ≤ 3h, for H = 32, 64, 128, 256: circle × hyperbola 0.192, 0.131, 0.089, 0.061; ellipse × hyperbola (Dupin type) 0.170, 0.128, 0.098, 0.075; light cone of a point 0.041, 0.053, 0.032, 0.024; light ray 0.062, 0.040, 0.022, 0.012; random sets of maximal density 0.252, 0.188, 0.121, 0.067. Decay roughly like H^{−1/2}, much faster than needed. (Evidence only.)
* *d = 2:* the same count (triples in place of quadruples, about H^{1/2} directions in place of H) gives no contradiction, since N·(H^{1/2})³ < N³ for N ~ H. This agrees with the author's remark that d = 2 needs deeper arguments.
* *Necessary conditions:* the claimed range p < 4/3 and the conditional one p < 3/2 are inside p < 2d/(d+1).

## 5. Small remarks (no effect on validity)

1. Lemma 20: say that in a triple P is the first member, and that each (P,θ) has at most one partner as first member.
2. Proposition 19: C_* depends on k and on the absolute numbers γ, κ; X₁^{−γ} ≤ V^{−11} needs C_* ≥ 11/γ, and (O1) needs C_* ≥ 44/κ.
3. The final theorem should be stated with the convergence of the double integral, as for d ≥ 4 (`audit_hostile_A1.md`, F2).

## 6. Novelty and wording, if the second check is positive

New as far as I can tell: no endpoint bound for general functions, no case p > 1 of Sph(p,3) and no weak-type endpoint for the cone in ℝ⁴ is in the literature (Roos–Seeger, May 2026: "no such endpoint bound is currently available in dimensions two and three"; for d = 2 now Lai). The ideas "masks", "deletion in phase space", "list of tangent planes" are adapted from Lai's planar preprint, as the author says; the ladder with Lemma 20 is new.

* N160: "Sph(p,d) holds if and only if 1 ≤ p < 2d/(d+1), for every d ≥ 2" (d = 2: Lai; d ≥ 3: for p < 2(d+1)/(d+3) from decoupling alone, beyond on the basis of the manuscript of N158 and of Temur's estimate).
* N159: "(a) and (b) hold for every d ≥ 2 in the whole range", with the same sentence.
* N219: "the endpoint estimate holds for every d ≥ 2 and every p > 2d/(d−1)", with the same sentence.
