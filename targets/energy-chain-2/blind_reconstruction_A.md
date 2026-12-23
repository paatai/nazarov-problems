Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): a uniform bound for the forced energy-preserving chain (N235)

Input: `blind_statements_A.md` (md5 fe5cda389c3726af65790e014479b16b), opened 04:03 PT, 22 December 2026, and the common rules; nothing else on this problem was read. **The file `blind_statements_A_level2.md` was not opened.** First complete version of all proofs: 05:28 PT; final version, after a second reading and with Section 10: 05:34 PT.

## 0. Verdicts

| Claim | Verdict | Remark | Where |
|---|---|---|---|
| Theorem 1 (u_j(t) ≤ C for all j, t; C absolute) | **VALID** | complete own proof; C does not depend on f, on the data, on j or t | Sections 2–8 |
| Corollary 2 (scaling) | **VALID** | change of variables | Section 1 |
| Proposition 3 (ring) | **VALID** | energy and momentum; correct for every N ≥ 1 | Section 1 |

No correction of the statements is needed. The facts of the first pass used here: u_j ≥ 0, u_0 ≤ 3/√2, boundedness on finite time intervals (existence and uniqueness are not used in the proof of Theorem 1).

## 1. Corollary 2 and Proposition 3

**Corollary 2** (given Theorem 1). Put v_j(t) = u_j(t/M)/M and g(t) = f(t/M)/M². Then g takes values in [0,1], 0 ≤ v_j(0) ≤ 1, v is bounded on finite time intervals, and for almost every t
  v_j'(t) = u_j'(t/M)/M² = v_{j−1}² − v_jv_{j+1} (j ≥ 1), v_0'(t) = g(t) − v_0v_1.
So v is the solution of Theorem 1 with the force g, v ≤ C, and u_j(t) = Mv_j(Mt) ≤ CM. ∎

**Proposition 3.** Indices are modulo N ≥ 2 and u_k ≥ 0. Let E = Σ_ku_k² and S = Σ_ku_k. Then
  E' = 2Σ_k(u_ku_{k−1}² − u_k²u_{k+1}) = 0 (shift the index in the first sum), S' = Σ_k(u_k² − u_ku_{k+1}) = ½Σ_k(u_k − u_{k+1})² ≥ 0.
So u is bounded by E^{1/2}, hence u' is bounded and the function D = Σ_k(u_k−u_{k+1})² is Lipschitz on [0,∞). As S ≤ (NE)^{1/2}, ∫_0^∞D dt ≤ 2(NE)^{1/2} < ∞. A nonnegative Lipschitz function with a finite integral tends to 0, so u_k − u_{k+1} → 0 for every k, and all differences u_k − u_i → 0. Together with Σ_ku_k² = E this gives Nu_k² → E, i.e. u_k → (E/N)^{1/2} = c, because u_k ≥ 0.
If the solution is recurrent, i.e. u(t_n) → u(0) for some t_n → ∞ (this includes periodic and quasi-periodic solutions), then u(0) = (c,…,c), which is a stationary point; so u is constant. ∎

## 2. Theorem 1: set-up and idea

**Conventions.** C, C_0, C_1, … are absolute constants; C may change from line to line. All *levels* c, c_1, c′ below lie in [4,40], so powers of levels are absorbed in C. Fix T_0 > 0 and put
  A := sup{u_j(t): j ≥ 0, 0 ≤ t ≤ T_0} < ∞.
We show A ≤ C; as T_0 is arbitrary, this is Theorem 1. We may assume A ≥ 40. All times below are in [0,T_0]. Put u_{−1} := f^{1/2} ∈ [0,1], so that u_j′ = u_{j−1}²−u_ju_{j+1} for all j ≥ 0. We use 0 ≤ u_j ≤ A and u_0 ≤ 3/√2 < 3; hence fu_0−c³ ≤ −c³/2 for every level.

**The potentials.** H_j(t) := ∫_0^tu_{j−1}²u_jds−½Σ_{i<j}u_i(0)², j ≥ 0. As (½u_j²)′ = u_{j−1}²u_j−u_j²u_{j+1},
  (2.1) H_j′ = u_{j−1}²u_j ≥ 0, H_j−H_{j+1} = ½u_j² ∈ [0,½A²].
For a level c let h_j = h_j^c := H_j+½c²j−c³t. Then
  (2.2) h_j′ = u_{j−1}²u_j−c³ ≥ −c³, h_j−h_{j+1} = ½(u_j²−c²) ≥ −½c².
(For the constant solution u ≡ c the functions h_j are constant.) Let
  X(c) := sup{h_j^c(t)−h_k^c(t): 0 ≤ j ≤ k, 0 ≤ t ≤ T_0} = sup Σ_{i=j}^{k−1}½(u_i(t)²−c²) ≥ 0,
the largest excess of energy over the level c in a block. X is nonincreasing in c, and X(c) ≤ A³T_0 < ∞, because Σ_{i=j}^{k−1}½u_i(t)² ≤ ½(k−j)+∫_0^tu_{j−1}²u_j. By definition
  (2.3) Σ_{i=j}^{j+N−1}u_i(t)² ≤ c²N+2X(c).

**Idea.** A large value u_j = M makes h_j−h_{j+1} ≥ ½M²−½c². Lemma 1 bounds h from below along rays of speed 3c. For the upper bound we use Σ_je^{κh_j}η(u_j), where η is close to ½(u−c)²; for κ ~ 1/A² this is a Lyapunov functional (Lemma 2), which gives a bound CA² for the excess and, more important, the bound CA² for the weighted *dissipation* ∫Σ_j(u_j−u_{j+1})²dt. This is not yet enough, since M² ~ A². In Lemma 3 the exponent is κ ~ 1/ℓ² with ℓ ≪ A, which would give the bound Cℓ² for the excess; the price are bad terms at the bonds with u_j < ℓ < u_{j+1} or with ℓ < u_j ≪ u_{j+1}. *Summed over the dyadic scales ℓ the bad terms are bounded by the dissipation.* So for one of I scales they contribute at most CA²/I, and A² ≤ CA²/I+C_I follows.

## 3. The lower comparison

**Lemma 1.** There are absolute w_0, C with the following property. Let λ ∈ [4,40], w ≥ w_0, d ≥ 0, 0 ≤ s < t ≤ T_0, and let n, k ≥ 0 be integers with k−n+2d = 3λ(t−s). Then
  H_k(t) ≥ H_n(s)−½λ³(1+C/w)(t−s)−3λA−wA²e^{−d/w}.

*Proof.* Put ũ_m = u_m for m ≥ 0, ũ_m = 0 for m < 0 and H_m = H_0 for m < 0. Then for all m ∈ ℤ
  H_m−H_{m+1} = ½ũ_m², H_m′ ≥ ũ_{m−1}²ũ_m, ũ_m′ ≥ ũ_{m−1}²−ũ_mũ_{m+1}
(for m = 0 because f ≥ 0). Let P(x) = (2w)^{−1}e^{−|x|/w}, ξ(τ) = n−d+3λ(τ−s), p_m(τ) = ∫_m^{m+1}P(x−ξ(τ))dx, q_m = P(m+1−ξ(τ)). So Σ_mp_m = 1, p_m′ = −3λ(q_m−q_{m−1}), the quotients p_{m±1}/p_m, q_m/p_m, q_{m−1}/q_m are in [e^{−1/w},e^{1/w}], and |p_m′| ≤ (Cλ/w)p_m. Let
  L(τ) = Σ_mp_m(H_m+3λũ_m)
(everything converges absolutely and locally uniformly, since H_m grows at most linearly in m). By summation by parts Σp_m′H_m = −3λΣq_m(H_m−H_{m+1}) = −(3λ/2)Σq_mũ_m². With a = ũ_{m−1}, b = ũ_m we get
  L′ ≥ Σ_mp_m{a²b−(3λ/2)b²+3λa²−3λab−(C/w)(λa²+λb²+λ²b)}.
The main part is Q(a,b)−½λ³+½λ²(a−b)+(9λ/4)(a²−b²), where
  Q(a,b) = a²b+½λ³+(3λ/4)(a²+b²)−3λab−½λ²(a−b).
For φ ≥ 0, Σp_m(φ(ũ_{m−1})−φ(ũ_m)) = Σ(p_{m+1}−p_m)φ(ũ_m) ≥ −(C/w)Σp_mφ(ũ_m); apply this to φ(u) = u, u². So
  L′ ≥ −½λ³+Σ_mp_m{Q(a,b)−(C/w)(λa²+λb²+λ³)}.
*Claim: Q ≥ 0 and Q ≥ (λ/4)(a²+b²)−Cλ³ for a, b ≥ 0.* By homogeneity let λ = 1. Then Q = ¾b²+β(a)b+(½+¾a²−½a), β(a) = a²−3a+½; the last bracket is positive. If β(a) ≥ 0, Q ≥ 0. If β(a) < 0, then 0 < a < 3 and Q ≥ ½+¾a²−½a−β(a)²/3 = −⅓(a−1)²(a²−4a−5/4) ≥ 0, since a²−4a−5/4 < 0 on [0,4]. For the second claim, β ≥ −7/4 gives Q−¼(a²+b²) ≥ ½b²−(7/4)b+½a²−½a+½ ≥ −C.
Consequently, for w ≥ w_0, Q−(C/w)(λa²+λb²+λ³) ≥ ½Q−(C/w)λ³ ≥ −(C/w)λ³, and L′ ≥ −½λ³(1+C/w).

*End points.* ξ(s) = n−d. For m ≤ n, H_m(s) ≥ H_n(s); for m > n, H_m(s) ≥ H_n(s)−½A²(m−n), and Σ_{m>n}p_m(m−n) ≤ ∫_0^∞y(2w)^{−1}e^{−(y+d)/w}dy = ½we^{−d/w}. So L(s) ≥ H_n(s)−¼wA²e^{−d/w}. ξ(t) = k+d. For m ≥ k, H_m(t) ≤ H_k(t); for m < k, H_m(t) ≤ H_k(t)+½A²(k−m), and Σ_{m<k}p_m(k−m) ≤ ∫_0^∞(y+1)(2w)^{−1}e^{−(y+d)/w}dy ≤ we^{−d/w}. So L(t) ≤ H_k(t)+3λA+½wA²e^{−d/w}. ∎

## 4. The functionals

Fix a level c and κ > 0, a constant h*, and let g_j = e^{κ(h_j−h*)}, ρ(u) = e^{−κ(u²−c²)/2}. By (2.2) g_{j+1} = ρ(u_j)g_j and g_j′ = κ(u_{j−1}²u_j−c³)g_j. Let m be a C¹ function and q a continuous function on [0,∞), η(u) = (1−ρ(u))/κ−cm(u)+c², and for an integer k ≥ 1
  J = Σ_{0≤j<k}g_jη(u_j).
**Formula (4.1).** For fixed k and almost all t: J′ = −cΣ_{j=0}^{k−2}g_jΠ(u_j,u_{j+1})+𝓛+𝓡, where
  Π(a,b) = ρ(a)[κ(a²b−c³)(m(b)−c)+m′(b)a²+q(b)]−m′(a)ab−q(a),
  𝓛 = g_0[(fu_0−c³)(1−cκ(m(u_0)−c))−cm′(u_0)f−cq(u_0)],
  𝓡 = −g_k(a²b−c³)+cg_{k−1}[m′(a)ab+q(a)] with a = u_{k−1}, b = u_k.
*Proof.* Σ_{j<k}g_j(1−ρ(u_j))/κ = (g_0−g_k)/κ, with the derivative g_0(fu_0−c³)−g_k(u_{k−1}²u_k−c³). The derivative of −Σ_{j<k}g_j(cm(u_j)−c²) is −c times
  Σ_{j=0}^{k−1}g_j[κ(u_{j−1}²u_j−c³)(m(u_j)−c)+m′(u_j)u_{j−1}²]−Σ_{j=0}^{k−1}g_jm′(u_j)u_ju_{j+1}.
In the first sum separate j = 0 and replace j by j+1 in the rest; add 0 = Σ_{j=0}^{k−2}(g_{j+1}q(u_{j+1})−g_jq(u_j))−g_{k−1}q(u_{k−1})+g_0q(u_0). ∎

We always take for u ≤ ℓ (ℓ = ∞ is allowed) m(u) = u and
  (4.2) q(u) = −c²+(ρ(u)^{−1}−1)/κ−κK(u), K(u) = ½(u⁴−c⁴)−⅓c(u³−c³)−c³(u−c).
With v = u−c, K = v²(2c²+(5/3)cv+½v²), so |K| ≤ 5v²(u+c)².

**Lemma 2.** Let ε_0 = 1/100, B ≥ c, κB² ≤ ε_0, m(u) = u and (4.2) on [0,B]. Then for a, b, u ∈ [0,B]
  Π(a,b) ≥ (3/8)(a−b)²+κ(a−c)⁴/8, ¼(u−c)² ≤ η(u) ≤ ½(u−c)², −2c² ≤ q(u) ≤ C(u²+1).
*Proof.* Let x = κ(u²−c²)/2, |x| ≤ ε_0/2. From x−x² ≤ 1−e^{−x} ≤ x and x/κ−cu+c² = ½v² we get ½v²−x²/κ ≤ η ≤ ½v², and x²/κ = κv²(u+c)²/4 ≤ ε_0v². The bounds for q follow from e^x−1 ≥ x, e^x−1 ≤ 2|x| and |K| ≤ 5v²(u+c)² (for u ≤ c: x/κ ≥ −½c², K ≤ 5·c²·4c², κc² ≤ ε_0; for u ≥ c: K ≤ 20u⁴).
q′(u) = u/ρ(u)−κ(2u³−cu²−c³), so ∂_bΠ(a,b) = ρ(a)[κa²(b−c)+κ(a²b−c³)+q′(b)]−a vanishes for b = a. Moreover ∂_b²Π = ρ(a)[2κa²+q″(b)], q″(b) = (1+κb²)/ρ(b)−κ(6b²−2cb) ≥ 1−7ε_0, so ∂_b²Π ≥ ¾ and Π(a,b) ≥ Π(a,a)+(3/8)(a−b)². It remains to show D(u) := Π(u,u) ≥ κv⁴/8, v = u−c. We have
  D = κρ(u³−c³)v−(1−ρ)(u²+q(u)), u²+q = 2x/κ+(e^x−1)/κ−κK, (1−e^{−x})(e^x−1) = 4sinh²(x/2),
  D = κe^{−x}(u³−c³)v−(2/κ)x(1−e^{−x})−(4/κ)sinh²(x/2)+κ(1−e^{−x})K.
Expand in x: x(1−e^{−x}) = x²−½x³+O(x⁴), 4sinh²(x/2) = x²+O(x⁴), with O(x⁴) ≤ x⁴. So D = D_1+D_2+D_3 with
  D_1 = κ(u³−c³)v−3x²/κ = κv²[u²+uc+c²−¾(u+c)²] = κv⁴/4,
  D_2 = κx[x²/κ²−(u³−c³)v+K] = −κxv³(c/3+v/4) = −κ²v⁴(u+c)(3u+c)/24,
  |D_3| ≤ 3x⁴/κ+κx²(|(u³−c³)v|+|K|) ≤ 2κ³v⁴(u+c)⁴.
(For D_2: x²/κ² = c²v²+cv³+v⁴/4, (u³−c³)v = 3c²v²+3cv³+v⁴, K = 2c²v²+(5/3)cv³+½v⁴.) As κ(u+c)² ≤ 4ε_0, |D_2|+|D_3| ≤ (ε_0/3+32ε_0²)κv⁴ ≤ κv⁴/8. ∎

**Corollary (4.3).** *Let κ = ε_0/A², m(u) = u, (4.2) on [0,A]. For fixed k ≥ 1*
  J′ ≤ −¼cΣ_{j=0}^{k−2}g_j(u_j−u_{j+1})²+2c³g_0+Cg_k(u_{k−1}²+u_k²+1).
Indeed 𝓛 ≤ −cq(u_0)g_0 ≤ 2c³g_0 (as fu_0−c³ < 0, u_0 < c), and 𝓡 ≤ c³g_k+cg_{k−1}(ab+q(a)) with g_{k−1} ≤ 2g_k.

## 5. The truncated functional

Let δ_0 = 1/100, ℓ_0 = 1000 (so c ≤ ℓ/25 for all levels and all ℓ ≥ ℓ_0). For ℓ ≥ ℓ_0 let κ = δ_0/ℓ², and for u ≤ ℓ let m(u) = u and q as in (4.2). For u ≥ ℓ let
  (5.1) m(u) = M_0−M_1ρ(u), M_0 = ℓ+1/(κℓ), M_1 = 1/(κℓρ(ℓ)); q(u) = q(ℓ)ρ(u)/ρ(ℓ).
Then m(ℓ) = ℓ, m′(u) = κM_1uρ(u) = (u/ℓ)ρ(u)/ρ(ℓ), so m is C¹, and q is continuous. Denote the functions η, Π by η_ℓ, Π_ℓ, and let β_ℓ(a,b) = max(0,−Π_ℓ(a,b)).

**Lemma 3.** (i) 0 ≤ η_ℓ ≤ 2/κ, and η_ℓ(u) ≥ ℓ²/64 for u ≥ ℓ/2.
(ii) β_ℓ(a,b) = 0 if b ≤ ℓ. If β_ℓ(u_j,u_{j+1}) > 0 and 0 ≤ j ≤ k−2, then g_j ≤ 128ℓ^{−2}J.
(iii) Σ_ℓβ_ℓ(a,b) ≤ C(a−b)² for all a, b ≥ 0, where ℓ runs over ℓ_02^i, i = 0, 1, 2, ….
(iv) For fixed k ≥ 1: J′ ≤ cΣ_{j=0}^{k−2}g_jβ_ℓ(u_j,u_{j+1})+2c³g_0+CA³g_k, if ℓ ≤ A.

*Proof.* We use: κc² ≤ δ_0/625; e^y−1 ≤ y(1+y) for 0 ≤ y ≤ 1, hence 1/ρ(ℓ)−1 ≤ ½δ_0(1+δ_0); ρ(a) ≤ 1.01 for all a, ρ(a) ≤ 1 for a ≥ c; K(ℓ) ≥ 0 and
  (5.2) 0 ≤ q(ℓ), q(ℓ)/ρ(ℓ) ≤ ½ℓ²(1+2δ_0) ≤ 0.52ℓ².

(i) Lemma 2 with B = ℓ gives η_ℓ(u) ≥ ¼(u−c)² for u ≤ ℓ; this is ≥ ℓ²/64 for ½ℓ ≤ u ≤ ℓ. For u ≥ ℓ, η_ℓ′(u) = uρ(u)(1−c/(ℓρ(ℓ))) ≥ 0. Finally η_ℓ ≤ 1/κ+c² ≤ 2/κ.

*Case 1: a, b ≤ ℓ.* Lemma 2 with B = ℓ: Π_ℓ(a,b) ≥ (3/8)(a−b)²+κ(a−c)⁴/8 ≥ 0.

*Case 2: b ≤ ℓ ≤ a.* Π_ℓ(a,b) = ρ(a)E with E = a²F(b)−κc³(b−c)+q(b)−q(ℓ)/ρ(ℓ), F(b) = κb(b−c)+1−b/(ℓρ(ℓ)). F is convex, F′(ℓ) = 2κℓ−κc−1/(ℓρ(ℓ)) ≤ (2δ_0−1)/ℓ < 0, so F ≥ F(ℓ) = κℓ(ℓ−c)+1−1/ρ(ℓ) ≥ 0.96δ_0−½δ_0(1+δ_0) > 0 on [0,ℓ]. So E increases with a, and for a = ℓ it is Π_ℓ(ℓ,b)/ρ(ℓ) ≥ 0 by Case 1. Hence Π_ℓ(a,b) ≥ 0.

*Case 3: a, b ≥ ℓ.* Inserting (5.1) we get Π_ℓ(a,b) = ρ(a)E_3,
  E_3 = κa²bν−κc³(m(b)−c)−(q(ℓ)/ρ(ℓ))(1−ρ(b)), ν = M_0−M_1−c = ℓ−c−(1/ρ(ℓ)−1)/(κℓ) ≥ 0.45ℓ.
Note 1−ρ(b) ≤ min(1,½κb²), m(b) ≤ M_0 = ℓ+1/(κℓ), and m′(u) ≤ u/ℓ, so m(b) ≤ b²/ℓ. If b ≤ 1.4a, then (as a ≥ ℓ) the last term is ≤ 0.26κℓ²b² ≤ 0.37κℓa²b, and κc³m(b) ≤ 1.4κc³a²b/ℓ² ≤ 10^{−3}κℓa²b; so E_3 ≥ 0. If b > 1.4a, then −E_3 ≤ κc³M_0+0.52ℓ² ≤ ℓ², so β_ℓ(a,b) ≤ ℓ².

*Case 4: a ≤ ℓ ≤ b.* Here Π_ℓ(a,b) = ρ(a)[κ(a²b−c³)(M_0−c)+κc³M_1ρ(b)+q(ℓ)ρ(b)/ρ(ℓ)]−ab−q(a), so
  Π_ℓ(a,b)−Π_ℓ(a,ℓ) = (b−ℓ)[ρ(a)κa²(M_0−c)−a]−ρ(a)[κc³M_1+q(ℓ)/ρ(ℓ)](ρ(ℓ)−ρ(b)).
As κ(M_0−c) ≥ 1/ℓ, κc³M_1 ≤ 0.01ℓ², and 1−ρ(a) ≤ ½κa²,
  (5.3) β_ℓ(a,b) ≤ max{0,−κ(a−c)⁴/8+(b−ℓ)[a(ℓ−a)/ℓ+κa⁴/(2ℓ)]+0.6ℓ²min(1,½κ(b²−ℓ²))}.
This vanishes for b = ℓ. If b ≥ 1.4a, (5.3) gives β_ℓ(a,b) ≤ 2ab+ℓ². If b < 1.4a, then a, b, ℓ are comparable, (b−ℓ)a(ℓ−a)/ℓ ≤ (b−a)², the other two positive terms are together ≤ ½δ_0ℓ(b−ℓ)+0.3δ_0(b−ℓ)·2.4ℓ ≤ 2δ_0ℓ(b−ℓ), and κ(a−c)⁴/8 ≥ κ(0.67ℓ)⁴/8 ≥ 0.025δ_0ℓ²; since 2ℓy ≤ 0.025ℓ²+40y², we get β_ℓ(a,b) ≤ 2(b−a)².

(ii) The first claim is Cases 1, 2. If β_ℓ(u_j,u_{j+1}) > 0, then u_{j+1} > ℓ. If u_j ≥ ℓ, J ≥ g_jη_ℓ(u_j) ≥ g_jℓ²/64. If u_j < ℓ, J ≥ g_{j+1}η_ℓ(u_{j+1}) ≥ ρ(u_j)g_jℓ²/64 ≥ g_jℓ²/128.

(iii) Only scales ℓ < b contribute. *Scales ℓ ≤ a* (Case 3): they contribute only if b > 1.4a, and then at most Σ_{ℓ≤a}ℓ² ≤ (4/3)a² ≤ C(b−a)². *Scales a < ℓ < b* (Case 4): if b < 1.4a there is at most one, with β_ℓ ≤ 2(b−a)². If b ≥ 1.4a, their number is ≤ 1+log_2(b/a) (for a > 0), so the sum is ≤ 2ab(1+log_2(b/a))+(4/3)b² ≤ Cb² ≤ C(b−a)²; for a = 0 the first term is absent.

(iv) (4.1), with 𝓛 ≤ 2c³g_0 as in (4.3) (u_0 < 3 < ℓ). For 𝓡 let a = u_{k−1}, b = u_k. If a ≤ ℓ, then g_{k−1} ≤ 2g_k and 𝓡 ≤ c³g_k+2cg_k(ab+q(a)) ≤ CA²g_k. If a > ℓ, then g_{k−1}m′(a) = (a/ℓ)g_k/ρ(ℓ), g_{k−1}q(a) = q(ℓ)g_k/ρ(ℓ), so 𝓡 ≤ C(1+a²b/ℓ+ℓ²)g_k ≤ CA³g_k. ∎

## 6. The right boundary

**Lemma 4.** Let c ∈ [4,40] be a level, h = h^c, t_1 ∈ (0,T_0], k* ≥ 1, R ≥ 1 integers, h* = h_{k*}(t_1), d ≥ 1, w ≥ w_0. For r = 0,…,R−1 and t ≤ t_1 let
  k_r(t) = k*+r−⌊max(0,3c(t_1−t)−2d)⌋.
This is a nondecreasing, left-continuous step function of t with jumps +1, k_r(t_1) = k*+r. Let 0 ≤ t ≤ t_1, τ = t_1−t, k_r(t) ≥ 0. Then
  (6.1) h_{k_r(t)}(t) ≤ h*+½c²R+C(τ/w+A+d+wA²e^{−d/w}).
If c_1 ∈ [4,c) is a level, σ = c−c_1 and w ≥ C_1/σ², then also
  (6.2) h_{k_r(t)}(t) ≤ h*+½c²R+X(c_1)−3σ²τ+C(A+d+wA²e^{−d/w}).
*Proof.* Let K = k*+r, n = k_r(t). By (2.2) h_K(t_1) ≤ h*+½c²R. If 3cτ ≤ 2d, then n = K and h_K(t) ≤ h_K(t_1)+c³τ ≤ h_K(t_1)+Cd. This is (6.1), and also (6.2), because σ²τ ≤ Cd. Let 3cτ > 2d. Then K−n+2d′ = 3cτ with d ≤ d′ ≤ d+½, and Lemma 1 (λ = c, d′ for d) gives
  h_n(t)−h_K(t_1) = H_n(t)−H_K(t_1)−½c²(K−n)+c³τ ≤ ½c³(1+C/w)τ+3cA+wA²e^{−d/w}−½c²(3cτ−2d′)+c³τ,
which is (6.1). For (6.2) we may assume 3c_1τ > 2d (otherwise τ ≤ d, and (6.1) suffices). Let n′ = K−⌊3c_1τ−2d⌋ ≥ n. By Lemma 1 with λ = c_1, and by (2.3), H_K(t_1) ≥ H_{n′}(t)−½c_1³(1+C/w)τ−CA−wA²e^{−d/w} and H_{n′}(t) ≥ H_n(t)−½c_1²(n′−n)−X(c_1). As n′−n ≤ 3στ+1 and K−n ≥ 3cτ−2d−1,
  h_n(t)−h_K(t_1) ≤ τ[(3/2)c_1²σ+½c_1³−½c³]+X(c_1)+Cτ/w+C(A+d)+wA²e^{−d/w}.
The bracket is −½(c−c_1)²(c+2c_1) ≤ −6σ², and Cτ/w ≤ 3σ²τ if C_1 is large. ∎

*How it is used.* Let J_r(t) = Σ_{0≤j<k_r(t)}g_jη(u_j) (J_r = 0 if k_r(t) ≤ 0). Between the jumps (4.3) or Lemma 3(iv) holds with k = k_r(t). At a jump at the time t the term g_kη(u_k), k = k_r(t), is added. So all boundary terms at the right end have the weights g_k with k = k_r(t), which are controlled by (6.1), (6.2). *The left end:* let s be the initial time and s_r ≥ s the first time after which k_r ≥ 1. If s_r > s, or if k_r(s) = 0, then k_r(s_r) = 0 and g_0(s_r) is a weight at the right end. As h_0′ ≤ −½c³,
  (6.3) ∫2c³g_0dt over the times ≥ s_r is ≤ (4/κ)g_0(s_r).

## 7. The macroscopic bound

**Proposition 5.** X(20) ≤ C_4A² with an absolute constant C_4 ≥ 1.

**One step.** *Let 4 ≤ c_1 < c = c_1(1+δ) ≤ 20, 0 < δ ≤ 1, Φ = max(1,X(c_1)/A²). Then X(c) ≤ C_0δ^{−3}Φ^{3/4}A².*

*Proof.* Let κ = ε_0/A², c′ = ½(c_1+c), σ = c′−c_1 = c−c′ = ½c_1δ, so 2δ ≤ σ ≤ 8. Let t_1 ∈ (0,T_0], j_0 < k*, D = h^c_{j_0}(t_1)−h^c_{k*}(t_1). We have to bound D. If D ≤ 2/κ = 200A², there is nothing to prove; let D > 2/κ. We use Lemma 2 and Lemma 4 for the level c′ (so h = h^{c′}, h* = h_{k*}(t_1), g_j = e^{κ(h_j−h*)}, and X(c_1) with σ in (6.2)), and
  w = C_2δ^{−2}Φ^{1/2}, d = w log(wA²), R = ⌈A²⌉, τ_1 = ΦA²/σ².
Here C_2 is so large that w ≥ w_0 and w ≥ C_1/σ². So wA²e^{−d/w} = 1 and, since log A ≤ A and log(δ^{−2}Φ) ≤ Cδ^{−1}Φ^{1/4}, d ≤ Cδ^{−3}Φ^{3/4}A. For τ ≤ τ_1, τ/w ≤ Φ^{1/2}A². So with E := C_3δ^{−3}Φ^{3/4}A², (6.1) for τ ≤ τ_1 and (6.2) for τ ≥ τ_1 give for all r and all t with k_r(t) ≥ 0
  (7.1) h_{k_r(t)}(t)−h* ≤ E−2σ²max(0,τ−τ_1); and for τ = 2τ_1 it is ≤ E−5ΦA².

*Initial values.* Let s = max(0,t_1−2τ_1), k = k_r(s) ≥ 1. If s > 0, then for j < k, by the definition of X(c_1),
  h_j(s)−h_k(s) ≤ X(c_1)−½(c′²−c_1²)(k−j) ≤ ΦA²−4σ(k−j), so h_j(s)−h* ≤ E−4σ(k−j).
If s = 0, then h_j(0)−h_k(0) ≤ −½(c′²−1)(k−j) ≤ −7(k−j) and h_j(0)−h* ≤ E−7(k−j). In both cases g_j(s) ≤ e^{κE−7κδ(k−j)}, because 4σ ≥ 8δ and δ ≤ 1; as η(u) ≤ u²+c′² and Σ_{N≥1}θ^Nu_{k−N}² ≤ c_1²Σθ^N+2X(c_1) for 0 < θ < 1 (summation by parts and (2.3)),
  J_r(s) ≤ Ce^{κE}(1/(κδ)+ΦA²) ≤ Cδ^{−1}ΦA²e^{κE}.
*Left end.* g_0(s_r) ≤ e^{κE} in all cases (the last estimate with j = 0, or (7.1)); so (6.3) is ≤ (4/κ)e^{κE}.
*Right end.* For fixed t the numbers k_r(t), 0 ≤ r < R, are consecutive integers. By (2.3) the average over r of (u_{k_r−1}²+u_{k_r}²+1)1_{k_r≥1} is ≤ C(1+X(c_1)/R) ≤ CΦ, and the same holds for η(u_{k_r}). The jump times are the same for all r, and their number in an interval of length T is ≤ 3c′T+1. So by (7.1) the average over r of the total contribution of the right end, ∫Cg_{k_r}(u_{k_r−1}²+u_{k_r}²+1)dt+Σ_{jumps}g_{k_r}η(u_{k_r}), is at most
  CΦe^{κE}(1+τ_1+1/(2κσ²)) ≤ Cδ^{−2}Φ²A²e^{κE}.
Therefore by (4.3), whose first term is ≤ 0, there is an r with J_r(t_1) ≤ Cδ^{−2}Φ²A²e^{κE}.

*Lower bound for J_r(t_1).* Let i_1 ≥ j_0 be the smallest index with h^c_{i_1+1}(t_1) < h^c_{j_0}(t_1)−1/κ; i_1 < k* because D > 2/κ. Let S = {j_0,…,i_1}, N = #S. For i ∈ S, as c′ < c,
  h_i(t_1)−h* ≥ h^c_i(t_1)−h^c_{k*}(t_1) ≥ D−1/κ.
Moreover Σ_{i∈S}u_i² ≥ c²N+2/κ. By the triangle inequality in ℓ²(S)
  (Σ_S(u_i−c′)²)^{1/2} ≥ (c²N+2/κ)^{1/2}−c′N^{1/2}.
If N ≥ 1/κ, this is ≥ (c−c′)N^{1/2} ≥ 2δκ^{−1/2}. If N < 1/κ, it is ≥ (c²N+2/κ)^{1/2}−(c²N)^{1/2} ≥ (2/κ)/(2((c²+2)/κ)^{1/2}) ≥ κ^{−1/2}/21. So, with η ≥ ¼(u−c′)²,
  J_r(t_1) ≥ Σ_Sg_iη(u_i) ≥ C^{−1}δ²κ^{−1}e^{κD−1}.
Comparison gives κD ≤ κE+log(Cδ^{−4}Φ²), i.e. D ≤ E+(A²/ε_0)log(Cδ^{−4}Φ²) ≤ C_0δ^{−3}Φ^{3/4}A². ∎

*Proof of Proposition 5.* Let Φ(c) = max(1,X(c)/A²); Φ(4) < ∞ by Section 2. Choose an integer M with Φ(4)^{(3/4)^M} ≤ 2, and let c_0 = 4, c_i = c_{i−1}(1+δ_i), δ_i = 2^{−(M−i)}, i = 1,…,M. Then c_M ≤ 4∏_{m≥0}(1+2^{−m}) < 4·4.8 < 20. The one-step inequality gives
  log Φ(c_M) ≤ (3/4)^Mlog Φ(4)+Σ_{i=1}^M(3/4)^{M−i}[log C_0+3(M−i)log 2] ≤ C.
(The number M depends on the solution, the bound does not.) As X is nonincreasing, X(20) ≤ X(c_M) ≤ CA². ∎

## 8. End of the proof of Theorem 1

Fix the levels c = 24 and c_1 = 20, so σ = 4, X(c_1) ≤ C_4A². Choose (j*,t_1) with u_{j*}(t_1) ≥ A/2; as A/2 ≥ 20 > 1, t_1 > 0. Let k* = j*+1, h = h^{24}, h* = h_{k*}(t_1). By (2.2)
  (8.1) h_{j*}(t_1)−h* = ½(u_{j*}(t_1)²−c²) ≥ A²/8−288.
Let B = A²/100, R = ⌈10^{−5}A²⌉, w = w_1, d = w_1log(w_1A²), with an absolute constant w_1 to be fixed now. By (6.2), for τ ≥ C_4A²/24, h_{k_r(t)}(t)−h* ≤ 288R+C(A+d+1)−24τ. For τ ≤ C_4A²/24, (6.1) gives the bound 288R+C(C_4A²/w_1+A+d+1). Choose w_1 (≥ w_0, C_1/16) so large that CC_4/w_1 ≤ 10^{−3}. Then for A ≥ A_1 (absolute)
  (8.2) h_{k_r(t)}(t)−h* ≤ B for all r < R and all t ≤ t_1 with k_r(t) ≥ 0.
Let s = max(0,t_1−C_4A²/12), and k = k_r(s) ≥ 1. If s > 0, (6.2) with τ = C_4A²/12 gives h_k(s)−h* ≤ −2C_4A², and h_j(s)−h_k(s) ≤ C_4A²−88(k−j) as in Section 7 (½(24²−20²) = 88). If s = 0, h_j(0)−h_k(0) ≤ −88(k−j). In both cases
  (8.3) h_j(s)−h* ≤ B−88(k_r(s)−j) for 0 ≤ j < k_r(s).
Also h_0(s_r)−h* ≤ B at the time s_r of (6.3). The window [s,t_1] has length ≤ C_4A².

**Step 1 (the dissipation).** Let κ_2 = ε_0/A², G_j = e^{κ_2(h_j−h*)}, and J_r the functional of Lemma 2. As κ_2B ≤ 1, we get exactly as in Section 7 (now with Φ, δ replaced by absolute constants): J_r(s) ≤ C(1/κ_2+X(20)) ≤ CA², the left end contributes ≤ CA², and the average over r < R of the contribution of the right end is ≤ C(1+X(20)/R)(1+C_4A²) ≤ CA². *Fix r such that the last quantity is ≤ CA²*, and write k(t) = k_r(t). As J_r(t_1) ≥ 0, (4.3) gives
  (8.4) ∫_s^{t_1}Σ_{0≤j≤k(t)−2}G_j(u_j−u_{j+1})²dt ≤ C_5A².

**Step 2 (the choice of a scale).** Let I be an integer, ℓ_i = 2^iℓ_0, 1 ≤ i ≤ I. By Lemma 3(iii) and (8.4) there is an i ≤ I such that for ℓ = ℓ_i
  (8.5) ∫_s^{t_1}Σ_{0≤j≤k(t)−2}G_jβ_ℓ(u_j,u_{j+1})dt ≤ C_6A²/I.

**Step 3 (the sharp functional).** Let κ = δ_0/ℓ² with this ℓ, g_j = e^{κ(h_j−h*)}, J = Σ_{0≤j<k(t)}g_jη_ℓ(u_j), F = e^{2κB}, Λ(t) = κ^{−1}log(κJ(t)+F). Assume A ≥ A_2(I), so that A/2 ≥ ℓ_I and κ ≥ κ_2.
*Initial value.* By (8.3) and η_ℓ ≤ 2/κ, κJ(s) ≤ 2e^{κB}Σ_{N≥1}e^{−88κN} ≤ CA²e^{κB} ≤ F for A ≥ A_2(I), because κB ≥ δ_0A²/(100ℓ_I²). So Λ(s) ≤ 2B+1/κ.
*Boundary terms.* By Lemma 3(iv), (6.3), (8.2) and η_ℓ ≤ 2/κ their total amount is at most e^{κB}[4/κ+CA³·A²+CA²/κ] ≤ CA⁵e^{κB}, and κCA⁵e^{κB} ≤ F for A ≥ A_2(I). So they increase Λ by at most 1/κ.
*Bad terms.* They increase Λ at the rate ≤ cΣ_jg_jβ_ℓ(u_j,u_{j+1})/(κJ+F). If β_ℓ(u_j,u_{j+1}) > 0, then g_j ≤ 128ℓ^{−2}J = (128/δ_0)κJ by Lemma 3(ii), and F ≥ 1; so
  g_j/(κJ+F) ≤ (128/δ_0)min(1,g_j) ≤ (128/δ_0)G_j,
because min(1,e^{κy}) ≤ e^{κ_2y} for all real y (κ ≥ κ_2 > 0). By (8.5) the total increase is ≤ C_7A²/I. Altogether
  Λ(t_1) ≤ 2B+2/κ+C_7A²/I.
*Final value.* j* = k*−1 < k(t_1), and u_{j*}(t_1) ≥ A/2 ≥ ℓ, so κJ(t_1) ≥ κg_{j*}ℓ²/64 = (δ_0/64)g_{j*}, and by (8.1) Λ(t_1) ≥ h_{j*}(t_1)−h*−C/κ ≥ A²/8−288−Cℓ_I².
Therefore A²/8 ≤ A²/50+C_7A²/I+C4^I. Fix I ≥ 20C_7. Then A²/20 ≤ C4^I, an absolute bound. Together with the assumptions A ≥ 40, A_1, A_2(I) this shows
  A ≤ max(40,A_1,A_2(I),(20C4^I)^{1/2}) =: C, an absolute constant. ∎

**Order of the constants.** ε_0, δ_0, ℓ_0 are numbers; w_0, C (Lemmas 1–4), then C_4 (Proposition 5), then w_1 and A_1, then C_5, C_6, C_7, then I, then A_2(I). None of them depends on f, on the initial data, on T_0, j*, t_1, or on A. The only quantity that depends on the solution is the number M of steps in Section 7, and it does not enter the bound.

## 9. Remarks and tests

1. *Where the hypotheses enter.* f ≤ 1 and u_j(0) ≤ 1: only through u_0 ≤ 3/√2 (so that h_0 decreases) and through h_j(0)−h_k(0) ≤ −88(k−j) for j < k. Boundedness on finite time intervals: A < ∞ and X(4) < ∞. The proof gives the same result for all levels: if f ≤ M² and u_j(0) ≤ M, then u ≤ CM (Corollary 2).
2. *Not trivial.* The maximum principle fails: for u_j(0) = 0, f = 1 the maximum is about 1.4007 (at the front of the first wave), and in simulations with many random forces and data in [0,1] the largest value was about 1.402. So C ≥ 1.4.
3. *Ring.* N = 2: u_0′ = u_1²−u_0u_1, u_1′ = u_0²−u_1u_0; Proposition 3 is correct also there, and trivially for N = 1. Without u ≥ 0 the limit can have the other sign; the statement assumes u ≥ 0.
4. *Tests by computer* (`code_blind_A/`, results in `output.txt`; evidence only): the two-variable inequalities Q ≥ 0, Lemma 2 and Lemma 3 on fine grids (largest value of Σ_ℓβ_ℓ/(a−b)²: 0.14); formula (4.1) with both boundary terms for random states (relative error 5·10^{−6}, finite differences); the estimate of L′ in Lemma 1, and Lemma 1 itself on computed solutions; the monotonicity of J minus boundary terms along a solution; the simulations of item 2; for data with a large block (value 3 on 40 sites) the excess X decreases in time.

## 10. Literature (searched after the proofs were on file, from 05:30 PT on 22 December 2026; interface of arXiv only)

- *Method.* In the continuum limit the chain is the conservation law (½u²)_t+(u³)_x = 0 with the single entropy inequality u_t+((3/2)u²)_x ≥ 0. That one strictly convex entropy is sufficient for uniqueness and hence for the maximum principle is a theorem of Panov (1994) and of De Lellis, Otto and Westdickenberg (*Minimal entropy conditions for Burgers equation*, Quart. Appl. Math.); see also S. Krupa, A. Vasseur (arXiv:1709.05610) and G. Cao, G.-Q. Chen (arXiv:2212.11430). The use of a function of the potential as a test function in the entropy inequality (here e^{κh}) is in the spirit of the second paper; I know this argument from memory and used no result of these papers. The exponential weights, the truncated functionals and the choice of the scale are needed because the lattice has no maximum principle.
- *Dyadic models* (Desnyansky–Novikov, Katz–Pavlović type) have the same nonlinearity with coefficients λ^j, λ > 1. The searches (dyadic model, forced, energy preserving chain, unit coefficients, uniform bound) gave no paper with a bound uniform in j and t for the chain with unit coefficients. A complete search was not made.
