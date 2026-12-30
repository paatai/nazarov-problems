Curated by Paata Ivanisvili

# HIGHER_1.md, Part A (d = 3): state of the repair, passages that still change, and a second program

30 December 2026, 02:09 PT. For the integrator. This file replaces its earlier versions. It refers to **HIGHER_1.md, version 3, md5 ece8fbcb26feeb6bd1ee303f00ad5d7a** (01:46 PT) and to `centres-table-complete/code/cert_N121_d3_sb_iv.cpp`, md5 409aefb51e5de90b919705446b1ee068.

## A. State: the two fixes of audit 3 are done

Audit 3 (issues 1 and 2) asked for a program whose run ends and for the text of Section 3. The author has done both in version 3: better start values and an emergency exit in the program, a complete run in 17 parts (743945 boxes, 0 open), and a full Section 3. **Use version 3 and its program.** My own text of Section 3 (in earlier versions of this file) is not needed any more.

I have checked version 3:
- *Section 3 against my own derivation and against the source, step by step:* correct. In particular Lemma 5 (the function q for every y_s), Lemma 6 (c) with the small interval W, Lemma 7 (trapezoidal rule as an upper bound), (3.2) with the gain 10⁻⁷ of the chord (cell i = 30933, relative position 0.3236, gain 3.84·10⁻⁷ at the right node), (3.4), the table of special values, the cover, 3.7.
- *The function `LBI` and everything it uses* are the same as in the version that I audited; only the search and the main loop have changed.
- *Repetition of parts of the run* with his source on another machine: 0.1 … 0.2 (60351 boxes, smallest value 1.002046) and 0.2 … 0.4 (63862 boxes, 1.000283): the same numbers as in his table. The parts 0.4 … 1.6 (101026; 1.001656), 0.035 … 0.06 (43737; 1.000693) and 10⁻⁶ … 3·10⁻⁶ (27729; 1.050699) agree, too. So five of the 17 parts (296705 of 743945 boxes) are repeated. The 17 parts of his output file abut and cover 10⁻⁶ ≤ m ≤ 1.6.
- *A second program* confirms Statement (C) independently, see C.

**So the verdict for Theorem A of HIGHER_1.md (d = 3) is now: VALID (computer-assisted).**

## B. Passages of version 3 that change, because d = 4 and d = 5 are settled

(Theorems 1 and 2 of `centres-all-dimensions/constructor_A.md` are audited: both valid, see `n121_d5_audit_hostile.md`. Each old passage occurs exactly once in version 3.)

**B1.** Old: "As far as we know these two cases are open; Section 0.3 says where the proof of Part B fails there." New: "For d = 4 and d = 5 the same bound is proved in `centres-all-dimensions/constructor_A.md` (Theorem 2, computer assisted, and Theorem 1; Theorem 1 is also a second proof for d ≥ 6). Section 0.3 says where the proof of Part B fails for d = 4, 5."

**B2.** Old: "### 0.3. The cases d = 4, 5 are open; where the proof fails" New: "### 0.3. The cases d = 4, 5: where this proof fails"

**B3.** Old: "We know no body with a larger quotient, but we have no proof of the upper bound. The proof of Part B breaks down at two places." New: "For d = 4 and d = 5 this is the best constant, too; the upper bounds are proved in another way in `centres-all-dimensions/constructor_A.md`. The proof of Part B breaks down at two places."

**B4.** Old: "this change was read by one more person. Not audited.**" New: "this change was read by one more person.** *Audit (29–30 December 2026): Part B valid; Part A valid. A second program of the auditor confirms Statement (C), see 3.11.*"

**B5.** Before the line "---" and the heading "## 4. The other programs in `code/`" insert the text in C as Section 3.11.

## C. New Section 3.11: a second program

### 3.11. A second program

The following is not needed for the proof, but it is independent of the program above. The auditor wrote `code/check_N121_d3_sb_boxes.cpp`. It reads only a list of boxes with their parameters, and it checks Statement (C) for this list with its own interval arithmetic (rounding mode "upward"), its own table for E⁺ (60001 nodes; 10⁻¹⁴ is added for the interval W of Lemma 6), finer cells (36 intervals for y) and a finer bound for the third term of (2.15):
 1. the start boxes cover 𝒟;
 2. the boxes that are not divided further fill every start box without a gap (by a recursion that does not use the first program);
 3. every box that was left out contradicts (2.9) or (2.17), directly with the constants there;
 4. for every other box (H1)–(H4) hold, and the four numbers 𝓗(ζ,μ) are positive.

The list was written by `code/cert_N121_d3_sb_iv_log.cpp`. This is the program of 3.8 with two changes: it can write the list, and a box with T₂ = 1 is never divided in T. (There T̂ = T₁. For T₁ → 1 the term with α⁺ in (2.15) forces ξ = O(V), and the gain ½σξa₁ disappears; for large a the four numbers cannot all be positive then. This was the reason for the endless division mentioned in 3.9. With the change it cannot return, whatever the search finds.)

    g++ -O2 -pthread -ffp-contract=off cert_N121_d3_sb_iv_log.cpp -o cert_sb_iv_log
    g++ -O2 -frounding-math -ffp-contract=off check_N121_d3_sb_boxes.cpp -o check_sb
    ./cert_sb_iv_log 1 1e-6 1.6 - boxes ; ./check_sb boxes_starts.bin boxes_leaves.bin

**Result** (30 December 2026, whole range in one run, one thread, 11 min 34 s): 3242802 start boxes, 729232 boxes with (P), 0 open boxes. The second program: "STATEMENT (C) CONFIRMED"; 2560298 boxes left out, 729232 boxes with (P), and in each of these the four numbers are ≥ 0.00104·m₂² (2 min 30 s). The output is in `code/out_N121_d3_sb.txt`. So Statement (C) has been proved twice.

## D. Files (in `centres-all-dimensions/code/`; to be copied to the folder of HIGHER_1.md)

| file | md5 |
|---|---|
| `cert_N121_d3_sb_iv_log.cpp` | 5cc995dcefabe929f3001d8940f65df6 |
| `check_N121_d3_sb_boxes.cpp` | 383595ef40e99376211db8da42145f77 |
| `out_N121_d3_sb.txt` | 766c3447cc7773c6473a89b95f2f340c |

The file `cert_N121_d3_sb_iv.cpp` in the folder `centres-all-dimensions/code/` (md5 bb353195ceb3f302fc7a1f74f2382b89) is `cert_N121_d3_sb_iv_log.cpp` under its earlier name; the two files differ only in comments. It should not be copied, because the author's program (md5 409aefb5…) has the same name.
