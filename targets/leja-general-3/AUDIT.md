Curated by Paata Ivanisvili

# N162, Leja points: audit record of leja-general-3 (package n162B)

30 December 2026, 04:08 PT. EX = the exchange folder. All constructor texts are by constructor B. Problem N162 stays **partial**.

## 1. Which theorem has which check

| Item | Text (md5) | Statement | Hostile audit | Blind reconstruction |
|---|---|---|---|---|
| 1 | constructor_B.md (8be16ca37ccda69edfbaddc5ba146178), Theorem 9 | outer boundary in a finite union of pairwise disjoint simple polygons and polygonal arcs, all angles in (0,2 pi). NO branch points | n162_B3_audit_hostile.md (a9c91aca505984f2c01d255bc32d4469): VALID; x_0 in K arbitrary: Theorem 9' there | n162_B3_blind_reconstruction.md (a2137c02e320e2d6c3be17b208f86bbd): all three claims PROVED, level 1 |
| 2a (B2) | constructor_B2.md (134ccfba01b170d33c3c72be92546fcd), Theorem 1 | outer boundary in a finite union of line segments (letter T, crosses, all polygonal graphs). Contains item 1 | n162_B2_audit_hostile.md (d3874c8f5891d6503f4a76e2d94511cc), Part 1: VALID WITH FIXES | n162_B2_blind_reconstruction.md (179ea28112b70756b664573befae3136): main claim PROVED at **level 2**, the operator (Claim 2) PROVED at level 1 |
| 2b (B2, addendum) | constructor_B2_curved.md (409a17240423a9b9ebc7d6951756bb65), Theorem 2 | the same for finite plane graphs with C^4 edges and positive angles | the same report, Part 2: VALID WITH FIXES | **none.** The blind statements say "Not claimed: curved sides" |
| 3 | constructor_B3.md (e1d005530bc9dfb24c96eea1d362048c), Theorem 1 | all uniformly perfect and uniformly disconnected K | n162_B3cantor_audit_hostile.md (4b505205b6a05778a1adf2942a5612e2): VALID WITH FIXES | n162_B3cantor_blind_reconstruction.md (f1d80aa4860c022d5fe7ea97e4236a48): both claims PROVED, level 1 |
| 4 | constructor_B4.md (c1e47ae129c50de89a364a228b4651d0), Theorems 1, 2 | supermartingale criterion (S_e); outer boundary a finite disjoint union of C^{1,a} Jordan curves | n162_B4_audit_hostile.md (f40d5946bc1883aff2b3d02f192ba54e): VALID; also subsets of such curves, x_0 arbitrary, and a proof that (S_e) fails at re-entrant corners and for the letter T | n162_B4_blind_reconstruction.md (b15f898c04f8a3c8e8e5951bf43e1a1e): both claims PROVED, level 1 |

Names that are easy to mix up: "n162_B3_audit_hostile" and "n162_B3_blind_reconstruction" belong to item 1, but "n162_B3_audit_version" is the text of item 3. The assignment of the task called item 1 "polygonal graphs": graphs with branch points are in item 2 only.

On the sheet: case (1) = item 2a, case (2) = item 4, case (3) = item 3. Item 2b and the Key Lemma (Section 5, no. 3) are on the sheet as "two further statements with fewer checks".

**Level 2 for item 2a, said openly.** The blind reader proved the existence of the operator A (Claim 2) from the statement alone. With the main claim the reader was stuck and said so in a first version of the report. Then the reader received `blind_level2_B2.md` (md5 4c1f112202451cb2e9bcdb127c4a71d4): the statements of the key lemmas L2-1 to L2-6 (reduction to one process, slack on the whole edge, first nodes, creeping and splitting nodes, summation) without proofs, with one-sentence ideas for L2-4 and L2-5.
All proofs in the report are the reader's own, and they differ from the constructor's: an explicit positive kernel (harmonic measures swept from a small circle about z with the density 1-cos 2 phi) in place of the compensating kernel psi_z; a minimax argument for the slack on the edge (Lemma S); a second order equation for the occupation density in place of excursions (Lemma C); an own overshoot lemma (Lemma Q).
So the statement for straight edges has two different proofs, but the plan of the second one was not found independently. Item 1, polygons without branch points, has a blind reconstruction of level 1.
The integrator read the report, derived Lemma S (steps 1 to 4) and Lemma P(c) again, and did not check the other lemmas line by line.

**Starting point.** The blind statements for items 1, 2a and 4 assume that x_0 lies on the outer boundary, too. The extension to all x_0 in K is from the hostile audits (item 1: Issue 2; item 2: Issue 4; item 4: Issue 4) and is proved in Lemma 2.5 of the paper.

## 2. The common frame

(S_e) is not a frame for all items: it fails for polygons with a re-entrant corner (proved in the hostile audit of B4; printed as a proposition in the paper) and it implies a lower bound c s^3 for the equilibrium measure of discs of radius s (blind reader of B4, Section C3), so it also fails for Cantor sets on which this measure is too small near some point. The paper therefore uses a weaker property, the *hitting property*: there are a Markov process Z that hits points and a number C_0 such that for all X, y and all finite F the mean of log|Z_{T_F}-X| is at most log|y-X| if C_0 dist(X,F) <= |y-X|, and at most log max(|y-X|, dist(X,F)) + C_0 always.
It does not contain tau and n. Items 3 and 4 satisfy it, and (S_e) implies it. For graphs we do not know it; there the sum of the costs is estimated directly.

In the reduction a node is added to the set F only if its cost is positive (rule of the blind reader of item 3). So the term l p_i has to be paid only for these nodes, and x_0 in K can be arbitrary in all items (Lemma 2.5 of the paper; this replaces the separate proof of Theorem 9').

## 3. Which proof is printed

| Item | Printed proof | Read by |
|---|---|---|
| criterion, reduction | hostile auditor and blind readers of items 3, 4, in the form above | written and derived again by the integrator |
| 4 (smooth curves) | proof of the blind reader (kernel k_1 + small multiple of a stable kernel); the truncation of the constructor | blind reader, integrator |
| 3 (Cantor sets) | proof of the blind reader: tree of clopen pieces, flux identity, elementary boundary Harnack principle. It uses one cited theorem on heat kernels [BGHH, Corollary 2.13(c)] in place of the literature on uniform domains, so the fixes R1, R2 of the hostile audit are not needed; the literature named in R3 is credited | blind reader, integrator |
| 2a, 2b (graphs) | constructor_B2 with the addendum on curved edges and all fixes | hostile auditor, integrator |

## 4. Fixes of the hostile audits and where they are carried out

| Fix | Where |
|---|---|
| B2, Issue 1: density of a re-entrance is comparable to delta * (sum over all rays) | Lemma 5.9(c), text on the density of the entrance points in Section 5.7 |
| B2, Issue 2: crossings from the level o to o+1 | proof of Lemma 5.12 |
| B2, Issue 3: definition of an attempt | proof of Lemma 5.17, part (3) |
| B2, Issue 4: x_0 arbitrary | Lemma 2.5, case k = 0 |
| B2, Issue 5: r = 2c_*d in Lemma 5.7(d), and the other cosmetic points | Lemmas 5.7, 5.11 |
| B2 curved, C1 to C4 (definition of a graph; conformal map of a curved sector; cut-off by arc length; arc length in Section 5.7) | definition in Section 1.2, Lemma 5.4, Section 5.3, Section 5.7 |
| B3, R1 to R3; names and credits C1 to C7 | Section 4 (new proof, see above), Remark 4.17, bibliography |
| B4, Issues 1 to 4 (conservative; closed disc; subsets; x_0 arbitrary) | Sections 2.5, 3.2, proof of Theorem 2 |

The remark of the hostile auditor that C^{1,1} edges are enough for item 2 has no second reader. It is not used and not mentioned in the paper.

## 5. Points found by the integrator

1. Re-entrances: if Z jumps into a delta-disc about a vertex, a re-entrance follows at once. Lemma 5.12 has to stop before it, and Lemma 5.17 has to treat both moves as one. This is now said in Lemmas 5.9, 5.10 and in the two proofs; no statement changes.
2. The process needs a maximum point M that is not close to a vertex; the proof uses a point M' near M with |w_n(M')| >= ||w_n||/2.
3. **New statement, not in any checked text: Corollary 6 (Key Lemma).** The reference points in the proof are only later nodes. So every path of Z gives a chain as in the quotient I_tau of the source, and the mean over the paths gives I_tau(x_0,...,x_q) <= (eD/Delta)^{C(1+log(1/tau))} for all distinct points of a set with the hitting property. This holds for disjoint C^{1,a} curves, none inside another one, and for the sets of item 3. It answers Problem 10.3 of paper/leja-complex, and Problem 10.2 for two circles outside each other. It has one reader (the integrator) and an exact numerical test (code/key_lemma_test.py: 36 configurations on an ellipse, two circles and a Cantor set, up to 4096 points: log I_1 at most 0.6 and log I_0.3 at most 1.8; the known counterexample in the disc grows as expected). **Paper auditors should attack it first.** On the sheet it is marked "not independently checked".
4. The bound ||w_n|| <= C n^C cap(K)^n is derived in Lemma 2.5; it was known on the sheet as a consequence of polynomial growth.

## 6. What stays open

Polynomial growth for all uniformly perfect sets; quasicircles; Lipschitz graphs; cusps; tau < 1 with points inside curved or non-convex boundaries; explicit exponents. Checks that are missing: a second reader for curved edges (item 2b) and for Corollary 6.

## 7. Recorded

30 December 2026, 04:30 PT. Published in commit 30a985a5f (04:19 PT). Entered: `problems.yaml` (N162; its target stays `leja-general-2`, because the record of the results (1) and (2) there is in that folder), `catalog/openness/E2_approx_fourier.md` (P129-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, a dated note in `../leja-general-2/AUDIT.md` and in `paper/leja-planar-sets/STATUS.md` (open question (a)). N162 stays **partial**, literature status PARTIALLY SOLVED; no count changed. The two statements with fewer checks (curved C^4 edges; Corollary 6) are marked in `problems.yaml` and in LOG. Problems 10.2 and 10.3 of `paper/leja-complex` get a note only after Corollary 6 has been checked.

**Added on 30 December 2026, 06:15 PT.** Both paper auditors derived Corollary 6 and all proofs for C⁴ edges again, independently of each other (`AUDIT_paper_1.md` and `AUDIT_paper_2.md` in `paper/leja-graphs-cantor`): VALID. There is no blind reconstruction of these two parts. So the words "one reader" and "not independently checked" in Section 5, no. 3, and the second readers that Section 6 asks for are out of date. The paper is final (version 1.1, commit bd726cb61). It follows that Problem 10.3 of `paper/leja-complex` has the answer yes, and Problem 10.2 has the answer yes if the two circles lie outside each other; for two nested circles it is open.

**Added on 30 December 2026, 10:09 PT.** The general question for uniformly perfect K has the answer no (`targets/leja-general-2/constructor_A2_up.md`, Theorem 12). Record: `targets/leja-general-2/AUDIT_U.md`. For connected K it is open.

---

# Second part (30 December 2026, PT): the texts B5 and B6 of constructor B

This part changes no label and no count. Names: ell = log(1/tau); (NC) = "no crowds", see Theorem 1 of B6; I_tau = the quotient in the Key Lemma of the source.

## 8. Which statement has which check

**B5** (`constructor_B5.md`): sets with small gaps; the limit of all methods that use only the external field of the earlier nodes. **B6** (`constructor_B6.md`): a chain inequality for all tau-Leja sequences in the plane, and a criterion.

| Statement | Hostile audit | Blind reconstruction | Sheet |
|---|---|---|---|
| B5, Theorem 1: nodes anywhere on a finite union of segments, loss <= C(Gamma,ell) log(1/delta), constants independent of gaps in K | VALID WITH FIXES (repairs of `constructor_B2.md`, one line on bounded faces) | PROVED at **level 2**: the reader received the statements of the key lemmas (`blind_level2_B5.md`); the proof does not use `constructor_B2.md`. The reduction of the second half (uniformly perfect K, the example K_delta) is level 1 | (b), paragraph "Points on all segments, small gaps" |
| B5, Theorem 2(a), (b): weighted sequences with loss exp(-c N^{1/2}) in a disc, exp(-c log^2 N) on an Ahlfors regular continuum | VALID | PROVED, level 1; simpler points for (a) (N <= 8R^2+1, distances >= 1/4) | (h), second part |
| B5, Theorem 3: every greedy chain in the plane loses at most C(A)(1+ell) m^{1/2} log m | VALID | PROVED, level 1 | (h), second part, in terms of I_tau |
| B5, Proposition 4: bounded stage increments give the polynomial bound | VALID | PROVED, level 1 | not on the sheet |
| B6, Theorem 1: uniformly perfect K, doubling equilibrium measure and (NC) give the polynomial bound | VALID WITH FIXES; one real gap in Lemma 5(i), closed by another definition of a "long step" | PROVED, level 1, with another argument (discs of radius about rho_T, excursions); that proof does not have the gap | (j) |
| B6, Theorem 2: chain inequality with the gain (N-b-1) gamma_b, no hypothesis on K or on the sequence | VALID | PROVED, level 1; the lemma on the landing point in a stronger form. Remark of the reader: as a mere statement of existence this lemma is weak, so the inequality has to be read with the construction | (j), with the construction |
| B6, Proposition 3: (NC) for the circle, tau = 1, A_0 = 4 | VALID | PROVED, level 1 | (j) |

Found during the checks:

| Statement | Written by | Other readers |
|---|---|---|
| Proposition X: for some tau_0 < 1 a tau_0-Leja sequence of the circle with 2q consecutive nodes in an arc of measure <= 1/(2q), for every q (`audit_hostile_B6.md`, 7.1 to 7.5) | hostile auditor | the integrator read the proof line by line and tested the construction for q = 1, 2, 3 with an own program (`code_integrator/check_prop_X.py`). No error found |
| Proposition Y: for tau = 1 the constant in (NC) is not controlled by the doubling constant and the constant of uniform perfectness (same report, 7.7), and the quantitative form 7.8 | hostile auditor | none |
| Blockwise form of Theorem 1 of B6 (R1), and polynomial constants in place of Lemma 6 (R2) | hostile auditor | R1: integrator. R2: none (read, not checked) |
| Section 7 of `constructor_B5_v2.md`: Theorems 2 and 3 of B5 in terms of I_tau; for separated points of the plane log I_tau <= C(1+ell)(D/Delta) log(eD/Delta), and log I_1 >= c D/Delta occurs | integrator | none at that time: the statements for weights and chains were checked, the translation was not. Later both auditors of `paper/leja-all-compact-sets` derived the translation again (Corollary 6 there; final since 30 December, 13:19 PT). Test: `code_integrator/i_tau_size.py` (log I_1 about D/Delta for up to 2392 points) |

## 9. Files of the second part

| File | md5 | Content |
|---|---|---|
| `constructor_B5.md` | 9d8ac50042abfcac0ed6fd4baf1af0a5 | audited text, unchanged |
| `constructor_B5_v2.md` | 0418bc3c9c7a1ae9a5c394c7f1fec732 | version 2 with all corrections, without the unchecked parts; new Section 7 |
| `constructor_B6.md` | b4b566b435a406bfebe606c769f2b6b5 | audited text (its second version), unchanged |
| `constructor_B6_v2.md` | ab640d5e3d01d0012b7c63f1b586422a | version 2 with all corrections |
| `blind_statements_B5.md`, `blind_level2_B5.md`, `blind_statements_B6.md` | c0942314..., 13ab11ed..., 65cc4fff... | what the blind readers received |
| `audit_hostile_B5.md`, `audit_hostile_B6.md` | 1df17c10..., 7a9792a9... | hostile audits |
| `blind_reconstruction_B5.md`, `blind_reconstruction_B6.md` | 02ad0acf..., e7813933... | blind reconstructions |
| `code_B/` (gap_test, qstar_rings, ring64, ring_lemma, tails, chain_test, chain_jumps) | - | programs of the constructor (evidence only) |
| `code_audit_B5/`, `code_blind_B5/` | - | programs of the hostile auditor and of the blind reader for B5. The programs of the auditor of B6 were not handed over |
| `code_integrator/` | - | check_prop_X, i_tau_size, with output (evidence only) |

A first version of the text B6 (md5 d698b2ec52551a4292dade40ff495d97, with a second hypothesis on holes) was replaced by the constructor before it was reported. The blind reader proved its statement, too (appendix of the report).

## 10. Points of the hostile audits and where they are carried out

| Point | Carried out |
|---|---|
| B5, Fix 1 (three local repairs of `constructor_B2.md`), Fix 2 (Lemma 5(g), bounded faces) | version 2, end of Section 3. The printed proof in `paper/leja-graphs-cantor` has the three repairs of Fix 1 already |
| B5, Fix 3 (status lines) | version 2, head, ledger, Section 3 |
| B5, Fixes 4, 5, 6 (h is continuous; sequences are finite; finite energies; the example K_delta) | version 2, after Theorem 2, 4.1, Section 5, Section 3 |
| B6, Issue 1 (the motion can leave B(Z,R*) without landing and come back) | version 2, definition of a long step in Lemma 5 and the text on the energy; Section 9, no. 1 |
| B6, Issues 2a, 2b, 3, 4 | version 2, Lemma 5(i), Lemma 4, (H) |
| B6, Issue 5 (a segment is not an example of a uniform complement) | version 2, Section 1; the sheet names only quasicircles |
| B6, Issue 6 (dependence on A_0), R1, R2 | version 2, 5.2 |
| B6, Issue 7 (what (NC) can do) | version 2, head, Section 1 "Meaning", Section 8; sheet (j), "What the condition can do" |

## 11. Not checked, and left out in the versions 2

B5: Sections 6.2 to 6.4 (attempts for quasicircles; nested rings in a reduced model), 7, 8, 11, and the programs that belong to them (well4.c, well6.c, anneal_k.c). B6: Section 8, items 2 and 3 (disconnected sets in a reduced model; how crowds could be controlled), Section 10, and two_comp.c, two_crowd.c. These parts are sketches and heuristics. Do not quote them. Exact Leja sequences of two circles do not show the effect of the reduced model in B6 (hostile report on B6, Section 4).
The version of B5, Theorem 1, for C^4 arcs (circle with a gap) was checked less carefully and has no blind reconstruction.

*Log of the constructor (added 31 December 2026, 13:46 PT).* `log_B.md` (md5 0ab4bebac47b54972da8fad56d74d1d1) is his working log in the state of 30 December 2026, 04:19 PT, items 1 to 129. It contains ideas, heuristics and sketches. The log itself was not audited, and no proof refers to it. The items 157 to 171, which `constructor_B5.md` names in 6.2, belong to a later state that is not stored; the text says itself that they are not to be used as proved.

## 12. What the second part says about the problem

- *New positive statement:* for compact subsets of finite unions of segments the nodes may lie on all segments, and the constants do not see gaps in K.
- *Why the method stops:* the proofs that use the earlier nodes only through h_j = log max|w_j| - log|w_j| >= 0 on K and h_j(x_j) <= ell cannot give the polynomial bound for the continuum K_o of Theorem 2(b). For separated points of the plane the quotient I_tau can be as large as exp(c D/Delta), and never larger than exp(C(1+ell)(D/Delta) log(eD/Delta)).
- *A tool:* the chain inequality. It holds for all tau-Leja sequences, loses O(1) and a logarithm for each jump, and has a gain from holes.
- *A criterion:* under a doubling equilibrium measure, for instance on quasicircles, "no crowds" implies polynomial growth. It is sufficient, not necessary, and settles no new set K. For quasicircles and tau = 1 it is open whether it always holds. An improvement would need a version on average over the dyadic lengths of the tail, with an almost linear dependence on A_0 (hostile report on B6, 7.8).
- This part does not decide for which other sets K the growth is polynomial.
- *Relation to the counterexample of the same day.* For general uniformly perfect sets polynomial growth is false (`../leja-general-2/AUDIT_U.md`, Theorem 12; published at 10:05 PT). So "Polynomial growth for all uniformly perfect sets" in Section 6 is answered: no. The set there has no doubling equilibrium measure, and the last points of its Leja sequences come in crowds; so there is no contradiction to Theorem 1 of B6, and the two conditions cannot both be dropped there. Proof: `note_main_theorem_set.md` (one reader). The texts B5 and B6 were written before the counterexample was known to their author; their remarks on the general case, and those in the reports, ("open", "the reduced model supports the polynomial bound" in B5, Sections 6.4 and 7) are superseded.

**Integrator (third reader):** read both texts and the four reports completely; no error found beyond the points in Section 10. Not contained in a paper.

## Recorded (second part)

30 December 2026, 10:59 PT. Published in commit 7153bc7e8 (10:38 PT). Entered: `problems.yaml` (N162; its target stays `leja-general-2`), `catalog/openness/E2_approx_fourier.md` (P129-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and dated notes in the `STATUS.md` of `leja-graphs-cantor`, `leja-complex` and `leja-doubling`. The second part changes no label and no count.

---

# Third part (30 December 2026, PT): the text B7 of constructor B, an upper bound for all compact sets

This part changes no label and no count: N162 is solved, the answer is no (`../leja-general-2/AUDIT_U.md`). The question how large the growth can be for uniformly perfect sets is our own; the source does not ask it. All readers named here are automated readers, not human referees. ell = log(1/tau); delta_N = smallest distance between two of the points x_0,...,x_N; L_N = log(22/delta_N).

## 13. Which statement has which check

| Statement (`constructor_B7.md`) | Hostile audit (10:20 to 10:36 PT) | Blind reconstruction (10:20 to 10:35 PT) | Sheet |
|---|---|---|---|
| Theorem 1: for every infinite compact K, diam K <= 1, and every tau-Leja sequence log(‖w_N‖/|w_N'(x_j)|) <= C(ell) L_N log^2 N log(2 + L_N log N), 0 <= j < N | VALID, 7 cosmetic remarks | PROVED, **level 1**, with the smaller factor log(2 + log N) in place of log(2 + L_N log N) | "The best known upper bound", first part, in the form of the blind reader |
| Theorem 2: uniformly perfect K: |w_n'(x_k)| >= exp(-C log^3 n loglog n)‖w_n‖, Lambda_n <= exp(C log^3 n loglog n) | VALID | PROVED, level 1 | the same, second part |
| Proposition 1: three exact identities for the Markov chain of the nodes | VALID, with another derivation of (c); numerical tests | not in the statements for the reader | idea of the proof |
| Remark 1 in Section 5: regular K with n G(d) <= 1, bound C l^3 log l, l = log(en/d) | correct | contained in the setting of the reader's Part B only for Hoelder continuous Green functions | result (c), one sentence |
| Remarks 2, 3, 4 in Section 5 (individual radii, sharpness of the method, external fields) | not checked; remark 2 contains an expectation | - | not used |

The blind reader disclosed that he had written the blind reconstruction of an earlier statement of this problem (exp(C log^4 n), `../leja-general-2/blind_reconstruction_A.md`). So the descent in the index and the second moment argument are his own older work; the version without any assumption on K and the count that saves a logarithm were found from the statements alone.

**Two different proofs.** Constructor: point charges with a finite diagonal, exact identities, elimination with logarithms of random sums. Blind reader: Brownian motion and small discs, first and second moments, a count of the pairs (dyadic block, dyadic class of the hitting probability) that a path meets.

## 14. Files of the third part

| File | md5 | Content |
|---|---|---|
| `constructor_B7.md` | 43a177755d6ccec3049dfb1761fca4d4 | audited text, unchanged |
| `constructor_B7_v2.md` | 8b4f1f2f0cc59b5fc61bc08b0b6a9fee | version 2 with the seven remarks |
| `blind_statements_B7.md` | 367f2ab8e8ecb27931da57b1837197f2 | what the blind reader received (Theorems 1 and 2 only) |
| `audit_hostile_B7.md` | 2e481d19329a165a06640858b68c011c | hostile audit |
| `blind_reconstruction_B7.md` | 77ad3e560641f3c5346b5274d932b38c | blind reconstruction |
| `code_B/record_identities.py` | - | program of the constructor (evidence only) |
| `code_audit_B7/` | - | programs and output of the hostile auditor (evidence only). `tree_limit.py` belongs to the remark on ultrametric kernels at the end of Section 3.4 of the audit; it is not needed for the claims |

## 15. Remarks of the hostile audit and where they are carried out

| Remark | Carried out |
|---|---|
| 1 (scaling), 2 (what "p can hardly increase" means), 3 (dependence on ell), 4 (rare indices), 5 (pairs (l,t) with t < N), 6 (reference for uniformly perfect sets), 7 (K may be finite) | version 2, list in its Section 7. In the paper: 1 Section 4, first line; 2 Section 1.4, (1.6), and Lemma 4.4; 3 Theorem 1; 4 Lemma 4.3; 5 not needed (the extremal pair is chosen at the beginning, Section 4.1); 6 after Corollary 3; 7 after Theorem 1 |

## 16. The paper

`paper/leja-all-compact-sets` (15 pages; version 0.9, a draft, when this was written; version 1.0 is final since 30 December 2026, 13:19 PT, two independent paper audits). Its proof joins the two proofs: the exact identities of the constructor and the count of the cells of the blind reader. The integrator changed three things: (1) the radius is delta^2/100 in place of delta/22; then all self-energies lie between lambda and 4 lambda, lambda = log(10/delta), and this gives the factor log(2 + log N) without further work; (2) the visiting probabilities are computed by reciprocity, so that the Green function of the finite set and the lemma on adding a node are not needed;
(3) the extremal pair is chosen first, so that no induction or closing argument is needed. **This version of the proof has one reader so far** (the integrator, with a numerical test of all identities and of the inequalities (3.6), (3.7) and Lemma 4.2). The table in `STATUS.md` of the paper says for each statement what was checked before.

New in the paper, one reader so far: a lower bound for |w_n(z)| at all points z of the plane; the bound for Lambda_n without any regularity of K; the distribution of the points in windows of indices with the new error (it replaces C l^4 in result (c) of the sheet); the exact formula for the sum of p_t^2 lambda_t, which gives a short proof of Theorem 3 of B5; one fixed continuous weight: exp(C sqrt(n) log n). *(Added on 31 December 2026: "one reader so far", here and in (3) above, describes version 0.9. Both paper auditors have derived all of this again: valid.)*
From the second part the paper contains Theorems 2 and 3 of B5 and their form for the quotient I_tau. Theorem 1 of B5 and the text B6 are not in it.

## 17. What the third part says

- For uniformly perfect plane sets Lambda_n <= exp(C log^3 n loglog n); before: exp(C log^4 n). For some of them Lambda_n exceeds every power of n for infinitely many n. The right order is not known.
- For all infinite compact sets, also of capacity zero, the exponent n-1 in the trivial bound (diam K/delta_n)^{n-1} can be replaced by C(tau) log^2 n log(2 + log n).
- The sequence must have no weight: with weights that depend on n the exponent can be as large as c sqrt(n)/log n (second part, B5), and it is never larger than C(1+ell) sqrt(n).
- Open: whether the factor log(1/delta_n) is needed; connected sets.

**Integrator (third reader):** read the text and both reports completely and derived every step again when writing the paper; no error found.

## Recorded (third part)

30 December 2026, 11:41 PT. Published in commit 1eafa9aae (11:32 PT). Entered: `problems.yaml` (N162; its target stays `leja-general-2`, and its date stays the time of the solution), `catalog/openness/E2_approx_fourier.md` (P129-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, one dated sentence in `../leja-general-2/AUDIT_U.md` and in `../leja-general-2/AUDIT.md`. N162 stays **solved**, the answer is no; no count changed.

Added at 14:07 PT: the paper `leja-all-compact-sets` is final since commit b4e87ff62 (13:19 PT). Entered: `problems.yaml` (N162, state of the paper), `catalog/openness/E2_approx_fourier.md` (P129-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N162 stays **solved**; no count changed.

---

# Fourth part (30 December 2026, PT): the text B8 of constructor B, the upper bound with log^2 n

Prepared by the integrator, who took no part in the checks. Note on Section 16: the paper `leja-all-compact-sets` is final since 30 December 2026 (version 1.0, commit b4e87ff62, 13:19 PT); both paper audits derived its proof again.

## 18. Which statement has which check (B8)

| Statement (`constructor_B8.md`) | Hostile audit (11:42 to 11:56 PT) | Blind reconstruction (11:42 to 13:00 PT) | Sheet |
|---|---|---|---|
| Theorem 1: for every infinite compact K, diam K <= 1, and every tau-Leja sequence log(‖w_N‖/\|w_N'(x_j)\|) <= C(ell) L log N (log L)^7, L = log(1/delta_N)+log N+10, N >= 2, 0 <= j < N | VALID | level 1: NOT DONE (stuck, said openly); **level 2: PROVED**, exponent 7 | "The best known upper bound", first inequality |
| Theorem 2: uniformly perfect K, n >= 3: \|w_n'(x_k)\| >= exp(-C log^2 n (loglog n+1)^7)‖w_n‖, Lambda_n <= exp(C log^2 n (loglog n+1)^7) | VALID | level 2: PROVED | the same, second part |
| Lemmas 1 to 16, Propositions 8 and 9 | VALID, five cosmetic remarks | the six key steps K1 to K6 (`blind_level2_B8.md`): PROVED, three of them with other constants | idea of the proof |
| Corollary: for every infinite compact K log Lambda_n <= C(ell) L log n (log L)^7 | found and proved by the hostile auditor (its Section 6) | not in the statements; read by the integrator | first part, second inequality |
| Continua: C' depends only on tau | hostile report on B9, Section 4a | - ; read by the integrator (diam K = 1: g <= C dist^{1/2}, so delta_n >= c(tau) n^{-2}) | last sentence of the theorem |
| Remarks 1 to 4 in Section 7 | 1 is a comment, 2 not checked | - | not used |

**Level 2, said openly.** The blind reader tried the theorems from the statements alone and was stuck; he says so in his report. After that he received the statements of six key steps without proofs. He proved all of them and the theorems. So the idea of the second chain and of the level sets is not found independently; the proofs of all steps are.

**Constants of the blind reader.** K2 with 1/22 in place of 1/4; K3 with 1/2 in place of 2 and without exceptional indices; K6 in the form Cost <= C(a^3 V + a L) in place of C a^3 V + 2L; K1 with (2 ell+1)V. **No effect on the theorems.** The end of his proof gives a little more: log(‖w_N‖/|w_N'(x_j)|) <= C(ell)[(log N)^2 (log L)^7 + L log N (log L)^4].

**What B8 uses.** The exact chain of B7 (audited, third part) and the definition (2.1) of B6 (audited, second part). The blind reader used version 0.9 of `paper/leja-all-compact-sets` in place of B7.

## 19. Files and remarks (B8)

| File | md5 | Content |
|---|---|---|
| `constructor_B8.md` | 69ab895909f3fa0117c5c852aa845b11 | audited text, unchanged |
| `constructor_B8_v2.md` | aacb754d225cd1f2b238d3854707171b | version 2: the five remarks, the corollary for Lambda_n, a table of the blind reader's constants |
| `blind_statements_B8.md`, `blind_level2_B8.md` | e79ebf47b4612a89b0e4f5a08c790c6e, d481460e8541d1b629a69397d05a2574 | what the blind reader received, level 1 and level 2 |
| `audit_hostile_B8.md` | c135718437964768e20a9ec0a15f8a1a | hostile audit |
| `blind_reconstruction_B8.md` | ea7a6982b38e3372a1ce348abf555c0e | blind reconstruction |
| `code_audit_B8/`, `code_blind_B8/` | - | programs and output of the two readers (evidence only) |

| Remark of the hostile audit (all cosmetic) | Carried out in version 2 |
|---|---|
| 1 (the sets A(k,m) must not contain rare nodes) | Section 4.1 |
| 2 (what exactly stays in D_k before the landing) | Section 3.4 |
| 3 (mean values of log over the circles) | Lemma 12(c) |
| 4 (C(ell) is at most a power of 1+ell) | Section 6 |
| 5 (which numbers belong to the last node t) | Section 6, last step |

**Comparison with the bound of the paper.** For uniformly perfect sets one factor log n is saved. If delta_n is extremely small, that is, if (log L)^7 is larger than log n loglog n, the bound (diam K/delta_n)^{C log^2 n loglog n} of the paper is the better one. Only the older bound is used for the remark on sets of capacity zero on the sheet: Lambda_n^{1/n} -> 1 if log(diam K/delta_n) = o(n/(log^2 n loglog n)). The hostile auditor made this remark with the bound of B8, which needs a stronger hypothesis in the relevant range, log(1/delta_n) log n (loglog(1/delta_n))^7 = o(n); the form with the bound of the paper is a one-line consequence, written down by the integrator. It partly answers the sentence "We do not know if the same is true for sets of zero capacity" in the introduction of Totik's paper (read on the publisher's page).

---

# Fifth part (30 December 2026, PT): the text B9 of constructor B, connected sets

## 20. Which statement has which check (B9)

| Statement (`constructor_B9.md`), tau_0 = e^{-6} | Hostile audit (12:31 to 13:04 PT) | Blind reconstruction (12:30 to 13:35 PT) | Sheet |
|---|---|---|---|
| Theorem 1: for every A >= 1 a closed Jordan domain K with analytic boundary, n >= A and a finite tau_0-Leja sequence x_0,...,x_n on the boundary of K with min_{k<n} \|w_n'(x_k)\| <= n^{-A}‖w_n‖_K | VALID, no fatal gap | PROVED, **level 1**, by another construction | "Connected sets", part (2) |
| Theorem 2: one continuum K with connected complement and one infinite tau_0-Leja sequence with this property for every A and infinitely many n; Lambda_n >= tau_0 n^A/diam K | VALID | PROVED, level 1, with Lambda_n >= n^A/diam K | the same, part (1), in the form of the blind reader |
| Remark 1 in Section 8 (where tau is used) | made precise: log(1/tau) > 3+log 3 is enough | the reader's proof works for tau_0 = e^{-5.7} | not used |
| Remarks 2 and 3 in Section 8 | not checked | - | "corridors of a relative width of about 1/A": read off the construction |
| Remark 4 in Section 8 (rate) | its premise is false for this proof | - | corrected in version 2: the proof gives no rate |

The blind reader disclosed that he knew the paper on the Main Theorem (`paper/leja-superpolynomial-uniformly-perfect`). So the outward wave, the corridor and the gain lemma are not found independently; the passage to a connected set is.

**Two different proofs.** Constructor: an explicit analytic landscape H, a polynomial w = Q-J with w = e^{-H}(q-1), a sum of Green functions of all zeros (Lemma 9), a contact lemma and a weak Harnack inequality across the thin set (Lemma 11). Blind reader: a Fekete polynomial and interpolation for w, point charges near the sites, and a rule that compares the largest value of |w_t| at the unvisited zeros with the largest value near the free sites. Both use the same skeleton: a segment that joins the arcs of the layers.

## 21. Files of the fifth part

| File | md5 | Content |
|---|---|---|
| `constructor_B9.md` | efbc189f53142d62140bd25c588657c1 | audited text, unchanged |
| `constructor_B9_v2.md` | 492e03e4a8c59c5d370a767d3f58ba67 | version 2 with the five remarks (since then a dated correction was added, see Section 26; new md5 in Section 25) |
| `blind_statements_B9.md` | e9d5f9d75dbd9209c3a20bda520f6b41 | what the blind reader received |
| `audit_hostile_B9.md` | 4df646d364e0cc8f0b8002164ad670bf | hostile audit |
| `blind_reconstruction_B9.md` | 1283498da98e34f1782f121f25bb4640 | blind reconstruction, a second complete proof |
| `code_B/rule_circle.py` | 0c1fdb368222db4b94787cf97a65aae6 | program of the constructor (evidence only; read by the auditor, not run) |
| `code_audit_B9/` | - | programs and output of the hostile auditor (evidence only) |

**Numerical tests** (hostile auditor, evidence only). The rule was carried out with tau = e^{-5} on skeletons with p = 8 and M = 2 (63682 zeros, three variants) and M = 3 (330705 zeros). In all four runs the sites came layer after layer. At some early second visits a few zeros nearby were still unvisited; Proposition 12 excludes this only for large M.

## 22. Remarks of the hostile audit and where they are carried out

| Remark (none of them changes a statement) | Carried out in version 2 |
|---|---|
| 1 (Harnack's inequality only in {\|z\| < r_lambda X^{5/8}} and {\|z\| < X^{-1/8} r''}, because h may be negative in the small discs about unvisited zeros) | Section 5, Steps 4 and 5 |
| 2 (four rays with right angles at the crossings) | Lemma 7(a), Step 2 |
| 3 (the removed arc contains no node) | Lemma 14 |
| 4 (eta_1 := 1) | proof of Theorem 2 |
| 5 (the remark on a rate) | Section 8, Remark 4 |

## 23. What the fourth and the fifth part say

**Connected sets, exactly.**
- *False:* polynomial growth for all tau-quasi Leja sequences of all continua, if tau <= e^{-6}. For these tau there is also no bound Lambda_n <= C n^C with C = C(tau) for all closed Jordan domains with analytic boundary. The source proves the polynomial bound on the line for every tau in (0,1]; so this part of its Theorem 2 does not extend to connected plane sets, if tau <= e^{-6}.
- *True for every tau:* polynomial growth with constants that depend on K, if the outer boundary lies in a finite union of segments or of disjoint C^{1,alpha} curves and arcs (points on the outer boundary), and for the other classes on the sheet; this contains each single domain in Theorem 1 of B9. For all continua Lambda_n <= exp(C(tau) log^2 n (1+loglog n)^7).
- *Open (as far as the checked results go; note of 30 December 2026: tau = 1 and e^{-6} < tau < 1 are settled now, the answer is no for a suitable first point, see Section 27):* tau = 1, and e^{-6} < tau < 1, for all continua; polynomial growth for every quasicircle, closed quasidisc, Lipschitz graph, and curve with cusps, for every tau; a rate.
- The theorem gives one sequence. Other tau_0-quasi Leja sequences of the same set may have polynomial growth.

**All uniformly perfect sets.** Lambda_n <= exp(C log^2 n (1+loglog n)^7); for some of them Lambda_n exceeds every power of n for infinitely many n. By the upper bound no version of the construction in B9 can give a loss larger than (log n)^{2+o(1)} in the exponent. The largest possible growth is not known; this is a question of our own.

**No contradiction** between the parts: the hostile report on B9, Section 4a, compares B9 with B8 and with the positive theorems. For the sets of B9 the loss is of the order M and log n of the order M/sqrt(p); B8 needs M >= p^{1-o(1)}, and this holds in the proof, because there log M >= c p^2/P_0 with an absolute number P_0.

**Integrator (third reader):** read both texts and the four reports completely; no error found beyond the points above. The proofs were not derived again line by line. Neither text is in a paper yet.

## Recorded (fourth and fifth part)

30 December 2026, 14:47 PT. Published in commit aae5ea0f5 (14:38 PT). Entered: `problems.yaml` (N162; its target stays `leja-general-2`, and its date stays the time of the solution), `catalog/openness/E2_approx_fourier.md` (P129-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, dated notes in `../leja-general-2/AUDIT_U.md`, `../leja-general-2/AUDIT.md` and in `STATUS.md` of four papers. N162 stays **solved**, the answer is no; no count changed.

---

# Sixth part (30 December 2026, PT): the text B10 of constructor B, connected sets and the Leja sequences themselves (tau = 1)

Prepared by the integrator, who took no part in the checks.

## 24. Which statement has which check (B10)

| Statement (`constructor_B10.md`) | Hostile audit (14:06 to 14:25 PT) | Blind reconstruction (14:06 to 14:55 PT) | Sheet |
|---|---|---|---|
| Theorem 1: for every A >= 1 a continuum K (a closed Jordan domain with analytic boundary and finitely many analytic arcs attached to it), a point x_0 in K and n >= A such that every Leja sequence of K which starts at x_0 satisfies min_{k<n} \|w_n'(x_k)\| <= n^{-A}‖w_n‖_K | VALID | PROVED, **level 1**, with another set ("fat comb") | "Connected sets", part (2) |
| Theorem 2: one continuum K with connected complement and one point x_0 such that every Leja sequence which starts at x_0 has this property for every A and infinitely many n; Lambda_n >= n^A/diam K | VALID | PROVED, level 1 | the same, part (1) |
| Lemma 2 (the comb with infinitely many teeth) | VALID | PROVED, level 1, in a stronger form (a^4 in place of a^2; the assumption u >= 0 is not needed) | "Why the domination principle is true" |
| Identities (1.3), (1.4) with positive weights rho and pi_s | VALID | PROVED, level 1, for all s > 0; another proof of the positivity, with a few numerically computed constants (margins of at least 4 per cent, no interval arithmetic) | the same |
| Inequality (F2), s >= 60 | VALID, by hand | not needed in that proof | "One step is computer-assisted" |
| Inequality (F2), 2 <= s <= 60 | **certified** by the auditor: own program, ball arithmetic with 80 bits, 4724 boxes (`code_audit_B10/f2_certified.py`, `out_f2_certified.txt`) | not needed in that proof | the same |
| Lemmas 1, 3, 4, 5, 8, Propositions 6, 7 | VALID, six cosmetic remarks | own versions | idea of the proof |
| Remark 2 in Section 6 (other first points are not treated) | confirmed | "not examined" | text after the theorem, open question 1 |

**What the blind reader knew.** His own report on B9 (allowed), and through it the published paper on the Main Theorem. The statements on the comb and on the weights were among the claims; he calls them a strong hint, because they show that the ends of teeth and a discrete balayage are to be used. So the idea of the teeth is not found independently; all proofs are.

**What depends on the computer.** Theorems 1 and 2 through the positivity of the weights pi_s, s >= 2. The hostile auditor writes that his check of (F2) "is a proof, not only evidence". The integrator read the logic of the program and ran it again on another machine (python-flint 0.9.0): the same 4724 boxes and the same bounds. The two older programs of the constructor (`code_B/f2_boxes.py` in double precision, `code_B/f2_certified.py`) give the same result with 2.27 million boxes. B9 (tau <= e^{-6}) does not use any computation.

## 25. Files of the sixth part

| File | md5 | Content |
|---|---|---|
| `constructor_B10.md` | dcf0e7e88a0c5dbb360adf520991e61c | audited text, unchanged |
| `constructor_B10_v2.md` | 30b09274e5e7d50413a785a1c978a62f | version 2 with the six remarks and item E3 of the constructor's errata |
| `blind_statements_B10.md` | 8102a0f05b71880c0fb7dd9fc8e6b859 | what the blind reader received (Claims 1 to 4) |
| `audit_hostile_B10.md` | 1ff190660d7bd4cb65a5b54ad22c77ff | hostile audit |
| `blind_reconstruction_B10.md` | f90ec4f7720806a75edf58dbd92d1b6c | blind reconstruction, a second complete proof; it uses `blind_reconstruction_B9.md` |
| `code_audit_B10/` | - | programs and output of the hostile auditor. `f2_certified.py` is part of the proof; everything else is evidence only |
| `code_B/` (f2_boxes, f2_certified, f2_pointwise, star_test, lattice_identity, comb_leja) | - | programs of the constructor (evidence only) |
| `constructor_B9_v2.md` | d0ab957dc4ef14613b1eb605a4a38f27 | B9, version 2, now with the dated correction on the range of Lemma 11 (before: 492e03e4a8c59c5d370a767d3f58ba67) |

**Numerical tests** (evidence only). The true Leja process on thin sets with teeth and a height with three wells (3000 and 6000 teeth, three runs): the first 2900, 2905 and 5957 points are unvisited tips, and whenever the maximum is not at an unvisited tip, the nearest one is at least 23 spacings away. Domination principle for all sets of visited tips, n <= 11 teeth, a >= 1: no violation. For short teeth (a = 0.1 and 0.5; blind reader: 0.3, 0.5 and 0.7) it is false.

## 26. Remarks and where they are carried out; dated correction of B9

| Remark | Carried out in version 2 |
|---|---|
| 1 ((F2) is certified) | Section 1.1, header |
| 2 (which arc is removed in Lemma 8) | Lemma 8 |
| 3 (smaller discs for Harnack's inequality, as in the audit of B9) | Proposition 6, Steps 4 and 5 |
| 4 (four arcs meet at -r_lambda) | Section 2 |
| 5 (nonincreasing cut-off function) | Lemma 1 |
| 6 (a Leja sequence is a tau-Leja sequence; every tip can be the first point) | Section 0 |
| E3 of the constructor's errata (the same point as remark 3, in Case D of Lemma 4) | Lemma 4, Case D |

**Dated correction of `constructor_B9_v2.md`.** Lemma 11 of B9 (weak Harnack inequality) is proved only for relative scales e >= 1/M, for a tube of relative width M^{-8} and for functions h <= e^{M^2}. A later text of the constructor used it at a much smaller scale; the hostile auditor of that text found this. In B9 the lemma is used only with e = c(p) (Steps 3 and 4 of Section 5), and in B10 in a variant with other numbers, which was checked in the audit of B10. So no theorem and no other proof of B9 and B10 changes. The correction states the range after the lemma.

## 27. What the sixth part says

**Connected sets, exactly** (this replaces the first and the third point of the list in Section 23).
- *False, for every tau in (0,1]:* polynomial growth for all tau-quasi Leja sequences of all continua. For tau = 1: one continuum and one first point; every Leja sequence with this first point is bad. For tau <= e^{-6} also closed Jordan domains with analytic boundary, without teeth, and a finite sequence (B9, Theorem 1; not contained in B10).
- *Not proved:* anything for other first points of the same set. For the totally disconnected set of the Main Theorem every first point is bad. (Note of 30 December 2026: there is such a set for all first points of largest modulus and for most first points on the boundary, ninth part.)
- *True for every tau:* as in Section 23. The outer boundary of each single set in Theorem 1 of B10 is a finite plane graph with analytic edges and without cusps; so for this set the growth is polynomial (`constructor_B2_curved.md`; paper `leja-graphs-cantor`, Theorem 1), with constants that depend on the set.
- *Open:* a continuum for which every first point is bad; every quasicircle, closed quasidisc, Lipschitz graph, curve with cusps, for every tau; a rate from below.

**No contradiction** to the upper bound of B8 and to the positive theorems: hostile report on B10, Section 4a.

**Integrator (third reader):** read the text and both reports completely; no error found beyond the points above. The proofs were not derived again line by line. Not in a paper yet.

---

# Seventh part (30 December 2026, PT): the text B12 of constructor B, a lower bound with a rate; Lemmas 1 to 3 of B11

## 28. Which statement has which check (B12, B11)

| Statement | Hostile audit (14:44 to 15:11 PT) | Blind check | Sheet |
|---|---|---|---|
| B12, Theorem: an absolute c > 0, one continuum K with connected complement, one point x_0: every Leja sequence (tau = 1) of K which starts at x_0 has min_{k<n} \|w_n'(x_k)\| <= exp(-c (log n)^{5/4} (loglog n)^{-1/2})‖w_n‖_K for infinitely many n | **VALID WITH FIXES** (statement unchanged; two fixes) | PROVED, **level 1**, by another construction (15:04 to 16:07 PT) | "Connected sets", "A rate" |
| B12, upper bounds in (1.1), (1.2), (2.3) for 1 < \|z\| <= R_out | false as written; true after fix 1 (a definition), all uses checked | - | - |
| B12, Lemma A, Propositions 5' and 6' | VALID after the fixes | own versions | idea of the proof |
| B11, Lemma 1 (logarithmic sinks) | VALID | **not proved again**: it was among the statements for the reader (Claim 2 of `blind_statements_B11.md`), who quotes it | "lemma on logarithmic poles" |
| B11, Lemma 2 (V^+ >= 0) | VALID | - | - |
| B11, Lemma 3 (number of the unvisited tips) | VALID WITH FIXES (fix 2: a lemma of B9 was used outside of its range; new text of the auditor) | - | - |

The text B11 had a first version of the theorem with a very small exponent. Its Sections 3 and 4 were replaced by B12 before they were audited; they are not in this folder. The proof of the constructor is relative to B9 and B10, including the certified inequality (F2).

**The second proof** (`blind_reconstruction_B12.md`). It uses neither B9 nor B10 nor (F2). The set is a smooth thin domain (tubes along the layers, a spine, small cones at the sites) with N short hairs, whose ends are equally spaced for the measure N omega + nu. In place of the comb with two positive kernels there is an elementary lemma (Lemma F): if V is a non-empty proper subset of the N-th roots of unity and w = prod_{y in V}(z-y), then on the N rays of the disc |w| is largest at a root that is not in V. It is transferred to the hairs with errors that are powers of N. The reader used an own earlier report on the totally disconnected set (`../leja-general-2/blind_reconstruction_U_1.md`), which is of level 2.
So there are two proofs of the theorem, and one of them has no computer-assisted step. **Both use Lemma 1 of B11.** This lemma has two readers besides the constructor: the hostile auditor, and the integrator, who derived it again step by step. The blind reader names as the weak points of the own text: Lemma 4 there (sharp constants near one spacing), the estimate (12.0) in the corridor, and some elementary facts on the explicit domain which are only sketched. Nobody has audited this second proof; the integrator read it completely and derived Lemma F again.

## 29. Files and remarks (B12, B11)

| File | md5 | Content |
|---|---|---|
| `constructor_B12.md` | a650c05df0740f812066bb98bdbaaf6e | audited text, unchanged |
| `constructor_B12_v2.md` | 5a7d2e56682976ca9cdd4675f177cb95 | version 2 with both fixes and the cosmetic remarks 1, 2, 5 |
| `constructor_B11_lemmas.md` | 719e884dac9602de6faac8e9757cf8d0 | Lemmas 1 to 3 of B11 with fix 2 (made from the text with md5 ca866c13d15b92062a5e49ef462d64c6) |
| `blind_statements_B12.md`, `blind_statements_B11.md` | 18b76d6967f1613b4f727c9267b49e85, 2bdfe09ae5fdb8139177ff00cbd1dbd4 | what the blind reader received |
| `audit_hostile_B12.md` | fcd09ea867e0ad0a2b325e3881d6af6a | hostile audit of B11 (Lemmas 1 to 3), B12, B13 and of the errata |
| `blind_reconstruction_B12.md` | 14f75f676140f83bff10cb6f7be4dea9 | blind reconstruction of B12 and B13; programs in `code_blind_B12/` (evidence only) |
| `errata_B9_B10_B11.md` | 84b7c028ce61fb28afde34e16d647add | the constructor's own errata E1 to E5; E3 is carried out in B9 and B10, E5 in the lemma file; E1, E2, E4 concern the parts of B11 that are left out |
| `code_audit_B12/`, `code_B/` (sink_lp, scaling_B12) | - | programs and output (evidence only) |

| Fix or remark | Carried out |
|---|---|
| fix 1 (the index k(z) without truncation) | `constructor_B12_v2.md`, Section 0, exact text of the auditor |
| fix 2 (number of the unvisited tips) | `constructor_B11_lemmas.md`, Lemma 3, exact text; `constructor_B12_v2.md`, Lemma A: the new hypotheses are checked; dated correction in `constructor_B9_v2.md`, see Section 26 |
| cosmetic 1 (size of K_1), 2 (meaning of a derivative), 5 (what the test in the header covers) | `constructor_B12_v2.md`, Section 3, Step 1, and header |

**Numerical tests of the auditor** (evidence only): the inequality (1.1) after fix 1; the price of a layer tends to pi/4 in the units P_0/sqrt(p); the lemma on sinks by linear programming; ring configurations show that the bound for the number of poles is necessary. The theorem itself is far out of reach of any test.

## 30. What the seventh part says

For uniformly perfect sets, and for continua, the largest possible growth of Lambda_n along infinitely many n lies between exp(c (log n)^{5/4} (loglog n)^{-1/2}) and exp(C log^2 n (1+loglog n)^7). The exponent 5/4 seems natural for this construction (heuristic, the auditor agrees); the true exponent between 5/4 and 2 is not known. Restrictions: one suitable first point, infinitely many n, c not computed. The theorem contains Theorem 2 of B10; so that theorem has now also a proof without a computer-assisted step.

**Integrator (third reader):** read B12, the lemmas of B11 and the report completely; no error found beyond the points above. The proofs were not derived again line by line.

---

# Eighth part (30 December 2026, PT): the text B13 of constructor B, continua of bounded turning

## 31. Which statement has which check (B13)

| Statement (`constructor_B13.md`) | Hostile audit (14:44 to 15:11 PT) | Blind check | Sheet |
|---|---|---|---|
| Theorem: an absolute c > 0 such that for every A >= 1 there are a continuum K with connected complement and bounded turning with a constant C_b <= A^2/c, and a point x_0, such that every Leja sequence (tau = 1) of K which starts at x_0 has min_{k<n} \|w_n'(x_k)\| <= n^{-A}‖w_n‖_K for infinitely many n | **VALID** | PROVED, **level 1**, by another construction (same report as for B12; it quotes Lemma 1 of B11; the part on bounded turning is short) | "Connected sets", "Bounded turning" |
| Lemmas 1, 2, 4, 5, Proposition 3 | VALID, cosmetic remarks | - | idea of the proof |
| Remarks in Section 5 | remark on the size of the turning constant confirmed and made precise | - | - |

| File | md5 | Content |
|---|---|---|
| `constructor_B13.md` | a39d03cfef77bfe5970ff304d3e6de2e | audited text, unchanged |
| `constructor_B13_v2.md` | 7de77d1f7e2ddbeacc88b80165fed371 | version 2 with the cosmetic remarks 2, 3, 4 |
| `blind_statements_B13.md` | b90511709e37e75edf80f2f6cb57a635 | what the blind reader received |
| `audit_hostile_B12.md`, `blind_reconstruction_B12.md` | see Section 29 | both reports treat B12 and B13 together |

The reference for John domains was cited from memory in the audited text. It is now: M. Ghamsari, R. Näkki, J. Väisälä, Monatsh. Math. 117 (1994), 63-94, Theorem 5.9 (a continuum is of bounded turning if and only if the components of its complement are John disks, quantitatively); checked by the auditor and by the integrator in J. Väisälä, Math. Scand. 80 (1997), 249-288, Remark 3.12. It is not used in the proof.

## 32. What the eighth part says

If the Leja sequences of every continuum with a John complement have polynomial growth, which is open, then the exponent depends on the John constant and is in the worst case at least of the order C_b^{1/2}. For each set of the example the ratio of the loss and log n is bounded, so the example is consistent with polynomial growth for each single set. Nothing is said about quasicircles and quasidiscs.

**Integrator (third reader):** read the text and the report completely; no error found. The proofs were not derived again line by line.

## Recorded (sixth to eighth part)

30 December 2026, 16:29 PT. Published at 16:25 PT in commit ec2a4efa1. Entered: `problems.yaml` (N162; its target stays `leja-general-2`, and its date stays the time of the solution), `catalog/openness/E2_approx_fourier.md` (P129-Q1, three lines), `catalog/recheck/LOG.md` and `PROGRESS.md` (three entries each), `STATE.md`, dated notes in `../leja-general-2/AUDIT_U.md`, `../leja-general-2/AUDIT.md`, in `STATUS.md` of four papers and in `REVISIONS.md` of two of them. N162 stays **solved**, the answer is no; no count changed.

---

# Ninth part (30 December 2026, PT): the texts B14 (first points) and B15 (closed quasidiscs) of constructor B

Prepared by the integrator, who took no part in the checks. For a compact set K let F(K) be the set of all x in K for which there is a complex number R with |x-R| = max_{z in K} |z-R| (farthest points, for every position of the origin).

## 33. Which statement has which check (B14, B15)

| Statement | Hostile audit (15:54 to 16:38 PT) | Blind reconstruction (15:54 to 16:39 PT) | Sheet |
|---|---|---|---|
| B14, Theorem: a continuum K with connected complement and a set S in the boundary of K that contains F(K) and a dense G_delta subset of the boundary, such that every Leja sequence (tau = 1) of K with a first point in S has min_{k<n} \|w_n'(x_k)\| <= exp(-c (log n)^{5/4} (loglog n)^{-1/2})‖w_n‖_K for infinitely many n | **VALID** | PROVED, **level 1**, by another construction | "Connected sets", "First points" |
| B14, Supplement: the same with n^{-A} for a continuum of bounded turning with a constant <= A^2/c | **VALID** | PROVED, level 1, with the set of B15 | contained in "Closed quasidiscs" with the second bound for C(A) |
| B15, Theorem: for every A >= 1 a closed quasidisc K, whose boundary curve has a constant C(A) depending only on A, and a set S as above, such that every Leja sequence of K with a first point in S has min_{k<n} \|w_n'(x_k)\| <= n^{-A}‖w_n‖_K for infinitely many n | **VALID** | PROVED, **level 1**, by another construction, with C(A) = C A^2, C absolute | "Closed quasidiscs" |
| C(A) <= exp(C A^4) in the proof of B15 | own derivation of the auditor (completion 7) | - | "Closed quasidiscs" |
| Lemma 1 of B14 (farthest points are tips); Sections 1 to 3 of B15 | VALID, seven completions | own versions (Lemmas 8.1, 9.1, Proposition 4.1 there) | idea of the proof |
| Supplement to B15: the condition "no crowds" of B6 fails for some quasidiscs | **not part of the task**; the auditor read it once and found no error, "which is not an audit" | - | **not used**, not in this folder |

**What the blind reader knew.** His own reports on B9 and B10 (`blind_reconstruction_B9.md`, `blind_reconstruction_B10.md`), and his report on B7. The proof is a continuation of these two reports and is only as good as they are. New in it: a lemma on unvisited tips in a large annulus ("visibility"), which takes the place of the lemma on logarithmic sinks of B11 and gives the exponent 5/4 again; so for the rate there are now three proofs.

**One statement in his report is false as written, without harm** (added on 31 December 2026, 17:31 PT; the report itself is unchanged). It is (1.1) in Section 1 of `blind_reconstruction_B14_B15.md`: in a disc of radius c_E r(e)/p about a boundary point e of the comb E, with an absolute constant c_E, the boundary is a graph with a small slope. Near the core the report takes r = r_0. But at the distance |z| from 0 the spine is only about 2ϖ|z| wide, ϖ = 1/(100p); next to the core, where |z| is about ϖr_0, this is of the order r_0/p^2. So for large p a disc of radius c_E r_0/p contains parts of both sides of the spine.
*Correction:* r(z) = max(ϖr_0, min(|z|, 1)) in place of max(r_0, min(|z|, 1)), in the whole report. Then (1.1) is true, and the proofs stay as they are. Only Lemma 2.1 needs O(log p) more Harnack steps, from |z| = r_0/4 to the core; its factor e^(-Cp) contains them. In Section 9 the inequality |b_1| <= 4r(b_1) still holds, so C(A) = C A^2 does not change. (An absolute c_E also needs an outer part that is almost straight at the scale 1/p. The report has this where it uses it: p >= p_1 in regime I, small rho_0 in Section 9.) The reports on B9 and B10 are not affected: p is fixed there, and the constants may depend on it.
*Who found it:* the integrator, on 30 December at 19:27 PT, after this part had been written, while he worked out this proof for a draft of a paper (not in the repository, no audit). For this note all places of the report that use r(z) were read again. The verdicts stay: PROVED, level 1.

**What depends on the computer.** The proof of the constructor uses the inequality (F2) of B10, certified with ball arithmetic (Section 24). The proof of the blind reader uses Claim 4 of his report on B10, whose positivity rests on some constants computed in floating point arithmetic, with margins of at least 4 per cent. The proof without a computer in `blind_reconstruction_B12.md` covers the rate and bounded turning for every tip as first point; it does not treat farthest points and quasidiscs.

**No contradiction.** For fixed A the number p is the same at all stages, and the loss divided by log n is bounded for each set. So the example is consistent with polynomial growth for each single quasidisc.

## 34. Files of the ninth part

| File | md5 | Content |
|---|---|---|
| `constructor_B14.md`, `constructor_B15.md` | 931eadec0d35ca42e85baa380c953e0d, 27b75b61ca0262a171aed22cadcf3b2b | audited texts, unchanged |
| `constructor_B14_v2.md`, `constructor_B15_v2.md` | c9fb3ccd360edfd26a52386619b06f64, 790c1b00c85c8f8c107cf54d75e4a60a | versions 2 with the completions |
| `blind_statements_B14.md`, `blind_statements_B15.md` | d24e0076f801668acfec0e16cf360f8d, e8eaf5345c24c5c4d1cd3adccd2c0b82 | what the blind reader received |
| `audit_hostile_B14_B15.md` | 77fa9bbf9b6e6057a19a550cc3d48485 | hostile audit |
| `blind_reconstruction_B14_B15.md` | 38d6283d038bea114fd3978ad5f58ac1 | blind reconstruction |
| `CHANGES.md` | - | the seven completions and where they are carried out |
| `code_audit_B14_B15/` | - | programs and output of the hostile auditor (evidence only) |
| `code_B/` (farthest_tip, comb_wedge, comb_defect) | - | programs of the constructor (evidence only) |

**Numerical tests of the auditor** (evidence only): 18 000 random centres and directions, the farthest point is a tip in every trial; the constant of the whole boundary curve does not grow after the first two steps; the domination principle for wedges, all visited sets with n <= 11; Leja sequences on a thick body with wedges, up to 12 000 teeth; a small labyrinth with thick arcs, 80 000 zeros, four runs with the predicted order.

## 35. What the ninth part says

- The examples on connected sets do not depend on an artificial first point: every Leja sequence with |x_0| = max_K |z| is covered, for every position of the origin, and a residual set of first points in the boundary. *Open:* whether S can be all of K.
- For closed quasidiscs, and for quasicircles, a polynomial bound cannot have a uniform exponent; with the bound of the second proof the exponent is in the worst case at least of the order C_b^{1/2}. *Open:* whether the growth is polynomial for each single quasidisc.

**Integrator (third reader):** read both texts and both reports completely; no error found beyond the completions. The proofs were not derived again line by line. Not in a paper yet.

## Recorded (ninth part)

30 December 2026, 19:47 PT. Published at 19:40 PT in commit 57845138a. Entered: `problems.yaml` (N162; its target stays `leja-general-2`, and its date stays the time of the solution), `catalog/openness/E2_approx_fourier.md` (P129-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, a dated note in `../leja-general-2/AUDIT_U.md`. N162 stays **solved**, the answer is no; no count changed.
