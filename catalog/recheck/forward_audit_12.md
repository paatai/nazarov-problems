Curated by Paata Ivanisvili

# Forward audit 12: N178, N179, N182, N214, N215

22 December 2026, PT. Started 15:26, **first version 15:42**, final version 15:42. None of the five problems is own work of the author of this report.

**Result.** All five theorems stand and all five questions count as answered; no entry has to leave the list. **One DOUBT, about a label only: N182 is counted as "disproved", but the printed question ("whether backward uniqueness … can fail") has the answer yes.** The other four: KEEP, TEXT. Old and new texts, tested on copies: `/tmp/coord/forward/12.md` (14 changes).

**N178, the special question.** The new label "solved" is right. The sheet says exactly what is true, with one missing entry in the list of open points. `our_status` is right in content, but it claims the removal of log γ as new, and REPORT cuts it after the half that says "disproved". The README row is not exact: "Sharpness of the chemotactic half-time bound — solved" reads as if sharpness had been proved for all data.

| Problem | Verdict | Question fully answered? | Hostile audit / blind reconstruction | Own attack | Text changes |
|---|---|---|---|---|---|
| **N178** solved | **KEEP, TEXT** | Yes, for radial data (the setting of the source), in both senses of "sharp": true in terms of L and γ alone (for L² ≥ γ, up to the term log γ), false as the order for all data | `chemotaxis-bound/audit_hostile_G.md`, `audit_hostile_H.md` / `blind_reconstruction_G.md`, `blind_reconstruction_H.md` (level 1) | own simulation of the coupled system: both halves confirmed, see below | `short_title`, `our_status`; sheet: 4 places |
| **N179** disproved | **KEEP, TEXT** | Yes for the bound without γ, which the source expects: false. The other printed belief (log γ in the delay t₁ "likely not optimal") is open; sheet and `our_status` say so, the README row does not | `chemotaxis-bound/audit_hostile.md` / `blind_reconstruction.md` (level 1); exact orders: `_C`, `_E`, `_F` of both kinds (level 1) | own asymptotic calculation gives the same two orders, with 0.0771 γ^{1/4} for radial data | `short_title`, `our_status`; sheet: 1 outdated sentence |
| **N182** disproved | **DOUBT (label only)** | Yes, completely; the answer is "yes, it can fail" | `backward-uniqueness/audit_hostile_A.md` / `blind_reconstruction.md` (level 1); further claims: `audit_hostile_B.md` / `blind_reconstruction_B.md` | own program for the counterexample: Lipschitz constants and extinction times as claimed | `result` (decision of the coordinator), `short_title` |
| **N214** solved | **KEEP, TEXT** | Yes for Gaussian forcing on ℝ^d that is white in time and of finite range in space (all β < β_c), and for the model that the source names, the parabolic Anderson model on ℤ^d (L² region, which contains all small β). The source fixes no class of forcings. Open for forcing correlated in time; this is said | `polymer-uniqueness-weak-disorder/audit_hostile_A.md`, `audit_hostile_B.md` / `blind_reconstruction_A.md` (level 1), `blind_reconstruction_A2.md` (level 2) | β = 0 agrees with Widder's representation; uniqueness from the growth at one time derived again: no contradiction | `short_title`: "of finite range in space" |
| **N215** solved | **KEEP, TEXT** | Yes in the sense printed ("We believe that a similar factorization formula can be proved in the fully continuous case", for correlations "decaying sufficiently fast"): three classes of fields and small β. A stricter reader would say "partial"; the restrictions are in the README row and in `our_status` | `factorization-coloured-noise/audit_hostile_A.md` / `blind_reconstruction_A.md` (level 1); `continuous-factorization/` and `polymer-factorization-poisson/`: one of each (level 1) | first-order expansion for one covariance derived again: the heat kernel alone fails, as claimed | `our_status` and sheet: one clause |

All five quotations were compared with the sources (arXiv:2004.06441, 2203.14862, 2107.12738): correct and complete. No main theorem was changed after its checks. Priority: all sheets have entries of December 2026; three more arXiv queries at 15:32 PT gave only known papers.

## N178
- *Simulation (evidence, not proof).* Data of item (iii): τ_C γ/L² lies between 0.19 and 0.26 for γ = 50 to 10⁴ and L²/γ from 0.006 to 10⁴ (claimed: 1/128 to 6 for L² ≥ γ). Data of item (ii), γ = 20: τ_C γ/L² = 0.056, 0.029, 0.015, 0.007 for N = 20, 40, 80, 160, so it tends to 0, while τ_C max{γ, m}/L² = 0.073, 0.066, 0.063, 0.060. A first run with too few time steps gave values that were too small for N ≥ 80; the numbers here are from refined runs, and N = 160 is still rising slightly.
- *Credit.* The source has the bound without log γ for a quarter of the mass (Theorem 7.3) and sketches the half-time in the remark after it. The sheet says so in the seventh pass; `our_status` does not.
- *Missing open point.* For L² < max{γ, m} the upper bound 4L²/Q_* + 2 is only a constant, so the order of τ_C is not known there.
- *Last question of the restatement* ("a substantial gain only when γ ≫ log(M₀ε)?"): the answer is no, but the sheet does not say it. The example is Remark 10.24 of the paper (hostile audit only). In my simulation τ_D/τ_C grows from 3.1 (N = 20) to 8.5 (N = 80).
- The constant 1/1152 was checked by the hostile audit and the paper audits; the blind reader has 1/1735. The order is the same. Today only the wording of the paper changed (version 8, revision 2); its STATUS says that the paper auditors have not read the new sentences.

## N179
- The label is right: the inequality that the source writes down is false. The new short title says what is false, how large the loss is, and what is open.
- The sheet still says that simulations "suggest" the order γ^{1/2} log γ for general data. This is proved for t ∈ [1,2]; only the constant 0.077 for radial data is numerical.
- `our_status` uses internal words ("later passes", "seventh pass of N178").

## N182
- README: "Failure of backward uniqueness for Lipschitz 𝒢 — disproved". OPEN_STATUS, line 108: "Can backward uniqueness fail …? — answered (disproved)". Both read as the opposite of the theorem.
- REPORT explains the 82 as "answered positively or constructively". This fits N182. Recommended: `result: solved`; the split becomes 83/17, the total stays 100. If the label is kept, the new short title is the minimum.
- `sheetcheck_d.md` (remark 1) noted this for N109, N116 and N182. The short titles of N109 and N116 are full sentences that say what is true; that of N182 is not.
- Own program: Lipschitz constants 0.197, 0.095, 0.019 for γ₀ = 1, 0.5, 0.1 (allowed: 3γ₀/8); extinction time 148.04 for γ₀ = 1, as the formula predicts.

## N214
- The source describes weak disorder as "d ≥ 3 and |β| is small" and announces the proof of the uniqueness conjecture for the parabolic Anderson model, so the lattice result in the L² region covers what it asks. Outside the L² region the lattice model is open; the sheet says so.
- White-in-time forcing of infinite range in space is not treated; sheet and `our_status` say so, the README row does not.
- The statement that almost sure convergence fails for all 0 < β < β_c was checked by the two paper audits; the blind reconstruction covers the L² region.

## N215
- This is the entry of the five that depends most on the reading: `AUDIT.md` itself names "partial" as the choice of a stricter reader. I keep "solved" for three reasons: the source asks only for correlations that decay "sufficiently fast", it understands weak disorder as small |β|, and every restriction is stated.
- `our_status` speaks of β strictly between the L² threshold and β_c for the Gaussian noise. That such β exist is known on ℤ^d and only expected for this noise; the sheet says it in a later section.
