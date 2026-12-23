# AUDIT — target `rm-lower-tail` (problem N095(a): the lower tail in every dimension m ≥ 2 and at every level)

Curated by Paata Ivanisvili.

## Constructor A (2026-12-21 05:43 PT)
`constructor_A.md` (md5 50d3a4f9…, 739 lines) and `code_A/check_elementary.py` (sanity checks of elementary inequalities, all
pass), by bc-b8c20a3b. STATUS: PROVED. The proof is the verified planar proof of N095 item (1)
(`paper/nodal-concentration-bf/`), run in ℝ^m with the dimension-free toolkit of the verified Kostlan lower tail
(`targets/kostlan-lower-tail/constructor_A.md` §9).

**Setting:** F = q*W with W white noise on ℝ^m, m ≥ 2. The hypotheses are:
- (W1_m): q ∈ C³ and ∂^αq ∈ L² for |α| ≤ 3;
- (W2_m): |q(x)| ≤ A(1 + |x|)^{−β} with β > m;
- (W3): q ≢ 0.

S is a bounded open convex set containing 0, and N_S(R; F − ℓ) is the number of components of {F = ℓ} contained in RS.
ν(ℓ) := lim_t t^{−m} E N(F − ℓ; open cube of side t).

**Claims (all tagged [proved]):**
- **Theorem A:** P{N_S(R;F) < (ν − ε)vol(RS)} ≤ 2e^{−c vol(RS)} for R ≥ R_0, in every m ≥ 2. The decay hypothesis is used only in
  the variance row sum (Lemma 5.1); no extra smoothness is needed in higher dimensions.
- **Theorem B (Bargmann–Fock on ℝ^m, every level):** P{N_S(R;F − ℓ) = 0} ≥ p_0^{(1+√m/(r_SR))^m vol(RS)}, with
  p_0 = P{min_{[0,1]^m}F > 0} > 0 (positive association: Pitt, Esary–Proschan–Walkup). So the speed R^m is optimal.
- **Theorem C (every level ℓ):**
  - (a) ν(ℓ) exists, equals sup_t t^{−m}E N(F − ℓ; cube of side t) by superadditivity, and 0 < ν(ℓ) ≤ C(q) uniformly in ℓ
    (NS16 Lemma 11 with a scaling; NS16 Lemmas 8, 10 and §5.8 at level ℓ);
  - (b) the lower tail at speed R^m at level ℓ;
  - (c) a.s. liminf N_S/vol(RS) ≥ ν(ℓ), and the L¹ law of large numbers in cubes;
  - (d) if q ∈ C⁵ with five L² derivatives: ν(ℓ) is McAuley's constant (arXiv:2601.04002, Theorem 2.2; hypotheses checked),
    with convergence a.s. and in L².
- **Proposition D (β > m is sharp):** for q_β = (1 + |x|²)^{−β/2} with m/2 < β ≤ m, P{N_S(R;F) = 0} ≥ ¼exp(−CR^{2β−m}log R)
  (β < m) and ≥ ¼exp(−CR^m/log R) (β = m). So Theorem A fails for these kernels, and β > 2 in sheet item (1) cannot be relaxed
  to β ≥ 2.
- **Remark 8.5(a) [proved]:** the "nodal lower concentration property" of Beliaev–Muirhead–Wigman (arXiv:1901.09000),
  with an exponential bound. Remark 8.5(b) is conditional on BMW19, Theorem 1.5(b).
- **Planner's note:** for ℓ = 0 it is confirmed with the correction β > 2 → β > m. For ℓ ≠ 0 it is confirmed in outcome but
  not as a corollary: ν(ℓ), its positivity and finiteness, and Bulinskaya's lemma at level ℓ are extra inputs, all proved.

**Literature, by the constructor:** new as far as we can tell for m ≥ 3, and for ℓ ≠ 0 in every m ≥ 2. The previous best
lower tails for these fields are Beliaev–Muirhead–Rivera's (arXiv:1811.08169, Corollary 1.6): speed R^{2m/(m+2)} for
Bargmann–Fock, polynomial for power-law covariances. McAuley's super-polynomial bounds need covariance decay faster than every
power and, for level sets in m ≥ 3, an arm-decay hypothesis unavailable at ℓ = 0. Proposed sheet item (11): `constructor_A.md` §13.

**Next:** a hostile audit (`audit_hostile_A.md`) and a blind reconstruction A from the statements-only brief
`blind_statements_A.md` (claims T1–T7).

## Blind reconstruction A (bc-2abe4b95; final 2026-12-21 06:16 PT)
`blind_reconstruction_A.md` (md5 5087fb98…, 550 lines) and `code_blind_A/` (t6_exponent.py, bf3_levels.py and their outputs).
Level 1, from `blind_statements_A.md` (claims T1–T7).
Reading record: the brief, `targets/ROLES.md`, the N095 sheet, the planar paper `paper/nodal-concentration-bf/main.tex`, and
§9 and the section headings of `targets/kostlan-lower-tail/constructor_A.md`. No other file of this folder, and not the
rm-upper-tail folder, STATE, PROGRESS or the planning notes. Sources (NS16, McA26, BMR20) in /tmp only.

**Verdicts:** no claim INVALID.
- T1 (Theorem A, and C(b) at every level): VALID. It runs the planar proof on F_r − ℓ:
  - truncation to range-4r independence, with tile means bounded uniformly in r;
  - Hoeffding over p^m residue classes;
  - few bad tiles by Borell–TIS, with a Schur-test row-sum variance proxy;
  - an ℝ^m flow-box stability lemma, and inradius geometry in place of perimeter bounds.
- T2 (Theorem C(a)): VALID. Existence by superadditivity. Finiteness uniformly in ℓ from a critical-point bound: each component
  has its own nodal domain, which contains a solution of ∇F = v; then the area formula. Positivity from a Cameron–Martin cosine
  bump at level ℓ. ν(0) is identified with the NS16 constant.
- T3 (Theorem C(c)): VALID (T1, Borel–Cantelli and monotonicity in R; L¹ from the a.s. bound and the convergence of means).
- T4 (Theorem C(d)): VALID, conditional only on McAuley's Theorem 2.2 (arXiv:2601.04002) being correct as stated; every
  hypothesis was checked.
- T5 (Theorem B): VALID (Cameron–Martin shift for p₀ > 0, Pitt association, and the unit-cube count from the inradius).
- T6 (Proposition D): VALID, with one Cameron–Martin direction and Borell–TIS for the independent remainder.
- T7: NEW AS FAR AS WE CAN TELL. The previous best is BMR20 Corollary 1.6 at every level and dimension (speed R^{2m/(m+2)} for
  Bargmann–Fock). Caveat: for compactly supported q, a speed-R^m lower tail follows from a short independence argument and may
  be folklore, though none was found in print.

**Answers to the brief's questions:**
- Three L² derivatives suffice in every m; only T4 needs five.
- β > m is used only in the uniform row-sum variance proxy (and to check McAuley's hypotheses in T4).
- The non-formal inputs at ℓ ≠ 0 are existence, finiteness and positivity of ν(ℓ), and Bulinskaya at level ℓ, all proved.
This matches the constructor's own account.

**Side remark by the blind (not used, not checked by the coordinator, not for the sheet):** BMR20's general inequality (1.8)
fails for finite-range covariances, though the rates in their Corollary 1.6 are unaffected.

**Numerics (evidence only):** the T6 exponents in m = 2, 3; positive level-component densities for 3D Bargmann–Fock at
ℓ ∈ {0, ±0.5, …, ±2}.

The coordinator verdict waits for hostile audit A (bc-5a94a7f4, running).

## Hostile audit A (bc-5a94a7f4; final 2026-12-21 06:19 PT)
`audit_hostile_A.md` (md5 2f1017d6…, 406 lines) and `code_audit_A/` (check_cov_decay.py and its output). It audited
`constructor_A.md` (md5 50d3a4f9…, 739 lines), which was unchanged at 06:19 PT. The auditor did not open the blind's files.
Sources (NS16, RV19, BMR20 v3, McA26 v2, BMW19, FFM26) were kept in /tmp.

**Verdicts:** no item INVALID.
- Every ledger claim is VALID:
  - Theorems A, B, C(a)–(d) and Proposition D;
  - Lemmas 3.1–3.3, 3.5, 3.8(c), 5.1 and 6.1, and Propositions 6.2, 8.1 and 8.2;
  - Remark 8.5(a) (optional wording fix) and Remark 8.5(b) (correctly tagged conditional);
  - the planner's note, and the numerics, which were re-run.
- The transplanted parts outside the ledger are VALID too: Lemmas 3.4, 3.6, 3.7 and 3.9, Corollary 3.10, Theorem 7.1,
  Proposition 8.3 and Remark 7.2.

**Priority checks:**
- Three L² derivatives suffice in every m: Kolmogorov–Chentsov with Gaussian moments of order 2m, and Morrey with p = 2m.
- β > m is used only in Lemma 5.1, the row-sum variance proxy for Borell–TIS.
- NS16 Lemmas 8, 10 and 11 and §5.8 transfer to level ℓ, uniformly in ℓ.
- McAuley's Theorem 2.2: its hypotheses hold, and its normalisation matches ν(ℓ).

**Must fix** (the auditor asked that the constructor's file stay as written; the fixes go into the sheet wording):
- F1, novelty, in three parts:
  - (i) For compactly supported covariances, speed R^m (and level ℓ, given a law of large numbers there) is routine from the
    RV19/BMR20 block argument run at a fixed block size above the range. It is folklore, so no novelty is claimed for it. It
    should be credited to the method, not to BMR20's (1.3), which read literally at a fixed scale fails for finite-range fields.
  - (ii) BMR20 gives speed R^{mα/(m+α)} for every covariance O(e^{−c|x|^α}).
  - (iii) The persistence lower bounds behind Proposition D follow from Feldheim–Feldheim–Muirhead (arXiv:2605.20587),
    Theorem 5. For β < m, their Theorem 3 with Example 2(1) gives the exact order R^{2β−m} log R.
- F2, precision:
  - (a) Add "for R ≥ R_0" to the q_β bounds.
  - (b) In "Still open", write "can fail", and add R^m/log R for β = m.
- Optional R1–R8. R1, R5 and R7 are applied on the sheet:
  - R1: optimality is claimed for the Bargmann–Fock field only;
  - R5: "bounded open U", and ν(0) is the NS16 constant of F;
  - R7: the credit of the planar item (1) gets the same finite-range caveat.
  R2–R4 and R6 concern the constructor's file, and R8 is informational.

**Novelty (auditor):**
- Theorem A for m ≥ 3 is new as far as we can tell for covariances that are not compactly supported, and essentially known
  (folklore) for compactly supported ones.
- Theorem C (ℓ ≠ 0, every m ≥ 2) is new as far as we can tell, with the same qualification.
- Proposition D: its consequence for component counts is new as far as we can tell; the persistence bounds behind it are known
  (FFM26).

**Process note:** the auditor accidentally moved about 1580 files out of the shared tool-output folder, which is outside the
repository, and put them back within about a minute. A later move of the same kind by another worker was reversed by the
coordinator at 06:21 PT, by copying the files back. Nothing in the repository was affected.

## Coordinator verdict (06:24 PT)
**VERIFIED: Theorems A, B, C(a)–(c) and Proposition D, and Theorem C(d) given McAuley's Theorem 2.2 (arXiv:2601.04002), whose
hypotheses both checks verified.**
- In every dimension m ≥ 2 and at every level ℓ, q*W with three L² derivatives and decay (1+|x|)^{−β}, β > m, has the lower tail
  at speed R^m.
- ν(ℓ) exists, and 0 < ν(ℓ) < ∞.
- β > m is sharp.
- For the Bargmann–Fock field the speed R^m is optimal at every level.

Both checks pass: the hostile audit found everything VALID, with fixes F1 and F2 to the wording, and the blind proved T1–T6
independently, with T7 new as far as we can tell and the same finite-range caveat.

**Records:**
- The N095 sheet gets item (11), from the constructor's §13 with F1, F2, R1, R5 and R7 applied. This touches the header, the
  Answer sentence, item (11), the proof in brief, the credits (including the finite-range caveat for (1)), "Still open", the
  audit line and the bibliography (FFM26).
- `problems.yaml`: our_status, short_title, and keywords (level sets).
- README.
- `constructor_A.md` stays as written.
- Not recorded: Remark 8.5 passed only the hostile audit. The blind's side remark on BMR20's inequality (1.8) is not checked.

**For the final rebuild:** the final paper `paper/nodal-concentration-bf/main.tex` says "As far as we can tell, Theorem 1.1 is
new" with no finite-range caveat. The sheet now carries the caveat; the paper sentence is flagged.
(Added on 22 December 2026, 20:50 PT: done in version 1.1 of the paper. The next line is history too: N095 is solved.)

N095 stays half (partial). Target closed.
