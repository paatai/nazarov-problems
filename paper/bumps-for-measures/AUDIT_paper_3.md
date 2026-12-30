Curated by Paata Ivanisvili

# AUDIT_paper_3: hostile paper audit of version 1.2 of "Bump conditions for arbitrary measures in the two-weight problem"

Status of this report: FINAL. Start 14:35 PT, end 15:39 PT, Tuesday 29 December 2026.

- **Object:** `paper/bumps-for-measures/main.tex`, version 1.2, md5 `edd6203e06ff727ccc7e76829da6b62b` (31 pages, 41 references).
- **Comparison:** version 1.1, md5 `8867853816293eb81a11d83783806604` (from the repository history).
- **Role:** hostile auditor (`targets/ROLES.md`).
- **Read:** the whole of `main.tex`; `REVISIONS.md`, `STATUS.md`; from `targets/bumps-no-exact/`: `constructor_A_v2.md`, `blind_reconstruction_A.md`, `audit_hostile_A.md`, `audit_hostile_A_supplement.md`, `cross_check_additions.md`, `AUDIT.md`; the originals listed in Section 4.
- **Programs:** `code_audit3/` (four programs with outputs; evidence only, no verdict depends on them).

## 0. Verdict

**ACCEPT WITH FIXES.** Every fix is given in Section 6 as a pair old text → new text in LaTeX.

- **Mathematics.** All statements and proofs of Section 9 (Theorem 9.1 to Remark 9.18), Theorem 1.6 and Section 10 were derived again line by line. I found no gap and no false theorem, lemma or proof. All eight places in `REVISIONS.md`, E3, where the writer changed an argument of the sources, are correct. No proof has to be changed.
- **One false sentence**, in the abstract, with an echo in three places of the text: the decay of ⟨μ⟩_Q⟨ν⟩_Q at the singular parts is false for measures with common atoms (μ = ν = δ₀). Theorems 1.6 and 9.15 exclude common atoms; the abstract does not.
- **One wrong credit:** the inequality with M³ in place of M for p = 2, and its failure with M², are due to J. M. Wilson (1989) and not to C. Pérez (1994).
- **No overclaim in the theorems.** The introduction can say more clearly what is not excluded (conditions "for some ψ", numbers computed from both measures) and that for finite measures one of the conclusions has a trivial reason.
- **Unchanged parts** of version 1.1 are unchanged; numbers, references and compilation are in order; the quotation from Nazarov's preprint is exact.

| Fix | Place | Class |
|---|---|---|
| 1 | abstract: "for measures without common atoms" | required, major in the text (false sentence) |
| 2 | "every sufficient condition": Section 1.3, after Theorem 9.15, Section 10(1) | required, minor (same reason) |
| 3 | Section 1.4, "Necessary conditions": Wilson; new reference | required, major in the description of the literature |
| 4 | Section 1.3: "Each of the conditions above" | recommended |
| 5 | Section 1.3: what Theorem 1.6(a) does not exclude | recommended |
| 6 | Section 1.3, last paragraph: finite measures, local version | recommended |
| 7 | Section 1.4: Treil's name for the necessity of the condition with two Poisson averages | recommended (credit) |
| 8 | after Lemma 9.5: finite averages with a tail | minor |
| 9 | remark on A_∞ weights is well known | optional |
| 10 | Section 9.2: conditions with one tail for n ≥ 2; new reference | optional |
| 11 | Section 1.4: preprint of 22 December 2026 for all p; new reference | optional |
| 12 | after Proposition 9.12: one pair violates all sufficient conditions of the paper | optional addition |

With Fixes 1–3 the paper is acceptable. Fatal: 0. Major: 0 in the mathematics, 2 in the text (Fixes 1 and 3). All required fixes concern the text around the theorems.

## 1. Section 9, line by line

Every step was derived again by hand. "OK" means: correct as written, with all hypotheses of the quoted statements checked.

**Conventions (before 9.1).** Division by a constant, symmetry of 𝓑 (the truncated kernel of the adjoint is the adjoint of the truncated kernel; the kernel conditions (1.3) are symmetric), no common atoms if [μ,ν]_{β,γ} < ∞: OK. If no cube has μ(Q)ν(Q) > 0, then μ = 0 or ν = 0 and the pair is in 𝓑, so the convention for the empty supremum does no harm.

**Theorem 9.1, Corollary 9.2, Remark 9.3.** The corollary follows from the theorem because 𝓑 ⊂ 𝓑_𝒯 turns "necessary for 𝓑_𝒯" into "necessary for 𝓑"; the empty family is covered by (a). Remark (2): N₂(μ|_Q,ν|_Q) ≤ N₂(μ,ν), and monotone convergence gives the supremum. Remark (3): if (1.1) fails for one pair in 𝓑_𝒯, no pair of bumps is necessary, so the statement is empty; correct. OK.

**(9.1).** 𝒫_Q(σ) ≥ (1+√n/2)^{-2n}⟨σ⟩_Q; Σ_k2^{-kn}⟨σ⟩_{2^kQ} = |Q|^{-1}Σ_k4^{-kn}σ(2^kQ), comparable with 𝒫_Q(σ). OK.

**Lemma 9.4.** a_j ∉ F and F closed give dist(a_j,F) > 0; Q_j is half-open, so S_j ⊂ Q_j for small ε_j; 0 < V_σ(a_j) < ∞, so t_j is finite and positive. Local finiteness: (9.2) is used with r+√n, not with r; this is what the text does ("|a_j| ≤ r+√n"). |x−y| ≥ ½|a_j−y| for x ∈ S_j, y ∈ F: OK. (9.3) is the square of a Hilbert–Schmidt norm, so all kernels with |K| ≤ C_K|x−y|^{-n} are covered, uniformly in δ, in both directions. Repeated cubes Q_j and overlapping S_j do no harm. OK.

**Lemma 9.5.** (a) The negation of the claim gives for every j a pair (Q_j,a_j) with the constant 4^j; β_{Q_j}(σ) may be ∞, but V_σ(a_j) is finite. Then β_{Q_j}(σ)γ_{Q_j}(τ) > 4^j|Q_j|V·2^{-j}|Q_j|^{-1}V^{-1} = 2^j. Only the necessity for one pair is used, and no uniform constant in the definition of "necessary". For γ the pair (τ,σ) is needed, and Lemma 9.4 provides it. The version for densities uses only the pairs (σ,τ), (τ,σ), and both have densities. (b) (ℓ+|y−x_Q|) ≤ C(n)κ^{-1}|a−y| because |a−x_Q| ≤ √nℓ. OK. This replaces the point masses of the sources; the change is correct.

**Text after Lemma 9.5.** Correct if the numbers 𝒫_Q(σ) are finite; see Fix 8.

**Proposition 9.6.** (μ,ν) ∈ 𝓑 has no common atoms, so Proposition 8.1 applies. R_i ⊃ R_j for i ≥ j+3 in one lattice: ℓ(R_i) ≥ 8·2^jℓ > 6·2^jℓ > ℓ(R_j), both contain Q, side lengths are powers of 2. So the cubes of a chain that are strictly smaller cover at most 2^{-n} ≤ ½. Kernel: if x or y is outside 2^{j−1}Q, its distance to x_Q is ≥ 2^{j−2}ℓ, so 2^jℓ ≤ 4(u(x)+u(y)) ≤ 8u(x)u(y)/ℓ and |R_j| < (48u(x)u(y)/ℓ)^n. With f = g = u^{-n}1_{B(0,r)}: c ℓ^n‖f‖²‖g‖² ≤ 3·2^nN‖f‖‖g‖; dividing is allowed for large r because μ,ν ≠ 0, and r → ∞ gives the claim and the finiteness of both numbers. OK.

**Lemma 9.7.** ℓ+|x−x_Q| ≥ d on E in both cases of the maximum; the sums converge because s < 2n and s > 0; the balls B(x_Q,2^jd), j ≥ −1, are admissible for ν; d^{-s} ≤ ℓ^{-2n}d^{2n−s} because d ≥ ℓ; the product of the bounds is ℓ^nd^{s−2n}·ℓ^{-n}d^{2n−s} = 1. Cubes far from E that contain an atom of ν are covered by the inner integral. OK.

**The pair for n ≥ 2.** Masses: Σ_k2^{k(n−1)}2^{-k(n+1)} = Σ4^{-k}. (i) |z_I−y| ≥ 2^{-k} ≥ 2δ gives χ = 1; the kernel is positive on E because the first coordinate of z_I−y is 2^{-k}; the lower bound is 2^{-k}·2^{k(n+1)}·2^{-k(n−1)} = 2^k; every generation contributes the same amount. (ii) 2^{-k} < |x₁|+ρ ≤ dist(x,E)+ρ ≤ 3ρ because E lies in {x₁ = 0}; 2^{k+1}ρ+1 ≤ 5·2^kρ; Σ_{2^{-k}≤3ρ}4^{-k} ≤ 12ρ²; exponent n+1 = 2n−s. (iii) h < −ℓ/4: a = (h,x_{Q′}) belongs to the half-open cube. h ≥ −ℓ/4: h+ℓ ≤ 3(h+ℓ/2), so at most two numbers 2^{-k}; spacing ≥ ℓ/4 and a half-open side of length ℓ give at most 4 points per coordinate; the distance from U₀ to the complement of U is min(ℓ/8,ℓ/4); |U₀| = (ℓ/4)(ℓ/2)^{n−1}. The volume argument is correct, for cubes of every size. OK. (The distinguished coordinate is x₁ instead of x_n: harmless.)

**Lemma 9.8.** (a) Two intervals are separated by a gap of length 2·4^{-j−1} ≥ 2·4^{-k}, j < k; three intervals would need the length 5·4^{-k}. (b) B(x,ρ) has the length 2ρ < 2·4^{-k}; 2·2^{-k} = 4(4^{-k−1})^{1/2}. (c) If no component of Q∖[0,1] has length ≥ ℓ/4, then |Q′| > ℓ/2. |Q′| > 4·4^{-k}, so Q′ contains even three closed cells [i4^{-k},(i+1)4^{-k}]; two adjacent cells have distance 0 < 2·4^{-k}, so by (a) they are not both in 𝓘_k; the end points of the gaps of the generations j < k are multiples of 4^{-j−1}, hence of 4^{-k}, so V lies in one closed gap. V∩E contains at most the end points of V, and D has at most four points in the gap. The excluded part of V is at most 2·(1/16)+4·(2/16) = 5/8. Points of E ∪ D outside of V are at least as far away as the end points of V, which are at distance ≥ |V|/16 from a. |V|/16 = 4^{-k}/16 ≥ |Q′|/256 ≥ ℓ/512. So the common statement for both Cantor pairs (E3, item 3) is correct. (The hypothesis on D is used only through "at most four points per gap"; for Theorem 9.14, D = Y ∪ Z has exactly four.)

**The pair for n = 1.** h′ ≤ −2^{-k}·16^k = −8^k on J_I; the two points have distance 4^{-k−1} and lie in J_I; 8^k4^{-k−1} = ¼2^k; so one value is ≥ ⅛2^k in modulus. dist(z_I,E) = ½4^{-k−1}. (i) χ = 1 for δ ≤ 4^{-k}/16; 2^k·8^{-k}·4^k/64 = 1/64 per generation. (ii) ⅛4^{-k} ≤ ρ+dist(x,E) ≤ 3ρ, so 4^{-k} ≤ 24ρ, I ⊂ B(x,25ρ), 4·(25ρ)^{1/2} = 20ρ^{1/2}; exponent 3/2 = 2n−s. (iii) Lemma 9.8(c). OK.

**End of the proof of Theorem 9.1.** Lemma 9.5(b) is applied to μ° for β and to ν° for γ, with F = supp μ°, supp ν° ⊂ F₀; Lemma 9.7 with the larger one of the two growth constants. The constants depend on (β,γ) and not on Q. OK.

**Remark 9.9.** The proof uses necessity only for pairs with (9.3) finite. The class in the example contains all these pairs (Cauchy–Schwarz inequality) and not (μ°,ν°). "Borel, defined for all x ≠ y" is there, as required by S3 of the sources. OK.

**Lemma 9.10.** For i < j both |y_i−x_j| and |y_j−x_i| are at least R_j−R_i−½, so M ≤ Σ_j(j−1)4^{-j}. Q_j contains the first coordinates [R_j−¼,R_j+¾), hence only the atoms x_j and y_j. Diagonal term: |K_δ(y_i,x_i)| ≤ 2^nC_K. OK, uniformly in δ and for every T.

**Theorem 9.11.** β̄ = sup_αβ^α is a bump; β^α_Q(μ)⟨ν⟩_Q ≤ Φ_α(β^α_Q(μ),γ^α_Q(ν)) is uniform in α, so (β̄, averages) and (averages, γ̄) are necessary pairs, and Lemma 9.5(b) may be applied to them (E3, item 4: correct). 𝒫_Q(μ°), 𝒫_Q(ν°) are finite because the measures are finite, so all β^α_Q(μ°), γ^α_Q(ν°) are finite and positive with product ≤ C₀. In the second step monotonicity in both variables and β^α_{Q_j}(μ) ≥ a_j are used. OK. For a family of conditions that are not uniform in α apply the theorem to each α.

**Proposition 9.12.** (a) The averages on Q_j are equal to a_j, b_j, so no monotonicity of F is needed; Theorem 1.1(b) has no common atoms and satisfies (1.1). (b) θ(2^j) ≤ M for all j ≥ 1 and monotonicity give θ ≤ M on (0,∞), and ∫₁^∞dt/(tM) = ∞. The use of Lemma 9.10 in place of the explicit points 8^je is correct (E3, item 5). The sentence on densities is correct: in Example 6.1 the densities satisfy (1.2) with Φ_i(t) = t², and the averages on I_j are 2^j, 2^{-j}. OK. More is true, see Fix 12.

**Remark 9.13.** (1) If [μ,ν]_{β,γ} < ∞ and μ,ν ≠ 0, then both factors are finite on some cube, so (μ,ν) = (μ₀,ν₀). (2) Rational cubes determine a locally finite measure (rational boxes are finite unions of them); with a well-ordering of 𝒩 of the length of the cardinal of the continuum, fewer than continuum many cubes are used at each step. A cube is assigned to at most one pair, so β²_Q, γ¹_Q are well defined, and both products are ∞ only for the pair itself. For common atoms the minimum is at least ⟨μ⟩_Q⟨ν⟩_Q. OK.

**Theorem 9.14.**
*Step 1.* The points are at 1.4, 1.8, 2.2, 2.6 in the gap (1,3), in units of 4^{-k−1}; (9.5) also holds for points of different gaps (each point is at distance ≥ g/10 from the ends of its own gap). The projections of the cubes B_p to the axis are disjoint for η ≤ 1/40. (9.6): I contains 2^{j−k} intervals of 𝓘_j for j ≥ k and no point of Y_j for j < k; the series telescopes. Total masses 2 and 2Σ(k+1)4^{(1−2n)k}.
*Step 2.* 4^{-j}/10 ≤ 4^{-i} gives 4^{i−j} ≤ 10 < 16, so j ≥ i−1. The interval [p−r,p+r] has length ≤ 2·4^{-i′}. The geometric series with the factor j+1 is at most C(i′+1)4^{(1−2n)i′}. L(r) and i′+1 are comparable, also for i = 0. The passage from centers p ∈ E to centers s with dist(s,E) ≤ Ar costs a constant C(n,A). OK (E3, item 6).
*Step 3.* Q meets B_y and B_z, and s, y′, z′ ∈ J. From (9.5): g(p) ≤ 20(|p−s|+ℓ) ≤ 20·513|p−s|, so η ≤ 1/20520 is small enough for ηg(p) ≤ ½|p−s|. The other coordinates of x do not matter. g(y) ≤ 20ℓ, dist(s,E) ≤ 41ℓ. The sums: Σ_j(j+1)2^{j(1/2−2n)} and Σ_j2^{-j/2} converge; L(2r_j) and L(r_j) are comparable. Product ℓ^{2n}·ℓ^{1/2−2n}L(ℓ)^{-1}·ℓ^{-1/2}L(ℓ) = 1, for cubes of all sizes. OK.
*Step 4.* The same point x is used for both measures; it is outside of both supports. OK.
*Step 5.* |(x−x′)−(z−p)e₁| ≤ (√n/2)η(g(z)+g(p)) ≤ 10√nη|z−p|. The constant C in |U−G| ≤ CηH_k comes from μ₁ alone, so there is no circle in the choice of η. h is decreasing on both half-lines and z_I^± lie on the same side of every p ∈ Y; the terms with p ∉ I are positive, those with p ∈ I give (n/10)4^{nk}μ₁(I) = (n/5)H_k. inf_{B_{z^-}}U−sup_{B_{z^+}}U ≥ (n/10)H_k gives |U| ≥ (n/20)H_k on one whole cube. 2^kb_kH_k² = 1/(k+1). Truncation: |x−x′| ≥ 4^{-k}/20, so for each x the truncated value is c_nU(x) for small δ; Fatou's lemma. OK.
*Step 6* and the quantifier "for all measures μ and ν with densities": OK; the empty family is included.
*Remark on A_∞ weights:* μ(E_Q) ≥ cμ(Q) gives the packing; in Section 4 the bound becomes 4·sup⟨μ⟩⟨ν⟩·Σμ(Q) ≤ Cμ(R). Correct, but well known (Fix 9).

**Theorem 9.15.** (8.1) with p = 2: the square of the sum is at least the sum of the squares, and ⟨μ⟩_Q²ν(Q) = ⟨μ⟩_Q⟨ν⟩_Qμ(Q); the second inequality gives the version with ν(Q). For x ∈ Z where the product does not tend to 0, infinitely many of the cubes P ⊃ Q lie in one lattice, and ⟨μ⟩_P⟨ν⟩_P ≥ 36^{-n}⟨μ⟩_Q⟨ν⟩_Q; countably many Borel sets cover these points, so one of them has positive measure. |Y| = 0 gives O_P. 𝓕(P) covers Y∩P because small half-open cubes that contain x lie in the open set O_P. Every cube of 𝒮_j, j ≤ k, contains or misses a given cube of 𝒮_k, so a cube strictly inside P ∈ 𝒮_k belongs to 𝒮_j with j > k and lies in a cube of 𝓕(P); the families 𝒮_k have no common cubes. So finite subfamilies are sparse. μ(R) < ∞. The K generations give ½Kημ(Y∩R) ≤ Cμ(R). It is indeed not needed that ⟨μ⟩_P → ∞ (E3, item 7). OK. The sentence after the proof: Fix 2.

**Theorem 9.16.**
*(a), the function v.* {Mμ > t} is open for t ≥ 0, so v is Borel. (9.13) uses only Mμ(x₀) < ∞. Weak type for the finite measure μ|_{B(0,r+√n)}. v is bounded on B(0,r) because one cube Q ⊃ B(0,r) has μ(Q) > 0. If ⟨μ⟩_Q = 0, then ⟨μ⟩_Qsup_Qv = 0. OK.
*(a), the pairs.* Differentiation of measures is quoted for balls; Q(x,t) contains the ball B(x,t/2), so it applies to centered cubes. m_j < ∞ by (9.13), m_j → ∞; t_j → 0 because h_x is bounded on [ε,∞); (9.14) holds because t ≥ t_j ≥ 2^{-j}. (9.15): if ℓ(P) ≥ t, points of P are at distance < (3/2)ℓ(P) from x in the maximum norm, and 4ℓ(P) ≥ t_j; if ℓ(P) < t, then P ⊂ Q(x,4t) and μ(Q(x,4t)) ≤ 2·4^n|Q|⟨μ⟩_Q. On the good half of Q we have 0 < Mμ ≤ Λ⟨μ⟩_Q < ∞, so v = 1/Mμ there. For large j the cubes lie in the open ball B, so 1_Bv = v on them. Theorem 9.15 needs (μ,1_Bv dx) ∈ 𝓑 for the contradiction, nothing else. OK (E3, item 8).
*(b).* sup_Qv = 1/inf_QMμ because 0 < inf_QMμ < ∞; (9.11) is used for u = v and u = 1_Bv, both locally bounded and Borel; for the second one only cubes with ∫_Q1_Bv > 0 occur in the supremum. For the second statement only the given ε is used. OK.
*(9.16).* Linear interpolation of the corners gives nested half-open cubes with ratios ≤ 2; σ(P_i) ≥ σ(P) > 0. OK.
*(c).* A half-open cube of side r that contains 0 lies in (−r,r)^n; λ^n = r^n⟨δ₀⟩_P. Homogeneity is not used. OK.
*(d).* Different elements of 𝔸 are different multiples of 3, so G_{k,i′} misses G*_{k,i} (i′ ≥ i+3: i′ > i+2; i′ ≤ i−3: i′+1 < i−1). (9.17) and its use for k < 0: with κ = −k, 𝐦^{4^κ,4^κi} = 2^{-κn}Σ_{i″}𝐦^{1,i″+4^κi}, and i″+4^κi runs through 𝔸^n once; so 𝐦_∞ = 2^{κn}Σ_i𝐦^{4^κ,4^κi}. (9.18): 2^{-kn}·λ^{-n} with λ = 4^{-k}. If Q meets G_{k,i} and ℓ(Q) ≤ 4^{-k}, then Q ⊂ 4^{-k}(i+(−1,2)^n); 12 ≤ 2⁴. M𝐦_∞(x₀) ≤ 4^n2^{-jn} ≤ 2^n. "All cubes": hyperplanes are 𝐦-null sets, so 𝐦(int Q) > 0; 𝐦 and 𝐦_∞ agree on G*_{k,i} for G_{k,i} ⊂ [0,1]^n. OK.

**Remarks 9.17, 9.18.** (1) OK. (2) The component of the integral in the direction x/|x| is ≥ μ(B(0,ρ))(|x|/2)(3|x|/2)^{-n−1}; each dyadic annulus contributes at least a fixed constant; for fixed δ the truncation has no effect for large |x|. OK. 9.18: Orlicz norms satisfy (9.12) with C₀ = 2^n; the bump with ψ₀(ℓ(Q)) is ≥ ⟨σ⟩_Q because C_A ≥ 1 and ψ₀ ≥ 1, homogeneous of degree 1, finite, and the packing holds because the cubes of one side length in a lattice are disjoint. The hypothesis "monotone up to constants" is named; it cannot be omitted (Example E of `cross_check_additions.md`). OK.

**Section 10.** (1), (2), (3) are correct with Fix 2. In (3) "a family of conditions" means again that all are required (Corollary 9.2).

**The eight places of `REVISIONS.md`, E3:** all eight changes are correct; see the paragraphs above (1: pairs and Theorem 9.14; 2: Lemmas 9.4, 9.5; 3: Lemma 9.8; 4: Theorem 9.11; 5: Lemma 9.10 and Proposition 9.12; 6: Theorem 9.14; 7: Theorem 9.15; 8: Theorem 9.16).

**Result of Section 1: no gap, no false statement in the theorems, lemmas and proofs of Section 9.**

*Attempts to refute that failed:* necessary bumps larger than the average with a tail on the pairs (excluded by Lemma 9.5); common atoms (excluded by the definition of 𝓑, but not in the abstract: Fix 1); cubes that meet the supports only near the end points of the Cantor set, very large and very small cubes; measures with 𝒫_Q = ∞ (Fix 8); infinite measures with Mμ ≡ ∞ in Theorem 9.16 (excluded by the hypothesis); the first Riesz transform alone for n ≥ 2 (empty, said in Remark 9.3(3)); points of the boundary of Q in Theorem 9.16(c) (excluded by "interior").

## 2. Theorem 1.6, abstract and introduction against what is proved

| Statement in the abstract or in Section 1 | Proved in | Judgement |
|---|---|---|
| Abstract: no condition of this form is both sufficient and necessary; one pair satisfies every necessary one | Theorem 9.1 | true for measures without common atoms; **qualification missing (Fix 1)** |
| Abstract: "not even for weights" | Theorem 9.14 | true; for weights another pair is used and "necessary" is tested on weights only, as Theorem 9.14(b) says |
| Abstract: if all operators are bounded, ⟨μ⟩_Q⟨ν⟩_Q → 0 at almost every point of the singular parts | Theorem 9.15 | **false with common atoms (Fix 1)**; true without them |
| "every" bump: "Nothing else is assumed" | Lemmas 9.4, 9.5 | true; only β_Q(σ) ≥ ⟨σ⟩_Q is used, and necessity for pairs with a finite double integral (9.3) |
| "Each of the conditions above is equivalent to one or two conditions of the form …" | (1.6), θ nondecreasing | true for (1.2), (1.4), (1.5), (1.9) and Theorem 1.2(a), up to constants; not for the conditions in Theorem 1.5(a) (Fix 4) |
| Theorem 1.6(a), one pair for all necessary pairs of bumps; no family, all of them required | Theorem 9.1, Corollary 9.2 | true, not overclaimed; "all of them required" is in the statement |
| Theorem 1.6(a), "also true if only measures with densities are considered" | Theorem 9.14 | true |
| Theorem 1.6(b) | Theorem 9.15 | true (𝓑 excludes common atoms) |
| "Alternatives, such as one of two conditions in each cube, are not excluded" | Remark 9.13 | true, incomplete: conditions "for some ψ", as in Theorem 1.5(b), and numbers computed from both measures are not named (Fix 5) |
| Sets of operators that contain the first Riesz transform | Corollary 9.2, Theorem 9.14 | true; empty for n ≥ 2 and this operator alone (Remark 9.3(3)); reference to it in Fix 5 |
| "never both sufficient and necessary; … it remains open-ended" | – | true for conditions that are all required; fair |
| "every sufficient condition excludes the pairs …" | Theorem 9.15 | true only if "sufficient" means "implies (μ,ν) ∈ 𝓑" (Fix 2; three places) |
| β_Q(μ)/⟨μ⟩_Q is unbounded, "for example a finite singular measure" | Theorem 9.16(b) | true; for finite μ the reason is trivial and not the singular part (Fix 6) |
| β_Q is infinite for point masses in the interior of Q | Theorem 9.16(c) | true; all hypotheses (translations, dilations, monotone up to constants, γ dominated by the supremum norm, sufficiency) are named |
| By duality ∫\|Tf\|²dμ ≤ C∫\|f\|²Mμ dx fails for some T | Theorem 9.16(a) | true: T_μ: L²(μ) → L²(v dx) is unbounded for some T; put f = gv in the adjoint inequality |
| Section 1.5, idea of the proofs | Sections 9.2–9.6 | correct |
| "What is new" | – | fair, with Fix 3 and, optionally, Fix 9 |

**Overclaims.** "Every bump" is justified, because the bumps are arbitrary functionals. "All operators": Theorem 1.6 is about the boundedness of all T_μ, and nothing is claimed about one operator beyond Corollary 9.2; for n = 1 the corollary does cover the Hilbert transform alone. "Not even for weights" is justified for the class of all pairs of weights; for A_∞ weights the condition (1.1) is exact, and the paper says so after Theorem 9.14. "Alternatives versus families" is stated correctly in Theorem 1.6(a), Remark 9.3(1) and Remark 9.13, and can be more visible in the introduction (Fix 5). The only false sentences are those named in Fixes 1 and 2.

## 3. Unchanged parts, numbers, references

*Unchanged parts.* A line-by-line comparison of the two versions (`git diff`, and a separate comparison of all lines) shows: exactly 12 of the 851 lines of version 1.1 are not in version 1.2, and all of them are listed in `REVISIONS.md`, E1 and E2: the abstract (two sentences added), "What is new", the overview of the sections in Section 1.5, "neighbors" in Section 3.3, the last sentence of Remark 6.4, one sentence in Section 7, the titles of Sections 8 and 8.1 with labels, and the title and three lines of the old Section 8.3 (now Section 10). Everything else is insertion. **No statement and no proof of version 1.1 was changed.** The old text of Section 8.3 that was dropped (the product tends to 0 under the sufficient conditions) is contained in Theorem 9.15.

*Numbers.* Both versions were compiled and the numbers in the `.aux` files compared. All labels of version 1.1 have the same number in version 1.2 (one label, of the old Section 8.3, is gone). New are Theorem 1.6, (1.11), and everything in Sections 9 and 10: Theorem 9.1 to Remark 9.18, (9.1) to (9.18). All references are defined, no label occurs twice, all 41 items of the bibliography are cited, and the order of the bibliography is alphabetical. The references in the text to numbers in Section 9 were checked one by one; they point to the right statements. Numbers of references changed as said in `REVISIONS.md`.

*What was not audited again.* Sections 2–8 were read, but only the results that Section 9 uses were derived again: Lemma 2.1, the computation in Section 4, Lemma 5.1(a), Lemma 5.3, Proposition 8.1 and Corollary 8.2, all correct. For the rest the two audits of version 1.1 stand.

*Records.* The md5 sums of `main.tex` and `main.pdf` in `STATUS.md` are correct.

*Consistency of the new with the old text.* The new examples agree with Section 6 and 7: for μ = δ₀ Theorem 9.16(a) gives v = |x|_∞^n, the example of Section 7; Remark 6.4 and Theorem 9.16(c) agree; the pairs of Section 8.1 are outside of 𝓑 by both arguments (Proposition 8.1 and Theorem 9.15). Only the sentences in Fixes 1 and 2 disagree with Section 8.2 (common atoms).

*Layout.* Pages 1, 4, 5, 19, 20, 22, 24, 27, 30 were looked at; no defects.

## 4. Credits and the quotation from Nazarov's preprint of 1997

*Nazarov's preprint.* Read: the PostScript file `Sarason.ps` (17 pages, time stamp "TeX output 1997.11.23:1513", md5 `bf43d65e261ed82a50d11832fdc9bd69`), from a copy that an earlier reader of this project had saved in the temporary folder of this machine; the web archive refused my own request (error 429), and the old address at the university answers automatic requests only with a protection page, so I did not download the file independently. The availability service of the archive confirms a copy (8 September 2006) under the address given in the paper.
- **The quotation is exact.** §0: "It is a pity that … the Sarason conjecture is false. And actually it is much worse than just false: it is misleading in the sense that, as we shall see below, no slight modification of the Muckenhoupt condition can be necessary and sufficient simultaneously." Title, year and section number are correct.
- "He constructed weights whose averages over the two halves of every interval are almost equal. For such weights this condition is equivalent to (1.1)": correct, §1 (δ-smooth weights; "the conditions (∗) and (∗∗) coincide").
- The preprint attributes the necessity of the condition with two Poisson averages to Treil: Fix 7.

*Other new citations* (opened: the arXiv versions, downloaded again, and the author's version of [Pe94], from the copy of an earlier reader):

| Citation | Result |
|---|---|
| [CU, §6] "bump conditions are not necessary" | correct, first paragraph of Section 6 |
| [Sl, Theorem 1.2] | correct; "of the known sufficient type" = (1.5) and (1.7) there |
| [LSU, Proposition 2.1] | correct (no common point masses) |
| [LSU, §§10.1, 10.2], the pair for n = 1 | correct: Cantor measure ω and σ̈ with the masses (2/9)^k at the points with Hω = (3/2)^k; "can be seen to satisfy the A₂ condition", ∫\|Hω\|²dσ̈ = ∞; with base 4 the masses 8^{-k} are the same choice |
| [NiT, Theorem 2.1] | paper not opened; confirmed by the introduction of [LSU] |
| [L17, §1.4, Theorem 9.1(1), §9.4.1] | correct (w = δ₀, σ = x1_{[0,∞)}dx in §9.4.1) |
| [Pe94, Theorem 1.1] | the example with 1_{(−1,1)} is in the proof; **the case p = 2 of the theorem and of its sharpness is due to Wilson: Fix 3** |
| [TV, §1] in Section 10 | correct |
| Bibliographic data of the six new items | all agree with Crossref (volume, number, pages, year, DOI) |

*Wilson's paper:* the site of the publisher could not be opened from here; a text version of the paper, found by a web search, was read (Section 3, with the statement for p = 2 and the remark that Theorem 3.3 fails for p = 2, with the Hilbert transform and the density 1_{(0,1)}), and the statement agrees with the introduction of [Pe94] and with D. Cruz-Uribe, C. Pérez, *Two weight extrapolation via the maximal operator*, Section 2.2. There is an erratum of one page (Trans. Amer. Math. Soc. 321 (1990), 415), which I have not seen.

*Novelty.* A short search (two-weight problem with "necessary and sufficient" bumps; "tends to zero" at the singular parts; "one-cube conditions") gave no earlier statement like Theorem 9.1, 9.11, 9.14, 9.15 or 9.16. Related, but different: D. Cruz-Uribe, J.-O. MacLellan, arXiv:2004.08988 (necessary conditions for pairs of measures, one operator). The phrase "as far as we know" is appropriate.

*Rules.* No names of companies apart from the prescribed sentence in the acknowledgments, no e-mail addresses, author line correct.

## 5. Compilation

Copy of `main.tex` in /tmp, three runs of `pdflatex -interaction=nonstopmode`: exit code 0, 31 pages, no error, no warning, no undefined or multiply defined reference, no overfull or underfull box. The text of the PDF is identical with the text of `main.pdf` in the repository. The PDF data contain the correct author line, and the fields for the program are empty.

With Fixes 1–3 only, and with all twelve fixes, a copy also compiles without any warning; it has 31 pages in both cases. The bibliography then has 42 items (Fixes 1–3) or 44 items (all fixes).

## 6. List of fixes (old text → new text)

Every old text occurs exactly once in `main.tex` (md5 above). In every pair the first block is the old text and the second block is the new text. The program `code_audit3/apply_fixes.py` reads the pairs from this file, applies them to a copy and checks that each old text occurs once.

### Fix 1 (required). Abstract: common atoms

The last new sentence of the abstract is false for measures with common atoms. For μ = ν = δ₀ we have K_δ(0,0) = 0, so all truncated operators are 0 and all T_μ are bounded, but ⟨μ⟩_Q⟨ν⟩_Q = |Q|^{-2} → ∞ at the point 0 (the paper says in Section 8.2 that common atoms are invisible for T_μ). For the same reason no condition of the form in the abstract is necessary if common atoms are allowed, and then the sentence before it is empty. Theorem 1.6 is not concerned, because 𝓑 contains only pairs without common atoms.

```latex
On the other hand, no condition of this form is both sufficient and necessary, not even for weights: there is a pair
```
```latex
On the other hand, for measures without common atoms no condition of this form is both sufficient and necessary, not even for weights: there is a pair
```
```latex
If all these operators are bounded, then $\ave\mu_Q\ave\nu_Q$ tends to $0$
```
```latex
If all these operators are bounded and there are no common atoms, then $\ave\mu_Q\ave\nu_Q$ tends to $0$
```

### Fix 2 (required). "Every sufficient condition"

The same omission in three places. The last paragraph of Section 8.2 contains a sufficient condition for the boundedness of all T_μ that admits common atoms, so "every sufficient condition, of whatever kind" is not true as it stands. "Sufficient" must mean: it implies (μ,ν) ∈ 𝓑.

```latex
The theorem also shows that every sufficient condition excludes the pairs for which $\ave\mu_Q\ave\nu_Q$ does not tend to $0$ at the singular parts.
```
```latex
The theorem also shows that every condition, of whatever form, that implies $(\mu,\nu)\in\cB$ excludes the pairs for which $\ave\mu_Q\ave\nu_Q$ does not tend to $0$ at the singular parts.
```
```latex
So every sufficient condition, of whatever kind, implies that the products $\ave\mu_Q\ave\nu_Q$ tend to $0$ at almost every point of the singular parts.
```
```latex
So every condition, of whatever kind, that implies $(\mu,\nu)\in\cB$ also implies that the products $\ave\mu_Q\ave\nu_Q$ tend to $0$ at almost every point of the singular parts. (Common atoms have to be excluded here: if $\mu=\nu=\delta_0$, then all truncated operators are $0$, but $\ave\mu_Q\ave\nu_Q\to\infty$ at the point $0$.)
```
```latex
By Theorem~\ref{thm:decay} every sufficient condition excludes the pairs for which $\ave\mu_Q\ave\nu_Q$ does not tend to $0$ at the singular parts.
```
```latex
By Theorem~\ref{thm:decay} every condition that implies $(\mu,\nu)\in\cB$ excludes the pairs for which $\ave\mu_Q\ave\nu_Q$ does not tend to $0$ at the singular parts.
```

### Fix 3 (required). Credit: the inequality with M³ for p = 2 is due to Wilson

The paper says that Pérez "showed that for densities it is true with M³μ in place of Mμ, but not with M²μ". Pérez himself attributes the case p = 2 to J. M. Wilson (author's version of [Pe94], Section 1: Wilson "shows that this estimate does not hold for p ≥ 2, and also that when p = 2, M²w can be replaced by M³w"). Wilson's paper, Section 3, has both statements for p = 2, the second one with the Hilbert transform and the density of an interval. Pérez's contribution is the general theorem (all exponents, M^{[p]+1} and M^{[p]}; Theorem 3.1 there: all Calderón–Zygmund operators) and another counterexample.

```latex
For $n=1$ and the density $\one_{(-1,1)}$ this inequality fails by an example of P\'erez \cite[Theorem~1.1]{Pe94}; he showed that for densities it is true with $M^3\mu$ in place of $M\mu$, but not with $M^2\mu$.
```
```latex
For densities it is known that this inequality is true with $M^3\mu$ in place of $M\mu$, but not with $M^2\mu$. This is due to Wilson \cite[\S3]{Wi}; P\'erez \cite[Theorems~1.1 and~3.1]{Pe94} extended it to all exponents and all Calder\'on--Zygmund operators, and in his counterexample $n=1$ and the density is $\one_{(-1,1)}$.
```
```latex
\bibitem{Wu}
```
```latex
\bibitem{Wi}
J.~M.~Wilson, \emph{Weighted norm inequalities for the continuous square function}, Trans. Amer. Math. Soc. \textbf{314} (1989), no.~2, 661--692, \href{https://doi.org/10.1090/S0002-9947-1989-0972707-9}{doi:10.1090/S0002-9947-1989-0972707-9}.

\bibitem{Wu}
```

### Fix 4 (recommended). "Each of the conditions above"

The sentence follows Theorem 1.5, whose conditions (for example Σa_k < ∞) are not of the form (1.11). Orlicz norms and ⟨σ⟩_QΛ_Q(σ) are bumps only up to a constant factor; this is said in Section 9, but it is needed here.

```latex
Each of the conditions above is equivalent to one or two conditions of the form $[\mu,\nu]_{\beta,\gamma}<\infty$.
```
```latex
Each of the conditions in Theorems~\ref{thm:onelog}--\ref{thm:joint}, and also \eqref{eq:orlicz}, is equivalent to one or two conditions of the form $[\mu,\nu]_{\beta,\gamma}<\infty$; constant factors do not matter, because a functional that is at least $c\,\ave\sigma_Q$ with $c>0$ can be divided by $c$.
```

### Fix 5 (recommended). What Theorem 1.6(a) does not exclude

Theorem 1.5(b) uses (1.9) "for some ψ and A". Such a condition is an alternative over infinitely many conditions, and it is not excluded by Theorem 1.6(a). The introduction names only "one of two conditions in each cube". The restriction to products of a number computed from μ and a number computed from ν (Remark 9.3(2)) should also be visible in the introduction, and the statement on sets of operators is needed for densities, too.

```latex
Alternatives, such as one of two conditions in each cube, are not excluded by (a); see Remark~\ref{rem:alternatives}.
```
```latex
Alternatives are not excluded by (a), for example one of two conditions in each cube, or a condition with a function $\psi$ that may be chosen after the pair is known; see Remark~\ref{rem:alternatives}. (For \eqref{eq:joint} and \eqref{eq:exact} such a choice does not help, by Theorem~\ref{thm:point}(d) and Proposition~\ref{prop:averages}(b).) Numbers that are computed from both measures at the same time are not excluded either; see Remark~\ref{rem:claims}(2).
```
```latex
that contains the first Riesz transform (Corollary~\ref{cor:nofamily}). For the question
```
```latex
that contains the first Riesz transform (Corollary~\ref{cor:nofamily} and Theorem~\ref{thm:weights}; see also Remark~\ref{rem:claims}(3)). For the question
```
```latex
or a family of such conditions, can be sufficient, as above, but never both sufficient and necessary;
```
```latex
or a family of such conditions that are all required, can be sufficient, as above, but never both sufficient and necessary;
```

### Fix 6 (recommended). Finite measures in the last paragraph of Section 1.3

The example "a finite singular measure μ ≠ 0" illustrates the statement badly: for finite μ ≠ 0 the quotient is unbounded for a simple reason, the large cubes, and also without a singular part (Remark 9.17(2)). The statement that uses the singular part is the local one in Theorem 9.16(b).

```latex
Then $\beta_Q(\mu)/\ave\mu_Q$ is unbounded. If $\beta$ is in addition invariant
```
```latex
Then $\beta_Q(\mu)/\ave\mu_Q$ is unbounded. (For finite $\mu$ this is true also without a singular part, because of the large cubes; see Remark~\ref{rem:hypotheses}(2).) There is also a local version: if $\mu_\sing(B)>0$ for an open ball $B$, and if $\beta_Q(\mu)$ is bounded on the cubes with $\ell(Q)\ge\eps$ that intersect $B$, then the quotient is unbounded on the smaller cubes that intersect $B$. If $\beta$ is in addition invariant
```

### Fix 7 (recommended). Credit for the necessity of the condition with two Poisson averages

Nazarov's preprint, §0: "almost immediately after the conjecture appeared, Sergei Treil proved that [the condition with two Poisson averages] is a necessary condition". The same is said in [L17, §3.4.1]. The paper cites this preprint two sentences later, so the name should be given.

```latex
For the Hilbert transform the $A_2$ condition with two Poisson averages is necessary \cite[Proposition~2.1]{LSU}.
```
```latex
For the Hilbert transform the $A_2$ condition with two Poisson averages is necessary; for weights this is due to Treil, see \cite[\S0]{Na}, and for measures without common atoms see \cite[Proposition~2.1]{LSU}.
```

### Fix 8 (minor). The quotient after Lemma 9.5

If one of the numbers 𝒫_Q(σ) is infinite, all of them are, and the quotient makes no sense. This can happen under the hypothesis of Lemma 9.5(b): the lacunary set {4^je₁: j ≥ 1} has holes of proportional size in all cubes, and for σ = Σ_{j≥1}4^{2nj}δ_{4^je₁} every 𝒫_Q(σ) is infinite.

```latex
For such a measure $\sigma$ the quotient of $\beta_Q(\sigma)$ and
```
```latex
If these averages are finite for such a measure $\sigma$, then the quotient of $\beta_Q(\sigma)$ and
```

### Fix 9 (optional). The remark on A_∞ weights is well known

```latex
For smaller classes of weights the answer can be different. If $w$ and $v$ are $A_\infty$ weights,
```
```latex
For smaller classes of weights the answer can be different; the following fact is well known. If $w$ and $v$ are $A_\infty$ weights,
```
```latex
apart from the examples that are credited above
```
```latex
apart from the examples and facts that are credited above or in that section
```

### Fix 10 (optional). Conditions with one tail in higher dimensions

Proposition 9.6 is stated for all n. For n ≥ 2 the conditions sup_Q𝒫_Q(μ)⟨ν⟩_Q < ∞ and sup_Q⟨μ⟩_Q𝒫_Q(ν) < ∞ are known to be necessary for the vector of the Riesz transforms (Sawyer, Shen, Uriarte-Tuero, arXiv:1302.5093v10, Section 4, Lemma 2, case α = 0; their "reproducing Poisson integral" is 𝒫_Q up to constants).

```latex
For the Hilbert transform the necessity of the condition with two Poisson averages is known; see \cite[Proposition~2.1]{LSU}.
```
```latex
For the Hilbert transform the necessity of the condition with two Poisson averages is known; see \cite[Proposition~2.1]{LSU}. For $n\ge2$ and the vector of the Riesz transforms the two conditions with one tail, in which $\cP_Q$ is used for one of the measures and the average for the other one, are known to be necessary; see \cite[Section~4]{SSU}.
```
```latex
\bibitem{Sl}
```
```latex
\bibitem{SSU}
E.~T.~Sawyer, C.-Y.~Shen, and I.~Uriarte-Tuero, \emph{A two weight theorem for $\alpha$-fractional singular integrals with an energy side condition}, Rev. Mat. Iberoam. \textbf{32} (2016), no.~1, 79--174, \href{https://doi.org/10.4171/rmi/882}{doi:10.4171/rmi/882}; arXiv:1302.5093.

\bibitem{Sl}
```

### Fix 11 (optional). A preprint of 22 December 2026 on all exponents

The paper treats all 1 < p < ∞ and cites the preprint of 19 December 2026 for p = 2. The preprint arXiv:2612.37913 has the corresponding theorem for all 1 < p < ∞ (Theorem 1.1 there; opened, statement read, proof not checked).

```latex
characterize the boundedness for all pairs of measures by the two testing conditions on cubes.
```
```latex
characterize the boundedness for all pairs of measures by the two testing conditions on cubes; for all $1<p<\infty$ Li, Sawyer, Shen and Wick \cite[Theorem~1.1]{LSSW} (unrefereed preprint of 22~December 2026) do this with quadratic testing conditions.
```
```latex
\bibitem{LSVW}
```
```latex
\bibitem{LSSW}
J.~Li, E.~T.~Sawyer, C.-Y.~Shen, and B.~D.~Wick, \emph{Quadratic testing for the {H}ilbert transform and the {R}iesz transforms}, unrefereed preprint (2026), arXiv:2612.37913.

\bibitem{LSVW}
```

### Fix 12 (optional, a small addition by the auditor; the writer should check it). One pair violates all sufficient conditions of the paper

Proposition 9.12(b) is stated only for (1.5). Its pair violates every sufficient condition of the paper for all admissible ε, ψ, A at once, so for these conditions a choice of ψ and A after the pair does not help either. Proof: on Q_j the averages are 2^j and 2^{-j}, both measures are singular, so Λ_{Q_j} = ψ(average), and ψ(2^k) → ∞ as k → ±∞ because Σ1/ψ(2^k) < ∞.

```latex
For densities, (b) is contained in Example~\ref{ex:min}: the densities $2^j$ and $2^{-j}$ on the cubes $I_j$ there satisfy \eqref{eq:orlicz}.
```
```latex
The pair in the proof of (b) violates all sufficient conditions of this paper at the same time. On $Q_j$ the averages are $2^j$ and $2^{-j}$, and both measures are singular. So the expressions in \eqref{eq:onelog}, in Theorem~\ref{thm:exact}(a) and in \eqref{eq:joint} are equal to $(1+2j\log2)^{1+\eps}$, to $\psi(2^j)$ and $\psi(2^{-j})$, and to $\psi(2^j)\psi(2^{-j})$, and all these numbers tend to $\infty$ for every $\eps\ge0$ and every $\psi$ with $\sum_{k\in\Z}1/\psi(2^k)<\infty$. For densities, (b) is contained in Example~\ref{ex:min}: the densities $2^j$ and $2^{-j}$ on the cubes $I_j$ there satisfy \eqref{eq:orlicz}.
```

## 7. Numerical tests (evidence only)

Programs in `code_audit3/`, one process each, less than one minute of computing time in total. No violation was found.

| Program | Test | Result |
|---|---|---|
| `check_cantor_and_chain.py` | Lemma 9.8(a), (b) | distance 2·4^{-k}; sup m(B(x,ρ))/ρ^{1/2} = 1.40 (claim 4) |
| | Lemma 9.8(c), four points per gap: fifths, random, adversarial | smallest hole/length 0.063, 0.066, 0.027 (claim 1/512 = 0.002) |
| | holes for n = 2, Section 9.3 | ≥ 0.29 |
| | kernel bound in Proposition 9.6 | quotient ≥ 2.1 (claim 1) |
| | (9.18), n = 1, k = −3,…,3, exact arithmetic | no violation |
| `check_weights_and_pairs.py` | pair for n = 1 | min \|h(z_I)\|/2^k = 1.33 (claim 1/8); 2.8 per generation; 𝒫_Q𝒫_Q ≤ 13.2 for sides 4² to 4^{-7} |
| | pair for n = 2 | contributions per generation 1.6 to 4.0; 𝒫_Q𝒫_Q ≤ 0.63 |
| | Theorem 9.14, n = 1, 2, 3 | (9.7): constants 9.0, 8.8, 8.9 for μ₁ and finite ones for ν₁; the product in (9.8) does not grow for small scales; (G(z⁻)−G(z⁺))/H_k ≥ 3.0, 31, 302 (claim 0.2, 0.4, 0.6); \|U−G\|/(ηH_k) has the same size for η = 1/40 and 1/400 (40 and 36; 535 and 598; 8511 and 8210) |
| `check_singular_and_dipoles.py` | Lemma 9.10, 200 random choices with a_jb_j ≤ 1 | norm ≤ 2.12 (bound 2+M^{1/2}) |
| | (9.14), (9.15), three measures | ⟨μ⟩_Q⟨1/Mμ⟩_Q ≥ 0.21 on the chosen cubes, not smaller for small cubes |
| | μ = ν = δ₀ | truncated operators 0, product of the averages \|Q\|^{-2} (Fix 1) |
| `apply_fixes.py` | the pairs in Section 6 | every old text occurs exactly once |

## 8. Remarks outside of the paper

1. The summary at the beginning of the sheet N019 ("Our progress", *Limits*) has the same omission as the abstract: "If all T_μ are bounded, then ⟨μ⟩_Q⟨ν⟩_Q tends to 0 at almost every point of the singular parts …, so every sufficient condition forces this." Add "and there are no common atoms". The formal statement (f) of the sheet is correct. The credit in Fix 3 comes from the sources (`targets/bumps-no-exact/audit_hostile_A.md`, F5, item 6, and `constructor_A_v2.md`, "Literature and credits"); the sheet does not quote it.
2. After the fixes `STATUS.md`, `REVISIONS.md` (table of versions, part E, number of references) and the entry in `REPORT.md` ("18 pages") have to be updated. This is not part of the audit.
3. Not needed for the verdict: Section 10(2) (weights that are positive almost everywhere) is left open honestly.
