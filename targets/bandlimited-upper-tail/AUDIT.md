Curated by Paata Ivanisvili

# AUDIT — target `bandlimited-upper-tail` (N095(b); thirteenth pass, rank 2)

Origin: `targets/THIRTEENTH_PASS_CANDIDATES.md`, rank 2. Question left open by item (19) of the N095 sheet: the upper tail at the level
of the mean for the band-limited ensembles. Constructor launched 11:22 PT.

## Constructor A (bc-e10fb570; delivered 12:21 PT)
`constructor_A.md` md5 d018b14e4decde1e2e9014baf87298d5, 502 lines; code `code_A/check_tube_and_antipode.py` with `code_A/results.txt`.

**STATUS: PROVED** for all three theorems.

**Theorems** (V = 0; ensembles and ν_α as in item (19); every ε > 0, δ ∈ (0,1], all T ≥ 1 with a non-empty band):
- **B_T** (flat tori 𝕋^m, m ≥ 2, 0 < α < 1): P{N > (ν_αvol + ε)T^m} ≤ Ce^{−cT}; P{N^{≥δ} > (ν_αvol + ε)T^m} ≤ Ce^{−cT^{s_m}}, s_2 = 2,
  s_m = m/(m−1) for m ≥ 3.
- **B_S, m = 2** (round 𝕊², 0 ≤ α < 1): speeds T and T².
- **B_S, m ≥ 3** (round 𝕊^m, 0 ≤ α < 1): speeds T and T^{m/(m−1)}.
- With item (19): two-sided concentration of N, and of the number Ω of nodal domains, at speed T.

**Ledger (constructor):** Part I: the proof of item (14) with an annular band (Lemma NS_α, tameness for the annulus) [proved]. Part II:
(S_S) smooth spectral split with finite propagation speed up to the antipode; (Q_S) complex tube form, diagonal in the coefficients
(Schur's lemma, addition theorem, Gegenbauer polynomials at arguments > 1); (D_S) joint densities at separated points; Props E_S, J_S;
cells and means; §§10–11 the theorem for m = 2, Ω [all proved]. Part III: recursion over faces for m ≥ 3 [proved]. Numerics
[numerical].

**Route:** the scheme of items (10) and (14). The new inputs on the sphere replace the Gaussian decay of Kostlan's kernel: a smooth
multiplier with rapidly decaying kernel plus an independent thin shell of small variance, and Chernoff bounds for complex suprema from a
tube integral that is a diagonal quadratic form in the coefficients.

**Literature (constructor):** NEW AS FAR AS WE CAN TELL on 𝕊^m ([NS16, §1.6.3] and [Sod16, Question 7] record exponential concentration
for ensembles that are not made of eigenfunctions as open); on 𝕋^m a remark-level extension of (14).

**Proposed sheet text (§17):** a new item after (23), a proof in brief, a credit paragraph, a change to "Still open", four bibitems.

**Not claimed:** optimality of the speed T; the natural speed T^m for N; other manifolds, V ≠ 0, windows.

**Launched 12:33 PT:** hostile audit A (bc-2d89f62d, fresh auditor) → `audit_hostile_A.md`, `code_audit_A/`; blind reconstruction A, level 1
(bc-ce7e77bb, fresh), brief `blind_statements_A.md` (claims P1–P5) → `blind_reconstruction_A.md`, `code_blind_A/`. Both due about 13:50 PT.

## Hostile audit A (bc-2d89f62d; delivered 12:57 PT): VALID WITH FIXES
`audit_hostile_A.md` md5 4936afd3e02dbb10ae6a443dd9eac70d, 249 lines; `code_audit_A/`. No gap in the proofs of the three theorems. The fixes
F1–F6 concern only the proposed sheet text: the torus is ℝ^m/2πℤ^m (not every flat torus), the sphere has radius one, "for all T with a
non-empty band", the variance of the shell, the credit for kernels of smooth spectral multipliers uniform up to the antipode
(Narcowich–Petrushev–Ward), and the wording of "Still open". All are in `code_audit_A/sheet_item24.diff`, which was applied.

## Blind reconstruction A, level 1 (bc-ce7e77bb; delivered 13:03 PT): VALID
`blind_reconstruction_A.md` md5 bfa9a1310e7223565e77cc684dbc9822, 563 lines; `code_blind_A/` (evidence only). P1–P4 proved, P5 (literature)
valid as far as the searches reach. No correction to the statements. The route differs from the constructor's: one theorem with five
hypotheses for both manifolds; Gaussian isoperimetry from the law of large numbers for the bulk; harmonic extension, a Plancherel–Pólya
inequality uniform in T and duality for complex suprema; a deterministic (Milnor) count on great subspheres for components meeting cell
walls. The only imported result of this repository is item (19). Sharpening on 𝕋^m: N ≤ Ω ≤ N + 1.

## Verdict (coordinator, 2026-12-21 13:34 PT): VERIFIED
Both checks passed on the constructor's file (md5 d018b14e…). Recorded as item (24) of the N095 sheet with the audit's patch (all fixes) and
one paragraph on the route of the blind reconstruction. The constructor's file needs no revision. The upper tail at the natural speed T^m is
the subject of a separate attack (`targets/NATURAL_SPEED_BRIEF.md`).
