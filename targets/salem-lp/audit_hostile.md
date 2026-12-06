# salem-lp — hostile audit with literature duty (W001-Q4)

Role: hostile auditor (with literature check). Date 2026-12-06.
Version audited: `constructor_A.md` (first pass, 2026-12-06: §0–§8; Lemmas 2.1, 2.2, 3.1, 3.2, 7.1, 7.2, 7.3; Propositions 3, 6;
Corollary 3.3; Theorems 1, 2, 4, 5) and the claims ledger C1–C6 of `NOTE.md` (same date). No other role's file was used.
Scratch, sources and scripts: `/tmp/salem_audit/` (outside the repository; numerics are evidence only, summarized in §4).
Conventions as in `constructor_A.md`: T = R/2πZ, arcs J, |J| = length; quotes from Bonami–Révész use T = R/Z, e(t) = e^{2πit}.

## 0. Verdicts

- **W001-Q4 as posed: SOLVED IN THE LITERATURE (negative answer).** A. Bonami and Sz. Gy. Révész, "Integral concentration of
  idempotent trigonometric polynomials with gaps", Amer. J. Math. 131 (2009), no. 4, 1065–1108, DOI 10.1353/ajm.0.0065;
  arXiv:0707.3023 (v1 2007-07-20; v2 2008-10-16 = accepted version). Theorem 7, Propositions 9 and 10, Remark 15 (arXiv v2
  numbering); for 0 < p < 2 the complete proof is Proposition 10 (gap-peaking at 1/2) via Proposition 16, Lemma 17, Proposition 19.
  For every 0 < p < 2 (indeed every p ∉ 2N at 1/2, every p ≠ 2 at 0), every arc length δ > 0, every N and every c < 1 there is an
  idempotent f with gaps > N and ∫_J|f|^p ≥ c∫_T|f|^p on an arc J of length δ. Every reading of the question fails (§1.3).
- Theorems 1, 2, Proposition 3, Lemmas 2.1, 2.2, 3.1, 3.2, Corollary 3.3: **VALID; KNOWN** (Bonami–Révész 2009; the witness
  f_{r,N} is literally the function t(x) of Ash 2010, §5).
- **(N1) = Theorem 4: VALID WITH FIXES (F1–F3, all minor); KNOWN IN SUBSTANCE.** Not stated in any source we found, but it is an
  immediate corollary of the known witness: spec f_{r,N} already lies in NZ + {0,…,r} with one point per residue row (displayed in
  Ash 2010, §5), and filling the empty rows with coefficient τ → 0 gives Theorem 4, with r as in Theorem 1 (§3, Observation B(a)). The
  consecutive-gap form even holds with all gaps in {M, M+1} (Observation B(b)). Scope correction: r must grow as δ → 0 —
  for fixed r the inequality is TRUE: ∫_J|f|^p ≤ 2^{p+1} r(|J| + 2π/N) ∫_T|f|^p (Observation A, new elementary bound, needs its own
  audit). Remark 6.1 and NOTE C4 ("bounded perturbation … do not rescue Q") must be rephrased.
- **(N2) = Proposition 6 + Theorem 5 (with Lemmas 7.1–7.3): VALID** (cosmetic fixes F5, F6: α_1 ≈ 6.5·10⁻⁴, not ≈ 7·10⁻⁴);
  **NEW AS FAR AS WE CAN TELL.** Caveat on weight: the lower bound is a three-line Hölder + local-L² + Cauchy–Schwarz argument
  (folklore level); the upper bound is a randomized refinement of the Bonami–Révész Riesz product. The open exponent question
  (Remark 7.4(2), OPEN-1) is the only genuinely interesting remainder.
- **Coordinator action:** change the openness block of W001-Q4 in `catalog/openness/W001_unsolved_page.md` from STILL OPEN to SOLVED,
  with the citation above; its line "No work on local L^p versions with p<2 for separated spectra was found" is incorrect.

## 1. Literature

### 1.1 Sources obtained
- Bonami–Révész (BR), arXiv:0707.3023 v1 and v2 LaTeX sources (v2 source file name `bonamireveszAJM081016.tex`, i.e. the version
  accepted by the journal). Journal metadata confirmed by Crossref and OpenAlex: Amer. J. Math. 131(4), 1065–1108 (Aug 2009).
  The journal's full-text page was behind an access check and the open-archive (HAL) record holds only v1, so the **published
  numbering was not verified**; numbering below is arXiv v2. In v1 the same items are Theorem 7, Propositions 9, 10, Remark 13
  (Zygmund remark), Proposition 14 (= v2 Prop. 16), Lemma 15 (= v2 Lemma 17), Proposition 17 (= v2 Prop. 19).
- Companion papers: BR, "Failure of Wiener's property for positive definite periodic functions", C. R. Math. Acad. Sci. Paris
  346 (2008), no. 1–2, 39–44, DOI 10.1016/j.crma.2007.11.013, arXiv:0711.0676; BR, "Concentration of the integral norm of
  idempotents", in *Recent Developments in Fractals and Related Fields*, Appl. Numer. Harmon. Anal. (2010), 107–129,
  DOI 10.1007/978-0-8176-4888-6_8, arXiv:0811.4576.
- Survey: J. M. Ash, "How to concentrate idempotents", Real Anal. Exchange 35 (2009/2010), no. 1, 1–20,
  DOI 10.14321/realanalexch.35.1.0001.
- Sz. Gy. Révész, *Extremal problems for positive definite functions and polynomials*, dissertation for the Doctor of the Academy
  degree, Hungarian Academy of Sciences, Budapest, 2009, Chapter 3 (joint work with Bonami), §3.15 "Counterexamples in the
  problems of Wiener and Zygmund".
- Seminar abstract: A. Bonami, Sz. Gy. Révész, "Concentration of the integral of idempotent exponential polynomials", Fourier
  analysis seminar, Univ. of Crete, 17 Oct 2007: "(ii) for all 0 < p < 2, concentration can be derived even for idempotent
  polynomials having arbitrarily large gaps".

### 1.2 What BR state (quotes, arXiv v2)
- Gap condition (§1): f(x) = Σ_{k=1}^K a_k e(n_k x) "has gaps larger than N if it satisfies the gap condition n_{k+1} − n_k > N
  (k = 1, …, K−1)". Idempotents: P = {Σ_{h∈H} e_h : H ⊂ N, #H < ∞}.
- Definition 1: "p-concentration at a if there exists a constant c > 0 so that for any symmetric open set E that contains a, one
  can find an idempotent f ∈ P with ∫_E|f|^p ≥ c∫_T|f|^p". Definition 6: "p-concentration with gap … at a if for all N > 0 the
  p-concentrating polynomial … can be chosen with gap larger than N. … If, moreover, the constant c can be taken arbitrarily close
  to 1, we say that there is full p-concentration with gap". (Symmetric sets because |f| is even for idempotents, Remark 3.)
- Theorem 7: "For all 0 < p < ∞ we have p-concentration. Moreover, if p is not an even integer, then we have full concentration,
  i.e. c_p = 1. […] Moreover, unless p = 2, we have concentration with gap at the same level of concentration. On the other hand
  for p = 2 requiring arbitrarily large gaps would decrease the level of concentration to 0."
- Proposition 9: "For all p > 0, except for p = 2, one has full p-concentration with gap at 0. For p = 2, positive concentration
  with arbitrarily large gaps is possible at neither points a ∈ T."
- Proposition 10: "Full p-concentration with gap at 1/2 holds whenever p > 0 is not an even integer. On the other hand, for
  p = 2k ∈ 2N, c_{2k}(1/2) = 1/2."
- Text after Proposition 9: Zygmund's remark (Trig. Series, Ch. V §9, p. 380) "Nothing seems to be known about possible
  extensions to classes L^p, p ≠ 2" is quoted, followed by "But now we find that an Ingham type inequality is characteristic to
  the Hilbertian case, and for no p ≠ 2 one can have similar inequalities, not even when restricting to idempotent polynomials."
- Remark 15 (§2), after proving the L² obstruction and the reverse L² inequality ∫_E|f|²/∫_T|f|² ≥ |E|/(2+ε) for large gaps:
  "These type of estimates are known as Ingham type inequalities […]. The fact that one can have full p-concentration with gap
  at 0 may be interpreted as the impossibility of an Ingham type inequality for p ≠ 2. This settles to the negative a problem
  posed by Zygmund, see Notes to Chapter V §9, page 380 in [Z]."
- Proofs (§3). Proposition 16: if a bivariate idempotent f(x,y) = Σ_k e(n_k x + m_k y) (m_k strictly increasing) has marginal
  F(x) = ∫_0^1|f(x,y)|^p dy with a strict maximum at a ∈ {0, 1/2}, there is full p-concentration with gap at a; proof with the
  Riesz product g_{R,J}(x) = Π_{j=1}^J f(x, R^j x), J large first, then R → ∞, using Lemma 17 (equidistribution along
  (x, n_1x, n_1n_2x, …), Riemann–Lebesgue). Proposition 19: for f = 1 + e(y) + e(x+2y), F_p has a unique strict maximum at 0 for
  p > 2 and a strict maximum at 1/2 for p < 2 (explicit x-derivative; re-checked in this audit). Hence:
  - p < 2, point 1/2 (Prop. 10, p < 2 part): Prop. 16 + Lemma 17 + Prop. 19 — **complete proof**. This is exactly
    constructor A's Theorem 1 for p < 2 (arc at π = 1/2 in R/Z), with the same factor and the same product.
  - p < 2, point 0 (Prop. 9, p < 2 part): uses h(x,y) = (1 + e(y))(1 + e(x)e(3y)); the strict maximum at 0 is only asserted
    ("straightforward", via Mockenhaupt–Schlag's computations). Not needed for W001-Q4.
  - p > 2, point 0 (Prop. 9): Prop. 19 — complete (= constructor's Theorem 1 for p > 2).

### 1.3 Quantifier-by-quantifier comparison with problem 4
Verbatim (`data/pdf/W001/unsolvedbody_plain.txt`, lines 25–27): "Let 0<p<2. Let f be a function on the unit circumference T whose
spectrum is sparce in the sense that the difference between any two its elements is greater than some very large number N. Is it
true that the integral of |f|^{p} over any sufficiently small arc is much smaller than the integral over the entire circumference?"
Catalogue reading Q: for fixed 0 < p < 2, ∀ε ∃δ, N_0 ∀N ≥ N_0 ∀f (spectrum pairwise > N apart) ∀J (|J| ≤ δ): ∫_J|f|^p ≤ ε∫_T|f|^p.
1. Exponent: Prop. 10 covers every p ∉ 2N, in particular every 0 < p < 2. ✓
2. Spectral condition: for a finite increasing sequence, "n_{k+1} − n_k > N" is the same as "all pairwise differences > N". ✓
3. Class: BR's f are idempotents with nonnegative frequencies — a subclass of Nazarov's functions, so a counterexample for BR is a
   counterexample for Q (also inside H^p, and a polynomial counterexample suffices for any L^p reading). ✓
4. Sets: E = (1/2 − δ', 1/2 + δ') is symmetric mod 1, open, contains 1/2, and is an arc (length 2δ' in R/Z, 4πδ' in R/2πZ). Arcs
   elsewhere: f(x − x_0) has the same spectrum (coefficients times unimodular constants; idempotency is lost, Nazarov does not
   require it). ✓
5. Conclusion: Nazarov asks "much smaller"; BR give ∫_E|f|^p ≥ c∫_T|f|^p with c arbitrarily close to 1 — the strongest negation. ✓
6. Order of quantifiers and limits: BR's f is produced for every c < 1, every δ' > 0 and every N. So Φ_p(δ, N) = 1 for all
   δ ∈ (0, 2π), N ≥ 1, 0 < p < 2 (notation of NOTE §2). Q fails for lim_{δ→0} lim_{N→∞}, for lim_{N→∞} lim_{δ→0}, along every
   coupling δ = δ(N) > 0 (arcs at the gap scale K/N, or much shorter), and for arcs of any fixed length < 2π. ✓
7. Lower-bound ("Salem direction", Q⁻): the complementary arc (length 2π − δ) carries ≤ (1 − c)∫_T|f|^p, so no inequality
   ∫_J|f|^p ≥ c(|J|)∫_T|f|^p survives either; Remark 15 itself presents the L² lower bound and declares Ingham-type inequalities
   impossible for p ≠ 2. ✓
Conclusion: **W001-Q4 is SOLVED IN THE LITERATURE, negatively, in the strongest form, by Bonami–Révész (preprint July 2007,
Amer. J. Math. 2009), Theorem 7 / Propositions 9–10 / Remark 15; for 0 < p < 2 the self-contained route is Prop. 10 via Props.
16, 19 and Lemma 17.**

### 1.4 History and attribution
- BR's acknowledgement: "The authors thank Terence Tao, who suggested the construction of peaking functions through bivariate
  idempotents and Riesz products [Tao]", with [Tao] = T. Tao, "Integral norms concentration under gap condition", e-mail letter to
  Sz. Révész, June 17, 2006 (also credited in the preface of Révész's dissertation).
- Nazarov's page: the web-archive captures 2006-09-02, 2008-08-28 and 2010-06-16 are byte-identical (NOTE §1). The problem was thus
  posted by September 2006 at the latest, i.e. around the time of Tao's letter (June 2006) and before the BR preprint (July 2007);
  the page was not updated afterwards. The STILL OPEN classification came from the page itself and from searches that missed BR; it is not
  evidence of openness. No later statement by Nazarov on problem 4 was found. (Ash's survey records that Nazarov suggested ideas
  used for the measurable-set case of Anderson–Ash–Jones–Rider–Saffari, Ann. Inst. Fourier 57 (2007) 1377–1404, so the question
  sits in the idempotent-concentration circle of that time.)
- Earlier partial answers to Zygmund's question, p > 2 only: P. Erdős, A. Rényi, "On a problem of A. Zygmund" (p > 2, p ∉ 2N,
  probabilistic) and P. Turán, "On a certain problem in the theory of power series with gaps" (p > 6, explicit), both in
  *Studies in Mathematical Analysis and Related Topics*, Stanford Univ. Press, 1962, pp. 110–116 and 404–409. Cited in BR Remark 13
  and, as the previous state of Zygmund's question, in Révész's dissertation (Ch. 3, introduction).
- Ash 2010, §5, writes out constructor A's witness exactly: t(x) = Π_{j=1}^{J} [e(0) + e(R^j x) + e((2R^j + 1)x)], "an idempotent
  with gap size at least R provided R > max{J, 3}", with the frequency decomposition α_1 + … + α_J = Σ_j δ_j + Σ_j β_j R^j
  (β_j ∈ {0,1,2}, δ_j ∈ {0,1}), and proves L¹ concentration at 1/2 through F(x) = ∫_T|1 + e(y) + e(2y + x)|dy.

### 1.5 Do BR or later works contain (N1) or (N2)?
- Checked: BR v1, v2; the two companion papers; Ash's survey; Révész's dissertation Ch. 3; the seminar abstract; the 12 works
  citing BR 2009 listed by OpenAlex (a second citation index returned the same set): Bonami–Révész CRAS 2008 and ANHA 2010;
  Ash RAE 2010; Krenedits (J. Math. Anal. Appl. 2011; J. Contemp. Math. Anal. 2013; arXiv:1207.6453) — Hardy–Littlewood majorant
  problem; Borodin–Konyagin (Anal. Math. 2018) — exponential sums with positive integer coefficients; Hernández–Nielsen–Šikić–Soria
  (J. Approx. Theory 2013) — democratic systems of translates; El Abdalaoui (arXiv:2504.21499, 2025) — L^α-flatness of
  Erdős–Littlewood polynomials; Ben-Simon (arXiv:2610.19197, 2026) — unrelated; Révész–Böröczky–Matolcsi research report (2009) and
  a Hungarian Academy annual report (2010). Also: Jaming–Saba survey "From Ingham to Nazarov's inequality" (arXiv:2311.17714) and
  Jaming–Kellay–Saba–Wang (arXiv:2409.07093): L¹ lower bounds on arbitrarily short intervals when λ_{k+1} − λ_k → ∞, normalized by
  coefficient sums (A Σ_{k≤N}|a_k|/(1+k) ≤ (1/T)∫_{−T/2}^{T/2}|Σ a_k e^{2πiλ_k t}|dt); neither cites BR, neither concerns ratios
  ∫_J/∫_T; no conflict with BR. An online research wiki's source note on BR (updated Sep 2026, written for an Erdős problem on
  Littlewood polynomials) summarizes BR and stresses that their constructions give no quantitative control of the degree; nothing
  on near-arithmetic spectra or term counts.
- (N1): no source states a result for spectra {jN + ξ_j}, 0 ≤ ξ_j ≤ r, or for consecutive gaps in a bounded window. But Ash §5
  displays the residue structure of the witness (frequency = Σ_j δ_j + R·Σ_j β_j R^{j−1}, Σ_j δ_j ∈ {0,…,J}, one frequency per
  row), and Theorem 4 follows by filling (§3 B(a)). **Verdict: KNOWN IN SUBSTANCE (immediate corollary; no novelty credit).**
- (N2): BR only remark, after Prop. 9, "For a given concentration, our examples will be obtained using idempotents of much higher
  degree" (than the Dirichlet kernel). No bound in terms of the number of terms m, or of the degree, appears in any checked source.
  **Verdict: NEW AS FAR AS WE CAN TELL** (with the caveat in §0 on its weight).

### 1.6 Searches done (2026-12-06)
- Crossref (DOIs above) and OpenAlex (BR record; works citing BR: 12, listed in §1.5); second citation index: same set.
- arXiv API, abstract searches (total hits): abs:Ingham AND abs:gaps → 6 (Komornik–Loreti discrete Ingham inequalities;
  Komornik–Lai–Loreti lattices; arXiv:2409.07093; 3 unrelated); abs:"Salem inequality" → 0; abs:idempotent AND abs:concentration →
  18 (BR ×3, Anderson–Ash–Jones–Rider–Saffari arXiv:0705.0636, Krenedits arXiv:1006.0409, rest unrelated); abs:"majorant problem" → 999 (keyword
  noise; relevant: Mockenhaupt–Schlag math/0207226, Green–Ruzsa math/0303244, Krenedits 1006.0409, 1203.2378, 1207.6453 — none on
  gaps or arcs); au:Revesz AND abs:idempotents → 3 (the BR papers); abs:lacunary AND abs:concentration AND abs:trigonometric → 0;
  abs:"Ingham type" AND abs:inequality → 6 (control theory, p = 2); abs:Zygmund AND abs:Ingham → 0.
- Web: "Ingham inequality L^p p<2 large gaps concentration small arc" → BR, Jaming et al. (2), Révész seminar abstract;
  "Nazarov unsolved problems 'Salem inequality in L^p'" → Jaming–Saba survey, the 2010 Q&A thread "Salem Inequality" (question
  28295; p = 2 only; identifies the inequality as Zygmund, Trig. Series I, Ch. V, Thm 9.1, and its use in Nazarov's paper on local
  estimates for exponential polynomials); "Bonami Révész … follow-up near arithmetic progression number of terms" → BR (journal and
  arXiv), the wiki source note above, Révész's dissertation. Nothing newer on W001-Q4.

## 2. Line-by-line audit of `constructor_A.md`

### 2.1 §2: Lemma 2.1, Lemma 2.2, Proposition 3 — VALID
- Lemma 2.1: with i* the top differing index, |Σ_{i<i*}(η_i − η'_i)N^i| ≤ D(N^{i*} − N)/(N − 1) < N^{i*}/4 needs N − 1 ≥ 4D ✓;
  |ξ − ξ'| ≤ X ≤ N/4 ✓; (3/4)N^{i*} − N/4 ≥ N/2 ✓ (strict). Gives |λ − λ'| > N/2, consistent with "(N/2 − 1)-separated" in the
  strict convention (§0 says "(N/2)-separated" — harmless, F7).
- Lemma 2.2: |K_N| ≥ N^{i*}(1 − k̄/(N−1)) − k̄ → ∞ ✓; |∫_J e^{iKx}dx| ≤ 2/|K| ✓; density step with 2πε + 2πε ✓ (|J| ≤ 2π).
  This is BR Lemma 17 restricted to n_1 = … = n_J = N.
- Proposition 3: |P|^p continuous for p > 0 ✓; φ_P continuous ✓; limit for every arc ✓. Remark 2.3 (p = 2: φ_P ≡ Σ|c_η|²) ✓.

### 2.2 §3: Lemma 3.1, Lemma 3.2, Corollary 3.3 — VALID
- Lemma 3.1: e^{−i(y+x/2)}g = 2cos w + e^{−ix/2} ✓, |g|² = 1 + 4cos²w + 4cos(x/2)cos w ✓ (numerically: max error 7·10⁻¹⁵).
  φ_g(x) = h_p(cos(x/2)) is well defined on R/2πZ because h_p is even ✓.
- Lemma 3.2: u_c(w) ≥ 1 − c² > 0 on (−1,1); strict concavity of t^{p/2} composed with a non-constant affine map for cos w ≠ 0 ✓;
  extension of strictness to [−1,1] ✓; h_p(0) > h_p(c) and strict decrease on [0,1] via c = s c' + (1−s)(−c'), s ∈ [1/2,1) ✓;
  p > 2 mirror ✓; h_2 ≡ 3 ✓. Independent check of BR Prop. 19's derivative argument also done (same conclusion).
- Corollary 3.3 ✓. Values: h_1(0) = 1.677609972 (recomputed), h_1(1) = 1/3 + 2√3/π (closed form re-derived:
  (1/2π)∫|1 + 2cos w|dw = (2π/3 + 4√3)/2π) ✓.

### 2.3 §4: Theorems 1, 2 — VALID (KNOWN)
- Step 1: expansion of Π g(x, y_i) with ξ(η) = #{i : η_i = 2}, D = 2, X = r, threshold N ≥ max(9, 4r) ✓.
- Step 2: φ_{P_r} = φ_g^r (Fubini) ✓. Step 3: M' < M − κ = (M + M')/2, ratio ≤ (2π/ℓ)(M'/(M − κ))^r → 0 ✓.
- Step 4: r first, then N ≥ max(9, 4r, 2N_0 + 2) with finite-N ratio ≤ η ✓; gaps ≥ N/2 ≥ N_0 + 1 ✓; endpoints null ✓.
  Φ_p(δ, N_0) = 1 follows ✓.
- Remarks 4.1(1)–(4) ✓ (4.1(2): ‖f‖_2² = 2π·3^r, M_p < 3^{p/2} by strict Hölder ✓).
- Citation precision (F4): for p < 2 (arc at π) the matching BR statement is **Proposition 10** (gap-peaking at 1/2, via Prop. 19),
  not Proposition 9 (gap-peaking at 0, whose p < 2 case BR obtain from a different factor and only sketch). `constructor_A.md` §0
  and `NOTE.md` (header, §3, C1) should cite "Theorem 7, Propositions 9–10 (Prop. 10 for p < 2), Remark 15", plus Ash 2010 §5 for
  the identical witness and Tao's 2006 letter for the construction.

### 2.4 §6: Theorem 4 (N1) — VALID WITH FIXES
- Step 1: n_B injective for B ≥ 3 (digits {0,1,2}) ✓; Y = 2(B^r − 1)/(B − 1) ✓.
- Step 2: for |k_i| ≤ d and B ≥ d + 2, Σ k_i B^{i−1} = 0 forces k = 0 (|Σ| ≥ B^{i*−1} − d(B^{i*−1} − 1)/(B − 1) > 0) ✓; hence the
  y-average along (y, By, …, B^{r−1}y) of a trigonometric polynomial of y-degree ≤ d equals its T^r-average ✓;
  sup_x|φ_{Q_B} − φ_g^r| ≤ 2ε ✓.
- Step 3: p ≤ 1: ||a+b|^p − |a|^p| ≤ |b|^p ✓; p > 1: Minkowski in L^p(dy/2π), both p-th roots ≤ K = 3^r + τ(Y+1), mean value
  theorem ✓. Coefficients c_j ∈ {1, τ}, all nonzero, so spec f = {jN + ξ_j : 0 ≤ j ≤ Y} ✓.
- Step 4: Proposition 3 with one fast variable (graph spectrum over y) ✓; consecutive gaps N + ξ_{j+1} − ξ_j ∈ [N − r, N + r] ✓;
  frequencies ordered by rows since N > r ✓.
- Step 5: ∫_{J'}Φ ≤ (η/4 + η/8)∫φ_g^r, ∫_TΦ ≥ (1 − η/8)∫φ_g^r, (3η/8)/(1 − η/8) < η/2 for η < 2 ✓; N ≥ N_0 + r + 1 gives
  gaps > N_0 ✓. Order of choices (r, then ε, then B ≥ max(3, d(ε) + 2), then τ, then N) is consistent ✓.
- Numerics of `code_A/check_near_ap.py` consistent with the claims (re-read).
- **F1 (cosmetic).** State in Theorem 4 that N ≥ N_0 + r + 1, so that all gaps exceed N_0 (now only in the proof).
- **F2 (scope; must fix).** §0 ("a bounded perturbation of an arithmetic progression"), Remark 6.1 ("… do not rescue Q. Any
  positive statement must use more arithmetic structure (e.g. Hadamard lacunarity …)"), §8 and NOTE C4/§4(c) overstate the result.
  r = r(p, δ, η) must tend to ∞ as δ → 0: by Observation A (§3), for spectra in {0,…,r} + NZ with r fixed,
  ∫_J|f|^p ≤ 2^{p+1}r(|J| + 2π/N)∫_T|f|^p for every p > 0, so **Q holds inside that class**, and Theorem 4 forces
  r ≥ (1 − η)/(2^{p+1}(δ + 2π/N)). The sentence about Hadamard lacunarity being needed for positive statements is false as stated.
- **F3 (novelty tag).** Theorem 4 is an immediate corollary of Theorem 1 (equivalently of the BR/Ash witness) by filling empty rows
  with coefficient τ → 0 (Observation B(a)); the base-B encoding of Steps 1–2 is correct but unnecessary. Retag "possibly new" as
  "known in substance (corollary of BR)". Optional strengthening for the consecutive-gap reading: Observation B(b).

### 2.5 §7: Lemma 7.1, Proposition 6, Lemma 7.2, Lemma 7.3, Theorem 5 (N2) — VALID
- Lemma 7.1: ψ̂(ξ) = (2π/γ)(1 − |ξ|/γ)_+ ✓; ∫ψ(x − x_0)|f|² = (2π/γ)Σ|c_k|² (off-diagonal terms vanish since |λ_k − λ_l| ≥ γ) ✓;
  ψ ≥ 4/π² on |x| ≤ π/γ ✓; covering by ⌈ℓγ/2π⌉ ≤ ℓγ/2π + 1 intervals ✓.
- Proposition 6: Hölder (2/p, 2/(2−p)) ✓; Lemma 7.1 with γ = N (gaps > N) ✓; ‖f‖_∞ ≤ √m σ and |f|² ≤ ‖f‖_∞^{2−p}|f|^p give
  ∫_T|f|^p ≥ 2π m^{−(2−p)/2}σ^p ✓; the stated constant (1/2π)(π/2)^p|J|^{1−p/2}(|J| + 2π/N)^{p/2}m^{(2−p)/2} is exactly what the two
  steps give ✓; δ_p(m) ≥ π(2/π)^p m^{−(2−p)/2} ✓. Numerically the bound holds with ratio/bound ≤ 0.46 (§4).
- Lemma 7.2: p < 2: u_c ≥ 3/4 for |c| ≤ 1/2, h_p ∈ C², h_p'(0) = 0, G(t) = h_p(sin(t/2))/M ≥ 1 − (b_0/4M)t² for |t| ≤ π/3 ✓;
  p > 2: u_c ≤ 9, h_p ∈ C¹, 1 − cos(t/2) ≤ t²/8 ✓.
- Lemma 7.3: n' − n ≥ d_0 for n < n' in E ✓; d_0 ≥ 2 ⇒ |E| ≤ ⌈L/2⌉ ✓; d_0 = 1 ⇒ |E| ≤ (Lu/2π + 2)(1/u + 1) ≤ L/π + 2L/A + 2 ≤
  0.419L + 2 ≤ L/2 for L ≥ 25 ✓; averaging ✓; 1 − κ(1/2 − 1/L) ≤ 1 − κ/4 for L ≥ 4 ✓. Brute force (§4): max |E| = ⌈L/2⌉, attained
  near u = π, for 13 values of L in [48, 1000].
- Theorem 5: P_s = g(L_s(x − x_*) + x_*, y) ✓ (coefficient e^{i(1−L_s)x_*}); graph spectrum, 3^S terms, X ≤ 2LS ✓;
  φ_P = M^S Π(x − x_*) ✓. (i) |u| ≤ min(t_0, (bS)^{−1/2})/(2L) ⇒ Π ≥ (1 − 1/S)^S ≥ 1/4 (S ≥ 2) ✓; peak mass ≥ c_0/(L√S) ✓; peak
  region inside |u| ≤ A/L since t_0 ≤ π ✓. (ii) independence, Lemma 7.3, Tonelli, Markov ✓; ρ'^S ≤ L^{−2} from L = ⌊ρ'^{−S/2}⌋ ✓.
  (iii) tail/peak ≤ 4π√S/(c_0L) → 0 ✓; |J| = 40/L ≤ 80ρ'^{S/2} = 80m^{−α_p} once L ≥ ρ'^{−S/2}/2 ✓; Φ_p^∞ ≥ limit ratio
  (sup over N-separated f, N → ∞) ✓; extension to all m by monotonicity of δ_p(m), and δ_p(m) ≤ π trivially (f = 1) ✓.
- **F5 (cosmetic).** κ = 1 − G(1/2) = 5.69·10⁻³ and α_1 = 6.48·10⁻⁴ for p = 1 (recomputed: G(1/2) = 0.994310, ρ' = 0.998578);
  write α_1 ≈ 6.5·10⁻⁴ (Remark 7.4(1), NOTE C5), not ≈ 7·10⁻⁴. Other exponents: α_{0.25} ≈ 2.8·10⁻⁴, α_{0.5} ≈ 4.8·10⁻⁴,
  α_{1.5} ≈ 4.9·10⁻⁴, α_{1.9} ≈ 1.2·10⁻⁴.
- **F6 (cosmetic).** For x_* = π the coefficients are (−1)^{1−L_s}, so f_N is an idempotent only if all L_s are odd. Irrelevant for
  W001-Q4 (general f), but Theorem 5 should not be quoted as an idempotent statement.
- Remark 7.4(1) heuristics are labelled as such ✓. Remark 7.4(2)/§8 "missing lemma" formulation is consistent with Prop. 6 ✓.

## 3. Auditor's observations (proofs given; they need their own audit)

**Observation A (fixed residue width: the inequality holds).** Let r ≥ 1 and N ≥ 4πr be integers and f a trigonometric polynomial
with spec f ⊂ {0, 1, …, r} + NZ. Then for every arc J ⊂ T and every p > 0,

  ∫_J |f|^p ≤ 2^{p+1} r (|J| + 2π/N) ∫_T |f|^p.

*Proof.* Since N > r, f(x) = Σ_{ξ=0}^{r} e^{iξx} F_ξ(Nx) with trigonometric polynomials F_ξ. Fix x ∈ [0, 2π/N) and put
t_k = x + 2πk/N (0 ≤ k < N). Then F_ξ(N t_k) = F_ξ(Nx), so f(t_k) = P(t_k) with P(t) = Σ_ξ F_ξ(Nx) e^{iξt}, a trigonometric
polynomial of degree ≤ r. Let |P(t*)| = ‖P‖_∞. By Bernstein's inequality |P'| ≤ r‖P‖_∞, so |P| ≥ ‖P‖_∞/2 on
[t* − 1/(2r), t* + 1/(2r)]; this interval of length 1/r < 2π contains at least ⌊N/(2πr)⌋ ≥ N/(4πr) of the t_k (N ≥ 4πr). Hence
Σ_k |f(t_k)|^p ≥ (N/4πr) 2^{−p} ‖P‖_∞^p, while Σ_{t_k∈J} |f(t_k)|^p ≤ (N|J|/2π + 1)‖P‖_∞^p. Therefore
Σ_{t_k∈J}|f(t_k)|^p ≤ 2^{p+1} r (|J| + 2π/N) Σ_k |f(t_k)|^p for every x, and integrating over x ∈ [0, 2π/N) gives the claim. ∎
Consequences: (i) for each fixed r, sup{∫_J|f|^p/∫_T|f|^p : |J| ≤ δ} ≤ 2^{p+1} r(δ + 2π/N) → 0 as δ → 0 and N → ∞, for every p > 0;
(ii) Theorem 4 needs r ≥ (1 − η)/(2^{p+1}(δ + 2π/N)); (iii) the order r|J| is sharp up to constants depending on p:
f(x) = P(x)G(Nx) lies in the class, its ratio tends (N → ∞) to ∫_J|P|^p/∫_T|P|^p, which is ≥ c_p for |J| = 1/r when P is a
Dirichlet-kernel power (Σ_{j≤⌊r/k⌋} e^{ijx})^k with kp > 1. Numerically (§4) the bound holds with ratio/bound ≤ 0.07.

**Observation B (filling).** (a) *Residue form from the known witness.* spec f_{r,N} = {N m(η) + ξ(η)} with m(η) = Σ_i η_i N^{i−1}
(injective, N ≥ 3) and ξ(η) = #{i : η_i = 2} ∈ {0,…,r}. Put Y = 2(N^r − 1)/(N − 1) and
f_τ = f_{r,N} + τ Σ_{j ∈ [0,Y] ∖ m({0,1,2}^r)} e^{ijNx}. Then spec f_τ = {jN + ξ_j : 0 ≤ j ≤ Y}, ξ_j ∈ {0,…,r}, consecutive gaps in
[N − r, N + r], and f_τ → f_{r,N} uniformly as τ → 0 (r, N fixed), so ∫_J|f_τ|^p → ∫_J|f_{r,N}|^p for every arc. With r, N chosen
as in Theorem 1 (for η/2) and then τ small, this is Theorem 4, with r of the same kind (any r with ∫_{J'_δ}φ_g^r small).
(b) *Consecutive gaps in {M, M+1}.* Every integer ≥ M² − M is a nonnegative combination of M and M + 1 (Frobenius number
M² − M − 1). Take f from Theorem 1 (or BR) with all gaps ≥ M² − M, insert frequencies between consecutive ones with steps M or
M + 1, give them coefficient τ, and let τ → 0. So for every p ≠ 2, δ, η and M there is f whose consecutive spectral gaps all lie in
{M, M + 1} with ∫_{J_δ}|f|^p ≥ (1 − η)∫_T|f|^p. Window width 1 is optimal: width 0 means spec ⊂ a + MZ, |f| is 2π/M-periodic and
the ratio is ≤ |J|/2π + 1/M. (These spectra are not of residue form with bounded r, consistent with Observation A.)

**Observation C (sketch: r of order δ^{−1} log(1/δ) suffices).** In Theorem 5 the x-frequencies are Σ_{s:η_s=2} L_s ∈ [0, 2LS], so
spec f_N ⊂ {0,…,2LS} + NZ with one point per row; filling as in B(a) gives residue-form examples with r = 2LS on arcs of length
δ = 40/L, S ≍ log L/log(1/ρ'). With Observation A: c_p δ^{−1} ≤ r_min(δ) ≤ C_p δ^{−1} log(1/δ) (C_p enormous; intermediate δ by
monotonicity of r_min in δ).

## 4. Numerical checks (evidence only; scripts in `/tmp/salem_audit/num/`, two threads)
- `checks1.py` (mpmath): Lemma 3.1 identity, max error 7.1·10⁻¹⁵; h_1(0) = 1.677609972; G(1/2) = 0.99431037 ⇒ κ = 0.00569,
  ρ' = 0.99857759, α_1 = 6.478·10⁻⁴; h_1 strictly decreasing on a grid of [0,1].
- `lemma73.py`: for L ∈ {48, 49, 50, 51, 60, 64, 75, 100, 128, 200, 333, 500, 1000} and 6·10⁵ values of u ∈ [20/L, π],
  max |E| = ⌈L/2⌉ ≤ L/2 + 1 (attained near u = π).
- `checks2.py`: Proposition 6 on 300 random spectra (m ≤ 39 terms, gaps > N, N ∈ [20, 199], p ∈ {0.3, 0.5, 1, 1.5, 1.9}, Gaussian
  or unimodular coefficients) × 4 arc lengths with an approximately worst-placed arc: max ratio/bound = 0.457. Observation A on 400
  random and adversarial polynomials (r ≤ 5, N ∈ {64, 128, 256}, p ∈ {0.3, …, 4.5}, |J| ∈ {0.002, 0.01, 0.05, 0.2}): max
  ratio/bound = 0.066.
- `checks3.py`: f_{2,400} has residues 0..2, distinct rows, minimal gap 400. Filling B(b) with steps {20, 21} (16040 terms, all
  consecutive gaps in {20, 21}) and B(a) (803 terms, gaps in [399, 401]) with τ ∈ {10⁻³, 10⁻⁴, 10⁻⁵}: the mass ratio on the arc of
  length 2 at π is unchanged (p = 1: 0.3549 unfilled, 0.3549–0.3551 filled; p = 0.5: 0.3490 in all cases; uniform share 0.3183).

## 5. Issues and required fixes (summary)
- F1 (Thm 4 statement): add N ≥ N_0 + r + 1 (gaps > N_0). Cosmetic.
- F2 (Remark 6.1, §0, §8, NOTE C4 and §4(c)): r must grow as δ → 0; for fixed r the inequality holds (Observation A); delete the
  claim that positive statements need Hadamard-type structure. Minor, must be fixed before anything is claimed about (N1).
- F3 (novelty tag of Thm 4 / C4): "known in substance" — immediate corollary of the BR witness by filling (Observation B(a)).
- F4 (citations): for 0 < p < 2 cite BR Prop. 10 (via Props. 16, 19, Lemma 17) rather than Prop. 9; give v2 numbering and the v1
  equivalents; add Ash 2010 §5 and the 2006 letter credited in BR.
- F5 (constants): α_1 ≈ 6.5·10⁻⁴, κ ≈ 5.7·10⁻³.
- F6 (Thm 5): not an idempotent construction when x_* = π unless all L_s are odd.
- F7 (§0 vs §2): "(N/2)-separated" vs "(N/2 − 1)-separated"; Lemma 2.1 gives |λ − λ'| > N/2. Cosmetic.
No fatal error found. Observations A–C are the auditor's own and need an independent audit before entering the ledger.
