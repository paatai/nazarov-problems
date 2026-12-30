Curated by Paata Ivanisvili

# STATUS: paper/zygmund-union-few-scales

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Zygmund's inequality for unions of spectra: large multiplicities at few scales". Version 1.1, 29 December 2026, 21:08 PT (audited draft: version 1.0, 29 December 2026, 20:33 PT). Problem N132 (stays PARTIAL). Target `targets/union-two-spectra-3`.

| | |
|---|---|
| Pages | 15 (audited draft: 14), 10 references, `amsart` |
| `main.tex` | md5 `82c8c36025a4fd2fc02fb2629b69c99c` (audited draft: `d7171b6b8df315721cd0922f6f9964e3`) |
| `main.pdf` | md5 `3432a18508718c9a77a571c17db9c686` (contains a time stamp, changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 `eff8bc0989e25d8c54e6c6326ff37abb`: 0 fatal, 0 major, 7 minor, 5 cosmetic; programs in `code_audit1/` |
| Audit 2 | `AUDIT_paper_2.md`, md5 `7512e4a485424455682057b684c17ba3`: 0 fatal, 0 major, 3 minor, 2 cosmetic; its programs were not handed in |
| Changes | `code_audit1/merged_fixes.diff` (audited draft against the final text, paper and sheet) |

**General pairs: the question stays open for mu(E) <= 1/2.** Theorem 1.3 (threshold 1/3) has the hypothesis min(M(k),M(-k)) <= R for all k >= 1.

No theorem, lemma, proposition, corollary, proof or number of a statement or formula changed. Merged by paper auditor 1; every changed place was read again in the compiled PDF.

**Correction to audit 1.** Report 1 calls Remark 8.2 valid. That is wrong: its last sentence was false as printed (counterexample g = -1/2, no negative frequencies). Audit 2 found this; its text is now in the paper.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, no warnings, no undefined references, no overfull boxes; all fonts Type 1. (The record of version 1.0 said "no warnings"; there were five hyperref warnings, removed by audit 1, C3.)

## Fixes of the two paper audits

| Item | Place | What was done |
|---|---|---|
| Audit 1 M1 (minor) | Section 1.1 | the two forms of Nazarov's question are equivalent [Iv1, Theorem 1.1] |
| Audit 1 M2 (minor) | Section 1.3 | quoted results: R(Lambda_j) <= R in [Iv3, Theorem 1.2]; digits of bounded size, constants depend on the sequence in [Iv2, Theorem 4] |
| Audit 1 M3 (minor) | Section 2 | [Iv2, Sections 2.2 and 2.3] |
| Audit 1 M4 (minor), C5 (cosmetic) | Section 8, first paragraph; sheet (xix) | singular values larger than mu(E)-delta |
| Audit 1 M5 (minor) | end of Section 1.2; before Proposition 8.4 | an exact version exists in torsion-free groups with at most two pairs |
| Audit 2 no. 1 (minor) | Remark 8.2, last sentence | mean value 0 and norm at most 1 are assumed for g; Lemma 4.2 is quoted |
| Audit 1 C2 = audit 2 no. 3 (cosmetic) | Section 1.2, graph example | "finite simple graph" (text of audit 1; the sheet has the same words in (x)) |
| Audit 1 C1 (cosmetic) | Section 1.4; sheet, outline | one third of a Fejer kernel |
| Audit 1 C3 (cosmetic) | title of Section 6 | bookmark without mathematics |
| Audit 1 C4 (cosmetic) | abstract | "If no k != 0" |
| Audit 1 M6 = audit 2 no. 2 (minor) | sheet (xix) | heading "Theorem 8.1, Remark 8.2, Propositions 8.3-8.5" (both reports combined); new text of audit 2 on Propositions 8.3 and 8.4 |
| Audit 1 M7 (minor) | sheet (xix) | the unproved clause "from which the count would follow" is removed |
| Audit 2 no. 4 (minor) | sheet, outline, "Reduction" | "the condition mu(E) > 1-1/J" |
| Audit 2 no. 5 (cosmetic) | sheet (xvi)(c) | 0 < delta <= 1 |
| Audit 2 O3 (optional; audit 1, M5, has the same example) | after the proof of Proposition 8.4 | one sentence: the number 2 is attained for every K |

**Not applied (optional items only).** Audit 2: O1 = audit 1 optional 1 (Fournier's inequality with its constant: see the open point); O2 (D is counted for each pair (i,j)), O4 (example for "in general"), O5 (Proposition 7.1 with 2^(-1/2) eta), O6 (letter q in Lemma 4.1): proposed by one report only. Audit 1 optional 3 (unused variables in `code/check_theorem_8_1.py`). Audit 1 optional 2 is contained in audit 2 no. 2.

**Open point (literature).** Fournier 1973, Theorem 6: neither auditor could see the complete printed statement; the readable text has a gap after "K depending". Hypotheses and conclusion agree with Section 1.3 (Remark 6 of the article). That K depends on E should be compared with the printed page.

## How often the statements were checked
"H" = hostile audit A of the target, "R" = blind reader (level 1, own proofs), "W" = writer of version 1.0 (W and H are the same reader), "P1", "P2" = paper audits 1 and 2. P1 and P2 read every statement and derived it again.

| Statement | Source of the proof | Checked by |
|---|---|---|
| Theorem 1.1, Corollary 1.2, Proposition 5.1 | constructor; order of the constants written out by W | H, R (own proof), W, P1, P2 |
| Theorem 1.3, Proposition 6.1 | constructor | H, R (own proof), W, P1, P2 |
| Lemma 2.2 (reduction) | blind reader, Lemma 1; other proof: `paper/zygmund-union-large-sets`, Section 2.2 | R, W, P1, P2 |
| Lemmas 3.1, 3.2 | constructor | H, R, W, P1, P2 |
| Lemmas 4.1, 4.2 | constructor's Lemma J, written with quantifiers in place of sequences | H; R has another proof; W, P1, P2 |
| Propositions 7.1, 7.2 | constructor | H, R (own proof), W, P1, P2 |
| Theorem 8.1 | blind reader, S6 | R, W, P1, P2; the constructor's other proof: H |
| Remark 8.2 | W; last sentence: audit 2 | P2; P1 as merger |
| Proposition 8.3 | addition of the hostile auditor (audit, 2.6) | W, P1, P2 |
| Proposition 8.4 | blind reader, S7, simplified by W | audited form: H, R; form of the paper: W, P1, P2 |
| Proposition 8.5 | constructor's Lemma E | H, R, W, P1, P2 |

## Older records (version 1.0)
Sources: `constructor_A.md` md5 `bb04d89b0716c67e99ab6e51ac805822`; hostile audit A md5 `60408244d5793c13407d99ee465a5939`; blind reconstruction (level 1) md5 `e65ebb6050fb643c8104aaab32da276a`. Not in the paper: Lemma A of the target (its hypothesis (ARITH) is false for every R), Proposition D (not used), the explicit bound for separated spectra in the audit (no work on constants). `code/check_theorem_8_1.py` checks Steps 2 and 3 of the proof of Theorem 8.1 exactly for p <= 17. The points to attack listed for the paper auditors are answered in Section 6 of `AUDIT_paper_2.md` and in the table of `AUDIT_paper_1.md`.
