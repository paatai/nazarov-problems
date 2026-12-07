# AUDIT — target sqg-gradient-growth (P039-Q2, problem N165)

## Claims under audit (constructor A, finished 2026-12-07 13:24 PT; `constructor_A.md`)
- Theorem 1 (with Proposition 2.1): on 𝕋², G_𝕋(M) → ∞ (no rate) — rescaling θ = MΘ(x, Mt) gives SQG with viscosity 1/M; vanishing viscosity transfers
  inviscid gradient growth (Drivas–Elgindi–Jeong, Invent. Math. 2024, Thm 3.10).
- Theorem 2: G ≡ 1 for M ≤ m_0 ≈ 0.0608 (𝕋² and ℝ²; probably known in substance).
- Theorem 3 (+3′): explicit datum (M/2)(f(x_1) − f(x_2)), f = sin x + ¼cos 2x: d⁺/dt log‖∇θ‖_∞ at 0 = M/8 − 4/3, so G > 1 for M > 32/3 (𝕋², ℝ²).
- Proposition 6.1, Corollary 6.3: explicit transfer G_𝕋(M) ≥ K for M ≥ C S_K P_K e^{L_K} H_K²/K³; a Type-I inviscid blow-up would make G polynomial.
- ℝ²: G_ℝ → ∞ conditional on an ℝ² inviscid growth example. Lemma 6.2 (saddle mechanism) failed as stated. Missing: Lemma Q (explicit inviscid growth).
- Numerics: G(M) ≳ M/25 for the saddle datum at M = 32–96 (evidence only).

## Launched (2026-12-07 13:24 PT)
- Hostile audit (all claims + literature): bc-7c50c2b1… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: S1 = Prop. 2.1 + Thm 1, S2 = Thm 2, S3 = Thm 3, S4 = Prop. 6.1 + Cor. 6.3): bc-00bd80a8… →
  `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-00bd80a8…, `blind_reconstruction.md`), finished 2026-12-07 13:54 PT — recorded by the coordinator
From `blind_statements.md`, `NOTE.md` §§1–3 and the cited theorems only, own proofs. **S1, S2, S3 VALID; S4 VALID WITH FIXES**:
- S1 (Prop. 2.1 + Theorem 1): large M is viscosity 1/M; the viscous solutions converge to the inviscid one (L² and stronger norms on [0, S]);
  Drivas–Elgindi–Jeong Thm 3.10 (α = 1/2) gives only "singular in finite time, or L¹-gradient growth"; with the CMT blow-up criterion and the torus
  this still yields G_𝕋(M) → ∞ (no rate). **Caveat:** arXiv:2305.09582v3 (2 Dec 2026), appendix "Correction": Theorem 1.1 of the published version
  (stability of twisting under general non-autonomous perturbations) is false as stated (counterexample given); the authors state that the
  applications are unchanged and that the proof of Thm 3.10 goes through (re-proved separately). Theorem 1 therefore rests on DEJ v3's re-proof.
- S2 (Theorem 2): m_0 ≈ 0.0608 works and its constants are reproduced exactly; the blind proves the larger threshold 0.112 (0.134 with a smoother
  cut-off).
- S3 (Theorem 3): M/8 − 4/3 exact; the maximum of |∇θ_0| is at the four points x_1, x_2 ∈ {−π/6, −5π/6}; on ℝ² the cut-off must be adapted.
- S4 (Prop. 6.1, Cor. 6.3): the threshold carries a factor ‖∇Θ_0‖_∞^{−3} (C = 64/√π); the Type-I corollary needs a Hessian bound and then gives
  G ≳ M^{1/(2+c_2)}, c_2 the Type-I upper-bound constant.
Status: S1–S4 blind-verified (S4 with fixes).

## Hostile audit (all claims + literature; bc-7c50c2b1…, `audit_hostile.md`), finished 2026-12-07 14:41 PT — recorded by the coordinator
**No fatal error.** 20 claims: 17 VALID, 3 VALID WITH FIXES, 0 INVALID. Theorem 1 VALID WITH FIXES: Drivas–Elgindi–Jeong arXiv:2305.09582v3 (2 Dec
2026, unrefereed) states that the twisting theorems behind the published Thm 3.10 are false as stated and proves instead that some smooth data near
sin x_2 either blow up or satisfy ‖∇ω‖_{L¹} ≥ c_0 t; this still gives arbitrarily large gradient ratios at finite times, so Theorem 1 holds, but it now
rests on that correction, whose final topological step is only sketched — cite v3. Theorem 2 VALID WITH FIXES: m_0 = 0.060839 (§8 says 0.06085);
credit Constantin–Vicol 2012. Theorem 3 and 3′: the rate M/8 − 4/3 and the threshold 32/3 exact; the t = 0⁺ rate and five growth ratios of §7
reproduced. Literature: no lower bound G > 1 found anywhere; Lemma 2.3 is Wu 1997, Thm 2.3; Theorem 2 known in substance; Theorem 1, Theorems 3/3′
and Proposition 6.1 / Corollary 6.3 new as far as we can tell (closest known: Guo–Luo's H¹ norm inflation for critical SQG).

## Coordinator's conclusion (2026-12-07 14:41 PT)
- **VERIFIED (hostile + blind):** Theorem 3 (and 3′ with the adapted cut-off) — unconditional, exact: G_𝕋(M) > 1 and G_ℝ(M) > 1 for M > 32/3, the first
  lower bound G > 1 as far as we can tell; Theorem 2 — G ≡ 1 for M ≤ 0.060839 (blind: up to 0.112; known in substance, Constantin–Vicol 2012);
  Proposition 6.1 (with the blind's fixes: a factor ‖∇Θ_0‖_∞^{−3}, C = 64/√π) and Corollary 6.3 (a Type-I inviscid blow-up with a Hessian bound
  would give G ≳ M^{1/(2+c_2)}).
- **Theorem 1 (G_𝕋(M) → ∞, no rate): VERIFIED as an implication, CONDITIONAL on the corrected Drivas–Elgindi–Jeong theorem (arXiv v3, unrefereed,
  final topological step sketched).**
- **N165: PARTIAL** — open: the true growth of G (any explicit rate; Lemma Q), and G_ℝ → ∞.

