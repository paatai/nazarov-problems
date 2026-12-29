Curated by Paata Ivanisvili

# Status panel of 29 December 2026, reader 11: N019 and N028

29 December 2026, PT. Started 11:41, final 12:11. Rules: `RULES_PANEL_10.md`. I have not worked on these problems before. The files `panel_10.md` and `panel_12.md` were not opened.

| Problem | Vote | Confidence | Reason in one sentence |
|---|---|---|---|
| N019 | **GREEN solved** | about 2/3 | General, also purely singular measures can be bumped, the strength of the bump is known exactly, and it is proved what no bump can do; I can name no precise statement asked by the source that is undecided. |
| N028 | **STAYS HALF** | about 3/4 | The source asks "how much" for m-linear weighted inequalities; if all functions carry weights, as in its own theorem, we have only two different powers. |

*Test used for both.* An open-ended question can be answered. So I looked for a precise statement, inside the case that the source names, that is still undecided. For N019 I found none, for N028 I found one.

*Read.* The sources (arXiv:1202.2406v3, Sections 1 and 5; arXiv:1508.05639, Sections 7, 13, 14, 17); both sheets; `targets/bumps-no-exact/` (`AUDIT.md`, `constructor_A_v2.md`, `audit_hostile_A.md`); `targets/sparse-information-loss-4/` (`AUDIT.md`, `constructor_A.md`). After a first opinion: panel reports 1–3 and 7–9, the last note of `targets/bumps-for-measures/AUDIT.md`, `forward_audit_1.md`. The sheet of N019 was revised while I worked (version of 11:58); I read both versions, and the new one does not change my vote. The quotations on both sheets agree with the sources. I noticed no error in a proof.

---

## N019: GREEN solved

**What is asked.** An open-ended question with a named case (Section 5.2): "µ and ν can be general measures, not necessarily absolutely continuous, they even can be purely singular. So the question arises, 'how one can bump general measures?' The approach with Orlicz spaces, or any other function spaces works only for absolutely continuous measures." Section 1 says what a bump is for: it is "a natural way to get a sufficient condition" for all Calderón–Zygmund operators, by quantities that are stronger than the averages. Necessity is not part of it: to find "a necessary and sufficient condition" is, in Section 1, "the original (still open) question", and the bump condition is called "a rather rough one". Section 5.2 writes the setting in L^p; elsewhere the authors "only deal with the case p = 2".

**Do the results answer it?** Yes, in the named case.
1. *How.* By a function of the average μ(Q)/|Q|, which every measure has. If ⟨μ⟩_Q⟨ν⟩_Q(1+|log⟨μ⟩_Q|+|log⟨ν⟩_Q|)^(1+ε) is bounded, all T_μ are bounded from L²(μ) to L²(ν), for all locally finite measures; for ε = 0 this is false. A second condition of this kind contains the Orlicz bumps (1.4), (1.5) of the source.
2. *How strong, for all 1 < p < ∞.* It is known exactly which nondecreasing functions θ ≥ 1 of the larger average can be used. For p = 2 they are those with ∫_1^∞ dt/(tθ(t)) < ∞, which is (1.4) for Φ(t) = tθ(t). This point has no formal blind reconstruction; for p = 2 `forward_audit_1.md` has a second proof, written from the statement, which I followed line by line without finding a gap.
3. *What is impossible (new, p = 2).* No bump, and no family of bumps whose conditions are all required, is necessary and sufficient (Theorems 1, 1′, 5). Every sufficient condition forces ⟨μ⟩_Q⟨ν⟩_Q → 0 at almost every point of the singular parts (Theorem 2). A sufficient bump that is homogeneous, monotone and invariant like the Orlicz norms, and bounded by the supremum norm on bounded densities, is infinite for point masses and, if it is local, for a Cantor measure (Theorem 3).

**Earlier reasons for "partial".**

| Reason | Removed? |
|---|---|
| Panel 7: "singular pairs whose A₂ product stays bounded from below are not reached"; missing: a condition that "admits singular pairs whose A₂ product does not tend to 0; or a proof that there is none." Panel 8, open: "a bump for singular measures that also admits pairs for which ⟨μ⟩_Q⟨ν⟩_Q does not tend to 0 at the singular part." | **Yes.** Theorem 2 is the proof that there is none: for such pairs not all T_μ are bounded. |
| Sheet before today's revision: is there a bump that is "sufficient and necessary"? "We know neither such a bump nor a proof that there is none." | **Yes.** There is none (Theorem 1), also for weights (Theorem 1′). |
| Panel 9: "not evidently the replacement for Orlicz norms that the authors ask for"; missing: "a bump for singular pairs that is more than a function of averages or side lengths and reduces to the Orlicz bumps for densities, or a reason why there is none." | **Yes**, in the only precise sense that I see: by Theorem 3 no bump with the properties of the Orlicz norms is finite for all singular measures. (That it is infinite for every single one is not claimed.) |
| Panel 9: the norm of T_μ and the Orlicz bumps "do not change under (μ,ν) → (λμ, ν/λ), the constant of this condition does." | **Yes.** As the norm of T_μ is invariant, one may take the infimum of the constant over λ > 0 (my remark). |
| Panels 7, 8, 9: the restatement "is not demanding", it "is satisfied by a trivial bump, a function of the side length". | True, but I vote on the source, not on the restatement. The trivial bump shows that the printed question has an easy literal answer, not that a part is missing. |
| Panel 7: "The bump by the averages is due to Rahm and Spencer (2018)." | **No.** It stays, as a credit. T_μ for singular measures, item 2 and item 3 are not in the papers quoted. |
| Panel 7: "The source fixes no notion of bump … There is no definite answer." The revised sheet repeats this: missing is "a definition of the bump for singular measures that the source has in mind". | The first half stays true, but a definition is not a missing result: items 1 and 2 have every property that the source names, and Theorems 1 and 2 hold for every functional β_Q(σ) ≥ ⟨σ⟩_Q, whatever definition one prefers. |

One sentence of the sheet stays open: whether there is "a natural condition that involves one cube at a time and is weaker than those above". This is not a precise statement, and the source does not ask it. I have no new reason for "half".

**Status sentence.** "Solved in the sense of the source (an open-ended question): general measures, also purely singular ones, can be bumped by a function of their averages. If ⟨μ⟩_Q⟨ν⟩_Q(1+|log⟨μ⟩_Q|+|log⟨ν⟩_Q|)^(1+ε) is bounded for some ε > 0, then all T_μ: L²(μ) → L²(ν) are bounded; for ε = 0 this is false; a second condition of this kind contains the Orlicz bumps of the source. No condition with one bump for each measure, computed cube by cube, and no family of such conditions, all of them required, is sufficient and also necessary, and every sufficient condition forces ⟨μ⟩_Q⟨ν⟩_Q → 0 at almost every point of the singular parts. (For sparse operators bumps by the averages were known: Rahm and Spencer, Lerner, Rahm.)"

**Before the disk changes.** (i) "Missing: a definition" has to become a remark on the reading. (ii) The words "open-ended question", the credits, and the sentence that the main theorem is "by the standards of the subject … a corollary of the papers quoted" must stay visible. (iii) Say what is not claimed: a "natural" weaker condition, and criteria for one operator (N017). (iv) Keep the mark on the exact condition for θ, or have it reconstructed.

**Strongest objection.** What was asked was nearly known, and what is new was not asked. The positive answer is a short combination of known results, and Rahm (2023) already says of his bumps for sparse operators that they "apply to general measures". Theorems 1–3 answer questions posed by earlier panels and by the sheet, not by the authors. The hostile auditor writes: "The question of the source is open-ended and is not settled by this." Whether the authors would call a function of the averages the right bump is a matter of taste. My reply: this concerns the weight of the result and the words "by this project"; it names no missing part. Who finds it decisive should vote for "solved by corollary of the literature", not for "half".

---

## N028: STAYS HALF

**What is asked.** An open-ended question about an amount (Section 14): in "the theory of weighted norm inequalities for Calderón-Zygmund operators" one can "just consider sparse operators A_{S,m} instead. How much information will be lost on this way? This question is still awaiting its answer because the fit is pretty tight but not perfectly tight." The authors make this replacement, for every m, in Theorem 17.1: m-linear operators from L^{p_1}(v_1)×…×L^{p_m}(v_m) to L^p(v), v = ∏v_i^{p/p_i}. All functions carry weights there, and also in (14.1). They "prefer to abstain from discussing this issue" and start with "the simplest linear one-weight problem", for A_{S,1} alone. The restatement on the sheet asks for less than the source: *which* properties are lost, not *how much*.

**Do the results answer it?**

| Case | Result | Complete? |
|---|---|---|
| all operators together, every m, all weights | nothing is lost (known in substance) | yes, but this cannot be what "not perfectly tight" means |
| linear, two weights, T1 = T*1 = 0 | the loss can be infinite; its order is known | yes |
| linear, one weight | one logarithm against this class; exact powers for finite families of real-analytic kernels | yes, up to refinements |
| m-linear, two functions without weight | nothing is lost, already against one operator | yes |
| m = 2, one function without weight | (log[w])^(1/2) against R_1^(1), R_1^(2), sharp for n ≥ 2, p = 2 | yes, for these two operators |
| m-linear, the same weight on all functions | against the R_1^(i), n ≥ 2: at least [w]^(1/((m+1)p−1)), at most (log[w])^(1/2)[w]^(1/(mp−1)); against all components R_j^(i): no lower bound | **no** |
| m-linear, different weights on all functions | against single operators or finite families: no statement | **no** |

The last two lines are the case of the source's own theorem. By rule 3 the weakest part gives the label.

**Earlier reasons for "partial".**

| Reason | Removed? |
|---|---|
| Panel 3: "every result that measures a loss is for m = 1, while the sentence of the source is about the operators A_(S,m)". | **Yes.** |
| Panel 3, missing: "for m ≥ 2 and the inequality (14.1) of the source, decide whether the sparse forms can be worse than one fixed m-linear operator, or than all normalized ones with cancellation, and by which power of the characteristic." | "Whether": **yes**, they can. "By which power": **no**, if all functions carry weights. This is my reason. |
| Panel 1: "the versions for single operators and for operators with cancellation are proved for linear operators only, while the source speaks of m-linear ones". Panel 2 (i): "the comparison for m-linear operators, m ≥ 2". | **In part**, by the m-linear theorem (item 5), but not for the last two lines of the table. |
| Panel 1: "no agreed statement would end the question." | True, but open-endedness alone is no reason. |
| Panel 2 (ii): "a description of the pairs of weights for which all operators with T1 = T*1 = 0 are bounded"; (iii) kernels that "vanish together on a set of directions of positive measure"; (iv) "matrix weights". | **No**, but I do not count them: (ii) and (iii) are refinements, (iv) is not in the source. |

**What is missing, precisely.** Let p = 2, w ∈ A_{2m}, norms from L^{2m}(w)×…×L^{2m}(w) to L²(w). For a family F of components R_j^(i) let γ_F(m) be the infimum of the γ for which ‖A_{S,m}‖ ≤ C[w]^γ max_{T∈F}‖T‖, with C independent of w ∈ A_{2m} and of the Λ-Carleson family S.
- (M1) *F = {R_1^(1), …, R_1^(m)}, n ≥ 2, m ≥ 2: γ_F(m) = 1/(2m+1).* True or false? Known: 1/(2m+1) ≤ γ_F(m) ≤ 1/(2m−1), so for m = 2 between 1/5 and 1/3.
- (M2) *F = all components R_j^(i), m ≥ 2: is γ_F(m) > 0, and what is it?* The sheet has only the upper bound 1/(2m−1).

With the exponent of one of these families for all m I would vote green; different weights could then stay on the list of open points.

*Remark on (M2) (mine, a sketch that nobody has checked; not used for the vote).* The example for the Hilbert transform on the sheet seems to extend to all m on the line and to all components together: R^(i)(σ,…,σ) is the same function for all i, so w can have its peaks at common zeros. I get [w]_{A_{2m}} ≈ N^(2m), ‖R^(i)‖ ≲ N^m, ‖A_{S,m}‖ ≳ N^(m+1/2), that is, γ_F(m) ≥ 1/(4m) for n = 1; for m = 1 this is the exact exponent.

**Status sentence.** "Partial (open-ended question). Against all Calderón–Zygmund operators together nothing is lost, for every m (known in substance). For linear operators the loss is measured: for two weights it can be infinite against all operators with T1 = T*1 = 0; for one weight it is one logarithm of [w]_{A_2} against these operators, and an exact power against finite families of real-analytic homogeneous kernels ([w]_{A_2}^(1/4) for the Hilbert transform). For m-linear operators nothing is lost if two functions carry no weight. Open: how much is lost if all functions carry weights, as in the m-linear theorem of the source; for one common weight, p = 2, and the components R_1^(i), n ≥ 2, the exponent is between 1/(2m+1) and 1/(2m−1)."

**Strongest objection.** The problem that the authors take up first is "the simplest linear one-weight problem", and there the loss is now known exactly. For m-linear operators it is known which inequalities lose something, and a gap between two powers is a refinement; panel 2 said already that "most of the missing items are refinements that we chose ourselves", and I accept N019, which is no less open-ended. My reply: the question is "how much", and we did not choose the case, it is that of Theorem 17.1. There the answer is known for all operators together (nothing is lost), but for no single operator and no finite family.
