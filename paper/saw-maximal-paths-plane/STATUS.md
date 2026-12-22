Curated by Paata Ivanisvili

# STATUS — paper/saw-maximal-paths-plane

Status: draft 1, read by both paper audits (ACCEPT WITH FIXES); the fixes are not applied yet

- **Title:** *On the number of maximal self-avoiding paths*. **Pages:** 27, 26 references, `amsart`. **Draft 1:** 22 December 2026, 13:33 PT (in this folder since 14:00 PT). From 14:04 to 14:06 PT another text was here (md5 0cbebc3e42e6e6acbba2531a87272356); it differed only in the proof of Lemma 3.1 and is withdrawn. The folder name comes from the first plan (plane only) and is kept.
- **Problem:** N210 (the non-directed case of the theorem of Duminil-Copin, Kesten, Nazarov, Peres and Sidoravicius, 2020). Partial: open are d ≥ 3 with P(max) = p_c, d ≥ 3 with P(max) > p_c and the exponential bound, and paths between two given points. The paper says so in Section 1.6.
- **Targets:** `targets/saw-maximal-paths-2` (parts 1, 3, 4), `targets/saw-maximal-paths-3`, `targets/saw-maximal-paths-4`. Earlier paper on the same problem: `paper/saw-maximal-paths` (cited as companion paper [I]; no proof uses it).

## Theorems

| Statement | Content | Part |
|---|---|---|
| Theorem 1.1 | d = 2, every law with finite support: the conjecture | I, II, III |
| Theorem 1.2 | d ≥ 2, P(max) < p_c(Z^d): the conjecture; every maximal path can be changed in δn disjoint balls | I |
| Theorem 1.3 | d ≥ 3, P(max) > p_c(Z^d): exponentially many maximal paths, except with probability exp(−δn^{(d−1)/d}) | IV |
| Corollary 1.4 | the same for open paths in site percolation | – |
| Theorem 1.5 | d = 2, P(max) > p_c: comparison with the longest paths in a square | II |

## State of the checks of the sources (14:04 PT)

| Part | Source | First check | Second check |
|---|---|---|---|
| I | `saw-maximal-paths-3/constructor_A.md`; frame: `saw-maximal-paths-2/constructor_A.md` | hostile audit: all VALID, F1–F3 (wording) | blind reconstruction (14:03 PT): S1–S4 all VALID. The frame (part 1) was VERIFIED before |
| II | `saw-maximal-paths-2/constructor_A_part3.md`, `blind_reconstruction_A3.md` | hostile audit A3: VALID, F1–F4 | blind reconstruction A3: VALID. VERIFIED |
| III | `saw-maximal-paths-2/constructor_A_part4.md` | hostile audit A4: VALID WITH FIXES F1–F3 (all three are in the text) | two blind readers (13:03, 13:12 PT): all VALID. VERIFIED 13:37 PT |
| IV | `saw-maximal-paths-4/code_audit_A/extension_all_p.md`, `check_section6.md` | proof by the auditor | second reader: VALID, own proof as well. VERIFIED |

## Map of the statements

"New form" = the statement or its proof differs from the sources; nobody except the author has read it yet.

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

## Paper audits of draft 1

Both: ACCEPT WITH FIXES. Audit 1: 1 minor issue. Audit 2: 2 major, 2 minor issues; the first major one was repaired in the text of 13:33 PT (Lemma 11.1). Answer of the author:

- **MAJOR 2 of audit 2 (Section 6.3, third fact on N) is right.** The closure of N can separate Ω from f′ although N ∪ f does not. The new paragraph of the auditor is correct; the author has read it line by line, so it has two readers now. `code/fixes_author.diff` has the same argument in a shorter form.
- MINOR 1 of audit 1 ("total probability") and MINOR 4 of audit 2 (ends of parts that are not yet connected): accepted, in the diff.
- MINOR 3 of audit 2 ("as far as we can tell"): not taken over; the rules for writers have "as far as we know".
- The blind reader's proof of Lemma 3.1 (random walks) is correct too, but it is not shorter in TeX. So the audited proof stays.

## Points that a referee should check first

1. Section 6.3: the three facts on N, the inductive proof of (6.4) (chords with both ends on a link), the last paragraph (paths to Ω).
2. Lemma 6.2 (chords near the corners) and Lemma 7.2 (the weight).
3. Theorem 3.2: the count of links in two steps, and "The end".
4. Proposition 7.3: the claim (two applications of Theorem 6.3) and the numbers in (7.3).
5. Lemma 8.2 (c_M does not depend on the size of the squares) and Lemma 9.2, Steps 2 and 3.
6. Lemma 11.1, Steps 2 and 3; Proposition 11.3.

## Tests (evidence only, not mentioned in the paper; `code/`)

| Program | Result |
|---|---|
| `ball_check.py` | Lemma 3.1 from its statement: d = 2 (6 ≤ m ≤ 60), d = 3 (11 ≤ m ≤ 56), d = 4 (17 ≤ m ≤ 19). Theorem 3.2 with abstract pieces: d = 2, M = 60, 300 runs; d = 3, M = 56, 12 runs, up to 12546 live ends (all sites of the sphere): no failure |
| `rooms_check.py` | Lemma 4.1 for d = 2 (sides 31–119), d = 3 (31–46), d = 4 (31–33); Lemma 6.4 for n₁ = 1, 2, 5; Lemma 9.1 for 3799 positions of ξ: all correct |
| `links_check.py` | Theorem 6.3: 500 random dense paths, up to 100 ports, 405 nested links. Proposition 6.1 in site percolation (p from 0.72 to 1), J with the smallest number of open sites, arbitrary pairing of up to 140 ports: 82 configurations. Pairs, links and the two paths to Ω were found in every case |

## Files

| File | md5 |
|---|---|
| `main.tex` (the text that both auditors read) | 09e4df4c89555cd9ca7bc4cccb11b0ec |
| `main.pdf` (27 pages) | 6bc8bc5731e5e24c0da36bcafd3319ec (changes with every build) |
| `code/ball_check.py`, `rooms_check.py`, `links_check.py` | 1b9f4e55ef23acf8d901e0a4dc52f4c9, 68130c1d1e074cd5f3526b61c0f8c26f, 638607e50e88ad229ad33bb1565247e4 |
| `code/fixes_author.diff` | 04b2b75be5c249bbec9fff57258c61ee; `main.tex` after it: a69e188cdae8f1d642f6c2f9c14474f8 |
| `AUDIT_paper_2.md`, `audit1.md` | e5626ad32bd08de50588ba2c64436f95, 1f28bf060dc6282be4dd15573d84a813 |
| sources, `targets/saw-maximal-paths-2/`: `constructor_A.md` | 23117eeb163342526e9b9cf999e11177 |
| `constructor_A_part3.md` | 78e5ed59f0cf9d0e59658721f1c10f87 |
| `constructor_A_part4.md` | 87353f72cd738fde4072f773f58c72aa as audited; 17777dbda2e5e15d6be280b265a5b542 with errata |
| `audit_hostile_A3.md`, `audit_hostile_A4.md` | 424c8a5f896d56cd7581b79877f9be92, 2a8f3a773ab3403f6633d6fc47c2e799 |
| `blind_reconstruction_A3.md`, `blind_reconstruction_A4.md` | a2d0919b489b98617d6d3e1f1a9c49d4, d2564d53db72fea40aa1d969b13cb0b7 |
| `targets/saw-maximal-paths-3/`: `constructor_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md` | 47b24ea5a558925e629a5688e8b11be0, cde683d6ba0639218e0d220f4a5482f6, 0aa4bd7b6a3488fd9da14c949f76f754 |
| `targets/saw-maximal-paths-4/`: `code_audit_A/extension_all_p.md`, `check_section6.md` | 1cc7a058fc16299ffef62d905c466ddd, 0a2fc3a63e7eb30fdfc8db73481d8a1d |

Build: three runs of `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The text was read twice from the beginning to the end after it was complete, and the pages were looked at as images.

## Not in the paper

- `targets/saw-maximal-paths-4/constructor_A2.md` (715ce314a25120b5c0987390402833e8): the full conjecture for every d ≥ 2 if P(max) ≥ 1−q₀(d). Hostile audit (13:45 PT) and blind reconstruction (14:03 PT) are both positive, so it can be added now. Lemmas 8.1 and 8.2 hold in Z^d with the same proofs; new are two lemmas on paths without variants and the existence of places for small density of closed sites. It would sharpen Theorem 1.3 for P(max) close to 1 and change item 1 of Section 1.6.
- `targets/saw-maximal-paths-2/constructor_A_part5.md` (high dimension, P(max) at and slightly above p_c): not checked yet.
- Theorem R of `targets/saw-maximal-paths-4` (constants that depend only on d for P(max) ≥ 1−q₀(d)).
- The remark that the results also hold for all paths with weight at least M_n − cn.
