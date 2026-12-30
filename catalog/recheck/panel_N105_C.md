Curated by Paata Ivanisvili

# Panel, member C: N105 (Bobkov and Nazarov 2007, sharp dilation-type inequalities by transference plans)

29 December 2026, 18:30 PST. I took no part in any proof or check and did not open files of members A and B. My first opinion (18:22, before I opened the earlier votes) was the same as the final one.

**Vote: GREEN, solved (the answer is yes).** A close call, about 65 to 35. The sentence on localization must stand next to the label.

**Status sentence.** "Solved: yes. In dimension one, the case that the source names, the increasing map from μ_C to μ gives the sharp inequality (1.5), without localization; this is new. In every dimension n ≥ 2 Monge's map for the cost |x−y| gives it. There the proof works on each transport ray separately, so it is also a localization argument, and the reduction to these rays is Klartag's. For the Knothe map and the Brenier map the same information on A does not suffice. Not asked in print, and open: a proof for n ≥ 2 that does not split μ into measures on segments."

**What the source asks** (published text, p. 56 in full; also its references [1–2], Bobkov 2003 and 2007): a remark with a yes/no question about a method. Can suitable transference plans give the sharp inequality, "even in dimension one"?

## Reasons

1. **The named case is settled, without localization.** The passage names one case, dimension one. Theorem 1.2 answers it with one plan; no rearrangement of μ is used either. The three earlier readers agree. Bobkov saw a difficulty there himself: all proofs reduce (1.5) to dimension one by localization, "although the one dimensional case appears to be rather delicate" (Bobkov and Melbourne 2016, p. 61).
2. **For n ≥ 2 the printed sentence has the answer yes.** It leaves the plan open ("suitable"). In 2003 Bobkov noted that his argument works with "many other measure preserving maps" and did not know whether it "can appropriately be modified" to be sharp. Monge's map is fixed by μ and C, and Corollary 1.8 gives (1.5) in the full range of Theorem 1.1 of the source.
3. **"Instead" covers two steps, and plans now do both.** The source goes on: "Instead, here we apply the Lovász–Simonovits localization lemma and with some modifications involve the arguments, proposed in [15] for the log-concave case in dimension one." Monge's map replaces the lemma. The increasing map on each ray replaces the one-dimensional argument. Klartag's needles replaced only the lemma; Tsuji still uses the old rearrangement on them (his Remark 4.2).
4. **"Without needles" is our condition.** It is not in the source and not in the restatement on our sheet (which asks for no less than the source), only in our list of open points (rule 2). A source that wants to exclude a route says so: N058 has "without going through (iv)". Our log says of N105: "the question as printed has the answer yes and a stronger reading is open" (28 December). N127 is green as "disproved as printed", although one of its two printed implications is open.

## The earlier votes (22 December, three times "partial")

| Reason for "partial" | Removed by the new results? |
|---|---|
| "this is localization, the method that the source names as the alternative" (reader 1; in substance also 2 and 3) | **No.** Section 13 shows only that every plan whose segments suffice (for closed A) carries needles, possibly crossing. A proof that does not use them is not excluded. I vote differently because the source prints no such condition, not because of Section 13. |
| Our paper says that the needle route "is not a proof by a transference plan" and that n ≥ 2 "remains open" (readers 1, 2) | **Yes.** That was version 3. Since version 4 Section 1.6 says that "in this literal sense" the answer is positive for every n, and Problem 12.1 asks only for a proof that "does not decompose μ into needles". |
| "The route is known in substance (Klartag 2017, Tsuji 2021)" (reader 2; similar 3) | No, but this is a matter of credit. Only the one-dimensional step by a plan was missing, and that step is new. |
| "For the Knothe and the Brenier map the same information is not enough" (reader 3) | No, but the source says "suitable". |
| "The auditor of that target votes for partial" (reader 1); "overclaiming is worse" (reader 2) | Not facts about the question. The second is met by the sentence next to the label. |

## Strongest objection against my vote

The passage sets "the transport approach" against "the localization approach", and experts count needles as the second one. Klartag calls his result a "Localization theorem". Tsuji, writing on this same inequality, separates "triangular maps in mass transport theory" from "the localization method", and says that Klartag's version "corresponds to the localization by Lovász and Simonovits [19] which is used in [6]"; his [6] is our source. So for n ≥ 2 we would hand the authors their own method back.

My answer: the same step is also called "an optimal transportation argument" (Cavalletti, survey of L¹ transport, arXiv:1809.04859, Section 1.2). One proof can be both. The source asks whether plans can do it, not whether they can do it without passing to dimension one.

## If the panel decides "half": what is missing

For n ≥ 2, a proof of (1.5) from a plan from μ_C to μ that does not first split μ into measures on segments. The other half of our list, "a theorem that excludes such a proof", is not yet a definite statement: every proof of (1.5) yields a superposition of needles (Corollary 13.3), so one must first say which proofs count.

## Noticed on the way

- No error found in what I read of the paper (Sections 1, 6–8, 10–12, 13.1–13.4); I did not check the proofs again.
- The quotation on the sheet and in the memo is correct. The next sentence of the source should be added, because it says what the other method is: "The localization approach, originating in the bisection method of L. E. Payne and H. F. Weinberger [16] and developed in [9, 14, 11], has proved to be a powerful tool in numerous applications …".
- If the disk changes, the head of the sheet ("We therefore count this as a partial result"), `problems.yaml` and the paper's `STATUS.md` must change in the same step. No theorem changes.
