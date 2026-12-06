# Status — paper/smooth-backward-uniqueness

- Target: targets/smooth-backward-uniqueness (P134-Q2). Problem quoted verbatim from Nazarov–Zumbrun, Kinet. Relat. Models 15 (2022)
  729–752, arXiv:2203.14862, §5 (source lines 1785–1786). The results were verified (hostile audit and blind reconstruction;
  targets/smooth-backward-uniqueness/AUDIT.md).
- Paper: "Analyticity in time and backward uniqueness for a degenerate evolution equation", author Paata Ivanisvili, **15 pages**
  (version 1, 2026-12-06). The companion paper paper/backward-uniqueness is cited as a companion preprint.
- Contents of this directory:
  - main.tex, main.pdf (pdflatex, three runs; no warnings, overfull boxes or undefined references);
  - code/check_constants.py (mpmath): checks every numerical constant in the proof of Theorem A (Lemmas 3.1–3.3, Sections 3.3–3.5),
    in Corollary C, and in the sharpness Remark 3.4;
  - code/check_constants_output.txt: its output, ending with "All checks passed." (re-run and reproduced exactly).
- Results:
  - Theorem A: bounded weak solutions are real-analytic in time when the nonlinearity satisfies the hypotheses (1.2) of NZ and Cauchy
    estimates on a closed ball containing the values; ‖x^(k)(t)‖ ≤ C k! Q^k t^(−k), with Q explicit and independent of A, for every
    bounded self-adjoint A (indefinite or non-injective); radius of analyticity t/(4Q); optimal up to C^k k^O(1) (Remark 3.4).
  - Corollaries B and B′: backward uniqueness, also with Cauchy estimates only on a ball containing the common tail.
  - Corollary C: NZ's abstract bilinear model G(x) = B(x, x), B not necessarily symmetric, for solutions with ess sup ‖x_i‖ < 1/(48‖B‖);
    Remark 4.2 gives uniqueness on (T, ∞) for solutions that are this small only for t > T. The reduction from the Boltzmann equation
    is NZ's (§4 there), used as stated.
  - Theorem L: linear G = L with ‖L‖ < 1, every bounded self-adjoint A, all weak L²_loc solutions (no boundedness assumed), via a
    Fourier–Laplace transform and Phragmén–Lindelöf. The cases L = 0 (NZ) and A ≥ 0 injective (companion) are credited.
  - Section 6: structure of smooth counterexamples (Proposition 6.1: flat extinction, no Cauchy estimates on balls containing the tail,
    C^∞ coupling), Remark 6.2, the open linear Problem 6.3, Proposition 6.4 (Problem 6.3 implies the Question; in any counterexample
    to Problem 6.3 the coupling is non-constant on every interval ending at the extinction time), Remark 6.5.
  - Section 7: open problems.
- Not claimed: the Question (P134-Q2) for general smooth G is stated to be open. No improvement of the constant 48 is claimed (it is
  "not optimized"). Statements for 1/4 < γ < 1 are confined to Remark 3.6 and rest on NZ Remark 1.2, which is only a sketch.
  Novelty is stated as "as far as we can tell".
- Names: the mandated acknowledgment is the last line before the bibliography; no other names of companies, labs or software agents
  appear in the paper, the PDF metadata, or the code.
- Status: **awaiting two independent paper audits**.
- Paper audit 1: PASS WITH MINOR REVISIONS (2026-12-06 07:25 PT; NZ's bounded-derivative hypothesis in the abstract; l. 80 claim about the
  companion paper's nonlinearities; credits for Theorem L: companion paper Thm 1.3(a),(b), Lyubič 1960, Agmon–Nirenberg 1963 — tone down novelty).
  Paper audit 2: running. Revisions after audit 2.
