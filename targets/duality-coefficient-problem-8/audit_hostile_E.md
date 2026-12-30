Curated by Paata Ivanisvili

# N141, Theorem E (Section E of n142_A8_audit_hostile.md): hostile audit

Target: `n142_A8_audit_hostile.md` (md5 042b0470735b576ba5428422efd953a4), Section E only (Theorem E, Lemmas E1, E2). Started: Tue Dec 29 11:45:16 PM PST 2026. The file `n141_E_blind_reconstruction.md` was not opened.

## Verdict table

| Item | Verdict |
|---|---|
| Lemma E1 | VALID |
| Lemma E2 | VALID |
| Theorem E | VALID WITH FIXES (small: one sentence on b with zero entries, one reference; Section 2) |
| "stronger than item (x)" | yes for the first estimate of (x), no for the second (L(K) ≤ 1+Cε^{1/8}); Section 3 |
| "new" | not found; credit for the scheme and for a known technique should be added (Section 7) |
| By this auditor: Theorem E⁺, L(K) ≤ (1+Cε^{1/4})(ln(em))^{Cε}, and γ = Cε for all Banach spaces | complete proof in Section 4; NEEDS AN INDEPENDENT CHECK |
| By this auditor: patch E1′, Theorem E with the exponent Cε | Section 5; NEEDS AN INDEPENDENT CHECK |

## 1. Step table

Order of the constants (consistent): C₁ (absolute) → σ = C₁η²ln(e/η), N = ⌈log₂(1/(2σ))⌉ → ε₀ (η small) → m, a → r₀(m) → Λ(σ,r₀) → random choices. No threshold for ε depends on m.

| Step | What I checked | Result |
|---|---|---|
| v ∈ K-multiple with small error | v ∈ ∣b∣K ⊂ ∣b∣B₂^m and Σb_j∣v_j∣ ≥ (1−ε)∣b∣² give ∣∣v∣−b∣² ≤ 2ε∣b∣² | correct for b > 0; for b with zeros see Issue 1 |
| π_j ≥ 1/(2m) | a'_j = ((a_j²+1/m)/2)^{1/2} is a unit vector, a' ≥ a/√2; loss √2 | correct |
| E1, sets U_p | one global sign per step; for each j ∈ U_p with β_j = B_j the bad sign has probability ½, whatever the signs of w_jv_j are; bad sign: ∣x_j−B_j−δ_j∣ ≥ T−2B_j−∣δ_j∣, so T−B_j^{new} ≤ x_j^{new} < T and B_j^{new} ≥ 2^{p+1}s. v_j = 0 or w_j = 0 do no harm | correct |
| E1, overwriting | level ≥ ∣v_j∣/a_j−x_j = T+δ_j for both signs. It happens only if B_j ≥ T/2 (B_j > T/2, or p = N and B_j ≥ 2^Ns ≥ T/2; this is where N is used), so (T+x_j)² ≤ 4T² ≤ 8TB_j | correct |
| E1, (1) | ‖β‖² ≤ 8TY_p in both cases (B_j² ≤ TB_j/2 for B_j ≤ T/2); Σ_{U_p}π_j∣δ_j∣ ≤ π(U_p)^{1/2}η‖β‖. With 8Tη²/s ≤ 1/(4(N+1)) the factors are 1+¼(N+1)^{−1/2}2^{−p/2}, p < N; their product is ≤ 1.34 for every N | correct (2 is generous) |
| E1, cost | E(8TY_p)^{1/2} ≤ (16TY)^{1/2} (Jensen), N+1 steps | correct |
| E1, (2) | φ(u)−u² = T²−2T∣u∣ for ∣u∣ ≤ T, −u² for ∣u∣ ≥ T: concave on ℝ, so the mean of φ(u±h) is ≤ φ(u)+h² | correct |
| E1, indices outside S and finished ones | β_j = 0, ∣v_j∣ = a_jδ_j, δ_j ≥ 0: mean growth ≤ δ_j². An index that finishes in step p brings ≤ δ_j² (overwritten: both signs; β_j = B_j: good sign ≤ δ_j², bad sign and level ≥ T: 0). No index is counted twice, so the growth is ≤ ‖δ‖² | correct |
| E1, sum | start D_T−Σ_Sπ_j(T−x_j)² ≤ D_T−sY; growth ≤ 8Tη²ΣE Y_p ≤ 16(N+1)Tη²Y ≤ ½sY; λE R ≤ ¼sY; finitely many sign sequences, so one is as good as the mean | correct |
| E2 | D_T ≥ 0 decreases by ≥ ¼sv each time; ΣR_i ≤ D_T(w)/λ_min | correct (R = 0 if Y ≤ v at the start) |
| Choice of σ | N+1 ≤ 1+log₂(1/σ) ≤ 1+2log₂(1/η) ≤ 2.89ln(e/η), so C₁ = 93 gives σ ≥ 32(N+1)η²; E1 needs s = σT ≤ T/2, true for small η; N does not depend on r | correct |

| Step | What I checked | Result |
|---|---|---|
| Start, first correction | x_j = 4Λ+δ_j, ‖δ‖ ≤ 4Λη, so π(S₁) ≤ 16η²Λ²/(Λ/4)² = 256η² | correct |
| Start, seven overwritings | on S_i: β_j ≤ 8Λ, new level ≥ 4Λ−∣δ_j∣; outside S_i the level was ≥ (4−i/4)Λ. In both cases x_j < (4−(i+1)/4)Λ needs ∣δ_j∣ > Λ/4: π(S_{i+1}) ≤ 16·64η²π(S_i). After i = 7: S₈ = {x_j < 2Λ}, π(S₈) ≤ 256η²(1024η²)⁷ ≤ (1024η²)⁸. Cost ≤ 4Λ+8Λ·16η(1+32η+…) ≤ 5Λ | correct |
| r = 0 | T₋₁ = 2Λ/(1−σ) ≤ 4Λ, Q₀ ≤ T₋₁π{x_j < 2Λ} ≤ T₀V₀ | correct |
| Descent, step r | D_{T_r}(w_r) ≤ T_rΣ_{x_j<T_r}π_j(T_r−x_j) ≤ T_rQ_r. E2 with T = T_r, s = σT_r controls Σ over x_j < T_r−s = T_{r+1} of π_j(T_r−x_j), and this is exactly Q_{r+1} | correct; the shift of the index (T_{r−1} in Q_r) is needed for the end and is right |
| Descent, cost | 16(N+1)√T_r·T_r²V_r/(σT_r(T_{r+1}V_{r+1})^{1/2}) = 16(N+1)σ^{−1}(1−σ)^{−1/2}T_rV_r^{1/4} | correct |
| Costs summable | V_r = V₀^{(3/2)^r}, ΣV_r^{1/4} ≤ 2V₀^{1/4} = 2^{5/4}·2^{20}η⁴; (N+1)/σ ≤ 1/(32η²); T_r ≤ 2Λ: total ≤ CΛη² ≤ Λ. Seven overwritings are more than enough | correct |
| End | x_j < T_r ⇒ Q_r ≥ π_j(T_{r−1}−T_r) ≥ π_jσT_r, so V_r ≥ σ/(2m). For r = r₀: V_{r₀} ≤ V₀^{4ln(em)} ≤ σe^{−(4ln(em)−1)} = σe^{−3}m^{−4} < σ/(2m) | correct (also m = 1) |
| Λ | r₀ ≤ 4.42+2.47lnln(em), ln(1/(1−σ)) ≤ 1.06σ for σ ≤ 0.1: (1−σ)^{−r₀} ≤ C(ln(em))^{2.7σ}; T_{r₀} ≥ 1; w ∈ 6ΛK; 5σ = Cη²ln(e/η) ≤ C'ε ln(1/ε) | correct |
| "In particular" | (1−σ)^{r₀} ≥ ½ if r₀ ≤ ln2/ln(1/(1−σ)), implied by lnln(em) ≤ c/σ; then Λ = 1, L(K) ≤ 6√2 | correct |
| What is used of K | K = −K, convex (sums), compact; for every b one v with ∣∣v∣−b∣ ≤ η∣b∣. Not used: anything about the signs of v | correct, as the text says |

## 2. Issues (none is fatal)

**Issue 1 (to be fixed, one sentence).** d(K) is defined with vectors b that have only positive entries, but the corrections use β_j = 0 outside U_p and S_i. *Replace in "Notation" the words "A correction with β ≥ 0: b_j = a_jβ_j, v ∈ ‖β‖K, |v_j| = a_j(β_j+δ_j), ‖δ‖ ≤ η‖β‖; it costs ‖β‖." by:*
> For every b ∈ ℝ^m with b_j ≥ 0 there is v ∈ |b|K with ||v|−b| ≤ η|b|. If all b_j > 0, some v ∈ |b|K has Σb_j|v_j| ≥ (1−ε)|b|², and |v| ≤ |b| since K ⊂ B_2^m; so ||v|−b|² ≤ 2|b|²−2(1−ε)|b|² = η²|b|². If some b_j = 0, take v^{(n)} for b+(1/n,…,1/n); a subsequence converges, K is compact. A *correction* with β_j ≥ 0: b_j = a_jβ_j, v ∈ ‖β‖K as above, |v_j| = a_j(β_j+δ_j) with β_j+δ_j ≥ 0, ‖δ‖ ≤ η‖β‖; w is replaced by w+v or w−v, and this costs ‖β‖.

**Issue 2 (reference and comparison, small).** "(Known before: (ln m)^{C√ε}, and L(K) bounded for ln(em) ≤ exp(c_0/√ε), item (x) of the sheet N141.)" This is right, but the first bound is not in item (x); the source is missing. *Replace by:*
> (Known before: Theorem 8 of paper/coefficient-problem-banach, quoted at the end of the sheet N141: L(K) ≤ (1+Cε^{1/8})(ln(em))^{C√ε}, and for every Banach space in which (D) holds with the constant 1−ε the Theorem on the sheet with γ = C√ε. It contains item (x) of the sheet, that is L(K) ≤ C(1+(e^{−c_0/√ε}ln(em))^κ), κ = 1.709…, and L(K) ≤ 1+Cε^{1/8} if ln(em) ≤ exp(c_0ε^{−1/4}). Theorem E has a better exponent; but its constant is 6√2 also for small m, and it is stated for finite systems only.)

**Issue 3 (cosmetic).** (a) N = ⌈log₂(T/(2s))⌉, ⌈log₂(1/(2σ))⌉: brackets. (b) C₁ = 93 works; say "ε_0 is so small that σ ≤ 0.1, V_0 ≤ min(σ,1/e), ΣV_r^{1/4} ≤ 2V_0^{1/4} and all costs of the descent are ≤ Λ". (c) In (1), "E Y_p ≤ 2Y for all p": add "because 8Tη²/s ≤ 1/(4(N+1)), so that the factors are ≤ 1+¼(N+1)^{−1/2}2^{−q/2}, q < N, with product < 2". (d) In E2: R ≥ 0 (R = 0 if Y ≤ v). (e) T_{−1} := 2Λ/(1−σ).

## 3. Is Theorem E stronger than item (x)?

*First estimate of (x): yes, up to the value of C.* Let t = ln ln(em) and ε small. If t ≤ 2c_0/√ε, then (ln(em))^{Cε ln(1/ε)} ≤ exp(2c_0C√ε ln(1/ε)) ≤ e, while (x) gives at least a constant. If t > 2c_0/√ε, then the bound in (x) is ≥ Ce^{κ(t−c_0/√ε)} ≥ Ce^{κt/2}, and Cε ln(1/ε) ≤ κ/2. The range in which L(K) is bounded grows from t ≤ c_0/√ε to t ≤ c/(ε ln(1/ε)), and for larger m a fixed power of ln m is replaced by an exponent that tends to 0.
*Second estimate of (x) (L(K) ≤ 1+Cε^{1/8}): no.* Both are contained in Theorem E⁺ below.
*Theorem 8 of the paper* (ln(em))^{C√ε}: the exponent Cε ln(1/ε) is better for small ε; the factor 1+Cε^{1/8} and the version for infinite systems are not in Theorem E. They are in Theorem E⁺, in a better form.

## 4. A stronger form without the logarithm (by this auditor; needs an independent check)

**Theorem E⁺.** There are absolute constants C, ε_0 > 0 with the following property. Let X be a real or complex Banach space, x_j ∈ X* (j ∈ J, J finite or countable), Σ_j|x_j(f)|² ≤ ‖f‖², and let (D) hold with the constant 1−ε, 0 < ε ≤ ε_0.
(1) If |J| = m and Σa_j² ≤ 1, some F ∈ X has |x_j(F)| ≥ a_j for all j and ‖F‖ ≤ (1+Cε^{1/4})(ln(em))^{Cε}. In particular L(K) ≤ (1+Cε^{1/4})(ln(em))^{Cε} if d(K) ≥ 1−ε; so L(K) ≤ C' if ln(em) ≤ exp(c/ε).
(2) If 0 < a_j ≤ 1 and Σa_j²(ln(e/a_j))^{Cε} ≤ 1, then for arbitrary scalars z_j some F ∈ X has |z_j+x_j(F)| ≥ a_j for all j and ‖F‖ ≤ 20. (So for c = 1−ε the Theorem on the sheet N141 holds with γ = Cε in place of γ > 2+4log₂(1/c).)

(1) contains both estimates of item (x) and Theorem E; (1) and (2) together contain Theorem 8 of paper/coefficient-problem-banach (there √ε in place of ε, and ε^{1/8} in place of ε^{1/4}). *Idea:* in E1 the price ‖β‖² ≤ 8TY_p is paid in each of N+1 steps; but Σ_pE‖β^p‖² ≤ CTY for all steps together (optional stopping for |w_j|²). So s ≥ CTη² suffices.

*Notation.* η := 2√ε. (P): for b ∈ ℓ²(J), b ≥ 0, there is f ∈ X with ‖f‖ ≤ |b| and ||x(f)|−b| ≤ η|b|, x(f) = (x_j(f))_j. (By (D) and truncation of b some f has ‖f‖ ≤ |b|, Σb_j|x_j(f)| ≥ (1−2ε)|b|²; expand the square.) Let a_j > 0, Σa_j² ≤ 1, π_j = a_j², ‖u‖² = Σπ_ju_j²; for scalars w_j let ℓ_j(w) = |w_j|/a_j, D_T(w) = Σπ_j(T−ℓ_j)_+² (≤ T²). A correction with bounded β ≥ 0 uses f from (P) for b_j = a_jβ_j: |x_j(f)| = a_j(β_j+δ_j), ‖δ‖ ≤ η‖β‖, ‖f‖ ≤ ‖β‖.

**Lemma F1.** Let η ≤ ¼, 80η²T ≤ s ≤ T/2, S = {j: ℓ_j(w) < T−s}, Y = Σ_Sπ_j(T−ℓ_j(w)) > 0. There are R > 0 and F ∈ X, ‖F‖ ≤ R, such that w' = w+x(F) satisfies D_T(w')+λR ≤ D_T(w)−¼sY, λ = s²√Y/(52T^{3/2}).
*Proof.* M := ⌈80T²/s²⌉, w⁰ = w, U_0 = S. Step p = 0,…,M: ℓ^p_j := ℓ_j(w^p); for j ∈ U_p let β^p_j = T−ℓ^p_j if p < M and β^M_j = T+ℓ^M_j; β^p_j = 0 for j ∉ U_p. Let f_p, δ^p belong to β^p, w^{p+1} = w^p+θ_px(f_p) with independent random signs θ_p; U_{p+1} := {j ∈ U_p: ℓ^{p+1}_j < T−s/2}, L_p := U_p∖U_{p+1} (p < M). So β^p_j > s/2 on U_p, p < M.
(1) *Price.* Q := Σ_{p<M}E‖β^p‖². Let G_p := Σ_{U_p}π_j(T²−(ℓ^p_j)²) ≥ 0; G_0 ≤ 2TY. For j ∈ U_p the mean of (ℓ^{p+1}_j)² over θ_p is (ℓ^p_j)²+(β_j+δ_j)², and ℓ^{p+1}_j ≤ ℓ^p_j+β_j+δ_j = T+δ_j. So
 E(G_{p+1} | past) ≤ G_p−Σ_{U_p}π_j(β_j+δ_j)²+E(Σ_{L_p}π_j(2T|δ_j|+δ_j²) | past) ≤ G_p−(9/16−1/16)‖β^p‖²+2T·E(Σ_{L_p}π_j|δ^p_j| | past),
because Σ_{U_p}π_j(β_j+δ_j)² ≥ (‖β^p‖−‖δ^p‖)² ≥ (1−η)²‖β^p‖² ≥ (9/16)‖β^p‖² and ‖δ^p‖² ≤ η²‖β^p‖² ≤ (1/16)‖β^p‖². Take means and sum over p < M (E G_M ≥ 0).
The L_p are disjoint subsets of S and π(S) ≤ Y/s; by Cauchy–Schwarz Σ_{p<M}EΣ_{L_p}π_j|δ^p_j| ≤ (Y/s)^{1/2}·ηQ^{1/2} ≤ (YQ/(80T))^{1/2}. Hence ½Q ≤ 2TY+2(TYQ/80)^{1/2} ≤ 2TY+TY/4+Q/20, and Q ≤ 5TY.
(2) *Last step.* ‖β^p‖² ≥ (s²/4)π(U_p) ≥ (s²/4)π(U_M) for p < M, so Eπ(U_M) ≤ 4Q/(Ms²) ≤ 20TY/(Ms²) and E‖β^M‖² ≤ 4T²Eπ(U_M) ≤ 80T³Y/(Ms²) ≤ TY. So Σ_{p≤M}E‖β^p‖² ≤ 6TY.
(3) *Deficits.* φ(u) := (T−|u|)_+² on 𝕂 = ℝ or ℂ satisfies ½(φ(u+h)+φ(u−h)) ≤ φ(u)+|h|²: φ(u)−|u|² = g(|u|) with g(r) = T²−2Tr for r ≤ T, −r² for r ≥ T; g is concave and non-increasing on [0,∞), so g(|·|) is concave on 𝕂. Let W_p be the sum of π_jφ(w^p_j/a_j) over j ∉ U_p (U_{M+1} := ∅). In step p the mean of the old terms grows by at most Σπ_jδ_j² over j ∉ U_p; an index of L_p brings ≤ s²/4; an index of U_M has the new level ≥ T+δ^M_j and brings ≤ (δ^M_j)². So
 E D_T(w') = E W_{M+1} ≤ W_0+Σ_{p≤M}E‖δ^p‖²+¼s²π(S) ≤ W_0+6η²TY+¼sY ≤ D_T(w)−sY+(6/80)sY+¼sY = D_T(w)−0.675sY.
(4) *Cost.* R := Σ_{p≤M}‖β^p‖, F := Σθ_pf_p. E R ≤ (M+1)^{1/2}(6TY)^{1/2} ≤ 22T^{3/2}√Y/s, as M+1 ≤ 80T²/s²+2 ≤ 80.5T²/s². So λE R ≤ (22/52)sY < 0.424sY, and E(D_T(w')+λR) ≤ D_T(w)−¼sY. One of the finitely many sign sequences is as good as the mean. ∎

**Lemma F2.** For T, s as in F1 and v > 0 there is F with ‖F‖ ≤ 52T^{3/2}D_T(w)/(s²√v) such that w' = w+x(F) has Σ_{ℓ_j(w')<T−s}π_j(T−ℓ_j(w')) ≤ v. (Apply F1 while the sum is > v, as in E2.) ∎

**Lemma F3 (one stage).** Let η² ≤ 1/160, σ := 80η², t > 0, 0 < ρ ≤ 1, M_t(w) := Σ{π_j: ℓ_j(w) < t} ≤ ρ. Some F ∈ X has ‖F‖ ≤ η^{−5}tρ^{1/4} and M_{(1−σ)t}(w+x(F)) ≤ ρ^{3/2}.
*Proof.* D_t(w) ≤ t²ρ. F2 with T = t, s = σt ≤ t/2, v = sρ^{3/2}: an index with ℓ_j(w') < t−s has t−ℓ_j(w') > s, so sM_{t−s}(w') ≤ v. The cost is ≤ 52t^{3/2}·t²ρ/(s²(sρ^{3/2})^{1/2}) = 52(80η²)^{−5/2}tρ^{1/4} ≤ η^{−5}tρ^{1/4}. ∎
(This is Lemma "one stage" of paper/coefficient-problem-banach, Section "Dual constants close to 1", with the level (1−80η²)t in place of (1−6η)t; there the cost is 6tρ^{1/4}.)

**Iteration.** T_r := T_0(1−σ)^r, 0 < V_0 ≤ 2^{−8}, V_{r+1} := V_r^{3/2}. If M_{T_0}(w⁰) ≤ V_0, then F3 gives F_0 = 0, F_1, F_2, … such that for w^r = w⁰+x(F_r)
 (i) M_{T_r}(w^r) ≤ V_r; (ii) ‖F_{r+1}−F_r‖ ≤ η^{−5}T_rV_r^{1/4}, so Σ_{r≥i}‖F_{r+1}−F_r‖ ≤ 2η^{−5}T_iV_i^{1/4} (as V_{r+1}^{1/4} = V_r^{1/8}V_r^{1/4} ≤ ½V_r^{1/4}); (iii) if V_r < π_j, then ℓ_j(w^r) ≥ T_r; (iv) if (3/2)^r ≥ 1+q, then V_r = V_0·V_0^{(3/2)^r−1} ≤ V_0e^{−q}.

*Proof of (1).* σ = 80η² = 320ε, τ := η^{1/2}; ε_0 is small. We may assume Σa_j² = 1. Put a'_j := ((1−τ)a_j²+τ/m)^{1/2}: a unit vector, a ≤ (1−τ)^{−1/2}a' ≤ (1+τ)a', π_j := a'_j² ≥ τ/m. Let r_0 ≥ 0 be the least integer with (3/2)^{r_0} ≥ ln(em), Λ := (1−σ)^{−r_0}.
*Start.* One correction with β_j = Λ(1+τ) for all j from w = 0: ℓ_j ≥ Λ(1+τ)−|δ_j|. For i = 1,…,24 let S_i be the set of all j with ℓ_j < Λ(1+τ−iτ/25) at this moment, and make a correction with β_j = Λ(1+τ)+ℓ_j (≤ 3Λ) on S_i, 0 elsewhere; afterwards ℓ_j ≥ Λ(1+τ)−|δ_j| on S_i. An index lies in S_{i+1} only if its last error is > Λτ/25. So π(S_1) ≤ (50η/τ)², π(S_{i+1}) ≤ (75η/τ)²π(S_i); with κ := 75η^{1/2} ≤ ½: π(S_i) ≤ κ^{2i}, S_25 = {ℓ_j < Λ}. Cost ≤ Λ(1+τ)+3ΛΣ_iκ^i ≤ Λ(1+τ+450η^{1/2}).
*Iteration* with T_0 = Λ, V_0 := κ^{50}. For small η: V_0 ≤ τ/2, V_0 ≤ 2^{−8}, and by (ii) all stages together cost ≤ 2η^{−5}ΛV_0^{1/4} = CΛη^{−5+25/4} ≤ Λη^{1/2}. By (iv) V_{r_0} ≤ V_0/m < τ/m ≤ π_j for all j; so by (iii) |x_j(F)| ≥ a'_jT_{r_0} = a'_j, with ‖F‖ ≤ Λ(1+452η^{1/2}).
*End.* Multiply F by 1+τ. r_0 ≤ 1+ln ln(em)/ln(3/2), ln(1/(1−σ)) ≤ 1.1σ for σ ≤ 0.1: Λ ≤ (1+2σ)(ln(em))^{3σ}. This is (1) with the exponent 960ε. For a compact K ⊂ B_2^m take X = span K with the gauge of K and the coordinates x_j. ∎

*Proof of (2). Step 1.* Let A_j > 0, ΣA_j² ≤ 1, z_j arbitrary; levels ℓ_j and π_j = A_j² with A in place of a. Claim: some F has ‖F‖ ≤ 10, |z_j+x_j(F)| ≥ ½A_j(ln(e/A_j))^{−3σ} for all j. Start with w = z. For i = 1,…,24: S_i := {ℓ_j < 4−(i−1)/12}, correction with β_j = 4+ℓ_j ≤ 8 on S_i. As before π(S_1) ≤ 1, π(S_{i+1}) ≤ (12·8η)²π(S_i), so π{ℓ_j < 2} ≤ (96η)^{48}, at the cost ≤ 8Σ(96η)^i ≤ 9. Iteration with T_0 = 2, V_0 := (96η)^{48}; all stages cost ≤ 4η^{−5}V_0^{1/4} = 4η^{−5}(96η)^{12} ≤ 1 for small η, so F := lim F_r exists (X is complete), ‖F‖ ≤ 10 (F contains the start).
Fix j and let i ≥ 0 be the least integer with (3/2)^i ≥ 1+4ln(1/A_j). By (iv) V_i ≤ V_0A_j⁴ < A_j² = π_j, and 2η^{−5}T_iV_i^{1/4} ≤ 2η^{−5}V_0^{1/4}T_iA_j ≤ ½T_iA_j for small η. So by (iii), (ii) and |x_j(f)| ≤ ‖f‖ the final level at j is ≥ T_i−½T_i = (1−σ)^i. Since (3/2)^i ≤ 6ln(e/A_j), (1−σ)^i ≥ (6ln(e/A_j))^{−2.72σ} ≥ ½(ln(e/A_j))^{−3σ}.
*Step 2.* γ := 6σ = 1920ε, A_j := a_j(ln(e/a_j))^{3σ}. Then a_j ≤ A_j, ΣA_j² ≤ 1. Step 1 for A_j and z_j/2 gives |z_j/2+x_j(F)| ≥ ½A_j(ln(e/A_j))^{−3σ} ≥ ½a_j; take 2F, ‖2F‖ ≤ 20. ∎

*Remarks.* (1) Order of the constants: η = 2√ε → σ = 80η² → ε_0 (finitely many conditions "η small", none depends on m, on the a_j, z_j or on X) → m, a → r_0, Λ → signs. (2) Complex scalars need no change: only |w+v|²+|w−v|² = 2|w|²+2|v|², |w±v| ≤ |w|+|v| and the concavity in (3) are used. (3) For real scalars the doubling steps of E1 also give Σ_pE‖β^p‖² ≤ CTY; the number of steps is then ≈ log₂(T/s) instead of ≈ T²/s². This changes only the cost, not the level, and the cost is harmless because the mass is very small. (4) For ε ln ln(em) ≤ 1 the bound (1) is L(K) ≤ 1+C(ε^{1/4}+ε ln ln(em)). (5) Not claimed: that a power (ln m)^{cε} is really lost by methods of this kind. For a mass ρ at the level T−s with s < 2η²T the errors (≈ η²·2Tsρ) are larger than the gain s²ρ, so stages with a smaller loss than ≈ η²T cannot be obtained from this functional; this is only a heuristic remark.

## 5. Minimal patch: Theorem E without the logarithm, with the proof of Section E (finite systems, real scalars)

If only Section E is to be kept, the following change removes the factor N+1 and ln(1/ε); nothing else changes.
> **Lemma E1′.** Lemma E1 is true with the hypothesis s ≥ 128Tη² in place of s ≥ 32(N+1)Tη².
> *Changes in the proof.* In (1): 8Tη²/s ≤ 1/16, so Σ_{U_p}π_j|δ_j| ≤ ¼2^{−p/2}Y_p, the factors are ≤ 1+2^{−p/2}/8, and E Y_p ≤ 1.54Y for all p. New (1′): Σ_pE‖β^{(p)}‖² ≤ 16TY, where β^{(p)} is the β of step p. Let g(B) = 8TB−min(B,T)² (increasing in B) and Ψ_p = Σ_{U_p}π_jg(B_j) ≥ 0. If β_j = B_j ≤ T/2, then ½g(2B_j+|δ_j|) ≤ 8TB_j+4T|δ_j|−2B_j² = g(B_j)−β_j²+4T|δ_j|. If j is overwritten, it leaves, and g(B_j) ≥ 7TB_j ≥ (7/8)β_j². So E(Ψ_{p+1} | past) ≤ Ψ_p−(7/8)‖β^{(p)}‖²+4TΣ_{U_p}π_j|δ_j|. As Ψ_0 ≤ 8TY and Σ_pEΣ_{U_p}π_j|δ_j| ≤ ¼·3.42·1.54Y ≤ 1.4Y, we get Σ_pE‖β^{(p)}‖² ≤ (8/7)(8+5.6)TY ≤ 16TY.
> In (2): the sum grows altogether by at most η²Σ_pE‖β^{(p)}‖² ≤ 16Tη²Y ≤ sY/8.
> **In the proof of Theorem E** put σ = 128η² (N = ⌈log₂(1/(2σ))⌉). In the descent (N+1)/σ ≤ Cη^{−2}ln(e/η), so the costs are ≤ CΛη²ln(e/η) ≤ Λ for small η. The result is L(K) ≤ C(ln(em))^{5σ} = C(ln(em))^{1280ε}, and L(K) ≤ 6√2 if ln(em) ≤ exp(c/ε).

## 6. Numerical tests (own code, `n141_E_audit_code/`; evidence only)

- `test_E1.py`: exact mean over all sign sequences, 1500 random states, 7 kinds of adversarial errors, s = 32(N+1)Tη² exactly, arbitrary signs of the v_j. The invariants of the sets U_p are asserted in every step. E D_T(w')−D_T(w) ≤ −0.94sY (needed −0.5), E Y_p ≤ 1.04Y (needed 2), E R ≤ 0.53 of the bound.
- `test_E1prime.py`: the same for Lemma E1′ (s = 128Tη²): ≤ −0.99sY, Σ_pE‖β‖² ≤ 5.1TY (needed 16).
- `test_F1.py`: Lemma F1, simulation (300 sign sequences per state), real scalars and complex scalars with parallel, orthogonal and random phases, 7 kinds of errors. For s = 80η²T: ≤ −0.88sY (needed −0.675), Q ≤ 1.9TY (needed 5). For s = 8η²T and 2η²T, outside the hypothesis, the functional still decreased in all cases tried.

## 7. Does it answer the question? Novelty and credit

(1) *No.* FD-Q3 asks for a bound for L(K) that depends on d(K) only. For a fixed ε > 0 the bounds in Theorems E and E⁺ tend to infinity with m. FD-Q3 (also for bodies with d(K) ≥ c_1 for one fixed c_1 < 1), N141 and N142 stay open. What changes is the size of the possible loss: a power of ln m of order ε instead of √ε, and no loss (up to a constant) as long as ln ln m ≤ c/ε.
(2) *Novelty.* Not found (web searches of 29 December 2026; Verreault's survey of plank theorems, arXiv:2203.05540; Ambrus, arXiv:2201.08823; a thesis on the coefficient problem, MIT 2021). *Credit that should be given:* the scheme (approximation ||v|−b| ≤ η|b|, successive corrections, stages with mass ρ → ρ^{3/2}) and the functional D_T with the mean over ±v are those of paper/coefficient-problem-banach (proofs of its main theorem and of Theorem 8). New in Section E are the partial corrections with random signs, i.e. the price T²−x² in place of (T+x)². Random walks that are frozen when a coordinate reaches the boundary, with E|w|² as the energy, are a known technique in discrepancy theory: N. Bansal, Constructive algorithms for discrepancy minimization, arXiv:1002.2259 (FOCS 2010); S. Lovett, R. Meka, Constructive discrepancy minimization by walking on the edges, arXiv:1203.5747. A reference is appropriate.

## 8. Text for the sheet N141, only after an independent check of Section 4

> Item (x), new version. *Dual constants close to 1.* There are absolute constants C, c, ε_0 > 0 such that for 0 < ε ≤ ε_0, every m and every compact symmetric convex K ⊂ B_2^m with d(K) ≥ 1−ε: L(K) ≤ (1+Cε^{1/4})(ln(em))^{Cε}. So L(K) is bounded by an absolute constant if ln(em) ≤ exp(c/ε). If (D) holds with the constant 1−ε for a real or complex Banach space, the Theorem holds with γ = Cε. For a fixed ε the bound tends to infinity with m.

If Section 4 is not confirmed: Theorem E as it stands (with Issues 1 and 2), or with the patch of Section 5.

## 9. Not checked

The rest of the file n142_A8_audit_hostile.md (Sections A–D, F, G); Proposition 4 and its lower bound (ln m)^{η/3} for the restricted game; the program of the author of Section E; the paper coefficient-problem-banach (only its statements and the one-stage lemma were read). No second person has read Sections 4 and 5.
Read: Section E, the summary, Section A and the first lines of Section G of the target; the sheet N141; targets/large-spaces-4 (AUDIT.md and Section 3 of audit_hostile_A.md); in paper/coefficient-problem-banach the introduction in part and the one-stage lemma. Not opened: n141_E_blind_reconstruction.md.

Finished: Wed Dec 30 12:02:00 AM PST 2026
