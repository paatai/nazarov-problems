Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): the coefficient problem for U(𝕋) and general Bessel systems

Target `coefficient-problem-u` (problem N139). Written from `blind_statements_A.md` (md5 9111085b7c80be41265f61f663bcbe73) alone.
**Version 1 (first complete version), 22 December 2026.**

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 (U(𝕋), ‖F‖_U ≤ C_0β^{−3}log(2/β)) | **VALID**, complete proof | Sections 2, 3 |
| Corollary (U(𝕋) large ⟺ inf_j ‖ψ_j‖_1 > 0) | **VALID**, complete proof | Section 4 |
| Theorem 2 (general spaces with (A_θ), θ < 1) | **VALID**, complete proof, C(β,θ) = C2^{8θ/(1−θ)}β^{−3−θ} | Section 5 |
| Complex version of both | **VALID**, same proof | Section 6 |

No correction of the statements is needed. Theorem 2 is even true for every θ > 0 (Section 7).

**Idea in one paragraph.** For L^∞ one maximizes Σ_ja_j|(H,ψ_j)| − ½‖H‖_2² over the ball |H| ≤ λ_0; at a maximum point no (H,ψ_j) can be small, because a small bounded perturbation ±P in the direction of ψ_j would increase the functional. If the bounded function H is
replaced by a function of the smaller space, there is an error E in L². It is harmless for large a_j, but it destroys the inequality for a_j ≪ ‖E‖_2. The repair: put the error into the functional as a fixed shift, add a small quadratic penalty that ties the new maximum point to
the old one, and maximize again, now over a much smaller L^∞-ball around the old maximum point. The new increment is small in L^∞ and very small in L², so it is cheap in the smaller space and does not disturb the indices with large a_j, and the maximum property takes care of all indices with small a_j. Then one iterates.

## 1. Preliminaries

𝕂 = ℝ or ℂ, L² = L²(T,μ;𝕂), (F,ψ) = ∫Fψ dμ, ‖·‖ = ‖·‖_2. Indices with a_j = 0 may be deleted; so a_j > 0 for all j ∈ J, and Σa_j² ≤ 1, hence a_j ≤ 1. By (B) with one term, ‖ψ_j‖ ≤ 1.

**(1.1)** Σ_j|(F,ψ_j)|² ≤ ‖F‖² for F ∈ L². For finitely supported c, |Σc_j(F,ψ_j)| = |∫FΣc_jψ_j| ≤ ‖F‖(Σ|c_j|²)^{1/2} by (B); take the supremum over c.

**(1.2)** A(F) := Σ_ja_j|(F,ψ_j)| is a seminorm on L² with A(F) ≤ ‖F‖, and it is weakly continuous on bounded sets. The bound is the Cauchy–Schwarz inequality with (1.1). Every term is weakly continuous, and Σ_{j∉J'}a_j|(F,ψ_j)| ≤ (Σ_{j∉J'}a_j²)^{1/2}‖F‖ is uniformly small on bounded sets for suitable finite J'.

**(1.3)** |x+y| + |x−y| ≥ 2max(|x|,|y|) for x, y ∈ 𝕂 (triangle inequality).

## 2. The main proposition

**Proposition A.** Let {ψ_j} satisfy (B) and (N_β), let a_j > 0, Σa_j² ≤ 1, and let 0 < ρ ≤ 1/4. Put

    λ_k = (64/β)(2ρ)^k (k ≥ 0),   ε_k = 2^{−k−2}ρ^{2k} (k ≥ 1).

Suppose that for every k ≥ 0 and every h ∈ L² with |h| ≤ λ_k a.e. a function 𝒢_k(h) ∈ L² with ‖h − 𝒢_k(h)‖ ≤ ε_{k+1} is given. Then there are functions h_k, k ≥ 0, with |h_k| ≤ λ_k a.e., such that the series F = Σ_{k≥0}𝒢_k(h_k) converges in L² and

    |(F,ψ_j)| ≥ (β²/20)a_j   for all j ∈ J.

*Proof.* Let κ_k = 2^{−k−1} for k ≥ 1, so Σ_{k≥1}κ_k = 1/2.

**Construction.** Let H_{−1} = 0 and S_0 = 0. If H_{−1},…,H_{k−1} and S_k are defined (k ≥ 0), put

    𝓗_k = {H ∈ L² : |H − H_{i−1}| ≤ λ_i a.e. for i = 0,…,k},
    Φ_k(H) = A(S_k + H) − ½‖H‖² − Σ_{i=1}^k κ_i‖H − H_{i−1}‖²,

let H_k be a maximum point of Φ_k on 𝓗_k, and put h_k = H_k − H_{k−1}, g_k = 𝒢_k(h_k), E_{k+1} = g_k − h_k, S_{k+1} = S_k + E_{k+1}.

This makes sense. 𝓗_0 contains 0. For k ≥ 1 we have 𝓗_k = 𝓗_{k−1} ∩ {|H − H_{k−1}| ≤ λ_k}, so 𝓗_k ⊂ 𝓗_{k−1} and H_{k−1} ∈ 𝓗_k. The set 𝓗_k is convex, closed and bounded in L², hence weakly compact, and Φ_k is weakly upper semicontinuous on it by (1.2). So H_k exists. The condition with i = k gives |h_k| ≤ λ_k.
Since H_k = Σ_{i≤k}h_i and S_k = Σ_{i<k}(g_i − h_i),

    S_k + H_k = Σ_{i<k}g_i + h_k.                                        (2.1)

Moreover ‖E_k‖ ≤ ε_k for k ≥ 1.

**Step 1: ‖h_0‖ ≤ 1 and ‖h_k‖ ≤ ρ^k for k ≥ 1.** For 0 ≤ t ≤ 1 we have tH_0 ∈ 𝓗_0, and Φ_0(tH_0) = tA(H_0) − ½t²‖H_0‖² is maximal at t = 1. So ‖H_0‖² ≤ A(H_0) ≤ ‖H_0‖, that is, ‖h_0‖ = ‖H_0‖ ≤ 1.

Let k ≥ 1, and let q(H) = ½‖H‖² + Σ_{i<k}κ_i‖H − H_{i−1}‖². Since H_{k−1} ∈ 𝓗_k, we have Φ_k(H_k) ≥ Φ_k(H_{k−1}), and since H_k ∈ 𝓗_{k−1}, we have Φ_{k−1}(H_{k−1}) ≥ Φ_{k−1}(H_k). That is,

    A(S_k + H_k) − q(H_k) − κ_k‖h_k‖² ≥ A(S_k + H_{k−1}) − q(H_{k−1}),
    A(S_{k−1} + H_{k−1}) − q(H_{k−1}) ≥ A(S_{k−1} + H_k) − q(H_k).

We add the two inequalities. The terms with q cancel, and S_k = S_{k−1} + E_k:

    κ_k‖h_k‖² ≤ [A(S_{k−1}+E_k+H_k) − A(S_{k−1}+H_k)] − [A(S_{k−1}+E_k+H_{k−1}) − A(S_{k−1}+H_{k−1})] ≤ 2A(E_k) ≤ 2ε_k.   (2.2)

So ‖h_k‖² ≤ 2ε_k/κ_k = ρ^{2k}.

**Step 2: if a_j ≤ 2λ_k/β, then |(S_k + H_k,ψ_j)| ≥ (β²/16)a_j.** Let E = {|H_k − H_{i−1}| ≤ λ_i/2 for i = 0,…,k}. By Step 1, ‖H_k − H_{i−1}‖ ≤ Σ_{l≥i}‖h_l‖ ≤ Σ_{l≥i}ρ^l ≤ (4/3)ρ^i for 0 ≤ i ≤ k. By Chebyshev's inequality

    μ(T∖E) ≤ Σ_{i≥0} 4(4/3)²ρ^{2i}/λ_i² = (64/9)(β²/4096)Σ_{i≥0}4^{−i} < β²/4.

Hence ∫_E|ψ_j| ≥ β − μ(T∖E)^{1/2}‖ψ_j‖ ≥ β/2. Let P = (β/4)a_j·σ_j·1_E, where σ_j = \overline{ψ_j}/|ψ_j| on {ψ_j ≠ 0} and σ_j = 0 elsewhere (σ_j = sgn ψ_j in the real case). Then |P| ≤ (β/4)a_j ≤ λ_k/2 ≤ λ_i/2 for i ≤ k, since λ_i decreases. So H_k ± P ∈ 𝓗_k, and Φ_k(H_k+P) + Φ_k(H_k−P) ≤ 2Φ_k(H_k). With
x_i = (S_k + H_k,ψ_i) and y_i = (P,ψ_i) this reads

    Σ_ia_i(|x_i+y_i| + |x_i−y_i| − 2|x_i|) ≤ (1 + 2Σ_{i=1}^kκ_i)‖P‖² ≤ 2‖P‖².

By (1.3) all terms on the left are non-negative, and the term with i = j is at least 2a_j(|y_j| − |x_j|). Here y_j = (β/4)a_j∫_E|ψ_j| ≥ (β²/8)a_j and ‖P‖² ≤ (β²/16)a_j². So |x_j| ≥ |y_j| − ‖P‖²/a_j ≥ (β²/16)a_j.

**Step 3: all indices.** Let x_j^{(k)} = (S_k + H_k,ψ_j). We claim that for all k ≥ 0 and j ∈ J

    |x_j^{(k)}| ≥ β²(1/16 − (1/100)Σ_{i=1}^k2^{−i})a_j.                  (2.3)

For k = 0 this is Step 2, because a_j ≤ 1 ≤ 2λ_0/β. Let k ≥ 1. If a_j ≤ 2λ_k/β, use Step 2. Let a_j > 2λ_k/β = (128/β²)(2ρ)^k. Since (S_k + H_k) − (S_{k−1} + H_{k−1}) = E_k + h_k has norm at most ε_k + ρ^k ≤ (33/32)ρ^k,

    |x_j^{(k)} − x_j^{(k−1)}| ≤ (33/32)ρ^k < (33/32)ρ^k·β²a_j/(128(2ρ)^k) < β²2^{−k}a_j/100,

and (2.3) for k follows from (2.3) for k−1.

**Conclusion.** Σ_k‖g_k‖ ≤ Σ_k(‖h_k‖ + ε_{k+1}) < ∞, so F = Σg_k converges in L², and S_k + H_k → F by (2.1), because h_k → 0. By (2.3), |(F,ψ_j)| = lim_k|x_j^{(k)}| ≥ β²(1/16 − 1/100)a_j ≥ (β²/20)a_j. ∎

*Remark.* The functions g_k may be chosen after h_k is known; no regularity of h ↦ 𝒢_k(h) is used.

## 3. Proof of Theorem 1

Black box (Kislyakov, in the form quoted by Nazarov): if ‖f‖_∞ ≤ 1 and 0 < δ < 1/2, there is g ∈ U(𝕋) with ‖f − g‖_2 ≤ δ and ‖g‖_U ≤ C_K log(1/δ). If f is real, g may be taken real: \overline{g} has the Fourier coefficients \overline{ĝ(−n)}, so its block sums over [k,l] are the conjugates of the block sums of g over [−l,−k], ‖\overline g‖_U = ‖g‖_U,
‖Re g‖_U ≤ ‖g‖_U and ‖f − Re g‖_2 ≤ ‖f − g‖_2.

Take ρ = 1/4 in Proposition A. Then λ_k = (64/β)2^{−k}, ε_{k+1} = 2^{−k−3}16^{−k−1} = 2^{−5k−7} and ε_{k+1}/λ_k = β2^{−4k−13} < 1/2. For real h with |h| ≤ λ_k the black box, applied to h/λ_k with δ = ε_{k+1}/λ_k, gives a real 𝒢_k(h) ∈ U(𝕋) with ‖h − 𝒢_k(h)‖_2 ≤ ε_{k+1} and

    ‖𝒢_k(h)‖_U ≤ C_Kλ_k log(2^{4k+13}/β) ≤ C_K(64/β)2^{−k}(4k+14)log(2/β).

So the series F = Σ𝒢_k(h_k) of Proposition A converges absolutely in the Banach space U(𝕋) (and its sum there is its sum in L², because ‖·‖_2 ≤ ‖·‖_U), and ‖F‖_U ≤ 64·36·C_Kβ^{−1}log(2/β), since Σ2^{−k}(4k+14) = 36. The function 20β^{−2}F has all required properties, with C_0 = 20·64·36·C_K. ∎

## 4. Proof of the Corollary

(ii) ⇒ (i): β = inf_j‖ψ_j‖_1 ∈ (0,1], because ‖ψ_j‖_1 ≤ ‖ψ_j‖_2 ≤ 1 (if J = ∅, nothing is to be proved); use Theorem 1.

(i) ⇒ (ii): Let U(𝕋) be large and inf_j‖ψ_j‖_1 = 0. If ψ_j = 0 for some j, then (F,ψ_j) = 0 < a_j for every F, which is impossible. Otherwise the infimum is not attained, so J is infinite and there are distinct j_1, j_2, … with ‖ψ_{j_n}‖_1 ≤ 4^{−n}. Choose positive a_j with Σa_j² = 1 and a_{j_n} ≥ c2^{−n} for some c > 0. For F ∈ U(𝕋) with
|(F,ψ_j)| ≥ a_j for all j we get c2^{−n} ≤ |(F,ψ_{j_n})| ≤ ‖F‖_∞4^{−n} for all n. This is false for large n, because F is bounded (‖F‖_∞ ≤ ‖F‖_U). ∎

## 5. Proof of Theorem 2

Take ρ = 16^{−1/(1−θ)} ≤ 1/16 in Proposition A. For |h| ≤ λ_k, (A_θ) applied to h/λ_k with δ = ε_{k+1}/λ_k = β2^{−2k−9}ρ^{k+2} ≤ 1/2 gives 𝒢_k(h) ∈ X with ‖h − 𝒢_k(h)‖_2 ≤ ε_{k+1} and

    ‖𝒢_k(h)‖_X ≤ Aλ_k(λ_k/ε_{k+1})^θ = Aλ_k·β^{−θ}2^{(2k+9)θ}ρ^{−(k+2)θ} = 64·2^{9θ}ρ^{−2θ}Aβ^{−1−θ}·[2^{1+2θ}ρ^{1−θ}]^k.

Since ρ^{1−θ} = 1/16, the bracket is at most 1/2. So Σ_k‖𝒢_k(h_k)‖_X ≤ 128·2^{9θ}·2^{8θ/(1−θ)}Aβ^{−1−θ}. The series converges in the Banach space X, its sum is F because ‖·‖_2 ≤ ‖·‖_X, and 20β^{−2}F is the required function, with C(β,θ) = 2560·2^{9θ+8θ/(1−θ)}β^{−3−θ}. ∎

## 6. Complex version

Sections 1 and 2 are written for 𝕂 = ℂ as well: (1.1) uses (B) for complex families, (1.3) holds for complex numbers, 𝓗_k is defined with the complex modulus and is a closed bounded convex set of the (real) Hilbert space L²(T,μ;ℂ), and P is a complex multiple of \overline{ψ_j}/|ψ_j|. Sections 3 and 5 then apply word for word, with complex h and without the
passage to real parts; the black box is a statement on complex functions f ∈ L^∞(𝕋), and (A_θ) is now assumed for complex f. ∎

## 7. Addition

(to be completed)
