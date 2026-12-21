Curated by Paata Ivanisvili

# AUDIT — target `local-asymmetry-sharp` (N081 and N083(a); fourteenth pass, analytic functions and evolution questions)

Origin: `targets/FOURTEENTH_PASS_BRIEF.md`; the constructor (own choice within its area) chose N081 at 12:58 PT.

## Constructor A (bc-b9112bfb; delivered 13:26 PT)
`constructor_A.md` md5 9eef120d2e0b8f190ec599116855df35, 445 lines; `code_A/check_similarity.py` (evidence only).

**STATUS: PROVED** (constructor), complete answers to N081 and to question (a) of N083.

**Theorems.**
- **Theorem 2** (Schrödinger form): ΔF + qF = 0 in the unit disc, ‖q‖_∞ ≤ 1/8, F(0) = 0 ⇒ Area{|z| < 1/4, F > 0} ≥ c/log(3 + β), β the doubling
  exponent; NPS Theorem 3.2 without (log log)^{−1/2}.
- **Theorem 3** (N081): on every closed C^∞ surface ratio(f, D) ≥ a/log λ for every λ ≥ 3 and every disc D with {f > 0} ∩ ½D ≠ ∅.
- **Theorem 4**: for λ ≥ λ_0(g) and radius R ≥ λ^{−1/2}, ratio ≥ (b/log λ)(1 + log min(R√λ, log λ)).
- **Corollary 5** (N083(a)): a ratio ≤ C/log λ_i forces r_i = O(λ_i^{−1/2}); on 𝕊² the admissible sequences of radii are exactly those with
  sup r_i√λ_i < ∞ (with the verified item (D) of the N083 sheet).

**Method.** F = φu; g = φu + iv/φ satisfies ∂̄g = (∂̄ log φ)ḡ; similarity principle g = e^sG with |s| ≤ 1/2, G holomorphic, G(0) = 0; F > 0 where |arg G| < π/3;
sector theorem of Nazarov–Sodin (2004). Theorem 4: growth of the doubling exponent along chains of zeros, and counting of cells at all scales.

**Launched 13:38 PT:** hostile audit A (bc-8e7c34ae), blind A at level 1 (bc-91f96be2; claims A1–A5 in `blind_statements_A.md`), both due 14:55 PT.
