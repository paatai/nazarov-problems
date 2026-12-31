Curated by Paata Ivanisvili

# N066, target neighbour-tail-order-2: long separatrices of one saddle and the farthest neighbour. Audit record

State of 30 December 2026. Label of N066: unchanged, PARTIAL. Nothing in this target changes the bounds e^{-CN^{7/5}} <= P{N_z >= N} <= Ce^{-cN}.
All checks were made by automated readers (Grok Bot using Grok Build), not by human referees.

## 1. Statements
Notation: U = log|f| - |z|^2/2, gamma a descending separatrix of a saddle s of U, r the time of the flow of -grad U; clock at eta: r = 0 at the first time with |gamma-s| = eta; tau(gamma) = time at which gamma reaches a zero; D_z = largest distance |b-a_z| of a zero b whose basin is a neighbour of B(a_z)
(on the sheet: varrho_z). C, c, C_i, c_i > 0 are absolute constants; L = log(1/v).

First text, `constructor_A_v2.md`:
* **Theorem 1** (sheet: Theorem F). For every q >= 1 there is A, for all p, q >= 1 there are K, C: for 0 < v < 1/2 the probability that some saddle in D(0,1) has a descending separatrix, clock at v^8, with |grad U| >= v^p for 0 <= r <= AL, with first variation nu_{AL} >= v^q, and with tau > KL, is <= Cv. Corollaries 2, 3: two forms in which the condition on nu is explicit or can be dropped.
* **Theorem 2**: the first close approach (distance e^{-t}) to another saddle that is not nearly degenerate has probability <= C exp(-t^{c_1}). It follows from Theorem 3.
* **Theorem 3** (sheet: Theorem E(a)). For T >= 1 the probability that some saddle in D(0,1) has a descending separatrix, clock at exp(-T^{c_3}), with diam gamma([T,tau)) >= 1 is <= C exp(-T^{c_3}).
* **Corollary 4**: (SB) is equivalent to (L1) (sheet: (S), (L)); neither is proved. **Corollary 5**: (SB) implies P{D_z >= R} <= C exp(-cR^{8/5}). **Corollary 6**: a version of Theorem 1 for macroscopic separatrices.

Second text, `constructor_A2_v2.md`:
* **Theorem 4**. For M >= C, M^{C_4} <= T <= e^M the probability that some saddle in D(0,1) has a descending separatrix, clock at K^{-5}, K = C_1M^2, with U(gamma(T)) >= -M and diam gamma([T,tau)) >= 1/2 is <= C exp(-T/M^{C_4}).
* **Corollary 7, Theorem 5** (sheet: Theorem D). exp(-CR^{8/5}) <= P{D_z >= R} <= C exp(-R^{1+c}) for all z and R >= 1. **Corollary 8**: under (SB) P{D_z >= R} = exp(-Theta(R^{8/5})).

Third text, `constructor_A3_v2.md`:
* **Theorem 6**. As Theorem 4, for M^{C_6} <= T <= e^M, with the bound Ce^{-T/2}.
* **Corollary 9** (sheet: Theorem E(b)). For T >= 1 the probability that some saddle in D(0,1) has a descending separatrix, clock at e^{-T/4}, with U(gamma(T)) >= -T^{c_6} and diam gamma([T,tau)) >= 1/2 is <= Ce^{-T/3}.

## 2. Checks, claim by claim
Audited texts (md5): `constructor_A.md` 257a6de7a7a50af42cd113b8e9d35d25, `constructor_A2.md` 8959d8d6d06d62ece202031ef97cd8bc, `constructor_A3.md` 132b944529dad09bf9b1074ac65a61f7. Level 1 = blind proof from the statements alone; level 2 = the reader also had a list of lemmas without proofs.

| claim | hostile audit | blind reconstruction | level | given to the blind reader, not proved by him |
|---|---|---|---|---|
| Theorem 1, Corollaries 2, 3 | VALID | PROVED | 1 | - |
| Theorem 2 | VALID | PROVED | 2 | - |
| Theorem 3 | VALID WITH FIXES (measurability; wording "diameter") | PROVED | 2 | - |
| Corollary 4 (equivalence), Corollary 5 | VALID | PROVED | 1 | - |
| Corollary 6 | VALID | PROVED | 2 | - |
| Theorem 5 (lower bound for D_z) | VALID, independent of the first text | PROVED | 1 | - |
| Theorem 4 | VALID | PROVED given two inputs | 2 | the first text (read by him; the parts that change were derived again line by line); **Proposition 25** (see its row) |
| Proposition 25 | VALID (audit of the second text) | PROVED by a further reader | 2 | the first text with its proofs; 3.2 and 3.3 of the second text (estimates of the first text for the longer curves) |
| Corollary 7 (upper bound for D_z) | VALID | PROVED from Theorem 4 | 2 | as for Theorem 4 |
| Corollary 8 (conditional) | VALID | PROVED | 2 | the first text (proof of Corollary 5 checked); Proposition 25 is not used |
| Theorem 6 | VALID WITH FIXES (measurability) | PROVED given facts (2.1)-(2.7) | 2 | (2.1)-(2.5), (2.7): lemmas of Sections 7.0-7.5 of the first text and Section 3 of the second one; (2.6) = **Proposition 25** (see its row) |
| Corollary 9 | VALID | PROVED from Theorem 6 (with the exponent 3T/7) | 1 | Theorem 6 |

**Proposition 25 of the second text (the last open line of this record; closed on 30 December 2026, 9:26 AM PT).** It says: for a separatrix that stays above the level -M up to the time T and has a long slow passage there is a direction g of norm 1 that does not disturb the earlier slow passages and for which the second variation of the flux offset is at least exp(-K^C) in absolute value,
no matter how far the curve travels. Theorem 4, Corollary 7, Theorem 6 and Corollary 9 rest on it; Theorems 1, 2, 3, 5 and Corollaries 2-6, 8 do not. *Audits:* proof checked line by line in the hostile audit of the second text (own derivation of the main identity) and once more by the integrator (Sections 4-9: Lemmas 26-30, the identities (8.2), (8.3),
the sizes in 6.2, the cases (I), (II); Lemmas 8, 14, 16, 19, 22, 24 and Section 7.9 of the first text were taken as proved there); no gap was found. The blind reader of the second text had tried to prove it and had not succeeded. *Blind reconstruction, level 2* (`blind_reconstruction_P25.md`, 8:53-9:26 AM PT): **PROVED**, by a further reader who had the statements of the lemmas (`blind_level2_P25.md`) and the first text with its proofs. Every lemma of the list is proved as stated, some in a stronger form; no statement had to be corrected. Taken as given there: that the bounds (7.2) and Lemmas 8(i), 9(i), 14-19 of the first text hold for the longer curves, too (3.2 and 3.3 of the second text); this was checked in the hostile audit of the second text, and its blind reader derived Lemmas 14-18 again for these curves. In his Section 15 the reader names four places at which the proof needs care; `constructor_A2_v2.md` treats them in this way (compared by the recorder: 7.1 cuts the derivative of V, step 2 of Lemma 27 uses the exponential form of Lemma 14(iii), 6.2(c) uses (Z1') at r = 0, 9.3 has the factor e^{-q/2}). For curves in a disc of radius M the corresponding statement (Proposition 20 of the first text) has
a blind proof at level 2. So every statement of this record has now a hostile audit and a blind reconstruction.

## 3. Who read what
* First text: hostile audit `audit_hostile_A.md` (4:42-5:29 AM PT); blind reader `blind_reconstruction_A.md` (4:42-7:22 AM PT; level 2 file opened at 6:06 AM). The blind reader had been an auditor and the merger of the paper near-saddle-connections, so he knew that paper; he did not open the texts of this target.
* Second text: hostile audit `audit_hostile_A2.md` (4:42-5:03 AM PT); blind reader `blind_reconstruction_A2.md` (4:42-6:26 AM PT). For level 2 he got the first text and the statement of Proposition 25.
* Third text: hostile audit `audit_hostile_A3.md` (6:06-6:33 AM PT), by the auditor of the first text; blind reader `blind_reconstruction_A3.md` (6:06-8:16 AM PT; level 2 file, written by the auditor, opened at 8:09 AM).
* Proposition 25: blind reader `blind_reconstruction_P25.md` (8:53-9:26 AM PT). He got `blind_level2_P25.md` and the first text with its proofs; he did not read the second and the third text, the audits and the other blind reports.
* No auditor and no blind reader took part in the construction. The integrator (this record) took no part in the construction or in the earlier checks.

## 4. What this means for the question, and what is not proved
Question 12.4 of Nazarov, Sodin and Volberg asks for the order of decay of P{N_z > N}. *Known now, as before:* e^{-CN^{7/5}} <= P{N_z >= N} <= Ce^{-cN}. New is only the model case with one saddle.
* *Farthest neighbour.* Before: exp(-CR^{14/5}) <= P{D_z >= R} <= C exp(-cR(log R)^{3/2}). Now: exp(-CR^{8/5}) <= P{D_z >= R} <= C exp(-R^{1+c}). Expected: 8/5. The constant c is extremely small (c = 1/(C_4+3), where C_4 is larger than 10^9 with the constants of the text).
* *Travel time of a separatrix.* Exponential bound for one saddle above the level -T^{c}; stretched exponential bound without a condition on the level.
Not proved:
1. (SB) and (L1), that is, the exponential bound for all separatrices of one saddle. Open are separatrices below the level -T^{c} at the time T, and separatrices that are slow close to their end. In the situation of the statement (U) of `targets/neighbour-tail-order-3` the level is -M with M at least of the order T^{1/2}, so the first class matters.
2. The exponent 8/5 in the upper bound for D_z without a hypothesis. It would follow from Theorem 6 with the threshold T >= M^4/100 in place of T >= M^{C_6}.
3. Any joint estimate for N saddles, in particular the estimate \eqref{missing} of the sheet; any superlinear exponent for N_z.
Since the constants are extreme (c_3 about 10^{-10}, c_6 <= 3*10^{-10}), Theorem 3 and Corollary 9 are qualitative statements.

## 5. Novelty and credit
Searches of 29 and 30 December 2026 (web, arXiv; Section 11 of the first text, Section 13 of the second one) found nothing on the travel time along separatrices, on the farthest neighbour or on the tail of N_z. Verdict: new as far as we can tell. The auditors did not repeat the search.
From the literature: the law e^{-2t} of the travel time, Liouville's theorem, the bounds for long and deep gradient curves, "length^2 <= time x drop", the balance of slope and depth of a crest with the exponent 8/5 (F. Nazarov, M. Sodin, A. Volberg, Geom. Funct. Anal. 17 (2007), Theorems 1.3-1.5, 4.3, Lemma 4.1, Sections 8, 9.2, 12.2);
the Gaussian correlation inequality (T. Royen 2014); inequalities of Sidak, Anderson, Brascamp-Lieb and Bernstein-Walsh. From this project: the first variation of a separatrix (`paper/gef-basins`), the fork (`paper/allocation-tails`, Section 5).
New in the method: the rotation of (f,g) for an independent copy g together with the area of the set of slow points; the lower bound for the second variation when the first one is degenerate; the restriction to a box of directions whose small probability cancels; the product of the factors of all slow passages.

## 6. Corrections
See FIXES.md: 22 corrections (3 were required: measurability in two texts, one wording). Both the audited and the corrected versions are kept.

*(Added 31 December 2026, 13:35 PT.)* `FIXES_2.md`, written by the constructor on 30 December 2026, 10:14 AM PT, has seven more corrections, S1 to S7. All are cosmetic. They come from one more hostile reading of Sections 3 to 11 of the second text and of the third text, by a reader who did not know the earlier checks. His verdict: Theorem 4, Corollary 7, Theorem 6 and Corollary 9 are correct, and no step needs a new argument. The list was compared with the corrected texts today: every quoted passage is there, and the new wording is right. The corrected texts were not changed again; read them together with this list.
At its end the list has two additions, (i) on the farthest saddle on the boundary of a basin and (ii) a consequence for N_z. They were read by their author only and are used nowhere.

## 7. Files
`constructor_A.md`, `constructor_A2.md`, `constructor_A3.md` (audited versions); `constructor_A_v2.md`, `constructor_A2_v2.md`, `constructor_A3_v2.md` (corrected versions, to be cited); `apply_fixes.py`, `FIXES.md`, `FIXES_2.md`; `audit_hostile_A.md`, `audit_hostile_A2.md`, `audit_hostile_A3.md`;
`blind_statements_A.md`, `blind_statements_A2.md`, `blind_statements_A3.md` (what the blind readers got at level 1); `blind_level2_A.md`, `blind_level2_A3.md` (lists of lemmas for level 2; the reader of the second text got the first text and Proposition 25 instead); `blind_level2_P25.md` (statement and lemmas of Proposition 25), `blind_reconstruction_P25.md`; `blind_reconstruction_A.md`, `blind_reconstruction_A2.md`, `blind_reconstruction_A3.md`;
`code_audit_A`, `code_audit_A2`, `code_audit_A3`, `code_blind_A`, `code_blind_P25` (called `n066_P25_blind_code` in the report) (small programs of the readers; evidence only, no proof depends on them); `MAIN_READY.txt`, `MAIN_READY_A2.txt`, `MAIN_READY_A3.txt` (notes of the constructor). In the reports the texts are called T3 or [A], D2 or [A2], A3.
`code_A` (programs of the constructor for Section 8 of the first text, with outputs, and in `code_A/readers_section7` the programs of the two readers of its Section 7; numerical tests, no proof depends on them; added on 31 December 2026).

## Recorded

30 December 2026, 08:55 PT. Published in commit 84daa822d (08:53 PT). Entered: `problems.yaml` (N066; its target stays `neighbour-tail-lower`), `catalog/openness/C1_random_zeros.md` (P037-Q4), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and dated notes in `targets/neighbour-tail-order/NOTE.md`, `SKETCH.md` and `paper/near-saddle-connections/STATUS.md`. N066 stays **partial**, literature status STILL OPEN; no count changed.

30 December 2026, 09:45 PT. The blind reconstruction of Proposition 25 is entered: sheet N066 ("State of the checks"), `problems.yaml` (N066), `catalog/openness/C1_random_zeros.md` (P037-Q4), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. No label and no count changed.

31 December 2026, 13:35 PT. Added: `FIXES_2.md` and `code_A`. No theorem, no label and no count changed.
