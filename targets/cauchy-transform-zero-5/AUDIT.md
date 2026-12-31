Curated by Paata Ivanisvili

# AUDIT: target cauchy-transform-zero-5 (problem N054, all positive solutions without atoms and with compact support)

**What is claimed** (exact definitions in `DEFINITIONS.md`). ν is a positive measure without atoms, not 0, with compact support, and C(ν) = 0 ν-almost everywhere. *Theorem A:* ν has exactly one system of lines (H,Z) and exactly one comb (H,τ,J); the comb satisfies the axioms (C1) to (C5) and the condition (T), and Z is an embedding of it. *Theorem B:* every comb with (C1) to (C5) and (T) has an embedding, and for every embedding the image of dv/2π under the end map is such a measure ν, with this comb and this embedding. *Theorem C:* (a) so the measures correspond one-to-one to the pairs (comb with (T), embedding); (b) if supp ν lies on a compact connected set of finite length, the comb alone determines ν up to z ↦ az+b; (c) two solutions with the same comb differ by a map that is conformal off the support, and in general it is not affine; *Corollary:* ν lies on a line if and only if τ is a reflection. On the sheet this is Theorem 1.

## Files

| file | md5 | what |
|---|---|---|
| DEFINITIONS.md | 4b9e4df562220a7f094ca558e0b296f3 | definitions and statements, version 1 |
| constructor_A.md, constructor_B_existence.md, constructor_C.md | 73be0e1db2160ad8b851812629c71072, 8fd53d502bbcc51ab45acafc0bf2a7d9, 2a08fe22dfa526ca3a605d8668a44e79 | proofs. A as audited has the md5 ddae63bf7067d5c3c1f43934db78ed23; two sentences were made exact after that (3.2: arcwise connected sets; 4.4: the curve surrounds B(0,2R₀)). B and C are as audited |
| blind_statements_A.md, _B.md, _C.md | eddef524d2c5a033132808c805f3d5ee, 55381d1ea21e60104ea072f0811ed9bb, 59ba4a2ab60ca040cf9b2aada825841f | input of the blind readers |
| audit_hostile_A.md, _B.md, _C.md | 6c7c81ee05a487e87940b5bf0e8f29a8, 11ad8b5c8e9977fc89bee886bb9f741b, 8d916c35d5c160c01196f06cc62e750f | 03:54 to 04:16 PT, 30 December 2026; programs in code_audit_A/, _B/, _C/ |
| blind_reconstruction_A.md, _B.md, _C.md | dc4263a07327060484d226b9a61b3f00, 7dc6aabe711b1c50d370ccc892713b65, 5170eb5334d35d747c231bc68f039f1a | from 03:55 PT, level 1 (from the statements alone); B finished 04:24 PT, C 04:16 PT, A 04:33 PT. Until 31 December 2026 the folder had the state of A before the last saving (md5 ea195bc00c2822422c0fe742fd5d2afc); in the final version Step D of the uniqueness proof is written out, and Section 12 lists the points that decide the validity |
| LITERATURE.md, code_A/, code_B/ | | searches and test programs of the constructors |

Every one of A, B, C has one hostile audit and one blind reconstruction. No reader had seen the other report on the same theorem.

## Verdicts, claim by claim

| claim | hostile audit | blind reconstruction |
|---|---|---|
| Lemmas 1, 2 (𝒞ν(Z)Z_u = 1; J is the level of connection) | A: VALID, also under the hypothesis (T0) of Theorem B | used as given by the reader of B |
| Theorem A, existence of the lines and of the comb | VALID WITH FIXES (G1, G2: two small gaps, closed in the report) | PROVED, by a different proof (limit laws of the lines of solutions with finitely many arcs) |
| Theorem A, uniqueness | VALID | PROVED, by a different proof |
| Theorem A, (C1) to (C5), (T) | VALID | PROVED |
| Theorem B, existence of an embedding | VALID | PROVED |
| Theorem B, ∂_uZ ≠ 0 almost everywhere; no atoms | VALID | PROVED, by a shorter proof |
| Theorem B, every embedding gives a solution with this comb | VALID | PROVED |
| Theorem C(a) | VALID | PROVED |
| Theorem C(b) | VALID | PROVED, by a different and shorter proof |
| Theorem C(c) | VALID WITH FIXES (normalization of the example; measurability of f) | PROVED, with an explicit example |
| Corollary (lines) | VALID | PROVED |

No fatal error was found.

## Corrections

| no. | place | correction | carried out |
|---|---|---|---|
| A-G1 | constructor_A, (Q4) | the blow-up of U is normalized by the value U(x); the constant is controlled by Jensen's formula | paper |
| A-G2 | constructor_A, 4.3, proof of (T0) | the lower bound of \|A_b\| is used for the sets before the exceptional lines are removed | paper |
| A-F1 | constructor_A, Section 6, Remark 2 | on a line J(v,w) is the *supremum*, not the essential supremum, of the upper semicontinuous function H between \|v\| and \|w\| | sheet, "Older lists as special cases"; paper |
| A-F2 | constructor_A, Section 6, Remark 3 | typical solutions *with charges in a disc B* have the support cl B, and these have a comb by Theorem A; for supports that are not compact Theorem A says nothing | sheet, "What Theorem 1 does not decide"; paper |
| C-1 | constructor_C, last sentence of (c) and 5.2 | the comb H = 0, J = 0 belongs to the continua N of one fixed capacity; the other N have an equivalent comb | sheet, (M)(c) and "What Theorem 1 does not decide"; paper |
| C-2 | constructor_C, Section 2 | the map f between two solutions is measurable: it is continuous on a sequence of compact sets of full measure | paper |
| C-3, C-4 | constructor_C, Lemma 4(ii), Section 6, Remark 2 | equality in the count of the flux; the remark needs the connected set Γ, or a further argument | not needed: the printed proof of (b) is that of the blind reader |
| B-9.1 to 9.6 | constructor_B | wording and one reference (all cosmetic) | paper, where the text is used |

## Which conditions are needed

- (T) cannot be replaced by the weaker condition (T0) (all classes have positive length): in Section 8 of audit_hostile_B.md there is a comb with (T0) and without (T) whose embedding does not give a solution.
- (T0) cannot be omitted in Lemma 1 (example T1 in audit_hostile_A.md).
- The involution τ without fixed points is needed: for the circle, H = J = 0 and τ = id, all other conditions hold, and the measure is no solution.
- The finite length in Theorem C(b) is needed in some form: part (M)(c) of the sheet.

## What is used from other parts of the project

Theorem A uses the structure of the solutions, items (2) and (3) of the sheet (for positive measures the structure is a theorem of Tolsa). Theorem B uses part (G)(b) of the sheet for the last step; Section 7.4 of audit_hostile_B.md has another end of the proof that uses instead Tolsa's structure theorem and item (1) of the sheet. Theorem C uses A and B. All these results have both checks and are in papers with two paper audits.

## Which proof is printed (paper/cauchy-combs, final, version 1.2)

Theorem A: constructor, with G1 and G2. Theorem B: existence by random points (blind reader), ∂_uZ ≠ 0 (blind reader), blow-up and equation (constructor). Theorem C: blind reader (the identity f·𝒞ν₁ = m + 𝒞(fν₁) and the same for f²). STATUS.md of the paper says who has read which printed proof.

## What it means for the problem

*Given:* for positive measures without atoms and with compact support a list: every such solution is in it, the items are characterized by conditions on three functions on a circle, and the comb together with the embedding determines the solution.
*Not given:* a description of all embeddings of a given comb; a decision whether a given set carries a solution; supports that are not compact; atoms; complex measures.
The label is decided by a panel. The sheet for the panel is written without a proposal.

## Literature

No earlier statement of Theorems A, B, C was found by the constructor (five searches, LITERATURE.md), by the auditors, and by the integrator. For what is close see the credits for Theorem 1 on the sheet: Melnikov, Poltoratski and Volberg; Eremenko and Yuditskii; Brelot and Choquet; Lin and Rohde; Ahlfors and Beurling; and the credits for part (J).

## Recorded

30 December 2026, 04:48 PT. Published in commit efcd7647c (04:44 PT). Entered: `problems.yaml` (N054; its target is this folder now), `catalog/openness/B_riesz.md`, `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N054 stays **partial** until three readers vote on the general version; literature status STILL OPEN; no count changed.

**Added on 30 December 2026, 06:26 PT.** The theorem of this folder (no atoms, compact support) is a special case of the theorem in `targets/cauchy-transform-zero-7` now, which is Theorem 1 of the sheet. The paper `cauchy-combs` is on the branch (version 1, at that time a draft, commit e59b43d0e); it has complete proofs, and the case of this folder is its Corollary 1.9. *(Added later on the same day: the paper is final, version 1.2, after two independent paper audits of every part. Three of three readers voted for "solved, as an open-ended question, for finite positive measures", see `targets/cauchy-transform-zero-7/AUDIT.md`.)*

**Added on 30 December 2026, 10:27 PT.** N054 is partial again: the review of pull request #9 set the label back, because the problem includes complex measures; see the end of `targets/cauchy-transform-zero-7/AUDIT.md`.

**Added on 2026-12-30, 15:27 PT.** The complex measures, which this file lists under "Not given", are described now: Theorem 2 of the sheet N054 (`targets/cauchy-transform-zero-8/AUDIT.md`, `targets/cauchy-transform-zero-9/AUDIT.md`; for measures with atoms the equation itself remains at every atom). For the label of N054 see the end of `targets/cauchy-transform-zero-8/AUDIT.md`.

**Added on 2026-12-30, 22:55 PT.** N054 is solved since 30 December 2026, 22:17 PT, as an open-ended question, for all finite measures, positive or complex; the label with its limits and all votes are at the end of `targets/cauchy-transform-zero-12/AUDIT.md`. The statements on the label above describe the state at their time.

**Added on 2026-12-31, 06:30 PT.** N054 is partial again, see the end of `targets/cauchy-transform-zero-12/AUDIT.md`. No theorem has changed.
