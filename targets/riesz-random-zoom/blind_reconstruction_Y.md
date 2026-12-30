Curated by Paata Ivanisvili

# N052(a), N047: blind reconstruction of Theorem Y, Corollary Y' and Proposition 6

Reader: blind reconstructor (the reader who worked on N108, N027). **Level 1** (statements only; no level 2 request was needed).
Started: Wed Dec 30 01:33:10 AM PST 2026; finished: Wed Dec 30 01:58:27 AM PST 2026. Statements file: md5 83eb9845bbe49d608445ea4f77962b02.

| Claim | Result | Level | Where |
|---|---|---|---|
| Proposition 6, first part (the field F for s = d−1) | **PROVED** (boundedness of F quoted from Jaye–Nazarov I, Corollary 7.2) | 1 | Section 1 |
| Proposition 6, claim (supremum attained off the support ⇒ hyperplane) | **PROVED**, without a lower bound for the density | 1 | Section 5 |
| Theorem Y (no nice reflectionless measure ≠ 0 for d−1−η < s < d−1) | **PROVED**; η = η(d) from a compactness argument, not explicit | 1 | Sections 2 to 9 |
| Corollary Y′ (maximum principle for the same s) | **PROVED**; C = C(s,d), not explicit | 1 | Section 10 |

No statement had to be changed.

**Main idea of Theorem Y.** Suppose δ_k = d−1−s_k → 0. Normalize sup|F_k| = 1 and take a point where |F_k| ≥ 1−δ_k. By Proposition 6 μ_k looks like a plane {h = 0} there, F_k → ±e. The deviation E = ½(1−(F·e)²+|F_tan|²) ≥ 0 satisfies a degenerate elliptic equation ∂_h²E+∂_i∂_j(M_ij) = source with 0 ≤ M ≤ E, which comes from div(F⊗F−½|F|²) = F div F and from "F = 0 on μ". So E = O(δ_k) in L¹_loc, not only above the plane but also in the layer near it and below it. The source is δ_k·(−∂_h²log|h|)+o(δ_k). In the limit E_k/δ_k gives Ψ ≥ 0 on ℝ^d such that Ψ+log|h| is harmonic across the plane, hence constant by Liouville's theorem: impossible for |h| → ∞. (For s = d−1 the logarithm is absent, and planes survive.)

**Points that decide the validity:** Lemma 3(iii), (iv) (the source is O(δ), and its limit depends only on the limit of the measures; here the reflectionless property is used at all small scales); Lemma 8 (E is controlled through the layer; weights that decay polynomially, Harnack chain up to the distance δ_k^(−1/A)); 9.3 (no mass of the limit on the plane, and matching of both sides); 5.3 (double blow-up at touching balls).

**Quoted:** Jaye–Nazarov I, J. Anal. Math. 135 (2018), Corollary 7.2 (F is bounded, for every nice reflectionless measure, 0 < s < d); the scheme of Eiderman–Nazarov, arXiv:1701.04500, Theorem 2.3, for Corollary Y′; textbook facts (strong maximum principle, Hopf's barrier, Harnack, Weyl, Liouville). Everything else is proved below. The algebra (ΔK, jump of T, identity (9.1)) was also checked by computer algebra. **Not checked:** novelty; explicit constants.

Files opened: the statements file, briefs/CHECK_BRIEF.md, the statement parts of the sheets N047 and N052, Jaye–Nazarov I and II (arXiv sources), Eiderman–Nazarov arXiv:1701.04500. Nothing else of the project.

## Plan (as saved at the beginning)

Notation: δ = d−1−s, ω = |S^{d−1}|, F = field of μ (JN's function with F = 0 on μ in the regularized sense), F = ∇u, T = F⊗F − ½|F|²I.

1. *Setting.* F is bounded (JN I, Cor. 7.2). curl F = 0, div F = δ∫|x−y|^{−s−1}dμ(y) (= ωμ for δ = 0). Normalize sup|F| = 1; then μ(B(x,r)) ≤ 2^{d−1}r^s with a constant independent of s. Compactness for δ_k → 0.
2. *Stress tensor.* div T = F div F. For δ = 0 "F = 0 on μ" gives div T = 0. For δ > 0 it gives |⟨div T, X⟩| ≤ C_X δ, and for measures that converge to a plane {h=0}: δ^{−1} div T → PV(1/h)e.
3. *Proposition 6.* The component Ω of the complement with F = e is invariant under +e; at every point where a ball in Ω touches ∂Ω, two blow-ups (the second one extremal for a quotient) give a plane with F = ½κn on one side, so n = e; hence Ω is a half-space; Hopf's lemma gives the other side.
4. *Theorem Y.* Suppose δ_k → 0. Choose x_k with |F_k(x_k)| ≥ 1−δ_k. The limit is a plane (Proposition 6). With h = height, p = F·e, q = tangential part, E = ½(1−p²+|q|²) ≥ 0: ∂_h²E + ∂_{ij}(a_{ij}E) = source, 0 ≤ a ≤ 1. Harnack above the plane and this equation give E = O(δ_k) in L¹_loc, also in the layer near the plane and below it. In the limit E_k/δ_k one gets a function Ψ ≥ 0 such that Ψ + log|h| is harmonic in all of ℝ^d. By Liouville it is constant, and this contradicts Ψ ≥ 0 for large |h|.
5. *Corollary Y'.* Contradiction argument of Eiderman–Nazarov with Theorem Y in place of the theorem of Prat and Tolsa.

# Proofs

**Conventions.** d ≥ 3, 0 ≤ δ ≤ ½, s = d−1−δ (so s ≥ 3/2), K = K_s, ω = |S^{d−1}|, B(x,r) open balls. C, c > 0 depend only on d and may change; other dependences are written out. κ_δ(v) = δ|v|^{δ−d} for δ > 0, κ_0 = ω·(Dirac measure at 0). β ≥ 0 is a fixed radial C^∞ function with support in B(0,1), ∫β = 1, β_t = t^{−d}β(·/t).

Facts on K = −(s−1)^{−1}∇|v|^{1−s}: curl K = 0, div K = κ_δ in 𝒟′, |∂^αK(v)| ≤ C_α|v|^{−s−|α|}, and off 0
 ΔK(v) = −(s+1)δ·v|v|^{−s−3}. (0.1)

## 1. The field and the class 𝓡_δ^ν

**Definition.** For ν ≥ 0 let 𝓡_δ^ν be the set of pairs (μ,F): μ ≥ 0 a Borel measure with μ(B(x,r)) ≤ 2^d r^s for all balls, F: ℝ^d → ℝ^d measurable, |F| ≤ 1 a.e., such that for every ball B
 (a) F − K∗(1_Bμ) is a.e. in B equal to a C^∞ function F_B, and ∂_iF_B(x) = ∫_{ℝ^d∖B}∂_iK(x−y)dμ(y) for x ∈ B;
 (b) |∫X·F_B dμ + ½∬_{B×B}(X(x)−X(y))·K(x−y)dμ(x)dμ(y)| ≤ ν∫|X|dμ for every Lipschitz X with compact support in B.
𝓡_δ = 𝓡_δ^0. The double integral converges absolutely, since ∫_{|x−y|<r}|x−y|^{1−s}dμ(y) ≤ Cr. If (b) holds for one ball that contains supp X, then for all of them: for B ⊂ B′ we have F_B = F_{B′}+K∗(1_{B′∖B}μ) in B, and both sides change consistently. The class is invariant under translations, rotations and the dilations μ ↦ r^{−s}μ(r·), F ↦ F(r·). It contains the pairs (0, const).

Consequences of (a). In 𝒟′(ℝ^d): curl F = 0 and div F = κ_δ∗μ (≥ 0; it is in L¹_loc if δ > 0, because s+1 < d). So F = ∇u with a function u with Lipschitz constant ≤ 1. For |α| ≥ 1: |∂^αF_B| ≤ C_αr^{−|α|} on B(x_0,r/2) if B = B(x_0,r); and if ϱ = dist(x,supp μ) > 0, then F is smooth near x, |∂^αF(x)| ≤ C_αϱ^{−|α|}, and by (0.1)
 |ΔF(x)| ≤ Cδϱ^{−2}. (1.1)

**Lemma 1.** (i) Let μ ≠ 0 be nice and reflectionless for s. There is F ∈ L^∞ with (a) and with (b), ν = 0. Off supp μ, F is the limit of ∫K(x−y)χ(y/N)dμ(y)−c_N with constant vectors c_N. F is not constant. (ii) If |F| ≤ 1 and div F = κ_δ∗μ, then μ(B(x,r)) ≤ 2^{d−1}r^s. (iii) So (μ,F)/‖F‖_∞ ∈ 𝓡_δ. Moreover F = 0 a.e. on supp μ for every (μ,F) ∈ 𝓡_δ.

*Proof.* (i) Let χ ∈ C_c^∞(B(0,2)) be radial, χ = 1 on B(0,1), χ_N = χ(·/N). For Lipschitz f with compact support put L_N(f) = ½∬K(x−y)[f(x)χ_N(y)−f(y)χ_N(x)]dμdμ. If ∫f dμ = 0, then |∫K(x−y)f(y)dμ(y)| ≤ C_f|x|^{−s−1} for large |x|, so the pairing of the setting with g = χ_N is −L_N(f)+O(∫_{|x|>N}|x|^{−s−1}dμ) = −L_N(f)+O(1/N). It is 0, so L_N(f) → 0. Fix a Lipschitz φ_0 ≥ 0 with compact support and ∫φ_0dμ = 1, and c_N = L_N(φ_0). Then L_N(f)−c_N∫f dμ → 0 for all f. For N′ > N large, by symmetry c_{N′}−c_N = ∫φ_0(z)∫K(z−y)(χ_{N′}−χ_N)(y)dμ(y)dμ(z), hence F_N := K∗(χ_Nμ)−c_N satisfies F_{N′}(x)−F_N(x) = ∫φ_0(z)∫[K(x−y)−K(z−y)](χ_{N′}−χ_N)(y)dμ(y)dμ(z) = O((1+|x|)/N). So F = lim F_N exists in L¹_loc, F−F_N → 0 locally uniformly, and (a) follows. For X with compact support in B, apply the statement on L_N to the components X_i and add the i-th components: L_N(X) := ½∬K(x−y)·[X(x)χ_N(y)−X(y)χ_N(x)] satisfies L_N(X)−c_N·∫X dμ → 0. For large N split the double integral into B×B, B×B^c, B^c×B; the last two are equal, so L_N(X) = ½∬_{B×B}(X(x)−X(y))·K(x−y)+∫X(x)·∫_{B^c}K(x−y)χ_N(y)dμ(y)dμ(x). This gives (b) with ν = 0. F is, up to the sign, the function R̄_μ(1) of Jaye–Nazarov, and it is bounded: [JN I, J. Anal. Math. 135 (2018), Corollary 7.2] (for all 0 < s < d, only niceness is needed). If F were constant, then κ_δ∗μ = div F = 0 and μ = 0.

(ii) Test div F with η_ε(x) = min(1,(ϱ+ε−|x−x_0|)_+/ε): (div F)(B(x_0,ϱ)) ≤ ε^{−1}|B(x_0,ϱ+ε)∖B(x_0,ϱ)| → ωϱ^{d−1}. With ϱ = 2r: (div F)(B(x_0,2r)) ≥ ∫_{B(x_0,r)}κ_δ(B(0,r))dμ = ωr^δμ(B(x_0,r)). (iii) The first part is clear. The last statement is proved after Lemma 4. ∎

## 2. Compactness

**Lemma 2.** Let (μ_k,F_k) ∈ 𝓡_{δ_k}^{ν_k}, δ_k → δ_∞ ∈ [0,½], ν_k → 0. For a subsequence μ_k → μ vaguely, F_k → F in L¹_loc(ℝ^d), and (μ,F) ∈ 𝓡_{δ_∞}. If B(x,r)∩supp μ_k = ∅ for all large k, then F_k → F locally uniformly in B(x,r), with all derivatives.

*Proof.* The growth bound gives a vaguely convergent subsequence, and μ(B(x,r)) ≤ liminf μ_k(B(x,r)) ≤ 2^dr^{s_∞}. Let B = B(0,R) with μ(∂B) = 0. (1) K_{s_k}∗(1_Bμ_k) → K_{s_∞}∗(1_Bμ) in L¹(B): with a smooth cut-off replace K by a continuous kernel that agrees with K for |v| > ε; the error is at most μ_k(B)∫_{|v|<ε}2|v|^{−s_k}dv ≤ C_Rε^{1/2} in L¹, and for the continuous kernels the convergence is uniform on B, because 1_Bμ_k → 1_Bμ weakly. (2) On a compact subset of B the functions F_{k,B} have bounded gradients (by (a) and the growth bound), and they are bounded in L¹ because |F_k| ≤ 1. So for a subsequence they converge locally uniformly in B; the formula for ∂_iF_{k,B} passes to the limit, since the tails ∫_{|y|>M}|y|^{−s_k−1}dμ_k ≤ C/M are uniformly small. With a diagonal sequence R → ∞ we get F_k → F in L¹_loc, |F| ≤ 1, and (a) for these balls B; for a ball B′ ⊂ B put F_{B′} = F_B+K∗(1_{B∖B′}μ). (3) For (b) it suffices to consider, for a given X, one ball B with supp X ⊂ B and μ(∂B) = 0. The first integral converges by (2). In the second one the part |x−y| < ε is at most C_Xε uniformly in k, and off the diagonal the integrand is continuous on B×B and 1_Bμ_k⊗1_Bμ_k → 1_Bμ⊗1_Bμ weakly. The right side tends to 0. (4) The last statement: F_k is bounded, and its derivatives are locally bounded in B(x,r). ∎

If μ = 0 in the limit, then curl F = 0 and div F = 0, so F is a bounded harmonic field, that is, a constant.

## 3. The stress tensor

T = F⊗F−½|F|²I ∈ L^∞, T:DX = Σ T_{ij}∂_jX_i. For X Lipschitz with support in B(x_0,r) put N(X) = r‖DX‖_∞+‖X‖_∞.

**Lemma 3.** Let (μ,F) ∈ 𝓡_δ.
(i) For every radial mollifier β̃_t (β̃ ≥ 0 radial, supp β̃ ⊂ B(0,2), ∫β̃ = 1), 0 < t ≤ r and X with support in B(x_0,r): |∫X·(F∗β̃_t)dμ| ≤ C r^s(t/r)N(X), C = C(d,β̃).
(ii) If δ = 0, then div T = 0 in 𝒟′.
(iii) If δ > 0, then −∫T:DX dx = S[X] := ∫X·F(κ_δ∗μ)dx and |S[X]| ≤ Cδr^{d−1}N(X).
(iv) Let (μ_k,F_k) ∈ 𝓡_{δ_k}, δ_k > 0, δ_k → 0, μ_k → μ = (2/ω)𝓗^{d−1}|_{\{h=0\}} vaguely and F_k → F = sgn(h)e in L¹_loc, where h = x·e, |e| = 1. Then δ_k^{−1}S_k[X] → PV∫(X·e)h^{−1}dx for every Lipschitz X with compact support.

*Proof.* (i) Let B = B(x_0,4r) and K_t = K∗β̃_t, an odd continuous kernel. Near supp X: F∗β̃_t = K_t∗(1_Bμ)+F_B∗β̃_t if t ≤ r/2 (for r/2 < t ≤ r the assertion is trivial, as |F| ≤ 1). By antisymmetry and (b)
 ∫X·(F∗β̃_t)dμ = ½∬_{B×B}(X(x)−X(y))·(K_t−K)(x−y)dμdμ+∫X·(F_B∗β̃_t−F_B)dμ.
|K_t−K|(v) ≤ C|v|^{−s} for |v| < 4t and ≤ Ct²|v|^{−s−2} for |v| ≥ 4t. So the first term is at most C‖DX‖_∞μ(B)·sup_x[∫_{|x−y|<4t}|x−y|^{1−s}dμ(y)+t²∫_{|x−y|≥4t}|x−y|^{−s−1}dμ(y)] ≤ C‖DX‖_∞r^st. The second is at most Ct²r^{−2}‖X‖_∞r^s, by the bound of D²F_B.

(ii) F_ε = F∗β_ε is smooth, curl-free, div F_ε = ωμ∗β_ε. So div T(F_ε) = F_ε div F_ε, and −∫T(F_ε):DX = ω∫((X·F_ε)∗β_ε)dμ = ω∫X·(F∗β_ε∗β_ε)dμ+O(ε‖DX‖_∞) → 0 by (i). And T(F_ε) → T in L¹_loc.

(iii) g = κ_δ∗μ ∈ L¹_loc. F_ε → F a.e. and boundedly, div F_ε = g∗β_ε → g in L¹_loc. So F_ε div F_ε → Fg in L¹_loc, and div T = Fg. This is the first statement. For the second write κ_δ = δb_δ^{−1}∫_0^∞t^{δ−1}β_t dt with b_δ = ∫_0^1τ^{d−1−δ}β(τ)dτ, b_0 = 1/ω (substitute τ = |v|/t). By Fubini's theorem
 S[X] = δb_δ^{−1}∫_0^∞t^{δ−1}G_t[X]dt, G_t[X] = ∫((X·F)∗β_t)dμ. (3.1)
For t ≤ r: G_t[X] = ∫X·(F∗β_t)dμ+∫∫β_t(x−y)(X(x)−X(y))·F(x)dx dμ(y), so |G_t[X]| ≤ Cr^s(t/r)N(X) by (i). For t > r: |G_t[X]| ≤ ‖X‖_{L¹}sup(β_t∗μ) ≤ Cr^d‖X‖_∞t^{−1−δ}. Insert: |S[X]| ≤ Cδ(r^{s+δ}N(X)+r^{d−1}‖X‖_∞).

(iv) For fixed t > 0 the functions (X·F_k)∗β_t converge uniformly and have supports in a fixed compact set, so G_t^k[X] → G_t[X]. By the two bounds the integrands in (3.1) are dominated by C_X min(1,t^{−2}). So δ_k^{−1}S_k[X] → ω∫_0^∞G_t[X]dt/t. Let b(τ) = ∫_{ℝ^{d−1}}β(y′,τ)dy′, an even probability density. Then G_t[X] = (2/ω)∫(X·e)sgn(h)t^{−1}b(h/t)dx = (2/ω)∫_{h>0}[X·e(x′,h)−X·e(x′,−h)]t^{−1}b(h/t)dx, and ∫_0^∞t^{−2}b(h/t)dt = h^{−1}∫_0^∞b = 1/(2h). The limit is ∫_{h>0}[X·e(x′,h)−X·e(x′,−h)]h^{−1}dx. ∎

(Check: for the plane with exponent s and F = sgn(h)|h|^δe one has κ_δ∗μ = δ|h|^{δ−1}, so S[X] = δ∫(X·e)sgn(h)|h|^{2δ−1}dx, in agreement with (iv).)

## 4. Non-degeneracy (a form of the collapse lemma of Jaye–Nazarov, with constants independent of s)

**Lemma 4.** For α ∈ (0,1] there are τ, c_1, ν_0 ∈ (0,1), depending only on d and α, such that for all δ ∈ [0,½], ν ≤ ν_0, (μ,F) ∈ 𝓡_δ^ν, y ∈ ℝ^d, r > 0: if |F_{B(y,r)}(y)| ≥ α and μ(B(y,r)) ≤ τr^s, then μ(B(y,c_1r)) = 0.

*Proof.* Write B_t = B(0,t). Let C_0 = C_0(d) be a bound of |∇F_{B_1}| on B_{1/2} for all pairs in the class.

*Step 1.* Let a = F_{B_1}(0), |a| ≥ α/2, â = a/|a|, θ = min(½, α/(16C_0)). Then F_{B_1}·â ≥ 3α/8 on B_θ. Let 0 < κ < θ/8, θ/2 ≤ t ≤ θ−2κ, and let X = φâ, φ(x) = min(1,(t+κ−|x|)_+/κ). By (b) with B = B_1
 (3α/8)μ(B_t) ≤ ∫X·F_{B_1}dμ ≤ ½∬_{B_1×B_1}|φ(x)−φ(y)||x−y|^{−s}dμdμ+νμ(B_{t+κ}).
If φ(x) < φ(y), then |x| ≥ t and |y| < t+κ. The pairs with |x−y| < κ have t ≤ |x| < t+2κ, and their part is at most ∫_{B_{t+2κ}∖B_t}κ^{−1}∫_{|x−y|<κ}|x−y|^{1−s}dμ(y)dμ(x) ≤ C_1μ(B_{t+2κ}∖B_t). The other pairs contribute at most κ^{−s}μ(B_{t+κ})μ(B_1). So, if μ(B_1) ≤ τ, κ^{−d}τ ≤ α/16 and ν ≤ α/16,
 (3α/8)μ(B_t) ≤ C_1μ(B_{t+2κ}∖B_t)+(α/8)μ(B_{t+2κ}), that is, μ(B_t) ≤ (1−λ)μ(B_{t+2κ}), λ = (α/4)/(C_1+3α/8).
λ does not depend on κ. We iterate from θ down to ϑ := θ/2, at least θ/(4κ)−1 times, and choose κ = κ(d,α) so small that the product of the factors is at most ϑ^{d+1}. *Result:* if |F_{B_1}(0)| ≥ α/2 and μ(B_1) ≤ τ, then μ(B_ϑ) ≤ ϑ^{d+1}μ(B_1).

*Step 2.* Decrease τ such that 2ϑ^{−d}τ ≤ α/2. Let |F_{B_1}(0)| ≥ α and μ(B_1) ≤ τ. By induction μ(B_{ϑ^j}) ≤ ϑ^{(d+1)j}τ and |F_{B_{ϑ^j}}(0)| ≥ α/2 for all j ≥ 0: the rescaled measure ϑ^{−sj}μ(ϑ^j·) has the mass ≤ τ in B_1, and F_{B_{ϑ^{j+1}}}(0)−F_{B_{ϑ^j}}(0) = ∫_{B_{ϑ^j}∖B_{ϑ^{j+1}}}K(−z)dμ(z) is at most ϑ^{−s(j+1)}ϑ^{(d+1)j}τ ≤ ϑ^{−d}ϑ^jτ, with the sum ≤ 2ϑ^{−d}τ. (The error term in (b) is invariant under dilations.) Hence μ(B_ϱ) ≤ Cϱ^{d+1} for ϱ ≤ 1, C = C(d,α).

*Step 3.* Let now |F_{B_1}(0)| ≥ α and μ(B_1) ≤ τ′. For |y′| ≤ c_1 := α/(8C_0) (≤ ¼ without loss) |F_{B(y′,1/2)}(y′)| ≥ |F_{B_1}(y′)|−2^sτ′ ≥ α/2 and μ(B(y′,½)) ≤ τ′. So Steps 1, 2 with α/2 in place of α apply to B(y′,½), if τ′ is small, and give μ(B(y′,ϱ)) ≤ Cϱ^{d+1} for all |y′| ≤ c_1, ϱ ≤ ½. Cover B_{c_1} by Cϱ^{−d} such balls: μ(B_{c_1}) ≤ Cϱ → 0. The general case follows by translation and dilation. ∎

**Corollary 4′.** For α ∈ (0,1] there are c_2, τ_1 > 0 (depending on d, α) such that for (μ,F) ∈ 𝓡_δ^ν, ν ≤ ν_0(d,α/2): if y ∈ supp μ and ∫_{B(y,r)}|F−a|dx ≤ c_2r^d for a vector a with |a| ≥ α, then μ(B(y,r)) ≥ τ_1r^s.

*Proof.* r = 1, B = B(y,1). If μ(B) < τ_1, then ∫_B|K∗(1_Bμ)|dx ≤ Cτ_1, so ∫_B|F_B−a|dx ≤ c_2+Cτ_1. As |∇F_B| ≤ C_0 on B(y,½), this gives |F_B(y)−a| ≤ α/2 for small c_2, τ_1. Lemma 4 yields μ(B(y,c_1)) = 0, a contradiction to y ∈ supp μ. ∎

**F = 0 a.e. on supp μ** for (μ,F) ∈ 𝓡_δ: let y ∈ supp μ be a Lebesgue point of F with F(y) = a ≠ 0. By Corollary 4′ μ(B(y,r)) ≥ τ_1r^s for small r. By Lemma 2 (with δ_k = δ) the dilations about y have a limit (μ_0,F_0) with F_0 = a constant, so κ_δ∗μ_0 = div F_0 = 0 and μ_0 = 0; but μ_0(B̄(0,1)) ≥ τ_1. Contradiction.

So for (μ,F) ∈ 𝓡_δ with μ ≠ 0 and ‖F‖_∞ = 1 there are points x ∉ supp μ with |F(x)| arbitrarily close to 1. (F is not a.e. 0, and supp μ ≠ ℝ^d.) (4.1)

## 5. Proposition 6

The first part of Proposition 6 (existence and properties of F) is Lemma 1 with δ = 0; "F = 0 on μ" is (b) with ν = 0, or Lemma 3(i). For the claim we may assume sup|F| = 1 (F ≠ 0, because div F = ωμ ≠ 0). So:

**Proposition 6.** Let (μ,F) ∈ 𝓡_0, μ ≠ 0, x_0 ∉ supp μ, |F(x_0)| = 1. Then there is a hyperplane P with unit normal e = F(x_0) such that μ = (2/ω)𝓗^{d−1}|_P, F = e on the side of P that contains x_0, and F = −e on the other side.

*Proof.* **5.1.** Let Ω be the component of ℝ^d∖supp μ that contains x_0. In Ω the components of F are harmonic, F·e ≤ 1 = F(x_0)·e. So F·e = 1 and F = e in Ω. Let F = ∇u, w = u−x·e, and normalize u such that w = 0 in Ω. Then w is Lipschitz, Δw = ωμ ≥ 0, and ∂_ew = F·e−1 ≤ 0. So w is subharmonic, and t ↦ w(x+te) is nonincreasing for every x.

**5.2. Ω+te ⊂ Ω for t ≥ 0.** Ω_+ = ∪_{t≥0}(Ω+te) is open and connected, w ≤ 0 in Ω_+, and w = 0 in Ω. By the strong maximum principle w = 0 in Ω_+, so μ(Ω_+) = 0, and Ω_+ ⊂ Ω.

**5.3. Touching balls.** *Let z ∈ ∂Ω, B(x_1,r_1) ⊂ Ω, |x_1−z| = r_1, n = (x_1−z)/r_1. Then n = e.* Moreover, for every limit (μ_0,F_0) of dilations of (μ,F) about z with factors ϱ_k → 0, with the potential u_0, ∇u_0 = F_0, u_0(0) = 0: F_0 = e on H = {x·n > 0} and
 sup_{x·n<0}(u_0(x)−x·e)/|x·n| = 2. (5.1)

Such limits exist and are in 𝓡_0 by Lemma 2. Every compact subset of H lies in the dilated balls for large k, so F_0 = e on H, and w_0 = u_0−x·e = 0 on H. *μ_0 ≠ 0:* otherwise F_0 is constant, F_0 = e, and the dilated fields F_k tend to e in L¹(B(0,1)); as 0 ∈ supp μ_k (z ∈ ∂Ω ⊂ supp μ), Corollary 4′ gives μ_k(B(0,1)) ≥ τ_1, and μ_0 ≠ 0. The function w_0 is subharmonic, has the Lipschitz constant 2 and is 0 on H. Let κ = sup_{x·n<0}w_0(x)/|x·n| ≤ 2. If κ ≤ 0, then w_0 ≤ 0 on ℝ^d and w_0 = 0 on H, so w_0 = 0 by the strong maximum principle and μ_0 = 0, a contradiction. So 0 < κ ≤ 2. Choose x_k, x_k·n < 0, with w_0(x_k)/|x_k·n| → κ, put ϱ_k = |x_k·n|, z_k = x_k+ϱ_kn ∈ ∂H, and dilate (μ_0,F_0) about z_k with the factor ϱ_k. H does not change. A limit (μ_1,F_1) ∈ 𝓡_0 has a potential u_1 with w_1 = u_1−x·e = 0 on H, w_1 ≤ κ|x·n| for x·n < 0, w_1(−n) = κ. The function w_1−κ|x·n| is subharmonic in {x·n < 0}, ≤ 0, and it is 0 at −n. So w_1 = κ|x·n| in {x·n < 0}: F_1 = e on H and F_1 = e−κn on {x·n < 0}. By Lemma 3(ii) the tensor T_1 is divergence-free, so T_1^+n = T_1^−n on ∂H. With T n = F(F·n)−½|F|²n this says κe−½κ²n = 0. So e = ½κn; as |e| = |n| = 1 and κ > 0, κ = 2 and n = e. This proves the assertion and (5.1).

**5.4. Ω is a half-space.** Ω ≠ ℝ^d. For x ∈ Ω let ϱ(x) = dist(x,∂Ω) and let z ∈ ∂Ω be a nearest point. By 5.3 (x−z)/ϱ(x) = e. ϱ is Lipschitz, and where it is differentiable, its gradient is (x−z)/|x−z| = e. So ϱ(x)−x·e is constant on Ω: ϱ(x) = x·e−t_0, and Ω ⊂ {x·e > t_0}. If the inclusion were strict, there would be a point z′ ∈ ∂Ω with z′·e > t_0; for x → z′ in Ω we would have 0 = lim ϱ(x) = z′·e−t_0 > 0. So Ω = {x·e > t_0}. Let t_0 = 0, h = x·e.

**5.5. The other side.** Now u = h for h ≥ 0, so |u(x)| ≤ |h| for h < 0. Let g = |h|−u ≥ 0 on H^− = {h < 0}. g is continuous, g = 0 for h = 0, Δg = −ωμ ≤ 0. Suppose that g is not identically 0. Then g > 0 in H^− by the minimum principle. Let z ∈ ∂H^−, |z| ≤ 1; the ball B(z−e,1) lies in H^−, g ≥ m > 0 on B̄(z−e,½) with m independent of z, and g is at least the harmonic function m(|x−z+e|^{2−d}−1)/(2^{d−2}−1) in the annulus ½ < |x−z+e| < 1. Hence g(x) ≥ c_g|h(x)| for |x| ≤ ¼, h < 0, with c_g > 0. On the other hand let u_0 be a limit of u(ϱ_k·)/ϱ_k, ϱ_k → 0, as in 5.3 at the point z = 0 (the ball B(e,1) touches there). By (5.1) there is x̂, ĥ := h(x̂) < 0, with u_0(x̂) ≥ (1−c_g/4)|ĥ|. So u(ϱ_kx̂) ≥ (1−c_g/2)ϱ_k|ĥ| for large k, that is, g(ϱ_kx̂) ≤ ½c_g|h(ϱ_kx̂)|, a contradiction. So g = 0, u = |h|, ωμ = Δ|h| = 2𝓗^{d−1}|_{\{h=0\}}. ∎

For general F this gives μ = c𝓗^{d−1} on a hyperplane with c = 2 sup|F|/ω > 0. No lower bound for μ(B(x,r)) was used.

## 6. Flatness near almost extremal points (δ > 0 small)

For x ∉ supp μ, r = dist(x,supp μ) and a unit vector n put h_x(y) = (y−x)·n/r+1.

**Lemma 6.** For ε ∈ (0,1/10) and M ≥ 4 there are η, δ_* ∈ (0,ε) (depending on d, ε, M) such that: if 0 < δ ≤ δ_*, (μ,F) ∈ 𝓡_δ, μ ≠ 0, x ∉ supp μ, |F(x)| ≥ 1−η, n = F(x)/|F(x)|, then
 supp μ∩B(x,Mr) ⊂ {|h_x| ≤ ε}, |F−n| ≤ ε on B(x,Mr)∩{h_x ≥ ε}, |F+n| ≤ ε on B(x,Mr)∩{h_x ≤ −ε}.

*Proof.* Otherwise there are counterexamples (μ_k,F_k), δ_k → 0, η_k → 0, and by invariance x_k = 0, r_k = 1, n_k = n. Take a limit (μ,F) ∈ 𝓡_0 (Lemma 2). F_k → F locally uniformly in B(0,1), so F(0) = n and B(0,1)∩supp μ = ∅. *(*)* If y_k ∈ supp μ_k, y_k → y and F is a.e. equal to a constant a, |a| = 1, in B(y,2ϱ), then ∫_{B(y_k,ϱ)}|F_k−a| → 0, and Corollary 4′ gives μ_k(B(y_k,ϱ)) ≥ τ_1ϱ^{s_k}, so μ(B̄(y,ϱ)) > 0. There are y_k ∈ supp μ_k with |y_k| = 1, y_k → y. If μ = 0, then F = n everywhere, and (*) gives a contradiction. So μ ≠ 0, and by Proposition 6 μ = (2/ω)𝓗^{d−1} on a hyperplane P with normal n, F = ±n on the two sides, dist(0,P) ≥ 1. By (*) y ∈ P, so P = {x·n = −1} = {h_0 = 0}. By (*) there are, for every ε′ > 0 and M′, no points of supp μ_k in B(0,M′)∩{|h_0| > ε′} for large k. So the first assertion holds for large k, and by the last statement of Lemma 2 F_k → ±n uniformly on B(0,M)∩{±h_0 ≥ ε}. So the other two hold as well, a contradiction. ∎

## 7. The sequence, and Harnack's inequality above the plane

Suppose that Theorem Y is false. Then there are δ_k → 0 (δ_k > 0) and non-zero nice reflectionless measures for s_k = d−1−δ_k. By Lemma 1 we get (μ_k,F_k) ∈ 𝓡_{δ_k}, μ_k ≠ 0, ‖F_k‖_∞ = 1, and by (4.1) points x_k ∉ supp μ_k with |F_k(x_k)| ≥ 1−δ_k. By invariance: x = (x′,h) ∈ ℝ^{d−1}×ℝ, e the unit vector of the h-axis, x_k = (0,1), dist(x_k,supp μ_k) = 1, F_k(x_k) = |F_k(x_k)|e. By Lemma 6 (with x = x_k, n = e, h_{x_k}(y) = h) for all ε, M and large k
 supp μ_k∩B(0,M) ⊂ {|h| ≤ ε}, F_k → sgn(h)e locally uniformly off {h = 0}, and μ_k → (2/ω)𝓗^{d−1}|_{\{h=0\}} vaguely, (7.1)
the last one since ωμ = div F for every limit. Let ψ_k = 1−F_k·e ≥ 0, ψ_k(x_k) ≤ δ_k. We use Harnack's inequality in the form: if ψ ≥ 0 and |Δψ| ≤ g_0 in B(x,2ϱ), then sup_{B(x,ϱ)}ψ ≤ C(inf_{B(x,ϱ)}ψ+g_0ϱ²). By (1.1) it applies to ψ_k with g_0ϱ² ≤ Cδ_k on balls with 3ϱ ≤ dist(x,supp μ_k). In particular
 sup_Qψ_k ≤ C_Qδ_k for every compact Q ⊂ {h > 0} and k ≥ k(Q). (7.2)

**Lemma 7.** There is A = A(d) ≥ 1 such that for every κ ∈ (0,1/10] there are C_κ, c_κ > 0 and k_κ with the following property. Let ℓ(x′) = (1+κ²|x′|²)^{1/2}. For k ≥ k_κ and all x = (x′,h) with ½ℓ(x′) ≤ h ≤ ℓ(x′), ℓ(x′) ≤ c_κδ_k^{−1/A}: x ∉ supp μ_k and ψ_k(x) ≤ C_κℓ(x′)^Aδ_k.

*Proof.* Let M = 100/κ, ε = κ²/1000, and η, δ_* from Lemma 6; we may assume 2(2η)^{1/2} ≤ ε. Let y_j = (0,2^j), r_j = dist(y_j,supp μ_k). *Claim:* there is C_3 = C_3(d) such that ψ_k(y_j) ≤ 2C_3^jδ_k and (1−2ε)2^j ≤ r_j ≤ 2^j as long as 2C_3^jδ_k ≤ η. For j = 0 this is clear. Let it be true for j, 2C_3^jδ_k ≤ η. Then |F_k(y_j)| ≥ F_k(y_j)·e ≥ 1−η, and Lemma 6 applies at y_j with n_j = F_k(y_j)/|F_k(y_j)|. From |F_k−e|² ≤ 2ψ_k we get |n_j−e| ≤ 2(2η)^{1/2} ≤ ε. In B(y_j,Mr_j) the support lies in {|(y−y_j)·n_j/r_j+1| ≤ ε}. So the points y_j+te, 0 ≤ t ≤ 2^j, have from supp μ_k at least the distance (1−ε)r_j+(1−ε)t (the points of supp μ_k outside B(y_j,Mr_j) are farther away). For t = 2^j: r_{j+1} ≥ (1−ε)(2−2ε)2^j ≥ (1−2ε)2^{j+1}; and r_{j+1} ≤ r_j+2^j ≤ 2^{j+1}. A chain of a bounded number (depending on d only) of balls along this segment gives ψ_k(y_{j+1}) ≤ C(ψ_k(y_j)+δ_k) ≤ C(2C_3^j+1)δ_k ≤ 2C_3^{j+1}δ_k, if C_3 = C_3(d) is large. This proves the claim.

Let A = log_2C_3 (we may take C_3 ≥ 2), let x be as in the lemma and 2^j ≤ ℓ(x′) < 2^{j+1}. If c_κ is small, then 2C_3^jδ_k ≤ 2ℓ^Aδ_k ≤ η. We have |x′| ≤ ℓ/κ, so |x−y_j| ≤ (4/κ)2^j < ½Mr_j. Also (x−y_j)·e ≥ ½ℓ−2^j ≥ −½2^j and |(x−y_j)·(n_j−e)| ≤ ε(4/κ)2^j ≤ 2^j/20, so (x−y_j)·n_j/r_j+1 ≥ 1−(11/20)/(1−2ε) ≥ ¼. The set {y ∈ B(y_j,½Mr_j): (y−y_j)·n_j/r_j+1 ≥ ¼} is convex, contains y_j and x, and its points have a distance ≥ r_j/5 from supp μ_k. A chain of at most N(κ,d) balls gives ψ_k(x) ≤ C_κ(ψ_k(y_j)+δ_k) ≤ C_κℓ^Aδ_k. ∎

## 8. The deviation is O(δ_k) in L¹, also near the plane and below it

For (μ,F) ∈ 𝓡_δ, δ > 0, let p = F·e, q = (F_1,…,F_{d−1}) (tangential part), G = 1−|F|² ≥ 0,
 E = ½(1−p²+|q|²), M_{ij} = q_iq_j+½Gδ_{ij} (i,j ≤ d−1).
Then T_{hh} = ½−E, T_{ih} = q_ip, T_{ij} = −½δ_{ij}+M_{ij}. As ½G+|q|² = E, the matrix M satisfies 0 ≤ M ≤ E·I. Also 0 ≤ E ≤ 1, and with ψ = 1−p ≥ 0: |q|² ≤ 1−p², so
 E ≤ 1−p² ≤ 2ψ. (8.1)
Let Φ be a C^{1,1} function, supported in {|h| ≤ L(1+|x′|)}, that decays with its derivatives sufficiently fast. The field X_Φ = Φ_he−∇′Φ gives T:DX_Φ = T_{hh}Φ_{hh}−T_{ij}Φ_{ij} (the terms with T_{ih} cancel). The integrals of ½Φ_{hh} and ½Δ′Φ are 0. So by Lemma 3(iii)
 ∫(EΦ_{hh}+M_{ij}Φ_{ij})dx = S[X_Φ]. (8.2)

**Lemma 8.** For every L ≥ 1 there are C_L, k_L with ∫_{\{|x′|<L, |h|<L\}}E_kdx ≤ C_Lδ_k for k ≥ k_L.

*Proof.* Let A be as in Lemma 7, B = 2A+2d, and let z ∈ C^{1,1}(ℝ) be a function with z = 0 off [−L,1], z(σ) = ½(σ+L)² on [−L,½], z ≥ 0, |z″| ≤ C_L on [½,1]. Let κ = κ(d,L) ∈ (0,1/(100L)] be small, to be chosen now, ℓ = (1+κ²|x′|²)^{1/2}, and
 Φ(x′,h) = ℓ(x′)^{−B}z(h/ℓ(x′)).
|∇′ℓ| ≤ κ and |D′²ℓ| ≤ Cκ²/ℓ, so |D′²Φ| ≤ C_Lκ²ℓ^{−B−2} on −Lℓ ≤ h ≤ ℓ, with C_L independent of κ (B depends only on d). And Φ_{hh} = ℓ^{−B−2}z″(h/ℓ) is equal to ℓ^{−B−2} for −Lℓ < h < ½ℓ and ≥ −C_Lℓ^{−B−2} for ½ℓ < h < ℓ. By (8.2) and |M_{ij}Φ_{ij}| ≤ CE|D′²Φ|
 ∫_{−Lℓ<h<ℓ/2}E_kℓ^{−B−2}dx ≤ |S_k[X_Φ]|+C_Lκ²∫_{−Lℓ<h<ℓ}E_kℓ^{−B−2}dx+C_L∫_{ℓ/2<h<ℓ}E_kℓ^{−B−2}dx.
All integrals are finite, since E_k ≤ 1 and B ≥ 2d. We fix κ such that C_Lκ² ≤ ½ and absorb:
 ∫_{−Lℓ<h<ℓ/2}E_kℓ^{−B−2}dx ≤ 2|S_k[X_Φ]|+C_L∫_{ℓ/2<h<ℓ}E_kℓ^{−B−2}dx. (8.3)
*Last term.* For ℓ ≤ c_κδ_k^{−1/A} we have E_k ≤ 2ψ_k ≤ C_κℓ^Aδ_k by Lemma 7; this part is at most C_κδ_k∫ℓ^{A−B−1}dx′ ≤ C_κδ_k. For the other x′ we use E_k ≤ 1: the part is at most ∫_{ℓ>c_κδ_k^{−1/A}}ℓ^{−B−1}dx′ ≤ C_κδ_k^{(B−d)/A} ≤ C_κδ_k.
*The term S.* |X_Φ| ≤ C_Lℓ^{−B−1}, |DX_Φ| ≤ C_Lℓ^{−B−2}. Cover the set {−Lℓ ≤ h ≤ ℓ} by balls B_j = B((x_j′,0),r_j), r_j = 4Lℓ(x_j′), with bounded overlap, whose concentric balls of half the radius still cover (ℓ has the Lipschitz constant κ ≤ 1/(100L), so ℓ is comparable to ℓ(x_j′) on B_j), and take a partition of unity ζ_j with |∇ζ_j| ≤ C/r_j. For X_j = ζ_jX_Φ we get N(X_j) ≤ C_Lℓ(x_j′)^{−B−1}, so |S_k[X_j]| ≤ C_Lδ_kℓ(x_j′)^{d−2−B} by Lemma 3(iii). The sum over j is at most C_{L,κ}δ_k∫_{ℝ^{d−1}}ℓ^{−1−B}dx′ ≤ C_{L,κ}δ_k. (This also proves (8.2) for this Φ, by summation over the X_j.)
So the left side of (8.3) is at most C_Lδ_k for k ≥ k(κ(L)). On {|x′| < L, −L < h < ½} the weight is bounded from below; for ½ ≤ h < L, |x′| < L use (8.1) and (7.2). ∎

*Remark.* This is the point where the reflectionless property acts through the plane: the force that the field exerts on μ is zero, so the deviation E above the plane controls the deviation below it.

## 9. The limit and the contradiction: proof of Theorem Y

H^± = {±h > 0}. All limits are along a common subsequence.

**9.1. Off the plane.** Let ψ_k^+ = 1−p_k on H^+ and ψ_k^− = 1+p_k on H^−; both are ≥ 0. Let Q ⊂ H^± be compact. On H^+: sup_Qψ_k^+ ≤ C_Qδ_k by (7.2). On H^−: p_k → −1 uniformly near Q, so ψ_k^− ≤ 2E_k there for large k (E ≥ ½(1−p²) = ½(1+p)(1−p)), and ∫ψ_k^− ≤ C_Qδ_k by Lemma 8. Since ψ_k^− ≥ 0 and |Δψ_k^−| ≤ C_Qδ_k by (1.1), the mean value inequality gives sup_Qψ_k^− ≤ C_Qδ_k. By (1.1) and elliptic estimates also |∇ψ_k^±| ≤ C_Qδ_k. So for a subsequence
 δ_k^{−1}ψ_k^± → Ψ ≥ 0 locally uniformly on H^+∪H^−.
Next |q_k|² ≤ 1−p_k² ≤ 2ψ_k^±, so δ_k^{−1/2}q_k is locally bounded on H^±, and Δ(δ_k^{−1/2}q_k) = O(δ_k^{1/2}). For a subsequence δ_k^{−1/2}q_k → Q^± in C^1_loc(H^±). From curl F_k = 0: ∂_iQ_j^± = ∂_jQ_i^±, and ∂_h(δ_k^{−1/2}q_{k,i}) = δ_k^{−1/2}∂_ip_k = O(δ_k^{1/2}), so ∂_hQ^± = 0. From div F_k = δ_k∫|x−y|^{−s_k−1}dμ_k(y) = O(δ_k) on Q and ∂_hp_k = O(δ_k): Σ∂_iQ_i^± = 0. So Q^± = Q^±(x′) are smooth fields on ℝ^{d−1} with curl 0 and divergence 0; in particular
 ∂_i∂_j(Q_iQ_j) = ∂_i(Q_j∂_jQ_i) = ∂_i(Q_j∂_iQ_j) = ½Δ′|Q|² for Q = Q^±. (9.1)
Finally E_k/δ_k → Ψ+½|Q^±|² and M_{ij}^k/δ_k → Q_i^±Q_j^±+(Ψ−½|Q^±|²)δ_{ij} locally uniformly on H^±, since 1−p² = 2ψ−ψ² and G = 1−p²−|q|².

**9.2. Q^− = −Q^+.** Let φ ∈ C_c^∞(ℝ^{d−1}), χ ∈ C_c^∞(ℝ), χ = 1 near 0, X = φ(x′)χ(h)e_i. Then T:DX = Σ_jT_{ij}∂_jφχ+T_{ih}φχ′, and ∫δ_{ij}∂_jφχ dx = 0. So by Lemma 3(iii) and Lemma 8 |∫q_{k,i}p_kφχ′dx| ≤ C∫_{supp X}E_kdx+|S_k[X]| = O(δ_k). Divide by δ_k^{1/2} and let k → ∞ (χ′ is supported off h = 0, p_k → ±1): 0 = ∫_{H^+}Q_i^+φχ′−∫_{H^−}Q_i^−φχ′ = −∫(Q_i^++Q_i^−)φ dx′.

**9.3. The equation in ℝ^d.** By Lemma 8 the measures δ_k^{−1}E_kdx and δ_k^{−1}M_{ij}^kdx are bounded on compact sets. Let Ê, M̂_{ij} be vague limits; 0 ≤ M̂ ≤ Ê·I. For Φ ∈ C_c^∞(ℝ^d) divide (8.2) by δ_k. By (7.1) and Lemma 3(iv), and since PV∫Φ_hh^{−1}dx = −∫Φ_{hh}log|h|dx,
 ∫Φ_{hh}dÊ+∫Φ_{ij}dM̂_{ij}+∫Φ_{hh}log|h|dx = 0. (9.2)
*Ê has no mass on {h = 0}:* let Φ = φ(x′)ε²z(h/ε), z ∈ C_c^∞(ℝ), z″(0) = 1. For ε → 0 the second term is O(ε²), the third one O(ε log(1/ε)), and the first one tends to ∫φ dÊ|_{\{h=0\}}. So this measure is 0, and so is the part of M̂ on {h = 0}.
Hence Ê and M̂_{ij} have the densities found in 9.1; in particular Ψ ∈ L¹_loc(ℝ^d). By 9.2 the functions R = |Q^±|² and Q_i^±Q_j^± are the same on both sides. In (9.2) ∫Φ_{hh}½R(x′)dx = 0, and ∫Φ_{ij}(Q_iQ_j−½Rδ_{ij})dx = 0 by (9.1). Also ∫Δ′Φ log|h|dx = 0. What remains is
 ∫ΔΦ·(Ψ+log|h|)dx = 0 for all Φ ∈ C_c^∞(ℝ^d).

**9.4. End.** By Weyl's lemma Ψ+log|h| is a.e. equal to a harmonic function 𝓗 on ℝ^d, and 𝓗 ≥ log|h| because Ψ ≥ 0. By the mean value property 𝓗(x) ≥ |B(x,1)|^{−1}∫_{B(x,1)}log|h(y)|dy ≥ −C for all x. By Liouville's theorem 𝓗 is constant. But 𝓗 ≥ log|h| for all h ≠ 0, and log|h| → ∞ as |h| → ∞. This contradiction proves that there is η = η(d) > 0 as in Theorem Y. ∎

*Where the sign of δ enters.* For s < d−1 a plane with constant density has the field |h|^δ, which grows with the distance; the source in (9.2) is the first order term of this growth. For s = d−1 there is no source, and planes are not excluded.
*The constant η is not explicit* (compactness). The proof gives nothing for s far from d−1.

## 10. Corollary Y′

Let s = d−1−δ with 0 < δ < η as in Theorem Y (and δ ≤ ½). The scheme is that of Eiderman and Nazarov (arXiv:1701.04500, proof of Theorem 2.3), with Theorem Y in place of the theorem of Prat and Tolsa. It is written out because the L²-boundedness that they check is not needed here.

*Proof.* Suppose that there is no such C. Then there are μ_n = ρ_ndx, ρ_n ≥ 0 continuous with compact support, such that F_n = K∗μ_n satisfies sup_{ℝ^d}|F_n| = 1 and sup_{supp μ_n}|F_n| ≤ 1/n (multiply ρ_n by constants; F_n is continuous, tends to 0 at infinity, and is not 0 because div F_n = κ_δ∗μ_n ≠ 0).

(1) *(μ_n,F_n) ∈ 𝓡_δ^{1/n}.* The growth bound is Lemma 1(ii). (a) holds with F_{n,B} = K∗(1_{B^c}μ_n). For (b): all integrals converge absolutely, by antisymmetry ½∬_{B×B}(X(x)−X(y))·K(x−y)dμ_ndμ_n = ∫X·K∗(1_Bμ_n)dμ_n, so the left side of (b) is |∫X·F_ndμ_n| ≤ (1/n)∫|X|dμ_n.

(2) *A non-zero limit.* Let n ≥ 2 and |F_n(x_n)| = 1; then x_n ∉ supp μ_n. By a dilation and a translation (they preserve the class of the μ_n up to constants, and 𝓡_δ^{1/n}) x_n = 0 and dist(0,supp μ_n) = 1. By Lemma 2 (δ_n = δ) a subsequence has a limit (μ,F) ∈ 𝓡_δ. If μ = 0, then F is a constant a, and |a| = lim|F_n(0)| = 1, because F_n → F uniformly near 0. Choose y_n ∈ supp μ_n, |y_n| = 1, y_n → y. Then ∫_{B(y_n,1)}|F_n−a|dx → 0, and Corollary 4′ (1/n ≤ ν_0 for large n) gives μ_n(B(y_n,1)) ≥ τ_1, so μ(B̄(y,1)) > 0. Contradiction. So μ ≠ 0.

(3) *μ is nice and reflectionless for s.* The growth bound is in the definition of 𝓡_δ. Let f be Lipschitz with compact support, ∫f dμ = 0, and B = B(0,N), N large. (b) for X = fe_i, i = 1,…,d, gives ∫fF_Bdμ+½∬_{B×B}(f(x)−f(y))K(x−y)dμdμ = 0 (the i-th component). Since |∇F_B| ≤ C/N on B(0,N/2), ∫fF_Bdμ = ∫f(F_B−F_B(0))dμ → 0 as N → ∞. So ½∬_{B(0,N)²}K(x−y)[f(y)−f(x)]dμdμ → 0. With g = χ_N (1 on B(0,N), 0 off B(0,2N)) the pairing ⟨R(fμ),1⟩_μ of the setting differs from this double integral by ∫_{ℝ^d∖B(0,N)}(∫K(x−y)f(y)dμ(y))dμ(x) (the parts with x ∉ B, y ∈ B and x ∈ B, y ∉ B of the first term are equal; together they give the factor g(x), and the second term gives 1−g(x)). As ∫f dμ = 0, this is O(∫_{|x|≥N}|x|^{−s−1}dμ) = O(1/N). So the pairing is 0.

(1)–(3) contradict Theorem Y. ∎ (C depends on s and d; nothing is claimed about C as s → d−1.)

## 11. Order of the constants, and a second reading

*Order of the choices.* d; then the constants of Lemma 4 and Corollary 4′ for α = 1 (another α occurs only in the proof that F = 0 a.e. on supp μ); then C_3 and A = log_2C_3 (Lemma 7), B = 2A+2d (Lemma 8). Given L: κ = κ(d,L) with C_Lκ² ≤ ½, where C_L depends on d, L and B only; then M = 100/κ, ε = κ²/1000, then η, δ_* from Lemma 6, then c_κ, C_κ, and last k_L. So A and B do not depend on κ; this is needed for the absorption in (8.3).

*What I read a second time after writing:* the signs in (8.2), 9.2 and (9.2) (test: the plane with exponent s has E = ½(1−|h|^{2δ}), so E/δ → −log|h|, M_{ij}/δ → −log|h|δ_{ij}, and (9.2) holds; this E is negative for |h| > 1, which is the contradiction in the simplest case); the bound |G_t| ≤ C_X min(t,t^{−1−δ}); the absence of a circle in the use of Lemma 6 along the chain (only the points y_j on one vertical line are used, and one lateral step at the end); the step from L¹ to local uniform bounds below the plane; the case μ = 0 in all limits.

*Where each hypothesis is used.* Niceness: tails, boundedness of F (quotation), diffuseness. Reflectionless: (b), hence Lemmas 3 and 4. δ > 0: sign of the source. |F| ≤ 1 and a point with 1−|F| ≤ δ_k: E ≥ 0 and (7.2). Positivity of μ: subharmonicity in Section 5, growth bound.

Computer algebra for (0.1), div K, the jump of T, E and M, (9.1): `n052_Y_blind_reconstruction_code/`.
