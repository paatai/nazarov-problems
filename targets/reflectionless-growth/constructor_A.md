# Constructor A — reflectionless-growth (P104-Q3 / N055)

Target (NOTE §2): µ ≠ 0 Λ-nice reflectionless for R^s, d ≥ 3, s ∈ (1,d−1). Main target
(Q_JN): µ(B(0,R)) ≥ R^{s/2+ε} for all large R. Partial targets (P_a) (any power, all large
R) and (P'_a) (any power, along a sequence).

## 0. Summary

No power lower bound is proved. What is proved is a family of exact "force balance"
(virial) identities and their consequences for gap configurations — the natural
candidates for slow growth.

| # | statement | tag |
|---|-----------|-----|
| 2.1 | Λ-nice ⇒ uniformly diffuse at infinity; [JN2, Lemma 10.1] needs only (10.1) | [proved] |
| 2.2 | µ ≠ 0 ⇒ µ(R^d) = ∞ | [proved] (folklore) |
| 3.1 | Splitting formula for ⟨R(fµ),1⟩_µ (no gap assumed) | [proved] |
| 3.2 | Matrix virial identity for an isolated cluster | [proved] |
| 4.1 | Isolated cluster bound D(p,ρ₁) ≤ s(s+1)2^{2s+1}(ρ₁/ρ₂)S(p,ρ₂) | [proved] |
| 5.1 | Isolated clusters are nearly (⌊s⌋+1)-flat | [proved] |
| 6.1 | Exact stagnation of t ↦ µ(B̄(p,t)) only on ranges of ratio ≤ c₄Λ/D(p,ρ) | [proved] |
| 6.2 | Rigidity: lacunary thin-shell supports carry no nonzero reflectionless µ | [proved] |
| 7.1 | Virial inequality with cut-off (no gap): main term ≤ cross energy + far field | [proved] |
| 7.2 | Weak light-annulus lemma (annulus mass ≤ c(ρ/ρ₂)(D/Λ)·inner mass) | [proved] |
| 7.3 | Light-annulus lemma under a diffuse-annulus hypothesis | [proved] |
| 8.1 | Light Annulus Lemma ⇒ (P'_a) with a = log(1+η)/log(λ/2) | [conditional on LAL] |
| 9.x | Monotone fields, blow-downs, single-scale energy iteration, LAL ⇒ all R | [failed] |

Main gap (§10): the Light Annulus Lemma, i.e. replacing "the annulus is empty" in 4.1 by
"the annulus carries at most a fixed fraction of the inner mass". The only obstruction is
the cross energy between the inner ball and light, locally dense mass in the annulus.

## 1. Setting and conventions

Definitions as in NOTE §2 ([JN2, §2.1, §2.3], p. 5 and p. 7). K(x) = x|x|^{−s−1}. µ is
Λ-nice, s ∈ (1, d−1) unless said otherwise (most statements below hold for all s ≥ 1).
For p ∈ R^d, t > 0: D(p,t) = µ(B̄(p,t))/t^s, S(p,t) = sup_{τ≥t} D(p,τ) ≤ Λ (closed balls:
µ(B̄(p,t)) ≤ inf_{t'>t} Λt'^s = Λt^s), and

  I(p,t) := ∫_{|x−p|≥t} |x−p|^{−s−1} dµ(x).

Kernel facts (checked numerically in `code_A/check_constants.py`, evidence only; (K1)–(K3)
are elementary calculus):

* (K1) DK(w) = |w|^{−s−1}(I − (s+1)ŵŵ^T) is symmetric, with eigenvalues 1 (multiplicity
  d−1) and −s, so ‖DK(w)‖ = s|w|^{−s−1} for s ≥ 1, and tr DK(w) = (d−s−1)|w|^{−s−1}.
* (K2) |D²K(w)[a,b,c]| ≤ c₂(s)|w|^{−s−2} for unit a,b,c, with c₂(s) := (s+1)(s+6).
* (K3) For every rank-k orthogonal projection P: tr(DK(w)P) = |w|^{−s−1}(k − (s+1)|Pŵ|²)
  ≥ (k−s−1)|w|^{−s−1}.
* (K4) (x−y)·K(x−y) = |x−y|^{1−s}.

Elementary measure facts for Λ-nice µ, s > 1 (layer-cake formula):

* (M1) ∫_{B(x,r)} |x−y|^{1−s} dµ(y) ≤ Λr + Λ∫_{r^{1−s}}^∞ τ^{−s/(s−1)}dτ = sΛr.
* (M2) I(p,t) = ∫_0^{t^{−s−1}} µ({t ≤ |x−p| < τ^{−1/(s+1)}}) dτ ≤ ∫_0^{t^{−s−1}} S(p,t) τ^{−s/(s+1)} dτ
  = (s+1)S(p,t)/t ≤ (s+1)Λ/t.
* (M3) If z, m ∈ B̄(p,r), |x−p| ≥ 2r, then every point w of the segment [z,m] satisfies
  |x−w| ≥ |x−p|/2, so by (K1) |K(x−z) − K(x−m)| ≤ s2^{s+1}|x−p|^{−s−1}|z−m|.

## 2. Two elementary facts

**Lemma 2.1 [proved].** Let µ be Λ-nice, s > 1. For every R > 0 and δ ∈ (0,1],

  µ(B(0,R))^{−1} ∬_{x,y∈B(0,R), |x−y|<δR} (R|x−y|^{s−1})^{−1} dµ(y)dµ(x) ≤ sΛδ.

Hence µ satisfies the uniform diffuseness condition of [JN2, Lemma 10.1] (take
δ = min(1, ε/(2sΛ))), and that lemma gives: if µ is Λ-nice, reflectionless and satisfies
(10.1), then ⟨R(φµ),1⟩_µ = 0 for every φ ∈ Lip_0.

*Proof.* The inner integral over y is ≤ R^{−1}∫_{B(x,δR)}|x−y|^{1−s}dµ(y) ≤ sΛδ by (M1). ∎

(This is the precise form of the sentence "Any Λ-reasonable measure is also uniformly
diffuse at infinity" in [JN2, p. 25] for nice measures.)

**Lemma 2.2 [proved; folklore].** If µ ≠ 0 is Λ-nice and reflectionless for R^s, s ∈ (1,d),
then µ(R^d) = ∞, i.e. µ(B(0,R)) → ∞.

*Proof.* If µ(R^d) < ∞, then by (M1) ∬|x−y|^{1−s} ≤ ∫[sΛ + µ(R^d)]dµ < ∞, so µ = 0 by
[JN2, Prop. 10.2]. ∎

## 3. Exact identities

**Lemma 3.1 (splitting formula) [proved].** Let µ be Λ-nice, f ∈ Lip_0 with ∫f dµ = 0, and
θ ∈ Lip_0, 0 ≤ θ ≤ 1, with θ ≡ 1 on a neighbourhood of supp f. Put Ω := {θ = 1}. Then

  ⟨R(fµ),1⟩_µ = ½ ∬_{Ω×Ω} K(x−y)(f(y) − f(x)) dµ(x)dµ(y) + ∫_{R^d∖Ω} R(fµ)(x) dµ(x),   (3.1)

where R(fµ)(x) = ∫K(x−y)f(y)dµ(y), and both integrals converge absolutely.

*Proof.* By definition (NOTE §2) with ψ = θ and φ = 1,
⟨R(fµ),1⟩ = ∬K(x−y)H(x,y) + ∫R(fµ)(1−θ)dµ, H = ½[f(y)θ(x) − θ(y)f(x)]. If θ(x) < 1 then
x ∉ supp f, so f(x) = 0, and f(y) ≠ 0 forces θ(y) = 1. Split µ×µ according to whether x, y
lie in Ω:
(i) x, y ∈ Ω: H = ½[f(y) − f(x)];
(ii) x ∉ Ω: H = ½f(y)θ(x) (and f(y) ≠ 0 ⇒ y ∈ Ω);
(iii) x ∈ Ω, y ∉ Ω: H = −½θ(y)f(x).
After renaming x ↔ y in (iii) and using K(y−x) = −K(x−y), (iii) equals (ii), so
(ii)+(iii) = ∫_{R^d∖Ω} θ(x)R(fµ)(x)dµ(x). (The pieces (ii), (iii) converge absolutely: their
integrands vanish unless one point lies in supp f and the other in supp θ ∖ Ω, and
dist(R^d∖Ω, supp f) > 0, so K is bounded there and the domain is compact.) Adding
∫_{R^d∖Ω}(1−θ)R(fµ)dµ (the integrand of the last term vanishes on Ω) gives (3.1).
Absolute convergence: in (i), |K(x−y)(f(y)−f(x))| ≤
‖f‖_Lip|x−y|^{1−s}, integrable on the bounded set Ω×Ω by (M1). In the second term,
dist(R^d∖Ω, supp f) > 0, and choosing m ∈ supp f, |R(fµ)(x)| = |∫[K(x−y)−K(x−m)]f(y)dµ(y)|
≤ C_f(1+|x|)^{−s−1}, which is µ-integrable by (M2). ∎

**Proposition 3.2 (matrix virial identity for an isolated cluster) [proved].** Let µ be
Λ-nice and reflectionless for R^s, s ≥ 1. Let p ∈ R^d, ρ₂ ≥ 2ρ₁ > 0, and suppose

  supp µ ∩ {x : ρ₁ < |x−p| < ρ₂} = ∅.                                   (gap)

Put C := B̄(p,ρ₁), µ_C := µ|_C, µ_far := µ|_{|x−p|≥ρ₂} (so µ = µ_C + µ_far), assume µ(C) > 0,
and let m := µ(C)^{−1}∫_C y dµ(y) ∈ C. Define

  𝔼 := ∬_{C×C} (x−y)(x−y)^T |x−y|^{−s−1} dµ(x)dµ(y)      (energy tensor; 𝔼 ⪰ 0, tr 𝔼 = E(µ_C)),
  G(y) := ∫ [K(y−x) − K(m−x)] dµ_far(x)   (y ∈ C),        N := ∫_C G(y)(y−m)^T dµ(y).

Then G is well defined (absolutely convergent) and

  𝔼 = −2N.                                                              (3.2)

In particular N is symmetric and E(µ_C) = −2∫_C G(y)·(y−m) dµ(y).

*Proof.* Let η := (ρ₂−ρ₁)/3 and define θ₁(x) := min(1, max(0, (ρ₁+η−|x−p|)/η)),
θ₂(x) := min(1, max(0, (ρ₂−|x−p|)/η)). Then θ₁, θ₂ ∈ Lip_0, θ₁ = 1 on C, θ₁ = 0 off
B(p,ρ₁+η), θ₂ = 1 on B̄(p,ρ₁+2η), which is a neighbourhood of supp θ₁, and θ₂ = 0 off
B(p,ρ₂). By (gap), on supp µ we have θ₁ = θ₂ = 1_C and {θ₂ = 1} ∩ supp µ = C.

Fix k and let f_k(x) := (x−m)_k θ₁(x) ∈ Lip_0. Then ∫f_k dµ = ∫_C (x−m)_k dµ = 0, so by the
definition of reflectionless measures ⟨R(f_kµ),1⟩_µ = 0 ∈ R^d. Evaluate it by (3.1) with
θ = θ₂, Ω = {θ₂ = 1}; since all integrals are against µ×µ we may restrict to supp µ, where
Ω becomes C and R^d∖Ω becomes {|x−p| ≥ ρ₂}.

First term, j-th component: ½∬_{C×C} K_j(x−y)(y_k − x_k) dµdµ = −½𝔼_{jk}.

Second term: for |x−p| ≥ ρ₂ ≥ 2ρ₁, using ∫_C(y−m)_k dµ = 0 and (M3),
R(f_kµ)(x) = ∫_C [K(x−y) − K(x−m)](y−m)_k dµ(y), with
|K(x−y) − K(x−m)| |y−m| ≤ s2^{s+1}|x−p|^{−s−1}|y−m|². Since I(p,ρ₂) < ∞ (M2), Fubini applies:
∫_{|x−p|≥ρ₂} R_j(f_kµ)dµ = ∫_C (y−m)_k ∫[K_j(x−y) − K_j(x−m)]dµ_far(x) dµ(y) = −∫_C (y−m)_k G_j(y)dµ(y)
= −N_{jk} (using K(x−y) = −K(y−x)). The same bound shows G is absolutely convergent.

Hence 0 = −½𝔼_{jk} − N_{jk} for all j, k. ∎

Remark. (3.2) is the "virial theorem" for the cluster: the self-repulsion of µ_C (left)
balances the field of the far mass (right). Its trace is the identity behind the proof of
[JN2, Prop. 10.2] (there with µ_far = 0 and finite energy); the gap makes it legitimate
without finite energy.

## 4. Isolated clusters are light

**Theorem 4.1 [proved].** Under the hypotheses of Proposition 3.2 (s ≥ 1, (gap), ρ₂ ≥ 2ρ₁),

  µ(B̄(p,ρ₁)) ≤ s 2^{2s+1} ρ₁^{s+1} I(p,ρ₂) ≤ c₄ ρ₁^{s+1} S(p,ρ₂)/ρ₂ ≤ c₄ Λ ρ₁^{s+1}/ρ₂,

with c₄ = c₄(s) := s(s+1)2^{2s+1}. Equivalently D(p,ρ₁) ≤ c₄ (ρ₁/ρ₂) S(p,ρ₂).

*Proof.* If µ(C) = 0 there is nothing to prove. By (M3), for y ∈ C:
|G(y)| ≤ s2^{s+1}|y−m| I(p,ρ₂). By (3.2), and since m minimises z ↦ ∫_C|y−z|²dµ (so
∫_C|y−m|²dµ ≤ ∫_C|y−p|²dµ ≤ ρ₁²µ(C)),

  E(µ_C) = −2∫_C G·(y−m)dµ ≤ s2^{s+2} I(p,ρ₂) ∫_C |y−m|²dµ ≤ s2^{s+2} I(p,ρ₂) ρ₁² µ(C).

Since diam C ≤ 2ρ₁ and s ≥ 1, E(µ_C) ≥ (2ρ₁)^{1−s}µ(C)². Dividing gives the first bound;
the others follow from (M2). ∎

Remarks. (a) Letting ρ₂ → ∞: a nice reflectionless measure with bounded support is 0
(also a consequence of [JN2, Prop. 10.2]). (b) The theorem is consistent with flat
measures (their supports have no gaps). (c) Physically: the far mass confines the cluster
only through its quadrupole field, of size ρ₁²·I(p,ρ₂) ≲ ρ₁²S/ρ₂, while self-repulsion is
of size ρ₁^{1−s}µ(C)²; an isolated cluster must therefore be light.

## 5. Isolated clusters are nearly flat

**Theorem 5.1 [proved].** Under the hypotheses of Proposition 3.2, let
M := ∫_C (y−m)(y−m)^T dµ(y) with eigenvalues λ₁ ≥ … ≥ λ_d ≥ 0. For every integer k with
s+1 < k ≤ d,

  λ_k ≤ c₅(s,k) (ρ₁/ρ₂) ρ₁² µ(C),     c₅(s,k) := 2^{s+4}(s+1)(s+6)(3/2)^{s+1} k/(k−s−1).

Since tr M ≤ ρ₁²µ(C), this says that, up to relative error O(ρ₁/ρ₂), the cluster is
concentrated near an affine plane through m of dimension ⌊s⌋+1:
∫_C dist(y, m+W)²dµ(y) = Σ_{i>⌊s⌋+1} λ_i ≤ (d−⌊s⌋−1) c₅ (ρ₁/ρ₂) ρ₁² µ(C), W = span(e₁,…,e_{⌊s⌋+1}).

*Proof.* If I(p,ρ₂) = 0 then µ_far = 0, G ≡ 0, so E(µ_C) = 0 and µ_C = 0. Assume
I(p,ρ₂) > 0. G is C² on a neighbourhood of C (differentiate under the integral; for
y ∈ C and |x−p| ≥ ρ₂ we have |y−x| ≥ |x−p|/2), G(m) = 0, and

  A := DG(m) = ∫ DK(m−x) dµ_far(x)        (symmetric by (K1)).

Taylor's formula on the segment [m,y] ⊂ C gives G(y) = A(y−m) + H(y) with
|H(y)| ≤ ½ sup_{z∈C} ‖D²G(z)‖ |y−m|², and by (K2), ‖D²G(z)‖ ≤ c₂ 2^{s+2} ∫|x−p|^{−s−2}dµ_far
≤ c₂ 2^{s+2} ρ₂^{−1} I(p,ρ₂). Hence N = AM + Err, Err := ∫_C H(y)(y−m)^T dµ, and

  ‖Err‖ ≤ ½ c₂ 2^{s+2} ρ₂^{−1} I(p,ρ₂) ∫_C |y−m|³dµ ≤ 2^{s+4} c₂ (ρ₁³/ρ₂) I(p,ρ₂) µ(C).

Let e_i be orthonormal eigenvectors of M, fix k with λ_k > 0 (otherwise nothing to prove)
and put B_k := Σ_{i≤k} λ_i^{−1} e_i e_i^T ⪰ 0, P_k := Σ_{i≤k} e_i e_i^T = M B_k. Since B_k, 𝔼 ⪰ 0,
(3.2) gives

  0 ≤ tr(B_k 𝔼) = −2 tr(B_k A M) − 2 tr(B_k Err) = −2 tr(A P_k) − 2 tr(B_k Err),

so tr(A P_k) ≤ ‖Err‖ tr B_k ≤ k ‖Err‖/λ_k. By (K3) and |m−x| ≤ (3/2)|x−p| for
|x−p| ≥ ρ₂ ≥ 2ρ₁: tr(A P_k) ≥ (k−s−1) ∫|m−x|^{−s−1}dµ_far ≥ (k−s−1)(2/3)^{s+1} I(p,ρ₂).
Combining, λ_k ≤ k ‖Err‖ / ((k−s−1)(2/3)^{s+1} I(p,ρ₂)), which is the claim. ∎

Remarks. (a) A Λ-nice measure cannot be carried by a plane of dimension < s (mass
distribution principle), so for non-integer s an exactly flat cluster would have to lie
in a plane of dimension exactly ⌈s⌉ = ⌊s⌋+1. Theorem 5.1 is the approximate version.
(b) The same computation with k = r := ⌊s⌋+1 shows that, when λ_r is not small, the far
mass is directionally concentrated near W:
∫|m−x|^{−s−1}|P_W\widehat{(m−x)}|²dµ_far ≥ (r/(s+1))∫|m−x|^{−s−1}dµ_far − r‖Err‖/((s+1)λ_r).
(c) The key input is (K3), i.e. tr(DK(w)P) ≥ (k−s−1)|w|^{−s−1} (for P = I this is
div K = (d−s−1)|w|^{−s−1} > 0, the positivity used in [JN2, Lemma 9.3]): the far field is
anti-confining on average, so a cluster can be confined in at most ⌊s⌋+1 directions.

## 6. Consequences for gap configurations

**Corollary 6.1 (exact stagnation is short) [proved].** Let µ be Λ-nice reflectionless,
s ≥ 1, p ∈ R^d, ρ > 0 with µ(B̄(p,ρ)) > 0. If t ↦ µ(B̄(p,t)) is constant on [ρ, Γρ) with
Γ ≥ 2 (equivalently supp µ ∩ {ρ < |x−p| < Γρ} = ∅), then

  S(p,Γρ) ≥ (Γ/c₄) D(p,ρ),  in particular  Γ ≤ c₄ Λ / D(p,ρ).

*Proof.* Theorem 4.1 with ρ₁ = ρ, ρ₂ = Γρ. ∎

So across an empty annulus the density must increase by the factor Γ/c₄. For growth this
is weak: if µ(B(0,R)) ≈ R^a, exact stagnation starting at R is only excluded beyond the
ratio c₄ΛR^{s−a}.

**Corollary 6.2 (lacunary thin shells) [proved].** Let β ≥ 1 and λ ≥ 2 with λ > c₄β^s.
Suppose there are p ∈ R^d and radii 0 ≤ a₁ ≤ b₁ < a₂ ≤ b₂ < … with b_k → ∞, b_k ≤ βa_k for
k ≥ 2, a_{k+1} ≥ λb_k for k ≥ 1, and supp µ ⊂ ⋃_k {a_k ≤ |x−p| ≤ b_k}. If µ is Λ-nice and
reflectionless for R^s (s ≥ 1), then µ = 0.

*Proof.* Put D_k := D(p,b_k) and σ := sup_{k≥1} D_k ≤ Λ. For τ ≥ a_{k+1}: if τ ∈ [a_j,b_j]
(j ≥ k+1) then D(p,τ) ≤ µ(B̄(p,b_j))/a_j^s ≤ β^s D_j; if τ ∈ (b_j,a_{j+1}) then µ(B̄(p,τ)) =
µ(B̄(p,b_j)) and D(p,τ) ≤ D_j. Hence S(p,a_{k+1}) ≤ β^s σ. Theorem 4.1 with ρ₁ = b_k,
ρ₂ = a_{k+1} ≥ λb_k ≥ 2b_k gives D_k ≤ (c₄/λ) S(p,a_{k+1}) ≤ (c₄β^s/λ) σ for every k, so
σ ≤ (c₄β^s/λ)σ, whence σ = 0 and µ(B̄(p,b_k)) = 0 for all k. ∎

Example: µ = Σ_k m_k σ_k, σ_k the normalised surface measure of the sphere S(p,λ^k), with
0 < m_k ≤ Λ'λ^{ks}. These measures are nice, can have any growth µ(B_R) ≈ R^a with
a ∈ (0,s], and are excluded by Corollary 6.2 once λ > c₄; the corollary allows arbitrary
(e.g. fractal) structure inside each shell. Gap configurations of this type are the
natural slow-growth candidates; the obstruction to treating general measures is that real
annuli are light, not empty (§7, §10).

## 7. The virial inequality without a gap

**Proposition 7.1 [proved].** Let µ be Λ-nice reflectionless for R^s, s ≥ 1, p ∈ R^d,
ρ > 0, ρ₂ ≥ 8ρ, and µ(B̄(p,ρ)) > 0. Let ψ(x) := min(1, max(0, 2 − |x−p|/ρ)),
m := ∫xψ dµ / ∫ψ dµ ∈ B̄(p,2ρ), F(y) := (y−m)ψ(y), Ω := B̄(p,ρ₂/2). Then

  ¼∬_{Ω²}|x−y|^{1−s}(ψ(x)+ψ(y)) dµdµ + ¼∬_{Ω²}|x−y|^{−s−1}(|x−m|²−|y−m|²)(ψ(x)−ψ(y)) dµdµ
     = ∫_{|x−p|>ρ₂/2} R(Fµ)(x) dµ(x),     R(Fµ)(x) := ∫K(x−y)·F(y)dµ(y),               (7.1)

and consequently

  ½(2ρ)^{1−s} µ(B̄(p,ρ))² ≤ ½E(µ|_{B̄(p,ρ)}) ≤ (9/4) X + s(s+1)2^{s+6} ρ² µ(B̄(p,2ρ)) S(p,ρ₂/2)/ρ₂,  (7.2)

where X := ∬_{(x,y)∈Ω², ψ(x)≠ψ(y)} |x−y|^{1−s} dµ(x)dµ(y) (cross energy at the cut).

*Proof.* f_k := F_k ∈ Lip_0 has ∫f_k dµ = 0. Apply (3.1) with θ(x) := min(1, max(0,
ρ₂/2 + 1 − |x−p|)), so {θ = 1} = Ω ⊃ a neighbourhood of supp ψ = B̄(p,2ρ), take the k-th
component of ⟨R(f_kµ),1⟩_µ = 0 and sum over k. The first term of (3.1) gives
−½∬_{Ω²}|x−y|^{−s−1}(x−y)·(F(x)−F(y)), and with a = x−m, b = y−m the algebraic identity
(a−b)·(aψ_x − bψ_y) = ½|a−b|²(ψ_x+ψ_y) + ½(|a|²−|b|²)(ψ_x−ψ_y) turns it into minus the
left side of (7.1). The second term of (3.1) is the right side. This proves (7.1).
For (7.2): the first term of (7.1) is ≥ ½E(µ|_{B̄(p,ρ)}) ≥ ½(2ρ)^{1−s}µ(B̄(p,ρ))². In the
second term the integrand vanishes unless ψ(x) ≠ ψ(y); by symmetry assume ψ(y) > 0, so
|y−m| ≤ 4ρ, whence ||a|²−|b|²| ≤ |x−y|² + 8ρ|x−y| and |ψ_x−ψ_y| ≤ min(1,|x−y|/ρ), so
|(|a|²−|b|²)(ψ_x−ψ_y)| ≤ 9|x−y|²; the second term is at most (9/4)X in absolute value.
For the right side, |x−p| > ρ₂/2 ≥ 4ρ and (M3) (with r = 2ρ) give
|R(Fµ)(x)| ≤ s2^{s+1}|x−p|^{−s−1}∫|y−m|²ψ dµ ≤ s2^{s+5}ρ²µ(B̄(p,2ρ))|x−p|^{−s−1}, and
I(p,ρ₂/2) ≤ 2(s+1)S(p,ρ₂/2)/ρ₂ by (M2). ∎

In (7.2) all three terms are ≍ ρ^{s+1} for the flat measure H^s|_V, p ∈ V: the inequality
is balanced, and it yields information only when the cut-off region is light.

**Corollary 7.2 (weak light-annulus lemma) [proved].** In the setting of Prop. 7.1 let
m_A := µ(B̄(p,ρ₂/2)∖B̄(p,ρ)). If

  m_A ≤ (2^{1−s}/(36s)) (ρ/ρ₂) (D(p,ρ)/Λ) µ(B̄(p,ρ)),

then D(p,ρ) ≤ s(s+1)2^{2s+8} (ρ/ρ₂) S(p,ρ₂/2).

*Proof.* Pairs counted in X have a point in A := {ρ < |·−p| < 2ρ}, or one point in
B̄(p,ρ) and the other in Ω∖B(p,2ρ) (then |x−y| ≥ ρ). By (M1) (Ω ⊂ B(x,ρ₂) for x ∈ Ω),
X ≤ 2sΛρ₂ m_A + 2ρ^{1−s}µ(B̄(p,ρ)) m_A. Under the hypothesis (note ρ/ρ₂ ≤ 1/8, D ≤ Λ) each of
(9/2)sΛρ₂m_A and (9/2)ρ^{1−s}µ(B̄(p,ρ))m_A is ≤ ¼·½(2ρ)^{1−s}µ(B̄(p,ρ))², so (7.2) gives
¼(2ρ)^{1−s}µ(B̄(p,ρ))² ≤ s(s+1)2^{s+6}ρ²µ(B̄(p,2ρ))S(p,ρ₂/2)/ρ₂, and µ(B̄(p,2ρ)) ≤ 2µ(B̄(p,ρ)). ∎

**Corollary 7.3 (light-annulus lemma for diffuse annuli) [proved].** In the setting of
Prop. 7.1 suppose, for some K₀ ≥ 0,

  sup_{x ∈ Ω∖B̄(p,ρ)} ∫_Ω |x−y|^{1−s} dµ(y) ≤ K₀ ρ D(p,ρ)    and    m_A ≤ 2^{1−s}µ(B̄(p,ρ))/(18(K₀+1)).

Then D(p,ρ) ≤ s(s+1)2^{2s+8} (ρ/ρ₂) S(p,ρ₂/2).

*Proof.* As in 7.2, X ≤ 2m_A K₀ρD(p,ρ) + 2ρ^{1−s}µ(B̄(p,ρ))m_A = 2(K₀+1)ρ^{1−s}µ(B̄(p,ρ))m_A,
so (9/4)X ≤ ¼(2ρ)^{1−s}µ(B̄(p,ρ))² by the hypothesis, and conclude as before. ∎

(The potential at annulus points is always ≥ (3ρ)^{1−s}µ(B̄(p,ρ)) = 3^{1−s}ρD(p,ρ), from the
inner ball alone; the hypothesis says the annulus mass adds at most a bounded factor.)

## 8. Conditional power growth along a sequence

**(LAL) Light Annulus Lemma — conjectural.** There are η ∈ (0,1] and C_* < ∞, depending
only on (d,s,Λ), such that for every Λ-nice reflectionless µ for R^s, every p ∈ R^d, ρ > 0
and λ ≥ 8:

  µ(B̄(p,λρ/2)∖B̄(p,ρ)) ≤ η µ(B̄(p,ρ))   ⇒   D(p,ρ) ≤ (C_*/λ) S(p,λρ/2).

Known cases: η = 0 (Theorem 4.1, C_* = 2c₄); diffuse annuli (Cor. 7.3); threshold
η·(D(p,ρ)/Λ)/λ instead of η (Cor. 7.2).

**Theorem 8.1 [conditional on LAL].** Assume LAL and fix λ ≥ 8 with λ > C_*. Put
a₀ := log(1+η)/log(λ/2) ∈ (0,s]. Let µ ≠ 0 be Λ-nice reflectionless, p ∈ R^d, ρ₀ > 0 with
µ(B̄(p,ρ₀)) > 0. Then there are t_i → ∞ with µ(B̄(p,t_i)) ≥ (t_i/ρ₀)^{a₀} µ(B̄(p,ρ₀)). In
particular limsup_{R→∞} µ(B(0,R))/R^{a₀} > 0, i.e. (P'_{a₀}). If LAL holds with
1+η = (λ/2)^a for some a > s/2 and some admissible λ, this gives JN's exponent along a
sequence.

*Proof.* Claim: for every ρ with µ(B̄(p,ρ)) > 0 there is t ≥ λρ/2 with
µ(B̄(p,t)) ≥ (t/ρ)^{a₀}µ(B̄(p,ρ)). If µ(B̄(p,λρ/2)∖B̄(p,ρ)) > ηµ(B̄(p,ρ)), take t = λρ/2:
µ(B̄(p,t)) > (1+η)µ(B̄(p,ρ)) = (t/ρ)^{a₀}µ(B̄(p,ρ)). Otherwise LAL gives
S(p,λρ/2) ≥ (λ/C_*)D(p,ρ) > D(p,ρ), so there is t ≥ λρ/2 with D(p,t) > D(p,ρ), i.e.
µ(B̄(p,t)) > (t/ρ)^s µ(B̄(p,ρ)) ≥ (t/ρ)^{a₀}µ(B̄(p,ρ)) (a₀ ≤ s since 1+η ≤ 2 ≤ (λ/2)^s).
Iterate the claim from t₀ = ρ₀ (t_{i+1} ≥ 4t_i) and multiply the ratios. For the centre 0
use B(0,R+|p|) ⊃ B̄(p,R). ∎

## 9. Routes tried that fail

9.1 [failed] Quantitative Lemma 10.1 along doubling radii (the suggested angle). Running
the proof of [JN2, Lemma 10.1] (under (10.1)) with Lemma 2.1 and δ ≈ (D(3R)/Λ)^{1/s}
suggests, for doubling radii, a bound of the form
µ(B_R)^{−1}|⟨R(ψ_Rµ),1⟩_µ| ≲ ∫_{|x|≥R}|x|^{−s}dµ + Λ^{1−1/s}D(3R)^{1/s} (constants not
tracked; not used anywhere). But in the regime to be excluded (µ(B_R) ≤ CR^a for all
large R, a < s) condition (10.1) holds, Lemma 10.1 applies exactly (Lemma 2.1), and
⟨R(φµ),1⟩_µ = 0 for every φ ∈ Lip_0: the estimate bounds a quantity that vanishes. The
resulting identities are first-moment identities. Example: for an isolated cluster as in
Prop. 3.2, φ = θ₁ gives ∫_C R(µ_far)dµ_C = 0 ("zero net force"; R(µ_far) converges by
(10.1)). They carry no scale, hence no growth information. Scale enters first at the
second moment, which is what §3–§7 use.

9.2 [failed] Monotone test fields F = ∇Φ, Φ convex (e.g. F = x/|x|): the integrand
(x−y)·(F(x)−F(y))|x−y|^{−s−1} is ≥ 0, but F is neither compactly supported nor mean-zero;
for infinite µ the pairing is ∞ − ∞, and cutting F off at scale r produces an error
≍ µ(B_{2r}∖B_r)·(local energy) of the same order as the main term (cf. (7.2), F4 of NOTE).

9.3 [failed] Iterating (7.2) at one centre: it gives E(µ|_{B_R}) ≥ cR^{a₀} with a small
a₀ when annuli are diffuse, but E(µ|_{B_R}) ≤ 2sΛRµ(B_R) converts this only into
µ(B_R) ≳ R^{a₀−1}, useless unless a₀ > 1.

9.4 [failed] Mass-normalised blow-downs µ(R·)/µ(B(0,R)): not uniformly nice or diffuse
when D(R) → 0, so [JN1, §8] does not apply (NOTE F5). Density-normalised blow-downs tend
to 0 in the regime of interest.

9.5 [failed] LAL ⇒ (P_a) for all large R: the dichotomy in Theorem 8.1 is compatible with
long stagnation ranges followed by large jumps (the "light" alternative produces some
t ≥ λρ/2, uncontrolled from above). Exact stagnation from R is bounded only by the ratio
c₄Λ/D(0,R) (Cor. 6.1), which is large exactly in the slow-growth regime.

## 10. The main gap: smallest missing lemma

The smallest missing ingredient is **LAL** (§8). Evidence:
(i) it holds for empty annuli with explicit constants (Theorem 4.1);
(ii) it holds when the annulus mass is diffuse at scale ρ₂ relative to the inner density
(Cor. 7.3); the proof shows that the only obstruction is the cross energy X between the
inner ball and the annulus mass, which (M1) bounds by sΛρ₂m_A, i.e. it is large only if
the annulus contains light but locally dense pieces (density ≍ Λ at scales ≪ ρ);
(iii) such pieces are themselves clusters, to which Theorem 4.1 applies at their own scale
(they cannot be isolated by gaps of ratio > c₄Λ/(their density)), and Theorem 5.1 forces
any isolated piece to be nearly (⌊s⌋+1)-flat — this suggests a multiscale (stopping-time)
proof of LAL, which we did not complete;
(iv) LAL is consistent with flat measures: for p ∈ V the hypothesis would need
(λ/2)^s − 1 ≤ η, false for λ ≥ 8, η ≤ 1; for p ∉ V the annulus/ball mass ratio is even larger.
Even with LAL, the statement for all large R (Q_JN) needs a second ingredient bounding
stagnation ranges (9.5).

## 11. Heuristic remarks (no claims)

11.1 The exponent s/2. For regularly varying growth µ(B_R) ≈ R^a, the far-field
interaction ∬_{|x−y|≥1}|x−y|^{−s}dµdµ ≈ Σ_k µ(B_{2^k})²2^{−ks} is finite iff a < s/2. We found
no argument in which s/2 is a genuine threshold (Theorem 4.1 and Prop. 7.1 are
insensitive to it); [JN2] give no explanation.
11.2 Homogeneous cones (µ(tA) = t^aµ(A)): all identities above are dilation invariant, so
for cones they impose shape constraints only (Theorem 5.1-type), not exponent constraints.
Deciding (Q_s) for cones reduces to classifying homogeneous reflectionless measures of
degree a < s, e.g. radial densities |y|^{a−k}dH^k on k-planes, whose s-Riesz transform is
computable by the Riesz composition formula (not carried out here).
11.3 Force balance picture. Reflectionless = equilibrium of the (s−1)-Riesz energy under
mean-zero transport. Far mass confines a cluster only through its quadrupole, whose trace
is positive (anti-confining) for s < d−1; hence isolated clusters are light (Thm 4.1) and
nearly (⌊s⌋+1)-flat (Thm 5.1). A proof of growth must show that light, nearly flat
clusters cannot be the whole picture at all large scales.
