Curated by Paata Ivanisvili

# Vote 4 on N013 with Part E (31 December 2026, 05:37 PT)

**Vote: BACK TO HALF, 60:40.**

(A first version of this file, 05:31 PT, said "stays green". It is withdrawn: it set aside an open objection by judgment, which rule 9 forbids, and it did not quote the statement on the sheet exactly.)

Read: the sheet at commit dca50c101 (Part E is not on it yet), `problems.yaml`, the openness entry P024-Q1, rules 8 to 10, `N013_VOTE.md`, `constructor_K_v2.md`, the audit, the verdict of the reconstruction. Not read: strict_1, strict_5, the other votes, the older panel files. I checked the proofs of Theorem E (i) to (iv) line by line and found no error. My doubt is about the label, not about the mathematics.

## Reasons

1. *What is settled now.* For the question "what can be said about Z" Part E is a real answer: (i) is a necessary and sufficient condition on Z itself, and by (iii) there is no restriction near the diagonal. This removes the objection "only a form with auxiliary operators". The objection of 22 December ("testing conditions for rank ≥ 2") is removed by Part D.
2. *What is not removed (rule 9).* Readers 1 and 5 (as quoted in `N013_VOTE.md`) also objected that it is open which K of infinite rank occur. Reader 1 asked for "a condition for compact K of infinite rank, or a theorem that no more can be expected". Theorem E gives a condition on K only for a special family, and its audit says (F2) that "it cannot be expected" does not follow. For green I would have to say that this objection does not belong to the question. That is outvoting it, not removing it by a theorem.
3. *Part E is no evidence against criteria of the kind of Part D.* Take the family of (iii) with eigenvectors e_{N,j}, f_{N,i} and invertible blocks K_N, and K = BA^* with A, B invertible in each block. For one arc I that contains all these eigenvalues, the vectors 1_I(U_1)Ae run through all vectors of each block. So the tests of Part D give sup ‖Z_N‖ < ∞: here they decide correctly (also checked numerically, N = 2, 5, 12, 25). The only theorem on the sheet against such tests is (v) of Part D; it concerns the direct extension only, and it has been known here since 29 December.
4. *Rule 8.* The statement on the sheet defines "almost" by a compact commutator and says that the source "says what kind of answer it expects: criteria of the boundedness of two-weight Hilbert transforms". The head of the sheet says: "For compact commutators of infinite rank no such criterion is known." So, in the words of the sheet, the expected kind of answer exists only for a smaller class, finite rank.
5. *Rule 10.* A specialist who reads these two sentences will ask why the disk is green. For compact commutators my answer would be a lemma of 1975, older than the question, some simple complements ((ii) to (iv)), and the remark that the source fixes no target. I would not defend that.
6. *For green (the 40).* The source asks about Z, not about K. Its sentence on two-weight criteria follows the case of rank one and can be read as a statement about this case only. Then every named class is covered, and the rest is a new question. But the rule says "If in doubt: half", and I am in doubt.
7. *What would make it green:* a criterion in terms of the spectral measures for trace class or compact K of infinite rank; or a theorem that no criterion of this kind exists for trace class K, and not only that the tests of Part D fail.

## Sentence for the first page (needed with either label)

"If the commutator K = ZU_1 − U_2Z is only compact, the operators Z are described by a condition on Z itself: K is compact if and only if 1_F(U_2) Z 1_E(U_1) is compact for all disjoint closed arcs E, F (Kasparov's lemma, known); except in a trivial case, every bounded sequence of matrices occurs in such a Z near the diagonal (Part E). Which K occur is decided by tests on the two spectral measures for every finite rank (Part D). For compact K of infinite rank this is *open*: the tests of Part D are not sufficient there, already for trace class, no other criterion in terms of the spectral measures is known, and Part E does not exclude one."

If the panel keeps green, three places that contradict a green disk must change: the two sentences quoted in reason 4, and `catalog/openness/A1_bellman.md`, line 21, which lists P024-Q1 as "Vague or methodological, so that no paper can settle them as stated".
