Curated by Paata Ivanisvili

# INTEGRATION — target `a1-weak-type-exact` (N027), version 2, 2026-12-29, 30 December 2026, 01:01 PT (version 1: 21:50 PT)

The status panel decides between the versions "partial" and "solved". Nothing here is a decision.

## (a) `problems.yaml`, entry N027

**our_status, version "partial"** (complete new field)

'verified (hostile audits and independent blind proofs for all theorems) — partial. The source asks for the exact Bellman function B_Q of the weighted weak-type (1,1) problem of dyadic martingale transforms (multipliers |ε_J| ≤ 1, dyadic A₁ weights with [w]_{A₁} ≤ Q) and for the best constant C(Q); an earlier preprint of the same authors asks for a supersolution of the sharp size Q log Q. Found here: (1) such a supersolution in explicit form for every Q ≥ 1; it gives C(Q) ≤ 174 Q log(1+Q). (2) For all dimensions together (dyadic cubes in R^d, d → ∞, or arbitrary finite filtrations): the exact function and the exact constant C*(Q) for every Q > 1, in terms of one function of one variable that is given by a recursive integral equation; C*(Q) = 2Q log Q + o(Q). In every fixed dimension the constant is strictly smaller. (3) For dyadic intervals, and in every fixed dimension: B_Q is the least solution of a system of obstacle problems in the plane that is ordered by one parameter; a recursion with K steps gives it with the error Q(Q−1)/K and gives two-sided bounds that converge to C(Q), C_K ≤ C(Q) ≤ C_K(1−(2(Q−1)/K)^{1/2})^{−2} for K > 2(Q−1); C(Q) is continuous in Q; finite tables certify upper bounds as close to C(Q) as one likes, and lower bounds are proved in decimals, for example C(2) ≥ 4.571677; on a part of the domain B_Q is explicit. For dyadic intervals C(Q) is also characterized exactly for every Q > 1: it is the only number c for which a concave function φ on [0,c] with φ(0)² = Q, φ(c) = 0, ∫φ′² = 1/2 fits over B_Q in a precise sense (an inequality with contact at the points where φ is not affine), and φ is unique; the characterization contains B_Q. (4) The constant at both ends: C(Q) = 2Q+(1/6+o(1))(Q−1)² log₂²(1/(Q−1)) as Q → 1, and C(Q)/(Q log Q) → 4/(8−e) as Q → ∞; the corresponding limits in every dimension. (5) For no Q > 1 is B_Q given by finitely many formulas of the usual kind (it is not definable in any o-minimal expansion of the real field), and it is not the least solution of the boundary value problem in differential form. Known before: C(Q) is comparable to Q log Q (Lerner, Ombrosi and Pérez; Osękowski; Ivanisvili and Volberg). New as far as we can tell. Open: a formula for C(Q), an equation for it that does not contain B_Q, and an explicit description of the pieces of B_Q.'

**our_status, version "solved"**: the same text with two changes. Beginning: 'verified (hostile audits and independent blind proofs for all theorems) — solved in the following sense: the function and the constant are explicit for all dimensions together; for dyadic intervals B_Q is characterized as the least solution of an ordered system with a convergent recursion, which also gives C(Q) as the limit of two-sided bounds with an explicit error, and it is proved that a formula of the usual kind does not exist. The source asks …'. End: 'Not known: a formula for C(Q), an equation for it that does not contain B_Q, and an explicit description of the pieces of B_Q.'

**short_title, "partial"**: The weighted weak-type (1,1) problem for martingale transforms: exact Bellman function and constant for all dimensions together; for dyadic intervals B_Q is the least solution of an ordered system and C(Q) is characterized by a unique concave function over B_Q and is the limit of two-sided bounds; a formula for C(Q) is open

**short_title, "solved"**: The weighted weak-type (1,1) problem for martingale transforms: exact Bellman function and constant for all dimensions together; for dyadic intervals B_Q is the least solution of an ordered system and has no finite formula of the usual kind, and C(Q) is characterized by a unique concave function over B_Q and is the limit of two-sided bounds with an explicit error

**progress / result**: partial / partial, or as the panel decides. **target**: a1-weak-type-exact (the old target weak-type-supersolution stays in the text of the sheet).
**status_refs**: keep both entries; add
- label: this project, "On the exact Bellman function of the weighted weak-type (1,1) estimate for martingale transforms" (draft, paper audit pending); url: paper/a1-weak-type-exact/main.pdf; locator: Theorems 1.1–1.12

**keywords to add**: least solution, obstacle problem, dimension-free constant, o-minimal structure, best constant.

## (b) `catalog/openness/A2_weights.md`, block P099-Q3 / P109-Q2, one new line

- 2026-12-29: **P109-Q2, new results of this project** (sheet N027, target `a1-weak-type-exact`; hostile audits and independent blind proofs finished for all theorems). For arbitrary finite filtrations, equivalently for dyadic cubes in \(\mathbb R^d\) with \(d\to\infty\), the exact function and the exact constant are found for every \(Q>1\). For dyadic intervals \(\mathbf B_Q\) is characterized as the least solution of a system ordered by one parameter, with a convergent recursion; the recursion gives two-sided bounds that converge to \(C(Q)\) for every given \(Q>1\), with an explicit error; for \(d=1\) finite tables certify upper bounds, and \(C(2)\ge4.571677\) is proved; \(\mathbf B_Q\) is not definable in any o-minimal expansion of the real field; \(C(Q)=2Q+(\frac16+o(1))(Q-1)^2\log_2^2\frac1{Q-1}\) as \(Q\to1\). Not known: a formula or an equation for \(C(Q)\), and an explicit description of the pieces of \(\mathbf B_Q\). [The panel's decision is to be added here.]

## (c) Files (all under `EX/integration/n027v2/`; `n027/` is version 1 and was not changed, with the paths of the repository)

| File | Action |
|---|---|
| `problems/N027-a-bellman-function-for-the-weighted-weak-type-es/problem.tex`, `problem.pdf` | replace (based on the version of commit 801b507b2; compared at 30 December 2026, 01:01 PT with the integration branch of the repository at c817dcbb8: the sheet there is the same file, so nothing has to be merged; it does not have the paper and the target; md5 fd90071992611583759bf2377913e604; nothing old was removed) |
| `header_solved.tex` | not for the repository; it replaces the paragraph "Our progress" on the first page and one sentence in Section 3.6 if the panel decides for "solved" |
| `targets/a1-weak-type-exact/blind_reconstruction_E.md` | new (blind report on Theorem E) |
| `SHEET_READY.txt` | not for the repository (lists for the panel, state of the checks) |
| `paper/a1-weak-type-exact/main.tex`, `main.pdf`, `STATUS.md` | new |
| `targets/a1-weak-type-exact/AUDIT.md`, `INTEGRATION.md` | new |
| `work/` | working files, not for the repository |

From the exchange folder the target needs `constructor_A.md`, `constructor_A_recursion_v1.md`, `constructor_A_recursion.md`, `constructor_A_errata.md`, `BRIEF.md`, `blind_statements_A.md`, `code_A/` `targets/a1-weak-type-constant/` (`constructor_A.md`, `constructor_A_errata.md`, `blind_statements_A.md`, `code_A/`), `n027_constant_audit_hostile.md`, `n027_constant_blind_reconstruction.md`, `constructor_D.md`, `constructor_F.md`, `code_F/`, `n027_DF_audit_hostile.md`, `n027_DF_blind_reconstruction.md`, `n027_E_audit_hostile.md` and the six reports `n027_audit_hostile_*.md`, `n027_blind_reconstruction_*.md` with their code folders. AUDIT.md and STATUS.md name the reports by these names; change the names there if the files are renamed.

## (d) Not done, and what follows for other files

1. No paper audit. No independent reader has seen the changes that are listed in `paper/a1-weak-type-exact/STATUS.md`, "Places where the paper differs from the audited texts".
2. Blind proofs of Claims 2, 7, 8: finished (`n027_blind_reconstruction_2.md`, all at level 1). The comment BLIND in Section 3.3 of the sheet is only a record and can be deleted.
3. `paper/weak-type-multipliers/main.tex`, "What stays open", says "The exact values of C_±(Q) and C*_±(Q) for Q > 1 are not known to us." This is still true. Proposed addition: "For the class of all finite filtrations the best constant is found in [paper a1-weak-type-exact]; for the dyadic class it is the limit of two-sided bounds with an explicit error, and it is known asymptotically for Q → 1 and Q → ∞." I did not edit this paper.
4. Sheet N026, line 219, refers to N027 for the limit 4/(8−e). This is still correct; no change is needed.
5. `targets/weak-type-supersolution/AUDIT.md` names the exact function as open. Proposed: one line that refers to the new target.
6. The paper cites `paper/weak-type-multipliers` as [MTS] for signs in dimension one, and `targets/weak-type-supersolution/constructor_A_asymptotics.md` only as "an unpublished note of this project"; the full proof of the limit 4/(8−e) is now in Section 8 of the paper.
7. The numerical values of C*(Q) in Section 11 of the paper are not certified. The small programs for them and for the two random tests named in STATUS.md are in `work/num/`.
8. **Theorem E** is Theorem 8 of the sheet and Theorem 1.10 of the paper. Blind reading: PROVED, level 1 (existence, formula, converse; own methods) (md5 4a991b1ae125daaab10c71e106d00e60). The relation C = 2Q+2C²Var(φ′) must not be quoted alone: it holds for every normalized concave φ (audit of E, Issue 7); the content is in (i), (ii). Uniqueness of φ: proof of the auditor of E, checked by the integrator only.
9. No upper bound in decimals near the lower bounds has passed the checks. Constructor E states C(3/2) ≤ 3.251067, C(2) ≤ 4.612177, C(3) ≤ 7.711651 (`constructor_E.md`, 30 December, 00:31 PT; no second reader). The table of lower bounds rests on one program for the lattice values, except for Q = 2 (second program of the auditor of D and F).
10. Not used and not checked by the integrator: `constructor_A_finite.md`, `constructor_D2.md` (better modulus of continuity and rate), `constructor_D3.md`, `constructor_E.md`, `constructor_G.md` (hostile audit of G: VALID, one fix; no equation for C(Q)). If D2 is confirmed, the sentences on the rate K^{-1/2} change: sheet, text after Theorem 6; paper, text after Theorem 1.8 and open question (1) in Section 11.
11. The status changes two places of the sheet: the paragraph "Our progress" on page 1 and one sentence in Section 3.6 (`header_solved.tex`). The files for the panel are `EX/panels_input/N027_v2/problem_P.tex` and `problem_S.tex`: the same text without comments and without file names.
12. The blind report on Theorem E is `targets/a1-weak-type-exact/blind_reconstruction_E.md` (copy of `n027_E_blind_reconstruction.md`).
13. `E_OK=1 E_FINAL=1 E_BLIND="..." bash work/all.sh` and `python3 work/panel.py` build everything again; the scripts contain absolute paths.
