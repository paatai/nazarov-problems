Curated by Paata Ivanisvili

# AUDIT: target cauchy-transform-zero-7 (problem N054, all finite positive measures: atoms allowed, supports not compact)

**What is claimed** (exact definitions in `DEFINITIONS_V2.md`). ν is a finite positive measure, not 0. It is a *solution* if C(ν) = 0 ν-almost everywhere, and a *solution off its atoms* if C(ν) = 0 at ν-almost every point without mass. *Theorem A′:* every solution off its atoms has exactly one system of lines (H,Z) and exactly one comb (H,τ,J), up to a rotation of the circle; the comb satisfies the rules (G1) to (G6) and the condition (T), and Z is an embedding of it; ν is a solution if and only if Z is balanced at every atom. *Theorem B′:* every comb with (G1) to (G6) and (T) has an embedding, and for every embedding the image of dv/2π under the end map is a solution off its atoms with this comb; it is a solution if and only if the embedding is balanced. *Theorem D:* (a) so the solutions correspond one-to-one to the pairs (comb with (T), balanced embedding), up to equivalence; (b) if supp ν lies on a closed connected set of locally finite length, the comb alone determines ν up to z ↦ az+b; (c) two solutions with the same comb differ by a map that is conformal off the support, and in general it is not affine, also if there are atoms; (d) what the comb says about the size of ν; (e) a criterion for an arbitrary finite positive measure; *Corollary:* ν lies on a line if and only if τ is a reflection and J is symmetric. *Theorems E, F:* what the balance means, and which finite combs are balanced. *Theorem U (canonical embeddings; J bounded, that is, compact support):* every comb has a circle of canonical embeddings, given by linear minimum problems on the comb; the embedding is unique up to z ↦ az+b if and only if the canonical embeddings P and Q agree (span 0); if not, uncountably many measures have the comb; for unbounded J a sufficient condition. On the sheet this is Theorem 1. There (G1) to (G6) are called (C1) to (C6), (T) is (T*), (E1) to (E5′) are the lead-in and (E1) to (E4), and D(d), D(e) are Theorem 1(e), 1(d). Theorem U is Theorem 1(f).

## Files

| file | md5 | what |
|---|---|---|
| DEFINITIONS_V2.md | 89e58fe26812211e18622084b8af9a59 | definitions, version 2 |
| constructor_A2.md, constructor_B2.md, constructor_D.md | ff61f9b9b6411789c191d271bcf1a484, f9da7d660322b42edbf0425f57e7d20a, 11e95874bd33d9cf2157cc1e9907804d | proofs, as audited |
| blind_statements_A2.md, _B2.md, _D.md | de2c61b9aeaaf03ffaa9ae3e3c0db40c, a49e43c65ea7aeccac2dd17c66e64a20, 525d5f5019782dc57d33ac9600eed04d | input of the blind readers |
| audit_hostile_A2.md, _B2.md, _D.md | 22f9e3f0d9abfa5010097501011705fd, 6ce97b2a78469157879a7eab1280bc4e, 24cf4073c59face73762bc8616894bdd | 04:42 to 05:03 PT, 30 December 2026; programs in code_audit_A/, code_audit_B/, code_audit_D/ |
| blind_reconstruction_A2.md, _B2.md, _D.md | 44db21c73b85747bdda75ca58e2b3397, 633513bfddcd9a20375e930294afd178, 4539c2b411a1742c90151a6e44809afd | level 1 (from the statements alone); A2 04:52 to 05:22 PT, B2 finished 04:54 PT, D 05:02 to 05:10 PT |
| constructor_U.md | 2db7f37428c0de86423eee2b5e29aeee | proof of Theorem U, as audited (n054_7U_audit_version.md) |
| blind_statements_U.md | 66a61ca8a89bd527c381fdf12e4cfcc2 | input of the blind reader |
| audit_hostile_U.md, blind_reconstruction_U.md | 1678f09ed19fd3451ed1253e7a680585, 0f632f4f97b461a94ed6637789bd7a1d | hostile audit 06:06 to 06:41 PT, 30 December 2026 (final version, see the note at the end), programs in code_audit_U/; blind reconstruction 06:06 to 06:17 PT, level 1 (from the statements alone) |
| code_B/, code_U/ | | test programs of the constructor |

Every one of A′, B′ (with E, F), D and U has one hostile audit and one blind reconstruction, without a fatal error. The corrections below do not change Theorem 1 of the sheet. No reader had seen the other report on the same theorem.

**What the blind readers knew.** The blind readers of A′, B′ and D knew their own earlier proofs for compact support without atoms, that is, their reconstructions of Theorems A, B and C of target -5, and used arguments from them. So these three reconstructions are independent of the constructor and of the auditors, but they were not a first contact with the subject. The blind reader of U knew his own reconstruction of B′; he used from it the existence of an embedding and an area formula.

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
| Theorem U(a), canonical embeddings | VALID | PROVED |
| Theorem U(b), extremal property | VALID | PROVED |
| Theorem U(c), (d), uniqueness; uncountably many measures if the span is positive | VALID ((d) given Theorems A′ and B′) | PROVED |
| Theorem U(e), sufficient condition for unbounded J | VALID WITH FIXES (U-1): the statement and the argument are right; one lemma was quoted outside of its hypotheses and is replaced by a short proof | PROVED |

No fatal error was found. The mutual use of A′ and B′ is not a circle: A′ uses from B′ only Lemma 13′, whose proof uses from A′ only Lemmas 0(a), 1′ and B (checked by the auditors of A′, B′ and D). The blind proof of Theorem A′ does not use Lemma 13′.

## Corrections

"paper" means: carried out in the text of paper/cauchy-combs, which has complete proofs of A′, B′ and D (Theorem 1(a) to (e) of the sheet). Version 1.1 is final after two independent paper audits, both ACCEPT WITH FIXES, no fatal and no major issue; both auditors compared Theorem 1(a) to (e) with the theorems of the paper: same hypotheses, same conclusions. Theorem U is Section 13 of version 1.2 (50 pages), final after two more independent paper audits of 30 December 2026, both ACCEPT WITH FIXES, no fatal and no major issue. "Section" means the text of this section. The complete texts of the corrections are in the reports.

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
| U-1 | constructor_U, 5.4 (part (e)) | the quotation "all points with \|Z\| < R lie in one class" is for solutions; for every embedding of a comb with (T0) it needs the potential of the measure of Z (complete text in the report) | FIXES_U.md; section |
| U-2 | constructor_U, 5.1 | the cut-off function: w′ = χ(u)w | FIXES_U.md |
| U-3, U-4 | constructor_U, 1.1(iii), Section 3 | points of density; (2.2) holds for the chosen level c₀ | FIXES_U.md |
| U-5, U-6 | constructor_U, Section 0, 5.2 | the meaning of Z(Ω); ∂_uZ ≠ 0 almost everywhere is quoted; the exceptional curves | FIXES_U.md; section |
| U-7 | constructor_U, 5.3 | the rotation preserves τ, too | FIXES_U.md; section |

## Is the description free of circular conditions?

The auditor of D was asked this question; the answer is Section 4 of `audit_hostile_D.md`: no condition in the definitions of combs, embeddings and balance refers to ν, to its potential, or to a measure that is already known to be a solution. The auditor adds three facts that a presentation should not hide, and the sheet states all three ("What is free, and what is not"): at the atoms the condition is the equation itself; the embedding contains the measure, and the set of all embeddings of a given comb is not described; which combs with atoms occur for solutions is not decided.

## What is used from other parts of the project

Theorem U uses the existence of one embedding (B′; only in the blind proof), Lemma 13′ (∂_uZ ≠ 0 almost everywhere) and, for part (d), A′ and B′. A′ uses the structure of the solutions, items (2) and (3) of the sheet (for positive measures the structure is a theorem of Tolsa), and texts of target -5. B′ uses part (G)(b) of the sheet for the last step (another end of the proof, with Tolsa's theorem and item (1), is in Section 7.4 of the hostile audit of Theorem B of target -5). D uses A′, B′, part (C)(b) of the sheet for the Corollary, and the example of target -6 for solutions without atoms. All these results have both checks.

## What it means for the problem

*Given:* for all finite positive measures a list of pairs of a comb and an embedding. Every solution is in it, with exactly one such pair, and the pair determines the solution. The combs that occur for the equation off the atoms are characterized by conditions on functions on a circle; without atoms exactly the combs with (T) belong to solutions. One can choose the comb; one cannot choose the embedding.
*Given for compact support (Theorem U, both checks positive):* two linear minimum problems on the comb decide whether the comb alone determines the measure.
*Not given:* a description of all embeddings of a comb with positive span; a geometric condition for span 0; a criterion for uniqueness if the support is not compact; a condition on the comb that decides, when there are atoms, whether a balanced embedding exists; more than the equation for measures that consist only of atoms; a decision whether a given set carries a solution; complex measures.

## Vote on the status

30 December 2026, 06:45 to 06:52 PT: **three of three readers voted for "solved", as an open-ended question, for finite positive measures**, the class of the source (`catalog/recheck/panel_N054_v3_A.md`, about 70 to 30; `_B.md`, 75 to 25; `_C.md`, 70 to 30). They read a copy of the sheet without a label and without a word on earlier votes (`problem_neutral.tex`, 45 pages, md5 b173b6b02336e7f8ee173b4a73049c4d). Theorem 1 and all proofs on the sheet are the same as in this copy.

* *The readers.* They are the three readers of the two earlier panels of this day (2 of 3 and 3 of 3 for partial), so they were not blind. The folded comb goes back to a sketch in the first report of reader C, who declares this. They did not check the proofs.
* *Two builds of the copy.* The PDF was built twice from the same tex file: md5 f0b777729ffbc698a7a2d94a715a0eb6, and from 06:41 to 06:45 PT, by a mistake of the integrator, md5 59b0eff2477b77ad59bd119d098cbe01. The text is the same; only the build time and the file ID differ. Reader C names the second one.
* *An objection that all three name.* One cannot choose the embedding, it contains the measure, and if a comb has several embeddings, it is not known how to list them. At the atoms the equation itself remains.
* *Conditions of the readers for the label, all carried out on the sheet:* the class (finite positive measures) and the words "open-ended question" in the status line; in the same paragraph the three things that are not given (the set of all embeddings of a comb that has several; which combs with atoms occur; a list for complex measures without atoms, Melnikov, Poltoratski and Volberg, p. 290) and the state of the checks; nowhere "all solutions are given by free data"; the remark above on what the blind readers knew.
* *What would bring the votes back to partial:* an error in B′, for A and B also one in A′; or a decision that the label is also on complex measures.

## Literature

No earlier statement of the theorems was found by the constructor and by the auditors (short searches). For what is close see the credits for Theorem 1 on the sheet: Melnikov, Poltoratski and Volberg; Eremenko and Yuditskii; Brelot and Choquet; Nazarov, Sodin and Volberg; Lin and Rohde; Ahlfors and Beurling; Stahl, Gonchar and Rakhmanov; Strebel; Haegi; and the credits for part (J). For Theorem U: the parallel slit maps (Koebe, Grötzsch, de Possel), the span (Schiffer 1943) and the theorem of Ahlfors and Beurling (1950) on the class of removable sets for plane domains; no version for measurable combs was looked for.

## Recorded

30 December 2026, 06:26 PT. Published in commit 8e4e75001 (06:16 PT); the paper `cauchy-combs` (version 1, at that time a draft of 40 pages; final now, version 1.2) in commit e59b43d0e. Entered: `problems.yaml` (N054; its target is this folder now), `catalog/openness/B_riesz.md` (P097-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N054 stays **partial** until three readers vote; literature status STILL OPEN; no count changed.

**Added later on 30 December 2026.** Theorem U is in this folder now, with its two reports and the list of corrections. The paper `cauchy-combs` is final (version 1.2, with Theorem U as Section 13). After the vote described above the label of N054 is **solved**, as an open-ended question, for finite positive measures; the literature status stays STILL OPEN.

**Added on 31 December 2026.** (1) *Label.* N054 is **partial** again, see `catalog/recheck/LOG.md`. (2) *Report on Theorem U.* `audit_hostile_U.md` is now the final version (06:41 PT). Until this day the folder had its state of 06:32 PT (md5 595246f9892ba8b6c96ac6e4dbbdc8a3); there part (e) was called VALID with the same correction U-1, now it is called VALID WITH FIXES. The texts of the corrections 4 and 5 are longer now, and `FIXES_U.md` is taken from the final version. (3) *By-product, one author, read by nobody else (Section 9 of the report):* for H = J = 0 and τ = the reflections of a sequence of intervals with the lengths ck^(−p), p > 1, that shrink to one point, the span is positive, although the set of the end points is countable. It is not on the sheet and not in the paper; the paper has another example with capacity zero and a complete proof (Proposition 13.9). (4) *Programs.* `code_audit_U/countable_test.py` is replaced by `winding_test.py`: the auditor withdrew the numerical test for countable sets, because it does not resolve the scales that matter there.

30 December 2026, 07:11 PT. The solved version of the sheet, Theorem U and its reports were published in commit 492070458 (07:09 PT), the final paper in commit dde6479ab (06:56 PT). Entered: `problems.yaml` (N054), `catalog/openness/B_riesz.md` (P097-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and dated notes in `targets/cauchy-transform-zero-4`, `-5`, `-6` and `paper/pv-cauchy-structure/STATUS.md`. N054: **partial → solved** for finite positive measures. Counts: 113 solved here (96 solved, 17 disproved), 42 partial, 82 solved in the literature, 0 open.

30 December 2026, 08:48 PT. The paper `cauchy-combs` is final in version 1.2 (50 pages, with Theorem U as Section 13; commit f3221bb70, 08:41 PT). Entered: `problems.yaml` (N054, one sentence), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N054 stays **solved** for finite positive measures; no count changed.

**Added on 30 December 2026, 10:27 PT.** The label of N054 is **partial** again, by the review of pull request #9: the problem on the sheet and in the catalogue includes complex measures, and the theorem of this folder is on finite positive ones. From 07:09 PT to 10:26 PT the label was solved for finite positive measures (vote above). Fixed decision: N054 stays partial unless the complex case is proved and audited. Theorem 1 and its checks are not concerned. Counts: 113 solved here (96 solved, 17 disproved), 42 partial, 82 solved in the literature, 0 open.

**Added on 2026-12-30, 15:27 PT.** The complex measures, which this file lists under "Not given", are described now: Theorem 2 of the sheet N054 (`targets/cauchy-transform-zero-8/AUDIT.md`, `targets/cauchy-transform-zero-9/AUDIT.md`; for measures with atoms the equation itself remains at every atom). That list is less explicit than the combs of this folder. The comb of a positive measure corresponds to the direction θ = 0 there, which is always excluded; that the comb and the surface have the same embeddings is not proved, so a criterion for combs with non-compact support is still missing. For typical positive solutions the comb determines the measure up to similarities (Theorem B3+ in `targets/cauchy-transform-zero-9`). For the label of N054 see the end of `targets/cauchy-transform-zero-8/AUDIT.md`.

**Added on 2026-12-30, 19:47 PT.** The question of this file which combs with atoms occur is answered in the negative, in the following sense: there is no Borel set of combs that decides for all combs with (T*) whether they have an embedding that satisfies the equation at every atom, not even for compact support (Theorem 3(b) of the sheet N054; `targets/cauchy-transform-zero-11/AUDIT.md`). For a given measure the equations are a Borel condition; the proofs use infinitely many atoms, for surfaces and combs some of them limits of others. Missing is a condition for connected surfaces whose ends are all isolated, and for combs with isolated atoms; the first case is two ends. For the label of N054 see the end of `targets/cauchy-transform-zero-10/AUDIT.md`.

**Added on 2026-12-30, 22:55 PT.** The condition for surfaces with isolated ends and for combs with isolated atoms, which the note of 19:47 PT calls missing, is given now: Theorem 4 of the sheet. N054 is solved since 30 December 2026, 22:17 PT, as an open-ended question, for all finite measures, positive or complex; the label with its limits and all votes are at the end of `targets/cauchy-transform-zero-12/AUDIT.md`. The statements on the label above describe the state at their time.

**Added on 2026-12-31, 06:30 PT.** N054 is partial again, see the end of `targets/cauchy-transform-zero-12/AUDIT.md`. No theorem has changed.
