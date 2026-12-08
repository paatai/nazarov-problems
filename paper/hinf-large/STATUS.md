# Status — paper/hinf-large

- Target: hinf-large (problem N140). Nazarov's question whether H^∞(𝔻) is large in H²(𝔻), from *The Bang solution of the
  coefficient problem*, Algebra i Analiz 9 (1997), no. 2, 272–287 (English transl. St. Petersburg Math. J. 9 (1998), no. 2,
  407–419). Quoted verbatim from the English draft `data/pdf/arch_coe.tex` (the archived copy of 22 March 2023 cited in the
  paper): the question in Part 5, lines 888–897; the definition of "large" in Part 1, lines 48–53; the a priori assumption in
  lines 288–295 and 303–306; the trivial necessary condition in Part 2, lines 313–321. Every line locator used in the paper was
  re-checked against this file.
- **Answer and scope: N140 is SOLVED.** The answer is YES, with a uniform constant: ‖F‖_∞ ≤ (π/2)K₀β⁻⁴ < 143β⁻⁴. The sharp
  constant is open: 1.144β⁻¹ < C_*(β) < 143β⁻⁴, so the exponent of 1/β lies between 1 and 4. The paper says this in the
  abstract, in §1.3 ("Scope") and in §9. Nazarov's U(𝕋) question from the same passage is not addressed, and the paper says so.
- Paper: `main.tex` / `main.pdf`, **15 pp.**, "On the largeness of $H^\infty$ in $H^2$: an answer to a question of Nazarov".
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`), with no affiliation, address or email.
  - PDF Author "Curated by Paata Ivanisvili"; Creator and Producer empty.
  - Built with `hyperref` options `hidelinks,hypertexnames=false`. For revision 1, four pdflatex passes give no warnings, no
    undefined references and no over- or underfull boxes, and the paper is still 15 pp. Auxiliary files removed.
  - The last line before the bibliography is the required acknowledgment line, verbatim. It is the only mention of companies
    or software agents in the paper and the code; this file does not repeat it.
- Sources: written from `targets/hinf-large/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md`). The numerics in `code_A/`, `code_audit/` and `code_blind/` are reported in Appendix A as
  evidence only. The companion paper `paper/large-spaces/main.tex` is cited as [CP], and its conventions are reused (quotation
  by part and line of `coe.tex`; preamble; bibliography entries [Ba2], [Bg], [dLKK], [Ki2], [Na] and [Ve], copied verbatim).
- md5: `main.tex` 27a3b64ef478e2bf1ef8c52288ccc326 (680 lines); `main.pdf` 4edc9258bd2255a510e5d24b8c6a179f.

## Required fixes (all applied)
- **λ = 0.** The paper never claims that the gradient is analytic at λ = 0. Lemma 4.2 and the paragraph after it,
  Theorem 4.1, Step 3 of Theorem 5.1, and Remark 4.10 all work with λ > 0 and pass to weak limits. Existence of a minimizer at
  λ = 0 is stated as unknown and is not used. (audit F1)
- **Exponent-2 reading withdrawn.** The small-dictionary stress test (constructor §6.2) is not reported. Remark 9.2 proves
  that, with only I(g), I(g') ≤ ½, the test-function estimate cannot beat b⁴log²(1/b). Appendix A reports the audit's
  1.25β⁴log²(1/β). (audit F2)
- **Conditional exponent 2.** Remark 9.3 states it as conditional, with a complete proof: if ‖g‖² + ‖g'_j‖² ≤ S uniformly,
  then C_*(β) ≤ (π/2)(1+S)β⁻². It says the existence of S is unknown, and that the minimizer numerics are weak evidence on one
  family only.
- **Kislyakov.** The reference is [Ki1], Trudy Mat. Inst. Steklov. 155 (1981), 77–94, Zbl 0506.42006, for the z^j case; the
  1988 Ann. Inst. Fourier paper [Ki2] is "see also". (audit F3)
- **H^p.** The bound is p-dependent: ‖F‖_{H^p} ≤ πβ⁻²/sin(π/p) ≤ (p/2)πβ⁻². Remark 7.2 proves that a p-uniform bound would
  give an H^∞ bound. The paper explicitly does not claim C_*(β) ≤ 3πβ⁻², and notes that 3πβ⁻² holds for ‖F‖_{H^p} only when
  p ≤ 9.24.
- **BMOA wording.** BMOA is presented as a weaker conclusion: Proposition 1.6, and "What does not work" item (1). (audit F4)
- **Novelty wording.** §1.6 says that the survey [Ve, §5.3] presents Nazarov's theorem and does not mention Hardy spaces,
  that no later work was found, that the z^j case is Kislyakov's, and that the theorems and the combination of ingredients are
  new as far as we can tell. (audit F6)
- **Interpretation choices A1–A7** of `NOTE.md` are stated in §1.2.
- **Constants recomputed** (`code/constants.py`): c₂ = 1.1394075 (the constructor's 1.139417 is a slip with no effect),
  K₀ = 90.4547, (π/2)K₀ = 142.086.

## Contents and status of the results
Numbering is that of the compiled paper.

| Item | Statement | Status |
|---|---|---|
| Question 1.1, (A1)–(A7) | Nazarov's question for countable Bessel systems with (B_ℝ) and (N_β); interpretation choices | as locked in `NOTE.md`, verified in `audit_hostile.md` |
| Thm. 1.2 | (B_ℝ) + (N_β) ⟹ F ∈ H^∞, ‖F‖_∞ ≤ (π/2)K₀β⁻⁴ < 143β⁻⁴, \|⟨F,ψ_j⟩\| ≥ a_j (also with \|Re⟨F,ψ_j⟩\|) | NEW as far as we can tell; verified (constructor Thm 3.1 / Cor 3.8; audit; blind) |
| Thm. 1.3 = Thm. 5.1 | disc algebra, every C > (π/2)K₀β⁻⁴; explicit form (π/2)K₀(1−2θ)^{−1/2}(1−η)^{−4}β⁻⁴ | NEW as far as we can tell; verified (constructor Thm 4.4; blind Thm 3 by a different route). The z^j case is Kislyakov 1981 |
| Thm. 1.4, Thm. 4.1, Lemma 4.9 | non-uniform: ‖F‖_∞ ≤ π/2, \|Re⟨F,ψ_j⟩\| ≥ a_j‖ψ_j‖_*⁴/K₀; finite form; passage to countable J | NEW as far as we can tell; verified (constructor Cor 3.10; blind Thm 1) |
| Cor. 1.5 | for (B_ℝ) systems: H^∞ large ⟺ A large ⟺ inf‖ψ_j‖_* > 0 | verified (audit F5, first half) |
| Lemmas 2.1–2.2, Remark 2.3, (F1)–(F2) | dual norm = L¹/H¹₀ distance, norming function, same over A; reduction to H²; necessity of (N_β) | classical / elementary |
| Lemmas 3.1–3.2 | properties of Φ(z) = φ(\|z\|), φ' = arctan; I, Bregman bound, I ≤ ½ ⟹ A(\|g\|) ≤ c₂ | elementary; verified |
| Lemmas 4.2–4.8 | partial minimization (λ > 0), splitting identity, sign maximization, Bregman term tested on H^∞, outer test function, integral bounds, key estimate | verified (constructor Lemmas 3.2–3.7, audit) |
| Remark 4.10 | the λ = 0 case: not claimed, not used | fix F1 |
| Remark 4.11 | variant with K = 77.47, i.e. (π/2)K ≈ 121.7β⁻⁴ | **mentioned without proof** (blind Thm 1), as permitted; not used |
| Remark 6.1 | special classes: bounded functions (‖ψ‖_* ≥ ‖ψ‖₂²/‖ψ‖_∞), inner functions, kernels (F = 1/β, trivial), z^j (Kislyakov) | (a) elementary, beyond the verified list (see below); (b) verified (trivial); (c) literature |
| Remark 6.2 | L¹ reading ‖ψ_j‖₁ ≥ β ⟹ ‖ψ_j‖_* ≥ cβ/log(e/β) ⟹ C ≲ β⁻⁴log⁴(e/β) | audit F5, second half: was a sketch; **proof completed here** (Kolmogorov weak (1,1)). Beyond the verified list (see below) |
| Prop. 7.1, Prop. 1.6 | complex L^∞ with πβ⁻²; F = P₊G with \|F(0)\| ≤ πβ⁻², Garsia norm ≤ πβ⁻², (H¹)*-norm ≤ πβ⁻², ‖F‖_{H^p} ≤ πβ⁻²/sin(π/p) | KNOWN IN SUBSTANCE (Nazarov + Riesz projection, constant 3π); constant π from blind Prop 4 / Cor 5, verified |
| Remark 7.2 | a p-uniform H^p bound would give an H^∞ bound; 3πβ⁻² not claimed | blind Cor 5; verified |
| Prop. 1.7 (proved in §8) | (a) C_*(β) ≥ (1+√5)/(2√2)β⁻¹ > 1.144β⁻¹ (Schwarz–Pick); (b) Nazarov's example: real coefficients force ‖F‖₂ ≥ (√2/π)β⁻², but (1+iz)/√2 works; (c) degree < k: ≤ √kβ⁻¹ via Ball's complex plank theorem | verified (constructor §4.2, blind §4) |
| Problem 9.1 | the order of C_*(β) | open |
| Remark 9.2 | Szegő-kernel example: Q(ψ,V) ≤ (e²π²/2)ε²log²(1/ε) ≤ 2e²π²b⁴log²(√2/b) | **beyond the verified list** (see below); numerics in `code/constants.py` |
| Remark 9.3 | conditional bound (π/2)(1+S)β⁻² | verified as conditional (constructor §4.3, audit) |
| Remark 9.4 | U(𝕋) not addressed; why the method does not transfer | informal remark; no claim |
| Remark 9.5 | link to K. Ball's question for Z = L¹/H¹₀ (cotype 2 by Bourgain): Theorem 1.2 gives Ball's conclusion for unit vectors whose upper 2-estimate comes from (B_ℝ) | **beyond the verified list** (see below) |
| Appendix A | numerics, evidence only | from `code_A`, `code_audit`, `code_blind`, `code/constants.py` |

## Items beyond the verified list (flagged for the paper audits)
1. **Remark 9.2**, the explicit Szegő-kernel upper bound with complete proof. It quantifies audit F2 and §5.2, where it was
   only a numerical observation. Choices: ε = 1−r ≤ 1/10, ℓ = ε log(1/ε), ℓφ(H) = ½. The proof uses the outer function h with
   \|h\|² = 1+V², point evaluation in H², the bound 1−ω ≤ (1−r²)/(4rℓ) < 1/L, and ℓ^{−2/L} ≤ e². `code/constants.py` checks the
   bound for 1−r = 10^{−k}, k ∈ {1,2,3,4,6,8,12,16}; the ratio to the bound is 0.011–0.049.
2. **Remark 9.5**, the Ball/Bourgain link. It uses the real-part form \|Re⟨F,ψ_j⟩\| ≥ a_j, which the proofs give. The
   attribution of "L¹/H¹ has cotype 2" to Bourgain, Acta Math. 152 (1984), was checked against two abstracts that credit that
   paper with it: Pisier, arXiv:math/9201228, and Trans. AMS 294 (1986), no. 2. The audit's literature report §6 item 5 names
   the same result.
3. **Remark 6.2**, the L¹ reading. The audit gave a sketch; the paper gives a complete short proof, but without explicit
   constants (absolute c, C₁).
4. **Real-part strengthening.** Theorems 4.1, 5.1 and Lemma 4.9 are stated with \|Re⟨F,ψ_j⟩\|. This is immediate from the
   sign inequality.
5. **Remark 6.1(a)**, bounded and inner systems; elementary.
6. **Remark 4.11** quotes the blind constants K = 77.47 and 121.7β⁻⁴ without proof, as instructed. Its one-sentence
   description of the variant follows blind_reconstruction H3: polynomial anti-analytic corrections of bounded degree, weak
   duality through Φ* = −log cos\|·\|, and an outer cutoff of the single minimizer.
7. **"What does not work" item (2)**, hard truncation. It is stated only as "we did not find a way …; the estimates we found
   lose a factor that grows as min a_j → 0". This is heuristic (constructor §5) and makes no claim.

## Weakened or not included
- The blind constants 77.47 and 121.7 are not proved in the paper: they appear as a remark, and the theorems use K₀.
- The sharpness example of the log loss in the L¹ comparison (audit §2: ψ = δ^{−1/2}P₊1_I) is omitted.
- Constructor §6.2 (the stress test) is omitted.

## References
Twelve items. Bibliographic data were checked against primary sources (kept in `/tmp`, not in the repository) or taken from
the audited companion paper.
- [Ba1] Ball, *The complex plank problem*, Bull. London Math. Soc. 33 (2001), no. 4, 433–442, DOI 10.1017/S002460930100813X
  (Crossref). The statement used (finitely many unit vectors, Σt_j² = 1) was checked in the survey source.
- [Ba2] Ball, Handbook survey (2001), §3.4: copied from [CP].
- [Bg] Bang, Proc. AMS 2 (1951), DOI 10.1090/S0002-9939-1951-0046672-4 (Crossref).
- [Bo] Bourgain, Acta Math. 152 (1984), no. 1–2, 1–48, DOI 10.1007/BF02392189 (Crossref; zbMATH 0574.46039).
- [CP] the companion paper; cited for its Lemma 2.1 and Section 6 (numbering checked in its PDF).
- [dLKK]: from [CP].
- [Ga] Garnett, *Bounded Analytic Functions*, revised first ed., GTM 236 (2007), DOI 10.1007/0-387-49763-3. Cited by chapter
  only: II (outer functions), III (Kolmogorov), IV (duality), VI (BMO, Garsia norm).
- [HV] Hollenbeck–Verbitsky, J. Funct. Anal. 175 (2000), no. 2, 370–392, DOI 10.1006/jfan.2000.3616 (Crossref).
- [Ki1] Kislyakov, Trudy Mat. Inst. Steklov. 155 (1981), 77–94, Zbl 0506.42006 (zbMATH). The content claim is from the audit's
  literature report.
- [Ki2]: from [CP].
- [Na] Nazarov: from [CP]; quotations re-checked line by line.
- [Ve] Verreault, Bull. LMS 58 (2026), e70230: from [CP] (§5.3: Nazarov's theorem; no Hardy spaces).

## Code
`code/constants.py` (single-threaded, under 1 s) recomputes c₁, c₂, K₀, (π/2)K₀, the cutoff 16√2c₂/e, the blind K, and
(1+√5)/(2√2), and checks the bound of Remark 9.2. Its output is in `code/constants_output.txt`; the folder is 12 KB.

## Status
**Awaiting paper audits** (draft written 2026-12-08 02:00 UTC; no git operations performed).
