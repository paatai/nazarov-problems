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
| Section 7 of `constructor_B5_v2.md`: Theorems 2 and 3 of B5 in terms of I_tau; for separated points of the plane log I_tau <= C(1+ell)(D/Delta) log(eD/Delta), and log I_1 >= c D/Delta occurs | integrator | none. The statements for weights and chains are checked, the translation is not. Test: `code_integrator/i_tau_size.py` (log I_1 about D/Delta for up to 2392 points) |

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

New in the paper, one reader so far: a lower bound for |w_n(z)| at all points z of the plane; the bound for Lambda_n without any regularity of K; the distribution of the points in windows of indices with the new error (it replaces C l^4 in result (c) of the sheet); the exact formula for the sum of p_t^2 lambda_t, which gives a short proof of Theorem 3 of B5; one fixed continuous weight: exp(C sqrt(n) log n).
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
