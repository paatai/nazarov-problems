# Status — paper/semi-one-sided

- Target: semi-one-sided (P005-Q5; problem N134). The question is whether the factor log ab in Nazarov's semi-one-sided uniqueness
  theorem can be removed, i.e. whether e^{Cab} suffices. Source: F. L. Nazarov, *Local estimates of exponential polynomials and their
  applications to inequalities of the uncertainty principle type*, Algebra i Analiz 5 (1993), no. 4, 3–66; St. Petersburg Math. J. 5
  (1994), no. 4, 663–717. Theorem 2.4 has the rate e^{97ab log ab}, and Nazarov remarks that 97 can be replaced by 1 + ε, "but this is
  of no value because even the logarithmic factor might have been superfluous".
  - Theorem 2.4 and the remark are quoted verbatim in §1.1 from `data/pdf/arch_paper.tex`, lines 2339–2365 (end of §2.3), the
    location given in `targets/semi-one-sided/NOTE.md` §1. This file is the author's English AMS-TeX file dated 28 December 1992,
    identical to the archived copy cited in the bibliography.
  - §1.1 also explains that "\S4", "\S5" in the quote are §2.4, §2.5, and that "Theorem 2.3" is printed as Corollary 2.3.
  - Question Q5 is stated as Problem Q in §1.2, in terms of α_f(a) and β_f(b).
- Answer, with the scope of `targets/semi-one-sided/AUDIT.md`: **PARTIAL. Q5 is open.** It is reduced to the missing lemma (L\*),
  which is stated for n ≥ 1.
  - The logarithm is removed when the far part of f̂ on ℝ₋ is controlled by its actual L² tail, and for decreasing pointwise majorants
    (Theorem A, Corollaries A.1–A.2, C > 48 log 2). This is of low novelty.
  - The logarithm is removed for boundedly many η-adic scales (Theorem C, Corollary D.2), and replaced by log log ab when the spectrum
    stays polynomially close to the origin (Corollary D.1, C₀ > 1600).
  - Theorem 2.4 holds with every C > 64 (Corollary B.1). C > π is necessary (Proposition 1.1). (L\*) implies Q5 (Proposition 8.1).
  - The abstract ("this paper gives a partial answer"), §1.6 ("We do not answer Problem Q") and §9 all say this.
- Paper: `main.tex` / `main.pdf`, revision 1, **16 pp.**, titled "On the logarithmic factor in Nazarov's semi-one-sided uniqueness
  theorem".
  - md5 (revision 1): `main.tex` df86c0547260a22048075401f5919e22; `main.pdf` 7057deef818de5d876541f81bdec5947.
  - Audited version (first draft): `main.tex` 284332af827ab2a2163b243e764045f0; `main.pdf` 35274c98e2709d6482f6c3ecb97c709f; 16 pp.
    The changes are listed in `REVISIONS.md`.
  - Structure:
    - §1 Introduction: the question with the verbatim quote; reformulation and Problem Q; results; where the logarithm comes from;
      known results and credit; scope and organization.
    - §2 Preliminaries: notation and H² facts; rearrangements; random periodization; two disc estimates; the reduction lemma.
    - §3 The Gaussian threshold. §4 The near window: Theorem A. §5 Nazarov's step and the far part: Theorem B.
    - §6 One far scale: Theorem C, with the Euler-operator lemma. §7 Several scales: Theorem D. §8 The missing lemma.
    - §9 Summary and open questions; Acknowledgments; 11 references.
  - Author line is exactly "Curated by Paata Ivanisvili" (amsart, `\author{\NoCaseChange{...}}`), with no affiliation, address or
    email. PDF Author is "Curated by Paata Ivanisvili" (checked with `pdfinfo`), with Creator and Producer empty. hyperref is loaded
    with `hidelinks,hypertexnames=false`, and the preamble follows `paper/zygmund-exponent/main.tex`.
  - Revision 1 was built with three pdflatex passes (in /tmp; the PDF was copied): no warnings, no undefined references, no over- or
    underfull boxes. No auxiliary files are in the directory.
  - The only mention of companies or software agents is the required last line before the bibliography, unchanged in revision 1
    (checked by grep over `main.tex`, `STATUS.md`, `REVISIONS.md` and `code/`).
- Written from `targets/semi-one-sided/` (`NOTE.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`, `AUDIT.md`)
  and the source `data/pdf/arch_paper.tex`.
  - All nine hostile-audit fixes are built in:
    1. (L\*) is stated for n ≥ 1, with the remark that n = 0 fails (N = 0, h ≡ 1, |F| = ½, ρ = 2^{−1/2}; F and ρ named in
       revision 1, optional 1-P2). In Proposition 8.1(c) the case of an empty head (s = 0) is covered by applying (L\*) with
       n = max(s, 1); this is allowed because (L\*) asks for at most n nonzero coefficients. The audit suggested Proposition 3.0 or
       Jensen instead; both routes work (see item 9 of the list below).
    2. Lemma 5.1(ii) (constructor Lemma 4.0(ii)) uses the identity log(μ_N/2) = log(1 − t/2) + (1/t − 1) log(1 − t) =
       −1 + Σ_{j≥2} t^j(1/(j(j+1)) − 1/(j2^j)), with t = 2/(N + 1). The case N = 1 (μ₁ = 1) is treated separately.
    3. Propositions 4.1, 5.3 and 6.3 and Theorem D (constructor Propositions 3.0, 4.2, 5.2 and Theorem D) hold for every δ at or
       above the defining quantity, up to ½ (for Proposition 5.3: 0 < δ ≤ 1/20, since its bound contains log(1/δ); δ > 0 added in
       revision 1, 1-M1a). The reduction Lemma 2.6 is stated this way. In Propositions 4.1, 6.3 and Theorem D the case δ = 0 follows
       because the bounds tend to 0 as δ → 0 (paragraph after Lemma 2.6, reworded in revision 1, 1-M1b).
    4. Remark 8.4 (the 1/n! counterexample) uses the limit (C(1 + ½ log N))^{N−1}/(N − 1)! → 0, for every fixed C.
    5. The constructor's §8 numerics are not reproduced. The paper makes no numerical claim about the head problem, so the wording fix
       about lacunary values, and the caveat that (L\*_A) needs A > π, are not needed.
    6. Corollary D.1: the number of occupied scales is at most ⌊K log₂(a_kb_k)⌋ + 1. The window moves with λ ≥ 0, so the +2 of the
       audit is not needed. With 49 the loss is (98 + o(1)) ab log log ab, so the threshold is 1568. The statement says C₀ > 1600, and
       the line after the proof says that every C₀ > 1568 works.
    7. Corollary D.2: the far measure after modulation is at most b_k, and the proof uses this.
    8. The (L\*\*) discussion is not included in the paper, so the fix with n′ is not needed.
    9. The paper has no general "Lemma 1.4". Each proof does its own final arithmetic with its own rate (Theorems A, B, C,
       Corollaries B.1, D.1, D.2, Propositions 4.3, 5.4, 8.1(c)), so the e^{ω_k} version is covered.
  - Exposition change: in Theorem C with λ < 0 the argument reads "x < −Λ′ − |λ| ≤ −2|λ|/η, hence ηT_k > 2|λ|". The constructor's
    sentence has the same conclusion but is garbled.
  - Literature tags as in `AUDIT.md` and `audit_hostile.md`:
    - Theorem A and Corollaries A.1–A.2: new as stated but of LOW novelty. §1.5 credits the classical pointwise one-sided results:
      Morgan's part (B), with Nazarov's remark that the constant is sharp also when f decreases on both sides; Dzhrbashyan's
      theorems, via [Hv, §2.2]; and Demange [De, §1.6].
    - Corollary B.1 only makes Nazarov's constant explicit and smaller.
    - Lemma 6.1 and Theorems C, D with Corollaries D.1, D.2 are new as far as we can tell. §1.5 credits annihilation by polynomials as
      classical, and cites Nazarov's ∏(· − λ_j) in the introduction to Ch. 3 (lines 2934–2945).
    - §1.5 says that no published improvement of the logarithm is known to us. An unrefereed 2026 preprint mentioned in the hostile
      audit is not cited.
- Not claimed:
  - the hostile auditor's π² sketch. After Proposition 4.3 the paper says only that the best constant in Theorem A lies in [π, 32]
    and that another method may give a better constant;
  - the blind file's Lemmas E and M (multi-scale, C₀ > 16 in Corollary D.1). Remark 7.3 says only that "a different multi-scale
    argument may give Corollary D.1 with a constant of order 16, but we do not claim this here";
  - the blind file's 8 log C/ϑ in place of 32 log C/ϑ (P5). It is not included; Proposition 8.1(c) has 32 log C/ϑ;
  - the constructor's numerics (§8 of `constructor_A.md`) and the (L\*\*) statement;
  - the heuristic at the end of §8, which is labelled "not a proof".

## Contents and status of the results
Numbering is as in the compiled paper; constructor numbering is from `constructor_A.md`. "Verified" refers to `AUDIT.md`. "BEYOND"
means beyond the verified list; both paper audits checked every BEYOND item (`AUDIT_paper_1.md` §3, `AUDIT_paper_2.md` §3).

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quote (Theorem 2.4 and remark, l. 2339–2365); definition of majorizing in distribution (l. 2100–2111); Corollary 2.3 with e^{−66ab}/130 (l. 2116–2127) | from the source |
| §1.2 | α_f, β_f; Problem Q; no uniform inequality: an outer function in H²(ℂ₊) with \|f\| = 1 on [−a/2, a/2] and ε/(1 + x²) elsewhere gives β_f ≡ 0, α_f(a) ≤ (π/2)ε², ‖f‖² ≥ a (η renamed ε in revision 1, optional 1-P1) | definitions; the example is constructor Prop 2.2 (from `NOTE.md` §2) with the constant π/2 in place of π; BEYOND (hostile audit only) |
| Prop 1.1 (§3) | Gaussian e^{−πx²}: liminf e^{πab}(α_f + β_f) = 0, so C > π is necessary in Q5, and in Theorem A and Corollary A.1 (τ = β_f) | verified (constructor Prop 2.1) |
| Remark 3.1 | Dilations; Gaussian classes AB > C²/4; these bounds never verify Theorem 2.4's hypothesis (min(Aa², Bb²) ≤ √(AB)ab) | constructor remark after Prop 2.1; last clause BEYOND (elementary) |
| Lemma 2.1 | Rearrangements: f\* ≤ Φ; α_f(a) = ∫_a^∞(f\*)² is attained; same for β_f | standard (bathtub); proof written for the paper |
| Lemma 2.2 | Random periodization (a)–(e): E‖g‖² ≤ 2.375, weight ≤ 2, E# ≤ 4a\|S\| | constructor Lemma 1.1 = [Na] §2.1, Lemma 2.1, Prop 2.2 |
| Lemma 2.3 | ‖f − f_{E_k}‖ → 0 and f̂_{E_k}(λ) → 0 ⟹ f ≡ 0 | standard (last step of constructor Lemma 1.4) |
| Lemma 2.4 | G(h) ≤ √2ρ^{1/2}; truncated version √3ρ^{1/2} | constructor Lemma 1.2 |
| Lemma 2.5 | Poisson bound at radius ½; \|ĥ(L)\| ≤ 2^L e^{4/(3e)} G(h)^{1/3} | constructor Lemma 1.3 |
| Lemma 2.6 | Reduction lemma with parameters u, u₃ (2u + u₃ ≤ 1), a null set Z, \|Σ_far\| < ∞, 0 < δ ≤ ½; with u = u₃ = ¼ it gives exactly the constructor's events (‖g‖² ≤ 9.6, X ≤ 16δ, s ≤ 16a\|Σ_far\|) and the prefactor 2√(9.6a) | repackaging of the constructor's "three good events" (§§3–6) and the blind file's Lemma R; parametrization BEYOND; the paragraph after the lemma corrected in revision 1 (1-M1b) |
| Prop 4.1 | 12√a 2^{4aΛ} δ^{1/12} for every δ ≥ δ_E + τ(Λ) (constant 11.854) | constructor Prop 3.0 (fix 3); verified |
| Thm A, Cor A.1, A.2 | Log-free near window, C > 48 log 2 (48κ log 2 in A.2) | verified (constructor Thm A, Cor A.1–A.2); new as stated, LOW novelty |
| Lemma 4.2, Prop 4.3 | Two-constants bound at radius r; Theorem A and Cor A.1 with every C > 32, Cor A.2 with every C > 32κ (c(r) = 16 log(1/r)(1 + r)/(1 − r) → 32) | BEYOND (blind file T2 = Lemma A and P2); complete proof in the paper |
| Lemma 5.1 | Nazarov's step: (i), (iii) cited and sketched from [Na] l. 2420–2511; (ii) μ_N ≥ 2/e via the corrected identity | constructor Lemma 4.0 (fix 2) |
| Lemma 5.2 | Block form of Nazarov's Lemma 2.5: (e/2)^s 2^L e^{4/(3e)}(2^s(1 + log(1/G))^s G)^{1/3} | constructor Lemma 4.1 |
| Prop 5.3 | Far part through Nazarov's Lemma 2.5, every δ with 0 < δ ≤ 1/20 above the defining quantity | constructor Prop 4.2 (fix 3); δ > 0 added in revision 1 (1-M1a) |
| Thm B | C > 48κ log 2 + 64σ, with far measure ≤ σb/log(ab) | constructor Thm B; hostile audit VALID; not in the coordinator's list, BEYOND |
| Cor B.1 | Theorem 2.4 with every C > 64 | verified (constructor Cor B.1) |
| Prop 5.4 | Corollary B.1 with every C > 16 | BEYOND (blind file P3); complete proof in the paper |
| Lemma 6.1 | Euler-operator lemma: (i) 2√3ρ^{1/2}A_d ≤ 7ρ^{1/4}(32/η)^d; (ii) 11.8·2^Lρ^{1/6}A_d ≤ 23.6·2^Lρ^{1/12}(96/η)^d | hostile audit VALID (constructor Lemma 5.1); not named in the coordinator's verified list; its proof is reused in Theorem D (verified) through Lemma 7.1; re-derived independently in AUDIT_paper_2; NEW |
| Remark 6.2 | Why there is no logarithm per head term | constructor remarks after Lemma 5.1 |
| Prop 6.3 | 150√a 2^{4aΛ}(96/η)^{16a\|Σ_far\|} δ^{1/24}, every δ | constructor Prop 5.2 (fix 3) |
| Thm C | One far scale [−T, −ηT], C > 96κ log 2 + 384 log(192/η) | hostile audit VALID (constructor Thm C); not named in the coordinator's verified list; contained in Corollary D.2 (verified) up to constants, Remark 7.3; re-derived independently in AUDIT_paper_2; NEW |
| Lemma 7.1 | Stage lemma (R_d, the L^k growth by k) | constructor Lemma 6.1 |
| Prop 7.2 | Iteration over q groups: 2·2^Lρ^{1/8}(4900q²/η)^{3.05n} | constructor Prop 6.2 (bookkeeping rechecked) |
| Thm D | 13√a 2^{4aΛ}(4900q²/η)^{49a\|Σ_far\|} δ^{1/16}, every δ, q occupied scales | verified (constructor Thm D, fix 3); NEW |
| Cor D.1 | e^{C₀ab log log ab}, C₀ > 1600 (proof works for C₀ > 1568), spectrum in [−b(ab)^K, 0) | verified with fix 6; NEW |
| Cor D.2 | Boundedly many scales: C > 64κ log 2 + 784 log(19600q₀²/η) | verified with fix 7; NEW |
| Remark 7.3 | Theorem C is contained in Corollary D.2 up to constants; where the iteration loses; unclaimed remark on a constant of order 16 | constructor §6.1 remarks; informal |
| (L\*), (L\*_A), Prop 8.1 | (a) equivalence; (b) the critical window An ≤ log(1/ρ) ≤ 8n log(4en); (c) (L\*) ⟹ Q5 with every constant > 32 log C/ϑ, (L\*_A) ⟹ Q5 with > 64A | verified (constructor Prop 6.3, fixes 1 and 2) |
| List after Prop 8.1 | Proved cases: fixed n; dense heads (4^n ρ^{1/6}); one scale (224/η, ¼); q groups (2(4900q²/η)^{3.05}, ⅛) | from Lemma 2.5 of [Na], Lemmas 2.4–2.5, Lemma 6.1(i), Prop 7.2 (constructor §6.2) |
| Remark 8.2 | Lacunary test case N − 2^j; one operator p(θ) loses at least 2^{n(n−1)/2} | constructor §6.2; a computation showing that the method fails, not that (L\*) fails |
| Remark 8.3 | Nazarov's Lemma 2.5 is sharp for n = 1 (half-circle outer function, ratio → 4/(πe)); ϑ < ½ is needed in (L\*) | constructor Prop 2.3; hostile audit only, BEYOND |
| Remark 8.4 | The 1/n! strengthening of Nazarov's Lemma 2.5 is false | constructor §6.2 with fix 4; hostile audit only, BEYOND |
| §8, end | Heuristic: independent scales | heuristic, labelled "not a proof"; no claim |
| §9 | Summary (PARTIAL); open questions: (L\*), the best constant in Theorem A (in [π, 32]), Nazarov's 1 + ε, removing log log in Cor D.1 | open |

## Statements beyond the verified list (checked by both paper audits)
Both paper audits found every item below correct (`AUDIT_paper_1.md` §3, `AUDIT_paper_2.md` §3), except the justification in the
paragraph after Lemma 2.6 (item 4), which was wrong for Proposition 5.3; it is corrected in revision 1 (1-M1a, 1-M1b).
1. Lemma 4.2 and Proposition 4.3 (from `blind_reconstruction.md`, T2 = Lemma A and P2): the two-constants bound at radius r, i.e.
   |h(z)| ≤ (2(1 + r)/(1 − r))^{1/2} ρ^{ν(1−r)/(1+r)}, and every C > 32 in Theorem A and Corollary A.1 (32κ in Corollary A.2). It
   uses c(r) = 16 log(1/r)(1 + r)/(1 − r) = 32 + (8/3)(1 − r)² + O((1 − r)³) and c(½) = 48 log 2. The paper gives a complete proof,
   and the result is not used elsewhere.
2. Proposition 5.4 (from the blind file, P3): Corollary B.1 with every C > 16. The proof uses Lemma 2.6 with u = η′/(2(1 + η′)) and
   u₃ = 1/(1 + η′), Nazarov's Lemma 2.5 applied directly (zero coefficients allowed in the list), the monotonicity of
   x ↦ n log(1 + x) − x on [n − 1, ∞), and ℓ_k ≥ (C/4)a_kb_k log(a_kb_k) − 1 (offset 0.648 < 1). The paper gives a complete proof, and
   the result is not used elsewhere.
3. Theorem B (constructor; hostile audit VALID; not in the coordinator's verified list). Corollary B.1 is proved directly from
   Proposition 5.3 and does not depend on Theorem B.
4. Lemma 2.6: the parametrization (u, u₃, the null set Z, |Σ_far| < ∞, δ > 0) and the paragraph after it on δ = 0 and on Σ_far
   of infinite measure. The first draft said that the bounds of Propositions 4.1, 5.3, 6.3 and Theorem D increase with δ. This is
   false for Proposition 5.3, whose bound contains log(1/δ) and is undefined at δ = 0 (audit 1, M1). Revision 1 states
   Proposition 5.3 only for δ > 0 (it is applied only with δ > 0, in Theorem B and Corollary B.1). In the other three results the
   bounds tend to 0 as δ → 0, so the case δ = 0 follows from the case δ > 0.
5. The no-uniform-inequality example in §1.2 (hostile audit only), with α_f(a) ≤ (π/2)ε².
6. Remark 8.3: the sharpness of Nazarov's Lemma 2.5 for n = 1 (constructor Prop 2.3, hostile audit only), and the consequence
   ϑ < ½ for (L\*).
7. Remark 8.4: the 1/n! counterexample, with fix 4 (hostile audit only).
8. Remark 3.1, last clause, and the sentence in §1.5 that Morgan's constant b₂ is sharp also when f decreases on both sides. This is
   read from [Na] l. 2159–2168, and b₂(2) = π comes from the formula at l. 2151–2155.
9. Proposition 8.1(c): the empty head (s = 0) is treated by (L\*) with n = max(s, 1), and δ_k carries the extra term
   e^{−2C_Qa_kb_k} so that δ_k > 0.
10. The pointer [Hv, §2.2] for Dzhrbashyan's one-sided theorems comes from the hostile audit. Both paper audits checked it in the
    text of the lecture (see References).
11. Lemma 6.1 and Theorem C: hostile-audited (hostile audit VALID), but not named in the coordinator's double-verified list, so they
    are labelled "hostile-audited" and not "verified" since revision 1 (2-S1, 2-S2). Both are proved in full in the paper, and both
    paper audits re-derived them. Theorem C is contained in Corollary D.2 (verified) up to constants (Remark 7.3), and the proof of
    Lemma 6.1 is reused in Theorem D (verified) through Lemma 7.1.

## References
Eleven items.
- Checked against the source in the repository:
  - [Na] `data/pdf/arch_paper.tex`, identical to the archived copy cited in the bibliography. Lines used:
    - contents of Ch. 2 (341–373);
    - Lemma 2.1 (1703–1757), including the bound Σ 1/k ≤ 1 at line 1732, and random periodization with Prop 2.2 (1760–1799);
    - the definition of majorizing in distribution (2100–2111) and Corollary 2.3 (2116–2127);
    - Morgan's theorem with b₁, b₂ and the remarks (2140–2168);
    - the quote (2339–2365);
    - Lemma 2.5 (2388–2396) and its proof (2399–2511), including μ_k ≥ 2/e at 2453–2456 and G′ at 2505;
    - the corollary and remark (2513–2546);
    - the proof of Theorem 2.4 (2550–2669);
    - the annihilation by ∏(· − λ_j) in the introduction to Ch. 3 (2934–2945).
  - zbMATH 0822.42001 for the bibliographic data of the translation; it also gives the Russian original, Algebra i Analiz 5 (1993),
    no. 4, 3–66.
- Bibliographic data checked on Crossref (each DOI resolves to the stated title, authors, journal, volume, issue, pages and year):
  [Mo] J. London Math. Soc. 9 (1934), no. 3, 187–192; [Ha] J. London Math. Soc. 8 (1933), no. 3, 227–231; [De] Mém. Soc. Math.
  Fr. (N.S.) 119 (2009), doi:10.24033/msmf.431 (also Zbl 1211.42010); [HJ] Ergeb. Math. Grenzgeb. (3) 28, Springer 1994; [Hv] NATO
  Sci. Ser. II 33, Kluwer 2001, 3–29; [Hö] Ark. Mat. 29 (1991), 237–240; [FBM] Bull. Amer. Math. Soc. 58 (2021), no. 3, 357–375;
  [Ga] GTM 236, Springer 2007; [Co] Reidel 1974.
  - A guessed DOI for [De] (…msmf.429) pointed to another memoir. The correct DOI was found by a Crossref bibliographic search.
- Checked on arXiv: [Mal] arXiv:2310.20188, title and author; no journal reference is listed.
- Inspected by the paper audits (the §2.2 pointer for [Hv] comes from `audit_hostile.md` §5, the §1.6 pointer for [De] from
  `NOTE.md`):
  - the text of [Hv] was inspected by paper audit 2 in the author's preprint of the lecture: §2.2 ("Fast decay of f and f̂ at
    infinity") describes Dzhrbashyan's "unilaterally sufficient" pairs;
  - the text of [De] was inspected by paper audit 2: §1.6 ("One-directional conditions") contains Theorems 1.6.5 (one-sided Morgan),
    1.6.7 (one-sided Hardy) and 1.6.8;
  - paper audit 1 checked the same two pointers (`AUDIT_paper_1.md` §3 item 10 and §6).
- Not inspected:
  - [Ga, Ch. II] (standard H² facts) and [Co] (Bell polynomials, Stirling numbers of the first kind; cited without chapter numbers);
  - the published translation of [Na]. Line numbers refer to the author's file, as the bibliography entry says.
- Deliberately not cited: the unrefereed 2026 preprint mentioned in the hostile audit, and the 2026 lecture notes listed in
  `NOTE.md`.

## Reproducibility (`code/`)
`code/check_constants.py` runs single-threaded in about 6 s, using only the standard library. Its output is
`code/check_constants_output.txt`: 44 checks, all pass. `code/` is unchanged in revision 1; rerun from a /tmp copy, it gives output
identical to `code/check_constants_output.txt`. It checks:
- the explicit constants: 11.854 < 11.9 (Prop 4.1); 1.6069 < 1.61, 11.861 < 12, 1.61·20^{−1/4} ≤ 1 (Prop 5.3); 0.648 < 1 (Prop 5.4);
  5 + 2/e ≤ 5.74, 6e^{4/(3e)}3^{1/6} < 11.8, 5.74 < 16/e, 4√3 < 7 (Lemma 6.1); 149.39 < 150 (Prop 6.3); 1.9613 < 2,
  3e^{0.01}/100 ≤ 0.031, 1/6 − 0.031 > 1/8, 1800e < 4900 (Prop 7.2); 12.796 < 13, 48.8 < 49 (Thm D); 1568 < 1600 (Cor D.1);
- the weight bounds of Lemma 2.2 on a grid x ≤ 400;
- c(½) = 48 log 2 and c(r) − 32 ≈ (8/3)(1 − r)² (Prop 4.3);
- the identity for log(μ_N/2) and the nonnegativity of its coefficients, and log(μ_N/2) + 1 ≥ 0 numerically for N ≤ 2·10⁵
  (Lemma 5.1(ii));
- the Gaussian bound of Prop 1.1 with exact erfc values;
- the formula of Remark 8.3 and the ratio → 4/(πe).

## Paper audits
Both audits are of the first draft: `main.tex` md5 284332af827ab2a2163b243e764045f0, `main.pdf` md5 35274c98e2709d6482f6c3ecb97c709f,
16 pp.
- Paper audit 1 (`AUDIT_paper_1.md`): **PASS WITH FIXES.** There is no mathematical error that affects any stated result. Required:
  - M1a: Proposition 5.3 stated for δ > 0;
  - M1b: the paragraph after Lemma 2.6 (the bound of Proposition 5.3 does not increase with δ);
  - S1: §9, second sentence;
  - C1: §1.5, where lines 2934–2945 of [Na] are in the introduction to Ch. 3, not in §2.5;
  - C2: proof of Proposition 8.1(b), where the range is 2513–2546;
  - the follow-up in `STATUS.md`.
- Paper audit 2 (`AUDIT_paper_2.md`): **PASS WITH FIXES.** There is no mathematical error and no gap. Required:
  - S1, S2: in `STATUS.md`, Lemma 6.1 and Theorem C were labelled "verified";
  - C1: §1.5, as 1-C1;
  - C2, C3: the same pointer in `STATUS.md`;
  - P1: "Nazarov's Lemma 2.5" in nine places.
- Revision 1 (md5 values below, 16 pp.):
  - applies every required item of both audits, with the auditors' exact replacement texts, merged where both address the same
    passage (1-C1 = 2-C1);
  - also takes the optional items that do not change content (1-P1–P4, 2-O2);
  - relabels Lemma 6.1 and Theorem C as hostile-audited.
- `REVISIONS.md` lists each change with its audit and item id, and the optional items not taken (1-P5, 2-O1).

## Status
- Revision 1 complete: 16 pp., clean build (three pdflatex passes; no warnings, no undefined references, no over- or underfull
  boxes); `main.tex` md5 df86c0547260a22048075401f5919e22, `main.pdf` md5 7057deef818de5d876541f81bdec5947.
- First draft (audited): `main.tex` md5 284332af827ab2a2163b243e764045f0, `main.pdf` md5 35274c98e2709d6482f6c3ecb97c709f, 16 pp.
- The author line and the acknowledgment line are unchanged. The author line is checked: "Curated by Paata Ivanisvili" in
  `\author{\NoCaseChange{...}}` and in the PDF Author field.
- **FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on main.tex md5 df86c054…, main.pdf md5 7057deef…, 16 pp.).
Credit as recorded in `targets/semi-one-sided/AUDIT.md`: Theorem A new as stated but of low novelty (classical one-sided analogues credited); Theorems C, D and
Corollaries D.1–D.2 new as far as we can tell; Q5 open, reduced to (L*) for n ≥ 1 (N134 PARTIAL). Marked final 2026-12-08 00:28 PT.
