Curated by Paata Ivanisvili

# STATUS — paper/mps-critical-length-counterexample

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"The McGehee–Pigno–Smith inequality for real frequencies fails at the critical length". Version 1.0, final text of 29 December 2026, 19:33 PT. Problem N138 (question of Nazarov, 1995: is Δ = 1 allowed? Answer: no). Target: `targets/mps-critical-length-2`. Companion papers: `paper/mps-inequality` ([Iv]) and `paper/mps-critical-length` ([Iv2]); their positive theorems stay valid.

| | |
|---|---|
| Pages | 10 (audited draft: 9), `amsart` |
| `main.tex` | md5 `79ed623e13157f3224bf98cbdf6aa778` (audited draft: `b478be5ad78bf0424b4457f4b9b4b961`) |
| `main.pdf` | md5 `dbe1713ab95be6491dc56460cafee44e` (contains a time stamp, changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 `0a25e1fb878f4959a0529f90aa1362ff`: ACCEPT WITH FIXES (0 fatal, 1 major, 4 minor, 5 cosmetic); programs and `outputs.txt` in `code_audit1/` |
| Audit 2 | `AUDIT_paper_2.md`, md5 `4ab42fef1405451efcca9e12a9cbeff6`: ACCEPT WITH FIXES (0 fatal, 0 major, 3 minor, 4 cosmetic); its programs are not in the shared folder |
| Changes | `code_audit1/merged_fixes.diff` (audited draft against the final text) |

Both auditors derived every line of all proofs again, independently of each other: Lemmas 2.1, 2.2, 3.1 and Theorems 1.1–1.3 are right as they were printed, with all constants; the exponent 1/4 has three readers now. The major issue of audit 1 concerns an open question, not a proof: Question 5.3(b) of the draft (gaps at most G, 1 < G < 2) is answered by the proof of the paper itself. The answer is no for every G > 1; this is the new Proposition 3.2.

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes. No number of a theorem, lemma, equation, question or section of the draft changed. New are Section 3.6 and Proposition 3.2; Question 5.3 has lost its part (b).

## Proposition 3.2: who has read it

Statement and proof are by paper auditor 1 (audit 1, issue 1). Auditor 2 had written that the example does not decide Question 5.3, after a try with two half jumps in place of one jump. Because of this disagreement the merger gave the text to a second, independent reader (29 December 2026, 19:11–19:30 PT), who derived everything again: **VALID**, all constants right. Report: `AUDIT_prop_3_2.md`; programs and output: `code_audit_prop_3_2/`. The remark of auditor 2 is right for half jumps, but it does not concern the proposition: there the additional frequencies have the coefficient 0, the residue makes a full turn less b from run to run, and both ends of the interval are alike.

The reader found one mistake outside the proposition, in the text after Question 5.3 ("Without a condition on the residues it is no" is right only for Q > 1; the draft had the same slip), and proposed five clearer wordings (abstract, proof of (a) in three places, last sentence of Section 3.6). All six are carried out. The sentence of the abstract stands now after the one on the single sequence, so that it cannot be connected with the constant C of the rate. The final wording of these six places was compared with the reader's text by the merger only.

## Fixes of the two paper audits

| Place | Audit 1 | Audit 2 | What was done |
|---|---|---|---|
| Section 3.6 (new); abstract; 1.2 (after Theorems 1.1 and 1.3); 4, last paragraph but one; 5.3 | 1 (major) | – | Proposition 3.2: gaps in [1, 1+δ] for every δ > 0, and one sequence with gaps tending to 1; Question 9.4(b) of [Iv] is answered for every G > 1; Question 5.3 keeps only the part on arcs |
| 1.2, after Theorem 1.3; 5, after Question 5.4 | 2 | – | "upper uniform density", with the definition; for the ordinary density the statement is false |
| 1.3 | 3 | 1 | the L² bound holds for u, not for h; text of audit 2 |
| 1.4, "Methods" | 6 | 3 | which lower bounds are proved by duality; text of audit 2 |
| 3.5 | 7 | 4 | order of the choice of β and R, stationary point in y (text of audit 2); the constant K is called B there |
| 5, after Question 5.2 | 8 | 2 | "We do not decide the cases … here" in place of "The first open cases are …"; the gaps in [Iv2, Section 10] |
| preamble | 9 | 5 | unused macro removed |
| 1.1 | optional 5 | optional 5 | the author's own English words |
| Sheet N138 | 5, 10 | 2, 6 | see `CHANGES.md` |
| Notes in the two older papers | 4 | 7, optional 6 | corrected patches `targets/mps-critical-length-2/pointer_*.diff` |
| `AUDIT.md`, `INTEGRATION.md` of the target | 1(g), 4 | 2, 7 | corrected |

**Where the final text differs from the text proposed in a report.**
- *Audit 1, issue 1.* The new subsection stands after the second example (3.6 and not 3.5), so that no number changes. "Let δ > 0" is now in part (a) only, and the clarifications of the second reader are built in.
- *Audit 2, issue 1.* "the parts that come from the functions u_k" in place of a formula with R_k, which is defined only in Section 3.1.
- *Audit 2, issue 7.* The proposed sentence for `paper/mps-inequality` names Question 9.4(b) for 1 < G < 2 among the undecided ones; this is outdated by Proposition 3.2.
- *Audit 2, issues 2 and 6(b), sheet.* The two proposed sentences on finitely many cosets are combined.

**Not applied (all optional).** Audit 1: no. 1 (exponent 3/10 in place of 1/4; explicit exponents are not a goal of the paper, and the text after Theorem 1.2 says already that 1/4 is not expected to be optimal), 2, 4. Audit 2: nos. 1–4 (each in one report only). The Appendix of audit 2 (a positive answer for the cosets {0, ½}) is not used: it is not audited. The same holds for `constructor_A3.md`–`constructor_A7.md` of the target, which announce positive answers for finitely many cosets and better rates. The words "We do not decide … here" stay right in every case.

**Checks at the merge** (by paper auditor 1). `merged_fixes.diff` turns the audited draft into the final text; nothing else was changed. All changed places were read in the compiled PDF with the text around them (pages 1–3 and 6–10; sheet, pages 1, 4–6, 9, 10). The numbers of audit 2 for the L² norm of h were computed again (`l2_norm_of_h.py`).

---

## Record of the draft (29 December 2026, 18:03 PT; `main.tex` md5 `b478be5ad78bf0424b4457f4b9b4b961`, 9 pages)

In this record "the writer" is the integrator. The table on what covers the statements describes the time before the paper audits.

### Sources

| Source | md5 | Used for |
|---|---|---|
| `constructor_A.md` | 93612267b785957e40a9d2c489f321f6 | the example and the estimates |
| `n138_audit_hostile_A.md` | 8ce2dae1783272b5c0d65339eb9181e0 | remarks R1 (real coefficients), R2 (one sequence), R3 (number of runs; Questions 9.1, 9.4(b), 9.5 of [Iv]) |
| `n138_blind_reconstruction.md` | 62ac2c70af0f614cf140cd214385e326 | second example, sketched in Section 3.5 |
| `short_proof_integrator.md` | 91ee55aaf16b21a7143c536a178b21b5 | the form of the proof in Sections 2 and 3 |

Literature opened by the writer on 29 December 2026: Nazarov's article (Russian original on Math-Net.Ru; the quoted sentence is on p. 107), arXiv:2311.17714 and the published version of this survey (Question 2 and the text before it; Section 2.2; Theorem 4.2), arXiv:2303.10919 (introduction, Theorem 1.1), arXiv:2409.07093 (Theorems 1.4, 1.5 and the text between them), arXiv:0711.0676 (Theorem 5). The data of the other entries were taken over from the bibliographies of the two companion papers, where they had been checked. All theorem numbers of [Iv] and [Iv2] were compared with the present PDF files.

### Statements and what covers them

| Paper | Covered by |
|---|---|
| Theorem 1.1 | hostile audit VALID and blind reconstruction VALID (level 1, other example), both for the statement; the proof printed here is a shorter version of the audited one and has one reader |
| Theorem 1.2(a), (c) with the exponent 1/6 in place of 1/4 | both checks |
| Theorem 1.2(a), (c) with every exponent less than 1/4 | blind reconstruction (Theorem B there) |
| Theorem 1.2(a), (b), (c) as stated | the writer only |
| Theorem 1.2(b) with the exponent 1/6 | hostile audit, remark R3 |
| Theorem 1.3 | hostile audit, remark R2 (same argument) |
| Section 3.5 (sketch) | blind reconstruction, complete proof there |
| Section 4 | hostile audit, Section 4 and remark R3 (own comparison of all theorems with the example) |
| Remark after Question 5.1 (every exponent less than 1/3) | the writer only; no proof given, not used |

### Deviations from the audited text

Shorter proof (decomposition h = u + v in place of the splitting of the interval at δ); centred interval, so real coefficients from the start; exponent 1/4; the parameter a is called b. Details in `targets/mps-critical-length-2/AUDIT.md`.

### Points that a paper auditor should attack

1. Lemma 2.2(b): the factor |D_n(y)| is estimated after the truncation of E at π/2. Is |E″| ≤ (|sin πy| + πb/2)/(2τ) right on all of [1/(2P), ½], and do U_1, …, U_{L/2} cover this interval?
2. Lemma 2.2(b), first part: 0 ≤ τ ≤ 1/(2P). Everything depends on b/2 ≤ y ≤ 1 − b/2, that is, on the peak y = 0 lying outside.
3. (2.2): the sign (−1)^{i+l} needs L even and P + b = L + 1.
4. Lemma 3.1(b): every frequency of the k-th block has rank at most 8n_kL_k, and the first k blocks have at most Σ4n_iL_i elements.
5. Lemma 3.1(c): the mean over the signs is applied to the functions u_k, which are not trigonometric polynomials.
6. Theorem 1.2: the passage from K to N, to m and to Δ; the ranges N ≥ 3, m ≥ 2, Δ ≤ 21/20; monotonicity of κ_N (zero coefficients).
7. Theorem 1.3: the change of the ranks by the factor N_{ν−1} + 1.
8. Section 3.5: is every sentence of the sketch supported by the blind reconstruction?
9. Section 4: are the theorems of [Iv] and [Iv2] quoted correctly? Items (6) and (7): the constants c(q, 0, ½) and c(2, γ) tend to 0.
10. Section 5: are the listed cases really open after the two companion papers? (A work log announces a positive result for two cosets; not audited, not used.)

Numerical tests of the writer (evidence only): `targets/mps-critical-length-2/code_integrator/`.
