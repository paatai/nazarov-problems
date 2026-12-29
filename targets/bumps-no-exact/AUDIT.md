Curated by Paata Ivanisvili

# AUDIT — target `bumps-no-exact` (problem N019; 29 December 2026, PT)

**Subject.** Nazarov, Reznikov, Treil and Volberg (J. Anal. Math. 121 (2013), arXiv:1202.2406, Section 5.2) ask "how one can bump general measures?". The sheet has sufficient conditions with bumps for arbitrary measures (target `bumps-for-measures`, paper `paper/bumps-for-measures`). Since 22 December the sheet named as missing "a bump, computed from one measure on one cube, for which the condition is sufficient and also necessary, or a proof that there is none", and two members of the status panel of that day named as missing a condition that admits singular pairs whose A₂ product does not tend to 0, "or a proof that there is none". This target settles both: there is none.

## Verdict (29 December 2026, 11:40 PT): VERIFIED (hostile audit and blind reconstruction passed)

Text: `constructor_A_v2.md`. 𝓑 is the set of all pairs (μ,ν) without common atoms such that T_μ: L²(μ) → L²(ν) is bounded for every Calderón–Zygmund operator T; a *bump* assigns to a cube Q and a measure σ with σ(Q) > 0 a number β_Q(σ) ≥ ⟨σ⟩_Q, and nothing else is assumed.

1. **Theorem 1.** For every n there is one pair of finite measures (μ°,ν°) ∉ 𝓑 (a single Riesz transform is unbounded) with sup_Qβ_Q(μ°)γ_Q(ν°) < ∞ for every pair of bumps that is necessary for 𝓑. So no pair and no family of bump conditions (all of them required) is necessary and sufficient.
2. **Theorem 1′.** The same with integrable weights with bounded support in place of singular measures.
3. **Theorem 2.** If (μ,ν) ∈ 𝓑, then ⟨μ⟩_Q⟨ν⟩_Q → 0 as Q shrinks to x, for μ_sing- and ν_sing-almost every x. So every sufficient condition forces this.
4. **Theorem 3.** What a sufficient bump that is dominated by the supremum norm on bounded densities must do on singular measures: (a), (b), local versions (a′), (b′); (c), (d), (d′): if it is invariant under translations and dilations and monotone up to constants, it is infinite for point masses in the interior of the cube, and if it is also homogeneous and local, it is infinite for a Cantor measure on all cubes of positive measure. Homogeneity alone is no obstacle.
5. **Theorem 5.** Theorem 1 for suprema and monotone functions of two bumps. The minimum of two products can be exact (remark, no use).
6. **Proposition 4.** For functions of the averages the condition with θ(max) and ∫^∞dt/(tθ(t)) < ∞ is not necessary, for one pair and all θ.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | a89bec3d3ec9a8067f39759af63f693c | version 1, the audited text |
| `constructor_A_v2.md` | see `git log` | version 2: F1–F8 of the audit applied, additions |
| `blind_statements_A.md` | 5bfdcf59 (first digits) | statements given to the blind reader |
| `audit_hostile_A.md` | see `git log` | hostile audit, Sections 1–6; additions (a′), (b′), (H1)–(H6) of the auditor |
| `blind_reconstruction_A.md` | 8d27d40b4017830120a332338cfe6ca5 | blind reconstruction, level 1; Theorem 1′ (Section 7), Remarks 1–11 |
| `audit_hostile_A_supplement.md` | see `git log` | the auditor's check of Theorem 1′ and of five remarks |
| `cross_check_additions.md` | see `git log` | the blind reader's check of the auditor's additions |

## Checks

- **Hostile audit** (29 December, finished about 10:06 PT): Theorems 1, 2, 3(a)–(d), Lemmas 1–3 and Proposition 4 VALID, every step re-derived; the text around the theorems VALID WITH FIXES (F1–F8; one sentence was false: homogeneity is not excluded). All applied in version 2.
- **Blind reconstruction** (level 1, statements only; finished about 10:03 PT): every claim VALID with own complete proofs, no correction of a statement.
- **Second checks of the additions** (finished 11:24 and 11:33 PT): Theorem 1′ VALID (checked by the auditor, line by line); (a′), (b′), (H1), (H2), (H4), (H6) VALID and (H3) VALID WITH FIXES (checked by the blind reader; the four short additions are in 7.3 of the report); (d′) proved by both.
- Numerical tests are evidence only; no proof depends on them.
- All checks were made by automated readers.

## Known and new

The pair for n = 1 is, up to the base 4 in place of 3, the pair of Lacey, Sawyer and Uriarte-Tuero (arXiv:1001.4043, Section 10; Lacey, arXiv:1304.5004, Section 9); that the A₂ condition with two Poisson averages is necessary and not sufficient is Nazarov's. For weights and the maximal function L. Slavíková (Proc. AMS 145 (2017)) proved that no Banach function space, even chosen after the pair, gives a necessary bump of the known sufficient type. New as far as we can tell: Theorems 1, 1′ and 5 for arbitrary functionals, Theorem 2, Theorem 3 for singular measures. Full list of credits in `constructor_A_v2.md`, "Literature and credits".

## Status of N019

Decided by a status panel and not by this record: three fresh readers (`catalog/recheck/panel_10.md`, `panel_11.md`, `panel_12.md`, 29 December 2026, 12:00–12:06 PT) voted 3 of 3 for the green disk, "solved in the sense of the source (an open-ended question)". Their conditions, carried out on 29 December 2026, 12:20 PT: the sheet says that the question is open-ended, that the bumps by averages were known for sparse operators, and that the sufficiency is a corollary of known results; the status rests on the theorems and not on the restatement of this project; the exact condition on θ (Section 7 of `paper/bumps-for-measures`) was marked as checked line by line without a formal blind reconstruction (the mark was removed on 29 December 2026 in the afternoon, when the blind reconstruction was finished: `targets/bumps-theta-exact/AUDIT.md`); a weaker "natural" condition and a criterion for one operator are not claimed.
