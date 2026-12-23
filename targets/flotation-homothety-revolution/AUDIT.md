Curated by Paata Ivanisvili

# AUDIT — target `flotation-homothety-revolution` (N123; seventeenth pass; 21 December 2026, PT)

## Constructor A
`constructor_A.md` (md5 b66410070b2338a9e0959671ea900f3f at 16:27 PT). `code_A/` is evidence, unless the report says otherwise.

The homothety conjecture for the bodies of flotation and of buoyancy, for one density, for origin-symmetric convex bodies that are invariant under O(p) × O(q).

**Launched 16:25 PT:** hostile audit A (bc-74e11cb1) and blind reconstruction A at level 1 (bc-67057cda; claims in `blind_statements_A.md`), due 17:40 PT. Nothing is recorded before both have passed.

## New version of the report (16:36 PT): Theorem 3, the plane without an axis of symmetry
`constructor_A.md` changed at 16:30 PT (md5 06c6374cdad84f79db43fbf976db91f4). Sections 1–6 (Theorems 1 and 2) are the same text as before. New: Theorem 3 with Section 7: an origin-symmetric planar convex body K with K_δ = λK for one δ ∈ (0,|K|/2) is an ellipse. If it is correct, it answers the Question of the sheet.

**Launched 16:33 PT, for Theorem 3 only:** hostile audit B (bc-4e3b5e4f), blind reconstruction B at level 1 (bc-23ab9e25) and a second blind reconstruction C (bc-4f5ae4b0); claims in `blind_statements_B.md`. The task of C contained, besides the statement, a hint on the method (look at the action of SL(2) and at an extremal position), so C is not a pure level-1 reconstruction. The coordinator read the
proof line by line and found no gap; this does not replace the two checks. Nothing is recorded before they have passed.

## Verdict (21 December 2026, 17:06 PT)

**Theorem 3 (plane, K = −K, one density): VERIFIED.** It answers the Question of the sheet N123: yes.
- Hostile audit B (`audit_hostile_B.md`, md5 5592b100a37031c901e5a5554d9f3268): VALID, no gap; new as far as we can tell; wording fixes W1–W3.
- Blind reconstruction B (level 1; `blind_reconstruction_B.md`, md5 a404e9e7cb1add4e5fc400df0bc2cd96): VALID, own complete proof with quadratic forms and the Borsuk–Ulam theorem.
- Blind reconstruction C (`blind_reconstruction_C.md`, md5 f34550616a66e93ef8ea279767c1cbc6; its task contained a hint on the method): VALID, own complete proof with quadratic forms and the largest inscribed ellipse.

**Theorems 1 and 2 (bodies invariant under O(p) × O(q); flotation and buoyancy): VERIFIED.**
- Hostile audit A (`audit_hostile_A.md`, md5 5cba1bb609f23ff9ac4ea64f674d4003): VALID, no step needs a repair; five fixes of credits and wording. At density 1/2 Theorem 2 is the fixed point problem for the centroid body and is not new (plane: Petty; this class: an unrefereed preprint of November 2026).
- Blind reconstruction A (level 1; `blind_reconstruction_A.md`, md5 3eaa626589b0e58697effa752d9e5568): VALID, own proofs (identity for quadratic forms, maximum principle).

`constructor_A.md` (md5 now 1021ecacfd89fcd6997dab20575c9281): the fixes are applied (special case (b) of Theorem 1; new Section 13); no step of a proof was changed.

Checked once only, therefore not on the sheet: Theorem 3′ of audit B (K_δ = SK for a linear map S implies that K is an ellipse); `code_audit_A/buoyancy_unconditional.md`.
Recorded on the sheet N123 and in `problems.yaml` (solved) at 17:06 PT.

## Verdict on the extension to unconditional bodies (2026-12-21 17:47 PT): VERIFIED

Statement: let n ≥ 2 and let K ⊂ R^n be a convex body with an unconditional linear image. If B_δ(K) = λK for one δ ∈ (0, |K|) and some λ > 0 (B_δ(K) is the body of buoyancy), then K is an ellipsoid.

- Source: `code_audit_A/buoyancy_unconditional.md` (md5 1d16c0364931b7e0c3d610ba23f0444f), found during hostile audit A.
- Hostile audit U (`audit_hostile_U.md`, md5 b1f1a16c6d3f0583b051cc4b439cda9d): VALID for all n ≥ 2 and all δ; wording fixes only, applied on the sheet.
- Blind reconstruction U, level 1 (`blind_reconstruction_U.md`, md5 097b0e6e8f74ea79ce32dd975f6e7d90 at the time of the verdict): VALID with an own complete proof of the same type (two positive eigenfunctions of one nonnegative kernel), written before any literature was opened. The coordinator read it line by line.
- Known before: δ = |K|/2 (centroid bodies; unrefereed preprint of S. Chen, whose method the proof uses). New as far as we can tell for δ ≠ |K|/2.
- Recorded on the sheet N123, part (b) of the second theorem. It contains the earlier statement on the body of buoyancy of O(p) × O(q)-invariant bodies.
- Not on the sheet: the same for K = −K whose reflections have normals that span R^n (Section 7 of audit U and Section 6 of reconstruction U, two independent proofs). Hostile audit E of both was started at 17:46 PT.

## Fewer reflections (body of buoyancy, K = -K, normals of the reflections span R^n)
- Two independent proofs: Section 7 of `audit_hostile_U.md` and Section 6 of `blind_reconstruction_U.md` (written by two workers who did not see each other's files).
- Hostile audit E of both proofs by a third worker (bc-e04fc90d; `audit_hostile_E.md`, md5 9549da6439d1ef8c68ae8ab9363b2e18): both VALID, four fixes of wording. For delta = |K|/2 the statement is known (unrefereed preprint of S. Chen, Theorems 10.1 and 10.4); for delta != |K|/2 it is new as far as we can tell, and it says more than the theorem on unconditional bodies only for n >= 4.

**Coordinator's verdict (18:01 PT): VERIFIED** (two independent proofs and a hostile audit of both). Recorded on N123.

## Normals that span a hyperplane, n >= 4: VERIFIED (21 December 2026, 18:49 PT)
Statement: in the theorem "Fewer reflections" it is enough for n >= 4 that the normals span a subspace of dimension at least n-1.
- Source: Section 6 of `audit_hostile_E.md` (a remark of the auditor).
- Hostile audit F (`audit_hostile_F.md`, md5 c943d4f19bb2fefe46285be477d45190): VALID, no mathematical repair; the wording fixes F-2 to F-4 are taken over from `n123_text_R.tex`.
- Blind reconstruction F, level 1 (`blind_statements_F.md`, `blind_reconstruction_F.md`, md5 ae1c15770bc80947ffc71d8575ec4135): VALID with an own proof.
Recorded on the sheet N123. The paper `paper/flotation-homothety-symmetric` is unchanged.

## Note on priority (22 December 2026, 16:50 PT)
Theorem 3 (plane, K = −K, one density) was proved before by A. Vázquez Velasco, *Every centrally symmetric planar body homothetic to one of its floating bodies is an ellipse*, public draft of 14 December 2026 (commit af7a17066, uploaded 04:03 PT; unrefereed). Two readers checked that proof line by line (`catalog/recheck/deep_check_N123_A.md`, `catalog/recheck/deep_check_N123_B.md`); both found it complete and correct. Theorem 1 (bodies of flotation, O(p) × O(q)) is contained in a second text of the same author of the same day (commit 179835ddf; not checked by us), which allows products O(d₁) × … × O(d_k) with at most two d_i < 3. "New as far as we can tell" in the verdicts above is withdrawn for these two statements. Our proofs are later (21 December 2026), independent and different, and stay verified. Theorem 2 and the later results on the body of buoyancy are not touched. N123 is now listed as solved in the literature; `problems.yaml`: no longer solved here.
