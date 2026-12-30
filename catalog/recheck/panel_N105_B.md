Curated by Paata Ivanisvili

# Panel, member B: N105 (Bobkov and Nazarov 2007, transference plans)

29 December 2026. Started 18:18 PT, finished 18:32 PT. I wrote my first opinion at 18:22 PT, before I read panels 1 to 3. I did not open the reports of members A and C.

## Vote: GREEN solved (as printed; the answer is yes). About 70 to 30.

**Status sentence.** "Solved as printed; the answer is yes. In dimension one, the case that the source names, the increasing map gives the sharp inequality (1.5) without localization or rearrangement (new). For every n ≥ 2 Monge's map for the cost |x−y| gives it; its transport rays are Klartag's needles, so this proof is also a localization argument, and the reduction to dimension one was known. A stronger question stays open for n ≥ 2: a proof by a plan that does not pass through needles."

The words on needles must stand next to the label. Without them I would vote half.

## What the source asks

A remark on a method, in the form of a yes/no question ("not known whether"): do suitable plans exist, for all n; one case is named, n = 1. I read the printed text (pp. 54–78, author's page) and its references [1–2] (Bobkov 2003, 2007). The memo quotes exactly. The next sentence of the source is not on the sheet: "The localization approach, originating in the bisection method of L. E. Payne and H. F. Weinberger [16] and developed in [9, 14, 11], has proved to be a powerful tool". Bobkov (2003) asks whether "the argument based on the transference plans can appropriately be modified to reach the sharp forms" (Remark 2.3) and allows "many other measure preserving maps" (Remark 2.2).

## Reasons

1. **The named case.** For n = 1 the answer is yes, and the contrast with localization is no issue there: dimension one has no localization, and the rearrangement of the source is not used either. (The estimates use further increasing maps, from ν_κ. The argument of [1–2] itself cannot give the sharp form, since it uses the density on whole segments only; but the source asks for "suitable transference plans", in the plural, and Bobkov 2003 for a modified argument.)
2. **n ≥ 2, the words.** "Suitable transference plans" excludes no plan. Monge's map is a plan between the same two measures as in [1–2], μ_C and μ, and A enters only through its density along the segments [x,T(x)] (there the whole segments, here all their initial pieces). The tools are those of transport: the potential of the plan, Klartag's theorem on its rays, the same map on each ray, and increasing maps from ν_κ. The Lovász–Simonovits lemma and the rearrangement, which the source uses "instead", do not occur.
3. **n ≥ 2, the usage of the field (new evidence; not in the earlier panels).** Villani's book asks the same kind of question about a sharp inequality that was already known: "Find a direct transport argument to prove …" (Open Problem 22.44; in the 2006 preprint 22.41). Cavalletti and Mondino (Geom. Topol. 21 (2017), 603–645; arXiv:1505.02061, p. 5) use L¹ needles and a known inequality in dimension one, and write that this "can be seen as an answer", since the proof is "essentially optimal transport based". Villani himself writes that their technique solves "cinq ou six problèmes ouverts" of his book (Séminaire Bourbaki 1127, 2017, p. 2; similarly p. 42; he does not list them). So L¹ needles are accepted as a transport proof, also by the author of such questions. In N105 even the step in dimension one is by transport.
4. **"Without needles" is our condition, not that of the source** (rule 2). Where a source excludes a route, it says so; compare N058, "without going through (iv)".

My vote does not rest on the phrase "the information of one plan suffices". For closed sets A this is trivial for the plan μ_C ⊗ μ, by (1.5) itself. What counts is how the proof works.

## The earlier reasons for "partial"

| Reason | Do the new results remove it? |
|---|---|
| "this is localization, the method that the source names as the alternative" (panel 1); "the source offers exactly this method as the alternative" (2); "the source sets transference plans against it" (3) | For plans yes: every plan that suffices for closed sets A carries needles, possibly crossing (Theorem 13.1; see also 13.4). For proofs no: Theorem 13.1 is a duality and holds for every true bound. I set this reason aside because of points 2 to 4, not because of Section 13 |
| "The route is known in substance" (2; similarly 3) | No, but this is a matter of credit. Klartag and Tsuji have no transport proof in dimension one, and that was the gap |
| "our own final paper says that the needle route 'is not a proof by a transference plan'" (1, 2) | Yes. The sentence was in version 3; versions 4 and 5 do not have it. It was our text in any case |
| "For the Knothe and the Brenier map the same information is not enough" (3) | Still true, but no reason: the question asks for some suitable plan |

## The strongest objection against my vote

The source opposes the two methods ("Instead, here we apply …"); Villani's problem has no such contrast. For this very inequality the literature files L¹ needles under localization: Klartag calls the needle proof "a direct generalization … of the proofs in" Bobkov–Nazarov and Fradelizi (memoir, p. 66), and Tsuji (2021, pp. 2–3) writes that Klartag's method "corresponds to the localization by Lovász and Simonovits", which Bobkov and Nazarov used. Whoever reads the question as "without localization" must vote half; the three earlier readers and the auditors of `dilation-needle-plan` and `dilation-needles-forced` came down on that side. Moreover, everything that decides my vote was true on 22 December; I agree with the auditor of Section 13 that it does not change the status by itself. A green disk now would be a change of reading, not of mathematics, and the log should say so.

## If the disk stays half: what is missing

For n ≥ 2, a proof of (1.5) by a plan that does not cut μ along its rays: for example Theorem 1.7(b) without needles, or the Knothe or the Brenier map with more information on A. The addition "or a theorem that excludes such a proof" should be dropped: its only precise versions are settled by Theorems 13.1 and 13.4.

## If the disk turns

On the sheet, delete "We therefore count this as a partial result", call the open point a stronger question, and add the source's sentence on "the localization approach". The paper can stay as it is.

I noticed no error (I followed the proofs of Theorems 1.2 and 1.7).
