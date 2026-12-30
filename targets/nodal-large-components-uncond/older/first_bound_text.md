Curated by Paata Ivanisvili

# N091 (also N225): mean number of large nodal components of random spherical harmonics, first unconditional lower bound that tends to infinity. Theorems 4 and 5: complete text for the hostile check

Compiled 29 December 2026, 22:58 PT from the notes of the literature readers. **Source:** `catalog/recheck/sweep_2026_12_29_older/notes_N.md` (md5 903581e6a9ab4499db34219bca6efe10), lines 7–88, one statement from `notes_K.md` (md5 64fe3c80080b12f1601b91c80d8bae29), line 19, and `report.md` (md5 b1b02e59c75fd362f850c2ab907cafeb), Section 1.22, lines 561–573. Every passage with a tag "[file, lines a–b]" is an unchanged copy; only the order was changed. Sentences without a tag are by the compiler. The last version of the notes is the proof together with the additions A1–A4 of the hostile reader; each addition is placed here behind the step to which it belongs.

**Credits given in the notes** (see also "Credit" at the end): own derivation of the search, 29 December 2026; "not found in the literature". Theorem 5 uses the upper bound π₄(R) ≤ CR^{−a} for the plane wave (Theorem 1 of `n096_variance_text.md`, which has a check of its own); Theorem 4 does not use it.

**Contents.** 1 Statements and definitions. 2 Notation, Step 1 (macroscopic four arms for even n). 3 Step 2 (coupling). 4 Step 3 (transfer to the plane wave). 5 Proof of Theorem 4. 6 Proof of Theorem 5. 7 Checks, credit, what the result does not give.

## 1. Statements and definitions

*(From the sheet N091.)* f_n is the centred Gaussian function on S² with covariance E f_n(x)f_n(y) = P_n(cos Θ(x,y)), P_n the Legendre polynomial, Θ the angular distance. The random plane wave F is the isotropic Gaussian field on ℝ² with covariance J₀(|x−y|).

*[notes_N.md, line 11]*

*Terms.* π₄(ρ): the probability, under the Palm law of a saddle with the value 0 (weight |det ∇²|), that no two of the four sectors at the saddle are joined inside the disc of radius ρ (unit: one wavelength, up to a constant) in {f > 0} or in {f < 0}. π₄^{(n)} is this probability for the spherical harmonic f_n, π₄ for the random plane wave F. "Theorem 1" is the upper bound π₄(R) ≤ CR^{−a} of `notes_K.md`.

*[notes_N.md, lines 17–19]*

## Theorems (Theorem 5 uses Theorem 1 of `notes_K.md` for the plane wave; Theorem 4 does not)
**Theorem 4 (four arms, polynomial lower bound).** *There are absolute constants C₂, c₂, c > 0 such that π₄(ρ) ≥ cρ^{−C₂} for the random plane wave and all ρ ≥ 1, and for f_n, every n ≥ n₀ (even or odd) and 1 ≤ ρ ≤ n^{c₂}. For even n also π₄(ρ) ≥ cn^{−2} for all ρ < πn/2.*
**Theorem 5.** *There are absolute constants C_* and β₀ > 0 such that for 0 < β ≤ β₀ and n ≥ n₀(β) the mean number of components of {f_n = 0} with diameter between n^{−1+β} and n^{−1+C_*β} is at least n^{2−C_*β}.* So for every α < 1 close enough to 1 the mean number of nodal components of diameter ≥ n^{−α} is at least n^{2−C_*(1−α)} and tends to infinity (upper bound on the sheet: Cn^{2−(1+c)(1−α)}). *For the plane wave the mean number, per unit area, of nodal components with diameter between R and R^{C_*} is at least R^{−C_*}, R ≥ R₀.*

The upper bound used in Theorem 5, as it stands in `notes_K.md`:

*[notes_K.md, line 19]*

**Theorem 1 (four arms at a zero saddle, with a rate).** *There are a > 0, C, κ₀ > 0 such that for 1 ≤ R ≤ κ₀n: if f_n is conditioned to have a saddle with the value 0 at x (Palm law, weight |det ∇²f(x)|), then the probability π₄(R) that no two of the four sectors at x are joined inside the disc B(x,R/n) in {f>0} or in {f<0} is at most CR^{−a}. The same for the random plane wave and all R ≥ 1.*

*[notes_N.md, line 14]*

**Open item** (sheet): for 0 < α < 1 an unconditional lower bound for the mean number of components of {f_n = 0} of diameter about (at least) n^{−α} that tends to infinity. Known without hypothesis only for diameters up to C log n/n (barrier method: at least c(n/R)²e^{−CR} components of diameter ≥ R/n).

## 2. Notation, and Step 1

*[notes_N.md, lines 21–24]*

**Notation; the two Palm laws under one measure.** N = n+½; the sphere has radius N (as compared with `notes_K.md` this changes lengths by the factor 1+O(1/n)); polar coordinates (r,ω) about a point o, r = geodesic distance; the same in the plane; D_ρ = B(o,ρ). For g with a nondegenerate saddle at o, g(o) = 0, let g ∈ A_ρ mean that no two of the four sectors at o are joined in {g>0}∩D_ρ or in {g<0}∩D_ρ. A_ρ decreases in ρ. With independent standard normal a_k, b_k the addition theorems give
f = a₀P̃⁰(r)+Σ_{k=1}^n√2P̃^k(r)(a_kcos kω+b_ksin kω), F = a₀J₀(r)+Σ_{k≥1}√2J_k(r)(a_kcos kω+b_ksin kω), P̃^k(r) = ±((n−k)!/(n+k)!)^{1/2}P_n^k(cos(r/N)), positive for small r.
The value and the gradient at o vanish if and only if a₀ = a₁ = b₁ = 0; then −det∇²(o) is a constant times a₂²+b₂², for f and for F. So the Palm laws of f and F at o are the laws of f°, F° (the same series without k = 0, 1) *under one and the same measure* μ, which has the density ½(a₂²+b₂²) with respect to the Gaussian measure γ:
π₄^{(n)}(ρ) = μ(f° ∈ A_ρ), π₄(ρ) = μ(F° ∈ A_ρ).

*[notes_N.md, line 26]*

**Step 1 (n even, macroscopic scale): π₄^{(n)}(ρ) ≥ cn^{−2} for all ρ < πN/2.** f is a function on the projective plane 𝒫 = sphere/±. If f has no critical zero, then {f = 0} ⊂ 𝒫 consists of disjoint closed curves. They are two-sided (∇f is a normal field without zeros), so each of them bounds a disc in 𝒫. The complement of all these discs has one sign and contains a non-contractible loop. Two non-contractible loops always meet. Hence *exactly one of {f>0}, {f<0} contains a non-contractible loop*; let T(f) be its sign. (Classical for real algebraic curves of even degree: exactly one component of the complement is non-orientable; Petrovskii, Ragsdale.) T(−f) = −T(f), so both values have probability ½. Let f′ be an independent copy, f_t = cos t·f+sin t·f′, 0 ≤ t ≤ π/2. Then T(f_0) ≠ T(f_{π/2}) with probability ½. T can change only at times when f_t has a critical zero p ∈ 𝒫; almost surely there is only one at a time, it is a nondegenerate saddle, and ∂_tf_t(p) ≠ 0 (Bulinskaya's lemma). Suppose that two sectors at p are joined inside B(p,ρ) in {f_t>0} (or in {f_t<0}). This disc is embedded in 𝒫 and simply connected. So every loop of this sign that uses the bridge at p can be rerouted, within its homotopy class, through B(p,ρ): the existence of a non-contractible loop of this sign is the same before and after, and T does not change. So at every change of T the saddle p has four arms to the distance ρ. The Kac–Rice formula in (t,p) (∂_tf_t is independent of f_t) gives ½ ≤ Cn²π₄^{(n)}(ρ). ∎

*Explicit constant and test of Step 1 by the hostile reader:*

*[notes_N.md, line 86]*

*Explicit constant in Step 1:* p₀ = 2(2π)^{−3/2}, E|∂_tf_t| = (2/π)^{1/2}, E|det∇²f| = ¼ up to 1+O(1/n), so π₄^{(n)}(ρ) ≥ (2−o(1))n^{−2} for even n. *Tests:* on an antipodally symmetric triangulation with 10242 vertices the exact sequence of all sign changes along f_t was followed on 29 paths each for n = 6, 8, 10 (1610 passages through critical zeros, 227 changes of T): not one change of T happened at a saddle without four arms up to the hemisphere. The mean number of critical zeros per path was 10.5, 17.9, 27.2 (formula N²/4: 10.6, 18.1, 27.6). The coupling in Step 2 was recomputed: n²max|P̃^k−J_k| is constant within 5 % for n = 60, …, 480, k ≤ 15.

## 3. Step 2

*[notes_N.md, lines 28–33]*

**Step 2 (coupling).** *Let R = n^{c₁} with a small constant c₁ > 0, φ = n^{−2+C₃c₁}, e = f°−F°. Then ‖e‖_{C⁴(D_{2R})} ≤ φ outside an event with μ ≤ n^{−10}, and the standard deviation of e(q) is at most φ·min(1,|q|²).*
*Proof.* Let θ = r/N. Laplace's integrals are
P̃^k(r)e^{ikω} = κ_ki^{−k}(1/2π)∫₀^{2π}(cos θ+i sin θ cos(α−ω))^ne^{ikα}dα, κ_k = ((n−k)!(n+k)!)^{1/2}/n!, J_k(r)e^{ikω} = i^{−k}(1/2π)∫₀^{2π}e^{ir cos(α−ω)}e^{ikα}dα.
For k, r ≤ 30R: κ_k = 1+k²/(2N)+O((1+k)⁴/n²), and with ψ = α−ω, since n = N−½,
(cos θ+i sin θ cos ψ)^n = e^{ir cos ψ}[1+(1/2N)(−ir cos ψ−r²sin²ψ)+O((1+r)⁴/n²)], (−ir cos ψ−r²sin²ψ)e^{ir cos ψ} = ∂_ψ²e^{ir cos ψ}.
Two integrations by parts show that the term of order 1/N is (1/2N)(k²−k²)J_ke^{ikω} = 0. So the difference is O((1+k+r)⁴n^{−2}). The same estimates hold for complex points x with |Im x| ≤ 1, so by Cauchy's inequalities they hold for all derivatives of order ≤ 4. For k > 30R shift α to α+2i: both functions are at most e^{8(2R+2)−2k}κ_k with κ_k ≤ 2^k, so ≤ e^{−k/2}. Sum over k with the coefficients a_k, b_k. For |q| ≤ 1 each mode of e vanishes to second order at o. ∎ (Check with 30 digits, n = 50, 100, 200, 400, k = 0, 1, 3, 6, r ≤ 9: n²·max|P̃^k−J_k| is constant within 15 %.)

## 4. Step 3

*[notes_N.md, lines 35–42]*

**Step 3 (transfer to the plane wave).** *If c₁ is small enough, then for all large n and R = n^{c₁}: π₄^{(n)}(R) ≤ n^{Cc₁}π₄(R−1)+n^{−2−c₁}.*
*Why the coupling alone is not enough, and what replaces it.* φ is larger than n^{−2}. So one critical point of F° with a value below φ, at which f° and F° may have different signs, cannot be excluded: this has probability about φR². But one such point can be *repaired*: add to F° a fixed function 3σφh with h = 1 at this point, σ = ±1. This changes the law of F° by a factor 1+o(1) only (the laws of f° and F° on a disc are mutually singular, but nobody compares them). Only configurations with *two* such points must be excluded, and they have probability φ²n^{Cc₁} = n^{−4+Cc₁}, much less than n^{−2}.

All constants C are absolute; X ≲ Y means X ≤ n^{Cc₁}Y. The numbers d, λ, ρ₁, d₂ are powers n^{−Cc₁}, chosen in this order; c₁ is chosen last. Let 𝔾_s = F°+se, 0 ≤ s ≤ 1 (so 𝔾_0 = F°, 𝔾_1 = f°). For a family g_τ of functions on D_{2R} an *event* is a pair (τ,q) with 0 < |q| < R, g_τ(q) = 0, ∇g_τ(q) = 0; a *tangency at radius ρ* is a pair (τ,q) with |q| = ρ, g_τ(q) = 0, ∂_ωg_τ(q) = 0. All functions below have at o a zero saddle whose quadratic part is that of F° up to a positive factor.
(T) *If a family has no event in D_ρ and no tangency at radius ρ, then A_ρ holds for all its members or for none* (isotopy of the closed disc).
(K) *Kac–Rice.* At an event of 𝔾_s the map (s,q) ↦ (𝔾_s(q),∇𝔾_s(q)) has the Jacobian e(q)·det∇²𝔾_s(q). So for every weight Φ ≥ 0
E_μΣ_{events}Φ = ∫₀¹∫E_μ[|e(q)||det∇²𝔾_s(q)|Φ | 𝔾_s(q) = 0, ∇𝔾_s(q) = 0]p_{s,q}(0)dq ds.
(D) *Densities.* If o, q, q′ ∈ D_R have mutual distances ≥ δ, then the covariance matrix of (𝔾_s(q),∇𝔾_s(q),F°(q′),∇F°(q′)) under γ has a determinant ≥ cδ^C−Cφ. [For F the Gram determinant of the nine functionals "value and gradient at o, q, q′" is real-analytic in the points and positive for different points, because the functions e^{iq·ϑ}, ϑ_je^{iq·ϑ} are linearly independent on the circle |ϑ| = 1. For three points in a fixed disc use Łojasiewicz's inequality. If one point has a distance ≥ L (a large constant) from the two others and these have the distance s ≤ 1, replace the six functionals at the two close points by divided differences (a change of basis with determinant ≍ s⁵); these are derivatives of order ≤ 3, uniformly independent for 0 ≤ s ≤ 1 on the solutions of Δu+u = 0, and almost orthogonal to the functionals at the third point, by the decay of J₀.] The same holds if one adds the two free second derivatives at q.

*Addition of the hostile reader to (D):*

*[notes_N.md, line 79]*

- **A1 ((D)).** Let G(q,q′) be the 9×9 Gram determinant for F. *Bounded part, |q|, |q′| ≤ D₀:* G is real-analytic, its zero set is {q = 0}∪{q′ = 0}∪{q = q′}, Łojasiewicz gives G ≥ c·δ^C; this includes three close points. *One point (or a pair at distance ≤ D₀/4) at distance ≥ D₀/2 from the others:* replace the six functionals of a close pair by the divided differences ∂₁, ∂₂, f and δ^{−1}(∂_jf(q′)−∂_jf(q)), δ^{−3}(f(q′)−f(q)−(δ/2)∂_u(f(q)+f(q′))), u the direction; they converge to independent functionals for δ → 0. In this basis the Gram matrix is block diagonal up to O(D₀^{−1/2}), and the blocks are bounded below. So G ≥ cδ^{10} for D₀ large. The covariance of (F°(q),…) is G divided by the constant at o. For the count (ii) add the two trace free second derivatives at q: zero set {q = 0}, the same argument.

*[notes_N.md, lines 44–53]*

*Counts (means under μ).*
(i) Events with |q| ≤ d: at most Cφd³. Indeed, for r = |q| ≤ 1 one has p_{s,q}(0) ≤ Cr^{−5}, and given 𝔾_s(q) = 0, ∇𝔾_s(q) = 0 the standard deviations of a₂, b₂ and of ∇²𝔾_s(q) are ≤ Cr, that of e(q) is ≤ φr²; so the integral is ≤ Cφ∫₀^dr²·r²·r²·r^{−5}·r dr. [With ψ_k the k-th radial function, ψ_k ≍ r^k/(2^kk!): the determinant of (g,∂_rg) is ≥ (ψ₂ψ₃′−ψ₃ψ₂′)² ≍ r⁸, that of r^{−1}∂_ωg is ≍ r²; and a₂ = −Σ_{k≥3}(ψ_k/ψ₂)a_k = O(r) on {g(q) = 0}, in the same way b₂ and ∇²g.]
(ii) Events with |q| ≥ d for which ∇²𝔾_s(q) has an eigenvalue in [−λ,λ]: ≲ φλ⁴ (the trace is O(φ), and the two other components have a bounded joint density, up to a factor d^{−C}). Events with R−2ρ₁ ≤ |q| < R: ≲ φρ₁.
(iii) Events with |q| ≥ d, together with a point q′, |q′−q| ≥ ρ₁/2, d₂ ≤ |q′| ≤ R, which is *nearly critical*: |F°(q′)| ≤ w and |∇F°(q′)| ≤ w, or |q′| = R, |F°(q′)| ≤ w and |∂_ωF°(q′)| ≤ Rw; here w = φ(1+C₄d^{−3}). These have mean number ≲ φw: take q′ in a mesh of width w/R² and use (K) and (D). The same bound holds for a tangency of 𝔾_s at radius R together with a point q′ on the circle |q′| = R−1 with |F°(q′)| ≤ w, |∂_ωF°(q′)| ≤ Rw.
*The repairing functions.* For |z| ≥ d/2 let
h_z(x) = Σ_{k≥3}2J_k(|z|)J_k(|x|)cos k(ω_x−ω_z) / Σ_{k≥3}2J_k(|z|)².
This is the element of smallest norm with h_z(z) = 1 in the Cameron–Martin space of the modes k ≥ 3; its norm is ≤ Cd^{−3}. So ‖h_z‖_{C⁴} ≤ Cd^{−3}, h_z(x) = O(d^{−3}|x|³) at o, and h_z ≥ ½ on B(z,c₅d³). Let 𝒵 be a ½c₅d³-net in D_R∖D_d; it has ≲ 1 elements. We take ρ₁ ≤ ½c₅d³.
(iv) For all z ∈ 𝒵 and σ = ±1: events with |q| ≤ d₂ of the families f°+σκφh_z (0 ≤ κ ≤ 3) and 𝔾_s+3σφh_z (0 ≤ s ≤ 1): ≲ φd₂³. This is the computation of (i): the speed at q is σφh_z(q) = O(φd^{−3}|q|³), resp. e(q); the shift changes the conditional means of a₂, b₂, ∇² only by O(φd^{−3}|q|).

*Choice of the constants.* Let Exc be the union of {‖e‖_{C⁴(D_{2R})} > φ}, {‖F°‖_{C⁴(D_{2R})} > R} and of the situations counted in (i)–(iv). Choose d so small that Cφd³ ≤ n^{−2−2c₁}; then λ, then ρ₁ ≤ cλ/R, then d₂, such that (ii) and (iv) are ≤ n^{−2−2c₁}. The bound in (iii) is n^{−4+C₆c₁} with an absolute constant C₆; now take c₁ ≤ 1/(2C₆). Then μ(Exc) ≤ n^{−2−c₁} for large n.

*Remark of the hostile reader on the constants:*

*[notes_N.md, line 84]*

*Small wording:* ρ₁ has to satisfy both ρ₁ ≤ cλ/R and ρ₁ ≤ ½c₅d³ (the second condition stands earlier in the text); d₂ ≤ d³ makes the first family in (iv) as small as the second. C_* and β₀ are absolute, but they depend on the exponent a of Theorem 1; say so.

*[notes_N.md, lines 55–58]*

*Claim.* If f° ∈ A_R and Exc does not happen, then F° ∈ A_{R−1}, or F°+3σφh_z ∈ A_R for some z ∈ 𝒵, σ = ±1.
*Case 1: the family 𝔾_s has no event.* By (iii) it does not have tangencies at both radii R and R−1. If it has none at R, then F° ∈ A_R ⊂ A_{R−1} by (T). If it has none at R−1, then f° ∈ A_R ⊂ A_{R−1} gives F° ∈ A_{R−1} by (T).
*Case 2: there is an event (s₁,q₁).* By (i) and (ii) d < |q₁| < R−2ρ₁, and H = ∇²𝔾_{s₁}(q₁) has two eigenvalues of modulus ≥ λ. Take z ∈ 𝒵 with |z−q₁| ≤ ½c₅d³, so h_z ≥ ½ on B₁ = B(q₁,ρ₁). Let g_{s,κ} = 𝔾_s+σκφh_z, 0 ≤ s ≤ 1, 0 ≤ κ ≤ 3. In C⁴(D_{2R}) all these functions differ from F° by at most w, and from 𝔾_{s₁} by at most 2w. On B₁ we have |∇²g_{s,κ}−H| ≤ CRρ₁+2w ≤ λ/4 and |∇g_{s,κ}(q₁)| ≤ 2w ≪ λρ₁; so g_{s,κ} has exactly one critical point q(s,κ) in B₁. Let v(s,κ) = g_{s,κ}(q(s,κ)). Then ∂_κv = σφh_z(q(s,κ)), so σ∂_κv ≥ φ/2, and |∂_sv| = |e(q(s,κ))| ≤ φ. Almost surely v(1,0) ≠ 0, since f° has no critical zero except o; *let σ be the sign of v(1,0)*. Then σv(1,κ) > 0 for 0 ≤ κ ≤ 3, σv(1,3) ≥ 3φ/2, and σv(s,3) ≥ φ/2 > 0 for 0 ≤ s ≤ 1. Now follow the path (s,κ): (1,0) → (1,3) → (0,3), from f° to F°+3σφh_z. It has no event in B₁. An event outside B₁, or a tangency at radius R, would be at a point q′ which is nearly critical in the sense of (iii), with |q′−q₁| ≥ ρ₁; this is excluded by (iii) if |q′| ≥ d₂, and by (iv) if |q′| < d₂. So (T) gives F°+3σφh_z ∈ A_R. ∎(Claim)
*End of Step 3.* F°+3σφh_z arises from F° by a shift of (a_k,b_k)_{k≥3} by a vector of length η ≤ Cφd^{−3} ≤ n^{−1}; the weight ½(a₂²+b₂²) is not touched. By the Cameron–Martin formula μ(F°+3σφh_z ∈ A_R) = E_μ[1{F° ∈ A_R}e^{ηξ−η²/2}] ≤ 3π₄(R)+e^{−n}, ξ standard normal. Sum over the ≲ 1 pairs (z,σ). ∎

## 5. Proof of Theorem 4

*[notes_N.md, lines 60–62]*

**Proof of Theorem 4.** Let n be even. By Steps 1 and 3 cn^{−2} ≤ π₄^{(n)}(R) ≤ n^{Cc₁}π₄(R−1)+n^{−2−c₁}; so π₄(n^{c₁}−1) ≥ n^{−2−Cc₁} for all large even n. As π₄ decreases, π₄(ρ) ≥ cρ^{−C₂} for all ρ ≥ 1. For f_n with any n (even or odd) and ρ ≤ n^{c₂} the simple coupling is enough: the mean number of events of 𝔾_s in D_{ρ+1} and of tangencies at radius ρ+1 is ≲ φ ≤ n^{−1}; without them F° ∈ A_{ρ+1} implies f° ∈ A_{ρ+1} ⊂ A_ρ. So
(4) π₄^{(n)}(ρ) ≥ π₄(ρ+1)−n^{−1}, and in the same way π₄^{(n)}(ρ) ≤ π₄(ρ−1)+n^{−1}, 2 ≤ ρ ≤ n^{c₂};
take c₂C₂ < ½. ∎

## 6. Proof of Theorem 5

*[notes_N.md, lines 64–69]*

**Proof of Theorem 5.** Let a be the exponent of Theorem 1 for the plane wave, C′ = max((C₂+1)/a, 2C₂+2), R₁ = 2n^β+2, R₂ = R₁^{C′}, h = R₂^{−2}; β₀ is so small that R₂+1 ≤ n^{c₂} and R₁^{C₂+1} ≤ n^{1/2} for large n. By (4) and Theorems 1 and 4, for large n
(5) π₄^{(n)}(R₁) ≥ cR₁^{−C₂}, π₄^{(n)}(R₂) ≤ ½π₄^{(n)}(R₁), R₂^{−1/2} ≤ R₁^{−1}π₄^{(n)}(R₁)/c.
*(a) At the level 0.* Let 𝒟 be the event that f° ∈ A_{R₁} and that the two positive sectors at o are joined in {f°>0}∩D_{R₂}. By (5) and the symmetry f ↦ −f, μ(𝒟) ≥ ¼π₄^{(n)}(R₁). On 𝒟 there is a Jordan curve J ⊂ D_{R₂} through o with f° > 0 on J∖{o}; exactly one of the two negative sectors at o lies inside J. The nodal half-line that leaves o along this sector stays inside J, and since o is the only critical zero, it returns to o; call this closed nodal curve ℓ. It leaves D_{R₁} before it returns: next to ℓ the function f° has one sign on each side, so a return inside D_{R₁} would join, along one of the two sides of ℓ, two different sectors of the same sign inside D_{R₁}, against f° ∈ A_{R₁}. So ℓ meets every circle |x| = ρ, 0 < ρ < R₁.
*(b) At a level τ ∈ (0,h).* Let P_o = P(o,·) be the covariance function, g_τ = f°+τP_o. For small τ > 0 the bridge at o is open in {g_τ>0}, and ℓ becomes a closed nodal curve γ of g_τ in D_{R₂} (it stays inside J). It meets the circles of radius 1 and R₁−1. All this persists up to a given τ < h if the family g_{τ′}, 0 < τ′ ≤ τ, has no critical zero in D_{R₂} and no tangency at the radii 1, R₁−1, R₂. The mean number of these exceptions is computed as in (i), now with the speed |P_o(q)| ≤ C(1+|q|)^{−1/2}: it is at most Ch(∫₀¹r^{2+2−5+1}dr+∫₁^{R₂}r^{−1/2}r dr+R₂) ≤ ChR₂^{3/2} = CR₂^{−1/2} ≤ ⅛π₄^{(n)}(R₁). (Near o the conditions are f°(q) = −τ′P_o(q), ∇f°(q) = −τ′∇P_o(q); with u = τ′/r³ this changes the integrand r⁰ into at most C(1+u)⁴e^{−cu²}, which is bounded.) So for every τ ∈ (0,h), with μ-probability at least ⅛π₄^{(n)}(R₁), g_τ has the property
𝒦: a nodal component γ ⊂ D_{R₂} meets the circles |x| = 1 and |x| = R₁−1; so R₁−2 ≤ diam γ ≤ 2R₂.
*(c) Counting.* For a critical point x of f with f(x) = τ one has f = f^{(x)}+τP_x, where f^{(x)} = f−f(x)P_x is independent of f(x) and has at x the same gradient and, up to O(τ²), the same Hessian determinant as f. So by the Kac–Rice formula and (b) the mean number 𝒩 of critical points x of f on the sphere with 0 < f(x) < h and with the property 𝒦 (about x) satisfies 𝒩 ≥ cn²h·π₄^{(n)}(R₁). On the other hand cover the sphere by C(n/R₂)² discs B_j of radius R₂, and let X_j be the number of critical points in B_j with |f| < h. Then E X_j² ≤ C(hR₂²+(hR₂²)²) ≤ C. Let p be the probability that the concentric disc 2B_j of radius 2R₂ contains a nodal component of diameter ≥ R₁−2. By the Cauchy–Schwarz inequality 𝒩 ≤ Σ_j(E X_j²)^{1/2}p^{1/2} ≤ C(n/R₂)²p^{1/2}. Since h = R₂^{−2}, p ≥ cπ₄^{(n)}(R₁)² ≥ cR₁^{−2C₂}. There are at least c(n/R₂)² disjoint discs of radius 2R₂; so the mean number of nodal components with diameter between R₁−2 and 4R₂ (unit 1/N) is at least c(n/R₂)²R₁^{−2C₂} ≥ n^{2−C_*β}, C_* = 2C′+2C₂+1. ∎ (Plane wave: the same proof without (4).)

*Additions of the hostile reader to (b), to E X_j² ≤ C in (c), and to the level τ:*

*[notes_N.md, lines 80–82]*

- **A2 (Theorem 5 (b), next to o).** A critical zero of g_τ at q, |q| = r ≤ 1, means f°(q) = −τP_o(q), ∇f°(q) = −τ∇P_o(q), not 0. The modes 2 and 3 give a₂ ≈ −24τ/r², a₃ ≈ 96τ/r³ (without the factor √2), so the density is ≤ Cr^{−5}exp(−cτ²/r⁶) (computed for the plane wave: exponent 2304τ²/r⁶). The conditional means of a₂, b₂, ∇²g_τ(q) are O(τ/r²) = r·O(u), u = τ/r³, the deviations O(r). So weight times determinant is ≤ Cr⁴(1+u)⁴ and the integrand is ≤ C(1+u)⁴e^{−cu²}·r^{4−5+1} ≤ C, and the count is Ch, as claimed.
- **A3 (E X_j² ≤ C).** E X_j = ChR₂² = C. Pairs at distance ≥ 1: bounded density of (f,∇f)(x),(f,∇f)(y), so C(hR₂²)². Pairs at distance r ≤ 1 with values s, s′ ∈ (−h,h): the density is ≤ Cr^{−5}exp(−c(s−s′)²/r⁶); with both gradients 0 the Hessians have the entries f₁₁, f₁₂ = O(r), f₂₂ = O(r+h), so |det·det| ≤ Cr²(r+h)². Hence K₂(r) ≤ Cr^{−3}(r+h)²·h·min(h,r³), and ∫₀¹K₂(r)r dr ≤ Ch². So E X_j(X_j−1) ≤ C(hR₂²)²+Ch²R₂² ≤ C. Own numbers: ∫K₂·2πr dr over 0.02 ≤ r ≤ 1 is 0.012h², 0.019h², 0.018h² for h = 10⁻², 10⁻³, 10⁻⁴ (sampling); std of f(y)−f(x) given both gradients 0 is 0.0147r³.
- **A4 (level τ).** ∇P_x(x) = 0 and ∇²P_x(x) is a multiple of the identity, −(½+O(1/n))I. H₀ = ∇²f^{(x)}(x) is trace free, so det(∇²f(x)) = det H₀+(½+O(1/n))²τ². Given ∇f(x) = 0, f^{(x)} is independent of f(x) and has, with the weight |det H₀|, the law of f° under μ.

## 7. Checks, credit, and what the result does not give

*[notes_N.md, lines 71–73]*

**What was checked.** Steps 1–3 and (a)–(c) were derived twice; I tried to break Step 3 at these places: (1) one near-critical point (the objection that the coupling error is larger than n^{−2} is right; it is met by the repair, and only pairs are excluded); (2) near-critical points close to o (count (i): the factor d³); (3) the shift must not touch the modes 0, 1, 2 (otherwise the Palm law changes); (4) the sizes of the shift near o and the circular choice of d, w (w is used only in the count (iii) of pairs, where there is room n^{−2+Cc₁}); (5) tangencies at the boundary of the disc have probability about φR ≫ n^{−2} (hence the two radii R and R−1); (6) the order of the constants: C₃, d, λ, ρ₁, 𝒵, w, d₂, C₆, then c₁. Small numerical checks only: Step 2 (above), and the topological statement of Step 1 on a grid (exactly one sign joins antipodal points: 80 of 80 samples for n = 4, 45 times the sign +; 12 of 12 for n = 6). *Points for the audit:* (D); the conditional variances in (i); Theorem 1 for the plane wave.
**Credit.** The path from f to an independent copy and the Kac–Rice formula for its pivotal saddles are the usual proof of covariance formulas (Beliaev–Muirhead–Rivera, Ann. Probab. 2020); joining crossings, Cameron–Martin shifts and the angular coupling are standard. New as far as I can tell: the use of the projective plane for a lower bound of the four-arm probability, and the repair argument, which gives a multiplicative comparison of two mutually singular fields.
**What this does not give.** (1) M_α(n) with diameters in [n^{−α},2n^{−α}] for every fixed α: only one dyadic scale (possibly depending on n) in each window [n^{−1+β},n^{−1+C_*β}], with at least n^{2−C_*β}/(C log n) components. (2) α far from 1: one needs π₄(R₂) ≤ ½π₄(R₁) for R₁ = n^{1−α} and some R₂ ≤ n^{1−ε}, and this follows from Theorems 1 and 4 only for C₂(1−α) < a. (3) The exponent: a and C₂ are far from each other (percolation: both 5/4).

*[notes_N.md, line 77]*

He derived every step again and could not break the proof. The text is short at four places; these are his arguments. None changes a statement or an exponent.

*[notes_N.md, lines 87–88]*

*Test of the repair in Step 3, Case 2* (plane wave; finished at 19:07 PT; evidence only, the claim is proved by hand). *Targeted:* fields with a critical zero at a random point P that decides whether the sectors are joined, and no other critical point with a value that small: 198 cases; the shift 3σφh_P with the sign σ of the text repairs all 198, the opposite sign none. *Without selection:* in 34 of 4118 cases the property is lost; 33 of them have two or more points with small values, which the proof puts into the exceptional set, and the remaining one is repaired. A first run with the radius 5 says nothing, because two sectors are practically never joined there.
*Constants:* C_* and β₀ are absolute; they depend on the exponent a of Theorem 1. The exponents in (D) come from Łojasiewicz's inequality, so no constant is explicit.

Status in the notes and in the report:

*[notes_N.md, line 9]*

**Status.** Three readers. The author derived the steps twice; the coordinator of the search derived every step again (29 December, 18:05 PT), with own arguments for Steps 1–3 and for (a)–(c); a hostile reader derived everything again, tested Steps 1 and 2 numerically and could not break the proof (18:29 PT). His additions are at the end. Theorem 5 uses Theorem 1 of `notes_K.md` (which had its own hostile check) for the plane wave. Not audited by the project.

*[report.md, line 571]*

**What it settles, and what not.** The first lower bound without a hypothesis that tends to infinity, for α close to 1, in the version "diameter at least n^{−α}" (and in a window [n^{−α}, n^{−1+C_*(1−α)}]). *Open:* α far from 1; the window [n^{−α},2n^{−α}] for each fixed α; explicit constants (C_* is large and not explicit); the expected order n^{2α}. By-product: (1) is a lower bound for macroscopic four-arm events without any information on crossings.

*[report.md, line 573]*

**Status.** Three readers: the author, twice; I derived every step again (18:05 PT); a hostile reader derived everything again and could not break the proof (18:29 PT). He supplied four short arguments (Gram determinants for close and for distant points; the exceptions next to the saddle at a level τ > 0; the second moment of the number of critical points; the Palm law at the level τ), now at the end of `notes_N.md`, and tested step (1) on triangulations: 227 changes of the sign along random paths for n = 6, 8, 10, none of them at a saddle without four arms. The repair in step (2) worked in all 199 usable cases of a numerical test for the plane wave (finished at 19:07 PT). Theorem 5 uses the upper bound of 1.20 (Theorem 1 there); Theorem 4 does not. Not audited by the project.
