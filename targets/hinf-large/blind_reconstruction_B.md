# Blind reconstruction B (level 1) — target hinf-large, claims E1–E4

STATUS (2026-12-08 10:40 UTC): COMPLETE (level 1). Verdicts: **E1 VALID**, proved with K = π√6 < 7.70 (better than the claimed
27.09 / 24.19); **E2 VALID**, proved with K′ = π√6/2 < 3.85 and c = 1/2 (better than the claimed 13.543); **E3 VALID** (every
C > π√6·β^{−2}); **E4 VALID**. My proof of E1–E3 takes a route different from the one sketched in the task file. An exact
identity derived from the Euler–Lagrange equation (Lemma L2) bounds the partial minimizers in L², uniformly in λ (stronger
than a weak-L² bound). So the paper's own functional (φ′ = arctan) and the plain norming function as test function suffice.

Reconstructor: blind reconstructor B, level 1 (statements only). Read: `targets/ROLES.md`, `targets/hinf-large/blind_statements_B.md`,
`NOTE.md` §§1–5 only, the final paper `paper/hinf-large/main.tex`. Not read: `constructor_A.md`, `constructor_B.md`, `code_A/`,
`code_B/`, NOTE §6, any audit file, `AUDIT.md`, `blind_reconstruction.md`, `blind_statements.md`. I could not compare with the
written proofs. The verdicts below therefore concern the **claims**, and they rest on the proofs written here.

## 0. Verdict table

| claim | verdict | key idea |
|---|---|---|
| E1 (exponent 2) | **VALID**. Proved with K = π√6 = 7.6953 (so also with 27.09 and 24.19) | (1) Lemma L2: for the partial minimizer g = f + k_λ(f), the real function R = \|g\| arctan\|g\| + λ\|k\|² has the same Fourier coefficients of order n ≥ 0 as f·conj(∇Φ(g)), because the Euler–Lagrange equation tested against zⁿ kills the cross term. Hence ‖R‖₂² + (∫R)² = 2‖P₊(f conj ∇Φ(g))‖₂² ≤ (π²/2)‖f‖₂² for every λ > 0. (2) This, together with the paper's I(g) ≤ ½‖f‖₂² and the pointwise inequality r² ≤ 2φ(r) + (4/π²)(r arctan r)², gives ‖g‖₂² ≤ 3‖f‖₂² (Cor. J′). (3) The paper's Lemma 4.5 with the plain norming function τ = ν_ψ then gives Bregman ≥ t²b²/(2(1+6ρ²)), with b² in place of the paper's b⁴. (4) Run the paper's scheme with amplitudes a_j/√6. |
| E2 (non-uniform) | **VALID**. Proved with K′ = π√6/2 = 3.8476 and c = 1/2 (so also with K′ = 13.543) | Same proof; E1 is E2 rescaled by β^{−2}. Countable J by the paper's Lemma 4.9. |
| E3 (disc algebra) | **VALID** for every C > π√6·β^{−2} | The paper's multi-scale proof of Theorem 5.1 (dilations D_{r_k}, weights w_k), with Lemma 4.8 replaced by Lemma K2. The factor (1−η)⁴ becomes (1−η)². |
| E4 (the real-part form is ≍ β^{−2}) | **VALID** | (N_β): ‖ψ_j‖_* = (2/n)^{1/2} max_{0≤x≤1}(\|cos α_j\| x + \|sin α_j\|(1−x²)) ≥ (2/n)^{1/2}·√3/2 ≥ β. Lower bound: Re⟨F,ψ_j⟩ = (2/n)^{1/2} x·u_j with x = (Re F̂(0), Re F̂(1)). The n equally spaced lines force \|x\| ≥ 1/(√2 sin(π/2n)), and ‖F‖_∞ ≥ ‖F‖₂ ≥ \|x\|. With E1: 0.675β^{−2} − 0.451 ≤ C_*^{Re}(β) ≤ π√6·β^{−2}. |

Not claimed and not shown: a lower bound of order β^{−2} for C_*(β) (the modulus form). For the E4 system the modulus form has
a solution of norm √2 (paper, Prop. 1.7(b)). So, with E1, 1.144 β^{−1} < C_*(β) ≤ C_*^{Re}(β) ≤ 7.70 β^{−2}.

---------------------------------------------------------------------------------------------------------------------

## 1. Setting, and the results of the paper that are used

Notation as in the paper: m = normalized arc length, ⟨u,v⟩ = ∫u v̄ dm, P₊ = Riesz projection, K̄ := \overline{H²_0} = L² ⊖ H²,
Φ(z) = φ(|z|) with φ(r) = r arctan r − ½log(1+r²) (φ′ = arctan), I(g) = ∫Φ(g) dm,
Ψ_λ(f) = min_{k∈K̄}(I(f+k) + (λ/2)‖k‖₂²), k_λ(f) the minimizer, and 𝓑(g′,g) = I(g′) − I(g) − Re⟨∇Φ(g), g′−g⟩.
**The paper's functional Φ is used unchanged.** The only parameter is the amplitude scale s (amplitudes a_j/s), which is
equivalent to using Φ_s(z) = s²Φ(z/s).

Results of `paper/hinf-large/main.tex` that are used. I re-checked each one line by line. Except where stated, none of them
uses ‖f‖₂ ≤ 1, so they hold for arbitrary f ∈ L² (resp. H²). The numbers follow the shared theorem counter of the paper.

* **Lemma 2.1(b)** (norming function): for ψ ∈ L² there is ν_ψ ∈ H^∞, ‖ν_ψ‖_∞ ≤ 1, ⟨ν_ψ,ψ⟩ = ‖ψ‖_*.
* **Lemma 2.2(b)**: under (B_ℝ), ‖Σ x_jψ_j‖₂ ≤ ‖x‖₂ for real x ∈ ℓ²(J), the series converging in any order.
* **(F1)** outer functions with prescribed modulus w ∈ (0,1], log w ∈ L¹ (used only in Remark 2.1); **(F2)** C·B_{H^∞} is convex,
  closed and bounded in L², hence weakly sequentially compact.
* **Lemma 3.1**: ∇Φ(z) = arctan(|z|) z/|z|, |∇Φ| < π/2, 0 ≤ Φ(z) ≤ |z|²/2, Hessian in [(1+|z|²)^{−1}, 1]. **Lemma 3.2(i)–(iii)**:
  I is convex and (π/2)-Lipschitz on L¹, its Gâteaux derivative is Re⟨∇Φ(g),h⟩, and 𝓑(g′,g) ≥ ½∫|g′−g|²/(1+|g|²+|g′|²) dm.
* **Lemma 4.2** (partial minimization): for f ∈ L² and λ > 0 the minimizer k = k_λ(f) ∈ K̄ exists and is unique. With g = f+k and
  G = ∇Φ(g): (a) G + λk ∈ H² (the Euler–Lagrange equation; its proof uses that K̄ is a *complex* subspace);
  (b) I(g) ≤ Ψ_λ(f) ≤ I(f) ≤ ½‖f‖₂²; (c) |G| < π/2 and ‖P₋G‖₂ = λ‖k‖₂ ≤ √λ‖f‖₂. Write F_λ := P₊G = G + λk.
* **Lemma 4.3** (splitting identity, f, f′ ∈ H²): Ψ_λ(f) − Ψ_λ(f′) = Re⟨F_λ, f−f′⟩ − 𝓑(g′,g) − (λ/2)‖k′−k‖₂².
* **Lemma 4.4** (sign maximization): let f_ε = Σ ε_j â_j ψ_j, let ε̄ maximize Ψ_λ(f_ε), f = f_ε̄ and f′_j = f − 2ε̄_jâ_jψ_j.
  Then 2â_jε̄_j Re⟨F_λ,ψ_j⟩ ≥ 𝓑(g′_j, g). (This follows from Lemma 4.3 alone; with Σâ_j² ≤ 1 we are in the paper's setting.)
* **Lemma 4.5** (test against H^∞): if g′ − g = −tψ + h with t ∈ ℝ and h ∈ K̄, V = (|g|²+|g′|²)^{1/2}, and τ ∈ H^∞∖{0}, then
  𝓑(g′,g) ≥ (t²/2)|⟨τ,ψ⟩|² / ∫|τ|²(1+V²) dm.
* The **limit λ → 0** in the proof of Theorem 4.1, **Lemma 4.9** (countable J), and the **proof of Theorem 5.1** (disc algebra,
  Steps 0–3, including the facts about D_r stated just before it).
* **Proposition 1.7(a),(b)** (the lower bound 1.144/β, and (B_ℝ) for the system of E4).

Not used: Lemmas 4.6 (outer test function), 4.7 (integral bounds) and 4.8 (key estimate with b⁴); §2–§3 below replace them.

---------------------------------------------------------------------------------------------------------------------

## 2. The new ingredient: an exact L² bound for the partial minimizers

**Lemma L2.** Let λ > 0, f ∈ L², k = k_λ(f), g = f + k, G = ∇Φ(g), and
  v := g·Ḡ = |g| arctan|g| ≥ 0,  R := v + λ|k|² ≥ 0.
Then R ∈ L² and
  ‖R‖₂² + (∫R dm)² = 2‖P₊(f Ḡ)‖₂².
Consequently, for every λ > 0,
  ∫v² dm + (∫v dm)² ≤ 2‖P₊(fḠ)‖₂² ≤ 2‖fḠ‖₂² ≤ (π²/2)‖f‖₂².            (L2)

*Proof.* (1) By Lemma 3.1, G = arctan(|g|) g/|g| (and G = 0 where g = 0), so gḠ = |g| arctan|g| is real and ≥ 0. Since λ > 0,
k ∈ L². Hence g ∈ L², v ≤ (π/2)|g| ∈ L², |k|² ∈ L¹, R ∈ L¹ and fḠ ∈ L².

(2) By Lemma 4.2(a), F_λ = G + λk ∈ H². Hence Ḡ = \overline{F_λ} − λk̄, and
  v = gḠ = fḠ + kḠ = fḠ + k\overline{F_λ} − λ|k|²,  that is,  R = fḠ + k\overline{F_λ}.

(3) For n ≥ 0, the n-th Fourier coefficient of k\overline{F_λ} ∈ L¹ is ∫ k \overline{F_λ} z̄ⁿ dm = ⟨k, zⁿF_λ⟩ = 0, because
zⁿF_λ ∈ H² and k ∈ K̄ = (H²)^⊥. (This is the Euler–Lagrange equation tested against the bounded analytic functions zⁿ;
Remark 2.1 treats a general bounded analytic test function.) Hence R̂(n) = (fḠ)^(n) for every n ≥ 0.

(4) R is real, so R̂(−n) = \overline{R̂(n)}. Since Σ_{n≥0}|R̂(n)|² = ‖P₊(fḠ)‖₂² < ∞, the Fourier coefficients of R lie in ℓ²(ℤ).
An L¹ function is determined by its Fourier coefficients, so R ∈ L², and by Parseval
  ‖R‖₂² = |R̂(0)|² + 2Σ_{n≥1}|R̂(n)|² = 2‖P₊(fḠ)‖₂² − |R̂(0)|²,  where R̂(0) = ∫R dm ∈ ℝ.

(5) 0 ≤ v ≤ R gives ∫v² ≤ ∫R² and 0 ≤ ∫v ≤ ∫R. Finally ‖P₊(fḠ)‖₂ ≤ ‖fḠ‖₂ ≤ (π/2)‖f‖₂, because |G| < π/2. ∎

Remarks on Lemma L2.
* The bound holds **exactly for each λ > 0** and does not depend on λ, so no limit interchange is involved.
* The proof uses only |G| ≤ π/2, the Euler–Lagrange equation and gḠ ≥ 0; analyticity of f is not needed. The same proof works for
  any radial convex Φ with bounded gradient, with v = |g|φ′(|g|) and π/2 replaced by sup φ′.
* It is consistent with the paper. Remark 9.2 shows that the information I(g) ≤ ½ *alone* cannot give an exponent below 4.
  Lemma L2 also uses the Euler–Lagrange equation, and it rules out the functions u = H·1_E of Remark 9.2 as minimizers
  (they have ∫(u arctan u)² ≈ (π²/4)H²ℓ ≥ 1/(4ℓ) → ∞). With Cor. J′ below, the hypothesis of the paper's Remark 9.3 holds with S = 6.

**Remark 2.1 (the same identity with a general bounded analytic test function; a second proof).** For every w ∈ H^∞,
  ∫ v w̄ dm + λ∫|k|² w̄ dm = ⟨f, G w⟩.                                     (★)
Proof: kw̄ = \overline{κ w} with κ := k̄ ∈ H²_0, so kw̄ ∈ K̄, and Lemma 4.2(a) gives ⟨G, kw̄⟩ = −λ⟨k, kw̄⟩ = −λ∫|k|²w. Then
∫vw̄ = ∫fḠw̄ + ∫kw̄Ḡ = ⟨f,Gw⟩ + \overline{⟨G,kw̄⟩} = ⟨f,Gw⟩ − λ∫|k|²w̄. For w = zⁿ, (★) is step (3) above.
Take real parts. For every w ∈ H^∞ with Re w ≥ 0 a.e. on 𝕋 (all terms are integrable, and λ∫|k|² Re w ≥ 0):
  ∫ v Re w dm ≤ Re⟨f, Gw⟩ ≤ (π/2)‖f‖₂‖w‖₂.                                  (★★)
(a) *Weak-L² tail bound* (the kind of bound announced in the task file). Let E = {|g| > t}, and let O_E be the outer function
with |O_E| = e^{−c} on E and 1 on 𝕋∖E (c > 0; by (F1) it exists, |O_E| ≤ 1 and O_E(0) = e^{−c m(E)}). Put w = 1 − O_E. Then
w ∈ H^∞, ‖w‖_∞ ≤ 2, Re w ≥ 1 − |O_E| ≥ (1 − e^{−c})1_E ≥ 0, and ‖w‖₂² = 2 − 2e^{−cm(E)} − (1 − e^{−2c})m(E) ≤ (2c − 1 + e^{−2c})m(E).
(★★) gives t arctan(t)(1 − e^{−c}) m(E) ≤ (π/2)‖f‖₂ ((2c−1+e^{−2c}) m(E))^{1/2}, that is,
  m{|g| > t} ≤ (π²/4)·(2c − 1 + e^{−2c})/(1 − e^{−c})² · ‖f‖₂² / (t arctan t)²,  uniformly in λ > 0.
The factor (2c−1+e^{−2c})/(1−e^{−c})² is ≥ 2 for every c > 0 and tends to 2 as c ↓ 0. (With x = e^{−c}, the difference
−2log x − 1 + x² − 2(1−x)² vanishes at x = 1 and has derivative −2(1−x)²/x ≤ 0.) In the limit the bound becomes Chebyshev's
inequality applied to (L2): m{v > t arctan t} ≤ (π²/2)‖f‖₂²/(t arctan t)².
(b) *L² bound from (★★)*. Take w = 1 − exp(−c(u + iũ)), where u ≥ 0 is bounded and ũ is its conjugate function (ũ(0) = 0). Then
Re w ≥ 1 − e^{−cu} ≥ 0 and ‖w‖₂² = 1 − 2e^{−c∫u} + ∫e^{−2cu} ≤ 2c²‖u‖₂² (by e^{−x} ≥ 1 − x and e^{−y} ≤ 1 − y + y²/2).
So ∫v(1 − e^{−cu})/c ≤ (π/√2)‖f‖₂‖u‖₂, and letting c ↓ 0 (monotone convergence) gives ∫vu ≤ (π/√2)‖f‖₂‖u‖₂.
With u = min(v, N) and N → ∞ this yields ‖v‖₂ ≤ (π/√2)‖f‖₂. This is (L2) without the term (∫v)², obtained using bounded
analytic outer test functions only.

**Lemma P (a pointwise inequality).** For every r ≥ 0,  r² ≤ 2φ(r) + (4/π²)(r arctan r)².
*Proof.* Let a = arctan r and F(r) = 2φ(r) + (4/π²)r²a² − r². Then F(0) = 0 and
F′(r) = 2[(a − r) + (4/π²) r a (a + r/(1+r²))] =: 2γ(r). It suffices to show γ(r) > 0 for r > 0. As a function of a (with r
fixed), the bracket is increasing for a > 0; this monotonicity is used in both cases.
(i) 0 < r ≤ 1.43. Put q = √(1+r²) ≤ 1.7450 < 1/(π/2 − 1) = 1.7519. We have a ≥ r/q: both sides vanish at 0, and the derivatives
satisfy 1/(1+r²) ≥ 1/(1+r²)^{3/2}. Hence, using r² = (q−1)(q+1),
γ(r) ≥ (r/q − r) + (4/π²)·r·(r/q)·(r/q + r/q²) = (r(q−1)/q)·[(4/π²)(1 + 1/q)² − 1] > 0, because 1 + 1/q > π/2.
(ii) r ≥ 1.43. Put δ = 1/r ≤ 0.6994. Then a = π/2 − arctan δ ≥ π/2 − δ > 0, so
γ(r) ≥ γ|_{a=π/2−δ} = π/2 − δ − (2/π)(1 + δ²/(1+δ²)) + (4/π²)δ³/(1+δ²) ≥ G(δ) := π/2 − δ − (2/π)(1 + δ²/(1+δ²)).
(Algebra: r/(1+r²) = δ/(1+δ²), and (π/2 − δ) + δ/(1+δ²) = π/2 − δ³/(1+δ²).) G is decreasing in δ, and G(1/1.43) = 0.0258 > 0. ∎
(`code_blindB/improved_bound.py` also encloses γ(r) ≥ 5·10⁻⁵ > 0 on [0.05, 50] by interval arithmetic, and checks the two
numbers 1.7450 < 1.7519 and G(1/1.43) = 0.02580.)

**Corollary J′.** In the setting of Lemma L2, ‖g‖₂² ≤ 3‖f‖₂² for every λ > 0.
*Proof.* By Lemma P with r = |g|, ∫|g|² ≤ 2∫Φ(g) + (4/π²)∫v² = 2I(g) + (4/π²)∫v². By Lemma 4.2(b), I(g) ≤ ½‖f‖₂², and by (L2),
∫v² ≤ (π²/2)‖f‖₂². Hence ‖g‖₂² ≤ ‖f‖₂² + 2‖f‖₂². ∎

**Remark 2.2 (a variant without I(g); not needed).** h(y) = y arctan²(√y) is convex on [0,∞): with x = √y, h′(y) = arctan²x +
x arctan x/(1+x²) =: p(x), and p′(x) = [(3+x²)arctan x + x]/(1+x²)² > 0. Since ∫h(|g|²) = ∫v² ≤ π²‖f‖₂²/2, Jensen's inequality
gives ‖g‖₂² ≤ h^{−1}(π²‖f‖₂²/2). This leads to the constant 12.846 (optimal scale s = 1.9066), or 12.854 at s = 2, instead of
π√6. It is an independent check, because it uses only (L2).

---------------------------------------------------------------------------------------------------------------------

## 3. The key estimate with b² (replaces the paper's Lemma 4.8)

**Lemma K2.** Let ρ > 0, λ > 0, f, ψ ∈ H², t ∈ ℝ and f′ = f − tψ, with ‖f‖₂ ≤ ρ, ‖f′‖₂ ≤ ρ and b = ‖ψ‖_* > 0. Let
g = f + k_λ(f) and g′ = f′ + k_λ(f′). Then
  𝓑(g′, g) ≥ t² b² / (2(1 + 6ρ²)).

*Proof.* g′ − g = −tψ + h with h = k_λ(f′) − k_λ(f) ∈ K̄. Take τ = ν_ψ (Lemma 2.1(b)): τ ∈ H^∞, |τ| ≤ 1 a.e., and ⟨τ,ψ⟩ = b ≠ 0.
By Corollary J′, applied to f and to f′, ∫|τ|²(1+V²) dm ≤ 1 + ‖g‖₂² + ‖g′‖₂² ≤ 1 + 6ρ². Lemma 4.5 gives the claim. ∎

No ‖ψ‖₂ ≤ 1, no outer cutoff and no smallness of λ is needed, and the test function is the plain norming function.

---------------------------------------------------------------------------------------------------------------------

## 4. Proofs of E2 and E1

**Theorem A (finite form).** Let n ≥ 1, let ψ_1,…,ψ_n ∈ H² satisfy (B_ℝ), let a_j ≥ 0 with Σa_j² ≤ 1, and let s ≥ 1. Then there
is F* ∈ H^∞ with ‖F*‖_∞ ≤ π/2 and
  |Re⟨F*, ψ_j⟩| ≥ a_j ‖ψ_j‖_*² / (s + 6/s)  for 1 ≤ j ≤ n.

*Proof.* Put â_j = a_j/s (so Σâ_j² ≤ 1/s² ≤ 1) and f_ε = Σ_j ε_j â_j ψ_j for ε ∈ {±1}ⁿ. By (B_ℝ), ‖f_ε‖₂ ≤ 1/s for every ε.
Fix λ > 0, and let ε̄, f = f_ε̄, f′_j = f − 2ε̄_jâ_jψ_j (this is f_ε for ε̄ with the j-th sign reversed), g, g′_j and
F_λ = P₊∇Φ(g) be as in Lemma 4.4. Let b_j = ‖ψ_j‖_*. If a_jb_j > 0, Lemma K2 applies with ρ = 1/s, ψ = ψ_j and t = 2ε̄_jâ_j
(note ‖f‖₂, ‖f′_j‖₂ ≤ 1/s); it gives 𝓑(g′_j, g) ≥ 2â_j²b_j²/(1 + 6/s²). Together with Lemma 4.4,
  ε̄_j Re⟨F_λ, ψ_j⟩ ≥ â_j b_j²/(1 + 6/s²) = a_j b_j²/(s + 6/s)        for every λ > 0 (the signs ε̄ = ε̄(λ) may vary).
If a_jb_j = 0, the claimed inequality is trivial. The passage λ = 1/i → 0 is verbatim the paper's proof of Theorem 4.1:
G_i = ∇Φ(g) satisfies |G_i| < π/2 and ‖P₋G_i‖₂ ≤ √λ_i/s; a subsequence converges weakly in L² to some F*; |F*| ≤ π/2 a.e.
(the set {|G| ≤ π/2} is convex and closed); P₋F* = w-lim P₋G_i = 0, so F* ∈ H^∞ with ‖F*‖_∞ ≤ π/2; and since
⟨G_i,ψ_j⟩ = ⟨P₊G_i,ψ_j⟩ (ψ_j ∈ H²), |Re⟨F*,ψ_j⟩| = lim |Re⟨G_i,ψ_j⟩| ≥ a_jb_j²/(s + 6/s) along the subsequence.
The lower bound is uniform in λ because Lemma L2 and Corollary J′ are. ∎

Choice of the scale: s + 6/s is minimal at s = √6, where it equals Λ := 2√6 = 4.89898. Then ρ = 1/√6, ‖g‖₂², ‖g′‖₂² ≤ ½, and the
weight bound in Lemma K2 is exactly 2.

**Proof of E2.** Let J be countable, let {ψ_j} satisfy (B_ℝ), and let a_j ≥ 0 with Σa_j² ≤ 1. Every finite subsystem
J′ ⊂ J satisfies (B_ℝ). Theorem A with s = √6, followed by F = √6·F*, gives F with ‖F‖_∞ ≤ (π/2)√6 = π√6/2 and
|Re⟨F,ψ_j⟩| ≥ ½ a_j‖ψ_j‖_*² for j ∈ J′. Lemma 4.9, with C = π√6/2 and c_j = ½a_j‖ψ_j‖_*², gives a single F ∈ H^∞ with
‖F‖_∞ ≤ π√6/2 = 3.8476… and |Re⟨F,ψ_j⟩| ≥ ½ a_j‖ψ_j‖_*² for all j ∈ J. So E2 holds with K′ = π√6/2 < 3.85 and c = 1/2,
and a fortiori with the claimed K′ = 13.543. ∎

**Proof of E1.** Assume (B_ℝ) and (N_β), with a_j > 0 and Σa_j² = 1. For a finite J′ ⊂ J, Theorem A (s = √6) gives F* with
‖F*‖_∞ ≤ π/2 and |Re⟨F*,ψ_j⟩| ≥ a_j‖ψ_j‖_*²/Λ ≥ a_jβ²/Λ for j ∈ J′. So F = (Λ/β²)F* satisfies ‖F‖_∞ ≤ (π/2)Λβ^{−2} = π√6·β^{−2}
and |Re⟨F,ψ_j⟩| ≥ a_j on J′. Lemma 4.9, with C = π√6·β^{−2} and c_j = a_j, gives F ∈ H^∞ with
  ‖F‖_∞ ≤ π√6·β^{−2} = 7.6953… β^{−2}  and  |Re⟨F,ψ_j⟩| ≥ a_j for every j ∈ J.
Hence C_*(β) ≤ C_*^{Re}(β) ≤ π√6·β^{−2} < 7.70 β^{−2}, and the claim with K = 27.09 (or 24.19) follows. ∎

### 4.1 Constants

* K = π√6 = 7.69530 for E1, K′ = π√6/2 = 3.84765 for E2 (c = 1/2). These are exact closed forms, so no numerical enclosure is needed.
* At s = 1 (the paper's normalization ‖f_ε‖₂ ≤ 1) one gets K = (π/2)·7 = 10.996. This is the paper's Remark 9.3 bound
  (π/2)(1+S)β^{−2} with S = 6, which is now unconditional.
* Remark 2.2 (Jensen only, without I(g)) gives 12.846. Interval check of its constants in `code_blindB/enclosure.py`:
  1.5456 < h^{−1}(π²/8) < 1.5457, hence K(s=2) < 12.8536.
* Sharpness within the method. Using only the two constraints I(g) ≤ ρ²/2 and ∫v² ≤ π²ρ²/2, the largest possible ∫|g|²
  (computed by a linear program over distributions, `code_blindB/improved_bound.py`) is 0.988·3ρ² at ρ = 1/√6. The best constant
  obtainable from these two constraints is therefore about 7.647, and π√6 is within 0.7% of it. Further gains would need more
  information, for example the term (∫v)² in (L2), max(|g|,|g′|) in place of (|g|²+|g′|²)^{1/2}, or the relation between g and g′.

Complex and real structure, checked. (B_ℝ) is used only to bound ‖f_ε‖₂ (real coefficients ε_jâ_j). The Euler–Lagrange equation
uses that K̄ is complex-linear (paper, Lemma 4.2(a)). Lemma L2 uses complex Fourier coefficients and gḠ ≥ 0. Only Re⟨F,ψ_j⟩
is controlled, which is the real-part form, and |⟨F,ψ_j⟩| ≥ |Re⟨F,ψ_j⟩| gives the modulus form.

---------------------------------------------------------------------------------------------------------------------

## 5. Proof of E3 (disc algebra)

**Claim.** Assume (B_ℝ) and (N_β). For every C > π√6·β^{−2} and every family of positive (a_j) with Σa_j² = 1 there is F ∈ A
with ‖F‖_∞ ≤ C and |Re⟨F,ψ_j⟩| ≥ a_j for all j.

*Proof.* Follow the paper's proof of Theorem 5.1, with 0 < θ < ½ and 0 < η < 1, and make two changes: replace the amplitudes ã_j
by ã_j/s with s = √6, and replace its use of Lemma 4.8 by Lemma K2 with ρ = 1/s. (The argument covers finite and infinite J.)

Step 0 (unchanged). r_k = 1 − 1/(k+1), and k(j) is the least k with ‖D_{r_k}ψ_j‖_* ≥ (1−η)β. It exists, and the inequality
persists for k ≥ k(j), by the monotonicity and convergence of r ↦ ‖D_rψ‖_* proved in the paper just before Theorem 5.1.
Then σ_k, S_k, T_k = S_k^θ, w_k = T_k − T_{k+1}, ã_j = (1−2θ)^{1/2}a_j/T_{k(j)}, and Σã_j² ≤ 1.
Step 1. f_ε = Σ_j ε_j (ã_j/s) ψ_j, so ‖f_ε‖₂ ≤ 1/s, and ‖D_{r_k}f_ε‖₂ ≤ 1/s because D_r is a contraction of H².
Θ(ε) = Σ_k w_kΨ_λ(D_{r_k}f_ε) is continuous on the compact space {±1}^J: Ψ_λ is (π/2)-Lipschitz (Lemma 3.2(i)), and f_ε
depends continuously on ε by Lemma 2.2(b). Take a maximizer ε̄, and put f = f_ε̄ and f′_j = f − 2ε̄_j(ã_j/s)ψ_j.
Step 2. As in the paper (the splitting identity for each k, with D_r self-adjoint),
  0 ≤ Θ(ε̄) − Θ(ε̄^{(j)}) ≤ 2ε̄_j(ã_j/s) Re⟨H_λ,ψ_j⟩ − Σ_k w_k 𝓑(g′^{(k)}_j, g^{(k)}),  where H_λ = Σ_k w_k D_{r_k}P₊G^{(k)}.
For k ≥ k(j), Lemma K2 applies to D_{r_k}f and D_{r_k}f′_j = D_{r_k}f − tD_{r_k}ψ_j, with ρ = 1/s, t = 2ε̄_jã_j/s and
b = ‖D_{r_k}ψ_j‖_* ≥ (1−η)β. It gives 𝓑 ≥ 2(ã_j/s)²(1−η)²β²/(1 + 6/s²). The other Bregman terms are ≥ 0, and
Σ_{k≥k(j)}w_k = T_{k(j)}, so
  ε̄_j Re⟨H_λ,ψ_j⟩ ≥ (ã_j/s) T_{k(j)} (1−η)²β²/(1 + 6/s²) = (1−2θ)^{1/2}(1−η)²β² a_j / Λ   for every λ > 0.
Step 3 (unchanged). Take diagonal weak limits G^{(k)}_* ∈ (π/2)B_{H^∞}. The series H = Σ_k w_k D_{r_k}G^{(k)}_* converges in the
norm of A, so H ∈ A with ‖H‖_∞ ≤ π/2, and ⟨H_i,ψ_j⟩ → ⟨H,ψ_j⟩ by dominated convergence. Hence
|Re⟨H,ψ_j⟩| ≥ (1−2θ)^{1/2}(1−η)²β²a_j/Λ, and F = Λ(1−2θ)^{−1/2}(1−η)^{−2}β^{−2}H ∈ A satisfies |Re⟨F,ψ_j⟩| ≥ a_j and
‖F‖_∞ ≤ π√6·(1−2θ)^{−1/2}(1−η)^{−2}β^{−2}. Choosing θ and η small gives every C > π√6·β^{−2}. ∎

Lemma K2 enters only through its hypotheses ‖f‖₂, ‖f′‖₂ ≤ ρ (preserved by D_r) and b = ‖D_{r_k}ψ_j‖_*. The paper's
hypothesis ‖ψ‖₂ ≤ 1 is not needed.

---------------------------------------------------------------------------------------------------------------------

## 6. Proof of E4 (sharpness of the real-part form)

Let 0 < β ≤ √3/2 and n = ⌊3/(2β²)⌋ (so n ≥ 2). Put α_j = πj/n, u_j = (cos α_j, sin α_j), ψ_j = (2/n)^{1/2}(cos α_j + z sin α_j)
for 1 ≤ j ≤ n, and a_j = n^{−1/2} (so Σa_j² = 1).

**(B_ℝ).** For real c, Σc_jψ_j = (2/n)^{1/2}[(Σc_j cos α_j) + (Σc_j sin α_j)z], so ‖Σc_jψ_j‖₂² = (2/n)|Σc_ju_j|² ≤ (2/n)·λ_max(Σu_ju_jᵀ)·|c|²
= |c|², because Σ_j u_ju_jᵀ = (n/2)I (Σ_{j=1}^n cos 2α_j = Σ_{j=1}^n sin 2α_j = 0 for n ≥ 2). This is the paper's Prop. 1.7(b).

**(N_β).** ⟨f,ψ_j⟩ = (2/n)^{1/2}(f̂(0)cos α_j + f̂(1) sin α_j). For ‖f‖_∞ ≤ 1 the possible pairs (f̂(0), f̂(1)) are exactly
{(A₀, A₁) : |A₀| ≤ 1, |A₁| ≤ 1 − |A₀|²}: Schwarz–Pick gives ⊂, and f(z) = (A₀ + σe^{iω}z)/(1 + Ā₀σe^{iω}z), 0 ≤ σ ≤ 1, gives ⊃
(f(0) = A₀, f′(0) = σe^{iω}(1 − |A₀|²)). Aligning phases,
‖ψ_j‖_* = (2/n)^{1/2} m(α_j) with m(α) = max_{0≤x≤1}(|cos α|x + |sin α|(1 − x²)). Lower bound for m: if |cos α| ≥ √3/2, take
x = 1. Otherwise |sin α| > ½; take x = |cos α|/(2|sin α|) < 1, which gives |sin α| + cos²α/(4|sin α|) = ¾|sin α| + 1/(4|sin α|) ≥ √3/2
by AM–GM. So m ≥ √3/2 (attained at sin α = 1/√3), and ‖ψ_j‖_* ≥ (3/(2n))^{1/2} ≥ β because n ≤ 3/(2β²).

**Lower bound.** Since ψ̂_j(0) and ψ̂_j(1) are real, Re⟨F,ψ_j⟩ = (2/n)^{1/2} x·u_j with x = (Re F̂(0), Re F̂(1)) ∈ ℝ². So
|Re⟨F,ψ_j⟩| ≥ a_j for all j means |x·u_j| ≥ 2^{−1/2} for all j. Write x = |x|(cos θ, sin θ). The angles θ − α_j (mod π) are n
points with spacing π/n, so one of them lies within π/(2n) of π/2 (mod π). For that j, |x·u_j| = |x||cos(θ − α_j)| ≤ |x| sin(π/(2n)).
Hence |x| ≥ 1/(√2 sin(π/(2n))), and ‖F‖_∞ ≥ ‖F‖₂ ≥ (|F̂(0)|² + |F̂(1)|²)^{1/2} ≥ |x|. Finally, sin y ≤ y and n ≥ 3/(2β²) − 1 give
  ‖F‖_∞ ≥ √2 n/π ≥ (3√2/(2π)) β^{−2} − √2/π = 0.675237 β^{−2} − 0.450158 ≥ 0.675 β^{−2} − 0.451.
(A grid check over β ∈ (0, √3/2] shows that 1/(√2 sin(π/2n)) exceeds 0.675β^{−2} − 0.451 by at least 0.0125.)

**Conclusion.** For β ≤ √3/2, C_*^{Re}(β) ≥ 0.675β^{−2} − 0.451 ≥ 0.336 β^{−2} (because β^{−2} ≥ 4/3). For √3/2 < β ≤ 1,
C_*^{Re}(β) ≥ C_*(β) > 1.144β^{−1} ≥ 0.99 β^{−2} (paper, Prop. 1.7(a)). With E1, C_*^{Re}(β) ≍ β^{−2} on (0,1]. ∎

Remark. E4 bounds only the real-part form. For the same system, F = (1+iz)/√2 solves the modulus form with ‖F‖_∞ = √2
(paper, Prop. 1.7(b)), so E4 says nothing about the order of C_*(β); by E1 and Prop. 1.7(a) that order lies between β^{−1} and
β^{−2}. A consequence of E4: no proof that goes through the real-part form (in particular the paper's scheme, which always
yields |Re⟨F,ψ_j⟩|) can give an exponent below 2, and with E1 the gap in the real-part form is only the constant (7.70 vs 0.675).

---------------------------------------------------------------------------------------------------------------------

## 7. Relation to the route sketched in the task file (for the comparison by the coordinator)

The task file describes the claimed proof as follows: (i) a weak-L² tail bound for the partial minimizers, obtained by testing
the Euler–Lagrange equation against a bounded analytic function; (ii) a new functional with φ″(r) = (1 + r²/s²)^{−α},
½ < α < 1. I could not read that proof. Here is what I can say.
* Step (i) is correct in the form of Remark 2.1(a). The test function w = 1 − O_E (O_E outer, |O_E| = e^{−c} on
  E = {|g| > t} and 1 off E) is bounded analytic with ‖w‖_∞ ≤ 2, Re w ≥ 0 and ‖w‖₂² ≤ (2c − 1 + e^{−2c})m(E). Inequality (★★)
  then gives a weak-L² bound that holds exactly for each λ > 0, with no error term in λ, because the term λ∫|k|² Re w has a sign.
  The identity (★) holds for any radial convex Φ with bounded gradient (there gḠ = |g|φ′(|g|) ≥ 0).
* Step (ii) is then a valid way to make the weight integrable: for α < 1, ∫(1 + V²/s²)^α dm is bounded via the weak-L² tails,
  and the norming function alone gives exponent 2.
* Constants of that route (evidence, `code_blindB/weakL2_route.py`). Done in the most direct way, it gives K ≈ 41.9 at best:
  tail m{|g|>t} ≤ min(1, 2M²/(tφ′(t))²), the max-form of the weight, and optimization over α and s. Adding the paper's
  L¹-type information m{|g|>t} ≤ I(g)/φ(t) ≤ 1/(2φ(t)) brings the best value down to K ≈ 21.16 (α ≈ 0.80, s ≈ 4.27), and to
  K ≈ 24.1 at α = 0.675. So the claimed 27.09 and 24.19 lie in the range this route can reach, but I did not reproduce them
  (the task file does not give the parameter choices). **The auditor should check the constant computation of the written
  proof.** Since E1 and E2 are proved here with smaller constants, their truth does not depend on it.
* Lemma L2 shows that the weak-L² bound is the Chebyshev shadow of a full L² bound. With it, (ii) is unnecessary: the paper's
  arctan functional with the plain norming function already gives exponent 2, with a better constant.

---------------------------------------------------------------------------------------------------------------------

## 8. Checklist of the points the task asks about

* **Complex vs real structure**: see the end of §4.1. Real coefficients matter only for ‖f_ε‖₂ ≤ (Σâ_j²)^{1/2} and, for
  infinite J in E3, for the convergence of the series f_ε (Lemma 2.2(b)).
* **Bounded analytic test functions**: the main proof uses only τ = ν_ψ (Lemma 2.1(b), ‖ν_ψ‖_∞ ≤ 1, ⟨ν_ψ,ψ⟩ = ‖ψ‖_*) in
  Lemma K2, and the monomials zⁿ in Lemma L2. Remark 2.1 uses w = 1 − O_E and w = 1 − exp(−c(u+iũ)); both are in H^∞ with
  ‖w‖_∞ ≤ 2 and Re w ≥ 0, and their L² norms are computed there.
* **The convex functional**: the paper's Φ, with the properties of Lemmas 3.1 and 3.2 (re-checked). Lemma P is a new elementary
  inequality about φ, proved analytically.
* **Uniformity in λ and weak limits**: Lemma L2, Corollary J′ and Lemma K2 hold for each fixed λ > 0 with λ-independent
  constants. The weak limit is the paper's (weak compactness of (π/2)B_{L^∞}, P₋G_i → 0 in norm, pairing with ψ_j ∈ H²).
  Countable J is handled by Lemma 4.9, and the disc algebra by the multi-scale scheme with norm-convergent series in A.
* **Constants**: closed forms π√6 and π√6/2. The weaker variant 12.85 is checked by interval arithmetic.

## 9. Numerics (evidence only; `code_blindB/`, single-threaded, total size < 50 kB)

* `constants.py` (mpmath): constants of the Jensen variant (Remark 2.2), K(s) for s ∈ {1, 1.5, 2, 2.5}, optimum 12.8461 at
  s = 1.90656; E4 numbers: min_α m(α) = 0.8660254 = √3/2, 3√2/(2π) = 0.675237, √2/π = 0.450158, grid margin 0.0125.
* `enclosure.py` (interval arithmetic): h(1.5456) < π²/8 < h(1.5457), h(4.0189) < π²/2 < h(4.0190).
* `improved_bound.py`: interval enclosure γ(r) ≥ 5.4·10⁻⁵ on [0.05, 50] (Lemma P; the analytic proof covers all r > 0). It
  also contains the linear program of §4.1: the sup of ∫|g|² under the two constraints is 0.995, 0.988, 0.982, 0.965 and 0.947
  times 3ρ² for ρ = 0.25, 1/√6, 0.5, 0.75 and 1; the best K from these constraints is 7.647 at ρ = 0.42 (π√6 = 7.695).
* `lemma_L2_check.py`: discretized partial minimization (N = 2048 grid points, anti-analytic part = all negative discrete
  frequencies, L-BFGS, Euler–Lagrange residual ≤ 5·10⁻⁹), with Φ_s for s = 2, five inputs f (two normalized Szegő kernels, the
  Riesz projection of a spike, a random polynomial, a signed sum of five kernels), and λ ∈ {10⁻¹, 10⁻³}. The identity of
  Lemma L2, ‖R‖₂² + (∫R)² = 2‖P₊(fḠ)‖₂², held to 5–6 digits in the smooth cases (e.g. 7.08126 = 7.08126). For the spike of
  width 8 grid points it held only to about 1% (9.238 vs 9.181 and 9.763 vs 9.662), which is the expected aliasing of the
  discrete product. ‖g‖₂² ≤ 1.19 in all runs (Cor. J′ is scale-invariant and gives ‖g‖₂² ≤ 3 here).
* `pipeline_check.py`: the full scheme of Theorem A (paper's Φ, amplitudes a_j/2, all sign patterns, N = 1024) on systems of
  4–6 normalized Szegő kernels at radius 0.9, 0.95 and 0.98, scaled to satisfy (B_ℝ), with the exact dual norms
  b_j = κ(1−|w_j|²)^{1/2} (paper, Remark 6.1(b)); λ ∈ {10⁻², 10⁻⁴}, two seeds each (12 runs). The ratio
  min_j ε̄_j Re⟨F_λ,ψ_j⟩/(a_jb_j²) was between 2.63 and 7.88. (This run used s = 2, for which Theorem A guarantees
  1/(2 + 3) = 0.2, or 0.1222 with Remark 2.2.) The largest ‖g‖₂² among all minimizers was 0.258, below the Cor. J′ bound
  3·(1/2)² = 0.75, and max|G| ≤ 1.299 < π/2.
* `stress_corJ.py`: the paper's Φ, ‖f‖₂ = 1, N = 4096, very spiky f (Szegő kernels at r = 0.99 and 0.995, Riesz projections
  of spikes of width 2 and 6 grid points, a signed sum of 8 kernels at r = 0.99; max|f| up to 38), λ ∈ {10⁻², 10⁻⁵}.
  ‖g‖₂² ≤ 1.49 (Cor. J′: ≤ 3), ∫v² + (∫v)² ≤ 3.58 (L2: ≤ π²/2 = 4.93), I(g) ≤ 0.27 (≤ ½). The largest ratio ‖g‖₂²/(3‖f‖₂²)
  was 0.497.
* `weakL2_route.py`: the constants of the task-file route quoted in §7.

The numerics do not show anything about the continuous problem beyond consistency. The discrete model is not the continuous one
(there is aliasing), and the discrete dual norm was not computed; the continuous one was used.
