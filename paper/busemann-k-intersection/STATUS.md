Curated by Paata Ivanisvili

# Status — paper/busemann-k-intersection

**Status: draft 1, before the paper audits.** Written 21 December 2026, 14:41–15:23 PT.

- Title: *Busemann's inequality for k-intersection bodies*. Problem N118 (question of Koldobsky, Paouris and Zymonopoulou). 19 pages.
- The mathematical statements are those of the verified target `targets/busemann-k-intersection/` (hostile audit and blind reconstruction both passed). The paper itself has not been audited yet.

## Files

| file | md5 | size |
|---|---|---|
| `main.tex` | `fc68e67f6fcb7580990fcbfe304c78f0` | 947 lines, 90707 bytes |
| `main.pdf` | `d468aef06d0ff36c29a2d5474c6265e2` | 19 pages |

Build: `TZ=America/Los_Angeles pdflatex`, three runs in a scratch folder in /tmp (TeX Live 2023). No errors, no LaTeX or package warnings, no undefined references or citations, no overfull boxes; two harmless underfull lines in the bibliography. The md5 of the PDF changes with every build (creation date). Metadata: title as above, author "Curated by Paata Ivanisvili", creator and producer empty.

## Sources (read only)

| file | md5 |
|---|---|
| `targets/ROLES.md` | `7b20597746d6e3b58cd6d8d06b7ad008` |
| `targets/busemann-k-intersection/constructor_A.md` | `d462ec64e1ab015964b12c91dffe778a` (the audited version 59b3d808… plus the note on F1–F4 at the top; compared with `git diff`) |
| `targets/busemann-k-intersection/audit_hostile_A.md` | `73023e0f0969f6526e71e8060f1c4c15` |
| `targets/busemann-k-intersection/blind_reconstruction_A.md` | `bad504035af961a1d85f97d9ebca79ea` (final version) |
| `targets/busemann-k-intersection/AUDIT.md` | `c930adf38a6d920c232faf1fd470ad9a` |
| `problems/N118-*/problem.tex` | `953abeea12e9917c90b308c3ad8badca` |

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
- Coordinator's message of 14:50 PT: Question 3 is printed for all 1 ≤ k ≤ n−1 and has a negative answer for k > n/2, n−k | n (Section 1.1 and after Theorem 1); for k | n the corollary follows from Theorem 1 and Hölder (after Corollary 1.2, Remark 4.1).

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
- D10. "(S)_{N,k} is false for N/2 < k < N": a proof (random spherical harmonics) is written out; for (4,3) it also follows from Theorem 1(b).
- D11. Two sentences with credit to Busemann–Straus and Grinberg (sections of lower dimension) were added in Section 1.4; the facts are in H §5 and in formula (4) of Saroglou–Wannerer.

## Points in the sources that had to be made precise (no theorem affected)

1. C §8 "Ruled out": T_k^{(N)} is unbounded for k > N/2 only if N ≥ 2 (for N = 1 the statement (S) is trivial). The paper says N ≥ 2.
2. The bound c·min{log n, k log k} of Koldobsky–Paouris–Zymonopoulou vanishes at k = 1 as printed; the paper quotes it for k ≥ 2.
3. B §8: "the bound √(n/(2k)) is better if n/2−k = O(log n)" is replaced by the exact comparison: at least as good if n/2−k ≤ 2C log n.
4. Observation, **not** in the paper: Yaskin's local theorem (his Theorem 5, applied to a body L close to a ball that is not an ellipsoid and for which I_{n−k}L exists) seems to give a negative answer to Question 3 for **every** k > n/2, not only when n−k divides n. The coordinator should decide whether to add this credit in Section 1.1.

## Bibliography

All entries were compared with Crossref (journal articles, books) or arXiv (Langharst–Manui–Zvavitch, v3). Theorem numbers were read in the arXiv versions of [KPZ11], [Yas24], [APPS24], [SW25], [HL25], [LMZ26], [GKS99]; section numbers of [LL01] in the table of contents. Not opened by the writer: [Bur96] (statement as quoted in H and in arXiv:2212.12194, Theorem 4), [Kol05] (Theorem 4.6 and Corollary 3.15 as quoted in [Yas24]), [Gar06], [Lie83], [Bec75], [BLL74], [SW71], [ANRY23] (as on the sheet). [APPS24] and [HL25] have no volume numbers on Crossref yet.

## What an auditor should check first

1. Lemma 2.3 (b) and the proof of (3.1): these two pages prove the inequality in Theorems 1 and 2.
2. Lemma 2.4 (passage from the geometric definition to T_k for merely continuous radial functions) and the constant in (2.11).
3. Section 3.1, Step 1, and Section 3.2 (two routes to the equality cases).
4. Lemma 6.1 (new arrangement, D6) and the double use of transitivity in Section 6.3; the equality argument in Section 6.4.
5. Lemma 5.2 (exponents of the splitting) and Lemma 7.1 (D8).
