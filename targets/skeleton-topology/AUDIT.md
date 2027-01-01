# AUDIT — target skeleton-topology (P037-Q6 = N068; twin P067-Q12)

Claims (constructor_A.md, unaudited; Question 12.5 itself is not settled): C1 (a.s. K locally finite and connected, faces = basins); C1′ (loop
saddle ⇔ isthmus; degree-1 vertex ⇔ loop saddle with zero-free bulb); C1″ (bridge vertices have degree ≥ 4 or carry an isthmus); C2 (patches
satisfy (T1), (T2)); C3 (soft realisation principle, 'modulo routine continuous dependence'); C4a (zero-free loops ⇔ interior critical point of a
Neumann potential, modulo routine points, a Melnikov sign and a corner gap); C4b (no zero-free loop with radially monotone bulb); C4d (max–saddle
births at generic folds); C5a (every finite patch of the square, honeycomb and triangular tilings occurs with positive probability;
computer-assisted certificates); C5b (vertices of degree ≥ N and monogon faces occur with positive probability); C6 ((R2) ⇒ no degree-3 maximum
with two bigon faces). Conjecture A (every admissible isthmus-free configuration occurs) and C4c (no loop saddles a.s.) are conjectures.
Numerics: no isthmus ever observed; 0 'theta' blobs among 3018 degree-3 maxima where independence predicts 4.7.

## Hostile audit (+ literature)
- Launched 2026-12-06 18:45 PT (bc-e36dfd41…, `audit_hostile.md`).
- Finished 19:55 PT (`audit_hostile.md`): **no fatal error.** VALID: C2, C5a (certificates rerun and independently re-certified,
  `code_audit/indep_weierstrass_cert.py`; cosmetic outward rounding F12), C5b, C6. VALID WITH FIXES: C1 (F1: connectivity argument via W₁ open and
  closed), C1′ (F2: proof that a cut edge has the same basin on both sides, using finiteness of ∂B(a₁) and Diestel Lemma 4.2.2(iii)), C1″ (F3: correct
  outer-block argument), C3 (F5: the routine continuity points R1–R10 written out in audit §2.5), C4b (F11: q ≢ 0, strictness of Π_q > 0, closed-sector
  condition in the Corollary). C4a: (A) ⇔ (B) ⇒ (C_wide) VALID WITH FIXES (F6: b′ ≠ 0 and the two routine paragraphs; F7; F8: (B) at a simple zero,
  Poincaré linearisation); (C_smooth) ⇒ (B) INCOMPLETE as written (F9(a): VALID under a genericity hypothesis (C_smooth,gen); F9(b) would need a
  transversality lemma); the corner gap stays open. C4d: local analysis VALID WITH FIXES (F13); the claimed '⟺' INCOMPLETE (only one direction).
  Ledger fixes F10, F14 applied to `NOTE.md` 19:56 PT.
- Auditor addition: Proposition H (convex — more generally Neumann-convex — bulbs are impossible) [proved by the auditor; NOT audited/blind-checked]. *(Added on 31 December 2026: checked since then, in the paper audits of 6 December 2026 (`paper/skeleton-topology/STATUS_v2.md`, Proposition 7.6 there): one auditor derived it before he read the proof, the other read the proof line by line; valid. It is contained in Theorem 1.5(b) of the present version 3: V has no critical point in D.)*
- Novelty: C1 basin partition KNOWN (NSV07 Thm 1.2), the proofs of local finiteness/connectivity NEW AFAWCT; C1′, C1″ NEW (planar duality known);
  C3 method known, patch version NEW; C4a, C4b, C4d, C5a, C5b, C6 NEW AFAWCT (vertices of degree ≥ N were suggested in NSV07 §12.3).
  **Question 12.5 still open as far as we can tell.**

## Blind reconstruction (level 1)
- Launched 2026-12-06 18:45 PT (bc-57057ec8…, `blind_reconstruction.md`): S1 = C1, S2 = C1′ + C1″, S3 = C3, S4 = C5b + C5a (square tiling; hexagonal
  and triangular optional).
- Finished 20:07 PT: **all VALID (level 1)**; rigorous checking code in `code_blind/`. S1 VALID (C \ K = union of basins; connectivity from the
  connectedness of each basin boundary (unicoherence) plus a clopen argument; local finiteness from the absence of long gradient arcs — this uses the
  'no long gradient arcs' property from the proof of gef-basins `prop:global`, not only the event P₀). S2 VALID: (a) from the sides lemma; (b) in the
  literal reading (deg m = 1 ⇒ its saddle is a loop saddle, m lies in the bulb, K ∩ bulb is an arc, the bulb is zero-free) — the stronger reading 'the
  inner maximum of every loop saddle with zero-free bulb has degree 1' is equivalent to 'zero-free bulbs contain no saddle' and is NOT established (the
  constructor claims only existence: a zero-free bulb contains SOME degree-1 vertex, §1.3(ii), hostile-VALID, not blind-checked); (c) the third
  separatrix has the same basin on both sides. S3 VALID (robust trapping, basin control, an Euler count, a rotation-system theorem for possibly
  disconnected plane multigraphs, the support lemma). S4 VALID given S3: wheel g = z^N − 1 (N ≥ 4) for degree ≥ N, monogon g = z e^z; theta-function
  models give the square and hexagonal tilings analytically and the triangular one by ball arithmetic.

## Verdict (20:09 PT)
- **VERIFIED (hostile + blind), partial — Question 12.5 stays open:** (1) a.s. the skeleton K is a connected, locally finite plane multigraph and
  C \ K is the disjoint union of the basins (C1 / S1); (2) a.s. an edge of K has the same basin on both sides iff its saddle is a loop saddle, and a
  vertex of degree 1 forces a loop saddle whose bulb contains it and no zero (C1′ / S2(a),(b)); (3) a.s. every vertex carrying a loop of K (bridge) has
  degree ≥ 4 or is incident to an isthmus (C1″ / S2(c)); (4) soft realisation: a stable entire model g (simple zeros, bounded basins, nondegenerate
  critical points, no saddle connections on the boundaries) makes its patch occur with positive probability (C3 / S3); (5) vertices of every degree,
  monogon faces, and every finite patch of the square, hexagonal and triangular tilings occur with positive probability (C5a, C5b / S4). Fixes F1–F3,
  F5, F12, F14 apply.
- Hostile-only (need a blind check before use as results): §1.3(ii) (a zero-free bulb contains a degree-1 vertex), C4a forward direction (hot-spot
  lemma ⇒ no degree-1 vertices, with fixes F6–F8), C4b (radially monotone bulbs impossible, fix F11), C4d local analysis (F13), C6 ((R2) ⇒ no theta).
  Auditor's Proposition H (convex bulbs impossible): unaudited. INCOMPLETE: C4a converse (genericity, corner gap), C4d '⟺'.

## Second pass (constructor B, finished 2026-12-08 14:20 PT; `constructor_B.md`, md5 0734c592be2613adfb8be051a489303c)
Claim (computer-assisted, rigorous): **Theorem B** — the configuration Θ (a degree-3 vertex on the boundary of two two-edge faces) occurs with positive
probability: an explicit real polynomial g of degree 199 (exact double coefficients, `code_B/g125_coeffs.txt`, from a real-coefficient GEF sample)
satisfies (S1)–(S4) of Theorem soft at its zeros a, ā, b (b ≈ 6.273705) and its patch is exactly Θ. Certification in Arb ball arithmetic at
128 bits (`code_B/cert_theta.py`, `cert_theta_W.py`, log `cert_theta_log.txt`, "RESULT: CERTIFIED", about 70 s): Krawczyk enclosures of all 10 critical
points and the 3 zeros, trapping discs at the maxima, five ascending separatrices through saddle cones and 151–656 flow-tube pieces, a flood-filled
region W ⊇ the closed triangle free of zeros and critical points; conjugation symmetry (one two-edge face at the degree-3 vertex forces the second,
Lemma 1) and a Jordan-curve argument identify the faces. **Corollary B** (with Proposition prop:theta-intro of the paper): with positive probability K has
a local maximum m with deg(m) − M(m) > ℓ(m), so [Iva1, Question 12.4] (the project's own earlier question) has a negative answer. NSV Question 12.5
and Conjecture A remain open. Paper `paper/skeleton-topology/` says Θ is undecided at l. 222, 846, 860 and §10(2); Figure 1(d) needs `bend left=20`.
Launched 14:24 PT: hostile audit B (bc-33e62bb2…, `audit_hostile_B.md`) and an independent re-certification with own code, level 1, blind to the
constructor's scripts (bc-836236c1…, `blind_reconstruction_B.md`).
- Hostile audit B (bc-33e62bb2…, `audit_hostile_B.md`), finished 15:06 PT: overall **VALID WITH FIXES**; the certification is trustworthy. Logic VALID WITH
  FIXES (wording: a short argument that the exact unstable direction lies in the saddle cone — supplied by the auditor; state w(s₂) > 1 as certified,
  it is essential; say the P₁ boxes come within 0.0128 of s₁). Code VALID WITH FIXES: rerun prints "RESULT: CERTIFIED", log byte-identical; all 7
  deliberate defects make it fail; fixes: certify w(s₂) from the Arb enclosure (now a float check), add P₁ to the critical-point distance check, make
  `box_in_disk` exact. Independent checks with own code (different enclosures, own W and exclusion) reproduce (C1)–(C6) with 0 failures; mpmath confirms
  the Krawczyk tests, the signs of w(s₂) and w(t₂), and the 12 tightest tube walls (smallest margin 9.2·10⁻⁵). Novelty: nothing newer; Q12.5 and
  Conjecture A open. Paper changes listed in its §5 (abstract, l. 222, 846, 858–860, §10(2), Figure 1(d) bend 40 → 20).
- Independent re-certification, level 1 (bc-836236c1…, `blind_reconstruction_B.md`, md5 81a6e5f4…), finished 15:17 PT: **VALID**. Own code, blind to the
  constructor's scripts (only the coefficient file was read): own complex disk arithmetic with rounding-error bounds and Krawczyk inclusions in
  mpmath.iv; complete enclosure of zeros and critical points in [2.5, 8.5]×[−2.4, 2.4] with uniqueness and types; cone conditions at the saddles;
  separatrices by flow-box chains (15 917 segment inequalities) ending in trapping discs at the maxima; the real edge [m, v] by a one-dimensional
  argument; faces by exact rational winding numbers plus a written topological argument (θ-curve theorem, Euler, faces = basins). A run with different
  parameters passes; a 30-digit mpmath cross-check agrees with all certified bounds. Cosmetic: Figure 1(d)'s bent m–v arcs cross the triangle sides.

## Coordinator's verdict, second pass (15:17 PT)
**VERIFIED (hostile audit + independent re-certification):** **Theorem B** [computer-assisted, rigorous] — the configuration Θ (a degree-3 vertex on the
boundary of two two-edge faces) occurs with positive probability in the GEF gradient-flow skeleton (explicit real degree-199 polynomial g satisfying
(S1)–(S4) of Theorem soft with patch Θ), and **Corollary B** — with positive probability K has a local maximum m with deg(m) − M(m) > ℓ(m), so
[Iva1, Question 12.4] (the project's own earlier question) has a negative answer. Fixes for the paper and code: the hostile audit's wording fixes and the
three code fixes (certify w(s₂) from the Arb enclosure; add P₁ to the critical-point distance check; exact `box_in_disk`); the paper's statements that
Θ is undecided (abstract, l. 222, 846, 858–860, §10(2)) and Figure 1(d). **N068 stays PARTIAL (stronger)**: NSV Question 12.5 and Conjecture A remain
open (isthmuses still undecided). Paper: version 2 of `paper/skeleton-topology/`.
