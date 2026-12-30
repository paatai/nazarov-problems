Curated by Paata Ivanisvili

# Panel member E: N051 (the proof of Jaye and Nazarov in higher dimensions)

Tuesday 29 December 2026, 21:38 PT. Sheet: `integration/n051`, md5 1236941f.... First opinion fixed at 21:31 PT, before any earlier vote was looked for. By then I had read the hostile audit, which recommends "partial".

**VOTE: STAYS HALF.**

## 1. The source
Jaye and Nazarov, arXiv:1307.1156v1, Section 1 (opened; the quotation on the sheet is exact). **What the authors ask: a remark that contains a task**, "to find the analogous generalization of the proof we carry out here", with the reason that it "would answer a longstanding problem of David and Semmes". No number n is named; "higher dimensions" means all of them.

In the paragraph before, the authors say what "the proof" is: the scheme "relies upon a characterization of reflectionless measures". In Section 8 this is Proposition 8.5.

**A second source, by the same authors, less than three months later.** It is not in `SHEET_READY.txt` and it decides the reading for me. Jaye and Nazarov, arXiv:1309.6661 (25 September 2013), p. 3, after Question 1.2(2), "must mu coincide with a constant multiple of the s-dimensional Hausdorff measure restricted to an s-plane?":

> "The deduction of the uniform rectifiability property from the classification of reflectionless measures was carried out in detail for the Cauchy transform in our recent lecture notes [JN1]. The higher dimensional case can be derived similarly by employing the deep geometric constructions of David and Semmes in their monograph [DS]."

[JN1] is the source of N051. So for the authors everything except the classification "can be derived similarly"; they did it in 2015 (arXiv:1507.08329, Proposition 3.1 and Section 7). The part of the generalization that was missing is the classification.

## 2. Reasons for the vote
1. **In the authors' own reading the task is open for 2 <= n <= d-2.** The classification is proved on the sheet for n = d-1 and for several classes of measures. Rule 3 gives the label of the weakest part.
2. **In the wide reading (any generalization of the scheme that proves the theorem of David and Semmes) the decisive facts are not new.** The preprint of 2026 (sheet N046) has the same four steps: large oscillation is rare, by the Bessel inequality of Jaye and Nazarov; flat balls by touching points; persistence of flatness by compactness; counting and the bilateral weak geometric lemma. The project's own reading of it says: "No classification of reflectionless measures is used except inside an n-plane" (`deep_check_N046_A.md`). So "the classification is not needed" was known in substance. (F1) is an argument of Vihtila and of Nazarov, Tolsa and Volberg. For (F2) the sheet itself names the preprint: its results imply the weaker form "flat at infinity implies flat", and the mechanism of the proof is the same. The hostile auditor calls the difference "real but small".
3. The label "solved by this project" would therefore need a reading between the two: the proof must pass through reflectionless measures, but not through their classification. This reading fits the result; I do not find it in the source.

If the wide reading were chosen, the *literature* status would have to change from STILL OPEN to SOLVED (preprint), and the disk would again not be green for this project.

## 3. The strongest objection against my vote
The sentence asks for a generalization of a *proof*, and Theorem S is one, for all 1 <= n < d, stated in terms of reflectionless measures, with the consequence that the authors name. Their model supports this: Mattila and Preiss did not describe the symmetric measures either. Mattila writes in his survey (arXiv:2112.00540, Section 11.3): "We could not say very much about them, except that the AD-m-regular symmetric measures are flat." I take this seriously. But the same sentence contains the classification in the AD-regular case, and N051 is about AD-regular measures only. So the exact analogue is again the classification.

## 4. Earlier votes
No file `catalog/recheck/panel_*.md` mentions N051 (searched after my first opinion). The reverse audit of 22 December (`reverse_audit_1.md`) names as the missing statement "Flatness for 2 ≤ n ≤ d−2; first case n = 2, d = 4". The new result does not remove this reason; the sheet says so itself: "The classification itself is not touched by Theorem S".

## 5. Status sentence that I would print
"partial --- The proof scheme of [JN14] works for all integers 1 <= n < d with two weaker properties of the reflectionless measures in place of their classification; this gives another proof of a known theorem. The classification, from which the authors wanted to derive the theorem, is proved for n = d-1 and for several classes of measures if 2 <= n <= d-2; in general it is open there."

The present header (version "partial") says this already.

## 6. What is missing for green
For all 2 <= n <= d-2: every n-AD-regular reflectionless measure is flat. By Theorem B of the sheet it is enough that every such measure is close to an n-plane at *one sequence of scales tending to infinity around one fixed point*; (F1) gives flat balls everywhere, but their centres may move. The first open pair is n = 2, d = 4. One measure that is not flat would settle the matter in the other direction.

## 7. Remarks for the integrator
- Please add the quotation of Section 1 (arXiv:1309.6661, p. 3) to the sheet, next to the verbatim statement. The sheet N052 quotes the sentence before it, but not this one (and gives p. 4 for it; it is p. 3).
- Theorem S deserves its place on the sheet: it shows that less than the classification is needed. I did not check the proofs again and noticed no error.
- Not opened: the preprint of 2026 itself (its site refused the download; I used the summary on the sheet N046 and passages of the two project readings), the paper of Mattila and Preiss (only Mattila's survey), the monograph of David and Semmes. The reports of D and F were not opened.
