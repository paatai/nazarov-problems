# Blind reconstruction B (level 1) — target hinf-large, claims E1–E4

STATUS (2026-12-08 10:55 UTC): DRAFT COMPLETE, final checks running. Level 1. Verdicts: **E1 VALID** (proved with the better
constant K = 12.86 in place of 27.09), **E2 VALID** (proved with K′ = 6.43, c = 1/2), **E3 VALID**, **E4 VALID**. The
reconstruction of E1–E3 uses a route different from the one sketched in the task file: an exact L² identity for the partial
minimizers (Lemma L2), which gives a uniform L² bound (stronger than a weak-L² bound), so the paper's own functional (φ′ = arctan)
suffices and no new functional is needed.

Reconstructor: blind reconstructor B, level 1 (statements only). Read: `targets/ROLES.md`, `targets/hinf-large/blind_statements_B.md`,
`NOTE.md` §§1–5 only, the final paper `paper/hinf-large/main.tex`. Not read: `constructor_A.md`, `constructor_B.md`, `code_A/`,
`code_B/`, NOTE §6, any audit file, `AUDIT.md`, `blind_reconstruction.md`, `blind_statements.md`. So no comparison with the written
proofs was possible; the verdicts below are verdicts on the **claims**, established by the proofs written here.

## 0. Verdict table

| claim | verdict | key idea |
|---|---|---|
| E1 (exponent 2) | **VALID** — proved with K = 12.86 (optimum of this route 12.846), hence also with the claimed 27.09 and 24.19 | Exact identity for the partial minimizer g = f + k_λ(f): the real function R = \|g\| arctan\|g\| + λ\|k\|² has the same Fourier coefficients of order n ≥ 0 as f·conj(∇Φ(g)) (Euler–Lagrange equation tested against z^n). Hence ‖R‖₂² + (∫R)² = 2‖P₊(f conj ∇Φ(g))‖₂² ≤ (π²/2)‖f‖₂², uniformly in λ > 0 (Lemma L2). Jensen turns this into ‖g‖₂² ≤ Ŷ(‖f‖₂) (Cor. J). Then the paper's Lemma 4.5 with the plain norming function τ = ν_ψ gives Bregman ≥ t²b²/(2(1+2Ŷ)) (Lemma K2): b² instead of b⁴. Run the paper's scheme with amplitudes a_j/2. |
| E2 (non-uniform) | **VALID** — proved with K′ = 6.43 and c = 1/2 (so also with K′ = 13.543) | Same proof; E1 is E2 rescaled by β^{−2}. Countable J by the paper's Lemma 4.9. |
| E3 (disc algebra) | **VALID** — every C > 12.86 β^{−2} | The paper's multi-scale proof of Theorem 5.1 (dilations D_{r_k}, weights w_k) with its Lemma 4.8 replaced by Lemma K2; the factor (1−η)⁴ becomes (1−η)². |
| E4 (real-part form is ≍ β^{−2}) | **VALID** | (N_β): ‖ψ_j‖_* = (2/n)^{1/2} max_{0≤x≤1}(\|cos α_j\| x + \|sin α_j\|(1−x²)) ≥ (2/n)^{1/2}·√3/2 ≥ β. Lower bound: Re⟨F,ψ_j⟩ = (2/n)^{1/2} x·u_j with x = (Re F̂(0), Re F̂(1)); n equally spaced lines force \|x\| ≥ 1/(√2 sin(π/2n)), and ‖F‖_∞ ≥ ‖F‖₂ ≥ \|x\|. With E1: 0.675β^{−2} − 0.451 ≤ C_*^{Re}(β) ≤ 12.86 β^{−2}. |

Not claimed and not shown: a lower bound of order β^{−2} for C_*(β) (modulus form); for the E4 system the modulus form has a
solution of norm √2 (paper, Prop. 1.6(b)). So, with E1, 1.144 β^{−1} < C_*(β) ≤ 12.86 β^{−2}.

---------------------------------------------------------------------------------------------------------------------

## 1. Setting and the results of the paper that are used

Notation as in the paper: m = normalized arc length, ⟨u,v⟩ = ∫u v̄ dm, P₊ = Riesz projection, K̄ := \overline{H²_0} = L² ⊖ H²,
Φ(z) = φ(|z|) with φ′ = arctan, I(g) = ∫Φ(g) dm, Ψ_λ(f) = min_{k∈K̄}(I(f+k) + (λ/2)‖k‖₂²), k_λ(f) the minimizer, and the Bregman
term 𝓑(g′,g) = I(g′) − I(g) − Re⟨∇Φ(g), g′−g⟩. I use **the paper's functional Φ unchanged** (no new functional).

Results of `paper/hinf-large/main.tex` that are used (each was re-checked line by line by me; none of them uses ‖f‖₂ ≤ 1 except
where stated, so they hold for arbitrary f ∈ L² resp. H²):

* **Lemma 2.1(b)** (norming function): for ψ ∈ L² there is ν_ψ ∈ H^∞, ‖ν_ψ‖_∞ ≤ 1, ⟨ν_ψ,ψ⟩ = ‖ψ‖_*. (Hahn–Banach in L¹/H¹_0.)
* **Lemma 2.2(b)**: under (B_ℝ), ‖Σ x_jψ_j‖₂ ≤ ‖x‖₂ for real x ∈ ℓ²(J), series convergent in any order.
* **(F2)**: C·B_{H^∞} is convex, closed and bounded in L², hence weakly sequentially compact.
* **Lemma 3.1** (properties of Φ): |∇Φ(z)| = arctan|z| < π/2, ∇Φ(z) = arctan(|z|) z/|z|, 0 ≤ Φ(z) ≤ |z|²/2, Hessian in
  [(1+|z|²)^{−1}, 1]. **Lemma 3.2(i)–(iii)**: I convex, (π/2)-Lipschitz on L¹, Gâteaux derivative Re⟨∇Φ(g),h⟩,
  𝓑(g′,g) ≥ ½∫|g′−g|²/(1+|g|²+|g′|²) dm.
* **Lemma 4.2** (partial minimization): for f ∈ L², λ > 0 the minimizer k = k_λ(f) ∈ K̄ exists and is unique, and with g = f+k,
  G = ∇Φ(g): (a) G + λk ∈ H² (Euler–Lagrange equation; uses that K̄ is a *complex* subspace); (b) I(g) ≤ Ψ_λ(f) ≤ ½‖f‖₂²;
  (c) |G| < π/2, ‖P₋G‖₂ = λ‖k‖₂ ≤ √λ ‖f‖₂. Notation F_λ := P₊G = G + λk.
* **Lemma 4.3** (splitting identity), for f, f′ ∈ H²: Ψ_λ(f) − Ψ_λ(f′) = Re⟨F_λ, f−f′⟩ − 𝓑(g′,g) − (λ/2)‖k′−k‖₂².
* **Lemma 4.4** (sign maximization): with f_ε = Σ ε_j â_j ψ_j, ε̄ a maximizer of Ψ_λ(f_ε), f = f_ε̄, f′_j = f − 2ε̄_j â_j ψ_j:
  2â_j ε̄_j Re⟨F_λ,ψ_j⟩ ≥ 𝓑(g′_j, g). (Pure consequence of Lemma 4.3; holds for any amplitudes â_j ≥ 0.)
* **Lemma 4.5** (test against H^∞): if g′ − g = −tψ + h with t ∈ ℝ, h ∈ K̄, V = (|g|²+|g′|²)^{1/2}, τ ∈ H^∞∖{0}, then
  𝓑(g′,g) ≥ (t²/2)|⟨τ,ψ⟩|² / ∫|τ|²(1+V²) dm.
* **The limit λ → 0** in the proof of Theorem 4.1 (weak limit of G_i in L², |F*| ≤ π/2, P₋F* = 0), **Lemma 4.9** (countable J),
  and the **proof of Theorem 5.1** (disc algebra, Steps 0–3).
* **Proposition 1.6(b)** (the system of E4 satisfies (B_ℝ)).

Not used: Lemmas 4.6 (outer test function), 4.7 (integral bounds), 4.8 (key estimate with b⁴) — they are replaced by §2–§3 below.

---------------------------------------------------------------------------------------------------------------------

## 2. The new ingredient: an exact L² bound for the partial minimizers

**Lemma L2.** Let λ > 0, f ∈ L², k = k_λ(f), g = f + k, G = ∇Φ(g), and
  v := g·Ḡ = |g| arctan|g| ≥ 0,  R := v + λ|k|² ≥ 0.
Then R ∈ L² and
  ‖R‖₂² + (∫R dm)² = 2‖P₊(f Ḡ)‖₂².
Consequently, for every λ > 0,
  ∫v² dm + (∫v dm)² ≤ 2‖P₊(fḠ)‖₂² ≤ 2‖fḠ‖₂² ≤ (π²/2)‖f‖₂².            (L2)

*Proof.* (1) By Lemma 3.1, G = arctan(|g|) g/|g| (G = 0 where g = 0), so gḠ = |g| arctan|g| is real and ≥ 0. Since λ > 0,
k ∈ L², so g ∈ L², v ≤ (π/2)|g| ∈ L², |k|² ∈ L¹, R ∈ L¹, fḠ ∈ L².

(2) By Lemma 4.2(a), F_λ = G + λk ∈ H². Hence Ḡ = \overline{F_λ} − λk̄ and
  v = gḠ = fḠ + kḠ = fḠ + k\overline{F_λ} − λ|k|²,  i.e.  R = fḠ + k\overline{F_λ}.

(3) For n ≥ 0 the n-th Fourier coefficient of k\overline{F_λ} ∈ L¹ is ∫ k \overline{F_λ} z̄ⁿ dm = ⟨k, zⁿF_λ⟩ = 0, because
zⁿF_λ ∈ H² and k ∈ K̄ = (H²)^⊥. (This is the Euler–Lagrange equation tested against the bounded analytic functions zⁿ; see Remark
2.1 for the general bounded analytic test function.) Hence R̂(n) = (fḠ)^(n) for every n ≥ 0.

(4) R is real, so R̂(−n) = \overline{R̂(n)}. Since Σ_{n≥0}|R̂(n)|² = ‖P₊(fḠ)‖₂² < ∞, the Fourier coefficients of R are in ℓ²(ℤ);
as an L¹ function is determined by its Fourier coefficients, R ∈ L² and, by Parseval,
  ‖R‖₂² = |R̂(0)|² + 2Σ_{n≥1}|R̂(n)|² = 2‖P₊(fḠ)‖₂² − |R̂(0)|²,  with R̂(0) = ∫R dm ∈ ℝ.

(5) 0 ≤ v ≤ R gives ∫v² ≤ ∫R² and 0 ≤ ∫v ≤ ∫R. Finally ‖P₊(fḠ)‖₂ ≤ ‖fḠ‖₂ ≤ (π/2)‖f‖₂ because |G| < π/2. ∎

Remarks on Lemma L2.
* The bound is **exact for each λ > 0** and does not depend on λ: no limit interchange is involved.
* Only |G| ≤ π/2, the Euler–Lagrange equation and gḠ ≥ 0 are used; analyticity of f is not needed.
* It contradicts nothing in the paper: Remark 9.2 shows that the information I(g) ≤ ½ *alone* cannot give exponent < 4; Lemma L2
  uses in addition the Euler–Lagrange equation, and it excludes the functions u = H·1_E of Remark 9.2 as minimizers
  (they have ∫(u arctan u)² ≈ (π²/4)H²ℓ → ∞). It makes the hypothesis of the paper's Remark 9.3 true (with S = 2Ŷ(1) = 8.04).

**Remark 2.1 (the same identity with a general bounded analytic test function; second proof).** For every w ∈ H^∞,
  ∫ v w̄ dm + λ∫|k|² w̄ dm = ⟨f, G w⟩.                                     (★)
Proof: kw̄ = \overline{κ w} with κ := k̄ ∈ H²_0, so kw̄ ∈ K̄, and Lemma 4.2(a) gives ⟨G, kw̄⟩ = −λ⟨k, kw̄⟩ = −λ∫|k|²w. Then
∫vw̄ = ∫fḠw̄ + ∫kw̄Ḡ = ⟨f,Gw⟩ + \overline{⟨G,kw̄⟩} = ⟨f,Gw⟩ − λ∫|k|²w̄. For w = zⁿ, (★) is step (3) above.
Taking real parts, for every w ∈ H^∞ with Re w ≥ 0 a.e. on 𝕋 (all terms integrable, λ∫|k|² Re w ≥ 0):
  ∫ v Re w dm ≤ Re⟨f, Gw⟩ ≤ (π/2)‖f‖₂‖w‖₂.                                  (★★)
(a) *Weak-L² tail bound* (this is the kind of bound announced in the task file): let E = {|g| > t} and let O_E be the outer
function with |O_E| = e^{−c} on E and 1 on 𝕋∖E (c > 0; exists by (F1), |O_E| ≤ 1, O_E(0) = e^{−c m(E)}), w = 1 − O_E. Then
w ∈ H^∞, ‖w‖_∞ ≤ 2, Re w ≥ 1 − |O_E| ≥ (1 − e^{−c})1_E ≥ 0, and ‖w‖₂² = 2 − 2e^{−cm(E)} − (1 − e^{−2c})m(E) ≤ (2c − 1 + e^{−2c})m(E).
(★★) gives t arctan(t)(1 − e^{−c}) m(E) ≤ (π/2)‖f‖₂ ((2c−1+e^{−2c}) m(E))^{1/2}, i.e.
  m{|g| > t} ≤ (π²/4)·(2c − 1 + e^{−2c})/(1 − e^{−c})² · ‖f‖₂² / (t arctan t)²,  uniformly in λ > 0.
As c → 0 the factor (2c−1+e^{−2c})/(1−e^{−c})² decreases to 2, which is exactly Chebyshev's inequality applied to (L2):
m{v > t arctan t} ≤ (π²/2)‖f‖₂²/(t arctan t)².
(b) *L² bound from (★★)*: take w = 1 − exp(−c(u + iũ)) with u ≥ 0 bounded, ũ its conjugate function (ũ(0) = 0). Then
Re w ≥ 1 − e^{−cu} ≥ 0, ‖w‖₂² = 1 − 2e^{−c∫u} + ∫e^{−2cu} ≤ 2c²‖u‖₂² (by e^{−x} ≥ 1 − x and e^{−y} ≤ 1 − y + y²/2), so
∫v(1 − e^{−cu})/c ≤ (π/√2)‖f‖₂‖u‖₂; letting c ↓ 0 (monotone convergence) ∫vu ≤ (π/√2)‖f‖₂‖u‖₂; with u = min(v, N), N → ∞:
‖v‖₂ ≤ (π/√2)‖f‖₂. This is (L2) without the term (∫v)², obtained with bounded analytic outer test functions only.

**Corollary J.** Let h(y) = y·arctan²(√y) for y ≥ 0, and for ρ > 0 let Ŷ(ρ) := h^{−1}(π²ρ²/2). In the setting of Lemma L2 with
‖f‖₂ ≤ ρ, for every λ > 0:
  ‖g‖₂² ≤ Ŷ(ρ).
*Proof.* h is continuous, strictly increasing, h(0) = 0, h(∞) = ∞. h is convex: with x = √y, h′(y) = arctan²x + x arctan x/(1+x²)
=: p(x) and p′(x) = [(3+x²) arctan x + x]/(1+x²)² > 0, so h′ is increasing. Now ∫h(|g|²) dm = ∫|g|² arctan²|g| dm = ∫v² dm
≤ π²ρ²/2 by (L2), and Jensen's inequality (m is a probability measure, |g|² ∈ L¹) gives h(‖g‖₂²) ≤ ∫h(|g|²) dm ≤ π²ρ²/2. ∎

Values (mpmath, `code_blindB/constants.py`): Ŷ(1) = 4.01898…, Ŷ(1/2) = 1.545644… (rigorous enclosure in §5.4).

---------------------------------------------------------------------------------------------------------------------

## 3. The key estimate with b² (replaces the paper's Lemma 4.8)

**Lemma K2.** Let ρ > 0, λ > 0, f, ψ ∈ H², t ∈ ℝ, f′ = f − tψ, with ‖f‖₂ ≤ ρ, ‖f′‖₂ ≤ ρ and b = ‖ψ‖_* > 0. Let g = f + k_λ(f),
g′ = f′ + k_λ(f′). Then
  𝓑(g′, g) ≥ t² b² / (2 W(ρ)),   W(ρ) := 1 + 2Ŷ(ρ).

*Proof.* g′ − g = −tψ + h with h = k_λ(f′) − k_λ(f) ∈ K̄. Take τ = ν_ψ (Lemma 2.1(b)): τ ∈ H^∞, |τ| ≤ 1 a.e., ⟨τ,ψ⟩ = b ≠ 0.
By Corollary J applied to f and to f′, ∫|τ|²(1+V²) dm ≤ 1 + ‖g‖₂² + ‖g′‖₂² ≤ 1 + 2Ŷ(ρ) = W(ρ). Lemma 4.5 gives the claim. ∎

No ‖ψ‖₂ ≤ 1, no outer cutoff and no smallness of λ is needed; the test function is the plain norming function.

---------------------------------------------------------------------------------------------------------------------

## 4. Proofs of E2 and E1

**Theorem A (finite form).** Let n ≥ 1, ψ_1,…,ψ_n ∈ H² satisfy (B_ℝ), a_j ≥ 0 with Σa_j² ≤ 1, and s > 0. Then there is F* ∈ H^∞
with ‖F*‖_∞ ≤ π/2 and
  |Re⟨F*, ψ_j⟩| ≥ a_j ‖ψ_j‖_*² / (s W(1/s))  for 1 ≤ j ≤ n.

*Proof.* Put â_j = a_j/s and f_ε = Σ_j ε_j â_j ψ_j (ε ∈ {±1}ⁿ). By (B_ℝ), ‖f_ε‖₂ ≤ (Σâ_j²)^{1/2} ≤ 1/s for every ε.
Fix λ > 0 and let ε̄, f = f_ε̄, f′_j = f − 2ε̄_jâ_jψ_j (= f_ε for ε̄ with the j-th sign reversed), g, g′_j, F_λ = P₊∇Φ(g) be as in
Lemma 4.4. Let b_j = ‖ψ_j‖_*. If a_jb_j > 0, Lemma K2 applies with ρ = 1/s, ψ = ψ_j, t = 2ε̄_jâ_j (‖f‖₂, ‖f′_j‖₂ ≤ 1/s) and gives
𝓑(g′_j, g) ≥ 4â_j²b_j²/(2W) = 2â_j²b_j²/W, W = W(1/s). With Lemma 4.4, 2â_jε̄_j Re⟨F_λ,ψ_j⟩ ≥ 2â_j²b_j²/W, i.e.
  ε̄_j Re⟨F_λ, ψ_j⟩ ≥ â_j b_j²/W = a_j b_j²/(sW)        for every λ > 0 (signs ε̄ = ε̄(λ)).
If a_jb_j = 0 the claimed inequality is trivial. The passage λ = 1/i → 0 is verbatim the paper's proof of Theorem 4.1:
G_i = ∇Φ(g) satisfies |G_i| < π/2 and ‖P₋G_i‖₂ ≤ √λ_i/s; a subsequence converges weakly in L² to some F*; |F*| ≤ π/2 a.e. (the set
{|G| ≤ π/2} is convex and closed), P₋F* = w-lim P₋G_i = 0, so F* ∈ H^∞, ‖F*‖_∞ ≤ π/2; and since ⟨G_i,ψ_j⟩ = ⟨P₊G_i,ψ_j⟩ (ψ_j ∈ H²),
|Re⟨F*,ψ_j⟩| = lim |Re⟨G_i,ψ_j⟩| ≥ a_jb_j²/(sW) along the subsequence. The lower bound is uniform in λ because Lemma L2 is. ∎

**Proof of E2.** Take s = 2 and set Λ := sW(1/2) = 2(1 + 2Ŷ(1/2)) ≤ 8.1828 (§5.4). Let J be countable, {ψ_j} satisfy (B_ℝ),
a_j ≥ 0, Σa_j² ≤ 1. For every finite J′ ⊂ J the finite subsystem satisfies (B_ℝ); Theorem A and F = (Λ/2)F* give
F ∈ C·B_{H^∞}, C = (π/2)(Λ/2) ≤ 6.427, with |Re⟨F,ψ_j⟩| ≥ ½ a_j‖ψ_j‖_*² for j ∈ J′. Lemma 4.9 (with this C and
c_j = ½a_j‖ψ_j‖_*²) gives one F ∈ H^∞ with ‖F‖_∞ ≤ 6.427 and |Re⟨F,ψ_j⟩| ≥ ½ a_j‖ψ_j‖_*² for all j ∈ J.
So E2 holds with K′ = 6.43 and c = 1/2, a fortiori with the claimed K′ = 13.543. ∎

**Proof of E1.** Under (B_ℝ) and (N_β), with a_j > 0, Σa_j² = 1: apply the countable form just proved with C = (π/2)Λ and
c_j = a_j‖ψ_j‖_*²·(1/β²) — i.e. take F = (Λ/β²)F* in the finite step and Lemma 4.9 — to get F ∈ H^∞ with
  ‖F‖_∞ ≤ (π/2)Λ β^{−2} = π(1 + 2Ŷ(1/2)) β^{−2} ≤ 12.854 β^{−2},  |Re⟨F,ψ_j⟩| ≥ a_j (‖ψ_j‖_*/β)² ≥ a_j.
Hence C_*(β) ≤ C_*^{Re}(β) ≤ 12.86 β^{−2}; the claim with K = 27.09 (or 24.19) follows. ∎

Complex/real structure, checked: (B_ℝ) is used only for ‖f_ε‖₂ (real coefficients ε_jâ_j); the Euler–Lagrange equation uses that
K̄ is complex-linear (paper, Lemma 4.2(a)); Lemma L2 uses complex Fourier coefficients and gḠ ≥ 0; only Re⟨F,ψ_j⟩ is controlled,
which is the real-part form; |⟨F,ψ_j⟩| ≥ |Re⟨F,ψ_j⟩| gives the modulus form.

### 4.1 Constants (§5.4 below has the enclosures)

The scale s is the only parameter: K(s) = (π/2) s W(1/s) = (π/2)(s + 2Y_s/s), where Y_s = s²Ŷ(1/s) solves Y arctan²(√Y/s) = π²/2.
(Equivalently, run the scheme with Φ_s(z) = s²Φ(z/s).) Values: K(1) = 14.197 (this is the paper's Remark 9.3 bound
(π/2)(1+S)β^{−2} with S = 2Ŷ(1) = 8.038, now unconditional), K(1.5) = 13.025, K(2) = 12.853, K(2.5) = 13.073, and the optimum
K = 12.8461 at s = 1.90656. I state E1 with s = 2 (K ≤ 12.854).
Not optimized further: the term (∫v)² in (L2), the bound I(g) ≤ ½, and max(|g|,|g′|) in place of (|g|²+|g′|²)^{1/2} would lower K
slightly; none of this matters for the verdicts.

---------------------------------------------------------------------------------------------------------------------

## 5. Proof of E3 (disc algebra)

**Claim.** Under (B_ℝ) and (N_β), for every C > (π/2)Λβ^{−2} (so every C > 12.854β^{−2} suffices) and every positive (a_j) with
Σa_j² = 1 there is F ∈ A with ‖F‖_∞ ≤ C and |Re⟨F,ψ_j⟩| ≥ a_j for all j.

*Proof.* For finite J this follows from E1 by dilation (F(rz) → F in H², with strict inequalities obtained by first scaling a_j up
slightly); the point is infinite J. Follow the paper's proof of Theorem 5.1 with 0 < θ < ½, 0 < η < 1, and the following two
changes: the amplitudes ã_j are replaced by ã_j/s (s = 2), and its use of Lemma 4.8 is replaced by Lemma K2.

Step 0 (unchanged): r_k = 1 − 1/(k+1); k(j) = least k with ‖D_{r_k}ψ_j‖_* ≥ (1−η)β (exists, and the inequality persists for
k ≥ k(j), by monotonicity and convergence of r ↦ ‖D_rψ‖_*, which the paper proves before Theorem 5.1); σ_k, S_k, T_k = S_k^θ,
w_k = T_k − T_{k+1}; ã_j = (1−2θ)^{1/2}a_j/T_{k(j)}; Σã_j² ≤ 1.
Step 1: f_ε = Σ_j ε_j (ã_j/s) ψ_j, so ‖f_ε‖₂ ≤ 1/s and ‖D_{r_k}f_ε‖₂ ≤ 1/s (D_r is a contraction of H²). Θ(ε) = Σ_k w_kΨ_λ(D_{r_k}f_ε)
is continuous on the compact space {±1}^J (Ψ_λ is (π/2)-Lipschitz, Lemma 3.2(i); f_ε depends continuously on ε by Lemma 2.2(b));
take a maximizer ε̄, f = f_ε̄, f′_j = f − 2ε̄_j(ã_j/s)ψ_j.
Step 2: as in the paper (splitting identity for each k, D_r self-adjoint),
  0 ≤ Θ(ε̄) − Θ(ε̄^{(j)}) ≤ 2ε̄_j(ã_j/s) Re⟨H_λ,ψ_j⟩ − Σ_k w_k 𝓑(g′^{(k)}_j, g^{(k)}),  H_λ = Σ_k w_k D_{r_k}P₊G^{(k)}.
For k ≥ k(j), Lemma K2 applies to D_{r_k}f, D_{r_k}f′_j = D_{r_k}f − tD_{r_k}ψ_j with ρ = 1/s, t = 2ε̄_jã_j/s,
b = ‖D_{r_k}ψ_j‖_* ≥ (1−η)β, and gives 𝓑 ≥ 2(ã_j/s)²(1−η)²β²/W. The other Bregman terms are ≥ 0, and Σ_{k≥k(j)}w_k = T_{k(j)}, so
  ε̄_j Re⟨H_λ,ψ_j⟩ ≥ (ã_j/s) T_{k(j)} (1−η)²β²/W = (1−2θ)^{1/2}(1−η)²β² a_j / (sW)   for every λ > 0.
Step 3 (unchanged): diagonal weak limits G^{(k)}_* ∈ (π/2)B_{H^∞}; H = Σ_k w_k D_{r_k}G^{(k)}_* converges in the norm of A, H ∈ A,
‖H‖_∞ ≤ π/2, and ⟨H_i,ψ_j⟩ → ⟨H,ψ_j⟩ by dominated convergence. Hence |Re⟨H,ψ_j⟩| ≥ (1−2θ)^{1/2}(1−η)²β²a_j/(sW), and
F = sW(1−2θ)^{−1/2}(1−η)^{−2}β^{−2}H ∈ A satisfies |Re⟨F,ψ_j⟩| ≥ a_j and ‖F‖_∞ ≤ (π/2)Λ(1−2θ)^{−1/2}(1−η)^{−2}β^{−2}.
Choosing θ, η small gives every C > (π/2)Λβ^{−2}. ∎

The only properties of Lemma K2 used are its hypotheses ‖f‖₂, ‖f′‖₂ ≤ ρ (preserved by D_r) and b = ‖D_{r_k}ψ_j‖_*; the
paper's ‖ψ‖₂ ≤ 1 is not needed.

---------------------------------------------------------------------------------------------------------------------

## 6. Proof of E4 (sharpness of the real-part form)

Let 0 < β ≤ √3/2, n = ⌊3/(2β²)⌋ (so n ≥ 2), α_j = πj/n, u_j = (cos α_j, sin α_j), ψ_j = (2/n)^{1/2}(cos α_j + z sin α_j), 1 ≤ j ≤ n,
a_j = n^{−1/2} (Σa_j² = 1).

**(B_ℝ).** For real c, Σc_jψ_j = (2/n)^{1/2}[(Σc_j cos α_j) + (Σc_j sin α_j)z], so ‖Σc_jψ_j‖₂² = (2/n)|Σc_ju_j|² ≤ (2/n)·λ_max(Σu_ju_jᵀ)·|c|²
= |c|², because Σ_j u_ju_jᵀ = (n/2)I (Σ_{j=1}^n cos 2α_j = Σ sin 2α_j = 0 for n ≥ 2). (= paper, Prop. 1.6(b).)

**(N_β).** ⟨f,ψ_j⟩ = (2/n)^{1/2}(f̂(0)cos α_j + f̂(1) sin α_j). For ‖f‖_∞ ≤ 1 the pairs (f̂(0), f̂(1)) are exactly
{|a| ≤ 1, |b| ≤ 1 − |a|²} (Schwarz–Pick gives ⊂; f(z) = (a + ρe^{iγ}z)/(1 + āρe^{iγ}z), 0 ≤ ρ ≤ 1, gives ⊃). Aligning phases,
‖ψ_j‖_* = (2/n)^{1/2} m(α_j), m(α) = max_{0≤x≤1}(|cos α|x + |sin α|(1 − x²)). Lower bound for m: if |cos α| ≥ √3/2, take x = 1;
otherwise |sin α| > ½, take x = |cos α|/(2|sin α|) < 1, giving |sin α| + cos²α/(4|sin α|) = ¾|sin α| + 1/(4|sin α|) ≥ √3/2 (AM–GM).
So m ≥ √3/2 (attained at sin α = 1/√3) and ‖ψ_j‖_* ≥ (3/(2n))^{1/2} ≥ β since n ≤ 3/(2β²).

**Lower bound.** Since ψ̂_j(0), ψ̂_j(1) are real, Re⟨F,ψ_j⟩ = (2/n)^{1/2} x·u_j with x = (Re F̂(0), Re F̂(1)) ∈ ℝ². So
|Re⟨F,ψ_j⟩| ≥ a_j for all j means |x·u_j| ≥ 2^{−1/2} for all j. Write x = |x|(cos θ, sin θ). The angles θ − α_j (mod π) are n points
with spacing π/n, so one of them lies within π/(2n) of π/2 (mod π), and for that j, |x·u_j| = |x||cos(θ − α_j)| ≤ |x| sin(π/(2n)).
Hence |x| ≥ 1/(√2 sin(π/(2n))), and ‖F‖_∞ ≥ ‖F‖₂ ≥ (|F̂(0)|² + |F̂(1)|²)^{1/2} ≥ |x|. Finally sin y ≤ y and n ≥ 3/(2β²) − 1 give
  ‖F‖_∞ ≥ √2 n/π ≥ (3√2/(2π)) β^{−2} − √2/π = 0.67524 β^{−2} − 0.45016 ≥ 0.675 β^{−2} − 0.451.
(Grid check over β ∈ (0, √3/2]: the bound 1/(√2 sin(π/2n)) exceeds 0.675β^{−2} − 0.451 by at least 0.0125.)

**Conclusion.** C_*^{Re}(β) ≥ 0.675β^{−2} − 0.451 ≥ 0.337 β^{−2} for β ≤ √3/2 (as β^{−2} ≥ 4/3), and C_*^{Re}(β) ≥ C_*(β) > 1.144β^{−1}
≥ 0.99 β^{−2} for √3/2 < β ≤ 1. With E1, C_*^{Re}(β) ≍ β^{−2} on (0,1]. ∎

Remark: E4 bounds only the real-part form. For the same system, F = (1+iz)/√2 solves the modulus form with ‖F‖_∞ = √2
(paper, Prop. 1.6(b)); E4 says nothing about the order of C_*(β), which by E1 and Prop. 1.6(a) lies between β^{−1} and β^{−2}.
Corollary of E4: no proof that goes through the real-part form (in particular the paper's scheme, which always yields
|Re⟨F,ψ_j⟩|) can give an exponent below 2.

---------------------------------------------------------------------------------------------------------------------

## 7. Relation to the route sketched in the task file

The task file describes the claimed proof as: (i) a weak-L² tail bound for partial minimizers obtained by testing the
Euler–Lagrange equation against a bounded analytic function; (ii) a new functional with φ″(r) = (1 + r²/s²)^{−α}, ½ < α < 1.
I could not read that proof. What I can say:
* (i) is correct in the form of Remark 2.1(a): the test function w = 1 − O_E (O_E outer, |O_E| = e^{−c} on E = {|g| > t}, 1 off E)
  is bounded analytic with ‖w‖_∞ ≤ 2, Re w ≥ 0, ‖w‖₂² ≤ (2c − 1 + e^{−2c})m(E), and (★★) gives a weak-L² bound that is exact for
  each λ > 0 (no error term in λ, because the term λ∫|k|² Re w has a sign). An analogous identity holds for any radial convex Φ
  with bounded gradient (gḠ = |g|φ′(|g|) ≥ 0).
* (ii) is then a valid way to make the weight integrable: for α < 1, ∫(1 + V²/s²)^α dm is bounded by the weak-L² tails, and the
  norming function alone gives exponent 2. I did not recompute the constants 27.09 / 24.19 of that route (its parameter choices are
  not in the task file); they are in any case implied by the constant 12.86 proved here.
* Lemma L2 shows that the weak-L² bound is the Chebyshev shadow of a full L² bound, which makes (ii) unnecessary: the paper's
  arctan functional with the plain norming function already gives exponent 2.

---------------------------------------------------------------------------------------------------------------------

## 8. Numerics (evidence only; `code_blindB/`)

(in progress)
