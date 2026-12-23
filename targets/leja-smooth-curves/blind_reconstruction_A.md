Curated by Paata Ivanisvili

# Blind reconstruction A — target `leja-smooth-curves` (problem N162), level 1

Version 4, 22 December 2026 (Pacific time). Versions 1–3 (00:12–01:07 PT) had only weaker bounds for general Γ, and the theorem for Γ on a line or a circle. This version has a complete proof. How it was found, and what was read when, is recorded in §10.

## 0. Result

| Claim (Theorem 1) | Verdict | Proof |
|---|---|---|
| The points x_j are pairwise distinct | **VALID** | §1 |
| Item 1, ‖w_n‖_K ≤ C n^C cap(K)^n | **VALID** | §5 |
| Item 2, \|w_n′(x_k)\| ≥ C⁻¹ n^{−C} cap(K)^n | **VALID** | §6 |
| Item 3, Λ_n ≤ C n^C | **VALID** | §6 |

The proof in §§1–6 is complete, for every K with (S) and every 0 < τ ≤ 1. The statement needs no correction.

**Idea.** Let M_t = log(‖w_t‖_K/cap(K)^t) and M* = max_{t≤n}M_t.
1. In the coordinate given by the equilibrium measure, log|z−ζ| on a component of Γ is the kernel of a circle or of an interval plus a smooth kernel with zero mean. Smooth linear statistics of the points are O(M*) (§2).
2. The argument of the Key Lemma of the source paper also works on a circle, in the angular coordinate, because log|sin| is concave. The smooth part of the kernel costs only C|x−x_k|M* (§3). Hence u_t = log|w_t|−t log cap(K) is Lipschitz with constant CM*, up to an error C log n (§4).
3. Smear the points at a small fixed scale r. Let E_t be the energy of the smeared points minus t times the equilibrium measure. When the point x_t is added, E changes by at most −2M_t + CrM* + C_r log n. So at its maximum M_t is small, and then step 2 and interpolation give max E_t ≤ C r^{1/2}M*². On the other hand M_t ≤ C(log(1/r))^{1/2}E_t^{1/2} + CrM* + C_r log n. For small r this gives M* ≤ ½M* + C log n (§5).

**Imported facts.**
(T1) Koebe's growth theorem: if f is univalent in 𝔻 and f(0) = 0, then |f(ζ)| ≤ |f′(0)||ζ|/(1−|ζ|)².
(T2) cap(E) ≥ diam(E)/4 for compact connected E; ‖p‖_K ≥ cap(K)^k for a monic polynomial p of degree k (Ransford, Thms 5.3.2 and 5.5.4).
(T3) If K is regular with equilibrium measure μ, then ∫log|z−ζ|dμ(ζ) = log cap(K) + g(z), with g = 0 on K̂ (Frostman).
(T4) If λ is a real measure with compact support, λ(ℂ) = 0 and finite energy, then I(λ) = ∬log(1/|u−v|)dλdλ ≥ 0, with equality only for λ = 0 (Saff–Totik, Lemma I.1.8).
(T5) The Separation Lemma, as quoted in the statements file.
(T6) A positive harmonic function that vanishes continuously on an open C^∞ arc of the boundary is C^∞ up to this arc, and its inner normal derivative there is positive (elliptic regularity, Hopf).
(T7) Fredholm theory in the Sobolev spaces H^k(𝕋), 𝕋 = ℝ/2πℤ. An even C^∞ function of σ is a C^∞ function of σ² (Whitney).

Constants C depend only on K and τ and may change from line to line. Constants C_r may also depend on the scale r of §5. No constant depends on x_0.

---

## 1. Preliminaries

**The hull.** K̂ is the union of the Γ_i and of the interiors of those Γ_i that are curves. Indeed Ω is contained in the unbounded component V of ℂ∖Γ; V is connected and does not meet ∂Ω = Γ, so V = Ω. Hence every component of K̂ has diameter at least d_0 := min_i diam Γ_i > 0, and x_0 lies either on Γ or inside one of the curves Γ_i.

**Distinct points.** For j ≥ 1, |w_j(x_j)| ≥ τ‖w_j‖_K > 0, since K is infinite. So x_j ≠ x_i for all i < j.

**Lemma 1.** If dist(z,K) ≤ d_0/16, then g(z) ≤ (8 dist(z,K)/d_0)^{1/2}. So K is regular. (Only diam E ≥ d_0 for every component E of K̂ is used.)
*Proof.* Let z ∈ Ω, let p ∈ K̂ be a nearest point, d = |z−p| = dist(z,K), and let E be the component of K̂ containing p. A bounded component W of ℂ∖E would lie in K̂, because ∂W ⊂ E ⊂ K̂, and then W∪E would be a connected subset of K̂ larger than E. So ℂ̂∖E is connected; it is simply connected and contains Ω, and g ≤ g_E, the Green function of ℂ̂∖E with pole ∞. Let Ψ : {|w| > 1} → ℂ̂∖E be conformal, Ψ(w) = cap(E)w + O(1). For a ∈ E the function f(ζ) = 1/(Ψ(1/ζ)−a) is univalent in 𝔻, f(0) = 0, |f′(0)| = 1/cap(E). By (T1), |Ψ(w)−a| ≥ cap(E)(|w|−1)²/|w|. Write z = Ψ(w). By (T2) d ≤ d_0/16 ≤ cap(E)/4, so (|w|−1)²/|w| ≤ d/cap(E) ≤ 1/4. This excludes |w| ≥ 2, so (|w|−1)² ≤ 2d/cap(E), and g_E(z) = log|w| ≤ |w|−1 ≤ (2d/cap(E))^{1/2} ≤ (8d/d_0)^{1/2}. ∎

**Lemma 2.** There is c = c(K,τ) > 0 with |x_i−x_j| ≥ cn^{−2} for 0 ≤ i ≠ j < n, n ≥ 1.
*Proof.* (T5) with δ = n^{−2}: for n ≥ n_1, Lemma 1 gives nG(n^{−2}) ≤ C, so |x_i−x_j| ≥ τn^{−2}e^{−C}. For n < n_1 use the bound for n_1. ∎

---

## 2. Coordinates on Γ, the kernel, smooth statistics

**2.1 Coordinates.** Let m_i = μ(Γ_i) > 0. There are maps z_i : 𝕋 → Γ_i such that μ|_{Γ_i} is the image of m_i dθ/2π, and
* if Γ_i is a curve, z_i is a C^∞ diffeomorphism;
* if Γ_i is an arc, z_i(θ) = γ_i(cos θ) with an injective C^∞ map γ_i : [−1,1] → Γ_i, γ_i′ ≠ 0.

*Proof.* On a curve dμ = (2π)^{−1}(∂g/∂n)ds with a positive C^∞ density by (T6). Take θ = 2πμ(arc from a base point)/m_i. On an arc the same holds away from the end points, with the sum of the two normal derivatives. Near an end point e let γ(s), s ≥ 0, be a regular C^∞ parametrisation, γ(0) = e. Then γ(s)−e = s q(s) with q ∈ C^∞, q(0) ≠ 0. The map ζ ↦ e+ζ² sends the regular C^∞ curve S = {σ√q(σ²) : |σ| < ε} two-to-one onto Γ_i near e, and one side of S conformally onto a neighbourhood of e minus Γ_i. On that side g(e+ζ²) is positive and harmonic, and it vanishes on S. By (T6), μ(γ([0,σ²])) = ∫_{−σ}^{σ}ϱ with a positive C^∞ density ϱ. This is an odd C^∞ function of σ, so it equals σF(σ²) with F ∈ C^∞, F(0) > 0. Put θ = πμ(γ([0,s]))/m_i. Then θ² = (π/m_i)²sF(s)² is a C^∞ function of s with positive derivative at s = 0, and so is 1−cos θ. At the other end point use π−θ. So s ↦ cos θ is a C^∞ diffeomorphism onto [−1,1], and its inverse defines γ_i. ∎

We call θ (on a curve) or s = cos θ (on an arc) *the coordinate* on Γ_i. Distances |z−z′| on Γ_i are comparable with distances of the coordinates. C^k(Γ) refers to derivatives in the coordinate, and H^k(Γ) to the Sobolev norm in θ ∈ 𝕋 on every component, functions on an arc being regarded as even functions of θ. So ‖·‖_{H^k} ≤ C‖·‖_{C^k}, and L²(μ) is H^0 up to equivalence.

**2.2 The kernel.** Let K(z,ζ) = log(|z−ζ|/cap(K)). By (T3) and Lemma 1
 ∫K(z,ζ)dμ(ζ) = 0 for z ∈ Γ. (1)
Let L(θ) = log|1−e^{iθ}| = log(2|sin(θ/2)|) = −Σ_{k≥1}k^{−1}cos kθ. Write K = 𝓛 + h, where 𝓛(z,ζ) = 0 if z, ζ lie on different components, and
 𝓛(z_i(θ),z_i(φ)) = L(θ−φ) on a curve, 𝓛(z_i(θ),z_i(φ)) = L(θ−φ)+L(θ+φ) = log(2|cos θ−cos φ|) on an arc.
Then h is symmetric and C^∞ in the coordinates of z and ζ, because the quotients (z_i(θ)−z_i(φ))/(e^{iθ}−e^{iφ}) and (γ_i(s)−γ_i(s′))/(s−s′) are C^∞ without zeros. Since L has mean 0, (1) gives
 ∫h(z,ζ)dμ(ζ) = 0 for z ∈ Γ, (2)
and the same for the derivatives of h in z.

**Lemma 3.** Let 𝒦ψ(ζ) = ∫K(z,ζ)ψ(z)dμ(z). For every k ≥ 0 and every φ ∈ H^{k+1}(Γ) with ∫φdμ = 0 there is exactly one ψ ∈ H^k(Γ) with 𝒦ψ = φ and ∫ψdμ = 0, and ‖ψ‖_{H^k} ≤ C_k‖φ‖_{H^{k+1}}.
*Proof.* Let 𝒦_0 be the operator with kernel 𝓛. On Γ_i it multiplies the l-th Fourier coefficient by −c_im_i/(2|l|) for l ≠ 0 and by 0 for l = 0, with c_i = 1 for a curve and c_i = 2 for an arc. Let Πψ be the function that is equal to the mean of ψ on each component. Then 𝒜 := 𝒦_0+Π is an isomorphism H^k(Γ) → H^{k+1}(Γ) for every k, and 𝓡 := 𝒦−𝒜 has a C^∞ kernel. Hence 𝒦 = 𝒜(1+𝒮) with 𝒮 = 𝒜^{−1}𝓡 compact on H^k and mapping H^k into C^∞. So 1+𝒮 is Fredholm of index 0. If 𝒦ψ = 0, then ψ = −𝒮ψ ∈ C^∞. Let ν = ψμ − (∫ψdμ)μ (ψ real without loss of generality). ν is neutral, and ∫K(z,ζ)dν(z) = 𝒦ψ(ζ) − 0 = 0 for ζ ∈ Γ by (1), so I(ν) = −∬K dνdν = 0 and ν = 0 by (T4). So the kernel of 𝒦 consists of the constants, which belong to it by (1). The range of 𝒦 in H^{k+1}(Γ) is therefore closed of codimension 1. By (1) it is contained in {∫φdμ = 0}, so it is equal to this space. The estimate is the open mapping theorem. ∎

**2.3 The points as a measure.** Fix n ≥ 1. If x_0 ∉ Γ, let ω be the harmonic measure at x_0 of the interior of the curve Γ_i that surrounds x_0; then ∫log|z−ζ|dω(ζ) = log|z−x_0| for z ∈ Γ. For t ≤ n let η_t = Σ_{j<t}δ_{x_j}, where δ_{x_0} is replaced by ω if x_0 ∉ Γ. η_t is a positive measure on Γ of mass t. For z ∈ Γ put
 u_t(z) = log|w_t(z)| − t log cap(K) = ∫K(z,ζ)dη_t(ζ). Then u_t ≤ M_t := log(‖w_t‖_K/cap(K)^t) and ∫u_tdμ = 0. (3)
So M_t ≥ 0. Put M_0 = 0 and M* = max_{0≤t≤n}M_t.

**Lemma 4.** For 1 ≤ t ≤ n and φ ∈ H²(Γ), |∫φdη_t − t∫φdμ| ≤ C‖φ‖_{H²}M_t. Consequently there is C_A = C_A(K) such that, with N := C_A(M*+1),
 ‖∫h(·,ζ)d(η_t−η_{t′})(ζ)‖_{C²(Γ)} ≤ N for 0 ≤ t′ ≤ t ≤ n. (4)
*Proof.* We may assume ∫φdμ = 0. Take ψ from Lemma 3 with k = 1, so ‖ψ‖_∞ ≤ C‖ψ‖_{H¹} ≤ C‖φ‖_{H²}. By Fubini ∫φdη_t = ∫ψu_tdμ. By (3) ∫|u_t|dμ = 2∫u_t⁺dμ ≤ 2M_t. This proves the first claim. For (4) apply it to φ = ∂_z^a h(z,·), a ≤ 2, which has mean 0 by (2). ∎

---

## 3. The Key Lemma on curves and arcs

This section follows the proof of the Key Lemma in the source paper (Lemma 2 there), with random reference points. New are the use on a circle and part (iii).

**3.1 Relative coordinates.** Fix a component Γ_i and p ∈ Γ_i. For z ∈ Γ_i let y(z) be the coordinate of z minus the coordinate of p, reduced to (−π,π] if Γ_i is a curve. Put ρ(v) = 2|sin(v/2)|, D = π for a curve, and ρ(v) = 2|v|, D = 2 for an arc. Then |y| ≤ D and 𝓛(z,ζ) = log ρ(y(z)−y(ζ)) on Γ_i. We use four facts.
 (a) ρ(v)/ρ(u) ≤ (π/2)|v|/|u| if 0 < |u| ≤ D.
 (b) ρ(v)/ρ(u) ≤ v/u if 0 < u ≤ v ≤ 2D.
 (c) ρ(u) ≤ ρ(v) if 0 ≤ u ≤ v ≤ D.
 (d) If 0 < A,B ≤ D, |y| ≤ D and y ∉ (−A,B), then x ↦ log ρ(x−y) is concave on [−A,B].
(For a curve: (2/π)|u| ≤ ρ(u) for |u| ≤ π, and ρ(v) ≤ |v|; sin x/x decreases on (0,π]; in (d) x−y stays in [−2π,0] or in [0,2π], where log|sin(·/2)| is concave.)
Let λ ∈ (0,1) be the solution of (π/2)(e^λ−1)exp(e^λ) = 1. In particular (π/2)(e^λ−1) < 1.

**Lemma 5.** Let q ≥ 1, 0 < Δ ≤ D, y_1,…,y_{q−1} ∈ [−D,D] with |y_j| ≥ Δ, and 0 < y_q ≤ D. There are random variables R_{q−1} = y_q, R_{q−2},…,R_0 with R_{j−1} ∈ {R_j, y_j} for 1 ≤ j < q such that
 (i) the number of j with R_{j−1} ≠ R_j is at most 3λ⁻¹log(D/Δ)+1;
 (ii) E{log(|R_0|/y_q) + Σ_{j=1}^{q−1}log[ρ(R_j−y_j)/ρ(y_j)]} ≤ C(1+log(D/Δ)), C absolute;
 (iii) if c_0,…,c_{q−1} are C² functions on an interval that contains 0 and all y_j, and if |(Σ_{j∈J}c_j)′| ≤ N and |(Σ_{j∈J}c_j)″| ≤ N for every interval J of indices, then |E Σ_{j=0}^{q−1}[c_j(R_j)−c_j(0)]| ≤ C N y_q, C absolute.

*Proof.* **Tail.** Let q′ be the largest j < q with y_j < 0, and q′ = 0 if there is none. For q′ < j < q we have y_j > 0. Put R_{j−1} = y_j if y_j < e^{−λ}R_j ("switch"), and R_{j−1} = R_j otherwise. Then 0 < R_j ≤ y_q and
 ρ(R_j−y_j)/ρ(y_j) ≤ R_j/R_{j−1}, with an extra factor π/2 if there is a switch at j. (5)
Indeed, if y_j ≥ R_j, the left side is ≤ 1 by (c). If e^{−λ}R_j ≤ y_j < R_j, it is ≤ (π/2)(e^λ−1) < 1 by (a). If y_j < e^{−λ}R_j, use (a).
**Two-sided stages.** If q′ ≥ 1, let B_1 = R_{q′} > 0 and A_1 = −y_{q′} > 0. Start with the interval (−A_1,B_1) and go down from j = q′−1 to j = 1. If (−A,B) is the current interval and y_j ∈ (−e^{−λ}A, e^{−λ}B), replace −A by y_j if y_j < 0, and B by y_j if y_j > 0. Otherwise keep the interval. Let (−A_s,B_s), 1 ≤ s ≤ l, be the successive intervals, created at the indices q′ = q_1 > q_2 > … > q_l, and put q_{l+1} = 0. Stage s consists of the indices q_{s+1} ≤ j < q_s. Let R^{(l)}, R^{(l−1)},…,R^{(1)} be a martingale with R^{(s)} ∈ {−A_s,B_s} and mean 0. It exists and is unique in law: R^{(s+1)} ∈ [−A_s,B_s], and a random variable with values −A_s, B_s is determined by its conditional mean. Put R_j = R^{(s)} for j in stage s. So
 P(R^{(s)} = −A_s) = α_s := B_s/(A_s+B_s), P(R^{(s)} = B_s) = β_s := A_s/(A_s+B_s), E R^{(s)} = 0, E(R^{(s)})² = A_sB_s. (6)
The rule R_{j−1} ∈ {R_j,y_j} holds at j = q′, because R_{q′} = B_1 and R_{q′−1} ∈ {B_1,−A_1}. At j = q_{s+1} one end point of (−A_{s+1},B_{s+1}) is y_j and the other one is also an end point of (−A_s,B_s). If R^{(s+1)} is this common end point, then R^{(s)} = R^{(s+1)} by the martingale property. So the rule holds there, too.

*(i)* A switch in the tail multiplies the reference by less than e^{−λ}, and the new reference is ≥ Δ. So there are at most λ⁻¹log(D/Δ) of them. There may be one switch at q′. Each change of A multiplies it by less than e^{−λ}, and A ≥ Δ; the same is true for B, which is ≥ Δ after its first change. So l−1 ≤ 2λ⁻¹log(D/Δ).

*(ii)* Let j ≥ 1 be in stage s, and j ≠ q_{s+1}. Then y_j ∉ (−e^{−λ}A_s,e^{−λ}B_s), and
 E log[ρ(R^{(s)}−y_j)/ρ(y_j)] ≤ 0. (7)
If y_j ∉ (−A_s,B_s), this is (d), Jensen's inequality and E R^{(s)} = 0. Otherwise let y_j = −A_se^{−v} with 0 < v ≤ λ (the other side is symmetric). By (a) for R^{(s)} = −A_s and (b) for R^{(s)} = B_s, the left side is at most
 α_slog[(π/2)(e^v−1)] + β_slog[1+(B_s/A_s)e^v] ≤ α_s{log[(π/2)(e^v−1)] + e^v} ≤ 0,
because β_sB_s/A_s = α_s, and by the choice of λ.
Now let j = q_{s+1}, 1 ≤ s < l, say y_j = −A_{s+1}, so B_{s+1} = B_s. By (a), Jensen and E|R^{(s)}| = 2A_sB_s/(A_s+B_s) ≤ 2A_s,
 E log[ρ(R^{(s)}−y_j)/ρ(y_j)] ≤ log[(π/2)(2A_s+A_{s+1})/A_{s+1}] ≤ log(3π/2) + log[A_sB_s/(A_{s+1}B_{s+1})]. (8)
The case y_j = B_{s+1} is symmetric. At j = q′ the logarithm is ≤ log[(π/2)(A_1+B_1)/A_1] by (a).
Add up (5), (7), (8). If q′ = 0, the sum in (ii) is at most log(π/2) times the number of switches. If q′ ≥ 1, it is at most
 C(1+log(D/Δ)) + log(y_q/B_1) + log[(A_1+B_1)/A_1] + log[A_1B_1/(A_lB_l)] + α_llog A_l + β_llog B_l − log y_q
 = C(1+log(D/Δ)) + log[(A_1+B_1)/A_l] + α_llog(A_l/B_l).
Here A_1+B_1 ≤ 2D, A_l ≥ Δ, and with x = B_l/A_l the last term is (x/(1+x))log(1/x) ≤ 1.

*(iii)* In the tail the reference is constant on blocks of consecutive indices, and its values on these blocks decrease from y_q by factors less than e^{−λ}. A block with reference b contributes at most Nb, together at most Ny_q/(1−e^{−λ}). In stage s let c be the sum of the c_j over the stage. By Taylor's formula and (6), |E c(R^{(s)})−c(0)| ≤ ½N·A_sB_s; the first-order term vanishes. As A_{s+1}B_{s+1} ≤ e^{−λ}A_sB_s, all stages together contribute at most ½N A_1B_1/(1−e^{−λ}) ≤ CNy_q, because A_1 ≤ D ≤ π and B_1 ≤ y_q. ∎

**Lemma 6.** Let 1 ≤ t ≤ n, 0 ≤ k < t, x_k ∈ Γ_i and x ∈ Γ_i∖{x_j : j < t}. Then
 log|L_{k,t}(x)| ≤ CN|x−x_k| + C log(n+1), (9)
 D_{k,t} := log|w_t′(x_k)| − t log cap(K) ≥ u_t(x) − CN|x−x_k| − C log(n+1). (10)
*Proof.* Let X_{t−1} = x and X_{j−1} ∈ {X_j,x_j} for k < j < t, all X_j ∈ Γ_i, and let m be the number of j with X_{j−1} ≠ X_j. If X_{j−1} = x_j, then |w_j(X_j)| ≤ τ⁻¹|w_j(x_j)| = τ⁻¹|w_j(X_{j−1})|, because j ≥ 1. So |w_{j+1}(X_j)| = |X_j−x_j||w_j(X_j)| gives, going down from t to k+1,
 |w_t(x)| ≤ τ^{−m}|w_{k+1}(X_k)|Π_{k<j<t}|X_j−x_j|, |w_{k+1}(X_k)| ≤ τ⁻¹|X_k−x_k||w_k(x_k)|.
(For k = 0 the last inequality is trivial, since w_0 = 1.) Divide by |x−x_k||w_t′(x_k)| = |x−x_k||w_k(x_k)|Π_{k<j<t}|x_k−x_j|:
 |L_{k,t}(x)| ≤ τ^{−m−1}(|X_k−x_k|/|x−x_k|)Π_{k<j<t}|X_j−x_j|/|x_k−x_j|. (11)
Let j_1 < … < j_{q−1} be the j ∈ (k,t) with x_j ∈ Γ_i. Apply Lemma 5 with p = x_k, y_a = y(x_{j_a}) for a < q and y_q = y(x), after a reflection of the coordinate if y(x) < 0. By Lemma 2 we can take Δ = cn^{−2}. Let X_j be the point with relative coordinate R_a for j_a ≤ j < j_{a+1} (with j_q := t), and with relative coordinate R_0 for k ≤ j < j_1. This is an admissible choice in (11). By definition of K,
 log(|X_j−x_j|/|x_k−x_j|) = K(X_j,x_j)−K(x_k,x_j) = h(X_j,x_j)−h(x_k,x_j) + [log(ρ(R_a−y_a)/ρ(y_a)) if j = j_a].
Take the logarithm of (11) and then the expectation; the left side is not random. By Lemma 5(i) the powers of τ cost C log(n+1). |X_k−x_k|/|x−x_k| ≤ C|R_0|/y_q, so by Lemma 5(ii) this factor and the terms with ρ cost C log(n+1). For the terms with h use Lemma 5(iii), where c_a is the sum of h(·,x_j) over the j > k with reference R_a. Sums of consecutive c_a have the form ∫h(·,ζ)d(η_{t″}−η_{t′})(ζ) with 1 ≤ t′ ≤ t″ ≤ n, so (4) gives the hypothesis of (iii). The cost is CNy_q ≤ CN|x−x_k|. This is (9). Since |w_t(x)| = |L_{k,t}(x)||x−x_k||w_t′(x_k)| and |x−x_k| ≤ C, (10) follows. ∎

---

## 4. u_t is Lipschitz at large scales

**Lemma 7.** For 1 ≤ t ≤ n and x, y ∈ Γ_i∖{x_j : j < t}
 u_t(x) ≥ u_t(y) − CN|x−y| − C log(n+1) − 3log⁺(1/dist(x,{x_j}_{j<t})).
*Proof.* Let P = Γ_i∩{x_j : j < t}, and on Γ_i let
 u° = Σ_{p∈P}𝓛(·,p) + H, H = ∫h(·,ζ)dη(ζ), with η = η_t if x_0 ∈ Γ and η = η_t−η_1 if x_0 ∉ Γ.
By (4), ‖H‖_{C²} ≤ N. We have u_t = u° if x_0 ∈ Γ, and u_t = u°+K(·,x_0) if x_0 ∉ Γ. Since K ≤ C and K(x,x_0) ≥ −C−log⁺(1/|x−x_0|), we get
 u° ≥ u_t−C, and u_t(x) ≥ u°(x)−C−log⁺(1/|x−x_0|) (without the last term if x_0 ∈ Γ).
So it is enough to show u°(x) ≥ u_t(y) − CN|x−y| − C log(n+1) − 2log⁺(1/dist(x,P)). If p = x_k ∈ P, then the value at p of the function u°−𝓛(·,p) is D_{k,t} + O(1) − [K(p,x_0) if x_0 ∉ Γ] ≥ D_{k,t}−C, so by (10)
 (u°−𝓛(·,p))(p) ≥ u_t(y) − CN|p−y| − C log(n+1). (12)
We measure distances in the coordinate, on a curve along 𝕋. Let I be the segment from x to y (the shorter one on a curve). If P = ∅, then u° = H and the claim is clear. Let P ≠ ∅.

*Case 1: Γ_i is an arc and no point of P lies beyond x, seen from y.* Say x < y in the coordinate s; so all points of P are > x. If P∩I = ∅, then |x−p| ≥ |y−p| in the coordinate for all p ∈ P, so u°(x) ≥ u°(y)−N|x−y| ≥ u_t(y)−C−N|x−y|. If P∩I ≠ ∅, let b be its smallest point and v = u°−𝓛(·,b). For p ∈ P∖{b}, |x−p| ≥ |b−p|. So v(x) ≥ v(b)−N|x−b|, and (12) with p = b gives v(x) ≥ u_t(y)−CN|x−y|−C log(n+1), as |x−b|+|b−y| = |x−y|. Finally u°(x) = v(x)+𝓛(x,b) ≥ v(x)−C−log⁺(1/|x−b|).

*Case 2: otherwise.* Then, going from x in the direction opposite to y, there is a first point a ∈ P.
(α) P∩I = ∅. Let v = u°−𝓛(·,a) on the segment [a,y], which contains x and has no point of P except a. The functions L and log|s| are concave between their singularities, so v″ ≤ N on [a,y]. By (12) v(a) ≥ u_t(y)−CN|a−y|−C log(n+1), and v(y) ≥ u°(y)−C ≥ u_t(y)−C. Let σ = |x−a|/|y−a|. Then v(x) ≥ (1−σ)v(a)+σv(y)−½Nσ(1−σ)|y−a|². As (1−σ)|y−a| = |x−y|, we get v(x) ≥ u_t(y)−CN|x−y|−C log(n+1), and u°(x) ≥ v(x)−C−log⁺(1/|x−a|).
(β) P∩I ≠ ∅. Let b be the first point of P on the way from x to y. If b = a (this happens on a curve with |P| = 1), then u°−𝓛(·,a) = H, and H(x) ≥ H(a)−N|x−b| together with (12) and |x−b|+|b−y| = |x−y| gives the claim. If b ≠ a, let v = u°−𝓛(·,a)−𝓛(·,b) on the segment [a,b] ∋ x. Again v″ ≤ N, and since 𝓛 ≤ C, (12) bounds v(a) and v(b) from below by u_t(y)−CN|a−y|−C log(n+1) and u_t(y)−CN|b−y|−C log(n+1). Let σ = |x−a|/|b−a|, so (1−σ)|b−a| = |x−b|. Then (1−σ)|a−y|+σ|b−y| ≤ (1−σ)|a−b|+|b−y| = |x−y|, and σ(1−σ)|b−a|² ≤ C|x−y|. So v(x) ≥ u_t(y)−CN|x−y|−C log(n+1), and u°(x) ≥ v(x)−C−log⁺(1/|x−a|)−log⁺(1/|x−b|). ∎

---

## 5. The energy of the smeared points; proof of item 1

**5.1 Smearing.** Let κ ≥ 0 be an even C^∞ function with support in [−1,1] and ∫κ = 1. Let 0 < r < 1/2 and κ_r(θ) = r⁻¹κ(θ/r). For a function F on Γ let
 (S_rF)(z_i(θ)) = ∫F(z_i(θ−φ))κ_r(φ)dφ
on each Γ_i. On an arc this is again an even function of θ, so S_rF is well defined. S_r preserves the integrals ∫_{Γ_i}F dμ. For x ∈ Γ let σ_x be the probability measure with ∫F dσ_x = (S_rF)(x). For 1 ≤ t ≤ n put
 η̂_t = ∫σ_ζ dη_t(ζ), U_t(z) = ∫K(z,ζ)dη̂_t(ζ), E_t = I(η̂_t−tμ).
By (1), ∫U_tdμ = 0 and
 E_t = −∬K dη̂_tdη̂_t = −∫U_td(η̂_t−tμ) ≥ 0. (13)
In the same way I(σ_x−μ) = −∬K dσ_xdσ_x ≤ C log(2/r), because S_r^{(z)}S_r^{(ζ)}𝓛 ≥ −2log(1/r)−C and |h| ≤ C. By convexity of I also I(σ_ω−μ) ≤ C log(2/r) for σ_ω = ∫σ_ζdω(ζ), so E_1 ≤ C log(2/r) in all cases.

*Comparison of U_t and u_t.* Since κ_r is even, smearing 𝓛(z,ζ) in z or in ζ gives the same function. This is clear for L(θ−φ), and for L(θ−φ)+L(θ+φ) both operations replace L by L∗κ_r. So
 U_t−S_ru_t = ∫q(·,ζ)dη_t(ζ), q(z,ζ) = (S_r^{(ζ)}−S_r^{(z)})h(z,ζ), ∫q(z,ζ)dμ(ζ) = 0 by (2).
The H²-norms of q(z,·) and ∂_θq(z,·) are ≤ Cr, with θ the parameter of z. By Lemma 4
 |U_t−S_ru_t| + |∂_θ(U_t−S_ru_t)| ≤ CrN. (14)

**Lemma 8.** There are C = C(K,τ) and C_r = C(K,τ,r) such that, with G := C_rlog(n+1), for 1 ≤ t ≤ n
 (a) (S_r²u_t)(x_t) ≥ M_t − CrN − G;
 (b) ‖U_t‖_∞ + ‖∂_θU_t‖_∞ ≤ CN + G;
 (c) E_t ≤ C(N+G)^{3/2}(M_t+rN)^{1/2}.
*Proof.* The set of θ with dist(z_i(θ),{x_j}_{j<t}) < ε is covered by 2t intervals of length ≤ Cε^{1/2}. So for every interval J ⊂ 𝕋 of length ≤ 4r
 ∫_J log⁺(1/dist(z_i(θ),{x_j}_{j<t}))dθ ≤ ∫_0^∞min(4r, Cne^{−v/2})dv ≤ C_rlog(n+1). (15)
(a) x_t ∈ Γ is different from the x_j, j < t, and u_t(x_t) ≥ M_t−log(1/τ) by the choice rule. Use Lemma 7 with y = x_t and average it with the kernel κ_r∗κ_r, which is ≤ C/r and supported in [−2r,2r]. By (15) this is (a).
(b) Let A = sup{u_t(z_i(θ)) : |θ−θ_0| ≤ r}. By Lemma 7, with y such that u_t(y) ≥ A−1, and by (15), ∫_{|θ−θ_0|≤r}(A−u_t(z_i(θ)))dθ ≤ r(CrN+C_rlog(n+1)). Since ∫κ_r′ = 0 and |κ_r′| ≤ Cr⁻², |∂_θS_ru_t| ≤ Cr⁻²∫_{|θ−θ_0|≤r}(A−u_t) ≤ CN+C_rlog(n+1) at θ_0. With (14) we get the bound for ∂_θU_t. So the oscillation of U_t on each Γ_i is bounded in the same way. Its mean is bounded as well: ∫_{Γ_i}U_tdμ = ∫_{Γ_i}u_tdμ + O(rN) and
 ∫_{Γ_i}u_tdμ = ∫f_idη_t, f_i(ζ) = ∫_{Γ_i}K(z,ζ)dμ(z) = ∫_{Γ_i}h(z,ζ)dμ(z), (16)
where f_i ∈ C^∞ and ∫f_idμ = 0 by (1), so |∫_{Γ_i}u_tdμ| ≤ CM_t ≤ CN by Lemma 4.
(c) η̂_t−tμ = ψμ with ψ ∈ C^∞(Γ), ∫ψdμ = 0, and 𝒦ψ = U_t. By Lemma 3 with k = 0, ‖ψ‖_{L²} ≤ C‖U_t‖_{H¹}. So (13) gives E_t = −∫U_tψdμ ≤ C‖U_t‖_{L²}‖U_t‖_{H¹}. By (14), U_t ≤ S_ru_t+CrN ≤ M_t+CrN, and ∫U_tdμ = 0; so ∫|U_t|dμ = 2∫U_t⁺dμ ≤ 2(M_t+CrN) and ‖U_t‖²_{L²(μ)} ≤ 2‖U_t‖_∞(M_t+CrN). Insert (b). ∎

**5.2 The increment.** For 1 ≤ t < n, η̂_{t+1} = η̂_t+σ_{x_t}, and therefore
 E_{t+1} = E_t − 2(S_rU_t)(x_t) + I(σ_{x_t}−μ). (17)
For 1 ≤ t ≤ n the Cauchy–Schwarz inequality for the form I on neutral measures gives
 (S_rU_t)(x_t) = ∬K dη̂_tdσ_{x_t} ≤ (E_t·I(σ_{x_t}−μ))^{1/2} ≤ C(E_tlog(2/r))^{1/2}. (18)

**5.3 Proof of item 1.** We may enlarge C_r so that G ≥ 1, and G ≥ C log(2/r) for the bounds of E_1 and I(σ_x−μ) above. The numbers r and C_r will depend only on K and τ.

*If G > rN,* then M* ≤ CN ≤ (C C_r/r)log(n+1).

*If G ≤ rN,* then N ≥ 1/r. By Lemma 8(a) and (14)
 (S_rU_t)(x_t) ≥ M_t − CrN for 1 ≤ t ≤ n. (19)
Let E_T be the largest of E_1,…,E_n. If T = 1, then E_T ≤ G ≤ rN ≤ r^{1/2}N². If T ≥ 2, let t = T−1. By (17), 2(S_rU_t)(x_t) ≤ I(σ_{x_t}−μ) ≤ G ≤ rN, so M_t ≤ CrN by (19), and Lemma 8(c) gives E_t ≤ C(2N)^{3/2}(CrN)^{1/2} ≤ Cr^{1/2}N². By (17) and Lemma 8(b), E_T ≤ E_t+2‖U_t‖_∞+G ≤ Cr^{1/2}N²+CN ≤ Cr^{1/2}N², since N ≤ rN². So in all cases
 E_t ≤ Cr^{1/2}N² for 1 ≤ t ≤ n.
By (19) and (18), M_t ≤ C(r^{1/2}log(2/r))^{1/2}N + CrN ≤ C_*r^{1/8}(M*+1) for 1 ≤ t ≤ n, where C_* depends only on K and τ. Fix r with C_*r^{1/8} ≤ 1/2. Taking the maximum over t, we get M* ≤ ½(M*+1), so M* ≤ 1.

In both cases
 M* ≤ C log(n+1), N ≤ C log(n+1), C = C(K,τ). (20)
In particular ‖w_n‖_K = e^{M_n}cap(K)^n ≤ C n^C cap(K)^n. This is item 1. ∎

---

## 6. Proof of items 2 and 3

*Item 2 for x_k ∈ Γ.* Let x_k ∈ Γ_i. By (16), Lemma 4 and (20), ∫_{Γ_i}u_ndμ ≥ −C log(n+1). So there is x ∈ Γ_i∖{x_j : j < n} with u_n(x) ≥ −C log(n+1). By (10) with t = n and (20), log|w_n′(x_k)|−n log cap(K) ≥ −C log(n+1).

*Item 3.* Let x_k ∈ Γ_i and z ∈ Γ. If z ∈ Γ_i, then |L_{k,n}(z)| ≤ Cn^C by (9) and (20) (at the points x_j the value is 0 or 1). If z ∈ Γ∖Γ_i, then |z−x_k| ≥ c, and |L_{k,n}(z)| = |w_n(z)|/(|z−x_k||w_n′(x_k)|) ≤ Cn^C by item 1 and item 2 for x_k ∈ Γ. By the maximum principle |L_{k,n}| ≤ Cn^C on K̂ ⊃ K. If x_0 ∉ Γ, the remaining polynomial is L_{0,n} = 1−Σ_{k≥1}L_{k,n}, so |L_{0,n}| ≤ Cn^C on K. Summation gives Λ_n ≤ Cn^C.

*Item 2 for x_0 ∉ Γ.* Let z ∈ Γ with |w_n(z)| = ‖w_n‖_K ≥ cap(K)^n (T2). Then |w_n′(x_0)| = |w_n(z)|/(|z−x_0||L_{0,n}(z)|) ≥ cap(K)^n/(Cn^C).

This proves Theorem 1. No constant depends on x_0. ∎

**Remarks.** (0) By-product of (20) and Lemma 4: |Σ_{j<n}φ(x_j) − n∫φdμ| ≤ C‖φ‖_{H²}log(n+1) for every φ ∈ H²(Γ), if x_0 ∈ Γ (for x_0 ∉ Γ sum over 1 ≤ j < n). (1) The hypothesis x_j ∈ Γ for j ≥ 1 is used in Lemmas 6–8. (2) The only place where a large constant is unavoidable in this argument is the choice of r in §5.3; I did not try to compute an exponent.

---

## 7. Supplement: a weaker bound for all compact sets, without smoothness

This is not needed for Theorem 1. It uses no condition on Γ and no condition on the position of the points.

**Theorem W.** *Let K ⊂ ℂ be compact and let every connected component of K̂ have diameter at least d_0 > 0. Let 0 < τ ≤ 1 and let (x_j) be any τ-Leja sequence of K. Then there is C = C(K,τ) such that for n ≥ 2 and 0 ≤ k < n*
 ‖w_n‖_K ≤ e^{C√n log n}cap(K)^n, |w_n′(x_k)| ≥ e^{−C√n log n}cap(K)^n, Λ_n ≤ e^{C√n log n}.

*Proof.* Lemmas 1 and 2 hold for such K, with the same proofs. Let |x_i−x_j| ≥ 2ε for i ≠ j < n with ε = c_1n^{−2}, and let σ_j be the uniform probability measure on |u−x_j| = ε, λ = Σ_{j<n}σ_j − nμ, R = diam K+2, V = −log cap(K).
*Energy.* For x ∈ ℂ, ∫log(1/|x−v|)dσ_j(v) = log(1/max(|x−x_j|,ε)) ≤ log(1/|x−x_j|). So the mutual energy of σ_i and σ_j is ≤ log(1/|x_i−x_j|), and the energy of σ_j is log(1/ε) ≤ 2log n+C. By (T3) and Lemma 1, ∫U^μdσ_j ≥ V−C/n, where U^μ = −∫log|·−ζ|dμ(ζ). Hence I(λ) ≤ 2Σ_{i<j}log(1/|x_i−x_j|) + n(2log n+C) − 2n(nV−C) + n²V. By the choice rule and (T2), Π_{i<j<n}|x_i−x_j| = Π_{k<n}|w_k(x_k)| ≥ τ^ncap(K)^{n(n−1)/2}. So 0 ≤ I(λ) ≤ 2n log n+Cn.
*Test functions.* For z ∈ K let f_z(u) = log(R/max(|u−z|,ε)) for |u−z| ≤ R and f_z = 0 elsewhere. Then ∫|∇f_z|²dA = 2πlog(R/ε), and ∫|∇U^λ|²dA = 2πI(λ) for the potential U^λ of λ. So |∫f_zdλ| = |(2π)^{−1}∫∇f_z·∇U^λdA| ≤ (log(R/ε)I(λ))^{1/2} ≤ C√n log n.
*Item 1.* For z ∈ K, log|z−x_j| ≤ ∫log max(|z−u|,ε)dσ_j(u). Since λ(ℂ) = 0 and |z−u| ≤ R on the supports, log|w_n(z)| ≤ −∫f_zdλ + n∫log max(|z−u|,ε)dμ(u). By Jensen's formula for g at z the last integral exceeds ∫log|z−u|dμ(u) = −V by at most max_{|u−z|=ε}g ≤ C/n.
*Item 2.* The supports of all σ_j lie in |x_k−u| ≥ ε, so log|w_n′(x_k)| = Σ_{j<n}∫log max(|x_k−u|,ε)dσ_j(u) − log ε ≥ −∫f_{x_k}dλ + n∫log|x_k−u|dμ(u) ≥ −C√n log n − nV.
*Item 3.* By Bernstein–Walsh and Lemma 1, |w_n| ≤ C‖w_n‖_K at distance ≤ 2n^{−2} from K. So by the maximum principle on |ζ−z| = 2n^{−2}, |w_n(z)/(z−x_k)| ≤ Cn²‖w_n‖_K on K, and Λ_n ≤ Cn³max_k‖w_n‖_K/|w_n′(x_k)|. ∎

---

## 8. Numerical checks (`code_blind_A/`, output in `logs.txt`)

* `reference_lemma_check.py`: Lemma 5 for 60 000 random and structured sequences on the circle and on the interval, Δ down to 10⁻⁹. The expectation in (ii) is ≤ 0.40·log(2D/Δ), the left side of (7) is never positive (up to rounding, 3·10⁻¹⁶), and the bound used in (iii), the sum of the tail references plus ½ΣA_sB_s, is ≤ 8.4·y_q.
* `energy_check.py`: §5 on the circle and on the curve z = w+0.35/w+0.12i/w², r = 0.2 and 0.05, τ = 1 and 0.3, up to 700 points. The identity (17) holds up to 10⁻¹¹, E_t ≥ 0, and (S_r²u_t)(x_t)−M_t ≥ −5.4 always. After a bad start with 60 random points on one sixth of the curve (M_t ≈ 50, E_t ≈ 5900) the Leja rule brings M_t down to 3–4 and E_t to its usual size within 400 steps, as the proof predicts.
* `leja_num.py`: exact and adversarial τ-Leja sequences (τ = 1, 0.5, 0.1) on a circle, an ellipse, an analytic curve, an interval and unions of two intervals, up to n = 1023. M_n ≤ 8.0, log Λ_n ≤ 8.5, log(|w_n′(x_k)|/cap(K)^{n−1}) ≥ −1.2 (log n = 6.9). `lebesgue_at_leja.py`: the Lebesgue function at x_n is of the size of Λ_n.

---

## 9. Literature

No search result came from this repository.

* V. Andrievskii, F. Nazarov, *A simple upper bound for Lebesgue constants associated with Leja points on the real line*, J. Approx. Theory 275 (2022), 105699, arXiv:2111.04607. Theorem 2 there: Λ_n is polynomially bounded for τ-Leja sequences of uniformly perfect sets K ⊂ ℝ. So item 3 for sets on a line is known. The authors write that it is unclear how to generalise this to the complex setting, because the Key Lemma fails for complex points.
* J.-P. Calvi, Phung Van Manh, J. Approx. Theory 163 (2011), 608–622: polynomial growth for exact Leja sequences of the unit disc.
* R. Taylor, V. Totik, IMA J. Numer. Anal. 30 (2010), 462–486; V. Andrievskii, arXiv:1612.00519; V. Totik, J. Approx. Theory 287 (2023), 105863: Λ_n^{1/n} → 1, in the last paper for every non-polar compact set. So the qualitative content of Theorem W is known; I did not find its rate.
* S. Pouchol, arXiv:2607.01836 (2026): lower bounds for Λ_n in terms of Widom factors, and explicit exponents for finite unions of intervals.

For smooth curves and arcs that do not lie on a line or a circle I found no polynomial bound. As far as I could see, Theorem 1 is new.

---

## 10. Record

All times are Pacific, 22 December 2026.
* From this repository I read only the rules file and `blind_statements_A.md` for this target.
* 00:12: first version, from the statements file only: Theorem W, averaged polynomial bounds, a dyadic model, numerics. 00:28: these proofs were on disk (md5 70322a2d686cf4584dd0c143b0875265). The literature search started after that. In it I read the source paper, which the statements file names, including its proof of the Key Lemma.
* 00:38: version 3, with the theorem for Γ on a line or a circle by means of the Key Lemma and a Möbius map.
* 00:45–01:25: the complete proof, first saved at 01:28; wording changes and logs until 01:35. §3 uses the idea of the proof of the Key Lemma in the source paper; this is not independent of that paper. §§2, 4, 5, 6 use no source except the standard facts (T1)–(T7).
