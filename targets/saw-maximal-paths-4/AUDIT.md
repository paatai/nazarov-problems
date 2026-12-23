Curated by Paata Ivanisvili

# AUDIT — target `saw-maximal-paths-4` (N210, catalogue P121-Q1; 22 December 2026, PT)

**Three parts.** *Part A3* (every dimension d >= 2, every finite law with p_c^site(Z^d) < P(max) < 1: **the full conjecture**) is recorded in the last section; it contains the other two parts except for the uniformity in Theorem R. *Part A2* (every dimension, P(max) >= 1-q_0(d): the full conjecture) is recorded in the section before it. The first sections concern *Version B* (d >= 3, P(max) > p_c^site(Z^d): the weaker probability bound). With `targets/saw-maximal-paths-3` (P(max) < p_c) and `targets/saw-maximal-paths-5` (P(max) = p_c) the conjecture of N210 is proved for every d >= 2 and every finite law.

Dimension d >= 3, laws whose largest value percolates: exponentially many maximal self-avoiding paths with n sites from 0, except with probability exp(-delta n^{(d-1)/d}). The other parts: `targets/saw-maximal-paths-2/AUDIT.md` (plane), `targets/saw-maximal-paths-3/AUDIT.md` (every dimension, largest value below the critical probability), `targets/saw-maximal-paths/AUDIT.md` (earlier results; the equivalence with (Sat)).

## Files

| File | md5 |
|---|---|
| `constructor_A.md` (12:10 PT) | 13310f77456a0cc307097e8f251b0d02 |
| `blind_statements_A.md` | bdff4b1bf5323e1b6ae6ed2d1a19a1f1 |
| `audit_hostile_A.md` (verdicts 12:37 PT, final version 12:40 PT) | f8ef5d4218ebbba65f8b9d917ebfbdb6 |
| `code_audit_A/extension_all_p.md` (12:36 PT): **the proof that is recorded** (Theorem X, Corollary Y) | 1cc7a058fc16299ffef62d905c466ddd |
| `blind_reconstruction_A.md` (12:34 PT) | 65e7e01adcc1a9c6069391259ea37f78 |
| `check_section6.md` (own proof 12:44 PT; final version 12:58 PT) | 0a2fc3a63e7eb30fdfc8db73481d8a1d |

Programs: `code_A/` (constructor), `code_audit_A/` (hostile audit), `code_blind_A/` (blind reader). No proof uses a computer.

## How the result was found

The constructor proved a weaker statement for P(max) >= 1-q_0(d): at least 2^{c n^{(d-1)/d}/ln n} maximal paths. The hostile auditor found all its proofs correct, and he gave a proof of the stronger statement for every law with P(max) > p_c^site(Z^d) (`audit_hostile_A.md`, Section 6; proof in `code_audit_A/extension_all_p.md`). The blind reader proved the constructor's statements independently and found the exponential number of paths for P(max) >= 1-q_0(d) at the same time (Theorem R in `blind_reconstruction_A.md`). After that he was given the stronger statement only. He found an own proof (12:44 PT), and then he read the auditor's proof line by line: `check_section6.md`. The auditor read the second reader's proofs (Theorem R, the own proof, Lemma L).

**Conflict of roles.** The recorder of this part is the hostile auditor, that is, the author of one of the two proofs. The verdict on this proof is the one of the second reader. The second reader knew the statement and his own Theorem R, but not the auditor's proof, when he wrote his own one.

**The two proofs are different.** Both use that local uniqueness of large open clusters survives if one site is closed. The auditor leads a shortest path through a cube of open sites (Menger's theorem) and inserts a detour of two sites there; he passes to general laws by raising the weights on one maximal path. The second reader connects the two parts of the shortest path before and after a site by an open path that avoids this site (an "ear"), and he passes to general laws with this observation: every path with n sites that uses only sites of the largest value and sites of one given maximal path is maximal.

## Errata (found by the second reader; the files are frozen and were not changed)

- **F1.** `audit_hostile_A.md`, Section 6: the statement has to say that w_0 takes finitely many values, as Corollary Y in the note does.
- **F2.** The constants in X and Y depend on p, and nothing is shown about uniformity for p -> 1. So Theorem 1(b) of the constructor, whose constants depend only on d, is replaced on the sheet by Y together with Theorem R.
- **F3.** The note quotes (I2) for all pairs of sites, as its source does ([GM, (5.1)]). With a constant that does not depend on the distance of the two sites this is false: in a long thin box a closed cross-section is likely. Both proofs use the estimate only for two sites of one block (distance at most 3K) with a margin K. In this form it is true. The second reader gave a complete proof for site percolation from Theorem A of Grimmett and Marstrand: Lemma L in `check_section6.md`, Part 3. In Section 2 of the note (I2) is to be replaced by Lemma L; no other line changes.

## Verdict (22 December 2026, 12:50 PT): VERIFIED

| Statement | First check | Second check |
|---|---|---|
| X(a): d >= 3, p > p_c^site(Z^d): P( 0 in an infinite open cluster, N_n < 2^{cn} ) <= e^{-cn} | proof by the auditor | read line by line: VALID |
| X(b): P( 1 <= N_n < 2^{cn} ) <= exp(-c n^{(d-1)/d}) | proof by the auditor | read line by line: VALID |
| Y: d >= 3, every finite law with p_c^site(Z^d) < P(max) < 1: P( N^max_n < 2^{cn} ) <= exp(-c n^{(d-1)/d}) | proof by the auditor | own complete proof, written before the auditor's text was opened, also for d = 2 (`check_section6.md`, Part 1); then the auditor's proof read line by line: VALID |
| R: every d >= 2, P(max) >= 1-q_0(d): P( N^max_n < 2^{n/(50d)} ) <= 2 exp(-n^{(d-1)/d}) | proof by the blind reader | read line by line by the auditor, own test `code_audit_A/check_theorem_R.py`: VALID |
| L: local uniqueness in concentric cubes, site percolation, d >= 3, every p > p_c^site(Z^d) (Lemma L) | proof by the second reader | read line by line by the auditor, own test `code_audit_A/check_lemma_L.py`: VALID |
| B: Statement Y by the own proof of the second reader, every d >= 2 | proof by the second reader | read completely by the auditor (Steps 1-5), own test `code_audit_A/check_ears.py`: VALID |
| Constructor: Theorem 1, Corollary 2, Lemma 3, Example 4 | hostile audit: VALID | blind reconstruction (level 1): VALID |

Theorem 1(b) and Corollary 2 of the constructor are contained in X(b), Y and R.

## What is proved (d >= 3)

1. If P(w_0 = max) > p_c^site(Z^d), there are at least 2^{delta n} maximal paths, except with probability exp(-delta n^{(d-1)/d}), for all large n. If P(max) >= 1-q_0(d), then delta and n_0 depend only on d (Theorem R).
2. For the same laws the conjecture is equivalent to: P( 0 in a finite open cluster, 1 <= N_n <= 2^{delta n} ) <= e^{-delta n} for some delta > 0 and all large n. (By the equivalence with (Sat), recorded earlier, and X(a).)

## Imported results

Site percolation on Z^d, d >= 3, every p > p_c: the theorem on thick wedges and slabs (Grimmett and Marstrand 1990, Theorem A; used in Lemma L), finite clusters have an exponentially small radius, distance to the infinite cluster, surface-order bound for large finite clusters (the same paper, Section 5(b), (5.7), 5(c); Kesten and Zhang 1990). Both papers treat site percolation. Also: inequalities of Harris and of van den Berg and Kesten; Menger's theorem.

## Known and new

New as far as we can tell (searches of 22 December 2026 by the auditor and the blind reader; not exhaustive). Known: the directed case (the source of N210); almost sure growth rates of the number of open self-avoiding paths on the infinite cluster (Lacoin 2014); geodesics of first-passage percolation cross every pattern linearly often (Jacquet 2023, 2025; for bonds, and for the chemical distance only for p below the critical probability of oriented percolation). Block arguments and contour counting are standard.

## Open

- (State of 12:50 PT; the first two items are settled now.) d >= 3, p_c^site(Z^d) < P(max) < 1-q_0(d): failure probability e^{-delta n}: *proved in Part A3*. P(max) = p_c^site(Z^d): *proved in `targets/saw-maximal-paths-2` (part 4, d = 2) and `targets/saw-maximal-paths-5` (every d >= 2).*
- The point-to-point version; explicit constants.

## Not recorded on the sheet

Lemma 3 and Example 4 of the constructor: the filling lemma of the older planar proof for P(max) close to 1 fails in Z^3 (path with 14 sites in `audit_hostile_A.md`, W3), and on periodic quotients of Z^3 closed paths without free turns and without places for a detour can miss a ninth of all sites. Both are verified; they explain why that proof has no direct analogue. Section 5.3 of the constructor is a remark on a method.

Recorded on the sheet N210 as Theorem 5 (22 December 2026, 13:43 PT; status: partial, as before), on top of part 4 of `targets/saw-maximal-paths-2` (the plane). The case P(max) < p_c^site(Z^d), d >= 3 (`targets/saw-maximal-paths-3`) was not on the sheet at that time; nothing here depends on it.

# Part A2: every dimension, largest value with probability close to 1

## Files

| File | md5 |
|---|---|
| `constructor_A2.md` (12:57 PT) | 715ce314a25120b5c0987390402833e8 |
| `blind_statements_A2.md` | 031bdd7426ce8759517f45472a1aebee |
| `audit_hostile_A2.md` (13:45 PT) | 0aca11874f815c00cf5f4fc00131fe09 |
| `blind_reconstruction_A2.md` (14:03 PT) | e65c64b69633d08eb412a1dda1bdc632 |
| `NOTE_A3.md` (13:05 PT; not recorded on the sheet) | 370924351a3a7f91ebf889b7f65c681f |

Programs: `code_A/surgery_test.py` (constructor), `code_audit_A2/` (hostile audit). No proof uses a computer.

## Verdict (22 December 2026, 14:23 PT): VERIFIED

| Statement | Hostile audit | Blind reconstruction (level 1, hints not opened) | Recorder (third reading) |
|---|---|---|---|
| Theorem A: for every d >= 2 there is q_0(d) > 0 such that for closed density 0 < q <= q_0(d): P(1 <= N_n <= 2^{delta n}) <= e^{-delta n} for all large n, finite clusters included | VALID | VALID, own complete proof | no gap found |
| Corollary B: the conjecture of N210 for every finite law with P(max) >= 1-q_0(d), every d >= 2 | VALID; also a direct proof without the equivalence with (Sat) | VALID, own proof; also with the equivalence | no gap found |
| Lemma C: exact surgery (4.1), no large empty ball (5.1), a place at a flat face (5.2) | VALID | VALID, own proofs (Statements 3, 4, 5) | no gap found |
| Lemmas 3.1, 4.2, 6.1, 6.2 and Section 7 | VALID | not stated to the reader | no gap found |

**The two proofs are different.** The constructor compares the pieces of an open path in large boxes with the longest systems of open paths with the same ends; the number of possible ends is small because the boxes are large, and the constant of the one-to-many map does not depend on their size. The blind reader changes the configuration along a longest open path from 0 as a whole, without boxes and without data on ends; paths that can be made longer are treated separately. Both use a closed cube in an open region, the compactness lemma, and a room of 18 sites.

**Possible bias of the auditor.** He is the author of the blind reconstruction and of the second proof of Version B above; none of these results is used in Part A2. The recorder is the author of the first proof of Version B.

**Changes of wording asked for by the auditor** (`audit_hostile_A2.md`, Section 5; no change of the mathematics; the text of the sheet has them): (1) "one of at least two longest passages"; (2) the number of possible ends is at most e^{a(K)n} with a(K) -> 0 as the size K of the boxes grows; (3) q_0(d) is not explicit, and delta depends on the law; (4) one half-sentence in Lemma 6.2(b).

## What is proved

For every d >= 2 the conjecture holds for all finite laws with P(max) >= 1-q_0(d). For d = 2 this is contained in part 4 of `targets/saw-maximal-paths-2`. Theorem 1(b) and Corollary 2 of `constructor_A.md` are superseded. In Version B the constants for P(max) >= 1-q_0(d) depend only on d (Theorem R); this uniformity is not contained in Part A2, where delta tends to 0 as P(max) -> 1.

## Known and new

New as far as we can tell (searches of 22 December 2026 by the auditor and the blind reader; short, not exhaustive). One-to-many maps are the method of the source; the exact surgery in this form was found for `targets/saw-maximal-paths-2`, part 4.

## Open

(State of 14:23 PT.) d >= 3 and p_c^site(Z^d) <= P(max) < 1-q_0(d). *Settled now:* Part A3 above p_c^site(Z^d), `targets/saw-maximal-paths-5` at p_c^site(Z^d).

## Not recorded on the sheet

`NOTE_A3.md`, item 1 (for P(max) in [p_c^site(Z^d),1) the conjecture follows from a property (Pl) of typical boxes): the hostile auditor confirmed it (`audit_hostile_A2.md`, Section 6); the blind reader of Part A2 has not seen it. *Now contained in Part A3 (Theorem 2 there and its proof), which has passed all checks.* Items 2-5: item 2 confirmed by the auditor, the others not checked.

Part A2 is recorded on the sheet N210 as Theorem 6 (22 December 2026, 14:23 PT; status: partial, as before), on top of `targets/saw-maximal-paths-3` (Theorem 3: P(max) < p_c^site(Z^d), every d). State after this record: the conjecture is proved for every finite law in the plane, and for d >= 3 if P(max) < p_c^site(Z^d) or P(max) >= 1-q_0(d).

# Part A3: every dimension, every finite law with p_c^site(Z^d) < P(max) < 1

## Files

| File | md5 |
|---|---|
| `constructor_A3.md` (frozen 15:14 PT) | 4c52391051dd5d65213fe21b9e245a00 |
| `blind_statements_A3.md` | 39344b6f9c7ff0f559a57c3dac4a0e61 |
| `blind_hints_A3.md` | 62fc6b4beb43dc0a2ee43b37cf4a4ceb |
| `audit_hostile_A3.md` (first version 15:21 PT, final 15:35 PT) | fa8c4740704a4e87f1a0d8b6d7d4f865 |
| `audit_hostile_A3b.md` (second hostile audit; first version 15:18 PT, final 15:20 PT) | f01669a1a51742298b4f203aa4ed4702 |
| `blind_reconstruction_A3b.md` (second blind reader; route complete 15:41 PT, proofs complete 15:53 PT) | 967a37fbeed6f80271b743b9bf7322c5 |
| `blind_reconstruction_A3.md` (first blind reader; level 1 part 15:48 PT, final 16:00 PT with a part of level 2) | 691ae9f553857e864eb2c1297c54b156 |
| `coauthor_remarks_A3.md` (proof of both delicate steps of the plan, 15:00 PT) | 4e51851f739bde4fb033c8d6f3212778 |
| `reader_A3.md` (critical reading by the author of Part A2) | 77135e5e82a2fb90d5ab6a132d6ad917 |

Programs (evidence only): `code_audit_A3/`, `code_audit_A3b/` (the two hostile audits), `code_blind_A3/`, `code_blind_A3b/` (the two blind readers). No proof uses a computer.

## Verdict (22 December 2026, 16:10 PT): VERIFIED

| Statement | Hostile audit 1 | Hostile audit 2 | Blind reconstruction (second reader, level 1) |
|---|---|---|---|
| Theorem 1: for every d >= 2, p_c^site(Z^d) < p < 1 and pi > 0 there is M such that the one-box property (Pl) has probability >= 1-pi | VALID | VALID | VALID, own complete proof |
| Theorem 2: for every d >= 2 and every finite law with p_c^site(Z^d) < P(max) < 1: P( N_n <= 2^{delta n} ) <= e^{-delta n} for all large n | VALID | VALID | VALID, from Theorem 1 and Section 6 of `../saw-maximal-paths-2/constructor_A_part5.md` |
| Open paths, same p: P( 1 <= N_n <= 2^{delta n} ) <= e^{-delta n}, finite clusters included | not stated separately; follows from Theorem 2 (weights 0 and 1) | VALID | follows from Theorem 2 (weights 0 and 1) |
| Block estimate (Ren) for site percolation, every p > p_c^site(Z^d); Lemma L | VALID, exact reference: M. D. Penrose, Ann. Probab. 29 (2001), 1515-1546, Lemma 3.4 | VALID, from Theorem A and Section 5(b), (5.7) of Grimmett and Marstrand and Lemma L | quoted as a known theorem |
| Lemmas A-L, 1-10 | VALID | VALID | not stated to the reader |

- **Level.** The first blind reader (`blind_reconstruction_A3.md`) did not reconstruct Theorem 1 at level 1: without the hints he proved that Theorem 2 follows from Theorem 1, and Theorem 1 only for p >= 1-q_0(d) and in high dimension near p_c; after he had opened the hints he found no error in the route, but parts of it are only sketched in his report. The second blind reader reconstructed both statements completely at level 1; the hints were never opened.
- **What the second blind reader knew.** The statements file, `constructor_A2.md` and `constructor_A_part5.md` (both allowed). They describe the difficulty with diagonal faces, and the list of allowed tools in the statements file (Menger's theorem, sets of finite perimeter, block estimates) influenced the choice of his route, as he says.
- **The two proofs of Theorem 1.** Both lead to the same kind of contradiction: more disjoint open paths across a flat piece of an interface than percolation allows, because the path s continues in two directions from every site at which a connection to the free region lands. The constructor divides the large open cluster into two phases and compares a flat plate with its translate; he needs no flow constant. The second blind reader works with cubes that s does not visit and with the exact density of disjoint open paths in a given direction (a flow constant), and he improves a maximal system of paths by augmentation.
- **Roles.** The plan of the proof of Theorem 1 is due to the coordinator of the project. The first hostile auditor is the recorder of N210 and the author of the first proof of Version B. Of the results used in Part A3 he had read only Lemma L before, as its second reader. The second hostile auditor worked independently of him.

## Changes of wording asked for by the auditors (none is needed for correctness; the frozen file was not changed)

Five in `audit_hostile_A3.md`, Section 6, and five (w1-w5) in `audit_hostile_A3b.md`, Section 6. The text of the sheet follows w5: the interface is flat somewhere in a box in which both phases have a positive share of the sites; such a box exists on a chain of boxes from the reservoir to the path.

## Imported results

Site percolation above p_c^site(Z^d): Grimmett and Marstrand 1990, Theorem A and Section 5(b), (5.7), for d >= 3; Russo 1981 and Kesten 1982 for d = 2. Inequality of van den Berg and Kesten; Liggett, Schonmann and Stacey 1997; Efron-Stein; theorems of Menger, Hall and De Giorgi; isoperimetric inequalities in Z^d and in cubes.

## Known and new

New as far as we can tell (searches of 21 and 22 December 2026 by the constructor, the two auditors and the second blind reader; not exhaustive). One-to-many maps are the method of the source. Nearest in spirit: a greedy lattice animal in a large box meets every box of the largest component of good boxes (A. Hammond, arXiv:math/0411459; animals, not paths). Laws of large numbers for the number of disjoint open paths are known (Kesten 1987; Rossignol and Theret; not used by the constructor).

## Open

Nothing in the conjecture of N210. Not claimed: the point-to-point version, explicit constants, uniformity of delta in the law, laws with infinite support.

Recorded on the sheet N210 as Theorem 3 and as case (C) of Theorem 1 (22 December 2026, 16:10 PT; status: **solved**). On the new sheet Version B is item (2) and Part A2 is part of item (3) of the paragraph "Earlier results"; the numbers of theorems in the sections above are those of the older versions of the sheet.
