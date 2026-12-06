# salem-lp — The Salem (Ingham) inequality in L^p, 0 < p < 2, for spectra with huge gaps (W001-Q4)

Status (2026-12-06, note-writer / constructor A, **audit pending**): constructor A expects a **NEGATIVE answer** for every
p ∈ (0,2) (and p > 2), by an explicit multi-scale Riesz-product construction (claim C1 below; proof being written in `constructor_A.md`).
Nothing below is "proved" in the sense of ROLES.md until a hostile audit and a blind reconstruction are recorded in `AUDIT.md`.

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
- No literature on L^p, p < 2, versions (openness block).

## 4. Case split / sub-questions
- (a) Q for 0 < p < 2: **claimed false** (C1). Mechanism: f_{r,N}(x) = Π_{i=1}^r (1 + e^{iN^i x} + e^{i(2N^i+1)x}); as N → ∞ the local
  L^p density at x is h_p(cos(x/2))^r with h_p(c) = (1/2π)∫_T (1 + 4cos²w + 4c cos w)^{p/2} dw, which for p < 2 has a strict unique max at c = 0,
  so the L^p mass concentrates at x = π as r → ∞.
- (b) Q⁻: claimed false for every p ≠ 2 (C3) by the same construction (mass avoids a neighbourhood of x = 0, even a half-circle).
- (c) Robustness (C4): spectrum in Z_{≥0} (analytic f); spectrum a bounded perturbation {jN + ξ_j}, 0 ≤ ξ_j ≤ r, of an arithmetic progression.
- (d) Q_m (C5): between a trivial lower bound c·m^{−(2−p)/2} and the upper bound O((log m)^{−1/2}) given by (a). Open.

## 5. Forbidden / false routes
- Any proof of Q for p ≠ 2 is impossible if C1 survives audit (it gives Φ_p(δ,N) = 1 for all δ, N).
- One-factor two-scale examples f = P(x, Nx) only make the local density x ↦ ‖P(x,·)‖_p^p non-constant; concentration needs the product over
  many independent scales (C1).
- Chirp/Schrödinger families P(x,y) = Σ e^{i(j²x + jy)} are peaky only at rational times with small denominators — wrong direction.

## 6. Claims ledger
- **C1** [to prove] For every p ∈ (0,2) ∪ (2,∞), every δ ∈ (0,2π) and every N ≥ 1, Φ_p(δ,N) = 1.
  Hence Q has a NEGATIVE answer: arcs of arbitrarily small fixed length can carry a fraction 1 − η of ∫_T|f|^p, with gaps > N arbitrary.
- **C2** [to prove] Multi-scale reduction lemma: if P(x, y_1..y_r) is a trigonometric polynomial whose spectrum
  is a graph over (y_1..y_r) and f_N(x) = P(x, N x, N² x, …, N^r x), then spec f_N is (N/2)-separated for N ≥ N_1(P) and
  ∫_J |f_N|^p → (2π)^{-r}∫_J ∫_{T^r} |P(x,y)|^p dy dx for every arc J.
- **C3** [to prove] Q⁻ fails for p ≠ 2: for every δ, η, N there is f (gaps > N) with ∫_{J}|f|^p ≤ η ∫_T|f|^p
  for an arc J of length 2π − δ.
- **C4** [to prove] Robustness: same with spec f = {jN + ξ_j : 0 ≤ j ≤ M}, ξ_j ∈ {0,…,r} (all consecutive gaps in [N − r, N + r]).
- **C5** [to explore] Q_m: c_p m^{−(2−p)/2} ≤ δ_p(m) ≤ C_p (log m)^{−1/2}.
- **C6** [numerical] h_p profile and direct simulation of f_{r,N} (code_A/).
