Curated by Paata Ivanisvili

# Blind reconstruction N141 (E)

Started 29 December 2026, 23:45 PT. Level 1: read were the statement file (md5 5da797463fcfbbc1e954a97543915517) and the sheet of N141 (item (x) and its proof); nothing else on this theorem.

| Statement | Verdict |
|---|---|
| Theorem E, L(K) ≤ C(ln(em))^{Cε ln(1/ε)} | **PROVED**, in a stronger form: L(K) ≤ C(ln(em))^{Cε} |
| "In particular": L(K) ≤ C′ if ln(em) ≤ exp(c/(ε ln(1/ε))) | **PROVED**, even if ln(em) ≤ exp(c/ε) |

**Theorem.** There are absolute constants C, ε_0 > 0 such that L(K) ≤ C(ln(em))^{Cε} for 0 < ε ≤ ε_0, all m, and all compact symmetric convex K in the Euclidean unit ball of ℝ^m with d(K) ≥ 1−ε.
(As ln(em) ≥ 1 and ε ≤ ε ln(1/ε) for ε ≤ 1/e, this contains Theorem E.)

**Idea.** In the proof of (x) on the sheet only the coordinates below the level t are corrected; the errors of the correction can hit all coordinates between t and T, and this costs √ε in the level at every stage. Here *all* coordinates below p = T−16ε are moved, those that are only a little too small by the small amount h_j = p−x_j. The sign of the move is unknown, but the size is known up to a small error, and the potential is strictly concave below p. So the mean over the two signs decreases for each of these coordinates. The potential is convex only in the short interval (p,T) of length 16ε, and one stage costs only about ε in the level.

## 1. Notation and the first step

|·| is the Euclidean norm, ‖·‖_K the norm with unit ball K (‖w‖_K ≤ r means w ∈ rK). Fix a with a_j > 0, |a| = 1. For v ∈ ℝ^m put x_j = |v_j|/a_j, and let 𝓜_s(v) be the sum of a_j² over all j with x_j < s.

**Step 0** (as in the proof of (x)). *For every b ∈ ℝ^m, b_j ≥ 0, there is w ∈ |b|K with Σ_j(|w_j|−b_j)² ≤ 2ε|b|².* Let |b| = 1. By continuity d(K) ≥ 1−ε gives v ∈ K with Σb_j|v_j| ≥ 1−ε also if some b_j vanish; since |v| ≤ 1, the sum is ≤ 2−2(1−ε).

## 2. The potential

Let 0 < ε ≤ 1/32, 17ε < T ≤ 1, p = T−16ε, and for x ≥ 0
 f(x) = 0 (x ≥ T), f(x) = (T−x)²/(2ε) (p ≤ x ≤ T), f(x) = 128ε + 16(p−x) − 8(p−x)² (0 ≤ x ≤ p).
f is continuously differentiable on [0,∞): at p both formulas give the value 128ε and the derivative −16. As p ≤ 1, f′ ≤ 0. Further f(0) ≤ 128ε+8 ≤ 12.

**(F1)** f(|x+h|)+f(|x−h|) ≤ 2f(|x|)+h²/ε for all x, h ∈ ℝ. *Proof.* The function f(|x|)−x²/(2ε) is concave on ℝ: its second derivative is −16−1/ε, 0, −1/ε for |x| in (0,p), (p,T), (T,∞), its derivative is continuous for x ≠ 0, and at 0 it jumps from −f′(0) ≥ 0 to f′(0) ≤ 0. ∎

**(F2)** Let 0 ≤ x < p, h = p−x, h′ ≥ 0, η = h′−h. Then
 ½[f(|x+h′|)+f(|x−h′|)] ≤ f(x) − 4h² + (1/(2ε)+16)η².
*Proof.* Let g(y) = 128ε+16(p−y)−8(p−y)² for y ∈ ℝ, a parabola with g″ = −16 and the axis y = p−1 ≤ 0. We have f(|y|) ≤ g(y)+½(1/ε+16)((|y|−p)_+)² for all y. For 0 ≤ y ≤ p there is equality. For y > p the function f−g vanishes at p with its derivative, and its second derivative is ≤ 1/ε+16. For y < 0 use g(|y|) ≤ g(y), which holds because y is not farther from the axis p−1 than |y|. Now g(x+h′)+g(x−h′) = 2g(x)−16h′² and g(x) = f(x). Moreover (|x+h′|−p)_+ = (h′−h)_+, and |x−h′| > p is possible only if h′ > x+p, and then |x−h′|−p = h′−x−p ≤ h′−h. So the left side of (F2) is at most f(x)−8h′²+½(1/ε+16)η². Finally h′² = (h+η)² ≥ ½h²−η². ∎

## 3. One stage

**Lemma.** Let d(K) ≥ 1−ε, 0 < ε ≤ 1/32, 17ε < T ≤ 1, p = T−16ε, 0 < V ≤ 1 and 𝓜_T(v) ≤ V. Then there is v′ with ‖v′−v‖_K ≤ 6V^{1/4} and 𝓜_{p−s}(v′) ≤ V^{3/2}/s² for all s ∈ (0,p).

*Proof.* Let Φ(v) = Σ_ja_j²f(x_j) and E(v) = Σ_{j: x_j<p}a_j²(p−x_j)². So Φ(v) ≤ f(0)𝓜_T(v) ≤ 12V.
*One step.* Let h_j = (p−x_j)_+, b_j = a_jh_j, so that |b|² = E := E(v). Let w be the vector of Step 0 for this b, h′_j = |w_j|/a_j and η_j = h′_j−h_j. Then ‖w‖_K ≤ E^{1/2} and Σa_j²η_j² ≤ 2εE. For each j the numbers |v_j+w_j|/a_j and |v_j−w_j|/a_j are, in some order, |x_j+h′_j| and |x_j−h′_j|. If x_j < p, we use (F2). If x_j ≥ p, then h_j = 0, h′_j = |η_j|, and (F1) gives ½[f(|x_j+h′_j|)+f(|x_j−h′_j|)] ≤ f(x_j)+η_j²/(2ε). Summation with the weights a_j²:
 ½[Φ(v+w)+Φ(v−w)] ≤ Φ(v) − 4E + (1/(2ε)+16)·2εE = Φ(v) − 3E + 32εE ≤ Φ(v) − 2E.
So for one of the two signs Φ(v±w) ≤ Φ(v)−2E. We replace v by this vector.
*Repetition.* We repeat the step as long as E(v) > V^{3/2}. Let E_1, E_2, … be the values of E before these steps. As Φ ≥ 0, ΣE_i ≤ 6V. So there are at most 6V^{−1/2} steps, and by the Cauchy–Schwarz inequality the total change has the norm ‖v′−v‖_K ≤ ΣE_i^{1/2} ≤ (6V^{−1/2}·6V)^{1/2} = 6V^{1/4}. At the end E(v′) ≤ V^{3/2}. If x_j < p−s, then (p−x_j)² > s²; so s²𝓜_{p−s}(v′) ≤ E(v′). ∎

## 4. Proof of the theorem

Let ε ≤ ε_0 := 2^{−60}.
**4.1. The weights.** Let a* have the coordinates max(a_j, m^{−1/2}); |a*|² ≤ 2. If the normalized vector a*/|a*| is dominated by the moduli of some v ∈ λK, then a is dominated by those of 2^{1/2}v. So we may assume a_j² ≥ 1/(2m) for all j and lose at most the factor 2^{1/2}. Then
 (4.1) 𝓜_s(v) < 1/(2m) implies |v_j| ≥ sa_j for all j.

**4.2. The start.** Step 0 with b = a gives v_0 ∈ K with Σ(|v_{0,j}|−a_j)² ≤ 2ε, so 𝓜_{3/4}(v_0) ≤ 32ε =: V_0 ≤ 2^{−55}. We use the Lemma ten times with s = 1/64: from T to T−16ε−1/64. As V^{3/2}/s² = 2^{12}V^{3/2} ≤ V^{5/4} for V ≤ 2^{−48}, the bounds are V_k = V_0^{(5/4)^k}. All levels are ≥ 3/4−10(1/64+16ε) ≥ 1/2. Since (5/4)^{10} > 9.3 and 32ε ≤ ε^{11/12} for ε ≤ 2^{−60}, V_{10} ≤ ε^{(11/12)·9.3} ≤ ε^8. The norms of the changes add up to at most 6Σ_kV_k^{1/4} ≤ 1. So we have v_1 ∈ 2K with 𝓜_{1/2}(v_1) ≤ ε^8.

**4.3. The iteration.** Let z_0 = 2v_1, W_i = ε^{8(5/4)^i}. Then ‖z_0‖_K ≤ 4 and 𝓜_1(z_0) ≤ W_0. Suppose that 𝓜_1(z_i) ≤ W_i. The Lemma with T = 1, s = ε gives y with ‖y−z_i‖_K ≤ 6W_i^{1/4} and 𝓜_{1−17ε}(y) ≤ ε^{−2}W_i^{3/2} ≤ W_i^{5/4} = W_{i+1}, because W_i ≤ ε^8. Let z_{i+1} = y/(1−17ε). Then 𝓜_1(z_{i+1}) ≤ W_{i+1} and ‖z_{i+1}‖_K ≤ (‖z_i‖_K+6W_i^{1/4})/(1−17ε). Hence
 ‖z_i‖_K ≤ (1−17ε)^{−i}(4+6Σ_lW_l^{1/4}) ≤ 5(1−17ε)^{−i} ≤ 5e^{34εi}.
Let J ≥ 0 be the smallest integer with 8(5/4)^J ln(1/ε) > ln(2m). Then 𝓜_1(z_J) < 1/(2m), and by (4.1) |z_{J,j}| ≥ a_j for all j. If J ≥ 1, then (5/4)^{J−1} ≤ ln(2m)/(8ln(1/ε)) ≤ ln(em), so J ≤ 1+ln ln(em)/ln(5/4). In all cases
 L(K) ≤ 2^{1/2}·5·e^{34ε}(ln(em))^{34ε/ln(5/4)} ≤ 8(ln(em))^{153ε}. ∎

**4.4. The second statement.** If ln(em) ≤ exp(c/ε), then L(K) ≤ 8e^{153c}. In particular this holds if ln(em) ≤ exp(c/(ε ln(1/ε))), since ln(1/ε) ≥ 1. ∎

## 5. Remarks and checks

1. *Where the factor ln(1/ε) disappears.* One stage lowers the level by 17ε, for every V ≤ ε⁸. The smallness V ≤ ε⁸ is needed only once, at the beginning; it costs ten stages with s = 1/64, that is, a constant factor in the level.
2. *Points that decide the validity.* (F2): the move of size h = p−x is known up to η, and ½c_1h² (here c_1 = 16) must beat the error (1/(2ε))·2εE; this fixes the length 16ε of the convex interval, because f′ has to change from −16 to 0 with f″ ≤ 1/ε. The sign of w_j plays no role, because only the unordered pair |v_j ± w_j| enters.
3. *Relation to the level game* (Proposition 4 of the statements A8, which I reconstructed before): there the solver may only reset coordinates, and the lower bound has an exponent of order η ~ √ε. The small moves of known size used here are not moves of that game. So there is no contradiction.
4. *Numerical check (no part of the proof).* (F1) and (F2) were tested at more than 10⁶ points for ε from 10⁻⁵ to 1/32; the inequality for one step was tested for 3000 random states with errors concentrated just above p and near T, where f is convex: no violation.
5. *Not checked:* novelty; whether the exponent Cε is of the right order. For fixed ε the bound still tends to infinity with m.

Finished 30 December 2026, 00:16 PT.
