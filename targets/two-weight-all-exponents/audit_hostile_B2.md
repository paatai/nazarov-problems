Curated by Paata Ivanisvili

# Hostile audit of n017 B2: one measure doubling (all 1 < p < ∞), full variance (p = 2), dyadic counterexample (N017)

**Verdict: all four claims are VALID**, B4, B5, B6 given Theorem 1 of [A] (black box), B6 also given [B], Theorem B1(ii). No gap, no counterexample. To be fixed: only wording and citations (C1: B7 concerns the dyadic MODEL, not Theorem 3 of [A]; C2: the source quoted for (WN) has only half of it; C3: two earlier papers with one doubling measure are missing; one of them has the scalar one-scale A_p condition in the setting of B4). The proofs give more than is claimed (R1: one half of (WN) is enough; R2: (V_i) is needed only for cubes centred on the support, which admits for example the length on every line not orthogonal to e_i).

Text audited: n017_B2_audit_version.md, md5 d7fbb12a9f569eb9fb9da5818aa438b8. [A] = n017_A_audit_version.md, md5 b27c3016fc2c19a5d4e824c12681b69d. [B] = n017_B_audit_version.md, md5 668714fa8d1afb66b802aff6c2a573bc (audited by me before). Automated reader. Started Wed Dec 30, 09:42 PT 2026; finished: see the last line.

## 0. Claims and verdicts

| Claim | Verdict |
|---|---|
| **Theorem B4** (one measure doubling, the other arbitrary, (WN), 1 < p < ∞) | **VALID** |
| the addition "(0.2) is then necessary" | VALID |
| **Corollary B5** (every Ω ∈ C^∞(S^{n−1}), Ω ≢ 0; every single Riesz transform) | **VALID** ("bounded" and the tests: uniformly in a, b) |
| **Proposition B6** (p = 2, one Riesz transform, (V_i)) | **VALID**; stronger form in R2 |
| **Proposition B7** (statement in B2.4 on the model) | **VALID** |
| the sentence "the core theorem of [A] becomes false" in B2.0 | true for the model [A], 5.0 only; wording to be fixed (C1) |
| B2.5, table and text | correct; the paragraph "Where the proof stops" is heuristic and says so |

## 1. Step table

| Step | What I checked | Result |
|---|---|---|
| (WN) for Ω ≢ 0 | x′ = z+sθ₀, y′ = z−sθ₀: both values are Ω(θ₀)s^{−n}. n = 1 included. | OK |
| (D1), (D2) | R₁ = R+(3/2)ℓe₁ ⊂ 4R, disjoint from R, R ⊂ 8R₁; no atoms: cubes near an atom would carry infinite mass. | OK |
| (D3) | classical for doubling w; used for (q,r) = (2,p) and (2(1−θ), p′(1−θ)), all in (1,∞). | OK, citation in C2 |
| (1), choice of Λ₀, δ | explicit: Λ₀ = max(2√n, 2^{n+2}√nC₁/c₀), δ = 1/Λ₀; all distances ≥ s/2. | OK |
| (1), Q′ ⊂ Q ∋ x | \|x−x′\| ≤ (1+C₂)s, half side of Q is 2(C₂+1)s; w(Q) ≤ Cw(Q′), M = 4(C₂+1)Λ₀. | OK |
| (1), x′ depends on x and i | only a pointwise inequality is used, for every x; no measurability needed. | OK |
| (2), G_{i,j}, S | \|x′−c\| < (C₂+2)s; S of side 2(C₂+4)s/M, diam S ≤ min(½, 2^{−n−2}c₀/C₁)s. | OK |
| (2), quadratic test | for fixed j the family {S ⊂ G_{i,j}} is finite, ΣS 1_S = 1_{G_{i,j}}; one pair a, b for all i, j. | OK |
| (2), sum over j | λ_{i,j} ≤ C2^{−εj}, λ_{i,j}1_G ≤ (C2^{−εj})^θ(M_w1_{R_i})^{1−θ}, θ < min(½, 1/p). | OK |
| conclusion | 𝒜 ≤ CK₁, then [A], Theorem 1 for each T_{a,b} and each component. | OK |
| B6: [B] with affine tests | in [B], (6), (6*) only 1_Sbᵀe, 1_Saᵀe occur: exactly 1_S(α+βx_i). | OK |
| B6: one scale, tails | see 2.3. | OK |
| B7 | see 2.4; built and computed exactly for small M. | OK |

*Order of the constants (B4, w doubling):* n, c₀, C₁ → Λ₀, δ; with C₂ → Q, M; with D → constants of (D1), ε; p → θ → q, r → (D3) → C in (1), (2) → [A]. Nothing depends on a, b, ϱ, on the family of cubes or on σ.

## 2. The deciding points, own derivation

**2.1 (1): where the zeros of k disappear.** w doubling, σ arbitrary, R a cube, x ∈ ℝⁿ, s = Λ₀(ℓ(R)+|x−c_R|). Take x′ from (WN) for z = c_R, and Q′ = cube at x′ of side s/Λ₀. For ξ ∈ Q′, y ∈ R: |ξ−x′| ≤ s/4, |y−c_R| ≤ s/4, so |ξ−y| ≥ s/2, and |k(ξ,y)−k(x′,c_R)| ≤ C₁(s/2)^{−n−1}·√n s/Λ₀ ≤ ½c₀s^{−n}. Hence |∫_Rk(ξ,y)dσ(y)| ≥ ½c₀s^{−n}σ(R) on all of Q′: no cancellation is possible, whatever σ is. For the given x the kernel may be 0; but x and Q′ lie in one cube Q of side C s, and w(Q′) ≥ cw(Q). So σ(R)(ℓ(R)+|x−c_R|)^{−n} ≤ C⟨|T1_R|⟩_{Q,w} ≤ CM_w(T1_R)(x) for EVERY x. Then (D3) and the test for T. Here doubling is used for the measure that carries the output of T, and only through w(Q′) ≥ cw(Q) and (D3).

**2.2 (2): here the doubling measure carries the input of T\*.** Fix y, R, 2^jℓ(R) ≤ ℓ(R)+|y−c_R| < 2^{j+1}ℓ(R), s = 2^jℓ(R). The test on 1_R itself may give nothing at y, because k(·,y) can vanish on R. One takes x′ from (WN) for z = y and a small cube S ∋ x′ inside G = C·2^jR: |T*1_S(y)| ≥ ½c₀s^{−n}w(S) ≥ cs^{−n}w(G). So s^{−n}w(R) ≤ Cλ|T*1_S(y)| with λ = w(R)/w(G), and the quadratic test may be applied to the family of all S ⊂ G_{i,j}, i in the family, with the numbers a_iλ_{i,j}. There remains
  ‖(Σ_i|a_i|²λ_{i,j}²1_{G_{i,j}})^{1/2}‖_{L^{r}(w)} ≤ C2^{−ε′j}‖(Σ_i|a_i|²1_{R_i})^{1/2}‖_{L^{r}(w)}, r = p′. (∗)
*Second proof of (∗), without θ.* Let L_j(F_i)_i = (1_{G_{i,j}}w(G_{i,j})^{−1}∫_{R_i}F_idw)_i. It is linear, L_j(a_i1_{R_i})_i = (a_iλ_{i,j}1_{G_{i,j}})_i, and |(L_jF)_i| ≤ M_wF_i; so by (D3) its norm on L^r(w;ℓ²) is ≤ C(r) for every 1 < r < ∞. On L²(w;ℓ²) its norm is ≤ sup_iλ_{i,j}^{1/2} ≤ C2^{−εj/2} by the Cauchy–Schwarz inequality and (D2). The Riesz–Thorin theorem gives (∗) for all 1 < r < ∞. ∎ So the sum over j converges, also for p′ near 1 or ∞.

**2.3 B6.** By [B], 𝒜_P ≤ CK₂, that is ∫_R∫(x_i−y_i)²(ℓ(R)+|x−c_R|)^{−2n−2}dwdσ and its dual are ≤ CK₂² for all R. (V_i) says: *seen from every point y, w has on every cube P the full moment* ∫_P(x_i−y_i)²dw ≥ c₁ℓ(P)²w(P). So wherever the inner integral is taken over w, the factor (x_i−y_i)² may be replaced by the square of the scale. This gives A₂ on one scale and the tail over w (for each annulus 2^jR∖2^{j−1}R = union of 4ⁿ−2ⁿ cubes of side 2^{j−2}ℓ(R)). The tail over σ cannot be treated in this way, because σ has no moment condition; there w(R) ≤ C2^{−εj}w(2^jR) helps, which follows from (V_i) for 2^mR: its moment about c_R would be too small if most of the mass were in R (c₁ ≤ 4^{−m}w(R)/w(2^mR)+w(2^mR∖R)/w(2^mR)). Then w(R)σ(2^jR)(2^jℓ(R))^{−2n} ≤ C2^{−εj}K₂². Correct for every R, also with w(R) = 0. The passage to (0.2) for p = 2 is [A], Section 10, Remark (1); I derived it again: outside R it is the tail times σ(R), inside σ(R)·(w×σ){x ≠ y in R×R}.

**2.4 B7.** Every P_k of a copy of R_t has σ(P_k) ∈ [¾,1]·4^{−t}u(R_t); X_ℓ(P_k) = 2^{−t−1}2^{−(k′−k)}(1+ϑ_ℓ), ℓ ∈ R^{k′}. On the path of a leaf the terms of generation t add up to at most (9/8)2^{−t}, so y^S_ℓ ≤ 4·2^{−t} for S in generation t, and (LT) holds because u(R_t) leaves have the total mass 4^{−t}u(R_t). (N_β): the leaves below P_k that carry the main part of the sum lie in R^k, a fraction 1/N_t of all leaves of R_t; the weight 2^{βd} ≤ 2^{βd_t} ≤ N_t is compensated by this fraction; the other R^{k′} have weight 2^{β(k′−k)}4^{−(k′−k)}, summable for β < 2. In ‖Vf‖ each generation adds ⅜ to Vf(ℓ), for all leaves, while the pieces of f live on disjoint sets: M² against M. All inequalities of the text are correct; constants: (LT) with 22, ‖V‖² ≥ 3M/16.

## 3. Answers to the points of the task

1. *Point (1) of the text.* Q′ depends on x and i. The inequality 2.1 holds for every x and every R separately; afterwards only M_w(T_{a,b}1_{R_i}) occurs, which is a measurable function. Correct.
2. *Point (2).* Correct; second proof in 2.2. The power θ costs a constant that depends on p and D only.
3. *Point (3).* [A], Theorem 1 is stated for every k ∈ 𝒦(C₀,C₁,…), bounded with bounded range, without a lower bound for |k|; 𝒜 there is defined by (0.2) and its dual. Exactly this is used.
4. *Point (4).* 2^jR∖2^{j−1}R is the union of the 4ⁿ−2ⁿ outer cubes when 2^jR is divided into 4ⁿ equal cubes. For closed R take these cubes with the faces that make the union disjoint, or use that (V_i) is assumed for all types of cubes. Correct.
5. *Point (5).* The other child of P_{N_t} (the one with z_t) has no leaves; so in each copy of R_t every leaf lies in exactly one R^k, and the copies of R_{t+1} are these R^k. Correct; confirmed by the program.
6. *Zeros of infinite order, kernels that vanish on open sets of directions.* Harmless: in 2.1 and 2.2 only the values of k near one pair (x′,z) per position and scale are used, and there |k| ≥ ½c₀s^{−n}. The rate at which k vanishes elsewhere never enters. What replaces the lower bound for |k| is doubling: the mass of w near x′ is comparable with the mass of the whole cube of side Cs. For two arbitrary measures this step fails, and must fail: by the sheet, Theorem 2(iii), a zero of Ω allows N < ∞, 𝒜 = ∞.
7. *Atoms of σ.* Allowed. In (1) atoms only add to σ(R), and T1_R is estimated without cancellation. In (2) y may be an atom of σ, also y ∈ R (then j ≤ C(n) and x′ has distance ~ ℓ(R) from y); the pointwise estimate holds for every y ∈ ℝⁿ. Common point masses do not exist, because a doubling measure has no atoms; the holes in (0.2) then play no role. Direct check for σ = δ₀: (1) says ∫|x|^{−np}dw ≤ C sup_{a,b}∫|k_{a,b}(x,0)|^pdw; true, since by doubling the part of {r < |x| < 2r} near the good direction carries a fixed portion of the mass.
8. *Truncations near the ends of the range.* The constants are uniform. First the family (R_i) and ϱ are fixed; then all distances |ξ−y| that are used lie in a compact subset of (0,∞) and one pair (a,b) with k_{a,b} = k there is chosen; the constants in (1), (2) do not contain a, b, ϱ, and K₁ is a supremum over all a < b. After this (1), (2) are statements about σ, w only. In the second step [A], Theorem 1 is applied to each k_{a,b} separately; the class of k_{a,b} does not depend on a, b, also for b < 4a, where both cut-offs overlap. *Not claimed, and not given by this proof:* a bound of ‖T_{a,b}‖ by the tests for the same a, b alone. The supremum over a, b is needed to get 𝒜 at all scales: for w = dx, σ = Σ_{z∈aℤⁿ}aⁿδ_z and Ω with mean 0 the operators T_{a,b} with this a are bounded in L², uniformly in b, but 𝒜 = ∞ (cubes that shrink to a point z).
9. *(WN) for all s > 0.* Used to get (0.2) at all scales. For a kernel of bounded range (0.2) is not necessary: k(x,y) = 0 for |x−y| ≥ 1, σ = 1_{|x|≤1}dx, w = |x|^αdx with α > n (doubling): T is bounded in L² if it is bounded in L²(dx), but σ(R)w(R)ℓ(R)^{−2n} → ∞ for large R centred at 0. So the text is right to ask for (WN) at every scale.
10. *Symmetry.* If σ is doubling, one passes to T*, w, σ, p′; the kernel \overline{k(y,x)} satisfies (WN) with x′ and y′ exchanged. This is where the second half of (WN) is used, and only there.

## 4. Examples with a known answer

**E1 (w doubling, σ on a line, exact norm).** n = 2, σ = length on {x₁ = 0}, w = |x₁|dx. Fourier transform in x₂: R₂ (kernel (x₂−y₂)/|x−y|³) has the multiplier −2iξK₀(|x₁ξ|), so ‖R₂f‖²_{L²(w)} = 8∫₀^∞uK₀(u)²du‖f‖² = 4‖f‖²: R₂ is 2 times an isometry. The tests are ‖R₂1_I‖² = 4|I| = N²|I|. R₁ has the multiplier 2sgn(x₁)|ξ|K₁(|x₁ξ|), ∫₀uK₁² = ∞: unbounded, and its test on 1_I diverges like log(1/a). For both B4 is right, and the A₂ condition (which holds for this pair) does not decide. Numerically confirmed.

**E2 (w = dx, every p, every Ω).** By (0.2) for one cube the tests give σ(R) ≤ C|R|, so σ = f dx, f bounded. If Ω has mean 0, T is bounded for all these σ (classical); if the mean is ≠ 0, T_{a,b}1_R ~ c f log(1/a) at almost every point, so tests and norm are infinite unless σ = 0. B4 agrees.

**E3 (σ = δ₀).** See 3.7: B4 reduces to a statement on annuli that is true by doubling.

**E4 (B6, exact norm).** n = 2, w = length on the x₁-axis, σ = |y₂|dy. This is the dual of E1 with the coordinates exchanged: ‖R₁‖_{L²(σ)→L²(w)} = 2. (V₁) holds with c₁ = 1/12.

**E5 (doubling cannot be dropped in "(0.2) is necessary", already for n = 1).** K(z) = sin(log z)/z for z > 0, K(z) = 0 for z < 0, k(x,y) = K(x−y): |K^{(j)}| ≤ C_j|z|^{−1−j}, and (WN) holds with c₀ = e^{−π}, C₂ = e^{π}. Let σ = e^{2x}dx, w = e^{−2x}dx. Then ‖T_{a,b}f‖_{L²(w)} = ‖(K_{a,b}e^{−z})∗(fe^{y})‖_{L²(dx)} ≤ C‖f‖_{L²(σ)} uniformly, since the multipliers of K_{a,b}(z)e^{−z} are bounded (split at z ~ 1/(1+|ξ|): below, ∫sin(log z)dz/z over any interval is ≤ 2 in absolute value; above, integrate by parts; sup |m| ≤ 2.1 in the numerical check for a = 10^{−2}, …, 10^{−8}); but w(I)σ(I)|I|^{−2} = (sinh|I|/|I|)² → ∞. Neither measure is doubling. (One-sided singular integrals of Aimar, Forzani and Martín-Reyes; for n ≥ 2 see the sheet, Theorem 2(iii).) So (WN) alone gives no A₂ condition: doubling is used in an essential way.

**E6 (B7, computed exactly).** The tree of the proof, with exact positions t_ℓ, β from 0.1 to 1.9, M ≤ 8, up to 2900 leaves: constant of (LT) ≤ 3.1, constant of (N_β) ≤ 1.7, all X_ℓ(P) > 0, |Vf|²/‖f‖² = 1.0, 2.9, 5.2, 8.0 for M = 2, 4, 6, 8 (β = 0.1): linear growth, above 3M/16.

Programs and outputs: n017_B2_audit_code/.

## 5. Issues (fatal: none), with the exact text of each fix

**C1 (to be fixed, wording; B2.0 and headline of B7).** "The core theorem of [A]" is Theorem 3 of [A] (class 𝒞_m, Taylor polynomials, weights). B7 disproves the analogue in the dyadic model [A], 5.0, not a variant of Theorem 3; and the last sentence is an explanation, not a proved part. Replace the claim in B2.0 by:
"**Proposition B7 (obstruction for the method).** In the dyadic model of [A], 5.0, the operator V need not be bounded if the size condition is required only 'in total', that is (N_β), and not for each of the D terms separately; precise statement in B2.4. *Explanation, not a part of the proposition:* for one Riesz transform and two arbitrary measures the condition 𝒜_P of [B] gives the size only in total. We did not examine whether Theorem 3 of [A] fails under the corresponding weaker form of (K1)."

**C2 (to be fixed, citation; B2.6, B2.1 (D3)).** Hytönen's condition is one-sided: for every y and r > 0 there is x with |x−y| ≥ r and |K(x,y)| ≥ c/rⁿ. Replace the first sentence of "Sources" by: "The first half of (WN), the one with x′, is the notion of a non-degenerate kernel of Hytönen (J. Math. Pures Appl. 2021, arXiv:1804.11167, (1.1)); (WN) is its symmetric form. The upper bound |x′−z| ≤ C₂s is automatic with C₂ = (C₀/c₀)^{1/n}, because c₀s^{−n} ≤ |k(x′,z)| ≤ C₀|x′−z|^{−n}." In (D3) replace "(classical; …)" by: "(L. Grafakos, L. Liu, D. Yang, Math. Scand. 104 (2009), 296–310, Theorem 1.2: spaces of homogeneous type; ℝⁿ with the maximum norm and w is one, and M_w is at most C times the maximal function over balls)."

**C3 (to be fixed, credit; B2.6).** Two earlier results with ONE doubling measure must be quoted. After "Sawyer and Wick (arXiv:2211.01920, quadratic, 1 < p < ∞)" add: "One doubling and one arbitrary measure: (a) D. Cruz-Uribe and J.-O. MacLellan (arXiv:2004.08988, Theorem 1.3): if the kernel is non-degenerate on all lines of ONE direction u₀, w is doubling in this direction and σ is arbitrary, then the scalar one-scale condition sup_R w(R)σ(R)^{p−1}ℓ(R)^{−np} < ∞ is necessary, already for the weak type inequality; with a tail in σ (Theorem 1.5) they assume that σ is doubling too. (b) M. Lacey, E. Sawyer and I. Uriarte-Tuero (Anal. PDE 5 (2012), 1–60, arXiv:0807.0246) characterize the inequality for maximal truncations of the Hilbert transform, with a testing condition on the functions 1_E, E ⊂ Q, and give sufficient conditions of this type in ℝⁿ." Replace "*New as far as we can tell* (no separate long search): one measure arbitrary, all kernels with (WN)." by: "*New as far as we can tell* (short search): the characterization by tests on indicators when one measure is arbitrary; the necessity of the quadratic condition (0.2) with both tails, derived from the tests alone, for all kernels with (WN), also with one-sided zeros."

**C4 (cosmetic; B5).** Write: "the operators T_{a,b} are bounded from L^p(σ) to L^p(w) uniformly in a, b if and only if the quadratic tests on 1_R (output on all of ℝⁿ) hold for T_{a,b} and T*_{a,b} uniformly in a, b."

**C5 (cosmetic; B2.2, constants).** After "for δ and Λ₀^{−1} small" add: "(Λ₀ = max(2√n, 2^{n+2}√nC₁/c₀) and δ = 1/Λ₀ will do: then ξ and y have distance ≤ s/4 from x′ and c_R, and every point of the segments used has distance ≥ s/2 from the other variable)". For M: "side of S ≤ min(½, 2^{−n−2}c₀/C₁)s/√n".

**C6 (cosmetic; B2.4).** Say that the cube with z_t belongs to 𝒮 and has no leaves, and that σ on R_M may be a point mass. The last sentence of the remark is true for β = 1; add "for small β one sees the growth: β = 0.1, M = 8 gives |Vf|²/‖f‖² = 8.0 with 1152 leaves".

**R1 (stronger, no change in the proof).** *If w is doubling, only the first half of (WN) (points x′) is used, in (1) with z = c_R and in (2) with z = y; if σ is doubling, only the second half (points y′).* So for doubling w Theorem B4 holds for all smooth kernels that are non-degenerate in the sense of Hytönen.

**R2 (optional, stronger; mine, not audited).** *Proposition B6 holds if (V_i) is assumed only for the cubes R centred at points of supp w.* As stated, (V_i) for ALL cubes excludes for example the length on a line that is neither parallel nor orthogonal to e_i (a cube may cut off a very short piece at a corner); the centred form admits every line not orthogonal to e_i (c₁ = v_i²/12, v the unit direction), graphs of Lipschitz functions over the x_i-axis, etc. *Proof.* Let R be a cube with w(R) > 0. Choose a maximal set of points z_l ∈ supp w∩R with mutual distances ≥ ℓ(R)/8 in the maximum norm; there are at most C(n). The closed cubes P_l with centre z_l and side ℓ(R)/4 cover supp w∩R and lie in 2R. For every y, summing (V_i) for the P_l: c₁ℓ(R)²w(R)/16 ≤ C∫_{2R}|x_i−y_i|²dw(x). Integrate over y ∈ R: w(R)σ(R) ≤ C𝒜_P²ℓ(R)^{2n}. *First tail:* in the same way, with centres in supp w∩(2^jR∖2^{j−1}R) and side 2^{j−3}ℓ(R): (2^jℓ(R))²w(2^jR∖2^{j−1}R) ≤ C∫_{2^{j+1}R∖2^{j−2}R}|x_i−y_i|²dw for every y; multiply by (2^jℓ(R))^{−2n−2}, integrate over y ∈ R, sum over j (bounded overlap). *Reverse doubling:* let z ∈ supp w∩R, R′ = closed cube with centre z and side 2ℓ(R) ⊃ R. The argument of the text for the cubes 2^jR′, all centred at z, gives w(R) ≤ w(R′) ≤ C2^{−εj}w(2^jR′) ≤ C2^{−εj}w(2^{j+2}R). *Second tail:* as in the text. ∎

**R3 (optional; mine, not audited).** *The same for symbols of higher order.* Let k(x,y) = Ω_m(x−y)Ω′((x−y)/|x−y|)|x−y|^{−n−m} as in [B], Corollary B3 (for example a Riesz transform of order m), p = 2, and inf_y∫_R|Ω_m(x−y)|²dw(x) ≥ c₁ℓ(R)^{2m}w(R) for all cubes R; σ arbitrary. Then sup‖T_{a,b}‖ is comparable with the tests on 1_Rq, deg q ≤ m, for T and T*. *Proof.* In [B], B1.3, only 1_Sbᵀe and 1_Saᵀe are tested; here the b_j, a_j are monomials of degree ≤ m, and 1 is one of them. So 𝒜_P is bounded by these tests. The proof of B6 applies with ℓ² replaced by ℓ^{2m}; for the reverse doubling take y = c_R: c₁w(2^jR) ≤ C(4^{−mj}w(R)+w(2^jR∖R)). ∎ (Compare [B]: degree n+2m for two arbitrary measures. For doubling w Theorem B4 is better: q = 1.)

## 6. The question of the sheet; novelty

**Question of the sheet** ("degenerate kernels and arbitrary measures, for example one Riesz transform"). B4 answers it for all 1 < p < ∞ and all homogeneous smooth kernels ≢ 0 *if one of the two measures is doubling*: a necessary and sufficient condition, by quadratic tests on indicators only, global (output on ℝⁿ). It extends Theorem 1(c) of the sheet (both measures doubling, p = 2, Stein elliptic kernels) to one doubling measure, all p and (WN), but there the tests are local (1_QT1_Q); B4 does not contain that part, and whether local tests suffice in B4 is not discussed. Still open: two arbitrary measures with tests on indicators (one Riesz transform, p = 2: polynomials of degree ≤ n+2 by [B]; indicators or 1, x_i only: open); p ≠ 2 for two arbitrary measures; kernels without (WN). B7 is no evidence against the open statement for Riesz transforms, only against one method; the text says this correctly.

**Novelty and credit.** Three search queries on this question (30 December 2026) and the papers found for part B. Known: (i) both measures doubling: Sawyer 2022; Alexis, Sawyer, Uriarte-Tuero, arXiv:2111.06277, p = 2; Sawyer and Wick, arXiv:2211.01920, and arXiv:2308.15739, all p with quadratic conditions; (ii) *necessity of the scalar one-scale A_p condition with one doubling measure and a kernel that is non-degenerate in one direction only: Cruz-Uribe and MacLellan 2020* (C3; not cited on the sheet N017 nor in its two papers), so the basic observation behind B2.2 is not new; (iii) one doubling measure, maximal truncations, other tests: Lacey, Sawyer, Uriarte-Tuero 2012; (iv) arbitrary measures: only the vector of Riesz transforms (arXiv:2612.32079, 2612.37913). I found no characterization by tests on indicators with one doubling and one arbitrary measure, neither for a single Riesz transform nor for kernels with (WN). New in B4 is therefore: the quadratic condition with both tails from the tests alone, without doubling of the second measure, and the resulting characterization; the main work for the latter is in [A], Theorem 1. The claim of novelty is adequate after C3.

## 7. Not checked

[A], Theorem 1 (used as a black box, as told; I read its statement, Section 9 and the remark in Section 10, not its proof); [B] only as in my earlier audit; the sheet's Theorem 2(iii); the papers named above beyond the quoted statements. R2 and R3 are my own additions and have not been audited by anyone. The numerical results illustrate, they prove nothing.

## 8. Log
- 09:42 PT. Skeleton saved.
- 09:46 PT. Text read completely; [A]: Section 0, 5.0, 9, 10 read (statement of Theorem 1, definition of the tests (0.1), of (0.2), of the class of k_{a,b}, the model). First derivation of every step: B4 first half (1) and second half (2), (D1)–(D3), B5, B6 (one scale, first tail, reverse doubling, second tail), B7 (masses, (LT), (N_beta), lower bound): no error found so far. Next: hostile second pass (infinite order zeros, atoms, truncations, boundary of cubes), exact check of B7 by a program, examples, search.
- 09:50 PT. check_b7.py: the tree of B7 built literally (exact positions t_l), beta = 0.1 to 1.9, M up to 8: K_LT <= 3.1, K_N <= 1.7, |Vf|²/|f|² grows linearly in M (0.35, 1.0, 2.1, 3.5, 5.4, …, 8.0 for M = 8) and is above 3M/16; all X_l(P) > 0. Search: one doubling and one arbitrary measure occurs in Lacey, Sawyer, Uriarte-Tuero, arXiv:0807.0246 (maximal truncations, sigma doubling); not cited in the text.
- 09:52 PT. Example with a known norm for B4 (check_b4.py): n = 2, σ = length on {x_1 = 0} (not doubling), w = |x_1|dx (doubling): R_2 is 2 times an isometry from L²(σ) to L²(w), the tests give 4|I| = N²|I| exactly; R_1 is unbounded and its test on 1_I diverges like log(1/a). Both agree with B4. Sources: Hytönen's condition (arXiv:1804.11167, (1.1)) is only the FIRST half of (WN); this half is all that is needed if w is doubling.
- 09:58 PT. check_onesided.py (example E5: (WN), bounded, A_2 fails, no doubling). References checked: Grafakos, Liu, Yang 2009; Hytönen 2021. Two more search queries. FOUND: D. Cruz-Uribe, J.-O. MacLellan, arXiv:2004.08988, Theorem 1.3: kernel non-degenerate in ONE direction, one measure directionally doubling, the other arbitrary: the scalar one-scale A_p condition is necessary; Theorem 1.5: with one tail if the other measure is doubling too. Not cited in the text; Sections 5 (C3) and 6 to be corrected accordingly.
- 09:59 PT. C3 and Section 6 corrected accordingly. Report read once more from the beginning to the end; two small inaccuracies removed (3.7, E5).
- Finished Wed Dec 30, 09:59 PT 2026.
