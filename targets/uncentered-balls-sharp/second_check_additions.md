Curated by Paata Ivanisvili

# Second check of the additions (N029): `blind_reconstruction_A.md`, Sections 5.1 and 7; `addendum_B.md`, Sections 1–4

22 December 2026, PT, started 02:24. Read: `blind_reconstruction_A.md` (md5 38370c24ffc346e43ee2f6b65c3b75a5), `addendum_B.md` (md5 9e72fe7a81ba9f0a7a19ba752caaf5bb), both completely; the sheets N024 and N029; `paper/maximal-lower-bound`, Sections 2 and 6; the source (arXiv:1602.05895v1). `audit_hostile_A.md` was not opened. Every step was derived again.

## 1. Verdicts

| Item | Verdict | Remark |
|---|---|---|
| A, 5.1: for parallelepipeds with sides parallel to n fixed vectors (p/(p−1))^{1/p} is best possible, for all n and p | **VALID** | already known from N024; this is a new, shorter proof |
| A, 7: strict inequality; for balls the infima p/(p−1) and 1/t are not attained | **VALID** | |
| B, 1 (Theorem B1 for all s > 0, Lemma B2) | **VALID WITH FIXES** | F1, F2 |
| B, 2 (Theorem B3: λp/(p−1) ≤ inf ≤ p/(p−1); Remarks (a)–(d)) | **VALID WITH FIXES** | F3, F4 |
| B, 3 (Theorem B4: smooth strictly convex norms, ℓ_q^n) | **VALID** | |
| B, 4 (Proposition B5: no extremizers for n = 1 and for parallelepipeds) | **VALID** | F5: the same for sets |

No gap and no false statement was found. The fixes are one word, one missing sentence, one number, one wording and one addition.

**The sentence in the source.** After Corollary 1 (Section 1.2, p. 3 of the arXiv version): "We wonder if the constant (p/(p−1))^{1/p} is the best possible in Corollary 1." So Section 5.1 answers exactly this question. But the answer is not new in this collection: N024 (`paper/maximal-lower-bound`, Theorem 1.1) has it for every n. On the sheet the credit must go to N024. The published version was not accessible to me; the sheet N024 quotes the same sentence.

## 2. Fixes

- **F1 (B, Section 1, end of the statement and Lemma B2).** Replace "all measurable f ≥ 0" by "all Borel functions f ≥ 0". The average over a sphere may see a null set (for n = 1 and s = 1 the points a ± d(a) are boundary points of U for half of all a). For s ≠ 1 formula (1) shows that the measure E ↦ ∫_U⟨1_E⟩_{∂B(a,sd(a))}da is absolutely continuous, so there "measurable" is right after all, and Theorem B3 is not affected.
- **F2 (B, Section 1, end of the proof).** Add: "For s = 1 and f ↑ 1 we get m(U) = |U| < ∞. So both sides of (1) are continuous for uniform convergence with supports in a fixed compact set, and (1) holds for all f ∈ C_c(ℝⁿ)." (m(U) = |U| is used later, but not derived.) Also useful: for 0 < s < 1 the formula in the form ∫_U f = s²∫⟨f⟩_{B(a,sd)}dm + (1−s²)∫⟨f⟩_{∂B(a,sd)}da holds for all Borel f ≥ 0 as well.
- **F3 (B, Remark (a)).** "n = 2: λ < 0.4" → "n = 2: λ < 0.397". The root of λ log(1+1/λ) = 1/2 is 0.39795. (n = 3: 0.2961.)
- **F4 (B, Remark (c)), wording.** Say which inequality is meant: "If ∫_{M_λf>t}f ≤ C(λ)t|{M_λf>t}| holds for balls in all dimensions, then C(λ) ≥ 1/(3eλ) for 0 < λ ≤ 1/3." Proof: n = ⌊1/λ⌋ ≥ 3, f = |x|^{2−n}, c ≤ (1+λ)^{n−1} < e, and n/(2c) ≥ (1/λ−1)/(2e) ≥ 1/(3eλ).
- **F5 (A, 5.1, and B, Section 4), addition.** For the family 𝒬 of parallelepipeds inf_E|{M_𝒬1_E > t}|/|E| is *equal* to 1/t for 0 < t < 1, and it is not attained. Lower bound: by slicing and the rising sun lemma |{M_𝒬1_E > t}| ≥ ∫|{M1_{E_{x'}} > t}|dx' ≥ |E|/t. If equality holds, then almost every slice has equality, and the argument of B5 for n = 1 gives 1_{E_{x'}} ≤ t < 1 a.e., so |E| = 0.

## 3. Section 5.1 (parallelepipeds)

*Reduction to boxes:* linear change of variables. *Class 𝒢:* the intersection of a convex polytope in (0,1)ⁿ with P_δ is a finite union of disjoint open convex polytopes, so 𝒢 is stable. *(i)* Along the longest side e_i of R the sum x_1+…+x_n moves with speed one, so 1_{P_δ}−θ has period δ and mean 0 on the line; at most L intervals per line, cross-section |R|/a_i. If R contains x with dist(x, Ḡ) > ε and meets G, then √n·a_i ≥ diam R > ε. *(ii)* For the j-th side I, ℓ = |I∩(0,1)| ≤ 1 and |I| ≥ ℓ+D, so the ratio is at most 1/(1+D). *(iii)* The three cases x ∉ [0,1]ⁿ, some a_i > 2, all a_i ≤ 2; in the last one the box R∩(x+[−r,r]ⁿ) has sides at least min(a_i,r) and does not meet G, and min(a_i,r)/a_i ≥ r/2. So M_𝒬1_G ≤ max(1/2, 1−(r/2)ⁿ) < 1 off Ḡ.
*Lemma 5:* first δ → 0 with fixed ε (continuity from above, all sets are bounded by (ii)), then ε → 0. *Lemma 6:* the induction (N,k) → (N−1,k−1) → … → (N−k,0) uses only indices with 1 ≤ k' ≤ j'. *Integration:* for θ^k ≤ t < θ^{k−1}, θ^{−k} = θ^{−1}θ^{−(k−1)} < θ^{−1}t^{−1}; for t < θ^N the bound on L^q, 1 < q < p, for the strong maximal function. The order of the choices (θ, then N, then τ) is right. Together with Corollary 1 of the source the infimum is p/(p−1).
Compared with N024 (nested cubes with the pattern a_1+…+a_n ≡ 0 mod m) the oblique strips save the counting lemma; Section 5.3 of that paper has a sketch with diagonal slabs.

## 4. Section 7 (no extremizers for balls)

*Step 1.* ∂_ρ(ρ∂_ρV−nV) = ρⁿ∂_ρA = div_a(ρ∇_aV); the pair (ρ∂_ρV−nV, ρ∇_aV) has the same structure as (A,G) in Proposition 2, and k_s → 0 as s → 0, since V = O(ρⁿ). With |∇d| = 1: ∫(d∇d·∇v−nv) = 0; ½Δd² = 1+dΔd gives ∫v dλ = (n−1)∫v+(n+1)∫v = 2n∫v. Test: interval of length ℓ, λ = ℓδ_{ℓ/2}, |Ω_y| = ℓ/2, both sides are ℓ.
*Step 2.* μ(Ω_y) = (σ−ελ(Ω_y)+2nε|Ω_y|)/σ = 1; ν−ελ = (d^{−n}−ε)λ ≥ 0. Tonelli applies because ∫|φ|μ(Ω_y)dy = ‖φ‖_1. So v = 0 a.e., and v is continuous.
*Step 3.* PV = 0 from (2.2). Green's formula over Γ: the field has the ρ-component wV_ρ−w_ρV−((n−1)/ρ)wV and the a-component −(w∇_aV−V∇_aw), and the graph ρ = d(a) contributes [ρ-component −∇d·(a-component)]; with ∇d·∇v = ∇d·∇_aV+V_ρ this is (7.2). The support of w̃ is compact in U, because w = 0 for small ρ. After the integration by parts the right side depends on φ only through v (the point named in Section 10 of the file); density of C_c^∞(U) in L¹(U) is enough. Extension by zero solves the equation because the graph is characteristic (|∇d| = 1). Energy: e' = ∫_{∂B}(g_ρ²+|∇g|²+2g_ρ∂_Ng)+(2(n−1)/ρ)∫_Bg_ρ² ≥ 0 and e(D_0+1) = 0, so e = 0 on [ρ_0,D_0+1]. Regularity of g: C^∞ in a, C² in ρ by the equation. For n = 1 the same proof works.
*Step 4.* Equality for one t with 0 < |U| < ∞ is impossible. For f ∈ L^p, equality in the norm inequality would force equality for almost every t ∈ (0,‖Mf‖_∞). Correct.

## 5. Addendum B

**Theorem B1.** Step 1: both sides equal d(ω·∇f)(1+s∇d·ω)+f_s∇d·ω. The field f_s d ω is Lipschitz, bounded in space, and zero outside U, so its divergence has integral zero over U. Step 2: 1+s∇d·ω = s(∇d·ω+s)+(1−s²) and (sd)^{n−1}: the factor s^{2−n}d^{1−n} is right. Step 3: ∇ψ = a−d∇d, the terms ±n∫d^{−n}v cancel; cut-off: |d^{1−n}v_s| ≤ Cd, |∇χ_ε| = 1/ε on {ε < d < 2ε}, and |{0 < d < 2ε}| → 0; d^{1−n}∇d·∇v_s is bounded on U, |U| < ∞. Constants: v_s = (σ/n)sⁿdⁿ⟨f⟩. Checked independently: n = 1 for a general f and all s by hand; the unit ball with f = |y|², |y|⁴, n = 2, 3, 5, s = 0.3, 1.7, 4: equality to 12 digits.

**Lemma B2.** Φ(U) ⊃ U by the intermediate value theorem; |det DΦ| = |1+s∇d·ω| ≤ 1+s; area formula.

**Theorem B3.** For a ∈ U a nearest point z ∉ U satisfies |z−a| = λ·s d(a), s = 1/λ, so ⟨f⟩_{B(a,sd(a))} ≤ M_λf(z) ≤ t. By (1) and Lemma B2, s²t|U| ≥ (1+(s²−1)/(1+s))∫_Uf = s∫_Uf. The set U is open (enlarge the radius a little). Upper bound: M_λ ≤ M_1 and Theorem 3(a) of the target. Remark (b): λp/(p−1) > 1 if and only if p < 1/(1−λ). Remark (c): Newton's formula r^{2−n}(1+½(n−2)(1−|a|²/r²)), 1−q² ≤ 2(1−q) ≤ 2(1+λ)(ρ−1) with q = |a|/r ≥ (1+λ)/ρ−λ, Bernoulli; the integral of f over the level ball is n/(2c) times t|{M_λf > t}|. Remark (d): the interval is [−ℓ(1−λ)/(1+λ), ℓ], its centre has distance λ times its half length from 0; for a disc r = 2/(1+λ), and 4λ ≤ (1+λ)². All correct. The bound does not contradict the results on λ → 0 (there p is fixed and the bound is below 1).

**Theorem B4.** ∇d(a) = e° by comparison with one nearest point; the duality map e ↦ e° is injective because K is strictly convex, so the nearest point is unique a.e. N dS = ω°dκ, N·ω dS = dκ, κ(∂K) = n|K|. ∇v = d^{n−1}∫φ(a+dω)(ω°+e°)dκ. div(d^{−n}(a−π)) = −d^{−n}div π, since ∇d·(a−π) = d. Sign of div π: on the wall between the cells of z_i and z_j the jump of π is d(e_i−e_j) and the normal is e_i°−e_j° ≠ 0; the product is a sum of two non-negative numbers; triple points form a set of codimension two, because three different points of the dual sphere are not collinear. Limit: nearest points in finite nets converge at all a with a unique nearest point. m_K(U) = |U|: the point ω = −e (nearest point) has weight 1+e·(−e)° = 0, which settles n = 1. The passage from e°·ω to e·ω° costs C(K). ℓ_q: h(x,y) = F(x)−F(y)−F'(y)(x−y) with F = |x|^q/q; near the diagonal the quotient is F''(ξ_1)/F''(ξ_2) → 1; away from it h_q → h_2 = ½(x−y)² uniformly; so γ(q) < ∞ and γ(q) → 1. Numbers for γ confirmed (1.307, 1.135, 1.121, 1.245, 2.297, 3.732).

**Proposition B5.** End points of the components of U are not in U, so ∫_a^x f ≤ t(x−a) and ∫_x^b f ≤ t(b−x); equality in the sum forces equality for all x, f = t a.e. on U, f ≤ t a.e., Mf ≤ t, U = ∅. For n ≥ 2 slicing (Lemma 2.5 of `paper/maximal-lower-bound`, number checked). This settles Problem 6.1 of that paper (negative answer). Section 7 of A gives the case n = 1 a second time.

## 6. Novelty

Searched again (arXiv listing, web): no earlier source for Theorems B1 (s ≠ 1), B3, B4 or for the attainment. The convexity of |a|²−d(a)² is classical (E. Asplund). New as far as I can tell; B1 with s ≠ 1 is a routine extension of the case s = 1.

## 7. Sentences that may go on the sheet

**N029, new item after (ix):**

```latex
\item[(x)] \emph{Euclidean balls, every $\lambda\in(0,1]$.} For all $n\ge1$, $0\le f\in L^1_{\rm loc}(\R^n)$ and $t>0$
\[
\int_{\{M_\lambda f>t\}}f\,dx\le\frac1\lambda\,t\,|\{M_\lambda f>t\}| .
\]
Hence for every $n\ge1$ and $1<p<\infty$
\[
\frac{\lambda p}{p-1}\le\inf_{0\le f\in L^p,\,f\ne0}\frac{\|M_\lambda f\|_p^p}{\|f\|_p^p}\le\frac p{p-1} .
\]
So for balls the best constant tends to $\frac p{p-1}$ as $\lambda\to1$, uniformly in $n$. (The lower bound is larger than $1$ only for
$p<\frac1{1-\lambda}$; for the other $p$ see (viii).) The proof extends the formula in (ix): with the same $U$, $d$ and $m$, for every
$s>0$ and $f\in C_c(\R^n)$ (for $s\ge1$ also for all Borel functions $f\ge0$)
\[
s^2\int_U\langle f\rangle_{B(a,s\,d(a))}\,dm(a)=\int_Uf\,dy+(s^2-1)\int_U\langle f\rangle_{\partial B(a,s\,d(a))}\,da ,
\]
where $\langle\cdot\rangle$ denotes averages over balls and spheres. If $f\ge0$, the last integral is at least $\frac1{1+s}\int_Uf$; take
$s=\frac1\lambda$. The order $\frac1\lambda$ in the first inequality is best possible among constants that do not depend on $n$: test
$f(x)=|x|^{2-n}$ with $n=\lfloor1/\lambda\rfloor$, $\lambda\le\frac13$.
\item[(xi)] \emph{Smooth norms, $\lambda=1$.} Let $K$ be the unit ball of a norm that is $C^1$ outside the origin and strictly convex. For
$x\ne0$ let $x^\circ$ be the gradient of the norm at $x$, and let
$C(K)=\sup\bigl\{\frac{1-e^\circ\cdot\theta}{1-\theta^\circ\cdot e}:e,\theta\in\partial K,\ e\ne\theta\bigr\}\in[1,\infty]$. Then
$\int_{\{M^Kf>t\}}f\le C(K)\,t\,|\{M^Kf>t\}|$ for all $0\le f\in L^1_{\rm loc}(\R^n)$ and $t>0$, and so
$\frac p{(p-1)C(K)}\le c_K(n,p)\le\frac p{p-1}$. For the unit ball of $\ell_q^n$, $1<q<\infty$, we have $C(K)\le\gamma(q)$, where
$\gamma(q)<\infty$ does not depend on $n$ and $\gamma(q)\to1$ as $q\to2$. So for $\ell_q^n$ the best constant tends to $\frac p{p-1}$ as
$q\to2$, uniformly in $n$.
```

**N029, "Credits":** `(x) and (xi) are new as far as we can tell; the convexity of $|a|^2-d(a)^2$, on which they rest, is classical.` In "Still open" the words "the sharp constants for $\lambda<1$" stay. In (ix) "neither infimum is attained" is confirmed.

**N024 (the sentence "The infimum is not attained" there is correct); addition:**

```latex
Moreover, $\inf_E|\{M_{\mathcal Q}\mathbf 1_E>t\}|/|E|=\frac1t$ for $0<t<1$, and this infimum is not attained either. A shorter proof of the
upper bounds: start with the unit cube and intersect it successively with the oblique strips
$\{x:x_1+\dots+x_n\in\delta_j(k,k+\theta)\text{ for some }k\in\Z\}$, where $\delta_1,\delta_2,\dots$ decrease very fast. In every box the
strips have density close to $\theta$ along its longest side, so each step multiplies the measure of the set by about $\theta$ and moves the
level $\theta^{k-1}$ of its maximal function to the level $\theta^k$.
```
