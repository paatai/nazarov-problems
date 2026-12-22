Curated by Paata Ivanisvili

# STATUS — paper/nodal-variance-manifolds

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- Title: *The variance of the number of nodal components of Gaussian ensembles on closed manifolds*. 32 pages, 40 references, `amsart`. Draft 1 written 22 December 2026, 06:10–06:56 PT (md5 e56711e62a6feaad9b203b918933a06c, 31 pages); final version 07:32 PT. All changes: `REVISIONS.md`.
- Problem N094 (Nazarov and Sodin 2016, §1.5.2), recorded on 22 December 2026 as solved in the sense of the source. Target `targets/nodal-variance-general` (`AUDIT.md`, part N094).
- Companion papers, cited and not repeated: `paper/nodal-count-variance-lower` = [IvL] (Lemmas 2.2–2.4 and Theorem 4 are used), `paper/nodal-count-variance-upper` = [IvU] and `paper/nodal-variance` = [IvS] (only for comparison on the sphere S²).
- The sheet N094 links this paper.

| File | md5 |
|---|---|
| `main.tex` | 9dc514f4613ae37faff16b9b33882f60 |
| `main.pdf` (32 pages) | 29642721ac3a124d5e3cb79b8b327865 |
| `AUDIT_paper_1.md` | bf5ac2a8296edbebffb8a1c909ae7bcc |
| `AUDIT_paper_2.md` | 663e4bf85a18a5933874b4f890961bb0 |
| `code_audit1/fixes.diff`, `code_audit2/fixes.diff` | 7c5340b24632e79c8e026ca713f7e4c2, 192927b4e73ce7e99bb35bf137d60e13 |
| [I] = `constructor_A_v2.md` | a669ca68f35bb29618e18213a7849272 |
| [II] = `constructor_A2_v2.md` | 3c749f2fffb6e7e61de3b84506330d9f |
| HA = `audit_hostile_A.md`, HB = `audit_hostile_B.md` | a3e73e9cb8da5eccdec99930dc1b8f6b, 234470947bd4f8c87cd987ac5ffdaf0e |
| BA = `blind_reconstruction_A.md` | 2e5414af2ddbeccab709b71cc8275842 |
| BB = `blind_reconstruction_B.md` | a0e78c0d7089e7984031dbd125b8f34f |
| BA3 = `blind_reconstruction_A3.md` | c418184f169e92fea6c7f8a2eb378a7b |
| `AUDIT.md` (part N094) | 921781dbbc8882126aff05c2e3aa3528 (f7d67770e0132938ccc3eb281c2db17e when draft 1 was written; since then only the part on N225 was extended) |
| [IvL]: `paper/nodal-count-variance-lower/main.tex` | 44aec3703c3846aab39f7dd8218ed8f2 |

## Paper audits

| Audit | Verdict | Remarks |
|---|---|---|
| 1 (`AUDIT_paper_1.md`) | ACCEPT WITH FIXES, 0 FATAL, 0 MAJOR, 8 MINOR | the auditor is the author of [I] and [II], not of the printed text; for Lemma 5.3 and Section 7.6, which follow [I], he asks for an independent reading by audit 2 |
| 2 (`AUDIT_paper_2.md`) | ACCEPT WITH FIXES, 0 FATAL, 0 MAJOR, 11 MINOR | the auditor is not an author of the source reports (he took part in the third reading for the sheet); Section 5 contains the independent derivation of Lemma 5.3 and Section 7.6 |

Both auditors read every printed proof line by line and found no gap in a theorem. All fixes of both audits are applied; no theorem changed (Lemma 2.3 got the hypothesis that its proof uses).

**Deviations from the audits.** The two sentences on tame ensembles in the abstract are combined. Audit 2, F4: shorter wording. Where the two audits propose the same change (abstract, number of a section of [NS16], Lemma 2.3, Lemma 10.2), the wording of audit 1 is used. Otherwise none.

**Not applied:** the optional steps A, B, C of audit 1 (a weaker form of (H3) with a shorter verification for the examples; asymptotic normality without the second part of (H3); a direct proof that σ² > 0, so that [IvL, Theorem 4] is not needed). Audit 2 has read them line by line: complete and correct (`code_audit2/OPTIONAL_check.md`, with diffs that apply to the final version). They have one check besides their author.

Build: three runs of `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. No program belongs to the paper; it does not use numerical evidence.

## Statements: source, who checked the statement, printed proof

"Both" = hostile audit and blind reconstruction (level 1). "Recorder" = the third reading described in `AUDIT.md`. The printed text has been read line by line by both paper auditors, also the rows marked as new write-up.

| Paper | Source | Statement checked by | Printed proof |
|---|---|---|---|
| Theorem 1 (upper bound) | [I] Theorem 1, [II] Theorem 7 | both (HA; BA V1; BB 2, 3; HB) | BB Section 2 (density of singular zeros without determinants) with the gradient form of BA (T5), V1; (a) BB Section 3; (b) elliptic regularity, [I] Lemma 12.1 |
| Theorem 2 (asymptotics, central limit theorem, coverings, nodal domains) | [I] Theorem 2 | both (HA; BA V2) | **combination, new write-up:** local marks and remainder of BA 2.2, V2.1; approximation of the weights by odd functions of finitely many values as in [I] Lemma 8.2 (independent derivation: `AUDIT_paper_2.md`, Section 5); decorrelation by the Poincaré inequality as in BA V2.2; Stein's equation as in BA V2.5. No mollification of the marks and no fourth moments are needed |
| – the constant is the limiting variance in cubes (Proposition 6.4) | `constructor_A3.md` Corollary 14; BA V5, conclusion | both (HA3; BA3) | BA V5, conclusion, adapted to the approximation above |
| – positivity of σ² | [II] Theorem 8(c); BA V5; [IvL] Theorem 4 | both | citation of [IvL, Theorem 4]; second proof in Remark 9.5 as in BB 7.6 |
| – (H3) for short-range ensembles, and the example in Section 7.6 | [I] Section 12 | HA (A.3.8); BA V6.1 has another example; the example again in `AUDIT_paper_2.md`, Section 5 | [I] |
| Theorem 3(a), (b), (d) | [I] Corollaries 4, 6 | both (HA; BA V4) | BA V4.2, V4.3, V4.5; (H3) by Lemma 7.1(b) for (a), (b) and by Lemma 7.1(c) for (d) |
| Theorem 3(c) | [I] Corollary 5 | both (HA; BA V4.4) | Lemma 7.2 = lemma in BA V4.4, with the smooth functional calculus replaced by the heat kernel and the theorem of Stone and Weierstrass (`targets/bandlimited-variance/constructor_A.md`, Lemma 2.4(a), (b), verified); (H3): elliptic regularity ([I]) and Plancherel's formula (BA (V.9)) |
| Theorem 4(a), (H1) with k = 2m+3 | [II] Theorem 6(a) | both | BB 5.1, 5.2 |
| Theorem 4(a), (H1) with k = 3 and (H2) | BB 5.3 | **BB (author), recorder, both paper audits**; [II] assumes k = ⌊m/2⌋+2 and proves more (B_L = o(L^m)) | BB 5.3 |
| Theorem 4(b), (c) | [II] Theorem 6(b), (c) | both | BB 5.4, 5.5 (shorter examples than in [II]) |
| Theorem 5 (lower bound) | [II] Theorem 8, with F1 | both (HB; BB 6, 7) | BB Section 7 (Theorem 8′ = Proposition 9.2); existence of patterns: [II] Lemma 6.2 (= Lemma 9.1); countable family of test functionals written for the paper |
| Theorem 6(a) | [II] Corollary 9 | both (HB; BB 8.3) | BB 8.3 with [II] Lemma 8.1 (= Lemma 10.3) |
| Theorem 6(b), (c) | [II] Corollaries 10, 11 | both | BB 8.2, 8.4 |
| Proposition 7 | [I] Theorem 3 | both (HA; BA V3) | **BA3 Section 6** (third proof), read by its author, the recorder and the writer. It is the shortest one, it is soft (no exploration, no rates) and it quotes nothing; the proof in [I] quotes a lemma of another target |
| Remark 4.5 (every level) | `constructor_A3.md` Proposition 3; BA3 Claim 2 | both (HA3; BA3) | same proof |
| Remark 6.5 (stationary fields, covariance not integrable) | Theorem C of the sheet N225 | both (HA3; BA3) | proof of Proposition 6.4 |
| Lemmas 2.1, 2.3, 2.4 | [I] Lemmas 5.1, 5.3, 5.4; BA 2.1; BB 2.2 | both | written for the paper: "good" for an arbitrary closed ball, C² functions, no Morse lemma |
| Lemma 2.5 | BA 2.6 | BA; [I] quotes a verified file | BA |
| Lemma 2.7 | BA (T3), BB 5.3 | BA, BB | BB |

## Fixes of the hostile audits that are in the text
G1 (χ not zero almost everywhere), G2 ((H3) is the formula), F1 of HB (hypothesis (i) of Theorem 5 is the lower limit; no condition on atoms), F3 of HA (index set in Theorem 4(c)), F4 and F6 of HA (Severo in the published version, McAuley version 2, pages of Pommerenke), normalization of the curvature metric in Theorem 3(b). The unproved remark on windows of a fixed length (F5 of HA) is not in the paper.

## Deviations from the sheet and the reports
1. The isometries I_p are fixed from the start (a Borel field, smooth on an open set of full measure) and do not depend on L.
2. Points in different components of X have the distance 1 + max diam, not ∞. So Theorem 1(a) and Lemma 7.1(b) apply directly to R𝒳, which may have several components.
3. The first criterion for the spectral measure in (H4) uses (H2) (k_p(0) ≥ a²).
4. Theorem 12 of [II] (N225), the numerical tests and the earlier bounds (1)–(10) of the sheet are not in the paper.
5. Severo's proof already combines Burton–Keane with Cameron–Martin shifts; Section 1.4 says so (source read, arXiv version 2).
6. The first two sentences on [NS16] and the definition of "tame" were compared with the source (arXiv:1507.02017, Definitions 2–6, Theorems 1, 3).

## Points that a referee should check first (all checked separately by both paper audits, except 9)
1. Section 4: Lemma 4.3 (bridges have positive density), Lemma 4.4 (chains), and steps (ii)–(iv) of the proof of (4.2).
2. Lemma 5.3 and Lemma 6.1: the approximation is fixed before L → ∞; the constants C_* depend on it but not on L; density points in Lemma 6.2.
3. Proposition 6.4: the count in a cube, and the use of [IvL, Lemmas 2.2, 2.4, Theorem 4].
4. Lemma 9.3, in particular (9.8): every derivative in u costs γ/θ; the correlation enters with the power 2J, which by interpolation is bounded by K_L² (display (9.3)).
5. Lemma 9.4: the marks 𝒥_q do not depend on p; regularization; the Cauchy–Schwarz inequality after the integration over p.
6. Lemma 9.1, step (3), for m = 2 and for m ≥ 3.
7. Lemmas 2.1(c) and 2.3 (stability of "good", nested balls that are not concentric).
8. Lemma 7.2 and Lemma 7.1(c) (sharp spectral cut-offs without any condition on the geodesic flow).
9. Numbers of cited statements (audit 1 found the number of [NP12] confirmed by two papers that quote it; [DLM06, Theorem 4.18′] agrees with the citation in [MM15]): [DLM06, Theorem 4.18′] and [MM15, Theorem 0.1] (arXiv numbering seen; the published numbering of the first one is taken from the citation in [MM15]); [Iwa97, Chapter 11], [Sze75], [BGV], [AW09], [NP12] were not opened again (numbers from the verified target files or companion papers).

Sources opened for this draft (arXiv versions): [NS16] (definitions, Theorems 1, 3, Section 1.5.2), [BMM24], [BMM25], [McA26] (v2), [Sev24] (v2, statement and proof), [CH18] (displays (4), (5)), [MM15] (Theorem 0.1), [DLM06] (Theorem 3.18′ of the arXiv version), [Roz17] (main theorem); and [IvL] (numbers of the quoted statements compared with its PDF). Bibliographic data were compared with Crossref on 22 December 2026. No git command that writes was run. Drafting rules used: `RULES_WRITER3.md`; merging rules: `RULES_MERGE4.md`.
