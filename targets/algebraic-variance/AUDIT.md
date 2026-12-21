Curated by Paata Ivanisvili

# Audit record — target `algebraic-variance` (N094: real algebraic ensembles on a real projective manifold)

## Constructor A (bc-a30cd328; eighth pass, rank 2; final 2026-12-21 06:36 PT)
`constructor_A.md` (md5 f7898082…, 883 lines; no code). STATUS: PROVED.

**Setting:** X is a smooth real projective manifold of complex dimension m ≥ 2 with ℝX ≠ ∅, and (L, h) is a real Hermitian line
bundle of positive curvature. s_d is the standard Gaussian section of L^d, and N_d is the number of components of Z(s_d) ∩ ℝX.

**Claims:**
- Theorem A: Var N_d ≤ C d^{m/2} for all d ≥ 1. This transplants `targets/kostlan-variance/` (the N096 variance identity, the
  jumps, the two-point Kac–Rice bound and the time integral of the second eigenvalue), with Bergman-kernel asymptotics in place of
  the Kostlan computations.
- Theorem B: Var N_d ≥ c d^{m/2} for d ≥ d_0, with non-effective constants. This transplants the blind route of
  `targets/kostlan-variance-lower/`, with Bergman peak sections as the bumps. Without antipodal symmetry the jump is exactly ±1 at a
  Morse-index-0 crossing. A transversality argument (Claim 8.1) replaces semialgebraicity of the discriminant.
- Corollary C: Var N_d ≍ d^{m/2} ≍ E N_d, where E N_d ≍ d^{m/2} is due to Gayet–Welschinger.
- Corollary D: the same bounds hold for the number of nodal domains.
- Supporting results:
  - Lemma 4.1 (finiteness, by Hardt's theorem);
  - Proposition 5.1 (one- and two-point non-degeneracy, uniform in d down to the diagonal);
  - Lemma 5.2 (jet-Gram);
  - Lemmas 6.1–6.5;
  - Theorem P;
  - Proposition 7.2.
- Kostlan comparison:
  - K1: Var N ≍ n^{m/2} for Kostlan hypersurfaces of ℝP^m;
  - K2: for m = 2, Var N(𝕊²) = 4 Var N(ℝP²) exactly;
  - K3: for m ≥ 3 there is no such identity;
  - K4: an exact relation for m ≥ 3 is open.

**Inputs:** the Bergman inputs are stated in §2, from Letendre (TAMS 2019), Dai–Liu–Ma and Ma–Marinescu (Math. Ann. 2015). The
Bochnak–Coste–Roy theorem numbers were given from memory, and the file flags this.

**Other notes:**
- Literature, by the constructor: NEW AS FAR AS WE CAN TELL (§11).
- The proposed sheet text is in §12. Its number, N094 item (4), clashes with the proposal of `targets/trig-variance-lower/`.
  Items are numbered in the order they are verified.

**Checks launched 06:45 PT:**
- hostile audit A (bc-991be565), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-6aa19ef9), level 1, from `blind_statements_A.md` (claims G1–G5).

## Blind reconstruction A (bc-6aa19ef9; level 1; finished 07:25 PT)
`blind_reconstruction_A.md` (md5 f789e64c…, 627 lines); code in `code_blind_A/` (`tp_kostlan_check.py`, `g5_openalex_citers.py`).
The reading record is at the top of the file; no forbidden file was opened.

**Verdicts:**
- G1 (Var N_d ≤ C d^{m/2}, all d ≥ 1): VALID. It adapts the heat-flow identity and two-point Kac–Rice bound of [KV]; for small d,
  N_d is bounded by Hardt's semialgebraic triviality.
- G2 (Var N_d ≥ c d^{m/2}, d ≥ d_0): VALID, non-effective constants, by the blinking-oval argument of [KVL] with Bergman inputs.
  With Gayet–Welschinger's E N_d ≍ d^{m/2} (checked in the originals, same ensemble), Var N_d ≍ d^{m/2} ≍ E N_d.
- G3 (nodal domains): VALID, from the deterministic bound |Ω_d − N_d − b_0(ℝX)| ≤ b_1(ℝX; F_2) (dual graph, mod-2 intersection
  numbers) and Minkowski's inequality.
- G4(a) (m = 2): VALID. N(f_n) = 2N_n − 1{n odd} almost surely, so the variance on 𝕊² is 4 times the variance on ℝP².
- G4(b) (m ≥ 3, even n ≥ 4): VALID. Explicit polynomials show that 2N_n − N(f_n) equals 2 on one open set and 0 on another.
- G5: NEW AS FAR AS WE CAN TELL. Ten web searches, OpenAlex keyword queries, and a screen of all 218 works citing Nazarov–Sodin 2016 or
  four Gayet–Welschinger papers (79 keyword hits, 12 abstracts, 4 full texts). Closest in print: variances of volumes (Letendre;
  Letendre–Puchol; Ancona–Letendre for m = 1); component-count fluctuations only for stationary fields on ℝ^d; NS20 on 𝕊².

**Two-point non-degeneracy uniform down to the diagonal** (its Proposition TP): exponential decay far away (Ma–Marinescu), positive
definiteness of the Bargmann–Fock two-point matrix on a compact annulus, and a Taylor expansion in rescaled charts near the diagonal
(interlacing and the Bargmann–Fock 3-jet). Kostlan numerics on ℝP^m agree for n = 16 to 10⁴.

**Weak points it lists:**
- the adaptation of [KV]'s finite-dimensional machinery (area formula with (det Γ)^{−1/2}, jumps ≤ 1, Hardt boundedness);
- G2 is the longest chain ([KVL] Steps 1–8 with substitutions, finitely many discriminant crossings);
- the Bergman asymptotics are needed in C⁸ on balls of radius 4/√d;
- two routine steps of its own (restricting Ma–Marinescu to ℝX × ℝX; extrinsic versus intrinsic distance);
- G5 is a search, not a proof.

**Verdict:** waits for hostile audit A (bc-991be565).

## Hostile audit A (bc-991be565; finished 07:29 PT)
`audit_hostile_A.md` (md5 c6cf3ba4…, 437 lines); code in `code_audit_A/` (three scripts and their outputs). The audited file is
unchanged (md5 f7898082…).

**Overall:** both theorems hold and no proof has a gap. Five required fixes: F1–F3 are local and change constants only; F4–F5 concern
the sheet text.

**Verdicts:**
- Theorem A: VALID WITH FIXES (F1, F2, F3). Theorem B: VALID WITH FIXES (F3). Corollary C: VALID WITH FIX F4 (numbering only).
  Corollary D: VALID.
- Proposition 5.1: VALID WITH FIXES (F1, F2, F3). Lemma 4.1, Lemma 5.2, Lemmas 6.1–6.5, Theorem P, Proposition 7.2, Lemmas 7.1, 7.3,
  7.4, Claim 8.1, Lemma D′, (E1)–(E2), K1–K3: VALID.
- Inputs (I1)–(I6) checked against the sources, including the Bochnak–Coste–Roy theorem numbers (9.3.2, 2.4.4, 3.4.4). Every
  property of the Kostlan setting used by the transplanted proofs has a valid replacement (audit §3).

**Required fixes:**
- F1 (Prop. 5.1(a) and the uses of Θ): ‖A_x − I‖ ≤ ½ does not give det Cov(∇F | F) ∈ [½, 2] when m ≥ 2. Require C_1/d ≤ 1/(2m),
  or carry Θ ∈ [2^{−m}, (3/2)^m].
- F2 (Prop. 5.1(b)): apply the Bergman C^k bound with k = a + b for each entry, not with k = 2.
- F3 ((I4) and its uses): the exponential decay must use the distance of X, not the intrinsic distance of ℝX, which is infinite
  across components; ℝX can be disconnected even for connected X (a real cubic surface with ℝX = ℝP² ⊔ 𝕊²). Across components the
  distance of X is at least δ_0 > 0, and the factor e^{−C′√d δ_0} beats every polynomial factor. No structural change.
- F4 (sheet): cite [GW16, Theorem 1.1] (journal numbering; "Theorem 1" on arXiv), and complete the data of GW16 and MM15.
- F5 (sheet): N094 already has item (4), so this is item (5).

**Optional remarks:** R1–R8, none blocking. R7: the threshold d ≥ d_1 cannot be removed (O(2,4) on ℂP¹ × ℂP¹ is degenerate along
a coordinate circle), so Lemma 4.1 is needed for small d.

**Numerics (evidence only):** on ℝP² the normalized two-point determinant converges to the Bargmann–Fock value of Lemma 5.2
(det Ŝ/ρ^{10} → 1/12); the identities of K1–K2 held in all 2400 Kostlan samples on 𝕊² (n ≤ 25).

**Novelty:** AGREE, new as far as we can tell (about 47 arXiv queries, citation lists of GW14, GW16, NS20, BMM22 and BMM25, web
searches). Nuance: for Kostlan curves in ℝP² the item is equivalent to item (1) via K2; for Kostlan in ℝP^m, m ≥ 3, it is new as a
statement, but its proof is that of (1) without the antipodal pair; the general (X, L, h) is new.

**Sheet text:** the constructor's §12 is accepted with F4 and F5; the accepted LaTeX is in audit §9.

## Coordinator verdict (2026-12-21 07:32 PT)
**VERIFIED: Theorem A (Var N_d ≤ C d^{m/2} for d ≥ 1), Theorem B (Var N_d ≥ c d^{m/2} for d ≥ d_0, non-effective constants),
Corollary C (Var N_d ≍ d^{m/2} ≍ E N_d) and Corollary D (nodal domains), for every smooth real projective manifold of complex
dimension m ≥ 2 with ℝX ≠ ∅ and every real Hermitian line bundle of positive curvature; and K1–K3 (the Kostlan comparison).**

**Both checks pass:**
- Hostile audit: VALID WITH FIXES, no gap. F1–F3 change constants only and concern the constructor file; F4–F5 are applied to the
  sheet.
- Blind (level 1): G1–G4 VALID with its own proofs, including its own two-point non-degeneracy and nodal-domain bound; G5 NEW AS FAR
  AS WE CAN TELL.

**Records:** N094 sheet item (5), from audit §9 with F4 and F5, plus:
- one sentence on nodal domains in the proof in brief (the exact sequence of the pair (ℝX, Z), as in Corollary D and the blind's G3);
- the audit's novelty nuance (Kostlan with m = 2 is equivalent to (1); Kostlan with m ≥ 3 follows the proof of (1));
- in "What remains", K4 as a relation between the variances (the constructor's wording), not the counts;
- the audit's K2 numerics line, the header summary and the audit-record line.

**Credit, as recorded:** the expectation E N_d ≍ d^{m/2} is Gayet–Welschinger's; the Bergman inputs are Dai–Liu–Ma and Ma–Marinescu, as
collected by Letendre; both proofs are those of item (1); new are the general (X, L, h), the two-point non-degeneracy of the rescaled
Bergman kernel uniformly down to the diagonal, and the transplant.

**Open:** constructor version 2 with F1–F3 (and the optional remarks), to be confirmed by the auditor. The kostlan-variance-limit
claim, if verified, becomes item (6).

## Constructor version 2 (bc-a30cd328; final 07:47 PT)
`constructor_A.md` version 2: md5 520bddfa…, 958 lines. Version 1 (md5 f7898082…, 883 lines) is recorded in its new "Version 2 changes"
section. No theorem statement changed.
- **F1:** the threshold is now C_1/d ≤ 1/(2m). Proposition 5.1(a) proves Θ = det Cov(∇F | F) ∈ [1/2, e^{1/2}] ⊂ [1/2, 2] (the inverse
  Schur complement is a compression of A_x^{−1}; Bernoulli's inequality), and its three later uses cite it.
- **F2:** (I4) is applied with k = a + b to each entry.
- **F3:** (I4) is stated with the distance d_X of X, as in [MM15]; the false comparability parenthesis is removed. A new §2 paragraph
  adds d_X = ρ_g below the injectivity radius, ρ_g ≤ K d_X within each component, and d_X ≥ δ_0 > 0 across components. Every decay bound
  carries e^{−c_* ρ̂_d}, with ρ̂_d = √d·δ_0 across components, so every cross-component term is at most C d^{m/2} e^{−c_* δ_0 √d}.
- **F4, F5:** §12 is a short note plus a verbatim quote of the recorded sheet block (checked line by line by script); (I5) and
  Corollary C cite [GW16, Theorem 1.1]; §14 completes the data of GW16 and MM15.
- **R1–R8** applied. R7 adds an example (O(2,4) on ℂP¹ × ℂP¹ at d = 2) showing the threshold d ≥ d_1 cannot be removed.

**Version 2 CONFIRMED WITH REMARKS** by the hostile auditor (bc-991be565) at 07:57 PT: `audit_hostile_A.md` §"Confirmation of
version 2" (file now md5 b66cb04f…, 568 lines; 131 lines appended, nothing earlier edited).
- F1–F3 are fixed, with every application of the new distance facts checked; F4–F5 are fixed (the §12 quote matches the sheet block
  as recorded in commit fd7630c6, by script); R1–R8 are carried out, and the new remark R7 is correct.
- The full diff of version 1 against version 2 (42 hunks) has no edit outside the "Version 2 changes" list. No statement of Theorems
  A and B, Corollaries C and D, K1–K4 or Claim 8.1 changed, and sheet item (5) is unaffected.
- Remarks, none blocking:
  - the holomorphic-case theorem of [MM15] is Theorem 3.1 of arXiv:1310.3776, as version 2 says; the audit's "Theorem 4.1" was wrong;
  - commit a41c495f (item (6)) later corrected the last sentence of the remark after item (5) and the "What remains" bullet, so the
    constructor's §12 quote is the block as recorded in fd7630c6;
  - the auditor checked the corrected odd-n sentence independently by a mod-2 homology argument; it settles the constructor's K4 for
    odd n.

**Bookkeeping request sent 08:01 PT** to the constructor (bc-a30cd328): label the §12 quote "as recorded in commit fd7630c6" with a
pointer to a41c495f, and add a note to K4 for odd n. These are labels and notes only, checked by the coordinator against the diff.

**Version 2.1 (08:04 PT; md5 f971948f…, 978 lines), checked by the coordinator against the diff of version 2:** 22 inserted and 2
changed lines, exactly the two requested edits (the §12 label with the pointer to a41c495f; the K4 note for odd n, with a correct
mod-2 homology argument) plus the version note and the log line. No statement changed. **Target closed.**
