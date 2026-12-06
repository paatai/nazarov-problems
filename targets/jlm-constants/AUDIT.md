# AUDIT — target jlm-constants (P067-Q6)

Claim (constructor_A.md): Theorem 1 — Gaussian moderate deviations for n(R) (GEF zeros in the disk of radius R) at scales t_R with
t_R/√R → ∞ and t_R (log R)^{15}/R → 0, with rate z²/(2c_1), Var n(R) = c_1 R + O(1), c_1 = ζ(3/2)/(4√π); Corollary — for α ∈ (1/2, 1),
lim R^{1−2α} log P(|n(R) − R²| > δR^α) = −δ²/(2c_1) (both one-sided tails too).

## Blind reconstruction (level 1)
- Agent: fresh subagent, 2026-12-06 01:18 PT. File: `blind_reconstruction.md` (§§0–6 blind, §7 comparison).
- Phase 1: independent proof (blocks of length R^η separated by gaps of length log R, decoupled by Nazarov–Sodin almost independence;
  coupling and gap errors negligible at speed R^{2α−1}; Gärtner–Ellis). Variance: exact Bessel series gives c_1 R + c_2/R + O(R^{−3}),
  c_1 = ζ(3/2)/(4√π) ≈ 0.36847, c_2 ≈ 0.0355; Monte Carlo agrees within 1.2σ.
- Phase 2: constructor A uses the same design with polylog blocks and covers the wider range √R ≪ t ≪ R/(log R)^{15}; exponents re-derived,
  each cited lemma checked against the sources. Minor: A's numerical variance table ≈ 1e-4 too high for R ≥ 16 (not used in the proof).
- Verdict: **VALID**.

## Hostile audit
- Agent: fresh subagent, 2026-12-06 01:18 PT. File: `audit_hostile.md`.
- c_1 = ζ(3/2)/(4√π) confirmed by three independent exact computations (two-point function, boundary kernel, Nazarov–Sodin formula),
  matching Forrester–Honner and Monte Carlo (within 1.1σ at R = 4, 6, 10). Reduction of n(R) to arc increments exact; every step of the
  decoupling lemma holds; NSV Lemmas 5, 8, 10, 11 used within hypotheses; each error term e^{−ω(t_R²/R)} under (H); Gärtner–Ellis correct.
- Verdict: **VALID WITH FIXES** — Fix 1 (false remark: neighbouring increments are positively, not negatively, correlated), Fix 2 (variance
  table entries; interpolation bug in code), Fix 3 (cosmetic bound), Fix 4 (optional remark on §8.2 / range of η). None touches the logic;
  applied verbatim in constructor_A.md ("Post-audit fixes").

## Literature
- File: `literature.md` (13 citation lists, 22 arXiv / 3 OpenAlex / 4 zbMATH / 4 web queries).
- Variance constant c_1 = ζ(3/2)/(4√π): KNOWN (Forrester–Honner 1999 §4.2; Shiffman–Zelditch GAFA 2008 Thm 1.1; Kiro–Nishry JLMS 2021
  Thm 1.4); ζ(3/2)/(8√π) is a factor-2 slip traceable to the hyperbolic-disk setting (Buckley IMRN 2014). O(1) remainder: routine from
  Nazarov–Sodin IMRN 2011 Thm 1.1.
- Moderate deviations at scales t_R and the exact limit −δ²/(2c_1) on (1/2, 1): NEW AS FAR AS WE CAN TELL (prior: NSV exponents;
  Tsirelson for smooth statistics; Ghosh–Nishry conjecture for Coulomb gases; Ginibre analogue proved by Fenzl–Lambert, IMRN 2022).

## Conclusion
Hostile audit VALID WITH FIXES (applied) + blind reconstruction VALID ⇒ **verified (passed hostile audit and blind reconstruction)**,
2026-12-06 02:15 PT: Gaussian moderate deviations for the number of GEF zeros in a disk at scales √R ≪ t_R ≪ R/(log R)^{15}; in particular,
for α ∈ (1/2, 1), lim R^{1−2α} log P(|n(R) − R²| > δR^α) = −δ²/(2c_1) = −(2√π/ζ(3/2))δ² (exact constant in the JLM law on this range;
literature: NEW as far as we can tell).
