# Constructor B (second pass), problem N231 — almost periodicity at the centre, bounded version

Catalogue entry W001-Q3 (Nazarov, "Unsolved problems", problem 3). File written incrementally; status at the top is kept current.

**Status (final for this pass).** The natural (uniformly bounded, two-sided, Bohr) version has a **positive answer**
[proved, §3–§5, pending audit]. The sharp size condition is ∫ log⁺ sup_k |f_k*| dm < ∞ [proved, §6]. The bounded Weyl and
Besicovitch versions, for k ∈ ℤ and for k ≥ 0, also have positive answers, without analyticity [proved, §7]. Key new
ingredient: the measure `ρ_ζ = Σ_λ a_λ(ζ)² δ_λ` built from the *squares* of the Bohr coefficients depends analytically
on ζ, and a fibrewise F. and M. Riesz theorem on 𝕋² forbids moving atoms. Claims ledger: §9.

---

## 0. Openness re-check (Step 0, 2026-12-08)

Searches (web, arXiv listing via web search), looking for anything newer than 2026-12-06:
- "almost periodic sequence of analytic functions disc algebra boundary f_k(0) almost periodic Nazarov problem" — only
  Brudnyi–Kinzebulatov papers on semi-almost-periodic boundary algebras (arXiv math/0605205, 0810.1335, 0911.0954) and
  Brevig–Kouroupis–Perfekt arXiv 2405.03522 (Dirichlet series); none addresses the question.
- "arXiv 2026 "almost periodic" sequence "disc algebra" OR "unit disk" pointwise boundary almost periodic center" — same
  hits, nothing from 2026.
- "Nazarov "Unsolved problems" "Almost periodic sequence of analytic functions"" — no hit on the problem itself (the page
  is offline; the paper cites an archived copy of 16 June 2010).
- "sequence of bounded analytic functions almost periodic on the boundary circle implies almost periodic at the origin" —
  same unrelated hits.

Verdict: no solution found; the problem is still open in the literature as far as these searches show. Proceeding.

## 1. Precise statement attacked (interpretation fixed)

Notation. 𝕋 = unit circle, m = normalized Lebesgue measure, A(𝔻) = disc algebra, H^∞ = bounded analytic functions on 𝔻,
g* = non-tangential boundary function of g ∈ H^∞. Frequencies λ are taken in 𝕋_λ := ℝ/2πℤ (for sequences on ℤ only
λ mod 2π matters); e_λ(k) := e^{ikλ}.

- A sequence a = (a_k)_{k∈ℤ} is **(Bohr) almost periodic (AP)** if it is a uniform limit on ℤ of trigonometric polynomials
  Σ_j c_j e_{λ_j}. A one-sided sequence is AP if it is the restriction of an AP sequence on ℤ (as in the paper).
- **Weyl / Besicovitch**: as in the paper (seminorms ‖·‖_W, ‖·‖_B with first powers); one-sided versions in §7.

**Problem N231 (natural version).** Let f_k ∈ A(𝔻) (k ∈ ℤ), sup_k ‖f_k‖_∞ < ∞, and suppose (f_k(ζ))_{k∈ℤ} is Bohr AP for
every ζ ∈ 𝕋. Must (f_k(0))_{k∈ℤ} be Bohr AP?

**Answer: yes** (Theorem A below), even with "every ζ" weakened to "almost every ζ" and A(𝔻) replaced by H^∞, and with the
uniform bound weakened to ∫ log⁺ sup_k |f_k*| dm < ∞ (Theorem A′), which is sharp on the Orlicz scale (Theorem B).

### 1.1 Results of this file (tags; all proofs below)

- **Theorem 1 (spectral rigidity)** [proved, §4]. If g_k ∈ H^∞ (k ∈ ℤ), ‖g_k‖_∞ ≤ 1, and (g_k*(ζ))_{k∈ℤ} is AP for a.e.
  ζ, then there is a countable set Λ₀ ⊂ 𝕋_λ such that the Bohr spectrum of (g_k*(ζ))_k lies in Λ₀ for a.e. ζ.
  This is exactly the statement "analyticity forces the spectra into Λ₀ a.e." asked for in the task.
- **Theorem A (natural version: YES)** [proved, §5]. If f_k ∈ H^∞, sup_k ‖f_k‖_∞ < ∞, and (f_k*(ζ))_{k∈ℤ} is AP for a.e. ζ,
  then (f_k(z))_{k∈ℤ} is AP for every z ∈ 𝔻 (spectrum ⊂ Λ₀); in fact k ↦ f_k* is AP as an L^p(𝕋)-valued sequence
  (1 ≤ p < ∞) and k ↦ f_k is AP uniformly on each disc |z| ≤ r < 1. It need not be AP in the H^∞ norm (Remark 8.4).
- **Theorem A′ (sharp majorant condition)** [proved, §6]. Same conclusion at every z ∈ 𝔻 if the f_k ∈ H^∞ are not
  uniformly bounded but M := sup_k |f_k*| satisfies ∫ log⁺ M dm < ∞.
- **Theorem B (sharpness of A′)** [proved, §6]. For every nondecreasing Φ ≥ 0 with Φ(t)/t → 0 there are f_k ∈ A(𝔻) with
  limit-periodic boundary sequences at every ζ ∈ 𝕋, ∫ Φ(log⁺ sup_k |f_k|) dm < ∞, and (f_k(0))_k = (1 − δ_{k0})_k not AP
  (a variant has ‖(f_k(0))_k‖_B = ∞, so it is not even Besicovitch AP).
- **Theorem C (Weyl and Besicovitch, any index set)** [proved, §7]. Averages of uniformly bounded measurable families of
  Weyl (resp. Besicovitch) AP sequences are Weyl (resp. Besicovitch) AP, on ℤ and on ℕ₀. Consequently the uniformly bounded
  Weyl and Besicovitch versions of the question, with k ∈ ℤ or k ≥ 0 (recorded as open in the paper's "Scope and novelty"),
  have positive answers, **without using analyticity**.
- **Where each hypothesis enters** [proved, §8]: two-sidedness (the products f_{k+n} f_{−k}; for k ≥ 0, z^k is a
  counterexample), analyticity (the same products are analytic; the harmonic family z^k, z̄^{|k|} fails exactly there),
  the bound (Theorems A′/B).

No missing lemma remains for the natural version. Open refinements are listed in §8.6.

---

## 2. Preliminaries on almost periodic sequences

**Averages.** For a sequence x on I ∈ {ℤ, ℕ₀} put 𝔐_K(x) := (2K+1)^{-1} Σ_{|k|≤K} x_k if I = ℤ and
𝔐_K(x) := K^{-1} Σ_{0≤k<K} x_k if I = ℕ₀; M(x) := lim_{K→∞} 𝔐_K(x) when the limit exists, and
‖x‖_2 := (limsup_K 𝔐_K(|x|²))^{1/2}. A trigonometric polynomial is P = Σ_λ p_λ e_λ (finitely many λ ∈ 𝕋_λ).
Coefficients of a sequence: x_λ := M(x e_{−λ}) when this exists.

**(T) Trigonometric polynomials** [proved]. For λ ∈ 𝕋_λ ∖ {0}, j ∈ ℤ, L ≥ 1: |Σ_{k=j}^{j+L−1} e^{ikλ}| ≤ 2/|1 − e^{iλ}|.
Hence for a trigonometric polynomial P the window means L^{-1} Σ_{k=j}^{j+L−1} P(k) converge to p_0 uniformly in j ∈ ℤ,
and (for both kinds of averages) M(P e_{−λ}) = p_λ, M(P Q̄) = Σ_λ p_λ q̄_λ. (Geometric sum.)

**Lemma 2.1 (Parseval)** [proved]. Let x, y be sequences on I for which there are trigonometric polynomials P_N, Q_N with
‖x − P_N‖_2 → 0 and ‖y − Q_N‖_2 → 0. (This holds for every Bohr AP sequence, and for every bounded Weyl or Besicovitch AP
sequence by Lemma 7.1(a).) Then:
(i) M(x ȳ) exists; (ii) x_λ exists for every λ, the set {λ : x_λ ≠ 0} is countable and Σ_λ |x_λ|² = M(|x|²);
(iii) M(x ȳ) = Σ_λ x_λ ȳ_λ, the series converging absolutely.

*Proof.* Cauchy–Schwarz for the averages gives |𝔐_K(u v̄)| ≤ 𝔐_K(|u|²)^{1/2} 𝔐_K(|v|²)^{1/2}. Hence
limsup_K |𝔐_K(x ȳ) − 𝔐_K(P_N Q̄_N)| ≤ ‖x − P_N‖_2 ‖y‖_2 + ‖P_N‖_2 ‖y − Q_N‖_2 =: ε_N → 0 (‖y‖_2 < ∞, ‖P_N‖_2 bounded).
Since 𝔐_K(P_N Q̄_N) → M(P_N Q̄_N) by (T), both limsup_K and liminf_K of 𝔐_K(x ȳ) lie within ε_N of M(P_N Q̄_N); letting
N → ∞, M(P_N Q̄_N) converges and 𝔐_K(x ȳ) converges to the same limit: (i). With y = e_λ (Q_N = e_λ, ‖e_λ‖_2 = 1),
x_λ exists and |x_λ − (P_N)_λ| ≤ ‖x − P_N‖_2 for all λ. By (T), ‖((P_N)_λ − (P_{N′})_λ)_λ‖_{ℓ²(𝕋_λ)} = ‖P_N − P_{N′}‖_2,
so ((P_N)_λ)_λ is Cauchy in ℓ²(𝕋_λ); its ℓ²-limit equals the pointwise limit (x_λ)_λ, which therefore lies in ℓ² (countable
support), and Σ|x_λ|² = lim M(|P_N|²) = M(|x|²) by (i). Finally M(x ȳ) = lim M(P_N Q̄_N) = lim Σ_λ (P_N)_λ (Q̄_N)_λ
= Σ_λ x_λ ȳ_λ by ℓ²-convergence of both coefficient sequences: (iii). ∎

Bohr AP sequences on ℤ form a closed subalgebra AP(ℤ) of ℓ^∞(ℤ), stable under conjugation, translation k ↦ a_{k+n},
reflection k ↦ a_{−k} and multiplication by e_λ (true for trigonometric polynomials, and preserved by uniform limits).

**Corollary 2.2 (the squares of the coefficients)** [proved]. Let a ∈ AP(ℤ) and n ∈ ℤ. Then the mean
M_k(a_{k+n} a_{−k}) := lim_K (2K+1)^{-1} Σ_{|k|≤K} a_{k+n} a_{−k} exists and

  M_k(a_{k+n} a_{−k}) = Σ_λ a_λ² e^{inλ}   (absolutely convergent; Σ_λ |a_λ|² ≤ sup|a|²).   (2.1)

*Proof.* Put x_k := a_{k+n}, y_k := a_{−k}; both lie in AP(ℤ). By Lemma 2.1(iii) applied to x and ȳ,
M(xy) = Σ_λ x_λ \overline{(ȳ)_λ}, and (ȳ)_λ = M(ȳ e_{−λ}) = \overline{M(y e_λ)} = \overline{y_{−λ}}, so M(xy) = Σ_λ x_λ y_{−λ}.
Now (2K+1)^{-1} Σ_{|k|≤K} a_{k+n} e^{−ikλ} = e^{inλ}(2K+1)^{-1} Σ_{|j−n|≤K} a_j e^{−ijλ}, which differs from
e^{inλ} 𝔐_K(a e_{−λ}) by at most 2|n| sup|a|/(2K+1); so x_λ = e^{inλ} a_λ. And y_{−λ} = lim (2K+1)^{-1} Σ_{|k|≤K} a_{−k} e^{ikλ}
= lim (2K+1)^{-1} Σ_{|j|≤K} a_j e^{−ijλ} = a_λ exactly (j = −k). Hence M(xy) = Σ_λ e^{inλ} a_λ a_λ. ∎

(Numerical sanity check of (2.1), squares rather than moduli squared: `code_B_N231/identity_check_out.txt`, part (1),
agreement to 2·10^{-4} with K = 2·10^5 [numerical].)

**Lemma 2.3 (uniqueness)** [proved]. If u ∈ AP(ℤ) and u_λ = 0 for every λ, then u ≡ 0.

*Proof.* By Lemma 2.1, M(|u|²) = Σ|u_λ|² = 0. The sequence v := |u|² ≥ 0 is AP. Suppose v_{k_0} = η > 0. Take a
trigonometric polynomial P = Σ_{j=1}^J c_j e_{λ_j} with ‖v − P‖_∞ < η/6 and put δ := η/(6(1 + Σ_j |c_j|)). Every
τ ∈ B := {τ ∈ ℤ : max_j |e^{iτλ_j} − 1| < δ} satisfies sup_k |v_{k+τ} − v_k| ≤ η/3 + Σ_j |c_j| δ < η/2.
B is relatively dense: cover the compact set 𝕋^J by finitely many cells of diameter < δ in the metric
max_j |e^{is_j} − e^{it_j}|, and for each cell met by the orbit {(mλ_j)_j : m ∈ ℤ} fix one m_r in it; for every t ∈ ℤ the
point (tλ_j)_j lies in some cell r, so t − m_r ∈ B; hence every interval of length ℓ := max_r m_r − min_r m_r meets B.
Thus every interval of length ℓ + 1 contains some k = k_0 + τ, τ ∈ B, with v_k > η/2, and M(v) ≥ η/(2(ℓ + 2)) > 0,
a contradiction. ∎

**Lemma 2.4 (countable spectrum ⇒ continuous function on a metrizable group)** [proved]. Let Γ ⊂ 𝕋_λ be a countable
subgroup, K := Hom(Γ, 𝕋) with the topology of pointwise convergence (a closed subset of the countable product 𝕋^Γ, hence a
compact metrizable abelian group), and ι : ℤ → K, ι(k)(γ) := e^{ikγ}.
(i) ι(ℤ) is dense in K. (ii) If A ∈ C(K) then A∘ι ∈ AP(ℤ). (iii) If a ∈ AP(ℤ) and a_λ = 0 for all λ ∉ Γ, there is a
unique A ∈ C(K) with a = A∘ι; moreover sup_K |A| = sup_ℤ |a|, and a_{k_j} → A(x) whenever ι(k_j) → x in K.

*Proof.* (i) The closure H of ι(ℤ) is a closed subgroup. If H ≠ K, the compact group K/H has a nontrivial continuous
character, i.e. K has a nontrivial continuous character trivial on H. By Pontryagin duality the continuous characters of
K = Γ̂ (Γ discrete) are the evaluations x ↦ x(γ), γ ∈ Γ; triviality on ι(ℤ) means e^{ikγ} = 1 for all k, i.e. γ = 0,
the trivial character — a contradiction.
(ii) The span of the evaluations x ↦ x(γ) is a unital algebra closed under conjugation (x(γ)x(γ′) = x(γ+γ′),
\overline{x(γ)} = x(−γ)) which separates points; by Stone–Weierstrass it is dense in C(K), and a uniform approximation of
A on K by Σ c_γ x(γ) gives a uniform approximation of A∘ι on ℤ by Σ c_γ e_γ.
(iii) Let ι(k_j) → x. The translates a(· + k_j) form a totally bounded subset of ℓ^∞(ℤ) (true for a trigonometric
polynomial — a bounded subset of a finite-dimensional space — and inherited by uniform limits). Let u be the uniform limit
of a subsequence a(· + k_{j_s}). Then u ∈ AP(ℤ) and, M being continuous for the sup norm,
u_λ = lim_s M(a(· + k_{j_s}) e_{−λ}) = lim_s e^{ik_{j_s}λ} a_λ, which equals x(λ) a_λ for λ ∈ Γ and 0 for λ ∉ Γ (a_λ = 0).
These coefficients do not depend on the subsequence, so by Lemma 2.3 all subsequential limits coincide and a(· + k_j) → u
uniformly; in particular a_{k_j} → u(0) =: A(x). Interleaving two sequences converging to x shows that A(x) does not depend
on the choice of (k_j). Constant sequences give A∘ι = a, and |A| ≤ sup|a|. Continuity: if x_n → x, choose k_n with
d(ι(k_n), x_n) < 1/n and |a_{k_n} − A(x_n)| < 1/n (possible by the definition of A(x_n) and (i)); then ι(k_n) → x, so
a_{k_n} → A(x) and A(x_n) → A(x). Uniqueness of A follows from (i). ∎

---

## 3. Two lemmas (disc, torus) and the "no moving atoms" proposition

Fourier coefficients: for h ∈ L¹(𝕋), ĥ(j) := ∫ h ζ̄^j dm. For a complex Borel measure R on 𝕋 × 𝕋_λ (variables (ζ, λ)),
R̂(j, n) := ∫ ζ̄^j e^{−inλ} dR(ζ, λ). "h has vanishing negative coefficients" means ĥ(−p) = ∫ h ζ^p dm = 0 for all p ≥ 1.
Boundary functions: for g ∈ H^∞ fix the Borel representative g*(ζ) := lim_{N→∞} g((1 − 1/N)ζ) where the limit exists,
and 0 elsewhere; it agrees a.e. with the non-tangential limit, and (gh)* = g*h* wherever g* and h* are both given by limits.

**Lemma 3.1 (bounded pointwise limits)** [proved]. Let G_K ∈ H^∞ with ‖G_K‖_∞ ≤ C, and suppose G_K*(ζ) → g(ζ) for a.e.
ζ ∈ 𝕋. Then g ∈ L^∞ has vanishing negative coefficients; G := P[g] (Poisson integral) belongs to H^∞, G* = g a.e., and
G_K(z) → G(z) for every z ∈ 𝔻.

*Proof.* For p ≥ 1, ∫ G_K* ζ^p dm = (z^p G_K)(0) = 0 (Poisson/Cauchy representation of bounded analytic functions by
their boundary values). Dominated convergence (bound C) gives ∫ g ζ^p dm = 0. A bounded function with vanishing negative
coefficients has Poisson integral P[g](z) = Σ_{j≥0} ĝ(j) z^j, which is analytic and bounded by ‖g‖_∞, with boundary
function g a.e. (Fatou). Finally G_K(z) = ∫ G_K* P_z dm → ∫ g P_z dm = G(z) by dominated convergence. ∎

**Lemma 3.2 (fibrewise F. and M. Riesz theorem)** [proved]. Let R be a complex Borel measure on 𝕋 × 𝕋_λ such that
R̂(j, n) = 0 for all j ≤ −1 and all n ∈ ℤ. Let A ⊂ 𝕋 × 𝕋_λ be a Borel set whose horizontal sections
A^λ := {ζ ∈ 𝕋 : (ζ, λ) ∈ A} are m-null for every λ ∈ 𝕋_λ. Then |R|(A) = 0.

*Proof.* Let ν := |R| and τ := (π_λ)_# ν, where π_λ(ζ, λ) = λ. By the disintegration theorem for finite Borel measures
on a product of compact metric spaces (e.g. L. Ambrosio, N. Fusco, D. Pallara, *Functions of Bounded Variation and Free
Discontinuity Problems*, Thm. 2.28; or V. I. Bogachev, *Measure Theory* II, §10.6) there are Borel probability measures
σ_λ on 𝕋 (λ ∈ 𝕋_λ) such that λ ↦ ∫ F(ζ, λ) dσ_λ(ζ) is Borel and
  ∫ F dν = ∫_{𝕋_λ} ∫_𝕋 F(ζ, λ) dσ_λ(ζ) dτ(λ)   for every bounded Borel F on 𝕋 × 𝕋_λ.
Let h be a Borel version of dR/dν with |h| ≡ 1, and for p ≥ 1 put g_p(λ) := ∫_𝕋 ζ^p h(ζ, λ) dσ_λ(ζ) (Borel, |g_p| ≤ 1).
For every n ∈ ℤ, ∫ e^{−inλ} g_p(λ) dτ(λ) = ∫ ζ^p e^{−inλ} h dν = ∫ ζ^p e^{−inλ} dR = R̂(−p, n) = 0. So the complex measure
g_p dτ on 𝕋_λ has all Fourier coefficients zero, hence vanishes, i.e. g_p = 0 τ-a.e. Let Y₀ := {λ : g_p(λ) = 0 for all
p ≥ 1}; τ(𝕋_λ ∖ Y₀) = 0. For λ ∈ Y₀ the complex measure κ_λ := h(·, λ) σ_λ on 𝕋 satisfies ∫ ζ^p dκ_λ = 0 for all p ≥ 1.
By the F. and M. Riesz theorem (W. Rudin, *Real and Complex Analysis*, 3rd ed., Thm. 17.13; it holds for either sign
convention, since the reflected measure E ↦ κ_λ(Ē) has the Fourier coefficients of κ_λ with reversed indices)
κ_λ ≪ m, hence σ_λ = |κ_λ| ≪ m (|h| = 1). Therefore
ν(A) = ∫ σ_λ(A^λ) dτ(λ) = ∫_{Y₀} σ_λ(A^λ) dτ(λ) = 0, because m(A^λ) = 0 for every λ. ∎

*Comment.* Lemma 3.2 says that a measure on 𝕋² which is analytic in ζ (spectrum in the half-plane j ≥ 0) has
absolutely continuous conditional measures on the circles 𝕋 × {λ}; equivalently it is quasi-invariant under the rotations
(ζ, λ) ↦ (e^{it}ζ, λ). It is a special case of the de Leeuw–Glicksberg theorem on analytic measures on compact abelian
groups (K. de Leeuw, I. Glicksberg, Acta Math. 109 (1963)) and of F. Forelli's theorem on analytic and quasi-invariant
measures (Acta Math. 118 (1967)); the proof above is self-contained modulo the classical one-variable theorem. (Citation
details to be checked by the literature role.)

**Proposition 3.3 (analytic families of discrete measures have no moving atoms)** [proved]. For each ζ ∈ 𝕋 let ρ_ζ be a
purely atomic complex Borel measure on 𝕋_λ with ‖ρ_ζ‖ ≤ 1. Assume that for every n ∈ ℤ the function
ζ ↦ ρ̂_ζ(n) := ∫ e^{−inλ} dρ_ζ(λ) is Borel and has vanishing negative coefficients. Let b(ζ, λ) := ρ_ζ({λ}) and
Λ₀ := {λ ∈ 𝕋_λ : m{ζ : b(ζ, λ) ≠ 0} > 0}. Then Λ₀ is countable and, for m-a.e. ζ, ρ_ζ is concentrated on Λ₀.

*Proof.* (a) *b is Borel on 𝕋 × 𝕋_λ.* For any finite measure μ on 𝕋_λ,
(2N+1)^{-1} Σ_{|n|≤N} μ̂(n) e^{inλ} = ∫ D_N(λ − t)/(2N+1) dμ(t) with D_N(s) = Σ_{|n|≤N} e^{ins}; since
|D_N(s)/(2N+1)| ≤ 1, D_N(0)/(2N+1) = 1 and |D_N(s)| ≤ 1/|sin(s/2)| for s ≠ 0, dominated convergence gives the limit μ({λ}).
Hence b = lim_N (2N+1)^{-1} Σ_{|n|≤N} ρ̂_ζ(n) e^{inλ} pointwise on 𝕋 × 𝕋_λ, a limit of Borel functions.
(b) *Λ₀ is countable.* For every finite Φ ⊂ 𝕋_λ, Σ_{λ∈Φ} ∫ |b(ζ, λ)| dm(ζ) ≤ ∫ ‖ρ_ζ‖ dm ≤ 1, so for each q ≥ 1 at most q
points λ have ∫|b(·, λ)| dm > 1/q; Λ₀ is the union over q of these finite sets.
(c) *The measure R.* For F ∈ C(𝕋 × 𝕋_λ) the function ζ ↦ ∫ F(ζ, λ) dρ_ζ(λ) is Borel (for F = ζ^p e^{−inλ} it equals
ζ^p ρ̂_ζ(n); trigonometric polynomials are uniformly dense in C(𝕋²) and uniform limits of Borel functions are Borel) and
bounded by ‖F‖_∞. By the Riesz representation theorem there is a complex Borel measure R on 𝕋 × 𝕋_λ with
∫ F dR = ∫_𝕋 ∫ F(ζ, λ) dρ_ζ(λ) dm(ζ) for all continuous F. The class of bounded Borel F for which ζ ↦ ∫ F(ζ, ·) dρ_ζ is
Borel and this identity holds is a vector space containing C(𝕋²) and closed under bounded pointwise convergence (dominated
convergence in each ρ_ζ, then in m and in R); by the functional monotone class theorem it contains all bounded Borel F.
Since ρ_ζ is purely atomic, ∫ F(ζ, ·) dρ_ζ = Σ_λ F(ζ, λ) b(ζ, λ). Also
R̂(j, n) = ∫ ζ̄^j ρ̂_ζ(n) dm(ζ) = 0 for j ≤ −1, by hypothesis.
(d) *Conclusion.* G := {(ζ, λ) : λ ∉ Λ₀, b(ζ, λ) ≠ 0} is Borel by (a), (b). Its sections are G^λ = ∅ for λ ∈ Λ₀ and
G^λ = {ζ : b(ζ, λ) ≠ 0}, an m-null set, for λ ∉ Λ₀. By Lemma 3.2, |R|(G) = 0. Apply (c) to the bounded Borel function
F := 1_G · \overline{b}/|b| (:= 0 off G):
  0 = ∫ F dR = ∫_𝕋 Σ_{λ ∉ Λ₀} |b(ζ, λ)| dm(ζ).
Hence for a.e. ζ, b(ζ, λ) = 0 for every λ ∉ Λ₀, i.e. the purely atomic measure ρ_ζ is concentrated on Λ₀. ∎

*Sanity check.* The single moving atom ρ_ζ = δ_{arg ζ} has ρ̂_ζ(1) = ζ̄, which has the negative coefficient 1 at
j = −1 — the hypothesis fails, as it must. Conversely, let w ∈ H^∞ with 0 < ‖w‖_∞ ≤ 1 and θ : 𝕋 → 𝕋_λ Borel such that
w* e^{−inθ} has vanishing negative coefficients for every n ∈ ℤ. Proposition 3.3 for ρ_ζ = w*(ζ) δ_{θ(ζ)} gives θ ∈ Λ₀
a.e. (w* ≠ 0 a.e.). Moreover b(·, λ) = w* 1_{θ=λ} has vanishing negative coefficients (it is the bounded pointwise limit in
part (a)), and a function in H^∞ whose boundary values vanish on a set of positive measure is 0; so for each λ either
m{θ ≠ λ} = 0 or m{θ = λ} = 0. Hence θ is a.e. constant: a single analytically moving frequency is impossible, which is the
elementary divisibility argument in measure-theoretic form.

---

## 4. Theorem 1: analyticity forces the boundary spectra into one countable set

**Theorem 1** [proved]. Let g_k ∈ H^∞ (k ∈ ℤ) with ‖g_k‖_∞ ≤ 1, and suppose that for a.e. ζ ∈ 𝕋 the sequence
a^ζ := (g_k*(ζ))_{k∈ℤ} is Bohr AP. For such ζ let a(ζ, λ) := M(a^ζ e_{−λ}) be its Bohr coefficients. Then
Λ₀ := {λ ∈ 𝕋_λ : m{ζ : a(ζ, λ) ≠ 0} > 0} is countable and spec(a^ζ) := {λ : a(ζ, λ) ≠ 0} ⊂ Λ₀ for a.e. ζ.

*Proof.* *Step 0 (a good set).* Let E ⊂ 𝕋 be a Borel set with m(E) = 1 such that for ζ ∈ E all limits defining g_k*(ζ)
exist and a^ζ ∈ AP(ℤ). (The exceptional set is contained in a Borel null set, since Lebesgue null sets are.) For ζ ∉ E put
a(ζ, ·) := 0. Note |g_k*| ≤ 1 on E.

*Step 1 (measurability).* F_K(ζ, λ) := 1_E(ζ)(2K+1)^{-1} Σ_{|k|≤K} g_k*(ζ) e^{−ikλ} is Borel on 𝕋 × 𝕋_λ, and
F_K(ζ, λ) → a(ζ, λ) for all (ζ, λ) (Lemma 2.1(ii) for ζ ∈ E). So a is Borel; in particular each ζ ↦ a(ζ, λ) is Borel.

*Step 2 (the analytic functions c_n).* For ζ ∈ E and n ∈ ℤ define c_n(ζ) := M_k(a^ζ_{k+n} a^ζ_{−k}) (exists by Corollary
2.2), and c_n := 0 off E. By (2.1),
  c_n(ζ) = Σ_λ a(ζ, λ)² e^{inλ}   (ζ ∈ E),   Σ_λ |a(ζ, λ)|² ≤ 1.   (4.1)
On the other hand, for ζ ∈ E, c_n(ζ) = lim_K G_{K,n}*(ζ), where
  G_{K,n} := (2K+1)^{-1} Σ_{|k|≤K} g_{k+n} g_{−k} ∈ H^∞,   ‖G_{K,n}‖_∞ ≤ 1,
because G_{K,n}* = (2K+1)^{-1} Σ_{|k|≤K} g_{k+n}* g_{−k}* on E. By Lemma 3.1, **c_n has vanishing negative coefficients
for every n ∈ ℤ** (positive and negative n). This is the only place where analyticity is used, and it uses that the index
set is all of ℤ (the factor g_{−k}).

*Step 3 (apply Proposition 3.3).* For ζ ∈ E let ρ_ζ := Σ_λ a(ζ, λ)² δ_λ, and ρ_ζ := 0 for ζ ∉ E. Each ρ_ζ is a purely
atomic complex measure with ‖ρ_ζ‖ = Σ_λ |a(ζ, λ)|² ≤ 1, and by (4.1) ρ̂_ζ(n) = Σ_λ a(ζ, λ)² e^{−inλ} = c_{−n}(ζ), which is
Borel and has vanishing negative coefficients (Step 2). Its atoms are b(ζ, λ) = a(ζ, λ)², and b(ζ, λ) ≠ 0 ⟺ a(ζ, λ) ≠ 0,
so the set Λ₀ of Proposition 3.3 is the Λ₀ of the theorem. Proposition 3.3 gives: Λ₀ is countable and for a.e. ζ the
measure ρ_ζ is concentrated on Λ₀, i.e. a(ζ, λ) = 0 for all λ ∉ Λ₀. ∎

*Why the squares.* The natural object Σ_λ |a(ζ, λ)|² δ_λ (spectral measure of a^ζ) has Fourier coefficients
M_k(a^ζ_{k+n} \overline{a^ζ_k}), which involve conjugates and are not analytic in ζ. The pairing of k + n with −k
(instead of with k) replaces |a_λ|² by a_λ² and keeps everything analytic, at the price of needing the negative indices.

---

## 5. Theorem A: the natural version has a positive answer

**Theorem A** [proved]. Let f_k ∈ H^∞ (k ∈ ℤ) with sup_k ‖f_k‖_∞ ≤ C < ∞, and suppose (f_k*(ζ))_{k∈ℤ} is Bohr AP for
a.e. ζ ∈ 𝕋. Let Λ₀ be the countable set of Theorem 1 (applied to f_k/C). Then:
(a) the map k ↦ f_k* is a Bohr AP sequence with values in L^p(𝕋), for every 1 ≤ p < ∞;
(b) for every r < 1, k ↦ f_k|_{\{|z|≤r\}} is a Bohr AP sequence in C({|z| ≤ r});
(c) for every z ∈ 𝔻, (f_k(z))_{k∈ℤ} is Bohr AP, with Bohr coefficients ∫ a(ζ, λ) P_z(ζ) dm(ζ), hence spectrum ⊂ Λ₀.
In particular, for f_k ∈ A(𝔻) with sup_k ‖f_k‖_∞ < ∞ and (f_k(ζ))_{k∈ℤ} AP for every ζ ∈ 𝕋, the sequence (f_k(0))_{k∈ℤ}
is almost periodic: **Problem N231 (natural version) has a positive answer.**

Here an X-valued sequence u (X a Banach space) is Bohr AP if its translates {u(· + n) : n ∈ ℤ} form a relatively compact
subset of ℓ^∞(ℤ; X) (Bochner's definition; for X = ℂ it agrees with the definition of §1, see e.g. [Bes, Ch. I]); a
bounded linear map T : X → Y maps X-valued AP sequences to Y-valued AP sequences (it maps relatively compact sets of
translates to relatively compact sets).

*Proof.* WLOG C = 1. By Theorem 1 there is a Borel set E′ ⊂ 𝕋 of full measure such that for ζ ∈ E′ the sequence
a^ζ = (f_k*(ζ))_k is AP, |a^ζ| ≤ 1, and a(ζ, λ) = 0 for λ ∉ Λ₀. Let Γ be the (countable) subgroup of 𝕋_λ generated by Λ₀,
and K, ι as in Lemma 2.4. For ζ ∈ E′ let A^ζ ∈ C(K) be the function with a^ζ = A^ζ ∘ ι (Lemma 2.4(iii)); |A^ζ| ≤ 1.
For ζ ∉ E′ put A^ζ := 0.

*Measurability.* Fix x ∈ K and choose k_j ∈ ℤ with ι(k_j) → x (Lemma 2.4(i); K is metrizable). By Lemma 2.4(iii),
A^ζ(x) = lim_j f_{k_j}*(ζ) for ζ ∈ E′, so ζ ↦ A^ζ(x) is Borel.

*Continuity in L^p.* Define 𝒜 : K → L^p(𝕋), 𝒜(x) := [ζ ↦ A^ζ(x)]. If x_n → x in K, then A^ζ(x_n) → A^ζ(x) for every ζ
and |A^ζ| ≤ 1, so 𝒜(x_n) → 𝒜(x) in L^p by dominated convergence. Thus 𝒜 is continuous, hence uniformly continuous
(K compact group): for ε > 0 there is a neighbourhood U of 0 in K with ‖𝒜(x + y) − 𝒜(x)‖_p < ε for all x ∈ K, y ∈ U.
Moreover 𝒜(ι(k)) = f_k* in L^p (equality on E′).

(a) The map Y : K → ℓ^∞(ℤ; L^p), Y(y) := (𝒜(ι(k) + y))_{k∈ℤ}, is continuous by uniform continuity of 𝒜, so Y(K) is
compact. The translate (f*_{k+n})_k equals (𝒜(ι(k) + ι(n)))_k = Y(ι(n)) ∈ Y(K). Hence the translates are relatively
compact: k ↦ f_k* is AP in L^p.
(b), (c) The maps L¹(𝕋) → C({|z| ≤ r}), φ ↦ P[φ]|_{\{|z|≤r\}}, and L¹(𝕋) → ℂ, φ ↦ ∫ φ P_z dm, are bounded (norms
≤ (1+r)/(1−r), (1+|z|)/(1−|z|)), and P[f_k*] = f_k. Apply them to the L¹-valued AP sequence of (a). For the coefficients:
(2K+1)^{-1} Σ_{|k|≤K} f_k(z) e^{−ikλ} = ∫ F_K(ζ, λ) P_z(ζ) dm(ζ) → ∫ a(ζ, λ) P_z(ζ) dm(ζ) by dominated convergence; this
vanishes for λ ∉ Λ₀ because a(·, λ) = 0 a.e. for such λ. ∎

*Remark 5.1 (a shorter route to the centre only)* [proved]. For z = 0 one can skip (a): G(x) := ∫ A^ζ(x) dm(ζ) is
continuous on K by dominated convergence and G(ι(k)) = f_k(0), so (f_k(0))_k = G∘ι is AP by Lemma 2.4(ii). Equivalently,
in the language of the openness block (`catalog/openness/W001_unsolved_page.md`, W001-Q3, which reduces the question to
exactly this point): ζ ↦ a^ζ is a bounded, Borel, separably valued map into AP_{Λ₀}(ℤ), whose Bochner integral is
(f_k(0))_k. Theorem 1 removes the "key difficulty" recorded there (boundary spectra filling an uncountable set).

---

## 6. The sharp majorant condition: Theorems A′ and B

**Theorem A′** [proved]. Let f_k ∈ H^∞ (k ∈ ℤ), not necessarily uniformly bounded. Suppose (f_k*(ζ))_{k∈ℤ} is Bohr AP for
a.e. ζ ∈ 𝕋 and M(ζ) := sup_k |f_k*(ζ)| satisfies ∫ log⁺ M dm < ∞. Then (f_k(z))_{k∈ℤ} is Bohr AP for every z ∈ 𝔻.

*Proof.* M is Borel (a countable supremum) and finite a.e. (AP sequences are bounded).
*Step 1 (the spectra are countable).* Let w be the outer function with log|w*| = −log⁺ M a.e., i.e.
w(z) := exp(−∫ (ζ+z)/(ζ−z) log⁺M(ζ) dm(ζ)); then w ∈ H^∞, |w| ≤ 1, and |w*| = min(1, 1/M) a.e. (standard properties of
outer functions, e.g. J. B. Garnett, *Bounded Analytic Functions*, Ch. II §4). Put g_k := w f_k ∈ H^∞. Then
|g_k*| = |w*| |f_k*| ≤ min(1, 1/M)·M ≤ 1 a.e., so ‖g_k‖_∞ ≤ 1, and for a.e. ζ the sequence (g_k*(ζ))_k = w*(ζ)·a^ζ is AP.
By Theorem 1 there is a countable Λ₀ with spec(w*(ζ) a^ζ) ⊂ Λ₀ for a.e. ζ. Since w*(ζ) ≠ 0 a.e. and
spec(c·a) = spec(a) for c ≠ 0, spec(a^ζ) ⊂ Λ₀ for a.e. ζ.
*Step 2 (Jensen replaces dominated convergence).* Let Γ, K, ι be as in Lemma 2.4 (Γ generated by Λ₀) and, for ζ in a
Borel set E′ of full measure, A^ζ ∈ C(K) with a^ζ = A^ζ∘ι. Claim: if ι(k_j) → x and ι(k′_j) → x in K, then
f_{k_j}(0) − f_{k′_j}(0) → 0. Indeed ψ_j := f_{k_j} − f_{k′_j} ∈ H^∞ has ψ_j*(ζ) = A^ζ(ι(k_j)) − A^ζ(ι(k′_j)) → 0 for
ζ ∈ E′ (Lemma 2.4(iii)) and |ψ_j*| ≤ 2M a.e. If |ψ_j(0)| ≥ δ > 0 along a subsequence, Jensen's inequality
(log|ψ(0)| ≤ ∫ log|ψ*| dm for ψ ∈ H^∞, ψ ≢ 0) gives along it
  log δ ≤ ∫ log⁺|ψ_j*| dm − ∫ log⁻|ψ_j*| dm ≤ log 2 + ∫ log⁺M dm − ∫ log⁻|ψ_j*| dm,
while log⁻|ψ_j*| → +∞ a.e., so ∫ log⁻|ψ_j*| dm → +∞ by Fatou's lemma — a contradiction.
*Step 3 (conclusion at 0).* By the claim (interleave sequences), B(x) := lim_j f_{k_j}(0) exists for every sequence with
ι(k_j) → x and does not depend on the sequence; constant sequences give B(ι(k)) = f_k(0). B is continuous on K: if
x_n → x, choose k_n with d(ι(k_n), x_n) < 1/n and |f_{k_n}(0) − B(x_n)| < 1/n; then ι(k_n) → x, so B(x_n) → B(x).
By Lemma 2.4(ii), (f_k(0))_k = B∘ι is AP.
*Step 4 (other points).* For z ∈ 𝔻 let φ(u) := (u + z)/(1 + z̄u). Then f_k∘φ ∈ H^∞, (f_k∘φ)* = f_k*∘φ a.e. on 𝕋,
φ|_𝕋 is a diffeomorphism preserving null sets, and ∫ log⁺(M∘φ) dm = ∫ log⁺M · P_z dm ≤ ((1+|z|)/(1−|z|)) ∫ log⁺M dm.
Steps 1–3 for (f_k∘φ)_k give that (f_k(z))_k = ((f_k∘φ)(0))_k is AP. ∎

*Remark 6.1.* The same proof works for f_k in the Smirnov class N⁺: then g_k = w f_k ∈ N⁺ has bounded boundary values,
hence g_k ∈ H^∞ by Smirnov's theorem, and Jensen's inequality holds in N⁺. [proved modulo these two classical facts]

**Theorem B (the log⁺ condition is sharp)** [proved]. Let Φ : [0, ∞) → [0, ∞) be nondecreasing with Φ(t)/t → 0 as
t → ∞. There are f_k ∈ A(𝔻) (k ∈ ℤ) such that (f_k(ζ))_{k∈ℤ} is limit-periodic (hence Bohr AP) for every ζ ∈ 𝕋,
  ∫ Φ(log⁺ sup_k |f_k(ζ)|) dm(ζ) < ∞,
and (f_k(0))_{k∈ℤ} = (1 − δ_{k0})_k is not Bohr AP. With φ_l(0) = 2^l instead of 1 one gets instead
‖(f_k(0))_k‖_B = ∞, so the centre sequence is not even Besicovitch AP (and neither is its restriction to k ≥ 0).

*Proof.* This is the construction of Theorem thm:ap / Proposition prop:apmean of the paper with arc lengths tuned to Φ.
Let s ∈ {0, log 2} (s = 0 for the first statement, s = log 2 for the second) and β := 1 + s. For l ≥ 1 choose
μ_l ∈ (0, 4^{−l}] so small that
  μ_l Φ(2βl/μ_l) ≤ 2^{−l};   (6.1)
possible because μ Φ(2βl/μ) = 2βl·Φ(t)/t with t = 2βl/μ → ∞ as μ → 0. Let J_l := {e^{iθ} : 2π·2^{−l} ≤ θ ≤ 2π(2^{−l} + μ_l)},
pairwise disjoint closed arcs (2^{−l} + μ_l < 2^{−l+1}) with m(J_l) = μ_l. Let ψ_l ∈ C^∞(𝕋), 0 ≤ ψ_l ≤ 1, supp ψ_l ⊂ J_l,
ψ_l = 1 on the middle half of J_l, so ∫ψ_l dm ≥ μ_l/2. Put h_l := −l + c_l ψ_l with c_l := l(1 + s)/∫ψ_l dm ≤ 2βl/μ_l.
Then h_l is smooth, h_l = −l off J_l, ∫ h_l dm = ls, and h_l ≤ 2βl/μ_l. As in Lemma lem:outer of the paper,
φ_l := e^{F_l} with F_l(z) := ĥ_l(0) + 2 Σ_{n≥1} ĥ_l(n) z^n lies in A(𝔻) (Σ|ĥ_l(n)| < ∞ for smooth h_l),
Re F_l = h_l on 𝕋, so |φ_l| = e^{h_l} on 𝕋, and φ_l(0) = e^{ĥ_l(0)} = e^{ls} ∈ {1, 2^l}. Set f_0 := 0 and f_k := φ_{ν(k)+1} for k ≠ 0 (ν = 2-adic valuation).
*Boundary.* The proof of Theorem thm:ap of the paper uses only |φ_l| = e^{−l} off J_l and disjointness of the J_l; it gives
that (f_k(ζ))_k is limit-periodic for every ζ ∈ 𝕋. (Each ζ lies in at most one J_{l_0}; for M ≥ l_0 the 2^M-periodic
sequence S_M (= f_k(ζ) if 2^M ∤ k, 0 if 2^M | k) satisfies sup_k |f_k(ζ) − S_M(k)| ≤ e^{−M−1}.)
*Majorant.* sup_k |f_k(ζ)| = sup_l e^{h_l(ζ)}. If ζ ∈ J_l this is ≤ e^{2βl/μ_l} (the other factors are < 1); if ζ lies in
no J_l it is < 1. Hence log⁺ sup_k |f_k| ≤ Σ_l (2βl/μ_l) 1_{J_l}, and by monotonicity of Φ and (6.1)
∫ Φ(log⁺ sup_k |f_k|) dm ≤ Φ(0) + Σ_l μ_l Φ(2βl/μ_l) ≤ Φ(0) + 1.
*Centre.* For s = 0, f_k(0) = 1 − δ_{k0}, not AP by Lemma lem:ap(b) of the paper. For s = log 2, f_k(0) = 2^{ν(k)+1}
(k ≠ 0) and the computation in the proof of Proposition prop:apmean gives ‖b‖_B = ∞ for every b agreeing with it on k ≥ 1. ∎

*Consistency.* By Theorem A′ any such example must have ∫ log⁺ sup_k|f_k| dm = ∞; here indeed
∫_{J_l} log⁺|φ_l| dm ≥ ∫_{J_l} h_l dm = ls + l(1 − μ_l) (because ∫ h_l dm = ls and h_l = −l off J_l), the J_l are
disjoint, and Σ_l l(1 − μ_l) = ∞. (Numerical check of (6.1) for Φ(t) = t/log(e + t) and s = 0, l ≤ 12: `code_B_N231/identity_check_out.txt`,
part (3) [numerical].)

---

## 7. Weyl and Besicovitch versions (side targets): positive, and analyticity is not needed

**Seminorms.** On ℤ: ‖a‖_B, ‖a‖_W as in the paper. On ℕ₀ (intrinsic one-sided versions):
‖a‖_{B,+} := limsup_K K^{-1} Σ_{0≤k<K} |a_k|, ‖a‖_{W,+} := limsup_L sup_{j≥0} L^{-1} Σ_{k=j}^{j+L−1} |a_k|.
Quadratic versions ‖·‖_{B²}, ‖·‖_{W²}: same with |a_k|², then the square root. A sequence is B-AP (W-AP; B⁺-AP,
W⁺-AP on ℕ₀) if inf_P ‖a − P‖ = 0 over trigonometric polynomials P. By Cauchy–Schwarz ‖·‖_B ≤ ‖·‖_{B²}, ‖·‖_W ≤ ‖·‖_{W²};
and ‖·‖_{B} ≤ ‖·‖_{W}, ‖·‖_{B²} ≤ ‖·‖_{W²} (a symmetric or initial average is one window average).

**Lemma 7.1** [proved]. Let I ∈ {ℤ, ℕ₀} with the corresponding seminorms.
(a) If sup|a| ≤ C, then a is B-AP (W-AP) iff for every ε > 0 there is a trigonometric polynomial Q with ‖Q‖_∞ ≤ C + ε and
‖a − Q‖_{B²} < ε (resp. ‖a − Q‖_{W²} < ε).
(b) If a is W-AP, the window means L^{-1} Σ_{k=j}^{j+L−1} a_k converge as L → ∞, uniformly in the admissible j, to a
limit M(a); if a is B-AP, M(a) = lim_K 𝔐_K(a) exists.
(c) Bounded W-AP (B-AP) sequences form an algebra, closed under conjugation and multiplication by e_λ.
(d) Lemma 2.1 applies to bounded W-AP and B-AP sequences (with the averages 𝔐_K of I).

*Proof.* (a) "If" is Cauchy–Schwarz. "Only if": take P with ‖a − P‖_B < η. Write P(k) = q(kλ_1, …, kλ_J) with q a
trigonometric polynomial on 𝕋^J, let r : ℂ → D̄(0, C) be the nearest-point retraction (1-Lipschitz, identity on D̄(0, C)),
and approximate r∘q uniformly on 𝕋^J within η by a trigonometric polynomial q̃ (Fejér); Q(k) := q̃(kλ_1, …, kλ_J) is a
trigonometric polynomial with ‖Q‖_∞ ≤ C + η and ‖r∘P − Q‖_∞ ≤ η. Since a takes values in D̄(0, C),
|a − r∘P| = |r∘a − r∘P| ≤ |a − P| and |a − r∘P| ≤ 2C, so ‖a − r∘P‖²_{B²} ≤ 2C‖a − P‖_B < 2Cη and
‖a − Q‖_{B²} < (2Cη)^{1/2} + η. Same for W.
(b) For trigonometric polynomials this is (T). If ‖a − P‖_W < ε, then for L ≥ L_0 every window mean of a is within ε of
the corresponding window mean of P, and those converge uniformly to p_0; so the window means of a are uniformly Cauchy
(oscillation ≤ 4ε for large L). Same for B with 𝔐_K.
(c) For bounded x, y and Q as in (a) for y: |xy − PQ| ≤ sup|x|·|y − Q| + (C_y + ε)|x − P|. Conjugation and e_λ are clear.
(d) Lemma 2.1 needs ‖x − P_N‖_2 → 0 for the averages 𝔐_K of I; ‖·‖_2 = ‖·‖_{B²} ≤ ‖·‖_{W²}, and (a) applies. ∎

**Theorem C** [proved]. Let (Ω, 𝓕, P) be a probability space, I ∈ {ℤ, ℕ₀}, and for ω ∈ Ω let a^ω = (a^ω_k)_{k∈I} with
|a^ω_k| ≤ 1 and ω ↦ a^ω_k measurable for every k. Put b_k := ∫ a^ω_k dP(ω).
(i) If a^ω is Besicovitch AP for P-a.e. ω, then b is Besicovitch AP.
(ii) If a^ω is Weyl AP for P-a.e. ω, then b is Weyl AP.
(For I = ℕ₀ in the intrinsic sense B⁺/W⁺.) Moreover b_λ = ∫ a(ω, λ) dP(ω), where a(ω, λ) := M(a^ω e_{−λ}), and
spec(b) ⊂ Λ₀ := {λ : P{a(·, λ) ≠ 0} > 0}, a countable set.

*Proof.* We give the Weyl case; for Besicovitch replace the windows [j, j+L) by the averages 𝔐_K and drop the sup over j.
Let N ∈ 𝓕 be P-null with a^ω W-AP for ω ∈ Ω′ := Ω ∖ N. For ω ∈ Ω′, a(ω, λ) exists (Lemma 7.1(b, c)) and is measurable in ω
(a limit of measurable functions); put a(ω, ·) := 0 on N.
*Step 1.* By Lemma 2.1(ii), Σ_λ |a(ω, λ)|² ≤ 1; exactly as in Proposition 3.3(b), Λ₀ is countable. Enumerate
Λ₀ = {λ_1, λ_2, …} and let F_n := {λ_1, …, λ_n} (F_n = Λ₀ once n ≥ |Λ₀|).
*Step 2 (frequencies outside Λ₀ do not interact).* For ω, ω′ ∈ Ω′ let S(ω, ω′) := M(a^ω \overline{a^{ω′}})
= Σ_λ a(ω, λ) \overline{a(ω′, λ)} (Lemma 2.1(iii), 7.1(d)) and D(ω, ω′) := S(ω, ω′) − Σ_{λ∈Λ₀} a(ω, λ) \overline{a(ω′, λ)}.
Both are 𝓕⊗𝓕-measurable (S is a pointwise limit of finite sums of products of measurable functions; the second term is a
countable absolutely convergent sum). For fixed ω ∈ Ω′, D(ω, ω′) = Σ_{λ ∈ spec(a^ω) ∖ Λ₀} a(ω, λ) \overline{a(ω′, λ)}, so
{ω′ : D(ω, ω′) ≠ 0} ⊂ ⋃_{λ ∈ spec(a^ω) ∖ Λ₀} {ω′ : a(ω′, λ) ≠ 0}, a countable union of P-null sets. By Tonelli, D = 0
P⊗P-a.e.
*Step 3 (approximation).* Fix n, let β_λ := ∫ a(ω, λ) dP(ω) and P_n := Σ_{λ∈F_n} β_λ e_λ. For ω ∈ Ω′ put
x^ω := a^ω − Σ_{λ∈F_n} a(ω, λ) e_λ (bounded by 1 + n, W-AP, coefficients a(ω, λ) 1[λ ∉ F_n]); x^ω := 0 on N. Then
b_k − P_n(k) = ∫ x^ω_k dP(ω). For every admissible window [j, j+L), by Fubini (finite sums, bounded integrands),
  L^{-1} Σ_{k=j}^{j+L−1} |b_k − P_n(k)|² = ∫∫ W_{j,L}(ω, ω′) dP(ω) dP(ω′),  W_{j,L} := L^{-1} Σ_{k=j}^{j+L−1} x^ω_k \overline{x^{ω′}_k}.
For ω, ω′ ∈ Ω′ the sequence x^ω \overline{x^{ω′}} is bounded W-AP (Lemma 7.1(c)) with mean
S_n(ω, ω′) := Σ_{λ ∉ F_n} a(ω, λ) \overline{a(ω′, λ)} (Lemma 2.1(iii)); by Lemma 7.1(b),
δ_L(ω, ω′) := sup_j |W_{j,L}(ω, ω′) − S_n(ω, ω′)| → 0 as L → ∞; δ_L is measurable (countable sup) and ≤ 2(1 + n)².
Hence sup_j L^{-1} Σ_{k=j}^{j+L−1} |b_k − P_n(k)|² ≤ ∫∫ |S_n| + ∫∫ δ_L, and ∫∫ δ_L → 0 by dominated convergence.
By Step 2, for P⊗P-a.e. (ω, ω′), S_n(ω, ω′) = Σ_{λ∈Λ₀∖F_n} a(ω, λ) \overline{a(ω′, λ)}, so |S_n(ω, ω′)| ≤ r_n(ω) r_n(ω′) with
r_n(ω) := (Σ_{λ∈Λ₀∖F_n} |a(ω, λ)|²)^{1/2} ≤ 1. Therefore ‖b − P_n‖²_{W²} ≤ (∫ r_n dP)². For each ω, r_n(ω) → 0 (tail of a
convergent series), so ∫ r_n dP → 0, and ‖b − P_n‖_W ≤ ‖b − P_n‖_{W²} → 0.
*Coefficients.* 𝔐_K(b e_{−λ}) = ∫ 𝔐_K(a^ω e_{−λ}) dP(ω) → ∫ a(ω, λ) dP(ω) by dominated convergence; this is 0 for λ ∉ Λ₀. ∎

*Remark.* Theorem C fails for Bohr almost periodicity: Ω = 𝕋, a^ζ = (ζ^k)_{k∈ℤ} gives b = (δ_{k0})_k. Consistently,
δ_{k0} is Weyl AP (‖δ_{·0}‖_W = 0). The proof uses only the Hilbert-space structure of the mean M(x ȳ); for Bohr's
sup-norm there is no such structure, and Theorem A needs analyticity instead.

**Lemma 7.2 (one-sided definitions agree for bounded sequences)** [proved]. Let a be a bounded sequence on ℕ₀.
(i) If a is the restriction of a two-sided W-AP (B-AP) sequence ã, then a is W⁺-AP (B⁺-AP).
(ii) If a is W⁺-AP (B⁺-AP), then a is the restriction of a two-sided W-AP (B-AP) sequence.

*Proof.* (i) ‖a − P‖_{W,+} ≤ ‖ã − P‖_W (fewer windows), and K^{-1} Σ_{0≤k<K} |x_k| ≤ ((2K+1)/K)(2K+1)^{-1} Σ_{|k|≤K} |x_k|
gives ‖a − P‖_{B,+} ≤ 2‖ã − P‖_B.
(ii, Weyl) Take trigonometric polynomials P_i with ‖a − P_i‖_{W,+} < 2^{−i} (i ≥ 1). Choose integers 0 = T_0 < T_1 < …
with T_i ≥ 2T_{i−1} + 1 and sup_{k∈ℤ} |P_r(k + T_i) − P_r(k)| ≤ 2^{−i} for all r ≤ i (the set of such T is relatively
dense by the argument in the proof of Lemma 2.3, hence unbounded). Define ã_k := a_k for k ≥ 0 and ã_k := a_{k+T_i} for
−T_i ≤ k < −T_{i−1} (block i); then 0 ≤ k + T_i < T_i − T_{i−1} and ã is bounded. Fix r; let y := |a − P_r| on ℕ₀,
x := |ã − P_r| on ℤ, C := sup|a| + ‖P_r‖_∞. Given ε > 0 take L_0 with L′^{-1} Σ_{k=j}^{j+L′−1} y_k ≤ ‖a − P_r‖_{W,+} + ε for
all L′ ≥ L_0, j ≥ 0, and i_0 ≥ r with T_i − T_{i−1} ≥ L_0 for i > i_0. For k in block i > i_0: x_k ≤ y_{k+T_i} + 2^{−r}.
A window Q = [j, j+L) splits into Q ∩ [−T_{i_0}, 0), Q ∩ [0, ∞) and the pieces Q ∩ block_i (i > i_0), all intervals; all
block pieces except at most the first and the last are whole blocks, of length ≥ L_0. A piece Π of length ≥ L_0 in
[0, ∞) has Σ_Π x ≤ |Π|(‖a − P_r‖_{W,+} + ε); in block i > i_0, Π + T_i is a window in [0, ∞) of the same length, so
Σ_Π x ≤ |Π|(‖a − P_r‖_{W,+} + ε + 2^{−r}). At most three pieces have length < L_0 (total ≤ 3CL_0), and
Q ∩ [−T_{i_0}, 0) contributes ≤ CT_{i_0}. So L^{-1} Σ_Q x ≤ ‖a − P_r‖_{W,+} + ε + 2^{−r} + C(3L_0 + T_{i_0})/L uniformly in j,
whence ‖ã − P_r‖_W ≤ 2^{1−r} + ε. Thus ã is W-AP.
(ii, Besicovitch) Take P_i with ‖a − P_i‖_{B,+} < 2^{−i}. For r ≤ i, |P_i − P_r| is Bohr AP, so its window means converge
uniformly (Lemma 7.1(b)) to M(|P_i − P_r|) ≤ ‖P_i − a‖_{B,+} + ‖a − P_r‖_{B,+} < 2^{−i} + 2^{−r}. Choose L_i such that every
window of length ≥ L_i has mean of |P_i − P_r| at most 3·2^{−r}, for all r ≤ i; let C_i := max_{r≤i} sup|P_i − P_r|.
Choose 0 = T_0 < T_1 < … with T_i ≥ T_{i−1} + L_i and T_i ≥ 2^{i+1} C_{i+1} L_{i+1}. Put ã_k := a_k (k ≥ 0) and
ã_k := P_i(k) for −T_i ≤ k < −T_{i−1}. Fix r and let x := |ã − P_r|. For large K let i_K be the block containing −K
(i_K → ∞, so i_K > r). The blocks i < r contribute a constant D_r; each whole block i ∈ [r, i_K) contributes at most
3·2^{−r}(T_i − T_{i−1}); the partial piece [−K, −T_{i_K−1}) contributes at most 3·2^{−r}K if its length is ≥ L_{i_K}, and
otherwise at most C_{i_K} L_{i_K} ≤ 2^{−i_K} T_{i_K−1} ≤ 2^{−i_K} K. Hence Σ_{−K≤k<0} x_k ≤ D_r + 3·2^{−r}K + 2^{−i_K}K, while
Σ_{0≤k≤K} x_k ≤ (K + 1)(‖a − P_r‖_{B,+} + o(1)). Dividing by 2K + 1: ‖ã − P_r‖_B ≤ 2^{−r−1} + 3·2^{−r−1} = 2^{1−r}. ∎

**Corollary C (bounded Weyl/Besicovitch versions of N231)** [proved]. Let I ∈ {ℤ, ℕ₀} and let f_k (k ∈ I) be uniformly
bounded functions in H^∞ — or merely bounded harmonic functions — such that for a.e. ζ ∈ 𝕋 the boundary sequence
(f_k*(ζ))_{k∈I} is Weyl (resp. Besicovitch) AP; for I = ℕ₀ either in the paper's sense (restriction of a two-sided
sequence) or in the intrinsic sense, equivalent by Lemma 7.2. Then (f_k(0))_{k∈I} is Weyl (resp. Besicovitch) AP in the
same sense.

*Proof.* Theorem C with Ω = 𝕋, P = m, a^ζ_k := f_k*(ζ)/sup_l ‖f_l‖_∞ (Borel in ζ), and f_k(0) = ∫ f_k* dm (Poisson
representation of bounded harmonic functions); for I = ℕ₀ pass between the two definitions with Lemma 7.2 (hypothesis by
(i), conclusion by (ii)). ∎

This closes the two bounded versions that the paper's "Scope and novelty" paragraph lists as open ("the uniformly bounded
versions with k ≥ 0 for the notions of Weyl and Besicovitch"), and also the two-sided ones. Without a uniform bound both
fail (Proposition prop:apmean of the paper; Theorem B, second statement, for the Orlicz-sharp version with Bohr
hypotheses).

---

## 8. Remarks

**8.1 Two-sidedness** [proved]. The only use is in Step 2 of Theorem 1: c_n = M_k(a_{k+n} a_{−k}) needs g_{−k}, k → +∞.
For k ≥ 0 the conclusion of Theorem 1 is false (f_k = z^k: spec((ζ^k)_{k≥0}) = {arg ζ} moves with ζ) and so is that of
Theorem A (Proposition prop:onesided of the paper). Products available for one-sided families, e.g. M_k(a_{k+n} a_k),
give Σ_λ a_λ a_{−λ} e^{inλ}, which vanishes identically for z^k and carries no information.

**8.2 Analyticity** [proved]. The only use is that G_{K,n} = (2K+1)^{-1} Σ g_{k+n} g_{−k} is analytic. For the harmonic
family (ζ^k for k ≥ 0, ζ̄^{|k|} for k < 0) one gets c_n(ζ) = ζ^n for all n ∈ ℤ, and c_{−1} = ζ̄ has the negative
coefficient 1 (checked numerically in `code_B_N231/identity_check_out.txt`, part (2), and obvious by hand); here
ρ_ζ = δ_{arg ζ}, and the measure R of Proposition 3.3 is the uniform measure on the diagonal {(ζ, λ) : e^{iλ} = ζ}, with
R̂(j, n) = δ_{j+n,0}, whose support {(j, −j)} in the frequency plane is not contained in the half-plane j ≥ 0. Theorem C
shows that analyticity is irrelevant for the Weyl and Besicovitch notions.

**8.3 The bound** [proved]. Used in Lemma 3.1 (dominated convergence), in ‖ρ_ζ‖ ≤ 1, and in the final dominated
convergence. Theorem A′ replaces it by ∫ log⁺ sup_k |f_k*| dm < ∞ (outer function for the spectra, Jensen for the
centre), and Theorem B shows that no Orlicz condition ∫ Φ(log⁺ sup_k|f_k|) dm < ∞ with Φ(t) = o(t) suffices.

**8.4 The conclusion of Theorem A cannot be upgraded to the H^∞ norm** [proved]. Let w_l := e^{i/l},
N_l := l⁴, ψ_l(z) := ((1 + w̄_l z)/2)^{N_l} ∈ A(𝔻), f_0 := 0, f_k := ψ_{ν(k)+1} (k ≠ 0); ‖f_k‖_∞ ≤ 1. For ζ ∈ 𝕋 let
d_l(ζ) ∈ [0, π] be the angular distance from ζ to w_l; then |1 + w̄_l ζ|/2 = cos(d_l(ζ)/2), so |ψ_l(ζ)| = cos(d_l(ζ)/2)^{N_l}.
If ζ = e^{iθ} with θ ∈ (−π, π] ∖ {0}, then d_l(ζ) ≥ |θ| − 1/l ≥ |θ|/2 for l ≥ 2/|θ|, and |ψ_l(ζ)| ≤ cos(|θ|/4)^{N_l} → 0.
If ζ = 1, |ψ_l(1)| = cos(1/(2l))^{l⁴} ≤ exp(−l⁴/(8l²)) = e^{−l²/8} → 0 (cos x ≤ e^{−x²/2} for |x| ≤ π/2). So ψ_l → 0
pointwise on 𝕋. For fixed ζ and M ≥ 1, the 2^M-periodic sequence S_M (= f_k(ζ) if 2^M ∤ k, 0 if 2^M | k) satisfies
sup_k |f_k(ζ) − S_M(k)| ≤ sup_{l>M} |ψ_l(ζ)| → 0, so every boundary sequence is limit-periodic. But
‖f_q − f_0‖_∞ = ‖ψ_{ν(q)+1}‖_∞ = 1 for every q ≥ 1 (attained at w_l). If k ↦ f_k were AP in A(𝔻), total boundedness of
the translates would give n < n′ with sup_k ‖f_{k+n′} − f_{k+n}‖_∞ < 1, i.e. q := n′ − n ≥ 1 with sup_k ‖f_{k+q} − f_k‖_∞ < 1,
contradicting k = 0. The centre values f_k(0) = 2^{−N_{ν(k)+1}} (k ≠ 0), f_0(0) = 0, form a limit-periodic sequence, as
Theorem A predicts.

**8.5 Literature pointers (for the literature role).** Lemma 3.2 is a case of the de Leeuw–Glicksberg / Forelli theory
of analytic and quasi-invariant measures. Integrals of almost periodic functions over parameters and "mean"
almost periodicity (Theorem C) may well be classical; we did not find a reference in this run. No literature on N231
itself was found (§0 and the openness block).

**8.6 Open refinements (not needed for N231).**
- (R1) *Uniform Nevanlinna bound.* Steps 2–4 of Theorem A′ use only sup_j ∫ log⁺|ψ_j*| dm < ∞, which follows from
  sup_k ∫ log⁺|f_k*| dm < ∞; only Step 1 (countable spectra) uses the majorant M. Missing lemma: Theorem 1 under
  sup_k ∫ log⁺|g_k*| dm < ∞ (no majorant). Evidence for: every construction of the type f_k = φ_{ν(k)+1} with φ_l → 0
  a.e. and φ_l(0) ↛ 0 has ∫ log⁺|φ_l| dm ≥ ∫ log⁻|φ_l| dm − O(1) → ∞ by Jensen and Fatou, so it cannot violate the
  conjectured statement. [conjecture, no proof]
- (R2) *One-sided Bohr, corrected.* For bounded f_k ∈ A(𝔻), k ≥ 0, with AP boundary sequences, is (f_k(0))_{k≥0} always
  asymptotically almost periodic (Bohr AP plus a sequence tending to 0)? The example z^k gives δ_{k0} ∈ c₀; by Theorem C
  the centre is always Weyl AP. [open; not attacked]
- (R3) *Theorem 1 without any bound*: are the boundary spectra of a pointwise AP two-sided analytic family always a.e. in
  one countable set? (The paper's unbounded examples have spectra in 2πℚ.) [open; not attacked]

**8.7 Effect on the catalogue (proposal, pending audit).** W001-Q3: natural version SOLVED (positive) by Theorem A; the
sharp form is Theorem A′ + Theorem B; the bounded Weyl/Besicovitch versions (k ∈ ℤ and k ≥ 0) are positive (Corollary C).
Together with observation O5 of the paper (`targets/mini-observations/AUDIT.md`: the literal question, without a uniform
bound, is false), every reading of the question is now decided, except the refinements of §8.6.

---

## 9. Claims ledger

| # | Claim | Tag | Where |
|---|---|---|---|
| 0 | The four searches of §0 returned no solution of W001-Q3 newer than 2026-12-06 (a search record, not a proof of absence) | [proved] (as a record) | §0 |
| 1 | Parseval for AP / bounded W-, B-AP sequences; M_k(a_{k+n}a_{−k}) = Σ_λ a_λ² e^{inλ} | [proved] (+[numerical] check) | Lemma 2.1, Cor. 2.2 |
| 2 | Uniqueness theorem; countable spectrum ⇒ a = A∘ι with A ∈ C(K), K metrizable | [proved] | Lemmas 2.3, 2.4 |
| 3 | Bounded pointwise limits of H^∞ boundary functions are H^∞ boundary functions | [proved] | Lemma 3.1 |
| 4 | Fibrewise F. and M. Riesz: half-plane-analytic R on 𝕋² gives no mass to Borel sets with null horizontal sections | [proved] | Lemma 3.2 |
| 5 | Analytic families of discrete measures have no moving atoms | [proved] | Prop. 3.3 |
| 6 | **Theorem 1**: bounded two-sided analytic families with a.e. AP boundary sequences have boundary spectra a.e. in one countable Λ₀ | [proved] | §4 |
| 7 | **Theorem A**: natural version of N231 — YES; moreover k ↦ f_k* is AP in L^p (p < ∞) and locally uniformly in 𝔻; spectrum ⊂ Λ₀ | [proved] | §5 |
| 8 | **Theorem A′**: same at every z ∈ 𝔻 under ∫ log⁺ sup_k \|f_k*\| dm < ∞ | [proved] | §6 |
| 9 | Theorem A′ for the Smirnov class N⁺ | [proved modulo Smirnov's theorem and Jensen in N⁺] | Remark 6.1 |
| 10 | **Theorem B**: for every Φ(t) = o(t) a counterexample with ∫ Φ(log⁺ sup_k \|f_k\|) dm < ∞ (centre not Bohr AP; variant not Besicovitch AP) | [proved] (+[numerical] check of (6.1)) | §6 |
| 11 | **Theorem C**: averages of bounded measurable families of W-AP (B-AP) sequences are W-AP (B-AP), on ℤ and ℕ₀ | [proved] | §7 |
| 12 | One-sided W/B definitions (intrinsic vs. restriction) agree for bounded sequences | [proved] | Lemma 7.2 |
| 13 | **Corollary C**: bounded Weyl/Besicovitch versions of N231 (k ∈ ℤ and k ≥ 0) — YES, without analyticity | [proved] | §7 |
| 14 | Theorem A cannot be upgraded to AP in the H^∞ norm | [proved] | Remark 8.4 |
| 15 | Two-sidedness and analyticity are each used exactly once (Step 2 of Theorem 1); harmonic family fails there | [proved] | §8.1–8.2 |
| 16 | (R1) Theorem 1 under a uniform Nevanlinna bound | [conjecture] | §8.6 |
| 17 | (R2) one-sided bounded centre is asymptotically AP; (R3) Theorem 1 without bound | [open, not attacked] | §8.6 |

No claim of this file is tagged [failed]. Every [proved] item awaits hostile audit and blind reconstruction (ROLES.md).

## References

- [Bes] A. S. Besicovitch, *Almost Periodic Functions*, Cambridge 1932 (Dover reprint 1955).
- L. Ambrosio, N. Fusco, D. Pallara, *Functions of Bounded Variation and Free Discontinuity Problems*, Oxford 2000
  (disintegration, Thm. 2.28).
- V. I. Bogachev, *Measure Theory*, vol. II, Springer 2007 (conditional measures, Ch. 10).
- K. de Leeuw, I. Glicksberg, Quasi-invariance and analyticity of measures on compact groups, Acta Math. 109 (1963).
- F. Forelli, Analytic and quasi-invariant measures, Acta Math. 118 (1967) (year to be checked).
- J. B. Garnett, *Bounded Analytic Functions*, Academic Press 1981 / Springer 2007 (outer functions, Ch. II).
- W. Rudin, *Real and Complex Analysis*, 3rd ed., McGraw–Hill 1987 (F. and M. Riesz theorem, Thm. 17.13).
- The project paper `paper/mini-observations/main.tex`, §"Almost periodicity at the centre of the disc" (labels lem:ap,
  prop:onesided, lem:outer, thm:ap, prop:apmean).
