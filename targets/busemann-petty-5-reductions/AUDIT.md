Curated by Paata Ivanisvili

# AUDIT — target `busemann-petty-5-reductions` (N112, the fifth Busemann–Petty problem; 22 December 2026, PT)

**What it is.** Statements about all solutions K of h_K(u)·|K∩u^⊥| = C (all unit vectors u), and an explicit body in ℝ³ that answers a printed question. The problem itself stays open. Earlier verified results on N112: `targets/busemann-petty-5-8/AUDIT.md` (items (i)–(vii) of the sheet) and `targets/busemann-petty-8-revolution/AUDIT.md` (item (viii)).

## Claims (ψ = h_{ΠK} − C‖·‖_K)

- **A** (n ≥ 3): the formula for ψ, ψ ≥ 0, the identity ∫F(‖x‖_K)dD²ψ = 0, and: K is an ellipsoid ⇔ ψ = 0 ⇔ Σm_ij∂_i∂_jψ has a constant sign for some positive definite (m_ij).
- **B** (n = 3): C(C − ¾|K|) ≥ ∫_Kψ ≥ 0 and C < 0.886|K|; Problem 5 in ℝ³ ⇔ C ≤ ¾|K| for all solutions. Input: Fei's inequality ∫_Kh_{Π(IK)°} ≤ 1, called (F) below.
- **C** (n = 3): a polytope with 38 vertices and min_uh_K(u)|K∩u^⊥| = (2191455/2921182)|K| > ¾|K|.
- **D** (n ≥ 3): ∫Φ(‖x‖_K)ψ dΔ_M(‖x‖_K^{1−n}) = 0; an explicit uniqueness region.
- **E**: every solution satisfies 𝓔 ⊂ K ⊂ √6·𝓔 for an ellipsoid 𝓔; in ℝ³ 𝓔 ⊂ K ⊂ 1.3·𝓔.

## Files

| File | md5 |
|---|---|
| `constructor_A.md` (A, B, C), as audited | 3443450b81a223a15113c9b6a61c394a |
| `constructor_A.md` with the section "Errata after the audit" | 8fad15e3c4576e98b95333d838545a6d |
| `constructor_A2.md` (D, E), as audited | dabb4612d7c3d35a241fcabe4fb2ce44 |
| `constructor_A2.md` with the section "Errata after the audit" | 365b0fec51251c44b3296e93f85308fa |
| `audit_hostile_A.md` | 6d92c60782cd0cd7eaaba2cc143b298b |
| `audit_hostile_A2.md` | 81a8e375c38c6d1ea6d1e35aef0faf44 |
| `blind_statements_A.md` | dbcdeac84346d286d93166d97962df0b |
| `blind_statements_A2.md` | 07d21fbd9fb4996a3e91fb941b20512c |
| `blind_reconstruction_A.md` | 4be7938d3d20c39ba715589f192e0d68 |
| `blind_reconstruction_A2.md` | d4c5d405a2b23c9b59562ab314dca09a |

`code_A/`, `code_audit_A/` and `code_blind_A/` are evidence. Only Theorem C and the constant 1.3 in E use exact rational arithmetic; each of these computations was done by two independent programs, and the values in C also by hand.

## Checks

| Check | Time (PT) | A | B | C | D | E |
|---|---|---|---|---|---|---|
| Hostile audit (`audit_hostile_A.md`, `audit_hostile_A2.md`) | 00:18; 00:24 | VALID WITH FIXES (credit) | VALID | VALID WITH FIXES (references) | VALID | VALID (credit for √6) |
| Blind reconstruction, level 1 (bc-5715312b; `blind_reconstruction_A.md`, `blind_reconstruction_A2.md`) | 00:17; 00:27 (final versions about 00:32) | VALID, own proof | VALID, own proof | VALID, own proof and program | VALID, own proof | VALID, own proof |

- The hostile auditor opened the blind reports only after both audit reports were finished. The recorder read the versions with md5 b3db8de4d90c4fe88db1aa2be56a44e1 and e8d281591245e456ec493d198a91d3b2; the final versions (table above) add sources, literature and one more numerical test and make some wording clearer. No verdict and no proof step changed (compared by the recorder).
- Fei's own proof of (F) was checked by the constructor (Section 3 of `constructor_A.md` follows it) and by the hostile auditor. The blind reader could not open the deposit; the proof in the blind report is independent of it.
- The blind reconstruction gives two additions that are used on the sheet: a second proof of (F), with an exact formula for 1 − ∫_Kh_{Π(IK)°} as an integral of squares (Section 6 of the first report), and the weaker condition θ² < n/(n−1) in (D3) (Section 4 of the second report). Both were checked line by line by the recorder, who is the hostile auditor: no gap.

## Fixes

| Fix | Where applied |
|---|---|
| "ψ ≥ 0, and ψ = 0 only for ellipsoids" is a theorem of Petty (inclusion) and Martini 1989 (equality case) for all symmetric bodies | errata A 1; sheet, "Two reductions" (a), and credits |
| Theorem C answers Problem 5.2 a) of Mustafaev 2006 and Problem 5 of Martini–Mustafaev 2010 for d = 3 | errata A 2; sheet, item (ix), with the quotation |
| Related deposit of Badalov, 2 December 2026 | errata A 3; sheet, item (ix) |
| ψ ≥ 0 and the identity also hold for the cube, with ψ ≠ 0 | errata A 4; sheet, item (x)(a) |
| The false theorem of 2011 with Fei's theorem would settle Problem 5 in ℝ³; credit for the rhombic dodecahedron | errata A 5; sheet, item (ix) and credits |
| The constant √6 is Hensley's; John's theorem for n ≤ 6 | errata A2 1, 2; sheet, item (x)(c) |
| Better constant in (D3); C < 0.886\|K\| not needed for 1.3; definitions; time | errata A2 3–6; sheet, item (x)(b), (c) |

## Known and new

- **Known:** ψ ≥ 0 and its equality case (Petty; Martini); (F) (F. D. Fei, December 2026, unrefereed); the comparison of central sections with an ellipsoid, constant √6 (Hensley 1980). The upper bound for C combines two known inequalities. The equivalence with C ≤ ¾|K| was already on the sheet, conditional on Fei's theorem.
- **New as far as we can tell:** Theorem C; the identity in A and the criterion by the sign of Σm_ij∂_i∂_jψ; the inequality with ∫_Kψ in B; D; the constant 1.3 in E.
- Martini 1989, Petty 1952 and Thompson 1993 were not seen; they are quoted from later papers (list in `audit_hostile_A.md`, S1 and Section 7).

## What stays open

The fifth Busemann–Petty problem for bodies without the symmetries of item (viii); in ℝ³ it is equivalent to C ≤ ¾|K| for all solutions. Mustafaev's question for d ≥ 4. The largest value of min_uh_K(u)|K∩u^⊥|/|K| in ℝ³.

## Earlier papers

Items (ix) and (x) make no statement in `paper/busemann-petty-5` or `paper/busemann-petty-revolution` outdated. Independently of this target: `paper/busemann-petty-5/main.tex` (version 5), Section "Open problems" (lines 1339, 1343, 1349) and line 594, still calls bodies of revolution in ℝ³ and in odd dimensions n ≥ 5 open; this was settled by item (viii), see `paper/busemann-petty-revolution`.

## Verdict (22 December 2026, 00:35 PT): VERIFIED

Recorded on the sheet N112 (partial result) as items (ix) and (x). Not contained in a paper.

## Dated note, 2026-12-30 05:37 PT
Problem 5 of Busemann and Petty is solved in the literature for every n ≥ 3: S. Shao, arXiv:2612.41854v1 (submitted on 24 December 2026, 23:00 PT; unrefereed; computer-assisted), Theorem 1.1. Two readers of this project checked the proof independently, repaired one wrong constant (90 ≤ n ≤ 164) and, because the data of the computer tests are not public, the project proved n = 3, 4 and n ≥ 14 again with own certificates (`catalog/recheck/deep_check_N112_A.md`, `catalog/recheck/deep_check_N112_B.md`, `catalog/recheck/code_deep_check_N112_A/`). The statements of this record about all solutions are contained in that result; they are earlier (22 December), with other proofs. The explicit body in ℝ³ that answers a printed question is not affected. N112 is now listed as solved in the literature.
