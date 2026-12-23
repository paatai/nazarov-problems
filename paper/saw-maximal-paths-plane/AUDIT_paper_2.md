Curated by Paata Ivanisvili

# Paper audit 2: `paper/saw-maximal-paths-plane` (*On the number of maximal self-avoiding paths*)

22 December 2026, 13:37–13:59 PT. The files of the other paper audit were not opened.

**Two versions.** The file in the paper folder is `main.tex` of 13:26 PT, md5 26e27f23627ff5658d31a373934c1825 (27 pages). `STATUS.md` (13:33 PT) describes a later text, which was not copied to the folder: `/tmp/n210/paper3/main.tex` of 13:33 PT, md5 09e4df4c89555cd9ca7bc4cccb11b0ec (27 pages). I compared the two files completely: they differ only in Section 11 and in one sentence of Section 1.4. I read Sections 1–10 once for both, and Section 11 in both versions.

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 2, MINOR 2. All theorems, lemmas and propositions are correct as printed. One quoted fact is false in the file of 13:26 (MAJOR 1; the text of 13:33 repairs it), and one step in the proof of Proposition 6.1 does not follow as written (MAJOR 2; repaired in the patch). Patches, both tested (no warnings, 27 pages):
- `code_audit2/fixes.diff` against the file of 13:26; it contains the new Section 11;
- `code_audit2/fixes_from_1333.diff` against the file of 13:33.

## 1. Statements that were not checked twice before

"Complete" = read line by line by me, every estimate and every count derived again.

| Statement | Proof complete and correct? |
|---|---|
| Lemmas 2.1–2.5 | yes |
| Lemma 3.1 (staircases, new bounds for the flow) | yes; also tested (Section 3) |
| Theorem 3.2 (re-linking in a ball, new end of the proof) | yes |
| Lemmas 4.1, 4.2 (3×3 rooms) | yes |
| Section 5 and Theorem 1.2 (d ≥ 2, below p_c) | yes. The second check of the source (Part I) does not exist yet |
| Proposition 6.1 (links) | statement correct; **proof complete after fix MAJOR 2** |
| Lemma 6.2, Theorem 6.3, Lemma 6.4 (square with cut corners) | yes |
| Lemmas 7.1, 7.2 (curves, new weight) | yes |
| Theorem 1.5 | yes |
| Propositions 7.3, 7.4, Lemma 7.5 and Theorem 1.1 for p > p_c | yes |
| Lemmas 8.1, 8.2, 9.1, 9.2, 10.1 and Theorem 1.1 at p_c | yes |
| Section 11 in the file of 13:26 | the argument is correct, but it quotes a false statement (MAJOR 1) |
| Section 11 in the file of 13:33: Lemma 11.1 (local uniqueness), Lemma 11.2, Proposition 11.3, Lemmas 11.4, 11.5, Theorem 1.3 | yes |
| Corollary 1.4 | yes |

Points of `STATUS.md` that a referee should check first, with the result:
1. Section 6.3: see MAJOR 2; the induction for (6.4) and the last paragraph (paths to Ω) are correct.
2. Lemma 6.2 and Lemma 7.2: correct. In Lemma 7.2 the weight changes by a factor 1+O(1/ln K) along arcs of diameter O(ln K), and T(γ°) ≤ 5 turns the inequality into one for integers.
3. Theorem 3.2: the count 3k₁ of used sites and the bound 8d−3 are right; the proportion of the ends that are linked in two steps is at least 1/(12d).
4. Proposition 7.3: the numbers 80K₀, 85K₀, 72000K₀ and 4K₀²h = 1/5 are right; both applications of Theorem 6.3 are allowed, because the first and the last site lie outside of Q.
5. Lemma 8.2: c_M depends only on M and p. Lemma 9.2, Steps 2 and 3: correct.
6. Lemma 11.1, Steps 2 and 3 (file of 13:33), Proposition 11.3: correct.

## 2. Issues

**MAJOR 1, Section 11 (file of 13:26), fact (F2).** It says that two sites x, y of infinite open clusters are not joined in the smallest box D that contains the cubes with side 2K+1 around them with a probability of at most e^{−αK}, for all x, y. This is false: for fixed K and |x−y| → ∞ along an axis, D is a long tube of bounded width, some cross-section is closed with a probability that tends to 1, and x, y still lie in the infinite cluster with a probability bounded from below. (The same erratum is F3 in the target.) The proof of Lemma 11.1 uses (F2) only for |x−y| ≤ 3K, where it is true. *Fix:* the text of 13:33, which proves what is needed in the new Lemma 11.1 from Theorem A of Grimmett and Marstrand. I checked this proof line by line: no gap.

**MAJOR 2, Section 6.3, third fact on N.** Curves meet the edges of the lattice only in sites. So N contains no inner points of edges and no open sites, and "N ∪ f does not separate Ω from f′" is weaker than what the next sentence needs, namely that the closure of N does not separate them. Example (`code_audit2/closure_gap.py`): an open path that leads from the surroundings of Ω to those of f′, with N on both sides. All three facts hold as printed, but the component 𝒱 of the complement of the closure of N does not reach f′. In the situation of the paper this cannot happen, because a chord that crosses such a path in one open site contradicts (6.4). *Fix:* the fact is stated for the closure; a separating curve with the smallest number of open sites contains at most one of them, and then (H2) or (6.4) gives a contradiction. Nothing else in the section changes. **This paragraph is new and has been read only by me.**

**MINOR 3, Section 1.5.** "As far as we know" → "As far as we can tell" (house style).

**MINOR 4, Section 1.4, Part I.** "We join only ends of different pieces": two pieces that are already connected must not be joined again. *Fix:* "ends of parts that are not yet connected with each other".

*For the merger, not issues of the text:* `STATUS.md` says 25 references; there are 26.

## 3. Tests (own programs, evidence only)

| Program | Result |
|---|---|
| `stairs_flow.py`, `stairs_flow2.py` | Lemma 3.1: at the sites away from the coordinate planes the loads on the levels 0–5 respect the bounds of the proof for d = 3, 4, 5. The full set of disjoint chains and the property of the lemma were found for d = 2 (m = 10, 40) and d = 3 (m = 12, 24, 36), the full set of chains for d = 4 (m = 20, 28); for d = 4 and m = 12, 16 there are too few chains, in accordance with the hypothesis m ≥ m₀ |
| `closure_gap.py` | the example of MAJOR 2 |

## 4. Literature

Opened: Duminil-Copin et al. (the quotation is exact; Theorems 1 and 2); of Nakajima, Zhang, Jacquet (first paper) and Biskup et al. only the abstracts, which agree with what the paper says; Timár (Lemma 2; it covers the use in Lemma 9.2, with infinite sets), the companion paper [I] (Theorems A and B, Sections 7 and 8: quoted correctly). Bibliographic data: 20 entries compared with Crossref, all correct; the queries for [BK93] and [Ru] returned other papers, so these two were not confirmed there. Not opened: the books and papers of Kesten, Grimmett–Marstrand, Kesten–Zhang, Robertson–Seymour, Talagrand, Russo. For Grimmett–Marstrand I rely on the second reader of the target, who compared Theorem A and Sections 5(b), 5(c) with the source.

## 5. Claims, house rules, new results

- The abstract and the introduction claim nothing beyond the theorems. What is open is said in Sections 1.2 and 1.6.
- Author line, `pdfauthor` and the sentence of the Acknowledgments are exact. No internal jargon.
- **New results on N210.** For every d ≥ 2 and P(max) ≥ 1−q₀(d) the conjecture itself, with the exponential bound, is proved in `targets/saw-maximal-paths-4/constructor_A2.md`. Both checks have reported VALID (`audit_hostile_A2.md`, 13:45 PT; `blind_reconstruction_A2.md`, 13:53 PT), but this is not recorded in `AUDIT.md` or on the sheet yet. When it is recorded, two places of the paper are no longer accurate: "The question (1.1) is open for d ≥ 3 and p_c ≤ p < 1" in Section 1.2, and item 1 of Section 1.6. My patch does not touch them.
