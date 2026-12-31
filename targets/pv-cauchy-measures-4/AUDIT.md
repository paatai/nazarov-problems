Curated by Paata Ivanisvili

# AUDIT — target `pv-cauchy-measures-4` (N054; 22 December 2026, PT)

Fourth target on N054 (measures in ℂ whose principal-value Cauchy transform vanishes almost everywhere on the measure). Question treated: which rectifiable sets carry a non-zero positive solution without atoms? Earlier targets: `pv-cauchy-measures-3`, `pv-cauchy-measures-2`, `cauchy-pv-zero-density` (used as verified).

## Verdict (22 December 2026, 13:40 PT)

**Main part (Theorems 1, 2, Corollary 3): VERIFIED. Supplement: only partly verified; the main direction of Theorem 4 is NOT verified. N054 stays PARTIAL.**

A *positive solution* is a finite measure ν ≥ 0, ν ≠ 0, without atoms, with C(ν) = 0 ν-almost everywhere. A *c-arc* is an arc of a circle with the centre 0. p^*ν_0 = ∫Σ_{p(w)=t}δ_w dν_0(t).

| Claim | Hostile audit | Blind reconstruction (level 1) | On the sheet |
|---|---|---|---|
| Theorem 1: a short c-arc becomes the carrier of a positive solution after adding countably many c-arcs of total length < ε | VALID | VALID, own proof | (E)(b) |
| Theorem 1: no finite union of c-arcs carries a positive solution | VALID | VALID, own proof | (E)(b) |
| Theorem 2 (a), (b), (c): compact sets K_T for trees T; K_T carries a positive solution if and only if T has an infinite branch | VALID | VALID, own proof | proof of (E)(a) |
| Corollary 3: the compact sets that carry a positive solution form a complete analytic, hence non-Borel, family; no Borel criterion also among the compact sets of finite length on countably many circles with the centre 0 | VALID | VALID, own proof | (E)(a) |
| Theorem 4, converse: p^*ν_0 is a positive solution | VALID | VALID, own proof | (E)(c) |
| Corollary 5 (a), (b), (c), "if" | VALID | VALID, own proof | (E)(c) |
| Conics: an ellipse, a parabola or a hyperbola contains a full preimage p^{-1}(I) only if it is a rectangular hyperbola | VALID | VALID, own proof (Section 9.5) | (E)(c) |
| **Theorem 4, main direction:** a positive solution with compact support on a real-algebraic curve is p^*ν_0 | VALID WITH FIXES: three gaps G1–G3, repaired by the auditor | **NOT RECONSTRUCTED** | **no** |
| **Corollary 5 (a), (b), (c), "only if"** | VALID, given Theorem 4 | proved only under the assumption of Theorem 4 | **no** |

*Remark on the order to record.* It said that the blind reconstruction confirms all statements of the supplement. The report on file (md5 c83d3e9ea6ea8625a44f52701e2efffe, last change 12:56 PT; the same version in the repository) says what is in the table. The record follows the report. If there is a later version, the last two lines have to be changed.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | ec2ae517065da217c9180bdcc15eb6c6 at the audit; now 970f029a220d63d80a719b306c9dd961 (new last section "Errata after the audit") | Theorems 1, 2, Corollary 3 |
| `supplement_A.md` | 98425b432334849516086c3f631bed00 at the audit; now 9c33a2458a0484e5166aa975e56b29fb (new last section "Errata after the audit", with G1–G3) | Theorem 4, Corollary 5 |
| `blind_statements_A.md`, `blind_statements_supplement_A.md` | 6cc9c8c00d8e2393aa37b981dcfebefe, 6e5de8b9f317aecab0b8192db5e775f7 | statements for the blind reader |
| `blind_hints_A.md`, `blind_hints_supplement_A.md` | 1c65042b029e40ced58cc555f7008bbf, 116bbc3b2247cd3a43c43cb66b184a17 | hints; not opened by the blind reader, according to his report |
| `audit_hostile_A.md` | 905d3f9d6a7fcede8684d497aac60d3b | hostile audit of the main part |
| `audit_hostile_supplement_A.md` | 00773e436d971630c02d827db7216c33 | hostile audit of the supplement |
| `blind_reconstruction_A.md` | c83d3e9ea6ea8625a44f52701e2efffe | blind reconstruction: Sections 1–7 main part, Section 9 supplement |

`code_A/`, `code_audit_A/`, `code_blind_A/` are numerical evidence; no proof uses them.

## Checks

1. *Hostile audits* (10:39–11:19 PT; the blind report existed from 10:53 PT on and was not opened by the auditor before both audits were final). Main part: no gap. Attacked: principal values at accumulation points of the arcs, positivity, the convergence, the lemma on charged circles (several arcs, full circles), the length of the closure, trees without infinite branch for *every* positive solution on K_T, the Borel map, and that the set of pairs (K,ν) is Borel. Supplement: three gaps in Lemmas S3 and S7, repaired in Section 3 of the audit.
2. *Blind reconstruction, level 1.* Main part (proofs written down at 10:53 PT): a different construction; mass is only added, the densities on the old arcs are never changed, and the principal value is shown to vanish at every point of every arc except the end points. Supplement (12:55 PT): see the table. For the main direction of Theorem 4 the report contains a sketch and names the missing step: the finiteness of the group of rotations at infinity. This is Lemma S7 of the supplement, the place of the gap G3.
3. *Recorder*, who is also the hostile auditor: Sections 1–7 and 9 of the blind report were read once, 13:35–13:37 PT, no gap found; checked in detail: Lemma 2 (signs, non-negativity), the fixed point in Proposition 3, the choice of the weights, Lemma 4, (6.2), and the argument on conics.

## For the panel: what is answered, what is open

*Decision of the panel (22 December 2026, 14:26 PT):* N054 stays **partial**, by three votes of three (`catalog/recheck/panel_4.md`, `panel_5.md`, `panel_6.md`), as in the first vote of that morning (`panel_N054_1.md` to `panel_N054_3.md`). (Added to this record at 21:43 PT.)

The sources ask for a characterization of the *measures*. Jaye and Nazarov: finite measures, "measure" means non-negative, atoms are not excluded. Melnikov, Poltoratski and Volberg (p. 290): complex measures without atoms.

**Answered (both checks positive).**
1. *Structure of all solutions:* point masses and a density on a countably 1-rectifiable set.
2. *Complex solutions without atoms.* Carriers: exactly the Borel sets that are not purely unrectifiable. Measures: exactly the limits in total variation of explicit algebraic solutions, also for a given rectifiable set of finite length. This is a description by approximation, not a parametrization.
3. *Positive solutions without atoms on a line.* Carriers: exactly the sets of positive length. Measures: a formula and a geometric criterion; this answers the question on p. 306 of the paper of 2008.
4. *Positive solutions without atoms in the plane.* Measures: exactly the limits of positive explicit solutions after small motions of the plane (approximation). Carriers: **in general there is no Borel criterion** (Corollary 3).

**Open.**
1. *Solutions with atoms,* positive or complex. No result of this target concerns them.
2. *A description of the positive solutions without atoms off a line beyond approximation.* Corollary 3 does not show that there is none: it is about the sets, while the positive solutions themselves form a Borel set of measures; and for the sets it excludes Borel conditions only, not a characterization by the existence of a measure with a geometric property (as in Tolsa's theorem on removable sets).
3. *Explicit answers for special classes of sets:* one C^∞ arc, finite unions of smooth arcs, subsets of real-algebraic curves. Corollary 3 says nothing about finite unions of arcs. Known in this direction: subsets of the boundary of a convex set (only if a part of positive length lies on a line); sets that contain a full polynomial preimage p^{-1}(E_0), |E_0| > 0, do carry positive solutions; finite unions of arcs of concentric circles do not.

**Written, but not verified; please do not count it as answered.**
- *Real-algebraic curves* (main direction of Theorem 4): there are no other examples than the polynomial preimages. One reader (hostile audit), with three repairs that nobody else has read. If it is confirmed, the part "subsets of real-algebraic curves" of the open point 3 is answered for bounded sets. The open points 1 and 2 do not change.
- *One real-analytic arc* carries a positive solution only if it is a segment: three proofs in notes (`catalog/recheck/panel_N054_1_remark.md`, `panel_N054_3_remark.md`, and Section 5 of `audit_hostile_supplement_A.md`); no audit of any of them.

*An opinion on the label* is in Section 8 of `audit_hostile_A.md` (partial, about 70 %). It was written before the blind report was read, and it counts real-algebraic curves as settled; this part of it is not supported by the record.

## Fixes

Main part F1–F7, supplement G1–G3 and F1–F3: errata at the end of the two files; the sheet follows them. F8 of the main audit (continuous instead of Borel) is not used, since it has one reader only.

## Not verified: not on the sheet, not part of the record

- The two last lines of the table above.
- `audit_hostile_A.md`, Section 6: T ↦ K_T is continuous and injective (S1); the compact sets that carry non-zero complex solutions without atoms form an F_σ set (S2).
- `audit_hostile_supplement_A.md`, Section 5: one real-analytic arc.
- The "dual form" in Section 10 of `constructor_A.md`.
- From the previous target: Proposition M, Remark A, and the second proof of Theorem 3(b) in `pv-cauchy-measures-3/audit_hostile_A.md`.

## Known and new

Known: the sets of trees with an infinite branch are complete analytic (Kechris, Theorem 27.1); non-Borel answers to other characterization problems (sets of uniqueness: Kaufman, Solovay; conformal removability: Bishop, 2026); harmonic measures of polynomial preimages of intervals.
New as far as we can tell (hostile audit; the blind reader made no literature search): Theorems 1 and 2, Corollary 3.

## Recorded: N054 stays partial

The sheet has the new part (E) and, at the end of "Our progress", the section "What is answered, and what is open". Parts (A)–(D) and items (1)–(5) are unchanged, except that the remark on polynomial preimages under "What remains open" (hostile audit only) is replaced by (E)(c), which now has both checks.

## Sentences that become outdated (not changed)

- `paper/pv-cauchy-structure/main.tex`, "Open questions": "We also do not know which rectifiable sets carry positive solutions." See Corollary 3. *(Done on 22 December 2026, 19:35 PT: dated note at the end of Section 10.)*
- `targets/pv-cauchy-measures-3/AUDIT.md`, "Open: (i) which rectifiable sets carry a non-zero positive solution without atoms": see Corollary 3 for the general case.

## Addition of 30 December 2026: the supplement has a second reader

Object: `supplement_A.md`, Theorem 4 (main direction: every positive solution with compact support on a real-algebraic curve is p^*ν₀) and Corollary 5, "only if". The record above asked for a second reader of Lemmas S2 to S7 together with the repairs G1 to G3. His report is `second_reader_supplement_A.md` (md5 30f9093074f099bbc5a90325e02b2ff0; programs in `code_second_reader/`).

- He first found a proof of his own from the statement (Part A) and then read the text line by line. **Verdict: VALID WITH FIXES (text only).** The repairs G1 to G3 are correct and complete; two sentences of Lemma S7 have to be replaced (items 1 and 4 of his Part D, now in the errata of `supplement_A.md`).
- He also proves (Part B): *a real-analytic arc that carries a positive solution without atoms and with compact support is a segment.* Hostile audit 2 of `cauchy-transform-zero-4` confirms this statement as the case of one arc.

**So the main direction of Theorem 4 and Corollary 5 are now verified** (hostile audit with repairs, second reader with an independent proof). They are on the sheet as (E)(d), the statement on one arc as (L)(a). The lines above that say "not verified" describe the state of 22 December 2026.

Credit to be added (Part E of the report): the case of the equilibrium measure of a full arc follows from Stahl's theorem on the S-property, see Christiansen, Eichinger and Rubin, Constr. Approx. 62 (2025), Section 2; it is on the sheet.

**Added on 2026-12-30, 22:55 PT.** N054 is solved since 30 December 2026, 22:17 PT, as an open-ended question, for all finite measures, positive or complex; the label with its limits and all votes are at the end of `targets/cauchy-transform-zero-12/AUDIT.md`. The statements on the label above describe the state at their time.

**Added on 2026-12-31, 06:30 PT.** N054 is partial again, see the end of `targets/cauchy-transform-zero-12/AUDIT.md`. No theorem has changed.
