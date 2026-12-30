Curated by Paata Ivanisvili

# STATUS: `paper/constant-maximal-sections-rotations`

Status: DRAFT, paper audit pending

- **Title:** Constant maximal sections and constant projections: rotations of high order and almost counterexamples. **Version:** draft 1, 30 December 2026, 01:26 PT. **Pages:** 10, 14 references, `amsart`.
- **Problem:** N110 (Bonnesen's question). **The question stays open**, also near the ball; the abstract, Sections 1.1 and 6 say so.
- **Target:** `targets/constant-maximal-sections-2/` (texts A3, A4, A6).
- **md5 of `main.tex`:** 6f03127b0ea6cb97023c8c329fa44a47
- **Depends on** the companion paper `paper/constant-maximal-sections-analytic` (final): Lemmas 2.3, 2.5, 2.7, 2.12, 3.5, 5.1, 5.3, 6.7, Propositions 4.1, 6.15, 8.1 and Sections 7.1 to 7.3 are quoted.

## Sources (md5)

`constructor_A3.md` a09c1a7cd0bf846654cacefb6615484b, `constructor_A4.md` 83907b55e319df23c18fc583b6ba56be, `constructor_A6.md` 38f46b38718af48e11700efa056fdfc8; hostile audit `audit_hostile_A346.md`; blind reconstruction `blind_reconstruction_A346.md`.

## Statements and checks

| Statement | Source of the proof in the paper | Checks before the paper audits |
|---|---|---|
| Theorem 1.1 (rotation of order N) | blind reconstruction, Theorem 15 | A4, Theorem 15 with the constant of audit issue 1 (integrated form): hostile audit; the pointwise form: blind reconstruction, read by the integrator |
| Remark 2.2 (best factor for the central section) | new, by the integrator | one author; numerical test `code/check_axis.py` |
| Theorems 1.3, 1.4, Corollary 1.5 | compactness argument of the blind reconstruction (Theorems 9, 10, Corollary 11), with Proposition 8.1 and Section 7 of the companion paper in place of its own estimates | statements: hostile audit (A3, other proof of Theorem 1.3) and blind reconstruction |
| Theorem 1.6 | A4, Theorem 16; blind reconstruction | hostile audit and blind reconstruction |
| Theorem 1.7 | Proposition 4.1: A4, Lemma 17; Section 4.2 and Lemma 4.4: blind reconstruction, Theorem 14 (it replaces Lemma 18 of A4) | hostile audit and blind reconstruction |
| Theorem 1.8 | A6, Theorems 29 and 30 | hostile audit and blind reconstruction (other proof of (a)) |
| Corollary 1.9 | A6, example | hostile audit |
| Theorem 1.10 | A6, Theorem 31, **with the norm of C^2 in place of C^12** | with C^12: hostile audit and blind reconstruction. The step from C^12 to C^2 uses only Proposition 6.15 of the companion paper; it is new, by the integrator |

## Points that a paper auditor should attack

1. Proposition 3.2: that Sections 7.1 to 7.3 of the companion paper prove it without the hypothesis of its Theorem 1.5.
2. Theorem 1.6: the translation by b, and that b is in the orthogonal complement of E.
3. Proposition 4.1: (4.2) for all d, the exponent of s_l, the union bound, the degree of V_phi.
4. Lemma 4.4: the count of derivatives; that the coefficients in Taylor's formula can be found pointwise from (1.11).
5. Section 5.1: that the quoted statements do not use that V_p is constant; the bound of the extension of V_p in complex directions.
6. Theorem 1.10 with the C^2 norm: (F3), (F4) and part (i).
7. Section 1.3 and the comments after Theorem 1.7: what is claimed about proofs of uniqueness.

**Programs** (`code/`, evidence only): `check_axis.py` (Theorem 1.1, Remark 2.2). Tests of the hostile audit: `targets/constant-maximal-sections-2/code_audit_A346/`.
**Build:** three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull or underfull boxes.
**References not opened:** [Sze75] (Theorem 7.32.2 quoted from memory and from the blind reconstruction), [Gro96], [Gar06]; the other data as in the companion papers.
