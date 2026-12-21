Curated by Paata Ivanisvili

# AUDIT — target `cube-poincare-duality` (N207 and N205; fourteenth pass, own choice of the constructor)

Origin: `targets/FOURTEENTH_PASS_BRIEF.md`, area F (sharp L^p Poincaré constant on the discrete cube).

## Constructor A (bc-cd121e92; delivered 13:49 PT)
`constructor_A.md` md5 11c33c8732dd24d3b0c6e5860403ca6a, 273 lines; `code_A/` (exact certificate, part of the proof).

**STATUS: PROVED** (constructor). Not verified yet.

**Theorems.** For every p in [4/3, 2], every n and every real f on {−1,1}^n: E|f|^p − |Ef|^p ≤ E|∇f|^p, with equality for p < 2 only for constants and c·x_j. So
c_p = T_p = κ_p = 1 on [4/3, 2], and both forms of the N205 question near p = 2 have the answer no. Dual form: |Eg|^q + E|∇Δ^{−1}(g − Eg)|^q ≤ E|g|^q for 2 ≤ q ≤ 4.
Method: a sum-of-squares certificate at q = 4 (rational matrices, exact arithmetic), exact real interpolation for 2 < q < 4, duality. A proof without a computer for
Hilbert-valued f and p close to 2; the Gaussian version. Open: 1 < p < 4/3 (c_p < 1 for p ≤ 1.1122 by the N205 sheet).

**Launched about 14:10 PT:** hostile audit A (bc-ed7167b0), due 15:25 PT; blind A at level 1 (bc-3317b1ec; claims C1–C8 in `blind_statements_A.md`), due 15:30 PT.
