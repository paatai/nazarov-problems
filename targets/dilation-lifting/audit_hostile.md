# Hostile audit (with literature check) — target dilation-lifting (N104 / P051-Q1), constructor_A

STATUS: IN PROGRESS (started 2026-12-07 15:40 UTC; proofs read; **Lemma M′ (A6) found FALSE** — verified to 20+ digits;
literature check pending).

Auditor role: hostile auditor + literature check (`targets/ROLES.md`). Version audited: `constructor_A.md` and `NOTE.md` as of
2026-12-07 15:38 UTC (repository HEAD 1982771 + working tree). Own code: `code_audit/` (single-threaded). Scratch: `/tmp/dl_host/`.

## Preliminary findings (to be expanded)

- A1 (Lemma 2.1): proof correct line by line (both inclusions, degenerate segments, endpoint form). The equality for a
  projection to a line is stated in NSV §1 ("Claim: E_{λ,F} = F ∩ P^{-1}E_{λ,I}", "a simple exercise in geometry"; NSV prove ⊂).
- A2 (Prop. 2.2): correct; needs the hypothesis μ(A_δ) > 0 (or A_δ ≠ ∅) in (1.3) and the trivial point-mass case.
  NSV §1 already reduce cylinder sets to a 1D inequality with f^{1/(n-1)} concave and note that log-concave measures are
  limits of marginals of uniform measures on convex bodies.
- A4: recomputed (`code_audit/exact_checks.py`): errors ≤ 1.5e-50.
- A5: recomputed exactly with sympy: Z_μ = 2, G(−2) = 5/6, Z(s) = 2e^{−s}/s, π = Exp(1), G_s(−2) = 1 − e^{−2s}/2,
  LHS = √2(π+2)/8 = 0.908913757863…, RHS = 10/11, RHS − LHS = 1.7715e−4. Lemma M is false. VALID.
- **A6/A7: Lemma M′ is false.** m = 1 (κ = −1), K = (−∞, 5), V(x) = max(1, 1 − x), b = 0, δ = ½: LHS = 0.907515223587…,
  RHS = 10/11 = 0.909090…; failures for m ∈ {0.05, 0.25, 0.5, 1, 2, 5}, δ ∈ [0.001, 0.5], R ≥ 3, and for perturbations with
  V′(b−) > 0 (case (b) of Thm 5.1), e.g. V = 1 + 0.01x on [0, 10), b = 0.01, δ = 0.01: LHS − RHS = −5.65e−5 (also by an
  independent 2D quadrature). First-order (δ → 0) closed form for m = 1, L = ∞: E(R) − 1/R ~ (log R − γ − ½)/(2R(R+1)) > 0.
  Code: `code_audit/verify_M2.py`, `attack_M2.py`, `probe_repairs*.py`.
- A8: citation error — in the compiled [DT] (`paper/dilation-transport/main.pdf`) the naive-transfer result is
  **Proposition 8.2**; "Corollary 8.3" is the higher-dimensional corollary. Also §6(i) cites "[DT, Prop. 4.3]", which does not
  exist (Lemma 4.3 = bathtub, Proposition 4.4 = boundary gaps).
