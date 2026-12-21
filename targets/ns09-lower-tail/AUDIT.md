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

## Hostile audit A (bc-23ee4aad; final 2026-12-21 08:54 PT)
`audit_hostile_A.md` (md5 4bac531a…, 753 lines); code in `code_audit_A/` (`lemmaK_audit.py`, `cm_audit.py` and outputs). Audited
`constructor_A.md` md5 98063993… (782 lines); the constructor's script was rerun and reproduced.

**Verdict: VALID WITH FIXES.** No claim is invalid, and no gap remains once the fixes are made.

**Verdicts:**
- VALID: Lemmas 2.2–3.4; Theorem 1 (including the 3^m tile overlap, the reverse-Markov bound and that c does not depend on S);
  Proposition 2(a)–(d) (the audit's numerics agree with (d)); Theorem 3; Lemmas 8.1–8.2; the verdicts V1, V8, V11 on items (1), (8),
  (11) (their lower-tail inequalities are reproved completely), and the law of large numbers for cubes.
- VALID WITH FIXES: Lemma K (F1), Remark 7.4 (F2), Theorem 4(a) (F4), Theorem 4(b) (F5; its tag can become [proved]).
- Correctly tagged: Remark 7.3 and Theorem 4(c) (heuristic), Remark 7.5 (conditional; F9).

**Required fixes:**
- F1: in Lemma K step (iii) the volume bound (2/π)^{m−1}s^m/m holds only for s ≤ π/2 (false at s = π for m = 2); the statement of
  Lemma K is unchanged.
- F2: Remark 7.4 and the proposed sheet item: Beliaev–Muirhead–Wigman count nodal domains in B(R), with the domain constant. Two lines
  are missing: N(F; B(R)) ≤ #domains (an injection into inner adjacent domains) and #domains ≤ N(F; B(R + 1)); both constants then
  equal ν(0), and Theorem 1 gives their property (1.11) in exponential form. Written out in the audit (§2, §4.6).
- F3: under the weaker hypotheses of §5.1 only "every κ < ν(ℓ) ∈ [0, ∞]" follows; 0 < ν(ℓ) < ∞ needs (W1)–(W3). The phrase "no kernel
  decay at all" contradicts the decay quoted in the same sentence.
- F4: Theorem 4(a): |λ·x| ≤ 1/4, not 1/8, and ε ∈ (0, ν) (the event is empty at ε = ν).
- F5: the Kac–Rice step of Theorem 4(b): either C³ paths (Azaïs–Wschebor 2009, Theorem 6.2 with Proposition 6.5(a), checked against the
  book) or C² paths with Sard for the Gauss map and a Fatou form of Kac–Rice (written out in the audit's §4.7). It must go into the
  target file before the sheet records 4(b).
- F6: remove "no decay of correlations" everywhere: (CM) forces a bounded spectral density, so the covariance is square integrable.
  Say "no mixing, no finite-range approximation, no rate of decay".
- F7: Lemma K is the standard mean-value inequality at scale n^{−1/2} (as in Gayet–Welschinger); drop it from the novelty list.
- F8: sheet text: ν(ℓ) ∈ [0, ∞] and κ < ν(ℓ), with c = c(κ, ℓ, F) independent of S and R_0 = R_0(κ, ℓ, F, S); define N(f_n − ℓ; U)
  and n_0; Theorem 4(b) as in F5.
- F9: the last sentence of Remark 7.5 ("on S^d and T^d both inputs are classical") is unsupported; cite exact statements or delete it.

Optional remarks R1–R11 (constant slips and citations). R9 confirms the scale-dependent form of Theorem 1, Remark (b) (used by
`longrange-lower-tail`), provided the per-tile mean bound is uniform over tiles.

**Literature and credit (audit):**
- KNOWN: the lower-deviation step with an exceptional set for eigenfunction ensembles (NS09 §4, Sodin's notes Lemma 15, Rozenshein,
  Lakshmi Priya); m = 1 under a bounded continuous spectral density (BDFZ20 Proposition 1.3); Lemma K in substance.
- NEW AS FAR AS WE CAN TELL: Theorem 1 without an exceptional set for fields that are not eigenfunction fields, m ≥ 2, every level (a
  routine adaptation with no new method, already in the record of item (13)); Theorem 3 at ℓ ≠ 0 or U ≠ 𝕊^m; Remark 7.4 (BMW state it
  as not known and conjecture it); Theorem 4(b).
- Items (1), (8) and (11) keep "new as far as we can tell"; replacement credit lines and sheet items are in the audit's §7.
- Limitation: no forward-citation screen (rate-limited); 24 arXiv-API queries and source reading.

**Version 2 requested 08:59 PT** from the constructor (bc-eef35e70): F1–F9 and the accepted remarks.

## Blind reconstruction A (bc-c433fae5; level 1; final 2026-12-21 09:05 PT)
`blind_reconstruction_A.md` (md5 033a82cf…, 657 lines) and `code_blind_A/z2d_example.py` (numerical illustration of Z2(d) only).
Reading: ROLES.md, the brief, the N095 sheet and third-party literature (in /tmp); no other file of this target, no other target
folder, no paper folder, no planning notes. (Early on it re-ran pdftotext in the shared /tmp/lit, regenerating identical files.)

**Verdicts:** Z1, Z2(a)–(d), Z3, Z4, Z5(a), Z5(b) and Z6 VALID, each with its own proof.
- Z1: robust counts, a reverse-Markov good set of probability ≥ δt^m/M (no mixing), (CM) bounds the cubes an H-shift of norm r can
  spoil by 3^m C_CM r²/a², then Borell's isoperimetry; c does not depend on S; ν(0) is the Nazarov–Sodin constant by NS16 Theorem 1.
  Beyond the claim: (ρ1′) with α > (m−1)/(m+1) suffices, and ν(ℓ) = ∞ is allowed.
- Z2: (c) with density ≤ 2(2π)^{−m}C_CM; (d) with an explicit example (ε_n = e^{−n}, blocks of n atoms on 2πℤe₁; an exact Poisson
  identity, checked numerically).
- Z3: its own Lemma K (Bombieri norm and the sub-mean-value property of |P|² on complex tangent planes), a packing lemma, local
  convergence to Bargmann–Fock and the portmanteau theorem.
- Z4: ν(0) < ∞ by Kac–Rice for critical points, ν(0) > 0 by a bump in H, a shift and Anderson's inequality; the tail from Z1.
- Z5(a): with ½ in place of ¼, for R ≥ 2 (agrees with F4 of the audit).
- Z5(b): VALID UNCONDITIONALLY by its own route: the Gauss map of a compact level component is onto S^{m−1}, so N ≤
  |S^{m−1}|^{−1}∫|curvature| (Lemma G), and a first-moment bound for the shifted field via co-area and Gaussian regression (Lemma KR);
  no Kac–Rice upper bound is needed. This independently confirms Theorem 4(b), which the audit made unconditional by another route (F5).
- Z6: Z1 + Z2(a) give the displays of items (1) and (11) at every level, with c independent of S and no factor 2; Z3 gives item (8).
  Not given by Z1–Z3: ν(ℓ) < ∞ (from Lemma KR), ν(ℓ) > 0 for ℓ ≠ 0 (sketched), almost-sure and L² convergence, sharpness for
  β ∈ (m/2, m] (it follows from Z5(a)), optimality for Bargmann–Fock at every level, the optimality parts of item (8).

**Literature (blind, 8 searches and targeted reading):** agrees with the constructor and the audit on Z1 (NEW for fields that are
not eigenfunction fields, m ≥ 2; best printed speeds s in RV19 and s^{2d/(d+2)} in BMR20), Z3 (NEW for m ≥ 2; m = 1 essentially
KNOWN up to a logarithm, Aguirre–Nguyen–Wang Theorem 2.9) and Z4 (NEW; BMW19 §2.1.3). New credit points:
- Hegde, *Critical point holes in smooth Gaussian fields*, arXiv:2612.12353 (December 2026; coordinator checked the abstract page,
  Theorem 1.3 and Lemma 4.1). Lemma 4.1 (a restriction estimate for derivatives of Cameron–Martin functions over balls, combined
  with a local Sobolev bound) is a close relative of (CM) and Proposition 2, used there for critical-point holes. Theorem 1.3
  (compactly supported s-Ahlfors-regular spectra: −log P{no critical point in B_R} ≤ CR^s(log R)^{d+1}) gives special cases of
  Theorem 4(b) at the better rate e^{−R^{s+o(1)}}, since a compact component of Z(F) inside RS encloses an extremum of F.
- Lakshmi Priya, Theorem 1.8 (m = 2, a positive C⁵ density on the unit circle: P{N_R/πR² ≤ κ} ≥ e^{−C_κR}) is another special case
  of Theorem 4(b); her Lemma 5.1 is another restriction estimate of the (CM) kind.
- So Theorem 4(b) is NEW AS FAR AS WE CAN TELL only in its generality (every ρ without a locally bounded density, m ≥ 2).

**Sent to the constructor 09:07 PT** for version 2: cite Hegde (Lemma 4.1 next to (CM) and Proposition 2; Theorem 1.3 with the
enclosed-extremum remark as special cases of Theorem 4(b)) and Lakshmi Priya Theorem 1.8 and Lemma 5.1.

## Constructor version 2 (bc-eef35e70; saved 2026-12-21 09:19 PT)
`constructor_A.md` rewritten in place (md5 20d99f50…, 1088 lines; v1 98063993…, 782 lines), with a "Version 2 changes" table.
- F1–F9 applied: Lemma K for radii ≤ π/2 (at most one ball above); new Lemma 7.4a (N(F; B(R)) ≤ #domains ≤ N(F; B(R + 1)), so BMW's
  constant is ν(0) and Remark 7.4 concludes for nodal domains); ν(ℓ) ∈ [0, ∞] under the weaker hypotheses; Theorem 4(a) constants;
  new Lemma 8.3 (the audit's route B: Sard for the Gauss map, averaging over directions, a Fatou form of Kac–Rice; C² paths), so
  Theorem 4(b) is tagged [proved]; "no decay of correlations" dropped; Lemma K called standard (Gayet–Welschinger); the sheet text is
  the audit's §7.4 text; Remark 7.5's last sentence deleted.
- R1–R11 accepted.
- C1 (Hegde, arXiv:2612.12353): Lemma 4.1 with Lemma 3.7 / Corollary 3.8 cited next to (CM); Proposition 2 no longer claimed as new;
  the architecture of Hegde's proof of his Theorem 1.1 is noted as the same as Theorem 1's; Theorem 1.3 recorded as special cases of
  4(b), whose novelty now reads "in this generality". C2 (Lakshmi Priya): Theorem 1.8 a special case of 4(b) (d = 2), Lemma 5.1 a
  (CM)-kind restriction estimate.
- Constructor's own statement: no blind file opened, no git writes.

**Confirmation requested 09:21 PT** from the hostile auditor (bc-23ee4aad): Lemma 8.3 and the rewritten proof of (∗) line by line,
Lemma 7.4a, C1 and C2 against the sources (and whether Theorem 1's own credit should name Hegde), the final LaTeX for items (16)–(18)
and the credit sentences of items (1), (8), (11), and the rest of the diff.

## Confirmation of version 2 (bc-23ee4aad; 09:21–09:37 PT): CONFIRMED WITH REMARKS
`audit_hostile_A.md` §9 and progress log appended (new md5 436de5b0…, 1215 lines); version 2 (md5 20d99f50…) unchanged during the check.
- Lemma 8.3 and the rewritten proof of (∗) confirmed line by line (Sard for the Gauss map, joint measurability, area formula with
  Fatou, uniform constants): Theorem 4(b) is proved with C² paths. Lemma 7.4a and the BMW conclusion confirmed (BMW19 (1.11) asks for
  o(R^{−d}) for nodal domains in B(R); Theorem 1 gives an exponential bound).
- C1/C2 checked against the sources (Hegde arXiv:2612.12353 v1 only; Lakshmi Priya arXiv:2012.10302 v1 only): every number and
  quotation is right. Hegde's Theorem 1.3 is a genuine special case of 4(b) for s < m under (A)/(B); his proof of Theorem 1.1 has the
  architecture of our Theorem 1, so the credit names it, with no new method; it proves nothing about nodal counts.
- Required sheet-text corrections V2-1 (credit of (16)–(18): no method claimed as new; novelty only for the nodal count of fields
  that are not eigenfunction fields; (15) named next to (13)), V2-2 (notation a, m; q continuous in the q∗W examples of (16), (1),
  (11); planar credit for (1)), V2-3 ((18)(b) credit: Hegde's own enclosed-extremum remark, "support spans ℝ^m", N(R;F)), V2-4
  ((18)(a) for R ≥ R_0). Final LaTeX in §9.7. Item (15)'s credit needs no change (§9.7(e)). Optional V2-5 (ledger row MRW in the
  constructor's file) and V2-6 (Pri26 numbering is that of the arXiv version).

## Coordinator verdict (09:41 PT)
**VERIFIED** (hostile audit A: VALID WITH FIXES, version 2 CONFIRMED WITH REMARKS; blind reconstruction A: Z1–Z6 VALID by its own
routes, Z5(b) unconditional by another route). Recorded on the N095 sheet from §9.7 of the audit:
- items (16) (lower tail under a Cameron–Martin condition; the BMW nodal lower concentration property for the band-limited limit
  fields), (17) (Kostlan: every level and every open set) and (18) (the spectral density must be bounded: (a) mass at the origin;
  (b) m ≥ 2, C² paths and no locally bounded density ⇒ R^{−m} log P → 0), with their credit paragraph and proof notes, and a sentence
  on the blind's routes;
- the credit sentences after (1), (8) and (11) (the NS09 lower-deviation route, with the restriction estimates of Pri26 Lemma 5.1 and
  Heg26 Lemma 4.1 compared, and "no new method"); "the new ingredients of the paper's proof" in the credit of (1);
- bibitem Heg26; the Pri26 entry notes that its theorem and lemma numbers are those of the arXiv version (V2-6);
- the Answer box (two clauses), the "Still open" clause from §9.7(f), and the audit record line.
Not recorded: the constructor's own sheet proposal (superseded by §9.7). Item (15) unchanged. This closes O1 of `kodaira-lower-tail`
(the credit of item (8) now carries the NS09 route).

**Constructor version 2.1 DONE 09:55 PT** (`constructor_A.md` md5 0e5e9bd5…, 1030 lines): V2-5 applied, §9.4 replaced by a pointer
to the recorded text (§9.7 of `audit_hostile_A.md`), STATUS line updated to VERIFIED. No change to the mathematics. TARGET CLOSED.
