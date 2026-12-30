Curated by Paata Ivanisvili

# N091, first bound: blind reconstruction (level 1)

Started Wednesday 30 December 2026, 00:52 PT (file created Tuesday 29 December, 23:05 PT). STATE: FINAL (Wednesday 30 December 2026, 01:11 PT; all sections re-read once by the author, no independent check). Only the statements file was opened (none of the other n091 files in the exchange folder); no help on level 2 was asked.

## 0. Verdicts

| Statement | Verdict |
|---|---|
| Theorem 4(a) (π₄^F(ρ) ≥ cρ^{−C₂}) | PROVED (Section 3) |
| Theorem 4(b) (sphere, all n ≥ n₀, 1 ≤ ρ ≤ n^{c₂}) | PROVED (Section 4) |
| Theorem 4(c) (n even: 𝐏_x(A_r) ≥ cn^{−2}, r < π/2) | PROVED (Section 1), for every even n ≥ 2 |
| Theorem 5(a), 5(b) | PROVED (Section 5), using Theorem 4 and the upper bound π₄(ρ) ≤ Cρ^{−a} (Theorem 1 of the N096 statements, which I proved in `n096_variance_blind_reconstruction.md`; without it Section 5 is only conditional) |

**Ideas.** *4(c):* for even n, f lives on ℝP², where exactly one of {f>0}, {f<0} contains a non-contractible closed curve. On the path cos θ f+sin θ f′ from f to −f this sign changes, and it can change only at a zero saddle with four arms to every distance < π/2; the Kac–Rice formula counts these saddles. *4(a):* write the fields on the sphere (even n = ρ^{C₇}) and in the plane with the same Gaussian coefficients; in B(0,3ρ) they differ by ρ^Cn^{−2} (the terms of order 1/n cancel in the units 1/√(n(n+1))). This is of the same order as the bound cn^{−2}, so coupling alone is not enough; one step of finite energy (moving the value of the only other near-zero saddle away from 0) removes the difference. *4(b):* coupling with the plane. *5:* a zero saddle that has four arms to distance R but not to R^{C₈} carries a closed nodal arc of diameter between R and 2R^{C₈}; saddles with small non-zero values give true components.

**Published results used.** Kac–Rice formula (Adler–Taylor, *Random Fields and Geometry*, Ch. 11–12; Azaïs–Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Ch. 6); Laplace's integral for the Legendre functions; van der Corput's lemma; Łojasiewicz's inequality for real-analytic functions on compact sets; interior elliptic estimates; the isotopy lemma for regular level sets; topology of closed curves in ℝP². *Numerics:* one small test of Lemma 2.1 (k = 0, 2, 5; r = 3, 8; n = 40, 80, 160): n²(R_k−J_k) is constant up to 2 %.

## 1. Theorem 4(c)

Let n be even, so f(−x) = f(x) for f ∈ H_n (spherical harmonics of degree n), and f is a function on ℝP² = S²/±.

**Lemma 1.1.** Let 0 be a regular value of f ∈ H_n. Then exactly one of the open sets {f>0}, {f<0} ⊂ ℝP² contains a closed curve that is not contractible in ℝP². Let ς(f) = +1 or −1 be its sign; ς(−f) = −ς(f).
*Proof.* Not both, since two non-contractible closed curves in ℝP² intersect (the intersection form on H₁(ℝP²;ℤ/2) is non-zero). The nodal set in ℝP² is a finite union of disjoint smooth circles. f changes its sign across each of them, so they are two-sided; a two-sided simple closed curve in ℝP² bounds a disc. The complement of the maximal ones among these discs is connected, f has no zeros there, and it contains a non-contractible curve. ∎

**Lemma 1.2.** Let (f_s) be a C¹ path in H_n such that for s ≠ s₀ near s₀ zero is a regular value of f_s, and f_{s₀} has exactly one pair ±x of singular zeros, non-degenerate saddles, ∂_sf_s(x) ≠ 0 at s₀. If ς(f_{s₀−}) ≠ ς(f_{s₀+}), then for f = f_{s₀} the event A_r(x) holds for every r < π/2.
*Proof.* Neither {f>0} nor {f<0} contains a non-contractible closed curve: such a curve is compact and would persist for s on both sides of s₀. One of the signs, say −, is ς before and + after s₀ (or the converse). So for s near s₀ on one side there is a non-contractible closed curve in {f_s<0}, on the other side one in {f_s>0}. Letting s → s₀ (outside a small disc at x the sets {f_s<0} are isotopic to {f<0}) we get non-contractible closed curves in {f<0}∪{x} and in {f>0}∪{x}. Cut the first one at its passages through x. Pieces which leave and re-enter x through the same negative sector are homotopic to closed curves in {f<0}, so they are contractible. Hence there is a curve γ⁻ in {f<0} leaving x through one negative sector and returning through the other, with γ⁻∪{x} non-contractible; its lift to S² joins x to −x. In the same way γ⁺ for the positive sectors.
Suppose that A_r(x) fails, r < π/2, e.g. that the positive sectors at x are joined by a path Γ in {f>0}∩B(x,r) ⊂ S². The Jordan curve Γ∪{x} separates the two negative sectors in the disc B(x,r); one of them lies in its interior W ⊂ B(x,r). One of the two lifts of γ⁻ to S² (they join x and −x) has its end at x in this sector; it stays in {f<0}, so it cannot cross Γ∪{x} and stays in W. But its other end is −x ∉ B(x,r), a contradiction. If the negative sectors are joined, use γ⁺. ∎

**Proof of (c).** Let f, f′ be independent copies of f_n, f_θ := cos θ f+sin θ f′, 0 ≤ θ ≤ π; f_π = −f₀. Almost surely the hypothesis of Lemma 1.2 holds at every θ at which 0 is not a regular value, and there are finitely many such θ (the equations f_θ(x) = 0, ∇f_θ(x) = 0 in (x,θ) have only non-degenerate solutions, and no two different pairs ±x, ±x′ belong to the same θ: dimension count, Bulinskaya's lemma; a zero critical point has trace ∇²f = 0, so it is a saddle). Since ς(f_π) = −ς(f₀), there is at least one instant of Lemma 1.2 with a change of ς. Put A := ∩_{r<π/2}A_r(x). By the Kac–Rice formula for the three equations in (x,θ) ∈ S²×[0,π] (Jacobian |∂_θf_θ(x)·det∇²f_θ(x)|)
 2 ≤ E#{(x,θ)} = ∫₀^πdθ∫_{S²}dx p_{(f_θ,∇f_θ)(x)}(0,0)E[|∂_θf_θ(x)||det∇²f_θ(x)|1_A | f_θ(x) = 0, ∇f_θ(x) = 0].
∂_θf_θ is independent of f_θ and has the law of f_n, so E|∂_θf_θ(x)| = (2/π)^{1/2}, and the right side equals π·4π·(2/π)^{1/2}·p(0,0)E[|det∇²f(x)| | f(x)=0,∇f(x)=0]·𝐏_x^{(n)}(A) ≤ Cn²·𝐏_x^{(n)}(A) (p(0,0) ≤ Cn^{−2}, the Hessian is of order n²). So 𝐏_x^{(n)}(A) ≥ cn^{−2}. ∎ (Theorem 4(c), for every even n ≥ 2.)

## 2. The fields on the sphere and in the plane with the same coefficients

Units: N := (n(n+1))^{1/2}, r = NΘ. (A radius ρ/n is ρ(1+1/n)^{1/2} in these units.) Polar coordinates (r,φ) about the fixed point x = 0. Let e_k^{(n)}(p) = R_{|k|}(r)·t_k(φ), |k| ≤ n, t_k = √2 cos kφ (k>0), 1 (k=0), √2 sin|k|φ (k<0), be the basis of H_n adapted to x with Σ_ke_k² = 1 (R_k > 0 for small r), and e_k^∞ = J_{|k|}(r)t_k(φ). f_n = Σξ_ke_k^{(n)}, F = Σξ_ke_k^∞, ξ_k independent N(0,1).
f(0) = 0, ∇f(0) = 0 means ξ₀ = ξ_{±1} = 0, and then |det∇²f(0)| = const·(ξ₂²+ξ_{−2}²). Let P⁰ be the law of (ξ_k)_{|k|≥2}, and P* := ½(ξ₂²+ξ_{−2}²)P⁰. Then for u_n(ξ) := Σ_{|k|≥2}ξ_ke_k^{(n)}, u_∞(ξ) := Σ_{|k|≥2}ξ_ke_k^∞:
 (2.1) under P*, u_n has the law 𝐏_x^{(n)} and u_∞ has the law 𝐏_0^F.
We regard both as functions on discs B(0,·) ⊂ ℝ² (normal coordinates), and put w := u_∞−u_n, u_s := u_n+sw, 0 ≤ s ≤ 1.

**Lemma 2.1.** There is an absolute C₀ such that for ρ ≥ 1, Λ := ρ+log n, Λ^{C₀} ≤ n and δ := Λ^{C₀}n^{−2} the event 𝒲 := {|w| ≤ δ and |u_s| ≤ Λ^{C₀} in C⁴(B(0,3ρ)), for all s} has P*(𝒲^c) ≤ n^{−10}.
*Proof.* Put Q := 100Λ. *(i) Large k.* For r ≤ 4ρ, |k| > Q: |R_k|, |J_k| ≤ Ce^{−|k|/2}, since R_k² ≤ (1/π)∫P_n(1−2 sin²(Θ)sin²(α/2))cos kα dα, and the shift α → α+2i gives ≤ Ce^{−2|k|+6r} (power series of P_n: |P_n(1−2s)| ≤ Σ_j(n(n+1)|s|)^j/(j!)² ≤ exp(2N|s|^{1/2})); the same with J₀(2r sin(α/2)). Derivatives by elliptic estimates.
*(ii) k ≤ Q, sup norm.* Laplace's formula: R_k(r) = γ_{n,k}^{−1}i^k(1/π)∫₀^π(cos Θ−i sin Θ cos ψ)^n cos kψ dψ, γ_{n,k} = n!/((n−k)!(n+k)!)^{1/2} (the integral is a spherical harmonic of degree n with the angular dependence of e_k; compare the terms r^k at 0); J_k(r) = i^k(1/π)∫₀^πe^{−ir cos ψ}cos kψ dψ. The function g(z) = log(cos z−i cos ψ sin z) has g(0) = 0, g′(0) = −i cos ψ, g″(0) = −sin²ψ; with Θ = r/N, nΘ = r(1−1/(2n))+O(rn^{−2}):
 (cos Θ−i sin Θ cos ψ)^n = e^{−ir cos ψ}(1+A/n)+O(Λ^Cn^{−2}), A = ½(ir cos ψ−r²sin²ψ), and Ae^{−ir cos ψ} = ½(d²/dψ²)e^{−ir cos ψ}.
Integrating twice by parts, (1/π)∫Ae^{−ir cos ψ}cos kψ dψ = −(k²/2)(1/π)∫e^{−ir cos ψ}cos kψ dψ. As γ_{n,k}^{−1} = 1+k²/(2n)+O(k⁴n^{−2}), the terms of order 1/n cancel: |R_k−J_k| ≤ Λ^Cn^{−2} for r ≤ 4ρ.
*(iii) Derivatives.* In the normal coordinates the Laplacian of the sphere (radius N) is Δ+N^{−2}(b₁(r²/N²)r∂_r+b₂(r²/N²)∂_φ²) with smooth b₁, b₂, and r∂_r, ∂_φ² are smooth differential operators in the plane. So w_k := e_k^∞−e_k^{(n)} satisfies (Δ+1)w_k = G_k with G_k = O(Λ^Cn^{−2}) with all derivatives (those of e_k^{(n)} are bounded: Σ_ke_k² = 1, elliptic estimates). Interior elliptic estimates and (ii) give |w_k| ≤ Λ^Cn^{−2} in C⁴(B(0,3ρ)).
Now sum over k; |ξ_k| ≤ Λ+|k|^{1/2} for all k up to probability e^{−cΛ²} ≤ n^{−11}. ∎
Note: w(0) = 0, ∇w(0) = 0, ∇²w(0) = O(n^{−2})∇²u_n(0), and Δu_s = −u_s+O(δ); at distance |y| ≤ 1 from 0 even Δu_s(y) = −u_s(y)+O(Λ^Cn^{−2}|y|).

## 3. Theorem 4(a)

"u ∈ A_r" means that u has a non-degenerate zero saddle at 0 and A_r(0) holds for u. C, c are absolute.

**Lemma 3.1 (densities).** Consider the laws P⁰ (Section 2).
(a) For 0 < |y| ≤ 1 the density of (u_s,∇u_s)(y) is ≤ C|y|^{−5}; for 1 ≤ |y| ≤ 3ρ it is ≤ C.
(b) Let 0, y, p ∈ B(0,3ρ) have mutual distances ≥ r₁, Λ^{−C₁} ≤ r₁ ≤ 1, Λ^{C₂} ≤ n (C₂ depends on C₁). Then the variables ∇²u_s(0), (u_s,∇u_s,∇²u_s)(y), (u_s,∇u_s,∇²u_s)(p) (Hessians without their traces) have a joint density ≤ r₁^{−C}; the same for each group of them, also conditionally on others.
*Proof.* First for F (without conditioning at 0). The Gaussian space of F is L²(S¹,dψ/2π), F(x) ↔ e^{iω·x}. Let W be the jets of order ≤ 2 (Hessians without trace) at 0, y, p. By the argument of analytic continuation ω = (cos z, sin z), Im z → ±∞, exponentials with polynomial coefficients at distinct points are linearly independent on S¹; so Cov(W) > 0 for distinct points.
 *Claim:* Cov(W) ≥ cr₁^C. If all distances are ≤ D₂, det Cov(W) is a real-analytic function of (y,p) on a compact set that vanishes only if points coincide; the claim is Łojasiewicz's inequality. If not, one point has distance ≥ D₂/2 from the two others. If these two have a distance ≥ D₁, all cross-covariances are ≤ CD₁^{−1/2}, and the claim is clear for large D₁. Let their distance be r ≤ D₁. By invariance the span of their jets is E_r = span{ω^α, e^{ir cos ψ}ω^α: |α| ≤ 2 mod trace}, 10 functions, entire in r, independent for r > 0. Hence (elementary divisors over the ring of convergent power series in r) E_r has for 0 < r ≤ D₁ a basis which is bounded in C²(S¹) and has a Gram matrix ≥ c(D₁). So the unit vectors of E_r are bounded in C²(S¹), and by van der Corput's lemma their covariances with the normalized jets at the third point are ≤ C(D₁)D₂^{−1/2} ≤ 1/4 for D₂ = D₂(D₁). So the claim follows from the two-point case (the same argument, or the first case).
 For u_s: by (2.1), Lemma 2.1 the covariances differ from those of F by ≤ Λ^Cn^{−2}, which is < ½cr₁^C if Λ^{C₂} ≤ n. Conditioning on u(0) = 0, ∇u(0) = 0 gives P⁰. This proves (b).
 (a) Let e = y/|y|, s′ = |y|. Replace (u,∇u)(y) by s′^{−1}(∂_eu(y)−∂_eu(0)), s′^{−1}(∂_⊥u(y)−∂_⊥u(0)), s′^{−3}[u(y)−u(0)−(s′/2)(∂_eu(0)+∂_eu(y))]; the determinant is s′^{−5}, and for s′ → 0 the variables tend to ∂_e²u, ∂_e∂_⊥u, −∂_e³u/12 at 0, which together with (u,∇u)(0) are non-degenerate; everything is uniform for u = u_s, since u_s−F is small in C³. For |y| ≥ s₀ use the first part. ∎

**3.2 Parameters.** ρ ≥ ρ₀; n is an even integer in [ρ^{C₇},2ρ^{C₇}], so Λ ≤ 2ρ; δ = Λ^{C₀}n^{−2}. σ := ρ^{−C₃}, a := σ^{0.9}, m₀ := σ^{c₇}, r₀ := m₀², r₆ := m₀^{c₇}; ρ₁ := 1.2ρ, ρ₂ := 1.6ρ. Order of the choice: c₇ small (against the exponents C in Lemma 3.1), then C₃ large, then C₇ large. So Λ^C ≤ σ^{−c₇³}, δ ≤ σ² for the finitely many constants C which occur.
For 0 < |y| < 2ρ let p_{s,y} be the density of (u_s,∇u_s)(y) under P⁰. Under P⁰ given u_s(y) = v, ∇u_s(y) = 0 we have ξ = η+vk, where η = η^{(s,y)} has the conditional law for v = 0 and k = k_{s,y} ∈ ℓ² is deterministic. If |y| ≥ r₆, then |k| ≤ Λ^Cr₆^{−C} ≤ σ^{−0.01} (Lemma 3.1(b)), and κ := Σk_j e_j^{(s)} (the function u_s formed with k) satisfies κ(0) = 0, ∇κ(0) = 0, κ(y) = 1, ∇κ(y) = 0, |κ| ≤ σ^{−0.02} in C⁴(B(0,3ρ)). Write U := u_s(η), so u_s(η+vk) = U+vκ, U(y) = 0, ∇U(y) = 0.

**3.3 Regular configurations.** Let 0 ≤ s ≤ 1, r₆ ≤ |y| < 2ρ. *Reg* = Reg(s,y,η) is the event that 𝒲 holds for η and
 (r1) |∇²U(0)| ≥ m₀, |∇²U(y)| ≥ m₀;
 (r2) there is no p ∈ B(0,2ρ) with |p| ≥ r₀, |p−y| ≥ r₀, |U(p)| ≤ a, |∇U(p)| ≤ a;
 (r3) ||y|−ρ₂| ≥ 2r₀, and there is no z ∈ ∂B(0,ρ₂) with |U(z)| ≤ a, |∂_τU(z)| ≤ a (∂_τ tangential derivative).

**Lemma 3.2.** R_s := ∫_{|y|<2ρ}dy p_{s,y}(0,0)E⁰[½(η₂²+η_{−2}²)|det∇²U(y)|·1_𝒲(η)·(1{|y|<r₆}+1{|y|≥r₆, Reg fails})] ≤ σ^{c₉}, c₉ := c₇²/2.
*Proof.* *|y| < r₆:* on 𝒲, ∇U(0) = ∇U(y) = 0 gives |∇²U(0)y| ≤ Λ^C|y|²; ∇²U(0) has trace 0, so |∇²U(0)| ≤ Λ^C|y|, i.e. η₂²+η_{−2}² ≤ Λ^C|y|². In the same way |∇²U(y)| ≤ Λ^C|y|, because its trace is −U(y)+O(Λ^C|y|) = O(Λ^C|y|). With p_{s,y} ≤ C|y|^{−5} the integrand is ≤ Λ^C|y|^{−1}; contribution ≤ Λ^Cr₆.
*|y| ≥ r₆:* all densities needed are ≤ Λ^Cr₀^{−C} (Lemma 3.1), and even ≤ Λ^Cr₆^{−C} for the pair 0, y. (r1) fails with conditional probability ≤ Λ^Cr₆^{−C}m₀² ≤ Λ^Cm₀. If (r2) fails at p, the inequalities |U| ≤ 2a, |∇U| ≤ 2a hold on a disc of radius Λ^{−C}a; the expected area of the points with |U|,|∇U| ≤ 2a at distance ≥ r₀/2 from 0 and y is ≤ Λ^Cr₀^{−C}a³; so the probability is ≤ Λ^Cr₀^{−C}a. In the same way for the second part of (r3) (an arc of length Λ^{−C}a, probability ≤ Λ^Cr₀^{−C}a). The set ||y|−ρ₂| < 2r₀ has area ≤ Cρr₀. Sum: ≤ Λ^C(r₆+m₀+r₀^{−C}a+r₀) ≤ σ^{c₇²/2}. ∎

**Lemma 3.3.** Let Reg(s,y,η) hold. Let Ũ = U+ψ with ψ(0) = 0, ∇ψ(0) = 0, |ψ| ≤ a/4 in C⁴(B(0,2ρ)). Then Ũ has in B(0,2ρ) exactly two critical points with |Ũ| ≤ a/2: 0 and one point ỹ ∈ B(y,r₀). Whether Ũ ∈ A_{ρ₂} depends only on (s,y,η) and on the sign of Ũ(ỹ), if Ũ(ỹ) ≠ 0.
*Proof.* By (r2) there is no such critical point outside B(0,r₀)∪B(y,r₀). In these two discs |∇²Ũ(·)−∇²U(centre)| ≤ Λ^Cr₀+a ≪ m₀, and ∇Ũ(0) = 0, |∇Ũ(y)| ≤ a ≪ m₀r₀; so there is exactly one critical point in each, a non-degenerate saddle (traces are ≤ Λ^Cr₀). Let Ũ₀, Ũ₁ be two such functions with the same sign ε at ỹ. Join them by Ũ_τ = (1−τ)Ũ₀+τŨ₁+b_τχ, χ a cut-off function (1 on B(y,r₀/2), 0 outside B(y,r₀)), where b_τ is continuous, b₀ = b₁ = 0, |b_τ| ≤ a, chosen so that the critical value near y keeps the sign ε (|b_τ||∇²χ| ≤ Car₀^{−2} ≪ m₀, so the picture in B(y,r₀) persists). By (r1)–(r3) zero is a regular value of Ũ_τ on B(0,ρ₂)∖{0} and on ∂B(0,ρ₂) for all τ, and the saddle at 0 stays non-degenerate; so there is an isotopy of B(0,ρ₂) fixing 0 that carries the sign sets of Ũ₀ to those of Ũ₁. ∎

**Proposition 3.4.** For ρ ≥ ρ₀ and n as in 3.2: P*(u_∞ ∈ A_ρ) ≥ cn^{−2}.
*Proof.* *Step 1 (finite energy).* For 0 ≤ s ≤ 1 let
 G_s := ∫_{r₆≤|y|<2ρ}dy p_{s,y}(0,0)E⁰[½(η₂²+η_{−2}²)|det∇²U(y)|1_{Reg}1{u_n(η) ∈ A_{2ρ}}]. Claim: G_s ≤ (8/σ)P*(u_∞ ∈ A_ρ).
 Fix (y,η) with Reg and u_n(η) ∈ A_{2ρ}; then u_n(η) ∈ A_{ρ₂}. u_n(η) = U−sw(η) is a function as in Lemma 3.3 (δ ≤ σ² ≪ a); let ε be the sign of its critical value near y (this value is ≠ 0 almost surely). For v ∈ ε(σ/4,σ/2) consider u_∞(η+vk) = U+vκ+(1−s)w(η+vk). As |w(η+vk)| ≤ 2δ and |vκ| ≤ σ^{0.98} ≪ a, it is as in Lemma 3.3, with a critical value v+O(δ) of sign ε near y. So u_∞(η+vk) ∈ A_{ρ₂} ⊂ A_ρ. Now count the critical points y of u_s = u_s(ξ), r₆ ≤ |y| < 2ρ, with σ/4 < |u_s(y)| < σ/2, Reg(s,y,ξ−u_s(y)k_{s,y}) and u_∞(ξ) ∈ A_ρ: by Lemma 3.3 (with ψ = u_s(y)κ) there is at most one. The Kac–Rice formula gives
 P*(u_∞ ∈ A_ρ) ≥ ∫dy∫_{σ/4<|v|<σ/2}dv p_{s,y}(v,0)E⁰[½((η+vk)₂²+(η+vk)_{−2}²)|det∇²(U+vκ)(y)|1_{Reg}1{u_∞(η+vk) ∈ A_ρ}].
 For |v| < σ we have p_{s,y}(v,0) = (1+o(1))p_{s,y}(0,0) (the conditional variance of u_s(y) is ≥ σ^{0.02}), and by (r1) the other two factors change by factors 1+o(1). So the right side is ≥ ½·(σ/4)G_s.
 *Step 2 (from u_n to u_∞).* Let 𝒞 be the event that u_s(y) = 0, ∇u_s(y) = 0 for some 0 < |y| < 1.7ρ, s ∈ [0,1], and 𝒯_i the event that u_s(z) = 0 = ∂_τu_s(z) for some |z| = ρ_i, s ∈ [0,1]. If 𝒞 fails and 𝒯_i fails for i = 1 or i = 2, then zero is a regular value of u_s on B(0,ρ_i)∖{0} and on ∂B(0,ρ_i) for all s, ∇²u_s(0) = (1+O(n^{−2}))∇²u_n(0) ≠ 0, and by isotopy u_n ∈ A_{ρ_i} ⇔ u_∞ ∈ A_{ρ_i}. Hence
 P*(u_n ∈ A_{2ρ}) ≤ P*(u_∞ ∈ A_ρ)+P*(𝒲^c)+P*(𝒲∩𝒯₁∩𝒯₂)+P*(𝒲∩𝒞, u_n ∈ A_{2ρ}).
 *𝒯₁∩𝒯₂:* Kac–Rice for the four equations in (z₁,s₁,z₂,s₂); the Jacobian is |w(z₁)w(z₂)∂_τ²u_{s₁}(z₁)∂_τ²u_{s₂}(z₂)| ≤ Λ^Cδ² on 𝒲, the densities are ≤ C (points at distance ≥ 0.4ρ): P* ≤ Λ^Cδ².
 *𝒞:* Kac–Rice for the three equations in (y,s), with the Jacobian |w(y)det∇²u_s(y)|, |w(y)| ≤ δ on 𝒲:
 P*(𝒲∩𝒞, u_n ∈ A_{2ρ}) ≤ δ∫₀¹(G_s+R_s)ds ≤ δ(8/σ)P*(u_∞ ∈ A_ρ)+δσ^{c₉}.
 *Step 3.* By Theorem 4(c) and (2.1), P*(u_n ∈ A_{2ρ}) ≥ c₄n^{−2} with an absolute c₄ (2ρ < n; the radius 2ρ in units 1/N is < π/2). Since 8δ/σ ≤ 1,
 c₄n^{−2} ≤ 2P*(u_∞ ∈ A_ρ)+n^{−10}+Λ^Cδ²+δσ^{c₉}.
 Here δσ^{c₉} = Λ^{C₀}σ^{c₉}n^{−2} ≤ ¼c₄n^{−2}, because σ^{c₉} = ρ^{−C₃c₉} and C₃ is large (this is where the rate n^{−2} in Lemma 2.1 is needed); Λ^Cδ² ≤ ¼c₄n^{−2}, because C₇ is large. So P*(u_∞ ∈ A_ρ) ≥ ⅛c₄n^{−2}. ∎

**Proof of Theorem 4(a).** By (2.1), π₄^F(ρ) = P*(u_∞ ∈ A_ρ) ≥ cn^{−2} ≥ c′ρ^{−2C₇} for ρ ≥ ρ₀ (choose an even n ∈ [ρ^{C₇},2ρ^{C₇}]). For 1 ≤ ρ ≤ ρ₀ use π₄^F(ρ) ≥ π₄^F(ρ₀) > 0. So (a) holds with C₂ = 2C₇. ∎

## 4. Theorem 4(b)

Let 1 ≤ ρ ≤ n^{c₂}, n ≥ n₀ (even or odd), Λ = ρ+log n, δ = Λ^{C₀}n^{−2}, ρ′ := 1.1ρ. As in Step 2 with u_n and u_∞ exchanged,
 P*(u_∞ ∈ A_{2ρ′}) ≤ P*(u_n ∈ A_{ρ′})+P*(𝒲^c)+P*(𝒲∩𝒞)+P*(𝒲∩𝒯₂) (ρ_i formed with ρ′),
and by Kac–Rice P*(𝒲∩𝒞) ≤ δ∫ds∫_{|y|<1.7ρ′}dy p_{s,y}(0,0)E⁰[½(η₂²+η_{−2}²)|det∇²U(y)|1_𝒲] ≤ δΛ^C (for |y| ≤ 1 the integrand is ≤ Λ^C|y|^{−1}, see Lemma 3.2; for |y| ≥ 1 it is ≤ Λ^C), P*(𝒲∩𝒯₂) ≤ δΛ^C. So
 π₄^{(n)}(ρ) ≥ P*(u_n ∈ A_{ρ′}) ≥ π₄^F(2.2ρ)−Λ^Cn^{−2}−n^{−10} ≥ c(2.2ρ)^{−C₂}−(ρ+log n)^Cn^{−2} ≥ c′ρ^{−C₂},
if c₂ is small (C₂c₂+Cc₂ < 1) and n ≥ n₀. (Radius ρ/n = ρ(1+1/n)^{1/2} ≤ ρ′ in units 1/N.) ∎

## 5. Theorem 5

**Input.** Besides Theorem 4 we use the upper bound (Theorem 1 of the N096 statements; I proved it in `n096_variance_blind_reconstruction.md`, Section 2, with a = 1/2000, κ₀ = 1/10): there are absolute a > 0, C, κ₀ > 0 with
 (5.1) π₄^F(ρ) ≤ Cρ^{−a} (ρ ≥ 1), π₄^{(n)}(ρ) ≤ Cρ^{−a} (n ≥ 2, 1 ≤ ρ ≤ κ₀n).
𝔽 denotes F on M = ℝ², or f_n on the sphere M of radius n (units 1/n, distance d = nΘ), K its covariance; |∇^i∇^jK| ≤ C(1+d)^{−1/2} for d ≤ 1.7n, and the density of (𝔽,∇𝔽)(p) given 𝔽(x) = 0, ∇𝔽(x) = 0 is ≤ C max(1,d(x,p)^{−5}) for d(x,p) ≤ n (n ≥ n₀).
Parameters: R ≥ R₀, C₈ := 2+2C₂/a, L := R^{C₈}; for f_n we assume R ≤ n^{c₂}, L ≤ n^{1/2}. By Theorem 4 and (5.1)
 (5.2) 𝐏_x(A_R(x)∖A_L(x)) ≥ cR^{−C₂}−CL^{−a} ≥ c₅R^{−C₂}.

**Lemma 5.1.** Let u have a non-degenerate zero saddle at x and no other singular zero in B(x,L); let A_R(x) hold and A_L(x) fail, say the positive sectors at x are joined by a path Γ in {u>0}∩B(x,L). Then the two nodal rays at x that bound the negative sector inside the Jordan curve Γ∪{x} are the ends of one nodal arc; with x it forms a closed curve c₁ ⊂ B(x,L), and c₁ ⊄ B(x,R).
*Proof.* The nodal arc that starts with the first ray cannot cross Γ, so it stays in the interior of Γ∪{x} (contained in B(x,L)) and must return to x, by the second ray. If c₁ ⊂ B(x,R), then a path in {u>0} close to c₁ on its positive side would join the two positive sectors in B(x,R), against A_R(x). ∎
(If the negative sectors are joined, exchange the signs.)

**5.2 Regular saddles.** λ := log L, m := L^{−C₂−2}, b := m^{12}L^{−4−C₂}, τ := b². For a function u with a zero saddle at x let Reg′(x) mean: |∇^ju| ≤ λ in B(x,4L+1) for j ≤ 4; |∇²u(x)| ≥ m; there is no p ∈ B(x,4L) with d(p,x) ≥ m², |u(p)| ≤ b, |∇u(p)| ≤ b. Then
 (5.3) 𝐏_x(Reg′(x) fails) ≤ Cm²+CL²λ²m^{−10}b+negligible ≤ ½c₅R^{−C₂}
(second term: a violation at p gives the double bounds on a disc of radius cb/λ, and the densities are ≤ Cm^{−10}).
Let κ_x := K(x,·): κ_x(x) = 1, ∇κ_x(x) = 0, |κ_x| ≤ C in C⁴. Given 𝔽(x) = v, ∇𝔽(x) = 0, we have 𝔽 = u+vκ_x, where u has the law of 𝔽 given 𝔽(x) = 0, ∇𝔽(x) = 0.
**Lemma 5.2.** Let u satisfy Reg′(x), A_R(x), not A_L(x), and let the positive (negative) sectors at x be joined in B(x,L). Then for 0 < v < τ (−τ < v < 0) the function u+vκ_x has a nodal component c′ ⊂ B(x,L+1) with R−1 ≤ diam c′ ≤ 2L+2, and d(x,c′) ≤ 1.
*Proof.* Positive case. Let 0 ≤ v′ ≤ v. x is a critical point of u+v′κ_x with the value v′. In B(x,m²) the Hessian is ∇²u(x)+O(λm²+τ), |∇²u(x)| ≥ m, so there the nodal set is the one of a slightly perturbed quadratic saddle; outside B(x,m²) the zeros of u+v′κ_x satisfy |∇(u+v′κ_x)| ≥ b/2, so when v′ grows from 0 to v they move by at most Cτ/b = Cb. For v′ > 0 the two rays that bound the same negative sector are joined near x. By Lemma 5.1 this closes c₁ to a nodal component c′ of u+vκ_x, contained in a small neighbourhood of c₁, and c₁∖B(x,m²) lies in a small neighbourhood of c′. ∎

**5.3 Counting.** Let D ⊂ M be open and bounded, and let 𝒳 be the set of the critical points x ∈ D of 𝔽 with 0 < |𝔽(x)| < τ such that u := 𝔽−𝔽(x)κ_x satisfies the hypothesis of Lemma 5.2 with v = 𝔽(x) of the right sign. By the Kac–Rice formula
 E|𝒳| = ∫_Ddx∫_{|v|<τ}dv p_{(𝔽,∇𝔽)(x)}(v,0)E[|det∇²(u+vκ_x)(x)|·1{hypothesis, sign}] ≥ c|D|τ(𝐏_x(A_R∖A_L)−𝐏_x(Reg′ fails)) ≥ c|D|τR^{−C₂},
since |det∇²(u+vκ_x)(x)| ≥ ½|det∇²u(x)| (m² ≫ τ) and for each u one sign of v is allowed. Each x ∈ 𝒳 gives a component c′(x) as in Lemma 5.2. *x ↦ c′(x) is injective:* if c′(x) = c′(x′), then d(x,x′) ≤ 2L+4 ≤ 4L, and u = 𝔽−𝔽(x)κ_x satisfies |u(x′)| ≤ Cτ ≤ b, |∇u(x′)| ≤ Cτ ≤ b; by Reg′(x) d(x,x′) < m²; but x is the only critical point of 𝔽 in B(x,m²). So x′ = x. Therefore
 (5.4) E#{nodal components of 𝔽 in the (L+1)-neighbourhood of D with diameter in [R−1,2L+2]} ≥ c|D|τR^{−C₂} ≥ |D|R^{−C₁₂}, C₁₂ absolute.

**Proof of Theorem 5(b).** 𝔽 = F, D = {|x| < T−L−1}. Divide (5.4) by πT² and let T → ∞ (the limit exists by stationarity: attach to each component of bounded diameter its lowest point). With R+1 instead of R: for R ≥ R₀ the mean number per unit area of components with diameter in [R,2(R+1)^{C₈}+2] ⊂ [R,R^{C_*}] is ≥ (R+1)^{−C₁₂} ≥ R^{−C_*}, for C_* := 2C₈+2C₁₂+4. ∎

**Proof of Theorem 5(a).** 𝔽 = f_n, D = M (area 4πn²), β₀ := min(c₂/2, 1/(4C₈)), 0 < β ≤ β₀, R := n^β+1. For n ≥ n₀(β): R ≥ R₀, R ≤ n^{c₂}, L = R^{C₈} ≤ n^{1/2}. By (5.4) the mean number of components with d-diameter in [n^β,2L+2] is ≥ 4πn²R^{−C₁₂} ≥ n^{2−C_*β}, and 2L+2 ≤ n^{C_*β}. The diameter in the metric Θ is n^{−1} times the d-diameter. ∎

*Consequence:* α = 1−β: the components counted have diameter ≥ n^{−α}, and their mean number is ≥ n^{2−C_*(1−α)}.

## Appendix. Working log
**Step 1 (plan; everything seems provable).**
 (c) n even: f_n lives on ℝP². Exactly one of {f>0}, {f<0} contains a non-contractible loop; call its sign ς(f), ς(−f) = −ς(f). On the path f_θ = cos θ f+sin θ f′, θ ∈ [0,π], from f to −f, ς must change; at that instant there is a zero saddle x with A_r(x) for all r < π/2. Kac–Rice for (x,θ): 1 ≤ E# = C n²·𝐏_x(…). So 𝐏_x ≥ cn^{−2}.
 (a) from (c): u_n(ξ) = Σξ_kR_k(r)trig_k, u_∞(ξ) = Σξ_kJ_k(r)trig_k with the SAME coefficients ξ (|k| ≥ 2 under 𝐏_x; the weights |det∇²| agree). In units 1/√(n(n+1)): |u_n−u_∞| ≤ δ = ρ^Cn^{−2} on B(0,3ρ). As 𝐏(A_{2ρ}(u_n)) ≥ cn^{−2} is of the same order as δ, plain coupling is not enough; use ONE step of finite energy: if a second near-zero saddle y is crossed on the way from u_n to u_∞, shift u(y) to ±(σ/4,σ/2), σ = ρ^{−C₃} ≫ δ, with the same sign: this costs only the factor δ/σ < 1. All other degenerate situations have probability ≤ δ·σ^{c}ρ^C+ρ^Cδ² ≪ n^{−2}. Result: π₄^F(ρ) ≥ c n^{−2} with n = ρ^{C₇} even.
 (b) from (a): plain coupling, error ρ^Cn^{−2} ≪ ρ^{−C₂} for ρ ≤ n^{c₂}.
 Theorem 5: π₄(R) ≥ cR^{−C₂} and π₄(L) ≤ CL^{−a} (Theorem 1 of the N096 statements, proved in my file n096_variance_blind_reconstruction.md) with L = R^{2C₂/a}: 𝐏_x(A_R∖A_L) ≥ ½cR^{−C₂}. On this event one of the two resolutions of x has a closed nodal curve through the neighbourhood of x with diameter between R and 2L. Saddles with a value in (0,τ), τ = R^{−C₉}, instead of 0: the density of such components is ≥ cτR^{−C₂}.
