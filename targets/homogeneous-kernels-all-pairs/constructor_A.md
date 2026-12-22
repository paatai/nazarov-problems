Curated by Paata Ivanisvili

# N056: if all homogeneous odd Calderón–Zygmund operators of a non-integer dimension s are bounded, then the Wolff energy bound holds. All pairs (s,d)

Constructor A, target `homogeneous-kernels-all-pairs`. Tuesday 22 December 2026, started 06:58 PT; this version: 08:09 PT (see the end of the file).

**Status: PROVED. N056 is answered: YES, for every d and every non-integer s with 1 < s < d.** (For s < 1 and s > d−1 this was known; the question of the source is 1 < s < d−1.)
Even a finite set of homogeneous kernels, depending only on d and s, is enough (Theorem 2).
The proof uses verified results of `targets/riesz-square-function/constructor_A.md` (called [I]): the kernel B^(σ) for orders σ ≤ 3, which is positive in every dimension, and the step from square functions to the Wolff energy for non-integer s.
*Not claimed:* anything about the Riesz kernel alone (N041) for s > 13, d−s > 13, d ≥ 52; anything for integer s; an explicit value of the number D in Theorem 2.

**The idea in three sentences.** Multiply the kernel B^(σ), σ = min(s,3), by a power of the area of the triangle: (2·area)^{−(s−σ)}B^(σ) is again positive semi-definite about every vertex, and since the area is symmetric in the three points, its sum over the three vertices is known: the sum of the forms of the singular weight G(c) = 2(σ−1)c(1−c²)^{−(s−σ)/2}, c the cosine of the angle.
On triangles G can be replaced from above, up to a small error, by a smooth odd function H, and the form of H is a combination of the L² norms of bounded homogeneous operators.
The error lives on needles and on nearly collinear triangles; it is at most a small multiple of the Wolff energy, because a measure with growth of order s > 1 charges neighbourhoods of lines little, and for non-integer s this multiple is absorbed.

---

# 1. Claims

**Notation.** d ≥ 2 is an integer, S = S^{d−1}, 1 < s < d real. "Measure" means non-negative Borel measure on ℝ^d, finite on bounded sets, unless "signed" is said. B(x,r) is the open ball, θ_μ(x,r) = μ(B(x,r))r^{−s}. μ has *growth* Λ if θ_μ(x,r) ≤ Λ for all x ∈ ℝ^d, r > 0. The *Wolff energy* of a cube Q is W₂(μ,Q) = ∫_Q∫_0^∞θ_{μ|Q}(x,r)²(dr/r)dμ(x).
A *homogeneous kernel* is K(u) = Ω(u/|u|)|u|^{−s}, u ≠ 0, with Ω ∈ C¹(S) odd; it is *normalized* if |K(u)| ≤ |u|^{−s} and |∇K(u)| ≤ |u|^{−s−1}. T_{K,ε}ν(x) = ∫_{|x−y|>ε}K(x−y)dν(y). T_K is *bounded on L²(μ)* with constant A if ‖T_{K,ε}(fμ)‖_{L²(μ)} ≤ A‖f‖_{L²(μ)} for all ε > 0 and all f ∈ L²(μ) with bounded support.
(Y_{lm})_m is a real orthonormal basis of the spherical harmonics of degree l on S (L² with respect to the surface measure), K_{lm}(u) = Y_{lm}(u/|u|)|u|^{−s}. For odd l these are homogeneous kernels.

> **Theorem 1 (N056).** Let s ∈ (1,d) not be an integer, and let μ be a non-atomic measure. Suppose that T_K is bounded on L²(μ) with one constant A for every normalized homogeneous kernel K. Then W₂(μ,Q) ≤ CA²μ(Q) for every cube Q, where C depends only on d and s.
>
> **Theorem 2 (finitely many kernels).** Let s ∈ (1,d) not be an integer. There is an integer D = D(d,s) ≥ 1 such that the following holds. If μ is non-atomic and the operators T_{K_{lm}} with odd l ≤ D are bounded on L²(μ), then W₂(μ,Q) ≤ C'μ(Q) for every cube Q, where C' depends on d, s and the norms of these operators.
> Together with the known converse [JN16, Theorem 1.1]: for non-integer s and non-atomic μ, the Wolff energy condition for all cubes holds if and only if these finitely many homogeneous operators are bounded on L²(μ), and then all s-dimensional operators with smooth odd kernels are bounded on L²(μ).
>
> **Proposition 3 (the kernel).** Let 1 < s < d, σ = min(s,3), a = (s−σ)/2, and let B^(σ) be the kernel of [I, Theorem 2] of order σ. For non-collinear x,y,z let A(x,y,z) = |(y−x)∧(z−x)| (twice the area) and B_x(y,z) = A(x,y,z)^{σ−s}B^(σ)_x(y,z). Then:
> (i) B_x(y,z)+B_y(x,z)+B_z(x,y) = Σ_v (ℓ_vℓ'_v)^{−s}G(cos θ_v), G(c) = 2(σ−1)c(1−c²)^{−a}, where v runs over the three points, ℓ_v,ℓ'_v are the two sides at v and θ_v is the angle at v;
> (ii) for every finite measure ν with bounded support and growth, every x and δ > 0, with ν' = ν|_{|y−x|>δ}: ∬B_x(y,z)dν'(y)dν'(z) ≥ Σ_{l,m}∫_ℝb_l^(σ)(τ)|∫|y−x|^{−s−iτ}Y_{lm}((y−x)/|y−x|)dν'(y)|²dτ, where b_l^(σ) are the multipliers of [I, Theorem 2] for (σ,d); they are > 0 for τ ≠ 0.
>
> **Proposition 4 (no dual certificate).** Let 1 < s < d, δ₀ = d−s, and let Φ = Σ_aκ_aS_a be a finite real combination of the symmetrized monomials S_a = Σ_πP^{−a_{π1}}Q^{−a_{π2}}R^{−a_{π3}} (P,Q,R the squared sides, sum over the distinct permutations), a_j ∈ (0,δ₀/2), a₁+a₂+a₃ = δ₀, as in the dual certificates of [N2] = `targets/riesz-null-forms-integer/constructor_A2.md`. If its transforms satisfy ψ̂_l(τ) ≥ 0 for all l ≥ 0 and all τ, and ψ̂_l(0) = 0 for every odd l, then Φ = 0.
> (The certificates of [N2] exclude the three-point method for the Riesz kernel alone if s ≥ 62, d−s ≥ 36; they satisfy ψ̂_1(0) = 0. So they cannot be changed into an obstruction for all homogeneous kernels, for any pair (s,d).)

---

# 2. Claim ledger and black boxes

| Item | Content | Tag |
|---|---|---|
| Lemmas 4.1, 4.2 | measures near lines; size of B | [proved] |
| Proposition 3 (4.3), Proposition 4.4 | positivity; square functions and Wolff energy | [proved], from [I] |
| 5.1 | truncated identity | [proved] |
| Lemma 6.1 | comparison of the vertex sums | [proved] |
| Lemmas 7.1, 7.2, Proposition 7.3 | energy of the error term | [proved] |
| Lemma 8.1 | the form of H is bounded by the hypothesis | [proved] |
| Theorem 1, Theorem 2 | | [proved] |
| Proposition 4 (Section 11) | no dual certificate for the homogeneous class | [proved], with [N2, Lemmas 1, 3] |
| Section 13 | numerical checks | [numerical], not used |

**Results used as black boxes** ([I] and [N2] have passed hostile audit and blind reconstruction):

- **(I1)** [I, Theorem 2]. For 1 < σ < d let K_σ(u) = u|u|^{−σ−1}, and for distinct x,y,z, with p = |x−y|, q = |x−z|, r = |y−z|,
  B^(σ)_x(y,z) = p^{−σ−1}(r^{1−σ}−q^{1−σ})+q^{−σ−1}(r^{1−σ}−p^{1−σ})+(σ−1)[K_σ(y−x)·K_σ(y−z)+K_σ(z−x)·K_σ(z−y)].
  It is symmetric in y,z. The first two terms cancel in the sum over the three vertices, and each of the three products K_σ(v−·)·K_σ(v−·) occurs twice, so
  (3.1) B^(σ)_x(y,z)+B^(σ)_y(x,z)+B^(σ)_z(x,y) = 2(σ−1)Σ_v(ℓ_vℓ'_v)^{−σ}cos θ_v.
- **(I2)** [I, (5.2)]. |B^(σ)_x(y,z)| ≤ Cp^{−σ−1}r^{1−σ} if 1/e ≤ p/q ≤ e, and ≤ C(pq)^{−σ}min(p/q,q/p) otherwise.
- **(I3)** [I, Theorem 1(i), Theorem 2(b),(c), Lemma 4.9]. Let 1 < σ ≤ 3 and d > σ. Then (σ,d) is good, and there are continuous, bounded, even functions b_l^(σ), l ≥ 0, with b_l^(σ)(τ) > 0 for τ ≠ 0, b_l^(σ)(τ) ≥ c_l|τ|^{−(d+1−σ)} for |τ| ≥ 1, and for |τ| ≤ 1: b_1^(σ)(τ) ≥ c_1, b_l^(σ)(τ) ≥ c_lτ² for l ≠ 1 (c_l > 0), such that for every x and every real density ρ ∈ L¹∩L^∞(ℝ^d), dλ = ρdy,
  (3.2) ∬B^(σ)_xdλdλ = Σ_{l,m}∫_ℝb_l^(σ)(τ)|∫|y−x|^{−σ−iτ}Y_{lm}((y−x)/|y−x|)dλ(y)|²dτ.
  (In [I] the lower bound near τ = 0 for l = 0 has an exception if equality holds in condition (G) of [I]; for σ ≤ 3 the inequality (G) is strict, because Ψ(σ/2) ≤ Ψ(3/2) and Ψ((d−σ)/2) < Ψ((d+1)/2).)
- **(I4)** [I, 6.5]. If μ is non-atomic and the d operators with the kernels u_j|u|^{−s−1} are bounded on L²(μ) with constant A, then μ has growth C(d,s)A.
- **(I5)** [I, 6.1–6.4]. Let s ∈ (1,d) not be an integer. There are N ≥ 2, functions φ_1,…,φ_N ∈ C_c^∞(0,∞) and real spherical harmonics Y_1,…,Y_N of degrees l_1,…,l_N with ∫_0^∞φ_j(t)t^{s−1}dt = 0 whenever l_j ≠ 1, and a constant C, all depending only on d and s, such that for every finite measure ν with growth 1 and every δ > 0
  (3.3) W_δ(ν) ≤ 2(log N)ν(ℝ^d)+CΣ_{j≤N}∫∫_δ^∞|V_t^jν(x)|²(dt/t)dν(x), V_t^jν(x) = t^{−s}∫φ_j(|y−x|/t)Y_j((y−x)/|y−x|)dν(y),
  where W_δ(ν) = ∫∫_δ^∞θ_ν(x,r)²(dr/r)dν(x).
  (This is the inequality at the end of [I, 6.4], in which W_δ/2 has been absorbed; W_δ < ∞ for finite ν. The argument of [I] is invariant under dilations, so δ need not be < 1. The functions φ_jY_j are those of [I, 6.2] for the order s; we do not impose the extra condition that [I] uses in its exceptional case, and with this larger family the rigidity lemma [I, 6.1] has the same proof.)
- **[N2]**, Lemma 1 (ψ ∈ L¹ of the cylinder) and Lemma 3 (Parseval with signs), for Proposition 4 only.
- **[JN16, Theorem 1.1]** for the converse in Theorem 2 only.
- Textbook facts: Funk–Hecke formula, Weierstrass approximation, law of sines, packing of balls.

C denotes constants that depend only on d and s (and on a fixed cut-off function χ), C(·) and C_M constants that depend also on the arguments shown.

---

# 4. The kernel

Throughout 1 < s < d, σ = min(s,3), a = (s−σ)/2 ≥ 0. So 1 < σ ≤ 3, σ < d, and 2a = s−σ < min(s−1,d−1), because σ > 1 and s < d.

**4.0. Vertex sum.** For non-collinear x,y,z: A = pq sin θ_x = pr sin θ_y = qr sin θ_z. A is symmetric in the three points, so by (3.1) the sum of B_x(y,z) = A^{−2a}B^(σ)_x(y,z) over the vertices is 2(σ−1)Σ_vA^{−2a}(ℓ_vℓ'_v)^{−σ}cos θ_v = 2(σ−1)Σ_v(ℓ_vℓ'_v)^{−σ−2a}(sin θ_v)^{−2a}cos θ_v. This is Proposition 3(i):

  (4.1) Σ_vB = Σ_vT_G, T_F(x;y,z) := (pq)^{−s}F(cos θ_x) for a function F on (−1,1).

**Lemma 4.1 (measures near lines).** *Let ν have growth Λ, s > 1. Let L be a line, u ∈ L, R > 0, 0 ≤ β < s−1.*
(i) *ν{w ∈ B(u,2R): dist(w,L) ≤ ηR} ≤ CΛη^{s−1}R^s for 0 < η ≤ 1.* (ii) *ν(L) = 0.* (iii) *∫_{B(u,2R)}(dist(w,L)/R)^{−β}dν(w) ≤ C_βΛR^s.* (iv) *For a unit vector e let ϕ(w) ∈ [0,π/2] be the angle between w−u and ℝe. Then ∫_{R≤|w−u|<2R}(sin ϕ(w))^{−β}dν(w) ≤ C_βΛR^s.*
*Proof.* (i) The set is covered by at most C/η balls of radius 2ηR centred on L. (ii) Let η → 0. (iii) Sum (i) over η = 2^{−j}, j ≥ 0, with the weights 2^{jβ}; the part with dist ≥ R is at most CΛR^s. (iv) For R ≤ |w−u| < 2R, dist(w,u+ℝe) = |w−u|sin ϕ(w) ∈ [R sin ϕ,2R sin ϕ]; use (iii). ∎

**Lemma 4.2 (size of B).** *Let ν be finite with growth Λ, x,y,z non-collinear, δ > 0.*
(i) *|B_x(y,z)| ≤ Cp^{−s−1}r^{1−s}(sin θ_y)^{−2a} if 1/e ≤ p/q ≤ e, and |B_x(y,z)| ≤ C(pq)^{−s}min(p/q,q/p)(sin θ_x)^{−2a} otherwise.*
(ii) *For y ≠ x, B_x(y,·) is defined ν-almost everywhere and ∫|B_x(y,z)|dν(z) ≤ CΛ|x−y|^{−s}.*
(iii) *∭_{p>δ,q>δ}|B_x(y,z)|dν³ ≤ CΛδ^{−s}ν(ℝ^d)², and ∭_{p>δ,q>δ,r≤δ}|B_x(y,z)|dν³ ≤ CΛ²ν(ℝ^d).*
*Proof.* (i) (I2) with A = pr sin θ_y in the first case, A = pq sin θ_x in the second one.
(ii) For fixed x,y the set of z on the line through x and y is ν-null (Lemma 4.1(ii)). Let p/e ≤ q ≤ ep. If r ≤ p/2, split into dyadic r ~ ρ; by Lemma 4.1(iv) at u = y, with 2a < s−1, the contribution of r ~ ρ is at most Cp^{−s−1}ρ^{1−s}Λρ^s = CΛp^{−s−1}ρ, and the sum over ρ ≤ p/2 is ≤ CΛp^{−s}. If r > p/2, then r ≤ (1+e)p and sin θ_y = q sin θ_x/r ≥ c sin θ_x, so |B_x| ≤ Cp^{−2s}(sin θ_x)^{−2a}, and Lemma 4.1(iv) at u = x gives CΛp^{−s}. If q < p/e, the part q ~ 2^{−j}p contributes at most C(pq)^{−s}(q/p)Λq^s = CΛp^{−s}(q/p); sum over j. The same for q > ep with p/q.
(iii) The first estimate follows from (ii) and ∫∫_{p>δ}p^{−s}dν(y)dν(x) ≤ δ^{−s}ν(ℝ^d)². In the second one |p−q| ≤ r ≤ δ < min(p,q), so 1/2 < p/q < 2 and the first case of (i) applies. By Lemma 4.1(iv), as in (ii), ∫_{r≤δ}|B_x|dν(z) ≤ CΛp^{−s−1}δ, and ∫_{p>δ}p^{−s−1}dν(y) ≤ CΛδ^{−1}. ∎

**4.3. Proof of Proposition 3(ii).** Let ν have bounded support and growth Λ, let ν' = ν|_{|y−x|>δ}, and Q_{x,δ}(ν) := ∬B_xdν'dν'; it converges absolutely by Lemma 4.2(ii).
*(a) (3.2) for signed measures.* Let λ be a finite signed measure with bounded support in {|y−x| ≥ δ} and |λ|(B(w,r)) ≤ C_λr^σ for all w,r. Then (3.2) holds for λ. This is [I, 5.3], where λ is the restriction of a positive measure; the proof is the same. Let φ_ε be a mollifier supported in B(0,ε), ε < δ/2, λ_ε = λ∗φ_ε, a real density in L¹∩L^∞ supported in {|y−x| ≥ δ/2}. B^(σ)_x is continuous on {|y−x|,|z−x| ≥ δ/2, y ≠ z}, and by (I2) |B^(σ)_x(y,z)| ≤ C(δ,λ)(1+|y−z|^{1−σ}) there (on the bounded support of λ_ε).
The average of |y−z+v−w|^{1−σ} against φ_ε(v)φ_ε'(w) is at most C|y−z|^{1−σ} (for |y−z| ≥ 4max(ε,ε') trivially, otherwise it is ≤ C max(ε,ε')^{1−σ}, as σ−1 < d), and |y−z|^{1−σ} is integrable with respect to |λ|×|λ| by the growth of order σ. |λ| has no atoms, so the diagonal is null. By dominated convergence ∬B^(σ)_xdλ_εdλ_ε' → ∬B^(σ)_xdλdλ as ε,ε' → 0, hence ∬B^(σ)_xd(λ_ε−λ_ε')d(λ_ε−λ_ε') → 0.
(3.2) for the densities λ_ε−λ_ε' shows that the functions M^ε_{lm}(τ) = ∫|y−x|^{−σ−iτ}Y_{lm}dλ_ε form a Cauchy family in the Hilbert space ⊕L²(b_l^(σ)dτ); they converge pointwise to M_{lm}(τ) = ∫|y−x|^{−σ−iτ}Y_{lm}dλ, because the integrand is bounded and continuous on {|y−x| ≥ δ/2} and λ_ε → λ weakly. So Σ∫b_l^(σ)|M_{lm}|²dτ = lim Σ∫b_l^(σ)|M^ε_{lm}|²dτ = lim ∬B^(σ)_xdλ_εdλ_ε = ∬B^(σ)_xdλdλ.
*(b) Schur product.* Write u = y−x = |u|ω, u' = z−x = |u'|ω'. For |ω·ω'| < 1, A^{−2a} = (|u||u'|)^{−2a}(1−(ω·ω')²)^{−a} = (|u||u'|)^{−2a}Σ_{k≥0}c_k(ω·ω')^{2k}, c_k = a(a+1)…(a+k−1)/k! ≥ 0, c_0 = 1. The set where |ω·ω'| = 1 is ν'×ν'-null (Lemma 4.1(ii)). Since the partial sums increase to A^{−2a}(|u||u'|)^{2a} and ∬|B_x|dν'dν' < ∞, dominated convergence gives
Q_{x,δ}(ν) = Σ_kc_k∬(ω·ω')^{2k}(|u||u'|)^{−2a}B^(σ)_xdν'dν' = Σ_kc_kΣ_{|α|=2k}(2k)!/α!·∬B^(σ)_xdλ_αdλ_α, dλ_α(y) = |y−x|^{−2a}ω^αdν'(y),
by the multinomial formula for (Σ_iω_iω'_i)^{2k}. λ_α is a finite signed measure with bounded support in {|y−x| ≥ δ}, |λ_α| ≤ δ^{−2a}ν', and ν' has growth of order s > σ and bounded support, so |λ_α|(B(w,r)) ≤ C(λ)r^σ for all r (for r larger than the diameter of the support use the total mass). By (a) every term is ≥ 0. The term k = 0 is, by (a) with λ_0 = |y−x|^{−2a}ν',
Σ_{l,m}∫b_l^(σ)(τ)|∫|y−x|^{−σ−2a−iτ}Y_{lm}dν'|²dτ, and σ+2a = s. ∎ (For a = 0 equality holds.)

**Proposition 4.4 (square functions and Wolff energy).** *Let s not be an integer. There are C_0 ≥ 1 and c_0 ∈ (0,1], depending only on d and s, such that for every finite measure ν with bounded support and growth Λ and every δ > 0*
  (4.2) W_δ(ν) ≤ C_0(∫Q_{x,c_0δ}(ν)dν(x)+Λ²ν(ℝ^d)).
*Proof.* All terms are homogeneous of degree 3 in ν; so let Λ = 1. Let supp φ_j ⊂ [a_j,b_j], c_0 = min(1,a_1,…,a_N). Fix x and let ν' = ν|_{|y−x|>c_0δ}. For t ≥ δ the integrand of V_t^jν(x) vanishes unless |y−x| ≥ a_jt ≥ c_0δ, and it is 0 for |y−x| = a_jt, so V_t^jν(x) = V_t^jν'(x). By Plancherel in log t (as in [I, (5.5)]), with φ̃_j(τ) = ∫_0^∞φ_j(t)t^{s+iτ}dt/t,
∫_δ^∞|V_t^jν(x)|²dt/t ≤ ∫_0^∞|V_t^jν'(x)|²dt/t = (1/2π)∫|φ̃_j(τ)|²|∫|y−x|^{−s−iτ}Y_j((y−x)/|y−x|)dν'(y)|²dτ.
φ̃_j is continuous and decreases faster than any power, and φ̃_j(0) = ∫φ_jt^{s−1}dt = 0 if l_j ≠ 1; so |φ̃_j(τ)|² ≤ Cb_{l_j}^(σ)(τ) for all τ by (I3). Y_j is a combination of the Y_{l_jm}. By Proposition 3(ii) the last expression is at most CQ_{x,c_0δ}(ν). Integrate in x, sum over j and use (3.3). ∎

---

# 5. The truncated identity

**5.1.** *Let ν be finite with bounded support and growth Λ, δ > 0, U = {(x,y,z): p,q,r > δ}. Then*
  (5.1) |∫Q_{x,δ}(ν)dν(x)−(1/3)∭_UΣ_vT_Gdν³| ≤ CΛ²ν(ℝ^d).
*Proof.* ∫Q_{x,δ}(ν)dν(x) = ∭_{p,q>δ}B_x(y,z)dν³ = ∭_UB_x(y,z)dν³+∭_{p,q>δ,r≤δ}B_x(y,z)dν³, and the last integral is ≤ CΛ²ν(ℝ^d) in absolute value (Lemma 4.2(iii)). U is invariant under permutations of the points, B is integrable on U, so ∭_UB_x(y,z)dν³ is one third of the integral of the vertex sum, which is (4.1). ∎

---

# 6. Comparison of the vertex sums

If a = 0 (that is s ≤ 3), put H := G = 2(s−1)c, D := 0 and N := 0; all statements of Sections 6 and 7 are then trivial. Let a > 0; then s > 3 and σ = 3, but we write σ to show where σ > 1 is used.

**6.1. The function H.** Let χ ∈ C^∞(ℝ) be non-increasing with χ = 1 on (−∞,0] and χ = 0 on [1/2,∞). For 0 < κ ≤ 1/8 put H(c) = G(c)χ((|c|−1+κ)/κ) for |c| < 1, H(±1) = 0. H is odd and in C^∞([−1,1]), H = G for |c| ≤ 1−κ, 0 ≤ H ≤ G on [0,1), and |H| ≤ Cκ^{−a}, since H ≠ 0 only for 1−c² ≥ κ/2. Let D = G−H: D is odd, 0 ≤ D ≤ G on [0,1), D = 0 for |c| ≤ 1−κ. Let D̂(ξ) = D(cos ξ), 0 < ξ < π. Then D̂(π−ξ) = −D̂(ξ), D̂(ξ) = 0 if sin²ξ ≥ 2κ, and with C independent of κ

  (6.1) |D̂(ξ)| ≤ C(sin ξ)^{−2a}, |D̂'(ξ)| ≤ C(sin ξ)^{−2a−1}.

(G(cos ξ) = 2(σ−1)cos ξ(sin ξ)^{−2a} has these bounds. The derivative of the factor χ is at most C sin ξ/κ and is non-zero only for sin²ξ ≤ 2κ, so it is at most C/sin ξ.)

Put N := (Σ_vT_D)_+ (positive part), a symmetric function of the three points. Then

  (6.2) Σ_vT_G ≤ Σ_vT_H+N.

**Lemma 6.1.** *Let x,y,z be non-collinear and p ≤ min(q,r).*
(i) *N ≤ C₁(pq)^{−s}(p/q)(sin θ_x)^{−2a}, with C₁ independent of κ.*
(ii) *For every M ≥ 1 there are C_M < ∞ and κ_M ∈ (0,1/8] such that, if q ≤ Mp and κ ≤ κ_M: N ≤ C_Mκ^{−a}(pq)^{−s}, and N = 0 if sin θ_x > C_M√κ.*

*Proof.* By the law of sines p/sin θ_z = q/sin θ_y = r/sin θ_x. As p is the shortest side, q/2 ≤ r ≤ 2q, θ_z ≤ π/3, θ_z ≤ (π/2)sin θ_z = (π/2)(p/r)sin θ_x ≤ π(p/q)sin θ_x, and sin θ_y = (q/r)sin θ_x ≥ ½sin θ_x.
(i) θ_y = π−(θ_x+θ_z), so D̂(θ_y) = −D̂(θ_x+θ_z) and
T_D(x)+T_D(y) = (pq)^{−s}[D̂(θ_x)−D̂(θ_x+θ_z)]+(pq)^{−s}[1−(q/r)^s]D̂(θ_x+θ_z).
sin is concave on [0,π], so on [θ_x,θ_x+θ_z] = [θ_x,π−θ_y] it is ≥ min(sin θ_x,sin θ_y) ≥ ½sin θ_x. By (6.1) the first bracket is at most Cθ_z(sin θ_x)^{−2a−1} ≤ C(p/q)(sin θ_x)^{−2a}. Also |1−(q/r)^s| ≤ C|r−q|/r ≤ Cp/q. So |T_D(x)+T_D(y)| ≤ C(pq)^{−s}(p/q)(sin θ_x)^{−2a}. Finally
|T_D(z)| ≤ C(qr)^{−s}(sin θ_z)^{−2a} = C(qr)^{−s}(r/p)^{2a}(sin θ_x)^{−2a} ≤ C(pq)^{−s}(p/q)^{s−2a}(sin θ_x)^{−2a}, and s−2a = σ ≥ 1.
(ii) *The upper bound for sin θ_x.* If N > 0, then D(cos θ_v) ≠ 0 for some vertex v, so sin θ_v ≤ √(2κ), and by the law of sines sin θ_x ≤ 2M sin θ_v (r/q ≤ 2, r/p ≤ 2M). So N = 0 if sin θ_x > 2M√(2κ).
*Nearly collinear triangles.* Let p_σ = Σ_v(ℓ_vℓ'_v)^{−σ}cos θ_v, so Σ_vT_G = 2(σ−1)A^{−2a}p_σ by (4.1). *Claim: there are η_M ∈ (0,1) and c_M > 0 such that p_σ ≤ −c_M(pq)^{−σ} if p ≤ min(q,r), q ≤ Mp and sin θ_x ≤ η_M.* By homogeneity let p = 1. On the compact set 𝒦 = {(q,θ_x): 1 ≤ q ≤ M, 0 ≤ θ_x ≤ π, r ≥ 1}, r² = 1+q²−2q cos θ_x, p_σ is a continuous function (all sides are ≥ 1, and cos θ_y = (1+r²−q²)/(2r), cos θ_z = (q²+r²−1)/(2qr)).
At θ_x = 0 we have r = q−1 ≥ 1, cos θ_y = −1, cos θ_z = 1 and p_σ = q^{−σ}−(q−1)^{−σ}+(q(q−1))^{−σ} = (q(q−1))^{−σ}[(q−1)^σ+1−q^σ] < 0, because σ > 1 and q > 1. At θ_x = π we have r = q+1, cos θ_y = cos θ_z = 1 and p_σ = −q^{−σ}+(q+1)^{−σ}+(q(q+1))^{−σ} = (q(q+1))^{−σ}[q^σ+1−(q+1)^σ] < 0.
So p_σ < 0 on the compact set 𝒦∩{sin θ_x = 0}, and by continuity p_σ ≤ −c_M on 𝒦∩{sin θ_x ≤ η_M} for some c_M, η_M > 0. As (pq)^{−σ} = q^{−σ} ≤ 1, the claim follows.
Now let κ ≤ κ_M, where 2M√(2κ_M) ≤ η_M, and sin θ_x ≤ 2M√(2κ). By the claim Σ_vT_G ≤ −c_M'(pq)^{−σ}(pq sin θ_x)^{−2a} = −c_M'(pq)^{−s}(sin θ_x)^{−2a}. On the other hand |Σ_vT_H| ≤ 3Cκ^{−a}p^{−2s} ≤ C_M'κ^{−a}(pq)^{−s}. So Σ_vT_D = Σ_vT_G−Σ_vT_H ≤ 0, and N = 0, if (sin θ_x)^{2a} ≤ (c_M'/C_M')κ^a, that is, if sin θ_x ≤ c_M''√κ (a > 0). In the remaining range c_M''√κ ≤ sin θ_x ≤ 2M√(2κ), (i) gives N ≤ C₁(c_M'')^{−2a}κ^{−a}(pq)^{−s}. ∎

---

# 7. The energy of the error term

Let ν be finite with growth Λ (order s > 1), θ(w,r) = ν(B(w,r))r^{−s}, and for 0 < ϑ ≤ 1

  E(r,ϑ) := ∫θ(w,16ϑr)θ(w,16r)dν(w).

**Lemma 7.1 (aligned pairs).** *For p,q > 0 and 0 < ϑ ≤ 1 let P_x(p,q,ϑ) be the set of all (y,z) with p ≤ |y−x| < 2p, q ≤ |z−x| < 2q and sin∠(y−x,z−x) ≤ ϑ. Then*
  (7.1) ∫(ν×ν)(P_x(p,q,ϑ))dν(x) ≤ Cϑ^{s−1}(pq)^s(E(p,ϑ)E(q,ϑ))^{1/2}.
*Proof.* Let ϑ ≥ 1/8. Then (ν×ν)(P_x) ≤ ν(B(x,2p))ν(B(x,2q)), and by Cauchy–Schwarz the integral is at most the product of the square roots of ∫ν(B(x,2r))²dν(x), r = p,q. Since 2r ≤ 16ϑr, ν(B(x,2r))² ≤ (16ϑr)^sθ(x,16ϑr)(16r)^sθ(x,16r); and ϑ^{s−1} ≥ 8^{1−s}.
Let ϑ < 1/8. Let e_1,…,e_I be a maximal set of lines through 0 (unit vectors up to sign) with sin∠(e_i,e_{i'}) ≥ ϑ for i ≠ i'. Put S_i^r(x) = {w: r ≤ |w−x| < 2r, sin∠(w−x,e_i) ≤ 2ϑ}. If (y,z) ∈ P_x(p,q,ϑ), there is i with sin∠(y−x,e_i) < ϑ by maximality, and then sin∠(z−x,e_i) ≤ 2ϑ. So (ν×ν)(P_x) ≤ Σ_iν(S_i^p(x))ν(S_i^q(x)), and by Cauchy–Schwarz twice ∫(ν×ν)(P_x)dν(x) ≤ (J_pJ_q)^{1/2}, J_r := ∫Σ_iν(S_i^r(x))²dν(x). It suffices to show J_r ≤ Cϑ^{s−1}r^{2s}E(r,ϑ).
Fix x and i. S_i^r(x) lies in a tube of length 5r and radius 5ϑr around x+ℝe_i. Let {w_k} be a maximal ϑr-separated subset of S_i^r(x)∩supp ν; by packing it has at most C/ϑ points, and the balls B(w_k,ϑr) cover S_i^r(x)∩supp ν and have bounded overlap. So by Cauchy–Schwarz
ν(S_i^r(x))² ≤ (C/ϑ)Σ_kν(B(w_k,ϑr))² ≤ (C/ϑ)Σ_k∫_{B(w_k,ϑr)}ν(B(w,2ϑr))dν(w) ≤ (C/ϑ)∫_{S̃_i^r(x)}ν(B(w,2ϑr))dν(w),
S̃_i^r(x) = {w: r/2 ≤ |w−x| < 3r, sin∠(w−x,e_i) ≤ 6ϑ}: for w ∈ B(w_k,ϑr), |w−x| ≥ 7r/8, and the part of w−x orthogonal to e_i has length at most 2r·2ϑ+ϑr. For fixed x every w lies in at most C(d) of the sets S̃_i^r(x), because the e_i are ϑ-separated. Hence
J_r ≤ (C/ϑ)∫∫_{|w−x|<3r}ν(B(w,2ϑr))dν(w)dν(x) ≤ (C/ϑ)∫ν(B(w,2ϑr))ν(B(w,3r))dν(w) ≤ (C/ϑ)(ϑr)^sr^sE(r,ϑ). ∎

**Lemma 7.2.** *Let δ > 0, r_j = 2^jδ, j ≥ 0. Then Σ_{j≥0}E(r_j,ϑ) ≤ CW_δ(ν)+C(1+log(1/ϑ))Λ²ν(ℝ^d) for 0 < ϑ ≤ 1.*
*Proof.* E(r,ϑ) ≤ ½∫(θ(w,16ϑr)²+θ(w,16r)²)dν(w). For ϱ ≥ δ, θ(w,ϱ)² ≤ C∫_ϱ^{2ϱ}θ(w,t)²dt/t, since θ(w,t) ≥ 2^{−s}θ(w,ϱ) for ϱ ≤ t ≤ 2ϱ. So the terms with radius ≥ δ sum to at most CW_δ(ν). The radii 16ϑr_j < δ occur for at most 1+log₂(1/ϑ) values of j, and there θ ≤ Λ. ∎

**Proposition 7.3.** *Let a > 0, M ≥ 2 and κ ≤ κ_M. Then for every finite ν with growth Λ and every δ > 0*
  (7.2) ∭_UN dν³ ≤ (C₂M^{−1}+C_Mκ^{(σ−1)/2})W_δ(ν)+C(M,κ)Λ²ν(ℝ^d),
*C₂ depending only on d and s.*
*Proof.* N and U are symmetric, and every triple has a shortest side; so ∭_UN dν³ ≤ 3∭_{U'}N dν³, U' = {(x,y,z) ∈ U: p ≤ min(q,r)}. Collinear triples are null (Lemma 4.1(ii)). On U' let r_i ≤ p < 2r_i and r_j ≤ q < 2r_j, i,j ≥ 0; p ≤ q gives i ≤ j. The angle between y−x and z−x is θ_x.
*Part I: q ≥ Mp.* Then 2^{j−i} > M/2. Split by 2^{−k−1} < sin θ_x ≤ 2^{−k}, k ≥ 0. By Lemma 6.1(i), N ≤ C(r_ir_j)^{−s}2^{i−j}2^{2ak}, and (y,z) ∈ P_x(r_i,r_j,2^{−k}). By (7.1), and 2a−(s−1) = −(σ−1),
∭_{Part I}N dν³ ≤ CΣ_{i≤j, 2^{j−i}>M/2}2^{i−j}Σ_{k≥0}2^{−k(σ−1)}(E(r_i,2^{−k})E(r_j,2^{−k}))^{1/2}.
With (ab)^{1/2} ≤ (a+b)/2, the geometric sums over i, respectively j, are at most C/M, so this is at most (C/M)Σ_k2^{−k(σ−1)}Σ_jE(r_j,2^{−k}). By Lemma 7.2 and σ > 1 it is at most (C₂/M)W_δ(ν)+CΛ²ν(ℝ^d).
*Part II: q < Mp.* By Lemma 6.1(ii), N ≤ C_Mκ^{−a}(pq)^{−s} and N = 0 unless sin θ_x ≤ ϑ := min(1,C_M√κ). Here i ≤ j ≤ i+log₂(2M). By (7.1) and Lemma 7.2
∭_{Part II}N dν³ ≤ C_Mκ^{−a}ϑ^{s−1}Σ_{i≤j≤i+log₂(2M)}(E(r_i,ϑ)E(r_j,ϑ))^{1/2} ≤ C_Mκ^{−a}ϑ^{s−1}Σ_jE(r_j,ϑ) ≤ C_Mκ^{(s−1)/2−a}W_δ(ν)+C(M,κ)Λ²ν(ℝ^d),
and (s−1)/2−a = (σ−1)/2. ∎

---

# 8. The form of H and the hypothesis

**Lemma 8.1.** *Let H ∈ C^∞([−1,1]) be odd. Let μ be a measure with growth Λ, Q a cube, ν = μ|_Q, δ > 0. Suppose that T_K is bounded on L²(μ) with constant A for every normalized homogeneous kernel. Then |(1/3)∭_UΣ_vT_Hdν³| ≤ C(H)(A²+Λ²)μ(Q). If H is a polynomial of degree D, it is enough that the operators T_{K_{lm}}, l odd, l ≤ D, are bounded, and A is replaced by the maximum of their norms.*
*Proof.* On U |T_H| ≤ ‖H‖_∞δ^{−2s}, and U is symmetric; so the left side is |∭_UT_H(x;y,z)dν³|, and ∭_UT_H = ∭_{p,q>δ}T_H−∭_{p,q>δ,r≤δ}T_H. In the last integral 1/2 < p/q < 2, so it is at most C‖H‖_∞∫∫_{p>δ}p^{−2s}ν(B(y,2δ))dν(y)dν(x) ≤ C‖H‖_∞Λ²ν(ℝ^d).
H(ω·ω') is an odd C^∞ zonal function on S×S. By the Funk–Hecke formula H(ω·ω') = Σ_{l odd}η_lΣ_mY_{lm}(ω)Y_{lm}(ω'), and η_l decreases faster than every power of l (apply powers of the Laplace–Beltrami operator); if H is a polynomial of degree D, only l ≤ D occur. ‖Y_{lm}‖_{C¹(S)} grows at most like a power of l, and the number of m also. K_{lm}/λ_{lm} is normalized for λ_{lm} = C‖Y_{lm}‖_{C¹(S)}, so Σ_{l odd}|η_l|Σ_mλ_{lm}² < ∞. The expansion converges absolutely and uniformly, so with u = y−x = |u|ω, u' = z−x = |u'|ω',
∭_{p,q>δ}T_Hdν³ = ∫∬_{|u|,|u'|>δ}(|u||u'|)^{−s}H(ω·ω')dν(y)dν(z)dν(x) = Σ_{l odd}η_lΣ_m∫|T_{K_{lm},δ}ν(x)|²dν(x),
because Y_{lm} is odd, so Y_{lm}(ω)Y_{lm}(ω') is unchanged if y−x, z−x are replaced by x−y, x−z. For ν = 1_Qμ, ∫_Q|T_{K_{lm},δ}(1_Qμ)|²dμ ≤ A²λ_{lm}²μ(Q). So this is at most C(H)A²μ(Q) in absolute value. ∎

*Truncations.* In the source the truncation is over {|x−y| ≥ ε}. For every x, μ({|x−y| = ε}) = 0 for all but countably many ε; so by Fubini for almost every ε both truncations agree for μ-almost every x. Hence Lemma 8.1 holds for almost every δ. This is enough: at the end W_δ is used only along a sequence δ → 0, and W_δ increases as δ decreases.

---

# 9. Proof of Theorem 1

Let μ, A be as in Theorem 1. The kernels u_j|u|^{−s−1} are normalized homogeneous kernels up to a constant factor, so by (I4) μ has growth Λ ≤ CA. Let Q be a cube, ν = μ|_Q: finite, bounded support, growth Λ. If μ(Q) = 0 there is nothing to prove. Let δ > 0 be such that Lemma 8.1 holds for δ₁ = c_0δ. By (4.2), (5.1) for δ₁, (6.2) (**here ν ≥ 0 is used**), Lemma 8.1 and (7.2) for δ₁,

W_δ(ν) ≤ C_0[(1/3)∭_{U(δ₁)}Σ_vT_Gdν³+CΛ²ν(Q)] ≤ C_0[(1/3)∭_{U(δ₁)}Σ_vT_Hdν³+(1/3)∭_{U(δ₁)}N dν³+CΛ²ν(Q)]
  ≤ C(H)(A²+Λ²)ν(Q)+(C_0/3)(C₂M^{−1}+C_Mκ^{(σ−1)/2})W_{δ₁}(ν)+C(M,κ)Λ²ν(Q).

Here M ≥ 2 and κ ≤ κ_M are still free, and H depends on κ (Section 6). Moreover W_{δ₁}(ν) ≤ W_δ(ν)+Λ²log(1/c_0)ν(Q). C_0 and C₂ depend only on d and s. Choose M with C_0C₂/(3M) ≤ 1/8, and then κ ≤ κ_M with C_0C_Mκ^{(σ−1)/2}/3 ≤ 1/8; this is possible because σ > 1. Now M, κ and H depend only on d and s. W_δ(ν) is finite, since θ_ν(x,r) ≤ min(Λ,ν(Q)r^{−s}). So W_δ(ν) ≤ ¼W_δ(ν)+C(A²+Λ²)ν(Q), and W_δ(ν) ≤ CA²μ(Q). Let δ → 0: W₂(μ,Q) = ∫∫_0^∞θ_ν(x,r)²(dr/r)dν(x) ≤ CA²μ(Q). ∎

(If s ≤ 3, then N = 0 and H = 2(s−1)c; only the Riesz kernels are used, and the proof is that of [I, Theorem 4(b)].)

---

# 10. Proof of Theorem 2

Let M, κ, H be as in Section 9. By the Weierstrass theorem (approximate H' uniformly by polynomials, integrate, and take the odd part) for every ε₁ > 0 there is an odd polynomial H₁ with |H−H₁| ≤ ε₁ and |H'−H₁'| ≤ ε₁ on [−1,1]. Let h = H−H₁. *If p ≤ min(q,r), then |Σ_vT_h| ≤ C₃ε₁(pq)^{−s}(p/q).* Indeed, as in the proof of Lemma 6.1(i), with ĥ(ξ) = h(cos ξ), |ĥ|,|ĥ'| ≤ ε₁, ĥ(π−ξ) = −ĥ(ξ): |T_h(x)+T_h(y)| ≤ (pq)^{−s}(ε₁θ_z+Cε₁p/q) ≤ Cε₁(pq)^{−s}(p/q), and |T_h(z)| ≤ ε₁(qr)^{−s} ≤ Cε₁(pq)^{−s}(p/q)^s.
As in Part I of the proof of Proposition 7.3, now with ϑ = 1 and without the condition q ≥ Mp, ∭_U|Σ_vT_h|dν³ ≤ Cε₁Σ_{i≤j}2^{i−j}(E(r_i,1)E(r_j,1))^{1/2} ≤ C₄ε₁(W_δ(ν)+Λ²ν(ℝ^d)). In Section 9 write Σ_vT_H = Σ_vT_{H₁}+Σ_vT_h. This adds the term (C_0C₄ε₁/3)W_{δ₁}(ν), and C_0C₄ε₁/3 ≤ 1/8 for a suitable ε₁ = ε₁(d,s). Then W_δ ≤ ⅜W_δ+C(…)ν(Q), and Lemma 8.1 is applied to H₁ only: it uses only the operators T_{K_{lm}} with odd l ≤ D := max(1,deg H₁). The growth follows from the operators with l = 1, whose span contains the kernels u_j|u|^{−s−1}. D depends only on d and s.
The converse: [JN16, Theorem 1.1]: for s ∉ ℤ and non-atomic μ, all s-dimensional CZOs (smooth odd kernels) are bounded on L²(μ) if and only if W₂(μ,Q) ≤ Cμ(Q) for all cubes Q. ∎

---

# 11. The opposite question: proof of Proposition 4

Let Φ be as in Proposition 4. For x = 0 and y = |y|ω, z = |z|ω', Φ = (|y||z|)^{−δ₀}ψ(log(|y|/|z|),ω·ω') with ψ(t,c) = Φ(e^t,e^{−t},2cosh t−2c), and ψ̂_l(τ) = ∫_ℝ∫_Sψ(t,ω·e)P_l(ω·e)e^{−iτt}dσ(ω)dt. ψ ∈ L¹(ℝ×S) [N2, Lemma 1]. For a function F on ℝ^{2d}∖{0}, homogeneous of degree −2d and integrable on the unit sphere Σ of ℝ^{2d}, let ⟨F⟩ = ∫_ΣF. If F(y,z) = (|y||z|)^{−d}f(log(|y|/|z|),ω·ω'), then ⟨F⟩ = |S|∫_ℝ∫_Sf(t,ω·e)dσ(ω)dt (polar coordinates, [N2, proof of Lemma 2]).
*(a) Integrability.* BΦ and T_GΦ (vertex x = 0) are in L¹(Σ). On Σ at most one of |y|,|z|,|y−z| is small. Near y = 0, |B|,|T_G| ≤ C|y|^{−s}(sin θ_x)^{−2a} (Lemma 4.2(i)) and |Φ| ≤ C|y|^{−2max a_j}, with s+2max a_j < s+δ₀ = d and 2a < d−1. Near z = 0 the same. Near y = z, with u = y−z: |B| ≤ C|u|^{1−s}(sin∠(u,y))^{−2a}, |T_G| ≤ C(|u|sin∠(u,y))^{−2a}, |Φ| ≤ C|u|^{−2max a_j}, and s−1+2max a_j < d, 2a+2max a_j < s−σ+d−s < d. Away from these sets the only singularity is dist(·,collinear)^{−2a} on a set of codimension d−1 > 2a.
*(b) ⟨BΦ⟩ = 0.* The linear maps (y,z) ↦ (z,y) and (y,z) ↦ (−y,z−y) have determinant ±1 and permute the vertices of the triangle (0,y,z); Φ is symmetric. By (a) and (4.1), 3⟨BΦ⟩ = ⟨(Σ_vB)Φ⟩ = ⟨(Σ_vT_G)Φ⟩ = 3⟨T_GΦ⟩. Now ⟨T_GΦ⟩ = |S|∫_SG(ω·e)Ψ(ω·e)dσ(ω), Ψ(c) = ∫_ℝψ(t,c)dt ∈ L¹(S), GΨ ∈ L¹(S). The Funk–Hecke coefficients of Ψ are the numbers ψ̂_l(0). They vanish for odd l, so the odd part of Ψ is 0 almost everywhere, and since G is odd, ⟨T_GΦ⟩ = 0.
*(c) ⟨BΦ⟩ > 0 unless Φ = 0.* On the cylinder B = (|y||z|)^{−s}β(t,c)(1−c²)^{−a}, where β is the function of the kernel B̃ = (|y||z|)^{σ−s}B^(σ) of order s. As in 4.3(b), β(1−c²)^{−a} = Σ_kc_kc^{2k}β, and by (a) and dominated convergence ⟨BΦ⟩ = |S|Σ_kc_k∫_{ℝ×S}c^{2k}βψ. The kernel (ω·ω')^{2k}B̃ is of order s and symmetric, has the bound (A2) of [N2] for the order s (by (I2): |B̃| ≤ Cp^{2σ−2s−σ−1}r^{1−σ} ≤ Cp^{−s−1}r^{1−s} if 1/e ≤ p/q ≤ e, since r ≤ (1+e)p, and |B̃| ≤ C(pq)^{−s}min(p/q,q/p) otherwise), and its transforms are ≥ 0, since it is the product of two positive semi-definite kernels. So [N2, Lemma 3] applies to each k, and every term is ≥ 0. Hence 0 = ⟨BΦ⟩/|S| ≥ ∫βψ = (2π|S|)^{−1}Σ_lN(l)∫β̂_l(τ)ψ̂_l(τ)dτ ≥ 0, β̂_l = 2πb_l^(σ) > 0 for τ ≠ 0. So ψ̂_l = 0 for all l (they are continuous), ψ = 0, and Φ = 0. ∎

---

# 12. Edge cases and sanity checks

1. *Where σ > 1 is used:* in Lemma 4.2 (area powers are integrable against measures of growth s, because s−σ < s−1); in Lemma 6.1(ii) (nearly collinear triangles have a negative vertex sum); in Proposition 7.3 (the sum over k and the power κ^{(σ−1)/2}). *Where s ∉ ℤ is used:* only in (I5). *Where μ ≥ 0 is used:* only in (6.2).
2. *Consistency with [N2] and `riesz-forms-higher-degree`.* For the Riesz kernel alone H would have to be a multiple of c. For s > 3 the function G is not close to a multiple of c on |c| ≤ 1−κ, the error N is then not small on fat triangles, and the absorption fails. In `riesz-forms-higher-degree`, Theorem 3, a non-negative remainder in the identity itself cannot help; here the remainder is not in the identity but in an inequality for positive measures, and it is paid by the Wolff energy, which is then absorbed by a non-algebraic argument (I5).
3. *Integer s.* Without (I5) the proof gives, for ν = μ|_Q, every ε > 0 and every ψ = φ(|u|)Y(u/|u|) with φ ∈ C_c^∞(0,∞), Y of degree l, and ∫φt^{s−1}dt = 0 if l ≠ 1: ∫∫_δ^∞|V_t^ψν|²(dt/t)dν ≤ C(ψ,ε)(A²+Λ²)μ(Q)+εW_δ(ν). For planes W_δ is of the size of the number of scales; so nothing follows for integer s.
4. *s close to an integer:* C_0 in (4.2) comes from a compactness argument for non-integer s and is not controlled as s approaches an integer; so neither are κ and D(d,s).
5. *d = 2, 3:* for d = 2, s < 2 and σ = s; for d = 3 and s < 3 also σ = s: only the Riesz kernels are needed (as in [I]). The new case is s > 3, d ≥ 4.

---

# 13. Numerical checks (evidence only)

- `code_A/check_kernel.py`: (4.1) at 800 random triangles, s = 4.2, 15.3, 31.7, 80.5, σ between 1.5 and 3, 40 digits: relative error 4·10⁻³⁷. The multipliers of B in ℝ^d by direct quadrature for (s,σ,d) = (4.5,2,9), (15.5,2,31), (15.5,3,60), (33.3,2,70), (33.3,3,34), (62.5,2.5,99), l = 0,…,4, τ = 0.5, 1, 2, 4: all positive and at least the multipliers of B^(σ).
- `code_A/check_domination.py`: Lemma 6.1, with p = 1 the shortest side, s = 5.5, 7.5, 15.5, 31.5, σ = 2, 3, κ = 10⁻², 10⁻³, 10⁻⁴, M = 5, 20, 80. For comparable sides N vanishes if sin θ_x < 0.62√κ, and N(pq)^sκ^a is bounded (it depends on s, not on κ). On needles N(pq)^s(q/p)(sin θ_x)^{2a} ≤ 23 (σ = 3) and ≤ 12 (σ = 2), independent of κ and M.

---

# 14. Bearing on the sheet N056, and what stays open

*The question of the sheet* ("Let d ≥ 3, s ∈ (1,d−1)∖ℤ, μ non-atomic … Must W₂(μ,Q) ≤ C'μ(Q) hold?") *is answered completely: yes, for every pair (s,d).* Before, it was answered for min(s,d−s) ≤ 13 and for d ≤ 51 (`provedrange` of the sheet), by the Riesz kernel alone.
What the other kernels add: for s > 3 they replace the Riesz kernel alone, for which the three-point method fails for large s and d−s ([N2], `riesz-forms-higher-degree`).
*Open:* the Riesz kernel alone for s > 13, d−s > 13, d ≥ 52 (N041; not a question of N056); the size of D(d,s) in Theorem 2; whether for given d and s fewer kernels suffice.

---

# 15. Novelty, credit, literature

- *Credit.* The question is from [JN16]; there all smooth odd kernels are treated, and the converse is known ([MPV05], [ENV10], [JN16]). The kernel B^(σ), its positivity for σ ≤ 3, the chain from square functions to the Wolff energy and the compactness argument (I5) are from [I] (see there for credit; the last step has a second proof through [JNT18] and a third one through Chousionis–Prat–Tolsa, IMRN 2016). The dual certificates are from [N2]. The suggestion to use all odd homogeneous kernels with coefficients of any sign is from the reverse audit of 22 December 2026 (`catalog/recheck/reverse_audit_3.md`). Multiplication by a symmetric positive semi-definite function (Schur product) and absorption of a small part of the energy are standard tools.
- *New as far as we can tell:* Theorems 1 and 2, Proposition 3 (area powers), the comparison of vertex sums with its error estimate (Sections 6 and 7), Proposition 4.
- *Searches* (22 December 2026, 07:55 PT): DataCite, Crossref, zbMATH and arXiv, with the keywords Wolff energy, homogeneous Calderón–Zygmund, non-integer dimension, Mateu–Prat–Verdera, antisymmetric kernels. Found: the source [JN16], [JNRT20], Dąbrowski (arXiv:2106.00303, Riesz transform, subcritical Wolff-type condition), [CPT16]; nothing on the homogeneous class. The openness check of 6 December 2026 (sheet) lists [HJ25] as the only work citing [JN16].

---

# 16. What an auditor should attack hardest

1. **Lemma 6.1(ii):** the sign of p_σ on collinear triangles (both orders of the points) and the compactness constant; that N vanishes for sin θ_x ≤ c√κ. **Lemma 6.1(i)** with a constant independent of κ and M: the derivative of the cut-off in (6.1), the concavity of the sine on [θ_x,θ_x+θ_z].
2. **Lemma 7.1:** Cauchy–Schwarz over the directions, the number C/ϑ of balls, the bounded overlap, the factor ϑ^{s−1}. **Proposition 7.3:** the exponent (σ−1)/2; C₂ does not depend on M or κ.
3. **The order of the constants in Section 9:** C_0 (from d, s), then M, then κ (then H, ε₁, D).
4. **Proposition 3(ii):** the Schur product with signed measures, the identity (3.2) for signed measures (4.3(a)), the interchange of the sum over k with the integral.
5. **Lemma 4.2:** the area power is integrable near collinear triples only because s−σ < s−1; the case r ≤ δ < p,q.
6. **(I5):** that [I, 6.4] is used for the order s with (s,d) not good; that no step of [I, 6.1–6.4] uses goodness; the moment condition of order s in Proposition 4.4.
7. **Lemma 8.1:** the expansion of a smooth odd zonal function into products of odd spherical harmonics, and the truncation {p,q > δ}.

---

# 17. Proposed text for the sheet N056 (LaTeX)

```latex
\newcommand{\provedrange}{for every $d\ge3$ and every non-integer $s\in(1,d-1)$}
\newcommand{\openrange}{no pair}

\noindent\textbf{Our progress:} verified (passed hostile audit and blind reconstruction) --- \textbf{the answer is yes for every $d$ and every non-integer $s\in(1,d)$.} Even finitely many homogeneous kernels, depending only on $d$ and $s$, suffice.

\begin{quote}
\textbf{Theorem.} Let $d\ge2$, $s\in(1,d)\setminus\Z$, and let $\mu$ be non-atomic. If all $s$-dimensional Calder\'on--Zygmund operators with homogeneous odd kernels are bounded on $L^2(\mu)$ (with one constant for the normalized kernels), then $\mathcal W_2(\mu,Q)\le C\mu(Q)$ for every cube $Q$.
There is $D=D(d,s)$ such that it is enough to assume this for the kernels $Y(x/|x|)|x|^{-s}$ with spherical harmonics $Y$ of odd degree at most $D$. Conversely, the Wolff energy condition implies that all $s$-dimensional operators with smooth odd kernels are bounded \cite{JN16}.
\end{quote}
\emph{Proof in brief.} Let $\sigma=\min(s,3)$. For the order $\sigma$ there is a kernel $B^{(\sigma)}_x(y,z)$ that is positive semi-definite about every $x$ in every dimension, and whose sum over the three vertices is $2(\sigma-1)\sum_v(\text{sides at }v)^{-\sigma}\cos\theta_v$ (problem N041, step 3). Let $A$ be twice the area of the triangle $xyz$. Then $A^{-(s-\sigma)}B^{(\sigma)}_x$ is positive semi-definite as well, because $A^{-(s-\sigma)}=(|y-x||z-x|)^{-(s-\sigma)}(1-\cos^2\theta_x)^{-(s-\sigma)/2}$ has a power series in $\cos^2\theta_x$ with non-negative coefficients; and since $A$ is symmetric, its sum over the vertices is $\sum_v(\text{sides at }v)^{-s}G(\cos\theta_v)$ with $G(c)=2(\sigma-1)c(1-c^2)^{-(s-\sigma)/2}$. So its triple integral against $\mu^3$ is, up to $C\Lambda^2\mu(Q)$, a sum of non-negative square functions; for non-integer $s$ these control the Wolff energy (problem N041).
On the other side replace $G$ by a smooth odd function $H$ that agrees with $G$ except near $c=\pm1$. The form of $H$ is a combination of $\int|T_K\mu|^2d\mu$ with homogeneous kernels $K$. The difference of the vertex sums has a positive part only on triangles with two very unequal sides and on nearly collinear triangles; this uses that collinear triangles have a negative vertex sum. A measure with $\mu(B(x,r))\le\Lambda r^s$, $s>1$, charges such triangles little, and the contribution is at most a small multiple of the Wolff energy, which is absorbed. The last step uses that $\mu$ is non-negative.
\emph{Novelty.} New as far as we can tell. \emph{What remains} is no longer part of this problem: the Riesz kernels alone (problem N041) for $s>13$, $d-s>13$, $d\ge52$.
```

---

# References

[I] `targets/riesz-square-function/constructor_A.md` (verified, `AUDIT.md` there). [N2] `targets/riesz-null-forms-integer/constructor_A2.md` (verified). [JN16] B. Jaye, F. Nazarov, arXiv:1604.02014. [JNRT20] B. Jaye, F. Nazarov, M. C. Reguera, X. Tolsa, Mem. Amer. Math. Soc. 266 (2020), no. 1293. [JNT18] B. Jaye, F. Nazarov, X. Tolsa, Adv. Math. 339 (2018), 60–112. [MPV05] J. Mateu, L. Prat, J. Verdera, J. Reine Angew. Math. 578 (2005), 201–223. [ENV10] V. Eiderman, F. Nazarov, A. Volberg, Proc. London Math. Soc. (3) 101 (2010), 727–758. [CPT16] V. Chousionis, L. Prat, X. Tolsa, Int. Math. Res. Not. IMRN 2016, no. 8, 2295–2319. [HJ25] J. Hoffman, B. Jaye, arXiv:2510.26934.

---

# Times (PT, 22 December 2026)

06:58–07:20 reading of the rules, of [I], [N], [N2], of the duality report and of the reverse audit; 07:20 the area power; 07:21 numerical test of its positivity; 07:45–07:48 numerical test of the comparison of vertex sums; 07:50–08:01 this text; then a second reading, finished at 08:07, and small corrections, the last one at 08:09 (changes: one letter in Section 10 that had two meanings, wording of remarks 12.3 and 12.4).

---

# Errata after the audit (22 December 2026)

From `audit_hostile_A.md` (Section 6) and `blind_reconstruction_A.md`. The audited text has md5 c558f84e46bb3db41dce3f78f6366614; only this section was added. **No proof changes.**

1. **Section 17 (sheet text)** is replaced by the text on the sheet N056. The fixes: (F1) "sides at v" means the product of the two sides at v; (F2) no range macros; (F3) one constant for all kernels is the convention of the source, but by Theorem 2 a constant that depends on the kernel is enough; (F4) the step from the square functions to the Wolff energy holds for every non-integer s, without a condition on (s,d); (F5) the earlier theorem on the Riesz kernels alone stays on the sheet, because its hypothesis is weaker.
2. **Section 8, truncations.** {|x−y| > ε} is the increasing union of the sets {|x−y| ≥ ε'}, ε' > ε. By Fatou's lemma the bound of the source gives the bound for the open truncation for every ε, not only for almost every one.
3. **(I5)** has two further sources: Jaye–Nazarov–Tolsa, Adv. Math. 339 (2018), Theorem 3.1 (refereed; with the reduction in `blind_reconstruction_A.md`, Lemma 6), and `targets/square-function-sio-direct/AUDIT.md`, Part 4 (elementary, without compactness). With them only the harmonics of degree l = 1 are needed in Proposition 4.4.
4. **(I3)** is needed only for σ = 3, and there the kernel and its multipliers are elementary: with the angles α, β, γ at x, y, z, B^(3)_x(y,z) = 4cos α cos(β−γ)/(pqr)², and b_l^(3)(τ) = ¼π^(d/2−1)Γ(d/2)·τ²(τ²+l(l+d−2)+1)·|Γ((l−1+iτ)/2)/Γ((l+d+1+iτ)/2)|² (`audit_hostile_A.md`, 3.8). For all 1 < σ ≤ 3 there is a short proof of the positivity in `blind_reconstruction_A.md`, 7.2.
5. **A shorter comparison** (`blind_reconstruction_A.md`, Lemmas 1, 3, 4): approximate c(1−c²)^(−a) by odd polynomials in the norm sup(|F|(sin θ)^b+|F'|(sin θ)^(b+1)), F(θ) = f(cos θ), s−σ < b < s−1. Then neither the sign of the vertex sum on nearly collinear triangles (Lemma 6.1(ii)) nor the positivity of the measure in (6.2) nor the two parameters M, κ are needed.
