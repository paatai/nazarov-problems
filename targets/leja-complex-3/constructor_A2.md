Curated by Paata Ivanisvili

# N162: a Key Lemma for complex points on flat convex arcs; polynomial Lebesgue constants of Leja sequences on sets with corners

Problem N162 (Lebesgue constants of Leja points in the complex plane). Source: V. Andrievskii, F. Nazarov, *A simple upper bound for Lebesgue constants associated with Leja points on the real line*, J. Approx. Theory 275 (2022), Art. 105699, arXiv:2111.04607v1 (read in full; quoted as [AN]).
Constructor A2. Started 02:35 PT, Tuesday 22 December 2026. Sketch and rejected ideas: `SKETCH_A2.md`.

**STATUS: PARTIAL. PROVED (constructor's proof, not yet audited): Theorems A and B below.**
Theorem A is a Key Lemma in the sense of [AN, Lemma 2] for complex points: the comparison product I_τ is at most a power of D/Δ for all points on a *flat convex arc*, i.e. an arc of the graph of a convex function whose total turning is at most θ_0 = arctan(1/6) (about 9.4°). Corners are allowed, in any number, even a dense set of them; the points need not be ordered or structured in any way.
Theorem B follows: every τ-Leja sequence (any 0 < τ ≤ 1, any starting point) of a compact set K on such an arc satisfies the bound of [AN] with other exponents; if K is uniformly perfect, Λ_n ≤ C n^C and |w_n'(x_k)| ≥ C^{-1}n^{-C}‖w_n‖_K. Examples: the bent segment [e^{iβ},0] ∪ [0,1] with π − β ≤ θ_0; the union of two middle-third Cantor sets on its two sides; every uniformly perfect compact subset of a polygonal convex arc of turning ≤ θ_0.
**Not claimed:** arcs of larger turning, closed curves with corners (e.g. the boundary of a square), cusps, general uniformly perfect sets. No explicit constants are optimized.

---

## 0. Claims

**Definitions.**
- A *convex arc of turning at most θ* (0 ≤ θ < π/2) is a set Γ = M({t + ih(t): t ∈ J}), where M is a rigid motion of ℂ, J ⊂ ℝ is a compact interval, h: J → ℝ is convex, and all chord slopes (h(v)−h(u))/(v−u), u < v in J, lie in an interval [σ_1,σ_2] with arctan σ_2 − arctan σ_1 ≤ θ. (h need not be differentiable; Γ may have corners.)
- θ_0 := arctan(1/6).
- For q ≥ 1, 0 < τ ≤ 1 and x_0, …, x_q ∈ ℂ with x_j ≠ x_0 for 1 ≤ j ≤ q, following [AN, (3.1)],

  I_τ(x_0,…,x_q) := min_{0=n_0<n_1<…<n_m=q} τ^{−m} ∏_{l=0}^{m−1} ∏_{n_l ≤ j < n_{l+1}} |x_{n_{l+1}} − x_j| / ∏_{j=1}^{q} |x_0 − x_j|.

- For a compact infinite set K ⊂ ℂ, a sequence (x_j)_{j≥0} ⊂ K is *τ-Leja* if |w_j(x_j)| ≥ τ‖w_j‖_K for all j ≥ 1, w_j(z) = ∏_{i<j}(z − x_i); x_0 ∈ K is arbitrary. Λ_n is the Lebesgue constant of interpolation at x_0, …, x_{n−1} on C(K). For regular K, g is the Green function of the unbounded component of ℂ∖K with pole at ∞, extended by 0, and G(δ) := max{g(z): dist(z,K) ≤ 2δ}.

> **Theorem A (Key Lemma for flat convex arcs).** There is an absolute constant C_0 with the following property. Let Γ be a convex arc of turning at most θ_0, 0 < τ ≤ 1, q ≥ 1, and x_0, …, x_q ∈ Γ with x_q ≠ x_0. Let 0 < Δ ≤ D with |x_j − x_0| ≤ D for 1 ≤ j ≤ q and |x_j − x_0| ≥ Δ for 1 ≤ j ≤ q−1. Then
>  I_τ(x_0,…,x_q) ≤ C_0 τ^{−3} (D/Δ)^{C_0 + 15 log(1/τ)}.
> No lower bound for |x_q − x_0| is assumed.

> **Theorem B.** Let K be an infinite compact regular subset of a convex arc of turning at most θ_0, and let (x_j) be a τ-Leja sequence of K. For all n ≥ 1 and δ > 0, with D := diam K and B := C_0 τ^{−3}(D e^{nG(δ)}/(τδ))^{C_0+15log(1/τ)} (and B := C_0τ^{−3} if De^{nG(δ)} < τδ):
> 1. max_{0≤k<n} ‖L_{k,n}‖_K ≤ B, hence Λ_n ≤ nB;
> 2. |w_n′(x_k)| ≥ ‖w_n‖_K/(D·B) for 0 ≤ k < n.
> If moreover g(z) ≤ A dist(z,K)^b for dist(z,K) ≤ δ_1 (in particular if K is uniformly perfect), then Λ_n ≤ C n^C and |w_n′(x_k)| ≥ C^{−1}n^{−C}‖w_n‖_K for all n ≥ 1, 0 ≤ k < n, with C = C(K,τ).

> **Corollary (examples).** Theorem B gives polynomial growth of Λ_n for τ-Leja sequences (all τ ∈ (0,1], all starting points) on:
> (a) the bent segment [e^{iβ},0] ∪ [0,1], π − θ_0 ≤ β ≤ π, whose outer boundary has a corner at 0;
> (b) 𝒞 ∪ e^{iβ}𝒞, 𝒞 the middle-third Cantor set, β as in (a);
> (c) every uniformly perfect compact subset of a polygonal convex arc of turning ≤ θ_0, and of the graph of h(t) = ε Σ_k 2^{−k}|t − r_k| on a compact interval, (r_k) dense in ℝ, ε small: here the corners are dense.

**Claim ledger.**

| Claim | Tag |
|---|---|
| Lemma 0 (AN reduction), Separation Lemma for K ⊂ ℂ | [proved] (from [AN], proofs valid in ℂ) |
| Lemma 1 (normal form at a base point) | [proved] |
| Lemma 2 (two balanced references on a flat convex arc) | [proved]; checked numerically (`code_A2/check_convex_inequality.py`) |
| Lemma 3 (one reference on one side) | [proved] |
| Theorem A | [proved]; checked numerically by exact minimization over switching sequences (`code_A2/check_key_lemma.py`) |
| Theorem B, Corollary | [proved] (Hölder continuity of g for uniformly perfect K is quoted) |
| Lemma 2(i) for chord slopes up to about 0.7 | [numerical] |
| Failure of Lemma 2(i) for turning > π/4 | [proved] (Section 7.1, far-field computation) |

**Constants.** κ := 1/5, T := tan θ_0 = 1/6. C_0, C_1, C_2, C_3 are absolute constants. log is the natural logarithm; log 0 = −∞.

---

## 1. Reductions from [AN]

### Lemma 0. Let (x_j) be τ-Leja for K, n ≥ 1, 0 ≤ k < n, x ∈ K, x ≠ x_k. Then the nodes are distinct and |L_{k,n}(x)| ≤ I_τ(x_k, x_{k+1}, …, x_{n−1}, x).
*Proof* ([AN, Section 3]; the argument is algebraic). For j ≥ 1, ‖w_j‖_K > 0 because K is infinite, so |w_j(x_j)| > 0 and x_j ∉ {x_0,…,x_{j−1}}. Let y_0 = x_k, y_i = x_{k+i} for 1 ≤ i < q := n−k, y_q = x, and let 0 = n_0 < … < n_m = q. For 1 ≤ i and y ∈ K, |w_{k+i}(y)| ≤ τ^{−1}|w_{k+i}(x_{k+i})| (τ-Leja at x_{k+i}, k+i ≥ 1), and for i = 0 the same holds if k ≥ 1, while w_0 = 1 if k = 0. Starting with ∏_{j<n}|x − x_j| = |w_{k+n_{m−1}}(x)|·∏_{n_{m−1}≤i<q}|x − y_i| and applying this at y_{n_{m−1}}, then at y_{n_{m−2}}, …, y_{n_0} = x_k, we get
 ∏_{j<n}|x − x_j| ≤ τ^{−m} ∏_{j<k}|x_k − x_j| ∏_{l=0}^{m−1}∏_{n_l≤i<n_{l+1}}|y_{n_{l+1}} − y_i|.
Divide by |x − x_k|·|w_n′(x_k)| = ∏_{i=1}^{q}|y_0 − y_i|·∏_{j<k}|x_k − x_j| and minimize over the switching sequences. ∎

**Separation Lemma** ([AN, Lemma 1]). If K is regular, then |x_i − x_j| ≥ τδe^{−nG(δ)} for all δ > 0 and 0 ≤ i ≠ j < n. (The proof uses only the Bernstein–Walsh inequality |p(z)| ≤ ‖p‖_K e^{deg p·g(z)} and Cauchy's estimate; it is valid for every regular compact K ⊂ ℂ.)

---

## 2. Normal form at a base point

**Lemma 1.** Let Γ be a convex arc of turning at most θ < π/2 and z_0 ∈ Γ. There is a rigid motion R with R(z_0) = 0 such that R(Γ) is the graph {t + ih(t): t ∈ J} of a convex function h on a compact interval J ∋ 0 with h(0) = 0, h ≥ 0, and all chord slopes of h lie in [−tan θ, tan θ].

*Proof.* We may assume Γ = {t + ih_1(t): t ∈ J_1}, chord slopes of h_1 in [σ_1,σ_2], arctan σ_2 − arctan σ_1 ≤ θ. Let z_0 = t_0 + ih_1(t_0). Chord slopes from t_0 to points on its right are nondecreasing in the endpoint and ≥ σ_1; let σ_0 be their infimum if t_0 < max J_1, and otherwise the supremum of the chord slopes from the left. By convexity (chord slopes from the left of t_0 are ≤ σ_0 ≤ chord slopes to the right), h_1(t) ≥ h_1(t_0) + σ_0(t−t_0) on J_1, and σ_0 ∈ [σ_1,σ_2]. Put φ_0 = arctan σ_0 and R(z) = e^{−iφ_0}(z − z_0).
For u < v in J_1, z_v − z_u = (v−u)(1+iσ_{uv}) with σ_{uv} ∈ [σ_1,σ_2], so R(z_v) − R(z_u) = |z_v − z_u|e^{iψ}, ψ = arctan σ_{uv} − φ_0 ∈ [−θ,θ]. Since θ < π/2, Re R(z_v) is strictly increasing in v: R(Γ) is the graph of a function h over a compact interval, with chord slopes tan ψ ∈ [−tan θ, tan θ]. Convexity: for u < v < w, z_v lies on or below the segment [z_u,z_w] iff the cross product (z_v − z_u)×(z_w − z_u) ≥ 0 (x×y := Im(x̄y)); this condition and the order of the abscissas are preserved by R, so h is convex. Finally Im R(z_v) = (v−t_0)(1+σ²)^{1/2} sin(arctan σ − φ_0) with σ the slope of the chord between t_0 and v; σ ≥ σ_0 if v > t_0 and σ ≤ σ_0 if v < t_0, so Im R(z_v) ≥ 0. Thus h ≥ 0 = h(0). ∎

**Notation for Sections 3–4.** h is convex on J ∋ 0, h ≥ 0 = h(0), and all chord slopes of h lie in [−T,T], T = 1/6; z(t) = t + ih(t). For u < v, σ(u,v) is the slope of the chord over [u,v]. For u < v < w, σ(u,v) ≤ σ(u,w) ≤ σ(v,w). Since |h(t)| = |t||σ| with σ the chord slope between 0 and t,
 |t| ≤ |z(t)| ≤ (1+T²)^{1/2}|t| =: C_T|t|, C_T < 1.014. (2.1)

---

## 3. The elementary inequalities

For a, b > 0 with −a, b ∈ J let Y^− = z(−a), Y^+ = z(b), α = b/(a+b), β = a/(a+b) (so α + β = 1, αa = βb), and for t ∈ J∖{0}
 Φ(t) = Φ(t; a, b) := α log|z(t) − Y^−| + β log|z(t) − Y^+| − log|z(t)| ∈ [−∞,∞).

**Lemma 2.** (i) If t ∉ (−e^{−κ}a, e^{−κ}b), then Φ(t) ≤ 0.
(ii) If 0 < t < e^{−κ}b, then Φ(t) ≤ C_2[log(b/t) + log(min(a,b)/min(a,t))]. If −e^{−κ}a < t < 0, then Φ(t) ≤ C_2[log(a/|t|) + log(min(a,b)/min(|t|,b))]. All logarithms on the right are ≥ 0.

*Proof.* If t = −a or t = b, Φ = −∞. Otherwise, with f(s) := ½log(1+s²) and with s_0, s_−, s_+ the slopes of the chords between t and 0, −a, b respectively,
 Φ = Φ_0 + Ψ, Φ_0 := α log|t+a| + β log|t−b| − log|t|, Ψ := αf(s_−) + βf(s_+) − f(s_0), (3.1)
because |z(t) − z(u)| = |t−u|(1+s²)^{1/2} for the chord slope s. We use: 0 ≤ f(s) ≤ s²/2; f′(s) = s/(1+s²); f″ = (1−s²)/(1+s²)² ≤ 1; hence f(s) ≤ f(s_0) + f′(s_0)(s−s_0) + ½(s−s_0)².

By the reflection t ↦ −t (h(−·) is convex, ≥ 0, with the same slope bounds; a and b, α and β are exchanged) we may assume t > 0. Let η_+ := σ(0,b) = h(b)/b ≥ 0 and η_− := −σ(−a,0) = h(−a)/a ≥ 0; both are ≤ T. For t > 0 we have s_0 = h(t)/t ≥ 0, and from h(t) − h(−a) = ts_0 − aη_−
 s_− − s_0 = −a(η_− + s_0)/(t+a). (3.2)

*(ii).* 0 < t < e^{−κ}b, so log(b/t) > κ. Since Ψ ≤ max(f(s_−), f(s_+)) ≤ T²/2, Ψ ≤ (T²/(2κ))log(b/t). For Φ_0 = α log(1+a/t) + β log((b−t)/t) ≤ α log(1+a/t) + β log(b/t):
– if a ≤ t: Φ_0 ≤ log 2 + log(b/t) ≤ (1 + κ^{−1}log 2)log(b/t);
– if a > t: log(1+a/t) ≤ log(2a/t), so Φ_0 ≤ log 2 + log(a^αb^β/t), and a^αb^β ≤ αa + βb = 2ab/(a+b) ≤ 2min(a,b); so Φ_0 ≤ log 4 + log(min(a,b)/t), and min(a,t) = t. If min(a,b) ≥ e^κt, then log 4 ≤ κ^{−1}log 4·log(min(a,b)/t). If min(a,b) < e^κt, then min(a,b) = a (as b > e^κt), and Φ_0 ≤ log 4 + κ ≤ κ^{−1}(log 4+κ)log(b/t).
So (ii) holds with C_2 := κ^{−1}(log 4+κ) + T²/(2κ).

*(i), case A: t > b.* Then 0 ≤ η_+ ≤ s_0 ≤ s_+ ≤ T (three-chord inequality for 0 < b < t). Since h(t) = bη_+ + (t−b)s_+ = ts_0,
 s_+ − s_0 = b(s_+ − η_+)/t, 0 ≤ s_+ − η_+ ≤ T. (3.3)
From (3.2), (3.3), and ts_0 = bη_+ + (t−b)s_+,
 α(s_−−s_0) + β(s_+−s_0) = (ab/(a+b))·[(s_+−η_+)(t+a) − (η_−+s_0)t]/(t(t+a)) = (ab/(a+b))·[(a+b)(s_+−η_+) − t(η_++η_−)]/(t(t+a)) ≤ abT/(t(t+a)).
As 0 ≤ f′(s_0) ≤ s_0 ≤ T, the first-order part of Ψ is ≤ T²ab/(t(t+a)). By (3.2), α(s_−−s_0)² ≤ (b/(a+b))·4T²a²/(t+a)² ≤ 4T²ab/(t+a)²; by (3.3), β(s_+−s_0)² ≤ T²ab²/((a+b)t²). With x := a/t > 0 and y := b/t ∈ (0,1):
 Ψ ≤ T²xy·[1/(1+x) + 2/(1+x)² + y/(2(x+y))]. (3.4)
On the other hand Φ_0 = α log(1+x) + β log(1−y) with α = y/(x+y), β = x/(x+y). Use log(1+x) ≤ x − x²/(2(1+x)) for x ≥ 0 (the difference of the two sides vanishes at 0 and has derivative x²/(2(1+x)²) ≥ 0) and log(1−y) ≤ −y − y²/2:
 Φ_0 ≤ −xy·[x/(1+x) + y]/(2(x+y)). (3.5)
If x ≤ 1: x/(1+x) ≥ x/2, so Φ_0 ≤ −xy/4, and Ψ ≤ (7/2)T²xy; Φ ≤ xy(7T²/2 − 1/4) ≤ 0 since T² = 1/36 < 1/14.
If x > 1: the bracket in (3.4) is ≤ 1/x + 2/x + 1/(2x) = 7/(2x), so Ψ ≤ (7/2)T²y; and x/(1+x) > 1/2, x+y < 2x give Φ_0 ≤ −xy/(4(x+y)) ≤ −y/8. So Φ ≤ y(7T²/2 − 1/8) ≤ 0 since T² < 1/28.

*(i), case B: e^{−κ}b ≤ t < b.* By (3.2), s_−−s_0 ≤ 0 and |s_−−s_0| ≤ 2Ta/(t+a); f′(s_0) ≥ 0. So Ψ ≤ α[f(s_−)−f(s_0)] + βf(s_+) ≤ ½α(s_−−s_0)² + βT²/2 ≤ 2T²αa²/(t+a)² + βT²/2. As t+a ≥ e^{−κ}(a+b), αa²/(t+a)² ≤ e^{2κ}β·ab/(a+b)² ≤ e^{2κ}β/4. Hence Ψ ≤ βT²(e^{2κ}+1)/2 < 0.035β. And ([AN, Elementary Inequality 1])
 Φ_0 ≤ αa/t + β log((b−t)/t) ≤ αe^κa/b + β log(e^κ−1) = β(e^κ + log(e^κ−1)) < −0.28β.
So Φ < 0. ∎

**Lemma 3.** Let s, t ∈ J, s, t > 0. If t ≥ e^{−κ}s, then |z(s) − z(t)| ≤ |z(t)|. If t < e^{−κ}s, then |z(s) − z(t)| ≤ |z(s)|.
*Proof.* Let X = z(s), z = z(t); h(s)h(t) ≥ 0 and h(s)² ≤ T²s², h(t)² ≤ T²t². |z|² − |X−z|² = 2(st + h(s)h(t)) − |X|² ≥ 2st − (1+T²)s² ≥ (2e^{−κ} − 1 − T²)s² > 0 in the first case; |X|² − |X−z|² = 2(st + h(s)h(t)) − |z|² ≥ (2e^κ − 1 − T²)t² > 0 in the second. ∎

---

## 4. Proof of Theorem A

I_τ is invariant under rigid motions, so by Lemma 1 (with z_0 = x_0 and θ = θ_0) we may assume x_0 = 0 and that all x_j lie on the graph of a function h as in Section 3. After the reflection z ↦ −z̄ (which preserves the assumptions on h) also t_q > 0, where t_j := Re x_j; t_j ≠ 0 for 1 ≤ j ≤ q, because x_j ≠ 0 and h is a function. By (2.1), |t_j| ≤ D for 1 ≤ j ≤ q and |t_j| ≥ Δ′ := Δ/C_T for 1 ≤ j ≤ q−1. Put 𝓛 := log(D/Δ′) ≥ 0.

**Switching sequences.** For N ⊂ {1,…,q−1} define references X_{q−1} := x_q and X_{j−1} := x_j if j ∈ N, X_{j−1} := X_j if j ∉ N (1 ≤ j ≤ q−1). If N = {n_1<…<n_{m−1}}, n_0 = 0, n_m = q, then X_j = x_{n_{l+1}} for n_l ≤ j < n_{l+1}, and m = |N|+1. So I_τ = min_N τ^{−(|N|+1)}Π_N with
 Π_N := ∏_{j=0}^{q−1}|X_j−x_j| / ∏_{j=1}^q|x_j| = (|X_0|/|x_q|)·∏_{j=1}^{q−1}|X_j−x_j|/|x_j|. (4.1)
We choose N at random (depending on the points). Since the minimum is at most the geometric mean,
 log I_τ ≤ 𝔼(|N|+1)·log(1/τ) + 𝔼 log Π_N. (4.2)

**Step 1 (nodes on the side of x_q).** Let q′ := max{1 ≤ j ≤ q−1: t_j < 0}, or q′ := 0 if there is no such j. For j = q−1, …, q′+1 put j ∈ N iff t_j < e^{−κ}Re X_j. All references used here have positive abscissas. By Lemma 3, |X_j−x_j|/|x_j| ≤ |X_j|/|X_{j−1}| for q′ < j ≤ q−1 (if j ∉ N the left side is ≤ 1 = |X_j|/|X_{j−1}|; if j ∈ N it is ≤ |X_j|/|x_j|). Hence
 ∏_{j=q′+1}^{q−1}|X_j−x_j|/|x_j| ≤ |x_q|/|X_{q′}|. (4.3)
Let S_1 be the number of switches in Step 1. If S_1 ≥ 1, X_{q′} is one of x_1, …, x_{q−1}, so Re X_{q′} ≥ Δ′, and Re X_{q′} < e^{−κS_1}t_q ≤ e^{−κS_1}D; so S_1 ≤ κ^{−1}𝓛. This is also true if S_1 = 0.

If q′ = 0, then Π_N ≤ 1 by (4.1) and (4.3), and log I_τ ≤ (1+κ^{−1}𝓛)log(1/τ). From now on let q′ ≥ 1.

**Step 2 (two references).** Put Y_1^− := x_{q′}, Y_1^+ := X_{q′}, a_1 := −t_{q′} > 0, b_1 := Re X_{q′} > 0, and q′ ∈ N with probability α_1 = b_1/(a_1+b_1). So X_{q′−1} = Y_1^± with probabilities β_1 = a_1/(a_1+b_1) and α_1, respectively (β_1 for Y_1^+).
For j = q′−1, …, 1 we keep a *state* (Y_s^−,Y_s^+), a_s := −Re Y_s^− > 0, b_s := Re Y_s^+ > 0, α_s := b_s/(a_s+b_s), β_s := a_s/(a_s+b_s), such that X_j = Y_s^− with probability α_s and X_j = Y_s^+ with probability β_s, where s is the state before step j. The states are deterministic; only the choice of the reference is random. At step j:
- if t_j ∉ (−e^{−κ}a_s, e^{−κ}b_s): j ∉ N, the state does not change;
- if 0 < t_j < e^{−κ}b_s (a *change on the right*): new state Y_{s+1}^− = Y_s^−, Y_{s+1}^+ = x_j, so a_{s+1} = a_s, b_{s+1} = t_j < b_s, α_{s+1} < α_s. If X_j = Y_s^+, put j ∈ N; if X_j = Y_s^−, put j ∈ N with probability 1 − α_{s+1}/α_s, independently of the previous choices. Then X_{j−1} = Y_{s+1}^− with probability α_{s+1}, and X_{j−1} = Y_{s+1}^+ with probability β_{s+1};
- if −e^{−κ}a_s < t_j < 0 (a *change on the left*): the same with the two sides exchanged.
Let f be the index of the last state.

By construction 𝔼 log(|X_j−x_j|/|x_j|) = Φ(t_j; a_s, b_s) for 1 ≤ j < q′ (state s before step j), the references being z(−a_s) and z(b_s). If the state does not change at j, this is ≤ 0 by Lemma 2(i). At a change on the right, Lemma 2(ii) bounds it by C_2[log(b_s/b_{s+1}) + log(min(a_s,b_s)/min(a_{s+1},b_{s+1}))], since a_{s+1} = a_s, b_{s+1} = t_j; similarly on the left. Summing over the changes,
 Σ_{1≤j<q′}𝔼 log(|X_j−x_j|/|x_j|) ≤ C_2[log(a_1/a_f) + log(b_1/b_f) + log(min(a_1,b_1)/min(a_f,b_f))]. (4.4)

For j = q′, |X_{q′}−x_{q′}| ≤ |Y_1^+| + |Y_1^−|. With (4.1), (4.3), (4.4) and (2.1),
 𝔼 log Π_N ≤ 𝔼 log|X_0| − log|Y_1^+| + log((|Y_1^+|+|Y_1^−|)/|Y_1^−|) + (4.4)
 ≤ log C_T + α_f log a_f + β_f log b_f + log(1/a_1 + 1/b_1) + (4.4), (4.5)
because X_0 = Y_f^− with probability α_f and Y_f^+ with probability β_f (if q′ = 1, then f = 1), |Y^±| ≤ C_T·|Re Y^±| and 1/|Y_1^−| + 1/|Y_1^+| ≤ 1/a_1 + 1/b_1.

*Number of switches.* In Step 2 the expected number is α_1 ≤ 1 at j = q′ plus at most 1 per change of state. Each change multiplies a_sb_s by a factor < e^{−κ}. a_s ≥ Δ′ for all s (they are |t_j| for 1 ≤ j ≤ q−1), and a_s, b_s ≤ D.

*Case I: b_1 ≥ Δ′.* Then all a_s, b_s ∈ [Δ′, D]. The number of changes is ≤ κ^{−1}log(a_1b_1/(a_fb_f)) ≤ 2κ^{−1}𝓛, so 𝔼|N|+1 ≤ 2 + 3κ^{−1}𝓛. In (4.5), α_f log a_f + β_f log b_f ≤ log D, log(1/a_1+1/b_1) ≤ log(2/Δ′), and (4.4) ≤ 3C_2𝓛. So 𝔼 log Π_N ≤ log(2C_T) + (3C_2+1)𝓛.

*Case II: b_1 < Δ′.* If S_1 ≥ 1, then b_1 = Re X_{q′} ≥ Δ′; so S_1 = 0 and b_1 = t_q. A change on the right would need Δ′ ≤ t_j < e^{−κ}b_s ≤ b_1, which is impossible; so b_s = b_1 for all s, and min(a_s,b_s) = b_1 < Δ′ ≤ a_s. The number of changes is ≤ κ^{−1}log(a_1/a_f) ≤ κ^{−1}𝓛, so 𝔼|N|+1 ≤ 2 + κ^{−1}𝓛. In (4.5), (4.4) ≤ C_2log(a_1/a_f) ≤ C_2𝓛, and with u := b_1/a_f < 1: α_f log a_f + β_f log b_1 = log b_1 + α_f log(1/u), α_f = u/(1+u) ≤ u, u log(1/u) ≤ 1/e. So
 α_f log a_f + β_f log b_1 + log(1/a_1+1/b_1) ≤ log(1+b_1/a_1) + 1/e ≤ log 2 + 1/e,
and 𝔼 log Π_N ≤ log(2C_T) + 1/e + C_2𝓛.

**Conclusion.** In all cases 𝔼|N|+1 ≤ 2 + 15𝓛 and 𝔼 log Π_N ≤ C_3(1+𝓛), C_3 := 3C_2 + 2. By (4.2), with 𝓛 = log(D/Δ) + log C_T and 15log C_T < 1,
 log I_τ ≤ (3 + 15log(D/Δ))log(1/τ) + C_3(1 + log C_T) + C_3log(D/Δ),
which is Theorem A with C_0 := max(C_3, e^{C_3(1+log C_T)}). ∎

*Remark (why the convexity is needed).* For references Y^± of a base point x_0 and a far point z, Φ = −Re[(αY^−+βY^+−x_0)/(z−x_0)] + O(|z−x_0|^{−2}). With the balance αa = βb along a supporting line at x_0, αY^−+βY^+−x_0 = iη with η ≥ 0 (convexity), and the first-order term is −η Im(z−x_0)/|z−x_0|² ≤ 0, because every point of the arc lies on the upper side of the supporting line. For a non-convex flat curve both signs occur and the first-order terms, summed over the points at distances between r and D, can be of order r/Δ. The second-order term is −ab cos(2ψ)/(2|z−x_0|²) + …, ψ the angle between z−x_0 and the supporting line; it is ≤ 0 if the turning is less than π/4.

---

## 5. Proof of Theorem B and of the Corollary

**Theorem B.** Let 0 ≤ k < n and x ∈ K. If x = x_k, L_{k,n}(x) = 1 ≤ B. If x ≠ x_k, Lemma 0 gives |L_{k,n}(x)| ≤ I_τ(x_k,…,x_{n−1},x). All these points lie on the arc and within D = diam K of x_k, and |x_j − x_k| ≥ Δ := min(D, τδe^{−nG(δ)}) for k < j < n by the Separation Lemma. Theorem A with this Δ gives |L_{k,n}(x)| ≤ B. (If k = n−1 there are no intermediate points; Theorem A with q = 1 applies.) So Λ_n ≤ Σ_k‖L_{k,n}‖_K ≤ nB. For x ∈ K, |w_n(x)| = |x−x_k||w_n′(x_k)||L_{k,n}(x)| ≤ D B|w_n′(x_k)|, which is part 2.
If g(z) ≤ A dist(z,K)^b for dist(z,K) ≤ δ_1, take δ := min(δ_1/2, n^{−1/b}); then nG(δ) ≤ 2^bA, and D e^{nG(δ)}/(τδ) ≤ C(K)τ^{−1}n^{1/b}, so B ≤ C(K,τ)n^{C(K,τ)}. Uniformly perfect compact sets have this property (L. Carleson, V. Totik, Acta Sci. Math. (Szeged) 70 (2004), 557–608, pp. 562–563; quoted as in [AN] and on the sheet). ∎

**Corollary.** (a) The set {t + ih(t)}, h(t) = t tan β for cos β ≤ t ≤ 0 and h(t) = 0 for 0 ≤ t ≤ 1, is [e^{iβ},0] ∪ [0,1]; h is convex (slopes tan β ≤ 0, then 0), chord slopes in [tan β, 0], turning π − β ≤ θ_0. A segment is a continuum, so K is regular and g(z) ≤ C dist(z,K)^{1/2} near K (Beurling).
(b) 𝒞 is uniformly perfect, and so is the union of two uniformly perfect compact sets with a common point (for x in one of them and r ≤ diam K, an annulus with a smaller ratio meets the same set, because each of the two sets has diameter ≥ ½ diam K). It lies on the arc of (a).
(c) A polygonal convex arc of turning ≤ θ_0 is a convex arc in the sense above. h(t) = εΣ_k2^{−k}|t−r_k| is convex, with chord slopes in [−ε,ε] (Σ_k2^{−k} ≤ 1 for k ≥ 1), and it is not differentiable at any r_k. ∎

---

## 6. Numerics (evidence only, single process)

- `code_A2/check_convex_inequality.py` (output `check_convex_inequality.out`): for random convex configurations (3·10^6 for each T), max Φ outside the switching interval is ≤ 4·10^{−15} (rounding) for chord slopes T ≤ 0.7, and positive (10^{−4}, 5·10^{−3}) for T = 0.9 and T = 1. Inside the interval, Φ/[log(b/t)+log(min(a,b)/min(a,t))] ≤ 0.95. So Lemma 2 is not close to failing at T = 1/6.
- `code_A2/check_key_lemma.py` (output `check_key_lemma.out`): the exact minimum over all switching sequences (dynamic programming) on random polygonal convex arcs of turning ≤ arctan(1/7), for random, alternating, van der Corput and nearest-first orders with 10 ≤ q ≤ 630: max log I_1/log(D/Δ) = 0.22. For the Leja sequence of the bent segment with π−β = arctan(1/7) and for the union of two Cantor sets on its sides: Λ_n between 10 and 46 for 32 ≤ n ≤ 256 (log Λ_n/log n between 0.5 and 0.77), and max_k log(‖w_n‖/|w_n′(x_k)|) ≤ 0.13 log n.

---

## 7. Bearing on the question, and what stays open

The sheet asks for polynomial growth of Λ_n for uniformly perfect K ⊂ ℂ and "a substitute for the Key Lemma valid for complex points". Theorem A is such a substitute for points on flat convex arcs, without any assumption on smoothness or on the distribution of the points, and Theorem B gives polynomial growth on all uniformly perfect subsets of such arcs, with corners, for all τ ∈ (0,1]. Before, corners were not covered by any result. On the sheet's list of smallest open cases, this settles "Cantor subsets of two non-collinear segments" when the two segments lie on one convex arc of turning ≤ θ_0. The square boundary, the cross, planar Cantor sets and the Koch curve stay open.

### 7.1 Where the method stops
**Turning larger than π/4.** Let the arc contain a segment S with x_0 in its interior and a point z with angle ψ ∈ (π/4, 3π/4) between z−x_0 and S. For references at distances a, b on S, balanced as in Section 3, αY^−+βY^+ = x_0 and, with ζ = z − x_0 on scale |ζ| ≫ a+b,
 Φ = α log|1 + a/ζ| + β log|1 − b/ζ| = −(ab/2)Re(ζ^{−2}) + O(ab(a+b)|ζ|^{−3}) = −ab cos(2ψ)/(2|ζ|²) + … > 0
(αa² + βb² = ab). So Lemma 2(i) fails, however small κ is, and every node in this position costs ≈ ab|cos 2ψ|/(2|ζ|²). This is the situation on the boundary of a square: for x_0 on a side, all nodes on the opposite side are in the bad position. The cost is harmless if the reference scale (ab)^{1/2} is ≲ m^{−1/2} while m nodes on the opposite side are processed, that is, if every arc of length r contains one of any ≈ r^{−2} consecutive nodes. For Leja sequences on polygons this density property is not known; it is a weak form of the local law below.

**The corner local law (exact missing lemma for the smooth-curve method).** Let Γ be a piecewise smooth Jordan curve, θ the parameter with uniform equilibrium measure, θ_c a corner with exterior angle απ ≠ π, and D_m(s) := #{j < m: |θ_j − θ_c| < s} − m s/π. The method of `targets/leja-smooth-curves` extends to Γ if

 **(LL)** |D_m(s)| ≤ C log m for all m ≥ 2, 0 < s ≤ π, at every corner.

Reason: near the corner the kernel log|z(x)−z(y)| − log c equals log|e^{ix}−e^{iy}| + (α−1)log max(|x−θ_c|,|y−θ_c|) + (bounded, homogeneous of degree 0), because the exterior map behaves like w ↦ w^α there. The corner contribution to U_m at distance t is −(α−1)∫_t^πD_m(s)ds/s, and the smooth statistics (Lemma 4 there), the balanced comparison (Lemma 6) and the averages (Lemmas 8, 9) are all controlled by this quantity. The energy estimates survive: for quasicircles the energy form of the discrepancy is ≥ (1−κ_Γ)Σ_{l≥1}|S_l|²/l, S_l = Σ_je^{ilθ_j}, by the Grunsky inequality. What is known about D_m at a corner is one-sided: U_m ≤ C log²m on K gives ∫_0^πD_m(s)ds/s ≥ −C log²m at the corner itself. An excess of nodes near the corner at small scales, balanced by a deficit at larger scales, is not excluded.

### 7.2 Counterexample attempts
A counterexample needs a node with excess of nodes at many scales around it (deficit identity: log(‖w_n‖/|w_n′(x_k)|) = M_n + log cap K + ∫_0^RD_{n,k}(r)dr/r). Two far symmetric pieces, horns (inward cusps), spikes (outward cusps), and an adversary for τ < 1 were tried; in each case the excess is O(1) at each of O(log n) scales, which is polynomial growth. No candidate for superpolynomial growth was found (`SKETCH_A2.md`, I4).

---

## 8. Literature

- [AN] read in full: Key Lemma (Lemma 2) for real points, with exponent 9/8 + 2λ^{−1}log(1/τ); "it is unclear how to generalize it to the complex setting. The main obstacle is that the Key Lemma (Lemma 2) fails for complex points and we do not know a good substitute for it". The averaging over switching strategies, Elementary Inequality 1 (used in case B above) and the Separation Lemma are from [AN].
- Known before for K ⊂ ℂ (sheet N162): circles and their subsets (Möbius transfer of [AN]), discs, sets whose outer boundary is a finite union of disjoint C^∞ curves and arcs (`targets/leja-smooth-curves`); for general uniformly perfect K, Λ_n ≤ exp(C√n log n).
- Searches: the literature sweep of this project (21 December 2026, `catalog/recheck/sweep2_E2.md`, N162 block) and the searches recorded in `targets/leja-smooth-curves/constructor_A.md` (Section 11) found no polynomial bound for Leja sequences on sets with corners. An additional search on 22 December 2026 is recorded in the final message.
Verdict: Theorems A and B NEW AS FAR AS WE CAN TELL. (For arcs of circles, which are convex arcs, the conclusion of Theorem B is known, with better exponents.)

---

## 9. Where an auditor should attack

1. Lemma 2(i), case A: the exact cancellation in α(s_−−s_0)+β(s_+−s_0), and the comparison of (3.4) with (3.5) for x > 1 (reference on the left much farther than the point).
2. The random switching rule in Step 2: that the law of the reference after a change of state is again (α_{s+1},β_{s+1}), and that the expected cost at step j is Φ for the state *before* the step.
3. Case II (evaluation point x_q closer to x_0 than all nodes): the terms log(1/b_1) cancel.
4. Lemma 1: that a rotation by a subgradient keeps the arc a graph of a convex function with chord slopes in [−T,T].
5. Lemma 0 for k = 0 (no τ-Leja property at x_0 is used).

---

## 10. Proposed sheet text (LaTeX)

\textbf{Flat convex arcs, corners allowed.} Let $\Gamma\subset\C$ be, up to a rigid motion, the graph of a convex function on a compact interval whose chord slopes lie in $[\sigma_1,\sigma_2]$ with $\arctan\sigma_2-\arctan\sigma_1\le\arctan(1/6)$; $\Gamma$ may have corners, even a dense set of them.
Then the Key Lemma of \cite{AN} holds for points of $\Gamma$: if $x_0,\dots,x_q\in\Gamma$, $x_q\ne x_0$, $|x_j-x_0|\le D$ for all $j$ and $|x_j-x_0|\ge\Delta$ for $1\le j\le q-1$, then
$I_\tau(x_0,\dots,x_q)\le C_0\tau^{-3}(D/\Delta)^{C_0+15\log(1/\tau)}$ with an absolute constant $C_0$. Consequently, for every regular compact $K\subset\Gamma$ and every $\tau$-Leja sequence of $K$, $0<\tau\le1$,
$\Lambda_n\le C_0n\tau^{-3}\bigl[\operatorname{diam}(K)e^{nG(\delta)}/(\tau\delta)\bigr]^{C_0+15\log(1/\tau)}$ for every $\delta>0$ with $\tau\delta\le\operatorname{diam}(K)e^{nG(\delta)}$, and $\Lambda_n\le Cn^C$, $|w_n'(x_k)|\ge C^{-1}n^{-C}\|w_n\|_K$ if $K$ is uniformly perfect. Examples: $[e^{i\beta},0]\cup[0,1]$ with $\pi-\beta\le\arctan(1/6)$, and Cantor subsets of it.
\emph{Proof in brief.} For the base point $x_0$ choose a supporting line of $\Gamma$ at $x_0$ as real axis. Two reference points at distances $a$, $b$ along this line on the two sides of $x_0$ get the weights $b/(a+b)$ and $a/(a+b)$ of \cite{AN}. Convexity makes the first-order term of the logarithmic comparison $\le0$ for every point of $\Gamma$; since the turning is small, the second-order term is $\le0$ too, and the comparison inequality of \cite{AN} holds outside the interval $(-e^{-1/5}a,e^{-1/5}b)$. The switching strategy of \cite{AN}, written as a random choice of the reference point with these weights, then gives the lemma, and the argument of \cite{AN} gives the bound for $\Lambda_n$.
\emph{Credit.} The scheme is that of \cite{AN}; new as far as we can tell: the inequality for convex position and the sets with corners.
\emph{Still open:} larger turning, in particular closed curves with corners (the boundary of a square), cusps, general uniformly perfect $K$. For arcs turning by more than $\pi/4$ the two-reference inequality fails.
