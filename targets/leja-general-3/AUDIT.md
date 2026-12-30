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
