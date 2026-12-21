# AUDIT — target `plane-wave-level` (problem N225, the random plane wave at levels ℓ ≠ 0)

Curated by Paata Ivanisvili.

## Constructor A (2026-12-21 05:44 PT)
`constructor_A.md` (md5 2900714b…, 1030 lines) and `code_A/` (obstruction.py, euler_check.py, islands_sim.py, with outputs),
by bc-38dbfcfa. The proof transplants the verified nodal argument of `targets/plane-wave-variance/` (fix M1) to a level ℓ.

**Setting:** F is the random plane wave on ℝ², with E F(x)F(y) = J_0(|x − y|), and ℓ is a fixed level. The counts are:
- N_ℓ(R): components of {F = ℓ} contained in D(R);
- N^<_ℓ(R) ("pits"): bounded components V of {F < ℓ} with V̄ ⊂ D(R);
- N^>_ℓ(R) ("islands"): bounded components U of {F > ℓ} with Ū ⊂ D(R).

By F ↦ −F, islands at ℓ correspond to pits at −ℓ.

**Claims (all tagged "proved — audit pending" unless noted):**
- **Theorem A (pits, ℓ ≥ 0):** for every m ≥ 3, P(|N^<_ℓ(R) − m^<_R| > εR²) ≤ C exp(−cε^{3+6/m}R/log⁵(e/ε)), and
  Var N^<_ℓ(R) ≤ C_γR^{10/3+γ}. Equivalently, the same holds for the excursion count N_ES(·, ℓ) at every ℓ ≤ 0, for discs,
  convex windows, boxes and rectangles.
  - Pits at ℓ ≥ 0 have area ≥ πj_{0,1}² (Faber–Krahn on the (−) side).
  - Lemma 2 of the nodal proof holds one-sidedly (Lemma 2^±).
- **Corollary A′:** for ℓ < 0 and a rectangle D, cR³ ≤ Var N_ES(RD, ℓ) ≤ C_γR^{10/3+γ}. The lower bound is BMM22's.
- **Theorem C (variance at every level):** Var N_ℓ(R) + Var N^>_ℓ(R) + Var N^<_ℓ(R) ≤ C_γR^{10/3+γ} for every ℓ ∈ ℝ. The route:
  - Lemma E (topology): N^> − N^< = χ(E_R) − P_R, where E_R = {F ≥ ℓ} ∩ D̄(R) and P_R counts the components meeting ∂D(R);
    the holes of the components of E_R are exactly the pits.
  - Lemma MF: the Morse formula χ(E_R) = χ_int + χ_∂.
  - Lemma K: Var χ_int ≤ CR³, by Kac–Rice with marks; near-diagonal pairs use only Muirhead's second moment.
  - Lemma ∂: E χ_∂² + E P_R² ≤ CR².
  - Theorem A for the pits.
- **Corollary C′:** the same bound for BMM's N_ES and N_LS on boxes and rectangles at every level, with BMM22's R³ lower bounds
  at their levels (N_ES: ℓ ∈ (−∞,0) ∪ (0,0.87) ∪ [1,∞); N_LS: |ℓ| ≥ 1).
- **Theorem D (lower tail of N_ℓ, ℓ ≥ 0):** P(N_ℓ(R) < m_R − εR²) + P(N^>_ℓ(R) < m^>_R − εR²) ≤ C exp(−cε⁸R/log⁴(e/ε)).
  - The upper tail is bounded by the same quantity plus 2P(S_{ε/64}(R) > εR²/2), where S_t(R) counts the local maxima in D(R)
    with values in (ℓ, ℓ + t). Lemma U_0 gives E S_t(R) ≤ 0.2tR².
  - Method: a height-weighted island count, using height persistence (Lemma H) and the multiplicity of tall islands
    (Lemma M^H).
- **Proposition O (obstruction) [proved]:** explicit Bessel functions in the Cameron–Martin space with sup|u_n| ≤ 1.1c and
  s_A ≥ 0.6c but at least n/17 − 2 islands in D(z, 2). So no cell-wise bound in terms of (sup|u|, s_A) exists on the island
  side. Checked numerically.
- **Proposition R:** (a) for N_ℓ with exponent p > 3 is equivalent to the same concentration for χ_int.

**Conditional or open:**
- Theorem B gives (a) for N_ℓ, conditional on the anti-clustering Lemma M_ℓ.
- Lemma χ (concentration of χ_int at speed R) and Lemma U (upper deviations of shallow maxima) are open.

**Literature, by the constructor:**
- Priya's Theorem 1.6 covers the nodal count only.
- BMM25 gives R^{7/2} at every level for ES and LS on boxes.
- BMM22 gives R³ lower bounds at ℓ ≠ 0.
- The other concentration results exclude the random plane wave or are vacuous for it.
- Nothing better than R^{7/2}, and no concentration at speed R, at ℓ ≠ 0 was found.

**Numerics** (evidence only):
- `obstruction.py`: ALL OK.
- `euler_check.py`: the identities of Lemmas E and MF are exact in 60/60 samples.
- `islands_sim.py`: no unit cell holds two island maxima.

**Next:** a hostile audit (`audit_hostile_A.md`) and a blind reconstruction A from the statements-only brief
`blind_statements_A.md` (claims L1–L6).

## Hostile audit A (bc-9fd207ed; final 2026-12-21 06:25 PT)
`audit_hostile_A.md` (md5 be96bc14…, 505 lines) and `code_audit_A/` (check_bessel_box.py and its output). It audited
`constructor_A.md` (md5 2900714b…, 1030 lines), unchanged.

**Verdicts:** no fatal error and no mathematical must-fix. Numbers are ledger numbers.
- Theorem C (#19): VALID. The chain behind it:
  - Lemma T, Lemma E (Alexander duality; N^> counts the components that miss ∂D(R)), Lemma MF, Proposition R and the §6.5
    assembly, for ℓ ≥ 0 and ℓ < 0: VALID.
  - Lemma K (#17): VALID on the mathematics, but needs F1. Muirhead's conditions were checked in the source; the C² smoothness of Φ,
    the linear term and the R³ remainder all hold.
  - Lemmas ∂ and ∂′ (#18): VALID WITH FIXES (R3).
  - Remark C.2 and Corollary C′ (#20): VALID WITH FIXES (R1).
- Theorem A (#12): VALID.
  - Checked: the P3^− test function is in H¹_0; Lemma 2^± is measurable; Lemmas G_ℓ, 3′_−, B_−, 5′_ℓ, 7′_−, 8′_ℓ and 9′_ℓ,
    Proposition 11′_−, the concentration step and A(b) all hold.
  - Corollary A′: VALID. BMM22's lower bound was confirmed: open rectangles, matching levels and normalisation.
  - Remarks A.1–A.3 (#13): VALID WITH FIXES (R2).
- Theorem D(i)–(iii) (#32–34): VALID. Checked: Lemma U₀ (Monte Carlo sup ≈ 0.100 against the claimed 0.2), Lemma H (the
  retraction), M^H, (∗), the losses T0/T1/L1a/L1b/L2/L3, measurability of Ñ, the one-sided Lévy step, the exponents and the
  median comparisons.
- Proposition O (#7): VALID WITH FIXES (R4); all Bessel margins were recomputed.
- Proposition S (#22): VALID.
- Theorem B (#25): the conditional statement and the reduction are correctly stated.
- #26 and #30: VALID. #28–29 are numerical and consistent. #23, #24, #27 and #35 are correctly labelled open or failed.

**Fixes:**
- F1 (attribution, must-fix): cite Di Bernardino–Shevchenko–Todino, arXiv:2406.01725 (ALEA 23 (2026)), in §2.5, at Lemma K
  and at Remark C.2.
  - Their φ(f,T,u) is χ_int, and their variance proposition gives (2N)^{−3}Var φ(f,[−N,N]²,u) → c₀φ(u)²u²(u²−1)² for every u.
  - So Lemma K for squares is in print; the constructor's Lemma K is an independent proof for discs. No theorem changes.
- R1: the Fourier bound in Remark C.2 is C R²·min·min, not C R·…; the conclusion stands.
- R2: the boundary layer in Remark A.2(3) is RD ∖ (R − (1+L)/r_D)D.
- R3: write +|ℓ| for ℓ < 0 in Lemmas ∂ and ∂′.
- R4: Proposition O, Consequence 1 proves "no Φ bounded on {sup ≤ 1.2c, s_A ≥ 0.5c}", not "no function Φ".
- R5: cosmetic.

**Literature:** the readings of Priya, BMM25 and BMM22 were confirmed in the sources. Forward-citation and keyword searches found
nothing better than R^{7/2} and no speed-R concentration of component counts at ℓ ≠ 0. Novelty: Theorems A, C, D and Corollaries
A′, C′ are NEW AS FAR AS WE CAN TELL; Lemma K's ingredient is DST24 for squares (F1).

**Not checked:** the AT/AW book texts verbatim, DST24's proofs, and a re-run of code_A.

**Next:** F1 and R1–R5 were sent to the constructor (bc-38dbfcfa) before 06:27 PT for version 2; the auditor will confirm it.
The verdict waits for blind A (bc-4ac6b6fb, running).
