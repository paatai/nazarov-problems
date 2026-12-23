Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of `blind_statements_A2.md` (N053, third attack, supplement)

Tuesday 22 December 2026, times in Pacific time. Started 11:36; first complete version 11:51; this version 11:55.

## 1. Verdicts

| Statement | Verdict | Used |
|---|---|---|
| Theorem 6, first part: γ is not the zero series | **VALID**, complete proof (Sections 4–6) | Corollary 5; the fact on weak limits; David's theorem; the formula for lines, proved again in (2.6). Classical: Paley–Wiener–Schwartz, Phragmén–Lindelöf |
| Theorem 6, second part: if γ has no pole, it is a non-constant entire function of exponential type | **VALID**, complete proof (Section 3; "non-constant" is the first part, because γ(0) = 0) | Corollary 5; elementary Nevanlinna theory. Theorem 2 is not needed, it comes out again |
| Corollary 7 (named in my task) | **NOT RECONSTRUCTED: the statement is not in the file** (md5 d850211d0cf0a4be4fc15970386cee36, 11:27 PT; it contains only Theorem 6). Asked for at 11:48; Remarks 3 and 4 in Section 7 give two consequences of Theorem 6 that I found myself | – |

No correction of Theorem 6 is necessary.

**What I read.** `blind_statements_A2.md`, the rules, and `blind_statements_A.md` (md5 9103d23fd9cf380b72733e53286a5165; statements only), because the first file takes its definitions, Theorem 2 and Corollary 5 from there. I opened nothing else in the folder, no other target, no sheet and no git history. No hint was used.

**Idea.** If γ = 0, then for every polynomial P the form P(C)dz̄−uP'(C)dz is closed. This gives an exact identity for the distribution of the values of C (Proposition 3): off a disc, the image under C of |u|²dA is a positive measure whose ∂∂̄-derivative is the image of dA. So it has a bounded subharmonic density, and hence |u| ≤ b|C'| wherever C is far from its values on a surrounding curve. With two nested curves this holds in a full neighbourhood of a point of the support. So the analytic function z̄+u/C' is bounded there. It extends across the support by David's theorem, and it is equal to z̄ on the support. So the support lies on smooth arcs, which is impossible.

## 2. Conventions and standard facts

ν is AD-regular with constant C₀ and unbounded support E; Ω = ℂ∖E; ν has constant densities of all orders; C = C_ν, u = u_ν−λ. dA is area, dz̄∧dz = 2i dA. K denotes constants that may depend on ν and on the bounded set in question. On Ω the function C is analytic, C' = ∂C, and ∂̄u = −C'. For a Jordan polygon σ ⊂ Ω let D_σ be its interior; D_σ∩E is compact, because σ∩E = ∅.

(2.1) ν(B(z,r)) ≤ 2C₀r for all z ∈ ℂ, r > 0. (If x ∈ E∩B(z,r), then B(z,r) ⊂ B(x,2r).) By the density theorems K⁻¹ν ≤ 𝓗¹⌞E ≤ Kν.
(2.2) |{z ∈ B(0,R): dist(z,E) < δ}| ≤ Kδ for 0 < δ ≤ 1: a maximal δ-separated subset of E∩B(0,R+1) has at most K/δ points. So |E| = 0.
(2.3) |C(z)|+|u(z)| ≤ K(1+log⁺(1/dist(z,E))) for z ∈ B(0,R)∖E: by (2.1) the part |w| ≤ 2R+2 of the integrals gives this bound, and for |w| > 2R+2 the brackets are at most K|w|⁻². With (2.2), for every R there is c > 0 with ∫_{B(0,R)}e^{c(|C|+|u|)}dA < ∞.
(2.4) The coefficient of tᵐ in (*), m ≥ 1, is ∂̄(uC^{m−1}/(m−1)!)+∂(Cᵐ/m!) = Σ_{1≤j≤m−2}γ_j∂̄(C^{m−1−j}/(m−1−j)!).
(2.5) If f, g ∈ L¹_loc(ℂ) are continuous near a Jordan polygon σ and ∂̄f+∂g = 0 in the sense of distributions, then ∮_σ(f dz−g dz̄) = 0 (mollify and use Green's formula).
(2.6) *Lines.* Let ν = D𝓗¹⌞L, L with direction e^{iα}. In coordinates z = e^{iα}(x+iy) one gets C = C₀+c·sgn y with c = −iπDe^{−iα}, and u = e^{−2iα}c·sgn y+u₀. The jumps in (*) give tγ = e^{−2iα}(tc·coth(tc)−1)+tu₀; as γ has no constant term, u₀ = 0. This is the formula in Theorem 2, tγ(t) = e^{−2iα}(s cot s−1), s = πDe^{−iα}t. So γ ≠ 0, and γ has the poles s = kπ, k ∈ ℤ∖{0}.

**Lemma 1.** *Suppose that ν is not of the form D𝓗¹⌞L.*
*(a) 𝓗¹(E∩Γ) = 0 for every rectifiable curve Γ.*
*(b) For x ∈ E and ε > 0 there is a Jordan polygon σ ⊂ B(x,ε)∖E with x ∈ D_σ.*
*(c) Ω is connected, and C is not constant on any nonempty open subset of Ω.*
*(d) If U is a bounded open set and U∩E is compact, then every bounded analytic function on U∖E extends to an analytic function on U.*
*(e) If σ ⊂ Ω is a Jordan polygon with D_σ∩E ≠ ∅, then C is unbounded on D_σ∖E.*

*Proof.* (a) is Corollary 5. (b) A continuum in E∩B̄(0,R) with more than one point has positive finite length, and it is covered by countably many rectifiable curves up to a set of length 0 (Falconer, *The geometry of fractal sets*, Theorem 3.14). By (a) there is none. So {x} is a component of the compact set K₁ = E∩B̄(x,ε/2), and there is a relatively open and closed A ⊂ K₁ with x ∈ A ⊂ B(x,ε/4). Then A is compact and E∖A = (K₁∖A)∪(E∖B(x,ε/2)) is closed; let 0 < ρ ≤ min(ε/8,dist(A,E∖A)). Tile the plane by regular hexagons of diameter < ρ, and let Q be the union of the closed hexagons that meet A. An edge in ∂Q belongs to one hexagon that meets A and to one that does not; so it does not meet A, and its distance from A is < ρ; so ∂Q∩E = ∅. Exactly three hexagons meet at every vertex, so ∂Q is a disjoint union of Jordan polygons. As x ∈ int Q, the outer boundary of the component of int Q that contains x is a polygon σ as required.
(c) Let a, b ∈ Ω. Cover the compact set E∩[a,b] by finitely many D_{σ_1},…,D_{σ_N} with σ_i as in (b), so small that a and b are not in their closures. For i = 1,…,N replace, if the present path from a to b meets the closure of D_{σ_i}, its part between the first and the last point in this closure by an arc of σ_i. The final path lies in ([a,b]∖∪D_{σ_i})∪∪σ_i ⊂ Ω. If C were constant on an open subset of Ω, it would be constant on Ω, hence almost everywhere, and πν = ∂̄C = 0.
(d) By (a) and (2.1) U∩E is a compact purely unrectifiable set of finite length. By David's theorem its analytic capacity is 0. By a theorem of Ahlfors this means that it is removable: for every open set that contains it, bounded analytic functions extend.
(e) Otherwise C agrees almost everywhere on D_σ with an analytic function by (d), and πν = ∂̄C = 0 on D_σ; but ν(D_σ) > 0. ∎

## 3. Second part of Theorem 6: exponential type

**Proposition 2.** *Let σ ⊂ Ω be a Jordan polygon with D_σ∩E ≠ ∅, and N(t) = ∮_σe^{tC}(tu dz−dz̄), Δ(t) = ∮_σe^{tC}dz. These are entire functions of exponential type, Δ ≢ 0, and tγ(t) = N(t)/Δ(t).*

*Proof.* C and u are bounded on σ, so N and Δ are entire of exponential type. By (2.4) and (2.5), for every m
 ∮_σ[uC^{m−1}/(m−1)! dz−Cᵐ/m! dz̄] = Σ_jγ_j∮_σC^{m−1−j}/(m−1−j)! dz.
So N(t) = tγ(t)Δ(t) as formal power series. The coefficient of t in Δ is ∮_σC dz = 2i∫_{D_σ}∂̄C = 2πiν(D_σ) ≠ 0. So Δ ≢ 0, the series γ converges near 0, and N/(tΔ) is its meromorphic extension. ∎

Let the extension of γ have no pole. By (2.6) ν is not of the form D𝓗¹⌞L, so by Lemma 1(b) there is σ as in Proposition 2, and γ = N/(tΔ) is entire. With the Nevanlinna characteristic, T(r,γ) ≤ T(r,N)+T(r,tΔ)+O(1) ≤ log⁺max_{|t|=r}|N|+log⁺max_{|t|=r}|tΔ|+O(1) = O(r) for r ≥ 1. For an entire function log⁺max_{|t|=r}|γ| ≤ 3T(2r,γ). So |γ(t)| ≤ e^{K(1+|t|)}. As γ(0) = 0, γ is not constant if it is not zero, and this is the first part. ∎

## 4. If γ = 0: an identity for the values of C

**Proposition 3.** *Suppose γ = 0. Let σ ⊂ Ω be a Jordan polygon, D = D_σ, c ∈ ℂ, M = max_σ|C−c| and H = {ζ: |ζ−c| ≤ M}. Let m and m₂ be the images of the measures 1_DdA and 1_D|u|²dA under C (finite measures on ℂ). Then*
 *∂_ζ∂_ζ̄m₂ = m in ℂ∖H, in the sense of distributions.*

*Proof.* Multiply (*) by e^{−tc}: it holds with γ = 0 also for C−c in place of C. So we may assume c = 0.

*(i) Closed forms.* By (2.4) with γ = 0 and by linearity ∂̄(uP'(C))+∂(P(C)) = 0 for every polynomial P. So the form η_P = P(C)dz̄−uP'(C)dz, whose coefficients are in L^q_loc for all q < ∞, is closed in the sense of distributions, and there is Φ_P ∈ W^{1,q}_loc(ℂ), q < ∞, with dΦ_P = η_P; Φ_P is smooth in Ω. For polynomials P, Q

(4.1) ∫_D[P(C)Q̄(C)−|u|²P'(C)Q̄'(C)]dA = (1/2i)∮_σΦ_P η̄_Q

(bars over Q, Q', η denote complex conjugates of the values). Indeed η_P∧η̄_Q = (PQ̄−|u|²P'Q̄')dz̄∧dz, and ∫_DdΦ∧dΨ̄ = ∮_σΦdΨ̄ for smooth Φ, Ψ; mollify Φ_P, Φ_Q, which converge in W^{1,2}(D) and in C¹ near σ.

*(ii) Exponentials.* Fix z₀ ∈ σ, and for z ∈ σ let σ(z) be the arc of σ from z₀ to z. As ∮_ση_P = 0 = ∮_ση̄_Q, we may replace Φ_P(z) in (4.1) by ∫_{σ(z)}η_P. Take P = ζʲ, Q = ζᵏ, multiply by sʲ(−τ)ᵏ/(j!k!) and add. By (2.3) there is c₁ > 0 such that for |s|+|τ| ≤ c₁ everything converges absolutely, and

(4.2) ∫_De^{sC−τC̄}(1+sτ|u|²)dA = B(s,τ) := (1/2i)∮_σ[∫_{σ(z)}e^{sC}(dz̄'−su dz')]e^{−τC̄(z)}(dz+τū(z)dz̄).

C and u are bounded on σ. So B is an entire function on ℂ², and |B(s,τ)| ≤ K(1+|s|)(1+|τ|)e^{M(|s|+|τ|)}.

*(iii) Fourier transform.* For ξ ∈ ℂ² let s = (ξ₂+iξ₁)/2, τ = (ξ₂−iξ₁)/2 and G(ξ) = B(s,τ). For ζ = x+iy we have sζ−τζ̄ = i(ξ₁x+ξ₂y) =: iξ·ζ, and sτ = (ξ₁²+ξ₂²)/4. Let T = m−∂_ζ∂_ζ̄m₂ = m−¼Δm₂, a tempered distribution. Its Fourier transform is
 T̂(ξ) = ⟨T,e^{iξ·ζ}⟩ = ∫_De^{iξ·C}(1+¼|ξ|²|u|²)dA, ξ ∈ ℝ².
By (2.3) T̂ is real-analytic on ℝ². By (4.2) it is equal to G near 0, so T̂ = G on ℝ². Hence |G(ξ)| ≤ K(1+|ξ|)² for ξ ∈ ℝ².

*(iv) Support of T.* Let ξ₀ ∈ ℝ², ω ∈ ℝ², |ω| = 1, a = 1+|ξ₀|, and g(w) = G(ξ₀+wω), w ∈ ℂ. This is an entire function of exponential type with |g(x)| ≤ 2K|x+ia|² for x ∈ ℝ. For w = iy we have |s|+|τ| ≤ |ξ₀|+|y|, so limsup_{y→∞}y⁻¹log|g(iy)| ≤ M. By the Phragmén–Lindelöf theorem for functions of exponential type in a half-plane (Boas, *Entire functions*, Theorem 6.2.4), applied to g(w)(w+ia)⁻² in Im w ≥ 0, |g(w)| ≤ 2K|w+ia|²e^{M Im w} there. As ω is arbitrary, |G(ξ₀+iη)| ≤ 2K(1+|ξ₀|+|η|)²e^{M|η|} for all ξ₀, η ∈ ℝ². By the Paley–Wiener–Schwartz theorem (Hörmander, *The analysis of linear partial differential operators I*, Theorem 7.3.1) T has its support in {|ζ| ≤ M} = H. ∎

## 5. If γ = 0: u is controlled by C'

**Lemma 4.** *Suppose γ = 0 and that ν is not of the form D𝓗¹⌞L. Let σ, D, c, M be as in Proposition 3, and b_σ = (π⁻¹∫_D|u|²dA)^{1/2}. Then |u(p)| ≤ b_σ|C'(p)| for all p ∈ D∖E with |C(p)−c| > M+1.*

*Proof.* In ℂ∖H the measure m₂ is a distribution with ∂∂̄m₂ = m ≥ 0. So it has a density f which is a subharmonic function, and f ≥ 0. If |ζ−c| > M+1, then B(ζ,1) ⊂ ℂ∖H and f(ζ) ≤ π⁻¹∫_{B(ζ,1)}f dA ≤ π⁻¹m₂(ℂ) = b_σ². Let p be as in the lemma, first with C'(p) ≠ 0, and let g be the inverse of C near p, defined on a disc around C(p) with values in D∖E. For small r and A = B(C(p),r)
 ∫_Af dA = ∫_{D∩C⁻¹(A)}|u|²dA ≥ ∫_{g(A)}|u|²dA = ∫_A|u∘g|²|g'|²dA.
Divide by πr² and let r → 0: |u(p)|²/|C'(p)|² ≤ b_σ². By Lemma 1(c) the zeros of C' in Ω are isolated, so the inequality follows for C'(p) = 0 by continuity (then u(p) = 0). ∎

## 6. First part of Theorem 6: γ ≠ 0

Suppose γ = 0. By (2.6) ν is not of the form D𝓗¹⌞L, and Lemmas 1 and 4 apply. Let h = u+z̄C' and ψ = h/C' on Ω. As ∂̄h = ∂̄u+C' = 0, h is analytic, and ψ is meromorphic by Lemma 1(c). We have

(6.1) ψ(z)−z̄ = u(z)/C'(z).

*Step 1: a second curve inside the first one.* Fix a Jordan polygon σ ⊂ Ω with D = D_σ, D∩E ≠ ∅ (Lemma 1(b)), and let c = 0, M = max_σ|C|. *Claim: there are M₃ < ∞ and Jordan polygons σ_j ⊂ D∖E, j ≥ 1, with D_{σ_j} ⊂ D, D_{σ_j}∩E ≠ ∅, and points c_j with |C−c_j| ≤ M₃ on σ_j and |c_j| → ∞.*
By Lemma 1(e) there are p_j ∈ D∖E with |C(p_j)| → ∞. Let x_j ∈ E be a point nearest to p_j and δ_j = |p_j−x_j|. As C is bounded on compact subsets of D̄∖E, δ_j → 0. The rescaled measures ν_j = ν_{x_j,δ_j} have a subsequence with a weak limit ν'. It is AD-regular with unbounded support E' ∋ 0 and has constant densities of all orders with the same γ, that is, γ = 0. By (2.6) it is not of the form D𝓗¹⌞L, so by Lemma 1(b) there is a Jordan polygon σ₀ ⊂ B(0,1)∖E' with 0 in its interior. Limits of points of supp ν_j belong to E' by the lower regularity. So for large j the distance of σ₀ from supp ν_j is at least some κ ∈ (0,1). Let p_j' = (p_j−x_j)/δ_j, |p_j'| = 1 = dist(p_j',supp ν_j). For z ∈ σ₀
 |C(x_j+δ_jz)−C(p_j)| = |∫[1/(z−w)−1/(p_j'−w)]dν_j(w)| ≤ K∫_{dist(w,σ₀∪{p_j'})≥κ}(1+|w|)⁻²dν_j(w) ≤ M₃.
Let σ_j = x_j+δ_jσ₀ and c_j = C(p_j). Then σ_j∩E = ∅, x_j ∈ D_{σ_j}, and σ_j ⊂ B(x_j,δ_j). For δ_j < dist(σ,E) the connected set B(x_j,δ_j)∪{p_j} does not meet σ, and it contains p_j ∈ D; so B(x_j,δ_j) ⊂ D. This proves the claim.

*Step 2: ψ is bounded near a part of E.* Fix j with |c_j| > M+M₃+2, and let σ' = σ_j, D' = D_{σ'}. Let p ∈ D'∖E. If |C(p)| > M+1, then Lemma 4 for σ gives |u(p)| ≤ b_σ|C'(p)|. If |C(p)| ≤ M+1, then |C(p)−c_j| > M₃+1, and Lemma 4 for σ' and c_j gives |u(p)| ≤ b_{σ'}|C'(p)| ≤ b_σ|C'(p)|, because D' ⊂ D. So |u| ≤ b_σ|C'| on all of D'∖E, and by (6.1) |ψ(z)−z̄| ≤ b_σ off the zeros of C'. So ψ has no poles in D'∖E and is bounded there. By Lemma 1(d) ψ extends to an analytic function on D'.

*Step 3: ψ(x) = x̄ for x ∈ E∩D'.* Let σ'_k ⊂ B(x,1/k)∖E be Jordan polygons around x (Lemma 1(b)), k so large that B(x,1/k) ⊂ D'. By Lemma 1(e) there is p_k ∈ D_{σ'_k}∖E with |C(p_k)| > max_{σ'_k}|C|+1. By Lemma 4 for σ'_k, c = 0, and by (6.1) (and continuity, if C'(p_k) = 0), |ψ(p_k)−p̄_k| ≤ b_{σ'_k} ≤ (π⁻¹∫_{B(x,1/k)}|u|²dA)^{1/2} → 0. As p_k → x, ψ(x) = x̄.

*Step 4: conclusion.* So E∩D' ⊂ Z = {z ∈ D': f(z) = 0} with f = ψ−z̄, and ∂̄f = −1 on D'. If the differentials of Re f and Im f both vanished at a point, then ∂̄f = 0 there. So near each of its points Z is contained in a smooth arc, and Z is covered by countably many rectifiable curves. But 𝓗¹(E∩D') > 0, because ν(D') > 0. So 𝓗¹(E∩Γ) > 0 for one of these curves, which contradicts Lemma 1(a). Hence γ ≠ 0. ∎

## 7. Remarks

1. *Where the hypotheses enter.* For the area measure of the unit disc (γ = 0) one has C = π/z, u = π(|z|²−1)/z³ off the disc, and ψ = 1/z. Proposition 3 and Lemma 4 hold in this example, and ψ(z) = z̄ on the unit circle. The proof stops at Lemma 1(e): C is bounded, because the support has positive analytic capacity. AD-regularity is used for |E| = 0 and the exponential integrability (2.3), for the finite length of E∩B(0,R) (David's theorem), and for the weak limits in Step 1.
2. The proof uses only u ∈ L^q_loc. It does not use that u is bounded or that T_K is bounded on L²(ν).
3. *Theorem 3 and Theorem 6 together:* in Theorem 3 one can add that γ is a non-constant entire function of exponential type.
4. *Rotations (my own consequence; I do not know whether it is related to Corollary 7).* The numbers λ and γ_m are determined by ν: if (*) holds for (λ,γ) and for (λ',γ'), then t(λ'−λ−γ(t)+γ'(t))∂̄(e^{tC}) = 0. The first coefficient of ∂̄(e^{tC}) is πν ≠ 0, so λ'−λ = γ(t)−γ'(t), and both sides are 0, because γ(0) = γ'(0) = 0. Let |a| = 1, and let νᵃ be the image of ν under z ↦ az. Since K(az) = ā³K(z), C and u become āC(āz), ā³u_ν(āz) up to constants, and (*) shows that νᵃ has constant densities of all orders with γᵃ(t) = ā³γ(āt); (2.6) is an example. So if some ν' and its rotation ν'ᵃ are both weak limits of rescaled measures ν_{x,r}, then γ(t) = ā³γ(āt), that is, a^{m+3} = 1 whenever γ_m ≠ 0. By Theorem 6 there is such an m. So a is a root of unity, and its order divides m+3 for all m with γ_m ≠ 0.
5. *Where the argument stops for γ ≠ 0.* For general γ the closed forms are e^{sC}(dz̄−s(u−γ(s))dz), and (4.2) holds with sτ|u|² replaced by sτ(u−γ(s))·conj(u−γ(−τ̄)). For real ξ the left side then need not be bounded by a polynomial. If γ is a polynomial, it is, but the positivity that Lemma 4 uses is lost. So this proof gives no more than γ ≠ 0.

## 8. Numerical test (evidence only)

`code_blind_A2/disc_identity.py`, output `disc_identity.txt`: for the disc and two circles σ (one with centre 0.4+0.3i) the periods ∮_σe^{tC}(tu dz−dz̄) vanish up to 10⁻¹³, both sides of (4.2) agree to 8 digits for four pairs (s,τ), the identity ∫_D(R−|u|²∂∂̄R)(C)dA = 0 holds to 6 digits for ten bumps R supported off H (for one of them both terms are 0), and |u/C'| ≤ b_σ at the points off the disc with C ∉ H.

## 9. Sources and literature (searched after the proofs were written, 11:52–11:55)

*Quoted theorems, checked in the source or in a verbatim quotation.* G. David, *Unrectifiable 1-sets have vanishing analytic capacity*, Rev. Mat. Iberoamericana 14 (1998), 369–479, Theorem 1.1: a compact set E ⊂ ℂ with 𝓗¹(E) < ∞ that is totally unrectifiable (𝓗¹(E∩G) = 0 for all rectifiable curves G) has vanishing analytic capacity; the introduction quotes Ahlfors' theorem in the form used in Lemma 1(d). K. J. Falconer, *The geometry of fractal sets*, Theorem 3.14. R. P. Boas, *Entire functions*, Theorem 6.2.4. L. Hörmander, *The analysis of linear partial differential operators I*, Theorem 7.3.1.
*Related work.* The kernel z̄/z² and the disc as a reflectionless measure for it: B. Jaye, F. Nazarov, *Three revolutions in the kernel are worse than one*, IMRN 2018 (arXiv:1307.3678), Section 3; they ask for an AD-regular example. Huovinen's theorem on principal values for this kernel is quoted there. I found nothing on the densities in (*), on γ, or on an argument like the one in Sections 4–6 (four web searches, three of them mainly to check the quoted theorems, and six queries on arXiv after a first run with a wrong syntax). None of the pages that I opened comes from this repository.
**Literature verdict:** Theorem 6 is new as far as I can tell. The search was short.
