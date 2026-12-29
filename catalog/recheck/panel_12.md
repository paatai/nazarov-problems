Curated by Paata Ivanisvili

# Status panel, reader 12: N019 and N028

Tuesday 29 December 2026, PT. Start 11:42, end 12:08. Rules: `RULES_PANEL_10.md`. The other reports of this panel were not opened; no file but this one was written.

*Read.* N019: arXiv:1202.2406v3 (abstract, Sections 1 and 5); the sheet; `targets/bumps-no-exact/` (`AUDIT.md`, `constructor_A_v2.md`, `audit_hostile_A.md`); `targets/bumps-for-measures/AUDIT.md`; the paper on bumps, Sections 1, 7, 8; panels 7, 8, 9; for the credits parts of arXiv:1609.08214, 2008.05866, 2101.02123, 1408.0385. N028: arXiv:1508.05639 (Sections 13, 14, 17); the sheet; `targets/sparse-information-loss-4/AUDIT.md`; panels 1, 2, 3.
*Proofs* were not checked again, with two exceptions: I read the proofs of Theorems 1–3 in `constructor_A_v2.md`, and for p = 2 I derived again that the condition on the averages is sufficient. No error found in them. "Own remark" marks small additions of mine; nobody has audited them, and no vote depends on them.

| Problem | The source has | Vote | Certainty |
|---|---|---|---|
| N019 | an open-ended question ("how") with a named case: arbitrary, even purely singular measures | **GREEN, solved** | about 65 % |
| N028 | an open-ended question ("how much") about the operators A_{S,m}, all m | **STAYS HALF** | about 85 % |

---

## N019: GREEN, solved

**1. The question.** Section 5.2, p. 22, the last lines of the paper: "µ and ν can be general measures, not necessarily absolutely continuous, they even can be purely singular. So the question arises, "how one can bump general measures?" The approach with Orlicz spaces, or any other function spaces works only for absolutely continuous measures." An open-ended "how"; the named case is arbitrary measures. Section 1 says what a bump is for: A₂ is not sufficient, and "a natural way to get a sufficient condition is to replace the L¹ norms of v and w in (1.3) […] by some stronger Orlicz norms". So the authors ask for a number larger than the average ⟨μ⟩_Q = μ(Q)/|Q|, defined for every measure, with which the condition on single cubes is sufficient for all Calderón–Zygmund operators. The model is (1.5) with ∫^∞dx/Φ(x) < ∞, (1.4). They ask neither for a necessary condition nor for invariance.

**2. What is answered.**
- *How one can bump* (sheet, theorem and supplement). Let θ ≥ 1 be nondecreasing. The condition sup_Q⟨μ⟩_Q⟨ν⟩_Qθ(max{⟨μ⟩_Q,⟨ν⟩_Q}) < ∞ makes all T_μ: L²(μ) → L²(ν) bounded, for all pairs of measures, if and only if ∫^∞dt/(tθ(t)) < ∞. There is a version for 1 < p < ∞, and a variant that contains the Orlicz bumps. *Own remark:* for Φ(t) = tθ(t) this is the theorem of the source with the number Φ(⟨μ⟩_Q) in place of the Orlicz norm, and the condition on Φ is exactly (1.4). Proof: let a = ⟨μ⟩_Q, b = ⟨ν⟩_Q. Then abθ(max{a,b}) ≤ Φ(a)Φ(b). Conversely, abθ(max{a,b}) ≤ B gives min{a,b} ≤ √B and Φ(a)Φ(b) ≤ Bθ(√B).
- *What no bump can do* (new). Theorems 1, 1′: no condition sup_Qβ_Q(μ)γ_Q(ν) < ∞ with bumps β, γ, and no family of them (all required), is necessary and sufficient, neither for measures nor for weights; so the Orlicz bumps are not exact either. Theorem 2: every sufficient condition forces ⟨μ⟩_Q⟨ν⟩_Q → 0 at almost all points of the singular parts. Theorem 3: a sufficient bump that is bounded by the supremum on bounded densities and has the invariances of the Orlicz norms is infinite for point masses and for a self-similar Cantor measure.

For weights the bump by averages is due to Rahm–Spencer (2018) and Lerner (2022); Rahm (2023) has general measures, but sparse operators and p < q. None of these papers treats T_μ for singular measures, so in the named case the answer is new as far as known, and the disk would be green and not yellow.

**3. The reasons of the earlier panels.**

| Reason | Removed? |
|---|---|
| Panel 7, missing: a condition that "admits singular pairs whose A₂ product does not tend to 0; or a proof that there is none." Panel 8: "Open: a bump for singular measures that also admits pairs for which ⟨μ⟩_Q⟨ν⟩_Q does not tend to 0 at the singular part." | **Yes.** Theorem 2 is the proof that there is none. For the Cantor measure with point masses in its gaps not all T_μ are bounded. |
| Panel 9: the constant changes under (μ,ν) → (λμ, ν/λ), so the condition is "not evidently the replacement for Orlicz norms that the authors ask for". Missing: a bump "that is more than a function of averages or side lengths and reduces to the Orlicz bumps for densities, or a reason why there is none." | **Yes, in substance.** The reason is Theorem 3, for the measures named there. *Own remark:* the condition can be made invariant. Since ‖T_{λμ}‖_{L²(λμ)→L²(sν)} = (λs)^{1/2}‖T_μ‖_{L²(μ)→L²(ν)}, the theorem gives ‖T_μ‖² ≤ C·inf_{λ,s>0} sup_Q⟨μ⟩_Q⟨ν⟩_Q(1+\|log λ⟨μ⟩_Q\|+\|log s⟨ν⟩_Q\|)^{1+ε}, and this number behaves under multiples and dilations like the square of the norm. |
| Decision of 22 December (`bumps-for-measures/AUDIT.md`), missing: an exact bump, "or a proof that there is none." | **Yes,** Theorems 1 and 1′. |
| Panels 7 and 9: the restatement is "not demanding"; a bump by the side length satisfies it. | Still true. It speaks against the restatement, not against the answer to the source, and I do not use the restatement. |
| Panel 7: "The bump by the averages is due to Rahm and Spencer (2018)." | **No,** but this is a matter of credit, and it has to be printed. |
| Panel 7: "The source fixes no notion of bump […] There is no definite answer". | That a question is open-ended is not a reason by itself. |

**4. Status sentence.** "Solved (open-ended question): general measures can be bumped by their averages. Let Φ(t) = tθ(t) with a nondecreasing θ ≥ 1, and replace the Orlicz norm on Q by Φ(μ(Q)/|Q|). Then sup_QΦ(μ(Q)/|Q|)Φ(ν(Q)/|Q|) < ∞ implies that all T_μ: L²(μ) → L²(ν) are bounded, for all pairs of measures, if and only if ∫^∞dt/Φ(t) < ∞, the condition of the source; a variant contains the Orlicz bumps. No condition of this type is necessary and sufficient, and each sufficient one forces ⟨μ⟩_Q⟨ν⟩_Q → 0 at almost all points of the singular parts. For weights the sufficiency of such bumps is due to Rahm–Spencer and Lerner; new are the singular measures, the exact condition on Φ and the two limits." (The form with Φ uses the two-line remark in 2. Without it, print the condition with θ from the sheet.)

**5. Strongest objection against my vote.** The printed sentence has no test of success. The positive half is the one of 22 December, when three readers voted "partial"; the audit record calls its main theorem "by the standards of the subject a corollary". What was added is negative, and the hostile audit says: "The question of the source is open-ended and is not settled by this." Somebody who wants a bump that sees the structure of the measure, as an Orlicz norm sees the distribution of a density, will call Φ(⟨μ⟩_Q) a sufficient condition and not the notion that he was looking for.
*Reply.* This asks for modest words, not for a half disk. I looked for a precise statement that a "half" vote could name, and found none that is open: an exact bump does not exist (Theorem 1), critical pairs cannot be admitted (Theorem 2), and for self-similar measures a bump with all invariances does not exist (Theorem 3). For other singular measures the last wish is empty. *Own remark:* let μ₀ be a Cantor measure without similar pieces (gaps of generic lengths); carry the bump by averages from μ₀ to its images under multiples, translations and dilations, take Orlicz norms for densities and ∞ for all other measures. This bump is sufficient, has all the invariances, is finite for μ₀, and is of no use. What remains is taste.

**6. Before the disk is changed.** (i) Rewrite the header of the sheet ("so no theorem settles the question as it stands", "Missing") and the subsection "What is missing" with Theorems 1–3. (ii) Print the words "open-ended question" and the credits. (iii) For the exact condition on θ there is a second proof written from the statement if p = 2 (`forward_audit_1.md`, appendix), but no blind reconstruction if p ≠ 2; the sheet must say so. My vote needs only the case θ(t) = (1+log⁺t)^{1+ε}, sufficient for ε > 0 and not for ε = 0; this case has a blind reconstruction, in the equivalent form with 1+|log⟨μ⟩_Q|+|log⟨ν⟩_Q|. (iv) Do not print that this is the right notion, or that no invariant bump exists for singular measures.

---

## N028: STAYS HALF

**1. The question.** Section 14, p. 42, directly after Theorem 13.2 on "any m-linear Calderón-Zygmund operator": "when building the theory of weighted norm inequalities for Calderón-Zygmund operators, we can (at least, as a first approximation) forget about the Calderón-Zygmund theory altogether and just consider sparse operators A_{S,m} instead. How much information will be lost on this way? This question is still awaiting its answer because the fit is pretty tight but not perfectly tight." An open-ended "how much". The text fixes two things. (a) All m are meant: the section is called "Elementary weighted theory of sparse multilinear forms", (14.1) has m weights, and the goal, Theorem 17.1, is a bound for m-linear operators from L^{p₁}(v₁)×…×L^{p_m}(v_m) to L^p(v), v = ∏v_i^{p/p_i}. There every function carries a weight. (b) The authors believe that something is lost. So "nothing, for all operators together" is a part of the answer and not the whole.

**2. What is answered.**

| Case | Largest loss | Complete? |
|---|---|---|
| all operators together, all m, all weights | none (known in substance) | yes |
| m = 1, two weights, operators with T1 = T*1 = 0 (similarly m ≥ 2, one weighted function) | infinite | yes |
| m = 1, one weight, the same class | exactly one logarithm of [w] | yes |
| m = 1, one weight, finite families of smooth homogeneous kernels | exact power of [w] if the common zeros have measure zero (p = 2: 1/4, 1/3 or 1/2) | nearly |
| m ≥ 3, two functions without weight, exponents > 1 | none, already for one operator | yes |
| m = 2, one function without weight, against R_1^{(1)}, R_1^{(2)} | (log[w])^{1/2}, attained for n ≥ 2, p = 2 | for these two operators |
| m ≥ 2, the same weight on all functions, p = 2 | against R_1^{(1)},…,R_1^{(m)}, n ≥ 2: a power of [w]_{A_{2m}}, exponent between 1/(2m+1) and 1/(2m−1). Against all components R_j^{(i)} together, and for n = 1: only the upper bound; it is not known whether anything is lost | **no** |
| m ≥ 2, different weights (Theorem 17.1 of the source) | only the first line | **no** |

The last two lines are the setting of the source for m ≥ 2. The label is that of the weakest part.

**3. The reasons of the earlier panels.**

| Reason | Removed? |
|---|---|
| Panel 3: "But every result that measures a loss is for m = 1, while the sentence of the source is about the operators A_(S,m)." | **Yes,** by item (5) of the sheet. |
| Panel 3, missing: for m ≥ 2 "decide whether the sparse forms can be worse than one fixed m-linear operator, or than all normalized ones with cancellation, and by which power of the characteristic." | **In part.** "Whether" is decided for one fixed operator: no with two functions without weight, yes with the same weight on all functions. For cancellation it is decided for two weights only. "By which power" is **not** decided if all functions carry weights. |
| Panel 2, (i): "the comparison for m-linear operators, m ≥ 2, although the passage is about the m-linear sparse operators". Panel 1: single operators and cancellation "are proved for linear operators only, while the source speaks of m-linear ones". | **In part,** as in the line above. |
| Panel 1: "no agreed statement would end the question." | Not a reason by itself. |
| Panel 2, (ii) good pairs of weights for all operators with cancellation, (iii) kernels with many common zeros, (iv) matrix weights | Open, but the source does not ask for them. I do not use them. |

So my vote rests on an old reason that is still there, not on a new one.

**4. Status sentence.** "Partial (open-ended question). For all m-linear Calderón–Zygmund operators together nothing is lost (known in substance). For linear operators the loss is measured: against the operators with T1 = T*1 = 0 it is infinite for some pairs of weights and one logarithm of the characteristic for one weight; against one operator or a finite family with smooth homogeneous kernels it is an exact power of the characteristic, if the common zeros of the kernels have measure zero (p = 2: 1/4 for the Hilbert transform, 1/2 for one Riesz transform in dimension n ≥ 2). For m-linear operators nothing is lost if two functions carry no weight. Open: the size of the loss for m ≥ 2 if all functions carry weights, the setting of Section 17 of the source; for one weight, p = 2, n ≥ 2 and R_1^{(1)},…,R_1^{(m)} the best exponent is between 1/(2m+1) and 1/(2m−1)."

**5. Strongest objection against my vote.** At this place the source has already given up the single operator. It wants inequalities for all Calderón–Zygmund operators, and for them the answer "nothing" is complete, for all m and all weights. For linear operators, with which the authors continue ("the simplest linear one-weight problem"), exact sizes are known. What I call missing is an exponent in a comparison with Riesz transforms that this project has chosen, and with this standard there will always be a further family.
*Reply.* The authors say themselves that the fit is "not perfectly tight", so they have finer information in mind than bounds for the whole class. For m ≥ 2 and their own weights it is not even known whether the m-linear Riesz transforms together, the standard test operators, lose anything. This is one definite statement, not a wish for a further family.

**6. What is missing, precisely.**
- **(M1) One weight.** Let m ≥ 2, w ∈ A_{2m}, all norms from L^{2m}(w)×…×L^{2m}(w) to L²(w). Let N_s(w) be the supremum of ‖A_{S,m}‖ over all 2-Carleson families S, and N_R(w) the largest norm of the components R_j^{(i)}, 1 ≤ i ≤ m, 1 ≤ j ≤ n, of the m-linear Riesz transforms. *Prove or refute:* N_s(w) ≤ C(n,m)N_R(w) for all w. If this is false, find the infimum of the γ for which N_s(w) ≤ C[w]_{A_{2m}}^γN_R(w) for all w. For R_1^{(1)},…,R_1^{(m)} alone and n ≥ 2, *prove or refute* that this infimum is 1/(2m+1).
- **(M2) Different weights.** The same for the norms from L^{p₁}(v₁)×…×L^{p_m}(v_m) to L^p(v), v = ∏v_i^{p/p_i}, with the characteristic of Theorem 17.1 of the source.

If (M1) and (M2) are settled, I would vote GREEN, although (ii)–(iv) of panel 2 stay open.

---

**Two corrections, whatever the votes.** (1) Sheet N028, header, item (5): "If all functions carry the same weight, a power is lost." This is proved only for families of kernels with a common zero (u,…,u), for instance R_1^{(1)},…,R_1^{(m)} and n ≥ 2 (part (c) of the theorem); the hypothesis must be added. (2) Index, N019: "a necessary and sufficient bump is not known" is out of date; by Theorem 1 there is none.
