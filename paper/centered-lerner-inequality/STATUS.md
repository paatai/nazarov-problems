Curated by Paata Ivanisvili

# STATUS: `paper/centered-lerner-inequality`

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- Title: *Lerner's inequality for the centered maximal function*. 13 pages, 21 references.
- Target: `targets/centered-lerner-inequality/` (problem N023), verdicts in `AUDIT.md` there: Part 1 and Part 2 VERIFIED.
- Final version: 23:39 PT, Monday 21 December 2026.
- **Not covered by the paper audits:** Remark 8.4 and three sentences in Sections 1.3 and 1.6. They were added after the audits; see "Added after the paper audits". They have had a second reading (22 December 2026, 19:55 PT): correct, no change.

| file | md5 |
|---|---|
| `main.tex` | `35bbcfc5b87b92ad3e294dced96395f4` |
| `main.pdf` (13 pages) | `50dd52f039cfcc3ace66a2c9133aafcc` |
| `main.tex`, draft 1 (12 pages; read by both paper auditors) | `e0f2f53ac5cd7ba731a76cc012db224a` |
| `AUDIT_paper_1.md` (fatal 0, major 0, minor 8) | `3bcbaa824bd9834b3b7c4a624bfa3b83` |
| `AUDIT_paper_2.md` (fatal 0, major 0, minor 11) | `29ab7c07d3a9405838c299353122f29f` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: 0 errors, 0 warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The md5 of the PDF changes with every build.

## Fixes of the paper audits

All 8 points of audit 1 (M1–M8) and all 11 points of audit 2 (m1–m11) are applied. The most important one is m1: a constant independent of K for n = 2 follows from Zbarsky's theorem by compactness, so the paper no longer calls it new. The argument was checked again before it went in. No proof had a gap; M7, m4 and m5 make one step or one statement each more explicit.

Where both audits treat the same point:
- M1 and m7 (address of the poster): text of M1. The poster is undated; the PDF file is dated 14 April 2015.
- M2 and m4 (remark after Lemma 3.1), M3 and m1 (list of new results), M4 and m6 (the letter s in the abstract): text of audit 2.
- M8 and m9 (spelling): the same.

**Deviations from the audits**
1. `code_audit1/optional_section7.diff` (another proof of Theorem 2) is not applied. I read it line by line and found no error. But it is more than a change of the presentation: it replaces a proof that both target checks and both paper audits have checked, and it strengthens Remark 7.1 from C^p >= c/eps to C >= c/eps. Audit 1 itself asks for a second reading if it is used.
2. `code_audit2/optional_numbering.diff` is applied: Proposition 5.1 of draft 1 is now Lemma 5.1.
3. "Bounded" in Lemma 8.2 is not needed (note in audit 1); unchanged.

## Added after the paper audits

The paper auditors have not seen this text. The statements passed both target checks. The printed proofs are shorter versions that use the lemmas of the paper. *Second reading (coordinator, 22 December 2026, 19:55 PT), line by line: the proofs of both parts of Remark 8.4 and the three sentences are correct; nothing was changed.*

- **Remark 8.4**, for n >= 3. (i) If p_0(K) = n/(n-2), then Lerner's inequality fails for K at p = n/(n-2). (ii) If K is isotropic, then p_0(K) = q_0(K) = n/(n-2) if and only if A_r h <= h outside 0 for all r > 0, h(x) = |x|^{2-n}. Source: C2, Theorem 3(c), conditions (1) and (5); H Part II and R2: VALID.
- Section 1.3, before Proposition 5: "If p_0(K) = n/(n-2), then Lerner's inequality fails for K and p = n/(n-2), as for balls; ... (Remark 8.4)."
- Section 1.3, after Proposition 6: p_0(K) > n/(n-2) for these K, by Proposition 4(b) (suggested in audit 2, Section 5).
- Section 1.6: Zbarsky's Question 4 in terms of condition (8.2).

Nothing else depends on this text. To remove it, delete the remark and the first and third sentence.

## Which checks cover what

C, C2 = `constructor_A.md`, `constructor_A2.md`; H = `audit_hostile_A.md` (Part I for C, Part II for C2); R, R2 = `blind_reconstruction_A.md`, `blind_reconstruction_A2.md`. Both paper audits checked every statement and proof of draft 1 line by line.

| paper | source | checks before the paper audits |
|---|---|---|
| Theorem 1 (all K; n >= 3 and p < n/(n-2); n = 1, 2 and all p; constant independent of K) | C Theorems 1, 2; R Theorems 1, 2 | H, R |
| Theorem 2 (failure for p >= n/(n-2), ellipsoids) | C Section 9; R 5.4 | H, R |
| Theorem 3 (sets, all n >= 1) | C Lemma (sets), proof of Theorem 2(b); R (6.1) | H, R |
| Proposition 4(a) | C2 Theorem 1 | H, R2 |
| Proposition 4(b) | C2 Theorem 3(c), (2) and (3) | H, R2 for the statement; the printed proof is new and was first checked in the paper audits |
| Proposition 5 (products) | C2 Proposition 5 | H, R2 |
| Proposition 6 (cylinder) | C2 Theorem 4 | H, R2 for n >= 20000; the printed variant ("n large") was first checked in the paper audits |
| Remark 7.1 (the best constant tends to infinity) | R Section 7, item 3 | R, recorder |
| Remark 7.2 (heat maximal function) | R Section 7, item 8 | n >= 3: R, recorder; n <= 2: first checked in the paper audits |
| Remark 8.4 | C2 Theorem 3(c), (1) and (5) | H, R2 for the statements; printed proofs: the writer and a second reader (22 December 2026) |

## Not in the paper, on purpose

- The inequality 1 + (2/n) q_0(K) <= p_0(K), the formula q_0(K) = n/alpha(K), Proposition 2 on indicator functions and the explicit bound n >= 20000 (C2; both target checks, but long). The sheet N023 states the inequality and the bound; for the proofs see the target files.
- "The inequality holds if and only if p < p_0(K)" (the set of exponents is open; R2, Section 2.3). It is on the sheet N023, but it has only one written proof and one check (the recorder). The paper proves the failure at p_0(K) only if p_0(K) = n/(n-2).
- The two-sided bound for v_K (R2, Section 9.1): one written proof.
- From C: the second proof with the Dirichlet form (Section 10), lacunary radii (Remark 8.1), all numerical tables. From R: the remark that N must grow with Lambda.

## Where the proofs differ from the reports

1. **Lemma 4.1.** C puts K in a normal position, R makes the covariance the identity. The printed proof needs no normalization: the level set L of the j-th power is compared with K by second moments in every direction.
2. **Lemma 5.2** is the covering argument of R, stated so that it also serves Proposition 4(b).
3. **Lemmas 3.1, 5.1, 6.1** are common to C and R.
4. **Theorem 2**: the truncation of C and R; all exponents (n-1)/(n-2) <= p <= n/(n-2) are treated together as in R, for Remark 7.1.
5. **Proposition 4(b).** C2 proves the stronger inequality p_0 >= 1 + (2/n) q_0 by an induction on scales and a maximum principle. Here: if q_0(K) > n/(n-2), then R^{n-2} min_{RK} v_K is unbounded. So a set of density delta in K either has density >= eta in a small copy of K, and one uses the slower decay of v_K; or it is so spread out that the walk with step eta s does better by the factor eta^{-(n-2)/n}.
6. **Proposition 6.** A comparison lemma for lower semicontinuous functions (Lemma 8.2) replaces the mollification of the fixed point; the scales are multiplied by the supermultiplicativity (iii); no explicit bound for n.
7. **Remark 8.4(i).** C2 proves the statement by the truncation v_K 1_{RK}, as printed here; R2 deduces it from the openness of the set of exponents.

## Literature

Read: the archived poster, Korry, Kinnunen and Martio (text of an online copy), arXiv:1602.05895, 1807.04399, 1908.08425, 1908.08487 (theorem numbers are those of the arXiv versions), Martín and Soria, Theorem 3.5, Ball, inequality (5.1), Lovász and Vempala, Theorem 5.14 (authors' version), arXiv:2609.12440, and the introductions of arXiv:2610.10247 and 2612.32660. New after the audits: Lerner 2026 (Theorem 1.1 compared with arXiv:2601.19272), Pan and Dong (abstract and introduction), Wang and Yan (abstract and introduction on the journal page); Koosis, p. 80, was read by audit 2 only. Not read by anybody here: Lerner 2010 (quoted after arXiv:1602.05895 and 1908.08425) and Fiorenza (cited through Kinnunen and Martio). Bibliographic data of Koosis, Lerner 2026 and Melas–Nikolidakis–Stavropoulos: Crossref; of Wang and Yan: the journal page.

## Relation to other files

- `paper/mini-observations`, Proposition 3.1, is cited for the endpoint p = n/(n-2) (Section 1.2). The endpoint is proved again in Section 7, so nothing here depends on that paper.

## Source versions

| file | md5 at the time of its check | md5 now (errata appended by the recorder) |
|---|---|---|
| `constructor_A.md` | `e2deacdf0179d8086d08aee151eef621` | `ef7756fa83da44cfff1c9a416354c4dc` |
| `constructor_A2.md` | `7ede316cf8f14b9b45417c6c9f6b222d` | `97996c69a43289ea3053f65376aeec38` |
| `audit_hostile_A.md` | `6692f5cbd383a1b18ed940a92c7930d7` | the same |
| `blind_reconstruction_A.md` | `ced91866585560d8e819ee69f79b8289` | the same |
| `blind_reconstruction_A2.md` | `f2aa5aa3ade177d9ef1c4bc2505ebb4d` | the same |
