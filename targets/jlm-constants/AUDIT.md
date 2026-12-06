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
- Pending (`audit_hostile.md`).

## Literature
- Pending (`literature.md`).
