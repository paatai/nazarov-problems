# Paper audit 2 — version 2 — flotation-homothety (N123)

- Paper: `paper/flotation-homothety/main.tex` / `main.pdf`, version 2 (22 pp.), commit c2d59a59.
- md5 checked at start: `main.tex` 75b718102ca59a6f1a7abc1e4306610e (match), `main.pdf` 2fee416f9074125b1614ec20154bceac (match).
- Independent of paper audit 1 v2 (not read; `AUDIT_paper_1_v2.md` and `code_audit1_v2/` not opened).
- Status: COMPLETE
- Verdict: **PASS WITH FIXES** with 1 required fix.
  - R1: §6.5 claims the interpolation needs M > 8 (l. 914) and lists m = 8 as open (l. 920, l. 930). In fact M = 8 also closes,
    so the same proof gives C⁸.
  - Theorem 1.5 and Corollaries 1.6–1.7 are correct as stated; every step and constant was re-derived independently.

---

## A. Build, metadata, author line, acknowledgment

- Fresh build in `/tmp/a2v2build` (only `main.tex` copied), four passes of
  `timeout 600 nice -n 10 pdflatex -interaction=nonstopmode main.tex` (pdfTeX 1.40.25, TeX Live 2023): all exit 0.
- `main.log`: no warnings, no undefined references or citations, no over-/underfull boxes, no rerun request
  (`rerunfilecheck`: "File `main.out' has not changed"). The only grep hits for "warning"/"rerun" are package names
  (`infwarerr`, `rerunfilecheck`).
- PDF comparison (without fixing the epoch): same size (584377 bytes), 22 pages; `cmp -l` gives 72 differing bytes, all inside
  `/CreationDate`, `/ModDate` and the two `/ID` strings. So the PDF is identical up to dates and /ID.
- Second fresh build (`/tmp/a2v2build2`) with `SOURCE_DATE_EPOCH=1796772190 FORCE_SOURCE_DATE=1`: md5
  2fee416f9074125b1614ec20154bceac, byte-identical to the committed `main.pdf`.
- `pdfinfo`: Title "Symmetric planar bodies homothetic to their convex bodies of flotation: local rigidity and C² limits as the
  density tends to one half"; Author "Curated by Paata Ivanisvili"; Subject, Keywords, Creator, Producer empty; 22 pages.
- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 44) — correct. The companion item [Iv] in the
  bibliography also carries "Curated by Paata Ivanisvili" (as in version 1).
- Acknowledgment (heading l. 932, text l. 933): a single line, unchanged from version 1. It is the only place in `main.tex` and
  in the PDF text where software tools are named (see F).
- `code/` rerun from a /tmp copy at nice 10: `constants_local.py` (md5 78232b26…) output byte-identical to
  `constants_local_output.txt` (md5 4f4b5c08…), "all checks passed"; `test_radon.py` output byte-identical to
  `test_radon_output.txt`. md5s of the three version-1 files in `code/` are as in the version-1 record (`geom.py`
  134ba50a…, `test_radon.py` c0e55144…, `test_radon_output.txt` 261cb282…).
- The script checks the arithmetic of the constants from their stated definitions; whether those definitions are the right
  bounds is checked by hand in C below.

**A: PASS.**

---

## B. Literature, credit and bibliography

- **[ANRSY, Theorem 1.1].** I reopened the journal text (`data/pdf/P144.txt`, l. 74–76, p. 94). The quotation in §1.1 (l. 74) is
  word for word: "For every compact interval I ⊂ (0, ½), there exists γ > 0 such that if K^D = λK for some D ∈ I and λ > 0,
  K ⊂ ℝ² is origin-symmetric, and (1 − γ)B ⊂ K ⊂ (1 + γ)B, then K is an ellipse." Corollary 1.7 uses it exactly so:
  I = [D₀, 23/50] is a compact subinterval of (0, ½); K′ = AK is origin-symmetric with K′^D = λK′; and
  ‖h_{K′} − 1‖ < γ_I gives (1 − γ_I)B ⊂ K′ ⊂ (1 + γ_I)B (outer inclusion from h_{K′} < 1 + γ_I, inner by the separation argument
  written in the proof). No hypothesis of the theorem is weakened or strengthened.
- **Multipliers.** [ANRSY, p. 101] defines c(α) = min over even k ≥ 4 of (cos α − sin kα/(k sin α))², and p. 103 (text l. 609)
  gives μ_k(α) = cos α − sin(kα)/(k sin α). This is the μ_k of Lemma 5.4(a) and Remark 6.1. I re-derived the relation
  m_k = cot β · μ_k(π/2 − β) with β = arcsin λ: for even k, sin(k(π/2 − β)) = −(−1)^{k/2} sin kβ, so
  μ_k(π/2 − β) = sin β + (−1)^{k/2} sin kβ/(k cos β) = tan β · m_k. The attribution is accurate: §1.5 says the m_k "are those
  computed by Alfonseca, Nazarov, Ryabogin, Stancu and Yaskin [ANRSY, p. 103], multiplied by cot β", and that "the lower
  bounds of Lemma 5.4(b) are elementary"; Lemma 5.4(a) and §1.4 say the same. The lower bounds are not in [ANRSY]; they are
  proved in the paper.
- **Credits.** The new sentences of §1.5 match what the proofs use:
  - Corollary 1.7 "uses the local rigidity theorem [ANRSY, Theorem 1.1] for compact subintervals of (0, ½), exactly as
    stated";
  - Lemmas 5.6 and 5.7 "are standard";
  - Theorem 1.5 and Corollaries 1.6–1.7 "are new as far as we can tell".
  The sign condition comes from the paper's own Lemma 4.1 (version 1), as §1.4 explains. The version-1 credits are unchanged.
- **Bibliography.** It has 16 items and is unchanged from version 1 (outside the diff). Both version-1 audits checked it, and no
  new reference is needed. John's theorem, Blaschke selection, Arzelà–Ascoli, Faà di Bruno and Leibniz are used without
  citation, as in version 1. That is acceptable.
- **My own literature search** (arXiv API and a general paper search, queries on flotation/floating body + homothety,
  "homothety conjecture", Ulam floating body, Radon curves + floating, and works citing [ANRSY]; most recent first). I found
  nothing that overlaps Theorem 1.5 or Corollaries 1.6–1.7.
  - The recent related items are [Za] (arXiv:2507.11850), [FRSY] (arXiv:2610.10229, section functions) and [RMS] (Concordia
    repository, Feb 2026). All three are already cited.
  - Further items are a 2026 preprint on Ulam's floating-body problem (rigidity in every direction, a different problem) and an
    isoperimetric preprint on Fourier zeros of symmetric bodies (arXiv:2609.10517, unrelated).
  - None treats densities D → ½ for the convex body of flotation beyond what the paper cites.
- **The 2026 survey (novelty risk flagged in STATUS item 9).** M. A. Alfonseca, D. Ryabogin, A. Stancu, V. Yaskin, "On
  flotation, stability and related questions: a survey", in *New Probes into Discrete and Convex Geometry* (J. Pach, G. Tóth,
  eds.), Bolyai Society Mathematical Studies 32.
  - I located it bibliographically in four places: [Za] cites it as "submitted, 2024"; [RMS] (Feb 2026) and an author's CV as
    "to appear"; a 2026 preprint as "2026, to appear".
  - I found no open text (no arXiv version), so **I could not read it either.**
  - Evidence against overlap:
    - its 2024 submission predates the journal version of [ANRSY];
    - [RMS] (Feb 2026, same circle of authors) summarises the state of the planar homothety conjecture as [ANRSY]'s local
      result and asymmetric counterexamples, and its own result is in the small-density regime;
    - nothing in the citing literature mentions a uniform-in-D result.
  - The paper's hedge "new as far as we can tell" (§1.5) is the right wording. The risk is small but nonzero and should stay
    recorded in STATUS (it is).

**B: PASS.**

---

## C. Independent re-derivation of the new core

I re-derived each step below from the definitions in §§2–5 before comparing with the paper's text. My numerical checks
(Section D) were written independently of `code/` and of the upstream code.

**C1. Exact factorisation Φ_λ − Φ₀ = λ²𝓔_λ (Lemma 5.3(a)).**
- Setting:
  - Φ_λ(θ) = ½∫₀^h ℓ(θ, λv) dv;
  - ℓ(θ, ·) is even (origin symmetry) and C² on (−h, h) (Lemma 3.1, extended);
  - Φ₀ = ½hℓ(θ, 0) = hρ(θ + π/2).
- Derivation:
  - Taylor with integral remainder and ∂_uℓ(θ, 0) = 0 give ℓ(θ, λv) − ℓ(θ, 0) = ∫₀^{λv}(λv − u)∂²_uℓ(θ, u) du;
  - substitute u = λw and use Fubini (∫_w^h (v − w) dv = (h − w)²/2);
  - this gives Φ_λ − Φ₀ = λ²·¼∫₀^h (h − w)²∂²_uℓ(θ, λw) dw = λ²𝓔_λ, exactly, for every λ ∈ (0, 1);
  - λw ≤ λh < h keeps the integrand inside the domain where ℓ is C².
- The new clause of Lemma 3.1, sin(β₊ − θ) ≥ (r − |u|)/R, is right. With x(β₊) = ue(θ) + be′(θ),
  r ≤ h(β₊) = u cos(β₊ − θ) + b sin(β₊ − θ) and b ≤ R.

**C2. Sign condition at positive λ (Lemma 5.5(b)).**
- For a solution, Φ_λ ≡ c (Proposition 2.4), so F = Φ₀ = c − λ²𝓔_λ exactly.
- Lemma 4.1 (F∘ψ ≤ F, proved in version 1 for every body in 𝒦 with the stated regularity, not only for Radon bodies) gives
  λ²(𝓔∘ψ − 𝓔) ≥ 0, hence 𝒢 ≥ 0.
- No linearisation is involved, and the step is valid for every λ > 0. I checked that Lemma 4.1's hypotheses hold for K = K₁
  under the standing assumptions (K ∈ 𝒦(9/10, 11/10, 9/10, 11/10) by Lemma 5.1(ii)).

**C3. Integral identity (Lemma 5.5(a)) and the L¹ bound (Lemma 5.5(c)).**
- ψ is an increasing C¹ bijection with ψ(θ + π) = ψ(θ) + π, and 𝓔 is π-periodic. Hence ∫₀^π 𝓔(ψ)ψ′ = ∫₀^π 𝓔 and
  ∫₀^π (1 − ψ′) = 0, which gives the identity for every θ₀.
- osc 𝓔 ≤ (π/2)‖𝓔′‖: the maximum and minimum points of a π-periodic function are within π/2 of each other modulo π.
- Together with ψ′ ≥ 9/11 and 𝒢 ≥ 0 this gives ‖𝒢‖_{L¹(0,π)} ≤ (11/9)·π·(π/2)‖𝓔′‖‖1 − ψ′‖ ≤ (11π²/18)c′_𝓔c_ψ1 a₂a₃,
  with C_𝒢 ≈ 1358.04 < 1359 (F4 applied).
- The remark after the lemma (without (b), ∫𝒢ψ′ does not control ‖𝒢‖_{L¹}) is correct. On k ≡ 2 (mod 4) the linear part of 𝒢
  at the disc has Fourier coefficients −2λ⁻²m_k f̂_k, of size ≍ |f̂_k|, while ∫𝒢ψ′ is quadratic in f. The term
  𝓔∘ψ − 𝓔(· + π/2) is quadratic.

**C4. Multipliers (Lemma 5.4).**
- (a): β = arcsin λ, so arccos λ = π/2 − β. This gives m_k = cos β + (−1)^{k/2} sin kβ/(k sin β), m_{±2} = 0, and the relation to
  μ_k (see B).
- (b), k ≡ 0 (mod 4):
  - if kβ ≤ π, then m_k ≥ cos β ≥ √3/2;
  - if kβ > π, then k sin β ≥ (3/π)kβ > 3 (concavity of sin on [0, π/6]), so m_k > √3/2 − 1/3 ≈ 0.5327.
- (b), k ≡ 2 (mod 4), k ≥ 6:
  - m_k = (β/sin β)[sinc 2β − sinc kβ];
  - −sinc′(x) = x∫₀¹σ² sinc(xσ) dσ ≥ x/π² on (0, π], since the integral decreases in x and equals π⁻² at π;
  - integrating gives sinc 2β − sinc kβ ≥ (k² − 4)β²/(2π²) ≥ 16β²/π² ≥ 16λ²/π²;
  - the case kβ > π uses 0.53 ≥ 2.12λ² > (16/π²)λ² for λ ≤ ½.
- (c): ∂_sℓ(θ, u; 0) = [f(θ + arccos u) + f(θ − arccos u)]/√(1 − u²) by π-periodicity. With a = arccos(λv),
  ½∫₀¹ 2cos(k arccos λv)/√(1 − λ²v²) dv = (sin(kπ/2) − sin(k arccos λ))/(kλ), so 𝓛_λe^{ikθ} = m_k e^{ikθ}.
  Also ∂_sΦ₀ = f + f(· + π/2), whose coefficient is (1 + i^k)f̂_k.

**C5. Chord and functional bounds (Lemmas 5.1–5.3; flagged item 3, the writer's rewrite of §§5.2–5.9).**
- Lemma 5.1 (segment K_s, s ∈ (−¼, 5/4)): (i) and (ii) follow from |s|‖f‖_{C⁴} ≤ 1/8 and (S3).
- Lemma 5.2(a)–(c), with S = sin(β − θ), C = cos(β − θ), P = 𝗋_s(β), ζ = f(β)C − f′(β)S:
  - b = h_s(β)S + h_s′(β)C;
  - ∂_sβ = ζ/(PS) and ∂_θβ = b/(PS), from G(β) = ⟨x_s(β), e(θ)⟩ = u and the implicit function theorem;
  - ∂_sb = f(β)/S and ∂²_sb = −ζ²/(PS³);
  - ∂_ub = −C/S and ∂²_ub = Ξ = −1/(PS³);
  - S ≥ σ₀ for |u| ≤ u₀, and S ≥ σ_* = 9/11 at u = 0, both from (r − |u|)/R with r = 9/10, R = 11/10.
- Lemma 5.2(d), steps 1–8: each step uses only a₀ ≤ a₁ ≤ a₂ ≤ a₃ ≤ 1/10 and Lemma 5.1(ii). Checked line by line:
  - S ≥ σ₀ = 3/5, from the exact lower bound 34/55 at |u| ≤ u₀ = 11/50;
  - Q_− = (9/10)σ₀³ = 243/1250 ≤ Q = 𝗋S³;
  - the c₁, …, c₉ recursion, including c₇ = c₄ + 6c₁c₃ + (33/5)c₁² + (33/10)c₅ and c₉ = Q_−⁻²(1 + c₈/10 + 33c₈/10);
  - Ξ₀, Ξ₁, Ξ₂.
  All entries of Table 1 follow from these definitions. My independent recomputation (D3) agrees, and so does the comparison
  with both upstream constant files (see G).
- Lemma 5.3(b)–(e):
  - Leibniz differentiation under the integral, with boundary terms at v = h, and |λv| ≤ λH ≤ (1/5)(11/10) = u₀;
  - c_Φ = 4/15 + 2/σ₀ + (11/10)Q_−⁻¹ = 11249/1215;
  - c_𝓔 = (11/10)Ξ₀ + (121/100)Ξ₁ + (1331/6000)Ξ₂, from ∫₀^H (H − v)^j dv = H^{j+1}/(j + 1) with H ≤ 11/10;
  - c′_𝓔 = (121/200)Ξ₀ + (1331/6000)c₉;
  - ψ bounds: c_ψ0 = (9σ_*/10)⁻¹ = 110/81, c_ψ1 = 2c_ψ0, ψ′ ≥ σ_* = 9/11.
  All are correct.
- My numerical test bodies (D4) respect every bound of Lemmas 5.2(d) and 5.3. The largest ratio of actual value to bound is
  0.646.

**C6. Proof of Theorem 1.5(a) (§5.8).**
- Step A: 0 = m_k f̂_k + (N_Φ)^_k, with ‖N_Φ‖ ≤ ½c_Φa₁². Hence |f̂_k| ≤ c_Φa₁²/(2(√3/2 − 1/3)) = C_Aa₁², C_A ≈ 8.690.
- Step B, the coefficient identity:
  - 𝓔̂_k = λ⁻²(m_k − 1 − i^k)f̂_k + (N_𝓔)^_k;
  - for k ≡ 2 (mod 4), i^k = −1, so (i^k − 1)𝓔̂_k = −2λ⁻²m_k f̂_k − 2(N_𝓔)^_k. Correct.
- Step B, the bound:
  - 𝒢 = (𝓔(· + π/2) − 𝓔) + (𝓔∘ψ − 𝓔(· + π/2));
  - Fourier coefficients of π-periodic functions are bounded by (1/π)‖·‖_{L¹(0,π)};
  - the mean value theorem with ‖𝓔′‖ ≤ c′_𝓔a₃ and ‖ψ − id − π/2‖ ≤ c_ψ0a₁ (Lemma 5.3(c), (e)) gives
    (2m_k/λ²)|f̂_k| ≤ (1/π)C_𝒢a₂a₃ + c′_𝓔a₃·c_ψ0a₁ + c_𝓔a₃² ≤ C_Ba₃²;
  - C_B = C_𝒢/π + c′_𝓔c_ψ0 + c_𝓔 ≈ 4588.39;
  - with 2m_k/λ² ≥ 32/π² this gives |f̂_k| ≤ (π²/32)C_Ba₃² ≈ 1415.17a₃².
- Hence |f̂_k| ≤ C_F‖f‖²_{C³} with C_F ≈ 1415.17 < 1416 for all k ∉ {0, ±2} (odd modes vanish by π-periodicity).
- Lemma 5.7 (interpolation):
  - |f̂_k| ≤ min{a, Γ|k|^{−M}};
  - with the sum norm, ‖f‖_{C³} ≤ Σ_{j≤3}Σ_{|k|≥4}|k|^j|f̂_k| ≤ 8Σ_{n≥4} n³ min{a, Γn^{−M}};
  - splitting at n₀ = (Γ/a)^{1/M} gives 8(2 + 1/(M − 4))a^{1−4/M}Γ^{4/M}, which is 17.6 for M = 9. Correct.
- Step C: 1 ≤ 309.76·C_F·a^{1/9}Γ^{8/9} ≤ 309.76·1416·2·10⁻⁶ = 0.8772 < 0.88, a contradiction. The threshold 1/(17.6²C_F) is
  2.2812·10⁻⁶ > 2·10⁻⁶.
- **Finding (required fix R1, Section H):** the argument also closes for M = 8.
  - Lemma 5.7 with M = 8 gives ‖f‖_{C³} ≤ 18a^{1/2}Γ^{1/2}, so a ≤ C_F·324·aΓ. If a > 0, then 1 ≤ 324·1416·2·10⁻⁶ = 0.9176, a
    contradiction (threshold 2.1809·10⁻⁶ > 2·10⁻⁶).
  - Steps A and B need only ‖f‖_{C⁴} ≤ 1/10, and Lemmas 5.6–5.7 are stated for M ≥ 4 and M ≥ 5.
  - So Theorem 1.5 and Corollaries 1.6–1.7 hold verbatim with C⁸ (and C₈) in place of C⁹. The exponent is 2(1 − 4/M) ≥ 1 for
    M ≥ 8, and for M ≤ 7 one gets only an upper bound on a.
  - §6.5 (l. 914) states the opposite: "closes only if 2(1 − 4/M) > 1, that is, M > 8". l. 920 and l. 930 then call m = 8 open.
    These statements are false, though no theorem is affected (the theorems are stated with C⁹, which is weaker). The same
    error is in constructor B (*Why M = 9*) and was passed by hostile B; the paper inherited it.

**C7. Normalisation (Lemma 5.6), Theorem 1.5(b), λ-range.**
- The degree argument holds:
  - Υ(z), the index-2 coefficient of h_{e^{Y_z}L}, satisfies |Υ − Υ₀| ≤ e^{|z|}‖f₁‖, with Υ₀(z) = g₂(|z|)z̄/|z| and
    g₂(ν) ≥ sinh 2ν/(4e^ν) ≥ ν/(2e^ν) (I rechecked g_ν + √cosh 2ν ≤ 2e^ν);
  - on |z| = ϱ = 3‖f₁‖ ≤ 0.18, |Υ − Υ₀| ≤ ϱe^ϱ/3 < ϱ/(2e^ϱ) ≤ |Υ₀| because e^{0.36} = 1.433 < 1.5;
  - Υ₀ has winding number −1, so Υ has a zero with |z| < ϱ, which gives ‖Y‖ < 3‖f₁‖ ≤ 3η (F3 applied);
  - t = π/∫₀^π h_{e^YL}, with t⁻¹ ≥ e^{−0.18}·0.94 = 0.785 > 0.78, so t < 1.29;
  - f = t(h_{e^YL} − 1) + (t − 1) gives ‖f‖_{C^M} ≤ 2.6C‴_Mη, with C‴_M from the two real-analytic maps of Step 4, Faà di Bruno
    and Leibniz.
- C_M is not computed, and the paper says so (§1.3, after Lemma 5.6).
- Proof of (b):
  - η < γ ≤ 0.06 gives ‖f‖_{C⁹} ≤ C₉η < 2·10⁻⁶;
  - (9/10)B ⊂ K′ ⊂ (11/10)B;
  - Proposition 2.6(b) gives λ < π(11/9)²(½ − D) < 121π/2025 = 0.18772 < 1/5 for D > 23/50 = ½ − 1/25;
  - (a) then gives K′ = B, so K = A′⁻¹B is an ellipse centred at the origin.
- The range (23/50, ½) and ε = 1/25 now match (F1 applied).

**C8. Corollary 1.6 (flagged item 2: hostile-only).**
- The first paragraph (C⁹ comparison with E = TB):
  - eigenvalues of T lie in [r/2, 2R] because ‖h_K − h_E‖ < r/2;
  - h_{T⁻¹K}(θ) − 1 = |T⁻¹e(θ)|(h_K − h_E)(θ_T), with smooth dependence on T in a compact set;
  - Leibniz and Faà di Bruno then give the bound.
- The quantifier order holds: η < min{r/2, γ/C}, then ε₁ from Corollary 1.4 (m = 9), then ε = min{ε₁, 1/25}. Corollary 1.4
  needs m ≥ 2; m = 9 is fine.
- **VALID.** Its use of Corollary 1.4 (hence Theorem 1.1) is stated (F2 applied).

**C9. Corollary 1.7.**
- The case split D > 23/50 / D ∈ [D₀, 23/50] holds.
- Sup-norm closeness ⇒ (1 ± γ_I)B inclusions, as in B. γ(D₀) = min{γ, γ_I}.
- **VALID.**

**C10. Paragraph after Problem 6.4 (deduced claim, flagged item 5).**
- K₀ = TB, and the first paragraph of the proof of Corollary 1.6 with C² in place of C⁹ applies to A_nK_n (r, R uniform for large
  n). Convergence in C⁹ plus D_n → ½ > 23/50 then gives an ellipse for large n.
- Correct. With R1 the "gap" is convergence in C² but not in C⁸; the C⁹ wording stays true (see H, optional O1).

**C11. Remark 6.5 (single-source outline).**
- It is explicitly labelled "which we only outline and do not claim … We have not checked all details of this route, and nothing
  in this paper depends on it". The identity is attributed in STATUS to blind B, with the writer's hand check.
- I re-derived the identity:
  - κ[z] = det(z′, z″)/det(z, z′)³ is invariant under increasing reparametrisations;
  - κ[x] = 𝗋²/(𝗋h)³ = 1/q;
  - with y = (F/h)e′ = x∘ψ, writing g = F/h: det(y, y′) = g² and det(y′, y″) = g² + 2g′² − gg″ = F²𝗋(1 + e₁)/h³;
  - hence q(q∘ψ) = F⁴/(1 + e₁), and 1 + e₁ > 0 since det(y′, y″) = ψ′³𝗋(ψ)² > 0.
- The remark is adequately labelled as an outline resting on one derivation. No change is needed (O6).

**C: PASS WITH FIXES** (all theorems and corollaries correct; the §6.5 claim "M > 8 is needed" is false, R1).

---

## D. Numerical spot checks (own code, `code_audit2_v2/`, double precision, nice 10)

- **D1 `check_multipliers.py` → `.txt`.** Grid λ ∈ (0, ½] (linear plus geometric down to 10⁻⁶), even k up to 4000.
  - The two closed forms of m_k agree to 5·10⁻¹⁰.
  - min m_k over k ≡ 0 (mod 4) is 0.6495 (k = 8, λ = ½), against the bound 0.5327.
  - min m_k/λ² over k ≡ 2 (mod 4), |k| ≥ 6 is 2.969 (k = 14, λ = ½), against 16/π² = 1.6211.
  - m₆/λ² → (k² − 4)/6 = 16/3 as λ → 0 (50-digit check). In double precision the naive formula cancels catastrophically, giving
    −85.7 at λ = 10⁻⁶, so the code uses the sinc form.
  - 121π/2025 = 0.18772 < 0.188.
- **D2 `check_functionals.py` → `.txt`.** An independent implementation (Newton for β₊, 60-point Gauss–Legendre) of Φ_λ, Φ₀
  and 𝓔_λ on bodies h = 1 + Σ(A cos kθ + B sin kθ).
  - Factorisation: |Φ_λ − Φ₀ − λ²𝓔_λ| ≤ 1.03·10⁻¹⁴ on a body far from the disc (mode-2 amplitude 0.13, plus modes 4 and 6),
    λ = 0.6, 0.3, 0.1, 0.01.
  - Linearisation at the disc: dΦ_λ = m_k cos kθ, dΦ₀ = (1 + i^k)cos kθ, d𝓔 = λ⁻²(m_k − 1 − i^k)cos kθ, errors ≤ 7·10⁻⁷ for
    k = 4, 6, 8, 10, 14 and λ = 0.2, 0.05.
  - min(F − F∘ψ) = 2.5·10⁻⁹ ≥ 0 (Lemma 4.1 on a non-solution).
  - Lemma 5.5(a) holds to 8·10⁻¹⁸ for two θ₀, and the ψ′ formula matches finite differences to 5·10⁻¹⁰.
- **D3.** My recomputation of Table 1 from the stated definitions:
  - floating point in `check_functionals.py` part 4: c₉ = 359.6746, Ξ₂ = 17149.188, c_Φ = 9.2584 (= 11249/1215), c_𝓔 = 4043.532,
    c′_𝓔 = 82.900;
  - by hand from these: C_𝒢 = 1358.04, C_A = 8.690, C_B = 4588.39, C_F = 1415.17.
  All agree with Table 1 to the printed digits.
- **D4.** Four random test bodies with ‖f‖_{C⁴} = 1/10 and a₀ … a₃ spread over two decades.
  - Every bound of Lemmas 5.2(d)/5.3 holds: the largest actual/bound ratios are ∂_ub 0.615 and ψ − id − π/2 0.646.
  - S/σ₀ ≥ 1.62 and ψ′/σ_* ≥ 1.21.
- **D5 `check_M8.py` → `.txt`.**
  - M = 8: the constant is 18, the exponent is exactly 1, and the argument closes for Γ < 2.1809·10⁻⁶.
  - M = 9: 2.2812·10⁻⁶.
  - M = 7: no contradiction (exponent 6/7).
  - This supports R1.

**D: PASS.**

---

## E. Consistency with version 1

- **Diff.** I diffed version-1 `main.tex` (final commit 97a8c8df, md5 fc13e059…, 607 lines) against version 2 (990 lines), with
  the output to `/tmp` read in pieces.
  - The changes are exactly those of STATUS "what changed and where": title and pdftitle; three new macros; abstract; §1.3
    (Theorem 1.5, Corollaries 1.6–1.7, explanatory paragraphs); new §1.4 paragraph; §1.5 sentences; §1.6; §1.7; the Lemma 3.1
    clause; §5.1 heading; §§5.2–5.9; the §6.1 sentence; the Remark 6.1 paragraph; the §6.5 rewrite.
  - Unchanged: the rest of §§2–4, running head, author line, acknowledgment, bibliography.
  - The version-1 paragraph after Problem 6.3 (the Fix E reduction) now forms the first paragraph of the proof of Corollary 1.6.
  - I spot-checked the STATUS line numbers (l. 153, 159, 162, 323, 481, 523–858, 867, 905–930); they are right.
- **Numbering.** I built version 1 in `/tmp` (13 pp.) and compared the label tables of both `.aux` files.
  - All 44 version-1 labels keep their numbers, e.g. Theorem 1.1, Corollaries 1.2–1.4, Proposition 2.6, Lemma 3.1, Lemma 4.1,
    Remarks 6.1–6.2, Problem 6.3.
  - The 24 new labels are: Theorem 1.5, Corollaries 1.6–1.7, §§5.1–5.9, Lemmas 5.1–5.7, equations (5.1)–(5.2), Table 1,
    Problem 6.4, Remark 6.5. This is exactly the STATUS numbering map.
- **Cross-references.** The log reports no undefined references or citations, and the PDF text contains no "??". Every \ref I
  followed while re-deriving the new text (§§1.3–1.7, 5.2–5.9, 6.1, 6.5) points to the intended item.
- **Overclaiming.**
  - The abstract, §1.3, §1.5 and Corollaries 1.6–1.7 claim exactly what is proved. Specifically:
    - (23/50, ½) and ε = 1/25;
    - γ absolute but not explicit;
    - "The proof of Theorem 1.5 does not use Theorem 1.1", and for Corollary 1.6 "its proof uses Corollary 1.4, and hence
      Theorem 1.1";
    - novelty "as far as we can tell".
  - §1.6 and the open problems keep Question (Q), C² rigidity and non-smooth Radon limits open, which is correct.
  - Problem 6.3 is kept with its version-1 statement and is followed by its answer. That is acceptable.
  - **One inaccuracy:** §6.5 says the interpolation needs M > 8 (l. 914) and lists m = 8 among the open cases (l. 920, 930).
    It is false (C6); see R1.
  - The phrase "C² but not C⁹" in §1.6 (l. 159) and §6.5 (l. 930) remains true but becomes non-sharp after R1 (optional O1).

**E: PASS WITH FIXES** (R1).

---

## F. Name scan

- **Scope.** A case-insensitive scan for about 45 company, lab, product and software-tool names, plus generic terms, and an
  e-mail regex, over:
  - `main.tex` and the text of `main.pdf`;
  - `code/constants_local.py` and its output;
  - the "Version 2" part of `STATUS.md`;
  - this report and `code_audit2_v2/`.
- `main.tex` and the PDF text: the only hits are on the acknowledgment line (l. 933). There are no e-mail addresses.
- The author line reads "Curated by Paata Ivanisvili". It appears as the title author, in the running head on the even pages and
  in item [Iv].
- The PDF metadata has empty Creator and Producer fields, and the file contains no engine banner.
- `code/constants_local.py`: the only hit is the programming-language name in its usage line. The output has none.
- STATUS "Version 2": only generic words (version-control verbs in the "no write operations" sentence, the word naming the
  category searched for in the name-search sentence, a matrix macro, "Mathematical" in the survey's series title, and the
  script's run command). No company names and no e-mail addresses.
- Table 1's caption and §6.4 name the paper's own scripts by file name, as version 1 did. That is not a tool mention.
- This report and `code_audit2_v2/`: no company names and no e-mail addresses. The library imports in my scripts are code, not
  prose.

**F: PASS.**

---

## G. `STATUS.md` "Version 2", item by item

- **"Everything above this heading (415 lines, md5 b2fec605…) is unchanged."** True: the first 415 lines of the current file
  have md5 b2fec6052578df270d31a0a00737043b, identical to `STATUS.md` at the final version-1 commit 97a8c8df.
- **Files.**
  - Version 2: md5s and 990 lines, true.
  - Version 1: `main.tex` fc13e059… (607 lines), `main.pdf` 0e79ef47…, 13 pp., true (git and my rebuild).
  - `git diff --stat 97a8c8df c2d59a59 -- paper/flotation-homothety/` touches only `main.tex`, `main.pdf`, `STATUS.md`
    (append-only) and the two new `code/` files.
  - `REVISIONS.md`, both version-1 audits, `code_audit1/`, `code_audit2/` and the three version-1 code files are unchanged.
  - New-code md5s 78232b26…/4f4b5c08… are true.
- **Title, running head, author line, acknowledgment, bibliography** (16 items, none new): true (A, E, F). The new title
  describes both parts of the paper accurately (flagged item 1: fine).
- **Build**: true (A). **Name search**: true (F).
- **Answer and scope** ("N123 stays PARTIAL (stronger)"): agrees with the coordinator's second-pass verdict in
  `targets/flotation-homothety/AUDIT.md`.
- **Sources.**
  - All six md5s match: `AUDIT.md` 08023cdf…, `constructor_B.md` 607831ba…, `audit_hostile_B.md` 8ba79e30…,
    `blind_reconstruction_B.md` 6f9bf950…, `code_B/constants.txt` eb4a651b…, `code_hostile_B/constants_hostile.txt` a0b42f2b….
  - "Every value in Table 1 agrees with both files to the printed digits": true (checked entry by entry).
- **Results table.** The statuses agree with the coordinator's verdict. Corollary 1.6 was hostile-only; my C8 is now a second,
  independent check.
- **What changed / numbering map**: true (E).
  - The bullet "why the proof needs m = 9 (M > 8 in Lemma 5.7)" (STATUS l. 538) records the false statement of R1 and should be
    updated with it.
- **Hostile fixes F1–F4 and the optional sentence**: all applied.
  - F1: l. 129, the abstract and §1.3.
  - F2: l. 133, l. 143, §5.2.
  - F3: l. 752, ‖Y‖ ≤ 3η.
  - F4: l. 732, C_𝒢 < 1359.
  - Sum norm: §5.2.
- **Flagged items.**
  1. Title: fine.
  2. Single-verifier items: Corollary 1.6 re-derived (C8), VALID.
  3. Writer's rewrite of §§5.2–5.9: every listed point rechecked (C3–C7). Lemma 5.2(d) steps 2–8, the boundary terms and
     λH ≤ u₀, Lemma 5.4(b)–(c), osc 𝓔 ≤ (π/2)‖𝓔′‖, the coefficient identity, the degree argument and the Step C arithmetic are
     all correct.
  4. Generalised statements:
     - Lemma 5.3(a) for all of 𝒦 and λ ∈ (0, 1): correct (C1);
     - the Lemma 3.1 clause: correct (C1);
     - the remark after Lemma 5.5: correct (C3);
     - the threshold sentence (2.28·10⁻⁶): correct;
     - the §1.4/§6.1/Remark 6.1 wording, including "loses a factor λ⁻² … unless the quadratic remainder carries a factor λ²":
       correct.
  5. Deduced claims:
     - "every ε ∈ (0, ½) is admissible for m = 9" is Corollary 1.7: correct;
     - the paragraph after Problem 6.4: correct (C10);
     - the proof of Corollary 1.7: correct (C9);
     - "the remaining gap is convergence in C² but not in C⁹" is true but, after R1, the sharp statement is C⁸ (O1).
  6. Remark 6.5: adequately labelled as an unclaimed outline. The identity was re-derived (C11).
  7. C₉ not explicit: the paper says so (§1.3 and after Lemma 5.6).
  8. "An earlier version of this paper": acceptable.
  9. Citations: the ANRSY quote and μ_k are correct (B). I could not read the survey either (B); the residual risk is correctly
     recorded.
  10. Audit trail: accurate (E).
- **Code**: true (A). The rerun is byte-identical, and the listed checks are those printed by the script; all pass.
- **Status** "awaiting two independent paper audits": correct at the time of writing.

**G: PASS** (STATUS l. 538 to be updated with R1).

---

## H. Required fixes and optional suggestions

### Required

**R1 (§6.5, l. 914, l. 920, l. 930; and `STATUS.md` l. 538): M = 8 also closes the interpolation.**
- With M = 8, Lemma 5.7 gives ‖f‖_{C³} ≤ 18a^{1/2}Γ^{1/2}, and Step C gives a ≤ 324·C_F·Γ·a, so a = 0 for Γ ≤ 2·10⁻⁶
  (324·1416·2·10⁻⁶ = 0.9176 < 1). Hence the paper's own proof gives Theorem 1.5 and Corollaries 1.6–1.7 with C⁸ (C6, D5).
- The theorems as stated (C⁹) are unaffected. Three sentences in §6.5 are false and must change.

(a) l. 914, old:
```
The value $m=9$ comes from the proof. The second derivative $\partial_s^2\cE_\lambda$ involves $\rc_f'=f'+f'''$ (Lemma~\ref{lem:chordseg}(d)), so Steps~A and~B of Section~\ref{ss:proofB} bound the Fourier coefficients by $\nrm f_{C^3}^2$, and the interpolation of Lemma~\ref{lem:interp} closes only if $2(1-\frac4M)>1$, that is, $M>8$.
```
new:
```
The value $m=9$ comes from the proof. The second derivative $\partial_s^2\cE_\lambda$ involves $\rc_f'=f'+f'''$ (Lemma~\ref{lem:chordseg}(d)), so Steps~A and~B of Section~\ref{ss:proofB} bound the Fourier coefficients by $\nrm f_{C^3}^2$, and the interpolation of Lemma~\ref{lem:interp} closes exactly when $2(1-\frac4M)\ge1$, that is, $M\ge8$. For $M=8$, Lemma~\ref{lem:interp} gives $\nrm f_{C^3}\le18\,a^{1/2}\Gamma^{1/2}$, so Step~C gives $a\le324\,C_F\,\Gamma\,a$, which forces $a=0$ because $324\cdot1416\cdot2\cdot10^{-6}<0.92$. Hence Theorem~\ref{thm:local} and Corollaries~\ref{cor:rigid} and~\ref{cor:uniform} remain true with $C^8$ in place of $C^9$ (with $C_8$ in place of $C_9$, and with $m=8$ in Corollary~\ref{cor:rigid}).
```

(b) l. 920, old: `Any $m<9$ would be of interest.` new: `Any $m<8$ would be of interest.`

(c) l. 930, old: `local rigidity near ellipses in $C^m$ with $m<9$ (in particular $m=2$)` new:
`local rigidity near ellipses in $C^m$ with $m<8$ (in particular $m=2$)`

(d) `STATUS.md` l. 538, old: `- why the proof needs m = 9 (M > 8 in Lemma 5.7).` new:
`- why the proof needs M ≥ 8 in Lemma 5.7 (so C⁸ also suffices; corrected after paper audit 2 v2).`
Also record R1 among the version-2 changes.

### Optional

- **O1** (§1.6, l. 159, and §6.5, l. 930): "converge to an ellipse in $C^2$ but not in $C^9$" → "… but not in $C^8$". Both remain
  true as written; after R1 the C⁸ form is the sharp gap. The same applies to STATUS flagged item 5.
- **O2** (alternative to keeping C⁹): restate Theorem 1.5, Corollaries 1.6–1.7, the abstract and §§1.3, 6.5 with C⁸.
  - Changes: Lemma 5.7 with M = 8 (constant 18), Step C "1 ≤ 324·C_F·Γ ≤ 324·1416·2·10⁻⁶ < 0.92", threshold
    1/(18²C_F) ≈ 2.18·10⁻⁶, γ = min{0.06, 2·10⁻⁶/C₈}.
  - This is a larger edit and would need a re-check by both auditors; R1 alone suffices for correctness.
- **O3** (l. 747): "Being a solution enters only through part (b), and part (b) enters only through part (c)." → "Being a
  solution enters Lemma~\ref{lem:sign} only through part (b), and part (b) is used only in the proof of part (c)."
- **O4** (abstract, l. 50): "Together with the theorem of Alfonseca et al.\ this gives, for every $D_0\in(0,\frac12)$, one
  $C^9$-neighbourhood of the ellipses that works for all $D\in[D_0,\frac12)$, and rigidity for $D$ near $\frac12$ in every
  $C^{9,\alpha}$-bounded class." The second consequence comes from the first result (Corollary 1.4), not from [ANRSY].
  Suggested: "… that works for all $D\in[D_0,\frac12)$; together with the first result it gives rigidity for $D$ near $\frac12$
  in every $C^{9,\alpha}$-bounded class."
- **O5** (notation): M denotes the C^{m,α} bound in Corollaries 1.4/1.6 and the order of differentiability in Lemmas 5.6–5.7.
  Renaming one of them would avoid the clash (cosmetic).
- **O6** (Remark 6.5): no change needed. "which we only outline and do not claim … nothing in this paper depends on it" is an
  adequate single-source label.

---

## Verdict

**PASS WITH FIXES — 1 required fix (R1, three sentences of §6.5 plus the matching STATUS line).**

- Theorem 1.5(a)–(b) and Corollaries 1.6–1.7 are correct as stated; I re-derived every step and constant independently.
- R1 corrects a false side remark that M > 8 is needed (M = 8 also works), together with the two "m < 9 open" statements that
  rest on it.
- Build, metadata, numbering, credits, bibliography and the name scan are clean.

---

## Confirmation round (version 2, revision 1)

**What was checked**
- Revision: commit 914bc551.
- md5 checked:
  - `main.tex` 1b12e5b8b302a2c87c28ec92af044cb5 (match, 990 lines);
  - `main.pdf` b735ff4080ed49bac4fbb146d51a9540 (match, 22 pp.);
  - `code/constants_local.py` 4cc6249f91f81a5122016db47ca1a937 and `code/constants_local_output.txt`
    af1135098e98a8ee0fb8fd0ec9756f2e (both as stated in `REVISIONS.md`);
  - the three version-1 files in `code/` are unchanged.
- Read: `REVISIONS.md` "Version 2, revision 1"; `git diff c2d59a59 914bc551` for `main.tex` (word diff) and for `code/`; in
  `STATUS.md` only l. 548, l. 660 and a grep for "M > 8"/"m < 9". The other auditor's report was not opened.

**(1) R1 is correctly applied, and there is no overclaim**
- The diff consists of seven single-line replacements: l. 50, 153, 747, 857, 914, 920, 930. The file still has 990 lines, as
  `REVISIONS.md` says.
- R1 texts:
  - l. 914 is my R1(a) text verbatim;
  - l. 920 ("Any $m<8$") and l. 930 ("with $m<8$ (in particular $m=2$)") are R1(b) and R1(c) verbatim;
  - `STATUS.md` l. 548 is R1(d) verbatim.
- No "M>8" or "m<9" remains in `main.tex`. The only mention of C⁸ is l. 914. The STATUS lines that still contain these strings
  are records of the change.
- Consistency with the main results:
  - Theorem 1.5, Corollaries 1.6–1.7, the abstract, §1.3 and §1.6 keep C⁹, which is weaker than what the proof gives.
  - The C⁸ statement appears only in §6.5, as a consequence of Lemma 5.7 with M = 8. It agrees with my re-derivation (C6, D5):
    constant 8(2 + ¼) = 18, Step C a ≤ 324·C_F·Γ·a, 324·1416·2·10⁻⁶ = 0.917568 < 0.92, threshold 1/(324C_F) = 2.1809·10⁻⁶.
    Lemma 5.6 (M ≥ 4), Lemma 5.7 (M ≥ 5) and Corollary 1.4 (m ≥ 2) all cover the case 8.
  - The remaining statements are mutually consistent: Problem 6.4 (C²), "Any m < 8 would be of interest", the final summary
    ("m < 8 … remain open") and the abstract ("local rigidity in C² instead of C⁹ … remain open").

**(2) The other changes are correct against my own re-derivation**
- Abstract, l. 50: my O4 text. Correct: Corollary 1.7 is Theorem 1.5 + [ANRSY, Theorem 1.1], and Corollary 1.6 is Theorem 1.5 +
  Corollary 1.4, i.e. "the first result".
- §1.4, l. 153: "λ⁻²m_k ≥ 16/π² for |k| ≥ 6". Correct, as in Lemma 5.4(b); m_{±2} = 0, and these modes are removed by the
  normalisation.
- Remark after Lemma 5.5, l. 747: my O3 text. Correct: within Lemma 5.5 only (b) uses the solution property, and (b) is used
  only in the proof of (c). Scoping the sentence to the lemma is accurate, since Step A uses Φ_λ ≡ c directly.
- Proof of Corollary 1.7, l. 857: I = [min{D₀, 2/5}, 23/50]. For D₀ ≤ 23/50 this is a non-degenerate compact subinterval of
  (0, ½) and contains [D₀, 23/50], so the rest of the proof is unchanged and correct.
- `code/constants_local.py`: only additions. The new checks are right: Cint8 = 18 and 18² = 324 exactly, the exact rational
  inequality 324·1416·2/10⁶ < 92/100 < 1, and threshold8 > 2·10⁻⁶. The docstring describes them accurately.
- Not adopted: O1 (those statements remain true), O2 (it would change the stated results) and O5 (cosmetic). The reasons are
  acceptable. O6 asked for no change.

**(3) Build, metadata, author line, acknowledgment, code**
- Fresh build in `/tmp/a2v2r1build` (only `main.tex` copied): four passes of `pdflatex` at nice 10 under timeout 600, all exit 0.
  The log has no warnings, no undefined references or citations, no over- or underfull boxes and no rerun request; the only
  matches are package names.
- PDF comparison: same size (585090 bytes), 22 pages, 66 differing bytes, all inside /CreationDate, /ModDate and /ID.
- A second fresh build with `SOURCE_DATE_EPOCH=1796774703 FORCE_SOURCE_DATE=1` has md5 b735ff40…, byte-identical to the
  committed `main.pdf`.
- Numbering: the 68 `\newlabel` entries (number and page) are identical to those of the audited version, which I rebuilt fresh
  from c2d59a59 in `/tmp/a2v2r1old`. The PDF text contains no "??".
- `pdfinfo`: the title is unchanged; author "Curated by Paata Ivanisvili"; Subject, Keywords, Creator and Producer are empty.
- The author line (l. 44) and the acknowledgment (l. 932–933) are unchanged. The acknowledgment is still the only place where
  tools are named.
- Name and e-mail scan of `main.tex`, the PDF text and the two changed code files: the only hit is the acknowledgment line.
- `code/` rerun from a /tmp copy at nice 10:
  - `constants_local.py` output is byte-identical to `constants_local_output.txt` and ends "all checks passed". This includes
    the three M = 8 checks and 324·C_F·2·10⁻⁶ = 0.9170331053.
  - `test_radon.py` output is byte-identical to `test_radon_output.txt`.

**Remark (records only, not blocking).** `REVISIONS.md` quotes the other audit as giving the survey's series volume as 33.
`STATUS.md` l. 660 and my sources (an author's CV and the Feb 2026 Concordia thesis) say 32. The paper does not cite the survey,
so this matters only for the future re-check of the survey.

**Verdict (confirmation round): PASS.** R1 is applied exactly, and the C⁸ remark is correct and consistent with the C⁹
statements, with no overclaim. The four optional corrections and the code additions are correct. The build, metadata, author
line, acknowledgment and code reruns are clean.
