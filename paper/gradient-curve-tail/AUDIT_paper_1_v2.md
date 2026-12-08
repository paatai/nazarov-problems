# Paper audit 1 (version 2): gradient-curve-tail (N064)

- **Paper:** "Tails of the length of the gradient curve to the sink for the Gaussian entire function potential",
  `paper/gradient-curve-tail/main.tex` / `main.pdf`, **version 2** (23 pp.), commit 59151efa.
- **md5 checked at the start:** `main.tex` 1d483bff8094f3feb099d357083e4177 (matches), `main.pdf`
  d0a00d64b1ba448952f8fa2ae79f399d (matches).
- **Independence:** independent of paper audit 2 v2 (not read; `AUDIT_paper_2_v2.md` and `code_audit2_v2/` not opened).
- **Scratch files:** `code_audit1_v2/` (`indep_check.py` and `indep_check.txt`, an independent numerical check; `rerun_log.txt`,
  `sim_flow_small.txt`, `check_grid_small.txt`, the reruns of `code/`).
- **Status:** COMPLETE

## Verdict: PASS WITH FIXES

Theorem D, Λ(R) ≤ 26R^{3/2}(log R)^{1/4} for R ≥ 5·10¹¹, is correct, and so is all of Section 6. I checked every
statement and proof line by line and re-derived every numerical constant. The flagged items:

- **Lemma 6.8** combines the osculating-circle identity (Lemma 6.7) consistently with the constants of the construction.
  Every input (κ̄′, ε₂, v, Ω̄, |J| ≥ 2.2, the window σ_c = 2g = s_a) comes from Lemmas 6.3–6.6 for the same parameters,
  and the bound |Ξ| ≤ 0.0593v ≤ 0.06v follows.
- **Remark 6.12's bound 0.52 is rigorous** (I get 0.5142), so no weakening to 1.79 is needed.
- **Lemmas 6.4, 6.5(c) and 6.9** re-derive correctly.
- **Section 8.** The α ≤ 1 argument is correct. The reduction to a length estimate and the R^{3/2} heuristic are both
  explicitly labelled as unproved.
- **Corollary 1.1** holds for R ≥ 2 (8.11·10¹⁸ ≤ C₀ = 10¹⁹).

The rest of the audit also passes:

- consistency with version 1 (labels, renumbering, abstract, introduction, credits to NSV §9.2, open problems, no
  overclaiming);
- the bibliography (byte-identical to version 1);
- the author line, acknowledgment and writing rule;
- compilation (four passes, zero warnings, 23 pages, identical to the committed PDF up to the dates and /ID);
- the reruns of `code/` (`check_spiral.py` and `check_constants.py` byte-identical; reduced simulations consistent).

There is **one required fix**: a one-word error in the informal gloss after (T1)–(T3), which says that X points *into*
the strip, contradicting (T2) and the rest of the paper. Six optional suggestions concern wording only.

## Required fixes

1. **§6.1, the sentence right after (T1)–(T3)** (main.tex line 596; PDF p. 12, last paragraph).
   - Old: `So $S$ is a curved strip of width $2\omega$ along $p$, the field $X$ points into $S$ across its long sides, and it drifts along $S$ at a speed between $\frac v2$ and $2v$.`
   - New: `So $S$ is a curved strip of width $2\omega$ along $p$, the field $X$ points out of $S$ across its long sides, and it drifts along $S$ at a speed between $\frac v2$ and $2v$.`
   - Reason:
     - (T2) says ⟨X(Ψ(s,±ω)), ±n(s)⟩ > 0, that is, X points away from the arm on the long sides y = ±ω.
     - This is the outward push from the crest that the paper verifies: ⟨−∇U_F, ±n₀⟩ ≥ 0.998 at y = ±½ in Lemma 6.8,
       ≥ 0.99 in Theorem 6.10. It is also what NSV §9 has ("the gradient field −∇U is directed outside the domain D on
       the boundary arcs"), and what the proof of Lemma 6.1 uses: d/dτ(±y) = −⟨X, ±n⟩ < 0 for the *backward* curves, so
       they cannot leave through the long sides.
     - With "into", the gloss would describe a stable strip, and the exponentially small area bound would make no
       sense.
     - My independent quadrature of the model at L = 10¹² gives ⟨X, n₀⟩ = +0.99999 at y = +½ and −1.00000 at y = −½
       (`code_audit1_v2/indep_check.txt`).

## Optional suggestions

1. **§1.3, last sentence of the paragraph on Theorem D** (line 174).
   - Old: `The value of $v$ balances the cost $6L/v$ of the flux argument against the cost $vgL^2/\pi$ of the pinning.`
   - Suggested: `The value of $v$ makes the cost $6L/v$ of the flux argument and the cost $vgL^2/\pi$ of the pinning of the same order $\sqrt g\,L^{3/2}$.`
   - Reason: at v = (gL)^{−1/2} the two costs are 6√g L^{3/2} and √g L^{3/2}/π. Their ratio is 6π ≈ 18.8, so they are of
     the same order but not equal. I do not suggest changing v, because vρ_out = π^{−1/2} enters the weights e^{0.36x}
     of Lemmas 6.5 and 6.9.
2. **Proof of Corollary 1.1, last sentence** (line 137).
   - Old: `the ratio is at least $C^{-1}\exp\big(cR^{8/5}-26R^{3/2}(\log R)^{1/4}\big)$ for $R\ge R_1$.`
   - Suggested: `..., with the constants $c,C$ of \eqref{eq:nsv-distance}, the ratio is at least ...`
   - Reason: two lines earlier, C is the constant 1.5·10⁶ of Theorem A.
3. **Lemma 6.7** (line 814): "which is positive and at least 500 by Lemma 6.4(b) and (C2)". The sign of κ appears only
   in the *proof* of Lemma 6.4(b), where κ = −(θ²+2)/(b(θ²+1)^{3/2}). Suggested: "by Lemma 6.4(b) and its proof, and (C2)".
4. **Lemma 6.9, terms with k > K₀** (line 889): "$w_m\ge\frac32g-\frac32\ge14$". Condition (C1) gives only 13.5. The
   value 14 holds because g ≥ 10.513 for L ≥ 10¹² (table of Lemma 6.3). Only w_m ≥ 2 is used, for 𝖳(w+1) ≤ ½𝖳(w), so
   "≥ 13" would follow from (C1) directly.
5. **Remark 6.12** (line 970): "Numerical experiments and the limit of a straight crest indicate that ...". The
   experiments are not in `code/`. Suggested: "The limit of a straight crest, and numerical experiments not reported
   here, suggest that ...". The claim is already marked as unproved, so this is cosmetic.
6. **Remark 6.13** (line 974): "about 2.23 and 0.99". The argument gives 2(1+κ̄/2)/0.9 ≤ 2.2245 and 1 − κ̄/2 ≥ 0.999,
   so "at most 2.23 and at least 0.99" would be more precise.

## 1. New and changed mathematics

I read all of Section 6 line by line. Every constant was recomputed by hand, and the delicate ones also numerically in my
own code (`code_audit1_v2/indep_check.py`, 45-digit arithmetic, written without reusing `check_spiral.py`).

### 1.1 Statements

Theorem D (lines 120–126):

- P{ℓ_z > R} ≥ exp(−26R^{3/2}(log R)^{1/4}) for R ≥ 5·10¹¹.
- limsup Λ(R)/(R^{3/2}(log R)^{1/4}) ≤ 4(6+1/π) = 25.273 < 25.28.

Both follow from the proof in §6.8 (see 1.12). The statements in the abstract and in §1.3 match.

### 1.2 Tentacle lemma (Lemma 6.1) and Proposition 6.2

- **Coordinates.**
  - The Jacobian of Ψ is 1 − κy ∈ [½, 3/2], because κ₀ω ≤ ½.
  - The injectivity of Ψ on a neighbourhood N of 𝒬 follows by the standard compactness argument.
  - (6.1) is correct: ṡ = ε⟨X,t⟩/(1−κy) and ẏ = ε⟨X,n⟩.
  - (T3) gives v/3 ≤ εṡ ≤ 4v, and |Ż| ≥ (1−κy)|ṡ| ≥ ½|ṡ|.
- **Backward curves cross the strip.**
  - τ* ≤ 3(s_b−s_a)/v.
  - The curve is defined beyond τ*, because S is compact and free of zeros.
  - The case analysis at y = ±ω uses (T2) with the correct sign for the backward flow.
  - The conclusion s = s_a at τ* is correct.
- **Parametrisation.**
  - Π(𝒦) = 𝒯, Π is injective (s decreases strictly), and 𝒦 is closed (by continuous dependence).
  - |det DΠ| = e^{−2τ}|det(n(s_b), X(q_x))| = e^{−2τ}⟨X(q_x), t(s_b)⟩: Liouville's formula with div X = 2, and
    det(n, X) = ⟨X, t⟩ because n = it.
- **Area.** For each x, the τ-section of 𝒦_a has length at least 1/(4v), and e^{−2τ} ≥ e^{−6(s_b−s_a)/v} on it, which
  gives 2ω·(1/4v)·(v/2) = ω/4.
- **Length.** τ < τ_z, because Σ_{s_b} contains no zero, and the length is at least ½(s_b−s_a−1).
- **Proposition 6.2.** The Borel set A, Tonelli's theorem and the covariance (2.2) are used exactly as for the
  measurability in version 1 (Lemma 2.1(b)). With ω = ½ the constant is 1/(8πr²), as used in §6.8.

### 1.3 Construction and Lemma 6.3

- **Phase identity.** ψ′ = Im(p̄p′): with ψ = (b²/3)(θ³−θ_out³), ψ′ = b²θ²θ′(s), and Im(p̄p′) = θ′ Im(bθe^{−iθ}·b(1+iθ)e^{iθ})
  = b²θ²θ′.
- **Other identities.** ϑ′ = (z−p) t̄ follows. The coherent-state identities (6.2) are correct.
- **Pinning event.** 𝒠 is closed in H.
- **Lemma 6.3.** Each monotonicity claim in the proof is correct, including the logarithmic derivative for (C10):
  1/(4x) + ½ + 2.002 + 1/x − 9 + 5.04/√x < 0 for x ≥ 27.6.
- **Table.** The values at L = 10¹² agree with the rerun of `check_spiral.py` (byte-identical output) and with my own
  values g = 10.513, ρ_in = 1000, ρ_out = 1.8293·10⁶ and v = 3.0842·10⁻⁷.

### 1.4 Lemma 6.4 (re-derived)

- **(a)** Integrating bu ≤ b√(1+u²) ≤ b(u + 1/(2u)) gives both bounds, since 1/(2b) = π/g.
  - L − π√L/g ≤ L_arm ≤ L.
  - For the last claim, v(s₀−s) ≤ (vπ/g)(ρ²−ρ₀²) + ε₁, and (vπ/g)(ρ+ρ₀) ≤ 2vπρ_out/g = 2√π/g, because vρ_out = π^{−1/2}.
- **(b)** The formulas hold: κ = −(θ²+2)/(b(θ²+1)^{3/2}) and κ′ = −θ(θ²+4)/(b²(θ²+1)³). I re-derived both by
  differentiating with θ′(s) = −1/(b√(1+θ²)).
  - The polynomial identity (θ²+1)⁵ − (θ²+2)²θ⁶ = θ⁸ + 6θ⁶ + 10θ⁴ + 5θ² + 1 is correct.
  - So are κ̄ = (1+θ_in^{−2})/ρ_in and κ̄′ = b(1+4θ_in^{−2})/ρ_in³.
- **(c)** The three cases hold:
  - For π < Δ < 2π, minimising b²(2π−δ)² + 4ρρ′δ²/π² gives g²/(1 + g²/(16ρρ′)).
  - For Δ ≤ π, (2/π)√0.85·2/1.005 = 1.170 ≥ 1.
  - g − g₁ = g³/(32ρ_in²) ≤ ½ by (C5).
- **(d)**
  - For |z| ≥ 2R: the number of crossings is at most 2R/g + 7/6, and each crossing has length at most
    2·(π/3)(R/|z|)·1.005·1.5|z| = 3.16R. In total 6.4R²/g + 3.75R ≤ 30R(R/g+1).
  - For |z| < 2R: the measure is at most 9πR²/g + R, using (b/2)log(3R/ρ_in) ≤ 0.072R by (C5).
- **(e)** κ̄σ_c ≤ √(3ε₂) ≤ 0.18, and ⟨Ψ(s₂,y₂)−Ψ(s₁,y₁), t(s₁)⟩ = ∫cos α − y₂ sin α(σ) ≥ σ cos 0.18 − κ̄σ/2 > 0. The
  other two cases (|s₁−s₂| ≥ σ_c by (c), and s₁ = s₂) are correct.

### 1.5 Lemma 6.5 (part (c) re-derived)

- **(a)**
  - The formula for Θ follows from z − p(s₀+σ) = iyt₀ − t₀∫₀^σ e^{iα}.
  - The bound |Θ − iyσ + σ²/2| ≤ κ̄(|y|σ²/2 + |σ|³/6) is correct.
  - So is Re Θ ≤ −½(1−ε₂)σ², using (∫cos α)² ≥ (1 − κ̄²σ_c²/3)σ² and 2|y||∫sin α| ≤ κ̄σ²/2.
- **(b)** Correct, with |e^Θ| = e^{−d²/2+y²/2} and Lemma 6.4(a).
- **(c)** Checked step by step:
  - e^{ε₁+√π/g+1/8} ≤ e^{0.01+0.1773+0.125} = 1.367;
  - M(d₀) ≤ 60d₀;
  - M′(d₀+w) = 60(d₀+w)/g + 30 ≤ 90 + 6w ≤ 90(1+w);
  - ν′ ≤ 0.36 − 9 ≤ −8;
  - ∫₀^∞(1+w)²e^{−8w}dw = 0.16016;
  - 90·2.75·0.16016 = 39.64 ≤ 39.9;
  - 2·1.367 = 2.734;
  - the δ-step (2δ/g − 8δ ≤ 0);
  - 165 + 2.734/g² ≤ 170.
  - The layer-cake step is valid because Υ₁ decreases on [d₀, ∞) and d(s) ≥ d₀ on the far set.

### 1.6 Lemma 6.6

- ∫(σ²/4 + |σ|³/6)e^{0.01|σ|−0.495σ²}dσ = 1.3397 ≤ 1.4.
- 1.4κ̄ + Ω + ε₀ ≤ 0.0028 + 0.0005 + 10⁻⁴⁰.
- |√(2π)e^{(iy−v)²/2}| ∈ [2.2121, 2.5068], hence |J| ∈ [2.2087, 2.5102] ⊂ [2.20, 2.511].
- e^{−1/8}·2.20 = 1.9415 ≥ 1.94.

### 1.7 Lemma 6.7 (exact identity)

- I re-derived the integration by parts.
- ∫e^{−vs+ϑ} conj(p−c*) ds = conj(z−c*)F^♭ + F^♯ by (6.5).
- The real and imaginary parts give −(R*+y)a = R*(v + Re Ξ) and (R*+y)c + y(2R*+y) = R* Im Ξ. Both displayed formulas
  follow, with the correct sign of the normal term.

### 1.8 Lemma 6.8 (flagged: consistency of the combination)

- **χ on the osculating circle.** χ vanishes identically on the osculating circle.
- **Near bound.** With δ(σ) = p(s₀+σ) − p*(σ), |δ′| ≤ κ̄′σ²/2 and |δ| ≤ κ̄′|σ|³/6. Hence
  |χ| ≤ κ̄′(σ²/4 + (½ + (2+κ̄/2)/6)|σ|³) ≤ κ̄′(0.834|σ|³ + σ²/4), since ½ + 2.001/6 = 0.8335.
- **Global bound.** |χ| ≤ (1 + 1/(4R*)) + (2 + 1/(2R*))d ≤ 2.001(1+d), since R* ≥ 500.
- **Near integral.** It equals 4.1152 ≤ 4.12.
- **Far part and endpoints.** The far part and the boundary term Y give exactly the two terms of Ω, because the endpoints 0
  and L_arm are in the far set when s₀ ∈ [2g, L_arm−2g].
- **Consistency.** The identity is exact and contains no constants. All inputs (κ̄′ from Lemma 6.4(b), ε₂ and v from
  (C3)–(C4), Ω ≤ Ω̄ from Lemma 6.5(c), |J| ≥ 2.2 from Lemma 6.6, σ_c = 2g = s_a) belong to the one construction of §6.2
  and are covered by Lemma 6.3. There is no mismatch of parameters.
- **Bound on Ξ.** |Ξ| ≤ (4.12/51.2 + 1/20)v/2.2 = 0.05930v ≤ 0.06v.
- **Tangential component.** R*/(R*+y) ∈ [0.999001, 1.001001], so the component lies in [0.93906v, 1.06107v] ⊂
  [0.939v, 1.062v].
- **Normal component.** At y = ±½ it is (R*±¼)/(R*±½) − 0.0006 ≥ 0.9989 ≥ 0.998.
- **Gradient.** |∇U_F| ≤ 1.062v + 1.0006 + 0.0007 ≤ 1.02.

### 1.9 Lemma 6.9 (re-derived)

- **Stirling bounds (6.6).**
  - For τ ≤ 1, the derivative of φ(τ²) − 2(1−τ)² is −2(1−τ)²/τ.
  - For τ ≥ 1, φ(τ²) − (τ−1)² = 2(τ−1−log τ).
  - The identity for e_k^♯ and |k−r²|/r ≤ 2|u_k| + u_k² are correct.
- **Terms with k ≤ K₀.**
  - (vπ/g)(√k + r) ≤ (2√π/g)(1 + 0.5·10⁻⁴) = 0.3545 ≤ 0.36.
  - 𝖦 has its maximum 3.635006 ≤ 3.6351 at x = 1.24920, and 𝖦(1) = 3.4774.
  - Counting the w_m: at most four in (−2,2), and for j ≥ 2 at most one in [j,j+1) and one in (−j−1,−j], with
    𝖦̃ ≤ sup_{x≥j−1}𝖦.
  - The sums are 27.934 ≤ 28 and 76.579 ≤ 77, and 28(2r+1) + 154 ≤ 60(r+4).
- **Terms with k > K₀.**
  - u_k > 3g/2 − ½, D(r) ≤ 0.36u_k, |c_k| ≤ L, and |δ_k| ≤ 3L + 2u_k.
  - 2m + 1 ≤ L + 2w_m.
  - 𝖳(w+1)/𝖳(w) ≤ (5/4)²e^{−4.64}(1+o(1)) = 0.015.
  - 2𝖳(3g/2 − 3/2) ≤ S̄₂.
  - On "≥ 14", see optional suggestion 4.
- **Conclusion.** D(r) ≥ vs₀ − ε₁ − (√π/g)(1 + 1/(4ρ_out)) ≥ vs₀ − 0.1873, and e^{0.188} = 1.207 ≤ 1.22.

### 1.10 Theorem 6.10

- 1.22ε_h ≤ 1.22·v/20 ≤ 6.1·10⁻⁴.
- The perturbation is at most 1.02·1.22ε_h/(1.94 − 0.00061) = 0.6417ε_h ≤ 0.033v.
- The tangential component lies in [0.906v, 1.095v] ⊂ [0.9v, 1.1v], and the normal component is at least
  0.998 − 0.033v ≥ 0.99.
- (T1)–(T3) hold with κ₀ = κ̄ and ω = ½, and S ⊂ D(0, ρ_out + ½).

### 1.11 Lemma 6.11

- **Sum of |c_k|².** The Tonelli exchange is valid, and |e^{−|p|²/2−|p′|²/2+p̄p′}| = e^{−|p−p′|²/2}.
  √(2π/0.99) = 2.5193, and 2.5193 + 0.0005 ≤ 2.53.
- **Pinning bound.** The density bound gives ε²e^{−(|c|+ε)²}.
- **Tail constant.** c_t ≤ 1.06e^{−1}(π²/6 − 1) = 0.2515.
- **Depth sum.** Σ(ρ_out² − k) ≤ (ρ_out²+1)²/2, and (vπ/g)ρ_out⁴ = √g L^{3/2}/π.
- **Count of pinned coefficients.** (K₀+1)·4 log L ≤ 1.2745 gL log L, by (C13).
- **Maximal depth.** −D(√k) ≤ 3√π(1 + 3g/(4ρ_out)) = 5.3174 ≤ 5.32.
- **Total.** The terms add up to the displayed bound.

### 1.12 Proof of Theorem D

- r = ρ_out + 1, and log(8πr²) ≤ log(8.01gL) ≤ 2 log L. B(L) collects the terms correctly.
- With L = 2R + 2√R: 2(λ(L) − R) ≥ 2√R − π√L/g − 4g − 1, which is 1.115·10⁶ > 0 at R = 5·10¹¹ and increasing.
- **Exponent of L.** L^{3/2} ≤ (2R)^{3/2}(1 + 2.12·10⁻⁶).
- **Logarithm.** log L/log R ≤ 1.0257314, whose fourth root is 1.0063717 ≤ 1.0064.
- **Leading coefficient.** 4(6+1/π)·1.0064·(1 + 2.2·10⁻⁶) = 25.4350 ≤ 25.436.
- **Lower-order terms.** At L = 10¹² they are at most 1.9·10⁻⁵ times the first, below the stated 1.2·10⁻⁴.
- **Conclusion.** Λ(R) ≤ 25.44R^{3/2}(log R)^{1/4}, and the limsup is at most 4(6+1/π).

### 1.13 Remark 6.12 (flagged: the bound 0.52)

The new claim is that all components of ∇U_F(p(C)) are at most 0.52. It is rigorous.

- **Conditions.** The conditions on L₁(C) are C < σ_c, vC ≤ 0.01, κ̄C³ ≤ 0.06 and v < 0.3e^{−C²/2}.
- **Size of J.** ∫_{−C}^∞ e^{−vσ−σ²/2}dσ ∈ [1.24338, 2.50675], over C ≥ 1 and v ≤ 0.01, and |J| ≥ 1.2400 ≥ 1.23.
- **Boundary term.** Re(e^{ζ}/J) ≥ 0.3944 over the admissible ζ and J (|ζ| ≤ 0.01, |J − J^tr| ≤ 0.0034), which is at
  least 0.389.
- **Other terms of Ξ.** Their bound (4.12κ̄′ + Ω̄)/1.23 ≤ 0.107v follows from (C8)–(C9).
- **Tangential at y = 0.** At y = 0 the proof of Lemma 6.7 gives −∇U_F = (v + Ξ̄)t, since c = −Im Ξ.
- **The bound 0.52.** |v + Ξ| ≤ 1.107v + e^{0.02−C²/2}/1.23 ≤ 0.0111 + 0.5031 = 0.5142 ≤ 0.52. Here
  |e^{vC+Θ(−C)}| ≤ e^{0.02−C²/2}, C ≥ 1 and v ≤ 0.01.
- **Perturbation.** 1.22ε_h/1.229 ≤ 0.0496v ≤ 0.05v.
- **Conclusion.** The drift is at most 1.157v − 0.389e^{−C²/2} ≤ 1.22v − 0.389e^{−C²/2}, which is negative because
  1.22·0.3 = 0.366 < 0.389.

The claim about a smooth taper is explicitly unproved (optional suggestion 5). The remark is not used in the proof of
Theorem D.

### 1.14 Remark 6.13

The remark is marked "The following heuristic discussion is not used anywhere". The cost bookkeeping is correct: travel
time L/v costs 2L/v, the pinning costs vgL²/π, and the product does not depend on v. On "about 2.23 and 0.99", see
optional suggestion 6.

### 1.15 Section 8 (flagged: the α ≤ 1 argument and the heuristic)

**"Where the method stops."**
- U decreases at the rate v, down to −vL ≈ −(R/√log R)^{1/2}.
- The travel time is of order L/v.

**The α ≤ 1 argument.**
- For f ∈ 𝒠 and s ∈ [L_arm/2, s_b], |f^♭| ≤ (2.511 + 1.22ε_h)e^{−vs} ≤ 2.52e^{−vs}. So
  U_f ≤ 1.075 − ½√(L/g) < 1 − ⅓√(L/g).
- The arcs crossing this part of S have length at least ½(L_arm/2 − 2g) ≥ L/5.
- With ρ = L/(5β) and M = ⅓√(L/g) − 1, the side conditions log²ρ ≤ M ≤ ρ² and S ⊂ D(0, ρ⁴) hold.
- The hypothetical bound would give exp(−c′L^{1+α/2}g^{−α/2}). For α > 1 this is smaller than
  P{f ∈ 𝒠} ≥ exp(−(√g/π)L^{3/2}(1+o(1))), because L^{(α−1)/2}g^{−(α+1)/2} → ∞.
- The balancing δ = 1/(1+α) gives κ = (1+2α)/(1+α): 8/5 for α = 3/2 and 3/2 for α = 1.
- The paper states "We have not checked the details of such a reduction".

**"The expected order."**
- The paragraph is labelled ("the following argument is heuristic"). It names the two unproved steps: "We can prove
  neither the packing statement nor the large deviation bound for regions of large area".
- Its proved ingredients are correct:
  - P{T ≥ R²/(2M)} = e^{−R²/M} by Theorem B(a);
  - Lemma 4.1 (Cauchy–Schwarz) gives length less than R on the initial arc {U ≥ −M}, since U decreases along the curve;
  - min_M max(R²/M, RM) = R^{3/2}.

**"Open problems."** No overclaiming: "the order of decay of P{ℓ_z > R} remains open", and "What is missing is a
superlinear lower bound".

### 1.16 Corollary 1.1 (the window for R ≥ 2)

- **Lower bound.** It is Theorem A, unchanged from version 1. It is negative, hence trivially true, for small R.
- **Upper bound.**
  - Λ is nondecreasing.
  - 26R₁^{3/2}(log R₁)^{1/4}/(2^{3/2}(log 2)^{1/4}) = 8.1146·10¹⁸ ≤ 8.2·10¹⁸ ≤ C₀.
  - R^{3/2}(log R)^{1/4} increases on [2, ∞).
  - The restriction R ≥ 2 is needed because (log R)^{1/4} vanishes at R = 1.
- **Ratio statement.** It follows from the upper bound in (1.2) and Theorem D (see optional suggestion 2).
- **Consistency.** The window is the same in the abstract, Corollary 1.1 and §8.

### 1.17 Independent numerical check

At L = 10¹², I computed F^♭ and F^♯ by quadrature in the angle θ, without inverting the arclength, at three points of
the arm (near the outer end, the middle, and θ = 1.001θ_in near the inner end) and y ∈ {−½, 0, ½}:

- ⟨X, t₀⟩/v ∈ [0.99928, 1.00073], well inside Lemma 6.8's [0.939, 1.062];
- ⟨X, n₀⟩ ≈ 2y = ±1.000 at y = ±½.

This confirms the identity of Lemma 6.7, the sign conventions, and the outward push of required fix 1.

## 2. Consistency with version 1

- **Diff.** I diffed version 1's `main.tex` (commit 36e3c214) with version 2. Outside the new Section 6, the changes are:
  - the abstract (upper bound and its proof idea, the expected order);
  - §1: Theorem D, Corollary 1.1 (now the window for R ≥ 2 with C₀ = 10¹⁹), the paragraph after it, the novelty
    paragraph, the Theorem D paragraph of §1.3, and §1.4;
  - §2.3: Theorem 1.5 of NSV is now used only for the comparison in Corollary 1.1;
  - one clause in §7;
  - §8 ("Where the method stops", the α ≤ 1 argument, "The expected order", "Open problems").

  §§2–5 are otherwise unchanged. Version 1's upper bound Λ(R) ≤ CR^{8/5} now appears only as the trivial consequence of
  ℓ_z ≥ |z−a_z| (line 140 and the novelty paragraph). No stale statement remains.
- **Labels.**
  - All 42 labels of version 1 are present, with the same numbers, except sec:numerics (6 → 7) and sec:gap (7 → 8).
  - The 29 new labels all belong to §6.
  - All references resolve: there are no undefined or multiply defined references, and the text says "Section 7" where
    it means the numerics.
- **Abstract and introduction.** They agree with the body:
  - the window for R ≥ 2, with C = 26 for R ≥ 5·10¹¹;
  - the spiral "of length about 2R, with turns about 2√(log R) apart";
  - the §1.3 overview: |F^♭| ≈ √(2π)e^{−vs−y²}, curvature between about √π v and L^{−1/4}, κ̄′ of order
    (log L)^{1/2}L^{−3/4}, neighbouring turns L^{−2+o(1)}, about L√(log L) pinned coefficients, area e^{−6L/v}/8.
  - The one inaccuracy in §1.3 is "balances" (optional suggestion 1).
- **Credits to NSV §9.2.** They appear in the abstract ("A flux argument of Nazarov, Sodin and Volberg, extended to
  curved strips"), the novelty paragraph, the introduction of §6, and the paragraph after Lemma 6.1.
- **Open problems.** No overclaiming: the exact order stays open in the abstract, after Corollary 1.1 ("We do not know
  its order, and Question 12.2 remains open") and in §8.

## 3. Credits and novelty

- **NSV §9.2.** Checked against the arXiv v3 text (`data/pdf/P037.txt`, header "arXiv:math/0510654v3").
  - §9.2 is the lower bound for the distance to the sink.
  - Lemma 9.3 is the flux argument: the area beyond a radial segment, filled by curves crossing it.
  - Lemma 9.5 is the probability of the pinning of Taylor coefficients.
  - The paper's description of them (crest along |z| = R, drift about R^{δ−1}, flux and pinning) is accurate.
- **NSV §9.1** (lower bound for the basin diameter) also builds a long curve along a circular crest, at the much smaller
  cost e^{−CR(log R)^{3/2}}. I checked that this does not give a bound on Λ that would compete with Theorem D. Its curve
  "starts at the right boundary interval … and hits the point iR": it is long *upstream* of the point. A long
  *downstream* length at drift of order 1/R would need travel time of order R², which costs e^{−cR²} by Theorem B(a). So
  the paper is right not to rely on §9.1, and there is no conflict with Theorem D or with the R^{3/2} heuristic.
- **New ingredients.** The paper claims as new "the spiral crest, the model function built from coherent states along
  it, and the estimates that keep the crest under the pinning". This is fair. Superpositions of coherent states and an
  integration by parts around the osculating circle are standard tools, and the paper claims only their use here.
- **Literature search.** I searched for:
  - tails of the length of gradient curves to the sink;
  - long or winding gradient curves for the GEF potential;
  - flow lengths in gravitational allocation (Chatterjee–Peled–Peres–Romik; Holden–Peres–Zhai);
  - the NSV/NS surveys and lecture notes on NSV07.

  I found no bound on the tail of ℓ_z other than the trivial Λ(R) ≤ CR^{8/5}, and Question 12.2 is still listed as open.
  "Theorems A and D are new as far as we can tell" is justified.
- **Other credits.** Those for Theorems A–C, Proposition C, [Iva] and [Iva2] are unchanged from version 1 and still
  accurate.

## 4. Bibliography

- The `thebibliography` block is byte-identical to version 1, and version 2 adds no new keys.
- All new pointers use existing entries. I checked each against arXiv v3:
  - [NSV07, §9.2], [NSV07, Lemma 9.3] and [NSV07, Lemma 9.5];
  - [NSV07, §8.2], [NSV07, Proposition 8.2], [NSV07, Theorem 4.3] (stated in §8 with the correct hypotheses) and
    [NSV07, Theorem 1.5].
- [Iva2, §7] and estimate (M2) are carried over from version 1.
- §1.4's statement about arXiv versions still covers every numbered pointer.

## 5. Author line, acknowledgment, writing rule

- **Author line.** It is exactly "Curated by Paata Ivanisvili", in `\author{\NoCaseChange{...}}` and in the PDF Author
  field.
- **Acknowledgment.** main.tex line 1039, the last line before the bibliography, is the only mention of software tools
  in the paper. No other tool or product names occur in the text, the metadata (Creator and Producer are empty) or the
  code references.
- **No company names, e-mail addresses or personal URLs.**
- **Writing rule.** The new text follows the writing rule: definitions before use, proofs separated from heuristics,
  and unproved claims marked as such (Remarks 6.12–6.13, §8). The single wording error is required fix 1.

## 6. Compilation and code

- **Compilation.**
  - Fresh copy in `/tmp/a1v2/build`, four LaTeX passes.
  - Clean log: zero warnings of any kind (undefined or multiply defined references, overfull or underfull boxes, LaTeX
    warnings).
  - 23 pages, letter size, and the same file size as the committed PDF (609580 bytes).
  - Byte comparison with the committed `main.pdf`: 68 differing bytes, all in /CreationDate, /ModDate and /ID.
  - Metadata: the Title is the paper title, the Author is "Curated by Paata Ivanisvili", and Creator and Producer are
    empty.
  - Version 1 also rebuilt (13 pp.), for the diff.
- **Code reruns** (fresh copy in `/tmp/a1v2/code`, 2 threads, nice 10, `timeout 600`; log in
  `code_audit1_v2/rerun_log.txt`):
  - `check_spiral.py` (new): output byte-identical to `code/check_spiral.txt` (md5 d09de63d90b658fe9cae70887e9e658b),
    23 s. It covers the table of Lemma 6.3, the grid of 6721 values of L up to 10³⁰⁰, the integrals, the constants of
    §6.8 (maximum ratio 25.435 at R = 5·10¹¹) and 8.2·10¹⁸.
  - `check_constants.py`: byte-identical (md5 a81b5d1ed08a588305664a84785ce0b1).
  - `sim_flow.py`, reduced to 2·10⁵ curves and 2·10⁵ Palm samples (the committed run used 8·10⁶; 45 s). Consistent with
    §7 and Table 1:
    - mean τ₀ = 0.5008 ± 0.0011, KS p = 0.76;
    - mean ℓ₀ = 0.7863 ± 0.0008 against π/4 = 0.7854;
    - P{ℓ₀ > 1} = 0.269, P{ℓ₀ > 1.5} = 0.0390, P{ℓ₀ > 2} = 3.2·10⁻³;
    - e^{2K}P_Palm{Dep > K} = 3.2–5.4 for 1 ≤ K ≤ 5;
    - all independence tests pass, and the U(0) control fails as it should.
  - `check_grid.py`, reduced to 10⁵ samples (committed run 10⁶; 93 s). The coarse radius is larger in 0.178% of the
    samples (committed 0.188%), the mean depth shift is −0.353 (committed −0.352), and the depth tails agree with the
    fine grid.
- **Independent check:** `code_audit1_v2/indep_check.py`, 4 s (see 1.17).

## Confirmation round (version 2, revision 1)

- **Revision checked:** version 2, revision 1, commit 9242c6e2.
- **md5 checked** (working tree and commit agree): `main.tex` e20ec8df9d1dafe4cf089f5d8d2c8849 (matches), `main.pdf`
  dca6fb2e08963f6475e011c4b2317c2c (matches), 23 pp.
- **Read:** the section "Version 2, revision 1" of `REVISIONS.md`, the diff 59151efa → 9242c6e2 of `main.tex`, and the
  diffs of the three changed scripts and of `code/check_spiral.txt`. The other audit was not read beyond what
  `REVISIONS.md` quotes. `REVISIONS.md` cites this report with md5 35afdc14a13dec6617ff36ca70c7991e, which is the version-2
  report as I left it.

### Verdict: PASS

The required fix and all five adopted suggestions of this audit are applied correctly. The other changes are correct and
introduce no error or overclaim: the merged wording at line 974, the remark at line 970, and the three code changes. The
build and the reruns are clean.

### 1. Required fix and adopted suggestions

A word-level comparison of old and new `main.tex` finds 13 changed fragments in exactly seven lines (137, 174, 596, 814,
889, 970, 974). They are exactly the texts quoted in `REVISIONS.md`, and nothing else changed (1078 lines before and
after).

- **Line 596 (required fix 1).**
  - "points into $S$" is now "points out of $S$".
  - The added parenthetical, "(so that backward gradient curves cannot leave $S$ there)", is correct. It is exactly how
    (T2) enters the proof of Lemma 6.1: d/dτ(±y) = −⟨X, ±n⟩ < 0 at y = ±ω for the backward curves.
  - The sentence renders correctly on PDF p. 12.
  - The Lemma 6.1 row of `STATUS.md` now reads "(T2) X points out of S across the long sides", and "points into S" no
    longer occurs there.
- **Line 174 (suggestion 1).** My text, verbatim. It is correct: the two costs are 6√g L^{3/2} and √g L^{3/2}/π.
- **Line 137 (suggestion 2).** My text, verbatim.
- **Line 814 (suggestion 3).** My text, verbatim. The clause lies inside the statement of Lemma 6.7, but only its
  justification changed; the mathematical statement is the same.
- **Line 889 (suggestion 4).** "≥ 13" follows from (C1): (3/2)·10 − 3/2 = 13.5. The proof uses only w_m ≥ 2.
- **Line 970, second change (suggestion 5).** My text, verbatim. The claim stays marked as unproved.

### 2. Other changes

- **Line 970, "choose $L_1(C)\ge10^{12}$".** This is correct and makes an implicit assumption explicit: the remark uses
  Lemmas 6.5–6.9 and (C1)–(C13), which assume L ≥ 10¹². The claim of the remark is unchanged.
- **Line 974, merged wording "at most $2.23$ and at least $0.999$".** It is correct. With the bounds of Theorem 6.10,
  κ₀ = κ̄ and ω = ½, so κ₀ω ≤ 0.001 by (C2).
  - Exponent: ṡ ≥ 0.9v/1.001, so the crossing time is at most 1.1122(s_b − s_a)/v and the factor is 2·1.001/0.9 = 2.2244
    ≤ 2.23.
  - Length: |Ż| ≥ (1 − κ₀ω)|ṡ| ≥ 0.999|ṡ|.
- **Code.**
  - `sim_flow.py` and `check_grid.py`: the docstrings now say "Section 7", which is correct, since the numerics are §7 in
    version 2.
  - `check_spiral.py`, Part E: q = log L/log R is computed as before. The printed value is now rounded up to 9 decimals
    (1.025731378, an upper bound for q = 1.02573137718…), and the paper's constant is tested in code
    (q ≤ 1.025732: True).
  - The old literal "(<= 1.025731)" was indeed false, since q > 1.025731. My version-2 audit checked only the paper's
    constant 1.025732. The paper was and is correct:
    - log L − log R − log 2 = 1.414·10⁻⁶ ≤ 1.5·10⁻⁶;
    - (log R + log 2 + 1.5·10⁻⁶)/log R = 1.0257313804 ≤ 1.025732;
    - 1.025732^{1/4} = 1.0063718 ≤ 1.0064.
- **Names and addresses.** No tool or company name and no e-mail address was introduced.

### 3. Build, metadata and code reruns

- **Build.** Fresh copy in `/tmp/a1v2r1/build`, four LaTeX passes, all with exit status 0.
  - The final log has zero warnings: no undefined or multiply defined references, no overfull or underfull boxes, and no
    rerun request (`main.out` unchanged).
  - 23 pages, letter size, 609717 bytes.
  - Byte comparison with the committed `main.pdf`: 70 differing bytes in two clusters, /CreationDate and /ModDate, and
    /ID. Nothing else differs.
- **Metadata.** The Title is the paper title, the Author is "Curated by Paata Ivanisvili", and Creator and Producer are
  empty.
- **Author line and acknowledgment.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is unchanged. The
  acknowledgment (line 1039) is unchanged and is still the only mention of software tools.
- **Code reruns** (fresh copy in `/tmp/a1v2r1/code`, 2 threads, nice 10, `timeout 600`):
  - `check_spiral.py` (27 s): byte-identical to the committed `code/check_spiral.txt` (md5
    0e6c3cdcc603470080140c6b762ecfec). It differs from the version-2 output only in line 88.
  - `check_constants.py`: byte-identical (md5 a81b5d1ed08a588305664a84785ce0b1).
  - `sim_flow.py 200000 200000` and `check_grid.py 100000`: identical to my version-2 reruns except the timing lines, so
    the docstring edits changed nothing.
