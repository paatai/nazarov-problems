# AUDIT — one-sided-distribution-uncertainty (P004-Q6 / P005-Q6 / N130, f and f̂ small in distribution only on ℝ_−)

Curated by Paata Ivanisvili.

## Claims under audit (constructor A, finished 2026-12-09 18:20 PT; `constructor_A.md`, 604 lines)
[proved]: Lemma R (layer-cake bound for a decreasing weight against a function small in distribution); Prop. 1.1 (any constant in form (a) must exceed 2π;
K(p) ≥ b₂(p) = 2π sin(π/p′)/(p^(1/p) p′^(1/p′)) in the Morgan form (b); (a) ⟹ (b) with K = C/2 ⟹ (c)); Prop. 1.2 (if f or f̂ vanishes on a left half-line,
(a) holds for every C > 0; log-integral); Prop. 1.3 (a nonzero f ∈ L²(ℝ_+) can have distribution majorant e^(−ψ) for |f̂| on ℝ_− iff ∫ψ/t² < ∞); Prop. 1.4
(no single-scale inequality); **Theorem M = Thm 2.1** (sharp one-sided Morgan theorem with one condition in distribution: if ∫_(−∞)^0 |f|e^(2πη|x|) ≤
C_δ e^((c_p(B)+δ)η^(p′)) — e.g. |f(x)| ≤ Ce^(−B|x|^p) for x < 0, or ∫_(−∞)^(−r)|f| ≤ Ce^(−Br^p) — and |{ξ < 0 : |f̂(ξ)| > C₀e^(−B′t^(p′))}| ≤ t for t ≥ t₀, with
B^(1/p)B′^(1/p′) > b₂(p), then f ≡ 0; all p ∈ (1,∞); b₂(p) cannot be lowered; proof: Jensen's inequality in a half-disc pulled back to the sector of opening
π/p′ adjacent to ℝ_−, plus Lemma R); Lemmas 2.2–2.3; Cor. 2.4 (roles exchanged), Cor. 2.5 (order level 1/p + 1/q < 1), Cor. 2.6 (doubly distributional
with K-localized exceptional sets, constant K·b₂(p)); Rem. 2.7 (Hardy form AA′ > 1, the Gaussian exactly critical); Prop. 3.1 (single-scale quantitative
one-sided Amrein–Berthier construction) and Example 3.3 (its modulation is not controlled by distributional data); Prop. 4.1 (exceptional sets of one side
K-localized around finitely many centres ⟹ (b) with K·b₂(p)); Prop. 4.2 ((LOC′) ⟹ (b) with K²b₂(p)); Rem. 4.3 (separated-shift multipliers impossible,
Ingham) [failed route, obstruction proved]. [heuristic] Rem. 4.4 (Gaussian-atom count suggests (LOC) with K = 1). Open: the localization lemma (LOC),
hence (a), (b), (c) in the doubly distributional case.

## Launched (18:22 PT)
- Hostile audit A (bc-0be89a39…) → `audit_hostile_A.md` (code in `code_hostile_A/`).
- Blind reconstruction A, level 1 (`blind_statements_A.md`: R1 Theorem M, R2 sharpness and lower bounds, R3 trivial case and H² characterization,
  R4 finitely many centres, R5 (LOC′), R6 Ingham obstruction; bc-c89d15ca…) → `blind_reconstruction_A.md` (code in `code_blind_A/`).
