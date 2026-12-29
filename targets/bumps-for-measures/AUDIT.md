Curated by Paata Ivanisvili

# AUDIT — target `bumps-for-measures` (problem N019; December 2026, PT)

**Subject.** Nazarov, Reznikov, Treil and Volberg (J. Anal. Math. 121 (2013), arXiv:1202.2406, Section 5.2) ask "how one can bump general measures?". The restatement on the sheet asks for a condition on a pair (μ,ν) that is defined for arbitrary measures, is stronger than A_2, implies the boundedness of T_μ: L²(μ) → L²(ν) (uniform bounds for smooth truncations) for every Calderón–Zygmund operator T, and contains an Orlicz bump condition of the source for absolutely continuous measures.

## Verdict (21 December 2026, 23:15 PT): VERIFIED — N019 is SOLVED in the form of the precise restatement
**Label since 22 December 2026, 15:59 PT: partial. No theorem changed; see the note at the end.**
The answer is a short combination of published results; the source fixes no notion of bump. Write ⟨σ⟩_Q = σ(Q)/|Q|.
1. **Joint condition (Theorems 1, 2).** Λ_Q(σ) = min{ψ(⟨σ⟩_Q), ⟨σ⟩_Q/‖s^{1/2}‖²_{A,Q}}, s the density of σ. If sup_Q⟨μ⟩_Q⟨ν⟩_QΛ_Q(μ)Λ_Q(ν) < ∞, then all T_μ are bounded. The condition implies A_2 and follows from the Orlicz bumps of the source.
2. **Sharpness in one model case (Theorem 3).** μ = δ_0, ν = v dx regular: boundedness of all T_μ is equivalent to the condition for some ψ, which depends on ν; Σ1/ψ(2^k) < ∞ cannot be dropped.
3. **One logarithm is enough for arbitrary measures (Proposition (A3) of the audit).** sup_Q⟨μ⟩_Q⟨ν⟩_Q(1+|log⟨μ⟩_Q|+|log⟨ν⟩_Q|)^{1+ε} < ∞ for one ε > 0 implies that all T_μ are bounded; ε = 0 does not.
4. **Transference (A1)** from sparse forms to T_μ for arbitrary measures, 1 < p < ∞; **(A2)**: the joint condition is not necessary for singular pairs, even if μ is a point mass.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | e433bb3dd2d47fb44c3326d98239ef6f (audited); 0947e4b061c18990439e53c1e42a0e24 (now) | Theorems 1–3. Since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 295cf578860a239ce380f613c659a0b9 | hostile audit; Section 4: propositions (A1)–(A4) of the auditor, with proofs |
| `blind_statements_A.md` | ad97ecb7703d8ee45e8118958eef665c | statements given to the blind reader |
| `blind_reconstruction_A.md` | 8435bbc518d4ea5e717ba509c8a3372c | Theorems 1–3, level 1 |
| `blind_reconstruction_A2.md` | f3cb42a740048c74cfc8c08cbd1a700c | (A1)–(A3), level 1 (statements only; the audit was not opened) |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical checks (evidence only; no proof depends on them).

## Checks
- **Hostile audit A** (21 December, 21:58–22:51 PT): Theorems 1–3 VALID, every step re-derived; credits and wording VALID WITH FIXES (F1–F9). A second proof of the passage from sparse forms to T_μ (A1).
- **Blind reconstruction A** (level 1; on file 22:19 PT): Theorems 1–3 VALID, own complete proofs, no correction. Differences: both measures are regularized on a grid whose mesh tends to 0 (the constructor works at the fixed scale δ and pays the difference with A_2); the uniform L² bound for the truncated operators comes from a comparison with φ_δ∗T(φ_δ∗·) and Schur's test instead of an average over modulations.
- **Second check of (A1)–(A3)** (level 1; on file 23:03 PT): VALID. The system of dyadic lattices in (A1) must have the covering property (every cube lies in a cube of one of the lattices of comparable size); the lattices in the audit have it. (A3) has a shorter proof, by levels of the product ⟨μ⟩_Q⟨ν⟩_Q instead of levels of one average; I read it line by line, and it is the proof on the sheet. (A2) has a converse: D(μ,ν) < ∞ for some admissible pairs if and only if Ση_k^{1/2} < ∞.
- (A4) (scaling) was read by the auditor only and is not on the sheet.
- *Added by the recorder on the sheet:* for singular μ, ν the joint condition implies the condition in 3 with ε = 1, because ψ(t) ≥ c(1+|log t|). (The blind report has this for ψ = (1+|log t|)^{1+ε}, and the audit has a weaker form, (A3)(c).)

## Fixes of the audit
All are listed in `constructor_A.md`, "Errata after the audit", and applied on the sheet: F1 (credit to K. Li and Lerner for the second entry of Λ), F2 (Liaw–Treil), F3 (sharpness only for absolutely continuous regular ν), F4 (two items are not open), F5 ("is implied by" instead of "reduces to"), F6 (Rahm: sparse operators, p < q), F7 (numerics), F8 (title of Lemma 5.2), F9 (sheet text).

## Known and new
- *Known.* Bumps that are functions of the averages: R. Rahm, S. Spencer, Israel J. Math. 223 (2018), Theorem 1.2 (weights, sparse operators); A. K. Lerner, Proc. AMS 150 (2022), Theorem 4.1 (weights, all Calderón–Zygmund operators, weaker summability); R. Rahm, Analysis Math. 49 (2023) (general measures, sparse operators, p < q). The quotient ⟨σ⟩_Q/‖s^{1/2}‖²_{A,Q}, the joint theorem for densities with it, and the comparison with the Orlicz norm: K. Li, Collect. Math. 68 (2017), Theorem 5.5, Remark 5.7. Both have the packing property used here: Lerner 2022, Sections 3 and 5. Testing for positive dyadic operators and arbitrary measures: Nazarov–Treil–Volberg 1999, Lacey–Sawyer–Uriarte-Tuero 2009, Treil 2015, Hänninen–Hytönen–Li 2016. Smooth truncations: C. Liaw, S. Treil, Rev. Mat. Iberoam. 29 (2013), cited by the source next to the question.
- *New as far as we can tell:* the statements for T_μ with singular measures; the minimum of the two bumps; Theorem 3. Two readers searched independently. Weight: modest; by the standards of the subject a corollary.

## What stays open
Nothing in the restatement. The source asks for a notion; whether these bumps are the natural ones is a matter of taste. Both conditions fail for critical singular pairs (Cantor measure and suitable point masses in its gaps, Lacey–Sawyer–Uriarte-Tuero 2012, Section 10), for which boundedness depends on more than the size of the averages. Necessary and sufficient conditions are testing conditions (N017).

## Record
Sheet N019: status PARTIALLY SOLVED in the literature (before: UNCLEAR), solved in the form of the restatement by this project; Section "Previous results" rewritten (the sentence that no bump for singular measures had been proposed was wrong); Section "Our progress" with complete proofs of (a), (b), (d). Openness file `catalog/openness/A1_bellman.md` (P077-Q3), index entry N019. The second sweep (`catalog/recheck/sweep2_A.md`) had proposed "solved by corollary"; this record agrees in substance. No paper of its own. No statement in an earlier paper of the project is affected.

## Note (22 December 2026, 15:59 PT): N019 is relabelled as partial; no theorem changed

- *Decision.* `catalog/recheck/forward_audit_1.md` questioned the label. Three independent readers of a status panel (`catalog/recheck/panel_7.md`, `panel_8.md`, `panel_9.md`) then voted unanimously for "partial".
- *Reasons.* The source asks an open-ended question ("how one can bump general measures?") and fixes no notion of bump. "Solved" referred to the restatement; this was written by the project and is not demanding (hostile audit, Section 3.1: ψ₀(side length of Q) in place of ψ(⟨σ⟩_Q) satisfies it, too). The bump by the averages is due to Rahm and Spencer.
- *Settled, unchanged:* items 1–4 above and Section 7 of the paper (exact condition on θ, one-sided conditions, all p). For p = 2 the appendix of `forward_audit_1.md` contains another proof of the last two points, written from the statements.
- *Missing (now on the sheet):* a bump β_Q(σ), computed from one measure on one cube, for which sup_Q β_Q(μ)β_Q(ν) < ∞ is sufficient and also necessary for the boundedness of all T_μ, or a proof that there is none.
- *Correction to panel reports 7 and 8.* They name as missing a condition that admits singular pairs for which ⟨μ⟩_Q⟨ν⟩_Q does not tend to 0 at the singular part. There is none, because for such pairs (without common atoms) not all T_μ are bounded. Proof from the necessary condition in Section 8.3 of the paper, Σ_{Q∈S, Q⊂R}⟨μ⟩_Q⟨ν⟩_Qμ(Q) ≤ Cμ(R) for all sparse S: let c > 0. In a dyadic cube R choose the maximal dyadic cubes Q with ⟨μ⟩_Q > 2⟨μ⟩_R and ⟨μ⟩_Q⟨ν⟩_Q > c, and repeat this in each chosen cube. The chosen cubes fill at most half of R, so the family is sparse. The sum is at least c times the μ-integral of the number of chosen cubes that contain x; so μ-almost every x lies in finitely many of them. At μ_sing-almost every x we have ⟨μ⟩_Q → ∞; if moreover ⟨μ⟩_Q⟨ν⟩_Q > c for arbitrarily small Q ∋ x, then x lies in infinitely many. So this happens only on a null set of μ_sing. (One reader; not on the sheet. For the Cantor measure and point masses in its gaps the paper has a proof, Section 8.1; the sheet now says that not all T_μ are bounded for this pair.)
- *Not changed:* the paper `paper/bumps-for-measures`. It does not claim to answer the question; it says "The question does not fix what a bump is" and lists the gap as an open point (Section 8.3).

## Note of 29 December 2026, 12:20 PT: the label is "solved" again

- *Reason.* The point named as missing on 22 December is settled: there is no bump, computed from one measure on one cube, whose condition is sufficient and also necessary, and no family of such bumps (`targets/bumps-no-exact/AUDIT.md`, Theorems 1 and 1′; hostile audit and blind reconstruction VALID).
- *Decision.* A new status panel (`catalog/recheck/panel_10.md`, `panel_11.md`, `panel_12.md`) voted 3 of 3 for "solved in the sense of the source, an open-ended question". The reason of 22 December against the label (the restatement is ours and not demanding) is respected: the status does not rest on the restatement.
- *Unchanged:* the theorems of this folder and their credits.
