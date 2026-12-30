Curated by Paata Ivanisvili

# N223 (Lebesgue constants of dilates of nonconvex sets): blind reconstruction of Claims 1–7

Level 1. Input: `targets/lebesgue-constants-nonconvex-3/blind_statements_A.md` (md5 e4355a57ab8ad4fe9ec38139cfaa72a7), `blind_statements_A2.md` (md5 4c8d85ad831bd6c242823662beeeb6e3). Started: see `n223_3_blind_started.txt`. The proofs are complete and self-contained; no statement had to be modified.

## Status table

| Claim | Verdict |
|---|---|
| 1 | PROVED (level 1), Section 5 |
| 2, 3 | PROVED (level 1), Section 6 |
| 4 (main) | PROVED (level 1), Section 3 |
| 5 (main), 6 | PROVED (level 1), Section 7 |
| 7 | PROVED (level 1), Section 4 |
| Extra: Theorem 4⁺, Claims 5⁺, 6⁺ (quantitative, stronger) | PROVED, Section 8 |

## Plan

For fixed t₁ read D_A as a polynomial in t₂ with coefficients P_y(t₁) = Σ_{x∈A_y}e(xt₁) and use the test functions of McGehee–Pigno–Smith in t₂, with the row functions
 G_y(t₁) = conj(sgn P_y)·ψ(|P_y|), ψ(u) = min(1,u/λ), the SAME λ for all rows.
1. ψ is non-decreasing, so |P_y|ψ(|P_{y'}|) ≤ φ(|P_y|)+φ(|P_{y'}|), φ(u) = uψ(u): the errors between different rows are controlled by the main terms Φ(y) = ∫φ(|P_y|)dt₁, for arbitrary rows.
2. Φ(y) ≥ c·log(|A_y|/λ)−C for every row (1-D construction with an L² bound), and ‖G_y‖₂² ≤ Φ(y)/λ is small.
3. Claim 4: the few points outside the heavy rows are paired with ‖F‖₂ (only blocks of ≥ Y^{1−ε'} rows, λ = X^{1−ε'}). Claim 1: arbitrarily many sparse rows are paired with the Wiener norm Σ_y sup|c_y|; to keep it ≤ s^{ε/8} the function |f| in the
 exponent is replaced by J|f|²/2+1/(2J), which allows only J ≈ (ε log s)^{1/2} blocks. This is the exponent 1/2 in Claim 1.
4. Claims 2, 3, 5, 6: unimodular change of variables. Claim 7: restriction to one residue class mod Q does not increase the norm and reduces to Claim 4.

## 1. The test functions

P_B(t) := Σ_{x∈B}e(xt); P_y := P_{A_y}, so D_A(t₁,t₂) = Σ_yP_y(t₁)e(yt₂). û(k) := ∫₀¹u(t₂)e(−kt₂)dt₂; norms ‖·‖₂ of functions of t₂ are in L²(dt₂). sgn 0 := 0.
*Data.* Finite non-empty sets B₁,…,B_J ⊂ ℤ with min B_i > max B_{i+1} (blocks, counted from above), 𝓑 := ∪B_i; weights w_y > 0 with Σ_{y∈B_i}w_y ≤ ½; measurable G_y(t₁), |G_y| ≤ 1 (y ∈ 𝓑); f_i := Σ_{y∈B_i}w_yG_y(t₁)e(−yt₂), so |f_i| ≤ ½; real functions u_i ≥ |f_i|, bounded and Lipschitz in t₂;
 h_i := û_i(0)+2Σ_{z≥1}û_i(−z)e(−zt₂) (so Re h_i = u_i), F := Σ_{i=1}^J f_i·Π_{q>i}e^{−h_q}.

**Lemma 1.** (a) |F| ≤ 2. (b) Π_{q>i}e^{−h_q} = Σ_{z≥0}π_i(z;t₁)e(−zt₂) with π_i(0) = κ_i := exp(−Σ_{q>i}û_q(0)) ∈ (0,1] and (Σ_{z≥1}|π_i(z)|²)^{1/2} ≤ η_i := √2Σ_{q>i}‖u_q−û_q(0)‖₂.
(c) c_y(t₁) := ∫₀¹F(t₁,t₂)e(yt₂)dt₂ = Σ_iΣ_{y'∈B_i, y'≤y}w_{y'}G_{y'}(t₁)π_i(y−y';t₁). In particular c_y = 0 for y < min B_J.
*Proof.* (a) F^{(1)} := f₁, F^{(i)} := F^{(i−1)}e^{−h_i}+f_i; F = F^{(J)}. |F^{(i)}| ≤ |F^{(i−1)}|e^{−|f_i|}+|f_i|, and 2e^{−x}+x ≤ 2 for 0 ≤ x ≤ ½ (2(1−e^{−x}) is concave, 0 at 0 and > ½ at ½). Induction.
(b) For fixed t₁, h_i is the boundary value of a function analytic in ζ = e(−t₂), |ζ| < 1, continuous on |ζ| ≤ 1 (u_i is Lipschitz), with real part ≥ 0. So Πe^{−h_q} is analytic, bounded by 1, and its value at ζ = 0 is κ_i. Write a product of factors α_q = e^{−h_q}, β_q = e^{−û_q(0)}, |α_q|,|β_q| ≤ 1, as a telescoping sum:
‖Πα_q−Πβ_q‖₂ ≤ Σ‖α_q−β_q‖₂ ≤ Σ‖h_q−û_q(0)‖₂ (|e^{−v}−e^{−v'}| ≤ |v−v'| for Re v, Re v' ≥ 0), and ‖h_q−û_q(0)‖₂ = √2‖u_q−û_q(0)‖₂. (c) Multiply the expansions. ∎

**Lemma 2 (interaction of the rows).** Fix t₁. Let E ⊂ ℤ be finite, 𝓑 ⊂ E, and let all y ∈ E∖𝓑 be < min B_J. Let a_y ∈ ℂ (y ∈ E), ψ: [0,∞) → [0,1] non-decreasing, φ(u) := uψ(u), and G_y = conj(sgn a_y)ψ(|a_y|) for y ∈ 𝓑. Let W_i := (Σ_{y∈B_i}w_y²)^{1/2}, E_i := #{y ∈ E: y ≥ min B_i}. If
 (I) E_i^{1/2}η_i ≤ ¼κ_i for all i, (II) Σ_{i≥j}W_iη_i ≤ ¼κ_jw_y for all j and y ∈ B_j,
then Re Σ_{y∈E}a_yc_y ≥ ½Σ_iκ_iΣ_{y∈B_i}w_yφ(|a_y|).
*Proof.* The terms y' = y in (c) give Σ_iκ_iΣ_{B_i}w_yφ(|a_y|). The other terms are in absolute value ≤ Σ_iΣ_{y'∈B_i}w_{y'}Σ_{y∈E,y>y'}|π_i(y−y')||a_y|ψ(|a_{y'}|). Now
 |a_y|ψ(|a_{y'}|) ≤ φ(|a_y|)+φ(|a_{y'}|) (1.1)
(if |a_{y'}| ≤ |a_y|, use ψ(|a_{y'}|) ≤ ψ(|a_y|); otherwise |a_y| ≤ |a_{y'}|). The part with φ(|a_{y'}|): Σ_{y∈E,y>y'}|π_i(y−y')| ≤ E_i^{1/2}η_i ≤ ¼κ_i for y' ∈ B_i. The part with φ(|a_y|), y ∈ B_j (for y ∈ E∖𝓑 there is no y' < y): only i ≥ j occur, and
Σ_{y'∈B_i}w_{y'}|π_i(y−y')| ≤ W_iη_i; by (II) the sum over i is ≤ ¼κ_jw_y. Together at most half of the main sum. ∎

## 2. One row

*Standard parameters* (used in Lemma 3 and Claim 4). ϱ := 1024; k₁ ≥ 1, k_i := k₁ϱ^{i−1}, k₀ := 0; blocks B_i with n_i := #B_i = k_i−k_{i−1} ≥ k_i/2 elements; w_y := 1/(2n_i) on B_i; u_i := |f_i|. Then Σ_{B_i}w_y = ½, W_i = ½n_i^{−1/2} ≤ k_i^{−1/2}/√2, û_i(0) ≤ ‖f_i‖₂ ≤ W_i (as |G_y| ≤ 1),
 η_i ≤ √2Σ_{q>i}‖f_q‖₂ ≤ Σ_{q>i}k_q^{−1/2} ≤ (32/31)k_{i+1}^{−1/2} ≤ (1/31)k_i^{−1/2}. (2.1)
Σ_{q>i}û_q(0) ≤ (1/√2)(32/31)k_{i+1}^{−1/2} < 0.03, so κ_i > 0.97. (I) holds if E_i ≤ k_i: 1/31 < ¼·0.97. (II): Σ_{i≥j}W_iη_i ≤ (1/(31√2))Σ_{i≥j}k_i^{−1} ≤ 0.0229k_j^{−1}, while ¼κ_jw_y ≥ ¼·0.97/(2k_j) > 0.12k_j^{−1}. So (I), (II) hold whenever E_i ≤ k_i.

**Lemma 3.** Let B ⊂ ℤ be finite, 1 ≤ k₁ ≤ |B|, J := 1+⌊log(|B|/k₁)/log ϱ⌋ (k₁ ∈ ℕ). There is g on 𝕋 with |g| ≤ 2, ‖g‖_{L²(𝕋)} ≤ k₁^{−1/2}, and Re∫P_Bg ≥ J/5.
*Proof.* Let b₁ > b₂ > … be the elements of B, B_i := {b_k: k_{i−1} < k ≤ k_i}, i ≤ J (k_J ≤ |B|). Apply Section 1 without the variable t₁, with t in the role of t₂, a_b = 1 for b ∈ E := B, ψ ≡ 1, G_b = 1. E_i = k_i. Lemma 2 gives for g := F: Re∫P_Bg = ReΣ_{b∈B}c_b ≥ ½Σ_iκ_i·½ ≥ 0.24J ≥ J/5. |g| ≤ 2 by Lemma 1, and
‖g‖₂ ≤ Σ_i‖f_i‖₂ ≤ Σ_iW_i ≤ ½k₁^{−1/2}+Σ_{i≥2}k_i^{−1/2}/√2 ≤ k₁^{−1/2} (n₁ = k₁; |Πe^{−h_q}| ≤ 1). ∎

For λ ≥ 1 let ψ_λ(u) := min(1,u/λ), φ_λ(u) := uψ_λ(u), Φ_λ(B) := ∫_𝕋φ_λ(|P_B|)dt.

**Lemma 4.** (a) There are absolute constants c₁ ∈ (0,1), C₁ with Φ_λ(B) ≥ c₁log(|B|/λ)−C₁ for all finite B ⊂ ℤ and λ ≥ 1. (b) ∫ψ_λ(|P_B|)²dt ≤ min{|B|/λ², Φ_λ(B)/λ}. (c) ‖P_B‖_{L¹} ≥ Φ_λ(B); in particular ‖P_B‖_{L¹} ≥ c₁log|B|−C₁, and ‖P_B‖_{L¹} ≥ 1 if B ≠ ∅.
*Proof.* (a) Let |B| ≥ 2λ (otherwise trivial for C₁ ≥ 1), k₁ := ⌈λ⌉ ≤ |B|, g from Lemma 3. With 𝒟 := {|P_B| ≥ λ}, p := ∫_𝒟|P_B|, r := λ^{−1}∫_{𝒟^c}|P_B|² we have Φ_λ(B) = p+r and
 J/5 ≤ |∫P_Bg| ≤ 2p+(λr)^{1/2}‖g‖₂ ≤ 2p+r^{1/2} ≤ 2Φ_λ(B)+Φ_λ(B)^{1/2} ≤ 3Φ_λ(B)+1.
So Φ_λ(B) ≥ J/15−1/3, and J ≥ log(|B|/(2λ))/log ϱ. (b) ψ_λ(u) ≤ u/λ gives ψ_λ² ≤ u²/λ² and ψ_λ² ≤ uψ_λ/λ = φ_λ/λ; ∫|P_B|² = |B|. (c) φ_λ(u) ≤ u; take λ = 1; and |P̂_B(x)| = 1 for x ∈ B. ∎

## 3. Claim 4 (main claim)

Let ε, δ, κ ∈ (0,1], ε' := ε/4, and X, Y ≥ X₀(ε,δ,κ), A, H as in Claim 4. Put λ := X^{1−ε'}, ψ := ψ_λ, k₁ := ⌈Y^{1−ε'}⌉, J := 1+⌊log(|H|/k₁)/log ϱ⌋; since |H| ≥ κY, J ≥ c ε' log Y for Y ≥ X₀. Let h₁ > h₂ > … be the elements of H and B_i := {h_k: k_{i−1} < k ≤ k_i}, 1 ≤ i ≤ J, with the standard parameters of Section 2;
 G_y(t₁) := conj(sgn P_y(t₁))ψ(|P_y(t₁)|), y ∈ 𝓑, and F as in Section 1.
*Rows in H.* For every t₁ apply Lemma 2 with E := H, a_y := P_y(t₁). E_i = k_i, so (I), (II) hold. Integrating over t₁,
 Re Σ_{y∈H}∫P_yc_y dt₁ ≥ ½·0.97·Σ_iΣ_{y∈B_i}w_yΦ_λ(A_y) ≥ 0.24·J·min_{y∈H}Φ_λ(A_y).
For y ∈ H, |A_y| ≥ δX, so by Lemma 4(a) Φ_λ(A_y) ≥ c₁(ε'log X−log(1/δ))−C₁ ≥ ½c₁ε'log X for X ≥ X₀. So this part is ≥ c(ε)log X log Y.
*Rows outside H.* By the Cauchy–Schwarz inequality in (t₁,y) and Parseval (Σ_y∫|c_y|²dt₁ = ‖F‖²_{L²(𝕋²)}):
 |Σ_{y∉H}∫P_yc_y dt₁| ≤ (Σ_{y∉H}|A_y|)^{1/2}‖F‖_{L²(𝕋²)} ≤ (XY)^{(1−ε)/2}‖F‖_{L²(𝕋²)}.
As |Πe^{−h_q}| ≤ 1, ‖F‖_{L²} ≤ Σ_i‖f_i‖_{L²(𝕋²)} = Σ_i(Σ_{y∈B_i}w_y²‖G_y‖₂²)^{1/2} ≤ max_{y∈H}‖G_y‖₂·Σ_iW_i ≤ max_{y∈H}‖G_y‖₂·k₁^{−1/2}. By Lemma 4(b) and |A_y| ≤ X (here the windows are used) ‖G_y‖₂² ≤ X/λ² = X^{−1+2ε'}. So the rows outside H contribute at most
 (XY)^{(1−ε)/2}·X^{−1/2+ε'}·Y^{−(1−ε')/2} = X^{−ε/2+ε'}Y^{−ε/2+ε'/2} ≤ 1.
*Conclusion.* 2‖A‖ ≥ |∫∫D_AF| = |Σ_y∫P_yc_y dt₁| ≥ c(ε)log X log Y−1, so ‖A‖ ≥ c log X log Y with c depending on ε only (X₀ depends on ε, δ, κ). ∎

*Remarks.* (1) Nothing is assumed about the shape of the rows in H, nor about the number of the rows outside H. (2) What is really used: Σ_{y∉H}|A_y| ≤ (XY)^{1−ε} and |A_y| ≤ X for y ∈ H.
(3) Point (1.1) is essential: for two different heavy rows ∫|P_y||G_{y'}|dt₁ could not be estimated by L² norms alone, because the rows in H may have very different polynomials P_y.

## 4. Claim 7

Let ε, κ ∈ (0,1], X, Y large, A, Q, 𝒢, S_y as in Claim 7. For σ ∈ {0,…,Q−1} let A^σ := {(x,y) ∈ A: x ≡ σ mod Q}. Since D_{A^σ}(t₁,t₂) = Q^{−1}Σ_{a=0}^{Q−1}e(−aσ/Q)D_A(t₁+a/Q,t₂), we have ‖A^σ‖ ≤ ‖A‖. (4.1)
*Choice of σ.* n_σ := #{y ∈ 𝒢: σ ∈ S_y} ≤ Y and Σ_σn_σ = Σ_{y∈𝒢}|S_y| ≥ κQY, so at least κQ/2 of the σ have n_σ ≥ κY/2. m_σ := #{(x,y) ∈ A^σ: y ∉ 𝒢}, Σ_σm_σ ≤ (XY)^{1−ε}. So there is σ with n_σ ≥ κY/2 and m_σ ≤ 2(XY)^{1−ε}/(κQ).
*Rescaling.* A' := {(x',y): (σ+Qx',y) ∈ A}; ‖A'‖ = ‖A^σ‖ (t₁ ↦ Qt₁ preserves the measure of 𝕋). Every row A'_y lies in an interval of X' := ⌈X/Q⌉ ≥ X^ε consecutive integers. If y ∈ 𝒢, σ ∈ S_y, then A'_y corresponds to all x ≡ σ mod Q in W_y, so |A'_y| ≥ ⌊X/Q⌋ ≥ X'/2. If y ∈ 𝒢, σ ∉ S_y, then A'_y = ∅.
With δ = ½, H' := {y: |A'_y| ≥ X'/2} has |H'| ≥ n_σ ≥ (κ/2)Y, and the rows y ∉ H' contain at most m_σ points. As XY/Q ≤ X'Y, for (XY)^{ε/2} ≥ 2/κ
 m_σ ≤ (2/κ)(XY)^{−ε}·(XY/Q) ≤ (XY)^{−ε/2}(XY/Q) ≤ (XY/Q)^{1−ε/2} ≤ (X'Y)^{1−ε/2}.
Claim 4 for A' with (ε/2, ½, κ/2) in place of (ε,δ,κ) gives ‖A‖ ≥ ‖A'‖ ≥ c log X' log Y ≥ cε log X log Y, if X^ε, Y ≥ X₀(ε/2,½,κ/2). ∎

## 5. Claim 1

Let A, s, E, H, r, L ≥ 1, Λ ≥ 1 be as in Claim 1; ℓ := log(e²LΛ) ≥ 2. c₂ ∈ (0,1) is a small absolute constant, fixed in (5.1). J := ⌊c₂(εL/ℓ)^{1/2}⌋.
**Case J = 0.** Then ε^{3/2}(L/ℓ)^{1/2}log s ≤ (ε/c₂)log s. H ≠ ∅ since log r ≥ 1; for y ∈ H, ‖A‖ ≥ ‖P_y‖_{L¹} (integrate against e(−yt₂)) ≥ c₁log s−C₁ ≥ ½c₁log s for s ≥ s₀. The claim holds with c ≤ ½c₁c₂.
**Case J ≥ 1.** *Parameters.* ρ := ⌈(16eJΛ)²⌉, k_i := ρ^i, k₀ := 0, n_i := k_i−k_{i−1} ≥ k_i/2. We need k_J ≤ r. J ≥ 1 gives ℓ ≤ c₂²εL ≤ c₂²L. Since J ≤ L, log ρ ≤ C₃ℓ (C₃ absolute), so
 log k_J = J log ρ ≤ c₂(L/ℓ)^{1/2}C₃ℓ = c₂C₃(Lℓ)^{1/2} ≤ c₂²C₃L ≤ L ≤ log r, if c₂²C₃ ≤ 1. (5.1) Also J² ≤ c₂²εL/ℓ ≤ ε log s.
Blocks: B₁ := {y ∈ E: y ≥ h_{k₁}}, B_i := {y ∈ E: h_{k_i} ≤ y < h_{k_{i−1}}} (2 ≤ i ≤ J). #(B_i∩H) = n_i and #B_i ≤ #{y ∈ E: y ≥ h_{k_i}} ≤ Λk_i ≤ 2Λn_i. Weights: w_y := 1/(4n_i) for y ∈ B_i∩H, w_y := 1/(8Λn_i) for y ∈ B_i∖H; so Σ_{B_i}w_y ≤ ½ and w_y ≥ 1/(8Λk_i) on B_i.
λ := s^{1−ε/2}, ψ := ψ_λ, G_y := conj(sgn P_y)ψ(|P_y|) (y ∈ 𝓑), and u_i := (J/2)|f_i|²+1/(2J) ≥ |f_i|: a trigonometric polynomial in t₂.
*Check of (I), (II).* W_i² ≤ max_{B_i}w_y·½ ≤ 1/(8n_i) ≤ 1/(4k_i); ‖f_i‖₂ ≤ W_i ≤ ½k_i^{−1/2} for every t₁. û_i(0) = (J/2)‖f_i‖₂²+1/(2J) ≤ J/(8k_i)+1/(2J); Σ_iû_i(0) ≤ J/(4ρ)+½ ≤ 1, so κ_i ≥ e^{−1}. ‖u_q−û_q(0)‖₂ ≤ (J/2)‖f_q‖_∞‖f_q‖₂ ≤ (J/8)k_q^{−1/2}, so
 η_i ≤ (√2J/8)Σ_{q>i}k_q^{−1/2} ≤ (√2J/4)k_{i+1}^{−1/2} ≤ ½Jρ^{−1/2}k_i^{−1/2}.
Let 𝓑 ⊂ E as in Lemma 2 (the elements of E∖𝓑 are < h_{k_J} = min B_J). (I): E_i ≤ Λk_i, E_i^{1/2}η_i ≤ ½JΛ^{1/2}ρ^{−1/2} ≤ 1/(32e) < ¼κ_i. (II): Σ_{i≥j}W_iη_i ≤ ¼Jρ^{−1/2}Σ_{i≥j}k_i^{−1} ≤ ½Jρ^{−1/2}k_j^{−1} ≤ 1/(32eΛk_j) ≤ ¼κ_jw_y for y ∈ B_j. (ρ^{1/2} ≥ 16eJΛ.)
*Rows in E.* Lemma 2 for every t₁ (a_y = P_y(t₁), y ∈ E) and integration: with 𝓜 := Σ_iΣ_{y∈B_i}w_yΦ_λ(A_y),
 Re Σ_{y∈E}∫P_yc_y dt₁ ≥ 𝓜/(2e), 𝓜 ≥ Σ_iΣ_{y∈B_i∩H}(4n_i)^{−1}Φ_λ(A_y) ≥ (J/4)·min_{y∈H}Φ_λ(A_y) ≥ (J/4)(½c₁ε log s−C₁) ≥ c₃εJ log s (s ≥ s₀(ε)), (5.2)
by Lemma 4(a), because |A_y| ≥ s and |A_y|/λ ≥ s^{ε/2} for y ∈ H. (For y ∈ E∖H only Φ_λ(A_y) ≥ 0 is used.)
*Rows outside E* (|A_y| ≤ s^{1−ε}, arbitrarily many). For g(t₁,t₂) = Σ_zg_z(t₁)e(zt₂) (finite or convergent) let ‖g‖_𝒲 := Σ_zsup_{t₁}|g_z(t₁)|; this norm is submultiplicative and invariant under g ↦ ḡ. ‖f_i‖_𝒲 ≤ Σ_{B_i}w_y ≤ ½, so ‖u_i‖_𝒲 ≤ J/8+1/(2J); since u_i is real, ‖h_i‖_𝒲 ≤ ‖u_i‖_𝒲. Hence for every i
 ‖Π_{q>i}e^{−h_q}‖_𝒲 ≤ exp(Σ_q‖h_q‖_𝒲) ≤ exp(J²/8+½) ≤ 2s^{ε/8}, i.e. Σ_{z≥0}sup_{t₁}|π_i(z;t₁)| ≤ 2s^{ε/8}. (5.3)
By Lemma 1(c) and Minkowski's inequality in L²(dt₁), and by Lemma 4(b) (‖G_{y'}‖_{L²(dt₁)}² ≤ Φ_λ(A_{y'})/λ):
 Σ_{y∈ℤ}‖c_y‖_{L²(dt₁)} ≤ Σ_iΣ_{y'∈B_i}w_{y'}‖G_{y'}‖_{L²}Σ_zsup_{t₁}|π_i(z;t₁)| ≤ 2s^{ε/8}λ^{−1/2}Σ_iΣ_{y'∈B_i}w_{y'}Φ_λ(A_{y'})^{1/2} ≤ 2s^{ε/8}λ^{−1/2}(J/2+𝓜),
as Φ^{1/2} ≤ 1+Φ. So, since ‖P_y‖_{L²} = |A_y|^{1/2} ≤ s^{(1−ε)/2} for y ∉ E and λ = s^{1−ε/2},
 |Σ_{y∉E}∫P_yc_y dt₁| ≤ s^{(1−ε)/2}·2s^{ε/8}·s^{−1/2+ε/4}(J/2+𝓜) = 2s^{−ε/8}(J/2+𝓜). (5.4)
*Conclusion.* By (5.2), (5.4) and 𝓜 ≥ c₃εJ log s: for s ≥ s₀(ε), 2‖A‖ ≥ |∫∫D_AF| ≥ 𝓜/(2e)−2s^{−ε/8}(J/2+𝓜) ≥ 𝓜/(4e). As J ≥ ½c₂(εL/ℓ)^{1/2},
 ‖A‖ ≥ 𝓜/(8e) ≥ (c₃/(8e))εJ log s ≥ c ε^{3/2}log s·(L/log(e²LΛ))^{1/2}, with an absolute c > 0. ∎
Reflection y ↦ −y does not change ‖A‖; this gives the version counted from below.

*Remark.* The loss compared with log s·log r has two sources: the blocks have ratio ρ ≈ (JΛ)², which costs log(LΛ), and (5.3) allows only J² ≲ ε log s blocks, which costs the square root. (5.3) is needed only because the number of the rows outside E is not restricted.

## 6. Claims 2 and 3

Let e = (p,q) be primitive, m = |e|_∞ ≤ N^{1−c₀}; choose e' = (p',q') ∈ ℤ² with pq'−qp' = 1. Every k ∈ ℤ² is k = xe+ye' with unique x, y ∈ ℤ, and y = pk₂−qk₁. So the line ℓ_j is the row y = j of A := {(x,y): xe+ye' ∈ R}, and D_R(t) = D_A(e·t,e'·t), where t ↦ (e·t,e'·t) is a unimodular automorphism of 𝕋²: ‖R‖ = ‖A‖, |R∩ℓ_j| = |A_j|. (6.1)
**Lemma 5.** If N/m ≥ 16, then at least mN/3 of the lines ℓ_j contain at least N/(4m) points of {0,…,N−1}².
*Proof.* By symmetry let |p| = m ≥ |q|. If the real line ℓ_j meets {k₁ = (N−1)/2} at a height k₂ ∈ [N/4,3N/4−1], it stays in [0,N−1]² for |k₁−(N−1)/2| ≤ N/4−1, because its slope q/p is in [−1,1]. The lattice points of ℓ_j have k₁-coordinates with spacing m, so there are at least (N/2−2)/m−1 ≥ N/(4m) of them. At k₁ = (N−1)/2,
j = pk₂−qk₁ runs through an interval of length m(N/2−1); it contains at least m(N/2−1)−1 ≥ mN/3 integers j, and each ℓ_j contains lattice points. ∎

**Claim 2.** *Proof.* Let A be as in (6.1). s = ⌊N/(4m)⌋ ≥ N^{c₀}/5 for large N, so s ≥ s₀(ε) and log s ≥ ½c₀log N. By Lemma 5, r = |H| ≥ mN/3 ≥ N/3. So L = min(log r,log s) satisfies ½c₀log N ≤ L ≤ log N, L ≥ 1. The condition on E and H is the one of Claim 1. Since log(e²LΛ) ≤ 2+loglog N+log Λ ≤ 2(loglog N+log Λ) for loglog N ≥ 2,
 ‖R‖ = ‖A‖ ≥ cε^{3/2}·½c₀log N·(c₀log N/(4(loglog N+log Λ)))^{1/2}. If no line contains more than s^{1−ε} and fewer than s points, then E = H and Λ = 1 is admissible. ∎

**Claim 3.** *Proof.* Let c be the constant and N₀ the number of Claim 2 for (C,c₀,ε), and κ := min{1,c²/(8K²)}. Suppose #{j ∈ E: j ≥ h_k} ≤ N^κk for all k ≤ |H|. Claim 2 with Λ = N^κ gives, if N is so large that loglog N ≤ κlog N,
 ‖R‖ ≥ c log N·(log N/(2κlog N))^{1/2} = c(2κ)^{−1/2}log N ≥ 2K log N, a contradiction. For the reversed order apply this to −e in place of e: ℓ_j is replaced by ℓ_{−j}. ∎ (K > 0; N₀ depends on C, c₀, ε, K only.)

## 7. Claims 5 and 6

**Claim 5.** *Proof.* Let A be as in (6.1). Two points xe+je', x'e+je' of R satisfy |x−x'|m ≤ 2CN; so every row A_j lies in an interval of X := ⌊2CN/m⌋+1 consecutive integers. |j| ≤ 2CmN on [−CN,CN]²; so after a translation A ⊂ ℤ×{0,…,Y−1} with Y := 4⌈C⌉mN+1 (translations do not change ‖A‖). For N ≥ N₀: X ≤ 3CN/m, X ≥ N^{c₀}, Y ≥ N, XY ≥ N².
Let δ' := min{δ,1/8}/(3C), H' := {y: |A_y| ≥ δ'X}; δ'X ≤ min{δ,1/8}N/m. (i) By Lemma 5, |H'| ≥ mN/3 ≥ κY with κ := 1/(15⌈C⌉). (ii) A row y ∉ H' has fewer than δN/m points; by the hypothesis these rows contain together at most N²(N/m)^{−ε} ≤ N^{2−c₀ε} ≤ (XY)^{1−c₀ε/2} points of A.
Claim 4 with (c₀ε/2, δ', κ) gives ‖R‖ = ‖A‖ ≥ c log X log Y ≥ c c₀log²N; the constants depend on C, c₀, ε, δ only. ∎

**Claim 6.** *Proof.* Fix c₀, ε, δ ∈ (0,1). Let N be a number of the sequence so large that N ≥ N₀ and ‖R_N‖ < c log²N with N₀, c from Claim 5. Let e be primitive, m ≤ N^{1−c₀}. By Claim 5 more than N²(N/m)^{−ε} points of R_N lie on lines ℓ_j with fewer than δN/m points. At most Y = 4⌈C⌉mN+1 ≤ 5⌈C⌉mN lines ℓ_j meet [−CN,CN]²; those with at most (N/m)^{1−2ε}
points contain together at most 5⌈C⌉mN(N/m)^{1−2ε} = 5⌈C⌉N²(N/m)^{−2ε} ≤ ½N²(N/m)^{−ε} points, if (N/m)^ε ≥ 10⌈C⌉, which holds for N^{c₀ε} ≥ 10⌈C⌉. So more than ½N²(N/m)^{−ε} points lie on lines with more than (N/m)^{1−2ε} and fewer than δN/m points. The bound on N does not depend on e. ∎

## 8. Extra (not among the claims): quantitative forms with the same proof

**Theorem 4⁺.** There are absolute constants c, C > 0 such that: let α, β ∈ (0,1], X, M > 1 with α log X ≥ C, β log M ≥ C; let A ⊂ ℤ² be finite and H a set of M heights with X^{1−α/4} ≤ |A_y| ≤ X^{1+α/4} for y ∈ H and Σ_{y∉H}|A_y| ≤ X^{1−α}M^{1−β}. Then ‖A‖ ≥ cαβ log X log M.
(No windows, no condition on the position of the rows, no comparison of |A_y| with δX.)
*Proof.* As for Claim 4, with λ := X^{1−3α/8}, k₁ := ⌈M^{1−β}⌉, J := 1+⌊log(M/k₁)/log ϱ⌋ ≥ β log M/(2log ϱ), E := H. Rows in H: at least 0.24·J·min_HΦ_λ(A_y) ≥ 0.24·J·(c₁(α/8)log X−C₁) ≥ c₄αβ log X log M.
Rows outside H: ‖G_y‖₂² ≤ |A_y|/λ² ≤ X^{−1+α} for y ∈ H, so ‖F‖_{L²(𝕋²)} ≤ X^{−(1−α)/2}k₁^{−1/2} and their contribution is ≤ (X^{1−α}M^{1−β})^{1/2}·X^{−(1−α)/2}M^{−(1−β)/2} = 1. So 2‖A‖ ≥ c₄αβ log X log M−1 ≥ ½c₄αβ log X log M. Here C is chosen with C ≥ 2, C ≥ 16C₁/c₁, c₄C² ≥ 2. ∎

**Claim 5⁺.** For C ≥ 1, c₀, ε ∈ (0,1) there is N₀ such that for N ≥ N₀: if {0,…,N−1}² ⊂ R ⊂ [−CN,CN]² and for some primitive e with m = |e|_∞ ≤ N^{1−c₀} at most N²(N/m)^{−ε} points of R lie on lines parallel to e with fewer than (N/m)^{1−ε/8} points of R, then ‖R‖ ≥ c₅c₀²ε²log²N; c₅ > 0 is absolute.
*Proof.* A as in (6.1), X := N/m ≥ N^{c₀}, α := ε/2, β := c₀ε/8, H := {j: |A_j| ≥ X^{1−α/4}}, M := |H|. For large N: |A_j| ≤ 3CX ≤ X^{1+α/4}; M ≥ mN/3 by Lemma 5 (X/4 ≥ X^{1−α/4}); M ≤ 5⌈C⌉mN ≤ 5⌈C⌉N². Hence
X^{1−α}M^{1−β} ≥ XM·X^{−ε/2}(5⌈C⌉N²)^{−β} ≥ (N²/3)X^{−ε/2}(5⌈C⌉)^{−1}N^{−c₀ε/4} ≥ (15⌈C⌉)^{−1}N²X^{−3ε/4} ≥ N²X^{−ε} ≥ Σ_{j∉H}|A_j|.
Theorem 4⁺: ‖R‖ ≥ c(c₀ε²/16)·c₀log N·½log N. ∎

**Claim 6⁺.** If N ≥ N₀(C,c₀,ε), {0,…,N−1}² ⊂ R ⊂ [−CN,CN]² and ‖R‖ < c₅c₀²ε²log²N, then for every primitive e with m = |e|_∞ ≤ N^{1−c₀} more than ½N²(N/m)^{−ε} points of R lie on lines parallel to e that contain more than (N/m)^{1−2ε} and fewer than (N/m)^{1−ε/8} points of R.
*Proof.* As for Claim 6, from Claim 5⁺. ∎
So for a counterexample to a log²N lower bound the obstructing lines have, in every direction e, a number of points which is smaller than N/m by a power of N/m, not only by a constant factor δ. This contains Claims 5 and 6 (for N large in terms of δ).

## 9. Self-audit

| Point | Check |
|---|---|
| Order of constants | ϱ = 1024 → c₁, C₁ (Lemma 4, absolute) → C₃ → c₂ with c₂²C₃ ≤ 1 → s₀(ε) → c absolute (Claim 1). Claim 4: ε' = ε/4 → c(ε) → X₀(ε,δ,κ). No threshold depends on r, L, Λ or on the number of rows. |
| Claims 2, 3 | C is not used: the inclusion R ⊂ [−CN,CN]² is not needed there. It is used in Claims 5, 6. |
| Lemma 2 is pointwise in t₁ | The blocks and weights do not depend on t₁; only G_y, f_i, u_i, h_i, π_i do. All are measurable, F is bounded by 2 everywhere, D_A is a trigonometric polynomial; Fubini is trivial. |
| Zeros of P_y | sgn 0 = 0, ψ_λ(0) = 0, φ_λ(0) = 0: no contribution. |
| Rows of E below the last block | c_y = 0 there (one-sidedness), so they need no hypothesis. Rows of E∖H inside the blocks: counted in E_i, in W_i (weight 1/(8Λn_i)) and in 𝓜 with Φ_λ ≥ 0. |
| Rows outside E in Claim 1 | may lie between or above the blocks and may be arbitrarily many: the bound (5.4) sums over all y ∈ ℤ. |
| Error in (5.4) against 𝓜 | 𝓜 may be much larger than its lower bound (5.2); this is harmless, since the error is ≤ 2s^{−ε/8}(J/2+𝓜), i.e. proportional to 𝓜 itself. |
| J = 1 | F = f₁, κ₁ = 1, η₁ = 0: all inequalities hold. |
| Claim 4, exponents | (1−ε)/2−1/2+ε' = −ε/4 for X; (1−ε)/2−(1−ε')/2 = −3ε/8 for Y. |
| Claim 7, rows y ∈ 𝒢 with σ ∉ S_y | they are empty after the restriction to x ≡ σ, so they give no points outside H'. |
| Claim 6, ε ≥ ½ | (N/m)^{1−2ε} ≤ 1; the count "number of lines times (N/m)^{1−2ε}" is still valid. |
| Theorem of McGehee–Pigno–Smith | not quoted: Lemma 3 proves the version that is needed (with ‖g‖₂ ≤ k₁^{−1/2}). |
| Facts used without proof | Parseval, Cauchy–Schwarz, Minkowski; the Fourier series of a Lipschitz function converges absolutely; the norm ‖·‖_𝒲 of Section 5 is submultiplicative. |

*Numerical test* (not part of the proof): `n223_3_blind_code/test_lemmas.py`, output `test_lemmas.txt`: |F| ≤ 2, c_y = 0 below the blocks, and the inequality of Lemma 2, for random and for coherent a_y and both choices of u_i. In all 60 cases with ϱ = 1024 the interaction of the rows was below 1% of the main sum.

*For an auditor, the places to attack:* (1.1) and the splitting in Lemma 2; the L² bound of g in Lemma 3 and its use in Lemma 4(a); the pairing with ‖F‖_{L²} in Claim 4; (5.1), (5.3), (5.4) in Claim 1; the choice of σ in Claim 7; the exponents in Theorem 4⁺.

## 10. Record

Read: `briefs/OWN_VM_RULES.md`, `briefs/CHECK_BRIEF.md`, `blind_statements_A.md`, `blind_statements_A2.md`. Not opened: the other files of the target folder, other n223* reports, targets lebesgue-* of the repository, the sheet N223, papers on the subject, `older_texts/`. No level 2 request. No search in the literature was made, so nothing is said about novelty.

Finished: Tue Dec 29 11:35:43 PM PST 2026
