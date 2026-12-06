# salem-lp — constructor A (mechanism: multi-scale Riesz products with a slowly modulated three-term factor)

Author role: constructor A (first pass; constructor B's file not read). Date 2026-12-06. Every claim is tagged.
Statement attacked: `NOTE.md` §2, question **Q** (and the variants Q⁻, Q_m).

## 0. Summary of results

**Prior art (found after the proof was written, by a prior-art search):** Theorems 1–2 and Proposition 3 below are **known**.
A. Bonami and Sz. Gy. Révész, "Integral concentration of idempotent trigonometric polynomials with gaps", arXiv:0707.3023 (2007),
Amer. J. Math. 131(4) (2009) 1065–1108: Proposition 9 (proved via Proposition 16, Lemma 17 and Proposition 19) gives full
p-concentration with arbitrarily large gaps for every p ≠ 2, by the *same* Riesz product Π_j f(x, R^j x) with the *same* factor
f(x,y) = 1 + e(y) + e(x+2y) (their Prop. 19: marginal p-integral has a strict maximum at 1/2 for p < 2, at 0 for p > 2); their
Remark 15 states that this rules out Ingham-type inequalities for p ≠ 2 and settles Zygmund's question (Trig. Series, Notes to Ch. V §9,
p. 380). So W001-Q4 was answered negatively in 2007. §2–§4 below are an independent, self-contained re-proof (with the concavity
argument of Lemma 3.2 in place of their derivative computation). Theorem 4 (§6) and Proposition 6 / Theorem 5 (§7) are not in that
paper as far as constructor A can tell (novelty to be checked by the literature role).

- **Theorem 1 [proved, audit pending; KNOWN — Bonami–Révész 2009, Prop. 9] (negative answer to Q).** Let p ∈ (0,2) ∪ (2,∞). For every δ ∈ (0,2π), every η ∈ (0,1) and
  every N_0 ≥ 1 there is an *analytic* trigonometric polynomial f (spec f ⊂ Z_{≥0}), whose spectrum is N_0-separated
  (|λ−λ'| > N_0 for λ ≠ λ'), and an arc J of length δ such that

  ∫_J |f|^p ≥ (1−η) ∫_T |f|^p.

  Equivalently Φ_p(δ, N) = 1 for all δ > 0 and all N. Explicitly one can take f = f_{r,N}, J = J_δ, where

  f_{r,N}(x) = Π_{i=1}^{r} (1 + e^{iN^i x} + e^{i(2N^i+1)x}),   J_δ = [π−δ/2, π+δ/2] (p < 2),   J_δ = [−δ/2, δ/2] (p > 2),

  with r = r(p,δ,η) large and then N = N(p,δ,η,N_0) large.
- **Theorem 2 [proved, audit pending; immediate from the known Theorem 1] (the lower-bound direction Q⁻ also fails).** For p ≠ 2, every δ, η, N_0 there is f as above
  and an arc J' of length 2π − δ with ∫_{J'} |f|^p ≤ η ∫_T |f|^p. (J' is the closure of T ∖ J_δ.)
- **Proposition 3 [proved, audit pending; KNOWN — standard, cf. Bonami–Révész Lemma 17] (multi-scale reduction).** If P(x, y_1, …, y_r) is a trigonometric polynomial whose
  spectrum is a graph over the y-variables, then f_N(x) = P(x, Nx, N²x, …, N^r x) has (N/2)-separated spectrum for N large and
  ∫_J |f_N|^p → (2π)^{-r} ∫_J ∫_{T^r} |P(x,y)|^p dy dx for every arc J and every p > 0.
- **Theorem 4 [proved, audit pending] (robustness).** The same holds with spec f = {jN + ξ_j : 0 ≤ j ≤ Y}, ξ_j ∈ {0,…,r}: a bounded
  perturbation of an arithmetic progression, all consecutive gaps in [N − r, N + r] (§6).
- **Proposition 6 and Theorem 5 [proved, audit pending] (quantitative, m terms; §7).** Let δ_p(m) be the infimum of arc lengths that
  can carry half of ∫_T|f|^p for some f with ≤ m terms and gaps > N, in the limit N → ∞. For 0 < p < 2:
  π(2/π)^p m^{−(2−p)/2} ≤ δ_p(m) ≤ C_p m^{−α_p} for an explicit (tiny) α_p > 0. The true order is open.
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
∫_J e^{iK_N x} dx with K_N = k_0 + Σ_{i=1}^r k_i N^i. Let i* = max{i ≥ 1 : k_i ≠ 0} and k̄ = max_{0≤i≤r} |k_i|. For N ≥ 2,
|K_N| ≥ N^{i*} − k̄ Σ_{i=1}^{i*−1} N^i − k̄ ≥ N^{i*}(1 − k̄/(N−1)) − k̄, which tends to +∞ as N → ∞ (i* ≥ 1). For an arc J = [a, a+ℓ],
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
continuity) concave on [−1,1]. Strict concavity on the closed interval: if for some c_0 < c_1 in [−1,1] and t ∈ (0,1) we had
h_p(c_t) = (1−t)h_p(c_0) + t h_p(c_1), then, with ℓ the chord through (c_0, h_p(c_0)), (c_1, h_p(c_1)), the concave function h_p − ℓ is
≥ 0 on [c_0, c_1] and vanishes at c_0, c_t, c_1; for x ∈ (c_0, c_t) the point c_t is a proper convex combination of x and c_1, so
0 = (h_p − ℓ)(c_t) ≥ (positive weight)·(h_p − ℓ)(x) ≥ 0 forces (h_p − ℓ)(x) = 0, and similarly on (c_t, c_1). Thus h_p would be affine on
[c_0, c_1] ∩ (−1,1), a nondegenerate interval, contradicting strict concavity on (−1,1).
Consequences: for c ∈ [−1,1] ∖ {0}, evenness gives h_p(0) = h_p((c + (−c))/2) > (h_p(c) + h_p(−c))/2 = h_p(c). For 0 ≤ c < c' ≤ 1 write
c = s c' + (1−s)(−c') with s = (1 + c/c')/2 ∈ [1/2, 1); strict concavity and evenness give h_p(c) > s h_p(c') + (1−s) h_p(−c') = h_p(c').
(c) Same argument with t ↦ t^{p/2} strictly convex on (0,∞) for p > 2 (all inequalities reversed): h_p is strictly convex on [−1,1],
h_p(c) > h_p(0) for c ≠ 0, and h_p is strictly increasing on [0,1]; so on [−1,1] its maximum h_p(1) = h_p(−1) is attained only at ±1.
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

## 5. Numerical evidence [numerical] (code_A/, evidence only)

- `check_h.py` → `check_h_out.txt` (mpmath, 30 digits): h_1(1) = 1/3 + 2√3/π and h_1(0) = (2/π)√5 E(k² = 4/5) agree with quadrature to
  all 30 digits; h_p(c) on c ∈ {0, .1, .25, .5, .75, .9, 1} is strictly decreasing for p ∈ {0.25, 0.5, 1, 1.5, 1.9}, constant (= 3) for
  p = 2, strictly increasing for p ∈ {2.5, 3}. Limit ratios ∫_{J_δ}φ_g^r/∫_Tφ_g^r (grid quadrature), e.g. p = 1, δ = 0.5:
  r = 1: 0.085, r = 100: 0.406, r = 1000: 0.910, r = 5000: 0.9998 (uniform share δ/2π = 0.080).
- `simulate_product.py` → `simulate_product_out.txt`: direct evaluation of f_{r,N} on a uniform grid (≥ 24 points per shortest period)
  for (r,N) = (1,200), (2,60), (3,30), (4,14); finite-N ratios vs predicted limits, e.g. r = 3, N = 30, p = 1, arc of length 2 at π:
  0.3733 vs 0.3734; arc of length 2 at 0: 0.2515 vs 0.2577 (uniform share 0.3183). Agreement improves with N; (4,14) is outside the
  asymptotic regime (N < 4r) and deviates by a few percent, as expected. Spectra: minimal gaps equal N (≥ N/2, as Lemma 2.1 predicts).

## 6. Robustness: spectra that are bounded perturbations of an arithmetic progression (C4)

**Theorem 4 [proved, audit pending].** Let p ∈ (0,2) ∪ (2,∞), δ ∈ (0,2π), η ∈ (0,1), and let r = r(p,δ,η) be such that
∫_{J'_δ} φ_g^r ≤ (η/4) ∫_T φ_g^r (exists by (4.2)). For every N_0 there are N ≥ N_0, Y ≥ 1, integers ξ_0, …, ξ_Y ∈ {0,…,r} and nonzero
c_0, …, c_Y such that f(x) = Σ_{j=0}^{Y} c_j e^{i(jN + ξ_j)x} satisfies ∫_{J_δ} |f|^p ≥ (1−η) ∫_T |f|^p. All consecutive gaps of
spec f lie in [N − r, N + r]; spec f ⊂ Z_{≥0}.

*Proof.* Step 1 (one fast variable). For an integer B ≥ 3 let Q_B(x,y) = Π_{i=1}^r g(x, B^{i−1}y) = Σ_{η∈{0,1,2}^r} e^{i(ξ(η)x + n_B(η)y)},
n_B(η) = Σ_i η_i B^{i−1}, ξ(η) = #{i : η_i = 2}. Since B ≥ 3, n_B is injective (base-B digits in {0,1,2}); let Y_B = n_B({0,1,2}^r) ⊂ [0, Y],
Y = 2(B^r − 1)/(B − 1). So Q_B has a graph spectrum over y.

Step 2 (φ_{Q_B} → φ_g^r uniformly). Let G(x, y_1, …, y_r) = Π_i |g(x, y_i)|^p ∈ C(T^{1+r}) and ε > 0. Take a trigonometric polynomial R on
T^{1+r} with sup|G − R| ≤ ε; let d be its degree in each y_i. For a character e^{i(k_0x + Σ k_i y_i)} with |k_i| ≤ d,
(1/2π)∫_T e^{i(Σ_i k_i B^{i−1})y} dy = 1 if Σ_i k_iB^{i−1} = 0 and 0 otherwise; and if B ≥ d + 2 then Σ_i k_i B^{i−1} = 0 forces all
k_i = 0 (if i* is the largest index with k_{i*} ≠ 0, |Σ| ≥ B^{i*−1} − d(B^{i*−1} − 1)/(B − 1) > 0). Hence, for B ≥ d + 2 and every x,
(1/2π)∫_T R(x, y, By, …, B^{r−1}y) dy = (2π)^{-r}∫_{T^r} R(x, y) dy, and therefore
sup_x |φ_{Q_B}(x) − φ_g(x)^r| ≤ 2ε, where φ_{Q_B}(x) = (1/2π)∫_T |Q_B(x,y)|^p dy.

Step 3 (fill the missing rows). For τ > 0 let Q_{B,τ}(x,y) = Q_B(x,y) + τ R_B(y), R_B(y) = Σ_{j∈[0,Y]∖Y_B} e^{ijy}. Then
Q_{B,τ}(x,y) = Σ_{j=0}^{Y} c_j e^{i(ξ_jx + jy)} with c_j ∈ {1, τ}, ξ_j = ξ(n_B^{-1}(j)) for j ∈ Y_B and ξ_j = 0 otherwise. Since
|R_B| ≤ Y + 1: if p ≤ 1, ||a + b|^p − |a|^p| ≤ |b|^p gives sup_x|φ_{Q_{B,τ}} − φ_{Q_B}| ≤ τ^p(Y+1)^p; if p > 1, Minkowski in L^p(dy/2π)
gives |φ_{Q_{B,τ}}^{1/p} − φ_{Q_B}^{1/p}| ≤ τ(Y+1), both p-th roots lie in [0, K], K = 3^r + τ(Y+1), and |a^p − b^p| ≤ pK^{p−1}|a − b|
there, so sup_x|φ_{Q_{B,τ}} − φ_{Q_B}| ≤ pK^{p−1}τ(Y + 1). In both cases this tends to 0 as τ → 0 with B fixed.

Step 4 (two-scale limit). f_N(x) := Q_{B,τ}(x, Nx) = Σ_{j=0}^Y c_j e^{i(jN + ξ_j)x}. Proposition 3 with one fast variable (F = {0,…,Y})
gives ∫_J |f_N|^p → ∫_J Φ for every arc J, where Φ = φ_{Q_{B,τ}}. Consecutive gaps are N + ξ_{j+1} − ξ_j ∈ [N − r, N + r].

Step 5. Let ε' = sup_T|Φ − φ_g^r| ≤ 2ε + sup|φ_{Q_{B,τ}} − φ_{Q_B}|. Choose ε, then B ≥ d(ε) + 2, then τ, so that
2πε' ≤ (η/8)∫_Tφ_g^r. Then ∫_{J'_δ}Φ ≤ (η/4 + η/8)∫_Tφ_g^r and ∫_TΦ ≥ (1 − η/8)∫_Tφ_g^r, so ∫_{J'_δ}Φ/∫_TΦ ≤ (3η/8)/(1 − η/8) < η/2.
By Step 4 choose N ≥ N_0 + r + 1 with ∫_{J'_δ}|f_N|^p ≤ η∫_T|f_N|^p. Then all gaps are ≥ N − r > N_0. ∎

*Numerical evidence [numerical]* (`code_A/check_near_ap.py` → `check_near_ap_out.txt`; r = 3, B = 5, τ = 0.01, 63 frequencies, 36
filled rows): for N = 400 (gaps in [398, 402]) and N = 2000, the finite-N mass ratio on the arc of length 2 (resp. 1) centred at π
agrees with the limit ∫_Jφ_{Q_{B,τ}}/∫_Tφ_{Q_{B,τ}} and with ∫_Jφ_g^3/∫_Tφ_g^3 to 3–4 digits, e.g. p = 1: 0.3737 / 0.3735 / 0.3733
(uniform share 0.3183); p = 0.5: 0.3643 / 0.3642 / 0.3643.

*Remark 6.1.* So even spectra {jN + ξ_j} with 0 ≤ ξ_j ≤ r (a bounded perturbation of NZ_{≥0}, "relatively dense", gaps in
[N − r, N + r]) do not rescue Q. Any positive statement must use more arithmetic structure (e.g. Hadamard lacunarity, where Q holds).

## 7. Quantitative version: how short can the arc be for m-term polynomials? (Q_m, C5)

Definitions. For m ≥ 1, p > 0, δ ∈ (0, 2π), N ≥ 1 let Φ_p(δ, N; m) be Φ_p(δ, N) restricted to f with |spec f| ≤ m. It is
nonincreasing in N; put Φ_p^∞(δ; m) = lim_{N→∞} Φ_p(δ, N; m) and δ_p(m) = inf{δ ∈ (0,2π) : Φ_p^∞(δ; m) ≥ 1/2}. δ_p(m) is
nonincreasing in m. Theorem 1 says δ_p(m) → 0; here are polynomial bounds.

**Lemma 7.1 [proved] (local L² upper bound).** If f(x) = Σ_k c_k e^{iλ_kx} with real λ_k satisfying |λ_k − λ_l| ≥ γ > 0 (k ≠ l), then for
every interval J ⊂ R of length ℓ, ∫_J |f|² ≤ (π²/4)(ℓ + 2π/γ) Σ_k |c_k|².

*Proof.* ψ(x) = (sin(γx/2)/(γx/2))² ∈ L¹(R) has ψ̂(ξ) = ∫ψ(x)e^{−iξx}dx = (2π/γ)(1 − |ξ|/γ)_+, which vanishes for |ξ| ≥ γ. For x_0 ∈ R,
∫_R ψ(x − x_0)|f(x)|²dx = Σ_{k,l} c_k c̄_l e^{i(λ_k−λ_l)x_0} ψ̂(λ_l − λ_k) = (2π/γ)Σ_k|c_k|². Since sin t/t ≥ 2/π for |t| ≤ π/2, ψ ≥ 4/π² on
|x| ≤ π/γ, so an interval I of length 2π/γ centred at x_0 has ∫_I|f|² ≤ (π²/4)(2π/γ)Σ|c_k|². Cover J by ⌈ℓγ/2π⌉ ≤ ℓγ/2π + 1 such
intervals. ∎

**Proposition 6 [proved] (lower bound, 0 < p < 2).** If spec f has at most m elements and gaps > N, then for every arc J

  ∫_J |f|^p ≤ (1/2π)(π/2)^p |J|^{1−p/2} (|J| + 2π/N)^{p/2} m^{(2−p)/2} ∫_T |f|^p.

Hence Φ_p^∞(δ; m) ≤ (π/2)^p δ m^{(2−p)/2}/(2π) and δ_p(m) ≥ π (2/π)^p m^{−(2−p)/2}.

*Proof.* Let σ² = Σ|c_k|². Hölder (exponents 2/p, 2/(2−p)) and Lemma 7.1 (γ = N): ∫_J|f|^p ≤ |J|^{1−p/2}(∫_J|f|²)^{p/2}
≤ |J|^{1−p/2}((π²/4)(|J| + 2π/N))^{p/2} σ^p. On the other hand ‖f‖_∞ ≤ Σ|c_k| ≤ √m σ and |f|² ≤ ‖f‖_∞^{2−p}|f|^p, so
2πσ² = ∫_T|f|² ≤ (√m σ)^{2−p} ∫_T|f|^p, i.e. ∫_T|f|^p ≥ 2π m^{−(2−p)/2} σ^p. Divide. For the last claim let N → ∞ and require ratio ≥ 1/2. ∎

**Theorem 5 [proved, audit pending] (upper bound: polynomially short arcs).** Let p ∈ (0,2) ∪ (2,∞). There is α_p > 0 (explicit
below) such that for every η ∈ (0,1) there is S_0 with Φ_p^∞(80 m^{−α_p}; m) ≥ 1 − η for every m = 3^S, S ≥ S_0. Consequently
δ_p(m) ≤ C_p m^{−α_p} for all m ≥ 1, and, for 0 < p < 2,

  π(2/π)^p m^{−(2−p)/2} ≤ δ_p(m) ≤ C_p m^{−α_p}.

Notation for the proof: x_* = π (p < 2) or 0 (p > 2); M = φ_g(x_*); G(t) = φ_g(x_* + t)/M, a continuous function T → (0,1] with
G(0) = 1 and G(t) < 1 for t ≢ 0 (Corollary 3.3); ‖t‖ = dist(t, 2πZ); κ = 1 − max{G(t) : ‖t‖ ≥ 1/2} ∈ (0,1); ρ' = 1 − κ/4;
α_p = log(1/ρ')/(2 log 3).

**Lemma 7.2 [proved] (G near its maximum).** There are b > 0 and t_0 ∈ (0, π] with G(t) ≥ 1 − b t² for |t| ≤ t_0.

*Proof.* p < 2: for |c| ≤ 1/2, u_c(w) ≥ 3/4, so h_p ∈ C²[−1/2, 1/2] (differentiate under the integral; all c-derivatives of
u_c^{p/2} are bounded there), h_p'(0) = 0 (h_p even), and Taylor gives h_p(c) ≥ h_p(0) − b_0c², b_0 = max_{|c|≤1/2}|h_p''|/2. Since
cos((π + t)/2) = −sin(t/2) and h_p is even, G(t) = h_p(sin(t/2))/M ≥ 1 − (b_0/4M)t² for |t| ≤ π/3. p > 2: the c-derivative of u_c^{p/2},
(p/2)B u_c^{p/2−1}, is bounded on [−1,1] × T (u_c ≤ 9, p/2 − 1 > 0), so h_p ∈ C¹[−1,1] with b_1 = max|h_p'| < ∞; G(t) = h_p(cos(t/2))/h_p(1)
≥ 1 − b_1(1 − cos(t/2))/h_p(1) ≥ 1 − (b_1/8h_p(1))t² for |t| ≤ π. ∎

**Lemma 7.3 [proved] (counting).** Let L ≥ 48 be an integer, A ≥ 20 real, u ∈ (−π, π] with |u| ≥ A/L, and
E = {n ∈ Z ∩ (L, 2L] : ‖nu‖ < 1/2}. Then |E| ≤ L/2 + 1. Consequently (1/L)Σ_{n=L+1}^{2L} G(nu) ≤ 1 − κ(1/2 − 1/L) ≤ ρ'.

*Proof.* Let d_0 = min{d ≥ 1 : ‖du‖ < 1}. If n < n' are in E then ‖(n' − n)u‖ ≤ ‖nu‖ + ‖n'u‖ < 1, so n' − n ≥ d_0.
Case d_0 ≥ 2: E is 2-separated in (L, 2L], so |E| ≤ ⌈L/2⌉ ≤ L/2 + 1. Case d_0 = 1: then |u| = ‖u‖ < 1; by symmetry (n u ↦ −nu) assume
u > 0, so A/L ≤ u < 1. The points nu (L < n ≤ 2L) lie in (Lu, 2Lu]; the set {‖t‖ < 1/2} meets this interval in at most Lu/2π + 2
intervals of length ≤ 1, each containing at most 1/u + 1 points of the progression uZ. Hence
|E| ≤ (Lu/2π + 2)(1/u + 1) = L/2π + Lu/2π + 2/u + 2 ≤ L/π + 2L/A + 2 ≤ 0.419L + 2 ≤ L/2 (L ≥ 48, A ≥ 20).
For the consequence: G ≤ 1 everywhere and G(nu) ≤ 1 − κ for n ∉ E, so (1/L)ΣG(nu) ≤ 1 − κ(L − |E|)/L ≤ 1 − κ(1/2 − 1/L) ≤ 1 − κ/4 (L ≥ 4). ∎

*Proof of Theorem 5.* Let S ≥ 2, L = ⌊ρ'^{−S/2}⌋ (so ρ'^S ≤ L^{−2}), A = 20, and assume S is so large that L ≥ 48.
Construction: for integers L_1, …, L_S ∈ (L, 2L] put P_s(x,y) = 1 + e^{iy} + e^{i(1−L_s)x_*} e^{i(L_sx + 2y)} = g(L_s(x − x_*) + x_*, y),
and P(x, y_1, …, y_S) = Π_s P_s(x, y_s). P has a graph spectrum over y (F = {0,1,2}^S, ξ(η) = Σ_{s:η_s=2} L_s, unimodular coefficients),
3^S terms, and by Fubini and Lemma 3.1, φ_P(x) = Π_s φ_g(L_s(x − x_*) + x_*) = M^S Π(x − x_*), Π(u) := Π_{s=1}^S G(L_su).
By Proposition 3 (and Lemma 2.1, D = 2, X ≤ 2LS), for J = [x_* − A/L, x_* + A/L] (length 2A/L < 2π),
lim_{N→∞} ∫_J|f_N|^p / ∫_T|f_N|^p = ∫_{|u|≤A/L}Π / ∫_T Π, where f_N(x) = P(x, Nx, …, N^S x) has (N/2−1)-separated spectrum.
(i) Peak (deterministic, any choice of L_s ∈ (L, 2L]): if |u| ≤ min(t_0, (bS)^{−1/2})/(2L) then |L_su| ≤ 2L|u| ≤ t_0 and
b(L_su)² ≤ 1/S, so by Lemma 7.2 Π(u) ≥ (1 − 1/S)^S ≥ 1/4. Hence ∫_{|u|≤A/L}Π ≥ (1/4L)min(t_0, (bS)^{−1/2}) ≥ c_0/(L√S),
c_0 = min(t_0, b^{−1/2})/4 (note min(t_0, (bS)^{−1/2})/(2L) ≤ π/(2L) < A/L).
(ii) Tail (random choice): let L_1, …, L_S be i.i.d. uniform on Z ∩ (L, 2L]. For A/L ≤ |u| ≤ π, independence and Lemma 7.3 give
E Π(u) = Π_s E G(L_su) ≤ ρ'^S, so by Tonelli E∫_{A/L≤|u|≤π}Π ≤ 2πρ'^S ≤ 2πL^{−2}. By Markov's inequality some choice has
∫_{A/L≤|u|≤π}Π ≤ 4πL^{−2}.
(iii) For that choice, ∫_{|u|≥A/L}Π / ∫_{|u|≤A/L}Π ≤ 4πL^{−2} · L√S/c_0 = 4π√S/(c_0L) → 0 as S → ∞ (L ≥ ρ'^{−S/2} − 1 grows
exponentially in S). So for S ≥ S_0(p, η) the limit ratio on J is ≥ 1 − η, with |J| = 2A/L = 40/L ≤ 80ρ'^{S/2} = 80·m^{−α_p}
(m = 3^S; L ≥ ρ'^{−S/2}/2 for S large). The general-m statement follows from monotonicity of δ_p(m) in m (for 3^S ≤ m < 3^{S+1},
δ_p(m) ≤ δ_p(3^S) ≤ 80·3^{α_p} m^{−α_p}), with C_p enlarged to cover m < 3^{S_0}. ∎

*Numerical evidence for Theorem 5 [numerical]* (`code_A/random_freq.py` → `random_freq_out.txt`, p = 1, limit profile Π(u) on a grid of
60L points, 5 random draws of L_s ∈ (L, 2L]): mass fraction of ∫_TΠ in |u| ≤ 3/L —
L = 50: S = 40: 0.05, S = 160: 0.95–0.97, S = 640: 1.000; L = 200: S = 160: 0.90–0.91; L = 800: S = 160: 0.73–0.75, S = 640: 1.000
(uniform shares 0.019, 0.0048, 0.0012). The mean of G over T is 0.939 (so the effective per-factor decay off the peak is ≈ 0.94, much
better than the ρ' = 1 − κ/4 ≈ 0.9985 used in the proof); max of G on ‖t‖ ≥ 1/2 is 0.9943.

*Remarks 7.4.* (1) The exponent α_p is far from optimal (κ is tiny: for p = 1, κ ≈ 6·10^{-3}, α_1 ≈ 7·10^{-4}); the proof only
shows polynomial decay. The deterministic product of Theorem 1 gives only δ_p(3^r) = O(r^{−1/2}), i.e. O((log m)^{−1/2}) (Gaussian
concentration of φ_g^r at x_*); random lacunary-free frequencies L_s ∈ (L, 2L] remove the near-coincidences of maxima that a
geometric choice L_s = q^s produces (heuristic, not proved: a geometric choice suffers from secondary peaks near q-adic rationals,
whose total mass is not small unless the number of factors per scale grows like log S).
(2) **Open (smallest concrete question left):** the true order of δ_p(m). Is δ_p(m) = m^{−(2−p)/2 + o(1)} (the Hölder bound), or is
it ≥ m^{−β} for some β < (2−p)/2? Equivalently: how peaky (small ‖f‖_p/‖f‖_2) can an m-term polynomial with huge gaps be off an
arc while staying flat on it?

## 8. Status at the end of the first pass

- **W001-Q4 as posed: answered NEGATIVELY, and the answer is already in the literature** (Bonami–Révész, arXiv:0707.3023, Amer. J. Math.
  131 (2009), Prop. 9 + Remark 15; same construction as Theorem 1). The openness block should be changed from STILL OPEN to SOLVED.
- Re-proved here, self-contained: Theorems 1–2, Proposition 3 [proved, audit pending; known].
- Possibly new refinements [proved, audit pending; novelty unchecked]:
  - Theorem 4: the negative answer persists for spectra {jN + ξ_j}, 0 ≤ ξ_j ≤ r (consecutive gaps in [N − r, N + r]).
  - Proposition 6 + Theorem 5: for m-term polynomials with huge gaps, the shortest arc that can carry half of the L^p mass (p < 2)
    has length between π(2/π)^p m^{−(2−p)/2} and C_p m^{−α_p}, α_p > 0.
- Main remaining gap: the exponent in Q_m (Remark 7.4(2)). Since ∫_J|f|^p ≤ (π/2)^p|J|σ^p (σ² = Σ|c_k|², N → ∞) always, an improved
  *lower* bound for δ_p(m) is equivalent to the missing lemma: **if an m-term f with gaps → ∞ puts half of its L^p mass on one arc, then
  ‖f‖_p^p ≥ c m^{−β} σ^p for some β < (2−p)/2** (i.e. concentrating polynomials cannot be as peaky as Dirichlet kernels, which attain
  m^{−(2−p)/2} up to logarithms but do not concentrate). For a better *upper* bound, the proof of Theorem 5 only needs a bivariate factor
  with K terms and graph spectrum whose marginal profile has mean/max ≤ K^{−γ}; heuristically this gives α ≈ γ/2 (the three-term factor
  has γ = log(1/0.94)/log 3 ≈ 0.06 in mean, but the proof uses the weaker ρ'). No such factor with γ bounded below is known to constructor A.
