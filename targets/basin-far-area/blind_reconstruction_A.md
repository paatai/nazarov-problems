Curated by Paata Ivanisvili

# Blind reconstruction A: the far part of a basin (target `basin-far-area`), level 1

- Statements: `blind_statements_A.md`, md5 6659d2caa0baaf578940460f0406fd58. No other file of the folder, none of the forbidden folders, papers and sheets was opened.
- [NSV] was opened at 05:41 PT (arXiv:math/0510654v3) to compare the wording of its Theorems 1.2–1.6, when the plan of all proofs was complete.
- First version: 22 December 2026, 05:45 PT (all proofs). FINAL VERSION: 22 December 2026, 05:59 PT. The proofs in Sections 2–6 are those of the first version; two misprints in Sections 3 and 5.3 were corrected. Before the final version I was told that the hostile audit is positive and asks for credit to [NSV]; I had not opened it or any other file of the folder.
- Logarithms are natural. C, c > 0 are absolute constants that may change; numbered constants are fixed.

## 1. Verdicts

| Claim | Verdict | Uses |
|---|---|---|
| Lemma 3 (deep curves) | VALID, own complete proof | standard potential theory only |
| Theorem 1, upper bound | VALID, own complete proof | Lemma 3, Fact 1 |
| Theorem 1, lower bound | VALID, own complete proof | Facts 2, 3, 4 (Fact 4 also has a short proof, Section 2.5) |
| Theorem 2, upper bound | VALID, own complete proof | Theorem 1 |
| Theorem 2, lower bound | VALID, given the hypothesis Fact 5 | Facts 2–5 |

No statement needs a correction.

## 2. Preliminaries

### 2.1. Moving frames
For w ∈ ℂ put T_w f(z) = f(z+w) e^{−z w̄ − |w|²/2} = Σ_k ξ_k^w z^k/√k!. Then |T_w f(z)| = exp(U(w+z) + |z|²/2). By Fact 2 the ξ_k^w, k ≥ 0, are independent standard complex Gaussian variables for every fixed w, and all ξ_k^w (all k, all w) are jointly complex Gaussian (complex linear in the ξ_k).

**Lemma 2.1.** Let a ≥ 1, |w − w′| ≥ 10a and 0 ≤ k, l ≤ a². Then |E ξ_k^w \overline{ξ_l^{w′}}| ≤ exp(−|w−w′|²/4).

*Proof.* From E f(ζ)\overline{f(ζ′)} = e^{ζ ζ̄′} we get, with ω = w − w′,

E T_w f(z) \overline{T_{w′} f(z′)} = exp( z z̄′ − z ω̄ + z̄′ ω + w w̄′ − |w|²/2 − |w′|²/2 ),

and the real part of w w̄′ − |w|²/2 − |w′|²/2 is −|ω|²/2. For |z| = |z′| = a the modulus is at most exp(a² + 2a|ω| − |ω|²/2). The covariance in question is √k!√l! times the coefficient of z^k z̄′^l. By Cauchy's estimate and √k! ≤ k^{k/2} ≤ a^k (as k ≤ a²) it is at most exp(a² + 2a|ω| − |ω|²/2) ≤ exp(−|ω|²/4), because a² + 2a|ω| ≤ (0.01+0.2)|ω|². ∎

**Lemma 2.2.** Let a ≥ 1 and let w_1,…,w_n satisfy |w_i − w_j| ≥ 20a|i−j|. Then for all t > 0

P{ |ξ_k^{w_j}| ≤ t for all 1 ≤ j ≤ n, 0 ≤ k ≤ a² } ≤ (2t²)^{n a²} if 2t² ≤ 1.

*Proof.* Let Γ be the covariance matrix of these m = n(⌊a²⌋+1) ≥ na² variables. Its diagonal is 1, and different k with the same j are independent. By Lemma 2.1 the sum of the moduli of the off-diagonal entries of a row is at most (a²+1)·2Σ_{i≥1} exp(−100a²i²) ≤ 4(a²+1)e^{−100a²} ≤ ½. So all eigenvalues of Γ are at least ½, the density (π^m det Γ)^{−1} exp(−⟨Γ^{−1}u,u⟩) is at most π^{−m}2^m, and the set {|u_i| ≤ t for all i} has the volume (πt²)^m. ∎

### 2.2. Large values
**Lemma 2.3.** P{max_{D(w,1)} U ≥ λ} ≤ C exp(−c e^{2λ}) for all w ∈ ℂ, λ ≥ 0.

*Proof.* Let w = 0 (Fact 2). For |z| ≤ 1, U(z) ≤ log|f(z)| ≤ log Σ_k |ξ_k|/√k!. Let c_1^{−1} = Σ_k (k+1)/√k!. If |ξ_k| < c_1 e^λ (k+1) for all k, then U < λ on D(0,1). The opposite event has at most the probability Σ_k exp(−c_1² e^{2λ}(k+1)²). ∎

### 2.3. Two constants for a continuum
**Lemma 2.4.** Let E ⊂ {|z| ≤ a} be compact and connected with diameter at least a/2. Let h be subharmonic in a neighbourhood of {|z| ≤ 4a}, h ≤ M there, h ≤ −m on E, where M, m ≥ 0. Then h ≤ M − m/8 on {|z| ≤ a}.

*Proof.* Let μ be the equilibrium measure of E, p(z) = ∫ log|z−ζ| dμ(ζ), and let q = cap E. Then a/8 ≤ q ≤ a, because the capacity of a continuum is at least a quarter of its diameter (Ransford, *Potential Theory in the Complex Plane*, Theorem 5.3.2(a)). By Frostman's theorem (ibid., Theorem 3.3.4) p ≥ log q on ℂ. Put v = (log 3a − p)/(log 3a − log q). The denominator lies between log 3 and log 24. The function v is harmonic outside E, v ≤ 1 everywhere, and v ≤ 0 for |z| = 4a, since there |z−ζ| ≥ 3a for ζ ∈ E. For |z| ≤ a we have |z−ζ| ≤ 2a, so v(z) ≥ log(3/2)/log 24 > 1/8. The function h − M + (M+m)v is subharmonic in {|z| < 4a} \ E, and its upper limits at the boundary are at most 0: on |z| = 4a because h ≤ M and v ≤ 0; at points of E because h is upper semicontinuous, h ≤ −m on E and v ≤ 1. By the maximum principle h ≤ M − (M+m)v ≤ M − m/8 on {|z| ≤ a} \ E. On E, h ≤ −m ≤ M − m/8. ∎

### 2.4. The flow
Almost surely all zeros are simple and Theorem 1.2 of [NSV] holds. Let a be a zero. For z ∈ B(a)∖{a} let τ(z) be the time at which the gradient curve from z reaches a. It is finite, because d|Z−a|²/dτ = −2 + O(|Z−a|) near a. The set O_t = {z ∈ B(a)∖{a}: τ(z) > t} is open, and the flow map Φ_t: O_t → B(a) is injective and smooth. Away from the zeros log|f| is harmonic, so div(−∇U) = −ΔU = 2, and by Liouville's theorem

(2.1) |Φ_t(E)| = e^{2t}|E| for every measurable E ⊂ O_t.

Along a gradient curve Z from time 0 to time t: U(Z(0)) − U(Z(t)) = ∫_0^t |∇U(Z)|² ≥ (1/t)(length)².

### 2.5. A proof of Fact 4 (not needed, for completeness)
For one disc |z| ≤ ϱ, ϱ ≥ 1, e^{−ϱ²} ≤ ε < 1: let m = ⌈10ϱ²⌉. If |ξ_k| ≤ ε/(2m+2) for k ≤ m and |ξ_k| ≤ (1.2)^k for k > m, then |f(z)|e^{−|z|²/2} ≤ ε/2 + Σ_{k>m} (1.2)^k (eϱ²/k)^{k/2} ≤ ε/2 + Σ_{k>10ϱ²} (0.63)^k ≤ ε/2 + 2.8e^{−4.6ϱ²} ≤ ε, since |z|^k e^{−|z|²/2}/√k! ≤ 1. The probability of these conditions is at least exp(−Cm log(2m/ε)) ≥ exp(−C′ϱ⁴). By Fact 2 the same holds for every disc of radius ϱ. The events for different discs are symmetric convex sets of Gaussian variables, and the Gaussian correlation inequality (Royen 2014; Latała–Matlak 2017) gives the product as a lower bound: Π_j exp(−C′ϱ_j⁴)^{q_j}.

## 3. Proof of Lemma 3

Let a = √D/20. The number C_0 is chosen at the end; it is so large that a ≥ 1. Since √D ≤ L ≤ 2R, we have a ≤ R/10 and D ≤ 4R².

*Step 1: discs.* Suppose that 𝒦 is as in the lemma. Let P, Q ∈ 𝒦, |P−Q| ≥ L. The orthogonal projection of 𝒦 to the line PQ contains the segment PQ. So with n = ⌊L/(40a)⌋+1 there are points P_1,…,P_n ∈ 𝒦 whose projections have the distances 0, 40a, …, 40a(n−1) from P. Since diam 𝒦 ≥ L ≥ 20a, 𝒦 is not contained in the closed disc D̄(P_j,a/2), and by the boundary bumping theorem (Nadler, *Continuum Theory*, Theorem 5.4) the component E_j of 𝒦 ∩ D̄(P_j,a/2) that contains P_j meets the circle |z−P_j| = a/2. So diam E_j ≥ a/2. Let w_j be a point of the lattice Λ = (a/2)(ℤ+iℤ) with |w_j−P_j| ≤ a/2. Then E_j ⊂ D̄(w_j,a), w_j ∈ D(0,R+a), and |w_i−w_j| ≥ 40a|i−j| − a ≥ 20a|i−j|.

*Step 2: small values in the discs.* Suppose in addition that U ≤ D/200 on D(0,2R). This disc contains the discs D(w_j,5a), since R + a + 5a ≤ 1.6R. Let h(z) = log|T_{w_j}f(z)| = U(w_j+z) + |z|²/2. For |z| ≤ 4.2a we have h ≤ D/200 + 9a² = D/200 + 9D/400 ≤ D/36, and on E_j − w_j we have h ≤ −D + a²/2 ≤ −0.99D. By Lemma 2.4, h ≤ D/36 − 0.99D/8 ≤ −D/12 for |z| ≤ a. So |T_{w_j}f| ≤ e^{−D/12} on {|z| ≤ a}, and Cauchy's estimate gives for 0 ≤ k ≤ a²

|ξ_k^{w_j}| ≤ √k! a^{−k} e^{−D/12} ≤ e^{−D/12}.

*Step 3: probability.* For fixed w_1,…,w_n, Lemma 2.2 with t = e^{−D/12} bounds the probability of these inequalities by (2e^{−D/6})^{na²}. As a² = D/400, this is at most exp(−(D/7)·nD/400) = exp(−c_2 n D²), c_2 = 1/2800, if D ≥ 42 log 2. The number of points of Λ in D(0,R+a) is at most C(R/a+1)² ≤ CR². So the sum over all choices of w_1,…,w_n is at most (CR²)^n exp(−c_2 n D²) ≤ exp(−c_2 n D²/2), if log(CR²) ≤ c_2D²/2. This holds for D ≥ C_0 log R, R ≥ 2, if C_0 is large. Finally n ≥ L/(40a) = L/(2√D), so the bound is exp(−c L D^{3/2}).

*Step 4: the exceptional event.* By Lemma 2.3 the probability that U > D/200 somewhere in D(0,2R) is at most CR² exp(−c e^{D/100}). If C_0 is large, then e^{D/100} ≥ R^{C_0/100} ≥ R^{10}, while L D^{3/2} ≤ 2R(2R)³ = 16R⁴. So this probability is at most C exp(−L D^{3/2}). ∎

## 4. Theorem 1, upper bound

Let 𝓔 = {|B_z ∖ D(a_z,R)| ≥ e^{−T}}. Let C_0 ≥ 3 be the constant of Lemma 3. For R ≤ R_0 (an absolute constant) the bound is trivial, so let R be large.

*Case 1: T > R²/(16C_0 log R).* On 𝓔 the basin has a point outside D(a_z,R), so diam B_z ≥ R. By Fact 1, P(𝓔) ≤ C exp(−cR(log R)^{3/2}), and R⁴T^{−3/2} ≤ (16C_0)^{3/2} R(log R)^{3/2}.

*Case 2: 1 ≤ T ≤ R²/(16C_0 log R).* Put D = R²/(16T). Then D ≥ C_0 log R and √D ≤ R/4.

*Claim.* If 𝓔 occurs and U ≤ D on B_z, then there is a compact connected set 𝒦 ⊂ D̄(a_z,R/2) with diameter at least R/2 and U ≤ −D on 𝒦.

*Proof of the claim.* Let W = B_z ∖ D(a_z,R) and t_0 = ½(T + log 2π). By (2.1) and |B_z| = π the set {ζ ∈ W: τ(ζ) > t_0} has at most the area πe^{−2t_0} = ½e^{−T} < |W|. So there is a ζ ∈ W with τ(ζ) ≤ t_0 ≤ 1.5T. Let Z be the gradient curve from ζ, and let t_1 be the first time with |Z(t_1) − a_z| = R/2. The part up to t_1 has at least the length R/2, so

U(ζ) − U(Z(t_1)) ≥ (R/2)²/(1.5T) = R²/(6T) > 2D.

As U(ζ) ≤ D, we get U(Z(t_1)) < −D, and U decreases along the curve. So U < −D on the compact connected set 𝒦_0 = Z([t_1,τ(ζ)]) ∪ {a_z}. It contains a_z and a point of the circle |·−a_z| = R/2. Let 𝒦 be the component of 𝒦_0 ∩ D̄(a_z,R/2) that contains a_z. If 𝒦_0 is not contained in this closed disc, then 𝒦 meets the circle by the boundary bumping theorem; otherwise 𝒦 = 𝒦_0. In both cases diam 𝒦 ≥ R/2. ∎

So 𝓔 is contained in the union of three events:
- 𝓔_1 = {diam B_z > R⁴}. By Fact 1, P(𝓔_1) ≤ C exp(−cR⁴).
- 𝓔_2 = {U > D somewhere in D(z,R⁴)}. By Lemma 2.3, P(𝓔_2) ≤ CR⁸ exp(−ce^{2D}) ≤ C exp(−cR⁴), because e^{2D} ≥ R^{2C_0} ≥ R⁶.
- 𝓔_3: for some w ∈ z + (R/2)(ℤ+iℤ), |w−z| ≤ 2R⁴, there is a compact connected set in D(w,R) with diameter at least R/2 and U ≤ −D on it. (If diam B_z ≤ R⁴, then |a_z−z| ≤ R⁴; choose w with |w−a_z| < R/2.) By Fact 2 and Lemma 3 with L = R/2, P(𝓔_3) ≤ CR⁶ exp(−c(R/2)D^{3/2}) = CR⁶ exp(−c′R⁴T^{−3/2}).

Since T ≥ 1, R⁴ ≥ R⁴T^{−3/2}. Since R⁴T^{−3/2} ≥ R(log R)^{3/2}, the factor R⁶ is absorbed for large R. ∎

## 5. Theorem 1, lower bound

By Fact 2 the probability does not depend on z. So it is enough to find, for given R and T, one point z = x_1 and an event of the right probability on which |B_{x_1} ∖ D(a_{x_1},R)| ≥ e^{−T}.

### 5.1. Parameters
Put

s = 8R/T, θ = min(1,s)/(1+s), κ = θ/70, ρ = 2 + (4 + 2log(1/κ))^{1/2}, x_a = s + ρ, x_1 = x_a + 2R + 2s + 4, b = x_1 − s + ρ,

Ω = {x+iy: x_a−2 < x < x_1+2, |y| < 2}, Ω′ = {z ∈ Ω: dist(z,∂Ω) ≥ ½}.

As T ≥ 1 and T ≤ R²/log R, we have 8(log R)/R ≤ s ≤ 8R, so log(1/κ) ≤ C log(2R), and ρ, x_1, b ≤ CR. Note also log(2R) ≤ C R²/T.

### 5.2. The function F
G(z) = (2π)^{−1/2} ∫_0^b e^{(z−s)t − t²/2} dt, F(z) = (z − x_1)G(z)/x_1.

*Norm.* |e^{zt−t²/2}|e^{−|z|²/2} = e^{−|z−t|²/2}, and |z−x_1|/x_1 ≤ 1 + |z−t| for 0 ≤ t ≤ b (note |t−x_1| ≤ x_1). Hence |F(z)|e^{−|z|²/2} ≤ C∫_0^b e^{−|z−t|²/4}dt, which is at most C e^{−dist(z,[0,b])²/8}. So Σ|a_k|² = π^{−1}∫|F|²e^{−|z|²}dA ≤ C(b+1) ≤ CR.

*Size in Ω.* Put ζ = z − s = ξ + iy. Then G(z) = e^{(z−s)²/2}J(z), J(z) = (2π)^{−1/2}∫_0^b e^{−(t−ζ)²/2}dt. For z ∈ Ω we have ρ−2 ≤ ξ ≤ b−ρ+2 and |y| ≤ 2. Since the integral over ℝ is 1,

|J − 1| ≤ e^{y²/2}·e^{−(ρ−2)²/2} ≤ e^{2−(ρ−2)²/2} = κ, and |J′| = (2π)^{−1/2}|e^{−ζ²/2} − e^{−(b−ζ)²/2}| ≤ κ.

As Re (z−s)²/2 − |z|²/2 = −sx + s²/2 − y², we have in Ω

(5.1) log(|G(z)|e^{−|z|²/2}) = −sx + s²/2 − y² + log|J(z)|.

In particular |G(z)/x_1|e^{−|z|²/2} ≥ e^{−D_1} on Ω̄ with D_1 = s(x_1+2) + 4 + log(2x_1). From s = 8R/T, x_1 = 3s + 2R + ρ + 4 and T ≥ 1 we get D_1 ≤ CR²/T.

### 5.3. Perturbation
Let ε = κe^{−D_1} and ℬ = {g entire: |g(z)|e^{−|z|²/2} ≤ ε on Ω̄}. Let f = F + g with g ∈ ℬ. Then on Ω̄

x_1 f(z)/G(z) = z − x_1 + g_1(z), |g_1| ≤ κ.

By Rouché's theorem f has exactly one zero a in Ω̄, it is simple, and |a − x_1| ≤ κ. The function k(z) = (z − x_1 + g_1(z))/(z − a) is holomorphic in Ω without zeros. On ∂Ω, |k − 1| = |a − x_1 + g_1|/|z−a| ≤ 2κ/(2−κ) ≤ 1.1κ, hence also in Ω, and |k′| ≤ 2.2κ in Ω′. So |∇log|k|| ≤ 3κ and |∇log|J|| ≤ 1.1κ in Ω′. By (5.1), in Ω′

−∇U(z) = −(z−a)/|z−a|² + s + 2iy − ∇log|J| − ∇log|k|.

Write z = a + X + iY, r = |z−a|, and note |Im a| ≤ κ. The equation Ż = −∇U becomes

(5.2) Ẋ = s − X/r² + E_1, Ẏ = 2Y − Y/r² + E_2, |E| ≤ 3κ + 1.1κ + 2κ ≤ θ/10 ≤ min(1,s)/10 in Ω′.

### 5.4. The flow
*(i) A disc in the basin.* Let r_0 = 1/(4(1+s)). For 0 < r ≤ r_0, (5.2) gives

ṙ ≤ −1/r + s + 2r + 1/10 ≤ −1/r + s + 1 ≤ −3/(4r).

So every curve that starts in D(a,r_0) reaches a, and D(a,r_0) ⊂ B(a). As |x_1 − a| ≤ κ ≤ 1/(70(1+s)) < r_0, we have B_{x_1} = B(a), a_{x_1} = a.

*(ii) A section.* Let d = r_0/2 and σ = {a − d + iY: |Y| ≤ d} ⊂ D(a,r_0). The flux through σ is

(5.3) ∫_σ Ẋ dY ≥ ∫_{−d}^{d} d/(d²+Y²) dY = π/2.

*(iii) Backward curves.* Let p ∈ σ, and follow the curve through p backwards in time: Z(0) = p, dZ/dt = +∇U, t ≥ 0. As long as Z stays in Ω′ and X < 0,

dX/dt = −s + X/r² − E_1 ≤ −0.9s, d|X|/dt ≤ 1.1s + 1/|X|.

Moreover |Y| ≤ 1: at a first time with |Y| = 1 we would have r ≥ 1 and d|Y|/dt ≤ −2 + 1 + 1/10 < 0. So 0.9st ≤ |X(t)|, and |X(t)| ≤ 1.1st + d + √(2t); for the last inequality let η = |X| − 1.1st, then dη/dt ≤ 1/η as long as η > 0.

Let t_1 = R/(0.9s) = T/7.2 and t_2 = t_1 + 1. For t ≤ t_2 we get |X| ≤ 1.1(R/0.9 + s) + 1/8 + √(2t_1+2) ≤ 1.23R + 1.1s + 0.64R + 1.6 ≤ 2R + 2s + 2, because √(2t_1) ≤ 0.53√T ≤ 0.53R/√(log 2) ≤ 0.64R. So the curve stays in Ω′ for 0 ≤ t ≤ t_2 (the left end of Ω′ is x_a − 3/2 ≤ x_1 − κ − (2R+2s+2)). For t_1 ≤ t ≤ t_2 the distance from a is at least |X| ≥ R.

### 5.5. The area
Let Σ be the set of all points Z(t), t_1 ≤ t ≤ t_2, of the backward curves from the points of σ. Then Σ ⊂ B(a) ∖ D(a,R), since the forward curve from each point of Σ leads to σ ⊂ B(a). The map (t,Y_0) ↦ Z(t), Z(0) = a − d + iY_0, is injective, because X is strictly monotone along the curves, and the absolute value of its Jacobian is e^{−2t}Ẋ(Z(0)): the backward flow contracts areas by the factor e^{−2t}. Hence, by (5.3),

|Σ| = ∫_{t_1}^{t_2} e^{−2t}dt · ∫_σ Ẋ dY ≥ (π/4)(1 − e^{−2})e^{−2t_1} ≥ 0.67 e^{−T/3.6} ≥ e^{−T},

since T(1 − 1/3.6) ≥ 0.72 > log(1/0.67) = 0.4005 for T ≥ 1.

### 5.6. The probability
By Fact 3, P{f ∈ F+ℬ} ≥ exp(−CR)P(ℬ). We have log(1/ε) = D_1 + log(1/κ) ≤ CR²/T. Let ϱ² = 1 + log(1/ε); so 1 ≤ ϱ² ≤ CR²/T (as R²/T ≥ log 2) and ϱ ≤ CR. The rectangle Ω̄ has the length 2R+2s+8 ≤ CR and the height 4, so it is covered by CR/ϱ discs of radius ϱ. By Fact 4,

P(ℬ) ≥ exp(−C(R/ϱ)ϱ⁴) = exp(−CRϱ³) ≥ exp(−C R⁴T^{−3/2}).

Finally R ≤ C R⁴T^{−3/2}, because R⁴T^{−3/2} ≥ R(log R)^{3/2} ≥ (log 2)^{3/2}R. ∎

## 6. Theorem 2

E(X_z | f) = |B_z| = π. For a measurable set A that depends on f only, the number of m with u_m ∈ A is a sum of independent indicators with the probabilities p_m = |A ∩ Q_m|, and

(6.1) P{ #{m: u_m ∈ A} ≥ n | f } ≤ e_n(p) ≤ (Σp_m)^n/n! = |A|^n/n!.

### 6.1. Upper bound
Let N be large, R = √N/4, T = N^{2/5}, n = ⌈N/2⌉. A disc of radius R meets at most π(R+√2)² ≤ N/2 cells Q_m. So X_z ≥ N implies that at least n of the points u_m lie in A = B_z ∖ D(a_z,R). For large N we have 1 ≤ T ≤ R²/log R. By Theorem 1 and (6.1)

P{X_z ≥ N} ≤ P{|A| ≥ e^{−T}} + e^{−Tn} ≤ C exp(−cR⁴T^{−3/2}) + e^{−N^{7/5}/2} ≤ C exp(−cN^{7/5}),

since R⁴T^{−3/2} = 4^{−4}N^{2−3/5}. ∎

### 6.2. Lower bound (with Fact 5)
Let N ≥ 1, choose n with 2^{n−1} ≤ N ≤ 2^n − 1 = N′; so N′ < 2N. Take F, S_j, ε_j from Fact 5 for N′. By Facts 3 and 4 the event Ω* = {|f−F|e^{−|z|²/2} ≤ ε_j on S_j for all j} has at least the probability exp(−CN^{7/5}). On Ω* there is a zero a with 0 ∈ B(a), so B_0 = B(a), and there are points P_1,…,P_{N′} with mutual distances ≥ 8 and |B_0 ∩ D(P_k,2)| ≥ exp(−CN^{2/5}). A disc D(P_k,2) meets at most 36 cells, so there is a cell Q_{m_k} with |B_0 ∩ Q_{m_k}| ≥ exp(−CN^{2/5})/36. The gaps between the discs are at least 4 and a cell has the diameter √2; so the cells Q_{m_k} are different. Given f, the events u_{m_k} ∈ B_0 are independent. Therefore on Ω*

P{X_0 ≥ N | f} ≥ (exp(−CN^{2/5})/36)^{N} ≥ exp(−C′N^{7/5}).

This proves the bound for z = 0. *Other z:* let f̃(ζ) = f(ζ+z)e^{−ζz̄−|z|²/2}; its basins are the basins of f translated by −z. So X_z has the law of #{m: ũ_m ∈ B̃_0} with ũ_m uniform in Q_m − z. The proof does not use the position of the cells. ∎

*Without Fact 5* the proof of Theorem 1 gives a weaker bound: the backward curves of Section 5.4 pass through N cells of a straight channel of length 2N; with T = N^{6/5} one gets P{X_z ≥ N} ≥ c exp(−CN^{11/5}).

## 7. Questions for the match

### (a) The exponents of [NSV]
*An identity.* P{|z − a_z| > R} = π^{−1} E|B_z ∖ D(a_z,R)|. Indeed, let z = 0. By translation invariance

E|B_0 ∖ D(a_0,R)| = ∫ P{y ∈ B_0, |y−a_0| > R} dy = ∫ P{0 ∈ B_y, |y−a_y| > R} dy = ∫ P{−y ∈ B_0, |a_0| > R} dy = E(1_{|a_0|>R}|B_0|) = π P{|a_0| > R}.

Write T = R^γ. Theorem 1 says that −log P is of the order R^{4−3γ/2} for 0 ≤ γ < 2. This function connects the three exponents:
- *Exponent 4* ([NSV], Theorem 1.6): γ = 0. For fixed ε ≤ 1/e Theorem 1 with T = log(1/ε) contains Theorem 1.6 and gives the dependence on ε, namely R⁴(log(1/ε))^{−3/2}.
- *Exponent 8/5* (Theorem 1.5): by the identity and Theorem 1, P{|z−a_z| > R} is of the order of the largest e^{−T}·exp(−CR⁴T^{−3/2}). The two terms are equal for T = R^{8/5}; 8/5 is the solution of 4 − 3γ/2 = γ. In detail: the lower bound is π^{−1}e^{−T}P{|B_z∖D(a_z,R)| ≥ e^{−T}}, the upper bound is π^{−1}(e^{−T} + πP{|B_z∖D(a_z,R)| ≥ e^{−T}}), both with T = R^{8/5} ≤ R²/log R. So Theorem 1 implies both bounds of Theorem 1.5.
- *Exponent 1* (Theorem 1.3): at the end T = R²/log R of the range the exponent is R(log R)^{3/2}. If B_z ∖ D(a_z,R) has a positive area, then diam B_z ≥ R; so Theorem 1 implies the lower bound of Theorem 1.3. The upper bound of Theorem 1.3 is used in the proof of Theorem 1.

*All T.* Let T ≥ R²/log R. The probability is at least its value at R²/log R, and the event implies diam B_z ≥ R; so by Theorem 1 and Fact 1 it lies between c exp(−CR(log R)^{3/2}) and C exp(−cR(log R)^{3/2}). So for all R ≥ 2, T ≥ 1 the order of −log P is R⁴T^{−3/2} + R(log R)^{3/2}, up to additive constants.

### (b) X_z as a model for N_z
N_z is the number of saddle points of U that are connected with a_z by a gradient curve ([NSV], Section 12.3). A saddle p is counted if one of its two descending separatrices ends at a_z, that is, if a point p′ on this separatrix close to p lies in B_z. In X_z there is one such point in every unit cell, and p′ is replaced by a point u_m that is uniform in its cell and independent of f and of the other points. Then the conditional probability to hit B_z is the area |B_z ∩ Q_m|. In this sense X_z is N_z with refreshed saddle points. The exponent 7/5 is the balance of two costs: exp(−cN²T^{−3/2}) for a basin with area e^{−T} at the distance √N from its sink, and e^{−TN} for N hits.

Missing for N_z:
1. *Upper bound.* A decoupling estimate: for n saddles in different cells the probability that all of them are connected with the same sink should be at most about E Π_i C|B_z ∩ Q_{m_i}|. But the saddles and the basins are functions of the same analytic f, which cannot be refreshed in one cell only. A change of f near one saddle moves the other separatrices and the basin. One needs a change of variables in about N directions that controls the N positions of the separatrices with the precision e^{−N^{2/5}}. Without it one gets only what follows from the diameter: N_z ≥ N forces diam B_z ≥ c√N (up to an overcrowding estimate for saddles), so the exponent 1/2 instead of 7/5.
2. *Lower bound.* In Fact 5 the basin has area in N places, but the statement does not say that N saddles are connected with a; in principle one unbranched tentacle could visit all points P_k. One has to force the connections. Each is one condition with the precision e^{−CN^{2/5}}, so the expected total cost is again exp(−CN^{7/5}). A proof has to use the structure of F, not only Fact 5.

So Theorem 2 supports the conjecture that −log P{N_z ≥ N} is of the order N^{7/5}, but it does not prove either bound.

## 8. Tests
Programs and outputs in `code_blind_A/`; no proof uses them.
- `check_channel.py`: the construction of Section 5 for 49 pairs (R,T), 2 ≤ R ≤ 400, 1 ≤ T ≤ R²/log R, with a random g_1, |g_1| ≤ κ. All inequalities hold: the zero, ṙ ≤ −3/(4r) on the disc, the flux ≥ π/2, |Y| ≤ 1, |X| ≥ R for t_1 ≤ t ≤ t_2, the rectangle, |Σ| ≥ e^{−T}. The area formula agrees with the area of the polygon through the end points.
- `check_lemmas.py`: the covariance formula (error below 2·10^{−13}), Lemma 2.1, the function v of Lemma 2.4 for random segments (minimum 0.187 on |z| ≤ a, required 1/8), the numbers in Section 3.
- `check_basins.py`: simulation of the flow (150 realizations, 1223 basins). Area of a basin: 0.9998π in the mean, with standard deviation 0.01π (grid error). Mean of X over the basins: 3.12. The identity in Section 7(a), P{|z−a_z| > R} against π^{−1}E|B_z∖D(a_z,R)|: 0.0701(17) and 0.0714(15) for R = 1.25; 0.0171(7) and 0.0177(7) for R = 1.5; 0.0038(3) and 0.0040(2) for R = 1.75; 0.0007(1) and 0.0008(1) for R = 2. These R are too small to test the exponents.

*Special cases.* (i) At T = 1 the slope is s = 8R, the depth of the channel is of the order R², and one basin is a strip of width about 2π/s; its far part has the area of order one. (ii) For T = R²/log R the slope is (8 log R)/R, the depth is of the order log R. (iii) For T > R²/log R the probability does not grow any more in this scale, see Section 7(a). (iv) In Lemma 3 the case L = √D is a single disc of radius of order √D: probability exp(−cD²).

## 9. Literature (searched after the proofs were written)
**[NSV]** = arXiv:math/0510654v3. Theorems 1.2, 1.3, 1.5, 1.6 and Section 12.3 are quoted correctly in the statements. The proofs there contain a large part of Theorem 1, and this should be said where the result is announced:
- *Lemma 3.* Theorem 4.3 there: for log²ρ ≤ M ≤ ρ² the probability that a curve γ ⊂ ρ⁴𝔻 with diam γ ≥ βρ and max_γ U < −M exists is at most e^{−cρM^{3/2}}. Up to a covering of ρ⁴𝔻 this is Lemma 3 for L ≥ βR and D ≥ log²R. New in Lemma 3 are the range C_0 log R ≤ D ≤ log²R and the dependence on L.
- *Upper bound of Theorem 1.* Section 8.2 (proof of the upper bound of Theorem 1.5): for δ ∈ (0,2], after a step of the length R beyond the level U = −R^δ the area of the rest of a basin is at most πe^{−R^{2−δ}}, by Proposition 8.2 (length and area estimate); a step of the length R below the level has the probability at most Ce^{−cR^{1+3δ/2}} by Theorem 4.3. With T = R^{2−δ} this is R⁴T^{−3/2} = R^{1+3δ/2}. So the upper bound of Theorem 1 for 1 ≤ T ≤ R²/log²R follows from their arguments. For R²/log²R ≤ T ≤ R²/log R the larger range in Lemma 3 is needed.
- *Lower bound of Theorem 1.* Section 9.2 (lower bound of Theorem 1.5) perturbs z^n e^{zR^{δ−1}−R^δ}/√n!, 0 < δ < 1, n = R². Lemma 9.7: with probability at least e^{−CR^{1+3δ/2}} the points of a disc of radius R with |z−a_z| ≥ R/100 have the area at least e^{−CR^{2−δ}}; in the proof they are found in one basin, or in basins with sinks at the distance ≥ 2R from the origin. This is the order of Theorem 1 at T = R^{2−δ}; the step to the basin of a given point is an averaging argument that costs a power of R. So for T = R^γ with a fixed γ ∈ (1,2) the lower bound of Theorem 1 is close to their proof. Section 10.2 treats T = const. by a counting argument. Not there: the range between T = const. and T = R, a bound that is uniform up to T = R²/log R, and one construction for all T.

**Poisson points.** S. Chatterjee, R. Peled, Y. Peres, D. Romik, *Phase transitions in gravitational allocation*, Geom. Funct. Anal. 20 (2010), 870–917 (arXiv:0903.4647), Theorem 1.2: for the gravitational allocation to a Poisson process in ℝ^d, d ≥ 3, the probability that the cell of the origin has more than the volume exp(−R^γ) outside the ball of radius R around its star is exp(−R^{f_d(γ)+o(1)}), with explicit f_d. Theorem 1 is the analogue for the Gaussian entire function: f(γ) = 4 − 3γ/2 for 0 ≤ γ ≤ 2 and f(γ) = 1 for γ ≥ 2 (by "All T" above), with bounds up to constants in the exponent. This paper should be cited.

**Not found:** the two-sided bound of Theorem 1 in the whole range of T, the variable X_z, the exponent 7/5 (arXiv: seven queries; one web search). So Theorem 1 is new in this form as far as I can tell, but close to [NSV]; Theorem 2 is new as far as I can tell. No result showed text from this repository.
