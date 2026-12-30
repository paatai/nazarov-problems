Curated by Paata Ivanisvili

# STATUS: paper/turan-constant-four-lists

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 09:07 PT: dated note.** Section 1.3 says now what later results give: 9 in place of 21 for arbitrary lists; A = 4 for all lists if |E| ≤ δ₀|I|; A = 4 for all E if the frequencies are different elements of an arithmetic progression with step at least 2.8/|I|, so that the lists in (c) are settled. The union of two lists in (b) stays open. The reference [L5] names version 1.1. Source: sheet N129, items (a), (b), (f); records of the checks: `targets/turan-constant-four-T`, `-C3`, `-M6` (hostile audit and blind reconstruction each; for the number 9 the blind reconstruction has 20). No theorem and no proof was changed; version number and status stay. `main.tex` md5 a108fd3e781dadeb0cb946e9c8f4d438 (before: 531ca24bf17b57d948941063ffac0848), `main.pdf` 21 pages.

**Later results (30 December 2026, 06:46 PT; the paper stays FINAL and is not changed).** (1) Section 1.3 says that the theorems do not allow mixtures of the different kinds of lists. Mixtures of lists with large spread, small gaps, few different frequencies and few small groups are treated in the second text of `targets/turan-constant-four-C2` (both checks). (2) For all lists the constant is 4 + O((log(|I|/|E|))^(−1/2)), uniformly in n (`targets/turan-constant-four-Z`, both checks). Both are on the sheet N129 and not yet in a paper.

"Turán's lemma for measurable sets: clustered frequencies and blocks of a progression". **Version 1.1, final**, 30 December 2026, 06:38 PT. Problem N129 (stays PARTIAL; the paper says what is open, Section 1.3). Targets `targets/turan-constant-four-M`, `targets/turan-constant-four-P`.

| | |
|---|---|
| Pages | 21, 24 references, `amsart` |
| `main.tex` | md5 `531ca24bf17b57d948941063ffac0848` |
| `main.pdf` | md5 `b28eb08bb5374ed9662da66b37f2aae4` (contains a time stamp) |
| version 1.0, read by both auditors | md5 `c70c4af82f50cb76f6729137de147c7a` |
| `AUDIT_paper_1.md` | md5 `4640886bb73280edb3bec5a3579ae8ef`: 0 fatal, 0 major, 5 minor, 10 cosmetic, 2 optional; programs `code_audit1/` |
| `AUDIT_paper_2.md` | md5 `354ca459c55ebe8e2e9b76460eca7c4d`: 0 fatal, 0 major, 6 minor, 2 cosmetic, 3 optional; programs `code_audit2/` |

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull boxes. The 84 labels of version 1.0 keep their numbers. Every changed place was read again in the PDF. All changes with literal texts: `REVISIONS.md`.

**Checks.** Both auditors derived every statement and every proof of version 1.0 again. This includes the places that only the integrator or one reader had seen before: Theorem 1.2 (common form of M4 and M5), Lemma 6.2, Lemma 4.1(b), Theorem 1.4 with the exact constant 4, and Section 8.4, in which the two source texts are joined. Result of both: the constant 4 without a loss is proved in Theorems 1.2, 1.4, 1.7 and Corollary 1.3. The quoted theorems of Mukhin, Tarasov, Varchenko and of Karp, Mukhin, Tarasov were compared in the originals by both. The merger is the author of audit 1.

| No. | Place | Source |
|---|---|---|
| 1 | abstract | audit 1, 1; audit 2, 1 (same text) |
| 2 | Section 1.1, first paragraph | audit 1, 5a |
| 3 | Section 1.1, first paragraph | audit 1, 4; audit 2, 4 (text of audit 2, shortened) |
| 4 | Section 1.1, second paragraph | audit 1, 6; audit 2, 3 (text of audit 2) |
| 5 | Section 1.2, after Theorem 1.2 | audit 1, 7 |
| 6 | Section 1.3, (v) | audit 1, 8 |
| 7 | Section 1.3 | audit 1, 9 |
| 8 | Section 1.4, Determinants | audit 1, 3; audit 2, 5 (text of audit 2; the sentence on [ALTZ] from audit 1) |
| 9 | Section 1.4, Determinants | audit 1, 10; audit 2, 8 (text of audit 2) |
| 10 | Section 1.5, last paragraph | audit 2, 6 |
| 11 | proof of Lemma 4.2 | audit 1, 11 |
| 12 | proof of Lemma 6.2 | audit 1, 14 |
| 13 | Section 7.3, second display | audit 1, 13 |
| 14 | Section 10, The constant | audit 2, 7 |
| 15 | reference [KP] | audit 1, 12 |
| 16 | bibliography, new reference [N1] | audit 1, 5b |
| 17 | reference [Rep] | audit 1, 2; audit 2, 2 (text of audit 2) |
| 18 | Section 1.2, after Theorem 1.1 | audit 1, O2 (optional; the example is also in constructor_M2.md, Theorem M2) |
| 19 | Section 1.3 | audit 2, optional 1 |
| 20 | Section 8.3, The points $w_l$ | audit 2, optional 3 |
| 21 | `code/constants.py`, last line: 816 in place of 1632 | audit 1, 15 |

Every necessary correction of both reports is applied. **Not applied:** O1 of audit 1 (Theorem 1.7 without the number ε). The proof is complete in the report, but the second report does not mention it, and the rules for mergers ask for both readings. The version with O1 is ready in the folder `merge/turan-constant-four-lists-O1` of the exchange store. Also not applied: optional improvement 2 of audit 2 (a weaker condition on the spread in Corollary 1.6; not necessary).

**Not opened by the auditors:** Coppel, Garnett–Marshall, Harish-Chandra, Itzykson–Zuber, Nazarov 1993, Pólya (page numbers), Ransford (Theorem 5.3.2), Remez, Turán; and Carnicer–Mainar–Peña and Troch (only the bibliographic data were compared). The page number of [N1] is taken from `paper/turan-exact-l2`.

# Record of version 1.0 (30 December 2026, 05:11 PT)

| | |
|---|---|
| Sources | `targets/turan-constant-four-M/`: `constructor_M2.md` 1e27d451d0295fe12bbcaf90a794c885, `audit_hostile_M.md` 007736c89a1d041448b81d2cc57c759b, `blind_reconstruction_M.md` fc9d1374df69a254e05812ebb6f7b2fd; `targets/turan-constant-four-P/`: `constructor_P.md` 2e60f565fbd8a3c292616623998de4e2, `audit_hostile_P.md` 4e1348f4d99735f3eebe43f21bc02506, `blind_reconstruction_P.md` b052967ba7b014b161194da5e50185a9 |
| Companion | `paper/turan-constant-four-sets` (line C2). Two papers were made, because the methods are different: determinants and zeros here, removal of frequencies there |

## Content and origin of the proofs

| Statement | In the targets | Proof taken from |
|---|---|---|
| Theorem 2.1, Propositions 2.2, 2.3 | Theorem W of M; Proposition 2.1 of P | both blind readers; coinciding zeros by density (hostile M, issue 1); polynomials as a limit of different exponents (blind P), so the case h = 0 of the quoted theorem is not needed |
| Lemma 3.1, Proposition 3.2 | Lemma J, Proposition P of M | blind M, with μ_* + Σ1/m_s + (k−1)/abs(β) |
| Theorem 1.1 | M1, M2 | blind M; one formula with the numbers 3 and 16 |
| Lemma 4.1(b), Theorem 1.2, Corollary 1.3 | Lemma R, M4, M5 | hostile M, Section 3.5 (exact constant 4), and blind M; **joined by the integrator** |
| Theorem 1.4 | M3 | hostile M, Section 3.5 (exact constant 4); elementary estimate in place of the inequality of Montgomery and Vaughan (blind M) |
| Theorem 1.5, Corollary 1.6 | Theorems L, L⁺ of P | blind P: 1.81 in Proposition 8.2, C = 15; the factor 8 became 1 |
| Theorem 1.7 | Theorem D of P | both texts; constant c_n(r) in place of (4r)^{n−1} |

The eight points that the integrator had listed for the auditors were all examined; see Section 4 of audit 1 and Section 3 of audit 2.
