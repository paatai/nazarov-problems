# salem-lp — constructor A (mechanism: multi-scale Riesz products with a slowly modulated three-term factor)

Author role: constructor A (first pass; constructor B's file not read). Date 2026-12-06. Every claim is tagged.
Statement attacked: `NOTE.md` §2, question **Q** (and the variants Q⁻, Q_m).

## 0. Summary of results

- **Theorem 1 [proved, audit pending] (negative answer to Q).** Let p ∈ (0,2) ∪ (2,∞). For every δ ∈ (0,2π), every η ∈ (0,1) and
  every N_0 ≥ 1 there is an *analytic* trigonometric polynomial f (spec f ⊂ Z_{≥0}), whose spectrum is N_0-separated
  (|λ−λ'| > N_0 for λ ≠ λ'), and an arc J of length δ such that

  ∫_J |f|^p ≥ (1−η) ∫_T |f|^p.

  Equivalently Φ_p(δ, N) = 1 for all δ > 0 and all N. Explicitly one can take f = f_{r,N}, J = J_δ, where

  f_{r,N}(x) = Π_{i=1}^{r} (1 + e^{iN^i x} + e^{i(2N^i+1)x}),   J_δ = [π−δ/2, π+δ/2] (p < 2),   J_δ = [−δ/2, δ/2] (p > 2),

  with r = r(p,δ,η) large and then N = N(p,δ,η,N_0) large.
- **Theorem 2 [proved, audit pending] (the lower-bound direction Q⁻ also fails).** For p ≠ 2, every δ, η, N_0 there is f as above
  and an arc J' of length 2π − δ with ∫_{J'} |f|^p ≤ η ∫_T |f|^p. (J' is the closure of T ∖ J_δ.)
- **Proposition 3 [proved, audit pending] (multi-scale reduction).** If P(x, y_1, …, y_r) is a trigonometric polynomial whose
  spectrum is a graph over the y-variables, then f_N(x) = P(x, Nx, N²x, …, N^r x) has (N/2)-separated spectrum for N large and
  ∫_J |f_N|^p → (2π)^{-r} ∫_J ∫_{T^r} |P(x,y)|^p dy dx for every arc J and every p > 0.
- The mechanism in one line: as N → ∞ the local L^p density of f_{r,N} at x is h_p(cos(x/2))^r, where
  h_p(c) = (1/2π) ∫_0^{2π} (1 + 4cos²w + 4c cos w)^{p/2} dw is strictly concave (p < 2) / strictly convex (p > 2) / constant (p = 2)
  in c; the r-th power concentrates at the maximum.

## 1. Notation

- T = R/2πZ, identified with any interval of length 2π. Arcs J = [a, a+ℓ] (mod 2π) with 0 < ℓ ≤ 2π; |J| = ℓ. dx is Lebesgue measure
  (∫_T dx = 2π). For a trigonometric polynomial f(x) = Σ_λ c_λ e^{iλx}, spec f = {λ : c_λ ≠ 0}.
- Λ ⊂ Z is N-separated if |λ − λ'| > N for all λ ≠ λ' in Λ.
- Φ_p(δ,N) as in NOTE §2.

## 2. Multi-scale reduction (Proposition 3)

Setting. Let r ≥ 1, F ⊂ Z^r finite and nonempty, ξ : F → Z, and (c_η)_{η∈F} complex numbers, all nonzero. Put

  P(x, y) = Σ_{η∈F} c_η e^{i(ξ(η)x + η·y)},   (x, y) ∈ T × T^r,  η·y = Σ_{i=1}^r η_i y_i,

so that spec P = {(ξ(η), η) : η ∈ F} is a graph over the y-coordinates. Let D = max_{η,η'∈F} max_i |η_i − η'_i| and
X = max_{η,η'∈F} |ξ(η) − ξ(η')|. For an integer N ≥ 2 define

  f_N(x) = P(x, Nx, N²x, …, N^r x) = Σ_{η∈F} c_η e^{iλ_N(η)x},   λ_N(η) = ξ(η) + Σ_{i=1}^r η_i N^i ∈ Z.

(f_N is a well-defined function on T because all N^i are integers.)

**Lemma 2.1 [proved] (separation).** If N ≥ max(4D + 1, 4X) then |λ_N(η) − λ_N(η')| ≥ N/2 for all η ≠ η' in F. In particular
λ_N is injective, spec f_N = λ_N(F), and spec f_N is (N/2 − 1)-separated.

*Proof.* Let η ≠ η' and i* = max{i : η_i ≠ η'_i} (so 1 ≤ i* ≤ r). Then

  λ_N(η) − λ_N(η') = (η_{i*} − η'_{i*}) N^{i*} + Σ_{i<i*} (η_i − η'_i) N^i + (ξ(η) − ξ(η')).

The first term has absolute value ≥ N^{i*}. The second has absolute value ≤ D Σ_{i=1}^{i*−1} N^i = D (N^{i*} − N)/(N − 1) < D N^{i*}/(N−1)
≤ N^{i*}/4, because N − 1 ≥ 4D. The third has absolute value ≤ X ≤ N/4. Hence
|λ_N(η) − λ_N(η')| > N^{i*} − N^{i*}/4 − N/4 ≥ (3/4)N − N/4 = N/2. ∎

**Lemma 2.2 [proved] (equidistribution along the curve x ↦ (x, Nx, …, N^r x)).** Let J be an arc and G ∈ C(T^{1+r}). Then

  lim_{N→∞} ∫_J G(x, Nx, N²x, …, N^r x) dx = (2π)^{-r} ∫_J ∫_{T^r} G(x, y) dy dx.

*Proof.* (a) Characters. Let G(x,y) = e^{i(k_0 x + k·y)} with k = (k_0, k_1, …, k_r) ∈ Z^{1+r}. If k_1 = … = k_r = 0, both sides equal
∫_J e^{ik_0x} dx for every N. Otherwise the right side is 0 (since ∫_T e^{ik_iy_i}dy_i = 0 for some k_i ≠ 0), and the left side is
∫_J e^{iK_N x} dx with K_N = k_0 + Σ_{i=1}^r k_i N^i. Let i* = max{i ≥ 1 : k_i ≠ 0} and κ = max_i |k_i|. For N ≥ 2,
|K_N| ≥ N^{i*} − κ Σ_{i=1}^{i*−1} N^i − κ ≥ N^{i*}(1 − κ/(N−1)) − κ, which tends to +∞ as N → ∞ (i* ≥ 1). For an arc J = [a, a+ℓ],
|∫_a^{a+ℓ} e^{iKx} dx| ≤ 2/|K| for K ≠ 0. So the left side tends to 0.
(b) By linearity the claim holds for every trigonometric polynomial on T^{1+r}.
(c) General G ∈ C(T^{1+r}): given ε > 0, by Fejér's theorem on T^{1+r} (or Stone–Weierstrass) there is a trigonometric polynomial
Q with sup|G − Q| ≤ ε. Then |∫_J (G − Q)(x, Nx, …) dx| ≤ 2πε and |(2π)^{-r}∫_J∫_{T^r}(G − Q)| ≤ 2πε. Hence
limsup_N |LHS_N(G) − RHS(G)| ≤ 4πε for every ε > 0. ∎

**Proposition 3 [proved].** Let p > 0 and φ_P(x) = (2π)^{-r} ∫_{T^r} |P(x,y)|^p dy. Then φ_P is continuous on T, spec f_N is
(N/2 − 1)-separated for N ≥ max(4D+1, 4X), and for every arc J, lim_{N→∞} ∫_J |f_N|^p dx = ∫_J φ_P(x) dx.

*Proof.* G = |P|^p is continuous on T^{1+r} (P is a trigonometric polynomial and z ↦ |z|^p is continuous on C for p > 0), so φ_P is
continuous (uniform continuity of G on the compact torus) and Lemma 2.2 applies to G, since |f_N(x)|^p = G(x, Nx, …, N^r x).
Separation is Lemma 2.1. ∎

*Remark 2.3.* The condition "graph over y" is exactly what makes λ_N injective for large N; Proposition 3 converts any
x-dependence of the y-profile of P into a non-uniform distribution of the L^p mass of a function with huge gaps. For p = 2,
φ_P(x) = Σ_η |c_η|² is constant (Parseval in y), consistent with Ingham–Salem.

## 3. The three-term factor and its L^p profile

Let g(x, y) = 1 + e^{iy} + e^{i(x+2y)} (r = 1, F = {0,1,2}, ξ(0) = ξ(1) = 0, ξ(2) = 1).

**Lemma 3.1 [proved].** For all x, y ∈ R, with w = y + x/2,

  |g(x,y)|² = 1 + 4cos²w + 4 cos(x/2) cos w.

Consequently, for p > 0, φ_g(x) := (1/2π) ∫_T |g(x,y)|^p dy = h_p(cos(x/2)), where

  h_p(c) = (1/2π) ∫_0^{2π} (1 + 4cos²w + 4c cos w)^{p/2} dw,   c ∈ [−1, 1].

*Proof.* e^{−i(y + x/2)} g(x,y) = e^{−iw} + e^{−ix/2} + e^{iw} = 2cos w + e^{−ix/2}. Hence
|g|² = (2cos w + cos(x/2))² + sin²(x/2) = 4cos²w + 4cos w cos(x/2) + 1. For fixed x the map y ↦ w = y + x/2 is a translation of T
(the integrand is 2π-periodic in y), so ∫_T |g(x,y)|^p dy = ∫_0^{2π} (1 + 4cos²w + 4cos(x/2)cos w)^{p/2} dw. ∎

Note 1 + 4cos²w + 4c cos w = (2cos w + c)² + (1 − c²) ≥ 0 for |c| ≤ 1, so h_p is well defined, and h_p(c) > 0.

**Lemma 3.2 [proved] (shape of h_p).**
(a) h_p is continuous on [−1,1] and even.
(b) If 0 < p < 2, h_p is strictly concave on [−1,1]; hence h_p(c) < h_p(0) for every c ∈ [−1,1] ∖ {0}, and h_p is strictly decreasing on [0,1].
(c) If p > 2, h_p is strictly convex on [−1,1]; hence h_p(c) > h_p(0) for c ≠ 0, h_p is strictly increasing on [0,1], and
    max_{[−1,1]} h_p = h_p(±1) is attained only at c = ±1.
(d) h_2 ≡ 3.

*Proof.* Write A(w) = 1 + 4cos²w, B(w) = 4cos w and u_c(w) = A(w) + cB(w) = (2cos w + c)² + 1 − c².
(a) (c, w) ↦ u_c(w)^{p/2} is continuous on the compact set [−1,1] × T (u_c ≥ 0 there and t ↦ t^{p/2} is continuous on [0,∞)), so h_p
is continuous. Evenness: A(w+π) = A(w), B(w+π) = −B(w), so h_p(−c) = (1/2π)∫ u_c(w+π)^{p/2} dw = h_p(c).
(b) Let 0 < p < 2. For c ∈ (−1,1), u_c(w) ≥ 1 − c² > 0 for all w. The function t ↦ t^{p/2} is strictly concave on (0,∞). For fixed w
with cos w ≠ 0, c ↦ u_c(w) is affine and non-constant, so c ↦ u_c(w)^{p/2} is strictly concave on (−1,1). Take c_0 ≠ c_1 in (−1,1),
t ∈ (0,1), c_t = (1−t)c_0 + t c_1. Then u_{c_t}(w)^{p/2} > (1−t)u_{c_0}(w)^{p/2} + t u_{c_1}(w)^{p/2} for all w with cos w ≠ 0 (all but
two points of T), and integrating gives h_p(c_t) > (1−t)h_p(c_0) + t h_p(c_1). So h_p is strictly concave on (−1,1), hence (by
continuity) concave on [−1,1]. Strictness up to the endpoints: if c_0 = −1 or c_1 = 1, apply the strict inequality on (−1,1) to
nearby interior points and pass to the limit using concavity — concretely, for c ∈ (0,1): evenness and strict concavity on (−1,1) give
h_p(c) < h_p(0); and concavity on [−1,1] gives h_p(1/2) ≥ (h_p(0) + h_p(1))/2, so h_p(1) ≤ 2h_p(1/2) − h_p(0) < h_p(0). Strict
monotonicity on [0,1]: for 0 ≤ c < c' < 1 write c = s c' + (1−s)(−c') with s = (1 + c/c')/2 ∈ [1/2, 1); strict concavity and evenness
give h_p(c) > s h_p(c') + (1−s) h_p(−c') = h_p(c'). For c' = 1 and 0 ≤ c < 1 pick c'' ∈ (c,1): h_p(c) > h_p(c'') ≥ h_p(1), the last
step by concavity on [−1,1] (h_p(c'') ≥ ((1+c'')/2) h_p(1) + ((1−c'')/2) h_p(−1) = h_p(1)).
(c) Same argument with t ↦ t^{p/2} strictly convex on (0,∞) for p > 2 (all inequalities reversed; for the endpoints use convexity
on [−1,1], which follows from continuity).
(d) (1/2π)∫(1 + 4cos²w + 4c cos w) dw = 1 + 2 + 0 = 3. ∎

**Corollary 3.3 [proved].** φ_g(x) = h_p(cos(x/2)) is a well-defined continuous positive function on T (h_p even). If 0 < p < 2, its
maximum M_p = h_p(0) = (1/2π)∫_0^{2π}(1 + 4cos²w)^{p/2} dw is attained only at x = π. If p > 2, its maximum h_p(1) =
(1/2π)∫_0^{2π} |1 + 2cos w|^p dw is attained only at x = 0. (cos(x/2) = 0 ⟺ x ≡ π, cos(x/2) = ±1 ⟺ x ≡ 0 mod 2π.)

Numerical values (code_A/check_h.py, [numerical]): h_1(0) = 1.67761, h_1(1) = 1/3 + 2√3/π = 1.43599; h_{1/2}(0) = 1.28387,
h_{1/2}(1) = 1.11418; h_{3/2}(0) = 2.22748, h_{3/2}(1) = 2.01885; h_3(0) = 5.63938, h_3(1) = 7.29529.

## 4. Proof of Theorems 1 and 2

Fix p ∈ (0,2) ∪ (2,∞). Let x_* = π if p < 2 and x_* = 0 if p > 2, and for δ ∈ (0,2π) let J_δ = [x_* − δ/2, x_* + δ/2] and
J'_δ = closure of T ∖ J_δ (an arc of length 2π − δ).

**Step 1 (the product and its spectrum).** For r ≥ 1 let P_r(x, y_1, …, y_r) = Π_{i=1}^r g(x, y_i). Expanding,
P_r = Σ_{η∈{0,1,2}^r} e^{i(ξ(η)x + η·y)} with ξ(η) = #{i : η_i = 2}. This is a graph over y (each η ∈ F = {0,1,2}^r occurs once, all
coefficients equal 1), with D = 2 and X = r. Then f_{r,N}(x) = P_r(x, Nx, …, N^r x) = Π_{i=1}^r (1 + e^{iN^ix} + e^{i(2N^i+1)x}) and
spec f_{r,N} = {ξ(η) + Σ_i η_i N^i : η ∈ {0,1,2}^r} ⊂ Z_{≥0}. By Lemma 2.1, for N ≥ max(9, 4r) all 3^r frequencies are distinct and
pairwise at distance ≥ N/2.

**Step 2 (limit profile).** By Fubini, φ_{P_r}(x) = Π_{i=1}^r (1/2π)∫_T |g(x,y_i)|^p dy_i = φ_g(x)^r. By Proposition 3, for every arc J,

  lim_{N→∞} ∫_J |f_{r,N}|^p dx = ∫_J φ_g(x)^r dx.   (4.1)

**Step 3 (concentration as r → ∞).** Let M = max_T φ_g = φ_g(x_*) (Corollary 3.3). The set J'_δ is compact and does not contain x_*,
so M' := max_{J'_δ} φ_g < M. Put κ = (M − M')/2 > 0 and U = {x ∈ J_δ : φ_g(x) > M − κ}; U is relatively open in J_δ and contains x_*,
an interior point of J_δ, so ℓ := |U| > 0. Then

  ∫_{J'_δ} φ_g^r ≤ 2π M'^r,   ∫_{J_δ} φ_g^r ≥ ℓ (M − κ)^r,

and since M' < M − κ,

  ∫_{J'_δ} φ_g^r / ∫_{J_δ} φ_g^r ≤ (2π/ℓ) (M'/(M − κ))^r → 0   (r → ∞).   (4.2)

**Step 4 (conclusion).** Given δ ∈ (0,2π), η ∈ (0,1) and N_0 ≥ 1: by (4.2) choose r with ∫_{J'_δ}φ_g^r ≤ (η/2)∫_T φ_g^r (note
∫_T = ∫_{J_δ} + ∫_{J'_δ}, the common endpoints being null). By (4.1) applied to the arcs J_δ, J'_δ and T, and since ∫_T φ_g^r > 0,

  lim_{N→∞} ∫_{J'_δ}|f_{r,N}|^p / ∫_T |f_{r,N}|^p = ∫_{J'_δ}φ_g^r / ∫_T φ_g^r ≤ η/2.

Choose N ≥ max(9, 4r, 2N_0 + 2) such that the ratio on the left is ≤ η. Then spec f_{r,N} ⊂ Z_{≥0} is (N/2)-separated, hence
|λ − λ'| ≥ N/2 ≥ N_0 + 1 > N_0, and

  ∫_{J_δ} |f_{r,N}|^p ≥ (1 − η) ∫_T |f_{r,N}|^p,   ∫_{J'_δ} |f_{r,N}|^p ≤ η ∫_T |f_{r,N}|^p.

The first inequality is Theorem 1 (|J_δ| = δ), the second is Theorem 2 (|J'_δ| = 2π − δ). Since δ, η, N_0 were arbitrary,
Φ_p(δ, N_0) = 1 for every δ > 0 and N_0. ∎

**Remarks 4.1.**
1. *All readings of Q fail.* Because Φ_p(δ,N) = 1 for every δ > 0 and every N, Q fails for any order of quantifiers and for arcs of any
   length δ(N) > 0, e.g. arcs at the gap scale K/N (NOTE §2). The construction is in H^p (spectrum ⊂ Z_{≥0}).
2. *Consistency with Hölder + Ingham.* ‖f_{r,N}‖_2² = 3^r·2π while ∫_T |f_{r,N}|^p → ∫_T φ_g^r ≤ 2π M_p^r with M_p < 3^{p/2} for p < 2
   (Hölder, strict since |g(π,·)| is not constant): f_{r,N} is exponentially peaky (‖f‖_p/‖f‖_2 ≤ (M_p^{1/p}/√3)^r(1+o(1))), as the
   catalogue's remark (d) requires. Off J_δ it is peakier still; on J_δ its y-profile is the flattest one, 1 − 2i sin w-type.
3. *Lower bound Q⁻ (true Salem direction).* Theorem 2 shows that no inequality ∫_J |f|^p ≥ c(|J|)∫_T|f|^p (N ≥ N_0(|J|)) holds for any
   p ≠ 2, even for |J| = 2π − δ. So for p ≠ 2 neither half of the Ingham–Salem two-sided estimate survives.
4. *Why p = 2 is exceptional.* For p = 2 every y-profile has the same L² norm (Parseval), so φ_P is constant for every P; for p ≠ 2 a
   single three-term factor already makes φ_P non-constant, and multiplying independent scales amplifies any non-constancy.
