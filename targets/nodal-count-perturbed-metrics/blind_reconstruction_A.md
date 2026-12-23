Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): eigenfunctions of metrics close to the round metric on S²

Read: the common rules and, in the repository, only `blind_statements_A.md` (md5 8874dcb0e9b0b6bec55b9613664c3ae7). The hints were **not** opened. The statements file allows the lemmas of a paper on small potentials; the task forbids that paper, so nothing from it is used. The record is in Section 11.

## 0. Verdicts

| Claim | Verdict | Proof |
|---|---|---|
| Theorem 1 | **VALID** | Theorem A + Section 2 |
| Theorem 2 (a) | **VALID** | Theorem A + Section 2 |
| Theorem 2 (b) | **VALID** | (a) + Section 9 |
| Theorem 3 | **VALID** | Theorem A + Section 3 |
| Theorem 5 | **VALID** | Theorem A (ii) |

No correction of the statements is needed. In Theorem 3 the number s_0 depends on d_1, d_2, d_3 **and δ**, as the order of the quantifiers says.

**Route.** (1) Averaging: the geodesic flow of e^{2εf}g_0 is, up to O(ε^m), integrable; its tori are unions of great circles C_ζ, ζ in a level curve Γ of F = f̄. (2) An eigenfunction on such a torus is, near a point x, a sum of waves, one for every point of Γ∩C_x, and the squared amplitude of the wave is proportional to 1/|∂_sF|, the derivative of F along C_x. If there are exactly two waves and their amplitudes are different, then the nodal lines are long: there are O(λ/R) nodal domains for every R. If the amplitudes were equal (as for quadratic f), there would be ≈ λ of them. (3) f is chosen so that this holds for most curves Γ and most x. (4) KAM theory gives the tori, a symbol calculus gives quasimodes, and the parameter t (or ε) separates the quasi-eigenvalues for almost every value; a counting argument then shows that most eigenvalues come in pairs that belong to one torus and its reflection.

## 1. Notation and the criterion

**1.1.** S = S², A(x,ξ) = |ξ|_{g_0} on T*S∖0, Φ_s its flow (period 2π), α = ξdx, G_g(x,ξ) = |ξ|_g. So G_{e^{2εf}g_0} = e^{−εf}A. {·,·} is the Poisson bracket and X_H the Hamiltonian field; X_Hb = {H,b}. σ(x,ξ) = (x,−ξ) and −T = σ(T) for T ⊂ T*S. For (x,ξ) ≠ 0 let ζ = x×ξ/|ξ| ∈ S; the fibres of ζ on {A = 1} are the lifted oriented great circles C_ζ, and ζ∘σ = −ζ. 𝕋² = (ℝ/2πℤ)². Areas on S are taken with respect to g_0 unless stated otherwise.

**1.2 Admissible levels.** Let f ∈ C^∞(S) be even and F = f̄ ∈ C^∞(S); F is even. Let 𝒞 ⊂ ℝ be a finite union of disjoint compact intervals 𝒞_l of positive length. 𝒞 is *admissible* if

(A1) dF ≠ 0 on F^{−1}(𝒞), and F^{−1}(c) = Γ_c ∪ (−Γ_c) for c ∈ 𝒞, with a simple closed curve Γ_c, Γ_c ∩ (−Γ_c) = ∅;
(A2) a″(c) ≠ 0 on 𝒞, where a(c) = |D_c|/2π and D_c is the component of S∖Γ_c that does not contain −Γ_c.

F^{−1}(𝒞_l) has two components U_l and −U_l (annuli), and we choose Γ_c ⊂ U_l for c ∈ 𝒞_l. D_c and −D_c are disjoint, so 0 < a < 1. |a′(c)| = (2π)^{−1}∫_{Γ_c}|∇F|^{−1}dℓ > 0. Both conditions also hold on a slightly larger union 𝒞′ of intervals. We have Σ_l|a(𝒞_l)| = Σ_l|U_l|/2π = |F^{−1}(𝒞)|/4π.

**1.3 Domination.** For x ∈ S let ∂_s be the derivative along C_x (arc length). For η, τ_0 > 0 let X_c(η,τ_0) be the set of all x ∈ S such that |F−c| + |∂_sF| ≥ τ_0 on C_x, C_x∩Γ_c consists of two points ζ_1, ζ_2, and |∂_sF(ζ_2)| ≥ (1+η)²|∂_sF(ζ_1)| for one of the two orders.

**Theorem A.** *There is an absolute constant C_* with the following property. Let f be even and smooth, F = f̄, 𝒞 admissible, 𝒞_d ⊂ 𝒞 a finite union of compact intervals of positive length, and let η, τ_0, δ_2 > 0 be such that |S∖X_c(η,τ_0)| < δ_2 for all c ∈ 𝒞_d. Let κ_1 = 1 − |F^{−1}(𝒞)|/4π, ν = |F^{−1}(𝒞_d)|/4π, and ς_0 > 0. Then there are ε_0 > 0 and, for 0 < ε < ε_0, open sets 𝒲_ε ⊂ ℳ with e^{2εf}g_0 ∈ 𝒲_ε, such that for every g ∈ 𝒲_ε there is t_g > 0 so that for almost every t ∈ (−t_g,t_g) and g_t = e^{2tf}g:*

(i) liminf_{X→∞}𝔭_{δ′}(g_t;X) ≥ ν − 2κ_1 − ς_0 for δ′ = C_*δ_2;
(ii) *there is a set 𝖬 ⊂ ℕ of lower density ≥ 1 − 3κ_1 − ς_0 that has the property stated in Theorem 5 (for g_t instead of g_ε).*

**1.4 Theorem A ⇒ Theorems 1, 2(a), 5.** In Section 2 we construct, for given δ, an even polynomial f with κ_1 ≤ δ/10, ν ≥ 1−δ/10, C_*δ_2 ≤ δ/2. Take ς_0 = δ/10 and 𝒲 = ∪_{0<ε<ε_0}𝒲_ε. This is Theorem 2(a), even with δ/2-poor eigenvalues and the bound 1 − δ/2. For Theorem 1 apply it to g = g_ε = e^{2εf}g_0: e^{2tf}g_ε = g_{ε+t}. So almost every point of the interval (ε−t_{g_ε}, ε+t_{g_ε}) has the property, and countably many of these intervals cover (0,ε_0). In the same way (ii) gives Theorem 5.

## 2. The polynomial of Theorem 1

**2.1 Funk transform.** The map f ↦ f̄ multiplies the spherical harmonics of degree 2j by P_{2j}(0) ≠ 0 and kills odd degrees. So for every even polynomial F there is an even polynomial f with f̄ = F on S. The restrictions of even polynomials are dense in the even functions in C³(S). So it is enough to construct F.

**2.2 A smooth model F_0.** Let p be the north pole, θ ∈ [0,π] the polar angle, φ the longitude. Let η_1 ∈ (0,1/10) be small and 0 < κ ≤ sin²(2η_1)/8. Let G be a smooth π-periodic function of φ with G(0) = −1 (minimum), G(π−κ) = 1 (maximum), G′ > 0 between 0 and π−κ, G′ < 0 between π−κ and π, such that G′ = 2/(π−κ) on the rising branch and G′ = −2/κ on the falling branch wherever |G| ≤ 1−η_1/2 (a saw-tooth function with rounded corners). Let χ(θ) = χ(π−θ) be smooth, 0 for θ ≤ η_1/2, 1 for η_1 ≤ θ ≤ π/2, with χ′ > 0 where 0 < χ < 1, θ < π/2. Put F_0 = χ(θ)G(φ). It is smooth, and even because the antipodal map is (θ,φ) ↦ (π−θ,φ+π). Let 𝒞⁰ = [−1+η_1,−η_1] ∪ [η_1,1−η_1].

*(A1) for F_0, 𝒞⁰.* On {F_0 = c}, c ∈ 𝒞⁰, either G′ ≠ 0, or |G| = 1 and then 0 < χ = |c| < 1, χ′ ≠ 0. So dF_0 ≠ 0. Let c > 0 and χ(θ_c) = c, θ_c < π/2. For θ_c < θ < π−θ_c the equation G(φ) = c/χ(θ) has one solution φ_1(θ) on the rising branch and one solution φ_2(θ) on the falling branch in (0,π); they meet at θ = θ_c, π−θ_c. So in {0 < φ < π} the level set is one simple closed curve Γ_c, and the rest of it is −Γ_c. For c < 0 the same holds with (−κ,π−κ) instead of (0,π).

*Domination for F_0.* Let |θ_x − π/2| ≥ 2η_1. For ζ ∈ C_x, |cos θ(ζ)| ≤ sin θ_x, so C_x lies in {2η_1 ≤ θ ≤ π−2η_1}, where F_0 = G(φ). C_x avoids the poles, φ is a coordinate on it, and dφ/ds = |cos θ_x|/sin²θ. So F_0 = c ∈ 𝒞⁰ at exactly one point ζ_1 of the rising and one point ζ_2 of the falling branch of Γ_c, and at −ζ_1, −ζ_2. We have |∂_sF_0| = |G′|dφ/ds ≥ ½ sin 2η_1 where |G| ≤ 1−η_1/2, and |F_0−c| ≥ η_1/2 elsewhere; and
|∂_sF_0(ζ_2)|/|∂_sF_0(ζ_1)| = ((π−κ)/κ)·sin²θ(ζ_1)/sin²θ(ζ_2) ≥ (2/κ)sin²(2η_1) ≥ 16.
So x ∈ X_c(3,η_1/2) for F_0 and all c ∈ 𝒞⁰.

*Areas.* The set {F_0 ∉ 𝒞⁰} lies in the caps θ < η_1, θ > π−η_1 and in {|G| < η_1} ∪ {|G| > 1−η_1}; its area is ≤ Cη_1 (the falling branch has φ-length κ ≤ η_1 per period). The set {|θ_x−π/2| < 2η_1} has area ≤ 8πη_1.

**2.3 The polynomial.** Let F be an even polynomial that is close to F_0 in C²(S). The properties of 2.2 are stable: dF ≠ 0 and the structure (A1) on F^{−1}(𝒞⁰); and for all x with |θ_x−π/2| ≥ 2η_1 and c ∈ 𝒞⁰ we have |F−c|+|∂_sF| ≥ η_1/4 on C_x, C_x∩Γ_c has exactly two points, and the ratio of the derivatives is ≥ 9 (all these x, c form a compact set, all zeros of F_0−c on C_x are simple with a uniform lower bound of the derivative, and |F_0−c| is bounded below away from them). So x ∈ X_c(2,η_1/4), and |S∖X_c| ≤ 8πη_1 =: δ_2.

*(A2).* a is real-analytic near 𝒞⁰. Suppose that a″ ≡ 0 on one of the two intervals. Replace F by Ψ(F), Ψ(c) = c + rc², r small. The level curves and the ratios of the derivatives do not change, the levels are renamed (𝒞⁰ becomes Ψ(𝒞⁰)), and a is replaced by a∘Ψ^{−1}. If (a∘Ψ_r^{−1})″ ≡ 0 for two values r, r′ on the same interval, then an affine function of c + rc² is equal to an affine function of c + r′c², and r = r′. So for all but at most two values of r we have a″ ≢ 0 on both intervals. Hence a″ has finitely many zeros on 𝒞⁰. Remove small open intervals around them: 𝒞 ⊂ 𝒞⁰ is admissible, and κ_1 ≤ C′η_1.

With 𝒞_d = 𝒞, ν = 1−κ_1 and η_1 small we get κ_1 ≤ δ/10, ν ≥ 1−δ/10 and C_*δ_2 ≤ δ/2. ∎

## 3. Theorem 3

Let f = Σd_ix_i² + sx_1⁴, d_1 < d_2 < d_3. The mean over C_ζ of x_i² is (1−ζ_i²)/2, that of x_1⁴ is (3/8)(1−ζ_1²)². So with α = d_2−d_1 > 0, β = d_3−d_2 > 0, p = 3s/4

F = f̄ = const − ½E, E(ζ) = −αζ_1² + βζ_3² − p(1−ζ_1²)².

We use levels of E instead of levels of F; this is an affine change. For small |p| the critical points of E are ±e_1 (minima), ±e_2 (nondegenerate saddles, E = −p), ±e_3 (maxima): this is clear for p = 0, the critical points are nondegenerate, and by symmetry they stay at ±e_i.

**3.1 Admissible levels.** For −α < c < −p the set {E < c} is the union of two disjoint discs around ±e_1, for −p < c < β−p the set {E > c} is the union of two discs around ±e_3. So (A1) holds for every compact set of regular levels. The function a is real-analytic on both open intervals, and a′ = ±(2π)^{−1}∫_{Γ_c}dℓ/|∇E| tends to ±∞ (like a logarithm) at the saddle level. So a″ ≢ 0 on both intervals, and its zeros are isolated. So there are admissible sets 𝒞 with κ_1 as small as we like, and they can be chosen to contain a given compact interval on which a″ ≠ 0.

**3.2 The separatrix.** E = −p means βζ_3² = ζ_1²(α−2p+pζ_1²), i.e. ζ_3 = σκζ_1, σ = ±1, κ = ((α−2p+pw)/β)^{1/2}, w = ζ_1². Let x ∈ S, x_2 ≠ 0. On C_x we have x_2ζ_2 = −(x_1+σκx_3)ζ_1; with |ζ| = 1 this gives

(3.1) w·Den = x_2², Den = (1−x_3²) + κ²(1−x_1²) + 2σκx_1x_3.

For |x_2| ≥ η_1 and |p| ≤ p_0(η_1) there is exactly one solution w = w_σ for each σ (for p = 0 for all x_2 ≠ 0). So C_x meets each of the arcs {ζ_3 = σκζ_1, ζ_1 > 0} once. The derivative along C_x is ∇E·(x×ζ). Insert ζ_2, ζ_3 and use βκ² = α−2p+pw:

(3.2) A_σ := |∂_sE| = 2βκ|x_2|·|1 + (pw²/(βx_2²))·((1−x_1²) + σx_1x_3/κ)|.

[In detail: x_2ζ_3−x_3ζ_2 = (ζ_1/x_2)(σκ(1−x_1²)+x_1x_3), x_1ζ_2−x_2ζ_1 = −(ζ_1/x_2)((1−x_3²)+σκx_1x_3), and ∂_sE = (−2α+4p−4pw)ζ_1(x_2ζ_3−x_3ζ_2) + 2βζ_3(x_1ζ_2−x_2ζ_1) = −(w/x_2)·2βσκ·(Den + (pw/β)((1−x_1²)+σx_1x_3/κ)).]

For p = 0 both amplitudes are 2(αβ)^{1/2}|x_2|: they are equal for every x, which is the reason for the term sx_1⁴. For p ≠ 0, log(A_+/A_−) = p(D_1(x)+O(p)), uniformly on {|x_2| ≥ η_1}, where with κ_0² = α/β and w_± from (3.1) with κ = κ_0

D_1(x) = (w_+−w_−)/(2α) + (βx_2²)^{−1}[w_+²((1−x_1²)+x_1x_3/κ_0) − w_−²((1−x_1²)−x_1x_3/κ_0)].

D_1 is real-analytic on {x_2 ≠ 0}. For x_1x_3 → 0 (x_1² , x_3² fixed up to o(1)), with D_0 = (1−x_3²)+κ_0²(1−x_1²): w_± = (x_2²/D_0)(1∓2κ_0x_1x_3/D_0+…), and

D_1 = −8κ_0³(1−x_1²)x_2²·x_1x_3/(αD_0³)·(1+o(1)).

[The terms −2κ_0/(αD_0) and +2κ_0/(αD_0), multiplied by x_1x_3x_2²/D_0, cancel; the remaining term is the one written.] So D_1 ≢ 0 on {x_2 > 0} and on {x_2 < 0}, and {D_1 = 0} is a null set. `check_theorem3.py` confirms (3.2) and D_1 numerically.

**3.3 Domination near the separatrix.** Given δ, let C_*δ_2 = δ. Choose η_1, η_2 > 0 so that Y = {|x_2| ≥ η_1, |D_1| ≥ η_2} satisfies |S∖Y| < δ_2. For x ∈ Y the circle C_x stays away from ±e_2. For p = 0, E|_{C_x} is a quadratic form on the plane x^⊥ whose zeros have derivative 2(αβ)^{1/2}|x_2|; so |E|+|∂_sE| ≥ c(η_1) > 0 on C_x. So there is s_0 > 0 such that for 0 < |s| < s_0 and x ∈ Y, with some τ_0 > 0: |E+p|+|∂_sE| ≥ 2τ_0 on C_x and |log(A_+/A_−)| ≥ ½|p|η_2. Fix such an s. For levels c near −p the curve Γ_c (around e_1 if c < −p, around e_3 if c > −p) consists, away from ±e_2, of two arcs that converge in C¹ to two arcs of the separatrix; one of the two may be the reflection −(·) of an arc above, which changes nothing, since E is even. By uniform continuity on the compact set Y there is c_1(s) > 0 with Y ⊂ X_c(η,τ_0), 2log(1+η) = ¼|p|η_2, for 0 < |c+p| ≤ c_1(s).

Let 𝒞_d be a compact interval of positive length in {0 < |c+p| < c_1(s)} on which a″ ≠ 0. Then ν > 0. Choose an admissible 𝒞 ⊃ 𝒞_d with κ_1 ≤ ν/8, and ς_0 = ν/4. Theorem A for g = g_ε gives liminf 𝔭_δ(g_t;X) ≥ ν/2 =: c for almost every t near 0, and the covering argument of 1.4 gives Theorem 3. ∎

## 4. Invariant tori

In Sections 4 and 5, C, c > 0 and o(1) (ε → 0) are uniform in all parameters and do not depend on ε. Fix p ≥ 33 (later also p ≥ p(N_0), Section 6), ℓ = p+8, m = 4ℓ+2, g_ε = e^{2εf}g_0 and
𝒲_ε = {g ∈ ℳ : ‖g−g_ε‖_{C^{ℓ+1}} < ε^m}. This set is open and contains g_ε.

**4.1 Averaging.** *There are ε_1 > 0 and a smooth family χ_ε, 0 ≤ ε ≤ ε_1, of symplectic diffeomorphisms of T*S∖0 that commute with the dilations in ξ and with σ, χ_0 = id, such that*

(4.1) G_{g_ε}∘χ_ε = A(1−εF_ε(ζ)) + ε^mR_ε,

*where F_ε ∈ C^∞(S) is even and smooth in ε ∈ [0,ε_1], F_0 = F, and R_ε is smooth in all variables and homogeneous of degree 1.*
Proof. Suppose that G_{g_ε}∘χ^{(j)}_ε = A + Σ_{i<j}ε^iB_i + ε^jR^{(j)}_ε with Φ-invariant B_i (for j = 1: χ^{(1)} = id, R^{(1)}_0 = −fA). Let B_j be the mean of R = R^{(j)}_0 over the orbits of Φ and w = (2π)^{−1}∫_0^{2π}s(R−B_j)∘Φ_sds. Then X_Aw = R−B_j, and w is homogeneous of degree 1. Put χ^{(j+1)} = χ^{(j)}∘exp(ε^jX_w). Since X_wA = −X_Aw, the new term of order ε^j is R−(R−B_j) = B_j, and the terms B_i change only by O(ε^{i+j}). If R∘σ = R, then B_j∘σ = B_j and w∘σ = −w (substitute s → 2π−s and use Φ_s∘σ = σ∘Φ_{−s}); as σ is antisymplectic, exp(ε^jX_w) commutes with σ. An invariant function that is homogeneous of degree 1 is A·b(ζ), and b is even if it is σ-invariant. The first term is −A·f̄(ζ). ∎

**4.2 Averages of f.** Let Z_ε be the homogeneous function of degree 1 with ∂_εχ_ε = X_{Z_ε}∘χ_ε. We have ∂_εG_{g_ε} = −fG_{g_ε}. So (4.1) gives

(4.2) (fG_{g_ε})∘χ_ε = A·∂_ε(εF_ε)(ζ) − ∂_ε(ε^mR_ε) + (X_{Z_ε}G_{g_ε})∘χ_ε.

Let g ∈ 𝒲_ε, and let μ be a probability measure on {G_g = 1} that is invariant under the geodesic flow of g. Then ∫X_ZG_gdμ = −∫X_{G_g}Zdμ = 0 for every smooth Z. As G_g−G_{g_ε} = O(ε^m) in C^{ℓ+1},

(4.3) ∫f dμ = ∫𝔮 d(χ_ε^{−1})_*μ, 𝔮 = A·∂_ε(εF_ε)(ζ) + ε^{m−1}R̃, ‖R̃‖_{C^ℓ} ≤ C near {A = 1}.

**4.3 Action–angle coordinates.** Let 𝒞′ ⊃ 𝒞 be as in 1.2. For small ε, F_ε has on 𝒞′ the properties (A1), (A2) with curves Γ_c^ε close to Γ_c, functions a_ε close to a (in C^∞) and annuli U_l^ε. Let k_ε = a_ε^{−1}, k = a^{−1} (on each a(𝒞′_l)). On the cone 𝒰_l = {ζ ∈ U_l^ε} put I_1 = A, I_2 = A·a_ε(F_ε(ζ)).
*There are functions θ: 𝒰_l → 𝕋², homogeneous of degree 0 and smooth also in ε, such that Θ_ε = (θ,I) is a diffeomorphism onto 𝕋² × {I_1 > 0, I_2/I_1 ∈ a_ε(𝒞′_l)} and α = I_1dθ_1+I_2dθ_2.*
Proof. On the torus {A = a, F_ε = c} let γ_1 be a fibre of ζ and γ_2 the boundary of a section of the circle bundle ζ over the closed disc D_c^ε. They generate H_1. ∮_{γ_1}α = 2πa. The form dα on {A = a} is the pull-back of ±a·(area form of S): it is a multiple of it by SO(3)-invariance, and the factor follows from the volume 8π² of {A = 1}. So ∮_{γ_2}α = 2πa·a_ε(c) with the right orientation. By the Arnold–Liouville theorem I_1, I_2 are action variables: their flows are 2π-periodic and give a free action of 𝕋² whose orbits are these tori. The flows preserve α and α(X_{I_j}) = I_j, by homogeneity. Take a curve b(ρ) in {I_1 = 1} with I_2(b(ρ)) = ρ; replacing b(ρ) by its image under the flow of X_{I_1} for a time τ(ρ) we get α(ḃ) = 0. The cone over this curve is a section s(I) with s^*α = 0. Then (θ,I) ↦ exp(θ_1X_{I_1}+θ_2X_{I_2})(s(I)) is the inverse of Θ_ε. ∎

For g ∈ 𝒲_ε let 𝖦 = G_g∘χ_ε∘Θ_ε^{−1}. By (4.1), 𝖦(θ,I) = I_1(1−εk_ε(I_2/I_1)) + ε^mR(θ,I) with ‖R‖_{C^ℓ} ≤ C for ½ ≤ I_1 ≤ 2.

**4.4 The rescaled cover.** The twist of 𝖦 is only of size ε. To get a KAM problem with uniform constants, let N = ⌈1/ε⌉, ν_ε = Nε ∈ [1,1+ε), and pass to the N-fold cover θ_1 = Nψ_1, θ_2 = ψ_2 with I_1 = 1+𝒥_1/N, I_2 = 𝒥_2; dθ∧dI = dψ∧d𝒥. Let 𝖡(ψ,𝒥) = N(𝖦−1). Then, on 𝕋²×𝒟, 𝒟 = {|𝒥_1| ≤ 3+3sup|k|, 𝒥_2 ∈ a_ε(𝒞′_l)},

(4.4) 𝖡 = 𝖡⁰_ε(𝒥) + O(ε^{m−ℓ−1}) in C^ℓ, 𝖡⁰_ε = 𝒥_1 − ν_ε(1+𝒥_1/N)k_ε(𝒥_2/(1+𝒥_1/N)) → 𝖡_* := 𝒥_1−k(𝒥_2) in C^∞.

(Each derivative in ψ_1 costs a factor N.) X_𝖡 is N times the lift of X_𝖦. Let 𝖫 = 𝖡+½𝖡². The Hessian of 𝖡_*+½𝖡_*² on {𝖡_* = 0} is the matrix with rows (1,−k′), (−k′,k′²−k″); its determinant is −k″(𝒥_2) ≠ 0.

For r ∈ a_ε(𝒞_l) let 𝒥^r = (j_ε(r),r) be the point with 𝖡⁰_ε(𝒥^r) = 0, and ω^r = ∇𝖡⁰_ε(𝒥^r) = (1,−k′(r))+o(1), in C¹ with respect to r. Let γ_0 ∈ (0,1/10) and

𝓡_l = {r ∈ a_ε(𝒞_l) : |q·ω^r| ≥ γ_0|q|^{−2} for all q ∈ ℤ²∖0}, 𝓡 = ⊔_l𝓡_l (disjoint union).

𝓡_l is compact. As r ↦ ω_2^r/ω_1^r has a derivative ≈ −k″ ≠ 0, |a_ε(𝒞_l)∖𝓡_l| ≤ CΣ_{q_2≠0}Σ_{|q_1|≤C|q_2|}γ_0|q_2|^{−1}|q|^{−2} ≤ Cγ_0.

**Proposition 1.** *Let 0 < ε < ε_0(γ_0), g ∈ 𝒲_ε, r ∈ 𝓡_l. There is a C^∞ torus T_r = T_r^g ⊂ {G_g = 1}, invariant under the geodesic flow of g, such that the preimage of Θ_ε(χ_ε^{−1}(T_r)) in the cover is*

T̃_r = {(ψ,𝒥) : ψ = φ+v_r(φ), 𝒥 = 𝒥^r+w_r(ψ), φ ∈ 𝕋²}, ‖v_r‖_{C^p}+‖w_r‖_{C^p} ≤ Cε³,

*v_r and w_r are 2π/N-periodic in the first variable, and X_𝖡 = λ_rω^r·∂_φ on T̃_r with |λ_r−1| ≤ Cε³.*

*Proof.* We use [Sal, Theorem 2]: for n ≥ 2, τ > n−1, c_0 > 0, m_K > 0, ℓ > 2τ+2+m_K, M ≥ 1, ϱ > 0 there are ε_*, C > 0 such that: if |q·ω| ≥ (c_0|q|^τ)^{−1} for q ∈ ℤⁿ∖0, B_ϱ(0) ⊂ 𝒢, H ∈ C^ℓ(𝕋ⁿ×𝒢), ‖H‖_{C^ℓ} ≤ M, |(∫H_{yy}(x,0)dx)^{−1}| ≤ M and |H(x,0)−∫H(·,0)|+|H_y(x,0)−ω|e^{τ+1} < Me^ℓ for all x and some e ≤ ε_*, then H has an invariant torus x = u(φ), y = v(φ), φ̇ = ω, with |u−id|_{C^s} ≤ Ce^{m_K+1−s} (s ≤ m_K+1) and |v∘u^{−1}|_{C^s} ≤ Ce^{m_K+τ+1−s} (s ≤ m_K+τ+1), C depending on s, s and s+τ (resp. s) not integers.
Take n = 2, τ = 2, m_K = p+1, H = 𝖫 with the origin shifted to 𝒥^r (and the period normalized), ω = ω^r, e = ε³, s = p+½. By (4.4) the left side of the last condition is ≤ Cε^{m−ℓ−1} = Cε^{3ℓ+1} < Mε^{3ℓ} for small ε. All constants are uniform. We get a torus T̃ with frequency ω^r for 𝖫, given by functions that are Cε³-small in C^p.
*Deck transformation.* Let e_1 = (2π/N,0), S(ψ,𝒥) = (ψ+e_1,𝒥). S preserves 𝖫, and ST̃ is an invariant torus with the same frequency. In symplectic coordinates in which T̃ is the zero section with φ̇ = ω^r (see X_T in 5.1), ST̃ is given by functions u_1, v_1 with ‖∂u_1−1‖_{C⁰}+‖v_1∘u_1^{−1}‖_{C⁴} ≤ Cε³. The uniqueness theorem [Sal, Theorem 3] (for H of class C^{γ+τ+3}, H_x(x,0) = 0, H_y(x,0) = ω, the Hessian condition as above, and ‖∂u_1−1‖_{C⁰}, ‖v_1∘u_1^{−1}‖_{C^{γ+τ+1}} ≤ δ(n,τ,c_0,γ,M), 0 < γ < 1) says that v_1 = 0 and ∂u_1 = 1. So ST̃ = T̃, and S acts on T̃ as a translation φ ↦ φ+e′. On the universal cover u(φ)+e_1 = u(φ+e′); after N steps u(φ)+Ne_1 = u(φ+Ne′), and Ne_1 ∈ 2πℤ² gives Ne′ = Ne_1. So e′ = e_1: v_r = u−id and the torus are 2π/N-periodic in the first variable.
*Level and dilation.* The flow on T̃ is minimal, so 𝖫, and hence 𝖡, is constant on T̃: 𝖡 = b, |b| ≤ Cε³. T̃ is the preimage of a torus T′ in 𝕋²×{I} on the level 𝖦 = 1+b/N, and X_𝖫 = (1+b)X_𝖡. As 𝖦 is homogeneous of degree 1 in I, T_r := the image of (1+b/N)^{−1}T′ is an invariant torus on {G_g = 1} with the same frequencies. In the cover the dilation is (𝒥_1,𝒥_2) ↦ ((𝒥_1−b)/(1+b/N), 𝒥_2/(1+b/N)); so the bounds persist, and λ_r = 1/(1+b). T_r is C^∞ by [Sal, Theorem 4] (H ∈ C^∞, u ∈ C^{s+1}, v ∈ C^s, s > 2τ+2, and det∫(∂u)^{−1}H_{yy}(∂u)^{−T} ≠ 0 imply u, v ∈ C^∞). ∎

**4.5 Consequences.** Downstairs ϕ = (Nφ_1,φ_2) ∈ 𝕋² is a coordinate on T = T_r in which the geodesic flow is linear with the frequency vector ω_T = λ_r(ω_1^r,ω_2^r/N), and |q·ω_T| ≥ γ(ε)|q|^{−2}. μ_T = dϕ/(2π)² is the invariant probability measure. T is Lagrangian: the pull-back of dα is invariant under a minimal translation flow, so it has constant coefficients, and it is exact. Let J(T) = (2π)^{−1}(∮_{ϕ_1}α,∮_{ϕ_2}α) be the actions; J(T) is the mean of I over θ. Since α(X_G) = G = 1 on T, averaging gives

(4.5) ω_T·J(T) = 1.

Finally θ_1 = ϕ_1+Nv_{r,1}(ϕ_1/N,ϕ_2), θ_2 = ϕ_2+v_{r,2}, I = (1,r)+O(ε). So, as ε → 0, the embeddings ι_T(ϕ) converge in C¹, uniformly in r ∈ 𝓡 and g ∈ 𝒲_ε, to those of the tori T_c⁰ = {(x,ξ) : A = 1, ζ ∈ Γ_c}, c = k_ε(r), in their coordinates θ. We call c = k_ε(r) ∈ 𝒞 the label c(T) of T. As Γ_c∩(−Γ_c) = ∅, the distance of T_r and −T_{r′} is ≥ c > 0 if r, r′ ∈ 𝓡_l.

## 5. Comparison of two tori

Fix ε < ε_0, g ∈ 𝒲_ε. ⟨f⟩_T = ∫f dμ_T. Let J̃(T) be the mean of 𝒥 over T̃ with respect to ψ; J̃ = (N(J_1−1),J_2) by 4.4. ω̃_r = λ_rω^r is the frequency vector of X_𝖡 on T̃_r.

**5.1 Straightening.** For T = T_r let X_T(φ,y) = (ψ,𝒥), ψ = φ+v_r(φ), 𝒥 = 𝒥^r+w_r(ψ)+(1+Dv_r(φ))^{−⊤}y. X_T is symplectic, because w_r·dψ is closed (T is Lagrangian). T̃_r = {y = 0}, 𝖡 = 0 and X_𝖡 = ω̃_r·∂_φ there. So

(5.1) 𝖡∘X_T(φ,y) = ω̃_r·y + ½Q(φ,y)y·y, ‖Q‖_{C^{p−1}} ≤ C; and 𝖡∘X_T(φ,y) → 𝖡_*(𝒥^r+y) in C² as ε → 0.

Let r′ ∈ 𝓡_l (same l), T′ = T_{r′}. Then T̃_{r′} is the graph y = Y(φ), Y = (1+Dv_r)^⊤[𝒥^{r′}−𝒥^r+(w_{r′}−w_r)∘ψ]. The form Y·dφ is closed, so Y = Δ+∇S with Δ = J̃(T′)−J̃(T) and a periodic S; ‖Y‖_{C^{p−1}} ≤ C, and ‖∇S‖_{C⁰} ≤ C(|r−r′|+ε³).

**Lemma 2.** *There is d_0 > 0 such that for |r−r′| ≤ d_0 and ε < ε_0*
(a) ‖Y−Δ‖_{C⁰} ≤ C|Δ|^{7/4}, |ω̃_r·Δ| ≤ C|Δ|²;
(b) Δ_2 = (r′−r)(1+o(1)+O(|r′−r|^{3/4})), |Δ_1|+|ω̃_{r′}−ω̃_r| ≤ C|r′−r|;
(c) ⟨f⟩_{T′}−⟨f⟩_T = (k′(r)+o(1)+O(|r′−r|^{3/4}))(r′−r).

*Proof.* (a) Since 𝖡 = 0 on T̃′, with E(φ) = ½Q(φ,Y)Y·Y

ω̃_r·Δ + ω̃_r·∇S(φ) + E(φ) = 0.

The mean gives |ω̃_r·Δ| ≤ C‖Y‖²_{C⁰}. For the rest, [Sal, Lemma 6] (|b|_{C^s} ≤ C|ω·∂b|_{C^{s+τ}} for b of mean zero, s, not an integer) and the interpolation inequality [Sal, Lemma 5] give
‖∇S‖_{C⁰} ≤ C‖S‖_{C^{3/2}} ≤ C‖E‖_{C⁴} ≤ C‖E‖_{C⁰}^{1−4/(p−1)}‖E‖_{C^{p−1}}^{4/(p−1)} ≤ C‖Y‖_{C⁰}^{7/4}, as p ≥ 33.
So z := ‖∇S‖_{C⁰} satisfies z ≤ C(|Δ|+z)^{7/4}. If z ≥ |Δ|, then z ≤ C(2z)^{7/4}, which is impossible for 0 < z ≤ c; and z ≤ c by the a priori bound if d_0, ε are small. So z ≤ |Δ|, and then z ≤ C(2|Δ|)^{7/4}.

(b) On T̃′ we have φ̇ = V(φ) := ∂_y(𝖡∘X_T)(φ,Y(φ)) = ω̃_r+Q̃(φ)Δ+O(|Δ|^{7/4}) with Q̃(φ) = ∂_y²(𝖡∘X_T)(φ,0) = diag(0,−k″(r))+o(1). The linear coordinate φ′ of T̃′ satisfies φ = φ′+periodic; so ω̃_{r′} is the mean of V with respect to the invariant probability measure μ′ of T̃′:

ω̃_{r′}−ω̃_r = diag(0,−k″(r))Δ + o(1)|Δ| + O(|Δ|^{7/4}).

ω̃_r = (1,−k′(r))+o(1) and (a) give |Δ_1| ≤ C|Δ_2|+C|Δ|², so |Δ| ≤ C|Δ_2|. The slope of ω̃_r is the slope β_ε(r) of ω^r, and β_ε → −k′ in C¹. So
β_ε(r′)−β_ε(r) = −k″(r)Δ_2(1+o(1)+O(|Δ_2|^{3/4})), and also = −k″(r)(r′−r)(1+o(1)+O(|r′−r|)).
As |k″| ≥ c, (b) follows.

(c) By (4.3), ⟨f⟩_T is the mean of 𝔮 over T̃ (lift 𝔮 to the cover). There A∂_ε(εF_ε)(ζ) does not depend on ψ_1; it is a smooth function of ψ_2, 𝒥_1/N, 𝒥_2 and ε, equal to k(𝒥_2) for ε = 0, 1/N = 0. The other term is O(ε^{m−1}N^p) in C^p. So 𝔮 → k(𝒥_2) in C^p(𝕋²×𝒟). Let 𝔮_1(φ) = 𝔮∘X_T(φ,0)−⟨f⟩_T; it is o(1) in C^{p−1} and has mean zero. Then
⟨f⟩_{T′}−⟨f⟩_T = ∫[𝔮∘X_T(φ,Y)−𝔮∘X_T(φ,0)]dμ′ + ∫𝔮_1dμ′.
The first integral is k′(r)Δ_2+o(1)|Δ|+O(|Δ|^{7/4}). For the second, let ω̃_r·∇b = 𝔮_1, ‖b‖_{C¹} = o(1) [Sal, Lemma 6]. Along the flow of T̃′, (d/dt)b(φ(t)) = V·∇b = 𝔮_1+(V−ω̃_r)·∇b. The mean over μ′ is 0. So ∫𝔮_1dμ′ = o(1)|Δ|. Use (b). ∎

**Corollary 3.** *For ε < ε_0(γ_0), with constants C, c_1 > 0:*
(5.2) |⟨f⟩_T−⟨f⟩_{T′}| ≥ c_1|c(T)−c(T′)| *for all T = T_r, T′ = T_{r′}, r, r′ ∈ 𝓡 (also for different l);*
(5.3) |J(T)−J(T′)|+|ω_T−ω_{T′}| ≤ C|c(T)−c(T′)|, |ω_T·J(T′)−1| ≤ C|c(T)−c(T′)|² *for the same l;*
(5.4) *for every ς_1 > 0: if γ_0 and then ε are small, then ρ(𝓡_l), ρ(r) = J_2(T_r)/J_1(T_r), is a compact set of measure ≥ |a(𝒞_l)|−ς_1.*

*Proof.* c = k_ε(r), and |k_ε′| is bounded above and below. (5.2): for the same l and |r−r′| ≤ d_0 with d_0 small this is (c). Otherwise |c(T)−c(T′)| ≥ c > 0 (different intervals 𝒞_l have a positive distance), and ⟨f⟩_T = c(T)+o(1) since 𝔮 → k(𝒥_2). (5.3): the first part is (b). ω_T·J(T′)−1 = ω_T·(J(T′)−J(T)) = ω̃_r·Δ/N by (4.5) and 4.4; use (a). For |r−r′| ≥ d_0 both are trivial. (5.4): J_1 = 1+J̃_1/N, so by (b) ρ(r′)−ρ(r) = (r′−r)(1+o(1)+O(|r′−r|^{3/4})), and |ρ(r)−r| ≤ Cε. Cut a_ε(𝒞_l) into intervals I_i of length d ≤ d_0. On 𝓡_l∩I_i the map ρ is increasing, and its inverse is Lipschitz with the constant (1−o(1)−Cd^{3/4})^{−1}; so |ρ(𝓡_l∩I_i)| ≥ (1−o(1)−Cd^{3/4})|𝓡_l∩I_i|. These images lie in the Cε-neighbourhoods of the I_i, so their overlaps have total measure ≤ Cε/d. Hence |ρ(𝓡_l)| ≥ (1−o(1)−Cd^{3/4})(|a_ε(𝒞_l)|−Cγ_0)−Cε/d. Choose d, γ_0, then ε. ∎

## 6. Quasimodes

From now on ε < ε_0 and g ∈ 𝒲_ε are fixed and constants may depend on them. 𝒲_ε is open; let t_g > 0 be such that g_t = e^{2tf}g ∈ 𝒲_ε for |t| ≤ t_g. Write T_r^t = T_r^{g_t}. The set 𝓡 and the constants of Section 5 are the same for all these t. N_0 = 20, and p ≥ p(N_0) is so large that the finitely many derivatives needed below are bounded, uniformly in r ∈ 𝓡 and |t| ≤ t_g.

**6.1 Lagrangian distributions.** Let T be a Lagrangian torus as in 4.5, with coordinate ϕ, actions J, Maslov indices ϑ ∈ ℤ² of the two cycles (they depend only on l), L² = L²(S,dV_{g_{t_0}}). For q ∈ ℤ²+ϑ/4−J/h and b ∈ C^∞(𝕋²) the function a = e^{iq·ϕ}b(ϕ) is a section of the flat bundle over T whose holonomy compensates e^{iS/h} (S a local primitive of α|_T) and the Maslov factor. The semiclassical symbol calculus of Lagrangian distributions gives a linear map a ↦ u_a ∈ C^∞(S) (the canonical operator) with the following properties; the errors are uniform for bounded q and b. Sources: [CV, Section 8] (spaces O^μ(Λ;A) of functions Σk^{n/2+μ}∫exp(ikφ_l)a_l, symbols that depend on a bounded parameter because the quantization condition holds only up to O(1/k), Proposition (8.5) for Δ−k²; Theorem (7.1) there is the resulting quasimode of infinite order on an invariant Lagrangian manifold on which the cohomological equation is solvable) and [GS, Section 8.7.5] (P u ∈ I^{k+1} if the symbol of P vanishes on Λ, with the symbol −i∇_Ys+σ_sub(P)s; this is needed for the term with f).

(F1) ‖u_a‖² = ∫|a|²dμ_T+O(h), and ⟨Op_h(B)u_a,u_a⟩ = ∫B|a|²dμ_T+O(h) for B ∈ C_c^∞(T*S). If T∩(−T) = ∅, then ⟨Op_h(B)u_a,ū_a⟩ = O(h), also for B = 1.
(F2) If T is over a disc the union of the graphs of dS_1,…,dS_n, then u_a = Σ_ba_be^{iS_b/h}+O(h) in L² of a smaller disc, with |a_b|² = |a|²ϱ_b, where ϱ_b is the density with respect to dV_{g_{t_0}} of the image of μ_T restricted to the b-th sheet.
(F3) Let P be a self-adjoint second order h-differential operator with real principal symbol p, p = e_0 and X_p = ω_p·∂_ϕ on T, and subprincipal symbol p_1. Then (P−e_0)u_a = h·u_{a′}+Σ_{j=2}^{n}h^ju_{D_ja}+O(h^{n+1}), a′ = −iω_p·∂_ϕa+p_1a, with differential operators D_j on T whose coefficients are smooth. (dϕ is invariant under X_p, so half-densities are written as functions.)

For P = −h²Δ_{g_{t_0}}: p = G², p_1 = 0.

**Proposition 4.** *Let |t_0| ≤ t_g, T = T_r^{t_0}, r ∈ 𝓡_l, J = J(T). Let 0 < h ≤ h_0, k ∈ ℤ², q = k+ϑ/4−J/h, |q| ≤ C_0, |s| ≤ 1, t = t_0+hs. There are E = E(s) > 0 and u ∈ C^∞(S), ‖u‖ = 1, such that*
(6.1) E = 1+h(ω_T·q−s⟨f⟩_T)+h²e(s), |e(s)|+|e′(s)| ≤ C;
(6.2) ‖(−h²Δ_{g_t}−E²)u‖ ≤ Ch^{N_0};
(6.3) *(F1), (F2) hold for u with |a| = 1.*

*Proof.* −h²Δ_{g_t} = e^{−hsf}P_se^{hsf} with P_s = e^{−hsf}(−h²Δ_{g_{t_0}})e^{−hsf}, a self-adjoint operator with p = G² and p_1 = −2sf|ξ|². So it is enough to find v with ‖(P_s−E²)v‖ = O(h^{N_0}) and to normalize u = e^{−hsf}v. Here ω_p = 2ω_T. Put v = Σ_{j<N_0}h^ju_{a_j}, a_j = e^{iq·ϕ}b_j, E² = 1+hE_1+h²E_2+…. The terms of order h vanish if

−2iω_T·∂b_0+(2ω_T·q−2sf−E_1)b_0 = 0.

Take E_1 = 2ω_T·q−2s⟨f⟩_T and b_0 = e^{isβ}, where β is real and ω_T·∂β = f−⟨f⟩_T on T (Diophantine frequency). So |a_0| = 1. With b_j = b_0c_j the terms of order h^{j+1} give −2iω_T·∂c_j = E_{j+1}−ρ_j, where ρ_j is known from the previous steps; E_{j+1} is the mean of ρ_j, and c_j exists. All functions depend smoothly on (q,s). We get ‖(P_s−E²)v‖ ≤ Ch^{N_0}. Since P_s is self-adjoint, |Im E²|·‖v‖ is not larger than the same bound, and we replace E² by its real part. ∎

## 7. Separation of the quasi-eigenvalues and counting

**7.1 The families.** Let ς > 0 be small, R_n = (1+ς)^n, D_n = R_{n+1}²−R_n². For each n cover [−t_g,t_g] by ≤ CR_n intervals Q_{n,i} = {|t−t_{n,i}| ≤ (2R_{n+1})^{−1}}, |t_{n,i}| ≤ t_g. For every l let 𝒜_l be the set of all points rJ(T), T = T_{r′}^{t_{n,i}}, r′ ∈ 𝓡_l, R_n+3 ≤ r ≤ R_{n+1}−3. In the coordinates (I_1,ρ = I_2/I_1), dI_1dI_2 = I_1dI_1dρ, and J_1(T) = 1+O(ε); so

|𝒜_l| ≥ ½(1−Cε)|ρ(𝓡_l)|D_n−CR_n.

Let 𝖪_{n,i} be the set of all pairs κ = (l,k), k ∈ ℤ², for which the cell k+ϑ^{(l)}/4+[0,1)² meets 𝒜_l. For every κ choose a point rJ(T_κ) in the cell and put r_κ = (k_1+ϑ_1/4)/J_1(T_κ), h_κ = 1/r_κ, q_κ = k+ϑ/4−r_κJ(T_κ). Then R_n ≤ r_κ ≤ R_{n+1} and |q_κ| ≤ C. By (5.4) and Σ_l|a(𝒞_l)| = 1−κ_1 (Section 1.2),

(7.1) 2·#𝖪_{n,i} ≥ 2Σ_l|𝒜_l| ≥ (1−κ_1−ς_1)D_n−CR_n if γ_0 and then ε are small enough.

For t ∈ Q_{n,i} Proposition 4 gives a quasimode u_κ = u_κ(t) of −Δ_{g_t} with the quasi-eigenvalue Λ_κ(t) = (E/h_κ)², and

(7.2) Λ_κ^{1/2} = r_κ+ω_{T_κ}·q_κ−(t−t_{n,i})r_κ⟨f⟩_{T_κ}+O(R_n^{−1}), (d/dt)log Λ_κ^{1/2} = −⟨f⟩_{T_κ}+O(R_n^{−1}).

Since ω_T·J(T) = 1, the first formula is also Λ_κ^{1/2} = ω_{T_κ}·(k+ϑ/4)−(t−t_{n,i})r_κ⟨f⟩_{T_κ}+O(R_n^{−1}).

**7.2 Lemma 5.** *For almost every t ∈ (−t_g,t_g) there is n_0(t) such that for n ≥ n_0(t), t ∈ Q_{n,i} and κ ≠ κ′ in 𝖪_{n,i}: |Λ_κ(t)−Λ_{κ′}(t)| > R_n^{−10}.*

*Proof.* Let T, T′ be the tori of κ, κ′, and Y a large constant.
*Case 1: |c(T)−c(T′)| ≥ Y/R_n.* By (5.2) and (7.2) |(d/dt)log(Λ_κ/Λ_{κ′})| ≥ (c_1Y−C)/R_n ≥ 1/R_n on Q_{n,i}. If |Λ_κ−Λ_{κ′}| ≤ R_n^{−10}, then |log(Λ_κ/Λ_{κ′})| ≤ CR_n^{−12}. So the set of these t ∈ Q_{n,i} has measure ≤ CR_n^{−11}.
*Case 2: |c(T)−c(T′)| < Y/R_n.* For large n the labels are in the same 𝒞_l. Suppose that |Λ_κ^{1/2}−Λ_{κ′}^{1/2}| ≤ 1 for some t ∈ Q_{n,i}. By (7.2) |r_κ−r_{κ′}| ≤ C. So k−k′ = r_κJ(T)−r_{κ′}J(T′)+O(1) = O(1) by (5.3), and k ≠ k′. By the second form of (7.2),
Λ_κ^{1/2}−Λ_{κ′}^{1/2} = ω_T·(k−k′)+(ω_T−ω_{T′})·(k′+ϑ/4)−(t−t_{n,i})(r_κ⟨f⟩_T−r_{κ′}⟨f⟩_{T′})+O(R_n^{−1}).
Here (ω_T−ω_{T′})·(k′+ϑ/4) = r_{κ′}(ω_T·J(T′)−1)+(ω_T−ω_{T′})·q_{κ′} = O(R_n^{−1}) by (5.3), and |⟨f⟩_T−⟨f⟩_{T′}| = O(R_n^{−1}) (Lemma 2 (c)), so the third term is O(R_n^{−1}). Since |ω_T·(k−k′)| ≥ γ(ε)|k−k′|^{−2} ≥ c > 0, the difference is ≥ c/2 for large n. So there is no resonance in this case.
The number of pairs is O(R_n⁴) and the number of intervals O(R_n); the exceptional set for n has measure O(R_n^{−6}). Use the Borel–Cantelli lemma. ∎

**7.3 Clean clusters.** Let t be as in Lemma 5, n ≥ n_0(t), t ∈ Q_{n,i}, 𝖪 = 𝖪_{n,i}. The intervals 𝒥_κ = {|Λ−Λ_κ| < R_n^{−10}/3}, κ ∈ 𝖪, are disjoint. Let Π_κ be the spectral projector of −Δ_{g_t} for 𝒥_κ and V_κ = span(u_κ,ū_κ). −Δ_{g_t} is real, so ū_κ is a quasimode with the same Λ_κ; and ⟨u_κ,ū_κ⟩ = O(h) by (F1), since T_κ∩(−T_κ) = ∅. So dim V_κ = 2, and for v ∈ V_κ
(7.3) ‖v−Π_κv‖ ≤ 3R_n^{10}‖(−Δ_{g_t}−Λ_κ)v‖ ≤ CR_n^{10}R_n^{2−N_0}‖v‖ ≤ R_n^{−6}‖v‖.
So rank Π_κ ≥ 2. By Weyl's law the number of eigenvalues (with multiplicity) in the union of the 𝒥_κ is at most (|S|_{g_t}/4π)D_n+CR_n ≤ (1+Cε)D_n+CR_n. With (7.1): rank Π_κ ≥ 3 for at most (κ_1+2ς_1)D_n+CR_n of the κ. We call the other κ *clean*. For them rank Π_κ = 2 and Ran Π_κ = Π_κV_κ. So:

(7.4) *if κ is clean, λ ∈ 𝒥_κ is an eigenvalue and φ is any real eigenfunction for λ, ‖φ‖ = 1, then ‖φ−Re(c_φu_κ)‖ ≤ CR_n^{−6} for a number c_φ ∈ ℂ with |c_φ| = 2^{1/2}+O(R_n^{−1}).*

[φ = Π_κv, v ∈ V_κ; replace v by its real part, which is Re(cu_κ).] So the number of j with λ_j(g_t)^{1/2} ∈ [R_n,R_{n+1}] in a 𝒥_κ with clean κ is at least
2(#𝖪−#{κ not clean})−CR_n ≥ (1−3κ_1−5ς_1)D_n−CR_n.
In the same way, if 𝖪^d is the set of κ with c(T_κ) ∈ 𝒞_d, then 2#𝖪^d ≥ (ν−ς_1)D_n−CR_n, and at least (ν−2κ_1−5ς_1)D_n−CR_n of these j belong to clean κ ∈ 𝖪^d. (The proof of (5.4) works for the subintervals 𝒞_d.) Sum over n, and compare with #{j : λ_j(g_t) ≤ X} = (|S|_{g_t}/4π)X+O(X^{1/2}). The lower densities of the two sets of j are ≥ 1−3κ_1−ς_0 and ≥ ν−2κ_1−ς_0, if ς, ς_1, ε are small.

**7.4 Proof of Theorem A (ii).** Let 𝖬 be the set of all j whose eigenvalue lies in a 𝒥_κ with a clean κ ∈ 𝖪_{n,i}, n ≥ n_0(t), t ∈ Q_{n,i}. Let φ_j, j ∈ 𝖬, be real normalized eigenfunctions, and let a subsequence have the semiclassical measure μ. For its members we have tori T_j = T_{κ(j)} ∈ {T_r^{t(j)}}, t(j) → t. After passing to a subsequence the labels converge in the compact set 𝓡_l and the embeddings, which are bounded in C^p, converge in C^{p−1} to an embedding of a torus T that is invariant for g_t, with a linear flow of a frequency proportional to (ω_1^r,ω_2^r/N), r ∈ 𝓡_l. So the frequency is Diophantine, and the conjugation is C^∞ by [Sal, Theorem 4]. T is close to a T_c⁰, so T∩(−T) = ∅. By (7.4) and (F1), for B ∈ C_c^∞(T*S), with u = u_{κ(j)}, |c|² → 2,
⟨Op_h(B)φ_j,φ_j⟩ = ¼|c|²(⟨Op_h(B)u,u⟩+⟨Op_h(B)ū,ū⟩)+O(h) → ½(∫B dμ_T+∫B dμ_{−T}).
(h_κ and λ_j^{−1/2} differ by a factor 1+O(h), which does not change the limit.) So μ = ½(μ_T+μ_{−T}). ∎

## 8. Nodal domains: proof of Theorem A (i)

**8.1 The tori over good points.** Let c ∈ 𝒞_d. T_c⁰ is the circle bundle {(x,ξ) : ζ ∈ Γ_c} over Γ_c; its points over x are given by ζ ∈ Γ_c∩C_x. Its invariant measure is dτds/(2π𝒯_c), where s is the arc length on C_ζ, dτ = dℓ/|∇F| on Γ_c and 𝒯_c = ∫_{Γ_c}dτ, because it is invariant under Φ_s and under the flow of A·a(F(ζ)), which moves ζ along Γ_c with a speed proportional to |∇F|. If ζ moves on Γ_c with unit speed and tangent v, then C_ζ moves at x ∈ C_ζ with the normal speed |v·x|. Let e be the unit tangent of C_x at ζ; x, e is an orthonormal basis of ζ^⊥, and v ⊥ ∇F. So |∂_sF(ζ)| = |∇F·e| = |∇F||v·x|. Hence the sheet of T_c⁰ belonging to ζ has at x the density

(8.1) ϱ = 1/(2π𝒯_c|∂_sF(ζ)|).

So for x_0 ∈ X_c(η,τ_0) there are exactly two sheets, both transversal, and the densities satisfy ϱ_1 ≥ (1+η)²ϱ_2 for one numbering. Also ζ_1 ≠ ±ζ_2, since Γ_c∩(−Γ_c) = ∅; so ξ_1 ≠ ±ξ_2. The set of the pairs (x_0,c) with c ∈ 𝒞_d, x_0 ∈ X_c(η,τ_0) is compact (the condition |F−c|+|∂_sF| ≥ τ_0 on C_x keeps the number of zeros locally constant). By 4.5 the embeddings of T_r^t converge in C¹ to those of T_c⁰. So there are ρ_0, c_2, C_2 > 0, depending only on F, 𝒞_d, η, τ_0, such that for small ε, all T = T_r^t with label c ∈ 𝒞_d and all x_0 ∈ X_c(η,τ_0):
*over B(x_0,ρ_0), T is the union of the graphs of dS_1, dS_2 with ‖S_b‖_{C²} ≤ C_2, c_2 ≤ ϱ_b ≤ C_2, ϱ_1 ≥ (1+η/2)²ϱ_2, |dS_1±dS_2| ≥ c_2.*

**8.2 Good points of an eigenfunction.** Let κ ∈ 𝖪^d be clean, T = T_κ, c = c(T), h = h_κ, λ ∈ 𝒥_κ, and φ as in (7.4). X_c is covered by finitely many (a number independent of κ) discs of radius ρ_0/2. By (7.4), (6.3) and (F2), on their union
φ = 2^{1/2}Σ_{b=1,2}ϱ_b^{1/2}cos(S_b/h+β_b)+e, ‖e‖_{L²} ≤ Ch,
with functions β_b that are bounded in C¹ (up to constants). Let 𝖱 ≥ 1. For x_0 ∈ X_c let φ̂(z) = φ(exp_{x_0}(hz)), |z| ≤ 2𝖱, and

ψ(z) = A_1cos(ξ_1·z+α_1)+A_2cos(ξ_2·z+α_2), A_b = (2ϱ_b(x_0))^{1/2}, ξ_b = dS_b(x_0), |ξ_b| = 1, α_b constants.

Then φ̂−ψ = O(𝖱²h)+e(exp_{x_0}(hz)). By Fubini's theorem ∫_{X_c}∫_{|z|<2𝖱}|e(exp_{x_0}(hz))|²dzdx_0 ≤ C𝖱²‖e‖² ≤ C𝖱²h². So ‖e(exp_{x_0}(h·))‖²_{L²(|z|<2𝖱)} ≤ h for all x_0 in a set 𝒢 ⊂ X_c with |X_c∖𝒢| ≤ C𝖱²h. In the metric ĝ = h^{−2}exp_{x_0}^*g_t, which is O_𝖱(h)-close to the flat metric given by g_{t_0}(x_0), we have (Δ_ĝ+λh²)φ̂ = 0, λh² = 1+O(h), and (Δ_ĝ+λh²)ψ = O_𝖱(h). Interior elliptic estimates give for x_0 ∈ 𝒢

(8.2) ‖φ̂−ψ‖_{C¹(|z|≤𝖱)} ≤ C(𝖱)h^{1/2}.

**8.3 Few components near a good point.** Let x_0 ∈ 𝒢. A_1 ≥ (1+η/2)A_2, A_2 ≥ c, and ξ_1, ξ_2 are linearly independent with a uniform bound; so t_b = ξ_b·z+α_b (b = 1, 2) are linear coordinates. For 𝖱 ≥ C there is a parallelogram P = {πm_1 ≤ t_1 ≤ πm_2, |t_2−α_2| ≤ L} with m_i ∈ ℤ, B(0,c_3𝖱) ⊂ P ⊂ B(0,𝖱), m_2−m_1 ≤ C𝖱. We have ∂_{t_1}ψ = −A_1sin t_1. On the lines t_1 = πm, |ψ| ≥ A_1−A_2 ≥ c, and the sign of ψ is (−1)^m. Fix t_2 and consider the segment πm ≤ t_1 ≤ π(m+1). There is σ_0 > 0 (uniform) such that |ψ| ≥ c at distance ≤ σ_0 from its ends, and |∂_{t_1}ψ| ≥ A_1sin σ_0 on the rest. By (8.2), for small h (depending on 𝖱), φ̂ has the sign (−1)^m near the first end, the sign (−1)^{m+1} near the second one, and it is monotone in between. So φ̂ has exactly one zero on the segment. Therefore every point of P∩{φ̂ ≠ 0} can be joined inside this set, along the segment t_2 = const, to one of the lines t_1 = πm, m_1 ≤ m ≤ m_2. On P∩{t_1 = πm}, a connected set, φ̂ ≠ 0. So P∩{φ̂ ≠ 0} has at most m_2−m_1+1 components, and

(8.3) at most C_3𝖱 nodal domains of φ meet B(x_0,c_3𝖱h), for every x_0 ∈ 𝒢;

c_3 and C_3 do not depend on 𝖱.

**8.4 End of the proof.** Take a maximal subset of 𝒢 with mutual distances ≥ c_3𝖱h. It has ≤ C(𝖱h)^{−2} points, and the discs of radius c_3𝖱h around them cover 𝒢. By (8.3) at most C_4/(𝖱h²) nodal domains of φ meet 𝒢. The other ones are contained in S∖𝒢, and |S∖𝒢| ≤ δ_2+C𝖱²h. There is an absolute constant c_FK > 0 such that every nodal domain Ω for an eigenvalue λ ≥ 1 of −Δ_{g_t} satisfies |Ω| ≥ c_FK/λ: if |Ω| ≥ 2π this is trivial; otherwise λ is the first Dirichlet eigenvalue of Ω, it is ≥ ½ times the first Dirichlet eigenvalue for g_0 (the metrics are close), and this is ≥ c/|Ω| by the Faber–Krahn inequality on the round sphere (comparison with the cap of the same area). So

D(φ) ≤ C_4/(𝖱h²)+(δ_2+C𝖱²h)λ/c_FK, h^{−2} = λ(1+O(h)).

Choose first 𝖱 with C_4/𝖱 ≤ δ_2/c_FK, then n large. We get D(φ) ≤ C_*δ_2λ with C_* = 3/c_FK. This holds for every real eigenfunction φ of every eigenvalue in 𝒥_κ, κ ∈ 𝖪^d clean, n ≥ n_1(t). So these eigenvalues are C_*δ_2-poor, and 7.3 gives Theorem A (i). ∎

## 9. Theorem 2 (b)

Call λ_j(g) > 0 *strictly δ-poor* if D(φ) < δλ_j(g) for all real eigenfunctions φ of this eigenvalue. Let 𝒪_n be the set of all g ∈ 𝒲 for which there is X ≥ n, not an eigenvalue of −Δ_g, such that the proportion of the strictly δ-poor ones among the j with λ_j(g) ≤ X is > 1−δ−1/n.

*𝒪_n is open.* The eigenvalues depend continuously on g, so #{j : λ_j ≤ X} is constant near g. It is enough to show: if λ_j(g) is strictly δ-poor and g_i → g, then λ_j(g_i) is strictly δ-poor for large i. Otherwise there are, for a subsequence, normalized eigenfunctions φ_i with D(φ_i) ≥ δλ_j(g_i), and φ_i → φ in C¹, an eigenfunction for λ_j(g). We claim limsup D(φ_i) ≤ D(φ). The numbers D(φ_i) are bounded; let D(φ_i) = M for a subsequence, with nodal domains Ω_i^1,…,Ω_i^M, |Ω_i^a| ≥ c > 0. The functions φ_i1_{Ω_i^a} are bounded in H¹; let them converge weakly in H¹ and almost everywhere to v_a. Then v_a ∈ {0,φ} and v_av_b = 0 (a ≠ b) almost everywhere, and v_a/φ is on every nodal domain of φ a function in H¹_loc with values in {0,1}, hence constant. v_a ≠ 0, because ∫_{Ω_i^a}φ_i² is bounded below (|Ω_i^a| ≥ c, φ_i → φ uniformly, |{φ = 0}| = 0). So every v_a equals φ on at least one nodal domain of φ, and these domains are different for different a: M ≤ D(φ). Hence δλ_j(g) ≤ D(φ) < δλ_j(g), a contradiction.

*𝒪_n is dense in 𝒲.* Let g ∈ 𝒲. By (a) in the form of 1.4 (δ/2 instead of δ), for almost every small t the metric e^{2tf}g ∈ 𝒲 satisfies liminf 𝔭_{δ/2} ≥ 1−δ/2. A δ/2-poor eigenvalue is strictly δ-poor. So e^{2tf}g ∈ 𝒪_n, and e^{2tf}g → g.

ℳ is an open subset of a Fréchet space, so 𝒲 is a Baire space and ∩_n𝒪_n is a dense G_δ subset of 𝒲. For g in this set there are X_n ≥ n with 𝔭_δ(g;X_n) > 1−δ−1/n. So limsup_{X→∞}𝔭_δ(g;X) ≥ 1−δ. ∎

## 10. Remarks, numerical checks, sources

**10.1 What the argument gives and what it does not.** All constants after Section 5 depend on ε and g, and the energy from which the bounds hold depends on t; nothing is uniform there, in accordance with "What is not claimed". Only two waves with different amplitudes are used; for Theorem 1 the ratio of the amplitudes is ≥ 3, for Theorem 3 it is 1+c|s|. The equality of the amplitudes for quadratic f (3.2 with p = 0) shows that Theorem 3 needs a perturbation such as sx_1⁴ for this method. We do not prove that the conclusion fails for s = 0.

**10.2 Numerical checks (not used in the proofs).** `check_theorem3.py`: formula (3.2) holds up to 3·10^{−10} for 4000 random (α,β,p,x), the amplitudes are equal for p = 0, log(A_+/A_−) = pD_1+O(p²), and the area of {|x_2| < η or |D_1| < η} tends to 0 with η. `check_construction.py`: for the model F_0 (η_1 = 0.1 and 0.05; 400 random pairs (x,c) each) C_x meets the level set in exactly 4 points and the ratio of the derivatives is ≥ 39 and ≥ 153 (needed: 16). Formula (8.1) was compared with a Monte Carlo density for another F at 8 points: 7 of them agree within 5 %; the eighth lies on the caustic (|∂_sF| = 0.03), where the density is singular and the comparison is not reliable. The components of {ψ ≠ 0} in boxes of side 4π, 8π, 16π: 5, 9, 17 for A_1/A_2 = 1.2 (linear growth, as in 8.3) and 15, 45, 153 for A_1 = A_2 (quadratic growth). No eigenfunctions were computed.

**10.3 Sources.** Statements checked in the text:
[Sal] D. A. Salamon, The Kolmogorov–Arnold–Moser theorem, Math. Phys. Electron. J. 10 (2004), Paper 3: Theorems 2, 3, 4, Lemmas 5, 6.
[CV] Y. Colin de Verdière, Quasi-modes sur les variétés riemanniennes, Invent. Math. 43 (1977), 15–52: Section 8 and Theorem (7.1).
[GS] V. Guillemin, S. Sternberg, Semi-classical analysis, Section 8.7.5 (online version).
Used as standard facts, not looked up: the Arnold–Liouville theorem, Weyl's law with remainder O(X^{1/2}), the Faber–Krahn inequality on the round sphere, interior elliptic estimates, Baire's theorem. The uniformity of (F1)–(F3) in a family of tori with bounded derivatives is not stated in [CV], [GS]; it holds because every step uses finitely many derivatives.

**10.4 Literature.** A short search of titles (arXiv, 05:04 PT, after the proofs were complete) for eigenfunctions with few nodal domains, nodal domains and KAM theory, and nodal domains for metrics near the round one gave no paper with these results. This was not a thorough search, so it is not a novelty verdict.

## 11. Record

- Times are Pacific time, 22 December 2026. Statements read at 04:17. The hints (level 2) were not opened. Of the folder only the statements file, this report and `code_blind_A/` were opened. A listing of `/tmp/work` showed names of files of other people at 04:53; none of them was opened except the rules.
- The KAM source was read at 04:46, when the plan of the proof was complete; [CV] and [GS] at 05:00–05:04.
- At 04:57 this file contained Sections 1–7 only, but its table already said VALID. The coordinator was told at 04:58 that it must not be recorded in that state. Sections 8 and 9 were written after that, and the whole text was read again.
