Curated by Paata Ivanisvili

# Audit record — target `kodaira-lower-tail` (N095(b): the lower tail for real algebraic ensembles)

## Constructor A (bc-fed0662f; ninth pass, rank 3; final 2026-12-21 07:32 PT)
`constructor_A.md` (md5 c51623ec…, 1032 lines); code in `code_A/` (`toric_cp1.py`, `pitt_sign.py` and three outputs). STATUS: PROVED.

**Setting:** X is a smooth real projective manifold of complex dimension m ≥ 1 with ℝX ≠ ∅, and (L, h) is a real Hermitian line bundle
of positive curvature. s_d is the standard Gaussian vector of ℝH⁰(X, L^d) for the L² product of h^d and ω^m/m!, and N_d is the number
of components of Z(s_d) ∩ ℝX. Distances and volumes are taken in 𝐠 = π g_ω, the metric whose Kähler form is (i/2)R^h. For Kostlan's
ensemble 𝐠 restricts to the round metric of 𝕊^m/{±1}, consistent with item (8).

**Claims:**
- Theorem A′: P{N_d < (ν_BF − ε) vol_𝐠(ℝX) d^{m/2}} ≤ C e^{−c d^{m/2}} for all d, every (X, L, h), every m ≥ 1. The proof of item (8) is
  transplanted:
  - the real Bergman kernel represents s_d as white noise, and a cut-off at distance r/√d gives a field of finite range;
  - Ma–Marinescu's off-diagonal decay and Dai–Liu–Ma's near-diagonal expansion give the Bargmann–Fock local limit uniformly over ℝX;
  - cells of a finite atlas at scale d^{−1/2} replace the cube-sphere cells of (8).
- Corollary A″: E N_d = (ν_BF + o(1)) vol_𝐠(ℝX) d^{m/2}, with the upper bound from NS16 Theorem 3 on the double cover of ℝX by the
  unit vectors of ℝL; hence P{N_d < (1 − ε) E N_d} ≤ C e^{−c d^{m/2}}, the form asked for.
- Proposition B: the speed is optimal along every sequence of degrees. P{N_d = 0} ≥ e^{−C d^{m/2}} for even d, and Z(s_d) ∩ ℝX ≅ Z(τ)
  with probability ≥ e^{−C d^{m/2}} for odd d, by a Cameron–Martin shift and Royen's Gaussian correlation inequality, with no sign
  condition (the mechanism of `kostlan-lower-tail` for odd n, transplanted and credited).
- m = 1: the real zeros on a real curve, at speed √d, with E N_d ~ length_𝐠(ℝX) √d/π.
- Lemma 14.2: for each even d there are real metrics on O(1) → ℂP¹, C^∞-close to Fubini–Study, whose degree-d real covariance is
  negative somewhere. So positive association (Pitt), used for Kostlan, is not available in general; that route failed and is not
  needed.
- For Kostlan's ensemble, Theorem A′ is equivalent to the verified item (8).
- Numerics (toric metrics on ℂP¹, evidence only): the means match length_𝐠 √d/π, which is 6.7% off the Fubini–Study constant, within
  sampling error.

**Other notes:**
- Literature, by the constructor: NEW AS FAR AS WE CAN TELL for m ≥ 2, and for m = 1 outside Kostlan (only polynomial bounds are
  published for general real curves, Ancona 2021).
- The proposed sheet text is §16 ("item (N)"; it would be N095 item (15)). The constructor's attack list is §15.
- The constructor corrected one draft error itself: δ_d ≤ 1 is false for m ≥ 3, so the equivalence with (8) is argued through the
  components contained in cells.
- Credit question for the checks: whether the lower-deviation argument of NS09 (Gaussian concentration on the coefficient vector, used by
  the trig-lower-tail blind and credited in item (13)) gives Theorem A′ directly. The credit check `ns09-lower-tail` (bc-eef35e70) is
  still running.

**Checks launched 07:37 PT:**
- hostile audit A (bc-520cc4d7), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-7d4879ad), level 1, from `blind_statements_A.md` (claims L0–L6).

## Blind reconstruction A (bc-7d4879ad; level 1, claims L0–L6; final 2026-12-21 08:26 PT)
`blind_reconstruction_A.md` (md5 f06190fb…, 567 lines) and `code_blind_A/` (two scripts with their outputs; evidence only).

**Verdicts:** L0–L5 VALID, with its own proofs; L6 VALID as far as a literature search can establish it.
- L0 from Dai–Liu–Ma Theorem 3.18′ at leading order at real base points (the phase of the model kernel vanishes because ℝX is
  Lagrangian, and the radial frame is real because the Chern connection is real); error O(d^{−1/2}) in C^q, uniformly in x₀.
- L1 by the NS09 lower-deviation route, with no finite-range decomposition and no sign or decay condition on the covariance:
  stable tubes (components of {|f| < μ} with |∇f| > κ and a zero inside, which survive every perturbation of sup norm < μ); about
  d^{m/2} cells of size Kd^{−1/2}; the mean of the capped stable counts from NS16 Theorem 1 made uniform over the local limits; a
  sub-mean-value inequality for holomorphic sections, Σ_cells sup|h|² ≤ Cd^m‖h‖², so the admissible radius is ≍ d^{m/4}; Gaussian
  isoperimetry. The blind notes that a radius of order √D_d would claim speed d^m, which L3 shows is false.
- L2: the upper bound applies NS16 Theorem 2 chart by chart (no global frame is needed, which matters for odd d when ℝL is
  non-trivial). L3 for d ≥ d_*, with the zero set even isotopic to Σ (Bergman projection of a target section, Cameron–Martin for
  symmetric sets, Royen's inequality over about d^{m/2} caps). L4 with ν_BF = 1/π and a parity argument on Möbius circles. L5 for
  every even d, through h_t = h_FS e^{−tψ} with ψ = Re(z^d)χ(|z|²); numerics agree to 6–7 digits.
- L6: exponential or stretched-exponential lower tails are published only for Kostlan's ensemble; for general real algebraic
  ensembles only upper tails (Gayet–Welschinger, Ancona, Bayraktar–Karaca) and polynomial bounds (Letendre, Ancona, Ancona–Letendre,
  Ancona–Gass–Letendre–Stecconi). A 2019 remark of Ancona calls an exponential bound for real-analytic metrics on curves "work in
  progress"; no publication of it was found.

**Answer to the credit question:** the NS09 lower-deviation argument gives L1 directly, from the leading near-diagonal term of the
kernel alone (consistent with the credit check `ns09-lower-tail`).

**Weakest points (blind):** the semicontinuity of the stable-tube count (its Lemma 4.1(d)); the transfer of the uniformity of DLM
Theorem 3.18′ to arbitrary charts is sketched; small-ball positivity and Sobolev tightness are sketched; NS16 Theorem 2 as a black
box; L5 only for small |t| (correlation about −5·10^{−4} at d = 2).

**Process note (recorded in the blind's reading record):** to locate its own cached web pages in the shared tool-output folder outside
the repository, the blind printed the first 160 characters of every file there; two snippets came from other workers (a commit-log
line and a status line about the N094 Kostlan variance target). It opened none of those files and used nothing from them; nothing
concerns this target.


## Hostile audit A (bc-520cc4d7; final 2026-12-21 08:27 PT)
`audit_hostile_A.md` (md5 74211962…, 588 lines) and `code_audit_A/` (exact Kac–Rice means and a Monte Carlo with a different zero
counter, with negative controls; a 60-digit sign scan). **VALID WITH FIXES:** no logical gap in Theorem A′ (with its double-cover form),
Corollary A″, Proposition B, §14.1, §14.2 or Lemma 14.2.
- F1: Corollary 7.1′(b) bounds Var ∂^α f by 2 for |α| ≤ 3, which is false for large d (the Bargmann–Fock limits are 3 for ∂₁² and 15
  for ∂₁³); replace 2 by 16 (Corollary 7.3 then reads ≤ 32 + 2C_A). Every use needs only a bound uniform in the point and in d.
- F2: Ma–Marinescu's curvature hypothesis (0.6) is a strict inequality; it holds for every ε < 2π (take ε = π), not for ε = 2π.
- F3: the proposed sheet text drops the double-cover form, so "(N) is equivalent to (8)" fails as worded (a lower tail for N_d does not
  bound the components with connected preimage); the Ñ_d statement goes into the item.
- F4: the mean is known: NS16 Theorem 3, stated in this generality as a theorem of Nazarov and Sodin in Ancona's habilitation (Theorem
  1.5.3); for m = 1, Gayet–Welschinger (JEMS 2016, Theorem 1.1).
- F5: the lower tail also follows, by a shorter proof, from the lower-deviation step of NS09 (written out in audit §7: truncated counts
  of stable components in cells of size d^(−1/2), reverse Markov, the sub-mean-value inequality for holomorphic sections on complex balls
  of radius d^(−1/2), Gaussian isoperimetry). So no new probabilistic method is claimed, as for item (13); and "polynomial" deviation
  bounds should read "faster than every power of d, but not exponential".
- F6: numerics record: one output file was written by an earlier version of its script, and the d = 64 tail value is a parity artefact
  (the decay is to be quoted from d = 256 to d = 4096).
- Literature: the lower tail NEW AS FAR AS WE CAN TELL for every (X, L, h) other than Kostlan's ensemble; Proposition B new outside
  Kostlan's ensemble. The audit did not read the separate credit check `ns09-lower-tail`.

## Coordinator verdict (2026-12-21 08:31 PT): VERIFIED → N095 sheet item (15) (commit f53436eb)
**Both checks pass:**
- Hostile audit: VALID WITH FIXES, no gap in the argument. F1, F2 and F6 concern the constructor file; F3–F5 concern the sheet text and
  the credit, and are applied in the recorded text.
- Blind (level 1): L0–L5 VALID with its own proofs, L1 by the NS09 route; L6 VALID as far as a search can tell.
- The audit (§7) and the blind (§4) each wrote out the NS09 route independently, without reading the credit check `ns09-lower-tail`;
  their conclusions agree with it.

**Records:** N095 sheet item (15) from audit §9 (the item, the proof in brief, the credit, the addition to "Still open", the audit
record and seven bibliography entries), with two additions: a sentence in the proof in brief on the blind's independent proof, and a
clause in the "Answer" at the head of "Our progress" (the same lower tail at the optimal speed d^(m/2) for the random real sections of
L^d over every real projective manifold). Not applied: the audit's bibliographic note that Anc20 has appeared in JEMS 26 (2024), because
the sheet cites Anc20 by its arXiv theorem numbers. Also problems.yaml, README (rebuilt), PROGRESS and STATE.

**Credit, as recorded:** the mean is Nazarov–Sodin's (NS16 Theorem 3; Ancona's habilitation, Theorem 1.5.3; GW16 for m = 1). No new
probabilistic method is claimed: the shorter proof is the lower-deviation step of NS09, with the sub-mean-value inequality for
holomorphic sections at scale d^(−1/2) as the analytic input; the longer proof follows (8). New: the lower tail at the optimal speed for
every real algebraic ensemble other than Kostlan's, and its optimality in all degrees.

**Deferred:** the audit's remark O1 (the same NS09 argument proves item (8), whose credit could then read as that of (13)) is the subject
of the credit check `ns09-lower-tail` (hostile audit bc-23ee4aad and blind bc-c433fae5 running) and will be decided with its verdict.

**Open:** constructor version 2 with F1, F2 and F6, and F3–F5 in its own text, with §16 replaced by a quotation of the recorded sheet
text; to be confirmed by the auditor.

## Constructor version 2 (bc-fed0662f; saved 2026-12-21 08:53 PT)
`constructor_A.md` rewritten in place (md5 2b7b111c…, 1218 lines; v1 was c51623ec…, 1032 lines), plus
`code_A/toric_cp1_out_rerun.txt`. Every change is listed with its location in its §0.5:
- F1: Corollary 7.1′(b) now reads Var ∂^α f ≤ 16 (Bargmann–Fock value ∏(2α_i − 1)!! ≤ 15), with a proof and the list of later uses;
  Corollary 7.3 becomes ≤ 32 + 2C_A. F2: (K1) quotes (0.6) as a strict inequality, with ε = π.
- F3: the double-cover form and item (8) are stated as the audit asks. F4: the mean is credited to NS16 Theorem 3, Ancona's
  habilitation Theorem 1.5.3, and GW16 Theorem 1.1 (Letendre 2016) for m = 1.
- F5: a new §12.5′ gives the shorter NS09 lower-deviation proof (with Lemma 12.6′, a sub-mean-value inequality at scale d^{−1/2});
  "no new probabilistic method" is stated; "polynomial" deviation bounds now read "faster than every power of d, but not exponential".
- F6: the numerics record is corrected; a rerun (08:36 PT, same seed) reproduces every column.
- O2–O5 applied; §16 now quotes the recorded sheet text, checked byte for byte against commit f53436eb.
- Statement changes: only Corollaries 7.1′(b) and 7.3 (required by F1). Theorem A′, Corollary A″, Proposition B, Corollary 14.1 and
  Lemma 14.2 are unchanged.

**Confirmation requested 08:59 PT** from the hostile auditor (bc-520cc4d7). The recorded sheet text does not depend on it.

## Confirmation of version 2 (bc-520cc4d7; checked 08:59–09:05 PT): CONFIRMED WITH REMARKS
`audit_hostile_A.md` §11 (file now md5 dd509a9d…, 656 lines). The auditor diffed version 2 (md5 2b7b111c…, 1218 lines) against
version 1 (commit c394511d, md5 c51623ec…).
- F1–F6 and O2–O5 are applied correctly and completely. The F1 statement changes (Corollary 7.1′(b): 16 = the Bargmann–Fock maximum
  15 plus the d^{−1/2} error; Corollary 7.3: 32 + 2C_A) change no conclusion, since every later use needs only a uniform bound; the
  constructor's list of later uses is complete (the audit's own F1 had named Lemma 8.4′ where Corollary 8.2′ was meant).
- §12.5′ is correct: Lemma 12.6′ checked line by line (C_0 = e·c_m·Λ^{m+1}·r_1^{−2m}); the thresholds for f alone are right; Steps 1–5
  match the audit's §7 with the same constants.
- §16: the three quotations are byte-identical to the sheet at f53436eb, and the cited line numbers are right.
- F6: the rerun output reproduces the original exactly; the auditor's own rerun is byte-identical.
- Remarks, none affecting a proof: R1 (§17.2: the smallest tested margin at d = 64 is 5.4e−39 at b = 0.5, not 6.8e−28), R2 (§17.2:
  double precision already fails at (b, d) = (0.5, 32), margin 2.0e−20), R3 (optional, §3: AGLS25's d is the dimension).

**Version 2.1 requested 09:09 PT** from the constructor (bc-fed0662f): R1–R3 only, to be checked by the coordinator against the diff.
**Version 2.1** (saved 09:12 PT; md5 0c10262f…, 1221 lines) checked by the coordinator against the diff with version 2: three
hunks (§0.5 change-log line; §3, AGLS25's d is the dimension and R = √n; §17.2, the smallest margin at d = 64 is 5.4e−39 at b = 0.5,
and the 60-digit check is needed for d = 64 and for (b, d) = (0.5, 32)). R1–R3 applied; nothing else changed. The constructor also
recomputed the 60-digit margins independently (in /tmp; they agree with the audit's values).
**O1 closed (09:41 PT):** `ns09-lower-tail` was verified and recorded as N095 items (16)–(18); the credit of item (8) now names the
lower-deviation route of NS09 (sentence from §9.7(c) of that audit), and item (15) needs no change (§9.7(e) there). TARGET CLOSED.
