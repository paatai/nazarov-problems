# AUDIT — density-zero-spectrum (N161, P113-Q1)

## Constructor A (bc-20cd9989…, `constructor_A.md`, finished 2026-12-07 21:59 PT) — claims under audit
Main question open. Claimed negative partial results: Theorem B (no indicator with spectrum in Λ + [−W, W] when Λ ∪ (Λ + Λ) is 4W-separated; such sets can
have D* = 0); Theorem L (no function at all with spectrum in {0, ±k_j} + [−W, W] for fast lacunary k_j, (L1)–(L2)); Corollary L_d (bounded total degree;
hypercontractivity); Theorem H (no zero divisors in H_{Λ,W}; support recurrent); Propositions A, C, D, E, F; Corollary L.2 (examples on Riesz skeletons
need unbounded local kurtosis). Open: general F on Riesz skeletons of unbounded total degree.

## Launched (2026-12-07 21:59 PT)
- Hostile audit (every claim + literature): bc-2ac12872… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: D1 = Theorem B, D2 = Theorem L, D3 = Corollary L_d, D4 = Theorem H + Cor. H.1): bc-a3229914… →
  `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-a3229914…, `blind_reconstruction.md`), finished 2026-12-07 22:41 PT — recorded by the coordinator
Own proofs; no Turán-type inequality used. D1 VALID (separation splits 1_S = 1_S² into exact block equations; lifted to a compact group the amplitudes trace
a Lipschitz path of indicators, which is constant, so the amplitudes vanish; (S1)–(S2) skeletons satisfy the hypothesis and have density zero). D2 VALID and
(L2) NOT needed (nested intervals give a period P at which Q has periodic gaps; Benedicks' periodization argument forces F = 0). D3 VALID, growth condition
not needed (same argument). D4 VALID, ℚ-independence not needed (block equations + Kolmogorov 0–1 law on 𝕋^ℕ + analyticity of the amplitudes). By-product:
skeletons growing fast enough cannot carry any example. Numerics pass.
Coordinator's note: the blind proofs give stronger statements (D2–D4 without the growth / independence hypotheses) by simpler arguments (Benedicks); the
paper should present the strongest verified forms, and novelty must be judged with this in mind (hostile audit pending).

