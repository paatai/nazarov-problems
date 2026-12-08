# Paper audit 2 — `paper/hinf-large/main.tex` (Nazarov's question N140: is H^∞ large in H²?)

Auditor: PAPER AUDITOR 2 (independent; `AUDIT_paper_1.md` not read).
Version audited: `main.tex` md5 27a3b64ef478e2bf1ef8c52288ccc326 (680 lines), `main.pdf` md5 4edc9258bd2255a510e5d24b8c6a179f.
Numbering below is that of the compiled paper (Question 1.1, Thm 1.2 = main, Thm 1.3 = disc algebra, Thm 1.4 = non-uniform,
Cor 1.5, Prop 1.6 = BMOA/H^p, Prop 1.7 = lower bounds, ...).

**Status: PASS WITH FIXES.** No mathematical gap. Everything is proved: Theorems 1.2, 1.3 (= 5.1) and 1.4 (= 4.1 + Lemma 4.9),
Corollary 1.5, Propositions 1.6, 1.7 and 7.1, and Remarks 6.2, 9.2, 9.3 (as conditional) and 9.5. I re-derived every step from
the paper plus the cited sources. All of these proofs establish the real-part form |Re⟨F,ψ_j⟩| ≥ …. The scope is right:
N140 is SOLVED with a uniform constant below 143β⁻⁴, and the sharp exponent is open. The required fixes are wording or
bibliographic. One overclaim must go: the unproved constants 77.47 / 121.7β⁻⁴ of Remark 4.11 are stated as a result.
The rest: one conjugation slip, two λ = 0 wordings, four missing identifiers, and one sentence on the real-part form.

## Required fixes

Line numbers refer to `main.tex` (md5 27a3b64e…). LaTeX is given exactly as it should appear. I applied all required fixes
(M1, S1–S4, C1–C4, P1) to a copy in `/tmp/audit2_fixbuild`, not to the paper. Each search string occurs exactly once, and the
patched copy builds cleanly: 3 pdflatex passes, no warnings, still 15 pages.

### Mathematical

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| M1 | Remark 6.2, l. 513: `since $\nst\psi=0$ would force $\hat\psi(n)=\ip{z^n}\psi=0$ for all $n$.` | Conjugation slip: with ⟨u,v⟩ = ∫u v̄ dm one has ⟨z^n,ψ⟩ = \overline{ψ̂(n)}, and only n ≥ 0 makes sense (z^n ∈ H^∞). Harmless for the argument. | `since $\nst\psi=0$ would force $\overline{\hat\psi(n)}=\ip{z^n}\psi=0$ for all $n\ge0$, that is, $\psi=0$.` |

No other mathematical error was found (see Details).

### Scope

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| S1 | Remark 4.11, l. 440, the two sentences `This variant gives the constant $K=\ldots\approx77.47$ … We do not include the details, and we do not use these constants.` | States as a result ("This variant gives") constants that are not proved in the paper. They come from the blind reconstruction, which was not audited. Must be worded as unproved, or removed. | Replace the two sentences by: `An argument along these lines, which we have not verified in full and do not include, would give the constant $K=16(1+8c_2^2/e)/(1-\tan^2(e/(32c_2^2)))\approx77.47$ in place of $K_0$ in Theorem~\ref{thm:nonuniform}, and hence the bound $\frac\pi2K\beta^{-4}\approx121.7\,\beta^{-4}$ in Theorems~\ref{thm:main} and~\ref{thm:disc}. These constants are not claimed in this paper and are not used.` (Alternative: delete the two sentences and the Appendix paragraph of S2.) |
| S2 | Appendix A, l. 635: `\emph{The variant of Remark~\ref{rem:constant}.} An implementation of the variant gave` | Consistency with S1. | `\emph{The variant of Remark~\ref{rem:constant}.} An implementation of the variant, which is not proved in this paper, gave` |
| S3 | Abstract, l. 44: `but to their best anti-analytic corrections, so that the gradient becomes analytic in the limit and stays bounded,` | "Best anti-analytic corrections" presupposes minimizers at λ = 0. Remark 4.10 says their existence is unknown, so the phrase contradicts the λ = 0 fix. | `but to their corrections by anti-analytic functions obtained from a regularized partial minimization, so that the gradient stays bounded and becomes analytic in the limit as the regularization is removed,` |
| S4 | Appendix A, l. 627: `\emph{Pipeline at $\lambda=0$.} In finite dimensions the infimum over the anti-analytic part is attained, so the gradient at the maximizing signs is analytic.` | Reads like a λ = 0 analyticity claim. It is true only in the discrete model. | `\emph{Pipeline at $\lambda=0$ (discrete model only).} In the discrete model the infimum over the discrete anti-analytic part is attained, so the discrete gradient at the maximizing signs has no negative discrete frequencies; this says nothing about the case $\lambda=0$ of the paper (Remark~\ref{rem:lambda0}).` |

### Citation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| C1 | [dLKK], l. 658 | No identifier. | `K.~de~Leeuw, Y.~Katznelson and J.-P.~Kahane, \emph{Sur les coefficients de Fourier des fonctions continues}, C. R. Acad. Sci. Paris S\'er. A-B \textbf{285} (1977), no.~16, A1001--A1003; Zbl 0372.42004.` |
| C2 | [Ki2], l. 670 | No identifier (DOI exists; Crossref and the journal page checked). | `S.~V.~Kislyakov, \emph{Fourier coefficients of continuous functions and a class of multipliers}, Ann. Inst. Fourier (Grenoble) \textbf{38} (1988), no.~2, 147--183, \href{https://doi.org/10.5802/aif.1138}{doi:10.5802/aif.1138}.` |
| C3 | [Na], l. 673 | No identifier. | Replace `407--419. Quoted from` by `407--419; Zbl 0908.42002. Quoted from` |
| C4 | [Ba2], l. 646 | No identifier (DOI exists; Crossref: pp. 161–194). | Replace `Amsterdam, 2001, 161--194.` by `Amsterdam, 2001, 161--194, \href{https://doi.org/10.1016/S1874-5849(01)80006-1}{doi:10.1016/S1874-5849(01)80006-1}.` |

All other bibliographic data are correct: Ba1, Bg, Bo, Ga, HV and Ve against Crossref; Ki1 against zbMATH (Zbl 0506.42006);
CP against the companion file. Every cited statement was found in its source (see Details).

### Presentation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| P1 | §1.3, after l. 125 (`Theorem~\ref{thm:main} follows from Theorem~\ref{thm:nonuniform} by multiplying $F$ by $K_0\beta^{-4}$.`) | Theorems 1.2–1.4 are stated with \|⟨F,ψ_j⟩\|, but the proofs give \|Re⟨F,ψ_j⟩\|. Only Thms 4.1, 5.1 and Lemma 4.9 state that form. Remark 9.5 uses "Theorem 1.2 … in the form with \|Re⟨F,ψ_j⟩\|", which so far appears only inside a proof (l. 432). | Insert after that sentence: `The proofs give Theorems~\ref{thm:main}--\ref{thm:nonuniform} in a stronger real-part form, with $|\Re\ip F{\psi_j}|$ in place of $|\ip F{\psi_j}|$ (Theorems~\ref{thm:finite} and~\ref{thm:disc2}); this form is used in Remark~\ref{rem:ball}.` |

### `STATUS.md` (after the fixes)
- Table row "Thm. 1.4": the paper states \|⟨F,ψ_j⟩\|, not \|Re⟨F,ψ_j⟩\|. Write "\|⟨F,ψ_j⟩\| ≥ a_j‖ψ_j‖_*⁴/K₀ (real-part form proved; see the
  sentence after Thm 1.4)".
- Row "Remark 4.11": "worded as unproved (fix S1)" instead of "mentioned without proof … as permitted".
- Recompute the md5 values after the edits.

## Recommended (optional) improvements
- O1. (A3), l. 93: append `The condition $\int_\T|\psi_j|\,dm\ge\beta$ that Nazarov writes for $U(\T)$ in the quoted passage is weaker than $(N_\beta)$ for $H^\infty$; it also implies largeness, with a logarithmic loss (Remark~\ref{rem:L1}).` This points to the second reading of the question right where the interpretations are fixed.
- O2. "What does not work" (3), l. 167: the claims "neither the metric projection … nor the gradient of a convex functional
  (its derivative is not self-adjoint)" are asserted without proof. They are true numerically: my
  `code_audit2/analytic_truncation.py` finds 30–50% asymmetry of Re⟨T′h,k⟩ against discretization leakage 1e−4. Since this is
  a heuristic section, either add "in general" plus a one-line example, or say "we checked numerically that its derivative is not
  self-adjoint".
- O3. Remark 2.3: the necessity of inf_j‖ψ_j‖_* > 0 has a two-line direct proof, so it need not rely on (A4) and the
  unpublished [CP]. Choose ‖ψ_{j_m}‖_* ≤ 4^{−m} and a_{j_m} ∝ 2^{−m}; then ‖F‖_∞ ≥ a_{j_m}/‖ψ_{j_m}‖_* → ∞.
- O4. Prop 1.7(a) proof, l. 561: delete "The value $1.14412\ldots$ is computed in \texttt{code/constants.py}." The value
  (1+√5)/(2√2) is elementary, and a paper should not point to a local script.
- O5. Remark 6.2, l. 513: after "Kolmogorov's weak-type estimate for the conjugate function \cite[Ch.~III]{Ga}" add "(the
  projection equals $\frac12(u-i\tilde u+\hat u(0))$)".
- O6. Appendix A, l. 631: "the classical formula for the weighted infimum gives Q = (1+2H²)^{−ω}". Note that the argument of
  Remark 9.2 gives equality here: 1+V² is bounded above and below, so τ = (normalized kernel at r)/h is admissible.
- O7. §1.6, l. 170: "applied to the real and imaginary parts" → "applied to the real system $(\sqrt2\,\Re\psi_j,\sqrt2\,\Im\psi_j)$
  on $\T\times\{1,2\}$". This is what yields 3π.
- O8. [Bo]: add "Zbl 0574.46039"; [Bg]: add "no.~6".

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
- "What does not work" (3): `code_audit2/analytic_truncation.py` (output `analytic_truncation_output.txt`). The derivative of
  f ↦ fO_f is clearly not symmetric for Re⟨·,·⟩ on H² (see O2).
- Appendix A numbers re-traced to their sources: constructor §6.1 table (9.4e−12, 1.7e−8, 0.85–1.06, 2.67); hostile audit
  §5.1–5.2 (1.6e−8, 2.6e−4, 0.98–1.40, 1.0e−9, 153–11,220, 1.22, max|g| ≤ 5.9, 1.25–1.27, agreement < 5e−3);
  `code/constants_output.txt` (ratio 0.0115–0.0483); constructor §6.3 (‖g‖₂ ≤ 0.83, max|g| 7.8–26); blind §5 (1.44, 92).
  All match.

## Details

### Real-part form (what is proved versus what is stated)
- Stated with |Re⟨F,ψ_j⟩|: Thm 4.1, Lemma 4.9 and Thm 5.1. Their proofs give exactly this. The sign inequality
  ε̄_j Re⟨F_λ,ψ_j⟩ ≥ a_jb_j⁴/K₀ passes to |Re⟨·,·⟩| in the weak limit (signs may change with λ_i). In Thm 5.1 the bound
  is ε̄_j Re⟨H_λ,ψ_j⟩ ≥ (1−2θ)^{1/2}(1−η)⁴β⁴a_j/K₀.
- Stated with |⟨F,ψ_j⟩|: Thms 1.2, 1.3 and 1.4. They follow from the real-part forms since |Re w| ≤ |w|. For 1.2 and 1.4 the
  proof paragraph (l. 432) says "even with |Re⟨F,ψ_j⟩|", and 1.3 follows from Thm 5.1.
- Hence the real-part form is proved for all three theorems. Fix P1 states it where Remark 9.5 needs it.
- The definition of C_*(β) uses the conclusion of Thm 1.2 (modulus form). Prop 1.7(a) bounds the modulus form from below,
  so it also bounds the real-part form. Consistent either way.

### Faithfulness to Nazarov's question
- The quotations (definition, a priori assumption with real c_j, trivial necessary condition ‖ψ_j‖_{X*} ≥ β, Part 5 question)
  are verbatim. The locators are exact (see Work log). They match `NOTE.md` §1.
- Question 1.1 is Nazarov's question with X = H^∞, H = H², under the "same a priori assumption" (real Bessel) and the trivial
  necessary condition (N_β).
- (A1)–(A7) coincide with `NOTE.md` §2 (A1)–(A7), and each is justified in the paper:
  - (A1): the complex Bessel inequality ⟹ (B_ℝ) ⟹ complex with √2.
  - (A2): the bilinear pairing is F(0)ψ_j(0).
  - (A3): Lemma 2.1.
  - (A4): Nazarov l. 58–68 (his series from k = 0 gives Σa_j² ≤ 4, not ≤ 1, a harmless slip that [CP] Lemma 2.1 corrects).
  - (A5)–(A7): elementary.
- The L¹ reading ∫|ψ_j| ≥ β, which Nazarov writes for U(𝕋) in the same sentence, is also answered YES (Remark 6.2, log loss).
  Optional O1 points to it from (A3).
- The paper's answer covers both readings, finite and infinite J, and orthonormal systems as a special case. Nazarov's U(𝕋)
  question is explicitly not addressed.

### Items beyond the verified list (flagged in `STATUS.md`)
| Item | Verdict |
|---|---|
| Remark 9.2 (Szegő-kernel limitation) | Fully proved; I re-derived every inequality. It is correctly presented as a limitation of the test-function estimate with only I(g), I(g′) ≤ ½. The paper says it does not know whether such V occur for minimizers. The numerical 1.25b⁴log²(1/b) is labelled numerical. |
| Remark 9.5 (Ball / Bourgain) | Fully proved for unit vectors whose upper 2-estimate comes from (B_ℝ). Bourgain's cotype 2 is background only, correctly attributed (Pisier's abstract credits it to Bourgain). Ball's §3.4 question is quoted correctly via [CP]. The general case of Ball's question for Z is stated as unknown. It uses the real-part form; see P1. |
| Remark 6.2 (L¹ reading) | Fully proved modulo Kolmogorov's theorem [Ga, Ch. III] (cited correctly; Garnett Ch. III = "Conjugate Functions"). Constants are absolute but not explicit, as stated. M1 fixes a conjugation slip. |
| Corollary 1.5 | Fully proved. "If" by Thms 1.2–1.3; "only if" by Remark 2.3 via C-largeness (Nazarov; [CP] Lemma 2.1). O3 offers a self-contained alternative. |
| Remark 6.1(a) (bounded / inner systems) | Correct and elementary (test with ψ/‖ψ‖_∞; for inner ψ, ‖ψ‖_* = 1). |
| Real-part strengthening | Proved (see above). |
| Remark 4.11 (77.47, 121.7β⁻⁴) | Not proved in the paper, yet worded as a result. **Fix S1 (required).** The formula Φ*(w) = −log cos\|w\| for \|w\| < π/2 is correct (φ*′ = tan), and the arithmetic K ≈ 77.465, (π/2)K ≈ 121.68 is right. |
| "What does not work" (2) | Heuristic, worded as "we did not find…". Acceptable. |
| "What does not work" (3) | Two unproved assertions in a heuristic section, true numerically. Optional O2. |

### λ = 0
- No statement of the paper's mathematics claims a minimizer or analyticity at λ = 0. Lemma 4.2, the paragraph after it,
  Thm 4.1, Step 3 of Thm 5.1, Remark 9.3 ("every λ ∈ (0,1]") and Remark 9.4 ("in the limit") all work with λ > 0.
  Remark 4.10 says explicitly "We neither claim nor use this".
- Two wordings still suggest otherwise: the abstract's "best anti-analytic corrections" and the Appendix "Pipeline at λ = 0"
  sentence. Fixes S3 and S4.

### Exponent 2, H^p, scope
- The exponent-2 reading is withdrawn. The stress test is not reported. Remark 9.2 proves the b⁴log² limitation. Problem 9.1
  asks the question. Remark 9.3 is explicitly conditional ("We do not know whether such an S exists").
- H^p: ‖F‖_{H^p} ≤ πβ⁻²/sin(π/p) ≤ (p/2)πβ⁻². The p-dependence is explicit. Remark 7.2 proves that a p-uniform bound would
  give an H^∞ bound and disclaims 3πβ⁻². The threshold p ≤ 9.24 is correct.
- Scope: the abstract, §1.3 "Scope" and §9 say SOLVED (YES, uniform constant (π/2)K₀β⁻⁴ < 143β⁻⁴) and that the order of
  C_*(β) is open between β⁻¹ and β⁻⁴ (1.144β⁻¹ < C_*(β) < 143β⁻⁴). This is correct and not overclaimed.

### Citations (cited statements)
| Ref. | Statement used | Check |
|---|---|---|
| Na | quotations, theorem (3π/2)^{1−2/p}β⁻², Remark 1, C(T) argument, Bang functional property | verbatim in `arch_coe.tex` at the stated lines |
| Ki1 | the disc-algebra version for ψ_j = z^j (credited) | Kislyakov 1988 introduction: "It was proved in [7] … if a_n = 0 for n < 0 then the function f … can be chosen in such a way that its Fourier coefficients corresponding to the negative integers vanish"; [7] = Trudy MIAN 155 (1981) 77–94; Zbl 0506.42006 |
| Ki2 | "see also" | abstract: massive sets for C(T) with spectrum in E |
| dLKK | continuous majorant theorem | Kislyakov 1988 intro; zbMATH Zbl 0372.42004 |
| Ga | Ch. II outer functions, Ch. III Kolmogorov, Ch. IV duality, Ch. VI Garsia norm/BMO | chapter titles via Crossref chapter DOIs (II "H^p Spaces", III "Conjugate Functions", IV "Some Extremal Problems", VI "Bounded Mean Oscillation") |
| HV | ‖P₊‖_{L^p→L^p} = 1/sin(π/p) | zbMATH review Zbl 0963.42006: "This implies ‖P₊‖ = c_p (1 < p < ∞)", c_p = 1/sin(π/p); data via Crossref |
| Ba1 | complex plank theorem (finitely many unit vectors, Σt_j² = 1) | identical statement in Verreault Thm 4.1 attributed to Ba1 |
| Ba2 | §3.4 question, "Spaces of cotype 2" | archived handall.pdf §3.4 |
| Bo | L¹/H¹₀ has cotype 2 | Pisier arXiv:math/9201228 abstract ("Bourgain's result that L_1/H^1 is of cotype 2"); the zbMATH review of Bo mentions cotype |
| Ve | §5.3 presents Nazarov's theorem, no Hardy spaces | arXiv v2: §5.3 "Applications in harmonic analysis", Theorem 5.8 = Nazarov; "Hardy" absent from the whole survey |
| Bg | plank problem | Crossref |
| CP | Lemma 2.1, Section 6 | companion file |

### Comparison with the verified scope (read after the above)
- The coordinator's verdict in `targets/hinf-large/AUDIT.md` covers the following, all verified by the hostile audit and the
  blind reconstruction:
  - H^∞ large with C(β) < 143β⁻⁴;
  - the disc algebra, for any C > 142.1β⁻⁴;
  - the non-uniform version;
  - BMOA with πβ⁻² and H^p with p-dependent constants;
  - C(β) ≥ 1.144/β.
- Each of these is in the paper with the same constants. Prop 1.7(b),(c) correspond to blind H5.
- Hostile fixes F1–F6 are all applied:
  - F1 (λ = 0): Remark 4.10, up to S3/S4;
  - F2: Remark 9.2, stress test omitted;
  - F3: [Ki1] with Zbl 0506.42006;
  - F4: BMOA presented as weaker;
  - F5: Cor 1.5, Remark 6.2;
  - F6: §1.6 novelty wording.
- Nothing in the paper goes beyond the verified scope except the items in the table above. Each of those is proved, or
  labelled, or (Remark 4.11) needs fix S1.
- The coordinator's verdict quotes "(blind: 121.7β⁻⁴)". That constant comes from a reconstruction that was not
  hostile-audited, and the paper contains no proof of it. Hence S1.

### Hygiene
- Author line exactly "Curated by Paata Ivanisvili" (`\NoCaseChange`; running heads too); PDF Author identical; Creator and
  Producer empty.
- Acknowledgment exactly "This work was done with Grok Bot and Cursor agents." Apart from this mandated line there are no
  company or AI-lab names in `main.tex`, `STATUS.md` or `code/`.
- Clean build in a `/tmp` copy: 3 passes, 0 warnings, 15 pages.
- `STATUS.md` md5 values match the audited files. They must be recomputed after the fixes.
- Third-party downloads are only in `/tmp/audit2_cites`. `code_audit2/` is 4 small files, under 40 KB.

## Re-review of revision 1

**Verdict: PASS.** No required fix remains.

- **Version re-reviewed:** `main.tex` md5 35372423875ff14f355fbd6e0308062b (679 lines); `main.pdf` md5
  8abef5bca30b4ecd47936b904e8122f9 (15 pp.).
- **Method:**
  - I took the audited version (md5 27a3b64e…) from commit 0240282 with a read-only `git show`.
  - I diffed it word by word against revision 1 and checked every changed passage, both in the source and in a fresh
    `/tmp` build.
  - I read `REVISIONS.md`, `STATUS.md` and the revised paper. I did not read `AUDIT_paper_1.md`.

### My required fixes

| Item | Location in revision 1 | Result |
|---|---|---|
| M1 | Remark 6.2 | Applied verbatim: the conjugation bar, "for all $n\ge0$, that is, $\psi=0$". |
| S1 | Remark 4.11 | Applied as a merged text (see below). 77.47 and 121.7β⁻⁴ are worded as unproved. |
| S2 | Appendix A, "The variant of Remark 4.11" | Applied verbatim: "An implementation of the variant, which is not proved in this paper, gave …". |
| S3 | Abstract | Applied verbatim. The abstract no longer speaks of "best" corrections, so no λ = 0 minimizer is presupposed. |
| S4 | Appendix A, "Pipeline at λ = 0 (discrete model only)" | Applied verbatim. The pointer goes to Remark 4.10, the λ = 0 remark. |
| C1–C4 | [dLKK], [Ki2], [Na], [Ba2] | All applied: Zbl 0372.42004, doi:10.5802/aif.1138, Zbl 0908.42002 and doi:10.1016/S1874-5849(01)80006-1. These are the identifiers I verified. |
| P1 | §1.3, after Theorem 1.4 | Applied verbatim. In the PDF it reads "Theorems 1.2–1.4 … (Theorems 4.1 and 5.1); … Remark 9.5". The next sentence, "Together with the necessity of $(N_\beta)$, Theorems 1.2 and 1.3 give a characterization", is correct. |
| STATUS.md | Rows "Thm. 1.4" and "Remark 4.11" | Both read as required. |

Remark 4.11 now says:
- "An independent argument, not reproduced here, gives a smaller constant. … That argument gives the constant
  $K\approx77.47$ … $\approx121.7\,\beta^{-4}$ in Theorem 1.2 and every $C>\frac\pi2K\beta^{-4}$ in Theorem 1.3."
- It then says: "Since the argument is not reproduced and we have not verified it in full, these constants are not claimed
  in this paper, and nothing in the paper depends on them."

This meets the requirement that the constants be worded as unproved. No theorem uses them, and the Appendix calls the
variant "not proved in this paper".

Optional polish, not required: replace both occurrences of "gives" in the first two sentences by "would give", so that
the first two sentences do not assert what the last sentence disclaims.

### Other changes

All are correct and introduce no error.

- **Proposition 1.7(b), restricted to $n\ge2$** in the statement, with "(for $n=1$ it is obvious)" deleted from the proof.
  - The restriction is needed. For $n=1$, $\alpha_1=\pi$ and $\psi_1=-\sqrt2$, so $\|\psi_1\|_2=\sqrt2>1$ and $(B_\R)$ fails.
  - For $n\ge2$ the frame identity $\sum_ju_ju_j^{\mathsf T}=\frac n2I$ holds. The rest of the proof is unchanged.
  - My first pass accepted the false parenthetical; this fix corrects a slip I missed.
- **(4.2), restricted to $a_jb_j>0$**, with the case $a_jb_j=0$ handled by the trivial bound $|\Re\ip{F_\lambda}{\psi_j}|\ge0$.
  - The old claim that (4.2) "is trivial if $a_jb_j=0$" was inaccurate when $a_j=0<b_j$. In that case $f_\eps$ does not
    depend on $\eps_j$, so the sign $\bar\eps_j$ is arbitrary.
  - The conclusion of Theorem 4.1 was never affected. The revised proof is complete: (4.2) covers $a_jb_j>0$, the trivial
    bound covers $a_jb_j=0$, and both pass to the weak limit. I also missed this in my first pass.
- **Corollary 1.5, with $J$ countable.** The restriction is needed. For uncountable $J$ no admissible sequence $(a_j)$
  exists, so largeness holds vacuously and the "only if" fails, for example for $\psi_j=0$.
- **§1.5, items (2) and (3).**
  - Item (2): the Lagrange multiplier is now labelled "formally", and the estimates are labelled "the estimates we tried,
    which are not included here".
  - Item (3): the non-self-adjointness is labelled as a numerical check, not reproduced. My own check
    (`code_audit2/analytic_truncation.py`) agrees, with an asymmetry of 30–50%.
  - The added mathematical statement is correct. For a closed convex set $B$, $\frac12\|f\|^2-\frac12\operatorname{dist}(f,B)^2=\sup_{g\in B}(\Re\ip fg-\frac12\|g\|^2)$
    is convex with gradient $P_Bf$.
  - The deduction is also correct. A map with a non-self-adjoint derivative at a point of differentiability is not a
    gradient, and the metric projection is a Lipschitz gradient.
- **Presentation and bibliography items.** All are correct:
  - the definition of $U(\T)$, which matches Nazarov's lines 714–718 and 89–92;
  - §1.4, with the cutoff choice pointing to Remark 9.2;
  - §1.6, the doubled real system;
  - §6, where $2\nst{\psi_j}^3/(\pi K_0)$ is the correct ratio;
  - Remark 7.2, where $\pi/\arcsin(1/3)=9.2444$ is the same threshold;
  - the renaming $b_j\to\tilde a_j$ in Theorem 5.1, which is complete: no `b_j` is left in §5, and the eight lines that
    use $\tilde a_j$ are consistent;
  - Remark 9.5, which points to Section 4;
  - the deleted pointer to the code in Prop. 1.7(a);
  - [Bg] no. 6 and [Bo] Zbl 0574.46039.

### No other changes

The diff contains only the passages listed in `REVISIONS.md`. Theorems 1.2, 1.3, 1.4, 4.1 and 5.1, Propositions 1.6, 7.1,
1.7(a) and 1.7(c), all lemmas, and all constants are unchanged: $K_0$, $<143\beta^{-4}$, $\pi/2$, $1/91$, $\pi\beta^{-2}$,
$1.144\beta^{-1}$, (9.1), 146, 73 and the 3π comparison.

### Build and hygiene

- **Build:** a fresh `/tmp` copy of `main.tex` (`/tmp/audit2r1_c4ab/build`), four pdflatex passes. The log has no warnings,
  no undefined references or citations, and no over- or underfull boxes. The PDF has 15 pages, and its text is identical
  to the repository `main.pdf` (pdftotext diff).
- **Author:** the author line and the PDF Author field are "Curated by Paata Ivanisvili"; Creator and Producer are empty.
- **Acknowledgment:** exactly "This work was done with Grok Bot and Cursor agents.", and it is the only such name in
  `main.tex`, `STATUS.md` and `REVISIONS.md`.
- **md5:** the values in `STATUS.md` (35372423…, 8abef5bc…) match the files.

## Confirmation of revision 2

**Verdict: PASS.**

- **Diff:** `git diff 55bfce5 -- paper/hinf-large/main.tex` shows 2 insertions and 1 deletion. Commit 55bfce5 holds revision 1,
  md5 35372423…. These are the only changes:
  - Remark 4.11: "gives" → "would give", twice, in "would give a smaller constant" and "That argument would give the
    constant". This is my optional polish from the re-review. The disclaimer sentence and the constants are unchanged.
  - Proof of Proposition 1.7: one blank line between parts (a) and (b), a paragraph break with no text change.
- **Build:** a fresh `/tmp` copy (`/tmp/audit2r2_c4ab`), four pdflatex passes. The log has no warnings, no undefined
  references and no over- or underfull boxes; the only grep hit is the package-info line of `infwarerr`. The PDF has 15
  pages, its text is identical to the repository `main.pdf`, the PDF Author is "Curated by Paata Ivanisvili", and the
  acknowledgment line is unchanged.
- **md5:** the revision-2 values in `STATUS.md` and `REVISIONS.md`, `main.tex` df07c301bc917646a219f4cb878d718e (680 lines)
  and `main.pdf` 7eb603f0c08e91eb52ebacb10092415d, match the files.
