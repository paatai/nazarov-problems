# Status — paper/rademacher-exponent

- Target: rademacher-exponent (P090-Q2; problem N080). The question is the optimal exponent κ* in the distributional inequality
  ∫_Q|f|² dμ ≤ exp(C log^κ(2/μ(E))) ∫_E|f|² dμ for Rademacher Fourier series, from Nazarov, Nishry and Sodin, *Log-integrability of
  Rademacher Fourier series, with applications to random analytic functions* (arXiv:1301.0529; St. Petersburg Math. J. 25 (2014)
  467–494). NNS prove κ = 6 and state that 6 is not the best possible and that no number below 2 works, so 2 ≤ κ* ≤ 6.
  - Their Theorem 1.1 and the remark after it are quoted verbatim in §1.1 from `data/src/P090/Rademacher_v2b.tex`, lines 315–327
    (§1.2, p. 3 of the arXiv v1 PDF; the page was checked on the PDF, kept in /tmp).
  - The random-constant version (NNS Theorem 2.1, lines 536–545, §2.2) is restated in §1.1.
- Answer, with the scope of `targets/rademacher-exponent/AUDIT.md` ("Coordinator's conclusion", 15:09 PT): **PARTIAL, 2 ≤ κ* ≤ 4.**
  - Theorem 1.1 (= Theorem A): ∫_Q|f|² ≤ exp(C log⁴(2/μ(E))) ∫_E|f − b|² for random constants b with ‖b‖_∞ < ‖f‖/20.
  - Corollary 1.2 (exponent 4): (DI₄); μ{|f − b| < e^{−λ}‖f‖} ≤ 2e^{−cλ^{1/4}}; ∫|log|f − b||^p ≤ (C′p)^{4p}. New as far as we can tell.
  - The dimension lemma (Theorem 1.3), sharp up to the constant.
  - Functions with few frequencies obey exponent 2 (Proposition 6.1).
  - **Open:** the value of κ*. A doubling lemma (Problem 7.4) would give κ* ≤ 3 (Proposition 7.5(a)). The lower bound stays 2.
  - The abstract, §1.2, §1.4 and §8 all say this.
- Paper: `main.tex` / `main.pdf`, **16 pp.**, titled "An improved exponent in the distributional inequality for Rademacher Fourier
  series" (revision 1: `main.tex` md5 c574e09b60128e598950c026fe1cf650; `main.pdf` md5 79d41c836bcb14544c94456786dc4ac1;
  the first draft had `main.tex` md5 75375672d5fe631c98704b7c693df767, `main.pdf` md5 cd1cfc0d919a9a687c49dddf1a798265).
  - Structure: §1 Introduction (question and verbatim quote, results, where the exponents come from, further results, known results,
    organization); §2 Preliminaries; §3 The dimension lemma; §4 The class Exp_loc and the spreading lemma (NNS results used verbatim);
    §5 Proof of Theorem 1.1 (parameters, small shifts, spreading step, long sections, recursion, corollaries, Table 1 comparing with
    NNS step by step); §6 Few frequencies; §7 Towards κ* ≤ 3; §8 Open problems; Acknowledgments; 11 references.
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). PDF Author is "Curated by Paata Ivanisvili", with Creator
    and Producer empty; hyperref with `hypertexnames=false`.
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files removed.
  - The only mention of companies or software agents is the required last line before the bibliography.
- Written from `targets/rademacher-exponent/` (`NOTE.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`,
  `AUDIT.md`) and the NNS source `data/src/P090/` (`Rademacher_v2b.tex`, `appendices_inp_file_v1_3.tex`,
  `section_Two-examples_v1_1.tex`, `section_Kahane_v1_2.tex`).
  - The sharpness example (Proposition 3.3) is the blind reconstruction's R2: E = {ξ_{2j} = ξ_{2j+1}, j < d} × [−¼, ¼] with the
    span of φ_{2j} − φ_{2j+1} and the exact factor 1 − 2/π. It is not constructor Lemma 2.5's example.
  - Hostile-audit fixes are built in:
    - Constructor Lemma 4.1's constant holds only for n ≤ 2AC₂ log(12/μ). Lemma 7.1 therefore uses exactly n = n_σ(μ) =
      ⌈σB log(12/μ)⌉, with σ in place of A and B in place of C₂.
    - "§5's c must be small": Proposition 7.5(b) reduces to c ≤ ¼.
    - The constructor's §1 table and §3.2 typo are not reproduced.
  - Constructor Corollary 2.3 is labelled "replaces NNS §2.10". In the arXiv numbering, NNS §2.10 is the improved Hilbert–Schmidt
    bound, which is not needed, and §2.11 (the subspace V_{E,b}) is the step replaced (Table 1), as the hostile audit says.
  - Literature tags as in `AUDIT.md`:
    - Theorem 1.1 and Corollary 1.2 are new as far as we can tell (§1.5: about thirty citing works, per the hostile audit's search).
    - Lemma 3.1 is known in substance (Tao–Vu projection lemma, Hanson–Wright, Talagrand; credited in §1.5 and Remark 3.6).
    - Nishry's "(probably) not the best" is quoted.
- Not claimed:
  - the numerics of `audit_hostile.md` (eigenvalue counts; the constant in Lemma 2.2 is ≳ 7.6). The paper only states
    c₀⁻¹ ≥ 1/log 2, which follows from Proposition 3.3;
  - how the final statements of [NNS16] and [LWYY] change with Corollary 1.2 (§1.5 says "we have not checked");
  - Problem 8.3 (discarding a small event): "nothing to add";
  - the bottom eigenvectors for Cantor-type sets: "we have not computed them".

## Contents and status of the results
Numbering is as in the compiled paper; constructor numbering is from `constructor_A.md`. "Verified" refers to `AUDIT.md`. "BEYOND"
means beyond the verified list: these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quote (NNS Thm 1.1 and remark); NNS Thm 2.1 restated; (DI_κ), monotonicity in κ, definition of κ* | from the source |
| Thm 1.1 | ‖f‖² ≤ exp(C log⁴(2/μ(E))) ∫_E\|f − b\|², ‖b‖_∞ < ‖f‖/20 | Theorem A; verified (hostile; blind R3); NEW as far as we can tell |
| Cor 1.2, §5.6 | (a) (DI₄), 2 ≤ κ* ≤ 4; (b) μ{\|f − b\| < e^{−λ}‖f‖} ≤ 2exp(−cλ^{1/4}); (c) ∫\|log\|f − b\|\|^p ≤ (C′p)^{4p} | verified (constructor §3.8); written proof with c = (2/C)^{1/4}, C′ = 16/c + 1 BEYOND |
| §1.3 | Heuristic exponent budget ∫ n² log(n/x) dx/x | informal ("up to constants"); made precise in Prop 5.5 |
| §1.5 | NNS §4 lower-bound example, with the misprint [−e^{CN}, e^{CN}] noted; tools; applications (NNS Thm 1.3, Kahane's question) | from the sources (lines given under References) |
| Lemmas 2.1, 2.2, Def 2.3, (2.2), (2.3) | ∫_𝕋\|f(ω,·)\|² = ‖f‖² a.s.; f_t ∈ L²_RF and b_t = b; sections in θ; Δ_t continuous, even, Δ_t(E) = μ(E ∖ (E − t)); admissible triples and D(ν); ‖A_E‖²_HS ≤ μ − μ²; the identity for ∫_E\|f − b\|² | standard (NNS §2.8 and notation) |
| Lemma 2.4 | D(ν) ≤ 2 for ν ≥ 9/10 | NNS §2.9 verbatim, with proof |
| Thms 2.5, 2.6 | Nazarov's Turán lemma and its L² form | cited; statements checked against `data/pdf/arch_paper.tex` |
| Thm 2.7, (2.4) | Hanson–Wright (form of RV Thm 1.1); Hoeffding | cited; RV checked against its TeX |
| Lemma 2.8 | Sub-Gaussian bounds for f ∈ L²_RF: μ{\|f\| > λ‖f‖} ≤ 4e^{−λ²/4}; ∫_F\|f\|² ≤ 4η(1 + log(4/η))‖f‖² for μ(F) ≤ η ≤ 4 | BEYOND (replaces constructor Lemma 3.3; Hoeffding extended to infinite sums) |
| Lemma 3.1 | Lower tail: μ{K_W < ¾d} ≤ 2e^{−c₀d} for every d-dimensional W ⊂ L²_RF, c₀ = min{1, c_HW/(16K₁)} (via HW on ξᵀ(Re M)ξ) | verified (constructor Lemma 2.1; blind R1); KNOWN in substance |
| Thm 1.3 (§3.2) | dim W_E < c₀⁻¹ log(6/ν); ∫_E\|g\|² ≥ (ν/2)‖g‖² for g ⊥ W_E | verified (constructor Lemma 2.2; blind R1) |
| Cor 3.2 | Bad subspace V_{E,b} = W_E + span P_RF(1_E b), dim ≤ d(ν), lower bound for ∫_E\|g − cb\|² off V_{E,b} | verified (constructor Cor 2.3; hostile: exactly what NNS §2.11 uses) |
| Prop 3.3, Thm 1.3 converse | E = A_d × [−¼, ¼]: ∫_E\|g\|² = (1 − 2/π)ν‖g‖² on H, so dim W_E ≥ d = log₂(1/ν) − 1; c₀⁻¹ ≥ 1/log 2 | verified (blind R2) |
| Remark 3.4 | Every ν ∈ (0, ¼]: dim W_E ≥ log₂(1/ν) − 2 (factor 1 − sin(2πε)/(2πε)) | BEYOND |
| Remark 3.5 | K_H = d − cos(2πθ)Σ ξ_{2j}ξ_{2j+1}; μ{K_H < ¾d} ≥ ⅓·2^{−d} (rate of Lemma 3.1 has the right order) | BEYOND |
| Remark 3.6 | Credit: K_W is a squared projection norm; Tao–Vu, RV Cor 3.1; Re M is not a projection | literature (see References) |
| Def 4.1, Lemmas 4.2–4.4 | Exp_loc; approximate spectrum; local approximation; spreading lemma (C_S n³/Δ²)^{2n+1} with τ < 1, Δ > 0 | NNS §§2.4–2.7 and App. A–C verbatim; n-independence verified (hostile) |
| Remark 4.5 | (a) the constants are absolute, every n; (b) hypotheses τ < 1, Δ > 0 are needed; (c) NNS slips: M^{2n+1} vs M^{2n} in Lemma C.1, "≤ ϰ" vs strict | BEYOND (reading of NNS) |
| Lemma 5.1 | n(x) = ⌈B log(12/x)⌉, B = max{2000, c₀⁻¹ + 1}: (N1) n ≥ d(x/2), (N2) n ≥ 5, (N3) n ≥ 160(1 + log(2n/x)), (N4) BL ≤ n ≤ 2BL | BEYOND (explicit constants) |
| Lemma 5.2 | Small shifts: μ(⋂(E − kt)) ≥ ϱ, n ≥ d(ϱ) ⟹ f ∈ Exp_loc(n, τ, ε) for ε² > (2(n+1)/ϱ)∫_E\|f − b\|² | verified (constructor Lemma 3.1); general ϱ used in §7 |
| Lemma 5.3 | Spreading step under (C_E): ‖f‖² ≤ L₁(x) D(min{ψ(x), 9/10}) ∫_E\|f − b\|², ψ(x) = x(1 + 1/(4n(x))); log L₁ ≤ C_L L², C_L = 6Bβ | verified in substance (constructor Lemma 3.2); ε-limit device, L₁, β, C_L BEYOND |
| Lemma 5.4 | No (C_E) ⟹ ‖f‖² ≤ (3/x)∫_E\|f − b\|² | verified in substance (constructor Lemma 3.4); the hybrid proof (NNS §2.14 + Lemma 2.8 + (N3)) BEYOND |
| Prop 5.5 | (a) one-step inequality for D, including sets of measure y ≥ x; (b) log D(ν) ≤ log 2 + 20BC_L log⁴(12/ν) | verified in substance (constructor §3.7); explicit constants and the y ≥ x handling BEYOND |
| Table 1 (§5.7) | NNS §2.3 (Turán used, Khinchin not used), §§2.4–2.9 and App. A–C verbatim, §2.10 not used, §2.11 replaced, §§2.12, 2.13, 2.15 re-proved, §2.14 verbatim, §2.16 re-done | hostile ("never tie n to μ"); Khinchin use checked in the source (only §§2.10, 2.15) |
| Prop 6.1 | N frequencies: ∫_E\|f − b\|² ≥ (19/20)²(ν/A)^{2N+1}‖f‖² (factor omitted if b = 0) | verified (constructor Lemma 2.4; blind R4); explicit factor (19/20)² BEYOND |
| Remark 6.2, §1.4, Problem 8.2 | b = 0 is spectral; near-extremals lie within (2δ/ν)^{1/2}‖f‖ of W_E and have ≥ ½(log(1/δ)/log(A/ν) − 1) coefficients, i.e. ≳ log^{κ−1}(2/ν) for κ > 2 | BEYOND |
| Lemma 7.1 | Relaxed progression condition at level μ^σ (σ ≥ 1): (i) Exp_loc with n = n_σ(μ); (ii) one step with gain ½μ^σ and cost exp(C₉σ² log²(12/μ)), C₉ = 5Bβ′ + β′ | verified with the hostile fix (constructor Lemma 4.1); C₉, β′ and the D-form BEYOND |
| Example 7.2 | G = {{qθ} ≥ η/2}: Δ_s(E) ≤ ημ(E) for all s, yet ⋂(E − kt) = ∅ for {qt} ∈ [2/n, η/2), so τ < 2/(nq); the n ≥ 10, η = 5/n consequence | hostile audit only (constructor Example 4.2); BEYOND |
| Lemma 7.3 | Single-scale sets (arcs of length in [ℓ, 2ℓ], gaps ≥ ℓ): one step with μ(Ẽ) ≥ 9μ/8 at cost exp(O(log²)); D-form with C₁₀ | verified (constructor Lemma 4.3); D-form BEYOND |
| Problem 7.4, Prop 7.5(a) | Doubling lemma (7.1) (open) ⟹ log D(ν) ≤ C log³(2/ν), κ* ≤ 3; spreading form of (7.1) | verified (constructor §4.4); DL open |
| Prop 7.5(b), (c) | Gain ν(1 + c log^{−α}(12/ν)) ⟹ κ* ≤ 3 + α; polynomial-cost doubling ⟹ κ* = 2 | BEYOND |
| Remark 7.6 | Evidence: (i) few frequencies; (ii) Lemma 7.3; (iii) the NNS extremal example doubles at cost ≤ μ(E)^{−2}; (iv) Gaussian coefficients: ‖f‖² ≤ 2μ(E)^{−2}∫_E\|f\|² (bathtub, ν²/2) | (i), (ii) from Prop 6.1, Lemma 7.3; (iii), (iv) BEYOND |
| Heuristic 7.7 | Cantor-type sets: single-scale spreading costs about exp(c log⁴(1/μ)/log log(1/μ)) | heuristic (constructor §4.3), labelled "not a proof"; no claim |
| §8 | Problems 8.1 (κ* ≤ 3), 8.2 (κ* = 2), 8.3 (discarding an event) | open |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Lemma 5.4 and Lemma 5.1: the hybrid long-sections argument. It combines NNS §2.14 (P(Ω₁) > x/2 for every n ≥ 2), Lemma 2.8
   and (N3), with the ratio 3/x and B = max{2000, c₀⁻¹ + 1}. This includes the numerical step (N3) at B = 2000
   (160(1 + log 8000)/2.59 + 240 < 857) and the bookkeeping 0.45 − 0.002 − 0.1 ≥ 1/3.
2. Lemma 5.3 and Prop 5.5(a): the ε-limit device (Ẽ may depend on ε; letting ε² decrease to (4(n+1)/x)∫_E|f − b|²), and the
   explicit treatment of sets of measure y ≥ x through the monotonicity of 3/y, L(y) and ψ.
3. Remark 6.2 and its uses in §1.4 and Problem 8.2: the distance (2δ/ν)^{1/2}‖f‖ to W_E and the coefficient count
   ½(log(1/δ)/log(A/ν) − 1).
4. Example 7.2 (audited by the hostile audit only) and the paragraph after it (n ≥ 10, η = 5/n: sections not long, gain
   ≤ (5/(2n))μ(E)).
5. Remark 7.6(iv): the Gaussian analogue ‖f‖² ≤ 2μ(E)^{−2}∫_E|f|² (each |f(·,θ)|² is exponential with mean ‖f‖², then the bathtub
   principle and log(1/(1 − u)) ≥ u).
6. Remark 7.6(iii): the NNS extremal example satisfies a doubling at cost 2^{4N+1} ≤ μ(E)^{−2}.
7. Prop 7.5(b) (κ* ≤ 3 + α, with the sum 5·2^α/(c(3 + α)) log^{3+α}(12/ν)) and (c) (polynomial doubling ⟹ κ* = 2).
8. Remark 3.5: the formula for K_H and μ{K_H < ¾d} ≥ ⅓·2^{−d}.
9. Remark 3.4: sharpness for every ν ∈ (0, ¼], and the consequence c₀⁻¹ ≥ 1/log 2 stated after Prop 3.3.
10. Corollary 1.2 and §5.6: c = (2/C)^{1/4}, C′ = 16/c + 1, Γ(y) ≤ 2(2y)^{y−1} for y ≥ 1, and (log u)^p ≤ (p/(2e))^p u².
11. Lemma 7.1: the explicit constant C₉ = 5Bβ′ + β′ with β′ = log C_S + 3 log(2B) + 6.5 in the σ form, and the D-form conclusions of
    Lemmas 7.1 and 7.3 (C₁₀).
12. Lemma 2.8, including Hoeffding's inequality for infinite sums Σ v_kξ_k with Σ v_k² < ∞ (limit of partial sums).
13. Remark 4.5: the hypotheses τ < 1 and Δ > 0 added to the spreading lemma; the slips in NNS (M^{2n+1} in Lemma C.1, "≤ ϰ" in §2.12);
    and, in §1.5, the misprint e^{CN} for e^{−CN} in NNS §4.
14. Explicit constants: C_L = 6Bβ with β = log(4C_S) + 5 log(2B) + 4.5 (Lemma 5.3); 20BC_L in Prop 5.5(b); the passage from 12/ν to
    2/ν in the proof of Theorem 1.1 (3.6 and (log 2)^{−3} ≤ 4); the factor (19/20)² in Prop 6.1.

## References
Eleven items.
- Checked against sources (TeX in the repository under `data/`, or arXiv files kept in /tmp, not in the repository):
  - [NNS] `data/src/P090/Rademacher_v2b.tex` (arXiv v1):
    - the quote (lines 315–327; p. 3 of the arXiv v1 PDF);
    - Thm 2.1 (536–545), Cor 1.2 (340–346), Cor 2.2 (547ff.) and Thm 1.3 (367–384); theorem numbering is per section, corollaries
      share the counter;
    - Kahane's question with "[p. xii]" (351–352), and the chapters of [Na] used (Ch. 1 and 3, lines 330–334);
    - §§2.1–2.16 (headings at lines 458–1159), and that Khinchin's inequalities are used only in §2.10 and §2.15 (lines 820, 842,
      1137);
    - Appendices A–C in `appendices_inp_file_v1_3.tex` (no Khinchin), and Lemma C.1;
    - §4 in `section_Two-examples_v1_1.tex`: |θ| ≤ e^{−CN} (line 16) against T_N = [−e^{CN}, e^{CN}] (line 26).
  - [Na] `data/pdf/arch_paper.tex` (the English text): Theorem 1.5 (Turán lemma, §1.4, line 1237) and Lemma 3.3 of Ch. III
    (L² form, line 3491).
  - [NNS16] arXiv:1507.02340 TeX: §2.3, Lemma 1 (log-integrability): (Cp)^{6p}, and C exp(−cλ^{1/6}) for λ ≥ 1, "follows from the
    first one" (lines 566–583).
  - [LWYY] arXiv:2012.07453 TeX: terms with log⁶ (lines 289, 339, 505).
  - [Ni] arXiv:1310.7542 TeX: "the power 6 on the RHS is (probably) not the best" (`thesis_log_int_background_v1_1.tex`, line 63);
    the arXiv comment gives "Ph.D. Thesis - Tel Aviv University, September 2013".
  - [RV] arXiv:1306.2872v3 TeX: Theorem 1.1 (Hanson–Wright, hypotheses E X_i = 0, ‖X_i‖_ψ₂ ≤ K, matches Theorem 2.7) and
    Corollary 3.1 (distance to a subspace, deduced from Theorem 2.1).
- Bibliographic data checked on Crossref (all eight DOIs resolve to the stated title, authors, journal, volume, issue, pages and year):
  [HW] Ann. Math. Statist. 42 (1971), no. 3, 1079–1083; [Ho] JASA 58 (1963), no. 301, 13–30; [LWYY] Proc. Edinb. Math. Soc. (2) 67
  (2024), no. 1, 57–78; [NNS] St. Petersburg Math. J. 25 (2014), no. 3, 467–494; [NNS16] Ann. Fac. Sci. Toulouse Math. (6) 25 (2016),
  no. 4, 759–784; [RV] Electron. Commun. Probab. 18 (2013), 1–9; [Ta] Publ. Math. IHÉS 81 (1995), 73–205; [TV] Random Structures
  Algorithms 28 (2006), no. 1, 1–23.
- Checked on zbMATH: [RV] "Paper No. 82"; [Na] Algebra i Analiz 5 (1993), no. 4, 3–66; [Ka] 2nd ed., Cambridge Studies in Advanced
  Mathematics 5, CUP 1985. The translation of [Na] (St. Petersburg Math. J. 5 (1994), 663–717) and the 1985 edition of [Ka] are as in
  the NNS bibliography; the arXiv journal-ref of [NNS] is "Algebra i Analiz 25 (2013), no. 3, 147–184".
- Not inspected:
  - (checked by paper audit 2) [TV, Lemma 2.2] is the cited statement (real subspaces; proved with Talagrand's convex-distance
    inequality, from Talagrand, Ann. Probab. 24 (1996)); the wording was corrected in revision 1 (`REVISIONS.md`);
  - the texts of [Ho] (Theorem 2), [Ta] and [Ka] (p. xii is cited as in NNS);
  - the published version of [NNS]. Section, theorem and page numbers refer to the arXiv version, as the bibliography entry says.

## Reproducibility (`code/`)
`code/check_constants.py` runs single-threaded in under 1 s (standard library and numpy). Its output is `code/check_constants.txt`:
30 checks, all pass. It checks:
- the elementary numerical inequalities of §§2–7: 857, log(40/3) > 2.59, (19/20)² ≥ 9/10, 0.45 − 0.002 − 0.1 ≥ 1/3, 3.6,
  (log 2)^{−3} ≤ 4, (21/20)²/(2e) < 1, 1 − 2/π < ½, and the factor of Remark 3.4 on (1/8, 1/4];
- Γ(y) ≤ 2(2y)^{y−1}, (log u)^p ≤ (p/(2e))^p u², and the integral in Lemma 2.8(b);
- (N3)–(N4) on a fine grid of L = log(12/x) up to 10⁵, for B = 2000, 5000 and 10⁵;
- log L₁(x) ≤ C_L L² for C_S = 1 and 10⁶;
- the recursion of Prop 5.5(b) run step by step for ν = 10⁻², 10⁻⁴, 10⁻⁶ (about 10⁶ steps; sum/bound ≈ 0.05);
- Prop 3.3 exactly, averaging over all 2^{2d} sign patterns for d ≤ 4 (ratio 0.36338 = 1 − 2/π);
- the K_H formula of Remark 3.5, and the doubling inequality of Remark 7.6(iii).

## Status
- Paper audit 1 (`AUDIT_paper_1.md`): PASS WITH FIXES (S1 scope in the abstract and §1.2; P1 §1.3 sentence). Paper audit 2
  (`AUDIT_paper_2.md`): PASS WITH FIXES (M1 the example f_N uses ξ_{2n}; S1 §1.3 sentence; C1 [TV, Lemma 2.2], real subspaces, Talagrand;
  P1 "need not be preserved").
- Revision 1 applies every required fix (`REVISIONS.md`); 16 pp., clean build (three pdflatex passes; no warnings, no undefined
  references, no over- or underfull boxes).
- **FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on main.tex md5 c574e09b…, main.pdf md5 79d41c83…,
  16 pp.). Credit as recorded: Theorem 1.1 and Corollary 1.2 (exponent 4) and the dimension lemma new as far as we can tell; the lower-tail
  estimate known in substance (Tao–Vu, Rudelson–Vershynin); κ* remains open (2 ≤ κ* ≤ 4). Marked final 2026-12-07 16:30 PT.
