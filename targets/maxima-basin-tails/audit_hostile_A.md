# Hostile audit A — `maxima-basin-tails` (N067(b)), constructor_A.md

Curated by Paata Ivanisvili

Auditor: hostile auditor A. Version audited: `constructor_A.md`, md5 62efa6c761914380c886d81f48f7439f, 485 lines,
and `code_A/` (margins.py, sim_star.py and their outputs) as of Mon Dec 21 2026, 01:10 PST.
Files not read (independent check): `blind_reconstruction_A.md`, `blind_statements_A.md`.
External sources were downloaded afresh into `/tmp/audH_mbt/` (not into the repository): the arXiv source of
Gass–Stecconi (arXiv:2305.17586, e-print of v2, 19 Jul 2023) and of NSV (arXiv:math/0510654v3).

Started: Mon Dec 21 2026, 01:10 PST.

## Status
Complete (Mon Dec 21 2026, 01:53 PST).
- Theorem 4.3: VALID WITH FIXES (editorial).
- Proposition 5.8: VALID WITH FIXES (cosmetic).
- Lemmas 6.2–6.3: VALID WITH FIXES (one rounding in Lemma 6.3).
- Theorem 6.4: VALID.
- Novelty: new as far as the searches reach, with a partial answer to N067(b).

The fixes are listed in §8 and the verdicts in §9.

## 1. External inputs, checked against the sources (01:12–01:18 PST)

**1.1 Gass–Stecconi, Theorem 1.1.** Source `NodalMoments.tex` (arXiv v2), `\label{thm1}`, verbatim:
"Let p,d be positive integers, U be an open subset of R^d (resp. C^d) and F be a Gaussian random field from U to R^d
(resp. C^d) with a.s. C^p (resp. holomorphic) sample paths. Assume that, for every x ∈ U, the random Gaussian vector
(∂^α F(x))_{|α|≤p−1} is non-degenerate. Then for every compact subset K of U, E[#Z(F,K)^p] < +∞",
with Z(F,K) = {x ∈ K : F(x) = 0}. The constructor's quotation is exact (real case). The proof localises
(non-degeneracy of the multi-point Kergin interpolant on a small convex ball around each point, by continuity), so
no non-degeneracy of (F(y_1),…,F(y_p)) at distant points is needed. Theorem 1.2 of the same paper (critical points of a
scalar field) is *not* what is used, and is not needed: F = f′ − z̄f is not a gradient field, and its 1-jet is
non-degenerate (checked in §2.5 below).
Bibliography: PTRF 190 (2024) 1167–1197, DOI 10.1007/s00440-024-01273-5, received 21 Jul 2023 (the date of arXiv v2),
revised 7 Feb 2024. The publisher's text is paywalled, so the numbering "Theorem 1.1" could be confirmed only for
arXiv v2; the abstract of the published version states the same hypothesis ("Taylor polynomial of order p …
non-degenerate"). Editorial: cite "arXiv:2305.17586v2, Theorem 1.1 (= PTRF 190 (2024))".

**1.2 NSV Theorem 1.4.** Source `intro_a.tex`, `\label{th.longcurve}`, verbatim: "Let R ≥ 1. The probability of the
event that there exists a gradient curve joining ∂Q(0,R) with ∂Q(0,2R) does not exceed Ce^{−cR(log R)^{3/2}}", where
Q(w,s) is the square centred at w with side length 2s (`\newcommand{\Q}{\partial Q}`). Theorems share the equation
counter after Definition 1.1, so the numbering 1.2 (partition), 1.3 (diameter), 1.4 (long curve) is right.

**1.3 NSV §12.3** (`section12.tex`), verbatim: "Another characteristic of the random partition is the number M of basins
that meet at the same local maximum. … It is also interesting to look at the decay of the tails of M. Probably, some
lower bound can be extracted from the analysis of perturbations of the polynomial z^n − 1 similar to the one we did
in Section 9." No statement on M is proved in NSV. The constructor's star g = z^N − R^N is exactly this suggestion.

## 2. Upper bound: (P0), Lemma 4.1, Lemma U2, Lemma 4.2, Theorem 4.3 (01:19–01:35 PST)

**2.1 (P0).** Checked against [P] = `paper/gef-basins/main.tex`. The Palm expectation is defined there (in **§6**, not §5
as the constructor writes) for Borel phase-invariant φ ≥ 0 by E⁰[φ] = λ_M^{-1} E Σ_{m∈𝓜_f∩Q} φ(T_m f), Q = [0,1)²,
λ_M = 1/(3π). 𝒫₀ is defined in **§7** (not §6). Take φ = the Borel version (Lemma Nmeas) of g ↦ 1{M_g(0) ≥ N}1_{𝓜_g}(0).
It is phase invariant (U_{λg} = U_g + log|λ|). On 𝒫₀, which is translation invariant, M_f(m) = M_{T_m f}(0) by
translation covariance (U_{T_q f}(z) = U_f(z+q), which I re-derived). So the sum equals Y_N(f) on 𝒫₀, and
P⁰{M ≥ N} = 3π E Y_N. Correct.

**2.2 Lemma 4.1.** Correct. If z ∈ B_j and m ∈ B̄_j, then |z − m| ≤ diam B̄_j = diam B_j ≤ ρ. On 𝒫₀ the B_j are open,
pairwise disjoint and of area π, so nπ ≤ πρ² for every finite subfamily. No finiteness of M(m) is needed.

**2.3 Lemma U2** ([N066] lines 58–73, re-derived line by line). Take a basin B = B(b) with B̄ ∩ D̄(0,ρ) ≠ ∅ and diameter
d ∈ (2^jρ, 2^{j+1}ρ]. Some z ∈ B has |z − b| > 2^{j−1}ρ = 8R_j, and |b| ≤ ρ + d ≤ 64R_j. Then
|z − w|_∞ > (8/√2 − ½)R_j = 5.16R_j > 2R_j, and the gradient curve from z to b contains an arc joining ∂Q(w,2R_j) with
∂Q(w,R_j). There are at most 129² grid centres w, and NSV Theorem 1.4 with translation invariance gives the bound.
The summation uses R_j(log R_j)^{3/2} ≥ 2^jR₀(log R₀)^{3/2}, 2^j ≥ 1 + j, and log R₀ ≥ ½ log ρ for ρ ≥ 256. Correct.
Nothing in it treats the point 0 as special, as the constructor says.

**2.4 Theorem 4.3.** Correct.
- Take N ≥ 4·256², so ρ = √N/2 ≥ 256.
- On 𝒫₀, suppose Y_N(f) ≥ 1, i.e. some m ∈ 𝓜_f ∩ Q has M(m) ≥ N > ρ². Lemma 4.1 gives a basin B with m ∈ B̄ and
  diam B > ρ. Since |m| ≤ √2 < ρ, f ∈ E_ρ ⊂ A′.
- Y_N ≤ X·1_{A′} on 𝒫₀, hence a.s. (𝒫₀ contains a Borel set of full measure).
- Cauchy–Schwarz and P(A′) = P*(E_ρ) ≤ C₁e^{−c₁ρ(log ρ)^{3/2}} give the bound.
- For N ≥ 16, log(√N/2) ≥ ¼ log N, so the exponent is (c₁/2)(√N/2)(log ρ)^{3/2} ≥ (c₁/32)√N(log N)^{3/2}.
- Small N are absorbed into C.

The measurable cover A′ is legitimate: P* is induced by the probability measure γ.

**2.5 Lemma 4.2 (second moment), with code** (`code_audit_A/jet_check.py` → `jet_check.txt`).
- *Hypotheses of Gass–Stecconi Theorem 1.1* (p = d = 2, U = R², K = Q̄). F = f′ − z̄f is a centred Gaussian field R² → R²,
  real-linear in the ξ_k, with real-analytic (so C²) paths a.s. It remains to show that (F, ∂₁F, ∂₂F)(x) is
  non-degenerate for every x. The theorem needs only that, pointwise (§1.1); no multi-point condition is required.
- *x = 0, symbolic (sympy).* f was truncated at degree 6. J₀ = A(ξ₀, ξ₁, ξ₂)^T with A = [[0,1,0],[−1,0,√2],[i,0,i√2]],
  which does not depend on ξ₃…ξ₆; det A = 2√2 i, |det A|² = 8. This is exactly the constructor's matrix.
- *Translation identity, symbolic.* I checked F_f(x+z) = e^{zx̄+|x|²/2}F_{T_x f}(z) with a generic degree-5 polynomial;
  the difference is identically 0. It follows that J_x(f) = B_x J₀(T_x f), where B_x is lower triangular with diagonal
  e^{|x|²/2} ≠ 0.
- *Independent covariance check (mpmath).* J_x = M(x)(f, f′, f″)(x), with M = [[−x̄,1,0],[−1,−x̄,1],[i,−ix̄,i]] and the
  covariance of (f, f′, f″)(x) taken from the kernel e^{zw̄}. Then det Cov J_x = 8e^{3|x|²} at 12 points
  (ratio 1.0000000), and all eigenvalues are positive. The vector is circular complex Gaussian, so a positive definite
  complex covariance means it is non-degenerate as a vector in R⁶.

So E #Z(F, Q̄)² < ∞, and X ≤ #Z(F, Q̄) because maxima are zeros of F off 𝒵_f. Correct.

**Verdict on the upper bound: VALID WITH FIXES (editorial only):**
- (U-a) "[P] §5" → §6 (Palm measure); "[P] §6" → §7 (𝒫₀).
- (U-b) Cite "Gass–Stecconi, arXiv:2305.17586v2, Theorem 1.1 (published PTRF 190 (2024) 1167–1197)". The theorem's
  number could be checked only in the arXiv version.

## 3. The robust star (§5): Lemmas 5.1–5.7, Proposition 5.8 (01:19–01:40 PST)

All displayed inequalities were recomputed by hand and in `constants_check.py` (mpmath, 60 digits), at
N ∈ {100, 101, 150, 1000, 10⁶} with R = √N/3, the extreme case for every R-dependent bound. Output: `constants_check.txt`.

**3.1 Lemma 5.1.** Correct: s = ½ − R(e^{1/N} − 1) ≥ ½ − 1.006/(3√N) ≥ 0.4664, and D̄(z, s) ⊂ D̄(0, R₁). Note that this
uses R ≲ √N (R ≤ √N/3).

**3.2 Lemma 5.2.** I re-derived (a)–(d):
- ∇_v W = 2N conj(φ′)(∂_z̄ U)∘φ = z̄∇U.
- V̇ = NŻ/Z = −(N/|Z|²)∇W.
- Π = N(t² − te^{iy})/|e^v − 1|², which gives W_{g,x} = −Nt(cos y − t)/|e^v − 1|² − |z|² and
  W_{g,y} = Nt sin y/|e^v − 1|².
- ∇W_f = ∇W_g + conj(E), so W_{f,x} = W_{g,x} + Re E and W_{f,y} = W_{g,y} − Im E (sign as used).

`gradW_check.py` confirms (a), (c), (d) and the sign by finite differences of W_f itself (§6), and `star_direct.py`
evaluates ∇W_f on concrete f (§6).

**3.3 Lemma 5.3** (imported β-bounds). Correct. Exact values on a polar grid: min Re β = 0.58198, max |β| = 1.58198,
min_{|v|=1}|e^v − 1| = 0.63212 (constants used: 0.415, 1.585, 0.232).

**3.4 Lemma 5.4 (maximum disk).** Correct.
- Every bound checked: |f| ≥ 0.99R^N; |f′/f| ≤ 5N2^{−N} (needs R ≥ ½ in 2N/R ≤ 4N); |f″/f| ≤ 17N²2^{−N};
  |w_f| ≤ ½; ⟨∇U_f, z⟩ = Re(zf′/f) − |z|² < 0 on |z| = R/2; |∇U_f(0)| = |h′(0)|/|f(0)| ≤ 2^{−N}/(40N).
- The localisation argument is right: G(s) = (d/ds)U_f(sm), G′(s) = mᵀ Hess U_f(sm) m ≤ (−1 + |w_f|)|m|² ≤ −½|m|²,
  G(1) = 0. Hence |m| ≤ 2|∇U_f(0)| ≤ 2^{−N}/(20N), which is stronger than the 2^{−N} claimed.

**3.5 Lemma 5.5 (channel), the point the constructor flags as delicate.** Correct.
- On T: t ∈ [2^{−N}/e, 0.4966], |z| ∈ [(R/2)e^{−1/N}, R], |e^v − 1| ∈ [0.5034, 1.4966], and cos y ≥ 0.8776 > t, so the
  first term of W_{g,x} is ≤ 0.
- Inequality (5.1) is right: |z| ≤ R ≤ Re^{1/N}, so Lemma 5.1 applies, and 100(0.5034 − 10^{−34}) ≥ 50.3.
- *x-component:* W_{g,x} ≤ −0.0612 and |E| < 2^{−N}.
- *Top side:* the step 2^{−N} ≤ et is exactly the definition of x_L = −N log 2 − 1 (t ≥ 2^{−N}/e on T).
  R/N ≤ 1/(3√N) ≤ 1/30 holds with equality at N = 100, R = √N/3. This gives |E| ≤ (0.003873 + 0.04003·2^{−N})t ≤ 0.005t
  against W_{g,y} ≥ 0.214Nt.
- Both sides carry the factor t, so the margin is in fact large in relative terms: ratio ≥ 0.209N/0.005 ≈ 42N. The true
  model ratio is far smaller: max |E|/W_{g,y} = 2.0·10⁻⁵ at the worst (N, R), see §3.7.
- The inequality |Π| ≤ 2.0137Nt is weaker than the true 1.9865Nt, but valid.

**3.6 Lemma 5.6 (disc).** Correct, with one numerical slip.
- Rouché on the Jordan curve φ(∂D_a): |g| ≥ 0.232R^N > ε.
- No critical point: |f′| ≥ (1/e − tiny)NR^{N−1} ≥ 0.3678NR^{N−1}, while |z||f| ≤ 1.7358R²R^{N−1} ≤ 0.1929NR^{N−1}.
  This is where R² ≤ N/9 is used. Code value: 1.7358/9 = 0.19287.
- Arc: ⟨∇W_f, v⟩ = N Re β(v) + Re(Ev) − |z|²x ≥ 0.415N − 0.1134N − 2^{−N}.
- **Slip (fix S-1):** the text says "|z|² ≤ 1.0202 R²", but on D_a, |z|² ≤ e^{2/N}R², and e^{2/N} = 1.0202013 > 1.0202
  at N = 100. Also 1.0101² = 1.0203020 > 1.0202. The bound actually needed, |z|² ≤ e^{2/N}N/9 ≤ 0.11336N ≤ 0.1134N,
  is true, so the conclusion is unaffected.
- **Imprecise remark (fix S-2):** "(The constraint R ≤ √N/3 is used only here …)" is not accurate. An R-upper bound is
  also used in Lemma 5.1 (R(e^{1/N} − 1) ≤ 0.0336) and in Lemma 5.5 (R/N ≤ 1/30 for the top side; R ≤ N for the
  x-component). Only the form R² ≤ N/9 is specific to Lemma 5.6.

**3.7 Grid over (N, R), including intermediate radii** (`margins_grid.py` → `margins_grid.txt`). This implementation
is independent of code_A and works in log space. It uses N ∈ {100, 101, 102, 103, 110, 128, 150, 200, 300, 500, 1000,
3000, 10⁴, 10⁵}, with 12 radii per N spread over [½, √N/3] (code_A checked only the two end points). For each condition
of Lemmas 5.4–5.6 I computed the ratio (the proof's perturbation bound)/(model margin), using the proof's own Cauchy
constants. Worst cases:

| condition | worst value | where |
|---|---|---|
| 5.4 bound on \|w_f\| (< 1) | 1.2·10⁻²⁵ | N=100, R=½ |
| 5.4 \|m\|/2^{−N} | 4.3·10⁻⁴ | N=100, R=½ |
| 5.5 x-side, E/(−W_{g,x}) (< 1) | 6.9·10⁻³⁴ | N=100, R=½ |
| 5.5 top/bottom, E/W_{g,y} (< 1) | 2.0·10⁻⁵ | N=100, R=√N/3 |
| 5.5 \|E\|/t (proof: ≤ 0.005) | 9.6·10⁻⁴ | N=100, R=√N/3 |
| 5.6 arc, model min ⟨∇W_g,v⟩/N (proof: 0.30) | 0.582 | — |
| 5.6 arc, E/⟨∇W_g,v⟩ (< 1) | 1.3·10⁻³⁴ | — |
| 5.6 max \|z\|²/N (proof: ≤ 0.1134) | 0.113356 | N=100, R=√N/3 |
| 5.6 \|z\|\|f\|/\|f′\| bound (< 1) | 0.191 | N=10⁵, R=√N/3 |

All are satisfied, and the worst cases sit at the end points of the R-range, as monotonicity predicts.

**3.8 Lemma 5.7 (funnel).** Correct.
- ∂K is as described: the top side meets ∂D_a at (−√3/2, ±½), and the arc points with |θ| > 5π/6 lie in int T.
- The corners (x_L, ±½) are convex. The corners (−√3/2, ±½) are re-entrant, with interior angle 240°.
- At every corner both strict inward conditions hold, because each was proved on a closed piece: Lemma 5.5 includes
  x = x_L and y = ±½, and Lemma 5.6 covers the whole circle. This is what [P, Lemma trap] needs.
- The τ* argument, flow(b) (no critical points in φ(K)) and sink are applied correctly. The same funnel was audited
  VALID in N066.

**3.9 Proposition 5.8.** Correct.
- (a) Rouché per sector. The a_k are distinct because φ(D_a) ⊂ {|arg z| ≤ 1/N} and 2π/N > 2/N.
- (b) p₀ = φ(−N log 2), with x_L < −N log 2 < −0.7. p₀ ∈ ∂D_m, f(p₀) ≠ 0 and ∇U_f(p₀) ≠ 0. Forward, the funnel gives
  termination at a₀. Backward, the maxdisk lemma ("every ascending gradient curve that meets D stays in D and converges
  to m") applies to Γ₀ traversed backwards. So Γ₀ ⊂ B(a₀) and m ∈ closure B(a₀).
- Rotation: f_k = f(ω^k·) ∈ 𝓕, U_{f_k} = U_f(ω^k·), and ∇U_{f_k}(z) = ω^{−k}∇U_f(ω^k z), so rotated gradient curves are
  gradient curves. By uniqueness in D_m = ω^k D_m, every f_k has the same maximum m.
- (c) N distinct basins B(a_k) of simple zeros contain m in their closures. The argument is deterministic for every
  f ∈ 𝓕, not only on 𝒫₀.
- (d) is trivial.

**3.10 Direct test on concrete f inside the proposition's range** (`star_direct.py` → `star_direct.txt`; results in §6).

## 4. Small-ball bounds: Lemmas 6.1–6.3 (01:19–01:40 PST, by hand; code in §6)

**4.1 Lemma 6.1.** Correct.
- On ∩G_k ∩ G_∞: Σ_{k≤K}δ_kρ₁^k/√k! ≤ η/2, and the tail is ≤ η/2 (c_k = 0 for k > n, K ≥ n).
- P(G_k) ≥ δ_k²e^{−(|c_k|+δ_k)²} ≥ δ_k²e^{−4}.
- Markov with E|ξ| = √π/2 (Rayleigh, σ² = ½) gives P(G_∞^c) ≤ ½.
- Independence of the ξ_k gives the product.

**4.2 Lemma 6.2 (R = ½).** Correct. Every line re-derived:
- c_N = 1, c₀ = −2^{−N}/√N!, η = 4^{−N}/(100N√N!).
- Δ = log 16π + N log 16 + 2 log(100N) = 299.597 at N = 100. This is the tightest line (≤ 3N = 300); the slope
  log 16 + 2/N < 3 keeps it true for N > 100.
- K + 1 ≤ N + 1 + 3N/log N ≤ 1.662N (166.14 vs 166.2 at N = 100).
- Λ ≤ ½N log N + 0.8863N + 2.25 log N + 6.31 ≤ ½N log N + 1.06N.
- 2(K+1)Λ ≤ N² log N + 6.568N² at N = 100 (≤ 6.57N²).
- Σ log k! ≥ ½N² log N − ¾N² − ½N + ¼.
- Total: Φ ≤ ½N² log N + 7.40N².
- The choice of K and δ_k < 1 (k! < 16π/η² for k ≤ K) are right.

**4.3 Lemma 6.3 (R = √N/3).** Correct, with one rounding slip.
- |c₀| ≤ (√e/3)^N ≤ 1.
- ρ₁² ≤ 0.146944N; log(1/η) ≤ 1.2918N + 1.25 log N + 5.11 ≤ 1.43N.
- Tail factor 1.288 ≤ 1.3. The step k log ρ₁ − ½ log k! ≤ ½k log(eρ₁²/k) ≤ ρ₁²/2 is right.
- log(6N+2) ≤ 0.065N; log(1/δ_k) ≤ 1.5685N; Φ ≤ 9.42N² + 15.14N + 4.69 ≤ 9.6N².
- **Slip (fix L-1):** "½(K+1)(log 0.049 + 1) ≤ −1.008(K+1)" is false in the 4th decimal: ½(log 0.049 + 1) = −1.007965.
  Either write −1.0079(K+1) ≤ −3.0237N, or keep ρ₁²/(K+1) ≤ 0.146944N/(3N+1) ≤ 0.04898, which gives
  ½(log 0.04898 + 1) = −1.00816 ≤ −1.008. Both versions give ≤ −3.02N, so nothing downstream changes.

## 5. Theorem 6.4 (lower bound) (01:19–01:40 PST)

Correct.
- A = T_q^{-1}(λ_N𝓕) is closed (T_q is continuous; a sup-bound on a compact disc defines a closed set), and P(A) = P(λ_N𝓕)
  because T_q preserves γ.
- Let B₀ ⊂ 𝒫₀ be Borel of full measure. For f ∈ A ∩ B₀, Proposition 5.8(d) applied to T_q f/λ_N ∈ 𝓕 gives a local
  maximum m′ of U_{T_q f} with |m′| ≤ 2^{−N} and M ≥ N.
- U_{T_q f}(z) = U_f(z+q) (re-derived: log|T_q f(z)| − |z|²/2 = log|f(z+q)| − |z+q|²/2), so m = m′ + q ∈ D̄(q, 2^{−N}) ⊂ Q,
  and M_f(m) ≥ N.
- Hence Y_N ≥ 1 on A ∩ B₀, and (P0) gives P⁰{M ≥ N} ≥ 3πP(A).
- The localisation |m′| ≤ 2^{−N} is what puts m in Q, and it is proved (§3.4; in fact |m′| ≤ 2^{−N}/(20N)).
- The small-N extension via monotonicity is right (3πe^{−10⁵} ≥ e^{−10⁵N²}).

The main theorem for N ≥ 3 follows with C = max(10⁵, C_upper).

## 6. Executable checks (`code_audit_A/`; all run with `nice -n 10`, one core) (01:20–01:47 PST)

[numerical; evidence only. The proofs are analytic, and these checks only test them.]

| script → output | what it checks | result |
|---|---|---|
| `jet_check.py` → `jet_check.txt` | Lemma 4.2: the matrix A, det A, the translation identity, det Cov J_x = 8e^{3\|x\|²} | all as claimed (§2.5) |
| `constants_check.py` → `constants_check.txt` | every displayed inequality of §5 at N ∈ {100, 101, 150, 10³, 10⁶}, R = √N/3 (60 digits) | all OK except "1.0202" (fix S-1) |
| `margins_grid.py` → `margins_grid.txt` | Lemmas 5.4–5.6 over 14 values of N (100 … 10⁵) × 12 radii in [½, √N/3] | all satisfied; worst ratio 2.0·10⁻⁵ (§3.7) |
| `gradW_check.py` → `gradW_check.txt` | Lemma 5.2(a),(c),(d) and ⟨∇U, z⟩ = Re(zf′/f) − \|z\|², by mpmath finite differences, 72 random cases | errors ≤ 1.5·10⁻²⁸ |
| `star_direct.py` → `star_direct.txt` | Proposition 5.8 on concrete f = g + h at N ∈ {100, 128}, R ∈ {½, 1.7, √N/3}, 26 perturbations each, at the allowed size (s = 1) | 156/156 cases pass |
| `smallball_check.py` → `smallball_check.txt` | Lemmas 6.2–6.3: every intermediate inequality and the exact Φ, for all N ∈ [100, 2000] and N ∈ {2500, 3000, 5000, 10⁴, 3·10⁴, 10⁵} | 0 failures |
| `lit_search.py`, `lit_search2.py` | point 8 (§7) | no prior result |

**`star_direct.py` in detail.**
- *Perturbations.* h = s·ε·P((R/R₁)·z/R) with |P| ≤ 1 on the closed unit disc, so that sup_{|z|≤R₁}|h| ≤ sε. The
  families are:
  - constants (2 phases) and tilts (2 phases);
  - z^{N/2}, z^{N−1}, z^N;
  - Blaschke factors with the zero at the channel entrance p₀, at p₀ rotated by π/N (between two channels), at 0 and at
    the zero R, each with 4 phases (a Blaschke factor maximises |h′| at its zero);
  - 3 random polynomials of degree 3N.
- *Method.* Computed in v-coordinates, where Im(zf′/f) is obtained with full relative precision; in z-coordinates the
  angular drift of size 2^{−N} ≈ 10⁻³⁰ is below double precision. The perturbation is therefore visible where it
  matters: at the entrance |E|/t ≈ 10⁻³, and W_{f,y}/t changes in the 3rd decimal.
- *Checked for s = 1, computed from f itself, not from bounds:*
  - max |w_f| on D_m ≤ 1.1·10⁻²⁶, and ⟨∇U_f, z⟩/|z|² = −1.00 on ∂D_m;
  - |m| ≤ 1.0·10⁻⁴·2^{−N} (the proof gives ≤ 5·10⁻⁴·2^{−N});
  - max W_{f,x} on T: −0.061 (R = ½) to −3.5 (R = √N/3);
  - min W_{f,y}/t on the top and bottom sides = 47.94 (N = 100) and 61.37 (N = 128), i.e. ≈ N sin ½, in every
    sector k;
  - min ⟨∇W_f, v⟩/N on |v| = 1: 0.58–0.69;
  - min (|f′| − |z||f|)/(NR^{N−1}) on φ(D_a) ≥ 0.30;
  - the descending curve from p_k reaches a_k for every k, never leaves the funnel K, and none is unfinished;
  - the N ascending curves from the p_k end at one point, m (spread ≤ 1.3·10⁻³³R).
- *Inflated perturbations, outside the proposition* (N = 100; worst Blaschke factors and tilt):
  - The certificate's critical condition (W_{f,y} > 0 on the top/bottom sides) still holds at s = 10⁵ and fails at
    s = 10⁶, for both R = ½ and R = √N/3. So the tolerance ε has a safety factor of about 10⁵ on that condition, in
    line with the worst-case ratio 2·10⁻⁵ of §3.7.
  - At s = 10⁶ the descents from p_k still reach a_k: the configuration is more robust than the certificate.
  - |m| grows linearly in s and reaches ≈ 2^{−N} at s ≈ 10⁴ (R = ½). That is consistent with the proof's
    |m| ≤ 2^{−N}/(20N) at s = 1.

## 7. Independent literature search (point 8) (01:30–01:36 PST)

Scripts: `code_audit_A/lit_search.py` → `lit_search.txt`, and `lit_search2.py` → `lit_search2.txt`. Raw API responses
are in `/tmp/audH_mbt/lit/`.
- **Primary sources, re-read.**
  - NSV07 §12.3 (verbatim in §1.3): it asks only for "the decay of the tails of M" and suggests perturbing z^n − 1.
    No statement is proved.
  - Nazarov–Sodin, ICM 2010 (arXiv:1003.4237) §2.2.3: "we expect that its average equals 8"; nothing on tails.
  - Abreu, JFAA 28 (2022), arXiv:2210.06721, identity (2): E N^max_z = 8 as a ratio of intensities; nothing on tails.
  - The GAF book (Hough–Krishnapur–Peres–Virág), Theorem 8.2.7, restates NSV. Searched for "local maxim", "meet at",
    "number of basins" and "tail of": nothing on M.
  - ETH lecture notes on gravitational allocation to GEF zeros (2017, lecture 6): nothing on M.
- **arXiv API, first pass.** 16 phrase queries (GEF ∧ basin / gradient / local maxima / critical points;
  "gravitational allocation"; "number of basins"; spectrogram ∧ local maxima; and others), newest first.
- **arXiv API, second pass.** Broad listings (all fields): "Gaussian entire function(s)", "Gaussian analytic
  function(s)", random zeros ∧ allocation, spectrogram ∧ zeros ∧ noise, plus author listings for Sodin, Nazarov, Abreu,
  Romero, Haimi, Feldheim, Ghosh and Krishnapur. That gives 268 distinct records, 83 of them submitted since
  2023-01-01, all screened by title and abstract. The output files list titles only for the 59 records with a
  mathematics category. The other 24 were screened with the same keyword filter; the 2 that matched are
  machine-learning papers that use "allocation"/"transport" generically. The only records related to critical points
  or maxima of the GEF are:
  - Haimi–Odelius–Romero, arXiv:2510.06821 (local repulsion between zeros and critical points);
  - Feldheim–Haimi–Koliander–Romero, arXiv:2406.20003 (hyperuniformity of zeros);
  - spectrogram papers (zeros of spectrograms with Hermite windows, colored noise, Stockwell transform).

  None treats basins at a maximum or tails of M.
- **OpenAlex, complete citer lists as of 2026-12-21.**
  - NSV07 (W2080797741): 71 citing works.
  - Abreu 2022 (W4309583150): 15 citing works.
  - Flagged by keyword: the gravitational-allocation papers (Poisson points, sphere, phase transitions); pairing of zeros
    and critical points; optimal transport of stationary point processes; the spectrogram book chapters. None concerns
    M or its tails.
  - December 2026 deposits:
    - DOI 10.5281/zenodo.25026503 (2026-12-09): proves E N_z < 8/3, and states "No numerical value of E N_z,
      neighbour-count tail, or maximum-degree law is asserted."
    - DOI 10.5281/zenodo.25040753 (2026-12-10): Hermite spectrogram peaks versus next-window zeros. No basins.
- **Web searches**, three queries: on tails of the number of basins at a local maximum; on NSV's z^n − 1 suggestion
  for M; and on gravitational allocation and basins at a local maximum. They return only the sources above.

**Conclusion:** within these searches I found no prior tail bound, upper or lower, for M, so there is no exact citation
to give. The constructor's §2 is confirmed: the counts of citing works match (8 NSV citers after 2025-06-01; 15 Abreu
citers). My search adds one irrelevant December 2026 deposit (zenodo.25040753).

## 8. Fixes (exact wording) (01:48 PST)

None of these changes a conclusion, or a constant that is used downstream.

- **(U-a)** §3, bullet "𝒫₀ ([P] §6)" → "𝒫₀ ([P] §7)". Bullet "Palm measure ([P] §5)" → "Palm measure ([P] §6)".
  The same applies wherever these section numbers recur.
- **(U-b)** In §2, the ledger and Lemma 4.2, cite: "L. Gass, M. Stecconi, arXiv:2305.17586v2, Theorem 1.1
  (published: Probab. Theory Related Fields 190 (2024) 1167–1197)". The theorem's number was checked in arXiv v2 only;
  the published text is paywalled.
- **(S-1)** Lemma 5.6, *Arc*: replace "|z|² ≤ 1.0202 R² ≤ 0.1134 N" by "|z|² ≤ e^{2/N}R² ≤ 1.0203 R² ≤ 0.1134 N".
  The old bound fails because e^{2/N} = 1.0202013 at N = 100, while e^{0.02}/9 = 0.11336.
- **(S-2)** Remark after Lemma 5.6, and §10 item 3: replace "(The constraint R ≤ √N/3 is used only here; R ≥ ½ only in
  Lemmas 5.4 and 5.5.)" by "(The form R² ≤ N/9 is used only here. Weaker consequences of R ≤ √N/3 are used in
  Lemma 5.1 (R(e^{1/N} − 1) ≤ 0.0336) and Lemma 5.5 (R/N ≤ 1/30; R ≤ N). R ≥ ½ is used only in Lemmas 5.4 and 5.5.)"
- **(L-1)** Lemma 6.3, *Tail*: replace "≤ ½(K+1)(log 0.049 + 1) ≤ −1.008(K+1) ≤ −3.02 N" by
  "≤ ½(K+1)(log 0.049 + 1) ≤ −1.0079(K+1) ≤ −3.02 N". The old constant fails because ½(log 0.049 + 1) = −1.007965.
  Alternatively, keep −1.008 and use ρ₁²/(K+1) ≤ 0.146944N/(3N+1) ≤ 0.04898.

Optional, not needed for correctness:
- Lemma 5.5 could use |Π| ≤ 1.9865Nt (= Nt/0.5034) instead of 2.0137Nt.
- Lemma 5.4 actually proves |m| ≤ 2^{−N}/(20N).
- Lemma 6.2's proof gives 7.4N², and its statement uses 7.5N².

## 9. Verdicts (01:48 PST)

- **Upper bound (Theorem 4.3): VALID WITH FIXES (editorial only: U-a, U-b).**
  - (P0) is exact on 𝒫₀ with the Borel versions of [P].
  - The measurable cover A′ is legitimate.
  - Lemma 4.1 and Lemma U2 are correct.
  - Lemma 4.2 checks out: the Gass–Stecconi hypotheses hold pointwise (det A = 2√2 i, the translation identity, and
    det Cov J_x = 8e^{3|x|²}).
  - The Cauchy–Schwarz step and the exponent c₁/32 are correct.
- **Robust star (Proposition 5.8): VALID WITH FIXES (S-1, S-2; both cosmetic).**
  - Every inequality of Lemmas 5.1–5.7 holds. They were checked by hand, at 60 digits, on a grid of 14 values of N
    times 12 radii, and directly on 156 concrete perturbed functions at N = 100 and 128.
  - The exponentially small margins at the channel entrance are proportionally large (ratio ≥ 42N in the proof; true
    worst-case ratio 2·10⁻⁵).
  - The funnel/trap argument covers the corners, including the two re-entrant ones.
  - The two halves of Γ_k (ascending to m, descending to a_k) are correctly certified.
- **Small-ball bounds (Lemmas 6.2–6.3): VALID WITH FIXES.**
  - Lemma 6.2 is VALID as written.
  - Lemma 6.3 needs L-1, a rounding in the 4th decimal. The conclusion exp(−10N²) is unchanged: every intermediate
    inequality holds for all N ∈ [100, 2000] and at sparse N up to 10⁵.
  - The exact exponents are 3.91N² + ½N² log N and 3.73N² at N = 100, both decreasing in N.
- **Lower bound (Theorem 6.4): VALID.**
  - Its own proof needs no change: A is closed, T_q preserves γ, m = m′ + q ∈ D̄(q, 2^{−N}) ⊂ Q, (P0), and the
    monotonicity step for N < 100.
  - It inherits only the cosmetic fixes S-1 and L-1 of its inputs.
- **Main theorem (§7):** exp(−CN²) ≤ P⁰{M ≥ N} ≤ C exp(−c√N(log N)^{3/2}) for N ≥ 3 is **VALID** (with the fixes
  above). It contains the target exp(−½N² log N − CN²) ≤ P⁰{M ≥ N} ≤ C exp(−c√N(log N)^{3/2}). The order of decay
  remains open (the exponent is between √N(log N)^{3/2} and N²).

No step is INVALID, so no weaker fallback statement is needed.

## 10. Novelty assessment (01:48 PST)

- **Status of the question.** It was asked explicitly in NSV07 §12.3 ("the decay of the tails of M"), with the hint to
  perturb z^n − 1. The searches in §7 found no prior tail bound, upper or lower. To the best of these searches the
  theorem is **new**, and it answers N067(b) partially: two-sided bounds, not the order of decay.
- **Upper bound.** The method is routine for experts. It combines the area-π argument of N066's Theorem U, re-centred
  at the maximum (Lemma 4.1), with NSV Theorem 1.4. The only genuinely new ingredient is the Palm conversion for
  maxima, with the second moment from Gass–Stecconi (2024), which became citable only recently. Novelty: modest.
- **Lower bound.** The ½N² log N shape is exactly NSV's suggestion. The real work is the rigorous robust-star
  certificate: a channel reaching into the maximum disk, an exponentially small tolerance 2^{−N} at the channel
  entrance, and the localisation of m. Taking R ≍ √N removes the logarithm, giving exp(−CN²). That rests on the
  observation that the star only needs N zeros at scale √N, which is overcrowding at the natural scale, not in a
  bounded disc. It is a simple but genuine improvement over the shape NSV's remark suggests. Novelty: moderate.
- **Overall.** A new, correct, partial result on a secondary question in NSV §12.3, suitable for a short note or a
  section of a paper on basin statistics. It is not a major advance: the order of decay (exponent between
  √N(log N)^{3/2} and N²) remains open, and both bounds are probably far from sharp.

## Work log (Pacific time, from `TZ=America/Los_Angeles date`)
- 01:10–01:18: protocol, constructor file (md5 checked), [P], N066 inputs. Downloaded Gass–Stecconi and NSV sources to
  /tmp. File created; §1 written.
- 01:18–01:26: `jet_check.py`, `constants_check.py`, `margins_grid.py`; hand audit of §§4–6; `star_direct.py`
  started in the background.
- 01:26–01:31: Lemma U2 re-derived; §§2–5 appended (01:30).
- 01:31–01:36: literature search (`lit_search.py`, `lit_search2.py`, web); `smallball_check.py`; §7 appended.
- 01:36–01:47: `gradW_check.py`; `star_direct.py` finished (156/156 pass, plus the inflated runs).
- 01:47–01:53: §6 and §§8–10 written; literature scripts rerun so they list only mathematics records; final checks.

Files not read at any time: `blind_reconstruction_A.md`, `blind_statements_A.md`. No git write command was run.
Files written: only this file and `code_audit_A/`. Third-party material is kept in /tmp only.
