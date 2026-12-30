Curated by Paata Ivanisvili

# AUDIT — target `neighbour-tail-order-3` (problem N066, Question 12.4 of Nazarov, Sodin and Volberg; 30 December 2026, PT)

**Subject.** N_z is the number of neighbours of the basin of the point z under the gradient flow of U = log|f| − |z|²/2, f the Gaussian entire function. The question asks for the order of decay of P{N_z > N}. Known (targets `neighbour-tail-lower`, `basin-counts-chains`): exp(−CN^{7/5}) ≤ P{N_z ≥ N} ≤ Ce^{−cN}.

## Verdict (30 December 2026, 01:45 PT): VERIFIED (hostile audit and blind reconstruction passed). N066 stays partial; the two bounds do not change

Text: `constructor_A.md`, md5 9a558745ec701703ac7cf18a360610b1; with the fixes: `constructor_A_v2.md`, md5 55616faa789341bde22dbd27e17a77d6.

| Claim | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| Theorem A: near-connections in D(s,D) at T-thin saddles in m distant (D,K)-regular cells have probability ≤ (Ce^{−cT})^m | VALID | PROVED, with c = 2, by another proof |
| Lemma (irregular cells): P{no S_{w_j} is (D,K)-regular} ≤ (C_D K^{−c_D})^m | VALID | PROVED |
| Lemma (critical points): E exp(βΣν_{w_j}) ≤ C_β^m for every β | VALID | PROVED |
| Theorem B: P*{N_z^{D,K} ≥ N} ≤ C exp(−cN^{7/5}) | VALID; uses (U), see I2 | PROVED (with (U)) |
| Theorem C: a proportion θ of N thin saddles with short near-connections costs Ce^{−AN} for every A, without regularity | VALID WITH FIX I1 | PROVED (with (V)) |
| Corollaries 1, 2 | VALID; Corollary 1 uses (U) | not in the statements |

**(U)** (N neighbours force ¾N thin saddles, `neighbour-tail-upper`, Theorem 1) and **(V)** (the chain of the N saddles meets fewer than N large squares, read off from the proof of Theorem 3.1 of `paper/allocation-tails`) were allowed as known in the blind reconstruction. (U) has no audit of its own; it was checked line by line in the hostile audit of the present text (issue I2) and once more by the integrator, who also compared the quoted Lemmas 4.1, 4.2 and Theorems 1.4, 4.3 with the arXiv text of the source. (V) was checked by the hostile auditor and by the integrator. Neither of them had a blind reconstruction. (Added 30 December 2026: both auditors of the paper checked (U) and (V) line by line, too, and found no gap.)

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 9a558745ec701703ac7cf18a360610b1 | the audited text |
| `FIXES.md` | eb735aefae0d28ea068146cee03a47cf | 15 replacements by the constructor (I1, I2, cosmetic I3–I6) |
| `constructor_A_v2.md` | 55616faa789341bde22dbd27e17a77d6 | the text with all replacements; md5 as announced in FIXES.md |
| `blind_statements_A.md` | 91db53f937183992dcbe885fbd4e31ac | statements given to the blind reader |
| `audit_hostile_A.md` | 425d434a4abf3f9936ce61fe8393a2d7 | hostile audit (01:23–01:34 PT) |
| `blind_reconstruction_A.md` | 6fd5f5b8b79cb2cc719b05039ff68f5c | blind reconstruction, level 1 (01:25–01:45 PT) |
| `log_A.md`, `MAIN_READY.txt` | | log and summary of the constructor; the heuristic Steps 11–15 of the log are not audited and not used |

## Which proof is printed (paper `paper/near-saddle-connections`, version 1.1, FINAL, passed two independent paper audits; the numbers are those of version 1.0)

| Paper | Proof | Source |
|---|---|---|
| Theorem 1.2 = (U), Section 3 | four exceptional events, length–time–drop inequality | `neighbour-tail-upper/constructor_A.md` (md5 cddd06f2b36e25e52decc7aac9283a0f), Section 4; the statement on the positions, s_k ∈ D(z,N²), is part of the theorem now |
| Proposition 1.3 (one estimate would suffice) | choice of Y | the same file, Theorem 3 |
| Theorem 1.6 = Theorem A with (Ce^{−2T})^m, Sections 4–6 | a polynomial perturbation that turns the field to one side along the whole curve, comparison lemma, projection to a real span | blind reconstruction, Section 3. It is shorter than the constructor's proof (first variation of the offset, chain of waiting times, small cubes) and gives the exponent 2 for all D, K |
| Theorems 1.7, 1.8 = B, C | counting | blind reconstruction, Sections 4, 5 |
| Corollary 1.9 = Corollary 1 | division by P{N_z ≥ N} | constructor, Section 9 |
| Proposition 2.4 = (V) | Steps 2, 3 of the proof of Theorem 3.1 in `allocation-tails` with large R_1 | constructor (G4) with fix I1 |
| Propositions 7.1, 7.2, Lemma 7.3 | small ball estimates on nets; comparison with a Taylor polynomial, Khavinson–Neumann | blind reconstruction, Sections 1, 2 |

Corollary 2 (D may grow slowly with N) is not in the paper; it is in `constructor_A_v2.md`.

## Issues of the hostile audit

| Issue | Where it is settled |
|---|---|
| I1: (G4) needs 64(log R_1)/R_1 ≤ 1/2 | v2; paper, Proposition 2.4 (condition and the size of β_1, β_2) |
| I2: status of (U); positions of the s_k | v2 (ledger); this file; paper, Theorem 1.2 with proof; sheet, "State of the checks" |
| I3: pairs without an admissible arc | v2; paper, Definition 1.4; sheet |
| I4, I5, I6 (notation, one sentence, small K) | v2; void in the paper (other proof; "it is enough to consider K ≥ K_0(D)") |

## Third reading by the integrator

I took no part in the checks of N066. I derived again: the blind proof of Theorem A (Sections 3.0–3.7 there) with all signs, the two lemmas on cells, Theorems B, C, (U) and (V). No error was found. One sentence was made more precise: an arc in the ρ-neighbourhood of γ_0 ends with σ_F because the other ascending separatrix of q_k(F) leaves this neighbourhood (paper, Section 5.2). Own numerical test of the two variation formulas in the comparison lemma (`paper/near-saddle-connections/code/variation_check.py`, 26 cases): relative errors at most 7·10^{−7}, signs correct. Evidence only.

## Known and new

Known: the estimates of Nazarov, Sodin and Volberg for the size of U and for long and deep gradient curves; the theorem of Khavinson and Neumann (conj(z) = r(z) has at most 5d−5 solutions, Proc. AMS 134 (2006)); Walsh's theorem on polynomial approximation on arcs (a case of Mergelyan's theorem); the Melnikov integral for the separation of two separatrices, and a polynomial perturbation for which it does not vanish along an exact connection (`paper/gef-basins`, Lemmas 3.3, 3.4; the polynomial in the printed proof of Theorem A is found in the same way); the description of neighbours by saddles (Nazarov, Sodin and Volberg, Section 12.3). New as far as we can tell: (U), Theorems A, B, C, the two lemmas on cells. The hostile auditor made a short web search on 30 December 2026.

## What is not proved

No bound for P{N_z ≥ N} is improved. Near-connections of unbounded length are not controlled, and Theorem A has constants that depend on D and K. See INTEGRATION.md, "The missing estimate".

All checks were made by automated readers.
