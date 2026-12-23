Curated by Paata Ivanisvili

# STATUS — paper/saw-maximal-paths-plane

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Title:** *On the number of maximal self-avoiding paths*. **Pages:** 28, 26 references, `amsart`. **Final version:** 22 December 2026, 15:10 PT. Draft 1: 13:33 PT. The folder name comes from the first plan (plane only) and is kept.
- **Problem:** N210 (the non-directed case of the theorem of Duminil-Copin, Kesten, Nazarov, Peres and Sidoravicius, 2020). The paper leaves open d ≥ 3 with P(max) = p_c, d ≥ 3 with P(max) > p_c and the exponential bound, and paths between two given points (Section 1.6). The first two are settled since 22 December 2026, 16:10 PT (sheet N210, Theorem 1; `paper/saw-maximal-paths-all-dimensions`).
- **Addition (16:20 PT, 22 December 2026).** Sections 1.2 and 1.6 now say that the cases d ≥ 3, P(max) ≥ p_c are settled in `paper/saw-maximal-paths-all-dimensions` (new reference [I2]; [I] is now version 1.2); nothing else changed; the additions were not seen by the two paper audits. 28 pages, 27 references, clean build; `main.tex` md5 892afaa50ec3c745a126e137f374453f, `main.pdf` md5 49fdaad7bcb9d259e7aba54b8aeccde0 (the table "Files" below lists the version of 15:10 PT).
- **Targets:** `targets/saw-maximal-paths-2` (parts 1, 3, 4), `targets/saw-maximal-paths-3`, `targets/saw-maximal-paths-4`. Earlier paper on the same problem: `paper/saw-maximal-paths` (cited as companion paper [I]; no proof uses it).

## Theorems

| Statement | Content | Part |
|---|---|---|
| Theorem 1.1 | d = 2, every law with finite support: the conjecture | I, II, III |
| Theorem 1.2 | d ≥ 2, P(max) < p_c(Z^d): the conjecture; every maximal path can be changed in δn disjoint balls | I |
| Theorem 1.3 | d ≥ 3, P(max) > p_c(Z^d): exponentially many maximal paths, except with probability exp(−δn^{(d−1)/d}) | IV |
| Corollary 1.4 | the same for open paths in site percolation | – |
| Theorem 1.5 | d = 2, P(max) > p_c: comparison with the longest paths in a square | II |

## State of the checks of the sources

| Part | Source | First check | Second check |
|---|---|---|---|
| I | `saw-maximal-paths-3/constructor_A.md`; frame: `saw-maximal-paths-2/constructor_A.md` | hostile audit: all VALID, F1–F3 (wording) | blind reconstruction (final version 14:09 PT): S1–S4 all VALID. The frame (part 1) was VERIFIED before |
| II | `saw-maximal-paths-2/constructor_A_part3.md`, `blind_reconstruction_A3.md` | hostile audit A3: VALID, F1–F4 | blind reconstruction A3: VALID. VERIFIED |
| III | `saw-maximal-paths-2/constructor_A_part4.md` | hostile audit A4: VALID WITH FIXES F1–F3 (all three are in the text) | two blind readers (13:03, 13:12 PT): all VALID. VERIFIED 13:37 PT |
| IV | `saw-maximal-paths-4/code_audit_A/extension_all_p.md`, `check_section6.md` | proof by the auditor | second reader: VALID, own proof as well. VERIFIED |

## Map of the statements

"New form" = the statement or its proof differs from the sources. Both paper auditors have read all of them line by line.

| Item | Source | Remark |
|---|---|---|
| Lemma 2.1, 2.3, 2.4, 2.5 | part 1, Sections 3, 4 | short proof of the existence of μ added |
| Lemma 2.2 (the end of the path pays) | part 4, Lemma 3.1; blind A3, A4 | used in Parts II and III |
| Lemma 3.1 (staircases) | saw-3, Lemma 3 | simpler bounds for the flow |
| Theorem 3.2 (re-linking in a ball) | saw-3, Lemma 2 | **new form** of the end of the proof |
| Lemmas 4.1, 4.2 (rooms) | saw-3, Section 5; part 1 | **new form**: 3×3 rooms, one closed path 𝒵 |
| Section 5 | part 1, Sections 3–5; saw-3, Section 5 | new constants |
| Proposition 6.1 (links) | part 3, Lemmas 3.1, 3.2; blind A3 (K) | **new form** |
| Lemma 6.2, Theorem 6.3 (square with cut corners) | – | **new form**, replaces the planar lemma with the finite check |
| Lemma 6.4 | – | **new form** |
| Lemmas 7.1, 7.2 (curves) | part 3, Lemma 2.1; blind A3 (J) | **new form**: weight exp(t/ln²K) |
| Section 7.2 (Theorem 1.5) | part 3, Lemma 4.1; blind A3 (L) | |
| Proposition 7.3 (strict inequality) | part 3, Lemma 5.2; blind A3 (G′) | **new form** with the path H of Lemma 6.4 |
| Proposition 7.4 | blind A3 (E, E′) | all laws directly |
| Lemma 7.5 (few closed sites) | – | **new form**, short |
| Lemmas 8.1, 8.2 | part 4, Lemmas 4.1, 4.2 | |
| Lemmas 9.1, 9.2 | part 4, Lemmas 5.1, 6.1, with F1 and F3 | 3×3 room |
| Lemma 10.1 | part 4, Lemma 2.1 | uses Lemma 7.5 instead of S14′ |
| Section 10 | part 4, Section 7 | |
| Lemma 11.1 (local uniqueness) | `check_section6.md`, Lemma L | shorter Step 3 |
| Lemma 11.2, Proposition 11.3 | `check_section6.md`, Part 1, Steps 1, 4 | |
| Lemmas 11.4, 11.5 | `extension_all_p.md`, Lemmas 5.2, 5.1 | |

## Decisions

1. **Exact surgery (part 4) does not shorten Parts I or II.** Surgery needs free space next to the path, and walls of closed sites that a competitor cannot pass. Above p_c in the plane maximal paths can fill a positive part of every square, so there is no free space. Below p_c closed sites are no walls, because a competitor can pass them at a finite price. Only Lemma 3.1 of part 4 is useful elsewhere: it is Lemma 2.2 and serves Parts II and III.
2. **Part I.** The ball lemma ends without the "inner component" and its two rays: the last two live ends go inwards to the cube D⁺ (D enlarged by 2) and are connected in the 2-connected set D⁺∖D by Menger's theorem. No finite check by computer.
3. **Part II.** Pairs are formed by a greedy rule with at most two unpaired ports; the links are constructed one after the other with an inductive cut condition. A square with cut corners replaces the case distinction at the corners. The curves minimise a weighted number of open sites; no shape theorem, no term for the area.
4. **Part IV.** The estimate [GM, (5.1)] is not quoted: in the form with arbitrary distance of the two sites it is false (erratum F3 of the second reader). Lemma 11.1 with a complete proof replaces it; it needs only [GM, Theorem A]. Theorem A and Sections 5(b), 5(c) of [GM] were compared with the source.
5. **Planar version of the re-linking lemma.** It was kept as a fallback until 14:03 PT. Both checks of the ball lemma are positive now, so it is removed.

## If a part has to be removed

The parts are independent except for: Lemma 10.1 (III) uses Lemma 7.5 (II); Lemma 6.4 (II) uses the path U and Lemma 4.2 of Section 4 (I). Part I = Sections 3–5 and Theorem 1.2; Part III = Sections 8–10 (then Theorem 1.1 needs P(max) ≠ p_c); Part IV = Section 11 and Theorem 1.3. In each case also title, abstract, Corollary 1.4 and Sections 1.4, 1.6 have to be changed.

## Paper audits

| | Verdict | FATAL / MAJOR / MINOR | Report (md5) | Patch (md5) |
|---|---|---|---|---|
| Audit 1 | ACCEPT WITH FIXES | 0 / 0 / 1 | `audit1.md` (1f28bf060dc6282be4dd15573d84a813) | `code_audit1/fixes.diff` (91916e844bf8bc628d160bc9c1ee1dc1) |
| Audit 2 | ACCEPT WITH FIXES | 0 / 2 / 2 | `AUDIT_paper_2.md` (e5626ad32bd08de50588ba2c64436f95) | `code_audit2/fixes.diff` (b850624eaf443c35033415f37834b27f); against draft 1: `code_audit2/fixes_from_1333.diff` (d3af43d8d0f44b5197db1757fa0c3529) |

Both auditors read the draft of 13:26 PT (md5 26e27f23627ff5658d31a373934c1825) and draft 1 of 13:33 PT (md5 09e4df4c89555cd9ca7bc4cccb11b0ec). The two texts differ in Section 11 and in one sentence of Section 1.4.

**Applied fixes** (list with all places in `REVISIONS.md`):
- MAJOR 1 of audit 2 (Section 11, a quoted estimate that is false for two sites at any distance; also described in audit 1): repaired in draft 1 by Lemma 11.1.
- MAJOR 2 of audit 2 (Section 6.3, third fact on the set N): new proof of this fact, now for the closure of N.
- MINOR 1 of audit 1 (Lemma 11.5), MINOR 3 and 4 of audit 2 (wording in Sections 1.5 and 1.4).

**Deviations from the audits.** For MAJOR 2 the text of audit 2 was replaced by the shorter form of the author (`code/fixes_author.diff`), with small corrections of the wording. Everything else was applied as proposed.

## Check of the merged text

The new paragraph in Section 6.3 (MAJOR 2) was read line by line by its author (auditor 2), by the author of the paper, and by a separate reader, who also ran the construction of the proof on 3572 random configurations. This reader found that Proposition 6.1 needs one more hypothesis, which both audits had missed (`REVISIONS.md`). Therefore three more separate readers checked the statements of all other sections, also in degenerate cases, and read the proofs again.

| Reader | Sections | FATAL / MAJOR / MINOR | Report |
|---|---|---|---|
| 0 | 6.1–6.3 | 0 / 1 / 5 | `merge_check/report_links.md` |
| 1 | 2–5 | 0 / 1 / 2 | `merge_check/report_part1.md` |
| 2 | 6.4, 6.5, 7 | 0 / 0 / 3 | `merge_check/report_part2.md` |
| 3 | 8–11 | 0 / 0 / 6 | `merge_check/report_part34.md` |

The two MAJOR points are the hypothesis in Proposition 6.1 and one sentence of Section 2.1 (which data decide whether a path can be changed), which is false in a case that the paper never uses. All points are corrected. The line numbers in the reports are also those of the final `main.tex`. The last corrections themselves (they are listed under "Found at the merge" in `REVISIONS.md`) were checked only by the merger.

`merge_check/third_fact_test.py`: random test of the third fact in 60000 configurations; in all 5410 cases in which the closed set separates it contains a separating curve with at most one open site, as the proof says.

## Points that a referee should check first

1. Section 6.3: the three facts on N, the inductive proof of (6.4) (chords with both ends on a link), the last paragraph (paths to Ω).
2. Lemma 6.2 (chords near the corners) and Lemma 7.2 (the weight).
3. Theorem 3.2: the count of links in two steps, and "The end".
4. Proposition 7.3: the claim (two applications of Theorem 6.3) and the numbers in (7.3).
5. Lemma 8.2 (c_M does not depend on the size of the squares) and Lemma 9.2, Steps 2 and 3.
6. Lemma 11.1, Steps 2 and 3; Proposition 11.3.

## Tests (evidence only, not mentioned in the paper; `code/`)

Auditor 2 ran the three programs again; the results were the same.

| Program | Result |
|---|---|
| `ball_check.py` | Lemma 3.1 from its statement: d = 2 (6 ≤ m ≤ 60), d = 3 (11 ≤ m ≤ 56), d = 4 (17 ≤ m ≤ 19). Theorem 3.2 with abstract pieces: d = 2, M = 60, 300 runs; d = 3, M = 56, 12 runs, up to 12546 live ends (all sites of the sphere): no failure |
| `rooms_check.py` | Lemma 4.1 for d = 2 (sides 31–119), d = 3 (31–46), d = 4 (31–33); Lemma 6.4 for n₁ = 1, 2, 5; Lemma 9.1 for 3799 positions of ξ: all correct |
| `links_check.py` | Theorem 6.3: 500 random dense paths, up to 100 ports, 405 nested links. Proposition 6.1 in site percolation (p from 0.72 to 1), J with the smallest number of open sites, arbitrary pairing of up to 140 ports: 82 configurations. Pairs, links and the two paths to Ω were found in every case |

## Files

| File | md5 |
|---|---|
| `main.tex` | d475afc023d91ff6691195e13e8b6632 |
| `main.tex` of draft 1 (the text that both auditors read) | 09e4df4c89555cd9ca7bc4cccb11b0ec |
| `main.pdf` (28 pages) | 4309373867a01130cdff0463cb34f70a (changes with every build) |
| `REVISIONS.md` | 03b63347030f6d5b4fd0f05a8be4627b |
| `merge_check/`: `report_links.md`, `report_part1.md`, `report_part2.md`, `report_part34.md`, `third_fact_test.py`, `third_fact_test.txt` | 88dc5391e0b96dbe5138307c7d8209b3, 72d6df5f9dea55b49b47665f783449ce, 6b8cb6ae4395b8ab219a1f59d8017b79, 3b6e4c563099c869fea26a09b6290e8a, 0cf57e5772d8403f05bfe380c6c8b841, 63c1524dc72a9c6fe6db400d3965684d |
| `code/ball_check.py`, `rooms_check.py`, `links_check.py` | 1b9f4e55ef23acf8d901e0a4dc52f4c9, 68130c1d1e074cd5f3526b61c0f8c26f, 638607e50e88ad229ad33bb1565247e4 |
| `code/fixes_author.diff` (patch of the author for draft 1; superseded by the final version) | 04b2b75be5c249bbec9fff57258c61ee |
| sources, `targets/saw-maximal-paths-2/`: `constructor_A.md` | 23117eeb163342526e9b9cf999e11177 |
| `constructor_A_part3.md` | 78e5ed59f0cf9d0e59658721f1c10f87 |
| `constructor_A_part4.md` | 87353f72cd738fde4072f773f58c72aa as audited; 17777dbda2e5e15d6be280b265a5b542 with errata |
| `audit_hostile_A3.md`, `audit_hostile_A4.md` | 424c8a5f896d56cd7581b79877f9be92, 2a8f3a773ab3403f6633d6fc47c2e799 |
| `blind_reconstruction_A3.md`, `blind_reconstruction_A4.md` | a2d0919b489b98617d6d3e1f1a9c49d4, d2564d53db72fea40aa1d969b13cb0b7 |
| `targets/saw-maximal-paths-3/`: `constructor_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md` | 47b24ea5a558925e629a5688e8b11be0 as audited, fff32120800e806dee98fc84d74b1419 with errata, cde683d6ba0639218e0d220f4a5482f6, 00e5b7b26d0663738c73b793bcec3599 |
| `targets/saw-maximal-paths-4/`: `code_audit_A/extension_all_p.md`, `check_section6.md` | 1cc7a058fc16299ffef62d905c466ddd, 0a2fc3a63e7eb30fdfc8db73481d8a1d |

Build: three runs of `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The merged text was read once from the beginning to the end, and the pages were looked at as images.

## Not in the paper

- **Newer results for d ≥ 3.** Since 16:10 PT the sheet N210 has the full theorem (every d ≥ 2, every law with finite support); the theorems named here are contained in it, and their numbers are those of the older sheet. Theorem 6 (recorded 14:23 PT): the conjecture for every d ≥ 2 if P(max) ≥ 1−q₀(d) (`targets/saw-maximal-paths-4/constructor_A2.md`, md5 715ce314a25120b5c0987390402833e8). Theorem 7 (recorded 15:05 PT): the conjecture for d ≥ d₀ and p_c ≤ P(max) ≤ c₁ log d/d (`targets/saw-maximal-paths-2/constructor_A_part5.md`, md5 b6df467f3baf2aca59ebb23735cdac9c). Both have a hostile audit and a blind reconstruction, all VALID. The paper does not mention them. Therefore Section 1.2 and the title of Section 1.6 say only what *this paper* does not answer. Both proofs use the method of Part III (Lemmas 8.1 and 8.2 hold in Z^d with the same proofs), so they would fit into a second version.
- Theorem R of `targets/saw-maximal-paths-4` (constants that depend only on d for P(max) ≥ 1−q₀(d)).
- The remark that the results also hold for all paths with weight at least M_n − cn.
