Curated by Paata Ivanisvili

# Blind reconstruction (level 1), statements A6: the endpoint p = 3 for balls in ℝ³ (N029, question (b))

22 December 2026. Started 08:57 PT. The time of this version is in the last line.

**Read.** `/tmp/work/RULES_BLIND2.md`; `targets/almost-centered-lambda/blind_statements_A6.md` (md5 d17806daaf8e3bb534f2afddb9cabc4a); the sheet `problems/N029-*/problem.tex` and the paper `paper/almost-centered-lower-bounds/main.tex` (both allowed). In the folder of the paper only `main.tex` was opened, and `main.pdf` for the numbering of the lemmas; I saw the names of the other files there (audits, status) but did not open them. Nothing else of the target folder was opened or listed; no hints, no git history. Level 1 throughout.

## 0. Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem (gain of order λ for all f, n = 3, p = 3) | **VALID**, complete proof from the two quoted facts | §3 |
| Consequence c′λ ≤ ε ≤ (1+λ)³ − 1 | **VALID** | §3.6 |
| Intermediate statement (additivity of fluxes) | **VALID**, complete proof; one can take C₄ = max(4, 2Λ), C₅ = 11, C₆ = 12, c₄ = η/432, κ₀ = cη with an absolute c > 0 | §2 |
| Quoted facts 1 and 2 | checked against the sheet and the paper | §4 |

No correction of the statements is necessary.

**Route.**
- *Intermediate statement.* A random walk with steps that are uniform in balls starts near z at the scale d₁, walks at this scale until it leaves B(z,7d₁), jumps to the scale d₂, and so on. Every step costs at most g at the current point. The steps near y ∈ Y_l are chosen such that 1/|x−y| stays exactly harmonic; so every y is visited with a probability ≥ s_l/(8d_l), whatever the other points are. At each visit the oscillation hypothesis gives a gain. The occupation density is ≤ C/(d·max(dist(x,Y),s)²), and so the flux hypothesis bounds the cost.
- *Theorem.* If ‖M_λf‖₃ is close to ‖f‖₃, fact 2 gives many pairs (y,s) at which f oscillates. Where g is large at the same scale, a covering argument gives a gain without λ. Otherwise fact 1 says that Φ = sA_sf(y) is paid by g at larger distances, with the weight (s/|x−y|)^β, or that the flux grows like (R/s)^β. In both cases the additivity gives Σ(Φ/|x−y|)² ≤ CF(x)² for each fixed ratio |x−y|/s ≈ 2^q, and the sum over q costs 1/β ≤ C/λ.

## 1. Conventions

C, c > 0 are absolute constants, unless dependence is indicated; they may change from line to line. |B_r| = 4πr³/3. σ_B is the uniform probability measure on the ball B. 𝔼, ℙ: expectation, probability. For f ∈ C_c(ℝ³), f ≥ 0, the functions F = M_λf and g = F − f ≥ 0 are defined at every point, and
 (1.1) A_ρf(x) ≤ f(x) + g(x) for all x ∈ ℝ³, ρ > 0,
because centred balls are admissible for every λ ≥ 0. In §2 nothing else about g is used.

For y ∈ ℝ³ the function h_y(x) = 1/|x−y| is superharmonic and harmonic off y. So A_ρh_y(x) ≤ h_y(x), with equality if ρ ≤ |x−y|.

## 2. The intermediate statement

Let the hypotheses hold with C₄ = max(4,2Λ), C₅ = 11, C₆ = 12.

### 2.1. The walk at one scale

Fix l and write d, s, Y for d_l, s_l, Y_l. Let a_y = A_sf(y), δ(x) = dist(x,Y), δ_s(x) = max(δ(x),s), Ω = B(z,7d). We have Y ⊂ B(z,d), s ≤ d/4, 2Λs ≤ d. Two different points of Y have a distance ≥ 2(2Λ+1)s ≥ 10s.

Let |w−z| ≤ d. The walk starts at a point X₀ with the uniform distribution on B(w,d). From x ∈ Ω it moves to a random point with the law 𝒦(x,·):
- (S1) if δ(x) > 2s: uniform on B(x, δ(x)/2);
- (S2) if s < δ(x) ≤ 2s: uniform on B(x, 3s);
- (S3) if δ(x) ≤ s: two independent moves, each uniform in a ball of radius Λs. So 𝒦φ(x) = A_{Λs}A_{Λs}φ(x).

T is the first j with X_j ∉ Ω. For x ∈ Ω we have δ(x) < 8d, so every step is shorter than 4d and **X_T ∈ B(z,11d)**. The mean of |X_{j+1}−z|² − |X_j−z|² given X_j is at least cs²; hence 𝔼T ≤ C(d/s)² < ∞. Let
V = Σ_{j<T}ℙ(X_j ∈ ·), a finite measure on Ω.

### 2.2. Each y ∈ Y is visited often enough

> **Lemma 2.1.** For every y ∈ Y: V ≥ (s/(216d))·σ_{B(y,s)}.

*Proof.* Let τ be the first j with |X_j−y| ≤ 2s.

*(a) If x ∈ Ω and |x−y| > 2s, then 𝒦h_y(x) = h_y(x).* In (S1) the radius is δ(x)/2 < |x−y|. In (S2) and (S3) the nearest point y′ of Y is not y; in (S2) |x−y| ≥ (4Λ+2)s − 2s ≥ 8s > 3s, and in (S3) |x−y| ≥ (4Λ+1)s > 2Λs, so h_y is harmonic in the region reached by the step.

*(b) If the walk enters B(y,2s) at a time τ ≥ 1, then s < |X_τ−y| ≤ 2s.* The step from x = X_{τ−1} was of type (S1): after (S2) or (S3) at y′ ≠ y the distance from y is at least 4Λs − 3s ≥ 5s or (4Λ+1)s − 2Λs ≥ 5s. After (S1) it is at least |x−y| − δ(x)/2 ≥ |x−y|/2 > s.

*(c)* By (a), (b), h_y(X_{j∧τ∧T}) is a martingale on {τ ≥ 1}, bounded by 1/s. At time 0: |X₀−y| ≤ 3d, and ℙ(|X₀−y| ≤ 2s) ≤ (2s/d)³ ≤ 1/8, so 𝔼[h_y(X₀); τ ≥ 1] ≥ (7/8)/(3d) = 7/(24d). At time T: |X_T−y| ≥ 6d. Therefore
7/(24d) ≤ (1/s)·ℙ(1 ≤ τ < T) + 1/(6d), so ℙ(1 ≤ τ < T) ≥ s/(8d).
On {1 ≤ τ < T} the next step is (S2), and B(X_τ,3s) ⊃ B(y,s). So the law of X_{τ+1} on this event is at least (s/(8d))·(1/27)·σ_{B(y,s)} on B(y,s) ⊂ Ω. ∎

The other points of Y do no harm: h_y is exactly harmonic for all steps near them. This is where the separation is used.

### 2.3. No point is visited too often

> **Lemma 2.2.** Σ_{0≤j≤T}ℙ(X_j ∈ ·) has a density v with v(x) ≤ C/(d·δ_s(x)²) on B(z,11d). Moreover V(B(y,s)) ≤ Cs/d for y ∈ Y.

*Proof.* In all three cases the radius of the (first) move from x is at least δ_s(x)/2.

*(a) Let x₀ ∈ Ω, r = δ_s(x₀)/4, A = B(x₀,r). Then V(A) ≤ Cr/d.* Let N(x) = ∫_A|x−ξ|^{−1}dξ. N is superharmonic, so N − 𝒦N ≥ 0. Let x ∈ A ∩ Ω. As δ_s is 1-Lipschitz, the radius ρ of the first move is at least (3/8)δ_s(x₀) = 3r/2. The function A_ρN(x) decreases in ρ, so N(x) − 𝒦N(x) ≥ N(x) − A_{3r/2}N(x). For |x−ξ| ≤ 3r/4
h_ξ(x) − A_{3r/2}h_ξ(x) = 1/|x−ξ| − (3ϱ² − |x−ξ|²)/(2ϱ³) ≥ 2/ϱ − 3/(2ϱ) = 1/(2ϱ), ϱ = 3r/2,
and for the other ξ the difference is ≥ 0. As |A ∩ B(x,3r/4)| ≥ cr³, we get N − 𝒦N ≥ cr² on A ∩ Ω. Hence
cr²V(A) ≤ ∫(N − 𝒦N)dV = 𝔼N(X₀) − 𝔼N(X_T) ≤ |A|·sup_ξ𝔼|X₀−ξ|^{−1} ≤ |A|·3/(2d).

*(b) The density.* v(x) = |B_d|^{−1}1_{B(w,d)}(x) + ∫𝒦(x′,x)dV(x′). In the first term δ_s(x) ≤ 3d, so it is ≤ C/(dδ_s(x)²).
- (S1): |x−x′| < δ(x′)/2 and δ(x′) > 2s give (2/3)δ_s(x) ≤ δ(x′) ≤ 2δ_s(x) and |x−x′| ≤ δ_s(x). The set of these x′ is covered by at most C balls as in (a), of radii comparable to δ_s(x). So its V-measure is ≤ Cδ_s(x)/d, and 𝒦(x′,x) ≤ Cδ_s(x)^{−3}.
- (S2): |x−x′| < 3s, δ_s(x) ≤ 5s, 𝒦 ≤ Cs^{−3}, and the V-measure is ≤ Cs/d by (a).
- (S3): x′ ∈ B(y,s) with |x−y| < (2Λ+1)s; by the separation there is at most one such y. 𝒦(x′,x) ≤ |B_{Λs}|^{−1}, V(B(y,s)) ≤ Cs/d by (a), and δ_s(x) ≤ (2Λ+1)s. So the contribution is ≤ C(s/d)(Λs)^{−3} ≤ C/(dδ_s(x)²). ∎

### 2.4. The balance

For x ∈ Ω with δ(x) > s, (1.1) gives f − 𝒦f ≥ −g at x. For δ(x) ≤ s,
f − A_{Λs}A_{Λs}f = (f − A_{Λs}f) + A_{Λs}(f − A_{Λs}f) ≥ −g − A_{Λs}g.
On B(y,s) write V = (s/(216d))σ_{B(y,s)} + V′ with V′ ≥ 0 (Lemma 2.1), and use the oscillation hypothesis for the first part:
∫_{B(y,s)}(f − 𝒦f)dV ≥ (s/(216d))·(A_sf(y) − A_sA_{Λs}A_{Λs}f(y)) − ∫_{B(y,s)}(g + A_{Λs}g)dV ≥ (η/216)(s/d)a_y − ∫_{B(y,s)}(g + A_{Λs}g)dV.
Since 𝔼f(X₀) = 𝔼f(X_T) + ∫(f − 𝒦f)dV,
 (2.1) 𝔼f(X₀) ≥ 𝔼f(X_T) + (η/216)Σ_{y∈Y}(s/d)a_y − ∫_Ωg dV − Σ_{y∈Y}∫_{B(y,s)}A_{Λs}g dV.
The last sum is ∫g v′dx with v′(x) ≤ (Cs/d)|B_{Λs}|^{−1} for δ(x) < (Λ+1)s and v′(x) = 0 otherwise; so v′ ≤ C/(dδ_s²). We also add 𝔼g(X_T) to the losses, for later use. By Lemma 2.2 and δ_s(x)^{−2} ≤ Σ_{y∈Y}max(|x−y|,s)^{−2}, and as |x−y| < 12d for x ∈ B(z,11d), the flux hypothesis gives
 (2.2) ∫_Ωg dV + Σ_y∫_{B(y,s)}A_{Λs}g dV + 𝔼g(X_T) ≤ (C/d)Σ_{y∈Y}∫_{|x−y|<12d}g(x)max(|x−y|,s)^{−2}dx ≤ C₀κ₀Σ_{y∈Y}(s/d)a_y.

**All scales.** Start at the scale l = 1 with w = z. When the walk of the scale l < M leaves B(z,7d_l) at the point w = X_T, we have |w−z| ≤ 11d_l ≤ d_{l+1}, and (1.1) with the radius d_{l+1} gives f(w) ≥ A_{d_{l+1}}f(w) − g(w). The first term on the right is 𝔼f(X₀) for the walk of the scale l+1 that starts from w. All constants above are independent of w. So (2.1), (2.2) for l = 1,…,M and f ≥ 0 give
F(z) ≥ A_{d₁}f(z) ≥ Σ_{l=1}^M(η/216 − C₀κ₀)Σ_{y∈Y_l}(s_l/d_l)A_{s_l}f(y).
With κ₀ = η/(432C₀) this is the claim, with c₄ = η/432. ∎

*Remark.* Between the scales d_l and d_{l+1} nothing is known about g near z. This is no problem: the walk crosses this region in one jump, which costs only g(X_T).

## 3. The Theorem

### 3.0. Reductions

- M_λ is sublinear and bounded on L³(ℝ³), so both sides are continuous in f ∈ L³. We may assume 0 ≤ f ∈ C_c(ℝ³), f ≠ 0.
- λ = 0 is trivial. Let λ₀ ≤ 1 be the number in fact 1. As M_λ increases with λ, it suffices to treat 0 < λ ≤ λ₀ (for λ > λ₀ use 1 + cλ₀ ≥ 1 + cλ₀λ).
- F³ − f³ = g(F² + Ff + f²) ≥ gF². With **𝒢 = ∫gF²dx** it suffices to show
 (3.1) ‖f‖₃³ ≤ (C/λ)𝒢.
- If ‖F‖₃³ ≥ (5/4)‖f‖₃³, the Theorem holds. So let ‖F‖₃³ < (5/4)‖f‖₃³.

Let u_τ = e^{τΔ/2}f, a convolution with p_τ(x) = (2πτ)^{−3/2}e^{−|x|²/(2τ)}.

### 3.1. Heavy cells

By fact 2 and ‖M₀f‖₃ ≤ ‖F‖₃ ≤ (5/4)^{1/3}‖f‖₃ there is c₅ ∈ (0,½) with ∫₀^∞∫(√τ|∇u_τ|)³dx dτ/τ ≥ c₅‖f‖₃³. Let η₀ = (3/2)c₅ and
ℋ = {(x,τ) : √τ|∇u_τ(x)| ≥ η₀u_τ(x)}.
From (d/dτ)∫u_τ³ = −3∫u_τ|∇u_τ|² we get ∫₀^∞∫u_τ|∇u_τ|²dx dτ = ⅓‖f‖₃³. So the complement of ℋ contributes at most η₀·⅓‖f‖₃³ = ½c₅‖f‖₃³, and
 (3.2) ∫∫_ℋ(√τ|∇u_τ|)³dx dτ/τ ≥ ½c₅‖f‖₃³.

*Cells.* For j ∈ ℤ and m ∈ ℤ³ let Q′ = 2^j(m+[0,1)³), Q = Q′×[4^j,4^{j+1}), t_Q = 2^j. Let G_Q be the supremum of √τ|∇u_τ(x)| over Q ∩ ℋ (0 if this set is empty). By (3.2)
 (3.3) Σ_Qt_Q³G_Q³ ≥ c‖f‖₃³.
If G_Q > 0, choose (x_Q,τ_Q) ∈ Q ∩ ℋ and let
U_Q = ∫f(ξ)t_Q^{−3}(1+|x_Q−ξ|/t_Q)^{−4}dξ.
For (x,τ) ∈ Q we have √τ|∇p_τ(x−ξ)| ≤ Ct_Q^{−3}(1+|x_Q−ξ|/t_Q)^{−4}. Hence
 (3.4) G_Q ≤ CU_Q, and U_Q ≤ C(k)F(x) for |x−x_Q| ≤ k·t_Q, k ≥ 1.
(For the second claim: U_Q ≤ CΣ_{i≥0}2^{−i}A_{2^it_Q}f(x_Q), and B(x_Q,2^it_Q) ⊂ B(x,(2^i+k)t_Q).)

### 3.2. A heavy cell has a large g or an oscillation in the sense of the intermediate statement

> **Lemma 3.1.** There are absolute constants k₁ ≥ 2, η ∈ (0,1), κ₁ > 0, k₂ ≥ k₁ such that the following holds for every heavy cell Q (G_Q > 0), with t = t_Q. If ∫_{B(x_Q,k₂t)}g ≤ κ₁t³U_Q, then there is y ∈ B(x_Q,k₁t) with
> A_tf(y) − A_tA_{2t}A_{2t}f(y) ≥ ηA_tf(y) and A_tf(y) ≥ ηU_Q.

*Proof.* By translation, dilation and multiplication by a constant let x_Q = 0, t = 1, U_Q = 1; τ_Q ∈ [1,4). Let k₁ be a constant that depends only on η₀ and is chosen at the end. Suppose that there are no such η, κ₁, k₂. Then there are 0 ≤ f_i ∈ C_c(ℝ³), g_i ≥ 0, τ_i ∈ [1,4) with (1.1), ∫f_i(ξ)(1+|ξ|)^{−4}dξ = 1, ∫_{B(0,i)}g_i ≤ 1/i, √τ_i|∇P_{τ_i}f_i(0)| ≥ η₀P_{τ_i}f_i(0) (P_τ = e^{τΔ/2}), and such that for every y ∈ B(0,k₁) one of the two inequalities of the lemma fails for η = 1/i.

*(a) Bounds.* For |x| ≤ 1 and ρ ≥ 1, (1.1) gives A_ρf_i(0) ≤ 8A_{ρ+1}f_i(x) ≤ 8(f_i(x)+g_i(x)). The mean over B(0,1) gives A_ρf_i(0) ≤ 8A₁f_i(0) + C/i. Since 1 ≤ CΣ_{q≥0}2^{−q}A_{2^q}f_i(0), it follows that A₁f_i(0) ≥ c for large i; and A₁f_i(0) ≤ C. So ∫_{B(0,ρ)}f_i ≤ Cρ³ for ρ ≥ 1. In the same way f_i(x)+g_i(x) ≥ A_{k₁+2}f_i(x) ≥ (k₁+2)^{−3}A₁f_i(0) for |x| ≤ k₁+1, so A₁f_i(y) ≥ c(k₁) for all y ∈ B(0,k₁) and large i. Hence the second inequality of the lemma holds, and it is the first one that fails:
 (3.5) A₁f_i(y) − A₁A₂A₂f_i(y) < (1/i)A₁f_i(y) for all y ∈ B(0,k₁) and large i.

*(b) The limit.* For a subsequence τ_i → τ ∈ [1,4] and f_idx → μ vaguely, μ(B(0,ρ)) ≤ Cρ³. For 0 ≤ φ ∈ C_c(ℝ³) we have ∫φA_ρf_i = ∫f_iA_ρφ, so (1.1) gives in the limit ∫A_ρφdμ ≤ ∫φdμ for all ρ > 0. With φ ∈ C_c^∞ and ρ → 0: ∫Δφdμ ≤ 0. So μ = u dx with a superharmonic function u ≥ 0. By the bound for μ(B(0,ρ)) no mass is lost at infinity: ∫u(ξ)(1+|ξ|)^{−4}dξ = 1, so u ≢ 0 and u > 0, and
 (3.6) √τ|∇P_τu(0)| ≥ η₀P_τu(0).
Since μ has a density, (3.5) gives v(y) ≤ A₂A₂v(y) for |y| < k₁, with v = A₁u. The function v is continuous and superharmonic, so A₂A₂v ≤ A₂v ≤ v, and v(y) = A₂v(y) for |y| < k₁. So the means of v over all spheres |x−y| = r < 2 are v(y), and by the minimum principle (compare v with its Poisson integral) v is harmonic in B(y,2). Hence −Δv = A₁(−Δu) = 0 in B(0,k₁+2). As −Δu is a nonnegative measure, it vanishes on B(0,k₁+2), and u is harmonic there.

*(c) Contradiction.* By the gradient estimate and Harnack's inequality for positive harmonic functions |u(ξ)−u(0)| ≤ C(|ξ|/k₁)u(0) for |ξ| ≤ k₁/2. Moreover ∫_{B(0,ρ)}u ≤ |B_ρ|u(0) for all ρ. So
√τ|∇P_τu(0)| = √τ|∫∇p_τ(ξ)(u(ξ)−u(0))dξ| ≤ (C/k₁)u(0), P_τu(0) ≥ c·A₁u(0) = c·u(0).
(The part |ξ| > k₁/2 is ≤ Ce^{−ck₁²}u(0).) If k₁ is large, depending on η₀, this contradicts (3.6). ∎

From now on η is this number, and C₄ = 4, C₅ = 11, C₆ = 12, c₄, κ₀ are the constants of the intermediate statement for Λ = 2 and this η. They are absolute constants. We fix further absolute constants in this order: κ ∈ (0,κ₀] small; k₃ = 4C₄C₆; k₄ = e²k₃; κ₂ = min(κ₁,ηκ) and k₅ = max(k₂,k₁+k₄). The conditions on κ are (3.8) and (3.13).

Let 𝒬₀ be the set of the cells with G_Q > 0 and ∫_{B(x_Q,k₅t_Q)}g > κ₂t_Q³U_Q, and 𝒬₁ the set of the other cells with G_Q > 0.

### 3.3. Cells with a large g

> **Lemma 3.2.** Σ_{Q∈𝒬₀}t_Q³G_Q³ ≤ C𝒢^{1/3}‖f‖₃².

*Proof.* Let G*(x) = sup{G_Q : Q ∈ 𝒬₀, x ∈ Q′}. By (3.4) G* ≤ CF ∈ L³.

*(a) ‖G*‖₃³ ≤ C𝒢.* Let i ∈ ℤ. The set {G* > 2^i} is the union of the cubes Q′, Q ∈ 𝒬₀, G_Q > 2^i. By (3.4) F ≥ c2^i on B(x_Q,k₅t_Q); as F ∈ L³, these radii are bounded. By Vitali's lemma there are disjoint balls B_r = B(x_{Q_r},k₅t_{Q_r}) among them with
|{G* > 2^i}| ≤ CΣ_rt_{Q_r}³ ≤ CΣ_r(κ₂U_{Q_r})^{−1}∫_{B_r}g ≤ C2^{−i}∫_{{F≥c2^i}}g dx.
Multiply by 2^{3i} and sum over i: Σ_i2^{2i}1_{{2^i≤F(x)/c}} ≤ CF(x)².

*(b) For 0 ≤ φ ∈ L³: ∫Σ_QG_Q²1_{Q′}φdx ≤ C‖f‖₃²‖φ‖₃.* Let (x′,τ) ∈ Q, t = t_Q, and t²/4 ≤ σ ≤ t²/2. As ∇u_τ = P_{τ−σ}∇u_σ and t²/2 ≤ τ−σ ≤ 4t², for all x ∈ Q′
τ|∇u_τ(x′)|² ≤ Ct²P_{τ−σ}|∇u_σ|²(x′) ≤ Ct²∫t^{−3}(1+|x−ξ|/t)^{−4}|∇u_σ(ξ)|²dξ.
Take the mean over σ, the supremum over Q ∩ ℋ, multiply by φ(x), integrate over x ∈ Q′ and sum over the cubes of side 2^j. The kernel is dominated by the Hardy–Littlewood maximal function 𝑀, so for every j the result is ≤ C∫_{4^{j−1}}^{4^j/2}∫|∇u_σ|²𝑀φdξdσ. These σ-intervals are disjoint. So the sum over j is ≤ C∫(∫₀^∞|∇u_σ|²dσ)𝑀φdξ ≤ C‖(∫₀^∞|∇u_σ|²dσ)^{1/2}‖₃²‖𝑀φ‖₃ ≤ C‖f‖₃²‖φ‖₃. (The last step is the Littlewood–Paley inequality in L³, Lemma 2.4(iii) of the paper.)

*(c)* Σ_{𝒬₀}t_Q³G_Q³ = ∫Σ_{𝒬₀}G_Q³1_{Q′} ≤ ∫G*Σ_QG_Q²1_{Q′} ≤ C‖f‖₃²‖G*‖₃ ≤ C‖f‖₃²𝒢^{1/3}. ∎

### 3.4. Cells with a small g

> **Lemma 3.3.** Σ_{Q∈𝒬₁}t_Q³G_Q³ ≤ (C/λ)𝒢.

*Notation.* For π = Q ∈ 𝒬₁ let s_π = t_Q, let y_π ∈ B(x_Q,k₁t_Q) be the point of Lemma 3.1, a_π = A_{s_π}f(y_π), Φ_π = s_πa_π, and
I_π(D) = ∫_{|x−y_π|<D}g(x)max(|x−y_π|,s_π)^{−2}dx, D_π = sup{D : I_π(D) ≤ κΦ_π} ∈ (0,∞], R_π = D_π/k₃.
By (3.4) and Lemma 3.1 t_QG_Q ≤ CΦ_π, so we have to bound ΣΦ_π³. Moreover I_π(k₄s_π) ≤ s_π^{−2}∫_{B(x_Q,k₅s_π)}g ≤ κ₂s_πU_Q ≤ (κ₂/η)Φ_π ≤ κΦ_π. Hence
 (3.7) D_π ≥ k₄s_π, R_π ≥ e²s_π, and I_π(D_π) = κΦ_π if D_π < ∞.

*Splitting.* For fixed s, at most C elements π with s_π = s have y_π in a given ball of radius 10s, because the cubes Q′ of side s are disjoint and |x_Q−y_π| < k₁s. So 𝒬₁ is the union of at most C families with the following property: |y_π−y_π′| ≥ 10s = 2(2Λ+1)s for different π, π′ with s_π = s_π′ = s, and different values of s_π have a quotient ≥ C₅ or ≤ 1/C₅. Let 𝒫 be a finite subset of one of these families. It suffices to prove Σ_{π∈𝒫}Φ_π³ ≤ (C/λ)𝒢 with C independent of 𝒫.

*The flux at the scale s_π.* If s_π < |x−y_π| < es_π, then f(x)+g(x) ≥ A_{4s_π}f(x) ≥ a_π/64. We integrate over this shell and use ∫_{|x−y_π|<es_π}g ≤ e²s_π²I_π(es_π) ≤ e²κs_π³a_π. For the function b of fact 1 this gives
 (3.8) b(y_π,es_π) ≥ (c − Cκ)Φ_π ≥ c₆Φ_π, if κ is small.
By fact 1 with r = s_π, for e²s_π ≤ R < ∞, and with the constant C₁ of fact 1:
 (3.9) c₆Φ_π ≤ C₁(s_π/R)^βb(y_π,R) + C₁∫_{s_π<|x−y_π|<R}g(x)|x−y_π|^{−2}(s_π/|x−y_π|)^βdx.

*Case A:* C₁∫_{s_π<|x−y_π|<R_π}g|x−y_π|^{−2}(s_π/|x−y_π|)^βdx ≥ ½c₆Φ_π. *Case B:* all other π ∈ 𝒫. Then (3.9) gives
 (3.10) b(y_π,R) ≥ c(R/s_π)^βΦ_π for all finite R ∈ [e²s_π,R_π].
By Hölder's inequality b(y_π,R) → 0 as R → ∞. So D_π < ∞ in Case B. By (3.7) we have in Case B
- *Case B1:* I_π(R_π) ≥ ½κΦ_π, or *Case B2:* I_π(D_π) − I_π(R_π) ≥ ½κΦ_π.

*Additivity at the points x with |x−y_π| < R_π.* For q ≥ 1 let 𝒫_q(x) be the set of all π ∈ 𝒫 with 2^{q−1}s_π < |x−y_π| ≤ 2^qs_π and |x−y_π| < R_π; let 𝒫₀(x) be the set of all π ∈ 𝒫 with |x−y_π| ≤ s_π. Then
 (3.11) Σ_{π∈𝒫_q(x)}Φ_π/(2^qs_π) ≤ CF(x) for all x ∈ ℝ³, q ≥ 0.
*Proof.* Apply the intermediate statement with z = x. The s_l are the values of s_π, π ∈ 𝒫_q(x), d_l = C₄2^{q+1}s_l, and Y_l is the set of the y_π, π ∈ 𝒫_q(x), s_π = s_l. The conditions on s_l, d_l, on the distances and on the oscillation hold. The flux condition holds because C₆d_l ≤ D_π: for q ≥ 1, C₆d_l = 4C₄C₆2^{q−1}s_π < k₃R_π = D_π, and for q = 0, C₆d_l = 2C₄C₆s_π ≤ k₄s_π. So F(x) ≥ c₄ΣΦ_π/(C₄2^{q+1}s_π). ∎

*Case A.* We multiply the inequality of Case A by Φ_π² and sum:
Σ_{π in Case A}Φ_π³ ≤ C∫g(x)Σ_{q≥1}2^{−(q−1)β}Σ_{π∈𝒫_q(x)}(Φ_π/|x−y_π|)²dx ≤ CΣ_{q≥1}2^{−(q−1)β}∫gF²dx ≤ (C/β)𝒢 ≤ (C/λ)𝒢,
because by (3.11) the sum of the squares is at most the square of the sum, C F(x)².

*Case B1.* Now Φ_π³ ≤ CΦ_π²I_π(R_π), so the sum over these π is ≤ C∫g(x)Σ_{q≥0}Σ_π(Φ_π/(2^qs_π))²dx, where π runs over the elements of 𝒫_q(x) in Case B1. Let q ≥ 4 and R = |x−y_π|; then e²s_π ≤ R < R_π. By (3.10) and since b(y_π,R) ≤ CR^{−2}∫_{B(y_π,R)}f ≤ CR·A_{2R}f(x) ≤ CR·F(x),
F(x) ≥ c2^{qβ}Φ_π/(2^qs_π).
With (3.11) the inner sum is ≤ C2^{−qβ}F(x)·F(x). For q ≤ 3 it is ≤ CF(x)². The sum over q is ≤ (C/β)F(x)², and so the total is ≤ (C/λ)𝒢.

*Case B2.* Here g may be concentrated on the shell R_π ≤ |x−y_π| < D_π, where additivity is not available. Let
α_π = Φ_π/D_π, 𝒜_π = A_{5D_π}f(y_π), and let q ≥ 0 be the integer with 2^qs_π ≤ D_π < 2^{q+1}s_π.
(i) ∫_{B(y_π,D_π)}g ≥ R_π²·½κΦ_π = cα_πD_π³.
(ii) By (3.10) with R = R_π, c2^{qβ}Φ_π ≤ b(y_π,R_π) ≤ CR_π^{−2}∫_{B(y_π,R_π)}f ≤ CD_π𝒜_π. So α_π ≤ C₇2^{−qβ}𝒜_π.
(iii) F(x) ≥ A_{6D_π}f(x) ≥ ½𝒜_π for |x−y_π| < D_π.
Let i be the largest integer with α_π ≤ C₇2^{−i}𝒜_π, so i > qβ − 1; and let 2^m ≤ 𝒜_π < 2^{m+1}. We fix q, i, m; let 𝒫′ be the set of all π ∈ 𝒫 in Case B2 with these q, i, m. Choose π₁ ∈ 𝒫′ with the largest D_π, remove all π whose ball B(y_π,D_π) meets B(y_{π₁},D_{π₁}), and continue with the rest. This gives disjoint balls B(y_{π_r},D_{π_r}) and a partition of 𝒫′ into sets 𝒫′_r such that B(y_π,D_π) ⊂ B(y_{π_r},3D_{π_r}) for π ∈ 𝒫′_r.

*Packing:*
 (3.12) Σ_{π∈𝒫′_r}α_πD_π³ ≤ C∫_{B(y_{π_r},3D_{π_r})}f.
*Proof.* Let B_π = B(y_π,2^qs_π/C₆) and x ∈ ℝ³. Apply the intermediate statement with z = x to all π ∈ 𝒫′_r with x ∈ B_π, where d_l = 2^qs_l/C₆. We have s_l ≤ d_l/C₄, because 2^{q+1} > D_π/s_π ≥ k₄ ≥ 2C₄C₆, and C₆d_l = 2^qs_π ≤ D_π. Hence Σ_{π∈𝒫′_r}α_π1_{B_π}(x) ≤ CF(x) = C(f(x)+g(x)). We integrate over ∪B_π. As |B_π| ≥ cD_π³ and ∫_{B_π}g ≤ D_π²I_π(D_π) = κα_πD_π³,
 (3.13) cΣα_πD_π³ ≤ C∫_{∪B_π}f + CΣ_π∫_{B_π}g ≤ C∫_{∪B_π}f + CκΣα_πD_π³.
The constants c, C here do not depend on κ. If κ is small, the last term can be absorbed. ∎

Since B(y_{π_r},3D_{π_r}) ⊂ B(y_{π_r},5D_{π_r}), the right side of (3.12) is ≤ C𝒜_{π_r}D_{π_r}³ ≤ C2^mD_{π_r}³. So
Σ_{π∈𝒫′}Φ_π³ = Σα_π³D_π³ ≤ C(2^{−i}2^m)²Σ_rΣ_{π∈𝒫′_r}α_πD_π³ ≤ C2^{−2i}2^{2m}Σ_r2^mD_{π_r}³.
By (i), α_{π_r} ≥ c2^{−i}2^m, (iii) and since the balls B(y_{π_r},D_{π_r}) are disjoint,
Σ_r2^mD_{π_r}³ ≤ C2^iΣ_r∫_{B(y_{π_r},D_{π_r})}g ≤ C2^i∫_{{F≥2^{m−1}}}g dx.
Together Σ_{π∈𝒫′}Φ_π³ ≤ C2^{−i}2^{2m}∫_{{F≥2^{m−1}}}g dx. The sum over m ∈ ℤ is ≤ C2^{−i}∫gF² = C2^{−i}𝒢, the sum over i > qβ−1 is ≤ C2^{−qβ}𝒢, and the sum over q ≥ 0 is ≤ (C/β)𝒢 ≤ (C/λ)𝒢. ∎

### 3.5. Conclusion

By (3.3) and Lemmas 3.2, 3.3, ‖f‖₃³ ≤ C𝒢^{1/3}‖f‖₃² + (C/λ)𝒢. If the first term on the right is the larger one, then 𝒢 ≥ c‖f‖₃³; otherwise 𝒢 ≥ cλ‖f‖₃³. In both cases (3.1) holds. ∎

### 3.6. The best constant

(1+ε)³ ≥ 1+cλ gives ε ≥ c′λ. For the upper bound: M_λf ≤ (1+λ)³M₀f, because B(w,r) ⊂ B(x,(1+λ)r) for |x−w| ≤ λr; and inf‖M₀f‖₃/‖f‖₃ = 1, by the functions min(1,1/|x|)1_{|x|<R}, R → ∞ (Section 7.3 of the paper). So ε ≤ (1+λ)³ − 1.

## 4. The two quoted facts

I used facts 1 and 2 as stated. Both follow from the allowed files; I checked the arguments for n = p = 3.

**Fact 1** is Step 1 in item (xv) of the sheet, with the origin replaced by x. The points checked:
- The ball B((1−λ/4)y, |y|/4) is admissible for y. With h(ℓ), k(ℓ) = e^ℓ times the means of f, g over |y| = e^ℓ and u = log|(1−λ/4)θ + U/4|, |u| < 1, one gets h(ℓ)+k(ℓ) ≥ 𝔼[e^{−u}h(ℓ+u)].
- z(a) = 𝔼e^{(a−1)u} is convex, z(1) = 1, z(0) = (1−λ/4)^{−1} because 1/|x| is harmonic off 0, and z(½) ≤ 1−c for small λ. So z(β) = 1 has a root β ∈ (0,½), and convexity gives cλ ≤ β ≤ Cλ.
- The test function ψ = e^{−βt} − e^{−t/2} on 0 < t < T = log(R/r), ψ = 0 elsewhere: 𝖫ψ ≤ −ce^{−t/2} on (0,T−1), 𝖫ψ ≤ C(r/R)^β on [T−1,T), 𝖫ψ ≤ 0 elsewhere. As T ≥ 2, the interval (0,1), which carries b(er), lies in (0,T−1).
- For n = 3, b(x,e^ℓ) = ∫_{ℓ−1}^ℓh, with the factor 1/(4π) of the statement.

**Fact 2** follows from the proof of Proposition 4.1 of the paper. For the martingale m_s = u_{T−s}(X_s) and its maximal function m*, Step 1 there gives
𝔼∫m_T(m*)² − ‖u_T‖₃³ = ⅔(‖m*‖₃³ − ‖u_T‖₃³).
As m* ≥ m_T, this implies ‖m*‖₃³ ≥ (3/2)‖f‖₃³ − ½‖u_T‖₃³. Steps 2–4 bound m* from above by M₀f(X_T) plus terms whose L³ norms are ≤ C·(∫∫(√τ|∇u_τ|)³dx dτ/τ)^{1/3}. Let T → ∞.

**Other tools.** The Littlewood–Paley inequality ‖(∫₀^∞|∇u_σ|²dσ)^{1/2}‖₃ ≤ C‖f‖₃ (Lemma 2.4(iii) of the paper; classical), the maximal theorem in L³, Vitali's covering lemma, and standard facts on superharmonic functions: a positive Borel measure μ with Δμ ≤ 0 has a superharmonic density; minimum principle; Harnack's inequality and gradient estimate for positive harmonic functions.

## 5. Tests and remarks

1. *Where λ enters.* Only through β in fact 1. The number of relevant scales q is about 1/β. For λ = 0 the method gives no gain, as it must be, since inf‖M₀f‖₃/‖f‖₃ = 1.
2. *The extremal example.* f = min(1,1/|x|)1_{|x|<R} with log R of the order 1/λ. There are heavy cells near 0 at every scale s = 2^j ∈ [1,R], each with Φ_π ≈ 1, and ΣΦ_π³ ≈ log R ≈ ‖f‖₃³. Here g ≈ λf for 1 < |x| < R, so ∫g|x|^{−2}(s/|x|)^βdx ≈ λ/β ≈ 1: this is Case A. For |x| = ρ and every q there is one π ∈ 𝒫_q(x), of the scale 2^{−q}ρ, so (3.11) and the sum over q are sharp up to constants.
3. *Dense sets Y.* If Y is a maximal 10s-separated subset of B(z,d) and a_y = a, the intermediate statement gives F(z) ≥ c(d/s)²a. This is right: a charge of density a/s² in B(z,d) has a potential of the order d²a/s².
4. *Intermediate statement, trivial cases.* It is not empty: let λ = 0 and f = 1/max(|x−y|,s), cut off continuously far away. The untruncated function is superharmonic, so g = 0 near y, and the oscillation condition holds with an absolute η. The oscillation condition cannot be dropped: for f = a on a huge ball g = 0 inside, but with s_l = d_l/C₄ the sum over l is Ma/C₄ or more, while F(z) = a.
5. *The separation* 2(2Λ+1)s is used in Lemma 2.1 (the special steps at y′ keep h_y exactly harmonic) and in Lemma 2.2 (S3). *The ratio* C₅ is used only for the jump from one scale to the next.
6. *Not used:* the parameter λ > 0 in §2 (only centred averages occur there), and any information on g beyond the distance C₆d_l from Y_l.
7. *Other dimensions (not claimed, not checked in detail).* §2 should work for all n ≥ 3 with s^{n−2}A_sf and (s/d)^{n−2}. In §3 the exponent of F is p₀ − 1 = 2/(n−2). The step "a sum of powers is at most the power of the sum" needs an exponent ≥ 1, so n ≤ 4, and §3.1 uses p > 2. So the proof as it stands is restricted to n = 3.

## 6. Numerical checks

`code_blind_A6/checks_A6.py`, output `checks_A6.txt`. Evidence only; no proof depends on it.

- *The walk of §2* (d = 1, |w| = 1, Λ = 2; one point y with s = 0.1, 0.02, 0.005, and random separated sets of 29, 188 and 600 points with s = 0.05, 0.025, 0.015). The hitting probability is at least 0.59·s/d for every y (Lemma 2.1 claims s/(8d)). The expected number of visits of B(y,s) is between 0.04·s/d and 0.4·s/d (lower bound of the lemma: s/(216d)). The occupation density times dδ_s², averaged over dyadic ranges of δ_s, is at most 0.48 for one point and at most 1.05, 1.15, 1.42 for the three sets; Lemma 2.2 gives an absolute bound, which is much larger. All exit points satisfy |X_T| < 11d.
- *Fact 1.* For λ = 0.01, 0.005, 0.001 the root is β = 39.4λ to 39.5λ. With the ball used in the sheet λ₀ is about 0.01: for λ ≥ 0.02 one has z(½) > 1.
- *Radial functions* f = min(1,|x|^{−α})1_{|x|<R}, α = 1−eλ, large R, with e from 0.5 up to 19, 36, 40 for λ = 0.05, 0.025, 0.0125. The smallest value of (‖M_λf‖₃³/‖f‖₃³ − 1)/λ is 0.79, 1.12, 1.27. For the two smaller λ it is attained inside the range of e; for λ = 0.05 the values are between 0.79 and 0.84 for all e ≥ 12. The family interpolates between the example for the order λ (α = 1) and powers of superharmonic functions, and in it the gain does not fall below the order λ.
- *Not tested:* Lemma 3.1, the covering arguments of §3.3 and §3.4, and functions f that are not radial.

## 7. Literature

Search on 22 December 2026, 09:34–09:36 PT, after the proofs were on file (09:27 PT): 13 queries to the arXiv interface; the last four papers below were read only in part (introductions and a keyword search). No result came from a copy of this repository. The search was short.

- P. Ivanisvili, B. Jaye, F. Nazarov (arXiv:1602.05895; known to me from the sheet, not opened): the inequality with a constant that is not quantitative in λ; the question on the dependence comes from there.
- S. Zbarsky (arXiv:1908.08487): for balls and d ≥ 3 the centred operator has fixed points in L^p if and only if p > d/(d−2). Nothing on almost centred operators at p = d/(d−2) in quantitative form.
- W.-Y. Pan, X.-H. Dong (arXiv:2210.00526), W.-Y. Pan (arXiv:2211.15147): uncentred operators, no parameter λ → 0.
- V. Ciccone, M. Hormozi, J. Madrid, J. Niksiński, B. Wróbel, *On L^p norms of maximal operators* (arXiv:2610.10247): upper norms, not lower bounds for ‖M_λf‖_p/‖f‖_p.

**Verdict.** I found no paper that contains the Theorem or the intermediate statement. The tools are standard: potential theory of the ball walk, a heat-semigroup square function, covering lemmas. The combination seems to be new.

*Final version: 09:55 PT, 22 December 2026. The proofs in §2 and §3 were on file at 09:27 PT. After that §4–§7 and the route were added; in §3 only two references to the paper and the first sentences of "Splitting" were changed.*
