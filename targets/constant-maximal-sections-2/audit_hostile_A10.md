Curated by Paata Ivanisvili

# Hostile audit of N110, text A10 (Theorems 43, 44, Corollary 45)

Auditor: hostile auditor no. 1 (also integrator of N110). 30 December 2026, report finished 02:27 PT.
Audited file: `n110_A10_audit_version.md` = `constructor_A10.md`, md5 a251fb03d36b06586e2c29cf3d2a0c20 (frozen 02:19 PT). Read for it: `constructor_A2.md` (Section 1, Lemmas 1 to 3, md5 of the shared copy as audited in Part I). No blind reconstruction was read.

## Verdict per claim

| Claim | Verdict |
|---|---|
| Lemma 46 | **VALID**, given Lemmas 1 to 3 of A2 |
| Theorem 43 (ρ_* ≤ liminf ≤ limsup ≤ 2ρ_* for −(1/L) log κ_L; the equivalence) | **VALID** |
| Theorem 44 (a priori bound; a solution on Q_{ρ_*} if ρ_* > 0) | **VALID** |
| Corollary 45 | **VALID** |
| Sentence for the sheet | **VALID** |

The result is an equivalence. It proves nothing new about the existence of solutions, and the text says so.

## What was checked

| Place | What I checked | Result |
|---|---|---|
| Lemma 46, constants | order: t, r → κ₀ = min(1, r−t) → c₁, N₃ (Lemma 3 with t₁ = t) → B → N₄(B,κ₀,d) → N_*; no circle | right |
| Lemma 46, Lemma 2 | L = log M_ψ is convex on [t, t+κ₀) ⊂ [t, r); the good radius t′ has its interval inside [t, t+κ₀), so t′ + K/N < r as Lemma 3 needs; N(t′) ≥ N(t) > N₃ | right |
| Lemma 46, contradiction | lower bound c₁B M(t)² = (c₁ + abs(S)t^{-2} + 1)M(t)²; upper bound c + (sup abs(ψ))² with c ≤ sup V_ψ ≤ abs(S)t^{-2}M(t)² by (1.4) with g = 1, δ = t | right, strict |
| Theorem 44 | 𝒱_φ ≡ c on {d(g) < ρ} (A2, 1.5); C depends on t, ρ, d only; the limit has sup = 1 and constant V, because convergence on Q_ρ gives convergence in C¹(S^{d−1}); diagonal sequence for ρ_j ↑ ρ_* (each φ_j is a solution on Q_{ρ′} for ρ′ ≤ ρ_j) | right |
| Theorem 43, first inequality | (1.1) of A2; p ∈ 𝒪_L; sup abs(p) ≥ ½; osc V_p ≤ 2 sup abs(V_p − V_φ) | right; for ρ_* = 0 see issue 1 |
| Theorem 43, last inequality | minimizers exist; V_p has degree ≤ 2L on great circles, so abs(V_p(z) − c) ≤ κ_L e^{2Lt(z)}; t(ge_d) ≤ d(g); the bound is ≤ 1 exactly for d(g) < r; limit function has osc V = 0 and sup = 1 | right. The factor 2 comes from deg V_p = 2L |
| Equivalence | a real-analytic function is holomorphic on some Q_ρ; ρ_* = 0 if and only if there is no nonlinear solution | right |
| Corollary 45 | finitely many L by κ_L > 0 (A2, Lemma 4); the two cases E > s/2, E ≤ s/2 | right |

## Issues

1. **Cosmetic.** First inequality for ρ_* = 0: add "If ρ_* = 0, the inequality is trivial, since 𝒪_3 ⊂ 𝒪_L gives κ_L ≤ κ_3."
2. **Cosmetic.** Remark 1: "κ_L → 0 after normalization by the mean of V_p" is meant for the quotient min osc V_p / mean V_p; write it so.

## The point that decides the validity

Lemma 46 replaces the exact equation 𝒱 = c by abs(𝒱 − c) ≤ (sup abs(ψ))² on {d(g) < r}. This is enough, because Lemma 3 of A2 is a lower bound for abs(𝒱) at one point of the shell d(g) = t′ and does not use the equation. I checked in A2 that Lemma 3 assumes only: ψ odd, holomorphic, N(t′) ≥ N₃, and (2.1).

## Relation to the source; novelty

Bonnesen's question stays open; for real-analytic bodies near the ball it is reduced (with Theorem 3 of A2) to a quantitative statement about polynomials. New as far as I can tell.
