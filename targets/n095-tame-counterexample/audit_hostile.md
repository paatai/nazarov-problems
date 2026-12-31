Curated by Paata Ivanisvili

# Hostile audit of n095_tame_counterexample/PROOF.md

**Verdict: VALID.** (A), (B) and (C) are correct as stated. No fatal point, no gap. Six cosmetic points (Section 2). Section 3 has an optional stronger form of (B), with proof: there is no rate at all, and the threshold for v_L becomes sharp.

Text: PROOF.md, md5 ebb05a419b34b85e721ac85e3fb5c433. Source: arXiv:1507.02017, Definitions 1 to 8, Theorems 1 and 3, Sections 1.4.1, 1.5.2, 2.1. Thursday 31 December 2026, 06:07 to 06:11 PT.

## 1. Checks

| step | result |
|---|---|
| Definition 1: countable set of L ≥ 1, continuous functions | (A), (B) yes; for v_L = L^{−ε} start with L = 2, because v_L < 1 |
| Normalisation K_L(x,x) = 1 (standing assumption of 1.2.1) | (A) after division by a constant, which does not change the zero set; (B) (1−v_L) + v_L = 1 |
| Definition 2, limits | (A) the scaled kernel is equal to k(u−v) for every L; (B) kernel of 2.1, and v_L → 0 |
| Definition 3, det C_{x,L} bounded below, uniformly on compact sets | (A) constant, positive because p > 0; (B) C_{x,L} = (1−v_L)·C(g_L) → (4π²/3)·Id |
| Definition 4, norms with \|α\|, \|β\| ≤ 2 | (A) at most ∫\|2πλ\|^{\|α\|+\|β\|}dρ, moments up to order 4, independent of x, L, Q; (B) spectrum in \|ν\| ≤ L, so bounded |
| Definition 5(iii), no atoms | (A) density; (B) the limit is Lebesgue measure on the cube. For fixed v there would be an atom at 0, so v_L → 0 is necessary, and it is assumed |
| Definition 6 and p. 13, one chart | yes, translations of the torus leave f_L invariant |
| (A), use of (23)(c) | right: S = U may be any non-empty bounded open set. Recomputed from (23)(a): with e^{−k} ≤ c/R < e^{1−k} the ball B_{c/R}(ke_1) has mass ≥ c′R^{−ε}, so −log P ≤ CR^ε log R |
| (A), components | Z(F) is almost surely a smooth hypersurface; so a compact component of Z(f_L) is open and closed in the rescaled Z(F), hence a component of it. The two counts agree almost surely |
| (B), Bernstein | \|∂_j g\| ≤ 2πL sup\|g\|; the step 1/(2πmL) is enough, and ⌈2πmL⌉ ≤ 7mL for mL ≥ 2 |
| (B), tail | union bound 2(7mL)^m L^{−M²/8} ≤ ½ for all L ≥ 3 if M is large (M² ≥ 32.3 is enough for m = 1, 64.6 for m = 2). P{ξ > t} ≥ e^{−t²} for t ≥ 2 is true (minimum of the quotient 1.24, at t = 2), and t ≥ 2(log 3)^{1/2} > 2 |
| (C), law of large numbers | (B): Theorem 3 with φ = 1 (1.5.2). (A): Theorem 1 |
| (C), ν > 0 | (ρ4) holds with the surface measure of a small sphere; for m = 1 with two points ±r (the transform is 2cos 2πrx) |
| (C), conclusion | L^ε log L = o(L^m), and (log L)/v_L = o(L^m) if v_L L^m/log L → ∞. At N = 0 the deviation is n_∞ > δ |

**Consistency with the sheet.** Item (28) assumes E|c_k|² ≤ g_+T^{−m} for every k. In (B) this fails exactly at k = 0, where the variance is about v_L. So there is no conflict with (28) and (30).

**Scope.** The source says only that concentration is not proved "for other ensembles considered here". The two examples of its Section 2 are not touched by the counterexample. What is refuted is the statement for all tame ensembles, that is, part (b) of the problem on the sheet if it is read in this generality; for the two examples part (b) is true by item (30).

## 2. Cosmetic points

1. (A), (C): for convex U with 0 ∉ U Theorem 1 needs stationarity (move the centre; this gives convergence in probability). For general U only the lower bound is shown, and only this is used. Better: "For convex U, N(f_L)/L^m → ν·vol(U) in probability by Theorem 1 and stationarity; for general U we use only N(f_L) ≥ κL^m."
2. (A): N(f_L) counts compact components, while Theorems 2 and 3 count all components with a cut-off. Say this once.
3. (A): (23) uses e^{iλ·x}. The density in the convention of the source is (2π)^m p(2πλ), with the same properties.
4. (A): the constants depend also on the bump ψ, which is fixed once.
5. Remark 1: for (B) take v_L = 2C_m/ω(L).
6. Remark 4: my simulation gives 0.0734 ± 0.0004, 0.0170 ± 0.0003 and 0.0039 for L = 8, 32, 128 (not 0.083, 0.015, 0.004).

## 3. Optional: a stronger form of (B) (mine, read by nobody else)

**(B′)** There are ℓ₀, L₀ < ∞ depending only on m such that for the ensemble in (B) and L ≥ L₀
P{N(f_L) ≤ ½ n_∞ L^m} ≥ ½ P{|ξ| ≥ ℓ₀((1−v_L)/v_L)^{1/2}} ≥ (1/50)·exp(−ℓ₀²/v_L).

*Proof.* Z(f_L) is the level set {g_L = ℓ} with ℓ = −ξ(v_L/(1−v_L))^{1/2}, independent of g_L. Claim: E N(g_L − ℓ) ≤ C_m(1+|ℓ|)^{m−1}e^{−ℓ²/2}L^m + C_mL^{m−1} for large L.
- m = 1: Rice's formula.
- m ≥ 2: let Γ be a component. If the coordinate x₁ has a critical point on Γ, there is a point of Γ with ∂₂g = … = ∂_mg = 0. By the Kac–Rice formula the expected number of such points is at most the first term, because ∂₁g is independent of g, of the other first derivatives and of the second derivatives at the same point. If x₁ has no critical point on Γ, then x₁: Γ → 𝕋 is a submersion of a compact manifold, hence onto. So Γ meets {x₁ = 0}, and the number of these Γ is at most the number of components of {g_L(0,·) = ℓ} on 𝕋^{m−1}. As g_L(0,·) is the trigonometric ensemble on 𝕋^{m−1}, the expectation of this number is at most C_mL^{m−1}, by induction on m.

Choose ℓ₀, then L₀, such that E N(g_L − ℓ) ≤ ¼ n_∞L^m for |ℓ| ≥ ℓ₀, L ≥ L₀. By Markov's inequality P{N(g_L − ℓ) ≤ ½ n_∞L^m} ≥ ½ for these ℓ. As ξ is independent of g_L, the first inequality follows. The second one: P{|ξ| ≥ t} ≥ e^{−t²} for t ≥ 2, and P{|ξ| ≥ 2} > 1/25. ∎

*Consequences.* (i) In (C) it is enough that v_L L^m is unbounded; the factor log L is not needed. (ii) **No rate at all:** for every η_L → 0 there are v_L → 0 with P{|N(f_L)/L^m − n_∞| ≥ ½ n_∞} ≥ η_L for all large L; take v_L = ℓ₀²/log(1/(50η_L)). (iii) For m ≥ 2 this is sharp: if v_L ≤ CL^{−m}, items (28) and (30)(b) of the sheet give concentration at the speed L^m. So for this family it holds if and only if v_L = O(L^{−m}).

*Numerical test, m = 1:* P{N(f_L) ≤ ½ n_∞L} is 0.084 and 0.076 for v = 0.3, and 0.026 and 0.022 for v = 0.2, at L = 64 and 256. So it hardly depends on L, as (B′) says.

*Sentence for the sheet, if (B′) is read by a second person:* "For tame ensembles in general this is false, and there is no rate at all: for the trigonometric ensemble plus an independent random constant of variance v_L → 0 the probability of a deviation of order L^m is at least c·exp(−C/v_L)." Until then the sentence in Remark 3 is right; I would write "plus a random constant whose variance tends to 0 slowly" instead of "plus a small random constant".
