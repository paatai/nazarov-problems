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

## Hostile audit (all claims + literature; bc-2b772682…, `audit_hostile.md`), finished 2026-12-07 09:36 PT — recorded by the coordinator
**No fatal error.** Theorem A, Proposition C, Theorems B, B′, Lemmas D2, D3, Theorem D (incl. the finite-horizon remark), Lemma T / F4: all VALID; no
fixes needed for correctness (five optional clarifications, e.g. independence of the log-likelihood terms in the Chebyshev step). Own Monte Carlo
agrees with D2's n^{1−d}/v̄ collision scaling up to n = 256.
Literature: all lower-tail bounds found for W_∞ (or uniform in n) have exponent ≤ 2 (Carmona–Hu, PTRF 124 (2002), Thm 1.5; Moreno Flores 2010;
Lygkonis–Zygouras; Junk–Nakajima, Probab. Math. Phys. 6 (2025); Hurth–Khanin–Navarro Lameda 2026, semi-discrete). New as far as we can tell:
Theorem D, Theorem B, Theorem A (infinite horizon). Partly known: Theorem B′ and the finite-horizon form of A (speed-T^{1+d} lower-tail large
deviations: Ben-Ari, AIHP 45 (2009); Cranston–Gauthier–Mountford, AAP 19 (2009)). Known: Proposition C in sharper form (Junk–Lacoin, CMP 406
(2025), Thm 2.1); Lemma T (Caravenna–Toninelli–Torri 2017, Lemma 3.3 and Prop. 3.4). NOTE corrections: Carmona–Hu Thm 1.5 verified; explicit
exp(−cu²) references exist; B′ and finite-horizon A tagged "partly known".

## Coordinator's conclusion (2026-12-07 09:36 PT)
- **N216 SOLVED in the fixed interpretation (tail probabilities on the log scale; all claims VERIFIED by hostile + blind A + blind B):** (R) holds —
  exp(−C u^{1+d}) ≤ Q(Φ > u) ≤ 2 exp(−c u^{1+d}) for large u, for d ≥ 3, ξ ∈ [a,b] non-degenerate, α_dλ < 1 (which includes small β; the lower
  bound holds for every β and non-degenerate ξ), also uniformly for Z^N; (L) and (M) are false (Q(Φ < −u) ≥ c e^{−Cu}, ⟨Z^l⟩ = ∞ for l > C — known
  in sharper form, Junk–Lacoin 2025).
- Open: density versions; the rest of the weak-disorder region beyond α_dλ < 1; ξ unbounded above.

