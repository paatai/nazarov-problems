# AUDIT — target large-spaces (P014-Q3, P014-Q4; problems N141, N142)

Claims (constructor_A.md, all [proved], unaudited): Lemma 1.1 (largeness automatically uniform); Proposition 2.1 / 4.3 (Q3 ⟺ FD-Q3 and Q4;
a Q4 counterexample disproves Q3; ℓ²-gluing of finite blocks); Proposition 2.2 (FD-Q3 for unconditional bodies, ellipsoids, L^p-images);
Lemmas 3.1–3.3 (Q4 for lattice norms, L²-closed balls, ℓ²-sums of finite blocks); Proposition 4.1 (the normed-space reading of Q3 is trivially
false); Theorem 5.1 / Corollary 5.2 (sections principle: uniformly M-large interval sections ⇒ X is 8M-large). Neither Q3 nor Q4 settled.

## Hostile audit (+ literature)
- Launched 2026-12-06 14:48 PT (bc-ef1228bb…, `audit_hostile.md`). Pending.

## Blind reconstruction (level 2)
- Launched 2026-12-06 14:48 PT; finished 15:12 PT (`blind_reconstruction.md`).
- R1 (largeness automatically uniform, any normed X): VALID. R2 (Q3 ⟺ FD-Q3 + Q4; gluing): VALID (finitely C-large gives (D_c) only for c < 1/C).
- R3 (FD-Q3 classes): VALID with precisions — L = 1/d only for unconditional bodies; ellipsoids L ≤ d^{−2} (some reach 0.90 d^{−2}); the L^p case
  needs p ≥ 2, a Bessel system and Nazarov's theorem (cited).
- R4 (Q4 for lattice norms, L²-closed balls, ℓ²-sums of finite blocks): VALID under an explicit definition of 'lattice norm' (solid coefficient body).
- R5 (sections principle): VALID if the sections are taken over ALL intervals (even with constant (1+ε)M); with initial segments only:
  UNABLE TO DECIDE (the reconstructor has an example with large initial sections but tiny interval sections). Bounded coordinate projections ⇒ Q4: VALID.
- R6 (normed-space reading of Q3 trivially false): VALID (needs I infinite).
