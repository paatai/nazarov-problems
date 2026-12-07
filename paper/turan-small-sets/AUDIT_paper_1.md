# Paper audit 1 — `paper/turan-small-sets/`

"Turán's lemma with small exceptional sets: partial results on a question of Nazarov"

Auditor: paper auditor 1 (independent; `AUDIT_paper_2.md` not read).
Version audited: `main.tex` md5 1ca155a086b8b8ccdf7ae7f6fb57aa3c (1028 lines), `main.pdf` md5 82d1ed2414f1cb2ed4d29d997976fd1b (22 pp.);
both hashes confirmed at the start. Started 2026-12-07 06:45 UTC; progress saved at 07:00; final version saved 07:20 UTC.
Scratch work in `/tmp/pa1_tss/` (at most 2 cores). No git write command was run. Line numbers refer to `main.tex`.

**Status: COMPLETE.**

## Summary

I found no mathematical error in the main results. Theorem A (7.2), Theorem B, Proposition E, Lemma 7.2 in its rewritten form and Theorem C
are correct as stated. Proposition 3.4 survives the hostile check: 2Ψ(1/2) = 5.937011578666… < 5.94, rerun and recomputed independently.
All six blind derivations agree with the paper (VALID). For Lemma 6.2 I used a different route (area formula), which gives a slightly
stronger inequality that implies the paper's. The Q6 quotation is verbatim, the attributions and conditional labels are correct, Q6 is
stated as open, and the novelty wording is "As far as we can tell, … are new". The build is clean, and the committed PDF is current: a
rebuild pinned to its creation date is bit-identical. Metadata, author line and closing line are as required.

There are two required changes, both wording fixes in §7 that leave every result intact:
- R1: an auxiliary sentence in the proof of Theorem C (line 641) is false in general. I give a counterexample below. The proof only
  uses the sentence in a special case where it is true.
- R2: the product formula for C_m in Remark 7.3(a) (line 673) has the wrong index range.

## FINAL VERDICT

**PASS WITH MINOR REVISIONS** (R1, R2).

| Item | Verdict |
|---|---|
| Theorem A (constant 7.2; coefficient 7.1122) and Theorem 3.1 | VALID |
| Theorem B, Remark 4.1 | VALID |
| Proposition E (Lemma 2.11 = Erdélyi's whole-interval inequality with Denisov's constant) | VALID |
| Lemma 7.2 (rewritten; factor 4C_WΓ_k + 1) | VALID |
| Theorem C (cluster formulation, scales s_i = x^{−i/(2m)}) | VALID; wording defect R1, constant R2 |
| Proposition 3.4 (5.94), hostile | VALID |
| Lemma 6.1 (PV), blind | VALID |
| Lemma 6.2 (CC), blind | VALID |
| Proposition 6.3 (P6), blind | VALID |
| Lemma 1.1, blind | VALID |
| Remark 3.3, blind | VALID |
| Remark 5.2, blind (see disclosure) | VALID |
| Q6 quotation, attribution, conditional labels, novelty wording, Q6 open | OK |
| Build, PDF currency, metadata, author line, closing line, writing rule | OK |

## Detailed checks

### 1. Main line, line by line

**§2 (lines 191–370).** Every lemma was checked against its use.
- L(ε) = log((1+√ε)/(1−√ε)) and L(u²) ≤ (8/3)u for u ≤ 1/2.
- Remez (Lemma 2.1) in the form of [BE00, §1], with s = 2ε.
- Turán–Nazarov (Lemma 2.2): A_N = 316 checked against the archived source of [Na93, Theorem 1.5], which reads
  sup_I|p| ≤ (316/μ(E))^{n−1} sup_E|p| on a unit interval, and rescaling.
- Lemma 2.3 = [Iv, Lemma 2.2] and Lemma 2.4 = [Iv, Lemma 2.3]. Numbering and content were checked in `paper/turan-constant/main.tex`.
  There `\numberwithin{equation}{section}` makes the Hadamard factorization equation (2.3), Prop. 6.1 is the cluster-plus-outlier
  result, §4 contains the factorization, and Theorem A′ has rate ρ(r) = 2r−1+2√(r²−r) = (√r+√(r−1))².

Lemma 2.5 (lines 247–298):
- (i) is Langer.
- (ii) follows by Stieltjes integration by parts; the displayed bound is correct, and X → ∞ gives m/W² + 2Λ/(πW).
- (iii) holds because R′/R = Σ z/(z_j(z−z_j)) and |z − z_j| ≥ (1 − W′/W)|Re z_j|.
- (iv) uses the vertical segment at x_* with |x_*| < η. The arg changes are 2y Re β for the exponential, < π per factor of Q, ≤ πm
  for p, and Σ_W(2ηy + y²)/(1−η/W) for R. Letting η → 0 (β does not depend on η) and choosing y² = π(m+N)/Σ_W gives the bound.
- (v) uses the horizontal segment. U = Im(ξ̄p) has frequencies among ±λ_k with spread ≤ 2Λ and U(−η) = 0. This gives at most
  2m + 2Λη/π closed pieces, hence 2η|Im β| ≤ 2πm + 2Λη + πN + …, and y₀ → 0.

Corollary 2.6 coefficients:
- 3√π/2 + 3π + 3/2 = 13.5835 < 13.584;
- 3/(2√π) + 2 + 3/π = 3.8012 < 3.802;
- 3√π/2 + 1 = 3.6587 < 3.659;
- 3/(2√π) + 2/π = 1.4829 < 1.483.

Lemmas 2.7–2.10 (Ingham, Kolmogorov–Loomis, Hilbert / Montgomery–Vaughan weighted 3π/(2γ), Markov) are used within their
hypotheses. Lemma 2.11 is discussed in §3 below.

**Theorem 3.1, Theorem A, Corollary 3.2 (lines 374–418).**
- Localization: factor on a window K of length h around the maximum point t*, with W proportional to the window, and Remez for Q on
  K \ E.
- The slow factor's oscillation is controlled through |Re β| and |R′/R|. Coefficients 3√π + 1 = 6.3174 and
  3/(2√π) + 1/π = 1.1646 were rechecked.
- Theorem A: h = x/u² ∈ [4x, 1] ⊂ (x, 1] because x ≤ u² ≤ ¼, and θ = 0.26u ≤ 0.13. Also Λh ≤ mu and L(u²) ≤ (8/3)u. The
  coefficient is (8/3)(1 + 1/(0.52π)) + 6.32·0.26 + 1.17 = 7.112225 < 7.12 < 7.2, rerun in `constants.py`.
- Cor. 3.2 (a)–(c) follow: (a) on the classes Λ ≤ K(n−1); (b) when Λ|E| = o(n), with ε_n depending on the rate; (c) the
  contrapositive with min{1/8, (c/7.2)³}.

**Theorem B, Remark 4.1 (lines 448–462).**
- Upper bound: Theorem 3.1 with h = 1 and θ = √κ, the latter needing κ ≤ 1/4.
- Lower bound: Chebyshev polynomials via Lemma 2.3 with E = (1−x, 1], giving ½ρ_x^{n−1} ≤ T_{n−1}((1+x)/(1−x)).
- Limit: monotonicity in κ.
- Remark 4.1: ρ(1/(1−x)) = ρ_x, consistent with [Iv, Theorem A′].

**Proposition E, Lemma 2.11 (lines 366–370; proof of Prop. E at lines 472–485; Remark 5.1 at line 487).**
- Lemma 2.11 is the whole-interval inequality sup_I|f| ≤ (πk/2)‖f‖_{L²(I)}, not the interior-only one. I checked it against the arXiv
  source of [Er] (arXiv:1602.02315v1, Theorem 2.3, which arXiv lists as the only version). The inequality is
  ‖f‖_{[0,1]} ≤ (πn/2)‖f‖_{L²[0,1]} for n-term sums with arbitrary real frequencies, proved by applying Denisov's endpoint
  inequality on [0,y] and on [y,1]. Denisov's paper is reference [11] there, PAMS 144 (2016) 1029–1039, as in [De].
- (a): Lemma 2.11, then the hypothesis, then L² ≤ sup. The hypothesis, as |F| → 0, also forces η_n ≥ 0, so ε_n ≥ 0 as Problem Q
  requires.
- (b):
  - Step 1 is a Chebyshev level set.
  - Step 2 uses x′ = max{x, e^{−√n}}.
  - Small n are handled by the set S with |I∖S| ≤ 1/8, which gives the factor 3/8.
  - The resulting ε_n is o(n).
- Remark 5.1 is the interval analogue of (1.2) with q = 2, which is correct.

**§7: Lemma 7.1, Lemma 7.2, Theorem C (lines 589–676).**
- Lemma 7.1: Im Q′/Q has L¹ norm ≤ πN. Re Q′/Q = πHμ with μ the sum of Poisson measures, μ(ℝ) = N, so Kolmogorov applies with
  |Z| ≤ C_W N/K. The components are counted through Φ = |Q′|² − K²|Q|², of degree 2N with negative leading coefficient, so there are
  at most N components.
- Lemma 7.2, rewritten:
  - (a) Corollary 2.6 at centre ½.
  - (b) The window count is ∫e_t ≤ |E|, so the set where e_t > ½ has measure ≤ 2x. The set of t with C_t ∩ Z_g ≠ ∅ has measure
    ≤ |Z_g| + N_gT_w, because Z_g has at most N_g components. Adding the end piece T_w and using 2C_W/ε₀ = 4C_WΓ_k gives exactly
    2x + T_w[1 + (4C_WΓ_k+1)ΣN_g]. Also K′ ≥ ε₀/(2T_w) > 0, as needed.
  - (c) |(log h_g)′| ≤ K₀ + K′ = ε₀/T_w, and e^{ε₀} − 1 ≤ (4/3)ε₀ for ε₀ ≤ ¼. Γ_k ≥ 2 because C_I ≥ 1.
  - (d) |F_t| ≥ T_w/2. Cauchy–Schwarz, Ingham on [0,T_w] and Turán–Nazarov with ratio 2 give S_t ≤ (Γ_k/2)m_S + S_t/3, hence
    S_t ≤ ¾Γ_k m_S.

  VALID.
- Theorem C, induction on m:
  - m = 1: Theorem A, C₁ = 1.
  - Scales: s_i = x^{−i/(2m)}, there are at most m−1 gaps d_c in m bins, and γ = ns_{i*+1}.
  - k = 1: x s_{m−1} = x^{(m+1)/(2m)} ≤ √x and n ≤ 2(n−1) give u ≤ u_a(x).
  - k ≥ 2:
    - K₀ ≤ n(17.41 + 3.81(m−1)s_{i*}) ≤ ns_{i*}(13.6 + 3.81m), using s_{i*} ≥ 1.
    - γ ≥ 2x^{−1/(2m)}.
    - (X2) implies both γ ≥ 8πK₀/ε₀(k) (since Γ_k ≤ Γ_m) and γ ≥ 4π.
    - n + Σσ_g/π ≤ ns_{i*}(1 + m/π) and 4π/γ ≤ 2πx^{1/(2m)}, which gives x̃(x) as displayed.
    - The induction applies to each q_g, a sum of at most m−1 clusters, with exceptional set I∖G, |I∖G| ≤ x̃(x) ≤ x_{m−1}, and
      sup_G|q_g| ≤ Γ_m m_S.
    - Summing over k ≤ m groups gives C_m = mΓ_mC_{m−1}.
  - Exponents: a_m = a_{m−1}/(2m) gives a_m = 1/(3·2^{m−1}m!), and the condition a_{m−1}/(2m) ≤ 1/6 holds.

  VALID, with the two defects below.
  - **Line 641 is false in general.** It claims, first, that "Every frequency in F_{c+1} ∪ ⋯ ∪ F_{m′} exceeds every frequency in
    F_1 ∪ ⋯ ∪ F_c by at least d_c", and second, that "the frequencies of consecutive clusters F_{c₁}, …, F_{c₂} lie in an interval of
    length at most Σκ(n_c−1) + Σd_c". Counterexample with κ = 1:
    - F₁ = {0, 0.5, 2, 3, 4, 6, 7, 8, 9, 9.5, 10}: 11 points, diameter 10 = κ(11−1), so it is a 1-cluster. F₂ = {1} and F₃ = {5}.
    - Then d₁ = max{0, 1 − 10} = 0 and d₂ = max{0, 5 − 10} = 0.
    - The first claim fails for c = 1, since 1 < 10.
    - The second fails for (c₁, c₂) = (2, 3): F₂ ∪ F₃ has spread 4, but the bound is 0.

    Both claims are true under the hypotheses the proof actually has. The first holds whenever d_c > 0. The second holds when c₁ = 1
    or d_{c₁−1} > 0, because then max_{c′≤c}(ω_{c′} + κ(n_{c′}−1)) is attained at some c′ ≥ c₁ for every c ≥ c₁, and
    ω_{c+1} ≤ that maximum + d_c, so induction on c works. In the proof every gap between groups is ≥ γ > 0, and every group starts
    at c = 1 or right after such a gap. In the counterexample all three clusters form a single group starting at c = 1, with true
    spread 10 = bound. The conclusions are therefore unaffected (R1).
  - **Remark 7.3(a), line 673:** C₁ = 1 and C_m = mΓ_mC_{m−1} give C_m = ∏_{2≤j≤m} jΓ_j, not ∏_{j≤m}, which is off by the factor
    Γ₁ = 2√C_I. The bound e^{O(m²)} is unaffected (R2).

### 2. Other sections, read and checked although not on my list

I read these proofs, so these are not blind checks. I found no error in any of them.

- Lemma 6.4 (constants 14.75, 3.96, 3.98, rerun 14.7393, 3.95103, 3.97265), Prop. 6.5 and Remark 6.6.
- §8:
  - Prop. 8.1 and Cor. 8.2, with σ ≤ 16πL₀.
  - Example 8.3: (a) L ≤ 1/sin ½ < 2.09; (b) Poisson summation and the L¹ bound for K_τ.
  - Lemma 8.4, including the +Λ₀ term in M₀, and Lemma 8.5 with the factor 2T.
  - Theorem D with c₄ = 2C₂M₀, ∫_G|P|² ≥ H/2 and √(2mC₂); Remark 8.6.
  - Prop. 8.7 with T = 15π/γ and (8/15)T³‖β‖².
- §9: Prop. 9.1 (J₀τ ≥ ½, μ(T∖F) ≤ 2x), Prop. 9.2 (arccosh(1+y) ≤ √(2y)) and Prop. 9.3 (the contradiction 1/2 ≤ 1/4 + x). All three
  are labelled conditional.
- §10: Table 1 and the "Reading" paragraph agree digit for digit with `code/worst_case.txt`.
  - "Λ(P)|E| ≤ 18" holds; the maximum over the script's grids is 17.1, family (iii) at x = 0.04.
  - "1.16" matches the largest ratio, 1.1510.
  - I did not rerun `worst_case.py`; the paper calls these results evidence only.
- §11: the informal claims and the discrete example 1_{nZ_N} are fine. The family display (line 916) uses "≥" while Cor. 3.2(c) and
  Remark 3.3 assume ">". Applying them with any c′ < c and letting c′ → c gives the stated conclusions, so no change is needed.

### 3. Sources, attribution, labels, novelty (task 4)

- **Q6 quotation (lines 63–68):** word for word, against the three Internet Archive captures of 2 Sep 2006, 28 Aug 2008 and 16 Jun
  2010. All three are byte-identical (md5 c2c34084…), and so is the capture at the exact timestamp cited in [NP], 20080828193020. The
  quotation keeps "Turan's" without the accent and the missing space in "ρ_kbelong". The header phrase "Here are some problems I tried
  but could not solve" is verbatim.
- **[Na95]:** the concluding paragraph quoted in §1.2 is verbatim against the Internet Archive capture (20230322035409) of
  `turan2.tex`, including the unclosed parenthesis. The paper's (1.2) matches the main result stated there. The paper says it did not
  check whether [Na00] contains the remark, which is honest.
- **Attribution:**
  - The question is attributed to Nazarov [NP].
  - The measurable Turán lemma is attributed to [Na93, Thm 1.5] and the complete version to [Na00].
  - Classical tools are credited: Remez, Langer, Hadamard/Levin, Ingham, Kolmogorov/Loomis, Montgomery–Vaughan, Markov via [BE95],
    and the Nikolskii inequality to Erdélyi with Denisov's constant.
  - The localization of Nazarov's Case 1 and its relation to [Iv] are stated.
  - [Fr] (O. Friedland, arXiv:2606.24823): title and author match arXiv, and the quoted "no sharpness is claimed" sentence is
    consistent with [Iv].
  - [Zh] (R. Zhang, arXiv:2607.10501v2): Theorem 1.1 is |g(x)| ≲ k·e^{4k arcosh x}‖g‖_{L²[−1,1]}. §3.3 of the source gives the
    explicit constant 2√2 used in Prop. 9.2.
  - [Iv]: title and author line match `paper/turan-constant/main.tex`.
- **Conditional labels:**
  - P3 (Prop. 9.1) depends on [Na00]'s (1.2).
  - P4 and P5 (Props. 9.2, 9.3) depend on the unrefereed preprint [Zh].
  - All three are labelled conditional in the abstract, in the §1.4 bullet at line 179 ("unrefereed preprint"), in §9 and in §11.
  - The abstract says "results from the literature whose proofs we did not check".
- **Novelty:** line 189 reads "As far as we can tell, Theorems A–D, Theorem 3.1, Lemmas 6.1, 6.2, 6.4 and 7.2, and Propositions 3.4,
  6.3, 6.5, 8.1, 8.7 and 9.3 are new". Line 245 (Lemma 2.5(v)) says "new as far as we know". Classical and routine items are labelled
  as such: the lower bound in Theorem B, Lemma 7.1, Remark 5.2, Prop. 9.1, and Prop. 9.2 (a reformulation). There is no overclaim.
- **Q6 is stated as open** in the abstract (line 55, "The question remains open."), in §1.5 (line 184, "Problem Q remains open.")
  and in §11 (line 914, the same sentence).
  Lemma 1.1 also shows that the uniformity of ε_n in the precise form loses nothing.

### 4. Build and writing rule (task 5)

- **Build:** in `/tmp/pa1_tss/build`, pdfTeX 1.40.25 (TeX Live 2023), three `pdflatex -interaction=nonstopmode` passes, all exit 0.
  The log has no warnings, no undefined references or citations, no overfull or underfull boxes, and no rerun request. The PDF has 22
  pages, and its text has no "??".
- **The committed PDF is current.** `pdftotext -layout` of the rebuild and of the committed PDF are identical. A second build with
  `SOURCE_DATE_EPOCH` set to the committed CreationDate (2026-12-07 06:43:37 UTC) and `FORCE_SOURCE_DATE=1` reproduces
  `main.pdf` **bit for bit** (md5 82d1ed2414f1cb2ed4d29d997976fd1b).
- **Metadata** (`pdfinfo` on the committed PDF): Author is exactly "Curated by Paata Ivanisvili", Creator and Producer are empty, the
  Title equals the paper title, and there is no XMP stream. Source line 6 sets
  `pdfauthor={Curated by Paata Ivanisvili},pdfcreator={},pdfproducer={}`, and line 49 is
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. There is no affiliation, address or e-mail.
- **Closing line:** line 959 is exactly the required acknowledgment sentence of the task, under `\subsection*{Acknowledgments}`
  (line 958), immediately followed by `\begin{thebibliography}` (line 961). This follows the convention of every other paper in
  `paper/`. In the PDF the amsart run-in heading puts "Acknowledgments." on the same line.
- **No other mentions:** a case-insensitive scan of `main.tex`, `STATUS.md`, `code/*` and the PDF text and raw bytes found nothing
  besides line 959. The scan covered technology companies and AI labs, their products, "agent", "bot", "AI", "LLM", e-mail domains and
  run identifiers.
  - The only other hit is a false positive: "Mathematica" inside "Mathematical Monographs" at line 994.
  - The bibliography names academic publishers (Springer, Birkhäuser, Akadémiai Kiadó, AMS). These are outside the rule, which
    covers technology companies, AI labs and their products, and five other papers in `paper/` do the same.
  - The code uses only open-source packages: mpmath, numpy, cvxpy, Clarabel, SCS.
  - `STATUS.md` (not part of the paper) uses the generic phrase "software agents" (line 11) and run identifiers (line 93), but names
    no company. No change is needed.
- **Hygiene:** the paper folder contains only `main.tex`, `main.pdf`, `STATUS.md`, `code/` and the audit files, with no auxiliary
  files and no third-party sources.

## Prop. 3.4 hostile verdict

**VALID; the constant 5.94 is confirmed.**

I read the proof (lines 426–444) line by line, with hostile intent.
- **Setup:**
  - t₀ is a maximum point, J = [t₀−δ, t₀+δ] ∩ I with δ = x/(σu²) ≤ 1, so |J| ≥ δ and |J∖E| ≥ (1 − x/δ)|J| = (1 − σu²)|J|.
  - The parameters are m = n−1, k = Λ/m (so kx ≤ u³), σ = 1.1, ω = 2 and W = ω/k, so ΛW = mω. δ > x because σu² < 1, and
    kδ ≤ u/σ < ω, i.e. δ < W.
  - The factorization P(t₀+z) = Ce^{βz}Q(z)R(z) uses Lemma 2.5 with these m and W. Lemma 2.5(i) gives N ≤ m(1 + ω/π).
- **Remez on J for Q:** sup_J|Q|/sup_{J∖E}|Q| ≤ T_N((1+σu²)/(1−σu²)) ≤ e^{N·L(σu²)}. This needs σu² < 1, which holds since
  σu² ≤ 0.275 at u = ½ in the constants file.
- **Comparison only with the value at the centre:** this is legitimate. |P(t₀)| = |G(0)||Q(0)| ≤ |G(0)| sup_J|Q|, and for |z| ≤ δ,
  log|G(0)| − log|G(z)| ≤ δ|Re β| + ∫₀^δ sΣ_W/(1 − s/W) ds ≤ δ|Re β| + δ²Σ_W/(2(1−δ/W)). This follows from Lemma 2.5(iii) and
  d/ds log|R(s)| = Re(R′/R). It needs δ < W, i.e. u/(σω) < 1 (0.2273 at u = ½).
- **Re β:** Lemma 2.5(iv) gives |Re β| ≤ (π(m+N)Σ_W)^{1/2} with π(m+N) ≤ 2πm + ΛW, and (ii) gives Σ_W ≤ m/W² + 2Λ/(πW). In the
  variables (σ, ω) this gives exactly the terms g/σ·u and h/(2σ²)·u²/(1 − u/(σω)), with h = 1/ω² + 2/(πω) and g = √((2π+ω)h).
  So log ratio ≤ (n−1)Ψ(u).
- **Monotonicity:** Ψ(u)/u is nondecreasing, since each term is (L(σu²)/u = 2artanh(√σ u)/u). So Ψ(u) ≤ 2Ψ(½)u for u ≤ ½. I
  confirmed this independently on a grid in `/tmp/pa1_tss/prop34_check.py`.
- **Numbers:**
  - `code/constants.py` was rerun (mpmath 1.3.0, interval arithmetic). Its output is identical to `code/constants.txt`, with 33/33
    PASS, including 2Ψ(½) ∈ [5.937011578666…] < 5.94.
  - Independent recomputation in double precision: 2Ψ(½) = 5.93701157866615.
  - u → 0: minimizing 2√σ(1+ω/π) + √(2π/ω² + 5/ω + 2/π)/σ over σ ≥ 1, ω > 0 gives 5.351363 at σ ≈ 1.4385, ω ≈ 1.5308. This
    matches the paper's "constants close to 5.35 as u → 0" (line 444) and the grid value 5.35139 in `constants.txt`.
- **Hypotheses:** every hypothesis of the cited results holds: m ≥ n′−1, W > 0, δ < W, σu² < 1 and δ ≤ 1. Nothing is used beyond
  Theorem A's hypotheses.

## Blind derivations (task 3) with verdicts

**Procedure and disclosure.** For each item I read only the statement and derived a proof before reading the paper's proof. I then read
the proof and compared. My progress save at 07:00 UTC records the derivations as done before the comparison. Strictly, the derivations
were written into this file only at the final save, after the comparison. I did not reword them to match the paper: where the routes
coincide I say so, and Lemma 6.2 follows a different route.

For Remark 5.2, the first sentence of the proof (the layer-cake set F_s) was printed together with the statement and I saw it before
deriving. That is the standard argument, which I would have used anyway, but the check is not fully blind for that item.

### Lemma 1.1 (β → 0 ⟺ Problem Q)

My derivation:
- (⇒) Let B*(x) = sup_{0<y≤x}B(y), which is finite for small x because B(0+) = 0. Pairs with |E| = 0 have ratio 1, because I∖E is
  dense and P is continuous. So M_n(x) ≤ e^{B*(x)n+ε_n}, and β(x) ≤ B*(x) → 0.
- (⇐) β is nondecreasing and finite, since β ≤ log(A_N/(1−x)). Diagonalize:
  - Let x_j = 2^{−j} and choose n₂ < n₃ < ⋯ with (1/n)log M_n(x_j) ≤ β(x_j) + 2^{−j} for n ≥ n_j.
  - Let J(n) = max{j : n_j ≤ n}, which tends to ∞.
  - Set B(y) = β(2y) + 2y on (0, ¼), and ε_n = n(β(2^{−J(n)}) + 2^{−J(n)}) for n ≥ n₂ (this is o(n)), and ε_n = log M_n(¼) for
    n < n₂.
  - If |E| = y ≥ 2^{−J(n)}, take j with 2^{−j−1} < y ≤ 2^{−j}. Then j ≤ J(n), so n ≥ n_j, and the ratio is
    ≤ M_n(x_j) ≤ e^{n(β(x_j)+x_j)} ≤ e^{B(y)n}, since x_j < 2y.
  - If y < 2^{−J(n)}, the ratio is ≤ M_n(2^{−J(n)}) ≤ e^{ε_n}.

Comparison: the same construction, including B(y) = β(2y) + 2y and J(n). **VALID.**

### Remark 3.3 (local form)

My derivation:
- Rescale K = [a, a+|K|] to I: P_K(τ) = P(a + |K|τ) ∈ E_n, Λ(P_K) = Λ(P)|K| ≤ n−1, and |E_K| = |E∩K|/|K| = x_K.
- K contains a maximum point, so sup_I|P_K| = sup_I|P|. Also sup_{I∖E_K}|P_K| ≤ sup_{I∖E}|P|, so the ratio for (P_K, E_K) exceeds
  e^{c(n−1)}.
- If x_K = 0, the ratio is 1, which is a contradiction.
- If 0 < x_K < min{1/8, (c/7.2)³}, Theorem A applies with u ≤ max{√x_K, x_K^{1/3}} = x_K^{1/3} < min{½, c/7.2}. It bounds the ratio
  by e^{7.2u(n−1)} < e^{c(n−1)}, a contradiction.

Comparison: the same argument. The paper's opening sentence about the proof of Theorem 3.1 is motivation only; the argument actually
used is the rescaling plus Theorem A (optional suggestion O3). **VALID.**

### Remark 5.2 (L⁰ version)

My derivation:
- Normalize sup_I|P| = 1 and let F_s = {|P| < e^{−s}}.
- Lemma 2.2 with J = I and F = F_s gives 1 ≤ (A_N/|F_s|)^{n−1}e^{−s}, so |F_s| ≤ min{1, A_Ne^{−s/(n−1)}}.
- Layer cake: ∫_I log(1/|P|) = ∫₀^∞|F_s| ds ≤ s₀ + (n−1) with s₀ = (n−1)log A_N. This gives a = 1 + log 316 = 6.7557 < 6.76.
- For geometric means, with φ = log(1/|P|) ≥ 0:
  log‖P‖_{L⁰(I)} − log‖P‖_{L⁰(I∖E)} = −∫_Eφ + (|E|/(1−|E|))∫_{I∖E}φ ≤ a(n−1)x/(1−x).
- The example P = (1+e^{2πit})^{n−1} has ∫₀¹log|1+e^{2πit}| = 0 by Jensen, so ‖P‖_{L⁰} = 1, while sup_I|P| = 2^{n−1}. For
  E = [0, x/2] ∪ [1−x/2, 1] the loss is (n−1)log(1/cos(πx/2)) = O(nx²), because |cos πt| is maximal at the endpoints of
  [x/2, 1−x/2].

Comparison: the same argument and constants. **VALID** (see the disclosure above).

### Lemma 6.1 (PV: Σ|Δ_i| ≤ V(n′,σ) = (4π+1)(n′−1) + (3+2/π)σ)

My derivation:
- n′ = 1: Δ_i = λ(b_i − a_i), so the sum is ≤ σ.
- Reduction: write q = e^{iλ₁t}q₁. This costs ≤ λ₁Σ(b_i−a_i) ≤ λ₁, and V(n′, σ−λ₁) + λ₁ ≤ V(n′, σ). So assume the smallest
  frequency is 0 and Λ = σ.
- Factor at the centre c₀ of I₀ by Lemma 2.5 with W = 1 and m = n′−1. Then arg q(t) = const + (t−c₀)Im β + Σ_{j∈N} arg(t−c₀−z_j)
  + arg R(t−c₀). The contributions are:
  - linear term: ≤ |Im β| ≤ σ + π(2m+N) + ½Σ₁, by (v) with η = ½;
  - each Q-factor: monotone on intervals avoiding z_j, with total variation ≤ π on ℝ, so ≤ πN in total;
  - R: by (iii) with W′ = ½, |R′/R(z)| ≤ 2|z|Σ₁, so ≤ ∫_{−½}^{½}2|z|Σ₁ = ½Σ₁.
- Total ≤ σ + 2πm + 2πN + Σ₁ with N ≤ m + σ/π and Σ₁ ≤ m + 2σ/π, which is (4π+1)m + (3+2/π)σ.

Comparison: the same route, with identical intermediate bound σ + 2πm + 2πN + Σ₁. **VALID.**

### Lemma 6.2 (CC)

My derivation uses a different route, the area formula:
- The zeros Z₀ of AB₀ in I are finite. On U = I°∖Z₀ choose real-analytic branches α = arg A and b = arg B₀ on each component, and let
  ψ = α − b − Ωt. Then ψ ≡ arg(A/B) (mod 2π).
- On Y∖Z₀, |A/B + 1| ≤ η gives ψ ∈ K := π + [−η′, η′] + 2πℤ. Let G = {t ∈ U : ψ(t) ∈ K}, so |Y| ≤ |G|.
- Ω|G| = ∫_G(α′ − b′ − ψ′) ≤ ∫_G|ψ′| + ∫_U|α′| + ∫_U|b′|.
- Area formula: ∫_G|ψ′| = ∫_{π−η′}^{π+η′} #{t ∈ U : ψ(t) ≡ y (mod 2π)} dy.
- For fixed y, ψ(t) ≡ y forces g_y(t) = Im(e^{−iy}AB̄)(t) = 0. Here g_y ≢ 0: the frequencies of AB̄ are all < 0 because Ω > σ_A,
  and those of its conjugate are > 0. g_y has ≤ 2n_An_B frequencies and spread ≤ 2(Ω+σ_B), so by Langer (a) on |Re z − ½| ≤ ½ it has
  ≤ 2n_An_B − 1 + (Ω+σ_B)/π zeros in I.
- By Lemma 6.1, extended to total variation over U by exhausting with disjoint compact subintervals, ∫_U|α′| ≤ V(n_A, σ_A) and
  ∫_U|b′| ≤ V(n_B, σ_B).
- Hence Ω(|Y| − 2η′/π) ≤ V(n_A,σ_A) + V(n_B,σ_B) + 2η′(2n_An_B − 1) + (2η′/π)σ_B. Every term is at most the corresponding term in
  the paper (2η′/π ≤ 4η′/π, 2n_An_B − 1 ≤ 4n_An_B − 1), so this implies the paper's inequality.

Comparison with the paper's proof (lines 525–537):
- The paper bounds the number r of components of Σ = {|arg(−A B̄)| ≤ η′} by right endpoints, which are zeros of g₊g₋ or of w, giving
  r ≤ 4n_An_B − 1 + 2(Ω+σ_B)/π.
- It uses B̃ = e^{iσ_Bt}B̄₀, which has n_B active frequencies in [0, σ_B] and |B̃| = |B|, with arg B = (Ω+σ_B)t − arg B̃.
- It then applies Lemma 6.1 to A and B̃ on compact subintervals and lets them exhaust the components.

Each step checks: g_± ≢ 0, the frequency count, and the use of η′ < π/2 in the second description of Σ. My route counts each crossing
once per level instead of bounding the number of components. **VALID** (the paper's bound holds, and mine is slightly stronger).

### Proposition 6.3 (P6: a cluster and an outlier)

My derivation:
- (i) Normalize α = 0. If Ω < α, replace p by e^{iσt}p̄, which maps the frequencies λ ↦ σ−λ, keeps |p|, and sends Ω to σ + d. So
  Ω = σ + d > σ.
- If |c| > 16 sup_S|p|, then |A + B| ≤ |B|/16 on Y = S, with A = q and B = ce^{iΩt} (n_B = 1, σ_B = 0, V(1,0) = 0). Take η = 1/16,
  so η′ = arcsin(1/16) = 0.0625408.
- With |S| ≥ 0.9 (since x ≤ 1/10): 0.9 − 4η′/π = 0.82037 ≥ 0.8203. Also
  V(n−1, σ) + 2η′(4n−5) ≤ (4π+1+8η′)n + (3+2/π)σ = 14.0667n + 3.6366σ ≤ 14.07n + 3.637σ.
- This gives Ω ≤ (14.07n + 3.637σ)/0.8203 = 17.152n + 4.4337σ ≤ 17.16n + 4.434σ, contradicting Ω = σ + d > 17.2n + 4.44σ.
- So |c| ≤ 16 sup_S|p| and sup_S|q| ≤ 17 sup_S|p|. Here sup_S|q| > 0, since q ≢ 0 and |S| > 0. Then
  sup_I|p| ≤ sup_I|q| + |c| ≤ 33(sup_I|q|/sup_S|q|)sup_S|p|.
- (ii) Far case: (i) and Theorem A for q ∈ E_{n−1}, with spread ≤ κ(n−2). Near case: Λ(p) ≤ σ + d ≤ 17.2n + 4.44σ
  ≤ (25.8 + 4.44κ)(n−1), using n ≤ 1.5(n−1) for n ≥ 3 and 25.8 = 1.5·17.2; then Theorem A. If q ≡ 0, |p| is constant.

Comparison: the same route and the same constants. **VALID.**

## Required changes

**R1 (line 641, proof of Theorem C).** Replace the sentence "Every frequency in $F_{c+1}\cup\dots\cup F_{m'}$ exceeds … $+\sum_{c=c_1}^{c_2-1}d_c$."
with:

> If $d_c>0$, then every frequency in $F_{c+1}\cup\dots\cup F_{m'}$ exceeds every frequency in $F_1\cup\dots\cup F_c$ by at least $d_c$. If $c_1=1$ or $d_{c_1-1}>0$, then the frequencies of $F_{c_1},\dots,F_{c_2}$ lie in an interval of length at most $\sum_{c=c_1}^{c_2}\kappa(n_c-1)+\sum_{c=c_1}^{c_2-1}d_c$; indeed, for every $c\ge c_1$ the maximum in the definition of $d_c$ is then attained at some $c'\ge c_1$, and $\omega_{c+1}\le\max_{c'\le c}(\omega_{c'}+\kappa(n_{c'}-1))+d_c$, so the claim follows by induction on $c_2$.

In line 643, after "Then every gap $d_c$ between consecutive groups satisfies $d_c\ge\gamma:=ns_{i_*+1}$", add: "; in particular each
group begins with $F_1$ or right after a gap $d_c\ge\gamma>0$, so both statements above apply".

Reason: without these hypotheses both claims are false. Take κ = 1, F₁ = {0, 0.5, 2, 3, 4, 6, 7, 8, 9, 9.5, 10}, F₂ = {1} and
F₃ = {5}. Then d₁ = d₂ = 0, yet 1 < 10, and the spread of F₂ ∪ F₃ is 4 > 0. The proof uses the claims only in the corrected cases, so
the results are unchanged.

Randomized check in `/tmp/pa1_tss/r1_test.py`: 20,000 random configurations, with κ ∈ {0.1, 0.5, 1}, 2–6 clusters and sizes 1–8.
- The original first claim failed 7,539 times and the original second claim 3,174 times, so the failures are common, not contrived.
- The corrected statements failed 0 times, over every c with d_c > 0 and over 185,839 runs (c₁, c₂) with c₁ = 1 or d_{c₁−1} > 0.

**R2 (line 673, Remark 7.3(a)).** Replace "$C_m=\prod_{j\le m}j\Gamma_j=e^{O(m^2)}$" with "$C_m=\prod_{2\le j\le m}j\Gamma_j=e^{O(m^2)}$".
Since C₁ = 1 and C_m = mΓ_mC_{m−1}, the current formula is off by the factor Γ₁ = 2√C_I.

After R1 and R2, recompile three times, update `main.pdf` and record the new hashes in `STATUS.md`.

## Optional suggestions

- **O1 (lines 180 and 500).** "This L⁰ form of Problem Q does not imply Problem Q" is a meta-statement that cannot be proved literally.
  If Problem Q is true, every statement implies it. Suggest "does not give Problem Q directly" (line 500) and "but it does not give
  Problem Q" (line 180).
- **O2 (abstract, line 55; line 156).** "arbitrarily many clusters … placed along an arithmetic progression" and "there is no
  restriction on their number". Theorem D assumes m − 1 ≤ κ(n−1), which allows arbitrarily many clusters but not a sparse occupation
  of the progression. Consider adding "(occupying a positive proportion of its terms)" in the abstract, or "beyond m − 1 ≤ κ(n−1)" in
  line 156.
- **O3 (line 421).** The opening sentence of Remark 3.3 ("The proof of Theorem 3.1 uses t* only through …") is not what the argument
  after "Indeed" uses; that argument rescales K to I and applies Theorem A. Either drop the sentence or say "Rescaling K to I and
  applying Theorem A gives the following local form".
- **O4 (Remark 6.6).** The case of a single nonempty cluster, where the other one is empty, is covered by Cor. 3.2(a) but not
  mentioned. One clause would make the class statement self-contained.
- **O5 (§1.1, after Problem Q).** One could note that, by Lemma 1.1, requiring ε_n to be independent of E costs nothing: a version
  with ε_n allowed to depend on |E| also gives β(x) ≤ B(x) → 0.
- **O6 (line 916, §11).** "≥" could be replaced by ">" to match the hypotheses of Cor. 3.2(c) and Remark 3.3 verbatim. As noted, the
  current form also works via c′ < c.

## What remains unchecked

- The numbering "Theorem 2.1.3" in the published version of [Er] (Sb. Math. 208 (2017)). The publisher's pages returned 403. I
  verified the content only against arXiv:1602.02315v1, Theorem 2.3, which line 370 correctly calls "Theorem 2.3 in the preprint
  version".
- I did not re-read these standard results in the original sources: the form of Remez's inequality in [BE00, §1], Markov's inequality
  in [BE95, Ch. 5], the weighted Montgomery–Vaughan constant 3π/2 in [MV], Loomis's weak (1,1) bound for measures [Lo], and the
  Hadamard factorization as in [Le]. Their statements as used are the standard ones.
- I did not check the proofs of [Na00] and [Zh]. The paper labels the results that depend on them conditional.
- I did not rerun `code/worst_case.py`. Its output file agrees with Table 1, and the paper calls it evidence only.
- Everything else in tasks 1–5 was checked as described above.

## Re-review (round 1)

**Version reviewed.** `main.tex` md5 da9fe8b1f101e442f827d5d53daa4550 (1027 lines) and `main.pdf` md5
08100088535a4db93e23919f0761a4ad (22 pages).
- I compared `main.tex` with the audited version (md5 1ca155a0…) by a word diff. It changes 21 places, all listed in
  `REVISIONS.md`, and nothing else.
- Line numbers in this section refer to the current file. They agree with the audited file up to line 780 and are one less
  afterwards, because Remark 8.6(b) was deleted.
- I still have not read `AUDIT_paper_2.md`; I know audit 2's items only through `REVISIONS.md`.

### Re-review verdict: PASS

No required change remains.

| Item | Verdict |
|---|---|
| Strengthening 1: rate 7.2v in Prop. 6.5 and Remark 6.6 | VALID |
| Strengthening 2: Remark 6.6 also covers a single κ-cluster | VALID |
| Strengthening 3: §11, the case x ≤ 1/8, D ≥ e^{Cs} is covered, with ratio ≤ mΓ_m(2A_N)^{s−1} | VALID |
| Strengthening 4: strict inequality defining a family of counterexamples (line 915) | VALID |
| (a) R1 (merged text, lines 641, 643, 655) and R2 (line 673) | Applied correctly and completely |
| (b) Other optional changes | Correct; no further claim |
| (c) Declined item (my O5) | Sound reason |
| (d) Build, committed PDF, metadata, writing rule | Pass |
| (e) Rerun of `code/constants.py` | 33/33 PASS, output identical |

### Strengthening 1 (Prop. 6.5, lines 578–582; Remark 6.6, line 586): VALID

I re-derived the bound from Lemma 6.4 and Theorem A. As in the statement, n = n(P) ≥ 2, 0 < κ ≤ 1, x + √x ≤ ¼ and v ≤ ½.
- **Near case**, Ω ≤ (16.3n + 4.4σ_A + 4.6σ_B)/√x.
  - Since σ_A, σ_B ≤ κn, Λ(P) ≤ max{σ_A, Ω + σ_B} ≤ (16.3 + 9κ)n/√x + κn.
  - With n ≤ 2(n−1), Λ(P)x/(n−1) ≤ 2(16.3 + 9κ)√x + 2κx. Also √x ≤ u(x + √x).
  - So the parameter of Theorem A is at most v ≤ ½, and the ratio is at most e^{7.2v(n−1)}, below the stated bound.
- **Far case.** This is the hypothesis of Lemma 6.4, which bounds the ratio by (1 + r_A(x))(1 + c_x r_B(x + √x)) with
  c_x = 2π(n² + 4)/√x.
  - r_A(x) ≥ 1 trivially. c_x ≥ 16π > 1 because n ≥ 2 and x < 1, so c_x r_B ≥ 1.
  - For a, b ≥ 1, (1 + a)(1 + b) ≤ 2a · 2b. Hence the ratio is at most 4c_x r_A(x) r_B(x + √x), and 4c_x = 8π(n² + 4)/√x is
    the constant in the statement.
  - The spreads of A and B₀ are at most κ(n_A − 1) and κ(n_B − 1).
    - If n_A ≥ 2, Theorem A for A with measure x has parameter at most max{√x, (κx)^{1/3}} = u(x) ≤ u(x + √x) ≤ v ≤ ½.
    - If n_B ≥ 2, Theorem A for B₀ with measure x + √x has parameter at most u(x + √x) ≤ v.
    - These are exactly the conditions u ≤ ½ of Theorem A, and the hypothesis v ≤ ½ supplies them.
    - If n_A = 1 or n_B = 1, the corresponding r is 1.
  - The two clusters are disjoint sets of active frequencies, so n_A + n_B = n, and r_A r_B ≤ e^{7.2v(n−2)} ≤ e^{7.2vn}.
- **Remark 6.6.** The inequality (eq:Q) at line 75 has the form sup_{I∖E}|P| ≥ e^{−B(|E|)n−ε_n} sup_I|P|.
  - Take two clusters and x′ = max{x, e^{−√n}} < x₀. Prop. 6.5 at x′ gives the factor 8π(n² + 4)x′^{−1/2}e^{7.2v(x′)n}.
  - Since x′^{−1/2} ≤ e^{√n/2} and v(x′) ≤ v(x) + v(e^{−√n}), this is e^{7.2v(x)n+ε′_n} with ε′_n as stated.
  - ε′_n = O(√n), because v(y) = O(y^{1/6}).
  - Two parts are unchanged: the finitely many n with e^{−√n} ≥ x₀ (Lemma 2.2) and the running maximum ε_n.
- The only remaining 14.4 (line 772, the proof of Theorem D) is 2 × 7.2, from squaring a sup bound in an L² estimate. It is
  unrelated, as `REVISIONS.md` says.

### Strengthening 2 (Remark 6.6, single cluster): VALID

- If the active frequencies form one nonempty κ-cluster, then Λ(P) ≤ κ(n − 1). This is the class of Cor. 3.2(a) with K = κ,
  whose threshold is min{¼, 1/(8κ)} ≥ ⅛ because κ ≤ 1.
- The remark's x₀ satisfies x₀ + √x₀ ≤ ¼, so x₀ ≤ 0.0429 < ⅛. Every x < x₀ is therefore in range.
- Cor. 3.2(a) bounds the ratio by e^{7.2u(x)n}, with u(x) = max{√x, (κx)^{1/3}} and ε_n = 0.
  - u is increasing, so u(x) ≤ u(x + √x) ≤ v(x).
  - Hence the bound is at most e^{7.2v(x)n} ≤ e^{7.2v(x)n+ε_n}, as ε_n ≥ 0.
- The statement "at most two nonempty κ-clusters" now matches the proof.

### Strengthening 3 (§11, "An open instance", line 931): VALID

Setting (line 929): P = Σ_{j<m} e^{ijDt}h_j, where h_j ∈ E_s has frequencies in [0, κs] and s ≍ m ≍ √n. Also x = |E| ≤ ⅛
and m_S = sup_{I∖E}|P|.
- **Groups.**
  - Let J be the set of j with h_j ≢ 0, so k = |J| ≤ m, and let μ_j be the smallest frequency of h_j.
  - The groups of Lemma 7.2 are g_j = e^{−iμ_j t}h_j, at positions ω_j = jD + μ_j. Each has smallest frequency 0, as the
    lemma requires, and |g_j| = |h_j|.
  - Each group has n_j ≤ s frequencies and spread σ_j ≤ κs.
- **Gap condition.**
  - For consecutive j < j′ in J, ω_{j′} − ω_j ≥ D − κs. Take γ = D − κs, which is at least D/2 once D ≥ 2κs.
  - Lemma 7.2 needs γ ≥ max{4π, 8πK₀/ε₀}, with ε₀ = 1/(2Γ_k) and K₀ = max_j(13.6(n_j − 1) + 3.81σ_j) ≤ (13.6 + 3.81κ)s.
  - Since Γ_k ≤ Γ_m, it suffices that D ≥ 2 max{4π, 16π(13.6 + 3.81κ)sΓ_m}.
  - As Γ_m = 2√(mC_I)(2A_N)^{m−1} = e^{O(m)} = e^{O(s)}, this holds for D ≥ e^{Cs}.
- **Measure bound.**
  - Lemma 7.2 gives a set G with |I∖G| ≤ 2x + (4π/γ)[1 + (4C_WΓ_k + 1)(N + Σ_j σ_j/π)]. Here N = Σ_j n_j ≤ ms and
    Σ_j σ_j ≤ κms.
  - With γ ≥ D/2, the second term is at most (8π/D)[1 + (4C_WΓ_m + 1)(1 + κ/π)ms] = e^{O(s)}/D. This is at most ¼ once
    D ≥ e^{Cs}.
  - Since 2x ≤ ¼, |I∖G| ≤ ½.
  - C depends only on κ, the constants implied by s ≍ m, C_I, C_W and A_N.
- **Conclusion.**
  - On G, |h_j| = |g_j| ≤ Γ_k m_S ≤ Γ_m m_S.
  - Lemma 2.2 for h_j ∈ E_s on G, which has measure at least ½, gives sup_I|h_j| ≤ (2A_N)^{s−1}Γ_m m_S.
  - Summing over at most m indices, sup_I|P| ≤ mΓ_m(2A_N)^{s−1}m_S. The logarithm of this factor is O(m + s) = O(√n) = o(n).
- Using Lemma 2.2 rather than Theorem A on G is necessary, as `REVISIONS.md` says. For an h_j with two terms and spread close
  to κs, the parameter (Λ|I∖G|/(n_j − 1))^{1/3} can be about (κs/2)^{1/3} > ½, so Theorem A would not apply.
- The covered range D ≥ e^{Cs} is the upper end of the open window s/|E| ≪ D ≪ e^{Cs}. Lines 184 and 929 now state this
  window the same way.

### Strengthening 4 (line 915): VALID

- Suppose Problem Q fails. Then β(x) ≥ b > 0 for all x > 0 by Lemma 1.1, where β(x) = limsup (1/n) log M_n(x) (line 84).
- For x = 1/ν there are arbitrarily large n with (1/n) log M_n(x) > ¾b. Hence there is a pair with P ∈ E_n, |E| ≤ 1/ν and
  ratio > e^{3bn/4}.
- Since n(P) ≤ n, this ratio exceeds e^{(3b/4)n(P)} > e^{(b/2)(n(P)−1)}, so the strict inequality holds.
- Lemma 2.2 bounds the ratio by (A_N/(1 − |E|))^{n(P)−1}. So n(P_ν) → ∞ when the n chosen above tend to infinity.
- With ">", the hypotheses used in items (1)–(4) match Cor. 3.2(c) and Remark 3.3 verbatim, which was my O6.

### (a) Required changes: applied correctly and completely

- **R1 (line 641, merged text).** It defines M_c = max_{c′≤c}(ω_{c′} + κ(n_{c′} − 1)), so that d_c = max{0, ω_{c+1} − M_c}
  and every frequency of F₁ ∪ … ∪ F_c is at most M_c. It then proves two statements.
  - First statement: if d_c > 0, then ω_{c+1} = M_c + d_c, so every later frequency exceeds every earlier one by at least
    d_c. This is correct, because the frequencies of F_{c′} for c′ > c are at least ω_{c′} ≥ ω_{c+1}.
  - Second statement: if c₁ = 1 or d_{c₁−1} > 0, then F_{c₁}, …, F_{c₂} lie in an interval of length at most
    Σ_{c₁≤c≤c₂}κ(n_c − 1) + Σ_{c₁≤c<c₂}d_c.
    - The induction on c₂ is correct. Its key point is that M_c is attained at some c′ ≥ c₁. This holds because
      ω_{c₁} = M_{c₁−1} + d_{c₁−1} > M_{c₁−1}.
    - Together with ω_{c+1} ≤ M_c + d_c, this extends the interval from c₂ to c₂ + 1.
  - These are my two corrected statements of R1, which passed my randomized test in round 1.
- **Line 643** now checks the hypotheses of both statements.
  - Every gap between groups satisfies d_c ≥ γ = ns_{i*+1} > 0, since no d_c lies in [ns_{i*}, ns_{i*+1}).
  - Every group starts with c₁ = 1 or after such a gap.
  - The spread bound for the groups then follows from the second statement.
- **Line 655** uses the first statement: every frequency of a later group exceeds every frequency of an earlier one by at
  least γ. Hence ω′_{g+1} − ω′_g ≥ γ, the gap hypothesis of Lemma 7.2.
- The proof of Theorem C reads correctly with the merged text, and nothing else in it changed.
- **R2 (line 673):** C_m = Π_{2≤j≤m} jΓ_j = e^{O(m²)}, as required, since C₁ = 1 and C_m = mΓ_mC_{m−1}.

### (b) Other optional changes: correct, no further claim

- **My O1 (lines 180, 500).** Both now say "does not give Problem Q (directly)". This is correct and weaker.
- **My O2 (lines 55, 156, and also 184)** adds "provided that they occupy a positive proportion of its terms". This is correct
  and narrows the claim.
  - Informational note on the check in `REVISIONS.md`: it calls this condition equivalent to m − 1 ≤ κ(n − 1). The direction
    from positive proportion to the hypothesis of Theorem D needs distinct occupied terms to give distinct active frequencies.
  - That holds when D > Λ₀: the bands [jD, jD + Λ₀] are then disjoint and n ≥ pm.
  - For D ≤ Λ₀ the sentence is still true by another route. An active frequency lies in at most Λ₀/D + 2 bands, so
    n ≥ pmD/(Λ₀ + 2D). Hence Λ(P) ≤ mD + Λ₀ = O_p(n), and Cor. 3.2(a) applies.
  - No change is needed.
- **My O3 (line 421).** The new opening "Rescaling windows to I and applying Theorem A gives the following local form of
  Corollary 3.2(c)" describes the argument that follows. It is indeed a local form of Cor. 3.2(c).
  - For a rescaled window with Λ(P_K) ≤ n − 1, either |E_K| ≥ min{¼, (c/7.2)²}, or Cor. 3.2(c) gives
    |E_K| ≥ min{⅛, (c/7.2)³}.
  - min{¼, a²} ≥ min{⅛, a³} for all a > 0, since a² ≥ a³ for a ≤ 1 and ¼ ≥ ⅛.
- **My O4 and O6** are strengthenings 2 and 4 above.
- **Audit 2's items**, as listed in `REVISIONS.md`:
  - **Lemma 2.9(b), (c) (lines 352–353).** The citations [MV, Theorem 2] and [MV, Corollary 2] are correct. I read page 74 of
    the journal version (J. London Math. Soc. (2) 8 (1974), 73–82).
    - Theorem 2 is the real-line form. It gives the unweighted bound (1.6), πδ^{−1}Σ|u_r|², and the weighted bound (1.7),
      (3π/2)Σ|u_r|²δ_r^{−1}.
    - Corollary 2 is the mean value theorem: (1.8) with T + 2πθ₁δ^{−1} and (1.9) with T + 3πθ₂δ_r^{−1}, where |θ_i| ≤ 1.
    - Lemma 2.9(b), with 3π/(2γ), follows from (1.7). Lemma 2.9(c), with 3π/γ, follows from (1.9) after the translation
      t ↦ t + a.
    - The round-1 item "the weighted Montgomery–Vaughan constant 3π/2 in [MV]" is therefore now checked.
  - **Lemma 6.4 (line 555).** The parenthesis is right. The hypothesis Ω > (16.3n + 4.4σ_A + 4.6σ_B)/√x gives
    Ω > 4.4σ_A ≥ σ_A when σ_A > 0, and Ω > 0 = σ_A otherwise.
  - **Cor. 8.2 (lines 711, 714).**
    - √x ≤ (K√x)^{1/3} ⟺ x ≤ K, which holds since x < 1 < 2π ≤ K.
    - Line 714 restricts the conclusion to "every class of sums as in Corollary 8.2 with fixed L₀ and κ", which is what
      the corollary proves.
  - **Remark 8.6 (line 780).** Part (b) and the label (a) are deleted. No reference to Remark 8.6(a) or (b) remains, and
    Lemma 8.5 still uses c₄ = 2C₂M₀ (line 756).
  - **Line 189.** "…and the conditional Proposition 9.3, are new" is a correct description.
  - **Line 812.** "the mean value theorem (Lemma 2.9(c))" and "for every value of the minimal gap γ" are correct. Prop. 8.7
    treats γ < γ₀ by Theorem A (spread at most K′(n − 1)) and γ ≥ γ₀ by windows of length 15π/γ. Its constants are
    independent of γ.
- None of these adds a claim beyond the four strengthenings.

### (c) Declined item: sound

My O5 was declined because it would add a statement that the paper does not use, and the revision adds no new claims other
than verified strengthenings. This is a sound reason: O5 was optional, and the paper is complete without it.

### (d) Build, PDF, metadata, writing rule: pass

- **Build.** I ran three passes of `pdflatex -interaction=nonstopmode -halt-on-error` on a copy in /tmp (2 cores). Each exits
  with 0. The final log has no warnings, no undefined references or citations, no over- or underfull boxes and no rerun
  request. The PDF text contains no "??".
- **Committed PDF is current.**
  - The text of the rebuilt PDF (`pdftotext -layout`) is identical to that of the committed `main.pdf`.
  - A rebuild with `SOURCE_DATE_EPOCH=1796630786` (the committed CreationDate, 2026-12-07 08:06:26 UTC) and
    `FORCE_SOURCE_DATE=1` is bit-identical to the committed file (md5 08100088…).
- **Numbering.** The compiled numbers of all 70 labels are the same as in the audited version.
- **Metadata.** `pdfinfo` shows Author "Curated by Paata Ivanisvili", empty Creator and Producer, and 22 pages. The author
  line in `main.tex` matches.
- **Writing rule.** I scanned `main.tex`, `STATUS.md`, `REVISIONS.md`, `code/` and the PDF text. The only company names are in
  the required closing line (line 958, just before the bibliography).
- **Auxiliary files.** None are in the paper directory, and I removed those of my scratch builds.
- **Hashes.** `STATUS.md` (lines 10–11 and 122) and `REVISIONS.md` (line 12) record the current hashes.

### (e) `code/constants.py`: pass

- The files in `code/` are byte-identical to the audited version.
- I ran a copy in /tmp with `taskset -c 0,1 python3 constants.py` (about 2 s).
- Its output is byte-identical to `code/constants.txt` (md5 f04ba58e…), with 33 PASS and 0 FAIL.

### Unchecked in this round

These items are unaffected by the revision and remain as in round 1:
- the numbering in the published version of [Er];
- the standard statements in [BE00], [BE95], [Lo] and [Le];
- the proofs of [Na00] and [Zh];
- a rerun of `code/worst_case.py`.

The text that the revision did not change was checked in round 1. I checked all 21 changed places.
