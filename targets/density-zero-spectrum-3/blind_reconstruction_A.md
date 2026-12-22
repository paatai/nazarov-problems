Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): support of finite measure, spectrum of uniform density zero

Input: `blind_statements_A.md` (md5 8f116a013612421a2402ba52943b403d) and `/tmp/work/RULES_BLIND2.md`. Nothing else of the target folder was opened or listed, no other folder on this problem, no sheet, no paper of the project, no git history. No hints. Started 22 December 2026, 05:17 PT. First version with the complete proof 05:26 PT. Changes after that: the proof of Benedicks' theorem in Section 7, Sections 8 and 9, and small corrections of wording. The proof of Theorem 1 is unchanged. Before the start I knew from memory that Nazarov and Olevskii have a theorem on the density in the intervals (−R,R); I did not remember its proof and did not use it.

## 0. Verdict

| Claim | Verdict | What is proved here |
|---|---|---|
| Theorem 1, main part | **VALID** | complete, self-contained proof (Sections 2–5); no extra hypothesis |
| Theorem 1, "moreover" (F real-valued, spec F ∩ (−X,X) = ∅) | **VALID** | Section 6, with X = π |

No correction of the statement is necessary. The proof gives more (Theorem 1′, Section 7): for every function ω(R) → ∞ there is such an F with |spec F ∩ (x−R,x+R)| ≤ ω(R) for all x ∈ ℝ and all R ≥ R_0. The function ω cannot be bounded, by a theorem of Benedicks (proof included). Nothing is imported except textbook facts: Fourier series of smooth functions and the uniqueness theorem for Fourier transforms and Fourier series.

## 1. The idea

Let g be a function with spectrum in an interval of length 2π, and let V ≥ 0 be a trigonometric polynomial with mean 1 that is concentrated near 0 mod 2π. The function g(t)V(λt) is tiny outside a set which has small measure in every bounded region. Its spectrum consists of spec g and of translates of spec g by kλ, k ≠ 0. So we can remove g outside a small set, and the price is a set of intervals of length 2π which are as far from each other as we like.

Outside the small set a tiny remainder is left, and its spectrum is very long. If we treat the remainder as one function and repeat the step, long intervals appear in the spectrum. This gives density zero for the intervals (−R,R), but not uniform density zero. The remedy: we write the remainder as a sum of infinitely many pieces, each with a spectrum in an interval of the *same* length 2π, and every piece gets its own polynomial V and its own frequency λ. The sizes of the pieces do not depend on the choice of the frequencies. So all estimates are made first, and at the end the frequencies are chosen one after the other, as sparse as we like.

## 2. Preparations

F̂(ξ) = ∫F(t)e^{−itξ}dt. C denotes constants that depend only on the three functions κ, κ_1, ζ fixed now, and on the indices shown.

**Fixed functions.** κ ∈ C_c^∞(ℝ) with κ = 0 outside [−1,1] and Σ_{m∈ℤ} κ(ξ−m) = 1. κ_1 ∈ C_c^∞(ℝ) with κ_1 = 1 on [−1,1] and supp κ_1 ⊂ (−π,π). ζ ∈ C_c^∞(ℝ) with 0 ≤ ζ ≤ 1, ζ = 1 on [−1,1], ζ = 0 outside [−2,2]. Let ψ be the Schwartz function with ψ̂ = κ_1. For all j ∈ ℤ and μ ∈ ℝ

**(2.0)** the Fourier transform of e^{iμt}ψ(t−j) is e^{−ij(ξ−μ)}κ_1(ξ−μ); it vanishes outside [μ−π,μ+π].

**2.1. Expansion into pieces.** *Every Schwartz function u has the expansion*

**(2.1)** u(t) = Σ_{j,m∈ℤ} c_{j,m}(u) e^{imt}ψ(t−j), c_{j,m}(u) = (1/2π)∫û(ξ)κ(ξ−m)e^{ij(ξ−m)}dξ,

*and for every integer a ≥ 0, with N_a(u) = max_{0≤b,d≤a} ∫|t|^b|u^{(d)}(t)|dt,*

**(2.2)** |c_{j,m}(u)| ≤ C_a (1+|j|)^{−a}(1+|m|)^{−a} N_a(u).

*Proof.* The function û(ξ)κ(ξ−m) is smooth and vanishes outside [m−1,m+1] ⊂ (m−π,m+π). So for |ξ−m| < π it is the sum of its Fourier series Σ_j c_{j,m}(u)e^{−ij(ξ−m)}. We multiply by κ_1(ξ−m), which is 1 on [m−1,m+1], and obtain û(ξ)κ(ξ−m) = Σ_j c_{j,m}(u)e^{−ij(ξ−m)}κ_1(ξ−m) for all ξ ∈ ℝ.
Integration by parts gives (1+|j|)^a|c_{j,m}(u)| ≤ C_a max_{b≤a} sup_{|ξ−m|≤1}|û^{(b)}(ξ)|. For |ξ−m| ≤ 1 we have 1+|m| ≤ 2(1+|ξ|), and (1+|ξ|)^a|û^{(b)}(ξ)| ≤ C_a(∫|t^b u(t)|dt + ∫|∂_t^a(t^b u(t))|dt) ≤ C_a N_a(u). This is (2.2). By (2.2) with a = 2 the series in (2.1) converges absolutely in L¹ and in L^∞. By (2.0) its Fourier transform is Σ_{j,m}c_{j,m}(u)e^{−ij(ξ−m)}κ_1(ξ−m) = Σ_m û(ξ)κ(ξ−m) = û(ξ). ∎

**2.2. Tails.** For T ≥ 1 let u_T(t) = ψ(t)(1−ζ(t/T)). *For all integers a, A ≥ 0: N_a(u_T) ≤ C_{a,A}T^{−A}.* Indeed |u_T^{(d)}(t)| ≤ C_d Σ_{e≤d}|ψ^{(e)}(t)|, and u_T = 0 for |t| < T. So ∫|t|^b|u_T^{(d)}|dt ≤ C_d T^{−A}Σ_{e≤d}∫|t|^{b+A}|ψ^{(e)}(t)|dt.

**2.3. A kernel.** For integers L, M ≥ 1 let D(x) = (1/L)Σ_{l=0}^{L−1}e^{i(l−(L−1)/2)x} = sin(Lx/2)/(L sin(x/2)) and V = D^{2M}/β, where β = β(L,M) is the mean value of D^{2M} over a period. D² is a trigonometric polynomial of degree L−1, so V ≥ 0 is a trigonometric polynomial of degree (L−1)M with mean value 1.

**(2.3)** ‖V‖_∞ ≤ 2πL√M.
**(2.4)** *Let 0 < ε ≤ 1, L ≥ 2π/ε, 0 ≤ d ≤ 2M. Then |V^{(d)}(x)| ≤ 2πL√M(2ML)^d for all x, and |V^{(d)}(x)| ≤ 2πL√M(2ML)^d 2^{d−2M} for ε ≤ |x| ≤ π.*

*Proof.* We have |D| ≤ 1. For 0 < |x| ≤ 1/(L√M) we have |D(x)| ≥ |sin(Lx/2)|/(L|x|/2) ≥ 1 − L²x²/24 ≥ 1 − 1/(24M), hence D(x)^{2M} ≥ 1 − 1/12 ≥ 1/2. So β ≥ (1/2π)·(2/(L√M))·(1/2) = 1/(2πL√M), which gives (2.3). If ε ≤ |x| ≤ π, then |sin(x/2)| ≥ |x|/π ≥ ε/π and |D(x)| ≤ π/(Lε) ≤ 1/2. The frequencies of D are at most L in absolute value, so |D^{(e)}| ≤ L^e. By the Leibniz rule (D^{2M})^{(d)} is a sum of (2M)^d products of 2M derivatives of D of total order d; at least 2M−d factors of every product are equal to D. This gives (2.4). ∎

## 3. One step

Let w(j,m,n) = (1/25)(1+|j|)^{−2}(1+|m|)^{−2}(1+|n|)^{−2} for q = (j,m,n) ∈ ℤ³. As Σ_{n∈ℤ}(1+|n|)^{−2} = π²/3 − 1 < 2.3 and 2.3³ < 12.5, we have

**(3.0)** Σ_{q∈ℤ³} w(q) ≤ 1/2.

> **Lemma 3.1.** There is a constant C_0 with the following property. For every η ∈ (0,1] there are a trigonometric polynomial V_η with mean value 1, of some degree K(η), with ‖V_η‖_∞ ≤ C_0η^{−2}, and complex numbers γ_q(η), q ∈ ℤ³, with
>
> **(3.1)** Σ_{q∈ℤ³} |γ_q(η)| w(q)^{−2} ≤ 1/2,
>
> such that for **every** λ ≥ 1 there is a measurable function b = b_{η,λ} that vanishes off a set of measure at most η, satisfies |b(t)| ≤ C_0η^{−2}|ψ(t)|, and
>
> **(3.2)** ψ(t)V_η(λt) = b(t) + Σ_{(j,m,n)∈ℤ³} γ_{(j,m,n)}(η) e^{i(m+nλ)t} ψ(t−j), t ∈ ℝ.

The polynomial V_η, its degree and the numbers γ_q(η) do not depend on λ.

*Proof.* Let T_0 ≥ 3 be a constant that is chosen at the end, and let
T = T_0η^{−1/4}, ε = η/(8T), L = ⌈2π/ε⌉, M = ⌈T⌉, V = V_η as in 2.3.
Since 1/η = (T/T_0)^4 ≤ T^4, we have M ≤ 2T, L ≤ 52T/η ≤ 52T^5 and ML ≤ 104T^6. By (2.3) ‖V‖_∞ ≤ 2πL√M ≤ C T^{3/2}/η = C T_0^{3/2}η^{−11/8} ≤ C_0η^{−2}, where C_0 = C T_0^{3/2}.

Let θ be the 2π-periodic smooth function with θ(x) = ζ(x/ε) for |x| ≤ π, and let G = Vθ, H = V(1−θ). As |θ^{(d)}| ≤ C_dε^{−d} ≤ C_dL^d and H = 0 for |x| ≤ ε, (2.4) gives for 0 ≤ d ≤ 6 ≤ 2M
|G^{(d)}| ≤ C L√M (ML)^d, |H^{(d)}| ≤ C L√M (ML)^d 4^{−M}.
With d = 0 and d = 6 we get for the Fourier coefficients G_n, H_n of G and H

**(3.3)** |G_n| ≤ C(1+|n|)^{−6}(ML)^7, |H_n| ≤ C(1+|n|)^{−6}(ML)^7 4^{−M}.

Now let λ ≥ 1. Since V = G + H and ψ(t) = ψ(t)ζ(t/T) + u_T(t),
ψ(t)V(λt) = b(t) + u_T(t)G(λt) + ψ(t)H(λt), b(t) := ψ(t)ζ(t/T)G(λt).
*The function b.* |b| ≤ ‖V‖_∞|ψ|. If b(t) ≠ 0, then |t| ≤ 2T and |λt−2πk| ≤ 2ε for an integer k. Then |2πk/λ| ≤ 2T + 2ε/λ ≤ 3T, so there are at most 3Tλ/π + 1 ≤ 2Tλ such k. Each k gives an interval of length 4ε/λ. So b vanishes off a set of measure at most 8Tε = η.
*The other terms.* We insert (2.1) for u_T and the absolutely convergent Fourier series of G and H. This gives (3.2) with
γ_{(j,m,n)} = c_{j,m}(u_T)G_n + H_n·1_{j=m=0}.
These numbers do not depend on λ. By (2.2) with a = 6 and by 2.2 with A = 43, |c_{j,m}(u_T)| ≤ C(1+|j|)^{−6}(1+|m|)^{−6}T^{−43}. We have w(q)^{−2} = 625(1+|j|)^4(1+|m|)^4(1+|n|)^4. So (3.3) gives
Σ_q|γ_q|w(q)^{−2} ≤ C T^{−43}(ML)^7 + C(ML)^7 4^{−M} ≤ C(T^{−43}T^{42} + T^{42}4^{−T}) ≤ C_1/T ≤ C_1/T_0.
C_1 depends only on κ, κ_1, ζ, and not on T_0. We take T_0 = max(3,2C_1). ∎

## 4. The tree and the frequencies

**Sizes.** Let 𝒫 be the set of all finite sequences p = (q_1,…,q_s), s ≥ 0, q_l ∈ ℤ³; ∅ is the empty sequence, and pq = (q_1,…,q_s,q). We put η_∅ = 1, η_{pq} = η_p w(q), and
V_p = V_{η_p}, K_p = K(η_p), γ^p_q = γ_q(η_p), α_∅ = 1, α_{pq} = α_p|γ^p_q|.
By (3.0) the sum of η_p over the sequences of length s is at most 2^{−s}, so

**(4.1)** Σ_{p∈𝒫} η_p ≤ 2.

By (3.1) Σ_q α_{pq}η_{pq}^{−2} = α_pη_p^{−2}Σ_q|γ^p_q|w(q)^{−2} ≤ ½α_pη_p^{−2}. So the sum of α_pη_p^{−2} over the sequences of length s is at most 2^{−s}, and

**(4.2)** Σ_{p∈𝒫} α_pη_p^{−2} ≤ 2.

All these numbers are fixed before any frequency is chosen.

**Order.** We enumerate 𝒫 as p_1 = ∅, p_2, p_3, … such that every p stands before all its extensions pq. (For p = (q_1,…,q_s) let σ(p) be s plus the sum of the absolute values of all 3s coordinates. For each value of σ there are finitely many p, and σ(pq) > σ(p). So we can order 𝒫 by the values of σ.)

**Frequencies.** Let c_∅ = 1, j_∅ = 0, μ_∅ = 2π, X_0 = {2π}. For i = 1, 2, … let p = p_i; the numbers c_p ∈ ℂ, j_p ∈ ℤ, μ_p ∈ ℝ are already defined. We choose λ_p ≥ 1 such that the finite set X_i = {μ_p + kλ_p : k ∈ ℤ, 0 < |k| ≤ K_p} satisfies

**(4.3)** |x| ≥ 2π and |x−y| ≥ 2π + i for all x ∈ X_i and all y ∈ X_0 ∪ … ∪ X_i with y ≠ x.

This holds for λ_p = |μ_p| + max{|y| : y ∈ X_0∪…∪X_{i−1}} + 2π + i. Then we define for q = (j,m,n)
j_{pq} = j_p + j, μ_{pq} = μ_p + m + nλ_p, c_{pq} = c_pγ^p_q e^{−i(m+nλ_p)j_p}.
So |c_p| = α_p for all p. Let
g_p(t) = c_p e^{iμ_pt}ψ(t−j_p), B_p(t) = c_p e^{iμ_pt} b_{η_p,λ_p}(t−j_p).
We write (3.2) for η = η_p, λ = λ_p with t−j_p in the place of t and multiply by c_pe^{iμ_pt}. The result is

**(4.4)** g_p(t)V_p(λ_p(t−j_p)) = B_p(t) + Σ_{q∈ℤ³} g_{pq}(t).

## 5. The function F

Let ‖f‖ = ‖f‖_{L¹} + ‖f‖_{L^∞}. We have ‖g_p‖ = α_p‖ψ‖ and ‖B_p‖ ≤ C_0α_pη_p^{−2}‖ψ‖. By (4.2) the series Σ_p‖g_p‖ and Σ_p‖B_p‖ converge. We define

**F = Σ_{p∈𝒫} B_p ∈ L¹(ℝ) ∩ L^∞(ℝ).**

**(a) Support.** B_p vanishes off a set of measure at most η_p. So F vanishes off a set S with |S| ≤ Σ_pη_p ≤ 2.

**(b) Approximation.** Let h_p(t) = g_p(t)(V_p(λ_p(t−j_p)) − 1) and F_N = g_∅ + Σ_{i=1}^N h_{p_i}. Let A_0 = {∅}, and for N ≥ 1 let A_N be the set of all p ∉ {p_1,…,p_N} of the form p = p_iq with i ≤ N. Then

**(5.1)** F_N = Σ_{i=1}^N B_{p_i} + Σ_{p∈A_N} g_p.

For N = 0 this is clear. If it holds for N−1, then p_N ∈ A_{N−1}, because p_N = ∅ or p_N is an extension of an element that stands before it. By (4.4) g_{p_N} + h_{p_N} = B_{p_N} + Σ_q g_{p_Nq}. Since A_N = (A_{N−1}∖{p_N}) ∪ {p_Nq : q ∈ ℤ³}, a disjoint union, (5.1) holds for N.
So ‖F − F_N‖ ≤ Σ_{i>N}(‖B_{p_i}‖ + ‖g_{p_i}‖) → 0 as N → ∞. In particular F̂_N → F̂ uniformly on ℝ.

**(c) Spectrum.** V_p − 1 is a trigonometric polynomial of degree K_p *without constant term*. So h_{p_i} is a linear combination of the functions e^{ixt}ψ(t−j_{p_i}), x ∈ X_i. By (2.0) F̂_N vanishes outside
Q = ⋃_{x∈X}[x−π,x+π], X = ⋃_{i≥0}X_i,
for every N, and so does F̂. If i_0 ≥ 1, any two different points of ⋃_{i≥i_0}X_i have a distance of at least i_0 by (4.3). So every bounded interval contains finitely many points of X, Q is closed, and spec F ⊂ Q.

**(d) Uniform density.** Let x ∈ ℝ, R > 0, i_0 ≥ 1. If [y−π,y+π] with y ∈ X meets (x−R,x+R), then y lies in the interval (x−R−π,x+R+π), which contains at most (2R+2π)/i_0 + 1 points of ⋃_{i≥i_0}X_i. Let n(i_0) be the number of points of X_0∪…∪X_{i_0−1}; it is finite. Then
|Q ∩ (x−R,x+R)| ≤ 2π(n(i_0) + (2R+2π)/i_0 + 1) for all x ∈ ℝ.
We divide by 2R and let R → ∞. This gives D*(Q) ≤ 2π/i_0 for every i_0, so D*(spec F) ≤ D*(Q) = 0.

**(e) F ≢ 0.** By (4.3) |y−2π| > 2π for every y ∈ X∖{2π}. So all h_{p_i} have the Fourier transform 0 at the point 2π, and F̂_N(2π) = ĝ_∅(2π) = κ_1(0) = 1 for all N. Hence F̂(2π) = 1. ∎

## 6. Real values and the gap around 0

By (4.3) and μ_∅ = 2π all points x ∈ X have |x| ≥ 2π. So Q ∩ (−π,π) = ∅ and spec F ∩ (−π,π) = ∅.
The Fourier transform of the complex conjugate of F at ξ is the complex conjugate of F̂(−ξ). So Re F and Im F have their spectra in Q ∪ (−Q). This set is closed, it does not meet (−π,π), and D*(Q∪(−Q)) ≤ 2D*(Q) = 0. Both functions belong to L¹ ∩ L^∞ and vanish off S. At least one of them is not 0. This function has all properties in Theorem 1, with X = π. ∎

## 7. More: arbitrarily slow growth

> **Theorem 1′.** Let ω : (0,∞) → (0,∞) with ω(R) → ∞ as R → ∞. The function F in Theorem 1 can be chosen such that |spec F ∩ (x−R,x+R)| ≤ ω(R) for all x ∈ ℝ and all R ≥ R_0, for some R_0.

*Proof.* The number of points of X_i is 2K_{p_i}. It is fixed before the frequencies are chosen. So the numbers n_i = 1 + 2K_{p_1} + … + 2K_{p_i} are known in advance. We choose numbers ρ_1 < ρ_2 < …, ρ_i ≥ i, such that ω(R) ≥ 4π(n_i+1) for all R ≥ ρ_i/2, and in (4.3) we demand |x−y| ≥ 2π + ρ_i in the place of 2π + i. Let R ≥ ρ_1/2, and let i be the largest index with ρ_i ≤ 2R. Two different points of ⋃_{l>i}X_l have a distance of at least 2π + ρ_{i+1} > 2π + 2R. So the interval (x−R−π,x+R+π) contains at most one of them, and at most n_i + 1 points of X. Hence |Q∩(x−R,x+R)| ≤ 2π(n_i+1) ≤ ω(R)/2. For the real-valued function of Section 6 we get the bound ω(R). ∎

*This is the best possible growth.* **(Benedicks)** *Let F ∈ L¹(ℝ), |{F ≠ 0}| < ∞ and |{F̂ ≠ 0}| < ∞. Then F = 0.* So |spec F| = ∞ for every F as in Theorem 1, and |spec F ∩ (−R,R)| → ∞ as R → ∞.
*Proof.* By a dilation we may assume that A = {F ≠ 0} has measure less than 2π. As Σ_{k∈ℤ}1_{F̂≠0}(θ+k) has a finite integral over [0,1], for almost every θ only finitely many of the numbers F̂(θ+k), k ∈ ℤ, are not 0. The function φ_θ(t) = Σ_{j∈ℤ}F(t+2πj)e^{−iθ(t+2πj)} is 2π-periodic and integrable over a period, and its Fourier coefficients are F̂(θ+k)/2π. So φ_θ is a trigonometric polynomial for almost every θ. It vanishes outside A + 2πℤ, that is, on a set of positive measure in [0,2π]. So φ_θ = 0 and F̂(θ+k) = 0 for all k and almost every θ. Hence F̂ = 0. ∎

## 8. Special cases and checks

1. *S cannot be bounded.* If F ≢ 0 vanishes off a bounded set, then F̂ is the restriction of an entire function, so spec F = ℝ and D* = 1. In the construction the pieces with j_p ≠ 0 (they come from the tails u_T) make S unbounded.
2. *The spectrum must have infinite measure* (Section 7). So Theorem 1 is not trivial, and it is not in conflict with this uncertainty principle.
3. *What the constant term 1 of V does.* It gives F̂ = ĝ_∅ near 2π, so F does not vanish. It is also the reason why only the remainder may be corrected: if the step were applied again and again to the whole function gV (with fast growing frequencies), the functions would tend to 0 in measure and their L²-norms would not stay bounded.
4. *No smoothness is claimed.* The frequencies λ_p are not bounded in terms of the sizes α_p, so F is only bounded and integrable.
5. *Size of S, dimension.* By a dilation |S| can be made arbitrarily small. S can be replaced by an open set of finite measure that contains it. The product F(t_1)…F(t_d) gives the same result in ℝ^d.
6. *Numbers* (`code_blind_A/checks.py`, output in `checks.txt`; evidence only, no proof depends on them).
   * The expansion (2.1) holds up to 2·10^{−13} for two test functions and up to 4·10^{−7} and 2·10^{−10} for u_4 and u_9 (terms with |m| ≤ 14). The bounds (2.3), (2.4) and the bound 8Tε for the measure hold in all tested cases.
   * The part of the sum (3.1) that comes from H, for ε = 1/2, L = 13, computed with 60 digits: 1.9·10³ for M = 5, 2.3·10^{−3} for M = 10, 9·10^{−16} for M = 20. This is the decisive point of Lemma 3.1: 4^{−M} is stronger than all powers of ML.
   * Two generations of the construction on |t| < 10, with random frequencies between 10^7 and 10^8 in the second generation (a really sparse sequence is not possible in double precision). After the first step sup|F| = 182, and |F| ≤ 3.7·10^{−9} off S, where S has 3.3% of the interval. After the correction of 2867 pieces sup|F| is the same, |F| ≤ 2.6·10^{−14} off S, and S has 6.7% of the interval.

## 9. Literature

Search on 22 December 2026, 05:30–05:37 PT, after the first version was on file (05:26 PT): 27 queries on arXiv, the lists of citing papers, one web search. No result came from a copy of this repository.

* F. Nazarov, A. Olevskii, *A function with support of finite measure and "small" spectrum*, in: 50 Years with Hardy Spaces, Oper. Theory Adv. Appl. 261 (2018), 389–393 (arXiv:1701.09114), read completely. They construct a set S of finite measure such that Q = spec 1_S satisfies |Q ∩ (−R,R)| = o(R); the growth can be arbitrarily slow. The last remark says: "It remains an open question, however, if Q can have uniform density 0". **Theorem 1 answers this question positively for functions F.** It does not answer it for indicator functions. Their construction F_n = F_{n−1} + F_{n−1}(1−F_{n−1})cos(k_n t) is nonlinear. The set Q in their proof contains intervals whose lengths tend to infinity, so the proof gives no information on the uniform density.
* S. V. Kislyakov, P. S. Perstneva, *Indicator functions with uniformly bounded Fourier sums and large gaps in the spectrum* (2021, doi:10.1007/s00041-021-09840-3, arXiv:2006.02561), introduction and statements read; it continues S. V. Kislyakov, *A remark on indicator functions with gaps in the spectrum* (2019, doi:10.1007/s10958-019-04589-z), which I did not read. The spectrum is placed in K ∪ ⋃_k(I_k ∪ (−I_k)) for given disjoint intervals I_k whose lengths tend to infinity. Such a union has uniform density 1.
* T. Amit, A. Olevskii, *On the annihilation of thin sets* (arXiv:1711.04131), Theorem 1: if S has finite measure and periodic gaps and Q has density zero, then no F ≢ 0 in L² vanishes off S and has its spectrum in Q. So for F as in Theorem 1 the set {F ≠ 0} has no periodic gaps. There is no conflict: the exceptional sets of the later pieces also meet the gaps of the earlier ones.
* M. Benedicks, *On Fourier transforms of functions supported on sets of finite Lebesgue measure*, J. Math. Anal. Appl. 106 (1985), 180–183. The proof in Section 7 is the well-known periodization argument.
* C. Shubin, R. Vakilian, T. Wolff, Geom. Funct. Anal. 8 (1998), 932–964 (quoted from arXiv:1711.04131): two sets that are both ε-thin at the scale min(1,1/|x|) are strongly annihilating. The set Q of Section 5 contains intervals of a fixed length, so it is not ε-thin.
* A citation index has seven entries that cite the paper of Nazarov and Olevskii. Apart from the papers above they are on the Beurling–Malliavin theorem and on integral transforms on Grassmannians (titles only). I found no paper that answers the question.

**Verdict on novelty.** As far as I can tell Theorem 1 is new and settles the question of Nazarov and Olevskii in the form for functions. The tools are standard: a power of the Fejér kernel, correction at a high frequency, decomposition into pieces of bounded bandwidth. The point of the proof is the order of the choices: one frequency for each piece, all sizes first, all frequencies at the end.

*Final version: 05:41 PT, 22 December 2026.*
