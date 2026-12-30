Curated by Paata Ivanisvili

# STATUS: `paper/szego-all-weights/` (problem N149, fourth paper)

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

**Version 1, final**, 29 December 2026, 11:15 PM PT. "An exact higher-order Szegő condition for every polynomial weight". 27 pages, 34 references, `amsart`. Target: `targets/szego-all-weights/` (record of the checks of the proofs: `AUDIT.md` there).

| File | md5 |
|---|---|
| `main.tex` | 43d0bcb1ca1a88117d5558aff9099bb5 |
| `main.pdf` (contains a time stamp, changes with every build) | 025b907d031a477d0b0e458526cdfe62 |
| draft that both auditors read (version 0.9, 26 pages, 29 references) | f33475cda70a1d417f528645021ad6aa |
| `code/` (evidence only, unchanged) | see the older record below |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull boxes; auxiliary files removed.

**Paper audits.** Both read the whole draft and worked independently of each other. All theorems and proofs are correct. Both found the same major issue; it concerns a credit and no proof.

| Audit | Verdict | Issues | md5 | Programs |
|---|---|---|---|---|
| `AUDIT_paper_1.md` | ACCEPT WITH FIXES | 1 major (credit), 1 minor, 2 cosmetic, 3 optional | bfec49bc722135a026462d4e6a50e87b | `code_audit1/` |
| `AUDIT_paper_2.md` | ACCEPT WITH FIXES | 1 major (credit), 3 cosmetic, 3 optional | 4d51053812771a3ad5a838d9ccc722ad | `code_audit2/` (in the report: `n149_all_AUDIT_paper_2_code/`) |

The merger is the author of audit 1. Every changed place was read again in the final PDF with its surroundings. A program compared the numbers of all 133 labels of the draft: none has changed. New is only formula (10.1) in Section 10. The printed numbers of the references change.

## 0. The fixes, and where they were made

A1-n and A2-n are issue n of audit 1 and 2; letters and O are optional items.

| | Place | Content | Source |
|---|---|---|---|
| 1 | 1.5, "Minimizers" | the functions B/A_B, their uniqueness, their extremal property and the continuous dependence are known for all W, also if W has zeros on the circle; new is only the equivalence (1.10) | A1-1, A2-1 (major); text of A2, made exact after the sources, see below |
| 2 | after Theorem 1.7 | "The first statement is known; see Section 1.5." | A2-1 |
| 3 | 7.2, before Lemma 7.1 | Lemmas 7.1 and 7.2 are essentially contained in [4] | A1-1 |
| 4 | references [4], [13], [15], [16] | Byrnes–Georgiou–Lindquist–Megretski 2006, Georgiou 1983, 1999, 2001 | A1-1, A2-1; [13] and [16] added by the merger |
| 5 | Remark 6.2 | the denominator is "suitably normalized"; the factor 2 is removed | A1-2, A2-3; text of A2 |
| 6 | 8.3, proof of Lemma 8.2, Step 3 | value of 𝖺 for large X (a constant of modulus 1) | A1-3 |
| 7 | 1.5, "Local densities" | "what such a function looks like" | A1-4 |
| 8 | 9.1, (F6) | "Lemma 4.2 and its proof" | A2-2 |
| 9 | 10, item 4 | one point and two opposite points count as regular polygons | A2-4 |
| 10 | 10, item 2 with (10.1); sentence after Theorem 1.4 | for A_* = (2∓x)² the condition of Theorem 1.4 is also necessary, with proof | A2-O1; the merger derived every step again and tested (10.1) with an own program (`code_audit1/section10_item2.py`) |
| 11 | 1.5, "Local densities", first sentence | the assumption p_n → 1, q_n → 0 of the source | A2-O2 |
| 12 | 10, item 3; reference [34] | partial results of Zlatoš for m = 2 | A2-O3 |

**Not applied** (optional items of audit 1): (a) a second bound in (4.6), because the reflection in the proof covers it; (b) the first version of [5], because the credit to the same authors is there; (c) a paper of Byrnes, Lindquist and Zhou (1994), because nobody of us has read it.

## The credit in Section 1.5: what was read

The abstract of the draft makes no claim about the minimizers and is unchanged.

| Statement | Source, and how it was read |
|---|---|
| for every nonnegative W ≢ 0 of degree ≤ L and given data there is at least one extension | Georgiou, thesis 1983, Theorem (7.1), p. 53; "dissipation polynomial" means nonnegative on the circle, p. 30. Read in the scan on the author's page |
| conjecture that it is unique | the same thesis, Conjecture (7.7), p. 58 |
| uniqueness for W > 0 | Byrnes, Lindquist, Gusev, Matveev 1995 (preprint; abstract, introduction and Section 2 read) |
| uniqueness for W with zeros on the circle | Georgiou, IEEE Trans. Automat. Control 44 (1999), 631–635. **Only the abstract was accessible.** It agrees with three later accounts that were read: Georgiou 2001, p. 274 ("The proof was completed in (Georgiou, 1999) to encompass the case of σ having roots on the boundary"), Byrnes–Georgiou–Lindquist 2001, introduction, and Byrnes–Georgiou–Lindquist–Megretski 2006, after Theorem 22 |
| statement for Schur functions | Georgiou 2001, Theorem 1 and Remark 1 (Section 3 read) |
| B/A_B is the only minimizer, for every W | Byrnes–Georgiou–Lindquist–Megretski 2006, Theorem 5; Theorem 18 for the continuity (full text opened; introduction, Theorems 1, 5, 14, 18, 22 and the text around them read) |

So Georgiou's theorem is the uniqueness of the function B/A_B for given W. That these functions are the unique minimizers is, if W has zeros on the circle, the theorem of 2006.

# Older record (version 0.9, draft, 29 December 2026, 21:13 PT)

`code/check_formulas.py` (md5 e4651363366993b4570178cf191eb9c7) and `code/check_linear_part.py` (md5 6cf217f4df7795247ecfbce59c75840c), with outputs: evidence only.

## Sources

| Source | md5 |
|---|---|
| `targets/szego-all-weights/constructor_A.md` | f65642c865493b4994faca8d014317b9 |
| `targets/szego-all-weights/blind_statements_A.md` | 7698f8356f60edbf375d64502129ea25 |
| blind reconstruction 1 (Claims A, B, C, D, G) | ece4d8dc994acedec3001de9010d97a3 |
| blind reconstruction 2 (Claims E, F) | d5e3f92b77a19fb2cc44dd146c80feac |
| hostile audit (final; no fatal issue; D(3′) valid for every A) | b70658264775476a8bf1b7ae66827041 |

## Theorems, and where the proofs come from

| Paper | Sheet | Claim | Proof taken from |
|---|---|---|---|
| Theorem 1.1 (minimizers), Section 3 | Theorem 19 | A | blind 1, Section 2 |
| Theorem 1.2 (exact condition), Section 4 | Theorem 19(a) | B | blind 1, Section 3 |
| Theorem 1.3 (linear part, every A), Section 6.2 | Theorem 19(b) | D(3) | blind 1, Section 6. For A(2)A(−2) = 0 this is the only proof |
| Theorem 1.4 (one sufficient condition), Section 5 | Theorem 19(c) | C | blind 1, Section 5 |
| Proposition 6.1, example after it | text after Theorem 19 | D(1), D(2) | blind 1; example: constructor, II.9 |
| Proposition 6.3 (A = x²) | text after Theorem 19 | D(4) | blind 1 |
| Corollary 6.5 (theorem of Laptev, Naboko and Safronov) | – | consequence of II.15 | constructor, rewritten with Lemma 6.4 |
| Theorem 1.7 (circle), Section 7 | Theorem 21 | G | blind 1, Section 4 |
| Proposition 7.4, Section 7.4 | text after Theorem 21 | remarks in Part I | constructor, Part I |
| Theorem 1.5 (classification), Section 8 | Theorem 20 | E | Lemma 8.2 and Lemma 8.3(ii): blind 2, Sections 12–14; Lemma 8.3(i), (iii) and Lemma 8.4: constructor, Lemmas III.3, III.6, III.8 |
| Theorem 1.6 (A = (2−x)⁴), Section 9 | Theorem 20(d) | F | constructor, Theorem III.9 |

Sections 2–7 are self-contained; they quote only standard theorems (Weyl, Fejér–Riesz, Geronimus, invariance of domain, Denisov–Rakhmanov, Rakhmanov, Boole's identity is proved). Sections 8 and 9 quote the papers `jacobi-higher-order-szego` [I], `-2` [II] and `simon-one-critical-point` [III]; the list is in Section 8.1 (F1–F5), Section 9.1 (F6–F8) and in the proof of Theorem 1.5.

## Points for a paper auditor

1. Theorem 1.3 for A(2)A(−2) = 0: one proof only (Section 6.2, Step 4: the weak limit g, no concentration at the zeros of A). The hostile auditor (Section 3.4 of his report: VALID), two readers of the status panel and the integrator checked it line by line, and all of them tested it with own programs (A = (x−2)², the integrator also A = (4−x²)²).
2. Lemma 4.3: Boole's identity for the next state, the constant 1/18, the sets E_0, E_1.
3. Lemma 4.4, Steps 2 and 5: the cut-off function and the sign of the perturbation at both edges.
4. Texts that were written or changed by the integrator: Lemma 6.4 and the proof of Corollary 6.5; (F1), last sentence (semicontinuity along a subsequence); Lemma 8.1(b); the uniform convergence in Lemma 8.3(iii); Step 2 of Lemma 9.1 (written out from the proof of [III, Lemma 8.1]); the reduction of Theorem 1.6(a) to (b).
5. The quoted statements of [I], [II], [III] (numbers and hypotheses).
6. The credits to systems theory in Section 1.5.
