Curated by Paata Ivanisvili

# N129, statements A2 (Theorem P, Theorem P′, Example, Proposition 2): blind reconstruction

Input: only `EX/blind_inputs/n129P_blind_statements.md` (md5 a9c6b4087f79839133f10de7a34165ff). Level 1 (no lemma statements requested). Started 29 December 2026, 7:55 PM Pacific time; finished Tue Dec 29 08:49:26 PM PST 2026.

| claim | verdict | where |
|---|---|---|
| Theorem P, inequality with (4\|I\|/\|E\|)^N | **PROVED**, in the stronger form ½(4\|I\|/\|E\|)^N (Theorem P⁺); neither black box is needed | Sections 1–3 |
| Theorem P, "no smaller absolute constant than 4" | **PROVED**; moreover ½·4^N is the best constant for every single N | Section 4 |
| Theorem P′ (0 < h_k ≤ 2/\|I\|) | **PROVED**, in the stronger form: 0 < h_k ≤ 2π/\|I\| and constant ½(4\|I\|/\|E\|)^N | Section 3 |
| Example (limit 4G/π − log π > 0.02) | **PROVED**; the difference exceeds 4G/π − log π for every δ ∈ (0,1) | Section 6 |
| Proposition 2 (i), (ii) | **PROVED** | Section 7 |
| *Additional, not in the statements file:* products with ARBITRARY real h_k: constant 4 (Theorem Q); constant 2e with the geometric mean of \|p\| over E (Theorem U) | proved here, not yet checked by anybody else | Sections 5.5, 5.4 |

The main proof (Sections 1–3) uses only Chebyshev's inequality for monic polynomials on an interval. Section 5 contains complements that are not needed for the claims: a second proof with the two black boxes (5.1), a sharper circle estimate with a direct proof (5.2), the range in which the "natural stronger statement" of the Example is true (5.3), and two theorems for products with arbitrary real frequencies (5.4, 5.5). Numerical tests: Section 8.

**Conventions.** L = |I|. Because E ⊂ I and |E| > 0, L ≥ |E| > 0. p is continuous, so I may be replaced by its closure: I = [α, α+L]. On 𝕋 (unit circle) |·| is arc length. T_n is the Chebyshev polynomial, T_n(cos θ) = cos nθ.

## 1. Two lemmas

**Lemma 1 (counting function).** Let E ⊂ ℝ be bounded and measurable, |E| = β > 0, u(t) = |E ∩ (−∞, t)|. Then
(a) |u(s) − u(t)| ≤ |s − t|;
(b) if Φ: [0,β] → ℝ is continuous and Φ(u(t)) ≤ c for all t ∈ E (or almost all), then Φ ≤ c on [0,β].

*Proof.* (a) For s < t, u(t) − u(s) = |E ∩ [s,t)| ≤ t − s. (b) If Φ(y) > c for some y ∈ [0,β], then Φ > c on an interval [y₁,y₂] ⊂ [0,β], y₁ < y₂. u is continuous, non-decreasing, equal to 0 on the far left and to β on the far right, so u(t₁) = y₁, u(t₂) = y₂ for some t₁ < t₂. Then |E ∩ [t₁,t₂)| = y₂ − y₁ > 0, so this set contains a t (outside any given null set), and y₁ ≤ u(t) ≤ y₂ gives Φ(u(t)) > c, a contradiction. ∎

**Lemma 2 (Chebyshev).** If Q(y) = Π_{k=1}^M (y − τ_k), τ_k ∈ ℝ, M ≥ 1, and J is a compact interval of length ℓ > 0, then max_J|Q| ≥ 2(ℓ/4)^M.

*Proof.* Let J = [−ℓ/2, ℓ/2]. T(y) = 2(ℓ/4)^M T_M(2y/ℓ) is monic and takes the values ±2(ℓ/4)^M alternately at M+1 points of J. If max_J|Q| < 2(ℓ/4)^M, then T − Q, of degree ≤ M−1, has strictly alternating signs at these points, hence M zeros, so T = Q, a contradiction. ∎

## 2. One factor

If A, B ≥ 0, s ≥ 0, s₀ > 0 and A + Bs₀² > 0, then
  (2.1) (A + Bs²)/(A + Bs₀²) ≥ min(1, s²/s₀²)
(clear for s ≥ s₀; for s < s₀, A + Bs² ≥ (s²/s₀²)(A + Bs₀²)). For z = re^{iφ}, r ≥ 0,
  (2.2) |e^{iy} − z|² = (1 − r)² + 4r sin²((y − φ)/2), y ∈ ℝ.

**The cut coordinate.** Let I = [α, α+L] and t₀ ∈ I. For t ∈ I, t ≠ t₀, let
  c(t) = t − t₀ if t > t₀, c(t) = t − t₀ + L if t < t₀.
(The end points of I are glued together and the circle is cut at t₀.) c has values in [0,L] and is a translation on each of the two pieces of I∖{t₀}, so |c(A)| = |A| for measurable A ⊂ I∖{t₀}. The reflection t → −t (with I, t₀ reflected) changes c(t) into L − c(t).

**Lemma 3 (one factor on I).** Let 0 < hL ≤ 2π, t₀ ∈ I, z ∈ ℂ, e^{iht₀} ≠ z. There is χ ∈ [0,L] with
  (2.3) |e^{iht} − z| ≥ |e^{iht₀} − z|·|c(t) − χ|/L for all t ∈ I∖{t₀},
and the inequality is strict if 0 < |c(t) − χ| < L.

*Proof.* Let R(t) = |e^{iht} − z|/|e^{iht₀} − z| and, for z = re^{iφ}, S(t) = |sin((ht − φ)/2)|. Always |c(t) − χ|/L ≤ 1. If z = 0 or S(t₀) = 0, then R ≥ 1 by (2.2) and every χ works. Let r > 0, S(t₀) > 0. By (2.2) and (2.1), R(t) ≥ min(1, S(t)/S(t₀)). So for each t it suffices to have
  (a) S(t) ≥ S(t₀), or (b) S(t) ≥ S(t₀)|c(t) − χ|/L, strictly if 0 < |c(t) − χ| < L.

*Case A: S(x) = 0 for some x ∈ I.* Then x ≠ t₀; put χ = c(x). By reflection we may assume x < t₀. Let ℓ = t₀ − x ∈ (0,L], a = hℓ/2. As h|t−x|/2 ≤ hL/2 ≤ π, S(t) = sin(h|t−x|/2) on I; S(t₀) = sin a > 0, so 0 < a < π.
 A1: t < t₀ and |t − x| ≤ ℓ. Then |c(t) − χ| = |t − x|. sin is strictly concave on [0,π], sin 0 = 0, so S(t) = sin((|t−x|/ℓ)a) ≥ (|t−x|/ℓ) sin a ≥ (|t−x|/L) S(t₀): (b). For 0 < |t−x| < ℓ the first inequality is strict; if |t−x| = ℓ, then t = x − ℓ ∈ I, so ℓ ≤ L/2 and the second one is strict.
 A2: t < x and x − t > ℓ. Let b = h(x−t)/2. Then a < b and a + b = h(t₀−t)/2 ≤ hL/2 ≤ π, so a < b ≤ π − a and S(t) = sin b ≥ sin a = S(t₀): (a).
 A3: t > t₀. Then χ − c(t) = (x − t₀ + L) − (t − t₀) = L − (t − x) =: d ∈ [0,L). Let b = h(t−x)/2 > a. If b ≤ π/2, then sin b > sin a: (a). If b > π/2, then hL ≥ 2b > π, and π − b = (π − hL/2) + hd/2 ≥ hd/2, π − b < π/2, so S(t) = sin(π − b) ≥ sin(hd/2) ≥ (2/π)(hd/2) = (hL/π)(d/L) ≥ d/L ≥ S(t₀)d/L, strictly if d > 0: (b).

*Case B: S has no zero in I.* Then (ht − φ)/2, t ∈ I, stays in one interval (kπ, (k+1)π), and S is positive and concave on I. Put χ = α + L − t₀. If t > t₀, then |c(t) − χ| = α + L − t, and by concavity and S(α+L) > 0, S(t) ≥ S(t₀)(α+L−t)/(α+L−t₀) ≥ S(t₀)(α+L−t)/L, strictly if t < α + L: (b). If t < t₀, then |c(t) − χ| = t − α, and in the same way S(t) ≥ S(t₀)(t−α)/(t₀−α) ≥ S(t₀)(t−α)/L, strictly if t > α: (b). ∎

**Lemma 4 (one factor on the circle).** Let F₀ ⊂ (0,2π) be measurable, |F₀| = β < 2π, u(t) = |F₀ ∩ (0,t)|, z ∈ ℂ, z ≠ 1. Then there is τ ∈ [0,β] with
  |e^{it} − z| ≥ |1 − z| sin(|u(t) − τ|/2) for all t ∈ (0,2π).

*Proof.* |u(t) − τ|/2 ∈ [0,π), so the sine is in [0,1]. Let z = re^{iφ}, r ≥ 0, φ ∈ [0,2π). If r = 0 or φ = 0, then |e^{it} − z| ≥ |1 − z| by (2.2), and τ = 0 works. Let r > 0, 0 < φ < 2π, τ = u(φ). By (2.2) and (2.1) with s₀ = sin(φ/2) > 0 it suffices to show
  (2.4) min(1, |sin((t−φ)/2)|/sin(φ/2)) ≥ sin(|u(t) − u(φ)|/2), 0 < t < 2π.
(i) |t − φ| ≤ π: by Lemma 1(a) 0 ≤ |u(t)−u(φ)|/2 ≤ |t−φ|/2 ≤ π/2, so |sin((t−φ)/2)| ≥ sin(|u(t)−u(φ)|/2), and sin(φ/2) ≤ 1.
(ii) t − φ > π: then π/2 < (t−φ)/2 < π − φ/2, hence sin((t−φ)/2) > sin(π − φ/2) = sin(φ/2), and the left side of (2.4) is 1.
(iii) φ − t > π: then π/2 < (φ−t)/2 < φ/2 < π, hence sin((φ−t)/2) > sin(φ/2), and the left side is 1. ∎

## 3. The theorems

**Theorem P′⁺.** Let N ≥ 1, I a bounded interval, p(t) = Π_{k=1}^N (a_k + b_k e^{ih_kt}), a_k, b_k ∈ ℂ, 0 < h_k ≤ 2π/|I| (the h_k may be different). Then for every measurable E ⊂ I, |E| > 0,
  sup_I|p| ≤ ½(4|I|/|E|)^N sup_E|p|.
Since 2 < 2π, this contains **Theorem P′**.

*Proof.* I = [α, α+L]; let t₀ ∈ I with |p(t₀)| = max_I|p| =: M₀. If M₀ = 0 there is nothing to prove. Let M₀ > 0 and f_k(t) = a_k + b_ke^{ih_kt}; then f_k(t₀) ≠ 0. For each k there is χ_k ∈ [0,L] with |f_k(t)| ≥ |f_k(t₀)||c(t) − χ_k|/L on I∖{t₀}: if b_k = 0, f_k is constant and any χ_k works; if b_k ≠ 0, use Lemma 3 with h = h_k, z = −a_k/b_k. The coordinate c depends only on I and t₀, not on k. Multiplying,
  (3.1) |p(t)| ≥ M₀L^{−N} Π_k|c(t) − χ_k|, t ∈ I∖{t₀}.
Let β = |E|, E′ = c(E∖{t₀}) ⊂ [0,L], so |E′| = β, and u(y) = |E′ ∩ (−∞,y)|, τ_k = u(χ_k) ∈ [0,β]. By Lemma 1(a), |y − χ_k| ≥ |u(y) − τ_k|. So Q(v) = Π_k(v − τ_k) satisfies |Q(u(y))| ≤ C₀ := L^N sup_E|p|/M₀ for y ∈ E′, hence |Q| ≤ C₀ on [0,β] by Lemma 1(b), hence 2(β/4)^N ≤ C₀ by Lemma 2, i.e. M₀ ≤ ½(4L/β)^N sup_E|p|. ∎

**Theorem P⁺.** In the situation of Theorem P: sup_I|p| ≤ ½(4|I|/|E|)^N sup_E|p|. In particular **Theorem P** (inequality) holds.

*Proof.* Replacing t by t/h (I, E by hI, hE) we may assume h = 1; then |p(t)| = |P(e^{it})|. Let P ≠ 0, P(w) = c₀Π_{k=1}^M (w − z_k), M ≤ N. If M = 0, |p| is constant and ½(4L/|E|)^N ≥ ½·4 > 1. Let M ≥ 1.

*Case 1: L ≤ 2π.* |p(t)| = |c₀|Π_{k≤M}|e^{it} − z_k|. Add N − M factors 1 (a_k = 1, b_k = 0) and apply Theorem P′⁺ with all h_k = 1.

*Case 2: L > 2π.* Let K = ⌈L/(2π)⌉ ≥ 2; then πK ≤ 2π(K−1) < L. Let F = {e^{it}: t ∈ E}; sup_F|P| = sup_E|p|. I is a union of K intervals of length ≤ 2π, on each of which t ↦ e^{it} is injective up to an end point; so F is measurable and |F| ≥ |E|/K. Let β = min(|E|/K, π) and choose a measurable F′ ⊂ F with |F′| = β. After a rotation |P(1)| = max_𝕋|P| =: M₀ > 0, so all z_k ≠ 1. Let F₀ = {t ∈ (0,2π): e^{it} ∈ F′}, |F₀| = β, u(t) = |F₀ ∩ (0,t)|. By Lemma 4 and sin(y/2) ≥ y/π for 0 ≤ y ≤ π there are τ_k ∈ [0,β] with
  sup_E|p| ≥ |P(e^{it})| ≥ M₀ Π_{k≤M} |u(t) − τ_k|/π, t ∈ F₀.
By Lemma 1(b) and Lemma 2, 2(β/4)^M ≤ π^M sup_E|p|/M₀. As 4π/β ≥ 4, M₀ ≤ ½(4π/β)^M sup_E|p| ≤ ½(4π/β)^N sup_E|p|. Finally 4π/β = max(4πK/|E|, 4) ≤ 4L/|E|, because πK < L and |E| ≤ L. ∎

*Remarks.* (1) No relation between |I| and 2π/h was used. (2) sup_E may be replaced by the essential supremum: apply the theorems to the set of all t ∈ E with |p(t)| ≤ ess sup_E|p|.

**Proposition S (never equality).** If p ≠ 0, the inequalities of Theorems P⁺ and P′⁺ are strict.

*Proof.* sup_E|p| > 0, since p has only finitely many zeros in I. *Case 2 of Theorem P⁺:* 4πK/|E| < 4L/|E|, and 4 < 4L/|E| unless |E| = L; if |E| = L, E is dense in I and sup_I|p| = sup_E|p| < ½·4^N sup_E|p|.

*Theorem P′⁺ (and Case 1).* Suppose equality. Then C₀ = 2(β/4)^N and |Q| ≤ C₀ on [0,β]. Let T(v) = 2(β/4)^N T_N(2v/β − 1), a monic polynomial, and v₀ > … > v_N its alternation points in [0,β], T(v_j) = (−1)^jC₀. D = T − Q has degree ≤ N−1, so its N-th divided difference Σ_jD(v_j)/Π_{i≠j}(v_j − v_i) is 0; as (−1)^jD(v_j) ≥ 0 and the product has the sign (−1)^j, all terms are ≥ 0, so all are 0, and |Q(v_j)| = |T(v_j)| = C₀ for all N + 1 ≥ 2 points v_j. u(E′) is dense in [0,β] by Lemma 1(b), so v_j = u(η_j) with η_j in the closure of E′; the η_j are different. Choose points t_n ∈ E∖{t₀} with c(t_n) → η_j and t_n → t* ∈ I. By (3.1) and continuity
  sup_E|p| ≥ |p(t*)| ≥ M₀L^{−N}Π_k|η_j − χ_k| ≥ M₀L^{−N}Π_k|v_j − τ_k| = M₀L^{−N}C₀ = sup_E|p| > 0.
So for every k, η_j ≠ χ_k and |f_k(t*)| = |f_k(t₀)||η_j − χ_k|/L. If t* ≠ t₀, then η_j = c(t*) and the strictness part of Lemma 3 gives |η_j − χ_k| = L (for b_k = 0 this is trivial); if t* = t₀, the equality itself gives |η_j − χ_k| = L. Take k = 1: χ₁, η_j ∈ [0,L] and |η_j − χ₁| = L force χ₁ ∈ {0,L}, η_j = L − χ₁ for all j. This contradicts η₀ ≠ η₁. ∎

Two frequencies always lie in an arithmetic progression. So, in the notation of Proposition 2, A₁ = 2 (Theorem P⁺ and Proposition D for N = 1), and this value is not attained.

## 4. The constant 4 cannot be lowered; ½·4^N is best for every N

**Proposition D.** (a) Let N ≥ 1 and let C be a number such that sup_I|p| ≤ C(|I|/|E|)^N sup_E|p| for all p(t) = P(e^{iht}), deg P ≤ N, h > 0, all bounded I and all measurable E ⊂ I, |E| > 0. Then C ≥ ½·4^N. (So by Theorem P⁺ the best constant is exactly ½·4^N.) (b) If A is a number such that sup_I|p| ≤ (A|I|/|E|)^N sup_E|p| for all N, h, P, I, E, then A ≥ 4.

*Proof.* Let 0 < ε < 1, I = [0,1], E = [0,ε], q(t) = T_N(2t/ε − 1) = κΠ_{k=1}^N(t − x_k), κ > 0, x_k ∈ (0,ε). For h > 0 put
  p_h(t) = κ Π_k (e^{iht} − e^{ihx_k})/(ih) = P_h(e^{iht}), deg P_h = N.
Since |(e^{iht} − e^{ihx})/(ih) − (t − x)| = |∫_x^t(e^{ihy} − 1)dy| ≤ h for t, x ∈ [0,1], p_h → q uniformly on [0,1] as h → 0+. The assumed inequality for p_h passes to the limit: T_N(2/ε − 1) = q(1) ≤ C ε^{−N} max_{[0,ε]}|q| = Cε^{−N}. T_N has leading coefficient 2^{N−1}, so ε^N T_N(2/ε − 1) → 2^{N−1}2^N = ½·4^N as ε → 0. This proves (a). In (b) we may take C = A^N for each N, so A ≥ 4·2^{−1/N} for every N; let N → ∞. ∎

(Explicitly: T_N(X) ≥ ½(X + (X²−1)^{1/2})^N and X + (X²−1)^{1/2} = (1 + (1−ε)^{1/2})²/ε for X = 2/ε − 1, so any A < 4 fails as soon as (1+(1−ε)^{1/2})² > A, N is large and h is small.) By scaling, the same is true for each fixed h > 0 with |I| → 0.

## 5. Complements (not needed for the claims)

**5.1. Second proof with the two black boxes.** *Black box 1* gives the last step of Theorem P′⁺ directly: by (3.1), E′ ⊂ {y ∈ ℝ: Π_k|y − χ_k| ≤ C₀}, so β ≤ 4(C₀/2)^{1/N}, which is the claim. *Black box 2* gives Theorem P⁺ for h|I| ≥ 2π/3 without Lemmas 1–4: let h = 1, F = {e^{it}: t ∈ E}, β = |F| < 2π (for β = 2π, F is dense and the claim is trivial), M = deg P ≥ 1. With s = 2π − β,
  max_𝕋|P| ≤ T_M(1/cos(s/4)) sup_F|P| = T_M(1/sin(β/4)) sup_F|P|.
With y = β/4, X = 1/sin y one has X ± (X²−1)^{1/2} = (1 ± cos y)/sin y = cot(y/2), tan(y/2), so
  T_M(1/sin y) = ½(cot^M(y/2) + tan^M(y/2)) ≤ ½(cot(y/2) + tan(y/2))^M = ½(2/sin y)^M,
hence
  (5.1) max_𝕋|P| ≤ ½(2/sin(β/4))^N sup_F|P|.
Let K = ⌈L/(2π)⌉, v = |E|/(4K) ≤ β/4 ≤ π/2, v₀ = L/(4K) ≤ π/2; v ≤ v₀. As y/sin y increases on (0,π/2],
  2/sin(β/4) ≤ (2/v)(v/sin v) ≤ (2/v)(v₀/sin v₀) = (2L/|E|)/sin v₀.
If K = 1, v₀ = L/4; if K ≥ 2, v₀ > π/4, because L > 2π(K−1) ≥ πK. So sin v₀ ≥ 1/2 for L ≥ 2π/3, and (5.1) gives ½(4L/|E|)^N. For h|I| ≥ π even sin v₀ ≥ 1/√2 and
  sup_I|p| ≤ ½(2√2·|I|/|E|)^N sup_E|p| (h|I| ≥ π).
So the constant 4 is needed only for h|I| < π. (I compared black box 2 with the abstract of arXiv:1809.09726: |P_n| ≤ 1 on E ⊂ 𝕋, |E| ≥ 2π − s implies |P_n| ≤ T_n(sec(s/4)) on 𝕋; same statement.)

**5.2. A direct proof of (5.1).** It needs the following lemma instead of black box 2.

**Lemma 5 (monic polynomials on an arc, zeros on the circle).** Let 0 < β < 2π, let Γ ⊂ 𝕋 be a closed arc of length β, and Q(w) = Π_{k=1}^M (w − ζ_k) with M ≥ 1, |ζ_k| = 1. Then max_Γ|Q| ≥ 2 sin^M(β/4).

*Proof.* Put γ = sin(β/4) ∈ (0,1), m = max_Γ|Q| > 0. A rotation (it only rotates the ζ_k) gives Γ = {−e^{iη}: |η| ≤ β/2}. Let

  ψ(w) = w(γw − 1)/(w − γ),  b(w) = w(w − γ)/(1 − γw).

*Step 1.* Let |w| = 1. Then w − γ = w(1 − γw̄), so |b(w)| = 1 and ψ(w) = −(1 − γw)/(1 − γw̄) = −e^{2iθ} with θ = arg(1 − γw). The point 1 − γw lies in the disc of centre 1 and radius γ < 1, so |θ| ≤ arcsin γ = β/4. Hence ψ(w) ∈ Γ.

*Step 2.* For z ∈ 𝕋 the complex conjugate of Q(z) is Π(1/z − ζ̄_k) = c z^{−M}Q(z), c = Π(−ζ̄_k), |c| = 1. So the rational function V(z) = 2c z^{−M}Q(z)²/m² − 1 equals 2|Q(z)|²/m² − 1 on 𝕋, and V(Γ) ⊂ [−1,1].

*Step 3.* For n ≥ 1 let G_n(w) = T_n(V(ψ(w)))/b(w)^{Mn}, |w| ≥ 1. By Steps 1, 2, |G_n| ≤ 1 for |w| = 1. In |w| > 1 the function ψ has one zero, w = 1/γ (simple), and one pole, ∞ (simple). Hence T_n(V∘ψ) is analytic in |w| ≥ 1 except for poles of order ≤ Mn at 1/γ and at ∞. The function b has simple poles exactly at these two points (at 1/γ because (1/γ)(1/γ − γ) ≠ 0) and no zeros in |w| ≥ 1 (its zeros are 0 and γ). So G_n is analytic in |w| > 1, ∞ included, and continuous in |w| ≥ 1, and the maximum principle gives |G_n(∞)| ≤ 1.

*Step 4.* As w → ∞: ψ(w)/w → γ, b(w)/w → −1/γ; as z → ∞: V(z)/z^M → 2c/m²; as v → ∞: T_n(v)/v^n → 2^{n−1}. So

  1 ≥ |G_n(∞)| = 2^{n−1}(2γ^M/m²)^n γ^{Mn} = ½(4γ^{2M}/m²)^n for every n ≥ 1.

Let n → ∞ after taking n-th roots: 4γ^{2M} ≤ m². ∎

(Equality for the zeros ζ_j = −e^{iη_j}, sin(η_j/2) = γ cos((2j−1)π/(2M)); then |Q(−e^{iη})| = 2γ^M|T_M(sin(η/2)/γ)|.)

*Proof of (5.1).* The constant in (5.1) is ≥ 2^{N−1} ≥ 1, so the claim is clear if P is constant or β = 2π. Let 0 < β < 2π, M = deg P ∈ [1,N], and (after a rotation) |P(1)| = max_𝕋|P| =: M₀ > 0, P(w) = c₀Π(w − z_k), z_k ≠ 1. Let F₀ = {t ∈ (0,2π): e^{it} ∈ F}, u(t) = |F₀ ∩ (0,t)|. Lemma 4 gives τ_k ∈ [0,β] with
  sup_F|P| ≥ |P(e^{it})| ≥ M₀ Π_k sin(|u(t) − τ_k|/2) = M₀2^{−M}|Q(e^{iu(t)})|, t ∈ F₀, Q(w) = Π_k(w − e^{iτ_k}),
because |e^{iy} − e^{iτ}| = 2|sin((y−τ)/2)|. By Lemma 1(b) with Φ(y) = |Q(e^{iy})|, |Q| ≤ 2^M sup_F|P|/M₀ on the arc {e^{iy}: 0 ≤ y ≤ β}. By Lemma 5, 2 sin^M(β/4) ≤ 2^M sup_F|P|/M₀, i.e. M₀ ≤ ½(2/sin(β/4))^M sup_F|P|, and M ≤ N. ∎ (For N = 1, (5.1) is sharp: P(w) = w + 1, F an arc centred at −1.)

**5.3. Where the "natural stronger statement" of the Example is true.** Let ω be the arcsine law of [0,β], β = |E|; ∫log|v − τ| dω(v) = log(β/4) for every τ ∈ [0,β].

*(i) Cyclic order, 0 < h_k ≤ 2π/|I|: true.* In Theorem P′⁺ let t₀ be a maximum point of |p|, κ: [0,β] → E′ the monotone measure preserving map (u(κ(v)) = v for almost every v) and μ the image of ω under c^{−1}∘κ, a probability measure on E that depends only on E, I and t₀. Then
  log sup_I|p| ≤ N log(4|I|/|E|) + ∫log|p| dμ.
*Proof.* By (3.1) and |κ(v) − χ_k| ≥ |v − τ_k|, ∫log|p| dμ ≥ log M₀ − N log L + Σ_k∫log|v − τ_k| dω(v) = log M₀ − N log(4L/β). ∎

*(ii) Linear order, 0 < h_k ≤ π/|I|: true.* The same holds with the measure μ_E of the Example (the image of ω under the monotone map onto E itself), which does not depend on t₀: replace Lemma 3 by the following Lemma 6 and c(t) by t − α.

*(iii) Linear order, h|I| = 2π: false,* by the Example (Section 6). There t₀ = 1/2, and in the cyclic order E_δ is one interval of length δ, so the measure in (i) is its arcsine law.

**Lemma 6 (one factor, linear order).** Let h > 0, I = [α, α+L], hL ≤ π, z ∈ ℂ, t₀ ∈ I and e^{iht₀} ≠ z. Then there is x ∈ I with |e^{iht} − z| ≥ |e^{iht₀} − z|·|t − x|/L for all t ∈ I.

*Proof.* As in Lemma 3 we may assume z = re^{iφ}, r > 0, S(t₀) > 0, and it suffices to find x ∈ I with
  (5.2) S(t) ≥ S(t₀)|t − x|/L for all t ∈ I.
*Case A: S(x) = 0 for some x ∈ I.* h|t−x|/2 ≤ hL/2 ≤ π/2, and sin is increasing and concave on [0, π/2]: S(t₀) ≤ sin(hL/2) and S(t) = sin((|t−x|/L)(hL/2)) ≥ (|t−x|/L) sin(hL/2). This is (5.2).
*Case B: S has no zero in I.* S is positive and concave on I. Let S attain its maximum over I at t₁.
 B1: t₁ = α + L (or t₁ = α). S is non-decreasing (non-increasing) on I. Take x = α (x = α + L), the opposite end point. For t between t₀ and t₁, S(t) ≥ S(t₀). For t between x and t₀ (x ≠ t₀), S(t) ≥ S(t₀)|t−x|/|t₀−x| ≥ S(t₀)|t−x|/L by concavity.
 B2: t₁ is an interior point. Then S(t₁) = 1 and S(t) = cos(h(t−t₁)/2). Let a = h(t₁−α)/2, b = h(α+L−t₁)/2; a, b > 0, a + b = hL/2 ≤ π/2, so S(α) = cos a, S(α+L) = cos b ≥ cos(π/2 − a) = sin a ≥ 1 − cos a. Put ξ = cos a ∈ (0,1), x = α + ξL. By concavity and S(x) ≥ 0: S(t) ≥ ξ(x−t)/(x−α) = |t−x|/L on [α,x], and S(t) ≥ (1−ξ)(t−x)/((1−ξ)L) = |t−x|/L on [x,α+L]. As S(t₀) ≤ 1, this is (5.2). ∎
(The bound hL ≤ π is exact in Lemma 6: for hL ∈ (π,2π), z = e^{ihα}, S(t₀) = 1, x = α is forced and (5.2) fails at t = α + L.)

**5.4. Products with arbitrary real frequencies: constant 2e, geometric mean over E.**

**Theorem U.** Let p(t) = Π_{k=1}^N (a_k + b_k e^{ih_kt}) with a_k, b_k ∈ ℂ and arbitrary h_k ∈ ℝ. For every bounded interval I and every measurable E ⊂ I, |E| > 0,
  sup_I|p| ≤ (2e|I|/|E|)^N exp( (1/|E|)∫_E log|p(t)| dt ) ≤ (2e|I|/|E|)^N sup_E|p|.
In the first inequality 2e = 5.43… cannot be replaced by a smaller absolute constant, for any N.

*Proof.* Let I be compact, L = |I|, β = |E|, |p(t₀)| = max_I|p| > 0. It suffices to show for each factor f (f(t₀) ≠ 0)
  (5.3) (1/β)∫_E log|f(t)/f(t₀)| dt ≥ −log(2eL/β),
and to add over the factors. If |f| is constant (a = 0, b = 0 or h = 0), this is clear. Otherwise we may assume h > 0 (complex conjugation). Let z = −a/b = re^{iφ}, S(t) = |sin((ht−φ)/2)|, d = 2π/h, Z the zero set of S (an arithmetic progression with difference d), δ(t) = dist(t,Z) ≤ d/2. Then S(t) = sin(πδ(t)/d). If S(t₀) = 0, then |f(t)| ≥ |f(t₀)| by (2.2). Let r₀ = δ(t₀) > 0. By (2.2), (2.1) and since sin is increasing and concave on [0,π/2],
  |f(t)/f(t₀)| ≥ min(1, S(t)/S(t₀)) ≥ min(1, δ(t)/r₀), so log|f(t)/f(t₀)| ≥ −∫_0^{r₀} 1_{δ(t)<r} dr/r.
Let m(r) = |{t ∈ I: δ(t) < r}|. *Claim:* m(r) ≤ 2Lr/r₀ for 0 < r ≤ r₀. For x ∈ Z put J_x(r) = (x−r, x+r) ∩ I, J_x = J_x(r₀). The J_x are disjoint, because 2r₀ ≤ d, and m(r) = Σ_x|J_x(r)|; so it is enough that |J_x(r)| ≤ (2r/r₀)|J_x| whenever J_x(r) ≠ ∅. By symmetry let x < t₀; then x + r₀ ≤ t₀ ∈ I. If the left end point α of I satisfies α ≤ x, then |J_x| ≥ r₀ and |J_x(r)| ≤ 2r. If α > x, then |J_x| = x + r₀ − α =: q ≤ r₀ and |J_x(r)| = q − (r₀ − r) ≤ (r/r₀)q. This proves the claim.
By Fubini's theorem the left side of (5.3) is ≥ −(1/β)∫_0^{r₀} min(β, 2Lr/r₀) dr/r. With r* = βr₀/(2L) < r₀ this equals −(1/β)(2Lr*/r₀ + β log(r₀/r*)) = −1 − log(2L/β). This is (5.3).
*The constant.* Let I = [0,1], E = [0,β], p = f^N, f(t) = (e^{iht} − e^{ihβ/2})/(ih). As h → 0+, f(t) → t − β/2 uniformly and (dominated convergence, |f(t)| ≥ (2/π)|t − β/2| for 0 < h ≤ π) (1/β)∫_E log|f| dt → log(β/2) − 1. So the ratio sup_I|p|/exp((1/β)∫_E log|p|) tends to ((1 − β/2)·2e/β)^N; let β → 0. ∎

For the supremum norm on E the constant can be lowered to 4, see 5.5.

**5.5. Products with arbitrary real frequencies: constant 4.** (An addition; it is not among the claims.)

**Theorem Q.** Let p(t) = Π_{k=1}^N (a_k + b_k e^{ih_kt}) with a_k, b_k ∈ ℂ and arbitrary h_k ∈ ℝ. For every bounded interval I and every measurable E ⊂ I, |E| > 0,
  sup_I|p| ≤ (4|I|/|E|)^N sup_E|p|.
So Theorem P′ holds without any condition on the h_k (4 is the best absolute constant by Proposition D).

*Arcsine measure of a set.* Let w(v) = 1/(π(v(1−v))^{1/2}), dω = w dv on (0,1); ∫log|v − τ| dω(v) = −log 4 for 0 ≤ τ ≤ 1. For a bounded measurable F with |F| = β > 0 let u(t) = |F ∩ (−∞,t)|, v(t) = u(t)/β and dμ_F = β^{−1}w(v(t))1_F(t)dt. For Borel φ ≥ 0, ∫_F φ(u(t))dt = ∫_0^β φ(y)dy (for φ = 1_{[0,y]} both sides are y, since {u ≤ y} is a half-line at whose end u = y; this determines the measure). So μ_F is a probability measure on F and its image under t ↦ v(t) is ω.

**Step 1 (reduction to one factor and one side).** *Claim (★).* Let J be a compact interval, t₀ an END POINT of J, F ⊂ J measurable, |F| > 0, f(t) = a + be^{iht}, h ∈ ℝ, f(t₀) ≠ 0. Then ∫log|f/f(t₀)| dμ_F ≥ log(|F|/(4|J|)).
Suppose (★) is true. Let I be compact, |p(t₀)| = max_I|p| > 0, L = |I|, β = |E|. t₀ divides I into I₁, I₂; let L_i = |I_i|, E_i = E ∩ I_i, q_i = |E_i|/β and μ = Σ_{q_i>0} q_iμ_{E_i}, a probability measure on E which depends only on E, I, t₀. For each factor f of p, by (★) and Jensen's inequality,
  ∫log|f/f(t₀)| dμ ≥ Σ_{q_i>0} q_i log(q_iβ/(4L_i)) = log(β/(4L)) − Σ_{q_i>0} q_i log((L_i/L)/q_i) ≥ log(β/(4L)) − log Σ_{q_i>0} L_i/L ≥ log(β/(4L)).
Adding over the factors, log sup_E|p| ≥ ∫log|p| dμ ≥ log|p(t₀)| − N log(4L/β), which is Theorem Q.

**Step 2 (normalisation; at most one relevant zero).** By an affine change of variable J = [0,1], t₀ = 1 in (★) (w(v) = w(1−v), so μ_F is carried over also if the orientation is reversed); β = |F| ≤ 1. If |f| is constant, (★) is clear. Otherwise let h > 0 (complex conjugation) and define r, φ, S, d = 2π/h, Z, δ(t) = dist(t,Z) as in the proof of Theorem U, r₀ = δ(1). If r₀ = 0, then |f| ≥ |f(1)| and (★) is clear. Let r₀ > 0, ζ = r₀/d ∈ (0,1/2]. As before
  ρ(t) := |f(t)/f(1)| ≥ min(1, sin(πδ(t)/d)/sin(πζ)) ≥ min(1, δ(t)/r₀).
Let x₁ < … < x_m be the x ∈ Z whose window W_x = (x−r₀, x+r₀) meets [0,1]. The windows are disjoint, δ(t) = |t − x| on W_x, and ρ ≥ 1 on [0,1] outside the windows. As |x − 1| ≥ r₀ for all x ∈ Z, windows of zeros x > 1 do not meet [0,1]; so x_m ≤ 1 − r₀, x₁ > −r₀, x_{j+1} − x_j = d. With p₀ = max(0, −x₁) ∈ [0,r₀),
  (5.4) (m−1)d + r₀ ≤ 1 + p₀.
Let v_j = v(max(x_j,0)) ∈ [0,1]. If x_j ≥ 0, then |t − x_j| ≥ β|v(t) − v_j| by Lemma 1(a). If x₁ = −p₀ < 0, then v₁ = 0 and t ≥ βv(t) for t ∈ [0,1].
 *m = 0:* ρ ≥ 1. *m = 1:* then r₀ ≤ 1 + p₀, and ρ(t) ≥ β|v(t) − v₁| on F. This is clear outside W_{x₁}. Inside, if x₁ ≥ 0, ρ(t) ≥ |t−x₁|/r₀ ≥ |t − x₁| ≥ β|v(t) − v₁|; if x₁ = −p₀ < 0, ρ(t) ≥ (t+p₀)/(1+p₀) ≥ t ≥ βv(t). So ∫log ρ dμ_F ≥ log β + ∫log|v − v₁| dω(v) = log(β/4), which is (★).

**Step 3 (m ≥ 2: reduction to an inequality for ω).** Let s = 0.36, c = min(r₀, sd), η = max(0, log(sin πζ/sin πs)). For 0 < δ < r₀,
  sin(πζ)/sin(πδ/d) ≤ e^η max(1, c/δ):
for c ≤ δ < r₀, sin(πδ/d) ≥ sin(πc/d) and sin(πζ)/sin(πc/d) = e^η; for δ < c one has in addition the factor sin(πc/d)/sin(πδ/d) ≤ c/δ. So log(1/ρ(t)) ≤ η + log⁺(c/|t − x_j|) on W_{x_j}. Let K_j = c if x_j ≥ 0 and K₁ = max(c − p₀, 0) if x₁ = −p₀ < 0. Then
  log⁺(c/|t − x_j|) ≤ log(1/β) + log⁺(K_j/|v(t) − v_j|), t ∈ F ∩ W_{x_j}.
For x_j ≥ 0 this follows from |t − x_j| ≥ β|v(t) − v_j| and β ≤ 1. For x₁ = −p₀ < 0, |t − x₁| = t + p₀; if t + p₀ ≥ c the left side is 0; if t + p₀ < c, then (t+p₀)(c−p₀) − ct = p₀(c − p₀ − t) > 0, so c/(t+p₀) < (c−p₀)/t ≤ (c−p₀)/(βv(t)). As η, log(1/β) ≥ 0 and the image of μ_F under v is ω,
  (5.5) ∫log(1/ρ) dμ_F ≤ log(1/β) + η + X, X := ∫max_j log⁺(K_j/|v − v_j|) dω(v).
So (★) follows if (5.6) η + X ≤ log 4.
*Size of the K_j.* Let c₀ = min(ζ,s)/(m−1+ζ). By (5.4), d(m−1+ζ) ≤ 1+p₀, so c = min(ζ,s)d ≤ (1+p₀)c₀. Moreover mc₀ ≤ ms/(m−1+s) ≤ 2s/(1+s) < 0.53. *Claim:* ΣK_j ≤ mc₀. If p₀ = 0, this is clear. If 0 < p₀ ≤ c, ΣK_j = mc − p₀ ≤ mc₀ − p₀(1 − mc₀) ≤ mc₀. If p₀ > c, ΣK_j = (m−1)c ≤ (m−1)(1+p₀)c₀ ≤ mc₀, because (5.4) and p₀ < r₀ give (m−1)d < 1, so p₀ < r₀ ≤ d/2 < 1/(m−1).

**Step 4 (two estimates for X).**

**Lemma 7.** For 0 ≤ τ ≤ 1, R > 0: ω{v: |v − τ| < R(v(1−v))^{1/2}} = (2/π)arctan R. Consequently, for all v_j ∈ [0,1], K_j ≥ 0 with κ = ΣK_j: X ≤ 2(8κ/(πe))^{1/2}.
*Proof.* Put v = sin²(θ/2), τ = sin²(θ₁/2), θ, θ₁ ∈ [0,π]; then dω = dθ/π, v − τ = (cos θ₁ − cos θ)/2, (v(1−v))^{1/2} = sin θ/2. Let R = tan ψ, 0 < ψ < π/2. The condition is |cos θ₁ − cos θ| < R sin θ, i.e. cos(θ+ψ) < cos θ₁ cos ψ < cos(θ−ψ). Let λ = arccos(cos θ₁ cos ψ); |cos λ| ≤ cos ψ gives ψ ≤ λ ≤ π − ψ. For θ ∈ [0,π] we have |θ−ψ| ≤ π and 0 < θ+ψ < 2π, so cos(θ−ψ) > cos λ means |θ−ψ| < λ, and cos(θ+ψ) < cos λ means λ < θ+ψ < 2π−λ. Together: max(ψ−λ, λ−ψ) < θ < min(λ+ψ, 2π−λ−ψ), and by ψ ≤ λ ≤ π−ψ this is λ−ψ < θ < λ+ψ, an interval in [0,π] of length 2ψ; its ω-measure is 2ψ/π.
 Let M(v) = max_j K_j(v(1−v))^{1/2}/|v − v_j|. By the first part ω{M > y} ≤ Σ_j(2/π)arctan(K_j/y) ≤ A/y, A = 2κ/π. Let D = {max_j K_j/|v−v_j| > 1}, W = ω(D) > 0 (else X = 0). Then X = ∫_D log M dω + ∫_D log((v(1−v))^{−1/2}) dω. With y₀ = A/W, ∫_D log M dω ≤ W log y₀ + ∫_{y₀}^∞ ω{M > y}dy/y ≤ W log(A/W) + W. The second integral is (1/π)∫_{D′} log(2/sin θ)dθ with |D′| = πW; it is largest for D′ = (0,πW/2) ∪ (π−πW/2, π), so it is ≤ W∫_0^1 log(2/sin(πWx/2))dx ≤ W log(4/W), because sin(πWx/2) ≥ W sin(πx/2) and ∫_0^1 log(1/sin(πx/2))dx = log 2. Hence X ≤ W(log(8eκ/π) − 2 log W). The maximum of the right side over all W > 0 is attained at W* = (8κ/(πe))^{1/2} and equals 2W*. ∎

**Lemma 8.** For 0 ≤ τ ≤ 1 and K > 0: ∫log⁺(K/|v−τ|) dω(v) ≤ P(K) := ∫log⁺(K/v) dω(v). P is increasing, concave on [0,1/2] (P(0) := 0), and for 0 < K < 1
  P(K) ≤ (4K^{1/2}/π)(1 + ((1−K)^{−1/2} − 1)/9).
*Proof.* The left side equals log(4K) + R(τ), R(τ) = ∫log⁺(|v−τ|/K) dω(v), because ∫log|v−τ| dω = −log 4. By symmetry let 0 ≤ τ ≤ 1/2; we show that R is non-increasing on [0,1/2]. R is Lipschitz and R′(τ) = −H(τ), H(τ) = ∫_{|v−τ|>K} dω(v)/(v−τ). If K ≥ τ, only v > τ contribute and H(τ) ≥ 0. If 0 < K < τ ≤ 1/2, use that the principal value of ∫dω(v)/(v−τ) is 0 for 0 < τ < 1 (Glauert's integral ∫_0^π dθ/(cos θ − cos θ₁) = 0): H(τ) = ∫_0^K (w(τ−y) − w(τ+y)) dy/y ≥ 0, because |τ+y−1/2| ≤ 1/2−(τ−y) and w(v) increases with |v−1/2|. This proves the first claim. For 0 < K < 1, P′(K) = ω(0,K)/K = (2/π)K^{−1}arcsin K^{1/2} > 0. With y = K^{1/2} ≤ 2^{−1/2}, the derivative of y^{−2}arcsin y is y^{−3}(y(1−y²)^{−1/2} − 2 arcsin y) ≤ y^{−3}(2^{1/2}y − 2y) < 0, so P′ decreases on (0,1/2]. Finally, (1−v)^{−1/2} is convex, so it is ≤ 1 + v((1−K)^{−1/2}−1)/K on [0,K]; insert this in P(K) = (1/π)∫_0^K log(K/v)v^{−1/2}(1−v)^{−1/2}dv and use ∫_0^K v^{−1/2}log(K/v)dv = 4K^{1/2}, ∫_0^K v^{1/2}log(K/v)dv = (4/9)K^{3/2}. ∎

**Step 5 (proof of (5.6)).** s = 0.36; −log sin(πs) < 0.10002; log 4 > 1.3862; 8/(πe) < 0.9368. For ζ ≤ s, η = 0. For ζ = 1/2 − y, 0 ≤ y ≤ 0.14, η = log cos(πy) − log sin(πs) ≤ 0.10002 − (πy)²/2 ≤ 0.10002 − 4.93y². Also (1−q)^{−1/2} ≤ 1 + q/2 + q²/2 for 0 ≤ q ≤ 0.1.

*m ≥ 3.* κ = ΣK_j ≤ mc₀ ≤ 3c₀(m=3) = 3 min(ζ,s)/(2+ζ), because m/(m−1+ζ) decreases in m. By Lemma 7, X ≤ 2(0.9368κ)^{1/2}.
 ζ ≤ s: κ ≤ 1.08/2.36 < 0.4577, X < 1.3097.
 ζ = 1/2 − y: κ ≤ 1.08/(2.5−y) = 0.432/(1−0.4y), X ≤ 1.2724(1−0.4y)^{−1/2} ≤ 1.2724 + 0.2545y + 0.102y². So η + X ≤ 1.37242 + 0.2545y − 4.82y² ≤ 1.37242 + 0.2545²/(4·4.82) < 1.376.
*m = 2.* c₀ = min(ζ,s)/(1+ζ) ≤ 0.36/1.36 < 0.2648, and K_j ≤ c ≤ (1+p₀)c₀ < 1/2, because p₀ < d/2 < 1/2. The integrand in X is ≤ the sum of its two terms; so by Lemma 8 X ≤ P(K₁) + P(K₂) ≤ 2P((K₁+K₂)/2) ≤ 2P(c₀) ≤ (8/π)·1.0185·c₀^{1/2} ≤ 2.5937c₀^{1/2}.
 ζ ≤ s: X ≤ 2.5937·0.2648^{1/2} < 1.335.
 ζ = 1/2 − y: c₀ = 0.24/(1−2y/3), c₀^{1/2} ≤ 0.4899(1 + y/3 + 2y²/9), X ≤ 1.2707 + 0.4236y + 0.283y². So η + X ≤ 1.37072 + 0.4236y − 4.64y² ≤ 1.37072 + 0.4236²/(4·4.64) < 1.381.
In all cases η + X < 1.3862 < log 4. This proves (5.6), (★) and Theorem Q. ∎

The proof gives more: log sup_I|p| ≤ N log(4|I|/|E|) + ∫log|p| dμ with the measure μ of Step 1, which depends only on E, I and t₀.

## 6. The Example

Let D(δ) = log sup_{[0,1]}|p| − ∫log|p| dμ_δ − log(4/δ), p(t) = sin πt, δ ∈ (0,1); here sup_{[0,1]}|p| = 1, |E_δ| = δ.

**Proposition E.** D(δ) = 4G/π − log π + r(δ) with 0 < r(δ) ≤ δ² for every δ ∈ (0,1); and 4G/π − log π > 0.02.

*Proof.* Up to one point χ(x) = x for x ≤ δ/2 and χ(x) = 1 − δ + x for x > δ/2. Put x = δ sin²(σ/2), σ ∈ (0,π). Then dx = δ sin(σ/2)cos(σ/2)dσ and (x(δ−x))^{1/2} = δ sin(σ/2)cos(σ/2), so the arcsine law becomes dσ/π, and x ≤ δ/2 iff σ ≤ π/2. For σ > π/2, sin πχ(x) = sin π(δ − x) with δ − x = δ sin²((π−σ)/2). So the two halves give the same integral:
  ∫log|p| dμ_δ = (2/π)∫_0^{π/2} log sin(y(σ)) dσ, y(σ) = πδ sin²(σ/2) ∈ (0, π/2).
For 0 < y < π/2: 1 − y²/6 ≤ (sin y)/y < 1 and y²/6 < 0.42, so 0 < ρ(y) := −log((sin y)/y) ≤ (y²/6)/(1 − y²/6) ≤ 0.3y². Hence
  ∫log|p| dμ_δ = log(πδ) + (4/π)∫_0^{π/2} log sin(σ/2) dσ − r(δ), 0 < r(δ) = (2/π)∫_0^{π/2}ρ(y(σ))dσ ≤ 0.3(πδ/2)² ≤ δ².
The series log(2 sin θ) = −Σ_{n≥1} cos(2nθ)/n converges in L²(0,π) and may be integrated over [0,π/4]:
  ∫_0^{π/4} log(2 sin θ)dθ = −½Σ_{n≥1} sin(nπ/2)/n² = −G/2.
So (4/π)∫_0^{π/2} log sin(σ/2)dσ = (8/π)∫_0^{π/4} log sin θ dθ = (8/π)(−(π/4)log 2 − G/2) = −log 4 − 4G/π. Therefore
  D(δ) = −log(πδ) + log 4 + 4G/π + r(δ) − log 4 + log δ = 4G/π − log π + r(δ).

*The number.* The terms a_k = (2k+1)^{−2} decrease and are convex in k, so R₆ = Σ_{j≥6}(−1)^j a_j = Σ_{i≥0}(a_{6+2i} − a_{7+2i}) ≥ Σ_{i≥0}(a_{7+2i} − a_{8+2i}), and the sum of the last two series is a₆; so R₆ ≥ a₆/2 = 1/338 and
  G ≥ 1 − 1/9 + 1/25 − 1/49 + 1/81 − 1/121 + 1/338 > 0.9155.
With π < 3.1416: 4G/π > 3.662/3.1416 > 1.1656. Further e > 2.71828 and e^{0.145} > 1 + 0.145 + 0.145²/2 + 0.145³/6 > 1.1560, and 2.71828·1.1560 > 3.1423 > π, so log π < 1.145. Hence 4G/π − log π > 0.0206 > 0.02. (Numerically 0.02151373…) ∎

So D(δ) > 0.02 for every δ, not only in the limit: log sup_I|p| ≤ N log(4|I|/|E|) + ∫log|p| dμ_E fails here (N = 1, p(t) = e^{−iπt}(e^{2πit} − 1)/(2i), h = 2π, h|I| = 2π).

(Section 5.3 shows for which h_k|I| the inequality with a logarithmic mean is true.)

## 7. Proposition 2

**The number A_N.** Let 𝒮_N be the class of the sums p(t) = Σ_{j=0}^N c_je^{iλ_jt}. An A > 0 is admissible iff A ≥ (|E|/|I|)(sup_I|p|/sup_E|p|)^{1/N} for all p ∈ 𝒮_N, p ≠ 0, and all I, E (a sum p ≠ 0 is real-analytic, so sup_E|p| > 0 when |E| > 0). By Nazarov's theorem the supremum of the right-hand sides is finite; it is A_N, and it is itself admissible. A_N ≥ 1 (take p = 1, E = I). So for every p ∈ 𝒮_N, every bounded interval J and every measurable E ⊂ J with |E| > 0
  (7.1) sup_J|p|^{1/N} ≤ A_N (|J|/|E|) sup_E|p|^{1/N}.

**(i)** Let 0 ≤ ε < 1, |E| ≥ (1−ε)A_NTs > 0 (so s > 0), and let J ⊃ E be a bounded interval. By (7.1), sup_J|p|^{1/N} ≤ A_N|J|s/|E| ≤ A_N|J|s/((1−ε)A_NTs) = |J|/((1−ε)T). ∎ (The proof uses only that A_N is admissible; the statement holds with every admissible constant in place of A_N.)

**(ii)** Let |E| = A_NTs > 0, |p(0)| = 1, inf E > 0, sup_I|p| = 1.

*First claim.* Let t < inf E (t may be negative). Then E ⊂ J := [t,T], |J| = T − t, and (i) with ε = 0 gives |p(t)|^{1/N} ≤ (T − t)/T, i.e. |p(t)| ≤ (1 − t/T)^N.

*Second claim.* p is smooth and p(0) ≠ 0, so g(t) = log|p(t)| − N log(1 − t/T) is differentiable near 0. By the first claim g ≤ 0 on (−∞, inf E) near 0, a two-sided neighbourhood of 0 because inf E > 0, and g(0) = 0. So g has a local maximum at 0, g′(0) = 0, i.e. (log|p|)′(0) = −N/T.

*Third claim.* |p| ≤ 1 on I. Suppose |p(t₁)| = 1 for some t₁ ∈ (0,T). Let E₁ = E ∩ [0,t₁], E₂ = E ∩ [t₁,T]. I claim
  (7.2) |E₁| ≤ A_Nt₁s₁ ≤ A_Nt₁s, |E₂| ≤ A_N(T − t₁)s, where s₁ = sup_{E₁}|p|^{1/N} ≤ s (s₁ := 0 if E₁ = ∅).
This is trivial for a set of measure zero. If |E₁| > 0, apply (7.1) to J = [0,t₁], E₁: the left side is 1, because |p(0)| = 1. If |E₂| > 0, apply (7.1) to J = [t₁,T], E₂: the left side is 1, because |p(t₁)| = 1, and sup_{E₂}|p|^{1/N} ≤ s.
Adding, A_NTs = |E| = |E₁| + |E₂| ≤ A_Nt₁s + A_N(T−t₁)s = A_NTs, so all inequalities in (7.2) are equalities: |E₁| = A_Nt₁s₁ and s₁ = s > 0. Therefore p, the interval [0,t₁] and the set E₁ satisfy all hypotheses of (ii) with T, s replaced by t₁, s₁: sup_{[0,t₁]}|p| = 1 = |p(0)|, |E₁| = A_Nt₁s₁ > 0, inf E₁ ≥ inf E > 0. The second claim gives (log|p|)′(0) = −N/t₁. But (log|p|)′(0) = −N/T and t₁ < T, a contradiction. So |p| < 1 on (0,T). ∎

*Comment.* (ii) is a statement about extremal configurations; it does not say that they exist. For p(t) = P(e^{iht}) Sections 3, 4 show that the best constant is 4·2^{−1/N}; hence A_N ≥ 4·2^{−1/N}.

## 8. Numerical tests (programs and outputs in `EX/n129P_blind_code/`)

Tests 1–3 were run on the statements before any proof was written; tests 4–12 check the lemmas and the stronger forms. For fixed p and I the inequality for all E is equivalent to m(c) := |{t ∈ I: |p(t)| ≤ c sup_I|p|}| ≤ 4Lc^{1/N} for 0 < c ≤ 1, because every E lies in {|p| ≤ sup_E|p|}. So R := sup_c m(c)/(Lc^{1/N}) must be ≤ 4.

| test | content | result |
|---|---|---|
| `test1_random.py` | h = 1, 18 lengths L from 0.01 to 50 (seven of them > 2π), N = 1, 2, 3, 5, 8, 13, seven families of zeros (on and off the circle, clusters at the ends, in the middle, outside I), 113,400 polynomials; 20,000 random unions of 1–6 intervals | largest R = 3.85 (L = 0.01, N = 13; best constant 4·2^{−1/13} = 3.79; the grid of 4000 points has an error of up to 5% in R); no violation for the unions |
| `test2_optimize.py` | maximisation of R over the zeros (Theorem P) and over zeros and h_k ≤ 2π/\|I\| (products) | never above 4·2^{−1/N} by more than the grid error (1%); large values only for small h\|I\| |
| `test3_example.py` | D(δ) for δ = 0.9, …, 10^{−6}, 30 digits | D(δ) − (4G/π − log π) = 0.0932…·δ² for small δ, positive for all δ tested; 4G/π − log π = 0.0215137302738… |
| `test4_lemmas.py` | Lemmas 4 and 5 (and an earlier version of Lemma 6) on random data, minimisation in Lemma 5 | no violation; the minimum in Lemma 5 is attained (ratio 1.000) |
| `test5_half.py` | Theorem P⁺ and (5.1), i.e. with the factor ½, grid of 40,000 points | sup_c m(c)/(L(c/2)^{1/N}) ≤ 3.946 < 4 (L = 0.02); (5.1): equality reached for N = 1, no violation |
| `test6_lemma3_steps.py` | the identities in Steps 1–4 of the arc lemma (Lemma 5), 40 digits | errors ≤ 10^{−39}; the value at ∞ confirmed at \|w\| = 10^{12} |
| `test7_lemma4_pi.py` | Lemma 6 for hL ≤ π with the explicit x of the proof, 60,000 cases | no violation; for hL = 3.2 and 3.4 no x works |
| `test8_cut_lemma.py` | Lemma 3 for all hL ≤ 2π with the explicit χ of the proof, 80,000 cases; the bound of Lemma 4 used in Case 2 | no violation |
| `test9_geometric_mean.py` | Theorem U: the claim on m(r), the worst set E for one factor (exact distribution function, h up to 200), products of 2–5 factors with random h_k ≤ 100 | no violation; the worst case is −0.0012 in log scale (h → 0, \|E\| → 0), so 2e is reached in the limit |
| `test10_star.py` | the claim (★) of 5.5 with the exact minimum over all E on a grid of 480 cells (dynamic programming), d = 0.15, …, 2 | ∫log\|f/f(t₀)\|dμ_F − log(\|F\|/4) ≥ 0.278 for all d ≤ 1 tested |
| `test11_theoremQ.py` | Lemma 7 (identity and estimate), Lemma 8, the two final inequalities of Step 5, and Step 1 for 12,000 random (E, t₀, h, x) | identity up to 2·10^{−6}; no violation; largest values in Step 5: 1.3767 (m = 2), 1.3757 (m ≥ 3), log 4 = 1.3863 |
| `test12_products_large_h.py` | Theorem Q directly (supremum over E, no measure): 20,000 random products of 1–6 factors with h_k up to 80, and maximisation over zeros and h_k in four ranges | largest R = 3.05 (random), 2.85 (optimised); for h_k ≥ 2π/\|I\| at most 1.4 |

## 9. What is used, order of the constants, what is not proved

* Used in the main proof: Lebesgue measure, concavity of the sine, Chebyshev's inequality on an interval. Lemma 5 uses the maximum principle. Nazarov's theorem is used only for A_N < ∞ in Proposition 2. The two black boxes are used only in 5.1.
* Order of choices: N, h (or h_k), P, I, E are given; then the maximum point t₀; then the χ_k (or τ_k), which depend on t₀. In Case 2: K = ⌈h|I|/(2π)⌉, β = min(h|E|/K, π), F′. No other constant is chosen.
* Not proved and not claimed: the extra factor ½ for products with different h_k and some h_k > 2π/|I|; general real frequencies with three or more terms; existence of extremal triples in Proposition 2 (ii) (for N = 1 there are none, Proposition S).
