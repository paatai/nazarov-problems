# AUDIT — target large-spaces (P014-Q3, P014-Q4; problems N141, N142)

Claims (constructor_A.md, all [proved], unaudited): Lemma 1.1 (largeness automatically uniform); Proposition 2.1 / 4.3 (Q3 ⟺ FD-Q3 and Q4;
a Q4 counterexample disproves Q3; ℓ²-gluing of finite blocks); Proposition 2.2 (FD-Q3 for unconditional bodies, ellipsoids, L^p-images);
Lemmas 3.1–3.3 (Q4 for lattice norms, L²-closed balls, ℓ²-sums of finite blocks); Proposition 4.1 (the normed-space reading of Q3 is trivially
false); Theorem 5.1 / Corollary 5.2 (sections principle: uniformly M-large interval sections ⇒ X is 8M-large). Neither Q3 nor Q4 settled.

## Hostile audit (+ literature)
- Launched 2026-12-06 14:48 PT; finished 16:02 PT (`audit_hostile.md`). No INVALID claim, no GAP.
- VALID: Lemma 1.1, Corollary 1.2, Proposition 2.1(a), Proposition 2.2, Proposition 4.1, Lemmas 3.1–3.3, Lemma 4.2, Theorem 5.1, Corollary 5.2.
  VALID WITH FIXES: Lemma 1.3 (sup form weaker than attained form); Lemma 1.4 (Bessel-to-orthonormal transfer needs the quotient norm);
  Proposition 2.1(b) (take φ nonincreasing); Proposition 4.3 (only (D_{c′}) for c′ < 1/C, and C′ > C).
- Not a claim but wrong: constructor §6.4 (Nazarov's example has L·d ≥ (4/π²)√n).
- Novelty: 1.1, 1.2, 4.2, 2.2(b,c) KNOWN; 2.1, 4.3, 5.1, 5.2 NEW AS FAR AS WE CAN TELL. Q3, Q4 still open; a positive FD-Q3 would answer Ball's
  2001 cotype-2 question. Sheet fix: the N141 sheet must say 'Banach'; NOTE §4(c) holds only up to ℓ²-closure.

## Blind reconstruction (level 2)
- Launched 2026-12-06 14:48 PT; finished 15:12 PT (`blind_reconstruction.md`).
- R1 (largeness automatically uniform, any normed X): VALID. R2 (Q3 ⟺ FD-Q3 + Q4; gluing): VALID (finitely C-large gives (D_c) only for c < 1/C).
- R3 (FD-Q3 classes): VALID with precisions — L = 1/d only for unconditional bodies; ellipsoids L ≤ d^{−2} (some reach 0.90 d^{−2}); the L^p case
  needs p ≥ 2, a Bessel system and Nazarov's theorem (cited).
- R4 (Q4 for lattice norms, L²-closed balls, ℓ²-sums of finite blocks): VALID under an explicit definition of 'lattice norm' (solid coefficient body).
- R5 (sections principle): VALID if the sections are taken over ALL intervals (even with constant (1+ε)M); with initial segments only:
  UNABLE TO DECIDE (the reconstructor has an example with large initial sections but tiny interval sections). Bounded coordinate projections ⇒ Q4: VALID.
- R6 (normed-space reading of Q3 trivially false): VALID (needs I infinite).

## Verdict (2026-12-06 16:04 PT)
- **VERIFIED (hostile + blind):** Lemma 1.1 (largeness automatically uniform); the reduction Q3 ⟺ FD-Q3 and Q4 (Propositions 2.1, 4.3, with the
  fixes; a counterexample to Q4 disproves Q3; ℓ²-gluing of finite blocks); FD-Q3 for unconditional bodies (L = 1/d), ellipsoids (L ≤ d^{−2}) and
  L^p-images (p ≥ 2, via Nazarov's theorem); Q4 for lattice norms (solid coefficient body), L²-closed balls and ℓ²-sums of finite blocks;
  the sections principle (all interval sections uniformly M-large ⇒ large) and Corollary 5.2 (uniformly bounded coordinate projections);
  the normed-space reading of Q3 is trivially false (I infinite). Q3 and Q4 remain open.
