# Paper audit 1 — paper/sublevel-logarithmic-potentials

- Paper: "Sublevel sets of logarithmic potentials on an interval: the sharp order" (`main.tex` / `main.pdf`, 12 pp.),
  commit 44485466.
- md5 checked at the start: `main.tex` 1707fb6e4fdab926eda747181ad0659b, `main.pdf` bfc007c37f75bb65c8455f4c14786ade (both match).
- Independent of paper audit 2 (not read; `AUDIT_paper_2.md` and `code_audit2/` were not opened).
- Scratch files: `code_audit1/` (small scripts and .txt outputs; third-party texts were kept in `/tmp` only).
- Status: COMPLETE

## Verdict: PASS WITH FIXES

All results of the paper are correct. I re-derived every proof line by line, with all constants:
- κ = 4^{−c}e^{−2/δ₀}/32 in Theorem 1.1(a), where κ = κ₁/16 and κ₁ = 4^{−c}e^{−2/δ₀}/2 comes from Lemma 3.2;
- in Theorem 1.1(b), the constant (e⁴/4)^c(δ+3)^{2(1−c)}, the threshold s ≤ (4/27)e^{−2δ} and the limit (2δ/e)^{2(1−c)};
- s₀ in Corollary 1.2, Corollary 1.3, and Theorem 1.4(a) and (b).

Lemma 2.4 is the writer's replacement for cap(K) ≥ |K|/4 and Frostman's theorem; it is correct and complete. All the upstream
fixes are present:
- general δ;
- continuity of m ↦ |F_δ(u_m)|;
- the δ-dependence of the upper constant;
- no proof relies on the capacity results of the book [Ra].

The Problem is quoted verbatim from p. 57 of the journal version of [BNS] (§6.2 "Potential theory approach"), and all other page
references to [BNS] are correct. The paper claims exactly what it proves: the expected bound |E|^{c+ε}, and the exact order of
the minimal length of {u ≤ −cδ} for each fixed c and δ. The uniform-in-δ statement appears only as Question 1. The novelty claim
is hedged and agrees with my own literature search, and the classical ingredients are credited. All DOIs and arXiv identifiers
resolve to the cited works. The five theorem numbers cited from [Ra] agree with independent published citations, but the book
itself could not be accessed (§5).

The author line, the acknowledgment and the metadata comply with the rules. A fresh build gives a PDF identical to the committed
one up to dates and /ID, and the three scripts reproduce their outputs byte for byte.

There is one required fix: Remark 6.2 outlines a proof but, unlike Remark 6.1, does not say that it is a sketch.

## Required fixes

**F1. Remark 6.2 must be labelled as a sketch.** Location: `main.tex` line 474, the last sentence of Remark 6.2 (PDF p. 11).
The remark says that Corollary 1.2 "can also be derived" from the comparison lemma of [BNS]. It compresses a multi-step
argument into a few sentences: reduction to max u = 0, atomization of μ, the principle of descent, and the exceptional sets
B_n. The outline is sound (§1.6), but it is not a proof, and the remark does not say so.

Old:
```
This route gives no information on the logarithmic factor.
```
New:
```
This route gives no information on the logarithmic factor. We only outline it; the details are not given, and nothing in this paper depends on this remark.
```

## Optional suggestions

- **O1. Abstract (line 37).** "Consequently" also governs the clause "the dependence on δ₀ cannot be removed". For the
  threshold in the |E|^{c+ε} bound, this comes from Theorem 1.4(a), a separate polynomial example, and holds only for ε < 1−c.
  It does not follow from the two results stated before it.
  - Old: `Consequently, the bound $|E|^{c+\varepsilon}$ holds for $|E|$ small depending on $c$, $\varepsilon$ and $\delta_0$;
    the dependence on $\delta_0$ cannot be removed; and no bound`
  - New: `Consequently, the bound $|E|^{c+\varepsilon}$ holds for $|E|$ small depending on $c$, $\varepsilon$ and $\delta_0$,
    and no bound`
  - Then, after `$\kappa|E|^c(\log(e/|E|))^{c-1}$.`, add: `A polynomial example shows that the dependence on $\delta_0$
    cannot be removed.`
- **O2. Theorem 1.4(a) (line 121) and its proof (line 461).** ψ is required to map (0,1] into (0,∞). The application to
  Theorem 1.1(a), however, uses ψ(s) = κs^c(log(1/s))^{−2(1−c)}, which is infinite at s = 1. Only small s matter.
  - Line 121. Old: `if $\psi:(0,1]\to(0,\infty)$ satisfies` New: `if $s_1\in(0,1)$ and $\psi:(0,s_1]\to(0,\infty)$ satisfies`
  - Line 461. Old: `choose $a\le s'$ so small that` New: `choose $a\le\min\{s',s_1\}$ so small that`
- **O3. Two meanings of δ₀.** δ₀ is the unit point mass at 0 (lines 133, 299 and 450; δ_a is introduced at line 58). It is
  also the lower bound for δ: in Theorems 1.1(a) and 1.4, in Remark 3.4, and in the proof of Theorem 1.4(b) at line 440, the
  same section as line 299. Writing the point mass as `\delta_{\{0\}}` (and `\delta_{\{a\}}` at line 58) would avoid the clash.
- **O4. Remark 4.13 (line 450).** "the radius R = (log(1/|K|))^{−2}" clashes with R = (1+m)/(1−m), which is fixed for all of
  §4 at line 291 and is used earlier in the same remark, in Θ(R).
  - Old: `with the radius $R=(\log(1/|K|))^{-2}$`
  - New: `with the radius $\Lambda^{-2}=(\log(1/|K|))^{-2}$`
- **O5. P ≢ 0.** u = n^{−1}log|P(2x−1)| is admissible only if P ≢ 0; for P ≡ 0 the conclusions hold trivially.
  - Line 129. Old: `Let $P$ be a polynomial of degree at most $n$ with` New: `Let $P\not\equiv0$ be a polynomial of degree at
    most $n$ with`
  - Line 478. Old: `Let $P$ be a polynomial of degree at most $n\ge1$ with` New: `Let $P\not\equiv0$ be a polynomial of
    degree at most $n\ge1$ with`
- **O6. References for the classical tools.** The "Method" paragraph (line 131) calls the Bernstein–Walsh inequality (with the
  Green function of ℂ∖[0,1]) and the two-constants estimate classical, and Remark 6.1 uses a "Cartan-type estimate". All of
  these are proved or stated, but none has a reference. A standard reference for Lemmas 2.1, 2.2 and 3.1 (for instance a
  chapter of [Ra] or [ST]), and one for the Boutroux–Cartan lemma in Remark 6.1, would complete the credits. Remark 2.5 could
  also say that the proof of Lemma 2.4 is the potential-level form of the classical argument: σ is 1-Lipschitz and maps K onto
  [0,|K|].
- **O7. Remark 6.2 (line 474), "a factor 2 is missing in one estimate".** The slip is real, but the sentence does not say where
  it is. It is in the proof of the comparison lemma in [BNS, §3], in the step showing that the remainder set F has length
  zero: summing |F ∩ J_α| ≤ |J_α|ξ^{…} over the disjoint intervals J_α ⊂ [−1,1] should give 2ξ^{…}, but the text has ξ^{…}.
  - Old: `and a factor $2$ is missing in one estimate`
  - New: `and a factor $2$ is missing in the bound for the remainder set in the proof of the comparison lemma`
- **O8. §1.4 (line 129).** The paraphrase of the spreading lemma omits its range 0 < ε < (1−c)/(2−c) [BNS, p. 46]. The
  paraphrase is still true without it: for larger ε the exponent is at least 1, so the condition on I is either never
  satisfied or forces |I| = |E|, and then the conclusion is trivial. Adding the range would match the source.
- **O9. PDF Info dictionary.** Creator and Producer are empty, but a hidden key in the Info dictionary still records the TeX
  engine's version banner. Adding `\pdfsuppressptexinfo=-1` to the preamble removes it; 25 of the 83 papers in the repository
  do this. The banner is not visible in the paper.

## 1. Statements and proofs, line by line

### 1.1 Setting (§1.2)
The admissible class follows the first sentence of the quotation, and the paper says so: u = U^μ + C, with μ ≥ 0 compactly
supported, μ(ℂ) ≤ 1, and u ≤ 0 on [0,1]. The paper notes that the literal reading of the second paragraph allows arbitrary
harmonic summands, and that under it only the trivial bound survives, up to a factor 2. The example cited for this,
[MO, §2], checks out: u = Re P ≈ g, with g = −3/2 on [0,ε] and g = −c/2 on [2ε,1]. All examples are potentials of probability
measures plus constants, so they qualify under either reading. F_t(u) is Borel because u is upper semicontinuous. Nothing is
overstated.

### 1.2 Preliminaries (§2)
- (P1) and (P2) are standard. (P2) for a bounded open set follows by applying the domain version to each component, whose
  boundary lies in ∂G.
- **Lemma 2.1.**
  - With J(v) = (v+v^{−1})/2, we have |w∓1| = |v∓1|²/(2|v|), so |w−1|+|w+1| = r+1/r.
  - Hence g = log|J^{−1}(2z−1)|, which is harmonic off [0,1].
  - g ≥ log|w| because |w| ≤ (r+1/r)/2 ≤ r.
  - g ≤ arccosh(1+2d) ≤ 2√d because cosh(2√d) ≥ 1+2d.

  Correct.
- **Lemma 2.2 (Bernstein–Walsh).**
  - s = u − (m₀+η)g is subharmonic on G_r = {|z| < r}∖[0,1].
  - On [0,1], limsup s ≤ u(ζ) ≤ 0, by upper semicontinuity and g ≥ 0.
  - On |ζ| = r, s ≤ m₀log(r+r₀) + C − (m₀+η)log(2r−1), which tends to −∞ as r → ∞.
  - Letting η → 0 gives u ≤ m₀g ≤ g.

  Correct.
- **Lemma 2.3.** Choose a with (a+a^{−1})/2 = y. The identity (e^{iφ}−a)(e^{iφ}−a^{−1}) = e^{iφ}(2cos φ − 2y) and Jensen's
  formula give U^{λ_{[−1,1]}}(y) = −log 2 + log|a|, in the paper's convention U^μ = ∫log|z−ζ|dμ. The affine change of
  variables is right. Correct.
- **Lemma 2.4 (flagged).** I checked every step.
  - σ(x) = |K ∩ (−∞,x]| is nondecreasing and 1-Lipschitz, with σ = 0 left of min K and σ = k right of max K.
  - For t ∈ (0,k], the set {σ ≥ t} is closed, nonempty and bounded below, so τ(t) is a minimum. σ(τ(t)) = t by continuity and
    minimality.
  - |K ∩ (τ(t)−h, τ(t)]| > 0 for every h > 0, so τ(t) ∈ K because K is closed. Also τ(0) = min K and σ(min K) = 0.
  - τ is monotone, hence Borel, and ν = τ_*λ_{[0,k]} is a probability measure on K.
  - |z−τ(t)| ≥ |Re z − τ(t)| ≥ |σ(Re z) − t|. The change of variables is legitimate because log|z−·| is bounded above on K,
    so both integrals exist in [−∞,∞).
  - Lemma 2.3 at the point σ(Re z) ∈ [0,k] gives U^ν ≥ log(k/4).

  The lemma is correct, and its proof is complete and self-contained. Remark 2.5 relates it accurately to cap(K) ≥ |K|/4 and
  Frostman's theorem, which are used nowhere else.

### 1.3 The lower bound (§3)
- **Lemma 3.1.**
  - θ ∈ [0,1], because k ≤ ℓ ≤ R−ℓ and k ≤ 4ℓ.
  - h ≤ 1 by Lemma 2.4, so Φ ≥ −δ on ℂ.
  - On |ζ−y| = R: |ζ−t| ≥ R−ℓ for t ∈ K, so h ≤ 0 and Φ ≥ M. Also dist(ζ,[0,1]) ≤ R, so u ≤ M by Lemma 2.2, and ζ ∉ K.
  - On K: limsup s ≤ u(ζ) + δ ≤ 0.
  - (P2) applies on G = D∖K, and h(y) ≥ θ because U^ν(y) ≤ log ℓ.

  Correct.
- **Lemma 3.2.**
  - R = Λ^{−2} ≤ 1/4, and kΛ² ≤ 4e^{−2} < 1 because t·log²(1/t) is increasing on (0,e^{−2}].
  - ℓ ≤ κ₁Λ^{−2}(kΛ²)^c ≤ κ₁R ≤ R/2, so Lemma 3.1 applies.
  - (M+cδ)/(M+δ) ≤ c + M/δ₀ = c + 2/(Λδ₀).
  - The right-hand side of (3.3) is at most c log(4R) + cΛ + 2/δ₀; the dropped term (2/(Λδ₀))log(4R) is ≤ 0. The left-hand
    side is at least log(R/2) + log(1/ℓ).
  - The resulting condition is exactly the hypothesis, because (1−c)log(1/R) = 2(1−c)log Λ and
    log(1/κ₁) = c log 4 + 2/δ₀ + log 2.

  Correct.
- **Proof of Theorem 1.1(a).**
  - κ = κ₁/16 = 4^{−c}e^{−2/δ₀}/32.
  - φ(t)/t = (t·log²(1/t))^{−(1−c)} is nonincreasing, which gives subadditivity, also for countable families by continuity.
  - [0,1] is not good because κ₁ < 1 and φ ≤ 1 on (0,e^{−2}].
  - (i): I_n ⊂ [x−8^{−n}, x+8^{−n}], so t_n/|I_n| → 1 at density points, and φ(t_n)/t_n → ∞.
  - (ii): the parent factor 8 turns κ₁/2 into κ₁/16.
  - (iii): inner regularity and continuity of φ give K with |I| ≤ κ₁φ(|K|), and Lemma 3.2 applies.
  - The final chain uses that distinct members of 𝒢 have disjoint interiors.

  Correct, with the constant as stated.
- **Remark 3.4** is accurate.
- **Corollary 1.2.** Write y = log(1/s) ≥ 2. Then y^{2(1−c)} ≤ y², and y²e^{−εy} ≤ (4/(eε))²e^{−εy/2}, since the maximum of
  v²e^{−εv/2} is (4/(eε))². This gives exactly s₀ = min{e^{−2}, (e²ε²κ/16)^{2/ε}}. Correct.

### 1.4 The examples (§4)
- The identities (4.1) hold with R = (1+m)/(1−m).
- **Lemma 4.2.**
  - The density of λ̃_m is m/(πx√((1−x)(x−m²))). The density of ν_m is √(x−m²)/(πx√(1−x)) ≥ 0, with mass 1−m.
  - log|z−1/s| = log|z| + log|s−1/z| − log s.
  - c₂ = U^{λ_{[1,m^{−2}]}}(0) = log((1−m²)/(4m²)) + log R, using arccosh((1+m²)/(1−m²)) = log R.
  - C_m makes u_m = 0 on [m²,1], and (4.3) holds on (0,m²).

  Correct.
- **Lemma 4.5.**
  - (4.6) follows from (ρ+ρ^{−1})/2 = (1+m²−2x)/(1−m²).
  - The identity ρ(R²−1)² − (R²+1)Q = R[(Rρ−1)² + (R−ρ)²] holds, and Y = (Rρ−1)/(R−ρ) > 1.
  - ψ′ = −R(ρ−1)²/(ρQ) < 0. Hence u_m is admissible and strictly increasing on (0,m²), and F_t(u_m) = [0,x_t(m)].

  Correct.
- **Lemma 4.8.**
  - Θ′ = (1−m²)(ρ−1)/(ρ((1+m)ρ−(1−m))) ∈ [0,1].
  - Θ(1) = 2m log(1/m) and e^{−Θ(R)/m} = A_m.
  - R−ρ ≤ 2(1+m)x/(m(1−m)²) ≤ 12x/m for m ≤ ½.

  Correct.
- **Proposition 4.10 (every t > 0).**
  - The two-sided bounds follow from the monotonicity of Θ.
  - The extra upper bound uses x_t ≤ m²e^{−t/m} inside 12x_t/m.
  - ((1+m)/m)log R ∈ [2(1+m), 2/(1−m)] ⊂ [2,4] and (1−m)^{−2} ∈ [1,4]. Together these give
    4e^{−4}m² ≤ A_m ≤ 16e^{−2}m², A_{1/2} = 4/27 and A_m/m² → 4e^{−2}.

  Correct.
- **Theorem 1.1(b) (constant flagged as the writer's own).**
  - Step 1: f_m/s_m^c ≤ (e⁴/4)^c m^{2(1−c)}, and L_m ≤ δ/m + 2 log(1/m) + log(e⁴/4). Hence
    mL_m ≤ δ + 2/e + ½log(e⁴/4) ≈ δ + 2.04 < δ + 3, which gives (4.11) for every m ∈ (0,½] and every δ > 0.
  - Step 2: (m,x) ↦ u_m(x) is jointly continuous and strictly increasing in x, so m ↦ s_m is continuous. Also s_m → 0 and
    s_{1/2} ≥ A_{1/2}e^{−2δ} = (4/27)e^{−2δ}, so the intermediate value theorem gives every s ∈ (0,(4/27)e^{−2δ}].
  - Step 3: m(s) → 0, s_m ~ A_me^{−δ/m} and f_m ~ A_me^{−cδ/m}, so mL_m → δ. The ratio is
    (1+o(1))(A_m/m²)^{1−c}(mL_m)^{2(1−c)} → (2δ/e)^{2(1−c)}. The same u satisfies both statements of (b).

  The constant and the threshold are correct.
- **Corollary 1.3** is correct, including the step with κ′2^{c−1}, which uses log(e/s) ≤ 2 log(1/s) for s ≤ e^{−1}. The
  remark that for p = 0 and δ > (log 2)/c it is contained in [MO, Theorem 2.2] is right: there,
  |E| ≤ e^{1−(δ+A)/m} → 0 and the factor e(2m)^{1−c} → 0.
- **Theorem 1.4(b)** is correct: apply the hypothesis at δ = δ₀ along the examples and use the limit in (b).
- **Remark 4.12.** I checked independently that ν_m/(1−m) is the extremal measure for w(x) = x^{m/(1−m)} on [0,1]. The facts
  u_m = 0 on [m²,1] and u_m < 0 on (0,m²) are exactly the variational conditions of that weighted problem, and they
  characterize the extremal measure. So its support is [θ²,1] with θ = m, and the density agrees with the stated formula.
  The Green-function identity is stated as unused, and it is consistent: both sides are harmonic off [m²,1] ∪ {0}, have the
  same singularities at 0 and ∞, and vanish on [m²,1].
- **Remark 4.13** is labelled heuristic. The arithmetic |F_{ct}|/|F_t|^c = A_m^{1−c} for m log(x/A_m) is right. Its
  description of [MO, Remark 2.4] and [MO, Corollary 2.3] agrees with the companion.

### 1.5 Theorem 1.4(a) (§5)
- 1−(1−z)^n has leading coefficient of modulus 1 and zeros 1−ω^j, so u = U^μ with μ a probability measure. u is admissible and
  increasing on [0,1].
- (1−x_t)^n = 1−e^{−nt}, so x_δ = a for δ = −n^{−1}log(1−q), where q = (1−a)^n.
- x_{cδ} ≤ 2a if and only if (1−2a)^n ≤ 1−(1−q)^c. This follows from (1−q)^c ≤ 1−cq and cq ≥ (1−2a)^n, which is the choice
  of n.
- The consequences for κ and for s₀ (when ε < 1−c) are correct, up to O2. So is the last sentence: δ → 0 along these examples.

### 1.6 Remarks 6.1–6.3 and the questions
- **Remark 6.1** is labelled as a sketch: "We do not give the details, and nothing in this paper depends on this remark". I did
  not verify the sketched argument. Two things I did check:
  - The Cartan-type estimate is correct as stated: the exceptional set is covered by discs whose radii sum to at most 2H, so
    its trace on ℝ has length at most 4H.
  - The order δ₀^{2(1−c)} of the constant agrees with Theorem 1.4(b).
- **Remark 6.2** is a sound outline.
  - Put M = max_{[0,1]} u ∈ (−cδ, 0]. The reduction to max u = 0 works with δ′ = δ + M > (1−c)δ and
    c′ = (cδ+M)/(δ+M) ≤ c.
  - If c′ is small, it can be raised to max{c′, c/2}, since the sets {u ≤ −t} shrink as t grows. This keeps the lower bound
    for c required by the comparison lemma.
  - The factor 2^{t+γ−1} comes from rescaling [0,1] to [−1,1].
  - With t = c + ε/3 and γ = ε/3, 2^{t+γ−1}|E|^{c+2ε/3} ≥ |E|^{c+ε} for small |E|.
  - The three slips it attributes to [BNS] are all real; I confirmed each in the BNS text:
    1. The Lagrange bound (|I|/2)^{k+1}‖P^{(k+1)}‖/(k+1)! is written for ‖R_k‖ on [−1,1] (p. 47), but it holds only on I,
       which is all the argument needs.
    2. In the proof of the comparison lemma, |E∩I| ≤ |I| ≤ 1/N should read 2/N.
    3. The remainder-set bound lacks the factor 2 (see O7).

  It is not labelled as a sketch (F1).
- **Remark 6.3.**
  - With E′ = (E+1)/2 and I′ = (I+1)/2, the hypothesis is exactly |I′| < κ₁φ(|E′|). The strict inequality allows the
    inner-regularity step.
  - The inequality for the sets 𝓔_P is Theorem 1.1(a) after rescaling, with κ = κ(t,δ₀). It implies the BNS comparison lemma
    for small |𝓔_P(δ)|.
  - The numbers quoted from [MO, Remark 2.5] agree with the companion: e(4/n)^{1−t}, 2e^{1−nδ} and δ > (log 2)/t.
- **Questions 1–4.** The uniform-in-δ statement (Theorem S′) appears only in Scope and as Question 1, as a question. It is
  claimed nowhere. The ratio (2/e)^{2(1−c)} in Question 1 and the value (2δ/e)^{2(1−c)} in Question 2 agree with
  Theorem 1.1(b).

## 2. Completeness and the upstream fixes
- **General δ.** Proposition 4.10 holds for every t > 0. Theorem 1.1(b), Corollary 1.3 and Theorem 1.4(b) are proved for
  every δ > 0. The restriction δ > (log 2)/c (or (log 2)/t) appears only in the comparisons with [MO] (lines 115 and 482).
  Fixed.
- **Continuity of m ↦ |F_δ(u_m)| = s_m.** Step 2 of the proof of Theorem 1.1(b) gives a complete argument: joint continuity
  from (4.3), strict monotonicity, and the intermediate value theorem. Fixed.
- **δ-dependence of the upper constant.** It is explicit in all of these places:
  - Theorem 1.1(b), as (δ+3)^{2(1−c)};
  - the two-sided display after Theorem 1.1;
  - the sentence "The lower bound in (a) is uniform in δ ≥ δ₀, while the constant in (b) depends on δ";
  - Scope, and Questions 1–2.

  Fixed.
- **The Ransford citation.** Proofs use only (P1) and (P2) from [Ra]. Lemma 2.4 replaces cap(K) ≥ |K|/4 and Frostman's theorem,
  which Remark 2.5 cites for context only. The Bernstein–Walsh inequality is proved (Lemma 2.2), not cited. Fixed.
- **Every statement is proved or labelled.**
  - Proved: Theorems 1.1 and 1.4, and Corollaries 1.2 and 1.3.
  - Labelled: the Green-function identity in Remark 4.12 ("we do not use this"), Remark 4.13 (heuristic) and Remark 6.1
    (sketch).
  - Unlabelled: Remark 6.2 (F1).
  - The scripts are evidence only; no proof uses them.

## 3. The question, its location, the recorded form of N146
- **Quotation.** I compared it with the journal PDF of [BNS]. It is word for word all of §6.2 "Potential theory approach" on
  p. 57: four paragraphs, ending with "by means of potential theory". It includes "A minute's reflection" and the single
  quotes around 'ideal' and 'asymptotic'. The only part of §6.2 not quoted is its last paragraph on p. 58, the disc question.
  The arXiv version (math/0301217v2) has "A minute reflection", and the paper notes this.
- **Other locations.** All were checked in the journal PDF:
  - the spreading lemma: §2, p. 46;
  - the improvement |I| ≤ |E|^{c+ε} for intervals: p. 46;
  - "ideal statement" and "too good to be true": p. 47;
  - the comparison lemma and 𝓔_P(δ): §3, p. 50;
  - the disc question: p. 58.

  The journal pages run 44–58, and the DOI resolves to this article.
- **Recorded form.** `problems.yaml` (id N146, result: solved, literature status STILL OPEN) records the following:
  - the BNS-expected bound |E|^{c+ε} for δ ≥ δ₀ and |E| ≤ s₀;
  - the ideal bound fails even up to constants;
  - s₀ must depend on δ₀;
  - the logarithmically corrected bound fails;
  - the sharp order |E|^c(log(1/|E|))^{−2(1−c)} for fixed c and δ ≥ δ₀, with the lower constant depending on (c,δ₀) and the
    upper on (c,δ).

  These match Corollary 1.2, [MO, Theorem 2.2], Theorem 1.4(a), Corollary 1.3 and Theorem 1.1, respectively.

  One small imprecision is in the record, not in the paper: the dependence of s₀ on δ₀ is necessary only for ε < 1−c. For
  ε ≥ 1−c the bound is trivial, since |E|^{c+ε} ≤ |E| ≤ |F_{cδ}(u)|. The paper states the restriction.
- **What "solved" means.** BNS asked to "estimate from below" the length of {u ≤ −cδ}, called |E|^c ideal, and expected
  |E|^{c+ε}. The paper proves the expected bound, and it determines the exact order of the minimal length for each fixed c
  and δ, with explicit constants on both sides. It does not:
  - determine the optimal constants;
  - decide whether a bound uniform in δ holds (Question 1);
  - decide whether polynomials attain the order;
  - treat the disc.

  The paper never uses the word "solved". Its main claim, "determines the order of the minimal length of F_{cδ}(u) for every
  fixed c and δ", is accurate. The record "solved" is justified in this sense: the requested lower estimate is given in sharp
  form, for fixed parameters.

## 4. Credits and novelty
- **My search.** I ran three searches; the outputs are in `code_audit1/literature_*.txt`.
  1. Works citing [BNS] in an open bibliographic index: four items. They are a Remez-type inequality for discrete sets
     (Israel J. Math., 2011), L^p-Carleman classes (Math. Ann., 2018), identity principles for Bernstein quasianalytic
     functions (Comment. Math., 2013), and a 2022 item on zero sets of multivariate polynomials. None treats the potential
     problem.
  2. arXiv metadata queries combining spreading lemma, comparison lemma, Remez, logarithmic potentials, subharmonic, Riesz
     measure, Cartan and incomplete polynomials. Only [BNS] itself is relevant.
  3. Web searches for the problem statement and for two-level Remez-type comparisons for potentials.

  I found no solution or partial result. The nearest results are one-level inequalities: [ELS], [An1] and [Br], and small-value
  estimates of Cartan type for potentials, such as D. S. Lubinsky, "Small values of polynomials and potentials with L_p
  normalization", Proc. Amer. Math. Soc. 127 (1999), 529–536. None of them compares two levels. The hedged claims "as far as
  we can tell … are new" and "apart from [MO] we are not aware of other work on the Problem" are consistent with what I found.
- **Credits in the paper.**
  - The Problem, the expected bound and the suggested route are credited to BNS.
  - The measures of Theorem 1.1(b) are credited to Mhaskar–Saff, Lorentz, Kemperman–Lorentz and Saff–Varga (Remark 4.12). I
    checked the attribution against [MS, p. 72], which says that, as shown in its references [5] and [14], the set Σ is the
    subinterval [θ², 1]. There [5] is Kemperman–Lorentz, and [14] is the Trans. Amer. Math. Soc. 249 paper, the paper's [SV].
  - The method of Theorem 1.1(a) is called classical: Bernstein–Walsh with the Green function of the slit plane, the
    two-constants estimate, cap(K) ≥ |K|/4, and a stopping time.
  - Remez-type inequalities are credited with references ([ELS], [An1], [An2], [Br]). The description of [ELS, Theorem 2.1]
    agrees with the theorem, which I checked in a copy hosted by one of its authors. For μ a probability measure with compact
    support, it gives a sharp bound for max_{[−1,1]} exp(U^μ + c) when {x ∈ [−1,1] : U^μ(x) + c ≤ 0} has measure at least
    2 − s, with the extremal cases identified.
  - Cartan is credited by name only, in Remark 6.1 (O6).
  - Lemma 2.4 is credited as a form of the classical capacity inequality, and Theorem 1.4(a) is called elementary.

  The credits are adequate.

## 5. Bibliography
- **DOIs and arXiv identifiers.** All twelve entries were checked; see `code_audit1/doi_check_output.txt` (DOI metadata) and
  `code_audit1/arxiv_ids_output.txt`.
  - [An1], [BNS], [Br], [ELS], [KL], [Lo], [MS], [Ra], [ST] and [SV]: each DOI resolves to the cited work, with matching
    authors, title, journal or series, volume, issue, pages and year.
  - The arXiv identifiers math/0301217 ([BNS]), math/9903199 ([Br]) and math/0601680 ([An2]) match authors and titles. Their
    journal references are Math. Scand. 95 (2004) 44–58, Ann. of Math. (2) 149 (1999) 511–533, and Surveys in Approximation
    Theory 2 (2006) 1–52.
  - The [MS] subtitle "(A generalization of incomplete polynomials)" matches the first page of the article.
  - [ST] is Grundlehren 316.
  - [MO] is the companion `paper/mini-observations/main.tex`. Its title agrees. All cited numbers agree, and so do the
    statements attributed to them: §2 (the harmonic-summand example), Proposition 2.1, Theorem 2.2, Corollary 2.3, and Remarks
    2.4 and 2.5.
- **Contents checked.** I checked [BNS] (journal and arXiv), [ELS, Theorem 2.1], [MS, pp. 71–72] and the abstract of [SV],
  which says that Δ(θ) = 2θ² − 1 is best possible; this is consistent with the attribution in [MS].

  Not checked by me: the label "[MS, Example 1, (3.4)]", because only pp. 71–72 were accessible. The content it supports is
  verified independently (§1.4, Remark 4.12). [Lo] and [KL] are cited only for their content as described in [MS].
- **Ransford theorem numbers (flagged).** I could not access the book. The one digitized copy I found is a restricted lending
  item, and its search-inside request was refused; a book-search service rate-limited this machine. So I could not check the
  wording of the statements, or their pages in the book itself. Each number is confirmed by independent published works that
  cite the same result under that number:

  | Cited as | Content in the paper | Independent citations with this number |
  |---|---|---|
  | Thm 2.3.1 | maximum principle, (P2) | I. E. Pritsker, J. Approx. Theory 118 (2002), 163–174, doi:10.1006/jath.2002.3713; P. Pflug and V.-A. Nguyên, Ann. Polon. Math. 90 (2007), 149–192, doi:10.4064/ap90-2-5 (maximum principle, citing Theorem 2.3.1 of the book) |
  | Thm 3.1.2 | potentials are subharmonic, harmonic off the support, (P1) | arXiv:1804.05875; arXiv:2312.14519; arXiv:2204.11226 |
  | Thm 3.3.4 | Frostman's theorem (Remark 2.5) | T. Ransford and J. Rostand, Math. Comp. 76 (2007), 1499–1520, doi:10.1090/s0025-5718-07-01941-2 (by the book's author); a Szeged preprint on Chebyshev polynomials; a Helsinki thesis, hdl:10138/44698 |
  | Cor 5.2.4 | cap([α,β]) = (β−α)/4 (after Lemma 2.3) | arXiv:2407.04962; arXiv:2509.26589; arXiv:2603.16676; a preprint of Pritsker on algebraic integers (which gives p. 134) |
  | Thm 5.3.2(c) | cap(K) ≥ \|K\|/4 for compact K ⊂ ℝ (Remark 2.5) | arXiv:2407.04962, which cites "Theorem 5.3.2(c)" explicitly. Theorem 5.3.2 (p. 138) is cited for part (a), cap ≥ diam/4 for continua, by a 2000 paper of Pritsker, and as Theorem 5.3.2 by arXiv:2604.03036, consistent with a multi-part theorem |

  The part letter (c) rests on one explicit citation plus this consistent structure. Theorems 2.3.1 and 3.1.2 are the only
  ones used in proofs, and both are standard facts whose numbers are confirmed several times.

## 6. Author line, acknowledgment, writing rule
- **Author.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 30) is exactly "Curated by Paata Ivanisvili". The
  title page and the running heads of pages 2, 4, …, 12 show it in this case, and the PDF Author field is identical. There is
  no `\thanks`, `\address`, `\email` or `\date`.
- **Acknowledgment.** Line 504 is the single line of the unnumbered "Acknowledgments" subsection, immediately before the
  bibliography, and it is the only mention of software tools. I searched `main.tex` and the PDF text, case-insensitively, for
  tool, model and company names, "agent", "code", "numerical", "script", "computer" and "@". The only hits outside this line
  are two ordinary words that contain a search string: "description" (proof of Lemma 4.5) and "Mathematical" (the [Ra] entry).
- **E-mail addresses and company names.**
  - There are no e-mail addresses in `main.tex`, the PDF text, `code/` or `STATUS.md`.
  - The only company names in the paper's files are the publishers of the three books [Lo], [Ra] and [ST], in the bibliography
    and in the reference list of `STATUS.md`. This is ordinary bibliographic data; 40 of the 83 papers in the repository name
    publishers in the same way. I do not treat it as a violation.
- **Metadata.** Title and Author are set; Creator, Producer, Subject and Keywords are empty. See O9 for the hidden banner.
- **Writing.** The paper is written in complete sentences, and every symbol is defined before use (admissible, F_t, Φ_{c,δ},
  κ₁, φ, 𝓔_P). There are no internal codenames and no references to the repository. Sketches and heuristics are labelled,
  except Remark 6.2 (F1).

## 7. Compilation and scripts
- **Build.** Fresh copy of `main.tex` in `/tmp`, four LaTeX passes to PDF (`nice -n 10`, `timeout 600`). All exit 0. The log
  has no warnings, no undefined or multiply defined references, and no over- or underfull boxes.
- **Comparison.** The new PDF has 12 pages and the same size (396405 bytes) as the committed one. A byte comparison
  (`code_audit1/pdf_compare.txt`) shows 66 differing bytes, all inside /CreationDate, /ModDate and /ID.
- **Metadata (PDF Info dictionary).** Title is the paper title, Author is "Curated by Paata Ivanisvili", and Creator,
  Producer, Subject and Keywords are empty.
- **Scripts.** The three scripts of `code/` were rerun on a copy in `/tmp` (`nice -n 10`, one thread, about 20 s in total).
  The outputs are byte-identical to `check_preliminaries_output.txt`, `check_lower_bound_output.txt` and
  `check_examples_output.txt`.

## Confirmation round (revision 1)

- Revision 1, commit ced3116a.
- md5 checked, in the working tree and in the commit: `main.tex` c20309c00fe36f407fc6477ae105fd59 and `main.pdf`
  546ed67c61ef1d2f2f2f11aa73783fb4. Both match.
- Read: `REVISIONS.md`, and `git diff 44485466 ced3116a` for `main.tex` only. The other auditor's report was not opened.
- Files checked in this round were kept in `/tmp`; no file other than this report was edited.

### Verdict: PASS

The required fix is applied correctly. Every other change is correct and introduces no error and no overclaim. The build,
metadata, author line, acknowledgment and scripts are all in order. No problem remains.

### 1. Required fix and adopted suggestions
- **F1 (required): applied.** Remark 6.2 now has the title "the route suggested in [BNS]; a sketch" (new l. 474). It ends
  "We only outline this argument; the details are not given, and nothing in this paper depends on this remark." (new l. 475;
  PDF p. 11). This differs from my text only in "it" → "this argument". Remark 6.1 is also titled "a second proof; a sketch",
  and the Organization paragraph now says "sketches of a second proof and of the route suggested in [BNS]".
- **O1: applied.** The abstract (new l. 38) is my text. The δ₀ sentence is moved out of the "Consequently" sentence, and the
  other audit's qualifier "for ε < 1−c" is added to it.
- **O3: applied.** All six point masses are now written δ_{{·}} (new ll. 59, 134 twice, 300, 451, 460, 475), with "the unit
  point mass at a" at the definition. Every remaining δ₀ is the threshold.
- **O4, O5, O7, O9: applied as proposed.** O9 is in a guarded form. The engine-banner key is gone from both the committed
  PDF and the rebuilt one.
- **O8: applied.** "for 0 < ε < (1−c)/(2−c)" is added to the paraphrase of the spreading lemma.
- **O6: applied in part.** The Remark 2.5 clause and a reference for the Cartan-type estimate in Remark 6.1 were added. No
  references were added for Lemmas 2.1, 2.2 and 3.1; that suggestion was optional, and the lemmas are proved in full.
- **O2: closed in the proof instead of the statement.** The statement of Theorem 1.4(a) is unchanged. See §2 below for why
  this is correct.

### 2. The other changes
- **Abstract qualifier.** "A polynomial example shows that for ε < 1−c the dependence on δ₀ cannot be removed" is exactly
  Theorem 1.4(a). For ε ≥ 1−c the bound |E|^{c+ε} ≤ |E| ≤ |F_{cδ}(u)| holds for all |E|, so the qualifier is needed and
  sufficient. The "Consequently" sentence now contains only Corollaries 1.2 and 1.3, which follow from Theorem 1.1.
- **O2 in the proof (new l. 462).**
  - The new ψ is κs^c(log(1/s))^{−2(1−c)} on (0, e^{−2}] and 1 on (e^{−2}, 1]. It maps (0,1] into (0,∞) and still
    satisfies ψ(s)/s → ∞, so the unchanged statement applies with s′ = e^{−2}.
  - The examples then have 0 < |F_δ(u)| ≤ e^{−2}. There ψ is the original function, and the examples lie inside the range
    |E| ≤ e^{−2} of Theorem 1.1(a).
  - Hence no constant κ independent of δ₀ can work, as claimed. The Corollary 1.2 case is unchanged.
- **Ransford citations.** Unlike in the first round, I could now check them against the book's own pages: the publisher's free
  previews of the front matter, the index, and the first pages of Chapters 3 and 5.
  - (P1), Theorem 3.1.2 (unchanged): verified verbatim on p. 53. Definition 3.1.1 there is p_μ(z) = ∫log|z−w|dμ(w), the
    paper's U^μ.
  - (P2), now "[Ra, §2.3]": the Contents (pp. vii–viii) list §2.3 "The Maximum Principle" (p. 29).
  - After Lemma 2.3, now "[Ra, Chapter 5]": the Contents list Chapter 5 "Capacity" (pp. 127–160), including §5.2
    "Computation of Capacity".
  - Remark 2.5, now "[Ra, p. 138]" and "[Ra, §3.3]": the index (p. 225) has "capacity, … estimate via … length, 138", and
    p. 138 lies in §5.3 "Estimation of Capacity" (from p. 137). The Contents list §3.3 "Equilibrium Measures" (p. 58).
  - All four new citations are correct.
- **Remark 2.5, new sentences.** The "Conversely" sentence is correct. Definition 5.1.1 (p. 127) gives
  c(K) = sup e^{I(μ)} over Borel probability measures supported in K. The measure ν of Lemma 2.4 is such a measure, with
  U^ν ≥ log(|K|/4) everywhere, so
  I(ν) = ∫U^ν dν ≥ log(|K|/4) and cap(K) ≥ |K|/4. The added clause is also correct: σ is 1-Lipschitz and σ(τ(t)) = t with
  τ(t) ∈ K, so σ maps K onto [0,|K|].
- **The Cartan reference [Ca].**
  - Author, title, journal, volume 45 (third series), pages 255–346, year 1928 and DOI agree with the DOI record.
  - In the openly accessible article, Théorème III is on p. 273, in Chapitre II, §I "Généralisation d'un théorème de
    Boutroux". It states: points M with MP₁ × ⋯ × MPₙ ≤ hⁿ can be enclosed in at most n circles whose radii sum to 2eh.
  - With h = H/e and n equal atoms of mass M/n, this gives exactly the estimate |{U^ν < M log(H/e)} ∩ ℝ| ≤ 4H of
    Remark 6.1. The general case needs approximation, which "cf." and "Cartan-type" signal correctly.
- **C10 (other audit, new l. 130).** It adds the hypotheses |P| ≤ e^{−δn} on E ⊂ I and δ ≥ δ₀, matching Remark 6.3.
  Correct.
- **Statements and numbering.** No statement of a theorem, lemma, proposition or corollary changed. I built revision 0 from
  the commit in my own directory and compared the `.aux` files. The 36 labels and all their numbers are identical. The only
  page shifts are Theorem 1.4 (p. 2 → 3), Lemma 3.2 (p. 5 → 6), and §4 with its equation (4.1) (p. 6 → 7), as
  `REVISIONS.md` states.

### 3. Build, metadata, author line, acknowledgment, scripts
- **Build.** Fresh copy of `main.tex` in `/tmp`, four LaTeX passes (`nice -n 10`, `timeout 600`). All exit 0. The log has no
  warnings, no undefined references or citations, and no over- or underfull boxes.
- **Comparison.** The new PDF has 12 pages and 398211 bytes, the same as the committed PDF. A byte comparison shows 70
  differing bytes, all inside /CreationDate, /ModDate and /ID.
- **Metadata.** Title is the paper title, Author is "Curated by Paata Ivanisvili", and Creator, Producer, Subject and
  Keywords are empty. The engine-banner key is absent.
- **Author line.** It is unchanged (new l. 31). In exact case it appears on the title page, on the running heads of pages
  2, 4, …, 12, and in the bibliography entry [MO]: 8 times in all, never in upper case, as in revision 0.
- **Acknowledgment.** The acknowledgment line (new l. 505) is byte-identical to revision 0 and still stands immediately before
  the bibliography (new l. 507). It is still the only mention of software tools. A case-insensitive scan of `main.tex` and the
  PDF text finds only the two old false positives, "description" and "Mathematical". There are no e-mail addresses, and the
  new [Ca] entry names no company.
- **Scripts.** The three scripts of `code/` were rerun on a copy in `/tmp` (`nice -n 10`, one thread):
  - `check_preliminaries.py`: 8.5 s;
  - `check_lower_bound.py`: 4.9 s;
  - `check_examples.py`: 6.3 s.

  All exit 0 with outputs byte-identical to the committed `*_output.txt` files. `code/` is unchanged since revision 0.
