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

## Hostile audit (bc-2ac12872…, `audit_hostile.md`), finished 2026-12-07 22:57 PT — recorded by the coordinator
No fatal error; every proof checks out. VALID: Prop A, Cor A.3, Prop D, Lemma S, Prop C, Theorem B, Cor B.2/B.6/B.7, the hypercontractivity step of Cor L_d,
Prop E, Lemma 7.4, Theorem H, Cor H.1–H.2. VALID WITH FIXES: Cor B.1, Remark B.8, Prop F, the §7.3 identity, Cor L.2 (its "consequently" clause is vacuous),
§9 M1 (includes settled cases). Theorem L and Cor L_d: valid but NOT new (follow from Cor A.3 via a nested-interval lemma giving periodic gaps — the growth
conditions are unnecessary; Theorem L is a special case of Nazarov 1993 §3.5). INVALID: Remark L.1's "[open]" label (its example k_j = 64^j lies in 64ℤ,
excluded by Cor A.3) and Remark B.3's full-projection heuristic (fails for fast skeletons). Theorem H does not need ℚ-independence under (S1).
Independence note: the auditor read the blind reconstruction only after finishing its own audit (disclosed) and checked the two shared arguments itself.
Literature: Theorems B and H appear new; Theorem L and Cor L_d known; Props A, C, F use known methods; Prop E a minor variant of Amit–Olevskii Theorem 1.

## Coordinator's verdict (2026-12-07 22:57 PT)
**VERIFIED (passed hostile audit and blind reconstruction): Theorem B (no indicator of a set of finite positive measure has spectrum in Λ + [−W, W] when
Λ ∪ (Λ + Λ) is 4W-separated; such sets can have D* = 0) and Theorem H with Corollaries H.1–H.2 (no zero divisors in H_{Λ,W}; recurrence of the support;
without ℚ-independence)** — new as far as we can tell; Theorem L / Cor L_d valid in the stronger blind form (no growth conditions) but known/known in
substance (Nazarov 1993 §3.5; periodic gaps + Benedicks). **N161 = PARTIAL in repo.** The paper must present Theorems B, H as the new content, Theorem L as
known, drop the invalid "[open]" label of Remark L.1 and the failed heuristic of Remark B.3, and apply the other fixes.

