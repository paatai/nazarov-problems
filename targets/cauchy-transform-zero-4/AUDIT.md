Curated by Paata Ivanisvili

# AUDIT: target cauchy-transform-zero-4 (problem N054, positive solutions on finite unions of arcs)

**What is claimed.** A *solution* is a finite measure ν without atoms with C(ν) = 0 |ν|-almost everywhere. ν *fills* a finite union E of arcs if its density is different from 0 at almost every point of E; it is only *carried* by E if |ν|(ℂ∖E) = 0. (1) A formula for all solutions that fill E (known for disjoint arcs, see the last section). (2) A finite linear system and a condition on signs that decide whether a positive solution fills given arcs. (3) All positive solutions that fill finite unions of arcs, by free data: finite plane trees with arbitrary positive lengths (for what was known see the last section). (4) In the plane positive solutions are in general not limits in total variation of these. (5) Given real-analytic arcs carry infinitely many positive solutions if and only if they contain a full preimage p⁻¹(I); otherwise at most 2ⁿ−1. (6) All positive solutions on finite unions of disjoint real-analytic arcs, with any support, by free data.

## Files

| file | md5 | what |
|---|---|---|
| constructor.md | 4c0c32cb6c5018e3ad6bfb941d04e545 | statements and proofs (Theorems 1 to 7, Corollaries 5, 8, Proposition 9), as audited |
| constructor_supplement.md | 04b4a975becdf4f28e99907fdb1d1344 | Theorem 10, Lemma S1, Corollary 11, as audited |
| blind_statements.md, blind_statements_supplement.md | 73a118b9adcf8cc0a4988b3f5ed3377b, 3b80b4341d3b8ef49da5167ea894f3bb | input of the blind readers |
| audit_hostile_1.md | abac14289bf1c52ba9f5c0a5ad5e055c | Sections 1 to 4 and 6; code in code_audit_1/ |
| audit_hostile_2.md | 9da4f02bc379c3cb7537b37e296186a0 | Sections 5 to 7 and the supplement |
| blind_reconstruction_1.md | d5f5b754f50e5fcc3054ca0674d6a46f | Theorems 1, 2, 4, Proposition 3; code in code_blind_1/ |
| blind_reconstruction_2.md | 058611d86219dc1a92dffd279e5dbada | Theorems 6, 7, Corollary 8 |
| blind_reconstruction_3.md | 46284b7b1f7a20f1a0d1c6051bd90e5c | Theorem 10, Lemma S1, Corollary 11, level 1 (from the statements alone) |

## Verdicts, claim by claim

| claim (constructor) | paper | hostile audit | blind reconstruction |
|---|---|---|---|
| Lemmas 1, 2, Theorem 1 (formula) | 2.1, 2.2, 1.1 | 1: VALID | 1: PROVED |
| Theorem 2(a)–(d), (f), (g) (decision) | 1.2 | 1: VALID | 1: PROVED |
| Theorem 2(e) (unique, or preimage of intervals) | 1.3 | 2: VALID WITH FIXES (F3 = F4 of audit 1) | 1: PROVED, by a different proof |
| Proposition 3 | 3.3 | 1: VALID | 1: PROVED |
| Theorem 4(a), (c), (d) (marked plane trees) | 1.5(a), (c), (d) | 1: VALID | 1: PROVED |
| Theorem 4(b), (e) | 1.5(b), (e) | 1: VALID WITH FIXES (F1, F2) | 1: PROVED ((e): the count) |
| Corollary 5 | – | 2: VALID | not among the statements |
| Theorem 6(a), (b), (c) | 1.6 and Section 1.5 | 1, 2: VALID | 2: PROVED |
| Theorem 7, Corollary 8 (rigidity, number of solutions) | 1.7, 1.8 | 2: VALID | 2: PROVED, by a different proof |
| Proposition 9 (linear test) | 1.10 | 2: VALID | **not among the statements** |
| Lemma S1 | 8.1 | 2: VALID | 3: PROVED |
| Theorem 10 (decorated plane trees) | 1.12 | 2: VALID WITH FIXES (G1 to G3) | 3: PROVED; in (a) the uniqueness with a correction of the statement (Remark U) |
| Corollary 11 (example) | 1.13 | 2: VALID | 3: PROVED |

No fatal error was found. No counterexample to a statement was found; the uniqueness in Theorem 10(a) was false as first stated (G1), because the levels of the vertices and the orientation were missing among the properties. It was still false after fix G1, because the levels at which the lines end were prescribed for 0 < t < l_e only and not at the ends of the folded edges; blind reader 3 found this and gave a counterexample and the correct statement (next section).

**Verified are all claims with both checks:** everything except Proposition 9, which has the hostile audit and the two paper audits. The supplement (Theorem 10, Lemma S1, Corollary 11) has both checks since 30 December 2026, 03:43 PT; it is (L)(e), (f) of the sheet.

## Fixes of the audits, and where they were carried out

The files of the constructor are kept as they were audited. "Paper" is `paper/pv-cauchy-arcs`, "sheet" is N054, parts (J) and (L).

| fix | content | carried out |
|---|---|---|
| audit 1, F1 | Theorem 4(b): uniqueness for every solution with the listed properties; complete text | paper, Theorem 1.5(b) and Section 5.4, Step 2 |
| audit 1, F2 | Theorem 4(e): in general position E determines the tree up to a factor; complete text | paper, Theorem 1.5(e) and end of Section 5.5 |
| audit 1, F3 (credit) | for connected E Theorem 4 is known: Tamrazov; Ortega-Cerdà and Pridhnani; Bishop | paper, Section 1.8; sheet, credit for (J) |
| audit 1, F4 = audit 2, F3 | Step 4 of Section 5: slits with one side only | the printed proof of Theorem 1.3 does not use this step; in the general case it is contained in Section 7.5, Step 2 |
| audit 1, C1, C4, C9 | common box; U₁ subharmonic; cut-offs | paper, Section 2.2, Lemma 2.2(i), (ii); Section 5.1 |
| audit 1, C2 | an edge consists of finitely many trajectories and zeros of Q | sheet, "Proofs of (J)"; the paper claims only that the edges are analytic |
| audit 1, C3 | Proposition 3, maximum principle | not needed; the printed proof is that of blind reader 1 |
| audit 1, C5, C6 | wording of two remarks | the remarks are not in the paper |
| audit 1, C7 = audit 2, F1; F2 | approximation: ν′ ≠ 0, the two closures | not needed; part (B) of the sheet is quoted |
| audit 1, C8 | (H,τ) and T determine each other | paper, Section 1.4, "The folded comb" |
| audit 1, C10 (credit) | Salimov, Ulyanov, Aleksandrov | paper, Section 1.8; sheet |
| audit 2, F4, F5, F6 | critical points in a gap; branches of V; one constant for all k | paper, Lemma 7.5(b), Lemma 7.2(a), Lemma 7.5(b) |
| audit 2, F7 | "found by Theorem 2 applied to subarcs" is no finite test | the sentence is not in the paper |
| audit 2, G1; blind reader 3, Remark U and Section 4, Step A | Theorem 10(a): among the properties are the orientation, the levels of the vertices, and the levels at which lines end for all t in [0, l_e], the ends included; new step in the proof: no folded edge has a piece without charge at one of its ends. Without the ends t = 0, l_e one measure has the properties for two different trees | paper, version 2, Theorem 1.12(a) and Section 8.2, "Uniqueness" (text by the integrator); sheet, (L)(e) |
| audit 2, G2, G3 | H_e on both passages for every t; the line λ | paper, version 2, Section 8.3, Steps 2 and 5 |
| audit 2, G4 | wording: step functions; "on finitely many disjoint real-analytic arcs" | paper, version 2, after Theorem 1.12 |
| audit 2, G5 (credit) | Biane; Bishop; Shapiro, Takemura and Tater; Lin and Rohde (preprint, not cited: general laminations) | paper, Section 1.8; sheet |

## Which proof is printed, and who has read it

The table in `paper/pv-cauchy-arcs/STATUS.md` says this for every statement. In short: for Theorem 1.3 the paper prints the algebraic proof of blind reader 1, which has been read by its author and by the integrator only; the texts of F1 and F2 have been read by auditor 1, who wrote them, and by the integrator only; Proposition 1.10 has the hostile audit and the integrator. The paper auditors should begin there.

## What it means for the problem

The panel of 30 December 2026 had named two things that were missing: (B) for finite unions of disjoint real-analytic arcs a condition on the arcs that decides whether they carry a positive solution, together with the solutions; (C) a condition that decides which folded combs belong to positive solutions, or a theorem that excludes such a description in a precise class.

*Given now:*
1. For solutions that **fill** given arcs: the decision is finite (Theorem 1.2), and all solutions are known (Theorems 1.2, 1.3).
2. For solutions that are only **carried** by given real-analytic arcs: infinitely many exactly if E contains p⁻¹(I); otherwise at most one for every set of charged arcs (Corollary 1.8); a linear test if dim N(E) ≤ 1 (Proposition 1.10).
3. All positive solutions that fill finite unions of arcs by free data (Theorem 1.5).
4. The same for all positive solutions on finite unions of disjoint real-analytic arcs, with any support: plane trees with functions (Theorem 1.12, version 2 of the paper).

*Not given:*
1. A decision for given real-analytic arcs without p⁻¹(I) in all cases: open if dim N(E′) ≥ 2 for the set E′ of the charged arcs and the solution does not fill E′.
2. Any description beyond the criterion (G) and the approximation (B) for positive solutions that are not carried by finitely many analytic arcs, for example those of (E)(b), and for solutions with infinitely many gaps on analytic arcs that meet.
3. Arcs that are smooth but not analytic, if the solution lives on a part of them.
4. Atoms.

Both hostile auditors describe the reach of the results in the same way (Section 9 of audit 1, Section 6 of audit 2).

## Related result that enters the sheet at the same time

Real-algebraic curves (`targets/pv-cauchy-measures-4/supplement_A.md`, Theorem 4 and Corollary 5): the hostile audit of 22 December 2026 had repaired three gaps and asked for a second reader. The second reader of 30 December 2026 checked the proof with the repairs line by line (VALID WITH FIXES, text only) and gave a proof of his own; he also proved that one real-analytic arc carries a positive solution only if it is a segment (`targets/pv-cauchy-measures-4/second_reader_supplement_A.md`). The sheet has these results as (E)(d) and (L)(a).

## Votes on the status

30 December 2026, version 2 of the sheet (with (J), (L)(a) to (d) and (E)(d); the supplement was announced): three of three readers "partial" (`catalog/recheck/panel_N054_v2_A.md`, `_B.md`, `_C.md`). Since then the supplement has passed both checks. No panel has voted since. *(Added later on 30 December 2026: the same three readers voted 3 of 3 for "solved, as an open-ended question, for finite positive measures" on version 3 of the sheet, see `targets/cauchy-transform-zero-7/AUDIT.md`.)*

## Paper audits and merger (30 December 2026)

Two independent audits of `paper/pv-cauchy-arcs`, version 1, both ACCEPT WITH FIXES (`AUDIT_paper_1.md`, `AUDIT_paper_2.md` in the folder of the paper); merged in version 1.1, final. Both auditors derived again all statements, among them Theorem 1.3, Theorem 1.5(b), the last sentence of (e), and Proposition 1.10, which only their authors and the integrator had read: correct. No theorem changed.

*Known before, found by the paper audits:*
1. The formula (1) for disjoint arcs: Muskhelishvili for Hölder continuous densities, Pritsker (2008), Lemma 3.1, for densities that are only integrable. New is the case of arcs that meet.
2. Existence and uniqueness in (3) can also be derived from Solynin (arXiv:2011.03855, Theorem 7) and Emel'yanov (2010) on quadratic differentials with given graph, lengths, heights and twists, and from Shapiro, Takemura and Tater (2012) and Baryshnikov and Shapiro (2021) on positive measures. New, as far as we know, is the parametrization by plane trees with free lengths.
3. By (1) and results of Martínez-Finkelshtein and Rakhmanov (2011) the measures in (3) are exactly the positive measures that are critical with respect to some finite set; for three given points these authors describe all of them, for more points a description is stated and proved in part.

## Paper audits of version 2 and merger (30 December 2026)

Two independent audits of the new Sections 1.7, 8 and 9 (the supplement), both ACCEPT WITH FIXES (`AUDIT_paper_v2_1.md`, `AUDIT_paper_v2_2.md` in the folder of the paper); merged in version 2.1, final. The proof of the uniqueness in Section 8.2, which only the integrator had read, was checked sentence by sentence by both auditors: correct. No theorem changed in substance. *Corrected:* Theorem 1.12(b) says now that ν is the image of ν_T under a map z ↦ az+b; Lemma 8.1 assumes h > −∞ on a dense set (without it its first statement is false; in the applications it holds); two short verifications were added (where the lines from infinity end; no critical point between a tip and the support). The author of the first of these audits is also the author of `audit_hostile_2.md`.

**Added on 30 December 2026, 10:27 PT.** N054 is partial again: the review of pull request #9 set the label back, because the problem includes complex measures; see the end of `targets/cauchy-transform-zero-7/AUDIT.md`.

**Added on 2026-12-30, 15:27 PT.** The complex measures are described now, too: Theorem 2 of the sheet N054 (`targets/cauchy-transform-zero-8/AUDIT.md`, `targets/cauchy-transform-zero-9/AUDIT.md`; for measures with atoms the equation itself remains at every atom). The solutions with a rational (𝒞ν)² belong there to surfaces that are glued from finitely many polygons. For the label of N054 see the end of `targets/cauchy-transform-zero-8/AUDIT.md`.

**Added on 2026-12-30, 22:55 PT.** N054 is solved since 30 December 2026, 22:17 PT, as an open-ended question, for all finite measures, positive or complex; the label with its limits and all votes are at the end of `targets/cauchy-transform-zero-12/AUDIT.md`. The statements on the label above describe the state at their time.

**Added on 2026-12-31, 06:30 PT.** N054 is partial again, see the end of `targets/cauchy-transform-zero-12/AUDIT.md`. No theorem has changed.
