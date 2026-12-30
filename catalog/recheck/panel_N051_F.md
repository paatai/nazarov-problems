Curated by Paata Ivanisvili

# Panel vote, member F, problem N051

**Vote: STAYS HALF.** 29 December 2026, 21:32 PT. First opinion (before any earlier record was read): the same.
Read: arXiv:1307.1156 (source and PDF), arXiv:1507.08329, Mattila's book (Chapter 20), the new sheet with SHEET_READY.txt and header_solved.tex, both checks. Not opened: reports of D and E. No earlier panel has voted on N051 (no panel_*.md names it), so there are no old reasons to answer.

**What the author asks.** A remark, not a question: "To find the analogous generalization of the proof we carry out here would answer a longstanding problem of David and Semmes." It names the case "singular integrals in higher dimensions", that is, all n.

**Status sentence that I would print.** "Partial. The proof of Jaye and Nazarov works for all 1 <= n < d with two weaker properties in place of its key step; this gives a new proof of a known theorem (every n-AD-regular measure with bounded n-Riesz transform is uniformly rectifiable). The key step itself, that every n-AD-regular reflectionless measure is flat, is proved for n = d-1 and open for 2 <= n <= d-2." The present header of the sheet says this and can stay.

## Reasons
1. **The central step of the printed proof is not generalized.** The source gets Theorem 1.1 from Proposition 7.2 (every bad square has large oscillation), and that from Proposition 8.5 (reflectionless measures are flat). It calls everything up to Lemma 9.1 "quite general" and puts the difficulty into Proposition 8.5 ("our hand is forced to use the magic of the complex plane"). For 2 <= n <= d-2 the analogue of Proposition 7.2 is as open as the classification: a reflectionless measure that is not flat has oscillation zero in all cells, but it has bad cells. Theorem S does not prove this step; it goes around it by counting.
2. **The model named in the sentence contains the flatness theorem.** The sentence compares with the passage from Mattila to Mattila and Preiss. Their proof in higher dimensions rests on this: a symmetric measure with c r^s <= nu(B(x,r)) <= d r^s is a multiple of H^s on an s-plane, for all dimensions (Mattila's book, Theorem 20.9, credited there to Mattila and Preiss; Theorem 20.10 uses it). The literal analogue is the flatness of all AD-regular reflectionless measures. SHEET_READY.txt does not mention this point; the hostile audit does (its reading R1).
3. **The authors later said which step is missing.** In part II (2019) they carry out the scheme for every integer s under the assumption that the AD-regular reflectionless measures are flat (Proposition 3.1, Lemma 7.1), and they ask for this flatness (Question 1.2(b)). So the general scheme was not the missing part. This is text of the authors, not a restatement of this project.
4. **Weakest part (rule 3).** For n = d-1 the generalization is complete, with the classification. For 2 <= n <= d-2 it is not.
5. A smaller point: what the sentence promises, the answer to David and Semmes, was known before for all n (for 2 <= n <= d-2 from an unrefereed preprint), and that proof has the same plan. New is one link, the exact statement (F2) with compactness.

## Strongest objection against my vote
The sentence speaks of a generalization of the *proof*, not of the classification; the classification as "the problem" is a restatement of this project, which does not count (rule 2). Theorem S does prove the theorem in all dimensions with reflectionless measures, and a generalized proof need not contain every lemma in its old strength. Even Mattila and Preiss did not generalize Mattila's full classification of symmetric measures; his book calls that open in R^n. This reading (the audit calls it R2, "fair, but not the only one") is possible. I do not follow it, because Mattila and Preiss did prove flatness in the AD-regular case, which is exactly the case here, and because the authors' own later question asks for it. A green disk next to the title "Flatness of AD-regular reflectionless measures" would also tell every reader something false for n = 2, d = 4.

## What is missing for green
Flatness of every n-AD-regular reflectionless measure for 2 <= n <= d-2 (first case n = 2, d = 4), or an example that is not flat. An example would answer the authors' Question 1.2(b) negatively; together with Theorem S it would then settle the matter completely.

No error noticed on the way.
