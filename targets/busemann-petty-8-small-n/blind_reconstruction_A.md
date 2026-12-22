Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): Problem 8 of Busemann and Petty in ℝ⁴

Input: `blind_statements_A.md` (md5 662b46981b4144406f7fd9837f4cdf35), opened 22 December 2026, 11:35 PT, and, with the permission given in the task, the recorded three-dimensional proof `targets/volume-product-intersection-body/constructor_A.md` as a model. The hints file was **not** opened. Complete proof of all claims, with the rigorous computation: 11:51 PT. First version of this report: 12:00 PT; final version: 12:17 PT.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Proposition 1 (all n ≥ 3), with the statement on linear images | **VALID** | Section 1 |
| Theorem B (n = 4), with "equality only for balls" | **VALID** | Sections 2–7; uses a computation in ball arithmetic (Lemma 6: 20 parameter cells, one-variable inequalities) |
| Theorem A (n = 4) | **VALID** | Section 8, from Proposition 1 and Theorem B |

Level 1. No correction of the statements is needed. Isotropic position cannot be omitted in Theorem B: for every ellipsoid there is equality (Section 9).

*Route.* As in dimension three: for a solution of Problem 8 Hölder's inequality and the Blaschke–Santaló inequality give one inequality in every position, and in isotropic position the opposite inequality is strict except for balls. For the second inequality let ρ be the radial function, 𝔼 the mean over S³ and 𝔼ρ³ = 1. A lower bound for the surface area by a Dirichlet integral and the spectral gap 24 (degree 4) on even functions, the fact that ρ⁶ has no part of degree 2, and the eigenvalues ±1/(k+1) of the mean over great spheres reduce everything to the *law* of ρ, a probability measure on an interval [r, √5r] with two moment conditions. What has to be shown about this law is linear in the law after a tangent or chord bound for each nonlinear term; so it follows from pointwise inequalities with multipliers, one for each cell of the parameter r².

---

## 1. Proposition 1 and linear images (all n ≥ 3)

Let dS_K = C A_K^{n+1}du. Then S(K) = C∫A_K^{n+1}du and n|K| = ∫h_K dS_K = C∫h_K A_K^{n+1}du. By Hölder's inequality with the exponents (n+1)/n and n+1

∫A_K^n du = ∫(h_K A_K^{n+1})^{n/(n+1)} h_K^{−n/(n+1)}du ≤ (n|K|/C)^{n/(n+1)} (∫h_K^{−n}du)^{1/(n+1)}, and ∫h_K^{−n}du = n|K°|.

By the Blaschke–Santaló inequality |K||K°| ≤ κ_n². So (∫A_K^n)^{n+1} ≤ n^{n+1}|K|^n|K°|C^{−n} ≤ n^{n+1}κ_n²|K|^{n−1}C^{−n}, and C = S(K)/∫A_K^{n+1}. This is the claim. ∎

*Linear images.* For x ≠ 0 let A_K(x) = |x|^{−1}A_K(x/|x|) = ∫_K δ(⟨x,y⟩)dy. For T ∈ GL(n), A_{TK}(x) = |det T| A_K(T^t x). If F is continuous away from 0 and homogeneous of degree −n, then in polar coordinates ∫_{1<N(x)<b}F dx = log b·∫_{S^{n−1}}F du for every norm N. With N(x) = |x| for F∘L and N(z) = |L^{−1}z| for F this gives ∫_{S^{n−1}}F(Lu)du = |det L|^{−1}∫_{S^{n−1}}F(u)du. For a convex body M put F(x) = h_M(T^{−t}x)A_K(x)^{n+1}, a function of degree −n. Then

∫h_M dS_{TK} = nV(TK,…,TK,M) = |det T|·nV(K,…,K,T^{−1}M) = |det T|·C∫h_M(T^{−t}u)A_K(u)^{n+1}du = |det T|²C∫h_M(u)A_K(T^tu)^{n+1}du = C|det T|^{1−n}∫h_M A_{TK}^{n+1}du.

Differences of support functions are dense in C(S^{n−1}); so S_{TK} has the density C|det T|^{1−n}A_{TK}^{n+1}. ∎

## 2. Normal form of Theorem B

From now on n = 4. 𝔼 is the mean over S³ with respect to du/(2π²), ‖g‖² = 𝔼g², g_k is the projection of g ∈ L²(S³) to the harmonics of degree k, ρ and h are the radial and the support function of K, and (𝓡g)(u) is the mean of g over the great sphere S³∩u^⊥. With κ₄ = π²/2, κ₃ = 4π/3

|K| = κ₄𝔼ρ⁴, A_K = κ₃𝓡(ρ³), V := S(K)/(2π²).

Since 256π⁴κ₄³(2π²)⁴ = (2π²)⁹, the inequality of Theorem B is V⁴(𝔼A_K⁴)⁵ ≥ (𝔼ρ⁴)³(𝔼A_K⁵)⁴, that is

**(2.1)** L ≥ J, L := log V − ¾ log 𝔼ρ⁴, J := log 𝔼A_K⁵ − (5/4) log 𝔼A_K⁴.

L and J do not change if K is replaced by a multiple of K. Let K be isotropic and normalized by **𝔼ρ³ = 1**. We assume

**(2.2)** L ≤ J

and show ρ ≡ 1. As there is equality for balls, this proves Theorem B.

## 3. Isotropic position

**Lemma 1.** Let f be an even probability density on [−H,H] such that f^{1/3} is concave on [−H,H], and q² = ∫s²f(s)ds. Then (a) 3q² ≤ H² ≤ 15q²; (b) 1/12 ≤ f(0)²q² ≤ 4/15.

*Proof.* k = f^{1/3} is even and concave, so f is nonincreasing on [0,H]. Hence f − 1/(2H) changes its sign on [0,H] at most once, from + to −, and q² ≤ H²/3. Also f ≤ f(0), and among all densities ≤ f(0) the uniform one on an interval of length 1/f(0) has the smallest second moment, 1/(12f(0)²). As k is concave on [0,H] and k(H) ≥ 0, k(s)/(H−s) is nondecreasing on [0,H); so f/g is nondecreasing for the probability density g(s) = 2H^{−4}(H−|s|)³, f − g changes its sign on [0,H) at most once, from − to +, and q² ≥ ∫s²g = 4H^{−4}∫₀^H s²(H−s)³ds = H²/15. Finally let ℓ = 2/f(0) and g(s) = f(0)(1−|s|/ℓ)³ on [−ℓ,ℓ], a probability density with g(0) = f(0) and ∫s²g = 4/(15f(0)²). If H > ℓ, then k − g^{1/3} is concave on [0,ℓ], vanishes at 0 and is positive at ℓ; so f ≥ g on [0,ℓ] and ∫f > 1, a contradiction. So H ≤ ℓ. On [0,H] k − g^{1/3} is concave and vanishes at 0, and f = 0 ≤ g on (H,ℓ]. So f − g changes its sign on [0,ℓ] at most once, from + to −, and q² ≤ ∫s²g. ∎

Let q² be the common value of |K|^{−1}∫_K⟨x,u⟩²dx. By the Brunn–Minkowski theorem Lemma 1 applies to f_u(s) = |K∩{⟨x,u⟩ = s}|/|K| with H = h(u), and f_u(0) = A_K(u)/|K|.

**Lemma 2.** Let λ = 𝔼ρ⁶/𝔼ρ⁴, R = λ/2 and r = R^{1/2}.
(a) (ρ⁶)₂ = 0 and q² = λ/6 = r²/3.
(b) r ≤ h(u) for all u, and r ≤ ρ ≤ √5·r.
(c) ½ ≤ R ≤ R_max := ½(76·2^{3/2}/(75+5^{3/2}))^{2/3} = 0.91960….
(d) Let Z = A_K/κ₃. Then 𝔼Z = 1 and 0 ≤ Z ≤ Bθ, where B = (3π/8)(8/5)^{1/2} = 1.4901… and θ = 𝔼ρ⁴/λ^{1/2} ≤ 1.

*Proof.* (a) ∫_K⟨x,u⟩²dx = (2π²/6)𝔼_w[ρ(w)⁶⟨w,u⟩²] does not depend on u, so ρ⁶ is orthogonal to all ⟨·,u⟩² − ¼, which span the harmonics of degree 2. The trace gives 4q²κ₄𝔼ρ⁴ = (2π²/6)𝔼ρ⁶. (b) By Lemma 1(a) 3q² ≤ h(u)² ≤ 15q² for all u, and min ρ = min h, max ρ = max h. (c) The function p ↦ log 𝔼ρ^p is convex and vanishes at p = 0 and p = 3; so it is nondecreasing for p ≥ 3 and λ ≥ 1. Let ζ = (ρ²/λ)^{3/2}. By (b) ζ ∈ [α,β] with α = 2^{−3/2}, β = (5/2)^{3/2}, and by the definition of λ and by 𝔼ρ³ = 1 we have 𝔼(ζ² − ζ^{4/3}) = 0 and 𝔼ζ = λ^{−3/2}. The function ζ² − ζ^{4/3} is convex for ζ^{2/3} ≥ 2/9, in particular on [α,β]; its values at α and β are −1/8 and 75/8. So 0 ≤ −1/8 + (76/8)(𝔼ζ−α)/(β−α), that is λ^{−3/2} ≥ (75α+β)/76. (d) 𝔼Z = 𝔼𝓡(ρ³) = 𝔼ρ³ = 1. By Lemma 1(b) Z(u) = f_u(0)|K|/κ₃ ≤ (4/15)^{1/2}q^{−1}(3π/8)𝔼ρ⁴ = Bθ. By Hölder's inequality (𝔼ρ⁴)³ ≤ (𝔼ρ³)²𝔼ρ⁶, and θ² = (𝔼ρ⁴)³/𝔼ρ⁶. ∎

## 4. The surface area

Let D = V − 1.

**Lemma 3.** Let 0 < r₁ ≤ r and W(x) = ∫₁^x (r₁t/(r₁+t))^{1/2}dt. For all real k, k₀

D ≥ 24(𝔼W(ρ)² − (𝔼W(ρ))²) − 16𝔼(W(ρ) − k(ρ⁶−1) − k₀)².

*Proof.* For almost every w ∈ S³ there is an outer unit normal u of K at ρ(w)w. Let α be the angle between w and u. Then cos α = h(u)/ρ(w), |∇ρ| = ρ tan α, and S(K) = ∫ρ³ sec α dw. So D = 𝔼[ρ³(sec α − 1)] ≥ 0. By Lemma 2(b) sec α ≤ ρ/r. Hence almost everywhere

|∇W(ρ)|² = (r₁ρ/(r₁+ρ))ρ²tan²α = ρ³(sec α − 1)·r₁(1+sec α)/(r₁+ρ) ≤ ρ³(sec α − 1),

because r₁(1+ρ/r) ≤ r₁+ρ. So D ≥ 𝔼|∇W(ρ)|². The function W(ρ) is even and Lipschitz. The eigenvalues of −Δ on S³ are k(k+2), so on even functions 0, 8, 24, 48, …, and 𝔼|∇g|² ≥ 8‖g₂‖² + 24(𝔼g² − (𝔼g)² − ‖g₂‖²) for g = W(ρ). By Lemma 2(a) g₂ = (W(ρ) − k(ρ⁶−1) − k₀)₂, so ‖g₂‖² ≤ 𝔼(W(ρ) − k(ρ⁶−1) − k₀)². ∎

## 5. The section function

**Lemma 4.** Let y = ρ³ − 1. For all real d, d₀: 𝔼(Z−1)² ≤ (1/25)𝔼y² + (16/225)𝔼(y − d(ρ⁶−1) − d₀)².

*Proof.* Z − 1 = 𝓡y and 𝔼y = 0. By the Funk–Hecke formula 𝓡 acts on the harmonics of degree k (k even) as the factor C_k^{(1)}(0)/C_k^{(1)}(1) = (−1)^{k/2}/(k+1). So 𝔼(Z−1)² = Σ_{k≥2, even}(k+1)^{−2}‖y_k‖² ≤ (1/9)‖y₂‖² + (1/25)(‖y‖²−‖y₂‖²) = (1/25)‖y‖² + (16/225)‖y₂‖², and y₂ = (y − d(ρ⁶−1) − d₀)₂. ∎

For z > 1 and 0 ≤ p ≤ 1/z let Z_p be the random variable with the values z (with probability p) and z₀ = (1−pz)/(1−p) ∈ [0,1] (with probability 1−p). It has mean 1 and variance v(p) = p(z−1)²/(1−p). Let 𝖩_z(p) = log 𝔼Z_p⁵ − (5/4)log 𝔼Z_p⁴.

**Lemma 5.** Let Z be a random variable with 0 ≤ Z ≤ z, z > 1, 𝔼Z = 1, and J = log 𝔼Z⁵ − (5/4)log 𝔼Z⁴.
(i) J ≤ j(z−1)𝔼(Z−1)² with j(t) = 5/2 + 5t + (15/4)t² + t³.
(ii) If A ∈ ℝ, C ≥ 0 and 𝖩_z(p) ≤ A + Cv(p) for all p ∈ [0,1/z], then J ≤ A + C𝔼(Z−1)².

*Proof.* (i) Let t = Z−1, a = 𝔼Z⁵−1 = 𝔼[t²(10+10t+5t²+t³)], b = 𝔼Z⁴−1 = 𝔼[t²(6+4t+t²)] ≥ 0. Then a − (5/4)b = 𝔼[t²j(t)]. j' = 5+(15/2)t+3t² > 0 and j(−1) = 1/4; so j is increasing and positive for t ≥ −1, and a ≥ (5/4)b. The function g(x) = x − log(1+x) is convex and increasing on [0,∞) with g(0) = 0. So g(a) ≥ g((5/4)b) ≥ (5/4)g(b), and J = a − g(a) − (5/4)(b − g(b)) ≤ a − (5/4)b ≤ j(z−1)𝔼t².
(ii) 𝔼Z_p⁴ is continuous in p, equal to 1 for p = 0 and to z³ for p = 1/z, and 1 ≤ 𝔼Z⁴ ≤ z³𝔼Z = z³. So there is p with 𝔼Z_p⁴ = 𝔼Z⁴. If p = 0, then Z = 1 almost surely; if p = 1/z, then Z takes only the values 0 and z, so it has the law of Z_p; in both cases the claim is clear. Let 0 < p < 1/z, so 0 < z₀ < 1 < z.
*Fifth moment.* With s₁ = 2z₀+z, s₂ = z₀²+2z₀z, s₃ = z₀²z put P = (s₁s₂−s₃)/(s₁²−s₂) and T = s₁P − s₂ = (s₂²−s₁s₃)/(s₁²−s₂). Here s₁²−s₂ = 3z₀²+2z₀z+z² > 0, s₁s₂−s₃ = 2z₀(z₀+z)² > 0 and s₂²−s₁s₃ = z₀²(z₀²+2z₀z+3z²) > 0, so P, T > 0. The coefficients of x³ and x² in (x−z₀)²(x−z)(x²+Px+T) are T−s₁P+s₂ = 0 and −s₁T+s₂P−s₃ = 0. So this polynomial has the form x⁵ − c₄x⁴ − c₁x − c₀; it is ≤ 0 on [0,z], and it vanishes at z₀ and z. Hence 𝔼Z⁵ ≤ c₄𝔼Z⁴+c₁+c₀ = c₄𝔼Z_p⁴+c₁+c₀ = 𝔼Z_p⁵, and J ≤ 𝖩_z(p).
*Variance.* (x−z₀)²(x−z)(x+2z₀+z) = x⁴ − c₂'x² − c₁'x − c₀' with c₂' = 3z₀²+2z₀z+z² > 0; it is ≤ 0 on [0,z] and vanishes at z₀ and z. So 𝔼Z_p⁴ = 𝔼Z⁴ ≤ c₂'𝔼Z²+c₁'+c₀', with equality for Z_p. Hence 𝔼Z² ≥ 𝔼Z_p², i.e. v(p) ≤ 𝔼(Z−1)². Together J ≤ 𝖩_z(p) ≤ A+Cv(p) ≤ A+C𝔼(Z−1)². ∎

## 6. The pointwise inequalities

Let ½ ≤ R₁ < R₂, r₁ = R₁^{1/2}, I = [r₁,(5R₂)^{1/2}], W as in Lemma 3 with this r₁, a = W'(1) = (r₁/(1+r₁))^{1/2}, and for x ∈ I

y = x³−1, X = x⁶−1, Q = (a/3)y − W(x), G₁ = x⁶−2R₂x⁴, G₂ = 2R₁x⁴−x⁶.

*Moment conditions.* If R ∈ [R₁,R₂] for the body K of Section 2, then by Lemma 2 ρ takes its values in I, r₁ ≤ r, and since 𝔼ρ⁶ = 2R𝔼ρ⁴

**(6.1)** 𝔼y(ρ) = 0, 𝔼G₁(ρ) = 2(R−R₂)𝔼ρ⁴ ≤ 0, 𝔼G₂(ρ) = 2(R₁−R)𝔼ρ⁴ ≤ 0.

*Sign of Q.* Q(1) = 0, and (ax²)²/W'(x)² = x³(r₁+x)/(1+r₁) is larger than 1 for x > 1 and smaller than 1 for x < 1. So Q' = ax² − W' has the sign of x−1, and Q ≥ 0.

**Lemma 6 (computation in ball arithmetic).** The 20 cells [R₁,R₂] in the main table below cover [½,0.9197] ⊃ [½,R_max]. For every cell the numbers of the two tables satisfy, with b, b₁, b₂ ≥ 0 (the multipliers α, b₁, b₂ are those listed with the respective constant), for all x ∈ I:

(M) x⁴ ≤ M₄ + αy + b₁G₁ + b₂G₂;

(Q) Q ≤ Q̄ + αy + b₁G₁ + b₂G₂;

(V) y²/25 + (16/225)(y−cX−c₀)² ≤ v + αy + b₁G₁ + b₂G₂;

(z) B·min(1, M₄/(2R₁)^{1/2}) ≤ z_m;

(κ) log(1+D_m) ≥ ¾log M₄ + A' + C'v and 0 < κ ≤ D_m^{−1}log(1+D_m);

in all cells but the first: (J) 𝖩_{z_m}(p) ≤ A + Cv(p) and 𝖩_{z_m}(p) ≤ A' + C'v(p) for all p ∈ [0,1/z_m], and

(F) F(x) := κ[24W² − 24Q̄Q − 16(W−kX−k₀)²] − ¾(x⁴/M₀ − 1 + log M₀) − A − C[y²/25 + (16/225)(y−dX−d₀)²] − μy + bG₂ > 0;

in the first cell [½,0.53]: A = A' = 0, C, C' ≥ j(z_m−1), k₀ = d₀ = b = 0, M₀ = 1, μ = −1, and F(x) ≥ ½(x−1)² for the function F in (F).

*Main table* (the last column is the smallest value of F on a grid, for the first cell of F/(x−1)²; it is information only).

| [R₁,R₂] | κ | Q̄ | A | C | k | k₀ | d | d₀ | M₀ | μ | b | min F |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [0.5, 0.53] | 0.9769 | 0.00799 | 0 | 5.9699 | 0.026103 | 0 | 0.19542 | 0 | 1 | -1 | 0 | 0.819 |
| [0.53, 0.539] | 0.9726 | 0.00983 | 0.00077 | 5.39 | 0.023798 | -0.0035342 | 0.18508 | -0.013125 | 1.0136 | -1.057 | 0.073299 | 0.00327 |
| [0.539, 0.55] | 0.9657 | 0.01217 | 0.00122 | 5.23 | 0.023034 | -0.0044892 | 0.18069 | -0.01668 | 1.0172 | -1.0585 | 0.071822 | 0.00266 |
| [0.55, 0.564] | 0.9583 | 0.01494 | 0.00191 | 5.04 | 0.022103 | -0.0055877 | 0.17532 | -0.020778 | 1.0216 | -1.0587 | 0.069425 | 0.00418 |
| [0.564, 0.582] | 0.949 | 0.01814 | 0.00298 | 4.81 | 0.020977 | -0.0068884 | 0.16876 | -0.025642 | 1.0271 | -1.0602 | 0.067069 | 0.00247 |
| [0.582, 0.6] | 0.941 | 0.02084 | 0.00419 | 4.55 | 0.019965 | -0.0085345 | 0.16261 | -0.031753 | 1.0321 | -1.0657 | 0.068789 | 0.00514 |
| [0.6, 0.618] | 0.9339 | 0.02316 | 0.00547 | 4.31 | 0.019014 | -0.01007 | 0.15679 | -0.037446 | 1.0369 | -1.0697 | 0.070444 | 0.00537 |
| [0.618, 0.636] | 0.9279 | 0.02513 | 0.00676 | 4.09 | 0.018123 | -0.011502 | 0.15128 | -0.042753 | 1.0414 | -1.075 | 0.072329 | 0.00593 |
| [0.636, 0.66] | 0.9198 | 0.02749 | 0.00879 | 3.85 | 0.016977 | -0.012649 | 0.14431 | -0.047083 | 1.0471 | -1.0738 | 0.069812 | 0.00365 |
| [0.66, 0.684] | 0.9138 | 0.02908 | 0.01939 | 3.02 | 0.015967 | -0.014277 | 0.13789 | -0.053111 | 1.052 | -1.0851 | 0.099903 | 0.00211 |
| [0.684, 0.708] | 0.9093 | 0.03014 | 0.02236 | 2.77 | 0.015036 | -0.015768 | 0.13189 | -0.058621 | 1.0564 | -1.0881 | 0.10337 | 0.00237 |
| [0.708, 0.732] | 0.9059 | 0.03071 | 0.0252 | 2.54 | 0.014179 | -0.017134 | 0.12629 | -0.063662 | 1.0602 | -1.0915 | 0.10658 | 0.0119 |
| [0.732, 0.756] | 0.9031 | 0.03083 | 0.02765 | 2.34 | 0.013387 | -0.018388 | 0.12106 | -0.06828 | 1.0633 | -1.0928 | 0.10916 | 0.00993 |
| [0.756, 0.78] | 0.9011 | 0.03053 | 0.02972 | 2.16 | 0.012656 | -0.019539 | 0.11616 | -0.072514 | 1.0658 | -1.0947 | 0.11156 | 0.0075 |
| [0.78, 0.804] | 0.9009 | 0.02977 | 0.03136 | 1.99 | 0.011979 | -0.020598 | 0.11157 | -0.076401 | 1.0675 | -1.0975 | 0.114 | 0.0223 |
| [0.804, 0.828] | 0.901 | 0.0286 | 0.03236 | 1.85 | 0.011352 | -0.021572 | 0.10726 | -0.079974 | 1.0685 | -1.0977 | 0.11577 | 0.0168 |
| [0.828, 0.852] | 0.9024 | 0.02704 | 0.03294 | 1.72 | 0.01077 | -0.02247 | 0.10321 | -0.083259 | 1.0687 | -1.0989 | 0.11755 | 0.0194 |
| [0.852, 0.876] | 0.9045 | 0.02506 | 0.04744 | 1.17 | 0.010229 | -0.023299 | 0.0994 | -0.086283 | 1.0678 | -1.1011 | 0.14132 | 0.0294 |
| [0.876, 0.9] | 0.9089 | 0.02261 | 0.04594 | 1.08 | 0.0097262 | -0.024065 | 0.095812 | -0.089074 | 1.1317 | -1.044 | 0.14761 | 0.041 |
| [0.9, 0.9197] | 0.9146 | 0.01968 | 0.0432 | 1.01 | 0.0093492 | -0.024976 | 0.093031 | -0.092308 | 1.1241 | -1.053 | 0.15053 | 0.0462 |

*Auxiliary table.*

| [R₁,R₂] | M₄; α,b₁,b₂ | Q̄; α,b₁,b₂ | v; c,c₀;α,b₁,b₂ | z_m | A', C' | D_m |
|---|---|---|---|---|---|---|
| [0.5, 0.53] | 1.02152, 1.119, 0.3425, 0 | 0.00799, -0.08094, 0.1221, 0 | 0.00509, 0.3078, -0.02475, -0.04925, 0.08112, 0 | 1.49019 | 0, 5.9699 | 0.04745 |
| [0.53, 0.539] | 1.02748, 1.133, 0.3294, 0 | 0.00983, -0.07395, 0.1127, 0 | 0.00653, 0.2982, -0.0311, -0.04638, 0.07919, 0 | 1.48718 | 0.0037, 4.76 | 0.05667 |
| [0.539, 0.55] | 1.03458, 1.145, 0.3198, 0 | 0.01217, -0.0686, 0.1058, 0 | 0.00852, 0.2886, -0.03865, -0.04363, 0.07788, 0 | 1.4849 | 0.00572, 4.47 | 0.07176 |
| [0.55, 0.564] | 1.04325, 1.16, 0.3081, 0 | 0.01494, -0.062, 0.09767, 0 | 0.01066, 0.2773, -0.04766, -0.04009, 0.07645, 0 | 1.4823 | 0.00876, 4.13 | 0.08822 |
| [0.564, 0.582] | 1.0543, 1.179, 0.2942, 0 | 0.01814, -0.05397, 0.08855, 0 | 0.0136, 0.2632, -0.05811, -0.03542, 0.0744, 0 | 1.47929 | 0.01323, 3.74 | 0.10933 |
| [0.582, 0.6] | 1.06451, 1.2, 0.2797, 0 | 0.02084, -0.04568, 0.0795, 0 | 0.01648, 0.2504, -0.06751, -0.03053, 0.07253, 0 | 1.47033 | 0.01784, 3.37 | 0.1278 |
| [0.6, 0.618] | 1.07396, 1.22, 0.2661, 0 | 0.02316, -0.03778, 0.0716, 0 | 0.01943, 0.2382, -0.07588, -0.02548, 0.07058, 0 | 1.46097 | 0.02243, 3.05 | 0.14478 |
| [0.618, 0.636] | 1.08282, 1.24, 0.2529, 0 | 0.02513, -0.03004, 0.06428, 0 | 0.02205, 0.2268, -0.08334, -0.02028, 0.06872, 0 | 1.45141 | 0.02713, 2.76 | 0.15913 |
| [0.636, 0.66] | 1.0942, 1.266, 0.2378, 0 | 0.02749, -0.02086, 0.05643, 0 | 0.026, 0.213, -0.09221, -0.01334, 0.06645, 0 | 1.44576 | 0.03368, 2.45 | 0.17928 |
| [0.66, 0.684] | 1.10428, 1.294, 0.222, 0 | 0.02908, -0.01127, 0.04885, 0 | 0.02947, 0.1994, -0.09923, -0.005683, 0.06369, 0 | 1.4323 | 0.0397, 2.15 | 0.19418 |
| [0.684, 0.708] | 1.1129, 1.322, 0.2069, 0 | 0.03014, -0.001965, 0.04223, 0 | 0.03267, 0.1871, -0.1051, 0.002287, 0.06116, 0 | 1.41793 | 0.04486, 1.9 | 0.20583 |
| [0.708, 0.732] | 1.12038, 1.351, 0.1924, 0 | 0.03071, 0.007249, 0.03627, 0 | 0.03547, 0.1753, -0.1097, 0.01086, 0.05845, 0 | 1.40306 | 0.04953, 1.68 | 0.21455 |
| [0.732, 0.756] | 1.12706, 1.381, 0.1783, 0 | 0.03083, 0.0164, 0.03095, 0 | 0.03827, 0.1644, -0.1132, 0.01996, 0.05582, 0 | 1.3881 | 0.05358, 1.49 | 0.22179 |
| [0.756, 0.78] | 1.13239, 1.413, 0.1646, 0 | 0.03053, 0.02552, 0.02624, 0 | 0.04128, 0.1539, -0.1153, 0.02998, 0.05298, 0 | 1.37234 | 0.05704, 1.32 | 0.22726 |
| [0.78, 0.804] | 1.13516, 1.448, 0.1513, 0 | 0.02977, 0.03475, 0.02204, 0 | 0.04325, 0.1438, -0.1164, 0.04101, 0.05007, 0 | 1.35437 | 0.05902, 1.18 | 0.2277 |
| [0.804, 0.828] | 1.13747, 1.485, 0.1382, 0 | 0.0286, 0.04418, 0.01828, 0 | 0.04535, 0.1344, -0.1166, 0.05296, 0.04727, 0 | 1.33672 | 0.06077, 1.05 | 0.22752 |
| [0.828, 0.852] | 1.13812, 1.527, 0.1251, 0 | 0.02704, 0.05401, 0.0149, 0 | 0.04611, 0.125, -0.1155, 0.06677, 0.04423, 0 | 1.31796 | 0.06138, 0.941 | 0.22361 |
| [0.852, 0.876] | 1.13725, 1.575, 0.1121, 0 | 0.02506, 0.06443, 0.01187, 0 | 0.04718, 0.1158, -0.1131, 0.08274, 0.04109, 0 | 1.29827 | 0.06116, 0.845 | 0.21834 |
| [0.876, 0.9] | 1.13226, 1.633, 0.09888, 0 | 0.02261, 0.07571, 0.009164, 0 | 0.04661, 0.1067, -0.1096, 0.1014, 0.03793, 0 | 1.27474 | 0.0594, 0.76 | 0.20682 |
| [0.9, 0.9197] | 1.12484, 1.702, 0.08572, 0 | 0.01968, 0.08779, 0.006824, 0 | 0.04524, 0.09806, -0.1042, 0.1228, 0.03468, 0 | 1.24939 | 0.05596, 0.698 | 0.19217 |

*Proof.* `code_blind_A/verify_certificate.py certificate_short.json`, output `verify_certificate_short.txt` (48 903 boxes, a few seconds). All numbers of the tables are read as exact decimal fractions; the arithmetic is ball arithmetic with 128 bits (every operation returns an interval that contains the exact result). Each inequality is proved on I (or on [0,1/z_m]) by bisection until every piece is settled. The enclosures on a piece [u,v] are: for polynomials, for F and for 𝖩 − A − Cv(p) the mean value form g(m) + g'([u,v])([u,v]−m), m = (u+v)/2; for W, which has the closed form W(x) = w(x)−w(1), w(x) = r₁^{1/2}((x(r₁+x))^{1/2} − r₁ arsinh (x/r₁)^{1/2}), and for W' the values at the end points, because both are increasing. In the first cell F is divided by (x−1)² first: since −¾(x⁴−1) + (x³−1) = −(x−1)²(¾x²+½x+¼),

F/(x−1)² = κ[24S² − 24Q̄·q − 16(S−kP)²] − (¾x²+½x+¼) − C[Y²/25 + (16/225)(Y−dP)²],

with S = W/(x−1), q = Q/(x−1)², P = 1+x+…+x⁵, Y = 1+x+x². S(x) is the mean of the increasing function W' over the interval between 1 and x, and q(x) = ∫₀¹(1−s)Q''(1+s(x−1))ds, where Q'' = 2ax − W'' is increasing, because W''(x) = r₁²/(2(r₁+x)²W'(x)) is decreasing. So S and q are increasing, and they are enclosed by their values at the end points; close to x = 1 these are enclosed by W'(1), W'(x) and by Q''(1)/2, Q''(x)/2. ∎

A second program with its own interval arithmetic confirms all inequalities (Section 10).

The multipliers were found by a floating-point search (`find_certificate.py`, `make_certificate.py`, `round_certificate.py`: for a fixed cell the largest min F over the multipliers is a convex problem). The search is not part of the proof.

## 7. End of the proof of Theorem B

Let K be isotropic, 𝔼ρ³ = 1, and suppose (2.2): L ≤ J. By Lemma 2(c) R lies in one of the cells of Lemma 6. All numbers below are those of this cell, and ρ stands for ρ(w).

1. By (M) and (6.1) 𝔼ρ⁴ ≤ M₄. So θ = 𝔼ρ⁴/(2R)^{1/2} ≤ min(1, M₄/(2R₁)^{1/2}), and Z ≤ z_m by Lemma 2(d) and (z).
2. By Lemma 4 (with d = c, d₀ = c₀), (V) and (6.1) 𝔼(Z−1)² ≤ v. By Lemma 5 J ≤ A'+C'𝔼(Z−1)² ≤ A'+C'v.
3. By (2.2), 1., 2. and (κ) log(1+D) = log V ≤ ¾log M₄ + A' + C'v ≤ log(1+D_m), so 0 ≤ D ≤ D_m. As log(1+D) is concave in D, log(1+D) ≥ κD.
4. As 𝔼y = 0 and Q ≥ 0, −𝔼W(ρ) = 𝔼Q(ρ) ≥ 0, and by (Q) and (6.1) 𝔼Q(ρ) ≤ Q̄. So (𝔼W(ρ))² ≤ Q̄𝔼Q(ρ), and Lemma 3 gives D ≥ 𝔼[24W² − 24Q̄Q − 16(W−kX−k₀)²].
5. log 𝔼ρ⁴ ≤ 𝔼ρ⁴/M₀ − 1 + log M₀, because log s ≤ s−1. By Lemmas 5 and 4 J ≤ A + C𝔼(Z−1)² ≤ A + C𝔼[y²/25 + (16/225)(y−dX−d₀)²].

By 3., 4., 5., the definition of F and (6.1)

0 ≥ L − J = log(1+D) − ¾log 𝔼ρ⁴ − J ≥ 𝔼[F(ρ) + μy − bG₂] ≥ 𝔼F(ρ).

In all cells but the first F > 0 on I, a contradiction. In the first cell 0 ≥ 𝔼F(ρ) ≥ ½𝔼(ρ−1)²; so ρ = 1 almost everywhere, and by continuity everywhere: K is the unit ball. This proves Theorem B. ∎

## 8. Proof of Theorem A

Let K be as in Theorem A. By Section 1 every linear image of K satisfies the same hypothesis. Let TK be isotropic. By Proposition 1 (n = 4, 4⁵κ₄² = 256π⁴) S(TK)⁴(∫A_{TK}⁴)⁵ ≤ 256π⁴|TK|³(∫A_{TK}⁵)⁴. By Theorem B there is equality and TK is a ball. So K is an ellipsoid. ∎

## 9. Special cases and sharpness

1. *Ellipsoids.* The ball satisfies the hypothesis of Theorem A, hence every ellipsoid does (Section 1). For K = TBⁿ we have h_K(u) = |T^tu| and A_K(u) = |det T|κ_{n−1}/|T^tu|, so h_K A_K is constant and there is equality in Hölder's inequality; there is equality in the Blaschke–Santaló inequality, too. So L = J for every ellipsoid in every position (test: for the ellipsoids of revolution with the half axes (2,1,1,1) and (½,1,1,1) L and J agree to 10 digits; this also tests the constants in (2.1)). Therefore Theorem B is false without the word "isotropic", as far as the case of equality is concerned.
2. *Second order at the ball.* For ρ = 1+εφ with φ of even degree k ≥ 2: L = ε²(k(k+2)/2 − 3/2)‖φ‖² + O(ε³) and J = (45/2)ε²(k+1)^{−2}‖φ‖² + O(ε³). For k = 2 both are (5/2)ε²‖φ‖², for k = 4 they are (21/2)ε²‖φ‖² and (9/10)ε²‖φ‖². So the inequality has no room in degree 2, which isotropy removes, and a factor 11.7 in degree 4.
3. *Sharp steps.* r = min h for the cube and for B³×[−1,1], and max ρ = √5·r for double cones, by the cases of equality in Lemma 1.
4. *Room in the remaining one-variable problem.* Over all laws of ρ with at most 4 atoms that satisfy the conditions of Section 6, the quotient of the lower bound of log V and the upper bound of ¾log 𝔼ρ⁴ + J is at least 1.20 (`moment_problem.py`, floating point). The smallest value belongs to a ball with far points of very small measure. Its size explains why few cells are enough.

## 10. Checks by computer

*Rigorous (part of the proof).* `verify_certificate.py certificate_short.json` (ball arithmetic, library FLINT): all 20 cells verified.
*Second rigorous program.* `verify2.cpp` (input written by `to_text.py`; output `verify2.txt`) checks all inequalities of Lemma 6 again, with other means: long double intervals with outward rounding after every operation, its own series for the logarithm and for π, plain interval evaluation without derivative formulas (996 483 boxes). All 20 cells verified.
*Negative control.* Eleven small wrong changes of single numbers of one cell (for example Q̄ − 0.001, k + 0.002, μ + 0.05) are all rejected by the first program, each at the inequality in which the number occurs.

*Evidence only.*
- `check_bodies.py` (outputs `check_bodies.txt`, `check_bodies_2.txt`): 50 polytopes in isotropic position: cube, cross-polytope, 24-cell, double cones, cylinder, products, joins, balls with spikes, a perturbation of degree 4, 36 random polytopes. All steps hold: min h/r ≥ 1.00, max ρ/(√5r) ≤ 1.00, 𝔼|∇W|²/D ≤ 1.00, Lemma 3 with the best k, k₀ (quotient ≥ 1.42), Lemma 4 (quotient ≤ 0.93). The quotient L/J is at least 13.0, and R ≤ 0.566.
- `refute_revolution.py` (output `refute_revolution.txt`): minimization of L/J over isotropic bodies of revolution with piecewise linear profile. 42 runs from random starts; the smallest quotient found is 10.8, for a profile close to a truncated double cone (the second-order value at the ball is 11.7). (A first version of this program reported the value 0.13 for one profile. This was an error of the program: the body was a cylinder with the ratio 5·10⁶ of its dimensions, and the quadrature on the sphere failed before the body was rescaled; the mean of Z was 0.6 instead of 1. With the isotropic scale from exact one-dimensional integrals the same body has L/J = 23.5, like every cylinder.)

*Files in* `code_blind_A/`: `find_certificate.py`, `make_certificate.py` → `certificate.json` (search); `round_certificate.py` → `certificate_short.json`, `certificate_table.md` (rounding); `verify_certificate.py`, `to_text.py`, `verify2.cpp` (rigorous checks); `check_bodies.py`, `refute_revolution.py`, `moment_problem.py` (evidence).

## 11. Literature

Searched after the proofs were written down (12:09–12:10 PT; seven arXiv queries, two web searches).
- *Problem 8.* M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, *A solution to the fifth and the eighth Busemann–Petty problems in a small neighborhood of the Euclidean ball*, arXiv:2101.08384 (Adv. Math. 390 (2021)): positive answer for all n ≥ 3 for bodies close to the ball. They state the invariance under T ∈ GL(n) with the constant C|det T|^{1−n}, as in Section 1. I found no global result for any n ≥ 3 in the literature.
- *Proposition 1 is known.* With f_K = C A_K^{n+1} the affine surface area is Ω(K) = ∫f_K^{n/(n+1)}du = C^{n/(n+1)}∫A_K^n du, and the claim is the classical affine isoperimetric inequality Ω(K)^{n+1} ≤ n^{n+1}κ_n²|K|^{n−1} (Blaschke, Santaló, Petty). What is used here is the application to Problem 8.
- *Lemma 1* is of a classical type (Hensley 1980 for sections of isotropic bodies).
- *Verdict.* Theorems A and B for n = 4: new as far as I can tell.

## 12. What was used, disclosures

- *Imported:* the Blaschke–Santaló inequality (Section 1), the Brunn–Minkowski theorem (Section 3), the spectrum of the Laplacian on S³ and the Funk–Hecke formula (Sections 4, 5), Hölder's and Jensen's inequalities; the arithmetic of the library FLINT in the first program, IEEE arithmetic in the second one (Lemma 6).
- *Files opened:* the common rules, `blind_statements_A.md`, and `targets/volume-product-intersection-body/constructor_A.md` (allowed). From the latter: the plan (Proposition 1 against an inequality in isotropic position), the analogues of Lemmas 1–4, the function under the Dirichlet integral, and its errata on the classical origin of Proposition 1. What was added here: the moment condition 𝔼ρ⁶ = 2R𝔼ρ⁴ with multipliers, free coefficients k, d for the part of degree 2, the two-point bound (Lemma 5(ii)), and Lemma 5(i) without a smallness condition. No other file of the target folder and none of the forbidden folders was opened or listed. When I looked up the size of the allowed file, I saw the names of the files in its folder, not their contents.
- The hints file `blind_hints_A.md` was not opened: level 1.
- The searches showed no text from a copy of this repository.
- No git command that writes was used.
