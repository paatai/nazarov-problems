Curated by Paata Ivanisvili

# INTEGRATION — target `a1-weak-type-exact` (N027), version 3, 30 December 2026, 05:16 PT

Base: version 2 (commit 85a9ecf5b). The label stays "partial"; the status panel on version 3 voted three times "stays half" (30 December 2026, `panel_A_N027.md`, `panel_B_N027.md`, `panel_C_N027.md`: about 65:35, 70:30, 60:40). The five changes that the coordinator asked for after the vote are in the sheet; they are listed in `SHEET_READY.txt`.

## (a) `problems.yaml`, entry N027

**our_status** (complete new field; changes against version 2 only in (3) and at the end)

'verified (hostile audits and independent blind proofs for the theorems; the points with one proof only are listed on the sheet) — partial. The source asks for the exact Bellman function B_Q of the weighted weak-type (1,1) problem of dyadic martingale transforms (multipliers |ε_J| ≤ 1, dyadic A₁ weights with [w]_{A₁} ≤ Q) and for the best constant C(Q); an earlier preprint of the same authors asks for a supersolution of the sharp size Q log Q. Found here: (1) such a supersolution in explicit form for every Q ≥ 1; it gives C(Q) ≤ 174 Q log(1+Q). (2) For all dimensions together (dyadic cubes in R^d, d → ∞, or arbitrary finite filtrations): the exact function and the exact constant C*(Q) for every Q > 1, in terms of one function of one variable that is given by a recursive integral equation; C*(Q) = 2Q log Q + o(Q). In every fixed dimension the constant is strictly smaller. (3) For dyadic intervals, and in every fixed dimension: B_Q is the least solution of a system of obstacle problems in the plane that is ordered by one parameter; a recursion with K steps gives it with the error Q(Q−1)/K and gives two-sided bounds that converge to C(Q), C_K ≤ C(Q) ≤ C_K(1−(2(Q−1)/K)^{1/2})^{−2} for K > 2(Q−1); C(Q) is continuous in Q; for dyadic intervals finite tables certify upper bounds as close to C(Q) as one likes; for example 4.571677 ≤ C(2) ≤ 4.612177 (the upper bound has one hostile audit and no second proof); on a part of the domain B_Q is explicit. In every dimension C(Q) is also characterized exactly for every Q > 1: it is the only number c for which a concave function φ on [0,c] with φ(0)² = Q, φ(c) = 0, ∫φ′² = 1/2 fits over B_Q in a precise sense (an inequality with contact at the points where φ is not affine); φ is unique and is given by the values of B_Q on one line; the characterization contains B_Q. Weights with at most n nested jumps give a constant that is smaller than C(Q) by at least 2Q(κ²/486)^{n+1}, κ = 1−1/Q, and near C(Q) the values of the function on the diagonal lie between two powers of the distance with exponents strictly between 1 and 2. (4) The constant at both ends: C(Q) = 2Q+(1/6+o(1))(Q−1)² log₂²(1/(Q−1)) as Q → 1, and C(Q)/(Q log Q) → 4/(8−e) as Q → ∞; the corresponding limits in every dimension. (5) For no Q > 1 is B_Q given by finitely many formulas of the usual kind (it is not definable in any o-minimal expansion of the real field), and it is not the least solution of the boundary value problem in differential form. Known before: C(Q) is comparable to Q log Q (Lerner, Ombrosi and Pérez; Osękowski; Ivanisvili and Volberg). New as far as we can tell. Open: a formula for C(Q) for any Q > 1 (it is not proved that there is none), an equation or a recursion for it with functions of one variable that does not contain B_Q, whether Q ↦ C(Q) is definable in an o-minimal structure, and an explicit description of the pieces of B_Q and of the optimal jumps.'

**short_title**: The weighted weak-type (1,1) problem for martingale transforms: exact Bellman function and constant for all dimensions together; for every fixed dimension B_Q is the least solution of an ordered system and C(Q) is characterized by a unique concave function over B_Q and is the limit of two-sided bounds; a formula for C(Q) is open

**progress / result**: partial / partial (no change). **target**: a1-weak-type-exact (no change).

**status_refs**: in the entry of the paper change the locator to "Theorems 1.1–1.13". In the entry "F. Nazarov, A. Reznikov, V. Vasyunin, A. Volberg, Anal. PDE 11 (2018)" the locator "§§3.1–3.2" belongs to the arXiv version. Correct is: locator "arXiv:1612.03958 (2016), §§3.1–3.2, p. 16; in print §§2A, 2B, pp. 2091–2095". The sentence "too difficult for us" is in the arXiv version only.

**keywords**: no change.

## (b) `catalog/openness/A2_weights.md`, block P109-Q2, one new line

- 2026-12-30: **P109-Q2, structure of the constant** (sheet N027, version 3; target `a1-weak-type-exact`). For every \(d\ge1\) and \(Q>1\): \(C(Q)\) is the only \(c\) for which a normalized concave function fits over \(\mathbf B_Q\) (now for every \(d\), with a formula for this function in terms of the values of \(\mathbf B_Q\) on one line); weights with at most \(n\) nested jumps give a constant that is smaller by at least \(2Q(\kappa^2/486)^{n+1}\), \(\kappa=1-1/Q\); near \(C(Q)\) the diagonal values lie between two powers with exponents in \((1,2)\). Numerical upper bounds with one hostile audit: \(C(3/2)\le3.251067\), \(C(2)\le4.612177\), \(C(3)\le7.711651\). Still not known: a formula for \(C(Q)\) for any \(Q>1\), an equation without \(\mathbf B_Q\), the pieces of \(\mathbf B_Q\).

## (c) Files (all under `EX/integration/n027v3/`, with the paths of the repository)

| File | Action |
|---|---|
| `problems/N027-a-bellman-function-for-the-weighted-weak-type-es/problem.tex`, `problem.pdf` | replace; based on version 2 (md5 0b1847da76adc93db4716e0bc82398cc). If the sheet on the branch has another md5 now, the changes must be merged; I did not look, because this task has no git commands |
| `paper/a1-weak-type-exact/main.tex`, `main.pdf`, `STATUS.md` | replace |
| `targets/a1-weak-type-exact/AUDIT.md`, `INTEGRATION.md` | replace |
| `panel/problem_neutral.tex`, `problem_neutral.pdf` | not for the repository: the text that the three members of the panel read (md5 0fe772af…); it does not have the changes made after the vote |
| `SHEET_READY.txt`, `DONE.txt`, `work/` | not for the repository |

New for the targets, from the exchange folder: `n027_S2_audit_version.md`, `n027_S2_changes.md`, `n027_S_audit_hostile.md`, `n027_S_blind_reconstruction.md`, `n027_S_audit_code/`, `n027_S_blind_code/`, `n027_E2_audit_version.md`, `n027_E2_audit_hostile.md`, `n027_E2_audit_code/`, `n027_E_cert_blind_reconstruction.md`, `n027_E_cert_blind_code/`, `n027_G_audit_hostile.md`, and in `targets/a1-weak-type-constant/`: `constructor_E.md`, `constructor_G.md`. DONE.txt has the md5 sums. For the three upper bounds the certificate files and the checking program of constructor E must also be kept (`code_E/`; they are large).

## (d) Not done, and points to know

1. No paper audit. New parts that only the integrator has read: Section 3 of the paper, Section 2.10 in the shorter form, Remark 2.15, the second half of Section 12 (`STATUS.md`, "Places where the paper differs from the audited texts", items 10 to 12).
2. One proof only: see AUDIT.md, "What is still missing in the checks", item 1.
3. Theorem 9(a) of the sheet is stated for all step weights whose minimum increases at most n times. This is the form of auditor S (Issue I1). The recursion of `n027_S2_audit_version.md` belongs to a smaller class (jumps that start with the ratio Q), and its numbers C₁, C₂, … (4.081, 4.175, … for Q = 2) must not be quoted as constants for "at most n jumps"; the auditor's values for these are 4.134, 4.24, … (not certified).
4. Do not write that C(Q) has no formula or that there is no closed system for it. Not proved (auditor S, answer to question (c)). The sheet says so in Section 3.7.
5. The upper bounds of `constructor_E.md` of 04:04 PT (C(1.05) ≤ 2.113796, …, C(2) ≤ 4.576400) and the table in `SHEET_TEXT_E.tex` are not used: 80-bit arithmetic, no audit.
6. Constructor G is not used. G1 is conditional (Conjecture F1*), G2 needs a regularity assumption, G3 and G4 are proved for d = 1 with one hostile audit and no second proof; none of them changes the table in Section 3.7. If you want G3 on the sheet, this sentence can be added in Section 3.7 after the table: "For d = 1 no jump is optimal at a point with b > 2Q C(Q), and U(a,b,Q) = (1−a/b)(Q−b/2) for 0 ≤ a ≤ b and all large b (one hostile audit, no second proof)."
7. `paper/weak-type-multipliers/main.tex`, sheet N026, `targets/weak-type-supersolution/AUDIT.md`: the remarks in version 2 of this file, (d) 3 to 5, are still valid; nothing new.
8. Do not run `work/neutral.py` again: it would replace the neutral copy that the panel read. If a new copy is needed, change the output name first.

9. Not done from the remarks of the panel: member A suggests to quote "calculated exactly" (Nazarov, Vasyunin, Volberg, arXiv:2204.01336, abstract) at Theorem 11, so that nobody reads the theorem as "no exact description is possible". The sheet says this in other words ("is not excluded; it is not known").
10. Build: `bash work/bs.sh` (sheet), `bash work/bp.sh` (paper), then `ready.py`, `status.py`, `audit.py`, `integ.py`, `done.py` in `work/`.
