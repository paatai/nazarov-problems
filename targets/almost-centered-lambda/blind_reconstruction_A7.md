Curated by Paata Ivanisvili

# Blind reconstruction, statements A7: the endpoint p = n/(n−2) for balls in every dimension n ≥ 3 (N029, question (b))

22 December 2026. Started 10:08 PT. The time of this version is in the last line.

**Read.** `/tmp/work/RULES_BLIND2.md`, `targets/almost-centered-lambda/blind_statements_A7.md` (md5 af4e133c7b3b7510d6e15a1663c762dc), and my own report `blind_reconstruction_A6.md`. From the earlier task I also know the sheet N029 and the paper `paper/almost-centered-lower-bounds`. **Level 1 until 11:05 PT, level 2 after that.** At 11:05 PT I read `blind_hints_A7.md` (md5 fb9b27d2a2c14b3aebcba12fee400d3a), numbers 1–11, all at once. *Disclosure:* this was 57 minutes after the start; the task allows it after more than 60 minutes, and I had misjudged the time. At that moment Statements 1 and 2 were proved and on file. For the Theorem I had only a plan (families of oscillating pairs separated by about 1/β scales; every pair is paid by g before its flux grows, or absorbed by a larger pair), not a proof. Nothing else of the target folder was opened or listed; no git history.

## 0. Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem (gain of order λ, all f, p = n/(n−2), every n ≥ 3) | **VALID**, complete proof; **level 2** (hints 1–11 read at 11:05 PT) | §4 |
| Consequence c_n′λ ≤ ε ≤ (1+λ)^n − 1 | **VALID** (the upper bound is quoted in the statements file) | §4.4, end |
| Statement 1 (peaks) | **VALID**, complete proof (level 1, on file at 10:58 PT) | §2 |
| Statement 2 (additivity of fluxes) | **VALID**, complete proof (level 1, on file at 10:58 PT) | §3 |

No correction of the statements is necessary. The quoted fact (the inequality for b(x,er)) is used as given.

## 1. Conventions

C, c > 0 depend only on n (in §3 also on Λ) and may change from line to line. σ_B is the uniform probability measure on the ball B, |B_r| = |B(0,r)|. h_y(z) = |z−y|^{2−n}. It is superharmonic, and harmonic off y; so A_ρh_y ≤ h_y, with equality at z if ρ ≤ |z−y|.

**Walks.** Let Ω be a ball and let ρ : Ω → (0,∞) be bounded below by a positive number. A walk starts at a random point X₀ ∈ Ω with a bounded density; from z ∈ Ω it goes to a point with the uniform distribution on B(z,ρ(z)). T is the first j with X_j ∉ Ω. As |X_j|² increases in the mean by at least c·inf ρ² in each step, 𝔼T < ∞. Let V = Σ_{j<T}ℙ(X_j ∈ ·), a finite measure on Ω, and 𝒦φ(z) = A_{ρ(z)}φ(z). For bounded continuous φ
 (1.1) 𝔼φ(X₀) = 𝔼φ(X_T) + ∫(φ − 𝒦φ)dV.
For the functions f, g of the two statements f − 𝒦f ≥ −g.

> **Lemma 1.1 (upper bound for V).** Suppose that the density of X₀ is at most |B_d|^{−1} and vanishes outside a ball of radius d. Let A = B(z₀,r), and let ρ ≥ c₁r on A ∩ Ω. Then V(A) ≤ C(r/d)^{n−2} with C = C(n,c₁).

*Proof.* Let N(z) = ∫_A|z−ξ|^{2−n}dξ. N is superharmonic, so N − 𝒦N ≥ 0. For z ∈ A ∩ Ω and ϱ = min(c₁,1)·r, N(z) − 𝒦N(z) ≥ N(z) − A_ϱN(z) = ∫_A(h_ξ(z) − A_ϱh_ξ(z))dξ. The integrand is ≥ 0. For |z−ξ| ≤ c₂ϱ it is at least cϱ^{2−n}, because A_ϱh_ξ(z) ≤ Cϱ^{2−n} and h_ξ(z) ≥ (c₂ϱ)^{2−n}, if c₂ is small. As |A ∩ B(z,c₂ϱ)| ≥ cr^n, we get N − 𝒦N ≥ cr² on A ∩ Ω. By (1.1) and N ≥ 0, cr²V(A) ≤ 𝔼N(X₀) ≤ |A|·sup_ξ𝔼|X₀−ξ|^{2−n} ≤ Cr^nd^{2−n}. ∎

## 2. Statement 1

Let Ω = B(x,11D) and ρ(z) = εδ(z). On Ω we have δ ≤ 12D, so ρ ≤ 6D; ρ is continuous and positive on the closed ball. Let X₀ have the uniform distribution on B(x,D). Then 𝔼f(X₀) = A_Df(x) and 𝒦f = Tf. Let v be the density of V.

> **Lemma 2.1.** v(z) ≤ CD^{2−n}ρ(z)^{−2} for almost every z ∈ Ω, and v(z) ≥ cD^{2−n}ρ(z)^{−2} for almost every z ∈ B(x,3D).

*Proof of Statement 1 from the lemma.* By (1.1) and f ≥ 0, A_Df(x) ≥ ∫(f−Tf)dV. The negative part of f − Tf is at most g. So
A_Df(x) ≥ ∫_{B(x,3D)}(f−Tf)_+v dz − ∫_Ωg v dz ≥ cD^{2−n}ε^{−2}∫_{B(x,3D)}(f−Tf)_+δ^{−2}dz − CD^{2−n}ε^{−2}∫_Ωgδ^{−2}dz.
Multiply by ε²D^{n−2}/c. ∎

*Proof of the lemma. Upper bound.* If |z′−z| < ρ(z′), then |δ(z)−δ(z′)| ≤ ½δ(z′), so ρ(z′)/2 ≤ ρ(z) ≤ 2ρ(z′). The density satisfies
v(z) ≤ |B_D|^{−1} + ∫|B_{ρ(z′)}|^{−1}1_{|z−z′|<ρ(z′)}dV(z′) ≤ CD^{−n} + Cρ(z)^{−n}V(B(z,2ρ(z))).
B(z,2ρ(z)) is covered by at most C balls A of radius ρ(z)/8 with centres in this ball. The z′ that occur have ρ(z′) ≥ ρ(z)/2, and ρ ≥ ρ(z)/4 on every ball A that contains such a point, because ρ is ½-Lipschitz. By Lemma 1.1 the V-measure of these balls is at most C(ρ(z)/D)^{n−2}. As ρ ≤ 6D, both terms are ≤ CD^{2−n}ρ(z)^{−2}.

*Lower bound.* Let z₀ ∈ B(x,3D), ρ₀ = ρ(z₀), h = h_{z₀}, and let τ be the first j with |X_j−z₀| ≤ ρ(X_j). For |z−z₀| ≤ ρ(z) we have |δ(z)−δ(z₀)| ≤ ½δ(z), so ρ(z) ≤ 2ρ₀ and ρ₀ ≤ (3/2)ρ(z). If z ∈ Ω and |z−z₀| > ρ(z), then 𝒦h(z) = h(z).

(i) *Let z ∈ Ω, |z−z₀| > ρ(z), and let X be uniform on B(z,ρ(z)). Let H be the event X ∈ Ω, |X−z₀| ≤ ρ(X). Then 𝔼[h(X); H] ≤ Cρ₀^{2−n}ℙ(H).* We may assume ℙ(H) > 0; then ρ(z), ρ(X) and ρ₀ are comparable on H. If |z−z₀| ≥ 1.1ρ(z), then |X−z₀| ≥ ρ(z)/10 and h(X) ≤ Cρ₀^{2−n}. If |z−z₀| < 1.1ρ(z), then H contains B(z,ρ(z)) ∩ B(z₀,ρ(z)/4), because there X ∈ Ω and ρ(X) ≥ ρ(z) − ½|X−z| ≥ ½ρ(z) ≥ |X−z₀|. This set has a volume ≥ cρ(z)^n, so ℙ(H) ≥ c, while 𝔼h(X) ≤ Cρ(z)^{2−n}.

(ii) *ℙ(τ < T) ≥ c(ρ₀/D)^{n−2}.* If ℙ(τ = 0) ≥ ¼, this is clear, because ρ₀ ≤ 6D. Otherwise 𝔼[h(X₀); τ ≥ 1] ≥ ¾(4D)^{2−n}. On {τ ≥ 1} the process h(X_{j∧τ∧T}) is a martingale, and it is uniformly integrable, because h(X_j) ≤ (inf_Ωρ)^{2−n} for j < τ and by (i). At the exit |X_T−z₀| ≥ 8D. By (i)
¾(4D)^{2−n} ≤ Cρ₀^{2−n}ℙ(1 ≤ τ < T) + (8D)^{2−n} ≤ Cρ₀^{2−n}ℙ(1 ≤ τ < T) + ½(4D)^{2−n}.

(iii) *After τ.* Let z = X_τ, |z−z₀| ≤ ρ(z). With a probability ≥ c the next point X_{τ+1} is in B(z₀,ρ₀/8), because |B(z,ρ(z)) ∩ B(z₀,ρ₀/8)| ≥ cρ₀^n. From there ρ(X_{τ+1}) ≥ ρ₀ − ρ₀/16 > ρ₀/4, and the density of X_{τ+2} is ≥ cρ₀^{−n} on B(z₀,ρ₀/8). All these points are in Ω, because ρ₀/8 ≤ D. So v ≥ cρ₀^{−n}(ρ₀/D)^{n−2} = cD^{2−n}ρ₀^{−2} almost everywhere on B(z₀,ρ₀/8). ∎

## 3. Statement 2

Let δ(z) = dist(z,Y), δ_t = max(δ,t), Ω = B(x,8d); X₀ is uniform on B(x,2d), so 𝔼f(X₀) = A_{2d}f(x). From z ∈ Ω the walk moves as follows:
- (S1) if δ(z) > 2t: uniform on B(z,δ(z)/2);
- (S2) if t < δ(z) ≤ 2t: uniform on B(z,3t);
- (S3) if δ(z) ≤ t: two independent moves, each uniform in a ball of radius Λt, so 𝒦φ(z) = A_{Λt}A_{Λt}φ(z).

As δ ≤ 9d on Ω and t ≤ d/(4L) ≤ d/12, all steps are shorter than 4.5d and all points of the walk are in B(x,13d). (1.1) and Lemma 1.1 hold for this walk; in (S3), N − 𝒦N ≥ N − A_{Λt}N, so only the radius of the first move matters in the proof of Lemma 1.1. This radius is ≥ δ_t(z)/2 in all three cases.

> **Lemma 3.1.** There is v₀ = c(t/d)^{n−2} with V ≥ v₀σ_{B(y,t)} for every y ∈ Y.

*Proof.* Let τ be the first j with |X_j−y| ≤ 2t.
(a) If z ∈ Ω and |z−y| > 2t, then 𝒦h_y(z) = h_y(z). For (S1) this is clear. In (S2), (S3) the nearest point y′ of Y is not y, and |y−y′| ≥ 2Lt = (4Λ+2)t. So |z−y| ≥ 4Λt > 3t in (S2) and |z−y| ≥ (4Λ+1)t > 2Λt in (S3).
(b) If τ ≥ 1, then |X_τ−y| ≥ t: after (S1) the distance is at least |z−y|/2 > t, after (S2) at least 4Λt − 3t ≥ t, and after (S3) at least (2Λ+1)t.
(c) ℙ(τ = 0) ≤ (t/d)^n ≤ ¼ and |X₀−y| ≤ 3d, so 𝔼[h_y(X₀); τ ≥ 1] ≥ ¾(3d)^{2−n}. At the exit |X_T−y| ≥ 7d. By (a) and (b), h_y(X_{j∧τ∧T}) is a bounded martingale on {τ ≥ 1}. So
¾(3d)^{2−n} ≤ t^{2−n}ℙ(1 ≤ τ < T) + (7d)^{2−n}, and ¾·3^{2−n} − 7^{2−n} ≥ 3^{2−n}(¾ − 3/7) > 0.
Hence ℙ(1 ≤ τ < T) ≥ c(t/d)^{n−2}. On this event t ≤ |X_τ−y| ≤ 2t, the next step is (S2) (up to a null set), and B(X_τ,3t) ⊃ B(y,t). So the law of X_{τ+1} is ≥ c(t/d)^{n−2}3^{−n}σ_{B(y,t)} on B(y,t) ⊂ Ω. ∎

> **Lemma 3.2.** V has a density v ≤ Cd^{2−n}δ_t^{−2} on Ω. The intermediate points of the steps (S3) have a density v′ with the same bound.

*Proof.* Let z₀ ∈ Ω, A = B(z₀,δ_t(z₀)/4). On A we have δ_t ≥ ¾δ_t(z₀). So Lemma 1.1 gives V(A) ≤ C(δ_t(z₀)/d)^{n−2}. The density is at most |B_{2d}|^{−1}1_{B(x,2d)} plus the contributions of the steps from z′ to z:
(S1) |z−z′| < δ(z′)/2 and δ(z′) > 2t give (2/3)δ_t(z) ≤ δ(z′) ≤ 2δ_t(z); the z′ are covered by C balls A of comparable radii, and the contribution is ≤ Cδ_t(z)^{−n}(δ_t(z)/d)^{n−2} = Cd^{2−n}δ_t(z)^{−2}.
(S2) Here δ_t(z) ≤ 5t, and the contribution is ≤ Ct^{−n}(t/d)^{n−2}.
(S3) z′ ∈ B(y,t) and |z−y| < Lt; there is at most one such y, because the balls B(y,Lt) are disjoint. The contribution is ≤ C(Λt)^{−n}(t/d)^{n−2}, and δ_t(z) ≤ Lt. The same bound holds for v′, which lives on |z−y| < (Λ+1)t.
All these terms are ≤ Cd^{2−n}δ_t(z)^{−2}, with C depending on n and Λ; for the first one note that δ_t ≤ 3d on B(x,2d). ∎

*Proof of Statement 2.* For δ(z) > t we have f − 𝒦f ≥ −g. For δ(z) ≤ t, f − A_{Λt}A_{Λt}f = (f−A_{Λt}f) + A_{Λt}(f−A_{Λt}f) ≥ −g − A_{Λt}g. On B(y,t) write V = v₀σ_{B(y,t)} + V_y′ with V_y′ ≥ 0. The first part contributes exactly v₀(A_tf(y) − A_tA_{Λt}A_{Λt}f(y)) to ∫(f−𝒦f)dV. Hence by (1.1) and f ≥ 0
A_{2d}f(x) ≥ ∫(f−𝒦f)dV ≥ v₀Σ_{y∈Y}(A_tf(y) − A_tA_{Λt}A_{Λt}f(y)) − ∫g(v+v′)dz,
and v + v′ ≤ Cd^{2−n}δ_t^{−2} vanishes outside B(x,13d) ⊂ B(x,20d). ∎

*Remark.* v₀ is the same for all y ∈ Y, so the brackets may have any sign.

## 4. The Theorem, for all n ≥ 3

The proof follows the eleven hints: the notions of chain, height, floor and window, the greedy selection with the stopping rules (N), (D), (A), and the order of the sums are from there. The proofs of the lemmas are mine. Three points are not in the hints: the window is free on both sides (4.4), so that the payment of a chain comes from the set V well inside U (Lemma 4.3(d)); the constant C₁ is larger for chains with a positive floor (Lemma 4.3(c)); and the children of such chains are only summed with a bounded constant (4.4(iii)). The proof does not use the sixth file.

### 4.0. Reductions and notation

q = p−1 = 2/(n−2), so (n−2)q = 2 and (n−2)p = n. As in the case n = 3 we may assume 0 ≤ f ∈ C_c(ℝ^n), f ≠ 0, and 0 < λ ≤ λ₀, where λ₀ is so small that β ≤ 1: M_λ is sublinear and bounded on L^p uniformly in λ, and it increases with λ. M_λ commutes with translations and is 1-Lipschitz for the sup norm, so F = M_λf and g = F − f ≥ 0 are bounded and continuous, and A_rf ≤ f + g everywhere. Since f ≤ F, F^p − f^p ≥ F^p − fF^q = gF^q. With **𝒢 = ∫gF^q** it suffices to prove
 (4.1) ∫f^p ≤ (C/β)𝒢.
S_r(x) = sup_{r′≥r}A_{r′}f(x) ≤ F(x), φ(x,r) = r^{n−2}S_r(x) ("flux"). S_r(x) is continuous in r and x, does not increase in r, and tends to 0 as r → ∞. Since B(x,r′) ⊂ B(x′,r′+|x−x′|),
 (4.2) S_r(x) ≤ (1+|x−x′|/r)^nS_r(x′).

> **Lemma 4.1 (growth).** For 0 < r < R and y ∈ ℝ^n: φ(y,r) ≤ C(r/R)^βφ(y,R) + C∫_{|w−y|<R}g(w)max(|w−y|,r)^{−2}dw.

*Proof.* Let S_r(y) = A_ϱf(y), ϱ ≥ r. If ϱ ≥ R, then φ(y,r) ≤ (r/R)^{n−2}φ(y,R), and β ≤ n−2. Let ϱ < R. It suffices to bound ϱ^{n−2}A_ϱf(y) by the right side with ϱ in place of r; then multiply by (r/ϱ)^{n−2} ≤ (r/ϱ)^β. If R ≤ 16ϱ, use A_ϱf(y) ≤ 16^nA_Rf(y). Let R > 16ϱ. We take the mean over x ∈ B(y,4ϱ) of the given inequality for b(x,eϱ) with R/2 in place of R. On the left the mean is ≥ cϱ^{n−2}A_ϱf(y), because for w ∈ B(y,ϱ) all x with ϱ < |x−w| < eϱ belong to B(y,4ϱ). On the right b(x,R/2) ≤ CR^{−2}∫_{B(y,R)}f ≤ Cφ(y,R), and the mean of |w−x|^{−2} is ≤ C max(|w−y|,ϱ)^{−2}. ∎

This is the only place where λ is used.

**Constants.** C₀ = 100. The following constants depend only on n and are chosen in this order: θ₁ (Section 4.3), θ, then Λ, L = 2Λ+1, N, c₁, then ε, κ, κ₂, each small in terms of the previous ones. C, c do not depend on them; C_θ may depend on θ.

### 4.1. Counting

> **Lemma 4.2.** There are Λ, N, depending on θ, and κ₃ = cθ such that the following holds. Let φ = φ(x,R) > 0, 0 < t ≤ R/(3Λ), and let Y ⊂ B(x,4R) be a finite set with |y−y′| ≥ 2Lt for y ≠ y′ and φ(y,s) ≥ θφ for all y ∈ Y, s ∈ [t,R]. If J = ∫_{B(x,C₀R)}g(w)max(dist(w,Y),t)^{−2}dw ≤ κ₃φ, then #Y ≤ N.

*Proof.* By Lemma 4.1 and φ(y,R) ≤ 5^nφ we have φ(y,s) ≤ C₃φ for s ∈ [t,R]. Let S_t(y) = A_ϱf(y), ϱ ≥ t. For w ∈ B(y,t), f(w)+g(w) ≥ A_{2ϱ}f(w) ≥ 2^{−n}S_t(y). As A_tg(y) ≤ Ct^{2−n}J, we get A_tf(y) ≥ (2^{−n}θ − Cκ₃)φt^{2−n} ≥ 2^{−n−1}θφt^{2−n}. On the other hand A_tA_{Λt}A_{Λt}f(y) ≤ 3^nA_{3Λt}f(y) ≤ 3^nC₃φ(3Λt)^{2−n} ≤ 2^{−n−2}θφt^{2−n}, if Λ^{n−2} ≥ C/θ. So every bracket in Statement 2 is ≥ 2^{−n−2}θφt^{2−n}. Statement 2 with d = 4R (t ≤ d/(4L), 20d ≤ C₀R) gives
φR^{2−n} ≥ A_{8R}f(x) ≥ c_θR^{2−n}φ·#Y − C_θR^{2−n}κ₃φ. ∎

### 4.2. Chains

Let x, R satisfy
 (4.3) φ = φ(x,R) > 0 and ∫_{B(x,C₀R)}g ≤ κ₂R²φ = κ₂R^nS_R(x).
For 0 < t ≤ R let 𝒴_t be the set of all y ∈ B(x,4R) with φ(y,s) ≥ θφ for all s ∈ [t,R]. These sets increase with t, and x ∈ 𝒴_R.

*Window.* Let t₀ = c₁R. For Y ⊂ 𝒴_{t₀}, J ≤ t₀^{−2}κ₂R²φ ≤ κ₃φ, if κ₂ is small. So by Lemma 4.2 𝒴_{t₀} is covered by N balls of radius 2Lt₀. If c₁ = 1/(N(4L+3)), there is a number b ∈ [R,2R] with
 (4.4) ||y−x| − b| > c₁R for all y ∈ 𝒴_{t₀}.
Let U = B(x,b), and δ⁰(z) = inf{max(t,|z−y|) : 0 < t ≤ R, y ∈ 𝒴_t ∩ U}. So δ⁰(z) ≤ max(R,|z−x|).

*Floor.* For s ∈ [0,1] let K(s) = (θφ)^q∫_{B(x,C₀R)}g·max(δ⁰,sR)^{−2}. K is continuous on (0,1], does not increase, K(s) → K(0) ≤ ∞ as s → 0, and K(1) ≤ θ^qκ₂φ^p ≤ κφ^p. Let s be the smallest number with K(s) ≤ κφ^p. If s > 0, then K(s) = κφ^p. Put
δ = max(δ⁰,sR), h = θφδ^{2−n}, so h^q = (θφ)^qδ^{−2}, h^p = (θφ)^pδ^{−n}, and
 (4.5) ∫_{B(x,C₀R)}gδ^{−2} ≤ κθ^{−q}φ.
We call (x,R) with these data a *chain*. If t ≥ sR and y ∈ 𝒴_t ∩ U, then max(|w−y|,t) ≥ δ(w) for all w.

> **Lemma 4.3.** Let κ be small in terms of θ, ε, and κ₂ in terms of all other constants.
> (a) δ is 1-Lipschitz, δ ≤ 12R on B(x,11R), and cθS_R(x) ≤ h ≤ CF on U.
> (b) δ > 0 and ∫_Uh^p ≤ (C_θ/β)φ^p.
> (c) Let C₁ = C₄ε^{2−n} if s = 0 and C₁ = C₄ε^{2−n}θ^{−1} if s > 0. Then S_{εδ(z)/2}(z) ≤ (C₅/C₄)·C₁h(z) for all z ∈ U, where C₅ = C₅(n) does not depend on C₄.
> (d) Let V = {w : δ(w) < c₁R/2}. Then V ⊂ B(x,b−c₁R/2). If s > 0, then φ^p ≤ (2/κ)∫_Vgh^q.

*Proof.* (a) Let w ∈ U, y ∈ 𝒴_t ∩ U, m = max(t,|w−y|). If m ≤ R, then θφm^{2−n} ≤ S_m(y) ≤ 2^nS_m(w) ≤ 2^nF(w). If m > R, then θφm^{2−n} ≤ S_R(x) ≤ 3^nF(w). This gives h ≤ CF. The rest is clear, since δ ≤ 2R on U.
(b) Let sR ≤ t < R and y ∈ 𝒴_t ∩ U. By Lemma 4.1 and (4.5), θφ ≤ C(t/R)^β5^nφ + Cκθ^{−q}φ. If κ ≤ cθ^p, then t ≥ t₁ := (cθ)^{1/β}R. As the sets 𝒴_t increase, it follows that δ ≥ max(sR,t₁). For d = 2^jmax(sR,t₁) ≤ 12R let E_d = {z ∈ U : d ≤ δ(z) < 2d}. Every z ∈ E_d has a distance < 2d from 𝒴_{2d} ∩ U (if 2d ≤ R). If 2d ≤ R/(3Λ), Lemma 4.2 applies to subsets of 𝒴_{2d} ∩ U, because J ≤ κθ^{−q}φ ≤ κ₃φ by (4.5). So |E_d| ≤ C_θd^n; for larger d this is trivial. Hence ∫_{E_d}δ^{−n} ≤ C_θ, and there are at most C_θ/β values of d.
(c) Let r = εδ(z)/2 ≤ R. For all w, δ(w) ≤ δ(z)+|w−z| ≤ (4/ε)max(|w−z|,r). So by Lemma 4.1 and (4.5), for r < r′ ≤ R
 (4.6) φ(z,r) ≤ C_*φ(z,r′) + C_*ε^{−2}κθ^{−q}φ ≤ C_*φ(z,r′) + θφ, if κ ≤ cε²θ^p.
With r′ = R: φ(z,r) ≤ Cφ, that is, S_r(z) ≤ Cφr^{2−n} ≤ Cε^{2−n}θ^{−1}h(z). This proves (c) if s > 0. Let s = 0, so δ = δ⁰. If φ(z,r) ≥ (C_*+1)θφ, then (4.6) gives φ(z,r′) ≥ θφ for all r′ ∈ [r,R]. So z ∈ 𝒴_r ∩ U and δ⁰(z) ≤ r < δ⁰(z), a contradiction. Hence φ(z,r) < (C_*+1)θφ and S_r(z) ≤ Cθφr^{2−n} ≤ Cε^{2−n}h(z).
(d) If δ(w) < c₁R/2, there are t < c₁R/2 and y ∈ 𝒴_t ∩ U ⊂ 𝒴_{t₀} ∩ U with |w−y| < c₁R/2. By (4.4) |y−x| < b − c₁R, so |w−x| < b − c₁R/2. The part of K(s) outside of V is at most (θφ)^q(c₁R/2)^{−2}κ₂R²φ ≤ ½κφ^p, if κ₂ is small. If s > 0, then K(s) = κφ^p. ∎

### 4.3. Selection of the chains

For f(x) > 0 let r₀(x) = sup{r > 0 : S_r(x) ≥ f(x)/2}; so S_r(x) ≥ f(x)/2 for r ≤ r₀(x). Let N(x,r) be the statement ∫_{B(x,C₀r)}g ≥ κ₂r^nS_r(x), and X_N the set of all x with f(x) > 0 for which N(x,r) holds for some r ≤ r₀(x).

> **Lemma 4.4.** ∫_{X_N}f^p ≤ C𝒢, with C depending on κ₂.

*Proof.* Let x ∈ X_N, 2^i < f(x) ≤ 2^{i+1}, r = r_x ≤ r₀(x) with N(x,r). On B(x,C₀r) we have F ≥ cS_r(x) ≥ c2^i by (4.2); in particular r_x is bounded, as F ∈ L^p. By Vitali's lemma there are disjoint balls B(x_j,C₀r_j) with |X_N ∩ {2^i < f ≤ 2^{i+1}}| ≤ CΣr_j^n ≤ C2^{−i}∫_{{F≥c2^i}}g. Multiply by 2^{ip}, sum over i, and use Σ_i2^{iq}1_{{F≥c2^i}} ≤ CF^q. ∎

Fix τ > 0 and let Z₀ = {f ≥ τ} ∖ X_N. Suppose that m ≥ 0 chains (x_k,R_k), with φ_k, U_k = B(x_k,b_k), s_k, δ_k, h_k, V_k and C_{1,k} as in Section 4.2, have been chosen. Let Z_m be the set of all x ∈ Z₀ with f(x) > C_{1,k}h_k(x) for all k ≤ m with x ∈ U_k. For x ∈ Z_m let ϱ_m(x) be the smallest r > 0 for which at least one of the following is true:
- (N) N(x,r);
- (D) φ(x,r) ≤ θ₁ max_{r′≤r}φ(x,r′);
- (A) S_r(x) ≤ ½C_{1,k}h_k(x) for some k ≤ m with x ∈ U_k.

*None of them is true for r ≤ r₀(x).* (N): x ∉ X_N. (A): S_r(x) ≥ f(x)/2. (D): as N(x,r) fails for r → 0, |B₁|C₀^ng(x) ≤ κ₂F(x), so g(x) ≤ f(x), F(x) ≤ 2f(x), and φ(x,r) ≥ ½r^{n−2}f(x) ≥ ¼max_{r′≤r}φ(x,r′); let θ₁ < ¼. On the other hand φ(x,r) ≤ C_fr^{−2}, so (D) is true for all r ≥ C_f, uniformly in x ∈ supp f. So ϱ_m(x) exists and ϱ_m is bounded.

If Z_m ≠ ∅, choose x_{m+1} ∈ Z_m with ϱ_m(x_{m+1}) ≥ ½sup_{Z_m}ϱ_m and let R_{m+1} = ϱ_m(x_{m+1}). N(x_{m+1},r) fails for r < R_{m+1}, so (4.3) holds by continuity, and (x_{m+1},R_{m+1}) defines a chain. It is of type N if (N) is true at R_{m+1}; otherwise of type D if (D) is true; otherwise of type A, and then one k as in (A) is called its *parent*.

Let C₄ ≥ 2^{2n+3}C₅ and let ε be small in terms of θ, so that C_{1,k}θ ≥ C₄ε^{2−n}θ is as large as we need. For k < k′:

**(F1)** *If x_{k′} ∈ U_k, then R_{k′} ≤ ½εδ_k(x_{k′}) ≤ εR_k and S_{R_{k′}}(x_{k′}) ≥ ½C_{1,k}h_k(x_{k′}) ≥ 4S_{R_k}(x_k).* By Lemma 4.3(c), (A) is true for r = ½εδ_k(x_{k′}). For r < R_{k′} it is not true; by continuity this gives the second claim. The last inequality is Lemma 4.3(a).

**(F2)** *If x_{k′} ∉ U_k, then R_{k′} ≤ 2R_k, and the balls B(x_k,R_k/4), B(x_{k′},R_{k′}/4) are disjoint.* Z_m and ϱ_m decrease with m, so R_{k′} ≤ ϱ_{k−1}(x_{k′}) ≤ 2R_k. And |x_k−x_{k′}| ≥ b_k ≥ R_k.

**(F3)** *The algorithm stops.* f is uniformly continuous, so R_k ≥ r₀(x_k) ≥ ρ_τ > 0. All x_k are in supp f. If there were infinitely many chains, infinitely many x_k would be in one ball of radius ρ_τ/2. For any two of them x_{k′} ∈ U_k, and by (F1) their R_k would tend to 0.

**(F4)** *If (D) is true at R_k, then s_k > 0.* Omit k. φ = φ(x,R) = θ₁φ(x,r′) with some r′ < R. For r′ ≤ r < R (D) is false, so φ(x,r) > θ₁φ(x,r′) = φ. Hence x ∈ 𝒴_{r′} ∩ U and δ⁰(w) ≤ max(|w−x|,r′). By Lemma 4.1, θ₁^{−1}φ = φ(x,r′) ≤ C₆φ + C₆∫_{B(x,R)}g(δ⁰)^{−2}. With θ₁ = 1/(4C₆+4) the integral is ≥ φ, so K(0) ≥ θ^qφ^p > κφ^p.

### 4.4. The sum over the chains

Let 𝒯 = Σ_kφ_k^p, a finite sum.

**(i) Type N:** *Σφ_k^p ≤ C𝒢.* φ_k^p = R_k^nS_{R_k}(x_k)^p. Consider the chains of type N with 2^i ≤ S_{R_k}(x_k) < 2^{i+1}. By (F1) and (F2) their balls B(x_k,R_k/4) are disjoint. By Vitali's lemma for the balls B(x_k,C₀R_k) there is a disjoint subfamily with ΣR_k^n ≤ C|⋃B(x_k,C₀R_k)| ≤ CΣ′R_k^n ≤ C2^{−i}∫_{{F≥c2^i}}g. Multiply by 2^{ip} and sum over i.

**(ii) Positive floor:** *Σ_{s_k>0}φ_k^p ≤ C𝒢.* By Lemma 4.3(d) the sum is ≤ (2/κ)∫g(w)Σ_{k∈K(w)}h_k(w)^qdw, where K(w) = {k : w ∈ V_k}. Let k < k′ be in K(w).
If x_{k′} ∈ U_k, then |w−x_{k′}| ≤ 2R_{k′} ≤ εδ_k(x_{k′}), so h_k(w) ≤ 2h_k(x_{k′}) for small ε, and by Lemma 4.3(a) and (F1) h_{k′}(w) ≥ cθS_{R_{k′}}(x_{k′}) ≥ cθC_{1,k}h_k(x_{k′}) ≥ 2h_k(w).
If x_{k′} ∉ U_k, then R_{k′} ≥ c₁R_k/4: otherwise |x_{k′}−x_k| ≤ |x_{k′}−w| + |w−x_k| < 2R_{k′} + b_k − c₁R_k/2 < b_k.
So among the k ∈ K(w) with 2^i ≤ h_k(w) < 2^{i+1} only the second case occurs. Their radii are comparable, with constants depending on c₁, their balls B(x_k,R_k/4) are disjoint and at a distance ≤ 2R_k from w. So their number is bounded. As h_k ≤ CF on V_k ⊂ U_k, Σ_{k∈K(w)}h_k(w)^q ≤ CΣ_{2^i≤CF(w)}2^{iq} ≤ CF(w)^q. This is true for every q > 0.

**(iii) Type A.** *Let k have the children k′ (the chains of type A with the parent k). Then Σ_{k′}φ_{k′}^p ≤ ¼φ_k^p if s_k = 0, and Σ_{k′}φ_{k′}^p ≤ C₈φ_k^p if s_k > 0.*
Let T_kf(z) = A_{εδ_k(z)}f(z). For a child let x′ = x_{k′}, R′ = R_{k′}, H = S_{R′}(x′). By (F1) and (A), H = ½C_{1,k}h_k(x′) and R′ ≤ ½εδ_k(x′). For z ∈ B(x′,R′/4):
- f(z)+g(z) ≥ 2^{−n}H, as in the proof of Lemma 4.2, and A_{R′/4}g(x′) ≤ Cκ₂H by (4.3). So A_{R′/4}f(x′) ≥ 2^{−n−1}H.
- εδ_k(z) ≥ ½εδ_k(x′) ≥ R′, so T_kf(z) ≤ S_{εδ_k(z)}(z) ≤ 2^nS_{εδ_k(x′)/2}(x′) ≤ 2^n(C₅/C₄)C_{1,k}h_k(x′) = 2^{n+1}(C₅/C₄)H ≤ 2^{−n−2}H.
- h_k(z) ≥ c·h_k(x′) = 2cH/C_{1,k}.
Hence ∫_{B(x′,R′/4)}(f−T_kf)_+h_k^q ≥ cR′^nH·(H/C_{1,k})^q, that is, φ_{k′}^p = R′^nH^p ≤ C·C_{1,k}^q∫_{B(x′,R′/4)}(f−T_kf)_+h_k^qdz.
*The balls B(x′,R′/4) of the children of k are disjoint.* Let k′ < k″ be children. If x_{k″} ∈ U_{k′}, then S_{R_{k″}}(x_{k″}) ≥ 4S_{R_{k′}}(x_{k′}) by (F1), so h_k(x_{k″}) ≥ 4h_k(x_{k′}). But |x_{k″}−x_{k′}| ≤ 2R_{k′} ≤ εδ_k(x_{k′}) gives h_k(x_{k″}) ≤ 2h_k(x_{k′}). So (F2) applies. The balls are contained in B(x_k,3R_k).
By Statement 1 with x = x_k, D = R_k, δ = δ_k, multiplied by (θφ_k)^q, and by A_{R_k}f(x_k) ≤ R_k^{2−n}φ_k and K(s_k) ≤ κφ_k^p,
Σ_{k′}φ_{k′}^p ≤ C·C_{1,k}^q∫_{B(x_k,3R_k)}(f−T_kf)_+h_k^qdz ≤ C·C_{1,k}^q(ε²θ^q + κ)φ_k^p.
Since (n−2)q = 2, C_{1,k}^q = C₄^qε^{−2} if s_k = 0, and C_{1,k}^q = C₄^qε^{−2}θ^{−q} if s_k > 0. So the factor is C(θ^q + ε^{−2}κ) ≤ ¼ in the first case (first θ, then κ small) and C(1 + ε^{−2}θ^{−q}κ) ≤ C₈ in the second.

**Conclusion.** By (F4) every chain has type N, or s_k > 0, or type A. So 𝒯 ≤ C𝒢 + ¼𝒯 + C₈Σ_{s_k>0}φ_k^p ≤ C𝒢 + ¼𝒯, and **𝒯 ≤ C𝒢**. When the algorithm stops, every x with f(x) ≥ τ belongs to X_N or satisfies f(x) ≤ C_{1,k}h_k(x) for some k with x ∈ U_k. By Lemmas 4.4 and 4.3(b)
∫_{{f≥τ}}f^p ≤ C𝒢 + Σ_kC_{1,k}^p∫_{U_k}h_k^p ≤ C𝒢 + (C/β)𝒯 ≤ (C/β)𝒢.
The constants do not depend on τ. Let τ → 0. This is (4.1), and β ≥ cλ. ∎

*The best constant.* (1+ε*)^p ≥ 1 + c_nλ gives ε* ≥ c_n′λ; the upper bound (1+λ)^n − 1 is quoted in the statements file.

## 5. Remarks and tests

1. *Where λ enters.* Only in Lemma 4.1. It bounds the number of dyadic scales of a chain by C/β (Lemma 4.3(b)). All other sums are bounded by C𝒢 without λ.
2. *n = 3.* The proof covers n = 3 (q = 2) as well. So it is a second proof of the theorem of the sixth file; the two proofs share the ball walk, fact 1 and Vitali-type arguments, but not the summation.
3. *The size of q.* q > 0 is used in Σ2^{iq} over a geometric sequence of heights (Lemma 4.4, 4.4(i), (ii)) and in the contraction θ^q (4.4(iii)). q ≥ 1 is not needed. My proof of the sixth file needs q ≥ 1, because there the sum of the squares is compared with the square of the sum.
4. *Extremal example.* f = min(1,|x|^{2−n})1_{|x|<R}, log R = 1/λ. Here g ≈ λf, δ⁰(z) ≈ max(|z|,1), h ≈ θ|z|^{2−n}, and the cost of the scales between sR and R is about θ^qλ log(1/s). So the floor cuts the function into boundedly many chains with φ_k ≈ 1 and about 1/λ scales each, and 𝒢 ≈ 1, ∫f^p ≈ 1/λ. The estimates are sharp up to constants.
5. *Statement 1* contains no factor that depends on inf δ; for δ constant it says that ∫_{B(x,3D)}(f−A_{εδ}f)_+ is small if ε and the mean of g are small. *Statement 2* with Y = {y} and g = 0 is the bound A_{2d}f(x) ≥ c(t/d)^{n−2}·(charge at y) for superharmonic f.

**Numerical checks** (`code_blind_A7/checks_A7.py`, output `checks_A7.txt`; evidence only). The walks are simulated with splitting near the small balls.
- *Lemma 2.1*, n = 3, 4, 5, 6, δ(z) = max(|z−y₀|,s), ε = ½, ¼, s = 0.2, 0.1, 0.05. The mean of vρ²D^{n−2} on the dyadic shells around y₀ is 0.24–0.26 for n = 3, 0.041–0.046 for n = 4, 0.009–0.013 for n = 5 and 0.0018–0.0047 for n = 6. In each run it varies by a factor of at most 1.4 from shell to shell.
- *Lemma 3.1*, Λ = 1, one point y, t/d = 0.08 and 0.02. The number of visits of B(y,t) times (d/t)^{n−2} is 0.17 and 0.18 for n = 3, 0.046 and 0.051 for n = 4, 0.017 and 0.016 for n = 5, 0.0054 and 0.0057 for n = 6 (only 36 counts for n = 6). For 20 separated points the mean over y is of the same size; for single y and n ≥ 5 the statistics are too poor.
- *Not tested:* everything in §4.

## 6. Literature

Search on 22 December 2026, after the proofs were on file (11:12 PT): five queries to the arXiv interface at 11:13 PT, without results. I also used the search made for the sixth file (09:34–09:36 PT today, 13 queries). The search was short. No result came from a copy of this repository. The closest papers are those named in the sixth file: Ivanisvili–Jaye–Nazarov (arXiv:1602.05895), Zbarsky (arXiv:1908.08487), Pan–Dong (arXiv:2210.00526). I found no paper with the Theorem or with Statements 1 and 2. Statements 1 and 2 are estimates for a random walk of a standard kind, and similar ones may be known.

*Final version: 11:20 PT, 22 December 2026. The proofs in §2 and §3 were on file at 10:58 PT, the proof in §4 at 11:12 PT; after that only wording, §5 and §6 were changed.*
