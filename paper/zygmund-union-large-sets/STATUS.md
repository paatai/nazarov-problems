Curated by Paata Ivanisvili

# STATUS: `paper/zygmund-union-large-sets`

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**31 December 2026, 08:25 PT: note on later results; the paper stays FINAL.** The last question of Section 1.8 (unions of a lacunary sequence and a Sidon set) has a positive answer (`paper/zygmund-union-three-sums`, Theorem 1.1; sheet N132). Until now only this file said so. No theorem, no proof and no number changed; the version number and the date on the first page stay. **The new text was not read by the paper auditors.** Exact text: below. 18 pages. md5 values: list below. Build: three runs of pdflatex; no errors, no undefined references, no overfull boxes.

1. Section 1.8, at the end, added: "(\emph{Note added on 31 December 2026.} The answer to the last question is yes, with a bound that depends also on the ratio of the lacunary sequence; see the problem sheet N132 of this project.)"

- **Title:** Zygmund's inequality for unions of spectra: large sets, and sums with few digits
- **Pages:** 18 (20 references)
- **Problem:** N132 (Nazarov 1993, Section 3.4). The question stays open for sets of measure at most 1/2; the paper says so in the abstract, in Sections 1.1 and 1.2, and in Section 1.8.
- **Targets:** `targets/zygmund-union-2/` and `targets/union-two-spectra-2/`
- **Merged:** 22 December 2026, 10:50 PT. History: draft 1 at 09:48 PT (18 pages, `main.tex` md5 4f13929eb173be7f6bd3c7a1c800023d).

**md5**
- `main.tex`: c180d9efba2a310196c37ee122d546d7 (before the note of 31 December 2026: a78824a649550e8dedce1c52eb2d3e80)
- `main.pdf`: 4799a0a6a946bcb2866a848df6e7df88 (before the note of 31 December 2026: 45722f4e41d2c032cf6a6ae04a58164b)
- `AUDIT_paper_1.md`: 95d9fbd735169d82582d652669cc7084 (ACCEPT WITH FIXES; FATAL 0, MAJOR 1, a missing credit, MINOR 5); `code_audit1/fixes.diff`: 1543ceb45b1a8fe80b8bfd87a2554cc1
- `AUDIT_paper_2.md`: 0846e990bb8dd82f2c5c02d0734c4625 (ACCEPT WITH FIXES; FATAL 0, MAJOR 0, MINOR 7); `code_audit2/fixes.diff`: 85f55516d99cc7b878d7314a3d13bc43

Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs in a scratch folder; no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.

## State of the results

| Paper | Source | Checks |
|---|---|---|
| Theorem 1, first statement; Corollary 2; Section 2.4 | `zygmund-union-2`, Theorem 1, Corollary 2, Proposition 3 (wording of F1) | hostile audit; blind reconstruction; both paper audits |
| Theorem 1, explicit bound (1.3) | second proof of the constructor | hostile audit for the step with Nazarov's Corollary 3.5′; the dependence on J, R, s: both paper audits |
| Theorem 3 | `union-two-spectra-2`, Theorem 1 | hostile audit; blind reconstruction; both paper audits |
| Theorem 4 (a) | Theorem 3 | hostile audit; blind reconstruction; both paper audits |
| Theorem 4 (b), (c), Remark 5.3, without N_{j+1} ≥ (2D+2)N_j | Theorem 4, Proposition 7; the weaker hypothesis from the blind reconstruction | with the hypothesis: hostile audit and blind reconstruction; without it: blind reconstruction, recorder, both paper audits |
| **Theorem 5 and Section 7** (N_j divides N_{j+1}) | supplement S3 of the hostile audit, new complete proof in the paper | **both paper audits, line by line; no blind reconstruction** |
| Corollary 6 | Corollary 5 | hostile audit; blind reconstruction; both paper audits |
| Theorem 7 | Theorem 2; new form of the proof (Proposition 4.5) | statement: hostile audit and blind reconstruction (other proof); this proof: both paper audits |
| Corollary 8, Section 6 | Corollary 6 (wording of F3); Proposition 4 of `zygmund-union-2` | hostile audits; blind reconstructions; both paper audits |

## Applied fixes
- *Audit 1:* M1 (credit to A. Bonami 1970 for the Λ(p) property and, for each fixed E, for sums of d terms of a lacunary sequence; new reference), m1 (Section 7.3: ‖f_n‖ → 1 is used in Case 2a), m2 (Ullrich: logarithmic form; Favorov: negative moments), m3 (Theorem 5 uses Proposition 4.5, not Theorem 7), m4 (which case of Carbery–Wright is needed), m5 (definition of a Λ(p)-set).
- *Audit 2:* F1 (credit to O. Kovrizhkin 2003 for the logarithm in place of ε in (1.2); new reference), F2 (powers of 10), F3 (f ≠ 0 in (5.1)), F4 (range of u in Proposition 4.5(ii)), F5 (positive frequencies in Saucedo–Tikhonov), F7 ("each N_j divides N_{j+1}").

No theorem and no proof changed, except for the half-sentences m1, F3 and F4.

**Deviations from the audits:** one. F6 of audit 2 (explanation of "Λ(4)-set") was not applied, because m5 of audit 1 concerns the same point; its wording defines Λ(p)-sets for all p > 2, which the new text on Bonami needs.

The merger is the author of audit 2. He opened the files of audit 1 only after his own report was final. He compared M1 with the text of Bonami's paper: Chapter II, Corollary 4 (λ_{n+1} ≥ 2λ_n); Chapter IV, Theorem 5 (λ_{n+1} ≥ 3λ_n, every set of positive measure), Theorem 6, and the remark on Y. Meyer at the beginning of that chapter.

## Literature
See Section 4 of both audits for the texts that were opened. Not opened by any of the two auditors: [CTV], [HJ] (cited through [Aud]), [Mik] (cited through [N93] and [Hare]), [Wei], [Zyg]. Bibliographic data of all references except [HJ], [N93], [Zyg] and the companion papers agree with Crossref.

**Note added on 30 December 2026.** The last question of Section 1.8 has a positive answer: C(E,Λ_1 ∪ Λ_2) is bounded in terms of q, R and μ(E) for every lacunary sequence Λ_1 with ratio at least q > 1 and every Λ_2 with R(Λ_2) ≤ R (Theorem 1.1 of `paper/zygmund-union-three-sums`). The other questions of Section 1.8 are not affected. (`main.tex` is not changed.)
