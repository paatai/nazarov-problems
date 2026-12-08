# Paper audit 2 — `paper/hinf-large/main.tex` (Nazarov's question N140: is H^∞ large in H²?)

Auditor: PAPER AUDITOR 2 (independent; `AUDIT_paper_1.md` not read).
Version audited: `main.tex` md5 27a3b64ef478e2bf1ef8c52288ccc326 (680 lines), `main.pdf` md5 4edc9258bd2255a510e5d24b8c6a179f.
Numbering below is that of the compiled paper (Question 1.1, Thm 1.2 = main, Thm 1.3 = disc algebra, Thm 1.4 = non-uniform,
Cor 1.5, Prop 1.6 = BMOA/H^p, Prop 1.7 = lower bounds, ...).

**Status: IN PROGRESS** (verdict to be filled in at the end).

## Work log (incremental)

- Read `targets/ROLES.md` and the whole of `main.tex` (first pass, referee mode, paper only), then `STATUS.md`.
- Hygiene: md5 values in `STATUS.md` match; `pdfinfo`: Author "Curated by Paata Ivanisvili", Creator/Producer empty, 15 pages.
  Clean build in `/tmp/audit2_build` (three pdflatex passes): no warnings, no undefined references, no over/underfull boxes.
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (running heads also in this form). Acknowledgment line verbatim.
  Company/product scan of `main.tex`, `STATUS.md`, `code/`: the only hit is the mandated acknowledgment line.
- Nazarov quotations: every locator checked against `data/pdf/arch_coe.tex` (989 lines; Parts 1–5 begin at lines 27, 300,
  453, 770, 882). Lines 48–53, 58–68, 205–248 (247–248), 288–295, 303–306, 313–321, 326–334, 335–370 (353–370), 518–620,
  524–538, 621–709, 639–709, 888–897: all correct, quotations verbatim up to TeX formatting.
- [CP] (`paper/large-spaces/main.tex`): its Lemma 2.1 is Nazarov's "large ⟹ C-large" lemma; its Section 6 quotes Ball §3.4. Correct.
- Citations checked (downloads in `/tmp/audit2_cites` only): Crossref for all DOIs; zbMATH for Ki1, Na, dLKK, Bo;
  Kislyakov 1988 introduction (credits its ref. [7] = Trudy MIAN 155 (1981) 77–94 with the analytic (z^j, n ≥ 0) case);
  Pisier arXiv:math/9201228 abstract ("Bourgain's result that L_1/H^1 is of cotype 2"); Verreault arXiv v2 §5.3 (Nazarov's
  theorem; the word "Hardy" does not occur in the survey); Ball handbook (archived handall.pdf) §3.4, question quoted exactly as
  in [CP]; Ball's complex plank theorem as stated in Verreault Thm 4.1 = statement used in Prop 1.7(c).

## Independent re-derivation (first pass; all steps verified unless flagged)

- Lemma 2.1 (dual norm): annihilator of H¹₀ in L^∞ is H^∞ (test z^n; f h ∈ H¹ with mean f(0)h(0) = 0); Hahn–Banach gives
  ‖ψ‖_* = dist_{L¹}(ψ̄, H¹₀) with the max attained (norming ν_ψ). (c) dilations, (d) trivial. Correct.
- Lemma 3.1: φ(r) = r arctan r − ½log(1+r²) = ∫₀^r arctan = r²∫₀¹(1−s)/(1+r²s²)ds (checked); Φ smooth in |z|²; Hessian
  eigenvalues 1/(1+r²) and arctan(r)/r, both in [1/(1+r²), 1]; |∇Φ| = arctan|z| < π/2; Bregman two-sided bound via
  |z_s|² ≤ |z|²+|z'|²; φ(r) ≥ c₁min(r,r²). Correct.
- Lemma 4.2: strong convexity (parallelogram, λ/8), unique minimizer; first-order condition with h and ih ⟹ G+λk ⊥ K̄,
  i.e. F_λ = P₊G = G+λk ∈ H² (this, not G, is analytic for λ > 0); ‖P₋G‖₂ = λ‖k‖₂ ≤ √λ‖f‖₂. Correct.
- Lemma 4.3 (splitting): recomputed; uses only the first-order condition at f. Correct.
- Lemma 4.4 (signs), Lemma 4.5 (test against τ ∈ H^∞, ⟨τ,h⟩ = 0 for h ∈ K̄, Cauchy–Schwarz), Lemma 4.6 (outer cutoff:
  |O|²V² = min(V²,R²); ‖O−1‖² = ‖O‖² − 2O(0) + 1 ≤ 2(1−O(0)) ≤ 2∫log⁺(V/R)), Lemma 4.7 (min(x²,R²) ≤ R min(x,x²) for R ≥ 1;
  log y ≤ y/e; on {√2M > R}, M > 1), Lemma 4.8 (R = 16√2c₂/(eb²) ≥ 9.48 ≥ √2; ‖O−1‖² ≤ b²/4; ∫|τ|²(1+V²) ≤ K₀b⁻²/4):
  all correct; K₀ = 4(1+32√2c₂²/e) = 90.4547, (π/2)K₀ = 142.087.
- Thm 4.1 (λ → 0): G_i bounded by π/2, ‖P₋G_i‖ → 0, weak limit F* has |F*| ≤ π/2 and P₋F* = 0; signs may depend on i but
  only |Re⟨G_i,ψ_j⟩| is passed to the limit. Correct. Lemma 4.9 and the proofs of Thms 1.2, 1.4: correct.
- Thm 5.1 (disc algebra): monotonicity and convergence of r ↦ ‖D_rψ‖_*; weights (Σb_j² ≤ 1 via ∫₀¹s^{−2θ}ds);
  Θ continuous on the compact {±1}^J (Ψ_λ is π/2-Lipschitz, M-test); Lemma 4.8 applied at every scale k ≥ k(j);
  diagonal weak limits; H = Σ w_k D_{r_k}G_*^{(k)} converges in A; dominated convergence for ⟨H_i,ψ_j⟩. Correct.
- Prop 7.1 / Prop 1.6: Taylor remainder, Cauchy–Schwarz with ∫(1+|f−sh|²) ≤ 2; Garsia norm via the Möbius change of
  variables and orthogonality of constant / H²₀ / K̄ parts; Hollenbeck–Verbitsky ‖P₊‖_p = 1/sin(π/p); sin(π/p) ≥ 2/p. Correct.
  The "3π" of the known-in-substance route checked (doubling T, β → β/√2 in Nazarov's (3π/2)β⁻²).
- Remark 7.2: Fatou ⟹ {‖u‖_q ≤ C} closed in L²; p ≤ 9.24 ⟺ sin(π/p) ≥ 1/3 (π/arcsin(1/3) = 9.244). Correct.
- Prop 1.7: (a) Schwarz–Pick, M ≥ (1+√5)/(2√2)β⁻¹ = 1.14412β⁻¹; (b) frame identity Σu_ju_jᵀ = (n/2)I, Nazarov's sign argument,
  |u₁+u_n| = 2sin(π/2n) ≤ π/n, F = (1+iz)/√2; (c) Ball's complex plank theorem in P_k, ‖F‖_∞ ≤ √k‖F‖₂, compactness for
  infinite J. Correct.
- Remark 6.2 (L¹ reading): weak (1,1) for the projection onto frequencies ≤ 0 applied to u = ψ̄ − h; ∫₀^∞min(1,κ/s,s⁻²)ds
  = 2κ(1+log(1/κ)) for κ < 1 (checked); inversion to δ ≥ cβ/log(e/β) works (e.g. c = 0.05 in the inversion step). Complete
  proof modulo the cited classical theorem; constants not explicit (stated as absolute).
- Remark 9.2 (Szegő kernel): every inequality re-derived (|h(r)|⁻² bound via point evaluation; H ≥ 1/(πℓ);
  1−ω ≤ (1−r²)/(4rℓ) < 1/L for ε ≤ 1/10; ℓ ≤ 0.2303; ℓ^{−2/L} ≤ e² since log(1/ℓ) = L − log L ≤ L; ε ≤ b² ≤ 2ε;
  2e²π² = 145.85 < 146). Complete and correct; it limits the method (Lemma 4.5 with only I(g),I(g') ≤ ½), not the theorem,
  and the paper says so.
- Remark 9.3 (conditional β⁻²): correct as a conditional statement; clearly labelled.
- Remark 9.5 (Ball/Bourgain): real dual of Z = L¹/H¹₀ is H^∞ via Re∫Fu; z_j unit vectors with upper 2-estimate constant 1;
  scaling by 143/142.09 gives the strict inequality. Correct; the unknown general case is stated as unknown.

## Numerical spot-checks (evidence only)

Script `code_audit2/spot2.py` (single-threaded, ~13 s), output `code_audit2/spot2_output.txt`: **35/35 checks pass**.
- Constants: c₁ = 0.438824573, c₂ = 1.139407478, K₀ = 90.45470161, (π/2)K₀ = 142.0859130 (< 143; K₀ < 91 as in the
  abstract); 16√2c₂/e = 9.4846; (1+√5)/(2√2) = 1.1441228; 2e²π² = 145.854; π/arcsin(1/3) = 9.244.
- Lemma 3.1 on random points (gradient by finite differences, Hessian bounds by second differences, Bregman two-sided bound,
  φ ≥ c₁min(r,r²), the three formulas for φ by adaptive quadrature, rel. error 3e−16); Lemma 4.7 scalar inequalities.
- Lemma 2.1(a): discrete primal min_h ‖ψ̄ − h‖₁ versus dual max Re⟨τ,ψ⟩ over polynomials with |τ| ≤ 1 (cvxpy), relative
  gaps 3e−6 to 1.5e−3; r ↦ ‖D_rψ‖_* nondecreasing on one example.
- Pipeline at λ ∈ {10⁻¹,10⁻²,10⁻³}, M = 512 grid, n = 5, three systems normalized to satisfy (B_ℝ) with constant exactly 1
  (one with nearly parallel functions), all sign patterns: first-order residual ≤ 9e−9; ‖P₋G‖/(√λ‖f‖) ≤ 0.021; splitting
  identity error ≤ 8e−12; Lemma 4.5 with the discrete norming polynomial holds (min ratio 1.63); key estimate with b replaced by
  an UPPER bound for ‖ψ‖_* (conservative) holds with min ratio 131; coefficient bound of Thm 4.1 at fixed λ, conservative,
  min ratio 155.
- Remark 9.2: exact Toeplitz least-squares value Q_N (N = 400) agrees with (1+2H²)^{−ω} to 4e−4–1.5e−3 and stays below it;
  both claimed bounds hold for ε ∈ {0.1, 0.05, 0.02}; 1 − ω < 1/L.
- Prop 1.7: Schwarz–Pick on random self-maps; the 2-function example is sharp (F = M(a+z)/(1+az), a = (√5−1)/2);
  (b) exact min|x| over |x·u_j| ≥ 2^{−1/2} versus √2n/π for n ≤ 50 (always above, asymptotically equal).
- Remark 6.2: ∫₀^∞min(1,κ/s,s⁻²)ds = 2κ(1+log(1/κ)); inversion κ ≥ 0.05β/log(e/β) on β ∈ [10⁻¹²,1].
