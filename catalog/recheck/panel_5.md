Curated by Paata Ivanisvili

# Status panel, reader 5: N082 and N054

22 December 2026, started 14:18 PT, final 14:25 PT. Rules: `RULES_PANEL.md`. `panel_4.md` and `panel_6.md` were not opened. No sheet, index or audit file was changed.

| Problem | What the source asks | My label | Exact missing statement | Strongest objection to my label |
|---|---|---|---|---|
| **N082** | Definite yes/no question: does every solution F have a factorization F = φ·(U∘h) with ‖dh‖, ‖dh⁻¹‖ ≤ C(‖q‖)? In the source φ is a positive function that may depend on F. | **PARTIAL** (about 80 %) | One solution F for each L that excludes all triples (φ, U, h) with constant L; or a good triple for every F | In Lemma 3.4 φ is the function that Lemma 3.3 constructs from q, and the question is only whether *h* can be chosen; for this φ the answer is no. |
| **N054** | A remark on an open-ended problem: "The full characterization of them is still unknown", for finite non-negative measures, atoms allowed | **PARTIAL** (about 80 %) | A characterization of the solutions with atoms; and, off a line, a description of the solutions without atoms that goes beyond approximation | The approximation theorems are "if and only if" statements, and no Borel criterion exists for the carriers; so without atoms the question may be answered as far as it can be. |

## N082

**Which φ does the source mean? A positive function that may depend on F.** I read arXiv:math/0402412 in both versions (v1 of 25 February 2004, v2 of 2 June 2004).

1. *The words.* Section 7.1 recalls the lemma in this order: "for any solution F [...] there exist a harmonic function U, a positive function φ, and a quasi-conformal homeomorphism h". Then it asks whether h "can be chosen" better. So φ is found together with U and h, for the given F.
2. *Version 1 is more explicit* (p. 31, for ‖q‖ ≤ ε): "there exist a harmonic function U: D → R, a positive function φ, 0 < C⁻¹(ε) ≤ φ ≤ C(ε), and a quasi-conformal homeomorphism h of D such that F = φ·(U∘h). It remains unclear to us whether h can be chosen to be C¹-smooth with controlled differential: ‖dh‖, ‖dh⁻¹‖ ≤ C(ε)." Positivity and two-sided bounds are the only properties of φ that are named. The sheet and the audit record do not mention this version.
3. *The purpose.* Such a result "would immediately remove the double logarithm". The proof of the area estimate (Lemma 3.9 of v2) uses only that φ is positive and bounded above and below. So one good triple for each F is enough for the authors.

For the other reading speaks Lemma 3.4: there φ is not chosen again, it is the function of Lemma 3.3.

**Why not "disproved as printed".** The verified result says: if the positive solution φ is given before F and q ≢ 0 in ½𝔻, then no constant works for all F, whatever h is chosen. This refutes a stronger demand than the printed one, in which φ comes after F. That finitely many F exclude every positive solution φ does not close the gap, because the F that works depends on φ. The gap is not a technicality: Section 10 of `constructor_A.md` explains why the proof does not extend, and gives a heuristic reason why the answer may even be yes when φ is chosen after F.

**Exact missing statement.** Either: there is a function C(·) such that every solution F of ΔF + qF = 0 in the disc, ‖q‖ small, has a factorization F = φ·(U∘h) with C⁻¹ ≤ φ ≤ C, U harmonic, and ‖dh‖, ‖dh⁻¹‖ ≤ C, where C = C(‖q‖). Or its negation: for arbitrarily small s and every L there are a potential q with ‖q‖ = s and one solution F for which no such triple with the constant L exists. (One-sided bounds, the other open point on the sheet, are not part of the printed question.)

**Status sentence I would accept.** "Partial, negative: if q ≢ 0 in ½𝔻, then for the positive solution φ that the source constructs from q, and for every other positive solution fixed before F, h cannot be chosen bi-Lipschitz with a constant independent of F. Open: the question as printed, where φ may depend on F."

**For the sheet** (suggestion). Its restatement requires that φ solves the same equation. The source does not say this in Section 7.1. A positive answer to the restatement, with two-sided bounds for φ, would answer the source; one F against all positive *solutions* φ would not. So the list "What remains open" should begin with arbitrary positive φ with two-sided bounds, and "Order of the choices" should quote version 1.

## N054

**What the source asks.** Jaye and Nazarov (arXiv:1409.8556, p. 4) remark that the "full characterization" is unknown. In their paper "measure" means a non-negative measure (Section 2), and atoms are not excluded. Melnikov, Poltoratski and Volberg (arXiv:0704.0621, p. 2) say the same about complex measures without atoms, which they call reflectionless: "A full description of this class [without atoms, with summable maximal function] and the (disjoint) class of reflectionless measures remains an open problem."

**Why the new result does not change the label.**
1. *It is about sets, the source asks about measures.* There is no Borel criterion for the compact sets that carry a positive solution without atoms. But the positive solutions themselves form a Borel set of measures, so a criterion for the measures is not excluded.
2. *Atoms are untouched.* The recorded criterion (A)(b) contains the equation at the atoms as a hypothesis; for purely atomic measures it says nothing. This part of the class is not marginal. Melnikov, Poltoratski and Volberg, who consider complex measures, mention infinite discrete examples (p. 1). A simple positive example with one atom: let 0 < a < b and 0 < m ≤ Ma/b, and let ν = mδ₀ + g dx on a < |x| < b with g(x) = (Mx² − mab) / (π|x|((x²−a²)(b²−x²))^{1/2}). Its Cauchy transform is (Mz² − mab) / (z((z²−a²)(z²−b²))^{1/2}), with the root that is asymptotic to z² at infinity: it is odd, has the residue m at 0, and opposite boundary values on the two intervals. So ν is a positive solution of mass M. (I also checked mass and principal values numerically for three choices of the parameters.)
3. *Without atoms, off a line,* the positive solutions are described as limits of explicit ones, after small motions of the plane. This is an "if and only if", but the sheet itself says that it gives no parametrization and no test that is easier than the equation.

Settled completely: the positive solutions without atoms on a line. This answers a question of the 2008 paper (p. 306), but not the one of the source.

**Exact missing statement.** (i) For finite ν ≥ 0 with atoms, already for purely atomic ν, a condition equivalent to C(ν) = 0 ν-a.e. that is not the equation itself. (ii) For ν ≥ 0 without atoms that is not carried by a line, a formula, a parametrization or a geometric criterion.

**Pending check.** The part on real-algebraic curves has only one positive reading so far. After it is confirmed: still PARTIAL.

**Status sentence I would accept.** "Partial: the solutions without atoms are the limits of explicit algebraic ones, on a line the positive ones are described completely, and there is no Borel criterion for the compact sets that carry positive ones. Open: the solutions with atoms, and a description of the positive solutions off a line beyond approximation."

## What I read, and disclosures

- *N082:* sheet, `targets/bilipschitz-factorization-2/AUDIT.md`, Sections 0, 4 and 10 and part of 5 of `constructor_A.md`, parts of `audit_hostile_A.md`, `reverse_audit_1.md`; the source in v1 and v2 (Lemmas 3.3, 3.4, 3.9, Section 7.1). The published version was not opened (the publisher's page asks for a human check); "as printed" means v2 here.
- *N054:* sheet, `targets/pv-cauchy-measures-4/AUDIT.md`, Sections 8–10 of its `audit_hostile_A.md`, `reverse_audit_1.md`; the passages of both sources quoted above.
- I did not check the proofs again and made no new literature search; for "not solved in the literature" I rely on the sheets.
- *Not independent in two points.* Earlier today I audited and merged the paper `pv-cauchy-structure` (N054, earlier results). I knew the vote of the earlier panel on N054 from the task, and saw two half-sentences of it quoted in Section 8 of the hostile audit of N054. I did not open the files of the earlier panels.
