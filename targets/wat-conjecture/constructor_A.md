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

---------------------------------------------------------------------------------------------------------------------------

## §3. The part of E with infinite angular derivative: a local Löwner lemma

The idea: β(ζ_1) > 1 is a statement about the **unrestricted** liminf of the Julia quotient. So it forces |φ(z)| < |z| on a
full box at ζ_1, not just in Stolz angles. On that box ψ = φ/z is a holomorphic map into 𝔻, and Löwner's subordination
argument applies, even though ψ has a pole at 0 when φ(0) ≠ 0.

**Lemma 3.1 (boxes) [proved].** Let ζ_1 ∈ 𝕋 with β(ζ_1) > 1. Then there are ρ ∈ (0, 1/2) and the open arc
I := {e^{iθ}ζ_1 : |θ| < ρ/4} such that the box

  R := {rη : η ∈ I, 1 − ρ/4 < r < 1}

satisfies |φ(z)| < |z| for every z ∈ R̄ ∩ 𝔻.

*Proof.*
- Since liminf_{z→ζ_1} J(z) > 1, there is ρ ∈ (0, 1/2) with J(z) > 1 for all z ∈ 𝔻 with |z−ζ_1| < ρ.
- For z = rη ∈ R̄ ∩ 𝔻 we have |z−ζ_1| ≤ |rη−η| + |η−ζ_1| ≤ ρ/4 + ρ/4 < ρ, since chord ≤ arc.
- J(z) > 1 means 1−|φ(z)| > 1−|z|, i.e. |φ(z)| < |z|. ∎

**Lemma 3.2 (local Löwner lemma) [proved].** Let R, I be as in Lemma 3.1, fix z_0 ∈ R, and let I' ⊂ I be a compact
subarc. Then there is C = C(φ, R, z_0, I') < ∞ such that ψ_*(m|_{E∩I'}) ≤ C·m. Equivalently,

  ∫_{E∩I'} f(ψ(ζ)) dm(ζ) ≤ C ∫_𝕋 f dm   for every Borel f: 𝕋 → [0, ∞].

*Proof.*
- **Setup.**
  - R is a Jordan domain (a polar rectangle) and I ⊂ ∂R is an open arc of 𝕋. Let F: 𝔻 → R be a Riemann map with
    F(0) = z_0, and let γ := F^{−1}(I). By (F5)(a),(b), F|_γ: γ → I is a real-analytic diffeomorphism and F' ≠ 0 on γ.
  - 0 ∉ R̄ because R̄ ⊂ {|z| ≥ 1/2}. So ψ(z) := φ(z)/z is holomorphic on a neighbourhood of R̄ ∩ 𝔻, and |ψ| < 1 on R by
    Lemma 3.1.
- **The harmonic function.**
  - Let f ∈ C(𝕋), f ≥ 0, and u := P[f]. Then u is harmonic in 𝔻, continuous on 𝔻̄, u = f on 𝕋, and 0 ≤ u ≤ ‖f‖_∞.
  - U := u∘ψ is harmonic on R (u is harmonic, ψ holomorphic into 𝔻), and 0 ≤ U ≤ ‖f‖_∞.
  - V := U∘F is bounded harmonic on 𝔻. By (F5)(c), U(z_0) = V(0) = ∫_𝕋 V* dm ≥ ∫_γ V* dm, because V* ≥ 0.
- **Boundary values on γ.**
  - Let N_0 ⊂ I be the m-null set of points where φ has no nontangential limit (F1).
  - Let η ∈ γ with ζ := F(η) ∉ N_0. Since F is holomorphic near η with F' ≠ 0 and maps 𝕋 to 𝕋 near η,
    F(rη) = ζ − κ(1−r)ζ + O((1−r)²) with κ = |F'(η)| > 0. (The tangent iη goes to a tangent of 𝕋 at ζ, and the inside goes
    to the inside.) So F(rη) → ζ inside Γ_2(ζ) for r near 1.
  - Hence ψ(F(rη)) → φ(ζ)/ζ, and by continuity of u on 𝔻̄, V(rη) = u(ψ(F(rη))) → u(φ(ζ)/ζ).
  - If moreover ζ ∈ E, then |φ(ζ)/ζ| = 1 and u(φ(ζ)/ζ) = f(ψ(ζ)). (The nontangential limit equals the radial limit.)
  - F^{−1}(N_0) is null, because F|_γ is a diffeomorphism. So V*(η) = f(ψ(F(η))) for a.e. η ∈ F^{−1}(E∩I).
- **Lower bound.** With the change of variables ζ = F(η) on γ, and c := min_{I'} |(F^{−1})'| > 0 (continuous and nonzero on
  the compact I'):

    U(z_0) ≥ ∫_{F^{−1}(E∩I')} f(ψ(F(η))) dm(η) = ∫_{E∩I'} f(ψ(ζ)) |(F^{−1})'(ζ)| dm(ζ) ≥ c ∫_{E∩I'} f∘ψ dm.

- **Upper bound.** U(z_0) = u(ψ(z_0)) = ∫ f(ξ)P(ψ(z_0), ξ) dm(ξ) ≤ ((1+|ψ(z_0)|)/(1−|ψ(z_0)|)) ∫ f dm, with |ψ(z_0)| < 1.
- **Conclusion.**
  - Put C := (1+|ψ(z_0)|)/(c(1−|ψ(z_0)|)). Then μ_1(f) ≤ μ_2(f) for all continuous f ≥ 0, where μ_1 := ψ_*(m|_{E∩I'})
    and μ_2 := Cm are finite positive Borel measures.
  - Approximating 1_O from below by continuous functions gives μ_1(O) ≤ μ_2(O) for open O. Outer regularity then gives
    μ_1(A) ≤ μ_2(A) for Borel A. ∎

**Theorem 3 [proved].** For every holomorphic φ: 𝔻 → 𝔻, ψ_*(m|_{E∩O_>}) ≪ m, and the density is locally bounded on each
box. In particular ψ_*(m|_{E_∞}) ≪ m, because E_∞ ⊂ O_>.

*Proof.*
- For each ζ_1 ∈ O_>, Lemma 3.1 gives an open arc I(ζ_1) ∋ ζ_1.
- 𝕋 is second countable, so countably many arcs I_1, I_2, … cover O_>. Each I_i is a countable union of compact subarcs
  I'_{i,l}.
- If m(A) = 0, Lemma 3.2 gives m(E ∩ O_> ∩ ψ^{−1}A) ≤ Σ_{i,l} m(E ∩ I'_{i,l} ∩ ψ^{−1}A) ≤ Σ_{i,l} C_{i,l}·m(A) = 0. ∎

*Remark 3.3.*
- Theorem 3 does not use φ(0) ≠ 0 or Lemma 2.2.
- For rotations J ≡ 1, so O_> = ∅. For φ(0) = 0 (not a rotation), |φ(z)| < |z| on all of 𝔻∖{0} by Schwarz, so
  O_> = 𝕋 and Theorem 3 recovers λ_0 ≪ m (compare Remark 5.3).
- Only the part of E where the Julia quotient takes values ≤ 1 arbitrarily close to ζ needs Theorem 2. On that part β ≤ 1,
  so β < ∞ and the Julia–Carathéodory machinery is available.

---------------------------------------------------------------------------------------------------------------------------

## §4. Main Theorem

**Main Theorem [proved].** Let φ: 𝔻 → 𝔻 be holomorphic and not a rotation. Then:
- (i) λ_0 = ψ_*(m|_E) is absolutely continuous with respect to m;
- (ii) λ_k = ψ_*(ζ^k 1_E dm) ≪ m for every k ∈ ℤ;
- (iii) \widehat{φ^n}(n−k) → 0 as n → ∞ for every k ∈ ℤ. That is, C_φ is weakly asymptotically Toeplitz with asymptotic
  symbol 0: the **WAT conjecture** (N166) holds;
- (iv) [z^n]φ(z)^n = ∫_𝕋 φ^n ζ^{−n} dm → 0: **Shapiro's question** (N228) has a positive answer for every analytic
  f: 𝔻 → 𝔻̄ that is not a rotation.

*Proof.*
- (i) E = E_fin ∪ E_∞ (Lemma 2.1: E_fin ⊂ E) and E_∞ ⊂ E ∩ O_>. For m(A) = 0,

    λ_0(A) = m(E ∩ ψ^{−1}A) ≤ m(E_fin ∩ ψ^{−1}A) + m(E ∩ O_> ∩ ψ^{−1}A) = 0

  by Theorems 2 and 3.
- (ii) |λ_k| ≤ λ_0.
- (iii) Use §1.1 and (F6) applied to λ_k.
- (iv) This is (iii) with k = 0.
  - An analytic f: 𝔻 → 𝔻̄ either maps 𝔻 into 𝔻, or is a unimodular constant by the maximum principle.
  - A unimodular constant c gives ∫ c^n ζ^{−n} dm = 0 for n ≥ 1. ∎

*Remark 4.1 (what was used).* Only classical tools:
- Fatou's theorem;
- the Julia–Carathéodory theorem;
- the Lusin–Privalov uniqueness theorem;
- Lusin's and Egorov's theorems;
- Carathéodory extension and Schwarz reflection for a Riemann map of a polar rectangle;
- the Poisson representation of bounded harmonic functions;
- the Riemann–Lebesgue lemma.

No Aleksandrov–Clark theory is needed.

The mechanism by regions of E:
- Away from the critical set {β = 1}, and where β < ∞, the boundary map ψ is locally bi-Lipschitz on Lusin pieces.
- Where the Julia quotient is > 1 on a full neighbourhood, Löwner's lemma for the holomorphic self-map φ/z of a box gives
  a bounded density.
- The critical set is null by Lusin–Privalov applied to zφ'/φ − 1.

<!-- APPEND-MARKER -->
