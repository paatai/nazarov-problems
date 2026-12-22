Curated by Paata Ivanisvili

# Revisions of `main.tex`: from draft 1 to the final version

22 December 2026, PT. Draft 1: md5 a12033bbc04bead1b050fea041228a8f (1292 lines, 26 pages). Both paper audits: ACCEPT WITH FIXES, fatal 0, major 0; audit 1 has 6 minor issues, audit 2 has 5. All of them are applied. Numbers of sections, statements and formulas are the same as in draft 1. "A1-3" means issue 3 of `AUDIT_paper_1.md`.

## A. Fixes of the two audits

| Issue | Place | Change |
|---|---|---|
| A1-1(a) | after the second part of Theorem 2 | added: "For d = 3 the hypothesis implies that p, q < 2." |
| A1-1(b) | Section 1.5 (iii) | added: "This case occurs only for d >= 4." |
| A1-1(c) | Section 7, first paragraph | "If both are, as is always the case for d = 3, the first part of Theorem 2 is proved." |
| A1-2, A2-2 | Section 8.4, irregular cells | "Then the zone kernels and the connecting kernels between two zones give zero, because they live on balls B_i^I with i > J. The other kernels of Z_I live on 2I x 2I, if J is large." (wording of audit 2) |
| A1-3, A2-1 | proof of Lemma 7.2 | added: "On the event in that lemma the walk stops in the first visit, so there are no reset moves, and the proof of Lemma 4.2(b) applies to S." (wording of audit 2) |
| A1-4 | Remark 2.4 | "An example with p, q < 2 is the Hilbert transform" |
| A1-5 | Section 1.3 | "was withdrawn [LV]" instead of "was withdrawn by its authors [LV]" |
| A1-6 | Section 7.1, law of z | the uniform variable is called Theta; Y is used for zeta/Lambda only |
| A2-3 | Section 8.2, chains | "By (8.1) and (4.5) we have M_0 2^{-n_1} <= 2^{-m_1} <= eta/4, so the chains are contained in 2Q_0, if c_d is small." |
| A2-4 | Section 1.3, references | second direct proof for 1/p + 1/q <= 1: M. Lacey, A. Vähäkangas, Proc. Edinb. Math. Soc. (2) 59 (2016), 193-222, arXiv:1209.4161. Data compared with Crossref (DOI 10.1017/S0013091514000340) and arXiv |
| A2-5 | Section 1.3 | "They proved Cotlar inequalities for T and T^* that do not need the buffer if (1.7)" |

Checked by the merger against the text of the proofs: the first connecting kernel lives on B_J, B_{J+1}, B_{J+2}, which lie in 2I for large J, all other connecting kernels and all zone kernels live on balls with i > J; (4.5) with k = 1 and n_0 = 0 gives 2^{-m_1} <= eta/4, and every coordinate of a chain grows by at most 6 M_0 2^{-n_1}.

## B. Optional additions of audit 1

All three were checked completely before they were used, see `SECOND_CHECK_optional.md`.

| | Place | Text |
|---|---|---|
| O1 | after Theorem 5 | "A buffer does not help here: by Hardy's inequality [HN, Remark 2.11] all (s,s)-accretive systems are buffered. For s >= 2 they do imply boundedness, ..." |
| O2 | Section 1.3 | "..., which they write down in dimension one." |
| O3 | after Theorem 2 | "The proof of Theorem 2 gives more: for every u < infinity one can also achieve that int_Q \|T b^1_Q\|^u + int_Q \|T^* b^2_Q\|^u <= C\|Q\|, where C depends on d, p, q and u. So a stronger testing condition on Q does not replace the buffer." |
| O3 | Section 6.1 | "let u >= max{p',q'} be a fixed number, for instance u = max{p',q'}. From now on the constants C may depend also on u." |
| O3 | Section 8.4 | "Let u be as in Section 6.1" |

## C. Other changes

1. Section 1.5: title "What we do not treat" instead of "What stays open", and "For d >= 3 and 1/p + 1/q > d/(d-1) we do not treat the following three cases." instead of "We do not know what happens ...".
2. Layout: the command `\enlargethispage` before the references is removed. The paper has 27 pages.

No theorem, lemma or proof is changed otherwise.

## D. After the final version

22 December 2026, 06:18 PT: **no change of `main.tex`** (md5 d4b8d7fb00d88f927ebb1017b9476d89). Two points were examined because the last independent reconstruction (report C) is finished.

1. *Truncations.* Report C now has its own proof of Theorem 1(b) in the whole range. The paper never had a restriction here, so there is nothing to correct. Only the table of checks in `STATUS.md` is changed.
2. *All cubes.* The second part of Theorem 2 (p, q < 2) is confirmed by a different construction. The same construction covers max(p,q) >= 2, which is case (iii) of Section 1.5. This has had only one check, so it is not added, and the sentence in Section 1.5 stays as it is. It is still true: the paper does not treat this case.
