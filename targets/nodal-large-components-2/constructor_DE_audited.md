Curated by Paata Ivanisvili

# N091, second round: constructor's second file

Wednesday 30 December 2026. Continues constructor.md (frozen). F = random plane wave, f_n = random spherical harmonic of degree n on the sphere S_n of radius n; [NDB] = paper `nodal-domains-bounded`. Two results that show what is missing for the exponent −2: boundedness of the nodal domains gives it along a sequence of scales (Part D); fast decay of correlations gives the four-arm bound cR^{−2} at all scales, without positive association and without crossing estimates (Part E).

| | Statement | Status |
|---|---|---|
| D | stationary planar field with bounded nodal domains: ∫_1^∞ rν(r)dr = ∞, so ν(r) ≥ r^{−2}(log r)^{−1−ε} for arbitrarily large r (ν(r) = mean number per unit area of nodal lines of diameter ≥ r) | [proved] |
| D.1 | the same for F and for lim n^{−2}E N_R(f_n) | [conditional on the boundedness of the nodal domains of F] |
| D′ | plane wave in a half-plane: mean number λ(r) of nodal arcs of span ≥ r per unit length: ∫_1^∞ λ = ∞ | [proved], from [NDB], Theorem 1 |
| E | F = q∗W, q with its derivatives decaying faster than the power −5, invariant under rotation by 90°: π₄(R) ≥ cR^{−2} for all R ≥ 1; no positive association, no crossing estimate | [proved] |

## Part D. Bounded nodal domains force the exponent −2 along a sequence of scales

Let G be a stationary random field on ℝ² with C² paths such that almost surely 0 is not a critical value of G, and such that the mean number of points of the unit square Q = [0,1)² with G = ∂₁G = 0 is finite (true for F, and for every stationary Gaussian C² field for which (G,∂₁G,∂₁₁G)(0) is non-degenerate). For a bounded component Γ of {G = 0} (a Jordan curve) let int Γ be the bounded component of ℝ²∖Γ and p(Γ) its lowest point (the leftmost one if there are several). Let
 ν(r) := E #{Γ: p(Γ) ∈ Q, diam Γ ≥ r} (r ≥ 0),
the mean number per unit area of nodal lines of diameter ≥ r; ν(0) < ∞, because G = ∂₁G = 0 at p(Γ).

**Theorem D.** Suppose that almost surely all components of {G = 0} and of {G ≠ 0} are bounded. Then ∫_1^∞ r ν(r) dr = ∞. Consequently, for every ε > 0,
 ν(r) ≥ r^{−2}(log r)^{−1−ε} for arbitrarily large r.
More precisely, for every R > 0 the mean number D(R) of nodal lines Γ with 0 ∈ int Γ and diam Γ ≤ R satisfies D(R) ≤ (π/2)∫_0^R r ν(r) dr, and D(R) → ∞.
*Proof.* *Infinitely many nodal lines surround 0.* Almost surely G(0) ≠ 0. Let w₀ ∋ 0 be the nodal domain of 0. It is bounded, and its boundary consists of finitely many disjoint Jordan curves in {G = 0}; one of them, Γ₀, satisfies w₀ ⊂ int Γ₀. On the outer side of Γ₀ there is a nodal domain w₁ ⊂ ℝ²∖(Γ₀ ∪ int Γ₀) with Γ₀ ⊂ ∂w₁. It is bounded; let Γ₁ ⊂ ∂w₁ be the curve with w₁ ⊂ int Γ₁. As w₁ lies outside Γ₀, Γ₁ ≠ Γ₀, so Γ₀∩Γ₁ = ∅, and from Γ₀ ⊂ ∂w₁ we get Γ₀ ⊂ int Γ₁, hence int Γ₀ ⊂ int Γ₁ ∋ 0. Continuing we get infinitely many different curves Γ₀, Γ₁, … with 0 ∈ int Γ_j. So D(R) → ∞ by monotone convergence.
*Mass transport.* For z, w ∈ ℤ² let m(z,w) := E Σ{|int Γ ∩ (w+Q)| : p(Γ) ∈ z+Q, diam Γ ≤ R}. By stationarity m(z,w) = m(0,w−z), so Σ_z m(z,0) = Σ_w m(0,w). The left side is ∫_Q E#{Γ: x ∈ int Γ, diam Γ ≤ R}dx = D(R). By the isodiametric inequality |int Γ| ≤ (π/4)(diam Γ)², the right side is at most (π/4)E Σ_{p(Γ)∈Q}(diam Γ)²1{diam Γ ≤ R} ≤ (π/4)∫_0^R 2rν(r)dr. As ∫_0^1 rν(r)dr ≤ ν(0) < ∞, the integral over [1,∞) is infinite. If ν(r) < r^{−2}(log r)^{−1−ε} for all large r, it would be finite. ∎

**Corollary D.1.** (a) If the nodal domains of the random plane wave are bounded (conjecture; open), then for every ε > 0 there are arbitrarily large R with
 liminf_{n→∞} n^{−2}E N_R(f_n) ≥ R^{−2}(log R)^{−1−ε} and liminf_{T→∞}T^{−2}E N_R(T;F) ≥ R^{−2}(log R)^{−1−ε}.
(b) The assumption holds, for instance, for all Gaussian fields in Theorem 4 of [NDB] (spectral measure comparable to that of a non-negative covariance, with mass near 0), where no rate of decay and no symmetry is assumed.
*Proof.* (a) For F the lattice squares give T^{−2}E N_R(T;F) → πν(R) from below: the nodal lines with p(Γ) ∈ z+Q, diam Γ ≤ K, z+Q ⊂ B(0,T−K), are counted; let T → ∞, then K → ∞. For f_n fix R′ > R and K. In a coupling in which f_n → F in C² on compact subsets of a chart, every nodal line Γ of F with p(Γ) ∈ Q, R′ ≤ diam Γ ≤ K is for large n close to a nodal line of f_n, and different lines to different ones. By Fatou's lemma and the invariance under rotations liminf n^{−2}E N_R(f_n) ≥ 4π E#{Γ: p(Γ) ∈ Q, R′ ≤ diam Γ ≤ K}; let K → ∞ and R′ ↓ R: the right side tends to 4πν(R+), and ν(R+) ≥ ν(2R). Use the theorem with ε/2 at the scale 2R. ∎

**Theorem D′ (half-plane; unconditional for the plane wave).** Let H = {x₂ ≥ 0}, and let λ(r) be the mean number, per unit length of ∂H, of components of {F = 0}∩H whose two end points on ∂H have distance ≥ r. Then ∫_1^∞ λ(r)dr = ∞; so λ(r) ≥ r^{−1}(log r)^{−1−ε} for arbitrarily large r.
(In critical percolation the corresponding exponent, two arms in a half-plane, is 1. From [NDB], Theorem 3(a) and its proof, one has λ(r) ≤ Cr^{−c} with a small c.)
*Proof.* By [NDB], Theorem 1, almost surely all components of {x ∈ H: F(x) ≠ 0} and of {F = 0}∩H are bounded; F has only simple zeros on ∂H, so each of the latter is an oval in the interior or an arc with two end points on ∂H. As above, infinitely many arcs have end points a < 0 < b: the component w₀ of {x ∈ H: F ≠ 0} that contains 0 is bounded, so an arc Γ₀ of its boundary separates it from infinity in H; the component w₁ on the other side of Γ₀ is bounded and is separated from infinity by an arc Γ₁ ≠ Γ₀ that separates also Γ₀ from infinity, and so on. The transport of length along ∂H from the left end point a to the interval [a,b] shows that the mean number of arcs with a < 0 < b and b−a ≤ R is E Σ_{a∈[0,1)}(b−a)1{b−a ≤ R} ≤ ∫_0^R λ(r)dr. Let R → ∞; λ(0) < ∞. ∎

*Remark.* So for the plane wave there is an alternative: either the predicted exponent −2 is correct as a lower bound along a sequence of scales, or there are unbounded nodal domains. In the second case almost surely every path to infinity in them winds around every point infinitely often in both directions ([NDB], Theorem 1).

## Part E. Fast decay of correlations: four arms with probability ≥ cR^{−2} at all scales

For a stationary field G let A_r(x) be the four-arm event of constructor.md, B.0 (non-degenerate zero saddle at x, no other critical zero in B(x,r), no two sectors at x joined in B(x,r)), and
 ϱ_G(r) := p_{(G,∇G)(0)}(0)·E[|det∇²G(0)|1_{A_r(0)} | G(0) = 0, ∇G(0) = 0], π₄^G(r) := ϱ_G(r)/ϱ_G(0+).

**Theorem E.** Let F = q∗W, W white noise on ℝ², q ≢ 0 real, q ∈ C⁵, |∂^αq(x)| ≤ C₀(1+|x|)^{−β} for |α| ≤ 5 with some β > 5, and q(ρx) = q(x) for the rotation ρ by 90°. Then there is c > 0 with π₄^F(R) ≥ cR^{−2} for all R ≥ 1.
No sign condition on the covariance is assumed; no estimate for crossings is used. (Example: spectral density |q̂|² smooth and supported in a thin annulus {1−ε < |ω| < 1+ε}, a random wave with a smoothed spectrum. For critical percolation π₄(R) = R^{−5/4+o(1)}; for fields with positive association the bound follows from crossing estimates.)

### E.1 The state of a function on the torus
Let 𝕋 = ℝ²/Lℤ², g ∈ C²(𝕋) without critical zeros, H^±(g) ⊂ H₁(𝕋;ℤ) = ℤ² the images of H₁({±g > 0};ℤ). Exactly one of the following holds.
 (+) H⁺ = ℤ², H^− = 0; (−) H^− = ℤ², H⁺ = 0; (c) H⁺ and H^− both have rank 1 and are contained in ℤc, where c is a primitive vector, unique up to the sign.
*Proof.* The components of {g = 0} are disjoint Jordan curves. If all are null-homotopic, each bounds a disc in 𝕋; the complement of the union of these discs is connected, lies in one nodal domain, and its homology maps onto ℤ²; all other nodal domains lie in discs. If one component γ is not null-homotopic, its class c is primitive; curves parallel to γ on both sides lie in {g > 0} and in {g < 0}, so ±c ∈ H⁺∩H^−. As disjoint curves have intersection number 0, H⁺ and H^− are orthogonal for the intersection form, so both lie in ℤc. ∎
(This trichotomy is Lemma 4.2 of A. Rivera, Talagrand's inequality in planar Gaussian field percolation, Electron. J. Probab. 26 (2021), arXiv:1905.13317. He uses it for positively correlated fields, to bound the variance of the level at which a non-contractible loop appears.)
We call s(g) ∈ {+,−}∪{±c} the *state* of g. It is determined by H⁺(g) alone, and by H^−(g) alone. Clearly s(−g) = −s(g) in the cases (±), and s(g∘ρ^{−1}) = ρ·s(g), where ρ fixes + and −, while ρc ≠ ±c for every primitive c.

### E.2 The periodic field changes its state
Let L ≥ L₀, W_L white noise on 𝕋, q_L(x) = Σ_{v∈Lℤ²}q(x+v), f := q_L∗W_L: a stationary Gaussian field on 𝕋 with paths in C⁴, invariant in law under ρ and under f ↦ −f. Its spectral measure charges all points k ∈ (2π/L)ℤ² with q̂(k) ≠ 0; as q̂ is continuous, these contain, for L ≥ L₀, a block {k₀+(2π/L)(i,j): 0 ≤ i,j ≤ 5}.
**Lemma E.1.** (f,∇f,∇²f,∂_e³f)(x) (e a unit vector) and (f(x),∇f(x),f(y),∇f(y)), x ≠ y in 𝕋, are non-degenerate.
*Proof.* First vector: a polynomial of degree ≤ 3 that vanishes on the block is 0. Second one: let P(k)+Q(k)e^{i⟨k,v⟩} = 0 on the block, P, Q of degree ≤ 1, v = y−x ∉ Lℤ². One of z_j = e^{2πiv_j/L}, j = 1,2, is not 1, say z₁. On each line i = 0,…,5 of the block the sequence Q·z₁^i (up to a constant factor) satisfies the recurrences (S−z₁)² = 0 and, being −P, (S−1)² = 0 (S = shift). As z₁ ≠ 1 the two polynomials are coprime, so the sequence vanishes. So Q = 0 on the block, Q ≡ 0, and P ≡ 0. ∎
Let f′ be an independent copy, f_t := cos t f+sin t f′, 0 ≤ t ≤ π/2. By Lemma E.1 and Bulinskaya's lemma almost surely f_t has a critical zero only for finitely many t, for each of them only one, x, it is non-degenerate, and ∂_tf_t(x) ≠ 0. Between these times the state is constant.
**Lemma E.2.** If the state changes at t, with the critical zero x, then A_r(x) holds for f_t for all r < L/2.
*Proof.* If x is a local extremum, a component contained in a small disc appears or disappears, and H^± do not change. Let x be a saddle, and let two sectors at x, positive ones, say, be joined by a path in {f_t > 0}∩B(x,r); B(x,r) is an embedded disc. For small η the set {f_{t±η} > 0} is, on one side of t, up to isotopy the set on the other side with a bridge at x added. The path persists; so the bridge adds to H⁺ only the class of a loop in B(x,r), which is 0. So H⁺, and hence the state, does not change. For negative sectors use H^−. ∎
**Lemma E.3.** ϱ_f(r) ≥ c/L² for all r < L/2, with an absolute constant c > 0 times σ_L^{−1}, σ_L² = E f(0)².
*Proof.* P(s(f) = +) = P(s(f) = −) ≤ ½, and P(s(f) = c) = P(s(f) = ρc) ≤ ½ for every class. So P(s(f) ≠ s(f′)) = 1−Σ_σP(s(f) = σ)² ≥ ½, and the mean number of pairs (t,x), 0 ≤ t ≤ π/2, for which x is a critical zero of f_t with A_r(x), is ≥ ½. By the Kac–Rice formula it is (π/2)·L²·(2/π)^{1/2}σ_L·ϱ_f(r), because ∂_tf_t is an independent copy of f. ∎

### E.3 Comparison with the plane
Let L be large, 0 < θ ≤ (β−5)/4, λ := log L, ε₀ := L^{−4−3θ}, r ≤ L/4−3. Let W be white noise on ℝ², W_L its restriction to [−L/2,L/2)², extended periodically. For |x|_∞ ≤ L/4 and |u|_∞ ≤ L/2, v ∈ Lℤ²∖0 we have |x−u−v|_∞ ≥ L/4; so for |α| ≤ 5
 Var ∂^α(F−f)(x) ≤ C∫_{[−L/2,L/2)²}(Σ_{v≠0}|∂^αq(x−u−v)|)²du ≤ C L^{2−2β}
(for the part of W outside the square and for its periodic counterpart). Let F̂ be F minus its regression on (F(0),∇F(0)), and f̂ likewise; their laws are those of F and f conditioned on F(0) = 0, ∇F(0) = 0. As the covariances differ by O(L^{1−β}), with probability ≥ 1−L^{−10}
 (E.1) ‖F̂−f̂‖_{C²(B(0,L/4))} ≤ ε₀, ‖f̂‖_{C³(B(0,L/4))} ≤ λ.
Let s := L^{−1−θ/2}, D := |det∇²f̂(0)|, d₀ := s/(C₁λ²), and let 𝒢 be the event that (E.1) holds, D ≥ s, and there is no y with d₀ ≤ |y| ≤ L/4−1 and |f̂(y)|, |∇f̂(y)| ≤ 4ε₀.
*(i) On 𝒢 the event A_{r+1}(0) for f̂ implies A_r(0) for F̂.* Let h_u = f̂+u(F̂−f̂), 0 ≤ u ≤ 1. The eigenvalues of ∇²f̂(0) are ≥ s/(2λ) in modulus, so |∇f̂(y)| ≥ (s/4λ)|y| for |y| ≤ d₀, while |∇(F̂−f̂)(y)| ≤ ε₀|y|; so 0 is the only critical point of h_u in B(0,d₀). If d₀ ≤ |y| ≤ L/4−1 and h_u(y) = 0, then |f̂(y)| ≤ ε₀, |∇f̂(y)| > 4ε₀, |∇h_u(y)| > 3ε₀. So the zero set of h_u moves with a speed ≤ ⅓ (and ≤ |y| near 0), and the pairs (B(0,L/4−2),{h_u > 0}) are related by an isotopy that fixes 0 and moves points by ≤ ⅓.
*(ii) E[D1_{𝒢^c}] ≤ L^{−2−θ/4}.* If (E.1) fails: ≤ (E D²)^{1/2}L^{−5}. E[D1{D < s}] ≤ Cs² = CL^{−2−θ} (bounded density of D near 0). Third condition: use a net of mesh ε₀/λ. For |y| ≥ 1 the vector (f̂(y),∇f̂(y)) has a density bounded uniformly in L and y (Lemma E.1 for F in place of f, decay of the covariance as |y| → ∞, and compactness), D ≤ λ²: contribution ≤ Cλ²·L²(λ/ε₀)²ε₀³ = Cλ⁴L^{−2−3θ}. For d = |y| ∈ [d₀,1] the density is ≤ Cd^{−5}, because ∇f̂(y) = ∇²f̂(0)y+O(d²), f̂(y)−½⟨∇f̂(y),y⟩ = −D³f̂(0)(y,y,y)/12+O(d⁴), and the third order jets are non-degenerate; moreover |∇²f̂(0)y| ≤ 5ε₀+Cλd² implies D ≤ Cλ²(d+ε₀/d) ≤ 2Cλ²d. So the contribution is ≤ Σ_{d dyadic}(λ/ε₀)²d²·Cε₀³d^{−5}·λ²d ≤ λ^Cε₀d₀^{−2} ≤ L^{−2−θ}.
*(iii)* On 𝒢 also |det∇²F̂(0)| ≥ ½D. Hence, with Lemma E.3 (applied to r+1) and p_F, p_f bounded above and below,
 ϱ_F(r) ≥ c E[|det∇²F̂(0)|1_{A_r(0;F̂)}] ≥ (c/2)(E[D1_{A_{r+1}(0;f̂)}]−E[D1_{𝒢^c}]) ≥ c′L^{−2}−L^{−2−θ/4} ≥ c″L^{−2}.
With L = 4r+12 this is the theorem for R ≥ R₀; for R < R₀ use π₄^F(R) ≥ π₄^F(R₀). ∎

### E.4 Remarks
1. *Why the torus.* The argument for the projective plane in the paper needs curvature; on a flat torus the four-arm event is transferred to the plane without loss, if the field has a periodic version that is close to it. For the plane wave there is none: J₀ is not summable, and its spectral measure is singular. On B(0,R) one can replace F by a random wave on 𝕋 with frequencies in (2π/L)ℤ² near the unit circle, but the best error that one can hope for is R²/L² (sphere: R³/n²).
2. *Random waves with spectral width ε* (radial smooth spectral density in {||ω|−1| < ε}). Here q(x) decays on the scale 1/ε, and the same proof gives π₄(R) ≥ c_δ min(R^{−2}, ε^{2+δ}) with c_δ independent of ε, because all non-degeneracy constants stay bounded as ε → 0. [sketch; the uniformity in ε was not written out]
3. *Fields on the torus.* E.1–E.2 hold for every smooth stationary Gaussian field on 𝕋 that is invariant under ρ and satisfies the conclusion of Lemma E.1: the mean number of zero saddles with four arms to distance L/2 on the path f_t, 0 ≤ t ≤ π/2, is at least ½.
4. *What is missing for components.* For fields as in Theorem E let u(r) be the probability that no nodal line crosses the annulus {r < |x| < r^{1+ε}}. Two such annuli, separated by a gap, are almost independent, and by the symmetry f ↦ −f each of the two signs has a circuit with probability ≥ u/2; two circuits of different signs enclose a nodal line. So ν(r) ≥ r^{−2−O(ε)}u(r)u(r^{1+2ε}). The missing estimate is u(r) ≥ r^{−ε}: one has to exclude that nodal lines cross almost every annulus, as for a space-filling curve. For positively associated fields this is the box-crossing property.
5. *Components for fields as in Theorem E.* The conversion of Part B (B.1–B.4, B.6–B.8 of constructor.md) uses only the non-degeneracy of jets at finitely many points and bounds for derivatives. With π₄(R) ≥ cR^{−2} in place of Proposition B.11 it should give E N_R(T;F) ≥ c_δT²R^{−4−δ}. [not written out]
6. *Literature (short search on 30 December 2026, not exhaustive).* No four-arm lower bound without positive association was found. Related: Rivera (above); Muirhead–Rivera–Vanneuville, The phase transition for planar Gaussian percolation models without FKG (arXiv:2010.11770), Section 4.1, with an UPPER bound C/R for the density of saddles that have four level arms to distance R at their own level; Beffara–Gayet, Percolation without FKG (arXiv:1710.10644), box-crossing for some discrete models near product measures.
