Curated by Paata Ivanisvili

# STATUS: "Finite subsystems and large Banach spaces in the coefficient problem", draft 1

**Status: DRAFT, paper audit pending**

Draft 1, 30 December 2026, 05:31 PT. Problem N142 (and N141 where it is touched); both stay open, and the paper says so.

| | |
|---|---|
| Pages | 14, `amsart`, 11 references |
| `main.tex` | md5 `6cb9cadeb665feb75040de9daa7dd47f` |
| Build | `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no undefined references, no overfull boxes |
| Target | `targets/finite-subsystems-3/` |
| Sources | `constructor_A.md` (audited md5 600cd032aa337d3568764558fb3b3848), `audit_hostile.md` (fb44dd05f22c44384dd8a7d2e5ffa36f), `blind_reconstruction.md` (d365777c682830b2ec7212989a7f456b) |

**Why a new paper.** The four earlier papers on the coefficient problem are final, and their subject is mainly N141. The results here are about N142 only, use a common method (gluing of finite sets of solutions, averages with slowly decreasing weights), and need from the earlier papers only definitions.

## Statements, sources of the proofs, checks before the paper audits

| Paper | Text F3 | Proof printed in the paper | Read line by line by |
|---|---|---|---|
| Theorem 1 | A, A′ | blind reconstruction, Sections 1, 2, 8 | integrator |
| Theorem 2 | B | blind reconstruction, Section 5; constant 12C² in place of 128C² | integrator |
| Theorem 3, Lemma 6.1, Remark 6.2 | F, Corollary 4 | blind reconstruction, Section 6 | integrator |
| Theorem 4, Corollary 5 | C, Corollaries 1, 2 | blind reconstruction, Section 3 | integrator |
| Theorem 6 | G, Corollary 5 (without the hypothesis d^i_j = 0 for large j) | blind reconstruction, Section 7 | integrator |
| Theorem 7 | D, sharper: every non-summable a, norms 1 | blind reconstruction, Section 4 (there a_j = 1/(2j)); the general case by the integrator | integrator |
| Theorem 8, Corollary 9 | E, Corollary 3 | text F3, Section 7 | hostile auditor, integrator |

The statements have two independent proofs each (text F3, hostile audit VALID; blind reconstruction, level 1). The proofs of the blind reader are shorter, but they were not the object of the hostile audit.

New by the integrator, seen by nobody else: Theorem 7 for all non-summable a (the proof is the same); Remark 8.1 (the space is not finitely large); Remark 8.2 (Ball's theorem for summable a); in Section 10 (1) the triviality of (U) for C = 1; the wording of Sections 1 and 10.

## Points that a paper auditor should attack

1. Lemma 2.2: the order of the choice (from the last block to the first one), the passage n → ∞.
2. Section 3.2: that q_k can satisfy all conditions at once (liminf, "large enough" for given earlier q's); the probability bound.
3. Section 4.1: |z(u)| ≤ (κ+2)|u|; the operator L; why only every second block is used; compactness of T on the ball of Z.
4. Section 6.1: the space Z depends on n, the set that contains all g_n does not; y′ − y; the largeness of Z.
5. Section 7: the three terms of θ_j/D_j; in (b) that d^i_j → 1 is used only for finitely many j at a time.
6. Section 9.1: the estimate of r′, and that no positivity of V between A and B is used.
7. Section 9.2: (9.2), (9.3), and the constants for ε ≤ 1/(48C⁶).
8. Section 1: what is claimed to be new; the statements on Ball's theorem and on twisted sums.

## Programs

`code/check_constants.py` with output: explicit constants of Sections 2, 3, 4, 6, 8 and 9 (not used in the proofs). Programs of the hostile audit: `targets/finite-subsystems-3/code_audit/`.

**References.** Compared with Crossref by the integrator: [Bang], [Ball], [KP] (all data), [ELP] (volume, year and first page; the last page is not given there). For [Ball] Crossref gives issue 1, two earlier papers of the repository give no. 3; the paper prints no issue number. Not opened by the integrator: [dLKK] and [Na]; their data, the page numbers of [Na] and the quotation from it are those of the earlier papers and of the sheet N142. An auditor with access should check them.
