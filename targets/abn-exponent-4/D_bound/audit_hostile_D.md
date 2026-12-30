Curated by Paata Ivanisvili

# N131, BOUND_FINAL_D.md (a bound for the short clusters that does not depend on the partner): hostile audit

Target: `n131_BOUND_audit_version/BOUND_FINAL_D.md`, md5 ccfd41e94a2de12bdfe7d1784dcee6d8. Started: Wednesday 30 December 2026, 12:35 PT. No blind report and no other audit of this text was opened. The file with the blind statements was not used.

STATUS: FINAL, 13:15 PT, 30 December 2026. **All statements are VALID.** No fatal point, nothing that must be repaired; six small additions (Section 8).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemmas 4, 5 (transfer from F_i to the pointwise exponents) | VALID |
| Lemmas 6, 7 (kernel, weight) | VALID |
| Lemma 8 (excess of a partner) | VALID, sharp (equality for intervals) |
| Section 4 (level scheme, (4.10)) | VALID |
| Section 5 (rearrangement, (5.1)) | VALID, constant exact |
| **Theorem 1** (a), (b), (c) | VALID |
| **Theorem 1** (d) | VALID (with the quoted Lemma 23, checked in audit E2) |
| **Corollary 2** | VALID |
| **Lemma 3** (removal) | VALID |

## 2. Tools: Lemmas 3 to 8

| Step | What I checked | Result |
|---|---|---|
| Lemma 4 | window norm subharmonic; N ≤ 0 on the real windows of radius h/2; harmonic measure of the half-circle ≤ C\|z−x\|/h; \|z−x\| ≤ h² gives N ≤ Cht | correct |
| Lemma 5, F from f | F^ = f^1_{tΣ_h}: ‖F−f‖ ≤ 1, so ∫_{ℝ∖S}\|F\|² ≤ 1; Lemma 4 for (S,Σ_h); then cFhe^{−Cht} ∈ 𝓕(t;S+[−h,h],Σ_h) | correct; the constant C in e^{Cht} must be bounded for h → 0: true by monotonicity in Σ_h (F1) |
| Lemma 5, ∫\|F_i\|² | k^ = 1 on the hull of tK_i+[−ht,ht], 0 on the other hulls (distance ≥ (g−2h)t): \|k\| ≤ Ct(C/\|x\|)^t; part of S ≤ e^{−t}(1+\|x\|)^{−1} for \|x\| ≥ L; part of ℝ∖S has norm ≤ 1 | correct |
| Lemma 5, window | f^ is entire of type 2πmax\|S\|, N ≤ Ct+C\|Im z\|, N ≤ log μ on an interval of length ht about ξ (needs ht ≥ 1), so N ≤ log μ+C(h) in \|z−ξ\| ≤ 1: the constant depends on h, not on t | correct |
| Lemma 6 | own integration of K_ϱ; f' < 0; limit K_ϱ/λ → 1/(π²x²) | correct |
| Lemma 7 | p.v. integral 0, I(1) = π arcsin 1 | correct |
| (3.1) | X_S = ∂_yu_S+i∂_xu_S; Re X_S = 0 on S, bounded at ∞, singularities \|x−e\|^{−1/2} are integrable: Poisson integral, Re X_S > 0 | correct |
| Lemma 8, ψ | Re X_S > 0, so X_S/c does not meet (−∞,−1]; across [1,∞) Re arccos is continuous, ≥ 0 and 0 on the slit: subharmonic. 0 ≤ ψ ≤ π/2, continuous boundary values except at finitely many points | correct |
| (3.2) | ψ(iy)−arccos(1/c) = O(y^{−2}); boundary integrand O(x^{−2}); dominated convergence | correct |
| average over c | v = c²: J' = (Δ/2π)·π = Δ/2; J(c_*) = s; ½π∫l = ½Δ(c_*²−1)^{1/2} = (s(s+Δ))^{1/2}; Fubini, since the integrand of (3.2) is ≥ 0 | correct |
| Lemma 3 | (F1_S)^ = −(F1_{ℝ∖S})^ off tΣ; ‖F_b‖² ≤ C_εt e^{2πt(b\|S\|+ε)}; F_a ∈ PW_{t(Σ∖Σ_b)}; first claim directly for f | correct; b and β are added, as claimed |

**Lemma 8 is sharp:** for S an interval both sides are equal for all s, Δ (own computation: x_0 = (Δ+2s)/(2(s(s+Δ))^{1/2}) for |S| = 2, left side 2(s(s+Δ))^{1/2}). In 30 digits (`check_lemma8.py`): quotient 1.0 for intervals, ≤ .99999407 for 40 random sets with 2 to 4 components.

## 3. Section 4: the level scheme (points 2 to 5 of the list)

| Step | What I checked | Result |
|---|---|---|
| 4.1 | A_k = A(τ) on (τ_{k−1},τ_k); every i ≥ 2 outside A_k has σ_i ≤ τ_{k−1}, because the partition contains all σ_i < τ_*; U_k exists (compact set inside an open one); Z_k ⊂ U_{k−1} by (4.3) and ε′_{k−1} < ε_k; W_{k−1} harmonic in D_{U_{k−1}} | correct |
| 4.2 | v_i^k = 0 on ℝ∖U_{k−1}, ≥ 0, continuous: subharmonic in ℂ; type π(σ_i−τ_{k−1}) by (4.1) | correct |
| 4.3 | α^k ≤ w^k+log(1+2P) off S_{2r}, since \|F\| ≤ 1 there; w^k ≤ w̄^k, α^k ≤ ᾱ^k by (F3); the difference is E_x(α^k−w^k)+πΔtu; constant depends on P only | (4.5) correct |
| (4.6) | V = E_zw^k+π(M−τ_{k−1})tu is harmonic in D_{S_{2r}}, V = v at the points of ℝ∖S_{2r}, v ≤ V: subharmonic in ℂ | correct, every radius |
| 4.4, cut | \|L_l(x_0)\| ≥ ½e^{M_0} for some 1 ≤ l ≤ m−1; ALL clusters are sorted by the side of ζ/t, the shorter ones lie below level W_{k−1}+ε′_{k−1}t on ℝ and in both half-planes; H_+−H_− = e(−ζx)F on I, I∩S = ∅ | H−Φ holomorphic in D: correct |
| q subharmonic | at x ∈ D∖U_{k−1}: \|(H−Φ)(x)\| ≤ Pe^{W_{k−1}+ε′_{k−1}t}+C_2t, so q(x) = 0 | correct |
| s_+, s_− | K_1 lies on one side only, so the excess 2π(1+ε)e occurs in one of the two numbers; d_i+d_j = distance of the hulls; the pair (1,j) gives X_k, a pair without 1 gives g_k; the maximum is taken separately on each side, then all combinations are covered | (4.7) correct |
| P[u_{S_{2r}}] in D | \|s−x_0\| ≥ r, \|s−z\| ≥ (1−ϱ/r)\|s−x_0\| | correct |
| (4.8) | (4.6) on S_{3r}∩Z_k, both (4.6) and (4.7) on Z_k∖S_{3r}; w̄^k = 0 off Z_k | correct |
| (4.9) | (y−(X−g))^+ is convex, 0 at 0, s_k at s′: below its chord; Lemma 8 with s = s′, s′+Δ = X_k+h_1 | correct |
| (4.10) | ∫(K∗w̄−w̄) = 0, integrand ≥ 0 off Z_k; Z_k and U_k do not depend on ϱ; all "large t" conditions are uniform in F ∈ 𝓕(t) | correct |
| 4.6 | (F3) on U_k; (4.2), (4.3) for k+1; the thresholds ε_k < ε′_k < ε_{k+1} are used in the right order | correct |

## 4. Section 5: rearrangement (point 6)

- (5.2): ∫_GK∗w̄ ≤ ∫_{−q}^qK∗w̄* (Riesz), ∫_Gẽ ≤ min{2qs,E_1}; if 2q > \|{w̄ > 0}\|, G fills up inside Z, where (4.8) also holds. Correct.
- Fatou: after scaling by e the statement is about ϱ/e ≤ ϱ/ϱ_1 → 0 and q′/e in the compact set [ϱ_1/e_max,1]; e_max is independent of ϱ (ε ≤ 3) and of F. A sequence argument gives the uniform lower bound 2/π²−o(1). Correct.
- B(ϑ): own differentiation dB/dϑ = −a(2sϑ−πγ′)cosϑ/sin²ϑ; one maximum at ϑ_0 = πγ′/(2s) ≤ π/2, since γ′ ≤ γ < s; B(ϑ_0) = E_1 log cot(πγ′/(4s)); the case a ≥ e is the value at π/2. Correct.
- w̄*(r′/2) ≥ max w̄−√r′t: Markov inequality with K_{r′} ≥ 2/(π²r′). Correct.
- **The constant is exact:** for h_1 = M and S an interval the largest function with (4.8) attains (5.1) (own solver `lcp.py`: quotient 1.0000; the set {w > 0} has e/a = 1/sin ϑ_0, found .6440 of (4.10), exact value .6440).

## 5. Section 6 and Corollary 2 (points 7, 8)

(a) Upper sums of a function that is piecewise continuous and decreasing between the σ_i; g(0) > 0. (b) At τ_* = M the second term is 0 and A(M) = ∅. For τ_* < M: W_L+ε_{L+1}t+max w̄. (c) \|F_1\| through ᾱ; at τ_* = M through (F3) with \|F_1\| ≤ (P+1)e^{W_L+ε′_Lt} off S. (d) |F_i| ≤ Ce^{ε_1t} off Z_1 for ALL i, (4.10) with τ_0 = 0; Lemma 23 of many_intervals.md (checked in audit E2) has a constant independent of Z. Order t → ∞, ϱ → 0, r → 0, ε → 0, partition; the left side of every estimate does not depend on ϱ, r, ε. All correct.
Corollary 2: V decreases in X because h_1 ≥ M; the derivative computation is correct (0 at φ = π/4, increasing in φ). M ≤ h_1 is used for Δ ≥ 0 and here only, and it is stable under Σ → Σ+[−h,h].

## 6. Own tests

| Test | Result |
|---|---|
| S = interval, t → ∞: A_η(Σ,S) = u_Σ(η) exactly; 6000 random Σ with 2 to 5 clusters (intervals or pairs), all τ_*, then a local search; two intervals on a grid of 50·80 pairs (h_2,g) | bound/true value ≥ 1.0001 for (a), (b), (c), (d) and Corollary 2; the value 1 is approached only for gaps → ∞ |
| short cluster, σ → 0: Corollary 2 gives ½σE/g; the sharp constant for the inequality of Lemma 24 (one_set.md) is ½σR(2g/h_1) | quotient between 1 and 4/π for all g: consistent |
| largest solution of the constraints (4.8) for 150 random S, h_1, M, X, g, τ and a search with 6 teeth (`lcp.py`) | (4.10): ≤ .928; (5.1): ≤ 1, equality for S an interval and h_1 = M |
| exact values at finite t (sinc kernel, 130 bits), two intervals with a gap, adversarial search over S (1072 candidates; those with a hull > 3.2 were skipped) | slope of log\|F_2\|/(πt) between t = 7 and 13 at most .675·B⁺ |
| three intervals, adversarial search over S (592 candidates; hull > 3 skipped) | slope at most .822 of the bound; this case followed to t = 38: slopes fall to .15, bound .2468 |
| 300 pairs with 3 or 4 clusters, t = 12, all parts of Theorem 1 | log\|F_i\|, log\|f^(tη)\|, log\|F(x)\| never exceed πt·bound (largest excess −.36). One slope was 1.048 times the bound (cluster of length .027): this is the factor t^{1/2}; at t = 32 to 48 the slope is .0138, bound .0231 |

## 7. The points that decide the validity (own derivation)

**7.1. Where the geometric mean comes from.** Off S every ghost of F_1 is matched by a ghost of a short cluster, on S F_1 may exceed w̄ by πΔt·u_S. So the smoothed F_1 exceeds w̄ off S by 2πe(x)t|Im z| with e = ½Δ(X_S−1), and the balance at a ghost point is −(X+τ)+e instead of −(X+τ). The total mass of this excess, cut off at the level s′ where the point is as good as a point of S, is at most ((s′(s′+Δ))^{1/2}−s′)|S| by Lemma 8. With s′ = X+M this turns (X+M) into ((X+M)(X+h_1))^{1/2}. For S an interval Lemma 8 is an equality, so this step loses nothing there.
**7.2. The cut.** It is enough that the parts left of the cut have a sum of size ¼e^{M_0} at x_0, for ONE of the m−1 cuts. Nobody controls which one; therefore the maximum over "K_1 on one side" (X_k, with excess) and "neither is K_1" (g_k, without excess) is needed, and (4.7) has it. Shorter clusters may lie anywhere, also in the gap that counts: on both sides of ℝ they are below the truncation level of q.
**7.3. Uniformity in S.** S enters only through |S|, through |F| ≤ 1 off S, and through u_{S_{2r}} (Lemma 8, (F1), (F3)). All conditions "t large" are uniform in F ∈ 𝓕(t;S,Σ); they may depend on S, and this is allowed by the definition of a universal bound. No step uses the number of components of S.

## 8. Issues

**Fatal:** none. **To be fixed:** none. **Small additions** (complete texts):
- **F1 (Lemma 5).** After "by Lemma 4": "The constant C_1 can be taken the same for all 0 < h ≤ h_0, because PW_{tΣ_h} ⊂ PW_{tΣ_{h_0}} and ℝ∖(S+[−h_0,h_0]) ⊂ ℝ∖(S+[−h,h])."
- **F2 (4.1).** "t_0 depends neither on F ∈ 𝓕(t) nor on the choice of the U_k; the U_k are chosen independently of ϱ. If i ≥ 2 and i ∉ A_k, then σ_i ≤ τ_{k−1}, because the partition contains all σ_i < τ_*."
- **F3 (4.4).** "s_+ and s_− are maxima over non-empty sets, since 1 ≤ l ≤ m−1."
- **F4 (Section 5).** "If e < ϱ_1, then w̄*(ϱ_1) = 0 and there is nothing to prove. e_max does not depend on ϱ, since 1+ε ≤ 4. w̄* is continuous, because w̄ is."
- **F5 (Section 6(d)).** Delete "τ_1 → 0": (4.10) for k = 1 contains only τ_0 = 0.
- **F6 (remark, optional).** "For σ_i → 0 the bound is larger than the one of Lemma 24 (one_set.md) by a factor ≤ 4/π; for h_1 = M it is (1.2) of constructor_A.md."

## 9. What the lemma gives; novelty; not checked

(1) **It is a tool, not the answer to N131.** It gives universal bounds and admissible pairs that do not depend on the partner. What is still needed is the closing argument for all pairs of finite unions (for instance hypothesis (D) of one_set.md) and uniform constants for all measurable pairs. *Information, not part of the verdict* (`exceptional.py`): the sets T of audit O1 for which (F) and (H′) failed with the old bounds are all covered by (F) with the new ones (margins .016 to .050). In a new search (89100 sets, 3 to 6 components, reach conditions of weighted_reflection.md as a black box) 9 local searches still ended with a negative margin, at worst −2·10^{−4}. The two of them that I looked at nearly fill an interval (d ≤ .013) and have very short far components; there Lemma 3, (N) or Theorem 12 may help, which I did not test.
(2) **Novelty.** The rearrangement argument is the one of (1.2) in constructor_A.md; new are Lemma 8, the harmonic extension w̄ with the excess of the longest cluster, and the combination with levels. No new literature search was made (see the search of 30 December 2026 in `n131_E2_audit_hostile.md`).
(3) **Not checked:** the quoted facts (N), Riesz' inequality, (F1) to (F4) beyond audit E2; Lemma 23 of many_intervals.md again (VALID in E2); the deductions from Theorem 1 in other files.
