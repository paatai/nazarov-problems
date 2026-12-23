Curated by Paata Ivanisvili

**22 December 2026, 19:35 PT: outdated status sentences corrected.** Dated notes in the abstract, in Section 1.2 and at the beginning of Section 7.3 say that the inequality is proved for all integers k < n/2, and the reversed one for all integers k > n/2, in `paper/busemann-k-intersection-full` (Corollary 2). That paper also proves (M)_{N,k} for 0 < k ≤ N/2 (Theorem 6(b)); for N/2 < k < N this statement is still open. New reference [Iva26]. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. `main.tex` md5 `b17d7b687f00bf90c60246eb13e19378`, `main.pdf` md5 `9ff5f5d11a4be312a2c61526ab65d87b`, 20 pages. The text before (commit 807d3bcb): `main.tex` md5 `b325bbf7a5dadd9e8de61b869269e0ba`, `main.pdf` md5 `3578c7998309a4099af6d31616b40362`. Other md5 sums and page numbers in this file are older.

# Status — paper/busemann-k-intersection

**Status: FINAL.** Both paper audits passed (ACCEPT WITH FIXES), all fixes applied. Draft 21 December 2026, 14:41–15:23 PT; final version 21 December 2026, 16:26 PT.

- Title: *Busemann's inequality for k-intersection bodies*. Problem N118 (question of Koldobsky, Paouris and Zymonopoulou). 20 pages.
- The mathematical statements are those of the verified target `targets/busemann-k-intersection/` (hostile audit and blind reconstruction both passed).

## Paper audits

Both audits read `main.tex` with md5 `fc68e67f6fcb7580990fcbfe304c78f0` (19 pages).

| file | md5 | verdict |
|---|---|---|
| `AUDIT_paper_1.md` | `f27c7772ff09aca81b35327c1bf77c6e` | ACCEPT WITH FIXES (FATAL 0, MAJOR 1, MINOR 5) |
| `AUDIT_paper_2.md` | `6d57b02e4544e8420f30e870408a10d3` | ACCEPT WITH FIXES (FATAL 0, MAJOR 0, MINOR 6) |

**Applied:** F1–F6 of audit 1 and issues 1–6 of audit 2, that is: negative answer for every k > n/2 by Yaskin's local theorem and duality (abstract, Sections 1.1, 1.4, 7.3), convexity needed or not (after Theorem 3), credits to Milman–Shabelman–Yehudayoff, Rogers, Koldobsky (Corollary 4.9) and Grinberg, status of (M) (abstract, Section 1.2), Γ in Section 6, numerical experiments in Section 7.3. No theorem, lemma or proof was changed.

- Same point, two wordings: for Busemann 1953 the text of audit 1 was taken (audit 2 keeps the old sentence, but formula (2) of that paper is for the product of the volumes of n − 1 bodies, not for |IK|); after Theorem 1 the shorter text of audit 2 (the sentence of audit 1 on strict inequality in (b) is now in Section 1.1).
- Consequences of the fixes elsewhere: Rogers is also named in Section 1.3; the range 2 ≤ k < n/2 is stated in Section 1.4; in Section 7.3 the open cases are listed as k < n/2, k ∤ n (equivalently the reversed inequality for k > n/2, n − k ∤ n), and "(S)_{N,k} is false" is deduced from Section 1.1 for all integers k > N/2 instead of only (4,3).
- `code_audit2/optional_young.diff` was **not** applied. One sentence at the end of Section 3.2 says that the sharp Young inequality gives another proof of Theorem 3.1 (derivation checked again; new entry [BL76]).
- Corrections for the sheet N118 (credits; the negative answer for every k > n/2 by Yaskin's theorem and duality): applied on 21 December 2026.

## Files

| file | md5 | size |
|---|---|---|
| `main.tex` | `b325bbf7a5dadd9e8de61b869269e0ba` | 963 lines, 94434 bytes |
| `main.pdf` | `3578c7998309a4099af6d31616b40362` | 20 pages |

Build: `TZ=America/Los_Angeles pdflatex`, three runs in this folder (TeX Live 2023). No errors, no LaTeX or package warnings, no undefined references or citations, no overfull boxes; two harmless underfull lines in the bibliography. The md5 of the PDF changes with every build (creation date). Metadata: title as above, author "Curated by Paata Ivanisvili", creator and producer empty.

## Sources (read only)

| file | md5 |
|---|---|
| `targets/ROLES.md` | `7b20597746d6e3b58cd6d8d06b7ad008` |
| `targets/busemann-k-intersection/constructor_A.md` | `d462ec64e1ab015964b12c91dffe778a` (the audited version 59b3d808… plus the note on F1–F4 at the top; compared with `git diff`) |
| `targets/busemann-k-intersection/audit_hostile_A.md` | `73023e0f0969f6526e71e8060f1c4c15` |
| `targets/busemann-k-intersection/blind_reconstruction_A.md` | `bad504035af961a1d85f97d9ebca79ea` (final version) |
| `targets/busemann-k-intersection/AUDIT.md` | `c930adf38a6d920c232faf1fd470ad9a` |
| `problems/N118-*/problem.tex` | `5903f152d115d3d3e8ac885f7faf4099` |

## Map: paper → sources

C = `constructor_A.md`, B = `blind_reconstruction_A.md`, H = `audit_hostile_A.md`.

| paper | statement in the sources | proof taken from |
|---|---|---|
| Theorem 1 (a), (b) | C Theorem 1 (b), (c); B claims C1, C3 | C §5, B §4–5 |
| Remark 1.1 (i) (existence for k = 2, 3) | H §2.8; Gardner–Koldobsky–Schlumprecht, Theorem 1 | H §2.8; constants recomputed from the printed theorem and checked on the ball |
| Remark 1.1 (ii) | C §2 (examples), Lemma 3, §9 (mixtures of ellipsoids) | written out |
| Theorem 2 | C Theorem 1 (a); B claim C2 | C §5 |
| Corollary 1.2 | C Corollary 2; B claim C4 | C §5, B §5 |
| Theorem 3 | C Theorem 3; B claim C5 | see Lemmas 5.1, 5.2 |
| Theorem 4 and classes (i)–(iv) | C Theorem 4; B claim C6 | C §7 |
| Lemma 2.1 | C Lemma 1 | C |
| Remark 2.2 | C §2 (bodies close to the ball) | written out |
| Lemma 2.3 (product formula) | C Lemma 2; B Theorem A | (a) C, (b) B |
| Lemma 2.4 | C Lemma 3 | C |
| Lemma 2.5 (linear maps) | C §3, B (1.3) | B |
| Lemma 2.6 | C (6.1)–(6.2) | C |
| Theorem 3.1 | C Theorem A; B Proposition B, §4 | inequality B; equality: reduction to three bodies B, then Burchard's theorem (C) |
| Section 3.2 (equality without Burchard) | B §4, Steps 2, 3 | B |
| (4.2) (volume formula) | C (4.1)+(5.1), B (B1) for equal bodies | combination of (4.1) and (3.4) |
| Remark 4.1 | H §2.4; B §4 Remark (iii), §5, §10 | H, B |
| Remark 4.2 (real parameters) | C §8 "Bearing on the sheet"; B §4 Remarks | C |
| Lemma 5.1 | C §6 Part I; B §6 first bound | C, loss computed in closed form (s_1+2)/(4m²) |
| Lemma 5.2 | C §6 Part II; B §6 second bound | B |
| Lemma 6.1 (bilinear identity) | C §7 Step 1; B Lemma 4 (E) | new arrangement, see D6 |
| Remark 6.2 | C §7 Remark; H §2.6 (example (iii)) | C; class (iii) see D9 |
| Proposition 5 (a), (b), (c) | C Proposition 5 and "Addition to (b)"; B claim C7 | C |
| Lemma 7.1, Corollary 7.2 | C "Addition to (b)", (8.1) | C, see D8 |
| Section 7.3 | C §8 "What stays open", "Ruled out"; H §2.7 | C; D10 |
| Remark 7.3 | C §8 "Consequences of Proposition 5"; H §2.7 | C |

## Fixes and messages applied

- F1 (Saroglou–Wannerer: k = 2 and unit complex numbers, k = 4 and unit quaternions): Section 1.4. F2 (Haddad–Ludwig for N/k = 2): after Corollary 7.2. F3 (approximation in L¹ and L^p): Section 7.1 and the proof of Lemma 7.1. F4 concerns the sheet only.
- Coordinator's message of 14:50 PT: Question 3 is printed for all 1 ≤ k ≤ n−1 and has a negative answer for k > n/2, n−k | n (Section 1.1; the final version has all k > n/2); for k | n the corollary follows from Theorem 1 and Hölder (after Corollary 1.2, Remark 4.1).

## Deviations from the sources

- D1. Product formula: proved by the dilation integrals of B, without distributional limits.
- D2. Theorem 3.1: the form is written as a superposition over the dilates s_iK_i (B); the cut-off function g of C is not needed.
- D3. Equality: three bodies by letting the other scales tend to 0 (B), then Burchard; elementary alternative in Section 3.2. The uniqueness of the minimal ellipsoid is only needed among centred ellipsoids and is proved in one sentence.
- D4. Lemma 5.1: same interpolation as C, shorter computation of the loss; the printed constant 3 is kept.
- D5. Lemma 5.2: B's proof (sharp Hausdorff–Young inequality, the homogeneous function is split at a level) instead of C's Part II.
- D6. Lemma 6.1: direct proof by Fubini's theorem with the function G that represents f. It needs f smooth and g only continuous, no cut-off and no limit. Checked numerically (N = 1, k = 0.6, two unrelated quadratic forms, 14 digits).
- D7. Theorem 4: no G-invariant regularization is needed, because f, h and g themselves are G-invariant.
- D8. (M) is stated for all nonnegative χ in L¹∩L^p instead of positive smooth χ with decay. The two forms are equivalent by Fatou's lemma (add εφ_0). Lemma 7.1 contains both the case N/k integer of (M) and (8.1).
- D9. Class (iii), k = 3: H's argument by the Hopf map is replaced by a direct computation from Lemma 6.1; the Hopf map is mentioned in a parenthesis. The constant was checked for f = g = 1: both sides are 2π⁵/9.
- D10. "(S)_{N,k} is false for N/2 < k < N": a proof (random spherical harmonics) is written out; for integers k it also follows from the negative answer in Section 1.1.
- D11. Two sentences with credit to Busemann–Straus and Grinberg (sections of lower dimension) were added in Section 1.4; the facts are in H §5 and in formula (4) of Saroglou–Wannerer.

## Points in the sources that had to be made precise (no theorem affected)

1. C §8 "Ruled out": T_k^{(N)} is unbounded for k > N/2 only if N ≥ 2 (for N = 1 the statement (S) is trivial). The paper says N ≥ 2.
2. The bound c·min{log n, k log k} of Koldobsky–Paouris–Zymonopoulou vanishes at k = 1 as printed; the paper quotes it for k ≥ 2.
3. B §8: "the bound √(n/(2k)) is better if n/2−k = O(log n)" is replaced by the exact comparison: at least as good if n/2−k ≤ 2C log n.
4. Yaskin's local theorem (his Theorem 5, applied to a body L close to a ball that is not an ellipsoid and for which I_{n−k}L exists) gives a negative answer to Question 3 for **every** k > n/2, not only when n−k divides n. Both audits confirmed this; it is in the final version (Section 1.1).

## Bibliography

All entries were compared with Crossref (journal articles, books) or arXiv (Langharst–Manui–Zvavitch, v3). Theorem numbers were read in the arXiv versions of [KPZ11], [Yas24], [APPS24], [SW25], [HL25], [LMZ26], [GKS99]; section numbers of [LL01] in the table of contents. Not opened by the writer: [Bur96] (statement as quoted in H and in arXiv:2212.12194, Theorem 4), [Kol05] (Theorem 4.6 and Corollary 3.15 as quoted in [Yas24]), [Gar06], [Lie83], [Bec75], [BLL74], [SW71], [ANRY23] (as on the sheet). [APPS24] and [HL25] have no volume numbers on Crossref yet. Added in the final version: [MSY25] (Crossref; Theorem 1.9 read in arXiv:2408.08171v4), [Rog57] (Crossref; credit as in arXiv:1712.00109, not opened), [BL76] (Crossref, not opened). [Bus53] was opened for the final version.

## Third reader (after the merge; 21 December 2026, 17:51 PT)

A reader who had not written, audited or merged the paper read the final version completely and compared it with the audited draft, the two audits and the verified reports (`CONFIRM.md`, md5 55605bb59364bc15667403ac8a7a18c4). Verdict: **CONFIRMED**. Corrections applied: none.
