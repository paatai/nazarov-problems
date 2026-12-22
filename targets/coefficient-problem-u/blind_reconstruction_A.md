Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): the coefficient problem for U(𝕋) and general Bessel systems

Target `coefficient-problem-u` (problem N139). Written from `blind_statements_A.md` (md5 9111085b7c80be41265f61f663bcbe73) alone.
**Final version, 22 December 2026.** Main sections: 2 (the construction) and 3 (Theorem 1).

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 (U(𝕋), ‖F‖_U ≤ C_0β^{−3}log(2/β)) | **VALID**, complete proof | Sections 2, 3 |
| Corollary (U(𝕋) large ⟺ inf_j ‖ψ_j‖_1 > 0) | **VALID**, complete proof | Section 4 |
| Theorem 2 (general spaces with (A_θ), θ < 1) | **VALID**, complete proof, C(β,θ) = C2^{8θ/(1−θ)}β^{−3−θ} | Section 5 |
| Complex version of both | **VALID**, same proof | Section 6 |

No correction of the statements is needed. **Additions with complete proofs, not part of the claims:**
* Section 7: Theorem 2 is true for every θ > 0, with the constant C(θ)β^{−3−3θ}, and even if Aδ^{−θ} in (A_θ) is replaced by A exp(bδ^{−a}) with some b ≥ 0 and 0 < a < 2/3.
* Section 8: if Aδ^{−θ} is replaced by an arbitrary finite function of δ, the conclusion holds for all sequences with Σ_ja_j^p ≤ 1, for every fixed p < 2. The hypothesis is then equivalent to the dual condition ‖ψ‖_{X*} ≥ γ(β) > 0 for all ψ with ‖ψ‖_2 ≤ 1, ‖ψ‖_1 ≥ β, which is also necessary.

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

## 7. Addition: Theorem 2 without the condition θ < 1

The condition θ < 1 was used only because (2.2) estimates ‖h_k‖² by the first power of ‖E_k‖. The bracket in (2.2) is a second difference of A, and at H_{k−1} no index is bad. This gives an estimate of ‖h_k‖ by ‖E_k‖ itself.

**Theorem 2⁺.** Let A ≥ 1, b ≥ 0, 0 < a < 2/3, and let ω(δ) ≤ A exp(bδ^{−a}) for 0 < δ ≤ 1/2. Let X be as in Theorem 2, with (A_θ) replaced by

(A_ω)  for every f with ‖f‖_∞ ≤ 1 and every δ ∈ (0,1/2] there is g ∈ X with ‖f − g‖_2 ≤ δ and ‖g‖_X ≤ ω(δ).

Then for all systems with (B), (N_β) and all a_j ≥ 0 with Σa_j² ≤ 1 there is F ∈ X with |(F,ψ_j)| ≥ a_j for all j and ‖F‖_X ≤ C(β,a,b)A. If ω(δ) = Aδ^{−θ} with any θ > 0, then ‖F‖_X ≤ C(θ)β^{−3−3θ}A. (Real and complex case.)

**(7.1)** For x, y, e ∈ 𝕂, x ≠ 0, the number D = |x+y+e| − |x+y| − |x+e| + |x| satisfies |D| ≤ 8|y||e|/|x|.

*Proof.* Clearly |D| ≤ 2min(|y|,|e|). If |x| ≤ 2(|y|+|e|), then |D| ≤ 2min(|y|,|e|)·2(|y|+|e|)/|x| ≤ 8|y||e|/|x|. If |x| > 2(|y|+|e|), then |x+sy+te| ≥ |x|/2 for s, t ∈ [0,1]. The second derivative of z ↦ |z| at z ≠ 0 is a quadratic form on ℝ² of norm 1/|z|, and D is the integral of its values on the pair (y,e) at the points x+sy+te
over (s,t) ∈ [0,1]². So |D| ≤ 2|y||e|/|x|. ∎

*Proof of Theorem 2⁺.* We may assume a_j > 0. Fix τ ∈ (0,1/2] with (3/2+2τ)a < 1, and let c_1 = (2Σ_{k≥1}k^{−1−τ})^{−1}, c_2 = (Σ_{k≥0}(k+1)^{−1−2τ})^{−1/2} ≤ 1. Put

    r_k = 2^{−k},   t_k = c_2(k+1)^{−1/2−τ},   λ_k = 160r_k/(βt_k)   (k ≥ 0),
    κ_k = c_1k^{−1−τ},   ε_k = β²κ_kr_k/160   (k ≥ 1).

So Σ_{k≥1}κ_k = 1/2, Σ_{k≥0}t_k² = 1, t_k ≤ 1, λ_0 ≥ 160/β, and λ_k is non-increasing, because ½·2^{1/2+τ} ≤ 1. We use the construction from the proof of Proposition A, word for word, with these numbers, where 𝒢_k(h) ∈ X is given by (A_ω): for |h| ≤ λ_k,

    ‖h − 𝒢_k(h)‖ ≤ ε_{k+1},   ‖𝒢_k(h)‖_X ≤ λ_kω(δ_k),   δ_k = ε_{k+1}/λ_k = (c_1c_2/51200)β³(k+1)^{−3/2−2τ} < 1/2.

Let x_j^{(k)} = (S_k + H_k,ψ_j). We prove by induction on k ≥ 0:

(a) ‖h_k‖ ≤ r_k;  (b) if a_j ≤ 2λ_k/β, then |x_j^{(k)}| ≥ (β²/16)a_j;  (c) |x_j^{(k)}| ≥ (β²/20)a_j for all j ∈ J.

*(a).* For k = 0 see Step 1 in Section 2. Let k ≥ 1. The first inequality in (2.2) reads κ_k‖h_k‖² ≤ Σ_ja_jD_j, where D_j is the number D in (7.1) for x = x_j^{(k−1)}, y = (h_k,ψ_j), e = (E_k,ψ_j); indeed S_{k−1}+H_k = (S_{k−1}+H_{k−1})+h_k. By (c) for k−1, a_j/|x_j^{(k−1)}| ≤ 20β^{−2}. So (7.1), the Cauchy–Schwarz inequality and (1.1) give

    κ_k‖h_k‖² ≤ 160β^{−2}Σ_j|(h_k,ψ_j)||(E_k,ψ_j)| ≤ 160β^{−2}‖h_k‖‖E_k‖ ≤ 160β^{−2}ε_k‖h_k‖ = κ_kr_k‖h_k‖.

*(b).* By (a), ‖H_k − H_{i−1}‖ ≤ Σ_{l≥i}r_l = 2r_i for 0 ≤ i ≤ k. So the set E = {|H_k − H_{i−1}| ≤ λ_i/2, 0 ≤ i ≤ k} satisfies μ(T∖E) ≤ Σ_i16r_i²/λ_i² = (β²/1600)Σ_it_i² < β²/4. The rest of Step 2 in Section 2 applies without change, since Σκ_k = 1/2.

*(c).* If a_j ≤ 2λ_k/β, this is (b). Otherwise let i ≤ k be the least index with a_j > 2λ_i/β. Since a_j ≤ 1 ≤ 2λ_0/β, we have i ≥ 1 and a_j ≤ 2λ_{i−1}/β, so |x_j^{(i−1)}| ≥ (β²/16)a_j by (b) for i−1. Moreover ε_l ≤ r_l/320, so

    |x_j^{(k)} − x_j^{(i−1)}| ≤ Σ_{l=i}^k(‖E_l‖ + ‖h_l‖) ≤ 3r_i = 3βt_iλ_i/160 < (3/320)β²a_j < (β²/80)a_j,

and (c) follows. This completes the induction.

As in Section 2, F = Σg_k converges in L² and |(F,ψ_j)| ≥ (β²/20)a_j for all j. Finally Σ_k‖g_k‖_X ≤ Σ_kλ_kω(δ_k), and here λ_k ≤ C_τβ^{−1}2^{−k}(k+1)^{1/2+τ} and ω(δ_k) ≤ A exp(bC_τβ^{−3a}(k+1)^{(3/2+2τ)a}). The exponent of k+1 is less than 1, so the sum is at most C(β,a,b)A. If ω(δ) = Aδ^{−θ}, take τ = 1/4; then
λ_kω(δ_k) ≤ C(θ)Aβ^{−1−3θ}2^{−k}(k+1)^{3/4+2θ}, and the sum is at most C(θ)Aβ^{−1−3θ}. Multiply F by 20β^{−2}. ∎

**Remarks.**
1. *Which spaces are covered.* Theorem 1 of Kislyakov's paper gives (A_ω) with ω(δ) = C(1+log(1/δ)) for every Banach space X ⊂ L², ‖f‖_2 ≤ ‖f‖_X, that satisfies his axioms A1 and A2 on a probability space, for example (his Corollary 1) for the bounded functions on a cube whose convolutions with finitely many Calderón–Zygmund kernels are bounded.
   So all these spaces are large as well, with the bound C_Xβ^{−3}log(2/β) (Section 3 with X in place of U(𝕋)).
2. *The condition (A_ω) for some finite function ω is a dual condition.* Let ‖ψ‖_{X*} = sup{|(g,ψ)| : ‖g‖_X ≤ 1}. Then (A_ω) holds for some finite ω if and only if for every β > 0 there is γ(β) > 0 with ‖ψ‖_{X*} ≥ γ(β) whenever ‖ψ‖_2 ≤ 1 and ‖ψ‖_1 ≥ β. (⇒: ‖ψ‖_1 ≤ ω(β/2)‖ψ‖_{X*} + β/2. ⇐: γ(δ)^{−1}‖ψ‖_{X*} + δ‖ψ‖_2 ≥ ‖ψ‖_1 for all ψ ∈ L²,
   so by the Hahn–Banach theorem the unit ball of L^∞ lies in the closure of γ(δ)^{−1}B_X + δB_{L²}, hence in γ(δ)^{−1}B_X + 2δB_{L²}. With the largest possible γ, which is non-decreasing, (A_ω) holds for ω(δ) = max(1, 1/γ(δ/2)).) This dual condition is necessary for a uniform version of Theorem 2 (take one function ψ and a_1 = 1).
3. *Limits of the method.* The two series Σκ_k < ∞ (the penalties must not change the quadratic term by more than a constant factor) and Σt_k² < ∞ (the sets where a constraint is active must have small total measure) force δ_k to decrease like k^{−3/2−}. I do not know whether Theorem 2⁺ holds for every finite function ω; for ℓ^p-sequences with p < 2 see Section 8.

## 8. Second addition: arbitrary approximation functions, ℓ^p-sequences with p < 2

**Theorem 3.** Let X be a Banach space that is a linear subspace of L² with ‖f‖_2 ≤ ‖f‖_X. The following are equivalent.

(i) For every β ∈ (0,1] there is γ(β) > 0 with ‖ψ‖_{X*} ≥ γ(β) for all ψ ∈ L² with ‖ψ‖_2 ≤ 1 and ‖ψ‖_1 ≥ β.
(ii) (A_ω) holds for some finite non-increasing function ω: (0,1/2] → [1,∞).
(iii) For every β ∈ (0,1] and every p ∈ (0,2) there is C < ∞ such that for all systems with (B), (N_β) and all a_j ≥ 0 with Σ_ja_j^p ≤ 1 there is F ∈ X with |(F,ψ_j)| ≥ a_j for all j and ‖F‖_X ≤ C.

(i) ⇔ (ii) is Remark 2 of Section 7. (iii) ⇒ (i): take one function ψ and a_1 = 1. We prove (ii) ⇒ (iii). The idea: Proposition A is used in blocks of n steps with constant parameters; at the beginning of each block all old penalties and constraints are dropped. This is possible for a bounded potential in place of |·|, but every
restart lowers the guaranteed level of the small indices by the factor β²/80. If n is large, the scale decreases by the factor 2^{−n} in a block, and the loss is a small power of a_j.

**The potential.** For z ∈ 𝕂 let φ(z) = |z| − χ(z), where χ(z) = 0 for |z| ≤ 1/2, χ(z) = (|z| − 1/2)² for 1/2 ≤ |z| ≤ 1 and χ(z) = |z| − 3/4 for |z| ≥ 1. Then 0 ≤ φ ≤ 3/4 and φ(z) = 3/4 for |z| ≥ 1. The function χ is of class C¹. Its second derivative (which exists for |z| ≠ 1/2, 1) has the eigenvalues χ''(r) and χ'(r)/r, r = |z|, in the radial and in the
tangential direction, and both lie in [0,2]. Hence

(8.1)  |χ(z+v) + χ(z−v) − 2χ(z)| ≤ 2|v|²,   |χ(z+v+w) − χ(z+v) − χ(z+w) + χ(z)| ≤ 2|v||w|.

Fix an integer n ≥ 400 and put q = β²2^{−n}/(400n).

**Lemma 8.2 (one block).** Let b_j > 0, Σ_jb_j² ≤ 1, 0 < η ≤ 1, and let G ∈ X satisfy Σ{b_j² : |(G,ψ_j)| < b_j} ≤ η². Then there is G' ∈ X with ‖G' − G‖_X ≤ C_1η, ‖G' − G‖_2 ≤ 5η and, for b_j' = (β²/80)b_j,

    Σ{b_j'² : |(G',ψ_j)| < b_j'} ≤ (qη)².

Here C_1 depends only on β, n and ω.

*Proof.* Let Â(F) = Σ_jb_j²φ((F,ψ_j)/b_j). The terms are weakly continuous and bounded by b_j², so Â is weakly continuous on L². Let κ = 1/(2n), Λ = 8√n/β and

    r_k = 2^{1−k}η, λ_k = Λr_k (k ≥ 0),   ε_k = β²r_k/(800n) (k ≥ 1).

Let S_0 = G and H_{−1} = 0. For k = 0,1,…,n−1 let 𝓗_k = {H : |H − H_{i−1}| ≤ λ_i, 0 ≤ i ≤ k}, let H_k be a maximum point on 𝓗_k of

    Φ_k(H) = Â(S_k + H) − ½‖H‖² − κΣ_{i=1}^k‖H − H_{i−1}‖²,

let h_k = H_k − H_{k−1}, choose g_k ∈ X with ‖g_k − h_k‖ ≤ ε_{k+1} by (A_ω), and put E_{k+1} = g_k − h_k, S_{k+1} = S_k + E_{k+1}. Since δ := ε_{k+1}/λ_k = β³/(12800n^{3/2}) does not depend on k, we have ‖g_k‖_X ≤ λ_kω(δ). Let G' = S_n + H_{n−1} = G + Σ_{k<n}g_k. Then
‖G' − G‖_X ≤ ω(δ)Λ·4η =: C_1η.

Let x_j^{(k)} = (S_k + H_k,ψ_j) for k ≥ 0 and x_j^{(−1)} = (G,ψ_j). We prove for k = 0,…,n−1:

(a) ‖h_k‖ ≤ r_k;  (b) if b_j ≤ 4λ_k/β, then |x_j^{(k)}| ≥ (β²/32)b_j;  (c) |x_j^{(k)}| ≥ (β²/40)b_j for all j.

*(a), k = 0.* Φ_0(H_0) ≥ Φ_0(0) gives ½‖h_0‖² ≤ Â(G+H_0) − Â(G) ≤ Σ_jb_j²(3/4 − φ((G,ψ_j)/b_j)) ≤ (3/4)η², since only the indices with |(G,ψ_j)| < b_j contribute. So ‖h_0‖ ≤ 2η = r_0.

*(a), k ≥ 1.* As in (2.2), with v = S_{k−1} + H_{k−1},

    κ‖h_k‖² ≤ Â(v+h_k+E_k) − Â(v+h_k) − Â(v+E_k) + Â(v).

The right side is a sum over j of b_j² times a second difference of φ = |·| − χ. With y_j = (h_k,ψ_j), e_j = (E_k,ψ_j), (7.1), (8.1) and (c) for k−1, the term with index j is at most (8b_j/|x_j^{(k−1)}| + 2)|y_j||e_j| ≤ (320β^{−2}+2)|y_j||e_j| ≤ 400β^{−2}|y_j||e_j|. So κ‖h_k‖² ≤ 400β^{−2}‖h_k‖ε_k, that is, ‖h_k‖ ≤ 800nβ^{−2}ε_k = r_k.

*(b).* We have ‖H_k − H_{i−1}‖ ≤ Σ_{l≥i}r_l = 2r_i, so E = {|H_k − H_{i−1}| ≤ λ_i/2, 0 ≤ i ≤ k} satisfies μ(T∖E) ≤ Σ_{i<n}16r_i²/λ_i² = 16n/Λ² = β²/4, and ∫_E|ψ_j| ≥ β/2. Let P = (β/8)b_jσ_j1_E with σ_j as in Section 2. Then |P| ≤ λ_k/2 and H_k ± P ∈ 𝓗_k. Let y_i = (P,ψ_i). The maximum property, 2κk ≤ 1,
(1.3) and (8.1) give

    2b_j(|y_j| − |x_j|) − 2Σ_i|y_i|² ≤ Σ_ib_i²[φ((x_i+y_i)/b_i) + φ((x_i−y_i)/b_i) − 2φ(x_i/b_i)] ≤ (1+2κk)‖P‖² ≤ 2‖P‖²,   where x_i = x_i^{(k)}.

So b_j(|y_j| − |x_j^{(k)}|) ≤ 2‖P‖² ≤ (β²/32)b_j², and |y_j| ≥ (β²/16)b_j. This proves (b).

*(c).* If b_j ≤ 4λ_k/β, use (b). Otherwise let i ≤ k be the least index with b_j > 4λ_i/β. If i ≥ 1, then |x_j^{(i−1)}| ≥ (β²/32)b_j by (b). If i = 0, then b_j > 8Λη/β > η, so |(G,ψ_j)| ≥ b_j by the hypothesis on G, that is, |x_j^{(−1)}| ≥ b_j. The change from step i−1 to step k is at most Σ_{l≥i}(1+1/800)r_l ≤ 3r_i = 3λ_i/Λ < 3βb_j/(4Λ) =
3β²b_j/(32√n) ≤ (3/640)β²b_j < (1/32 − 1/40)β²b_j. This proves (c).

*Conclusion.* ‖G' − G‖_2 ≤ Σ_{k<n}(‖h_k‖ + ε_{k+1}) ≤ (1+1/800)·4η ≤ 5η. If |(G',ψ_j)| < b_j', then, since G' = S_{n−1} + H_{n−1} + E_n and by (c) for k = n−1, |(E_n,ψ_j)| ≥ (β²/40)b_j − b_j' = b_j'. So the sum in question is at most Σ_j|(E_n,ψ_j)|² ≤ ε_n² = (qη)². ∎

**Proof of (ii) ⇒ (iii).** Let a_j > 0 and Σa_j^p ≤ 1. Let N_0 = 5n2^n and ς = log(80/β²)/log N_0, and fix n ≥ 400 so large that ς ≤ min(1, 2/p − 1). Put b_j = a_j^{p/2}, so Σb_j² ≤ 1. Start with G_0 = 0, η_0 = 1 and apply Lemma 8.2 repeatedly. This gives G_m ∈ X, m ≥ 0, such that for b_j^{(m)} = (β²/80)^mb_j

    Σ{(b_j^{(m)})² : |(G_m,ψ_j)| < b_j^{(m)}} ≤ q^{2m},   ‖G_{m+1} − G_m‖_X ≤ C_1q^m,   ‖G_{m+1} − G_m‖_2 ≤ 5q^m.

Since q ≤ 1/2, G_m converges in X to a function F with ‖F‖_X ≤ 2C_1, and ‖F − G_m‖_2 ≤ 10q^m. Fix j. Since β²/(80q) = N_0, the condition b_j^{(m)} ≥ 20q^m means N_0^mb_j ≥ 20. Let m be the least integer m ≥ 0 with this property. Then b_j^{(m)} > q^m, hence |(G_m,ψ_j)| ≥ b_j^{(m)}, and
|(F,ψ_j)| ≥ b_j^{(m)} − 10q^m ≥ ½b_j^{(m)} = ½(β²/80)^mb_j. If m ≥ 1, then N_0^{m−1}b_j < 20, so (β²/80)^m = N_0^{−ςm} ≥ (b_j/(20N_0))^ς ≥ (β²/1600)b_j^ς; for m = 0 this is trivial. Altogether

    |(F,ψ_j)| ≥ (β²/3200)b_j^{1+ς} ≥ (β²/3200)b_j^{2/p} = (β²/3200)a_j,

because b_j ≤ 1 and 1+ς ≤ 2/p. The function 3200β^{−2}F has the required properties. ∎

## 9. The black boxes

Both were compared with the sources.
* Kislyakov, Studia Math. 113 (1995), Theorem 4 (p. 183, scan of the journal): "For every F ∈ L^∞(𝕋) with ‖F‖_∞ ≤ 1 and every 0 < ε ≤ 1 there exists a function G ∈ U^∞ with the following properties: |G| + |F−G| = |F|; m{F ≠ G} ≤ ε‖F‖_1; ‖G‖_{U^∞} ≤ const(1+log ε^{−1})." The norm is the one in the statements file.
* Nazarov 1997, end of Section 3 (author's TeX file): "If ‖f‖_{L^∞(𝕋)} ≤ 1, then for every δ ∈ (0,1/2), say, there exists g ∈ U(𝕋) such that ‖f−g‖_{L²(𝕋)} ≤ δ while ‖g‖_{U(𝕋)} ≤ C log(1/δ)."
* The second follows from the first: take ε = δ²/4, so ‖F − G‖_2² ≤ m{F ≠ G} ≤ δ²/4, because |F−G| ≤ |F| ≤ 1. The Fejér means G∗K_N are trigonometric polynomials with ‖G∗K_N‖_U ≤ ‖G‖_U (the norm is invariant under rotations and K_N ≥ 0, ∫K_N dm = 1), and G∗K_N → G in L². So g = G∗K_N for large N has the required properties.

Only the second form is used, and only in Section 3. The theorem of Nazarov on L^∞ and C(𝕋) is not used; Step 2 for k = 0 is a version of his argument (functional Φ_B in Section 3 of his paper).

## 10. Special cases and tests

* *One function, a_1 = 1.* The claim is ‖ψ‖_{X*} ≥ c(β), which is the trivial necessary condition.
* *X = L^∞, 𝒢_k(h) = h.* Then E_k = 0, (2.2) gives h_k = 0 for k ≥ 1, and the construction stops after one step, with ‖F‖_∞ ≤ Cβ^{−3}. This is Nazarov's proof (he has β^{−3} for this argument and β^{−2} with another functional).
* *All ψ_j equal up to factors, or linearly dependent.* Allowed by (B); the proof does not use independence.
* *Infinitely many j.* No limit over finite subsystems is taken. The functional contains all indices from the beginning, and every index is "small" for finitely many steps only.
* *Unbounded ψ_j.* The functions Σ±a_jψ_j may be unbounded at every step; this is why the constraints |H − H_{i−1}| ≤ λ_i are needed, and why old constraints must be kept (otherwise H_k ∈ 𝓗_{k−1} fails and (2.2) breaks down).
* *A test for θ ≥ 1.* Let w ≥ 1 be a finite function with μ{w > t} = t^{−2/θ} for t ≥ 1, and X = {f : ‖f‖_X = ‖fw‖_∞ < ∞}. With g = f·1_{w ≤ t} one sees that X satisfies (A_θ), and f = 1 shows that the exponent θ cannot be lowered. Here the conclusion can be checked directly for every θ > 0: maximize A(H) − ½‖H‖² over |H| ≤ M/w. On the set {w ≤ √M} ∩ {|H| ≤ √M/2}, whose complement
  has measure at most M^{−1/θ} + 4/M, the constraint is at most half used, so one step gives |(H,ψ_j)| ≥ (β²/16)a_j for all j if M ≥ M(β,θ). This agrees with Section 7 (no restriction θ < 1).
* *Where the claim is not trivial.* An approximation of the L^∞ solution with one error E ≠ 0 leaves infinitely many bad indices in general, and the norm of a one-step approximation with error ≪ min a_j is unbounded. The repair in Section 2 costs only a convergent series.

`code_blind_A/scheme_exact.py` runs the construction with exact maximum points (enumeration of all sign patterns) for 300 random systems with up to 10 functions, 10 steps and adversarial errors, and once more with small balls, where the constraints are active on up to 97% of T. No violation of Steps 1–3; the inequalities that express maximality hold up to rounding.
`second_difference.py`: the largest value found for the quotient in (7.1) is 2. No proof depends on these tests.

## 11. Points that a checker should look at first

1. (2.2): both comparisons are admissible (H_{k−1} ∈ 𝓗_k and H_k ∈ 𝓗_{k−1}), and the quadratic terms cancel.
2. Step 2: P vanishes where one of the k+1 constraints is more than half used; |P| ≤ λ_k/2 needs a_j ≤ 2λ_k/β and λ_i ≥ λ_k for i ≤ k.
3. Step 3: once a_j > 2λ_k/β, the total later change of (S_k+H_k,ψ_j) is at most β²a_j/100.
4. Section 3: the logarithm: λ_k/ε_{k+1} = 2^{4k+13}/β.

## 12. Literature

The search was made after the proofs in Sections 1–8 had been written down (22 December 2026, from 01:01 PT on; web searches, OpenAlex, Math-Net.Ru, the text of the sources below).

*Known before.*
* de Leeuw, Katznelson, Kahane 1977: C(𝕋) is large for the trigonometric system. Kislyakov 1981 (quoted in his paper in Ann. Inst. Fourier 38 (1988)): the same for U(𝕋), even with the additional condition f̂(n) = 0 for n < 0.
* Nazarov 1997, introduction: U(𝕋) is known to be large for orthonormal systems with sup_j‖ψ_j‖_∞ < ∞; the general method needs, for instance, a bound of the ψ_j in L²log^{2+δ}L.
* Nazarov 1997, end of Section 3: under (B) and (N_β) there is F ∈ U(𝕋) with |(F,ψ_j)| ≥ a_j if Σa_j²|log a_j|^γ < ∞ for some γ > 2. He writes that he first thought he could prove that U(𝕋) is large, then found a mistake, and in the concluding remarks that the question is open.
* The same paper contains the conjecture that X is large with respect to {ψ_j} if and only if there is c > 0 such that for all b_j > 0 with Σb_j² = 1 some f ∈ X with ‖f‖_X = 1 has Σb_j|(f,ψ_j)| ≥ c; he believes that it is false in general.
* K. Ball 1991 (plank theorem for symmetric bodies): every Banach space, functionals of norm 1, and Σa_j < 1. F. Lust-Piquard 1997: spaces of matrices.

*Later work.* The only citing paper listed in OpenAlex (coded apertures, 2019) and the survey of plank theorems arXiv:2203.05540 (version of October 2025, Section 5.3) use or quote only the theorem for L^p. I found no paper that treats U(𝕋) under (B) and (N_β), and no theorem like Theorems 2, 2⁺ or 3.

*Verdict.* Theorem 1 answers the question that Nazarov left open in 1997, and it is new as far as I can tell; so are Theorem 2 and the additions. The ingredients are known: Bang's argument in the form of Nazarov, the correction theorem of Kislyakov, and, for the choice of the penalties, the idea of smooth variational principles (Borwein–Preiss).

## 13. Files opened

In the repository only `blind_statements_A.md`. Outside: the scan of Kislyakov's paper and the author's TeX file of Nazarov's paper (web archive copies, in /tmp), opened at 00:47–00:50 PT, after version 1 of this report (Sections 0–6) had been saved at 00:43 PT.

*Disclosure.* At about 01:02 PT, after Sections 1–8 had been written, one web search (on the conjecture about large spaces) returned a snippet from the public copy of this repository: two rows of its problem table, on N140 and N141. The page was not opened and the search was not continued. The snippet says nothing about N139, and nothing in this report was changed because of it.
