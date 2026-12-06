# nazarov-q11 — Hostile audit (with literature duty)

Role: hostile auditor and literature check (ROLES.md). Date: 2026-12-06.

Audited versions:
- `constructor_A.md`: 48635 bytes, mtime 2026-12-06 08:50:59 UTC, md5 0d714963b801ac35adc7a8e16af10b6f.
- `NOTE.md`: 11086 bytes, mtime 08:52:37 UTC, md5 25dc8a1f6aa047a8fc0ce22b8a612f71. This version includes the coordinator's
  ledger update of 01:52 PT.
- `code_A/`: scripts and outputs, mtimes 08:03–08:29 UTC.
- Source: `catalog/papers/W001.md` and the raw HTML (W001-Q11, verbatim).

Independence:
- I did not read `blind_reconstruction.md`.
- I read only the header of `AUDIT.md`, and only after all the checks below were finished.
- Per the task message, this is the only file written. The coordinator may copy §0 into `AUDIT.md`.
- Scratch code is in `/tmp/audit_q11/`, not in the repository. The essential formulas and snippets are reproduced in §9.

## 0. Verdicts

| # | Claim (task numbering) | Where | Verdict |
|---|---|---|---|
| (1) | Circle: Φ = (1+e^{2it})^{−1/2}, f = Φ + e^{−it}Φ̄, g = e^{it}Φ + e^{−2it}Φ̄. Complementary spectra, f, g ∈ L^p (p < 2), f ḡ = 1 + sgn cos t, ∫ f ḡ dm = 1 | Thm 1, Rem 1.1 (C1) | **VALID.** Branch: the principal one, i.e. the boundary values of the analytic branch of (1+z)^{−1/2} on D with value 1 at 0. constructor_A states it; NOTE C1 does not (fix F-1). Flipping the root on one half-circle destroys the claim (§2.1). |
| (2) | Family with f ḡ ≡ 1; Lebesgue scale | Thm G, Lemma G5, Cor 2.8 (C2, C2', C3) | **VALID** as stated in constructor_A. The one-line summary in the task message and in the NOTE ledger update is inverted (fix F-2). Correct form: ∫ f ḡ = 0 is forced iff 1/p + 1/q ≤ 1, and pairs with f ḡ ≡ 1 exist in L^p × L^q iff 1/p + 1/q > 1. |
| (3) | Line, spectra at distance ≥ 1/2 | Thm L (C4) | **VALID.** |
| (4) | Q ⟺ {e^{int}} is hereditarily complete in every L²(w) with w, 1/w ∈ L¹ | Prop E, Cor E1, Cor E2 (C5, C5') | **VALID.** |
| (5) | Eventually periodic A: nested end patterns ⇒ P(A), which covers finitely many cuts; N = 2 classified | Lemma I, Cor I1, Thm N, Cor N1, Lemma 2C, Lemma F0, Thm F, Cor F1 (C6–C10) | **VALID.** |
| — | Lemma 9.1 (N = 3 inversion), the expansion T_1T_2 = U V̄ + R, Remark 8.1 | §8–§9 | **VALID.** The "type classification" in §9.1 is heuristic (fix F-4); it supports only [failed] tags. |
| — | Numerics | §10 (C13) | **Reproduced** independently at higher precision (§2.6, §3.3). |

**No fatal error found.** All fixes (§7) are minor:
- three are wording fixes in NOTE.md (F-1, F-2, F-3);
- one is a tag in constructor_A §9.1 (F-4).

**Strengthening found during the audit (§2.8).** The answer is NO even for real-valued even functions:
- f₂(t) = 2 Re(e^{it}(1+e^{4it})^{−1/2}) = √2 sgn(cos t)(cos 2t)₊^{−1/2};
- g₂(t) = 2 Re(e^{3it}(1+e^{4it})^{−1/2});
- both are real and even, with spec f₂ = {±1, ±5, ±9, …} and spec g₂ = {±3, ±7, ±11, …};
- f₂g₂ = 1 + sgn cos 2t, so ∫ f₂g₂ dm = 1.

**Novelty verdict: NEW AS FAR AS WE CAN TELL.** This covers:
- the negative answer (C1, C2, C4);
- the Lebesgue-scale answer C3(ii) (C3(i) is classical, K1);
- the explicit weight for which the integer exponential system is exact but not hereditarily complete (C5');
- the equivalence C5;
- the eventually periodic results C7–C10 (C7 with N = 1 is the classical one-cut argument, K2).

Residual risks:
- (a) Two sources were not read in full: Kazarian 1987 (review only) and Nikolski, *Hardy Spaces* (2019), Ch. 4 (table of
  contents only).
- (b) The construction is short and could be folklore.

One unrefereed 2026 preprint (Pai–Rocha–Yu, arXiv:2608.14393) contains a remark that, read with its stated L² hypotheses, would
give a special case of the positive answer. C5' refutes that reading (§8.3). Details and the query log are in §8.

## 1. Interpretation check

Verbatim W001-Q11 (the 2006, 2008 and 2010 captures are byte-identical, md5 c2c34084…): "Let f and g be two integrable functions
on the unit circumference such that |f||g| is integrable and the spectra of f and g are disjoint. Is it true that the integral of f
times g-bar over the unit circumference with respect to the Lebesgue measure must be 0?"

| Source wording | Reading (NOTE §2, constructor §0) | Check |
|---|---|---|
| "integrable functions on the unit circumference" | f, g ∈ L¹(T), complex-valued | matches; "g-bar" presupposes complex values |
| "\|f\|\|g\| is integrable" | f ḡ ∈ L¹ | identical, since \|f ḡ\| = \|f\|\|g\| |
| "spectra … disjoint" | spec h = {n : ĥ(n) ≠ 0}, spec f ∩ spec g = ∅ | the only meaning for L¹(T): Z is discrete, so the closed support of ĥ, the set of nonzero coefficients and the Beurling spectrum all coincide |
| "integral of f times g-bar … Lebesgue measure" | ∫ f ḡ dm with dm = dt/2π | differs from ∫ f ḡ dt only by the factor 2π; C1 gives ∫ f ḡ dt = 2π ≠ 0 |
| "unit circumference" | T only | the page has no line version; Theorem L is an add-on from the task message |

- No hypothesis is missing. C1 satisfies every hypothesis literally: f, g ∈ L^{2−}, |f||g| ≤ 2, and the spectra are
  complementary.
- A real-valued reading is not what the text says (it conjugates g). C1 also yields a real counterexample anyway (§2.8), so the
  verdict does not depend on this point.

## 2. Claim (1): Theorem 1

### 2.1 Branch
- The correct choice is Φ(t) = Σ_{k≥0} c_k e^{2ikt} with c_k = binom(−1/2, k). This is the boundary function of the analytic
  branch of (1+z)^{−1/2} on D with value 1 at z = 0.
  - Since Re(1 + e^{2it}) = 2cos²t ≥ 0, this agrees with the principal branch of z^{−1/2} at z = 1 + e^{2it}.
  - Explicitly, Φ(t) = (2|cos t|)^{−1/2} e^{−iτ/2}, where τ ∈ (−π/2, π/2) and τ ≡ t (mod π). So Φ is π-periodic.
- The global sign −Φ is harmless: f and g become −f and −g.
- A root that changes sign between the half-circles breaks the claim. Take Φ on {cos t > 0} and −Φ on {cos t < 0}:
  - f is unchanged, because f = 0 on {cos t < 0}, and f ḡ is unchanged;
  - but g is replaced by g·sgn(cos t), whose coefficients at 0 and −1 (both in A_★) have modulus 1;
  - computed: |ĝ(0)| = |ĝ(−1)| = 1.0, against 2e−16 for the principal branch.

  So the branch is essential and must be stated wherever the data are quoted (fix F-1).

### 2.2 Coefficients via the binomial series
- Lemma L0 (β = 1/2) and L0' (N = 2) give Φ̂(2k) = c_k for k ≥ 0, and Φ̂(n) = 0 for every other n.
  - The majorant |F_{1/2}(ρe^{iθ})| ≤ √2 |cos(θ/2)|^{−1/2} is integrable, so dominated convergence applies.
- The shifted pieces have (e^{−it}Φ̄)^(n) = conj Φ̂(−n−1), (e^{it}Φ)^(n) = Φ̂(n−1) and (e^{−2it}Φ̄)^(n) = conj Φ̂(−n−2). With c_k
  real this gives:
  - f̂(2k) = f̂(−2k−1) = c_k, and f̂ = 0 elsewhere. So spec f = A_★ = 2Z_{≥0} ∪ (−1 − 2Z_{≥0}).
  - ĝ(2k+1) = ĝ(−2k−2) = c_k, and ĝ = 0 elsewhere. So spec g = Z ∖ A_★.
  - c_k = (−1)^k (2k)!/(4^k (k!)²) ≠ 0 for every k. So the spectra are exactly these sets, and they are complementary.
- First terms (c = 1, −1/2, 3/8, −5/16, …):
  - f = 1 + e^{−it} − ½(e^{2it} + e^{−3it}) + (3/8)(e^{4it} + e^{−5it}) − …;
  - g = e^{it} + e^{−2it} − ½(e^{3it} + e^{−4it}) + ….

### 2.3 Independent closed form (does not use the binomial argument)
Theorem 1(d) gives the explicit form; I re-derived it and checked it pointwise (§2.6):
- on |t| < π/2: f = √2 (cos t)^{−1/2} e^{−it/2} and g = √2 (cos t)^{1/2} e^{−it/2};
- on π/2 < t < 3π/2: f = 0 and g = −√2 sin t |cos t|^{−1/2} e^{−it/2}.

The coefficients follow from ∫_{−π/2}^{π/2} cos^ν t · e^{iβt} dt = πΓ(ν+1) / (2^ν Γ(1+(ν+β)/2) Γ(1+(ν−β)/2)) for Re ν > −1
(Gradshteyn–Ryzhik 3.631.9; I re-checked this formula by quadrature to 1.4e−25):
- f̂(n) = √π / (Γ((1−n)/2) Γ(1 + n/2));
- ĝ(n) = √π / (4 Γ(1 − n/2) Γ((n+3)/2)) − (−1)^n (√π/2) [ 1/(Γ(1 − n/2) Γ((n+1)/2)) − 1/(Γ(−n/2) Γ((n+3)/2)) ].

Symbolic consequences:
- f̂(n) = 0 exactly when (1−n)/2 ∈ Z_{≤0} (n odd, n ≥ 1) or 1 + n/2 ∈ Z_{≤0} (n even, n ≤ −2), i.e. exactly off A_★. On A_★,
  f̂ = c_k, because Γ(1/2 − k) = (−4)^k k! √π/(2k)!.
- ĝ on A_★:
  - for n = 2k and n = −2k−1 with k ≥ 1, every term contains a pole of a Γ in the denominator, so ĝ(n) = 0;
  - for n = 0 and n = −1, the two surviving terms are 1/2 and −1/2, and they cancel.
- Off A_★: writing c_k = √π/(Γ(1/2−k) k!), one finds ĝ(2k+1) = ĝ(−2k−2) = c_k/(4(k+1)) + (c_k − c_{k+1})/2. This equals c_k
  because c_{k+1} = −c_k(2k+1)/(2k+2).

### 2.4 Integrability
- |f| = √2 (cos t)^{−1/2} on {cos t > 0} and 0 elsewhere.
- |g| ≤ √2 |cos t|^{−1/2}.
- Hence f, g ∈ L^p ⟺ p < 2. Both fail at p = 2: |f|² = 2/cos t on {cos t > 0}, and |g|² = 2 sin²t/|cos t| on {cos t < 0}.
- ‖f‖₁ = √π/Γ(3/4)² = 1.1803405990… and ‖g‖₁ = 1.4396689173….

### 2.5 Product identity
- Symbolic: f ḡ = (Φ + e^{−it}Φ̄)(e^{−it}Φ̄ + e^{2it}Φ) = 2cos t |Φ|² + 2 Re(e^{2it}Φ²).
- For e^{2it} ≠ −1:
  - Φ² = 1/(1+e^{2it}), since the square of the principal root is the reciprocal;
  - |Φ|² = 1/(2|cos t|);
  - Re(w/(1+w)) = 1/2 for |w| = 1, w ≠ −1.
- Hence f ḡ = sgn(cos t) + 1.
- Equivalently, from §2.3: f ḡ = 2 on {cos t > 0} and 0 on {cos t < 0}. So |f||g| ≤ 2 and ∫ f ḡ dm = 1.

### 2.6 Numerics (independent scripts, mpmath)

| Check | Digits | Result |
|---|---|---|
| explicit forms vs the definition (principal branch), 400 random t | 50 | ≤ 4.5e−49 (f), ≤ 5.4e−47 (g) |
| f ḡ − (1 + sgn cos t), same points | 50 | ≤ 6.7e−47 |
| Γ closed forms for \|n\| ≤ 400 | 50 | f̂ = 0 off A_★ and ĝ = 0 on A_★ exactly (poles of 1/Γ); \|coefficient − c_k\| ≤ 1.3e−51 |
| tanh-sinh quadrature of the definitions, \|n\| ≤ 12, breakpoints −π/2, 0, π/2, π, 3π/2 | 40 | max \|f̂\| off A_★ = 1.9e−21; max \|ĝ\| on A_★ = 6.5e−22; \|quadrature − closed form\| ≤ 1.9e−21 |
| ∫ f ḡ dm | 40 | 1.00000000000000000000000106 |
| branch flip (§2.1) | 30 | \|ĝ(0)\| = \|ĝ(−1)\| = 1.0 |

The constructor's `check_N2_out.txt` (mean 1.0000000000000000001, coefficients at 1e−16) is consistent with these values.

### 2.7 Remark 1.1
I re-derived it with w = r²e^{2it}:
- f_r = F(w) + r e^{−it} F̄(w) and g_r = r e^{it} F(w) + r² e^{−2it} F̄(w);
- f_r ḡ_r = u_r + v_r, with u_r = 2 Re(w/(1+w)) = 1 − P_{r²}(2t − π) and v_r = (re^{−it} + r³e^{it})/|1+w|;
- the bound |v_r| ≤ 4 and the limit v_r → sgn cos t are correct;
- P_{r²}(2t − π) dm(t) has total mass 1, split equally between t = π/2 and t = −π/2. So u_r dm → dm − ½(δ_{π/2} + δ_{−π/2}),
  while ∫ f_r ḡ_r = 0 for every r < 1.

VALID. Structural reading: with ζ = e^{2it}, both Hardy parts of the diagonal T_0 (notation of Thm N with N = 2) equal ζ/(1+ζ).
This function lies in H^p for p < 1 but not in H¹; its boundary real part is 1/2, yet its value at 0 is 0. That gap is exactly the
hidden point mass.

### 2.8 Strengthening: a real-valued even counterexample
Apply Lemma I(v) with k = 2 and Lemma I(ii) with m = 1: put f₂(t) = e^{it} f(2t) and g₂(t) = e^{it} g(2t). Then:
- f₂ = e^{it}Φ(2t) + e^{−it}·conj Φ(2t) = 2 Re(e^{it}(1+e^{4it})^{−1/2}) = 2 Σ_{k≥0} c_k cos((4k+1)t)
  = √2 sgn(cos t)(cos 2t)₊^{−1/2}.
- g₂ = 2 Re(e^{3it}(1+e^{4it})^{−1/2}) = 2 Σ_{k≥0} c_k cos((4k+3)t). Explicitly:
  - g₂ = √2 sgn(cos t)(cos 2t)^{1/2} on {cos 2t > 0};
  - g₂ = −2√2 |sin t| cos t |cos 2t|^{−1/2} on {cos 2t < 0}.
- f₂ and g₂ are real, even and in L^{2−}. Their spectra spec f₂ = {±1, ±5, ±9, …} and spec g₂ = {±3, ±7, ±11, …} are disjoint.
- f₂g₂ = (f ḡ)(2t) = 1 + sgn(cos 2t), so ∫ f₂g₂ dm = 1.

Numerical check at 40 digits:
- imaginary parts ≤ 1.3e−40;
- closed forms ≤ 1.1e−37;
- product identity ≤ 7e−36;
- spectra to 3e−21;
- integral 1.0.

Recommendation: add this as a remark after Theorem 1. It removes any doubt about a real-valued reading, since the identity fails even
for cosine series.

## 3. Claim (2): Theorem G, Lemma G5, Corollary 2.8

### 3.1 Line-by-line algebra (all re-derived by hand)
- **Data.** N ≥ 3, 1 ≤ s ≤ N−2, gcd(s, N) = 1, k = N−s−1 = Nα, and λ^N = (−1)^{N+1}. The reduction
  f_λ(t + 2πl/N) = f_{λω^{−sl}}(t) is correct, so the choice of λ is immaterial.
- **Step 2.** conj f(t_k) = x + ω^{−sk}y, with x = ā and y = λe^{−ist}ζa. Then:
  - x^N = ζ^k(1+ζ)^{−k}, using conj(1+ζ) = ζ̄(1+ζ) on T and k ∈ Z;
  - (−y)^N = −ζ^{N−s}(1+ζ)^{−k}, using (−1)^N λ^N = −1;
  - D = ζ^k(1+ζ)^{1−k}, using N−s−k = 1;
  - since s is a unit, Π_k conj f(t_k) = Π_η (x + ηy) = D ≠ 0 off ζ = −1.
- **Step 3.** The telescoping identity 1/(x+u) = Σ_{m<N} x^{N−1−m}(−u)^m/(x^N − (−u)^N) and the DFT give
  g_ρ = x^{N−1−m}(−y)^m/D with sm ≡ −ρ (mod N). Correct.
- **Step 4.** |g_ρ| = |1+ζ|^{−(N−1)α−1+k} = |1+ζ|^{α−1}; conj g_0 = ζ(1+ζ)^{α−1}; and
  g_s = (−1)^{N−1}λ^{N−1}e^{ist}(1+ζ)^{α−1}. The last uses s(N−1) ≡ −s, (1+ζ)^{−(N−1)α} = (1+ζ)^{α−k} and N−1−s−k = 0. Correct.
- **Step 5.** (1+ζ)^{α−1} = h_{1−α}(Nt) has spectrum in NZ_{≥0}, so ĝ vanishes on NZ_{≥0} (via g_0) and on s + NZ_{<0}
  (via g_s). From |g| ≤ N|1+ζ|^{α−1}, g ∈ L^q for q < 1/(1−α). Correct; g ∈ L¹ is established before Lemma P(ii) is applied, as
  required.
- **Lemma G5.** On I_m, f = a(1 + μ_m e^{−it}) with μ_m = λ̄ e^{−2πiαm}. For λ_0 = e^{iπ(N+1)/N} the zero sits at
  t* ≡ (2(s+1)m − 1)π/N:
  - it is never interior to I_m;
  - it is at the left endpoint iff m ≡ 0, and at the right endpoint iff sm ≡ 1;
  - it is simple.

  The two vanishing residues differ because s ≢ −1. Correct; hence f ∉ L^{1/α} and g ∉ L^{1/(1−α)}.
- **§2.3 (N = 3, s = 1).** With D = ζ, (2.3) gives g_0 = e^{−3it}ā², g_1 = e^{it}a² and g_2 = −e^{−it}|a|². Then
  conj f · g = 2 Re(ζ/(1+ζ)) = 1. Correct.

### 3.2 Corollary 2.8
- **(i)** Hölder plus Fejér means. The case p = 1, q = ∞ goes by a.e. convergence and dominated convergence. Correct.
- **(ii)** J = (1 − 1/q, 1/p) is a nonempty open interval. A prime N > 4/|J| gives some j/N ∈ J with 1 ≤ j ≤ N−2 (the "three
  consecutive points" in the text are more than needed); then s = N−1−j. Tested on 2000 random (p, q) with 1/p + 1/q > 1: all
  valid.
- **Sharpness inside the family.** f ∈ L^p ⟺ p < 1/α and g ∈ L^q ⟺ q < 1/(1−α). So every member satisfies 1/p + 1/q > 1 at all
  admissible exponents, approaching the Hölder line from the wrong side.

**Clarification of claim (2).** Two summaries state the result inverted:
- the task message: "a family with f ḡ ≡ 1 … exactly when 1/p + 1/q ≤ 1";
- the NOTE ledger update: "Family with f\bar g ≡ 1 iff 1/p + 1/q ≤ 1".

The proved statement, for p, q ∈ [1, ∞], is:
- if 1/p + 1/q ≤ 1, then ∫ f ḡ dm = 0 for all f ∈ L^p and g ∈ L^q with disjoint spectra;
- if 1/p + 1/q > 1, there exist f ∈ L^p and g ∈ L^q with disjoint spectra and f ḡ ≡ 1. This is Theorem G with
  α = j/N ∈ (1 − 1/q, 1/p).
- The family needs N ≥ 3. For N = 2 the analogue is Theorem 1, where f ḡ = 1 + sgn cos t is not ≡ 1.

### 3.3 Independent numerics for Theorem G
**Pointwise** (60 digits, all N admissible λ, 25 random t). I computed the polyphase components of g = 1/f̄ by a DFT over the N
translates and compared them with the closed forms conj g_0 = ζ(1+ζ)^{α−1}, g_s, |g_ρ| = |1+ζ|^{α−1} and
g_ρ = x^{N−1−m}(−y)^m/D. Agreement is ≤ 1.3e−55 for (N, s) = (3,1), (5,2), (7,5), (8,3), (9,2), (10,3), (11,9), (12,5). This list
includes even N and the extreme case s = N−2.

**Coefficients** (40 digits):
- near each arc endpoint, tanh-sinh quadrature after the substitution ε = (π/N)u^k with k = ⌈1/α⌉ + 2, where ε is the distance to
  the endpoint;
- f is evaluated by the arc formula, with its zero factor computed without cancellation.

| (N, s) | α | max \|ĝ\| on A_{N,s}, \|n\| ≤ 2N+2 | max \|ĝ − binomial prediction\| on classes 0, s | scale of \|ĝ\| off A_{N,s} |
|---|---|---|---|---|
| (3,1) | 1/3 | 4.7e−33 | 4.7e−33 | 1.46 |
| (5,2) | 2/5 | 2.8e−34 | 2.8e−34 | 1.28 |
| (7,5) | 1/7 | 2.5e−28 | 2.5e−28 | 2.7 |
| (8,3) | 1/2 | 3.5e−36 | 3.5e−36 | 1.0 |
| (9,2) | 2/3 | 2.9e−40 | 2.9e−40 | 1.0 |
| (11,9) | 1/11 | 7.4e−27 | 7.4e−27 | 3.96 |

- The binomial predictions are ĝ(−N(j+1)) = binom(α−1, j) and ĝ(s + Nj) = (−1)^{N−1}λ^{N−1} binom(α−1, j).
- Lemma G5's one-sided exponents are −α everywhere, except 1−α at the two predicted endpoint sides. I confirmed this at all 2N
  endpoint sides for (3,1), (5,2), (7,3), (8,3), (11,9).
- The constructor's figures (≤ 2.5e−20) are consistent with these.

## 4. Claim (3): Theorem L
- **Cutoff.** φ(x) = (sin(x/8)/(x/8))² has φ̂(ξ) = 8π(1 − 4|ξ|)₊ (δ = 1/4), so supp φ̂ = [−1/4, 1/4]. Correct.
- **Periodisation bound.** ∫_R |h|ψ ≤ 2π S(ψ)‖h‖_{L¹(T,dm)}, and S(φ) < ∞ because φ ≤ min(1, 64/x²). Correct. This gives
  F, G ∈ L¹(R) and |FḠ| ≤ 2φ² ∈ L¹.
- **Spectra.**
  - (σ_M f)φ → F in L¹(R), so the Fourier transforms converge uniformly.
  - The transform of (σ_M f)φ is Σ (1 − |n|/(M+1)) f̂(n) φ̂(ξ − n), which vanishes when dist(ξ, spec f) ≥ 1/4.
  - So supp F̂ ⊂ spec f + [−1/4, 1/4], and likewise for G. The two sets are at distance ≥ 1/2. Correct.
- **Integral.** ∫_R FḠ dx = ∫ (1 + sgn cos x) φ² dx > 0. Correct.
- The line question is not on Nazarov's page. Theorem L answers its natural transfer, including the "separated spectra" reading.

## 5. Claim (4): Proposition E, Corollaries E1 and E2
- **(⟹)** Take h ∈ L²_A(w) ⊖ E_A(w) and put f = h, g = hw.
  - g ∈ L¹ because w ∈ L¹.
  - ĝ(n) = ⟨h, e^{int}⟩_w = 0 for n ∈ A.
  - f ḡ = |h|² w, so ∫ f ḡ = ‖h‖² > 0. Correct.
- **(⟸)** Put w = (1+|g|)/(1+|f|).
  - w ≤ 1 + |g| and 1/w ≤ 1 + |f|.
  - |f|² w ≤ |f| + |fg| and |g|²/w ≤ |g| + |fg|.
  - Λ(h) = ∫ h ḡ is bounded, vanishes on E_A(w), and Λ(f) ≠ 0. Correct.
- **E1.**
  - Completeness: continuous functions are dense in L²(w dm), and trigonometric polynomials are uniformly dense in C(T).
  - Minimality: the biorthogonal system is {e^{int}/w}, which needs 1/w ∈ L¹.
  - The orthogonal complement of the mixed system {e^{int}}_{n∈A} ∪ {e^{int}/w}_{n∉A} is L²_A(w) ⊖ E_A(w). Correct.
  - Definitions: "hereditarily complete" means every mixed system is complete. This is equivalent to Markus' original
    "x ∈ span{⟨x, x_n*⟩x_n} for every x" (Dovbysh–Nikolskii 1976; Prokofyev 2025, Lemma 3). It is the notion used by BBB 2013 and
    Semenov 2025.
- **E2.** w = |cos t|^{(1/2) sgn cos t}. The following are all integrable:
  - w and 1/w;
  - |f|² w = 2(cos t)^{−1/2} and |g|²/w = 2(cos t)^{1/2} on {cos t > 0};
  - |g|²/w = 2 sin²t |cos t|^{−1/2} on {cos t < 0}.

  Correct. Also w ∉ A_2: on arcs of length 2ε centred at π/2, the averages of w and of 1/w are both ≍ ε^{−1/2}. This is consistent
  with Hunt–Muckenhoupt–Wheeden, and with Kazarian 1987 (Abel bases {M e^{inx}} ⟺ an A_p-type condition).
- **Consequence worth stating.** For this w, {e^{int}} is an exact system in L²(w) with complete biorthogonal system that is not
  hereditarily complete. Hence it is not a summation basis for any regular method, because summation bases are hereditarily
  complete.
- **Unitary picture** (used in §8.3). The map h ↦ h w^{1/2} sends L²(w) onto L²(T), and sends the mixed system onto
  {w^{1/2}e^{int}}_{n∈A} ∪ {w^{−1/2}e^{int}}_{n∉A}.

## 6. Claim (5) and the remaining results
- **Lemma I (i)–(v) and Cor I1.** Correct.
  - In (iv) the correction terms are trigonometric polynomials, because E is finite, and every cross integral is a finite sum of
    terms f̂(n)·conj ĝ(n) = 0.
  - In (v), spec g_k ⊂ k(Z∖A) = kZ ∖ A' ⊂ Z ∖ A', using A' ∩ kZ = kA.
- **Lemma P.** Correct: these are DFT identities, and T_0 is 2π/N-periodic with ∫ T_0 = ∫ f ḡ.
- **Theorem N.** Correct.
  - In normal form, plus-only classes give F_ρ ∈ H¹ and conj G_ρ ∈ H¹_0; minus-only classes give the reverse. Classes of type
    "both" or "neither" contribute nothing to T_0.
  - If R_+ ⊆ R_−, then U ≡ 0 and V* = conj 𝒯 ∈ L¹. Since V ∈ H^{1/2}, Smirnov's theorem (Duren Thm 2.11) gives V ∈ H¹, and
    V(0) = 0.
- **Cor N1.** Correct for N = 1 (finitely many cuts), periodic A, and 2Z_{≥0} ∪ Z_{<0}.
- **Lemma 2C.** Correct.
  - The residues 0, s−r and r−s are distinct iff 2(s−r) ≢ 0.
  - |U*V*|^{1/2} = (|F_rG_s|·|F_sG_r|)^{1/2} ∈ L¹ by AM-GM.
  - The inequality |u| ≤ 2|u + v̄| + √2 |uv|^{1/2} holds (two cases).
  - Remark 7.1 is consistent with Theorem 1 (M = 2) and with Theorem G (all classes of g are nonzero).
- **Lemma F0.** B(N', u) ∩ uZ = u·B(N', 1) for a unit u with 1 ≤ u ≤ N'−1. Correct.
- **Theorem F.** Correct.
  - Neither case: A ∩ (r + dZ) = (r + NZ_{≥0}) ∪ (s + NZ_{<0}). After translation by −r, this differs from d·B(N', u) by at most
    one point. Lemmas F0, I(v), I(iv) and I(ii) finish the proof.
  - Both case: pass to the complement.
- **Cor F1.** Correct.
  - (a) N' = 2 ⟺ 2(s−r) ≡ 0, and then C = {r, s}.
  - (b) The N = 2 classification.
  - (c) The N = 3 reduction to A_III.
  - Remark 8.1 is also correct.
- **§9.1.** I re-expanded each of the following; all correct:
  - the formulas for T_1 and T_2;
  - the seven terms of R in T_1T_2 = U V̄ + R;
  - Lemma 9.1: the circulant factorisation X³ + Y³ + Z³ − 3XYZ, with cofactor (X²−YZ) + η(Z²−XY) + η²(Y²−XZ);
  - the check against Theorem G (𝒩 = ζ̄, conj G_2 = −ζ|a|²).

## 7. Fixes (all minor and fully specified)
- **F-1 (NOTE.md, C1 "Data").**
  - Replace "Φ(t) = (1+e^{2it})^{−1/2}" with "Φ(t) = (1+e^{2it})^{−1/2}, principal branch, i.e.
    Φ(t) = Σ_{k≥0} binom(−1/2,k) e^{2ikt} = (2|cos t|)^{−1/2} e^{−iτ/2} with τ ∈ (−π/2, π/2) and τ ≡ t (mod π)".
  - Add: "Taking the other root on one half-circle breaks spec g ⊂ Z ∖ A_★."
- **F-2 (NOTE.md, coordinator ledger update of 01:52 PT; also the task summary).** Replace "Family with f\bar g ≡ 1 iff
  1/p + 1/q ≤ 1" with "Pairs with disjoint spectra and f ḡ ≡ 1 exist in L^p × L^q iff 1/p + 1/q > 1; the identity ∫ f ḡ = 0 is
  forced iff 1/p + 1/q ≤ 1 (C3)". C3 itself is stated correctly.
- **F-3 (NOTE.md §3, K2).** "Then e^{−iat} f ḡ ∈ N⁺ ∩ L¹ = H¹ … and vanishes at 0" is false as written.
  - Example: a = 1, f = e^{it}, g = 1. Then e^{−iat} f ḡ = 1, which does not vanish at 0.
  - Replace with: "Then f ḡ = (e^{−iat}f)·(e^{iat}ḡ) ∈ H¹·H¹_0 ⊂ H^{1/2}_0; since f ḡ ∈ L¹, Smirnov (Duren Thm 2.11) gives
    f ḡ ∈ H¹_0, so ∫ f ḡ dm = 0."
  - Theorem N with N = 1 already proves K2 correctly.
- **F-4 (constructor_A.md §9.1, "Classify by type").** The criterion deciding analytic versus anti-analytic type for
  R^γ e^{iκθ/2} × (rational function of ζ) is stated without proof.
  - Tag it [heuristic], or supply the asymptotics of the Fourier coefficients at the singularity.
  - No [proved] claim depends on it; only the [failed] tag F4 and the corresponding NOTE §5 bullet do.
- **Recommended additions (not fixes).**
  - R1: the real-valued even example of §2.8, as a remark after Theorem 1.
  - R2: in Cor E2, the "not a summation basis" sentence of §5.
  - R3: in Cor 2.8(ii), say that one point j/N ∈ J with 1 ≤ j ≤ N−2 suffices.

## 8. Literature and novelty

### 8.1 Verdict
NEW AS FAR AS WE CAN TELL:
- (i) the negative answer to Q11 (C1, C2, C4);
- (ii) the complete Lebesgue-scale answer (C3(ii); C3(i) is classical);
- (iii) a weight w with w, 1/w ∈ L¹ for which the integer system {e^{int}} is exact, with complete biorthogonal system, but not
  hereditarily complete (C5');
- (iv) the equivalence C5 in this form;
- (v) C7–C10 (C7 with N = 1 is the classical one-cut argument).

### 8.2 What is in the literature (closest items)
**Non-hereditarily complete systems.**
- Hamburger (compact operator with complete eigenvectors and a Volterra restriction); Nikolski, Izv. Akad. Nauk SSSR 33 (1969)
  1349–1353. Both are known here only as cited in BBB 2013.
- Markus, Izv. Akad. Nauk SSSR 34 (1970) 662–688: the "strong completeness" notion and an early example.
- Dovbysh–Nikolskii, Zap. Nauchn. Sem. LOMI 65 (1976) 183–188: two general methods, projections and block deformations. Full text
  read.
- Dovbysh–Nikolskii–Sudakov, LOMI 73 (1977) 52–69: families close to orthonormal ones. Full text read.
- Banded ("diagonal") systems.
- Baranov–Belov–Borichev, Adv. Math. 235 (2013) 525–554. Full text read.
  - Their Theorem 1.3: non-harmonic exponentials in L²(−π,π).
  - Also reproducing kernels in de Branges spaces.
- Semenov, arXiv:2503.18131: non-harmonic exponentials in L²(w) with w ≍ (π−|t|)^α.
  - That weight is A_2, so the integer system is a basis there.
  - v2, Remark 1.3 mentions {e^{int}} in L²(w) only to motivate the condition w, 1/w ∈ L¹; it makes no claim about its hereditary
    completeness.
- Prokofyev, arXiv:2505.15321 (2025): lists all known construction methods; none is a weighted integer system.

**Positive side.**
- Summation bases are hereditarily complete (BBB 2013, Introduction).
- Hunt–Muckenhoupt–Wheeden: {e^{int}} is a basis in L²(w) iff w ∈ A_2.
- Kazarian, Analysis Math. 13 (1987) 173–197, Zbl 0676.42029 (review read).
  - Result: {M(x)e^{inx}}_{n∉Ω} is an Abel-summation basis in L^p iff |M| = |ω| W^{1/p} with W ∈ A_p.
  - This is not hereditary completeness for general w, and our w is not of that form.
  - Zikkos (hal-04633820, arXiv:2406.14260) cites Kazarian only for the M-basis property.

**Weighted Fourier analysis texts.**
- Nikolski, "The spectral localization property for diagonal operators and semigroups", St. Petersburg Math. J. 21 (2010): no
  statement on hereditary completeness.
- Nikolski, "Fourier multipliers for weighted L² spaces with Lévy–Khinchin–Schoenberg weights", J. reine angew. Math. (2017),
  doi:10.1515/crelle-2014-0123: no statement on hereditary completeness.
- Nikolski, *Hardy Spaces* (2019), Ch. 4 "An Introduction to Weighted Fourier Analysis": cites BBB 2013. Only the table of
  contents was accessible (minimal sequences, bases, exponential bases in L²(T, μ)); not read.

**Screened, not relevant.**
- Arefev–Semenov, arXiv:2610.06114 (exactness with finite or lacunary defects).
- Ansorena, arXiv:2109.09643.
- Baranov–Belov, arXiv:2010.13201.
- BBB, arXiv:1212.6014 and arXiv:1706.05685.
- arXiv:2406.16467; arXiv:2402.18442.
- Plichko–Razenkov, Colloq. Math. 70 (1996).
- Miamee (1993).
- Three Russian-language papers on exponential systems (mathnet mzm3723, mzm8543, im4203).
- Havin–Mashreghi–Nazarov, St. Petersburg Math. J. 17 (2006). This is the "Mashreghi–Nazarov" lead: a proof of the
  Beurling–Malliavin multiplier theorem, unrelated to Q11.
- Nazarov–Olevskii, arXiv:1701.09114.

### 8.3 An unrefereed 2026 preprint that touches Q11 (and is contradicted by C5')
Pai–Rocha–Yu, "Woven weighted exponentials", arXiv:2608.14393v1 (14 Aug 2026).
- **Theorem 3.7.** It characterises woven completeness of {f e_n}_{n∈J} ∪ {g e_n}_{n∉J}, for f, g ∈ L²[0,1], by the
  non-existence of p ∈ L² such that p f̄ and p ḡ have complementary spectra. This is the mechanism of Prop E (⟹).
- **Proposition 3.4.** It proves woven completeness when f, g ∈ L^∞ and f ḡ > 0 a.e.
  - The extracted text reads "f g". The bar is lost in extraction: their Example 3.5 writes "f g = e^{2πit/30}" for
    f = e^{2πit/5} and g = e^{2πit/6}, which is f ḡ.
- **Remark 3.8.** It restates the conclusion for "nonzero functions in L²[0,1]" with f ḡ > 0 and weights p ∈ L².

Read with L² generators, Remark 3.8 is false:
- By the unitary picture of §5, take f = w^{1/2} and g = w^{−1/2} with the weight of Cor E2.
- They are positive and lie in L², and f g = f ḡ ≡ 1, so the conjugation bar does not matter.
- Yet the weaving with J = A_★ is incomplete.
- Explicit variant: for any F, G ∈ L¹, put p = (|F|+|G|)^{1/2}, f = F̄/p and g = Ḡ/p. Then f, g ∈ L², p f̄ = F and p ḡ = G. With
  Theorem G's pair, the spectra are disjoint while f ḡ = 1/p² > 0.

Under the L^∞ hypothesis of their Prop 3.4 the remark is correct. So this preprint does not anticipate the negative answer; read
literally, it asserts a special case of the positive answer.

Their Remark 3.18(c) says that no f in the Wiener algebra without zeros has spec f ∩ (−spec(1/f)) = ∅. Theorem G complements
this: it gives f ∈ L^p with 1/f ∈ L^q and spec f ∩ spec(1/f̄) = ∅.

### 8.4 Query log (2026-12-06)
**General web search.**
1. "hereditarily complete trigonometric system weighted L^2 space w and 1/w integrable" → BBB, Semenov; nothing on the integer
   system.
2. "Dovbysh Nikolskii "two methods for avoiding hereditary completeness"" → mathnet entry; full text obtained (znsl2890).
3. Russian title of Dovbysh–Nikolskii, with the LOMI 65 reference → same.
4. "Two ways of avoiding the hereditary completeness" (mathnet) → same; also DNS 1977 (znsl1944), full text obtained.
5. BBB 2013 title + arXiv → arXiv:1112.5551.
6. "Kazarian trigonometric system weighted L^p Markushevich basis "strong M-basis" weight w^{-1} integrable" → Zikkos papers.
7. "integrable functions disjoint spectra |f||g| integrable integral f times conjugate g zero counterexample" → nothing
   relevant.
8. Russian: "тригонометрическая система весовом пространстве L^2 наследственная полнота" → nothing on the integer system.
9. ""trigonometric system" "weighted" "hereditarily complete" OR "strong M-basis" OR "spectral synthesis" w \notin A_2 complete
   minimal" → nothing relevant.
10. Kazarian 1987 title + "abstract" → bibliographic data only.
11. "Nikolski "Easy Reading" OR "Treatise on the shift operator" trigonometric system L^2(w) "1/w" complete minimal "hereditarily
    complete" exercise weight" → Semenov, Burnol (arXiv:1106.4751), BBB Gabor paper; nothing on the integer system.
12. "Parseval formula fails f, g integrable fg integrable … "disjoint spectra" Nazarov problem solved" → nothing relevant.
13. "Mashreghi Nazarov product of two functions disjoint spectra integral zero Hardy space conjugate" →
    Havin–Mashreghi–Nazarov 2006 (unrelated).
14. "Nikolski "Hardy Spaces" 2019 chapter 5 "weighted Fourier analysis" hereditarily complete …" → table of contents of Ch. 4;
    BBB is in its references.
15. "Arefev Semenov "Exactness of weighted exponential systems with a defect" arXiv" → arXiv:2610.06114 (screened).
16. "Nikolski "Hardy spaces" "minimal sequences" "hereditarily complete" …" → Nikolski's LKS-weights paper and
    Baranov–Hartmann–Kellay (screened).
17. French: "Nikolski "Espaces de Hardy" "héréditairement complète" …" → nothing relevant.

**MathOverflow advanced search** (number of hits; none relevant):
- "disjoint spectra": 10;
- "disjoint Fourier support integrable": 0;
- "Parseval L^1 product integrable": 0;
- "Parseval identity fails integrable": 1;
- "hereditarily complete trigonometric": 0;
- "strong M-basis": 10;
- "spectral synthesis exponentials weighted": 0;
- "f bar g disjoint spectra": 1.

**MathOverflow / Math.SE excerpt search** (MathOverflow / Math.SE hits; none relevant):
- "hereditarily complete": 8 / 8;
- "hereditary completeness": 8 / 8;
- "Markushevich basis": 3 / 5;
- "Nazarov unsolved": MO 138914 / Math.SE 4801814;
- "weighted trigonometric system": 0 / 2;
- "product disjoint spectra integral zero": 0 / 2.

**arXiv API** (number of hits):
- all:"hereditarily complete": 10;
- all:"hereditary completeness": 21;
- all:"strong M-basis": 2;
- all:"strong Markushevich": 3;
- all:"disjoint spectra" AND all:integrable: 0;
- all:"spectral synthesis" AND all:exponentials AND all:weighted: 3 (astrophysics);
- all:Parseval AND all:"disjoint spectra": 0;
- all:"trigonometric system" AND all:"hereditarily": 0;
- all:Mashreghi AND all:Nazarov: 1 (arXiv:1911.07364, unrelated);
- all:"unsolved problems" AND all:Nazarov: 0.

I grepped the full texts of the relevant hits for statements on weighted or trigonometric systems: 2505.15321, 1212.6014,
1706.05685, 2406.16467, 2010.13201, 2608.14393 and 2503.18131 (v2 and v4).

**zbMATH Open API.** "ti:Summability ti:Dirichlet au:Kazarian" → Zbl 0676.42029 (review read).

**OpenAlex.** Works citing BBB 2013 (W1964146717): 56. I screened all titles and checked the flagged ones as above: Prokofyev 2025,
Semenov 2025, Zikkos 2024–26, Nikolski 2019 Ch. 4, Arefev–Semenov 2026, Baranov–Belov 2022, BBB 2017.

**Earlier catalogue searches** (openness file, same date): arXiv "disjoint spectra" 8, MathOverflow "disjoint spectra" 17, OpenAlex
"disjoint spectra" 268; no relevant hit.

### 8.5 Not accessed (residual risk)
- Kazarian 1987, full text (only the review was read).
- Nikolski, *Hardy Spaces* (2019), Ch. 4 and its Notes (paywalled).
- Nikolski, *Operators, Functions, and Systems* (2002), Vol. 2, and *Treatise on the Shift Operator* (1986): not searched in full
  text.
- Hamburger, Nikolski 1969, Markus 1970 and Plichko–Razenkov 1996: known only through citations.

## 9. Reproduction notes (scratch code in /tmp/audit_q11/, not in the repository)
The Theorem 1 closed forms (mpmath, 50 digits):

```python
def I_cos(nu, beta):   # GR 3.631.9: int_{-pi/2}^{pi/2} cos^nu(t) e^{i beta t} dt
    return mp.pi*mp.gamma(nu+1)/mp.power(2, nu)*mp.rgamma(1+(nu+beta)/2)*mp.rgamma(1+(nu-beta)/2)
def Phi(t): return mp.power(1+mp.expj(2*t), mp.mpf(-1)/2)        # principal branch
def fhat(n): return mp.sqrt(2)*I_cos(-mp.mpf(1)/2, -(n+mp.mpf(1)/2))/(2*mp.pi)
def ghat(n):
    h = mp.mpf(1)/2
    return (mp.sqrt(2)*I_cos(h, -(n+h))
            - (-1)**n*(mp.sqrt(2)/2)*(I_cos(-h, h-n) - I_cos(-h, -n-3*h)))/(2*mp.pi)
```

The Theorem G check, in outline:
- λ = e^{iπ(N+1)/N}·e^{2πij/N}, over all j;
- pointwise: a DFT of g = 1/f̄ over the N translates, compared with the closed forms of Thm G(c) and (2.3);
- coefficients: tanh-sinh quadrature in the distance ε to each arc endpoint, after the substitution ε = (π/N)u^k with
  k = ⌈1/α⌉ + 2;
- f is evaluated as (2cos(θ/2))^{−α} e^{−iαθ/2}(1 + μ_m e^{−it}), with the zero factor computed as 1 − e^{±iε} near its zero.
