Curated by Paata Ivanisvili

# Audit record — target `ns09-lower-tail` (N095: credit check of the lower-deviation half of NS09; lower tails at the volume speed)

## Task (launched 07:06 PT, bc-eef35e70)
The blind reconstruction of `trig-lower-tail` (Remark 4) suggested that the recorded lower tails at the volume speed (N095 items (1),
(8), (11), and the paper `paper/nodal-concentration-bf`) also follow from the lower-deviation half of the argument of Nazarov–Sodin
(NS09), once Σ_cubes sup|h|² ≤ C‖h‖²_H on the Cameron–Martin space. The worker was asked to write that proof, to say which recorded
items it reproves, to search the literature, to try the converse (an unbounded spectral density should rule out the volume speed), and
to propose credit changes. No recorded text changes until this is verified.

## Constructor A (bc-eef35e70; final 2026-12-21 08:01 PT)
`constructor_A.md` (md5 98063993…, 782 lines) and `code_A/lemmaK_check.py` (evidence only). STATUS: COMPLETE.

**Claims:**
- Theorem 1 [proved]: a criterion. Assume (CM): Σ_{k∈ℤ^m} sup_{k+[0,1]^m}|h|² ≤ C_CM‖h‖²_H for every h in the Cameron–Martin space H.
  Then the lower tail P*{N_S(R; F − ℓ) < κ vol(RS)} ≤ e^{−c vol(RS)} holds for every level ℓ, every bounded open convex S ∋ 0 and every
  κ < ν^♯(ℓ), with c independent of S and prefactor 1. Outer probability needs only continuous paths; (ρ1′) and (ρ3) give
  measurability and ν^♯ = ν.
  - The proof is NS09's lower-deviation step without the exceptional set. Only "witnessed" components are counted (a connected open V
    with |F| > μ on ∂V and a sign change inside V), so they survive every perturbation of sup norm ≤ μ. The witness count is truncated
    per tile, and the median is replaced by a reverse-Markov set.
  - No decay of correlations is used.
- Proposition 2 [proved]:
  - (CM) holds for q*W when ∫ sup_{|y|≤1}|q(x + y)| dx < ∞, and when the spectral density lies in the amalgam space W(L^∞, ℓ¹);
  - (CM) implies a bounded spectral density;
  - a bounded density alone does not imply (CM).
- Theorem 3 [proved]: Kostlan's ensemble on 𝕊^m, every m ≥ 1, every level, every open U: lower tail at speed n^{m/2}. Inputs: Gaussian
  isoperimetry for the Bombieri norm, a Fock-space mean-value bound (Lemma K), and local convergence to Bargmann–Fock.
- Remark 7.4 [proved]: the band-limited limit fields of Beliaev–Muirhead–Wigman (α < 1) satisfy their nodal lower concentration
  property in exponential form at the volume speed. Remark 7.5 [conditional]: the ensembles Φ_T themselves on compact manifolds,
  conditional on a Plancherel–Pólya inequality for spectral subspaces and a uniform C¹ local Weyl law (this is the tenth-pass target
  `bandlimited-lower-tail`).
- Theorem 4 (converse):
  - (a) [proved]: if ρ(B_r(0))/(r^m log(1/r)) → ∞, then P{N = 0} ≥ e^{−o(R^m)}. This is the argument of item (11)'s sharpness part,
    so no novelty is claimed for (a);
  - (b) [conditional on a Kac–Rice upper bound]: for m ≥ 2 and C² paths, if ρ has no bounded density on some bounded open set, then
    P{N < ε vol} = e^{−o(R^m)} for every ε > 0;
  - (c) [heuristic]: the m = 1 analogue.

**Verdicts on the recorded items (constructor):**
- The lower-tail inequalities of items (1), (8) and (11) are reproved completely, under weaker hypotheses: for (1) and (11), every level
  and ∫ sup_{|y|≤1}|q(x + y)| dx < ∞; for (8), every m ≥ 1, every level and every open U.
- Not reproved: the optimality parts of (8), item (10), and for (11) the existence and positivity of ν(ℓ), McAuley's almost-sure law and
  the sharpness statement.
- No recorded item turns out to be known, and no recorded proof is wrong. All three stay NEW AS FAR AS WE CAN TELL, but their credit
  lines should say that the lower tail also follows from the lower-deviation half of NS09 (§9.2), and the paper
  `paper/nodal-concentration-bf` should get a remark in its introduction (§9.3).
- Literature (§6): the isoperimetry-plus-persistence step is KNOWN for eigenfunction ensembles (NS09 Lemma 4.1, Sodin's notes Lemma 15,
  Rozenshein, Lakshmi Priya), always through an exceptional set. The volume-speed lower tail is KNOWN for m = 1 under a bounded
  continuous spectral density (BDFZ20 Proposition 1.3, another proof). NEW AS FAR AS WE CAN TELL: the use without an exceptional set for
  fields that are not eigenfunction fields in m ≥ 2, the criterion (CM), the Kostlan application, and the converse (b).
- Proposed sheet text: §9.4, as items (15)–(17) (numbers to be fixed when recorded).

**Open points (constructor, §10):** the Kac–Rice reference and hypotheses for Theorem 4(b); the gap between a bounded density and (CM);
densities unbounded only at infinity; m = 1 when |λ_∞| ≥ πν.

**Checks launched 08:15 PT:**
- hostile audit A (bc-23ee4aad, due about 10:20 PT), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-c433fae5, due about 10:45 PT), level 1, from `blind_statements_A.md` (claims Z1–Z7).

**Follow-up launched 08:15 PT:** the tenth-pass deferred rank 4, the lower-tail speed R^{2β−m} for long-range fields (upper bound
matching Proposition D of `rm-lower-tail`), by the scale-dependent form of Theorem 1 (bc-7fb583b9, `targets/longrange-lower-tail/`,
due about 10:45 PT). It must re-prove every step it takes from this file.
