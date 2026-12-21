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

## Hostile audit A (2026-12-21 02:23 PT)
`audit_hostile_A.md` (md5 40f049dc…, 440 lines) and `code_audit_A/` (6 scripts, all pass), by bc-009f636f, on
`constructor_A.md` (md5 317702ad…, re-checked unchanged at close). It did not open the blind files. No git writes.

**Verdicts:** no mathematical error found.
- VALID: Lemmas 6.1–6.4, 7.1, 7.2, Corollaries 7.3, 7.4, Lemma 8.1, Corollary 8.2, Lemmas 8.3, 8.4, tools 9.1–9.6,
  Lemmas 10.1–10.2, 11.1, 11.2, Propositions 11.3, 11.4.
- The §12 assembly (Theorem A): VALID.
- Proposition B: VALID.
- No proof step needs changing.

**Required fixes (report level):**
- F1 (credit): Muirhead–Wigman, arXiv:2406.09659 (PTRF 2025), Prop. 3.5, already gives a finite-range approximation of
  Kostlan's ensemble on 𝕊², on compact subsets of the open positive orthant, by truncating the localised monomial basis.
  Credit it; the genuinely new parts are the exact global white-noise representation on L²(ℂ^{m+1},γ), the eigenvector
  cut-off with projective range 2arcsin(2r/√n) on all of 𝕊^m for every m, and derivative bounds to order 3, uniform in
  n ≥ 12.
- F2: cite "BMR20, arXiv v3, Cor. 2.18 (Cor. 2.19 in v1)".
- F3: "never exceeded 0.5" holds for random samples only; an adversarial optimisation reaches ≈ 0.513, still below the
  proved bound 1.

**Optional clarifications:** O1–O4 (multiplicity in Cor. 7.3; a sharper constant in Lemma 8.1(c); NS16 Thm 1 is for every
m ≥ 1; a constant 2√m versus 4√m in Lemma 8.3(c), immaterial).

**Novelty:** Theorem A for m ≥ 2 is NEW AS FAR AS WE CAN TELL.
- The previous best speed is n^{m/(m+2)} (BMR20 v3, Cor. 2.18). RV19 and McAuley 2026 still describe the problem as open,
  and NS16 §1.6.3 says the authors were unable to prove it.
- Proposition B is elementary (Pitt plus Esary–Proschan–Walkup); no prior statement was found for m ≥ 2.
- m = 1: no novelty (Aguirre–Nguyen–Wang, Thm 2.9, up to a polylog factor), as the constructor states.

Awaiting blind reconstruction A (bc-6b665fa9) before the coordinator's verdict.
