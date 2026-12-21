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
