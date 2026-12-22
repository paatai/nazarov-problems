Curated by Paata Ivanisvili

## Version 1.1 (00:22 PT, 22 December 2026): one credit and status sentences; the paper stays FINAL

The theorem of L. Silvestre (preliminary version, December 2026, unrefereed; proof checked twice by this project, problem sheet N169) on finite-time blow-up for the inviscid equation on 𝕋² gives Hypothesis 6.2, so Theorem D has a second source that does not depend on the corrected theorem of Drivas, Elgindi and Jeong. Changed: one sentence each in the abstract and in Sections 1.3, 1.4, 1.5; a dated note after the proof of Theorem D. References [N169], [Sil26] added. No rate follows. Not included: the lower bound with a rate of the second pass on N165 (`targets/sqg-gradient-growth-2`), which was not yet recorded when this version was made.

No theorem, proof or number changed. The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
15 pages. `main.tex` md5 `c298a207fe5145f01176eb02fbdff34a`, `main.pdf` md5 `2edb35d5b32502779cff7c0ab7ba9a42`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
Version 1, the audited text: `main.tex` md5 `789568179059fe732748b9a504e182c2`, `main.pdf` md5 `bfac5afdbcd44bb65dc91663e45a762c`; its record follows.

# Status — paper/sqg-gradient-growth

- Target: sqg-gradient-growth (P039-Q2; problem N165). The question is the true order of growth of
  G(M) = sup{sup_t ‖∇θ(t)‖_∞/‖∇θ₀‖_∞ : ‖θ₀‖_∞ ≤ M} for the critical dissipative SQG equation, i.e. how sharp the double exponential
  bound ‖∇θ‖_∞ ≤ C‖∇θ₀‖_∞ exp exp{C‖θ₀‖_∞} of Kiselev, Nazarov and Volberg, *Global well-posedness for the critical 2D dissipative
  quasi-geostrophic equation* (arXiv:math/0604185; Invent. Math. 167 (2007)), is. The theorem and the sentence "At this moment we do not
  know how sharp the upper bound (1) is. On the other hand, any a-priori bound for ‖∇θ‖_∞ is sufficient for the proof of
  well-posedness." are quoted verbatim from `data/src/P039/main.tex`, lines 120–137 (p. 2 of the arXiv v1 PDF, `data/pdf/P039.txt`,
  where the estimate is numbered (1); `problem.tex` calls it (1.2)).
- Answer, with the scope of `targets/sqg-gradient-growth/AUDIT.md` (coordinator's conclusion, 2026-12-07 14:41 PT): **PARTIAL**.
  - Unconditional: G_𝕋(M) > 1 and G_ℝ(M) > 1 for every M > 32/3, from an explicit datum with exact right derivative M/8 − 4/3 of
    log‖∇θ(t)‖_∞ at t = 0 (Theorem A). As far as we can tell, the first lower bound G > 1.
  - G_𝕋(M) = G_ℝ(M) = 1 for M ≤ m_* = 0.1122… (Theorem B; known in substance, Constantin–Vicol 2012).
  - Transfer theorem (Theorem C) and Type-I bridge (Corollary E).
  - Conditional: G_𝕋(M) → ∞ (no rate), assuming the corrected theorem of Drivas–Elgindi–Jeong in arXiv:2305.09582v3 (2 Dec 2026,
    unrefereed, final topological step sketched), stated verbatim as Theorem 6.1 (Theorem D).
  - **Open:** any explicit rate for G (Problem 8.1, the coordinator's "Lemma Q"), and G_ℝ(M) → ∞ (Problem 8.2).
  - The abstract, §1.3, §1.5 and §8 all say this; Theorem D is labelled conditional in its title.
- Paper: `main.tex` / `main.pdf`, **15 pp.**, titled "Lower bounds for gradient growth in the critical surface quasi-geostrophic
  equation" (revision 1: `main.tex` md5 789568179059fe732748b9a504e182c2, `main.pdf` md5 bfac5afdbcd44bb65dc91663e45a762c).
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). PDF Author is "Curated by Paata Ivanisvili", with Creator and
    Producer empty (checked with `pdfinfo`). `hypertexnames=false` is set (the quoted estimate uses `\tag{1}`).
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files removed.
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered Acknowledgments
    subsection).
- Written from `targets/sqg-gradient-growth/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `blind_reconstruction.md`, `blind_statements.md`,
  `audit_hostile.md`).
  - Theorem A and Proposition 3.2: constructor §4 (Theorem 3), checked in `audit_hostile.md` §2.4 and by the blind (S3).
  - Proposition 3.4 (the plane): the blind reconstruction's **adapted cut-off** η_R = η₁(Ψ/R) (blind §3), as required by the audits; the
    exact rate is not claimed for the cut-off datum.
  - Theorem B: the blind reconstruction's Lemma 3, Lemma 4 and Proposition 5 (threshold m_* ≈ 0.1122; the constructor's m₀ = 0.060839
    is a cruder instance, mentioned nowhere in the paper). Credit to Constantin–Vicol 2012 as required.
  - Theorem C: constructor Proposition 6.1 with the constant C₀ = (27/4)√(6/π) ≈ 9.33 and the factor (K‖∇Θ₀‖_∞)⁻³; see item 6 below.
  - Corollary E: constructor Corollary 6.3 with the blind's fix (Type-I Hessian bound), exponent 1/(2 + c₂).
  - Theorem D: constructor Theorem 1 with the hostile audit's fix (cite DEJ v3; conditional).
  - Remark 8.5: constructor Lemma 6.2 (identity and passive-scalar bound, hostile-checked) and the "failed route" paragraph, as a remark
    with no claim.
  - Numerics (§7, Table 1): constructor §7, with the five growth ratios and the t = 0⁺ rates reproduced in `audit_hostile.md` §3.
- Not claimed: any rate for G; G_ℝ → ∞; the exact rate for the cut-off datum on ℝ²; the numerical threshold M_c ≤ 4.4 (Remark 3.3(c),
  marked as uncertified evidence); the heuristics of §8 (marked "not claims").

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to the coordinator's conclusion in `AUDIT.md` (hostile audit and blind
reconstruction). "BEYOND" means beyond the verified list: these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1–1.2 | Verbatim quote of KNV; definition of G_𝕋, G_ℝ; conventions (θ ↦ −θ); (G1)–(G4) | from the source; elementary |
| Thm 2.1, Thm 2.2 | Global regularity (KNV on 𝕋², Choi Main Theorem 2 on ℝ²); inviscid local theory with the Constantin–Majda–Tabak continuation criterion | cited (constructor §1, hostile-checked); Thm 2.2 stated on 𝕋² only |
| Lemma 2.3 | Kernel formulas for Λ and ∂_j u_i (cut-off radius ρ, explicit bounds (2.3), independence of ρ, identification on 𝒮, on H^r(ℝ²) for r > 3, and on smooth periodic functions) | standard; this write-up and the constants in (2.3) BEYOND |
| Lemma 2.4 | Danskin lemma and the Dini-type monotonicity lemma | standard (blind F-facts); written proof BEYOND (elementary) |
| Lemma 2.5 | Maximum principle (Córdoba–Córdoba), including the ℝ² argument via N(t) = sup θ(·,t) | KNOWN; the ℝ² details BEYOND (elementary) |
| Lemma 2.6 | Pointwise identity ½(∂_t + u·∇)|g|² = −g·(∇u)g − κ g·Λg, g·Λg = ½Λ|g|² + ½D(g) | KNOWN (Constantin–Vicol); verified (blind F6) |
| Lemma 3.1 | First-order formula (3.1) and the right derivative as a max over the maximum points | verified (constructor Lemma 4.1) |
| Prop. 3.2, Thm A (𝕋²) | f = sin x + ¼cos 2x: max φ = 2, |∇φ|² ≤ 27/8 with equality exactly on Q, Λ∇φ = (4/3)∇φ and ∇u[φ] = ¼(0 1; 1 0) on Q; rates ±M/8 − 4/3; G_𝕋(M) > 1 for M > 32/3 | NEW as far as we can tell; verified |
| Remark 3.3(a),(b) | Geometry of the strain; period independence | elementary |
| Remark 3.3(c) | First-order threshold M₁(f) for separable data f(x₁) − f(x₂); min over sin x + c cos 2x is 10.582 at c ≈ 0.289; uncertified optimisation 10.58, 6.19, 5.25, 4.35 (degrees 2, 3, 4, 6) | M₁(c) formula and minimum verified (hostile); the general-f statement BEYOND; degree-K values [numerical], not claimed |
| Prop. 3.4 (= Thm A(ii)) | G_ℝ(M) > 1 for M > 32/3 via the adapted cut-off; explicit error 8M/R + 16/(√3R²) in the rate | verified with O(1/R) errors (blind S3, hostile §2.4); the explicit constants 8M/R and 6M/R² BEYOND |
| Remark 3.5 | Why a plain radial cut-off is not enough | from the blind/hostile reports; no claim |
| Lemmas 4.1, 4.2, Prop. 4.3, Thm B | D(g) ≥ (4π/57)|g|³/m; |S| ≤ √(ρD/2) + 4m/(πρ); threshold m_* = (2π^{3/2}/(171√3))^{2/3}; monotonicity of ‖∇θ(t)‖_∞ on 𝕋² and ℝ² | KNOWN in substance (Constantin–Vicol 2012, Thm 3.2 and its proof); verified (blind S2, Lemma 3/4/Prop. 5) |
| Remark 4.4 | Prop. 4.3 cannot hold with m_* replaced by any number > 32/3 | BEYOND (elementary) |
| Lemma 5.1 | Rescaling θ = MΘ(x, Mt) ↔ viscosity 1/M | elementary; verified |
| Lemma 5.2 | L² stability of the inviscid limit, δ ≤ εSPe^L | KNOWN (Wu 1997, Thm 2.3); verified (constructor Lemma 2.3, blind Lemma 1) |
| Remark 5.3 | δ ≤ 2πε(e^L − 1); Theorem C with threshold 2πC₀(e^L − 1)H²/(Ka)³ (no S, P); exponent 1/(1 + c₂) in Corollary E without the bound on ‖∇Θ‖_{L²} | BEYOND |
| Lemma 5.4 | ‖∇h̃‖_∞ ≥ Γ − rH − κ₀δ/r², κ₀ = √(6/π); optimised form ((27/4)κ₀δH²)^{1/3} | verified (constructor Lemma 2.4, hostile §2.6) |
| Thm C | G_𝕋(M) ≥ K for M ≥ C₀SPe^LH²/(Ka)³, C₀ = (27/4)√(6/π) | NEW as far as we can tell; verified (Prop. 6.1); the constant: see item 6 |
| Cor. 5.5, (1.4) | lim G_𝕋 ≥ 𝒢_inv | verified (constructor Prop. 2.1) |
| Remark 5.6 | The plane: same transfer for Schwartz data whose inviscid solution is H^r-smooth on [0, S] | constructor Prop. 5.1 (conditional), hostile §2.5 |
| §6.1, Thm 6.1 | DEJ v3, Appendix A, "Gradient growth for SQG in 𝕋² near sin(x₂)", stated verbatim; status paragraph | cited; statement checked in the v3 TeX (see References) |
| Hyp. 6.2, Lemma 6.3, Thm D | Theorem 6.1 ⟹ unbounded inviscid Lipschitz norm ⟹ lim G_𝕋 = ∞ | verified as an implication, CONDITIONAL on DEJ v3; the details of Lemma 6.3 (non-constancy via ‖c − sin x₂‖ ≥ π√2; sign convention) BEYOND (elementary) |
| Remark 6.4 | Other conceivable inviscid sources (sin x₁ sin x₂ variant; Jeong–Kim sketch) | no claim |
| Cor. E (§6.2) | Type-I gradient and Hessian bounds ⟹ G_𝕋(M) ≥ (M/C_*)^{1/(2+c₂)} | verified (Cor. 6.3 with the blind's Hessian fix) |
| Remark 6.5 | ‖f′‖² ≤ 2‖f‖‖f″‖ ⟹ ‖∇²Θ‖_∞ ≥ ½‖∇Θ‖²_∞; the exponent 2 cannot be lowered | BEYOND (elementary) |
| §7, Table 1 | Numerics: rate checks; growth ratios for datum A and the saddle datum; R_max ≈ M/24 on 32 ≤ M ≤ 96; inviscid proxies | [numerical], evidence only; five ratios and the t = 0⁺ rates reproduced independently (hostile §3) |
| Problems 8.1–8.4 | Explicit rate (Lemma Q); the plane; the threshold M_c ∈ [m_*, 32/3]; upper bounds | open |
| §8 discussion after Problem 8.1 | Only L_K and H_K matter (by Remark 5.3); log-type rates from L_K ≤ K^β; linear growth would give at best (log M)^{1/2} | BEYOND (elementary consequences of Thm C and Remark 5.3) |
| §8 Heuristics | Saturation at width 1/M (ratios ~M), shear ~M^{1/2}, single-front upper heuristic M^{1+o(1)} | heuristic, labelled "not claims" (constructor §6) |
| Remark 8.5 | Separatrix identity for odd-odd inviscid solutions; passive-scalar bound; frozen-background conclusion | identity and bound verified (hostile: Lemma 6.2 VALID); conclusion heuristic, no claim |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Lemma 2.3: the kernel representation of Λ and of ∂_j u_i with cut-off radius ρ, the bounds (2.3) (|Λf| ≤ ½‖∇²f‖ + 2‖f‖,
   |T_ij f| ≤ ρ‖∇²f‖ + 3‖f‖/ρ, using |∂_j K_i| ≤ 2|z|⁻³), the independence of ρ, and the identification with the Fourier multipliers on
   𝒮(ℝ²), H^r(ℝ²) (r > 3) and smooth periodic functions (including the sign convention of the principal-value Riesz transform).
2. Lemma 2.5 on ℝ² and the ℝ² part of the proof of Theorem B: the compactness argument localising the maxima, and the treatment of
   N(t₀) = 0 (resp. φ(t₀) = 0).
3. Proposition 3.4: the explicit bounds |∇u^R(x̄) − ∇u(x̄)| ≤ 8M/R and |Λ∂_k h(x̄)| ≤ 6M/R², hence
   |r^R(x̄) − (M/8 − 4/3)| ≤ 8M/R + 16/(√3R²) (the audits verified O(1/R)).
4. Remark 3.3(c): for a mean-zero trigonometric polynomial f with |f′| maximal at ξ and Λf(ξ) < 0, G_𝕋(M) > 1 for
   M > M₁(f) = osc f · (Λf)′(ξ)/(f′(ξ)(−Λf(ξ))).
5. Remark 4.4: Proposition 4.3 fails for the datum of Theorem A when M > 32/3.
6. Theorem C uses C₀ = (27/4)√(6/π) ≈ 9.33 (the constructor's constant, from the optimised Lemma 5.4; checked in
   `audit_hostile.md` §2.6: "(27/4 κ₀ δ H_K²)^{1/3} ≤ K a_K iff c ≥ M_K"). The coordinator's list names the blind's constant
   64/√π ≈ 36.1, which is larger, so the blind's version is implied by the stated one. Please re-derive C₀.
7. Remark 5.3: ‖Θ^ε(s) − Θ(s)‖ ≤ 2πε(e^{L(s)} − 1); Theorem C with M_K replaced by 2πC₀(e^L − 1)H²/(Ka)³; Corollary E with exponent
   1/(1 + c₂) without the assumption that ‖∇Θ(s)‖_{L²} is bounded.
8. Lemma 6.3 details: ω₀ non-constant when ‖ω₀ − sin x₂‖ < π√2; Θ = −ω (or ω) solves the inviscid equation in the paper's convention;
   "blows up in finite time" read as T* < ∞.
9. Remark 6.5: the Landau-type inequality and the consequence that the exponent 2 in the Hessian bound of Corollary E cannot be lowered.
10. §8, discussion after Problem 8.1: only L_K and H_K matter; L_K ≤ β log K with H_K ≤ K^q gives a power bound; L_K ≤ K^β gives
    G_𝕋(M) ≳ (log M)^{1/β}; linear growth from both sides would give at best (log M)^{1/2}.
11. Remark 8.5: the written derivation of the separatrix identity and of the passive-scalar bound (the latter needs ∂₂u₂(0,0) ≠ 0 and
    ∂₂u₂(0,π) ≠ 0 for finiteness, a condition stated here and not in the source).

## References
Nineteen items.
- Checked against sources kept outside the repository (arXiv TeX in /tmp, or `data/` which is git-ignored):
  - [KNV07] (`data/src/P039/main.tex`, `data/pdf/P039.txt`): the theorem, estimate (1), the quoted sentences, and the reference to
    [Wu02, Theorems 3.1 and 3.3].
  - [Ch23] (arXiv:2112.06416 TeX): Main Theorem 2 (Schwartz data on ℝ², exp(C‖θ₀‖^γ), any γ > 1, constants depending only on γ);
    the remark after the proof ("Since there is no control for constants as β⁻¹ → 0, we do not know how to improve it to
    C exp(C‖θ₀‖_{L^∞})"); the description of the KNV modulus ("behaves like log log(r/δ) for δ ≪ r ≲ 1"); for 𝕋² only KNV's bound
    is quoted.
  - [CV12] (arXiv:1110.0179 TeX): Theorem 2.5 = "Pointwise nonlinear lower bound" (f ∈ 𝒮(ℝ^d)); Theorem 3.2 = "From Only Small
    Shocks to regularity" (theorem counter shared within sections).
  - [DEJ24] (arXiv:2305.09582v3 TeX and abstract page): v3 dated Wed, 2 Dec 2026; Appendix A "Correction"; counterexample to
    Theorem 1.1 "(and Theorem 2.5)"; Theorem 2.2 "we do not know whether it is true as precisely stated"; §"Proof of Theorem 3.10" (near
    sin x sin y for odd-odd perturbations centrally symmetric about (π/2, π/2)); the theorem near sin(x₂) (quoted verbatim as Thm 6.1)
    and its proof (data with ‖ω₀‖_∞ ≤ 2, symmetries, level curve of value 1 enclosing area > π² − δ; assumes a global smooth
    solution; final step on alternating intersections sketched); published Thm 3.10 = label `sqgthm` (shared counter: Definition 2.1,
    Theorem 2.2, Remarks 2.3–2.4, Theorem 2.5 "Global Stability of Twisting", used in the proof of Thm 3.10).
- Statements taken from `audit_hostile.md` (source checked there, not re-read by the writer): [GL26] Theorem 1.1; [CLSTW12]
  (dissipation 10⁻³, CMT datum, contour plots, no growth ratios); [JK24] (H², W^{1,∞} sketched); [CMZ22] (C^k, k ≥ 2); [HK21];
  [KN12]; [Wu97] Theorem 2.3 (= the L² stability lemma). Paper audit 2 checked [Wu97]: Prop. 2.1 states local existence and
  uniqueness only, and §2 attributes the continuation criterion to [CMT94]; Theorem 2.2 is now attributed accordingly (revision 1).
- Bibliographic data checked on Crossref (and zbMATH where noted):
  - [KNV07] Invent. Math. 167 (2007), no. 3, 445–453. [Ch23] Nonlinearity 36 (2023), no. 5, 2166–2192. [CV12] GAFA 22 (2012),
    no. 5, 1289–1321. [CCW01] Indiana Univ. Math. J. 50 (2001), no. 1, 97–108. [CaV10] Ann. of Math. 171 (2010), no. 3, 1903–1930.
    [KN10] J. Math. Sci. 166 (2010), no. 1, 31–39. [CC04] Comm. Math. Phys. 249 (2004), no. 3, 511–528 (by DOI).
    [CMT94] Nonlinearity 7 (1994), no. 6, 1495–1533. [Co98] Ann. of Math. 148 (1998), no. 3, 1135–1152 (Crossref gives the first page;
    zbMATH 1135–1152). [Wu97] Indiana Univ. Math. J. 46 (1997), no. 4, 1113–1124 (zbMATH; Crossref has no pages). [Wu02] Comm. PDE 27
    (2002), no. 5–6, 1161–1181. [DEJ24] Invent. Math. 238 (2024), no. 1, 331–370. [GL26] IMRN 2026, no. 11, rnag108. [HK21] Duke
    170 (2021), no. 5, 1027–1041. [KN12] Abel Symp. 7 (2012), 175–179. [JK24] Anal. PDE 17 (2024), no. 1, 133–170. [CMZ22] Adv. Math.
    407 (2022), 108570. [CLSTW12] J. Sci. Comput. 50 (2012), no. 1, 1–28.
  - [St70] (Stein's book, Ch. III §1 for the Riesz transforms): standard, not looked up.

## Reproducibility (`code/`)
`code/check_constants.py` (numpy/scipy, single-threaded, under 1 s); its output is `code/check_constants_output.txt`, and all checks
agree with the paper. It checks:
- Proposition 3.2 on a 96 × 96 grid containing Q: max φ = ±2, max |∇φ|² = 27/8, Λ∇φ = (4/3)∇φ (error ≤ 4·10⁻¹³) and
  ∇u[φ] = ¼(0 1; 1 0) at the four points;
- the rate (3.1) at the four points for M = 8, 32/3, 16, 32 (exactly ±M/8 − 4/3 to 10⁻¹²), and a finite-difference estimate with an
  independent integrating-factor RK4 step (Richardson-extrapolated values within 4·10⁻⁶ of M/8 − 4/3);
- the quadratures of §4 (2/3, 11/96 + 27/96 = 19/48, the angular integrals 4, 2, π), the two optimisations, m_* = 0.1122359649, and the
  kernel facts of Lemma 2.3 (∫(z₁² + z₂²)^{−3/2}dz₂ = 2/z₁², ∫(1 − cos s)/s² = π, |∂_j K_i||z|³ ≤ 2);
- Lemma 5.4: ∫χ₀ = 1, ‖∂₁χ₀‖² = 6/π, the optimised bound, C₀ = 9.3283 (and 64/√π = 36.108 for comparison);
- Remark 3.3(c): M₁(¼) = 32/3 and min_c M₁(c) = 10.5824 at c = 0.2889.
The growth ratios of §7 come from the constructor's and the hostile audit's codes (`targets/sqg-gradient-growth/code_A/`,
`code_audit/`); they are not rerun here.

## Status
- Paper audit 1 (`AUDIT_paper_1.md`): PASS WITH MINOR REVISIONS (R1 Lemma 4.1 change of variables; R2 §7 sentence; R3 Remark 8.5
  divergence-free; R4 §1.3 "in the proof of Theorem C"). Paper audit 2 (`AUDIT_paper_2.md`): PASS WITH MINOR REVISIONS (R1–R7: Lemma 4.1;
  Wu 1997 re-attribution; §1.5 conditional status of G_𝕋 → ∞; §1.4 DEJ Theorem 3.10 not called proved; "In particular"; §7 sentence;
  Remark 8.5).
- Revision 1 applies every required change of both audits (`REVISIONS.md`); the two §7 replacements are merged. 15 pp., clean build.
- **FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on main.tex md5 78956817…, main.pdf md5 bfac5afd…,
  15 pp.). Credit as recorded in `targets/sqg-gradient-growth/AUDIT.md`; G_𝕋(M) → ∞ is conditional on the DEJ v3 statement (Theorem D), and the
  order of growth of G remains open. Marked final 2026-12-07 17:09 PT.
