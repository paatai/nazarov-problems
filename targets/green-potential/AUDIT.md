# AUDIT — target green-potential (P011-Q3; problem N006)

Claims (constructor_A.md, unaudited): **answer NO** — boundedness of H: L²(w^{-1}) → L²(v) forces only (8.1). Prop. 1 ((8.1) necessary, sup wv ≤ ‖H‖²);
Prop. 2 (one-weight A₂ pairs satisfy (8.1)–(8.6)); Lemma 4 (separated supports ⇒ H bounded, (8.1), (8.4)); Theorem 3, Cor. 3′, Theorem 3+ (smeared atoms,
also with w, v > 0 a.e.: H bounded while (8.2), (8.3), (8.5) = M ≤ Cw, (8.6) = N ≤ Cv fail, constants ≳ log(1/δ)); Theorems 5, 6 (the
Lacey–Sawyer–Uriarte-Tuero Cantor pair, measure and absolutely continuous versions supported in an arc: H bounded, ‖H_0‖ = ∞, via the 2014 two-weight
characterisation, Duke Math. J. 163 (2014), with the A₂ and testing conditions checked in §6.6); Lemma 7 (bounded weights satisfy (8.4)).
Open: necessity of (8.4) for w, v > 0 a.e. or for doubling weights. Numerics N1–N3 consistent.

## Hostile audit (+ literature)
- Launched 2026-12-06 20:24 PT (bc-ce294dbc…, `audit_hostile.md`); also decides whether NTV's weights may vanish on sets (relevant for (8.4)).
- Finished 21:17 PT (`audit_hostile.md`): **no fatal error** (constructor_A.md v3). VALID: Prop. 1 (KNOWN: Treil's argument in Sarason's 1994
  problem-book note; NTV 2005 §3), Prop. 2 (KNOWN in substance: Petermichl–Wittwer, Michigan Math. J. 50 (2002); independent proof), Lemma 4, Theorem 3,
  Cor. 3′, Lemma 7 (new AFAWCT), Theorem 6, Steps A–D, §6.6 (new AFAWCT). VALID WITH FIXES: Theorem 3+ (write the constant as |Ṽ′| ≥ 1/(48π); state that
  w̃^{-1} and log w̃ are not integrable), Theorem 5 (define boundedness on finitely supported functions; the pair is KNOWN — LSUT 2012 — its failure of
  (8.4) is new). Numerics reproduced, independent Step C check agrees.
- Scope: under NTV's own M_v^{1/2} H M_w^{1/2} (measure) formulation, where weights may vanish (reading R1), N006 is answered NO for every condition,
  (8.4) included. Stricter readings (R2: w, v > 0 a.e.; R3: w^{-1} ∈ L¹; R4: w^{±1}, v^{±1} ∈ L¹; R5: Sarason's outer setting): for (8.2), (8.3), (8.5),
  (8.6) the answer stays NO by Theorem 3+ and the auditor's verified strengthenings S1, S2 (one pair with w ≥ ε > 0, v > 0 a.e., log v ∈ L¹, H bounded on
  trigonometric polynomials) — S1, S2 are auditor-verified only (no blind check); for (8.4) with positive weights the question stays open (obstruction O1:
  isolated atoms cannot work when v^{-1} ∈ L¹; sketch S3, unaudited, might close it). Required fixes: state this scope; correct the literature tags.
- No prior work studies the necessity question; it was open.

## Blind reconstruction (level 1)
- Launched 2026-12-06 20:24 PT (bc-49ce9a35…, `blind_reconstruction.md`): G1 (= Prop. 1), G2 (= Prop. 2), G3 (= Theorem 3 / 3+), G4 (= Theorem 6),
  G5 (= Lemma 7). Pending.
