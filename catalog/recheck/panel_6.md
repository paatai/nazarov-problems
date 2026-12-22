Curated by Paata Ivanisvili

# Status panel, reader 6: N082 and N054 after the results of 22 December 2026

22 December 2026, 14:18–14:26 PT. Rules: `RULES_PANEL.md`. Independent opinion. I did not open the panel files of other readers, including the earlier ones on N054. Read: both sheets, both audit records, the paragraphs in `reverse_audit_1.md`, the sources named below, and for N082 Sections 4, 5 and 9–15 of `constructor_A.md`. I did not check the main proofs again; for them I rely on the audit records.

| Problem | What the source asks | Recommended status | Exact missing statement | Strongest objection against my recommendation |
|---|---|---|---|---|
| **N082** | A yes/no question: are there for every solution F a harmonic U, a positive function φ and a homeomorphism h with F = φ·(U∘h) and ‖dh‖, ‖dh⁻¹‖ ≤ C(‖q‖)? In the source φ comes **after** F. | **PARTIAL** (about 85 %) | For every L a potential q (of one fixed small norm) and one solution F such that F = φ·(U∘h) with U harmonic and φ > 0 bounded above and below (at least: φ any positive solution) is impossible for L-bi-Lipschitz h; or good φ and h for every F. | Lemma 3.4, which the question recalls, works with the φ of Lemma 3.3; that φ depends only on q, and the question speaks only of the choice of h. Read in this way it is answered completely: no. |
| **N054** | A remark on an open-ended problem: "the full characterization" of the finite measures ν with C(ν) = 0 ν-almost everywhere "is still unknown". Not a conjecture and not a yes/no question. | **PARTIAL** (about 95 %) | A characterization of the solutions with atoms that does not assume the equation at the atoms; and, for positive solutions without atoms off a line, a description that goes beyond "limit of explicit solutions". | Without atoms, the class treated in one of the two papers that the source cites, there is an if-and-only-if theorem, and the sets that carry positive solutions have no Borel description; one may say that no better characterization can be expected. |

## N082

**Which φ does the source mean?** I read both arXiv versions (TeX and PDF).

* *Version 2* (June 2004, PDF p. 30; quoted on our sheet): "for any solution F [...] there exist a harmonic function U, a positive function φ, and a quasi-conformal homeomorphism h of 𝔻 such that F = φ·(U∘h). It remains unclear to us whether h can be chosen to be C¹-smooth (or Lipschitz) with controlled differential".
* *Version 1* (February 2004, PDF p. 31; **not mentioned on our sheet or in the audit record**) is more explicit: "for any solution F [...] with smooth small potential q, ‖q‖ ≤ ε, there exist a harmonic function U, a positive function φ, **0 < C⁻¹(ε) ≤ φ ≤ C(ε)**, and a quasi-conformal homeomorphism h"; then the same question for C¹-smooth h with ‖dh‖, ‖dh⁻¹‖ ≤ C(ε).

Lemmas 3.3 and 3.4 are in substance the same in version 1, with the fixed φ and the bounds 1−c₁‖q‖ ≤ φ ≤ 1. So the authors restated the lemma for the question on purpose with a general positive φ that is only bounded above and below. The purpose of the question fits this. To remove the double logarithm one needs {F>0} = h⁻¹{U>0} with a bi-Lipschitz h, and two-sided bounds for φ (proof of Lemma 3.9). It does not matter whether φ is fixed before F, or whether it is a solution.

**Consequence.** The printed question has the order "for every F there are φ, U, h". A negative answer needs, for every constant, one F that is bad for all φ, U, h. Proved is: for every positive solution φ there is a bad F (statement 1), and for every constant finitely many F are together bad for all positive solutions φ (statement 2). This is a strong theorem, and it shows that the bound cannot come from Lemma 3.4 as it is proved. But it is not the negation of the printed question. The label DISPROVED AS PRINTED would be wrong exactly because of the words "as printed". It could even turn out to be false. If φ is chosen after F, only constants of the form 1+M‖q‖ are excluded so far (statement 3), and the unproved heuristic at the end of Section 10 of `constructor_A.md` points to a positive answer.

**Is the gap only formal?** No, as far as I can see. The obvious step from finitely many F to one F is to approximate F₁,…,F_m on disjoint small discs by one solution (Lax–Malgrange). But in the first proof a disc of radius r excludes only functions φ' that are exponentially close to the given φ, and far more discs are needed than fit into ½𝔻 (Section 10 of `constructor_A.md`). By a rough estimate of mine, based on its description on the sheet, the same is true for the second proof.

*Proposed text for the sheet:* "No, if the positive solution φ is fixed before F, in particular for the function φ of Lemma 3.3 that is used in Lemma 3.4. Open in the form in which the question is printed, where φ may depend on F." I recommend that the wording of version 1 be added to the sheet and to the audit record. The restatement on the sheet also requires that φ solves the equation; the words of the source do not. So, strictly speaking, a negative answer to our restatement would still not settle the printed question; a positive answer would.

*Not checked:* the text of the journal version (Amer. J. Math. 2005).

## N054

The source (Jaye–Nazarov I, end of the introduction; arXiv version opened) has one sentence on the problem. "Measure" means there a non-negative measure (Section 2 of the source), and atoms are not excluded. An open-ended problem counts as solved only if its main case is settled completely. It is not:

1. *The new theorem (E) is about sets.* Which compact sets carry a positive solution without atoms? There is no Borel criterion. The source asks for the measures, and the positive solutions without atoms form a Borel set of measures. So (E) does not show that a characterization of the measures is impossible, and it does not give one.
2. *Without atoms* the equivalences (A) and (B) say that the solutions are the limits of explicit ones. This is a real description. But, as our sheet says, it gives no parametrization and no test that is easier than the equation itself, except on a line (C) and on a Lipschitz graph (D).
3. *With atoms*, which the source allows, (A)(b) keeps the equation at the atoms as a hypothesis. This class is not a trivial exception: Melnikov, Poltoratski and Volberg write in their introduction that infinite discrete examples "can also be constructed with little effort".

So the new result does not change the label. The check that is still missing (main direction of Theorem 4, real-algebraic curves) would not change it either: after that check, still PARTIAL.

*Literature* (one search, about 14:22 PT): no characterization found. Chen–Liu–Liu (arXiv:2609.32179) treat measures that are reflectionless in a weak sense, with infinite mass; this is a different class.
