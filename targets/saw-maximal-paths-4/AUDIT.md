Curated by Paata Ivanisvili

# AUDIT — target `saw-maximal-paths-4` (N210, catalogue P121-Q1; 22 December 2026, PT)

**Two parts.** *Part A2* (every dimension, P(max) >= 1-q_0(d): the full conjecture) is recorded in the last section. The sections before it concern *Version B* (d >= 3, P(max) > p_c^site(Z^d): the weaker probability bound).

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

- d >= 3, p_c^site(Z^d) < P(max) < 1-q_0(d) (for larger P(max) see Part A2): failure probability e^{-delta n}; only finite open clusters with at least n sites are left.
- P(max) = p_c^site(Z^d), every d >= 2.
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

d >= 3 and p_c^site(Z^d) <= P(max) < 1-q_0(d). Above p_c^site(Z^d) Version B holds there.

## Not recorded on the sheet

`NOTE_A3.md`, item 1 (for P(max) in [p_c^site(Z^d),1) the conjecture follows from a property (Pl) of typical boxes): the hostile auditor confirmed it (`audit_hostile_A2.md`, Section 6); the blind reader has not seen it. Items 2-5: item 2 confirmed by the auditor, the others not checked.

Part A2 is recorded on the sheet N210 as Theorem 6 (22 December 2026, 14:23 PT; status: partial, as before), on top of `targets/saw-maximal-paths-3` (Theorem 3: P(max) < p_c^site(Z^d), every d). State after this record: the conjecture is proved for every finite law in the plane, and for d >= 3 if P(max) < p_c^site(Z^d) or P(max) >= 1-q_0(d).
