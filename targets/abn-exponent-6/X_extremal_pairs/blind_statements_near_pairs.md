Curated by Paata Ivanisvili

# Statements only (pairs of sets that are intervals up to small parts). Prove or refute.

**Definitions.** e(s) = e^{2πis}, f^(ξ) = ∫f(x)e(−xξ)dx, PW_G = {F ∈ L²(ℝ) : F^ = 0 a.e. off G}. A finite union is a finite union of disjoint compact intervals of positive length (its components); #S = number of components. δ(S,T) = min{∫_{ℝ∖S}|F|² : F ∈ PW_T, ‖F‖_2 = 1}, A(S,T) = limsup_{t→∞}(2πt)^{−1}log(1/δ(S,tT)). A(S,T) = A(T,S). u_G: Martin function of ℂ∖(ℝ∖int G), u_G(z) = |Im z|+O(1). dist(·,K) = distance to K. Λφ(x) = (1/π)p.v.∫(φ(y)−φ(x))(x−y)^{−2}dy.

**Theorem.** For every X ≥ 2 there are η_0 > 0, r > 0 (depending only on X) such that: let S, T be finite unions with components K ⊂ S, K′ ⊂ T, |K| = |K′| = 1, S ⊂ K+[−X,X], T ⊂ K′+[−X,X], |S∖K| ≤ η_0, |T∖K′| ≤ η_0; suppose A(S′,T′) ≤ ½|S′||T′| for all finite unions with #S′+#T′ < #S+#T. Then A(S,T) ≤ ½|S||T|−.001(f+f′), f = |{x ∈ S : dist(x,K) > r/2}|, f′ = |{ξ ∈ T : dist(ξ,K′) > r/2}|.

**Lemma 1.** (a) S a finite union, |S| ≤ 2, M ⊂ ℝ closed, 0 < s ≤ 1, V = int S∩{dist(·,M) > s}: u_S(y) ≤ (1+C/s)u_V(y) if dist(y,M) ≥ 2s, C absolute. (b) |V| = v: u_V(y) ≤ C|V∩(y−v,y+v)|.

**Lemma 2.** S as in the Theorem, κ > 0: the points y ∈ S with dist(y,K) ≥ r, u_S(y) > κf lie in at most C_r/κ intervals of length 4f.

**Lemma 3.** S_0 = K∪N, N ⊂ {0 < dist(·,K) ≤ ¼}, |N| ≤ η ≤ 1, 0 < s ≤ ¼, n_s = |N∩{dist ≤ s}|: u_{S_0}(x) ≤ ½(1+n_s)+C_sη(|N|−n_s) for x in the middle two thirds of K, C_s independent of the number of components of N.

**Lemma 5.** I(c) = (2c/(c²−1)^{1/2})arctan(((c+1)/(c−1))^{1/2})−π/2; (4/π)I(1+2ρ(p)) = p; P(σ) = (2/π)arctan((σ/(1+σ))^{1/2}) for σ > 0, 0 for σ ≤ 0; e = 1+2ρ(p), c⁺(p) = P(p−½)+P(p−3/2), z = 2P(ρ(p)). Then e·c⁺ ≤ .84 for p ≤ 3/2 and e·(c⁺+z) ≤ 1.985 for p ≥ 3/2.
Curated by Paata Ivanisvili

# Statements only (decoupling of far pieces). Prove or refute.

**Definitions.** e(s) = e^{2πis}, f^(ξ) = ∫f(x)e(−xξ)dx, PW_G = {F ∈ L²(ℝ) : F^ = 0 a.e. off G}. S, T: finite unions of compact intervals. For x ∈ S we write A_x(S,T) ≤ B, if for every ε > 0 there is C with |F(x)|² ≤ Ce^{2πt(B+ε)}∫_{ℝ∖S}|F|² for all t ≥ 1, F ∈ PW_{tT}; uniformly on a set of points x, if C does not depend on x. T_ε = T+[−ε,ε]. For a bounded function m ≥ 0 with compact support m_x^±(y) = sup{m(x±y′) : 0 ≤ y′ ≤ y}, 𝓜[m](x) = (2/π)∫_0^∞(m_x^+(y)+m_x^−(y))y^{−2}dy.

**Lemma 0 (kernels).** Let m ≥ 0 be bounded with compact support, m = 0 near 0, 𝓜[m](0) < g. For every δ > 0 there are C and entire functions ψ_t (t ≥ 1) with Fourier transforms supported in [−tg/2,tg/2], ψ_t(0) = 1, |ψ_t(y)| ≤ C(1+|y|)^{−2}exp(πt(δ−m(y))) for real y.

**Theorem 1.** Let S = S_0∪S_1 with finite unions S_0, S_1 of compact intervals, S_1 = ∪_jS_{1,j}, and A_y(S,T) ≤ c_j uniformly for y ∈ S_{1,j}. Let m(y) = max{c_j : y ∈ S_{1,j}} on S_1, m = 0 off S_1. Let Q ⊂ S∖S_1 be compact and sup_Q𝓜[m] < 2ε. If A_x(S_0,T_ε) ≤ B(x) uniformly on Q, then A_x(S,T) ≤ B(x) uniformly on Q.

**Corollary 2.** Let S = [−½,½]∪S_1, dist(S_1,[−½,½]) ≥ X > 0, the contents (= bounds of A_y(S,T)) of the parts of S_1 on the right and on the left ≤ c_R, c_L. For |x| < ½ and 2ε > (2/π)[c_R/(½+X−x)+c_L/(½+X+x)]: A_x(S,T) ≤ |T_ε|(¼−x²)^{1/2} and A_x(S,T) ≤ max u_{T_ε} for every finite union T (u_G = Martin function of ℂ∖(ℝ∖G), u_G = |Im z|+O(1)).
Curated by Paata Ivanisvili

# Blind statements: pairs of small defect; extremal counterexamples

Setting. "Finite union" = finite union of disjoint bounded closed intervals (its components); #S = number of components; |·| Lebesgue measure. δ(S,Σ) = min{∫_{ℝ∖S}|F|² : F ∈ L²(ℝ), F^ = 0 off Σ, ‖F‖_2 = 1}; A(S,T) = limsup_{t→∞}(2πt)^{−1}log(1/δ(S,tT)) (= A(T,S), A(λS,μT) = λμA(S,T) for λ, μ > 0). For Y ⊂ S: "A_y(S,T) ≤ β uniformly on Y" means: for every ε > 0 there is C with |F(y)|² ≤ Ce^{2πt(β+ε)}∫_{ℝ∖S}|F|² for all y ∈ Y, t ≥ 1 and all F ∈ L²(ℝ) with F^ = 0 off tT.
u_S: the function that is continuous on ℂ, 0 on ℝ∖S, positive and harmonic in ℂ∖(ℝ∖S), u_S(z) = |Im z|+O(1). m(S) = max u_S, d(S) = |S|−2m(S) (≥ 0, and 0 only for intervals).
For N ≥ 2: (H_N) A(S′,T′) ≤ ½|S′||T′| for all finite unions S′, T′ with #S′+#T′ < N.

Theorem 1. For every N there is η_0(N) > 0 such that: if #S+#T ≤ N, S has a component K and T a component K′ with |K| = |K′| = 1, |S∖K| ≤ η_0, |T∖K′| ≤ η_0, and (H_{#S+#T}) holds, then A(S,T) ≤ ½|S||T|−.001(d(S)+d(T)).

Theorem 2. For every N there is η_*(N) > 0 such that: if #S+#T ≤ N, |S| = |T| = 1, d(S), d(T) ≤ η_*, and (H_{#S+#T}) holds, then A(S,T) ≤ ½, and < ½ unless S and T are intervals.

Theorem 3. Let Θ_N = sup{2A(S,T)/(|S||T|) : #S+#T = N}. If (H_N) holds and Θ_N > 1, the supremum is attained. Every pair with #S+#T = N, |S| = |T| = 1, 2A(S,T) = Θ_N satisfies: (a) max{d(S),d(T)} > η_*(N); (b) if R ≠ ∅, R ≠ S, is a union of components of S and A_x(S,T) ≤ β uniformly on R, then β ≥ ½(|R|+Θ_N−1), and the same for T; (c) A(S′,T) ≤ A(S,T) for all S′ that arise from S by translating the components without overlaps.

Inputs that may be used: Nazarov's inequality with some absolute constant; A(J,T) = |J|m(T) for intervals J; A_x(S,T) ≤ |hull T|u_S(x); the theorem of SMALL_PARTS_FINAL_D.md with its proof; Theorem 1 of DECOUPLING_FINAL_D.md; Lemma 18 of near_intervals.md; Theorem J⁺⁺ (NEAR_MIRRORS_FINAL_A.md); Lemma 1 of HEAVY_PIECES_FINAL_A.md.
Curated by Paata Ivanisvili

# Blind statements: extremal counterexamples

Setting. Finite unions of disjoint bounded closed intervals, #S = number of components, A(S,T) = limsup_{t→∞}(2πt)^{−1}log(1/δ(S,tT)), δ(S,Σ) = min{∫_{ℝ∖S}|F|² : F^ = 0 off Σ, ‖F‖_2 = 1}. "A_x(S,T) ≤ β uniformly on Y ⊂ S": for every ε > 0 there is C with |F(x)|² ≤ Ce^{2πt(β+ε)}∫_{ℝ∖S}|F|², x ∈ Y, t ≥ 1, F^ = 0 off tT.
Suppose that A ≤ ½|S||T| fails for some pair; N = the smallest value of #S+#T for a failure. Known: 2A(S,T)/(|S||T|) has a maximum Θ > 1 among the pairs with #S+#T ≤ N. (S,T) is such a maximal pair. x_0 ∈ S is a point such that A_x(S,T) ≤ B holds uniformly in no neighbourhood of x_0 (relative to S) for any B < A(S,T); K_0 = the component of x_0.
For a step function m ≥ 0 with bounded support: 𝓜[m](x) = (2/π)∫_0^∞(m_x^+(y)+m_x^−(y))y^{−2}dy, m_x^±(y) = sup{m(x±y′) : 0 ≤ y′ ≤ y}.

Proposition 1. (a) A(S′,T) ≤ ½Θ|S′||T| if #S′ ≤ #S. (b) Cutting a piece of length h at an end point of S decreases A by at least ½Θh|T|; extending S at an end point by h (≤ gap) increases A by at most ½Θh|T|. (c) Translations of components without overlaps do not increase A. (d) If A_x(S,T) ≤ β uniformly on a non-empty union R ≠ S of components, then β ≥ ½(Θ|S|−|S∖R|)|T|. The same with S, T exchanged.
Proposition 2. If S = S_0∪S_1 (non-empty unions of components), x_0 ∈ S_0, and A_y(S,T) ≤ m(y) uniformly on every component of S_1, then 𝓜[m](x_0) ≥ (Θ|S|/|S_0|−1)|T|/#T.
Corollary 3. (a) With D = dist(x_0,S_1), c = max m: D ≤ (4/π)c·#T|S_0|/(|S_1||T|), with 2/π in the place of 4/π if S_1 lies on one side of x_0. (b) dist(x_0,S∖K_0) ≤ (2Θ/π)#T|S||K_0|/|S∖K_0|. (c) Every gap of S has length ≤ C#T|S|²/μ, μ = the smaller measure of S on the two sides of the gap.
Proposition 4. Each of (P1), (P2), (P3) implies A(S,T) ≤ ½|S||T| for all finite unions: (P1) for every pair with A > ½|S||T| there are an end point of S or T and h > 0 (≤ the component) such that cutting h there costs at most ½h|T| (resp. ½h|S|); (P2) for some maximum point x_0: liminf_{h→0}[A(S,T)−A(S∖(b−h,b],T)]/h ≤ A(S,T)/(2|x_0−b|) for the end point b of hull S farther from x_0; (P3) A is a quasi-convex function of one gap. [(P1)–(P3) themselves are open.]

Inputs: existence of the maximal pair (NEAR_PAIRS_FINAL_A.md, Theorem 3, with Lemma 4); decoupling (DECOUPLING_FINAL_D.md, Theorem 1); removal; Nazarov's inequality.
