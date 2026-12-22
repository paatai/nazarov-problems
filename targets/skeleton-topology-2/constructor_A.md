Curated by Paata Ivanisvili

# N068 (P037-Q6, P067-Q12): a topological restriction on the skeleton that holds almost surely, and two configurations that occur

Target `skeleton-topology-2`. Constructor A, Monday 21 December 2026, 21:29–21:37 PT.

**Status: PROVED (awaiting hostile audit and blind reconstruction).** (1) On every simply connected domain of finite area the Neumann problem ΔV = −2 with a point sink at one prime end has a solution without critical points. (2) Consequently, almost surely, the skeleton of the gradient flow of the Gaussian entire function has no vertex of degree one, and every loop saddle has a zero in its bulb: Question 12.5 of Nazarov–Sodin–Volberg has the answer *yes*. (3) Isthmuses (loop saddles with zeros in the bulb) and (4) vertices of degree two occur with positive probability, hence almost surely infinitely often; both proofs are explicit and use no numerics. (3) refutes the second half of the conjecture in the project's earlier paper `paper/skeleton-topology`. Not claimed: the full list of finite configurations that occur.

---

## 1. Claims

> **Part I.** 𝔻 = {|ζ|<1}, 𝕋 = ∂𝔻, dA area measure.
>
> **Theorem 1.** Let D ⊂ ℂ be a simply connected domain with |D| < ∞ (nothing else is assumed), Φ : 𝔻 → D a conformal bijection, s_0 ∈ 𝕋. (i) There is a real V ∈ C^∞(D), unique up to an additive constant, such that v = V∘Φ ∈ W^{1,1}(𝔻) and
>  (WP) ∫_𝔻∇v·∇η dA = 2∫_𝔻η|Φ'|²dA − 2|D|η(s_0) for all η ∈ C¹(𝔻̄);
> it satisfies ΔV = −2 in D. (ii) ∇V has no zero in D.
>
> **Theorem 1′ (classical form).** Let D be a bounded Jordan domain, a_0 ∈ ∂D; assume that every b ∈ ∂D∖{a_0} has a neighbourhood in which D is, after a rotation, the set above the graph of a C^{1,α} function, α = α(b) ∈ (0,1). Nothing is assumed about ∂D at a_0. Let V ∈ C²(D)∩C¹(D̄∖{a_0}) be real, ΔV = −2 in D, ∂_nV = 0 on ∂D∖{a_0}, |V(z)| ≤ C(1+|log|z−a_0||) in D. Then ∇V has no zero in D.
>
> **Part II.** f = Σζ_kz^k/√k! is the Gaussian entire function, U = log|f|−½|z|², trajectories are integral curves of −∇U. (A1) Zeros of f are simple, critical points of U are nondegenerate (local maxima or saddles), both are locally finite. (A2) No trajectory joins two saddles. (A3) Nonconstant trajectories are bounded; forward they end at a zero or converge to a saddle, backward they converge to a local maximum or a saddle. These hold almost surely (sources in §4). For a saddle s: descending separatrices δ_i(s), ending at the zeros a_i(s); ascending separatrices σ_i(s), coming from the local maxima m_i(s), i = 1,2. *Loop saddle:* a_1(s) = a_2(s) = a; J_s = δ_1∪δ_2∪{s,a}, a Jordan curve; its interior is the *bulb*. *Skeleton* K: vertices are the local maxima, edges e_s = σ_1(s)∪{s}∪σ_2(s). deg(m) is the number of ascending separatrices that come from m. e_s is an *isthmus* if K∖e_s is not connected.
>
> **Theorem 2.** Almost surely (a) the bulb of every loop saddle contains a zero of f; (b) every vertex of K has degree at least two.
>
> **Theorem 3.** (a) If s is a loop saddle, e_s is an isthmus of K. (b) There is n_0 such that for every n ≥ n_0, with positive probability U has a loop saddle whose bulb contains exactly n zeros of f. (c) Almost surely K has infinitely many isthmuses.
>
> **Theorem 4.** With positive probability K has a vertex of degree exactly two; almost surely there are infinitely many.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Theorems 1, 1′ | [proved], §3 |
| Theorem 2 | [proved] from Theorem 1′ and (A1)–(A3), §5 |
| Theorem 3 | [proved], §§6, 7 |
| Theorem 4 | [proved], §8 |
| (A2) | [proved] in the project's verified companion paper (§4); not in [NSV] |
| Complete list of configurations | not claimed |

## 3. Part I

### 3.1. The solution of (WP)
Let ρ = 2|Φ'|², ∫_𝔻ρdA = 2|D|. For ζ ∈ 𝔻, η ∈ 𝔻∪𝕋 put
 N(ζ,η) = −(1/2π)(log|ζ−η|+log|1−ζη̄|)+(|ζ|²+|η|²)/4π.
**(3.1)** *For η ∈ 𝔻∪𝕋, N(·,η) ∈ W^{1,1}(𝔻) and ∫_𝔻∇_ζN(ζ,η)·∇ϕ(ζ)dA(ζ) = ϕ(η)−(1/π)∫_𝔻ϕdA for ϕ ∈ C¹(𝔻̄); moreover sup_η∫_𝔻|∇_ζN(ζ,η)|dA(ζ) < ∞.* For η ∈ 𝔻: Δ_ζN = −δ_η+1/π in 𝔻, and on |ζ| = 1 the normal derivative of log|ζ−η|+log|1−ζη̄| is Re[ζ/(ζ−η)−ζη̄/(1−ζη̄)] = 1, because ζ/(ζ−η) = 1/(1−ηζ̄) is conjugate to 1/(1−ζη̄); so ∂_nN = 0 and Green's formula gives the identity. The bound |∇_ζN| ≤ C(1+|ζ−η|^{−1}+|ζ−1/η̄|^{−1}) gives the supremum, and the case η ∈ 𝕋 follows by letting rη → η, r ↑ 1 (convergence in W^{1,1}).

*Existence.* v_0(ζ) := ∫_𝔻N(ζ,η)ρ(η)dA(η)−2|D|N(ζ,s_0). By Fubini's theorem and (3.1), v_0 ∈ W^{1,1}(𝔻) and ∫∇v_0·∇ϕ = ∫ρϕ−2|D|ϕ(s_0) (the terms with ∫ϕ cancel since ∫ρ = 2|D|).
*Uniqueness.* Let u ∈ W^{1,1}(𝔻) with ∫∇u·∇ϕ = 0 for ϕ ∈ C¹(𝔻̄). By Weyl's lemma u = Σ_{n∈ℤ}c_nr^{|n|}e^{inθ} is harmonic. For n ≠ 0 take ϕ = r^{|n|}e^{−inθ} (a harmonic polynomial): 0 = lim_{R↑1}∫_{|ζ|<R}∇u·∇ϕ = lim_{R↑1}∫_{|ζ|=R}u∂_nϕds = 2π|n|c_n. So u is constant.
*Regularity.* With ϕ ∈ C_c^∞(𝔻), −Δv = 2|Φ'|² in 𝔻, so v ∈ C^∞(𝔻), and for V = v∘Φ^{−1}: ΔV = −2. This proves (i).

*Independence of Φ.* Let A be a Möbius automorphism of 𝔻, Φ~ = Φ∘A, s~_0 = A^{−1}(s_0). By conformal invariance of the Dirichlet integral, v∘A solves (WP) for (Φ~,s~_0). So V does not change (up to constants) if Φ is replaced by Φ∘A.

### 3.2. The formula
Let z_0 ∈ D. By the last remark we may assume Φ(0) = z_0. Let Φ(ζ) = z_0+Σ_{n≥1}φ_nζ^n, φ_1 = Φ'(0) ≠ 0, S := Σ_{n≥1}n|φ_n|² = |D|/π < ∞, T := Σ_{m≥1}(2m+1)φ_{m+1}φ̄_m (absolutely convergent by the Cauchy–Schwarz inequality).

**Lemma 1.** 2∂_zV(z_0)·Φ'(0) = T−2s̄_0S.

*Proof.* The left side is 2∂_ζv(0). From ∂_ζlog|ζ−η| = 1/(2(ζ−η)) and ∂_ζlog|1−ζη̄| = −η̄/(2(1−ζη̄)): 2∂_ζN(0,η) = (1/2π)(1/η+η̄), which is s̄_0/π for η = s_0. As ρ is smooth near 0, differentiation under the integral is allowed at ζ = 0, and
 2∂_ζv_0(0) = (1/π)∫_𝔻(1/η+η̄)|Φ'(η)|²dA(η)−(2|D|/π)s̄_0.
Φ' = Σnφ_nη^{n−1} converges in L²(𝔻), and ∫_𝔻η^aη̄^bdA = δ_{ab}π/(a+1). So ∫η̄|Φ'|²dA = ⟨Φ',ηΦ'⟩ = Σ_m(m+1)φ_{m+1}·mφ̄_m·π/(m+1) = πΣ_mmφ_{m+1}φ̄_m. Next Φ' = φ_1+ηΨ with Ψ = Σ_{n≥2}nφ_nη^{n−2} ∈ L²(𝔻); ∫η^{−1}φ_1Φ'‾dA = 0 by integration in the angle, and ∫ΨΦ'‾dA = Σ_m(m+1)φ_{m+1}·mφ̄_m·π/m = πΣ_m(m+1)φ_{m+1}φ̄_m. Add, and use |D| = πS. ∎

### 3.3. It does not vanish
**Lemma 2.** |T| < 2S.

*Proof.* Replacing Φ(ζ) by Φ(cζ), |c| = 1, replaces φ_n by c^nφ_n, T by cT, and keeps S; so let T ≥ 0. Put φ_0 := 0. Then
 T = Re T = Σ_{n≥1}n Re[(φ_{n−1}+φ_{n+1})φ̄_n] ≤ S^{1/2}(Σ_{n≥1}n|φ_{n−1}+φ_{n+1}|²)^{1/2}
(the coefficient of Re(φ_{m+1}φ̄_m) in the first sum is m from n = m and m+1 from n = m+1). By the parallelogram identity
 Σn|φ_{n−1}+φ_{n+1}|² = 2Σ_{n≥1}n(|φ_{n−1}|²+|φ_{n+1}|²)−E = 4S−E, E := Σ_{n≥1}n|φ_{n−1}−φ_{n+1}|²,
since the coefficient of |φ_m|² in Σn(|φ_{n−1}|²+|φ_{n+1}|²) is (m+1)+(m−1) = 2m. So T ≤ S^{1/2}(4S−E)^{1/2} ≤ 2S. If T = 2S, then E = 0, i.e. φ_{n+1} = φ_{n−1} for n ≥ 1; so φ_{2j} = φ_0 = 0 and φ_{2j+1} = φ_1 for all j, and S < ∞ forces φ_1 = 0, a contradiction. ∎

By Lemmas 1 and 2, |2∂_zV(z_0)Φ'(0)| ≥ 2S−|T| > 0. This proves **Theorem 1**. ∎

### 3.4. Proof of Theorem 1′
By Carathéodory's theorem Φ extends to a homeomorphism 𝔻̄ → D̄; let s_0 = Φ^{−1}(a_0), v = V∘Φ, and let v_0 be as in 3.1. We show that u = v−v_0 is constant; then Theorem 1 applies.

*Step 1 (regularity off s_0).* Let ζ_1 ∈ 𝕋∖{s_0}, b = Φ(ζ_1). *Φ' extends continuously to a neighbourhood of ζ_1 in 𝔻̄ and does not vanish there.* In coordinates with b = 0 and D = {y > ψ(x)} near 0, ψ ∈ C^{1,α}, let G' be a C^∞ Jordan domain in {0 < t < ε, |x| < ε} whose boundary contains [−ε/2,ε/2]×{0}, and G its image under the C^{1,α} diffeomorphism (x,t) ↦ (x,t+ψ(x)), ε small. G ⊂ D is a C^{1,α} Jordan domain with a common boundary arc with D around b. Let g : 𝔻 → G be conformal. By the Kellogg–Warschawski theorem (Pommerenke, *Boundary Behaviour of Conformal Maps*, Theorems 3.5, 3.6) g' extends to a nonvanishing continuous function on 𝔻̄. The map χ = Φ^{−1}∘g is holomorphic and injective in 𝔻, continuous up to an open arc I ∋ g^{−1}(b), and |χ| = 1 on I. By the reflection principle χ extends holomorphically and injectively across I near g^{−1}(b), so χ' ≠ 0 there, and Φ = g∘χ^{−1} near ζ_1.
So v ∈ C¹(𝔻̄∖{s_0}), ∂_nv = 0 on 𝕋∖{s_0}, and ρ is bounded near every point of 𝕋∖{s_0}. Therefore v_0 ∈ C¹(𝔻̄∖{s_0}) as well, with ∂_nv_0 = 0 there: near ζ_1 the part of ρ close to ζ_1 is bounded, the gradient of the kernel is ≤ C(1+|ζ−η|^{−1}+|ζ−1/η̄|^{−1}) ≤ C'(1+|ζ−η|^{−1}) for |ζ| ≤ 1, so differentiation under the integral up to the boundary is justified by dominated convergence, and ∂_nN(·,η) = 0 on 𝕋∖{η}. Hence u is harmonic in 𝔻, C¹ on 𝔻̄∖{s_0}, ∂_nu = 0 on 𝕋∖{s_0}.

*Step 2 (growth).* |u(ζ)| ≤ C(1+log(1/(1−|ζ|))) in 𝔻. *For v:* by Koebe's theorems dist(Φ(ζ),∂D) ≥ ¼(1−|ζ|²)|Φ'(ζ)| ≥ c(1−|ζ|)². So c(1−|ζ|)² ≤ |Φ(ζ)−a_0| ≤ diam D, and the hypothesis on V gives the bound. (This is where irregular behaviour of ∂D at a_0 could enter; the estimate uses only the distance to ∂D.) *For v_0:* |1−ζη̄| ≥ 1−|ζ| and |ζ−s_0| ≥ 1−|ζ|; and ∫_𝔻|log|ζ−η||ρ(η)dA(η) ≤ C|D|(1+log(1/(1−|ζ|))): for |η−ζ| ≥ δ := (1−|ζ|)/2 bound the logarithm; for |η−ζ| < δ use |Φ'(η)|² ≤ |D|/(πδ²) (mean value property of Φ' and Schwarz) and ∫_{|η−ζ|<δ}|log|ζ−η||dA ≤ πδ²(1+log(1/δ)).

*Step 3 (reflection).* Put u(ζ) = u(1/ζ̄) for |ζ| > 1. Because ∂_nu = 0, the extended function is C¹ across 𝕋∖{s_0}, hence harmonic in ℂ∪{∞}∖{s_0}, and bounded near ∞. For ζ = s_0(1+re^{iψ}), 0 < r < ½: ||ζ|−1| ≥ (r/3)|2cos ψ+r|, so by Step 2 ∫_0^{2π}|u|dψ ≤ C(1+log(1/r)+∫_0^{2π}|log|2cos ψ+r||dψ) ≤ C'(1+log(1/r)). For k ≠ 0 the k-th Fourier coefficient in ψ of u is A_kr^{|k|}+B_kr^{−|k|}; the bound forces B_k = 0. Hence u−c log|ζ−s_0| extends harmonically to s_0 for some c; this entire harmonic function is O(1+log⁺|ζ|) at ∞, so it is constant; as u is bounded at ∞, c = 0. So u is constant. ∎

**Remarks.** (1) Neither injectivity of Φ nor smoothness was used in Lemmas 1, 2: they hold for every holomorphic Φ with ∫_𝔻|Φ'|²dA < ∞ and Φ'(0) ≠ 0. (2) The flux at a_0 is not a hypothesis in Theorem 1′; it is 2|D| automatically. (3) Check: D = D(0,1/√2), V = log|z−a_0|−½|z|²; at z_0 = 0: φ_1 = 1/√2, T = 0, S = ½, and the formula gives 2∂_zV(0) = −√2 s̄_0 = −1/a_0, as it should.

## 4. Part II: the almost sure facts and their sources
[NSV] = F. Nazarov, M. Sodin, A. Volberg, Geom. Funct. Anal. 17 (2007) 887–935 (numbers of arXiv:math/0510654v3).
- *(A1)*: critical points: [NSV], Lemma 7.2. Zeros: condition on ζ_1,ζ_2,…; g = f−ζ_0; a multiple zero at w means g'(w) = 0, ζ_0 = −g(w); since g' ≢ 0 a.s., the set {−g(w) : g'(w) = 0} is countable, and ζ_0 has a density and is independent of g. ΔU = −2 excludes local minima.
- *(A3)*: by [NSV], Theorem 1.4 (for arcs of either orientation) and the Borel–Cantelli lemma, almost surely for all large n no trajectory contains an arc joining ∂Q(0,2^n) to ∂Q(0,2^{n+1}); so trajectories are bounded. If U → −∞ along a sequence of points of a forward trajectory, it enters a small disc around a zero and ends there; otherwise it stays in a compact set without zeros, its ω-limit set is a connected set of critical points, hence one point, and not a local maximum because U decreases. Backward in time U increases, so the trajectory stays away from the zeros and converges to a critical point.
- *(A2)*: Theorem 3.1 of the project's companion paper *Neighbouring basins of the gradient flow of the Gaussian entire function potential* (`paper/gef-basins/main.pdf`; verified by hostile audit and blind reconstruction; proof by a Melnikov formula and quasi-invariance under polynomial shifts). It is not stated in [NSV]. (The statement file attributes (A1)–(A3) summarily to [NSV]; the attribution of (A2) is corrected here. (A2) is needed already for the definition of the edges of K.)
Trajectories entering a small disc around a simple zero a end at a: with f = (z−a)h, h(a) ≠ 0, d|z−a|²/dτ = −2(z−a)·∇U = −2+O(|z−a|). So basins are open. For a local maximum m, W(m) := {m}∪{points whose backward trajectory converges to m} is open.

## 5. Proof of Theorem 2
Fix f with (A1)–(A3).

**Lemma 3 (saddle passage).** Let σ be an ascending separatrix of a saddle s, q_∞ ∈ σ, and q_j → q_∞ with q_j on one fixed side of σ. Then the forward trajectories of the q_j end, for large j, at the zero a_i(s) of one of the two descending separatrices δ_i(s) (i depends on the side; the two sides give i = 1 and i = 2), and every limit point of points of these trajectories lies in σ⁺∪{s}∪δ_i∪{a_i}, σ⁺ the part of σ from q_∞ to s.
*Proof.* Near s the flow is topologically conjugate to a linear saddle (Hartman–Grobman), for which the statement is clear up to the exit point near δ_i; combine with continuous dependence along compact parts of σ⁺ and δ_i, and with the trapping disc at a_i. ∎

**Lemma 4.** Let m be a local maximum from which at most one ascending separatrix comes. Then exactly one comes from m; it belongs to a loop saddle s; m lies in the bulb of s, and the bulb contains no zero of f.
*Proof.* For small η > 0 the component V_η of {U > U(m)−η} containing m is a Jordan domain with smooth boundary Γ, its closure contains no other critical point and no zero, and each trajectory coming from m crosses Γ exactly once. Then V̄_η ⊂ W := W(m), and W = V_η∪⋃_{q∈Γ}T(q), T(q) the forward trajectory from q. By (A3) T(q) ends at a zero unless q lies on an ascending separatrix; this happens for at most one q_* ∈ Γ. The basins are open and disjoint, and Γ∖{q_*} is connected; so all T(q), q ≠ q_*, end at one zero a.
*There is a q_*.* Otherwise let z_j ∈ W, z_j → z. Either z ∈ V̄_η ⊂ W, or z_j ∈ T(q_j) with q_j → q_∞ ∈ Γ (subsequence), and by continuous dependence and the trapping disc at a, z ∈ T(q_∞)∪{a}. So W is bounded and ∂W ⊂ {a}. Then W is open and closed in the connected set ℂ∖{a}, so W = ℂ∖{a}: a contradiction.
*Identification of s.* q_* lies on an ascending separatrix σ of a saddle s, coming from m. By Lemma 3, points of Γ close to q_* on the two sides have trajectories ending at a_1(s) and at a_2(s). So a_1(s) = a_2(s) = a, and s is a loop saddle. Let Ω_m be the component of ℂ∖J_s containing m (m ∉ J_s). Let z ∈ ∂W, z_j ∈ W, z_j → z ∉ W. For large j, z_j ∈ T(q_j), q_j → q_∞. If q_∞ ≠ q_*, then z = a ∈ J_s as before. If q_∞ = q_*, then Lemma 3 (and σ ⊂ W) gives z ∈ {s}∪δ_1∪δ_2∪{a} = J_s. So W is bounded and ∂W∩Ω_m = ∅; W∩Ω_m ∋ m is open and closed in Ω_m, so Ω_m ⊂ W. Hence Ω_m is bounded, i.e. it is the bulb, and it contains no zero, since W contains none. ∎

**Proof of (a).** Let s be a loop saddle at a whose bulb Ω contains no zero. J_s∖{a} = δ_1∪{s}∪δ_2 is the unstable manifold of s, a real-analytic curve off s and C^∞ near s; so (Ω,a) satisfies the boundary hypothesis of Theorem 1′. U ∈ C^∞(Ω̄∖{a}), ΔU = −2 in Ω, ∂_nU = 0 on J_s∖{a} because ∇U is tangent to δ_i and vanishes at s, and U−log|z−a| is bounded near a, U bounded elsewhere on Ω̄. By Theorem 1′, U has no critical point in Ω. On the other hand the stable manifold σ_1∪{s}∪σ_2 crosses J_s transversally at s, so one of the ascending separatrices, say σ_1, enters Ω at s; distinct trajectories are disjoint and a ∉ σ_1, so σ_1 ⊂ Ω, and m_1(s) ∈ Ω̄. J_s contains no local maximum, so m_1(s) ∈ Ω is a critical point: a contradiction.
**Proof of (b).** A vertex of degree ≤ 1 gives, by Lemma 4, a loop saddle with a zero-free bulb, which contradicts (a). ∎

## 6. Persistence
**Lemma 5.** Let g be entire, U_g = log|g|−½|z|², s a nondegenerate saddle of U_g whose two descending separatrices end at the same simple zero a of g, and let its bulb contain exactly n zeros of g (with multiplicity). There are R, ε > 0 such that every entire f with sup_{|z|≤R}|f−g| < ε has a nondegenerate loop saddle s_f, |s_f| ≤ R, whose bulb contains exactly n zeros of f.
*Proof.* Take δ > 0 small: D̄(a,3δ) contains no other zero of g. If f is close to g on a large disc, then f has exactly one zero a_f in D(a,3δ), |a_f−a| < δ/2, and f = (z−a_f)h_f with h_f close to g/(z−a) and zero-free on D̄(a,2δ); so d|z−a_f|²/dτ = −2+O(δ) < 0 on D(a_f,2δ) for the flow of f, uniformly, if δ is small: trajectories of f entering D(a,δ) end at a_f. Off small discs around the zeros, U_f → U_g in C³ on compact sets as f → g. So U_f has a unique critical point s_f near s, a nondegenerate saddle, and its local unstable manifold is C¹-close to that of s (stable manifold theorem with continuous dependence on the field). The descending separatrices of s for g reach D(a,δ/2) in finite time; by continuous dependence those of s_f stay close to them and enter D(a,δ), hence end at a_f. So s_f is a loop saddle, and J_{s_f}, suitably parametrized, is uniformly κ-close to J_s outside D(a,2δ), and both curves run inside the convex set D(a,2δ) otherwise; κ → 0 as f → g. Choose δ and κ so small that the only zero of g in the closed κ-neighbourhood N of J_s∪D(a,2δ) is a. By Hurwitz' theorem the zeros of f in a fixed large disc are close to those of g, and none except a_f lies in N. For w ∉ N the linear homotopy between the two curves avoids w, so J_s and J_{s_f} have the same winding number about w. So the bulbs contain the same number of zeros. ∎

**Lemma 6.** (i) For every entire g and R, ε > 0, P{sup_{|z|≤R}|f−g| < ε} > 0. (ii) Let E be a Borel set of entire functions, invariant under multiplication by unimodular constants, P(f ∈ E) > 0, and T_wf(z) = f(z+w)e^{−zw̄−|w|²/2}. For w ≠ 0, almost surely T_{kw}f ∈ E for infinitely many k ∈ ℕ.
*Proof.* (i) Write g = Σg_kz^k/√k!. For M large P{sup_{|z|≤R}Σ_{k>M}|ζ_k−g_k||z|^k/√k! < ε/2} > 0, and the independent event that |ζ_k−g_k| is small for k ≤ M has positive probability. (ii) T_w preserves the law of f, U_{T_wf} = U_f(·+w), and T_w^kf is a unimodular multiple of T_{kw}f ([NSV], §2). T_w is mixing: f and T_{kw}f are jointly Gaussian and circular, and E f(z)·conj(T_{kw}f(ζ)) = exp(z(ζ̄+kw̄)−ζ̄kw−½k²|w|²) → 0 as k → ∞; so the finite-dimensional distributions of (f,T_{kw}f) converge to those of a pair of independent copies, and P(f ∈ A,T_{kw}f ∈ B) → P(A)P(B) for all Borel A, B by approximation with cylinder sets. So T_w is ergodic, and by Birkhoff's theorem K^{−1}#{k ≤ K : T_{kw}f ∈ E} → P(E) > 0. ∎

## 7. Proof of Theorem 3
**(a)** K∩J_s = {s}: ascending separatrices converge to saddles and the δ_i end at a, so they are different, hence disjoint, trajectories; no other saddle and no local maximum lies on J_s. As in §5, σ_1(s) and σ_2(s) start from s into different components of ℂ∖J_s and stay there. So m_1(s) and m_2(s) are points of K∖e_s in different components of ℂ∖J_s ⊃ K∖e_s.

**(b) A polynomial with a loop saddle.** For β_1,…,β_n ∈ 𝔻∖{0} put
 P(z) = (z−1)Π_{j=1}^n(z−β_j)(1−β̄_jz), R = (n+½)^{1/2}, g(w) = P(w/R).
Then U_g(w) = log|P(z)|−½R²|z|² =: u(z), z = w/R; we work in the variable z (this only rescales the flow).

*The circle |z| = 1 is invariant.* For |z| = 1, z ≠ 1: Re[zP'(z)/P(z)] = Re[z/(z−1)]+Σ_jRe[z/(z−β_j)−β̄_jz/(1−β̄_jz)] = ½+n (see (3.1)). So ∂_{|z|}u = ½+n−R² = 0 on 𝕋∖{1}: there ∇u is tangent to 𝕋. With θ = arg z,
 (7.1) q(θ) := ∂_θu(e^{iθ}) = ½cot(θ/2)+Im Σ_jk_j(e^{iθ}), k_j(z) = (1+β̄_jz)/(1−β̄_jz),
because ∂_θlog|e^{iθ}−1| = ½cot(θ/2) and, as |1−β̄_je^{iθ}| = |e^{iθ}−β_j|, ∂_θ(2log|1−β̄_je^{iθ}|) = Im[2β̄_jz/(1−β̄_jz)] = Im k_j(z).
Check of the last identity: ∂_θlog|1−β̄z| = Re[−iβ̄z/(1−β̄z)] = Im[β̄z/(1−β̄z)].

*Choice of the zeros.* Let F(z) = ((1+z)/(1−z))^{1/2}, principal branch: holomorphic in ℂ∖((−∞,−1]∪[1,∞)), F(0) = 1, real on (−1,1), Re F > 0 in 𝔻. For 0 < r < 1 let c(r) = rF'(−r). From F'(x) = ½((1+x)/(1−x))^{−1/2}·2/(1−x)², c(r) = r(1+r)^{−3/2}(1−r)^{−1/2}, and c(r) → ∞ as r → 1. **Fix r with c := c(r) > 2 and ρ ∈ (r,1).** Let h(θ) = Im F(re^{iθ}). Then
 (7.2) h(θ) ≥ c_r sin θ on [0,π] for some c_r > 0; h is odd; h'(π) = −c.
Indeed (1+z)/(1−z) = (1−r²+2ir sin θ)/|1−z|² for z = re^{iθ} has modulus ≥ (1−r)/(1+r) and argument ω = arctan(2r sin θ/(1−r²)) ≥ c'_r sin θ (concavity of arctan on [0,∞)), and h = |(1+z)/(1−z)|^{1/2}sin(ω/2); finally h'(π) = Im[ire^{iπ}F'(−r)] = −rF'(−r).
Let H(ζ) = F(rζ/ρ), holomorphic in |ζ| < ρ/r, and Q(φ) = Re H(e^{iφ}) > 0, an even real-analytic 2π-periodic function with mean H(0) = 1. Let Λ(φ) = (1/2π)∫_0^φQ, Ψ = Λ^{−1}; Ψ is real-analytic and odd, Ψ(t+1) = Ψ(t)+2π. **Put β_j = ρe^{iφ_j}, φ_j = Ψ((j−½)/n), 1 ≤ j ≤ n.** The set {β_j} is invariant under conjugation because Ψ(1−t) = 2π−Ψ(t).

*Quadrature.* There are κ, C > 0 depending on r, ρ only such that for |z| ≤ 1+κ
 (7.3) Σ_jk_j(z) = nF(rz)+E_n(z), |E_n(z)| ≤ Cne^{−κn}, E_n holomorphic, and real for real z.
Indeed k_j(z) = G_z(φ_j), G_z(φ) = (1+ρe^{−iφ}z)/(1−ρe^{−iφ}z). Ψ extends holomorphically to a strip |Im t| ≤ κ_0 with |Im Ψ(t)| ≤ C|Im t|; for κ_0, κ small, t ↦ G_z(Ψ(t)) is holomorphic, 1-periodic and bounded in the strip, uniformly in |z| ≤ 1+κ; so its Fourier coefficients satisfy |ĉ_m| ≤ Ce^{−2πκ_0|m|}, and Σ_jG_z(Ψ((j−½)/n)) = nΣ_{l∈ℤ}(−1)^lĉ_{ln} = nĉ_0+O(ne^{−2πκ_0n}). By the substitution φ = Ψ(t) and the Schwarz–Herglotz formula for H, ĉ_0 = (1/2π)∫_0^{2π}G_z(φ)Q(φ)dφ = H(ρz) = F(rz). Reality follows from the symmetry of {β_j}.
Hence e_n(θ) := Im E_n(e^{iθ}) is odd and 2π-periodic, vanishes at 0 and π, and |e_n'| ≤ C'ne^{−κn} by Cauchy's estimate; so |e_n(θ)| ≤ C''ne^{−κn}sin θ on [0,π].

*Conclusion.* By (7.1)–(7.3), q(θ) = ½cot(θ/2)+nh(θ)+e_n(θ) ≥ (nc_r−C''ne^{−κn})sin θ > 0 on (0,π) for n ≥ n_1, and q is odd. So on 𝕋∖{1} the only critical point of u is s = −1, and along both open half circles −∇u points from −1 towards 1. At s: ∂_θ²u = q'(π) = −¼+nh'(π)+e_n'(π) = −¼−nc+o(1) < 0; ∂_θ∂_{|z|}u = 0 since ∂_{|z|}u = 0 on 𝕋∖{1}; and since Δ_zu = −2R² = −(2n+1) near s and ∂_{|z|}u(s) = 0,
 ∂²_{|z|}u(s) = −(2n+1)−∂_θ²u(s) = n(c−2)−¾−o(1) > 0 for n ≥ n_0.
So s is a nondegenerate saddle. The two open half circles are trajectories that leave s, so they are its two descending separatrices, and both end at z = 1, a simple zero of P. So w = −R is a loop saddle of U_g with bulb {|w| < R}, which contains exactly the n zeros Rβ_j. (The zeros R/β̄_j lie outside.) By Lemma 5, Lemma 6(i) and (A1)–(A3), (b) follows for every n ≥ n_0.

**(c)** Let E be the event that U_f has a loop saddle in D(0,R') whose bulb contains a zero; for suitable R' it contains an event {sup_{|z|≤R''}|f−g| < ε} up to a null set, by (b). (One may take for E the invariant Borel set ⋃_{|λ|=1}λ{f : sup_{|z|≤R''}|f−g| < ε}, which is open.) By Lemma 6(ii) with |w| > 2R', almost surely infinitely many of the disjoint discs D(kw,R') contain a loop saddle; use (a). ∎

## 8. Proof of Theorem 4
For 0 ≤ δ ≤ 1 let g_δ(z) = (2−z²)exp(δz²/2+3z⁴/16) and U = U_δ = log|2−z²|+½δ(x²−y²)+(3/16)Re z⁴−½(x²+y²). U is even in x and in y, and real-analytic off z = ±√2. So near the segment (−√2,√2) we can write U_x = −xℓ_δ(x,y), U_y = yk_δ(x,y) with ℓ_δ, k_δ real-analytic in (x,y,δ), even in x and in y.
*On the axes.* ℓ_δ(x,0) = 2/(2−x²)+1−δ−¾x² ≥ 2−δ−x²/4 ≥ 3/2−δ for |x| < √2 (use 2/(2−x²) ≥ 1+x²/2). k_δ(0,y) = κ(y)−δ, κ(y) = y²(¾−1/(2+y²)); κ(0) = 0, κ' ≥ y/2 > 0 for y > 0, κ(y) ≥ y²/4. So for δ > 0 there is a unique y_δ > 0 with k_δ(0,y_δ) = 0, and y_δ ≤ 2√δ.
*Critical points.* At 0 the Hessian is diag(−ℓ_δ(0,0),k_δ(0,0)) = diag(−2+δ,−δ): a nondegenerate maximum for 0 < δ < 2. At (0,±y_δ): U_xy = 0, U_yy = y_δκ'(y_δ) > 0, U_xx = −2−U_yy < 0: nondegenerate saddles, with descending direction parallel to the x-axis.
*Constants independent of δ.* Let a = √2. There is r_1 ∈ (0,½) such that for all δ ∈ [0,1], d|z−a|²/dτ < 0 on D(a,r_1)∖{a} (as in §4, the smooth part of U has a gradient bounded uniformly in δ); so D(a,r_1)∖{a} contains no critical point and trajectories entering it end at a. Let x_1 = √2−r_1/2. By continuity and compactness there are y_1 ∈ (0,r_1/2) and δ_1 ∈ (0,¼] with ℓ_δ ≥ 1 on 𝓡 = [0,x_1]×[−y_1,y_1] for δ ∈ [0,δ_1]. Since k_δ is even in x, |k_δ(x,y)−k_δ(0,y)| ≤ C_1x² on 𝓡, C_1 independent of δ. Let δ ∈ (0,δ_1] be so small that e^{C_1}y_δ < y_1. **Fix this δ.**
*The separatrix of (0,y_δ) into {x > 0}.* While it is in 𝓡, ẋ = xℓ_δ ≥ x > 0, so it is a graph y = y(x), y → y_δ as x → 0, and y > 0 because the x-axis is invariant. (log y)' = −k_δ/(xℓ_δ). Where y(x) > y_δ, k_δ(x,y) ≥ k_δ(0,y)−C_1x² ≥ −C_1x², so (log y)' ≤ C_1x. Integrating from the last point where y = y_δ (or from x = 0) we get y(x) ≤ y_δe^{C_1x²/2} ≤ e^{C_1}y_δ < y_1. So the curve leaves 𝓡 through {x = x_1} at a point of D(a,r_1), and ends at a.
*The domain.* By the symmetries, the four descending separatrices of (0,±y_δ) end at ±√2, one in each open quadrant (the axes are invariant). With the four points ±iy_δ, ±√2 they form a Jordan curve J; let D be its interior. The imaginary axis meets J only in ±iy_δ, and the segment between them lies in D. J, hence D, is contained in {|x| ≤ x_1, |y| ≤ y_1}∪D(a,r_1)∪D(−a,r_1), whose complement is connected. A critical point in the first set has x = 0 (ℓ_δ ≥ 1) and then y ∈ {0,±y_δ}; so 0 is the only critical point in D, and D contains no zero of g_δ.
*Degree of 0.* The points iy, 0 < y < y_δ, form an ascending separatrix of iy_δ that comes from 0 (k_δ(0,y) < 0 there); similarly for −iy_δ. Let σ be any ascending separatrix coming from 0. Near 0 it lies in D; it does not meet J, since the arcs of J are other trajectories. So σ ⊂ D, it converges to a saddle in D̄, i.e. to ±iy_δ, and it is the branch of the stable manifold that lies in D, i.e. one of the two segments. So exactly two ascending separatrices come from 0.
*Perturbation.* Let f be close to g_δ on a large disc and satisfy (A1)–(A3). As in Lemma 5: U_f has nondegenerate critical points m_f, s_f^± near 0, ±iy_δ, zeros a_f^± near ±√2 with trapping discs D(±√2,r_1/2), the four descending separatrices of s_f^± end at a_f^± in the same pattern and form with these four points a Jordan curve J_f close to J, with interior D_f ∋ m_f. By C²-closeness off the trapping discs, m_f and s_f^± are the only critical points of U_f in D̄_f. The branch of the stable manifold of s_f^± that lies in D_f follows, by continuous dependence, the corresponding segment and enters (backward in time) a fixed small neighbourhood of 0 in which all backward trajectories converge to m_f. So two ascending separatrices come from m_f. Any other one would lie in D_f, as above, and converge to a saddle in D̄_f from inside, so it would be one of these two. Hence m_f has degree exactly two. By Lemma 6(i) this has positive probability, and by Lemma 6(ii) (applied to the open invariant set of f close to a unimodular multiple of g_δ) it happens at infinitely many places almost surely. ∎

## 9. Edge cases and sanity checks
1. *Thin and long domains:* |T|/2S can be arbitrarily close to 1 (φ_n equal for odd n ≤ N, 0 otherwise), corresponding to long strips with the sink at one end; the maximum moves to the far end, on the boundary. This agrees with Lemma 2 (supremum not attained).
2. *Two sinks:* with sinks of relative flux p_1, p_2 at s_1, s_2 ∈ 𝕋 the formula becomes T−2S(p_1s̄_1+p_2s̄_2), which can vanish. This is what happens in Theorem 4 (D has the two sinks ±√2), so the hypothesis "one sink" is essential.
3. *Interior sinks:* in Theorem 3(b) the zeros in the bulb are additional sinks; Theorem 1 does not apply. For n = 0 the construction gives ∂²_{|z|}u(s) = −1+¼ < 0: s is a maximum of u|_𝔻̄, consistent with Theorem 2(a).
4. *Index check for Theorem 3(b):* doubling the disc, 2n+1 minima, one saddle on 𝕋, and M maxima and S' saddles inside each copy: (2n+1)+2M−(2S'+1) = 2, i.e. S' = n+M−1 ≥ 0: no obstruction.
5. *Data:* in the project's Monte Carlo study no loop saddle was found among 2.5·10⁶ saddles; Theorem 3 says only that their density is positive.
6. *The formula* was compared during the sweep with a direct Fourier solution for random Φ of degree 8 (agreement to 10 digits); not used in the proof.

## 10. Match with the sheet
Question 12.5: "Are there any non-trivial topological restrictions on finite parts of the skeleton that hold almost surely?" **Yes: every vertex has degree at least two (Theorem 2(b)).** In the precise restatement of the project's paper (is there an *admissible* configuration that is excluded almost surely? — a finite plane multigraph with some bounded faces marked, every edge and vertex on the boundary of a marked face, marked faces simply connected): take a loop at u with an edge from u to a vertex v inside it, the inner face marked. It is admissible (the inner face is an open disc). In an occurrence all of a neighbourhood of v belongs to the closure of the marked basin, so v has degree one in K; by Theorem 2(b) this configuration is excluded almost surely. The restriction is not trivial: it is not a consequence of the topology of plane gradient flows (with two sinks, or with sinks inside, the corresponding statements fail, §9), and the project's paper records it as open.
*Caveat on the reading.* If "finite part" means a bare finite subgraph, without the information which edges at a vertex are missing, a vertex of degree one of the subgraph may have more edges in K, and Theorem 2 gives no restriction on bare subgraphs.
*Other items of the sheet:* "whether 𝒮 has an isthmus with positive probability" — yes (Theorem 3); "whether vertices of degree 2 occur" — yes (Theorem 4); so exactly the degrees d ≥ 2 occur (d ≥ 3: Theorem 1.6 of the project's paper). "The hot-spot property is proved only for convex domains" — proved for all domains in the class 𝒟 of the paper (Theorem 1′). Conjecture 1.10 of the paper: its second half (almost surely no isthmus) is **false**; its first half is untouched. *Stays open:* which admissible configurations occur. Natural conjecture: exactly those without a vertex of degree one.
*Consequence for the project's files:* the conjecture in `paper/skeleton-topology`, and the sentence that the absence of cut edges would be the only restriction, need a correction.

## 11. Literature and novelty
*Read:* [NSV] (§§1, 2, 6, 7, 12); Yutian Li, arXiv:2611.29324 (22 November 2026): no interior critical points for the first Neumann eigenfunction on simply connected planar domains, extending an unrefereed 2026 manuscript with AI assistance disclosed and K. Burdzy, arXiv:2610.12622; C. Judge, S. Mondal, Ann. of Math. 191 (2020) 167–211; K. Burdzy, W. Werner, Ann. of Math. 149 (1999) 309–317; L. Hatcher, J. Spectr. Theory 15 (2025) 1367–1382.
*Relation:* the idea of testing against the conformal coordinate comes from these proofs of the hot spots property; for a point sink it becomes the exact formula of Lemma 1. The narrow escape literature (M. J. Ward and coauthors) studies the same leading-order problem; Theorem 1 says there: for one small absorbing window on the boundary of a simply connected domain, the leading term of the mean first passage time has no interior critical point.
*Searched (21 December 2026):* OpenAlex and arXiv for "gradient flow" "Gaussian entire function" basins, gravitational allocation, Weinstein skeleton (Tyurin), hot spots with point sinks, narrow escape and critical points. Nothing on Question 12.5, on loop saddles, or on Theorem 1.
*Verdict:* Theorems 1–4: NEW AS FAR AS WE CAN TELL.

## 12. Steps an auditor should attack hardest
1. Lemma 2: the bookkeeping with φ_0 = 0 (the coefficient 2m for m = 1).
2. §3.4, Step 2: the bound for V∘Φ near s_0 when ∂D is irregular at a_0.
3. Lemma 4: the compactness argument for ∂W; use of (A2) through a_i(s).
4. §7(b): signs in (7.1), h'(π) = −c, and Δ_zu = −(2n+1); the symmetry that makes E_n real on ℝ; that the bulb is the inside.
5. §8: the estimate (log y)' ≤ C_1x only where y > y_δ; uniformity in δ of r_1, y_1, C_1.
6. Lemma 5: the count of zeros in the perturbed bulb.

## 13. Proposed sheet text
```latex
\textbf{Answer to Question~12.5: yes.} Almost surely every vertex of the skeleton has degree at least two; equivalently, the bulb of every
loop saddle contains a zero of $f$. So, for example, a marked face with a pendant edge inside is an admissible configuration that almost surely
never occurs. On the other hand, with positive probability (hence almost surely infinitely often) the skeleton has isthmuses, and vertices of
degree exactly two; so exactly the degrees $d\ge2$ occur.

\emph{Proof in brief.} In a zero-free bulb $\Omega$ the potential solves $\Delta U=-2$ with zero normal derivative and a point sink at one
boundary point. For a simply connected domain $D=\Phi(\mathbb D)$, $\Phi(0)=z_0$, $\Phi(\zeta)=z_0+\sum_{n\ge1}\varphi_n\zeta^n$, with the sink
at the prime end $\Phi(s_0)$, the solution $V$ satisfies
\[
2\,\partial_zV(z_0)\,\Phi'(0)=\sum_{n\ge1}(2n+1)\varphi_{n+1}\overline{\varphi_n}-2\overline{s_0}\sum_{n\ge1}n|\varphi_n|^2 ,
\]
and the Cauchy--Schwarz inequality with the parallelogram identity shows that the right-hand side never vanishes. So $U$ has no critical point in
$\Omega$, although an ascending separatrix of the loop saddle must come from a local maximum in $\Omega$. A vertex of degree one would lie in a
zero-free bulb. An isthmus is realised by the polynomial $(z-1)\prod_j(z-\beta_j)(1-\bar\beta_jz)$, for which the circle $|z|=1$ is invariant
under the flow, with suitably distributed $\beta_j\in\mathbb D$; a vertex of degree two by $(2-z^2)\exp(\delta z^2/2+3z^4/16)$ with small
$\delta>0$. Both configurations are stable under small perturbations, and the Gaussian entire function approximates every entire function with
positive probability.

\emph{Still open:} a complete description of the finite configurations that occur.
```

## 14. Errata after the audit (22 December 2026)

No theorem and no step of a proof changes. The numbers F1–F7 refer to `audit_hostile_A.md`, §2. The text above is unchanged (md5 2edb8324ee63c6ec35be81d88c0f107d).

- **F1 (reading; §§10, 13).** The answer "yes" to Question 12.5 is for finite parts whose faces are known, that is, for a finite set of basins with the graph formed by their boundaries; equivalently for the degrees of the vertices. In this reading every admissible configuration whose graph has a vertex of degree one is excluded almost surely. For finite subgraphs without this information Theorem 2 excludes nothing, and in fact nothing is excluded: every finite plane multigraph occurs (`audit_hostile_A.md`, §7, checked in `check_additions_B.md`). This settles the reading that §10 (caveat) and `constructor_A2.md` leave open.
- **F2 (credit; §§8, 11).** Maxima of degree two between two saddles had been found in the project before: `targets/gef-basins/killer.md`, §1.2 (g_δ(z) = (z²+1)exp(−(½+δ)z²+z⁴), with a sketch of a proof), `targets/gef-basins/computation.md`, §6.4 (numerics), and the certified double edge of `paper/gef-basins`, Theorem B(i). Theorem 4 is the first complete analytic proof.
- **F3 (§9, item 1).** For "φ_n equal for odd n ≤ N, 0 otherwise" one has T = 0. Correct example: φ_n = 1 for all n ≤ N, where |T|/2S = 1−1/N.
- **F4 (§13).** Replace "the polynomial (z−1)∏_j(z−β_j)(1−β̄_jz), for which the circle |z| = 1 is invariant under the flow" by "the polynomial g(w) = P(w/R), P(z) = (z−1)∏_{j≤n}(z−β_j)(1−β̄_jz), R² = n+½, for which the circle |w| = R is invariant under the flow". "Approximates every entire function" means: uniformly on compact sets.
- **F5 (§6, proof of Lemma 5).** h_f is zero-free on D(a,3δ); this is needed because D(a_f,2δ) is not contained in D̄(a,2δ).
- **F6 (§10, "Natural conjecture").** To be read as a question.
- **F7 (§§4, 11).** [NSV], §12.3, asserts (A2) in passing ("since almost surely each saddle point is connected with two sinks"), without proof. "The leading term of the mean first passage time" should read "the leading non-constant term". Literature to be cited for the Neumann problem with a sink on the boundary: D. S. Grebenkov, Phys. Rev. Lett. 117 (2016), 260201 (exact formula in terms of the conformal map; critical points are not discussed).

*Shorter proofs found by the two readers* (used on the sheet): the identity 2S−Re(s_0T) = Σ_{m≥1}(m−½)|b_m−b_{m−1}|², b_n = s_0ⁿφ_n, b_0 = 0, in place of Lemma 2 (`blind_reconstruction_A.md`, §1.3; `audit_hostile_A.md`, §5.1); it also shows that V decreases strictly along every hyperbolic geodesic that ends at the sink, and |∇V| ≥ ½·(conformal radius). Explicit equidistributed zeros in place of the quadrature argument in §7(b) (`blind_reconstruction_A.md`, §5.2).
