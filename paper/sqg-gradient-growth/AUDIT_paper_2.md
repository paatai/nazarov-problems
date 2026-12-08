# AUDIT_paper_2 — paper/sqg-gradient-growth (independent paper audit 2 of 2)

STATUS: COMPLETE (started 2026-12-07 23:23 UTC; finished 2026-12-08 00:21 UTC).
Audited version: `main.tex` md5 c5b944eee0203f953c19267737d83d73 (699 lines), `main.pdf` md5 10444337a0450e98798eaaa8461a8941
(15 pp.); both unchanged during the audit.

VERDICT: PASS WITH MINOR REVISIONS (required changes R1–R7 below; optional O1–O10).

Read: `targets/ROLES.md`; `main.tex` (complete, twice); `STATUS.md`; in `targets/sqg-gradient-growth/`: `AUDIT.md`, `NOTE.md`,
`constructor_A.md` (§§0–2, 6, 7), `audit_hostile.md` (complete), `blind_reconstruction.md` (§§0, 1, 4–6). `AUDIT_paper_1.md` not read.
Third-party sources were downloaded to `/tmp/sqgaud2/` only (arXiv TeX of 2305.09582v3, 1110.0179, 2112.06416, 2512.08816,
2107.07739, 2107.07463, 1903.07485, 1106.4591, math/0103040; the journal PDF of Wu 1997 from the Indiana Univ. Math. J. site;
DOI metadata of all journal references). The KNV source and PDF text were read in the git-ignored `data/` folder.
Scratch code and outputs: `code_audit2/` (one script and six short text outputs, about 4 KB in total).

## Duty 1. Statements and proofs (line by line)

Nothing in the paper exceeds the verified list in `targets/sqg-gradient-growth/AUDIT.md` except the 11 items of `STATUS.md`
(Duty 2), Remark 5.3 included. Verdicts:

| Statement | Verdict | Notes |
|---|---|---|
| (G1)–(G4), conventions θ ↦ −θ | VALID | scaling, constants, rescaling all checked |
| Thm 2.1, Thm 2.2 | VALID as citations | Thm 2.2: see R2 (what Wu 1997 Prop. 2.1 contains) |
| Lemma 2.3 | VALID | bounds (2.3) re-derived: ½‖∇²f‖ + 2‖f‖; ρ‖∇²f‖ + ‖f‖/ρ + 2‖f‖/ρ; \|∂_jK_i\| ≤ 2\|z\|⁻³ (the four derivatives listed are correct); ρ-independence; λ(ξ) = \|ξ\|; symbol of ∂_ju_i is −ξ_jξ^⊥_i/\|ξ\|; p.v. sign checked (see Duty 3, Stein) |
| Lemma 2.4 (Danskin, Dini) | VALID | |
| Lemma 2.5 | VALID | ℝ² localisation via compactness in C_0; argument with τ correct |
| Lemma 2.6 | VALID | |
| Lemma 3.1, Prop. 3.2, Thm A (𝕋²) | VALID | f = ¼ + s − ½s², h(s) = (1+s)(1−s)³, Λ∇φ = (4/3)∇φ, F″ = ¼ on Q; rates ±M/8 − 4/3 |
| Remark 3.3 | VALID | (c): ∇u[φ](ξ,ξ) = −Λf(ξ)(0 1; 1 0), dissipative term (Λf)′(ξ)/f′(ξ); M₁(sin x + ¼cos 2x) = 32/3 re-derived |
| Prop. 3.4 (Thm A(ii)), Remark 3.5 | VALID | 4M/R per entry ⇒ 8M/R; \|Λ∂_kh(x̄)\| ≤ 6M/R²; 6√2M/(γR²) = 16/(√3R²) |
| Lemmas 4.1, 4.2, Prop. 4.3, Thm B | VALID | 2/(3ℓ)·2π, 11/96 + 27/96 = 19/48, optimal ℓ = 19m/(4πA), value 4πA³/(57m); strain bound 3(2π)^{−1/3}(mD)^{1/3}; m_* = 0.11224. Typo in the proof of Lemma 4.1: R1 |
| Remark 4.4 | VALID | |
| Lemma 5.1 | VALID | |
| Lemma 5.2 | VALID | difference equation, ‖W‖ ≤ ‖w‖, ‖ΛΘ‖ = ‖∇Θ‖, y = (‖w‖² + η²)^{1/2}, Gronwall |
| Remark 5.3 (new) | VALID | see below |
| Lemma 5.4 | VALID | ∫χ₀ = 1, ‖∂_eχ₀‖² = ½·12/π = 6/π, min of rH + κ₀δr⁻² is (3/2)r_δH |
| Thm C | VALID | see below; edge case S = 0: O4 |
| Cor. 5.5, Remark 5.6 | VALID | |
| Thm 6.1 (quoted) | quoted verbatim from v3 | see Duty 3 |
| Hyp. 6.2, Lemma 6.3, Thm D | VALID, conditional on Thm 6.1 | see below; conditional label: R3, R4 |
| Remark 6.4 | no claim; sources described correctly | |
| Cor. E | VALID | see below; the sentence after it: R5 |
| Remark 6.5 | VALID | |
| §7 | evidence only; one sentence incorrect as written: R6 | |
| Problems 8.1–8.4, discussion after 8.1 | VALID (elementary consequences) | |
| Remark 8.5 | identity VALID; passive-scalar bound VALID after R7 | |

**Theorem C.** (i) Rescaling: θ(x,t) = MΘ^ε(x,Mt) with ε = 1/M solves (1.1) with datum MΘ(0) (Lemma 5.1); ratio identity
‖∇θ(S/M)‖_∞/‖∇θ_0‖_∞ = ‖∇Θ^ε(S)‖_∞/a. (ii) L² convergence: Lemma 5.2 at s = S gives ‖Θ^ε(S) − Θ(S)‖ ≤ δ := εSPe^L; both solutions are
in C¹([0,S];H^r) for all r (Thm 2.1 with Lemma 5.1; Thm 2.2 and the remark after it), so d‖w‖²/ds exists. (iii) H > 0 and Γ ≤ 2πH:
each ∂_jΘ(S) has mean zero, vanishes somewhere, every point is within torus distance π√2, so |∂_jΘ| ≤ π√2H and |∇Θ| ≤ 2πH; with
Γ ≥ 2Ka > 0 this gives H > 0. (iv) M ≥ M_K ⇔ C₀δH² ≤ (Ka)³; then r_δ³ = 2κ₀δ/H ≤ 2κ₀(Ka)³/(C₀H³) = (8/27)(Ka/H)³, so
r_δ ≤ (2/3)Ka/H ≤ Γ/(3H) ≤ 2π/3 ≤ π, as Lemma 5.4 requires (a disc of radius ≤ π embeds in (ℝ/2πℤ)²). (v) Lemma 5.4 with h = Θ(S),
h̃ = Θ^ε(S): ‖∇Θ^ε(S)‖_∞ ≥ Γ − (C₀δH²)^{1/3} ≥ 2Ka − Ka. (vi) Constant: C₀ = (27/4)κ₀ = (27/4)√(6/π) = 9.32835; the factor
(Ka)⁻³ = K⁻³‖∇Θ_0‖_∞⁻³ comes exactly from (iv). The blind's constant 64/√π = 36.108 is larger, so the blind's statement is implied.

**Remark 5.3 (new; verified completely).** ‖∇Θ(τ)‖ ≤ (area 4π²)^{1/2}‖∇Θ(τ)‖_∞ = 2π‖∇Θ(τ)‖_∞. With φ(τ) = ‖∇Θ(τ)‖_∞ (continuous),
d/dτ e^{∫_τ^s φ} = −φ(τ)e^{∫_τ^s φ}, so ∫_0^s φ(τ)e^{∫_τ^s φ}dτ = e^{L(s)} − 1. Hence ‖Θ^ε(s) − Θ(s)‖ ≤ 2πε(e^{L(s)} − 1). Using
δ = 2πε(e^L − 1) in step (iv) gives the threshold 2πC₀(e^L − 1)H²/(Ka)³, with S and P absent. In Corollary E:
e^{L_K} ≤ e^{L(s_0)}(2Ka(T*−s_0)/c_1)^{c_2} and H_K² ≤ c_3²(2Ka/c_1)⁴, so the threshold is ≤ C_*K^{c_2+4−3} = C_*K^{1+c_2}, and the
exponent 1/(1 + c_2) holds without the L² assumption. No failure found. (Consequently the last sentence of Corollary E is weaker than
what is proved; O1.)

**Theorem D.** Theorem 6.1 agrees verbatim with the theorem in v3, Appendix A, subsection "Gradient growth for SQG in 𝕋² near
sin(x₂)" (TeX lines 1716–1722 of the v3 source), and that exact statement suffices: Lemma 6.3 needs only (a) ω_0 ∈ C^∞(𝕋²) with
‖ω_0 − sin x₂‖ < π√2 (allowed by "arbitrarily close in L²"), hence non-constant, since ‖c − sin x₂‖² = 4π²c² + 2π²; (b) the
dichotomy "blows up in finite time" (read as T* < ∞; the v3 proof begins by assuming a global smooth solution) or
‖∇ω(t)‖_{L¹} ≥ c_0t for all t; (c) the convention: v3 fixes ∇^⊥ := (−∂₂, ∂₁) at the start of its §3 ("Applications to
two-dimensional perfect fluids"), so u = −∇^⊥Λ^{-1}ω and Θ = −ω solves the paper's equation with the same velocity (the alternative
in the paper's parenthesis is not needed; O3). Then T* < ∞ gives sup‖∇Θ‖_∞ = ∞ by the criterion of Thm 2.2, and T* = ∞ gives
‖∇Θ(s)‖_∞ ≥ c_0s/(4π²). The proof of Theorem D from Hypothesis 6.2 and Corollary 5.5 is correct. Conditional label: clear in the
abstract, in §1.3 ("We therefore state the consequence as a conditional result"), in the title and statement of Theorem D and in
§6.1; §8 makes no unconditional claim. Not clear in two places of the introduction: §1.5 lists only
G_ℝ → ∞ as not proved (R3; `STATUS.md` says §1.5 states the conditional status, which it does not), and §1.4 says that growth of
the L¹ norm of the gradient "has been proved" by [DEJ, Theorem 3.10], although the published proof uses [DEJ, Theorem 2.5], to
which v3 gives a counterexample (R4).

**Corollary E.** With S_K = T* − c_1/(2Ka) ∈ [s_0, T*) for K ≥ K_0 = c_1/(2a(T* − s_0)): ‖∇Θ(S_K)‖_∞ ≥ 2Ka; L_K ≤ L(s_0) +
c_2 log(2Ka(T* − s_0)/c_1); H_K ≤ c_3(2Ka/c_1)²; P_K ≤ 2π max{max_{[0,s_0]}‖∇Θ‖_∞, 2c_2Ka/c_1} ≤ C K for K ≥ K_0; S_K ≤ T*. Hence
M_K ≤ C_*K^{1+c_2+4−3} = C_*K^{2+c_2}; with K = (M/C_*)^{1/(2+c_2)} ≥ K_0 for M ≥ M_* = C_*K_0^{2+c_2}, Theorem C gives
G_𝕋(M) ≥ K. a > 0 because a solution with constant datum is global. VALID. The sentence after the corollary calls the contrapositive
"Equivalently"; it is only a consequence (R5). Remark 6.5: Taylor gives 2h|f′(0)| ≤ |f(h) − f(−h)| + h²‖f″‖_∞; optimising h gives
‖f′‖² ≤ 2‖f‖‖f″‖; along the line through x in the direction ∇Θ(s,x), ‖∇²Θ(s)‖_∞ ≥ ½‖∇Θ(s)‖_∞² ≥ c_1²/(2(T* − s)²). VALID.

## Duty 2. The 11 "Statements beyond the verified list" (blind check)

1. Lemma 2.3 (kernel formulas, bounds (2.3), ρ-independence, identification on 𝒮, H^r (r > 3), periodic; p.v. sign): VALID.
   Fubini is justified because the absolute integrals of the three parts of (2.2) applied to e_ξ are ≤ ρ|ξ|² + 3/ρ.
2. Lemma 2.5 on ℝ² and the ℝ² part of the proof of Theorem B (localisation, N(t_0) = 0, φ(t_0) = 0): VALID.
3. Prop. 3.4 explicit bounds 8M/R, 6M/R², 8M/R + 16/(√3R²): VALID (ρ = R/4 kills the first two parts of (2.2); the operator norm
   is at most the Frobenius norm 2·4M/R; |∂_k|z|⁻³| ≤ 3|z|⁻⁴; boundary terms vanish).
4. Remark 3.3(c), M₁(f): VALID. ½osc θ_0 = M; (ξ,ξ) is a maximum point of |∇θ_0|; rate (M/osc f)(−Λf(ξ)) − (Λf)′(ξ)/f′(ξ); (G3)
   handles ‖θ_0‖_∞ > M. For f = sin x + c cos 2x, closed form (s = sin ξ = (1 − √(1 + 128c²))/(16c), osc f = 1 + 2c + 1/(8c) for
   c ≥ ¼): M₁ = osc f·(1 − 8cs)/((1 − 4cs)(−s − 2c(1 − 2s²))); minimum 10.58239 at c = 0.28887, M₁(¼) = 32/3, as stated.
5. Remark 4.4: VALID (for m′ > 32/3 take M ∈ (32/3, m′]).
6. C₀ = (27/4)√(6/π) = 9.3283: re-derived, VALID (see Theorem C above).
7. Remark 5.3: VALID (see above).
8. Lemma 6.3 details: VALID (the hedge on the sign of ∇^⊥ is unnecessary, O3).
9. Remark 6.5: VALID.
10. §8 discussion after Problem 8.1: VALID. (Threshold ≤ 2πC₀e^{L_K}H_K²/(Ka)³ since a_K ≥ a; L_K ≤ β log K, H_K ≤ K^q give
    M ≥ CK^{β+2q−3}; L_K ≤ K^β gives K ≈ (log M)^{1/β}; linear growth gives L_K ≥ c_0S_K²/(8π²), and linear growth from both sides
    gives L_K ≍ K², hence at best (log M)^{1/2}.)
11. Remark 8.5: separatrix identity VALID (oddness preserved: −Θ(−x_1, x_2, s) is a solution; on the axis Θ = ∂₂Θ = U₁ = 0;
    ∂₁U₁ = −∂₂U₂). Passive-scalar bound VALID only for divergence-free u: the same computation uses ∂₁u₁ = −∂₂u₂, which "the same
    symmetries" does not imply (R7). The finiteness condition ∂₂u₂(0,0) ≠ 0, ∂₂u₂(0,π) ≠ 0 is correct (u₂(0,·) is odd and vanishes
    at 0 and π; ∂₁ϑ(0,·,0) is odd).

## Duty 3. Citations and bibliographic data

- **Wu 1997** (journal PDF obtained; pp. 1113–1124 confirmed by the journal's article page). Theorem 2.3: for H^k data, k ≥ 3, on ℝ² or
  𝕋², ‖ϑ^QG(t) − ϑ^DQG(t)‖_{L²} ≤ Cκ for every t < T*, "the convergence rate O(κ) is optimal" (dissipation κΛ^{2α}, α = ½ included).
  This supports §1.3, §1.4 and the credit in Lemma 5.2. Wu's own bound has a Gronwall weight 2‖∇ϑ‖_∞ + 1 and an unspecified constant;
  the explicit form of Lemma 5.2 is the paper's (O5). Proposition 2.1: local existence and uniqueness of smooth solutions for H^k data
  (k ≥ 3), and ∫_0^t‖∇ϑ^QG‖_∞ < ∞, ∫_0^t‖ϑ^QG‖²_k < ∞ for t in the existence interval. It does **not** contain the continuation
  criterion of Thm 2.2; the sentence before it attributes "Beale–Kato–Majda type blowup conditions" to Constantin–Majda–Tabak. So
  "see also [Wu97, Prop. 2.1]" in the header of Thm 2.2 supports only its local-existence half (R2). Wu's sign convention
  (ψ = −Λ⁻¹ϑ, u = (−∂₂ψ, ∂₁ψ)) is the opposite of the paper's; immaterial by §1.2.
- **Stein 1970.** Ch. III, §1 is "The Riesz transforms" (pp. 54–60; table of contents checked). With the paper's Fourier convention
  (symbol of ∂_j is iξ_j) the operator f ↦ (2π)⁻¹p.v.∫z_j|z|⁻³f(x+z)dz is convolution with −(2π)⁻¹y_j|y|⁻³, whose transform is
  iξ_j/|ξ|, because F[p.v. z_j|z|⁻³] = −iξ_j F[|z|⁻¹] = −2πiξ_j/|ξ|. So the formula and the parenthesis in the proof of Lemma 2.3 are
  correct. Stein's Riesz transform (kernel applied to f(x − y)) is −R_j in the paper's notation (O6). Bibliographic data correct
  (Princeton Mathematical Series 30, 1970).
- **Drivas–Elgindi–Jeong.** Published: Invent. Math. 238 (2024), no. 1, 331–370 (DOI metadata). No erratum is registered for the DOI
  (no "updated-by" relation; no correction found by title search). v3 (2 Dec 2026): Appendix A "Correction" says statements on general
  non-autonomous perturbations are false, gives a counterexample to Theorem 1.1 "(and Theorem 2.5)", proves a modified theorem
  (ω_* = f(x₂), |f′| ≥ c_*) with proof; "Proof of Theorem 3.10: unaltered provided ω_* = sin x sin y" for odd-odd perturbations
  centrally symmetric about (π/2, π/2); then a new proof near sin(x₂). Numbering checked from the source: Theorem 2.5 = "Global Stability
  of Twisting" (used in the proof of Theorem 3.10); Theorem 3.10 = the SQG theorem (odd in y, close to sin y in L², two level sets with
  enclosed areas close to 2π², blow-up or ‖∇ω‖_{L¹} ≥ ct). The paper's Status paragraph is accurate in every detail (data
  ‖ω_0‖_∞ ≤ 2, further symmetries, level curve of value 1 enclosing area > π² − δ; proof assumes a global smooth solution). The display
  (eq:SQG) in v3 reads "u = ∇^⊥ψ = −(−Δ)^{−1/2}ω", a typo; the paper's (6.1) is the intended reading (consistent with v3's stream
  function ψ* = −sin x₂ for ω* = sin x₂) (O3).
- **Constantin–Vicol 2012**: GAFA 22 (2012), no. 5, 1289–1321 (DOI). Theorem 2.5 (pointwise nonlinear lower bound, f ∈ 𝒮(ℝ^d)) and
  Theorem 3.2 (only small shocks ⇒ regularity) described correctly.
- Also checked against sources: KNV (theorem and quoted sentences verbatim; p. 2 of arXiv v1 with estimate numbered (1); the form
  θ_t = u·∇θ − Λθ, u = (−R₂θ, R₁θ); the pointer to [Wu02, Theorems 3.1 and 3.3] is KNV's own); Choi (Main Theorem 2, quoted remark,
  log log description); Guo–Luo (Theorem 1.1); Jeong–Kim (H² strong norm inflation and non-existence on 𝕋²; remark: W^{1+2/p,p} for
  any p > 1, endpoint p = ∞ only sketched, ℝ² possible — supports §1.4, Remark 6.4 and Problem 8.2); Córdoba–Martínez-Zoroa (C^k,
  k ≥ 2, H^s for s ∈ (3/2, 2), strong ill-posedness in H²); He–Kiselev (‖∇²ω‖_∞ ≥ e^{γT} for the family u = ∇^⊥(−Δ)^{−1+α}ω,
  α = ½ is SQG); Kiselev–Nazarov 2012 (H^s, s ≥ 11, arbitrarily large finite growth); Constantin–Córdoba–Wu 2001 (small L^∞ data).
  Not re-checked (no accessible source here; checked in `audit_hostile.md`): the content claims about [CLSTW12], [CMT94], [Co98],
  [CC04], [CaV10], [KN10], [Wu02].
- **Bibliographic data** (DOI metadata, queried independently): all 18 journal or proceedings entries agree in volume, issue, pages or
  article number and year. KNV07 and CLSTW12 carry online-first years 2006 and 2011 in the metadata; the print years 2007 and 2012
  used in the paper are correct. Wu 1997 has no pages in the DOI metadata; the journal page gives 1113–1124, as in the paper. The DOI
  metadata title of [KN10] lacks the initial "A" (the paper uses the arXiv title); no change needed.

## Duty 4. Numerics (evidence only)

- `code/check_constants.py` rerun in a scratch copy: output identical (diff) to `code/check_constants_output.txt`; runtime < 1 s
  (the docstring says "about 10 seconds"; O7).
- Independent solver `code_audit2/ratio_check.py` (written for this audit; same scheme as §7: 2/3 dealiasing, integrating-factor RK4,
  CFL 0.4), datum A: M = 12, N = 256: R_max = 1.00213 at s = 0.29 (Table 1: 1.0021); M = 24, N = 512: R_max = 1.08961 at s = 3.20
  (Table 1: 1.0896); relative size of the Fourier coefficients near the cut-off: at most 6·10⁻¹⁴ over the run (M = 12), 5·10⁻¹⁵ at
  s = 20 (M = 24). Grid maximum of |∇θ_0| / exact (3√6/8)M = 0.99993 (N = 256) and 0.99998 (N = 512), so grid-normalised and exactly
  normalised ratios agree to 10⁻⁴. These two entries are not among those the paper says were reproduced, so they add independent
  evidence. Saddle datum (M/√2)(sin x₁ sin x₂ + cos x₂), M = 32, N = 512, s ≤ 30:
  R_max = 1.34831 at s = 8.81 (Table 1: 1.3483); Fourier tail at most 4·10⁻⁸ over the run; the grid maximum of |∇θ_0| equals the
  maximum on a 2001² grid of the analytic gradient to 10⁻⁶.
- The ratios R_max/M = 0.042, 0.040, 0.043, 0.043 follow from Table 1 (1.3483/32 = 0.0421, 1.9328/48 = 0.0403, 2.7387/64 = 0.0428,
  4.0908/96 = 0.0426).
- Inviscid proxy, datum A, "M = 10⁶", s ≤ 16 (paper: "still increasing at s = 16, where it is about 3.6"; the constructor's record:
  3.626 at N = 1024, Fourier tail 1.6·10⁻⁵): N = 384, 512, 768 give 3.719, 3.770, 3.636, each attained at the final time
  s = 16 (so still increasing), with Fourier tails up to 1.2·10⁻⁴, 6.7·10⁻⁵, 3.0·10⁻⁵. The two finest grids (N = 768 here,
  N = 1024 in the constructor's record) agree to 0.3%; the coarser grids are off by up to 4%. CONFIRMED: "about 3.6". The saddle
  inviscid value (about 31 at s = 11, N = 1536) was not rerun (cost); it is a reported observation, not used in any proof.

## Duty 5. Build, PDF, metadata, names

- Three pdflatex passes in a scratch copy (`/tmp/sqgaud2/build`): no warnings, no undefined references or citations, no over- or
  underfull boxes; 15 pages. The rebuilt PDF has the same text as the committed `main.pdf` (pdftotext diff empty); the files differ
  only in the trailer (creation date and ID). The committed PDF was produced from the audited `main.tex`.
- `pdfinfo`: Author "Curated by Paata Ivanisvili"; Creator and Producer empty. Title correct.
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; rendered without capitalisation.
- The required acknowledgment line (line 636) is present verbatim, in an unnumbered Acknowledgments subsection directly before
  `\begin{thebibliography}` (line 638; line 637 is blank). No other company, lab, product or agent name occurs in `main.tex`, the
  PDF text, `STATUS.md` or `code/`. The bibliography names a scientific publisher in [KN12] (standard bibliographic form; not a
  technology company, so not covered by the writing rule of `ROLES.md`; O10).

## Duty 6. Writing

Precise and plain; claims are hedged where needed ("as far as we can tell", "evidence only", "not claims"). Problems found:
the conditional status of G_𝕋 → ∞ is missing in §1.5 (R3); §1.4 calls [DEJ, Theorem 3.10] proved (R4); "Equivalently" after
Corollary E (R5); "A fixed datum cannot give G → ∞" in §7 (R6) is false if "datum" means a fixed shape Θ_0 with amplitude M — under
Hypothesis 6.2 a single shape gives G_𝕋 → ∞ by the proof of Theorem D — and empty if it means a single function θ_0.

## Required changes (exact replacement text)

- **R1** (proof of Lemma 4.1, line 399). Replace
  `With $r=\ell t$, $|\omega'(r)|r=\ell^{-2}|4-3t|t^{-4}$, and`
  by
  `With $r=\ell t$, $|\omega'(r)|\,r\dd r=\ell^{-2}|4-3t|\,t^{-4}\dd t$, and`
  (as written the left side equals ℓ⁻³|4 − 3t|t⁻⁴; the subsequent integral and 19m/(12ℓ²) are correct).
- **R2** (Theorem 2.2, line 210). Replace
  `\begin{theorem}[\cite{CMT94}; see also {\cite[Prop.~2.1]{Wu97}}]\label{thm:inviscid}`
  by
  `\begin{theorem}[\cite{CMT94}]\label{thm:inviscid}`
  and at the start of the paragraph after the theorem (line 214) replace
  `Since the criterion does not involve $r$,`
  by
  `Local existence and uniqueness for $H^k$ data, $k\ge3$, are also stated in \cite[Prop.~2.1]{Wu97}; \cite[\S2]{Wu97} attributes the continuation criterion to \cite{CMT94}. Since the criterion does not involve $r$,`
- **R3** (§1.5, line 184). Replace
  `Theorems~\ref{thm:A}--\ref{thm:D} do not decide the order of growth of $G$: there is no explicit lower bound tending to infinity, and $G_\R(M)\to\infty$ is not proved.`
  by
  `Theorems~\ref{thm:A}--\ref{thm:D} do not decide the order of growth of $G$: there is no explicit lower bound tending to infinity, $\lim_{M\to\infty}G_\T(M)=\infty$ is proved only conditionally (Theorem~\ref{thm:D}), and $G_\R(M)\to\infty$ is not proved.`
- **R4** (§1.4, line 181). Replace
  `Small-scale creation for smooth inviscid solutions has been proved for several norms: arbitrarily large finite growth of $H^s$ norms (Kiselev and Nazarov \cite{KN12}), growth of the $C^2$ norm (He and Kiselev \cite{HK21}), and growth of the $L^1$ norm of the gradient (Drivas, Elgindi and Jeong \cite[Theorem~3.10]{DEJ}, in the form ``blow-up or linear growth'').`
  by
  `Small-scale creation for smooth inviscid solutions has been proved for several norms: arbitrarily large finite growth of $H^s$ norms (Kiselev and Nazarov \cite{KN12}) and growth of the $C^2$ norm (He and Kiselev \cite{HK21}). Drivas, Elgindi and Jeong \cite[Theorem~3.10]{DEJ} stated growth of the $L^1$ norm of the gradient, in the form ``blow-up or linear growth''; its published proof uses \cite[Theorem~2.5]{DEJ}, to which the revision \cite[v3]{DEJ} gives a counterexample.`
  (The last sentence of the paragraph, pointing to §6.1, stays.)
- **R5** (after Corollary E, line 172). Replace
  `Equivalently: if $G_\T(M)=M^{o(1)}$ as $M\to\infty$,`
  by
  `In particular, if $G_\T(M)=M^{o(1)}$ as $M\to\infty$,`
- **R6** (§7, line 599). Replace
  `A fixed datum cannot give $G\to\infty$; the numbers show`
  by
  `Computations with two data and $M\le96$ say nothing about the limit of $G$; the numbers show`
- **R7** (Remark 8.5, line 632). Replace
  `transported by a steady velocity field $u$ with the same symmetries`
  by
  `transported by a steady divergence-free velocity field $u$ with the same symmetries`

Each old string occurs exactly once in the audited `main.tex`. A scratch copy with R1–R7 applied (`/tmp/sqgaud2/rtest`) builds in
three passes without warnings, undefined references or bad boxes (15 pages), and the new passages render as intended.
After R1–R7, rebuild (three passes) and update `STATUS.md` (its claim that §1.5 states the conditional status; its note that
[Wu97, Prop. 2.1] was not checked; the docstring runtime if O7 is taken).

## Optional changes

- **O1** Corollary E: state the exponent 1/(1 + c_2) directly (Remark 5.3 proves it) and drop the sentence "If in addition
  $\|\nabla\Theta(s)\|$ is bounded on $[0,T^*)$, the exponent can be taken to be $1/(1+c_2)$."; in the proof use the threshold of
  Remark 5.3.
- **O2** Abstract: "would give $G(M)\ge cM^{a}$ for some $a>0$" → "would give $G(M)\ge cM^{a}$ on the torus for some $a>0$".
- **O3** Lemma 6.3: replace "(if $\nabla^\perp$ in \cite{DEJ} is $(\partial_2,-\partial_1)$, take $\Theta=\omega$ instead; see
  \S\ref{sec:setting})" by "(\cite{DEJ} use $\nabla^\perp=(-\partial_2,\partial_1)$, as we do)"; optionally note in §6.1 that (6.1)
  corrects an evident misprint in the display of v3.
- **O4** Theorem C: add "$S>0$" to the hypotheses (for S = 0, M_K = 0 and "every M ≥ M_K" includes M = 0).
- **O5** Lemma 5.2 header: "[$L^2$ stability of the inviscid limit; compare Wu {\cite[Theorem~2.3]{Wu97}}]", since the explicit
  bound is not in Wu.
- **O6** Lemma 2.3 proof: replace "(the Fourier transform of the principal value of $z_j|z|^{-3}$ is $-2\pi i\xi_j/|\xi|$)" by
  "(the Fourier transform of the principal value of $z_j|z|^{-3}$ is $-2\pi i\xi_j/|\xi|$; the Riesz transforms of \cite{St70} are
  $-R_j$)".
- **O7** `code/check_constants.py` docstring: "about 10 seconds" → "under 1 second".
- **O8** §7: say that the time-stepped check in the script is of log|∇θ(x̄,t)| at the diagonal maximum point x̄.
- **O9** §1.4: "growth of $H^s$ norms" → "growth of $H^s$ norms for large $s$".
- **O10** If the writing rule is to be read as covering every company, drop the publisher's name from [KN12] (keep "Heidelberg").

VERDICT: PASS WITH MINOR REVISIONS (required R1–R7; optional O1–O10).

## Re-review of revision 1

Done 2026-12-08, 01:05–01:08 UTC. Revised version: `main.tex` md5 789568179059fe732748b9a504e182c2 (699 lines), `main.pdf` md5
bfac5afdbcd44bb65dc91663e45a762c (15 pp.). Read: `REVISIONS.md`, the revised `main.tex` and `STATUS.md`. `AUDIT_paper_1.md` not
read.

- **Method.** I diffed revision 1 against my scratch copy of the audited `main.tex` with R1–R7 applied (`/tmp/sqgaud2/rtest`, see
  "Required changes"). Exactly two lines differ: 148 and 599. So R1, R2, R3, R4, R5 and R7 are applied verbatim (lines 399, 210 and
  214, 184, 181, 172, 632), and nothing else in the paper changed.
- **§7, line 599 (my R6, merged with the other audit's replacement of the same sentence).** New text: "By the proof of
  Corollary~\ref{cor:qual}, $\cR(M\Theta_0)\to\infty$ as $M\to\infty$ whenever the inviscid solution from $\Theta_0$ has unbounded
  Lipschitz norm; computations with two data and $M\le96$ cannot decide this and say nothing about the limit of $G$. The numbers
  show …". CORRECT. ℛ(θ_0) is the growth ratio of a datum (line 85). For a fixed datum, normalised by Lemma 5.1, the proof of
  Corollary 5.5 gives ℛ(MΘ_0) ≥ ‖∇Θ^{1/M}(S)‖_∞/a ≥ (‖∇Θ(S)‖_∞ − r‖∇²Θ(S)‖_∞ − κ_0SPe^L/(Mr²))/a for every S < T* and
  r ∈ (0, π]. Hence lim inf_{M→∞} ℛ(MΘ_0) ≥ sup_{S<T*} ‖∇Θ(S)‖_∞/a, and this is ∞ when the Lipschitz norm is unbounded on [0, T*),
  whether T* < ∞ or T* = ∞. The converse is not claimed. My R6 text is kept, and the false sentence "A fixed datum cannot give
  $G\to\infty$" is gone.
- **§1.3, line 148 (the other audit's change).** "Letting $M\to\infty$ in the proof of Theorem~\ref{thm:C} we obtain
  (Corollary~\ref{cor:qual})". CORRECT, and more accurate than before. With M → ∞, the statement of Theorem C alone gives only
  lim G_𝕋 ≥ ‖∇Θ(S)‖_∞/(2a), because of the hypothesis Γ ≥ 2Ka. The full bound (1.4) needs Lemmas 5.2 and 5.4 with δ → 0, which is
  exactly the proof of Corollary 5.5. No error is introduced.
- **Build.** I ran three pdflatex passes on a copy in `/tmp/sqgaud2/rev1`. There are no warnings, no undefined references or
  citations and no over- or underfull boxes; the output is 15 pages, 462727 bytes. The text is identical to the committed `main.pdf`
  (pdftotext). All 64 differing bytes lie in the creation and modification dates and the document ID, so the committed PDF was
  built from revision 1. The committed PDF has Author "Curated by Paata Ivanisvili", with Creator and Producer empty.
- **md5.** Both values above equal those recorded in `STATUS.md` and in `REVISIONS.md`.
- **Names.** The required acknowledgment line is still line 636, directly before `\begin{thebibliography}` (line 638; line 637 is
  blank). No other company, lab, product or agent name occurs in `main.tex`, `STATUS.md` or `REVISIONS.md`.
- **`STATUS.md`** is now consistent with the paper on every point of this audit: §1.5 states the conditional status, the [Wu97]
  note is updated, and the audit record is added. One optional point remains unchanged: `STATUS.md` says the script runs in
  "under 1 s", while the docstring of `code/check_constants.py` still says "about 10 seconds" (O7).

Remaining required changes: none.

RE-REVIEW VERDICT: PASS.
