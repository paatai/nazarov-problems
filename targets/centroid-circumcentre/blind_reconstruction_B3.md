Curated by Paata Ivanisvili

# Blind reconstruction B3: centroid and circumcentre, all convex bodies (Theorem 10 of `blind_statements_A3.md`)

**FIRST VERSION (not final), Tuesday 22 December 2026.** Level 1 so far: only `blind_statements_A3.md` (md5 3ee21e0bba592671a0ebd35cb7a62baf) and `blind_statements_A.md` (md5 6db7d333b80d4f7e52764ce3dd5b26fb) were opened. No hints, no other file of the folder.

## 1. Verdict so far

| Claim | State |
|---|---|
| \|g−o\| < c_d R for all convex bodies, d ≥ 3 | not finished; reduced to one pointwise inequality for a vector field on a half disc (Section 2, proved for every d). Numerically this inequality is solvable for d = 3 down to c_3 (0.59722 with polynomials of degree 9; c_3 = 0.59708). No sign of a counterexample. |
| c_d cannot be lowered | contained in Theorem 3 of `blind_statements_A.md`, used as a black box |

## 2. Reduction (proved)

Notation: B unit ball, o = 0, R = 1, v a unit vector, t = ⟨x,v⟩, x = tv + ρu with u ⊥ v, |u| = 1. h = (d+1)γ/d. If a contact set P = {p_j} and weights λ_j > 0 with Σλ_j = 1, Σλ_jp_j = 0 are given, put S = Σλ_j p_j⊗p_j. Then S ≥ 0, tr S = 1.

**Lemma 1.** S maps B into conv P.
*Proof.* For |ξ| ≤ 1 the numbers λ_j(1+⟨ξ,p_j⟩) are ≥ 0 and have sum 1, and Σ_jλ_j(1+⟨ξ,p_j⟩)p_j = Sξ. ∎

**Proposition 2.** Let ψ: B → ℝ^d be Lipschitz, and put η = (d−1)ψ + (x·∇)ψ and
 𝒩 = ½(Dψ + Dψ^T) + ((h−t)/(d+1)) I.
If 𝒩(x) ≥ |η(x)| I for almost every x ∈ B, then ∫_K(t−γ)dx ≤ 0 for every convex body K with circumball B; that is, ⟨g(K),v⟩ ≤ γ.
*Proof.* Let W = Sη − νx with ν = tr(S𝒩). As distributions div(Sη) = tr(S Dη) = tr(S(d + x·∇)Dψ), because D((x·∇)ψ) = Dψ + (x·∇)Dψ, and div(νx) = (d + x·∇)ν = tr(S(d+x·∇)Dψ) + (d+x·∇)(h−t)/(d+1) = tr(S(d+x·∇)Dψ) + γ − t. So div W = t − γ. By hypothesis ν ≥ |η|, so W(x) = ν(y−x) with y = Sη/ν ∈ conv P ⊂ K (Lemma 1; W = 0 if ν = 0). Let j be the gauge of K with respect to an interior point and χ = min(1,(1−j)_+/ε). In the layer 1−ε < j < 1 convexity gives ⟨∇j, y−x⟩ ≤ j(y)−j(x) ≤ ε, so ⟨∇χ,W⟩ ≥ −ν, and the layer has measure O(ε). Hence ∫χ(t−γ)dx = −∫⟨∇χ,W⟩dx ≤ O(ε), and ε → 0. ∎

The field ψ does not depend on K, on P or on the heights ⟨p_j,v⟩. If ψ = ψ_1(ρ,t)u + ψ_2(ρ,t)v, the hypothesis is an inequality on the half disc {t²+ρ² ≤ 1, ρ ≥ 0}.

So |g−o| ≤ c_d R follows if there is such a field for γ = c_d.

## 3. What an exact field has to satisfy

(see the final version)

## 4. Computations

`code_blind_B3/` (to be completed).
