Curated by Paata Ivanisvili

# AUDIT: targets/cauchy-transform-zero-2 (problem N054)

29 December 2026, 11:43 PM PT, integrator.

**Subject.** The finite positive measures ν in the plane, atoms allowed, with C(ν) = 0 ν-almost everywhere (principal values). A criterion through the level domains of the logarithmic potential; which atoms occur; a formula on a line; approximation.

| text | md5 |
|---|---|
| constructor_A.md (version 1, 10:24 PM PT) | 56fc418c564079e1e1d01a991c4b4d99 |
| supplement_A.md (10:29 PM PT) | 3c7af2d31d1f04a2cdef376eb8999cb4 |
| supplement_A2.md (10:30 PM PT) | 8404c0b3f876cde99862971e09cfeb87 |
| audit_hostile_A.md (22:55 to 23:15 PT) | aabc99dfc6d933b299f07c1ecb67d349 |
| blind_reconstruction_A.md (22:55 to 23:28 PT, level 1) | 6183125cd2c587c8f479ef8ab3860594 |

## Verdicts, claim by claim

| claim | hostile audit | blind reconstruction | result |
|---|---|---|---|
| Theorem 1 (criterion, atoms included) | VALID WITH FIXES | PROVED | **verified** |
| Theorem 2(a), "(S) ⇒ C(ν)=0" | VALID WITH FIXES (Issue 1) | PROVED, by a different proof and in a pointwise form | **verified** |
| Theorem 2(a), "C(ν)=0 ⇒ (S)", strips | VALID | PROVED, pointwise | **verified** |
| Theorem 2(b), Lemma 7 (atoms, κ_r = −C_rν/m) | VALID | PROVED | **verified** |
| Theorem 3(a) (masses of atomic solutions) | VALID | PROVED, by a different proof | **verified** |
| Theorem 3(b) (completion by a small density) | VALID, own numerical example | PROVED | **verified** |
| Theorem 4 (constant 8) | VALID, own numerical test | PROVED | **verified** |
| Corollary 5, Corollary 6 | VALID | Corollary 6 PROVED | **verified** |
| Theorem L (formula on a line with atoms) | VALID | PROVED | **verified** |
| Theorem 8, Corollary 9 (approximation of positive solutions with atoms) | VALID WITH FIXES (Issues 2 and 3) | not in the input of the blind reader | **one check only** |

No fatal error. The quoted theorems [PS] (`paper/pv-cauchy-structure`, Theorem 2) and [P0] (`paper/cauchy-pv-zero-density`, Theorem 1) were compared with the two papers by the hostile auditor; both have no hypothesis on ν.

## Fixes of the hostile audit, and where they were carried out

The files of the constructor are kept as they were audited. "Paper" is `paper/pv-cauchy-level-domains`, "sheet" is N054, parts (G) and (H).

| issue | content | carried out |
|---|---|---|
| 1 (to be fixed) | Step A: "such a function is not periodic" is false for Re(βy); for c = 0 one needs that u is even and invariant under 2ℓ | paper, proof of Lemma 5.4 |
| 2, 3, 4 (to be fixed) | Theorem 8: the bound of P on the added segments; atoms that lie on Γ; V = 2 | not in the paper, because Theorem 8 is not there. **The corrections stand only in the hostile audit; whoever uses the proof of Theorem 8 has to read them.** |
| 5 (cosmetic) | Lemma 7: all levels t with D̄ ⊂ {|w−z|<r} | paper, definition of a cell and Lemma 3.1 |
| 6 (cosmetic) | [P0] is Theorem 1, not Theorem 1.1 | paper, Theorem 2.1 |
| 7 (credit) | the conformal centre is classical | paper, Sections 1.2 and 1.7; sheet, "Novelty and credit for (G) and (H)" |
| 8 (presentation) | (K) is the equation at the atom; the approximation says nothing about the atoms | paper, Section 1.6 and after Theorem 1.7; sheet, (G)(b), "In which sense", (H)(b), (d) and the final section |
| 9 (a remark) | atoms at which the field does not converge absolutely; Remark 3 of the supplement claims too much | paper, Remark 8.2; sheet, (G)(c) |
| credit 2 | sentence of Melnikov, Poltoratski and Volberg on infinite discrete measures; Stieltjes | paper, Section 1.7; sheet |
| credit 3 | Aronszajn and Donoghue for the exponential representation | paper, Section 1.5; sheet |
| credit 5 | Tolsa, arXiv:2512.14534 | sheet, Section 2 |

## Which proof is printed

"(S) ⇒ equation": the constructor's proof (shorter to print), written for the set of the balanced points; this gives the pointwise statement of the blind reader. "Equation ⇒ (S)": the blind reader's proof (no covering lemma). Theorem 4: the blind reader's proof (equilibrium measure). Theorem 3(a): the blind reader's proof. Theorem 3(b): the constructor's. Theorem L: both. Details are in STATUS.md of the paper.

Who has read the printed proofs: the hostile auditor checked the constructor's proofs. Where the proof of the blind reader is printed ("Equation ⇒ (S)", Theorem 4, Theorem 3(a)), the printed proof has been read by its author and by the integrator only. The constructor's proof of "(S) ⇒ equation" in its pointwise form had been read by the integrator only. Both paper auditors have read all these proofs on 30 December 2026 and found them complete (`AUDIT_paper_1.md`, `AUDIT_paper_2.md` in the folder of the paper).

## Corrections of statements

No statement had to be corrected. Two statements are stronger in the paper than in the audited text: Theorem 2(a) holds point by point almost everywhere, and level domains are bounded.

## What it means for the problem

The criterion covers exactly the class of the source (Jaye and Nazarov 2018: non-negative measures, atoms allowed). At the points without mass it is a condition on shapes and has content; at the atoms it is the equation in another form. It is a criterion, not a list. The hostile auditor would keep the word "partial". The status was decided by a panel, see the next section.

## Vote on the status (30 December 2026)

Three readers were asked whether N054 is solved. They read the sources first, then the sheet in two versions (`vote/problem_P.pdf`, `vote/problem_S.pdf`). **Result: 2 to 1 for "partial".** N054 stays partial.

| reader | vote | certainty | report | md5 |
|---|---|---|---|---|
| A | solved, in the sense of a criterion | about 60 to 40 | `catalog/recheck/panel_N054_A2.md` | 11ed12ecbb5d5c8a1536a2fada4ad14c |
| B | partial | about 70 to 30 | `catalog/recheck/panel_N054_B2.md` | cd7f67523f795ed998adc4c56a1c38c8 |
| C | partial | about 65 to 35 | `catalog/recheck/panel_N054_C2.md` | cdebd1b71b1acf62411a87a6335c9954 |

*Reason of the majority.* The criteria test a given measure. They do not tell which measures there are. For a density on a rectifiable set (S) says that the linear term of the potential vanishes, and this is the equation; at the atoms (K) and (Q2) are the equation times a constant. Where the source and Melnikov, Poltoratski and Volberg have an answer (p. 297, p. 306 of their paper), it tells which measures there are.

*Reason of reader A.* There is an "if and only if" for every finite measure, without a hypothesis, and the sources name no form of the answer.

*What would change the vote.* B: for finite unions of disjoint real-analytic arcs, a condition on the arcs that decides whether they carry a positive solution, together with the solutions. C: a condition that decides which "folded combs" belong to positive solutions, or a theorem that excludes such a description in a precise class.

*Not seen by the two checkers:* the displayed expansion U(x+y) = U(x) + πg(x)dist(y,ℓ) + Re(y C(ν)(x)) + e(y) for densities in part (G) of the sheet and in Section 1.6 of the paper. Readers B and C state it in their reports; the integrator derived it from the computation in Section 4 of the paper, where the linear term is 0. Both paper auditors have checked it, also numerically (30 December 2026). No theorem depends on it.

*Built into the sheet after the vote:* the status sentence (models: B and C); part (G) says for densities what part (I) says (C, remark 2); "free data" is explained by pp. 297 and 306 (C, remark 3; both pages compared with the journal version); the first open case (B); the class with an integrable maximal function is not described on the sheet (A, condition 2). The six votes of 22 December 2026 (`panel_N054_1.md` to `_3.md`, `panel_4.md` to `panel_6.md`) were "partial".

## Open

1. Theorem 8 needs a blind reconstruction before it is called verified.
2. Complex measures: target `cauchy-transform-zero-3` (hostile audit VALID, blind reconstruction PROVED).

**Added on 2026-12-30, 22:55 PT.** N054 is solved since 30 December 2026, 22:17 PT, as an open-ended question, for all finite measures, positive or complex; the label with its limits and all votes are at the end of `targets/cauchy-transform-zero-12/AUDIT.md`. The statements on the label above describe the state at their time.

**Added on 2026-12-31, 06:30 PT.** N054 is partial again, see the end of `targets/cauchy-transform-zero-12/AUDIT.md`. No theorem has changed.
