Curated by Paata Ivanisvili

# Audit record — target `trig-lower-tail` (N095(b): lower tail for the trigonometric ensembles on 𝕋^m)

## Constructor A (bc-b8691219; eighth pass, rank 2; final 2026-12-21 06:20 PT)
`constructor_A.md` (md5 711c5bd4…, 749 lines) and `code_A/` (numerics_m2.py, output_m2.txt). STATUS: PROVED.

**Setting:** f_L is the trigonometric ensemble on 𝕋^m = ℝ^m/2πℤ^m, with the cube or the ball cutoff and frequencies
Λ_L = ℤ^m ∩ LB; V_L = (2πL)^m; ν_Λ is the Nazarov–Sodin constant of the limit field.

**Claims:**
- Theorem A, every m ≥ 2 and both cutoffs: P{N(f_L) < (ν_Λ − ε)V_L} ≤ Ce^{−cL^m} for all L ≥ 1.
  - m = 2 uses the planar paper's tools; m ≥ 3 uses the verified Kostlan tools 8.4, 9.1–9.3 and 9.5.
- Theorem B: P{N(f_L) ≤ ε′V_L} ≥ e^{−C′L^m}, so the speed L^m is optimal. It uses a Cameron–Martin shift by t·1, a Kac–Rice
  bound for the critical points below −t, and the Morse/Lefschetz bound "components of a regular level ≤ critical points below it".
- F1–F3: ν_Λ > 0 (NS16 Theorem 1 and Appendix C.2); no singular zeros (NS16 Lemma 6); E N(f_L) = (ν_Λ + o(1))V_L (NS16
  Theorem 3; tameness of the ball cutoff in Lemma 1.1).

**New lemmas:**
- S: the smooth spectral split f_L = f_χ + r.
- P: the periodization f_χ(·/L) =_d c_L q^per*W on ℝ^m/2πLℤ^m, with q Schwartz and independent of L.
- G: remainder bounds uniform in L.
- PP and X: a Plancherel–Pólya bad-cell bound and a chi-square tail for the boundary shell, whose covariance row sums are
  unbounded.
- C: a coupling with the limit field.
- T: means of the truncated tile counts, uniformly in L.

**Literature, by the constructor:** NEW AS FAR AS WE CAN TELL (NS16 §1.6.3 could not prove concentration for these ensembles).

**Checks launched 06:30 PT:**
- hostile audit A (bc-9817fdc6), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-2a0ca797), level 1, from `blind_statements_A.md` (claims Y1–Y4).
