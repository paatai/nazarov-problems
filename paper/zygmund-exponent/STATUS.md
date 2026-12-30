Curated by Paata Ivanisvili

**22 December 2026, 15:15 PT: outdated status sentences corrected.** Section 1.3, last paragraph, and Problem 8.4 (multi-scale dust: answered, yes); reference [Iv3]. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 ea405f188cb156561e13471fdb17a214, `main.pdf` md5 abf3432c2ac9c487af6596b7ce2389b6, 18 pages (other md5 sums in this file are older).

**Dated notes added.** 29 December 2026, 23:00 PT, version 1.5: dated notes: the exponent β* is 1 (paper `zygmund-exponent-one`); this answers the main question of the paper. No theorem and no proof changed. Now `main.tex` md5 2352b306c6b7fd70a5e0e5cced78d686, `main.pdf` md5 b559f71588f296eaae32e6e77efe7289 (other values in this file belong to the version before).

## Version 1.4 (04:36 PT, 22 December 2026): a note on Hadamard gaps; the paper stays FINAL

Section 1.4 and Remark 6.4 quote Nazarov's bound with log^10(2/μ(E)) for spectra with Hadamard gaps as the best one. The power 10 can be replaced by 2 for every measurable E (`paper/rademacher-fourier-exponent-two`, version 2.0, Theorem 3); a dated note in Section 1.4 and a parenthesis in Remark 6.4 say so. Reference [Iv2] added.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.4".
Acknowledgments: standard acknowledgment sentence.
18 pages. `main.tex` md5 `b53171a0d4dba47f1c1f6ae4bc58dc6d`, `main.pdf` md5 `617c7f69448707bdc352191caf0e98e4`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `855fe81d41c544ecb06cd4b5c475337c`, `main.pdf` md5 `8a9c59416d234e2e530b0afeb05c4e3f`; its record follows.

## Version 1.3 (02:58 PT, 22 December 2026): credit to Kovrizhkin; the logarithm in Remark 4.6; the paper stays FINAL

What was missing in version 1.2: (a) the credit to O. Kovrizhkin, J. Math. Anal. Appl. 288 (2003), Lemma 1, who has the exponent 2 with a logarithm in place of the ε of Nazarov's theorem (note in Section 1.1, one sentence in Section 1.4, reference [Ko]); (b) in Remark 4.6 the remark that the logarithm in the bound R²μ^{−2} log(R/μ) can be dropped (sheet N133). The comparison made there stays true. The questions of the last section are still open.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.3".
Acknowledgments: standard acknowledgment sentence.
18 pages. `main.tex` md5 `855fe81d41c544ecb06cd4b5c475337c`, `main.pdf` md5 `8a9c59416d234e2e530b0afeb05c4e3f`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `e0d94e41971d0faac66c51183853795d`, `main.pdf` md5 `6fd658258cc5f90f216177452225e726`; its record follows.

## Version 1.2 (02:25 PT, 22 December 2026): a note on the power 2 without loss; the paper stays FINAL

No sentence of the paper was wrong. A dated note in Section 1 says that the loss ε in Nazarov's theorem can be removed: C(E,Λ) ≤ exp{C R(Λ)²/μ(E)²} with an absolute constant C, and 4/p in place of 4/p + ε (sheet N133). The exponent β* is not changed by this. Reference [N133] added.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.2".
Acknowledgments: standard acknowledgment sentence.
18 pages. `main.tex` md5 `e0d94e41971d0faac66c51183853795d`, `main.pdf` md5 `6fd658258cc5f90f216177452225e726`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `d7d25f36a3fd1330b5278c2a12a3efaf`, `main.pdf` md5 `51dde0ad4428ee41ed3d20b603d604c5`; its record follows.

# Status — paper/zygmund-exponent

- Target: zygmund-exponent (P005-Q4; problem N133). The question is the optimal exponent β* in Nazarov's quantitative Zygmund theorem:
  ‖f‖₂² ≤ exp(B(ε, R(Λ)) μ(E)^{−2−ε}) ∫_E|f|² dμ for f ∈ L²_Λ, R(Λ) < ∞. Source: F. L. Nazarov, *Local estimates of exponential polynomials
  and their applications to inequalities of the uncertainty principle type*, Algebra i Analiz 5 (1993), no. 4, 3–66; St. Petersburg Math. J. 5
  (1994), no. 4, 663–717 ([Na1]; quoted from the English AMS-TeX file `data/pdf/arch_paper.tex`, dated 28 December 1992, archived copy cited
  in the bibliography). Nazarov proves β* ≤ 2 and notes β* ≥ 1; the optimal value is open.
  - Quoted verbatim in §1.1 with line numbers of that file: Zygmund's theorem (3.1), (3.2) (§3.4, l. 3697–3718); Theorem 3.6 and
    Corollary 3.7 (l. 3754–3776); the sharpness remark (l. 3785–3793); Mandelbrojt's theorem and the random spectrum (§4.3, l. 5326–5362).
  - Also quoted: the case Mτ > 1 inside the proof of the periodic Corollary 3.5 (l. 3854–3866), Nazarov's own explanation of the second
    factor 1/μ (l. 4088–4095), Theorems 1.4, 1.5 and Lemma 2.1 of [Na1] (l. 1114–1125, 1237–1245, 1703–1713).
- Answer, with the scope of `targets/zygmund-exponent/AUDIT.md` (coordinator's verdicts 21:46 PT and 22:05 PT): **PARTIAL (N133 = PARTIAL).**
  1 ≤ β* ≤ 2 is unchanged for general measurable sets. The abstract, §1.1 ("Scope"), §1.2 and §8 ("Summary of the scope") all say this.
  - Power 1 (up to logarithmic factors) for unions of K arcs (log K), for every E when Λ lies in an interval of length N (log N), and for
    the periodic Swiss-cheese sets of Corollary 5.9 (L ≤ n levels, holes of relative size ρ ≤ 1/(n+1), 4 ∣ ρQ, d₁ < μ/2, M ≥ 8),
    uniformly in the ratio Q of scales.
  - Lower bound exp(c/μ) for B₂ spectra (R = 1) on arcs; the exceptional subspace in Nazarov's argument cannot be smaller (dimension ≍ 1/μ).
  - Conditional: a doubling lemma (ML1) ⟹ β* = 1; a gain cμ(μ/R)^α per step (ML2) ⟹ β* ≤ 1 + α. Both open (Problems 8.2, 8.3).
- Paper: `main.tex` / `main.pdf`, revision 1, **18 pp.**, titled "On the optimal exponent in Nazarov's quantitative Zygmund theorem".
  - md5 (revision 1): `main.tex` 60eaa1b059091b4321d0d8a51df759d4; `main.pdf` a8f26972a21a278c1b62cb75ee8d7938.
  - Audited version (revision 0): `main.tex` b7e697bcd409929077dddd796171a0be; `main.pdf` 72d04bd96a03673a2e813dc94bc64e89; 17 pp.
    The changes are listed in `REVISIONS.md`.
  - Structure: §1 Introduction (problem with verbatim quotes, definitions of C(E,Λ), 𝒵_R, D_R, β*; results; where the exponent 2 comes from;
    related work; organization); §2 Preliminaries (exceptional subspace, shift step, multiplier identity, the class EPⁿ(τ,κ), quoted results
    of [Na1]); §3 Nazarov's periodic estimate (Theorem 3.1 with full proof); §4 The one-step bound and its consequences; §5 Periodic Swiss
    cheese; §6 Lower bounds and the exceptional subspace; §7 What would improve the exponent; §8 Open problems; Acknowledgments; 13 references.
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`), no affiliation, address or email. PDF Author is "Curated by Paata
    Ivanisvili", Creator and Producer empty; hyperref with `hidelinks,hypertexnames=false`. Preamble conventions as in
    `paper/rademacher-exponent/main.tex`.
  - The last line before the bibliography is the mandatory acknowledgment sentence, unchanged in revision 1. It is the only mention of
    companies or software agents (checked with grep on `main.tex` and on the PDF text).
  - Revision 1 was built with three pdflatex passes (in /tmp; the PDF was copied): no warnings, no undefined references, no over- or
    underfull boxes. No auxiliary files in this directory.
- Written from `targets/zygmund-exponent/` (`NOTE.md`, `constructor_A.md`, `constructor_B.md`, `audit_hostile.md`, `blind_reconstruction.md`,
  `blind_reconstruction_L2.md`, `AUDIT.md`; `code_*` used as evidence only) and the sources `data/pdf/arch_paper.tex` ([Na1]) and the archived
  `logp.tex` ([Na2], copy in /tmp, not in the repository).
  - Proof of Theorem 3.1 = (N93-P): constructor B's Theorem B (A″ = 5.3·10⁶), with Step 0 (measurable choice) and Step 1 (arc length via
    Theorem 1.4 at the threshold ηⁿ) as in the hostile audit; Remark 3.8(2) records the alternative route of the blind reconstruction,
    labelled in the paper as a sketch that is not used.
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
  - F10: Lemma 5.4 assumes Q ≥ 16 (automatic in Theorem 5.8, where Q ≥ 36); Q ≥ 16n² is not used anywhere. Remark 5.10(1) says that
    the proof uses only Q ≥ 36, which follows from ρQ ≥ 4 and ρ ≤ 1/9.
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
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md` (Z1–Z6). "BEYOND" means beyond the verified list; both paper
audits checked these items blind (verdicts in the next section).

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quotes; definitions of C(E,Λ), 𝒵_R, D_R(m), β*; 1 ≤ β* ≤ 2 | from the source |
| §1.1, last paragraph | β < 2 ⟹ log^s(1 + 1/\|f\|) integrable for s < 1/β | BEYOND (elementary) |
| Lemmas 2.1, 2.2, (2.1) | Exceptional subspace (dim ≤ [4R(1−m)/m]; V_F = 0 if m ≥ 4R/(4R+1)); shift step with one t; multiplier identity | Nazarov (l. 3911–4073); verified (hostile Lemma B0; blind L2 L-B0) |
| Thm 3.1, Lemmas 3.2–3.7 | Nazarov's periodic estimate, A″ = 5.3·10⁶, K₁(n) ≤ (333n(n+1))^n; concentration, essential spectrum, approximation on a period, Turán lemma for quasi-polynomials | verified (Z1: constructor B Theorem B, hostile; blind own proof); statement KNOWN |
| Remark 3.3 | N93 l. 3138–3140 correct by Bernstein–Walsh; Green-function computation via s = −i(z−1)/(z+1) | F1 text verified (hostile); the explicit Cayley-map computation BEYOND |
| Remark 3.8 | (1) role of τ ≤ 1; (2) alternative proof via [Na1] Lemma 3.3, labelled "Sketch, not used in this paper"; (3) slips l. 3314, 3323, 3403, 4003 | (3) verified with fixes (hostile); (1), (2) BEYOND |
| Thm 4.1, (4.1) | log C ≤ 2n log(A″n²/(τ_Eμ)) + log(1 + 4(n+1)/μ); 1 + 4(n+1)/μ ≤ 37R/μ² | verified (Z1); PARTLY KNOWN |
| Lemma 4.2, Cor 4.3 | μ(E∖E_t) ≤ Knt; log C ≤ (16R/μ) log(A₁KR³/μ⁵) + log(A₁R/μ²); arcs of length ≥ ℓ | verified (Z2); one arc KNOWN in stronger form; K arcs NEW AFAWCT |
| Remark 4.4 | m ≤ 1 + √(2RN); Mandelbrojt (a) with σ = ½ gives exp(B/μ) on arcs; classical route for K arcs gives RK/μ | hostile literature table |
| Cor 4.5 | Span N: same bound with N for every measurable E (bathtub reduction to ≤ N arcs) | verified (Z2); NEW AFAWCT |
| Remark 4.6 | Comparison with other routes (the bound R²μ⁻² log(R/μ) attributed to the proof of Theorem 3.6); sharp up to the log by Prop 6.2; extremal function: exponent at most 1 if log N(μ) = μ^{−o(1)}, exactly 1 if moreover N(μ) ≥ 8/(9π²e⁴μ²); bounded N(μ) gives log C = O(log 1/μ) | routes from hostile table; last sentence BEYOND, false as first stated, corrected in revision 1 (1-M1, 2-M2) |
| Cor 4.7 | Near-extremizers (span, arcs, τ_E < exp(−cμ^{1−β})), c = 1/(64R); the case of few arcs in (ii) by Cor 4.3 | BEYOND (constructor A5; hostile VALID, not in blind list) |
| Def 5.1, Lemma 5.2 | Periodic Swiss cheese; structure facts (F1), (F2) | verified (part of Z3 assembly) |
| Prop 5.3 | ρ = 1/(n+1): ⋂_{k≤n'}(E′ − kt*) = ∅, τ_{E′} ≤ d_L/(n+1); bounds of §4 ≥ 2n(L−1) log Q, (16R/μ)(L−1) log Q | blind level 1 (Z3 discussion); the explicit lower bounds for the §4 bounds BEYOND (elementary) |
| Lemma 5.4 | μ(E_t) ≥ 0.572μ for lattice shifts t ∈ d_{j+1}ℤ ∩ (0, d_j/(4n)] | verified (hostile; blind L2 L-B6) |
| Lemma 5.5 | Root reflection: \|P(w^K)\| ≤ (2K)^d\|q(w)\|; pointwise recurrence | verified (hostile; blind L2 L-B10) |
| Lemma 5.6, Remark 5.7 | (a) ≤ n frequencies; (b) jump out of a block; counterexample with n + 1 frequencies | verified (blind L2 L-B8 with the fix) |
| Thm 5.8 | ∫_{C_L}\|f\|² ≤ (1 + n(n+1))^L (1 + 8·64^n/μ) ∫_E\|f\|², \|C_L\| ≥ Md₁ − (72/35)d₁ | verified (Z3); the intermediate constant (1 + 8·64^n/μ) as written BEYOND (bookkeeping) |
| Cor 5.9 | log C(E_SC, Λ) ≤ (30R/μ) log(5A₁R³/μ⁵) + log(18A₁R/μ³) for M ≥ 8, L ≤ n, uniformly in Q | verified (Z3); NEW AFAWCT |
| Remark 5.10 | (1) hypotheses used (of Q only Q ≥ 36, which follows from ρQ ≥ 4 and ρ ≤ 1/9); general L adds L log(3n²); (2) existence of parameters (n ≥ 22R); (3) lower bound log C ≥ 2/(3πe³μ) on the family; (4) τ_E → 0 with C bounded | (3) blind level 1; (1), (2), (4) BEYOND |
| Lemma 6.1 | Erdős–Turán: R(S_p) = 1, gaps ≥ p + 1 | classical [ET]; proof written out |
| Prop 6.2 | C(J_p, S_p) ≥ (3π/2)e^{2p}, ℓ_p = 2/(3πe²p); D₁(m) ≥ exp(c₁/m) | verified (Z4); PARTLY KNOWN |
| Prop 6.3 | One infinite B₂ spectrum Λ_∞ with C(J_{p_l}, Λ_∞) ≥ (3π/2)e^{2p_l} | BEYOND (constructor A Lemma 2.4; hostile VALID WITH FIXES, F14; not in blind list) |
| Remark 6.4 | Credits; B₂ vs harmonic-analysis Sidon: Hadamard example (≤ 1 + log_q(N+1) per window, [Na2] l. 53–55 and log^{10}), Rudin's √p bound ⟹ O(log N) per window | F9 sentence (hostile); the O(log N) derivation and the Hadamard count BEYOND |
| Prop 6.5 | ≥ ⌈p/2⌉ eigenvalues ≤ μp4^{1−p} on arcs of length 1/(12πep); dim V ≥ 1/(24πeμ); the bound for dim V for every Λ ⊃ S_p + N, the eigenvalue count for such Λ with R(Λ) < ∞ (T_J − μI Hilbert–Schmidt) | verified (Z5); extension BEYOND: partly false as first stated (for Λ = {0, 1, 2, …}, T_J is a Toeplitz operator without eigenvalues), restricted in revision 1 (1-M2, 2-M1); the threshold ημ sentence BEYOND (trivial) |
| Remarks 6.6, 6.7 | Landau–Widom and interlacing; comparison with the Rademacher companion paper | literature; companion claims checked against `paper/rademacher-exponent/main.tex` |
| Prop 7.1 | (a) (ML1) ⟹ β* = 1; (b) (ML2) ⟹ β* ≤ 1 + α with constant 2^{2+α}/(c(1+α)), A ≥ 1 | verified (Z6) in substance; the new proof of (b) (backward comparison) and its constant BEYOND |
| Remark 7.2 | Local form of (ML1) (relative Zygmund–Remez inequality), equivalence up to constants; Cor 5.9 verifies the bound that (ML1) gives through Prop 7.1(a), on the Swiss-cheese sets of that corollary | hostile ("new as stated, formal"); BEYOND, proved by both paper audits; scope of the last sentence fixed in revision 1 (1-S3) |
| Remark 7.3 | What would not suffice | consequences of Props 5.3, 6.5 |
| §8 | Problems 8.1 (β* < 2), 8.2 (ML1), 8.3 (ML2), 8.4 (random dust, heuristic), 8.5 (β* > 1) | open |

## Statements beyond the verified list (checked blind by both paper audits)
Verdicts of `AUDIT_paper_1.md` (table in its details) and `AUDIT_paper_2.md` (§3.2): items 1–8, 11 and 13 are proved in both audits.
Item 9: (1) is proved; (2) is a sketch, now labelled as such (2-P3). Item 10 was partly false as first stated and item 12 false as first
stated; both are corrected in revision 1 (1-M2, 2-M1 and 1-M1, 2-M2). Items 6 and 13 had wording or scope fixes (Remark 5.10(1) and the
last sentence of Remark 7.2), also made in revision 1.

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
10. Proposition 6.5: the extension to Λ ⊃ S_p + N (revision 1: the bound for dim V for every such Λ, the eigenvalue count when moreover
    R(Λ) < ∞) and the remark on thresholds ημ with η > p4^{1−p}.
11. §1.1: the consequence β < 2 ⟹ integrability of log^s(1 + 1/|f|) for s < 1/β.
12. Remark 4.6, last sentence (revision 1: for span N(μ) with log N(μ) = μ^{−o(1)} the exponent is at most 1, and exactly 1 if moreover
    N(μ) ≥ 8/(9π²e⁴μ²); bounded N(μ) gives log C = O(log 1/μ)).
13. Remark 7.2 (local form of (ML1)).

## References
Thirteen items. No reference was invented; every entry was checked.
- Checked on Crossref (title, authors, journal, volume, issue, pages, year): [Be] Math. USSR-Sb. 28 (1976), no. 3, 389–419,
  doi:10.1070/SM1976v028n03ABEH001659 (Russian original Mat. Sb. 99(141) (1976), no. 3, 433–467); [ET] J. London Math. Soc. 16 (1941), no. 4,
  212–215; [LW] J. Math. Anal. Appl. 77 (1980), no. 2, 469–481; [Mi] Math. USSR-Sb. 27 (1975), no. 4, 481–502 (Russian original Mat. Sb.
  98(140) (1975), no. 4, 538–563); [NNS] St. Petersburg Math. J. 25 (2014), no. 3, 467–494 (arXiv:1301.0529); [Ra] Cambridge Univ. Press,
  1995, doi:10.1017/CBO9780511623776 (Theorem 5.5.7 is the Bernstein–Walsh lemma); [Ru] J. Math. Mech. 9 (1960), no. 2, 203–227,
  doi:10.1512/iumj.1960.9.59013; [Sa] Comm. Math. Phys. 402 (2023), no. 2, 1513–1549 (arXiv:2101.06985).
- Checked on zbMATH: [Na1] Zbl 0822.42001 (title with "of"); [Zy] Ann. Soc. Polon. Math. 21 (1948), 52–69 (Zbl 0032.06301; checked
  again for revision 1, and the identifier is now printed in the bibliography).
- Checked against the archived files: [Na1] `paper.tex` (web.archive.org, 22 March 2023; same text as `data/pdf/arch_paper.tex`) — all
  quotes and line numbers; [Na2] `logp.tex` (web.archive.org, 22 March 2023) — l. 44–52 (Theorem 1, sharpness), l. 53–55 (Hadamard gaps
  satisfy (∗)), l. 187–191 (log^{10} bound).
- [Ma] (Mandelbrojt 1937) is cited as in [Be]. Since revision 1 the bibliography note says only what the abstract of [Be] supports: it
  refers to a theorem of Mandelbrojt on p. 84 of the book (1-C1). Neither the book nor the full text of [Be] was inspected. The quotation
  of Mandelbrojt's theorem in §1.1 is from [Na1]; it marks the misprint [0, ℕ] of the source.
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

## Paper audits
Both audits are of revision 0: `main.tex` md5 b7e697bcd409929077dddd796171a0be, `main.pdf` md5 72d04bd96a03673a2e813dc94bc64e89, 17 pp.
- `AUDIT_paper_1.md`: **PASS WITH FIXES.** Every proof in the verified scope is complete and correct. Required: M1 (Remark 4.6, last
  sentence), M2 (Proposition 6.5, extension clause), S1–S4 (Swiss-cheese hypotheses in the abstract, the §8 summary, Problem 8.5 and
  Remark 7.2, §1.2(4)), C1 (the [Ma] note), P1 (τ ≤ 1 in §1.2(1)).
- `AUDIT_paper_2.md`: **PASS WITH FIXES.** No gap in any proof. Required: M1 (Proposition 6.5, extension clause), M2 (Remark 4.6, last
  sentence), S1–S3 (Swiss-cheese hypotheses in the abstract, §1.2(4), Problem 8.5 and the §8 summary), P1 (τ ≤ 1 in §1.2(1)), P2 (§1.2(5):
  range of m and the arc length μ = 1/(12πep)), P3 (Remark 3.8(2) labelled as a sketch).
- Revision 1 (md5 values above, 18 pp.) applies every required item of both audits, with the auditors' replacement texts merged where both
  address the same passage, and the optional items that do not change content. `REVISIONS.md` lists each change with its audit and item
  id, and the optional items not taken.

## Status
Revision 1 complete: 18 pp., clean build.
**FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on main.tex md5 60eaa1b0…, main.pdf md5 a8f26972…, 18 pp.).
Credit as recorded in `targets/zygmund-exponent/AUDIT.md`: the K-arc and bounded-span bounds and the Swiss-cheese theorem new as far as we can tell; Nazarov's
periodic estimate credited to N93; the arc case known (Mandelbrojt, Belov–Mikheev); β* < 2 open (N133 PARTIAL). Marked final 2026-12-07 23:38 PT.

## Version 1.1 (2026-12-21 23:12 PT; the exponent for Rademacher Fourier series)

**Version 1.1 (one note, one reference).** §1.4 now says that the optimal power for Rademacher Fourier series is 2 and is attained (sheet N080). No theorem, proof or number changed. Exact old and new text: `REVISIONS.md`, section "Version 1.1".
`main.tex` md5 `d7d25f36a3fd1330b5278c2a12a3efaf`, `main.pdf` md5 `51dde0ad4428ee41ed3d20b603d604c5`, 18 pages; clean log. The paper stays FINAL.
