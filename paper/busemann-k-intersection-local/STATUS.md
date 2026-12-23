Curated by Paata Ivanisvili

**22 December 2026, 21:47 PT: one credit.** A sentence after Theorem 7.3 says that part (a) is the monotonicity in the power method of D. W. Boyd, Linear Algebra Appl. 9 (1974), 95–101, with the same proof by Hölder's inequality. The credit was proposed in the final version of the blind report (`targets/busemann-k-intersection-2/blind_reconstruction_A3.md`, Section 9); the abstract and the monotonicity statement of the source were read, the bibliographic data compared with Crossref. No theorem, proof or number of a statement changed; the sentence was not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `8ce3375b14f5428d033802784a5193a8`, `main.pdf` md5 `922788c8f185f921f80e555878c0fd2e`, 13 pages. The text before: `main.tex` md5 `b503394e94c192195825d532418a21f0`, `main.pdf` md5 `589852a0e3713ea3f53eb68924906227`.

**22 December 2026, 19:35 PT: outdated status sentences corrected.** Dated notes in the abstract and at the end of Section 1.1, and a new last sentence in Section 1.4, say that the conjecture is proved for all k < n/2 in `paper/busemann-k-intersection-full` (Corollary 2). New reference [Iva26]. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `b503394e94c192195825d532418a21f0`, `main.pdf` md5 `589852a0e3713ea3f53eb68924906227`, 13 pages. The text before (commit 807d3bcb): `main.tex` md5 `f13bda29499191f064e7698a262c300b`, `main.pdf` md5 `44937da7aecc98acdf2fcfb03c67f1f9`. Other md5 sums and page numbers in this file are older.

# STATUS: paper/busemann-k-intersection-local

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- Title: *Volume inequalities for k-intersection bodies near the middle dimension and near ellipsoids*. Problem N118. 12 pages, 26 references. 22 December 2026, 06:38 PT.
- Source target: `targets/busemann-k-intersection-2/` (parts 1–3). Companion paper: `paper/busemann-k-intersection` (final, 20 pages).
- Paper audits: `AUDIT_paper_1.md` 5024acfa4435fb6c7abe577b8272db37 (0 fatal, 3 major, 17 minor), `AUDIT_paper_2.md` 9d8060ed9e8a299af383f93a583f1d5a (0 fatal, 1 major, 18 minor). Both read draft 1 (`main.tex` a7473b997ab2f9a40f497d79e80703d6) completely; every proof was found correct. The four major points concern the abstract, credits and one claim of priority.
- Changes against draft 1: `REVISIONS.md` dc56e8346f30bf7ee71af0d0242edb29 (all points; 49 replacements with old and new text).
- Compilation: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. The text of the final PDF was read once completely, and all pages were looked at. No git command that writes was run.
- Repaired proof steps: the proofs of Theorem 1 (signs), Theorem 6.1 (uniformity in k), Lemma 7.1 and Theorem 7.3 were read again line by line in the merged text; no error was found.

| File | md5 |
|---|---|
| `main.tex` | f13bda29499191f064e7698a262c300b |
| `main.pdf` | 44937da7aecc98acdf2fcfb03c67f1f9 (changes with every build) |

## Deviations from the audits

No point of the audits was left out. Of the 63 changed sentences 4 are in both audits, 23 are the text of audit 1, 21 the text of audit 2, and 15 have a combined or new wording. In detail:

1. Text of audit 1 where audit 2 has another one: Theorem 4(a); the sentence on T^j(f_K) after Theorem 6; the credits for Theorem 6(a); the sentences on Theorems 3 and 4 in Section 1.4; the letter Ψ in Step 1 of the proof of Theorem 7.3; the labels in the bibliography.
2. Text of audit 2 where audit 1 has another one: the question for real k and its negative answer for k > n/2 (Section 1.1); the integers n/k (Section 1.3); the first new real k (after Theorem 5). Audit 1 kept the sentence "For n ≥ 3 these seem to be the first real k …", which is false for n a power of 2.
3. Combined or new wording: three sentences of the abstract; two sentences of Section 1.1; the example before Theorem 4 (audit 1, with "centred" added); the credit to Drouot after Theorem 4 (audit 1, with a reference to Remark 7.5); the two sentences on Christ after Theorem 5 (audit 1, other words); the list of new results in Section 1.4; the sentence on the kernel in the proof of Lemma 2.1; version numbers in two references.
4. Not in the audits: the credit to Drouot also in the abstract, and "if all iterates exist" in its last sentence (order of the coordinator; Theorem 6(b)).
5. The optional patches of both audits for Theorem 5 are not applied (not ordered). `code_audit2/optional_theorem5_final.diff` fits the final text; statement and proof have two checks (end of `REVISIONS.md`).

## What the paper says about novelty and sources

- Theorem 4 is known for k = 1 (Drouot 2015). Theorem 2 and the upper bound in Corollary 2 are consequences of the inequality of Lieb and Beckner.
- Theorem 5 uses an unrefereed preprint (Christ, arXiv:1506.00157, Theorem 1.1); the introduction says so.
- The sheet N118 has Theorem 5 with a remainder term (item (9)); the paper has the inequality with its equality cases.

## Decision: a separate paper, not a new version of paper/busemann-k-intersection
1. The companion paper is final and passed both paper audits; adding 10–12 pages would reopen all of its 20 pages.
2. The methods are different (rearrangement on the Fourier side; stability analysis), and the two papers need only two lemmas of each other. This paper uses from the companion Lemmas 2.1, 2.3, 2.4 and
   Theorems 1, 2, 3.1.

## Statements: sources and checks
| paper | source | checks of the statement | proof in the paper |
|---|---|---|---|
| Theorem 1, Corollary 1 | part 1, Theorem A, A1 | audit and blind: valid; uniqueness for all star bodies from the audit (4.1) and the blind text | blind reconstruction A, Sections 4–6 (shift energy instead of the averaged form; no slicing) |
| Lemma 2.1 | known (Lieb, Beckner); audit A 4.2, blind A Section 3 | both | blind A Section 3 |
| Theorem 2, Corollary 2 | audit A 4.2 ("moment bound"); part 1, A2 | audit; blind for A2 | from Lemma 2.1; credited to Lieb and Beckner |
| Theorem 3 | part 1, Theorem B for n = 2k+1; for all k: audit A 4.3, blind A Section 8 | both | blind A Section 8; existence as in audit A 4.3 |
| Theorem 4(a), Theorem 6.1 | part 2, Theorems C, C′ | both | blind A2, Sections 3–6, with the stronger remainder −log R ≥ c∫min(φ²,|φ|^p) |
| Theorem 4(b) | part 2, Corollary D; direct proof: audit A2 4.1, blind A2 Section 7 | both | blind A2 (7.1) (explicit constant 4n²/(n+2)) |
| exponent 2 optimal | audit A2 item 10, blind A2 Section 8 | both | written out |
| Theorem 5, Lemmas 7.1, 7.2 | part 3, Theorem E | both; also line by line in both paper audits | part 3, Section 1 |
| Theorem 6(a), 7.3(a) | part 3, Proposition G | both; also line by line in both paper audits | part 3, Section 3 |
| Theorem 6(b), 7.3(b) | part 3, Theorem H | audit A3 of the target, and line by line in both paper audits (no blind reconstruction) | part 3, Section 4, with the two corrections of `constructor_A4.md` |
| Remark 7.5 (Radon transform) | part 3, Section 2 | audit A3 of the target and both paper audits | short proof in the remark |

Fixes of the audits that are in the text: equality cases without smoothness (A 3.3), Theorem 3 with its existence statement instead of the unproved remark (A 3.2), credits to Lieb, Beckner, Fan–Li–Zhang,
Langharst and Adamczak et al. (A 3.1, 3.4), limit τ → dist(f_K) in the proof of Theorem 4(a) (A2 3.1), φ(t)/|t|^p in Lemma 6.3 (A2 3.2), credits to Christ and Figalli–Zhang (A2 3.3).

## Sources

Opened by the author, the auditors of the target or of the paper, or while merging: KPZ 2011, Yaskin 2024, Adamczak et al., Christ (arXiv:1106.0719, 1406.1210, 1506.00153, 1506.00157), Drouot 2015, Haddad–Ludwig 2024, Fan–Li–Zhang, Langharst, Lutwak–Zhang 1997, Ortega-Moreno–Schuster 2021, Fish et al., Milman–Shabelman–Yehudayoff, Figalli–Zhang, Spektor. Not opened for this paper: Beckner, Bianchi–Egnell, Burchard, Busemann, Koldobsky's book, Lieb, Lieb–Loss, Oberlin–Stein (standard results, cited as in the companion paper and in the audits). Bibliographic data agree with Crossref and arXiv. New in the final version: Bianchi–Egnell, Christ (arXiv:1506.00153), Drouot, Ortega-Moreno–Schuster, Spektor.
Not in the paper: numerical experiments; no counterexample to the conjecture was found in the classes tested.
