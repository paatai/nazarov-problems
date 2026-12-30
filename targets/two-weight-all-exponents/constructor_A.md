Curated by Paata Ivanisvili

# N017 in ℝⁿ, 1 < p < infinity: quadratic tests on indicators of cubes characterize the two-weight inequality for all smooth non-degenerate kernels

Constructor A. Started Wednesday 30 December 2026. (Status line: see the end of the file.)

## 0. Setting and claims

σ, w are locally finite positive Borel measures on ℝⁿ, n ≥ 1; common point masses are allowed. *Cube* = product of n intervals of the same length ℓ(R) ∈ (0,∞) (each open, closed or half-open); c_R is its centre. 1 < p < ∞, 1/p+1/p′ = 1. σ_t = σ({t}), w_t = w({t}).

**Kernels.** 𝒦(C₀,C₁,…): all k: {x ≠ y} → ℂ whose derivatives in x and in y of every order are continuous on {x ≠ y} and satisfy |D_x^jk(x,y)|+|D_y^jk(x,y)| ≤ C_j|x−y|^{−n−j}; k(x,x) := 0. No mixed derivatives, no cancellation is assumed. (Only j ≤ N+1 is used, N = N(n,p).) If k is bounded and k(x,y) = 0 for |x−y| ≥ b, b < ∞, put
  Tf(x) = ∫k(x,y)f(y)dσ(y), T*g(y) = ∫k̄(x,y)g(x)dw(x), ⟨Tf,g⟩ = ∫Tf ḡ dw = ∫f \overline{T*g} dσ.
For general k let k_{a,b}(x,y) = χ(|x−y|/a)χ(b/|x−y|)k(x,y), 0 < a < b < ∞, with a fixed nondecreasing χ ∈ C^∞, χ = 0 on [0,1], χ = 1 on [2,∞); k_{a,b} belongs to a class 𝒦(C₀′,C₁′,…) that does not depend on a, b. T_{a,b} is its operator. Kernels with values in ℂ^m are treated by components.

**Quadratic tests.** 𝒯_p(T) is the least constant such that for all finite families of cubes R_i and numbers a_i
  ‖(Σ_i|a_i|²|T1_{R_i}|²)^{1/2}‖_{L^p(w)} ≤ 𝒯_p‖(Σ_i|a_i|²1_{R_i})^{1/2}‖_{L^p(σ)}; (0.1)
𝒯*_{p′}(T) is the same constant for (T*,w,σ,p′). For p = 2 these are the usual tests, one cube at a time.

**Quadratic A_p.** 𝒜 is the least constant such that for all finite families of cubes and numbers
  ‖(Σ_i|a_i|²(σ(R_i∖{x})/(ℓ(R_i)+|x−c_{R_i}|)ⁿ)²)^{1/2}‖_{L^p(w)} ≤ 𝒜‖(Σ_i|a_i|²1_{R_i})^{1/2}‖_{L^p(σ)} (0.2)
(x is the variable of L^p(w)), and the same with (w,σ,p′) in place of (σ,w,p).

> **Theorem 1.** Let 1 < p < ∞, k ∈ 𝒦(C₀,C₁,…) bounded with bounded range. Then for all σ, w
>   ‖T‖_{L^p(σ)→L^p(w)} ≤ C(𝒜+𝒯_p(T)+𝒯*_{p′}(T)), C = C(n,p,C₀,C₁,…).

> **Theorem 2.** Let k ∈ 𝒦(C₀,C₁,…) (values in ℂ or ℂ^m) be non-degenerate: |k(x,y)| ≥ c₀|x−y|^{−n} for all x ≠ y. Then for all σ, w and 1 < p < ∞
>   sup_{a,b}‖T_{a,b}‖_{L^p(σ)→L^p(w)} ≈ sup_{a,b}(𝒯_p(T_{a,b})+𝒯*_{p′}(T_{a,b})),
> with constants that depend only on n, p, m, c₀, C₀, C₁, …. So the quadratic tests on INDICATORS of cubes characterize boundedness; no polynomials are needed. For p = 2: one cube at a time.

> **Theorem 3 (core).** The operator of Section 5 (class 𝒞₀) is bounded; it contains all tails T1_{P∖P′} at once, with Taylor polynomials of arbitrary degree.

*Necessity in Theorem 2:* a bounded linear operator satisfies ‖(Σ|Tf_i|²)^{1/2}‖_p ≤ C_p‖T‖‖(Σ|f_i|²)^{1/2}‖_p (Marcinkiewicz-Zygmund); take f_i = a_i1_{R_i}.

*Not claimed:* degenerate kernels beyond Theorem 1; dependence of the constants on p, n.

## 1. Common point masses. Finiteness

C denotes constants that depend only on n, p and the C_j. We may replace 𝒜 by a larger number; so 𝒜 > 0. *If σ, w have no common point masses, then h = 0, T̃ = T below, and only Lemma 1.2 of this section is needed.*

**1.1.** If |Af| ≤ B|f| with a positive linear operator B, then ‖(Σ|Af_i|²)^{1/2}‖_p ≤ ‖B‖‖(Σ|f_i|²)^{1/2}‖_p, because (Σ_i|B|f_i||²)^{1/2} ≤ B(Σ|f_i|²)^{1/2} (Minkowski).

**1.2. Points.** For one cube (0.2) says ‖σ(R∖{x})(ℓ(R)+|x−c_R|)^{−n}‖_{L^p(w)} ≤ 𝒜σ(R)^{1/p}. Let R be centred at t and ℓ(R) → 0; with Fatou's lemma, and in the same way for the dual inequality,
  σ_t^{1/p′}(∫_{x≠t}|x−t|^{−np}dw(x))^{1/p} ≤ 𝒜, w_t^{1/p}(∫_{y≠t}|y−t|^{−np′}dσ(y))^{1/p′} ≤ 𝒜. (1.1)
Let D = {t : σ_tw_t > 0} (countable), K = K(n,p) ≥ 1 a large constant, and
  ℓ_tⁿ = σ_t^{1/p′}w_t^{1/p}/(K𝒜) (t ∈ D), h(x) = ℓ_x for x ∈ D, h(x) = 0 for x ∉ D.
By (1.1) σ_t^{1/p′}w_s^{1/p} and σ_s^{1/p′}w_t^{1/p} are ≤ 𝒜|s−t|ⁿ for s ≠ t in D; multiply:
  |s−t| ≥ M(ℓ_sℓ_t)^{1/2}, M = K^{1/n}, s ≠ t in D. (1.2)
We take M ≥ 8√n. So a cube J contains at most one t ∈ D with ℓ_t ≥ ℓ(J)/2.

**Lemma 1.1 (near field).** *The operator 𝒩f(t) = ∫_{0<|y−t|<ℓ_t}|y−t|^{−n}f(y)dσ(y) (t ∈ D), 𝒩f = 0 off D, has norm ≤ C𝒜 from L^p(σ) to L^p(w), if K is large.*

*Proof.* Let E_t = {y : 0 < |y−t| < ℓ_t}, D(y) = {t ∈ D : y ∈ E_t}. For s ≠ t in D(y) we have |s−t| < 2max(ℓ_s,ℓ_t), so by (1.2) min(ℓ_s,ℓ_t) ≤ (4/M²)max(ℓ_s,ℓ_t). Let N_t(y) ∈ {0,1,…,∞} be the number of s ∈ D(y) with ℓ_s < ℓ_t, and F_m(t) = ∫_{y∈E_t,N_t(y)≥m}|y−t|^{−np′}dσ(y). We claim
  w_t^{p′/p}F_m(t) ≤ (2ⁿ/K)^{p′m}𝒜^{p′}, m ≥ 0. (1.3)
For m = 0 this is (1.1). Let m ≥ 1, y ∈ E_t, N_t(y) ≥ m. Among the s ∈ D(y) with ℓ_s < ℓ_t one has the largest ℓ_s (these numbers decrease geometrically); N_s(y) ≥ m−1. By (1.2) and ℓ_t ≥ (M²/4)ℓ_s, |s−t| ≥ (M²/2)ℓ_s ≥ 2|y−s|, so |y−t| ≥ |s−t|/2. Hence
  F_m(t) ≤ 2^{np′}Σ_{s∈D,s≠t}|s−t|^{−np′}σ{y ∈ E_s : N_s(y) ≥ m−1} ≤ 2^{np′}Σ_s|s−t|^{−np′}ℓ_s^{np′}F_{m−1}(s).
By (1.3) for m−1 and ℓ_s^{np′}w_s^{−p′/p} = σ_s(K𝒜)^{−p′} this is at most (2ⁿ/K)^{p′m}Σ_s|s−t|^{−np′}σ_s ≤ (2ⁿ/K)^{p′m}𝒜^{p′}w_t^{−p′/p} by (1.1). This proves (1.3). Let (K/2ⁿ)^{p′} ≥ 4. Then ∫_{E_t}|y−t|^{−np′}2^{N_t(y)}dσ ≤ Σ_m2^mF_m(t) ≤ 2𝒜^{p′}w_t^{−p′/p}. For g ≥ 0 on D and almost every y the numbers N_t(y), t ∈ D(y), are finite and different, so by Hölder's inequality with the factors 2^{±N_t(y)/p′}
  ∫(Σ_{t∈D(y)}g(t)w_t|y−t|^{−n})^{p′}dσ(y) ≤ CΣ_tg(t)^{p′}w_t^{p′}∫_{E_t}|y−t|^{−np′}2^{N_t(y)}dσ ≤ C𝒜^{p′}Σ_tg(t)^{p′}w_t.
This is the claim for the adjoint. ∎

**1.3. The operator T̃.** Let k̃(x,y) = k(x,y)χ(2|x−y|/h(x)) if h(x) > 0, k̃(x,y) = k(x,y) if h(x) = 0, and let T̃, T̃* be the operators with the kernels k̃(x,y) and its adjoint. |k−k̃| ≤ C₀|x−y|^{−n}1_{0<|x−y|<h(x)}, so by Lemma 1.1 and 1.1 ‖T−T̃‖ ≤ C𝒜 and T̃, T̃* satisfy (0.1) and its dual with the constant
  𝒯̃ := 𝒯_p(T)+𝒯*_{p′}(T)+C𝒜. (1.4)
*Regularity:* k̃(x,y) = k(x,y) if |x−y| ≥ h(x), and |D_y^jk̃(x,y)| ≤ C_j′(|x−y|+h(x))^{−n−j} for all y, since |x−y| ≥ h(x)/2 on the support.

**1.4.** *For all finite families of cubes and numbers*
  ‖(Σ_i|a_i|²(1_{h(x)<ℓ(R_i)}σ(R_i)/(ℓ(R_i)+|x−c_{R_i}|)ⁿ)²)^{1/2}‖_{L^p(w)} ≤ C𝒜‖(Σ_i|a_i|²1_{R_i})^{1/2}‖_{L^p(σ)}. (1.5)
*Proof.* σ(R_i) = σ(R_i∖{x})+1_{R_i}(x)σ({x}). The first part is (0.2). The second one is zero for w-almost all x ∉ D, and for x = t ∈ D∩R_i with ℓ_t < ℓ(R_i) it is at most σ_tℓ_t^{−n}. So the p-th power of its norm is at most Σ_{t∈D}w_tσ_t^pℓ_t^{−np}(Σ_i|a_i|²1_{R_i}(t))^{p/2} = (K𝒜)^pΣ_tσ_t(Σ_i|a_i|²1_{R_i}(t))^{p/2}, since w_tσ_t^pℓ_t^{−np} = (K𝒜)^pσ_t. ∎

**Lemma 1.2.** *‖T‖_{L^p(σ)→L^p(w)} < ∞, hence N := ‖T̃‖_{L^p(σ)→L^p(w)} < ∞.*

*Proof.* Let G be a cube, ℓ(G) = 3b, F ≥ 0, F = 0 off G. We show ‖1_G∫_{G∖{x}}F dσ‖_{L^p(w)} ≤ C𝒜bⁿ‖F‖_{L^p(σ)}; since k(x,x) = 0, a decomposition of ℝⁿ into cubes of side b then gives ‖T‖ ≤ C sup|k|bⁿ𝒜. By (0.2) and its dual for G, ∫_Gσ(G∖{x})^pdw ≤ C(𝒜bⁿ)^pσ(G), ∫_Gw(G∖{y})^{p′}dσ ≤ C(𝒜bⁿ)^{p′}w(G). If no point of G carries more than half of σ(G), then w(G)σ(G)^{p−1} ≤ C(𝒜bⁿ)^p, and Hölder's inequality gives the claim. Otherwise let σ_t > σ(G)/2. Then w(G∖{t})σ(G)^{p−1} ≤ C(𝒜bⁿ)^p, which settles the x ≠ t. For x = t we need w_tσ(G∖{t})^{p−1} ≤ C(𝒜bⁿ)^p. If w_t ≤ w(G∖{t}), this follows from the last inequality; if w_t > w(G)/2, then w_t^{p′}σ(G∖{t}) ≤ ∫_{G∖{t}}w(G∖{y})^{p′}dσ ≤ C(𝒜bⁿ)^{p′}·2w_t, which is the same thing. ∎

It remains to prove N ≤ C(𝒜+𝒯̃).

## 2. Weights on trees

**2.1. Trees.** A *tree* 𝒮 is a finite family of Borel sets (nodes) in a measure space (X,σ), σ(S) < ∞, with a top; every other node S has a parent Ŝ ⊇ S, and different children C ∈ ch(S) of S are disjoint. They need not cover S; R_S = S∖⋃ch(S). ⟨f⟩_S is the average with respect to σ; if σ(S) = 0, put ⟨f⟩_S := ⟨f⟩_{Ŝ}. Let
  D_Sf = Σ_{C∈ch(S)}(⟨f⟩_C−⟨f⟩_S)1_C+(f−⟨f⟩_S)1_{R_S}.
D_S is the orthogonal projection of L²(σ) onto the functions on S with integral 0 that are constant on the children; the D_S are mutually orthogonal. Let α > 0 be a weight, α(S) = ∫_Sα dσ, ‖f‖_α² = ∫|f|²α dσ, and
  ⟨α⟩_S⟨1/α⟩_S ≤ A₀ for all nodes S with σ(S) > 0. (2.1)
The condition is symmetric in α and 1/α.

**Lemma 2.1.** *Under (2.1), with C = C(A₀):*
(a) |⟨f⟩_S|²α(S) ≤ A₀∫_S|f|²α dσ. (b) Σ_S‖D_Sf‖_α² ≤ C‖f‖_α². (c) ‖Σ_Sh_S‖_α² ≤ CΣ_S‖h_S‖_α² *if* h_S = D_Sh_S.
(d) *If c_S ≥ 0 and Σ_{S⊆S₀}c_S ≤ α(S₀) for all nodes S₀, then* Σ_Sc_S|⟨f⟩_S|² ≤ C‖f‖_α².

*Proof.* (a) is the Cauchy-Schwarz inequality. Let μ = σ/α, f = h/α; ‖f‖_α = ‖h‖_{L²(μ)}. Let h_S be the average of h over S with respect to μ, x_S = ⟨α⟩_S, y_S = ⟨1/α⟩_S. Then ⟨f⟩_S = y_Sh_S.
(d) For x ∈ S: ⟨|f|⟩_S ≤ A₀x_S^{−1}inf_SM^μh ≤ A₀α(S)^{−1}∫_S(α^{−1}M^μh)α dσ, so Mf ≤ A₀M^{ασ}(α^{−1}M^μh), where M, M^μ, M^{ασ} are the maximal functions over the nodes with the measures σ, μ, ασ. Maximal nodes are disjoint, so M^μ and M^{ασ} have norm ≤ 2 on their L² (Doob). Hence ‖Mf‖_α ≤ 4A₀‖f‖_α. For λ > 0 the c_S with |⟨f⟩_S| > λ have sum ≤ α{Mf > λ}; integrate 2λdλ.
(b) If C is a child of S, f−⟨f⟩_S averaged over C is y_C(h_C−h_S)+h_S(y_C−y_S); at a point x ∈ R_S the same formula holds with y_x = 1/α(x), h_x = h(x), and we put x_x = α(x). So points of R_S are treated as children. As x_Cy_C ≤ A₀,
  ‖D_Sf‖_α² ≤ 2A₀‖D_S^μh‖²_{L²(μ)}+2|h_S|²c_S, c_S = Σ_Cσ(C)x_C(y_C−y_S)²+∫_{R_S}α(1/α−y_S)²dσ,
where D_S^μ is formed with μ. The first terms have sum ≤ 2A₀‖h‖². By (d) for μ and the weight 1 it is enough to show
  Σ_{S⊆S₀}c_S ≤ C(A₀)μ(S₀). (2.2)
Let s = x_C/x_S, t = y_C/y_S; st = x_Cy_C/(x_Sy_S) ∈ [1/A₀,A₀]. We have the identity
  √(t/s) = 1+½(t−s)−½(√t−1/√s)²+½(s−1)²/s,
and (t−1)²/t ≤ C(A₀)((√t−1/√s)²+(s−1)²/s): write a = √t, b = 1/√s, a/b ∈ [A₀^{−1/2},A₀^{1/2}]; then (t−1)²/t = (a−1/a)², (s−1)²/s = (b−1/b)²; if b ≥ ½, use a−1/a = (a−b)(1+1/(ab))+(b−1/b) and ab ≥ ¼A₀^{−1/2}; if b < ½, then |b−1/b| ≥ ¾/b and |a−1/a| ≤ a+1/a ≤ 2A₀^{1/2}/b. So with c = c(A₀) > 0
  √(t/s) ≤ 1+½(t−s)−c(t−1)²/t+(s−1)²/s.
Take the mean 𝔼 over the children (and points) with the weights σ(C)/σ(S): 𝔼s = 𝔼t = 1, 𝔼(s−1)²/s = 𝔼(1/s)−1. Let B_S = (y_S/x_S)^{1/2}; 1/x_S ≤ B_S ≤ A₀^{1/2}/x_S. Multiply by σ(S)B_S:
  cσ(S)B_S𝔼(t−1)²/t ≤ [σ(S)B_S−Σ_Cσ(C)B_C]+A₀^{1/2}[Σ_Cσ(C)/x_C−σ(S)/x_S]
(sums over children and points). Add over S ⊆ S₀: the first brackets give at most σ(S₀)B_{S₀} ≤ A₀^{1/2}μ(S₀), the second ones at most A₀^{1/2}∫_{S₀}α^{−1}dσ = A₀^{1/2}μ(S₀) (a node without children is divided into its points). Finally c_S = σ(S)y_S²𝔼x_C(t−1)² ≤ A₀σ(S)y_S𝔼(t−1)²/t ≤ A₀^{3/2}σ(S)B_S𝔼(t−1)²/t. This proves (2.2) and (b).
(c) By duality: |∫Σh_S\bar h dσ| = |Σ∫h_S\overline{D_Sh}dσ| ≤ (Σ‖h_S‖_α²)^{1/2}(Σ‖D_Sh‖²_{1/α})^{1/2}, and (b) for 1/α. ∎

**2.2. Weights with (A₁).** Let 𝒮₁, 𝒮₂ be countable families of sets of positive finite measure w; two sets of the same family are disjoint or nested, and every set lies in finitely many others of its family. Let s > 1. A weight v > 0 satisfies (A₁^s) if for some c_* > 0
  v ≥ c_*λ_S w-a.e. on S, λ_S = (⟨v^s⟩_S^w)^{1/s}, S ∈ 𝒮₁∪𝒮₂. (2.3)
Then for S ∈ 𝒮₁∪𝒮₂ and Borel sets E ⊂ S
  ⟨v⟩_S⟨1/v⟩_S ≤ 1/c_*, ⟨v⟩_{S′} ≥ c_*⟨v⟩_S if S′ ⊂ S, ∫_Ev dw ≤ c_*^{−1}(w(E)/w(S))^{1−1/s}∫_Sv dw. (2.4)
(For the last one: ∫_Ev ≤ (∫_Sv^s)^{1/s}w(E)^{1−1/s} = λ_Sw(S)(w(E)/w(S))^{1−1/s}.)

**Lemma 2.2.** *Let 1 < s < r, 0 ≤ v₀ ∈ L^r(w), w finite, ε > 0. There is v ≥ v₀+ε with (2.3), c_* = c_*(r,s), and ‖v‖_{L^r(w)} ≤ C(r,s)‖v₀+ε‖_{L^r(w)}.*

*Proof.* Let M be the maximal function over 𝒮₁∪𝒮₂; it is the maximum of two operators that are bounded on L^{r/s}(w) (Doob), so it has a norm B = B(r/s). Put v^s = Σ_{j≥0}(2B)^{−j}M^j((v₀+ε)^s). Then M(v^s) ≤ 2Bv^s and ‖v^s‖_{r/s} ≤ 2‖(v₀+ε)^s‖_{r/s}. ∎

**2.3. Selection of the second weight.** Let 2 < p < ∞, r = (p/2)′ = p/(p−2) = p′/(2−p′), and let σ, w be finite.

**Lemma 2.3.** *Let ℱ be a set of pairs (A,G), 0 ≤ A ∈ L^p(w), 0 ≤ G ∈ L^p(σ), and 𝒢 a set of pairs (A,G), 0 ≤ A ∈ L^{p′}(σ), 0 ≤ G ∈ L^{p′}(w), such that for all finite families and λ_i ≥ 0*
  ‖(Σλ_iA_i²)^{1/2}‖_{L^p(w)} ≤ H‖(Σλ_iG_i²)^{1/2}‖_{L^p(σ)} (ℱ), ‖(Σλ_iA_i²)^{1/2}‖_{L^{p′}(σ)} ≤ H‖(Σλ_iG_i²)^{1/2}‖_{L^{p′}(w)} (𝒢).
*Let v > 0, ‖v‖_{L^r(w)} ≤ c. Then there is u₀ ≥ 0 with ‖u₀‖_{L^r(σ)} ≤ 2 such that for every u ≥ u₀, u > 0,*
  ∫A²v dw ≤ cH²∫G²u dσ for (A,G) ∈ ℱ, ∫A²u^{−1}dσ ≤ cH²∫G²v^{−1}dw for (A,G) ∈ 𝒢. (2.5)

*Proof* (Maurey; Rubio de Francia). B = {u ≥ 0 : ‖u‖_{L^r(σ)} ≤ 1} is convex and weakly compact. It is enough to find u₁ ∈ B for ℱ and u₂ ∈ B for 𝒢; then u₀ = u₁+u₂.
*ℱ.* For finitely many pairs and λ_i ≥ 0, Σλ_i∫A_i²v dw ≤ c‖Σλ_iA_i²‖_{L^{p/2}(w)} ≤ cH²‖Σλ_iG_i²‖_{L^{p/2}(σ)} = cH²max_{u∈B}Σλ_i∫G_i²u dσ. So no λ ≥ 0 separates the compact convex set {(∫A_i²v dw−cH²∫G_i²u dσ)_i : u ∈ B} from the cone {s_i ≤ 0}; hence they meet. The set of the u ∈ B that satisfy one of the inequalities is weakly closed; by compactness there is one u₁ for all pairs.
*𝒢.* For 0 ≤ Φ ∈ L^{p′}(σ), min_{u∈B}∫Φ²u^{−1}dσ = ‖Φ‖²_{L^{p′}(σ)} (0/0 := 0): Hölder's inequality for Φ^{p′} = (Φ²u^{−1})^{p′/2}u^{p′/2} gives ‖Φ‖²_{p′} ≤ ∫Φ²u^{−1}dσ‖u‖_r, with equality for u = Φ^{2−p′}/‖Φ^{2−p′}‖_r. In the same way ‖Ψ‖²_{L^{p′}(w)} ≤ c∫Ψ²v^{−1}dw. Hence for finitely many pairs and λ_i ≥ 0
  min_{u∈B}Σλ_i∫A_i²u^{−1}dσ = ‖(Σλ_iA_i²)^{1/2}‖²_{p′} ≤ H²‖(Σλ_iG_i²)^{1/2}‖²_{L^{p′}(w)} ≤ cH²Σλ_i∫G_i²v^{−1}dw. (2.6)
Let g_i(u) = ∫A_i²u^{−1}dσ−cH²∫G_i²v^{−1}dw (omit pairs with ∫G_i²v^{−1}dw = ∞); g_i: B → (−∞,∞] is convex and weakly lower semicontinuous (Fatou and convexity). Suppose that for some ε > 0 no u ∈ B has g_i(u) ≤ ε for all i. Let B′ = {u ∈ B : all g_i(u) < ∞}; by (2.6) with λ = (1,…,1) there is u′ ∈ B′. The convex sets {s : s_i ≥ g_i(u) for all i, for some u ∈ B′} and {s : s_i ≤ ε for all i} are disjoint, so there are λ_i ≥ 0, Σλ_i = 1, with Σλ_ig_i ≥ ε on B′. Let u_λ be a minimizer in (2.6) and u = (1−η)u_λ+ηu′ ∈ B′. Then Σλ_ig_i(u) ≤ ((1−η)^{−1}−1)cH²Σλ_i∫G_i²v^{−1}dw → 0 (η → 0), a contradiction. So for every ε > 0 there is such a u; by weak compactness also for ε = 0, and for all pairs of 𝒢 at once. ∎

## 3. Grids, trees, good cubes

**3.1. Grids.** By duality (T* has the same type, 𝒜 is symmetric, the tests are exchanged) let p ≥ 2. Fix L = 2^{M₀} and K₀ = [−L/4,L/4)ⁿ. It is enough to bound ⟨T̃f,g⟩ for f ∈ L^p(σ), g ∈ L^{p′}(w) of norm 1 that vanish off K₀, with a constant that does not depend on L. For ω ∈ [0,L/8)ⁿ let Q₀ = ω+[−L/2,L/2)ⁿ, 𝒟₀ = {Q₀}, 𝒟_j the set of the 2^{jn} half-open dyadic subcubes of Q₀ of side 2^{−j}L, 𝒟 = 𝒟^ω = ⋃_{j≥0}𝒟_j. 𝒟′ = 𝒟^{ω′} is a second grid with top cube Q₀′. 𝒟 is used for σ, 𝒟′ for w. For almost all ω, ω′ the boundaries of all these cubes are null sets for σ and w; only such ω, ω′ are used. If S ⊆ P are cubes of the same grid, d(S,P) ≥ 0 is defined by ℓ(P) = 2^{d(S,P)}ℓ(S). ch(P) is the set of the 2ⁿ children, P̂ the parent.

**3.2. The two trees.** For a cube P let P° = {x ∈ P : h(x) < ℓ(P)}; by (1.2) P° = P or P° = P∖{t} for one t. For σ we use the cubes I ∈ 𝒟. For w we use the nodes J°, J ∈ 𝒟′, and singletons {t}: the children of J° are the C°, C ∈ ch(J), and the singletons {t} with t ∈ D∩J, ℓ(J)/2 ≤ ℓ_t < ℓ(J) (at most one); above Q₀′° we put the node Q₀′ with the children Q₀′° and, if there is t ∈ D∩Q₀′ with ℓ_t ≥ L, {t}. Singletons are not divided. With averages ⟨·⟩ with respect to σ, respectively w, put
  Π_jf = Σ_{I∈𝒟_j}⟨f⟩_I1_I, Δ_If = Σ_{C∈ch(I)}⟨f⟩_C1_C−⟨f⟩_I1_I, Π′_jg = Σ_{J∈𝒟′_j}⟨g⟩_{J°}1_{J°}+Σ_{t∈D∩Q₀′,ℓ_t≥2^{−j}L}g(t)1_{{t}},
  Δ′_Jg = Σ_{C∈ch(J)}(⟨g⟩_{C°}−⟨g⟩_{J°})1_{C°}+Σ_t(g(t)−⟨g⟩_{J°})1_{{t}} ({t} a child of J°).
So Π_{j+1}−Π_j = Σ_{I∈𝒟_j}Δ_I, Π′_{j+1}−Π′_j = Σ_{J∈𝒟′_j}Δ′_J; Δ_If and Δ′_Jg have mean zero, and Δ′_Jg lives on J°. If f = 0 off K₀, then Π_jf → f in L^p(σ) (j → ∞), uniformly in ω (for continuous f compare values on small sets; the Π_j are contractions); the same for Π′_jg in L^{p′}(w).

**3.3. Parameters and good cubes.** If p > 2, let r = p/(p−2), s = (1+r)/2; if p = 2, let s = 2. Let
  θ = 1−1/s, B = (2n+1)/θ, N the smallest integer ≥ B, γ′ = 1/(4(n+N+1)), N₁ = N+1−γ′(n+N+1) = N+¾, γ = γ′/(16(N+1)). (3.1)
Let κ ≥ 4 be an integer, U = 2^{−κ/2} ≤ 1/(8√n). A cube J ∈ 𝒟′_{j+κ}, j ≥ 0, that meets K₀ lies in Q₀ (its side is ≤ L/16). It is *good* if for all 1 ≤ i ≤ j its distance to the boundaries of the cubes of 𝒟_i is at least U2^{−γ(j−i)}2^{−i}L. Then J lies in exactly one P_i(J) ∈ 𝒟_i, 0 ≤ i ≤ j; Q(J) := P_j(J), ℓ(Q(J)) = 2^κℓ(J). The cubes of 𝒟′_i with i < κ are called good. The good cubes of 𝒟 are defined in the same way with respect to 𝒟′.
Let ω be uniformly distributed in [0,L/8)ⁿ and J fixed. For given i the probability that J has distance < ϱ to a hyperplane {y_m = ω_m+L/2+2^{−i}Lz}, z ∈ ℤ, is at most 8·2^iL^{−1}(ℓ(J)+2ϱ). Hence
  P(J is not good) ≤ 8nΣ_{i=1}^j2^i(2^{−j−κ}+2U2^{−γ(j−i)−i}) ≤ 8n(2·2^{−κ}+2U/(1−2^{−γ})) =: δ_κ → 0 (κ → ∞). (3.2)
*Separation.* Let J be good, Q(J) ⊊ P ∈ 𝒟, i = d(Q(J),P), and P′ ∈ ch(P) with J ⊂ P′. Then
  dist(J,P∖P′) ≥ ½U2^{−γi}ℓ(P) ≥ 4√nℓ(J). (3.3)

## 4. The weights and the measures μ, ν

In Sections 4-7 the grids 𝒟, 𝒟′ and the function g, ‖g‖_{L^{p′}(w)} = 1, g = 0 off K₀, are fixed. Constants do not depend on them. Let Λ = 𝒜+𝒯̃, X = [−2L,2L]ⁿ; all measures are restricted to X.

**4.1. Choice.** *p > 2.* Let v₀ = |g|^{2−p′}; then ‖v₀‖_{L^r(w)} = 1 and ∫|g|²v₀^{−1}dw = 1. Let v ≥ v₀+ε be the weight of Lemma 2.2 for w and the two families {J ∈ 𝒟′}, {J° : J ∈ 𝒟′}; for small ε > 0, ‖v‖_{L^r(w)} ≤ C. Apply Lemma 2.3 with the following pairs, R running through all cubes in X:
  ℱ: (|T̃1_R|,1_R), (σ(R∖{x})/(ℓ(R)+|x−c_R|)ⁿ,1_R), (1_{h(x)<ℓ(R)}σ(R)/(ℓ(R)+|x−c_R|)ⁿ,1_R); 𝒢: (|T̃*1_R|,1_R), (w(R∖{y})/(ℓ(R)+|y−c_R|)ⁿ,1_R).
By (1.4), (0.2), (1.5) its hypothesis holds with H = CΛ (split a family into its kinds). Let u ≥ u₀+ε be the weight of Lemma 2.2 for σ, u₀ and the family 𝒟; ‖u‖_{L^r(σ)} ≤ C. *p = 2.* Let u = v = 1.
For a Borel set E let u(E) = ∫_Eu dσ, v^{−1}(E) = ∫_Ev^{−1}dw. In all cases we have for all cubes R ⊂ X
  ∫|T̃1_R|²v dw, ∫(σ(R∖{x})/(ℓ(R)+|x−c_R|)ⁿ)²v dw, ∫_{h<ℓ(R)}(σ(R)/(ℓ(R)+|x−c_R|)ⁿ)²v dw ≤ CΛ²u(R); (4.1)
  ∫|T̃*1_R|²u^{−1}dσ, ∫(w(R∖{y})/(ℓ(R)+|y−c_R|)ⁿ)²u^{−1}dσ ≤ CΛ²v^{−1}(R), (4.2)
  ∫|f|²u dσ ≤ C‖f‖²_{L^p(σ)}, ∫|g|²v^{−1}dw ≤ 1. (4.3)
Let R shrink to a point t (T̃1_R → T̃1_{{t}} pointwise, u^{−1} and v^{−1} are bounded; Fatou): (4.1), (4.2) hold with {t} in place of R, |x−t|ⁿ (x ≠ t) in the second integrals.
Let μ = 1_{Q₀}u^{−1}σ, ν = 1_{Q₀′}vw. By (2.4), for I ∈ 𝒟, J ∈ 𝒟′ and E = J or J°,
  u(I)μ(I) ≤ Cσ(I)², ν(E)v^{−1}(E) ≤ Cw(E)². (4.4)

**Lemma 4.1.** (a) ν{x : |x−c_I| ≤ λℓ(I), h(x) < ℓ(I)}μ(I) ≤ C_λΛ²ℓ(I)^{2n} *for I ∈ 𝒟, λ ≥ 1.*
(b) (ν×μ){(x,y) ∈ R×R : x ≠ y} ≤ CΛ²ℓ(R)^{2n} *for all cubes R.*
(c) *For t ∈ Q₀∪Q₀′ and ϱ > 0*
  ν{0 < |x−t| < ϱ}∫_{|y−t|≥ϱ}|y−t|^{−2n}dμ(y)+μ{0 < |y−t| < ϱ}∫_{|x−t|≥ϱ}|x−t|^{−2n}dν(x) ≤ CΛ².

*Proof.* (a) By the third integral in (4.1), σ(I)²ν{…} ≤ C_λΛ²ℓ(I)^{2n}u(I). Multiply by μ(I) and use (4.4).
(b) Let x ∈ R∩Q₀′, y ∈ R∩Q₀, x ≠ y. As |x−y| ≤ 2√nL, there is j ≥ 1 with 4√nl < |x−y| ≤ 8√nl, l = 2^{−j}L. Let x ∈ S′ ∈ 𝒟′_j, y ∈ S ∈ 𝒟_j. Then dist(S′,S) ≥ 2√nl, so on S w(S′∖{·}) = w(S′), and the second integral in (4.2) gives w(S′)²μ(S) ≤ CΛ²l^{2n}v^{−1}(S′); with (4.4) ν(S′)μ(S) ≤ CΛ²l^{2n}. We have l < ℓ(R)/4, and there are at most C(ℓ(R)/l)ⁿ such pairs (S′,S). The sum over l is ≤ CΛ²ℓ(R)^{2n}.
(c) First term: we may assume ϱ ≤ 2√nL. Cover B(t,ϱ)∩Q₀′ by at most C cubes S′ ∈ 𝒟′ of equal side l ≤ ϱ, l ≥ cϱ. If |y−t| ≥ 4√nϱ, then y ∉ S′ and l+|y−c_{S′}| ≤ C|y−t|; so (4.2) and (4.4) give ν(S′)∫_{|y−t|≥4√nϱ}|y−t|^{−2n}dμ ≤ CΛ². For ϱ ≤ |y−t| < 4√nϱ use (b) for the cube with centre t and side 8√nϱ. The second term is estimated in the same way with cubes of 𝒟 and the second integral in (4.1). ∎

**Lemma 4.2 (Hardy's inequality; Muckenhoupt).** *Let t ∈ ℝⁿ, ρ = |·−t|, and B₀² = sup_{ϱ>0}ν{0 < ρ < ϱ}∫_{ρ≥ϱ}ρ^{−2n}dμ < ∞. Then*
  ∫(ρ(y)^{−n}∫_{0<ρ(x)<ρ(y)}|F|dν)²dμ(y) ≤ 4B₀²∫|F|²dν.

*Proof.* Let N(r) = ν{0 < ρ ≤ r}, N₋(r) = ν{0 < ρ < r}, Ψ(r) = ∫_{ρ≥r}ρ^{−2n}dμ, Ψ₊(r) = ∫_{ρ>r}ρ^{−2n}dμ. From a−b ≤ 2√a(√a−√b), a ≥ b ≥ 0, we get ∫_{0<ρ<r}N(ρ)^{−1/2}dν ≤ 2N₋(r)^{1/2} and ∫_{ρ>r}ρ^{−2n}Ψ(ρ)^{−1/2}dμ ≤ 2Ψ₊(r)^{1/2}. So (∫_{0<ρ<r}|F|dν)² ≤ 2N₋(r)^{1/2}∫_{0<ρ<r}|F|²N(ρ)^{1/2}dν. Integrate against ρ(y)^{−2n}dμ(y), r = ρ(y), exchange the integrals and use N₋ ≤ B₀²/Ψ: the left side is at most 2∫|F|²N(ρ)^{1/2}·2B₀Ψ₊(ρ)^{1/2}dν ≤ 4B₀²∫|F|²dν, because N(r)Ψ₊(r) ≤ B₀² (let ϱ ↓ r). ∎

**Lemma 4.3 (tests on nodes).** *For all nodes E of the tree for w, that is E = J°, J ∈ 𝒟′, or E = {t}:* ∫_{Q₀}|T̃*1_E|²u^{−1}dσ ≤ CΛ²v^{−1}(E).

*Proof.* If E = J or E = {t}, this is (4.2). Let E = J∖{t}, t ∈ D∩J. Let 𝒮 be the set of the dyadic subcubes S of J with t ∉ S whose parent contains t; they are disjoint with union E. Let m(x,y) = max(|x−t|,|y−t|) and, for y ≠ t, 𝒮(y) = {S ∈ 𝒮 : S∩B(y,½|y−t|) ≠ ∅}; 𝒮(t) = ∅. If x ∈ S ∈ 𝒮 and |x−y| < ¼m(x,y), then |x−y| < ⅓|y−t|, so S ∈ 𝒮(y). If S ∈ 𝒮(y), then S contains a point at distance ≥ ½|y−t| from t, so ℓ(S) ≥ c|y−t|; hence 𝒮(y) has at most C elements. In T̃*1_E(y)−Σ_{S∈𝒮(y)}T̃*1_S(y) only points x with |x−y| ≥ ¼m(x,y) remain, so
  |T̃*1_E(y)| ≤ Σ_{S∈𝒮(y)}|T̃*1_S(y)|+C∫_{x∈E,x≠y}m(x,y)^{−n}dw(x).
By (4.2) the first sum has in L²(μ) the norm² ≤ CΣ_{S∈𝒮}∫|T̃*1_S|²dμ ≤ CΛ²Σ_Sv^{−1}(S) = CΛ²v^{−1}(E). In the second term dw = F dν, F = v^{−1}1_E, ‖F‖²_{L²(ν)} = v^{−1}(E). For y = t use μ({t})∫_{x≠t}|x−t|^{−2n}dν ≤ CΛ² (the second integral in (4.1) for {t}). For y ≠ t divide into the three parts where x and y lie in the same shell A_i = {2^i ≤ |·−t| < 2^{i+1}} (Hilbert-Schmidt norm ≤ CΛ on each A_i×A_i by Lemma 4.1(b)), where |x−t| < |y−t| and where |x−t| > |y−t| > 0. The last two are bounded by Lemma 4.2 (for the last one: its adjoint, with μ, ν exchanged) and Lemma 4.1(c). ∎

## 5. The core theorem

**5.0. The idea in a dyadic model** (not used later; it shows the two steps without polynomials, goodness and weights). Let 𝒮 be a finite dyadic tree, f_P the averages with respect to σ, D ≥ 0. Leaves ℓ at cubes Q(ℓ) have masses r_ℓ, numbers κ_ℓ and vectors v_ℓ ∈ ℝ^D; for P ∈ 𝒮 a vector μ_P ∈ ℝ^D is given. Let X_ℓ(P) = μ_P·v_ℓ, y^S_ℓ = κ_ℓ+Σ_{S⊇P⊋Q(ℓ)}X_ℓ(P), Vf(ℓ) = κ_ℓf_{Q(ℓ)}+Σ_{P⊋Q(ℓ)}f_PX_ℓ(P).
*If (N)* (μ_P^i)²Σ_{ℓ∈P}2^{d(ℓ,P)}r_ℓ|v_ℓ^i|² ≤ σ(P) *for all P, i ≤ D, and (LT)* Σ_{ℓ∈S}r_ℓ|y^S_ℓ|² ≤ σ(S) *for all S, then* ‖Vf‖_{ℓ²(r)} ≤ C(D)‖f‖_{L²(σ)}.
*Proof by induction on D.* D = 0 is the Carleson embedding theorem. Let D ≥ 1, g_ℓ = v_ℓ^1 ≠ 0 (the other leaves have D−1 coordinates), a_ℓ = g_ℓ²r_ℓ. (A) Let ρ_P = |μ_P^1|(a(P)/σ(P))^{1/2}. By (N), ρ_P² ≤ (𝔼_a[2^{d(ℓ,P)}])^{−1}, so ρ_P ≤ 𝔼_a2^{−d/2} and Σ_{P⊆S}a(P)ρ_P ≤ Ca(S). Stop when the sum of the ρ_P along the path exceeds a large constant: the tops T form a sparse family for a. Between the stops Σρ_P ≤ C on every path; so Σ_{P⊆P₀}ρ_Pσ(P) ≤ Cσ(P₀), and by Cauchy-Schwarz and Carleson f ↦ g_ℓΣ_Pf_Pμ_P^1 is bounded there. Without this part D−1 coordinates remain, and (LT) still holds. So by induction the part V_T of V between T and the next stops is bounded, and |⟨Vf,g1_{S₀}⟩_{loc}| ≤ Σ_TC‖f^{(T)}‖a(T)^{1/2} ≤ C‖f‖a(S₀)^{1/2}, because the f^{(T)} are orthogonal. (B) Write y^S = gn_S+(y^S−gn_S), n_S the a-mean of y^S/g. The first part of V is bounded by the T1 argument; its dual test is (A). For the second part expand (y^S−gn_S)/g into martingale differences with respect to a: this gives an operator of the same type, whose leaves are the pairs (S₁, child c of S₁), with v_c = ⟨v/g⟩_c−⟨v/g⟩_{S₁}; now v_c^1 = 1−1 = 0, (N) and (LT) are inherited, and D has dropped by one. ∎
For the operator T the numbers μ_P^i become Taylor coefficients of T1_{P∖P′}; they depend on the position, which costs a remainder with a large gain (Section 6) and requires the order of the monomials by degree.

**5.1. Setting.** We treat T̃ and T̃* together. *Case (F), from σ to w:* 𝒢 = 𝒟, τ = σ, α = u, P^• = P, b(P) = ν(P°) (P° = {x ∈ P : h(x) < ℓ(P)}). *Case (B), from w to σ:* 𝒢 = 𝒟′, τ = w, α = v^{−1}, P^• = P°, b(P) = μ(P). For P ∈ 𝒢 let α(P) = ∫_{P^•}α dτ and A_P = τ(P^•)/(Λℓ(P)ⁿ). f_P is the average of f over P^• with respect to τ (f_P := f_{P̂} if τ(P^•) = 0), ‖f‖_α² = ∫|f|²α dτ. The following facts are used.
(P1) (2.1) holds for the nodes P^•, with A₀ = A₀(n,p). (P2) Σb(P_i) ≤ b(P) for disjoint P_i ⊂ P in 𝒢. (P3) A_P²b(P) ≤ Cα(P).
(P4) *If S ⊂ S₁ in 𝒢, j = d(S,S₁) ≥ 1 and A_S ≤ 2^{−Bj}A_{S₁}, then A_S²b(S) ≤ C2^{−j}α(S).*
(P5) For P ∈ 𝒢 and P′ ∈ ch(P) there is given a function F_{P,P′} on {x ∈ P′ : dist(x,P∖P′) > 0} with
  |∂^kF_{P,P′}(x)| ≤ CA_Pℓ(P)ⁿdist(x,P∖P′)^{−n−|k|}, 1 ≤ |k| ≤ N+1. (5.1)
*Proof of (P1)-(P4).* (P1) is (2.4), (P2) is clear. *Case (F).* (P3) is the third integral in (4.1). (P4): α(S) = ⟨u⟩_Sσ(S), and ⟨u⟩_S ≥ c⟨u⟩_{S₁} by (2.4); so A_S²b(S)/α(S) = A_Sν(S°)/(Λℓ(S)ⁿ⟨u⟩_S) ≤ C2^{−Bj}2^{nj}A_{S₁}ν(S₁°)/(Λℓ(S₁)ⁿ⟨u⟩_{S₁}) = C2^{−(B−n)j}A_{S₁}²b(S₁)/α(S₁) ≤ C2^{−j} by (P3).
*Case (B).* By the Cauchy-Schwarz inequality w(P°)² ≤ ν(P°)v^{−1}(P°), so A_P²b(P) ≤ α(P)ν(P°)μ(P)/(Λ²ℓ(P)^{2n}). Cover P∩Q₀ by at most 2ⁿ cubes I ∈ 𝒟 of side ℓ(P) and apply Lemma 4.1(a): ν(P°)μ(P) ≤ CΛ²ℓ(P)^{2n}. This is (P3). (P4): now w(S°)/w(S₁°) ≤ 2^{−(B+n)j}, so by (2.4) ν(S°) ≤ C2^{−θ(B+n)j}ν(S₁°), and A_S²b(S) ≤ Cα(S)2^{−θ(B+n)j}ν(S₁°)μ(S₁)2^{2nj}/(Λ²ℓ(S₁)^{2n}) ≤ C2^{(2n−θB)j}α(S) = C2^{−j}α(S). ∎

**5.2. Functionals on polynomials.** Let k₁, k₂, …, k_D be the multi-indices with 1 ≤ |k| ≤ N, ordered so that |k_i| does not decrease. 𝒬*_m (0 ≤ m ≤ D) is the space of the linear functionals v on the polynomials of degree ≤ N with v(1) = 0 and v(x^{k_i}) = 0 for i ≤ m; 𝒬*_D = {0}. For a cube S put ‖v‖_S = max_{1≤|k|≤N}ℓ(S)^{−|k|}|v((x−c_S)^k)|. By the binomial formula and v(1) = 0:
  ‖v‖_P ≤ C2^{−d(S,P)}‖v‖_S for S ⊂ P; |v(q)| ≤ C‖v‖_S max_{1≤|k|≤N}ℓ(S)^{|k|}|∂^kq(c)| for c ∈ S and polynomials q; (5.2)
  v ∈ 𝒬*_m, e = k_{m+1}: v((x−c)^e) = v(x^e) for all c, so |v(x^e)| ≤ ℓ(S)^{|e|}‖v‖_S for all S. (5.3)
Let S ⊊ P be cubes of 𝒢 and P[S] the child of P that contains S. The pair (S,P) is *inside* if dist(S,P∖P[S]) ≥ 2^{−γ′d(S,P)}ℓ(P). Then let p_{P,S} be the Taylor polynomial of degree N of F_{P,P[S]} at c_S; for the other pairs p_{P,S} := 0. If (S,P) is inside, d = d(S,P), (5.1) gives on S
  ℓ(S)^{|k|}|∂^kF_{P,P[S]}| ≤ CA_P2^{−d(|k|−γ′(n+|k|))}, that is ≤ CA_P2^{−d/2} (1 ≤ |k| ≤ N+1) and ≤ CA_P2^{−N₁d} (|k| = N+1). (5.4)
If S₁ ⊂ S, then also (S₁,P) is inside, and by Taylor's formula for ∂^kF_{P,P[S]} at c_S and (5.2) with c = c_{S₁}
  |v(p_{P,S₁}−p_{P,S})| ≤ C‖v‖_SA_P2^{−N₁d(S,P)}. (5.5)
For S₁ ∈ 𝒢 let λ(S₁) ≥ 0 be the maximum of 0 and of the numbers (γ′/γ)d(S,P)−d(S₁,P), S₁ ⊆ S ⊊ P, (S,P) not inside.

**5.3. The class.** A *stopped tree* 𝒮 ⊂ 𝒢 with top T consists of all cubes S ∈ 𝒢, S ⊆ T, that are not strictly contained in one of certain disjoint cubes; it is assumed to be finite. If S ∈ 𝒮 and S ⊆ P ⊆ T, then P ∈ 𝒮.

*Definition.* Let 0 ≤ m ≤ D, K ≥ 1. 𝒞_m(K,𝒮) is the set of the following data: a finite set 𝓛 of *leaves*; for each leaf ℓ a location Q(ℓ) ∈ 𝒮, a mass r_ℓ > 0, a functional v_ℓ ∈ 𝒬*_m, a number κ_ℓ, and numbers X^r_ℓ(P), P ∈ 𝒮, P ⊋ Q(ℓ). We write ℓ ∈ S for Q(ℓ) ⊆ S, d(ℓ,S) = d(Q(ℓ),S), and
  X_ℓ(P) = v_ℓ(p_{P,Q(ℓ)})+X^r_ℓ(P), y^S_ℓ = κ_ℓ+Σ_{S⊇P⊋Q(ℓ)}X_ℓ(P) (S ∈ 𝒮, ℓ ∈ S).
Conditions, for all S ∈ 𝒮, and in (K2) for all P ∈ 𝒮 with S ⊊ P and i ≥ d(S,P):
  (K1) Σ_{ℓ∈S}2^{d(ℓ,S)}r_ℓ‖v_ℓ‖_S² ≤ K2^{−λ(S)}b(S); (K2) Σ_{ℓ∈S,d(ℓ,P)=i}r_ℓ|X^r_ℓ(P)|² ≤ K2^{−2N₁i}A_P²b(S); (K3) Σ_{ℓ∈S}r_ℓ|y^S_ℓ|² ≤ Kα(S).
The operator is
  Vf(ℓ) = κ_ℓf_{Q(ℓ)}+Σ_{P⊋Q(ℓ)}f_PX_ℓ(P) = Σ_{S⊇Q(ℓ)}δ_Sy^S_ℓ, δ_S = f_S−f_{Ŝ} (S ≠ T), δ_T = f_T.

> **Theorem 3.** ‖Vf‖_{ℓ²(r)} = (Σ_ℓr_ℓ|Vf(ℓ)|²)^{1/2} ≤ C(K)‖f‖_α for all data in 𝒞_m(K,𝒮), 0 ≤ m ≤ D, and all stopped trees 𝒮. C(K) depends only on K, n, p and the C_j.

The proof is by induction from m = D down to m = 0. The case m = D (v_ℓ = 0) is Section 6. Now let m < D, e = k_{m+1}, and suppose that the theorem holds for m+1 and all K. A subset of the leaves again satisfies (K1)-(K3). The leaves with v_ℓ(x^e) = 0 belong to 𝒞_{m+1}(K,𝒮). So we may assume g_ℓ := v_ℓ(x^e) ≠ 0 for all ℓ. Let a_ℓ = |g_ℓ|²r_ℓ, a(S) = Σ_{ℓ∈S}a_ℓ.

**Lemma 5.1 (recentering).** *Let the data be in 𝒞_m(K,𝒮), let v′_ℓ be functionals on polynomials, v′_ℓ(1) = 0, ‖v′_ℓ‖_S ≤ C‖v_ℓ‖_S for S ⊇ Q(ℓ), and S₁ ⊊ P in 𝒮, i = d(S₁,P). Then*
  Σ_{ℓ∈S₁}r_ℓ|v′_ℓ(p_{P,Q(ℓ)}−p_{P,S₁})|² ≤ C(K)2^{−2N₁i}A_P²b(S₁).

*Proof.* If (S₁,P) is inside, use (5.5) with S = S₁ and (K1): the sum is ≤ C2^{−2N₁i}A_P²Σ_{ℓ∈S₁}r_ℓ‖v_ℓ‖²_{S₁}. If (S₁,P) is not inside, then p_{P,S₁} = 0. Let Q ⊆ S₁, i′ = d(Q,P) ≥ i. By (5.2) and (5.4) |v′_ℓ(p_{P,Q})| ≤ C‖v_ℓ‖_QA_P2^{−i′/2} for Q(ℓ) = Q, and by (K1) for Q, where λ(Q) ≥ (γ′/γ)i−i′, Σ_{Q(ℓ)=Q}r_ℓ‖v_ℓ‖_Q² ≤ K2^{−λ(Q)}b(Q). So the sum is at most CKA_P²b(S₁)Σ_{i′≥i}2^{−max(i′,(γ′/γ)i)} ≤ CKA_P²b(S₁)(2+(γ′/γ)i)2^{−(γ′/γ)i}, and γ′/γ = 16(N+1) > 4N₁. ∎

**5.4. Step A: the dual test with g.** Let β_S = Σ_{ℓ∈S}r_ℓy^S_ℓḡ_ℓ. By (K3) |β_S|² ≤ Kα(S)a(S). *Claim:* for all S₀ ∈ 𝒮 and all f
  |Σ_{S∈𝒮,S⊊S₀}δ_Sβ_S| ≤ C(K)‖f‖_αa(S₀)^{1/2}. (5.6)
*The numbers ρ_P.* For ℓ ∈ P, Q = Q(ℓ) ≠ P, let m_P(ℓ) = ∂^eF_{P,P[Q]}(c_Q)/e! if (Q,P) is inside and m_P(ℓ) = 0 otherwise. By (5.1) |m_P(ℓ)| ≤ CA_Pℓ(P)^{−|e|}2^{γ′(n+N)d(ℓ,P)}, and 2γ′(n+N) ≤ ½. Let ρ_P ≥ 0, ρ_P²α(P) = Σ_{ℓ∈P}|m_P(ℓ)|²a_ℓ (ρ_P = 0 if α(P) = 0; then A_P = 0). By (5.3), (K1), (P3), Σ_{ℓ∈P}2^{d(ℓ,P)}a_ℓ ≤ ℓ(P)^{2|e|}Kb(P), and A_P²b(P) ≤ Cα(P). Hence
  ρ_P² ≤ C(K)Σ_{ℓ∈P}2^{d(ℓ,P)/2}a_ℓ/Σ_{ℓ∈P}2^{d(ℓ,P)}a_ℓ ≤ C(K)(𝔼2^{d(ℓ,P)})^{−1/2} ≤ C(K)(𝔼2^{−d(ℓ,P)/4})²,
𝔼 the mean over ℓ ∈ P with the weights a_ℓ (Cauchy-Schwarz and Jensen). So ρ_P ≤ C₂ and a(P)ρ_P ≤ C₂′Σ_{ℓ∈P}2^{−d(ℓ,P)/4}a_ℓ; summation over the P ⊆ S that contain ℓ gives, with a suitable C₂ = C₂(K),
  Σ_{P∈𝒮,P⊆S}a(P)ρ_P ≤ C₂a(S), S ∈ 𝒮. (5.7)
*Stopping cubes.* For T ∈ 𝒮 let st(T) be the set of the maximal S ∈ 𝒮, S ⊊ T, with Σ_{T⊇P⊋S}ρ_P > 2C₂. By (5.7) Σ_{S∈st(T)}a(S) ≤ a(T)/2. Let 𝒯 = {S₀}∪st(S₀)∪⋃_{T∈st(S₀)}st(T)∪…; so Σ_{T∈𝒯}a(T) ≤ 2a(S₀). Let Reg(T) be the set of the S ∈ 𝒮, S ⊆ T, that lie in no cube of st(T), and 𝒮_T = Reg(T)∪st(T), a stopped tree. On every chain in Reg(T) the sum of the ρ_P is at most 3C₂. Every S ∈ 𝒮, S ⊊ S₀, belongs to exactly one of the sets 𝒮_T∖{T}, T ∈ 𝒯.
For ℓ ∈ T let Q″(ℓ) be the smallest cube of 𝒮_T that contains Q(ℓ), and
  V_Tf(ℓ) = Σ_{S∈𝒮_T,S⊇Q″(ℓ)}(f_S−f_{Ŝ})y^S_ℓ = y^{Q″}_ℓf_{Q″}+Σ_{T⊇P⊋Q″}f_PX_ℓ(P) (f_{T̂} := 0). (5.8)
*We show* ‖V_Tf‖_{ℓ²(r)} ≤ C(K)‖f1_{T^•}‖_α *for all f.* (5.9)
Then (5.6) follows: let f^{(T)} = ΣD_Pf over the P ∈ Reg(T) that have children in 𝒮. Then (f^{(T)})_S = f_S−f_T for S ∈ 𝒮_T, so the left side of (5.6) is |Σ_{T∈𝒯}Σ_{ℓ∈T}r_ℓV_Tf^{(T)}(ℓ)ḡ_ℓ| ≤ C(K)Σ_T‖f^{(T)}‖_αa(T)^{1/2} ≤ C(K)(Σ_T‖f^{(T)}‖_α²)^{1/2}(2a(S₀))^{1/2}, and Σ_T‖f^{(T)}‖_α² ≤ CΣ_P‖D_Pf‖_α² ≤ C‖f‖_α² by Lemma 2.1(b), (c).

*Proof of (5.9).* Let E_Tf(ℓ) = g_ℓΣ_{T⊇P⊋Q″(ℓ)}f_Pm_P(ℓ); here P ∈ Reg(T). By the Cauchy-Schwarz inequality with the weights ρ_P
  Σ_{ℓ∈T}r_ℓ|E_Tf(ℓ)|² ≤ Σ_ℓa_ℓ(Σ_Pρ_P)(Σ_P|f_P|²|m_P(ℓ)|²ρ_P^{−1}) ≤ 3C₂Σ_{P∈Reg(T)}|f_P|²ρ_Pα(P).
For P₀ ∈ 𝒮, Σ_{P∈Reg(T),P⊆P₀}ρ_Pα(P) = ∫_{P₀^•}(Σ_{P∈Reg(T),P⊆P₀,x∈P^•}ρ_P)α dτ ≤ 3C₂α(P₀). So Lemma 2.1(d) gives ‖E_Tf‖_{ℓ²(r)} ≤ C(K)‖f1_{T^•}‖_α. The same computation with f_P = 1 for P ⊆ S, f_P = 0 for P ⊋ S gives
  Σ_{ℓ∈S}r_ℓ|g_ℓΣ_{S⊇P⊋Q″(ℓ)}m_P(ℓ)|² ≤ C(K)α(S), S ∈ 𝒮_T. (5.10)
Let v′_ℓ(q) = v_ℓ(q)−g_ℓ∂^eq(c_{Q(ℓ)})/e!. Since ∂^ex^{k_i} = 0 for i ≤ m, v′_ℓ ∈ 𝒬*_{m+1}; by (5.3) ‖v′_ℓ‖_S ≤ C‖v_ℓ‖_S for S ⊇ Q(ℓ). We have X_ℓ(P)−g_ℓm_P(ℓ) = v′_ℓ(p_{P,Q(ℓ)})+X^r_ℓ(P). So V_T−E_T is the operator of the data
  (location Q″(ℓ), mass r_ℓ, functional v′_ℓ, number y^{Q″}_ℓ, X′_ℓ(P) = X^r_ℓ(P)+v′_ℓ(p_{P,Q(ℓ)}−p_{P,Q″(ℓ)})), ℓ ∈ T, on 𝒮_T.
*They belong to 𝒞_{m+1}(C(K),𝒮_T).* (K1) is clear, because d(Q″(ℓ),S) ≤ d(ℓ,S). (K2): for the first part of X′_ℓ(P) sum (K2) over i′ ≥ i; for the second part use Lemma 5.1 for the cubes S₁ = Q″(ℓ) ⊆ S with d(S₁,P) = i, and (P2). (K3): the new function is y^S_ℓ−g_ℓΣ_{S⊇P⊋Q″(ℓ)}m_P(ℓ); use (K3) and (5.10). By the induction hypothesis V_T−E_T is bounded, and (5.9) follows.

**5.5. Step B: change of the base.** For a function φ on the leaves and a set c of leaves let a(c) = Σ_{ℓ∈c}a_ℓ, ⟨φ⟩_c = a(c)^{−1}Σ_{ℓ∈c}a_ℓφ_ℓ (S ∈ 𝒮 is also used for the set {ℓ : ℓ ∈ S}). Let n_S = ⟨y^S/g⟩_S = β_S/a(S), and V = V₁+V₂,
  V₁f(ℓ) = g_ℓΣ_{S∋ℓ}δ_Sn_S, V₂f(ℓ) = Σ_{S∋ℓ}δ_S(y^S_ℓ−g_ℓn_S).
*V₂.* For S₁ ∈ 𝒮 with a(S₁) > 0 the *parts* c of S₁ are the sets {ℓ ∈ C}, C ∈ ch(S₁)∩𝒮, a(C) > 0, and {ℓ}, Q(ℓ) = S₁. For ℓ ∈ S the function y^S/g−n_S is, at ℓ, the sum of ⟨y^S/g⟩_c−⟨y^S/g⟩_{S₁} over all S₁ ⊆ S and all parts c ∋ ℓ of S₁. Hence V₂f(ℓ) = g_ℓΣ_{c∋ℓ}V^♮f(c), V^♮f(c) = Σ_{S⊇S₁}δ_S(⟨y^S/g⟩_c−⟨y^S/g⟩_{S₁}). For fixed S₁ the function ΣV^♮f(c)1_c is constant on the parts of S₁ and has a-mean zero on S₁; so by orthogonality in ℓ²(a)
  ‖V₂f‖²_{ℓ²(r)} = Σ_ca(c)|V^♮f(c)|².
V^♮ is the operator of the following data: the leaves are the parts c; the part c of S₁ has the location Q(c) = S₁, the mass a(c), v_c = ⟨v/g⟩_c−⟨v/g⟩_{S₁}, κ_c = ⟨y^{S₁}/g⟩_c−⟨y^{S₁}/g⟩_{S₁}, and X_c(P) = ⟨X(P)/g⟩_c−⟨X(P)/g⟩_{S₁} = v_c(p_{P,S₁})+X^r_c(P), P ⊋ S₁. (Use y^S_ℓ = y^{S₁}_ℓ+Σ_{S⊇P⊋S₁}X_ℓ(P) for ℓ ∈ S₁.) *These data belong to 𝒞_{m+1}(C(K),𝒮):*
v_c(x^{k_i}) = 0 for i ≤ m, and v_c(x^e) = 1−1 = 0. For every family of numbers φ_ℓ ≥ 0 or functionals
  Σ_{c part of S₁}a(c)|⟨φ/g⟩_c−⟨φ/g⟩_{S₁}|² ≤ 4Σ_{ℓ∈S₁}r_ℓ|φ_ℓ|². (5.11)
(K1): by (5.11) with the norm ‖·‖_S, the sum over the c with d(Q(c),S) = i is ≤ 4Σ_{ℓ∈S,d(ℓ,S)≥i}r_ℓ‖v_ℓ‖_S²; multiply by 2^i, sum over i, and use (K1). (K2): X^r_c(P) is the difference of the means of φ_ℓ/g_ℓ, φ_ℓ = X^r_ℓ(P)+v_ℓ(p_{P,Q(ℓ)}−p_{P,S₁}). By (5.11), (K2) for S₁ (summed over i′ ≥ i = d(S₁,P)) and Lemma 5.1, Σ_ca(c)|X^r_c(P)|² ≤ C(K)2^{−2N₁i}A_P²b(S₁), c a part of S₁; sum over the S₁ ⊆ S. (K3): y^S_c = ⟨y^S/g⟩_c−⟨y^S/g⟩_{S₁}, and Σ_{Q(c)⊆S}a(c)|y^S_c|² = Σ_{ℓ∈S}r_ℓ|y^S_ℓ−g_ℓn_S|² ≤ Kα(S).
By the induction hypothesis ‖V₂f‖_{ℓ²(r)} ≤ C(K)‖f‖_α.

*V₁.* Let φ ∈ ℓ²(a), φ_S = ⟨φ⟩_S (φ_S := φ_{Ŝ} if a(S) = 0; then β_S = 0). Then Σ_ℓr_ℓV₁f(ℓ)\overline{φ_ℓg_ℓ} = Σ_Sδ_Sβ_S\bar φ_S, and we must bound this by C(K)‖f‖_α‖φ‖_{ℓ²(a)}. For S = T: |f_Tβ_Tφ_T| ≤ K^{1/2}|f_T|α(T)^{1/2}a(T)^{1/2}|φ_T|, use Lemma 2.1(a). The other terms are Σ_PΣ_{S∈ch(P)}δ_Sβ_S(\bar φ_S−\bar φ_P)+Σ_P\bar φ_PB_P(f), B_P(f) = Σ_{S∈ch(P)}δ_Sβ_S. The first double sum is at most
  (Σ_{S≠T}α(S)|δ_S|²)^{1/2}(Σ_{S≠T}|β_S|²α(S)^{−1}|φ_S−φ_{Ŝ}|²)^{1/2} ≤ C‖f‖_α(KΣ_{S≠T}a(S)|φ_S−φ_{Ŝ}|²)^{1/2} ≤ C(K)‖f‖_α‖φ‖_{ℓ²(a)}
by Lemma 2.1(b). B_P(f) depends only on D_Pf. Let θ_P be the least constant with |B_P(f)| ≤ θ_P‖D_Pf‖_α, and choose h_P = D_Ph_P with ‖h_P‖_α ≤ 1, B_P(h_P) ≥ θ_P/2. For S₀ ∈ 𝒮 and f = Σ_{P⊆S₀}θ_Ph_P, (5.6) and Lemma 2.1(c) give
  ½Σ_{P⊆S₀}θ_P² ≤ Σ_{P⊆S₀}B_P(f) = Σ_{S⊊S₀}δ_Sβ_S ≤ C(K)‖f‖_αa(S₀)^{1/2} ≤ C(K)(Σ_{P⊆S₀}θ_P²)^{1/2}a(S₀)^{1/2}.
So Σ_{P⊆S₀}θ_P² ≤ C(K)a(S₀), and by Lemma 2.1(d) for the measure a (weight 1) and Lemma 2.1(b)
  |Σ_P\bar φ_PB_P(f)| ≤ (Σ_P|φ_P|²θ_P²)^{1/2}(Σ_P‖D_Pf‖_α²)^{1/2} ≤ C(K)‖φ‖_{ℓ²(a)}‖f‖_α.
This proves Theorem 3 for m, given Section 6. ∎

## 6. The base case m = D

Now v_ℓ = 0, X_ℓ(P) = X^r_ℓ(P). A cube S ∈ 𝒮 is *heavy* if A_S ≥ 2^{−Bd(S,P)}A_P for all P ∈ 𝒮, P ⊋ S. T is heavy. S_* is the smallest heavy cube that contains S, j(S) = d(S,S_*). If S is not heavy (*light*), then
  A_S < 2^{−Bj(S)}A_{S_*}, hence A_S²b(S) ≤ C2^{−j(S)}α(S). (6.1)
Indeed there is P₁ ⊋ S with A_S < 2^{−Bd(S,P₁)}A_{P₁}; if P₁ ⊊ S_*, then P₁ is light, and we repeat this with P₁; after finitely many steps A_S < 2^{−Bd(S,P)}A_P with P ⊇ S_*, and A_P ≤ 2^{Bd(S_*,P)}A_{S_*}. The second claim is (P4).
We use (6.2): *for t ≥ 1,* Σ_{P∈𝒮}|f_P−f_{P^{(t)}}|²α(P) ≤ Ct²‖f‖_α² (P^{(t)} the ancestor with d(P,P^{(t)}) = t, if it lies in 𝒮), because |f_P−f_{P^{(t)}}| ≤ Σ_{i<t}|δ_{P^{(i)}}|, Σ_P|δ_{P^{(i)}}|²α(P) ≤ Σ_S|δ_S|²α(S), and Lemma 2.1(b).
Let Q = Q(ℓ) and split Vf(ℓ) = [κ_ℓ(f_Q−f_{Q_*})]+[Σ_{P⊋Q}(f_P−f_{P_*})X_ℓ(P)]+[κ_ℓf_{Q_*}+Σ_{P⊋Q}f_{P_*}X_ℓ(P)] = I+II+III.

*II.* For i, t ≥ 1 the terms with d(ℓ,P) = i, j(P) = t have the square sum ≤ Σ_{j(P)=t}|f_P−f_{P^{(t)}}|²K2^{−2N₁i}A_P²b(P) ≤ C(K)2^{−2N₁i−t}t²‖f‖_α², by (K2) for the children of P, (P2), (6.1), (6.2). Sum the square roots over i and t.

*I.* Let R be light with heavy parent, and ℒ_R the set of the S ∈ 𝒮, S ⊆ R, such that all cubes between S and R are light; then S_* = R̂ for S ∈ ℒ_R, and every light cube lies in exactly one ℒ_R. Let c_Q = Σ_{Q(ℓ)=Q}r_ℓ|κ_ℓ|². For S ∈ ℒ_R
  Σ_{Q∈ℒ_R,Q⊆S}c_Q ≤ C(K)α(S). (6.3)
Indeed κ_ℓ = y^S_ℓ−Σ_{S⊇P⊋Q}X_ℓ(P). For y^S use (K3). For fixed i = d(ℓ,P) the second part has the square sum ≤ Σ_{P∈ℒ_R,P⊆S}K2^{−2N₁i}A_P²b(P) ≤ C(K)2^{−2N₁i}Σ_{P∈ℒ_R,P⊆S}2^{−j(P)}α(P) ≤ C(K)2^{−2N₁i}α(S), since the P with d(P,S) = t contribute at most 2^{−t}α(S). Let f^R = δ_R1_{R^•}+ΣD_Pf, the sum over the P ∈ ℒ_R that have children in 𝒮. Then (f^R)_Q = f_Q−f_{R̂} for Q ∈ ℒ_R, and by (6.3) and Lemma 2.1(d), (c) the leaves with Q(ℓ) ∈ ℒ_R contribute at most C(K)‖f^R‖_α² ≤ C(K)(|δ_R|²α(R)+Σ_{P∈ℒ_R}‖D_Pf‖_α²). The sum over R is ≤ C(K)‖f‖_α² by Lemma 2.1(b).

*III.* III = y^T_ℓf_{Q_*}+Σ_{P⊋Q}(f_{P_*}−f_{Q_*})X_ℓ(P), and P_* = Q_* unless P ⊋ Q_*. *First term:* for heavy G₀ and ℓ ∈ G₀, y^T_ℓ = y^{G₀}_ℓ+Σ_{P⊋G₀}X_ℓ(P), and by (K2) and heaviness, with i = d(G₀,P), Σ_{ℓ∈G₀}r_ℓ|X_ℓ(P)|² ≤ CK2^{−2N₁i}A_P²b(G₀) ≤ CK2^{−2(N₁−B)i}A_{G₀}²b(G₀) ≤ C(K)2^{−2(N₁−B)i}α(G₀). As N₁−B ≥ ¾, Σ_{ℓ∈G₀}r_ℓ|y^T_ℓ|² ≤ C(K)α(G₀). The heavy cubes form a tree of nodes G^•; so Lemma 2.1(d) bounds the first term. *Second term:* |f_{P_*}−f_{Q_*}| ≤ |f_P−f_{Q_*}|+|f_P−f_{P_*}|. The part with |f_P−f_{P_*}| is estimated like II. For the other part let G = Q_* be heavy, P = G^{(i)}, i ≥ 1, t = d(Q,G) ≥ 0: by (K2) (for S = G) and heaviness the square sum for fixed i, t is ≤ Σ_G|f_{G^{(i)}}−f_G|²K2^{−2N₁(i+t)}A_P²b(G) ≤ C(K)2^{−2(N₁−B)i−2N₁t}Σ_G|f_{G^{(i)}}−f_G|²α(G) ≤ C(K)2^{−2(N₁−B)i−2N₁t}i²‖f‖_α². Sum the square roots over i and t. ∎

## 7. The main sums

M ≥ 1 is an integer, l_k = 2^{−k}L. C_κ may also depend on κ. ‖f‖_u² = ∫_{Q₀}|f|²u dσ, ‖g‖²_{1/v} = ∫_{Q₀′}|g|²v^{−1}dw.

**Proposition 7.1.** *For all f, g*
  Σ_{j≤M}Σ{‖Δ′_JT̃Π_jf‖²_{L²(ν)} : J ∈ 𝒟′_{j+κ} good, J∩K₀ ≠ ∅} ≤ C_κΛ²‖f‖_u², (7.1)
  Σ_{j≤M}Σ{‖Δ_IT̃*Π′_jg‖²_{L²(μ)} : I ∈ 𝒟_{j+κ} good, I∩K₀ ≠ ∅} ≤ C_κΛ²‖g‖²_{1/v}. (7.2)

**7.1. Coefficients.** Let h_1, …, h_d (d ≤ 2^{n+1}) be an orthonormal basis of the range of Δ′_J in L²(ν), and h̃_i = Δ′_J(v\bar h_i). As Δ′_J is an orthogonal projection of L²(w), ∫Δ′_Jφ \bar h_idν = ∫φh̃_idw, so ‖Δ′_Jφ‖²_{L²(ν)} = Σ_i|∫φh̃_idw|². The functions h̃_i live on J°, have mean zero, and by Lemma 2.1(b) (weight v^{−1}) ‖h̃_i‖_{1/v} ≤ C‖v\bar h_i‖_{1/v} = C. Hence
  ∫|h̃_i|dw ≤ Cν(J°)^{1/2}. (7.3)
In the same way ‖Δ_Iφ‖²_{L²(μ)} = Σ_i|∫φh̃_idσ|² with functions h̃_i on I with mean zero and ∫|h̃_i|dσ ≤ Cμ(I)^{1/2}.

**7.2. Proof of (7.1).** Let d₀ = Π₀f, d_k = (Π_k−Π_{k−1})f. For J as in (7.1) and Q(J) = P_j(J)
  T̃Π_jf = Σ_{k=0}^jT̃(1_{P_k(J)}d_k)+Σ_{k=1}^jT̃(1_{Q₀∖P_k(J)}d_k), d_k = δ_{P_k(J)} on P_k(J). (7.4)
*First sum.* Its image under Δ′_J has the coefficients ΛΣ_{S⊇Q(J)}δ_Sy^S_ℓ = ΛVf(ℓ) for the following data in case (F), 𝒮 = 𝒟₀∪…∪𝒟_M: the leaves are the pairs ℓ = (J,i), Q(ℓ) = Q(J), r_ℓ = 1,
  v_ℓ(q) = ∫qh̃_idw, y^S_ℓ = Λ^{−1}∫T̃1_Sh̃_idw, κ_ℓ = y^{Q(J)}_ℓ, F_{P,P′}(x) = Λ^{−1}∫_{P∖P′}k(x,y)dσ(y), X_ℓ(P) = y^P_ℓ−y^{P[Q]}_ℓ = ∫F_{P,P[Q]}h̃_idw (Q = Q(J)).
In the last equation k̃ = k was used: by (3.3) |x−y| ≥ 4√nℓ(J) > h(x) for x ∈ J°, y ∈ P∖P[Q]. (5.1) holds because |D_x^jk| ≤ C_j|x−y|^{−n−j}. *We show that the data belong to 𝒞₀(C_κ,𝒮).*
(K3): by Lemma 2.1(b) (weight v) and (4.1) Σ_{ℓ∈S}|y^S_ℓ|² ≤ Λ^{−2}Σ_J‖Δ′_JT̃1_S‖²_{L²(ν)} ≤ CΛ^{−2}‖T̃1_S‖²_{L²(ν)} ≤ Cu(S).
(K1): for S ⊇ Q(J), v_ℓ((x−c_S)^k) = ∫[(x−c_S)^k−(c_J−c_S)^k]h̃_idw, so by (7.3) ‖v_ℓ‖_S ≤ C2^{−d(ℓ,S)}ν(J°)^{1/2}. For J ⊂ S with fixed d(ℓ,S) the J° are disjoint subsets of {x ∈ S : h(x) < ℓ(S)}. So Σ_{ℓ∈S}2^{d(ℓ,S)}‖v_ℓ‖_S² ≤ CΣ_{i≥D_S}2^{−i}b(S) ≤ C2^{−D_S}b(S), D_S = min_{ℓ∈S}d(ℓ,S). It remains to see that D_S ≥ λ(S)−C_κ. Let S ⊆ S′ ⊊ P, (S′,P) not inside, d = d(S′,P), and Q(J) ⊆ S. Then dist(J,P∖P[S′]) ≤ diam S′+2^{−γ′d}ℓ(P) ≤ C2^{−γ′d}ℓ(P), and by (3.3) it is ≥ ½U2^{−γd(ℓ,P)}ℓ(P). So d(ℓ,P) ≥ (γ′/γ)d−C_κ and d(ℓ,S) ≥ (γ′/γ)d−d(S,P)−C_κ.
(K2): X^r_ℓ(P) = ∫(F_{P,P[Q]}−p_{P,Q})h̃_idw. Let i′ = d(Q,P). If (Q,P) is inside, then |F−p_{P,Q}| ≤ CA_P2^{−N₁i′} on Q by Taylor's formula and (5.4). If not, then i′ ≤ C_κ, because dist(Q,P∖P[Q]) ≥ (½U2^{−γi′}−√n2^{−i′})ℓ(P) by (3.3) and γ < γ′ < 1; then |F−F(c_J)| ≤ Cℓ(J)sup_J|∇F| ≤ C_κA_P ≤ C_κ′A_P2^{−N₁i′} on J by (5.1), (3.3), and h̃_i has mean zero. In both cases |X^r_ℓ(P)| ≤ C_κA_P2^{−N₁i′}ν(J°)^{1/2}; sum over the disjoint J ⊂ S.
So Theorem 3 bounds the first sum in (7.4) by C_κΛ‖f‖_u.
*Second sum.* Let 1 ≤ k ≤ j, E = Q₀∖P_k(J), P = P_k(J). By goodness |x−y| ≥ R = U2^{−γ(j−k)}l_k ≥ 4√nℓ(J) for x ∈ J, y ∈ E; so again k̃ = k, and since h̃_i has mean zero
  |∫T̃(1_Ed_k)h̃_idw| ≤ Cν(J°)^{1/2}ℓ(J)∫_E|c_J−y|^{−n−1}|d_k(y)|dσ(y) ≤ C_κν(J°)^{1/2}2^{−(j−k)/2}l_k∫(l_k+|c_P−y|)^{−n−1}|d_k(y)|dσ(y),
because |c_J−y| ≥ (R/2l_k)(l_k+|c_J−y|), ℓ(J) = 2^{−κ−(j−k)}l_k and γ(n+1) ≤ ½. Square, sum over the J ⊂ P (ΣJ° ⊂ P°), and over P ∈ 𝒟_k:
  Σ_{J∈𝒟′_{j+κ}}Σ_i|…|² ≤ C_κ2^{−(j−k)}Σ_{P∈𝒟_k}ν(P°)(l_k∫(l_k+|c_P−y|)^{−n−1}|d_k|dσ)² ≤ C_κ2^{−(j−k)}Λ²‖d_k‖_u². (7.5)
*Proof of the last inequality.* The part of the integral with 2^ql_k ≤ l_k+|c_P−y| < 2^{q+1}l_k (q ≥ 0; it is empty if 2^ql_k > CL) is at most C2^{−q}(2^ql_k)^{−n}Σ_I∫_I|d_k|dσ over at most C cubes I ∈ 𝒟 of side l = min(2^ql_k,L) at distance ≤ C2^ql_k from P, and ∫_I|d_k|dσ ≤ μ(I)^{1/2}‖1_Id_k‖_u. So the contribution of q to the sum over P is at most C2^{−2q}(2^ql_k)^{−2n}Σ_I‖1_Id_k‖_u²μ(I)ν{x : |x−c_I| ≤ Cl, h(x) < l} ≤ C2^{−2q}Λ²‖d_k‖_u² by Lemma 4.1(a). Sum the square roots over q. ∎(7.5)
By the triangle inequality in ℓ² (for fixed j−k sum over k) and Lemma 2.1(b), Σ_k‖d_k‖_u² ≤ C‖f‖_u², the second sums contribute at most C_κΛ‖f‖_u to the square root of (7.1). This proves (7.1).

**7.3. Proof of (7.2).** Let d′₀ = Π′₀g, d′_k = (Π′_k−Π′_{k−1})g, I as in (7.2), P_k = P_k(I) ∈ 𝒟′_k, Q(I) = P_j. With δ_S = g_S−g_{Ŝ} (averages over the nodes S° with respect to w) we have on P_k
  d′_k = δ_{P_k}1_{P_k°}+e_t1_{{t}}, (7.6)
where t is the singleton in P_k that is new at level k, if there is one: l_k ≤ ℓ_t < 2l_k, e_t = g(t)−g_{P_{k−1}} (k ≥ 1), respectively ℓ_t ≥ L, e_t = g(t) (k = 0). So Δ_IT̃*Π′_jg consists of three parts.
*(i)* Σ_{S⊇Q(I)}δ_SΔ_IT̃*1_{S°}. This is ΛVg for data in case (B), 𝒮 = 𝒟′₀∪…∪𝒟′_M: ℓ = (I,i), Q(ℓ) = Q(I), r_ℓ = 1, v_ℓ(q) = ∫qh̃_idσ, y^S_ℓ = Λ^{−1}∫T̃*1_{S°}h̃_idσ, κ_ℓ = y^{Q(I)}_ℓ, F_{P,P′}(y) = Λ^{−1}∫_{P°∖P′°}\overline{k̃(x,y)}dw(x). To check (5.1), note that P°∖P′° ⊂ (P∖P′)∪{t}, where t ∈ P′, ℓ_t ≥ ℓ(P)/2; by 1.3 |D_y^jk̃(x,y)| ≤ C|x−y|^{−n−j} for x ∈ P∖P′ and |D_y^jk̃(t,y)| ≤ Cℓ(P)^{−n−j} ≤ Cdist(y,P∖P′)^{−n−j}. (K3) follows from Lemma 4.3 and Lemma 2.1(b) (weight 1/u). (K1), (K2) are proved as in 7.2, with μ(I) in place of ν(J°) and b(S) = μ(S).
*(ii)* Σ_ke_{t_k}Δ_IT̃*1_{{t_k}}. For k = 0 use Σ_I‖Δ_IT̃*1_{{t}}‖²_{L²(μ)} ≤ CΛ²v(t)^{−1}w_t (Lemmas 2.1(b), 4.3). For k ≥ 1, |D_yk̃(t,y)| ≤ Cl_k^{−n−1} on I, so the coefficients are at most C|e_t|μ(I)^{1/2}ℓ(I)w_tl_k^{−n−1}. For the I ⊂ P_k ∈ 𝒟′_k of level j+κ their square sum is ≤ C2^{−2(j−k)}|e_t|²w_t²l_k^{−2n}μ(P_k) ≤ C2^{−2(j−k)}Λ²|e_t|²v(t)^{−1}w_t, because w_t² = ν({t})v(t)^{−1}w_t and ν({t})μ(P_k) ≤ CΛ²l_k^{2n} (cover P_k by cubes of 𝒟 of side 2l_k > h(t) and use Lemma 4.1(a)). For fixed j−k the sum over k and t is ≤ C2^{−2(j−k)}Λ²Σ_J‖Δ′_Jg‖²_{1/v} ≤ C2^{−2(j−k)}Λ²‖g‖²_{1/v}. Sum the square roots over j−k.
*(iii)* Σ_{k≥1}Δ_IT̃*(1_{Q₀′∖P_k}d′_k). By goodness |x−y| ≥ R for x ∉ P_k, y ∈ I, and |D_yk̃(x,y)| ≤ C|x−y|^{−n−1}; so we get (7.5) with the roles of σ and w exchanged. In its proof use the cubes J′ ∈ 𝒟′ of side l = min(2^{q+1}l_k,L) ≥ 2l_k; since d′_k = 0 where h ≥ 2l_k, ∫_{J′}|d′_k|dw ≤ ν(J′°)^{1/2}‖1_{J′}d′_k‖_{1/v}, and ν(J′°)μ{y : |y−c_{J′}| ≤ Cl} ≤ CΛ²l^{2n} by Lemma 4.1(a) (cover by cubes of 𝒟 of side l). The rest is unchanged. ∎

## 8. Proof of Theorem 1

Let p ≥ 2, f, g as in 3.1, M > κ, ω, ω′ independent and uniformly distributed in [0,L/8)ⁿ, E the expectation. Put f^{good} = Σ{Δ_If : I ∈ 𝒟_i, i < M, I good}, f^{bad} = Σ{Δ_If : I ∈ 𝒟_i, i < M, I not good}; so Π_Mf = Π₀f+f^{good}+f^{bad}; the same for g with Δ′_J, J ∈ 𝒟′. If I∩K₀ = ∅, then Δ_If = 0; so only cubes that meet K₀ occur.

**8.1. Bad cubes.** For fixed ω, whether I ∈ 𝒟^ω is good depends only on ω′. The map f ↦ f^{bad} is, for every ω′, a martingale transform with multipliers 0, 1; so it is bounded on L^q(σ), 1 < q < ∞, with a norm C_q (Burkholder). By (3.2) and orthogonality E‖f^{bad}‖²_{L²(σ)} ≤ δ_κ‖f‖²_{L²(σ)}. We interpolate the linear operator f ↦ f^{bad} from L^q(σ) to L^q(σ⊗dω′) between q = 2 and q = 2p, and for g between q = 2 and q = (1+p′)/2 (Riesz-Thorin): E‖f^{bad}‖_{L^p(σ)}+E‖g^{bad}‖_{L^{p′}(w)} ≤ ε_κ, ε_κ → 0 as κ → ∞. The norms of Π_Mf, Π₀f+f^{good}, Π′_Mg are ≤ C. So
  E|⟨T̃Π_Mf,Π′_Mg⟩−⟨T̃(Π₀f+f^{good}),Π′₀g+g^{good}⟩| ≤ C₃ε_κN, C₃ = C₃(n,p). (8.1)

**8.2.** *For all grids* |⟨T̃(Π₀f+f^{good}),Π′₀g+g^{good}⟩| ≤ C_κΛ. (8.2)
Fix the grids, and let u, v, μ, ν be the weights and measures of Section 4 for this g. By (4.3) ‖f‖_u ≤ C, ‖g‖_{1/v} ≤ 1, and Σ_I‖Δ_If‖_u² ≤ C, Σ_J‖Δ′_Jg‖²_{1/v} ≤ C, ‖f^{good}‖_u, ‖g^{good}‖_{1/v} ≤ C by Lemma 2.1. We use |⟨T̃φ,ψ⟩| ≤ ‖T̃φ‖_{L²(ν)}‖ψ‖_{1/v} and |⟨T̃φ,ψ⟩| ≤ ‖φ‖_u‖T̃*ψ‖_{L²(μ)}.
*Top.* ‖T̃Π₀f‖_{L²(ν)} = |⟨f⟩_{Q₀}|‖T̃1_{Q₀}‖_{L²(ν)} ≤ CΛ|⟨f⟩_{Q₀}|u(Q₀)^{1/2} ≤ CΛ by (4.1) and Lemma 2.1(a); ‖T̃*Π′₀g‖_{L²(μ)} ≤ CΛ by Lemmas 4.3 and 2.1(a) (Π′₀g is constant on Q₀′° and there is at most one singleton). So it remains to bound ⟨T̃f^{good},g^{good}⟩ = Σ⟨T̃Δ_If,Δ′_Jg⟩ over good I ∈ 𝒟_i, J ∈ 𝒟′_{i′}, i, i′ < M.
*(I) |i−i′| ≤ κ.* Let s₀ = max(ℓ(I),ℓ(J)), D₀ = |c_I−c_J|. *D₀ ≤ 8√ns₀:* Δ_If = Σ_{C∈ch(I)}e_C1_C, so by (4.1) |⟨T̃Δ_If,Δ′_Jg⟩| ≤ CΛΣ_C|e_C|u(C)^{1/2}‖Δ′_Jg‖_{1/v} ≤ CΛ‖Δ_If‖_u‖Δ′_Jg‖_{1/v}. For fixed i, i′ every I has at most C_κ such partners J, and conversely; by the Cauchy-Schwarz inequality, first for fixed i, i′ and then over i for fixed i−i′, these pairs contribute at most C_κΛ. *D₀ > 8√ns₀:* for x ∈ J°, y ∈ I we have |x−y| ≥ D₀/2 > h(x), so k̃ = k, and as Δ′_Jg has mean zero
  |⟨T̃Δ_If,Δ′_Jg⟩| ≤ Cs₀D₀^{−n−1}∫|Δ_If|dσ∫|Δ′_Jg|dw.
Fix i, i′ and q ≥ 0 and consider the pairs with 2^qs₀ < D₀ ≤ 2^{q+1}s₀. Let l = min(2^qs₀,L), I ⊂ I₁ ∈ 𝒟, J ⊂ J₁ ∈ 𝒟′, ℓ(I₁) = ℓ(J₁) = l; |c_{I₁}−c_{J₁}| ≤ C2^qs₀ ≤ Cl. With d = Σ_{I∈𝒟_i good}Δ_If, d′ = Σ_{J∈𝒟′_{i′} good}Δ′_Jg (which vanishes on J₁∖J₁°) and Lemma 4.1(a), ∫_{I₁}|d|dσ∫_{J₁}|d′|dw ≤ (μ(I₁)ν(J₁°))^{1/2}‖1_{I₁}d‖_u‖1_{J₁}d′‖_{1/v} ≤ CΛlⁿ‖1_{I₁}d‖_u‖1_{J₁}d′‖_{1/v}. Every I₁ has at most C partners J₁, and conversely. So these pairs contribute at most C2^{−q}Λ‖d‖_u‖d′‖_{1/v}. Sum over q, over i for fixed i−i′, and over the 2κ+1 values of i−i′: at most C_κΛ.
*(II) i′ > i+κ.* Let i′ = j+κ, so 0 ≤ i < j. Σ_{i<j}Σ_{I∈𝒟_i good}Δ_If = Π_jf^{good}, since Π₀f^{good} = 0. So the sum of these pairs is Σ_jΣ_{J∈𝒟′_{j+κ} good}∫Δ′_JT̃Π_jf^{good}\overline{Δ′_Jg}dw, at most (Σ‖Δ′_JT̃Π_jf^{good}‖²_{L²(ν)})^{1/2}(Σ‖Δ′_Jg‖²_{1/v})^{1/2} ≤ C_κΛ by (7.1) for f^{good}.
*(III) i > i′+κ.* In the same way, with ⟨T̃Δ_If,Δ′_Jg⟩ = ∫Δ_If\overline{T̃*Δ′_Jg}dσ, Σ_{i′<j}Σ_JΔ′_Jg = Π′_jg^{good}, and (7.2): at most C_κΛ. This proves (8.2).

**8.3. End.** By (8.1), (8.2) E|⟨T̃Π_Mf,Π′_Mg⟩| ≤ C_κΛ+C₃ε_κN. As M → ∞, T̃Π_Mf → T̃f in L^p(w) and Π′_Mg → g in L^{p′}(w), uniformly in ω, ω′. So |⟨T̃f,g⟩| ≤ C_κΛ+C₃ε_κN, and by 3.1 N ≤ C_κΛ+C₃ε_κN. Choose κ = κ(n,p) with 2^{κ/2} ≥ 8√n and C₃ε_κ ≤ ½. Since N < ∞ (Lemma 1.2), N ≤ 2C_κΛ. Finally ‖T‖ ≤ N+C𝒜 and Λ = 𝒜+𝒯̃ ≤ C(𝒜+𝒯_p(T)+𝒯*_{p′}(T)). ∎

*Order of the constants:* s, θ, B, N, γ′, γ (n, p); then K in Section 1; c_*, A₀; then C, C₃; then κ; then C_κ and the constants C(K) of Section 5 for m = D, …, 0.

## 9. Proof of Theorem 2

Necessity was shown in Section 0. Let K₁ = sup_{a,b}(𝒯_p(T_{a,b})+𝒯*_{p′}(T_{a,b})) < ∞. The components of k_{a,b} are bounded, have bounded range and lie in one class 𝒦(C₀′,C₁′,…), and their tests are ≤ K₁. By Theorem 1 it is enough to prove 𝒜 ≤ CK₁. By symmetry we prove (0.2).

**9.1. Far from the cube.** There is Λ₀ ≥ 4√n, Λ₀ = Λ₀(n,c₀,C₁), such that |x−c_R| ≥ Λ₀ℓ(R) and y ∈ R imply |k(x,y)−k(x,c_R)| ≤ ½c₀|x−c_R|^{−n}, hence |∫_Rk(x,y)dσ(y)| ≥ ½c₀σ(R)|x−c_R|^{−n}. *For all finite families of cubes S_i and numbers a_i*
  ‖(Σ_i|a_i|²(1_{|x−c_{S_i}|≥Λ₀ℓ(S_i)}σ(S_i)|x−c_{S_i}|^{−n})²)^{1/2}‖_{L^p(w)} ≤ CK₁‖(Σ_i|a_i|²1_{S_i})^{1/2}‖_{L^p(σ)}. (9.1)
*Proof.* Restrict x to a ball |x| ≤ ϱ. For small a and large b we have k_{a,b}(x,y) = k(x,y) for all i, all y ∈ S_i and all these x with |x−c_{S_i}| ≥ Λ₀ℓ(S_i). So the i-th function is at most C|T_{a,b}1_{S_i}|, and (0.1) for this one T_{a,b} gives (9.1). Let ϱ → ∞. ∎

**9.2. All x.** Let R be a cube and x ∈ ℝⁿ. Divide R dyadically. Let 𝒲_l(R,x) be the set of the dyadic subcubes S of R with ℓ(S) = 2^{−l}ℓ(R), |x−c_S| ≥ Λ₀ℓ(S), such that no larger dyadic subcube S₁ ⊃ S of R has |x−c_{S₁}| ≥ Λ₀ℓ(S₁). If y ∈ R, y ≠ x, then the small dyadic cubes S that contain y have |x−c_S| ≥ Λ₀ℓ(S). So R∖{x} is covered by the cubes of all 𝒲_l(R,x), l ≥ 0. If S ∈ 𝒲_l(R,x), l ≥ 1, then |x−c_{Ŝ}| < Λ₀ℓ(Ŝ) for the parent Ŝ, so |x−c_S| ≤ 3Λ₀ℓ(S); hence 𝒲_l(R,x) has at most C elements, and ℓ(R)^{−n} ≤ C2^{−ln}|x−c_S|^{−n}, ℓ(R)+|x−c_R| ≥ ℓ(R). If R ∈ 𝒲₀(R,x), then ℓ(R)+|x−c_R| ≥ |x−c_R|. In all cases
  σ(R∖{x})/(ℓ(R)+|x−c_R|)ⁿ ≤ CΣ_{l≥0}2^{−ln}Σ_{S∈𝒲_l(R,x)}σ(S)|x−c_S|^{−n}.
Apply this to R = R_i. By the triangle inequality, the Cauchy-Schwarz inequality for the at most C cubes in 𝒲_l(R_i,x), and (9.1) for the family of all dyadic subcubes S of side 2^{−l}ℓ(R_i) of all R_i, with the numbers a_i, the left side of (0.2) is at most
  Σ_lC2^{−ln}K₁‖(Σ_i|a_i|²Σ_{S⊂R_i,ℓ(S)=2^{−l}ℓ(R_i)}1_S)^{1/2}‖_{L^p(σ)} = Σ_lC2^{−ln}K₁‖(Σ_i|a_i|²1_{R_i})^{1/2}‖_{L^p(σ)}.
This is (0.2) with 𝒜 replaced by CK₁. The dual inequality follows in the same way from the tests for T*_{a,b}. ∎

## 10. Ledger, sources, meaning for N017, points to attack

| Claim | Status | Where |
|---|---|---|
| Theorem 3 (core: tails of all degrees, tests on indicators only, weighted trees) | proved | Sections 5, 6 |
| Theorem 1 (all smooth kernels, degenerate or not, 1 < p < ∞, all n, all pairs σ, w) | proved | Sections 1-8 |
| Theorem 2 (non-degenerate kernels: the quadratic tests on indicators alone) | proved | Section 9 |
| the same with local tests 1_{R}T1_{R} (output only on the cube) | NOT claimed for n ≥ 2 | – |
| a criterion for degenerate kernels without A_p | NOT claimed | – |

*Remarks.* (1) p = 2: (0.2) means ∫(σ(R∖{x})/(ℓ(R)+|x−c_R|)ⁿ)²dw(x) ≤ 𝒜²σ(R) for all cubes R, and the dual inequality. This follows from the usual one-tailed A₂ conditions with holes: outside R this is the condition itself; inside, ∫_Rσ(R∖{x})²dw ≤ σ(R)(w×σ){(x,y) ∈ R×R : x ≠ y} ≤ CA₂ℓ(R)^{2n}σ(R) (sort the pairs by the smallest dyadic subcube of R that contains both). So for p = 2 Theorem 1 says: *for every smooth Calderón-Zygmund kernel in ℝⁿ and all pairs of measures, A₂ (one-tailed, with holes) and the two tests on indicators of cubes imply boundedness*. No energy condition and no polynomials occur. (2) Derivatives of the kernel up to the order N+1 are used, N ~ (2n+1)/θ; no attempt was made to make this number small. (3) The targets `two-weight-general-kernels` (tests on polynomials, p = 2) and `two-weight-general-kernels-lp` (n = 1) are contained in Theorems 1, 2 (with global tests); they are not used here.

*Quoted without proof:* Doob's maximal inequality, Burkholder's theorem on martingale transforms, the Riesz-Thorin theorem, the theorem of Marcinkiewicz and Zygmund (only for necessity), weak compactness and separation of convex sets. No unrefereed result is used.

*Ideas from the literature.* Random grids and good cubes: Nazarov, Treil and Volberg. One weight on each side for ℓ²-valued inequalities: Maurey; Rubio de Francia; in this problem used by Li, Sawyer, Shen and Wick (arXiv:2612.37913, unrefereed) together with a change of the measure; here no change of the measure is needed, because averages with respect to σ and weights with (A₁) are used. Quadratic tests: Hytönen and Vuorinen. Weighted martingale differences without doubling: Thiele, Treil and Volberg (Adv. Math. 2015) prove more than Lemma 2.1; the proof above is short and self-contained. The T1 step for V₁ in 5.5 is the T1 argument for perfect dyadic operators (Nazarov, Treil, Volberg; Auscher, Hofmann, Muscalu, Tao, Thiele).
*Known results.* Vector of Riesz transforms, tests on indicators: p = 2 Li, Shen, Volberg and Wick (arXiv:2612.32079), all p: arXiv:2612.37913 (both unrefereed, also with local tests); the passage from indicators to polynomials there uses the special form of the Riesz kernel. General smooth kernels: p = 2, tests on polynomials and A₂: arXiv:2612.32079, Theorem 3.1, and `two-weight-general-kernels`; n = 1: arXiv:2612.37913, Corollary 5.5. Doubling measures: Sawyer (J. Anal. Math. 2022), Alexis, Sawyer and Uriarte-Tuero, Sawyer and Wick (arXiv:2211.01920). *New as far as we can tell* (short search, 30 December 2026): Theorem 1 for n ≥ 2, already for p = 2, that is, for general kernels and arbitrary measures the tests on indicators suffice; Theorem 2 for n ≥ 2 for all kernels other than the vector of Riesz transforms; Theorem 3 and its proof by induction over the degree (stopping by the sum of the ρ_P; change of the base).

*Meaning for the printed question* ("find a necessary and sufficient condition on the weights u and v such that a Calderón-Zygmund operator T: L^p(u) → L^p(v) is bounded"): Theorem 2 answers it for every 1 < p < ∞, every n, every pair of weights or measures and every smooth non-degenerate kernel. For degenerate kernels (for example one Riesz transform, n ≥ 2) Theorem 1 gives a sufficient condition; by the examples on the sheet no condition of the form "A_p and tests" or "tests" can be necessary and sufficient for all of them.

*Points to attack.* (1) Step A in 5.4: 𝒯 is sparse for the measure a, but Σρ_P ≤ 3C₂ holds on EVERY chain of Reg(T); this gives the Carleson condition for α. (2) (5.6) follows from (5.9) only because the pieces f^{(T)} are orthogonal in the weighted sense and g is a fixed function. (3) 5.5: V^♮ is of the same class with m+1; X_c(P) for pairs (S₁,P) that are not inside (Lemma 5.1, the exponent λ(S)). (4) Section 6: only here heavy and light cubes occur; (P4) needs B large, hence many derivatives. (5) Section 4: v has (A₁) on J and on J∖{t}; u is chosen after v; everything is monotone in u. (6) Lemma 4.3: the cubes S ∈ 𝒮 may contain other common point masses; only the test on the cube S is used. (7) 7.3: P°∖P′° contains the point t ∈ P′; there the kernel k̃(t,·) is smooth at the scale ℓ(P). (8) 8.1: ε_κ → 0 with constants independent of κ; C₃ does not depend on κ. (9) Section 9: only the lower bound far from the cube is used.

## 11. Proposed text for the sheet N017 (LaTeX)

```latex
\begin{theorem}[all $n$, all $1<p<\infty$]\label{t:all}
Let $\sigma,w$ be positive locally finite Borel measures on $\R^n$ \textup{(}common point masses allowed\textup{)}, $1<p<\infty$, and let $k$ be a smooth kernel, $|D_x^jk(x,y)|+|D_y^jk(x,y)|\le C_j|x-y|^{-n-j}$ for all $j\ge0$.
\begin{enumerate}
\item[(i)] If $|k(x,y)|\ge c_0|x-y|^{-n}$ for $x\ne y$, then the operators $T_{a,b}$ are bounded from $L^p(\sigma)$ to $L^p(w)$ uniformly in $a,b$ if and only if, uniformly in $a,b$, for all finite families of cubes $R_i$ and numbers $c_i$
\[
\Bigl\|\Bigl(\sum_i|c_i|^2|T_{a,b}\mathbf 1_{R_i}|^2\Bigr)^{1/2}\Bigr\|_{L^p(w)}\le C\,\Bigl\|\Bigl(\sum_i|c_i|^2\mathbf 1_{R_i}\Bigr)^{1/2}\Bigr\|_{L^p(\sigma)}
\]
and the same holds for $T^*_{a,b}$ with $w,\sigma,p'$ in place of $\sigma,w,p$. For $p=2$ one cube at a time is enough.
\item[(ii)] Without the lower bound for $|k|$ these inequalities together with the quadratic $A_p$ conditions are sufficient. In particular, for $p=2$ and every smooth Calder\'on--Zygmund kernel the one-tailed $A_2$ conditions and the two tests on indicators of cubes imply boundedness.
\end{enumerate}
\end{theorem}
```

*Status line.* Text complete: see `MAIN_READY.txt` for the time and the md5 of the announced version.
