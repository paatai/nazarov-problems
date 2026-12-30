Curated by Paata Ivanisvili

# Status — paper/distributional-uncertainty-tail

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**29 December 2026, 23:38 PT: note on two half-lines.** The note of 29 December in Section 1.1 mentions the weaker form with exp(exp(Cab)), proved in the new paper `paper/one-sided-uncertainty-distribution` (final since 30 December 2026). One reference added; no theorem and no proof changed. `main.tex` md5 ada1a8268a88fdabcc6d0ada7c89ee6c (before: 4c460b3b85a12efa81fa228163cd5005).

**29 December 2026, 19:40 PT: the abstract.** The sentence "If both conditions are in distribution, the question remains open, and we obtain 4π² and π² as lower bounds for C." is replaced: the lower bounds stay; in the second case (exceptional sets on the whole line for f, on the half-line for the Fourier transform) admissible constants exist by a later companion paper (`paper/semi-one-sided-sharp`, Theorem C; problem N134), and the first case is still open; pointer to the note in Section 1.1. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `4c460b3b85a12efa81fa228163cd5005`, `main.pdf` md5 `9add8ef58d55188e68fffb3357aa1f60`, 12 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes. The text before: `main.tex` md5 `46754a0dfe9858689d2f6aba79cbe632`, `main.pdf` md5 `94953265313c692e82819daec86076a8`.

**29 December 2026, 18:40 PT: notes on a later paper.** Dated notes in Sections 1.1 and 1.5: the second of the two questions of Section 1.1 (exceptional sets on the whole line for f, on the half-line for the Fourier transform) has a positive answer (`paper/semi-one-sided-sharp`, Theorem C; problem N134). The first question is open, and so is the critical constant in both cases. New reference [SHARP]; the date line names the notes. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `46754a0dfe9858689d2f6aba79cbe632`, `main.pdf` md5 `94953265313c692e82819daec86076a8`, 12 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes. The text before: `main.tex` md5 `9bb102498eae6b6243084a1da123f452`, `main.pdf` md5 `b302ca2644ad8f6155cb9a83877f9e4f`.

- **Title:** *Sharp constants in one-sided uncertainty principles*. **Pages:** 11, 13 references. **Final version:** 22 December 2026, 05:58 PT.
- **Problem:** N130, question (a) of the sheet with one of the two conditions in distribution. The results for exceptional sets on the whole line and for intervals concern N134. Both questions stay open with two conditions in distribution, and the paper says so.
- **Paper audits** (both read draft 1, `main.tex` md5 12df677e896e23afa67562e8f088fed3): `AUDIT_paper_1.md` cba4384ed5fa7c3a94bc0b8ddcd17767 (ACCEPT WITH FIXES, 0 fatal, 0 major, 6 minor); `AUDIT_paper_2.md` 23116753aa88e11facbd551db028282b (ACCEPT WITH FIXES, 0 fatal, 0 major, 5 minor).
- **Applied fixes:** wording of the abstract and of two sentences in Section 1.2; Nazarov's remark of 1992 and three credits (Beurling's theorem on slits, two papers on the Cauchy process); two small precisions in proofs. Complete list: `REVISIONS.md`.
- **Optional addition of audit 1:** Theorem 3 with C = π² itself. It is in the paper after a complete second check, `SECOND_CHECK_optional.md` a4b03665f4bbfbf45ba00cc978f01d47 (VALID).

## Deviations from the audits
- Where both audits correct the same place (normalization in Section 3.2, φ_k ≢ 0), the text of audit 1 is used.
- N2 and the second half of N5 of audit 2 refer to text that the new proof of Theorem 3 replaces. N4 is adapted to the interval (−b,0) of the new lemma.
- Not used: `code_audit2/optional_1.diff` (second-order term in the old proof of Theorem 3), only one check.
- Reference [Pr]: the credit to Beurling is confirmed by the abstract and by the zbMATH review. The words "also for the relation to random walks" rest on audit 1, whose author opened the paper; I could not open it.

## Files
| File | md5 |
|---|---|
| `main.tex` | ada1a8268a88fdabcc6d0ada7c89ee6c (before the notes of 29 December 2026: 9bb102498eae6b6243084a1da123f452) |
| `main.pdf` | 9add8ef58d55188e68fffb3357aa1f60 (changes with every build) |
| `code_audit2/second_check_constants.py`, `.txt` | 58e27ad39231c242ec6615c3699b40cd, b315733ce2f2c7c8b921079fe0e6e12d |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The PDF was read once completely, and the pages were looked at. The scripts in `code/`, `code_audit1/` and `code_audit2/` are evidence only; the paper does not mention them.

| Source | md5 |
|---|---|
| `targets/distributional-uncertainty-2/constructor_A.md` (with errata) | c81308be20631bb5d9bf5650b43e5a10 |
| `targets/distributional-uncertainty-2/audit_hostile_A.md` | 3b2671cf16ba7ed946d5246efdc9b310 |
| `targets/distributional-uncertainty-2/blind_reconstruction_A.md` | 005260eec1d61c280cb44bf6cc033940 |

## Statements and how they were checked
"Sheet" = both checks of the target and the sheet N130. All statements of draft 1 were also checked line by line in both paper audits.

| Item | Statement | Checked by |
|---|---|---|
| Corollary 4(i), C ≠ 4π² | critical constant 4π² for α_f(a)+σ_f(b), τ_f(a)+β_f(b), τ_f(a)+σ_f(b) | sheet, both paper audits |
| Theorem 1, (1.3) | lower bound with the term K(a+b); **C = 4π² itself is admissible** | both paper audits |
| Theorem 1, (1.4) | exceptional sets on the whole line, critical constant π², also admissible | audit of the target (weaker form), both paper audits |
| Theorem 2 | sharpness with K_k → ∞ along prescribed sequences | sheet (weaker form for 4π²), both paper audits |
| **Theorem 3** (stronger after the audits) | f small off an interval, f̂ in distribution: e^{π²ab}(T̃_f(a)+β_f(b)) → ∞ | every C > π²: both paper audits. C = π²: audit 1 (author), second check VALID |
| Corollary 4(ii), (iv) | critical constant π²; lower bounds 4π² and π² for the open questions | both paper audits |
| Corollary 4(iii) | admissible if and only if C ≥ π² | as Theorem 3 |
| Corollary 5 | localized spectral sets, constant 4π²L (and π²L) | sheet for larger constants, both paper audits |

## Changes elsewhere
**Done at the merge: sheet N130.** Sentence with the link; the words on C = 4π² in "Still open" are removed, because the paper settles this value.

**Done on 22 December 2026, 19:35 PT** (sheet N134 before; all old statements stay true, but they were no longer the best known). The list as it was written at the merge:
1. `problems.yaml`, N130, last words of `our_status`: "and the value C = 4π² with one tail condition" is no longer open.
2. **Sheet N134** (md5 220b500331140acfda948ba12517d050): line 243, "the best constant in (1), which lies in [π,32]" is no longer open. The best constant is π², and C = π² is admissible (Corollary 4(ii)). Line 71: every admissible constant is at least π² (Corollary 4(iv)). For one interval, (6) with q = 1, the best constant is π² as well (Corollary 4(iii)).
3. **`paper/semi-one-sided`**, version 3 (`main.tex`, lines 109, 128, 438, 967) and the draft of version 4 (`main_v4.tex` md5 8851d1101d89e3d1a9410813d02a705a, lines 113, 132, 481, 1225): the best constants in Theorem A and in Theorem F for q = 1 are both π², and they are admissible; the constants for Problem Q are at least π². The version that becomes final should say this and cite the present paper. The numbers that the present paper quotes from there (Propositions 1.1, 4.3, 9.5) are unchanged in the draft of version 4 according to its status file. The sentence "The exact values were posed there as an open problem" stays true for version 3.
4. **`paper/one-sided-morgan-distribution/main.tex`** (md5 bfd7969f88fe8d3f71aaca20f9e0b388), lines 55 and 155 ("every admissible constant exceeds 2π"): at least 4π². Line 666 ("We only know C > 2π"): C ≥ 4π², and with one tail condition the critical constant is 4π².
