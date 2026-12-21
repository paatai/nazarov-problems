Curated by Paata Ivanisvili

# Audit record — target `algebraic-upper-tail` (N095(b), eleventh pass, rank 1)

## Constructor A (bc-c32d90b9; eleventh pass, rank 1; final 2026-12-21 10:12 PT)
`constructor_A.md` (md5 998463fa…, 739 lines); `code_A/kernel_check.py` (md5 d4da8d29…, 113 lines) with
`code_A/kernel_check_output.txt` (md5 e7ef881f…, 46 lines).
STATUS: PROVED (constructor's claim) for Theorem U_X (a)–(d), every m ≥ 2, and (e) for m = 1.

**Setting:** as in N095 item (15): random real sections s_d of L^d over a real projective manifold X; N_d the number of components
of the real zero set, N^{≥δ}_d those of diameter ≥ δd^{−1/2}; V_d = vol(ℝX)d^{m/2}; ν the Nazarov–Sodin constant of Bargmann–Fock.

**Claims:**
- (a), Theorems A_X (m = 2) and C_X (every m ≥ 2): P{N_d > (ν + ε)V_d} ≤ Ce^{−c√d}.
- (b), large components: speed d for m = 2 (Theorem B′_X, the natural speed) and d^{m/(2(m−1))} for m ≥ 3 (Theorem B″_X); the
  natural speed d^{m/2} for m ≥ 3 is conditional on an unproved algebraic Lemma U_X^{(k)} (13.10) and is not claimed.
- (c), the double cover at the same speeds; (d), with item (15), two-sided concentration at speed √d, all m ≥ 2.
- (e), m = 1: P{N_d > (1/π + ε)·length·√d} ≤ Ce^{−c√d}; with item (15) two-sided at the optimal speed √d.
- The route: the verified Kostlan proof [KU] (`targets/kostlan-upper-tail/`, item (10)) with one new analytic input, Lemma K_X
  (exponential off-diagonal decay of the complexified kernel in real holomorphic charts with frames normalised to second order at a
  real centre, from Ma–Marinescu's Theorem 0.1 (k = 0) at complex points near ℝX). All 13 uses of Gaussian decay in [KU] are sums
  over d^{−1/2}-separated families and survive exponential decay (Lemma N_X, table 5.5). The sphere's symmetries are replaced by
  cells covering ℝX chart by chart (seams and O(d^{(m−1)/2}) boundary cells absorbed deterministically), the one-cell estimates and
  mean of item (15) ([KoL] = `targets/kodaira-lower-tail/`), and, for m ≥ 3, a.s. transversality on affine slices (Lemma 3.4).
- Numerics (evidence only, §18): on ℂP¹ with Fubini–Study and two other real toric metrics, d = 50–800, the normalisation and the
  off-diagonal decay of Lemma K_X behave as claimed.
- Literature (§15): NEW AS FAR AS WE CAN TELL for m ≥ 2 outside Kostlan's ensemble and for m = 1 on general real curves; no new
  probabilistic method. Gayet–Welschinger 2011's closing question asks for this; Ancona 2021 gives superpolynomial rates and calls the
  exponential bound work in progress; Aguirre–Nguyen–Wang 2025 (ANW25) Theorem 2.9 gives the m = 1 Kostlan case up to a logarithm
  (credited). [Coordinator correction 10:50 PT: this summary first named the authors of ANW25 wrongly; the constructor's file has them
  right.]

**Not claimed:** the natural speed d^{m/2} for (a), m ≥ 2, or for (b), m ≥ 3.

**Other notes:** the attack list is §16; the proposed sheet text is §17 (N095 item (N) and a replacement "Still open" sentence).

**Launched 10:15 PT:** hostile audit A (bc-1124f72b) → `audit_hostile_A.md`, `code_audit_A/`; blind reconstruction A, level 1
(bc-8e112792), brief `blind_statements_A.md` (claims P1–P6) → `blind_reconstruction_A.md`, `code_blind_A/`. Both due about 12:10 PT.

## Hostile audit A (bc-1124f72b; final 2026-12-21 10:48 PT)
`audit_hostile_A.md` (md5 449a64fe…, 384 lines); code `code_audit_A/lemmaK_nontoric.py` (md5 4a9e219e…) with its output
`lemmaK_nontoric_output.txt` (md5 4010eebe…). `constructor_A.md` unchanged during the audit (md5 998463fa… at 10:15, 10:41 and 10:48 PT).

**Verdict: VALID WITH FIXES** (F1–F4, all local; none changes a statement or a speed). Theorem U_X (a)–(e) holds at the stated speeds:
√d for (a), (d) and (e); d for (b) when m = 2 and d^{m/(2(m−1))} when m ≥ 3; the same speeds on the double cover (c). The natural speed
for (b) when m ≥ 3 is only conditional (13.10), as the constructor says. All imports from [KoL] and [KU] were checked; table 5.5 is
complete for the uses of the off-diagonal decay; MM15 Theorem 0.1 was checked in its source (it holds at all points of X); the DLM06
numbering is the journal one (Theorem 3.18′ in the arXiv source), no change needed.

**Required fixes** (replacement texts in audit §2):
- F1 (§14, the m = 1 stability step): "I_x has length < 2" does not give Ī_x ⊂ K_j^{+1}; replaced by a one-sided argument
  (|f′| > 2μ on [x, x+t] for t ≤ 1 forces t < 1, on each side).
- F2 (Lemma 3.4): Var f^{[i]}(y) ≥ ½ off the cube √d[−1,1]^m is cited to §2, which covers only that cube; it holds everywhere as
  d^{−m}P_d(x,x) = Var f^{(x)}(0) ≥ ½ by [KoL] Corollary 7.1′(a).
- F3 (§2 line 126; table 5.5 row 12): the atlas-chart bound for G_r is [KoL] Corollary 8.2′ (from Lemma 7.2), with d ≥ d_2(r,1).
- F4 (§5.4): the list of symmetry uses in [KU] is incomplete (seven rotation uses, antipodal symmetry in (3.6) and (9.1), the
  great-circle restrictions of §9); every one is handled in the proofs; §5.4 replaced by the full list.
Optional remarks R1–R6 (a Hoeffding constant, not chased; [KoL] 10.2′ on enlarged cubes, accepted as in the [KU] audit; d ≥ d_1
suffices for the covariance part; the Fubini–Study comparison of §18; two bibitem completions, Anc20 = JEMS 26 (2024) and ANW25 vol.
30; DLM06/MM07 numbering).

**Literature (audit §4): NEW AS FAR AS WE CAN TELL**, for m ≥ 2 outside Kostlan's ensemble (for Kostlan the double cover is item (10)),
and for m = 1 on every real curve with every real positive metric. GW11 Theorem 2 is effective only for ε(d) ≫ √(log d) (its closing
question concerns the maximal regime); Anc21 Theorem 1.1 is super-polynomial only, and its Remark 1.2 calls the exponential bound work in
progress; the habilitation, AGLS25, DL22, Anc20 and Bayraktar–Karaca are rarefaction or polynomial results; arXiv:2604.18350 gives
expectations only. For Kostlan with m = 1, ANW25 (Aguirre–Nguyen–Wang) Theorem 2.9 gives the two-sided bound at speed √n/log^{D_2} n on
[−C_E√n, C_E√n]; part (e) removes the logarithm for Gaussian coefficients, which settles the open parenthesis in the sheet's Previous
results. No new probabilistic method: the proof is that of item (10) with the Bergman-kernel decay of MM15 in place of Kostlan's
Gaussian decay, plus the local and mean inputs of item (15).

**Numerics (evidence only):** the constructor's code reran byte-identically (15 s). The audit's own check uses a real metric on ℂP^1
that is neither toric nor real analytic: the normalised diagonal stays bounded at complex points while the unnormalised one grows to
10^18–10^22 (negative control); the off-diagonal decay is exponential in √d·dist; the Kac–Rice mean equals (1/π)·length_g·√d within
0.2% for d = 40–320 (negative control with g_ω: ratio √π).

**Sheet text:** audit §6 (header and Answer-box clauses, item (N), proof in brief, credit, the Previous-results update, the Still-open
change, the audit-record line, optional bibitem completions for ANW25 and Anc20; no new bibitem).

## Blind reconstruction A (bc-8e112792; level 1, brief `blind_statements_A.md`; final 2026-12-21 10:51 PT)
`blind_reconstruction_A.md` (md5 7deb7c02…, 584 lines); code `code_blind_A/` (`lit_search.py`, `lit_search2.py`, `toric_m1.py`). No
forbidden file was opened (reading record in the file).

**Verdicts:** P1–P5 VALID (own proofs); P6 VALID as far as the searches reach. No contradiction to any claim.

**Route** (different from the constructor's in the two main steps):
- The item-(10) skeleton (cells of size s/√d, truncation at M, joint tails of cell and face counts via Taylor polynomials, refined
  Bézout, minimal faces, Jensen on edges, the summation lemma).
- The bulk of the cells by Gaussian isoperimetry at speed d^{m/2}, from the mean and the lower tail of item (15), a
  Plancherel–Pólya inequality at scale d^{−1/2} and a deterministic stability lemma; bad cells the same way, with a uniform Bulinskaya
  bound. This replaces the finite-range decomposition and Hoeffding's inequality.
- Suprema at complex points by a Gaussian quadratic form, Σ(Ψ*)² ≤ C⟨ξ, Tξ⟩ with 0 ≤ T ≤ I and tr T ≤ C|S|, using only the on-diagonal
  Dai–Liu–Ma asymptotics and the sub-mean-value inequality there: no off-diagonal Bergman estimate at complex points (the constructor's
  Lemma K_X is not needed).
- Holomorphic real charts with real frames normalised at real points, plus seams; values and gradients non-degenerate by the
  near-diagonal limit and decorrelated at real points by Ma–Marinescu (arXiv:1310.3776, Thm 0.1; hypotheses checked in the source).
- The speed √d comes only from the cell-count tails e^{−ck^{1/m}}; P2 from a δ-fine subdivision (tails e^{−ck^{1/(m−1)}}); P3 from
  Ñ ≤ 2N and Ñ^{≥δ} ≤ 2N^{≥δ} for large d; P4 with item (15); P5 (m = 1) without seam or grid faces, edge counts by Jensen.
- P6: 34 arXiv queries plus abstracts, and the literature check of item (15); closest are Ancona (IMRN 2021; not exponential),
  rarefaction results (counts far above the mean), AGLS25 (volumes, polynomial), ANW25 Thm 2.9 (one-variable Kostlan only).
Weakest points it flags: the uniform C² local limit at an arbitrary real base point (imported from the item-(15) blind and its
chain-rule step); derivatives of cross-covariances through Ma–Marinescu with k ≤ 2; (T1) for k ≥ 3 and (T2) inherited from the item-(10)
blind. Numerics (evidence only): a toric non-Fubini–Study metric on ℂP^1, m = 1, d = 64–4096: E N_d/(V_d/π) = 0.997 → 0.9994,
sd ≈ 0.78 d^{1/4}, upper-tail frequencies consistent with moderate deviations at speed √d.

## Coordinator verdict (2026-12-21 10:53 PT): VERIFIED
Both checks passed. The hostile audit (VALID WITH FIXES; F1–F4 local, none changes a statement or a speed) and the blind
reconstruction (P1–P5 VALID by its own proofs, P6 VALID as far as the searches reach) agree on every claim, and the blind reached
the result by a different route in the two main steps (Gaussian isoperimetry for the bulk; a Gaussian quadratic form, with on-diagonal
kernel asymptotics only, at complex points), which also covers the constructor's Lemma K_X by other means. The weak points the blind
flags are imports from verified files (items (10) and (15)) that the hostile audit checked against the constructor's uses.
Constructor-file corrections: F1–F4 (texts in audit §2), recorded here; the sheet text is audit §6.
Recorded as N095 item (22) (header, Answer box, item, proof in brief with a sentence on the blind reconstruction, credit, Previous
results for m = 1, Still open, audit record, bibitems ANW25 and Anc20 completed). Credit: new as far as we can tell for m ≥ 2 outside
Kostlan's ensemble and for m = 1 outside Kostlan's ensemble; for one-variable Kostlan, ANW25 Theorem 2.9 up to a power of log, which
(22) removes for Gaussian coefficients; no new probabilistic method. TARGET CLOSED.
