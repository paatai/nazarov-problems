Curated by Paata Ivanisvili

# Blind reconstruction, statements A7: the endpoint p = n/(n−2) for balls in every dimension n ≥ 3 (N029, question (b))

22 December 2026. Started 10:08 PT. The time of this version is in the last line.

**Read.** `/tmp/work/RULES_BLIND2.md`, `targets/almost-centered-lambda/blind_statements_A7.md` (md5 af4e133c7b3b7510d6e15a1663c762dc), and my own report `blind_reconstruction_A6.md`. From the earlier task I also know the sheet N029 and the paper `paper/almost-centered-lower-bounds`. LEVELNOTE Nothing else of the target folder was opened or listed; no git history.

## 0. Verdict table

| Claim | Verdict | Where |
|---|---|---|
THEOREMROW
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

(i) *Let z ∈ Ω, |z−z₀| > ρ(z), and let X be uniform on B(z,ρ(z)). Let H be the event |X−z₀| ≤ ρ(X). Then 𝔼[h(X); H] ≤ Cρ₀^{2−n}ℙ(H).* We may assume ℙ(H) > 0; then ρ(z), ρ(X) and ρ₀ are comparable on H. If |z−z₀| ≥ 1.1ρ(z), then |X−z₀| ≥ ρ(z)/10 and h(X) ≤ Cρ₀^{2−n}. If |z−z₀| < 1.1ρ(z), then H contains B(z,ρ(z)) ∩ B(z₀,ρ(z)/4), because there ρ(X) ≥ ρ(z) − ½ρ(z) ≥ |X−z₀|. This set has a volume ≥ cρ(z)^n, so ℙ(H) ≥ c, while 𝔼h(X) ≤ Cρ(z)^{2−n}.

(ii) *ℙ(τ < T) ≥ c(ρ₀/D)^{n−2}.* If ℙ(τ = 0) ≥ c(ρ₀/D)^{n−2}, this is clear. In general 𝔼h(X₀) ≥ (4D)^{2−n}. The contribution of τ = 0 is ≤ C D^{−n}∫_{|z−z₀|≤2ρ₀}h dz ≤ CD^{−n}ρ₀². On {τ ≥ 1} h(X_{j∧τ∧T}) is a martingale; it is uniformly integrable, since h(X_j) ≤ (inf ρ)^{2−n} for j < τ and by (i). At time T, |X_T−z₀| ≥ 8D. So
(4D)^{2−n} ≤ CD^{−n}ρ₀² + Cρ₀^{2−n}ℙ(1 ≤ τ < T) + (8D)^{2−n}, that is, ℙ(τ < T) ≥ ρ₀^{n−2}(cD^{2−n} − CD^{−n}ρ₀²).
This proves (ii) if ρ₀ ≤ c₃D with a small c₃. If c₃D < ρ₀ ≤ 6D, then X₀ ∈ B(x,D); in this case ρ ≥ c₃D − ½·|z−z₀|... LARGECASE

(iii) *After τ.* Let z = X_τ, |z−z₀| ≤ ρ(z). With a probability ≥ c the next point X_{τ+1} is in B(z₀,ρ₀/8), because |B(z,ρ(z)) ∩ B(z₀,ρ₀/8)| ≥ cρ₀^n. From there ρ(X_{τ+1}) ≥ ρ₀ − ρ₀/16 > ρ₀/4, and the density of X_{τ+2} is ≥ cρ₀^{−n} on B(z₀,ρ₀/8). All these points are in Ω, because ρ₀/8 ≤ D. So v ≥ cρ₀^{−n}(ρ₀/D)^{n−2} = cD^{2−n}ρ₀^{−2} almost everywhere on B(z₀,ρ₀/8). ∎

## 3. Statement 2

STATEMENT2

*Version of VERSION_TIME PT, 22 December 2026.*
