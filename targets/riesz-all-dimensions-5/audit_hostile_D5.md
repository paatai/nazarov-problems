Curated by Paata Ivanisvili

# N041/N045/N050, constructor D, part 5 (Theorems 15 to 18): hostile audit

Target: `n050_D5_audit_version.md`, md5 c55ab3ad49fed3441c811f9da82dd078. Started: Wed 30 December 2026, 06:23 PT. No other report on this target was opened; the audit and the blind reconstruction of [D4] were not opened.

STATUS: FINAL (second round), 06:41 PT, 30 December 2026; first round 06:33 PT. No gap found; small fixes in Section 6, comparison and one strengthening in Section 9.

## 1. Verdict table

| Claim | Verdict | Depends on |
|---|---|---|
| **Theorem 16** (flat ball, all codimensions, no lower mass bound) | **VALID** (small fixes) | Theorem X, Edelen–Naber–Valtorta 2.13(U), Azzam–Tolsa 1.1; **not** on [D1]–[D4] |
| **Theorem 17** (N050) | **VALID** | Theorem 16; [D3] Theorem 6\*; [D2] Lemma 2.1(b) with [D3] 9(i) |
| **Theorem 15** (N045) | **VALID**, short consequence of [D1] | [D1] Theorem 1 |
| Theorem 18 (peaks with exceptional sets) | withdrawn by the constructor (correction F1); superseded by Theorem 14\* of the audit of [D4]. (First round: the deduction from [D4] Theorem 14 is correct, but the statement is weak.) | [D4] |
| Lemma 1.1, 2.1, 4.1, 5.1, Corollary 5.2 | VALID | Lemma 2.1: Theorem X |

[D4] is used **only** in Theorem 18, so not in the remaining claims. Order of the constants in Theorem 16, no circle: c_4 → ε_0 = c_4θc_1 → (K_0,δ_1,A_\*) → e_0, I → ε.

## 2. Lemmas 1.1 and 2.1

| Step | What I checked | Result |
|---|---|---|
| Pairing = ∫φg | antisymmetry; ∫∫\|x−y\|^{1−n}dμdμ < ∞ by growth | correct |
| Lemma 1.1 | ∫ψ_{y',k'}dμ = 0 allows m(y'); the lower bound D ≥ ε_0 is needed **only at y' ∈ G_{k'}**, for ∫\|ψ−m\|² ≤ μ(B)^{−1}∫∫\|ψ−ψ'\|²; the factor 2^{k'−k}; Schur for T_kT_{k'}^\* | correct |
| 2.1, Step 1 | limit has growth n, is reflectionless (o_j → 0 at each fixed scale), lies in one n-plane, because (n−1)-planes have mass 0; Theorem X in dimension n+1 ≥ 3 | correct |
| Step 2 | Chebyshev at each scale with mass ≥ ε_02^{in}; n+1 independent points; sum of the tilts ≤ C2^{3i/2}S_j; (2.1) | correct |
| Step 3 | normal components (v(x)−v(y))k exactly; exterior part antisymmetric for χ_1; identity for ζ; N(V_jζ²−bχ_1)² ≤ C_ρ(1+G); only upper mass bounds and λ_j(B(0,1)) ≥ ε_0 | correct |
| Step 4 | see Section 4-1 | correct |
| Step 5 | λ_j(B(x,4δ)) ≥ δ^n/C for x near X, uniformly by compactness; off-plane part ≤ C_ρS_j^{−2}o(S_j²) | correct |
| Step 6 | near pairs ≤ Cδ^{1/2}, far part ≤ C2^{−i/2}; V has growth 3/2 < 2, so it is affine; W' is a plane; β_j(0,1/2) = o(S_j) | correct |

## 3. Theorems 16, 17, 15, 18

| Step | What I checked | Result |
|---|---|---|
| Th. 16, Step 1 | (a) with a Lipschitz cut-off of dist(·,V) gives μ(B∖B¹) ≤ Cε and β(y,2^i) ≤ e_0; D(y,2^i) ≥ cc_1 ≥ ε_0 for i ≥ 0, y ∈ B¹; o² ≤ 2^{−in}ε by (b) | correct |
| Step 2 | Lemma 1.1 on B(0,1), right side on B(0,2) ⊂ B(0,1/ε); Chebyshev | correct |
| Step 3 | Lemma 2.1 with t = 2^{−k}, I+k ≥ K_0 uses only scales 2^{−k}…2^I, where D ≥ ε_0; so β(y,2^{−k−1}) is controlled **also at the stopping scale** k+1 = k_0(y), where D < ε_0; b_{k+1} ≤ 2^{−1/2}max(b_k,A_\*ô_k); Σô_k² ≤ 2Σo²; the induction keeps β ≤ δ_1 | correct |
| Step 4 | S compact, r_y = 2^{−k_0(y)} ≤ 1/2; β_{μ'} ≤ β; μ'(B(y,r_y)) < ε_0r_y^n; c(d)ε_0 ≤ (θ/8)μ(B) by the choice of c_4, since μ(B) ≥ c'(n)c_1 | correct |
| Step 5 | μ\|_A: for μ-a.e. y ∈ A, μ(B(y,r)∖A) = o(μ(B(y,r))), so the upper density of μ\|_A is in [ε_0/2^{n+1},Λ] up to constants; β_{μ\|_A} ≤ β_μ | correct (Fix 2) |
| Lemma 4.1 | growth from boundedness (no atoms); Lebesgue points of \|g−q\|², q rational, for centred balls (Besicovitch); growth turns o(μ(B)) into o(r_j^s); correction of the mean value | correct |
| Th. 15 | upper density > 0 μ-a.e. on E, because H^s(E) < ∞; ν has (G1), (G2) and is reflectionless | correct |
| Th. 17, flat ball of ν | AD-regular by Theorem 6\*; so the flat limit has a constant c ≥ c_1c(n) without normalization; the plane contains the centre, as z_i ∈ supp ν | correct |
| Th. 17, transfer to μ | (a) for all 1-Lipschitz φ at once by compactness; (b) with the vector g(x); ε is fixed before i and j | correct |
| Th. 17, end | F_k = {limsup D > 1/k} has H^n(F_k) ≤ Ckμ(ℝ^d); μ ≪ H^n; A_j is covered by Lipschitz images, so μ(A_j∩F_u) = 0; density point of F_u | correct |
| Lemma 5.1 | points of G_i approach every point of supp ν; radii t, 2t, 5t/2, 3t; covering by B(z,t/4) | correct |
| Cor. 5.2 | diagonal sequence; masses in [c_x,Λ] | correct |
| Th. 18 | (C_0,j,1/j)-homogeneous implies (C_0,M,1/M)-homogeneous for M ≤ j (restrict G); Q_M closed; ν(B(0,2)) ≥ 1, since θ^η_ν(0,1) = 1; C_0' depends on d, C_0 only, so C_1 is chosen as in [D4] | correct, given [D4] |

## 4. The points named in the task

**4-1. Step 4 of Lemma 2.1.** Own derivation. Let P = the part of λ_j in {|v| ≤ 3δ/8} ∪ (B')^c, Q = the rest. For X = h v/|v| the pairing with λ_j is
> ∫X·[F_P−⟨Rλ_j,χ_1⟩]dλ_j + ½∫∫_{Q×Q}K(x−y)·(X(x)−X(y))dλ_jdλ_j.

An n-plane with density c_\* repels a point at **any** height t > 0 with the same force c_nc_\*, c_n = ∫_{ℝ^n}t(t²+|y|²)^{−(n+1)/2}dy = half of the area of S^n (checked). So the first term is (c_nc_\*+o(1))m: light matter off the plane is pushed away with a force that does not depend on its mass. This replaces the lower mass bound. The second term is ≤ C'm·m_\*^{1/n} = o(m). The error is ≤ C'o_jm^{1/2}. Hence m ≤ C'o_j² ≤ C'S_j²/j². The layers U_i are needed only because N(X)² contains the mass of the transition layer; the alternative "M_{i+1} ≤ 2M_i for some i, or M_0 ≤ 2^{−J}M_J" is complete (M_i = 0 is trivial). The convergence of the field is uniform on {|v| ≥ δ/2, |x| ≤ 2ρ}, for all J at once; the sets |v| = 3δ/8 and |y| = 8ρ have λ_\*-measure 0. So J_j → ∞ slowly is allowed.

**4-2. Energy of the heights.** Lower mass bounds enter at three places only: ∫χ-normalization and tilts (D_j(0,2^i) ≥ ε_0), and the means A_δV_j near the limit plane (c_\* ≥ 1/C by Theorem X). In (2.3) only growth is used.

**4-3. Lemma 1.1.** Correct as it stands: if D(y',2^{k'}) < ε_0, the point y' does not occur in T_{k'}. Comparable masses are not used.

**4-4. The quoted theorems (texts compared).** *Edelen–Naber–Valtorta, Corollary 2.13(U):* μ supported in B_1; 𝒞 closed, 𝒞 ⊃ spt μ, any radius function 0 < r_x ≤ 1 (no regularity in x); μ{z: ∫_{r_z}^2β²dr/r > M} ≤ Γ; μ(B_{r_x}(x)) ≤ br_x^k; then μ(B_1) ≤ c(ε̄_β+b+M)+Γ, c depends on the ambient dimension only, and ε̄_β = 0 is allowed (their Remark 2.2). This is exactly what Step 4 of Theorem 16 uses (k = n, Γ = 0, M = Cδ', b = ε_0). *Azzam–Tolsa, Theorem 1.1:* finite Borel measure, 0 < Θ^{n,\*} < ∞ and ∫_0^1β²dr/r < ∞ almost everywhere. Used for μ|_A, correct.

**4-5. From a tangent measure to (a), (b).** Yes. R_μ1 has a weak limit g ∈ L²(μ), and μ-almost every x is a Lebesgue point of g in the L² sense (Besicovitch, no doubling). The vector is a = g(x), the same for all balls B(x+r_jz,ϱr_j), because |z|, ϱ, ε are fixed and r_j^{−n}∫_{B(x,Rr_j)}|g−g(x)|²dμ ≤ ΛR^n o(1). Nothing is needed about g at the centres x+r_jz.

## 5. Tests of Theorem 16 on examples (is the conclusion ever false while (a), (b) hold?)

| Example, close to c H^n on V at scale 1 | What (b) says | Result |
|---|---|---|
| holes: μ = H^n on V∖H | g−a = −R1_H, so ∫\|g−a\|² ~ \|H\| | holes have mass ≤ Cε; consistent |
| light dust of mass m off the plane | force c_nc_\* on the dust, ∫\|g−a\|² ≥ cm | m ≤ Cε; consistent |
| two sheets V, V+he, h → 0 | force +c_n on one sheet, −c_n on the other | (b) fails for every a; the theorem does not apply |
| slab of thickness τ with the same mass (density D(y,r) ~ r/τ for r < τ) | normal force from −c_n to c_n | (b) fails; so (b) cannot be dropped |
| rough surface with the relative height β_k at the scale 2^{−k} | ∫\|g−a\|² ~ Σβ_k² | Σβ_k² ≤ Cε, in agreement with (3.1) |

I found no contradiction. The mechanism that excludes dips of the density (stopping points) is the corollary of Edelen, Naber and Valtorta: mass cannot spread away from an n-dimensional set while Σβ² is small.

## 6. Fixes (all small or cosmetic, complete texts)

**Fix 1 (small, measurability).** In Section 1 define Te(y,t) with φ of **compact support in the open ball** B(y,t), and add: "For fixed t there are countably many admissible functions φ_1,φ_2,…, such that for every y the supremum in o(y,t) may be taken over the φ_l with support in the open ball B(y,t) (choose for every rational ball an L²(μ)-dense sequence of admissible functions with support in it). {y: supp φ_l ⊂ B(y,t)} is open; so o(·,t) is lower semicontinuous, and φ_{y,k} := the first φ_l that is optimal up to the factor 2 depends on y in a Borel way." Nothing else changes: in Lemma 2.1 take 2^l > 2ρ.
**Fix 2 (small).** Theorem 16, Step 5: *add* "For μ-almost every y ∈ A, μ(B(y,r)∖A) = o(μ(B(y,r))). So 0 < Θ^{n,\*}(y,μ|_A) < ∞, and β_{μ|_A} ≤ β_μ."
**Fix 3 (cosmetic).** Lemma 2.1, Step 4: *add* "If M_i = 0, then M_0 = 0." Step 1: *add* "Theorem X needs n+1 ≥ 3; this is the reason for n ≥ 2."
**Fix 4 (cosmetic).** Theorem 17: say that "n-rectifiable" includes μ ≪ H^n, and that C_x may depend on x.
**Fix 5 (sharper statement, free).** The proofs of Theorems 15 and 17 give more: the set of the x ∈ E (of the x in the purely unrectifiable part F_u) at which Tan_s(μ,x) contains a nonzero measure with comparable ball masses has μ-measure 0. This form should be stated; it needs no hypothesis at almost every point.
**Fix 6.** Theorem 18 must quote [D4] with its corrections, and only after the audit of [D4].

## 7. What Theorems 15 and 17 give beyond the published parts

**In one paragraph.** *N045:* the sheet answers the question for all pairs (s,d) except d ≥ 59, s > 14, d−s > 14 (some of these are settled, too); [D1] adds, for all pairs, the measures with comparable ball masses at all small scales. Theorem 15 settles **no new pair**. For the open pairs it says: if μ is finite without atoms, R_μ is bounded and H^s(E) < ∞, then at μ-almost every x ∈ E no nonzero weak limit of r_j^{−s}μ(x+r_j·) has comparable ball masses. So a counterexample must be inhomogeneous (Corollary 5.2) at almost every point and at **every** sequence of small scales on which its density does not tend to 0, not only at some scales. This is a short blow-up argument on top of [D1]. *N050:* the sheet answers the question except for d ≥ 60, n ≥ 15, d−n ≥ 15, and there only sets with vanishing lower density are open; [D2], [D3] add sets with comparable ball masses at all small scales. Theorem 17 settles **no new pair** (n,d); for all pairs it says: on the purely unrectifiable part of a set with bounded Riesz transform, almost no point has a nonzero tangent measure (normalized by r^{−n}) with comparable ball masses; in particular none is AD-regular, and by Theorem 16 alone none is flat. One homogeneous sequence of scales at almost every point is enough for rectifiability; all other scales are free. **The new tool is Theorem 16**: it is unconditional, needs no lower mass bound and not even the boundedness of R_μ (only g ∈ L²(μ)), and holds in all codimensions. Both problems stay *partial*.

## 8. Novelty, credit, not checked

*Novelty.* Codimension one: Girela-Sarrión–Tolsa (arXiv 1601.08079, Theorem 1.1); there R_μ is bounded on B and P_μ(B) ≤ C_0, the hypotheses on the ball are weaker (β_1 small in B), and the conclusion is a uniformly rectifiable set with a part τ of the mass. The summary in the target leaves out the boundedness hypothesis; add it. For codimension > 1 a short search (30 December 2026) found only the AD-regular case (preprint DOI 10.83295/x64v-efgw; Tolsa's survey arXiv 2607.16457 still lists the question as open). Theorem 16 for codimension > 1 and Theorem 17 are new as far as I can tell.
*Not checked.* The proofs of Theorem X, of [D1] Theorem 1, [D2] Lemma 2.1, [D3] Theorem 6\* (all audited by others) and of [D4]; the two quoted theorems beyond their statements; Remark 6.3.
## 9. Second round (after the correction file `constructor_D5_fixes.md`, md5 df68fc5862fe762c109c07dec7e1bd7d)

**9-1. Theorem 18** is withdrawn by the constructor (F1). I did not look at it again; the line in the verdict table is changed. Theorems 15, 16, 17, Lemma 5.1 and Corollary 5.2 do not use peaks.

**9-2. New attempts to break Lemma 2.1 and Theorem 16.** All failed:
- *Two or many sheets at mutual distances ~ S_j* (then V_j oscillates and strong convergence would fail): the energy (2.3) of two sheets at distance h is ~ S_j^{−2}h²·h^{−1} = h/S_j² per unit area, so it is unbounded for h ~ S_j → 0. Excluded by (2.3), that is, by the small error o_j.
- *Matter at heights between S_j and δ* (not covered by Step 4 for fixed δ): it is in the set |v| ≤ δ of Step 5 and controlled by (2.3); only δ → 0 after j → ∞ is used. Correct.
- *Matter far away* (heights grow up to R_j): only (2.1) and growth are used, with convergent sums 2^{−i/2}, 2^{−i}. Correct.
- *A constant that depends on j:* C'(J,δ,ρ) in Step 4 is the only one, and J_j → ∞ is chosen last. Correct.
- *Points y outside of supp μ, or centres with little mass at the next scale:* D(y,2^{−k−1}) < ε_0 is allowed at the last step. Correct.
- *Stopping set not closed, k_0 not continuous:* only a compact subset S is used, and Corollary 2.13 allows any function r_x. Correct.

**9-3. Lemma 5.1, Corollary 5.2.** Checked with open and closed balls: ν(B(y,t)) ≤ ν(int B(y,3t/2)) ≤ liminf ν_i(B(y_i,2t)) ≤ C_0liminf ν_i(B(y_i',2t)) ≤ C_0ν(B(y',5t/2)). The covering step gives C_0' = C(d)C_0². The diagonal sequence in 5.2 needs, for each N, only one index j_N > j_{N−1}. Correct.

**9-4. Comparison with the known results** (statements read in the papers).

| Result | Hypotheses | Conclusion | Codim. |
|---|---|---|---|
| Girela-Sarrión–Tolsa, arXiv 1601.08079, Th. 1.1 | μ(B) ~ r^n, P_μ(B) ≤ C_0, growth in B, β_1(B) ≤ δ; **R_μ bounded on B** (norm C_1); oscillation of Rμ on B ≤ ε | a uniformly rectifiable set Γ with μ(Γ∩B) ≥ **τ**μ(B) | 1 only |
| Tolsa, arXiv 2512.14534, Th. 1.5 | the same with a density condition instead of flatness | the same | 1 only |
| Dąbrowski–Tolsa, arXiv 2106.00303 (with an energy condition); Tolsa, arXiv 2106.00680 (without it) | growth θ_0, R_\*μ < ∞ μ-a.e.; **no flatness** | global estimate ∫∫β²θ(dr/r)dμ ≤ C(‖pv Rμ‖²+θ_0²‖μ‖), characterization of boundedness | 1 only |
| **Theorem 16** | growth; close to cH^n on V **in B(x_0,r_0/ε)**, c ≥ c_1; oscillation of g ≤ ε **in B(x_0,r_0/ε)**; only g ∈ L²(μ), no operator norm | **(1−θ)**μ(B) is rectifiable, with D ≥ ε_0 at all scales ≤ r_0 and Σβ² ≤ δ' there | **all** |

*What is new, precisely.*
(N1) **Codimension ≥ 2:** everything in Theorem 16; I found no earlier local result for measures that are not AD-regular. For the pairs (n,d) already settled on the sheet N050, the bare rectifiability of the part with positive upper density follows from the identity used there; new for these pairs are the local form, the fraction 1−θ and the lower bound ε_0. For the open pairs all of it is new.
(N2) **Codimension one:** the rectifiability itself is *not* new (it is covered by the results above and by Nazarov–Tolsa–Volberg). The estimate of Dąbrowski–Tolsa and Tolsa does not imply the fraction 1−θ or the bound ε_0, because its error term θ_0²‖μ‖ is not small; on the other hand it is global and needs no flat ball, so Theorem 16 does not imply it. Compared with Girela-Sarrión–Tolsa: no operator norm and the fraction 1−θ are new; hypothesis (a) is stronger, and the conclusion is weaker in one point (no uniformly rectifiable set).
(N3) **Method:** no maximum principle, no periodization, no harmonic measure; these are the tools that stop at codimension one. The replacement is: decay of β by compactness (Lemma 2.1) with the new Step 4, square summable error (Lemma 1.1), and the corollary of Edelen, Naber and Valtorta against dips of the density. The decay of flatness through the energy of the heights is taken from the preprint DOI 10.83295/x64v-efgw (AD-regular case); this must be said in the credit line, as the target does.

**9-5. A free strengthening: the closeness to a plane measure (a) is not needed in full** (own derivation; somebody else should check it).
> **Theorem 16′.** Theorem 16 remains true if (a) is replaced by
> (a′) μ(B(x_0,r_0)) ≥ c_1r_0^n and β(x_0,2^ir_0) ≤ ε for all integers i ≥ 0 with 2^i ≤ 1/ε.
> If d = n+1, (a) may be replaced by μ(B(x_0,r_0)) ≥ c_1r_0^n **alone**.

*Proof.* Let x_0 = 0, r_0 = 1, ω_n = H^n(unit ball of ℝ^n), θ' = θc_1/(2^nΛ), and let ε', ε_0 be the numbers of Theorem 16 for (Λ, c_1/ω_n, θ'). Suppose that the statement fails with this ε_0 for ε = 1/j, with μ_j, g_j, a_j, j = 1,2,…. A subsequence of μ_j converges weakly to a measure λ with λ(B(x,r)) ≤ Λr^n and λ(B(0,1)) ≥ c_1. It is reflectionless: for Lipschitz φ with compact support and ∫φdλ = 0 let φ_j = φ + (small multiple of a fixed bump), ∫φ_jdμ_j = 0; the pairing is ∫φ_j(g_j−a_j)dμ_j, at most C_φj^{−1/2} by (b), and it converges by the growth bound. Under (a′) λ lives in one n-plane (Lemma 2.1, Step 1), hence in an (n+1)-dimensional space; if d = n+1 this is trivial. By Theorem X, λ = cH^n|_X with an n-plane X that contains a point p of B(0,1), and c ≥ c_1/ω_n. So for large j the hypotheses (a), (b) of Theorem 16 hold for μ_j in the ball B(p,2) with the plane X, the constant c, the vector a_j and ε'. This gives A_j ⊂ B(p,2) with μ_j(B(p,2)∖A_j) ≤ θ'Λ2^n = θc_1 ≤ θμ_j(B(0,1)). As B(0,1) ⊂ B(p,2), the set A_j∩B(0,1) has all the required properties. Contradiction. QED

*Meaning.* In all codimensions the hypothesis is now flatness in the sense of β, as in Girela-Sarrión–Tolsa (but at the scales r_0 to r_0/ε). In codimension one no flatness and no density condition is needed: small oscillation of g on a large ball and one lower bound for the mass are enough. This uses the full strength of Theorem X. In higher codimension the same would follow from a classification of all nice reflectionless measures, which is not known.

**9-6. Result of the second round.** Theorems 15, 16, 17, Lemma 5.1 and Corollary 5.2 remain **VALID**; the fixes of Section 6 are unchanged (Fix 6 is void). Credit line to be completed: arXiv 2106.00303 is by Dąbrowski and Tolsa, arXiv 2106.00680 and 2512.14534 are by Tolsa.
