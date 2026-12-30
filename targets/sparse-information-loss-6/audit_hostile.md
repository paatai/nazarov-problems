Curated by Paata Ivanisvili

# N028: hostile audit of four further texts (B2, B3, A6, A5; and A4 if not checked before)

Role: hostile auditor. Started Wed Dec 30 09:03:27 AM PST 2026 (Pacific time).
Status: finished 30 December 2026, 09:38 PT. Final verdicts below. No blind reconstruction and no other report on these texts was read (of `AUDIT.md` only the lines that name the audited files).

## 0. Files and check sums
Audited: n028_B2_audit_version.md fc2e30835ea9d282f16297bebf7309fe; n028_B3_audit_version.md 7a4c5fadaa9c080f79bb0adaa8eed595; n028_A6_audit_version.md eaf192d38fb2209898dfd44195138c69; n028_A5_audit_version.md 5a517ae309fca61ad262e8c5000c6013; constructor_A4.md 2f073ecb34863606d61ea7bc2b927392 (not checked before). All sums agree with the task.
Quoted there and used by me: constructor_B.md d783d3b0ce14e9d7b3d3c949bb4fdaab; constructor_A.md 8bf0e039801f336754077cead527b6a8; constructor_A2.md af538a486fa1a83abbbf6b4660fe3648. Certificate data: n028_A6_code/cert32_data.json ad7dffc2991902f1368ad67c3b6852f2.
My programs: folder `n028_more_audit_code` (outputs in `RESULTS.txt`).

## 1. Verdict table (final)
| text | statement | verdict |
|---|---|---|
| B2 | Theorem 4 (a), (b); Corollary 1 (i)-(iii) | VALID (relative to [B]) |
| B3 | Theorem 5 (a)-(c), (d) first part | VALID (relative to [B], [B2]) |
| B3 | Theorem 5 (d), n = 1 | VALID (relative to [B, Lemma 14], computer-assisted) |
| A4 (n = m = 2) | Theorem 5, Corollary 2, Theorem 6, Proposition 5 | VALID (Lemma 4 computer-assisted, re-verified exactly) |
| A6 | Theorem 9 (n = 3, m = 2), Proposition 10 | VALID (Lemma 4 computer-assisted, verified by a second, independent program) |
| A5 | Theorem 7, Theorem 8 | VALID |

## 2. Text B2 (md5 fc2e30835ea9d282f16297bebf7309fe): Theorem 4, Corollary 1

**Verdict: VALID** (relative to the quoted parts of [B] = constructor_B.md, md5 d783d3b0…: Lemmas 1, 2, 4, 7-9, 11, types (α)-(γ) of 5.2, tree (N1)-(N3); I re-derived the parts of [B, 5.2] and [B, Lemma 11] that carry the argument). No fatal issue, nothing to be fixed; two cosmetic remarks (C1, C2 below).

| step | what I checked | result |
|---|---|---|
| (1.1)-(1.3) | e(L) decreasing in S_L for fixed ∣L∣, both branches, ε_1, ε_m; exact rational test with 20000 random exponent vectors, m = 2..9 | correct |
| Lemma 17 | chain between R and R_0 inside one class has ≥ Y cubes; Y ≤ 3/t; (ii) by duality with M_σ | correct; Carleson w.r.t. σ_{l_1}, not dx |
| Lemma 18, Step 1 | [B, Lemma 1] for places l_1, i only; F_k are suprema, norm ≤ 1; ν z^{1-ϑ} optimised; b+b' ≤ 1 | correct |
| Lemma 18, Steps 2, 3 | ΣP_j ≤ C/t uses (2.2) with the disjoint H_R; ΣG_j ≤ C separately for p_i ≥ 2 and p_i < 2; three-fold Hölder over j; (1-b')ϑ = S_L | correct |
| Prop. 5 | all t_l < 2t because l_1 is the maximal index; e-∣I∣ = B_L/s_L; number of dyadic t is C log(e+a) | correct |
| 2.3 | induction on ∣L∣; ∣I∣ ≥ 2 gives ∣L∣ ≤ m-1; ∣I∣ = 1 uses only 2(m-β_i); logarithms: ∣L∣ ≤ m of them, one more for the norm version since K ≤ CN^{(m+1)/m} | correct |
| 3.1-3.2 | Πσ_k^{β_k} = 1; (3.1), (3.2); σ(D_{ι+}) = σ(D_{ι-}) by translation of the subtree | correct |
| 3.3 (i) | first kind / other cubes, s^{-nB_I}·s^{nB_I+∣I∣/4}; (3.4); lower bound on [-1,1]^n | correct |
| 3.4 (iii) | power of 2^{-κ}: ∣L∣+1-S_L-B_L = 1 | correct |
| 3.5 | far variables: s_k > β_k with Σ s_k = m possible since the omitted set is not empty; Schur test; (3.11), (3.12) with exponents 1/S_L and p_lS_L | correct |
| Lemma 19 | smallest index r_*, ϱ ≥ c2^{-r_*}; gain 2^{-r∣I∣/4} | correct |
| 3.7 (d), (e) | loss J^{S'}, gain J^{-β_{l_1}}; sum of exponents 1/p_i, 1/p_{l_1}, S' equal to 1 | correct |
| 3.7 (f) | Σk(ς) = 0 by oddness; the term ΠS_l drops; every other term has a Δ_l; Burkholder; S_L ≤ ½ and ≥ ½ | correct |
| Corollary 1 | k ≤ ⌈(m+1)/2⌉ ≤ m-2 for m ≥ 5, so ε_k ≤ m+k ≤ 2m-2; m = 3, 4; the table | correct (exact test) |

*Is the minimum over k really attained by examples?* Yes: Proposition 6 is for every L with 1 ≤ |L| ≤ m and every n ≥ 1, and gives ‖A‖/N_2 ≥ cΛ^{-1}J^{s_L} with K ≈ Λ^{B_L}J^{s_Le(L)}. Consistency tests that could have refuted it: (1) type (β) forces N_2 ≥ cK; the examples have N_2 ≤ CΛK if S_L ≤ ½; (2) the square function bound Σt_l^{1/2}λ_R ≤ CN_2 with t_l ≈ 1/J forces N_2 ≥ cKJ^{S_L-1/2}; the examples meet it up to Λ; (3) Lemma 18 with t ≈ 1/J forces N_2 ≥ cK, again met up to Λ.

*Cosmetic.* (C1) In (1.2) and Corollary 1 say that ε_m does not enter 𝔢; for m = 3, 4 outside the condition of (ii) the two bounds in (iii) differ. (C2) In Lemma 18 the sets U_R^l, V_R^l and the coordinate j depend on l = l_1; this is harmless because 𝓡 was split into boundedly many parts.

## 3. Text B3 (md5 7a4c5fadaa9c080f79bb0adaa8eed595): Theorem 5

**Verdict: VALID** for (a), (b), (c) and the first statement of (d) (relative to [B] and, for p_min > 2, to [B2] = text B2); the second statement of (d) (n = 1, m = 2, p_min > 2) is VALID relative to [B, Lemmas 13-16], which are computer-assisted through [B, Lemma 14]. No fatal issue, nothing to be fixed.

| step | what I checked | result |
|---|---|---|
| 2.2 refined types | for every l at most one j is bad (o^{j+1} > θ^{(j)} makes l j'-far for all j' > j), so m indices and M = m+1 values of j give a good j; in type (β) every k ∈ I sees every l ∈ L; (α), (γ) of [B] use only "seeing" and the ℓ¹ distance ≥ θ^{(M)} | correct |
| (3.1)-(3.4) | Πσ_k^{1/p_k} = ΞΠc_i^{-1/p_i}; Ξ superadditive by Hölder; d_{g+h}(R_0) = Σd_h(R)Ξ(R)/Ξ(R_0) ≤ ½d_g(R_0) | correct |
| (3.5) | H_R is disjoint from the next generation; 1-Σθ_lt_l; log(e+h) ≤ C log(e+N) | correct |
| Lemma 20, Steps 1, 2 | fall by h^{-3}: Ξ-mass ≤ h^{-1}; (3.6) is the one-generation estimate inside the proof of [B, Lemma 3] rewritten by (3.2); 2^{tY} ≥ 4h^5 gives h^{-1} | correct |
| Step 3 | growth by 2h³ and no earlier fall by h³ force a selected cube in ((j-1)Y, jY]; excluded mass ≤ (∣I∣+1)/h; i is chosen at the end by pigeonhole | correct (also tested on random chains) |
| Step 4 | places l_1, i; F_k are maxima; Σb_R^{2/p_i} is a geometric sum because b_R doubles along 𝓣_i; left side = caH^S | correct |
| Lemma 21 | 𝓡_g(Q) lies in generation g of 𝓡 below the cubes of 𝓡_0(Q); for fixed g k-spread, so the square function costs G^{1/2}; tail g ≥ G | correct |
| Prop. 7 | if h > χ², a "bad" cube would give a ≥ cχ^{2B_L+∣I_0∣}, and Lemma 20 contradicts the choice of χ; needs S ≥ ½ | correct |
| 4.2 | all pairs (I, L): (α); (β) with ∣I∣ ≥ 2, S_L ≥ ½ / < ½; ∣I∣ = 1, p_i ≥ 2 / < 2; (γ); exact test of ϖ, e(L), 2B_L ≥ 𝔫 for all L | correct |
| 4.3 | N_2 ≤ CΛ^Cχ^{κ_k} in both cases from [B2, Prop. 6]; N_2 → ∞ | correct, all n ≥ 1 |
| 4.4 | k' ≤ ⌈(m+1)/2⌉ ≤ m-1 for m ≥ 3, so 2m-1 never is the minimum | correct |
| 4.5 | (β), L = {l}: κ(L) = 1+p_l ≥ κ_1; I = {i}, second kind: I_0 = {i}, ϖ = 4 ≥ κ_1 since p_min ≤ 3 | correct |

*Point that decides the validity (own derivation).* In Lemma 20 the test functions live only on the selected cubes 𝓣_i. With y_R = Ξ(R)/(HΞ(R_0)), Σy_R = 1, the left side of [B, Lemma 1] is ≥ cΣx_R(Ξ(R)/Ξ(R_0))^Sy_R^{1-S} = cΣx_R(Hy_R)^Sy_R^{1-S} ≥ caH^S. The right side is CN·(overlap of 𝓣)^{1/2}·(∫(Σb_R^{2/p_i}1_R)^{p_i/2}dσ_i)^{1/p_i} ≤ CNh^{1/2}. No packing of 𝓡 with respect to σ_i is used; this is where a naive proof would fail. Consistency test: for the examples of [B2, Prop. 6] with S_L ≥ ½ one has a ≈ 𝖪, h ≈ J, N_2 ≤ CΛ𝖪J^{S-1/2}, so Lemma 20 is attained up to logarithms.

*Are the lower bounds valid for all n, and is the minimum attained?* Yes for m ≥ 3 and for p_min ≤ 2. For m = 2, n ≥ 2, p_min > 2 the text itself leaves a gap (between 1+1/(1+p_min) and 4/3).

## 4. Text A4 (constructor_A4.md, md5 2f073ecb34863606d61ea7bc2b927392; n = m = 2)

`AUDIT.md` of the folder does not mention constructor_A4.md, so it had not been checked. I audited it completely.

**Verdict: VALID** for Theorem 5, Corollary 2, Theorem 6 (n = m = 2) and for the criterion Proposition 5 (all n ≥ 1, m ≥ 2 with a certificate). Lemma 4 is computer-assisted and was confirmed by my own exact program. Nothing to be fixed.

| step | what I checked | result |
|---|---|---|
| (2.1)-(2.3) | signs, ∂_t²g = ∂_sg, boundary terms in s, a = (mn+1)/2 > 1 | correct |
| Lemma 1 | (c) needs m ≥ 2 (Σ2^{-k(1-1/m)}); (d) geometric mean of m factors | correct |
| Lemma 2 | D²log u = -(2s)^{-1}Id+(4s²)^{-1}Cov; 𝐃 = mId-Γ-𝒞; trace; 1500 random Gaussian mixtures for each of (n,m) = (2,2), (3,2), (2,3), (1,2) (`a4_identity.py`) | correct |
| Lemma 3, (3.2), (3.3) | derived by hand; exact test on random polynomial jets, n = 2, 3 (`a4_identity.py`) | correct |
| (3.4) ⟹ (3.5) | I_s is affine in s, I_0 = (Φ_P-h)Q; this is why s = t-ε may be used | correct |
| (3.6), Prop. 4 | choice of a_i^±; all boundary terms ≤ C∣F∣^q since s(∣DF∣+Q) ≤ CP | correct |
| (4.1)-(4.3) | derived by hand; the multipliers 4+T-κ and 2-𝐃_{11} are exactly Lemma 2(c), (b) for n = m = 2 | correct |
| Lemma 4 | my program `a4_cert.py` builds the 6×6 form from (3.2) by differentiating Φ, Ψ, h; exact root count in [0,1]: 0 for L, η_1, μ, ν and all six minors; grid minima 5.63; 166.5; 2718.6; 11082 and 223; 53127, as in the table | correct |
| V = 0 | continuity in V with P, DF, Q, S fixed; Lemma 2 contains no V | correct |
| (5.1)-(5.5) | Green's formula with the weight t-ε; H = p log(∣F∣/p^m) ≥ -Cp; absorption needs m ≥ 2; boundary terms by p log^+a ≤ ∣F∣^{1/m} | correct |
| Step 3, ε → 0 | uniform bounds L^m×…×L^m → L¹ of the truncated kernels; f bounded | correct |
| (6.1), Steps 1-3 | no doubling is used; layers 𝒲_l disjoint, balls B(x_W, 3√nρ) reach Λ_l; gap lemma [A2, Lemma 2] re-derived (it is proved there for all n) | correct |
| Section 7 | κ_0 = 2/(2mp+p-2), both cases; the lower bounds are [A, (7.1), (7.11)], all n | correct |

*Points that decide the validity.* (1) κ, T, 𝐃, 𝐒 come from one probability measure in s, and only four scalar consequences are used. (2) In (4.2) κ is linear in one term and quadratic in others; the linear part must have the positive coefficient L after the multipliers are subtracted. Both were rebuilt independently.

## 5. Text A6 (md5 eaf192d38fb2209898dfd44195138c69; n = 3, m = 2) and the certificate

**Verdict: VALID** for Theorem 9 (a), (b), (c), and for the criterion Proposition 10 (all n ≥ 1, m ≥ 2 with a certificate). Lemma 4 is computer-assisted; the constructor's program reproduces (output VERIFIED), and my own program, with another method, confirms it. Nothing to be fixed.

| step | what I checked | result |
|---|---|---|
| (2.1), (2.2), Lemma 1 | derived by hand from [A5, (2.4), (2.5)] and [A4, Lemma 3]; ∂_tQ = -S; exact test on random polynomial jets with random Φ, Ψ, h, h_2, a, b, g, n = 2, 3 (`a6_identity.py`) | correct |
| Lemma 2 (c), (d) | (𝐩·ξ)² ≤ E[r]·E[2s(b·ξ)²], r = t²/(2s); Schur complement | correct |
| Lemma 2 (e), upper bound | ∣∇log u∣² = ∂_slog u-Δlog u, Δlog u ≥ -n/(2s); ∫∂_s(ku^m)ds = 0; E[r²] ≥ z² | correct: 𝐒 ≤ z(9-z) for (3,2) |
| (3.1), Lemma 3 | every term of (2.2) has the weight λ^{deg-1}, 𝐒 has weight 2; z ≤ N+1 is used for (e) and follows from (b) | correct |
| (3.2) ⟹ (3.3) | λ𝓘_λ = 𝓘_1(scaled data); I_s = P∣F∣^{q-1}𝓘_λ/t; s = 0 and V = 0 by continuity | correct |
| Prop. 10 | new boundary terms s²Q²h_2, s²𝒩, s²Y_3 are ≤ C∣F∣^q; then only [A4, (3.7)] is used | correct |
| M_1,…,M_15 ⪰ 0 on 𝒦 | Gram matrices with 𝓑 ⪰ 0, products with κ, z, K_2, K_3, K_5, σ_0 ≥ 0 | correct |
| Lemma 4, identity (4.1) | see below | correct |
| Lemma 4, positivity | see below | correct |
| Prop. 11 | ∣𝐃∣² = 𝐃_11²+2∣u∣²+½τ²+∣G∣² | correct |

**Independent verification of the certificate** (`n028_more_audit_code/a6_cert_indep.py`, 35 s). Shared with the constructor: only the data file. (1) 𝓘_1 is built symbolically in c, s̃ and the 11 data from the coordinate-free formulas (2.1), (2.2); the "explicit form" and the operators 𝓟_d, 𝓡_d are not used (546 terms, degree 3 in the data). (2) M_1,…,M_15 are built from the text. (3) The small corrections use my own 57 pivots (different from the file; largest correction 5.3·10^{-7}); then (4.1) holds exactly on all 8 pieces, coefficient by coefficient, 105 monomials. (4) Positivity by another method: the exact determinant of every Z_k (degree ≤ 120 in c) has no zero in [j/8,(j+1)/8] (rigorous isolation of all complex roots), and Sylvester's criterion holds in exact arithmetic at one point of each piece; since Z_k is continuous on the closed piece, it is positive definite there. Also y-cη_1-cℓ_0 > 0 on [0,1]. Result: verified on all pieces.

**Tests that do not use the Z_k.** (a) `a6_direct.py`: the quotient 𝓘_1/(κ+c(T²+|𝐃|²+|𝐩|²)) on 𝒦, 1.2 million random points and 40 local minimisations: smallest value 0.0136 > 0; 400 random rational admissible points in exact arithmetic: all positive. (b) `a6_real_data.py`: 1500 Gaussian mixtures in ℝ³, data from the heat formula: all lie in 𝒦; (3.3) at 60000 points (c, direction of V, s/t): smallest quotient 0.377.

## 6. Text A5 (md5 5a517ae309fca61ad262e8c5000c6013; all n, m)

**Verdict: VALID** for Theorem 7 (L log L inequality with the extra term over 𝔅) and Theorem 8 (flat σ). No computer is needed for the proof. Nothing to be fixed.

| step | what I checked | result |
|---|---|---|
| Lemma 1 | Φ_P = q∣F∣^{q-1}(cosθ+cos((1-q)θ)); A = q²∣F∣^{q-2} for ∣F∣^q and 0 for Re(P+iϱ)^q; B ≥ 0 from sin((1-q)θ) ≥ (1-q)sinθ; smoothness at V = 0 (even in ϱ) and at P = 0; grid test m = 2..40 | correct; both constants are attained |
| (2.2), (2.3) | [A4, Lemma 3] with Ψ = h = 0; substitution ∂_tP = -div V-Q; exact symbolic test, n = 2, 3 | correct |
| (2.4), (2.5), Lemma 2 | second derivatives of V cancel; coefficients depend on (x,t) only through F, third derivatives of Φ are needed (k ≤ 3) | correct |
| scaling | P is invariant under dilations, ∫∫_𝔅P^{1/m}dxdt/t scales like ∫f; homogeneity in f | correct |
| Prop. 4 | s = ½∂_t(s²) moves one derivative onto 𝒩; every error term has the extra factor t∣DF∣/∣F∣; outside 𝔅 it is ≤ max(ε_1, C_0/K); on 𝔅 it is ≤ CP^q/t since q < 2; absorption is legitimate since ε > 0 makes all integrals finite; ε_1, K depend only on n, m | correct |
| end of proof | [A4, Prop. 7] uses (3.7) only through its right side; B_ε+b replaces B_ε | correct |
| Lemma 5 | ∫𝒦 = 0 also for tD; far part with the doubling exponent n+1/(2m); near part; order L, δ_1, η_0; Q_{Lt} ⊂ I^* because x ∈ I^∘ and Lt ≤ ½ | correct |
| Theorem 8, Step 1 | σ_δ is flat with the same constant; 𝔅 has no points with t ≤ t_0; for t_0 < t < 2 [A4, Lemma 1(d)]; f_δ → σ1_{I^*} in L^r(w) by the maximal theorem; Fatou | correct |
| Steps 2, 3 | flat weights are doubling, so no boundary layers; then [A4, Section 7] | correct |

*Not vacuous.* For σ = Π_{j≤J}(1+η cos 4^jx), m = 2, I computed sup t|DF|/P ≈ 1.9η for small η, uniformly in J (`a5_checks.py`), while ⟨σ⟩⟨σ^{-1}⟩ grows with J.

*Scope.* Theorem 7 is an inequality with an additional term, not an L log L theorem; for (n,m) with n ≥ 2 other than (2,2), (3,2) it does not remove the word "porous" on the sheet for general weights. Theorem 8 gives only upper bounds; that γ, β are the best numbers is known for all weights, not for flat ones (the text says so).

## 7. List of issues

**Fatal: none. To be fixed: none.** All five texts are correct as they stand, relative to the files they quote. What follows is cosmetic or an improvement.

1. (B2, Corollary 1(ii), m = 4; improvement.) The stated condition is sufficient, not necessary. Exact form: the two bounds in (iii) agree for m = 4 unless q_1 > 3+2/q_5 **and** 1/(1/q_1+1/q_2) > 2+1/q_5. *Proof.* If S_2 ≥ ½, then ε_2 = 7-2S_2 ≤ 6. If S_2 < ½, then ε_2 = 2+2/S_2, which is ≤ 6+2/q_5 if and only if 1/S_2 ≤ 2+1/q_5; ε_1 = 3+q_1 ≤ 6+2/q_5 if and only if q_1 ≤ 3+2/q_5; and ε_3 = 8-2S_3 > 6+2/q_5, since S_3 ≥ 3/5 and S_3+1/q_5 < 1. ∎ (Exact test with 100000 random exponent vectors.) For m = 3 the condition in the text is already exact.
2. (B2, (1.2).) Say explicitly that ε_m does not occur in 𝔢, so that for m = 3, 4 outside the condition the bounds in (iii) differ.
3. (B3, Theorem 5(d).) The word "computer-assisted" belongs into the statement for n = 1, p_min > 2, as it is in the status line.
4. (A6, Lemma 4.) The data have 9 decimals and satisfy (4.1) only after a correction; say in the statement that the certificate is the corrected one. Any choice of 57 independent pivots works; with mine the corrections are ≤ 5.3·10^{-7}.
5. (A6, Section 5.3.) The remark that the claims on n = 4, 5, 7 in [A4, Section 9] are "not reliable" should be repeated as an erratum to A4, because A4 is frozen. It is not used in any proof.
6. (A4, A5, A6, credit.) For m = 1 a quantitative local form of the L log L theorem with all Riesz transforms is Lemma 2.4 of A. K. Lerner, arXiv:1910.07245: ‖f‖_{L log L,Q}|Q| ≤ C(Σ_j∫_{3Q}|R_j(fχ_Q)|dx+∫_Qf dx). Cite it next to Stein (1969).

**Order of the constants.** B2, B3: n, m, p_i → θ_1 = ¼, ς → γ → θ^{(j)}, κ_0 → η; then C, C_5, C_6, C_7, C_8; in the examples C_2 before J. A5: C_0 → C_1 → ε_1, K → L → δ_1 → η_0. A4, A6: the certificate (δ_0) → C; ε → 0 at the end, K → ∞ (truncation of σ) last. I found no circular choice.

**The points that decide the validity.** (1) B2: Lemma 18, a packing with respect to σ_{l_1} and suprema for the other spread functions; Proposition 6(ii), where the only loss for S_L ≥ ½ is the square function in 3.7(f). (2) B3: Lemma 20, the test on selected cubes along which c_i doubles. (3) A4, A6: positivity of one matrix family on [0,1]; both were re-proved with other programs. (4) A5: every error term has one more factor t|DF|/|F|.

## 8. "What remains open" on the sheet N028: which sentences change

Condition for using this wording: the blind reconstructions of B2, B3, A4, A5, A6 agree (this is only the hostile audit). Notation for the sheet: q_1 ≤ … ≤ q_{m+1} are the numbers p′, p_1, …, p_m in increasing order, S_k = 1/q_1+…+1/q_k, ε_k = m+1-k+(k-S_k)/min(S_k,½).

**8.1 List at the end, item "m-linear operators with different weights on the functions".** The first sentence ("the exponent in Theorem (d), that is, all components together if m=2 and n≥2, or if m≥3 and p_min>2") changes. Proposed:

    \item \emph{$m$-linear operators with different weights on the functions:} the exponent of $[\vec w]$ for all components
    together, in the following cases: (i) $m=2$ and $n\ge2$; (ii) $m=3$ and $p_{\min}>2+2/p_{\max}$; (iii) $m=4$,
    $p_{\min}>3+2/p_{\max}$ and $\frac1{q_1}+\frac1{q_2}<\bigl(2+\frac1{p_{\max}}\bigr)^{-1}$, where $q_1\le q_2$ are the two smallest of
    the numbers $p',p_1,\dots,p_4$. In (ii) and (iii) we have $p<2$, and the exponent lies between $1/(p\min_{k\le m}\varepsilon_k)$ and
    $1/(p(2m-2+2/p_{\max}))$. For $m\ge5$ it is known for all exponents with $p>1$. The best power of the norm $N_2$ is known
    for $p>1$ except if $m=2$, $n\ge2$ and $p_{\min}>2$; there it lies between $1+\frac1{1+p_{\min}}$ and $\frac43$.

The rest of the item ("For m=2 and p≥2 the exponent for n≥2 would be the same as for n=1 if …", the missing inequality, the logarithms, p≤1) stays. Add after "What is missing is an inequality for one function: …": "(It is not needed for the power of the norm.)"

**8.2 Item "m-linear operators with the same weight on all functions".** The first clause ("the exponent in Theorem (c) if n≥2 and mp<2+p′, for sparse families that are not porous") changes. Proposed:

    \item \emph{$m$-linear operators with the same weight on all functions:} the exponent in Theorem~\ref{t:diag}(c) if $mp<2+p'$ and
    either $n\in\{2,3\}$, $m\ge3$, or $n\ge4$, for sparse families that are not porous and weights for which $\sigma=w^{-1/(mp-1)}$
    is not flat (flat: $|\sigma(S)-\sigma(S')|\le\eta_0\,\sigma(S)$ for neighbouring cubes $S,S'$ of the same size, $\eta_0=\eta_0(n,m)$);

The rest of the item stays. No other item of the list changes.

**8.3 "Not decided" on the first page.** (1) stays; add: "The best power of the norm is known if min(p′,p_1,p_2) ≤ 2, in particular for p ≥ 2: ‖A‖ ≤ CN_2^{4/3} up to logarithms." (2) becomes: "The same for m = 3, 4 and some exponents with p_min > 2 (then p < 2), for instance p_1 = … = p_m = p′ = m+1." (3) becomes: "All components together, one weight, p < 2 and mp < 2+p′, if n ≥ 4, or if n = 2, 3 and m ≥ 3." (4) stays.

**8.4 Sentences outside the list that must be changed at the same time.**
* Table, last line, one weight: "if n = 1, or mp ≥ 2+p′, or m = 2 and n ≤ 3". Different weights: add "1/(p·min_{k≤m}ε_k) if m ≥ 5".
* Theorem (one weight), part (d): "for n = 1, and for m = 2, n ≤ 3" (for m = 2, mp < 2+p′ holds for all 1 < p < 2); add the flat weights for all n, m (upper bounds only).
* Theorem (different weights), (d): the lower bound is 1/(p·min_{k≤m}ε_k), the upper bound 1/(p·min(ε_1,…,ε_{m-1},2m-2+2/p_max)); add the statement on N_2: power 1+1/(m+1) if p_min ≤ 2; 1+1/min_{k≤m-1}(m-k+k·max(2,1/S_k)) if m ≥ 3; 1+1/(1+p_min) if m = 2, n = 1, p_min > 2.
* Theorem (L log L on the line): add "for m = 2 and n = 2, 3 with all components R_j^{(1)}, f = 0 outside I^*, and integrals over I^* on the right".
* Paragraph on the panel: "for all components together if p ≥ 2, or n = 1, or m = 2 and n ≤ 3", and "against all components if m ≥ 3 and p ≥ 2, or if m ≥ 5". The sentence "It is not removed for all components and different weights if m = 2 and n ≥ 2" stays true for the power of the characteristic; add "for p ≥ 2 the best power of the norm is known there".

## 9. The question of the sheet, novelty and credit, what was not checked

*Does this answer the question as it is asked in the source?* Lerner and Nazarov ask how much information is lost; the sheet makes this precise as the best power of [w⃗], or of the norm, against the Riesz components. For this precise form the five texts close: the exponent for different weights and all components for m ≥ 5 and for a part of m = 3, 4; the power of the norm for different weights except m = 2, n ≥ 2, p_min > 2; the exponent and the power for one weight, m = 2, n ≤ 3, all 1 < p < 2. Still open: the exponent for different weights, m = 2, n ≥ 2 (the most usual bilinear case, between 1/6 and 1/5 for p = 2, p_1 = p_2 = 4); m = 3, 4 as in 8.1; one weight, mp < 2+p′, for n = 2, 3, m ≥ 3 and n ≥ 4; the logarithms; p ≤ 1; matrix weights. (For n = 1, m = 3, 4 slightly less is open than in 8.1, by Remark 2.2 of B2.)

*Novelty and credit (short search, three queries, 30 December 2026).* I found no earlier comparison of the norms of m-linear sparse operators with those of given m-linear singular integrals beyond the works that are already on the sheet, and no m-linear L log L theorem. Lower bounds for non-degenerate m-linear operators in the literature concern the characteristic ([w⃗] against the square of the norm: Kakaroumpas and Nieraeth, arXiv:2412.15026, Theorem 6.13), not the sparse operators. To be added: Lerner, arXiv:1910.07245, Lemma 2.4 (issue 6). A search of this size does not prove novelty.

*Not checked.* (1) [B, Lemmas 5, 6, 10, 12-16] and the programs behind [B, Lemma 14]; they matter only for Theorem 5(d), n = 1, and for Remark 2.2 of B2; I read their statements and their use. (2) The proofs of [A, Propositions 1, 3(a), 4(a), (b)] and of the examples [A, (7.1), (7.11)]; I checked that they are quoted correctly and that they are stated for all n. (3) The theorem of Grafakos and Torres is used in its standard form. (4) The numerical and heuristic remarks (B2, Section 5; B3, Section 5; A6, Section 5, items 1 and 3) are not used in any proof. (5) The logarithms were not optimised. This audit was made by an automated reader, not by a human referee.
