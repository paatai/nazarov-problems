# Status — paper/smooth-backward-uniqueness

- Target: targets/smooth-backward-uniqueness (P134-Q2). Problem quoted verbatim from Nazarov–Zumbrun, Kinet. Relat. Models 15 (2022)
  729–752, arXiv:2203.14862, §5 (source lines 1785–1786). The results were verified (hostile audit and blind reconstruction;
  targets/smooth-backward-uniqueness/AUDIT.md).
- Paper: "Analyticity in time and backward uniqueness for a degenerate evolution equation", author line "Curated by Paata Ivanisvili", **16 pages**
  (version 2, revised after the two paper audits, 2026-12-06; version 1 had 15 pages). The companion paper paper/backward-uniqueness
  is cited as a companion preprint.
- Contents of this directory:
  - main.tex (md5 0889e701ab1c2731b65bf4085c5af603, 677 lines), main.pdf (md5 65124772bad531376d4419b53af88080, 16 pages);
    pdflatex, three runs; no warnings, overfull or underfull boxes, or undefined references; latexmk -c run;
  - code/check_constants.py (mpmath): checks every numerical constant in the proof of Theorem A (Lemmas 3.1–3.3, Sections 3.3–3.5),
    in Corollary C, and in the sharpness Remark 3.4;
  - code/check_constants_output.txt: its output, ending with "All checks passed." (re-run after the revisions; identical);
  - AUDIT_paper_1.md, AUDIT_paper_2.md: the two paper audits; REVISIONS.md: each audit item, the exact change, new line numbers, md5s.
- Results:
  - Theorem A: bounded weak solutions are real-analytic in time when the nonlinearity satisfies the hypotheses (1.2) of NZ and Cauchy
    estimates on a closed ball containing the values; ‖x^(k)(t)‖ ≤ C k! Q^k t^(−k), with Q explicit and independent of A, for every
    bounded self-adjoint A (indefinite or non-injective); radius of analyticity t/(4Q); optimal up to C^k k^O(1) (Remark 3.4).
    For linear G and injective A, the qualitative analyticity also follows from Agmon–Nirenberg (CPAM 1963, Ch. IV, Thm 4.4), as
    the paper now says.
  - Corollaries B and B′: backward uniqueness, also with Cauchy estimates only on a ball containing the common tail.
  - Corollary C: NZ's abstract bilinear model G(x) = B(x, x), B not necessarily symmetric, for solutions with ess sup ‖x_i‖ < 1/(48‖B‖);
    Remark 4.2 gives uniqueness on (T, ∞) for solutions that are this small only for t > T. The reduction from the Boltzmann equation
    is NZ's (§4 there), used as stated.
  - Theorem L: linear G = L with ‖L‖ < 1, every bounded self-adjoint A, all weak L²_loc solutions (no boundedness assumed). Presented
    as an application of the Fourier–Laplace transform method of Lyubič (Dokl. 1960) and Agmon–Nirenberg (CPAM 1963, Ch. I §1,
    Thm 1.1); for injective A it is deduced from their theorem via v = Ae. Known special cases credited: L = 0 (NZ §3), A with
    closed range or A ≤ 0 (companion Thm 1.3(a),(b)), A ≥ 0 injective (companion Thm 1.3(c)).
  - Section 6: structure of smooth counterexamples (Proposition 6.1: flat extinction, no Cauchy estimates on balls containing the tail,
    C^∞ coupling), Remark 6.2 (all solutions of the companion's Theorem 1.2 vanish only to finite order, so no G satisfying (1.2)
    admits them), the open linear Problem 6.3, Proposition 6.4 (Problem 6.3 implies the Question; in any counterexample to
    Problem 6.3 the coupling is non-constant on every interval ending at the extinction time), Remark 6.5.
  - Section 7: open problems.
- Not claimed: the Question (P134-Q2) for general smooth G is stated to be open. No improvement of the constant 48 is claimed (it is
  "not optimized"). Statements for 1/4 < γ < 1 are confined to Remark 3.6 and rest on NZ Remark 1.2, which is only a sketch.
  Novelty: Theorem A and Corollaries B, B′, C "as far as we can tell"; the novelty of the paper rests on these. Theorem L is new,
  if at all, only in the generality stated.
- Names: the mandated acknowledgment is the last line before the bibliography; no other names of companies, labs or software agents
  appear in the paper, the PDF metadata, or the code (publisher names appear only in bibliography entries).
- Paper audit 1: PASS WITH MINOR REVISIONS (2026-12-06 07:25 PT; 4 required items: NZ's bounded-derivative hypothesis in the abstract;
  l. 80 claim about the companion paper's nonlinearities; credits for Theorem L: companion Thm 1.3(a),(b), Lyubič 1960,
  Agmon–Nirenberg 1963, novelty toned down).
- Paper audit 2: PASS WITH MINOR REVISIONS (1 required item: the case M = 0 in the proof of Lemma 5.1; optional: footnote on NZ's
  "for all k", citation [Z1], Pazy's publisher).
- Revisions: all required items of both audits and all optional items except audit 1 O1 (the source-line locator of the quotation,
  kept because the brief specifies it) are applied; see REVISIONS.md. No statement was changed; the only change to a proof is
  Lemma 5.1 (M + η, η → 0).
- Status: **revisions applied, awaiting confirmation by both auditors**.
- Paper audit 2 re-review: **PASS** (2026-12-06 08:23 PT). Paper audit 1 re-review: **PASS** (2026-12-06 08:30 PT; Agmon–Nirenberg locators confirmed: [AN1, Thm 1.1] and Ch. IV, Thm 4.4).
- Status: **FINAL** (passed two independent paper audits).
