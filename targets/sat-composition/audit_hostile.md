STATUS (2026-12-08 04:25 UTC, hostile auditor, IN PROGRESS — draft saved; verdicts provisional until this line says FINAL):
line-by-line audit of `constructor_A.md` (version "2026-12-08 03:20 UTC") essentially complete. No fatal error found so far.
Theorem A and Theorem B: VALID (provisional). Document: VALID WITH FIXES (wording; see §7). Literature: open in the literature
as far as we can tell (Shapiro 2010: "still open").

# sat-composition — Hostile audit (with literature check) of constructor A

**Audited version.** `constructor_A.md`, status line "2026-12-08 03:20 UTC, constructor A, complete §0–§9 after self-check",
with `code_A/` (four scripts and outputs), and `NOTE.md` §6 (ledger A1–A19, same timestamp).

(Draft. Sections: 1 verdict table, 2 fatal errors, 3 detailed checks, 4 counterexample attempts, 5 independent numerics,
6 literature, 7 fixes.)

## Draft notes (to be expanded)
- Lemma 2.2 checked line by line (truncation, K_s, index by radial homotopy in D̄_{a,b}, pinched case, V = 𝕋 case, s ↑ 1 by
  dominated convergence, Carleson bound): VALID. For fixed s the truncated boundary is piecewise C¹ (finitely many gaps of K
  longer than 2(1 − s)), so even Rudin's piecewise-C¹ Cauchy theorem applies directly.
- Props 3.2, 4.3, Lemmas 3.1, 4.1, 4.2, Theorem A, Theorem B: VALID.
- Wording errors found: Summary bullets 6.2 and 6.3 and NOTE A12 omit "φ not a rotation" (false as written for φ(z) = −z);
  Example 6.5's "w = 2 covered only by Cor 6.2" is wrong (NS's proof covers it); "4–5 digits" overstated for φ_w.
- Numerics (code_audit/): singular inner S_c (exact Laguerre), 7-arc outer map, S_c·φ_w with atom in/out of E, threshold
  w = 2 vs 2.2, f = 1 + z — all agree with (★).
