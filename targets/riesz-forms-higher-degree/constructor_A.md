Curated by Paata Ivanisvili

# The s-Riesz transform beyond the three-point pairs: positivity of the measure does not help, and for non-integer s the Wolff energy is the density oscillation (N037, N041, N045, N050, N056)

Constructor A. Tuesday 22 December 2026, started 02:53 PT; this version 04:25 PT.

**Status: OBSTRUCTION (Theorem 1, proved, using the exact certificates of [A2]) and a REFORMULATION valid for all pairs (Theorem 2 and Corollary 3, proved).** The five problems are not solved here for any new pair (s,d).

1. *Obstruction.* For s ≥ 62 and d−s ≥ 36, and for s ≥ 32 and d−s ≥ 60, the three-point method stays impossible even when one uses that the measure is positive at all three points: if c·p_s is a sum of kernels that are positive semi-definite in two of the points for each position of the third
   point, plus a kernel that is ≥ 0 for all triangles, then c = 0. In [A2] only the first kind of kernel was allowed. The dual object is explicit: the "fractional s-plane" F^{−(d−s)/2}, F = 16·area², plus a small multiple of a certificate of [A2].
2. *Reformulation.* For every non-integer s ∈ (0,d) and every finite measure with growth, the Wolff energy is comparable, up to the usual error Λ²μ(R^d), with the energy of the density oscillation, ∫∫_0^∞∫_1^2|θ(x,λr)−θ(x,r)|²dλ(dr/r)dμ(x), θ(x,r) = μ(B(x,r))/r^s. So the Mateu–Prat–Verdera
   conjecture for (s,d) says exactly: the s-Riesz transform of μ is bounded in L²(μ) if and only if μ has growth and its density oscillation satisfies a Carleson condition. For s = 1 in the plane this criterion is a theorem of Tolsa (2016). This is the scalar, radial (l = 0) quantity whose multiplier is the
   problem in the three-point identity.

**Not claimed:** anything about the truth of N037, N041, N045, N050, N056 for the open pairs; anything about forms with four or more points (Section 6 has remarks only).

**References used as black boxes:** [I] = `targets/riesz-square-function/constructor_A.md` (passed audit and blind reconstruction); [A] = `targets/riesz-null-forms-integer/constructor_A.md` and [A2] = `constructor_A2.md` of the same folder (both to be audited; Theorem 1 depends on them, Theorem 2 does not);
Marstrand's theorem [Mat95, Theorem 14.10].

---

# 1. Claims

> **Notation.** 1 < s < d, d an integer, δ = d−s, K(u) = u|u|^{−s−1}, P = |x−y|², Q = |x−z|², R = |y−z|²; M and μ are the largest and smallest of the three distances; 𝒯 is the set of triples (P,Q,R) of three distinct points. p_s(P,Q,R) = K(x−y)·K(x−z)+K(y−x)·K(y−z)+K(z−x)·K(z−y).
> A *kernel of order s* is a continuous function B on 𝒯, homogeneous of degree −s, with B(P,Q,R) = B(Q,P,R); B_x(y,z) := B(P,Q,R).
>
> **Theorem 1.** Let (s_0,d_0) have a strict dual certificate in the sense of [A2, Section 1] (this holds for (31,91), (61,97) and (101,202)). Let d be an integer and s a real number with s = s_0 and d ≥ d_0, or with s ≥ s_0+1 and d−s ≥ d_0−s_0. Let c ≥ 0, let B and N be kernels of order s, N symmetric in all three
> arguments, with |B|+|N| ≤ C M^{−s−1}μ^{1−s}, and suppose
>  (1.1) c·p_s(P,Q,R) = B(P,Q,R)+B(P,R,Q)+B(Q,R,P)+N(P,Q,R) on 𝒯;
>  (1.2) ∬B_x(y,z)ρ(y)ρ(z)dydz ≥ 0 for every x ∈ R^d and every real ρ ∈ C_c^∞(R^d∖{x});
>  (1.3) N ≥ 0 on 𝒯.
> Then c = 0. If (s,d) = (s_0,d_0), then also B = 0 and N = 0.
> In particular the conclusion holds for all s ≥ 62 with d−s ≥ 36 and for all s ≥ 32 with d−s ≥ 60.
>
> **Definition.** 0 < s < d. A measure is a non-negative Borel measure on R^d, finite on bounded sets; it has *growth* Λ if μ(B(x,r)) ≤ Λr^s for all x ∈ R^d, r > 0 (open balls). θ(x,r) = μ(B(x,r))/r^s. For a finite measure μ put
>  W(μ) = ∫∫_0^∞ θ(x,r)² (dr/r) dμ(x),  D(μ) = ∫∫_0^∞∫_1^2 |θ(x,λr) − θ(x,r)|² dλ (dr/r) dμ(x).
>
> **Theorem 2.** Let 0 < s < d and let s be not an integer. There is a constant C = C(d,s) with W(μ) ≤ C(D(μ) + Λ²μ(R^d)) for every finite measure μ with growth Λ. (Always D(μ) ≤ 4W(μ).)
>
> **Corollary 3.** Let 0 < s < d, s not an integer, and let μ be a non-atomic measure on R^d.
> (a) If μ has growth of degree s, the Wolff energy condition W(μ|_Q) ≤ Cμ(Q) for all cubes Q is equivalent to the density condition D(μ|_Q) ≤ C′μ(Q) for all cubes Q; in this case all s-dimensional Calderón–Zygmund operators are bounded on L²(μ).
> (b) The Mateu–Prat–Verdera conjecture for (s,d) (if R^s_μ is bounded on L²(μ), then the Wolff energy condition holds) is equivalent to: for every non-atomic μ, R^s_μ is bounded on L²(μ) if and only if μ has growth and satisfies the density condition.

## Claim ledger

| # | Claim | Tag |
|---|---|---|
| 1 | Lemma 2.1 (fractional plane function) | [proved] |
| 2 | Theorem 1 | [proved], with [A, Section 3] and [A2, Lemmas 2, 3, Section 4.3] and the certificates of [A2, Table 3] |
| 3 | Lemma 4.1 (rigidity), Lemma 4.2 (compactness), Theorem 2 | [proved], black box: Marstrand's theorem |
| 4 | Corollary 3 | [proved]; the sufficiency in (a) is known [MPV05; JN19, Appendix A] |
| 5 | Section 5: sign, spectrum and frozen-profile search for the certificates; Theorem 2 on Cantor measures | [numerical], not used |
| 6 | Section 6: remarks on forms with more points, ascent, density weights | remarks; what is proved there is marked |

---

# 2. The scale-invariant pairing and the fractional s-plane

**2.1. Pairing.** Let F be a measurable function on 𝒯, homogeneous of degree −d, and F̃(y,z) = F(|y|²,|z|²,|y−z|²) (this is F for x = 0); F̃ is homogeneous of degree −2d on R^{2d}. Let Σ be the unit sphere of R^{2d}. If F̃ ∈ L¹(Σ) put ⟨F⟩ = ∫_ΣF̃ dσ_Σ.
(P1) If N > 0 is continuous on R^{2d}∖{0} and homogeneous of degree 2, and g ≥ 0 on (0,∞) with ∫_0^∞g(ϱ)dϱ/ϱ = 2, then ⟨F⟩ = ∬F̃(y,z)g(N(y,z))dydz. (Polar coordinates: ∬ = ∫_ΣF̃(u)∫_0^∞g(ϱ²N(u))(dϱ/ϱ)dσ_Σ(u), and the inner integral is ½∫g(ϱ)dϱ/ϱ = 1.)
(P2) ⟨F∘π⟩ = ⟨F⟩ for every permutation π of (P,Q,R). (The maps (y,z)↦(z,y) and (y,z)↦(−y,z−y) have determinant ±1; the second one sends the squared sides (P,Q,R) to (P,R,Q); they map gauges N to gauges.)
(P3) Let G = R×S^{d−1} with dG = dt dσ(ω), S = S^{d−1}, e ∈ S fixed, C = 2ω·e, f(t,C) = F(e^t,e^{−t},2cosh t−C). Then ⟨F⟩ = |S|∫_Gf dG, if one of the sides converges absolutely. (Take N = |y|²; y = pω, z = qω′, t = log(p/q); F̃ = (pq)^{−d}f(t,2ω·ω′), dydz = (pq)^{d−1}dpdqdσdσ′; this is [A2, proof of Lemma 2].)

For a kernel B of order s write β for its function on G. If |B| ≤ C M^{−s−1}μ^{1−s}, then ([A, (2.4)]) |β(t,C)| ≤ C′(1+(2cosh t−C)^{(1−s)/2}) for |t| ≤ 1, |β(t,C)| ≤ C′e^{−|t|} for |t| ≥ 1, and β ∈ L¹(G). We call this the *strong bound*. p_s satisfies it: if μ = |x−y|, then |K(x−y)·(K(x−z)−K(y−z))| ≤ C μ^{−s}μM^{−s−1} and |K(z−x)·K(z−y)| ≤ C M^{−2s} ≤ C M^{−s−1}μ^{1−s}, because s > 1; the other cases follow by symmetry.

**2.2. The fractional s-plane.** Put F(P,Q,R) = 2PQ+2QR+2RP−P²−Q²−R² = 4PQ−(P+Q−R)² (= 16·area², ≥ 0, and 0 exactly for collinear points) and Φ_pl = F^{−δ/2} on non-degenerate triangles. On G: P = e^t, Q = e^{−t}, P+Q−R = C, so Φ_pl becomes ψ_pl(t,C) = (4−C²)^{−δ/2}, independent of t.

*Meaning.* If s = n ≥ 2 is an integer, then for a random n-dimensional subspace L of R^d the density of (y,z) ∈ L×L with respect to dydz is c·(|y||z| sin∠(y,z))^{−(d−n)}, that is c′Φ_pl for x = 0. So Φ_pl is the three-point correlation of a random n-plane, and Lemma 2.1 says that for real s it still behaves like one: uniform density, no Riesz force.

**Lemma 2.1.** *Let 1 < s < d.*
(a) *If B satisfies the strong bound, BΦ_pl ∈ L¹(Σ). If also (1.2) holds, then ⟨BΦ_pl⟩ ≥ 0.*
(b) *p_sΦ_pl ∈ L¹(Σ) and ⟨p_sΦ_pl⟩ = 0.*
(c) *If a = (a₁,a₂,a₃) ∈ [0,δ/2]³ and a₁+a₂+a₃ = δ, then P^{−a₁}Q^{−a₂}R^{−a₃} ≤ 4^{δ/2}Φ_pl on non-degenerate triangles.*

*Proof.* (c) F ≤ 4PQ, F ≤ 4QR, F ≤ 4RP. Put α = δ/2−a₃, α′ = δ/2−a₁, α″ = δ/2−a₂; these are ≥ 0 and α+α′+α″ = δ/2. Hence F^{δ/2} = F^αF^{α′}F^{α″} ≤ 4^{δ/2}(PQ)^α(QR)^{α′}(RP)^{α″} = 4^{δ/2}P^{a₁}Q^{a₂}R^{a₃}, since α+α″ = δ−a₂−a₃ = a₁, α+α′ = a₂, α′+α″ = a₃.
(a) By (P3) it is enough that βψ_pl ∈ L¹(G). ∫_Sψ_pl dσ is a multiple of ∫_{−1}^1(1−c²)^{(d−3−δ)/2}dc = ∫_{−1}^1(1−c²)^{(s−3)/2}dc < ∞, because s > 1. So the part |t| ≥ 1 converges. For |t| ≤ 1 and C = 2c near 2 put w = 1−c. Then 2cosh t−C ≥ c₁(t²+w), and with 0 < α < min(1,s−1),
(t²+w)^{(1−s)/2} ≤ |t|^{−α}w^{(1−s+α)/2}, while ψ_pl(1−c²)^{(d−3)/2} ≤ C w^{(s−3)/2}. The product is integrable over |t| ≤ 1, 0 < w ≤ 1, because (1−s+α)/2+(s−3)/2 = −1+α/2. Near C = −2 the kernel β is bounded.
Now let (1.2) hold; by translation let x = 0. Real ρ ∈ C_c^∞(R^d∖{0}) correspond to h(t,ω) = e^{δt}ρ(e^tω) ∈ C_c^∞(G), and ∬B_0ρρ dydz = ∬β(t−t′,2ω·ω′)h(t,ω)h(t′,ω′)dGdG ([A, 2.2]). Since β ∈ L¹(G), this form is bounded on L²(G), so it is ≥ 0 for all real h ∈ L²(G). Let k ≥ 0 and T > 0. For a multi-index α with |α| = 2k take
h(t,ω) = ω^α1_{[0,T]}(t), multiply by the multinomial coefficient c_α ≥ 0 and sum; since Σ_αc_αω^αω′^α = (ω·ω′)^{2k}, we get |S|∫_{−T}^T(T−|u|)∫_Sβ(u,2ω·e)(ω·e)^{2k}dσ(ω)du ≥ 0. Divide by T|S| and let T → ∞ (dominated convergence): ∫_Gβ(t,2ω·e)(ω·e)^{2k}dG ≥ 0 for every k.
By the binomial series ψ_pl = 4^{−δ/2}Σ_k((δ/2)_k/k!)(ω·e)^{2k}, with non-negative coefficients and partial sums ≤ ψ_pl. As βψ_pl ∈ L¹(G), ∫_Gβψ_pl dG ≥ 0.
(b) Integrability follows from (a), because p_s satisfies the strong bound. Let T(P,Q,R) = K(x−y)·K(x−z); on G it is C/2. For ε > 0 let w_ε = (min(P,Q,R)/max(P,Q,R))^{ε/2}; w_ε is symmetric, homogeneous of degree 0, 0 < w_ε ≤ 1 and w_ε → 1 as ε → 0. For t ≤ −1: P = e^t ≤ e^{−1} is the smallest side, because
Q ≥ e and R ≥ (e^{−t/2}−e^{t/2})² ≥ e+e^{−1}−2 > e^{−1}. Moreover R/Q = 1−Ce^{t}+e^{2t}, and this is ≥ (1−e^{−1})². So on G, w_ε(t,C) = e^{−ε|t|}min(1,Q/R)^{ε/2} and |w_ε(t,C)−e^{−ε|t|}| ≤ C₂εe^{−|t|} for |t| ≥ 1 (for t ≥ 1 by symmetry). In particular TΦ_plw_ε ∈ L¹(Σ) for ε > 0, by (P3), and so are its
images under permutations. By (P2) and dominated convergence (|p_s|Φ_pl ∈ L¹(Σ)),
  ⟨p_sΦ_pl⟩ = lim_{ε→0}⟨p_sΦ_plw_ε⟩ = 3lim_{ε→0}⟨TΦ_plw_ε⟩ = 3|S|lim_{ε→0}∫_G(C/2)(4−C²)^{−δ/2}w_ε dG.
∫_S(C/2)(4−C²)^{−δ/2}dσ = 0, since the integrand is odd in ω·e. So the part |t| ≥ 1 of the last integral is at most C₂ε∫e^{−|t|}dt∫_S(|C|/2)(4−C²)^{−δ/2}dσ → 0. For |t| ≤ 1, w_ε → 1 a.e. and 0 ≤ w_ε ≤ 1, so the part |t| ≤ 1 tends to 2∫_S(C/2)(4−C²)^{−δ/2}dσ = 0. ∎

---

# 3. Proof of Theorem 1

**3.1. Reduction to (s_0,d_0).** *Case s = s_0, d ≥ d_0.* B and N are functions of (P,Q,R); the relation (1.1), the bound and (1.3) do not involve the dimension. If B is positive in the sense of (1.2) in R^d, then it is so in R^{d_0} ([A2, Section 4.3, proof of (ii), first case]: test functions on R^d concentrated near R^{d_0};
only |B_0(Y,Z)| ≤ C(1+|Y−Z|^{−s}) on compact sets and s < d_0 are used).
*Case s ≥ s_0+1.* Put j = s−s_0 ≥ 1 and j′ = d−d_0 ≥ j, and apply the fibre integration I_j of [A, Section 3] to (1.1). By [A, (3.4)], I_jp_s = κ_1p_{s_0} with κ_1 > 0. I_j commutes with permutations of the sides. I_jB and I_jN are kernels of order s_0 with the strong bound for s_0 ([A, Lemma 3.2] with A = s+1, E = s−1; E > j because s_0 > 1),
I_jB satisfies (1.2) in R^{d_0} ([A, proof of Lemma 3.4] or [A2, Section 4.3 (b)]), and I_jN ≥ 0, because I_j integrates against a non-negative density. So (1.1)–(1.3) hold for (s_0,d_0) with c replaced by κ_1c. It is enough to prove c = 0 for (s_0,d_0).

**3.2. The case (s,d) = (s_0,d_0).** Let Φ_c = Σ_aκ_aS_a be the strict dual certificate (S_a = the sum of P^{−a₁}Q^{−a₂}R^{−a₃} over the distinct permutations of a; a_j ∈ (0,δ/2), a₁+a₂+a₃ = δ), and ψ_c its function on G. By [A2], ψ̂_{c,l} ≥ 0 for all l, ψ̂_{c,1}(0) = 0, and ψ̂_{c,l}(τ) > 0 for (l,τ) ≠ (1,0).
By Lemma 2.1(c), |Φ_c| ≤ C_0Φ_pl on non-degenerate triangles, C_0 = 4^{δ/2}Σ_a|κ_a|·#(permutations of a). Fix 0 < ε < 1/C_0 and Φ = Φ_pl+εΦ_c. Then Φ is symmetric, Φ ≥ (1−εC_0)Φ_pl > 0 on non-degenerate triangles, and |Φ| ≤ 2Φ_pl. By Lemma 2.1(a) all pairings below converge absolutely.

Multiply (1.1) by Φ and integrate. By (P2), since Φ is symmetric,
  (3.1) c⟨p_sΦ⟩ = 3⟨BΦ_pl⟩+3ε⟨BΦ_c⟩+⟨NΦ⟩.
*Left side.* ⟨p_sΦ_pl⟩ = 0 by Lemma 2.1(b). Since a_j < δ/2, TΦ_c ∈ L¹(Σ) and ⟨p_sΦ_c⟩ = 3⟨TΦ_c⟩ = 3|S|ψ̂_{c,1}(0) = 0 ([A2, Lemma 2]). So the left side is 0.
*Right side.* ⟨BΦ_pl⟩ ≥ 0 by Lemma 2.1(a). By (1.2) and [A, 2.2] all multipliers b_l of B are ≥ 0, so by [A2, Lemma 3] ⟨BΦ_c⟩ = |S|∫_Gβψ_c dG = (2π)^{−1}Σ_lN(l)∫b̂_l(τ)ψ̂_{c,l}(τ)dτ ≥ 0. ⟨NΦ⟩ ≥ 0 by (1.3) and Φ > 0.
So all three terms are 0. As NΦ ≥ 0 is continuous on non-degenerate triangles and Φ > 0, N = 0 there, and N = 0 on 𝒯 by continuity. As b̂_lψ̂_{c,l} ≥ 0 are continuous with integral 0, b̂_l(τ) = 0 for (l,τ) ≠ (1,0), hence b̂_l ≡ 0 by continuity (β ∈ L¹(G)). So β = 0, B = 0, and (1.1) gives c·p_s = 0, c = 0. ∎

**3.3. The ranges.** [A2, Theorem 6] provides strict certificates for (31,91), (61,97), (101,202). (61,97) gives s ≥ 62, d−s ≥ 36, and (31,91) gives s ≥ 32, d−s ≥ 60. ∎

**3.4. What this excludes.** Every estimate c∫|R^sν|²dν ≥ (sum of squares of functionals of ν about each point) + (integral of a non-negative function of three points of ν) that comes from an identity for p_s of order s, for all positive measures ν, has c = 0. This includes the kernels of all square functions of [I, Theorem 3], since these are of the form (1.2). In particular an "ascent" (s,d) → (s+j,d+j)
from a good pair that produces three-point kernels, even with a non-negative remainder, is impossible for s+j ≥ 62, d−s ≥ 36.

---

# 4. Theorem 2: for non-integer s the Wolff energy is the density oscillation

**4.1. Lemma (rigidity).** *Let ν ≠ 0 be a measure and suppose that for every y ∈ supp ν the function r ↦ θ_ν(y,r) satisfies θ_ν(y,2r) = θ_ν(y,3r) = θ_ν(y,r) for all r > 0. Then s is an integer.*
*Proof.* For fixed y let g(r) = θ_ν(y,r) = r^{−s}ν(B(y,r)). g is left-continuous, because balls are open. g(2^a3^br) = g(r) for all integers a,b, and {2^a3^b} is dense in (0,∞), since log 2/log 3 is irrational. For r < r′ choose h_n = 2^{a_n}3^{b_n} < r′/r with h_n → r′/r; then g(r) = g(h_nr) → g(r′). So g is constant: ν(B(y,r)) = c_yr^s, and c_y > 0 as y ∈ supp ν.
For y,y′ ∈ supp ν, B(y,r) ⊂ B(y′,r+|y−y′|) gives c_yr^s ≤ c_{y′}(r+|y−y′|)^s, and r → ∞ gives c_y ≤ c_{y′}; so c_y = c for all y ∈ supp ν. Hence the s-density of ν exists and is positive and finite at every point of supp ν. By Marstrand's theorem [Mat95, Theorem 14.10] s is an integer. ∎

**4.2. Smoothed densities.** Let φ_1 ≤ φ_2 ≤ … be non-negative, non-increasing functions in C_c^∞([0,1)), equal to 1 near 0, with φ_j ↑ 1_{[0,1)}. For a measure ν put θ_j^ν(y,t) = t^{−s}∫φ_j(|z−y|/t)dν(z), and for λ_1 = 2, λ_2 = 3, Δ_{j,k}^ν(y,t) = θ_j^ν(y,λ_kt)−θ_j^ν(y,t).
By the layer-cake formula θ_j^ν(y,t) = ∫_0^1(−φ_j′(u))u^sθ_ν(y,tu)du, and θ_j^ν(y,t) ↑ θ_ν(y,t) as j → ∞.

**Lemma 4.2 (compactness).** *Let s be not an integer and A ≥ 1. There are N ≥ 1, η > 0, depending only on d,s,A, such that for every measure ν with ν(B(0,1)) = 1 and ν(B(0,R)) ≤ AR^{s+1/2} for R ≥ 1*
  Σ_{j≤N}Σ_{k≤2}∫_{B(0,N)}∫_{1/N}^N|Δ_{j,k}^ν(y,t)|²(dt/t)dν(y) ≥ η.
*Proof.* Otherwise for every n there is ν_n with these two properties and with the sum for N = n less than 1/n. A subsequence converges weakly to a measure ν, and ν(closed B(0,1)) ≥ limsup ν_n(closed B(0,1)) ≥ 1, so ν ≠ 0. For fixed j,k the functions Δ_{j,k}^{ν_n}(y,t) converge to Δ_{j,k}^ν(y,t) uniformly for (y,t) in compact subsets of R^d×(0,∞), because the functions z ↦ φ_j(|z−y|/t)
form a compact subset of C_c. So for χ ∈ C_c(R^d), χ ≥ 0, and R > 1, ∫χ∫_{1/R}^R|Δ_{j,k}^ν|²(dt/t)dν = lim_n∫χ∫_{1/R}^R|Δ_{j,k}^{ν_n}|²(dt/t)dν_n = 0. As Δ_{j,k}^ν is continuous, Δ_{j,k}^ν(y,t) = 0 for all y ∈ supp ν, t > 0, j, k. With j → ∞, θ_ν(y,2t) = θ_ν(y,t) and θ_ν(y,3t) = θ_ν(y,t) for y ∈ supp ν, t > 0. By Lemma 4.1 s is an integer, a contradiction. ∎

**4.3. The density oscillation controls the smoothed differences.** For y ∈ supp μ put f(τ) = θ(y,e^τ), ω_y(a) = ∫_R|f(τ+a)−f(τ)|²dτ ∈ [0,∞] and E_y = ∫_0^∞∫_1^2|θ(y,λr)−θ(y,r)|²dλ(dr/r) = ∫_0^{log 2}ω_y(a)e^ada ≥ ∫_0^{log 2}ω_y(a)da.
*Claim: ω_y(a) ≤ C(1+|a|)²E_y.* By Minkowski's inequality and translation invariance ω_y(a+b)^{1/2} ≤ ω_y(a)^{1/2}+ω_y(b)^{1/2}, and ω_y(−a) = ω_y(a). For 0 ≤ a ≤ ½log 2 and ½log 2 ≤ b ≤ log 2, ω_y(a)^{1/2} ≤ ω_y(b)^{1/2}+ω_y(b−a)^{1/2}. Average over b and use the Cauchy–Schwarz inequality: ω_y(a) ≤ C∫_0^{log 2}ω_y ≤ CE_y. For larger |a| use steps of length ½log 2.
*Consequence:* by the layer-cake formula Δ_{j,k}^μ(y,t) = ∫_0^1(−φ_j′(u))u^s(θ(y,λ_ktu)−θ(y,tu))du, so |Δ_{j,k}^μ(y,t)|² ≤ C_j∫_0^1|θ(y,λ_ktu)−θ(y,tu)|²du, and with t → t/u
  (4.1) ∫_0^∞|Δ_{j,k}^μ(y,t)|²dt/t ≤ C_jω_y(log λ_k) ≤ C_{j}E_y,  hence ∫∫_0^∞|Δ_{j,k}^μ|²(dt/t)dμ ≤ C_jD(μ).

**4.4. Proof of Theorem 2.** (This is the scheme of [I, 6.4]; here only one kind of bad pair is needed.) D ≤ 4W because |a−b|² ≤ 2a²+2b² and ∫_0^∞θ(x,λr)²dr/r = ∫_0^∞θ(x,r)²dr/r. By homogeneity let Λ = 1. For 0 < δ_0 < 1 let W_{δ_0} = ∫∫_{δ_0}^∞θ(x,r)²(dr/r)dμ(x) < ∞ (θ(x,r) ≤ min(1,μ(R^d)r^{−s})). Let A_0 ≥ 1. A pair (x,r), x ∈ supp μ, r ≥ δ_0, is *bad* if
θ(x,t) > A_0(t/r)^{1/2}θ(x,r) for some t ≥ r, and *good* otherwise.
*Bad pairs.* For such t and t′ ∈ [t,2t], θ(x,t′) ≥ 2^{−s}θ(x,t), so θ(x,r)² ≤ A_0^{−2}(r/t)θ(x,t)² ≤ CA_0^{−2}∫_r^∞(r/t′)θ(x,t′)²dt′/t′. Integrating over r with dr/r, ∫∫_{bad}θ² ≤ C_1A_0^{−2}W_{δ_0}. Fix A_0 = A_0(d,s) with C_1A_0^{−2} ≤ ½.
*Good pairs.* Let N, η be given by Lemma 4.2 with A = A_0. Let (x,r) be good with r ≥ Nδ_0, and ν(F) = μ(x+rF)/μ(B(x,r)). Then ν(B(0,1)) = 1 and ν(B(0,R)) = R^sθ(x,Rr)/θ(x,r) ≤ A_0R^{s+1/2} for R ≥ 1. Moreover Δ_{j,k}^ν(y,t) = Δ_{j,k}^μ(x+ry,rt)/θ(x,r). So Lemma 4.2 gives
  ηθ(x,r)² ≤ μ(B(x,r))^{−1}∫_{B(x,Nr)}∫_{r/N}^{Nr}Σ_{j≤N,k≤2}|Δ_{j,k}^μ(y,t)|²(dt/t)dμ(y).
Integrate over the good pairs with r ≥ Nδ_0, with (dr/r)dμ(x), and use ∫_{B(y,Nr)}dμ(x)/μ(B(x,r)) ≤ C(d)N^d (cover B(y,Nr) by C(d)N^d balls B_i of radius r/2; for x ∈ B_i, B_i ⊂ B(x,r)) and ∫_{t/N}^{Nt}dr/r = 2log N; since t ≥ r/N ≥ δ_0, the result is at most C(N)η^{−1}Σ_{j≤N,k≤2}∫∫_{δ_0}^∞|Δ_{j,k}^μ|²(dt/t)dμ ≤ CD(μ) by (4.1).
*Remaining pairs,* δ_0 ≤ r ≤ Nδ_0: θ ≤ 1, contribution ≤ (log N)μ(R^d). Altogether W_{δ_0} ≤ ½W_{δ_0}+(log N)μ(R^d)+CD(μ) with constants that depend only on d and s. Since W_{δ_0} < ∞, W_{δ_0} ≤ 2(log N)μ(R^d)+2CD(μ). Let δ_0 → 0. ∎

**4.5. Proof of Corollary 3.** (a) μ|_Q is finite and has growth Λ; apply Theorem 2 and D ≤ 4W to μ|_Q. The Wolff energy condition implies the boundedness of all s-dimensional CZOs ([MPV05]; a proof is in [JN19, Appendix A]). (b) Boundedness of R^s_μ for non-atomic μ implies growth ([I, 6.5]). If the conjecture holds for (s,d), boundedness implies the Wolff energy condition, hence growth and the
density condition by (a); conversely growth and the density condition imply boundedness by (a). If the equivalence holds, boundedness implies the density condition and growth, hence the Wolff energy condition by (a). ∎

**4.6. Remarks.** (1) *The dyadic difference alone* is not covered by our proof: ∫∫|θ(x,2r)−θ(x,r)|²(dr/r)dμ < ∞ gives log-periodic densities in the limit, and we do not know an analogue of Marstrand's theorem for them. (With both the factors 2 and 3 the proof works.) For n = 1 in the plane Tolsa's criterion uses the factor 2.
(2) *Integer s.* For s = n ∈ Z, D(μ) = 0 for H^n on an n-plane, while W = ∞; so Theorem 2 fails. For n = 1 Tolsa proved that the dyadic density condition with growth is equivalent to the boundedness of the Cauchy transform (in the plane), and that ∫_0^1|θ(x,2r)−θ(x,r)|²dr/r < ∞ with positive upper density implies rectifiability in R^d.
(3) So the same criterion, "growth and Carleson condition for the density oscillation", characterizes the boundedness of the Riesz transform for s = 1 in the plane, for 0 < s < 1 ([MPV05] with Corollary 3), for d−1 < s < d ([JNRT20] with Corollary 3), and for the non-integer pairs of [I] (and of [A], once audited). The Mateu–Prat–Verdera conjecture says that it does so for all non-integer s.
(4) In the three-point identity of [I] the density oscillation is the component of degree l = 0. For the pairs where the method fails, this is where the natural kernel has a negative multiplier, and Theorem 1 says that no choice of kernels, not even with positive measures, can repair this for large s and d−s.

---

# 5. Numerics [numerical; not used in the proofs]

1. *Sign of the certificates* (`code_A/sign_cert.py`): the certificates of [A2] are not pointwise non-negative; the most negative values, relative to the sum of the absolute values of the terms, are −4.8·10⁻⁵ for (31,91), −8.9·10⁻⁶ for (61,97), −9.1·10⁻³ for (101,202), all at triangles that are collinear or nearly so. By Lemma 2.1(c) the fractional plane dominates them; this is why Theorem 1 holds.
2. *What the certificates do* (`code_A/spectrum.py`): the part of degree l = 0 (the radial distribution of mass seen from a point) is concentrated at frequencies |τ| ≲ 20, with maximum at τ ≈ 7.5, 5.8, 9.5 for (31,91), (61,97), (101,202). So the pseudo-measure behind the certificate has a density that oscillates in log-scale with a period of about 0.65 to 1.1, while the Riesz force stays 0.
3. *Freezing the density.* A certificate with ψ̂_{c,0} ≡ 0 would describe a pseudo-measure whose density is constant and that still has no force; it would defeat every argument in which the density profile is given. (`code_A/frozen.py`; linear programme on a grid, exact integer nullspace for the condition at l = 0.) SEARCH RESULTS PENDING.
4. *Theorem 2 on Cantor measures* (`code_A/check_osc.py`): W and D per period of the scale: PENDING.

---

# 6. Remarks on the three ideas of the task

**(1) Forms with more points and density weights.** For k ≥ 2 the k-point function vol_{k−1}(x_1,…,x_k)^{−δ} (volume of the simplex) is ≥ 0, and for fixed x_1,…,x_{k−2} it is positive semi-definite in (y,z) = (x_{k−1},x_k): with a(y) the distance of y from the affine hull A of the fixed points and φ the angle between the components of y and z orthogonal to A it equals (vol_{k−3}·a(y)a(z)|sin φ|)^{−δ}, and |sin φ|^{−δ} = Σ_m((δ/2)_m/m!)cos^{2m}φ. It is locally
integrable exactly for k < s+2. [proved, elementary] So for every fixed k and all s > k−2 the "fractional s-plane" is a pseudo-measure for k-point arguments. It has zero square functions, so it does not contradict estimates of square functions; but it shows that fixed-degree algebra cannot see the difference between integer and non-integer s when s > k−2: this difference must come from a non-algebraic step, as in Lemma 4.1
(Marstrand's theorem) and in [I, 6.1]. For forms ∫|R^sν|²Θ_ν dν with Θ_ν a functional of the density one needs, in addition, a perturbation of the k-point function of the fractional plane with zero force and positive square functions; we have no such object for k ≥ 4, and no proof that it does not exist. [open]
**(2) Growth and stopping scales.** Theorem 2 is the outcome of this idea: near-maximal scales (good pairs) and compactness give everything for non-integer s except the control of the density oscillation by the Riesz transform. The stopping argument needs no Riesz transform at all. What remains is an implication from the Riesz transform to one scalar, radial square function.
**(3) Ascent.** Excluded for three-point kernels by 3.4. For product measures ν×H^j with (s+j,d+j) one has only descent: the (s+j)-Riesz transform of ν×H^j has the component c·R^sν and nothing else.

**Suggested next step.** For non-integer s, prove or refute the implication: if R^s_μ is bounded on L²(μ), then ∫_Q∫_0^∞∫_1^2|θ_{μ|Q}(x,λr)−θ_{μ|Q}(x,r)|²dλ(dr/r)dμ(x) ≤ Cμ(Q). By Theorem 1 this cannot be done with three-point kernels for large s and d−s; by Corollary 3 it is equivalent to the whole conjecture for (s,d). For s = 1 the implication is known, through the curvature of measures.

---

# 7. Literature and credit

- *Read for this file:* [I], [A], [A2] (project files); JN19 (arXiv:1507.08329v1, introduction, 1.2 and Appendix A as quoted there); Tolsa, *Rectifiable measures, square functions involving densities, and the Cauchy transform*, Mem. Amer. Math. Soc. 245 (2017), no. 1158, arXiv:1408.6979 (Theorems 1.1, 1.3); Tolsa–Toro, IMRN 2015, 4638–4662, arXiv:1402.2799 (Theorem 1.1: with positive lower density the dyadic
 density square function characterizes n-rectifiability, n not necessarily an integer).
- *Searches* (22 December 2026, arXiv and web): density oscillation, density square functions and Wolff energy, Marstrand and square functions, non-integer dimension: nothing equivalent to Theorem 2 or Corollary 3 found.
- *Verdict.* Theorem 1: new; it extends [A2, Theorem 4(ii)]; the new point is the domination of the certificates by the fractional plane. Theorem 2: new as far as I can tell for measures with growth and non-integer s; its proof is the scheme of [I, 6.4] (itself after Jaye–Nazarov and Jaye–Nazarov–Reguera–Tolsa) with Marstrand's theorem as rigidity statement. Corollary 3 follows from it; for s = 1 the analogue is Tolsa's theorem.
- *Credit.* The dual certificates are from [A2]. The observation that k-point functions of s-planes continue to real s was made in a note of the three-point worker (22 December 2026).

---

# 8. What an auditor should attack hardest

1. Lemma 2.1(b): the regularization w_ε and the interchange of limits; the claim that P is the smallest side for t ≤ −1.
2. Lemma 2.1(a): the integrability near C = 2, t = 0 for 1 < s ≤ 2, and the averaging in t that gives ∫β(ω·e)^{2k} ≥ 0.
3. 3.1: that I_j preserves (1.2), (1.3) and the strong bound for s_0 ([A, Lemmas 3.2–3.4]; the condition E = s−1 > j).
4. 3.2: that the certificates of [A2] have exponents strictly below δ/2 (needed for TΦ_c ∈ L¹(Σ)), and that ⟨p_sΦ_c⟩ = 0 uses the vertex-symmetric pairing.
5. Lemma 4.2: weak convergence with only the upper growth of ν_n; that ν may be a point mass is excluded by Lemma 4.1, because the density of a point mass is not constant.
6. 4.3: ω_y may be infinite; the averaging argument for small a.
7. 4.4: the absorption (W_{δ_0} < ∞) and the constants (only d and s).

---

# 9. Proposed sheet text (LaTeX)

For N041 (N045 and N056 analogous), in "Our progress", after the results for good pairs:

```latex
\smallskip\noindent\emph{Density oscillation.} Let $0<s<d$ be not an integer and let $\mu$ be a finite measure with $\mu(B(x,r))\le\Lambda r^s$; put $\theta(x,r)=\mu(B(x,r))/r^s$. Then
\[
\int\!\!\int_0^\infty\theta(x,r)^2\,\frac{dr}r\,d\mu(x)\ \le\ C\Bigl(\int\!\!\int_0^\infty\!\!\int_1^2|\theta(x,\lambda r)-\theta(x,r)|^2\,d\lambda\,\frac{dr}r\,d\mu(x)+\Lambda^2\mu(\mathbb R^d)\Bigr),\qquad C=C(d,s).
\]
The proof is a compactness argument: if the density oscillates little at all scales near a point where it is almost maximal, a limit measure has constant $s$-density at every point of its support, and $s$ is an integer by Marstrand's theorem. Hence for non-integer $s$ the conjecture is
equivalent to the following criterion: $R^s_\mu$ is bounded on $L^2(\mu)$ if and only if $\mu$ has growth of degree $s$ and the density oscillation of $\mu|_Q$ is at most $C\mu(Q)$ for every cube $Q$. For $s=1$ in the plane (with the factor $2$ in place of the average over $\lambda$) this criterion is a theorem of Tolsa \cite{Tol17}.
```

```latex
\smallskip\noindent\emph{Limits of three-point arguments.} For $s\ge62$ and $d-s\ge36$ (and for $s\ge32$, $d-s\ge60$) no identity of three-point type can prove an estimate of the above kind, even if one uses that the measure is positive: if $c\,p_s(x,y,z)=B_x(y,z)+B_y(x,z)+B_z(x,y)+N(x,y,z)$, where $B_x$ is positive semi-definite in $(y,z)$ and
$N\ge0$, both of the natural size, then $c=0$. The dual object is $(16\,\mathrm{area}^2)^{-(d-s)/2}$, the three-point function of an ``$s$-plane'' continued to real $s$, plus a small multiple of a combination of monomials in the sides.
```

Bibliography addition: X.~Tolsa, \emph{Rectifiable measures, square functions involving densities, and the Cauchy transform}, Mem.\ Amer.\ Math.\ Soc.\ \textbf{245} (2017), no.~1158, DOI 10.1090/memo/1158, arXiv:1408.6979.
