Curated by Paata Ivanisvili

# AUDIT: target cauchy-transform-zero-7 (problem N054, all finite positive measures: atoms allowed, supports not compact)

**What is claimed** (exact definitions in `DEFINITIONS_V2.md`). ν is a finite positive measure, not 0. It is a *solution* if C(ν) = 0 ν-almost everywhere, and a *solution off its atoms* if C(ν) = 0 at ν-almost every point without mass. *Theorem A′:* every solution off its atoms has exactly one system of lines (H,Z) and exactly one comb (H,τ,J), up to a rotation of the circle; the comb satisfies the rules (G1) to (G6) and the condition (T), and Z is an embedding of it; ν is a solution if and only if Z is balanced at every atom. *Theorem B′:* every comb with (G1) to (G6) and (T) has an embedding, and for every embedding the image of dv/2π under the end map is a solution off its atoms with this comb; it is a solution if and only if the embedding is balanced. *Theorem D:* (a) so the solutions correspond one-to-one to the pairs (comb with (T), balanced embedding), up to equivalence; (b) if supp ν lies on a closed connected set of locally finite length, the comb alone determines ν up to z ↦ az+b; (c) two solutions with the same comb differ by a map that is conformal off the support, and in general it is not affine, also if there are atoms; (d) what the comb says about the size of ν; (e) a criterion for an arbitrary finite positive measure; *Corollary:* ν lies on a line if and only if τ is a reflection and J is symmetric. *Theorems E, F:* what the balance means, and which finite combs are balanced. On the sheet this is Theorem 1. There (G1) to (G6) are called (C1) to (C6), (T) is (T*), (E1) to (E5′) are the lead-in and (E1) to (E4), and D(d), D(e) are Theorem 1(e), 1(d).

## Files

| file | md5 | what |
|---|---|---|
| DEFINITIONS_V2.md | 89e58fe26812211e18622084b8af9a59 | definitions, version 2 |
| constructor_A2.md, constructor_B2.md, constructor_D.md | ff61f9b9b6411789c191d271bcf1a484, f9da7d660322b42edbf0425f57e7d20a, 11e95874bd33d9cf2157cc1e9907804d | proofs, as audited |
| blind_statements_A2.md, _B2.md, _D.md | de2c61b9aeaaf03ffaa9ae3e3c0db40c, a49e43c65ea7aeccac2dd17c66e64a20, 525d5f5019782dc57d33ac9600eed04d | input of the blind readers |
| audit_hostile_A2.md, _B2.md, _D.md | 22f9e3f0d9abfa5010097501011705fd, 6ce97b2a78469157879a7eab1280bc4e, 24cf4073c59face73762bc8616894bdd | 04:42 to 05:03 PT, 30 December 2026; programs in code_audit_A/, code_audit_B/, code_audit_D/ |
| blind_reconstruction_A2.md, _B2.md, _D.md | 44db21c73b85747bdda75ca58e2b3397, 633513bfddcd9a20375e930294afd178, 4539c2b411a1742c90151a6e44809afd | level 1 (from the statements alone); A2 04:52 to 05:22 PT, B2 finished 04:54 PT, D 05:02 to 05:10 PT |
| code_B/ | | test programs of the constructor |

Every one of A′, B′ (with E, F) and D has one hostile audit and one blind reconstruction. No reader had seen the other report on the same theorem. The blind reader of A′ knew his own reconstruction of Theorem A of target -5, that of B′ his own of Theorem B, and that of D his own of Theorem C.

## Verdicts, claim by claim

| claim | hostile audit | blind reconstruction |
|---|---|---|
| Lemma 0 (level domains of potentials of finite measures) | VALID | PROVED |
| Lemma 2′ (lines of an embedding, J is the level of connection) | VALID | PROVED |
| Lemma 13′ (∂_uZ ≠ 0 almost everywhere) | VALID (both auditors, of A′ and of B′) | PROVED, by a shorter proof |
| Theorem A′, existence of the lines and of the comb | VALID WITH FIXES (A-3, A-4, A-5: sentences that a reference did not supply) | PROVED |
| Theorem A′, uniqueness up to a rotation | VALID WITH FIXES (A-1, A-2) | PROVED |
| Theorem A′, rules (G1) to (G6), (T), balance | VALID | PROVED |
| Theorem B′, existence of an embedding | VALID | PROVED |
| Theorem B′, every embedding gives a solution off its atoms with this comb | VALID | PROVED |
| Theorem E(a), (b), (d) | VALID | PROVED |
| Theorem E(c) (energy) | VALID WITH FIXES (B-1) | PROVED |
| Theorem F(a), (b), (c), (e) | VALID | PROVED |
| Theorem F(d) | VALID WITH FIXES (B-2) | PROVED |
| Theorem D(a), (b), (c), (d) | VALID (small completions D-2 to D-4) | PROVED |
| Theorem D(e), the criterion | VALID (completion D-5); second derivation in audit_hostile_D.md, D1 | PROVED |
| Corollary (lines) | VALID (completion D-2) | PROVED |

No fatal error was found. The mutual use of A′ and B′ is not a circle: A′ uses from B′ only Lemma 13′, whose proof uses from A′ only Lemmas 0(a), 1′ and B (checked by all three auditors). The blind proof of Theorem A′ does not use Lemma 13′.

## Corrections

"paper" means: carried out in the text of paper/cauchy-combs (version 1, draft, paper audit pending). The complete texts of the corrections are in the reports.

| no. | place | correction | carried out |
|---|---|---|---|
| A-1 | constructor_A2, Proposition 4′ (iii), (iv) | the injectivity of the map a is not needed; that a preserves length follows from (L3) for both systems | paper |
| A-2 | constructor_A2, Proposition 4′ (ii) | the number w(u,v) is chosen in a set on which (i) holds for every v | paper |
| A-3 | constructor_A2, 4.4 | (E2) in the limit: the lines are bounded on every class, not everywhere | paper (compactness lemma for classes) |
| A-4 | constructor_A2, 4.6 | the parts of the lines above a high level do not come back to the discs and arcs in question (Hartogs' lemma) | paper |
| A-5 | constructor_A2, 4.4 | one subsequence for all levels: Fatou's lemma for a weighted sum of the energies | paper |
| A-6 | constructor_A2, Section 2 | (G6) belongs to the list of what is used (cosmetic) | paper |
| B-1 | constructor_B2, Theorem E(c) | the energies are defined for the restriction of ν to a large disc, and the cell belongs to a level h′ < h | not on the sheet |
| B-2 | constructor_B2, Theorem F(d) | a proof for atoms that are not isolated | not on the sheet |
| D-1 | constructor_D, summary after the Corollary, and 7.1 | "every choice of the comb occurs" is true for solutions *off their atoms*. For solutions it is false: two atoms alone, or a comb in which an isolated A_j is one arc of S and not all of S, have no balanced embedding | sheet: Theorem 1, "In words", (b), "What is free, and what is not"; paper |
| D-2 | constructor_D, 4.2 | the measure of the embedding Z_R is ν_R | paper |
| D-3 | constructor_D, 3.1 | lengths of closed connected sets that are not compact | paper |
| D-4 | constructor_D, 5.2 | the surface Y is simply connected (van Kampen) | paper |
| D-5 | constructor_D, 6.1 | the inputs of Lemma J for an arbitrary system of lines | paper |
| D-6 | constructor_D | names, quotations; none of the conditions "U finite", "τ", "(T)" in (e) can be omitted | sheet, "What cannot be left out" |

## Is the description free of circular conditions?

The auditor of D was asked this question; the answer is Section 4 of `audit_hostile_D.md`: no condition in the definitions of combs, embeddings and balance refers to ν, to its potential, or to a measure that is already known to be a solution. The auditor adds three facts that a presentation should not hide, and the sheet states all three ("What is free, and what is not"): at the atoms the condition is the equation itself; the embedding contains the measure, and the set of all embeddings of a given comb is not described; which combs with atoms occur for solutions is not decided.

## What is used from other parts of the project

A′ uses the structure of the solutions, items (2) and (3) of the sheet (for positive measures the structure is a theorem of Tolsa), and texts of target -5. B′ uses part (G)(b) of the sheet for the last step (another end of the proof, with Tolsa's theorem and item (1), is in Section 7.4 of the hostile audit of Theorem B of target -5). D uses A′, B′, part (C)(b) of the sheet for the Corollary, and the example of target -6 for solutions without atoms. All these results have both checks.

## What it means for the problem

*Given:* for all finite positive measures a list: every solution is in it, the combs are characterized by conditions on functions on a circle, and the comb together with the embedding determines the solution. For measures without atoms every comb with (T) belongs to a solution.
*Not given:* a description of all embeddings of a given comb; a condition on the comb that decides, when there are atoms, whether a balanced embedding exists; more than the equation for measures that consist only of atoms; a decision whether a given set carries a solution; complex measures.
The label is decided by a panel. The sheet for the panel is written without a proposal.

## Not contained here

`constructor_U.md` (which combs determine the solution) is a newer text without checks. It is not used on the sheet and not copied to this folder.

## Literature

No earlier statement of the theorems was found by the constructor and by the auditors (short searches). For what is close see the credits for Theorem 1 on the sheet: Melnikov, Poltoratski and Volberg; Eremenko and Yuditskii; Brelot and Choquet; Nazarov, Sodin and Volberg; Lin and Rohde; Ahlfors and Beurling; Stahl, Gonchar and Rakhmanov; Strebel; Haegi; and the credits for part (J).

## Recorded

30 December 2026, 06:26 PT. Published in commit 8e4e75001 (06:16 PT); the paper `cauchy-combs` (version 1, draft, 40 pages) in commit e59b43d0e. Entered: `problems.yaml` (N054; its target is this folder now), `catalog/openness/B_riesz.md` (P097-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N054 stays **partial** until three readers vote; literature status STILL OPEN; no count changed.
