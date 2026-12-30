Curated by Paata Ivanisvili

# STATUS — paper/semi-one-sided-extremal

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

## Version 1.3 (19:40 PT, 29 December 2026): the abstract says that the question is answered; the paper stays FINAL

In the abstract "this is open" is replaced: the question was open when the paper was written, it has been answered in the meantime (`paper/semi-one-sided-sharp`, Theorem C; problem N134), and the reader is referred to the dated note in Section 1.1. The next sentence says "the question" in place of "it".
No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `26d136c94557047773b48da28cb17803`, `main.pdf` md5 `96f813d7d63506ba0d1f043e4b2d4bf1`, 14 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes.
The text before: `main.tex` md5 `0474791c0641d48d39053b7c0b2b54c4`, `main.pdf` md5 `6a47e95cd65c0e11885d9211b54dfd4f`. The record of that text follows.

## Version 1.2 (18:40 PT, 29 December 2026): the question of Nazarov is answered in a later paper; the paper stays FINAL

One dated note in Section 1.1: the answer to Nazarov's question is yes (`paper/semi-one-sided-sharp`, Theorem C; problem N134), and the inequality (1.2) holds for all measures with absolute constants (Corollary D there). Conjecture 1 stays open. New reference [SHARP]. The words "this is open" in the abstract describe the state of 22 December 2026.
No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `0474791c0641d48d39053b7c0b2b54c4`, `main.pdf` md5 `6a47e95cd65c0e11885d9211b54dfd4f`, 14 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes.
The text before: `main.tex` md5 `496247710b3171df65d0d2bcb4c2a644`, `main.pdf` md5 `d115c678ab8481fdf1d29d4e753e3b9e`. The record of that text follows.

## Version 1.1 (20:58 PT, 22 December 2026): the conjecture holds for all point masses; the paper stays FINAL

Two sentences after Theorem 5 state what was proved after the paper was written: the condition of the theorem is satisfied for all finite sets K, so Conjecture 1 holds for all point masses, and for equal masses at the points ζ with ζ^d = w (sheet N134, items (12) and (13); `targets/laguerre-gaps`, both checks positive for both parts). The proofs are not in this paper. New reference [N134]. The question of Nazarov stays open.
No theorem, proof or number of a statement changed. The author line is unchanged. The version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
Acknowledgments: standard acknowledgment sentence.
14 pages. `main.tex` md5 `496247710b3171df65d0d2bcb4c2a644`, `main.pdf` md5 `d115c678ab8481fdf1d29d4e753e3b9e`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here.
The version before: `main.tex` md5 `65f02cb046e9c2d7699c0c8cbfdced34`, `main.pdf` md5 `bd778beb8f28eda6c511e7a1a56500e0`; its record follows.

- **Title:** "An extremal problem for functions without zeros and Nazarov's semi-one-sided uniqueness theorem". **Pages:** 14. **Final version:** 22 December 2026, 14:55 PT.
- **Problem:** N134 (Nazarov's question whether the logarithm in Theorem 2.4 of his 1993 paper is needed). The question stays open. The paper contains items (9)–(11) of the sheet. It complements `paper/semi-one-sided` (version 4, final), which contains items (0)–(8).
- **Paper audits** (both read draft 1, `main.tex` md5 e5b3421d9b5d2718e24f0cbd5873a8e8): `audit1.md` 2c76f47ed2f212a19efdcbeaf390e7a5 (0 fatal, 0 major, 10 minor); `audit2.md` 8493ecbac53360889d3ff2654e855d86 (0 fatal, 0 major, 6 minor). The two reports are independent; three issues were found by both (the word "positive" in the abstract, the data of Proposition 1.4(b), the credit to Stupin).

| File | md5 |
|---|---|
| `main.tex` | 65f02cb046e9c2d7699c0c8cbfdced34 |
| `main.pdf` (14 pages) | bd778beb8f28eda6c511e7a1a56500e0 |
| `code/verify_examples.py`, `.out` | 15edd877121362f25980357b59fc9652, e32aa3f751e1a48c92541fc140e77f92 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, warnings, undefined references, overfull or underfull boxes. No proof uses a computation, except Proposition 1.4(b), (c), which rest on ball arithmetic (`code/verify_examples.py`, about 50 seconds; only a comment was corrected after the audits, the output is the same).

## Deviations from the audits
1. *Known range of inequality (1.3) (audit 1, issue 10; audit 2, M1).* Both audits credit Stupin (2010) for log(1/|a₀|) ≤ 2/(k−1). The merger opened two later papers of Stupin (2024, 2025) and changed the text of audit 1 in two points. (i) Larger explicit ranges are known: Theorem 4.1 of the paper of 2024 (new reference [St2]; for k = 3, 4, 5, 6 up to 3/2, 3−√3, 1.129…, 1.037…; recomputed). (ii) Audit 1 proposed the sentence that Stupin (2010) conjectures the stronger inequality for all k if |a₀| ≥ e^(−2). It is left out, because this conjecture is false for k = 3: the best range there ends at log(1/|a₀|) ≈ 1.65 (Prokhorov and Szynal, quoted in [St2]); own maximization: 1.16 times the bound at 1.9.
2. *Peretz (1992)* was not opened. His theorem is quoted after [St2, Theorem 3.1], and the text says so.
3. The points that both audits raise (the word "positive" in the abstract; the data of Proposition 1.4(b)) have the wording of audit 1.
4. The two optional additions (Conjecture 1 for K = {k}, k ≤ 7; the theorem on Laguerre polynomials with gaps) are not used, because there was no decision on them before the deadline. Both can be added in a version 2 without further work: `code_audit2/final_to_K.diff` (15 pages), `final_to_L.diff` (19 pages) and `final_to_KL.diff` (both, 19 pages) are to be applied to the final `main.tex` (`patch -p1`; tested, no warnings). They contain the texts prepared in audit 1 with the corrections 1 and 2 above, the case of equality for K = {k}, and the credit to Volkmer (2020) that `targets/laguerre-gaps` asks for. The author of audit 2 read both texts line by line (14:37–14:46 PT) and found no gap, including the extension of the second one to equal masses at the d-th roots of a point; own tests: `code_audit2/check_additions.py`.
5. The draft called Conjecture 1 open for point masses and general sets K. This is no longer true (`targets/laguerre-gaps`, sheet N134, item (12)), so these words are deleted. The paper does not state the new theorem.

## Sources and checks
S5 = `targets/semi-one-sided-5`, S6 = `targets/semi-one-sided-6`, Sm = `targets/semi-one-sided-maximizers`. "Both" = hostile audit and blind reconstruction VALID.

| Statement | Source | Checks |
|---|---|---|
| Theorem A (quoted) | `paper/semi-one-sided` (version 4), Proposition 8.1(c) | paper final; quotation compared by both paper auditors |
| Theorem 1 | S5 A, Theorem 1; sheet (9)(a) | both |
| Conjecture 1, inequality (1.3), its cases of equality | S5 A; sheet (9)(b) | both |
| Theorem 2(a) | S5 A, Theorem 2 | both |
| Theorem 2(b) | sheet (9)(b); proof of the sheet | both, with different proofs |
| Theorem 2(c) | S5: audit A, Section 5; blind A, 8.3(b)(iv) | both |
| Lemmas 2.2(d), 2.3 | S5 A, Proposition 3; proof of the blind reconstruction | both |
| Theorem 3(a), (b) | Sm A, Theorem 1, Proposition 2; proof of the blind reconstruction | both |
| Theorem 3(c) | Sm A, Proposition 4, Corollary 5(ii) | both; the proof of (1.4) was written for the paper and read by both paper auditors |
| Corollary 1.1(a) | S5 audit A (4′), blind A (Proposition 8); with Λ: S5 audit A2 (6′); sheet (9)(d) | two readers each |
| Corollary 1.1(b) | Sm A, Corollary 3(iii) | both |
| Theorem 4, Corollary 1.2 | S6 A, Theorems 1, 4, Corollaries 3, 5 with #W instead of w+1; proof of the blind reconstruction | both |
| Theorem 5, first part | S5 A2, Corollary 5.1 | both; direct proof for Laguerre polynomials, read by both paper auditors |
| Theorem 5, K = {1,…,n−1,k} | S5 audit A2, Proposition C | two readers |
| Proposition 1.3 and the example for k = 3 | Sm A2, Proposition 7, Remark 8 | both; sheet (11)(d) |
| Proposition 1.4(a) | S5 | three independent counterexamples |
| Proposition 1.4(b) | S5 audit A2; recomputed by the recorder, by the program of the paper and by paper auditor 1 | two readers |
| Proposition 1.4(c) | S5 A2 | both |
| Proposition 1.4(d) | Sm blind A2 (exact example) | both |

## Left out
*Verified, not in the paper:* Conjecture 1 for one point mass and all K (`targets/laguerre-gaps`, part A; see deviation 4); Sm A2, Proposition 9 and Remark 10 (not needed). *Two complete readings, no blind reconstruction:* Conjecture 1 for K = {k}, 3 ≤ k ≤ 7 (see deviation 4). *One reader only:* the unboundedness of ∫|v|²dμ̄ for fixed mass (S5 audit A2, Proposition B); Theorem J and Lemma 8.2 of S6 audit A, a new case of the question itself; the remarks of Sm audit A, Sections 3 and 5; |f(a)|² ≤ #S·‖f‖_a² for sums of #S Laguerre polynomials (`targets/laguerre-gaps`, audit A; since then it has passed both checks, as a part of A2). *In audit when the paper was finished:* part A2 of `targets/laguerre-gaps` (verified since, 15:34 PT, sheet N134, item (13)). If Theorem J is confirmed by a second reader, it should be added in a new version.

*Literature seen but not cited:* D. L. Stupin and V. G. Sheretov, arXiv:2611.39854 (November 2026), a local form of the Krzyż conjecture (only the abstract was read).
