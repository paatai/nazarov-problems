Curated by Paata Ivanisvili

# N131, line D: NOISE_FINAL_D.md (short pieces in any number) and DEFECT_FINAL_D.md (partners with small defect): hostile audit

Targets: `n131_D2_audit_version/NOISE_FINAL_D.md`, md5 a66c23e44a12d23bad400e87889bbc57; `DEFECT_FINAL_D.md`, md5 bce84d027f81f66b8b42684adab286c7. Started: Wednesday 30 December 2026, 14:06 PT. No blind report and no other audit of these texts was opened. BOUND_FINAL_D.md: VALID in `n131_BOUND_audit_hostile.md`.

STATUS: FINAL, 14:38 PT, 30 December 2026. No fatal point. NOISE: all statements VALID. DEFECT: Lemma 8δ and Lemma 9 VALID, Theorem 1δ VALID WITH FIXES (two missing steps, complete texts D1, D2 in Section 6).

## 1. Verdicts

| Statement | Verdict |
|---|---|
| **NOISE, Theorem 1** | VALID |
| NOISE, Lemmas A, B | VALID |
| NOISE, Propositions 3, 4, 5, Lemma 6 | VALID |
| NOISE, Lemma 7, **Theorem 2** | VALID (end points of B written out in N1) |
| **DEFECT, Lemma 8δ** (a), (b) | VALID (equality for intervals) |
| **DEFECT, Theorem 1δ** (a) to (d) | VALID WITH FIXES D1, D2 (missing steps, the statement does not change) |
| **DEFECT, Lemma 9** | VALID |

## 2. NOISE, Theorem 1: Lemmas A, B, Propositions 3, 4, 5, Lemma 6 (points 1 to 6)

| Step | What I checked | Result |
|---|---|---|
| Lemma A | at a.e. x: \|ν−Λf ds\|((x−r,x+r)) = o(r) (this includes the singular part) and the principal value of a finite measure exists (classical); ∫_{\|s\|>2ϱ}ϱ²s^{−2}d\|ν_2\| = o(ϱ) by partial integration; near part ∫(1+log(2ϱ/\|s\|))d\|ν_2\| = o(ϱ) (own: = ∫_0^{2ϱ}\|ν_2\|(−r,r)dr/r+o(ϱ)); disc and real line | correct |
| Lemma B | (i) density points of {f = g}: ϱ^{−1}∫\|h−ϱh′ζ\| → 0 with h = 0 on almost all of the interval forces h′ = 0; (ii) P[h] ≥ 0 gives −Λh\|Im ζ\| ≥ 0 | correct |
| Prop. 3, compactness | b_i^n ≤ C; for \|x\| ≥ L: ≤ C log t_n/t_n and ∫ ≤ C/t_n (log⁺a ≤ a²): nothing escapes; V_i^n ≥ 0 locally bounded, L¹_loc limit, traces converge in L¹(I) because s ↦ log\|·−s\| is continuous into L¹(I) | correct |
| (L0) | near-maximal points x_n → x: b_i^n(x_n) ≤ mean of V_i^n over B(x_n,ϱ) → mean of V_i over B(x,ϱ) ↓ V_i(x) | correct; it is the value V_i(x), not an essential supremum, and Prop. 4 bounds exactly this |
| (L1) | Λb_i = σ_i−μ_i is a finite signed measure: Λb_i = O(x^{−2}) far away | correct (needed for Lemma A) |
| (L2), blow-up | n → ∞ with ϱ fixed, then ϱ → 0 along a sequence with constant l; pieces with b_i(x) < α(x) stay below α(x)−c up to an L¹-error o(ϱ); 𝓡′, 𝓛′ ≠ ∅, since otherwise the mean is < α(x); common derivative β by Lemma B(i), mean of Re ζ over a half-disc is 0; so κ_++κ_− ≤ 0 and d_i+d_j = D_{ij} | correct. Pieces between the two clusters of the pair do no harm: they lie on one side of ζ and are not maximal, or they are maximal and only make κ_± smaller |
| Prop. 4 | E_k, N_k: N_k ⊂ O_{k−1} by (3.1) for k−1; u_O for open O (increasing limit, harmonic in D_O, lsc, ≤ ½\|O\|); 𝒢 is bounded above, limsup ≤ 0 at ∞ and at EVERY point of ℝ∖O_k (usc minus lsc) | correct |
| Prop. 5 | V_i ≤ E_zb_i+σ_iu_S for usc boundary data; w̄ = w a.e. off S; 𝒲̄ subharmonic off the end points of S, locally bounded, so everywhere; Z_2: Λw̄ ≤ min(Λb_i,Λb_j) ≤ −D; Z_1: Λᾱ+Λw̄ ≤ −2D and Λᾱ−Λw̄ = −Δ(X_S−1); singular part ≤ 0; total mass 0 | correct |
| Lemma 6 | Z_2: h(m) ≤ ρ_hD; Z_1: q = h(M)/ρ_h ≤ X, chord inequality with (X+M)−(X−q) = M+q; [B, Lemma 8] with s = X+M; the bound of the integrand is ≥ 0, so Z_1 may be replaced by ℝ∖S | correct; own algebra: (h(M)+ρ_hM)+ρ_h(M+q)(V−1) = V(h(M)+ρ_hM) |
| end of the proof | i may depend on n: finitely many i; ν is continuous under Σ → Σ+[−h,h], τ → τ+2h | correct |

**Why no logarithm of the number of sizes appears (own derivation).** The levels are used only to bound b_i by the level function (Prop. 4); this needs ∫min{m,σ_i} over the ghost set. The size of the ghost set is controlled by ONE balance for w = max b_i, in which a ghost of the pair (i,j) pays its own distance D_{ij} ≥ min{σ_i,σ_j,τ}/ρ. So ∫min{m,τ} ≤ ρ∫D, and the total income is M|S| plus the excess of K_1.

## 3. NOISE, Lemma 7 and Theorem 2 (point 7)

| Step | What I checked | Result |
|---|---|---|
| Lemma 7 | a_i ≤ ½∫_0^{σ_i}N(s)ds; ã(y) ≤ ½∫_0^{M_y}N; s < M_y implies d ≤ r_R(s) (the piece of length M_y counts); layer cake ∫N h′ = ∫h(m) | correct |
| weight | Theorem 4 of round 3 holds for every fixed monotone weight with the same constant for J and S; so the weight may be chosen after f. κ_n(t_ny) = e^{−2πt_nℓ(y)} with ℓ independent of n, so the o(1) in Section 6.1 is uniform | correct |
| ∫\|f_n^\|²κ_n ≤ C | on t_nK_i: ã ≥ a_i, factor e^{2πt_n(o(1)−ε′)}; off t_nΣ: κ_n ≤ 1; on t_nB: κ_n = 0 | correct |
| continuity | for Σ′ = Σ+[−h_0,h_0]: r′_R(s) = r_R(s−2h_0) for s ≥ 2h_0, so h′(σ_i+2h_0) → h(σ_i), ρ′_h → ρ_h | correct |
| end points of B | the text says "by continuity"; the step is written out in N1 (Section 6) | correct |

*Own tests.* S = interval (exact exponents u_Σ; `noise.py`, `noise2.py`): 2500 random Σ with 2 to 12 pieces, then a local search: bound/true value ≥ 1.0075 (Theorem 1) and ≥ 1 (Theorem 2; the allowed excess over u_B is at least 11.5 times the true one). Exact values at t = 12, S random or a comb, 186 pairs with 4 to 7 pieces: no excess (≤ −.82), largest quotients .39 (parts), .63 (K_1).

## 4. DEFECT, Lemma 8δ (points 1 to 4)

| Step | What I checked | Result |
|---|---|---|
| Step 1 | translate S so that the highest slit is [0,im] and still θ_S = z+O(1/z); (θ²+m²)^{1/2} maps ℂ_+∖[0,im] onto ℂ_+; on ℝ∖S \|φ\| = (θ²+m²)^{1/2} > m; both end points of S_j go to b_j ≠ ±m; Herglotz: φ = z−∫dν/(z−t), ν ≥ 0 carried by S′, so φ′ ≥ 1 off S′ | correct |
| (1) | θ′ = φφ′(φ²−m²)^{−1/2}, on ℝ∖S = f(φ)φ′ | correct |
| (2), length | φ(±R) = ±R+O(1/R): ∫_{ℝ∖S′}(φ′−1) = \|S′\|; S_1 has the image [−m,m] of length 2m ≥ \|S_1\| and contributes 2m−\|S_1\|, which is subtracted: 1−2m = δ | correct |
| Step 2 | Θ² = (1−m²/w²)^{−1} is real and > 1 only for real w: H, V harmonic; U subharmonic; all three are α+O(\|z\|^{−2}): (3) | correct |
| right side of (4) | own computation: (1−α)(\|S_1\|+\|S′\|)+∫(ρ(φ)−α)dx−[2m(1−α)+∫(ρ(φ)−α)φ′dx] = (1−α)δ−∫ρ(φ)(φ′−1)+αδ | (5) correct |
| Step 3 | p = 1/φ′ ≤ 1: for p ≤ f/c U = 0; for p > f/c U = (2/π)arccos(f/(pc)) ≤ ρ; so ρ−pU ≥ ρt; 1 = 2m+∫(1−p)dw; sum = 2w_c+∫_{\|w\|>w_c}t; ρ increasing in \|w\|: bathtub | (a) correct |
| (b) | dω_1/du = 1/R, dμ/du = u^{−2}(u/R−ω_1), G′ = −uR′/R³ < 0, G → 0 from ∫(H−α) = 0: G > 0 | correct: μ_δ increases with δ, limit 1/α(c) |

*Own tests* (`defect.py`, `defect_search.py`): the table is reproduced; equality for S an interval (within the error 10^{−3} of the solver); 1500 random S with 2 to 7 components: quotient ≤ .9926; hostile search with up to 17 components and d ≥ .03: .930, .978, .990 for c = 1.3, 2, 4. Never > 1.

## 5. DEFECT, Theorem 1δ and Lemma 9 (point 5)

| Step | What I checked | Result |
|---|---|---|
| {ẽ_k ≥ a} | = S_{3r}∪{X_{S_{2r}} ≥ 1+2(a+X_k−g_k)/((1+ε)Δ)}; Lemma 8δ for S_{2r}, μ is scale invariant | correct |
| (4.9δ) | layer cake; dominated convergence in a, since μ_δ ≤ μ_1 = 1/α(c) = O((c−1)^{−1/2}); uniform in G | correct |
| ζ_δ | E_δ is concave and bounded, E_δ(y) = (g+M)y for y ≤ 1; E_δ(y)−γy is concave, positive near 0, so it crosses 0 at ζ_δ with negative slope: limsup\|Z_k\| ≤ ζ_δ\|S\| is stable under o(1) | correct |
| (5.2), (5.3) with E_δ | \|G\| = 2q; linear in \|S\|; sup over 2e ≤ ζ_δ, the integral is continuous in e | correct after D1: the term o(1) in Ψ(q) must be absent for small q, because the weight is 1/q |
| transfer (Lemma 5 of [B]) | it needs the bound for S+[−h,h], whose defect may be larger than δ | correct after D2 |
| (a), (c), (d), removal | as in [B] | correct |
| Lemma 9 | A(S,T) ≤ κm(S)+β\|S\|, κ ≥ 0 | correct |

*Own tests* (`defect_lcp.py`, `defect_exact.py`): for S an interval the largest solution of the constraints (4.8) has max w = B_0 to five digits in 4 configurations: **B_0 is the exact maximum**. Random S with 2 to 5 components: max w/B_d ≤ .991, |Z|/ζ_d ≤ .966. Exact exponents for S = interval, 1231 random Σ: bound/true value ≥ 1.0001 for (a) to (d). Exact values at t = 12 for 239 pairs with d(S) ≤ .236: no excess (≤ −.62), quotients ≤ .80. (A first run gave .9973 for (b); this was my own coarse grid for e. In that case, h_1 = .303, M = .0036, g = 2.657, B_0 = ½M·1.001637, truth ½M·1.001456.) The numbers in Remark (2) are right: 1.380, 1.483, 1.510, 1.537 and 1.538.

## 6. Issues

**Fatal:** none.

**D1 (to be fixed; DEFECT, proof of Theorem 1δ, "In Section 5, (5.2) holds with Ψ(q) = … +o(1)").** With the weight q^{−1} an error o(1) near q = 0 is not integrable. *Replace by:*
> For 2q ≤ |S| we have ∫_G(ẽ−γ′)dx ≤ 2q(s_k−γ′) = |S|E_δ(2q/|S|;τ_*)−2qγ′ without error, because ẽ ≤ s_k = g(τ_*)+M and E_δ(y;τ_*) = (g(τ_*)+M)y for y ≤ 1 (μ_δ ≥ 1, V ≥ 1). For 2q > |S| (4.9δ) gives |S|E_δ(2q/|S|;τ_*)−2qγ′+o(1), uniformly in q, and there the weight q^{−1} is ≤ 2/|S|. So the error in B is o(1), uniformly for ϱ_1 ≤ e ≤ e_max.

**D2 (to be fixed; DEFECT, end of the proof of Theorem 1δ).** *Add:*
> Lemma 5 of [B] requires the bounds also for S+[−h,h], Σ+[−h,h]. By (F4) d(S+[−h,h]) → d(S) ≤ δ; so they hold with max{δ,d(S+[−h,h])} → δ in the place of δ. The numbers ζ_δ(τ), B_δ(τ) are continuous in δ and in the lengths and distances: E_δ(y;τ) is continuous, uniformly in y (dominated convergence, μ_δ ≤ μ_1), it is concave in y, and E_δ(y;τ)−(g+τ)y has a negative slope at y = ζ_δ(τ). On every interval on which A(τ) is constant ζ_δ is continuous and nonincreasing, so the sums converge to the integral in (a).

**Small additions.**
- **N1 (NOISE, Theorem 2, end points of B).** "Let ξ_n → β_2 (the other end is the same). With B_h = (β_1−h,β_2+h) Section 6.1 gives C_J ≤ exp(2πt_n(|S|u_{B_h}(ξ_n)+E^{B_h}_{ξ_n}ℓ_h(X_τ)+o(1))) for fixed h. Let n → ∞, then h → 0: u_{B_h}(β_2) → 0, and the exit from B_h, started at β_2, is on the right within any fixed distance y with probability (2/π)arctan(((|B|+h)y/(h(y+|B|+2h)))^{1/2}) → 1; so the limit is ℓ(β_2+). This is the limit of the bound for ξ → β_2, where ω_R(y) → 1 for y > 0 and ω_L → 0. So (1.1) holds uniformly on the closed hull of K_1 with these values at the end points."
- **N2 (NOISE, Theorem 2).** "In Section 6.1 of constructor_A.md B is a component. Here B is the hull of the cluster K_1; the estimate of C_J concerns only J, B and ℓ, so nothing changes (cf. (S2) in Lemma 13 of near_intervals.md)."
- **N3 (NOISE, Proposition 3, (L2)).** "The index l and the subsequence may depend on x; this is allowed, since (L2) is a statement about the limit functions only."
- **D3 (DEFECT, Section 3, iteration).** "With δ_{n+1} = 1−(1−2β_n)/κ_n all partners with δ_{n+1} ≤ d(S) ≤ δ_n are settled. If δ_n ↓ h_* and κ_n is bounded, a partner with d(S) = h_* satisfies A(S,T) ≤ |S|(½κ_n(1−h_*)+β_n) = |S|(½+½κ_n(δ_{n+1}−h_*)) → ½|S|; so only d(S) < h_* remains."

## 7. What the two texts give; novelty; not checked

(1) They are tools, not an answer to N131. NOISE replaces the sum over the pieces of the removal lemma by one bound ½V(τ+ρM), so sets with arbitrarily many short pieces are accessible; its constant ½V is not sharp for few pieces (the text says so). DEFECT makes the universal bounds smaller for partners close to an interval and gives a rule to discard partners with large defect. The closing argument for all pairs, and one constant for all measurable pairs, are still needed.
(2) Novelty: the limit system (L0) to (L2) with one balance for all sizes, and the unfolding of the longest slit in Lemma 8δ, are new compared with BOUND_FINAL_D.md and constructor_A.md. No new literature search was made (last one: 30 December 2026, see `n131_E2_audit_hostile.md`).
(3) Not checked: the numerical file of the constructor; the use of these bounds in other texts; the classical facts (existence of principal values, compactness of subharmonic functions, Theorem 4 of round 3, which I checked in audit E2).
