# Status — paper/zygmund-exponent

- Target: zygmund-exponent (P005-Q4; problem N133). The question is the optimal exponent β* in Nazarov's quantitative Zygmund theorem:
  ‖f‖₂² ≤ exp(B(ε, R(Λ)) μ(E)^{−2−ε}) ∫_E|f|² dμ for f ∈ L²_Λ, R(Λ) < ∞. Source: F. L. Nazarov, *Local estimates of exponential polynomials
  and their applications to inequalities of the uncertainty principle type*, Algebra i Analiz 5 (1993), no. 4, 3–66; St. Petersburg Math. J. 5
  (1994), no. 4, 663–717 ([Na1]; quoted from the English AMS-TeX file `data/pdf/arch_paper.tex`, dated 28 December 1992, archived copy cited
  in the bibliography). Nazarov proves β* ≤ 2 and notes β* ≥ 1; the optimal value is open.
  - Quoted verbatim in §1.1 with line numbers of that file: Zygmund's theorem (3.1), (3.2) (§3.4, l. 3697–3718); Theorem 3.6 and
    Corollary 3.7 (l. 3754–3776); the sharpness remark (l. 3785–3793); Mandelbrojt's theorem and the random spectrum (§4.3, l. 5326–5362).
  - Also quoted: the case Mτ > 1 inside the proof of the periodic Corollary 3.5 (l. 3854–3866), Nazarov's own explanation of the second
    factor 1/μ (l. 4087–4095), Theorems 1.4, 1.5 and Lemma 2.1 of [Na1] (l. 1114–1125, 1237–1245, 1703–1713).
- Answer, with the scope of `targets/zygmund-exponent/AUDIT.md` (coordinator's verdicts 21:46 PT and 22:05 PT): **PARTIAL (N133 = PARTIAL).**
  1 ≤ β* ≤ 2 is unchanged for general measurable sets. The abstract, §1.1 ("Scope"), §1.2 and §8 ("Summary of the scope") all say this.
  - Power 1 (up to logarithmic factors) for unions of K arcs (log K), for every E when Λ lies in an interval of length N (log N), and for
    periodic Swiss cheese with L ≤ n levels uniformly in the ratio Q of scales.
  - Lower bound exp(c/μ) for B₂ spectra (R = 1) on arcs; the exceptional subspace in Nazarov's argument cannot be smaller (dimension ≍ 1/μ).
  - Conditional: a doubling lemma (ML1) ⟹ β* = 1; a gain cμ(μ/R)^α per step (ML2) ⟹ β* ≤ 1 + α. Both open (Problems 8.2, 8.3).
- Paper: `main.tex` / `main.pdf`, **17 pp.**, titled "On the optimal exponent in Nazarov's quantitative Zygmund theorem".
  - md5: `main.tex` b7e697bcd409929077dddd796171a0be; `main.pdf` 72d04bd96a03673a2e813dc94bc64e89.
  - Structure: §1 Introduction (problem with verbatim quotes, definitions of C(E,Λ), 𝒵_R, D_R, β*; results; where the exponent 2 comes from;
    related work; organization); §2 Preliminaries (exceptional subspace, shift step, multiplier identity, the class EPⁿ(τ,κ), quoted results
    of [Na1]); §3 Nazarov's periodic estimate (Theorem 3.1 with full proof); §4 The one-step bound and its consequences; §5 Periodic Swiss
    cheese; §6 Lower bounds and the exceptional subspace; §7 What would improve the exponent; §8 Open problems; Acknowledgments; 13 references.
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`), no affiliation, address or email. PDF Author is "Curated by Paata
    Ivanisvili", Creator and Producer empty; hyperref with `hidelinks,hypertexnames=false`. Preamble conventions as in
    `paper/rademacher-exponent/main.tex`.
  - Last line before the bibliography: "This work was done with Grok Bot and Cursor agents." This is the only mention of companies or
    software agents (checked with grep on `main.tex` and on the PDF text).
  - Built with three pdflatex passes (in /tmp; the PDF was copied): no warnings, no undefined references, no over- or underfull boxes. No
    auxiliary files in this directory.
- Written from `targets/zygmund-exponent/` (`NOTE.md`, `constructor_A.md`, `constructor_B.md`, `audit_hostile.md`, `blind_reconstruction.md`,
  `blind_reconstruction_L2.md`, `AUDIT.md`; `code_*` used as evidence only) and the sources `data/pdf/arch_paper.tex` ([Na1]) and the archived
  `logp.tex` ([Na2], copy in /tmp, not in the repository).
  - Proof of Theorem 3.1 = (N93-P): constructor B's Theorem B (A″ = 5.3·10⁶), with Step 0 (measurable choice) and Step 1 (arc length via
    Theorem 1.4 at the threshold ηⁿ) as in the hostile audit; Remark 3.8(2) records the alternative route of the blind reconstruction.
  - Constant A₁ = 1024A″ in §4 is the blind reconstruction's (constructor B had 32768A″); Corollary 5.9 uses the level-2 constant
    (30R/μ) log(5A₁R³/μ⁵) + log(18A₁R/μ³).
  - Theorem 5.8 follows the level-2 blind assembly (holes filled coarse to fine, jump T_j = ρd_j, arc C_L of length ≥ 0.742|I|).
- Hostile-audit fixes built in:
  - F1: Remark 3.3 says N93 l. 3138–3140 is correct (Bernstein–Walsh for an arc, max of the Green function log cot(πℓ/4)); only the
    justification is incomplete. The paper does not say N93 is wrong there.
  - F2: slip list in Remark 3.8(3): l. 3314, l. 3323, l. 3403 (not 3401), and l. 4003 with |σ_{n+1}|².
  - F3: the progression form CB9 is not included. Measurability: Step 0 of Lemma 3.2 for Theorem 3.1; for Theorem 5.8 a remark after the
    proof (one shift t_j per level, so no measurability in t is needed).
  - F4, F5: Remark B9a (variants without 4 | ρQ, small M) is not included; Theorem 5.8 keeps 4 | ρQ, d₁ < μ/2, M ≥ 3.
  - F6: Definition 5.1 and the hypotheses of Theorem 5.8 and Corollary 5.9 are stated in full; "uniformly in Q" refers to this family.
  - F7: the statement e^{Θ(n² log n)} appears only for random holes, as a heuristic (Problem 8.4).
  - F8: (ML4), (ML5) are not mentioned.
  - F9: "B₂ set" (R(Λ) ≤ 1) is used throughout; Remark 6.4 explains that "B₂" cannot be replaced by "Sidon" in the harmonic-analysis sense.
  - F10: Lemma 5.4 assumes Q ≥ 16 (automatic in Theorem 5.8, where Q ≥ 36); Q ≥ 16n² is not used anywhere.
  - F11: R ≥ 1 is stated in §1.2 (no loss: #Λ ≤ 1 is trivial).
  - F12: Proposition 7.1(b) is proved with a backward comparison over [m_{k−1}, m_k] ⊂ (0,1), so A ≥ 1 suffices and the constant is 2^{2+α}
    (better than 2^{3+α}); no condition AR/μ ≥ 4 is needed.
  - F13: the budget in §1.3 is stated without the difference-lemma computation, so the condition does not arise.
  - F14: Proposition 6.3 starts with p₁ an odd prime.
  - Lemma 5.6(a) is stated for exponential polynomials with at most n frequencies (level-2 fix); Remark 5.7 gives the counterexample with
    n + 1 frequencies.
- Literature tags as in `audit_hostile.md` §4.2 and `AUDIT.md`:
  - Theorem 3.1 is Nazarov's statement (KNOWN); new is the complete proof with an explicit constant. Lemmas 2.1, 2.2 are Nazarov's.
  - Theorem 4.1 is PARTLY KNOWN (implicit in [Na1], not stated there).
  - Corollary 4.3 for one arc is KNOWN in a stronger form (Mandelbrojt–Belov–Mikheev, no logarithm; Remark 4.4). K ≥ 2 arcs (log K) and
    Corollary 4.5 (span N, every E, log N) are NEW as far as we can tell.
  - Theorem 5.8 and Corollary 5.9 are NEW as far as we can tell.
  - β* ≥ 1 is KNOWN ([Na1] §4.3); Propositions 6.2, 6.3 are PARTLY KNOWN (Remark 6.4). Proposition 6.5 is PARTLY KNOWN (Remark 6.6,
    Landau–Widom).
  - Proposition 7.1 and Remark 7.2: new as stated, formal.
- Not claimed:
  - any improvement of β* ≤ 2 for general measurable sets;
  - whether β* > 1 (Problem 8.5);
  - the random-dust case (Problem 8.4; the survival heuristic is labelled "Heuristically").

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md` (Z1–Z6). "BEYOND" means beyond the verified list: these items need a
blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quotes; definitions of C(E,Λ), 𝒵_R, D_R(m), β*; 1 ≤ β* ≤ 2 | from the source |
| §1.1, last paragraph | β < 2 ⟹ log^s(1 + 1/\|f\|) integrable for s < 1/β | BEYOND (elementary) |
| Lemmas 2.1, 2.2, (2.1) | Exceptional subspace (dim ≤ [4R(1−m)/m]; V_F = 0 if m ≥ 4R/(4R+1)); shift step with one t; multiplier identity | Nazarov (l. 3911–4073); verified (hostile Lemma B0; blind L2 L-B0) |
| Thm 3.1, Lemmas 3.2–3.7 | Nazarov's periodic estimate, A″ = 5.3·10⁶, K₁(n) ≤ (333n(n+1))^n; concentration, essential spectrum, approximation on a period, Turán lemma for quasi-polynomials | verified (Z1: constructor B Theorem B, hostile; blind own proof); statement KNOWN |
| Remark 3.3 | N93 l. 3138–3140 correct by Bernstein–Walsh; Green-function computation via s = −i(z−1)/(z+1) | F1 text verified (hostile); the explicit Cayley-map computation BEYOND |
| Remark 3.8 | (1) role of τ ≤ 1; (2) alternative proof via [Na1] Lemma 3.3 (sketch); (3) slips l. 3314, 3323, 3403, 4003 | (3) verified with fixes (hostile); (1), (2) BEYOND |
| Thm 4.1, (4.1) | log C ≤ 2n log(A″n²/(τ_Eμ)) + log(1 + 4(n+1)/μ); 1 + 4(n+1)/μ ≤ 37R/μ² | verified (Z1); PARTLY KNOWN |
| Lemma 4.2, Cor 4.3 | μ(E∖E_t) ≤ Knt; log C ≤ (16R/μ) log(A₁KR³/μ⁵) + log(A₁R/μ²); arcs of length ≥ ℓ | verified (Z2); one arc KNOWN in stronger form; K arcs NEW AFAWCT |
| Remark 4.4 | m ≤ 1 + √(2RN); Mandelbrojt (a) with σ = ½ gives exp(B/μ) on arcs; classical route for K arcs gives RK/μ | hostile literature table |
| Cor 4.5 | Span N: same bound with N for every measurable E (bathtub reduction to ≤ N arcs) | verified (Z2); NEW AFAWCT |
| Remark 4.6 | Comparison with other routes; sharp up to the log by Prop 6.2; extremal-function sentence | routes from hostile table; last sentence BEYOND |
| Cor 4.7 | Near-extremizers (span, arcs, τ_E < exp(−cμ^{1−β})), c = 1/(64R) | BEYOND (constructor A5; hostile VALID, not in blind list) |
| Def 5.1, Lemma 5.2 | Periodic Swiss cheese; structure facts (F1), (F2) | verified (part of Z3 assembly) |
| Prop 5.3 | ρ = 1/(n+1): ⋂_{k≤n'}(E′ − kt*) = ∅, τ_{E′} ≤ d_L/(n+1); bounds of §4 ≥ 2n(L−1) log Q, (16R/μ)(L−1) log Q | blind level 1 (Z3 discussion); the explicit lower bounds for the §4 bounds BEYOND (elementary) |
| Lemma 5.4 | μ(E_t) ≥ 0.572μ for lattice shifts t ∈ d_{j+1}ℤ ∩ (0, d_j/(4n)] | verified (hostile; blind L2 L-B6) |
| Lemma 5.5 | Root reflection: \|P(w^K)\| ≤ (2K)^d\|q(w)\|; pointwise recurrence | verified (hostile; blind L2 L-B10) |
| Lemma 5.6, Remark 5.7 | (a) ≤ n frequencies; (b) jump out of a block; counterexample with n + 1 frequencies | verified (blind L2 L-B8 with the fix) |
| Thm 5.8 | ∫_{C_L}\|f\|² ≤ (1 + n(n+1))^L (1 + 8·64^n/μ) ∫_E\|f\|², \|C_L\| ≥ Md₁ − (72/35)d₁ | verified (Z3); the intermediate constant (1 + 8·64^n/μ) as written BEYOND (bookkeeping) |
| Cor 5.9 | log C(E_SC, Λ) ≤ (30R/μ) log(5A₁R³/μ⁵) + log(18A₁R/μ³) for M ≥ 8, L ≤ n, uniformly in Q | verified (Z3); NEW AFAWCT |
| Remark 5.10 | (1) hypotheses used; general L adds L log(3n²); (2) existence of parameters (n ≥ 22R); (3) lower bound log C ≥ 2/(3πe³μ) on the family; (4) τ_E → 0 with C bounded | (3) blind level 1; (1), (2), (4) BEYOND |
| Lemma 6.1 | Erdős–Turán: R(S_p) = 1, gaps ≥ p + 1 | classical [ET]; proof written out |
| Prop 6.2 | C(J_p, S_p) ≥ (3π/2)e^{2p}, ℓ_p = 2/(3πe²p); D₁(m) ≥ exp(c₁/m) | verified (Z4); PARTLY KNOWN |
| Prop 6.3 | One infinite B₂ spectrum Λ_∞ with C(J_{p_l}, Λ_∞) ≥ (3π/2)e^{2p_l} | BEYOND (constructor A Lemma 2.4; hostile VALID WITH FIXES, F14; not in blind list) |
| Remark 6.4 | Credits; B₂ vs harmonic-analysis Sidon: Hadamard example (≤ 1 + log_q(N+1) per window, [Na2] l. 53–55 and log^{10}), Rudin's √p bound ⟹ O(log N) per window | F9 sentence (hostile); the O(log N) derivation and the Hadamard count BEYOND |
| Prop 6.5 | ≥ ⌈p/2⌉ eigenvalues ≤ μp4^{1−p} on arcs of length 1/(12πep); dim V ≥ 1/(24πeμ); also for Λ ⊃ S_p + N | verified (Z5); extension to Λ ⊃ S_p + N and the threshold ημ sentence BEYOND (trivial) |
| Remarks 6.6, 6.7 | Landau–Widom and interlacing; comparison with the Rademacher companion paper | literature; companion claims checked against `paper/rademacher-exponent/main.tex` |
| Prop 7.1 | (a) (ML1) ⟹ β* = 1; (b) (ML2) ⟹ β* ≤ 1 + α with constant 2^{2+α}/(c(1+α)), A ≥ 1 | verified (Z6) in substance; the new proof of (b) (backward comparison) and its constant BEYOND |
| Remark 7.2 | Local form of (ML1) (relative Zygmund–Remez inequality), equivalence up to constants | hostile ("new as stated, formal"); BEYOND for the blind check |
| Remark 7.3 | What would not suffice | consequences of Props 5.3, 6.5 |
| §8 | Problems 8.1 (β* < 2), 8.2 (ML1), 8.3 (ML2), 8.4 (random dust, heuristic), 8.5 (β* > 1) | open |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Corollary 4.7 (near-extremizers), with c = 1/(64R) and the proof "(32R/μ)cμ^{1−β} = ½μ^{−β}".
2. Proposition 6.3 (one infinite B₂ spectrum): the interval separation [p_l + 1, 2p_l²), (4p_l², 7p_l²), and uniqueness of representations.
3. Proposition 7.1(b): the backward-comparison proof (d(m_k)F(m_k) ≤ 2^{1+α}∫_{m_{k−1}}^{m_k}F, all m_k < μ_* < 1) and the constant
   2^{2+α}AR^{1+α}/(c(1+α)); only A ≥ 1 is assumed.
4. Remark 3.3: the Green-function computation (Cayley map to the segment [−tan(πℓ/2), tan(πℓ/2)], value log cot(πℓ/4) at the opposite point).
5. Remark 6.4: the Hadamard window count, the use of Mandelbrojt's theorem for every σ > 0, and the derivation of O(log N) elements per
   window from ‖g‖_p ≤ C√p‖g‖₂ (test function: sum of the k exponentials, |g| ≥ k/2 on an arc of length 1/(3N), p = log(3N)).
6. Remark 5.10(1), (2), (4): general L (extra term L log(3n²)), |I| < eμ, existence of admissible parameters for n ≥ 22R and arbitrarily
   large Q, and the conclusion about log(1/τ_E).
7. Theorem 5.8: the intermediate constant (1 + n(n+1))^L(1 + 8·64^n/μ) (recursion S_j ≤ (1 + n(n+1))S_{j−1} + (n+1)64^nκ²).
8. Proposition 5.3: lower bounds 2n(L−1) log Q and (16R/μ)(L−1) log Q for the bounds of Theorem 4.1 and Corollary 4.3.
9. Remark 3.8(1), (2): role of τ ≤ 1, and the alternative proof route (sketch only; not used).
10. Proposition 6.5: the extension to Λ ⊃ S_p + N and the remark on thresholds ημ with η > p4^{1−p}.
11. §1.1: the consequence β < 2 ⟹ integrability of log^s(1 + 1/|f|) for s < 1/β.
12. Remark 4.6, last sentence (exponent 1 for span N(μ) with log N(μ) = μ^{−o(1)}).
13. Remark 7.2 (local form of (ML1)).

## References
Thirteen items. No reference was invented; every entry was checked.
- Checked on Crossref (title, authors, journal, volume, issue, pages, year): [Be] Math. USSR-Sb. 28 (1976), no. 3, 389–419,
  doi:10.1070/SM1976v028n03ABEH001659 (Russian original Mat. Sb. 99(141) (1976), no. 3, 433–467); [ET] J. London Math. Soc. 16 (1941), no. 4,
  212–215; [LW] J. Math. Anal. Appl. 77 (1980), no. 2, 469–481; [Mi] Math. USSR-Sb. 27 (1975), no. 4, 481–502 (Russian original Mat. Sb.
  98(140) (1975), no. 4, 538–563); [NNS] St. Petersburg Math. J. 25 (2014), no. 3, 467–494 (arXiv:1301.0529); [Ra] Cambridge Univ. Press,
  1995, doi:10.1017/CBO9780511623776 (Theorem 5.5.7 is the Bernstein–Walsh lemma); [Ru] J. Math. Mech. 9 (1960), no. 2, 203–227,
  doi:10.1512/iumj.1960.9.59013; [Sa] Comm. Math. Phys. 402 (2023), no. 2, 1513–1549 (arXiv:2101.06985).
- Checked on zbMATH: [Na1] Zbl 0822.42001 (title with "of"); [Zy] Ann. Soc. Polon. Math. 21 (1948), 52–69 (Zbl 0032.06301).
- Checked against the archived files: [Na1] `paper.tex` (web.archive.org, 22 March 2023; same text as `data/pdf/arch_paper.tex`) — all
  quotes and line numbers; [Na2] `logp.tex` (web.archive.org, 22 March 2023) — l. 44–52 (Theorem 1, sharpness), l. 53–55 (Hadamard gaps
  satisfy (∗)), l. 187–191 (log^{10} bound).
- [Ma] (Mandelbrojt 1937) is cited as in [Be] (theorem on p. 84); the book itself was not inspected.
- [Iv] is the companion paper `paper/rademacher-exponent` ("Curated by Paata Ivanisvili", preprint, 2026); its claims used in Remark 6.7
  were checked against its abstract and §1.
- Not inspected: the text of [Ru] (the √p inequality for Sidon sets is cited as the standard result of that paper), and the text of [LW]
  beyond its title and abstract data.

## Reproducibility (`code/`)
`code/check_constants.py` runs single-threaded in about 6 s (standard library and mpmath). Its output is `code/check_constants_output.txt`:
25 checks, all pass. It checks:
- the constants of Theorem 3.1 (1941504e < 5.28·10⁶, 384e/π ≤ 333, 8(n+1)²(4n+5) ≤ 632·4^n and (4n+5)^{1/2} ≤ 3^n for n ≤ 500);
- Remark 3.3: max of the Green function = log cot(πℓ/4) (Joukowski map), and (4/π) arctan(δ/4e) < δ;
- the arithmetic of Lemma 5.4, Theorem 5.8 and Corollary 5.9 (1.711, 0.428, 72/35, 0.742 ≥ 8/11, (11/8)⁵ ≤ 5, 12288 ≤ 5A₁, 8e < 22);
- Lemma 5.6(b) exhaustively for n ≤ 6, Q ≤ 72; the counterexample of Remark 5.7 (60 digits);
- Lemma 5.4 on four sample Swiss-cheese sets (exact, on the grid of d_{L+1}-cells; minimal ratio 0.667);
- Proposition 5.3 on a fine grid for n ≤ 5;
- Lemma 6.1 for odd primes p ≤ 60, and R(B₁ ∪ B₂) = 1 for the first two blocks of Proposition 6.3;
- Propositions 6.2 and 6.5 for p ∈ {3, 5, 7, 11, 13}, with the eigenvalues of the compression computed at 60 digits.

## Status
Draft complete: 17 pp., clean build. **Awaiting paper audits.**
