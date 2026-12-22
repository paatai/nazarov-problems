Curated by Paata Ivanisvili

# STATUS: paper/jlm-constants

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- Title: *The exact constants in the Jancovici–Lebowitz–Manificat law for the zeros of the Gaussian entire function*. Version 2.0, 25 pages, 32 references. Merged 22 December 2026, 04:24 PT.
- Problem N076 (question of Nazarov and Sodin, ICM survey 2010, arXiv:1003.4237, Section 1.4.3, p. 8 of the arXiv PDF; quoted in Section 1.1 of the paper).
- Result: the limit in the question exists for every α ∈ [1/2, 2] and every δ > 0, and it is determined (Theorem 1.1). For α ≠ 1 the value is explicit; at α = 1 it is minus the rate function J of a large deviation principle, given by a limit and by a variational formula. No closed formula for J is known.
- Targets: `targets/jlm-critical-scale` (α = 1), `targets/jlm-constants-2` (1 < α ≤ 2), `targets/jlm-constants` (1/2 < α < 1).
- Paper audits of version 2: `AUDIT_paper_1_v2.md`, `AUDIT_paper_2_v2.md` (code: `code_audit1_v2/`, `code_audit2_v2/`). FATAL 0, MAJOR 0; MINOR 7 and 4, about credits, precision and one harmless slip in a proof. Every finding is answered in `REVISIONS.md`.
- `AUDIT_paper_1.md` and `AUDIT_paper_2.md` belong to version 1 (title: "Gaussian moderate deviations for the number of zeros of the Gaussian entire function"). Other files may still cite the paper under this title.

| File | md5 |
|---|---|
| `main.tex` (1131 lines) | f87f6bcbdc9ac90c2f4c064bbad7a645 |
| `main.pdf` (25 pages) | 3196be85763530e6a80fdfb8b815e740 |
| `AUDIT_paper_1_v2.md` | 96cf7da8ef7cc0e7e2f7442e8110f68d |
| `AUDIT_paper_2_v2.md` | ec4db8b7f408a975cb9ab20758c7b2f0 |
| audited draft of version 2, `main.tex` | b6c28e3c86f8e0e4302d645790259c76 |
| version 1.1 (16 pages), `main.tex` | 7131acadc779e19bd5352fe584b6601a |
| source: `jlm-critical-scale/constructor_A.md` | 69154eefd9b084cd4115d265baf1b801 |
| source: `jlm-critical-scale/constructor_A2.md` | 4f580f1ede1048d58563a31e03018ee4 |
| source: `jlm-critical-scale/blind_reconstruction_A.md` | 13a92e39c91698784adf4cf9b315569b |
| source: `jlm-critical-scale/blind_reconstruction_A2.md` | 645b5c2390b72d9f97ca465b46219970 |
| source: `jlm-critical-scale/audit_hostile_A.md` | 6b5b123e22e8e6a0fa1e86b39700db57 |
| source: `jlm-constants-2/constructor_A.md` | db4557ccbccf2356107d1958192f8baf |
| source: `jlm-constants-2/blind_reconstruction_A.md` | bc088a23eb2a5a212d3548926b8aa29e |
| source: `jlm-constants-2/audit_hostile_A.md` | e32c666ff6c33e7110dbebca1ef0f30f |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Deviations from the audits

- None in the required fixes. Where the two audits propose different words for the same point, one version was taken or the two were joined (see `REVISIONS.md`).
- The optional addition of the second paper audit (`code_audit2_v2/optional_differentiability.diff`) is in the paper as **Theorem 1.8** (p is continuously differentiable, hence J is strictly convex; the error of the approximation on [0,T] is K(Θ)/T for |θ| ≤ Θ) with its proof in Section 7.5. It was found by the second paper auditor and checked completely, line by line, at the merge; the points checked are listed in `REVISIONS.md`. So it has two readers. It is not a part of the recorded solution of N076.
- Added at the merge: the classical references for the principle behind Theorem 1.8 (Ruelle 1968; Bricmont, Lebowitz and Pfister 1979), and one sentence each in Sections 1.3 and 1.4.

## Statements and checks

| Statement in the paper | Source | Complete readings of the proof in the present form (paper audits) and before |
|---|---|---|
| Theorem 1.1 (the answer for α ∈ [1/2, 2]) | the three targets | 2 paper audits; hostile audit and blind reconstruction before |
| Theorem 1.2 (α = 1: limit p, large deviation principle, J at 0 and at ∞) | `jlm-critical-scale`, Theorems 1–3 | the same |
| Theorem 1.3 (moderate deviations, full range √r ≪ t ≪ r) | supplement S1(i) of `audit_hostile_A.md` | 2 paper audits; auditor of the target before |
| Theorem 1.4 (all t with Cr ≤ t ≤ Kr², error Ct log(t/r)) | `jlm-constants-2`; the uniform form is new in the paper | 2 paper audits |
| Corollary 1.5 (all scales √r ≪ t ≪ r²) | supplement S1 | 2 paper audits; auditor of the target before |
| Theorem 1.6 (variational formula, rate T^{−1/8}) | `blind_reconstruction_A2.md`, Theorems 4 and 5 | 2 paper audits; auditor of the target before |
| Theorem 1.7 (J ≤ J_G) | Proposition 11 of `constructor_A2.md`; Section 5 of `blind_reconstruction_A2.md` | 2 paper audits; two readers before |
| **Theorem 1.8 (p is C¹; rate K(Θ)/T)** | second paper audit, Section 8 | found by the second paper auditor; checked line by line at the merge |
| Proposition 5.1 (exact variance, two terms of the expansion) | Proposition 2.4 of version 1 | 2 paper audits; version 1 (other proof) twice |

## Proofs that differ from those in the target files

1. One set of estimates for all Borel sets S (Lemmas 2.2, 2.3, 2.5): F_S is built from the white noise in S. This contains the plane, strips and sectors.
2. Decomposition (Proposition 3.2): the blocks are the fluxes of F_S for disjoint strips or sectors; binary tree and Hölder's inequality between the levels.
3. Lemma 4.2: J(δ) ≤ ∫(s−1−log s) is proved on the circle, with the coefficients ζ_k of variance s((k−r²)/r).
4. Theorem 1.4, lower bound for the probability: the coefficients on one side of m are conditioned to be small, and n(r) is compared with m by Jensen's formula for two circles (Lemmas 6.2–6.4).
5. Proposition 5.1: direct proof by the covariance of the circular means of log|F|.
6. The proof of version 1 for 1/2 < α < 1 is replaced by the decomposition of Section 3.

## Not known

- A closed formula for p or J, and whether p is real-analytic.
- The best dependence on θ in Theorem 1.6(c).
