Curated by Paata Ivanisvili

# N119: complete reading (reader B) of arXiv:2611.11635v1

S. Myroshnychenko, D. Ryabogin, K. Tatarko, V. Yaskin, "The sharp bound on the distance between the centers of mass of a convex body and its boundary"

22 December 2026, 08:04 Pacific time

## 1. Verdict

VALID, for Theorem 1.1 in full: for every n ≥ 2, every convex body K ⊂ R^n and every unit vector u,

|⟨c(∂K) − c(K), u⟩| ≤ D_n w_K(u) (3), hence |c(∂K) − c(K)| ≤ D_n diam K (4), and D_n is the best constant in both inequalities.

D_n is the constant of [MTY] and of the question. The question of N119 therefore has the answer "yes", in every dimension (n = 2 is the theorem of [NRY], n ≥ 3 is new). I found no gap. The statement needs no repair; the remarks in Section 8 are cosmetic. The one external result that carries weight (localization, [KLS, Corollary 2.4]) is quoted correctly. Its printed proof is silent about one degenerate case, so Section 5 of this report gives an argument that avoids it.

Before reading Sections 2–6 of the paper I found a proof of my own (item 4.0). The reduction is the same as in the paper; the proof of the one-dimensional inequality is partly different. So the one-dimensional part is confirmed by two arguments; reduction and localization are common to both.

## 2. Source read

- arXiv:2611.11635v1, submitted 8 November 2026, 16 pages. This is the only version on 22 December 2026; no comment beyond "16 pages", no withdrawal, no journal reference.
- PDF: md5 672c0bd91bf27974a6be7482b1750d56 (the supplied copy and a fresh download are identical). TeX source (one file, 1240 lines, md5 3ebc5a8e2a8c384fc8bd1070bf0496ab) read completely, line by line; numbering and pages below are those of the PDF.
- Automated assistance disclosed by the authors (exploratory discussions, preparation of the manuscript).
- Also opened: [MTY] = arXiv:2212.14456v1 (Math. Ann. 390 (2024), 1155–1169); [NRY] = arXiv:2305.15646 (Discrete Comput. Geom. 73 (2025), 1016–1036), concluding remarks; [KLS] = Kannan, Lovász, Simonovits, Discrete Comput. Geom. 13 (1995), 541–559, Section 2.

## 3. Match with the question

**The constant.** The paper defines D_n = max over affine ℓ ≥ 0 on [0,1], ℓ ≢ 0, of I_2/I_1 − I_1/I_0, where I_j = ∫_0^1 t^j ℓ(t)^{n−2} dt.

- *Same as in [MTY].* Put ℓ = 1 + tx, s = 1 + t. Then I_0 = (s^{n−1} − 1)/((n−1)t), I_1 = (1 + s^{n−1}((n−1)t − 1))/(n(n−1)t²), I_2 = (−2 + s^{n−1}(2 + (n−1)t(nt−2)))/(n(n²−1)t³). So I_2/I_1 − I_1/I_0 is exactly the rational function D_n(t) of [MTY, Step 4], whose supremum over t ∈ [−1, ∞] is D_n there. Checked by hand for all n and by computer algebra for n = 3,…,12.
- *Same as in the question.* The question allows every θ ∈ H, [MTY] only the direction of the difference of the two points. This makes no difference. Lower bound: for Ω = {(t,y,z): 0 ≤ t ≤ 1, y ∈ ℓ(t)B, 0 ≤ z ≤ t}, H = {z = 0}, θ = e_1 the quotient is exactly I_2/I_1 − I_1/I_0. Upper bound for all θ ∈ H: let w_Ω(θ) = 1, 0 ≤ ⟨y,θ⟩ ≤ 1 on G = P_HΩ, and let f be the (concave) chord length over G. Apply Proposition 2.1 to a = (1−2ε)⟨y,θ⟩ + ε − δf and b = (1−2ε)⟨y,θ⟩ + ε + δf with δ max f ≤ ε, and let ε → 0. The result is |⟨c(G) − c(Ω), θ⟩| ≤ D_n. So Proposition 2.1 contains the inequality of [MTY].

**Quantifiers.** Theorem 1.1 covers all convex bodies with interior points (no smoothness, no symmetry), all directions, all n ≥ 2; same width, same centroids (volume and surface measure). Together with the sharpness part this says that the supremum in the question equals D_n.

**What the paper does not say.** Whether the supremum is attained. It is not; a short proof is in item 4.10 (my addition, not needed for the verdict).

## 4. The proof, item by item

Notation: C = D_n; T(t) = t. For a probability measure, A = mean, V = variance, Cov = covariance. J(f) = V(f) + 2C A(f). h = b − a, m = (a+b)/2.

**4.0. Own proof, found before reading Sections 2–6.**

(a) *Reduction.* As in 4.2–4.3 below: by Cauchy's projection formula c(∂K) is an average, over chord directions v, of the points c_v = mean of the midpoints of the chords parallel to v. So it is enough to bound ⟨c_v − c(K), u⟩ for each v. With a, b = values of ⟨·,u⟩ at the two ends of the chord (a convex, b concave, 0 ≤ a ≤ b ≤ 1 on the projection Ω ⊂ R^{n−1}) the quantity equals (V(a) − V(b))/(2A(h)) for the uniform measure on Ω.

(b) *Localization.* With M = A(m) one has V(b) − V(a) − 2C A(h) = 2A(h(m − M − C)). If this is positive, bisect with ∫(m − M) = 0 on both halves. This leads to a segment with weight ℓ^{n−2}.

(c) *One dimension.* Claim: V(b) − V(a) ≤ 2C A(b − a) for a convex, b concave, 0 ≤ a ≤ b ≤ 1.

 - (c1) For concave g ≥ 0: |Cov(T,g)| ≤ C A(g). Indeed g/t is nonincreasing, so A(Tg)/A(g) ≤ A(T²)/A(T) ≤ A(T) + C; the other sign by reflection.
 - (c2) Let L be the chord of a over [0,1]; then a ≤ L ≤ b. With g = L − a: V(L) − V(a) = 2Cov(L,g) − V(g) ≤ 2C A(g), since L has slope in [−1,1].
 - (c3) V(b) − V(L) ≤ 2C A(b − L). We may assume L = st, 0 ≤ s ≤ 1. The functional G(b) = V(b) − 2C A(b) is convex, and every concave b with st ≤ b ≤ 1 is a mixture of st and of functions b_{p,q} (0 at 0, linear to 1 at p, equal to 1 on [p,q], linear to s at 1). Let x, β be the means of b_{p,q} on [0,p] and [q,1]. The derivative ∂_pG has the sign of C + A(b) − A_p(τ²)/A_p(τ) ≥ A(b) − x, where τ = t/p on [0,p]; and ∂_qG ≤ 0 if β ≤ A(b). Since A(b) is a convex combination of x, 1, β, at least one of A(b) ≥ x, β ≤ A(b) holds. So for p < q one can raise p or lower q without decreasing G (strictly if C is replaced by C' > C), and the maximum is at p = q. There b = st + (1 − sp)T_p with the tent T_p, and G(b) − G(st) = (1 − sp)·[2s Cov(T,T_p) + (1 − sp)V(T_p) − 2C A(T_p)]. The bracket is affine in s. At s = 1 one has b = min(t/p, 1), always A(b) ≥ x, and G increases in p up to G(t). At s = 0 one needs V(T_p) ≤ 2C A(T_p).
 - (c4) Proof of the last inequality for ℓ nondecreasing. Let P = μ([0,p]), and let x, y be the means of T_p on the two sides. The definition of C on both pieces gives V(T_p) ≤ C A(T_p) + P(1−P)(x−y)². Log-concavity of the weight gives P ≤ e^{−k} if y = 1/k − 1/(e^k − 1). Then P(1−P)(x−y)² ≤ (Px + (1−P)y)/6 follows: from √y + √(1/6) ≥ 1 if y ≥ 0.3502, and from (k − 1 + e^{−k})² e^{−k} ≤ (k/6)(1 − e^{−k})² if k ≥ 1.9 (the quotient of the two sides is at most 0.72).

*Comparison.* (a), (b) and the use of L are the same in the paper. For (c2) the paper has a trick with the convexity of J (4.8), for (c3) an expansion in Bernstein form (4.6), for (c4) the more general Lemma 5.1 (4.4). The paper's version of (c3)–(c4) is shorter.

**4.1. Definition (1)–(2), p. 2.** The quotient is homogeneous of degree 0 in ℓ and continuous on {ℓ(0) + ℓ(1) = 1}, where I_0, I_1 > 0; the maximum exists. ℓ constant gives 2/3 − 1/2 = 1/6, so C ≥ 1/6 for all n. For n = 3, with x = 3 + 2t, the quotient is 1/12 − 1/(4x) + 2/(3(x+1)), with maximum 1 − √(2/3). Correct.

**4.2. Volume centroid, (6), p. 3–4.** After translation and dilation min⟨x,u⟩ = 0, max = 1. For ⟨u,v⟩ > 0 and y ∈ Ω_v = int P_{v⊥}K the line y + Rv meets int K, so a_v < b_v; a_v is convex and b_v concave (partial minimum and maximum of a linear function over a convex set). Fubini with s = ⟨y + tv, u⟩ gives ∫_K⟨x,u⟩dx = ⟨u,v⟩^{-1}∫(b² − a²)/2 = ⟨u,v⟩^{-1}∫hm and |K| = ⟨u,v⟩^{-1}∫h. Correct.

**4.3. Boundary centroid, (7)–(10), p. 4–5, and conclusion.** I proved (7) directly. Over Ω_v the boundary consists of two graphs of locally Lipschitz functions g_±, with dS = (1+|∇g|²)^{1/2}dy and |⟨ν,v⟩| = (1+|∇g|²)^{-1/2}. At a point of ∂K over ∂(P_{v⊥}K) with a unique normal, the preimage of a supporting hyperplane of the projection supports K and contains the direction v, so ⟨ν,v⟩ = 0. The set ∂(P_{v⊥}K) has measure 0. Then (8) and (9) are (7) with f = 1 and f = ⟨x,u⟩ ≥ 0. Tonelli and ∫|⟨ν,v⟩|dσ(v) = γ_n give ∫_{∂K}⟨x,u⟩dS = (2/γ_n)∫∫m_v and |∂K| = (2/γ_n)∫|Ω_v|dσ, that is (10). The directions v ⊥ u are a null set. By Proposition 2.1 every inner average differs from ⟨c(K),u⟩ by at most D_n; the weights |Ω_v| are positive; this gives (3). For (4) take u parallel to c(∂K) − c(K) and use w_K(u) ≤ diam K. Correct, for all n ≥ 2.

**4.4. Lemma 5.1, p. 7–9: V(h) ≤ A(h)/3 for concave 0 ≤ h ≤ 1.** F(s) = μ(h > s) is the relative volume of {h > s} in the convex body P_ℓ = {|y|_∞ ≤ ℓ(t)} ⊂ R^{n−1} (for n = 2, P_ℓ = [0,1]); by Brunn–Minkowski F is log-concave. The cases A(h) = 0, 1 are trivial; otherwise F(0) = 1. Let λ > 0 with ∫_0^1 e^{−λs}ds = A(h). log F + λs is concave and 0 at 0, so F − e^{−λs} changes sign at most once, from + to −. Hence A(h²) = 2∫sF ≤ 2∫_0^1 s e^{−λs}ds. The claim (18) is equivalent to Φ(λ) = (λ−3)e^λ + 3e^{−λ} + 5λ ≥ 0 (identity checked by hand and by computer algebra). Φ(0) = Φ'(0) = 0 and Φ'' = (λ−1)e^λ + 3e^{−λ} > 0, because (1−λ)e^{2λ} ≤ e/2 < 3. Correct. (The bound in (18) is in fact at most 0.2557.)

**4.5. Lemma 5.2, p. 9–10: s ↦ J(R_s) is nonincreasing, R_s = (t−s)_+/(1−s).** ∂_sR_s = −(1−R_s)/(1−s). With μ_s the normalized restriction to [s,1], a_1 = A_{μ_s}(R_s) and μ̄ = μ([s,1]), I get dJ/ds = −(2μ̄/(1−s))·[(C + (1−μ̄)a_1)(1−a_1) − V_{μ_s}(R_s)], as printed. After the substitution r = (t−s)/(1−s) the measure μ_s has a weight ℓ̃^{n−2} with ℓ̃ affine, so V_{μ_s}(R_s) ≤ C(1−a_1) by the second inequality in (15), which is the definition of C for the reflected weight. The remaining term (1−μ̄)a_1(1−a_1) is ≥ 0. At s = 1: J(R_1) = 0 ≤ J(R_s). Correct. This is the step where the sharp constant is used without loss.

**4.6. Lemma 5.3, p. 11: J(zL_u + R_s) ≤ J(z(1−T) + T), u ≤ s, 0 ≤ z ≤ 1.** L_uR_s = 0, so Cov(L_u,R_s) = −A(L_u)A(R_s). The difference is a quadratic polynomial in z. Its Bernstein coefficients are J(T) − J(R_s), C(1 + A(T) − A(L_u) − 2A(R_s)) − V(R_s) + A(L_u)A(R_s), and J(1) − J(L_u + R_s) (expansion recomputed by hand and by computer algebra). The first is ≥ 0 by Lemma 5.2. The third is 2C A(h) − V(h) with h = 1 − L_u − R_s concave in [0,1], so it is ≥ 0 by Lemma 5.1 and 2C ≥ 1/3. The second is affine in q = A(L_u) ∈ [0, 1 − A(R_s)]. At q = 0 it is [J(T) − J(R_s)] + [C(1 − A(T)) − V(T)] ≥ 0. At q = 1 − A(R_s) it is C A(T − R_s) + A(R_s) − A(R_s²) ≥ 0. Correct, also for u = 0, s = 1, u = s.

**4.7. Lemma 5.4, p. 12–13: J(a) ≤ J(b) for b affine, a convex, 0 ≤ a ≤ b ≤ 1.** The reductions min a = 0 and b(1) = max b = 1 are correct; the second uses V(a) − V(b) ≤ 2C b(1)A(b − a) ≤ 2C A(b − a). With a(t_0) = 0 the interpolants p_N satisfy a ≤ p_N ≤ b. The left part of p_N is Σα_j b(0)L_{u_j} with Σα_j ≤ 1 (value at 0 is ≤ b(0)), the right part is Σβ_iR_{s_i} with Σβ_i ≤ 1 (value at 1 is ≤ 1), and u_j ≤ t_0 ≤ s_i. After adding L_0 = 0 and R_1 = 0 this is a convex combination of the functions of Lemma 5.3 with z = b(0). Convexity of J (V is a nonnegative quadratic form) and N → ∞ give the claim. Correct.

**4.8. Proposition 5.5, p. 13: |V(a) − V(b)| ≤ 2C A(b − a).** For b > 0 let L be the chord of b; a ≤ L ≤ b. J(a) ≤ J(L) by Lemma 5.4. For small ε the function g = (1+ε)L − εb is convex with 0 ≤ g ≤ L, so J(g) ≤ J(L); L = (g + εb)/(1+ε) and convexity give J(L) ≤ J(b). The case min b = 0 follows by (a+δ)/(1+δ), (b+δ)/(1+δ). The other sign follows from the pair (1−b, 1−a). Correct.

**4.9. Section 6, p. 14–15 (Proposition 2.1).** Identity (25), A(m) − A(hm)/A(h) = (V(a) − V(b))/(2A(h)): correct. n = 2: Ω is an interval, weight 1, no localization. n ≥ 3: if A(m) > M + C with M = A(hm)/A(h), then φ = m − M − C and ψ = h(m − M) are bounded and continuous on the open set Ω, with ∫φ > 0 and ∫ψ = 0. [KLS, Corollary 2.4] in R^{n−1} gives a segment I ⊂ Ω with weight ℓ^{n−2}, ∫_Iφ > 0, ∫_Iψ = 0. As h > 0 on Ω, A_ν(m) − A_ν(hm)/A_ν(h) > C, against Proposition 5.5. If I is a point, then m = M there and φ < 0. The other sign follows from (1−b, 1−a). Correct; see Section 5 for the quoted corollary.

**Sharpness, Section 4, p. 5–6.** K_ε = {0 ≤ t ≤ 1, |y|_∞ ≤ εℓ(t), 0 ≤ z ≤ ε²t} with ℓ a maximizer is a convex body of width 1 in direction e_1. ⟨c(K_ε),e_1⟩ = I_2/I_1 for every ε. The two large faces have area (1 + (1+ε⁴)^{1/2})(2ε)^{n−2}I_0 and first centroid coordinate I_1/I_0. The 2(n−2) side faces have area O(ε^{n−1}), the face t = 1 has area O(ε^n), the part t = 0 has area 0. So ⟨c(∂K_ε),e_1⟩ → I_1/I_0 and the quotient in (3) tends to D_n. The segment from 0 to e_1 lies in K_ε, so 1 ≤ diam K_ε ≤ 1 + O(ε). The y-coordinates of both centroids are 0 and the z-coordinates are O(ε²), so the quotient in (4) tends to D_n too. n = 2: the triangle (0,0), (1,0), (1,ε²) gives 2/3 − 1/2 = 1/6 in the limit. Correct; sharpness is really proved, for both inequalities. The remark on p. 2 (compression of K towards H gives the inequality of [MTY] as a limiting case) is correct too: the two graphs have area |P_HK| + O(ε), since ∫|∇f| < ∞ for a bounded concave f on a bounded convex set, and the rest of the boundary has area O(ε).

**4.10. Two additions (mine, not in the paper, not needed for the verdict).**
(i) *The supremum is not attained:* |⟨c(∂K) − c(K),u⟩| < D_n w_K(u) for every K and u. In Lemma 5.3 the third coefficient is positive (Φ(λ) > 0 for λ > 0), and the first is positive for s > 0 (the term (1−μ̄)a_1(1−a_1)); so equality needs z = 0, s = 0. By (c1), J(b) − J(L) ≥ V(b − L). Hence Proposition 5.5 is strict for a ≢ b (also for the weights f^{n−2} of Section 5 of this report). If equality held in Proposition 2.1 with h > 0, bisect with ∫ψ = 0: M is unchanged, so equality holds on both halves, and one may always keep a half that meets a fixed closed ball in Ω. The limit is an equality case on a segment that meets Ω, where h > 0 except possibly at the ends (or a point, where m = M). This is a contradiction.
(ii) *More is proved than stated:* the bound D_n w_K(u) holds for ⟨c_v − c(K),u⟩ for each single chord direction v. So in (3) surface area may be replaced by the measure h_Z(ν_K)dS for any zonoid Z.

## 5. Quoted results

- **[KLS, Corollary 2.4]** (p. 545; refereed). Statement there: T ⊂ R^n bounded open convex, g bounded lower semicontinuous on T, h continuous on T, ∫_T g > 0, ∫_T h = 0; then there is a needle (I, l), I ⊂ T, with ∫g > 0 and ∫h = 0 on it (weight l^{n−1}). The hypotheses hold for φ, ψ on Ω ⊂ R^{n−1}, and the exponent n − 2 is right. *Remark.* The proof there (p. 546) takes a limit of needles and "intersects it with T". It does not discuss a limit needle that lies in ∂T, where the functions are not defined. For the present paper this can be avoided completely:
  1. Suppose A(m) > M + C, with M as in 4.9. Exhaust Ω by compact convex bodies. By dominated convergence there are such a body Q ⊂ Ω and δ > 0 with A_Q(m) > M_Q + C + δ, where M_Q = ∫_Qhm/∫_Qh. On Q all functions are continuous and h ≥ const > 0.
  2. Put φ = m − M_Q − C − δ, ψ = h(m − M_Q). Bisect Q by hyperplanes through (n−3)-dimensional planes {x_p = r, x_q = r'} with rational r, r', as far as these planes meet the interior of the current body, so that ∫ψ = 0 on both halves (possible by continuity in the angle), and keep a half with ∫φ > 0. The intersection of the nested bodies has dimension ≤ 1.
  3. The normalized Lebesgue measures converge (subsequence) to a point mass or to a measure with density f^{n−2}, f *concave*, on a segment (Brunn–Minkowski), with ∫φ ≥ 0 and ∫ψ = 0. A point mass gives m = M_Q, φ < 0. A segment gives A_ν(m) − A_ν(hm)/A_ν(h) ≥ C + δ.
  4. This contradicts Proposition 5.5, because Section 5 of the paper is valid for weights f^{n−2} with f ≥ 0 concave. Its proof uses only the log-concavity in Lemma 5.1 (the body {|y|_∞ ≤ f(t)} is convex) and (15) for the weight, its restrictions to [s,1] and its reflection. And (15) holds for concave f: the mean of T is in [1/n, 1 − 1/n], and the means for affine ℓ ≥ 0 fill this interval, so there is an affine ℓ ≥ 0 with ∫ℓ^{n−2} = ∫f^{n−2} and the same mean. The function f − ℓ is concave, so f^{n−2} − ℓ^{n−2} has the signs −, +, − with changes at t_1 < t_2. Integrating against (t−t_1)(t−t_2) gives ∫t²f^{n−2} ≤ ∫t²ℓ^{n−2}, so V_f(T) ≤ V_ℓ(T) ≤ C A_ℓ(T) = C A_f(T).
  
  With this, the proof rests only on Brunn–Minkowski, Fubini and elementary calculus.
- **Area formula** (Federer, 3.2.3). The theorem with this number is for Lipschitz maps defined on R^{n−1}; on ∂K it is applied in charts. Proved directly in 4.3.
- **Brunn–Minkowski**, in Lemma 5.1: standard, used correctly.
- **[MTY]:** the values D_3 = 1 − √(2/3), monotonicity of D_n, and lim D_n = 0.2016… are quoted correctly (D_2 = 1/6 < D_3 is clear). They are not used in the proof; only D_n ≥ 1/6 is, and that is proved. A short proof of the last two, by the comparison in step 4 above: for ℓ a maximizer for D_n, ℓ^{n−2} = f^{n−1} with f = ℓ^{(n−2)/(n−1)} concave, so D_n ≤ D_{n+1}; for n ≥ 3 one has D_n ≥ D_3 > 1/6, so ℓ is not constant, f is strictly concave and D_n < D_{n+1}. The same comparison with the densities e^{κt} on [0,1] gives D_n ≤ D_∞ = sup_κ V(T)/A(T), and ℓ = 1 + κt/(n−2) gives D_n → D_∞. Numerically D_∞ = 0.201619 (κ = −2.3533).
- **[NRY]:** the planar theorem and the conjecture are quoted correctly.

## 6. Computations

The proof uses no computer calculation. All polynomial and exponential identities of Section 5 and (25) were confirmed by computer algebra (difference simplifies to 0). For orientation (not needed): D_3, …, D_8 = 0.183503, 0.189346, 0.192332, 0.194148, 0.195370, 0.196248; D_12 = 0.198180; the limit is 0.201619.

## 7. Attempts to refute

All in floating point; centroids of polytopes from their facets, without sampling. "Quotient" means the left side divided by the right side.

- *Theorem 1.1, random bodies:* 42,000 polytopes in dimensions 2–6 (random hulls, cones, truncated cones, double cones, thin wedges; of the first four kinds about half were flattened by random factors down to 10^{-3} in random directions). For each body the maximum over **all** directions u was computed by linear programming (it is the gauge of K − K at c(∂K) − c(K)). Largest quotient for n = 2, 3, 4, 5, 6: 0.9994, 0.9986, 0.9978, 0.9956, 0.9935. For n ≥ 3 these come from the thin wedges; the other families stay below 0.89, 0.70, 0.58, 0.60.
- *Round cones, truncated cones, double cones* (closed formulas, all aspect ratios from 10^{-4} to 10^4): largest quotient for n = 3–6: 0.454, 0.608, 0.445.
- *Family K_ε* (40 digits, n = 3–6, ε = 10^{-1}, …, 10^{-6}): both quotients tend to 1 from below; 1 − quotient ≈ 0.70ε, 1.05ε, 1.38ε, 1.70ε.
- *Proposition 2.1 for arbitrary polytopes and chord directions* (same facet sums with weights |⟨ν,v⟩|). The extremal body of [MTY], with chords orthogonal to its projection hyperplane, gives quotient 1 up to 10^{-8}, which is the accuracy of the facet areas (the exact formula gives 1 up to 10^{-14}). Maximization from random starts and from perturbed extremal bodies: best quotient − 1 = −7·10^{-10} (n = 3), −2·10^{-8} (n = 4), −2·10^{-5} (n = 5), −4·10^{-5} (n = 6). Never above 1.
- *Theorem 1.1, maximization* (aspect ratio bounded below): best quotient − 1 = −6·10^{-4} (n = 3), −2·10^{-2} (n = 4), −5·10^{-3} (n = 5), −8·10^{-3} (n = 6).
- *Identities (6), (8), (9)* against direct sampling of chords, n = 3, 4, 5: agreement within the sampling error (up to 1.2·10^{-3} in the means).
- *One-dimensional inequalities:* Lemmas 5.1–5.3 (n from 2 to 40) and Proposition 5.5 (n from 2 to 30) at random parameters, the latter also for weights f^{n−2} with f concave: no violation. Each step of my own proof was tested in the same way (n from 2 to 60). (One of my test programs first showed quotients up to 4.6. The cause was the program: the chord was taken from grid values, so a ≤ b failed by 3·10^{-4}. In a rerun for n = 3, 4, 5 every offending case violated a ≤ b, and the corrected program gives at most 0.93.)

## 8. Misprints and repairs

None affects the result.

1. p. 9, first line: "it follows from(1 − λ)e^{2λ}": space missing.
2. p. 13, lines 2–3: "If b(0) = 0, then t_0 = 0 and p_N^− ≡ 0". Correct text: "If b(0) = 0, then a(0) = 0 and we may take t_0 = 0; then p_N^− ≡ 0." (a may vanish on an interval [0,t_1], and then t_0 is not determined; p_N^− ≡ 0 holds in any case.)
3. p. 4, before (7): the reference [2, Theorem 3.2.3] should be read "applied in Lipschitz charts of ∂K" (or replaced by the version for rectifiable sets).
4. p. 14, before (26): a reader who wants to avoid the boundary case of [KLS, Corollary 2.4] can replace Ω by a compact convex subset, as in Section 5 of this report.

## 9. Later events and searches (22 December 2026)

- arXiv: only v1; no later paper by the authors on the subject; no comment, erratum or withdrawal.
- Crossref: no published version found. [NRY]: one citation, [MTY]: three. zbMATH: entry for the preprint with the summary of the authors, no review.
- Web: an online mathematics encyclopedia (page "Geometric Centroid", dated 16 December 2026) quotes the theorem. No criticism and no independent proof found. The preprint arXiv:2612.20133 on weighted convex bodies does not cite the paper.

## 10. What was not checked

- The books of Federer and of Croft, Falconer and Guy were not opened; the formula used from the first is proved in 4.3, the second is only motivation.
- [MTY] and [NRY] were read in the arXiv versions, not in the journals, and only the parts quoted here. The description of the equality cases in [MTY] was not verified; it is not used.
- The original paper of Lovász and Simonovits (1993) behind [KLS, Lemma 2.1] was not opened; the argument in Section 5 does not need it.
- The numerical tests and the decimal values of D_n and D_∞ are not rigorous (no interval arithmetic). The proof does not depend on them.
