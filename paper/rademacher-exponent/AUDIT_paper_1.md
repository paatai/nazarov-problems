# Paper audit 1 — `paper/rademacher-exponent` (problem N080: the exponent κ* in the NNS distributional inequality)

**Status: PASS WITH FIXES**

I found no mathematical error. Theorem 1.1 (power 4 with random constants), Corollary 1.2, the dimension lemma (Theorem 1.3, sharp),
Proposition 6.1 (few frequencies) and all of Section 7 are proved correctly, with explicit constants and explicit dependence on n.
The reduction to NNS is faithful. All 14 BEYOND items are proved or clearly labelled. All 11 references exist and are correct, and
each cited statement is in its source. Hygiene and the build pass. Two wording fixes are required:

- the abstract and introduction must state the partial scope explicitly (2 ≤ κ* ≤ 4, κ* open);
- one sentence in §1.3 overstates what an improvement requires, and §7 itself contradicts it.

- Audited files: `main.tex` (md5 75375672d5fe631c98704b7c693df767) and `main.pdf` (md5 cd1cfc0d919a9a687c49dddf1a798265). Both
  match `STATUS.md`. The PDF has 16 pages. Line numbers below refer to `main.tex`. "(DL)" denotes the doubling inequality of
  Problem 7.4, which is (7.1) in the PDF.
- Verified scope used as the reference: `targets/rademacher-exponent/AUDIT.md` (coordinator's conclusion).
  - Verified: Theorem A (κ* ≤ 4 with random constants), the log-integrability corollaries, the dimension lemma (sharp), and few
    frequencies with exponent 2.
  - N080: PARTIAL, 2 ≤ κ* ≤ 4; κ* ≤ 3 only conditional on the doubling lemma.
- Independence: I did not open `AUDIT_paper_2.md` or `code_audit2/`. All third-party downloads went to /tmp only. The paper and
  `STATUS.md` were not edited, and no git write command was run.

## 1. Required fixes

| # | Category | Location | Problem | Fix |
|---|---|---|---|---|
| — | Mathematical | — | None found. | — |
| S1 | Scope | Abstract (l.55, after "We prove the inequality with the power 4."); §1.2 after Corollary 1.2 (l.105) or §1.4 | (1) The abstract never says the result is partial. It recalls the lower bound 2 and proves the power 4, but it does not state 2 ≤ κ* ≤ 4, nor that the optimal power is open. (2) The introduction states 2 ≤ κ* ≤ 4 (Corollary 1.2(a)) but says "open" only implicitly, through Problems 8.1–8.2. (3) `STATUS.md` (l.16) claims the abstract says this; it does not. | (1) Add to the abstract: "Thus the optimal power κ* satisfies 2 ≤ κ* ≤ 4; its exact value remains open." (2) Add to §1.2 or §1.4: "The value of κ* remains open; see Section 8." |
| — | Citation | — | None found. | — |
| P1 | Presentation (unproved claim stated as fact) | §1.3, last sentence (l.130) | The sentence reads "…the bad subspace cannot be taken smaller, and a further improvement has to come from a larger gain per step". The first half follows from the sharpness in Theorem 1.3, for the threshold μ/2 used in the scheme. The second half is not proved, and the paper contradicts it at l.743, which names an alternative route to (DL): "a cost per step of order exp(O(n)) instead of exp(O(n log(1/μ)))". Indeed, by the budget integral of §1.3 itself, a smaller cost per step with n ≍ log(2/μ) would also lower the exponent. | Reword: "…the bad subspace cannot be taken smaller, so within this scheme a further improvement has to come from a larger gain per step or a smaller cost per step; this is discussed in Section 7." |

## 2. Recommended changes (not blocking)

| # | Category | Location | Point | Suggestion |
|---|---|---|---|---|
| O1 | Mathematical (clarity) | Paragraph after Example 7.2 (l.668) | "Not long in the sense of Lemma 5.4" refers to the threshold 1 − 1/n(μ(E)). With the example's own n, it needs n(μ(E)) > (2/5)n, for instance n = n(μ(E)). As written, r (hence μ(E)) is unrelated to n. | Add "with n = n(μ(E))". This is possible by choosing r, since n(·) takes every integer value ≥ ⌈B log 12⌉. |
| O2 | Mathematical (clarity) | Spreading statement after Problem 7.4 (l.697) | The constant C in "‖f‖² ≤ (C/ν)∫_E\|f − b\|²" is not quantified. The reduction to (DL) is correct, using D ≥ 1 and the monotonicity of D. | "…for an absolute constant C…". |
| O3 | Mathematical (convention) | The "Consequently" clauses of Lemma 5.3, Lemma 7.1(ii) and Lemma 7.3 | If D(·) = ∞ and ∫_E\|f − b\|² = 0, the right-hand side is ∞·0. This is harmless: Proposition 5.5 uses these bounds only backwards from 9/10, where D is finite. | "If D(·) < ∞, then …", or state the convention. |
| O4 | Presentation | After Lemma 7.3 (l.686) | "…is not preserved by the step, so the lemma cannot be iterated" is asserted without argument. What is meant is that the structure need not be preserved. | "…need not be preserved by the step, so the lemma cannot be iterated directly." |
| O5 | Presentation | Heuristic 7.7 (l.740) and l.743 | "White intervals" is the terminology of NNS App. C, l.600–602, and is not defined in the paper. | Add: "(intervals J of length Mτ of the partition with m(J ∩ E_ω) ≥ γ m(J), in the terminology of [NNS, App. C])". |
| O6 | Presentation | §1.2 (l.123) | The description of the NNS subspace omits two things: the extra direction U_{E,b} = span P_RF(1_E b), and the fact that NNS take the top m eigenvectors of A_E (NNS §2.11, l.879–901). Corollary 3.2 states it correctly. | Optional: "…spanned by eigenvectors of T_E − μ(E)I … together with P_RF(1_E b)". |
| O7 | Presentation | Remark 3.6 (l.376) | ξ = (ξ_k) is not in ℓ²(Z), so "the projection of the random sign vector" is formal. Each ⟨ξ, u_j⟩ is an a.s. convergent series, so the meaning is clear. | Optional half-sentence. |
| O8 | Citation (precision) | l.193 | D is defined in [NNS, §2.9] and only recalled in §2.16. | "[NNS, §§2.9, 2.16]". |
| O9 | Citation (precision) | l.138, l.376 | [TV] themselves cite Talagrand's 1996 survey (Ann. Probab. 24, 1–34). The inequality used is [Ta, Theorem 4.1.1], the convex-distance inequality (checked in the journal text). [RV] also cite [Ta] for it. The attribution is correct. | Optionally write "[Ta, Theorem 4.1.1]". |
| O10 | Citation (precision) | l.140, "(about thirty)" | An open bibliographic index (OpenAlex) lists 20 works citing the published NNS paper. The count depends on the database. | "(some twenty to thirty, depending on the database)", or name the database. |
| O11 | Citation (optional) | Bibliography entry [NNS] (l.783) | (1) The Algebra i Analiz paper is itself in English (Math-Net.Ru: "Language: English"), so "English transl. in" is the conventional phrasing but strictly a misnomer. (2) The entry correctly states that numbers refer to the arXiv version. For readers of the journal version: Theorem 1.1 is on p. 150 and the §4 example on p. 169. | Optional: "reprinted in"; optional journal page for the quote. |

## 3. Details

### 3.1 Proofs, constants, and the reduction to NNS (item 1)

I read every proof line by line and re-derived each constant. No error was found.

- **§2.**
  - Lemma 2.1 (a.e. ω and a.e. θ statements, via subsequences) and Lemma 2.2 (Δ_t continuous, even, Δ_t = μ(E∖(E − t))) are
    correct.
  - (2.2), the orthonormal system {φ_kφ̄_ℓ}_{k≠ℓ} ∪ {1}: the fourth moments vanish except for (k′,ℓ′) ∈ {(k,ℓ), (ℓ,k)}, and in the
    second case ∫e(2(k − ℓ)θ) = 0. So Bessel's inequality applies.
  - Lemma 2.4 = NNS §2.9: 0.9 − 0.3 − 0.1 = ½.
  - Lemma 2.8: [Ho, Thm 2] with ranges [−v_k, v_k] gives 2e^{−s²/(2Σv²)}. It passes to infinite sums by a.s. convergence. (b) is
    the layer-cake bound with s₀ = 4 log(4/η), giving exactly 4η(1 + log(4/η)).
  - Theorems 2.5/2.6 match [Na] Thm 1.5 (§1.4; constant 316/μ(E), exponent n − 1) and Ch. III Lemma 3.3 (exponent n − ½). Nazarov's
    "order" counts nonvanishing terms; the paper's remark after Theorem 2.6 covers zero coefficients.
  - Theorem 2.7 is [RV, Thm 1.1] (E X_i = 0, ‖X_i‖_{ψ₂} ≤ K, operator and Hilbert–Schmidt norms).
- **§3.**
  - Lemma 3.1: K_W = ξᵀ(Re M)ξ with M = UU*, U*U = I_d, tr M = d, ‖Re M‖ ≤ 1, ‖Re M‖_HS ≤ √d. Take t = d/4 − 2δ (truncation).
    Then min(t²/(K⁴d), t/K²) → min(d/(16K⁴), d/(4K²)) ≥ d/(16K₁), so c₀ = min{1, c_HW/(16K₁)}.
  - Theorem 1.3, trace argument: on W_E ∖ {0} one has ⟨T_Eg, g⟩ < (ν/2)‖g‖² strictly, since the spectral measure lives on
    [0, ν/2). Hence (ν/2)d > ∫_E K_W ≥ (3d/4)(ν − 2e^{−c₀d}), which gives d < c₀⁻¹ log(6/ν).
  - Corollary 3.2: ⟨1_E g, b⟩ = ⟨g, P_RF(1_E b)⟩ = 0, and dim ≤ ⌊c₀⁻¹ log(6/ν)⌋ + 1.
  - Proposition 3.3: the exact factor 1 − 2/π, reproduced by exact enumeration for d ≤ 4. Remark 3.4: sin x/x decreasing on
    (0, π/2]; c₀⁻¹ ≥ 1/log 2. Remark 3.5: the K_H formula, with the event {ξ_{2j} = ξ_{2j+1}} of probability 2^{−d} and |θ| ≤ 1/6.
- **§4.**
  - Definition 4.1 and Lemmas 4.2–4.4 are NNS Lemmas 2.1–2.3 as stated, including the strict "< ϰ" and the fact that Ẽ does not
    depend on b.
  - Remark 4.5 checked against the source:
    - App. C uses no Khinchin and has no hidden n–τ–μ constraint;
    - Lemma C.1 states M^{2n+1}, while its proof gives M^{2n};
    - case 2 takes M = 1/τ, so it needs τ < 1, and M ≤ 16n/Δ in both cases;
    - Δ > 0 is needed;
    - §2.12 ends with "≤ ϰ", against the strict inequality in the definition.
- **§5.**
  - Lemma 5.1, (N1)–(N4) with B = max{2000, c₀⁻¹ + 1}: 160(1 + log 8000)/2.59 + 240 = 856.97 < 857.
  - Lemma 5.2: a nonzero a ∈ C^{n+1} with Σa_k f_{kt} ⊥ V_{E′,b} (dimension count); Cauchy–Schwarz with b_t = b gives
    ε² > (4(n+1)/x)∫_E|f − b|².
  - Lemma 5.3:
    - (C_E) is max_t Δ_t ≥ x/(2n) (NNS §2.13). s₀ is minimal with Δ_{s₀} = x/(2n), so s₀ ≤ ½ and τ = s₀/n < 1.
    - The union bound gives μ(⋂(E − kt)) ≥ x/2; Δ = x/(2n) gives ψ(x).
    - The ε-limit device is sound: Ẽ may depend on ε, but the bound on ‖f‖² does not.
    - log L₁ ≤ 6BβL², with β = log(4C_S) + 5 log(2B) + 4.5.
  - Lemma 5.4: P(Ω₁) > x/2 (NNS §2.14, for any n) and P(Ω₁) ≤ 2x (n ≥ 2). Then (I) ≥ 0.45x‖f‖², (II_a) ≤ 0.1x‖f‖² by
    Lemma 2.8(b) with η = 2x/n and (N3), and (II_b) ≤ x/(100n) ≤ 0.002x. Since 0.348 ≥ 1/3, the ratio is 3/x.
  - Proposition 5.5:
    - (a) covers sets with y ≥ x through the monotonicity of 3/y, L(y), ψ and D.
    - (b) runs backwards from D(9/10) ≤ 2. For x ∈ [μ_k, μ_{k+1}] one has x ≤ (5/4)μ_k, which gives 80B and then 20B.
  - Proof of Theorem 1.1: log(12/ν) ≤ 3.6 log(2/ν) (since log 12/log 2 = 3.585), and (log 2)^{−3} = 3.003 ≤ 4.
  - Corollary 1.2:
    - (b): c = (2/C)^{1/4};
    - (c): C′ = 16/c + 1, Γ(y) ≤ 2(2y)^{y−1} and (log u)^p ≤ (p/(2e))^p u².
- **§6.**
  - Proposition 6.1: for each ω, f(ω,·) − b(ω) has at most N + 1 frequencies, and ‖f(ω,·) − b(ω)‖ ≥ (19/20)‖f‖. Turán's lemma
    gives the exponent 2N + 1, and Jensen's inequality integrates over ω.
  - Remark 6.2: f = f₁ + f₂ with f₁ ∈ W_E, ⟨T_E f₂, f₂⟩ ≥ (ν/2)‖f₂‖²; this gives the distance (2δ/ν)^{1/2}‖f‖ and the coefficient
    count.
- **§7.**
  - Lemma 7.1: d(μ^σ/2) ≤ σBL ≤ n; β′ = log C_S + 3 log(2B) + 6.5 and C₉ = 5Bβ′ + β′. The hostile-audit restriction n ≤ 2σBL is
    built into (ii).
  - Example 7.2: (a), (b) and τ < 2/(nq), with n ≥ 9 and η ∈ (4/n, ½].
  - Lemma 7.3: m(E_ω) ≤ 2/3 automatically, so D(9μ/8) is defined; Δ_{ℓ/2} ≥ μ/4.
  - The reduction of (DL) to the spreading statement: see O2.
  - Proposition 7.5(a)–(c): in (b), the reduction to c ≤ ¼ gives x ≤ (5/4)ν_j and the sum 5·2^α/(c(3 + α)) log^{3+α}.
  - Remark 7.6:
    - (iii): |sin 4πu| ≤ 2|sin 2πu| and μ(E) ≤ 2^{−2N−3};
    - (iv): the exponential law of |f(·,θ)|², the bathtub principle, and log(1/(1 − u)) ≥ u.
  - Heuristic 7.7 is labelled "not a proof", and the paragraph after it is conditional ("If this heuristic is correct").
- **§1.5 example.** sin^{2N}(2πθ) has 2N + 1 nonzero coefficients. The misprint [−e^{CN}, e^{CN}] is present both in the NNS source
  (`section_Two-examples_v1_1.tex`, l.26, against |θ| ≤ e^{−CN} at l.16) and in the published version (p. 169).
- **NNS fidelity.**
  - The quote (l.66–71) is verbatim from arXiv v1, l.315–327, §1.2, p. 3 of the v1 PDF.
  - Theorem 2.1, Corollaries 1.2/2.2, Theorem 1.3, Lemmas 2.1–2.3, §§2.1–2.16 and App. C have the numbers cited. Theorems and
    corollaries share a per-section counter.
  - Table 1 (l.577–596) matches the source row by row:
    - §2.3 Khinchin is used only in §§2.10 and 2.15, both bypassed;
    - §2.11 is the replaced step;
    - §2.14 "valid for n ≥ 2" is accurate, since the paper also uses P(Ω₁) ≤ 2μ.
  - The Kahane application (§1.5) is as in `section_Kahane_v1_2.tex` (Corollary 2.2 plus Jensen's formula).
- **Numerics.**
  - My independent script `code_audit1/audit_checks.py` (single-threaded, < 10 kB) runs 36 checks and all pass
    (`code_audit1/audit_checks.txt`). They cover (N1), (N3), log L₁ ≤ C_L L², the C₉ bound, the sums in Propositions 5.5(b) and
    7.5(b), Proposition 3.3 by exact enumeration, Remarks 3.4, 3.5, 7.6(iii) and (iv), the Corollary 1.2(c) inequalities,
    Example 7.2(b) on random instances, Lemma 2.8(b), and the Lemma 5.4 bookkeeping.
  - The writer's `code/check_constants.py` reruns and reproduces its committed log.

### 3.2 The 14 BEYOND items (item 2)

Numbering is as in `STATUS.md`. Each item is proved in the paper, or is a remark whose proof is given in full. None is an unproved
claim stated as a result.

| # | Item | Verdict | Notes |
|---|---|---|---|
| 1 | Lemma 5.4 with Lemma 5.1 (the hybrid long-sections argument, 857, 0.348) | proved, correct | NNS §2.14 checked: P(Ω₁) > μ/2 for any n. |
| 2 | Lemma 5.3 and Prop 5.5(a) (the ε-limit device; sets with y ≥ x) | proved, correct | See O3 for the ∞·0 convention. |
| 3 | Remark 6.2 and its uses in §1.4 and Problem 8.2 | proved, correct | Spectral splitting; the count ½(log(1/δ)/log(A/ν) − 1). |
| 4 | Example 7.2 and the paragraph after it | proved, correct | The paragraph needs n = n(μ(E)) (O1). |
| 5 | Remark 7.6(iv), the Gaussian analogue | proved, correct | Labelled as evidence. |
| 6 | Remark 7.6(iii), doubling of the NNS example | proved, correct | 2^{4N+1} ≤ μ(E)^{−2}. |
| 7 | Proposition 7.5(b), (c) | proved, correct | Conditional statements, correctly phrased as such. |
| 8 | Remark 3.5 | proved, correct | Formula also checked numerically. |
| 9 | Remark 3.4 and c₀⁻¹ ≥ 1/log 2 | proved, correct | — |
| 10 | Corollary 1.2 and §5.6 constants | proved, correct | — |
| 11 | Lemma 7.1 (C₉, β′); D-forms of Lemmas 7.1 and 7.3 | proved, correct | C₁₀ is not explicit, but follows from (N4) in one line. |
| 12 | Lemma 2.8, Hoeffding for infinite sums | proved, correct | — |
| 13 | Remark 4.5 and the §1.5 misprint | confirmed against the NNS source | The misprint is also in the journal version. |
| 14 | Explicit constants (C_L, 20BC_L, 3.6, (log 2)^{−3}, (19/20)²) | correct | Numerical margins are large (ratios ≤ 0.13 and ≤ 0.05). |

Statements outside the list are also proved or clearly informal:

- the reduction of (DL) to the spreading statement (l.697), a correct sketch;
- Remark 7.6(i), (ii), from Proposition 6.1 and Lemma 7.3;
- the informal summaries in §1.3, §1.4 and §7.

The only exceptions are P1 and O4.

### 3.3 Scope (item 3)

- **Title** ("An improved exponent…"): accurate.
- **Abstract:** honest. It gives the power 4; κ* ≤ 3 is conditional ("a doubling lemma that would give the power 3"), and the
  Cantor-set discussion is called heuristic. It does not state 2 ≤ κ* ≤ 4 or that κ* is open (S1).
- **Introduction:**
  - §1.1 gives 2 ≤ κ* ≤ 6 before this work, and Corollary 1.2(a) gives 2 ≤ κ* ≤ 4.
  - §1.4 makes κ* ≤ 3 conditional ("would imply").
  - §1.5 says "as far as we can tell" and "we have not checked".
  - "Open" is not said explicitly (S1).
  - §1.3 contains the overstatement (P1).
- **Section 7** ("Towards κ* ≤ 3"): every statement about κ* ≤ 3 is conditional, and the heuristic is labelled.
- **Section 8:** Problems 8.1 (κ* ≤ 3?), 8.2 (κ* = 2?) and 8.3 (discarding an event) state openly that κ* is open.
- Nowhere does the paper claim that 4 is optimal or that κ* ≤ 3. The scope matches `targets/rademacher-exponent/AUDIT.md`.

### 3.4 References (item 4)

All 11 entries exist, and none is invented. Bibliographic data was checked as follows:

- the 8 DOIs on Crossref: title, authors, journal, volume, issue, pages, year;
- [Na] and [NNS] on Math-Net.Ru;
- [Ka] from the publisher's front matter, scanned and viewed as images;
- [Ni], [NNS16], [RV], [TV] and [LWYY] from their arXiv records.

| Key | Data in the paper | Cited statement | Found in source |
|---|---|---|---|
| [HW] | Ann. Math. Statist. 42 (1971), no. 3, 1079–1083 | origin of the Hanson–Wright inequality | yes (the RV form is used, and credited to RV) |
| [Ho] | JASA 58 (1963), no. 301, 13–30 | (2.4), Theorem 2, ranges [a_i, b_i] | yes, Theorem 2 (p. 16) |
| [Ka] | 2nd ed., Cambridge Stud. Adv. Math. 5, Cambridge Univ. Press, 1985 | Kahane's question, p. xii | yes: Preface, p. xii, "…the range of (G) and the range of (S) fill the plane almost surely… But the case of (R) is not yet settled." |
| [LWYY] | PEMS (2) 67 (2024), no. 1, 57–78; arXiv:2012.07453 | terms with log⁶ | yes (arXiv TeX l.289, 339, 505) |
| [Na] | Algebra i Analiz 5 (1993), no. 4, 3–66 (Russian); SPMJ 5 (1994), no. 4, 663–717 | Turán lemma (Ch. I), small shifts (Ch. III), lacunary series | yes; data confirmed on Math-Net.Ru; Thm 1.5 and Lemma 3.3 in the English text |
| [Ni] | Ph.D. thesis, Tel Aviv University, 2013; arXiv:1310.7542 | "(probably) not the best" | yes (`thesis_log_int_background_v1_1.tex`, l.63; no improvement of 6 in the thesis) |
| [NNS] | Algebra i Analiz 25 (2013), no. 3, 147–184; SPMJ 25 (2014), no. 3, 467–494; arXiv:1301.0529 | the quote, Theorems 1.1, 1.3, 2.1, Corollaries 1.2, 2.2, Lemmas 2.1–2.3, §§2.1–2.16, App. C, §4 | yes (arXiv v1 source and PDF) |
| [NNS16] | AFST (6) 25 (2016), no. 4, 759–784; arXiv:1507.02340 | §2.3, Lemma 1: (Cp)^{6p} and C exp(−cλ^{1/6}) | yes |
| [RV] | ECP 18 (2013), no. 82, 1–9 | Theorem 1.1 (= Theorem 2.7); Corollary 3.1 | yes |
| [Ta] | Publ. Math. IHES 81 (1995), 73–205 | Talagrand's concentration inequality | yes: Theorem 4.1.1, convex distance (journal text) |
| [TV] | RSA 28 (2006), no. 1, 1–23 | projection lemma, derived from Talagrand's inequality | yes: Lemma "Tal" in §2 of arXiv math/0411095 (dist(X, W) concentrates near √(n − d)), proved by Talagrand's inequality (see O9) |

- **Published NNS** (Algebra i Analiz 25:3, journal full text inspected):
  - Theorem 1.1 is on p. 150, with the same formula. The remark reads "on the right-hand side … we shall show"; arXiv v1 reads
    "on the RHS … we will show". The paper quotes the arXiv version and says so.
  - The §4 example is on p. 169, with the same misprint.
  - The St. Petersburg Math. J. pages (467–494) were confirmed from DOI metadata and Math-Net.Ru only; that text was not inspected.
- **Novelty claim** ("not improved before"), checked independently:
  - OpenAlex lists 20 works citing the published NNS paper. Their titles concern zeros, value distribution and Remez-type
    inequalities; none concerns an improved exponent.
  - An arXiv search for "Rademacher Fourier series" returns only NNS and NNS16.
  - The hedged wording is justified (see O10 for the count).

### 3.5 Hygiene and build (item 5)

- **Build.** A fresh copy of `main.tex` in /tmp, with three pdflatex passes, gives:
  - no warnings, no undefined references or citations;
  - no overfull or underfull boxes at all;
  - 16 pages, with extracted text identical to that of the committed PDF.
- **Author.** l.44 is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and the running heads read the same.
  - There is no `\address`, `\email`, `\thanks` or `\curraddr`, and no affiliation or email address in the PDF text.
  - The PDF Author field is "Curated by Paata Ivanisvili". Title is the paper title; Creator, Producer, Subject and Keywords are
    empty.
- **Acknowledgment.** l.760 is exactly the prescribed sentence. It is the last line before the bibliography.
- **Names.** The prescribed acknowledgment sentence is the only place in `main.tex` or in the PDF text where company or product names
  occur. `STATUS.md` and `code/` contain none.
- **md5.** The values in `STATUS.md` match both files.

### 3.6 Notes on `STATUS.md` (not edited)

- l.16, "The abstract, §1.2, §1.4 and §8 all say this": inaccurate for the abstract, and §1.4 does not say "open" either (S1).
- Everything on the "Not inspected" list has now been inspected, and each item agrees with the paper:
  - the [TV] text;
  - [Ho] Theorem 2;
  - [Ta] (Theorem 4.1.1);
  - [Ka] p. xii;
  - the published [NNS].
- "About thirty citing works": OpenAlex lists 20 (O10).

### 3.7 Files written by this audit

- `AUDIT_paper_1.md` (this file).
- `code_audit1/audit_checks.py` and its output `code_audit1/audit_checks.txt` (36/36 PASS; single-threaded; < 1 MB).

## Re-review of revision 1

**Verdict: PASS.** No required fix remains.

- Both required fixes of this audit (S1, P1) are applied correctly.
- The other changes listed in `REVISIONS.md` introduce no error.
- The PDF builds cleanly from `main.tex`, and the md5 values in `STATUS.md` match.

**Files and method.**

- Revised files: `main.tex` md5 c574e09b60128e598950c026fe1cf650 and `main.pdf` md5 79d41c836bcb14544c94456786dc4ac1. Both values
  match `STATUS.md` (l.18) and `REVISIONS.md`. The paper still has 16 pages.
- I read `REVISIONS.md`, `STATUS.md` and the revised paper. I did not open `AUDIT_paper_2.md`.
- I compared the revised `main.tex` word by word with the audited original (md5 75375672…, the copy I kept in /tmp). The diff
  contains exactly the seven changes listed in `REVISIONS.md` and nothing else.

| Change | Location | Check | Result |
|---|---|---|---|
| Audit 1 S1 | Abstract | Added: "Thus the optimal power κ* in this inequality satisfies 2 ≤ κ* ≤ 4; its exact value remains open." The statement holds under either reading of κ*: with b = 0 as in (DI_κ), or with random constants. In both cases the upper bound is Theorem 1.1, and the lower bound is the NNS example with b = 0, which is an admissible random constant. The sentence renders correctly on p. 1. | applied, correct |
| Audit 1 S1 | §1.2, after Corollary 1.2 | Added: "The exact value of κ* remains open; see Section 8." The reference resolves to Section 8. | applied, correct |
| Audit 1 P1 | §1.3, last sentence | The sentence now reads "…the bad subspace for the threshold ½μ(E) cannot in general be taken smaller, and within this scheme a further improvement has to come from a larger gain per step or a cheaper step". This is now accurate. Any V with ∫_E\|g\|² ≥ (μ/2)‖g‖² for g ⊥ V has V^⊥ ∩ W_E = {0}, so dim V ≥ dim W_E, and the converse part of Theorem 1.3 makes this order log(1/μ) for some sets. The sentence is also consistent with l.743. | applied, correct |
| f_N with ξ_{2n} | §1.5, "The bounds 2 ≤ κ* ≤ 6"; Remark 7.6(iii) | (1) f_N = Σ a_n φ_{2n} = Σ ξ_{2n} a_n e(2nθ) now lies in RF. (2) X_N = {ξ_{2n} = 1 for all \|n\| ≤ N} has probability 2^{−(2N+1)}, since the 2N + 1 indices 2n are distinct. (3) f_N = g_N on X_N × T. (4) μ(E_N), ‖f_N‖² = ∫\|g_N\|², the ratio, and the count of 2N + 1 nonzero coefficients are unchanged. (5) Remark 7.6(iii) stays consistent: μ(E) = 2^{−2N−1}·2s. (6) The note "(in [NNS] the sign at the frequency 2n is written ξ_n)" is accurate: NNS write f_N = Σ ξ_n a_n e(2nθ) (`section_Two-examples_v1_1.tex`, l.22). | no error |
| Tao–Vu / Rudelson–Vershynin wording | §1.5 "Tools" | Both citations checked against the sources; details below the table. The wording "for real subspaces … for example" makes no priority claim. | no error |
| same | Remark 3.6 | Same sources. "Norm of the projection, equivalently distance to the orthogonal complement" is correct. In TV's lemma the range 1 ≤ dim W ≤ n − 4 corresponds to projections of dimension 4 ≤ d ≤ n − 1. This is immaterial for a credit remark. | no error |
| "need not be preserved" | After Lemma 7.3 | "The structure of E … need not be preserved by the step, so the lemma cannot be iterated as it stands." This is my former O4. | no error |

**Citation details for the Tao–Vu and Rudelson–Vershynin wording.**

- [TV, Lemma 2.2], checked in arXiv math/0411095v5 (journal ref. RSA 28 (2006), 1–23):
  - The numbering is right. Lemmas share the subsection counter and §2 has no subsections, so the lemma labelled "Tal" is
    Lemma 2.2. The arXiv comment also refers to "Lemma 2.2".
  - The statement fits the wording: for a fixed W ⊂ R^n with 1 ≤ dim W ≤ n − 4, dist(X, W) concentrates near √(n − dim W).
  - It is proved with Talagrand's inequality for convex Lipschitz functions, a consequence of the convex-distance inequality
    [Ta, Theorem 4.1.1].
- [RV, Corollary 3.1] concerns the distance from X to a fixed real subspace. It is deduced from RV Theorem 2.1, which in turn rests
  on the Hanson–Wright inequality.

**Build and hygiene.**

- A fresh copy of `main.tex` in /tmp, built with three pdflatex passes, exits 0 each time.
  - There are no warnings: the only log line containing "warning" is the description of the `infwarerr` package.
  - There are no undefined references or citations, and no overfull or underfull boxes.
  - The PDF has 16 pages, and its extracted text is identical to that of the committed `main.pdf`.
- The PDF Author field is "Curated by Paata Ivanisvili", and Creator and Producer are empty.
- The author line and the prescribed acknowledgment (l.760) are unchanged.
- There is no address or email, and no other company or product names.

**Non-blocking remarks.**

- In the abstract, "Consequently μ{…}" now follows "its exact value remains open". It still clearly refers to the inequality with
  the power 4. Moving the new sentence after the sentence on the corollaries would read more smoothly.
- The "Not inspected" list in `STATUS.md` (l.147–151) still names [Ho] Theorem 2, [Ta], [Ka] p. xii and the published [NNS]. This
  audit inspected all of them (§3.4). This is bookkeeping only.
- My optional suggestions O1–O3 and O5–O11 were not taken. This agrees with `REVISIONS.md`, and none of them is required.
