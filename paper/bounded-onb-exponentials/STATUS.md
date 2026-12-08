# Status — paper/bounded-onb-exponentials

- Target: bounded-onb-exponentials (P054-Q1; problem N187).
  - The source is F. Nazarov, R. Oberlin and C. Thiele, *A Calderón Zygmund decomposition for multiple frequencies and an
    application to an extension of a lemma of Bourgain*, Math. Res. Lett. 17 (2010), no. 3, 529–545
    (doi:10.4310/MRL.2010.v17.n3.a11), arXiv:0912.3010v1. The passage is in §1, the paragraph immediately after
    Theorem 1.1, p. 530 of the published version (arXiv TeX source `data/src/P054/main.tex`, l. 169–181, with a different
    wording).
  - §1.1 quotes the whole paragraph verbatim from the published version, from "The exponents of N in this theorem are
    optimal." to "… and the strength of the argument by Borwein and Erdelyi is to circumvent the need for it." (checked
    against the publisher's open-access PDF, kept in /tmp only). §1.1 then records how the arXiv version differs (H regarded
    as a subspace of L²(I); "a perturbation of the inner product of H which permits an orthonormal basis consisting of
    functions with universally bounded L^∞ norm, independent of N"; the factor N^{1/2} sits in the bound for ‖f_I − b_I‖₂
    of its Theorem 1.1 instead of the factor N^{−1/2} in the bound for ‖f_I‖₁), checked against `data/src/P054/main.tex`.
  - Every number cited from [NOT] is a printed number of the published version, and the bibliography entry says so:
    Theorem 1.1 with conditions (2)–(5), p. 530, the Borwein–Erdélyi estimate (9) (= (1.1) of the paper; TeX l. 264–266,
    same number), §3 after (13) (estimate the L² norm "by the norm L²(w) for some appropriate smooth weight supported on a
    larger interval than [0, 1] and use almost orthogonality of the exponential functions in the space L²(w)"), and
    §§2–5 (where the exponentials are e^{2πiξx}; "§§2–4" in revision 0, completed in revision 1 after paper audit 1, O4;
    §5 of the arXiv source, "The L^p bound", uses e^{−2πiξy} as well). The references [1] and [4] of the quoted passage are [BE] and [De].
- Answer, with the scope of `targets/bounded-onb-exponentials/AUDIT.md` (coordinator's verdict, 2026-12-08 12:16 PT,
  commit 95065593): **N187 is PARTIAL.**
  - The question is STILL OPEN, and the paper says so: abstract (last sentence: "The general question remains open."),
    §1.4 (last paragraph: "We do not solve Problem 1. Its general case, the localized case of [NOT] beyond arithmetic
    progressions, and the two-cluster case of Problem 2 below remain open."), §6 (last paragraph: Problem 1 in general, the
    localized case beyond progressions, separated sets with separation between 1 and γ_0, Problem 2, and, as a further
    test case that is not an instance of Problem 2, the point 0 with multiplicity n ≥ 2 together with one point at
    distance of order n, are listed as the open questions).
  - Proved: Theorem A (every arithmetic progression ξ_0 + jδ, 0 ≤ j < N, every δ > 0 and N, has a C-good pair with
    C = (π/√3)^{1/2} ≈ 1.3468; C = (9/8)^{1/4} ≈ 1.0299 by Proposition 4.10; the weight depends only on δ); Theorem B (the
    separated case of [NOT] with γ_0 = π(32/27)^{1/2}, C = (3/2)^{1/2}); Theorem C (polynomial clusters with gaps
    ≥ 4.6 n_*², C = (9/8)^{1/4}, and non-explicit neighbourhoods of distinct frequencies with C = 1.04); the reductions of §2.
    Problem 2 (two clusters of n frequencies at distance D ≍ n) has numerical evidence only (§6, Table 1).
  - The reading of the passage as Problem 1 (C-good pairs) is that of NOTE §2 (Problem A); §1.2 explains it in comments
    (a)–(c) and points to the weaker and stronger variants (Lemma 2.4, Remark 2.3).
- Paper: `main.tex` / `main.pdf`, **13 pp.**, titled "Bounded orthonormal bases of exponential sums after a change of
  density: arithmetic progressions" (short title "Bounded orthonormal bases of exponential sums").
  - Revision 1: `main.tex` md5 **294b91b8c3804a7ecb828d002659f1e2**, `main.pdf` md5 **5ee41c453300803c76b3bce33ba244b6**
    (revision 0: `main.tex` f22458014a4df7d41ef8b71992c1bff0, `main.pdf` acb2bf8fe593d7e49be9d59e1bf52c09, commit
    187843e7). The changes are listed in `REVISIONS.md`.
  - The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (amsart), with no affiliation, address or
    e-mail. The PDF Author is "Curated by Paata Ivanisvili"; Creator and Producer are empty; Title is the paper title.
    hyperref is loaded with `hidelinks` and `hypertexnames=false`. Preamble: amsart, one shared counter for theorem-like
    environments and equations, a lettered environment `thmL` (Theorems A–C), a `problem` environment with its own counter
    (Problems 1, 2), `definition` and `remark` styles, notation macros; MSC 2020 Primary 42C05, Secondary 42A05, 33C10, 42B20.
  - Built in /tmp with four pdflatex passes (pdfTeX 1.40.25, TeX Live 2023; revision 1 rebuilt the same way): no warnings,
    no undefined references or citations, no over- or underfull boxes. Only `main.pdf` was copied back; the directory contains no auxiliary files. A second build from
    the same `main.tex` in another /tmp directory gives a PDF that is identical after masking /CreationDate, /ModDate and
    /ID.
  - The only mention of software agents is the required unnumbered acknowledgment line before the bibliography, in the
    required wording. A search of `main.tex`, the PDF text, `code/` and this file for company, product and lab names and
    for e-mail addresses finds nothing else.
  - Numbering: Theorems A–C are lettered (stated in §1.3, proved in §§3–5). Everything else is numbered by section with
    one shared counter (equations included); Problems 1–2 and Table 1 are numbered separately. Some section and item
    numbers coincide: §1.1 and (1.1), §1.2 and Definition 1.2, §4.1 and Lemma 4.1, §4.2 and (4.2), §4.3 and (4.3).
  - Structure:
    - §1: the question (Theorem 1.1 of [NOT], verbatim quote, (1.1) = [NOT, (9)], the arXiv wording), formulation
      (Definition 1.2, Problem 1, comments (a)–(c)), results (Theorems A–C), what is new and what is known (§1.4),
      organisation (§1.5);
    - §2: (2.1), Lemma 2.2, Remark 2.3, Lemmas 2.4, 2.5, Remark 2.6, Lemma 2.7, Proposition 2.8, Corollary 2.9,
      Remark 2.10;
    - §3: Propositions 3.1, 3.2, proof of Theorem B, Remark 3.3;
    - §4: setup; §4.1 Lemma 4.1 ((4.2)–(4.4)) and the normalisation paragraph; §4.2 Lemma 4.5 ((4.6), (4.7)), the
      comparison with [Sm, Theorem 3.1], Lemma 4.8; §4.3 Lemma 4.9, proof of Theorem A, Proposition 4.10, Remark 4.11;
    - §5: Proposition 5.1, Lemma 5.2 ((5.3)), Lemma 5.4, proof of Theorem C, Remark 5.5, Lemma 5.6, Corollary 5.7;
    - §6: Remark 6.1, Problem 2, the gluing-barrier paragraph (with a labelled heuristic), Table 1, open questions;
      acknowledgment; 12 references.
- Written from `targets/bounded-onb-exponentials/`: `NOTE.md`, `AUDIT.md`, `constructor_A.md` (md5
  3a1b2ea576b92794fbd0b369f482336a, commit ab08ea2), `audit_hostile.md` (md5 2abf73ac43ab74ac410dba567b68b8e2),
  `blind_reconstruction.md` (md5 8375535a7bf079f7b734c634cef5ff34). The scripts in `code/` are new; the optimisation
  method of Table 1 is that of `code_A/tc_optimize.py`. Numbering map (constructor → paper):
  - Lemma 1.1 → Lemma 2.4 (consequences of a C-good pair) and Remark 2.3 (fixed weights; F1). Lemma 1.2 → Lemma 2.2.
    Lemma 1.3 → Lemma 2.5. Lemma 1.4 → Proposition 2.8, proved along blind H4 (ODE parametrisation Φ_η of H(η) and weak
    compactness of the admissible weights in L²(3I)) instead of the constructor's Newton basis. Corollary 1.5 →
    Corollary 2.9 (F2). Remark 1.6 → Remark 2.10.
  - Proposition 2.1 → Proposition 3.1 (F3). Proposition 3.1 → Proposition 3.2. Lemma 4.1 and Corollary 4.2 → Lemma 2.7.
    Theorem 4.3 → Theorem B (proof in §3). The constructor's comment after Theorem 4.3 (separation 1 is below the threshold
    2π/3) → Remark 3.3, with an explicit eigenvalue bound.
  - Theorem 5.1 → Theorem A, and Proposition 4.10 for the constant (9/8)^{1/4} (blind §3.4). Lemma 5.2 → Lemma 4.1.
    Lemma 5.3 → Lemma 4.5. Lemma 5.4 → Lemma 4.8(a); Lemma 4.8(b) is blind Lemma P, and (c) is its consequence on the
    middle third. Lemma 5.5 → Lemma 4.9(i)–(iii); Lemma 4.9(iv) is from blind §3.4. The consistency remarks of constructor
    §5 and blind §3.4 → Remark 4.11(a).
  - Proposition 6.1 → Proposition 5.1. Lemma 6.2 → Lemma 5.2 and the Bessel bounds of Lemma 5.4. Theorem 6.3′ →
    Theorem C (F5). Theorem 6.3 → Remark 5.5(a) (F4). Lemma 6.4 → Lemma 5.6, with the parametrisation Φ_η in place of the
    Newton basis. Corollary 6.5 → Corollary 5.7 and the last sentence of Theorem C. Remarks after Theorem 6.3′: (a) → the
    gluing-barrier paragraph of §6; (b) → the sentence after Corollary 5.7.
  - The two-cluster lemma (TC) of §6.3 → Problem 2. Remark 6.6 → Remark 6.1.
  - §7 numerics: §7.1 → Remark 4.11(b) (recomputed by `check_ap_construction.py`); §7.2 → the GS column of Table 1;
    §7.3 (Geronimus blocks) → replaced in §6 by the analogous numbers for the Chebyshev blocks of Lemma 5.2
    (`check_clusters.py`, part (6)); §7.4 → Table 1 (recomputed by `two_cluster_evidence.py`); the "further families" of
    §7.4 and the block schemes of §7.5 → not included; the heuristic reading at the end of §7.5 → the labelled heuristic in
    §6.
  - Not included: blind H5's self-contained version with gaps ≥ 8 n_*² (Theorem C is stronger); the constructor's
    geometric test family (its coarse-grid optimum did not survive refinement, constructor §7.4).

## Audit fixes and where they are applied
- F1 (Lemma 1.1: a fixed weight w_0 with m1_I ≤ w_0 ≤ M1_{3I} and bound B gives C-good pairs with
  C = max{(M/m)^{1/2}, B(mM)^{1/4}}, the same C when w_0 = 1_{3I}): Remark 2.3, with the semicircle weight as an example
  of a non-admissible w_0 (0.400 < W_0 ≤ 0.425 on I, so W_0 is C-admissible only for C > 2.49, while Theorem C gives
  (9/8)^{1/4}-good pairs after rescaling); §1.2 comment (b). Lemma 2.4 states only consequences of a C-good pair.
- F2 (Corollary 1.5: the arc reformulation holds up to absolute factors): Corollary 2.9(b) says "equivalent, up to a factor
  3 in the constants", with w dx ↔ 3w dσ (σ the normalised arc length), C′ = 3C and C = 3C′ in the proof.
- F3 (Proposition 2.1: citation of the Legendre inequality; optional sharper form): Proposition 3.1 cites
  [DLMF, (18.14.7)] with λ = 1/2 (an inequality of Lorch; C_n^{(1/2)} = P_n), i.e.
  (n + 1/2)^{1/2}(1 − t²)^{1/4}|P_n(t)| < (2/π)^{1/2}, read on the DLMF page (Release 1.2.8), and gives the sharper bound
  sup_I|u_n| < (√2/π)^{1/2} < 0.671. Szegő's book is not cited.
- F4 (Theorem 6.3 unconditional, citing Landau): Lemma 5.4(b) cites [La] (abstract: for all positive ν and real x,
  |J_ν(x)| ≤ c|x|^{−1/3}, c = 0.7857468704…, best possible); Remark 5.5(a) states the 7n_*^{9/4} version without conditions.
- F5 (Theorem 6.3′ unconditional, citing Watson §13.74 (1) and Schafheitlin): Theorem C is stated and proved
  unconditionally; Lemma 5.4(a) cites [Wa, §13.74, inequality (1), p. 447], with the monotonicity argument by Nicholson's
  integral, the limit 2/π, and Schafheitlin's elementary proof as attributed there. No statement calls the n_*² threshold
  conditional; §6 says only that the scale n² cannot be lowered within the gluing method.
- F6 (constructor §0 wording: Theorem 5.1 contains only the progression sub-case of the coarse-lattice result): §4, first
  sentence ("For δ ≥ 2π/3, Theorem A with C = 1 is a special case of Proposition 3.2"); Remark 4.11(a) ("Theorem A contains
  Proposition 3.2 only for progressions, not for subsets of lattices with gaps"). In the same spirit §1.4 says that the
  localized case claimed in [NOT] contains a progression of step δ only when (N − 1)δ ≤ C_ε N^{1−ε}, and §§1.4 and 6 list
  the localized case beyond progressions as open.

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md` (hostile audit + blind reconstruction H1–H5 +
coordinator's verdict). "Hostile only" means VALID in the hostile audit but not among H1–H5. "Blind only" means proved in
the blind reconstruction only, after the constructor's version was audited.

| Item | Statement | Source in target files | Status |
|---|---|---|---|
| §1.1 | Theorem 1.1 of [NOT] with (2)–(5); verbatim quote (p. 530); (1.1) = [NOT, (9)]; arXiv wording | published PDF (in /tmp), `data/src/P054/main.tex` l. 169–181, 264–266; NOTE §1; hostile B.1 | checked against the source |
| §1.2 | Definition 1.2, Problem 1, comments (a)–(c) | NOTE §2 (Problems A, B, A(w_0)); hostile F1 | reading of NOTE §2; comments by the writer, each backed by a result of §2 or §3 |
| Thm A | every progression, C = (π/√3)^{1/2}; weight depends only on δ; Gram–Schmidt up to unimodular factors; C = 1 if δ ≥ 2π/3 | constructor Thm 5.1; blind H1; hostile | verified; new as far as we can tell |
| Thm B | γ_0 = π(32/27)^{1/2}, C = (3/2)^{1/2} | constructor Thm 4.3; blind H2; hostile | verified; the separated case of [NOT], only the constants are new |
| Thm C | gaps ≥ 4.6 n_*², C = (9/8)^{1/4}; neighbourhoods with C = 1.04 | constructor Thm 6.3′, Lemma 6.4, Cor. 6.5; hostile F5 | one proof plus the hostile check, as recorded in `AUDIT.md` (item 1); new as far as we can tell, modest |
| Lemma 2.2 | rescaling the weight | constructor Lemma 1.2; blind (T2); hostile | verified |
| Remark 2.3 | fixed weights; semicircle example | hostile F1 | F1; the example by the writer |
| Lemma 2.4 | norm equivalence and the Nikolskii inequality with C^{3/2} | constructor Lemma 1.1; hostile F1 | verified with F1 |
| Lemma 2.5 | translation, reflection, affine change of interval | constructor Lemma 1.3; hostile | hostile; elementary |
| Remark 2.6 | the route indicated in [NOT]: a C-good pair for −\|I\|Ξ gives the bound for ‖f_I − b_I‖₂ with C^{3/2} | — | writer's addition, elementary (item 3) |
| Lemma 2.7 | symmetric orthonormalisation, ‖G^{−1/2}‖_{1→1} ≤ (1 − η)^{−1/2} | constructor Lemma 4.1, Cor. 4.2; blind §0; hostile | verified (part of Theorem B in both checks); known |
| Prop. 2.8 | closure under limits, multisets included | constructor Lemma 1.4; blind H4 | verified; written along blind H4 |
| Cor. 2.9 | reduction to δK, δ < 2π/3; the arc picture up to a factor 3 | constructor Cor. 1.5; hostile F2 | verified with F2 |
| Remark 2.10 | the margin 3I∖I is necessary | constructor Remark 1.6; hostile | hostile |
| Prop. 3.1 | Legendre basis on 3I, 1-good, sup_I < 0.671 | constructor Prop. 2.1; blind H4; hostile F3 | verified with F3; known |
| Prop. 3.2 | subsets of ξ_0 + δℤ, δ ≥ 2π/3: 1-good | constructor Prop. 3.1; blind H3; hostile | verified; known |
| Remark 3.3 | normalisation of the separated case; Gram eigenvalue ≤ 3C/(N cos²(3σ/4)) for σ < 2π/3 | constructor comment after Thm 4.3; NOTE §5 | the explicit bound by the writer (item 3); `check_separated.py` part (4) |
| Lemma 4.1 | Geronimus measure, density (4.2) with the factor (1 − a)^{−1} | constructor Lemma 5.2; blind Lemma G; hostile B.3 (GNV normalisation) | verified; classical |
| Lemma 4.5 | recursion (4.6), formula (4.7) | constructor Lemma 5.3; blind Lemma P; hostile B.3 (= [Sm, Theorem 3.1]) | verified; classical |
| Lemma 4.8(a) | \|φ_n\|² ≤ 7/3 on the middle third | constructor Lemma 5.4; hostile | constructor and hostile (blind used (b)) |
| Lemma 4.8(b) | \|φ_n\|² ≤ (1 − a)s/(s − a) on the open arc | blind Lemma P | blind only (item 1) |
| Lemma 4.8(c) | B_δ² = (1 − a)c/(c − a) = ½(sin(3δ/8)/sin(δ/4))² < 9/8 | blind §3.4 (the value (1 − a)c/(c − a)) | closed form and the bound 9/8 by the writer (item 3) |
| Lemma 4.9(i)–(iii) | transplant; W ≤ 4/(3π); m_δ > 4√3/(3π²) | constructor Lemma 5.5; blind §3.4; hostile | verified |
| Lemma 4.9(iv) | M_δ/m_δ < (9/8)^{1/2}; B_δ²M_δ < π/(3√3) | blind §3.4 | blind only (item 1) |
| Prop. 4.10 | C_δ < (9/8)^{1/4} | blind §3.4 | blind only; `AUDIT.md`: "needs a check by the paper audits" (item 1) |
| Remark 4.11 | (a) limits δ → 0, 2π/3; (b) sharpness within the construction, numerics (revision 1: C_δ "tends to 1 as δ → 2π/3", audit 2 S3); (c) mechanism | constructor §5, blind §3.4 (consistency checks); hostile F6 | (a) constructor and blind, with F6; (b) first sentence by the writer, numbers from `code/`; (c) writer's (item 3) |
| Prop. 5.1 | gluing | constructor Prop. 6.1; hostile | hostile; known |
| Lemma 5.2 | Chebyshev blocks; cross terms (5.3) | constructor Lemma 6.2; blind H5 (Lemma U); hostile | verified; (5.3) also checked against quadrature (`code/`) |
| Lemma 5.4 | (a) Watson's inequality for \|Λ\| ≥ 2ν; (b) Landau's bound | hostile F4, F5 | cited theorems (item 4) |
| Remark 5.5 | (a) gaps ≥ 7 n_*^{9/4} via Landau; (b) exact column sums | constructor Thm 6.3; blind H5 (Landau variant); hostile F4 | (a) verified; (b) evidence (`check_clusters.py`) |
| Lemma 5.6, Cor. 5.7 | openness for fixed N; 1.04 | constructor Lemma 6.4, Cor. 6.5; hostile | hostile; proof rewritten with Φ_η (item 3) |
| Remark 6.1 | Christoffel barrier; for the fixed weight 1_{3I}, flat bases suffice (revision 1, audit 1 R1: the converse would need inf_Ξ λ_{1_{3I}}(Ξ) > 0, not proved; (1.1) bounds the barrier by 1) | constructor Remark 6.6; hostile | hostile; known |
| Problem 2 | two clusters of multiplicity n at distance D; n = 1 is a progression (Theorem A); further test case: the point 0 with multiplicity n ≥ 2 and one point at distance of order n (revision 1, audit 2 G1, S4, S5) | constructor §6.3 (TC); `AUDIT.md` ("Open") | open |
| §6, gluing barrier | η(D) at D = n and D_* for Chebyshev blocks (corrected in revision 1, audit 1 R2); heuristic | constructor §7.3 (Geronimus blocks), §7.5 (heuristic); hostile A.8 | writer's numerics (item 3); heuristic labelled, not used |
| Table 1 | Gram–Schmidt, optimised bases, barrier λ for w = 1_{3I}, N ≤ 128 | constructor §7.2, §7.4 (`code_A/tc_opt.txt`, `tc_opt128.txt`) | evidence only; recomputed (item 6) |

## Items flagged for the paper auditors
1. **One proof only.**
   - Proposition 4.10 (the constant (9/8)^{1/4} in Theorem A), Lemma 4.8(b) and Lemma 4.9(iv): blind reconstruction §§3.3–3.4
     only; `AUDIT.md` says that the better constant "has one independent proof only and needs a check by the paper
     audits". The proofs in the paper are written out in full (Lemma 4.8(b): λ_max of a 2 × 2 matrix; Lemma 4.9(iv): the
     substitution y = c², a = c(4c² − 3), and concavity of the sine). Theorem A as stated, with (π/√3)^{1/2}, uses only
     Lemmas 4.8(a) and 4.9(i)–(iii) (constructor and hostile) and does not depend on these items.
   - Theorem C (gaps ≥ 4.6 n_*²): the constructor's Theorem 6.3′ with the hostile check (F5); the blind reconstruction
     proved gaps ≥ 8 n_*² with a different Bessel bound. The constant chain is 4K_Wζ(3/2)(2/3)^{3/2} < 4.877 with
     K_W < 0.857383, ζ(3/2) < 2.61238, (2/3)^{3/2} < 0.544332, and 4.877/4.6^{3/2} < 0.4944 with 4.6^{3/2} > 9.8659
     (`check_clusters.py` part (3): 4.876783, 0.494307). The weaker statement with gaps ≥ 7 n_*^{9/4} (Remark 5.5(a)) is
     verified.
   - Lemma 4.8(a): constructor and hostile only (the blind proof of Theorem A used (b)).
2. **Hostile only:** Lemma 2.5, Remark 2.10, Proposition 5.1, Lemma 5.6 / Corollary 5.7, Remark 6.1. Each has a short
   proof in the paper.
3. **Writer's additions**, each proved in the paper: Remark 2.6 (and §1.2 comment (c)); the semicircle example in
   Remark 2.3; the explicit eigenvalue bound of Remark 3.3; the closed form and the bound 9/8 in Lemma 4.8(c); the first
   sentence of Remark 4.11(b) (rescaling a fixed weight W cannot give C < (max W/min_I W)^{1/2}) and Remark 4.11(c); the
   write-up of Proposition 2.8 from the outline of blind H4 and the proof of Lemma 5.6 with the same parametrisation (the
   constructor used a Newton basis and the Hermite–Genocchi formula); the gluing-barrier numbers of §6 for Chebyshev blocks
   (revision 1, after paper audit 1, R2: η(D) at D = n equals 1.040, 1.496, 1.983, 2.720, 3.669 and D_* = 0.905, 0.840,
   0.733, 0.714, 0.698 times n² for n = 2, 4, 8, 16, 32; revision 0 printed values read off a coarse D-grid; the
   constructor's §7.3 numbers, D_* ≈ 0.4–0.7 n², are for Geronimus blocks, and the hostile audit reproduced those);
   the formulation of Problem 2 and of the closing list of open questions. The heuristic in §6 is the constructor's
   (§7.5), rewritten and labelled "a heuristic explanation, which we do not prove".
4. **Citations checked only partly or indirectly:**
   - [Ge, (XI.26)–(XI.27)]: only through [GNV, p. 7], which displays the density with this reference; Geronimus' text was
     not accessed. The density in [GNV, p. 7] lacks the factor (1 − a)^{−1} (hostile B.3: total mass 1 − a); the paper says
     so after Lemma 4.1 and derives the normalisation from F(0) = 1.
   - [Si1]: (1.3.30) checked in the §1.3 excerpt of the book (kept in /tmp only). Theorem 1.7.11 (Verblunsky's theorem),
     §3.1 (Geronimus' theorem), Example 1.6.12 (Geronimus polynomials) and §1.6 are checked only through [Si2], which cites
     them with these numbers.
   - [Si2]: (2.2), (2.4), (2.6), (2.9), (2.17), (2.20), (3.2), Theorems 2.3 and 3.1 checked in arXiv:math/0502485 (kept in
     /tmp only); the journal version was not compared.
   - [La]: the inequality is checked against the publisher's abstract (read through an open bibliographic database,
     since the publisher's page was not reachable) and against Landau's survey in Electron. J. Differential Equations
     Conf. 04 (2000), 147–154, inequality (10), which attributes the proof to [La]. The body of [La] was not accessed. The
     abstract also says that [La] points out errors in work of Watson; which statements are concerned was not checked.
     The paper uses Watson only for §13.74 (1), see the next item.
   - [Wa]: §13.74 and inequality (1) checked in a scan of the 1922 edition (p. 446–447: monotonicity of
     (x² − ν²)^{1/2}(J_ν² + Y_ν²) for x > ν > 0, inequality (1) for x ≥ ν ≥ 1/2, Schafheitlin's elementary proof; kept in
     /tmp only). The page number of the 1944 edition was not checked; since revision 1 the citation in Lemma 5.4(a) reads
     "p. 447 of the 1922 edition" (audit 2 S1, audit 1 O5). `check_clusters.py` part (2) checks the inequality
     numerically (maximum of (π/2)(x² − ν²)^{1/2}(J_ν² + Y_ν²) is 0.999999999992 on the grid, increasing along every grid).
   - [GNV]: p. 7 and (21)–(22) checked in arXiv:math/9510211 (the entry says so): |φ̂_n| ≤ C min(n, v_α(θ)) with
     v_α(θ) = sin(θ/2)|cos α − cos θ|^{−1/2}, which on the middle third is of order δ^{−1}; this is the basis of the
     sentence in §1.4.
   - [Sm]: §3 and Theorem 3.1 checked in arXiv:1708.05781v1 (the entry says so); the translation of its formula into (4.7)
     is in the paragraph after Lemma 4.5.
   - [DLMF]: (18.14.7), (10.9.2), (10.6.1) read on the DLMF pages, Release 1.2.8 of 2026-09-15.
   - [BE], [De]: cited only as the references [1] and [4] of the quoted passage, and the estimate of [BE] in the form
     [NOT, (9)]; [Go]: cited without numbers ("studied in"). None of these three was read for this paper.
5. **Interpretation and novelty statements.** Problem 1 is a reading of an informal passage (NOTE §2), discussed in §1.2.
   "New as far as we can tell" for Theorems A and C, the statement that the arc-uniform bound of Lemma 4.8 was not found
   in the literature, and the credit for Theorem B rest on hostile §B (literature search and novelty table) and on the
   writer's check of [GNV] and [Sm].
6. **Numerical evidence (Table 1).** The numbers are those of the constructor (`code_A/tc_opt.txt`, `tc_opt128.txt`),
   recomputed by `two_cluster_evidence.py`; all agree to the printed digits except the coarse-grid optimum at N = 128
   (0.4933 here, 0.4934 there; the fine-grid value 0.4939 used in Table 1 agrees). The "opt" column is the fine-grid
   value. Table 1 shows evidence for N ≤ 128 only, and the paper says that it says nothing about N ≫ 128 and suggests no
   construction.

## Credits (as printed in §1.4)
As in `AUDIT.md` and hostile §B: Theorem A new as far as we can tell; the Geronimus measure and its orthonormal polynomials
classical ([Ge], [GNV], [Go], [Si1, Example 1.6.12], [Sm]; formula [Sm, Theorem 3.1]); new, as far as we can tell, are the
choice of the arc so that the support is exactly the image of 3I, the bound on the middle third uniform in the arc length
(Lemma 4.8; [GNV, (21)] has an unspecified constant and a majorant of order δ^{−1} there), and the observation that this
answers the question for all progressions. The localized case of [NOT] contains a progression of step δ only when
δ ≲ C_ε N^{−ε}, the separated case only when δ > 2π (or δ > 1 in the literal reading). Theorem B is the separated case of
[NOT], which they call easy, proved by the method that [NOT, §3, after (13)] indicates for a related estimate; only the
explicit constants are new. Theorem C new as far as we can tell but modest. Propositions 3.1 and 3.2, Lemma 2.7,
Proposition 5.1 and Remark 6.1 known or standard; Proposition 2.8 a routine compactness argument.

## Audit record
- Before the paper: `targets/bounded-onb-exponentials/AUDIT.md` (hostile audit with fixes F1–F6, blind reconstruction
  H1–H5, coordinator's verdict 2026-12-08 12:16 PT): N187 PARTIAL. All six fixes are applied (section above).
- Paper audits of revision 0 (both independent, both of commit 187843e7):
  - `AUDIT_paper_1.md` (md5 38be2e03858ee6047fd4996dfa88478a): PASS WITH FIXES, 2 required fixes (R1: Remark 6.1 stated
    as an equivalence what needs a lower bound on the barrier; R2: five of the ten gluing-scale numbers of §6 wrong in the
    third digit because of the D-grid in `check_clusters.py` part (6)) and 5 optional suggestions (O1–O5).
  - `AUDIT_paper_2.md` (md5 479790dd11369c3d879dd80a390784b6): PASS WITH FIXES, 1 required fix (G1: "smallest open
    case" at three places) and 5 optional suggestions (S1–S5).
- Revision 1 (this version): R1, R2 and G1 applied with the auditors' texts; adopted suggestions O1 (first part), O2, O4,
  O5 = S1, S2, S3, S4, S5; not adopted: O1 (second part), O3, the optional addition in S3, and a global renaming of η
  (reasons in `REVISIONS.md`). No theorem, proof or constant changed.

## References
Twelve items. Each DOI was checked against its Crossref record (2026-12-08): title, journal, volume, issue, pages and year
agree with the entries. Each arXiv identifier and version was checked against the arXiv API (2026-12-08). The cited numbers
of [GNV], [Sm] and [NOT] refer to the versions named in the entries.
- [BE] Proc. Amer. Math. Soc. 134 (2006), no. 11, 3243–3246, doi:10.1090/S0002-9939-06-08533-9.
- [De] Rev. Mat. Iberoam. 26 (2010), no. 3, 947–964, doi:10.4171/RMI/622.
- [DLMF] Release 1.2.8 of 2026-09-15 (the release named on the DLMF citation page when it was read).
- [Ge] Amer. Math. Soc. Transl. (2) 108 (1977), 37–130, doi:10.1090/trans2/108/02.
- [GNV] J. Approx. Theory 83 (1995), no. 3, 392–422, doi:10.1006/jath.1995.1128; arXiv:math/9510211 (cited page numbers).
- [Go] Methods Appl. Anal. 6 (1999), no. 4, 421–436, doi:10.4310/MAA.1999.v6.n4.a1.
- [La] J. London Math. Soc. (2) 61 (2000), no. 1, 197–215, doi:10.1112/S0024610799008352.
- [NOT] Math. Res. Lett. 17 (2010), no. 3, 529–545, doi:10.4310/MRL.2010.v17.n3.a11; arXiv:0912.3010v1 (cited numbers
  refer to the published version).
- [Si1] Amer. Math. Soc. Colloq. Publ. 54, Part 1 (2005), doi:10.1090/coll054.1.
- [Si2] Bull. Amer. Math. Soc. (N.S.) 42 (2005), no. 4, 431–460, doi:10.1090/S0273-0979-05-01075-X; arXiv:math/0502485.
- [Sm] Proc. Amer. Math. Soc. 146 (2018), no. 9, 3995–4007, doi:10.1090/proc/14085 (Crossref lists the online date
  2018-04-26); arXiv:1708.05781v1 (cited numbers).
- [Wa] Cambridge University Press, 1922; 2nd ed., 1944 (no DOI; page 447 refers to the 1922 edition, as the citation in
  Lemma 5.4(a) now says; item 4).

## Reproducibility (`code/`)
Python 3.12 with numpy 2.5, mpmath 1.3 and scipy 1.18; each script `X.py` writes `X_output.txt` next to it; the directory is
64 KB. Evidence only; no proof uses it. Each script sets the thread count of the linear-algebra libraries to 1 and was run
with `nice -n 10`; runtimes are wall clock as printed by the scripts.
- `check_ap_construction.py` (4.3 s; §4, Remark 4.11): for eleven steps δ from 10^{−4} to 2π/3, mass and first moment of
  μ_a (errors ≤ 6.5e−14), orthonormality of φ_n, n < 60 (≤ 6.5e−14), formula (4.7) against the recursion (4.6) for
  n ≤ 300; on the middle third, sup over n < 3000 and 2001 points of |φ_n| against B_δ (difference < 4e−5, the
  ratio to the bound of Lemma 4.8(b) is 1 to twelve digits), max |cos κ| ≤ 1/2; m_δ, M_δ, (M_δ/m_δ)², B_δ², B_δ²M_δ and C_δ
  against the closed forms (C_δ from 1.029884 at δ = 10^{−4} to 1.000000 at the largest step δ = 2.09439 < 2π/3); the
  limits of Remark 4.11(a).
- `check_separated.py` (0.9 s; Theorem B, Remark 3.3): the Fourier transform of w_T; γ_0, 16π²/(27γ_0²) = 1/2,
  C = max{1.224745, 1.043390}; Löwdin bases of γ_0-separated sets (progression N = 400, three random sets N = 200): column
  sums ≤ 0.224, sup_I ≤ 1.032; the Gram eigenvalues of step-one progressions against the bound of Remark 3.3 (5.6036/N
  times ‖w‖_∞).
- `check_clusters.py` (79.3 s in revision 1, 63.0 s in revision 0; Lemma 5.2, Lemma 5.4, Theorem C, Remark 5.5, §6):
  (5.3) against quadrature (≤ 2.2e−16); Watson's inequality and its consequence (ratio ≤ 0.98908 to the bound), Landau's
  constant 0.785746870499; the constants 4.876783 and 6.591282 of the column-sum bounds; exact column sums for 41 equally
  spaced clusters (≤ 0.195 at gap 4.6n²); end-to-end Löwdin bases (sup_I ≤ 1.0551); the gluing barrier of §6, part (6).
  Part (6) was rewritten in revision 1 (paper audit 1, R2; method of `code_audit1/audit1_gluing_scale.py`): η is evaluated
  at D = n itself; D_* is the last crossing of 1/2 on a scan of [0.02, 3] n² with step 0.01, where every local maximum of
  the scan above 0.45 after the last sampled crossing is refined by bounded Brent and the crossing is located by
  bisection (η at D = n: 1.040, 1.496, 1.983, 2.720, 3.669; D_* = 0.905, 0.840, 0.733, 0.714, 0.698 times n²; largest
  local maximum after D_*: 0.3656, 0.4247, 0.4976, 0.4964, 0.4989); it also checks that the scan extends past
  Dg = (2/3)(2K_W n²(n+1))^{2/3}, beyond which the estimate in the proof of Theorem C gives η ≤ 1/2. Parts (1)–(5) of
  the output are unchanged.
- `two_cluster_evidence.py` (166.2 s; §6, Table 1): Gram–Schmidt, optimised and barrier values for w = 1_{3I} with 300 or
  420 digits; a precision check with 420 and 540 digits gives identical values. Method of `code_A/tc_optimize.py`
  (Riemannian gradient descent with Cayley retraction on L^p norms, p = 8 to 64, coarse grid, then evaluation on a finer
  grid), rewritten as one self-contained script.

## Status
**FINAL** (2026-12-08 14:39 PT; passed two independent paper audits: both PASS WITH FIXES on revision 0, and both confirmed revision 1 with PASS — `AUDIT_paper_1.md` and `AUDIT_paper_2.md`, sections "Confirmation round (revision 1)"; the (9/8)^{1/4} constant, Lemmas 4.8(b), 4.9(iv) and Theorem C now have an independent second check by paper audit 2; commit of revision 1: d89c7c5b). (History) Revision 1 was awaiting confirmation by both paper auditors (revision 1: `main.tex` md5
294b91b8c3804a7ecb828d002659f1e2, `main.pdf` md5 5ee41c453300803c76b3bce33ba244b6, 13 pp.; revision 0: `main.tex` md5
f22458014a4df7d41ef8b71992c1bff0, `main.pdf` md5 acb2bf8fe593d7e49be9d59e1bf52c09, 13 pp., written 2026-12-08 13:20 PT;
both paper audits of revision 0: PASS WITH FIXES; changes in `REVISIONS.md`). Credit as recorded in `AUDIT.md`: Theorem A new as far
as we can tell (verified with C = (π/√3)^{1/2}; the constant (9/8)^{1/4} has one proof); Theorem B the separated case of
[NOT] with new constants; Theorem C new as far as we can tell but modest. The general question remains open: N187 PARTIAL.
