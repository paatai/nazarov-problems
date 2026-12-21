# AUDIT — target kostlan-lower-tail (N095(b), the lower tail for Kostlan's ensemble at speed n^{m/2})

Curated by Paata Ivanisvili

## Constructor A (2026-12-21 01:38 PT)
`constructor_A.md` (md5 317702ad…, 668 lines) and `code_A/`, by bc-a53d650e (sixth pass). STATUS: PROVED.

**Claims:**
- **Theorem A:** for Kostlan's ensemble on 𝕊^m, every m ≥ 1 and ε > 0,
  P{N(f_n) < (ν_BF − ε) vol(𝕊^m) n^{m/2}} ≤ C exp(−c n^{m/2}) for all n ≥ 1, with c, C depending only on m and ε. Here ν_BF
  is the Nazarov–Sodin constant of the Bargmann–Fock field (NS16, Theorem 3 and §2.2). For m = 2 this is exp(−cn).
  - The previous best speed for m ≥ 2 is n^{m/(m+2)} (Beliaev–Muirhead–Rivera, arXiv:1811.08169, Cor. 2.18).
  - For m = 1, Aguirre–Nguyen–Wang (arXiv:2402.08773, Thm 2.9) is at speed √n up to a logarithmic factor, so no novelty is
    claimed for m = 1.
- **Proposition B:** P{N(f_n) = 0} ≥ exp(−C′n^{m/2}) for every even n ≥ n_*, by association ((x·y)^n ≥ 0 for even n). So
  the speed is optimal along even n.
- Not addressed: the upper tail, odd n in Proposition B, and random trigonometric polynomials.

**Route:**
- an exact white-noise representation f(x) = W(φ_x) on L²(ℂ^{m+1}, γ), φ_x(z) = (n!)^{−1/2}(x·z̄)^n;
- a truncation by an eigenvector cut-off with finite range at projective angle ≍ r/√n, and remainder bounds uniform in n;
- cube-sphere cells in a fundamental domain of x ↦ −x, a uniform Bulinskaya estimate, and uniform means of the cell counts
  through a coefficient coupling with the Bargmann–Fock field;
- the rest transplanted from the verified planar proof (N095 (1), `paper/nodal-concentration-bf/`).

**Checks launched (2026-12-21 01:38 PT):**
- hostile audit A (bc-009f636f), writing `audit_hostile_A.md`;
- blind reconstruction A (bc-6b665fa9), from `blind_statements_A.md` (claims K0–K4), writing `blind_reconstruction_A.md`.
