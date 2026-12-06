# Status — paper/nonsmooth-decay

- Target: targets/nonsmooth-decay (P134-Q1, problem N180). Problem quoted verbatim from Nazarov–Zumbrun, Kinet. Relat. Models 15 (2022)
  729–752, arXiv:2203.14862v1, §5, second paragraph, p. 18 (source lines 1782–1784). The core results were verified (hostile audit and
  two blind reconstructions; targets/nonsmooth-decay/AUDIT.md, verdict 2026-12-06 10:50 PT, update 11:25 PT).
- Scope: the quoted problem (L^∞ decaying solutions that are not small in H^1, for smooth G such as the bilinear model) is **not** solved,
  and the paper says so (§1.1, §12). What is answered is the Lipschitz version stated as the Question in §1.1: for 0 < γ < 1, bounded
  decaying solutions that are not Lipschitz near some time exist if and only if Ran A is not closed and σ(A) ∩ (0, ∞) ≠ ∅. The solutions
  constructed are of order ε in H^1 (Theorem A(ii)); the paper notes that in the Lipschitz class smallness has no intrinsic meaning,
  because x ↦ λx, G ↦ λG(·/λ) preserves the hypothesis.
- Paper: "Failure of instantaneous smoothing for a degenerate evolution equation with Lipschitz nonlinearity", author line
  "Curated by Paata Ivanisvili", **18 pages**. The companion papers are cited as companion preprints: [Iv1] "Backward uniqueness and
  non-uniqueness for a degenerate evolution equation" (paper/backward-uniqueness), [Iv2] "Analyticity in time and backward uniqueness
  for a degenerate evolution equation" (paper/smooth-backward-uniqueness).
- Contents of this directory:
  - main.tex (md5 f673d70db8bb572087c9f64c5a1c0e25, 824 lines), main.pdf (md5 05e9dc7b2eeea56da4534ea014f1f77d, 18 pages);
    pdflatex, three runs; no warnings, overfull or underfull boxes, or undefined references; auxiliary files removed;
  - code/bump.py: shared module (the profile ψ, the constants M_0, m_1, J, and the responses Z_ρ tabulated by the trapezoidal rule);
  - code/constants.py (mpmath) and code/constants_output.txt: every numerical constant and elementary numerical inequality used in the
    proofs (Section 2.4, Sections 3–5, Lemma 8.1, Section 9, Proposition 11.1); the output ends with "All checks passed.";
  - code/check_thmA.py, code/check_thmA_output.txt: Theorem A and Lemma 10.1 on 40 modes, γ_0 ∈ {1/4, 1};
  - code/check_thmB.py, code/check_thmB_output.txt: Theorem B in a diagonal model (18 windows, 3 eigenvalues each), cases (P) and (N);
  - code/check_thmC.py, code/check_thmC_output.txt: Theorem C on 48 modes attached to six points of (1, 2);
  - code/check_power.py, code/check_power_output.txt: the mechanism of Theorem 9.1 for κ ∈ [1.01, √2].
  All files are below 1 MB (largest: main.pdf, 492 KB). The numerics are presented in the paper as evidence only (Section 7).
- Results (core, verified; main body, Sections 2–7):
  - Theorem A (A = diag(2^{−n}), every γ > 0 and ε > 0): G with G(0) = 0, Lip(G) ≤ γ, and x ∈ C([0, ∞); H) with Ax ∈ C^1 and
    (Ax)' = −x + G(x) at every t; ‖x(t)‖ ≤ ε e^{−t}, ‖x‖_{H^1} ≤ ε; x is C^∞ off t = 1; ‖x(1 ± h) − x(1)‖ ≥ c h ⌊log_2(1/h)⌋^{1/2};
    c_1 (log_2(1/|t−1|))^{1/2} ≤ ‖x'(t)‖ ≤ c_2 (log_2(1/|t−1|))^{1/2}. Remark 3.4: any singular time t_0 > 0, bounded G.
  - Theorem B (every bounded self-adjoint A with non-closed range and some positive spectrum, every γ > 0): ‖x(t)‖ ≤ ε e^{−3t/(4λ_0)},
    C^∞ off t_0, increments at t_0 at least c h K(h)^{1/2} with K(h) → ∞; spectrum accumulating at 0 only from the left is handled by
    anti-causal responses.
  - Theorem C (A = diag(2^{−n})): unbounded difference quotients at every point of a prescribed sequence in (1, 2); for a dense sequence
    the set L_∞ is a dense G_δ, uncountable and Lebesgue-null; x ∈ H^1; Lip(G) ≤ γ_0/√3.
  - Proposition D (known in substance): γ < 1 and closed range ⇒ bounded solutions are a.e. equal to Lipschitz functions (C^1 with
    Lipschitz derivative if A is boundedly invertible); A ≤ 0 ⇒ x = 0 a.e. Corollary E: the characterization above, and, for injective
    A ≰ 0, bounded invertibility ⇔ all bounded solutions are C^1. Example 6.1: elementary C^{1,1}-not-C^2 and Lipschitz-not-C^1 solutions.
  - Lemma 2.2 (reduction lemma for decaying curves, a variant of [Iv1, Lemma 2.2]); Lemma 2.9 (NZ steps 1–2 use only (H_{1/4})).
- Pending confirmation (each in its own section, cleanly removable; numbering in the audited notes in brackets):
  - Section 8: Lemma 8.1 (uniform L^p bound for the multiplier (iωA + I)^{−1}; known: [PZ1, §4 and Example 4.7], [PZ2, §1],
    [Z1, Lemma 1.3]; a proof via Benedek–Calderón–Panzone with Hörmander constant 16e^{−2} is included) [Lemma 6.1, KNOWN] and
    Theorem 8.2 (x' ∈ L^p((δ, ∞)) for γ ≤ γ_p = min{1/4, 1/(2C_p)}) [Theorem 7].
  - Section 9: Theorem 9.1 (‖x'(t)‖ ≥ c|t − 1|^{−β}, β ≥ c_* γ^2) [Theorem 9] and Corollary 9.2
    (c_0/p ≤ γ_p^opt ≤ min{1, (c_* p)^{−1/2}} ≤ 230.71 p^{−1/2}) [Corollary 10]. The constants were re-derived:
    C_* = 4e^2 m_1/J = 195.95…, c_* = ln(1 + C_*^{−2})/(2 ln 2) = 1.8786…·10^{−5}, whereas the audited notes have c_* ≈ 6.6·10^{−6}
    (C ≈ 388). Both are admissible; the proof of the constants used here is complete in the paper and its arithmetic is checked by
    constants.py, but the paper auditors should check this proof.
  - Section 10: Lemmas 10.1–10.2 and Corollary 10.3 (Theorem A with G ∈ C^1, G(0) = 0, DG(0) = 0, sup‖DG‖ ≤ γ, via
    Johanis–Zajíček, Theorem 34 in the numbering of arXiv:2403.14317v2) [the C^1 corollary of Theorem 1].
  - Section 11: Proposition 11.1 (the spirals of [Iv1, Theorem 1.1] are C^{1,1} but not C^2; explicit jump of x'' at each node)
    [Remark 8].
  - AUDIT.md verdict update (2026-12-06 11:25 PT): all of these are VERIFIED with the fixes listed there (Remark 8 by the hostile audit
    only); "Nothing pending except the unverified C_p ≍ √p remark", which the paper does not claim. As instructed, they are kept in
    separate sections and listed here as pending confirmation.
  - To remove any of them: Sections 8–11 depend only on Sections 2–3, except that the lower bound of Corollary 9.2 uses Theorem 8.2;
    the cross-references among them are Remark 9.3(a) (to Lemma 8.1), the last paragraph of Section 8 (to Corollary 10.3) and
    Remark 10.4(c) (to Theorem 9.1). The core refers to them only in the abstract (the sentence beginning "We also show that"),
    §1.3 (Further results), §1.5 (the sentence on Proposition 11.1 in the first paragraph and the novelty list in the second), §1.6
    (Organization), and the parenthesis "(For G ∈ C^1 see Section 10.)" in Section 12. check_power.py belongs to Section 9, and the
    Lemma 10.1 block of check_thmA.py to Section 10.
- Not claimed: the problem of NZ (smooth G, the bilinear model, solutions large in H^1) is stated to be open. C_p ≍ √p is not claimed;
  Remark 9.3(a) says that the growth of C_p has not been determined and that the order of γ_p^opt as p → ∞ is unknown. C^{1,α}
  nonlinearities are an open problem (Section 12; the construction gives only a logarithmic modulus for DG, Remark 10.4(b)). The (LA 1)
  constant in JZ is not explicit, so neither is the relation between γ_0 and γ in Corollary 10.3. Analogues of Lemma 10.1 for
  Theorems B and C, and the second derivatives of the solutions of [Iv1, Theorem 1.2], are stated to be unexamined.
- Novelty: Theorems A, B, C, Theorem 9.1 and Corollary 9.2 "as far as we can tell"; the novelty of the paper rests on these. Stated
  as known or as consequences of known results: Lemma 2.2, Proposition D ([Iv1, Propositions 6.1, 6.2], [NZ, Lemma 2.3]),
  Corollary E, Example 6.1, Proposition 11.1, Lemma 8.1 ([PZ1, PZ2, Z1]), Theorem 8.2 (standard perturbation argument), Corollary 10.3
  (Theorem A and [JZ, Theorem 34]). [PZ1, Example 4.7] (arXiv:1607.03028v2 numbering) is cited as the discontinuous linear prototype.
- Locators checked against the sources: NZ (data/src/P134: quotation, Theorem 1.3 steps 1–2 and their constants, Lemma 2.3,
  Remarks 1.1/1.4, Appendix A); PZ1 §4 and Example 4.7; PZ2 §1; Z1 Lemma 1.3 (arXiv:1612.06489); JZ Definitions 22, 24, Example 20(b),
  Theorem 34; companion numbering ([Iv1] Theorems 1.1–1.2, Lemma 2.2, Section 3, Lemma 4.1(b), Propositions 6.1–6.2).
- Names: the mandated acknowledgment is the last line before the bibliography; no other names of companies, labs or software agents
  appear in the paper, the PDF metadata (Author "Curated by Paata Ivanisvili", empty Creator and Producer), or the code.
- Status: **awaiting two independent paper audits**.
