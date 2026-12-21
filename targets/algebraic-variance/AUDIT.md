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
