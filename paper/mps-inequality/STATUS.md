# Status — paper/mps-inequality

- Target: mps-inequality (P007-Q1). Nazarov's question is whether the McGehee–Pigno–Smith inequality for 1-separated real frequencies
  holds on an interval of length exactly 1 (Algebra i Analiz 7 (1995), no. 2, 106–120; draft `data/pdf/arch_smith.tex`, lines 73–93).
  **The question remains open**; the paper says so in the abstract, in §1 and in §7.
- Paper: `main.tex` / `main.pdf`, **10 pp.**, "On a question of Nazarov about the McGehee–Pigno–Smith inequality at the critical
  length", author line "Curated by Paata Ivanisvili". Three pdflatex passes, with no warnings and no undefined references; auxiliary files removed with
  `latexmk -c`.
- Revisions after the two paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`): see `REVISIONS.md`.

## Contents and status of the results
| Item | Statement | Status |
|---|---|---|
| Prop. 1.1 (§2) | C_N(1) ≥ 1/(2H_N), credited to Ingham (1950); C_N non-increasing in N; C_N and C non-decreasing and right-continuous in Δ; C(Δ) ≤ C_Z; C(1) = lim_{Δ↓1} c(Δ) | verified (P1 in `targets/mps-inequality/AUDIT.md`) |
| Remark 2.1 | each C_N is Lipschitz: C_N(Δ) ≤ C_N(Δ′) ≤ (Δ/Δ′)C_N(Δ) + N(1 − Δ/Δ′) ≤ C_N(Δ) + N(Δ′ − Δ); left-continuity of C open | new (replaces the false remark on jumps); proof in the remark, as in audit 1, R1 |
| Thm. 1.2 (§3) | C(Δ) ≤ (4/π²)(1 − 1/(2m)) for Δ < 2m, so C(Δ) ≤ 2/π² on [1, 2); explicit bound (1.3) for the progression with step 2 − 2/log N; L_N(Δ) ≤ (2/π²) log N + (1/π) log log N + O(1) on [1, 2) | verified (P2), with the wording fix that 4/π² is only the Dirichlet kernel's ratio (Remark 3.3) |
| Thm. 4.3 (§4) | Nazarov's diagonal-dominance step fails at Δ = 1 on two blocks with a non-integer shift: (a) uniformly over measures with ‖μ‖ ≤ B, hence over windows with ‖φ‖_∞ ≤ B; (b) for every fixed measure; (c) windows that work exist for each finite Λ, but their norms are unbounded. Lemma 4.2 (endpoint lemma), Remarks 4.4–4.5 | verified (P3) |
| Prop. 5.2 (§5) | C_Z ≤ 1/π (explicitly H_N/S_N ≤ (1 + log N)/(π log(N+1) − 8) for N ≥ 13), and C(Δ) ≤ (2m−1)/(2mπ) for Δ < 2m, in particular C(Δ) ≤ 1/(2π) on [1, 2); explicit family P_N = G_N² (Lemma 5.1) | verified (`targets/mps-inequality/AUDIT.md`, `check_hardy_bound.md`; both paper audits) |
| Remark 1.3 | lattices, (1+η)-separated sets, small perturbations | folklore (P4), stated as well known, no claim |
| §6 | numerics: Table 1 (MPS ratio, N ≤ 128), the Δ-profile for N = 32, Table 2 (Littlewood case, N ≤ 256), the structured families, Table 3 (DD margins) | evidence only; every value of ρ or ∫_I\|f\| is attained by a stored configuration, hence an upper bound, and is rounded up in the last digit |
| §7 | Questions 7.1–7.3 | — |

## code/
All files are < 1 MB; every output is `.txt`.
- `core.py`: quadrature of ∫_I|f| (including `breakpoints` and `l1norm_graded`: Gauss–Legendre on panels graded geometrically toward
  the local minima of |f|), the alternating cone program for the coefficients, and separation checks.
- `search.py` → `search_small.txt`, `search_large.txt`: multi-start search, N ≤ 64.
- `continuation.py` → `continuation.txt`: continuation in N, N = 48 … 128.
- `delta_profile.py` → `delta_profile_N32.txt`, `configs/delta_N32_D*.txt`: §6.3, 17 values of Δ in [1, 4]; the best configuration for
  each Δ is stored.
- `littlewood.py` → `littlewood.txt`: Table 2.
- `families.py` → `fam_*.txt`: the r_N values of §6.5 for the three standard starts.
- `two_block.py` → `two_block.txt`, `configs/twoblock_N*.txt`: §6.5, the two-block sets Λ_{N/2}^{1/2} with random-phase starts
  (r_16 ≤ 0.9506, r_32 ≤ 0.9585, r_64 ≤ 0.9634, r_128 ≤ 0.9670).
- `dd_margin.py` → `dd_margin.txt`: Table 3.
- `check_constants.py` → `check_constants.txt`: the constants of Lemmas 3.1–3.2 and of (1.3), checked for N = 8 … 65536.
- `hardy_family.py` → `hardy_family.txt`: Lemma 5.1 (closed form against quadrature) and the numbers in Remark 5.3.
- `integer_coeffs.py` → `configs/int_N*.txt`: the fourth column of Table 1.
- `export_configs.py` → `configs/mps_N*.txt`, `configs/lw_N*.txt`: plain-text copies of the best configurations, converted from the JSON
  output of the searches (the JSON files are not stored).
- `verify_tables.py` → `verify_tables.txt`: recomputes Tables 1–2, the §6.3 values and the two-block values of §6.5 from `configs/`
  with `l1norm_graded` at 10 and 20 nodes per panel (agreement within 1e-12), checks separation exactly on the decimal frequencies,
  and prints every upper bound rounded up.

## References
Eleven items, with bibliographic data checked. [Na] now carries the published English title ("On a proof of the Littlewood conjecture
by McGehee, Pigno and Smith", St. Petersburg Math. J. 7 (1996), no. 2, 265–275); the title of the posted TeX file is given in the
provenance note. [Du] now names the publisher (Academic Press). Ingham's 1950 inequality ∫_I|f| ≥ ½ max|a_j| is cited in the
formulation of Jaming–Kellay–Saba–Wang §1, because the publisher's copy of the original showed its formulas only as images. The bound
of [JKS] is quoted with their weights 1/(j+1), which gives C(Δ) ≥ 1/244 in the paper's normalization.

## Status
revisions applied, awaiting confirmation by both auditors.

- Paper audit 1: PASS WITH MINOR REVISIONS (R1–R6). Paper audit 2: PASS WITH MINOR REVISIONS (R1–R4). Both verify §5.
- All required items of both audits, and the optional items S1, S2/O2, S3/O5, S4, S5, S6, S7 and O4, are applied; see `REVISIONS.md`.
- The Hardy switch is removed; §5 is part of the paper.
- Paper audit 1 re-review: PASS WITH MINOR REVISIONS (two table entries rounded up) → round 2 **PASS** (2026-12-06 09:00 PT). Paper audit 2 re-review: **PASS** (2026-12-06 09:04 PT; checked the current version incl. the table rounding fix).
- Status: **FINAL** (passed two independent paper audits).
