Curated by Paata Ivanisvili

# AUDIT — target `saw-maximal-paths-2` (N210, catalogue P121-Q1; 22 December 2026, PT)

The number of maximal self-avoiding paths with n sites from 0 in an i.i.d. environment with finitely many values (the non-directed version of the theorem of Duminil-Copin, Kesten, Nazarov, Peres and Sidoravicius). Five parts: laws whose largest value does not percolate (part 1), planar laws whose largest value has probability close to 1 (part 2), planar laws whose largest value percolates (part 3; it contains part 2, with a different proof), planar laws whose largest value has exactly the critical probability (part 4), and high dimension at and above the critical probability (part 5). Parts 1, 3 and 4 together settle the plane. Dimension d >= 3: `targets/saw-maximal-paths-3/` (P(max) < p_c), `targets/saw-maximal-paths-4/` (P(max) > p_c), `targets/saw-maximal-paths-5/` (P(max) = p_c). Since 22 December 2026, 16:10 PT, the conjecture is proved for every d >= 2 and every finite law; the sheet N210 was rewritten, and the numbers of theorems below are those of the older sheet. Earlier results on the same problem: `targets/saw-maximal-paths/AUDIT.md`.

## Files

| File | md5 |
|---|---|
| `constructor_A.md` (part 1) as audited | 5247ef067cedffb23f909ff2fe669e4f |
| `constructor_A.md` with the section "Errata after the checks" (10:14 PT) | 23117eeb163342526e9b9cf999e11177 |
| `constructor_A_part2.md` (part 2) as audited | acb0c711bc9ad7e0b564f587431ebb17 |
| `constructor_A_part2.md` with the section "Errata after the checks" (10:14 PT) | d7c3b3f6ac1643983d33738e8b870584 |
| `constructor_A_part3.md` (part 3) as audited | d37a75f825cb8996bda0bbcc7fd25eaa |
| `constructor_A_part3.md` with the section "Errata after the checks" (11:53 PT); the text before this section is the audited one, byte for byte | 78e5ed59f0cf9d0e59658721f1c10f87 |
| `constructor_A_part4.md` (part 4) as audited | 87353f72cd738fde4072f773f58c72aa |
| `constructor_A_part4.md` with the section "Errata after the checks" (13:35 PT, added by the recorder); the text before this section is the audited one, byte for byte | 17777dbda2e5e15d6be280b265a5b542 |
| `constructor_A_part5.md` (part 5) as audited | 4e770278cc8c14fed9289f22f4add6cc |
| `constructor_A_part5.md` with the section "Corrections" (15:04 PT, added by the recorder); the text before this section is the audited one, byte for byte | b6df467f3baf2aca59ebb23735cdac9c |
| `blind_statements_A.md` | 2d7d8932a17bb1f3e8f50828bbddcb7d |
| `blind_statements_A2.md` | 7a2a582c98b2f9684c2d0a87ad13cd36 |
| `blind_statements_A3.md` | e2018ee30f287f0a61dc3b220e584f02 |
| `blind_statements_A4.md` | ae934ca3aadabe81c3573c6e60f6fbd4 |
| `blind_statements_A5.md` | 149ddd8374ad888d44d6cdaffc73522d |
| `audit_hostile_A.md` (08:26 PT) | beee4d6286b9ba47366a0792bd461611 |
| `audit_hostile_A2.md` (08:55 PT) | c6c9cde3dbbd74bcdf71337a22083906 |
| `audit_hostile_A3.md` (verdicts 11:34 PT, final version 12:14 PT) | 424c8a5f896d56cd7581b79877f9be92 |
| `audit_hostile_A4.md` (verdicts 12:43 PT, final version 12:53 PT) | 2a8f3a773ab3403f6633d6fc47c2e799 |
| `audit_hostile_A5.md` (first version 14:33 PT, final version 14:39 PT) | 07ab6f47fe78512f47f8cdb4878f07ac |
| `blind_reconstruction_A.md` (09:43 PT) | adb9921e114d860b1183afe66c554535 |
| `blind_reconstruction_A2.md` (10:04 PT) | 8bc4233afb2e856a6291a73ca28b00a1 |
| `blind_reconstruction_A3.md` (11:38 PT, final version 12:05 PT) | a2d0919b489b98617d6d3e1f1a9c49d4 |
| `blind_reconstruction_A4.md` (first blind reader of part 4, 13:12 PT) | d2564d53db72fea40aa1d969b13cb0b7 |
| `code_blind_A4/REPORT.md` (second blind reader of part 4, 13:03 PT) | f2f0e69187de7c7bc3ef0797d336d152 |
| `blind_reconstruction_A5.md` (first version 14:23 PT, final version 14:34 PT) | c9ec3d055b785c919acc0d18a4b1cfaf |

Programs: `code_A/` (constructor), `code_audit_A/`, `code_audit_A2/`, `code_audit_A3/`, `code_audit_A4/`, `code_audit_A5/` (hostile audits), `code_blind_A/`, `code_blind_A2/`, `code_blind_A3/`, `code_blind_A4/`, `code_blind_A5/` (blind readers). Finite checks that belong to proofs: the corner blocks of Lemma 5.5 of part 1 (282 800 cases; `code_A/corner_routing.py` and, independently, `code_audit_A/corner_check.cpp`), and in the second proofs `code_blind_A/corner.cpp` (54 162 cases) and `code_blind_A2/pattern.py`. The first proof of part 3 (constructor) needs no computer check; the second one uses the corner check of part 1 through the re-linking lemma. No proof of part 4 needs a computer; `code_audit_A4/touching_check.py` is a complete check of Lemma 5.1 in the range that is used, in addition to the proof. No proof of part 5 needs a computer.

## Verdict (22 December 2026; parts 1 and 2: 10:15 PT, part 3: 12:14 PT, part 4: 13:37 PT, part 5: 15:05 PT): VERIFIED

| Statement | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| A: d = 2, P(max) < p_c^site(Z^2): P(N_n <= 2^{delta n}) <= e^{-delta n} | VALID | VALID, own complete proof |
| A': for the same laws every maximal path can be changed in delta n disjoint squares | VALID | VALID, own complete proof |
| B: re-linking of a path in a square (Lemma 5.1) | VALID | VALID, own proof; alternative (a) always holds |
| C: every d >= 2, if the re-linking property (R_d) holds | VALID WITH FIXES (F1, F2) | VALID, if (R_d) contains the last sentence of B (R1) |
| D: d = 2, site percolation with p >= 1-q_0: P(1 <= N_n <= 2^{delta n}) <= e^{-delta n} | VALID | VALID, own complete proof |
| D': d = 2, every finite law with P(max) >= 1-q_0 | VALID | VALID, proved directly, without the reduction to (Sat) |
| F: vacancies of paths without bumps and free turns (Lemma 3.1 of part 2) | VALID | VALID |
| G: strict inequality for longest traces (Lemma 6.1 of part 2) | VALID | VALID, with K_0 = 500 and h = 1 for all q <= q_0 |
| E: d = 2, site percolation with any p in (p_c,1): P(1 <= N_n <= 2^{delta n}) <= e^{-delta n} | VALID | VALID, own complete proof |
| E': d = 2, every finite law with P(max) != p_c^site(Z^2) | VALID | VALID, proved directly, without the reduction to (Sat) |
| J: curves with few open sites (Lemma 2.1 of part 3) | VALID (F1, F4) | VALID, own proof, without the shape theorem |
| K: linking along such a curve (Lemma 3.1; Lemma 3.2 for the access paths) | VALID WITH FIXES (F2, F3) | VALID, own proof |
| L: comparison with the longest trace (Lemma 4.1) | VALID | VALID, own proof |
| G': strict inequality for longest traces, every p in (p_c,1) (Lemma 5.2) | VALID | VALID, own proof with boxes of side 5 |
| I: d = 2, every finite law with P(max) = p_c^site(Z^2): P(N_n <= 2^{delta n}) <= e^{-delta n} | VALID WITH FIXES (F1; F2, F3 are a reference and a short proof) | VALID twice, two own complete proofs |
| I1: at P(max) = p_c maximal paths have at most eps n closed sites (Lemma 2.1 of part 4) | VALID | VALID twice, own proofs |
| K1: exact surgery (Lemma 4.1 of part 4) | VALID | VALID twice |
| K2: entrances at a touching site (Lemma 5.1 of part 4) | VALID | VALID twice (rho >= 9 is enough) |
| K3: at p_c every visited square has a place with probability close to 1 (Lemma 6.1 of part 4) | VALID WITH FIXES (F1) | VALID twice, two own constructions |
| The plane: every law with finite support (Claim J of part 4; parts 1, 3, 4 together) | VALID | VALID twice |
| Part 5, L: there are absolute constants d_0 and c_1 > 0 such that for d >= d_0 and every finite law with p_c^site(Z^d) <= P(max) <= c_1 log d/d: P(N_n <= 2^{delta n}) <= e^{-delta n} | VALID | VALID |
| Part 5, L': for the same d and p, p = p_c included (F4), site percolation: P(1 <= N_n <= 2^{delta n}) <= e^{-delta n} | VALID | VALID (derived from L, so p = p_c is included) |
| Part 5, P: for the same d and p the probability of (Pl) tends to 1 as M -> infinity (Lemma 5.2 of part 5) | VALID | VALID, own proof |
| Part 5, M with (Pl), as in the audited text: every d >= 2, p_c <= p < 1 | VALID as an implication; but (Pl) is false for p close to 1 (F2) | VALID, own complete proof |
| Part 5, M with (Pl*), the corrected form (F2) | VALID; the same reduction is confirmed in `../saw-maximal-paths-4/audit_hostile_A2.md`, Section 6 | **not checked:** the statements file had (Pl), and the reader proved that form |

- **Level of the blind reconstructions:** level 1 for all statements. Only the statements files, the rules, the source paper and, for parts 2 and 3, the reader's own reports on the earlier parts were used; the hints files for parts 2 and 3 were not opened, the one for part 1 did not exist. The statements file of part 3 contains the intermediate statements J, K, L, G', so the division of the proof was known to the reader, the proofs were not. For part 4 both readers used the statements file, the rules and the sheet N210, and in addition the first one the record `targets/saw-maximal-paths/AUDIT.md`, the second one the blind reconstructions of parts 1 and 3; the hints file was not opened. The statements file of part 4 contains the intermediate statements I1, K1, K2, K3. For part 5 the reader used the statements file, the rules, the record `targets/saw-maximal-paths/AUDIT.md` and, as his task allowed, `constructor_A_part4.md`; he knew the sheet; the hints file was not opened. So the scheme of the proof of M (surgery, one-to-many map, union bound over link sets) was known to him from part 4; the proof of P is his own.
- **Two blind readers of part 4.** They worked at the same time and used the same folder by mistake. The report of the second one was first saved as `blind_reconstruction_A4.md` (12:44 PT, proofs complete) and was overwritten by the other reader at 12:51 PT; it is now `code_blind_A4/REPORT.md`. Its author saw the verdict table and one paragraph on the route of an early version of the other text, after his proofs were complete. The other reader saw only names and dates of files in the folder. Both disclose this.
- **Part 5, Claim M and the property.** L and L' use M only with a property that holds in their range, so both forms of M give them, and both checks cover L and L' completely. The reduction of the open cases to a property of one box needs the form with (Pl*). It has passed two hostile audits. For p_c < p < 1 the first blind reader of `targets/saw-maximal-paths-4/`, Part A3, proved it at level 1, and the second one checked that the proof in Section 6 of part 5 needs only this form. At p = p_c the form with (Pl) is used (`targets/saw-maximal-paths-5/`). Since 22 December 2026, 16:10 PT, it is on the sheet ("From one box to all paths").
- **Third reading.** The recorder of parts 3 to 5 is the author of `audit_hostile_A3.md`, `audit_hostile_A4.md` and `audit_hostile_A5.md`. He read the blind reports and found no error; this is not a further independent check.
- **The second proofs are different.** C: k cubes are changed at the same time and the pairs (old environment, cubes) are counted, instead of a comparison of means; the pattern is a long path with many corners that can be flipped, instead of full 5 x 5 blocks. D: the path is re-routed along a longer open path and cut at the end, instead of a re-routing of the same length. E: the curve minimises a weighted number of open sites (the weight grows with the distance from a square) instead of the number plus a price for the area; the two systems are connected from a link instead of from two ports; the pattern consists of 3 x 3 rooms; three shifted tilings are used; general laws are treated directly. Part 4: the constructor leads the corridor along the boundary of a component of the free region; the first blind reader takes the free region around the centre of an empty square, so that the corridor fills an area; the second one fills a small square by one dense path, joins it to two contacts in different directions, and makes the union bound inside one large square, where there are few pairs of ends. Part 5: the constructor attaches a room of 20 sites (a 4 x 4 chamber with an entrance of width 2) and follows a chain of steps without a free direction; the blind reader attaches a block of 2 x 3 sites in about d^{1/2} directions and counts connected sets of bad sites. His constant is c_1 = 1/130, the one of the constructor 1/400.
- **Fixes.** F1-F5, R1, R2 (part 1), G1-G3 (part 2), F1-F4 (part 3; all minor, no statement changes) and F1-F3 (part 4; F1 closes a gap in the choice of the room in Lemma 6.1 by one sentence, no statement changes) are in the errata of the first four constructor files and, where they concern it, in the text of the sheet. F1-F4 of part 5 are in the section "Corrections" of `constructor_A_part5.md`: F1 (a false sentence that is not used), F2 (the property in Claim M), F3 (reference for the range; also on the sheet), F4 (p = p_c in L'; also on the sheet). The remark of the blind reader on the wording of Statements B and C is taken over (R1): the statement that all steps of the path between two sites outside the cube are kept is a part of the hypothesis (R_d) in Theorem 3 of the sheet as recorded at 10:15 PT (since then Theorem 3 is the theorem of `targets/saw-maximal-paths-3`, without a hypothesis).

## What is proved

1. **Plane, every law with finite support: the conjecture**, with the exponential count and the exponential probability; delta and n_0 depend only on the law. (P(max) < p_c^site(Z^2): part 1; P(max) > p_c^site(Z^2): part 3; P(max) = p_c^site(Z^2): part 4; constant laws: trivial.)
2. Plane, P(max) < p_c^site(Z^2) (for example the fair coin, since 0.556 < p_c^site(Z^2)): moreover every maximal path can be changed in linearly many disjoint squares.
3. Plane, site percolation with any p: the statement (Sat), finite open clusters included. (For p < p_c^site(Z^2) it is trivial.)
4. Plane, p in (p_c^site,1): a path that is open in a large square and visits its middle can be re-routed in the square so that it has almost as many sites there as the longest trace (Statement L; Theorem 4 of the sheet).
5. Every dimension d >= 2, P(max) < p_c^site(Z^d): the conjecture follows from the deterministic statement (R_d). (R_2) is true. (In `targets/saw-maximal-paths-3/` the conjecture is proved for these laws in every dimension, with l^1 balls in place of cubes and without (R_d).)
6. **High dimension, critical probability included:** there are absolute constants d_0 and c_1 > 0 such that for d >= d_0 the conjecture holds for every finite law with p_c^site(Z^d) <= P(max) <= c_1 log d/d, and (Sat) for these p (part 5; Theorem 7 of the sheet). d_0 is not computed. The range is not empty for large d (Kesten 1990); with c_1 = 1/400 this needs log d > 200, with c_1 = 1/130 log d > 65. With item 5: for d >= d_0 every finite law with P(max) <= c_1 log d/d.

## Known and new

New as far as we can tell (searches of 22 December 2026 by the constructor, the auditor and the blind reader; none of the works citing the source treats self-avoiding paths). Known: the directed case (the source); many optimal paths and patterns in first-passage percolation (Nakajima; Jacquet; Andjel and Vares); resampling of one box (van den Berg and Kesten 1993); concentration (Talagrand); linear growth (Gandolfi and Kesten); p_c + p_c^* = 1 (Russo, Kesten); the cost of curves (first-passage percolation: Kesten; as a norm with an isoperimetric comparison: Biskup, Louidor, Procaccia, Rosenthal 2015); disjoint paths across a disc (Robertson and Seymour 1986), which contains the existence of the links in Statement K; crossing probabilities and the one-arm bound at p_c^site(Z^2) (Russo; Seymour and Welsh; Kesten 1982, 1987); one-to-many maps (the source; van den Berg and Kesten); p_c^site(Z^d) = (1+o(1))/(2d) (Kesten, in: Disorder in Physical Systems, Oxford Univ. Press, 1990, 219-240, Theorem 1). For large d also theta(p_c) = 0 is known (Heydenreich and Matzke, J. Stat. Phys. 181 (2020), 816-853); part 5 does not use it.

## Open

- Settled since 22 December 2026, 16:10 PT (`targets/saw-maximal-paths-4/`, Part A3, and `targets/saw-maximal-paths-5/`): d >= 3 and p_c^site(Z^d) <= P(max) < 1-q_0(d), q_0(d) from Part A2 of `targets/saw-maximal-paths-4/`, except the laws of item 6.
- The point-to-point version; explicit constants.

## Not recorded on the sheet

The remark in Section 4 of `audit_hostile_A3.md` (at P(max) = p_c the conjecture is equivalent to (Sat) at p = p_c, in every dimension; in the plane both are now proved); Sections 9.2 and 9.3 of `constructor_A_part4.md`; from part 5: the remark after Lemma 5.2, Section 7, the proof that (Pl) is false for p close to 1 (Section 4 of `audit_hostile_A5.md`, by the auditor), and the remark that every c_1 < 1/12 is possible (Section 6 of `blind_reconstruction_A5.md`); Section 8 of `audit_hostile_A.md` (S1: the same for all paths with weight at least M_n - cn; S2: an idea for (R_d)) and `notes_dge3.md`, `SKETCH.md` (notes on d >= 3): not checked by a second reader.

Recorded on the sheet N210: parts 1 and 2 at 10:15 PT; part 3 at 12:14 PT (Theorem 1 now covers every finite law with P(max) != p_c^site(Z^2); Theorem 4 is new; status: partial, as before); part 4 at 13:37 PT (Theorem 1 now covers every finite law; status: partial, as before, because d >= 3 is not complete); part 5 at 15:05 PT (Theorem 7 is new; status: partial, as before).

*Versions of part 3.* Between the audit and the recording the author changed the text three times. The version with md5 cf5452982878b128d4964f34974f1b02 (11:39 PT) had F1 and F2 worked into the text, together with some wording and a paragraph on tests; its new form of Step 4 of Lemma 2.1 was checked and is correct. The present version restores the audited text and lists F1-F4 as errata. No statement and no proof idea differs between these versions.

*Outdated since parts 3 and 4 (not changed here).* `paper/saw-maximal-paths/main.tex` calls the conjecture open for every law (until version 1.1; version 1.2 of 22 December 2026 cites the later proof). For `paper/saw-maximal-paths-plane/main.tex` see its own `STATUS.md`.
