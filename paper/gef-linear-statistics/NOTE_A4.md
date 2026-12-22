Curated by Paata Ivanisvili

# A4 recorded

22 December 2026, 04:40 PT. The statements of `targets/gef-linear-statistics-critical/constructor_A4.md` have passed both checks: hostile audit (`audit_hostile_A4.md`, all VALID) and blind reconstruction of level 1 (`blind_reconstruction_A.md`, md5 c7f7e8f8c09d05c36280c259aabcb832, all VALID, own proofs). The audited file (md5 d9232c8b0bbfb2260ee14b9376dbb5a8) was unchanged at the time of recording; now four small remarks are appended as errata (md5 9fb326fdb57bf2498f5666fcd9e4cf17). They are on the sheet N078 and in `AUDIT.md`.

## Statements that can be used in the paper as proved
Notation: p the free energy of U = log|F|−|z|²/2+γ/2, τ = 1+πs/2, A_+ = max(−Δh), κ_+ the left derivative of P at 4/A_+.

1. **Theorem 10.** p′_±(s) ≥ −C(1+log(1/(1+πs/2))) for −2/π < s < 0, C absolute.
2. **Corollary 11.** κ_+ < ∞ if and only if ∫_{Δh<−A_+/2} log(A_+/(A_++Δh)) dA < ∞. Then J(κ) = 4κ/A_+−P(4/A_+) for κ ≥ κ_+, and J′(κ) < 4/A_+ for 0 < κ < κ_+. If the integral diverges, J′(κ) < 4/A_+ for every κ > 0. Sufficient: |{−Δh ≥ A_+−x}| ≤ Cx^α for small x > 0 with some α > 0; for example −Δh real-analytic near the set where it is maximal (that this set has area 0 need not be assumed). It holds under condition (A) for bounded h: Δh ∈ L¹, A_+ = ess sup(−Δh) < ∞, ∫(Δh)_+ log(2+(Δh)_+) dA < ∞.
3. **Theorem 12.** p is continuously differentiable on (−2/π,0), and p′ is locally Lipschitz there.
4. **Corollary 13.** If |{Δh = c}| = 0 for every c > 0, then J is strictly convex on [0,κ_+). (Lower deviations: replace h by −h.)
5. **Exact value** (Proposition 3 of the reconstruction): p(s) ≥ (log 2π−γ)/π−Cτ(1+log(1/τ)) for −2/π < s < 0; with the upper bound of its Theorem 4, p(−2/π) = (log 2π−γ)/π = 0.40128…. This has the proof of the reconstruction and one independent line-by-line reading (with a numerical check of its Lemma 5); the paper audits should look at it again.

## Not proved
Differentiability of p on (0,∞); the constant in p′(s) ~ c·log(1+πs/2) as s ↓ −2/π (the upper bound p′ ≤ ½log(1+πs/2) shows only c ≥ ½ if the limit exists).

## Credits to keep
The variance inequality for functions invariant under ζ ↦ e^{iφ}ζ: Hörmander's theorem with the argument of B. Berndtsson, Math. Ann. 312 (1998), 785–792, DOI 10.1007/s002080050246, and D. Cordero-Erausquin, Math. Z. 249 (2005), 401–410, DOI 10.1007/s00209-004-0704-6. For s > 0 supermultiplicativity: F. Barthe, D. Cordero-Erausquin, Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025), 2911–2920, DOI 10.1214/24-AIHP1492. A recent parallel use for another model, optional: D. Chafaï, arXiv:2608.19358 (August 2026).
