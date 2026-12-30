Curated by Paata Ivanisvili

# N162: Lebesgue constants of Leja sequences in the plane – blind reconstruction A

Started: Tuesday 29 December 2026, 3:40 PM PT. Read: only `CHECK_BRIEF.md` and `blind_statements_A.md`.

## Status table

| Claim | Status | Level |
|---|---|---|
| Theorem 4 | PROVED, with l⁴ in place of l⁸ (stronger) – Part I | 1 |
| Corollary 5 | PROVED, with log⁴n in place of log⁸n (stronger) – Part I | 1 |
| Theorem 1 | PROVED – Part II | 1 |
| Theorem 1′ | PROVED – Part IV | 1 |
| Corollary 2 | PROVED – II.11 (from Theorem 1) | 1 |
| Theorem 3 | PROVED – Part III (III.0–III.6) | 1 |
| Theorem 6 | PROVED – Part III (uniformly perfect F: III.5–III.6; general F with g ≤ A dist^b: III.7) | 1 |

No help was used (no "level 2 request"). Parts I and II are written out completely; Parts III and IV list all changes to Part II and prove every new fact.

## Main ideas
1. *Descent.* Compare log|w_m(y)| with ∫log|w_m|dμ_m, μ_m a probability measure on points where |w_m| is large; go down in m. Mass may always be moved to the current node x_m (cost log(1/τ)). The cost of a node x is ∫log|t−x|dμ − log|y−x|; if μ is the hitting distribution of Brownian motion from y, this is a Green function.
2. *No holes.* If T bounds log(‖w_N‖/|w_N|), then s consecutive nodes with discs E satisfy s·g_E(y,∞) ≤ 2T+O(1) near K.
3. *Part I.* For blocks of nodes the first moment (a potential that decreases) and the second moment of the number of "records" of Brownian motion give block cost ≤ C(√(λT log n)+λ log n), λ ≈ log(1/d).
4. *Part II.* T ≤ C log n by bootstrapping (T ≤ T/2+C log n): one or two reference points near y on the side of y or on the two sides of a corner (unfolding the corner to a line makes the costs ≤ 0 for all nodes on these sides; all other costs are summable because the harmonic measure of discs of radius r at a corner is ≫ r); finitely many cells at the transitional scales; a contraction argument over the scales at a corner.

## Known facts that are quoted
Bernstein–Walsh inequality; g ≤ A dist^b for uniformly perfect outer boundary (allowed by the statements file); Pommerenke: uniformly perfect ⇔ cap(F∩D(a,r)) ≥ cr; Beurling's projection theorem (exponent ½); Harnack's inequality, Hopf's lemma, Caccioppoli's inequality; Green functions, harmonic measure, strong Markov property of planar Brownian motion. The elementary inequalities of Lemmas 11, 11″, 12 were also tested at random points (`blind_code_A/check_elementary.py`), and the inequalities of Lemmas 2–5 were computed for Leja sequences with 97 points on three planar sets (`blind_code_A/check_partI.py`); no violation. The proofs do not use these computations.

## Part I. Theorem 4 and Corollary 5 (complete proof; level 1; exponent 4 instead of 8)

I prove: **there is C = C(τ) such that under the hypotheses of Theorem 4 all three statements hold with l⁴ in place of l⁸.** Since l ≥ 1, this contains Theorem 4.

### I.0 Conventions
L := log(1/τ). For a finite union E ≠ ∅ of disjoint closed discs, g_E(x,y) is the Green function of Ĉ∖E (put equal to 0 if x ∈ E or y ∈ E), ω_y^E is the harmonic measure of Ĉ∖E at y ∈ ℂ∖E (a probability measure on ∂E), P_y is planar Brownian motion B started at y, t(E) its hitting time of E (finite a.s.). Facts used:

- (G1) g_E(x,y) = ∫log|x−t| dω_y^E(t) − log|x−y| + g_E(y,∞) for x ≠ y in ℂ∖E. (Both sides are, in x, harmonic in Ĉ∖(E∪{y}) with the same pole at y and boundary values 0.)
- (G2) If E ⊂ E′, then g_{E′} ≤ g_E, and for y ∈ ℂ∖E′ and x ∈ ℂ∖E, x ≠ y: g_E(x,y) − g_{E′}(x,y) = ∫_{∂E′∖E} g_E(x,t) dω_y^{E′}(t). (Both sides are harmonic in y ∈ Ĉ∖E′ with the same boundary values; if x lies in the interior of E′, then g_{E′}(x,y)=0 and the formula remains true.) Also ω_y^{E′} ≤ ω_y^{E} on ∂E.
- (H) If u ≥ 0 is harmonic in D(a,2ρ) and |t−a| ≤ ε ≤ ρ/16, then u(a)/2 ≤ u(t) ≤ 2u(a) (Harnack).

Let n, d, l be as in Theorem 4. Put
 ρ := τd/(3e) < 1/8, ε := ρ²/n (so ε/ρ ≤ 1/16, ε/ρ ≤ 1/n), λ₀ := log(2ρ/ε) = log(2n/ρ) > 1, D_j := closed disc with centre x_j and radius ε.
Clearly λ₀ ≤ log(6/τ) + l and log₂(2n) ≤ 3l.

### I.1 Lemma 1
(i) |p(z)| ≤ e‖p‖_K if deg p ≤ n, dist(z,K) ≤ 2d. (ii) |x_i−x_j| ≥ 3ρ for 0 ≤ i < j ≤ n.

*Proof.* (i) Bernstein–Walsh: |p| ≤ ‖p‖_K e^{ng} and nG(d) ≤ 1. (ii) If |x_i−x_j| ≤ d, then by (i) and Cauchy's estimate |w_j′| ≤ (e/d)‖w_j‖_K on D(x_i,d), and w_j(x_i)=0, so τ‖w_j‖ ≤ |w_j(x_j)| ≤ |x_i−x_j|(e/d)‖w_j‖. If |x_i−x_j| > d, nothing is to be shown. ∎

So the discs D(x_j,2ρ), j ≤ n, satisfy: D(x_j,2ρ) contains no other node x_i and meets no other D_i (i ≤ n).

### I.2 The number T
For 0 ≤ N ≤ n let Z_N := {z : dist(z,K) < 2ε, |z−x_j| > ε for all j < N}, and
 T := max_{0≤N≤n} sup_{z∈Z_N} log(‖w_N‖/|w_N(z)|).
As diam K = 1, ‖w_N‖ ≤ 1, and |w_N| ≥ ε^N on Z_N; so 0 ≤ T ≤ n log(1/ε) < ∞. With Lemma 1(i) (2ε ≤ 2d), for z in the closure of Z_N:
 (1) −T ≤ log|w_N(z)| − log‖w_N‖ ≤ 1.
By Lemma 1(ii) all circles ∂D_j, 0 ≤ j ≤ n, lie in the closure of every Z_N.

For J = [N′,N″) (integers N′ ≤ j < N″), N″ ≤ n, put U_J(z) := Σ_{j∈J} log|z−x_j| = log|w_{N″}(z)| − log|w_{N′}(z)| and c_J := log‖w_{N″}‖ − log‖w_{N′}‖. Then
 (2) |U_J(z) − c_J| ≤ T+1 if z ∈ ∂D_j for some j ≤ n, or if dist(z,K) < 2ε and |z−x_j| > ε for all j ∈ J.
Indeed for z in the closure of Z_{N″} this follows from (1) for N′ and N″. The only other case is z ∈ D_i with i < N′; then U_J is harmonic in D(x_i,2ρ), and (2) on ∂D_i gives (2) in D_i by the maximum and minimum principle.

### I.3 Lemma 2
Let J = [N′,N″) ≠ ∅, N″ ≤ n, E := ∪_{j∈J}D_j. If dist(z,K) < 2ε, then g_E(z,∞) ≤ (2T+2)/|J|.

*Proof.* Let z ∉ E. The function |J|g_E(·,∞) − U_J is bounded and harmonic in Ĉ∖E with boundary values −U_J; so |J|g_E(z,∞) = U_J(z) − ∫U_J dω_z^E ≤ (c_J+T+1) − (c_J−T−1) by (2). ∎

### I.4 Lemma 3 (cost of a fixed stopping set)
Let I = [N₀,N′), J = [N′,N″) be non-empty, N″ ≤ n, E := ∪_{j∈J}D_j. If dist(z,K) < 2ε, z ∉ E and |z−x_m| > ε for all m ∈ I, then
 Σ_{m∈I} g_E(x_m,z) ≤ (2T+2)(1+|I|/|J|).

*Proof.* By (G1) the sum equals ∫U_I dω_z^E − U_I(z) + |I| g_E(z,∞). Use (2) for I on ∂E and at z, and Lemma 2. ∎

### I.5 Lemma 4 (descent in the index)
Let 1 ≤ N ≤ n, E_m := ∪_{m≤j≤N}D_j (0 ≤ m ≤ N), y ∈ ℂ∖E_0, γ_m(y) := g_{E_{m+1}}(x_m,y) for 0 ≤ m < N. Then
 log‖w_N‖ − log|w_N(y)| ≤ (1+L) Σ_{m<N} γ_m(y) + L + 1.

*Proof.* Let q_m(j) := ω_y^{E_m}(∂D_j), m ≤ j ≤ N; Σ_j q_m(j) = 1 and q_{m−1}(j) ≤ q_m(j) for j ≥ m, hence Σ_{j≥m}(q_m(j)−q_{m−1}(j)) = q_{m−1}(m−1). Put
 S_m := Σ_{j=m}^N q_m(j) log|w_m(x_j)| − log|w_m(y)|, 0 ≤ m ≤ N.
Then S_0 = 0 (w_0=1) and S_N = log|w_N(x_N)| − log|w_N(y)| ≥ log‖w_N‖ − L − log|w_N(y)|. For 1 ≤ m ≤ N, since w_m = w_{m−1}·(z−x_{m−1}),
 S_m = Σ_{j≥m} q_m(j) log|w_{m−1}(x_j)| − log|w_{m−1}(y)| + c_m, c_m := Σ_{j≥m} q_m(j) log|x_j−x_{m−1}| − log|y−x_{m−1}|.
Because log|w_{m−1}(x_j)| ≤ log‖w_{m−1}‖ ≤ log|w_{m−1}(x_{m−1})| + L (for m=1 trivially), moving the mass q_m(j)−q_{m−1}(j) from x_j to x_{m−1} gives
 S_m ≤ S_{m−1} + L q_{m−1}(m−1) + c_m.
*Estimate of c_m.* For t ∈ ∂D_j, j ≥ m: |log|t−x_{m−1}| − log|x_j−x_{m−1}|| ≤ −log(1−ε/(3ρ)) ≤ ε/ρ ≤ 1/n. So by (G1)
 c_m ≤ ∫log|t−x_{m−1}| dω_y^{E_m}(t) − log|y−x_{m−1}| + 1/n = g_{E_m}(x_{m−1},y) − g_{E_m}(y,∞) + 1/n ≤ γ_{m−1}(y) + 1/n.
*Estimate of q_{m−1}(m−1).* By (G2) with E = E_m, E′ = E_{m−1}, x = x_{m−1}: γ_{m−1}(y) = ∫_{∂D_{m−1}} g_{E_m}(x_{m−1},t) dω_y^{E_{m−1}}(t), and for |t−x_{m−1}| = ε the integrand is at least the Green function of D(x_{m−1},2ρ), i.e. ≥ log(2ρ/ε) = λ₀ ≥ 1. So q_{m−1}(m−1) ≤ γ_{m−1}(y)/λ₀ ≤ γ_{m−1}(y). Summation over m = 1,…,N gives S_N ≤ (1+L)Σγ_m(y) + 1. ∎

### I.6 Lemma 5 (the gain: cost of a block)
Let N, E_m, γ_m be as in Lemma 4, I = [N₀,N′), J = [N′,N) non-empty, |I| ≤ |J|, T′ := 4T+4, Λ := log₂(2n). If dist(y,K) < 2ε and y ∉ E_0, then
 Σ_{m∈I} γ_m(y) ≤ 40(λ₀T′Λ)^{1/2} + 8λ₀Λ.

*Proof.* For m ∈ I put q_m(y) := P_y(t(D_m) < t(E_{m+1})) = ω_y^{E_m}(∂D_m) (defined for every y ∈ ℂ∖E_m) and
 a_m := Σ_{i∈I, i<m} g_{E_{m+1}}(x_i,x_m).

(5a) *λ₀q_m(y) ≤ γ_m(y) ≤ 4λ₀q_m(y) for y ∈ ℂ∖E_m.* As before γ_m(y) = ∫_{∂D_m} g_{E_{m+1}}(x_m,t)dω_y^{E_m}(t), and the integrand is ≥ λ₀. It is ≤ g_{D_N}(x_m,t), because D_N ⊂ E_{m+1}. The Green function of the exterior of a disc with centre a and radius ε is log(|ε²−(x−a)(t̄−ā)|/(ε|x−t|)); with |x_m−x_N| ≤ 1, |t−x_N| ≤ 1+ε, |x_m−t| = ε it is at most log((1+ε+ε²)/ε²) ≤ log(2n²/ρ⁴) ≤ 4λ₀.

(5b) *First moment.* Let i,m ∈ I, i<m. By (G2) and (H) (the function g_{E_{m+1}}(x_i,·) is positive harmonic in D(x_m,2ρ)),
 g_{E_{m+1}}(x_i,y) − g_{E_m}(x_i,y) = ∫_{∂D_m} g_{E_{m+1}}(x_i,t) dω_y^{E_m}(t) ≥ ½ q_m(y) g_{E_{m+1}}(x_i,x_m).
Put Ψ_m := Σ_{i∈I,i<m} g_{E_m}(x_i,y) for N₀ ≤ m ≤ N′. Then Ψ_{N₀} = 0, Ψ_{N′} ≤ T′ by Lemma 3 (E_{N′} contains the discs of J), and for m ∈ I
 Ψ_{m+1} − Ψ_m = γ_m(y) + Σ_{i∈I,i<m}(g_{E_{m+1}}(x_i,y) − g_{E_m}(x_i,y)) ≥ ½q_m(y)a_m ≥ γ_m(y)a_m/(8λ₀).
Hence Σ_{m∈I} γ_m(y)a_m ≤ 8λ₀T′, and for every h > 0
 (3) Σ_{m∈I, a_m≥h} γ_m(y) ≤ 8λ₀T′/h.

(5c) *Second moment.* Let F_m be the event {t(D_m) < t(E_{m+1})} for Brownian motion from y. For i<m in I: on F_i∩F_m we have t(D_i) < t(E_{i+1}) ≤ t(D_m) < t(E_{m+1}); so by the strong Markov property at time t(D_i)
 P_y(F_i∩F_m) ≤ q_i(y)·max_{t∈∂D_i} q_m(t) ≤ q_i(y)·max_{t∈∂D_i} g_{E_{m+1}}(x_m,t)/λ₀ ≤ (2/λ₀) q_i(y) g_{E_{m+1}}(x_m,x_i),
by (5a) at the points t and (H) in D(x_i,2ρ). For k = 0,1,…,⌈log₂n⌉−1 let M_k := {m∈I : a_m<h, 2^{−k−1} < q_m(y) ≤ 2^{−k}} and X_k := Σ_{m∈M_k} 1_{F_m}. Then, since q_i(y) ≤ 2q_m(y) for i,m ∈ M_k,
 E X_k² ≤ E X_k + 2Σ_{i<m; i,m∈M_k} P_y(F_i∩F_m) ≤ E X_k + (8/λ₀)Σ_{m∈M_k} q_m(y)a_m ≤ (1+8h/λ₀) E X_k.
As (E X_k)² ≤ E X_k², we get Σ_{m∈M_k} q_m(y) = E X_k ≤ 1+8h/λ₀. The m ∈ I with q_m(y) ≤ 2^{−⌈log₂n⌉} ≤ 1/n contribute at most 1 to Σq_m(y). The number of classes M_k is at most Λ. Therefore, by (5a),
 (4) Σ_{m∈I, a_m<h} γ_m(y) ≤ 4λ₀(1+Λ(1+8h/λ₀)) ≤ 8λ₀Λ + 32hΛ.
Adding (3) and (4) with h := (λ₀T′/Λ)^{1/2} gives the claim. ∎

### I.7 End of the proof of Theorem 4 (with l⁴)
Let 1 ≤ N ≤ n and y ∈ Z_N.

*Case |y−x_N| ≤ ε.* v := log(e‖w_N‖) − log|w_N| is ≥ 0 and harmonic in D(x_N,2ρ) (Lemma 1; 2ρ ≤ 2d), v(x_N) ≤ 1+L; by (H) log(‖w_N‖/|w_N(y)|) ≤ v(y) ≤ 2+2L.

*Case |y−x_N| > ε.* Then y ∉ E_0. Divide [0,N) into the blocks I_0 = {N−1} and I_r = [N−2^r, N−2^{r−1})∩[0,∞), 1 ≤ r ≤ ⌈log₂N⌉ ≤ Λ. By (5a) γ_{N−1}(y) ≤ 4λ₀. For r ≥ 1 Lemma 5 applies with I = I_r, J = [N−2^{r−1},N). So by Lemma 4
 log(‖w_N‖/|w_N(y)|) ≤ (1+L)(4λ₀ + 40Λ(λ₀T′Λ)^{1/2} + 8λ₀Λ²) + L + 1.

With λ₀ ≤ log(6/τ)+l, Λ ≤ 3l, T′ = 4T+4 and l ≥ 1, taking the supremum over N and y (for N = 0 the quantity is 0):
 T ≤ C₁(τ)(l²(T+1)^{1/2} + l³).
Since T < ∞ this gives T ≤ C₂(τ) l⁴.

*Statement 1.* Let k<n. The function f_k(z) := w_n(z)/(z−x_k) has no zero in D(x_k,2ρ), so |f_k(x_k)| ≥ min_{∂D_k}|f_k| ≥ e^{−T}‖w_n‖/ε by (1); f_k(x_k) = w_n′(x_k). As ε<1: |w_n′(x_k)| ≥ e^{−T}‖w_n‖.
*Statement 2.* Let z ∈ K. If |z−x_j| > ε for all j<n, then |w_n(z)| ≥ e^{−T}‖w_n‖. If |z−x_k| ≤ ε, then by the minimum principle |w_n(z)| = |z−x_k||f_k(z)| ≥ |z−x_k|e^{−T}‖w_n‖/ε.
*Statement 3.* For z ∈ K we have |f_k(z)| ≤ e‖w_n‖/ε (trivial if |z−x_k| ≥ ε; otherwise by the maximum principle in D_k and (1)). So Σ_{k<n}|f_k(z)/w_n′(x_k)| ≤ n·e^{1+T}, i.e. Λ_n ≤ n e^{1+T}.
As T ≤ C₂l⁴ and log n ≤ l, all three statements hold with exponent 4, a fortiori with exponent 8. ∎

### I.8 Corollary 5
Let g(z) ≤ A dist(z,K)^b for dist(z,K) ≤ 1, A ≥ 1, 0<b≤1, n ≥ 3 (for uniformly perfect outer boundary this is the known fact quoted in the statements file; the hypothesis implies that K is regular). Take d := ½(An)^{−1/b} ≤ 1/2. Then G(d) ≤ A(2d)^b = 1/n, and l = log(en/d) = log(2en) + b^{−1}log(An) ≤ C(A,b)log n. Theorem 4 (in the form just proved) gives
 Λ_n ≤ exp(C log⁴n), |w_n′(x_k)| ≥ ‖w_n‖_K exp(−C log⁴n), C = C(A,b,τ). ∎

**Remark.** The constants in Part I do not depend on K; the only properties of K used are regularity, diam K = 1 and nG(d) ≤ 1.

## Part II. Theorem 1 (class (P)), complete proof; level 1

### II.0 Setting
Γ = outer boundary of K, a disjoint union of boundaries of convex polygons and polygonal arcs. By scaling diam K = 1 (this changes the constants only). V = set of vertices = corners and end points of arcs; ω_v ∈ (0,π) = angle between the two sides at a corner v (interior angle for a polygon, the smaller angle for an arc). Near v the plane minus the two sides consists of the *small sector* W_v (angle ω_v) and the *big sector* (angle 2π−ω_v > π), which lies in Ω; at an end point the "big sector" is the slit plane. e_v = unit vector of the axis of the big sector. "Side" = closed segment between consecutive vertices. S_y = a side containing y. g = Green function of Ω, ≤ A dist(z,K)^b (0<b≤1); g>0 in Ω, g = 0 on ℂ∖Ω. C, c = positive constants depending only on K and τ. x_j ∈ Γ for j ≥ 1, x_0 ∈ K. L = log(1/τ), n ≥ 2.

Constants of the geometry: c₀, c_Γ ∈ (0,1/100) such that (i) for v ∈ V the set Γ∩D(v,20c₀) consists of the parts of the one or two sides at v; the other sides have distance ≥ 20c₀ from v; (ii) if y ∈ Γ, δ(y) := min(c₀,dist(y,V)) > 0, then Γ∩D(y,2c_Γδ(y)) is a segment with midpoint y, hence dist(y,Γ∖S_y) ≥ 2c_Γδ(y).

Exponents: fix ε₁ > 0 so small that for all corners κ_v := π/(2π−ω_v−4ε₁) < 1 and π/(ω_v+4ε₁) > 1, and p := π/(2π−4ε₁) < 1, s₁ := π/(π−4ε₁) < 5/4. For end points put κ_v := p. Note ½ < p ≤ κ_v < 1 and p − (s₁−1) > ¼.

Scales: d := ½(An)^{−1/b}, so nG(d) ≤ 1; ρ := τd/(3e); then Lemma 1 of Part I holds: |x_i−x_j| ≥ 3ρ (0≤i<j≤n), |q| ≤ e‖q‖ on {dist(z,K) ≤ 2d} for deg q ≤ n. ε := (ρ/n)^{C₃}, C₃ large (fixed in II.1), D_j := closed disc (x_j,ε), ℓ := log(1/ε) + log(2n/ρ) ≤ C log n. For a set F: F_s = closed s-neighbourhood.

### II.1 Green function estimates
**Lemma 6 (cone lemma).** Let u ≥ 0 be harmonic in Σ = {v₀+re^{iφ}e : 0<r<R, |φ|<ψ/2}, |e|=1, ψ ≤ 2π. Then u(v₀+re) ≥ c(r/R)^{π/(ψ−2ε₁)} u(v₀+(R/2)e) for 0<r≤R/2, c = c(ε₁).
*Proof.* Put ψ′=ψ−2ε₁. By Harnack u ≥ c·u(v₀+(R/2)e) =: a on {r=R/2, |φ| ≤ ψ′/2}. In the smaller sector compare with a(2r/R)^{π/ψ′}cos(πφ/ψ′). ∎

**Lemma 7.** Let v ∈ V, 0<R≤c₀, q_R := v+Re_v. Then max_{D(v,8R)} g ≤ C g(q_R), and g(q_R) ≥ cR^{κ_v}.
*Proof.* The second claim is Lemma 6 in the big sector. First claim: for R ≥ c₀/20 it is trivial (g ≤ C on D(v,3), g(q_R) ≥ c). Let R<c₀/20. Averaging Poisson integrals over radii in (9R,10R): g(z) ≤ CR^{−2}∫_{9R<|ζ−v|<10R} g dA for |z−v|<8R. *Flat boundary fact:* if u ≥ 0 is harmonic in the half disc {|ζ−a|<2s, Im(ζ−a)>0}, then ∫_{|ζ−a|<s, Im>0} u dA ≤ Cs²u(a+is). (For 0<η<s/2 the Poisson kernel of the half disc of radius 3s/2 with base on Im(ζ−a)=η is ≥ c/s on the middle part of the base, so ∫_{|x|<s}u(a+x+iη)dx ≤ Cs·u(a+is); integrate in η and use Harnack for the rest.) The annulus is cut by the sides at v into one or two pieces; with the flat boundary fact near the sides and Harnack elsewhere, max_{D(v,8R)}g ≤ C(g(q_R)+g(q_R⁺)), q_R⁺ = point of the axis of W_v at distance R from v (absent at end points). [So far only g ≥ 0 harmonic off Γ and subharmonic was used.] For a polygon g(q_R⁺)=0. For an arc g=0 on the sides and g ≤ C on W_v∩D(v,c₀), so comparison with C(r/c₀)^{π/(ω_v+2ε₁)}cos(πφ/(ω_v+2ε₁)) gives g(q_R⁺) ≤ CR ≤ C R^{κ_v} ≤ C g(q_R). ∎

**Lemma 8 (gaps).** (a) Let y ∈ Γ∖V, δ=δ(y), and let v be the nearest vertex if dist(y,V)<c₀. Let γ ⊂ S_y be an open segment containing y whose ends have distances m ≤ M from y, 2ρ ≤ m ≤ M ≤ c_Γδ. If E ⊂ (Γ∖γ)_{2ε} is a finite union of discs, then
 g_E(y,∞) ≥ c(m/M)^p (M/δ)^{s₁} (δ/R)^{κ_v} max_{D(y,7R)} g for δ ≤ R ≤ c₀ (if dist(y,V) ≥ c₀: g_E(y,∞) ≥ c(m/M)^p M^{s₁}).
In particular g_E(y,∞) ≥ c(m/M)^p(M/δ)^{s₁}δ^{κ_v}.
(b) If v ∈ V, 2ρ ≤ r ≤ c₀ and E ⊂ (Γ∖D(v,r))_{2ε}, then g_E(v,∞) ≥ c r^{κ_v}.
(c) Let v be an end point, y ∈ S_v, |y−v|=δ<c₀/4 and suppose that E ⊂ (Γ∖γ)_{2ε}, where γ ⊂ S_v is a relatively open segment containing y whose ends have distances m ≤ M from y; if one end of γ is v itself, this distance is counted as ∞. If 2ρ ≤ m ≤ c₀ and M ≥ ½c_Γδ, then g_E(y,∞) ≥ c m^p. (y = v is allowed; then only the other end counts.)

*Proof of Lemma 8.* Let u := g_E(·,∞). On Γ_{2ε} we have g ≤ A(2ε)^b, so by the maximum principle u ≥ g_{Γ_{2ε}}(·,∞) ≥ g − A(2ε)^b outside Γ_{2ε}. By Lemma 7 g(q_R) ≥ cR^{κ_v} ≥ cρ for ρ ≤ R ≤ c₀; since ρ/n ≤ 1/16 we can fix C₃ = C₃(K,τ) such that A(2ε)^b ≤ cρ/2 and also ε ≤ ρ²/n, ε/ρ ≤ (sin ε₁)/16. Then (α) u(q_R) ≥ ½g(q_R) for ρ ≤ R ≤ c₀. Sets (segment)_{2ε} seen from a point at distance ≥ ρ/2 on the line of the segment lie in an angle ≤ ε₁ about the segment; a small shift C(ε₁)ε of the vertex of a cone does the same for cones with vertex v. This is used tacitly.

(a) D(y,m−2ε) is free of E. If m > M/2, Harnack gives u(y) ≥ c·u(y+(M/4)ν), ν as below. Let m ≤ M/2, e₀ = direction from y to the nearer end, y₀ := y+(m/2)e₀. The cone with vertex y₀, axis −e₀, opening 2π−2ε₁, radius M/2 does not meet E (the only points of Γ∖γ in D(y₀,M/2+2ε) lie on S_y beyond the nearer end, because the other end has distance > M from y₀ and dist(y₀,Γ∖S_y) ≥ 2c_Γδ−m/2 ≥ 3M/2). Lemma 6: u(y) = u(y₀−(m/2)e₀) ≥ c(m/M)^p u(y₁), y₁ = y₀−(M/4)e₀. The point y₁ ∈ γ has distance ≥ M/4−2ε from E, so by Harnack u(y₁) ≥ c·u(y+(M/4)ν), where ν is the normal of S_y that points into the big sector of v (into Ω if dist(y,V) ≥ c₀). The cone with vertex y, axis ν, opening π−2ε₁, radius c_Γδ is free of E, so u(y+(M/4)ν) ≥ c(M/δ)^{s₁}u(y+(c_Γδ/2)ν). If dist(y,V) ≥ c₀, the last value is ≥ c (compactness and u ≥ g−A(2ε)^b). Otherwise it is ≥ c·u(q_δ) by Harnack in the big sector, u(q_δ) ≥ c(δ/R)^{κ_v}u(q_R) by Lemma 6 in the big sector, and u(q_R) ≥ ½g(q_R) ≥ c·max_{D(v,8R)}g ≥ c·max_{D(y,7R)}g by (α) and Lemma 7. For R=c₀ the last maximum is ≥ c.
(b) D(v,r/2) is free of E: u(v) ≥ c·u(q_{r/4}) ≥ c(r/c₀)^{κ_v}u(q_{c₀}) ≥ cr^{κ_v}.
(c) Let e_S be the direction of S_v away from v, M′ := min(M,c₀). If m > c₀/8 or m>M′/2, use Harnack in place of the first cone. If the nearer end is y+me_S, take the cone with vertex y+(m/2)e_S, axis −e_S, opening 2π−2ε₁; its radius can be 4c₀ if M=∞ (then u(y) ≥ cm^p at once) and M/2 if the other end lies between v and y (then c_Γδ ≤ M ≤ δ, u(y) ≥ c(m/M)^p u(y₁), and by Harnack around v and Lemma 6 in the slit plane u(y₁) ≥ c·u(q_δ) ≥ cδ^p). If the nearer end is y−me_S, take the vertex y−(m/2)e_S, axis e_S, radius M′/2: u(y) ≥ c(m/M′)^p u(y₁), and y₁ has distance ≥ cM′ from E, M′ ≥ c_Γδ, so u(y₁) ≥ c·u(q_{M′}) ≥ cM′^p. ∎

### II.2 The quantities T°, T; gap lemma; counting
For y ∈ Γ, 0 ≤ N ≤ n let w°_{N,y}(z) := ∏(z−x_j) over j<N with |x_j−y| ≥ 1.5ρ. At most one node is omitted (Lemma 1). h_N(y) := log‖w_N‖ − log|w°_{N,y}(y)|, T° := max_{N≤n} sup_{y∈Γ} h_N(y) < ∞ (h_0=0, so T° ≥ 0), T := T°+ℓ+2.

(1′) For dist(z,Γ) < 2ε, |z−x_j| ≥ ε for all j<N, N ≤ n: −T ≤ log|w_N(z)| − log‖w_N‖ ≤ 1. The upper bound is Lemma 1. Lower bound: take y ∈ Γ, |z−y|<2ε; the factors with |x_j−y| ≥ 1.5ρ change by at most −log(1−2ε/(1.5ρ)) ≤ 1/n each, the omitted one is ≥ ε. As in Part I we get for all index sets J = [N′,N″), 1≤N′<N″≤n, with s = |J|, E_J = ∪_{j∈J}D_j, U_J = Σ_{j∈J}log|·−x_j|, c_J = log‖w_{N″}‖−log‖w_{N′}‖:
 (2′) |U_J−c_J| ≤ T+2 at all z with dist(z,Γ)<2ε outside ∪_J D_j and on all ∂D_j (1≤j≤n);
 (Gap lemma) s·g_{E_J}(z,∞) ≤ 2T+4 if dist(z,Γ)<2ε.
(For j ≥ 1 the circles ∂D_j consist of points as in (1′). If z lies in a disc D_i with i<N′, i ≥ 1, use the maximum and minimum principle in D_i; if z ∈ D_0, take z′ ∈ Γ with |z′−x_0| ≥ ε, |z−z′| ≤ 10ε; U_J changes by at most 1 from z to z′. The gap lemma follows from (2′) as Lemma 2 in Part I.)

**Lemma 9 (counting).** For J as above, a ∈ Γ, 0<R≤1: #{j∈J : |x_j−a| ≤ R} ≤ C(T + |J|·max_{D(a,4R)} g).
*Proof.* If R<ρ, the number is ≤ 1 ≤ T. Let R ≥ ρ and let j₀ ∈ J with |x_{j₀}−a| ≤ R, z₀ ∈ ∂D_{j₀}, D := D(a,4R). By (2′) and subharmonicity U_J ≤ c_J+T+2 on Γ, hence U_J ≤ c_J+T+2+|J|g on ℂ (maximum principle for U_J−|J|g in Ω, for U_J in the other components). Poisson–Jensen in D at z₀: Σ_{j∈J,x_j∈D} g_D(z₀,x_j) = ∫U_J dP_{z₀} − U_J(z₀) ≤ 2T+4+|J|max_{∂D}g. For |x_j−a| ≤ R, |z₀−a| ≤ 2R we have g_D(z₀,x_j) ≥ log((16−2)/(4·3)) > 0. ∎

**Lemma 10 (one step; finishing).** (i) h_{k+1}(y) ≤ h_k(y)+ℓ for y ∈ Γ, 0≤k<n. (ii) If 1≤k≤n, y ∈ Γ and |x_k−y| ≤ 4ρ, then h_k(y) ≤ Cℓ. (iii) If y,y′ ∈ Γ, |y−y′| ≤ Bρ, B ≥ 1, then h_N(y) ≤ h_N(y′)+CBℓ, N ≤ n.
*Proof.* (i) ‖w_{k+1}‖ ≤ ‖w_k‖ (diam K=1) and |w°_{k+1,y}(y)| ≥ 1.5ρ|w°_{k,y}(y)|. (iii) Since the x_j (j≥1) are 3ρ-separated points of Γ, Σ_{j<N, |x_j−y| ≥ 1.5ρ} ρ/|x_j−y| ≤ C log(1/ρ) ≤ Cℓ. For the nodes that are omitted neither for y nor for y′, log|x_j−y′|−log|x_j−y| ≤ Bρ/|x_j−y|; a node omitted only for y contributes log|x_j−y′| ≤ 0 to h_N(y)−h_N(y′), a node omitted only for y′ contributes −log|x_j−y| ≤ ℓ. (ii) h_k(x_k) = log‖w_k‖−log|w_k(x_k)| ≤ L (no node is omitted for y′=x_k); use (iii). ∎

### II.3 Descent principle
Let y ∈ Γ, 0 ≤ k < N ≤ n and |x_i−y| ≥ 1.5ρ for all i ∈ (k,N). For k<m≤N let μ_m be probability measures on Γ with ∫|log|w_m||dμ_m < ∞ such that for k<i<N: μ_i ≤ μ_{i+1} on Γ∖{x_i} (mass moves only to x_i). For k<i<N put
 c_i := ∫log|t−x_i| dμ_{i+1}(t) − log|y−x_i| (*cost of x_i*), q_i := μ_i({x_i}) − μ_{i+1}({x_i}) ∈ [0,1].
Then
 (DP) h_N(y) ≤ [log‖w_N‖ − ∫log|w_N|dμ_N] + Σ_{k<i<N}(c_i+Lq_i) + h_k(y) + ℓ.
*Proof.* S_m := ∫log|w_m|dμ_m − log|w°_{m,y}(y)|. For k<i<N: S_{i+1} = ∫log|w_i|dμ_{i+1} − log|w°_{i,y}(y)| + c_i ≤ S_i + Lq_i + c_i, because log|w_i| ≤ log‖w_i‖ ≤ log|w_i(x_i)|+L on Γ. Finally S_{k+1} ≤ log‖w_{k+1}‖−log|w°_{k+1,y}(y)| = h_{k+1}(y) ≤ h_k(y)+ℓ (Lemma 10) and h_N(y) = [..]+S_N. ∎
(If μ_N = δ_{x_N}, the bracket is ≤ L. Always c_i ≤ log(1/|y−x_i|), as diam K=1.)

### II.4 Elementary costs
**Lemma 11 (line).** Let α,β>0, w_a=β/(α+β), w_b=α/(α+β), φ(u) := w_a log|u+α| + w_b log|u−β| − log|u|. (i) φ(u) ≤ 0 for u ≥ 4β/5 and for u ≤ −4α/5. (ii) φ(u) ≤ 1+2log(β/u) for 0<u<4β/5, φ(u) ≤ 1+2log(α/|u|) for −4α/5<u<0. (iii) Let a=y−αe, b=y+βe, |e|=1, x ∈ ℂ, D=|x−y|>0, m=min(α,β), M=max(α,β). Then w_a log|a−x|+w_b log|b−x|−log|y−x| ≤ (2m/D)min(1,4M/D).
*Proof.* Let u>0, P=α/u, q=β/u; φ = [q log(1+P)+P log|q−1|]/(P+q). (i) q ≤ 5/4: log|q−1| ≤ −q (for q<1 clear, for 1≤q≤5/4 it is ≤ −log4 < −5/4), and log(1+P) ≤ P; so φ ≤ 0. (ii) q>5/4: log|q−1| ≤ log q, and (q/(P+q))log(1+P) ≤ log(1+q) (for P≤q clear; for P>q: ≤ (q/P)log(1+P) ≤ log(1+q)). So φ ≤ log q+log(1+q) ≤ 2log q+log(9/5). u<0 by symmetry. (iii) The left side is ≤ w_aα/D+w_bβ/D = 2αβ/((α+β)D) ≤ 2m/D. If M ≤ D/2, then f(t)=log|y+te−x| has |f″| ≤ 4/D² on [−α,β], and the left side is ≤ ½·(4/D²)(w_aα²+w_bβ²) = 2mM/D². ∎

**Lemma 12 (corner).** Let v be a corner, e,e′ the directions of the sides S,S′ at v, a′=v+α₀e′, b=v+β₀e, weights w_{a′}=β₀/(α₀+β₀), w_b=α₀/(α₀+β₀), h=α₀β₀/(α₀+β₀). The function c_v(x)=w_{a′}log|a′−x|+w_b log|b−x|−log|v−x| satisfies, with some c′=c′(ω_v)∈(0,1]: c_v(v+ue) ≤ −c′h/u for u ≥ 4β₀/5, c_v(v+ue′) ≤ −c′h/u for u ≥ 4α₀/5; c_v(v+ue) ≤ 1+2log(β₀/u) for 0<u<4β₀/5, c_v(v+ue′) ≤ 1+2log(α₀/u) for 0<u<4α₀/5; c_v(x) ≤ 2h/|x−v| for all x.
*Proof.* "Unfold the corner": |a′−(v+ue)| ≤ α₀+u, so c_v(v+ue) ≤ φ(u) with α=α₀, β=β₀, which gives the second pair of claims (Lemma 11). For the first let P=α₀/u, q=β₀/u ≤ 5/4. The function (2P)^{−1}log(1−2P cos ω_v+P²) is < 1 for P>0 (because 1−2P cos ω_v+P² < (1+P)² < e^{2P}), tends to −cos ω_v<1 for P→0 and to 0 for P→∞; let 1−c′ be a number <1 that bounds it. With log|q−1| ≤ −q: c_v(v+ue) ≤ [q(1−c′)P − Pq]/(P+q) = −c′h/u. The case e′ is symmetric; the last claim is trivial. ∎
One reference point: log|b−x|−log|y−x| ≤ |b−y|/|x−y| for all x; if x,y,b lie on a line, y=0, b=β>0, it is ≤ 0 for x ≥ 4β/5 and ≤ log(β/x) for 0<x<4β/5.

### II.5 Global phase
**Lemma 13.** For every r ∈ (0,1/4) there is C(r) such that for y ∈ Γ, 1≤N≤n: if k is the largest index in [1,N] with |x_k−y| ≤ r (k=0 if there is none), then h_N(y) ≤ h_k(y)+C(r)ℓ.
*Proof.* If r<4ρ, then n ≤ C(r) and h_N ≤ n log(1/(1.5ρ)) ≤ C(r). Let r ≥ 4ρ, k<N.
*Claim:* there are κ₀(r), c(r)>0 with g_E(y,∞) ≥ c(r) for all y ∈ Γ and all finite unions of discs E ⊂ Γ_{2κ₀(r)}∖D(y,r/2). Otherwise there are y_i → y ∈ Γ, κ_i → 0, E_i ⊂ Γ_{2κ_i}∖D(y_i,r/2), g_{E_i}(y_i,∞) → 0. For every s>0 and large i: E_i ⊂ H_s := Γ_s∖D(y,r/3), so g_{H_s}(y,∞) = 0. But y ∈ ∂Ω: some z ∈ Ω∩D(y,r/6) is joined to ∞ by a path in Ω, which avoids Γ_s for small s, and [y,z] ⊂ D(y,r/3); so y lies in the unbounded component of ℂ∖H_s and g_{H_s}(y,∞)>0, a contradiction.

Let 0<κ≤κ₀(r), κ ≤ r/8. Put F_N := {x_N}, and for i=N−1,…,k+1: F_i := F_{i+1}∪{x_i} if |x_i−t|>κ for all t ∈ F_{i+1} ("new"), F_i := F_{i+1} otherwise ("old"). Then |F_i| ≤ 16/κ². Let E_m := ∪_{t∈F_m}D̄(t,2κ); y ∉ E_m and E_m ⊂ Γ_{2κ}∖D(y,r/2). For z ∈ ∂E_m let t_m(z) be the element t of F_m with the largest index such that |z−t|=2κ, and let μ_m be the image of ω_y^{E_m} under t_m. Since ω_y^{E_i} ≤ ω_y^{E_{i+1}} on ∂E_{i+1} and new points have smaller indices, μ_i ≤ μ_{i+1} off x_i.
*Old i:* let ω=ω_y^{E_{i+1}}, G=g_{E_{i+1}}(y,∞) ≥ c(r). x_i lies in D̄(t₀,κ), t₀∈F_{i+1}, so |z−x_i| ≥ κ on ∂E_{i+1} and ∫log|z−x_i|dω = log|y−x_i|−G. Since |t(z)−x_i| ≤ |z−x_i|+2κ,
 c_i ≤ −G + (log 3)ϖ + 2√κ, ϖ := ω(|z−x_i|<√κ).
Also G = log|y−x_i|−∫log|z−x_i|dω ≥ log r + ½ϖ log(1/κ) − log 2, i.e. ϖ ≤ 2(G+log(2/r))/log(1/κ). As G ≥ c(r), we get c_i ≤ 0 if κ=κ(r) is small enough. q_i=0.
*New i:* c_i ≤ log(1/r), q_i ≤ 1; there are at most 16/κ² such i. Now use (DP). ∎

### II.6 Local phase
**Lemma 14.** There is C such that for y ∈ Γ∖V, δ=δ(y), 0<c₁≤c_Γ/4, 1≤k≤n and |x_k−y| ≤ c₁δ: h_k(y) ≤ C c₁^{1−p}T + Cℓ.
*Proof.* If |x_k−y| ≤ 4ρ use Lemma 10(ii). Otherwise let k′ be the largest index in [1,k) with |x_{k′}−y| ≤ 4ρ (k′=0 if none). By Lemma 10(ii) h_{k′}(y) ≤ Cℓ. Let u be the coordinate on the line of S:=S_y, u=0 at y. Then x_k ∈ S, say x_k=β_k ∈ (0,c₁δ] (the other case is symmetric). *State* (α,β) ∈ (0,∞]²: reference points b=β and a=−α (absent if α=∞), μ = two-point measure with weights of Lemma 11, or δ_b. Start at m=k with (∞,β_k). For i=k−1,…,k′+1: if x_i=u∈S, 0<u<4β/5, then b:=x_i; if x_i=u∈S, −4α/5<u<0, then a:=x_i (4∞/5=∞); otherwise nothing changes. The weight of the point that stays decreases, so (DP) applies. Costs:
(A) x_i ∈ S, no change: c_i ≤ 0 (Lemma 11(i); one point: II.4).
(B) x_i ∈ S, change: c_i ≤ 1+2log(old/new distance); only the first choice of a costs more, but ≤ ℓ. Each change multiplies α or β by a factor < 4/5, and α,β ∈ [4ρ,1]; so Σ_{(B)}(c_i+Lq_i) ≤ Cℓ.
(C) x_i ∉ S: then D=|x_i−y| ≥ 2c_Γδ and c_i ≤ (2m/D)min(1,4M/D), m=min(α,β) ≤ c₁δ, M=max(α,β) ≤ ∞ (state at i+1).
Put α̂=min(α,c_Γδ), β̂=min(β,c_Γδ), m̂=min(α̂,β̂)=m, M̂=max(α̂,β̂), and P=(λ₁,λ₂) ∈ ℕ₀² with 2^{−λ₁−1}<α̂/(c_Γδ)≤2^{−λ₁}, similarly λ₂ for β̂. As i decreases, P is non-decreasing in both coordinates, so the pairs that occur form a chain along which λ₁+λ₂ is strictly increasing. Fix P, let I_P be the set of i of type (C) with pair P, i_P=min I_P, J_P=[i_P,k). No x_j, j∈J_P, lies in the segment γ_P=(−4α/5,4β/5)∩S formed with the state at i_P+1 (when x_j came, it was outside the (4/5)-gap of that time, or it became a reference point). By the gap lemma and Lemma 8(a), applied to the segment (−4α̂/5,4β̂/5),
 |J_P|·max_{D(y,7R)}g ≤ CT(M̂/m̂)^p(δ/M̂)^{s₁}(R/δ)^{κ_v} for δ≤R≤c₀; |J_P| ≤ CT(M̂/m̂)^p(δ/M̂)^{s₁}δ^{−κ_v}.
For j ≥ 0 with R_j:=2^jδ ≤ c₀, Lemma 9 (a=y; 4·2^{j+2}c_Γδ ≤ 7R_j) shows that at most CT(1+(M̂/m̂)^p(δ/M̂)^{s₁}2^{jκ_v}) indices i ∈ I_P have 2^{j+1}c_Γδ ≤ D < 2^{j+2}c_Γδ, each of cost ≤ C2^{−j}m̂M̂/δ². Since κ_v<1, summation over j gives ≤ CTΦ(P), Φ(P):=(m̂/δ)^{1−p}(M̂/δ)^{1+p−s₁}. The other i ∈ I_P have D ≥ c·c₀, cost ≤ Cm̂M̂/δ, number ≤ |J_P|; together ≤ CTΦ(P)δ^{1−κ_v}. (If dist(y,V) ≥ c₀, then δ=c₀ and all D ≥ c.) Now 1−p>0 and 1+p−s₁>0; let θ be the smaller one. Since m̂ ≤ c₁δ, max(λ₁,λ₂) ≥ Λ₀ := log₂(c_Γ/c₁)−1 and Φ(P) ≤ Cc₁^{1−p}2^{−θ(λ₁+λ₂−Λ₀)}, where λ₁+λ₂−Λ₀ ≥ 0 increases by at least 1 along the chain. So Σ_{(C)}c_i ≤ CTΣ_PΦ(P) ≤ Cc₁^{1−p}T. ∎

### II.7 Neighbourhoods of vertices, scales larger than the distance
For a corner v let K=K(ω_v) := 8/c′ ≥ 8 (c′ from Lemma 12).
**Lemma 15.** Let 0<r₁≤c₀/4, 1≤k≤n.
(a) Let v be a corner, y ∈ Γ, δ:=|y−v| ≤ r₁/K, |x_k−v| ≤ r₁, and let k′ be the largest index in [1,k] with |x_{k′}−v| ≤ max(Kδ,4ρ) (k′=0 if there is none). Then h_k(y) ≤ h_{k′}(y) + Cr₁^{1−κ_v}T + Cℓ.
(b) If v is an end point, y ∈ S_v, |y−v| ≤ r₁, |x_k−y| ≤ r₁, then h_k(y) ≤ Cr₁^{1−p}T + Cℓ.

*Proof.* (a) Let k′<k. For k′<i<k we have |x_i−v|>max(Kδ,4ρ), so |x_i−y| ≥ 1.5ρ and (DP) applies. Coordinates u>0 (distance from v) on the sides S, S′. State (α₀,β₀) ∈ (0,∞]²: reference points a′ ∈ S′ at distance α₀, b ∈ S at distance β₀, with the weights of Lemma 12, or a single point if the other is ∞. Start with x_k. For i=k−1,…,k′+1: x_i=u∈S, u<4β₀/5: b:=x_i; x_i=u∈S′, u<4α₀/5: a′:=x_i; otherwise no change (4∞/5=∞). The cost for y is c_i ≤ c_v(x_i)+2δ/|x_i−v|.
(A) x_i∈S∪S′, no change. Two points: α₀,β₀>Kδ, so h ≥ Kδ/2 and c_i ≤ (−c′h+2δ)/u ≤ 0. One point b: x_i=u∈S, u ≥ 4β₀/5 ≥ (β₀+δ)/2, so |b−x_i| = |β₀−u| ≤ u−δ ≤ |y−x_i|, c_i ≤ 0. (B) changes: c_i ≤ 3+2log(old/new distance), except for the first introduction of the second point (cost ≤ ℓ); each change multiplies α₀ or β₀ by <4/5, all distances are in [4ρ,1]; so the total is ≤ Cℓ. (C) x_i ∉ S∪S′: |x_i−v| ≥ 20c₀, c_i ≤ C(h+δ) ≤ Ch, h := α₀β₀/(α₀+β₀) (h := the finite one if the other is ∞). h ≤ r₁ is non-increasing. Let I_λ (λ ≥ 0) be the set of i of type (C) with 2^{−λ−1}r₁<h≤2^{−λ}r₁, J_λ:=[min I_λ,k). No x_j, j∈J_λ, lies in D(v,r), r:=(4/5)min(α₀,β₀,c₀) ≥ max(3ρ,(4/5)h) (state at min I_λ+1), and |y−v|=δ ≤ r/4. By Lemma 8(b), Harnack in D(v,r/2) and the gap lemma |I_λ| ≤ |J_λ| ≤ CTh^{−κ_v}; so Σ_{I_λ}c_i ≤ CT(2^{−λ}r₁)^{1−κ_v}. Sum over λ.

(b) Same procedure as in Lemma 14 with u=0 at y, S=[−δ,t₊], δ=|y−v| (δ=0 allowed; then α=∞ always). (A) ≤ 0, (B) ≤ Cℓ in total. (C): |x_i−y| ≥ c₀, c_i ≤ Cm·min(1,M), m ≤ r₁. *States with M ≥ c_Γδ:* for m ∈ (2^{−λ−1}r₁,2^{−λ}r₁] let J be the interval from the last such i up to k; by Lemma 8(c) (ends (4/5)α,(4/5)β) and the gap lemma |J| ≤ CTm^{−p}; cost ≤ CTm^{1−p}; the sum over λ is ≤ CTr₁^{1−p}. *States with M<c_Γδ:* pairs P as in Lemma 14; by Lemma 8(a) |J_P| ≤ CT(M/m)^p(δ/M)^{s₁}δ^{−p}, cost ≤ CmM|J_P| = CTδ^{2−p}(m/δ)^{1−p}(M/δ)^{1+p−s₁}; the sum over the chain is ≤ CTδ^{2−p} ≤ CTr₁^{1−p}. ∎

### II.8 Neighbourhood of a corner: contraction over the scales
Let V_c be the set of corners, Θ(s) := max(0, sup{h_N(t) : N≤n, t∈Γ, dist(t,V_c) ≥ s}) for s>0, K as in II.7 (take the largest K(ω_v)).

**Lemma 16.** There are C, c such that for every integer I ≥ C there is C_I with: if v is a corner, y ∈ Γ, δ:=|y−v|, C_Iρ ≤ δ ≤ c₀/(16K), 1≤k≤n and |x_k−v| ≤ Kδ, then
 h_k(y) ≤ (1−c_I)Θ(4Kδ) + Cc_I T/I + Cδ^{1/2}T + C_Iℓ with some c_I ∈ [c/I,1] (depending on y, k).

*Idea.* Start at level k from the point x_k (where |w_k| is large) and from all points of Γ at distance ≥ 4Kδ from v; Brownian motion from y ends at x_k with probability ≥ c/I. The later costs are ≤ 0 up to small discretization errors.

*Proof.* Put c₁ := 2^{−I/8}, κ=κ(I) small (chosen below), C(I)=constants depending on K, τ, I; C_I is so large that c₁δ ≥ 4ρ. If |x_k−y| ≤ c₁δ, then h_k(y) ≤ Cc₁^{1−p}T+Cℓ (Lemma 14; δ(y)=δ), which is ≤ I^{−3}T+Cℓ for I ≥ C, and we are done. Otherwise let k′ be the largest index in [1,k) with |x_{k′}−y| ≤ c₁δ (0 if none), J:=(k′,k). For i∈J: |x_i−y|>c₁δ; R_i:=|x_i−x_k| ≥ 3ρ.

*Counting.* By the gap lemma, Lemma 8(a) with m=M=c₁δ, and Lemma 9:
(E1) |J| ≤ C(I)T; more precisely (E2) #{i∈J : |x_i−v|≤R} ≤ C(I)T(R/δ)^{κ_v} for δ≤R≤c₀ and |J| ≤ C(I)Tδ^{−κ_v}; the power of c₁ in these C(I) is c₁^{−s₁}=2^{s₁I/8}.
(E3) #{i∈J : R_i ≤ 2^{−I/2}δ} ≤ CT with C independent of I. (Lemma 9 with a=x_k; max_{D(x_k,sδ)}g ≤ Cs^{1/2}max_{D(x_k,δ)}g for s≤1 by Beurling's projection theorem, because Γ contains a connected set through x_k of diameter ≥ c₀; so the number is ≤ C(T+2^{−I/4}2^{s₁I/8}T), and s₁<2.)
(E4) There is i₀ ∈ {I,…,2I} such that for ϑ:=2^{−i₀}: Σ_{i∈J, R_i>ϑδ/2} min(1,ϑδ/R_i) ≤ CT/I. (For R_i ≤ 2^{−I/2}δ the sum over i₀ of the terms with 2^{−i₀}δ<2R_i is ≤ 4; so by (E3) the mean over i₀ of this part is ≤ CT/I. For R_i>2^{−I/2}δ use min(..) ≤ 2^{−I}δ/R_i and (E2): this part is ≤ C2^{s₁I/8}(2^{−I/2}+2^{−I})T ≤ CT/I.)

*Reference measures.* A₀ := Γ∖D(v,4Kδ), Q := D̄(x_k,ϑδ) ⊂ D(v,2Kδ). F_k := ∅; for i=k−1,…,k′+1: x_i is *new* (F_i:=F_{i+1}∪{x_i}) if x_i∉A₀, R_i>ϑδ/2 and |x_i−t|>κδ for all t∈F_{i+1}; otherwise F_i:=F_{i+1}. |F_i| ≤ (32K/κ)². E_i := ∪_{t∈F_i}D̄(t,2κδ), κ ≤ min(c₁/8,ϑ²/16); y ∉ E_i∪Q. B = planar Brownian motion from y, σ_i := hitting time of A₀∪Q∪E_i. The point z=B_{σ_i} is sent to t_i(z) := z if z∈A₀; x_k if z∈Q∖A₀; otherwise the t∈F_i of largest index with |z−t|=2κδ. μ_i := law of t_i(B_{σ_i}) (k′<i≤k). Since σ_i ≤ σ_{i+1}, with equality if B_{σ_i} lies in the old set, μ_i ≤ μ_{i+1} off x_i; (DP) applies with N=k.

*Start.* c_I := P(B_{σ_k}∈Q) ≥ P(B hits D(x_k,ϑδ) before leaving D(x_k,2Kδ)) ≥ log(2K/(K+1))/log(2K/ϑ) ≥ c/I. Let ω be the law of B_{σ_k} on A₀. Then
 log‖w_k‖−∫log|w_k|dμ_k ≤ c_I L + ∫_{A₀}h_k dω + ∫_{A₀}log^+(1/|t−x_{j(t)}|)dω(t), x_{j(t)} = node omitted in w°_{k,t}.
Points t∈A₀ with dist(t,V_c)<4Kδ lie near other corners; B reaches them before A₀∩D(v,c₀) with probability ≤ Cδ^{1/2} (Beurling). So the second term is ≤ (1−c_I)Θ(4Kδ)+Cδ^{1/2}T. For x∈Γ, s≤δ: ω(D(x,s)) ≤ C(s/δ)^{1/2} (Beurling; the component of A₀ at a point of A₀∩D(x,s) has diameter ≥ c), hence the third term is ≤ log(1/ρ)+C+Σ_j∫_0^{ρ}ω(D(x_j,s))ds/s ≤ 3log(1/ρ)+C+Cn∫_0^{ρ³}(s/δ)^{1/2}ds/s ≤ Cℓ (the discs D(x_j,ρ) are disjoint and nρ≤1).

*Costs.* Let i∈J, x=x_i, σ=σ_{i+1}, t=t_{i+1}. Always c_i ≤ log(1/|y−x|) ≤ ℓ. New x: at most (32K/κ)² indices, total ≤ C(I,κ)ℓ. If x is not new, then x∈A₀, or R_i≤ϑδ/2, or |x−t₁|≤κδ for some t₁∈F_{i+1}. In all cases x is a regular point of the compact set A₀∪Q∪E_{i+1}, so E log|B_σ−x| = log|y−x| − g_{A₀∪Q∪E_{i+1}}(y,∞) ≤ log|y−x| and
 c_i ≤ E[log|t(B_σ)−x|−log|B_σ−x|] = Δ_Q+Δ_E (parts with B_σ∈Q, B_σ∈∂E_{i+1}; on A₀ the difference is 0).
– Δ_Q: if R_i≤ϑδ/2, then |B_σ−x| ≥ ϑδ/2 ≥ |x_k−x|, so Δ_Q ≤ 0. If R_i>ϑδ/2, then Δ_Q ≤ Cc_I min(1,ϑδ/R_i), because on ∂Q the law of B_σ has density ≤ Cc_I/(ϑδ) (B first hits ∂D(x_k,2ϑδ) and from there it hits Q before A₀ with probability ≥ c and with density ≤ C/(ϑδ)). By (E4) the sum is ≤ Cc_I T/I.
– Δ_E ≤ E[log(1+2κδ/|B_σ−x|); B_σ∈∂E_{i+1}]. If |x−v|≥8Kδ, this is ≤ Cκδ/|x−v|. If R_i≤ϑδ/2, it is ≤ 4κ/ϑ ≤ √κ. Otherwise it is ≤ 2√κ + C·P(B hits D(x,√κδ) before A₀): for |x−t₁|≤κδ we have |B_σ−x|≥κδ and the logarithm is ≤ log 3; for x∈A₀ the event |B_σ−x| ∈ [2^{−j−1},2^{−j}]√κδ has probability ≤ C2^{−j/2}P(B hits D(x,√κδ) before A₀) by Beurling, and there the logarithm is ≤ j+2. Finally, since |x−y|≥c₁δ, comparison with the Green function of ℂ∖(Γ∖D(v,16Kδ)) with pole x (it is ≤ log(Cδ/|x−y|)+C at y and ≥ ½log(1/κ)−C on ∂D(x,√κδ)) shows that the last probability is ≤ C(I)/log(1/κ). By (E2) the sum over i∈J is ≤ C(I)T/log(1/κ).
Altogether Σ_{i∈J}(c_i+Lq_i) ≤ Cc_I T/I + C(I)T/log(1/κ) + C(I,κ)ℓ. Choose κ=κ(I) with C(I)/log(1/κ) ≤ I^{−3}.

*End.* h_{k′}(y) ≤ Cc₁^{1−p}T+Cℓ ≤ I^{−3}T+Cℓ by Lemma 14 (or k′=0). As I^{−3} ≤ Cc_I/I, (DP) gives the lemma. ∎

### II.9 T ≤ C log n
Let I ≥ C, r₁ ∈ (0,c₀/4), 0<r₀ ≤ r₁/(16K). Let N ≤ n, y ∈ Γ.
(i) dist(y,V) ≥ r₀: Lemma 13 with r=c₁r₀, c₁=2^{−I/8}, and Lemma 14 (|x_k−y| ≤ c₁r₀ ≤ c₁δ(y)): h_N(y) ≤ C2^{−(1−p)I/8}T + C(I,r₀)ℓ.
(ii) |y−v| ≤ r₀, v end point: Lemma 13 with r=r₁ and Lemma 15(b): h_N(y) ≤ Cr₁^{1−p}T + C(r₁)ℓ.
(iii) |y−v|=δ ≤ r₀, v corner. Lemma 13 with r=r₁/2 gives an index k with |x_k−v| ≤ r₁ (or 0), then Lemma 15(a) an index k′ with |x_{k′}−v| ≤ max(Kδ,4ρ) (or 0): h_N(y) ≤ h_{k′}(y) + Cr₁^{1−κ_v}T + C(r₁)ℓ. If δ<C_Iρ, then |x_{k′}−y| ≤ C(I)ρ and h_{k′}(y) ≤ C(I)ℓ by Lemma 10(iii) (y′=x_{k′}, h_{k′}(x_{k′}) ≤ L). If δ ≥ C_Iρ, Lemma 16 gives
 h_N(y) ≤ (1−c_I)Θ(4Kδ) + Cc_I T/I + [C r₀^{1/2} + Cr₁^{1−κ_v}]T + C(I,r₁)ℓ.
Choose r₁=r₁(I), then r₀, such that [..] ≤ I^{−3} ≤ Cc_I/I. Let B := max(Θ*, C′T/I + C′(I)ℓ), where Θ* = sup of h_N(t) over N≤n and t with dist(t,V_c) ≥ r₀, and C′, C′(I) are large. If Θ(4Ks) ≤ B and s ≤ |y−v| ≤ r₀, then h_N(y) ≤ (1−c_I)B + c_I(CT/I+C(I)ℓ/c_I) ≤ B (recall c_I ≥ c/I). Starting from Θ(r₀)=Θ* ≤ B we get Θ(s) ≤ B for all s ≥ C_Iρ, hence h_N ≤ max(B, C(I)ℓ) on Γ∖V_c, and by Lemma 10(iii) on Γ up to Cℓ. Θ* is estimated by (i), (ii).
Together: T° ≤ C(2^{−(1−p)I/8} + r₁^{1−p} + 1/I)T + C(I)ℓ. Fix I so large (then r₁, r₀; all depend only on K, τ) that the factor of T is ≤ ½. Since T = T°+ℓ+2 is finite, **T ≤ Cℓ ≤ C log n.** (6)

### II.10 Proof of Theorem 1 from (6)
*1.* For z ∈ Γ: log|w_n(z)| ≥ log‖w_n‖ − T° − log^+(1/|z−x_j|), where x_j is the omitted node, if any. So |w_n(z)| ≥ C^{−1}n^{−C}min(1,dist(z,{x_0,…,x_{n−1}}))‖w_n‖ (stronger than claim 1).
*2.* If x_k ∈ Γ, then w_n′(x_k) = w°_{n,x_k}(x_k) (exactly the node x_k is omitted), so |w_n′(x_k)| ≥ e^{−T°}‖w_n‖. If x_k ∉ Γ, then k=0 and x_0 lies in the interior of a polygon P. Let w̃(z)=w_n(z)/(z−x_0), so w_n′(x_0)=w̃(x_0) and |w̃| ≥ |w_n| on Γ. If |x_0−t₀|<ρ/2 for some t₀∈Γ, then as in Lemma 10(iii) log|w̃(x_0)| ≥ log|w°_{n,t₀}(t₀)|−Cℓ (only x_0 is omitted at t₀). If dist(x_0,Γ) ≥ ρ/2, then log|w̃| is harmonic in int P, and by 1.
 log|w̃(x_0)| = ∫log|w̃|dω^P_{x_0} ≥ log‖w_n‖ − T° − ℓ − Σ_j∫_{|t−x_j|<1.5ρ}log^+(ρ/|t−x_j|)dω^P_{x_0}(t);
P lies in a half plane at each side, so the density of ω^P_{x_0} is at most the Poisson kernel of the half plane, which is comparable to its mean on intervals of length 3ρ; the nodes are 3ρ-separated, so the sum is ≤ C.
*3.* |w_n(z)/(z−x_k)| ≤ (e/ρ)‖w_n‖ for z∈K (clear for |z−x_k|≥ρ; otherwise maximum principle in D(x_k,ρ) and Lemma 1). By 2. Λ_n ≤ n(e/ρ)max_k‖w_n‖/|w_n′(x_k)| ≤ Cn^C. Let ω_K be the equilibrium measure (on Γ). As K is regular, ∫log|t−x|dω_K(t)=log cap K for x∈K, so
 n log cap K = ∫log|w_n|dω_K ≥ log‖w_n‖ − T° − ℓ − Σ_j∫_{|t−x_j|<ρ}log(ρ/|t−x_j|)dω_K(t).
From g ≤ A dist^b we get ω_K(D(x,s)) ≤ Cs^b for x∈Γ; the sum equals ∫_0^ρΣ_jω_K(D(x_j,s))ds/s ≤ ∫_{ρ^{1/b}}^ρ ds/s + nC∫_0^{ρ^{1/b}}s^{b−1}ds ≤ Cℓ, because nρ ≤ 1. So ‖w_n‖ ≤ Cn^C cap(K)^n. ∎ (For x_0 ∉ Γ its term in the sum is treated in the same way.)

### II.11 Corollary 2
For τ=1 the points x_j, j ≥ 1, lie in ∂Ω=Γ by the maximum principle (as stated in the setting). The outer boundary of each set listed in Corollary 2 is a disjoint union of boundaries of convex polygons and polygonal arcs (components lying inside other components do not belong to the outer boundary). So Theorem 1, claim 3, gives Λ_n ≤ Cn^C. ∎

## Part III. Theorems 3 and 6; level 1

Theorem 3 is the case F=Γ of Theorem 6 (its claim 1 is weaker than the first claim of Theorem 6). III.0–III.6 prove Theorem 6 for uniformly perfect F; this contains Theorem 3, because a finite union of continua is uniformly perfect. III.7 removes the uniform perfectness: only g ≤ A dist(z,K)^b is used there.

The proof is that of Part II; I list all changes. Everything not mentioned is literally the same, with "y ∈ Γ" replaced by "y ∈ F".

### III.0 Reductions and geometry
diam K = 1. If a closed curve Γ_i of Γ is not contained in F, remove from it an open arc that is contained in the interior of a side and disjoint from F; remove components that do not meet F. This changes neither K nor F. So we may assume: **every closed curve of Γ is contained in F, hence has only convex corners.** Ω is connected, unbounded and disjoint from Γ_i ⊂ F for each closed Γ_i, so all other components of Γ lie outside Γ_i. Hence ℂ∖Γ = Ω_Γ ∪ (interiors of the closed curves), ∂Ω_Γ=Γ, Ω_Γ ⊂ Ω, ℂ∖F = Ω ∪ (interiors), K ⊂ F ∪ (interiors). g := g_Ω ≥ g_{Ω_Γ}; g=0 in the interiors. At a corner v of a closed curve the small sector (opening ω_v = interior angle) is the inside; the big sector always lies in Ω_Γ. x_j ∈ F for j ≥ 1.

The sides are C^{1,1} arcs with arc length parametrization z_S. c₀, c_Γ are chosen as in II.0, "segment" being replaced by "subarc of the side whose tangent turns by at most ε₁/10" (possible, because the tangent is Lipschitz); in (ii) y is at distance ≥ 2c_Γδ(y) from the end points of this subarc. On such arcs distances and arc lengths are comparable with factor 1+o(1). ε₁ is also so small that ω_v+6ε₁ < 2π−ω_v.
F uniformly perfect means cap(F∩D(a,r)) ≥ c r for a∈F, 0<r≤1 (Pommerenke), so with some b₁∈(0,½]
 (UP) P_z(B reaches ∂D(a,r) before F∩D(a,r)) ≤ C(s/r)^{b₁} for a∈F, |z−a| ≤ s ≤ r ≤ 1.
(At each dyadic scale B hits F with probability ≥ c.) The same holds with F∩{s≤|z−a|≤r} in place of F∩D(a,r).

### III.1 Green function estimates
Lemma 6 is unchanged. *C^{1,1}-boundary fact:* if u ≥ 0 is harmonic in the part U of D(a,2s) above a C^{1,1} arc through a (tangent turning little, s≤c), then ∫_{U∩D(a,s)}u dA ≤ Cs²u(a+isν), ν normal. Proof: for 0<η<cs the harmonic measure at a+isν of the part of U∩D(a,3s/2) above the arc shifted by ην has density ≥ c/s on the shifted arc in D(a,s) (Hopf's lemma: interior tangent discs of radius cs); integrate over η.

**Lemma 7′.** Let v∈V, 0<R≤c₀, q_R=v+Re_v. Then max_{D(v,8R)}g ≤ Cg(q_R) and g(q_R) ≥ cR^{κ_v}.
*Proof.* The second claim follows from g ≥ g_{Ω_Γ} and Lemma 6. As in Lemma 7 (sub-mean value property over the annulus 9R<|ζ−v|<10R; only g≥0, harmonic off Γ, subharmonic is used) max_{D(v,8R)}g ≤ C(g(q_R)+g(q_R⁺)), q_R⁺ on the axis of the small sector (absent for end points). For a closed curve g(q_R⁺)=0. Let v be a corner of an arc, ω=ω_v, W_c the small sector, i.e. the component of D(v,20c₀)∖(S∪S′) with opening ω. For t∈S put r_t=|t−v|, e(x):=min(x,1/x)^{π/(ω+2ε₁)}.
(α) On S the harmonic measure of W_c at q_R⁺ has density ≤ Ce(r_t/R)/r_t, and ∂D(v,20c₀) has harmonic measure ≤ CR^{π/(ω+2ε₁)} ≤ CR. Indeed W_c lies in a straight sector of opening ω+2ε₁, so B reaches {r_t/2≤|z−v|≤2r_t} inside W_c with probability ≤ Ce(r_t/R), and from there the density at t is ≤ C/r_t (exterior tangent discs of radius cr_t).
(β) Let W_S be the domain in D(v,20c₀) on the other side of S, between S and the curve obtained from S by rotation about v by the angle ω+6ε₁; it lies in the big sector. Let q_R^S be its axis point at distance R. The harmonic measure of W_S at q_R^S has density ≥ ce(r_t/R)/r_t on S for r_t≤10c₀. Indeed W_S contains a straight sector of opening ω+5ε₁; at the axis point at distance r_t the density is ≥ c/r_t (Hopf), and along the axis it decays at most like e: for R<r_t by Lemma 6, for R>r_t by comparison with ((|z−v|/2r_t)^{−a}−(2r_t|z−v|)^a(15c₀)^{−2a})cos(aφ), a=π/(ω+3ε₁).
So ∫_S g dω^{W_c}_{q_R⁺} ≤ C∫_S g dω^{W_S}_{q_R^S}+CR ≤ Cg(q_R^S)+CR ≤ Cg(q_R)+CR; the same for S′. Hence g(q_R⁺) ≤ Cg(q_R)+CR ≤ Cg(q_R), as g(q_R) ≥ cR^{κ_v} ≥ cR. ∎

**Lemma 8′.** Lemma 8 holds for E ⊂ (F∖γ)_{2ε}, resp. (F∖D(v,r))_{2ε}, γ a subarc of the side, distances from y = arc lengths.
*Proof.* The same cones (all have a slack ε₁, the sides turn by ≤ ε₁/10 in the discs used), since E ⊂ (Γ∖γ)_{2ε}. At the top: E ⊂ F_{2ε} gives g_E(·,∞) ≥ g−A(2ε)^b, so g_E(q_R,∞) ≥ ½g(q_R), and Lemma 7′ is used. For dist(y,V)≥c₀ (y∈F) use g ≥ g_{Ω_Γ} ≥ c at the point y+(c_Γc₀/2)ν. ∎

### III.2 Sections II.2–II.5
*II.2.* T° := max_{N≤n}sup_{y∈F}h_N(y), T=T°+ℓ+2. (1′), (2′), the gap lemma, Lemma 9 and Lemma 10 hold with F in place of Γ (in Lemma 9: U_J ≤ c_J+T+2 on F, hence ≤ c_J+T+2+|J|g on ℂ by the maximum principle in Ω and in the interiors of the closed curves; in (2′), if z∈D_0, take z′∈D(f,2ε), f∈F, |z−f|<2ε, with |z′−x_0| ≥ ε). In Lemma 10 only 3ρ-separation on Γ and length(Γ∩D(a,R)) ≤ CR are used.
*II.3.* (DP) is unchanged (measures on F).
*II.5.* Lemma 13 holds for y∈F with F in place of Γ (only y∈∂Ω was used).

*II.4, curved sides.* Let y=z(0)∈S, z=z_S, and call S^w := {z(t)∈S : |t|≤c₀} the window. For t≠u, |t|,|u|≤c₀, write log|z(t)−z(u)| = log|t−u|+H(t,u). *Claim:* |∂_tH| ≤ C|t−u|, |∂_t²H| ≤ C a.e. (∂_tH is Lipschitz in t). Indeed z″=ikz′ a.e. with k real and bounded, and (z(t)−z(u))/z′(t)=(t−u)+q̃ with |q̃| ≤ C(t−u)², |Re q̃| ≤ C|t−u|³. So ∂_t log|z(t)−z(u)| = Re 1/((t−u)+q̃) = 1/(t−u)+O(|t−u|), and ∂_t² log|z(t)−z(u)| = Re[ik/((t−u)+q̃)] − Re 1/((t−u)+q̃)² = O(1) − 1/(t−u)²+O(1).
Let a=z(−α), b=z(β), α,β≤c₀, with the weights of Lemma 11 (so the mean of t is 0 and its variance αβ).
(11a) x=z(u)∈S^w, u outside (−4α/5,4β/5): cost ≤ φ(u)+Cαβ ≤ Cαβ; inside: cost ≤ 1+2log(old/new)+C.
(11b) x∈F∖S^w, D=|x−y|: cost ≤ C(m/D)min(1,M/D). (For M≤D/2 use |∂_t²log|z(t)−x|| ≤ C/D²; otherwise as before.)
(11c) one reference point b: x∈S^w, u≥4β/5: cost ≤ Cβ; x∉S^w: ≤ Cβ/D.
*Corner:* a′=z_{S′}(α₀), b=z_S(β₀), α₀,β₀≤c₀, weights as in Lemma 12:
(12a) c_v(x) ≤ −c′h/u+Ch for x=z_S(u), 4β₀/5≤u≤c₀, and for x=z_{S′}(u), 4α₀/5≤u≤c₀; for smaller u: ≤ C+2log(old/new); c_v(x) ≤ 2h/|x−v| always.
Proof of (12a) for x=z_S(u): log|b−x|−log|v−x| = log|1−β₀/u|+O(β₀) by the claim. For f(t)=log|z_{S′}(t)−x| and its straight analogue f₀(t)=log|te′−ue| we have |f′−f₀′| ≤ C, because z_{S′}′(t)=e′+O(t), z_{S′}(t)−x=te′−ue+O(t²+u²) and |te′−ue| ≥ c(t+u); so log|a′−x|−log|v−x| = ½log(1−2P cos ω_v+P²)+O(α₀). With w_bβ₀=w_{a′}α₀=h the straight estimate of Lemma 12 follows with an error O(h).

### III.3 Section II.6 (Lemma 14 for y∈F∖V)
The state (α,β) now refers to nodes in S^w; α=∞ if there is none on that side. A node x_i∈S^w that is not in the (4/5)-gap costs ≤ Cαβ (≤ Cm·M̂/δ in the notation of Lemma 14; for one reference point ≤ Cm, and then M̂=c_Γδ); so nodes of S^w are treated like the nodes of type (C) with D ≥ cc₀: number ≤ |J_P|, total ≤ CTΦ(P)δ^{1−κ_v}. No x_j, j∈J_P, lies in the arc γ_P; Lemma 8′ applies. All other estimates are unchanged: **Lemma 14 holds for y∈F∖V.**

### III.4 Section II.7 (Lemma 15)
(a) y∈F, v a corner, |y−v|=δ. All nodes that cause no change cost ≤ Ch: for x_i∈S∪S′ with |x_i−v|≤c₀ by (12a) and c_i ≤ c_v(x_i)+2δ/|x_i−v| ≤ (−c′h+3δ)/u+Ch ≤ Ch; one reference point: ≤ Cβ₀ (log|1−β₀/u| ≤ −β₀/u and 3δ ≤ β₀); for all other x_i: ≤ C(h+δ) ≤ Ch. The sum over i∈I_λ is ≤ Ch|J_λ| ≤ CTh^{1−κ_v} as before. (b) Nodes of S^w cost ≤ Cm·min(1,M), as the nodes of type (C). So **Lemma 15 holds for y∈F.**

### III.5 Section II.8 (Lemma 16 for y∈F)
Θ(s) := max(0,sup{h_N(t) : N≤n, t∈F, dist(t,V_c)≥s}). The statement of Lemma 16 is the same with Cδ^{b₁}T in place of Cδ^{1/2}T and δ ≤ c₀/(32K). Changes in the proof:

*Parameters.* c₁ := 2^{−b₁I/(4s₁)}. (E1), (E2) are unchanged, C(I)=Cc₁^{−s₁}=C2^{b₁I/4}. (E3): by (UP) max_{D(x_k,sδ)}g ≤ Cs^{b₁}max_{D(x_k,δ)}g, so the number is ≤ C(T+2^{−b₁I/2}2^{b₁I/4}T) ≤ CT. (E4): unchanged, since 2^{b₁I/4}2^{−I/2} ≤ C/I.

*Reference measures.* Let ϱ be uniformly distributed in [4Kδ,5Kδ], independent of B, and A₀ := F∖D(v,ϱ). A node x_i (i∈J) is new if |x_i−v|<6Kδ, R_i>ϑδ/2 and |x_i−t|>κδ for all t∈F_{i+1}. (The sets F_i do not depend on ϱ.) For fixed ϱ define E_i, σ_i, t_i as before; if B_{σ_i} lies in A₀, it is not moved. μ_i := law of t_i(B_{σ_i}), averaged over ϱ. (DP) applies, because for each ϱ mass moves only to x_i.

*Start.* The probability to come near another corner before A₀ is hit is ≤ Cδ^{b₁} by (UP) (F∩{8Kδ≤|z−y|≤c₀/2}). Logarithmic term: let x∈F, s≤δ; for fixed ϱ with |ϱ−|x−v|| ≥ 2s the probability to hit D(x,s)∩A₀ is ≤ C(s/|ϱ−|x−v||)^{b₁} by (UP) (it is 0 if |x−v|<ϱ−s); the mean over ϱ is ≤ C(s/δ)^{b₁}. As before Σ_j∫_0^ρω(D(x_j,s))ds/s ≤ C log(1/ρ)+nC∫_0^{ρ^{C}}(s/δ)^{b₁}ds/s ≤ Cℓ.

*Costs.* If x=x_i is not new, then |x−v| ≥ 6Kδ (so x∈A₀), or R_i≤ϑδ/2 (x∈Q), or |x−t₁|≤κδ with t₁∈F_{i+1}. Points of F are regular by (UP). So again c_i ≤ Δ_Q+Δ_E, Δ_Q as before. *Density:* for t′∈F_{i+1} the law of B_σ on ∂D(t′,2κδ) has density ≤ (C/(κδ))·P(B hits D(t′,4κδ) before A₀), because the first hitting point of E_tot, if it lies on this circle, is the first hitting point of the disc D̄(t′,2κδ). Δ_E: for |x−v|≥8Kδ it is ≤ Cκδ/|x−v|; if R_i≤ϑδ/2, ≤ √κ. Otherwise the part with |B_σ−x|≥√κδ is ≤ 2√κ; for |B_σ−x|<√κδ let first |t(B_σ)−x|≥6κδ: then |B_σ−x| ≥ 4κδ and log(1+2κδ/|B_σ−x|) ≤ log 2; the t′ with |t′−x|<6κδ are at most C in number (they are κδ-separated), and by the density bound each contributes ≤ C·P(B hits D(t′,4κδ) before A₀). Altogether Δ_E ≤ 2√κ+C·P(B hits D(x,2√κδ) before A₀) ≤ C(I)/log(1/κ) by comparison with the Green function of ℂ∖(F∖D(v,16Kδ)) (its value at y with pole x is ≤ log(Cδ/|x−y|)+C by (UP)). So the estimates of the sums are the same.

*End.* Cc₁^{1−p}T=C2^{−b₁(1−p)I/(4s₁)}T ≤ I^{−3}T for I≥C. ∎

### III.6 Conclusion
II.9 is unchanged (y∈F; in (iii) δ=0 is allowed and falls under δ<C_Iρ; r₀^{b₁} instead of r₀^{1/2}). So **T ≤ Cℓ ≤ C log n.** It remains to prove the claims of Theorem 6 (n ≥ 2, k<n). General remark (∗): if ω is a probability measure with ω(D(x,s)) ≤ C(s/ρ)^{b} n^{C} for x∈F∪{x_0}, s≤ρ, then Σ_{j<n}∫_{|t−x_j|<1.5ρ}log^+(1/|t−x_j|)dω(t) ≤ Cℓ (split at s=n^{−C′}; the discs D(x_j,1.5ρ) are disjoint).

*First claim.* For z∈F it follows from h_n(z) ≤ T° as in II.10. Let z∈K∖F; then z lies inside a closed curve Γ_i ⊂ F. (a) dist(z,Γ_i)<ρ/4: take y∈Γ_i with |y−z|<ρ/4. The nodes with |x_j−y|≥1.5ρ have |x_j−z|≥1.25ρ and Σlog(|y−x_j|/|z−x_j|) ≤ Σρ/|x_j−z| ≤ Cℓ. So |w_n(z)| ≥ n^{−C}‖w_n‖·min(1,|z−x_j|), x_j the node omitted at y (if any). (b) dist(z,Γ_i)≥ρ/4: w̃ := w_n/(·−x_0) if x_0 lies inside Γ_i, w̃ := w_n otherwise. log|w̃| is harmonic inside Γ_i, log|w̃| ≥ log|w_n| on Γ_i, so with ω=ω_z (harmonic measure of the interior; ω(D(x,s)) ≤ C(s/ρ)^{1/2} by Beurling) log|w̃(z)| ≥ log‖w_n‖−T°−Cℓ by (∗). Multiply by |z−x_0| if necessary.
*Second claim.* k≥1 or x_0∈F: |w_n′(x_k)|=|w°_{n,x_k}(x_k)| ≥ e^{−T°}‖w_n‖. If x_0 lies inside Γ_i, then w_n′(x_0)=w̃(x_0) and the proof of the first claim applies to w̃ at z=x_0 (in case (a) x_0 is the only node omitted at y).
*Third claim.* As in II.10; ω_K(D(x,s)) ≤ Cs^b for x∈F (from g ≤ A dist^b), so (∗) applies to ω_K. ∎

**Theorem 3** is the case F=Γ. For z∈Γ the first claim is stronger than claim 1 of Theorem 1; x_0∈K arbitrary. ∎

### III.7 The general case of Theorem 6
Now F is arbitrary with g ≤ A dist(z,K)^b (and the reductions III.0). Uniform perfectness was used only in III.5. So it suffices to replace Lemma 16; then II.9 and III.6 give Theorem 6. Only corners v∈F matter: if v∉F, choose r₀<dist(v,F).

**Lemma 17.** Let v∈F be a corner. There are C′, r₀>0, c_*∈(0,1), depending only on K, Γ, τ, such that for y∈F, C′ρ≤δ:=|y−v|≤r₀, 1≤k≤n, |x_k−v|≤Kδ one of the following holds (Θ as in III.5):
 h_k(y) ≤ T/10+C′ℓ, or h_k(y) ≤ (1−c_I)Θ(2Kδ)+c_I T/10+C′ℓ with some c_I∈[c_*,1].

*Consequence.* In II.9(iii) (for y∈F; δ<C′ρ is treated by Lemma 10) we get h_N(y) ≤ h_{k′}(y)+Cr₁^{1−κ_v}T+C(r₁)ℓ and Lemma 17 for h_{k′}(y). With r₁ so small that Cr₁^{1−κ_v} ≤ c_*/100 and B:=max(Θ*,T/5+C″ℓ) the induction over the scales (factor 2K) gives Θ(s)≤B for all s, hence T° ≤ T/5+(small)·T+Cℓ and **T ≤ Cℓ** as before.

*Notation.* G:=g(q_δ), q_δ=v+δe_v; q^−:=y+(r/2)ν, r:=c₅δ/8, ν=normal of S=S_y at y pointing into the big sector. c₅∈(0,c_Γ/4) is fixed so small that Lemma 14 gives h_k(y) ≤ T/20+Cℓ if |x_k−y|≤c₅δ. So let |x_k−y|>c₅δ. Constants are chosen in the order c₅, c₁, I, η, R_m, κ, r₀. Let k′<k be the largest index with |x_{k′}−y|≤c₁δ (or 0), J:=(k′,k), J_i:=[i,k), E′_i:=∪_{j∈J_i}(D_j∩Γ) (small arcs of Γ instead of discs), u_i:=g_{E′_i}(·,∞) ≥ g_{E_{J_i}}(·,∞), R_i:=|x_i−x_k|. By Lemma 7′, Lemma 6, the gap lemma, Lemma 8′(a) and Lemma 9:
(G1) max_{D(v,8Rδ)}g ≤ CR^{κ_v}G for 1≤R≤c₀/δ; G ≥ cδ^{κ_v}.
(G2) |J_i|u_i(y) ≤ 2T+C for i∈J; u_i(y) ≥ cc₁^{s₁}G; so |J|≤Cc₁^{−s₁}T/G. (First inequality: with U=U_{J_i}, c=c_{J_i} we have |J_i|u_i(y)=U(y)−∫U dω_y^{E′_i}, since the x_j are regular points of E′_i. In D_j, U(t) ≥ c−T−2−log(ε/|t−x_j|) by (2′) on ∂D_j and the minimum principle for U−log|·−x_j|. The law of the hitting point on the arc D_j∩Γ, given that it is hit, has a bounded density with respect to the harmonic measure of ℂ∖(D_j∩Γ) from ∂D(x_j,2ε), because the other arcs have distance ≥ 2ρ; so the mean of log(ε/|t−x_j|) is ≤ C.)
(G3) u_i(q^−) ≥ cG (Harnack from q_δ, where u_i ≥ ½g).
(G4) #{i∈J : k−i≤s, |x_i−x_k|≤Rδ} ≤ C(T+sR^{κ_v}G) for 1≤R≤c₀/δ, s≥1; the same with v in place of x_k.
(E0) If f∈F, then F∩{2ε≤|z−f|≤ρ/8} ≠ ∅. Otherwise the mean M(s) of g over ∂D(f,s) is ≥0 and affine in log s for 2ε≤s≤ρ/8, so M(½(ερ)^{1/2}) ≥ ½M(ρ/8) ≥ cρ² (g ≥ g_{Ω_Γ}), while M(½(ερ)^{1/2}) ≤ A(ερ)^{b/2}; impossible if C₃ is large.

**Lemma 18 (two sides).** Let N=D(y,r), i∈J, and let 0≤f≤1 be continuous and subharmonic in N, f=0 on E′_i∩N. Then f(y) ≤ CT/(|J_i|G), C depending on K, Γ, c₅ only.
*Proof.* Write E=E′_i; E∩D(y,2r) is a closed subset of the arc S. N₂:=D(y,2r), 𝒟:=N∖E, 𝒟₂:=N₂∖E, q^+:=y−(r/2)ν. By the maximum principle f ≤ f₁:=P_·(B leaves N before it hits E).
(a) *f₁(y) ≤ C(g_𝒟(y,q^+)+g_𝒟(y,q^−)).* Let φ∈C_c^∞(D(y,7r/8)), φ=1 on D(y,3r/4), |∇φ|≤C/r, |Δφ|≤C/r². Since φf₁=0 on ∂𝒟, with γ:=g_𝒟(y,·) (extended by 0)
 f₁(y) = −(1/2π)∫γΔ(φf₁)dA = (1/2π)∫f₁(γΔφ+2∇γ·∇φ)dA ≤ C(r^{−2}∫_{supp∇φ}γ + r^{−1}∫_{supp∇φ}|∇γ|).
γ is ≥0, subharmonic off y and harmonic off S∪{y}; by Caccioppoli's inequality the right side is ≤ C·sup{γ(ζ) : 5r/8≤|ζ−y|≤15r/16} ≤ Cr^{−2}∫_{9r/16≤|ζ−y|≤31r/32}γ dA ≤ C(γ(q^+)+γ(q^−)) by the C^{1,1}-boundary fact of III.1 on both sides of S and Harnack.
(b) *g_𝒟(y,q^+) ≤ Cg_{𝒟₂}(y,q^−).* Let N^+ be the component of N∖S containing q^+, γ_+ its Green function with pole q^+, extended by 0, e_+ its normal derivative on S∩N. In 𝒟 the function g_𝒟(·,q^+)−γ_+ has the Laplacian −e_+ds on S∖E and is 0 on ∂𝒟; as γ_+(y)=0,
 g_𝒟(y,q^+) = (1/2π)∫_{(S∩N)∖E}g_𝒟(y,ξ)e_+(ξ)ds(ξ).
In the same way, with the component N₂^− of N₂∖S containing q^−, its Green function γ_− with pole q^− and e_−:
 g_{𝒟₂}(y,q^−) = (1/2π)∫_{(S∩N₂)∖E}g_{𝒟₂}(y,ξ)e_−(ξ)ds(ξ).
Here e_+ ≤ C/r on S∩N (exterior tangent discs), e_− ≥ c/r on S∩N (Hopf), and g_{𝒟₂} ≥ g_𝒟. This gives (b). [Interpretation: from every point of S∖E Brownian motion escapes to the two sides at comparable rates, whatever E⊂S is.]
(c) u_i ≥ cu_i(q^−) on D(q^−,r/8), so u_i(y) ≥ cu_i(q^−)P_y(B hits D(q^−,r/8) before E∪∂N₂) ≥ cu_i(q^−)g_{𝒟₂}(y,q^−).
From (a), (b), g_𝒟(y,q^−)≤g_{𝒟₂}(y,q^−), (c), (G2), (G3): f(y) ≤ Cu_i(y)/u_i(q^−) ≤ CT/(|J_i|G). ∎

**Dichotomy.** K₂:=9K, F₂:=F∖D(v,K₂δ), h(z) := P_z(B hits D̄(v,K₂δ) before F₂) (|z−v|>K₂δ).
*Case B:* h ≤ η on {|z−v|=R_mδ}. *Case A:* not Case B. (R_mδ ≤ c₀/2 for δ≤r₀.)

**Case B (contraction).** A₀:=F∖D(v,4Kδ). Let 𝒥 be the set of j∈[0,k) with dist(x_j,A₀)≤ε; for j∈𝒥 choose by (E0) a point t_j∈F with ε≤|t_j−x_j|≤ρ/4. A₀^+:=A₀∪∪_{j∈𝒥}D̄(x_j,ε); Q:=D̄(x_k,ϑδ), ϑ=2^{−i₀}, i₀∈{I,…,2I}. F_k:=∅; x_i (i∈J) is new if |x_i−v|<6Kδ, R_i>ϑδ/2, |x_i−t|>κδ for all t∈F_{i+1}. E_i=∪_{t∈F_i}D̄(t,2κδ), σ_i=hitting time of A₀^+∪Q∪E_i by B started at y. A point z=B_{σ_i} is sent to t_j if z∈D̄(x_j,ε), j∈𝒥; to itself if z∈A₀ otherwise; to x_k if z∈Q; to the t∈F_i of largest index with |z−t|=2κδ otherwise. μ_i=law of the image. (DP) applies with N=k as in II.8.
*Start.* c_I:=P(B_{σ_k}∈Q) ≥ c/I =: c_*. All images t in A₀^+ satisfy log|w_k(t)| ≥ log‖w_k‖−h_k(t)−log(1/ε) and |t−v|≥3Kδ. If dist(t,V_c)<2Kδ, then t is near another corner v₂∈F; the probability of this is ≤ ζ(δ):=Σ_{v₂≠v}sup_{|z−v₂|=c₀}P_z(B hits D̄(v₂,3Kδ) before F∖D(v,c₀)), and ζ(δ)→0 for δ→0 (for fixed z the events decrease to {B hits the point v₂}, which has probability 0; the functions are continuous, 0 on F: Dini). So log‖w_k‖−∫log|w_k|dμ_k ≤ c_IL+(1−c_I)Θ(2Kδ)+ζ(δ)T+Cℓ.
*Costs.* Let i∈J, x=x_i. If x is not new, then x lies in the interior of A₀^+∪Q∪E_{i+1} (if |x−v|≥6Kδ, then i∈𝒥), so E log|B_σ−x| ≤ log|y−x| (σ=σ_{i+1}) and c_i ≤ Δ_A+Δ_Q+Δ_E.
– Δ_A (B_σ∈D̄(x_j,ε), j∈𝒥): ≤ Σ_{j≠i}P_jρ/|x_j−x_i|+P_iℓ, P_j:=P(B_{σ_k}∈D̄(x_j,ε)), ΣP_j≤1; the sum over i is ≤ Cℓ.
– Δ_Q: let w̃_i(z):=P_z(B hits D̄(x_k,2ϑδ) before A₀^+∪E_i). As in II.8 Δ_Q ≤ 0 if R_i≤ϑδ/2, and Δ_Q ≤ Cw̃_{i+1}(y)min(1,ϑδ/R_i) otherwise. We have w̃_k(y) ≤ 2c_I, and w̃_i ≤ w̃_k ≤ Cc_I on N (Harnack in D(v,3Kδ)∖D̄(x_k,c₅δ/4)). w̃_i is continuous and subharmonic in N and vanishes on E_i ⊃ E′_i∩N (each node in N is covered by the 2κδ-disc of an element of F_i). Lemma 18: w̃_i(y) ≤ Cc_I min(1,T/(|J_i|G)). Put s_*:=T/G and J^a:={i∈J : 2^{a−1}s_*<k−i≤2^as_*} (a≥1), J^0:={k−i≤s_*}; a≤C log(1/c₁) by (G2). By (G4) at most C2^aT·max(1,R)^{κ_v} indices i∈J^a have R_i≤Rδ. For fixed i the sum over i₀∈{I,…,2I} of min(1,2^{−i₀}δ/R_i)1{R_i>2^{−i₀}δ/2} is ≤4, and ≤ C2^{−I}δ/R_i if R_i>δ. Hence the mean over i₀ of Σ_{i∈J}Δ_Q is ≤ Cc_IΣ_a2^{−a}·2^aT(1/I+2^{−I}) ≤ Cc_IT log(1/c₁)/I (indices with |x_i−v|≥c₀: number ≤ 2^as_*, term ≤ C2^{−I}δ, and s_*δ=Tδ/G≤CT). Choose i₀ accordingly.
– Δ_E: as in III.5 (density bound on ∂D(t′,2κδ); no uniform perfectness is needed there) Δ_E ≤ Cκδ/|x−v| if |x−v|≥8Kδ, ≤√κ if R_i≤ϑδ/2, and otherwise ≤ 2√κ+C·P(B hits D(x,10√κδ) before A₀^+). Before leaving D(v,R_mδ) B hits this disc with probability ≤ C log(R_m/c₁)/log(1/κ) (|x−y|≥c₁δ); after leaving it B has to return to D̄(v,K₂δ) before F₂, which has probability ≤ η. By (G2), (G4) the number of i∈J with |x_i−v|<8Kδ is ≤ C(c₁)T. So ΣΔ_E ≤ C(c₁)T(√κ+log(R_m/c₁)/log(1/κ)+η).
– new nodes: at most (CK/κ)², total ≤ C(κ)ℓ.
*End:* h_{k′}(y) ≤ Cc₁^{1−p}T+Cℓ (Lemma 14).
Choose I:=⌈c₁^{−(1−p)/2}⌉, so c_*≥½c·c₁^{(1−p)/2}. For c₁ small we have Cc₁^{1−p}≤c_*/100 and C log(1/c₁)/I≤1/100. Then choose η=η(c₁) with C(c₁)η≤c_*/100, R_m=R_m(c₁,η) (see Case A), κ, r₀ so that the other terms are ≤ (c_*/100)T. Since c_*≤c_I: h_k(y) ≤ (1−c_I)Θ(2Kδ)+c_IT/10+C′ℓ. This is the second alternative.

**Case A (F is sparse near v at the scales between δ and R_mδ).** If v is a corner of a closed curve, then S∪S′⊂F and h ≤ C(K₂/R_m)^{1/2}<η (Beurling); so for R_m large v is a corner of an arc. Put R:=R_m, R′:=R/Q₀, Q₀≥16 a constant (depending on Γ), q′:=v+R′δe_v.
**Lemma 19.** If R ≥ R(η), δ ≤ δ(R), then ω_F(D(v,R₄δ)) ≤ (C/η)G with R₄:=R′^{1/2}; ω_F=equilibrium measure of F (harmonic measure of Ω at ∞), Δg=2πω_F.
*Proof.* Let α(z)=P_z(B hits D̄(v,K₂δ) before F₂∪∂D(v,Rδ)), α*:=max{α(z) : |z−v|=R′δ}.
(i) *α* ≥ cη/log R.* Let h′=max_{|z−v|=R′δ}h, attained at z′. As B passes from ∂D(v,Rδ) to D(v,K₂δ) through ∂D(v,R′δ), h ≤ h′ on ∂D(v,Rδ), and h′>η. With ψ(z)=P_z(B hits F₂ before D̄(v,K₂δ)∪∂D(v,Rδ)): h′=h(z′) ≤ α(z′)+(1−α(z′)−ψ(z′))h′, so α(z′) ≥ h′(α(z′)+ψ(z′)) ≥ η·P_{z′}(B hits D̄(v,K₂δ) before ∂D(v,Rδ)) = η log Q₀/log(R/K₂).
(ii) *α(q′) ≥ cα*.* Extend α by 0 to F₂ and to |z−v|≥Rδ. α is subharmonic in |z−v|>K₂δ, and α≤α* for |z−v|≥R′δ. As in Lemma 7′ (sub-mean value property, C^{1,1}-boundary fact) α* ≤ C(α(q′)+α(q″)), q″ on the axis of the small sector W_c at distance R′δ from v. In W_c∩{K₂δ<|z−v|<Rδ} α(q″) is the integral of the boundary values. With the density bound (α) of Lemma 7′: the part of S∪S′ with r_t≤4K₂δ and ∂D(v,K₂δ) contribute ≤ C/R′; the part with r_t≥Q₀^{1/2}R′δ contributes ≤ CQ₀^{−1/2}α*; for the rest compare with the sector W_S∩{K₂δ<|z−v|<Rδ} on the other side of S as in (β) of Lemma 7′ (the lower density bound holds for 4K₂δ≤r_t≤Q₀^{1/2}R′δ; towards v use the barrier ((|z−v|/r_t)^a−(K₂δ)^{2a}(|z−v|r_t)^{−a})cos(aφ)) and then use Harnack: ≤ Cα(q′). So α* ≤ Cα(q′)+C/R′+CQ₀^{−1/2}α*. Fix Q₀ with CQ₀^{−1/2}≤¼; by (i) C/R′≤¼α* if R/log R ≥ C/η.
(iii) Let 𝒟:=D(v,Rδ)∖F and let q_A, q_A⁺ be the points of the axes of the big and the small sector at distance 3K₂δ from v. *g_𝒟(q′,q_A) ≥ cη/log R.* The cut-off argument (a) of Lemma 18 (φ=0 on D(v,2K₂δ), φ=1 outside D(v,4K₂δ); φα=0 on ∂𝒟) gives α(q′) ≤ C(g_𝒟(q′,q_A)+g_𝒟(q′,q_A⁺)). As in Lemma 7′, now applied to g_𝒟(q′,·) in D(v,R′δ/2), where this function is ≤ C: g_𝒟(q′,q_A⁺) ≤ Cg_𝒟(q′,q_A)+C/R. Use (i), (ii).
(iv) g_𝒟(·,q′) ≤ C on ∂D(q′,cR′δ), so B from q_A hits D(q′,cR′δ) before F with probability ≥ cg_𝒟(q_A,q′), and g(q_A) ≥ cg_𝒟(q_A,q′)g(q′) ≥ (cη/log R)g(q′).
(v) Let M(s) be the mean of g over ∂D(v,s); dM/dlog s=ω_F(D(v,s)). So ω_F(D(v,R₄δ))·log(R′/R₄) ≤ M(R′δ) ≤ Cg(q′) (Lemma 7′), hence ω_F(D(v,R₄δ)) ≤ (2C/log R′)g(q′) ≤ (C/η)g(q_A) ≤ (C/η)G by (iv), (G1). ∎
*Few nodes.* For s≥ρ let n_J(s)=#{i∈J : |x_i−v|<s}, and let M_U(s) be the mean of U_J over ∂D(v,s). By (2′), the maximum principle and U_J ≥ c_J−T−2+|J|g_{E_J}(·,∞) ≥ c_J−T−3+|J|g outside ∪D_j we have |M_U(s)−c_J−|J|M(s)| ≤ T+5 (the ε-discs met by the circle contribute ≤1). As dM_U/dlog s=n_J(s), n_J(s) ≤ M_U(es)−M_U(s) ≤ |J|ω_F(D(v,es))+2T+10. With Lemma 19 and (G2): n_J(R₄δ/e) ≤ C(c₁,η)T, *C(c₁,η) independent of R.* For R₃=2^j, 16K≤2^j≤R₄^{(1−κ_v)/2}, let Y(R₃):=Σ_{i∈J,|x_i−v|≥R₃δ}R₃δ/|x_i−v|. The mean over j of the part with |x_i−v|<R₄δ/e is ≤ C(c₁,η)T/log R₄; the rest is ≤ C(c₁)T·R₄^{(1−κ_v)/2}R₄^{κ_v−1}+R₄δ|J|/c₀ by (G4), and δ|J| ≤ C(c₁)Tδ^{1−κ_v} by (G1), (G2). So for R_m≥R_m(c₁,η) and δ≤r₀(R_m) there is such an R₃ with Y(R₃) ≤ T/400.
*Strategy.* x_i (i∈J) is new if |x_i−v|<R₃δ and |x_i−t|>κδ for t∈F_{i+1}; F_k=∅, E_i as before; σ_i:=hitting time of E_i∪∂D(v,3R₃δ); exit points on ∂D(v,3R₃δ) are sent to x_k, the others to t∈F_i. μ_k=δ_{x_k}. Costs: if |x_i−v|≥R₃δ, all reference points have distance ≤2R₃δ from y, so c_i ≤ 4R₃δ/|x_i−v|; the sum is ≤ T/100. If |x_i−v|<R₃δ and x_i is not new, then E log|B_σ−x_i|=log|y−x_i|, the exit points cost ≤0 (|p−x_i|≥2R₃δ≥|x_k−x_i|), and Δ_E ≤ 2√κ+C log(R₃/c₁)/log(1/κ); by (G4) the sum is ≤ T/100 if κ is small. New nodes: ≤ C(κ,R₃)ℓ. End: Lemma 14, ≤ Cc₁^{1−p}T+Cℓ ≤ T/100+Cℓ. By (DP) h_k(y) ≤ T/10+C′ℓ. This is the first alternative; Lemma 17 is proved. ∎

So **Theorem 6 holds in full generality.** (III.5 is the simpler argument for uniformly perfect F.)

## Part IV. Theorem 1′ (nodes in the interiors of the polygons); level 1

Setting of Part II, but x_j ∈ K is arbitrary: x_j∈Γ or x_j∈int P for a polygon P of Γ (K ⊂ K̂ := ℂ∖Ω = Γ∪∪P). C_L denotes constants depending on K and τ. ‖w‖_K=‖w‖_Γ, |w_N| ≤ ‖w_N‖ on K̂. Only the changes to Part II are given.

### IV.1 Interior nodes
For a polygon P let I^P={i<n : x_i∈int P}, η_i=dist(x_i,∂P), g_P the Green function and ω_z^P the harmonic measure of int P. For z∈int P, N≤n
 log‖w_N‖−log|w_N(z)| = ∫_{∂P}(log‖w_N‖−log|w_N|)dω_z^P + Σ_{i∈I^P,i<N} g_P(z,x_i), all terms ≥ 0.
If x_N∈int P (N≥1), the left side at z=x_N is ≤ L. Hence
(I1) Σ_{i∈I^P,i<N}g_P(x_N,x_i) ≤ L;
(I2) (*shadow points*) if A⊂∂P, ω^P_{x_N}(A) ≥ c, then there is t∈A with log|w_N(t)| ≥ log‖w_N‖−L/c;
(I3) if g_P(z,z′) ≥ c for all z,z′∈A⊂int P, then A contains at most 1+L/c nodes.
(I4) For z∈int P: Σ_{i∈I^P, |z−x_i|≥η_i/8}g_P(z,x_i) ≤ C(1+L)log(2n); at most C(1+L) nodes satisfy |z−x_i|<η_i/8, and for them g_P(z,x_i) ≤ log(3/|z−x_i|).
*Proof of (I4).* B_i:=D̄(x_i,η_i/8). On ∂B_i: log 8 ≤ g_P(·,x_i) ≤ log 18 (P contains D(x_i,η_i) and lies in a half plane at distance η_i from x_i). Let π_i be the probability that Brownian motion from z hits B_i before ∂P; for z∉B_i: π_i log 8 ≤ g_P(z,x_i) ≤ π_i log 18. For M_λ={i∈I^P : z∉B_i, 2^{−λ−1}<π_i≤2^{−λ}} let X=Σ_{i∈M_λ}1{B_i is hit}. For i′<i the probability to hit both is ≤ C(π_i+π_{i′})g_P(x_i,x_{i′}): after hitting one of them, say B_{i′}, the other is hit with probability ≤ min(1,g_P(·,x_i)/log 8) ≤ Cg_P(x_{i′},x_i) by Harnack (if the discs D(x_i,η_i/4), D(x_{i′},η_{i′}/4) meet, then g_P(x_i,x_{i′}) ≥ c). So by (I1) EX² ≤ EX+C2^{−λ}L|M_λ| ≤ (1+CL)EX, hence EX=Σ_{M_λ}π_i ≤ 1+CL. Sum over λ ≤ log₂(2n); the i with π_i ≤ 1/n contribute ≤ C. The second statement: for two such nodes g_P(x_i,x_{i′}) ≥ c; use (I3). ∎
(I5) #{j<n : |x_j−a|≤R} ≤ C(1+L)R/ρ for a∈Γ, R≥ρ: the interior nodes with η_i∈[2^jρ,2^{j+1}ρ) in D(a,R) are covered by CR/(2^jρ) discs of radius 2^jρ/8, each containing ≤ C(1+L) of them (I3); nodes with η_i<ρ and nodes on Γ are 3ρ-separated in a ρ-neighbourhood of Γ.

### IV.2 Sections II.2, II.3, II.5
h_N(y), T° (sup over y∈Γ) as before; **T := T°+C_Lℓ.** *Claim:* −T ≤ log|w_N(z)|−log‖w_N‖ ≤ 1 for all z with dist(z,K̂)<2ε, |z−x_j|≥ε (j<N). If |z−y|<ρ/2 for some y∈Γ, compare with w°_{N,y}(y); by (I5) Σ_{|x_j−y|≥1.5ρ}|log|z−x_j|−log|y−x_j|| ≤ CΣρ/|x_j−y| ≤ C_Lℓ. Otherwise z∈int P, dist(z,∂P)≥ρ/2; use the formula of IV.1, (I4), and (∗) of III.6 for ω_z^P. So (2′) holds on all circles ∂D_j, 0≤j≤n, and the gap lemma and Lemma 9 hold for all nodes, J⊂[0,n]. Lemma 10 holds with C_L (use (I5)); in (ii) x_k may be an interior node (|x_k−y| ≤ Bρ, constant C_LB).
*(DP) in the form* μ_i ≤ μ_{i+1}+ν_i, ν_i≥0 supported by points t∈K̂ with log|w_i(t)| ≥ log‖w_i‖−L′: replace Lq_i by L′·ν_i(ℂ); same proof.
*Lemma 13* holds: E⊂K̂_{2κ₀}∖D(y,r/2), H_s:=K̂_s∖D(y,r/3); a path from Ω∩D(y,r/6) to ∞ in Ω avoids K̂_s for small s.

### IV.3 Section II.6 (Lemma 14, y∈Γ∖V)
Fix θ_*>0 small, θ_* ≤ ε₁/4 (depending on K only). If S=S_y belongs to an arc, there are no interior nodes near y and nothing changes. Let S be a side of P, y=0, S on the real axis, P below. A node x_i∈int P with D=|x_i−y|<c_Γδ is called *shallow* (right or left) if the segment [y,x_i] makes an angle θ ≤ θ_* with S, otherwise *deep*.
**Lemma 11″.** Let x lie on the right side at distance D from y, on a ray with angle θ≤θ_* to S. The cost of x for the measures of Lemma 11 (and for δ_b) is ≤ 0 if D ≥ 4β/5 and ≤ C+2log(β/D) if D<4β/5; the same on the left side with α.
*Proof.* Let P₁=α/D, q=β/D ≤ 5/4. |1+P₁e^{±iθ}|² = 1+2P₁cosθ+P₁² ≤ e^{2P₁cosθ} (as 2cos²θ≥1). Also log|1−qe^{iθ}| ≤ −q cosθ for 0<q≤5/4, θ≤θ_*: for q≤½ the power series gives log|1−qe^{iθ}|+q cosθ ≤ −½q²cos2θ+Σ_{k≥3}q^k/k ≤ 0; for ½≤q≤5/4 we have log|1−q|+q ≤ −0.13 and the change caused by θ is small. So the cost is ≤ [qP₁cosθ−P₁q cosθ]/(P₁+q)=0. One point: |b−x| ≤ |x| iff D ≥ β/(2cosθ). The case D<4β/5 is as in Lemma 11(ii). ∎

*Procedure.* k′ := largest index in [1,k) with |x_{k′}−y| ≤ 16ρ. States (α,β), reference points a,b∈S as in Lemma 14; now a,b may be shadow points. At index i:
– x_i∈S: as before.
– x_i shallow right with D<4β/5: b := a shadow point (I2) in S∩D(x_i,2η_i) (its harmonic measure from x_i is ≥ c because P contains the lower half of D(y,2c_Γδ)). The new β lies in [(1−3θ_*)D,(1+3θ_*)D], so it is <0.9β. Cost ≤ C+2log(old/new). Left side: symmetric. If x_i is shallow with D ≥ 4β/5 (4α/5), nothing changes and c_i ≤ 0.
– x_i deep: if β>D, b := a shadow point in S∩[D/4,D/2]; if α>D, a := a shadow point in S∩[−D/2,−D/4]. Cost c_i ≤ w_a log(1+α/D)+w_b log(1+β/D) ≤ C+log^+(α/D)+log^+(β/D) (for one reference point b: ≤ log(1+β/D)), i.e. ≤ C + log(old/new) for the points that change.
– other x_i (type (C)): all nodes ∉S with D ≥ c_Γδ; c_i ≤ (2m/D)min(1,4M/D); no change.
The start at level k is the same with x_k (|x_k−y|≤c₁δ) in the role of x_i and α=β=∞.
*Number of changes and of deep nodes:* two deep nodes in the same dyadic shell 2^{−j−1}≤D/(c_Γδ)<2^{−j} satisfy g_P≥c(θ_*), so by (I3) there are at most C(1+L) deep nodes in each shell and C_Lℓ in all. The other changes multiply α or β by <0.9; α,β ≥ 4ρ. The total cost of all changes and of all deep nodes is therefore ≤ C_Lℓ.
*Gap.* For the state at some time all former nodes x_j with |x_j−y|<c_Γδ satisfy: x_j∈S outside (−4α/5,4β/5); or shallow right with D≥4β/5; or shallow left with D≥4α/5; or deep with D≥M=max(α,β). Hence the estimate of Lemma 8(a) holds for E_J: in the first cone (vertex y+(m/4)e₀, say, axis −e₀, opening 2π−2ε₁, radius M/2) there is no point of E_J, since the shallow nodes on the side of the nearer end are seen from the vertex under an angle ≤ 3θ_*<ε₁ to e₀; the second cone lies outside P. So the counting for type (C) is unchanged. Result: **h_k(y) ≤ Cc₁^{1−p}T+C_Lℓ** if |x_k−y| ≤ c₁δ, x_k∈K.
Lemma 15(b) (end points of arcs) is unchanged.

### IV.4 Section II.7 (Lemma 15(a))
Corners of arcs: unchanged. Let v be a corner of P, ω=ω_v. For x∈int P∩D(v,c₀) let u=|x−v| and φ∈(0,ω) the angle between [v,x] and S; shallow near S: φ≤θ_*; shallow near S′: ω−φ≤θ_*; otherwise deep. For x shallow near S with u≥4β₀/5: with P₁=α₀/u, q=β₀/u: log|a′−x|−log u = ½log(1−2P₁cos(ω−φ)+P₁²) ≤ (1−c″)P₁ with c″>0 depending only on ω (same argument as in Lemma 12, uniformly for angles ≤ ω<π), and log|b−x|−log u ≤ −q cosφ. So c_v(x) ≤ (h/u)(1−c″−cosφ) ≤ −(c″/2)h/u if θ_* is small. Take c′:=min(c′ of Lemma 12, c″/2), K=8/c′. For one reference point b and δ ≤ β₀/K: |b−x| ≤ |y−x|, because u²+β₀²−2uβ₀cosφ ≤ (u−δ)² for u≥4β₀/5. Procedure: nodes on S∪S′ as before; shallow with u<4β₀/5 (resp. 4α₀/5): new reference point = shadow point on S (S′) near x; deep: if β₀>u (α₀>u), new b (a′) = shadow point on S (S′) at distance in [u/4,u/2] from v. k′ := largest index with |x_{k′}−v| ≤ max(4Kδ,16ρ); then α₀,β₀ ≥ max(Kδ,4ρ) throughout. Changes and deep nodes cost ≤ C_Lℓ in total as in IV.3; interior nodes with |x−v|≥c₀ are of type (C). All former nodes satisfy |x_j−v| ≥ (4/5)min(α₀,β₀,c₀), so Lemma 8(b) applies. Result: **Lemma 15(a) with |x_{k′}−v| ≤ max(4Kδ,16ρ) and C_Lℓ.**

### IV.5 Section II.8 (Lemma 16)
*Statement:* v a corner, y∈Γ, C_Iρ ≤ δ=|y−v| ≤ c₀/(200K), |x_k−v| ≤ 4Kδ (x_k∈K) ⇒ h_k(y) ≤ (1−c_I)Θ(16Kδ)+Cc_I T/I+Cδ^{1/2}T+C_{I,L}ℓ.
*Changes.* A₀:=Γ∖D(v,16Kδ), Q:=D̄(x_k,ϑδ) (x_k may be an interior node; on Q the mass is sent to x_k, where log|w_k(x_k)| ≥ log‖w_k‖−L). (E1)–(E4) hold for all nodes (Lemma 9; in (E3) g=0 near an interior x_k, and D(x_k,sδ) ⊂ D(x′,2sδ) with x′∈Γ if it meets Ω). New nodes: x_i∈Γ with |x_i−v|<16Kδ or x_i∈int P′ (any polygon P′) with |x_i−v|<64Kδ, provided R_i>ϑδ/2 and |x_i−t|>κδ for t∈F_{i+1}; their number is ≤ (CK/κ)². The lower bound for c_I and the start are unchanged ((∗) is used with all nodes; the discs D(x_j,1.5ρ) are disjoint).
*Costs of nodes that are not new:* as before if x_i∈A₀∪Q∪E_{i+1}. There remain the interior nodes x=x_i with |x−v|≥64Kδ. If x∈int P′ with v∉P′, then ∂P′⊂A₀ separates x from y, so E log|B_σ−x|=log|y−x|−g(y,∞). If x∈int P, v a corner of P, then E log|B_σ−x| ≤ log|y−x|+g_{ℂ∖A₀}(x,y). Let z₀∈P be the point of the axis of W_v at distance 32Kδ from v. *Claim:* g_{ℂ∖A₀}(x,y) ≤ Cg_P(x,z₀) for x∈int P, |x−v|≥64Kδ. Indeed both sides are, as functions of x, harmonic in P∖D̄(v,48Kδ) and vanish on ∂P outside this disc; on P∩∂D(v,48Kδ) the left side is ≤ C sin(πφ/ω) (it is bounded by C for 40Kδ ≤ |x−v| ≤ 56Kδ and vanishes on the two sides there), and the right side is ≥ c·sin(πφ/ω). By (I4) with z=z₀ (and |z₀−x_i| ≥ 32Kδ) the sum over all these nodes is ≤ C_Lℓ. Δ_Q is estimated as before, for all nodes. Δ_E: now the discs of E_{i+1} lie in D(v,65Kδ); for |x−v|≥128Kδ we have Δ_E ≤ Cκδ/|x−v|, and for |x−v|<128Kδ the density bound of III.5 on the circles ∂D(t′,2κδ) gives Δ_E ≤ 2√κ+C·P(B hits D(x,10√κδ) before A₀) ≤ C(I)/log(1/κ), wherever x lies.
*End:* IV.3. ∎

### IV.6 Conclusion
II.9 is unchanged (with 4K, 16K instead of K, 4K, and constants C_L); so T ≤ C_Lℓ ≤ C log n with C depending only on K, τ. Claims of Theorem 1′:
*1.* For z∈Γ as in II.10.
*2.* If x_k∈Γ, as before. Let x_k∈int P. If |x_k−y|<ρ/4 for some y∈Γ, then all other nodes have distance ≥ 2.5ρ from y and by (I5) log|w_n′(x_k)| = Σ_{j≠k}log|x_k−x_j| ≥ log|w°_{n,y}(y)|−C_Lℓ. Otherwise let w̃=w_n/(·−x_k); |w̃| ≥ |w_n| on ∂P and
 log‖w_n‖−log|w̃(x_k)| ≤ ∫_{∂P}(log‖w_n‖−log|w_n|)dω^P_{x_k}+Σ_{i∈I^P,i≠k}g_P(x_k,x_i) ≤ T°+C_Lℓ
by (∗) and (I4) (|x_i−x_k|≥3ρ).
*3.* As in II.10; the potential of ω_K is log cap K on K̂, so the nodes in int P cause no change. ∎

## Points that decide the validity (for a checker)
1. *Part I:* Lemma 3 (Σ_{m∈I}g_E(x_m,z) ≤ (2T+2)(1+|I|/|J|)) uses the number T itself, for the difference of two levels; no geometry enters. The gain is Lemma 5: (3) is the decrease of the potential Ψ_m, (4) is E X² ≤ (1+8h/λ₀)E X with q_i(y) ≤ 2q_m(y) inside one dyadic class. Then T ≤ C(l²√T+l³) and T<∞.
2. *Part II, local phase (Lemma 14):* the number of nodes off the side S that come while the gap at y is (−α,β) is controlled by the gap lemma, Lemma 8(a) and Lemma 9; the sum over the chain of dyadic states converges geometrically because of p<1, κ_v<1 and s₁<1+p. Convexity of the corners is used in κ_v<1 and in Lemma 12 (ω_v<π).
3. *Part II, corners (Lemma 16):* the loss terms must be small compared with c_I ≈ 1/I, not only compared with 1. This is why c₁=2^{−I/8} is chosen after I and why (E3), (E4) are needed. In the general case (III.7) this is replaced by Lemma 18 and the dichotomy.
4. Order of the constants in Part II: geometry (c₀, c_Γ, ε₁, p, s₁, κ_v), then C₃ (hence ε, ℓ), then I, c₁=2^{−I/8}, κ(I), r₁(I), r₀(I,r₁), and at the end n: all bounds are T ≤ ½T+C(I)ℓ for every n.

Final version: Tuesday 29 December 2026, evening PT.
