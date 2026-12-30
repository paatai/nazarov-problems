Curated by Paata Ivanisvili

# Blind reconstruction A (N105, needles are forced)

Input: only `blind_statements_A.md` (md5 b5cbda174ce57660c3e8b795b5063fe9, checked at 12:42 PM PT, Tuesday 29 December 2026). No other file of this folder and no forbidden file was opened. No hint was used.

**Result in brief.** Theorem 1, Theorem 2 and Corollaries 1-4 are correct as stated; complete proofs are in §§2-6. Two cautions, which change no claim: for plans the restriction to closed sets A in the definition of "sufficient" is essential (§7.1, a counterexample with a Borel set), and the strict convexity in (E₊), (E₀), (E₋) cannot be dropped (§7.3).

## 0. Conventions

* B = K∖A. The condition C ⊂ A ⊂ K means B ⊂ G, and (1) is the same as **(1′)** mes(B∩[x,z]) ≤ δ|x−z|. For x = z it is always true. "Open" for a subset of K means relatively open in K; A is closed if and only if B is open.
* 𝓕 ⊂ C×K is closed, 𝓕′ = 𝓕∖{x=z}. G and 𝓕′ are relatively open subsets of closed subsets of Euclidean spaces, hence locally compact separable metric spaces: finite Borel measures on them are regular, and the Riesz theorem for C₀ holds.
* For a finite Borel measure m on 𝓕′ and a Borel set E ⊂ G let

 λ_m(E) = ∫_{𝓕′} |x−z|^{-1} mes(E∩[x,z]) dm(x,z) = ∫_{𝓕′}∫₀¹ 1_E(x+t(z−x)) dt dm(x,z).

 By Tonelli the integrand is a Borel function of (x,z), λ_m is a finite Borel measure on G, λ_m(G) ≤ m(𝓕′), and (2) reads **μ⌞G = ν₀ + θλ_m**.
* The remark on A_δ in the setting is correct: A_δ = {x ∈ A: mes(A∩Δ) ≥ (1−δ) mes Δ for every segment Δ ⊂ K with x ∈ Δ}. If C ⊂ A_δ, take Δ = [x,z]; conversely, for x ∈ C and x ∈ Δ = [y,z] add the inequalities (1) for (x,y) and (x,z).

## 1. Tests

The hand computations and the programs t1-t5 were done before the proofs were written; t6 and the comparison of m with formula (12) were added afterwards.

**By hand.** (T1) n = 1, K = [0,1], μ uniform, C = [0,s], 𝓕 = C×K. Upper bound for the needles: m = (1−s)·(unit mass at (s,1)), θ = 1, ν₀ = 0 has value δ(1−s). Lower bound: B = (1−δ(1−s),1] satisfies (1′) and has the same measure. (T2) 𝓕 a single pair (x,z) in the plane: B = G∖[x,z] is open and satisfies (1′), so inf μ(A) = μ(C); on the other side λ_m is singular to μ for every m, so ν₀ = μ⌞G and the minimal value is μ(G) (m = 0). (T3) 𝓕 ⊂ {x=z}: no condition, m = 0, the same numbers. (T4) Disc with a concentric disc, density e^t under a parabola: see §4, the computation along one needle gives 1−φ(μ(C)).

**Numerically** (`code_blind_A/`).
* `t1_equidistribution.py`: the bound of Lemma 2 below, on 12,000 random segments with exact lengths; the largest error is 0.63√ε (proved: 5√ε).
* `t2_dim1.py`: linear programs in dimension one (one or two intervals C, all pairs or 12 random pairs and a pair with x = z): maximum over functions and minimum over needles coincide; the open sets of Lemma 3 satisfy (1′) on the tested pairs and come close to the optimum. For C = [0,0.3], density proportional to t², δ = 0.4: 0.62675 against the exact 1−(δs+1−δ)³ = 0.62675.
* `t3_lp_extremal.py`: linear programs in the plane for four extremal pairs (disc with p the centre; disc with p on the boundary, κ = 1/3; (E₀) with ψ = w²; (E₋) with κ = −1, α = 2−v²). With all sampled pairs, and also with the extremal needles alone, the optimum is 1−φ(μ(C)) up to rounding, the optimal m sits on the extremal needles (share 1.00000), and it agrees with formula (12) below within the discretization, for all 24 needles in each case. If the pairs near ONE extremal needle are removed, then the optimum becomes strictly larger, also for needles at the end of D and near a boundary point p.
* `t4_gap.py`: for pairs (x,z) whose segment passes through y₀ = x₀+(1−δ)(z₀−x₀) the excess mes(A₀∩[x,z])−(1−δ)|x−z| is nonnegative up to rounding (10^{-9}) and has a positive minimum outside each neighbourhood of (x₀,z₀); tested also for needles over ∂D, for directions near the tangent at p ∈ ∂K, and for x far away.
* `t5_borel_plan.py`: the counterexample of §7.1.
* `t6_plane_and_flat.py`: Lemma 3 on random segments of the disc and in area; the example of §7.3 (value 0.329680 = 1−φ(μ(C)) with slanted needles).

These programs only test; no proof below uses them.

## 2. Proof of Theorem 1

### 2.1 The easy inequality

**Lemma 1.** Let (ν₀,m,θ) be a needle decomposition of μ along 𝓕 with value w, and let B ⊂ G be a Borel set. Then

 (3) w − μ(B) = ν₀(G∖B) + ∫_B (1−θ) dλ_m + ∫_{𝓕′} (δ − mes(B∩[x,z])/|x−z|) dm(x,z).

Hence, if A = K∖B satisfies (1) for m-almost all (x,z), then μ(A) ≥ 1−w.

*Proof.* By (2), μ(B) = ν₀(B) + λ_m(B) − ∫_B(1−θ)dλ_m, and λ_m(B) = ∫ mes(B∩[x,z])/|x−z| dm by definition. All numbers are finite. Subtract this from w = ν₀(G)+δm(𝓕′). Under (1′) for m-almost all pairs the three terms on the right side of (3) are nonnegative, so μ(B) ≤ w. ∎

This proves (iii) ⇒ (ii). The implication (ii) ⇒ (i) is trivial.

### 2.2 A set which is equidistributed on all segments

**Lemma 2.** For ε > 0 and w ∈ ℝⁿ let s_ε(w) ∈ [0,1) be the fractional part of |w|²/ε. For every segment J ⊂ ℝⁿ, every a ∈ [0,1] and every ε > 0

 |mes{w ∈ J: 0 < s_ε(w) < a} − a·mes J| ≤ 5√ε.

*Proof.* Let w(t) = w₁+tu, |u| = 1, t ∈ I, be the parametrization of J by arc length. Then |w(t)|² = (t−t₀)²+c₀ with constants t₀, c₀; the coefficient of t² is 1 for every segment, and this is the reason for the uniformity. The part of I with |t−t₀| < √ε contributes at most 2√ε to the error. Let I₊ = I∩[t₀+√ε,∞); the part of I on the other side of t₀ is treated by symmetry. On I₊ the function v = ((t−t₀)²+c₀)/ε is increasing, and dt = k(v)dv, where k(v) = ε/(2(t−t₀)) is decreasing in v and k ≤ √ε/2. Let V be the interval of the values v on I₊. It is the union of the intervals [i,i+1] ⊂ V, i ∈ ℤ, and of at most two further intervals, each contained in some [i,i+1].
On each of the two further intervals the measure of the t with 0 < s_ε < a and a times the measure of all t lie between 0 and √ε/2, so they contribute at most √ε/2 each. If [i,i+1] ⊂ V, then ∫_i^{i+a}k dv and a∫_i^{i+1}k dv both lie between a·k(i+1) and a·k(i), so this interval contributes at most k(i)−k(i+1); these numbers sum up to at most √ε/2. So the error on I₊ is at most 3√ε/2, and the total error is at most 2√ε+2·3√ε/2 = 5√ε. ∎

### 2.3 From functions to open sets

**Lemma 3.** Let f: K → [0,1] be continuous with compact support and E_ε = {w ∈ K: 0 < s_ε(w) < f(w)}. Then E_ε is open in K, E_ε ⊂ {f > 0}, and for ε → 0
(a) ρ_ε = sup_J |mes(E_ε∩J) − ∫_J f dmes| → 0, where J runs over all segments in K;
(b) μ(E_ε) → ∫ f dμ.

*Proof.* If s_ε(w) > 0, then |w|²/ε is not an integer and s_ε is continuous at w. So E_ε is open in K.
(a) Let f = 0 for |w| > R, and let ω(·) be the modulus of continuity of f (f is uniformly continuous). Let J ⊂ K be a segment and h > 0. J∩{|w| ≤ R} is empty or a segment of length ≤ 2R; divide it into at most 2R/h+1 segments J_i of length ≤ h. With a_i = min_{J_i} f and b_i = max_{J_i} f we have b_i−a_i ≤ ω(h) and {w ∈ J_i: 0 < s_ε < a_i} ⊂ E_ε∩J_i ⊂ {w ∈ J_i: 0 < s_ε < b_i}, so Lemma 2 gives |mes(E_ε∩J_i)−∫_{J_i}f| ≤ ω(h) mes J_i+5√ε. Hence ρ_ε ≤ 2Rω(h)+5(2R/h+1)√ε. Let first ε → 0 and then h → 0.
(b) Let Q be a closed box with edges parallel to the axes. The lines parallel to the first axis meet K∩Q in segments (K is convex), so by Fubini and (a) the volume of E_ε∩Q tends to ∫_{K∩Q}f dw. Therefore ∫1_{E_ε}g dw → ∫_K fg dw for all linear combinations g of indicators of boxes. They are dense in L¹(ℝⁿ), and 0 ≤ 1_{E_ε}, f ≤ 1, so the same holds for all g ∈ L¹(ℝⁿ), in particular for the density of μ. ∎

(This is the only place where the density of μ is used.)

### 2.4 Averages over the segments of the family

**Lemma 4.** For f ∈ C_c(G), extended by 0 to K, and (x,z) ∈ 𝓕′ let

 Sf(x,z) = ∫₀¹ f(x+t(z−x)) dt = |x−z|^{-1} ∫_{[x,z]} f dmes.

Then Sf ∈ C₀(𝓕′).

*Proof.* The support H of f is a compact subset of G, and G is open in K, so the extended function is continuous on K. The formula defines Sf on all of 𝓕, and Sf is continuous on 𝓕 by dominated convergence. Let f ≠ 0, let H ⊂ {|w| ≤ R}, and let d > 0 be the distance from H to C. If |x−z| < d, then [x,z]∩H = ∅ because x ∈ C, and so Sf(x,z) = 0. If M = max(|x|,|z|) > R and [x,z] meets H, then |x−z| ≥ M−R and |Sf(x,z)| ≤ 2R·max|f|/(M−R). So for c > 0 the set {(x,z) ∈ 𝓕: |Sf| ≥ c} is closed, bounded and contained in {|x−z| ≥ d}. It is a compact subset of 𝓕′. ∎

This lemma deals with the two dangers in the closed family 𝓕: pairs near the diagonal {x=z} and pairs which run to infinity when K is unbounded.

### 2.5 The hard inequality

Let P = sup{∫f dμ: f ∈ C_c(G), 0 ≤ f ≤ 1, Sf ≤ δ on 𝓕′}.

**Lemma 5.** There is a needle decomposition of μ along 𝓕 with value at most P.

*Proof.* Let X be the disjoint union of G and 𝓕′ and Φ = {f ∈ C_c(G): f ≥ 0}. For f ∈ Φ let Jf ∈ C₀(X) be equal to f on G and to Sf/δ on 𝓕′ (Lemma 4). For g ∈ C₀(X) let N(g) = P·max(0, sup_X g); N is sublinear. We claim

 (4) ∫f dμ ≤ N(Jf) for f ∈ Φ.

For f ≠ 0 let M = sup_X Jf > 0. Then f/M is admissible in the definition of P, so ∫f dμ ≤ PM. Now let

 r(g) = inf_{f∈Φ} ( N(g+Jf) − ∫f dμ ), g ∈ C₀(X).

Since N(Jf) ≤ N(g+Jf)+N(−g), (4) gives r(g) ≥ −N(−g) > −∞. Φ is a convex cone and J is additive and positively homogeneous on Φ, so r is sublinear. By the Hahn-Banach theorem there is a linear functional Λ on C₀(X) with Λ ≤ r. Taking f = 0 in the definition of r we get Λ ≤ N. So Λ(g) ≥ 0 for g ≥ 0 (because Λ(−g) ≤ N(−g) = 0), and Λ(g) ≤ P·sup g for g ≥ 0. For g = −Jf we get Λ(−Jf) ≤ N(0)−∫f dμ, that is, Λ(Jf) ≥ ∫f dμ for f ∈ Φ. By the Riesz theorem Λ is the integral with respect to a positive Borel measure on X of total mass ≤ P. We call this measure ν on G and δm on 𝓕′. So

 (5) ν(G)+δm(𝓕′) ≤ P, and ∫f dν+∫Sf dm ≥ ∫f dμ for f ∈ Φ.

Since ∫Sf dm = ∫f dλ_m, the second part of (5) says that ∫f dμ ≤ ∫f d(ν+λ_m) for all f ∈ Φ, hence μ⌞G ≤ ν+λ_m. Let θ: G → [0,1] be a Borel version of the density of μ⌞G with respect to ν+λ_m, and ν₀ = θν. Then μ⌞G = ν₀+θλ_m, which is (2), and the value is ν₀(G)+δm(𝓕′) ≤ ν(G)+δm(𝓕′) ≤ P. ∎

### 2.6 End of the proof

Let β_c and β_B be the suprema of μ(K∖A) over all closed sets A, respectively all Borel sets A, with C ⊂ A ⊂ K and (1) on 𝓕. Let W be the infimum of the values of the needle decompositions of μ along 𝓕. We show

 (6) P ≤ β_c ≤ β_B ≤ W ≤ P, and W is attained.

β_c ≤ β_B is trivial, β_B ≤ W is Lemma 1, W ≤ P is Lemma 5. As the decomposition of Lemma 5 has value ≤ P ≤ W, it is a minimizer. It remains to show P ≤ β_c.
Let f ≠ 0 be admissible in the definition of P and 0 < γ < 1. Let d > 0 be the distance from supp f to C, and let E_ε and ρ_ε belong to the function (1−γ)f as in Lemma 3. Let (x,z) ∈ 𝓕. If |x−z| < d, then [x,z] does not meet supp f, so E_ε∩[x,z] = ∅. If |x−z| ≥ d, then

 mes(E_ε∩[x,z]) ≤ (1−γ)∫_{[x,z]}f dmes+ρ_ε ≤ (1−γ)δ|x−z|+ρ_ε ≤ δ|x−z| as soon as ρ_ε ≤ γδd.

So for small ε the set A = K∖E_ε is closed, contains C and satisfies (1) for all (x,z) ∈ 𝓕, and μ(K∖A) = μ(E_ε) → (1−γ)∫f dμ. Hence β_c ≥ (1−γ)∫f dμ. Let γ → 0 and take the supremum over f. This proves (6).

By (6) the infimum of μ(A) over the sets in (i) and over the sets in (ii) is 1−W. So (i) ⇔ b ≤ 1−W ⇔ (ii), and since W is attained, W ≤ 1−b ⇔ (iii). If 𝓕′ is empty, then X = G and everything remains true with m = 0. **Theorem 1 is proved.** ∎

## 3. Corollaries 1 and 2

**Lemma 6.** Let A be closed, C ⊂ A ⊂ K. Then 𝓕(A) = {(x,z) ∈ C×K: (1) holds} is closed.

*Proof.* Let (x_k,z_k) ∈ 𝓕(A) converge to (x,z). For x = z (1) is trivial. In general limsup 1_A(x_k+t(z_k−x_k)) ≤ 1_A(x+t(z−x)) for every t ∈ [0,1], since A is closed. By Fatou's lemma for 1−1_A we get limsup mes(A∩[x_k,z_k]) ≤ mes(A∩[x,z]), while (1−δ)|x_k−z_k| → (1−δ)|x−z|. ∎

So a closed set A satisfies (1) on a set 𝓕 ⊂ C×K if and only if it satisfies (1) on the closure of 𝓕:

 (7) 𝓕 is b-sufficient if and only if its closure is b-sufficient.

**Lemma 7.** Let A be closed, C ⊂ A ⊂ K. Then (I_π) is equivalent to: (1) holds for all (x,z) ∈ 𝓕_π. Hence π is b-sufficient if and only if 𝓕_π is b-sufficient.

*Proof.* Let Z = {(x,y) ∈ C×K: (x,x+t(y−x)) ∈ 𝓕(A) for all t ∈ [0,1]}. By Lemma 6, Z is an intersection of closed sets, so it is closed. (I_π) says π(Z) = 1. For a closed set Z this is equivalent to supp π ⊂ Z, that is, to {(x,z): (x,y) ∈ supp π, z ∈ [x,y]} ⊂ 𝓕(A), and by Lemma 6 to 𝓕_π ⊂ 𝓕(A). ∎

**Proof of Corollary 1.** By Lemma 7, π is b-sufficient if and only if the closed set 𝓕_π is b-sufficient, and by Theorem 1 this holds if and only if there is a needle decomposition of μ along 𝓕_π with value ≤ 1−b. For b = φ(μ(C)) this is the last sentence of the corollary: the needles are pairs in 𝓕_π, hence limits of pairs (x_k,z_k) with z_k ∈ [x_k,y_k], (x_k,y_k) ∈ supp π, and by Lemma 1 they prove μ(A) ≥ φ(μ(C)) for every closed A with (I_π), and for every Borel A with (1) on 𝓕_π, in particular for every Borel A with C ⊂ A_δ. ∎

**Proof of Corollary 2.** 𝓕 = C×K is closed. The first statement is (ii) of Theorem 1 for this 𝓕 (by the remark on A_δ in §0), the second one is (iii). For u ∈ (0,1) we have φ(u) ∈ (0,1), so b = φ(μ(C)) is allowed. ∎

## 4. The extremal pairs: a common description

### 4.1 The height function

In each of the three cases we define a function h on K.
* (E₊): h = (j−s)/(1−s), where j(w) = min{λ ≥ 0: w ∈ p+λ(K−p)} for w ∈ K.
* (E₀): h(w′,t) = 1+(t+ψ(w′))/a.
* (E₋): h = (S−g)/(S−1), where g(y,t) = tα(y/t); here K = {(y,t): t > 0, y/t ∈ D, g(y,t) ≥ 1}.

**Lemma 8.** In all three cases the following holds.
(H1) K is closed and convex, h is convex on K, h ≤ 1, C = {h ≤ 0}, the sets {h ≤ q}, 0 ≤ q ≤ 1, are closed, and G = {h > 0} is bounded.
(H2) If (x₀,z₀) ∈ 𝓝, then h(x₀+τ(z₀−x₀)) = τ for 0 ≤ τ ≤ 1, and x₀+τ(z₀−x₀) ∉ K for τ > 1.
(H3) If x ∈ C, z ∈ K, 0 < r < 1 and h((1−r)x+rz) = r, then (x,z) ∈ 𝓝.
(H4) There are a σ-compact set Ω in a Euclidean space, a finite Borel measure σ on Ω which is positive on nonempty relatively open subsets of Ω, a homeomorphism N = (x_ω,z_ω) from Ω onto 𝓝, and a continuous, strictly increasing function η: [0,1] → (0,∞) such that Ψ(ω,τ) = x_ω+τ(z_ω−x_ω) is a homeomorphism from Ω×(0,1] onto G and

 (8) μ(E) = ∫_Ω ∫₀¹ 1_E(Ψ(ω,τ)) η(τ) dτ dσ(ω) for all Borel sets E ⊂ G.

(H5) h is upper semicontinuous at every point of K which is a relatively interior point of a nondegenerate segment contained in K.

In (H1) the convexity gives for x ∈ C, z ∈ K, 0 ≤ r ≤ 1

 (9) h((1−r)x+rz) ≤ (1−r)h(x)+rh(z) ≤ r.

So in (H3) we have equality in (9), and as 0 < r < 1 this means: h(x) = 0, h(z) = 1, and equality in the convexity inequality.

**Proof for (E₀).** ψ is continuous on the compact set D and convex. So h is continuous and convex on K, K and {h ≤ q} are closed, and G = {−ψ(w′)−a < t ≤ −ψ(w′)} is bounded. (H5) is clear. (H2): h(w′,−ψ(w′)−a+τa) = τ, and for τ > 1 we have t > −ψ(w′). (H3): let x = (x′,t₁), z = (z′,t₂). Equality in the convexity inequality of h is equality in ψ((1−r)x′+rz′) ≤ (1−r)ψ(x′)+rψ(z′), so x′ = z′ by strict convexity; with h(x) = 0 and h(z) = 1 this is (x,z) ∈ 𝓝. (H4): Ω = D, N(w′) = ((w′,−ψ(w′)−a),(w′,−ψ(w′))), Ψ(w′,τ) = (w′,−ψ(w′)−a+τa) with the inverse (w′,t) ↦ (w′,h(w′,t)); in μ(E) = c∫_D∫1_E e^t dt dw′ substitute t = −ψ(w′)−a+τa: σ = c·a·e^{−ψ(w′)}dw′ and η(τ) = e^{−a(1−τ)}. Nonempty relatively open subsets of a convex body D have positive volume. ∎

**Proof for (E₋).** Let Γ = {(y,t): t > 0, y/t ∈ D}, a convex cone; g is positively homogeneous of degree 1 on Γ. For (y₁,t₁), (y₂,t₂) ∈ Γ, v_i = y_i/t_i and (y,t) = (y₁+y₂,t₁+t₂) we have y/t = (t₁v₁+t₂v₂)/t ∈ D and

 (10) g(y,t) = tα((t₁v₁+t₂v₂)/t) ≥ t₁α(v₁)+t₂α(v₂) = g(y₁,t₁)+g(y₂,t₂), with equality only if v₁ = v₂,

because α is strictly concave. So g is concave on Γ, K = {g ≥ 1} is convex and h is convex on K. C = {g ≥ S} = {h ≤ 0}. α is continuous on the compact set D, so 0 < α_min ≤ α ≤ α_max; on K we have t ≥ 1/α_max, so K and {h ≤ q} = {g ≥ S−q(S−1)} are closed, h is continuous on K, and G ⊂ {t < S/α_min} is bounded. (H5) is clear. (H2): x₀+τ(z₀−x₀) = ((S−τ(S−1))/α(v))·(v,1). For τ ≤ 1 its g-value is S−τ(S−1), so h = τ. For τ > 1 either its last coordinate is ≤ 0 or its g-value is < 1. (H3): equality in the convexity inequality of h is equality in (10) for (1−r)x and rz, so x and z lie on the same ray, x = t₁(v,1), z = t₂(v,1), and g(x) = S, g(z) = 1 give t₁ = S/α(v), t₂ = 1/α(v). (H4): Ω = D, Ψ(v,τ) = ((S−τ(S−1))/α(v))·(v,1) with the inverse w = (y,t) ↦ (y/t,h(w)), and N^{-1}(x,z) is y/t for z = (y,t). The map (v,t) ↦ (tv,t) has the Jacobian t^{n−1}, so μ(E) = c∫_D∫1_E(tv,t) t^{1/κ−1}dt dv. Substitute t = (S−τ(S−1))/α(v): σ = c(S−1)α(v)^{−1/κ}dv, η(τ) = (S−τ(S−1))^{1/κ−1}, which is strictly increasing because 1/κ−1 < 0. ∎

**Proof for (E₊).** We use the hypothesis on ∂K in the following form.

 (S) If q ≠ q′ are points of K, then every point of the open segment (q,q′) is an interior point of K.

Indeed, let c ∈ (q,q′) be a boundary point and let H be a supporting hyperplane of K at c. A linear functional whose maximum over K is attained at c is constant on [q,q′], so [q,q′] ⊂ H∩K ⊂ ∂K, which is excluded.

*(H1).* The minimum in the definition of j exists since K is compact. {j ≤ q} = p+q(K−p) for 0 ≤ q ≤ 1 is compact and convex, j ≤ 1, and C = {j ≤ s}. If w_i = p+λ_i(q_i−p) with q_i ∈ K, λ_i = j(w_i), then (1−r)w₁+rw₂ ∈ p+((1−r)λ₁+rλ₂)(K−p) by the convexity of K. So j is convex.

*The needles.* For ω ∈ S^{n−1} let R(ω) = max{ρ ≥ 0: p+ρω ∈ K} and Ω = {ω: R(ω) > 0}. For w = p+ρω ∈ K∖{p}, ρ = |w−p|, the definition gives j(w) = ρ/R(ω). Every point e = p+R(ω)ω, ω ∈ Ω, is in ∂K∖{p}, since the points of the ray beyond e are not in K. Conversely let e = p+ρω ∈ ∂K, ρ > 0. Then ρ = R(ω), since for ρ < R(ω) the point e would be an interior point of K by (S). So N(ω) = (p+sR(ω)ω, p+R(ω)ω) is a bijection from Ω onto 𝓝. If ω₀ ∈ Ω and 0 < ρ < R(ω₀), then p+ρω₀ is an interior point of K by (S), so p+ρω ∈ K and R(ω) ≥ ρ for ω near ω₀. Hence Ω is open in S^{n−1} and R is lower semicontinuous on Ω; it is upper semicontinuous since K is compact. So N is continuous, and the inverse (x,z) ↦ (z−p)/|z−p| is continuous, too.

*(H2)* follows from x₀+τ(z₀−x₀) = p+(s+τ(1−s))R(ω)ω and j(p+ρω) = ρ/R(ω).

*(H3).* By (9) j(x) = s, j(z) = 1, and j((1−r)x+rz) = (1−r)s+r =: λ. Let q = p+(x−p)/s. Then q ∈ K, and (1−r)x+rz = p+λ(c−p) with c = ((1−r)s·q+r·z)/λ ∈ [q,z], and j(c) = 1. If q ≠ z, then c ∈ (q,z) is an interior point of K by (S), so p+λ′(c−p) ∈ K for some λ′ > 1 and j(c) ≤ 1/λ′ < 1, a contradiction. So q = z, x = p+s(z−p), and j(z) = 1 means z = p+R(ω)ω ∈ ∂K∖{p}. Hence (x,z) ∈ 𝓝.

*(H4).* By j(p+ρω) = ρ/R(ω) we have G = {p+ρω: ω ∈ Ω, sR(ω) < ρ ≤ R(ω)}, and Ψ(ω,τ) = p+(s+τ(1−s))R(ω)ω is a continuous bijection from Ω×(0,1] onto G. Its inverse w ↦ ((w−p)/|w−p|, h(w)) is continuous because R is continuous and positive on Ω. The density of μ at p+ρω is c_ω ρ^{1/κ−n} with c_ω = c·ℓ(ω)^{1/κ−n} for κ < 1/n and c_ω = c for κ = 1/n; for ω ∈ Ω we have ℓ(ω) > 0, since R(ω)ω ∈ (K−p)∖{0}. In polar coordinates

 μ(E) = ∫_Ω c_ω ∫_{sR(ω)}^{R(ω)} 1_E(p+ρω) ρ^{1/κ−1} dρ dω,

and ρ = (s+τ(1−s))R(ω) gives (8) with σ = c_ω(1−s)R(ω)^{1/κ}dω and η(τ) = (s+τ(1−s))^{1/κ−1}. Here 1/κ−1 ≥ n−1 ≥ 1, so η is strictly increasing. σ has a positive density on the open subset Ω of the sphere; it is finite since (8) with E = G gives σ(Ω)∫₀¹η dτ = μ(G).

*(H5).* Let w be a relatively interior point of a nondegenerate segment in K. By (S) w is an interior point of K. If w = p and the ball |w̃−p| ≤ ρ₀ is contained in K, then 0 ≤ j(w̃) ≤ |w̃−p|/ρ₀, so j is continuous at p. If w ≠ p, then 0 < j(w) < 1, because p+λ(w−p) ∈ K for some λ > 1; let q = p+(w−p)/j(w) ∈ K and j(w) < λ′ < 1. The point k = p+(w−p)/λ′ belongs to the open segment (p,q), so it is an interior point of K by (S), and w = p+λ′(k−p) is an interior point of p+λ′(K−p) = {j ≤ λ′}. So limsup j ≤ λ′ at w for all λ′ > j(w). ∎

If p ∈ ∂K, then j is not continuous at p (j = 1 on ∂K∖{p}, j(p) = 0). By (S) p is not a relatively interior point of a segment in K; this is why the boundary point p does no harm.

**The needles as sets.** By (H2) a needle [x₀,z₀] meets C only in x₀, and x₀ ≠ z₀. By (H4) the sets [x₀,z₀]∖{x₀} are pairwise disjoint and have the union G = K∖C. The points x₀ are in C, not in G, and different needles have different points x₀: x₀ determines ω (the direction of x₀−p in (E₊), the first coordinates of x₀ in (E₀), the direction of x₀ in (E₋)). So the needles are pairwise disjoint. This proves the statement about 𝓝 which precedes Theorem 2.

### 4.2 The first statement of Theorem 2

**Lemma 9.** μ is κ-concave, C is closed, 0 < μ(C) < 1, and the closed set A₀ = {h ≤ 1−δ} has the measure μ(A₀) = φ(μ(C)).

*Proof.* The densities are integrable: in (E₊) the density is bounded and K is bounded, in (E₀) ∫∫e^t dt dw′ = ∫_D e^{−ψ}dw′ < ∞, in (E₋) ∫_D∫_{1/α(v)}^∞ t^{1/κ−1}dt dv = |κ|∫_D α^{−1/κ}dv < ∞.
By Borell's theorem a probability measure with a density f is κ-concave if f = 0 outside a convex set K₀ and on K₀ f is positive and: constant for κ = 1/n; f^γ is concave for 0 < κ < 1/n; log f is concave for κ = 0; f^γ is convex for κ < 0; here γ = κ/(1−nκ), that is, 1/γ = 1/κ−n. In (E₊) with κ < 1/n let K₀ = K∖{p}; this is convex because p ∈ ∂K is an extreme point of K by (S), and f^γ = c^γℓ(w−p) is affine on K₀. In (E₀) log f = t+log c on K₀ = K. In (E₋) f^γ = c^γt is linear on K₀ = K.
The sets C and A₀ are closed by (H1). Next, change of variables gives
* (E₊): μ(p+λ(K−p)) = λ^{1/κ} for 0 < λ ≤ 1, since the density is homogeneous of degree 1/κ−n with respect to p (degree 0 if κ = 1/n);
* (E₀): μ({t ≤ −ψ(w′)−qa}) = e^{−qa} for q ≥ 0;
* (E₋): for λ ≥ 1 we have {g ≥ λ} = λK and μ(λK) = λ^{1/κ}, since the density is homogeneous of degree 1/κ−n.

So μ(C) = s^{1/κ}, e^{−a}, S^{1/κ} in the three cases, and this is in (0,1). The condition h ≤ 1−δ means j ≤ δs+1−δ, t+ψ(w′) ≤ −δa, g ≥ δS+1−δ. Hence μ(A₀) = (δs+1−δ)^{1/κ}, e^{−δa}, (δS+1−δ)^{1/κ}, and with u = μ(C), u^κ = s respectively u^κ = S, this is φ(u) in each case. ∎

## 5. Proof of Theorem 2

Let A₀ = {h ≤ 1−δ} and B₀ = K∖A₀ = {h > 1−δ}. By (H2) and (H4)

 (11) A₀∖C = Ψ(Ω×(0,1−δ]), B₀ = Ψ(Ω×(1−δ,1]).

### 5.1 The set A₀ and its cases of equality

**Lemma 10.** A₀ satisfies (1) for all (x,z) ∈ C×K. If (x,z) ∈ C×K, x ≠ z, and mes(A₀∩[x,z]) = (1−δ)|x−z|, then (x,z) ∈ 𝓝.

*Proof.* Let q(r) = h((1−r)x+rz), 0 ≤ r ≤ 1. By (9), q(r) ≤ r, so (1−r)x+rz ∈ A₀ for r ≤ 1−δ. This is (1). Suppose that equality holds. q is convex and q(0) ≤ 0, so {q ≤ 1−δ} is an interval which contains [0,1−δ]; it has length 1−δ, hence q > 1−δ on (1−δ,1]. A convex function on [0,1] is continuous on (0,1), so q(1−δ) ≥ 1−δ, and with (9) q(1−δ) = 1−δ. Now (H3) with r = 1−δ gives (x,z) ∈ 𝓝. ∎

With Lemma 9 this proves the first statement of Theorem 2.

### 5.2 An optimal decomposition

Let η₁ = η(1−δ) > 0 and let N_#σ be the image of σ on 𝓝. Put

 (12) m₁ = η₁·N_#σ, θ₁(Ψ(ω,τ)) = min(1, η(τ)/η₁), ν₁ = Ψ_#( σ⊗(η(τ)−η₁)⁺dτ ).

𝓝 is σ-compact, hence a Borel set, and it does not meet {x=z}. By definition λ_{m₁} = Ψ_#(η₁σ⊗dτ). Since η = (η−η₁)⁺+η₁·min(1,η/η₁), (8) shows μ⌞G = ν₁+θ₁λ_{m₁}. So this is a needle decomposition along C×K, carried by 𝓝. As η is increasing, (η−η₁)⁺ = 0 for τ ≤ 1−δ, and its value is

 (13) σ(Ω)·( ∫_{1−δ}^1 (η−η₁)dτ+δη₁ ) = σ(Ω)∫_{1−δ}^1 η dτ = μ(B₀) = 1−φ(μ(C)).

### 5.3 Proof of (c)

Let (ν₀,m,θ) be a needle decomposition of μ along C×K with value w ≤ 1−φ(μ(C)) = μ(B₀). Apply (3) with B = B₀. The left side is ≤ 0, and by Lemma 10 the three terms on the right are ≥ 0. So all of them vanish:

 (14) ν₀(G∖B₀) = 0; θ = 1 λ_m-almost everywhere on B₀; mes(B₀∩[x,z]) = δ|x−z| for m-almost all (x,z).

By the third statement and Lemma 10, m-almost all (x,z) belong to 𝓝, so **m is carried by 𝓝**. Let m̃ be the image of m under N^{-1}: 𝓝 → Ω. Then λ_m = Ψ_#(m̃⊗dτ). The first two statements of (14) and (2) give

 (15) μ = θλ_m ≤ λ_m on A₀∖C, μ = ν₀+λ_m ≥ λ_m on B₀.

Let O ⊂ Ω be a Borel set and 0 < t < min(δ,1−δ). The set E = Ψ(O×(1−δ−t,1−δ]) is contained in A₀∖C, so by (8) and (15)

 σ(O)·t·η(1−δ−t) ≤ μ(E) ≤ λ_m(E) = t·m̃(O),

and E′ = Ψ(O×(1−δ,1−δ+t]) is contained in B₀, so

 t·m̃(O) = λ_m(E′) ≤ μ(E′) ≤ σ(O)·t·η(1−δ+t).

Divide by t and let t → 0. Since η is continuous, m̃(O) = η(1−δ)σ(O). So **m = η₁·N_#σ = m₁, and m is unique**. By (14) and (15), ν₀ = 0 on A₀∖C and ν₀ = μ−λ_m on B₀, so **ν₀ is unique**, too. (θ is unique up to μ-null sets: λ_m has the same null sets as μ on G.)

*Support.* Let U be a neighbourhood of N(ω₀) ∈ 𝓝. N is continuous, so N^{-1}(U) contains a nonempty relatively open subset of Ω, and m(U) ≥ η₁σ(N^{-1}(U)) > 0 by (H4). So the support of m contains 𝓝. ∎

By (13) the value of every such decomposition is exactly 1−φ(μ(C)).

### 5.4 Proof of (a)

*If.* Let the closure of 𝓕 contain 𝓝, and let A be a closed set with (1) on 𝓕. By Lemma 6, (1) holds on 𝓝. The decomposition (12) is carried by 𝓝, so Lemma 1 gives μ(A) ≥ 1−(1−φ(μ(C))) = φ(μ(C)).

*Only if.* Let 𝓕 be sufficient and let 𝓕̄ be its closure in C×K. By (7) 𝓕̄ is sufficient. By Theorem 1 there is a needle decomposition (ν₀,m,θ) of μ along 𝓕̄ with value ≤ 1−φ(μ(C)). Extend m by 0; this is a needle decomposition along C×K. By (c) every neighbourhood of every point of 𝓝 has positive m-measure. But m((C×K)∖𝓕̄) = 0 and 𝓕̄ is closed. So 𝓝 ⊂ 𝓕̄. ∎

### 5.5 Proof of (b)

By Lemma 7, π is sufficient if and only if 𝓕_π is sufficient, and by (a), as 𝓕_π is closed, if and only if 𝓝 ⊂ 𝓕_π. We show that 𝓝 ⊂ 𝓕_π is equivalent to 𝓝 ⊂ supp π. Since supp π ⊂ 𝓕_π (take z = y), one direction is clear. Let (x₀,z₀) ∈ 𝓝 ∩ 𝓕_π. There are (x_k,y_k) ∈ supp π and z_k ∈ [x_k,y_k] with (x_k,z_k) → (x₀,z₀). As x₀ ≠ z₀, we may assume x_k ≠ z_k and write y_k = x_k+τ_k(z_k−x_k), τ_k ≥ 1. If τ_k does not tend to 1, then there is τ > 1 with τ ≤ τ_k for infinitely many k; for these k the point x_k+τ(z_k−x_k) belongs to [x_k,y_k] ⊂ K, and since K is closed, x₀+τ(z₀−x₀) ∈ K. This contradicts (H2). So τ_k → 1, y_k → z₀, and (x₀,z₀) ∈ supp π because supp π is closed. ∎

**Theorem 2 is proved.**

### 5.6 A second proof of "only if" in (a), by an explicit set

This proof uses neither Theorem 1 nor (c); it is an independent check of the necessity and works for closed A directly. Let (x₀,z₀) ∈ 𝓝 be outside the closure of 𝓕, and let U be an open neighbourhood of (x₀,z₀) in C×K with U∩𝓕 = ∅. Let y₀ = x₀+(1−δ)(z₀−x₀). By (H2) h(y₀) = 1−δ, so y₀ ∈ A₀∖C.

*Claim.* There is e₀ > 0 such that mes(A₀∩[x,z]) ≥ (1−δ)|x−z|+e₀ for all (x,z) ∈ (C×K)∖U with dist(y₀,[x,z]) < e₀.

Suppose not. Then there are (x_k,z_k) ∈ (C×K)∖U and y_k ∈ [x_k,z_k] with y_k → y₀ and e_k = mes(A₀∩[x_k,z_k])−(1−δ)|x_k−z_k| → 0; by Lemma 10, e_k ≥ 0. The set K∖A₀ ⊂ G has a finite diameter Δ by (H1), so mes([x_k,z_k]∖A₀) ≤ Δ and δ|x_k−z_k| = mes([x_k,z_k]∖A₀)+e_k ≤ Δ+e_k. So the sequences x_k, z_k are bounded, also for unbounded K, and we may assume (x_k,z_k) → (x,z) ∈ (C×K)∖U. Then y₀ ∈ [x,z]. Since y₀ ∉ C we have x ≠ y₀ and x ≠ z. By (9) and the convexity of h, A₀∩[x_k,z_k] consists of the points (1−r)x_k+rz_k with 0 ≤ r ≤ r_k, where r_k ≥ 1−δ and (r_k−1+δ)|x_k−z_k| = e_k → 0. So r_k → 1−δ. Let 1−δ < r < 1. For large k we have r > r_k, so h((1−r)x_k+rz_k) > 1−δ, and by (H5) h((1−r)x+rz) ≥ 1−δ. Let r → 1−δ; a convex function is continuous inside its interval, so h(δx+(1−δ)z) ≥ 1−δ, and by (9) equality holds. By (H3), (x,z) ∈ 𝓝. As y₀ ∈ [x,z]∩[x₀,z₀] and the needles are pairwise disjoint, (x,z) = (x₀,z₀) ∈ U, a contradiction. This proves the claim.

Let 0 < t < min(e₀/2, dist(y₀,C)) and A = A₀∖{|w−y₀| < t}. A is closed and contains C. Let (x,z) ∈ 𝓕; then (x,z) ∉ U. If [x,z] does not meet the ball, then (1) holds for A since it holds for A₀. If it meets the ball, then mes(A∩[x,z]) ≥ mes(A₀∩[x,z])−2t ≥ (1−δ)|x−z|+e₀−2t ≥ (1−δ)|x−z|. The convex closed set A₀ has positive volume, so it is the closure of its interior, and the density of μ is positive in the interior of K. So the ball around y₀ ∈ A₀ contains a part of A₀ of positive measure, and μ(A) < μ(A₀) = φ(μ(C)). So 𝓕 is not sufficient. ∎

## 6. Corollaries 3 and 4

**Proof of Corollary 3.** Let π = (id,T)_#μ_C. By Theorem 2 (b), (x₀,z₀) ∈ supp π, so the open set {(x,z) ∈ C×K: |x−x₀| < ε, |z−z₀| < ε} has positive π-measure. This is the μ_C-measure of {x ∈ C: |x−x₀| < ε, |T(x)−z₀| < ε}. (So the set has positive μ-measure and positive volume.) For ε = 1/k choose a point x_k in this set. Then x_k → x₀ and T(x_k) → z₀; if T is continuous at x₀, then T(x₀) = z₀. ∎

**Proof of Corollary 4.** Take
* for 0 < κ ≤ 1/n: K = {w: |w−e_n| ≤ 1} with the last unit vector e_n, p = 0 ∈ ∂K, ℓ(w) = w_n (on K∖{0} we have 2w_n ≥ |w|² > 0), density c·w_n^{1/κ−n}, constant for κ = 1/n, and C = sK with s = u^κ;
* for κ = 0: (E₀) with the closed unit ball D ⊂ ℝ^{n−1}, ψ(w′) = |w′|², a = −log u;
* for κ < 0: (E₋) with the same D, α(v) = 2−|v|², S = u^κ.

By Lemma 9 μ is κ-concave and μ(C) = u. By §4 the needles in 𝓝 are pairwise disjoint and decompose K∖C, and by Theorem 2 (b) the support of every sufficient plan contains all of them. A proof is, by Theorem 1 and Corollary 1, a needle decomposition along some closed family with value ≤ 1−φ(u). It is also a needle decomposition along C×K, so by (c) its measure m is carried by 𝓝 and is the measure m₁ in (12). ∎

The statement is not empty: the maps T₀(x) = p+(x−p)/s in (E₊), T₀(w′,t) = (w′,t+a) in (E₀), T₀(x) = x/S in (E₋) are continuous, map C onto K, push μ_C to μ (homogeneity of the density), and T₀(x₀) = z₀ for all needles; supp μ_C = C, so the support of the plan is the graph of T₀, which contains 𝓝. By (b) this plan is sufficient. The product plan μ_C⊗μ has the support C×K and is sufficient, too.

## 7. Where the hypotheses are needed; cautions

### 7.1 Plans: closed sets A cannot be replaced by Borel sets

In Theorem 1 the closed and the Borel versions agree, because 𝓕 is closed. For plans they do not: (I_π) speaks about π-almost all pairs, and for a Borel set A it does not imply (1) on 𝓕_π. **Example** (n = 2, κ = 1/2). K is the closed unit disc, μ is uniform, p = 0, C = sK. Let O ⊂ S¹ be open and dense, O = −O, with normalized arc length |O|, which can be as small as we like. Let V = {x ∈ C∖{0}: x/|x| ∈ O} = −V and

 T(x) = x/s for x ∈ V, T(x) = −x/s for x ∈ C∖V.

For a Borel set E ⊂ K, T^{-1}(E) = (V∩sE) ∪ −((C∖V)∩sE) has the area of sE, so T_#μ_C = μ. Let π be the plan of T. For ω ∈ O and 0 < ρ < s the pair (ρω,ρω/s) is in supp π (T is continuous on the open set V∖∂C). Let ρ → s; since O is dense and supp π is closed, 𝓝 = {(sω,ω)} ⊂ supp π. By Theorem 2 (b), π is sufficient.
Now let t₀ = max(s, 1−δ(1+s)), B = {w ∈ K: |w| > t₀, w/|w| ∉ O}, A = K∖B. A is a Borel set, C ⊂ A, and (I_π) holds, even for all x ∈ C. For x ∈ V the segment [x,x/s] does not meet B. For x ∈ C∖V and z ∈ [x,−x/s] either [x,z] ⊂ C, or z = −ρx/|x| with 0 < ρ ≤ |x|/s ≤ 1. In the second case |x−z| = |x|+ρ ≥ (1+s)ρ and mes(B∩[x,z]) ≤ (ρ−t₀)⁺ ≤ δ(1+s)ρ; the last inequality is trivial if δ(1+s) ≥ 1, and otherwise ρ−t₀ ≤ ρ−(1−δ(1+s)) ≤ ρ−ρ(1−δ(1+s)). But t₀ < 1−δ(1−s), so for small |O|

 μ(A) = 1−(1−|O|)(1−t₀²) < (1−δ(1−s))² = φ(μ(C)).

So a sufficient plan does not prove the inequality for all Borel sets A with (I_π): in Corollary 1 ("if") and in Theorem 2 (b) ("if") it is essential that only closed sets are tested, as the statement does. The "only if" parts are not affected, as the statement says.

### 7.2 Families which are not closed

Let Ω₀ ⊂ Ω be countable and dense and 𝓕 = N(Ω₀). The closure of 𝓕 contains 𝓝, so 𝓕 is sufficient. But the Borel set A = C∪⋃_{ω∈Ω₀}[x_ω,z_ω] satisfies (1) on 𝓕 and μ(A) = μ(C) < φ(μ(C)). So "𝓕 closed" in Theorem 1 (ii) and "A closed" in Theorem 2 (a) cannot be dropped.

*The closure in 𝓕_π* is needed for unbounded K. Let n = 1, K = [0,∞), C = [0,1], let μ have a positive density, decreasing on (1,∞), and let T: [0,1) → [0,∞) be increasing with T_#μ_C = μ (T(1) is arbitrary). The pairs (x,z), x < 1, z ∈ [x,T(x)], do not contain the needles (1,z), z > 1, but 𝓕_π does. With the needles (1,z) the measure μ on G has a decomposition with ν₀ = 0, θ = 1 and value δμ(G) (a decreasing density which tends to 0 is a mixture of uniform densities on the intervals [1,z]). With needles that start at x < 1 every value is > δμ(G), since the part of [x,z] outside C is shorter than |x−z|.

### 7.3 Strict convexity is needed in Theorem 2

Let ψ ≡ 0 instead of a strictly convex ψ in (E₀): n = 2, D = [−1,1], K = D×(−∞,0], density c·e^t, C = D×(−∞,−a]. For v ∈ D and small ε > 0 let ζ(v) = 1−v² and x_v = (v−(1−δ)εζ(v),−a) ∈ C, z_v = (v+δεζ(v),0) ∈ K. The family 𝓕₁ = {(x_v,z_v): v ∈ D} is compact and contains no vertical needle with |v| < 1. Let m be the image of c·a·e^{−δa}dv on 𝓕₁. At the height t = −a+τa the point of [x_v,z_v] has the first coordinate v+(τ−1+δ)εζ(v), so the density of μ divided by the density of λ_m at this point is

 g(v,τ) = e^{a(τ−1+δ)}(1+(τ−1+δ)εζ′(v)).

g = 1 for τ = 1−δ, and g is increasing in τ if 2ε(a+1) < a. So θ = min(1,g), ν₀ = (μ−λ_m)⁺ is a needle decomposition, ν₀ lives on τ > 1−δ, and its value is μ(τ>1−δ)−λ_m(τ>1−δ)+δm(𝓕₁) = μ(τ>1−δ) = 1−φ(μ(C)). So 𝓕₁ is sufficient, and (a) and the uniqueness in (c) are false for ψ ≡ 0. This also shows that the proof must use strict convexity; here it is used only in (H3), (S) and (10).

### 7.4 Small remarks on the text of the statements

* (E₊) with p ∈ ∂K: 𝓝 is not closed. Its closure is 𝓝∪{(p,p)}, because e ↦ (p+s(e−p),e) is continuous on the compact set ∂K and p is not an isolated point of ∂K (n ≥ 2). The pair (p,p) has x = z, so it carries no condition and no needle; m lives on 𝓕∖{x=z}. In all other cases 𝓝 is compact. No claim is affected: Theorem 2 (a) speaks about the closure of 𝓕, and a decomposition "along 𝓝" is a decomposition along the closed family 𝓝∪{(p,p)}.
* Needles over ∂D in (E₀), (E₋): Lemma 8, (c) and §5.6 treat them like all others; what is used is that ψ and α are continuous on the closed set D and that relatively open subsets of D have positive volume.
* The uniqueness in (c) concerns ν₀ and m, as stated. The function θ is unique only up to μ-null subsets of G.
* The remark "for κ > 1/n there is no κ-concave probability measure with a density on ℝⁿ" is correct. Let μ be κ-concave with κ > 1/n and density f, let x be a Lebesgue point of f with f(x) < ∞ and μ(|w−x| < ε) > 0 for all ε > 0. Denote by B(ρ) the closed ball of radius ρ about x. For 0 < t < 1 κ-concavity for the sets B(ε) and B(1) gives μ(B((1−t)ε+t)) ≥ t^{1/κ}μ(B(1)); let ε → 0: μ(B(t)) ≥ t^{1/κ}μ(B(1)). But μ(B(t)) ≤ const·tⁿ for small t, and 1/κ < n, a contradiction for t → 0.
* The set A₀ is not claimed to be the only optimal set, and this is not needed.

**Corrections of the statements: none is necessary.** For the readers it would help to say explicitly in Corollary 1 and Theorem 2 (b) that "sufficient" for a plan refers to closed sets A, and that for Borel sets with (I_π) the "if" parts are false (§7.1).

### 7.5 Checklist of the suspected weak points

| Suspected failure | Outcome |
|---|---|
| Theorem 1, (i) ⇒ (ii): a Borel set beats all closed sets | impossible for closed 𝓕 by (6); possible for non-closed 𝓕 (§7.2) |
| Theorem 1, (i) ⇒ (iii): optimal f with values strictly between 0 and 1, but A must be a set | Lemmas 2 and 3: open sets E_ε imitate f on all segments at the same time |
| Theorem 1: loss of mass at infinity (unbounded K) or at the diagonal {x=z} | excluded by Lemma 4 (Sf ∈ C₀(𝓕′)); lost mass would only lower the value |
| Corollary 1: (I_π) holds only π-almost everywhere | harmless for closed A (Lemmas 6, 7), fatal for Borel A (§7.1) |
| Corollary 1: is the closure in 𝓕_π needed? | yes for unbounded K (§7.2) |
| (E₊), p ∈ ∂K: the gauge j is discontinuous at p | only (H5) is used, and p is an extreme point |
| (E₀), (E₋): needles over ∂D, pairs with x far away | same proof; G is bounded, so far pairs have a large excess (§5.6) |
| Theorem 2 without strict convexity | (a) and (c) fail (§7.3) |

## 8. Table and verdict

Hints used: none. Literature used: Hahn-Banach theorem, Riesz theorem, Borell's characterization of κ-concave measures (only for "μ is κ-concave" in Lemma 9), supporting hyperplanes. The sharp dilation inequality of Bobkov and Nazarov itself is not used anywhere.

| Claim | Result | Where |
|---|---|---|
| Theorem 1, (iii) ⇒ (ii) ⇒ (i) | PROVED INDEPENDENTLY | Lemma 1 |
| Theorem 1, (i) ⇒ (iii), equality of the two infima, minimum attained | PROVED INDEPENDENTLY | Lemmas 2-5, §2.6 |
| Corollary 1 (plans) | PROVED INDEPENDENTLY | Lemmas 6, 7, §3 |
| Corollary 2 (full information) | PROVED INDEPENDENTLY | §3 |
| Statement on 𝓝 before Theorem 2 (disjoint, cover K∖C) | PROVED INDEPENDENTLY | Lemma 8, §4.1 |
| Theorem 2, first statement (κ-concave, C closed, 0 < μ(C) < 1, A₀) | PROVED INDEPENDENTLY | Lemmas 9, 10 |
| Theorem 2 (a) | PROVED INDEPENDENTLY (the "only if" part twice) | §5.4, §5.6 |
| Theorem 2 (b) | PROVED INDEPENDENTLY | §5.5 |
| Theorem 2 (c), with explicit formulas for ν₀ and m | PROVED INDEPENDENTLY | §§5.2, 5.3 |
| Corollary 3 (maps) | PROVED INDEPENDENTLY | §6 |
| Corollary 4 | PROVED INDEPENDENTLY | §6 |

REFUTED: nothing. NOT PROVED: nothing. PROVED WITH HINT: nothing.

**Overall verdict.** All claims are correct as stated, with complete proofs above. No correction is necessary. Cautions: (1) for plans, "sufficient" must be read with closed sets A, as defined; for Borel sets with (I_π) the "if" parts of Corollary 1 and of Theorem 2 (b) are false (§7.1); (2) in Theorem 1 (ii) the closedness of 𝓕 is essential (§7.2); (3) without strict convexity Theorem 2 (a) and (c) are false (§7.3).

Finished at 1:16 PM PT, Tuesday 29 December 2026.
