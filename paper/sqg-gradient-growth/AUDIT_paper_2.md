# AUDIT_paper_2 — paper/sqg-gradient-growth (independent paper audit 2 of 2)

STATUS: IN PROGRESS (started 2026-12-07 23:23 UTC; interim save 2 at 23:38 UTC). Audited version: `main.tex` md5
c5b944eee0203f953c19267737d83d73 (699 lines).

Read: `targets/ROLES.md`, `main.tex` (complete), `STATUS.md`, and in `targets/sqg-gradient-growth/`: `AUDIT.md`, `NOTE.md`,
`constructor_A.md` (§§0–2, 6, 7), `audit_hostile.md` (complete), `blind_reconstruction.md` (§§0, 1, 4–6). `AUDIT_paper_1.md` not read.
Sources downloaded to `/tmp/sqgaud2/` only: arXiv:2305.09582v3 (TeX source), arXiv:1110.0179, arXiv:2112.06416, arXiv:2512.08816
(TeX sources), Wu 1997 (journal PDF, Indiana Univ. Math. J. site), DOI metadata for all journal references.

## Interim notes (to be expanded)
- Theorem C: proof checked line by line; C_0 = (27/4)√(6/π) re-derived (‖∂_eχ_0‖² = 6/π; minimum of rH + κ_0δr⁻² is (3/2)r_δH =
  ((27/4)κ_0δH²)^{1/3}); r_δ ≤ 2π/3 ≤ π checked; factor (Ka)⁻³ correct. VALID.
- Remark 5.3: identity ∫_0^s φ e^{∫_τ^s φ} dτ = e^{L(s)} − 1 and ‖∇Θ‖ ≤ 2π‖∇Θ‖_∞ checked; threshold 2πC_0(e^L − 1)H²/(Ka)³ and exponent
  1/(1 + c_2) in Corollary E without the L² assumption: VALID.
- Corollary E: VALID.
- DEJ v3 theorem (TeX lines 1716–1722) agrees verbatim with Theorem 6.1. DEJ numbering checked: Theorem 2.5 = "Global Stability of
  Twisting", Theorem 3.10 = SQG gradient growth near sin(y); the appendix's modified theorem has a proof.
- Wu 1997 obtained: pages 1113–1124 confirmed. Theorem 2.3 = L² convergence at rate O(κ) for every t < T*, on ℝ² or 𝕋², H^k data,
  k ≥ 3 (supports §1.4 and the credit in Lemma 5.2). Proposition 2.1 = local existence/uniqueness and finiteness of ∫_0^t‖∇ϑ‖_∞ on
  [0, T*); it does not state the continuation criterion (the text before it attributes the BKM-type criterion to CMT94). So
  "see also [Wu97, Prop. 2.1]" in Theorem 2.2 supports only the local-existence half.
- Stein 1970: Ch. III §1 is "The Riesz transforms" (pp. 54–60). Formula correct in the paper's convention (Stein's R_j = −R_j here).
- DOI metadata: all 18 journal/proceedings entries agree (volume, issue, pages/article number, year; KNV07 and CLSTW12 have
  online-first year 2006/2011, print year as in the paper).
- Numerics: `code/check_constants.py` output identical to the committed output. Independent solver (`code_audit2/ratio_check.py`):
  datum A, M = 12, N = 256 gives R_max = 1.00213 at s = 0.29 (Table 1: 1.0021). M = 24 run in progress.
- Found so far (candidate required fixes): (a) Lemma 4.1 proof, intermediate expression "|ω'(r)|r = ℓ⁻²|4−3t|t⁻⁴" should be
  "|ω'(r)| r dr = ℓ⁻²|4−3t|t⁻⁴ dt"; (b) Remark 8.5, passive scalar: the velocity must be divergence-free; (c) §1.5 should say that
  G_𝕋 → ∞ is proved only conditionally; (d) Theorem 2.2 citation of Wu97 Prop. 2.1 (see above).
