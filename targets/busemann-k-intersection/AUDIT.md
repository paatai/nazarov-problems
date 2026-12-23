Curated by Paata Ivanisvili

# AUDIT — target `busemann-k-intersection` (N118; fourteenth pass)

Origin: `targets/FOURTEENTH_PASS_BRIEF.md`, area D (Busemann-type inequality for k-intersection bodies, Koldobsky–Paouris–Zymonopoulou).

## Constructor A (bc-d67cdc25; delivered 13:44 PT)
`constructor_A.md` md5 59b3d808f52a4c73c9d0de36bab720ec, 470 lines; `code_A/` (evidence only).

**STATUS: PROVED** (constructor), a partial answer. Not verified yet.

**Theorems.** 1: |I_kK| ≤ |I_kB_K| for all origin-symmetric star bodies when k divides n and k < n/2, with equality only for centred ellipsoids. 2: the version for several
bodies with k_1 + … + k_l = n, l ≥ 3. 3: the reversed inequality when n − k divides n. 4: sharp dual quermassintegral inequalities for every k. 5: for all k < n/2 the
volume-radius ratio is at most 1 + O((log n/n)^{2/3}). 6: every k < n/2 for even n and bodies with a transitive symmetry in both halves. Method: a convolution formula and the
Brascamp–Lieb–Luttinger inequality. Open: k not dividing n, first case (n, k) = (5, 2).

**Launched about 14:10 PT:** hostile audit A (bc-857720a7), due 15:25 PT; blind A at level 1 (bc-563e57ba; claims C1–C8 in `blind_statements_A.md`), due 15:30 PT.

## Hostile audit A (bc-857720a7; 14:40 PT; `audit_hostile_A.md`, md5 7994538146be99601c29d2de3fcc9cc1)
**No fatal error; every theorem VALID** (Theorem A, Theorem 1 (a)–(c), Corollary 2, Theorem 3, Theorem 4 with its examples, Proposition 5, (8.1)). All steps were re-derived by hand; example (iii) of Theorem 4 has an independent proof through the Hopf map (Lieb's inequality on S⁴).
- **F1 (credit).** Two classes were known: k = 2 for circle-invariant star bodies in ℂ^m and k = 4 for star bodies in ℍ^m invariant under unit quaternions (Saroglou–Wannerer, Math. Ann. 393 (2025), Theorem 1.3 and Remark 1.2). **F2 (credit):** (8.1) with N/k = 2 follows from Parseval and Haddad–Ludwig. **F3 (wording):** approximation also in L¹.
  **F4:** sheet text `code_audit_A/n118_sheet.diff`.
- Novelty: new as far as the auditor can tell for general star bodies and k ≥ 2, and for Corollary 2, Theorems 3 and 4, Proposition 5.
- Numerics: no violation, also for pairs with k not dividing n.

## Blind reconstruction A, level 1 (bc-563e57ba; 14:40 PT; `blind_reconstruction_A.md`, md5 e0f3c42fd25a32a92d498d7b35d5bcff)
**C1–C7 VALID, each with a complete independent proof; C8 VALID WITH A CORRECTION** (the known special cases k = 2, unit complex numbers, and k = 4, unit quaternions, of Saroglou–Wannerer; the same correction as F1 of the audit).
The route is different in three places: the multilinear identity is proved with spherical-harmonic multipliers and dilation integrals; the equality cases are proved without Burchard's theorem (Steiner symmetrization along every direction and the ellipsoid of minimal volume);
the second bound in C5 comes from the sharp Hausdorff–Young inequality on ℝⁿ and a splitting at two levels. Remark: C4 for k | n follows from C1 and Hölder's inequality; its new content is k ∤ n.

## Coordinator's verdict (14:40 PT)
**VERIFIED** (hostile audit and blind reconstruction both passed). Recorded on N118 as a partial result (half): the conjecture holds for all star bodies when k divides n, with the equality cases; the asymptotic form holds for all k < n/2; the full conjecture holds for even n and
bodies with a transitive symmetry in both halves. Open: k ∤ n, first case (n, k) = (5, 2). The sheet uses the auditor's patch; the remark that I_kK exists for k = 2, 3 and smooth convex K of positive curvature is quoted from Gardner–Koldobsky–Schlumprecht (Theorem 1).
Paper: `paper/busemann-k-intersection/` (final since 21 December 2026, 16:26 PT). *Later result (22 December 2026): the conjecture is proved for all k < n/2, see `targets/busemann-k-intersection-52/AUDIT.md` and `paper/busemann-k-intersection-full`.*

**Addendum (14:44 PT).** The auditor revised Section 5 (novelty) of `audit_hostile_A.md` after the report; the verdicts, the fixes and the patch are unchanged. New md5 73023e0f0969f6526e71e8060f1c4c15. The constructor's report now starts with a note on the corrections F1–F3.

**Addendum (14:50 PT): final version of the blind reconstruction** (md5 bad504035af961a1d85f97d9ebca79ea). Verdicts unchanged: C1–C7 VALID, C8 VALID WITH A CORRECTION. New remark, now on the sheet: Question 3 of Koldobsky–Paouris–Zymonopoulou is printed for all 1 ≤ k ≤ n − 1; by the
reversed inequality its answer is negative for k > n/2 when n − k divides n, so the restriction k < n/2 in the later form of the conjecture is needed.
