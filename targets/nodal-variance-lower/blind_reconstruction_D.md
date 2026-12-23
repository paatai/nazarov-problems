Curated by Paata Ivanisvili

# Blind reconstruction D — the spectral measure and the variance of the number of nodal components

Level 1 (statements only). Tuesday 22 December 2026, Pacific time.

## 0. Reading record and verdicts

Read: the rules file for blind reconstructions (outside the repository), `targets/nodal-variance-lower/blind_statements_D.md` (01:40 PT), and my own reports `blind_reconstruction_B.md`, `blind_reconstruction_C.md`. No constructor file, audit file, hint file or sheet was opened. The literature search (Section 9) was made after the proofs were written down.

| Claim | Verdict | What is proved here |
|---|---|---|
| Theorem D (i): inf ν = 0 < ν(1) | **VALID** | complete proof, without published results on ν |
| Theorem D (ii): variance ≥ cR³ for s in a set of positive measure | **VALID** | complete proof; the set contains all s at which s ↦ ν(a_s) has a nonzero derivative |
| Theorem E | **VALID** | complete proof, with the smaller factor (exp(CRε²)−1)^{1/2} |
| Theorem F | **VALID** | complete proof |

No hypothesis has to be changed.

**Route.** (1) *Change of measure.* If two Gaussian laws are close, their χ²-distance is at most exp(‖S‖²_{HS})−1, where S is the relative perturbation of the covariance. So |𝔼'N−𝔼N| ≤ (exp(‖S‖²_{HS})−1)^{1/2}(Var N)^{1/2}. (2) *Same noise.* The laws that we want to compare (another spectral density, or a dilation) are singular to each other. We write both fields with the same white noise and replace one of them by a field whose law is equivalent to that of the other one. The error is a small Gaussian perturbation of size e, and it changes 𝔼N(R) by at most CR²e, by the Kac–Rice formula for the critical points that cross the level (Lemma 2). (3) For plane waves ‖S‖²_{HS} ~ Rε², because about R angular modes are visible in the disc of radius R. For a spectral density in ℝ² and a dilation by the factor 1+2/R we have ‖S‖²_{HS} ~ 1, while 𝔼N changes by at least cR.
For Theorem D (ii) one needs that s ↦ ν(a_s) is Lipschitz. This follows from Lemma 2 and the same-noise coupling, because √a_s is a smooth function of s.

## 1. Conventions

D_R = {|x| < R}. C, c > 0 are constants; dependence is stated. All fields are centred Gaussian. A *level curve* is a component of {G = ℓ}. A field G is of *type (M)* if ΔG = −G, and we then use the jet X_G(x) = (G, ∂₁G, ∂₂G, ∂₁₁G, ∂₁₂G)(x) ∈ ℝ⁵. Otherwise we use X_G(x) = (G, ∂₁G, ∂₂G, ∂₁₁G, ∂₁₂G, ∂₂₂G)(x) ∈ ℝ⁶.

**Facts that are used.** The Kac–Rice formula and Bulinskaya's lemma (J.-M. Azaïs, M. Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Wiley 2009, Chapter 6; Theorem 6.2 and Proposition 6.5 there: the formula holds for a Gaussian field Z with C¹ paths and nondegenerate Z(t), if almost surely det Z' ≠ 0 at the zeros of Z; this is the case if the densities of Z(t) are bounded and ℙ(|det Z'(t)| < δ | Z(t) = z) → 0 as δ → 0, uniformly); Ehresmann's fibration theorem; Kakutani's theorem on product measures; the support theorem for Gaussian measures; the differentiability of Lipschitz functions almost everywhere. The published results on ν listed in the statements file are not needed.

## 2. Level curves under a small perturbation

**Lemma 1 (crossings).** Let G(x,u) = G_u(x) be a function on Ω×[0,1], Ω ⊃ D̄_R open, such that G, ∇_xG are C¹ in (x,u) and ∇²_xG is continuous. Let
𝒞 = {(x,u) ∈ D̄_R×[0,1] : G_u(x) = ℓ, ∇G_u(x) = 0}, 𝒯 = {(x,u) ∈ ∂D_R×[0,1] : G_u(x) = ℓ, ∂_τG_u(x) = 0},
where ∂_τ is the derivative with respect to arc length on ∂D_R. Suppose that 𝒞 and 𝒯 are finite, contain no point with u ∈ {0,1}, that 𝒞 contains no point with |x| = R, that det ∇²G_u(x) ≠ 0 on 𝒞 and ∂_τ²G_u(x) ≠ 0 on 𝒯. Then |N_ℓ(R;G_1)−N_ℓ(R;G_0)| ≤ #𝒞+#𝒯.

*Proof.* If u is not the time of a point of 𝒞∪𝒯, then ℓ is a regular value of G_u on D̄_R and of its restriction to ∂D_R. By Ehresmann's theorem the pair ({G_u = ℓ}∩D̄_R, {G_u = ℓ}∩∂D_R) does not change its type in an interval of such times, and N_ℓ(R;G_u), the number of closed curves of {G_u = ℓ} in D_R, is constant there. Let u₀ be one of the finitely many exceptional times. Take small disjoint discs V_z around the points z with (z,u₀) ∈ 𝒞∪𝒯. Outside these discs nothing changes near u₀, by the same argument. If (z,u₀) ∈ 𝒞, then G_{u} has for u near u₀ exactly one critical point in V_z, and it is nondegenerate. If it is an extremum, then {G_u = ℓ}∩V_z is empty, a point or a small closed curve. If it is a saddle, then {G_u = ℓ}∩V_z consists for u ≠ u₀, u near u₀, of two arcs which join the same four points of ∂V_z in pairs. If (z,u₀) ∈ 𝒯, then ∇G ≠ 0 at z, {G_u = ℓ}∩V_z is one arc, and it meets ∂D_R in V_z in two points or not at all. So passing the time u₀ means that in each disc V_z one local picture is replaced by another one. We do this for one disc after the other. A small closed curve appears or disappears, or two arcs with four fixed endpoints are replaced by two other arcs, or the arc in V_z changes its position relative to ∂D_R. In each case the number of the closed curves contained in D_R changes by at most 1. (For the second case: two different closed curves are joined to one, or one is replaced by one or two, or a closed curve is joined to an arc that ends on ∂D_R, or a closed curve is split off from such arcs. In the third case only the component that contains the arc can change its status.) ∎

**Lemma 2 (interpolation).** Let 0 < c₀ < C₀, ℓ ∈ ℝ. There is C₁ = C₁(c₀,C₀,ℓ) with the following property. Let R ≥ 1, let G⁰, G¹ be jointly Gaussian fields with C³ paths on a neighbourhood of D̄_R, either both of type (M) or none of them assumed to be so, and let G_u = G⁰+u(G¹−G⁰). Suppose that c₀I ≤ Cov X_{G_u}(x) ≤ C₀I for all x ∈ D̄_R and u ∈ [0,1]. Then 𝔼N_ℓ(R;G⁰) and 𝔼N_ℓ(R;G¹) are finite and
|𝔼N_ℓ(R;G¹)−𝔼N_ℓ(R;G⁰)| ≤ C₁R² sup_{x∈D̄_R}(𝔼|G¹(x)−G⁰(x)|²)^{1/2}.

*Proof.* Every closed level curve in D_R encloses a local extremum. So N_ℓ(R;G) is at most the number of the critical points of G in D_R, whose mean is finite by the Kac–Rice formula. Let F', F'' be independent copies of G⁰, independent of (G⁰,G¹), let 0 < η < 1 and
G_u^η = G_u+η(sin(πu)F'+sin(2πu)F'').
This is a path from G⁰ to G¹ of fields of the same type, and c₀I ≤ Cov X_{G^η_u}(x) ≤ 3C₀I.
*Claim: for every (x,u) ∈ D̄_R×[0,1] the Gaussian vector (X_{G_u^η}(x), ∂_uG^η_u(x)) is nondegenerate.* Let λ·X_{G^η_u}(x)+μ∂_uG_u^η(x) = 0 almost surely. The parts of F' and F'' vanish separately. As X_{F'}(x), X_{F''}(x) are nondegenerate, this gives, for the first component λ₀ of λ,
λ₀ sin(πu)+μπ cos(πu) = 0, λ₀ sin(2πu)+2πμ cos(2πu) = 0,
and λ_i sin(πu) = 0 for the other components. The determinant of the two equations for (λ₀,μ) is −2π sin³(πu). So λ = 0, μ = 0 if 0 < u < 1. If u ∈ {0,1}, the first equation gives μ = 0, and then λ = 0 because X_{G_u}(x) is nondegenerate. This proves the claim. By compactness and continuity the covariance matrices are bounded from below uniformly in (x,u) (for fixed η).
Consider Z(x,u) = (G_u^η(x), ∇G_u^η(x)) on D̄_R×[0,1]. At a point with ∇G_u^η(x) = 0 the Jacobian determinant of Z is ±∂_uG_u^η(x) det∇²G_u^η(x). By the claim the conditional probability that its modulus is smaller than δ, given Z(x,u), tends to 0 uniformly as δ → 0. (In type (M) det∇²G = −∂₁₁G(G+∂₁₁G)−(∂₁₂G)², again a nonconstant polynomial in nondegenerate variables.) So almost surely all zeros of Z−(ℓ,0) are nondegenerate, hence isolated and finite in number, and the Kac–Rice formula gives
𝔼#𝒞 = ∫_{D_R}∫_0^1 𝔼[|∂_uG_u^η det∇²G_u^η| | G_u^η = ℓ, ∇G_u^η = 0] p(ℓ,0) du dx ≤ C(c₀,C₀,ℓ) R² sup_{x,u}(𝔼|∂_uG_u^η(x)|²)^{1/2}.
Here the density p is bounded; the conditional second moment of det∇²G_u^η is bounded; and the conditional second moment of ∂_uG_u^η is at most (1+C(1+ℓ²))𝔼|∂_uG_u^η|², since the conditional mean is a linear function of ℓ whose coefficient is at most C(𝔼|∂_uG^η_u|²)^{1/2}. In the same way, for the zeros of (G_u^η−ℓ, ∂_τG_u^η) on ∂D_R×[0,1], with the Jacobian ±∂_uG_u^η ∂_τ²G_u^η, we get 𝔼#𝒯 ≤ CR sup(𝔼|∂_uG_u^η|²)^{1/2}. By Bulinskaya's lemma there are almost surely no zeros of Z−(ℓ,0) on the two-dimensional sets D̄_R×{0}, D̄_R×{1}, ∂D_R×[0,1], and no zeros of (G^η_u−ℓ,∂_τG_u^η) on ∂D_R×{0,1}. So Lemma 1 applies almost surely, and
|𝔼N_ℓ(R;G¹)−𝔼N_ℓ(R;G⁰)| ≤ 𝔼#𝒞+𝔼#𝒯 ≤ CR² sup_x((𝔼|G¹(x)−G⁰(x)|²)^{1/2}+Cη).
Let η → 0. ∎

## 3. Change of measure

Let 𝖧 be a real separable Hilbert space and ζ a white noise on 𝖧: ζ(f), f ∈ 𝖧, are jointly Gaussian with 𝔼ζ(f)ζ(f') = ⟨f,f'⟩. For a bounded operator T let (Tζ)(f) = ζ(T\*f).

**Lemma 3.** Let TT\* = 1+S with a Hilbert–Schmidt operator S, ‖S‖ ≤ ½. Then the law of Tζ is absolutely continuous with respect to the law of ζ, and for every measurable functional Φ with 𝔼Φ(ζ)² < ∞
|𝔼Φ(Tζ)−𝔼Φ(ζ)| ≤ (exp(‖S‖²_{HS})−1)^{1/2}(Var Φ(ζ))^{1/2}.

*Proof.* Let (f_i) be an orthonormal basis of eigenvectors of S with eigenvalues σ_i. The variables ζ(f_i) are independent N(0,1), and (Tζ)(f_i) are independent N(0,1+σ_i). For one coordinate the density Λ_i of N(0,1+σ) with respect to N(0,1) satisfies 𝔼Λ_i² = (1−σ²)^{-1/2} ≤ exp(σ²) for |σ| ≤ ½. By Kakutani's theorem the product Λ = ΠΛ_i exists and 𝔼Λ² ≤ exp(Σσ_i²). Now 𝔼Φ(Tζ)−𝔼Φ(ζ) = 𝔼(Φ(ζ)−𝔼Φ(ζ))(Λ−1), and 𝔼(Λ−1)² = 𝔼Λ²−1. ∎

## 4. Plane waves with a smooth spectral density

**Representation.** Let 𝖧 be the real Hilbert space of all f ∈ L²(ℝ/2πℤ; ℂ) with f(θ+π) = conj f(θ), with ⟨f,f'⟩ = (1/2π)∫f conj(f')dθ (this is real). Let e_x(θ) = e^{−iξ(θ)·x} ∈ 𝖧 and let ζ be the white noise on 𝖧. For a ∈ 𝒜 the field F_a(x) = ζ(√a e_x) has the covariance (1/2π)∫a(θ)cos(ξ(θ)·(x−y))dθ. So all F_a are defined with the same noise ζ. Multiplication by a real π-periodic function maps 𝖧 into itself. So does the projection P_K onto the span of e^{ikθ}, |k| ≤ K; the real dimension of P_K𝖧 is 2K+1. All fields x ↦ ζ(Be_x) with bounded B: 𝖧 → 𝖧 are of type (M), with smooth paths, because ∂^αe_x = (−iξ)^αe_x.

**(4.1)** For a compact set of functions a in C(ℝ) with a ≥ c > 0 the matrices Cov X_{F_a}(x) are uniformly bounded from below and above. Indeed 𝔼(λ·X_{F_a}(x))² = (1/2π)∫a|λ₀−i(λ₁ξ₁+λ₂ξ₂)−λ₃ξ₁²−λ₄ξ₁ξ₂|²dθ, and the function in the modulus vanishes on the circle only for λ = 0.

**(4.2)** *For every a ∈ 𝒜 the limit ν(a) exists, and 0 ≤ πR²ν(a)−𝔼N(R;F_a) ≤ 2R for all R > 0.*
*Proof.* Let N(x,r) be the number of nodal curves of F = F_a contained in D(x,r) and N\*(x,r) the number of those that meet D(x,r). A nodal component that meets D(x,r) and is not contained in it has a zero on ∂D(x,r). By Rice's formula the mean number of zeros on ∂D(x,r) is (1/π)∫(𝔼|∂_τF|²/𝔼F²)^{1/2}dτ ≤ 2r, since 𝔼|∂_τF|² ≤ 𝔼F² for spectral measures on the unit circle. So 𝔼N\*(x,r) ≤ n(r)+2r with n(r) = 𝔼N(r;F). Let r < R. A nodal curve γ ⊂ D(x,r), |x| < R−r, is contained in D_R, and the set of all x with γ ⊂ D(x,r) has area at most πr². So ∫_{D_{R−r}}N(x,r)dx ≤ πr²N(R;F). If γ ⊂ D_R and z ∈ γ, then γ meets D(x,r) for all x ∈ D(z,r) ⊂ D_{R+r}. So πr²N(R;F) ≤ ∫_{D_{R+r}}N\*(x,r)dx. Taking means,
(1−r/R)² n(r)/(πr²) ≤ n(R)/(πR²) ≤ (1+r/R)² (n(r)+2r)/(πr²).
Let R → ∞. The lower and the upper limit of n(R)/(πR²) lie between n(r)/(πr²) and (n(r)+2r)/(πr²) for every r. For r → ∞ this shows that the limit ν(a) exists, and then n(r) ≤ πr²ν(a) ≤ n(r)+2r. ∎

**Lemma 4 (dependence on the density, same noise).** Let a₀, b ∈ 𝒜 and a_s = (1−s)a₀+sb. Then s ↦ ν(a_s) is Lipschitz on [0,1].

*Proof.* Let s,s' ∈ [0,1], G⁰ = F_{a_s}, G¹ = F_{a_{s'}}, defined with the same noise. Then G⁰+u(G¹−G⁰) = F_{a'} with a' = ((1−u)√a_s+u√a_{s'})², and these functions a' form a compact set with a positive lower bound. By (4.1) Lemma 2 applies with a constant C₁ that does not depend on s, s', R. As 𝔼|G¹(x)−G⁰(x)|² = (1/2π)∫(√a_s−√a_{s'})²dθ ≤ C|s−s'|², we get |𝔼N(R;F_{a_s})−𝔼N(R;F_{a_{s'}})| ≤ CR²|s−s'| for R ≥ 1. Divide by πR² and let R → ∞. ∎

**Lemma 5 (comparison).** Let a ∈ 𝒜 and let b ∈ C^∞(ℝ) be real with b(θ+π) = b(θ). There are C < ∞ and ε₀ > 0 such that for all R ≥ 1 and 0 < ε ≤ ε₀
|𝔼N(R;F_{a+εb})−𝔼N(R;F_a)| ≤ Cε+(exp(CRε²)−1)^{1/2}(Var N(R;F_a))^{1/2}.

*Proof.* Let β = (1+εb/a)^{1/2}−1. For ε ≤ ε₀ it is smooth and π-periodic, and all its derivatives are O(ε). Then F_{a+εb}(x) = ζ((1+β)√a e_x). Let K = ⌈16(R+1)⌉, B = P_KβP_K (a self-adjoint operator of rank at most 2K+1 with ‖B‖ ≤ Cε) and
F̃(x) = ζ((1+B)√a e_x).
*Step 1: F_{a+εb} and F̃ are very close on D_{R+1}.* We have F_{a+εb}(x)−F̃(x) = ζ(E w), w = √a e_x, E = β−P_KβP_K = (1−P_K)β+P_Kβ(1−P_K). The Fourier coefficients of e_x have the modulus |J_k(|x|)| ≤ (|x|/2)^{|k|}/|k|!, so for |x| ≤ R+1 ≤ K/16 and |k| > K/4 they are at most (e/8)^{|k|}, and ‖(1−P_{K/4})e_x‖ ≤ Ce^{−cK}. The Fourier coefficients of √a decay faster than any power. So
‖(1−P_{K/2})w‖ ≤ ‖(1−P_{K/2})√aP_{K/4}e_x‖+C‖(1−P_{K/4})e_x‖ ≤ CΣ_{|m|≥K/4}|(√a)^(m)|+Ce^{−cK} ≤ CK^{−4}.
The Fourier coefficients of β satisfy |β̂(m)| ≤ Cε|m|^{−6} for m ≠ 0. So
‖Ew‖ ≤ ‖(1−P_K)βP_{K/2}w‖+2‖β‖_∞‖(1−P_{K/2})w‖ ≤ CεK^{−4},
and 𝔼|F_{a+εb}(x)−F̃(x)|² ≤ (CεR^{−4})² for |x| ≤ R+1. The fields F̃+u(F_{a+εb}−F̃) = ζ((1+B+uE)√a e_x), 0 ≤ u ≤ 1, are of type (M), and the covariance matrices of their jets differ from those of F_a by O(ε), because ‖B+uE‖ ≤ Cε. For small ε₀ they are between constants c₀, C₀ by (4.1). So Lemma 2 gives
|𝔼N(R;F_{a+εb})−𝔼N(R;F̃)| ≤ CR²·εR^{−4} ≤ Cε.
*Step 2: the law of F̃ is close to that of F_a.* We have F̃(x) = (Tζ)(√a e_x) with T = 1+B, and TT\* = 1+S, S = 2B+B², ‖S‖ ≤ Cε ≤ ½, ‖S‖²_{HS} ≤ (2K+1)‖S‖² ≤ CRε². N(R;F̃) is the same functional of Tζ as N(R;F_a) of ζ. By Lemma 3
|𝔼N(R;F̃)−𝔼N(R;F_a)| ≤ (exp(CRε²)−1)^{1/2}(Var N(R;F_a))^{1/2}. ∎

(If Var N(R;F_a) = ∞ there is nothing to prove. In fact N(R;F_a) ≤ R²/j² by the Faber–Krahn inequality.)

## 5. Proof of Theorem D

**(i)** Let a ∈ 𝒜, F = F_a, m = 𝔼F² = (1/2π)∫a dθ. A closed nodal curve γ has a point with the largest and a point with the smallest second coordinate. At these two points the tangent is horizontal, so ∂₁F = 0. Hence N(R;F) ≤ ½#{x ∈ D_R : F(x) = 0, ∂₁F(x) = 0}. At such a point the Jacobian determinant of (F,∂₁F) is −∂₂F ∂₁₁F. The variables F(x) and ∂₁F(x) are independent. By the Kac–Rice formula (the zeros are almost surely nondegenerate, because (F,∂₁F,∂₂F,∂₁₁F)(x) is nondegenerate) and the Cauchy–Schwarz inequality
ν(a) ≤ ½ 𝔼[|∂₂F ∂₁₁F| | F = ∂₁F = 0]/(2π(𝔼F² 𝔼|∂₁F|²)^{1/2}) ≤ (𝔼|∂₂F|²𝔼|∂₁₁F|²)^{1/2}/(4π(𝔼F² 𝔼|∂₁F|²)^{1/2}).
For a = a_n with a_n(θ) = e^{n cos 2θ} ∈ 𝒜 the measures a_ndθ/(2πm) converge to ½(δ₀+δ_π) as n → ∞. So 𝔼|∂₁F|²/m → 1, 𝔼|∂₁₁F|²/m → 1, 𝔼|∂₂F|²/m = ∫sin²θ a_n/∫a_n → 0, and ν(a_n) → 0. As ν ≥ 0, inf ν = 0.
ν(1) > 0: the function J₀(|x|) belongs to the Cameron–Martin space of F_1, it is 1 at x = 0 and J₀(3) = −0.26… < 0 on |x| = 3. By the support theorem F_1(0) > 0 and F_1 < 0 on |x| = 3 with a probability p > 0. Then D_3 contains a nodal curve. So 𝔼N(3;F_1) ≥ p, and ν(1) ≥ p/(9π) by (4.2). ∎

**(ii)** Let g(s) = ν(a_s). By Lemma 4 g is Lipschitz on [0,1]. So g is differentiable almost everywhere and ∫_0^1g'(s)ds = g(1)−g(0) = ν(b)−ν(a₀) ≠ 0. Therefore the Borel set
P = {s ∈ (0,1) : g'(s) exists and g'(s) ≠ 0}
has positive measure. Let s ∈ P. Then a_{s+ε} = a_s+ε(b−a₀). Apply Lemma 5 with a = a_s, b−a₀ in place of b, and ε = R^{−1/2}. With (4.2)
πR²|g(s+ε)−g(s)| ≤ 2R+Cε+C(Var N(R;F_{a_s}))^{1/2}.
For large R the left side is at least (π/2)|g'(s)|R²ε = (π/2)|g'(s)|R^{3/2}. So Var N(R;F_{a_s}) ≥ c(s)R³ for all large R, with c(s) > 0. ∎

*Remark.* The Lipschitz property is essential. From Lemma 5 and the trivial bound Var N ≤ CR⁴ alone one gets only that g is Hölder continuous with exponent 2/3, and a function of this kind can be a Cantor function.

## 6. Proof of Theorem E

Apply Lemma 5 with a = 1 and (4.2) to F_1 and F_{1+εb} (for ε ≤ ε₀ we have 1+εb ∈ 𝒜):
(6.1) πR²|ν(1+εb)−ν(1)| ≤ 2R+Cε+(exp(CRε²)−1)^{1/2}(Var N(R;F_1))^{1/2}.
This is stronger than the claim. For the additional statements let κ(ε) = ε^{−2}|ν(1+εb)−ν(1)|.
Suppose that κ(ε) ≥ c₀ > 0 for 0 < ε ≤ ε₁. Let A = 2/c₀ and ε = (A/R)^{1/2} for large R. The left side of (6.1) is at least πR²c₀A/R = 2πR. So (Var N(R;F_1))^{1/2} ≥ e^{−CA/2}(2πR−2R−C) ≥ cR for all large R.
Suppose only that κ(ε_i) ≥ c₀ for a sequence ε_i → 0. Then the same argument with R_i = A/ε_i² gives Var N(R_i;F_1) ≥ cR_i², and R_i → ∞. ∎

## 7. Proof of Theorem F

Let q = √ρ ∈ L²(ℝ²), w(ξ) = 1+|ξ|^{10}. Let 𝖧 be the real Hilbert space of all f ∈ L²(ℝ²;ℂ) with f(−ξ) = conj f(ξ), ⟨f,f'⟩ = ∫f conj(f')dξ, e_x(ξ) = e^{−iξ·x}, and ζ the white noise on 𝖧. Then F(x) = ζ(q e_x) has the covariance ∫ρ cos(ξ·(x−y))dξ. Since ∫|ξ|^{10}ρ < ∞, F has C⁴ paths. The vector X_F(x) ∈ ℝ⁶ is nondegenerate, because 𝔼(λ·X_F(x))² = ∫ρ|λ₀−i(λ₁ξ₁+λ₂ξ₂)−λ₃ξ₁²−λ₄ξ₁ξ₂−λ₅ξ₂²|²dξ, and a polynomial that is not identically 0 vanishes only on a null set. Its covariance matrix does not depend on x. If Var N_ℓ(R;F) = ∞, there is nothing to prove.

**Step 1 (a lower bound for the change under dilation).** *There is c₁ > 0 such that 𝔼N_ℓ(R+2;F)−𝔼N_ℓ(R;F) ≥ c₁R for all R ≥ 1.*
Let Γ = {|x| = 1} and let 𝒯_ρ be the linear span of all functions cos(ξ·x), sin(ξ·x) with ξ ∈ 𝒮, the support of the measure ρdξ. *There is h ∈ 𝒯_ρ with h(0) > 0 > max_Γh.* Otherwise, by the separation theorem, applied to the subspace {(h(0),h|_Γ)} of ℝ×C(Γ) and the open convex cone {(t,φ) : t > 0, φ < 0}, there are t₀ ≥ 0 and a finite measure μ ≥ 0 on Γ, not both 0, such that t₀h(0) = ∫_Γh dμ for all h ∈ 𝒯_ρ. So ∫_Γe^{iξ·x}dμ(x) = t₀ for ξ ∈ 𝒮. The left side is a real analytic function of ξ and 𝒮 has positive area, so this holds for all ξ ∈ ℝ². Hence μ = t₀δ₀ as measures on ℝ². As 0 ∉ Γ, t₀ = 0 and μ = 0, a contradiction. Replacing h by a large multiple we get h(0) > ℓ > max_Γh, for every ℓ ∈ ℝ. The function h lies in the support of the law of F in C(D̄_1): cos(ξ₀·x+φ) with ξ₀ ∈ 𝒮 is a limit of functions x ↦ ⟨f,qe_x⟩, where f ∈ 𝖧 is concentrated near ±ξ₀. So with a probability p > 0 we have F(0) > ℓ and F < ℓ on Γ, and then a component of {F = ℓ} is contained in D_1 (almost surely ℓ is a regular value of F). The annulus {R ≤ |x| < R+2} contains at least cR disjoint discs of radius 1. The components in these discs are counted in N_ℓ(R+2;F), but not in N_ℓ(R;F). So the difference of the means is at least cRp.

**Step 2 (dilation with the same noise).** For t > 0 let q_t(ξ) = t^{−1}q(ξ/t) and F^{(t)}(x) = ζ(q_te_x). The covariance of F^{(t)} is ∫t^{−2}ρ(ξ/t)cos(ξ·(x−y))dξ = ∫ρ(ξ)cos(tξ·(x−y))dξ. So F^{(t)} has the law of F(t·), and
𝔼N_ℓ(R;F^{(t)}) = 𝔼N_ℓ(tR;F).
Let ε = 2/R and t = 1+ε. Let 𝓔q = ξ·∇q and p₀ = −(q+𝓔q); by hypothesis q, p₀ ∈ L²(w dξ).
*(7.1) ‖q_t−q−εp₀‖_{L²(w)} = o(ε) as ε → 0.* For φ ∈ C_c^∞ let D_τφ(ξ) = τ^{−1}φ(ξ/τ). Then ⟨D_τq,φ⟩ = ⟨q,ψ_τ⟩ with ψ_τ(ξ) = τφ(τξ), and τ∂_τψ_τ = ψ_τ+ξ·∇ψ_τ. So τ∂_τ⟨D_τq,φ⟩ = ⟨q,ψ_τ+ξ·∇ψ_τ⟩ = ⟨q−2q−𝓔q,ψ_τ⟩ = ⟨p₀,ψ_τ⟩ = ⟨D_τp₀,φ⟩. Hence q_t−q = ∫_1^tD_τp₀dτ/τ, and (7.1) follows, because τ ↦ D_τp₀ is continuous in L²(w).
*(7.2) p₀ = 0 almost everywhere on {q = 0}.* For almost every direction ω the function r ↦ q(rω) is locally absolutely continuous on (0,∞) (after a change on a null set) with r∂_rq(rω) = 𝓔q(rω), and the derivative of an absolutely continuous function vanishes almost everywhere on its zero set.
For M < ∞ let m = p₀/q on {q > 0, |p₀| ≤ Mq, |ξ| ≤ M} and m = 0 elsewhere. This is a real, even, bounded function with bounded support. By (7.2) and dominated convergence ‖p₀−mq‖_{L²(w)} → 0 as M → ∞. Let δ > 0 (to be chosen, independent of R) and fix M = M(δ) such that this norm is at most δ.

**Step 3 (a field with an equivalent law).** Let 𝒰: L²(ℝ²;ℝ) → 𝖧, (𝒰φ)(ξ) = (2π)^{−1}∫φ(y)e^{−iξ·y}dy, a unitary operator, and let Π = 𝒰1_{D_{2R}}𝒰^{−1}, an orthogonal projection in 𝖧. We denote by m also the operator of multiplication by m. Let
F̃(x) = ζ(q e_x+εΠ(mqe_x)).
*F̃ is close to F^{(t)} on D_{R+1}.* We have F^{(t)}(x)−F̃(x) = ζ((q_t−q−εmq)e_x)+εζ((1−Π)(mqe_x)). The first term has a standard deviation at most ε(δ+o(1)). For the second one let κ = 𝒰^{−1}(mq) ∈ L²(ℝ²). Then 𝒰^{−1}(mqe_x)(y) = κ(y−x), so for |x| ≤ R+1
‖(1−Π)(mqe_x)‖² = ∫_{|y|>2R}|κ(y−x)|²dy ≤ ∫_{|z|≥R−1}|κ|² → 0 as R → ∞.
So sup_{|x|≤R}(𝔼|F^{(t)}(x)−F̃(x)|²)^{1/2} ≤ ε(δ+o(1)), R → ∞.
The derivatives of order at most 2 (even 4) of F^{(t)}−F and of F̃−F on D_{R+1} have standard deviations at most C_δε: for ∂^α one has to replace e_x by (−iξ)^αe_x, and ‖ξ^α(q_t−q)‖ ≤ Cε, ‖Π(mq(−iξ)^αe_x)‖ ≤ ‖mqξ^α‖ < ∞. So for large R the covariance matrices of the jets of F̃+u(F^{(t)}−F̃), 0 ≤ u ≤ 1, are between c₀I and C₀I, where c₀ and C₀ depend only on ρ. Lemma 2 gives, with C₁ = C₁(ρ,ℓ) independent of δ,
(7.3) |𝔼N_ℓ(R;F^{(t)})−𝔼N_ℓ(R;F̃)| ≤ C₁R²·ε(δ+o(1)) = 2C₁R(δ+o(1)).
*The law of F̃ is close to the law of F.* We have F̃(x) = (Tζ)(qe_x) with T\* = 1+εΠm, T = 1+εmΠ. So TT\* = 1+S with S = ε(mΠ+Πm)+ε²mΠm. The operator mΠ has the Hilbert–Schmidt norm ((2π)^{−2}|D_{2R}|∫m²dξ)^{1/2} = C(δ)R. So ‖S‖_{HS} ≤ 2εC(δ)R(1+ε‖m‖_∞) ≤ C'(δ), and ‖S‖ ≤ 2ε‖m‖_∞+ε²‖m‖_∞² ≤ ½ for large R. By Lemma 3
(7.4) |𝔼N_ℓ(R;F̃)−𝔼N_ℓ(R;F)| ≤ C''(δ)(Var N_ℓ(R;F))^{1/2}.

**Step 4 (conclusion).** Since tR = R+2, Steps 1–3 give
c₁R ≤ 𝔼N_ℓ(R+2;F)−𝔼N_ℓ(R;F) ≤ 2C₁R(δ+o(1))+C''(δ)(Var N_ℓ(R;F))^{1/2}.
Choose δ = c₁/(8C₁). For all large R this gives (Var N_ℓ(R;F))^{1/2} ≥ c₁R/(2C''(δ)). ∎

## 8. Remarks

**What is not needed.** In Theorem F weights of lower order than |ξ|^{10} would do (four derivatives of F are more than enough). Theorem F contains no condition on the decay of the covariance function and no condition on the level. The hypothesis on ξ·∇√ρ excludes, for instance, densities with a jump across a circle; for those ‖q_t−q‖ is of order ε^{1/2}, not ε.

**Why R³ in Theorem D and R² in Theorem F.** In both cases one compares F with a field at the distance O(1) in the sense of Lemma 3. For plane waves this is a change of the density of relative size R^{−1/2} (about R modes), so 𝔼N changes by R²·R^{−1/2} if ν has a nonzero derivative in this direction. For a density in ℝ² (about R² modes) the possible relative size is R^{−1}.

**Isotropic plane wave.** For a = 1 the first derivative of ε ↦ ν(1+εb) at ε = 0 is 0, if it exists for all b and is linear and continuous in b: by rotation invariance it is a multiple of ∫b, and by ν(λa) = ν(a) the multiple is 0. This is why Theorem E is about the second order.

**Theorem D for more general sets.** The proof of (ii) gives Var N(R;F_{a_s}) ≥ cR³ for every s with g'(s) ≠ 0. Since |ν(b)−ν(a₀)| ≤ ∫_0^1|g'(s)|ds, the measure of these s is at least |ν(b)−ν(a₀)|/Lip(g).

**A sufficient condition for the hypothesis of Theorem F.** *Let K(x) = 𝔼F(x)F(0) be such that all derivatives of order at most 16 of K and of x_ix_jK (i,j ≤ 2) are integrable on ℝ², for instance let K be a Schwartz function. Then Theorem F applies to F.* Indeed ρ = (2π)^{−2}K̂ is C² and ρ+‖D²ρ‖ ≤ C(1+|ξ|)^{−16}. Let M be the supremum of ‖D²ρ‖ on the disc of radius 1 around ξ. As ρ ≥ 0, Taylor's formula in the direction of −∇ρ(ξ) gives |∇ρ| ≤ ρ/s+Ms/2 at ξ for 0 < s ≤ 1. With s = min(1,(2ρ/M)^{1/2}) this gives |∇ρ|² ≤ 4ρ·max(M/2,ρ), that is, |∇√ρ|² ≤ M/2+ρ where ρ > 0. So √ρ is locally Lipschitz and ∫(1+|ξ|^{10})|ξ|²|∇√ρ|²dξ ≤ C∫(1+|ξ|)^{12−16}dξ < ∞.

**Points to check first.** Lemma 2 (the auxiliary noise that makes ∂_uG nondegenerate, and the dependence of C₁ on c₀, C₀, ℓ only); Lemma 5, Step 1; in Theorem F the order of the choices: C₁ and c₁ do not depend on δ, then δ, then M, then R → ∞.

**Numerical checks** (`code_blind_D/check_D.py`, output `check_D.out`; illustration only). (1) Lemma 5 for a = 1, b = cos2θ, Rε² = ¼: already for K = 3(R+1) the field F_{1+εb}−F̃ has standard deviation at most 2·10^{−8} on D_R for R = 5 and less for R = 10, 20, while ‖S‖²_{HS} stays between 0.8 and 0.9. (2) The bound for ν(a_n) in Section 5 decreases: 0.049, 0.029, 0.013, 0.0056, 0.0025 for n = 0, 2, 10, 50, 250. (3) Same-noise coupling of F_1 and F_{1+εb} for R = 20 (150 samples): 𝔼|N_ε−N_0|/(εR²) ≈ 0.019, 0.014, 0.011 for ε = 0.05, 0.1, 0.2. (4) The formula 𝔼Λ² = (1−σ²)^{−1/2}.

## 9. Literature

Searches on 22 December 2026, 01:51–01:52 PT (arXiv, title and abstract; 6 queries, in addition to those in [B], Section 8, of the same night). No result came from a copy of this repository. Opened: D. Beliaev, M. McAuley, S. Muirhead, *Fluctuations of the number of excursion sets of planar Gaussian fields* (arXiv:1908.10708), and *A covariance formula for the number of excursion set components of Gaussian fields and applications* (arXiv:2303.07823); M. McAuley (arXiv:2601.04002).
- Known: lower bounds R² (density of the spectral measure positive near 0) and R³ (random plane wave, ℓ ≠ 0) at levels at which the mean density of components has a nonzero Dini derivative with respect to the level (Theorems 2.7 and 2.15 of the first paper). At ℓ = 0 this derivative vanishes by symmetry, and only R^η with a small unquantified η is known. For K ∈ L¹ the limit σ² = lim Var/R² exists (Theorem 3 of the second paper), and Question 1 there asks whether σ² > 0 in general. Upper bound for the random plane wave: R^{7/2} (Corollary 2 there).
- Theorem F gives σ² > 0 for planar fields under its hypothesis (see the sufficient condition in Section 8), so it answers Question 1 there for planar fields with this regularity. The proof is the same for squares in place of discs.
- **Verdict: Theorems D, E and F are new as far as I can tell.** The comparison of a mean at two nearby parameters with a change of measure is a standard way to get lower bounds for a variance (the first paper uses it with a shift of the level). The use of the spectral density (D, E) and of a dilation (F) as the parameter, and the same-noise interpolation of Lemma 2, I did not find for component counts.
