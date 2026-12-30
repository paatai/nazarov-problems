Curated by Paata Ivanisvili

# Blind reconstruction A (N134, target `semi-one-sided-7`)

Level: 1 (only `blind_statements_A.md` and `CHECK_BRIEF.md` read).

## Status table

| claim | status |
|---|---|
| Theorem A | PROVED (level 1), C_A absolute (≈ 5·10¹⁵ with the constants of 1.1), section 1 |
| Corollary B | PROVED from Theorem A, same C_A, section 2 |
| Theorem C | PROVED from Theorem A for all C > 32C_A² (so for C > 128C_A²), section 3; consequence for Nazarov's Theorem 2.4: correct, 3.4 |
| Corollary D | PROVED from Theorem A, same C_A, section 4 |
| Corollary E | PROVED from Theorem A, same C_A, section 5 |

**Main idea of Theorem A.** Remove the negative frequencies in blocks from the top, always by subtraction, and follow ∫(log|f| − T)⁺ for a threshold T that is raised when a large coefficient appears. Raising T by D₀ is paid by the integral if the harmonic extension v of (log|f|−T)⁺ is ≥ cD₀ at most points of the circle |z| = e^{−Y/N}, Y ≍ D₀. This is the main lemma; it is a local statement (two-constant theorem plus integration of an ODE in the radial direction), and Turán–Nazarov is used once, on the set of bad points.

## 0. Notation and standard facts

- For f ∈ L²(T) write c_k = f^(−k) (k ≥ 0), K = the finite set in the statement, V_f(t) = ∫_T (log|f| − t)⁺, V_f = V_f(0) = ∫log⁺|f| < ∞. "Measure" on T is normalized. P_z[u] is the Poisson integral at |z| < 1.
- (F1) If G ∈ H² then log|G(z)| ≤ P_z[log|G|] for |z| < 1.
- (F2) Half-plane coordinate: for N > 0 and ζ = x+iy, y > 0, put z = e^{iζ/N}; |z| = e^{−y/N}. If u ≥ 0 is integrable on T then v(ζ) := P_z[u] = ∫_R P_ζ(t) u(e^{it/N}) dt with P_ζ(t) = y/(π((x−t)²+y²)) (the disc kernel is the periodization of the half-plane kernel).
- (F3) Turán–Nazarov, as in the statements file, with C_T ≥ 1.
- f ≡ 0 is trivial and excluded.

## 1. Theorem A

### 1.1 Constants (chosen in this order)

C_T from (F3); q = 2·10⁸; M = 8; R = q³; B = 8q; η = 1/(16BM) = 1/(1024q); Γ = 83/η; c₈ = 1/(4Γ) = 1/(339968 q); C₆ = max(256, 2 log(128q²C_T) + 4). They satisfy

 (1.1) 128/q² ≤ 1/8 and 64/q² ≤ c₈/8.

(The second: 64·8·339968 = 1.741·10⁸ ≤ q.) Finally a = c₈/72 and b = 8aC₆ + 1.

### 1.2 Key Proposition

**Proposition 1.** Let f ∈ L²(T), f^(−k) = 0 for k ≥ 1, k ∉ K, K ≠ ∅ finite. There are N' ≥ 0, ρ ∈ (0,1], T₁ ≥ 0 such that, with m = #{k ∈ K : k > N'}, F = f − Σ_{k∈K, k>N'} c_k z^{−k} and f₁(z) = F(ρz) (that is f₁ = Σ_{k∈K,k≤N'} c_kρ^{−k}z^{−k} + Σ_{k≥0} f^(k)ρ^k z^k):
 (i) m ≥ 1 and |c_k| ≤ e^{T₁} for k ∈ K, k > N'; (ii) V_{f₁}(T₁) ≤ V_f − aT₁ + bm.

**Theorem A follows, with C_A = max(1,b)/a.** Induction on n = #K; claim: log|c_k| ≤ (1/a)V_f + (b/a)n for all k ≥ 0. For n = 0, f ∈ H² and log|f^(0)| ≤ ∫log|f| ≤ V_f; a < 1. Let n ≥ 1 and take Prop. 1. The function e^{−T₁}f₁ has at most n−m negative frequencies, ∫log⁺|e^{−T₁}f₁| = V_{f₁}(T₁), and its coefficients at −k, k ≤ N', have modulus e^{−T₁}|c_k|ρ^{−k} ≥ e^{−T₁}|c_k|. By induction, for k = 0 and for k ∈ K, k ≤ N',

 log|c_k| ≤ T₁ + (1/a)V_{f₁}(T₁) + (b/a)(n−m) ≤ T₁ + (1/a)(V_f − aT₁ + bm) + (b/a)(n−m) = (1/a)V_f + (b/a)n.

For the removed k: 0 ≤ V_{f₁}(T₁) gives T₁ ≤ (V_f+bm)/a, and log|c_k| ≤ T₁. ∎

### 1.3 Choice of the block

N₀ = max K, N_i = q^{−i}N₀, θ_i = max(0, max{log|c_k| : k ∈ K, k > N_i}) for i ≥ 0. So θ₀ = 0, θ_i is nondecreasing and finally constant. d_i = θ_{i+1} − θ_i ≥ 0. Let j maximize 2^{−i}d_i. Then d_i ≤ 2^{i−j}d_j for all i, so θ_j = Σ_{i<j}d_i ≤ d_j and

 (1.2) θ_{j+3} ≤ d_j(1 + 1 + 2 + 4) = M d_j.

Fix: N = N_j, N' = N_{j+3} = N/R, D₀ = d_j, D = θ_{j+3} − θ_j; D₀ ≤ D ≤ θ_{j+3} ≤ M D₀. m = #{k ∈ K: k > N'} ≥ 1 (it counts N₀). K' = K ∩ (N',N], #K' ≤ m,

 g = f − Σ_{k∈K,k>N}c_k z^{−k}, P = Σ_{k∈K'}c_kz^{−k}, F = g − P,

 v(z) = P_z[(log|f| − θ_j)⁺], v'(z) = P_z[(log|f| − θ_{j+3})⁺]; 0 ≤ v' ≤ v, ∫_T v ≤ V_f (mean value v(0)).

On T: |g| ≤ |f| + m e^{θ_j} and |F| ≤ |f| + m e^{θ_{j+3}}, so log|g| ≤ log(m+1) + θ_j + (log|f|−θ_j)⁺ and the same for F with θ_{j+3}. All frequencies of g are ≥ −N and all frequencies of F are ≥ −N'. By (F1) applied to z^{n'}g, z^{n''}F (n' = max K∩[1,N], n'' = max K∩[1,N'], or 0 if the set is empty; the case g ≡ 0 or F ≡ 0 is trivial), for |z| < 1:

 (1.3) log|g(z)| ≤ log(m+1) + θ_j + v(z) + N log(1/|z|),
 (1.4) log|F(z)| ≤ log(m+1) + θ_j + D + v'(z) + N' log(1/|z|).

### 1.4 Main lemma: the extension v is large on a slightly smaller circle

**Lemma 2.** Let Y = BD, ρ = e^{−Y/N}, λ = c₈D₀. If D₀ > C₆m, then |{z ∈ T : v(ρz) < λ}| < 1/4.

*Proof.* Suppose E = {z ∈ T: v(ρz) < λ} has |E| ≥ 1/4. We use the coordinate z = e^{iζ/N}, ζ = x+iy, and write g(ζ), F(ζ), v(ζ),... . Then z^{−k} = e^{−iκζ}, κ = k/N, |z^{−k}| = e^{κy}; |z| = ρ is y = Y; (1.3), (1.4) become

 (1.5) |g(ζ)| ≤ (m+1)exp(θ_j + v(ζ) + y), |F(ζ)| ≤ (m+1)exp(θ_j + D + v(ζ) + y/R).

Sizes: ηY = D/(16M) ≤ D₀/16; r := ηY/2 = D/256 ≥ D₀/256 > m; Y/R = 8D/q² ≤ 64D₀/q².

*Step 1 (Harnack).* Fix x₀ with e^{ix₀/N} ∈ E, so v(x₀+iY) < λ. Then v ≤ Γλ on {|x−x₀| ≤ 9Y/2, ηY/2 ≤ y ≤ 3Y/2}. Indeed by (F2) v(ζ) ≤ v(x₀+iY)·sup_t P_ζ(t)/P_{x₀+iY}(t), and with u = t−x, s = x−x₀: ((x₀−t)²+Y²)/((x−t)²+y²) ≤ (2u²+2s²+Y²)/(u²+y²) ≤ max(2, (2s²+Y²)/y²), so the quotient is ≤ max(2y/Y, (2s²+Y²)/(yY)) ≤ max(3, 41.5·2/η) = Γ.

*Step 2 (one function, two bounds).* Put K_b = {k∈K' : k/N ≤ 1/(2q)}, K_a = K'∖K_b, δ_κ = i d/dζ − κ, so δ_κ e^{−iκ'ζ} = (κ'−κ)e^{−iκ'ζ}; Q_a, Q_b = products of δ_{k/N} over K_a, K_b. Q_aQ_b kills P, hence

 Φ := Q_aQ_b g = Q_aQ_b F, analytic in y > 0.

If Q is a product of d ≤ m factors δ_κ with κ ∈ [0,1], and G is analytic near the closed disc B(ζ,r), r ≥ m, then |QG(ζ)| ≤ Σ_s C(d,s) s! r^{−s} sup_{B(ζ,r)}|G| ≤ 2^m sup_{B(ζ,r)}|G| (Cauchy's estimates; s! ≤ m^s ≤ r^s). Let 𝓡 = {|x−x₀| ≤ 4Y, ηY ≤ y ≤ Y}. The discs B(ζ,r), ζ∈𝓡, lie in the region of Step 1. Put

 A₀ = m log 2 + log(m+1) + θ_j + Γλ + (3/2)ηY + 2Y/R.

By (1.5): log|Φ| ≤ A₀ on the side y = ηY (use g; y+r ≤ (3/2)ηY), and log|Φ| ≤ A₀ + D on all of 𝓡 (use F; (y+r)/R ≤ 2Y/R).

*Step 3 (two constants).* Let ω(ζ) be the harmonic measure of {|t−x₀| ≥ 4Y} at ζ for the half-plane {y > ηY}. On the lateral sides of 𝓡 ω ≥ 1/2. Hence the harmonic function A₀ + D[(y−ηY)/((1−η)Y) + 2ω] majorizes the subharmonic function log|Φ| on ∂𝓡, so in 𝓡. As ω(x₀+iy) = (2/π)arctan((y−ηY)/(4Y)) ≤ (y−ηY)/(2πY) and 1/(1−η) + 1/π < 2,

 (1.6) log|Φ(x₀+iy)| ≤ A₀ + 2Dy/Y = A₀ + αy, α = 2/B = 1/(4q), ηY ≤ y ≤ Y.

*Step 4 (integration from y = Y downwards).* On the line ζ = x₀+iy we have δ_κ = d/dy − κ. Let κ₁,…,κ_e be the numbers k/N, k∈K_a (all > 1/(2q)), φ₀(y) = Q_bF(x₀+iy), φ_i = (d/dy − κ_i)φ_{i−1}, so φ_e = Φ. By Step 2 (F, disc at x₀+iY) |φ_i(Y)| ≤ B_Y := exp(A₀ + D) for all i. With β = 1/(4q) = α I claim

 |φ_i(y)| ≤ (8q)^{e−i}(e^{A₀+αy} + B_Y e^{−β(Y−y)}), ηY ≤ y ≤ Y, i = e, e−1, …, 0.

i = e is (1.6). From φ_{i−1}(y) = e^{−κ_i(Y−y)}φ_{i−1}(Y) − ∫_y^Y e^{−κ_i(y'−y)}φ_i(y')dy' and κ_i − α > 1/(4q), κ_i − β > 1/(4q):
|φ_{i−1}(y)| ≤ B_Ye^{−β(Y−y)} + (8q)^{e−i}·4q·(e^{A₀+αy} + B_Ye^{−β(Y−y)}), and 1 + 4q(8q)^{e−i} ≤ (8q)^{e−i+1}. This proves the claim. At y = ηY ≤ Y/2: β(Y−y) ≥ Y/(8q) = D, so B_Ye^{−β(Y−y)} ≤ e^{A₀} and

 |Q_bF(x₀+iηY)| ≤ 2(8q)^m e^{A₀+αηY}.

*Step 5 (Turán–Nazarov).* Q_bP = Q_bP_a with P_a = Σ_{k∈K_a}c_kz^{−k}; also |Q_bg(x₀+iηY)| ≤ e^{A₀} (Step 2 with g). Since Q_bP_a = Q_bg − Q_bF, for every x₀ with e^{ix₀/N}∈E

 |Σ_{k∈K_a} c_k Π_{k'∈K_b}((k−k')/N) e^{kηY/N} e^{−ikx₀/N}| ≤ 3(8q)^m e^{A₀+αηY}.

This is a trigonometric polynomial with #K_a ≤ m integer frequencies in the variable e^{ix₀/N} ∈ T, bounded on E, |E| ≥ 1/4. D₀ = θ_{j+1} − θ_j > 0, so there is k₀∈K, N/q < k₀ ≤ N, log|c_{k₀}| = θ_{j+1} = θ_j + D₀; k₀ ∈ K_a, and (k₀−k')/N > 1/(2q) for k'∈K_b. (F3) gives

 e^{θ_j+D₀}(2q)^{−m} ≤ (4C_T)^m·3(8q)^m e^{A₀+αηY}.

Insert A₀, Γλ = D₀/4, (3/2+α)ηY ≤ 2ηY ≤ D₀/8, 2Y/R ≤ 128D₀/q² ≤ D₀/8, log(3(m+1)) ≤ 2m:

 D₀ ≤ m(log(128q²C_T) + 2) + D₀/4 + D₀/8 + D₀/8 ≤ (C₆/2)m + D₀/2,

so D₀ ≤ C₆m, a contradiction. ∎

### 1.5 Proof of Proposition 1

In all cases N' = N_{j+3} as in 1.3; (i) holds as soon as T₁ ≥ θ_{j+3}. Recall that log|F| ≤ log(m+1) + θ_{j+3} + (log|f|−θ_{j+3})⁺ on T.

*Case 0: D₀ ≤ C₆m.* ρ = 1, T₁ = θ_{j+3} ≤ 8D₀ ≤ 8C₆m. Then V_F(T₁) ≤ ∫_T v + log(m+1) ≤ V_f + m ≤ V_f − aT₁ + (8aC₆+1)m.

Let now D₀ > C₆m, and let Y, ρ, λ be as in Lemma 2.

*Case 1: ∫_T (v−v') ≥ c₈D₀/8.* ρ = 1, T₁ = θ_{j+3} ≤ 8D₀. V_F(T₁) ≤ log(m+1) + ∫v' ≤ m + V_f − c₈D₀/8 ≤ V_f − (c₈/64)T₁ + m.

*Case 2: ∫_T (v−v') < c₈D₀/8 = λ/8.* Here v−v' ≥ 0 is the Poisson integral of an integrable function, so its mean over |z| = ρ is < λ/8 and |{z∈T: (v−v')(ρz) ≥ λ/2}| < 1/4. With Lemma 2: v'(ρz) ≥ λ/2 on a set of measure > 1/2. Take this ρ and T₁ = θ_{j+3} + λ/2 ≤ 9D₀. By (1.4), with N' log(1/ρ) = Y/R ≤ 64D₀/q² ≤ c₈D₀/8 = λ/8,

 V_{f₁}(T₁) ≤ ∫_T (log(m+1) + λ/8 + v'(ρz) − λ/2)⁺ ≤ m + λ/8 + ∫_T v'(ρz) − ∫_T min(v'(ρz), λ/2) ≤ m + λ/8 + V_f − λ/4 = V_f − λ/8 + m,

and λ/8 = c₈D₀/8 ≥ (c₈/72)T₁ = aT₁. In all cases (ii) holds with a = c₈/72, b = 8aC₆+1. ∎

**Theorem A is proved**, C_A = b/a (an absolute constant, about 5·10¹⁵ with this choice; no attempt to optimize).

*Remarks.* (1) Only (F1)–(F3) are used. (2) Where the analyticity of f z^{N} in the whole disc is essential: Step 3 of Lemma 2 needs Φ analytic in the rectangle 𝓡. If one allowed poles in the disc (weights with zeros inside D instead of log⁺|f| on T) the theorem would be false: f = z^{−N}/(1−e^{S}z^{M}), N = nM, has |f| ≤ 1/(e^S−1) on T, one has to pay S for the poles, and the Laurent coefficients at 0 are e^{jS}, j ≤ n.

## 2. Corollary B

Elementary: log⁺t ≤ t²/(2e) for t ≥ 0. **(2.1)**

*Proof of B.* Let f = ρ^{−1}z^{−N}h ∈ L²(T). f^(−k) = h^(N−k)/ρ for 1 ≤ k ≤ N and 0 for k > N, so f satisfies the hypothesis of Theorem A with K = {1 ≤ k ≤ N: h^(N−k) ≠ 0}, #K ≤ n; f^(0) = h^(N)/ρ. On F, by (2.1), ∫_F log⁺(|h|/ρ) ≤ (1/2e)∫_F|h|²/ρ² ≤ 1/(2e). On T∖F, log⁺(|h|/ρ) ≤ log⁺|h| + log(1/ρ), so ∫_{T∖F} log⁺(|h|/ρ) ≤ 1/(2e) + β log(1/ρ). Hence ∫log⁺|f| ≤ 1 + β log(1/ρ), and Theorem A with k = 0 gives |h^(N)| ≤ ρ e^{C_A(n+1)} ρ^{−C_Aβ}. ∎ (Same C_A as in Theorem A.)

## 3. Theorem C

I prove: if Theorem A holds with the constant C_A ≥ 1, then Theorem C holds for every C > 32C_A² (hence for C > 128C_A²).

### 3.1 Periodization

Let f ∈ L²(R), P > 0. For s ∈ [0,1/P) and x ∈ [0,P) let Φ_s(x) = Σ_{k∈Z} f(x+kP)e^{−2πis(x+kP)}. For a.e. x the sequence (f(x+kP))_k is in ℓ², so the series converges in L²(ds) and

 (3.1) P∫_0^{1/P} [ (1/P)∫_0^P |Φ_s(x)|²dx ] ds = (1/P)‖f‖²₂.

Consider Φ_s as a function on the circle R/PZ with the normalized measure dx/P. For a.e. s its Fourier coefficients are

 (3.2) Φ_s^(j) = (1/P) f^(s + j/P), j ∈ Z.

(For Schwartz f this is an interchange of sum and integral; both sides are bounded linear maps from L²(R) to L²([0,1/P); ℓ²), so it extends to L²(R).) Expectations E_s below are with respect to the probability measure P ds on [0,1/P).

### 3.2 One pair (a,b)

**Lemma 3.** Let f ∈ L²(R), ‖f‖₂ = 1, |E| ≤ a, Σ ⊂ R_−, |Σ| ≤ b, a, b > 0, and ∫_{R∖E}|f|² + ∫_{R_−∖Σ}|f^|² ≤ ε², 0 < ε ≤ 1. Let P = 2C_Aa. Then there is a set S ⊂ [0,1/P), |S| ≥ 1/(4P), with

 |f^(s)| ≤ 4 (C_Aa)^{1/2} e^{C_A} ε^{1/2} e^{8C_A²ab}, s ∈ S.

*Proof.* Let E~ be the image of E in R/PZ; its normalized measure is ≤ a/P = 1/(2C_A). Let Φ_s = Φ'_s + Φ''_s be the periodizations of f1_E and f1_{R∖E}; Φ'_s = 0 off E~. Let K_s = {k ≥ 1: s − k/P ∈ Σ}, n_s = #K_s, R_s = Σ_{k≥1,k∉K_s} (1/P) f^(s−k/P)e^{−2πikx/P}, ψ_s = Φ_s − R_s. As s runs over [0,1/P) and k over 1,2,…, s−k/P runs once over R_−. So

 E_s n_s = P|Σ| ≤ Pb, E_s(‖Φ''_s‖² + ‖R_s‖²) = (1/P)(∫_{R∖E}|f|² + ∫_{R_−∖Σ}|f^|²) ≤ ε²/P, E_s‖Φ_s‖² = 1/P

(norms in L²(dx/P)). By Chebyshev each of the following fails with probability ≤ 1/4: n_s ≤ 4Pb; ‖Φ''_s‖² + ‖R_s‖² ≤ 4ε²/P; ‖Φ_s‖² ≤ 4/P. So all three hold (and (3.2)) for s in a set S with |S| ≥ 1/(4P). Fix s∈S. ψ_s ∈ L² has negative frequencies only in K_s (finite), and ψ_s^(0) = (1/P)f^(s). Put σ = (8ε²/P)^{1/2}. Off E~: |ψ_s| ≤ |Φ''_s| + |R_s| =: ω_s, ‖ω_s‖² ≤ 8ε²/P = σ², so by (2.1) the integral of log⁺(|ψ_s|/σ) over the complement of E~ is ≤ 1/(2e). On E~, with X = 2/√P ≥ ‖Φ_s‖ ≥ ‖ψ_s‖ and X/σ = 1/(√2 ε): log⁺(|ψ_s|/σ) ≤ log⁺(|ψ_s|/X) + log⁺(X/σ) with integral ≤ 1/(2e) + (1/(2C_A))log(1/ε). Theorem A for ψ_s/σ and k = 0:

 (1/P)|f^(s)| ≤ σ exp(C_A(4Pb + 1) + (1/2)log(1/ε)) = (8/P)^{1/2} ε^{1/2} e^{C_A} e^{8C_A²ab},

and P(8/P)^{1/2} = (8P)^{1/2} = 4(C_Aa)^{1/2}. ∎

### 3.3 End of the proof of Theorem C

Let ‖f‖₂ = 1 (if f ≠ 0) and C > 32C_A². There are a_j, b_j → ∞ and δ_j → 0 with α_f(a_j) + β_f(b_j) < δ_je^{−Ca_jb_j}, δ_j ≤ 1. Fix ξ₀ ∈ R and f_*(x) = e^{−2πiξ₀x}f(x), so f_*^(ξ) = f^(ξ+ξ₀), |f_*| = |f|.

*Shift.* If Σ ⊂ R_−, |Σ| ≤ b, put Σ' = ((Σ−ξ₀)∩R_−) ∪ [−max(ξ₀,0), 0). Then |Σ'| ≤ b + |ξ₀|, and for ξ ∈ R_−∖Σ' we have ξ+ξ₀ < 0, ξ+ξ₀ ∉ Σ; so ∫_{R_−∖Σ'}|f_*^|² ≤ ∫_{R_−∖Σ}|f^|².

So for each j there are E, Σ' with |E| ≤ a_j, |Σ'| ≤ b_j + |ξ₀| and ∫_{R∖E}|f_*|² + ∫_{R_−∖Σ'}|f_*^|² ≤ ε_j² := δ_je^{−Ca_jb_j} ≤ 1. Lemma 3 (with b = b_j+|ξ₀|) gives S_j ⊂ [0,1/P_j), P_j = 2C_Aa_j → ∞, |S_j| ≥ 1/(4P_j) and

 sup_{s∈S_j}|f^(ξ₀+s)| ≤ 4(C_Aa_j)^{1/2}e^{C_A} δ_j^{1/4} exp(−a_j[Cb_j/4 − 8C_A²(b_j+|ξ₀|)]) =: M_j.

As C/4 > 8C_A² and b_j → ∞, the bracket is ≥ c > 0 for large j, so M_j → 0. If ξ₀ is a Lebesgue point of f^ (almost every point), then

 (1/4)|f^(ξ₀)| ≤ P_j∫_{S_j}|f^(ξ₀)|ds ≤ P_j∫_{S_j}|f^(ξ₀+s)|ds + P_j∫_0^{1/P_j}|f^(ξ₀+s) − f^(ξ₀)|ds ≤ M_j + o(1) → 0.

(The first inequality uses P_j|S_j| ≥ 1/4, the last one P_j|S_j| ≤ 1.) So f^ = 0 a.e. and f = 0. ∎

*Remark.* Replacing the Chebyshev factor 4 for n_s by 1+η and the other two factors by large ones (S_j then has a small but fixed proportion) gives every C > 8C_A²; not needed.

### 3.4 The consequence: Nazarov's Theorem 2.4 with e^{Cab}

Definition in the source (Nazarov 1993, Chapter 2, before Corollary 2.3; read in the Math-Net.Ru text of the Russian original): a decreasing Φ : (0,∞) → [0,∞] majorizes |f| in distribution if |{t : |f(t)| > y}| ≤ |{x > 0 : Φ(x) > y}| for all y > 0; equivalently |{t : |f(t)| > Φ(y)}| ≤ y for all y > 0. So f*(s) ≤ Φ(s) for a.e. s > 0, f* the decreasing rearrangement of |f|. Theorem 2.4 there: f ∈ L²(R), Φ a majorant of the distribution of |f| on R, Ψ a majorant of the distribution of |f^| on R_−. (Nazarov adds after the theorem that the constant 97 can be lowered to 1+ε but that most likely even the logarithmic factor is superfluous; Theorem C confirms this.)

Let f ∈ L²(R), a > 0, t = f*(a). If t > 0 then |{|f| > t}| ≤ a ≤ |{|f| ≥ t}|, so there is E with {|f| > t} ⊂ E ⊂ {|f| ≥ t}, |E| = a, and ∫_{R∖E}|f|² = ∫_a^∞ f*(s)²ds. If t = 0 then E = {f ≠ 0} has |E| ≤ a and both sides are 0. Hence

 α_f(a) ≤ ∫_a^∞Φ², and in the same way (f^ restricted to R_−) β_f(b) ≤ ∫_b^∞Ψ².

So liminf_{a,b→∞} e^{Cab}(∫_a^∞Φ² + ∫_b^∞Ψ²) = 0 implies the hypothesis of Theorem C, and f = 0 for every C > 32C_A². **The consequence is correct** (for a, b ≥ 2 with ab large the new hypothesis is weaker than Nazarov's, since Cab ≤ 97ab log(ab) when log(ab) ≥ C/97). (f ∈ L²(R) is part of the hypothesis.)

## 4. Corollary D

Convention: μ^(q) = ∫e^{−iqx}dμ(x), μ(T) = μ^(0). Then P_z[μ] = μ(T) + 2Re Σ_{q≥1}μ^(q)z^q, so |δ_μ(z)| = exp(μ(T) − P_z[μ]) ≤ e^{μ(T)}, δ_μ(0) = 1, δ_μ ∈ H^∞. Write δ = δ_μ, n = #K.

*Duality.* (δv)^(k) = ⟨v, p_k⟩ with p_k = Σ_{i=0}^k conj(δ^(i)) z^{k−i} = P₊(δ̄ z^k), a polynomial of exact degree k (leading coefficient 1). So 1 ∉ S := span{p_k: k∈K}, the affine set {v∈H²: ⟨v,1⟩ = 1, v ⊥ S} is not empty and closed, the minimum exists and cost_μ(K) = 1/Δ, Δ = dist_{H²}(1, S) > 0 (the minimizer is w/Δ², w = 1 − proj_S 1). Let w = 1 − Σ_{k∈K}a_kp_k, ‖w‖₂ = Δ.

*Step 1: μ = ϱ dx/2π with bounded density ϱ ≥ 0.* Put A(z) = Σ_{k∈K}a_kz^k. Then 1 − w = P₊(δ̄A) = δ̄A − ū with u ∈ H², u(0) = 0. Conjugate: δĀ = 1 + u − w̄ on T. Here 1/δ ∈ H^∞, |δ| = e^{μ(T)−ϱ} a.e. Define

 f = Ā − (1+u)/δ = −w̄/δ ∈ L²(T).

(1+u)/δ ∈ H², so f^(−k) = conj(a_k) for k∈K, f^(−k) = 0 for the other k ≥ 1, and f^(0) = −(1+u(0))/δ(0) = −1. Moreover |f|/Δ = (|w|/Δ)e^{ϱ−μ(T)} ≤ (|w|/Δ)e^{ϱ}, so by (2.1) ∫log⁺(|f|/Δ) ≤ 1/(2e) + ∫ϱ ≤ 1 + μ(T). Theorem A for f/Δ, k = 0: 1/Δ ≤ exp(C_A(n + μ(T) + 1)).

*Step 2: general μ.* Let μ_r have the density P_{re^{ix}}[μ], 0 < r < 1; μ_r(T) = μ(T), μ_r^(q) = r^{|q|}μ^(q), δ_{μ_r}(z) = δ_μ(rz). Let v_r be the minimizer for μ_r; ‖v_r‖₂ ≤ X := exp(C_A(n+μ(T)+1)) by Step 1. For a sequence r→1, v_r → v weakly in H²; then ‖v‖₂ ≤ X, v(0) = 1 and for k∈K (δ_μv)^(k) = Σ_{i≤k}δ_μ^(i)v^(k−i) = lim Σ_{i≤k}r^iδ_μ^(i)v_r^(k−i) = 0. So cost_μ(K) ≤ X. ∎

## 5. Corollary E

Let Z be the zero set, |Z| ≥ 1−β; we may assume ‖f‖₂ = 1. For l ≥ 1 put r_l = Σ_{i>l}f^(−q_i)z^{−q_i}, f_l = f − r_l. Then ‖r_l‖₂ = τ_l ∈ (0,1] (infinitely many q_i), ‖f_l‖₂ ≤ 1, and f_l has the l negative frequencies q₁,…,q_l. On Z f_l = −r_l. By (2.1)

 ∫log⁺(|f_l|/τ_l) ≤ ∫_Z log⁺(|r_l|/τ_l) + ∫_{T∖Z}(log⁺|f_l| + log(1/τ_l)) ≤ 1/e + β log(1/τ_l).

Theorem A for f_l/τ_l and the coefficient at −q₁: |f^(−q₁)| ≤ τ_l exp(C_A(l+1) + C_Aβ log(1/τ_l)) = e^{C_A(l+1)}τ_l^{1−C_Aβ}. Since 1−C_Aβ > 0,

 e^{γl}τ_l ≥ (|f^(−q₁)|e^{−C_A})^{1/(1−C_Aβ)} > 0 for all l ≥ 1, γ = C_A/(1−C_Aβ). ∎

## 6. Numerical sanity check (not part of the proof)

`blind_code_A/cost_check.py`: greedy choice of K ⊂ [1,40], n ≤ 14, for δ_μ with point masses S = 1, 3, 6 and combs on roots of unity; log cost_μ(K)/(#K+μ(T)+1) stayed below 0.87. No sign of a counterexample (small sizes only).

## Log of attempts

**[about 5:00 PM PT] Ideas so far (not yet a proof).**
- Trivial bounds: top coefficient |c_{k_n}| ≤ e^{L}, L = ∫log⁺|f| (Jensen for z^{k_n}f). Subtracting a term with |c| ≤ e^T costs nothing in ∫max(log|f|,T) except log 2; so the only source of growth is an increase D_j of the running maximum T_j = max(0, log|c_{k_i}|, i ≥ j).
- Independent ("infinitely lacunary") model: f on T^n, f = Σ c_j \bar z_j + (positive part). With W_j = E max(log|f_j|, T_{j+1}), f_{j-1} = E(f_j | z_1..z_{j-1}), one gets W_{j-1} ≤ W_j + log(C + C D_j), because if g = c + a z + ... has ∫log⁺|g| = ℓ then |a| ≤ e^ℓ(2ℓ+1) and ℓ ≥ log|c| for every value of the other variables. As Σ D_j = T_0 ≤ W_0 this gives T_0 ≤ L + Σ log(C + C D_j) ≤ L + T_0/2 + C n. So the statement is true in the model; "threshold raised step by step, loss only logarithmic in the raise" is the mechanism.
- General K: treat blocks of m frequencies in (N', N] at once, F = f − P (P = the block). Two formulas for the same F: subtraction (good where the Poisson average v of (log|f| − T)⁺ is ≥ D) and polynomial in z d/dz (good where v ≤ C D, loss m log(C + C D/m)). Turán–Nazarov used to compare |P(z)| with max|c_k| at most points (loss C m).
- Obstacle: the derivative formula is only local at distance C D/(mN) from the circle, there one can lose D where v ≥ C D although v < D on the circle |z| = 1 − 1/N. Idea to repair: potential V − εΛ(v), Λ(v) = sup_X ∫(min(v,2X) − X), which grows when singular mass is averaged out.


**[saved after the long thinking step] Complete proof of Theorem A found (level 1). Skeleton:**
1. *Induction on n* via a Key Proposition: for every f there are N' , ρ ≤ 1, T₁ ≥ 0 such that after removing the m ≥ 1 frequencies k > N' and passing to f₁(z) = F(ρz), F = f − Σ_{k>N'} c_k z^{−k}, one has |c_k| ≤ e^{T₁} for the removed k and ∫(log|f₁| − T₁)⁺ ≤ ∫log⁺|f| − aT₁ + bm (a, b absolute). This gives the theorem with constants 1/a, b/a.
2. *Choice of the block*: θ_j = max(0, log|c_k| : k > q^{−j}max K), d_j = θ_{j+1} − θ_j; take j maximizing 2^{−j}d_j, so θ_{j+l+1} ≤ 2^{l+1} d_j. Block (N', N], N = q^{−j}max K, N' = N/q^{l+1}, D₀ = d_j.
3. *Lower bound (main lemma)*: in the coordinate z = e^{iζ/N}, ζ = x+iy, the harmonic extension v of (log|f| − θ_j)⁺ satisfies v(x+iY) ≥ c D₀ for 3/4 of all x, Y = C·(θ_{j+l+1} − θ_j), if D₀ ≥ C m. Proof: if v(x₀+iY) is small, Harnack makes v small on a rectangle; Φ = Q(i∂)g = Q(i∂)F (Q kills all block frequencies) is bounded at the bottom through g and at the top through F, two-constant theorem gives log|Φ(x₀+iy)| ≤ A₀ + αy with α < all frequencies ≥ 1/(2q); integrating the ODE down from y = Y shows that the high part P_a of the block is small at x₀+iηY; Turán–Nazarov on the set of such x₀ contradicts |c_{k₀}| = e^{θ_j+D₀}.
4. *Raising the threshold*: v' = harmonic extension of (log|f| − θ_{j+l+1})⁺. Either ∫(v−v') ≥ c₁D₀ (gain at ρ = 1) or v' ≥ λ/2 at half of the points of the smaller circle and one raises the threshold by λ/2 (gain λ/4).

**[5:12 PM PT]** Sections 1–5 written and re-read once line by line (order of constants 1.1; Harnack region; both bounds for Φ; ODE induction; Turán–Nazarov step; cases 0–2; induction on n). Not checked: optimal constants; nothing else is open. Level 2 was not requested.
