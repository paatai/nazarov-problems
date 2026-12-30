Curated by Paata Ivanisvili

# N213, D1: blind reconstruction of S3, S4, S5

Wednesday 30 December 2026 (Pacific time). STATE: complete.

Input: only EX/blind_inputs/n213_D1_blind_statements.md. No other file on this problem was opened.

## 0. Verdicts
| statement | verdict | level |
|---|---|---|
| S3 | PROVED, with the additional term κ(1−κ)Var(abs(f)^q) on the smaller side | 1 |
| S4 | PROVED; n−1 is sharp; for p > 2 the only extremals are f = vx_j | 1 |
| S5 | PROVED; sharp for f = vx₁ | 1 |

*Idea.* Apply the spectral gap not to f but to the map (F(f), κ^{1/2}abs(f)^q) into H⊕ℝ, F(a) = abs(a)^{q−1}a. Lemma 1: its squared differences are ≤ 4G_p. Lemma 2: the variance of the second coordinate pays for the mean of the first one. S4 is the cube case; S5 follows by differentiation in ρ.

## 1. Numerical tests (run before the proofs were written; programs in code_n213_D1_blind_reconstruction)
- *S3:* up to 400 random spaces with 2–6 points (those with gap < 10^{−6} before scaling were skipped), K scaled to spectral gap 1, f with values in ℝ^d, d ≤ 3, p = 2, 2.05, 2.5, 3, 4, 5.5, 7, 10, minimization over f: the smallest quotients lie between 1−10^{−12} and 1+10^{−11} for every p. The stronger form in Section 3: 20000 random cases, no violation beyond rounding.
- *S4, S5:* cubes n = 1, 2, 3, same p, 40 optimizations each, ρ ∈ {0.02, 0.2, 0.5, 0.8, 0.98}: the largest values are n−1 and 1 to the 9–10 digits printed, never more.
- *Lemma 1:* 4·10⁵ random pairs for each of ten p ≤ 25: no violation beyond rounding (−5·10^{−16} close to a = b); with 60 digits, also for abs(b)/abs(a) up to 1−10^{−12}, the difference is positive for all tested p > 2 (for p = 2 it is an identity).
- *Lemma 2:* in double precision the maximal quotient came out as 1+4·10^{−7}. This is rounding (variances near 10^{−9}): in a second run of the same search (double precision again 1+2·10^{−7} to 1+4·10^{−7}) every maximizer, evaluated with 60 digits, gives at most 1−5·10^{−11}.

## 2. Two lemmas
Notation: q = p/2 ≥ 1, κ = 1−2/p = 1−1/q ∈ [0,1). For a ∈ H let F(a) := |a|^{q−1}a, F(0) := 0. So |F(a)| = |a|^q, and F(a) = a if p = 2.

**Lemma 1.** For p ≥ 2 and all a, b ∈ H: G_p(a,b) ≥ ¼|F(a)−F(b)|² + (κ/4)(|a|^q−|b|^q)².
*Proof.* *Reduction to real numbers.* Let α = |a|, β = |b|, s = ⟨a,b⟩ ∈ [−αβ,αβ]. If αβ > 0, the difference D of the two sides is
 D(s) = const(α,β) + ½(αβ)^{q−1}s − ((α²+β²+2s)/4)^q,
which is concave in s, because y ↦ y^q is convex on [0,∞) for q ≥ 1. So D ≥ min(D(αβ),D(−αβ)), and these are the values for the real numbers a = α, b = ±β. If αβ = 0, we are in the real case anyway. D is homogeneous of degree p, symmetric in a, b and invariant under (a,b) ↦ (−a,−b). The case a = b = 0 is trivial. So let a = 1, b = ±c, 0 ≤ c ≤ 1.
*Case b = c.* As (1+κ)/4 = ½−1/(2p),
 D = (1+c^p)/2 − ((1+c)/2)^p − (½−1/(2p))(1−c^q)² = (1+c^p)/(2p) + (1−1/p)c^q − ((1+c)/2)^p.
By continuity let c > 0, c = e^{−2τ}, τ ≥ 0. Then e^{pτ}D = 1+(cosh(pτ)−1)/p − (cosh τ)^p. This is 0 for τ = 0, and its derivative is
 sinh(pτ) − p(cosh τ)^{p−1}sinh τ = (cosh τ)^p(ψ(u)−pu), u = tanh τ ∈ [0,1), ψ(u) = ((1+u)^p−(1−u)^p)/2,
because e^{±τ}/cosh τ = 1±u. Here ψ(0) = 0, ψ′(0) = p, ψ″(u) = ½p(p−1)((1+u)^{p−2}−(1−u)^{p−2}) ≥ 0 for p ≥ 2; so ψ(u) ≥ pu and D ≥ 0.
*Case b = −c.* As (1+c^p)/2 = ¼(1+c^q)²+¼(1−c^q)² and 1−κ = 2/p,
 D = (1−c^q)²/(2p) − ((1−c)/2)^p.
Since (1−c)^q+c^q ≤ (1−c)+c = 1, we have (1−c^q)² ≥ (1−c)^p, so D ≥ (1−c)^p(1/(2p)−2^{−p}) ≥ 0, because 2^p ≥ 2p for p ≥ 2 (equality at p = 2, and (2^p−2p)′ ≥ 4 log 2−2 > 0). ∎

**Lemma 2.** If f: Ω → H has E f = 0 and p ≥ 2, then |E F(f)|² ≤ κ² Var(|f|^q).
*Proof.* For p = 2 both sides are 0. Let p > 2, let f′ be an independent copy of f, N = |f|, N′ = |f′|. Since f′ is independent of f and E f′ = 0, E N^{2q−2}⟨f,f′⟩ = ⟨E N^{2q−2}f, E f′⟩ = 0, and likewise E N′^{2q−2}⟨f,f′⟩ = 0. Hence
 |E F(f)|² = E⟨F(f),F(f′)⟩ = E N^{q−1}N′^{q−1}⟨f,f′⟩ = −½E(N^{q−1}−N′^{q−1})²⟨f,f′⟩ ≤ ½E NN′(N^{q−1}−N′^{q−1})².
As Var(N^q) = ½E(N^q−N′^q)², it is enough that (xy)^{1/2}|x^{q−1}−y^{q−1}| ≤ κ|x^q−y^q| for x, y ≥ 0. If xy = 0, the left side is 0. If x = re^{τ}, y = re^{−τ}, r > 0, τ ≥ 0, this is sinh((q−1)τ) ≤ κ sinh(qτ), which holds because sinh is convex on [0,∞), sinh 0 = 0 and (q−1)τ = κ·qτ, 0 ≤ κ ≤ 1. ∎

## 3. Proof of S3
**Theorem.** Under the hypotheses of S3, Σ_{x,y}K(x,y)G_p(f(x),f(y)) ≥ E|f|^p + κ(1−κ)Var(|f|^q) ≥ E|f|^p.
*Proof.* Let Φ: Ω → H. Apply the hypothesis to the coordinates of Φ in an orthonormal basis of the finite-dimensional span of Φ(Ω) and add up:
 (3.1) Σ_{x,y}K(x,y)·¼|Φ(x)−Φ(y)|² ≥ E|Φ|² − |EΦ|².
Lemma 1 with K ≥ 0, then (3.1) for Φ = F(f) and the hypothesis for h = |f|^q, then Lemma 2 give
 Σ K G_p(f(x),f(y)) ≥ Σ K·¼|F(f(x))−F(f(y))|² + κΣ K·¼(|f(x)|^q−|f(y)|^q)²
 ≥ E|f|^p − |E F(f)|² + κVar(|f|^q) ≥ E|f|^p + (κ−κ²)Var(|f|^q). ∎
(Only here E f = 0 is used, through Lemma 2. The sums run over ordered pairs in the hypothesis and in the claim; the convention does not matter, since the proof is linear in K.)

## 4. Proof of S4
Let x^j be x with the j-th coordinate reversed, K(x,y) := 2^{−n} if y = x^j for some j, and 0 otherwise. K is symmetric, and for real h with Fourier–Walsh coefficients ĥ(S)
 Σ_{x,y}K(x,y)(h(x)−h(y))²/4 = Σ_jE((h(x)−h(x^j))/2)² = Σ_jΣ_{S∋j}ĥ(S)² = Σ_S|S|ĥ(S)² ≥ Σ_{S≠∅}ĥ(S)² = Var(h).
So S3 applies. As E_jf(x) = (f(x)+f(x^j))/2 and x^j is uniform, ΣK G_p(f(x),f(y)) = Σ_j(‖f‖_p^p−‖E_jf‖_p^p) = n‖f‖_p^p − Σ_j‖E_jf‖_p^p. Hence
 Σ_j‖E_jf‖_p^p ≤ (n−1)‖f‖_p^p − κ(1−κ)Var(|f|^q). ∎
*Equality.* For f = vx₁, v ∈ H: E₁f = 0 and E_jf = f for j ≥ 2; so equality holds and n−1 is the best constant for every n and p.
*All extremals for p > 2 are f = vx_j.* Let f ≠ 0 give equality. Then κ(1−κ) > 0 forces |f| = const, say 1; F(f) = f and E|f|^p = E|f|². So G_p(f(x),f(x^j)) = ¼|f(x)−f(x^j)|² for all x, j, that is 1−m^p = 1−m² with m = |f(x)+f(x^j)|/2; so m ∈ {0,1} and f(x^j) = ±f(x). Equality in (3.1) gives f = Σv_jx_j, so 2v_jx_j = f(x)−f(x^j) ∈ {0,2f(x)}. If v_j ≠ 0, then f(x) = v_jx_j for all x. ∎

## 5. Proof of S5
For T ⊂ {1,…,n} let f_T := Σ_{S⊂T}f̂(S)x_S, the average of f over the coordinates outside T, and g(T) := E|f_T|^p. If T = {j: ε_j = 1}, then f(εx) = f_T(x). So φ(ρ) := E|f(εx)|^p = E g(T), where T contains each j independently with probability ρ; g(∅) = |E f|^p = 0.
Let T ≠ ∅. f_T is a function on {−1,1}^T with mean 0, and f_{T∖j} = E_jf_T for j ∈ T. By S4 on {−1,1}^T
 (5.1) Σ_{j∈T}(g(T)−g(T∖j)) ≥ |T|g(T)−(|T|−1)g(T) = g(T);
for T = ∅ this is 0 ≥ 0. φ is the diagonal of a function of ρ₁,…,ρ_n that is affine in each variable, so φ′(ρ) = Σ_jE(g(T∪j)−g(T∖j)). As {j ∈ T} is independent of T∖j,
 ρφ′(ρ) = E Σ_{j∈T}(g(T)−g(T∖j)) ≥ E g(T) = φ(ρ).
So (φ(ρ)/ρ)′ ≥ 0 on (0,1], φ(ρ) ≤ ρφ(1) = ρE|f|^p, and φ(0) = g(∅) = 0. ∎ Equality for f = vx₁ and all ρ.

## 6. Remarks
1. Symmetry of K is not needed, and finiteness of Ω only through E|f|^p < ∞ (hypothesis for all h ∈ L²). With spectral gap λ in place of 1: λE|f|^p ≤ ΣK G_p(f(x),f(y)).
2. κ² in Lemma 2 is optimal (|f| → const); the constant 1 in S3 is attained (S4, f = x₁; two points of mass ½).
3. Some lower bound on p is needed: for n = 2, f = x₁+x₂+x₁x₂ (values 3,−1,−1,−1), S4 says 2 ≤ (3^p+3)/4 and S5 for ρ → 0 says the same; both are false for p < log 5/log 3 = 1.465. The range 1.465 ≤ p < 2 was not examined; the proof uses p ≥ 2 in both lemmas.
4. *Independence.* Only the statements file was opened. Its notation line defines q and κ, which do not occur in S3–S5; this pointed to the exponent q and to the factor κ in Lemma 1. S1 and S2 were not requested.
