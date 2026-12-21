# Second check: N177 (P124-Q1), a uniform upper bound for the extremal solution of the Gelfand problem with strong advection

Curated by Paata Ivanisvili

**Result: CONFIRMED.** arXiv:2607.22306v1 (Czemerinski, Mikheyenko, Tannas, Yao) answers the sheet's question. Theorem 1.1 proves u*_α(0) ≤ cA with f′(A) = C log α for every admissible f, without GMN's growth-regularity hypothesis (1.12)–(1.13). Theorem 1.2 answers the add-on question with a matching lower bound of the same form. I read every step of both proofs and found no gap: only typos, wrong cross-references, a harmless factor 2, and a few one-line steps left implicit. **Recommended status: SOLVED (preprint)**, provided the coordinator accepts undergraduate authors who worked under the supervision of Gordon and Nazarov as meeting the policy's "established human researchers" clause. Otherwise keep UNCLEAR, but replace the current reasons with "complete proof independently checked, no gap; unrefereed student preprint".

Independent deep second check of the only solution claim for N177. Done Dec 20, 2026 (20:45–21:22 PT), read-only. The TeX sources and PDFs of the preprint and of the source paper, and all scripts, were kept in `/tmp` only.

Five-line summary:
1. **Match.** The preprint treats the same problem, the same admissible class (GMN's standing assumptions, nothing added) and the same λ*(α) and u*_α. Theorem 1.1 is the bound of GMN Theorem 1.3 without (1.12)–(1.13), with constants that depend on (f, φ, ψ) but not on α (c = 2, C = 8/(IK)). Theorem 1.2 gives u*_α(0) ≥ Ã/2 with f′(Ã) = C̃ log α.
2. **Upper bound.** A logarithmic cut-off in the semi-stability inequality (the only two-dimensional step) keeps F(ū) nearly constant on a fixed small interval at the centre. The radial equation then forces F(ū(0)) ≤ ū(0)/I, and convexity plus GMN's asymptotics λ* ~ 2Kα/log α give f′(u*_α(0)/2) ≤ C log α.
3. **Lower bound.** Suppose f′(2u*_α(0)) were at most C̃ log α with C̃ small. A Hardy-type inequality (Lemma 4.2) then shows that raising the centre value of u* keeps the radial solution positive up to the boundary. A shooting argument then produces a classical solution for some λ > λ*, which GMN Proposition 1.1 excludes.
4. **Proof check.** Every step checks. The proofs use only the standing assumptions and GMN Proposition 1.1 and Theorem 1.1, which need nothing more. A numerical check with four nonlinearities agrees with every inequality used, including one nonlinearity built to have exactly the shape GMN's hypothesis excludes.
5. **Provenance.** Unrefereed student (REU) preprint, v1 only, written under the guidance of Gordon and Nazarov. No AI-assistance statement. As of Dec 20, 2026 there is no citing work, comment, dispute or erratum.

## 1. Match

### 1.1 The question
- Source: P. V. Gordon, V. Moroz, F. Nazarov, *Gelfand-type problem for turbulent jets*, arXiv:1905.11504v1 (27 May 2019; the only arXiv version), = J. Differential Equations 269 (2020) 5959–5996, DOI 10.1016/j.jde.2020.04.026 (journal reference given on the arXiv record).
- Setting (arXiv v1, p. 1, problem (1.1)–(1.4)): on the unit disc B ⊂ ℝ², −Δu − αrφ(r)∂_r u = λψ(r)f(u), u > 0 in B, u = 0 on ∂B. Here f : [0,∞) → (0,∞) is C¹, convex, non-decreasing, with K = ∫₀^∞ ds/f(s) < ∞; φ, ψ are non-negative, non-increasing and Lipschitz on [0,1], φ(0) = ψ(0) = 1, φ > 0 on [0,1), and ∫₀¹ M < ∞ with M(s) = max_{[0,s]} ψ/φ. There is no further normalisation (f(0) > 0 is part of "f : [0,∞) → (0,∞)").
- Proposition 1.1 (p. 2): λ*(α) ∈ (0,∞); minimal classical solutions u_{λ,α} for λ < λ*; the extremal solution u*_α = lim_{λ→λ*} u_{λ,α} is classical; minimal solutions for λ ∈ (0, λ*] are radial, strictly decreasing and semi-stable, (1.6) with weight μ(r) = exp(α∫₀^r sφ(s)ds), (1.7); no solutions for λ > λ*.
- The quoted passage (p. 3, lines 19–21 of the text, i.e. the paragraph between Theorem 1.2 and Theorem 1.3): "While Proposition 1.1 ensures that extremal solutions of problem (1.1) are bounded, the establishment of a reasonable uniform upper bound appeared to be a difficult task. However, in case of sufficiently regular non-linearities or non-linearities with sufficiently fast growth at infinity we have the following result." Theorem 1.3 (p. 3, lines 22–36) then gives u*_α(0) ≤ cA, f′(A) = c log α, "c > 0 is some constant independent of α", under the growth-regularity hypothesis (1.12)–(1.13), plus ∫_B (u*_α)^p → 0.
- So the source does not pose an explicit question. The only reading that makes sense is the sheet's: prove the bound of Theorem 1.3 for every admissible f, with constants independent of α (and allowed to depend on f, φ, ψ, exactly as in Theorem 1.3, where "c" is only said to be independent of α). The sheet adds "Is there a matching lower bound?"; the source does not ask that, but Remark 1.2 and Lemma 5.3 (p. 25) treat the lower bound for f = e^u.

### 1.2 The claim
- A. Czemerinski, A. Mikheyenko, N. Tannas, P. Yao, *Gelfand-type problem for turbulent jets: sharp L^∞ bound on extremal solutions*, arXiv:2607.22306v1 (submitted 24 Jul 2026 by P. Yao; 13 pages; math.AP, cross-listed math.CA; MSC 35J25, 35J60, 35J61, 35B40, 35B30, 80A25). No journal reference; the only DOI is the arXiv DOI 10.48550/arXiv.2607.22306. Read from the TeX source (one file, 521 lines) and the arXiv PDF.
- Standing assumptions (p. 1): the same equation on the same disc, and the same class: "f > 0 is an increasing, convex, and C¹ function" with K < ∞, and the same conditions on φ, ψ ("decreasing" = non-increasing). The proofs never use strict monotonicity of f, φ or ψ (the one place that says "f′ is increasing" is fixed in one line, §2.5), so the results hold for GMN's full class (f non-decreasing). Same λ*(α), same u*_α (limit of minimal solutions), same semi-stability (2) = GMN (1.6). Everything is quoted from GMN Proposition 1.1 and Theorem 1.1.
- Theorem 1.1 (p. 2): "fix arbitrary φ, ψ, f satisfying the above conditions"; there exist α₀, c, C ∈ (0,∞) such that u*_α(0) ≤ cA for all α ≥ α₀, where f′(A) = C log α.
- Theorem 1.2 (p. 2): there exist α̃₀, c̃, C̃ ∈ (0,∞) such that u*_α(0) ≥ c̃Ã for all α ≥ α̃₀, where f′(Ã) = C̃ log α.

### 1.3 Quantifiers and dependence
- In both theorems the constants may depend on (f, φ, ψ) and not on α. This is the dependence the sheet asks for, and the dependence implicit in GMN Theorem 1.3.
- The proofs give more:
  - Theorem 1.1 holds with c = 2 and C = 8/(IK), where I > 0 depends only on ψ₀ = ψ(α₁^{−1/2}). Choosing α₁ with ψ(α₁^{−1/2}) ≥ 1/2 makes I an absolute constant, so C depends on f only through K. Only α₀ depends on f, φ, ψ in an unquantified way (through the rate in GMN Theorem 1.1).
  - Theorem 1.2 holds with c̃ = 1/2 and any C̃ < 1/(kK), where k depends only on φ, ψ (Lemma 4.2). The same proof also gives c̃ = 1 (§2.7).
  - Before GMN Theorem 1.1 is used, both bounds are scale-free statements about F_α = λ*(α)f/(4α): F_α′(u*_α(0)/2) ≤ 2/I (for α ≥ α₁) and F_α′(2u*_α(0)) ≥ 1/k (for α large).
- A single-constant version in GMN's form (the same c in u*_α(0) ≤ cA and f′(A) = c log α) follows by taking c = max(2, 8/(IK)), with A the largest solution of f′(A) = c log α.

### 1.4 Match verdict
The geometry, flow profile, admissible class, the definitions of λ*(α) and u*_α, the form of the bound and the quantifiers all coincide with the sheet's question and with GMN Theorem 1.3 minus hypothesis (1.12)–(1.13). Theorem 1.2 answers the sheet's add-on question in the same form. **It is a match.**

Two caveats on the form, both inherited from the source:
- "Matching" means f′(u*_α(0)/2) ≤ C log α and f′(2u*_α(0)) ≥ C̃ log α, i.e. f′(Θ(1)·u*_α(0)) ≍ log α, with different constants inside f′. For f′ of moderate growth this fixes u*_α(0) up to a constant factor (f = e^u: u*_α(0) ≍ log log α; f = (1+u)^p: u*_α(0) ≍ (log α)^{1/(p−1)}). For very slowly growing f′ (for example f(u) ≈ u log²u, f′ ≈ log²u) the two sides differ by more than a constant factor: they give only log u*_α(0) ≍ (log α)^{1/2}.
- The source's word "reasonable" is not defined. The only candidate in the source is the form of Theorem 1.3, which is what the preprint proves.

## 2. Proof check

Notation as in the preprint: z = αr², ḡ(z) = g(√(z/α)), F = λ*f/(4α) and u = u*_α, so ū(0) = u(0). "Checked" means I re-derived the step myself from the TeX source. Page numbers refer to the 13-page arXiv PDF. Equation numbers are the preprint's: (3) is GMN Theorem 1.1, (4) the radial integral equation, (6) its rescaled form, (7) the rescaled semi-stability inequality.

### 2.1 Set-up, equations (4)–(10) (pp. 2–3): checked
- (4): multiplying the radial equation by rμ turns the left side into −(rμu′)′, because μ′ = αrφμ. Integrating from 0 gives u′(r) = −(λ*/(rμ))∫₀^r μψf(u)s ds. Checked.
- (6): with r dr = dz/(2α) and u′(r) = 2αr·ū′(z), (4) becomes ū′(z) = −(zμ̄)^{−1}∫₀^z μ̄ψ̄F(ū). Checked.
- (7): for radial η, ∫_B |∇η|²μ = 4π∫₀^α zη̄′²μ̄ and λ*∫_B η²ψμf′(u) = (πλ*/α)∫₀^α η̄²ψ̄μ̄f′(ū); dividing by 4π gives (7). Checked. The inequality is GMN (1.6). GMN Proposition 1.1(iii) and Lemma 2.4 state (1.6) for minimal solutions with λ ∈ (0, λ*], so it holds for u* itself (GMN pass to the limit λ ↑ λ*).
- (8)–(10): μ̄(z) = exp(½∫₀^z φ̄). Next, ψ₀ ≤ ψ̄ ≤ 1 on [0,1] for α ≥ α₁, because ψ is non-increasing and ψ̄(1) = ψ(α^{−1/2}) ≥ ψ(α₁^{−1/2}) = ψ₀. Finally 1 ≤ μ̄ ≤ e^{1/2} on [0,1], because 0 ≤ φ̄ ≤ 1. Checked.
- By (6), ū′ ≤ 0, so F(ū) is non-increasing. Checked.

### 2.2 Lemma 3.1 (p. 3): checked
Claim: ∫₀^z F′(ū) ≤ e^{1/2}/(ψ₀ log(1/z)) for z ∈ (0,1).
- The test function is η̄_z = 1 on [0,z], log(1/s)/log(1/z) on [z,1], and 0 on [1,α]. As a function on B it is radial, Lipschitz and supported in |x| ≤ α^{−1/2} < 1, so it lies in H¹₀(B). Checked.
- Left side of (7): only [z,1] contributes. With μ̄ ≤ e^{1/2} it is at most e^{1/2}∫_z^1 s·(s log(1/z))^{−2} ds = e^{1/2}/log(1/z). Right side: at least ψ₀∫₀^z F′(ū), by (9), (10) and η̄_z = 1 on [0,z]. Checked.
- This logarithmic cut-off is the only place where the dimension two is used. It needs nothing about f except F′ ≥ 0.
- The statement says z ∈ (0,1], but at z = 1 the right side is undefined. The proof and all later uses need only z < 1.

### 2.3 Lemmas 3.2 and 3.3 (p. 4): checked
- Lemma 3.2, −ū′(z) ≥ ψ₀e^{−1/2}F(ū(z)) on (0,1]: in (6), ψ̄μ̄F(ū(s)) ≥ ψ₀F(ū(z)) for s ≤ z, and 1/μ̄(z) ≥ e^{−1/2}. Checked.
- Lemma 3.3, −ū′(z) ≤ e^{1/2}F(ū(0)): ψ̄μ̄F(ū(s)) ≤ e^{1/2}F(ū(0)) and 1/μ̄ ≤ 1. Checked.

### 2.4 Lemma 3.4 (pp. 4–5): checked
Claim: F(ū(z)) ≥ F(ū(0))[1 − e/(ψ₀ log(1/z))] for z ∈ (0,1).
- F(ū(0)) − F(ū(z)) = ∫₀^z F′(ū)(−ū′) ≤ e^{1/2}F(ū(0))∫₀^z F′(ū) ≤ e·F(ū(0))/(ψ₀ log(1/z)). The first inequality is Lemma 3.3 and the second is Lemma 3.1. Checked. (The text cites "Lemma 3.2" for the first step; it is Lemma 3.3.)
- This is the heart of the upper bound: on a short enough interval [0, z], F(ū) cannot drop by more than a fixed fraction, whatever f is.

### 2.5 Proof of Theorem 1.1 (pp. 5–6): checked
- Integrating Lemma 3.2 (the text says "Lemma 3.3") gives ū(z) ≤ ū(0) − ψ₀e^{−1/2}∫₀^z F(ū).
- Fix z* < 1 with e/(ψ₀ log(1/s)) < 1 on (0, z*), and put I = ψ₀e^{−1/2}∫₀^{z*}(1 − e/(ψ₀ log(1/s))) ds > 0. By Lemma 3.4, ū(z*) ≤ ū(0) − I·F(ū(0)). Since ū(z*) ≥ 0, F(ū(0)) ≤ ū(0)/I. Checked. Both z* and I depend only on ψ₀.
- By convexity and F > 0, F(ū(0)) ≥ ∫_{ū(0)/2}^{ū(0)} F′ ≥ (ū(0)/2)F′(ū(0)/2). Hence F′(u(0)/2) ≤ 2/I, i.e. f′(u(0)/2) ≤ (8/I)·α/λ*. Checked.
- GMN Theorem 1.1 (the text cites "(4)"; it is (3)) gives λ*/α ≥ K/log α for α ≥ α₂. So f′(u*_α(0)/2) ≤ (8/(IK)) log α for α ≥ α₀ = max(α₁, α₂). Checked.
- From f′(u(0)/2) ≤ C log α to u(0) ≤ 2A: the paper says "since f′ is increasing", but f′ is only non-decreasing. Taking A to be the largest solution of f′(A) = C log α fixes this; so does taking any solution of f′(A) = 2C log α. A exists for large α, because f′ is continuous and unbounded (if f′ ≤ L, then f(t) ≤ f(0) + Lt and K = ∞).
- Remark: the same argument applies verbatim to the minimal solutions u_λ, λ < λ*, which are also semi-stable, and gives λf(u_λ(0))/(4α) ≤ u_λ(0)/I. Since f is superlinear, this bounds u_λ(0) uniformly for λ ∈ [λ*/2, λ*), which is an independent proof that u* is bounded.

### 2.6 Lemma 4.2 (pp. 7–8): checked, with a factor-2 slip
Claim: κ(s) = ψ̄(s)μ̄(s)∫_s^α dz/μ̄(z) satisfies ∫₀^t κ ≤ kt for all t ∈ [0, α], with k independent of α, once α is large.
- Combine Fubini, ψ̄(s) ≤ M̄(z)φ̄(s) for s ≤ z, and ∫₀^z φ̄μ̄ = 2(μ̄(z) − 1). This gives ∫₀^α κ ≤ 2∫₀^α M̄. Checked.
- The substitution z = αu² has dz = 2αu du, so 2∫₀^α M̄ = 4α∫₀¹ uM(u) du ≤ 4Rα, where R = ∫₀¹ M. The paper loses the factor 2 from dz and writes 2Rα (three times). With 4Rα the argument is unchanged and k = max(5, 4R/x).
- Choose x < 1/2 with φ(√(2x)) ≥ 1/2. Then φ̄ ≥ 1/2 on [0, 2xα] and ∫_{xα}^{2xα} φ̄ ≥ xα/2. So for s ≤ xα, κ(s) ≤ ∫_s^α exp(−½∫_s^z φ̄) dz ≤ 4 + α(1−2x)e^{−xα/4} ≤ 5 when α ≥ α₃. For t ≥ xα, ∫₀^t κ ≤ 4Rα ≤ (4R/x)t. Checked.
- k depends only on φ and ψ, through R and x.

### 2.7 Proposition 4.1 (pp. 6, 8–9): checked
- **The negation (p. 8).** If Theorem 1.2 fails for c̃ = 1/2 and a given C̃, then for arbitrarily large α we have 2u(0) < Ã, so f′(2u(0)) ≤ f′(Ã) = C̃ log α, for any solution Ã. GMN Theorem 1.1 (cited as "(4)" again) gives λ* < 4Kα/log α, hence F′(2u(0)) < KC̃ =: δ. Checked. Because this works for every solution Ã, the theorem holds with the largest one.
- **Order of quantifiers.** It is implicit in the paper, and correct: fix δ < 1/k, i.e. C̃ < 1/(kK); take α from the negation, large enough for Lemma 4.2; then take any v₀ ∈ (0, u*_α(0)). The statement's "for sufficiently small v₀ there exists α" must be read in this order. Since u*_α(0) → ∞ (GMN Theorem 1.2), any v₀ ∈ (0,1) works once α is large.
- **Positivity.** Let v solve (14); it exists by Proposition 5.2. Suppose z₀ ∈ (0, α] is the first zero of v. On [0, z₀] we have v ≥ 0, so the integrand of (14) is non-negative and v′ ≤ 0. Hence ū + v ≤ ū(0) + v₀ < 2u(0) there; the paper uses this monotonicity without stating it. The mean value theorem then gives F(ū+v) − F(ū) ≤ v·F′(2u(0)) < δv. Checked.
- **The Hardy-type step.** Integration by parts (v(z₀) = 0), Fubini and the definition of κ give ∫₀^{z₀} v ≤ δ∫₀^{z₀} κv. Write v(s) = ∫_s^{z₀}(−v′) and apply Lemma 4.2: ∫κv ≤ k∫₀^{z₀} t(−v′(t)) dt = k∫₀^{z₀} v. So ∫v ≤ kδ∫v with ∫v > 0, a contradiction for δ < 1/k. Checked.
- So v > 0 on [0, α]; in particular v(α) > 0.
- Remark (not in the paper): F′ is continuous, so the argument runs whenever F′(u(0) + v₀) < 1/k for some v₀ > 0. Hence F_α′(u*_α(0)) ≥ 1/k for every large α, with no negation needed: Theorem 1.2 holds with c̃ = 1 and any C̃ < 1/(kK).

### 2.8 Appendix: Propositions 5.1 and 5.2 (pp. 10–12): checked
- **Proposition 5.1** (existence and uniqueness for v′ = −(zμ̄)^{−1}∫₀^z ψ̄μ̄g̃(h+v), v(0) = v₀) uses Picard iteration on X = {v ∈ C[0,α] : max v ≤ v₀}:
  - T maps X into X: Tv is non-increasing because g̃ > 0, and it is continuous at 0;
  - g̃ is Lipschitz on (−∞, h₀+v₀] with constant ℓ = g′(h₀+v₀);
  - ‖Tⁿu − Tⁿv‖ ≤ (ℓα)ⁿ/n!·‖u − v‖, so Banach's theorem applies to T^N.

  Checked. Uniqueness holds among all continuous solutions, not only in X, because every solution has v′ ≤ 0. Typos: the limit at z = 0 is g̃(h(0) + v(0)), not g̃(h(0) + v₀); ℓ is undefined when h₀ + v₀ < 0 (then ℓ = 0 works); "Tu(r) − Tu(r)" should read "Tu(r) − Tv(r)". The first Lipschitz estimate drops ψ̄ from the integrand; this is a silent use of ψ̄ ≤ 1 and is valid.
- **Proposition 5.2** (existence for (14)): by (6), v₁ = ū − ū(0), so h = ū − v₁ is the constant ū(0). Take v₂ from Proposition 5.1 with g = F; then v = v₂ − v₁ solves (14). Checked.

### 2.9 Proof of Theorem 1.2: the shooting argument (pp. 9–10): checked
- w₁ = ū + v solves (P)₁ with w₁(0) = γ₀ = u(0) + v₀, and w₁(α) = v(α) > 0. Checked.
- (P)_ρ has a unique solution for each ρ > 0 (Proposition 5.1 with h ≡ 0). Every solution has w_ρ′ < 0, so w_ρ ≤ γ₀, and f̃ is Lipschitz with constant f′(γ₀) on the range that matters.
- For large ρ′, −w′_{ρ′} ≥ ρ′·λ*f(0)y/(4α), where y is the infimum over (0, α] of (zμ̄(z))^{−1}∫₀^z ψ̄μ̄. This function is continuous and positive with limit 1 at z = 0, so y > 0. Hence w_{ρ′}(α) < 0. Checked.
- ρ ↦ w_ρ(α) is Lipschitz on [1, ρ′], by Grönwall's inequality. Checked.
- By the intermediate value theorem, w_{ρ*}(α) = 0 for some ρ* ∈ (1, ρ′). Since w′ < 0, w_{ρ*} > 0 on [0, α), so f̃ = f along it, and w(r) = w_{ρ*}(αr²) solves (4) with λ = ρ*λ* > λ*. Checked.
- One routine step is not written out: a positive solution of (4) with w(1) = 0 is a classical radial solution of (1). By (4), w′(r) = −λf(w(0))r/2 + o(r), so x ↦ w(|x|) is C² at the origin; elsewhere it is C² by the ODE. This contradicts GMN Proposition 1.1(iv) (Lemma 2.3: no classical or weak solutions for λ > λ*). Alternatively, w is a positive classical super-solution for λ = ρ*λ*, and GMN Lemma 2.1 then gives a solution.

### 2.10 Cited results, and hypotheses on f
| Result used | Where | Hypotheses in GMN | Met? |
|---|---|---|---|
| GMN Prop. 1.1(i)–(ii), Lemmas 2.2, 2.5: λ* ∈ (0,∞), minimal solutions, u* = lim u_λ is classical | throughout | standing assumptions | yes |
| GMN Prop. 1.1(iii), Lemma 2.4: u* radial, decreasing, semi-stable (1.6) for λ ∈ (0, λ*] | (7), Lemma 3.1 | standing assumptions | yes |
| GMN Prop. 1.1(iv), Lemma 2.3: no solutions for λ > λ* | end of §4 | standing assumptions | yes |
| GMN Thm. 1.1, λ* log α/(2Kα) → 1: lower bound (via Cor. 3.1) and upper bound (via Lemma 3.1) | proof of Thm. 1.1; proof of Prop. 4.1 | standing assumptions | yes |
| Banach fixed-point theorem, Grönwall, intermediate and mean value theorems, Fubini | §§4–5 | standard | yes |

- Not used: GMN Theorem 1.3, its hypothesis (1.12)–(1.13), the C² criterion of GMN Lemma 5.2 (Remark 1.1), or any other growth or regularity condition on f.
- The properties of f actually used:
  - f > 0 and f(0) > 0 (the shooting step);
  - f ∈ C¹ with f′ ≥ 0 (chain rule, mean value theorem);
  - convexity, i.e. F′ non-decreasing (the last step of Theorem 1.1, the mean value step of Proposition 4.1, the Lipschitz constant in Proposition 5.1);
  - K < ∞, only through GMN Theorem 1.1 and the existence of A.
- Properties of φ, ψ used: continuity at 0 (to choose ψ₀ and x), monotonicity, 0 ≤ φ, ψ ≤ 1, and ∫₀¹ M < ∞ (for R). These are GMN's standing assumptions.
- So there is no unstated growth-regularity hypothesis on f.

### 2.11 Numerical sanity check
The scripts are in `/tmp` and are not part of the repository.
- **Set-up.** Profiles φ(r) = e^{−4r²} and ψ(r) = e^{−6r²}, which are admissible with M ≡ 1. The radial equation (6) was integrated in the variable log z with a stiff solver (relative tolerance 10⁻¹⁰). For each centre value γ, shooting gave the β(γ) = λ/(4α) for which the solution vanishes at z = α. Every point of this curve is a solution, so λ* = 4α·max_γ β(γ), and u*_α(0) is the maximiser.
- **Four nonlinearities:**
  - f = e^u (K = 1);
  - f = (1+u)² (K = 1);
  - staircase 1: a C¹ convex f whose derivative equals 2ⁿ on stretches of fixed length joined by short ramps (K ≈ 1.67). It still satisfies (1.12)–(1.13), because f grows by a bounded factor along each stretch.
  - staircase 2: the same construction, but the n-th flat stretch is long enough that f grows by the factor n+2 across it while f′ stays constant (K ≈ 2.06). This is exactly the behaviour excluded by GMN's hypothesis (1.12)–(1.13): within the computed range, f(t₂) ≥ c₁f(t₁) with f′(t₂) = f′(t₁) for c₁ up to 7. No finite computation can test an asymptotic hypothesis; this case only checks that the inequalities of the proof do not quietly depend on it.
- **Results** for α ∈ {10², 10³, 10⁴, 10⁶, 10⁸, 10¹²}; four values of α are shown. The Lemma 3.1 ratio is max_z ψ₀ log(1/z)∫₀^z F′(ū)/e^{1/2}, which must be ≤ 1. The Lemma 3.4 margin is min_z [F(ū(z)) − F(ū(0))(1 − e/(ψ₀ log(1/z)))], which must be ≥ 0.

| f | α | u*_α(0) | λ*·log α/(2Kα) | F′(u*/2) | F′(u*) | F′(2u*) | Lemma 3.1 ratio | Lemma 3.4 margin |
|---|---|--:|--:|--:|--:|--:|--:|--:|
| e^u | 10² | 2.13 | 0.96 | 0.30 | 0.87 | 7.3 | 0.16 | 0.12 |
| e^u | 10⁴ | 2.82 | 1.01 | 0.22 | 0.92 | 15.3 | 0.18 | 0.12 |
| e^u | 10⁸ | 3.51 | 1.01 | 0.16 | 0.92 | 30.7 | 0.18 | 0.12 |
| e^u | 10¹² | 3.92 | 1.00 | 0.13 | 0.92 | 46.2 | 0.18 | 0.12 |
| (1+u)² | 10² | 3.13 | 0.76 | 0.42 | 0.68 | 1.19 | 0.13 | 0.20 |
| (1+u)² | 10⁴ | 6.36 | 0.89 | 0.40 | 0.71 | 1.33 | 0.15 | 0.34 |
| (1+u)² | 10⁸ | 12.92 | 0.94 | 0.38 | 0.71 | 1.37 | 0.15 | 0.65 |
| (1+u)² | 10¹² | 19.48 | 0.96 | 0.37 | 0.71 | 1.39 | 0.15 | 0.96 |
| staircase 1 | 10² | 4.26 | 0.94 | 0.34 | 0.68 | 5.4 | 0.14 | 0.25 |
| staircase 1 | 10⁴ | 5.74 | 1.00 | 0.18 | 0.73 | 11.6 | 0.16 | 0.26 |
| staircase 1 | 10⁸ | 7.28 | 1.00 | 0.18 | 0.73 | 23.2 | 0.16 | 0.26 |
| staircase 1 | 10¹² | 7.94 | 1.00 | 0.12 | 0.97 | 31.0 | 0.21 | 0.25 |
| staircase 2 | 10² | 4.77 | 0.73 | 0.33 | 0.65 | 1.30 | 0.14 | 0.29 |
| staircase 2 | 10⁴ | 9.92 | 0.85 | 0.38 | 0.76 | 0.76 | 0.17 | 0.51 |
| staircase 2 | 10⁸ | 24.40 | 0.91 | 0.41 | 0.82 | 0.82 | 0.18 | 1.23 |
| staircase 2 | 10¹² | 52.20 | 0.93 | 0.56 | 0.56 | 1.11 | 0.12 | 2.87 |

- **Findings:**
  - λ*·log α/(2Kα) tends to 1, as GMN Theorem 1.1 predicts: it lies in 0.94–1.01 for e^u and staircase 1, and converges more slowly for (1+u)² and staircase 2 (0.76 → 0.96 and 0.73 → 0.93). This validates the code.
  - In all 24 runs the inequalities of the proof hold with room to spare. The Lemma 3.1 ratio is at most 0.21, and the Lemma 3.4 margin is at least 0.12. F(ū(0)) ≤ ū(0)/I holds by a wide margin: F(ū(0)) ≤ 22 while ū(0)/I ≥ 1700 (I ≈ 1–1.5·10⁻³).
  - The scale-free forms of both theorems hold. F′(u*/2) stays in [0.12, 0.56], far below 2/I ≈ 1300, and F′(2u*) stays ≥ 0.76. Even F′(u*) stays in [0.56, 1.06], as the c̃ = 1 remark in §2.7 predicts.
  - For e^u, u*_α(0) − log log α = 0.60 ± 0.01 for all six values of α. For (1+u)², u*_α(0)/log α lies in [0.68, 0.71].
  - At α = 10¹² the solver reported repeated error-test failures in a few shots. The root-finding still converged and the values follow the trend.

### 2.12 Consistency with the known special cases
- **f = e^u.** GMN prove u*_α(0) = O(log log α) (Remark 1.2, Lemma 5.3) and, inside the proof of Lemma 5.3, u*_α(0) ≥ ½ log log α − c. Theorems 1.1–1.2 give ½ log log α − c ≤ u*_α(0) ≤ 2 log log α + c: the same lower bound, and an upper bound of the same order. The intermediate steps give more:
  - F(ū(0)) ≤ ū(0)/I yields u*_α(0) ≤ log log α + log log log α + O(1);
  - the c̃ = 1 remark yields u*_α(0) ≥ log log α − O(1);
  - the numerics, u*_α(0) ≈ log log α + 0.60, agree.
- **f = (1+u)^p.** Both theorems give u*_α(0) ≍ (log α)^{1/(p−1)}, consistent with GMN Theorem 1.3, which applies to this f.

### 2.13 A consequence that is not stated in the paper
Theorem 1.1 also removes hypothesis (1.12)–(1.13) from the second conclusion of GMN Theorem 1.3, namely ∫_B (u*_α)^p → 0 for 1 ≤ p < ∞:
- By convexity, f(A)/A ≤ f(0)/A + f′(A) ≤ 2C log α for large α.
- So A is at most the largest solution of f(θ)/θ = 2C log α. By GMN Lemma 4.3, which is unconditional, that solution is ≤ α^γ for every γ > 0. Hence u*_α(0) ≤ 2α^γ.
- GMN's own derivation of the L^p limit (§5, end of the proof of Theorem 1.3) uses only this bound and the unconditional profile estimate of GMN Lemma 4.1.

### 2.14 Minor issues (none affects correctness)
- Wrong cross-references:
  - "By (4)" (p. 6) and "From (4)" (p. 8) should cite (3), the λ* asymptotics;
  - in the proof of Lemma 3.4, "the inequality in Lemma 3.2" should be Lemma 3.3;
  - in the proof of Theorem 1.1, "Integrating the inequality in Lemma 3.3" should be Lemma 3.2;
  - the heading "Proof of Theorem 1" should be "Theorem 1.1";
  - "ũ(0)" in the introduction to §3 should be ū(0).
- Lemma 4.2: 2Rα should be 4Rα (pp. 7–8, three occurrences), giving k = max(5, 4R/x).
- Lemmas 3.1 and 3.4 are stated for z ∈ (0,1] but need z ∈ (0,1).
- End of the proof of Theorem 1.1: "f′ is increasing", but f′ is only non-decreasing; take A to be the largest solution (§2.5).
- Proposition 4.1: the order of quantifiers (δ, then α, then v₀) and the monotonicity of ū + v on [0, z₀] are implicit (§2.7).
- Proposition 5.1: the typos listed in §2.8.
- End of the proof of Theorem 1.2: the regularity of the radial solution at the origin is not written out (routine, §2.9).
- The TeX source contains a commented-out earlier version of Proposition 5.1 and two lines of drafting conversation after `\end{document}`; neither appears in the PDF.

### 2.15 Assessment of the proof
Both proofs are complete and correct. No step needs an idea that is missing from the paper. The omissions are one-line fixes:
- take A to be the largest root;
- the monotonicity of ū + v on [0, z₀];
- regularity at the origin of the shooting solution;
- 4Rα in place of 2Rα.

I would sign off on both proofs.

## 3. Provenance and reception

### 3.1 Versions and publication
- arXiv:2607.22306v1 is the only version. It was submitted Fri, 24 Jul 2026, 13:47:32 UTC by P. Yao (10 KB); comments "13 pages". The abs page for v2 returns 404; I re-checked this on Dec 20, 2026, at 21:06 PT.
- There is no journal version:
  - Crossref: the title query returns GMN as the closest match and nothing else relevant. An author query for "Czemerinski" returns no paper on this topic.
  - OpenAlex: one record, W7171439140, of type "preprint", with arXiv as its only location.
  - zbMATH Open: preprint record 903113627 ("Preprint, arXiv:2607.22306 [math.AP] (2026)"), with no review.
- There is no erratum, withdrawal note or comment on the arXiv record.

### 3.2 Authors and supervision
- **REU listing.** The Kent State University REU page lists the four authors among the "REU 2026 Students". It lists Peter Gordon, Mark Lewis, Fedja Nazarov and Jenya Soprunova as advisors. Its "REU Publications" panel does not (yet) list the preprint.
- **Acknowledgements (p. 13).** The project "was carried out during the 2026 REU program at the Department of Mathematical Sciences at Kent State University, supported by the National Science Foundation under Grant No. DMS-2439984". The authors thank "Peter Gordon and Fedor Nazarov for their guidance and assistance on the project, and Zachary Chase for assistance with making edits on the paper". Gordon and Nazarov are two of the three authors of the source paper.
- **Author records (OpenAlex).**
  - A. Czemerinski: 2 works, the preprint and a 2026 mathematical-physics paper with two co-authors in the journal *Mathematics* (DOI 10.3390/math14244659 = arXiv:2611.14843); affiliation University of Florida.
  - A. Mikheyenko and N. Tannas: 1 work each, the preprint.
  - P. Yao: the record merges unrelated namesakes; the conference programme below lists P. Yao with Brown University.

  None of the four has an earlier refereed paper in analysis or PDE. They are undergraduate students, not established researchers.
- **Public posts.** The first author made three public posts on a professional-networking site; the dates are those of the search index:
  - 26 Jul 2026: worked with the other three "under the guidance of Peter Gordon and Fedor Nazarov"; "we established explicit sharp upper and lower bounds for the maximum value of the extremal solution"; "we are also currently preparing a manuscript".
  - 31 Jul 2026: talk at the Young Mathematicians Conference.
  - 8 Nov 2026: presented the work with A. Mikheyenko at the University of Florida Fall Undergraduate Research Symposium, "under the supervision of Professors Peter Gordon and Fedor Nazarov".

### 3.3 Talks and program reports
- **Young Mathematicians Conference 2026, The Ohio State University** (abstract book dated August 4, 2026). Talk 2.6 (ID 13), "Gelfand-type problem for turbulent jets: An L∞ bound on extremal solutions", by A. Czemerinski and P. Yao, with the line "Kent State University [Mentor: Fedor Nazarov, Peter Gordon]". The abstract claims only the upper bound ("there exist c, C ∈ (0, ∞) such that, for sufficiently large α, one has u*_α(0) ≤ cA, where A solves f′(A) = C log α"). Contact details printed there are not reproduced here.
- **University of Florida Fall Undergraduate Research Symposium** (Nov 2026): known only from the post above; I did not find a programme entry.
- The REU page has no report on the project beyond the student list.

### 3.4 Statements by Gordon or Nazarov
- I found none beyond three items: the acknowledgement, the mentor line in the conference programme, and the advisor listing on the REU page.
- Neither has cited the preprint:
  - Gordon's latest arXiv paper is from 20 Jul 2026, before the preprint.
  - Gordon revised Guo–Gordon (arXiv:2606.07307) on 16 Dec 2026 (v3). The revision cites GMN but not the preprint. It concerns a different regime (bounded flow amplitude), so the omission is neutral.
  - Nazarov's only later arXiv paper (21 Oct 2026) is on an unrelated topic.

### 3.5 Citing works, comments, disputes, errata
- OpenAlex lists no citing works for the preprint (`cites:W7171439140` = 0, Dec 20, 2026, 21:06 PT). The second citation-graph index rate-limited the query for the preprint (429).
- GMN has 11 citing works in OpenAlex (10 in the second index), one of which is the preprint. I checked the full text of the three other 2026 citers:
  - X. Cabré's survey (arXiv:2603.03161 = DOI 10.1137/25m1803978);
  - Ma–Gordon–Roussarie–Shang–Brauner (arXiv:2603.26038 = Discrete Contin. Dyn. Syst., DOI 10.3934/dcds.2026150);
  - Guo–Gordon (arXiv:2606.07307v3).

  All three cite GMN only in passing, and none mentions the N177 bound or the preprint.
- Web searches found only:
  - the arXiv pages;
  - the conference abstract book;
  - the REU page;
  - aggregator or mirror pages that reproduce the abstract;
  - one automatically generated (machine-written) summary page;
  - the posts listed above.

  There is no thread on the main research-mathematics Q&A site, no critique or dispute, and no erratum.

### 3.6 AI-assistance
There is no AI-assistance statement. I checked the PDF, the complete TeX source including comments, the arXiv comments field ("13 pages") and the acknowledgements. The source shows ordinary signs of human drafting:
- a comment line "all functions rescaled? we have bars.";
- a commented-out earlier version of Proposition 5.1 under "% Revised version:";
- after `\end{document}`: "hello / should i write out derivation for linearization?, you just say by taylor theorem or smth we have:";
- the inconsistent cross-references of §2.14.

Undisclosed assistance cannot be ruled out from a text alone, but there is no evidence for it. Under the catalog policy this is a human-authored preprint.

## 4. Verdict and recommendation

### 4.1 Verdict: CONFIRMED
The preprint answers the sheet's question exactly as posed, and the add-on question about a matching lower bound in the same form. Both proofs are complete and correct. No step is missing that would need a new idea; the smallest omissions are the one-line fixes of §2.15. No growth-regularity hypothesis on f is used, openly or implicitly, and every cited result holds under GMN's standing assumptions.

### 4.2 Recommended status: SOLVED (preprint), with one policy decision for the coordinator
- **The mathematics supports SOLVED (preprint).** The proof is short (13 pp.). It has now been checked line by line here, including the lower bound that the sheet lists as unchecked, and numerically. It has been public for five months without critique.
- **The sheet's two current reasons for UNCLEAR:**
  - (ii) "the lower bound has not been independently checked" is now resolved.
  - (i) "the original item is borderline as a posed question" is a classification matter, not a literature finding. The sheet's own Problem is explicit, and the preprint answers it in the sheet's exact form.
- **The policy point** (`catalog/INSTRUCTIONS_openness.md`, lines 55–60) asks for "an undisputed preprint by established human researchers".
  - Undisputed: yes.
  - Human-authored: yes.
  - The authors themselves are undergraduates with no prior refereed work in the field. However, the work was done in a supervised research program under Gordon and Nazarov, two of the three authors of the source, and was presented publicly with both named as mentors. The authors thank them for "guidance and assistance on the project".
- **My recommendation: SOLVED (preprint).** Documented supervision by the source's own authors plus an independent complete check meets the purpose of the clause, which is to exclude unvetted or machine-generated claims. Since this reading of the clause is a judgement call, the coordinator should confirm it.
- **Fallback, if the clause is read strictly** (the authors themselves must be established): keep UNCLEAR, and use the fallback note in §4.3.

### 4.3 Ready-to-paste text for the sheet (`problem.tex`)
Status line:
```latex
\textbf{Literature status:} SOLVED (preprint) \cite{CMTY} (see Section~\ref{sec:prev}).\\
```
Replace the three items "Claimed solution", "Why it is not counted as solved" and "Claimed best bounds" by:
```latex
\item \emph{Solution (preprint).} A.~Czemerinski, A.~Mikheyenko, N.~Tannas, P.~Yao \cite{CMTY} (arXiv, July 2026, v1, unrefereed; an undergraduate project of the 2026 Kent State REU, carried out under the guidance of P.~Gordon and F.~Nazarov) prove, for every admissible $f,\varphi,\psi$ and with no growth-regularity hypothesis, that for $\alpha\ge\alpha_0$
\[
f'\big(u^*_\alpha(0)/2\big)\le C\log\alpha \quad\text{(Theorem~1.1)},\qquad f'\big(2u^*_\alpha(0)\big)\ge \tilde C\log\alpha \quad\text{(Theorem~1.2)};
\]
that is, $u^*_\alpha(0)\le 2A$ with $f'(A)=C\log\alpha$ ($A$ the largest root) and $u^*_\alpha(0)\ge\tilde A/2$ with $f'(\tilde A)=\tilde C\log\alpha$. Here $C=8/(IK)$ with $I>0$ depending only on $\psi$, $\tilde C<1/(kK)$ with $k$ depending only on $\varphi,\psi$, and $\alpha_0$ depends on $f,\varphi,\psi$ through the rate in \cite[Theorem~1.1]{GMN}. Upper bound: a logarithmic cut-off in the semi-stability inequality keeps $f(u^*_\alpha)$ nearly constant for $r\le c\,\alpha^{-1/2}$, and the radial equation then gives $\lambda^*f(u^*_\alpha(0))/(4\alpha)\le u^*_\alpha(0)/I$; convexity and $\lambda^*\sim2K\alpha/\log\alpha$ finish. Lower bound: if $f'(2u^*_\alpha(0))$ were smaller, a Hardy-type inequality and a shooting argument would produce a classical solution with $\lambda>\lambda^*$. An independent line-by-line check of both proofs (\texttt{catalog/recheck/second\_check\_N177.md}, December 2026) found no gap, only typos, wrong cross-references and a harmless factor~$2$ in Lemma~4.2.
\item \emph{Caveats.} (i) ``Matching'' means $f'(u^*_\alpha(0)/2)\lesssim\log\alpha\lesssim f'(2u^*_\alpha(0))$. This determines $u^*_\alpha(0)$ up to a constant factor when $f'$ grows at least polynomially ($u^*_\alpha(0)\asymp\log\log\alpha$ for $e^u$, $\asymp(\log\alpha)^{1/(p-1)}$ for $(1+u)^p$), but not for very slowly growing $f'$: for $f(u)\approx u\log^2u$ it gives only $\log u^*_\alpha(0)\asymp(\log\alpha)^{1/2}$. (ii) The source poses no explicit question; the item follows the form of Theorem~1.3. (iii) The preprint is unrefereed; the status should be revisited if a refereed version or a critique appears.
\item \emph{Best known bounds.} For every admissible $f$ and large $\alpha$: $f'(u^*_\alpha(0)/2)\le C\log\alpha$ and $f'(2u^*_\alpha(0))\ge\tilde C\log\alpha$ \cite{CMTY}. As a consequence (not stated in \cite{CMTY}), $u^*_\alpha(0)\le\alpha^{\gamma}$ for every $\gamma>0$ by \cite[Lemma~4.3]{GMN}, so the argument of \cite[\S5]{GMN} gives $\int_B(u^*_\alpha)^p\,dx\to0$ for all $p<\infty$ and all admissible $f$.
```
Fallback note, if the status stays UNCLEAR (in place of "Why it is not counted as solved"):
```latex
\item \emph{Why it is still UNCLEAR.} Both proofs (Theorems~1.1 and~1.2) were checked line by line in an independent second check (\texttt{catalog/recheck/second\_check\_N177.md}, December 2026) and no gap was found. The status is UNCLEAR only because the sole source is an unrefereed preprint by undergraduate authors (v1 only, no citing works); it should become SOLVED once the preprint is refereed or its result is confirmed in print by researchers in the area.
```

### 4.4 Caveats to keep
1. **Unrefereed student work.** The preprint is v1 only and unrefereed, by student authors. The supervision by Gordon and Nazarov is documented only by the acknowledgement, the conference programme and the REU page. Neither has made a public statement about the result.
2. **What "matching" means.** It is meant in the sense f′(Θ(1)·u*_α(0)) ≍ log α, with constants 1/2 and 2 inside f′. This determines u*_α(0) up to a constant factor only when f′ grows at least polynomially.
3. **Constants.** c = 2 and C = 8/(IK) (I depends only on ψ₀); C̃ < 1/(kK); α₀ depends on (f, φ, ψ) through the unquantified rate in GMN Theorem 1.1. The constants are not optimised; I did not try to sharpen them.
4. **The source's question.** The source poses no explicit question; the "reasonable upper bound" is read as the form of GMN Theorem 1.3, as on the sheet.
5. **The L^p extension.** The extension of the second conclusion of GMN Theorem 1.3 (∫_B (u*_α)^p → 0) to all admissible f follows from Theorem 1.1 and GMN Lemmas 4.1 and 4.3 (§2.13), but the preprint does not state it.

## 5. Searches done (Dec 20, 2026)
Web-search queries are paraphrased.

| Query | Tool | Hits |
|---|---|--:|
| `id_list=2607.22306,1905.11504` | arXiv API | 2 (v1 each; no journal reference for 2607.22306) |
| abs pages `2607.22306`, `v1`, `v2`; `1905.11504v2`, `v3` | arXiv | 200, 200, 404; 404, 404 |
| abs page `2607.22306`, re-checked at 21:06 PT | arXiv | v1 only |
| `all:"turbulent jets" AND all:Gelfand` | arXiv API | 2 (GMN; the preprint) |
| `all:"extremal solution" AND all:advection` | arXiv API | 3 (2008, 2010, 2019; regularity questions, unrelated) |
| `all:"extremal solutions" AND all:"strong flow"` | arXiv API | 2 (GMN; the preprint) |
| `au:Gordon_P AND cat:math.AP` | arXiv API | 1 (2011, unrelated) |
| `au:"Peter V. Gordon"`, newest first | arXiv API | 15 (latest 20 Jul 2026; none after the preprint; Guo–Gordon v3 of 16 Dec 2026 checked) |
| `au:"Fedor Nazarov"` / `au:"F. Nazarov"`, newest first | arXiv API | 84 / 20 (only later paper: 21 Oct 2026, unrelated) |
| `au:Czemerinski OR au:Mikheyenko OR au:Tannas` | arXiv API | 4 (the preprint; arXiv:2611.14843; an engineering preprint; a namesake's 2020 paper) |
| `doi:10.1016/j.jde.2020.04.026` | OpenAlex | 1 (W3018416366, cited by 11) |
| title words of the preprint | OpenAlex works search | 1160 (top hit GMN; nothing else relevant) |
| `W7171439140` | OpenAlex | type preprint, cited by 0; references GHH and GMN only |
| `cites:W7171439140` | OpenAlex | 0 (re-checked at 21:06 PT) |
| `cites:W3018416366` | OpenAlex | 11 (incl. the preprint; the three other 2026 citers read in full text) |
| author records A5143702315 / A5143700482 / A5143681678 / A5014144360 | OpenAlex | 2 / 1 / 1 / 6 works (the last merges namesakes) |
| title of the preprint (bibliographic query) | Crossref | top 10: GMN and unrelated items; no journal version |
| `query.author=Czemerinski` | Crossref | 6 (1 by the first author, the 2026 mathematical-physics paper; 5 by a namesake) |
| GMN DOI | Crossref | is-referenced-by 5 |
| `search_string=2607.22306` | zbMATH Open API | timeout (40 s) |
| `search_string=Czemerinski` | zbMATH Open API | 3 (incl. preprint record 903113627) |
| `ti:Gelfand-type problem for turbulent jets` | zbMATH Open API | 502 (server error) |
| preprint record and its citations | second citation-graph index | 429 (rate-limited) |
| citations of GMN | second citation-graph index | 10 (incl. the preprint; none later than it) |
| GMN, preprint, Czemerinski, Tannas, `2607.22306` in the TeX of arXiv:2603.03161, 2603.26038, 2606.07307v3 | arXiv sources, grep | GMN cited in passing only; no mention of the preprint or the N177 bound |
| Kent State REU page | direct fetch | 2026 students and advisors listed; preprint not under "REU Publications" |
| YMC 2026 abstract book | direct fetch | talk 2.6 (ID 13), mentors Nazarov and Gordon |
| preprint title | web search | 5 (arXiv abs, pdf, html; YMC abstract book; machine-written summary) |
| "arXiv 2607.22306" | web search | 5 (arXiv abs, html; July 2026 listing; two aggregator pages) |
| authors + Kent State REU + Gelfand problem | web search | 5 (arXiv; YMC abstract book; three public posts by the first author) |
| statements by Gordon or Nazarov on the result | web search | 5 (YMC abstract book; arXiv pages of GMN and the preprint) |
| the question, aimed at the main research-mathematics Q&A site | web search | 5 (arXiv pages; machine-written summary; no Q&A thread) |

## 6. Links (HTTP status on Dec 20, 2026; titles and authors checked against each page or record)
- https://arxiv.org/abs/2607.22306: 200 at 21:06 PT. Title "Gelfand-type problem for turbulent jets: sharp $L^\infty$ bound on extremal solutions"; authors Alex Czemerinski, Alexander Mikheyenko, Noah Tannas, Philip Yao; [v1] 24 Jul 2026; comments "13 pages"; math.AP, math.CA; MSC 35J25, 35J60, 35J61, 35B40, 35B30, 80A25.
- https://arxiv.org/abs/2607.22306v1: 200. https://arxiv.org/abs/2607.22306v2: 404 (no v2).
- https://arxiv.org/pdf/2607.22306: 200 (13 pages).
- https://arxiv.org/e-print/2607.22306: 200 (one TeX file, 521 lines).
- https://arxiv.org/html/2607.22306v1: 200.
- https://doi.org/10.48550/arXiv.2607.22306: 200.
- https://export.arxiv.org/api/query?id_list=2607.22306,1905.11504: 200.
- https://arxiv.org/abs/1905.11504: 200 (v1 only; journal reference J. Differential Equations 269 (2020), 5959–5996; DOI 10.1016/j.jde.2020.04.026). https://arxiv.org/e-print/1905.11504: 200.
- https://api.openalex.org/works/W7171439140: 200 (type preprint, cited-by count 0). https://api.openalex.org/works?filter=cites:W7171439140: 200 (0 results). https://api.openalex.org/works?filter=cites:W3018416366: 200 (11 results).
- https://api.openalex.org/authors/A5143702315, …/A5143700482, …/A5143681678, …/A5014144360: 200 each.
- https://api.zbmath.org/v1/document/_search?search_string=Czemerinski: 200 (record 903113627: same title and authors; source "Preprint, arXiv:2607.22306 [math.AP] (2026)").
- https://www.kent.edu/math/research-experiences-undergraduates: 200 (REU 2026 students and advisors).
- https://ymc.osu.edu/sites/default/files/2026-07/2026-07-27%20YMC%202026%20Abstract%20Book.pdf: 200 (abstract book dated August 4, 2026; talk 2.6).
- https://arxiv.org/abs/2606.07307: 200 (Guo–Gordon; v1 5 Jun, v2 29 Jun, v3 16 Dec 2026). https://arxiv.org/e-print/2606.07307, https://arxiv.org/e-print/2603.26038, https://arxiv.org/e-print/2603.03161: 200 each.
- https://arxiv.org/list/math/2026-07?show=100&skip=4200: 200 (July 2026 listing containing the preprint).
- The public posts and the automatically generated summary page are not linked here, because their addresses name commercial sites; the summary page returned 429 to scripted access.
