Curated by Paata Ivanisvili

# Forward audit 21: N210 (number of maximal self-avoiding paths)

22 December 2026. First version 17:40 PT (its text gave 17:44 PT by mistake), **final version 17:46 PT**.

**Own work: yes, for a part.** Earlier today I made paper audit 2 of `paper/saw-maximal-paths-plane`, merged that paper and put its link on the sheet N210; for this I read the sources for p < p_c (`targets/saw-maximal-paths-3`) and d = 2 (`targets/saw-maximal-paths-2`), and `constructor_A2.md` of `targets/saw-maximal-paths-4`. I also drafted a second version of that paper, which was not used. So I am **not** independent for case (A) and for the plane; somebody else should look at these two. I had not seen `targets/saw-maximal-paths-5`, Part A3 of `targets/saw-maximal-paths-4` and `paper/saw-maximal-paths-all-dimensions` before this audit. None of the proofs is mine, but as the merger I edited the text of the plane paper; among other things a missing hypothesis was added in its Proposition 6.1.

| Problem | Verdict | Question fully answered? | Audit / blind files | Own attack | Text changes |
|---|---|---|---|---|---|
| N210 (own work, see above) | **KEEP, TEXT** | Yes. Quotation compared with arXiv v1: exact. Theorem 1 of the source with self-avoiding paths: every d >= 2, every law with finite support, same form of the bound | next table | no gap found | 6 sentences, `/tmp/coord/forward/21.md` |

## Coverage: p = P(largest value), values with probability 0 removed

| p | Sheet | Hostile audit | Blind reconstruction |
|---|---|---|---|
| 0 < p < p_c, d >= 2 | Thm 5 | `-3/audit_hostile_A.md`: VALID | `-3/blind_reconstruction_A.md`: VALID, level 1 |
| p_c <= p <= p_c+kappa(d), d >= 2 | Thm 4, then 3 | `-5/audit_hostile_A.md`: VALID | `-5/blind_reconstruction_A.md`: VALID, level 1 |
| p_c < p < 1, d >= 2 | Thm 3 | `-4/audit_hostile_A3.md` (d >= 3), `-4/audit_hostile_A3b.md` (d >= 2): VALID | `-4/blind_reconstruction_A3b.md`: VALID, level 1. The first reader (`-4/blind_reconstruction_A3.md`) got Thm 3 only for p near 1 and in high dimension near p_c |
| Thm 3 => Thm 1, p_c <= p < 1 | proof of Thm 1 | `-2/audit_hostile_A5.md` (VALID WITH FIXES) and the two audits A3, A3b | property (Pl), used at p_c: `-2/blind_reconstruction_A5.md`; property (Pl*), used above p_c: `-4/blind_reconstruction_A3.md`; both level 1, but the method was known to the readers |
| p = 1 | trivial | - | - |

(`-3` = `targets/saw-maximal-paths-3`, and so on.) 0 < p_c < 1 for d >= 2, so no value of p is missing. No case assumes that 0 is open or in an infinite cluster, or that some path with n sites has only sites of the largest value: for p >= p_c it is only used that maximal paths have at most eps n other sites.

## Remarks

1. **Percolation sentence: correct** for every fixed 0 < p < 1. If an open path with n sites exists, the maximal paths for the weights 0 and 1 are exactly the open ones. For p < p_c it is trivial. delta depends on p; the sheet says so.
2. **Attack.** I read line by line the constructor files for p near p_c, for p > p_c and for "one box => all paths", and Sections 6-11 of the paper on every dimension; I looked for circular constants, a dependence of c_M on K, half-strands that escape the count, the interface at the face of the pattern, d = 2 in Theorem 3, and the behaviour at p_c. No gap. Own tests (evidence only): the local lemma of case (B), 15100 pairs of contacts for d = 2 to 5, no failure; in the plane, all paths enumerated in 4000, 4000, 1500, 250 random environments with weights 0, 1 and p = 0.2: N_n = 1 in a share of 0.103, 0.058, 0.028, 0.012 of them for n = 8, 12, 16, 20.
3. **Changes after the checks.** Files of the targets: md5 as in the records, only lists of corrections were added. The paper on every dimension has several proofs in a new form; both paper audits read them. One of its two auditors had written a source of it (its `STATUS.md` says so).
4. **Wording.** One sentence says more than the records: "each of the cases (A), (B), (C) has at least two complete proofs, which were found independently" (S1). The other five changes are more exact wording.
5. **Priority and scope.** One search: nothing earlier than this project. Not covered, and said on the sheet and in `our_status`: paths between two given points (Theorem 2 of the source), laws with infinite support, explicit delta.
