# Status — paper/nonsmooth-decay

- Target: targets/nonsmooth-decay (P134-Q1, problem N180). Problem quoted verbatim from Nazarov–Zumbrun, Kinet. Relat. Models 15 (2022)
  729–752, arXiv:2203.14862v1, §5, second paragraph, p. 18 (source lines 1782–1784).
- Verification: **all statements of the paper are verified** (targets/nonsmooth-decay/AUDIT.md: hostile audit, first blind reconstruction,
  verdict 2026-12-06 10:50 PT; second blind reconstruction and verdict update 11:25 PT). The verdict update verifies, in addition to the core,
  Theorem 7, Remark 8 (hostile audit), Theorem 9, Corollary 10 and the C^1 corollary of Theorem 1, with the fixes listed there; these are
  incorporated (see "Revision" below). The only unverified item in AUDIT.md, the reconstructor's C_p ≍ √p, is not claimed.
- Scope: the quoted problem (L^∞ decaying solutions that are not small in H^1, i.e. backward extensions of the [PZ1] manifold, for the
  bilinear model G(x) = B(x, x) with B fixed) is **not** solved, and the paper says so (abstract, §1.1, §12). §1.1 states that
  NZ Theorem 1.3 assumes (1.2) on all of H, which the bilinear model satisfies only near 0, so that the theorem covers its solutions of
  small supremum norm [NZ, Remark 1.1]. What is answered is the Lipschitz version stated as the Question in §1.1: for 0 < γ < 1, bounded
  decaying solutions that are not Lipschitz near some time exist if and only if Ran A is not closed and σ(A) ∩ (0, ∞) ≠ ∅. The solutions
  constructed are of order ε in H^1 (Theorem A(ii)); the paper notes that in the Lipschitz class smallness has no intrinsic meaning,
  because x ↦ λx, G ↦ λG(·/λ) preserves the hypothesis, and that the same scaling preserves (1.2).
- Paper: "Failure of instantaneous smoothing for a degenerate evolution equation with Lipschitz nonlinearity", author line
  "Curated by Paata Ivanisvili", **19 pages**. The companion papers are cited as companion preprints: [Iv1] "Backward uniqueness and
  non-uniqueness for a degenerate evolution equation" (paper/backward-uniqueness), [Iv2] "Analyticity in time and backward uniqueness
  for a degenerate evolution equation" (paper/smooth-backward-uniqueness).
- Contents of this directory:
  - main.tex (md5 68ca4122fd25ad3848c0b86faa0cfdbf, 832 lines), main.pdf (md5 1e74e85c9ec6d5caf5ae2647f231c9cd, 19 pages);
    pdflatex, three runs; no warnings, overfull or underfull boxes, or undefined references; auxiliary files removed;
  - AUDIT_paper_1.md, AUDIT_paper_2.md: the two paper audits (both PASS WITH MINOR REVISIONS); REVISIONS.md: what each auditor asked
    and what was done;
  - code/bump.py: shared module (the profile ψ, the constants M_0, m_1, J, and the responses Z_ρ tabulated by the trapezoidal rule);
  - code/constants.py (mpmath) and code/constants_output.txt: every numerical constant and elementary numerical inequality used in the
    proofs (Section 2.4, Sections 3–5, Lemma 8.2, Section 9, Remark 11.1); the output ends with "All checks passed.";
  - code/check_thmA.py, code/check_thmA_output.txt: Theorem A and Lemma 10.1 on 40 modes, γ_0 ∈ {1/4, 1};
  - code/check_thmB.py, code/check_thmB_output.txt: Theorem B in a diagonal model (18 windows, 3 eigenvalues each), cases (P) and (N);
    the size check is labelled with the bound (8/7)a = 0.5714 of Lemma 4.2, as in §7 (re-run after the audits; numbers unchanged);
  - code/check_thmC.py, code/check_thmC_output.txt: Theorem C on 48 modes attached to six points of (1, 2);
  - code/check_power.py, code/check_power_output.txt: the mechanism of Theorem 9.1 (normalisation of the paper) for κ ∈ [1.01, 2^{1/4}].
  All files are below 1 MB (largest: main.pdf, 490 KB). The numerics are presented in the paper as evidence only (Section 7, Remark 9.3(b)).
- Results, Sections 2–7 (numbering of the audited notes in brackets):
  - Theorem A [Thm 1] (A = diag(2^{−n}), every γ > 0 and ε > 0): G with G(0) = 0, Lip(G) ≤ γ, and x ∈ C([0, ∞); H) with Ax ∈ C^1 and
    (Ax)' = −x + G(x) at every t; ‖x(t)‖ ≤ ε e^{−t}, ‖x‖_{H^1} ≤ ε; x is C^∞ off t = 1; ‖x(1 ± h) − x(1)‖ ≥ c h ⌊log_2(1/h)⌋^{1/2};
    c_1 (log_2(1/|t−1|))^{1/2} ≤ ‖x'(t)‖ ≤ c_2 (log_2(1/|t−1|))^{1/2}. Remark 3.4: any singular time t_0 > 0, bounded G.
  - Theorem B [Thm 2] (every bounded self-adjoint A with non-closed range and some positive spectrum, every γ > 0):
    ‖x(t)‖ ≤ ε e^{−3t/(4λ_0)}, C^∞ off t_0, increments at t_0 at least c h K(h)^{1/2} with K(h) → ∞; spectrum accumulating at 0 only
    from the left is handled by anti-causal responses.
  - Theorem C [Thm 3] (A = diag(2^{−n})): unbounded difference quotients at every point of a prescribed sequence in (1, 2); for a dense
    sequence the set L_∞ is a dense G_δ, uncountable and Lebesgue-null; x ∈ H^1; Lip(G) ≤ γ_0/√3.
  - Proposition D [Prop 5, Lemma 5.2] (follows from the arguments of [Iv1]) and Corollary E [Cor 6]: the characterization above; for injective A ≰ 0,
    bounded invertibility ⇔ all bounded solutions are C^1. Example 6.1 [Examples 5.1]: elementary C^{1,1}-not-C^2 and Lipschitz-not-C^1.
  - Lemma 2.2 [Lemma R′]: reduction lemma for decaying curves on [0, ∞), with x(∞) := 0, g(∞) := 0 and S = x([0, ∞]) ∪ {0};
    the hypothesis g(t) → 0 is shown to be automatic. Lemma 2.9 (NZ steps 1–2 use only (H_{1/4})), followed by a mention of
    [NZ, Remark 1.2] (γ < 1, sketch only); the paper uses Lemma 2.9 only for γ ≤ 1/4.
- Results, Sections 8–11:
  - Theorem 8.1: the Benedek–Calderón–Panzone theorem, stated with its hypotheses (L^2 bound N_0, kernel representation off the
    support, Hörmander condition), cited [BCP], [RRT], [Gr, §§5.3, 5.6].
  - Lemma 8.2 [Lemma 6.1, KNOWN]: uniform L^p bound C_p ≤ C_0 max{p, (p−1)^{−1}} for (iωA + I)^{−1}; known in substance (for each fixed
    A: [PZ1, §4]; failure for p = ∞: [PZ1, Example 4.7], hence for p = 1 by duality; see also [PZ2, §1], [Z1, Lemma 1.3], [NZ, §5]);
    the paper says that uniformity in A and the dependence on p are not stated there and follow from its proof, which goes through
    Theorem 8.1 by verifying the kernel conditions: ‖K(t)‖ ≤ (e|t|)^{−1}, operator-norm
    continuity, and ∫_{|t|>2|s|} ‖K(t−s) − K(t)‖ dt ≤ 16e^{−2}, uniformly in A; the paper notes that the Mikhlin bounds are not the
    hypotheses of Theorem 8.1.
  - Theorem 8.3 [Thm 7]: x' ∈ L^p((δ, ∞)) for γ ≤ γ_p = min{1/4, 1/(2C_p)}; cutoff χ, rank-one B(t), Neumann series in L^2 ∩ L^p,
    uniqueness in L^2 (no a priori L^p bound).
  - Theorem 9.1 [Thm 9]: ‖x'(t)‖ ≥ c|t − 1|^{−β}, ‖x(1 ± h) − x(1)‖ ≥ c h^{1−β}, β = log_2 κ ≥ c_* γ^2, with the audited constants
    C_* = 2^{11/4} e^2 m_1/J ≈ 329.55, κ = (1 − γ^2/C_*^2)^{−1/2}, c_* = (2C_*^2 ln 2)^{−1} ≈ 6.64·10^{−6}; the proof follows
    constructor_A.md §8 (free modes n ≤ N(s) − 2, the bound 2m_1Λκ^{ν+2}(t̃ − s) for g, the two cases κ^{2M} ≥ 2 and κ^{2M} < 2).
    Remark 9.3(b) states that the constants are not optimised.
  - Corollary 9.2 [Cor 10]: c_0/p ≤ γ_p^opt ≤ min{1, (c_* p)^{−1/2}} ≤ c_*^{−1/2} p^{−1/2}, c_*^{−1/2} = (2 ln 2)^{1/2} C_* ≈ 388.0, for
    all p > 2 (the upper bound 1 from A = 0, G = Id).
  - Lemmas 10.1–10.2, Corollary 10.3 [C^1 corollary of Thm 1]: Theorem A with G ∈ C^1, G(0) = 0, DG(0) = 0, sup‖DG‖ ≤ γ, via
    Johanis–Zajíček, J. Funct. Anal. 289 (2025), no. 9, 111061, arXiv:2403.14317, Theorem 34 (numbering of arXiv v2).
  - Remark 11.1 [Remark 8, hostile-verified]: the spirals of [Iv1, Theorem 1.1] are C^{1,1} but not C^2 (one-sided x'' jump at each node);
    presented as a remark, with the bound ‖x''‖ ≤ Cεe^{−nL}q^{−2n} on the n-th piece and an absolute constant C.
- Revision (requested before the paper audits):
  1. The labels that marked Sections 8–11 as unconfirmed were removed (they were in STATUS.md and in section headers of constants.py;
     main.tex had none).
     Proposition 11.1 is now Remark 11.1, restricted to the verified content (the explicit Lipschitz constant 3ε was dropped).
  2. Section 8: Theorem 8.1 (BCP) stated with the Hörmander kernel condition; the condition and the operator-norm continuity of K verified
     in the proof of Lemma 8.2; the alternative route through the operator-valued Mikhlin theorem and its reference removed; Step 3 of
     Theorem 8.3 written as a Neumann series.
  3. Corollary 10.3: citation "Theorem 34 (numbering of arXiv v2)" with the full journal reference; the proof says that C = max{1, C_A}
     is absolute but not explicit, since the (LA 1) constant is not explicit in [JZ], so sup‖DG‖ ≤ 16C^3γ_0 is γ_0 times an absolute but
     unspecified constant, absorbed by the choice γ_0 = min{1, γ/(16C^3)}.
  4. Lemma 2.2 stated and proved for curves on [0, ∞) that tend to 0 (not assumed to vanish), including the point t = ∞, x(∞) = 0.
  5. Theorem 9.1 and Corollary 9.2: the audited constants above replace the earlier C_* = 4e^2m_1/J, c_* ≈ 1.88·10^{−5}; no other constant
     was changed. check_power.py and constants.py were updated and re-run.
  Also: §1.3 now says that Sections 8–11 depend only on Sections 2–3, except that Corollary 9.2 uses Theorem 8.3.
- Not claimed: the problem of NZ (the bilinear model with B fixed, solutions not small in H^1) is stated to be open; §12 notes that
  for the class (1.2) as a whole the question is trivial (G ≡ 0, scaling). C_p ≲ √p and γ_p^opt ≍ p^{−1/2} are not claimed;
  Remark 9.3(a) says that the growth of C_p has not been determined and that the order of γ_p^opt as p → ∞ is unknown.
  C^{1,α} nonlinearities with G(0) = 0 and sup‖DG‖ ≤ γ ≤ 1/4 are an open problem (Section 12; the construction gives only a logarithmic
  modulus for DG, Remark 10.4(b)); for C^2 with G(0) = 0, sup‖DG‖ ≤ 1/4 and sup‖D^2G‖ < ∞ the paper relies on [NZ, Remark 1.4],
  noting that it is stated there without a separate proof. Analogues of Lemma 10.1 for Theorems B and C, and the second derivatives of the solutions of [Iv1, Theorem 1.2], are
  stated to be unexamined.
- Novelty: Theorems A, B, C, Theorem 9.1 and Corollary 9.2 "as far as we can tell"; the novelty of the paper rests on these. Stated
  as known or as consequences of known results: Lemma 2.2, Proposition D (the arguments of [Iv1]: part (a) from the proof of
  [Iv1, Proposition 6.1], part (b) from that of [Iv1, Proposition 6.2], which is based on [NZ, Lemma 2.3]),
  Corollary E, Example 6.1, Remark 11.1, Theorem 8.1 ([BCP]), Lemma 8.2 (known in substance, [PZ1, PZ2, Z1]), Theorem 8.3 (standard perturbation argument),
  Corollary 10.3 (Theorem A and [JZ, Theorem 34]). [PZ1, Example 4.7] (arXiv:1607.03028v2 numbering) is cited as the discontinuous
  linear prototype.
- Locators checked against the sources: NZ (data/src/P134: quotation, condition (1.2), Theorem 1.3 steps 1–2 and their constants,
  Lemma 2.3, Remarks 1.1/1.2/1.4, the §5 multiplier paragraph, Appendix A); PZ1 §4 and Example 4.7; PZ2 §1 (published version:
  J. Math. Anal. Appl. 475 (2019), no. 1, 190–202); Z1 Lemma 1.3 (arXiv:1612.06489); JZ Definitions 22, 24, Example 20(b), Theorem 34;
  companion numbering ([Iv1] Theorems 1.1–1.2, Lemma 2.2, Section 3, Lemma 4.1(b), Propositions 6.1–6.2 and their proofs;
  [Iv2] Theorem A, whose hypotheses are stated exactly in §1.5).
- Names: the mandated acknowledgment is the last line before the bibliography; no other names of companies, labs or software agents
  appear in the paper, the PDF metadata (Author "Curated by Paata Ivanisvili", empty Creator and Producer), or the code.
- Revision (after the paper audits; details in REVISIONS.md): all required changes of both audits and all optional suggestions
  except audit 2 O6 (reasons in REVISIONS.md).
  1. §1.1: NZ Theorem 1.3 assumes (1.2) on all of H; the bilinear model satisfies the bound on DG only near 0, so the theorem covers its
     solutions of small supremum norm; the scaling G ↦ λG(·/λ) preserves (1.2) as well as (H_γ).
  2. §12: the open problem is NZ's question for the bilinear model with B fixed (backward extensions of the [PZ1] manifold), with a note
     that the class version is trivial; "Large solutions" merged into it; "Intermediate regularity" made precise (C^{1,α},
     G(0) = 0, sup‖DG‖ ≤ γ ≤ 1/4; the C^2 case via [NZ, Remark 1.4], stated there without a separate proof).
  3. §1.5: the hypotheses of [Iv2, Theorem A] stated exactly; [NZ, Lemma 2.3] attributed to Proposition D(b) only; Proposition D
     "follows from the arguments of [Iv1]"; Lemma 8.2 "known in substance" (also §1.3 and §8, with the uniformity clause); the failure
     on L^1 derived by duality from [PZ1, Example 4.7].
  4. [PZ2] cited as published (J. Math. Anal. Appl. 475 (2019), no. 1, 190–202; arXiv:1701.04443).
  5. Smaller changes: abstract attribution; MSC 42A45; Remark 3.4(a) ranges of h and t; Lemma 2.2 remark (g → 0 automatic); comment on
     [NZ, Remark 1.2] after Lemma 2.9; constant of Theorem 8.1 renamed N_0; check_thmB.py label (re-run, numbers unchanged).
- Status: **FINAL** (passed two independent paper audits; both confirmed the revised version, see the Audits list).

## Audits
- 2026-12-06 12:36 PT: paper audit 1 (bc-a7a9f7e9…) and paper audit 2 (bc-bf630e22…) launched on the revised version (19 pp.).
- 2026-12-06 13:03 PT: paper audit 1: PASS WITH MINOR REVISIONS (scope: lines 68, 78 overstate NZ Theorem 1.3 for the bilinear model; §12's open
  problem trivial as stated (𝒢 ≡ 0); §1.5 omits a hypothesis of the second companion preprint; only Proposition D(b) uses NZ Lemma 2.3; [PZ2] is
  published, J. Math. Anal. Appl. 475 (2019), 190–202). To be applied with audit 2's list.
- 2026-12-06 13:06 PT: paper audit 2: PASS WITH MINOR REVISIONS (required: [PZ2] publication data; optional: Remark 3.4(a), Lemma 8.2 'known in
  substance', 'small first derivative' in §12, a label in check_thmB.py). Writer resumed with both lists (bc-198bdbb6…).
- 2026-12-06 13:22 PT: revisions applied (REVISIONS.md); main.tex 832 lines, main.pdf 19 pages, clean log. Awaiting confirmation by
  both auditors.
- 2026-12-06 13:23 PT: revisions applied (REVISIONS.md); confirmations requested from audit 1 (bc-a7a9f7e9…) and audit 2 (bc-bf630e22…).
- 2026-12-06 13:28 PT: audit 1 re-review: **PASS** (two optional wording points, l. 570 and l. 78). Awaiting audit 2's confirmation.
- 2026-12-06 13:32 PT: audit 2 re-review: **PASS**. **FINAL**: both paper audits PASS on the current version (19 pp.).
