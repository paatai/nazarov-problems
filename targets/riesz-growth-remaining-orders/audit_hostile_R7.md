Curated by Paata Ivanisvili

# N055, s = 3, d >= 5: hostile audit of the text R7 (deduction from the lemma (S_gamma) on R^4)

**Verdict: VALID** (conditional on (S_γ) for one γ ∈ [1/2,7/9), as the text says; for γ = 3/4 this is Theorem S3 of constructor_S3.md). Every quoted statement holds for s = 3, d ≥ 5, and the limit measure satisfies (S1)–(S3). Four small corrections of wording, none of them changes a statement or the logic. Audited text: n055_R7_audit_version.md, md5 7115af3daface4964aa809d4cd26efe3.
Started: Wednesday, 30 December 2026, 4:38 AM PT. The lemma (S_gamma) itself (constructor_S3.md) is not part of this audit. Finished: 4:44 AM PT. No blind reconstruction and no other review of this text (CHECK_H_of_R7.md) was opened.

## 1. Verdict per claim

| Claim | Verdict |
|---|---|
| **Theorem R7** (s = 3, d ≥ 5, given (S_γ) for one γ ∈ [1/2,7/9)) | **VALID** |
| Section 2, items 2.1 to 2.7 (quoted statements for s = 3) | VALID; item 2.5 needs one half-sentence on parameters (correction 1) |
| Proposition 3.1 (a), (b) | VALID |
| Section 4, regimes D and F | VALID |
| Section 5, count; threshold γ < 7/9; g_{3/4} = 41/27 | VALID, also by linear programs |
| (S_{3/4}) is Theorem S3 of constructor_S3.md | yes: m = 1−γ, (i) = (S1), (ii) = (S2), (iii) follows from (S3) |

The theorem is conditional on (S_γ). Of constructor_S3.md I read the statement of Theorem S3 and the introduction (Section 1), not the proof.

## 2. Points attacked: step, what I checked, result

| Step | What I checked | Result |
|---|---|---|
| 2.2 | (1−1/6)·2 = 5/3 > g; M ≥ cR² at R = T^{5/6}/8 if t ≥ T^{5/6}; c_μ ≤ Cat^{2−β}, so t²/T ≥ cT^{β/2}; this β belongs to ε′ = 1/6 and is fixed before ε_*, ε_1 | correct; h_1 ≥ 1 |
| 3.1, choice of r_j | D^e(r_j) ≤ C(t_*/r_j)³D^e(t_*), so J_j → ∞: r_j is never near t_*; r_j = h_* is allowed | correct |
| 3.1, f_e | f_e(r) ≤ CT^{−ε_4}D^e(r_j) for all r ≤ t_*, and radii (ρ_1+2)r_j ≤ t_* for large j | correct |
| 3.1, mass, support | D_T(0,r_j) ≥ ½D^e(r_j); a ball B(0,2^{i_0}) keeps mass ≥ c; 0 ∈ E and flatness at the one scale r_j give 2T^{−ε} | correct |
| 3.1, dim L < 4 or < 3 | L is enlarged; no lower bound on dim is used | correct |
| §4, flat scales | one subspace L_1 and one b_1 for all r ∈ [h_1,T^{1−3ε_1}]: T^{ε_1−1}t_+² = T^{−4ε_1}h_1; CT^{3ε_1/2−1}r² ≤ T^{−ε_1}r for r ≤ T^{1−3ε_1} | correct |
| 4.1 | t_3⁵ = t⁴T, t_3 ≤ T^{13/15}, t_+ ≤ t_3 (ε_1 ≤ 1/30), h_1 ≤ t_3; D^e(t_3) ≤ CT^{ε_*}at_3²/T; end by (2.1) at r = 1 | correct |
| 4.2 | t² ≤ t_2²/λ, so h_1 ≤ h_2; h_2 ≤ T^{−ε_*/2}t_2; flatness over L_2 on [h_2,t_2] with v_r = 0; (b), then (a) | correct |
| 5, D | (18−6γ)τ ≥ 13−6γ+5x; coefficient (1+3γ)/(9−3γ) of x | correct |
| 5, F | 3τ_2 ≥ 2+x+(3/2)(1−γ)l; l ≤ 2(1−x)/(9−3γ); 2γ−1 ≥ 0 is used here | correct |
| a > 0; d ≥ 5 | ERRATA_R4, item 2; dim L_1 ≤ 4 ≤ d−1 | correct |

## 3. Quoted statements: is each one used in the form in which it was proved, for s = 3?

| Quoted | Written for | For s = 3, d ≥ 5 |
|---|---|---|
| [R3, 2.1] mean form | s > 3 | exponents 3−b ∈ (1,3/2) and 3; [Ref, Thm 4] needs only > 1; M_0 = 1, N = (d−2)/2 ≥ 3/2; (C) by s ≤ 5. Numerically (π−θ_l)/min(1,η) ≥ 1.26 for b = 1.6 to 1.98, d = 5 to 200 |
| [R3, 2.2] | s > 3 | σ = 3−b/2 ∈ (2,9/4), no integer; W Hölder because b > 1 |
| [R3, 2.3, 2.4] | s > 3 | only 0 < 2−b < b and s > 1; (2.3) is [G2, 11.1], valid for all s |
| [R3, 3.1, 3.2] | s > 3 | (3.3) needs s > 2; inner cut-off O(δ²log(1/δ)); [R2, 2.2] with (C) |
| [R3, 4.1] | g < s−1, ε_0 ≤ 1/5 | g < 5/3, ε_0 = 1/6 |
| [R4, Thm B] | all s, d | floor(3)+1 = 4; used with ε_2 = ε_1 |
| [R3, 6.2, 6.3, 6.4(a)] | s = k ≥ 5 | they use only s = k, d ≥ k+2, thinness, t < T^{1−ε_0}; ε_1 ≤ ε_*/300 is their ε_*/(100s) |
| [R4b, Thm C]; [R3, 6.4(d)] | s ≥ 2; k ≥ 5 | second one: literally the form of 2.5, needs (s−1)ε_* ≥ 3sε_1. First one: see correction 1 |
| [G2, 11.1, 11.2, 11.3(a)] | s = k = 2 | s > 1 and (Q6) only |
| (Q6) = [S2_v2, Steps 4, 5] | 1 < s ≤ 3, d > s | s = 3 is included: (8) there needs σ ≤ 3; bounds uniform for σ ∈ [5/2,3] |
| [G2, 14.1] | every k ≥ 2 | k = 3 directly, with (L2′) from 2.6 |
| [R3, 5.1], [H2, 6.1, 6.2] | k ≥ 4 | in ℝ⁴: exponents 3+κ ∈ (1,3) and 3, σ ∈ (2,3), N = 1; Schur test, (c), (d) depend on b only. Correct, but not needed |
| [G2, 15.1], [R3, 6.5] | plane of dim k | the equation is derived for any dim; it needs an exponent < 1 in (3.1) and del > 0 |

## 4. The hypotheses (S1)-(S3) for the limit measure

Notation of Proposition 3.1 (a): ν_j(F) = μ(r_jF)/(r_j³D^e(r_j)), D^e(ρr_j) ≤ 2ρ^{−γ}D^e(r_j) for 1 ≤ ρ ≤ J_j → ∞. All constants below are independent of j and ρ.

**(S2).** The small gain (2.1) holds for every centre p ∈ ℝ^d, |p| ≤ T/2^{13}, in E or not. At r_jp with the radius ρr_j ≤ t_* ≤ T^{1−ε}: ν_j(B(p,r)) = r³θ(r_jp,r_jr)/D^e(r_j) ≤ Cρ^{−γ}(ρ/r)^{1−β}r³. Open balls and weak convergence: the same for ν. So (S2) holds with A = 1−β, β = β(d,ε) > 0. As β depends on ε, (S_γ) is needed for every A < 1; Theorem S3 has this form.

**(S3).** Scaling: U_r[χ_ρν_j](x) = U_{r_jr}[χ_{ρr_j}μ](r_jx)/D^e(r_j), so the left side of (S3) for ν_j is 𝔽(ρr_j)/(r_j³D^e(r_j)³) ≤ C(D^e(ρr_j)/D^e(r_j))³ρ³ ≤ 8Cρ^{3−3γ} by the cubic estimate 2.6. For r in [κ,1/κ] the functions U_r[χ_ρν_j] converge uniformly on bounded sets (φ is smooth and vanishes near 0), so the bound passes to ν on [κ,1/κ]; then κ → 0. Hypothesis (iii) of Theorem S3 is the part r < 1.

**(S1).** Let X ∈ Lip_0(ℝ⁴;ℝ⁴), X̂(x′,x″) = X(x′)χ(x″), supp X ⊂ B(0,ρ_1). In the local equation of [G, 5.2] separate the charges with nr_j ≤ |y| < T/8. Their field varies on supp X̂ by ≤ Cρ_1n^{−1}D_T(0,nr_j) ≤ Cρ_1n^{−1−γ}D^e(r_j), and |q+F−q′| ≤ f_e(t_*) ≤ CT^{−ε_4}D^e(r_j) on E. So the pairs in B(0,n)² give −∫(q_j^n+O(n^{−1−γ}+T^{−ε_4}))·X̂dν_j with constant vectors q_j^n.
- *Absolute convergence, uniform in j:* ∫_{|x−y|<τ}|x−y|^{−2}dν_j(y) ≤ C∫_0^{2τ}r^{−(1−β)}dr ≤ Cτ^β (here an exponent < 1 is needed), and Σ_i2^{−3i}ν_j(B(0,2^i)) ≤ CΣ2^{−iγ}.
- So the q_j^n are bounded, and j → ∞, then n → ∞ gives ½∬K·(X−X)dνdν = −q·∫X dν with one q ∈ ℝ⁴.
- *q = 0:* X = f_Re. Pairs with |x−y| < R: R^{−1}∫_0^{2R}CR^{−γ}(R/r)^{1−β}dr ≤ CR^{−γ}; the others: Σ_i(2^iR)^{−γ}. So |q|ν(B(0,R)) ≤ CR^{−γ}ν(B(0,2R)), and there are arbitrarily large R with 0 < ν(B(0,2R)) ≤ 2⁴ν(B(0,R)).

The dimension of the plane is not used. ν ≠ 0 by the fixed ball of mass ≥ c. *So the three hypotheses are verified, with constants uniform in ρ, and Theorem S3 is used exactly as stated.* In addition h_{−b}(χ_ρν) ≤ Cρ^{3+b−3γ} is available, as the text says.

## 5. Corrections (exact place, complete text)

1. **Section 2, item 5 (parameters of [R4b]).** In [R4b, Theorem C] the exponents satisfy ε_1 ≪ ε_2; item 5 uses one ε_1 for both. *Add:* "In [R4b] take ε_1/100 for ε_1 and ε_1 for ε_2. L_1, λ, t_2 and the regimes do not depend on these exponents. The conclusion is a distance ≤ T^{3ε_1}t_2²/(λT) for |x| ≤ T^{ε_1}t_2, which is better than needed. ([R3, 6.4(d)] gives item 5 literally.)"
2. **Section 2, item 7 (simplification, optional).** Make the second way the main one: 2.6 gives (L2′), and [G2, 14.1] is stated for every k ≥ 2. Then [R3, 5.1] is not needed for k = 3.
3. **Section 2, item 1 (completeness, cosmetic).** Add to the list: "b > 1 (Hölder continuity of W in [R3, 2.2]) and 0 < 2−b < b (in (2.7))".
4. **Section 3, proof (cosmetic).** After "(S1) … is proved in [G2, 15.1]" add: "(q = 0 because del > 0)".

None of these changes a statement or the logic.

## 6. The points that decide the validity, own derivations

**6.1 Why the limit measure is good enough.** For s = 3 two estimates hold in every ℝ^d, d ≥ 5, with constants that do not depend on T as long as all scales are ≤ T^{1−ε}. (a) θ(p,r) ≤ CD(R)(R/r)^{1−β} at every centre. It comes from the one-centre form with the field |x|^{−2}x and the mean form with the exponents 3−b and 3; both are positive because s ≤ 5. (b) 𝔽(R) ≤ CD(R)³R³. It comes from the critical form with the exponents (3,3). This is the only place where s ≤ 3 is essential: π−Θ_l is bounded below by the sum of A((l+3)/2)−A((l+σ)/2) ≥ 0 and A((l+d+1)/2)−A((l+d−σ)/2) > 0, and the first bracket is ≥ 0 exactly for σ ≤ 3. At σ = 3, l = 0 the margin is arg((d−3)/2+iη)+arg((d−1)/2+iη) ≈ η(2/(d−3)+2/(d−1)), as the text says. Estimate (a) gives (S2) with an exponent < 1, and (b) gives (S3). Neither (a) nor (b) loses a power of T; this is what the compactness argument needs.

**6.2 The chain of scales.** Let D(r) be the density at 0 with its tail and the external field.
- *Regime D:* D(t_3) ≤ T^σα, α = at_3²/T. On [h_1,t_3] the cluster is flat over a 4-plane: rate γ. On [1,h_1]: rate 1. So αt_3^γh_1^{1−γ} ≥ T^{−σ} with h_1 = t²/T.
- *Regime F:* D(t_2) ≤ Cϖt_2; on [h_2,t_2] rate 0+ (3-plane, Liouville theorem on ℝ³), on [h_1,h_2] rate γ, on [1,h_1] rate 1. So ϖt_2h_2^γh_1^{1−γ} ≥ T^{−σ}.

*Independent check of the threshold.* In regime D the minimum of M is at a = 1/T. Then M = T^{4τ−1}, so M > T^{3/2} means τ > 5/8. The inequality gives τ ≥ (13−6γ)/(18−6γ), and this is > 5/8 iff 104−48γ > 90−30γ iff γ < 7/9. In regime F the minimum is at l = 1−τ_2, that is λT = t_2. There h_2 = t_2 = t_3, and the inequality is the one of regime D. So the two counts must agree, and they do.

**6.3 The thickness.** The flatness over L_1 begins at h_1 = t²/T, t = (M/a)^{1/4}, in both regimes, because it is a statement of the first level. In regime D this is much smaller than t_3²/T, and only therefore a rate γ < 7/9 on [h_1,t_3] is enough. The text verifies the flatness for every scale of the interval, with the same L_1 and b_1.

**6.4 No circle and no hidden use of the lemma.** (S_γ) enters only in 3.1(a). The bound t < T^{5/6}, a > 0, h_1 ≥ 1, the thinness on both levels and D(t_3), D(t_2) are obtained before, without it.

## 7. Order of the constants

g < g_γ → ε_0 = 1/6 and β_0 = β(d,1/6) (for h_1 ≥ 1) → b ∈ (3/2,2) (fixed, depends on d) → ε_* → ε_1 ≤ ε_*/300 → ε = ε_1 in 3.1 and β = β(d,ε_1) → ε_4, a′ → σ < (g_γ−g)/2 → T. C_f depends on d only. The constants C_1 and A of (S_γ) depend on ε_1, not on T. Consistent.

## 8. Answer to the question of the source; what is open

Given (S_{3/4}), Question 10.4 of Jaye–Nazarov has the answer yes for s = 3 and all d ≥ 5, for all large R, with every ε < 1/54. The proof is conditional on this one statement about measures on ℝ⁴; its proof (constructor_S3.md) is the next text to be audited. Any γ < 7/9 would do. If the lemma were known only for some γ ≥ 7/9, this deduction would give an exponent ≤ 3/2 and no answer. Remark 2 of the text (all 1 < s < d−1) also rests on [H4] and [H5]; I did not check this remark. No new literature search was made.

*Scope.* Derived again: all of R7. Read for s = 3: [R3, 2 to 4, 5, 6.2 to 6.4], [G2, 10, 11, 13.2, 14 (statement and changes), 15.1], [S2_v2, Steps 4, 5], [H2, 3.0 to 3.4, 6]. Not checked: the proof of Theorem S3; [Ref, 5.3, 5.4] were read earlier today and used as quoted. The positivity checks in checks.py are numerical; the proofs are in the quoted texts.

## Log
- 4:38 AM PT skeleton saved; md5 of the text 7115af3daface4964aa809d4cd26efe3
- 4:38 AM PT R7 read completely once; CHECK_H_of_R7.md (another review of the same text) not opened
- 4:39 AM PT [R3, 2.1, 2.2, 2.3, 2.4, 3.1, 3.2, 4.1] read again for s = 3, d >= 5: s-b > 1, sigma = 3-b/2 in (2,9/4), M_0 = 1, N = (d-2)/2 >= 3/2, (C) by s <= 5, s > 2 in (3.3): correct. Statement (S_{3/4}) = Theorem S3 of constructor_S3.md (m = 1-gamma). Counts in Section 5 recomputed by hand: correct
- 4:41 AM PT (Q6) = [S2_v2, Steps 4, 5] (md5 61fa8500...) read: stated and proved for 1 < s <= 3, all d > s; (8) uses sigma <= 3 and includes sigma = 3; (9) uniform on [5/2,3]. [G2, 11.1, 11.2, 11.3(a)] need only s > 1 and (Q6): correct for s = 3. Margin formula for l = 0 in R7, 2.6: correct
- 4:42 AM PT checks.py: for s = 3 the mean form (b = 1.6..1.98), the one-centre form and the critical form (3,3) are positive with margin for d = 5..200; linear programs give (17-9gam)/(9-3gam) in both regimes for gam = 0.5..0.9, threshold 7/9. [H2, 6.1, 6.2] read: nothing depends on k = 4. Sections 1 to 3 written
- 4:43 AM PT Sections 4 and 5 written: (S1)-(S3) derived for the limit measure, constants uniform in rho; four small corrections
- 4:43 AM PT Sections 6 to 8 and the verdict written
- 4:44 AM PT report proofread; regimes D and F coincide at lam T = t_2 (h_2 = t_2 = t_3), consistent with the equal exponents. Report finished
