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

## Constructor A, version 2 (bc-38dbfcfa; 2026-12-21 06:32 PT)
`constructor_A.md` md5 1f55fd59…, 1052 lines. Version 1 is commit 867f83aa (md5 2900714b…); the diff is 44 insertions and 22
deletions, in this file only. A changelog sits at the top. By the constructor's account it applies F1 and R1–R5 and nothing else;
no theorem, tag or proof step changed.
- F1: DST24 is cited in §2.5, at Lemma K and in Remark C.2. It is stated that Lemma K for squares is in print and that the file's
  Lemma K is an independent proof for discs.
- R1: the bound in Remark C.2 is now C R²·min·min.
- R2: the boundary layer in Remark A.2(3) is corrected.
- R3: +|ℓ| replaces +ℓ at five places in Lemmas ∂ and ∂′.
- R4: Consequence 1 of Proposition O, and its four restatements, are weakened to "no Φ bounded on {…}".
- R5: the threshold in Proposition R is now "167 log R".

The constructor did not read the blind files. Confirmation requested from the hostile auditor (bc-9fd207ed) at 06:39 PT.

## Blind reconstruction A, level 1 (bc-4ac6b6fb; final 2026-12-21 06:30 PT)
`blind_reconstruction_A.md` (md5 6cb40f6d…, 569 lines) and `code_blind_A/` (l5_check.py and its output). Level 1, from
`blind_statements_A.md` (claims L1–L6).

**Reading record:** the brief, `targets/ROLES.md`, the N225 sheet and the verified nodal-level folder `targets/plane-wave-variance/`.
Nothing else in `targets/plane-wave-level/` was opened, listed or searched. Sources were kept in /tmp.

**Verdicts:**
- L1 (Theorem A: pits at ℓ ≥ 0, and so excursion components at ℓ ≤ 0): **VALID.** The proof transplants the nodal proof, with its
  own Faber–Krahn bound for pits (λ₁ ≤ 1, area ≥ πj₀,₁²) and an oriented stability lemma. It gives concentration ε^{3+γ} at speed R
  and Var ≤ C_γR^{10/3+γ}.
- L2 (Theorem C: variance at every level): **NOT RECONSTRUCTED.**
  - Proved: all three counts at ℓ = 0, the pits for ℓ ≥ 0, and the islands for ℓ ≤ 0.
  - Missing: Var N^>_ℓ for ℓ > 0, hence Var N_ℓ for ℓ ≠ 0 (a.s. N_ℓ = N^< + N^>).
  - The blind's route was a local Bezout/multiplicity lemma for islands, which is false by L5. It did not try the constructor's
    Euler-characteristic route (Lemmas E, MF, K and ∂).
- L3 (Theorem D: lower tail at speed R): **VALID.**
  - Its own route handles deep islands by an inscribed disc and shallow islands by a Kac–Rice count of critical values in
    (ℓ, ℓ+β).
  - Its power is better than the constructor's: ε⁶/log^{7/2}(e/ε) instead of ε⁸/log⁴(e/ε). This passed only this check and is
    not recorded.
  - The upper tail is not obtained.
- L4 (Corollaries A′ and C′: rectangles and BMM's counts): **NOT RECONSTRUCTED** as stated.
  - VALID: N_ES(RD, ℓ) for ℓ ≤ 0 and N_LS(RD, 0), so cR³ ≤ Var N_ES(RD, ℓ) ≤ C_γR^{10/3+γ} for ℓ < 0 (Corollary A′).
  - BMM22 Corollary 2.17 was checked verbatim: the level ranges and the rectangle hypothesis are as stated.
  - Missing: the upper bounds for N_ES at ℓ > 0 and for N_LS at ℓ ≠ 0 (the same gap as L2).
- L5 (Proposition O): **VALID**, with a complete proof using polar boxes and numerics for n = 20…200.
- L6: **NEW AS FAR AS WE CAN TELL.** Checked: BMM25, Priya, Rivera–Vanneuville, Beliaev–Muirhead–Rivera, McAuley 2601.04002 and
  Gass–Stecconi, plus two web searches.

**Agreement:** nothing INVALID in either check. Theorem A, Corollary A′, Theorem D and Proposition O pass both checks. Theorem C and
Corollary C′ pass only the hostile audit for now.

**Level 2 launched 06:39 PT:** the brief `blind_statements_A2.md` gives the statements, without proofs, of Lemmas E, MF, K and ∂,
the identity of §6.5 and the rectangle changes of Remark C.2. It was sent to the same blind, which writes
`blind_reconstruction_A2.md`. The coordinator verdict waits for level 2 and for the auditor's confirmation of version 2.

**Version 2 CONFIRMED** by the hostile auditor (bc-9fd207ed) at 06:42 PT. The record is §9 "Confirmation of version 2" in
`audit_hostile_A.md`, now md5 bb21a95c…, 559 lines.
- The auditor read all 13 hunks of the read-only diff against commit 867f83aa. F1 and R1–R5 are applied as specified, with no
  other mathematical change.
- The weakening in R4 is carried to its restatements in §1, §7.1 and §9, and the changelog is accurate.
- Ledger items #1, #7, #13, #17, #18 and #20 move from VALID WITH FIXES to VALID, and no fix remains open.
- The coordinator verdict waits only for blind level 2.

## Blind reconstruction A, level 2 (bc-4ac6b6fb; final 2026-12-21 07:12 PT)
`blind_reconstruction_A2.md` (md5 5fc59769…, 638 lines) and, in `code_blind_A/`, k_spectral_l2.py and mf_identity_l2.py with
outputs (evidence only). The level-1 file is unchanged (md5 6cb40f6d…). From `blind_statements_A2.md` (statements without proofs
of Lemmas E, MF, K, ∂, the assembly and the rectangle version).

**Reading record:** the brief, its level-1 file, `targets/plane-wave-variance/constructor_A.md` (the verified nodal proof), and
literature in /tmp (BMM22, Gass–Stecconi, Di Bernardino–Shevchenko–Todino). No other file of this folder was opened.

**Verdicts:** E, MF, K, ∂, the assembly and the rectangle version: VALID, each with its own proof. **L2: VALID (level 2). L4: VALID
(level 2).**
- E: holes of components of E_R correspond to the pits, and χ(Q) = 1 − h(Q) by Alexander duality; no use of Helmholtz.
- MF: Hopf's Umlaufsatz plus the argument principle on ∂E_R; genericity by Bulinskaya; no stratified Morse theorem cited.
- K: two-point Kac–Rice with signed marks; near the diagonal, finite second moments of critical-point counts (BMM22 / Muirhead,
  hypotheses checked). The linear term cancels spectrally: ∫∫ r_ab = ∫_{S¹} c_ab |1̂_{D(R)}|², with |1̂_{D(R)}|² = 4π²R²J_1(R)² on
  S¹, so it is O(R); the quadratic term is O(R³). DST's CLT (V(u) > 0 for u ∉ {0, ±1}) used only as a cross-check: R³ is sharp on
  squares.
- ∂: Rolle (P_R ≤ 1 + N_∂/2, |χ_∂| ≤ N_∂) and local Jensen in the complexified angle; R ≥ 4.
- Rectangles: the vertex term lies in {0,…,4}; ∫_{S¹}|1̂_{RD}|² ≤ CR; Jensen on the sides.

**Numerics:** the spectral identity of K matches to all printed digits; E and MF hold exactly in 18/18 cases (exact Helmholtz sums
on D(4) and D(8) at ℓ = 0.5, 1.2, −0.7).

**Weak points it lists:**
- the marked two-point Kac–Rice formula with a discontinuous mark, by its own dominated-convergence argument (the only step not
  checked line by line in a source);
- the near-diagonal input from BMM22 / Muirhead (hypotheses checked, proofs not);
- C² regularity of the two-point function, routine but not written out;
- L4's transfer of L1 to rectangles, and the BMM22 lower bound, cited;
- MF is its own computation;
- constants not tracked.

## Coordinator verdict (2026-12-21 07:22 PT)
**VERIFIED: Theorem A (pits at ℓ ≥ 0, equivalently excursion components at ℓ ≤ 0: concentration at speed R with ε^{3+γ}, and
Var ≤ C_γR^{10/3+γ}), Corollary A′, Theorem C (Var N_ℓ + Var N^>_ℓ + Var N^<_ℓ ≤ C_γR^{10/3+γ} at every level), Corollary C′
(rectangles, N_ES and N_LS; with BMM22, cR³ ≤ Var ≤ C_γR^{10/3+γ} at BMM22's levels), Theorem D (lower tail of N_ℓ and N^>_ℓ at speed
R, exponent 8) and Proposition O (the obstruction).**

**Both checks pass:**
- Hostile audit: no fatal error and no mathematical must-fix; F1 (DST attribution) and R1–R5 applied in version 2, CONFIRMED by
  the auditor at 06:42 PT.
- Blind level 1: L1 (Theorem A), L3 (Theorem D, by its own route), L5 (Proposition O) VALID; L4 VALID for N_ES at ℓ < 0; L6 NEW AS
  FAR AS WE CAN TELL.
- Blind level 2: L2 (Theorem C) and L4 (Corollary C′) VALID, every lemma with its own proof.
- Novelty: the constructor, the audit (forward citations of BMM22, BMM25, Priya, Muirhead 2020 and BMM24, and keyword searches)
  and the blind agree on NEW AS FAR AS WE CAN TELL for Theorems A, C, D and Corollaries A′, C′. Lemma K for squares is in print
  (DST); the file's Lemma K is an independent proof for discs.

**Records:** N225 sheet items (5) (Theorem A), (6) (Theorem C with Corollaries A′ and C′) and (7) (Theorem D), with Proposition O
as a remark after the items. Also the header, a proof in brief, novelty and credit (DST for squares; the NS09 / Priya
architecture), "What remains", the audit line and the bibliography, and `problems.yaml`.

**Not recorded:**
- Proposition R: audited, but not in the blind brief.
- Theorem B: conditional on Lemma M_ℓ.
- The blind's better lower-tail exponent ε⁶/log^{7/2}(e/ε): it passed only the blind check.

Target closed.
