Curated by Paata Ivanisvili

# STATUS — paper/random-spectra-zygmund

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Polynomials with random sparse spectrum on sets of positive measure". Version 2.1, 29 December 2026, 20:07 PT. Problem N233 (Nazarov's unsolved problem 5). Target: `targets/random-spectra-compactness`.

| | |
|---|---|
| Pages | 34, 23 references, `amsart` |
| `main.tex` | md5 `ca07d532a111801abbeafe128cce5f8c` (audited version 2.0: `e164e54be48f4cc250afd6f5dd9c2c49`) |
| `main.pdf` | md5 `99897930e8cbfac442ae3455672422da` (contains a time stamp, changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 `b03aec1b9d275b07421923da6ab26404`: ACCEPT WITH FIXES (0 fatal, 0 major, 5 minor, 7 cosmetic, paper and sheet together). Its programs are described in Section 7 of the report; the files were not in the shared folder and are not repeated here |
| Audit 2 | `AUDIT_paper_2.md`, md5 `c6277de135ea2a769a248d06132882eb`: ACCEPT WITH FIXES (0 fatal, 0 major, 8 minor, 7 cosmetic, paper and sheet together); programs in `code_audit2/` |
| Changes | `code_audit2/merged_fixes.diff` (version 2.0 against version 2.1) |

Both auditors derived every step of all proofs again, twice and independently of each other. No theorem, lemma, constant or proof was wrong. In the proofs only one clause was added (Section 10.7), and one case was included in a remark (Section 11.1, last paragraph). No number of a section, theorem, lemma or equation changed.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, no warnings, no undefined references, no overfull or underfull boxes.

## Fixes of the two paper audits

| Item | Place | What was done |
|---|---|---|
| Audit 1 P1 (minor) = audit 2 no. 7 (cosmetic) | Section 1.7 | which sections Section 10 uses; text of audit 1, with "the first part of Theorem 1.3" from audit 2 |
| Audit 1 P2 (minor) = audit 2 no. 3 (minor) and no. 8 (cosmetic) | Sections 1.2 and 1.6 | credits to Hare and Fournier: text of audit 1, with the pointer to Fournier's Remark 7 and, from audit 2, the characterization of the class (Fournier, Theorem 1). In the next sentence "this constant" became "the constant in (1.4)" |
| Audit 1 P3 (minor) | Section 1.6 | the method is credited to Zygmund and, in its quantitative form, to Nazarov |
| Audit 1 P4 (cosmetic) = audit 2 no. 2 (minor) | abstract | F is explicit up to the value of one constant; text of audit 1 |
| Audit 1 P5 (cosmetic) = audit 2 no. 1 (minor) | after Theorem 1.7 | "compact, uniformly in n and φ" is replaced by the exact statement (rank less than 2M plus norm less than δ, where ε and M depend on δ); both texts combined |
| Audit 1 P6 (cosmetic) = audit 2 no. 5 (minor) | Section 1.5 | ½ < p < 1 in the quotation of [RS, Theorem 1.8]; text of audit 2 |
| Audit 1 P7 (cosmetic) | Section 9.1 | range of p in [RS, Lemma 7.3]; the merger checked that the proof there works for all p < 1 |
| Audit 1 P8 (cosmetic) = audit 2 no. 6 (cosmetic) | Section 10.7, *The event* | the proof of Lemma 10.6(a) does not use the condition ‖h‖_q ≤ B‖h‖_2; text of audit 2 |
| Audit 1 P9 (cosmetic) = audit 2 no. 9 (cosmetic) | title of Section 9 | `\texorpdfstring`; the five warnings are gone |
| Audit 2 no. 4 (minor) | Section 1.2 | what the number c in the quotation of [RS, Theorem 1.6] depends on |
| Audit 2 no. 10 (cosmetic) | Section 11.1, last paragraph | ℓβ ≥ 2 in place of ℓβ > 2 |
| Audit 1 S1 (minor) = audit 2 S3 (minor) | sheet, *State of the checks* | the level 1 reconstruction is complete |
| Audit 1 S2 (minor) = audit 2 S2 (minor) | sheet, *Single sets E* | credits to Hare and Fournier |
| Audit 1 S3 (cosmetic) = audit 2 S1 (minor) and S4 (cosmetic) | sheet, header and Step 3 | F is explicit up to one constant |
| Audit 2 S5 (cosmetic) | sheet, Step 3 | the probability in the better bound |

**Optional items that were applied:**
- Audit 1, optional 1: after Theorem 8.1, the only theorem that is quoted without proof, a second source with a detailed proof (Nazarov, Nishry and Sodin, arXiv:1301.0529, Lemma 2.3 and Appendices A–C); new reference [NNS]. The merger opened the source and compared the statement; the exponent 2l+1 there is sufficient for Theorem 1.6.
- Audit 2, o2: Section 1.2, "for all large n" (the sentence was false if ⌊n^p⌋ = 1).
- Audit 2, o3: Section 1.6, "in finite abelian groups" (the same words as in [RS]).
- Audit 2, o4: the companion paper [RS] does not call the question open any more (its version 2.2 has a dated note); the reference now names version 2.2, in which all numbers of statements are unchanged.

**Optional items that were not applied:**
- Audit 1, optional 2 (Proposition 7.1 for all compact connected abelian groups): the proof is not written out in the report. Optional 3 (Section 11.2(2) for Theorem 1.7): not needed, one reader. Optional 4 (the letter D_0 in Section 10.1) and optional 6 ("for M = 1 no step is needed"): matters of taste, no error. Optional 5 (Bonami 1970, Λ(4)-sets whose gaps tend to infinity): a special case of Miheev's theorem that both auditors know only from Fournier's Remark 8.
- Audit 2, o1 (one sentence: random sets with p < ½ occur already in Nazarov 1993, §4.3): one reader. The text is in Section 5 of `AUDIT_paper_2.md`.

Merged by paper auditor 2. Every changed place was read again in the compiled PDF. The combined texts (Sections 1.2 and 1.7, after Theorem 1.7, Section 8) were read by the merger only.

---

## Record of version 2.0 (29 December 2026, 18:50 PT; `main.tex` md5 `e164e54be48f4cc250afd6f5dd9c2c49`)

This is the record of the audited draft, written before the paper audits. Since then both paper auditors have checked every statement of the table "How often the statements were checked", including those marked only with "W"; all are valid. Point 9 below: both auditors opened Fournier 1987 and Hare 1988 (hence the corrected credits); the other sources of that list were still not opened.

Status of that version: draft before the paper audits. (Target checks passed: hostile audits of both routes VALID; two blind reconstructions of all claims B1–B5, one at level 1 (complete at 19:00 PT) and one at level 2: PROVED.)

Version 2.0, 29 December 2026, 18:50 PT. "Polynomials with random sparse spectrum on sets of positive measure". 34 pages, 22 references, `amsart`. Problem N233 (Nazarov's unsolved problem 5); target `targets/random-spectra-compactness`.

| File | md5 |
|---|---|
| `main.tex` | `e164e54be48f4cc250afd6f5dd9c2c49` |
| `main.pdf` | `77ee829ea914422deaa98c9308db5488` (contains a time stamp, changes with every build) |

Sources:

| File | md5 |
|---|---|
| `targets/random-spectra-compactness/constructor_B.md` | `19ccf68e5eef034b6e4e0ae1ddd6804d` |
| `targets/random-spectra-compactness/constructor_A.md` | `1fc4070de930daa402249d265071c1e5` |
| hostile audit of route B (`n233_audit_hostile_B.md`) | `fc343798aa555e6d842dadebf59ce3e2` |
| hostile audit of route A (`n233_audit_hostile_A.md`) | `a8973d526d192d492ce55e5e529eec77` |
| blind reconstruction, level 2 (`n233_blind_reconstruction_B.md`) | `d7aecd3f3a477b8f6cfb1f5db7a3710b` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no undefined references, no overfull boxes; auxiliary files removed.

### Content

- **Theorem 1.1:** for 0 < p < 1 and α ≥ 1 there is C = C(p,α) such that for every n, with probability at least 1 − n^{−α}, ∫_E|f|² ≥ F(μ(E))∫|f|² for all f with spectrum in A_n and all measurable E of positive measure, F(x) = exp(−exp(exp(Cx^{−C}))). **Corollary 1.2:** answer to Nazarov's question (yes).
- Theorem 1.3 (dimension bound), Theorem 1.4 (fixed weights of low complexity), Theorem 1.5 (weak form of Bourgain's theorem with q = 2+2(1−p)/(31−p), short proof), Theorem 1.6 (sets of a fixed measure, better constant), Theorem 1.7 (all functions with small Fourier coefficients), Proposition 1.8 (necessary decay), Proposition 7.1 (for every finite A ⊂ ℤ a dimension bound implies the inequality).
- Sections 2–7 and 9 are a complete proof of Theorem 1.1 that does not quote other results. Section 8 (Theorem 1.6) uses Corollary 3.5′ of Nazarov's memoir of 1993. Section 10 (Theorem 1.7) is route A.

### How often the statements were checked

"H" = hostile audit of the target (text of the constructors), "R" = blind reader B (level 2; own proofs), "W" = the writer of the paper (line by line, also against the sources). No paper auditor has seen the text. A second blind reader (level 1: only the statements B1–B5) proved the qualitative part of Theorem 1.1, Corollary 1.2 and Theorems 1.3, 1.4 and 1.5 as well (`targets/random-spectra-compactness/blind_reconstruction_1.md`, 19:00 PT); this report was not used for the paper.

| Statement in the paper | Proof in the paper | Checked by |
|---|---|---|
| Theorem 1.1, qualitative part (some F > 0, probability → 1), Corollary 1.2 | Sections 2–7, 9 | H (both routes), R, W |
| Theorem 1.1, explicit F for all measures at once, probability 1 − n^{−α} for every n | form of F: also counted by auditor B (3.4 of his report); all measures at once: point 5 of audit B, 3.6 of audit A; details (Sections 6.7, 7.1, Lemma 2.3): writer | W |
| Lemma 2.1 | from the reconstruction | R, W |
| Lemma 2.2 (Turán; elementary proof) | writer; a similar proof is in audit B, 3.5. The statement is known (Nazarov 1993) | W |
| Lemma 2.3 (interpolation) | writer; well known | W |
| Lemmas 2.4, 2.5 | route B | H, W; statements also R |
| Lemmas 3.1, 3.2, 3.3 | reconstruction (3.3 combines two of its lemmas) | R, W |
| Lemma 4.2, Lemma 4.3, Proposition 4.1 | reconstruction | R, W; the statements with other proofs: H; dependence on α: W |
| Proposition 5.1, Corollary 5.2, Theorem 1.4 | route B | H, W; statements also R |
| Lemma 6.1 | reconstruction | R, W; the statement with another proof: H |
| Lemmas 6.2, 6.3, 6.4, Theorem 1.3 (first part) | route B | H, W; statements also R |
| Theorem 1.3, bounds for M, ε, n_0 (Section 6.7) | writer; rough count also in audit B, 3.4 | W |
| Remark 6.5 | point 6 of audit B | H, W |
| Proposition 7.1 | reconstruction, step (a) shortened by the writer | R, W; with a Λ(q) hypothesis also proved in audit B (Lemma F) |
| Theorem 1.6, Proposition 8.2 | Nazarov's proof of 1993 with (G); compare `paper/zygmund-union`, Proposition 3.4 | W |
| Lemma 9.1 | reconstruction | R, W; with the exponent 1/13: H |
| Theorem 1.5 (Section 9.3) | reconstruction, neighbouring scales simplified by the writer | R, W; with q = 2+(1−p)/156: H |
| Theorem 1.7, Section 10 | route A | H, W; **no blind reconstruction**; probability n^{−α}: 3.6 of audit A, W |
| Section 10.1 | Theorem 3 of A with the splitting of B | H (for A), W |
| Proposition 1.8, Section 11.1 | `paper/random-sparse-zygmund`, Theorem 1.4 | two paper audits there; the last paragraph of 11.1: W |

### Points that a paper auditor should attack first

1. Lemma 4.3: the set S is replaced by a random part S_0. The variance (4.5) uses only that b does not belong to H and that S ⊂ A. The set D_0 depends only on S_0, on the rounded coefficients on S_0 and on σ, σ′. The numbers ε and c_1 do not depend on M.
2. Lemma 3.3 and its two applications (Section 4.3, Cases 2 and 3; Section 9.3): the size of the fixed families.
3. Lemma 6.1: the set Z disappears when the last term is integrated over 𝕋. Section 6.2: the order of the parameters (M after H and θ). Section 6.7: the size of the constants, in particular that log n_0 is at most exp(Cm^{−C}).
4. Proposition 7.1: the choice of the level λ_i, the estimate of (Z−y)∖Z, and (7.1).
5. Section 7.1: all measures at once; the set 𝒥 has at most log n elements; the case n < n_0(2^{−j}).
6. Lemma 9.1: T, θ and ι are chosen such that Tθ²ι³ is a constant; the reduction to rounded coefficients.
7. Section 8: quotation of Nazarov's corollary, and the use of (G) for the sets G_t.
8. Sections 10.7 and 10.8: the functions X_j and Y″ are determined by the codes.
9. The literature in Sections 1.2, 1.6 and 9.1. Not opened in the original: Zygmund 1948, Miheev 1975, Fournier 1987, Hare 1988, Kleitman–Winston 1982, Balogh–Morris–Samotij 2015, Saxton–Thomason 2015, Christ–Kiselev 2001, Talagrand 2006 (bibliographic data checked in Crossref or Numdam; content quoted from memory of standard facts, from the audits or from other papers).
