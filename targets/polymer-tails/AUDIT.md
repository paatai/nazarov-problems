# AUDIT — target polymer-tails (P131-Q3, problem N216)

## Claims under audit (constructor A, finished 2026-12-07 09:05 PT; `constructor_A.md`)
- Theorem A: Q(Φ > u) ≥ ½ exp(−C_A u^{1+d}) (any β with c(β) < ∞, ξ non-degenerate).
- Theorem D: Q(Φ > u) ≤ 2 exp(−c_D u^{1+d}) (d ≥ 3, ξ ∈ [a,b], α_dλ < 1; also Z^N uniformly in N) — via spreading, a decaying outward drift,
  collision Lemmas D2, D3, a change of measure and Talagrand's inequality. A + D: the right-tail exponent 1 + d conjectured by HKLN, in this regime.
- Proposition C: Q(Φ < −u) ≥ c e^{−Cu}, ⟨Z^l⟩ = ∞ for l > C ⇒ (L), (M) false (known in sharper form: Junk–Lacoin 2025).
- Theorems B, B′ (warm-up / finite horizon; superseded by D).

## Launched (2026-12-07 09:05 PT)
- Hostile audit (all claims + literature, esp. Junk's work on lower tails of W): bc-2b772682… → `audit_hostile.md`.
- Blind reconstruction A, level 1 (`blind_statements_A.md`: A1 = Thm A, A2 = Prop. C): bc-b2c8ab1d… → `blind_reconstruction_A.md`.
- Blind reconstruction B, level 1 (`blind_statements_B.md`: B1 = Thm B, B2 = Thm D): bc-481a60ee… → `blind_reconstruction_B.md`.

## Blind reconstruction A, level 1 (bc-b2c8ab1d…, `blind_reconstruction_A.md`), finished 2026-12-07 09:19 PT — recorded by the coordinator
From `blind_statements_A.md` only, own proofs:
- **A1 (Theorem A) VALID**: paths from the origin stay in the cone {(x,j) : 0 ≤ j < L, |x|₁ ≤ j} (≤ 2^d L^{d+1} sites); making every weight there ≤ e^{−δ}
  costs p₋^{|K_L|}, after which every path pays e^{−δL}; the partition function restarted at time L has mean 1 and is independent of the cone, so
  Markov bounds it by 2 with probability ≥ ½; L ≈ u/δ. No weak-disorder or compact-support assumption, any dimension.
- **A2 (Proposition C) VALID**: a favourable tube of fixed radius and length ≈ u (cost e^{−O(u)}); an exact eigenfunction ∏cos(πx_i/(2r+2)) shows
  the walk stays in the tube with probability ≥ e^{−κn/2}; weak disorder keeps the downstream partition functions bounded below with probability
  ≥ ½. Literature: A2 follows from Junk–Lacoin 2025 (Theorem 2.1, sharper) provided p* < ∞, which they state without a proof the reconstructor
  could find; the tube argument supplies one.

## Blind reconstruction B, level 1 (bc-481a60ee…, `blind_reconstruction_B.md`), finished 2026-12-07 09:29 PT — recorded by the coordinator
From `blind_statements_B.md` only, own proofs. **B1 (Theorem B) VALID, B2 (Theorem D) VALID.** Common core: Talagrand's inequality for the convex
function ln Z̃ with the bad sublevel set as reference set; the gradient measured on a good set from Paley–Zygmund; variance proxy E[N(1+λ)^N] (N =
collisions of two independent copies), bounded by E[N] via a binomial expansion under λα_d < 1. B1: worst-case spreading to a uniform point within
distance r ≍ u (cost ≍ u), then free walk; proxy ≍ r^{2−d} ⇒ exp(−cu^d). B2: the same spreading, then a small random drift η(1 + s/r)^{−θ},
θ ∈ (½, 1 − 1/d), mixed over directions; its cost (≍ u) paid by a change of measure on paths with likelihood ratio bounded forever; proxy ≍ r^{1−d}
⇒ exp(−cu^{1+d}) uniformly in N. Monte Carlo agrees (evidence).

