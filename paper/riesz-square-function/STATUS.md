Curated by Paata Ivanisvili

**30 December 2026, 21:37 PT: a dated note on the range; the paper stays FINAL.** Dated note at the end of Section 1.8, after the note of 22 December 2026: the orders between 14 and 15 are settled in every dimension (computer-assisted), and so are all d ≤ 62 (integers: d ≤ 64); the sheet N041 has the present list of pairs. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `0e791f4372df45fb0f8e94df876532f3` (before: `0c08345c2d1ef3632b267f2f24c9afcd`), `main.pdf` md5 `7f7bb18eccf78fa6c6b6da45ca238caf` (changes with every build), 23 pages. Source: `targets/riesz-null-forms-integer/AUDIT.md`, Part 3 and Part 4.

**22 December 2026, 21:22 PT: three credits.** Section 1.7 ("Positivity of quadratic forms") names the bounds of Bachoc and Vallentin (2008) and the multivariate kernels of Bilyk, Ferizović, Glazyrin, Matzke, Park and Vlasiuk (2022); the second proof for AD-regular measures says that it goes through the bilateral weak geometric lemma and names Tolsa's note arXiv:2509.26547 (codimension one; not refereed; abstract read). They are the credits that audit 2 proposed as optional. The bibliographic data were compared with Crossref and arXiv. No theorem, proof or number of a statement changed; the new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `0c08345c2d1ef3632b267f2f24c9afcd`, `main.pdf` md5 `fa3b549642c25fc24421a5c4758a9a43`, 23 pages. The text before: `main.tex` md5 `f6acf2bdb2ab09f36eb0911974dd977c`, `main.pdf` md5 `c70ae52329557955fcf868abf7f4542d`.

**22 December 2026, 19:35 PT: a note on the remaining pairs.** A dated note at the end of Section 1.8: the kernels exist for all pairs with d ≤ 58 or min{s, d−s} ≤ 14, for all integers s if d = 59 and for all odd integers s if d = 60 (`paper/square-function-riesz-all-odd-kernels`, Theorems 1.2 and 1.8), and the intermediate problem of Jaye and Nazarov is solved for all d and all non-integer s (`paper/homogeneous-kernels-wolff-energy`, Theorem 1.1). Two new references. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `f6acf2bdb2ab09f36eb0911974dd977c`, `main.pdf` md5 `c70ae52329557955fcf868abf7f4542d`, 23 pages. The text before (commit 807d3bcb): `main.tex` md5 `b8ca2dae8913cc8caa06d9163398a2be`, `main.pdf` md5 `746f7edcedb2580bce7930244a173da0`. Other md5 sums and page numbers in this file are older.

# STATUS: paper/riesz-square-function

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- Title: "Riesz transforms of measures as sums of square functions". Version 1, 22 pages, `amsart`, 51 references. No code: no proof uses a computation. Merged 22 December 2026, 04:47 PT.
- Problems N037, N041, N045, N050, N056 (all stay partial); for good pairs also another proof for N046. Target: `targets/riesz-square-function/`.
- Range of the theorems: "good" pairs only, that is, all 1 < s < d if d <= 11, and min(s,d-s) <= s_d if d >= 12 (s_12 = 5.35..., s_d decreases to 3).
- Not in the paper: the larger range of `targets/riesz-null-forms-integer/` (all s if d <= 50, for integers d <= 52; s <= 13 in every dimension; further pairs) and the limits of the method (s >= 62, d-s >= 36 and s >= 32, d-s >= 60). The abstract names the larger range, and Section 1.8 states both without proof, with references to the sheets N037, N041, N050.
- Part A2 is on record (22 December 2026): hostile audit and blind reconstruction (level 1) both VALID; `targets/riesz-null-forms-integer/AUDIT.md`, sheet N041, "What remains". The sentence on it in Section 1.8 has the wording asked for by the recorder of that target.
- Paper audits: `AUDIT_paper_1.md` (0 fatal, 1 major, 7 minor), `AUDIT_paper_2.md` (0 fatal, 1 major, 3 minor). The major point is the same in both: the sentences that called the other pairs open. Every change: `REVISIONS.md`.

| file | md5 |
|---|---|
| `main.tex` (1102 lines) | b8ca2dae8913cc8caa06d9163398a2be |
| `main.pdf` (22 pages) | 746f7edcedb2580bce7930244a173da0 |
| `AUDIT_paper_1.md` | 04bb278a261bfba8384035be28cfc99b |
| `AUDIT_paper_2.md` | d2dd8846b176a2e1a25c8dd72a81050f |
| audited draft 1, `main.tex` | 915cce38f10b568d82267c5c3ea8d36e |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. The md5 of the PDF changes with every build. No git command that writes was run.

## Deviations from the audits

- None in the required fixes. M1 (both audits): the wording is new, because the larger range has been verified in the meantime; it states the range of `targets/riesz-null-forms-integer/AUDIT.md` as verified there. "Open in the literature" is no longer said of pairs that are settled.
- Optional proposals (three further credits, the arXiv number of [MPV05], "cone splitting", a sentence on the maximum principle) were not used, by the rules for merging. They are listed in `REVISIONS.md`; their bibliographic data were checked. *(The three credits were added on 22 December 2026, 21:22 PT.)*

## Sources

| file | md5 |
|---|---|
| `targets/riesz-square-function/constructor_A.md` (with the errata of 00:08 PT) | da2cb93c132a3c7750c1d43b8967b98e |
| `targets/riesz-square-function/constructor_A2.md` | 304690596c789f0bf0359966102f2e5d |
| `targets/riesz-square-function/audit_hostile_A.md` | 1aa40edf1d254ce954de44605d535f6c |
| `targets/riesz-square-function/blind_reconstruction_A.md` | 2aa85dfdb6e7827ad206c94375d3c495 |
| `targets/riesz-square-function/third_reading.md` | 80e8bebf05f261046affdd320d00efdb |
| `targets/riesz-square-function/AUDIT.md` | 348ecbe1b48ad9ef09c141e72cae0a28 |
| `catalog/recheck/deep_check_N046_A.md`, `deep_check_N046_B.md` | 5462586dfd62994790053089c793c8c2, f142d0eda51a69975e87821adaa52569 |
| for Section 1.8: `targets/riesz-null-forms-integer/AUDIT.md` | the md5 values of its files are listed there |

## Map, and who checked what

H = hostile audit, B = blind reconstruction, T = third reading of the target (see its `AUDIT.md`). Both paper auditors derived every proof again, line by line, and found all of them complete; so every statement below has two more complete readings, in the form printed.

| paper | source | checked before the paper audits |
|---|---|---|
| Theorem 1.1, Lemma 3.1 | Theorem 2(a), (b) | H, B, T |
| Theorem 1.2, Propositions 4.3, 4.4 | Theorem 1, Theorem 2(c), (d) | H, T; B only for d <= 11, for min(s,d-s) <= 3, for integers, and necessity |
| Corollary 1.3(a), (b), (d) | Theorem 1 | H, B, T |
| Corollary 1.3(c) | Theorem 1 | H, T |
| Theorem 1.4(a), (b), (c) | Theorem 4(a)-(c) | H, B, T; (c) without "finite": only the paper audits |
| Theorem 1.4(d), Lemma 7.3 | Theorem 4(d) | H, T |
| Remark 1.5, Proposition 6.4 | Propositions A.1, A.2 | H, T |
| Remark 1.5, Proposition 6.5 (limit exists, no additive term) | A.2 combined with the absorption argument | only the paper audits |
| Theorem 1.6(a), (b), (c) | Theorem 5 | H, B, T |
| Lemma 8.2 | Lemma A.4 | H, T |
| Theorem 1.7, Propositions 5.1, 5.2 | Theorem 6, Theorem 2' | H, T |
| Proposition 5.3 | Theorem 3 | H, B, T |
| Lemma 4.5 (size of b_l) | 4.7 and 5.4 | H, B, T |
| Proposition 6.3 (every finite measure, right side with two terms) | 6.4 | the proof: H, T; this form: only the paper audits |
| Section 10 | 4.10 | H (constant and boundary terms) |
| End of Section 2 (B_x changes sign); sentence after (3.7) | - | only the paper audits |
| Section 1.7, what [UR26] gives for (b) and (c) | sheets N050, N037 | sheets, paper audits; Main Lemma 2.1 of [NToV14b] read at the source, its proof does not use the codimension |
| Section 1.8, larger range and limits of the method | `riesz-null-forms-integer`, Theorems 1, 2, 4(ii), 6 | that target: H and B for both parts; the text of Section 1.8 was written at the merge and compared with its `AUDIT.md` |

## Differences from the report in the target

1. The general theorem on square functions is stated with two moment conditions for l = 0 in all cases (the report needs the second one only if equality holds in the criterion).
2. Theorem 1.6(b) uses Lemma 8.2 and Azzam-Tolsa, Theorem 1.1, not their Theorem 7.1.
3. Theorem 1.6(a) has two proofs: by Jaye-Nazarov-Tolsa, Theorem 3.2, and (Section 8.3) by rigidity and the bilateral weak geometric lemma.
4. Not in the paper: Section 7 of the hostile audit (other kernels; numerical evidence), the route through Chousionis-Garnett-Le-Tolsa, numerical checks.
5. N046: the David-Semmes question for 2 <= n <= d-2 is cited as answered by [UR26, Theorem 1.3], "unrefereed preprint". Section 1.7 compares: the preprint covers all pairs but only AD-regular measures; the identity covers only good pairs but needs no lower regularity.
6. Balodis-Cordoba: their inequality holds for functions of constant sign, and their multiplier of degree 1 is negative near zero (read at the source).
7. Theorem 1.6(b): the L^2 bound for the function 1 is derived for unbounded E (truncation and Fatou); this step is missing in the report.

## For a later version with the larger range

Both auditors checked that Sections 5-9 use only three properties of the kernel: continuity, symmetry in y and z and the vertex sum; the bounds (2.1), (2.2); formula (1.5) with b_l >= 0 and lower bounds as in Lemma 4.5 (audit 1, Section 7, with the list of places to change; audit 2, M1). New text would go to the end of Section 1.3 and to a new Section 4.4.

## References

Bibliographic data were checked on Crossref and arXiv, except the following, which are quoted through other papers: David-Semmes 1991 (Asterisque), and the titles of Nazarov-Treil-Volberg 1997, Melnikov-Verdera 1995 and Prat 2004 (Crossref has volume and pages but no title). Not available in full text: David-Semmes 1991 and 1993, Mateu-Prat-Verdera (journal version), Adams-Hedberg, Mattila's book, Nazarov-Treil-Volberg 1997 and 2003, David 1991; their statements are quoted through the papers named in the text. The passage of Nazarov-Volberg 2008, p. 281, is taken from the sheet N037. Theorem 12 of [Far00] is quoted from audit 1, which read the full text.

Entry [UR26] says that no human author is named, as on the sheet N046. The DOI record names an organization as the author; the house rule on names keeps it out of the paper.
