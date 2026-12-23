# Status — paper/schwartz-interpolation

- Target: schwartz-interpolation (P138-Q1; problem N163). The question is whether, for supercritical pairs (Λ, M), the
  interpolation formula f = Σ f(λ)a_λ + Σ f̂(μ)b_μ of Kulikov, Nazarov and Sodin, *Fourier uniqueness and non-uniqueness pairs*
  (J. Math. Phys. Anal. Geom. 21 (2025), no. 1, 84–130; arXiv:2306.14013), can be chosen with functions a_λ, b_μ independent of s
  and convergent in the topology of 𝒮.
  - The paper quotes the authors' sentence verbatim from §2.2, the paragraph after Corollary 2.2: journal p. 90, p. 8 of the only
    arXiv version, `data/src/P138/main.tex` lines 539–540.
  - It states KNS Definitions 1.2 and 1.6, Claim 1.7, Theorem 1.8 (with its regularity clause, quoted) and Lemma 3.1 with
    their hypotheses, and paraphrases Corollaries 2.1 and 2.2. It uses the journal numbering and gives the arXiv numbers.
  - It notes the misprint in the norm of KNS Definition 1.5 (Remark 3.1). The misprint is in both versions, and the intended norm
    is confirmed by the last display of KNS §6.1 and by §6.3.
- Answer, with the scope of `targets/schwartz-interpolation/AUDIT.md` (coordinator's conclusion, 03:09 PT): **YES, for every
  supercritical pair.**
  - There are a_λ, b_μ ∈ 𝒮, independent of s, such that for every f ∈ 𝒮 the formula holds with absolute convergence in 𝒮
    (Theorem 1.1(i)).
  - The synthesis map 𝔯(Λ ⊔ M) → 𝒮 is continuous (iii), with polynomial bounds ‖a_λ‖_{H_s} ≤ C(1+|λ|)^N (ii).
  - The formula also holds on H_{s′}, converging unconditionally in H_s (iv).
  - For separated pairs this is equivalent to the range of the sampling map being complemented in 𝔯(Γ) (Theorem 1.2). This proves
    the Cassese–Ramos conjecture [CR, Conjecture 4.5], "KNS-frame". For separated pairs, (i) alone already implies (iii)
    (Remark 8.2, added in the revision; flagged for both referees), so (i) alone is equivalent to complementedness, as the abstract
    says.
  - The proof is not constructive.
  - **Open:** a tame version with controlled loss s′ − s (Question 10.1), explicit dual functions (Question 10.2), and critical
    pairs (Question 10.3).
  - The abstract, §1.2 and §10 all say this.
- Paper: `main.tex` / `main.pdf`, **20 pp.**, titled "Schwartz-convergent Fourier interpolation for all supercritical pairs".
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). The PDF Author is "Curated by Paata Ivanisvili", and
    Creator and Producer are empty. The preamble is taken from `paper/polygon-lebesgue/main.tex`.
  - Built in /tmp with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. The paper
    directory contains no auxiliary files.
  - The only mention of companies or software agents is the required last line before the bibliography, in an unnumbered
    Acknowledgments subsection.
- Written from `targets/schwartz-interpolation/`: `NOTE.md`, `AUDIT.md`, `constructor_A.md` (with the post-audit fixes F1–F5),
  `audit_hostile_1.md`, `audit_hostile_2.md`, `blind_reconstruction.md`, `blind_reconstruction_L2.md` and `level2_statements.md`.
  - The architecture (§§2–4, 7, 8) is that of `constructor_A.md` §2 and §5–§6 and of the level-2 statements. It includes fix F3
    (wording of the splitting theorem, Meise–Vogt 30.1) and fix F5 (nuclearity via Hilbert–Schmidt inclusions, Lemma 3.10).
  - The lower frame bound (Theorem 5.4, "Lemma A") follows the level-2 blind reconstruction's route, which replaces KNS's
    additive constant (KNS Claim 6.2) by the homogeneous bound (5.6) with the parameter choice 2ασ³ = 1 − ε.
    - It does not follow the constructor's route, which replaces the additive constant by D_δΦ(1).
    - Both routes were found valid: the constructor's by hostile audit 2, and the homogeneous replacement by the level-2 blind
      reconstruction (AUDIT caveat (ii)).
    - Remark 5.5 lists the three changes from KNS §6.1; only changes (1) and (2) are needed for uniformity, since KNS Claim 6.1
      already holds uniformly over 𝔠_θ (audit 2, R1).
  - The class 𝔠_θ is defined with Φ(0) = 0 (AUDIT caveat (i)).
  - §9, on the Cassese–Ramos example, makes hostile audit 1's finding analytic. That audit found that the proof fails there at
    exactly two steps, the regularity clause and the analogue of Lemma B, the second with a numerical ratio of about 0.7 τ^{−1/2}.
  - Literature tags: Theorems 1.1 and 1.2 are "new as far as we can tell" (hostile audit 1's literature check). The quantitative
    uniqueness theorem, the s-dependent formulas and Claim 1.7 are credited to KNS. The equivalence with complementedness
    ([CR, Corollary 4.2]), the frame language, the conjecture and the 𝒟([0,2π]) example are credited to Cassese and Ramos.
- Not used: the level-1 blind reconstruction's alternative route (phase-space coordinates and an Egorov-type lemma; INCONCLUSIVE).

## Contents and status of the results
Numbering is as in the compiled paper.
- "Verified" refers to `AUDIT.md`: two hostile audits plus a blind reconstruction. **The blind reconstruction was at level 2**: the
  reconstructor received the statements, without proofs, and reproved each one. A level-1 attempt was inconclusive.
- Constructor and level-2 numbering is given in brackets.
- "BEYOND" means beyond the verified list; these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1, Remark 3.1 | Verbatim KNS quote and location; norm misprint in KNS Def. 1.5 (both versions) | from the source; misprint and the §6.1 evidence noted in NOTE.md. BEYOND: the extra evidence from KNS §6.3, and the remark that both versions have it (checked by me in both PDFs) |
| Thm 1.1 (i), (ii), (iv) | S-independent a_λ, b_μ ∈ 𝒮; absolute 𝒮-convergence; polynomial bounds; formula on H_{s′} converging in H_s | verified (Main Theorem; C1 = Prop. 2.2). BEYOND: the explicit exponent N = ((2s′−1)max(p,q)+1)/2 |
| Thm 1.1 (iii) | Continuous synthesis map 𝔯(Λ ⊔ M) → 𝒮, also for non-separated pairs | verified for separated pairs; the restriction argument for non-separated pairs (R1 plus zero functions) is BEYOND, but routine |
| Thm 1.2 | For separated pairs, T(𝒮) is complemented in 𝔯(Γ); this is [CR, Conj. 4.5] | verified (Main Theorem, equivalent form; C8) |
| Def. 2.1, Lemmas 2.2–2.4 | (DN), (Ω); invariance under change of fundamental system and isomorphism; 𝔰 has (DN) (k₀ = 1) and (Ω) (Hölder); 𝒮 ≅ 𝔰 [ReSi, Thm V.13] | standard (level-2 fact S4); the written proofs of Lemmas 2.2 and 2.3 are BEYOND |
| Thm 2.5 | Splitting theorem for Fréchet–Hilbert spaces [MV, Thm 30.1]; nuclear case from the Vogt–Wagner lifting theorem [VW, Satz 1.4] with [V77] (audit 1, R2) | cited; wording checked by hostile audit 1 (fix F3); hypotheses verified (C3) |
| Lemma 2.6 | Sequence K-functional: ½Σ min(ω₀, τ²ω₁)\|y\|² ≤ K² ≤ 2Σ min(…)\|y\|² | standard; used in the verified Thm 5.2. BEYOND: the two-sided form with constants ½ and 2 |
| Lemmas 3.2–3.4 | 𝓗, H_s Hilbert; point evaluations ≤ √(2π)‖f‖_{H_s}; C_c^∞ dense in H_s; ∩H_s = 𝒮 with the same topology | standard (level-2 facts F2, S1, S2); written proofs BEYOND |
| Def. 3.5, Lemma 3.6, Thm 3.7, Cor. 3.8, Lemma 3.9 | KNS Def. 1.6, Claim 1.7, Theorem 1.8 with regularity clause, Lemma 3.1 | cited; statements checked in the journal PDF, arXiv PDF and TeX |
| Lemma 3.10 | Counting, σ_Γ < ∞, E = 𝔯(Γ) nuclear Fréchet–Hilbert via Hilbert–Schmidt inclusions | verified (level-2 fact S3; fix F5) |
| Remark 3.11 | \|λ_j\| ≍ \|j\|^{1/p}, so E is the space 𝔰 ⊕ 𝔰 of [CR] | BEYOND |
| Lemma 3.12 | Symmetry (Λ, M, p, q) → (M, −Λ, q, p) | verified (R2) |
| Lemma 4.1, Prop. 4.2, Lemma 4.3 | Structure of T; complemented ⟹ (i)–(iv); quotient norms q_s, E/X nuclear Fréchet–Hilbert, X ∈ (Ω) | verified (level-2 Lemma 2.1, Prop. 2.2 = C1, Lemma 2.3 = C2 with fix F5) |
| Def. 4.4, reverse inequality | (k₀, m)-K-closedness; K(τ, Tu) ≤ max(C_{k₀}, C_m)^{1/2} K(τ, u) | verified (level 2) |
| Prop. 4.5, Cor. 4.6 | K-closedness ⟹ (DN) of E/X with dominating norm q_{k₀}, constant (1+4CC_{k₀}^{1/2})(1+4CC_m^{1/2}); hence X complemented | verified (C4, level-2 Prop. 2.5, Cor. 2.6) |
| Remark 4.7 | (DN) of E/X is necessary | verified (level-2 necessity remark) |
| Def. 5.1, Lemma 5.2 | Class 𝔠_θ (C¹, convex, non-decreasing, Φ(0) = 0, t^{−θ}Φ non-increasing); (P1)–(P5) | verified (constructor §3; AUDIT caveat (i)) |
| Lemma 5.3 | Localized Poincaré–Wirtinger (localized KNS Lemma 3.4(i)) | verified (level-2 Lemma 3.1); the hypothesis on Γ made explicit, see item 10 below |
| Thm 5.4, Remark 5.5 | Lower frame bound uniform over 𝔠_θ, with finite sets F_Λ, F_M ⊂ [−2K−1, 2K+1] | verified (Lemma A: hostile audit 2 VALID, level-2 blind VALID). BEYOND: this write-up (blind-L2 route, the parameters and (K1)–(K3), F_Λ = h_aℤ ∩ [−2K−1, 2K+1], C₁ = C_εθσ^{6θ−1}, C₂ = C_εaθσ^{6aθ−1}, C_A = C₂/(σ(σ−1))) and Remark 5.5 |
| Lemma 6.1, Thm 6.2 | Moderate weights; K(τ, u; H_{k₀}, H_m) ≤ C_B N_τ(u) (phase-space cutoff) | verified (Lemma B: hostile audit 2 VALID, level-2 blind VALID). BEYOND: the explicit constants τ₀, D_χ, n, C₃, C₄, C₅, C_B |
| Lemma 7.1 | Convex model Φ_τ ∈ 𝔠_{θ₁} with min ≤ Φ_τ ≤ (θ₁/θ₀) min | verified (Lemma 5.1) |
| Thm 7.2 | (k₀, m)-K-closedness for all s₀ ≤ k₀ < m | verified (Thm 5.2). BEYOND: the explicit constant C₆ |
| §8 | Proofs of Theorems 1.2 and 1.1 | verified (Main Theorem; R1) |
| Remark 8.1 | Extension to the dilation-invariant condition A^{1/p}B^{1/q} < ½ of KNS Remark 1.4 | BEYOND |
| Remark 8.2 | For separated pairs, (i) of Thm 1.1 implies (iii) (closed graph theorem, Gaussian test functions, σ_Γ < ∞) | NEW in the revision (audit 1, R4 option (b)); needs confirmation by both referees (item 15 below) |
| §9 (a)–(c) | Analogues in the 𝒟([0,2π]) example: frame bounds at every level, range ≅ 𝔰 with (DN) and (Ω), analogue of Thm 5.4 | from [CR, §6.2] and hostile audit 1 |
| Prop. 9.1 | u_N = sin^{2N}(x/2) ∈ H₀^{2N} \ 𝒟 with finitely supported Gu_N; so no q_s is a norm, the quotient lacks (DN), and X_CR is not complemented | non-complementedness is [CR, §6.2]; the failure of the regularity clause was found by hostile audit 1. BEYOND: this explicit proof |
| Prop. 9.2 | u = sin x·1_{[0,2π]}: K(τ, Gu) ≤ √2 τ, while K(τ, u; H₀¹, H₀²) ≥ ¼τ^{1/2} for 0 < τ ≤ 1 | BEYOND (hostile audit 1 had the rate τ^{−1/2} numerically only) |
| §9, paragraph after Prop. 9.2 | K-closedness implies the regularity clause | BEYOND |
| §9, last paragraph; §10.1 | No criterion depending only on the isomorphism class of the range decides complementedness; where supercriticality enters | commentary (follows from Thm 1.2 and [CR, §6.2]) |
| §10 | Questions 10.1–10.3 (tame version, explicit duals, critical pairs) | open (C9 of NOTE; constructor §7.3) |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Remark 8.1: Theorem 1.1 extends, by dilation (tΛ, t^{−1}M), to pairs whose limits superior A, B in (1.1) satisfy
   A^{1/p}B^{1/q} < ½ (the condition of KNS Remark 1.4).
2. Remark 3.11: for separated supercritical pairs |λ_j| ≍ |j|^{1/p} and |μ_j| ≍ |j|^{1/q}, so E = 𝔯(Γ) is the space 𝔰 ⊕ 𝔰 of
   [CR, §4].
3. Proposition 9.1: u_N = sin^{2N}(x/2)·1_{[0,2π]} lies in H₀^{2N} \ 𝒟 and Gu_N is finitely supported. Hence no quotient seminorm
   q_s on s(ℤ)/X_CR is a norm, s(ℤ)/X_CR lacks (DN), and X_CR is not complemented. This re-proves, inside the paper's scheme, part
   of what [CR, §6.2] shows by the Borel map.
4. Proposition 9.2: for u = sin x·1_{[0,2π]}, K(τ, Gu; ℓ²(⟨n⟩²), ℓ²(⟨n⟩⁴)) ≤ √2 τ for τ > 0 and K(τ, u; H₀¹, H₀²) ≥ ¼τ^{1/2} for
   0 < τ ≤ 1. So G is not (1, 2)-K-closed, and any K-closedness constant on [τ, 1] is at least τ^{−1/2}/(4√2). The script supports
   numerically that the exponent ½ is sharp; the paper does not claim this.
5. §9: (k₀, m)-K-closedness of the sampling map implies the regularity clause (u ∈ H_{k₀}, Tu ∈ ℓ_m ⟹ u ∈ H_m), by a weak
   compactness argument. The paper also applies this to the Cassese–Ramos example.
6. Lemma 2.2 (invariance of (DN) and (Ω) under change of fundamental system and under isomorphism; (DN) passes to closed
   subspaces) and Lemma 2.3 (𝔰 has (DN) with k₀ = 1 and m = 2k − 1, and (Ω) by Hölder). Both are standard; the proofs are written
   out here.
7. Theorem 1.1(iii) for non-separated pairs (restriction 𝔯(Λ ⊔ M) → 𝔯(Λ′ ⊔ M′)), and the explicit exponent
   N = ((2s′−1)max(p,q)+1)/2 in Theorem 1.1(ii).
8. Theorem 5.4 as written, via the blind level-2 route:
   - the parameters ε = (1−2α)/2 and σ = ((1+2α)/(4α))^{1/3};
   - the choice of K by (K1)–(K3);
   - the auxiliary sets F_Λ = h_aℤ ∩ [−2K−1, 2K+1] with h_a = (1−ε)/(2σ²K^a);
   - the homogeneous bound (5.6);
   - the constants C₁ = C_εθσ^{6θ−1}, C₂ = C_εaθσ^{6aθ−1} and C_A = C₂/(σ(σ−1));
   - Remark 5.5's comparison with KNS §6.1, including that KNS's absorption of the additive constant is not uniform over 𝔠_θ.
9. Lemma 2.6 in two-sided form, with constants ½ and 2.
10. Lemma 5.3 as written. This is the level-2 Lemma 3.1, with the hypothesis that Γ has no finite accumulation point made explicit.
11. Theorem 6.2's explicit constants:
    - τ₀ = 2^{−max(p,q)δ/2};
    - D_χ = ∫⟨z⟩^{max(p,q)m}|χ̂(z)| dz;
    - n = the least integer ≥ pδ + qk₀ + 1;
    - C₃ = c_n² 4^{n+1} 2^{qk₀+1+pδ} 4^{2qk₀−2n+1}, and C₄, C₅;
    - C_B = √2 max(τ₀^{−1}, C₄^{1/2} + C₅^{1/2}).
12. Lemmas 3.3 and 3.4 (C_c^∞ is dense in H_s; ∩_{s≥s₀} H_s = 𝒮 with the same topology), and Lemma 3.2. These are standard
    (level-2 facts S1, S2 and F2); the proofs are written out here.
13. Theorem 7.2's explicit constant C₆, and the pointwise inequality min(1, τ²)w_{k₀} ≤ min(w_{k₀}, τ²w_m) used to absorb the
    auxiliary points at the single level k₀.
14. Remark 3.1's additional evidence for the misprint: the weights in KNS §6.3 (the final display of §6.1 is already cited in
    NOTE.md). Both versions of KNS print the same norm.
15. Remark 8.2 (added in the revision, from audit 1's R4 option (b)): for separated pairs, clause (i) of Theorem 1.1 implies
    clause (iii). Hence (i) alone is equivalent to complementedness, as the abstract says. To be confirmed by both referees.

## References
Sixteen items ([Pi] added in the revision, audit 1's O2).
- Checked against sources downloaded to /tmp (not in the repository):
  - [KNS]: the journal PDF (J. Math. Phys. Anal. Geom. 21 (2025), no. 1, 84–130, doi:10.15407/mag21.01.04; header of the PDF) and
    the arXiv PDF (arXiv:2306.14013, the only version, per the arXiv API).
    - The quote is on journal p. 90 and arXiv p. 8.
    - The numbering correspondences were checked in both versions: Definition 1.6 = 4, Claim 1.7 = 1, Theorem 1.8 = 2,
      Corollaries 2.1, 2.2 = 1, 2, Lemma 3.1 = 1 and Lemma 3.4 = 3.
    - Also checked: Definition 1.5 (the misprint, in both versions), Remark 1.4 (the dilation condition), Claim 6.2 (the additive
      constant), Lemma 6.3 (Duffin–Schaeffer), the regularity clause after Theorem 1.8, and the last display of §6.1.
  - [CR]: the arXiv TeX source and PDF (arXiv:2503.15733, only version v1, per the arXiv API). Checked:
    - Theorem 1.2 (even Schwartz functions, |ε_n| < c(1+n)^{−5/4−δ});
    - Theorem 1.3 (both sequences even, D > 7/2, c small);
    - Definition 2.3, Proposition 4.1, Corollary 4.2 and Conjecture 4.5 (quoted verbatim);
    - §6.2: the quote "seems to be out of reach with our current methods", the 𝒟([0,2π]) example, the Borel map, the quotient
      ℂ^ℕ, and the remark that the example contradicts [PST, Corollary 5.4];
    - the bibliography entry of [PST] (their [40]).
- Bibliographic data checked on Crossref: [RV] Publ. IHÉS 129 (2019) 51–81; [RS1] JEMS 24 (2022), no. 12, 4327–4351; [RS2] Anal.
  PDE 16 (2023), no. 10, 2327–2384; [Ra] 9ECM, EMS Press 2026, 975–990; [VW] Studia Math. 67 (1980), no. 3, 225–240; [V77]
  Math. Z. 155 (1977) 109–117; [PV] Math. Z. 219 (1995) 141–161; [Pi] Pacific J. Math. 155 (1992), no. 2, 341–368. That [Pi]
  defines "K-closed" by K_t(x; S₀, S₁) ≤ C K_t(x; A₀, A₁) was checked in the paper's text on the publisher's site; Janson,
  Ark. Mat. 31 (1993) 307–338, Remark 2.1, credits the term to Pisier.
- Checked with the arXiv API (authors, title, year): [BBRSS] arXiv:2512.18677; [Ly] arXiv:2509.17600.
- [MV] Theorem 30.1 (Fréchet–Hilbert splitting theorem) and Chapters 28–29:
  - the wording follows hostile audit 1's check against Meise–Vogt 30.1 and Vogt's survey, Theorems 6.1–6.2 (`audit_hostile_1.md`),
    plus web-search evidence;
  - I could not open the book's pages myself (the publisher's page was blocked).
- [ReSi] Theorem V.13 (Hermite expansion, 𝒮 ≅ 𝔰): numbering confirmed by web search only.
- [BL] Chapter 3 (K-functional): standard; not re-inspected.
- [PST]: cited as in [CR]'s bibliography; the paper itself was not inspected. The paper cites it only through [CR]'s remark.

## Reproducibility (`code/`)
`code/check_elementary.py` runs single-threaded in about 5 s (numpy, scipy). Its output is `code/check_elementary.txt`: 22 of 22
checks pass. Evidence only; every checked statement is proved in the paper. It checks:
- the elementary inequalities (1.4) and (1.5), Lemma 6.1(a), and the two-sided Lemma 2.6 (with the exact sequence K-functional,
  computed along the Pareto curve);
- Lemma 7.1 and (P1)–(P3) for Φ_τ (bounds, convexity, monotonicity of t^{−θ₁}Φ_τ, C¹ at t_*), and that the KNS weights Φ_T lie in 𝔠_θ;
- (5.3), Steps 1(i) and 1(ii) of Theorem 5.4, facts (B1)–(B4) of Theorem 6.2, the bookkeeping for C₃ and the signs of its
  exponents, and the exponent identities in Steps 4–5 of Theorem 7.2;
- the §1.1 example (both limits equal a/2), and the choice of dilation in Remark 8.1;
- §9: the Fourier coefficients of sin x and of sin^{2N}(x/2), ‖Gu‖² = 2, and the elementary inequalities in Proposition 9.2.
  Separately, as evidence that the paper does not claim, an explicit splitting gives
  (‖u₀‖_{H¹} + τ‖u₁‖_{H²})/τ^{1/2} → 5.02, so the rate τ^{1/2} in Proposition 9.2 is sharp.

## Status
**FINAL** (passed two independent paper audits; both round-1 re-reviews PASS on main.tex md5 3fd4b061…, main.pdf md5 0b39d053…, 20 pp.,
including the new Remark 8.2, verified by both referees).
- Current files: `main.tex` md5 3fd4b061f80db89b2baa4704ecdea1f5 and `main.pdf` md5 0b39d05307f189723c2973d69e16b929 (20 pp.),
  plus `STATUS.md`, `REVISIONS.md`, `code/check_elementary.py` and `code/check_elementary.txt` (code unchanged).
- Every required change of both audits is applied: audit 1 R1–R4 and audit 2 R1–R2.
  - R4 was done by option (b), adding the closed-graph argument as the new Remark 8.2 with a pointer in §1.2; the abstract is
    unchanged.
  - Remark 8.2 is a strengthening, flagged for both referees: for separated pairs, (i) alone implies (iii).
- Optional changes:
  - Applied: audit 1's O1 and O2 (Pisier credit for "K-closed", new reference [Pi]), and audit 2's O2 and O3.
  - Applied in part: audit 2's O1, wording only; its added reverse inequality would be a new statement.
  - Audit 2's O4 is superseded by audit 1's R2.
- Rebuilt in /tmp with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes.
  - The metadata, the author line and the acknowledgment line are unchanged.
  - The paper directory contains no auxiliary files.
- Neither the writer nor the reviser ran a git write command.

## Audits
- 2026-12-07 03:54 PT: paper audit 1 (bc-7d69ed9a…) and paper audit 2 (bc-9fdd38ff…) launched (time box ~3 h, incremental saving). Blind checks of the
  statements beyond the verified list, derived before reading the paper's proofs: audit 1 items 1, 2, 6, 7, 9, 10, 12, 14; audit 2 items 3, 4, 5, 8,
  11, 13.
- 2026-12-07 04:27 PT: paper audit 2 finished (`AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS**. Blind checks, derived before reading the proofs:
  items 3 (Prop. 9.1), 4 (Prop. 9.2), 5 (K-closedness ⟹ regularity clause), 11 (Theorem 6.2, every printed constant correct), 13 (Theorem 7.2)
  VALID; item 8 (Theorem 5.4 via the level-2 route) VALID WITH FIXES (wording). Other proofs correct; citations and the KNS quotation verbatim
  (Meise–Vogt 30.1, the Vogt–Wagner attribution and Reed–Simon V.13 checked against secondary sources only); clean build, PDF matches a fresh
  build; metadata fine; code 22/22. Required: R1 (l. 650, Remark 5.5) "Three changes make the constants uniform" overstates — only changes (1)
  and (2) are needed (KNS Claim 6.1 already holds uniformly over 𝔠_θ); R2 (STATUS.md ll. 60, 107) N without the ceiling, as the paper states
  (l. 85) and proves (Prop. 4.2(ii)). Optional O1–O4. Paper audit 1 pending.
- 2026-12-07 04:30 PT: paper audit 1 finished (`AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS** — all proofs correct incl. the verified core; main
  theorem worded as verified; clean build; code 22/22. Blind checks: items 1, 2, 7, 9, 10, 12, 14 VALID; item 6 VALID WITH FIXES. Required (text
  only): R1 (l. 196) y∘A⁻¹ → y∘A; R2 (l. 232) Vogt–Wagner Satz 1.4 assumes every space of the sequence nuclear (splitting with [V77]); R3 (l. 116)
  the paraphrase of [CR, Cor. 4.2] must keep its second condition (absolute convergence of the synthesis series); R4 (abstract) clause (i) alone
  ⟺ complementedness is proved in the body only with (iii) — reword or add the closed-graph argument (texts in the report). Optional: O1 (= audit
  2's R2), O2 credit Pisier for "K-closed". Reviser launched.
- 2026-12-07 04:41 PT: revisions applied (`REVISIONS.md`): audit 1 R1 (l. 196), R2 (l. 232), R3 (l. 117), R4 by option (b) — new Remark 8.2
  (ll. 846–856, for separated pairs (i) ⟹ (iii)) with a pointer at l. 106, flagged as a strengthening for both referees, abstract unchanged; audit 2
  R1 (l. 650) and R2 (STATUS.md ceiling removed). Optional: audit 1 O1, O2 (Pisier credit at l. 470, new [Pi]) and audit 2 O2 (l. 333), O3 (l. 64)
  applied; audit 2 O1 applied in part (l. 896, wording only); audit 2 O4 superseded by audit 1 R2. main.tex md5 3fd4b061f80db89b2baa4704ecdea1f5,
  main.pdf md5 0b39d05307f189723c2973d69e16b929 (20 pp.). Awaiting confirmation by both referees.
- 2026-12-07 04:52 PT: paper audit 2 re-review (round 1, main.tex md5 3fd4b061…): **PASS** — Remark 8.2 VALID (separation is used only where the sum
  σ_Γ must be finite; clause (i) alone gives complementedness, as the abstract claims); all required changes of both reports applied correctly;
  Vogt–Wagner Satz 1.4 checked in the original; clean three-pass build (20 pp.), PDF current, metadata and writing rule fine. Optional: l. 117
  could say "for separated pairs". Paper audit 1 re-review pending.
- 2026-12-07 04:53 PT: paper audit 1 re-review (round 1, main.tex md5 3fd4b061…): **PASS** — Remark 8.2 valid and fully proved (closed graph theorem,
  the two Gaussian test functions, σ_Γ < ∞ from Lemma 3.10(a); separation enters only through σ_Γ; nothing claimed for non-separated pairs);
  all required changes applied in full (l. 232: Satz 1.4's hypothesis — exact sequences of nuclear Fréchet spaces; l. 117: the absolute-convergence
  condition of [CR, Cor. 4.2] restored); clean build, PDF current, metadata fine. Status: **FINAL** (passed two independent paper audits).

**Acknowledgments (22 December 2026, 21:59 PT).** The earlier acknowledgment sentence is replaced by the standard one. Nothing else changed: the texts of the old and the new PDF were compared word by word. `main.tex` md5 b6b1eab8abd4c4dc8591a151df16eded (before: 3fd4b061f80db89b2baa4704ecdea1f5), `main.pdf` 20 pages, md5 f0d1ee3460fbca2d7274d2b49a092685 (before: 0b39d05307f189723c2973d69e16b929); four runs, clean log. Checksums further up belong to earlier versions. The paper stays FINAL.
