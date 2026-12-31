Curated by Paata Ivanisvili

# Hostile audit of n017 B3: one Riesz transform, p = 2, two arbitrary measures, tests on 1_R(α+βx_i) (N017)

**Verdict: VALID WITH FIXES.** Theorems B9 and B8 are proved after one short repair. I derived every step of the text myself; the key estimate, Lemma 7.1 and the induction are correct. One argument is wrong as written: in 7.4, case (U), a sum over the good cubes J ∋ x is not controlled by the argument given: 6.3 claims that the cubes of 𝒥 are disjoint, but they are nested. The repair uses only facts that are already in the text (F1, complete text in Section 5). A second correction concerns a statement, not the proof: K > 0 is used at more places than B3.0 says (F2). No counterexample; for a sign changing K the proof breaks down where it should (3.6).

Text audited: n017_B3_audit_version.md, md5 ba96cab106bd577b1826d75c7fc3b234. Used: [S] = targets/two-weight-general-kernels/constructor_S.md, md5 cc35427a79524fd69be50a4b9f8eaa2e (Lemmas 1–3, (2.3), (3.5), Section 6: read again); [B] = n017_B_audit_version.md, md5 668714fa8d1afb66b802aff6c2a573bc (proof of Theorem B1(ii); my earlier audit: VALID). Automated reader. Started Wed Dec 30, 10:37 PT 2026; finished: see the last line.

## 0. Claims and verdicts

| Claim | Verdict |
|---|---|
| **Theorem B9**: ‖T‖ ≤ C(𝒜+𝒯+𝒯*), kernels (x₁−y₁)K, K > 0 with (K) | **VALID WITH FIXES** (F1) |
| **Theorem B8**: one Riesz transform R_i, p = 2, all pairs σ, w: bounded ⟺ tests on 1_R(α+βx_i) | **VALID WITH FIXES** (only through B9) |
| B9 ⟹ B8 (necessity of 𝒜, passage to truncations, constants independent of a, b) | VALID |
| Theorem 3.1 (core), for m = D, and the induction m+1 → m given Proposition 5.2 | VALID |
| Proposition 5.2: cases e₁ ≥ 1 and e₁ = 0, reduction to (6.8) | VALID |
| Key estimate (6.8): Lemma 7.1, estimates (i)–(iii), interpolation, summation of (V), (N) | VALID |
| Key estimate (6.8): summation of (U) | wrong as written; repaired in F1 |
| "K > 0 enters only in B3.7" | not correct (F2) |
| "not claimed": other polynomials P, p ≠ 2, local tests | correct |

## 1. Step table (N = n+1, N₀ = N+2)

| Step | What I checked | Result |
|---|---|---|
| B9 ⟹ B8 | 𝒜 = 𝒜_P of [B] for P = x₁−y₁, exponent 2n+2m = 2N; r^jφ^{(j)}/φ bounded; K_{(a,b)} bounded (2A₀ ≥ N), decay A₁ = 3N+2 > N+n; \|χχ−φ\| ≤ Cθ for all a < b; annuli: ≤ C𝒜 each. | OK |
| 1.1, 1.2 | scaling; ‖T‖ < ∞ (Schur); (A); (1.1) with [S], (3.5): 0 ≤ L_P ≤ Σ(P), Σ_CV(C) ≤ V(P)−sΛ_P[c_P(s)]. | OK |
| 1.3 | all inequalities between ε₁, γ′, γ, N₁; order ε₁, γ′, γ, κ (C₉ does not depend on κ). Program for n ≤ 12. | OK |
| 1.4, 2.1–2.3 | (1.4); (2.1); [S], Section 6, cases (I)–(III) with ℓ(J)^2D^{−2N−2}·D^{2N}; far terms 2^{−(1−γ)(j−k)}. | OK |
| 3.1 | (3.1); Σ_{ch_d}W_S ≤ 2^{ε₀d}W_P. "W_S ≤ w_S" holds with the factor (1−2^{−ε₀})^{−1} < 3.5. | F3 |
| 3.2–3.4 | basis of 𝒫; (3.2); Abel summation in V; functionals vanish on ker Σ. | OK |
| 3.5 | (K1): gain 2^{−2d}·2^d ≤ 2^{−ε₀d}; (K2): exponent N₁+2γ′, y-derivative N₁+γ′; pairs that are not inside: i ≤ C_κ. | OK |
| 4.1 | Lemmas 1–3 of [S] with constants c ∈ ℂ², weights 4^{−N}: the only number that enters is 2ⁿ4^{−N}, on both sides of the telescoping; (4.1) from the first half of 𝒜. | OK |
| 4.1 Lemma, 4.2 | \barϑϑ^T ≤ 𝖳_ℓ; ΣN_C ≤ 3m̂_P; discretization of ξ; 2N₁−1 ≥ 2N+1; (F2), (F3). | OK |
| Lemma 5.1 | (i) coefficients on S₁; (ii) d(J,P) ≥ (γ′/γ)i−C_κ for all J in Q, ε₀γ′/(2γ) ≥ 4N₀+4 ≥ 2N₁. | OK |
| 5.3 | Σa(S) ≤ a(T)/2; chains ≤ 3C₂; v′_ℓ ∈ 𝒬*_{m+1} with (K1), both cases e₁ = 0, ≥ 1; V_T−E_T in the class m+1. | OK |
| 5.4, 5.5 | (f^{(T)})_S = f_S−f_T; (5.6); telescoping over parts c; v_c(x^e) = 0; (5.7); (K1)–(K3) for V^♮; Carleson for θ_P². | OK |
| 6.1 | ρ_P² ≤ CK(𝔼2^{−d/4})²; (5.1); (5.2) by Cauchy–Schwarz. No sign of K. | OK |
| 6.2, 6.3 | (6.2); (5.1); B(ℓ), ℬ₁, ℬ₂ disjoint; (6.3)–(6.5). Needs \|D^eK\| ≤ CK\|x−y\|^{−μ}. | OK; F1, F2 |
| 6.4 | (6.6) (Harnack chains outside J), (6.7), second term with η^{2ϑ}, c_{P,P′} ≤ Cσ(P∖P′), passage to the P″. | OK |
| 7.1, 7.2 | (a) variance identity; (b), (c); peaks: factor 2^{(2−2ε−ω)d}. | OK |
| Lemma 7.1 | see 2.1. | OK |
| 7.4 (V), (N) | see 2.2; exponents by program. | OK |
| 7.4 (U) | the sum over (J,B) for fixed x is not bounded by the argument given. | **F1** |

*Order of the constants:* n, C_{ij} → N₀, ε, ε₀, ϑ, B, C₉ → ε₁ → γ′ → γ → κ → c_κ, C_κ; then for each m = D, D−1, …, 0: K → C₂(K); C₃ → s → δ₁ → C₄ → c₁(κ) → C₀(κ) → C_κ(K). Nothing depends on M, L, the grids, the measures, ‖T‖, sup K, a, b.

## 2. The deciding points, own derivation

**2.1 Lemma 7.1: why a large field Z_P(x) is paid by n_R, T1_S or T1_B.** Fix x ∈ J, the chain of cubes B ⊊ … ⊂ S and u(y) = x₁−y₁. For K > 0 the field of the ring A_R is E_R = E⁺_R−E⁻_R, and *the sign of the integrand is the side of y*: E^± lives on {±(x₁−y₁) > 0}. Let P be a peak, e = Z_P(x), E⁺_P ≥ E⁻_P. Since T_R(x) is the sum of T_B(x) and of the E's of the rings below, there are three possibilities.
- *Balance near P or cancellation by E⁻ later.* Then masses of σ lie on both sides of x₁ in one cube R: X₊X₋ ≤ ¼σ(R)𝔢(R) ≤ Cℓ(R)^{2N}σ(R)/w(R), because w(R)𝔢(R) ≤ ∫_R∫_R(z₁−y₁)²dσdw. This gives e² ≤ C2^{2N·d(P,R)+…}σ(R)/w(R): (7.6).
- *No cancellation.* Then T1_S(x) ≥ e/2, alternative (U); or the loss is already in T1_B: (V).
- *Cancellation at a cube R_{I_*} much larger than P.* The factor 2^{2N·I_*} in (7.6) is not allowed. Here positivity gives new information: up to R_{I″} the sum is ≥ ½𝒫, at S it is ≤ 𝒫/16, so the far field Φ(z) = ∫_{S∖R_{I″}}(z₁−y₁)K(z,y)dσ(y) is ≤ −(7/16)𝒫 at z = x. For z ∈ R_I, z₁ ≤ x₁: (z₁−y₁)K(z,y) ≤ (x₁−y₁)K(z,y), *because K(z,y) > 0*, and K(z,y) = K(x,y)(1+O(2^{−(1−2ε)(i−I)})) for y in the ring i, because dist(x,A_{R_i}) ≥ c2^{−ε(i−I)}ℓ(R_i) (goodness of J and the choice of C₀(R_I)) and |z−x| ≤ Cℓ(R_I). So Φ(z) ≤ −¼𝒫+C·Err for ALL these z, not only for x. Hence |T1_{R_{I″}}|+|T1_S| ≥ e/8 on {z ∈ R_I : z₁ ≤ x₁}. If this set has at least half of w(R_I), the tests give w(R_I)e² ≤ C(σ(R_{I″})+∫_{R_I}|T1_S|²dw). Otherwise most of w in R_I lies in z₁ > x₁, on the other side of x than the σ-mass that makes E⁺_P; then (z₁−y₁)² ≥ (x₁−y₁)² and (A) for R_I give w(R_I)e² ≤ C2^{2N·I+…}σ(P).
- If σ(R_{I″}) ≫ σ(R_I), nothing is proved at R_I, but a factor 2^{−B(I″−I)} in σ is gained (light step), and one repeats with I″. If Err is large, a much larger ring i has Z_{R_i} ≥ 2^{(1−4ε)D}e; one passes to P′ = R_i, and the maximal choice of i reproduces (7.3). Both loops stop at S.

I checked each of these steps with the constants of the text: (7.4): 1−1/8−1/64−(s+2)δ₁ = 0.79 ≥ ¾; (7.5): 1−¼−⅛ = ⅝ ≥ ½; (7.9): ¼−⅛ = ⅛; (7.3) for l+1: 1/200+1/200 ≤ 1/64; C₄ does not depend on C₀. In (7.7) K is evaluated only at y ∉ R_{I″} ∋ z; so no singularity occurs, and no goodness of z is needed.

**2.2 Summation of (N).** For a pattern (j,d₁,I_l,D_l,I′) and fixed R the good cubes J have one generation; so here they are disjoint. (i) uses n_R and the smallness of the leaves, η_R², and loses 2^{(2μ−2)𝓓+C𝓘}; (ii) uses only 7.1(b) and gains 2^{−(B−n)𝓘} from the light steps; (iii) uses 7.1(b) at P_L and gains 2^{−2(1−4ε)𝓓} from the growth of Z. The product (i)^ϑ(ii)^{(1−ϑ)/2}(iii)^{(1−ϑ)/2} has negative exponents in all variables because ϑ(2μ+1) ≤ ⅛ and B is large, and it contains η_R^{2ϑ}w(R)n_R². As η_R^{2ϑ} ≤ ρ_R and w(R)n_R² = ∫_R(dσ+|T1_S|²dw), the path condition Σ_{R∋y}ρ_R ≤ 3C₂, valid for every y, gives Cσ(S). If η_R = 0, there are no leaves in R and (i) gives 0. ✓.

**2.3 Why the induction closes.** Between two stops the block of the monomial x^e is absolutely bounded (5.2); so E_T, and by (5.5) also its part in the tests (K3), may be removed, and v_ℓ(x^e) becomes 0. Over the stops only the scalar products with the fixed function g are needed, (5.6), and there the pieces f^{(T)} are orthogonal. The rest is a paraproduct with respect to the measure a (V₁) and martingale differences ⟨·/g⟩_c−⟨·/g⟩_{S₁} (V₂), whose functionals have v_c(x^e) = 1−1 = 0. All three conditions pass to the new data with constants C(K); D steps. Correct.

## 3. Answers to the attack points of the task

**3.1 (1) Key estimate, constants, positivity.** The order θ = 2ϑ (fixed by N₀), ε₁, γ′, γ, κ is consistent; every condition was checked by a program for n ≤ 12 and all μ (largest exponents: 𝓓 −0.85, 𝓘 −31, d₁ −1.97, j −0.247). K > 0 is used at the following places (F2): in (6.3), (6.6) and (7.8) through log K; in the identification of the sign of the integrand with the side of y (E^±, 7.1(a), (7.4)–(7.6)); in (7.7), where an inequality is multiplied by K(z,y). In (7.7) y runs over S∖R_{I″}, z ∈ R_I ⊂ R_{I″}: K(z,y) is finite and positive, |z−y| ≥ ½|x−y|. Correct.

**3.2 (2) Goodness for measures that charge hyperplanes or points.** Valid. The probability that J is not good is a statement on the distance of the cube J from the hyperplanes of the other grid; no measure occurs in it. For almost every shift the countably many boundary hyperplanes are null sets for σ and w, since only countably many hyperplanes {x_m = c} are charged. Points of w near a boundary are never excluded inside a good J; what is used is only dist(J, A_P) ≥ c2^{−γd(J,P)}ℓ(P). Pairs (Q,P) that are not inside are treated in Lemma 5.1(ii) with W_Q, which counts only the good J.

**3.3 (3) Stopping, η_R = 0, degenerate cubes.** (5.1) gives Σ_{st(T)}a(S) ≤ ½a(T). If η_R = 0, then R contains no leaf below it and contributes 0. If σ on P lives on a hyperplane x₁ = const or in one point, Σ(P) has rank 1; the projections, F, β_S, B_P and all functionals depend only on b^Tc in L²(σ|_P), by (K3); inverses are taken on ran Σ(Q₀), where m̂_P > 0. If w on Q lives on x₁ = const, then W_Q[x₁−t_Q] = 0 and (K1) forces v_ℓ(x^e) = 0 for e₁ ≥ 1. No division by 0 occurs (|Q|_* > 0 if a_Q > 0, by (6.2)). Common point masses: k(x,x) = 0, and y ∈ A_R never equals x ∈ J.

**3.4 (4) Necessity of 𝒜.** The same quantity as in [B] (m = 1); [B], (6), (6*), (7) use only the functions 1_S(α+βy₁), 1_S(α+βx₁), at most two for each S. Correct.

**3.5 (5) Truncations.** T_{a,b} is compared with the algebraic truncation T_{(a,b)}, whose kernel satisfies (K) with constants independent of a, b; the difference is ≤ C𝒜 ≤ CK₃. This is needed, because χ(|x−y|/a)K does not satisfy (K) (it vanishes for |x−y| ≤ a). Correct and uniform.

**3.6 (6) Sign changing K.** The proof fails, at the right places.
- (K) with |K| on the right side cannot hold: for n ≥ 2 the set {x ≠ y} is connected, and a zero of K would propagate by Gronwall's inequality. If one keeps only |D^iK| ≤ C|x−y|^{−N−i} and replaces K by the majorant |x−y|^{−N} in Z_P, then (6.3)–(6.7) survive, but **Lemma 7.1 is false.** *Example:* n = 2, K = (x₂−y₂)|x−y|^{−4} (k = kernel of a second order Riesz transform), x = (τ,0), σ = δ_{(0,−1)}+mδ_{(0,M)} with m such that T1_S(x) = 0, w = τ^{−2}δ_x+Wδ_{(0,0.3)}. All masses except x lie on x₁ = 0, so W does not enter ‖T‖, the tests or 𝒜; these are ≤ 1. But Z_P(x) ≈ τ, T1_B(x) = T1_S(x) = 0, and n_R² ≤ σ(R)/W → 0 for W → ∞: neither (V) nor (U) nor (N). The line that breaks is (7.7): z = (0,0.3) has z₁ ≤ x₁, but K(z,y) < 0 for the far mass, so T_S(z)−T_{R_{I″}}(z) = 0 is not ≤ T_S(x)−T_{R_{I″}}(x) ≈ −τ. For K = |x−y|^{−3} the same points give T1_S(x) ≈ 2τ, alternative (U).
- For n = 1 there is no monomial with e₁ = 0; only 6.1 is used, and no sign. Then B9 is true for every smooth kernel on the line, with tests on span{1,x}; this is Theorem 1(H) of the sheet for n = 1. Consistent.
- I did not find a sign changing K for which the *statement* of B9 fails; so it is open whether positivity is necessary for the theorem or only for this proof.

## 4. Examples and numerical tests

- **n = 1.** B9 is Theorem 1(H) of the sheet for n = 1 (3.6). B8 for the Hilbert transform is weaker than the known theorem (indicators suffice). Consistent.
- **Known answers from my report on part B:** one hyperplane x₁ = const (T = 0); parallel hyperplanes (positive kernel, Sawyer); perpendicular lines (Hardy operators, N² ≈ Muckenhoupt's constant ≈ 𝒜²); products σ₁⊗dx′, w₁⊗dx′ (norm of the two-weight Hilbert transform). In the first three cases tests on indicators are sufficient by the known theorems; for products B8 is consistent with the theorem on the Hilbert transform (I did not derive one from the other).
- **Lemma 7.1, direct test** (check_lemma71_random). Random chains of up to 21 scales around a point x, normalized by (A) and the tests, with one far ring rescaled so that T1_S(x) = 0; so only (N) is possible. K = |x−y|^{−3}: in 16725 critical cases the constant needed in (N) was ≤ 2⁶, and ≤ 2^{2.7} for 9 or more scales: no growth. Control K = (x₂−y₂)|x−y|^{−4}: up to 2^{12}; by the example in 3.6 there is no bound.
- **Theorem B8 on planar measures** (check_affine_plane; uniform, Cantor type, slab of width 10^{−3}, common points; 24 and 48 points; squares; affine tests only; hill climbing over the masses): ‖T‖²/(𝒯²+𝒯*²) between 0.50 and 0.78.
- **Thin slab limit** (check_slab_search; kernel (t−s)|u−v|^{−3}, positions, t, s and masses optimized by a gradient method, tests on intervals only): largest ‖T‖²/max(𝒯²,𝒯*²,𝒜²) = 1.84, 1.80, 1.94, 1.77 for 3, 4, 6, 9 points on each side. For sign changing K of order 3 the values are similar (≤ 1.85): the search gives no hint that the statement of B9 is false for them. (For 13 points only 9 starts: no information.)

These tests found no contradiction. They have no proof value.

## 5. Issues, with the exact text of each fix (fatal: none)

**F1 (to be fixed; a wrong argument, repaired; 3.1, 6.3, 7.1(c), 7.4).** 𝒥 contains good cubes of *all* generations. They are nested: one point x can lie in M+1 cubes J ∈ 𝒥. In 7.4 (U) the text bounds Σ_{B∋x}α⁺_B "since for fixed J the numbers d(J,B) are different". For fixed x one has to sum over J too, and this argument gives only M·C(K). Replace:
- *3.1,* "Clearly W_S ≤ w_S": "A point lies in at most one J ∈ 𝒥 of each generation; so W_S ≤ Σ_{d≥0}2^{−ε₀d}w_S ≤ 4w_S."
- *6.3,* the sentence "Below x always denotes … Q(J) ⊆ B).": "Below x stands for a pair (J,x), x ∈ J ∈ 𝒥, J(x) := J, and ∫_Bφdw := Σ_{J∈𝒥,Q(J)⊆B}∫_Jφ(J,x)dw(x). The J of one generation are disjoint, those of different generations may be nested. So for fixed B (or P) and fixed d(J,B) (or d(J,P)) this is an integral over a subset of B (or P)."
- *7.1(c),* "α⁺_B ≤ ρ_B for B ∈ ℬ₁": "α⁺_B ≤ 2^{−(ε₀/2)d(J,B)}ρ_B for B ∈ ℬ₁. Hence for x ∈ B ∈ ℬ: Σ_{J∈𝒥, J∋x, Q(J)⊆B}α⁺_B(J,x) ≤ Cρ_B if B ∈ ℬ₁, and ≤ CK if B ∈ ℬ₂. (7.2′)"
- *7.4 (V):* add "by (7.2′)" after the first inequality.
- *7.4 (U):* "At most CΣ_BΣ_P2^{−ωd(B,P)}∫_Bα⁺_B|T1_S|²dw ≤ C∫_S|T1_S(x)|²(Σ_{B∈ℬ,B∋x}Σ_{J∋x,Q(J)⊆B}α⁺_B(J,x))dw(x). By (7.2′) the double sum is ≤ CΣ_{B∈ℬ₁,B∋x}ρ_B+CK ≤ C(K), because ℬ₁ ⊂ ℛ, Σ_{B∈ℛ,B∋x}ρ_B ≤ 3C₂, and the B ∈ ℬ₂ are disjoint. So (U) contributes ≤ C(K)∫_S|T1_S|²dw ≤ C(K)σ(S)."

I checked all other sums over x or J in B3.2–B3.7: they are made for one fixed generation of J (3.5 (K2), 7.1(b), (7.2), (i)–(iii)), for fixed d(B,P) and d(J,B) (6.4), or carry the weight 2^{−ε₀d} by definition (W_S, (6.4)); the h_ℓ are orthonormal for all J. Nothing else changes.

**F2 (to be fixed, a statement; B3.0 "Where positivity of K enters", B3.8 (1)).** Replace the first sentence by: "*Where positivity of K enters:* (1) through (K), which has K itself on the right side: log K is Lipschitz on the scale |x−y|. This is used in (6.3) (|D^eK| ≤ CK|x−y|^{−|e|}, K(x_Q,y) ≤ CK(x,y)), in (6.6) and in (7.8). (2) The sign of (x₁−y₁)K is the sign of x₁−y₁: definition of E^±_R, 7.1(a), (7.4)–(7.6). (3) (7.7). All this concerns the monomials with e₁ = 0, which exist only for n ≥ 2. Without positivity Lemma 7.1 is false." In B3.8, (1): "(7.7): here an inequality is multiplied by K(z,y) > 0; …".

**F3 (cosmetic, constants).** With F1: |P|_* ≤ 4w(P) in 6.2 (factor in η_P² ≤ CK𝔼2^{ε₁d}/𝔼2^d). In 3.5 the second inequality of (K2) holds with an additional factor √n (|y−y′|² ≤ √nℓ(P)|y−y′|). In (1.1), if 𝒮 has several maximal cubes, add over them. In 6.4 the remark on n = 1 is superfluous.

**F4 (to be fixed; LaTeX for the sheet).** The sheet uses T′_{a,b}, N, real polynomials; the label t:oneR is also used in the text proposed in [B] (this theorem replaces that one for m = 1); the condition that replaces A₂ should be stated; "not necessary" is true for n ≥ 2. Complete text:
```latex
\begin{theorem}[one Riesz transform, $p=2$, arbitrary measures]\label{t:oneR}
Let $\sigma,w$ be any positive locally finite measures on $\R^n$; common point masses are allowed. Let $1\le i\le n$ and $k(x,y)=(x_i-y_i)\,\Omega'(\frac{x-y}{|x-y|})\,|x-y|^{-n-1}$ with $\Omega'\in C^\infty(S^{n-1})$, $\Omega'>0$; for $\Omega'=1$ this is the kernel of the $i$-th Riesz transform. Then $N$ is comparable with the least constant $C$ such that for all $0<a<b<\infty$, all cubes $Q$ and all $q(x)=\alpha+\beta x_i$, $\alpha,\beta\in\R$,
\[
\|T_{a,b}(q\mathbf 1_Q)\|_{L^2(w)}\le C\|q\mathbf 1_Q\|_{L^2(\sigma)}\quad\text{and}\quad \|T'_{a,b}(q\mathbf 1_Q)\|_{L^2(\sigma)}\le C\|q\mathbf 1_Q\|_{L^2(w)} .
\]
So two test functions for each cube are enough: $\mathbf 1_Q$ and $(x_i-c)\mathbf 1_Q$, where $c$ is the mean of $x_i$ on $Q$ with respect to $\sigma$ (for $T_{a,b}$) or $w$ (for $T'_{a,b}$). For $n\ge2$ the $A_2$ conditions are not necessary (Theorem~\ref{t:uncond}(iii)); the following condition and its dual are necessary and take their place:
\[
\sup_Q\int_Q\int_{\R^n}\frac{(x_i-y_i)^2}{(\ell(Q)+|y-c_Q|)^{2n+2}}\,d\sigma(y)\,dw(x)\le CN^2 .
\]
\end{theorem}
```

## 6. The question of the sheet; novelty

**Question of the sheet** ("degenerate kernels and arbitrary measures, for example one Riesz transform", p = 2). After F1, Theorem B8 settles the example completely and in the best form so far: for every n, i and all pairs of locally finite measures, the truncations of R_i are uniformly bounded if and only if two functions are tested for each cube, for T and T*; no A₂ condition is assumed, and its replacement 𝒜 is necessary. It contains Corollary B2 of [B] (polynomials of degree ≤ n+2) and Proposition B6 of part B2; it does not contain Theorem B4 of part B2 (one doubling measure: indicators only, all p). *Still open:* whether 1_Q alone suffices for one Riesz transform and two arbitrary measures; local tests (output on Q only); p ≠ 2; other polynomials P with tests of low degree (Riesz transforms of higher order: [B], degree ≤ n+2m); symbols whose zeros do not come from a polynomial factor. Proposed sentence for "Not answered": "for $n\ge2$ and arbitrary measures, whether indicators alone suffice in (a) or for one Riesz transform; arbitrary measures and degenerate kernels whose zeros do not come from a polynomial factor, for example symbols with a one-sided zero;".

**Novelty and credit.** Nine search queries in the three audits of today (parts B, B2, B3): no such result found. An automatic search summary attributed the statement to arXiv:2612.32079 (Li, Shen, Volberg, Wick); I checked the text: affine functions occur there only for n = 1 (tests on span{1,x} for the Hilbert transform), and for single components only Theorem 3.1 is available, which assumes the one-tailed A₂ conditions and tests on polynomials of degree ≤ n. So the claim "new" is adequate. Credits that should stand in the text: random grids and good cubes (Nazarov, Treil, Volberg); device (3.5) and the maximal function (1.1) (Culiuc, Treil); polynomial cancellation and tests (Li, Shen, Volberg, Wick); the rank-one matrix measures of [B].

## 7. Not checked

[S] and [B] beyond the parts named at the top; the scalar Carleson embedding theorem (quoted); the numerical experiment of the constructor; Theorem 2(iii) of the sheet (used in F4 only for "not necessary", for which my report on part B has an elementary example). My own numerical tests illustrate, they prove nothing.

## 9. Log
- 10:37 PT. Skeleton saved.
- 10:38 PT. Text read once completely (289 lines). Checked: "B9 implies B8": 𝒜 is the 𝒜_P of [B] for P = x_1−y_1 (exponent 2n+2m = 2N), necessity from affine tests as in my audit of [B]; φ, K_(a,b) in class (K) uniformly; bounded, decay A_1 = 3N+2 > N+n; |χχ−φ| <= Cθ in all ranges, also b < 4a; dyadic sum <= C𝒜: **OK**. 1.1 (scaling, ‖T‖ < ∞), 1.2 ((1.1) with [S], (3.5)), 1.4 ((1.4)): **OK**.
- 10:40 PT. B3.2 (cancellation (2.1); cases (I)–(III) of [S], Section 6, with the exponents N, N+1; far terms), B3.3 ((3.1), (3.2), class, 3.5: (K1)–(K3) for the given operator, also for pairs that are not inside), B3.4 (Lemmas 1–3 of [S] with constants c in C² and weights 4^(-N); (4.1), Lemma 4.1, (a)–(d)): derived line by line, **OK**.
  FOUND (to be fixed): "W_S <= w_S" (3.1) and "these J are disjoint" (6.3) are false: 𝒥 contains good cubes of ALL generations, they are nested. The first costs a constant (W_S <= 3.5 w_S). The second matters where a sum over J is taken for fixed x, in 7.4 (U). To be traced through 6.3–7.4.
- 10:43 PT. B3.5: Lemma 5.1 (i), (ii) (exponents, W_Q for pairs near the boundary, ε₀γ'/(2γ) >= 2N₁), stopping (Σ a(S) <= a(T)/2, chains <= 3C₂, ρ_P <= C₂), (5.3)–(5.5), v'_l in the next class, (K1) for v'_l, V_T−E_T in the class m+1, (5.6), change of the base (V₁, V₂, (5.7), (K1)–(K3) for the parts c), paraproduct: **OK**. Degenerate Σ(P) (σ on a hyperplane x_1 = const, one point): all functionals vanish on ker Σ(P) by (K3), β_S and B_P depend on Δ_P f only: **OK**.
  B3.6: (6.1), case e₁ >= 1, (6.2), ρ_P, (6.3)–(6.5), (6.6), (6.7), second term, c_(P,P'), "(6.8) implies (5.2)": **OK**, also with nested J (all sums are for fixed d(B,P), d(J,B), or carry the weight 2^(−ε₀d)).
  Remark: the text says that K > 0 enters only in B3.7. Not true: (6.3) (|D^e K| <= C K |x−y|^(−μ), K(x_Q,y) <= C K(x,y)) and (6.6) (Harnack chains, log K) already need K > 0 (or |K| comparable with |x−y|^(−N)); to be corrected in the text (wording).
- 10:49 PT. B3.7 (key estimate): 7.1 (a)–(c), peaks, Lemma 7.1 (Step 1, (7.4)–(7.6), light steps, Case 1 with both alternatives, Case 2 and (7.3) for l+1), (i)–(iii), exponents (D: <= -1/2, I: <= -1, d_1: <= -1/2, j: <= -ε₀/8), number of patterns, last sum: derived line by line, **OK**, with one exception:
  **7.4 (U) as written is wrong**: "for fixed J the numbers d(J,B) are different" bounds the sum over B for ONE J; but x lies in good cubes J of all generations, so the sum over (J,B) for fixed x is only bounded by M·C(K), not uniformly in M. REPAIR (complete): α⁺_B <= 2^(−(ε₀/2)d(J,B))ρ_B for B in ℬ₁ and <= CK 2^(−(ε₀/2)d(J,B)) for B in ℬ₂; sum first over the J ∋ x with Q(J) ⊆ B (one per generation): <= Cρ_B, <= CK; then Σ_(B∈ℬ₁, B∋x) ρ_B <= 3C₂ (path condition), and at most one B ∈ ℬ₂ contains x. Same argument as in (V).
  Attack (6): for a sign changing K Lemma 7.1 is FALSE (three places; details to follow): the proof fails where it should.
- 10:55 PT. check_exponents.py: (1.3) and all exponents of 7.4 for n = 1..12, all μ: satisfied (largest exponents −0.85, −31, −1.97, −0.247). check_lemma71_sign.py: K = (x_2−y_2)|x−y|^(−4) (second order Riesz transform), 2 + 2 points: ‖T‖, tests, 𝒜 <= 1, Z_P(x) > 0, T_B(x) = T_S(x) = 0, but n_R² -> 0 for a large mass W on the line x_1 = 0: Lemma 7.1 fails for this sign changing K; for K = |x−y|^(−3) the same points give alternative (U).
- 11:01 PT. Report Sections 0–3, 5–7 written; LaTeX of F4 compiled. arXiv:2612.32079 checked: nothing on a single component without A_2 (an automatic search summary said otherwise). check_lemma71_random.py: 6000 random chains with forced cancellation T1_S(x) = 0, up to 21 scales: for K = |x−y|^(−3) alternative (N) holds in 16725 critical cases with a constant <= 2^6, no growth with the number of scales; control with K = (x_2−y_2)|x−y|^(−4): constants up to 2^12.
- 11:11 PT. Numerical programs finished (Section 4). Report read once more from the beginning to the end; imprecise phrases corrected (header, verdict of B8, 3.1, Section 4, number of searches).
- Finished Wed Dec 30, 11:11 PT 2026.
