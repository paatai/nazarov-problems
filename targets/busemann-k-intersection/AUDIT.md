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
