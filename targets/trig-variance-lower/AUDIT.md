Curated by Paata Ivanisvili

# Audit record — target `trig-variance-lower` (N094: lower bound for the trigonometric ensembles on 𝕋^m)

## Constructor A (bc-89a2f881; eighth pass, rank 1; final 2026-12-21 06:25 PT)
`constructor_A.md` (md5 5527513a…, 916 lines) and `code_A/` (two_jet.py, bumps.py, README.md). STATUS: PROVED.

**Claims:**
- Theorem A: Var N(f_L) ≥ c_mL^m for L ≥ L_0(m), every m ≥ 2, cube and ball cutoffs; the constants come from compactness and are
  not effective.
- A′: with the verified item (3), L^m ≲ Var N ≲ L^m(log L)^m for the cube, and L^m ≲ Var N ≲ L^{(3m−1)/2} for the ball.
- Corollary B: almost surely N ≤ V ≤ N + 1 on 𝕋^m, where V counts the nodal domains; hence Var V ≥ c′_mL^m.
- B′: V − N takes both values 0 and 1, so the planner's bound |V − N| ≤ m − 1 is not sharp.

**Theorem C (one-bump theorem):** for finite-dimensional Gaussian ensembles on closed manifolds, Var N ≳ vol, under (H0)–(H5).
The hypotheses are uniform non-degeneracy of the 1-jet, of the 2-jet given the 1-jet, and of two points at any fixed distance, plus
≍ vol separated localized elements of the reproducing-kernel space. No decay of correlations is assumed.

**Route:** the blind route of `kostlan-variance-lower`. A Gershgorin decomposition and a Hoeffding projection reduce the variance to
one bump at a time. A non-degenerate local minimum of the background with value in a δ-window has probability ≍ δ (Lemma D), and
moving the bump there creates or removes exactly one oval (the index-0 Lemma 3.5). Every other event costs O(δ²) (Lemma 3.8).

**New on the torus:**
- band-limited Schwartz bumps by exact Poisson summation (Lemma 4.3);
- 2-jet non-degeneracy uniform in L (Lemma 4.1);
- two-point non-degeneracy at every fixed distance (Lemma 4.2, from the verified `trig-variance` lemmas);
- Lemma 5.1 (cup products).

**Other claims:**
- §6.2: the route fails for arithmetic random waves.
- The case m = 1 is a sanity check only and is conditional.

**Literature, by the constructor:**
- Theorem A: NEW AS FAR AS WE CAN TELL.
- Theorem C: new in this form; the method is known.
- Corollary B: known for m = 2 (a remark in Buckley–Wigman 2016); the sharp form for m ≥ 3 is probably folklore.

**Checks launched 06:40 PT:**
- hostile audit A (bc-06e3eeac), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-a902751e), level 1, from `blind_statements_A.md` (claims V1–V3).

## Hostile audit A (bc-06e3eeac; finished 07:12 PT)
`audit_hostile_A.md` (md5 0580da40…, 585 lines) and `code_audit_A/` (jets.py, bumps_check.py, mc_var.py with outputs, README.md;
evidence only).

**Overall: VALID WITH FIXES.** There is no mathematical gap in Theorem C ⇒ Theorem A or in Lemma 5.1 ⇒ Corollary B.
- Theorem A, A′, Corollary B and B′: VALID.
- Theorem C: VALID WITH FIXES (F1).
- Lemma D: VALID, uniformly in L and in the site.
- Lemma 3.8: the O(δ²) far-field bound with a non-integrable kernel is VALID.
- The transplanted two-point lemma, the bump lemma (Lemma 4.3) and the topology of Lemma 5.1: VALID.

**Fixes:**
- F1: Lemma 3.8 chart bookkeeping; a wrong justification of a true statement.
- F2: one false sentence in §6.2 (arithmetic random waves); not used.
- F3: [NS20] — the spherical-harmonics case is §14, not §13; there are two mechanisms (saddle loops §13.5, blinking circles §13.6);
  §14.3.1 already notes that blinking circles cannot occur for spherical harmonics. The same §13 slip was on the N094 sheet.
- F4: [BMM22] also covers the random plane wave; the recorded lower bounds for oscillating correlations are planar, Euclidean,
  and exclude the nodal level.
- F5: the status marker in the proposed sheet text.
- R1–R10: optional. R10: [Roz] Proposition 4.5 is in arXiv v2 numbering.

**Numerics:** 2-jet constant, two-point determinants, bump and Gram bounds confirmed. Var N/L² ≈ 0.13 (cube) and 0.09–0.10 (ball)
on 𝕋²; V − N ∈ {0,1} in all 10,100 samples, both values occurring.

**Literature (nine searches):** Theorem A NEW AS FAR AS WE CAN TELL (no lower bound of any power of L for 𝕋^m). Theorem C new in
this form, method known. Corollary B: |V − N| ≤ 1 for m = 2 known (remark in BW16), V − 1 ≤ N ≤ V + m − 1 known (Rozenshein,
Prop. 4.5); the sharp N ≤ V for m ≥ 3 probably folklore, not found. §6 accepted sheet text: §8 ACCEPTED WITH FIXES (F3–F5),
blocks (a)–(i) in audit §7.

## Blind reconstruction A (bc-a902751e; level 1; finished 07:10 PT)
`blind_reconstruction_A.md` (md5 1d63efb6…, 532 lines). The reading record is §0; no forbidden file was opened.

**Verdicts:**
- V1 (Var N ≥ c_mL^m, every m ≥ 2, cube and ball): VALID, with its own complete proof.
- V2 (N ≤ V ≤ N + 1, both values occur; Var V ≥ c′_mL^m): VALID, with its own proof (mod-2 cup products on 𝕋^m).
- V3: V1 NEW AS FAR AS WE CAN TELL (for L^m and for any power of L). V ≤ N + 1 and N ≤ V + m − 1 KNOWN (Rozenshein Prop. 4.5);
  |V − N| ≤ 1 for m = 2 stated without proof in BW16; the sharp N ≤ V for m ≥ 3 not found (elementary).

**Its route differs from the constructor's.** It takes the first (large-bump) route of (1)(b), not the blinking ovals:
- band-limited plateau bumps whose Gram matrix is exact by Poisson summation;
- the Hoeffding projection, comparing two intervals of the bump coefficient;
- a large bump that removes the components near its site, switched on along a path whose crossings are counted by one-point
  Kac–Rice bounds;
- a local count from barrier events for the stationary field.
No estimate involves two distant points, so the slow decay of the kernel never needs to be controlled.

**Weak points it lists:** standard tools cited (Kac–Rice, Morse cobordisms, Gaussian support theorem); Lemma 6 (surgery count) at the
level of a careful sketch; chart-wise Kac–Rice on the sphere in Lemma 8(a) sketched; non-effective constants.

## Coordinator verdict (2026-12-21 07:16 PT)
**VERIFIED: Theorem A (Var N(f_L) ≥ c_mL^m on 𝕋^m, every m ≥ 2, cube and ball cutoffs, L ≥ L_0(m), non-effective constants) and
Corollary B (N ≤ V ≤ N + 1 almost surely; the same lower bound for nodal domains).**

**Both checks pass:**
- Hostile audit: VALID WITH FIXES (F1 and F2 concern only the constructor file; F3–F5 and R10 are applied to the sheet).
- Blind (level 1): V1 and V2 VALID with its own proofs, by a different route; V1 NEW AS FAR AS WE CAN TELL.
- Two independent proofs of Theorem A now exist (blinking ovals with a general one-bump theorem; large bumps).

**Records:** N094 sheet item (4), as audit §7 blocks (a)–(i), with the status marker deleted (F5), the two changes to block (d),
the corrected credit of block (e) (F3, F4, R10), and the existing slip "\cite[\S13]{NS20}" corrected to §14 (F3). One sentence on
the blind's route is added to the proof in brief, and the numerics line records V − N ∈ {0,1} in the audit's 10,100 samples.

**Credit, as recorded:**
- Theorem A: new as far as we can tell; the mechanism is that of [NS20, §13.6] with a Hoeffding projection over independent bumps.
- N ≤ V ≤ N + 1: elementary; for m = 2 remarked in BW16, and Rozenshein Prop. 4.5 gives V − 1 ≤ N ≤ V + m − 1.

Not recorded: Theorem C as a separate statement (it appears in the proof in brief only), §6.1 (m = 1, conditional) and §6.2.

## Constructor A, version 2 (bc-89a2f881; finished 07:26 PT)
`constructor_A.md` rewritten in place (md5 d32cf67f…, 1010 lines). Version 1 was md5 5527513a…, 916 lines, committed in 407f3971.
It applies the required fixes F1–F4 of `audit_hostile_A.md` §5 and the optional remarks R1–R8 and R10; no theorem statement changed.
- F1: the covering argument of §3.6 now uses the lower bound |dE_q(v)η| ≥ ½|η| and curve lifting.
- F2: the "maximum principle" sentence of §6.2 (and the summary) is replaced by the trace bound F(v) = −tr∇²F(v) ≤ −mλ_min.
- F3: [NS20] is cited as §14 for spherical harmonics, with its two mechanisms (§13.5, §13.6) and Faber–Krahn (§14.3.1).
- F4: the [BMM22] sentence of the audit is added.
- §8 gives the sheet wording as recorded; the sheet is unchanged.

**Confirmation requested 07:29 PT** from the hostile auditor (bc-06e3eeac), against version 1 at commit 407f3971.

**Version 2 CONFIRMED** by the hostile auditor (bc-06e3eeac) at 07:38 PT: `audit_hostile_A.md` §"Version 2 confirmation" (file now md5
de4488de…, 661 lines). It checked all 24 diff hunks between 407f3971 and 1277f3ed:
- F1–F4 are applied correctly (F3 against the NS20 source, F4 against BMM25 §1.2.1, McA26 §1 and the BMM22 record);
- R1–R8 and R10 are correct where applied (the R5 citation [Lif, Theorem 1.1] matches the sheet's citation for item (3) and is used in
  no proof);
- no statement changed and no new error was introduced;
- the §8 LaTeX blocks are verbatim substrings of the sheet as recorded at d73f10a2.

Target closed.
