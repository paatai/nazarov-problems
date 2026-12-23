Curated by Paata Ivanisvili

# STATUS — paper/invariant-colouring-gap

**Status: FINAL** (21 December 2026, 16:22 PT).

- Title: "Invariant random colourings of Cayley graphs can need arbitrarily many colours". 17 pages, `amsart`.
- Target: `targets/invariant-colouring-gap` (problem N194, question of Lyons and Schramm, 1997; Lyons–Nazarov, arXiv:0911.0092, Section 5).
- Two independent paper audits: `AUDIT_paper_1.md` (ACCEPT WITH FIXES: fatal 0, major 0, minor 6) and `AUDIT_paper_2.md` (ACCEPT WITH FIXES: fatal 0, major 1, a credit, minor 12). No error in a theorem was found. All fixes are in.
- Two statements were added after these audits: Proposition 6.1 (periodic colourings of Cayley graphs) and Corollary 9.3 (question of Simon and Tomkowicz). Both passed a hostile audit and a blind reconstruction of their own (`AUDIT.md` of the target, audit B and reconstruction B).
- Not in the paper: a stronger form of Proposition 6.1 with the free group itself (`targets/invariant-colouring-gap/code_audit_B/insertion1_F2.tex`). It has one check only and is unverified.
- Files and md5 sums: `main.tex` 52c944151557e84b06ad975382461c78, `main.pdf` 25b77b4ff222ad6c5ed7fb4805d9c932.
- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull boxes. Auxiliary files removed.
- The rest of this file describes draft 1 (before the audits).

Source versions: `constructor_A.md` md5 a144020b93d47bd3399a3f94dfc3d1d9 (below: C), `audit_hostile_A.md` md5 26ba460144ea0a05355dc90b5b1a5222 (H),
`blind_reconstruction_A.md` md5 525de235c691cd5226da669b10de077e (B), `problems/N194-*/problem.tex` (sheet).

## Map: statements of the paper → sources

| Paper | Source |
|---|---|
| Theorem 1.1 (all pairs on F_2) | C Theorem 2; B C2 |
| Corollary 1.2 (Aldous–Lyons, Question 10.5, every c ≥ 3) | C Theorem 2, Remark (0), with fix F2; H 2.9; B Section 9, second item |
| Theorem 1.3 (a), (b), (c) (other groups) | C Theorem 3 (a), (b), (c); B C3 (a), (b), (c) |
| Theorem 1.4 (a), (b), (c) (infinite generating set) | C Theorem 4 (a), (b), (c); B C4 (a), (b), (c) |
| Corollary 1.5 (recurrence) | C Corollary 4′, with fix F3; B C4 (d) |
| Theorem 1.6 (periodic colourings; Problem 4.9 of Abrishami et al.) | C Theorem 5; B C5 |
| Theorem 1.7 (non-amenable groups, finitely many orbits) | C Theorem 6, with fix F4; B C6 |
| Lemma 2.1 (a)–(f) | C Lemma 1 (F1)–(F6), with fix F1 (all groups countable, Section 1.5) |
| Lemma 2.2 (forcing) | B Lemma 1; C Lemma 5(a), (c) |
| (3.1), Theorem 3.1 (the sets S_{k,K}) | C Theorem 2, first statement; B C2 |
| Lemma 3.2(a) (rule for a pair of colours) | B Lemma 5; C Lemma 4 |
| Lemma 3.2(b) (filling gaps) | B Lemma 6; C (E1) |
| Section 3.3, facts (i), (ii), (3.3) | C Lemma 2 |
| Lemma 3.3 (extension along the tree) | C Lemma 3; B Lemma 4 |
| Remark 3.4 | C Theorem 2, Remarks (ii), (iii); C Section 10, "Upper bounds", with fix F7 |
| Lemma 4.1 (one end) | B Lemma 8 |
| Section 4, Examples | C Theorem 3, Examples; B C3 (d) |
| Section 5.2, definitions and conventions | C Section 7, "Recurrence", with fix F3; H 2.5; B Section 3, "Conventions" |
| Section 5.2, text after the proof of Corollary 1.5 | C Section 7, "Caveat"; B Section 8, items 4 and 5; H Section 5 ("Closest recent work") |
| Proposition 5.1 | C Proposition 9 |
| Lemma 7.1 (odd cycle gadget) | B Lemma 9 |
| Section 7, two paragraphs after the proof | C Theorem 6, last sentence, and Section 11 (4), with fix F4; B Section 6, Remark, and Section 8, item 6 |
| Lemma 8.1 (count) | C Lemma 5(b) |
| Theorem 8.2 (sixteen generators) | C Theorem 1; B C1 |
| Theorem 8.3 (F_N × Z^n) and the sentence after it | C Theorem A; B C7 (a) |
| Theorem 8.4 (⟨a, b \| a^5 = b^m⟩, m ≥ 7 odd) | C Theorem B; B C7 (b) |
| Remark 8.5 (three colours, all odd m ≥ 5; credit to Ferudun) | C Theorem B and Section 11 (1); H Section 5 |
| Proposition 9.1 and the text after it | C Proposition 7 |
| Proposition 9.2 and the text after it | C Proposition 8 and Section 11 (3), with fix F5 |
| Section 10, questions (1)–(5) | C Section 10, "What stays open", and Section 7 (end of the caveat); H 2.9 (planar case, K_{3,3}) |

Fixes of the hostile audit: F1 Section 1.5; F2 after Corollary 1.2; F3 Section 5.2; F4 Section 1.4 and the end of Section 7; F5 Proposition 9.2 (reason given
there); F6 concerns the sheet only (the argument in Remark (1) of the sheet is Lemma 8.1 here); F7 Remark 3.4; F8 concerns scripts only.

## Deviations from the sources

1. **Order and numbering.** The theorem on all pairs comes first; the examples with 16 generators, F_N × Z^n and ⟨a, b | a^5 = b^m⟩ are in Section 8.
2. **Theorem 3.1, lower bound.** Route of B: Lemma 2.2 and a union bound over the pairs in {1, a, …, a^{K−1}} (C uses the same estimate summed over δ).
3. **Lemma 3.3** is a common form of C Lemma 3 and B Lemma 4: a family (c_i) with c_0 = c is given for every admissible colouring c of a line, and the set of
   admissible colourings is shift invariant. The induction is the same. It is used three times (Theorems 3.1, 1.4(c), 8.2).
4. **Theorem 1.3(a)** with a section F_2 → Γ (route of B).
5. **One end** always from Lemma 4.1 (B Lemma 8). So C Lemma 6 and Stallings' theorem are not needed.
6. **Theorem 1.4(a)** by two applications of Poincaré's recurrence theorem (route of B).
7. **Theorem 1.6** with the graph of C (one path with i + 1 inner vertices and one pendant vertex per generator).
8. **Theorem 1.7 combines the two proofs:** Steps 1, 2 and the edges between reference colours from C, the clause gadgets (odd cycles and triangles) from B. This
   combination is in neither source in exactly this form; the full proof is in the paper. (Private test with a SAT solver over Z/5, Z/6, Z/7 and S_3: with
   two copies of the group in Step 1 the graph is not 3-colourable, with one copy it is, as it must be. Not used in the proof.)
9. **Theorem 8.3** is stated for n ≥ 2 only (C also has n = 1, where χ = χ_inv = 2). The 3-colouring is that of C.
10. **Theorem 8.4** is stated for m ≥ 7. The count "at least two of five" is the double counting of B. For m = 5 the paper states only χ_inv ≥ 4 (Remark 8.5).
11. The optional remarks of the hostile audit (H Section 4, items 1–3, and the example with a simple group in H 2.6) are not in the paper. The remark on
    arXiv:2603.27899 is not in the paper either (H Section 4, item 4), and that preprint is not cited.
12. No numerical checks are mentioned in the paper.

**Errors or gaps found in the sources:** none in statements or proofs. Bibliographic data corrected: "Self-simulable groups" has appeared (Trans. Amer. Math. Soc. 379
(2026), 2255–2306); the sheet cites it as a preprint.

## Bibliography check (21 December 2026)

| Entries | Checked against |
|---|---|
| Lyons–Nazarov; Conley–Kechris; Conley–Kechris–Tucker-Drob; Conley–Marks–Tucker-Drob; Aldous–Lyons; Barbieri–Sablik–Salo; Bergelson–McCutcheon; Tits; Hall; Følner; Serre; Ceccherini-Silberstein–Coornaert | Crossref records (first page only for Følner) |
| Lyons–Nazarov, Aldous–Lyons, Barbieri–Sablik–Salo, Abrishami et al. | arXiv records; volume, issue and number of Abrishami et al. from the arXiv journal reference (Crossref dates the issue 2 February 2026) |
| Bergelson 1996 | author's version (61 pages; Conjecture on p. 55). Crossref gives the chapter as pp. 1–62; the paper has 1–61 |
| Bergelson 2008 | author's copy of the printed pages 28–30 (Conjecture 11.5) |
| Ferudun | Zenodo record (version 1.0; concept DOI in the paper) and text |
| Farhangi | page and text of version 2 (Theorem 2.7) |
| Kechris–Marks; Abért | the files at the quoted addresses |

Quoted statements read in the sources for this draft: Lyons–Nazarov Section 5; Aldous–Lyons Question 10.5; Kechris–Marks Section 6.7 with Problem 6.66 and p. 79; Abért Question 31;
Bergelson–McCutcheon Definitions 1.1–1.2, Theorems 2.4–2.6, Question 4.3 C (page images of the authors' preprint); Abrishami et al. Problem 4.9 (version 3);
Barbieri–Sablik–Salo Section 4 (Propositions 4.1, 4.3); Serre Sections I.1.3 and I.4.1. Not read directly: Theorem 4.9.2 of Ceccherini-Silberstein–Coornaert (quoted from
Proposition 4.1 of Barbieri–Sablik–Salo), items 7.4 and 7.6 of Conley–Kechris–Tucker-Drob (quoted from Kechris–Marks, pp. 78–80), Conley–Kechris (cited only for context).

## What an auditor should check first

1. Lemma 3.3 and the verification of the three kinds of edges in Section 3.4 (this gives χ = k in Theorem 1.1).
2. Lemma 2.2 and the lower bound in Section 3.2.
3. Theorem 1.7, Steps 3–5, because the graph combines the two source proofs.
4. Section 5.2: conventions of Bergelson and McCutcheon.
5. The wording of the credits (Section 1.4, Remark 8.5, end of Section 7).

## Third reader (after the merge; 21 December 2026, 17:51 PT)

A reader who had not written, audited or merged the paper read the final version completely and compared it with the audited draft, the two audits and the verified reports (`CONFIRM.md`, md5 f888d64d8f1a538b568885889bfeadf4). Verdict: **CONFIRMED**. Corrections applied: none.
