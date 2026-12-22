Curated by Paata Ivanisvili

# Blind reconstruction F — variance of volume order for stationary Gaussian fields with a non-singular spectral measure

Level 1 (statements only). Tuesday 22 December 2026, Pacific time.

## 0. Reading record and verdicts

Read: the rules file for blind reconstructions (outside the repository); `targets/nodal-variance-lower/blind_statements_F.md` and `blind_statements_G.md` (02:03 PT); my own reports B, C, D of the same folder, quoted as [B], [C], [D]. Nothing else in the folder was opened. The literature search (Section 8) was made after the proofs were written down.

| Claim | Verdict | What is proved here |
|---|---|---|
| Theorem H | **VALID** | complete proof, for d ≥ 2, ball and cube, every ℓ, level and excursion components |
| Corollary H1 | **VALID** | immediate from Theorem H |

No hypothesis has to be changed.

**Route.** Write F = h+αg with independent stationary fields h, g, where α is a small constant and g has the spectral density 1_E/|E| for a bounded set E on which the density of μ is bounded below. The covariance of g is in L², which is all that is used of E; so E may be a set without interior points. Fix h. Let J be the set of the local maxima p of h with height in [ℓ−α,ℓ−α/2] and a normalized shape near p. When g is added, such a maximum passes the level with a probability between two constants, and then N_⋆ grows by exactly 1. We change the law of g by a map 1+εB on the underlying white noise, with ε ~ |J|^{−1/2} and a positive operator B of rank |J|, ‖B‖ ≤ 1, that depends on h. This costs a bounded χ²-distance ([D], Lemma 3). It increases the variances of the numbers g(p), p ∈ J, and therefore the mean of the number of the passages at J by at least cε|J| = c|J|^{1/2}. The operator B is chosen as D^{−1}CD^{−1}, where C is the sum of the projections onto the directions of J and D = 1+C+λA contains, with a large weight λ, the directions in which all other critical points of h feel g. This makes the effect on all other critical points smaller than the effect on J, although these effects are not local and nothing is known about their signs. The result is Var(N_⋆ | h) ≥ c|J|, and |J| ~ αR^d.

No logarithm is lost, no bound for the maximum of g is used, and no decay of the correlations of F is needed. The argument is stated in Section 3 for a fixed function h, because it is used again in report G.

## 1. Conventions

D(x,r) is the open ball. For the ball D_R the *facet* is Σ = ∂D_R; for the cube the facets are the 2d open (d−1)-dimensional faces, and Σ denotes their union. N(f) is N_LS or N_ES for the function f and the level ℓ. ϕ is the density of N(0,1). ‖·‖ is the operator norm, ‖·‖_{HS} the Hilbert–Schmidt norm.

The Kac–Rice formula (with marks) and Bulinskaya's lemma are used as in [D], Section 1.

## 2. Crossings

Let f_u, 0 ≤ u ≤ 1, be functions on a neighbourhood of D̄_R such that (x,u) ↦ (f_u(x),∇f_u(x)) is C¹ and ∇²f_u(x) is continuous. Let
𝒞 = {(x,u) : x ∈ D̄_R, f_u(x) = ℓ, ∇f_u(x) = 0}, 𝒯 = {(x,u) : x ∈ Σ, f_u(x) = ℓ, ∇_Σf_u(x) = 0},
where ∇_Σ is the gradient along Σ.

**Lemma 1.** Suppose that 𝒞 and 𝒯 are finite and contain no points with u ∈ {0,1}, that 𝒞 contains no point with x ∈ ∂D_R, and that det ∇²f_u(x) ≠ 0 on 𝒞. Then N(f_1)−N(f_0) is a sum of numbers Δ_e, one for each e ∈ 𝒞∪𝒯, with |Δ_e| ≤ 1. If e = (x,u) ∈ 𝒞, x is a local maximum of f_u and ∂_uf_u(x) ≠ 0, then Δ_e = sign ∂_uf_u(x).

*Proof.* *Between the events.* Let u₁ be a time without a point of 𝒞∪𝒯. Then ℓ is a regular value of f_{u₁} near D̄_R, and for u near u₁ the set {f_u = ℓ} near D̄_R is the image of {f_{u₁} = ℓ} under a diffeomorphism close to the identity; the same holds for {f_u ≥ ℓ}. A component that is contained in the open set D_R at the time u₁ remains so for u near u₁. Suppose that there are times u_n → u₁ with components contained in D_R which do not come from such components. Since only finitely many components of {f_{u₁} = ℓ} (or {f_{u₁} ≥ ℓ}) meet a compact neighbourhood of D̄_R, there is a component Q at the time u₁ that is contained in D̄_R but not in D_R. Let z ∈ Q∩∂D_R. Then f_{u₁}(z) = ℓ. In the case LS both t and −t belong to the tangent cone of D̄_R at z for every t in the tangent hyperplane T of {f_{u₁} = ℓ} at z; in the case ES the half space {t : t·∇f_{u₁}(z) ≥ 0} is contained in this cone. For the ball the cone is a half space, so T is the tangent space of ∂D_R. For the cube the cone at a point of an open face of dimension k is ℝ^k×[0,∞)^{d−k} up to an isometry. It contains a hyperplane only if k = d−1, and then T is parallel to the facet. In both cases (z,u₁) ∈ 𝒯, a contradiction. So N(f_u) is constant near u₁.
*At an event.* Let e = (z,u₁) and suppose first that it is the only event at the time u₁. Let V be a small ball around z. The components that do not meet V do not change their status near u₁. If e ∈ 𝒯, then ∇f_{u₁}(z) ≠ 0, so {f_u = ℓ}∩V and {f_u ≥ ℓ}∩V are connected for u near u₁, and only one component can change its status. So |Δ_e| ≤ 1. Let e ∈ 𝒞, let k be the number of the positive eigenvalues of ∇²f_{u₁}(z). By the Morse lemma with parameters, for u ≠ u₁ near u₁ the set {f_u = ℓ}∩V is one of the two manifolds S^{k−1}×B^{d−k}, B^k×S^{d−k−1} with the same boundary S^{k−1}×S^{d−k−1} (S^{−1} = ∅), and it changes from one to the other or not at all when u passes u₁. If k ∈ {0,d}, one of them is empty and the other one a small sphere. If 2 ≤ k ≤ d−2, both and the common boundary are connected. If d ≥ 3 and k ∈ {1,d−1}, one of them consists of two balls and the other one is a tube that joins the two components of the boundary. If d = 2, k = 1, we have two arcs with the same four endpoints in both cases. In each case the number of the components contained in D_R changes by at most 1: two contained components are joined to one, or a contained component is joined to one that is not contained, or conversely, or a small sphere appears or disappears, or the number does not change. (For d = 2 see [B], Lemma 2(iv).) For {f_u ≥ ℓ} the passage in the direction of increasing f attaches a handle; this creates a component, or joins two components, or does not change the number of components. If z is a local maximum, then {f_u = ℓ}∩V and {f_u ≥ ℓ}∩V are empty if the critical value is smaller than ℓ, and a small sphere or ball if it is larger. The derivative of the critical value in u is ∂_uf_u at the critical point. This gives the last statement. If there are several events at the same time, we take disjoint balls V and change the local pictures one after the other. ∎

## 3. The variance for a fixed function h

**Setting.** 𝕏 is D_R ⊂ ℝ^d with the facets Σ (or a closed surface, d = 2, Σ = ∅; then derivatives are covariant and balls are geodesic; this is used in report G). 𝖧 is a real separable Hilbert space with the white noise ζ, x ↦ v_x ∈ 𝖧 is a C³ map on a neighbourhood of the closure of 𝕏 with |v_x| = 1 and |∂^jv_x| ≤ C₀ for j ≤ 3. Let g(x) = ζ(v_x), so 𝔼g(x)g(y) = ⟨v_x,v_y⟩ =: G(x,y). We assume
(G1) Cov(g(x),∇g(x)) ≥ c₀I for all x, with c₀ > 0;
(G2) for every x and every symmetric matrix M₀ almost surely det(M₀+∇²g(x)) ≠ 0, conditionally on g(x) and ∇g(x).
Let h be a fixed C³ function near the closure of 𝕏, ℓ ∈ ℝ, 0 < α ≤ 1, f = h+αg. Let c₁ > 0 be a small constant and
(3.1) φ(x) = α^{−(d+1)}(1+‖∇²h(x)‖)^d exp(−c₁(|h(x)−ℓ|²+|∇h(x)|²)/α²), x ∈ 𝕏,
 φ_Σ(x) = α^{−d}(1+‖∇²h(x)‖+|∇h(x)|)^{d−1} exp(−c₁(|h(x)−ℓ|²+|∇_Σh(x)|²)/α²), x ∈ Σ.
Let J ⊂ 𝕏 be a finite nonempty set, τ ∈ {1,−1}, 0 < r₁ ≤ ϱ₀, δ₂ > 0, C₂ ≥ 1, with the following properties for every p ∈ J.
(J1) D(p,2r₁) ⊂ 𝕏, and the balls D(p,r₁), p ∈ J, are disjoint; ∇h(p) = 0; θ_p := (ℓ−h(p))/α satisfies τθ_p ∈ [½,1]; on D(p,2r₁) we have |∇²h|, |∇³h| ≤ C₂, |det∇²h| ≥ 1/C₂, and ∇h is injective on D(p,2r₁).
(J2) If f_u, 0 ≤ u ≤ 1, is a path as in Section 2 with |f_u−h|_{C²(D(p,ϱ₀))} ≤ δ₂ for all u, then every e = (x,u) ∈ 𝒞 with x ∈ D(p,r₁) and ∂_uf_u(x) ≠ 0 has Δ_e = τ sign ∂_uf_u(x).
Let U = 𝕏∖⋃_{p∈J}D(p,r₁), let λ ≥ 1, and
(3.2) e_p = Σ_{p'∈J∖{p}}G(p,p')²+λα∫_Uφ(x)G(x,p)²dx.

**Proposition 2.** There are constants C₃ and c₁ that depend only on d, C₀, c₀, C₂, r₁, ϱ₀, δ₂ (not on α, λ, h, 𝕏, J) such that, if Σ_{p∈J}e_p ≤ |J|,
6(Var N(h+αg))^{1/2} ≥ |J|^{1/2}(1/200−C₃(α+|J|^{−1/2})) − C₃(α∫_𝕏φ dx/λ)^{1/2} − C₃|J|^{−1/2}α∫_Σφ_Σ dσ.
(Here h is fixed and the variance refers to g.)

*Proof.* *Step 1 (the operator B).* For a, b ∈ 𝖧 let (a⊗b)c = ⟨c,b⟩a. Let
𝖢 = Σ_{p∈J}v_p⊗v_p, 𝖠 = α∫_Uφ(x)v_x⊗v_xdx, 𝖣 = 1+𝖢+λ𝖠, B = 𝖣^{−1}𝖢𝖣^{−1}.
These are positive operators; 𝖢 and 𝖠 have finite trace, tr 𝖢 = |J|. We claim
(3.3) 0 ≤ B ≤ 1, ‖B‖²_{HS} ≤ |J|, α∫_Uφ(x)|Bv_x|²dx ≤ |J|/λ, Σ_{p∈J}⟨Bv_p,v_p⟩ ≥ |J|/32.
Since 𝖢 ≤ 𝖣, B ≤ 𝖣^{−1}𝖣𝖣^{−1} = 𝖣^{−1} ≤ 1. So B² ≤ B and ‖B‖²_{HS} = tr B² ≤ tr B = tr(𝖢^{1/2}𝖣^{−2}𝖢^{1/2}) ≤ tr 𝖢. Since λ𝖠 ≤ 𝖣,
α∫_Uφ|Bv_x|²dx = tr(B𝖠B) = tr(𝖠^{1/2}B²𝖠^{1/2}) ≤ tr(𝖠B) = tr(𝖢^{1/2}𝖣^{−1}𝖠𝖣^{−1}𝖢^{1/2}) ≤ λ^{−1}tr(𝖢^{1/2}𝖣^{−1}𝖢^{1/2}) ≤ |J|/λ.
Finally B = Σ_{p'∈J}w_{p'}⊗w_{p'} with w_{p'} = 𝖣^{−1}v_{p'}. So ⟨Bv_p,v_p⟩ ≥ ⟨𝖣^{−1}v_p,v_p⟩² ≥ ⟨𝖣v_p,v_p⟩^{−2} by the Cauchy–Schwarz inequality for ⟨𝖣^{1/2}v_p,𝖣^{−1/2}v_p⟩ = 1, and ⟨𝖣v_p,v_p⟩ = 1+Σ_{p'∈J}G(p,p')²+λα∫_UφG(x,p)²dx = 2+e_p. As Σe_p ≤ |J|, at least half of the points p ∈ J have e_p ≤ 2 and ⟨Bv_p,v_p⟩ ≥ 1/16.
*Step 2 (change of measure).* Let ε = |J|^{−1/2}/6, T = 1+εB, g_1(x) = ζ(Tv_x). Then TT\* = 1+S with S = 2εB+ε²B², ‖S‖_{HS} ≤ 3ε|J|^{1/2} = ½. By [D], Lemma 3, and exp(¼)−1 ≤ 1,
(3.4) (Var N(h+αg))^{1/2} ≥ 𝔼N(h+αg_1)−𝔼N(h+αg).
*Step 3 (a path).* Let g_u(x) = ζ((1+uεB)v_x)+ϰ(sin(πu)g'(x)+sin(2πu)g''(x)), where g', g'' are copies of g, independent of each other and of ζ, and 0 < ϰ ≤ ε. Let f_u = h+αg_u. This is a path from h+αg to h+αg_1, and ∂_uf_u = α(εη+ϰη'_u) with η(x) = ζ(Bv_x), η'_u = π cos(πu)g'+2π cos(2πu)g''. As in the proof of [D], Lemma 2 (with a maximal linearly independent set of components of the jet of g at x that contains g and ∇g in place of the full jet), ∂_uf_u(x) is nondegenerate given f_u(x), ∇f_u(x), ∇²f_u(x). With (G1) and (G2) this shows that the zeros of (f_u−ℓ,∇f_u) in 𝕏×[0,1] are almost surely nondegenerate and that all hypotheses of Lemma 1 hold almost surely; for 𝒯 one argues in the same way. So
𝔼N(h+αg_1)−𝔼N(h+αg) = 𝔼Σ_{e∈𝒞∪𝒯}Δ_e.
Let Y_u(x) = (g_u(x),∇g_u(x)), a(x) = (ℓ−h(x))/α, b(x) = −∇h(x)/α. The condition f_u(x) = ℓ, ∇f_u(x) = 0 means Y_u(x) = (a(x),b(x)). As 0 ≤ B ≤ 1, the covariance matrix of Y_u(x) is between c₀I and C·I, its density satisfies p_{Y_u(x)}(a,b) ≤ C e^{−c(|a|²+|b|²)}, and the covariances of η(x), ∇²g_u(x), Y_u(x) are bounded; Var η(x) = |Bv_x|² ≤ 1.
*Step 4 (all crossings outside J).* By the Kac–Rice formula and the Cauchy–Schwarz inequality
𝔼#{(x,u) ∈ 𝒞 : x ∈ U} = ∫_U∫_0^1𝔼[|∂_uf_u(x)||det∇²f_u(x)| | Y_u(x) = (a(x),b(x))] α^{−(d+1)}p_{Y_u(x)}(a(x),b(x))du dx ≤ C₃α∫_Uφ(x)(ε|Bv_x|+Cϰ)dx.
Indeed, given Y_u(x) = (a,b), the second moment of ∂_uf_u(x) is at most Cα²(ε|Bv_x|+Cϰ)²(1+|a|+|b|)², that of det∇²f_u(x) is at most C(1+‖∇²h(x)‖)^{2d}(1+|a|+|b|)^{2d}, and the powers of |a|, |b| are absorbed by the exponential function if c₁ is small. By (3.3)
α∫_Uφ|Bv_x|dx ≤ (α∫_𝕏φ)^{1/2}(α∫_Uφ|Bv_x|²)^{1/2} ≤ (α∫_𝕏φ)^{1/2}(|J|/λ)^{1/2}.
In the same way, with |Bv_x| ≤ 1, 𝔼#𝒯 ≤ C₃α(ε+Cϰ)∫_Σφ_Σdσ.
*Step 5 (crossings near J).* Let p ∈ J and let 𝒢_p be the event that |g_u|_{C²(D(p,ϱ₀))} ≤ δ₂α^{−1/2} for all u. On 𝒢_p we have |f_u−h|_{C²(D(p,ϱ₀))} ≤ δ₂. By (J2) and Lemma 1 the sum of Δ_e over the e = (x,u) ∈ 𝒞 with x ∈ D(p,r₁) is at least
τΣ_e sign(∂_uf_u(x))1_{𝒢_p} − #{e ∈ 𝒞 : x ∈ D(p,r₁)}1_{𝒢_p^c}.
*Claim: the mean of this is at least ε(τθ_pϕ(θ_p)⟨Bv_p,v_p⟩−C₃(α+ε))−C(α)ϰ.*
By the Kac–Rice formula with marks
(3.5) 𝔼Σ_e sign(∂_uf_u(x))1_{𝒢_p} = ∫_0^1∫_{D(p,r₁)}𝔼[∂_uf_u(x)|det∇²f_u(x)|1_{𝒢_p} | Y_u(x) = (a(x),b(x))]α^{−(d+1)}p_{Y_u(x)}(a(x),b(x))dx du.
The map x ↦ b(x) is injective on D(p,2r₁) with the Jacobian determinant α^{−d}|det∇²h(x)|, which is between c α^{−d} and Cα^{−d}. The terms with ϰ contribute at most C(α)ϰ. For the rest we make three changes.
(i) We omit 1_{𝒢_p}. Given Y_u(x) = (a,b), x ∈ D(p,r₁), the probability of 𝒢_p^c is at most C exp(−c(δ₂α^{−1/2}−C|a|−C|b|)²₊) (Fernique; note |B(∂^jv_x−∂^jv_y)| ≤ |∂^jv_x−∂^jv_y|). So the change is at most
Cαεα^{−(d+1)}∫_{D(p,r₁)}e^{−c/α}e^{−c|b(x)|²}dx ≤ Cεe^{−c/α} ≤ Cεα.
The same estimate holds for the mean of #{e : x ∈ D(p,r₁)}1_{𝒢_p^c}.
(ii) We replace det∇²f_u(x) by det∇²h(x). As |∇²h| ≤ C₂ on D(p,2r₁), the conditional second moment of the difference is at most Cα²(1+|a|+|b|)^{2d}. The change is at most Cεα.
(iii) Now (3.5) has become
αε∫_0^1∫_{D(p,r₁)}Θ_u(x;a(x),b(x))|det∇²h(x)|α^{−(d+1)}dx du = ε∫_0^1∫_{b(D(p,r₁))}Θ_u(x_b;a(x_b),b)db du,
Θ_u(x;a,b) = 𝔼[η(x)|Y_u(x) = (a,b)]p_{Y_u(x)}(a,b) (for ϰ = 0; the difference is O(C(α)ϰ)),
where x_b is the point of D(p,r₁) with b(x_b) = b. We have |x_b−p| ≤ Cα|b| and |a(x_b)−θ_p| ≤ Cα|b|², because ∇h(p) = 0. The function Θ_u is Lipschitz in x and a, with a factor e^{−c|b|²}, because v_x and its first two derivatives are bounded and ‖B‖ ≤ 1. The set b(D(p,r₁)) contains {|b| ≤ c/α}. So we may replace Θ_u(x_b;a(x_b),b) by Θ_u(p;θ_p,b) and integrate over b ∈ ℝ^d, with an error at most Cεα. But
∫_{ℝ^d}Θ_u(p;θ_p,b)db = 𝔼[η(p)|g_u(p) = θ_p]p_{g_u(p)}(θ_p).
The variables η(p) = ζ(Bv_p) and g_u(p) = ζ((1+uεB)v_p) have the covariance ⟨Bv_p,v_p⟩+uε|Bv_p|², and Var g_u(p) = 1+O(ε). So the last expression is θ_pϕ(θ_p)⟨Bv_p,v_p⟩+O(ε). This proves the claim.
*Step 6 (conclusion).* τθ_pϕ(θ_p) ≥ ½ϕ(½) ≥ 0.17 for τθ_p ∈ [½,1]. By (3.3) the sum over p ∈ J of the lower bounds in Step 5 is at least ε|J|(0.17/32−C₃(α+ε))−C(α)|J|ϰ, and 0.17/32 ≥ 1/200. With Step 4, letting ϰ → 0,
𝔼N(h+αg_1)−𝔼N(h+αg) ≥ ε[|J|(1/200−C₃(α+ε))−C₃(α∫_𝕏φ)^{1/2}(|J|/λ)^{1/2}−C₃α∫_Σφ_Σ].
Insert ε = |J|^{−1/2}/6 and use (3.4). ∎

## 4. The decomposition in Theorem H

Let μ = ρdξ+μ_s with ρ ≥ 0, ρ not almost everywhere 0, and μ_s singular. The field F has C³ paths, so the derivatives of order at most 3 are Gaussian variables with finite variances, and ∫|ξ|⁶dμ < ∞. Choose c₀' > 0, M₀ < ∞ such that
E = {ξ : ρ(ξ) ≥ c₀', |ξ| ≤ M₀}
has positive Lebesgue measure; E is symmetric. *Nothing else is assumed on E; it may have no interior point.* Let ρ_g = 1_E/|E|. For 0 < α ≤ α₀ := min(1,(c₀'|E|/2)^{1/2}) we have α²ρ_g ≤ ½ρ. Let g and h be independent centred stationary fields with the spectral measures ρ_gdξ and μ−α²ρ_gdξ. Then h+αg has the law of F. Since g is real analytic, h has C³ paths.

**The field g.** Let 𝖧 be the real space of all b ∈ L²(ρ_gdξ;ℂ) with b(−ξ) = conj b(ξ), v_x(ξ) = e^{−iξ·x}. Then |v_x| = 1, |∂^jv_x| ≤ C, G(x,y) = K_g(x−y) = ∫ρ_gcos(ξ·(x−y))dξ, and by Plancherel's theorem
(4.1) ∫_{ℝ^d}K_g(x)²dx = (2π)^d∫ρ_g² = (2π)^d/|E| =: Q < ∞.
The jet (g,∇g,∇²g)(x) is nondegenerate: a linear combination has the variance ∫|P|²ρ_gdξ with a polynomial P, and a nonzero polynomial vanishes only on a null set. By stationarity its covariance matrix does not depend on x. So (G1) and (G2) hold (the determinant is a nonzero polynomial of a nondegenerate Gaussian matrix).

**The field h.** All constants below are uniform in α ∈ (0,α₀].
(h1) The jet (h,∇h,∇²h)(x) has a covariance matrix between c·I and C·I. The lower bound holds because the spectral measure of h is at least ½ρdξ; the upper bound because it is at most μ. For every ball D(x,1) the norm |h|_{C³(D(x,1))} has Gaussian tails ℙ(· > t) ≤ Ce^{−ct²}: this holds for F and for g by Fernique's theorem, and h = F−αg.
(h2) *For every r > 0 there is c(r) > 0 such that the covariance matrix of (h(x),∇h(x),h(y),∇h(y)) is at least c(r)I for all x, y ∈ ℝ^d with |x−y| ≥ r.* It is at least one half of the matrix V(x−y) of the quadratic form
(a₁,b₁,a₂,b₂) ↦ ∫ρ(ξ)|(a₁+ib₁·ξ)+(a₂+ib₂·ξ)e^{iξ·(y−x)}|²dξ.
If this vanishes for y ≠ x, then the analytic function in the modulus vanishes on a set of positive measure, hence everywhere, and so a₁ = a₂ = 0, b₁ = b₂ = 0. The matrix depends continuously on y−x. As |y−x| → ∞ the mixed terms tend to 0 by the Riemann–Lebesgue lemma, and the limit is the positive definite matrix with two equal diagonal blocks. So the smallest eigenvalue has a positive lower bound on {|y−x| ≥ r}. (The singular part μ_s may have atoms; then h does not decorrelate. This is not needed.)
(h3) Consequently, for |x−y| ≥ r the vector (h(x),∇h(x),h(y),∇h(y)) has a density bounded by C(r), and the conditional moments of ∇²h(x), ∇²h(y), given that this vector has the value z, are at most C(r,k)(1+|z|)^k.

## 5. The maxima close to the level

*Local shape.* Given h(p) = s, ∇h(p) = 0 with |s−ℓ| ≤ 1, the matrix ∇²h(p) is a nondegenerate Gaussian matrix whose mean and covariance are bounded and whose covariance is bounded from below. So −3I ≤ ∇²h(p) ≤ −2I with a probability at least c. The norm |h|_{C³(D(p,1))} has Gaussian tails also under this conditional law. So there are C₂ < ∞ and c > 0 (independent of α, s) such that
𝓜_p = {−3I ≤ ∇²h(p) ≤ −2I, |h|_{C³(D(p,1))} ≤ C₂}
has conditional probability at least c. Let r₁ ∈ (0,¼) be so small that C r₁C₂ ≤ 1; then −4I ≤ ∇²h ≤ −I on D(p,2r₁) if 𝓜_p holds.
Let J be the set of all critical points p of h with D(p,1) ⊂ D_R, (ℓ−h(p))/α ∈ [½,1] and 𝓜_p.

*(J1)* holds with τ = 1 and a larger C₂: on D(p,2r₁) the function h is strictly concave, so ∇h is injective there and p is the only critical point. So two different points of J have a distance at least 2r₁, and the balls D(p,r₁) are disjoint.
*(J2)* holds with ϱ₀ = 2r₁ and δ₂ = min(½,r₁/2): if |f_u−h|_{C²(D(p,2r₁))} ≤ δ₂, then ∇²f_u ≤ −½I on D(p,2r₁). So every critical point of f_u in this ball is a nondegenerate local maximum, and Lemma 1 gives Δ_e = sign ∂_uf_u(x).

**Lemma 3.** There are constants c₃, c₄ > 0 and C₄ (depending on μ, d, ℓ, D, E, not on α, λ, R) such that for α ≤ α₀, λ ≥ 1:
(a) 𝔼|J| ≥ 2c₃αR^d and ℙ(|J| ≥ c₃αR^d) ≥ 4c₄ for R ≥ R₀(α);
(b) 𝔼 α∫_{D_R}φ dx ≤ C₄αR^d, 𝔼 α∫_Σφ_Σdσ ≤ C₄αR^{d−1};
(c) 𝔼Σ_{p∈J}e_p ≤ C₄(1+λ)α²QR^d, with e_p from (3.2).

*Proof.* (a) By the Kac–Rice formula with marks the density of J in {p : D(p,1) ⊂ D_R} is
∫_{ℓ−α}^{ℓ−α/2}𝔼[|det∇²h(p)|1_{𝓜_p} | h(p) = s, ∇h(p) = 0]p_{(h,∇h)(p)}(s,0)ds ≥ cα.
Two different points of J have a distance at least 2r₁. By the Kac–Rice formula for pairs and (h3) the density of the pairs in J×J is at most Cα². So 𝔼|J|² ≤ CαR^d+Cα²R^{2d} ≤ C(αR^d)² for R ≥ R₀(α), and (a) follows from the Paley–Zygmund inequality.
(b) By (h1) the density of (h(x),∇h(x)) is bounded and 𝔼[(1+‖∇²h(x)‖)^d | h(x) = s, ∇h(x) = t] ≤ C(1+|s|+|t|)^d. So
𝔼φ(x) ≤ Cα^{−(d+1)}∫∫(1+|s|+|t|)^d e^{−c₁(|s−ℓ|²+|t|²)/α²}ds dt ≤ C(ℓ).
In the same way 𝔼φ_Σ(x) ≤ C(ℓ), with d in place of d+1 variables.
(c) By the Kac–Rice formula for pairs
𝔼Σ_{p≠p'∈J}K_g(p−p')² ≤ Cα²∫_{D_R}∫_{ℝ^d}K_g(p−x)²dx dp ≤ Cα²QR^d.
For the second part of e_p note that |x−p| ≥ r₁ for x ∈ U, p ∈ J. By the Kac–Rice formula with marks
𝔼Σ_{p∈J}α∫_Uφ(x)K_g(x−p)²dx ≤ α∫∫_{|x−p|≥r₁}K_g(x−p)²∫_{ℓ−α}^{ℓ−α/2}𝔼[|det∇²h(p)|φ(x) | h(p) = s, ∇h(p) = 0]p_{(h,∇h)(p)}(s,0)ds dx dp.
By (h3) the conditional density of (h(x),∇h(x)), given (h(p),∇h(p)) = (s,0), is bounded, and the conditional mean of |det∇²h(p)|(1+‖∇²h(x)‖)^d, given both vectors, is at most C(1+|h(x)|+|∇h(x)|)^{2d}. So, as in (b), the inner conditional mean is at most C, and the whole expression is at most Cα·α·QR^d. ∎

## 6. Proof of Theorem H and Corollary H1

If Var N(F) = ∞ there is nothing to prove. Let R be large, and let 𝓗 be the event (for h) that
|J| ≥ c₃αR^d, α∫_{D_R}φ ≤ C₅αR^d, α∫_Σφ_Σ ≤ C₅αR^{d−1}, Σ_{p∈J}e_p ≤ |J|.
Let C₅ = C₄/c₄. By Lemma 3 and Markov's inequality ℙ(𝓗) ≥ 4c₄−c₄−c₄−C₄(1+λ)αQ/c₃. Choose first λ, then α, such that (C₃ is the constant of Proposition 2)
C₃(C₅/(c₃λ))^{1/2} ≤ 1/800, C₃α ≤ 1/800, C₄(1+λ)αQ/c₃ ≤ c₄, α ≤ α₀.
These choices do not depend on R. Then ℙ(𝓗) ≥ c₄. On 𝓗 Proposition 2 gives for all large R
6(Var(N(F) | h))^{1/2} ≥ |J|^{1/2}(1/200−1/800−C₃|J|^{−1/2}−1/800)−C₃|J|^{−1/2}C₅αR^{d−1} ≥ |J|^{1/2}/800,
because |J|^{−1/2} → 0 and |J|^{−1/2}αR^{d−1} ≤ |J|^{1/2}/(c₃R). Hence
Var N(F) ≥ 𝔼Var(N(F) | h) ≥ c₄·c·c₃αR^d for R ≥ R₀,
with c > 0. This holds for N_LS and N_ES, for the ball and for the cube, and for every ℓ. ∎

**Corollary H1.** If the limit σ² exists, then σ² ≥ c > 0 by Theorem H. If K ∈ L¹, then μ has the bounded continuous density (2π)^{−d}∫K(x)cos(ξ·x)dx, so μ is absolutely continuous and the hypothesis of Theorem H holds automatically (F ≠ 0). ∎

## 7. Remarks

**Sets E without interior points.** E enters through (4.1), through the nondegeneracy of the jets of g (positive measure is enough) and through (h2). In particular no function in the Cameron–Martin space of g has to be integrable or to decay at a rate. If E has no interior point, there is no nonzero integrable function with spectrum in E. So a proof with local shifts and L¹-estimates would fail; this is why the operator 𝖠 is used.

**Large levels.** ℓ enters through the density of the near-critical maxima, which is positive for every ℓ, since (h,∇h,∇²h)(x) is nondegenerate. The constants c, R₀ depend on ℓ.

**Excursion and level components.** The same maxima are used for both. A new component of {F ≥ ℓ} is a small ball, one of {F = ℓ} a small sphere. In both cases the count changes by exactly 1, whatever the rest of the field does.

**What the proof gives in general.** Proposition 2 gives Var N ≥ c·(volume)/(1+Q) with Q = sup_x∫G(x,y)²dy, for a field h+αg with α = const/(1+Q), as soon as the near-critical points have densities of order α and the two-point estimate (h3) holds. This is used in report G for the sphere, and it improves the bounds in [B].

**Singular spectral measures.** If μ is singular, there is no decomposition with g ∈ L² in the sense of (4.1), and the theorem makes no claim. For plane waves see report G, Section 6.

**Points to check first.** (3.3); Step 5 of the proof of Proposition 2, change (iii); Lemma 3(c); Lemma 1 for the cube (contact with ∂D_R is possible only inside a facet).

**Numerical checks** (`code_blind_F/check_F.py`, output `check_F.out`; illustration only). (1) The inequalities (3.3) for four random examples, also with strongly dependent directions. (2) The derivative of the probability of a passage at a quadratic maximum in d = 2, compared with θϕ(θ): the difference is of order α. (3) d = 2, spectral density proportional to 1_E with E the product of two symmetric fat Cantor sets (depth 7, relative area 0.27), 150 samples: Var N_⋆(R)/R² lies between 0.05 and 0.17 for R = 15, 30, 60, 120, ℓ = 0, 1, 2 and both counts.

## 8. Literature

Searches on 22 December 2026, 02:19 PT (arXiv, title and abstract; 5 queries, in addition to those in [B], Section 8 and [D], Section 9, of the same night). No result came from a copy of this repository.
- D. Beliaev, M. McAuley, S. Muirhead (arXiv:2303.07823), Theorem 3: for K ∈ L¹ (and their Assumption 1) Var N_⋆(R) = σ²R^d+o(R^d) with σ² ≥ 0; Question 1 there asks whether σ² > 0 in general, and it is said that this is known only for a restricted class of fields. Corollary H1 answers this question: σ² > 0 always. The earlier lower bounds of these authors (arXiv:1908.10708, Theorem 2.7) are for d = 2, need a spectral density that is positive near 0 and a nonzero derivative of the density of components with respect to the level.
- F. Nazarov, M. Sodin (arXiv:2006.07730): for regular ensembles on the sphere Var N(f_L) ≥ L^σ with an unquantified σ > 0. Theorem I of report G gives an explicit exponent.
- M. McAuley (arXiv:2601.04002): limit theorems with a limiting variance σ² ≥ 0; no general lower bound was found there.
**Verdict: Theorems H, H1, I and Theorem B⁺ of report G are new as far as I can tell.** The ingredients (low critical points as in Nazarov–Sodin, comparison of means under a change of measure) are known; the choice of the operator B with the weights φ, which controls nonlocal effects with the L²-norm of the correlations only, I did not find.
