# salem-lp — The Salem (Ingham) inequality in L^p, 0 < p < 2, for spectra with huge gaps (W001-Q4)

Status (2026-12-06, note-writer / constructor A): **Q IS ALREADY SOLVED (NEGATIVELY) IN THE LITERATURE.** A. Bonami and
Sz. Gy. Révész, "Integral concentration of idempotent trigonometric polynomials with gaps", arXiv:0707.3023 (July 2007),
Amer. J. Math. 131(4) (2009) 1065–1108, Proposition 9 (via Propositions 16, 19 and Lemma 17) and Remark 15: for every p > 0, p ≠ 2,
every ε, every symmetric open E ∋ 0 and every N there is an idempotent f with gaps > N and ∫_E|f|^p ≥ (1−ε)∫_T|f|^p ("full
p-concentration with gap"); Remark 15 reads this as the impossibility of any Ingham-type inequality for p ≠ 2, settling a question of
Zygmund (*Trigonometric Series*, Notes to Ch. V §9, p. 380). Their construction is the same as constructor A's C1 (same factor
1 + e(y) + e(x+2y), same Riesz product Π_j f(x, R^j x)). Constructor A found this independently and then located the paper by a
prior-art search; **the openness block `catalog/openness/W001_unsolved_page.md` (W001-Q4: STILL OPEN) must be corrected to SOLVED**
(coordinator action; outside this folder). Possibly new (pending literature role + audit): C4 (near-arithmetic spectra) and C5
(polynomial bounds in the number of terms).

## 1. Source
- F. L. Nazarov, "Unsolved problems" web page, University of Wisconsin–Madison, problem 4, `http://www.math.wisc.edu/~nazarov/unsolvedbody.html#pr4`.
  Undated; Internet Archive captures 2006-09-02, 2008-08-28, 2010-06-16 are byte-identical (md5 c2c34084dbb3a45b258164b6d4c17050).
  Raw HTML: `data/pdf/W001/unsolvedbody_20100616.html` (heading at line 77); plain text `data/pdf/W001/unsolvedbody_plain.txt` lines 25–27.
  Catalogue: `catalog/papers/W001.md` (W001-Q4). Openness: `catalog/openness/W001_unsolved_page.md` (W001-Q4: STILL OPEN; no literature found, searches 2026-12-06).
- Verbatim (spelling kept):
  > 4) Salem inequality in L^{p}
  >
  > Let 0<p<2. Let f be a function on the unit circumference T whose spectrum is sparce in the sense that the difference between
  > any two its elements is greater than some very large number N. Is it true that the integral of |f|^{p} over any sufficiently
  > small arc is much smaller than the integral over the entire circumference?

## 2. Precise statement
Notation: T = R/2πZ, arcs J ⊂ T with length |J|. spec f = {n : f̂(n) ≠ 0}. Λ ⊂ Z is **N-separated** if |λ−λ'| > N for λ ≠ λ' in Λ.
For 0 < p < ∞, δ ∈ (0, 2π], N ≥ 1 put

  Φ_p(δ, N) = sup { ∫_J |f|^p / ∫_T |f|^p : f ≢ 0 a trigonometric polynomial, spec f N-separated, J an arc, |J| ≤ δ }.

- **Q (main reading, = catalogue restatement).** Fix 0 < p < 2. Is it true that for every ε > 0 there are δ > 0 and N_0 with
  ∫_J |f|^p ≤ ε ∫_T |f|^p for all N ≥ N_0, all f with N-separated spectrum, all arcs |J| ≤ δ? Equivalently: lim_{δ→0} lim_{N→∞} Φ_p(δ,N) = 0.
- Φ_p is nondecreasing in δ and nonincreasing in N (an N'-separated set is N-separated for N' ≥ N). Hence lim_{δ→0} lim_{N→∞} Φ_p =
  inf_{δ,N} Φ_p = lim_{N→∞} lim_{δ→0} Φ_p, and the limit along **any** path δ(N) → 0 (e.g. arcs at the gap scale, |J| ≤ K/N) is ≥ inf_{δ,N}Φ_p.
  So the order of quantifiers and the choice "arc length fixed / arc length depending on N" do not matter for a counterexample showing Φ_p ≡ 1.
- For general f ∈ L^p (spectrum = support of f̂), the supremum is at least the polynomial one; a polynomial counterexample suffices.
- **Q⁻ (lower-bound / "true Salem" direction).** Is ∫_J |f|^p ≥ c(|J|) ∫_T |f|^p for N ≥ N_0(|J|)? (Salem's L² inequality is a lower bound on arcs.)
- **Q_m (quantitative, m terms).** δ_p(m) := inf{δ : lim_{N→∞} sup_{f: ≤ m terms} (ratio over arcs of length δ) ≥ 1/2}. Not on the page; a natural follow-up if Q is negative.

## 3. Known results (before this attack)
- p = 2: Ingham (1936), Salem: for frequencies with gaps ≥ γ and |J| > 2π/γ, (1/|J|)∫_J |f|² ≍ Σ|c_k|² (Zygmund, *Trigonometric Series* I,
  Ch. V, Thm 9.1, as quoted in the catalogue; not re-verified here). Upper half for every arc: ∫_J|f|² ≤ C(|J| + 1/N) Σ|c_k|². So Q holds for p = 2.
- Hadamard-lacunary spectra (λ_{k+1}/λ_k ≥ q > 1): all L^p norms on arcs of length ≳ 1/λ_1 are equivalent to the ℓ² norm (Zygmund); Q holds there.
- p > 2: false (catalogue remark: random peaky sums with a large peak).
- Hölder + Ingham: a counterexample for p < 2 needs ‖f‖_p ≪ ‖f‖_2, i.e. f flat on J and peaky off J (catalogue remark (d)).
- The openness block found no literature, but there is: **Bonami–Révész (2007/2009), Prop. 9 + Remark 15: Q is false for every p ≠ 2**
  (full p-concentration with arbitrarily large gaps at 0; for p < 2 their Prop. 19 factor peaks at 1/2, and their §3 uses
  (1 + e(y))(1 + e(x)e(3y)) to peak at 0). Companion papers: Bonami–Révész, "Concentration of the integral norm of idempotents" (ANHA
  volume, 2010, DOI 10.1007/978-0-8176-4888-6_8; L¹ concentration level γ_1 > 0.96 on symmetric measurable sets); Bonami–Révész,
  "Failure of Wiener's property for positive definite periodic functions", C. R. Math. (2008), DOI 10.1016/j.crma.2007.11.013;
  J. M. Ash, "How to concentrate idempotents", Real Anal. Exchange 35(1) (2010) (survey). OpenAlex lists 12 citing works
  of the 2009 paper (titles scanned 2026-12-06; none addresses near-arithmetic spectra or term counts by title/abstract).

## 4. Case split / sub-questions
- (a) Q for 0 < p < 2: **false — known** (Bonami–Révész 2009; re-proved as C1). Mechanism: f_{r,N}(x) = Π_{i=1}^r (1 + e^{iN^i x} + e^{i(2N^i+1)x});
  as N → ∞ the local L^p density at x is h_p(cos(x/2))^r with h_p(c) = (1/2π)∫_T (1 + 4cos²w + 4c cos w)^{p/2} dw, which for p < 2 has a
  strict unique max at c = 0, so the L^p mass concentrates at x = π as r → ∞.
- (b) Q⁻: false for every p ≠ 2 (C3), immediate from the same construction (mass avoids a neighbourhood of x = 0, even a half-circle).
- (c) Robustness (C4): spectrum in Z_{≥0} (analytic f); spectrum a bounded perturbation {jN + ξ_j}, 0 ≤ ξ_j ≤ r, of an arithmetic progression.
- (d) Q_m (C5): polynomial on both sides, c_p m^{−(2−p)/2} ≤ δ_p(m) ≤ C_p m^{−α_p} (the deterministic product of (a) alone gives only
  O((log m)^{−1/2}); random x-frequencies give the polynomial bound). The true exponent is open (OPEN-1).

## 5. Forbidden / false routes
- Any proof of Q for p ≠ 2 is impossible: Φ_p(δ,N) = 1 for all δ, N (Bonami–Révész 2009; C1). Remaining work is only on refinements
  (C4, C5, OPEN-1) and on the novelty of those refinements.
- One-factor two-scale examples f = P(x, Nx) only make the local density x ↦ ‖P(x,·)‖_p^p non-constant; concentration needs the product over
  many independent scales (C1).
- Chirp/Schrödinger families P(x,y) = Σ e^{i(j²x + jy)} are peaky only at rational times with small denominators — wrong direction.

## 6. Claims ledger
"[proved — §k]" = full written proof in `constructor_A.md` §k by constructor A; **hostile audit and blind reconstruction pending**.
- **C1** [proved — §2–§4; **KNOWN**: Bonami–Révész 2009, Prop. 9/16/19, same construction] For every p ∈ (0,2) ∪ (2,∞), every
  δ ∈ (0,2π) and every N ≥ 1, Φ_p(δ,N) = 1.
  Hence Q has a NEGATIVE answer: arcs of arbitrarily small fixed length can carry a fraction 1 − η of ∫_T|f|^p, with gaps > N arbitrary.
  Witness: f_{r,N}(x) = Π_{i=1}^r (1 + e^{iN^ix} + e^{i(2N^i+1)x}) (spec ⊂ Z_{≥0}, 3^r terms, gaps ≥ N/2 for N ≥ max(9,4r)),
  J = [π−δ/2, π+δ/2] for p < 2 ([−δ/2, δ/2] for p > 2), r large, then N large.
  Key facts: (i) lim_N ∫_J|f_{r,N}|^p = ∫_J h_p(cos(x/2))^r dx (C2); (ii) |1 + e^{iy} + e^{i(x+2y)}|² = 1 + 4cos²w + 4cos(x/2)cos w,
  w = y + x/2; (iii) h_p strictly concave in c for p < 2 (strictly convex for p > 2), even, so cos(x/2) = 0 is the unique maximiser.
- **C2** [proved — §2, Prop. 3; **KNOWN**: Bonami–Révész Lemma 17 (standard)] Multi-scale reduction: if P(x, y_1..y_r) is a trigonometric polynomial whose spectrum
  is a graph over (y_1..y_r) and f_N(x) = P(x, N x, N² x, …, N^r x), then spec f_N is (N/2 − 1)-separated for N ≥ max(4D+1, 4X) and
  ∫_J |f_N|^p → (2π)^{-r}∫_J ∫_{T^r} |P(x,y)|^p dy dx for every arc J (Weyl-type equidistribution, characters + Fejér).
- **C3** [proved — §4, Thm 2; immediate from C1, hence **KNOWN** in substance] Q⁻ fails for p ≠ 2: for every δ, η, N there is f (gaps > N) with ∫_{J}|f|^p ≤ η ∫_T|f|^p
  for an arc J of length 2π − δ. Neither half of the two-sided Ingham–Salem estimate survives for p ≠ 2.
- **C4** [proved — §6, Thm 4; novelty unchecked — literature role] Robustness: same as C1 with spec f = {jN + ξ_j : 0 ≤ j ≤ Y}, ξ_j ∈ {0,…,r} (all consecutive gaps in
  [N − r, N + r]); proof collapses the r fast variables to one (y, By, …, B^{r−1}y), then fills missing rows with tiny coefficients.
- **C5** [proved — §7, Prop 6 + Thm 5; novelty unchecked — literature role; Bonami–Révész only remark that their examples need
  "idempotents of much higher degree"] Q_m: for 0 < p < 2, π(2/π)^p m^{−(2−p)/2} ≤ δ_p(m) ≤ C_p m^{−α_p}, α_p > 0 explicit but tiny
  (≈ 7·10^{-4} for p = 1). Lower bound: Hölder + local L² bound (Fejér majorant) + ‖f‖_∞ ≤ √m‖f‖_2. Upper bound: product of S
  three-term factors with i.i.d. random x-frequencies L_s ∈ (L, 2L], S ≍ log L, plus a counting lemma for {n ∈ (L,2L] : ‖nu‖ < 1/2}.
- **C6** [numerical] `code_A/check_h.py` (closed forms of h_1(0), h_1(1) to 30 digits; monotonicity of h_p for 9 values of p; limit
  ratios → 1), `code_A/simulate_product.py` (finite-N mass ratios of f_{r,N}, r ≤ 4, match the predicted limits),
  `code_A/check_near_ap.py` (C4: gaps in [N−3, N+3], finite-N ratios match limits to 3–4 digits), `code_A/random_freq.py` (C5: with S = 160
  random-frequency factors an arc of length 6/L carries 73–97% of the limit mass for L = 50–800; S = 640: ≈ 100%).
- **OPEN-1** [to explore] True order of δ_p(m) (is the Hölder exponent (2−p)/2 attained?). **OPEN-2** Novelty check (literature
  role) of C4 and C5 against Bonami–Révész 2009/2010, Ash 2010 and the 12 citing works of the 2009 paper.
