# Status — paper/convex-body-domination

- Target: convex-body-domination (P114-Q3; problem N032). The question comes from Nazarov, Petermichl, Treil and Volberg,
  *Convex body domination and weighted estimates with matrix weights* (arXiv:1701.01907; Adv. Math. 318 (2017)): does scalar
  sparse domination of an operator imply convex body domination of its coordinatewise extension, and with which dependence on
  the vector dimension n? The authors' passage is quoted verbatim from `data/src/P114/main.tex`, lines 359–361 (= lines
  127–134 of `data/pdf/P114_arxiv.txt`; §1, p. 3 of arXiv v3). It is not copied from `NOTE.md`, whose quotation is not verbatim.
- Results, with the scope of `targets/convex-body-domination/AUDIT.md` (R1–R5) and the fixes F1–F3 of `audit_hostile.md`:
  - R1: pointwise convex body domination is equivalent to scalar domination of all θ·f by one sparse family, and
    (PW_n)(C,η) ⇒ (F^{1,1}_n)(√(π/2) n C, η). Elementary.
  - R2: for the sibling Haar shift S and the Hilbert transform H, γ^{1,1}_n(S) ≥ n/8.54, γ^{1,1}_n(H) ≥ 0.049 n, and
    γ^{r,s}_n ≥ κ_T(n) n/(3.11 + 2.77/(σ−1)) for r, s ∈ [1,2], σ = 1/r + 1/s > 1. New as far as we can tell.
  - R3: γ^pw_n(S) ≥ √n/8.2, γ^pw_n(H) ≥ 0.051 √n. New as far as we can tell.
  - R4: Dini Calderón–Zygmund operators have γ^pw_n ≲ n (tracking constants in NPTV gives n²). Possibly folklore.
  - R5: Dini Calderón–Zygmund operators have γ^{1,1}_n ≲ n log(n+1). New as far as we can tell.
  - Consequence (Cor. 1.10): n ≲ γ^{1,1}_n(H) ≲ n log(n+1) and √n ≲ γ^pw_n(H) ≲ n.
  - **Open** (§6): (Q-pw) itself; the order of γ^pw_n(H) between √n and n; whether the logarithm in R5 is needed; the optimal
    exponent in general scalar-to-convex-body implications for forms (between 1 (lower bound proved for r, s ∈ [1,2]) and 1 + 1/r + 1/s); the best factor in R1.
  - The abstract, §1.4–1.5 and §6 all say this.
- Paper: `main.tex` / `main.pdf`, **17 pp.**, titled "On the dimension dependence of convex body domination"
  (`main.tex` md5 9911f92f6b88ab04ee54203afcdc9e80, `main.pdf` md5 39a9db92ba5c6c4783e2c431ae9208ff).
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). PDF Author is "Curated by Paata Ivanisvili", with
    Creator and Producer empty.
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files removed.
  - The only mention of companies or software agents is the required last line before the bibliography.
- Written from `targets/convex-body-domination/` (`NOTE.md`, `constructor_A.md`, `audit_hostile.md`, `AUDIT.md`,
  `blind_reconstruction_A.md`, `blind_reconstruction_B.md`, `blind_statements_A.md`, `blind_statements_B.md`).
  - F1 applied: no claim that the factor n in R1 is sharp. Remark 3.2 shows only that the factor in Lemma 3.1 is at least √m,
    and §6.2(4) states that the best factor in Proposition 1.5(2) is unknown.
  - F2 applied: the constructor's Theorem 4.1, hypothesis (H6) and claim R6 ("general T") are omitted entirely. The paper makes
    no statement about (H6) or about general operators with scalar pointwise or (1,1) sparse bounds.
  - F3 applied: Remark 6.3 states all three hypotheses (i)–(iii) of [NPTV, Lemma 3.2], including the covering hypothesis (iii),
    and says where the proof uses (iii).
  - The stronger constants of the blind reconstructions (n/5, 0.122 n, √n/5, 0.122 √n) appear only in Remark 4.13, titled
    "Not part of our results", which says that they were not verified and that nothing depends on them.
  - Not taken over: the constructor's claim that (ML) holds for Haar shifts (O4 of the hostile audit, cited but not checked),
    the hostile audit's side check comparing John, Auerbach and ℓ-positions, and the conjectural n√(log n) remark.
  - Changes of route relative to the constructor: the n-independent ℓ²_n-valued local estimate (the constructor's cited input
    (CZ1) and Lemma 3.1) is proved in full in §5.1–5.2, with explicit constants. Theorems 1.8 and 1.9 use one normalization
    (constant c_* of (5.2), sparseness (2·3^d)^{-1}) instead of the constructor's C_1.

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to the verified list R1–R5 in `AUDIT.md`, whose proofs the hostile
audit re-derived. "BEYOND" means beyond the verified list: these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quote of [NPTV, §1]; the notation change (their d, N are our n, d) | from the source |
| Defs. 1.1–1.3, Question 1.4 | Convex body averages, sparse families, (PW_n)(C,η), (F^{r,s}_n)(C,η), γ^pw_n, γ^{r,s}_n = inf C/η; questions (Q-pw), (Q-form), (Q-rate) | definitions, as in `constructor_A.md` |
| §1.3 | Known results: [NPTV, Thms. 3.4, 3.7, Lemma 3.2] (order n² from the factor Cd² in the penultimate display of that proof); [Hyt, Prop. 4.6, Cor. 5.4] (cn^{3/2}, (1−nε)-sparse); [LL, Thm. A] (n^{1+1/r+1/s}, 1/(2·3^d)-sparse, complex scalars); [Ler16, (3.4)] via [Hyt, Ex. 5.7]; [Hyt, Ex. 5.10]; [LoN] | cited; statements checked in the sources (see References) |
| Lemmas 2.1–2.4, Thm. 2.5, Lemmas 2.7–2.8 | Convex body averages (support function, inclusions, linear images, restriction to subcubes, sums); Σ\|Q\|a_Q ≤ η^{-1}∫m; sparse L² bound; ⟨\|F\|⟩ = c_m^{-1}M*(⟨⟨F⟩⟩) and c_m^{-1} ≤ √(πm/2); John; change of frame; duality M*(A^{-*}π_V L) ≤ (K·L) M(AK) | standard; the same steps appear in the verified proofs of R1, R4, R5 |
| Thm. 2.6 | MM*-estimate M(AK)M*(AK) ≤ C_0 log(m+1), cited from [FTJ], [Lew], [Pis82], [Pis89, Chs. 2–3] | cited, as in the verified R5 |
| Prop. 1.5(1) | Reformulation: (1.1) for f ⟺ scalar bounds for all θ·f with the same family | verified (R1) |
| Prop. 1.5(2), Lemma 3.1 | ⟨h_K(g)⟩_Q ≤ √(π/2) m K·⟨⟨g⟩⟩_Q; hence (PW_n)(C,η) ⇒ (F^{1,1}_n)(√(π/2) nC, η) | verified (R1); no sharpness claim (F1) |
| Remark 3.2 | The factor in Lemma 3.1 is at least √m (Rademacher functions) | BEYOND (F1 records only that the example gives √n) |
| §4.1–4.3: Lemmas 4.1–4.6, Cor. 4.4, Prop. 4.7 | Test functions (S1)–(S4); splitting; one coordinate (β_{1,1} = 1/4, β_{r,s} ≤ 1/2); fine block via Gram matrices and Schur's test (ρ_L, ρ_3 < 0.884); straddled indices and N*; ∫N* ≤ 1 + (n/L)(1 + 1/ln 2); majorants m_{r,s}, m^pw with ∫m_{1,1} ≤ 4.27, ∫m_{r,s} ≤ 3.11 + 2.77/(σ−1), ∫m^pw ≤ 4.07√n | verified (R2, R3) |
| Lemma 4.8 | Sf_k = g_k, Λ_S(f,g) = n/2 | verified (R2) |
| Lemma 4.9 | ⟨Hf_k, g_k⟩ = c_H + O(1.06 s_k), c_H = 4G/π² = 0.37122…; Λ_H(f,g) ≥ 0.37n − 0.16 | verified (R2). BEYOND: the written justification of Σ_j κ(j) = Σ_m ψ(m) (continuity of ψ, \|ψ(ξ)\| ≤ 4/(π²ξ²), uniform convergence) and \|κ(±1)\| ≤ 1/2 |
| Thm. 1.6 | γ^{r,s}_n(T) ≥ κ_T(n)n/(3.11 + 2.77/(σ−1)), γ^{1,1}_n(T) ≥ κ_T(n)n/4.27, κ_S = 1/2, κ_H(n) = 0.37 − 0.16/n; γ^{1,1}_n(S) ≥ n/8.54, γ^{1,1}_n(H) ≥ 0.049n | verified (R2); NEW as far as we can tell |
| Thm. 1.7 | γ^pw_n(T) ≥ κ_T(n)√n/4.07; γ^pw_n(S) ≥ √n/8.2, γ^pw_n(H) ≥ 0.051√n | verified (R3); NEW as far as we can tell |
| Remark 4.10 | (PW_1) for S and H with absolute constants: S/2 is a complexity-1 big Haar shift, a sum of two 1-separated ones; [NPTV, Thm. 3.7] with n = 1; union of the two dyadic families via Carleson and [LN, Lemma 6.3]; H via Thm. 1.8 with n = 1 | the constructor cites [NPTV, Thms. 3.4, 3.7]; the written reduction for S is BEYOND |
| Remark 4.11 | Any T with (S1)–(S4) test functions and pairing ≥ κn obeys the same lower bounds; the S pattern gives pairing 0 for H | BEYOND (constructor's Remark (1), made explicit) |
| Remark 4.12 | Complex scalars: complex scalar sparse bounds for S and H; complex bodies lie in real + i·real bodies, factor 4; hence the comparison with [LL, Thm. A] | BEYOND |
| Remark 4.13 | Blind-reconstruction constants | **not part of the results**; unverified, labelled as such, not used |
| Def. 5.1 | Dini Calderón–Zygmund operators (the class of [Hyt, Ex. 5.7]); H with c_K = 1/π, ω(t) = 4t/π | standard; the constants for H are BEYOND (elementary) |
| Lemmas 5.2–5.5 | n-free vector-valued CZ theory: (5.1) Σω(2^{-k-1}) ≤ D_ω; annuli; weak (1,1) of T (C_1) and T^♮ (Cotlar with square-root averaging, Kolmogorov; C_♮); grand maximal truncation M_{T,P}F ≤ C_M M + T^♮; \|T(F1_{3P})\| ≤ c_1\|F\| + M_{T,P}F | standard (the constructor's cited (CZ1)); the written proofs and explicit constants are BEYOND |
| Lemma 5.6 | ℓ²_n-valued Lerner local estimate with constant c_* independent of n and Σ\|P_j\| ≤ \|P\|/2 | verified in substance (constructor Lemma 3.1, from (CZ1)); this proof and c_* are BEYOND |
| Lemma 5.7 | Change of frame: \|AD_P\| ≤ c_*⟨\|AF\|⟩_{3P} and D_P ∈ V | verified in substance (local steps of R4, R5) |
| Thm. 1.8 | Dini CZOs: Tf ∈ √(π/2)c_* n Σ⟨⟨f⟩⟩_Q 1_Q with a (2·3^d)^{-1}-sparse family; γ^pw_n ≤ 2·3^d√(π/2)c_* n | verified (R4); possibly folklore (compare [Hyt, Ex. 5.10]); the explicit constants are BEYOND |
| Thm. 1.9 | Dini CZOs: \|Λ_T(f,g)\| ≤ (π/2)C_0c_* n log(n+1) Σ\|Q\|⟨⟨f⟩⟩_Q·⟨⟨g⟩⟩_Q; γ^{1,1}_n ≤ π3^dC_0c_* n log(n+1) | verified (R5); NEW as far as we can tell; the explicit constants are BEYOND |
| Cor. 1.10 | 0.049n ≤ γ^{1,1}_n(H) ≤ Cn log(n+1); 0.051√n ≤ γ^pw_n(H) ≤ Cn; 0.21n/(3.11 + 2.77/(σ−1)) ≤ γ^{r,s}_n(H) ≤ Cn log(n+1) | verified (R2–R5 combined); the (r,s) upper bound uses γ^{r,s} ≤ γ^{1,1} (BEYOND, one line) |
| Remark 5.8 | Where the factor n is saved; NPTV apply the scalar hypothesis with ε = δ/n | BEYOND (expository) |
| Def. 6.1, Prop. 6.2 | (ML)(ε_0,c) ⇒ (PW_n)(√(π/2)cn, 3^{-d}ε_0) | the hostile audit found it correct (constructor Prop. 5.1); not in the verified list, so BEYOND |
| Remark 6.3 | Hypotheses (i)–(iii) of [NPTV, Lemma 3.2] and how (iii) is used; the resulting order n² | F3 applied; BEYOND (description of [NPTV]) |
| §6.2 | Four open questions (gaps) | open |
| Remark 6.4 | For K = [−1,1]^n and every invertible A, c_n^{-1}M*(AK)/r(AK) ≥ 2c_n^{-1}\|B\|^{-1/n} = (1+o(1))n/√e (Hadamard and Urysohn) | the hostile audit found the statement correct (constructor §5); this proof is BEYOND |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Remark 3.2: the factor in Lemma 3.1 is at least √m (Rademacher example).
2. Lemma 4.9: the written proof of Σ_j κ(j) = Σ_m ψ(m) (formula for ŵ, continuity of ψ at 0, |ψ(ξ)| ≤ 4/(π²ξ²), uniform
   convergence of the periodization and of its Fourier series), and |κ(±1)| ≤ ‖w‖₂‖v‖₂ = 1/2.
3. Remark 4.10: (PW_1) with absolute constants for S, by reduction to [NPTV, Thm. 3.7] (complexity 1, parity split into two
   1-separated shifts, union of two dyadic sparse families via Carleson and [LN, Lemma 6.3]); for H via Theorem 1.8 with n = 1.
4. Remark 4.11: the general lower-bound principle, and the vanishing of the periodic pairing for the S pattern under H.
5. Remark 4.12: complex scalar sparse bounds for S and H (one common family for u₁, u₂), the inclusion of complex convex bodies
   in real + i·real bodies with factor 4, and the resulting comparison with [LL, Thm. A].
6. Definition 5.1: H is a Dini CZO with c_K = 1/π and ω(t) = 4t/π.
7. Lemmas 5.2–5.6: the self-contained n-independent vector-valued CZ theory with the explicit constants D_ω, C_1, c′, c″, C_♮,
   C_M, c_1, α, β, c_* (including the square-root averaging in Cotlar's inequality and the Kolmogorov-type bound for
   (M(|h|^{1/2}))²), and the measure bookkeeping |E| ≤ |P|/2^{d+2}, Σ|P_j| ≤ |P|/2 in Lemma 5.6.
8. Theorems 1.8 and 1.9 with their explicit constants and sparseness (2·3^d)^{-1}, including the globalization by the partition
   𝓡 of ℝ^d and the remainder bound 3^{d/2}‖T‖‖f‖_∞‖g‖_∞2^{-k-1}|R| in the proof of Theorem 1.9.
9. Corollary 1.10, the (r,s) upper bound via γ^{r,s}_n ≤ γ^{1,1}_n.
10. Remark 5.8: the comparison, including the description of where NPTV lose a factor n.
11. Proposition 6.2: (ML)(ε_0,c) ⇒ (PW_n)(√(π/2)cn, 3^{-d}ε_0) (hostile-audit checked as constructor Prop. 5.1).
12. Remark 6.3: the description of the hypotheses of [NPTV, Lemma 3.2] and the order n² that its proof gives.
13. Remark 6.4: the cube example (loss at least (1+o(1))n/√e in the step |AD_P| ≤ t for every frame), via Hadamard's and
    Urysohn's inequalities.
14. Remark 4.13: the audits should only confirm that the blind constants are labelled as unverified and used nowhere.

## References
Eleven items.
- Checked against the source TeX:
  - [NPTV17] (`data/src/P114/main.tex`, `data/pdf/P114_arxiv.txt`): the quotation; Theorem 3.4 (Dini CZOs); Definition 3.6
    and Theorem 3.7 (r-separated big Haar shifts, and the splitting of a complexity-r shift into r+1 separated ones);
    Lemma 3.2 with hypotheses (i)–(iii) and the factor Cd² in the penultimate display of its proof (applied with ε = δd^{-1});
    Lemma 3.5, which quotes [Ler16, Lemma 3.2]; Definition 2.1 (classical sparseness, which implies sparseness in our sense).
  - [Hyt24] (arXiv:2301.00617 TeX and compiled .aux, kept in /tmp, not in the repository): Proposition 4.6, Corollary 5.4,
    Lemma 4.1, Example 5.7 (the class of Dini CZOs, and that [Ler16, (3.4)] is "formally slightly weaker") and Example 5.10
    (Banach space valued CZOs).
  - [LL26] (arXiv:2608.24802 TeX, kept in /tmp): Theorem A (constant ≲ n^{1+1/r+1/s}η^{-1}C, 1/(2·3^d)-sparse, complex scalars)
    and the sparse sum inequality in the proof of Theorem 3.4.
  - [LN19] (arXiv TeX, kept in /tmp): Lemma 6.3 (a Λ-Carleson family is Λ^{-1}-sparse).
- Bibliographic data checked on Crossref:
  - [NPTV17] Adv. Math. 318 (2017), 279–306.
  - [Hyt24] J. Math. Anal. Appl. 529 (2024), no. 2, Paper No. 127565.
  - [LN19] Expo. Math. 37 (2019), no. 3, 225–265.
  - [FTJ79] Israel J. Math. 33 (1979), no. 2, 155–171.
  - [Lew79] Mathematika 26 (1979), no. 1, 18–29.
  - [Pis82] Ann. of Math. (2) 115 (1982), no. 2, first page 375 (end page 392 from the standard citation).
  - [Pis89] Cambridge Tracts in Mathematics 94 (1989). Chapter 2 is "Gaussian Variables. K-Convexity" (pp. 13–26) and
    Chapter 3 is "Ellipsoids" (pp. 27–40); the MM*-estimate is cited to these two chapters, not to a theorem number.
  - [LoN22] Math. Z. 301 (2022), no. 1. Crossref gives article pagination 1–35; the print pages 1107–1141 are taken from the
    bibliography of [LL26].
- [Ler16] New York J. Math. 22 (2016), 341–349 (no DOI), as in the bibliographies of [Hyt24] and [NPTV17]; display (3.4) is
  cited as in [Hyt24, Example 5.7]. Not inspected.
- [Joh48] (Courant anniversary volume, 1948, pp. 187–204): standard citation, not inspected. The contents of [FTJ79], [Lew79]
  and [Pis82] (ℓ-position bounded by the K-convexity constant; K-convexity constant ≲ log(m+1)) are cited from standard
  knowledge, not inspected in full text.

## Reproducibility (`code/`)
`code/check_constants.py` (standard library only) runs single-threaded in well under 1 s; its output is
`code/check_constants.txt`, and all 32 checks pass. It checks:
- ρ_3 < 0.884 and the bounds ∫m_{1,1} ≤ 4.27, ∫m_{r,s} ≤ 3.11 + 2.77/(σ−1), ∫m^pw ≤ 4.07√n of Proposition 4.7;
- the final constants of Theorems 1.6 and 1.7 (n/8.54, 0.049n, √n/8.2, 0.051√n, κ_H(n) ≥ 0.21);
- c_H = 4G/π², the boundary bound 1 + (ζ(2)+ζ(3))/(16π) < 1.06, and the decay bound |κ(j)| ≤ 1/(32π(|j|−1)³) for
  2 ≤ |j| < 200 (worst ratio 0.989);
- Lemma 4.9 directly: Σ_j κ(j) = c_H to 10⁻⁹, and |⟨HW,V⟩ − Nc_H| ≤ 1.06 for N ≤ 256 from exact closed-form double
  integrals (measured ≈ 0.0694);
- c_m^{-1} ≤ √(πm/2) (Lemma 2.4(2)).

## Status
**Both paper audits PASS WITH MINOR REVISIONS; revised (rounds 1 and 2, see `REVISIONS.md`); round-1 re-reviews: one remaining change each (RR1),
applied in round 2; audit 1 re-review round 2: PASS ("may be marked final"); audit 2 confirmation running.**
- Current files: `main.tex` md5 938d226945c3044f04b535c8f7ddae98, `main.pdf` md5 de5e44374794e3e5aaf6cf968269f818 (17 pp.).

## Audits
- 2026-12-07 08:53 PT: paper audit 1 (bc-6db8cf8c…) and paper audit 2 (bc-b1440265…) launched (time box ~3 h). Blind checks of the statements beyond
  the verified list, derived before reading the paper's proofs: audit 1 items 1–7; audit 2 items 8–14.
- 2026-12-07 09:24 PT: paper audit 1 (bc-6db8cf8c…, `AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS.** Items 1, 2, 3, 5, 6, 7 VALID; item 4 (Remark 4.11)
  VALID WITH FIXES. Main results (Prop. 1.5, Theorems 1.6–1.9, Cor. 1.10) correct with fixes F1–F3 and right constants; `code/` reruns identically; an
  independent calculation confirms the pairing values for H and the S pattern; quote verbatim; citations match; clean build. Required R1 (Remark 4.11
  must also require f_k, g_k to vanish outside [0,1); counterexample in the report), R2 (the lower bound is proved only for r, s ∈ [1,2]: §6.2(3), line 157
  and the abstract must say so); optional O1–O8.
- 2026-12-07 09:27 PT: paper audit 2 (bc-b1440265…, `AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS.** No mathematical error; items 8–13 VALID, item 14
  confirmed (blind constants only in Remark 4.13, labelled unverified); F1–F3 applied, Theorem 4.1/(H6) absent; check script reproduces; own checks in
  `code_audit2/` agree; clean build. Required R1 ("penultimate display"), R2 (Remark 4.11 hypothesis; identity operator counterexample), R3 (restated
  Laukkarinen–Lorist bound only justified for S and H), R4 ("necessary loss n" only for r, s ∈ [1,2]); optional O1–O8.
- 2026-12-07 09:27 PT: revision round 1 applied by the coordinator (all required changes; R3 by restricting to S and H; optional changes as listed in
  `REVISIONS.md`). Re-reviews by both auditors launched.
- 2026-12-07 09:34 PT: re-review by paper audit 2 (round 1): all changes of both audits correct, nothing relies on the removed general real-form bound,
  clean build, PDF matches source, STATUS notes fixed. One remaining required change RR1 (l. 121: 𝖲 and H used before their definition at l. 143;
  replacement sentence given). To be applied together with audit 1's re-review outcome.

