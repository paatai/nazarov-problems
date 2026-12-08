# AUDIT_paper_1 — paper/tsirelson-moderate (N077)

**Status: PASS WITH FIXES** (paper auditor 1, 2026-12-08). All proofs are complete and correct, including every BEYOND item
(a)–(h), and the hygiene checks pass. There are four required fixes, and none of them changes a theorem, a proof or a
constant used in a proof: one wrong number in Remark 8.1 (M1), two citation corrections (C1, C2), and one inaccurate
description of the constants (P1).

Audited version: `main.tex` md5 95df8691764b3d7009eb172f78ea3391 and `main.pdf` md5 dc55966ac9000f17dbb60816587a8fa0. Both
match `STATUS.md` and did not change during the audit. Verified scope: `targets/tsirelson-moderate/AUDIT.md`. Independence:
`AUDIT_paper_2.md` and `code_audit2/` appeared during the audit and were not opened.

## 1. Required fixes

In the prose of table cells, `\|` stands for a literal `|`. No replacement text contains a `|`, so all of them can be
copied verbatim into LaTeX.

### 1.1 Mathematical

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| M1 | `main.tex` l. 680 (Remark 8.1), the sentence beginning "So for this $h$ the written proof certifies"; `STATUS.md` l. 19 and l. 114 | The value 5.6·10⁻²⁵ is the last point of the script's grid λ = 10^(−k/8) below the threshold, not the threshold itself. The formulas of §5 give max(η_I, η_II) ≤ 0.03 exactly for λ ≤ 7.03·10⁻²⁵: η_I(5.6·10⁻²⁵) = 0.0277, η_I(7.0·10⁻²⁵) = 0.0300 and η_I(7.5·10⁻²⁵) = 0.0307, with η_II ≤ 3.3·10⁻⁴ there. So the claim that the proof certifies 3% "only for \|λ\| ≤ 5.6·10⁻²⁵" is false, because it also certifies 3% on (5.6·10⁻²⁵, 7·10⁻²⁵]. No theorem is affected. | In `main.tex` l. 680, replace `5.6\cdot10^{-25}` by `7\cdot10^{-25}`. This is the only change in that sentence. In `STATUS.md` l. 19 and l. 114, replace `5.6·10⁻²⁵` by `7·10⁻²⁵`. |

### 1.2 Scope

None. The scope matches `AUDIT.md` (§3.4).

### 1.3 Citation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| C1 | `main.tex` l. 153 (§1.3, novelty paragraph); `STATUS.md` l. 49–50 | [BG17] does not use Gaussian interpolation. Its comparison of a Gaussian vector with the vector that has the same diagonal blocks and independent parts is Theorem 4.3 of arXiv:1605.08605v2, the latest arXiv version and the one the bibliography cites. It is proved by spectral truncation, the Gershgorin bound and Pinsker's inequality, and the word "interpolation" does not occur in the paper. The credit to [RV19] is correct: its Proposition 2.4 uses X_t = √t X + √(1−t) Y, and Remark 2.6 says "The proof of Proposition 2.4 is an interpolation argument". | `It has been used to compare nodal sets of Gaussian fields with nodal sets of fields with independent parts, for example by Rivera and Vanneuville \cite{RV19}; Beffara and Gayet \cite{BG17} obtained a comparison of this kind by a different argument.` In `STATUS.md` l. 49–50: `and its use for nodal sets ([RV19]; [BG17] obtained such a comparison by a different argument);` |
| C2 | `main.tex` l. 80 (§1.1) | The quoted passage starts on p. 8 of arXiv:1003.4237v1. Its first sentence, "Here is a recent result of Tsirelson", is the last line of p. 8, while Theorem 1.4 and the question are on p. 9. The later reference "[NS10, §1.4.4, p. 9]" (l. 97) and `STATUS.md` (l. 4, l. 63), which refer only to Theorem 1.4 and the question, are correct. | `We quote the passage from pages~8--9 of the arXiv version of \cite{NS10}; only the citation label and the reference to the variance formula, which is \eqref{eq:variance} here, are adapted.` |

### 1.4 Presentation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| P1 | `main.tex` l. 56 (abstract, last sentence) and l. 122 (§1.2, after the display) | Both sentences call all the constants "very large", but λ₀ is small (5.6·10⁻⁵ for the test function of Remark 8.1) and r₁ is moderate (38 there). What is large is C ≈ 3.9·10⁶, so the bound is informative only for astronomically small \|λ\|. Remark 8.1 states this correctly. The scope check asks for an accurate statement of how bad the constants are. | Abstract: `All constants are effective, but the error bound is informative only for $\lambda$ astronomically close to $0$.` In l. 122: `The constants $\lambda_0$, $r_1$ and $C$ are explicit (Section~\ref{sec:proof1}); $C$ is very large and $\lambda_0$ is small (Remark~\ref{rem:constants}).` |

## 2. Optional remarks (not required)

- O1. Remark 8.1: "Since $X_r$ and $V_r^{1/2}$ are linear in $h$". $V_r^{1/2}$ is positively homogeneous, not linear. Suggested
  wording: "Since $X_r$ is linear in $h$ and $V_r^{1/2}$ is homogeneous of degree one under $h\mapsto h/G$".
- O2. Remark 8.1: the value λ₀ = 5.6·10⁻⁵ is valid but not sharp, because (V1)–(V4), ℓ ≥ 3 and λ ≤ e⁻² hold for all
  λ ≤ 6.78·10⁻⁵. The value C ≈ 3.9·10⁶ goes with λ₀ = 5.6·10⁻⁵ (3.862·10⁶; with the sharp λ₀ it is 4.02·10⁶), so no change
  is needed.
- O3. Remark 8.1, "The main losses are ...". At λ = 10⁻²⁵ the contributions (4/s_h²)η_i are 1.33·10⁻² (η₁),
  7.1·10⁻⁴ (η₆) and 6.5·10⁻⁴ (η₄), and λ^{1/8} = 7.5·10⁻⁴. So η₆ is as large as the factor λ^{1/8} and η₄; one could add "and
  the variance of the corridors ($\eta_6$)".
- O4. Question 9.2 says the simulations "suggest that $\kappa_3(X_r)$ is of order $r^2$", but Appendix A says that whether
  κ₃/r² converges "cannot be decided from these data" (κ₃/r² rises from 0.019 to 0.290 for r = 2,…,10). For consistency:
  "suggest that $\kappa_3(X_r)/r^2$ does not tend to $0$".
- O5. Abstract, "This answers two problems posed in a companion paper.": the preceding sentence is only Corollary 3, while Problem
  7.4 is answered by Theorem 2. Suggested: "These results answer two problems posed in a companion paper."
- O6. §1.3 paraphrases [Ts16, §1] as "leaves a small gap" between moderate and large deviations. The source sentence is "The
  condition (c log r)²/r → 0 leaves a small gap between Corollary 3 and large deviations (c²/r = const)". The paraphrase is fair;
  quoting the full sentence would be more exact.
- O7. Remark 8.2, last sentence ("To go further one would have to ..."): this is a heuristic about this argument, not a proved
  necessity. Suggested: "Within this argument, going further would require improving ...".
- O8. Novelty: the paragraph is suitably conservative. One could add, as in `audit_hostile.md` §5: "Its use for exponential
  moments of smooth linear statistics of zeros of the Gaussian entire function appears to be new, as far as we can tell."
- O9. `code/constants_budget.py` finds λ₀ and the 3% threshold by scanning a grid. Bisection would have avoided M1.
- O10. l. 122 writes Tsirelson's condition as θ log²r → 0, and l. 591 writes it as λ log²r → 0. These are equivalent (θ = 2πλ,
  and Tsirelson's λ in [Ts19, (1.5)] is the paper's θ), but one notation would read better.

## 3. Details

### 3.1 Hygiene (pass)

- md5 of `main.tex` and `main.pdf` match `STATUS.md`, both at the start and at the end of the audit.
- I compiled a copy in `/tmp/audit1_tm` with three pdflatex passes. There were no warnings, no undefined references or
  citations, and no overfull or underfull boxes; the PDF has 15 pages.
- The PDF Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty. The author line is exactly "Curated by
  Paata Ivanisvili", with no affiliation, address or e-mail.
- The acknowledgment is exactly the required sentence. No technology-company, AI-lab or product name occurs anywhere in
  `main.tex`, `STATUS.md`, `code/` or the PDF text, except in that required acknowledgment. Publisher names in bibliography
  entries are standard and are not affected by the rule.
- The citation of the companion paper uses the required form "Curated by Paata Ivanisvili, *Large and huge deviations ...*,
  preprint (2026)".

### 3.2 Proofs, line by line (all correct)

Numbering is as in the compiled paper. Constants were re-derived by hand, and the numerical ones were re-evaluated (§3.6).

- **Lemma 2.1 (basic facts).** E log|ζ| = −γ/2 and E|ζ|^β = Γ(1+β/2). X_r = ∫g_r(u+γ/2) dm by Green's formula.
- **Lemma 2.2 (covariance).** k = ¼Li₂(e^{−|y|²}) from [NS11, Lemma 2.2], with ∫k dm = πζ(3)/4. Part (c) follows by
  dominated convergence, since Δh is uniformly continuous.
- **Lemma 2.3 (lattice Gram matrices).** ε_ℓ = 4S + 4S² with S = Σ_{j≥1} e^{−ℓ²j²/2}. Hence ε_ℓe^{ℓ²/2} is decreasing, with
  value 4.0444 at ℓ = 3, and ε₃ = 0.04493.
- **Lemma 2.4 (density bound).** The density ratio is (ν₊/ν₋)^N, and log((1+x)/(1−x)) ≤ 3x for x ≤ 0.045.
- **Lemmas 2.5–2.7.** Lemma 2.5: φ ≤ ζ(2)x² for |x| ≤ ½ (ratio 0.690). Lemma 2.6: Kolmogorov–Rozanov; the real 4-vector has
  both canonical correlations equal to |c|. Lemma 2.7: the hypotheses (f, ∂f, ∂²f polynomially bounded) justify
  differentiating under E and Gaussian integration by parts.
- **Lemma 3.1 (one-site bounds).** Each part was redone by hand:
  - (a) gives ε²(2 log(1/ε) + 1.913);
  - (b) gives 4.867ε²;
  - (c) gives e^{−a} ≤ 1 − 0.875a for a ≤ ¼ and E₁(a) ≤ log(1/a) + 0.2194, with total a(½ log(1/a) + 2.0634);
  - (d) and (e) are elementary.
- **Lemma 3.2 (Jensen over a lattice cell).** The cell decomposition, joint measurability and Tonelli's theorem are all in
  place.
- **Lemma 3.3 (a-priori exponential moments).** In (a), the negative β_j are handled because |v|^{β} is integrable for
  β ≥ −½, and the sign of (β_j/2) log ν₊ is handled. In (b), convexity gives log E e^{bρ} ≤ 2b log E e^{ρ/2} on [0, ½], and
  a log(1/a) is increasing for a ≤ ε² ≤ ¼; the constant 4.128 ≤ 4.14 gives 2.07 ≤ 2.1.
- **Lemma 3.4 (variances and means).** It follows from Lemmas 2.2, 2.6 and 3.1(b), with ∫e^{−|y|²/2} dm = 2π and 5π/2 ≤ 8.
- **Lemma 3.5 (cubic Taylor remainder).** The steps are |third central moment| ≤ 8 E_μ|Y|³,
  sup x³e^{−3ax/4} = (4/(ae))³ and E e^{μY} ≥ c^{−1/4}. This gives 8(4/e)³ = 25.49 and 25.5/6 ≤ 4.3.
- **Proposition 4.1 (decoupling).** Integrability follows from Lemma 3.1(e) and Jensen's inequality. The discretization
  converges by uniform integrability, since the families are L²-bounded uniformly in j. For the interpolation step, the
  cross block of a circular pair is B_pq = ½[[Re K, −Im K], [Im K, Re K]], which is |K|/2 times a rotation. Since
  ∂_a∂_b f = μ²w_pw_q ∂_aψ_ε ∂_bψ_ε f for points in different squares, each ordered pair (p, q) contributes at most
  (μ²|w_pw_q|/2)·(|K|/2)·(1/(2ε))² φ = μ²|w_pw_q||K|φ/(16ε²). Summing over ordered pairs gives the constant 1/16, for every
  real μ, without any smallness. φ(0) factorizes because the blocks of Y⁰ are independent.
- **Lemma 4.2 (geometry of blocks).** For (a), |z − z′| ≥ d(z) + w/2 via the first point of [z, z′] in the closure of
  Q_k′. The density of d is 4(L − 2x) ≤ 4L, and the Mills bound applies; the e^{−|y|²} variant also holds. (b) and (c) are
  correct, with L/ℓ + 1 ≤ 2L/ℓ.
- **§5.1 (parameters).** The identities e^{−w²/2} = λ¹² and ε_ℓ ≤ 4.05λ³ hold. The rates of (V1)–(V4) are
  O(λ^{7/8} log), O(λ^{1/2} log^{1/2}), O(λ^{1/2} log^{1/2}) and O(λ^{3/2} log^{1/2}), and all four conditions are monotone
  in λ.
- **§5.2 (Regime I).** Hölder with 1/p + 1/q = 1 is applied on both sides.
  - The counting bounds hold: N_ℓ(A_C) ≤ n_B·4L(4ℓ)/ℓ² = 16C₁r²/(Lℓ).
  - η₁ through η₆ were each re-derived from Lemmas 3.3–3.5, 4.1 and 4.2 with the stated substitutions (1/L = λ^{1/2},
    q ≤ 2λ^{−1/8}, ε_ℓ ≤ 4.05λ³, p ≤ 2).
  - Lemma 3.3(a) needs |θ|ℓ²M ≤ ½ and (b) needs |θ|ℓ²M ≤ 1. Its uses with θ = 2qλ and θ = −2λ/δ in (E1) satisfy these
    by (V1), and its uses with θ = ±1/(Lℓ) in (E3) satisfy them by (V2).
  - The Taylor step needs |μ| ≤ 2λ ≤ a/4, which is (V3).
  - The bound c₄ = 2exp((ζ(2)G² + 1)/2) follows by Cauchy–Schwarz from the two bounds ζ(2)G² + ½ and ½ given by (V4).
  - In the assembly, p − 1 = δ and 1 − 1/p ≤ δ, and the division uses V_r ≥ s_h²r²/2.
- **§5.3 (Regime II).** E e^{a′|X_r|} ≤ c₅, and λ < r⁻² ≤ a′/4 because r ≥ 8ℓ′. The constant is 4.3·8·4 = 137.6 ≤ 138.
  From r < λ^{−1/2} we get λr < λ^{1/2} and ℓ′³ < (3 log(1/λ))^{3/2}.
- **§5.4 (conclusion and uniformity in r).** C < ∞ because every η_i/λ^{1/8} and η_II/λ^{1/8} tends to a finite limit (in
  fact 0, except the constant 1 coming from λ^{1/8}). r₁ = r₀′ depends only on h.
- **§6 (Theorem 2).** Lemma 6.1 is correct; the exponents simplify to −τ²/2 + (η/2)(1 + (1+τ)²) and
  −3τ²/2 + (η/2)((1+2τ)² + (1+τ)²), and the last bound to −x²(½ + 3τ + 5τ²/2 + η(1+τ)²/2). The case t_n → T < ∞ uses
  Curtiss and Pólya. The case t_n → ∞ uses Lemma 6.1 with x = 1 and η = 0, then τ → 0. The uniform version follows by a
  diagonal argument; t(r) = 1 off the sequence is allowed.
- **§7 (Proposition 7.1, Corollary 3 and rates).** With λ = θ/s_h ≤ λ₀, we have Cλ^{1/8} ≤ τ²/16 = η. The choice
  τ = 4C^{1/2}(2κ/s_h)^{1/16} gives (τ²/(16C))⁸ = 2κ/s_h and κ₀(τ) = 2κ/(1+2τ) ≥ κ (since τ ≤ ½), so the rates are
  ½ − C′κ^{1/8} and ½ + C′κ^{1/16}. The conversion 1/(2σ²) = 8π/ζ(3) is correct.

### 3.3 BEYOND items

- **(a) Uniform Theorem 1, without the r⁻¹log^{3/2} r term and with r₁ independent of λ: VERIFIED.**
  - Regime I (r ≥ max(r₀, λ^{−1/2})) is r-free: r enters only through n_B ≤ C₁r²/L², the counting bounds and
    Var X_U ≤ G²σ_X²πR₀²r², all of the form r² × (function of λ and h).
  - Regime II (r₀′ ≤ r < λ^{−1/2}) converts λrℓ′³ into λ^{1/2}(3 log(1/λ))^{3/2}.
  - r₁ = r₀′, the exact V_r is used, and only the lower bound V_r ≥ s_h²r²/2 is needed.
  - This is stronger than both verified forms: the constructor's error C(λ^{1/8} + r⁻¹log^{3/2} r) and the blind
    reconstruction's C|λ|^{1/16}log^{3/2}(e/|λ|).
- **(b) Decoupling constant 1/16 in the writer's proof: VERIFIED** (§3.2, Proposition 4.1). It matches the blind
  reconstruction's T4′. The appendix's two-point reduction is consistent: over two ordered pairs, μ²|w₁w₂|ρ/(8ε²) =
  |α₁α₂|ρ/(2ε²) with α_j = μw_j/2.
- **(c) Factor 4/s_h²: VERIFIED.** The lower-bound remainder δ log E e^{−(λ/δ)ℛ} is bounded by the same η₁ + η₂, because
  δ ≤ 1 and 1/δ ≤ q: the bound for θ = −2λ/δ is termwise at most the one for θ = 2qλ with 1/q ≤ 1. The assembly then
  divides by λ²V_r/2 ≥ λ²s_h²r²/4. This improves the constructor's 8/s_h² and 2η₁ + 2η₂.
- **(d) Lemma 6.1, Proposition 7.1 and the rates: VERIFIED** (§3.2). The constants −0.4τ², −1.4τ² and 3τ² hold with
  margin; the maxima over τ ≤ 1/15 with η = τ²/16 are −0.4332τ², −1.4243τ² and 2.5356τ².
- **(e) Uniform Theorem 2: VERIFIED** (diagonal argument, §3.2).
- **(f) Rescaling to ‖Δh‖_∞ = 1 and the constants of Remark 8.1: VERIFIED, except M1.**
  - The scaling λ₀(h) = λ₀(h/G)/G, C(h) = G^{1/8}C(h/G), r₁(h) = r₁(h/G) is correct, since Λ_r^h(λ) = Λ_r^{h/G}(Gλ) and
    (2.3) is scale invariant.
  - For the test function, Δh = (1−s)(3s−1), G = 1 (the maximum of |Δh| is 1, at s = 0), ‖Δh‖² = 2π/15 and
    s_h² = π²ζ(3)/30.
  - The numbers were recomputed independently (§3.6). All agree except the 3% threshold (M1).
- **(g) Remark 8.2 (exponent ¼): VERIFIED.**
  - With δ = λ^α, (V1) is O(λ^{1−α} log), η₁ = O(λ^{1/2−α} log^{3/2}) and the other η_i do not change. Every α ∈ (0, ½) gives
    a vanishing error, and α = ¼ gives O(λ^{1/4} log^{3/2}).
  - The ℓ² loss of the lattice bound relative to the variance is correctly identified.
  - The last sentence is heuristic (O7).
- **(h) Numerical appendix: evidence only, correct.** "No proof depends on them" is accurate.
  - I reran `decoupling_two_point.py` and `gef_sim.py` single-threaded. Both reproduce their `.out` files exactly (0.476 at
    ρ = 0.99, ε = 1, α = 2; Table 1 digit for digit) in about 50 s each.
  - Table 1 matches `gef_sim.out` after rounding. The quadrature column matches my own values (§3.6).
  - "Within two standard errors" holds; the worst case is r = 8, at 1.73 standard errors.
  - No unproved claim is stated as a result; the only tension is O4.

### 3.4 Scope (pass)

- **Answer.** The paper presents N077 as solved (YES), with Theorem 1 as the quantitative core. This is consistent with
  `AUDIT.md` and stronger than the verified forms (BEYOND (a), now verified).
- **Not claimed.** The paper does not claim cumulant bounds, analyticity of Λ_r, asymptotics of the ratios P/Φ̄ themselves,
  or anything for general splittable fields or other ensembles. Questions 9.1–9.5 state these as open.
- **Constants.** They are stated honestly as effective but huge (Remark 8.1: 3% only for astronomically small |λ|, and
  Theorem 2 and Corollary 3 informative only for astronomically large r). The fixes are the threshold value (M1) and the
  wording "very large" for λ₀ (P1).
- **Companion relation.** The statement in §1.3 is exact; I checked it against the compiled companion:
  - Theorem 1.1(a)–(c), Corollary 1.4 and Remark 3.8 are described correctly.
  - Problem 7.2 ("Small κ") is answered by Corollary 3, and Problem 7.4 ("The intermediate range") by Theorem 2.
  - Problems 7.1 and 7.3 are said to remain open.
- **Novelty.** The hedge is adequate ("As far as we can tell"; "The tools are standard"; Gaussian interpolation credited as
  classical to Kahane and Talagrand; the lattice tools credited to the companion).
  - Talagrand's book itself traces the interpolation method to Slepian (1962) and attributes the proof of its Proposition
    1.3.3 to Kahane [Ka86], so the credit is fair.
  - An arXiv search ("moderate deviations" with "entire function", "linear statistics" with "Gaussian entire",
    "splittable") found no competing result. arXiv:1606.03988 proves central limit theorems for geometric statistics, and
    arXiv:2406.20003 treats deviations of zero counts of spectrograms; neither addresses moderate deviations of smooth
    linear statistics.

### 3.5 References (pass after C1, C2)

All third-party sources were downloaded to `/tmp` only.

- **[NS10].** The quote is verbatim against `data/src/P067/ICM2010-final.tex` l. 544–567. `\Prob` is `\mathbb{P}`, as in the
  source, and only the label and `eq:var1` → `eq:variance` are adapted, as stated. The page location is wrong (C2). The
  bibliography entry [Ts08] is the survey's `Tsirel`, arXiv:0801.1050.
- **[Ts19].** (1.5) carries the condition λ log²r → 0; the footnote says n(r,h) was written "mistakenly" instead of
  n − En; and it contains "sketchy proofs ... Detailed ... proofs are available now".
- **[Ts18].** Theorem 1.5 and Corollary 1.6 are as described.
- **[Ts16].** §1 contains "leaves a small gap" (O6).
- **[NS11].** Lemma 2.2 is the covariance formula.
- **[Ta11].** Lemma 1.3.1 is the interpolation formula (1.40).
- **[DZ98].** Theorem 2.3.6 is the Gärtner–Ellis theorem.
- **[KR60], [Cu42], [FH99], [ST04], [HKPV09].** These are cited only for classical facts, and the statements are standard.
- **[BG17].** Wrongly credited with an interpolation argument (C1).
- **[RV19].** Proposition 2.4 and Remark 2.6 support the credit.
- **Metadata.** All 11 arXiv ids match the arXiv API (titles, authors, years). Journal data for [BG17], [RV19], [Ka86], [Cu42],
  [KR60], [FH99], [ST04] and [NS11] match the DOI metadata registry.
- **Companion numbering.** The cited items of [Iva26] (Lemmas 2.4, 3.1, 3.2, 3.4(a), 4.3(c), Theorem 1.1, Corollary 1.4,
  Remark 3.8, Problems 7.1–7.4) have the numbers and contents stated.
- No invented references.

### 3.6 Independent recomputation (Remark 8.1, Appendix A)

`code_audit1/budget_check.py` implements the formulas as printed in §§5.1–5.3 (not the paper's script) with mpmath at 40
digits. It computes V_r by Lemma 2.2(c), with the angular integral of A(t) = ∫Δh(x)Δh(x + te₁) dm(x) done in closed form, and
finds the thresholds by bisection. It runs single-threaded in 8 s.

| Quantity | Paper | Auditor |
|---|---|---|
| s_h², C₁, c₄, c₅ | 0.395, 18.5, 7.5, 147 | 0.395461, 18.4625, 7.5053, 146.842 |
| ∫k dm | 0.944093284041 | 0.944093284047 (quadrature); πζ(3)/4 = 0.944093284041 |
| V_r/(s_h²r²) at r = 2.6, 3, 5, 8, 10, 30 | 0.507, 0.588, 0.807, 0.914, 0.942, 0.993 | 0.5070, 0.5876, 0.8067, 0.9136, 0.9423, 0.9929; nondecreasing on a grid of r ∈ [2.6, 2000] |
| V_r/r² at r = 2, 3, 5, 8, 10 (Table 1) | 0.1388, 0.2324, 0.3190, 0.3613, 0.3726 | 0.13877, 0.23236, 0.31903, 0.36129, 0.37264 |
| λ₀ | 5.6·10⁻⁵ | conditions hold exactly for λ ≤ 6.78·10⁻⁵, so 5.6·10⁻⁵ is valid (O2) |
| r₀′ | 38 | conditions of §5.3 hold for all r ≥ 37.28 (monotone) |
| η_I(10⁻²⁰), η_I(10⁻²⁵), η_II(10⁻²⁵) | 0.88, 0.015, 1.3·10⁻⁴ | 0.876, 0.01542, 1.28·10⁻⁴ |
| C | 3.9·10⁶ | 3.862·10⁶ with λ₀ = 5.62·10⁻⁵ |
| 3% threshold for max(η_I, η_II) | 5.6·10⁻²⁵ | **7.03·10⁻²⁵** (M1); with Cλ^{1/8} instead it would be 1.3·10⁻⁶⁵ |

Lemma 3.1 and the other numerical constants in the appendix (0.959, 0.658, 0.914, 4.0444, 0.04493, 0.690, 4.2485) are
consistent with my hand bounds in §3.2.

### 3.7 Files written by this audit

- `paper/tsirelson-moderate/AUDIT_paper_1.md` (this file).
- `paper/tsirelson-moderate/code_audit1/budget_check.py` (12 KB, single-threaded).
- Scratch files only in `/tmp/audit1_tm` and `/tmp/audit1_gd`.
- No git write command was run, and the paper, `STATUS.md` and `code/` were not modified.

## Re-review of revision 1

**Verdict: PASS** (paper auditor 1, 2026-12-08, re-review). No required fix remains.

Audited version: `main.tex` md5 94f51e1b4918b052832beadaa7f03975 and `main.pdf` md5 c94f4001f50685b806638e0fef3f5413. Both
match `STATUS.md` (l. 24) and `REVISIONS.md`. `AUDIT_paper_2.md` was again not opened.

- **Only the listed passages changed.** A word-level diff against the first draft (md5 95df8691…, kept in `/tmp/audit1_tm`)
  shows changes on exactly five lines, the ones listed in `REVISIONS.md`: l. 56 (abstract), l. 80 (§1.1), l. 122 (§1.2),
  l. 153 (§1.3) and l. 680 (Remark 8.1). The line count is unchanged (802), and no theorem, proof, constant, equation or
  reference changed.
- **M1 (applied correctly).** Remark 8.1 now reads "for |λ| ≤ 7·10⁻²⁵ (and all r ≥ 38), but not for |λ| ≥ 7.1·10⁻²⁵". My
  `code_audit1/budget_check.py` formulas give:
  - max(η_I, η_II) = 0.02995 at λ = 7·10⁻²⁵, and the bound is monotone and ≤ 0.03 on (10⁻²⁰⁰, 7·10⁻²⁵];
  - 0.03010 at 7.1·10⁻²⁵, and the bound is increasing and > 0.03 on [7.1·10⁻²⁵, 6.78·10⁻⁵], which covers all λ ≤ λ₀;
  - the exact threshold is 7.035·10⁻²⁵, between the two stated values.

  "Not" refers to the bound of Theorem 1, which is uniform in r ≥ 38, as the sentence says. `STATUS.md` l. 19–20 and l. 114
  are updated consistently.
- **C1 (applied correctly; merged wording accurate).** The new sentence reads: "It has been used by Rivera and Vanneuville
  [RV19] to compare ...; the earlier quasi-independence estimate of Beffara and Gayet [BG17], for the signs of a Gaussian field
  at finitely many points, was obtained by a total-variation bound instead." It matches the sources:
  - [RV19], Proposition 2.4 and Remark 2.6, is an interpolation X_t = √t X + √(1−t) Y with Y having independent blocks, used
    for the quasi-independence of nodal lines.
  - [BG17], Theorem 4.3 of arXiv:1605.08605v2, bounds d_TV between the laws of the signs of the coordinates of X and of the
    block-independent Y. It is applied to the field values at lattice points and proved via Pinsker's inequality. BG17
    (2016) is earlier than RV19 (2017).
  - "It" still refers to Gaussian interpolation. `STATUS.md` l. 49–50 is updated consistently.
- **C2 (applied correctly).** §1.1 now reads: "We quote the passage from pages~8--9 of the arXiv version of \cite{NS10}".
  `STATUS.md` l. 4, which gives "page 9" for the question sentence alone, remains correct.
- **P1 (applied correctly).**
  - Abstract: "All constants are effective, but the error bound is informative only for $\lambda$ astronomically close to
    $0$." This is accurate: max(η_I, η_II) < 1 only for λ < 1.44·10⁻²⁰.
  - §1.2: "The constants ... are explicit (Section 5); $C$ is very large and $\lambda_0$ is small (Remark 8.1)."
  - Remark 8.1, first sentence (the other audit's fix): "All constants in the proof are explicit; the constant $C$ is very
    large and $\lambda_0$ is small." This is accurate (C ≈ 3.9·10⁶, λ₀ = 5.6·10⁻⁵).
- **Build.** Three pdflatex passes on a copy in `/tmp/audit1_rev1` give exit 0, no warnings, no undefined references or
  citations, and no overfull or underfull boxes; the PDF has 15 pages. The PDF Author is "Curated by Paata Ivanisvili", with
  Creator and Producer empty. The text of the fresh build (pdftotext) is identical to that of the shipped `main.pdf`, and the
  acknowledgment is unchanged.
- **Optional (not required).**
  - `STATUS.md` l. 153 still lists [BG17] and [RV19] among the references whose "content [was] not inspected". The paper
    audits have now inspected both, so the line could be updated.
  - The earlier optional remarks O1–O10 remain optional.

Files: the only edit in this re-review is this appended section. Scratch files are in `/tmp/audit1_rev1`, and no git write
command was run.
