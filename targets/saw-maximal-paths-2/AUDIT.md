Curated by Paata Ivanisvili

# AUDIT — target `saw-maximal-paths-2` (N210, catalogue P121-Q1; 22 December 2026, PT)

The number of maximal self-avoiding paths with n sites from 0 in an i.i.d. environment with finitely many values (the non-directed version of the theorem of Duminil-Copin, Kesten, Nazarov, Peres and Sidoravicius). Three parts: laws whose largest value does not percolate (part 1), planar laws whose largest value has probability close to 1 (part 2), and planar laws whose largest value percolates (part 3; it contains part 2, with a different proof). Earlier results on the same problem: `targets/saw-maximal-paths/AUDIT.md`.

## Files

| File | md5 |
|---|---|
| `constructor_A.md` (part 1) as audited | 5247ef067cedffb23f909ff2fe669e4f |
| `constructor_A.md` with the section "Errata after the checks" (10:14 PT) | 23117eeb163342526e9b9cf999e11177 |
| `constructor_A_part2.md` (part 2) as audited | acb0c711bc9ad7e0b564f587431ebb17 |
| `constructor_A_part2.md` with the section "Errata after the checks" (10:14 PT) | d7c3b3f6ac1643983d33738e8b870584 |
| `constructor_A_part3.md` (part 3) as audited | d37a75f825cb8996bda0bbcc7fd25eaa |
| `constructor_A_part3.md` with the section "Errata after the checks" (11:53 PT); the text before this section is the audited one, byte for byte | 78e5ed59f0cf9d0e59658721f1c10f87 |
| `blind_statements_A.md` | 2d7d8932a17bb1f3e8f50828bbddcb7d |
| `blind_statements_A2.md` | 7a2a582c98b2f9684c2d0a87ad13cd36 |
| `blind_statements_A3.md` | e2018ee30f287f0a61dc3b220e584f02 |
| `audit_hostile_A.md` (08:26 PT) | beee4d6286b9ba47366a0792bd461611 |
| `audit_hostile_A2.md` (08:55 PT) | c6c9cde3dbbd74bcdf71337a22083906 |
| `audit_hostile_A3.md` (verdicts 11:34 PT, final version 12:14 PT) | 424c8a5f896d56cd7581b79877f9be92 |
| `blind_reconstruction_A.md` (09:43 PT) | adb9921e114d860b1183afe66c554535 |
| `blind_reconstruction_A2.md` (10:04 PT) | 8bc4233afb2e856a6291a73ca28b00a1 |
| `blind_reconstruction_A3.md` (11:38 PT, final version 12:05 PT) | a2d0919b489b98617d6d3e1f1a9c49d4 |

Programs: `code_A/` (constructor), `code_audit_A/`, `code_audit_A2/`, `code_audit_A3/` (hostile audits), `code_blind_A/`, `code_blind_A2/`, `code_blind_A3/` (blind reader). Finite checks that belong to proofs: the corner blocks of Lemma 5.5 of part 1 (282 800 cases; `code_A/corner_routing.py` and, independently, `code_audit_A/corner_check.cpp`), and in the second proofs `code_blind_A/corner.cpp` (54 162 cases) and `code_blind_A2/pattern.py`. The first proof of part 3 (constructor) needs no computer check; the second one uses the corner check of part 1 through the re-linking lemma.

## Verdict (22 December 2026; parts 1 and 2: 10:15 PT, part 3: 12:14 PT): VERIFIED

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

- **Level of the blind reconstructions:** level 1 for all statements. Only the statements files, the rules, the source paper and, for parts 2 and 3, the reader's own reports on the earlier parts were used; the hints files for parts 2 and 3 were not opened, the one for part 1 did not exist. The statements file of part 3 contains the intermediate statements J, K, L, G', so the division of the proof was known to the reader, the proofs were not.
- **The second proofs are different.** C: k cubes are changed at the same time and the pairs (old environment, cubes) are counted, instead of a comparison of means; the pattern is a long path with many corners that can be flipped, instead of full 5 x 5 blocks. D: the path is re-routed along a longer open path and cut at the end, instead of a re-routing of the same length. E: the curve minimises a weighted number of open sites (the weight grows with the distance from a square) instead of the number plus a price for the area; the two systems are connected from a link instead of from two ports; the pattern consists of 3 x 3 rooms; three shifted tilings are used; general laws are treated directly.
- **Fixes.** F1-F5, R1, R2 (part 1), G1-G3 (part 2) and F1-F4 (part 3; all minor, no statement changes) are in the errata of the three constructor files and, where they concern it, in the text of the sheet. The remark of the blind reader on the wording of Statements B and C is taken over (R1): the statement that all steps of the path between two sites outside the cube are kept is a part of the hypothesis (R_d) in Theorem 3 of the sheet.

## What is proved

1. Plane, every finite law with P(max) != p_c^site(Z^2): the conjecture, with the exponential count and the exponential probability; delta and n_0 depend only on the law.
2. Plane, P(max) < p_c^site(Z^2) (for example the fair coin, since 0.556 < p_c^site(Z^2)): moreover every maximal path can be changed in linearly many disjoint squares.
3. Plane, site percolation with any p in (p_c^site,1): the statement (Sat), finite open clusters included.
4. Plane, p in (p_c^site,1): a path that is open in a large square and visits its middle can be re-routed in the square so that it has almost as many sites there as the longest trace (Statement L; Theorem 4 of the sheet).
5. Every dimension d >= 2, P(max) < p_c^site(Z^d): the conjecture follows from the deterministic statement (R_d). (R_2) is true.

## Known and new

New as far as we can tell (searches of 22 December 2026 by the constructor, the auditor and the blind reader; none of the works citing the source treats self-avoiding paths). Known: the directed case (the source); many optimal paths and patterns in first-passage percolation (Nakajima; Jacquet; Andjel and Vares); resampling of one box (van den Berg and Kesten 1993); concentration (Talagrand); linear growth (Gandolfi and Kesten); p_c + p_c^* = 1 (Russo, Kesten); the cost of curves (first-passage percolation: Kesten; as a norm with an isoperimetric comparison: Biskup, Louidor, Procaccia, Rosenthal 2015); disjoint paths across a disc (Robertson and Seymour 1986), which contains the existence of the links in Statement K.

## Open

- Plane: P(max) = p_c^site(Z^2) only.
- d >= 3: every law that is not constant. Below p_c^site(Z^d) only (R_d) is missing; if the largest value percolates, the conjecture is equivalent to (Sat), which is open for d >= 3.
- The point-to-point version; explicit constants.

## Not recorded on the sheet

The remark in Section 4 of `audit_hostile_A3.md` (at P(max) = p_c the conjecture is equivalent to (Sat) at p = p_c, in every dimension); Section 8 of `audit_hostile_A.md` (S1: the same for all paths with weight at least M_n - cn; S2: an idea for (R_d)) and `notes_dge3.md`, `SKETCH.md` (notes on d >= 3): not checked by a second reader.

Recorded on the sheet N210: parts 1 and 2 at 10:15 PT; part 3 at 12:14 PT (Theorem 1 now covers every finite law with P(max) != p_c^site(Z^2); Theorem 4 is new; status: partial, as before).

*Versions of part 3.* Between the audit and the recording the author changed the text three times. The version with md5 cf5452982878b128d4964f34974f1b02 (11:39 PT) had F1 and F2 worked into the text, together with some wording and a paragraph on tests; its new form of Step 4 of Lemma 2.1 was checked and is correct. The present version restores the audited text and lists F1-F4 as errata. No statement and no proof idea differs between these versions.

*Outdated since part 3 (not changed here).* `paper/saw-maximal-paths-plane/main.tex` (a draft on parts 1 and 2): abstract, Theorem 1(b), the theorem on open paths, and the section on what remains open give only P(max) >= 1-q_0. `paper/saw-maximal-paths/main.tex` calls the conjecture open for every law; the sheet says so.
