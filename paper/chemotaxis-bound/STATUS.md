# Status — paper/chemotaxis-bound

- **Result.** Theorem A answers [KNRY, JEMS 2023, Remark 6.3] in the negative: no γ-free bound ‖ρ(t)‖_∞ ≤ C‖ρ₀‖₁ (t ≥ 1) holds for the flat-top Fokker–Planck flow.
  - For γ ≥ 10⁸ and 1 ≤ T ≤ 10⁻⁴γ^{1/2}: ‖ρ(T)‖_∞ ≥ 4.5·10⁻⁴γ^{1/2}/T, and ≥ 4.9·10⁻³γ^{1/4}T^{-1/2} for radial data.
  - Also proved: the radial half-time bound τ_C > L²/(82γ).
  - Verified in targets/chemotaxis-bound/AUDIT.md.
- **Paper.** main.tex / main.pdf (13 pp.), "On γ-uniform L^∞ bounds for a Fokker–Planck flow arising in chemotaxis-enhanced reactions", author line "Curated by Paata Ivanisvili". The code, commands and outputs for the numerics are in code/.
- **Audits.** audit 1: PASS WITH MINOR REVISIONS; audit 2: PASS WITH MINOR REVISIONS; revisions applied, awaiting confirmation.
- **Revisions.** REVISIONS.md.
- Paper audit 2 re-review: **PASS** (2026-12-06 05:57 PT); optional nits: Table 2 (10⁵,1), δ=0.3 entry 0.6145 vs 0.6144 over the exact window;
  '(solver (I))' in the peak-window sentence; README.txt links to targets/ files. Paper audit 1 re-review: **PASS** (2026-12-06 06:28 PT).
- Status: **FINAL** (passed two independent paper audits).
