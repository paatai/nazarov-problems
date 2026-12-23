# Status — paper/nonsmooth-decay

- Target: targets/nonsmooth-decay (P134-Q1, problem N180). Problem quoted verbatim from Nazarov–Zumbrun, Kinet. Relat. Models 15 (2022)
  729–752, arXiv:2203.14862v1, §5, second paragraph, p. 18 (source lines 1782–1784).
- Verification: **all statements of the paper are verified** (targets/nonsmooth-decay/AUDIT.md: hostile audit, first blind reconstruction,
  verdict 2026-12-06 10:50 PT; second blind reconstruction and verdict update 11:25 PT). The verdict update verifies, in addition to the core,
  Theorem 7, Remark 8 (hostile audit), Theorem 9, Corollary 10 and the C^1 corollary of Theorem 1, with the fixes listed there; these are
  incorporated (see "Revision" below). The only unverified item in AUDIT.md, the reconstructor's C_p ≍ √p, is not claimed.
  Section 12 (Revision 2) is constructor B's result (B1, B2, B3, B4′, B5), verified by hostile audit B and blind reconstruction B
  (AUDIT.md, coordinator verdict 2026-12-21 02:13 PT).
- Scope: the quoted problem (L^∞ decaying solutions that are not small in H^1, i.e. backward extensions of the [PZ1] manifold, for the
  bilinear model G(x) = B(x, x) with B fixed) is **not** solved, and the paper says so (abstract, §1.1, §13). §1.1 states that
  NZ Theorem 1.3 assumes (1.2) on all of H, which the bilinear model satisfies only near 0, so that the theorem covers its solutions of
  small supremum norm [NZ, Remark 1.1]. What is answered is the Lipschitz version stated as the Question in §1.1: for 0 < γ < 1, bounded
  decaying solutions that are not Lipschitz near some time exist if and only if Ran A is not closed and σ(A) ∩ (0, ∞) ≠ ∅. The solutions
  constructed are of order ε in H^1 (Theorem A(ii)); the paper notes that in the Lipschitz class smallness has no intrinsic meaning,
  because x ↦ λx, G ↦ λG(·/λ) preserves the hypothesis, and that the same scaling preserves (1.2).
- Paper: "Failure of instantaneous smoothing for a degenerate evolution equation with Lipschitz nonlinearity", author line
  "Curated by Paata Ivanisvili", **25 pages** (Revisions 2 and 2.1; 19 pages in Revision 1). The companion papers are cited as companion preprints: [Iv1] "Backward uniqueness and
  non-uniqueness for a degenerate evolution equation" (paper/backward-uniqueness), [Iv2] "Analyticity in time and backward uniqueness
  for a degenerate evolution equation" (paper/smooth-backward-uniqueness).
- Contents of this directory:
  - main.tex (md5 605a47b34767824cbd6ddf84d7e7a433, 1010 lines), main.pdf (md5 1164abab790d67ff63b9459b9191eeca, 25 pages),
    Revision 2.1;
    `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, overfull or underfull boxes, or
    undefined references; auxiliary files removed;
  - AUDIT_paper_1.md, AUDIT_paper_2.md: the two paper audits of Revision 1 (both PASS WITH MINOR REVISIONS, then PASS);
    AUDIT_paper_3.md, AUDIT_paper_4.md, with the auditors' scripts in code_audit3/ and code_audit4/: the two paper audits of
    Revision 2 (both PASS WITH FIXES, no mathematical error), each with a section "Revision 2.1 confirmation" (both CONFIRMED);
    REVISIONS.md: what each auditor asked and what was done (Revision 1), what changed in Revision 2, why, and from which source,
    and each fix of Revision 2.1 with its old and new text;
  - code/bump.py: shared module (the profile ψ, the constants M_0, m_1, J, and the responses Z_ρ tabulated by the trapezoidal rule);
  - code/constants.py (mpmath) and code/constants_output.txt: every numerical constant and elementary numerical inequality used in the
    proofs (Section 2.4, Sections 3–5, Lemma 8.2, Section 9, Remark 11.1); the output ends with "All checks passed.";
  - code/check_thmA.py, code/check_thmA_output.txt: Theorem A and Lemma 10.1 on 40 modes, γ_0 ∈ {1/4, 1};
  - code/check_thmB.py, code/check_thmB_output.txt: Theorem B in a diagonal model (18 windows, 3 eigenvalues each), cases (P) and (N);
    the size check is labelled with the bound (8/7)a = 0.5714 of Lemma 4.2, as in §7 (re-run after the audits; numbers unchanged);
  - code/check_thmC.py, code/check_thmC_output.txt: Theorem C on 48 modes attached to six points of (1, 2);
  - code/check_power.py, code/check_power_output.txt: the mechanism of Theorem 9.1 (normalisation of the paper) for κ ∈ [1.01, 2^{1/4}].
  All files are below 1 MB (largest: main.pdf, 567036 bytes). The numerics are presented in the paper as evidence only (Section 7,
  Remark 9.3(b)); Section 12 has no numerics, and code/ is unchanged in Revision 2.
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
    the hypothesis g(t) → 0 is shown to be automatic. Lemma 2.9 (Revision 2): for (H_γ) with γ < 1, bounded weak solutions are
    continuous, in H^1((δ, ∞)) for every δ > 0, and decay exponentially. This is NZ steps 1–2, which work for every γ < 1 by
    [NZ, Remark 1.2] and its footnote (hostile audit B, fix H1); the proof lists the changes in the constants. It is followed by a short
    alternative proof of x ∈ H^1_loc, credited as an integrated form of the NZ energy argument (Lemma 2.8 only).
- Results, Sections 8–11:
  - Theorem 8.1: the Benedek–Calderón–Panzone theorem, stated with its hypotheses (L^2 bound N_0, kernel representation off the
    support, Hörmander condition), cited [BCP], [RRT], [Gr, §§5.3, 5.6].
  - Lemma 8.2 [Lemma 6.1, KNOWN]: uniform L^p bound C_p ≤ C_0 max{p, (p−1)^{−1}} for (iωA + I)^{−1}; known in substance (for each fixed
    A: [PZ1, §4]; failure for p = ∞: [PZ1, Example 4.7], hence for p = 1 by duality; see also [PZ2, §1], [Z1, Lemma 1.3], [NZ, §5]);
    the paper says that uniformity in A and the dependence on p are not stated there and follow from its proof, which goes through
    Theorem 8.1 by verifying the kernel conditions: ‖K(t)‖ ≤ (e|t|)^{−1}, operator-norm
    continuity, and ∫_{|t|>2|s|} ‖K(t−s) − K(t)‖ dt ≤ 16e^{−2}, uniformly in A; the paper notes that the Mikhlin bounds are not the
    hypotheses of Theorem 8.1.
  - Theorem 8.3 [Thm 7]: x' ∈ L^p((δ, ∞)) for γ ≤ γ_p = 1/(2C_p) (Revision 2; previously min{1/4, 1/(2C_p)}, relaxed because
    Lemma 2.9 now holds for γ < 1); cutoff χ, rank-one B(t), Neumann series in L^2 ∩ L^p, uniqueness in L^2 (no a priori L^p bound).
    The remark after it (old l. 619) is corrected: for G ∈ C^1, B(t) can be replaced by DG(x(t)), which is norm-continuous in t,
    and freezing gives Proposition 12.5.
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
- Results, Section 12 (Revision 2; constructor B, labels in brackets). Hypothesis (C^1_γ): G ∈ C^1(H; H) (Fréchet, DG continuous in
  the operator norm), G(0) = 0, sup‖DG‖ ≤ γ.
  - Lemma 12.1 [Lemma F]: the frozen symbol (iωA + I − P_0)^{−1}, ‖P_0‖ ≤ γ < 1, A and P_0 not assumed to commute: bounds
    (1−γ)^{−1}, 2(1−γ)^{−2}, 8(1−γ)^{−3} for m, ωm′, ω^2m″.
  - Lemma 12.2 [Lemma M′, KNOWN in substance, [We, Theorem 3.4]]: C_{p,γ} ≤ C_1(1−γ)^{−3} max{p, (p−1)^{−1}}, uniformly in A and P_0,
    proved through Theorem 8.1 (dyadic decomposition, Hörmander condition, duality T*_{A,P_0} = T_{−A,P_0^*}).
  - Lemma 12.3 (frozen identity), Lemma 12.4 [Lemma C] ((Ay)′ = −y + Py with P(t) = DG(x(t)) norm-continuous).
  - Proposition 12.5 [B1]: for every bounded self-adjoint A and γ < 1, bounded weak solutions have x′ ∈ L^p_loc for every p < ∞.
  - Lemma 12.6 [Lemma E]: L^p differences of order β > 1/p give Hölder continuity of order β − 1/p.
  - Theorem 12.7 [B2]: if DG is α-Hölder on bounded sets, bounded solutions are C^1, with x′ locally θ-Hölder for every θ < α.
  - Corollary 12.8 [B3, B4′, B5]: Corollary 10.3 is sharp in the Hölder scale; γ_p^{opt,1} = 1 for every p < ∞ and γ_p^opt = 1 for
    p ≤ 2; γ = 1 fails (A = 0, G = Id).
  - Remark 12.9: locally Hölder DG suffices, in particular G ∈ C^2 (the C^1_loc part of the case r = 2 of NZ Remark 1.4, with γ < 1);
    norm versus strong continuity of DG; p = ∞ cannot be reached; the curve of Theorem 9.1 is not a solution for any G satisfying
    (C^1_γ) with γ < 1. Remark 12.10: an energy-only proof of x ∈ C^1 for α > 1/2.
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
- Not claimed: the problem of NZ (the bilinear model with B fixed, solutions not small in H^1) is stated to be open; §13 notes that
  for the class (1.2) as a whole the question is trivial (G ≡ 0, scaling). C_p ≲ √p and γ_p^opt ≍ p^{−1/2} are not claimed;
  Remark 9.3(a) says that the growth of C_p has not been determined and that the order of γ_p^opt as p → ∞ is unknown.
  The C^{1,α} question of Revision 1 is now answered (Theorem 12.7). Open and stated as a question (§13): the weakest modulus of
  continuity of DG that forces locally Lipschitz solutions (the proof needs a power modulus; along the curve of Corollary 10.3 the
  modulus is logarithmic, Remark 10.4(b); the square-Dini condition is asked about, not claimed). Also not known (Remark 12.9(b)):
  whether Proposition 12.5 holds when DG is only strongly continuous. Analogues of Lemma 10.1 for Theorems B and C, and the second
  derivatives of the solutions of [Iv1, Theorem 1.2], are stated to be unexamined.
- Novelty: Theorems A, B, C, Theorem 9.1 and Corollary 9.2 "as far as we can tell", and (Revision 2) Proposition 12.5 and Theorem 12.7,
  for which the paper says that the methods are standard and that C^1 regularity was announced in the 2023 talk abstract [Zu]; the
  novelty of the paper rests on these. Credited in §1.5 and Section 12: NZ Remark 1.2 (Lemma 2.9 for γ < 1), NZ Remark 1.4,
  the talk abstract [Zu] (as an announcement), Prüss–Schnaubelt [PS] (freezing), Benedek–Calderón–Panzone [BCP], Weis [We].
  Stated as known or as consequences of known results: Lemma 2.9 (NZ steps 1–2 with NZ Remark 1.2), Lemmas 12.1, 12.3, 12.4, 12.6
  (elementary), Lemma 12.2 (known in substance), Corollary 12.8, Lemma 2.2, Proposition D (the arguments of [Iv1]: part (a) from the proof of
  [Iv1, Proposition 6.1], part (b) from that of [Iv1, Proposition 6.2], which is based on [NZ, Lemma 2.3]),
  Corollary E, Example 6.1, Remark 11.1, Theorem 8.1 ([BCP]), Lemma 8.2 (known in substance, [PZ1, PZ2, Z1]), Theorem 8.3 (standard perturbation argument),
  Corollary 10.3 (Theorem A and [JZ, Theorem 34]). [PZ1, Example 4.7] (arXiv:1607.03028v2 numbering) is cited as the discontinuous
  linear prototype.
- Locators checked against the sources: NZ (data/src/P134: quotation, condition (1.2), Theorem 1.3 steps 1–2 and their constants,
  Lemma 2.3, Remarks 1.1/1.2/1.4, the §5 multiplier paragraph, Appendix A); PZ1 §4 and Example 4.7; PZ2 §1 (published version:
  J. Math. Anal. Appl. 475 (2019), no. 1, 190–202); Z1 Lemma 1.3 (arXiv:1612.06489); JZ Definitions 22, 24, Example 20(b), Theorem 34;
  companion numbering ([Iv1] Theorems 1.1–1.2, Lemma 2.2, Section 3, Lemma 4.1(b), Propositions 6.1–6.2 and their proofs;
  [Iv2] Theorem A, whose hypotheses are stated exactly in §1.5). Revision 2: NZ steps 1–2 ((2.3), (2.5), Corollary 2.2) and the
  footnote to NZ Remark 1.2 were re-checked against the arXiv:2203.14862v1 source (data/src/P134 is not in this checkout); the data
  of [PS], [We] and of the talk abstract [Zu] were checked online.
- Names: the Acknowledgments subsection reads exactly "The proofs in this paper were generated using Grok Bot using Grok Build.", the
  last line before the bibliography (targets/ROLES.md lines 7–9, which for new versions supersede the exception at line 67); the
  earlier acknowledgment is deleted. No other names of companies, labs or software agents appear in the paper, the PDF metadata
  (Author "Curated by Paata Ivanisvili", empty Creator and Producer), or the code.
- Revision (after the paper audits; details in REVISIONS.md; section numbers of Revision 1, where §12 was "Open problems"): all
  required changes of both audits and all optional suggestions except audit 2 O6 (reasons in REVISIONS.md).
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
- Revision 2 (2026-12-21; details, reasons and sources in REVISIONS.md, "Revision 2"):
  1. New Section 12 (C^1 and C^{1,α} nonlinearities): Proposition 12.5 (B1), Theorem 12.7 (B2), Corollary 12.8 (B3, B4′, B5),
     Remarks 12.9–12.10; "Open problems" is now Section 13.
  2. H1: Lemma 2.9 for every γ < 1, credited to NZ steps 1–2 and NZ Remark 1.2 (§1.1, Theorem A discussion, the remark after
     Theorem C, §2.6 with a short alternative proof, novelty list); γ_p := 1/(2C_p) in Theorem 8.3, §1.3 and Remark 9.3(a).
  3. The remark after Theorem 8.3 (old l. 619) corrected; Remark 10.4(b),(c) updated.
  4. Open problems: "Intermediate regularity" replaced by its answer and the question of the weakest modulus of continuity of DG;
     "The bilinear model" and "The singular set" unchanged.
  5. Abstract (one sentence on the new result) and introduction (§1.3 "Fourth" paragraph; §1.5 background paragraph with NZ Remark 1.4,
     the 2023 talk abstract [Zu] as an announcement, Prüss–Schnaubelt [PS], Benedek–Calderón–Panzone [BCP]; novelty list;
     organization); bibliography entries [PS], [We], [Zu].
  6. The two optional wording points of the audit 1 re-review (old l. 570 and l. 78).
  7. Acknowledgments: exactly the disclosure sentence (targets/ROLES.md lines 7–9); the earlier acknowledgment line is deleted.
- Revision 2.1 (2026-12-21, after paper audits 3 and 4 of Revision 2; the old and new text of each fix is in REVISIONS.md,
  "Revision 2.1"; line numbers unchanged):
  1. Required:
     - abstract (l. 44): "We show that they need not be locally Lipschitz." (audit 4 R1);
     - §1.5 (l. 174): a C^1 reading of [Zu] contradicts Corollary 10.3 only "with a smallness threshold that depends only on γ and A"
       (audit 4 R2);
     - Remark 12.10 (l. 938): ">" becomes "≥" (audit 3 R1).
  2. Optional, wording and citations only:
     - Section 12 idea paragraph: a dyadic decomposition of the kernel, and 1 < p < ∞ (audit 3 O1);
     - §1.3 dependency sentence: "(apart from remarks)" and the definition of γ_p^opt in Section 9 (audit 3 O2, audit 4 O3);
     - NZ Remark 1.4 for r = 2 under the size conditions of (1.2) (audit 3 O3);
     - Section 13: "(or ‖DG‖ ≥ 1, if [NZ, Remark 1.2] is used)" (audit 3 O4);
     - the event-page URL in [Zu], with hyphen breaks allowed in URLs; the URL was checked on 2026-12-21 (audit 3 O5, audit 4 O5);
     - Corollary 12.8(a): α ∈ (0, 1] (audit 4 O4);
     - Theorem 8.3: "(so γ_p ≤ 1/2, since C_p ≥ 1)" (audit 4 O6).
  3. Not adopted, as the brief excludes them as new mathematical claims; neither is claimed in the paper:
     - audit 4 O1, one C^1 G with arbitrarily small non-Lipschitz solutions;
     - audit 4 O2, W^{2,p}_loc in Remark 12.9(a).
- Status (the current text is Revision 2.4, see the last entry of the log): **FINAL — Revision 2.1 (25 pages)**, confirmed by paper audits 3 and 4 on 2026-12-21
  (Revision 2 passed both paper audits with fixes, all applied in Revision 2.1; Revision 1, 19 pages, was FINAL on 2026-12-06 13:32 PT
  after both paper audits passed; see the Audits list.)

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
- 2026-12-21 02:13 PT: coordinator verdict on constructor B (AUDIT.md): B1, B2, B3, B4′, B5 verified; paper revision requested.
- 2026-12-21 02:51 PT: Revision 2 applied (REVISIONS.md, "Revision 2"); main.tex 1011 lines (md5 a9c280999469834620f61599f850a46b),
  main.pdf 25 pages (md5 79c2572f42cc80d5967c78bae1b45a6c), clean log, auxiliary files removed. **REVISION 2 — pending two
  independent paper audits.**
- 2026-12-21 02:55 PT: Acknowledgments corrected to exactly "The proofs in this paper were generated using Grok Bot using Grok Build."
  (targets/ROLES.md lines 7–9, confirmed by the coordinator); the earlier acknowledgment line deleted. Rebuilt (three runs, clean log,
  auxiliary files removed): main.tex 1010 lines (md5 2b1badbd40c0e76a00f60c94f20c39c0), main.pdf 25 pages
  (md5 69004c048b971ee65e32763f4111f16a). **REVISION 2 — pending two independent paper audits.**
- 2026-12-21 03:20 PT: paper audit 4 (bc-35341f02…) on Revision 2 (main.tex md5 2b1badbd…, main.pdf md5 69004c04…): **PASS WITH FIXES**, no
  mathematical error. AUDIT_paper_4.md (md5 d3ddd25f…); Section 12 was re-derived independently and matches.
  - R1 (abstract, l. 44): "We show that no smoothing beyond this holds." → "We show that they need not be locally Lipschitz."
    The old sentence is contradicted by Theorem 8.3.
  - R2 (l. 174, the [Zu] sentence): add "with a smallness threshold that depends only on γ and A". Corollary 10.3 uses a
    different 𝒢 for each ε.
  - Optional: O1 (one C¹ 𝒢 with arbitrarily small non-Lipschitz solutions), O2 (W^{2,p}_loc in Remark 12.9(a)), O3–O6
    (wording).
  To be applied together with paper audit 3's list (bc-fa278117…, running).
- 2026-12-21 03:23 PT: paper audit 3 (bc-fa278117…) on Revision 2 (same md5s): **PASS WITH FIXES**, no mathematical error; Section 12 was checked line
  by line. AUDIT_paper_3.md (md5 ebd81a23…).
  - R1 (l. 938, Remark 12.10): "> (2α−1)/(2α)" → "≥ (2α−1)/(2α)" (the two sides are equal at α = 1, which Theorem 12.7 allows).
  - Optional: O1–O5 (BCP range, the Section 9 dependency, NZ Remark 1.4 size conditions, γ < 1 at l. 943, URL for [Zu]).
  Both lists go to the writer (bc-807e24b9…) as Revision 2.1; then confirmation by both auditors.
- 2026-12-21 03:29 PT: Revision 2.1 applied (REVISIONS.md, "Revision 2.1").
  - Required: audit 4 R1 and R2, audit 3 R1.
  - Optional (wording and citations): audit 3 O1–O5, audit 4 O3–O6.
  - Not adopted: audit 4 O1, O2 (new mathematical claims, excluded by the brief).
  - main.tex 1010 lines (md5 605a47b34767824cbd6ddf84d7e7a433), main.pdf 25 pages (md5 1164abab790d67ff63b9459b9191eeca); clean log,
    auxiliary files removed.
  - **REVISION 2.1 — awaiting confirmation by paper audits 3 and 4.**
- 2026-12-21 03:41 PT: paper audit 4 (bc-35341f02…) confirms Revision 2.1: **CONFIRMED**, no required fixes. Exactly ten lines of main.tex
  differ from Revision 2, all listed in REVISIONS.md; a fresh build gives identical text (25 pp.). AUDIT_paper_4.md md5 c2134155….
- 2026-12-21 03:45 PT: paper audit 3 (bc-fa278117…) confirms Revision 2.1: **CONFIRMED**, no required fixes. The same ten lines differ; a
  fresh build gives identical text (25 pp.); code_audit3/check_rev21.py. AUDIT_paper_3.md md5 e32abd2c….
  **FINAL**: both paper audits confirm Revision 2.1 (main.tex md5 605a47b3…, main.pdf md5 1164abab…, 25 pp.).
- 2026-12-21 12:52 PT: **Revision 2.2 (credits only).** The hostile audit and the blind reconstruction of `targets/dini-threshold` found that
  Theorem 12.7 (Hölder nonlinearities) is not new in substance: for A ≥ 0 it follows from parabolic theory with constant domain (Tanabe
  1960, Campanato 1975, Acquistapace–Terreni 1985), and for arbitrary A from the C^α multiplier theorem of Arendt–Batty–Bu 2004, Theorem 5.3.
  A few sentences in Section 1.5 and four references were changed or added; no statement or proof changed. main.tex md5 b824733b…, main.pdf
  25 pages, md5 ee7b9f49…; clean log. The paper stays FINAL.
- 2026-12-21 21:27 PT: **Revision 2.3 (status of the question of the source only).** The question of [NZ, Section 5] for the bilinear model has been answered since, for solutions that are small in L^∞
  (`targets/bounded-not-h1/AUDIT.md`). The three sentences of the paper that called it open (l. 44, 78, 943) now say so, with a dated note in Section 13; the "Scope" and "Not claimed" entries above describe the paper itself and stay
  correct, except that the question is no longer open. No statement or proof changed. main.tex md5 fdf7830b…, main.pdf 25 pages, md5 8c54bcec…; clean log. The paper stays FINAL.
- 2026-12-22 19:35 PT: **Revision 2.4 (one reference for a sentence on the status of the question).** In Section 13 the words "The proof will be given elsewhere (problem N180 of this collection)" are replaced by a reference to the companion paper `paper/bounded-not-h1`, Theorem 1 and Corollary 1.1(b). New reference [Iv3]. No statement or proof changed; the new sentence was not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
  `main.tex` md5 `37c978a2081da99a2725cd62a23cbff2`, `main.pdf` md5 `31173d208f8f9c9fad2778a70b1a3556`, 25 pages. The text before (commit 807d3bcb): `main.tex` md5 `fdf7830ba68a5b15a0de5c152cba0ced`, `main.pdf` md5 `8c54bcec0fcc895709c6bc59522e6a34`. The paper stays FINAL.
