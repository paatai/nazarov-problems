# Status — paper/mps-inequality

- Target: mps-inequality (P007-Q1). Nazarov's question is whether the McGehee–Pigno–Smith inequality for 1-separated real frequencies
  holds on an interval of length exactly 1 (Algebra i Analiz 7 (1995), no. 2, 106–120; draft `data/pdf/arch_smith.tex`, lines 73–93).
  **The question remains open**; the paper says so in the abstract, in §1 and in §7.
- Paper: `main.tex` / `main.pdf`, **9 pp.** (8 pp. with `\Hardyfalse`), "On a question of Nazarov about the McGehee–Pigno–Smith
  inequality at the critical length", author Paata Ivanisvili. Three pdflatex passes, with no warnings and no undefined references;
  the same holds with `\Hardyfalse` (tested on a copy in /tmp).

## Contents and status of the results
| Item | Statement | Status |
|---|---|---|
| Prop. 1.1 (§2) | C_N(1) ≥ 1/(2H_N), credited to Ingham (1950); C_N non-increasing in N; C_N and C non-decreasing and right-continuous in Δ; C(Δ) ≤ C_Z; C(1) = lim_{Δ↓1} c(Δ) | verified (P1 in `targets/mps-inequality/AUDIT.md`) |
| Thm. 1.2 (§3) | C(Δ) ≤ (4/π²)(1 − 1/(2m)) for Δ < 2m, so C(Δ) ≤ 2/π² on [1, 2); explicit bound (1.3) for the progression with step 2 − 2/log N; L_N(Δ) ≤ (2/π²) log N + (1/π) log log N + O(1) on [1, 2) | verified (P2), with the wording fix that 4/π² is only the Dirichlet kernel's ratio (Remark 3.3) |
| Thm. 4.3 (§4) | Nazarov's diagonal-dominance step fails at Δ = 1 on two blocks with a non-integer shift: (a) uniformly over measures with ‖μ‖ ≤ B, hence over windows with ‖φ‖_∞ ≤ B; (b) for every fixed measure; (c) windows that work exist for each finite Λ, but their norms are unbounded. Lemma 4.2 (endpoint lemma), Remarks 4.4–4.5 | verified (P3) |
| Prop. 5.2 (§5, removable) | C_Z ≤ 1/π (explicitly H_N/S_N ≤ (1 + log N)/(π log(N+1) − 8) for N ≥ 13), and C(Δ) ≤ (2m−1)/(2mπ) for Δ < 2m, in particular C(Δ) ≤ 1/(2π) on [1, 2); explicit family P_N = G_N² (Lemma 5.1) | pending its check when the task was issued; see the update at the end |
| Remark 1.3 | lattices, (1+η)-separated sets, small perturbations | folklore (P4), stated as well known, no claim |
| §6 | numerics: Table 1 (MPS ratio, N ≤ 128), the Δ-profile for N = 32, Table 2 (Littlewood case, N ≤ 256), the structured families, Table 3 (DD margins) | evidence only; every ρ is attained by a stored configuration, so it is an upper bound |
| §7 | Questions 7.1–7.3 | — |

## Removable Hardy section
`\newif\ifHardy \Hardytrue` sits in the preamble. `\Hardyfalse` removes one sentence of the abstract, one paragraph of §1.3, one clause of
Remark 3.3, all of §5 and one clause of §6.2. Nothing else refers to §5.

## code/
All files are < 1 MB; every output is `.txt`.
- `core.py`: quadrature of ∫_I|f|, the alternating cone program for the coefficients, and separation checks.
- `search.py` → `search_small.txt`, `search_large.txt`: multi-start search, N ≤ 64.
- `continuation.py` → `continuation.txt`: continuation in N, up to N = 128.
- `delta_profile.py` → `delta_profile_N32.txt`: §6.3.
- `littlewood.py` → `littlewood.txt`: Table 2.
- `families.py` → `fam_*.txt`: the r_N values of §6.5.
- `dd_margin.py` → `dd_margin.txt`: Table 3.
- `check_constants.py` → `check_constants.txt`: the constants of Lemmas 3.1–3.2 and of (1.3), checked for N = 8 … 65536.
- `hardy_family.py` → `hardy_family.txt`: Lemma 5.1 (closed form against quadrature) and the numbers in Remark 5.3.
- `integer_coeffs.py` → `configs/int_N*.txt`: the fourth column of Table 1.
- `export_configs.py` → `configs/mps_N*.txt`, `configs/lw_N*.txt`: plain-text copies of the best configurations, converted from the JSON
  output of the searches (the JSON files are not stored).
- `verify_tables.py` → `verify_tables.txt`: recomputes every entry of Tables 1–2 from `configs/` at two quadrature resolutions; they
  agree to within 4e-16 for Table 1 and 5e-6 for Table 2.

## References
Eleven items, with bibliographic data checked. Ingham's 1950 inequality ∫_I|f| ≥ ½ max|a_j| is cited in the formulation of
Jaming–Kellay–Saba–Wang §1, because the publisher's copy of the original showed its formulas only as images. The bound of [JKS] is quoted
with their weights 1/(j+1), which gives C(Δ) ≥ 1/244 in the paper's normalization.

## Status
awaiting two independent paper audits; §5 (C_Z ≤ 1/π, C(Δ) ≤ 1/(2π)) verified (targets/mps-inequality/AUDIT.md, check_hardy_bound.md).

Update (2026-12-06, after the paper was compiled): `targets/mps-inequality/check_hardy_bound.md` now contains Phase 1 (blind) and
Phase 2 (hostile check of the auditor's derivation), with final verdict VALID for both C_Z ≤ 1/π and C(Δ) ≤ 1/(2π) on [1, 2).
`targets/mps-inequality/AUDIT.md` records them as verified (conclusion 06:53 PT). §5 follows the Phase 1 route: the finite family
G_N² with explicit bounds, needing none of the Phase 2 fixes, which concern the auditor's damped (1−z)^{ε−1} route. It also takes
0 < ε ≤ min{1/2, m − Δ/2}, which covers the quantifier point (ii) of Phase 2. The coordinator may therefore lift the "pending" clause
and keep §5; otherwise set `\Hardyfalse` and recompile (8 pp.).
- Paper audit 2: PASS WITH MINOR REVISIONS (2026-12-06 07:51 PT; R1 Remark 2.1 false — each C_N is Lipschitz in Δ, so no jumps; R2 'steep
  increases'; R3 the Ingham-type sets are exact translates of the two-block sets; R4 remove the Hardy switch). Paper audit 1: running.
