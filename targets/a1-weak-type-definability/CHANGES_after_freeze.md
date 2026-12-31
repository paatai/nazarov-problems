Curated by Paata Ivanisvili

# Changes after the freeze of 30 December 2026, 11:49 PT (frozen copy: EX/n027_def_audit_version/)

One line per change: time, author, file, place, what, why; and whether a PROOF is changed. Nothing is changed silently. (E, S, P append here.)

| time PT | who | file, place | change | proof changed? |
|---|---|---|---|---|
| 11:50 | E | constructor_E.md, head, Theorem L* (line 7) | number 1.26916 -> 1.26918 (from the finer run code_E/certlow_run2.log, which is quoted in Section 5.4 "Sharper run"; this paragraph is in the frozen copy) | no, only the statement in the head; the proof and the log were already there. With the run that S repeated on his machine the number is 1.26916 |
| 12:12 | E | code_E/certlow_run.log | **the frozen copy of this log is cut off** (it was copied before the program had finished: it ends with t = 2^-11); replaced by the complete log of the same run, with the last line "t=2^-12 steps 1024582: G_0 >= 0.265183648, 6G_0-log2(b) >= 1.2691738", the number quoted in constructor_E.md, 5.4. S's repetition gave the same digits (review_S_of_E.md) | no (log file only) |
| 11:50 | E | constructor_E.md, head, Corollary (line 8) | "in preparation by S and P" -> references to upper_certificate_E.md, VERIFY_S.md, upper_certificate_P.md | no |
| 11:53, 11:56 | E | upper_certificate_E.md, Section 6.1 (table of results) | the open entries of the table for M = 64 and M = 96 filled in, sentence "M = 64 is already enough" | no (results only) |
| 12:09 | E | upper_certificate_E.md, Section 6.1, 6.2 | M = 64: numbers of the complete verification with exact growth (S) and its options | no (results only) |
| 11:57 | E | upper_certificate_E.md, Section 6.2 (commands) | the list of commands replaced by a reference to REPRODUCE.md with the short list for h64.bin; memory of the solver corrected (20 GB, not 40, for M = 96) | no |
| 11:55, 12:11 | E | new file REPRODUCE.md | commands, options, times, sha256 sums; 12:11: the line with convH3.py marked "for comparison only", repetition of certlow by S mentioned | no |
| 12:07 | E | review_E_of_P.md | addition: (N7), (Cr) and the rounding paragraph of the frozen version read, correct | no |
| 12:06 | S | VERIFY_S.md, end ("Results") | placeholder replaced by the table of results (M = 64 and M = 96 completely verified, commands, numbers) | no |
| 12:06 | S | code_A/verify_full_S.cpp | two options added: PLAIN=1 (no correction terms: Step 1 for F itself) and a separate list "jumps without correction term" (30 pairs of size 2*10^-9 p at M = 64, which are covered by PLAIN=1); TOPSW=1 existed already (own V in the last cell). The conditions are unchanged | no |
| 12:06 | S | new files code_A/h96.bin, refineLP.py, verify_full_S_M64_plain.log, verify_full_S_M64.log, verify_full_S_M96.log, certlow_rerun_S.log | results; certlow_rerun_S.log = the fine run of certlow repeated on the machine of S: 6G_0-log2(5/4) >= 1.2691877, minus 0.000004: 1.26918 confirmed | no |
| 12:08 | S | REPRODUCE.md, tables of Section 2 | commands and results of verify_full_S for M = 64 (KVMAX=4, TOPSW=1, PLAIN=1; with KVMAX=5 the value would be 1.26918, too large) and M = 96; line for the LP program of P | no |
| 12:10 | S | blind_statements.md, "Two numbers" | 1.26917 -> 1.26918, 1.26912 -> 1.26915 (true for all certificates) | no |
| 12:10 | S | new SHEET_TEXT.tex (final), MAIN_READY.txt | sheet text = draft + the three paragraphs of E, numbers 1.26918 and 1.26915, one long display broken | no |

**Already contained in the frozen copy** (for readers who have seen older versions): the minimum with t log2(1/t) in the outer datum (upper_certificate_E.md, 5.1; reason: Theorem U needs pi_1 = 0); (S6) of VERIFY_S.md with 25 x 25 points and two lower bounds between them; rule (a), second case, only for equal V; Proposition 1 (c) of upper_certificate_E.md with the least hulls Y; the families H, V with p(1-x)/(1-s) for x >= s; V(1) = 2^-6.
| 12:04 | P | code_P/outT.cpp | the result file is written before the final check; save/resume after every pass; tolerance 2e-12 (rounding) for the edge row; shift of a window only if the previous window contains it. Same algorithm and same conditions (N1)-(N7) | no (program technique) |
| 12:04 | P | upper_certificate_P.md, Section 5 | the line Q = 144 will be replaced by Q = 128 (the Q = 144 run was lost, see the log 12:04) | no (results only) |
| 12:47 | P | upper_certificate_P.md, head and Section 5 | result for Q = 128: 1.26911, zero violations; the table has a column with the number of conditions; paragraph on the independent test at real points | no (results only) |
| 12:47 | P | code_P/outT.cpp (comments, two printed statistics), code_P/lpT.cpp (at t = s the larger datum on both sides, as in the text), new: testreal.cpp, gT128.bin, outT_Q128.log, lpT_Q128.log, testreal_Q128.log | final programs and data | no |
| 12:47 | P | REPRODUCE.md, new Section 3; MAIN_READY.txt, part (4), SECOND CERTIFICATE; SHEET_TEXT.tex, one sentence ("A second certificate for (4) ... gives 1.26911") and one word in the comment at the top | results only | no |
