Curated by Paata Ivanisvili

# Blind reconstruction, level 1, of `blind_statements_A2.md` (N114): Theorems 4 and 5

Statements file: md5 d3c1938ee084281f0371f64464ad101f. Tuesday 22 December 2026, started 07:40 PT, first version 07:56 PT.
Opened: the statements file and `/tmp/work/RULES_BLIND2.md`, nothing else in the target folder. The proofs below were written before any search in the literature.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| **Theorem 4** (K° a zonoid, per_K constant ⇒ K is a ball) | **VALID.** Complete proof, Sections 2–6 |
| **Theorem 5** (the same for K near some L with L° a zonoid) | **VALID.** Complete proof from Theorem 4 and the permitted local theorem, Section 7 |

No correction of the statements is needed. The only numerical fact is an inequality for one real variable (Lemma 2, (2.3)), proved with own interval arithmetic in integers (`code_blind_A2/rigorous.py`).

**Route.** Let N = ‖·‖_K = h_{K°} and w = log N on S², and let per_K ≡ 2π. Two opposite inequalities are proved:

- (A) for **every** origin-symmetric K with per_K ≡ 2π: 2∫N dσ ≤ 8π + ∫|∇w|² dσ, with equality only for the unit ball. This is an average over u ∈ S² of a planar inequality for the sections, per(M)·per(M°) ≤ 2π∫_{∂M} ds/h_M, which holds because the sections cannot be too thin.
- (B) if K° is a zonoid with generating measure ν: 2∫N dσ ≥ 8π + ∫|∇w|² dσ. This is the average of per_K(u) ≥ ∮_{S²∩u^⊥} 1/N with respect to **ν itself**, because ν and N are linked by (Δ+2)N = the great-circle transform of ν.

So equality holds in (A), and K is a ball.

## 2. Notation and standard facts

σ is the surface measure of S², ∇ and Δ are the spherical gradient and Laplacian, ℓ is arc length on great circles, ⨍ is the mean over a circle S¹ (angle). For an origin-symmetric convex body K let ρ_K be the radial function and N(x) = ‖x‖_K = 1/ρ_K(x) = h_{K°}(x). If rB ⊂ K ⊂ RB, then 1/R ≤ N ≤ 1/r on S² and N is Lipschitz.
For u ∈ S² let M_u = K∩u^⊥ and let M_u° be its polar inside the plane u^⊥. On the circle S²∩u^⊥ we have N = 1/ρ_{M_u} = h_{M_u°}.

For a planar origin-symmetric convex body M, with h = h_M(θ), ρ = ρ_M(φ), N = 1/ρ = h_{M°}:

* (F1) If M ⊂ M′ are planar convex sets, then per(M) ≤ per(M′).
* (F2) (Cauchy) per(M) = ∮h dθ. Hence per(M) ≥ 4|x| for x ∈ M, since h(θ) ≥ |⟨x,θ⟩|.
* (F3) per(M) = ∮(ρ²+ρ′²)^{1/2}dφ ≥ ∮ρ dφ. Applied to M°, whose radial function is 1/h: per(M°) = ∮N dφ = ∮(h²+h′²)^{1/2}h^{−2}dθ.
* (F4) ∮(N′/N)²dφ = ∮(h′/h)²dθ. *Proof.* ρ is Lipschitz and positive. At a point φ of differentiability the curve x(φ) = ρe (e the radial unit vector, e^⊥ its rotation) has the velocity x′ = ρ′e+ρe^⊥ ≠ 0. A supporting line at x(φ) has a normal orthogonal to x′, so it is unique, its outer normal is n = (ρe−ρ′e^⊥)(ρ²+ρ′²)^{−1/2}, and h(n) = ⟨x,n⟩ = ρ²(ρ²+ρ′²)^{−1/2}. Therefore
  ∫_{∂M}h(n(x))^{−1}dH¹(x) = ∮(ρ²+ρ′²)ρ^{−2}dφ = 2π+∮(ρ′/ρ)²dφ = 2π+∮(N′/N)²dφ.
  The image of H¹ on ∂M under n is the surface area measure of M, which on S¹ is the measure h+h″ (in the sense of distributions). With the Lipschitz test function 1/h the same integral is ∮1 dθ − ∮h′(1/h)′dθ = 2π+∮(h′/h)²dθ. ∎
* (F5) (Wirtinger) If v is Lipschitz and π-periodic, then 4⨍(v−⨍v)² ≤ ⨍v′² (only the frequencies 0, 2, 4, … occur).

By scaling we may assume per_K ≡ 2π: K° is a zonoid if and only if (tK)° = t^{−1}K° is one.

## 3. Lemma 1: the sections are not thin

**Lemma 1.** Let K ⊂ ℝ³ be an origin-symmetric convex body with per_K ≡ 2π. Then 0.57B ⊂ K ⊂ (π/2)B.

*Proof.* The second inclusion is (F2): 4|x| ≤ 2π for x ∈ K. Let r = min_{S²}h_K > 0 be attained at n. Then rB ⊂ K and K ⊂ {|⟨x,n⟩| ≤ r}. Let r < 1; otherwise nothing is to be proved.

*Every section through n has a long radius.* Let e ⊥ n be a unit vector, M = K∩span(e,n) and R_e = max_M|x| ≥ r. M is contained in {|⟨x,n⟩| ≤ r, |x| ≤ R_e}, a disc cut by two parallel lines, which has the perimeter P(R_e), where
P(R) = 4(R²−r²)^{1/2}+4R arcsin(r/R), R ≥ r.
By (F1), 2π ≤ P(R_e). P is strictly increasing, P(r) = 2πr < 2π and P(∞) = ∞. So there is a unique R > r with P(R) = 2π, and R_e ≥ R for all e. Write r = R sin α with 0 < α < π/2. Then
(1.1) R = π/(2(α+cos α)), r = (π/2) sin α/(α+cos α).

*A section with a large parallelogram.* Let e₁ ⊥ e₂ be unit vectors in n^⊥. By the last step and convexity there are p_i ∈ K∩span(e_i,n) with |p_i| = R. So p_i = a_ie_i+b_in with |b_i| ≤ r < R; hence a_i ≠ 0, p₁ and p₂ are linearly independent, and ⟨p₁,p₂⟩ = b₁b₂ =: β with |β| ≤ r². The section of K by span(p₁,p₂) contains the parallelogram with vertices ±p₁, ±p₂. By (F1)
2π ≥ 2|p₁−p₂|+2|p₁+p₂| = 2(2R²−2β)^{1/2}+2(2R²+2β)^{1/2}.
The right-hand side is an even concave function of β, so it is smallest for |β| = r²:
π ≥ √2·R(cos α+(1+sin²α)^{1/2}).
We insert (1.1) and get g(α) := √2·α+(√2−1)cos α−(1+sin²α)^{1/2} ≥ 0.
Now g′(α) = √2−(√2−1)sin α−sin α cos α(1+sin²α)^{−1/2} ≥ √2−(√2−1)−½ > 0 and g(0.54) < 0 (1.11895 against 1.12443). So α > 0.54. The function r(α) in (1.1) is increasing, because the derivative of sin α/(α+cos α) has the sign of α cos α+1−sin α > 0. Hence r > r(0.54) = 0.5778… > 0.57. ∎

(The two numerical values are enclosed in `rigorous.py`, (R1).)

## 4. Lemma 2: the planar inequality

**Lemma 2.** Let M ⊂ ℝ² be an origin-symmetric convex body with per(M) = 2π and h = h_M ≥ 0.57. Then
(2.1) per(M°) ≤ 2π+∮(h′/h)²dθ,
with equality only if M is the unit disc.

(In a form without normalization: per(M)·per(M°) ≤ 2π∫_{∂M}ds/h.)

*Proof.* Let v = log h. It is Lipschitz and π-periodic, and ⨍e^v = 1 by (F2). By (F2) also h ≤ π/2. So
(2.2) −0.5622 < log 0.57 ≤ v ≤ log(π/2) < 0.4516.
Let μ = −⨍v ∈ ℝ.

*Pointwise inequality.* For all μ ∈ ℝ and all v as in (2.2),
(2.3) e^{−2v}−1 ≤ 4(v+μ)²−2μ(v+μ)−(2+7μ)(e^v−1), with equality only for v = μ = 0.
Indeed, right side minus left side is 2μ²+μB(v)+P(v) = 2(μ+B/4)²+(8P−B²)/8 with
B(v) = 6v−7(e^v−1), P(v) = 4v²−2(e^v−1)−(e^{−2v}−1).
For v = 0 it is 2μ². So (2.3) follows from the inequality in one variable
(2.4) F(v) := 8P(v)−B(v)² > 0 for −0.5622 ≤ v ≤ 0.4516, v ≠ 0.

*Proof of (2.4).* For |v| ≤ ¼ use Taylor series: P(v) = v²−Σ_{k≥3}(2+(−2)^k)v^k/k! and B(v) = −v−7Σ_{k≥2}v^k/k!. So P ≥ (1−s₁)v² and |B| ≤ (1+s₂)|v| with s₁ = Σ_{k≥3}(2+2^k)4^{2−k}/k! < 0.4684 and s₂ = 7Σ_{k≥2}4^{1−k}/k! < 0.9528; and 8(1−0.4684)−(1.9528)² > 0.43. For ¼ ≤ |v| it is checked by interval arithmetic (`rigorous.py`, (R2)): F(v) ≥ 0.74v² on [−0.5622,−0.25] and F(v) ≥ 2.4v² on [0.25,0.4516]. ∎(2.4)

*Mean values.* As ⨍(v+μ) = 0 and ⨍(e^v−1) = 0, (2.3) and (F5) give
(2.5) ⨍e^{−2v} ≤ 1+4⨍(v+μ)² ≤ 1+⨍v′².
By (F3) and the Cauchy–Schwarz inequality,
per(M°)/(2π) = ⨍e^{−v}(1+v′²)^{1/2} ≤ (⨍e^{−2v})^{1/2}(1+⨍v′²)^{1/2} ≤ 1+⨍v′².
This is (2.1). If equality holds, then equality holds in (2.3) for almost every θ, so v ≡ 0 and M is the unit disc. ∎

## 5. The two inequalities on the sphere

**Proposition 3 (every K).** Let K be an origin-symmetric convex body with per_K ≡ 2π, N = ‖·‖_K and w = log N on S². Then
(A) 2∫N dσ ≤ 8π+∫|∇w|²dσ, with equality only if K = B.

*Proof.* Let u ∈ S². By Lemma 1 the planar body M_u = K∩u^⊥ contains 0.57 times the unit disc, so Lemma 2 applies. With (F3) and (F4)
(3.1) ∮_{S²∩u^⊥}N dℓ ≤ 2π+∮_{S²∩u^⊥}(∂_τw)²dℓ,
where ∂_τ is the derivative along the circle; equality holds only if M_u is the unit disc. We integrate over u with respect to σ. For continuous ψ, ∫dσ(u)∮_{u^⊥}ψ dℓ = 2π∫ψ dσ. N is Lipschitz, so it is differentiable σ-almost everywhere (Rademacher), and by Fubini for almost every u it is differentiable at ℓ-almost every point x of u^⊥; there ∂_τw = ⟨∇w(x),τ⟩. The pairs (x,τ) with x ⊥ τ carry the invariant measure dσ(u)dℓ(x) = dσ(x)dτ, where τ runs through the unit circle of the tangent plane. So
∫dσ(u)∮_{u^⊥}(∂_τw)²dℓ = ∫dσ(x)∫_0^{2π}|∇w(x)|²cos²ω dω = π∫|∇w|²dσ.
Hence 2π∫N dσ ≤ 8π²+π∫|∇w|²dσ, which is (A). If equality holds, then M_u is the unit disc for almost every u, so ρ_K = 1 almost everywhere, and K = B by continuity. ∎

**Lemma 4 (zonoids).** Let K be an origin-symmetric convex body such that N = h_{K°} = ½∫|⟨x,v⟩|dν(v), ν ≥ 0. Then
(4.1) ∫N dσ = π·ν(S²),
(4.2) ∫dν(u)∮_{S²∩u^⊥}N^{−1}dℓ = 8π+∫|∇w|²dσ, w = log N.

*Proof.* ∫|⟨x,v⟩|dσ(x) = 2π gives (4.1). For (4.2) fix v and let ψ be smooth. On the hemisphere H = {⟨x,v⟩ > 0} the function f = ⟨x,v⟩ satisfies Δf = −2f, f = 0 on ∂H = S²∩v^⊥, and its outer normal derivative there is −1. Green's formula gives ∫_H f(Δψ+2ψ)dσ = ∫_H(fΔψ−ψΔf)dσ = ∮_{∂H}ψ dℓ. With the opposite hemisphere: ∫|⟨x,v⟩|(Δψ+2ψ)dσ = 2∮_{v^⊥}ψ dℓ. We integrate with respect to ½dν(v):
−∫⟨∇N,∇ψ⟩dσ+2∫Nψ dσ = ∫N(Δψ+2ψ)dσ = ∫dν(v)∮_{v^⊥}ψ dℓ.
The first and the last expression are continuous in ψ with respect to uniform convergence together with L²-convergence of the gradients. So the equation holds for every Lipschitz ψ, in particular for ψ = 1/N, where −⟨∇N,∇ψ⟩ = |∇N|²/N² = |∇w|². ∎

**Corollary (B).** If moreover per_K ≡ 2π, then 2∫N dσ ≥ 8π+∫|∇w|²dσ.
*Proof.* By (F3), 2π = per_K(u) ≥ ∮_{u^⊥}N^{−1}dℓ for every u. We integrate with respect to the measure ν ≥ 0 and use (4.1), (4.2): 2∫N dσ = 2πν(S²) ≥ 8π+∫|∇w|²dσ. ∎

## 6. Proof of Theorem 4

After scaling, per_K ≡ 2π. (A) and (B) give equality in (A). By Proposition 3, K = B. ∎

## 7. Proof of Theorem 5

Suppose that no ε₁ exists. Then there are origin-symmetric convex bodies K_j ≠ B with per_{K_j} ≡ 2π and L_j with L_j° a zonoid and Hausdorff distance δ(K_j,L_j) ≤ 1/j. By Lemma 1, 0.57B ⊂ K_j ⊂ (π/2)B. By Blaschke's theorem we may assume K_j → K; then 0.57B ⊂ K ⊂ (π/2)B, K is an origin-symmetric convex body, and L_j → K.

*Perimeters.* The bodies contain a fixed ball, so ρ_{K_j} → ρ_K uniformly on S². Hence K_j∩u^⊥ → K∩u^⊥ in the Hausdorff metric, the support functions of these sections converge uniformly, and by (F2) per_K(u) = lim per_{K_j}(u) = 2π for every u.

*Zonoids.* For large j, L_j ⊃ ½B, so h_{L_j°} = 1/ρ_{L_j} → 1/ρ_K = h_{K°} uniformly on S². Let ν_j be the generating measures. By (4.1) their masses are bounded. A subsequence converges weakly to an even measure ν ≥ 0, and h_{K°}(x) = ½∫|⟨x,v⟩|dν(v), because the integrand is continuous. So K° is a zonoid.

By Theorem 4, K is a ball; its radius is 1, since per_K ≡ 2π. So K_j → B, and for large j (1−ε₀)B ⊂ K_j ⊂ (1+ε₀)B. By the permitted theorem K_j is a ball, so K_j = B, a contradiction. ∎

## 8. Remarks and tests

1. *Where the hypotheses enter.* The zonoid hypothesis is used only in (B), and there only through ν ≥ 0. Evenness of N gives the constant 4 in (F5); with the constant 1 of general functions (2.5) would be false near the disc (3·variance against 1·variance). The lower bound per_K ≥ 2π is needed in (A) and the upper bound per_K ≤ 2π in (B).
2. *Consequence for all bodies.* Let per_K ≡ 2π and let N be smooth, so that N = ½∫|⟨x,v⟩|dν(v) with a signed ν. Lemma 4 does not use the sign, so (A) says ∫e dν ≤ 0, with equality only for the ball, where e(u) = per_K(u)−∮_{u^⊥}ρ_K dℓ ≥ 0. A body with constant perimeters that is not a ball would need ν < 0 on a set where e > 0. Theorem 4 therefore holds under the weaker hypothesis ∫e dν ≥ 0.
3. *The planar inequality has room.* For M near the disc the quotient of per(M°)−2π and ∮(h′/h)² tends to at most ¾ (attained in the limit by ellipses); in the limit of thin bodies its supremum is e/π = 0.865…. In 60000 random symmetric polygons it was at most 0.85, and at most 0.74 under the hypothesis of Lemma 2 (`sanity.py`). The hypothesis h ≥ 0.57 is used only for (2.4).
4. *The statement is not empty or trivial.* The class {K° a zonoid} contains all ellipsoids and all origin-symmetric K for which N is close to 1 in a high C^k norm.
5. *Floating-point tests* (`sanity.py`): (4.1) and (4.2) for discrete measures ν with 4, 7 and 12 directions (agreement to about 10⁻⁵ relative); (F4) and (2.1) for ellipses.

## 9. Literature

(To be added after the proofs; see the next version.)

## 10. Files

`code_blind_A2/rigorous.py`, `rigorous.txt` (interval arithmetic with integers, no floating point), `sanity.py`, `sanity.txt` (floating point, evidence only).
