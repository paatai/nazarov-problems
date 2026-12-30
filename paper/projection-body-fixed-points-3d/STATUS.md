Curated by Paata Ivanisvili

**29 December 2026, 15:10 PT: version 1.2.**

Section 1.3 ("A reduction in every dimension") and Section 1.5: a later preprint of O. Abas (27 December 2026, DOI 10.5281/zenodo.25693580, not refereed; proof of its Theorem 1 read by two readers of this project, no gap found) proves for every d ≥ 3 that each solution is a linear image of a product of segments, planar bodies and real-analytic solutions with positive curvature; for d = 3 this contains Theorem 1 of this paper. A second preprint (DOI 10.5281/zenodo.25693637, not checked by us) treats the solutions near an ellipsoid in every dimension. Two new references. The public repository github.com/aadrianvv/kiwi-math-slopdrop is no longer accessible (error 404 on 28 and 29 December 2026). The reference to it now says so; commit and date are kept. Nothing else changed. No theorem, proof or number of a statement changed. **The new sentences were not read by the paper auditors.** The paper stays FINAL. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `33d4b5bbe323cb51985baeca87a2e882`, `main.pdf` md5 `001c2191096e79bfcb70993e75af12d1`, 17 pages (as before). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `0e1c2564e176a0de6c8ad55341d039da`, `main.pdf` md5 `93e4db0acba5f5cb623aefae0d7193d8`; the md5 sums and page numbers further below belong to it or to older versions.

**28 December 2026, 12:25 PT: version 1.1.** Section 1.3 ("A reduction in every dimension") and Section 1.5 (d ≥ 4): the proof in the text of A. Vázquez of 18 December 2026 was read line by line by two automated readers of this project, no gap found; "which we have not checked" and "if the proof is right" are removed. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `0e1c2564e176a0de6c8ad55341d039da`, `main.pdf` md5 `93e4db0acba5f5cb623aefae0d7193d8`, 17 pages.

**22 December 2026, 19:39 PT: three status sentences.** "The constant": the proof of Petty’s inequality in ℝ³ in the preprint of Chen, Feng, Li, Xi and Xu, with the case of equality, has been read completely by two readers of this project, no gap found (log entry of N108, 09:04 PT); its other results are not covered by this. "What stays open": every solution in ℝ³ close to a prism whose base is not a parallelogram is a prism, and for d ≥ 4 the solutions near certain direct sums are known (sheet N108). New reference [N108]. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `29528d3e2985adc932196e62f7c1efef`, `main.pdf` md5 `59339a801baa1ca90f7eb4bc73be3eae`, 17 pages. The text before (commit 807d3bcb): `main.tex` md5 `e6d57037b820269708c3a4aefef4551a`, `main.pdf` md5 `a9945de69a91008c3c2dbe9758634af4`. Other md5 sums and page numbers in this file are older.

**22 December 2026, 16:53 PT: credit to an earlier text.** Abstract (one sentence in brackets); Section "Known results" (new paragraph "A reduction in every dimension", sentence on what is new); Section "What stays open" (d ≥ 4). An unrefereed text of A. Vázquez of 18 December 2026 (not checked by this project) contains the part of Theorem 1 that says: a solution that is not a prism is smooth and has a generating measure of full support; it also has a reduction for every d. "New" stays for the strict convexity in Theorem 1 and for the other results. New reference [Vaz26]. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 e6d57037b820269708c3a4aefef4551a, `main.pdf` md5 a9945de69a91008c3c2dbe9758634af4, 17 pages (other md5 sums in this file belong to earlier versions).

# STATUS — paper/projection-body-fixed-points-3d

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

Version 1.0, 22 December 2026, 04:08 PT; version 1.1, 28 December 2026. Problem N108.

- Title: "Fixed points of the projection body operator in dimension three that are not strictly convex". 17 pages, `amsart`, 27 references.
- `main.tex` md5 735987715a01ad5b02cf05317bdf0503; `main.pdf` md5 81c95a2814c1d66ed4d3c101f9bba46f.
- Paper audits of draft 1 (md5 a1dae529247aef72b727e0b7f407fc6f): `AUDIT_paper_1.md` md5 b70ad533131a2da497a2fb25d2b8de85 (fatal 0, major 1 on credit, minor 8); `AUDIT_paper_2.md` md5 c1db19dac201da785f6c7c7f4cc393da (fatal 0, major 0, minor 10). Every fix is applied; no statement and no proof of draft 1 was changed. List in `REVISIONS.md`.
- **Section 9 with Theorems 6 and 7 was added at the merge, on the instruction of the coordinator. The two paper auditors have not seen it.** Both theorems have a hostile audit and a blind reconstruction (target, ninth pass), and the printed proofs are taken from the blind reconstruction A2; see the table below. The printed text of Section 9 was read line by line by the coordinator on 22 December 2026, 20:30 PT, and every step was derived again: correct and complete, no change.
- Deviations from the audits: none in substance. In two places where both audits touch the same text it was merged (first sentence of Section 5; Section 1.5). The two optional additions are not included, because they have no second check (purely atomic solutions in all dimensions; Theorem 3 contains the theorem of de Bruijn and Erdős).
- Target: `targets/projection-body-fixed-points-3d` (hostile audit and blind reconstruction positive; recorded 22 December 2026, 02:51 PT and, for Theorems 6 and 7, 04:01 PT).
- Compilation: three runs of pdflatex; no errors, warnings, undefined references, overfull boxes. No computation is used in the paper, so there is no `code/`.
- The results are not in `paper/projection-body-fixed-points` (version 4, 41 pages, final; cited as [Iv1]) and not in `paper/busemann-petty-revolution` (final; cited as [Iv2]).

## Sources (md5)
C = `constructor_A.md`: audited version b3102e54ab2de36213786b4329c0e18b, with errata 62de1462aa3b837be863fee351dd3071. B = `blind_reconstruction_A.md`: 2da8a04fa1310c116f0ec6da7093cb07. H = `audit_hostile_A.md`: ba2d876fccac17c3f6092512b1ca7789. For Section 9: C2 = `constructor_A2.md`: audited version b80a6ba7149e64e5901569279de4a7ab, with errata bc0bfbdb48d0136e9603986eee9572ab. B2 = `blind_reconstruction_A2.md`: ead88063c31445fbd0cfc32f04d41be0. H2 = `audit_hostile_A2.md`: 7505ee861d9045d001a671b54127b89a.

## Statements, checks, printed proofs
"Checked twice": hostile audit of the constructor's proof, and an independent proof in the blind reconstruction, which the recorder recomputed completely.

| Paper | Statement checked | Printed proof |
|---|---|---|
| Theorem 1 | twice | B: Lemmas 2.1–2.3, 3.1, 3.2, Proposition 3.3, Lemmas 4.1, 6.2, Proposition 6.1, supports and smoothness; C: strict convexity by faces in Lemma 7.1 |
| Corollary 2, Lemma 8.1 | twice | the same proof in C and B |
| Theorem 3 | twice | B (identity with the conditional mutual information, also in H; case of equality without the Sylvester–Gallai theorem) |
| Proposition 4 | twice | C (polar decomposition; B has another proof with geometric means of matrices) |
| Corollary 5 | twice; uses Theorem 3 of [Iv2] | B |
| "Every prism satisfies Π²K = 8\|K\|K" (Section 2.2) | C, B, both paper audits; the constant is also Saroglou's | short computation, tested numerically |
| Theorem 6 (Section 9.1) | twice (H2, B2) | B2, Section 3 |
| Theorem 7 (Sections 9.2, 9.3) | twice (H2, B2) | B2, Sections 4–6, shortened; this proof of the main estimate (Proposition 9.4) differs from that of C2 and was recomputed completely by the hostile auditor |
| Remark 5.1 (infinite entropy) | B; recomputed by the recorder; both paper audits | one line |
| Remark 5.2 (cone-volume measure for arbitrary weights) | H, tested on 400 random zonotopes; both paper audits | reference to the proof of Lemma 2.2 |
| Remark 5.3 (rational points and lines), remark on polytopes in Section 6 | B; recomputed by the recorder; both paper audits | one line each |
| Last paragraph of Section 8 (prisms satisfy (ii) with n = 2) | C, H, both paper audits | one line |

## Deviations from the reports
1. Names: the values 0, 1, 2 are called types, as in B; the two random triangles are introduced before the types. The cone-volume measures m, m' are normalised explicitly, D = 6|ΠK| = 6c|K|.
2. Section 6: in B the order of the steps is the same; the choice of a line through X is written k(X).
3. The weighted double count of C (its Section 4) is not used. It is an independent proof of Proposition 3.3.

## What a referee should check first
1. Lemma 3.1, the two cases in which x ∨ y is not an atom: the measures λ_E, and that all exceptional sets are null sets.
2. Proposition 3.3: from "equality almost surely" to "M is concentrated on a line and one point".
3. Lemma 6.2: the constants do not depend on n; the sets 𝓕 and G and the number δ are chosen before n; Step 4, the three disjoint events and the gain on U'; Step 5, in which only the first half of Step 4 is used in the dual form.
4. Section 5.2, necessity: (5.4) and its three applications.
5. Lemma 2.3, the body K_{s,t}.
6. Section 9: the claim in the proof of Proposition 9.4. The value of Φ is taken only at ω, so the distribution of the normals n(ω), which may be singular, does no harm; Lemma 9.2 bounds the angle g in L² by the gradient of the support function.

## Literature
Opened by the writer or by a paper auditor: [Sar15], [SZ17], [MSY25] (Section 9.2, Theorem 1.1), [CFLXX26] (introduction), arXiv version of [FNRZ11] (the quotation), [AIM] (Problem 1.44), [dBE48], [LT26], [Iva18], [OMS21] (abstract and main theorem), [BL88] (Section 1, in a transcription of the preprint), [BO25] (Section 1), [HS96], [IR04], [HR06] (the statements quoted); for [Che26] and [Zha26] see `AUDIT_paper_2.md`, m7, and [Iv2]; for Section 9 [BLYZ12] (Theorem 1.4), [vH23] (Corollary 1.6), [Xi23] (Section 4.3). Not opened: [Wei71] (cited through [SZ17] and [BL88]), [Sch87] (through [Sar15], [OMS21] and [Sch14]), [CT06], [BLYZ13]; of [Sch14] only the table of contents and secondary sources.
Unrefereed preprints: [CFLXX26] (its proof was not checked by us; Theorem 7 (c) is the local case, with an independent proof), [Che26], [LT26], [Zha26], and the two papers [Iv1], [Iv2] of this project.

## Numerical tests by the writer (evidence, not in the paper)
Constants D = 6|ΠK| = 6c|K|, Φ(N) = c²M and c = 8|K| for a random oblique prism; the inequality of Lemma 3.2 by an enumeration of 1142 cases; Proposition 4 step by step for 200 random oblique prisms (errors below 10⁻⁹); Theorem 3 and formula (5.3) for 400 random configurations. Tests of the two paper auditors: `code_audit1/`, `code_audit2/`. Tests for Section 9: `code_audit_A2/` and `code_blind_A2/` in the target folder.

## Open points
Whether every strictly convex solution in ℝ³ is an ellipsoid; dimension d ≥ 4. Without a second check, not in the paper: `code_audit1/optional_all_dimensions.diff`.
