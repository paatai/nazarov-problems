Curated by Paata Ivanisvili

# CONFIRM — `paper/invariant-colouring-gap` (N194), confirmation after the merge

- File read: `main.tex`, md5 `52c944151557e84b06ad975382461c78`; `main.pdf`, md5 `25b77b4ff222ad6c5ed7fb4805d9c932`. Both agree with `STATUS.md`.
- 21 December 2026, 17:30–17:47 PT, final version. The reader did not write, audit or merge the paper.
- Method: word-by-word comparison of the audited draft (md5 `50b8b45edff4f80c8b7db72b9d944b7f`) with the final file, so that every change was seen; then a complete reading of all statements and proofs.

## Verdict

**CONFIRMED.** No correction is needed.

## 1. Demanded fixes

All replacements of audits 1 and 2 are in the text. Every difference between the audited draft and the final file belongs to one of the fixes below; nothing else was changed. Labels, numbering and quoted statements are intact.

| Fix | In the text | Correct in context |
|---|---|---|
| Audit 1, F1 (Lemma 7.1, chords) | yes, in the wording of audit 2 | yes; the cycles (3) and the triangles (4) of Section 7 have no chords |
| Audit 1, F2 (Section 9, free actions of F_2 and S_∞) | yes | yes; the graph is defined in the same sentence, the claim follows from Theorem 1.4(a) and freeness |
| Audit 1, F3 (Proposition 9.1, Y non-empty) | yes | yes |
| Audit 1, F4 (ranges n ≥ 2 and m ≥ 7 odd in Section 1.2) | yes | yes; the ranges of Theorems 8.3 and 8.4 |
| Audit 1, F5 (value ∞) | yes | yes; "only for infinite S" is Lemma 2.1(f) |
| Audit 1, F6 (right-angled Artin groups) | yes, both places | yes |
| Audit 2, fix 1 (Simon and Tomkowicz: paragraph, Corollary 9.3, two entries) | yes, in the version of hostile audit B | yes; proof re-derived, both questions compared with the sources |
| Audit 2, fix 2 (Lemma 7.1) | yes | yes |
| Audit 2, fix 3 (ranges) | yes | yes |
| Audit 2, fix 4 (value ∞) | yes, in the wording of audit 1 | yes |
| Audit 2, fix 5 (Y non-empty) | yes | yes |
| Audit 2, fix 6 (free actions) | yes, in the wording of audit 1 | yes |
| Audit 2, fix 7 (credit for Proposition 9.2, exact places in [CKT]) | yes, three places | yes; Theorem 6.2, Proposition 7.2, Corollary 7.4, Proposition 7.6 seen in the published version |
| Audit 2, fix 8 (known gap, 3k against at least 4k) | yes | yes; Section 4.3 and Remark 4.7 of the source seen |
| Audit 2, fix 9 (subshifts without invariant measure, [BMe]) | yes | yes; Section 9.1 of [BSS] and the introduction of [BMe] seen |
| Audit 2, fix 10 (Proposition 6.1, sentence in Section 1.2, question (4)) | yes, in the version of hostile audit B; question (4) is the new one on residually finite amenable groups | yes; proof re-derived |
| Audit 2, fix 11 (the set D in Theorem 8.3) | yes | yes |
| Audit 2, fix 12 (question asked again by Agol) | yes | yes; title and date seen |
| Audit 2, fix 13 (age of the comparison of frequencies, [Pi]) | yes | yes for Hausdorff (Section 1 of [ST2] seen); [Pi] itself was not available, a second source confirms its result |
| Hostile audit B, blocks 1a–1c, 2a–2c | yes, identical line by line | yes |

## 2. Statements

Compared with `constructor_A.md`, `audit_hostile_A.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md`, `AUDIT.md` and the sheet. No statement, and no sentence of the abstract or the introduction, is stronger than what was verified.

- Quantifiers and ranges: 3 ≤ k ≤ K in Theorems 1.1, 1.3(a), 3.1; K ≥ 3 in Theorems 1.3(b), 1.6 and Proposition 6.1; c ≥ 3 in Corollary 1.2; n ≥ 2 and m ≥ 7 odd in Section 8 (m ≥ 5 only for χ_inv ≥ 4, Remark 8.5); χ ≤ k < χ_inv in Corollary 9.3, with a Γ-invariant algebra, as reconstruction B demands.
- The numbers "Proposition 6.1" and "Corollary 9.3" used on the sheet are right.

## 3. Proofs

Every passage changed by a fix was read line by line, and Sections 2–9 were read completely. I found no gap. Re-derived:

- **Theorem 3.1 (main theorem).** β_δ^j a^δ = s_{δ,j}; (K−1)/(K³+1) < 1/K² and the union bound over K(K−1)/2 pairs; π(s_{δ,j}) = δ ≠ 0 in Z/K; Lemma 3.2, facts (i), (ii), (3.3), the induction in Lemma 3.3; the prescribed places 0, δ², δ²+δ differ by at least 2; the three kinds of edges, also if a b-syllable disappears.
- **Theorem 1.3, Lemma 4.1, Theorem 1.4, Section 5.2, Proposition 5.1.** Complete.
- **Theorem 1.6 and Proposition 6.1.** S is symmetric, generates and omits 1; the two kinds of edges are separated by the number of triangles (at most |T| against at least |N|−4); uniqueness of t′ (conjugation by z preserves M, hence {y_1, y_2}, so z is central); finite stabilizers; Γ∩P has finite index.
- **Theorem 1.7.** Steps 1–5 with Lemma 7.1.
- **Section 8.** Lemma 8.1; 2q ≥ 1 and 4q ≤ 1; c/(m+1) < 4^{−n}; 2/5 ≤ q ≤ 2/m; the map κ; the rules (A), (B).
- **Section 9.** Propositions 9.1, 9.2; Corollary 9.3: existence orbit by orbit, consistency and invariance of ν, null sets.

Own programs (evidence only, not kept): the colouring of Lemma 3.3 for six pairs (k,K) and for S_∞, 534 000 edges, none monochromatic; a finite model of Proposition 6.1 (second kind of edges: 116 or 117 triangles, bound 116; only z = 1 preserves M); Lemma 7.1 for L = 3, 5, 7; the rules and the arithmetic of Theorem 8.4.

## 4. Open problems and credit

- None of the five questions in Section 10 is answered in the paper or on the sheet.
- The credits agree with the sheet (first negative answer: Ferudun; steps 1 and 2 of Theorem 1.7: Barbieri, Sablik, Salo). The strongest wording for novelty is "As far as we know".
- The quotations of the question of Lyons and Schramm and of Question 10.5 of Aldous and Lyons agree with the sources.

## 5. Form

- Author line as prescribed; exactly one sentence on the generation of the proofs, in the prescribed wording; no other mention of tools, companies or addresses.
- Copy compiled in three runs: 0 errors, 0 warnings, 0 undefined references, 0 overfull boxes, 17 pages. The text of the fresh PDF is identical to the text of `main.pdf`. All 24 entries of the bibliography are cited; no label is defined twice.

## 6. Anything else

Nothing.
