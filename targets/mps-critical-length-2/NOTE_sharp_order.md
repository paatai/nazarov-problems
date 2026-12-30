Curated by Paata Ivanisvili

# N138: the sharp order of the constant for N frequencies. Conjecture and plan. NOT a theorem.

Time: Tuesday 29 December 2026, 18:05 PT. Everything in this note is [heuristic] unless marked otherwise.

Let C_N be the best constant in ∫_{−1/2}^{1/2}|Σa_je(λ_jt)|dt ≥ C_NΣ|a_j|/j for N 1-separated frequencies.
Known: c/log N ≤ C_N (Ingham 1950, paper `mps-inequality`) and C_N ≤ C_κ(log log N)^{−(1−κ)/2} for all κ > 0 [proved: `constructor_A5.md`].

**Conjecture.** C_N = (log log N)^{−1/2+o(1)}, perhaps C_N ≍ (log log N)^{−1/2}. Equivalently c(Δ) = (log log 1/(Δ−1))^{−1/2+o(1)} as Δ ↓ 1. This would answer the second part of Question 2 of Jaming and Saba.

**Plan for the lower bound.**
1. *Domination by a harmonic measure.* With R, R_ε, φ as in `constructor_A4.md`, let Ψ = R in the upper and −conj-phase·R_ε in the lower half-plane. Over a run of Λ the two functions are, up to φ, analytic continuations of each other (H = R_ε−e(θ)R). So |Ψ| is almost subharmonic across the runs, and near a
 junction |Ψ| is controlled by φ (local lemma, `constructor_A4.md`, Lemma 2). Below λ_1 there are no frequencies and Ψ ≈ 0 on (−∞,λ_1). Stopping planar Brownian motion at the junctions and on (−∞,λ_1) one expects |a_λ| ≤ CΣ_xP_λ(x)φ^♯(x), where P_λ is a sub-probability and
   P_λ(J) ≤ C/(1+log(dist(λ,J)/|J|)) for intervals J (probability that the motion comes close to J before it is stopped).
2. *Consequence for one block* J_k of 2^k frequencies: (2^{−k}Σ_{J_k}|a_λ|)² ≤ (C/k)∫_0^1|f|² plus small terms, because Σ_xP(x)² ≤ max P·ΣP ≤ C/k. The blocks g_k of the counterexample show that this is sharp. (At a junction with a gap close to 1 the motion must not be stopped; there the influence of φ decays like a power. This case needs care.)
3. *Linearization.* By the Hahn–Banach theorem in the weighted space ℓ¹(P_λ) the domination gives dual functions T_λ with |T̂_λ(x)| ≤ CP_λ(x). For flat data on J_k we get T_k with |T_k| ≤ C and (1/|I|)∫_I|T_k|² ≤ C/(1+log(2^k|I|)) for all intervals I with |I| ≥ 2^{−k}.
4. *Sum over the blocks.* Σ_{k≤K}T_k is then in BMO with norm ≤ C(Σ_{j≤K}1/j)^{1/2} = C(log K)^{1/2}; this is the condition of Fefferman and Sledd–Stegenga for multipliers H¹ → ℓ¹. Inside (0,1) f behaves like an H¹ function because its spectrum is one-sided; near the end points one works in dyadic shells and absorbs
 the low frequencies. This would give Σ_{k≤K}2^{−k}Σ_{J_k}|a_λ| ≤ C(log K)^{1/2}∫_0^1|f|, K ≈ log N.

**What is missing.** A proof of step 1 for arbitrary 1-separated sets (many junctions with small jumps, slowly drifting cosets, clusters of junctions at many scales), and the details of step 4 near the end points.
