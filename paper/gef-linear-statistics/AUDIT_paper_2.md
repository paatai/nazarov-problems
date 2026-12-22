Curated by Paata Ivanisvili

# Paper audit 2: `paper/gef-linear-statistics`

Object: *Rate functions for smooth linear statistics of zeros of the Gaussian entire function*, `main.tex`, md5 f1056a0e3ad43167f31c78dc1c017e8a (draft 1, 26 pages). Started 22 December 2026, 04:51 PT; first version 05:36 PT; FINAL 05:47 PT. The files of audit 1 were not opened.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 5.

- Every proof was read line by line. All are complete and correct, including the parts that so far only the writer had read (Section 3 below).
- All exchanges of limits are justified and their order is right (Section 4).
- The numerical statements were recomputed: p(−2/π) = 0.401281, p − q ≤ 0.082971 on [−2/π, 0]. A simulation of the zeros under the tilted law agrees with Theorem 1(b) (Section 5).
- The theorems claim what is proved. The abstract and one sentence of the introduction need small corrections (M1, M2).
- No earlier or competing result was found. The novelty claim stands.

The fixes are in `code_audit2/fixes.diff` (tested; 26 pages, no warnings).

## 2. Findings

Old and new text are in the diff; every old text occurs exactly once (in M5 one of them twice, with the same change).

**M1 (MINOR). Abstract: normalization, range of t, length.**
- The abstract calls p the free energy of log|F| − ½|z|² and then gives p(−2/π) = (log 2π − γ)/π. This value belongs to the centred field log|F| − ½|z|² + γ/2, as in (1.1). For the field as printed one would get (log 2π)/π. The centring is added.
- "For all t" becomes "for all large t": Theorem 6 needs t ≥ t₀.
- "The proofs are based on two correlation inequalities" holds for t ≍ r only; Theorem 5 is proved from the joint density of the zeros.
- The abstract had 1939 characters, which is above the arXiv limit of 1920. It has 1895 now.

**M2 (MINOR). Introduction, sentence after the quotation.** "In this paper we find the asymptotics … for all t": this paper treats t ≍ r and t ≍ r³. The other ranges are quoted from the two companion papers (Theorem A), and t → ∞ is needed. The sentence now says so.

**M3 (MINOR). Missing credit.**
- The variance formula and the asymptotic normality of r n̄(r,h) had no reference. Added: Nazarov–Sodin (1.1) and Sodin–Tsirelson, *Random complex zeroes, I*.
- The best known deviation result for these zeros, the Jancovici–Lebowitz–Manificat law for the number of zeros in a disc, was not mentioned, although Theorem 4 is about non-smooth h. One short paragraph is added, with Jancovici–Lebowitz–Manificat (1993), Nazarov–Sodin–Volberg (2008) and Sodin–Tsirelson, *Random complex zeroes, III* (2005).

**M4 (MINOR). Section 4.5, notation.** The radius of the disc (ϱ) and the random length of the coefficient vector (ρ) are two forms of the same letter, in the same formulas. The radius is now R, as in Sections 4.3 and 4.6.

**M5 (MINOR). Language.** "in the Theorems 2 and 5", "the Lemmas …", "the parts (a) and (b)": article removed in seven places.

## 3. Proofs, statement by statement

"Correct" means: complete and correct, every line verified, with all constants that matter. "New" marks the proofs that only the writer had read before (Section 3 of `STATUS.md`).

| Statement | Result | Points checked with special care |
|---|---|---|
| Lemma 2.1 | correct | constants 2π, r²; passage to bounded h |
| White noise, (2.2) | correct | magnetic translation of K, independence for disjoint sets |
| Lemma 2.2 | correct | the bound 2e^{−2t}; the two cases in (c) |
| Lemma 2.3 | correct | Schur's test, 2π·μ = ½ |
| Lemma 2.4 (new), (2.5) | correct | Gershgorin sum ≤ 5e^{−a/2}; both inequalities also for subsets |
| Lemma 3.1 | correct | signs of all second derivatives of Φ; the diagonal ones are variances; zero weights; infinite values; order of ε₂ → 0, ε₁ → 0 |
| Lemma 3.2 | correct | F″ has the law of F; monotonicity in the covariance |
| Lemma 4.1 (almost independence) | correct | covariance of e^{d²/8}Ĝ; 16π·μ = ½; one factor 1/ℓ remains |
| Lemma 4.2 | correct | four limit functions, continuity by convexity; λ = 2(Λ*(y)+2)/η |
| Proposition 4.3 | correct | Riemann sums; w₁w₂ = 0 is used at the centres |
| Section 4.2 | correct | suprema for s < 0; (4.3) for s > 0; relative entropy N(τ−1−log τ) for s < −2/π |
| Section 4.3, bound (1.3) (one estimate new) | correct | Jacobian, cancellation of ‖T‖^{2N}, V(w), h_k, x_k, the sum of log k!; the terms with log N cancel |
| Section 4.4 | correct | 4 log 10 = 9.21 ≥ 9; \|sa/2\| < ½ |
| Section 4.5, convexity of p − q (new) | correct | the choice of B depends on s only; first R → ∞, then η → 0; both signs of s |
| Lemma 4.4, Proposition 4.5, p(−2/π) (new) | correct | β = (1−τ)³N; dϱ is a probability; (4.10) re-derived; (i)–(iv); σ = c₁τ² and N = ⌈τ^{−6}⌉; final count N log 2π − CK log N |
| Lemma 4.6 (new) | correct | both parts of (4.12) follow from (3.2) with ε_i → 0 at the points of S; Legendre's relation; the multiplier inequality for the kernels; s/δ ∈ [−2/π, 0) |
| Lemma 4.7, Theorem 1(c) | correct | the mixed terms have the right sign; ∫ε²(\|x\|²+ε²)^{−2}dA = π |
| Proposition 5.1 | correct | order of the levels; lower bound for Borel sets by smoothing; level 2/π included |
| Propositions 5.2, 5.3 | correct | c₁ does not depend on ε and r; the case P(θ*) = ∞ |
| Theorem 2, Remark 5.4 | correct | uniqueness and continuity of θ(κ) |
| Theorem 3 | correct | monotone convergence in (6.1); criterion; preparation theorem; attainment in (1.11) with μ = max(κ−κ₊, 0) |
| Lemmas 7.1, 7.2, 7.3, Theorem 4, Remark 7.4 | correct | disjoint discs for a = 9; Fatou and dominated convergence; Dunford–Pettis; θ₀ = ε/(2κ) |
| Section 8.1, Lemma 8.1 | correct | competitor for h ≤ 0 with M = 4R₀²; comparison (8.1); order of the choices ε, M, R₂, R₁ |
| Lemma 8.2 (new) | correct | uniform in λ_r ∈ (0,1]; Green potential and Harnack constants 5 and 9 |
| Section 8.4 (new) | correct | density with λ_r^{2N}; κ_β; energy identity (8.6) |
| Lemma 8.3 (new) | correct | all zeros in \|w\| < r³; smearing at the scale r^{−4}; volume e^{O(r² log r)} |
| Lemma 8.4 (new), Theorem 5 | correct | the event (8.8) has probability → 1; the coefficients are small; α is chosen before δ |
| Theorem 6 | correct | five cases; sequences are enough |

Quoted and not proved in the paper: Theorem A, the first relation in (1.7), and (9.2). I compared the statements and the numbers with `tsirelson-moderate` 1.2 (Theorem 2, Corollary 3) and `gef-deviations` 2.4 (Theorems 1.1, 1.2, 6.1, Corollary 6.3, Problems 7.1, 7.3). They agree.

## 4. Order of the limits

| Place | Order | Why it is allowed |
|---|---|---|
| Lemma 3.1 | grid → 0, then ε → 0; in (b) first ε₂, then ε₁ | bounded, monotone and dominated convergence, Fatou |
| Section 4.2 | L → ∞ and ε → 0 | two suprema for s < 0; the uniform bound (4.3) for s > 0 |
| Section 4.5 | R → ∞, then η → 0 | B depends on s only |
| Section 4.7 | N → ∞, then L → ∞, then ε → 0 | the bounds do not depend on N, L, ε |
| Proposition 5.3 | r → ∞, then ε → 0, then δ → 0 | c₁ depends on δ only |
| Theorem 4(a) | r → ∞, then δ_i → 0, then κ′ → κ | Lemma 7.3, Fatou |
| Theorem 5 | r → ∞ for fixed α, δ, η, then η → 0 | α depends on η, δ on α; Lemma 8.2 is uniform in λ_r |

## 5. Numerical checks (evidence only)

- `code_audit2/constants.py`: (log 2π − 1 − γ)/π = 0.0829711 < 0.084; (log 2π − γ)/π = 0.4012810; log Σ_N for N ≤ 3200; p″(0) = πζ(3)/4 as a variance density, which gives σ² = ζ(3)/(16π); the elementary inequalities of Sections 2 and 4.
- `code_audit2/correlation_test.py`: Lemma 3.1(a) in 240 and (b) in 200 random finite systems. No violation.
- The functional 𝓔 in (1.12), evaluated by hand for the known extremal function of the hole event, gives e²/4. This is the constant of Nishry for the hole probability.
- `code_audit2/pressure_mc.cpp`: Metropolis sampling of the zeros of F_N under the density exp(s∫U dA) of Section 4.3, for 14 values of s. For N = 100 and 225, (p−q)′ is negative for s < 0 and increasing in s, as Theorem 1(b) says (for N = 25 also, except for one value next to s = 0 that is 0 within the finite-size error). The integral of −(p−q)′ over (−2/π, 0) is 0.062, 0.077, 0.082 for N = 25, 100, 225; the exact value is 0.0830. For N = 225 the values of p − q are 0.010 at s = −1/π and 0.034 at s = −0.51.

## 6. Literature and novelty

- The quotation from Nazarov–Sodin, Section 1.4.4, is exact.
- Compared with the originals: Tsirelson 2019 (theorem, white noise), Ghosh–Nishry (Sections 8.3, 8.5), Nishry–Wennman (obstacle form), Dinh–Ghosh–Wu, Zeitouni–Zelditch (smooth metrics on the sphere, so |z|² is not included), Barthe–Cordero-Erausquin (Theorem 1), Lan–Ouimet–Sun (Theorem 2; it also describes Wei's result, which covers the complex case), Chafaï. The paper describes them correctly.
- Not opened: Wei 2014, Donsker–Varadhan, Bryc–Dembo, Bercu–Gamboa–Rouault, Hörmander, Berndtsson, Cordero-Erausquin 2005, Seip–Wallstén, Butez's thesis (its Theorem 5.2 was read for the target). They are cited for standard facts or for credit.
- The bibliographic data agree with Crossref, zbMATH and arXiv.
- Searched on 22 December 2026: arXiv, Crossref, zbMATH, HAL, DataCite with Zenodo, Hexagon, World Research State. No large deviation result for smooth linear statistics at t ≍ r, no free energy of log|F| and no uniform formula was found. The closest recent papers have other subjects: arXiv:2610.23697 (sum rules for the correlations), arXiv:2310.16420 and arXiv:2503.18586 (Coulomb gases).

## 7. House style and build

- Author line and `pdfauthor`: "Curated by Paata Ivanisvili". The disclosure sentence stands exactly once, in the unnumbered Acknowledgments. No other names of products, companies or assistants; no e-mail addresses; no internal jargon.
- Every reference is cited; no citation or label is undefined. The build has no warnings and no overfull lines, before and after the fixes.
- What is not known is said openly: no closed formula and no good numerical values for p; the excluded case ±h ≤ 0; the interpretation of (1.11).

No stronger statement and no answer to an open question of the paper was found, so there is no optional diff.
