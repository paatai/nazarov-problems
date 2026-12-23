Curated by Paata Ivanisvili

**22 December 2026, 19:35 PT: one credit added.** Section 1.4 now mentions a related known statement on conditioned Brownian motion in simply connected planar domains: P. S. Griffin, T. R. McConnell and G. Verchota, Ann. Inst. H. Poincaré Probab. Statist. 29 (1993), 229–249, Theorem 2.1 and the remark after it. New reference [GMV93]. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `173bb5a2ae4cf56fee2e2131e7e1ff82`, `main.pdf` md5 `1779adb5bca46643b714a15739a4d858`, 45 pages. The text before (commit 807d3bcb): `main.tex` md5 `73f2d6017759727cc1a5d3f179ec8906`, `main.pdf` md5 `b4d3cb415c7f3aeabba360c7dc1048e7`. Other md5 sums and page numbers in this file are older.

# STATUS: paper/skeleton-topology

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

Version 3, 22 December 2026, 02:45 PT.

- Title: "On the topology of the skeleton of the gradient flow of the Gaussian entire function potential", 45 pp. Problem N068 (Nazarov, Sodin and Volberg, Question 12.5).
- `main.tex` md5 73f2d6017759727cc1a5d3f179ec8906, `main.pdf` md5 b4d3cb415c7f3aeabba360c7dc1048e7. Four pdflatex runs; no errors, warnings, undefined references, overfull or underfull boxes; no auxiliary files here.
- Paper audits of version 3 (audited `main.tex` md5 1e87f2c32cccc4dfd86e42ea29f9a6e8, 44 pp.): `AUDIT_paper_1_v3.md` md5 5152664e7674b48afebace6982a8b6cc, ACCEPT WITH FIXES (6 minor); `AUDIT_paper_2_v3.md` md5 3714d73e3f84f3d3efe6a456183f7bd1, ACCEPT WITH FIXES (7 minor).
  All 13 fixes are applied; for the three places that both audits correct (Proposition 2.4, Remarks 2.3 and 5.7) the two texts are combined. List of the changes: `REVISIONS.md`, last section.
- Remark 2.7 (metrics of nonpositive curvature) is the optional proposition of auditor 1 (`code_audit1_v3/optional_curvature.diff`), stated as a remark with its complete proof. It has two readers: auditor 1 (author of the proof) and the writer of this paper, who checked every step
  and tested the statement by an independent quadrature for 400 densities. It answers the question that stood in Section 12(3).
- The theorem on the sphere (simply connected domains of area at most 2π) is **not** cited: the wording of `code_audit2_v3/without_iva3.diff` is used ("Partial answers are given in [Iva3]", Section 12(4)), which is true for every version of `paper/sphere-skeletons`. When version 3 of that paper is final, the two
  sentences may be restored (optional).
- Version 2 (33 pp., `main.tex` md5 dfc8bf41a9472a4df3626cd78c689622) passed two paper audits: `git show b80cef96:paper/skeleton-topology/main.tex`; its status file is `STATUS_v2.md`. The files `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `AUDIT_paper_*_v2.md` and
  `code_audit*_v2/` belong to versions 1 and 2. What changed, with a table of old and new numbers: `REVISIONS.md`, last section.

## 1. Main statements and what has been checked
"Audit" = hostile audit, "blind" = blind reconstruction.

| Paper | Sheet N068 | Checks of the result | Proof that is printed |
|---|---|---|---|
| Theorem 1.5 (one sink: no critical point, V decreases along geodesics to the sink, gradient at least half of the conformal radius) | Theorem A | target `skeleton-topology-2`: audit VALID, blind VALID | the identity of Proposition 2.2 (found by the blind reader and by the auditor independently) |
| Proposition 2.4 (classical form) | used in Theorem B | audit VALID, blind VALID | as in the blind reconstruction; C¹ boundary off the sink |
| Theorem 1.6 (degree at least two; every bulb contains a zero) | Theorem B | audit VALID, blind VALID | (a) from Proposition 2.4; (b) from (a) and Theorem 1.4(b), new arrangement |
| Theorem 1.7 (isthmuses; degree two; infinitely many of both) | Theorem C | audit VALID, blind VALID | the constructor's two explicit functions; persistence lemmas written anew |
| Theorem 1.13 (finite subgraphs) | Theorem D | target `skeleton-configurations`: audit VALID WITH FIXES (one definition), blind VALID | a third proof (`skeleton-topology-2/audit_hostile_A.md`, §7), read by a second reader (`check_additions_B.md`: VALID) and written out in full here |
| Theorems 1.4, 1.8, 1.9, 1.11, Proposition 1.10, Corollary 1.12 | "Earlier results" | target `skeleton-topology`; two paper audits of version 2 | text of version 2 (see `REVISIONS.md` for the few edits) |
| Section 12(4), "Partial answers are given in [Iva3]" | (problem N069) | – | `paper/sphere-skeletons`, any version |

## 2. Statements that only one person had checked before the paper audits
Both paper auditors read the following proofs line by line; verdict for each of them: complete and correct (with the fixes to items 3 and 4 that are now in the text). Remark 5.8 was also confirmed by two further programs of the auditors.
1. **Remark 5.8** (a bulb with exactly one zero; computer-assisted). The data come from `skeleton-topology-2/audit_hostile_A.md`, §6.3; `AUDIT.md` there said "not yet checked; not on the sheet" until 22 December 2026, 20:23 PT. The remark contains a complete proof that
   uses `code/cert_bulb.py` (new). The proof of injectivity in the paper (Kaplan's criterion, ball arithmetic) is new too. Theorem 1.6(a) is called sharp only with reference to this remark, and Section 12(1) mentions it.
2. **Remark 2.6** (the constant ½ is best possible).
3. **Remark 5.7** (multiply connected domains). The audit had only numerical examples with one hole.
4. Remark 2.3: the extension to densities Σ|Φ_k′|² was confirmed by the second reader; the two classes of surfaces (hyperbolic plane, minimal disks) are elementary, but before the paper audits nobody else had read the formulas.
5. Proposition 2.5(b), (c): the same computation is in `skeleton-sphere-pendant` (caps of area larger than 3π), VALID in both checks; the wording for densities is new.
6. Section 11 as a text: the mean value argument for q ≤ Cη² in Lemma 11.3(a), the C²-perturbation built into Proposition 11.4, the equivalence by the rotation principle, and the choice of the disks and paths in Section 11.5.
7. Section 4.2, proof of Theorem 1.6(b), and Lemma 5.6: complete proofs in an arrangement that differs from the reports.

## 3. Where a referee may look first
- Proposition 2.2 with the limit N → ∞; Proposition 2.4, Steps 1 to 4 (no assumption on the boundary at the sink).
- Theorem 1.6(b): the claim K ∩ Q = σ_* ∪ {m}, and the end of the proof.
- Lemmas 5.1 to 5.3; Proposition 5.4 (signs of the three terms of u′, value of u″(0)); Proposition 5.5 (the bound for k and the order: r, θ, then δ).
- Lemma 11.1 (κ is smooth off the disks D(v,ρ)), Lemma 11.2, Lemma 11.3; in Proposition 11.4 the order of the choices: first ς, then η.
- Section 1.2: the reading of the question (patches), and the sentence that the answer is different for finite subgraphs.
- Sections 3, 7, 8 and 9 are text of version 2 and need only a check of the cross-references.

## 4. Sources (md5)
`targets/skeleton-topology-2/`: `constructor_A.md` 62598a9171a91e8aebcc757efc83ccaa, `constructor_A2.md` 4e0a785bd746db824cff2a4cd15385fc, `audit_hostile_A.md` 182c15302417ff829758e6bcb8c165bd, `blind_reconstruction_A.md`
92d5f964661754bacca014c898b9fc6f, `check_additions_B.md` 2ecc0a9aa02cf05d545d967e3208d0e2, `AUDIT.md` f3cd0de80d11dd910cca1841649ac37c.
`targets/skeleton-configurations/`: `constructor_A.md` 5c8e9b16431bf6731cf4dd942e459446, `audit_hostile_A.md` e4d5a49b4ecffe2a4ce78dba014e59d3, `blind_reconstruction_A.md` 06e50d264f642d3370acb4054b30b8f7, `AUDIT.md`
efd3e8118dd259b5469d028383a780c1, `PAPER_SNIPPET.md` ebd227664348fa745053d0fc6b9d7813 (its points are in the paper; the printed proof is the third one, not the recommended one, because it is the shortest).
`targets/skeleton-sphere-pendant/`: `constructor_A.md` 6bef601cbe4a9daa7493ab7825fb6d67, `audit_hostile_A.md` b82557e5005749d4048f43a6cc60f7d5, `blind_reconstruction_A.md` 24b093d9a27ba4d870fab521ddaa92b8.
All fixes that the audits require for these statements are in the text: the reading of the question, credit for degree two ([Iva1, §§8, 11]), "need not be induced", "at least k zeros", the references [JJT91] and [AGM01].

## 5. Literature
Statements compared with the source for this version: [JJT91, Theorems A and B], [AGM01, Proposition 2], [Kap52, Theorems 1 and 2], [Iva1] (all numbers against its version 1.1). [Pom92]: theorem numbers as in the blind
reconstruction, not compared with the book again. [Li26], [DJYZ26], [DJY26]: abstracts read here, main theorems also read by the auditors. The other references are those of version 2. The bibliographic data of all new references were checked.

## 6. Programs
`python3 cert_bulb.py` in `code/` (python-flint; a few seconds) must end with "RESULT: CERTIFIED". The programs for Theorems 1.9(c) and 1.11 are those of version 2 with new section numbers in the comments; see `REVISIONS.md`.
Floating-point tests made while the text was written (not in the paper): Theorem 1.5(b) against quadrature of (2.3) for 3000 random conformal data, Proposition 5.4, the constants of Proposition 5.5, the formulas of Remarks 2.6 and 5.8.

## 7. Consequences elsewhere
- Corollary 1.12 (cited in `paper/gef-basins`) and Theorem 1.4 (cited in `paper/sphere-skeletons`) keep their numbers. `paper/sphere-skeletons` also cites "Section 2.4" (plane topology), which is now Section 3.4: to be changed in its next version.
- Sheet N068: its list of earlier results quotes the numbers of version 2, and its line on the paper says "version 2, 33 pp."; both are changed on 22 December 2026 (table in `REVISIONS.md`).
- The prepared copy in `/tmp/coord/prepared_old_papers/skeleton-topology/` must not be applied.
