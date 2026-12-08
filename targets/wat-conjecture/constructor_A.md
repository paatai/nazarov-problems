STATUS (2026-12-08, constructor A, first pass; audit pending): claims a complete proof of the WAT conjecture and of
Shapiro's question. Main Theorem (§4): for every holomorphic self-map φ of 𝔻 that is not a rotation, the push-forward
λ_0 = ψ_*(m|_E), with ψ = ζ̄φ, is absolutely continuous. Every claim is tagged; "[proved]" means a complete written proof
here, with hostile audit and blind reconstruction pending (ROLES.md).

# wat-conjecture — Constructor A

Target: `NOTE.md` §2 (N166 = P044-Q1, N228 = W001-Q10).

Mechanisms:
- (A) Julia–Carathéodory differentiability on Lusin sets plus a Lusin–Privalov argument, on the part of E where the angular
  derivative is finite;
- (B) a local Löwner lemma on boxes inside {|φ(z)| < |z|}, on the part where it is infinite.

## Summary

- **Thm 1 [proved].** For every φ: Shapiro(φ) ⟺ λ_0 is Rajchman ⟺ WAT(φ). So k = 0 implies every k (band property of
  Rajchman measures). This is not needed for the Main Theorem but is of independent interest.
- **Thm 2 [proved].** ψ_*(m|_{E_fin}) ≪ m, where E_fin is the set of points with finite angular derivative.
  - Key Lemma 2.2: the critical set {β = 1} is m-null for non-rotations.
- **Thm 3 [proved].** ψ_*(m|_{E∩{β>1}}) ≪ m, with locally bounded density. In particular ψ_*(m|_{E_∞}) ≪ m.
- **Main Theorem [proved].** λ_0 ≪ m for every non-rotation φ. Hence \widehat{φ^n}(n−k) → 0 for every k ∈ ℤ (the WAT
  conjecture), [z^n]φ^n → 0 (Shapiro's question), and the absolute continuity asked for by Nazarov–Shapiro on p. 10 holds.
- **Side results.**
  - Prop 5.1 [proved]: a quantitative rate exp(−N_Kτ_K) for lacunary products.
  - Prop 5.2 [proved]: generating function Σ c_n w^n = 1/(1−Θ(w)), and the Clark-measure form.
  - Remark 5.3 [proved]: for φ(0) = 0 the density of λ_0 is bounded.
- **Numerics (§6) [numerical].** Sanity checks of the local Löwner bound on lacunary Blaschke products with β ≡ ∞.

---------------------------------------------------------------------------------------------------------------------------

## §0. Notation and cited facts

**Notation.**
- 𝔻 is the unit disc, 𝕋 = ∂𝔻, m is normalized arc length. |ζ − η| is the chordal distance.
- φ: 𝔻 → 𝔻 is holomorphic and **not a rotation**. A rotation is z ↦ ωz with |ω| = 1; the identity counts as one.
- φ(ζ) := lim_{r→1} φ(rζ) wherever the radial limit exists.
- E := {ζ ∈ 𝕋 : the radial limit φ(ζ) exists and |φ(ζ)| = 1}, a Borel set. ψ(ζ) := ζ̄φ(ζ) = φ(ζ)/ζ for ζ ∈ E.
- λ_k(A) := ∫_{E∩ψ^{−1}(A)} ζ^k dm(ζ) for Borel A ⊂ 𝕋. λ̂(j) := ∫ w̄^j dλ(w). λ is Rajchman if λ̂(j) → 0 as |j| → ∞.
- Julia quotient: J(z) := (1−|φ(z)|)/(1−|z|) for z ∈ 𝔻. It is continuous and positive.
- β(ζ) := liminf_{z→ζ, z∈𝔻} J(z) ∈ [0, ∞]. This is the *unrestricted* liminf.
- E_fin := {ζ ∈ 𝕋 : β(ζ) < ∞}, E_∞ := E ∖ E_fin, and O_> := {ζ ∈ 𝕋 : β(ζ) > 1}.
- Stolz regions: Γ_M(ζ) := {z ∈ 𝔻 : |z−ζ| < M(1−|z|)} for M > 1. A *nontangential limit* at ζ is a limit inside every
  Γ_M(ζ).
- P(c, ξ) := (1−|c|²)/|ξ−c|² for c ∈ 𝔻, ξ ∈ 𝕋. Note P(c, ξ) ≤ (1+|c|)/(1−|c|).

**Cited facts.** All are standard; the hypotheses are stated.
- **(F1) Fatou.** A bounded holomorphic function on 𝔻 has a finite nontangential limit at m-a.e. ζ ∈ 𝕋.
- **(F2) Julia–Carathéodory.** Cowen–MacCluer, *Composition operators on spaces of analytic functions*, CRC 1995,
  Thm 2.44; J. H. Shapiro, *Composition operators and classical function theory*, Springer 1993, Ch. 4.
  - Let φ: 𝔻 → 𝔻 be holomorphic and ζ ∈ 𝕋. If β(ζ) < ∞, then:
    - (a) φ has a nontangential limit φ(ζ) at ζ with |φ(ζ)| = 1;
    - (b) (φ(z) − φ(ζ))/(z − ζ) → φ'(ζ) and φ'(z) → φ'(ζ) as z → ζ nontangentially, where φ'(ζ) := β(ζ)φ(ζ)ζ̄.
  - In particular ζφ'(ζ)/φ(ζ) = β(ζ).
  - Conversely, if liminf_{r→1} J(rζ) < ∞ then β(ζ) < ∞ (trivially, since β ≤ the radial liminf).
  - Julia's lemma also gives β(ζ) ≥ (1−|φ(0)|)/(1+|φ(0)|) > 0; this is not needed below.
- **(F3) Lusin–Privalov uniqueness theorem.** Let G be meromorphic in 𝔻 and suppose G has nontangential limit 0 at every
  point of a set A ⊂ 𝕋 with m(A) > 0. Then G ≡ 0. References: I. I. Privalov, *Randeigenschaften analytischer Funktionen*
  (1956); E. F. Collingwood, A. J. Lohwater, *The theory of cluster sets*, Cambridge 1966, Ch. 2. The theorem fails for
  radial limits, which is why nontangential limits are used.
- **(F4) Lusin, Egorov.**
  - If B ⊂ 𝕋 is Borel and g: B → ℂ is Borel, then for every ε > 0 there is a compact K ⊂ B with m(B∖K) < ε and g|_K
    continuous.
  - If g_j: B → [0,∞) are Borel and g_j → 0 pointwise on B, then for every ε > 0 there is a compact K ⊂ B with
    m(B∖K) < ε and g_j → 0 uniformly on K.
- **(F5) Conformal maps of boxes.** Let R ⊂ 𝔻 be a Jordan domain, z_0 ∈ R, and F: 𝔻 → R a Riemann map with F(0) = z_0.
  - (a) F extends to a homeomorphism of 𝔻̄ onto R̄ (Carathéodory).
  - (b) Suppose an open arc I ⊂ 𝕋 is contained in ∂R, and let γ := F^{−1}(I), an open arc of 𝕋. Then F extends
    holomorphically and injectively to a neighbourhood of γ (Schwarz reflection across 𝕋 on both sides), so F' ≠ 0 on γ
    and F|_γ: γ → I is a real-analytic diffeomorphism.
  - (c) If U is bounded and harmonic on R, then V := U∘F has radial limits V* m-a.e. and V(0) = ∫_𝕋 V* dm (Poisson
    representation of bounded harmonic functions).
- **(F6) Riemann–Lebesgue.** If λ ≪ m is finite, then λ̂(j) → 0 as |j| → ∞.

---------------------------------------------------------------------------------------------------------------------------

## §1. The reformulation and the reduction k = 0 ⟹ all k

**1.1 (Nazarov–Shapiro, proof of Thm 2.2) [proved].** For n ≥ 0 and k ∈ ℤ:

  \widehat{φ^n}(n−k) = ∫_𝕋 φ^n ζ̄^{n−k} dm = ∫_𝕋 ψ^n ζ^k dm = λ̂_k(−n) + ∫_{𝕋∖E} ψ^n ζ^k dm.

Here ψ = ζ̄φ is defined a.e. on 𝕋, and |ψ| < 1 a.e. on 𝕋∖E, so the last integral tends to 0 by bounded convergence.
Indeed ∫_E ψ^n ζ^k dm = ∫ w^n dλ_k(w) = λ̂_k(−n) by the definition of the image measure. Hence:
- WAT(φ) ⟺ λ̂_k(−n) → 0 as n → +∞, for every k;
- Shapiro(φ) ⟺ λ̂_0(−n) → 0.

**Theorem 1 [proved].** For every holomorphic φ: 𝔻 → 𝔻 the following are equivalent:
- (i) \widehat{φ^n}(n) → 0;
- (ii) λ_0 is a Rajchman measure;
- (iii) \widehat{φ^n}(n−k) → 0 for every k ∈ ℤ.

*Proof.*
- (iii) ⇒ (i) is trivial.
- (i) ⟺ (ii): by 1.1, (i) ⟺ λ̂_0(−n) → 0 as n → +∞. Since λ_0 ≥ 0, λ̂_0(n) = \overline{λ̂_0(−n)}. So decay at −∞ is
  decay at both ends.
- (ii) ⇒ (iii):
  - |λ_k|(A) ≤ ∫_{E∩ψ^{−1}A} 1 dm = λ_0(A), so λ_k = h_kλ_0 with h_k Borel and |h_k| ≤ 1 (Radon–Nikodym).
  - Let ε > 0. Continuous functions are dense in L¹(λ_0), and trigonometric polynomials are uniformly dense in C(𝕋). So
    there is p(w) = Σ_{|i|≤d} a_i w^i with ‖h_k − p‖_{L¹(λ_0)} < ε.
  - Then |λ̂_k(j) − \widehat{pλ_0}(j)| ≤ ε for all j, and \widehat{pλ_0}(j) = Σ_{|i|≤d} a_i λ̂_0(j−i) → 0 as |j| → ∞.
  - Hence limsup_{|j|→∞} |λ̂_k(j)| ≤ ε for every ε, so λ_k is Rajchman. By 1.1, (iii) holds. ∎

*Remark 1.2.*
- Theorem 1 says that Shapiro's question (N228) and the WAT conjecture (N166) are equivalent **for each fixed φ**. The
  literature treats each diagonal separately. Abi-Khuzam (arXiv:1909.06634, p. 2) notes that Shayya's measure method "is
  only available when k = 0".
- The argument is qualitative. It does not transfer rates from k = 0 to k ≠ 0.
- For rotations φ = ωz: E = 𝕋 and λ_0 = δ_ω, which is not Rajchman. This is consistent.

---------------------------------------------------------------------------------------------------------------------------

## §2. The part of E with finite angular derivative

**Lemma 2.1 (measurability) [proved].**
- β is a Borel function on 𝕋, so E_fin is Borel.
- E_fin ⊂ E.
- On E_fin the radial limits φ(ζ) and φ'(ζ) := lim_{r→1} φ'(rζ) exist, and φ'(ζ) = β(ζ)φ(ζ)ζ̄.
- ζ ↦ φ(ζ), φ'(ζ), β(ζ) are Borel on E_fin.

*Proof.*
- Let Q be a countable dense subset of 𝔻. For j ≥ 1 put g_j(ζ) := inf{J(z) : z ∈ Q, |z−ζ| < 1/j}, with inf ∅ = +∞.
  Since J is continuous, g_j(ζ) = inf{J(z) : z ∈ 𝔻, 0 < |z−ζ| < 1/j} (𝕋 ∩ 𝔻 = ∅, so z ≠ ζ automatically).
- For fixed z the function ζ ↦ [J(z) if |z−ζ| < 1/j, +∞ otherwise] is upper semicontinuous. An infimum of upper
  semicontinuous functions is upper semicontinuous, so each g_j is Borel.
- g_j increases with j, and β = lim_j g_j. So β is Borel.
- If ζ ∈ E_fin, (F2) gives nontangential, hence radial, limits of φ and φ', with |φ(ζ)| = 1 and φ'(ζ) = β(ζ)φ(ζ)ζ̄. So
  ζ ∈ E.
- φ(ζ) = lim_j φ((1−1/j)ζ) and φ'(ζ) = lim_j φ'((1−1/j)ζ) are pointwise limits of continuous functions on E_fin, hence
  Borel. ∎

**Lemma 2.2 (the critical set is null) [proved].** If φ is not a rotation, then m(Z) = 0, where
Z := {ζ ∈ E_fin : β(ζ) = 1}.

*Proof.*
- Suppose m(Z) > 0. Then φ is not constant: a constant has |φ| < 1 everywhere on 𝕋, so E = ∅.
- So F(z) := zφ'(z)/φ(z) is meromorphic in 𝔻.
- Let ζ ∈ Z. By (F2), φ(z) → φ(ζ) ≠ 0 and φ'(z) → φ'(ζ) as z → ζ nontangentially. In particular φ has no zeros in
  Γ_M(ζ) ∩ {|z−ζ| < r_M} for some r_M > 0.
- Hence F(z) → ζφ'(ζ)/φ(ζ) = β(ζ) = 1 nontangentially at ζ. So F − 1 has nontangential limit 0 at every point of Z.
- By (F3), F ≡ 1. Then (φ(z)/z)' = (zφ'(z) − φ(z))/z² = (F(z)−1)φ(z)/z² ≡ 0 on 𝔻∖{0}, so φ(z) = cz for a constant c.
- Since φ(𝔻) ⊂ 𝔻, |c| ≤ 1. Since φ is not a rotation, |c| < 1. Then |φ| ≤ |c| < 1 on 𝕋, so E = ∅ ⊃ Z, contradicting
  m(Z) > 0. ∎

**Lemma 2.3 (relative differentiability on Lusin sets) [proved].** For every ε > 0 there is a compact K ⊂ E_fin with
m(E_fin∖K) < ε such that:
- (a) ζ ↦ φ(ζ) and ζ ↦ φ'(ζ) are continuous on K;
- (b) for every ζ_0 ∈ K, as ζ → ζ_0 with ζ ∈ K∖{ζ_0},

  φ(ζ) = φ(ζ_0) + φ'(ζ_0)(ζ−ζ_0) + o(|ζ−ζ_0|).

*Proof.*
- For ζ ∈ E_fin and j ≥ 1 let ω_j(ζ) := sup{|φ'(rζ) − φ'(ζ)| : 1−1/j ≤ r < 1}.
  - By continuity of r ↦ φ'(rζ), the sup may be taken over rational r, so ω_j is Borel (Lemma 2.1).
  - ω_j(ζ) decreases in j and tends to 0 for every ζ ∈ E_fin, because φ'(rζ) → φ'(ζ).
- By (F4) there is a compact K ⊂ E_fin with m(E_fin∖K) < ε such that φ|_K and φ'|_K are continuous and ω_j → 0
  uniformly on K. Put Ω(h) := sup_{ζ∈K} sup_{1−h≤r<1} |φ'(rζ) − φ'(ζ)|. Then Ω(h) → 0 as h ↓ 0, since Ω is monotone and
  Ω(1/j) = sup_K ω_j → 0.
- Fix ζ_0 = e^{it_0} ∈ K and let ζ = e^{it} ∈ K with 0 < h := |t − t_0| < 1/2, where the representative t satisfies
  |t−t_0| ≤ π. Then |ζ − ζ_0| ≤ h and |ζ − ζ_0| ≥ (2/π)h.
- Put z := (1−h)ζ. Then 1−|z| = h and |z − ζ_0| ≤ |z−ζ| + |ζ−ζ_0| ≤ 2h = 2(1−|z|). So z ∈ Γ_3(ζ_0), and z → ζ_0 inside
  Γ_3(ζ_0) as ζ → ζ_0. By (F2)(b) at ζ_0:

    φ(z) − φ(ζ_0) − φ'(ζ_0)(z−ζ_0) = o(h).                                                                     (2.1)

- Since φ' has a finite limit along the radius to ζ, φ' is bounded on [1−h, 1)ζ. Then φ(ζ) − φ(z) = ∫_{1−h}^1 φ'(rζ)ζ dr
  and ζ − z = ∫_{1−h}^1 ζ dr. Hence

    |φ(ζ) − φ(z) − φ'(ζ_0)(ζ−z)| ≤ h·sup_{1−h≤r<1} |φ'(rζ) − φ'(ζ_0)| ≤ h(Ω(h) + |φ'(ζ) − φ'(ζ_0)|) = o(h),      (2.2)

  by the uniform convergence and the continuity of φ' on K.
- Adding (2.1) and (2.2) gives φ(ζ) − φ(ζ_0) − φ'(ζ_0)(ζ−ζ_0) = o(h) = o(|ζ−ζ_0|). ∎

**Lemma 2.4 (lower-Lipschitz criterion) [proved].** Let K ⊂ 𝕋 be compact and f: K → 𝕋 continuous. Suppose that for
m-a.e. ζ_0 ∈ K there are c, r > 0 with |f(ζ) − f(ζ_0)| ≥ c|ζ−ζ_0| for all ζ ∈ K with |ζ−ζ_0| < r. Then f_*(m|_K) ≪ m.

*Proof.*
- **The sets K_j.** Let K_j := {ζ_0 ∈ K : |f(ζ)−f(ζ_0)| ≥ |ζ−ζ_0|/j for all ζ ∈ K with |ζ−ζ_0| < 1/j}.
  - K_j is closed. Let ζ_0^{(i)} ∈ K_j with ζ_0^{(i)} → ζ_0 ∈ K, and let ζ ∈ K with |ζ−ζ_0| < 1/j. For large i,
    |ζ−ζ_0^{(i)}| < 1/j, so |f(ζ)−f(ζ_0^{(i)})| ≥ |ζ−ζ_0^{(i)}|/j. Letting i → ∞ and using continuity of f on K gives
    the inequality at ζ_0.
  - K_j increases with j, and by hypothesis m(K ∖ ∪_j K_j) = 0.
- **Local inverses.** Fix j and an arc J ⊂ 𝕋 of chordal diameter < 1/j.
  - For ζ, ζ' ∈ K_j ∩ J we have |f(ζ)−f(ζ')| ≥ |ζ−ζ'|/j. So f is injective on K_j ∩ J, and g := (f|_{K_j∩J})^{−1} is
    j-Lipschitz for the chordal metric.
  - A j-Lipschitz map between subsets of 𝕋 maps m-null sets to m-null sets. Cover the null set by arcs of total measure
    < η; the images have chordal diameters at most j times as large, so they lie in arcs of total measure ≤ C·j·η, with
    C an absolute constant.
- **Conclusion.** If m(A) = 0 then K_j ∩ J ∩ f^{−1}(A) = g(A ∩ f(K_j∩J)) is null. Cover 𝕋 by finitely many such J and
  take the union over j. Then m(K ∩ f^{−1}(A)) ≤ m(K∖∪_jK_j) + 0 = 0. For Borel A the set K ∩ f^{−1}(A) is Borel. ∎

**Theorem 2 [proved].** If φ is not a rotation, then ψ_*(m|_{E_fin}) ≪ m.

*Proof.*
- Let K be as in Lemma 2.3. Then ψ = φ/ζ is continuous on K.
- For ζ_0, ζ ∈ K, put β_0 := β(ζ_0). Using φ'(ζ_0) = β_0φ(ζ_0)/ζ_0 (Lemma 2.1), 1/ζ − 1/ζ_0 = −(ζ−ζ_0)/(ζζ_0) and
  Lemma 2.3(b):

    ψ(ζ) − ψ(ζ_0) = [φ(ζ)−φ(ζ_0)]/ζ − φ(ζ_0)(ζ−ζ_0)/(ζζ_0)
                  = (ζ−ζ_0)·φ(ζ_0)(β_0 − 1)/(ζζ_0) + o(|ζ−ζ_0|),

  so |ψ(ζ) − ψ(ζ_0)| = |ζ−ζ_0|(|β_0−1| + o(1)) as ζ → ζ_0 in K.
- By Lemma 2.2, β_0 ≠ 1 for m-a.e. ζ_0 ∈ K. At such ζ_0 the hypothesis of Lemma 2.4 holds with c = |β_0−1|/2 and some
  r > 0. So ψ_*(m|_K) ≪ m.
- Take K = K_i with m(E_fin∖K_i) < 1/i. Then E_fin = N ∪ ∪_i K_i with m(N) = 0. For m(A) = 0,
  m(E_fin ∩ ψ^{−1}A) ≤ m(N) + Σ_i m(K_i ∩ ψ^{−1}A) = 0. ∎

*Remark 2.5.*
- Theorem 2 already contains Nazarov–Shapiro Prop. 2.3 (read with continuity on V) and Cor. 2.4, since β = |φ'| < ∞ where
  φ continues analytically.
- It also contains:
  - all φ with φ' in the Nevanlinna class: then φ' has finite radial limits a.e., and
    1−|φ(rζ)| ≤ |φ(ζ)−φ(rζ)| ≤ (1−r)·sup_{[r,1)}|φ'(·ζ)|, so β < ∞ a.e. on E;
  - Blaschke products with Σ(1−|z_n|)^α < ∞ for some α < 1/2, by the bound β(ζ) ≤ 8Σ_n(1−|z_n|²)/|ζ−z_n|², even when the
    zeros accumulate everywhere.
- After §3 these corollaries are superseded by the Main Theorem, so they are not written out.

<!-- APPEND-MARKER -->
