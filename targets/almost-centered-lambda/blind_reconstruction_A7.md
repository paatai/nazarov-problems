Curated by Paata Ivanisvili

# Blind reconstruction, statements A7: the endpoint p = n/(n−2) for balls in every dimension n ≥ 3 (N029, question (b))

22 December 2026. Started 10:08 PT. The time of this version is in the last line.

**Read.** `/tmp/work/RULES_BLIND2.md`, `targets/almost-centered-lambda/blind_statements_A7.md` (md5 af4e133c7b3b7510d6e15a1663c762dc), and my own report `blind_reconstruction_A6.md`. From the earlier task I also know the sheet N029 and the paper `paper/almost-centered-lower-bounds`. Level 1 so far. Nothing else of the target folder was opened or listed; no git history.

## 0. Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem (gain of order λ, all f, p = n/(n−2)) | n = 3: proved in the sixth file. n ≥ 4: **IN PROGRESS** (not reconstructed so far) | §4 |
| Statement 1 (peaks) | **VALID**, complete proof | §2 |
| Statement 2 (additivity of fluxes) | **VALID**, complete proof | §3 |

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

## 4. The Theorem for n ≥ 4

Not finished in this version.

*First version, 10:58 PT, 22 December 2026.*
