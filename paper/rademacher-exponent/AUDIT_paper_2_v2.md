# Paper audit 2 — rademacher-exponent (N080), version 2

- Paper: `paper/rademacher-exponent/main.tex` / `main.pdf`, version 2 (25 pp.), commit 6a96aff8.
- md5 checked at the start of the audit: `main.tex` 2fa9321438611ef2c8d406a0de8077cb (matches), `main.pdf`
  8262ebf09d4d20726eaa3783f892bed7 (matches).
- Independent of paper audit 1 v2 (not read): neither `AUDIT_paper_1_v2.md` nor `code_audit1_v2/` was opened.
- Auditor: paper auditor 2 (version 2). Scratch files: `code_audit2_v2/`.
- **Verdict: PASS WITH FIXES — 2 required fixes** (R1: Remark 8.2(a), the case of odd N; R2: scope of the sentence "A power
  below 3 requires steps with a larger relative gain" after Problem 10.1). All main results (Theorem 1.4, Corollary 1.5,
  Lemma 8.1, Theorem 9.1, Corollary 9.2) are correct.
  Details in Section H and at the end.
- **Status: COMPLETE**

## A. Build, metadata, author line, acknowledgment

- Fresh build in `/tmp/a2v2/build` from a copy of `main.tex`: four `pdflatex -interaction=nonstopmode -halt-on-error` passes
  (nice 10, timeout 600), all exit 0. Final `main.log`: no warnings, no undefined references or citations, no over- or underfull
  boxes, "File `main.out' has not changed" (the only case-insensitive hit for "warning" is the banner line of the package
  `infwarerr`).
- 25 pages, letter size. `pdfinfo`: Title "An improved exponent in the distributional inequality for Rademacher Fourier series",
  Author "Curated by Paata Ivanisvili", Creator and Producer empty, no XMP metadata stream.
- The rebuilt PDF has the same size (611783 bytes) as the committed `main.pdf`, and the two files are identical after the
  `/CreationDate`, `/ModDate` and `/ID` entries are blanked (64 differing bytes, all in these fields);
  script `code_audit2_v2/pdfcompare.py`.
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 44); it appears on the title page and in the running
  heads of the even pages, and as the PDF Author.
- Acknowledgment: the only mention of companies or software tools in `main.tex` and in the PDF text is the required single line
  under "Acknowledgments" (line 1100), unchanged from version 1. No e-mail address occurs. (The PDF internals contain the usual
  `/PTEX.Fullbanner` entry of the TeX engine, as in version 1; this is not visible text. See optional suggestion O1.)
- `code/`: copied to `/tmp/a2v2/code` and rerun single-threaded at nice 10.
  - `check_constants.py`: 0.7 s, output identical to the committed `check_constants.txt` (30 checks, ALL PASS).
  - `check_v2.py`: 4.0 s, output identical to the committed `check_v2.txt` (24 checks, ALL PASS).
  - md5 of the committed files as in `STATUS.md`: `check_v2.py` b873a946…, `check_v2.txt` 7f961327….
  - Scope of `check_v2.py`: its test of Lemma 8.1 uses only sets that are unions of cells of Z/512, with shifts that are multiples
    of 1/512 and partitions with N dividing 512. My own tests (Section D) add sets with non-aligned rational endpoints and an
    exhaustive search on small grids.

## B. Literature, credit, bibliography

- **[NNS, Lemma C.1] (paper Lemma 4.6)**, checked in `data/src/P090/appendices_inp_file_v1_3.tex`, lines 591–691. NNS fix
  M > 1 with 1/(Mτ) ∈ ℕ and γ ∈ (0,1) (line 597); "ω-white" means m(J ∩ E_ω) ≥ γ m(J) (line 601), the same convention as the
  paper's W_γ; the statement has (C/γ)^{2n+1}[∫_{W∩E}|g − b|² + M^{2n+1}∫_W Φ²] (lines 619–629), while the proof gives M^{2n}
  (line 689). The one-interval partition M = 1/τ is used by NNS themselves (lines 772–775). Lemma 4.6 is therefore a faithful
  restatement, with ∫_W Φ² ≤ ‖Φ‖² ≤ (C₂n)^{4n}ε² from [NNS, Lemma 2.2] (`data/src/P090/Rademacher_v2b.tex`, lines 709–723:
  ‖Φ‖₂ ≤ (Cn)^{2n}ϰ). The constant of the lemma depends only on the L² Turán constant, so C_W ≥ 1 may be assumed.
- **[NNS, Lemma C.2] (Remark 8.2(b))**, lines 698–735: for γ < 1/2, μ(W ∩ E^c) ≥ Δ_{nτ}(E) − (γ + n/M); the proof bounds the black
  contribution by (nτ/(Mτ) + γ) m(B_ω) ≤ n/M + γ. Remark 8.2(b) quotes this correctly. Line 694 says the lemma is "very similar to
  Lemma 3.4" of [Na], as Remark 8.2(c) states. NNS take γ = Δ/8 and M ∈ [8n/Δ, 16n/Δ] (lines 740–745); see optional suggestion O2
  on the word "forces".
- **[Na, Ch. III, Lemma 3.4] (Remark 8.2(c))**, `data/pdf/arch_paper.tex` lines 3520–3636 (Chapter 3 runs from line 2905 to line
  4578). There the function is controlled on ℝ∖E (line 3527); J is white if μ(J∖E) ≥ γμ(J), black otherwise (lines 3536–3541); the
  lemma states μ(E∖(E + t)) ≤ μ(E_w) + (2γ + 2n/M)μ(E) for γ < 1/2 and |t| ≤ nτ (lines 3611–3616). Remark 8.2(c) reproduces this
  exactly. **Duality.** With F = ℝ∖E (the controlled set), E∖(E + t) = (F + t)∖F and E_w = W∖F, so Nazarov's inequality reads
  Δ_t(F) ≤ μ(W∖F) + (2γ + 2n/M)μ(ℝ∖F): the loss is proportional to the measure of the complement of the controlled set. Lemma 8.1
  has the same first term and losses proportional to μ(F). Calling Lemma 8.1 "a dual form" of [Na, Lemma 3.4] is accurate, and
  the credit in §1.2, §1.5 and Remark 8.2 is adequate. The refinement over [NNS, Lemma C.2] is the bound
  m((G + s) ∩ J_i) ≤ m(G ∩ J_i) + min{s, m(G ∩ J_{i−1})} for black J_i: the mass that enters a black interval from its left
  neighbour is bounded by the mass of E there, not by s.
- **[Na00] (Remark 8.7)**: the statement (n integer frequencies, m(e) ≥ 1/3, 0 ≤ q ≤ 2, normalized norms,
  e^{A′(n−1)m(𝕋∖e)}) agrees with `catalog/papers/P017.md`. The caveat that the local polynomials p^J have real frequencies and live
  on short intervals (hostile fix F5) is in the text.
- **Turán-type lemmas, Hanson–Wright, Hoeffding, Tao–Vu, Talagrand, Rudelson–Vershynin**: unchanged from version 1 (§§2–3 are
  unchanged; see Section E), and already checked by both version-1 paper audits.
- **DOIs (Crossref API, this audit)**: all nine DOIs resolve to the stated title, authors, venue, volume, issue, pages and year:
  [Na00] (Birkhäuser Basel 2000, "Complex Analysis, Operators, and Related Topics", pp. 239–246), [NNS] (St. Petersburg Math. J. 25,
  no. 3, 467–494, 2014), [HW] (42, no. 3, 1079–1083, 1971), [Ho] (58, no. 301, 13–30, 1963), [LWYY] (67, no. 1, 57–78, 2024),
  [NNS16] (25, no. 4, 759–784, 2016), [RV] (18, 1–9, 2013), [Ta] (81, 73–205, 1995), [TV] (28, no. 1, 1–23, 2006). The series
  data of [Na00] (Oper. Theory Adv. Appl. 113; editors Havin and Nikolski) are not in the Crossref record; they agree with
  `catalog/papers/P017.md`. 12 bibliography items; the only new one is [Na00].
- **Own search** (`code_audit2_v2/arxiv_search.py`, output `arxiv_search.txt`): eight arXiv API queries (Rademacher Fourier
  series; log-integrability with random; Rademacher with "distributional inequality"; Turán with Rademacher; "spreading lemma";
  random signs with logarithmic integrability; Nazarov–Nishry–Sodin; small shifts with exponential sums). No entry improves the
  exponent 6 of [NNS] or contains a gain count of the type of Lemma 8.1. The two recent abstracts mentioning log-integrability
  (2510.06161, character sums and Littlewood polynomials; 2102.09653, real zeros of random trigonometric polynomials) concern other
  problems. Combined with the citation search recorded in `targets/rademacher-exponent/audit_hostile.md` (about thirty citing
  works, none improving 6), "new as far as we can tell" for
  Theorem 1.4, Corollary 1.5, Lemma 8.1, Lemma 8.3 and Theorem 9.1 is justified.

## C. Independent re-derivation of the new core

I worked through every proof of §§8–9 and the new parts of §§1, 4, 7 and 10 line by line, writing my own versions. Summary of
the steps I re-derived, with the points that need care.

**Lemma 8.1 (correct; sharp).** Fix ω and put G = E_ω. Then (G + s)∖G ⊂ (W∖G) ∪ ⋃_{J black}((G + s) ∩ J). For a black
J_i = [a, a + 1/N) and 0 ≤ s ≤ 1/N, (G + s) ∩ J_i = (G ∩ [a − s, a + 1/N − s)) + s and [a − s, a) ⊂ J_{i−1}, so
m((G + s) ∩ J_i) ≤ m(G ∩ J_i) + min{s, m(G ∩ J_{i−1})}. Summing over black i (the map i ↦ i − 1 is injective mod N) gives
m(G ∩ B) + Σ_i min{s, m(G ∩ J_i)}. At most N m(G)/β indices have m(G ∩ J_i) ≥ β/N; they contribute at most sN m(G)/β. The
remaining intervals are β-black and contribute at most m(G ∩ (B_β)_ω). Integration over ω gives the lemma; measurability is as
in NNS (the white set is a finite union of measurable rectangles). For N = 1 the black contribution is m(G) = m(G ∩ B) if 𝕋 is
black and 0 otherwise. Both equality cases of Remark 8.2(a) are correct (exact checks in Section D). **But** the last sentence,
"So the last term cannot be omitted when N ≥ 2", is justified by the example only for even N. It is true for every N ≥ 2:
E = Ω × J₀ with γ = β = 1 and 0 ≤ s ≤ 1/N gives W_1 = E, E ∩ B_1 = ∅ and Δ_s(E) = s = (sN/β)μ(E) (no wrap-around since
s ≤ 1/N ≤ 1 − 1/N). Required fix R1.

**Lemma 4.6 (correct).** See Section B: the statement agrees with the source. The proof sketch in the paper (Lemma 4.3, then
Theorem 2.6, the L² Turán lemma, for p^J − b with at most n + 1 frequencies on white intervals, where m(E_ω ∩ J) ≥ γm(J) > 0,
then the triangle inequality) gives the factor M^{2n}, so the printed M^{2n+1} is a valid weakening because M > 1. The trivial
partition is legitimate (M = 1/τ > 1 needs only τ < 1).

**Lemma 8.3 (correct).**
- *The scale.* s₀ and τ = s₀/n ≤ 1/(2n) are as in Lemma 5.3, and the progression set has measure ≥ x/2, so f ∈ Exp(n, τ, ε)
  for ε > ε₀ by (N1) and Lemma 5.2.
- *The partition.* If M_nτ ≤ 1, then N = ⌊1/(M_nτ)⌋ and M = 1/(Nτ) ∈ [M_n, 2M_n); otherwise N = 1 and M = 1/τ ∈ [2n, M_n). In
  both cases M > 1, M ≤ 16n⁵, the interval length is 1/N ≥ 2nτ > s₀, and N ≥ 2 forces M ≥ M_n. The partition depends only on E,
  so Ẽ = E ∪ W_γ does not depend on ε and the limit ε ↓ ε₀ in (8.2) is legitimate.
- *Case (C).* Apply Lemma 8.1 with s = s₀, β = γ = n⁻³: s₀N/γ = n⁴/M ≤ 1/(8n), so μ(W_γ∖E) ≥ x/(2n) − x/(8n) − x/(8n) =
  x/(4n). For N = 1 the bound is better.
- *Case (S).* β_E < N·γ_n/N = n⁻³. If x² ≥ n⁻³, then β_E ≤ x² ≤ x/(32n) by (8.1), a contradiction, so B_{x²} ⊂ B_{γ_n}. An
  interval with x² ≤ ρ < n⁻³ has m(J∖E_ω) = (1 − ρ)/N ≥ (n³ − 1)ρ/N. Hence μ(W_{x²}∖E) ≥ (n³ − 1)(β_E − x²) >
  (n³ − 1)x/(32n) ≥ x, because n³ − 1 ≥ 32n for n ≥ 6.
- *The constants.* I redid the count: log K_C ≤ B(5 log C_W + 8 log C₂ + 48 log 2B + 48 + 5 log 16) + log 48B + 2 ≤ C₅ times
  L log L (5 log 16 < 14). For K_S the coefficient of B log 2B is only 33, and the remaining coefficients of B add up to
  5 log C_W + 8 log C₂ + 10 + 25 + 8 + 5 log 16 < 5 log C_W + 8 log C₂ + 57, so C₅ also works. The monotonicity of K_C and
  K_S needs C_W, C₂ ≥ 1, which is assumed (start of §8; hostile fix F1).

**Proposition 8.4 (correct).** For y = μ(E) ≥ x: if y > x_* use D(x_*); else Lemma 5.4 (3/y ≤ 3/x) or Lemma 8.3 at y; then
K_C(y) ≤ K_C(x), K_S(y) ≤ K_S(x), ψ(y) ≥ ψ(x), 2y ≥ 2x and D is non-increasing. ψ(x) ≤ 2x ≤ 1/50, so D is evaluated inside
(0,1].

**Proposition 8.5 (correct).** The supremum argument is sound: x^♯ = sup S ∈ (0, x_*]; some x ∈ S has x > x^♯/q > x^♯/2;
then n(x) ≤ n(x^♯/2), so ψ(x) ≥ qx > x^♯ and 2x > x^♯, and both lie in (x^♯, 1] where log D ≤ F. All four comparisons hold:
- (ii) log(3/x) ≤ L ≤ L³ log L, since log L ≥ 1.
- (iii) log(1 + 1/(4n)) ≥ 1/(4n) − 1/(32n²) ≥ 1/(5n) ≥ 1/(10BL). Since n ≥ BL ≥ 25, every u ∈ [L(ψ(x)), L] has u ≥ L − 0.01,
  so u² ≥ 0.99L² and log u ≥ 0.99 log L. Hence φ′ ≥ 2.94 L² log L ≥ 2.9 L² log L and F(x) − F(ψ(x)) ≥ (0.29C₆/B) L log L ≥
  C₅ L log L.
- (iv) L ≥ 5.43 gives u ≥ 0.87L and log u ≥ 0.86 log L on [L − log 2, L]. Then 3·0.87²·0.86 = 1.953 ≥ 1.9 and 1.9 log 2 = 1.317 ≥ 1.3,
  so F(x) − F(2x) ≥ 1.3 C₆ L² ≥ C₅ L² (C₆ ≥ BC₅/0.29 ≥ C₅).
Finiteness of D below x_* is not needed in this argument; only Λ_* < ∞ (Theorem 1.1 or [NNS, Theorem 2.1]).

**Corollary 8.6 (correct).** I re-did the induction on j: for x ∈ [max{ν, 2νq^{−j}}, 1], log D(x) ≤ T + ja + a′ + log D(2ν).
The step uses ψ(x) ≥ qx because n(x) ≤ n(ν), K_C(x) ≤ K_C(ν) and K_S(x) ≤ K_S(ν) for x ≥ ν, and log D(2x) ≤ log D(2ν); T, a and
a′ are ≥ 0. In fact J = ⌈log 2/log q⌉ ≤ 4n − 1 for n ≥ 2, since 32n² log 2 ≤ (4n − 1)(8n − 1). The paper's J ≤ 4n is what is used.
The final arithmetic holds: T + 4na + a′ ≤ (Λ_* + 1 + 9BC₅)L² log L, L ≤ 3.6y, log L ≤ 2 log y for y ≥ log 200 > 3.6, and
2·3.6² = 25.92 ≤ 26. The case ν > x_* is covered by A₁ ≥ Λ_*(log 2)^{−2}. One sparse step per doubling and at most 4n cheap
steps is exactly what the induction encodes.

**Theorem 1.4 (correct).**
- For ν ≤ x_* the proof combines Proposition 8.5 with L ≤ (log 12/log 2)y ≤ 3.6y, with log L ≤ 2 max{1, log y} (valid
  because ν ≤ x_* ≤ 1/100 gives y ≥ log 200 > 3.6; it would fail near y = e) and with 2·3.6³ = 93.3 ≤ 94. For ν > x_* the term
  Λ_*(log 2)^{−3}y³ covers log D(ν) ≤ Λ_*. The constant C = Λ_*(log 2)^{−3} + 94C₆ is absolute.
- *Role of b.* The hypothesis ‖b‖_∞ < ‖f‖/20 is stated in Theorem 1.4 and Corollary 1.5, and it is necessary in some form. With
  f = φ₀ = ξ₀ (a Rademacher Fourier series that is itself a random constant) and b = ξ₀, ∫_E|f − b|² = 0 < 1 = ‖f‖². So the claim
  fails for unrestricted b, already for ‖b‖_∞ = ‖f‖. The proof uses the hypothesis through admissibility: Lemma 2.4, Lemma 5.4
  ((19/20)²) and the definition of D.
- *The factor max{1, log log}.* For μ(E) > 2/e, log log(2/μ(E)) < 0, so the max is needed for a meaningful bound.
  Corollary 1.5(a) uses y^{3−κ} max{1, log y} → 0 for κ > 3.
- *κ* ≤ 3.* (DI_κ) holds for every κ > 3, hence κ* = inf{κ : (DI_κ)} ≤ 3, exactly as written ("since κ* is an infimum"). (DI₃)
  is not claimed, and the paper says it is open (abstract, §1.2, §7, Problem 10.1).

**Corollary 1.5 (correct).**
- (b) For λ < 1 the bound is ≥ 1. For λ ≥ 1, Λ < cu would give Λ < u ≤ λ^{1/3} ≤ λ and
  CΛ³log(e + Λ) < Cc³u³log(e + λ) ≤ λ < 2λ, which is impossible.
- (c) I checked the monotonicity of log(e + λ)/√λ (sign of 2(w − e) − w log w), the substitution λ = λ_p v⁶, the bound
  6pΓ(6p) ≤ (12p)^{6p}, e + λ_p ≤ (e + A₂³)(e + p)⁴, the choice of A₂, the total 3λ_p^p + p^p ≤ 4(A₂p)^{3p}log^p(e + p) and
  4 ≤ 2^{3p}.
- §1.2's claim that Theorem 1.4 and Corollary 1.5 imply Theorem 1.1 and Corollary 1.2 with other constants is right. For
  Corollary 1.2(b) one uses that both bounds are ≥ 1 for λ ≤ 1 when c′ ≤ log 2, and that λ^{1/12}/log^{1/3}(e + λ) is bounded
  below on [1, ∞).

**Theorem 9.1 and Corollary 9.2 (correct).**
- *Theorem 9.1.* Lemma 7.1(i) gives f ∈ Exp(n, τ, ε) for ε² > 4(n + 1)μ^{−σ}∫_E|f − b|². Lemma 4.6 is applied with N = 1,
  M = 1/τ > 1 and γ = μ/2 ∈ (0,1). Then P(Ω_W) ≥ μ/2 and, for a.e. ω, ∫_𝕋|f − b(ω)|² ≥ (19/20)²‖f‖², which gives the displayed
  constant. I re-did the bookkeeping of C₇: the grouping 5σBL² + 5σBL log(1/τ) + 8σBL(log σ + log L) ≤ 13σBLZ ≤ 18BσLZ, and
  the lower-order terms ≤ (log 12B + 5)σLZ because σLZ ≥ (log 12)² > 6. In the "in particular" clause, Z ≤ L + A + AL ≤ 3AL
  and 3·3.6² = 38.88 < 39.
- *Corollary 9.2.* The components of a finite union of closed arcs of length ≥ ℓ are closed arcs of length ≥ ℓ, or 𝕋. Each
  contributes ≥ ℓ′ − nt ≥ ℓ′/2 to the progression set when t ≤ ℓ/(2n), so σ = 1 and τ = ℓ/(2n) < 1. Then log 4B ≤ log₂(4B)·y
  because y ≥ log 2, and (7.2 + log₂(4B))y + w ≤ (8.2 + log₂(4B))w. For ℓ ≥ μ^A, w ≤ y + A log(1/μ) ≤ 2Ay.
- *Remark 9.3.* (a) and (b) are correct: in the NNS example μ(E_N) = 2^{−2N−1}·2e^{−CN} ≤ ℓ = 2e^{−CN}. (c) (blind only) is
  correct: finite unions of measurable rectangles Ω_i × I_i are dense in the measure algebra, the approximants have sections that
  are finite unions of arcs of positive minimal length, and both μ(E′) → μ(E) and ∫_{E′}|f − b|² → ∫_E|f − b|² (absolute
  continuity). So an ℓ-independent bound exp(C log²(2/μ)) would give (DI₂) with random constants.
- *Remark 9.4.* Correct. The hypothesis of Theorem 9.1 holds with σ = 1 and τ = s₀/n ≤ 1/(2n), and the two "consequently"
  statements follow from log(n/s₀) ≤ log n + L² and log(n/s₀) ≤ log n + A log(1/μ).

**Remark 8.9 (hostile only; correct for b = 0, as stated).**
- On X × 𝕋 we have P = p(θ). For a.e. θ, r(·, θ) is independent of X with mean 0 and second moment ‖r‖². Hence the cross term
  vanishes and ∫_E|f|² = 2^{−s}(∫_G|p|² + m(G)‖r‖²).
- Theorem 2.6 on [0,1) with e = G, with the exponent raised to 2s + 1 (harmless because A/m(G) ≥ 2, and this covers s = 0),
  together with m(G) ≥ (m(G)/A)^{2s+1}, gives ‖f‖² ≤ 2^s(A/m(G))^{2s+1}∫_E|f|². With s ≤ log₂(1/μ) and m(G) ≥ μ this is
  exp(O(log²(2/μ))).
- The explanation of why b ≠ 0 is not covered is correct. The remark is labelled as a remark, "not used elsewhere", with b = 0 in
  its title.

**Labelled heuristics and remarks.**
- Heuristic 7.7 and Heuristic 8.8 open with "The following is a heuristic discussion, not a proof".
- Remark 8.7 ends with "suggests" and "neither is known". Its accounting (three sources of log n; thresholds of order 1 still
  need M ≳ n², by the last term of Lemma 8.1) is correct as an accounting for this recursion.
- The discussion after Problem 10.1 labels its conditional statement "Heuristically". That conditional is right: per doubling
  about L^{1−δ} steps of cost L log L, over L doublings, gives L^{3−δ}log L, hence κ* ≤ 3 − δ by the infimum.
- Its third sentence, "A power below 3 requires steps with a larger relative gain", is stated as a general fact. It is true only
  within the step-by-step schemes discussed (the next sentences speak of "the schemes above" and "such a scheme"), and it is not a
  theorem about arbitrary proofs. Required fix R2 (scope).
- Within those schemes, "cost at least e^{cn}" correctly describes the bounds used: every Turán factor is at least 2^{2n−1}.

## D. Own numerical spot checks

Script `code_audit2_v2/check_audit2.py` (written from the paper's statements, without reusing `code/check_v2.py`), output
`code_audit2_v2/check_audit2.txt`, 6–7 s single-threaded at nice 10, **13 checks, ALL PASS** (grouped into 11 items below):
1. **Lemma 8.1, exhaustive on grids:** every subset G of ℤ/K for K ∈ {4, 6, 8, 9, 10, 12}, every N | K, every grid shift
   0 ≤ s ≤ 1/N, and every threshold class of γ and β. Since the right side is f(γ) + g(β), I took the minimum over γ and the
   largest β of each class. 176032 (set, N, s) cases, 0 violations, and 7034 cases with equality for some β. The N = 1 form is
   included.
2. **Lemma 8.1 with exact rational interval arithmetic on non-aligned sets:** random unions of arcs, dust and periodic sets with
   denominators 97 to 1009, 1–3 atoms with random weights, N ∈ [1, 24], s = (k/q)/N ∈ [0, 1/N] with q ∈ {7, 13, 101, 10⁶ + 3}
   (so s is in general not aligned with the endpoints of the sets), and γ, β ∈ {1/100, …, 1}. 3000 configurations,
   0 violations. The N = 1 form was also tested for arbitrary s ∈ [0,1].
3. **Remark 8.2(a):** both stated equality cases hold exactly. My extra example E = Ω × J₀ (γ = β = 1) gives equality for
   N ∈ {2, 3, 5, 7, 9, 15}.
4. **Lemma 8.3 dichotomy, end to end, with a toy order n = 6.** The measure-theoretic part uses only n³ − 1 ≥ 32n, 32nx ≤ 1 and
   n⁴/M ≤ 1/(8n). Sets of cells of ℤ/2^16 with 1–3 atoms; s₀ is the least grid shift with Δ ≥ x/(2n), τ = s₀/n, the grid of the
   paper (N = ⌊1/(M_nτ)⌋ or N = 1), and densities computed exactly on non-aligned partition intervals. Case (C): 35 sets with
   μ(W_{n⁻³}∖E) ≥ x/(4n). Case (S): 205 sets with μ(W_{x²}∖E) ≥ x. 0 failures.
5. **Constants of §8:** log K_C/(C₅L log L) ≤ 0.165 and log K_S/(C₅L²) ≤ 0.027 for B ∈ {2000, 3000, 10⁴}, (C_W, C₂) up to
   (10⁶, 10⁶) and L up to 10⁷. Also x_* = 4.5·10⁻⁷ admissible for B = 2000 (64BxL(x) = 0.985), 2·3.6³ ≤ 94, 2·3.6² ≤ 26,
   3·3.6² < 39, log 12/log 2 ≤ 3.6, and J ≤ 4n − 1 for 2 ≤ n < 3·10⁵.
6. **Proposition 8.5 against the recursion itself:** a dynamic program computes the maximal solution of the inequality of
   Proposition 8.4 on a grid in L(x) (722989 points, step smaller than every ψ-step, rounding upward, which is conservative
   because the solution is monotone). With B = 2000, C_W = C₂ = 1, Λ_* = 0 and L ∈ [L(x_*), L(x_*) + 3], it stays below F
   (max ratio 0.038).
7. **Corollary 1.5(b):** for C ∈ {1, 50, 10⁶, 10¹⁵} and λ ∈ [1, 10³⁰], the least Λ with 2λ ≤ CΛ³max{1, log Λ} is
   ≥ c(λ/log(e + λ))^{1/3}.
8. **Corollary 1.5(c):** with A₂ the least admissible value (to 1%), numerical quadrature of ∫pλ^{p−1}min{1, tail bound of (b)}
   is below 3(A₂p)^{3p}log^p(e + p) for C ∈ {1, 10⁶}, p ∈ {1, 2, 5, 20}.
9. **Corollary 9.2, progressions:** exact test, with non-aligned arcs and overlaps, of m(⋂_{k≤n}(G − kt)) ≥ m(G)/2 for
   0 < t ≤ ℓ/(2n). 800 tests, 0 failures.
10. **C₇ and C₈** bound the exact logarithms (max ratios 0.178 and 0.805) over B ∈ {2000, 5000}, wide ranges of C_W, C₂, μ, σ,
    τ and ℓ.
11. **Remark 8.9 (b = 0):** exact sign enumeration with S = {−2, 4} and four other frequencies. On span{φ_k}, T_E is the direct sum
    of 2^{−s} times the Gram matrix of p on G and 2^{−s}m(G)·I, which is the structure behind the identity of the remark.

## E. Consistency with version 1

- Version 1 (`main.tex` at commit 932b769c, the FINAL commit of version 1, unchanged since revision 1, ac22af1f; md5
  c574e09b…) against version 2: text diff only
  (`/tmp/a2v2/v1_v2.diff`, 468 lines, read directly). The removed or rewritten version-1 lines are only the keywords, the
  abstract, three paragraphs of §1.2–§1.4, the Tools, Applications and Organization paragraphs of §1, the title and first paragraph
  of §7, Proposition 7.5(a), Remark 7.6(ii), the paragraph after Heuristic 7.7, and the texts of Problems 8.1 and 8.2. §§2–6 are
  unchanged apart from the block "White and black intervals" and Lemma 4.6 inserted at the end of §4. The bibliography only gains
  [Na00].
- **Numbering map** (from the `.aux` files of a /tmp build of version 1 and of version 2; script `code_audit2_v2/labelmap.py`).
  Of the 58 version-1 labels, only sec:open (8 → 10) and Problems 8.1, 8.2, 8.3 → 10.1, 10.2, 10.3 change number. The 20 new labels
  are those of Theorem 1.4, Corollary 1.5, Lemma 4.6, §8 and §9 themselves, Lemma 8.1, Remark 8.2, equation (8.1), Lemma 8.3,
  equation (8.2), Propositions 8.4 and 8.5, Corollary 8.6, Remark 8.7, Heuristic 8.8, Remark 8.9, Theorem 9.1, Corollary 9.2 and
  Remarks 9.3 and 9.4. This is exactly the map in `STATUS.md`. The diff hunks confirm that §§2–6 changed only at version-1
  line 411 (the end of §4).
- Cross-references: none undefined; no "??" in the PDF text. Both mentions of version 1 ("Problem 8.1 there", §1.2; "Problem 8.1
  of the first version", §10) refer correctly to version 1's "Is κ* ≤ 3?".
- **Problem 8.1 answered:** yes, by Corollary 1.5(a).
- **Open items stated exactly:** (DI₃), the sharp value of κ*, and the doubling lemma without the factor max{1, log log} are open
  in the abstract, §1.2, §1.4 (implicitly), §7 ("Both remain open") and Problem 10.1. The lower bound remains 2.
- Proposition 7.5(a) now ends with "(DI₃) holds" (version 1: "and κ* ≤ 3"), which is consistent. Remark 7.6(ii), the paragraph
  after Heuristic 7.7 (fix F4: "sidesteps the heuristic rather than refuting it") and Problem 10.2 are consistent with §§8–9.
- **Overclaiming:** none in the results. The two wording points are R1 (Remark 8.2(a), odd N) and R2 (third sentence of the
  discussion after Problem 10.1); a softer wording for Heuristic 7.7 in §1.4 is optional (O3).

## F. Name scan

- `code_audit2_v2/namescan.py` (case-insensitive patterns for company and product names, three generic words for automated
  assistants, and e-mail addresses; the patterns are stored rot13-encoded so that the script contains no names) on `main.tex`
  and on the `pdftotext` output of the PDF: the only hit is the acknowledgment line (`main.tex` line 1100; PDF text, last page
  before the references).
- The author line is "Curated by Paata Ivanisvili" in the title, the running heads and the PDF metadata.
- This report and the files in `code_audit2_v2/` contain no company names and no e-mail addresses: the same script reports
  0 matching lines on all of them at the end of the audit.

## G. `STATUS.md`, "Version 2", item by item

**Header block.**
- *Answer "PARTIAL (stronger), 2 ≤ κ* ≤ 3"*: confirmed. Theorem 1.4 and Corollary 1.5 hold as stated (Section C), and Problem 8.1
  of version 1 is answered.
- *Open items*: confirmed. The sharp κ*, (DI₃) and the doubling lemma without max{1, log log} are stated as open in the abstract
  (line 54), §1.2 (lines 107, 148), §1.4 (line 164), §7 (line 749, "Both remain open") and §10.
- *Paper*: confirmed. 25 pages, title unchanged, version-2 md5s as stated. Version 1 at the FINAL commit 932b769c has `main.tex`
  md5 c574e09b… and `main.pdf` md5 79d41c83…, and my rebuild of it has 16 pages.
- *Structure*: confirmed by the diff hunks and the `.aux` comparison (Section E).
- *Author line and metadata*: confirmed (Section A).
- *Build*: confirmed. Four passes; no warnings, undefined references or bad boxes; no auxiliary files in the directory.
- *Sources*: confirmed. md5s of `constructor_B.md` (2ae3b126…), `audit_hostile_B.md` (f9e43a3d…) and `blind_reconstruction_B.md`
  (9be558c0…) match. NNS line 694 and the Nazarov line ranges 3520–3548 and 3611–3636 are as stated, and P017 is as stated.
- *Status line* ("awaiting two independent paper audits"): this report is one of the two.

**Table "contents and status of the new results"** (each row checked against the paper and my own derivation):
- Theorem 1.4, Corollary 1.5, Lemma 8.3, Propositions 8.4 and 8.5, Corollary 8.6, §8.4, Theorem 9.1, Corollary 9.2 and Remark 9.4:
  statements and constants confirmed (Section C), and the explicit constants also numerically (Section D). The constants marked
  BEYOND (C, c, C′, x_*, K_C, K_S, C₅, C₆, A₁, C₇, C₈, 39A²C₇, 2AC₈) are all correct.
- §1.2 credit: confirmed (Section B). §1.3: informal and labelled as such ("up to constants", "the precise version is
  Proposition 8.5").
- Lemma 4.6: faithful to [NNS, Lemma C.1] (Section B).
- Lemma 8.1: confirmed by my proof and my own exhaustive and exact tests. I did not re-run the hostile, blind or constructor codes
  whose counts the row quotes.
- Remark 8.2: (b) and (c) confirmed, and the two stated equality cases of (a) confirmed. The last sentence of (a) is unsupported
  for odd N: **R1**.
- Remark 8.7 and Heuristic 8.8: accounting correct; labelled ("suggests"; "not a proof", "If this is correct").
- Remark 8.9 (hostile only): independently re-derived, correct for b = 0. Labelled for b = 0 in its title and hypotheses, and
  "not used elsewhere".
- Remark 9.3: (a) and (b) confirmed; (c) (blind only) independently re-derived and correct.
- §7: confirmed against the diff (Proposition 7.5(a) and Remark 7.6(ii) at line 775; fix F4 at line 795).
- §10: the discussion after Problem 10.1 is heuristic and mostly labelled, but its third sentence ("A power below 3 requires
  steps with a larger relative gain") is unscoped: **R2**.

**Fixes F1–F6** (all present):
- F1: C₂ ≥ 1 and N versus ℓ (line 799, and after Lemma 4.6 at line 458); "for almost every ω" in the proof of Theorem 9.1
  (line 1045).
- F2: Remark 9.3(a), (b) (lines 1072–1074).
- F3: b = 0 in Remark 8.9 (lines 1012–1021), §1.4 (line 164), the paragraph after Heuristic 7.7 (line 795) and the discussion
  after Problem 10.1 (line 1089).
- F4: line 795.
- F5: Remark 8.7, line 1005 (integer frequencies versus the real frequencies of p^J).
- F6: proof of Corollary 1.5(c), lines 996–998 (3(A₂p)^{3p}log^p(e + p), the term p^p, and 4 ≤ 2^{3p}).
- The blind normalisations are in the statement of Theorem 1.4 (line 127 ff.): small random constant b, and the factor
  max{1, log log}.

**Numbering map**: exactly as in `STATUS.md` (Section E). For the constructor-to-paper map I checked only that the constructor's
item names exist in `constructor_B.md` (Lemma B1, Lemma B2, Proposition B3, Theorem B, Corollary B3′, Corollary B5, Theorem B4,
Corollary B4′); this map does not affect the paper.

**Flagged items 1–12**:
1. Remark 8.9: confirmed. Exponent 2s + 1, Theorem 2.6 on [0,1) with e = G, and labelled.
2. Remark 9.3(c): the argument is complete and correct.
3. Discussion after Problem 10.1: the conditional statement is labelled "Heuristically" and is a correct sketch; the third
   sentence needs scoping (R2).
4. Explicit constants: all correct. My independent script covers x_*, K_C, K_S, C₅, C₆ (through the dynamic program), C₇, C₈,
   26, 39, 94 and 3.6, and Corollary 1.5(b), (c). I checked 39A²C₇ and 2AC₈ by hand.
5. Lemma 4.6: faithful (Section B); M^{2n+1} agrees with Remark 4.5(c) (line 442).
6. Lemma 8.1: the written proof, including N = 1 and the measurability of W_γ and B_γ, is correct.
7. Remark 8.2(a), (c): see R1; the reading of [Na, Lemma 3.4] is accurate.
8. Corollary 8.6: the written induction is correct (in fact J ≤ 4n − 1). The first sentence of Remark 8.7 matches the
   induction.
9. Remark 8.7: an accounting, not a lower bound, and worded as such. [Na00] is as in P017, and Crossref confirms it.
10. Heuristics 7.7 and 8.8: labelled. §1.4 says "explains why" for Heuristic 7.7; optional softening O3.
11. Remark 9.4: correct. Remark 7.6(ii) correctly uses Corollary 9.2 for the sets of Lemma 7.3 with ℓ ≥ μ(E)^A.
12. §1.3 is informal and labelled. The implication "Theorem 1.4 and Corollary 1.5 ⟹ Theorem 1.1 and Corollary 1.2 with other
    constants" is elementary and correct (Section C).

**References**: confirmed (Section B). **Reproducibility**: confirmed. `check_v2.py` reproduces `check_v2.txt` exactly (24 checks,
ALL PASS, about 4 s) and the md5s match. Its Lemma 8.1 test is grid-aligned; see O5.

## H. Required fixes and optional suggestions

### Required fixes

**R1.** `main.tex` line 832, Remark 8.2(a), last sentence. The example before it has only even N, so for odd N ≥ 3 the conclusion
is not supported by the text. It is true, and a one-line example covers every N ≥ 2 (verified exactly; Section D, item 3).
- Old: `So the last term cannot be omitted when $N\ge2$.`
- New: `For every $N\ge2$, the set $E=\Omega\times J_0$ with $\gamma=\beta=1$ and $0\le s\le\frac1N$ also gives equality: all terms on the right vanish except the last one, and $\Delta_s(E)=s=\frac{sN}\beta\mu(E)$. So the last term cannot be omitted when $N\ge2$.`

**R2.** `main.tex` line 1089, the discussion after Problem 10.1, third sentence. As written it is an unlabelled general claim about
any proof of κ* < 3. It is supported, heuristically, only for the step-by-step schemes described in the next sentences ("the steps
of the schemes above", "In such a scheme"). §1.3 already scopes the same point ("within this scheme a further improvement has to
come from a larger gain per step or a cheaper step").
- Old: `A power below $3$ requires steps with a larger relative gain.`
- New: `Within schemes of the kind used in this paper, a power below $3$ requires steps with a larger relative gain.`

### Optional suggestions

- **O1.** PDF internals: add the line `\pdfsuppressptexinfo=-1` before `\documentclass` in `main.tex`. Tested in `/tmp`: it removes
  the `/PTEX.Fullbanner` entry (the engine's version string), and the build stays clean with 25 pages.
- **O2.** `main.tex` line 834, Remark 8.2(b). The bound γ + n/M ≤ (a fixed fraction of) Δ forces only orders of magnitude; the exact
  numbers are the choice of NNS (source lines 740–745).
  - Old: `In the proof of Lemma~\ref{lem:spreading} it forces $\gamma\le\frac\Delta8$ and $M\ge\frac{8n}\Delta$`
  - New: `In the proof of Lemma~\ref{lem:spreading} it forces $\gamma$ and $\frac nM$ to be at most of order $\Delta$ (\cite{NNS} take $\gamma=\frac\Delta8$ and $M\ge\frac{8n}\Delta$)`
- **O3.** `main.tex` line 164 (§1.4). Heuristic 7.7 is labelled as a heuristic.
  - Old: `Heuristic~\ref{heur:cantor} explains why a spreading step at a single scale`
  - New: `Heuristic~\ref{heur:cantor} suggests that a spreading step at a single scale`
- **O4.** `main.tex` line 169 (§1.5) against the abstract (line 54) and §1.2 (line 150). The abstract calls the dimension bound "the
  first" of two new ingredients, while §1.5 calls the lower-tail estimate "the first new ingredient" and then says it is known in
  substance. The mismatch is inherited from version 1, where both places said "the new ingredient".
  - Old: `The first new ingredient is a lower-tail estimate for quadratic forms in Rademacher variables (Lemma~\ref{lem:lowertail}), which we derive`
  - New: `The first new ingredient, the dimension bound (Theorem~\ref{thm:dim}), rests on a lower-tail estimate for quadratic forms in Rademacher variables (Lemma~\ref{lem:lowertail}), which we derive`
- **O5.** `STATUS.md`, "Version 2: reproducibility". "Lemma 8.1 exactly on 4000 random discretised configurations" could say that
  the sets are unions of cells of ℤ/512 with grid shifts. My exact tests with non-aligned endpoints (Section D, item 2) complement
  this.

Every "Old" string above occurs exactly once in `main.tex`, at the line given. I applied R1, R2 and O1–O4 together to a copy in
`/tmp/a2v2/build_fixes` and built it with four passes. The log is clean (no warnings, undefined references or bad boxes), the
PDF has 25 pages, all new sentences appear in the PDF text, and there is no "??".

## Verdict

**PASS WITH FIXES — 2 required fixes (R1, R2), both one-sentence wording changes.**

All new results are correct, with complete proofs and correct explicit constants: Theorem 1.4, Corollary 1.5 (κ* ≤ 3), Lemma 8.1
(sharp), Lemma 8.3, Propositions 8.4 and 8.5, Corollary 8.6, Theorem 9.1 and Corollary 9.2. The restriction to small random
constants b is stated and necessary, and the factor max{1, log log} is needed and present. (DI₃) and the exact doubling lemma are
correctly stated as open. The two remarks with a single source (8.9, hostile; 9.3(c), blind) are correct and labelled, and the
build reproduces the committed PDF. R1 supplies the missing odd-N case of Remark 8.2(a); R2 scopes an unlabelled general claim in
§10.

## Confirmation round (version 2, revision 1)

**Verdict: PASS.** R1 and R2 are applied correctly, the odd-N example is correct, and the other changes are correct. Nothing
remains to fix.

**What was checked**
- Revision 1, commit dfc458fd. md5s checked, all matching `REVISIONS.md` and `STATUS.md`:
  - `main.tex` c2fb6b8d4793636ee68cb312408c185e;
  - `main.pdf` a88c8d663f00a04fd5f0dcfdc85d7c0d;
  - `code/check_v2.py` 63e4a77d5fe4141b8e1cff67e19a8ef9;
  - `code/check_v2.txt` edb75a4f0b490d3ab1cf643141b21028.
- `REVISIONS.md` cites this report at md5 089ee010…, which is the text above this section, unchanged until this section was
  appended.
- Read: the "Version 2, revision 1" section of `REVISIONS.md`, and the text diffs from 6a96aff8 to dfc458fd of `main.tex`
  (including a word-level diff), `code/` and, for item 13, `STATUS.md`. I did not read the other audit beyond the passages quoted
  in `REVISIONS.md`.

**(1) R1 and R2**
- **R1** (`main.tex` line 833, Remark 8.2(a)) is my text verbatim, inserted before "So the last term cannot be omitted when
  N ≥ 2."
  - Hand check, for E = Ω × J₀, γ = β = 1 and 0 ≤ s ≤ 1/N:
    - J₀ is the only white interval, so W₁ = E, μ(W₁∖E) = 0 and E ∩ B₁ = E ∩ B_β = ∅;
    - μ(E) = 1/N, so the last term is sN·(1/N) = s;
    - (J₀ + s)∖J₀ = [1/N, 1/N + s), with no wrap-around since 1/N + s ≤ 2/N ≤ 1, so Δ_s(E) = s;
    - the hypotheses γ, β ∈ (0,1] hold.
  - My own exact check, script `/tmp/a2v2/conf/oddN.py` (kept in `/tmp` because this round allows no other file edits). It uses
    my interval routines from this audit, not `check_v2.py`.
    - It covers every 2 ≤ N ≤ 300 with 8 shifts per N: 0, 1/N, 1/(2N), and rationals k/(qN) with q up to 2³¹ − 1.
    - Result: equality in all 2392 cases, and in all 2093 cases with s > 0 the inequality without the last term fails.
  - The new check `check_remark82_single` in `code/check_v2.py` is sound:
    - it uses exact arithmetic and computes the white and black intervals from the densities;
    - it tests that the three density terms vanish and that Δ_s(E) = s = (sN/β)μ(E);
    - it runs 199 × 13 = 2587 cases.
- **R2** (`main.tex` line 1090) now reads: "Within spreading schemes of the kind used in this paper, a power below $3$ would require
  steps with a larger relative gain."
  - It contains my scoping and adds the conditional.
  - It agrees with "the steps of the schemes above" and "In such a scheme" in the next sentences, and with §1.3.
  - It is correct and makes no overclaim.

**(2) The other changes**

The word-level diff of `main.tex` contains exactly the twelve items of `REVISIONS.md` and nothing else. None of them changes a
statement, proof, constant or number: the `.aux` files of version 2 and revision 1 have the same 78 labels with the same numbers.
Only Corollary 8.6 and Problem 10.3 move one page later. Item by item:
- **Item 3 (O1)**, line 1: `\pdfsuppressptexinfo=-1`. The rebuilt and committed PDFs have no PTEX entries, and the other metadata
  are unchanged.
- **Item 4 (O3)**, §1.4: "suggests that" fits a heuristic.
- **Item 5**, §1.4: "but with $b=0$ they cannot give a power larger than $2$". This is correct by Remark 8.9: for E = X × G with X
  an atom and b = 0, the bound exp(C log²(2/μ)) holds with C depending only on A. The claim is limited to b = 0.
- **Item 6 (O4)**, §1.5: the dimension bound (Theorem 1.3) is called the first new ingredient, resting on Lemma 3.1. This now
  agrees with the abstract, with §1.2, and with "known in substance".
- **Item 7**, §4 after Lemma 4.6: "in the first of their two cases" is correct. In the NNS proof of the spreading lemma
  (`appendices_inp_file_v1_3.tex`), Lemma C.2 is used in the first case (lines 743–752). In the second case (M = 1/τ, γ = Δ/2,
  lines 772–801), μ(W ∩ Eᶜ) ≥ Δ/2 is proved directly.
- **Item 8**, §7 after Heuristic 7.7: "for small μ(E) much shorter than nτ/Δ" corrects the version-2 text.
  - 16n⁵τ ≪ 2n²τ/μ(E) means 8n³μ(E) ≪ 1, which holds only for small μ(E), since n ≍ log(2/μ(E)).
  - For B = 2000 at x = x_* we have n ≥ BL ≈ 3.4·10⁴, so 8n³x > 10⁸.
- **Item 9 (O2)**, Remark 8.2(b): my text verbatim. It is correct and consistent with item 7.
- **Item 10**, the first sentence of Remark 8.9: "satisfy the inequality with the power $2$" is exactly what the remark proves
  (b = 0, X an atom).
- **Item 11**, Remark 9.3(c): the added clause is correct, because the section at ω is the union of the I_i with ω ∈ Ω_i. It states
  the step that makes Corollary 9.2 apply to the approximants (see Section C).
- **Item 12**, the last sentence of §10's discussion: "satisfy the inequality with the power $2$ (Remark 8.9)". It is limited to
  b = 0 and events with finitely many fixed signs, and it is correct.
- **Item 13 (O5)**, `STATUS.md`: applied as suggested.

**(3) Build, metadata and code**
- **Fresh build** in `/tmp/a2v2/build_r1`: four pdflatex passes (nice 10, timeout 600), all with exit code 0.
  - The log is clean: no warnings, no undefined references or citations, no over- or underfull boxes, and "main.out has not
    changed".
  - The PDF has 25 pages, letter size.
- **Metadata** (pdfinfo): the Title is unchanged, the Author is "Curated by Paata Ivanisvili", Creator and Producer are empty, and
  there is no metadata stream or PTEX entry.
- **Comparison with the committed PDF** (`code_audit2_v2/pdfcompare.py`): the rebuilt PDF has the committed size, 612522 bytes. It
  is identical to `main.pdf` once /CreationDate, /ModDate and /ID are blanked; all 70 differing bytes are in those fields.
- **PDF text**: no "??", and every new sentence is present. Inside the R2 sentence, pdftotext prints the numerator of 2/μ(E) on its
  own line; that "2" is not in the source.
- **Author line**: unchanged (`main.tex` line 45, the title page, the running heads, and the PDF Author).
- **Name scan** (`code_audit2_v2/namescan.py`) of `main.tex` and of the PDF text: the only hit is the unchanged acknowledgment line,
  now at `main.tex` line 1101 because of the new first line. No e-mail address occurs.
- **Code**: `code/` was copied to `/tmp` and rerun single-threaded at nice 10.
  - `check_v2.py` takes 4.3 s, and its output is byte-identical to `code/check_v2.txt` (25 checks, ALL PASS).
  - The output of `check_constants.py` is byte-identical to `code/check_constants.txt` (ALL PASS).
