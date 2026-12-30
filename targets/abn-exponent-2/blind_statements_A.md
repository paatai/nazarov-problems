Curated by Paata Ivanisvili

# N131 (abn-exponent-2): statements for a blind check

**Setting.** f^(ξ) = ∫_ℝ f(x) e^{−2πixξ} dx. For measurable S, Σ ⊂ ℝ of finite measure, P_S is the multiplication by 1_S and P_Σ the Fourier multiplier with symbol 1_Σ, both on L²(ℝ). C(S,Σ) is the best constant in

  ‖f‖² ≤ C ( ∫_{ℝ∖S} |f|² dx + ∫_{ℝ∖Σ} |f^|² dξ ), f ∈ L²(ℝ).

One has C(S,Σ) = 1/(1 − ‖P_ΣP_S‖). For intervals I, J the number ‖P_IP_J‖ depends only on |I||J|.

**Claim 1.** Let c > 0, x_1 ≤ x_2, S = S_1 ∪ S_2 with measurable S_1 ⊂ [x_1 − c, x_1], S_2 ⊂ [x_2, x_2 + c], and let Σ ⊂ ℝ be any measurable set with 0 < |Σ| < ∞. Then ‖P_ΣP_S‖ ≤ ‖P_IP_J‖, where I, J are intervals with |I| = |Σ|, |J| = 2c.

**Claim 2.** If S is a union of two disjoint intervals of equal length, at any distance, and Σ is any measurable set of finite measure, then C(S,Σ) ≤ C(J,I), where J, I are intervals with |J| = |S|, |I| = |Σ|. The same holds if Σ is a union of two disjoint intervals of equal length and S is any measurable set of finite measure. Consequently, for these pairs, for every η > 0 there is C_η with C(S,Σ) ≤ C_η e^{(π+η)|S||Σ|}.

**Claim 3.** Let J_1, J_2 be intervals of lengths l_1 ≥ l_2 > 0 at distance d > 0, l = l_1 + l_2, S ⊂ J_1 ∪ J_2 measurable, Σ ⊂ ℝ measurable, 0 < |Σ| < ∞, T = l|Σ|. If d ≥ l/4, then C(S,Σ) ≤ C(1+T)^C e^{πT}, where C depends only on d/l.

**Claim 4.** The conclusion of Claim 3 also holds for d < l/4 if, with h = d/l, s_2 = l_2/l and V(h) = (1+2h)·artanh(sin(π/(2(1+2h)))), one has V(h) ≤ ½π(1+4s_2) and V(h) ≤ π(1 + (½−s_2)/(1+h)). (Example: l_2 = l/3 and d ≥ 0.02·l.)

In Claims 3 and 4 the roles of S and Σ can be exchanged.

**Claim 5.** Let γ(q) = 2 artanh(sin(πq/2)), 0 < q < 1. Let S ⊂ J_1 ∪ … ∪ J_M, where the J_k are intervals of length ≤ s with mutual distances ≥ h > 0, and let Σ be measurable, 0 < |Σ| < ∞. For every η ∈ (0,1] one has C(S,Σ) ≤ C exp([(s+h)γ(s/(s+h)) + ηs]|Σ|), where C depends only on M, h/s and η (not on the positions of the J_k, not on Σ). Consequently, if S = J_1 ∪ … ∪ J_M and (s+h)γ(s/(s+h)) ≤ π|S|, then C(S,Σ) ≤ C_η e^{(π+η)|S||Σ|} for all such Σ. (Example: three intervals of equal length s with gaps ≥ 0.013·s.) The roles of S and Σ can be exchanged.

**Question to answer as well.** Are Claims 1–5 correct as stated? Are they known? (For S an interval and Σ arbitrary the comparison ‖P_ΣP_S‖ ≤ ‖P_IP_J‖ is known.)

These claims do not determine the best exponent for general pairs S, Σ.
