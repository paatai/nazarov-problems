Curated by Paata Ivanisvili

# Final check of the sheets of solved problems, list c (24 problems)

22 December 2026, 07:14–08:12 PT. Rules: question, head line, old sentences, theorem, credit, form (`RULES_SHEETCHECK.md`).

**Result.** No mathematical doubt and no wrong status. The statements on the sheets agree with the index and with the abstracts and theorems of the papers. One head line was incomplete (N170: the answer depends on the class of solutions, and only the negative half was in the head line). Two theorems were stated with a slip in a hypothesis or with a weaker constant than in the audited paper (N216, N209). The other changes concern old sentences, credit and form.

## How it was checked

- Every sheet was read completely (text and PDF, all 144 pages), together with its entry in `problems.yaml`, its lines in `CATALOG.md` and `OPEN_STATUS.md`, and the abstract, title, number of pages, version and `STATUS.md` of each paper named on it.
- *Quotations.* All quotations of all 24 sheets were compared with the sources by a script, the formulas and the restatements by eye. All agree. Sources: arXiv:0804.3549, 0808.1936, 0902.0943, 0911.0092, 0912.3010, 1001.2789, 1403.3945, 1701.09114, 1706.01930, 1801.05777, 1909.10693, 2106.01988, 2107.12738, 2203.14862, 2306.14013, 2511.11283; the published version of the paper in C. R. Math. 355 (N204, N205); the authors' preprint of Nazarov and Shapiro (N166, N167); the archived web page (N228, N231, N235).
- *Bibliographies.* All 301 entries were read and compared with arXiv (126 numbers: title, authors), with Crossref (title, authors, volume, pages, year) and, for older papers, with zbMATH. No wrong or missing author. Two titles and the data of six entries were corrected or completed (N163, N187, N196, N215; for N161 see remark 1). Not in these databases: preprints on other servers, manuscripts, web pages, one thesis and two books.
- *Form.* First line, author line, disclosure sentence exactly once on every sheet, no placeholders, no names of companies or products, no undefined references, nothing beyond the margins after the last build.

## One line per problem

"Form" means: the first line is now `% Curated by Paata Ivanisvili`. "Sentence" means: the disclosure sentence was missing and is added.

| Problem | Result | Changed |
|---|---|---|
| N159 | OK | form |
| N160 | OK | form |
| N161 | OK, not touched | see remark 1 |
| N163 | OK | form; sentence; "What remains" described the state before our result → "What the literature leaves open"; a line beyond the margin; pages of a reference |
| N166 | OK | form |
| N167 | OK | form; sentence; the item "Reduction" treated the WAT conjecture as a hypothesis, but it is a theorem now (N166): rewritten |
| N170 | OK after changes | form; sentence; **head line**: the source does not fix the class of solutions, and the answer depends on it. *No* for distributional solutions in C([0,T];L^p); *yes* among solutions that are classical for t > 0 and take the datum in L¹ (standard L¹ contraction, not new, was only in "Previous results"). "What remains", "is not known" → state of the literature. "No later statement was found" was wrong: Kiselev's survey of 2010 (arXiv:1009.0540) repeats the question; added, with the quotation. A line beyond the margin |
| N171 | OK | form; sentence; the remark on N170 made precise; "is known" → "was found in the literature" |
| N174 | OK | form; the final paper (`reverse-jensen-gauge`) was not named, now it is |
| N180 | OK | form; long file names no longer stretch the lines |
| N185 | OK | form; "Taylor himself says", "He also counts" → neutral wording |
| N187 | OK | form; bibliography: titles of the papers of Bourgain and of Vasyunin corrected, journal data added (Bourgain 2016; "Krein systems", 2009) |
| N196 | OK | form; journal data of a reference (Duke Math. J. 172, 2023) |
| N204 | OK | form; sentence; "What remains" → "What the literature leaves open"; "Nothing is claimed for p > 2" → what the paper says about 2 < p < 9/4 |
| N205 | OK | form; a remark on "an earlier version of this sheet" deleted |
| N209 | OK after changes | form; item (i) had the bound 3(Ef)₊² + ½(Ef)₋², which is true but weaker than the theorem of the paper, 2(Ef)₊²; item (ii): the inequality E\|f\| ≤ \|Ef\| + (π/2)E\|∇f\| is now credited to Ben-Efraim and Lust-Piquard, as in the paper, with a bibliography item |
| N211 | OK | form; sentence |
| N214 | OK | form |
| N215 | OK | form; journal data of a reference (Junk and Lacoin, Ann. Sci. ENS 59, 2026) |
| N216 | OK after changes | form; head line used the labels (R), (L), (M) before their definition: now in words, with the credit to Junk and Lacoin; the hypothesis **β > 0** was missing (for β = 0 the lower bound fails; the paper has it), and ⟨e^{βξ}⟩ < ∞ in the lower bound for general ξ |
| N219 | OK | form |
| N228 | OK | form; sentence; name of a service → "a citation index" |
| N231 | OK | form; sentence; internal words ("project observation O5", "the blind reconstruction proved") and names of services replaced |
| N235 | OK | form (after 08:05 PT, because a recorder had worked on it until 07:05 PT) |

## Fields of the index

Files in `/tmp/coord/sheetcheck/` (only `id` and the changed fields; no change of status, progress or result, so `KEEP_RECORDED=1`):

- `N170.yaml`: `our_status` and `short_title` (the answer depends on the class; the old short title gives only the negative half).
- `N216.yaml`: `our_status` (β > 0).
- `N231.yaml`: `short_title` (now with both answers); `papers` [almost-periodic-centre, mini-observations] in place of the old key `paper`.
- `N235.yaml`: `our_status` (it still said "version 2 is in preparation"; version 2 is final).

`papers` is empty for N163, N166, N167, N170, N171, N185, N204, N209, N211, N216, N228. The scripts then take the name of the target, which is right in all these cases, so nothing has to be changed.

## Remarks

1. **N161** (stronger form A3 is being recorded). The sheet is correct and complete as it stands; I went through steps (1)–(6) of the proof without an objection. When it is edited next: (a) first line `% Curated by Paata Ivanisvili`; (b) Kargaev's paper of 1985 on interpolation by functions with sparse spectrum (audit A3, F1) in "Previous results" and in the bibliography; (c) `paper/uniform-density-zero-spectrum` on the sheet and in the index as soon as it is final. `papers` is empty in the index; since the target is `density-zero-spectrum-3`, the scripts find no paper: it should be [density-zero-spectrum] now, and the new paper has to be added later. (d) Bibliography: item `KP` is J. Fourier Anal. Appl. **27** (2021), no. 2, Paper No. 33; in item `Ka` the pages 397–411 are those of the Russian original, the translation has 397–410.
2. *Web addresses.* Some locators lie on personal or departmental pages and were kept, because there is no other one: N180 (abstract of a talk), N196 (preprint of Nie), N219 (note of Beltran, Garrigós and Seeger), and Nazarov's archived page in N166, N228, N231, N235 (the source).
3. "First pass" and "second pass" in N205, N211 and N231 are explained on the sheets and were left.

## Sheets changed

N159, N160, N163, N166, N167, N170, N171, N174, N180, N185, N187, N196, N204, N205, N209, N211, N214, N215, N216, N219, N228, N231, N235 (23 of 24; N161 was not touched). All were rebuilt: 0 overfull, 0 undefined references. Copies of the sheets before the changes: `/tmp/sc/before/`.
