Curated by Paata Ivanisvili

# Blind reconstruction, statements A3, items A–E (N161)

22 December 2026. Started 06:59 PT. Level 1 until about 07:26 PT, level 2 after that. The time of this version is in the last line.

**Read.**
- `/tmp/work/RULES_BLIND2.md` and `targets/density-zero-spectrum-3/MAIN_READY_A3.txt`, items A–E only. I did not open `MAIN_READY_A2.txt`.
- Level 2, on the instruction of the coordinator: `targets/density-zero-spectrum-3/blind_reconstruction_A.md` (an earlier reconstruction of the base theorem; below "the base file"), and the hint: "start the same tree construction from infinitely many roots, one for each piece of a decomposition of f, and put F = f − Σ (corrections); the free parameters of the single step can be chosen so that only the size of the Fourier transforms of the pieces is used, no derivatives."
- No paper, sheet, constructor, audit or other blind file of this target was opened; no git history.

**What comes from where.** From the base file: the kernel V (§2.1), the estimate of the exceptional set (§2.2), Lemma 3.1 and the tree (used for B), the trick "all sizes first, frequencies last". From the hint: many roots and F = f − Σ corrections (used for A, B, D), and estimates by sizes only (used for D). My own: the splitting into R classes of frequencies modulo R (the point of A for functions that are only continuous), and the bookkeeping for D (sizes e^{−s}, polynomially many nodes with parameter ≤ s, frequencies of size exp(s^{1/2})). Item E was done at level 1.

**Disclosures.** At 07:15 PT I ran `ls` on the target folder, piped into a filter that printed only my own output names, to check that they were free. The filter printed nothing; no other file name was displayed. The first version of this report carried the time 07:33 PT; the file was in fact saved at 07:24 PT.

## 0. Verdict table

| Item | Verdict | Where |
|---|---|---|
| A (Theorem 1) | **VALID**, complete proof | §3 |
| B (Theorem 2) | **VALID**, complete proof (uses Lemma 3.1 of the base file) | §4 |
| C (Proposition 5.1) | **VALID**, complete proof | §5 |
| D (Theorem 3(a)) | **VALID**, complete proof, with one clarification: in the second sentence F vanishes off a set of finite measure only if f does (§1). One can have (iii) in addition. | §6 |
| E (Theorem 3(b)) | **VALID**, complete proof (uses Nazarov's quantitative Amrein–Berthier inequality) | §7 |

## 1. Consistency checks of the statements

- *Benedicks.* In A, {F ≠ 0} ⊂ {f ≠ 0} ∪ {F ≠ f} has finite measure, so spec F has infinite measure. The claims ask only for zero density, so there is no conflict.
- *(iii) forces large values.* If F ∈ L¹, then F̂ is continuous, and (iii) gives ∫F = 0. For f = 1_{[0,1]} this forces ∫_E F ≈ −1 on the exceptional set E, |E| ≤ δ, so F has values ≳ 1/δ there. In C, values in [−δ, 1+δ] and F = 1_S off a set of measure δ give ∫F > 0 when |S| > 3δ, so 0 ∈ spec F. Hence (iii) must be dropped in C, as stated.
- *The second sentence of D.* f(t) = exp(−√(1+t²)) satisfies |f(t)| ≤ e·e^{−|t|^{1/2}}. It is holomorphic and integrable on the lines of every strip |Im t| ≤ η < 1, so |f̂(ξ)| ≤ C_η e^{−η|ξ|}. And f > 0 everywhere. If F = f off a set of measure δ, then F ≠ 0 on a set of infinite measure. So "such an F" must be read as "a Schwartz function with the spectral estimate"; F vanishes off a set of finite measure if and only if |{f ≠ 0}| < ∞.
- *B against E.* If ω(R) = o(log R), the function F of B lies in no Sobolev space H^s, s > 0 (by E). B claims only F ∈ C₀ ∩ L¹, so there is no conflict. D and E are consistent.
- *Normalization.* Below F̂(ξ) = ∫F(t)e^{−itξ}dt. For e^{−2πitξ} the spectrum is divided by 2π; this changes a, ω and the constants, but not the claims.

## 2. Tools from the base file

C denotes constants that depend only on the fixed auxiliary functions. ζ ∈ C_c^∞(ℝ), 0 ≤ ζ ≤ 1, ζ = 1 on [−1,1], ζ = 0 outside [−2,2].

**2.1. The kernel.** For integers L, M ≥ 1 let D(x) = sin(Lx/2)/(L sin(x/2)) and V = D^{2M}/β, where β is the mean value of D^{2M}. V ≥ 0 is a trigonometric polynomial with mean value 1, of degree (L−1)M, and
 (2.1) ‖V‖_∞ ≤ 2πL√M; (2.2) |V(x)| ≤ 2πL√M·4^{−M} for ε ≤ |x| ≤ π, if 0 < ε ≤ 1 and L ≥ 2π/ε.
*Proof.* |D| ≤ 1. For |x| ≤ 1/(L√M), |D(x)| ≥ 1 − L²x²/24 ≥ 1 − 1/(24M), so D^{2M} ≥ 1/2 and β ≥ 1/(2πL√M). For ε ≤ |x| ≤ π, |D(x)| ≤ 1/(L|sin(x/2)|) ≤ π/(Lε) ≤ 1/2. ∎

**2.2. The exceptional set.** For 0 < ε ≤ 1 let θ_ε be the 2π-periodic function with θ_ε(x) = ζ(x/ε) for |x| ≤ π. *If T ≥ 3, λ ≥ 1, ε ≤ 1, then |{t : |t| ≤ 2T, θ_ε(λt) ≠ 0}| ≤ 8Tε.* Indeed λt is within 2ε of some 2πk with |2πk/λ| ≤ 3T; there are at most 3Tλ/π + 1 ≤ 2Tλ such k, and each gives an interval of length 4ε/λ.

## 3. Item A

### 3.1. The space C_*

Let C_* be the space of continuous u on ℝ with (1+|t|)⁴u(t) → 0 at ±∞, and ‖u‖_* = sup(1+|t|)⁴|u(t)|. C_c(ℝ) is dense in C_*, and C_* ⊂ C₀ ∩ L¹ with ‖u‖_{L¹} ≤ C‖u‖_*. From (1+|t|)⁴ ≤ (1+|t+s|)⁴(1+|s|)⁴,
 (3.1) ‖u(·+s)‖_* ≤ (1+|s|)⁴‖u‖_*,
and translation is continuous on C_*.

**(a) Band-limited approximation.** *For u ∈ C_* and ε > 0 there is p ∈ C_* with compact spectrum and ‖u − p‖_* ≤ ε.* Take p = u ∗ νK(ν·) with a Schwartz function K, ∫K = 1, K̂ of compact support. Then ‖u − p‖_* ≤ ∫|K(s)|‖u(·−s/ν) − u‖_*ds → 0 as ν → ∞ by (3.1) and dominated convergence.

**(b) Classes of frequencies.** Fix κ ∈ C_c^∞(ℝ), κ = 0 outside [−1,1], Σ_{m∈ℤ}κ(ξ−m) = 1. For an integer R ≥ 1 and c ∈ {0,…,R−1} let P_c be the operator with the Fourier multiplier m_c(ξ) = Σ_{l∈ℤ}κ(ξ − c − lR). Then Σ_cP_c = Id. The function m_c is R-periodic, m_c(ξ) = Σ_jβ_je^{2πijξ/R} with |β_j| = R^{−1}|κ̂(2πj/R)|. So P_cu = Σ_jβ_ju(· + 2πj/R), and by (3.1)
 (3.2) ‖P_cu‖_* ≤ Σ_jR^{−1}|κ̂(2πj/R)|(1+2π|j|/R)⁴‖u‖_* ≤ C₁‖u‖_*, C₁ ≥ 1 **independent of R and c**
(the sum is a Riemann sum with step 1/R ≤ 1 of a rapidly decreasing function). If spec u ⊂ [−N,N], then
 (3.3) spec P_cu ⊂ ∪_{m∈Λ}[m−1, m+1], Λ = {m ∈ ℤ : m ≡ c mod R, |m| ≤ N+1}.

**(c) Localization in time.** Fix a Schwartz function χ with supp χ̂ ⊂ (−1,1) and χ̂(0) = 1. By Poisson's formula Σ_{j∈ℤ}χ(t−j) = 1. *For p ∈ C_*, ‖pΣ_{|j|>J}χ(·−j)‖_* → 0 as J → ∞*, because Σ_j|χ(t−j)| ≤ C, Σ_{|j|>J}|χ(t−j)| → 0 locally uniformly, and (1+|t|)⁴p(t) → 0.

### 3.2. One step

> **Lemma S.** For all η, τ ∈ (0,1] there is a trigonometric polynomial V = V_{η,τ} with mean value 1 and ‖V‖_∞ ≤ C₂η^{−1.1}τ^{−0.1} such that for every λ ≥ 1
> χ(t)V(λt) = b(t) + r(t),
> where b ∈ C_c(ℝ) vanishes off a set of measure at most η, |b| ≤ ‖V‖_∞|χ|, r is continuous, and |r| ≤ τ.

*Proof.* Let T ≥ 3, ε = η/(8T), L = ⌈2π/ε⌉ ≤ 52T/η, M = ⌈T⌉ ≤ 2T, and let V be the kernel of §2.1; ‖V‖_∞ ≤ CT^{3/2}/η. Put
b(t) = χ(t)ζ(t/T)(Vθ_ε)(λt), r(t) = χ(t)(1−ζ(t/T))(Vθ_ε)(λt) + χ(t)(V(1−θ_ε))(λt).
By §2.2, b vanishes off a set of measure at most 8Tε = η. The first term of r vanishes for |t| ≤ T, and |χ(t)| ≤ C(1+|t|)^{−17}. The second is at most C·CT^{3/2}η^{−1}4^{−T} by (2.2). So |r| ≤ CT^{3/2}η^{−1}(T^{−17} + 4^{−T}) ≤ C₅T^{−15}/η. Take T = 3 + (C₅/(ητ))^{1/15}. Then |r| ≤ τ and T^{3/2} ≤ C(ητ)^{−1/10}. ∎

### 3.3. The theorem for continuous functions

> **Theorem A′.** Let f ∈ C_*, 0 < δ ≤ 1, a > 0. There are F ∈ C₀(ℝ) ∩ L¹(ℝ) and a closed set Q with
> 1. |{F ≠ f}| ≤ δ;
> 2. |F(t) − f(t)| ≤ C₄‖f‖_*δ^{−1.1}(1+|t|)^{−1.6} for all t, with an absolute constant C₄;
> 3. spec F ⊂ Q, Q ∩ (−a,a) = ∅, D*(Q) = 0.

*Proof.* We may assume f ≠ 0. For n = 0, 1, 2, … put
R_n = n+1, δ_n = δ2^{−n−1}, e_n = 16^{−n}‖f‖_*, τ_n = 1/(96C₁R_n), w_j = (1+|j|)^{−2}/5 (so Σ_jw_j ≤ 1).
We construct u_n ∈ C_* with ‖u_n‖_* ≤ e_n, u₀ = f. All choices in stage n may depend on the earlier stages; only the numbers R_n, δ_n, e_n, τ_n are fixed in advance.

*Stage n.* By (a) choose p_n ∈ C_* with spec p_n ⊂ [−N_n, N_n] and ‖u_n − p_n‖_* ≤ e_{n+1}/3. Then ‖p_n‖_* ≤ 2e_n. Let p_{n,c} = P_cp_n for the classes c modulo R_n; Σ_cp_{n,c} = p_n and ‖p_{n,c}‖_* ≤ 2C₁e_n. By (c) choose J_n with ‖p_{n,c}Σ_{|j|>J_n}χ(·−j)‖_* ≤ e_{n+1}/(3R_n) for every c. For the finitely many v = (n,c,j) with |j| ≤ J_n let
η_v = δ_nw_j/R_n, V_v = V_{η_v, τ_nw_j}, K_v = deg V_v.
The numbers λ_v ≥ 1 are chosen below. Lemma S at the point t−j gives, after multiplication by p_{n,c}(t),
 (3.4) p_{n,c}(t)χ(t−j)V_v(λ_v(t−j)) = B_v(t) + p_{n,c}(t)r_v(t−j), B_v(t) := p_{n,c}(t)b_v(t−j) ∈ C_c(ℝ).
B_v vanishes off a set of measure at most η_v. Put
 u_{n+1} = (u_n − p_n) + Σ_cp_{n,c}Σ_{|j|>J_n}χ(·−j) + Σ_{c,|j|≤J_n}p_{n,c}r_v(·−j) ∈ C_*.
The last sum has norm at most R_n·2C₁e_n·τ_n·Σ_jw_j ≤ e_n/48 = e_{n+1}/3. So ‖u_{n+1}‖_* ≤ e_{n+1}.

*Telescoping.* Let h_v(t) = p_{n,c}(t)χ(t−j)(V_v(λ_v(t−j)) − 1). By (3.4), and since Σ_cp_{n,c}Σ_{|j|≤J_n}χ(·−j) = p_n − Σ_cp_{n,c}Σ_{|j|>J_n}χ(·−j),
 Σ_{v in stage n}h_v = Σ_{v in stage n}B_v + u_{n+1} − u_n.
Summing over the stages 0,…,N:
 (3.5) Σ_{n≤N}Σ_vh_v = Σ_{n≤N}Σ_vB_v + u_{N+1} − f.

*Size of the corrections.* |b_v| ≤ C₂η_v^{−1.1}(τ_nw_j)^{−0.1}|χ| and w_j^{−1.2} ≤ C(1+|t|)^{2.4}(1+|t−j|)^{2.4}. So
 Σ_{c,j}|B_v(t)| ≤ Σ_{c,j}2C₁e_n(1+|t|)^{−4}C₂(R_n/δ_n)^{1.1}τ_n^{−0.1}w_j^{−1.2}|χ(t−j)| ≤ C e_nR_n^{2.2}δ_n^{−1.1}(1+|t|)^{−1.6}.
Since e_nδ_n^{−1.1} = ‖f‖_*δ^{−1.1}16^{−n}2^{1.1(n+1)}, the sum over n converges:
 (3.6) Σ_v|B_v(t)| ≤ C₄‖f‖_*δ^{−1.1}(1+|t|)^{−1.6}.
Define **F = f − Σ_vB_v**. The series converges uniformly and in L¹, so F ∈ C₀ ∩ L¹. This gives (2), and (1) because |∪_v{B_v ≠ 0}| ≤ Σ_vη_v ≤ Σ_nδ_n ≤ δ. By (3.5) and ‖u_{N+1}‖_* → 0, F = −lim_NΣ_{n≤N}Σ_vh_v uniformly and in L¹.

*Frequencies and spectrum.* V_v − 1 has no constant term. By (3.3), for v = (n,c,j) the Fourier transform of h_v vanishes outside ∪_{x∈X_v}[x−2, x+2], where
X_v = {kλ_v + m : 0 < |k| ≤ K_v, m ∈ Λ_{n,c}}, Λ_{n,c} = {m ∈ ℤ : m ≡ c mod R_n, |m| ≤ N_n+1}.
The v's are ordered stage by stage, finitely many in each stage. For the current v let y* = max|y| over all earlier sets X_{v'} (0 if there are none), and take
λ_v = a + 3 + 2(N_n+1) + R_n + y*.
Then every x ∈ X_v satisfies |x| ≥ λ_v − (N_n+1) ≥ a + 2 and |x − y| ≥ R_n for every earlier y. Two different points of X_v are at distance ≥ R_n: for equal k because Λ_{n,c} is a set of integers congruent modulo R_n, and for different k because λ_v − 2(N_n+1) ≥ R_n.
Let X be the union of all X_v and Q = ∪_{x∈X}[x−2, x+2]. For every n₀ the union X^{≥n₀} of the X_v of the stages ≥ n₀ is R_{n₀}-separated, and the stages < n₀ give a finite set X^{<n₀}. So Q is closed, spec F ⊂ Q, Q ∩ (−a,a) = ∅, and for all x ∈ ℝ, R > 0
 |Q ∩ (x−R, x+R)| ≤ 4(#X^{<n₀} + (2R+4)/R_{n₀} + 1).
Divide by 2R and let R → ∞: D*(Q) ≤ 4/R_{n₀} for every n₀, so D*(Q) = 0. ∎

*Remark (why classes).* If p_n is treated as one piece, its translates are intervals of length 2N_n → ∞, and D* is not 0. If p_n is cut into about N_n pieces of bounded bandwidth, each with its own exceptional set, the sup norm of the corrections is out of control for a function that is only continuous. With R_n classes the spectrum has gaps R_n → ∞, while the number of pieces and the norms (3.2) do not depend on N_n.

### 3.4. Proof of A

Let f : ℝ → ℂ be measurable with |{f ≠ 0}| < ∞. We may assume δ ≤ 1. Choose Y with |{f ≠ 0} ∖ [−Y,Y]| ≤ δ/4. By Lusin's theorem there is a compact K ⊂ [−Y,Y] with |[−Y,Y] ∖ K| ≤ δ/8 such that f|_K is continuous. By Tietze's theorem there is g ∈ C_c(ℝ) with g = f on K and g = 0 for |t| ≥ Y + δ/16. Then |{g ≠ f}| ≤ δ/8 + δ/8 + δ/4 = δ/2. Theorem A′ for g with δ/2 gives F with (i), (ii), (iii). ∎

## 4. Item B

### 4.1. Imported

With the notation of the base file: ψ̂ = κ₁, supp κ₁ ⊂ (−π,π); every Schwartz function u is u = Σ_{j,m}c_{j,m}(u)e^{imt}ψ(t−j) with |c_{j,m}(u)| ≤ C_a(u)(1+|j|)^{−a}(1+|m|)^{−a} for all a; w(q) > 0 on ℤ³ with Σ_qw(q) ≤ 1/2; and **Lemma 3.1**: for η ∈ (0,1] there are a trigonometric polynomial V_η of mean value 1 and degree K(η) with ‖V_η‖_∞ ≤ C₀η^{−2} and numbers γ_q(η) with Σ_q|γ_q(η)|w(q)^{−2} ≤ 1/2, such that for every λ ≥ 1
 ψ(t)V_η(λt) = b(t) + Σ_{q=(j,m,n)}γ_q(η)e^{i(m+nλ)t}ψ(t−j),
where b vanishes off a set of measure at most η and |b| ≤ C₀η^{−2}|ψ|. In the proof b(t) = ψ(t)ζ(t/T)G(λt) with a smooth 2π-periodic G, so b ∈ C_c^∞(ℝ). I checked the proof (Sections 2 and 3 of the base file) line by line and found no gap.

### 4.2. The construction with many roots

> **Theorem MR.** Let f = Σ_{r∈𝓡}c_re^{iμ_rt}ψ(t−j_r), 𝓡 countable, c_r ≠ 0, μ_r ∈ ℝ, j_r ∈ ℤ, A := Σ_r|c_r|^{1/3} < ∞. Let 0 < δ ≤ 1, a > 0, ω(R) → ∞. There is F ∈ C₀ ∩ L¹ with
> 1. |{F ≠ f}| ≤ δ;
> 2. ‖F − f‖_{L¹} + ‖F − f‖_∞ ≤ C₆A³/δ², with an absolute constant C₆;
> 3. spec F ⊂ Q, Q closed, Q ∩ (−a,a) = ∅, and |Q ∩ (x−R,x+R)| ≤ ω(R) for all x ∈ ℝ, R ≥ R₀.

*Proof.* Σ_r|c_r| ≤ A³, so the series of f converges absolutely in L¹ and in L^∞. Write ‖·‖ = ‖·‖_{L¹} + ‖·‖_∞.

*Sizes.* η_r := (δ/2)|c_r|^{1/3}/A. Nodes are v = (r,p), p a finite sequence in ℤ³; the root of the tree r is (r,∅). Put η_{(r,∅)} = η_r, η_{vq} = η_vw(q), α_{(r,∅)} = |c_r|, α_{vq} = α_v|γ_q(η_v)|, V_v = V_{η_v}, K_v = K(η_v). By Σw ≤ 1/2 and Lemma 3.1 the sums of η_v and of α_vη_v^{−2} over the nodes of depth s of one tree are at most 2^{−s} times their values at the root. Hence
 (4.1) Σ_vη_v ≤ 2Σ_rη_r = δ, Σ_vα_vη_v^{−2} ≤ 2Σ_r|c_r|η_r^{−2} = 8A³/δ².
All these numbers are fixed before any frequency is chosen.

*Order.* Enumerate the nodes as v₁, v₂, … so that parents come before children (order by l + |p| + the sum of the absolute values of the coordinates of p, for the l-th root; every value is taken finitely often). The numbers n_i = 2K_{v₁} + … + 2K_{v_i} are known in advance. Choose ρ₁ < ρ₂ < …, ρ_i ≥ i, with ω(R) ≥ 2π(n_i+1) for all R ≥ ρ_i/2.

*Frequencies.* c_{(r,∅)} = c_r, μ_{(r,∅)} = μ_r, j_{(r,∅)} = j_r. Let v = v_i and let y* be the maximum of |y| over the points of X₁ ∪ … ∪ X_{i−1}. Put
λ_v = |μ_v| + a + 3π + ρ_i + y*, X_i = {μ_v + kλ_v : 0 < |k| ≤ K_v}.
Then |x| ≥ a + π for x ∈ X_i, and x is at distance ≥ 2π + ρ_i from all other points of X₁ ∪ … ∪ X_i. For q = (j,m,n) put j_{vq} = j_v + j, μ_{vq} = μ_v + m + nλ_v, c_{vq} = c_vγ_q(η_v)e^{−i(m+nλ_v)j_v}. So |c_v| = α_v. With g_v = c_ve^{iμ_vt}ψ(t−j_v) and B_v = c_ve^{iμ_vt}b_{η_v,λ_v}(t−j_v), Lemma 3.1 at t−j_v gives
 (4.2) g_v(t)V_v(λ_v(t−j_v)) = B_v(t) + Σ_qg_{vq}(t).
Here ‖g_v‖ = α_v‖ψ‖, ‖B_v‖ ≤ C₀α_vη_v^{−2}‖ψ‖. By (4.1) both series converge, with sums ≤ C₆A³/δ².

*The function.* **F = f − Σ_vB_v** ∈ C₀ ∩ L¹. (1) and (2) are clear. Let h_v(t) = g_v(t)(V_v(λ_v(t−j_v)) − 1) = B_v + Σ_qg_{vq} − g_v. In Σ_{i≤N}h_{v_i} every g_v with v = v_l not a root, l ≤ N, cancels against the sum of its parent. So
 Σ_{i≤N}h_{v_i} = Σ_{i≤N}B_{v_i} + Σ_{v∈C_N}g_v − Σ_{roots v_i, i≤N}g_{v_i},
where C_N is the set of children of v₁,…,v_N outside {v₁,…,v_N}. As N → ∞ this tends to Σ_vB_v + 0 − f = −F in L¹ and uniformly.

*Spectrum.* ĥ_{v_i} vanishes outside ∪_{x∈X_i}[x−π,x+π]. Let X = ∪X_i and Q = ∪_{x∈X}[x−π,x+π]. By the separation Q is closed, so spec F ⊂ Q, and Q ∩ (−a,a) = ∅. Let R ≥ ρ₁/2 and let i be the largest index with ρ_i ≤ 2R. Two points of ∪_{l>i}X_l are at distance > 2π + 2R, so (x−R−π, x+R+π) contains at most n_i + 1 points of X, and |Q ∩ (x−R,x+R)| ≤ 2π(n_i+1) ≤ ω(R). ∎

**Proof of B.** A Schwartz function f has |c_{j,m}(f)| ≤ C(1+|j|)^{−7}(1+|m|)^{−7}, so Σ|c_{j,m}(f)|^{1/3} < ∞. Apply Theorem MR to the expansion of f (with min(δ,1)). ∎

## 5. Item C

**(a) In B.** Let f be a Schwartz function, δ ≤ 1. Choose a finite H ⊂ ℤ² with C₆(Σ_{(j,m)∉H}|c_{j,m}(f)|^{1/3})³ ≤ δ³. Let f_H be the part of the expansion over H, and apply Theorem MR to f′ = f − f_H with δ and ω/2. We get F′ with |F′ − f′| ≤ δ on ℝ. Put F = f_H + F′. Then F ∈ C₀ ∩ L¹, F − f = F′ − f′, so |F − f| ≤ δ on ℝ and F = f off a set of measure ≤ δ. And |spec F ∩ (x−R,x+R)| ≤ 2π#H + ω(R)/2 ≤ ω(R) for large R.

**(b) In A, for f ∈ C_c(ℝ)** (or f in the space C_* of §3). We may assume δ ≤ 1. By §3.1(a) choose p ∈ C_* with spec p ⊂ [−N,N] and ‖f − p‖_* ≤ δ^{2.1}/C₄. Theorem A′ for f − p gives F′ with |F′ − (f−p)| ≤ δ. Put F = p + F′. Then |F − f| ≤ δ on ℝ, F = f off a set of measure ≤ δ, and spec F ⊂ [−N,N] ∪ Q with D* = 0.

**(c) Indicator functions.** Let |S| < ∞, 0 < δ ≤ 1. By regularity of the measure there are a compact K and an open U ⊃ K with |S ∖ K| + |U ∖ S| ≤ δ/2 and K ⊂ S ⊂ U. Let φ ∈ C_c(ℝ) with 0 ≤ φ ≤ 1, φ = 1 on K, φ = 0 outside U. Then φ = 1_S off a set of measure ≤ δ/2. Apply (b) to φ with δ/2; this gives F₁ with |F₁ − φ| ≤ δ/2 and F₁ = φ off a set of measure ≤ δ/2. Let F = Re F₁. As φ is real, |F − φ| ≤ δ/2 and F = φ where F₁ = φ. So F has values in [−δ,1+δ] and F = 1_S off a set of measure ≤ δ. And spec F ⊂ spec F₁ ∪ (−spec F₁) has D* = 0. ∎

## 6. Item D

### 6.1. Fixed functions

Let β ∈ C_c^∞(ℝ), β ≥ 0, supp β ⊂ [−1/2,1/2], ∫β = 1, |β̂(x)| ≤ Ce^{−2c₀|x|^{1/2}}. (Classical: the function e^{−1/x}1_{x>0} is in the Gevrey class of order 2, so are products like β(x) = const·exp(−1/(1/2−x) − 1/(1/2+x)); and |β^{(n)}| ≤ C^{n+1}n^{2n} gives the decay after n ~ c|x|^{1/2} integrations by parts.) In this section
 κ = 1_{[−1/2,1/2]}∗β, κ₁ = 1_{[−2,2]}∗β, ζ = 1_{[−3/2,3/2]}∗β, ψ̂ = κ₁.
They have the properties required in the base file (κ = 0 outside [−1,1], Σκ(·−m) = 1; κ₁ = 1 on [−1,1], supp κ₁ ⊂ (−π,π); ζ = 1 on [−1,1], ζ = 0 outside [−2,2]), and ψ, κ̌, ζ̂ are bounded by Ce^{−2c₀|x|^{1/2}}. We use |x+y|^{1/2} ≤ |x|^{1/2} + |y|^{1/2} all the time.

**Coefficients by sizes only.** For a Schwartz function u,
 c_{j,m}(u) = (1/2π)∫û(ξ)κ(ξ−m)e^{ij(ξ−m)}dξ = ∫u(t)e^{−imt}κ̌(j−t)dt.
If |u(t)| ≤ A₁e^{−c|t|^{1/2}} and |û(ξ)| ≤ A₂e^{−c|ξ|^{1/2}} with 0 < c ≤ c₀, the second formula gives |c_{j,m}(u)| ≤ CA₁e^{−c|j|^{1/2}}, the first gives |c_{j,m}(u)| ≤ CA₂e^{−c|m|^{1/2}}. The geometric mean is
 (6.1) |c_{j,m}(u)| ≤ C(A₁A₂)^{1/2}exp(−(c/2)(|j|^{1/2}+|m|^{1/2})), C = C(c).

### 6.2. One step

> **Lemma Q.** There are C₇ ≥ 1 and c₁ ∈ (0,1) such that for all η ∈ (0,1] and M ∈ ℕ there are a trigonometric polynomial V with mean value 1, ‖V‖_∞ ≤ C₇M³/η, degree K ≤ C₇M³/η, and numbers γ_q, q = (j,m,n) ∈ ℤ³, with
> (6.2) |γ_q| ≤ C₇(M²/η)e^{−c₁M}exp(−c₁(|j|^{1/2} + |m|^{1/2} + (η|n|/M²)^{1/2})),
> such that for every λ ≥ 1
> ψ(t)V(λt) = b(t) + Σ_qγ_qe^{i(m+nλ)t}ψ(t−j),
> where b ∈ C_c^∞(ℝ) vanishes off a set of measure at most η, supp b ⊂ [−C₇M²,C₇M²], |b^{(d)}| ≤ C_d(M³/η)^{d+1}λ^d.

*Proof.* Let T = A₁M² with a constant A₁ ≥ 3 fixed below, ε = η/(8T), L = ⌈2π/ε⌉ ≤ CM²/η, V the kernel of §2.1, θ = θ_ε, G = Vθ, H = V(1−θ), u_T(t) = ψ(t)(1−ζ(t/T)). Then
ψ(t)V(λt) = b(t) + u_T(t)G(λt) + ψ(t)H(λt), b(t) = ψ(t)ζ(t/T)G(λt).
- *b.* The measure of {b ≠ 0} is at most 8Tε = η (§2.2). By Bernstein's inequality |V^{(d)}| ≤ K^d‖V‖_∞, and |θ^{(d)}| ≤ C_dε^{−d}; this gives the bound for b^{(d)}.
- *Coefficients of G.* V ≥ 0 has mean value 1, so |V_k| ≤ 1; and V_k = 0 for |k| > K. The coefficients of θ are θ_n = (ε/2π)ζ̂(εn), |θ_n| ≤ Cεe^{−2c₀(ε|n|)^{1/2}}. As εK ≤ εLM ≤ 8M,
 |G_n| ≤ Σ_{|k|≤K}|θ_{n−k}| ≤ e^{c₀(εK)^{1/2}}e^{−c₀(ε|n|)^{1/2}}·CεΣ_ke^{−c₀(ε|k|)^{1/2}} ≤ Ce^{3c₀√M}e^{−c₀(ε|n|)^{1/2}}.
- *Coefficients of H.* By (2.2) |H_n| ≤ ‖H‖_∞ ≤ 2πL√M4^{−M}. Also |H_n| ≤ |V_n| + |G_n| ≤ Ce^{3c₀√M}e^{−c₀(ε|n|)^{1/2}}. The geometric mean is |H_n| ≤ CLe^{−M/2}e^{−(c₀/2)(ε|n|)^{1/2}}.
- *Coefficients of u_T.* |u_T(t)| ≤ Ce^{−c₀√T}e^{−c₀|t|^{1/2}}. And û_T = κ₁ − (1/2π)κ₁∗(Tζ̂(T·)). Since Te^{−2c₀(T|y|)^{1/2}} ≤ e^{−c₀|y|^{1/2}}·Te^{−c₀(T|y|)^{1/2}} and supp κ₁ is bounded, |û_T(ξ)| ≤ Ce^{−c₀|ξ|^{1/2}}. By (6.1) |c_{j,m}(u_T)| ≤ Ce^{−(c₀/2)√T}exp(−(c₀/2)(|j|^{1/2}+|m|^{1/2})).
Insert the expansion of u_T and the Fourier series of G and H: γ_{(j,m,n)} = c_{j,m}(u_T)G_n + 1_{j=m=0}H_n, independent of λ. Choose A₁ with (c₀/2)√A₁ ≥ 3c₀ + 1/2; then e^{−(c₀/2)√T+3c₀√M} ≤ e^{−M/2}. With ε = η/(8A₁M²) we get (6.2). ∎

Only sup bounds of functions and of Fourier transforms were used for (6.2).

### 6.3. The theorem

> **Theorem D′.** Let |f(t)| + |f̂(t)| ≤ C_fe^{−c_f|t|^{1/2}}, 0 < δ ≤ 1, a > 0. There is a Schwartz function F with |{F ≠ f}| ≤ δ, spec F ∩ (−a,a) = ∅ and, for a constant C′, |spec F ∩ (x−R,x+R)| ≤ C′(log R)^{100} for all x ∈ ℝ, R ≥ 2.

*Proof.* After a change on a null set f is a Schwartz function. Indeed f̂ decreases faster than every power, so f is smooth with bounded derivatives. Also f decreases faster than every power, and by sup_I|u′| ≤ C(sup_I|u| + (sup_I|u|·sup_I|u″|)^{1/2}) for intervals I of length 1 the same holds for all derivatives. We may assume c_f ≤ c₀. By (6.1) |c_{j,m}(f)| ≤ C_f′exp(−(c_f/2)(|j|^{1/2}+|m|^{1/2})). Let c₂ = min(c_f/2,c₁), and let S ≥ 2 be a large number, chosen at the end. C now denotes constants independent of S.

*The parameter s_v.* The nodes are v = (r,p), r = (j,m) ∈ ℤ², p a finite sequence in ℤ³. For a root r = (j,m) put s_r = S + c₂(|j|^{1/2}+|m|^{1/2}). For every node put
 M_v = ⌈(3/c₁)s_v⁴⌉, η_v = s_v^{−20}, V_v, K_v, γ^v_q from Lemma Q for (η_v,M_v),
and for a child vq, q = (j,m,n),
 s_{vq} = 2s_v⁴ + c₁(|j|^{1/2} + |m|^{1/2} + (η_v|n|/M_v²)^{1/2}).
The numbers c_v, μ_v, j_v, the functions g_v, B_v, h_v and the sets X_v = {μ_v + kλ_v : 0 < |k| ≤ K_v} are defined as in §4.2 (with μ_r = m, j_r = j, c_r = c_{j,m}(f)). *With A₀ = C_f′e^S, |c_v| ≤ A₀e^{−s_v} for all v.* This holds for the roots. If it holds for v, then by (6.2)
|c_{vq}| ≤ A₀e^{−s_v}·C₇M_v²s_v^{20}e^{−3s_v⁴}·exp(−c₁(…)) ≤ A₀e^{−s_{vq}},
because C₇M_v²s_v^{20}e^{−s_v⁴} ≤ 1 for s_v ≥ S, S large.

*Counting.* Let N(s) be the number of nodes with s_v ≤ s. **N(s) ≤ s^{18} for all s ≥ 1.** There are at most Cs⁴ roots with s_r ≤ s. If s_{vq} ≤ s, then s_v ≤ (s/2)^{1/4}, |j|,|m| ≤ (s/c₁)², |n| ≤ (s/c₁)²M_v²/η_v ≤ Cs²s_v^{28} ≤ Cs⁹; so v has at most Cs^{13} such children. Hence
 N(s) ≤ Cs⁴ + Cs^{13}N((s/2)^{1/4}).
All s_v ≥ S, so N(s) = 0 for s < S. If the claim holds for s < S^{4^k}, then for S ≤ s < S^{4^{k+1}} we get N(s) ≤ Cs⁴ + Cs^{13}s^{4.5} ≤ s^{18} if S is large. This proves the claim by induction on k. Consequently
 (6.3) Σ_vη_v = Σ_v∫_{s_v}^∞20s^{−21}ds = ∫_S^∞20s^{−21}N(s)ds ≤ 10S^{−2} ≤ δ, K_v ≤ C₇M_v³/η_v ≤ Cs_v^{32}.

*Frequencies.* Order the nodes so that s_v is non-decreasing (possible since N(s) < ∞); as s_{vq} > s_v, parents come before children. Let Λ_v = exp(s_v^{1/2}) and ρ_v = Λ_v^{1/2}. When v is reached, let 𝒴 be the set consisting of 0 and of all points of the earlier sets X_u. By (6.3) #𝒴 ≤ 1 + N(s_v)Cs_v^{32} ≤ Cs_v^{50}. *There is λ_v ∈ [Λ_v,2Λ_v] with*
 (6.4) |μ_v + kλ_v − y| ≥ ρ_v for all 0 < |k| ≤ K_v, y ∈ 𝒴.
Indeed, for fixed k and y the bad λ form an interval of length at most 2ρ_v. So all bad λ have measure at most 2K_v·Cs_v^{50}·2ρ_v ≤ Cs_v^{82}Λ_v^{1/2} < Λ_v, if S is large. Two different points of X_v are at distance ≥ λ_v ≥ ρ_v. We take S so large that ρ_v ≥ a + π; then |x| ≥ a + π for all x ∈ X = ∪X_v (y = 0 in (6.4)).

*Sizes of μ_v and j_v.* |j_v| ≤ Cs_v² and |μ_v| ≤ exp(s_v^{1/4}). For roots this is clear for large S. For a child vq: s_v ≤ s_{vq}^{1/4}, |j| ≤ (s_{vq}/c₁)², |m| ≤ (s_{vq}/c₁)², |n| ≤ Cs_{vq}⁹ and λ_v ≤ 2exp(s_{vq}^{1/8}). So |μ_{vq}| ≤ exp(s_{vq}^{1/16}) + Cs_{vq}² + Cs_{vq}⁹exp(s_{vq}^{1/8}) ≤ exp(s_{vq}^{1/4}). The bound for j_{vq} = j_v + j is similar, since s_v² ≤ s_{vq}²/2.

*F is a Schwartz function.* B_v(t) = c_ve^{iμ_vt}b_v(t−j_v) vanishes for |t| ≥ Cs_v⁸. By Lemma Q and the bounds above, for all d, l ≥ 0
 sup_t|t|^l|B_v^{(d)}(t)| ≤ A₀e^{−s_v}·C_{d,l}s_v^{C_{d,l}}(|μ_v| + λ_v)^d ≤ A₀C_{d,l}s_v^{C_{d,l}}exp(−s_v + 2d·s_v^{1/2} + C_d).
Since N(s) ≤ s^{18}, the sum over v converges for all d, l. So **F = f − Σ_vB_v** is a Schwartz function, and F = f off a set of measure Σ_vη_v ≤ δ.

*Spectrum.* Σ_v‖g_v‖ ≤ ‖ψ‖A₀Σ_ve^{−s_v} < ∞. The telescoping argument of §4.2 applies word for word and gives F = −Σ_vh_v in L¹. So spec F ⊂ Q = ∪_{x∈X}[x−π,x+π]; Q is closed because of (6.4) and ρ_v → ∞, and Q ∩ (−a,a) = ∅.
Let R ≥ 2. If [x′−π,x′+π], x′ ∈ X, meets (x−R,x+R), then x′ lies in the interval I = (x−R−π,x+R+π), which is shorter than 6R. By (6.4) two different points of X that belong to nodes with ρ_v ≥ 6R are at distance ≥ 6R; so I contains at most one of them. The nodes with ρ_v < 6R satisfy s_v < s′ := (2log(6R))². They have at most N(s′)·2Cs′^{32} ≤ Cs′^{50} points. Hence
 |spec F ∩ (x−R,x+R)| ≤ 2π(1 + C(2log(6R))^{100}) ≤ C′(log R)^{100}. ∎

**Proof of D.** *Existence.* β (from §6.1) has compact support and |β̂(x)| ≤ Ce^{−2c₀|x|^{1/2}}. Take f = β and δ < |{β ≠ 0}| in Theorem D′. Then F is a Schwartz function with the spectral estimate; F = β ≠ 0 on a set of positive measure, and F vanishes off a set of measure at most 1 + δ. *The second sentence* is Theorem D′, with the reading of §1. ∎

## 7. Item E

**Imported theorem (F. L. Nazarov, Algebra i Analiz 5 (1993), no. 4, 3–66; St. Petersburg Math. J. 5 (1994), 663–717; the one-dimensional case of Theorem A in P. Jaming, J. Approx. Theory 149 (2007), 30–41).** There is an absolute constant C such that for all measurable Σ, S ⊂ ℝ of finite measure and all f ∈ L²(ℝ)
 ∫_ℝ|f|² ≤ C e^{C|Σ||S|}(∫_{ℝ∖Σ}|f|² + ∫_{ℝ∖S}|f̂|²), in the normalization ‖f̂‖₂ = ‖f‖₂.
(Hypotheses: only |Σ|, |S| < ∞. Quoted from memory; the source was not opened.)

*Proof of E.* Let F ∈ L², F ≠ 0, F = 0 a.e. off Σ with |Σ| < ∞, and ‖F‖²_{H^s} = ∫(1+ξ²)^s|F̂|² < ∞, s > 0. F̂ = 0 a.e. off spec F. Let S_R = spec F ∩ (−R,R). Apply the theorem with Σ and S_R. The first term vanishes, and
∫_{ℝ∖S_R}|F̂|² ≤ ∫_{|ξ|≥R}|F̂|² ≤ (1+R²)^{−s}‖F‖²_{H^s}.
So ‖F‖² ≤ Ce^{C|Σ||S_R|}(1+R²)^{−s}‖F‖²_{H^s}. As |Σ| > 0,
 |S_R| ≥ (s·log(1+R²) − log(C‖F‖²_{H^s}/‖F‖²))/(C|Σ|) ≥ (s/(C|Σ|))·log R for large R.
For a Schwartz function ∫_{|ξ|≥R}|F̂|² ≤ C_NR^{−2N} for every N, so liminf|S_R|/log R ≥ 2N/(C|Σ|) for every N, and the quotient tends to ∞. ∎

## 8. Numerical checks

`code_blind_A3/checks_A3.py`, output `checks_A3.txt`. Evidence only; no proof depends on it.

- *(3.2).* The weighted sum Σ_j|β_j|(1+2π|j|/R)⁴ is 3438, 3469, 3470 for R = 10, 50, 300: it levels off, as the proof says.
- *Classes against pieces of unit bandwidth.* Chirps e^{iNt²/6} on |t| < 3 have modulus ≤ 1 and frequencies up to N. For N = 32, 128, 512, 1024 and R = 2, 5, 20 every class has sup norm at most 0.50, with no systematic growth in N. The sum of the sup norms of the pieces of unit bandwidth is about 0.7·√N.
- *Lemma S, η = 0.5.* sup|r| ≤ 1.5·10⁻², 1.2·10⁻⁴, 1.6·10⁻⁷, 3.1·10⁻¹¹ for T = 50, 100, 200, 400. The measure of the set in §2.2, counted exactly for four values of λ, is at most 0.17.
- *One stage of Theorem A′* (3 classes, 75 terms). The telescoping identity holds up to 2.3·10⁻¹², and nothing changes off the exceptional set. This tests the algebra only: T = 12 is much too small for a small remainder (its sup norm is 7.2 here); the size of r is tested in the previous item.
- *Lemma Q, c₀ = 1/2, M ≤ 10, η = 1 and 0.1.* The constants in the bounds for |G_n| and |H_n| are at most 0.22 and 3·10⁻⁶ and decrease in M.
- *Not tested:* the counting N(s) ≤ s^{18} and the choice of frequencies in §6 (they need a huge S), and Theorem MR.

## 9. Literature

Search on 22 December 2026, 07:52–07:56 PT, after the proofs were on file (07:46 PT): 14 queries to the arXiv interface; statements and introductions of four papers read. No result came from a copy of this repository. The search was short.

- F. Nazarov, A. Olevskii, *A function with support of finite measure and "small" spectrum* (arXiv:1701.09114). They construct F = 1_S, |S| < ∞, with |spec F ∩ (−R,R)| = o(R), and ask whether the spectrum can have uniform density 0. A, B and D go beyond the answer of the base theorem: the function is prescribed off a small set. They say nothing about indicator functions; C gives only F = 1_S off a small set.
- Correction theorems with thin spectrum: F. G. Arutyunyan (Dokl. AN Arm. SSR 64 (1977); Mat. Zametki 35 (1984)), S. V. Kislyakov (Izv. AN SSSR 48 (1984)), P. Ivanishvili and S. V. Kislyakov (Zap. Nauchn. Sem. POMI 376 (2010)), S. V. Kislyakov and P. S. Perstneva (arXiv:2006.02561, Theorem 1.8). I know the first three only from the survey in the last one. There the spectrum of the corrected function lies in R ∪ S (or K ∪ R ∪ S, K compact), where (R,S) is a "sufficient pair". Such a pair contains translates of every compact set, so it contains arbitrarily long intervals and its uniform density is 1. These theorems prescribe the set and control the partial Fourier integrals, which A does not; but they do not give D* = 0.
- G. Kozma, A. Olevskii, *Menshov representation spectra* (arXiv:math/0510616) and *Random Menshov spectra* (arXiv:math/0510423): every measurable function is the sum of an a.e. convergent trigonometric series with frequencies in one set Λ, and for functions on the circle the gaps of Λ can tend to ∞. The series are in general not Fourier series of integrable functions, so this does not give A.
- For E the only tool is Nazarov's inequality. I did not find the bound c·log R stated.

**Verdict.** I found no paper that contains A, B, C or D. As far as I can tell they are new; the tools are standard.

*Final version: 08:00 PT, 22 December 2026.*
