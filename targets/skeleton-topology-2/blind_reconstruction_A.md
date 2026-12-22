Curated by Paata Ivanisvili

# Blind reconstruction A — target `skeleton-topology-2` (problem N068), level 1

Final version, 21 December 2026, 23:10 PT. Version 1 (verdict table and key identity) was saved at 22:01 PT, the full proofs at 22:22 PT.

## 0. Result

| Claim | Verdict | Proof in | Main tool |
|---|---|---|---|
| Theorem 1 (i) | **VALID** | §1.1–1.2 | explicit Neumann function of the disc |
| Theorem 1 (ii) | **VALID** | §1.3–1.4 | coefficient identity (I): the derivative of v towards the sink is −Σ(m−½)\|c_m\|² |
| Theorem 1′ | **VALID** | §2 | integration by parts in D, Koebe distortion, Liouville; reduction to Theorem 1 |
| Theorem 2 (a) | **VALID** | §4.1 | Theorem 1′ for the bulb |
| Theorem 2 (b) | **VALID** | §4.2 | the cell of a vertex of degree ≤ 1 would be an empty bulb |
| Theorem 3 (a) | **VALID** | §5.1 | Jordan curve theorem |
| Theorem 3 (b) | **VALID** | §5.2–5.3 | explicit polynomial (reflection in a circle) and persistence |
| Theorem 3 (c) | **VALID** | §5.4 | (a), (b) and asymptotic independence of far translates (Lemma 7) |
| Theorem 4 | **VALID** | §6 | explicit function (z²−1)exp((½+ε)z²+z⁴), symmetric pitchfork, persistence |

No statement has to be corrected. Three remarks.

1. *Theorem 1 (ii) is stronger than claimed.* It holds for every non-constant analytic Φ in 𝔻 with ∫|Φ′|²dA < ∞, injective or not. The function v = V∘Φ is strictly decreasing along every hyperbolic geodesic of 𝔻 that ends at s_0, and |∇V(z)| ≥ ½ρ_D(z) ≥ ½dist(z,∂D), where ρ_D(z) is the conformal radius of D at z.
2. *Theorem 1′ holds with C¹ in place of C^{1,α}.* The Kellogg–Warschawski theorem is not needed.
3. *Attribution of (A2).* (A2) is used as a black box, as permitted. The statements file credits it to Nazarov–Sodin–Volberg; it is not in that paper, whose Section 7 proves (A1) and (A3) (Lemmas 7.2, 7.3) but says nothing on trajectories joining two saddles. By a correction to the statements file received at 22:27 PT, (A2) is an earlier verified theorem of this project (Theorem 3.1 of its paper on the basins of the Gaussian entire function), which I have not opened. The Appendix, written before that correction, gives a short independent proof.

**Record of the blind.** I opened only the two allowed files of the project. At 22:11 PT a web search for literature on Question 12.5 returned, without being asked for it, an excerpt of the public progress log of this project. I did not open the full text and made no further search on the skeleton. The excerpt had one-line summaries of earlier partial results on N068 and one explicit example of a maximum of degree two, which is the example of §6 turned by 90°. All routes below were fixed before that: identity (I) and the verdict table were on disk at 22:01 PT (SHA-256 of version 1: aa394b28a5683c3bb83ea69e32fc676b6bd61d19813cf64b5cd36556e58f4c70), and the two explicit examples of §5.2 and §6.2 at 22:06 PT (`loop_and_degree_two.py`, SHA-256 bed6df8cb502fe45f97ba10a6735b7fe3bee656d252790beb72a6b2fceb64f2c). I leave it to the reader whether the run still counts as blind for §6.

**Imported theorems.**
(T1) Carathéodory: a conformal map of 𝔻 onto a Jordan domain extends to a homeomorphism of the closures (Pommerenke, *Boundary Behaviour of Conformal Maps*, Thm 2.6).
(T2) Koebe: if Φ is analytic and injective in 𝔻, then |Φ′(ζ)| ≥ |Φ′(0)|(1−|ζ|)/(1+|ζ|)³ and ¼(1−|ζ|²)|Φ′(ζ)| ≤ dist(Φ(ζ),∂Φ(𝔻)) ≤ (1−|ζ|²)|Φ′(ζ)| (ibid., Thm 1.3, Cor. 1.4).
(T3) Weyl's lemma: a distribution with Laplacian 0 is a harmonic function.
(T4) Stable manifold theorem for a hyperbolic zero of a C^r vector field, with continuous dependence of the local manifolds on the field (Palis–de Melo, *Geometric Theory of Dynamical Systems*, Ch. 2, Thm 6.2 and the text after it; Hirsch–Pugh, Proc. Symp. Pure Math. 14 (1970)). The Appendix uses C¹ dependence on a real parameter (Palis–Takens, *Hyperbolicity and Sensitive Chaotic Dynamics at Homoclinic Bifurcations*, App. 1).
(T5) The facts permitted in the statements file: (A1) and (A3) (Nazarov–Sodin–Volberg), (A2) (earlier theorem of this project, see remark 3), positive probability of {sup_{|z|≤R}|f−g| < ε}, stationarity.

**Notation.** Vectors of ℝ² are complex numbers; ∂_ζ = ½(∂_x − i∂_y). For real u: ∇u = 2·conj(∂_ζu), and the derivative of u in direction e is Re(2∂_ζu·e). D(p,r) is the open disc.

---

## 1. Theorem 1

### 1.1 The Neumann function with the flux removed at s_0

For w ∈ 𝔻 put G(ζ,w) = −(1/2π)(log|ζ−w| + log|1−w̄ζ|) + (1/π)log|ζ−s_0|.

**Lemma 1.** (a) ‖G(·,w)‖_{L²(𝔻)} + ‖∇_ζG(·,w)‖_{L¹(𝔻)} ≤ C with C independent of w ∈ 𝔻.
(b) ∫_𝔻 ∇_ζG(ζ,w)·∇η(ζ) dA(ζ) = η(w) − η(s_0) for all w ∈ 𝔻, η ∈ C¹(𝔻̄).

*Proof.* (a) |1−w̄ζ|² − |ζ−w|² = (1−|ζ|²)(1−|w|²) ≥ 0, so |ζ−w| ≤ |1−w̄ζ| ≤ 2. Hence |log|1−w̄ζ|| ≤ log 2 + |log|ζ−w|| and |∇_ζlog|1−w̄ζ|| = |w|/|1−w̄ζ| ≤ 1/|ζ−w|. For every p ∈ 𝔻̄, ∫_𝔻|ζ−p|^{−1}dA ≤ ∫_{|ζ−p|<2}|ζ−p|^{−1}dA = 4π, and ∫_𝔻 log²|ζ−p| dA is bounded uniformly in p.
(b) Let E_w = log|ζ−w| + log|1−w̄ζ|. For |ζ| = 1 we have w̄ζ/(1−w̄ζ) = w̄/(ζ̄−w̄), so ∂_nE_w = Re[ζ/(ζ−w)] − Re[w̄/(ζ̄−w̄)] = Re[(ζ−w)/(ζ−w)] = 1. Green's formula in 𝔻∖D(w,ε), ε → 0, gives ∫_𝔻∇E_w·∇η = ∫_𝕋η|dζ| − 2πη(w). For E = log|ζ−s_0| we have ∂_nE = Re[ζ/(ζ−s_0)] = ½ on 𝕋∖{s_0}. In 𝔻∖D(s_0,ε) the extra boundary arc has length (π+o(1))ε and ∂_nE = −1/ε on it, so ∫_𝔻∇E·∇η = ½∫_𝕋η|dζ| − πη(s_0). Now add: −(1/2π)(∫_𝕋η − 2πη(w)) + (1/π)(½∫_𝕋η − πη(s_0)) = η(w) − η(s_0). ∎

### 1.2 Existence, regularity, uniqueness (part (i))

Everything in 1.2–1.3 is proved for a **non-constant analytic Φ : 𝔻 → ℂ with A := ∫_𝔻|Φ′|²dA < ∞**, and with |D| replaced by A. If Φ is injective, A = |D|.

*Existence.* Put
 (1.1) v(ζ) = 2∫_𝔻 G(ζ,w)|Φ′(w)|² dA(w).
By Lemma 1(a), Minkowski's inequality and Fubini, v ∈ L²(𝔻), v ∈ W^{1,1}(𝔻) and ∇v = 2∫∇_ζG(·,w)|Φ′(w)|²dA(w). By Lemma 1(b) and Fubini,
 (1.2) ∫_𝔻∇v·∇η dA = 2∫_𝔻(η(w)−η(s_0))|Φ′(w)|²dA(w) = 2∫_𝔻η|Φ′|²dA − 2Aη(s_0), η ∈ C¹(𝔻̄).

*Regularity.* With η ∈ C_c^∞(𝔻), (1.2) says Δv = −2|Φ′|² in the sense of distributions. The right side is C^∞ in 𝔻, so by (T3) v is C^∞ in 𝔻 (after a change on a null set). If Φ is injective, V = v∘Φ^{−1} ∈ C^∞(D) and ΔV = Δv/|Φ′|² = −2.

*Uniqueness.* Let h ∈ W^{1,1}(𝔻) and ∫∇h·∇η = 0 for all η ∈ C¹(𝔻̄). Let F ∈ C_c^∞(𝔻), ∫F = 0, and η(ζ) = −(1/2π)∫(log|ζ−w| + log|1−w̄ζ|)F(w)dA(w). Then η ∈ C^∞(𝔻̄), −Δη = F, and ∂_nη = −(1/2π)∫F = 0 on 𝕋 by the computation in Lemma 1(b). For smooth h Green's formula gives ∫hF = −∫hΔη = ∫∇h·∇η; both sides are continuous in W^{1,1}(𝔻), and C^∞(𝔻̄) is dense there. So ∫hF = ∫∇h·∇η = 0 for all such F, and h is constant. This proves (i). ∎

### 1.3 The identity

**Proposition 2.** Let Φ(w) = Σ_{n≥0}a_nw^n be as in 1.2 and v the solution of (1.2). Put b_0 = 0, b_n = a_ns_0^n for n ≥ 1, and c_m = b_m − b_{m−1} for m ≥ 1. Then
 **(I)** −(d/dt)v(ts_0)|_{t=0} = Σ_{m≥1}(m−½)|c_m|² ≥ ½|Φ′(0)|², and the sum is strictly positive.

*Proof. Step 1 (gradient at 0).* Since 2∂_ζlog|ζ−p| = 1/(ζ−p) and 2∂_ζlog|1−w̄ζ| = −w̄/(1−w̄ζ),
 2∂_ζG(ζ,w) = −(1/2π)[1/(ζ−w) − w̄/(1−w̄ζ)] + (1/π)/(ζ−s_0), so 2∂_ζG(0,w) = (1/2π)(1/w + w̄ − 2s̄_0).
We may differentiate (1.1) at ζ = 0 under the integral: split |Φ′|² = χ|Φ′|² + (1−χ)|Φ′|² with a cut-off χ ∈ C_c^∞(D(0,½)), χ = 1 near 0. The first density is smooth with compact support (classical potential); for the second one the kernel is smooth in ζ near 0, uniformly in w ∈ supp(1−χ), and the density is in L¹. Hence
 (1.3) 2∂_ζv(0) = (1/π)∫_𝔻(1/w + w̄ − 2s̄_0)|Φ′(w)|²dA(w).

*Step 2 (coefficients).* We have A = πΣn|a_n|² < ∞. Integrate over |w| < r first; the series of Φ′ converges uniformly there, and only products with total angular frequency 0 survive:
 ∫_{|w|<r}w̄|Φ′|²dA = Σ_{n≥1}(n+1)a_{n+1}·nā_n·πr^{2n+2}/(n+1) = πΣ_{n≥1}n a_{n+1}ā_n r^{2n+2},
 ∫_{|w|<r}w^{−1}|Φ′|²dA = Σ_{n≥1}(n+1)a_{n+1}·nā_n·πr^{2n}/n = πΣ_{n≥1}(n+1)a_{n+1}ā_n r^{2n}.
Let r → 1. The left sides converge because w^{−1}|Φ′|² and |Φ′|² are integrable; the right sides converge because (2n+1)|a_{n+1}a_n| ≤ (n+½)(|a_{n+1}|²+|a_n|²) is summable. So
 (1.4) 2∂_ζv(0) = Σ_{n≥1}(2n+1)a_{n+1}ā_n − 2s̄_0Σ_{n≥1}n|a_n|².
Multiply by s_0, take real parts and use s_0a_{n+1}ā_n = b_{n+1}b̄_n, |a_n| = |b_n|:
 (1.5) −(d/dt)v(ts_0)|_{t=0} = 2Σ_{n≥1}n|b_n|² − Σ_{n≥1}(2n+1)Re(b_{n+1}b̄_n).

*Step 3 (summation by parts).* For N ≥ 1, expanding |b_m−b_{m−1}|² and collecting the coefficient of |b_k|², which is (k−½)+(k+½) = 2k for 1 ≤ k ≤ N,
 Σ_{m=1}^{N+1}(m−½)|b_m−b_{m−1}|² = Σ_{k=1}^{N}2k|b_k|² + (N+½)|b_{N+1}|² − Σ_{n=1}^{N}(2n+1)Re(b_{n+1}b̄_n);
the term n = 0 is absent because b_0 = 0. As N → ∞, (N+½)|b_{N+1}|² ≤ (N+1)|a_{N+1}|² → 0, being a term of a convergent series. With (1.5) this is the equality in (I). The term m = 1 is ½|b_1|² = ½|Φ′(0)|². If all c_m were 0, then all b_m = b_0 = 0 and Φ would be constant. ∎

### 1.4 Part (ii), and more

Let ζ_0 ∈ 𝔻, let T be an automorphism of 𝔻 with T(0) = ζ_0, and s_1 = T^{−1}(s_0) ∈ 𝕋. T is a diffeomorphism of 𝔻̄. So v∘T ∈ W^{1,1}(𝔻), and by conformal invariance of ∫∇·∇ and the change of variables formula, for η ∈ C¹(𝔻̄),
 ∫∇(v∘T)·∇η = ∫∇v·∇(η∘T^{−1}) = 2∫(η∘T^{−1})|Φ′|²dA − 2Aη(T^{−1}(s_0)) = 2∫η|(Φ∘T)′|²dA − 2Aη(s_1).
Thus v∘T is the solution of (1.2) for (Φ∘T, s_1), and Proposition 2 gives
 (1.6) −(d/dt)v(T(ts_1))|_{t=0} ≥ ½|Φ′(ζ_0)|²|T′(0)|², and the left side is > 0.
So ∇v(ζ_0) ≠ 0 for every ζ_0 ∈ 𝔻. If Φ is injective, Φ′ has no zeros and ∇V(Φ(ζ_0)) ≠ 0. **This proves Theorem 1 (ii).** ∎

*Corollaries.* The curve t ↦ T(ts_1), −1 < t < 1, is the hyperbolic geodesic through ζ_0 that ends at s_0, so v is strictly decreasing along every such geodesic. From |T′(0)| = 1−|ζ_0|², (1.6) gives |∇v(ζ_0)| ≥ ½|Φ′(ζ_0)|²(1−|ζ_0|²); dividing by |Φ′(ζ_0)| and using (T2),
 (1.7) |∇V(z)| ≥ ½ρ_D(z) ≥ ½dist(z,∂D), ρ_D(Φ(ζ)) = (1−|ζ|²)|Φ′(ζ)|, z ∈ D.

### 1.5 A second derivation of (I)

Let Φ ∈ C²(𝔻̄) and s_0 = 1, and put Ψ = Φ − Φ(0). Since Δ|Ψ|² = 4|Φ′|², v = −½|Ψ|² + Re H with H analytic, and ∂_xv(0) = Re H′(0) because Ψ(0) = 0. On 𝕋 the function Re(ζH′) has the boundary values k − 2Aδ_1, k = ½∂_r|Ψ|² = Re(ζΨ′Ψ̄), and ∫_𝕋k|dζ| = 2A. Taking the first Fourier coefficient,
 −∂_xv(0) = (1/π)∫_𝕋(1−cosθ)k dθ = (1/2π)∫_𝕋|1−ζ|²Re(ζΨ′Ψ̄)|dζ|.
With ψ = (1−ζ)Ψ and Re(1−ζ) = ½|1−ζ|² on 𝕋 one finds |1−ζ|²Re(ζΨ′Ψ̄) = Re(ζψ′ψ̄) − ½|ψ|². Therefore
 −∂_xv(0) = (1/π)∫_𝔻|ψ′|²dA − (1/4π)∫_𝕋|ψ|²|dζ| = Σ_{m≥1}(m−½)|c_m|², ψ = Σ_{m≥1}c_mζ^m,
which is (I) again. Positivity also follows from (1/π)∫_𝔻|ψ′|²dA ≥ (1/2π)∫_𝕋|ψ|²|dζ|, valid because ψ(0) = 0.

### 1.6 Special cases and necessity of the hypotheses

* D = 𝔻: V = 2log|z−s_0| − ½|z|². Then ∇V = 0 iff z̄(z−s_0) = 2, i.e. z = −s_0 or z = 2s_0. The only critical point in 𝔻̄ is the boundary point −s_0.
* *One* sink is needed: V = log|z²−1| − ½|z|² solves the problem in 𝔻 with half of the flux at each of ±1, and ∇V(0) = 0.
* The *constant* source is needed. In the half-plane {Im z > 0} with the sink at ∞, a unit point source at i gives v = −log|z−i| − log|z+i| (up to a factor). Smear the source over a small disc around i: v does not change outside the disc and has an interior maximum near i; adding a small positive, rapidly decreasing density does not destroy it. So the claim is false for general positive densities. In the disc the constant source becomes the density |Φ′|², and this special form is what makes (I) work.
* *Simple connectivity* is needed (numerically, §8): in an annular corridor with a neck opposite to the sink there is an interior maximum.

---

## 2. Theorem 1′

D is a bounded Jordan domain. Let Φ : 𝔻 → D be conformal, extended to a homeomorphism 𝔻̄ → D̄ by (T1), and s_0 = Φ^{−1}(a_0). Let v = V∘Φ, and let v_1 be the solution of Theorem 1(i) for (Φ,s_0). **Claim: v − v_1 is constant.** Then ∇V = ∇(v_1∘Φ^{−1}) ≠ 0 in D by Theorem 1(ii). Below only γ ∈ C¹ is used for the local graphs.

**Step 1 (weak form away from s_0).** For η ∈ C^∞(ℂ) vanishing near s_0,
 (2.1) ∫_𝔻∇v·∇η dA = 2∫_𝔻η|Φ′|²dA.
Let η̂ = η∘Φ^{−1} ∈ C(D̄) ∩ C^∞(D). Its support K_1 ⊂ D̄ is compact and does not contain a_0, and ∫_D|∇η̂|² = ∫_𝔻|∇η|² < ∞. Cover K_1∩∂D by finitely many open sets B_i, i ≥ 1, with a_0 ∉ B̄_i, such that after a rotation D∩B_i = {(x,y) ∈ B_i : y > γ_i(x)}, γ_i ∈ C¹. Take a partition of unity χ_0 ∈ C_c^∞(D), χ_i ∈ C_c^∞(B_i), Σχ_i = 1 on K_1, and g_i = χ_iη̂.
For i ≥ 1 and small τ > 0 let D_τ = {(x,y) ∈ B_i : y > γ_i(x)+τ}. The closure of D_τ∩supp χ_i is a compact subset of D, where V ∈ C² and g_i ∈ C^∞. Green's formula gives ∫_{D_τ}∇V·∇g_i = ∫_{y=γ_i(x)+τ}g_i∂_nV ds + 2∫_{D_τ}g_i. The outward normal at (x,γ_i(x)+τ) equals the one at (x,γ_i(x)), where ∂_nV = 0; ∇V is uniformly continuous on the compact set D̄∩supp χ_i ⊂ D̄∖{a_0}. So the boundary integral tends to 0 as τ → 0. As ∇V is bounded on supp g_i and ∇g_i ∈ L²(D), we get ∫_D∇V·∇g_i = 2∫_Dg_i. For i = 0 this is Green's formula with compact support. Summing, ∫_D∇V·∇η̂ = 2∫_Dη̂, and the change of variables z = Φ(ζ) gives (2.1). The same change of variables shows v ∈ W^{1,2}(𝔻∖D(s_0,r)) for every r > 0, because ∇V is bounded on the compact set Φ(𝔻̄∖D(s_0,r)).

**Step 2 (growth).** By (T2), |Φ(ζ)−a_0| ≥ dist(Φ(ζ),∂D) ≥ ¼(1−|ζ|²)|Φ′(ζ)| ≥ c(1−|ζ|)², c > 0. Also |Φ(ζ)−a_0| ≤ diam D. Hence
 (2.2) |v(ζ)| ≤ C(1+|log|Φ(ζ)−a_0||) ≤ C′(1+log(1/(1−|ζ|))).
This is the only place where the shape of ∂D near a_0 could enter, and (T2) needs no assumption on it.

**Step 3 (reflection).** h = v − v_1 is harmonic in 𝔻. Let ω = 𝒞(ζ) = (s_0+ζ)/(s_0−ζ). It maps 𝔻 onto ℍ = {Re ω > 0} and 𝔻̄∖{s_0} diffeomorphically onto ℍ̄. Let h̃ = h∘𝒞^{−1} on ℍ and h̃(−ω̄) = h̃(ω). By Step 1 and v_1 ∈ W^{1,1}(𝔻), h̃ ∈ W^{1,1}(ℍ∩D(0,R)) for all R, so its even extension is in W^{1,1}_loc(ℂ). For τ ∈ C_c^∞(ℂ) and τ*(ω) = τ(−ω̄),
 ∫_ℂ∇h̃·∇τ = ∫_ℍ∇h̃·∇(τ+τ*) = ∫_𝔻∇h·∇η = 0, η = (τ+τ*)∘𝒞,
because η is smooth on 𝔻̄ and vanishes near s_0, so that (2.1) for v and (1.2) for v_1 have the same right side. By (T3) h̃ is harmonic in ℂ.

**Step 4 (Liouville).** Let ω = te^{iφ}, t ≥ 1, |φ| < π/2, ζ = 𝒞^{−1}(ω). Then 1−|ζ|² = 4Re ω/|1+ω|² ≥ 4t cosφ/(1+t)² ≥ cosφ/t, so by (2.2)
 ∫_{−π/2}^{π/2}|v|dφ ≤ C″(1+log t), since ∫log(1/cosφ)dφ < ∞.
Next, v_1 ∈ L²(𝔻) by (1.1), and dA(ζ) = 4|1+ω|^{−4}dA(ω), so ∫_1^∞(∫_{−π/2}^{π/2}|v_1|²dφ)t^{−3}dt < ∞. Since ∫^∞dt/t = ∞, there are t_j → ∞ with ∫|v_1(t_je^{iφ})|²dφ = o(t_j²). Together ∫_0^{2π}|h̃(t_je^{iφ})|dφ = o(t_j). Write h̃ = Re Σ_{k≥0}γ_kω^k. For k ≥ 1, |γ_k|t^k ≤ (1/π)∫_0^{2π}|h̃(te^{iφ})|dφ; with t = t_j → ∞ we get γ_k = 0. So h̃ is constant. ∎

*Remark.* If D has a thin cusp at a_0 (width x^β at distance x, β > 1), the potential of Theorem 1 behaves like −c·x^{1−β}, c > 0, there, so no V as in Theorem 1′ exists. The theorem is still true, and Step 4 shows how the hypothesis fixes V whenever it exists.

---

## 3. Local facts on the gradient flow

For an entire g ≢ 0 let U_g = log|g| − ½|z|² and X_g = −∇U_g = z − conj(g′/g) outside the zeros of g. "g-trajectory" means trajectory of X_g. Let f_j be entire, f_j → g uniformly on D(0,R). Then f_j → g with all derivatives uniformly on compact subsets of D(0,R), and X_{f_j} → X_g in C^k away from the zeros of g. All curves and points below are supposed to lie in D(0,R−1).

**Lemma 3 (sinks).** Let a be a simple zero of g. For all small r > 0 and j ≥ j(r): f_j has exactly one zero a_j in D(a,3r), it is simple, a_j → a, and every f_j-trajectory that meets D(a,r) stays in D(a,3r) from then on and ends at a_j. Consequently, if the g-trajectory of p ends at a and p_j → p, then the f_j-trajectory of p_j ends at a_j for large j. In particular (f_j = g) the set of points whose g-trajectory ends at a is open.
*Proof.* Write f_j = (z−a_j)k_j; k_j and k_j′/k_j are bounded on D(a,3r) uniformly in j. If |Z−a_j| ≤ 2r, then
 (d/dτ)|Z−a_j|² = 2Re[conj(Z−a_j)X_{f_j}(Z)] = −2 + 2Re[conj(Z−a_j)(Z − conj(k_j′/k_j)(Z))] ≤ −2 + 4rM ≤ −1
for r small. So D(a_j,2r) ⊃ D(a,r) is forward invariant and a_j is reached in finite time. The second part follows by continuous dependence on a finite time interval, after which the trajectory is in D(a,r). ∎

**Lemma 4 (saddles).** Let s be a nondegenerate saddle of U_g. Use orthonormal coordinates with s = 0, the x-axis in the descending and the y-axis in the ascending direction of U_g. For a small square N = {|x| ≤ δ, |y| ≤ δ} and all large j:
(a) X_{f_j} has exactly one zero s_j in N, a nondegenerate saddle, and s_j → s; X_{f_j} points out of N on |x| = δ and into N on |y| = δ; moreover U_{f_j} < U_{f_j}(s_j) on |x| = δ, so a trajectory that has left N never converges to s_j;
(b) W^s_loc(s_j) := {p ∈ N : the forward f_j-trajectory stays in N} is a graph x = φ_j(y), W^u_loc(s_j) := {p ∈ N : the backward f_j-trajectory stays in N} is a graph y = ψ_j(x), and φ_j → φ, ψ_j → ψ uniformly, where φ, ψ belong to g;
(c) let p_j ∈ N, p_j → p ∈ W^s_loc(s)∖{s}. For large j, either p_j ∈ W^s_loc(s_j) and its trajectory converges to s_j, or its trajectory leaves N at a point q_j, and the distance of q_j to the set {e_+,e_−}, e_± = (±δ,ψ(±δ)), tends to 0;
(d) let p_j ∈ N, p_j → p ∈ W^u_loc(s)∖{s}, p_j above the graph of ψ_j. Then the backward trajectory of p_j leaves N at q_j → (φ(δ),δ). Similarly below the graph, with (φ(−δ),−δ).
*Proof.* (a), (b): X_g = (λx, −μy) + O(|z|²) with λ, μ > 0, λ−μ = div X_g = 2; use the implicit function theorem and (T4). On |x| = δ, U_g − U_g(s) = −½λδ² + ½μy² + O(δ³) ≤ −δ² + O(δ³) < 0, and the same holds for f_j, j large; since U_{f_j} decreases along trajectories, this gives the last statement of (a). A trajectory that stays in N for all positive time converges to s_j, since U_{f_j} is strictly decreasing along it and its limit set consists of critical points in N. (c) Suppose the trajectory of p_j leaves N, after time t_j. By (a) it leaves through |x| = δ (and never converges to s_j). The g-trajectory of p stays in N for all positive times (and in the interior of N after a short time), so t_j → ∞ by continuous dependence. Let q be a limit point of (q_j). For each T, the backward g-trajectory of q on [−T,0] is a limit of backward f_j-trajectories of q_j that lie in N. So the whole backward g-trajectory of q lies in N, i.e. q ∈ W^u_loc(s), and |x(q)| = δ: q = e_±. (d) is (c) for the reversed flow; a trajectory cannot cross W^u_loc(s_j), so from above it leaves through y = δ. ∎

**Lemma 5.** Let s be a nondegenerate saddle of U_g whose descending separatrices δ_1(s), δ_2(s) end at simple zeros a_1, a_2 of g (a_1 = a_2 allowed). Let the g-trajectory Γ_p of p ≠ s converge to s, and p_j → p. Then for large j the f_j-trajectory of p_j converges to s_j or ends at the zero of f_j near a_1 or near a_2, and it stays in any prescribed neighbourhood of Γ_p ∪ {s} ∪ δ_1(s) ∪ δ_2(s) ∪ {a_1,a_2}. Moreover the descending separatrices of s_j end at the zeros of f_j near a_1 and a_2.
*Proof.* Follow Γ_p until it is in N, use Lemma 4(c), then Lemma 3 for the points q_j → e_± ∈ δ_1(s)∪δ_2(s). The points (±δ,ψ_j(±δ)) → e_± lie on the descending separatrices of s_j; use Lemma 3 again. ∎

---

## 4. Theorem 2

Fix f in the almost sure event of (A1)–(A3); U = U_f, X = −∇U.

### 4.1 Part (a): no empty bulb

Let s be a loop saddle, a the common end of δ_1(s), δ_2(s), and B its bulb. Suppose f has no zero in B.

*B and U satisfy the hypotheses of Theorem 1′ with a_0 = a.* B is a bounded Jordan domain. J_s∖{a} = δ_1(s)∪{s}∪δ_2(s) is the unstable manifold of s, a real-analytic curve. Near a point b of it J_s is a single analytic arc, which cuts a small disc around b in two sides. Each side lies in one component of ℂ∖J_s, and b is a boundary point of both components, so exactly one side is in B: after a rotation, B is near b the set above an analytic graph. On J_s there is no zero of f except a, and there is none in B. So U ∈ C^∞(B̄∖{a}), ΔU = −2 in B. ∂_nU = 0 on J_s∖{a}, because ∇U is tangent to trajectories and vanishes at s. Since a is a simple zero, U − log|z−a| is continuous on B̄, so |U| ≤ C(1+|log|z−a||) on B. By Theorem 1′, **∇U ≠ 0 in B**.

*But U has a critical point in B.* U is upper semicontinuous on B̄ with U(a) = −∞, so it attains its maximum over B̄. Along δ_i(s) U decreases from U(s), so max_{J_s}U = U(s). Let e be the unit eigenvector of the positive eigenvalue of the Hessian at s. It is orthogonal to the tangent of J_s at s, so s+te and s−te lie on different sides of J_s for small t > 0, one of them in B; and U(s±te) > U(s). Hence max_{B̄}U is attained in B, at a critical point. Contradiction. ∎

### 4.2 Part (b): no vertex of degree 0 or 1

Let m be a local maximum of U, and let C be the component around m of a level set {U = U(m)−κ}, κ > 0 small: a smooth Jordan curve on which X points outwards. Every nonconstant trajectory from m crosses C exactly once, and every point θ ∈ C lies on such a trajectory Γ_θ. By (A3), Γ_θ ends at a zero or converges to a saddle; the second case occurs for exactly deg(m) points θ, because the trajectories that converge to saddles are the ascending separatrices. Let W be the union of {m} and all trajectories from m. W is connected, contains no zero of f, and its only critical point is m. W is open, because it is the set of points whose backward trajectory enters the open domain bounded by C, which is backward invariant.

*Case deg(m) = 1.* Let θ_0 ∈ C be the point with Γ_{θ_0} = σ_1(s) for a saddle s.

(1) *s is a loop saddle.* By Lemma 3 the end a(θ) of Γ_θ is locally constant on the connected set C∖{θ_0}, so a(θ) = a for all θ ≠ θ_0. By (A2), (A3) δ_1(s) and δ_2(s) end at zeros a_1, a_2. Take points p_k → e_+ ∈ δ_1(s) (notation of Lemma 4 with f_j = g = f), not on W^u_loc(s) and on the side of σ_1(s). By Lemma 4(d) their backward trajectories come close to σ_1(s) and, following it for a bounded time, cross C at points θ_k → θ_0; θ_k ≠ θ_0 because p_k ∉ σ_1(s). By Lemma 3 the trajectories of p_k end at a_1 for large k. So a_1 = a. In the same way a_2 = a.

(2) *W is bounded and ∂W ⊂ J_s.* Let z_k ∈ W with z_k → z ∈ ∂W or |z_k| → ∞. The closed domain bounded by C is a compact part of the open set W, so for large k z_k is outside it: z_k = Γ_{θ_k}(τ_k) with τ_k ≥ 0 counted from C. Pass to a subsequence with θ_k → θ_*. If θ_* ≠ θ_0, then for every small r there is T such that Γ_{θ_k}(τ) ∈ D(a,3r) for τ ≥ T and all large k (Lemma 3). So z_k stays bounded, and z ∈ Γ_{θ_*} ∪ {closed disc of radius 3r about a}. As W is open, z ∉ W, so z ∉ Γ_{θ_*}; let r → 0: z = a. If θ_* = θ_0, Lemma 5 gives that z_k stays bounded and z ∈ σ_1(s)∪{s}∪δ_1(s)∪δ_2(s)∪{a}; since σ_1(s) ⊂ W, z ∈ J_s.

(3) *W is the bulb of s.* W∩J_s = ∅: s and a are not in W, and backward in time the points of δ_i(s) converge to s and not to m. So the connected set W lies in one component Ω of ℂ∖J_s. It is open, and closed in Ω by (2). So W = Ω, and Ω is bounded, i.e. Ω is the bulb of s. But W contains no zero of f. This contradicts (a).

*Case deg(m) = 0.* Now a(θ) = a for all θ ∈ C, and the first alternative of (2) shows that W is bounded and ∂W ⊂ {a}. Then W is open and closed in the connected set ℂ∖{a}, so W = ℂ∖{a}, which is unbounded. Contradiction. ∎

*Remark (not used below).* Conversely (b) implies (a), if one also uses that K is connected. Every cycle of K encloses a zero of f: a saddle on the cycle has a descending separatrix that enters the inner domain, cannot cross the cycle, and ends at a zero. So the part of K inside an empty bulb would be a finite tree that is attached to the rest of K by e_s only, and such a tree has a vertex of degree 1 in K. In this sense (a) and (b) say the same.

---

## 5. Theorem 3

### 5.1 Part (a)

Let s be a loop saddle. J_s consists of s, the zero a and the trajectories δ_1(s), δ_2(s). It contains no local maximum. If s′ ≠ s is a saddle, then e_{s′}∩J_s = ∅: s′ ∉ J_s, and σ_i(s′) is a trajectory that converges to s′, so it is different from, hence disjoint to, δ_1(s) and δ_2(s), which end at a. So K∖e_s ⊂ ℂ∖J_s. The stable manifold of s crosses J_s at s orthogonally, so near s one of σ_1(s), σ_2(s) is inside the bulb and the other one outside. Both are disjoint from J_s, so they stay there. Their origins m_1(s), m_2(s) are not on J_s, so one is in the bulb, the other in the exterior. Both are in K∖e_s. Hence K∖e_s meets both components of ℂ∖J_s and is not connected. ∎

### 5.2 A polynomial with a loop saddle around n zeros

**Reflection.** Let n ≥ 1, R = √(n+½), z_1,…,z_n ∈ D(0,R) and g(z) = (z−R)Π_{j=1}^n(z−z_j)(R²−z̄_jz). *Then ∂_rU_g = 0 on |z| = R, z ≠ R.* Indeed r∂_rU_g = Re(zg′/g) − |z|². For |z| = R: Re[z/(z−R)] = ½, and by R² = zz̄
 Re[z/(z−z_j) − z̄_jz/(R²−z̄_jz)] = Re[z/(z−z_j)] − Re[z̄_j/(z̄−z̄_j)] = Re[(z−z_j)/(z−z_j)] = 1.
So r∂_rU_g = ½ + n − R² = 0. (The value of R is the area law 2|D(0,R)| = 2πn + π.)

**Choice of the zeros.** Let N = n+1, ρ = R−½, z_j = −ρe^{2πij/N} for j = 1,…,n: N equally spaced points, and the one next to −R is left out. So P(z) := Π(z−z_j) = (z^N−(−ρ)^N)/(z+ρ). The zeros R, z_j, R²/z̄_j of g are distinct, hence simple; exactly z_1,…,z_n are in D(0,R).

On the circle let z = −Re^{it}, −π < t < π. Then |R²−z̄_jz| = R|z−z_j|, |z−R| = 2R cos(t/2) and |P(z)| = |R^Ne^{iNt}−ρ^N|/|Re^{it}−ρ|. With q = (ρ/R)^N ∈ (0,1), u(t) := U_g(−Re^{it}) is, up to a constant,
 log cos(t/2) + log(1+q²−2q cos Nt) − log(R²+ρ²−2Rρcos t),
 u′(t) = −½tan(t/2) + 2Nq sin(Nt)/(1+q²−2q cos Nt) − 2Rρ sin t/(R²+ρ²−2Rρcos t).
For 0 < t < π: tan(t/2) ≥ t/2, |sin Nt| ≤ Nt, 1+q²−2q cos Nt ≥ (1−q)², and the last term is ≤ 0. So u′(t) ≤ −t(¼ − κ_n) with κ_n = 2N²q/(1−q)². Since N/R ≥ √n, q = (1−1/(2R))^N ≤ e^{−√n/2}, so κ_n → 0. **Let n_0 be such that κ_n ≤ 1/8 for n ≥ n_0**, and let n ≥ n_0. Then u′ < 0 on (0,π), and u′ > 0 on (−π,0) because u is even. Further
 u″(0) = −¼ + κ_n − 2Rρ/(R−ρ)² < −8Rρ.

**The saddle.** Let s = −R. ∇U_g(s) = 0, since both the radial and the tangential derivative vanish. Let H be the Hessian at s, T the unit tangent and ν the unit normal of the circle. As ∇U_g(s) = 0, H(T,T) = u″(0)/R² < −8ρ/R = −8(1−1/(2R)) < −2. Differentiating ∂_rU_g = 0 along the circle gives H(T,ν) = 0. As tr H = −2, H(ν,ν) > 0. So s is a nondegenerate saddle with descending directions ±T. The two half circles {−Re^{it} : 0 < ±t < π} are invariant and contain no critical point; on them U_g decreases from s to the zero R. So they are the descending separatrices of s: **s is a loop saddle of U_g, J_s = {|z| = R}, and its bulb contains exactly the n simple zeros z_1,…,z_n.**

### 5.3 Persistence, and part (b)

**Lemma 6 (loop saddles persist).** Let s be a loop saddle of U_g (nondegenerate, with simple end zero a) in the above sense, J_s and its bulb in D(0,R_1), with exactly n zeros of g in the bulb and no zero on J_s except a. Then there is ε > 0 such that for every entire f with sup_{|z|≤R_1+2}|f−g| < ε, U_f has a loop saddle s_f with J_{s_f} ⊂ D(0,R_1+1) and exactly n zeros of f (with multiplicity) in the bulb.
*Proof.* Otherwise there are f_j → g uniformly on D(0,R_1+2) without such a saddle. By Lemma 5 both descending separatrices of s_j end at the zero a_j of f_j near a, so s_j is a loop saddle. The curves J_{s_j} have parametrisations that converge uniformly to one of J_s: inside N by Lemma 4(b), then on a finite time interval by continuous dependence, and the rest lies in D(a,3r) with r arbitrarily small (Lemma 3). So the winding numbers of J_{s_j} converge to those of J_s, uniformly on compact subsets of ℂ∖J_s. By Hurwitz' theorem the zeros of f_j in D(0,R_1+1) converge to those of g with multiplicity; only a_j comes near J_s, and it lies on J_{s_j}. So for large j the bulb of s_j contains exactly n zeros of f_j. Contradiction. ∎

*Part (b).* Take g from 5.2, n ≥ n_0, and ε from Lemma 6. The event {sup_{|z|≤R_1+2}|f−g| < ε} has positive probability, and on it (intersected with (A1)–(A3)) U has a loop saddle whose bulb contains exactly n zeros. ∎

### 5.4 Infinitely many, and part (c)

For w ∈ ℂ let T_wf(z) = f(z+w)e^{−zw̄−|w|²/2}. Then U_{T_wf}(z) = U_f(z+w), and T_wf has the law of f, because the covariances agree: E T_wf(z)conj(T_wf(z′)) = e^{zz̄′}.

**Lemma 7.** Let g be entire, R > 0, ε > 0. Almost surely the event E_w = {sup_{|z|≤R}|T_wf−g| < ε} occurs for infinitely many w ∈ {3Rk : k ∈ ℕ}.
*Proof.* The law of sup_{|z|≤R}|f−g| has at most countably many atoms, so we may decrease ε such that P(sup_{|z|≤R}|f−g| = ε) = 0. Let p = P(E_w) = P(E_0) > 0. For |z|, |z′| ≤ R,
 |E T_wf(z)conj(T_{w′}f(z′))| = exp(Re[−zw̄−z̄′w′−½|w|²−½|w′|²+(z+w)(z̄′+w̄′)]) ≤ exp(−½|w−w′|²+2R|w−w′|+R²),
since the exponent equals −½|w−w′|² + Re[z(w̄′−w̄) + z̄′(w−w′) + zz̄′]. So the covariances tend to 0 as |w−w′| → ∞, uniformly in z, z′. The pair (T_wf,T_{w′}f) is jointly Gaussian; its two marginal laws on C(D̄(0,R)) are fixed, so the pairs are tight, and every weak limit as |w−w′| → ∞ is a pair of independent copies of f. The set {sup|φ_1−g| < ε, sup|φ_2−g| < ε} is a continuity set of the limit law, so P(E_w∩E_{w′}) → p² as |w−w′| → ∞. For S_M = Σ_{k=1}^M1_{E_{3Rk}} this gives E(S_M/M−p)² → 0. So for every L, P(S_∞ ≤ L) ≤ P(S_M/M ≤ L/M) → 0 as M → ∞, and S_∞ = ∞ almost surely. ∎

*Part (c).* Take g, R := R_1+2 and ε from 5.3 for one n ≥ n_0. Almost surely E_w occurs for infinitely many w = 3Rk. For each of them U_f(·+w) = U_{T_wf} has a loop saddle in D(0,R), i.e. U_f has one in D(w,R); these discs are disjoint. So U has infinitely many loop saddles, and by (a) K has infinitely many isthmuses. ∎

---

## 6. Theorem 4

### 6.1 Persistence of the degree

**Lemma 8.** Let m be a nondegenerate local maximum of U_g, g entire. Suppose that every nonconstant g-trajectory from m either ends at a simple zero of g or is one of exactly k trajectories that converge to nondegenerate saddles, and that the descending separatrices of these saddles end at simple zeros. Then there are R, ε > 0 such that for every entire f with sup_{|z|≤R}|f−g| < ε, U_f has a nondegenerate local maximum m_f ∈ D(m,1) such that exactly k of the f-trajectories from m_f converge to saddles, and all others end at zeros of f.
*Proof.* Let C be a small level curve of U_g around m as in 4.2, and let p_1,…,p_k ∈ C be the points on the exceptional trajectories. By Lemmas 3 and 5 (with f_j = g) and compactness of C all g-trajectories from m, and the descending separatrices of the saddles, lie in some D(0,R−1). Suppose f_j → g uniformly on D(0,R). For large j the closed domain bounded by C contains exactly one critical point m_j of U_{f_j}, a nondegenerate maximum, and X_{f_j} points outwards on C. So each f_j-trajectory from m_j crosses C exactly once, and each point of C is on such a trajectory.
*At least k.* Let p_i lead to the saddle s. By Lemma 4(a) its trajectory enters N only once and then stays there; say it enters through y = δ, at (φ(δ),δ). The point (φ_j(δ),δ) → (φ(δ),δ) is on the stable manifold of s_j; following it backwards for a bounded time we reach C at a point p_{i,j} → p_i. These k points are distinct for large j.
*At most k, and all others end at zeros.* Suppose that for infinitely many j there is p′_j ∈ C∖{p_{1,j},…,p_{k,j}} whose f_j-trajectory does not end at a zero. Pass to a limit p′_j → p′ ∈ C. If p′ ∉ {p_1,…,p_k}, Lemma 3 gives a contradiction. If p′ = p_i, then by Lemma 5 the trajectory of p′_j converges to s_j. It enters N near (φ(δ),δ) through y = δ, and by Lemma 4(a) it does not leave N afterwards, so it enters at the point (φ_j(δ),δ). Thus p′_j and p_{i,j} are on the same trajectory from m_j, which crosses C once: p′_j = p_{i,j}. Contradiction. ∎

If f also satisfies (A1)–(A3), then k is the degree of the vertex m_f of K.

### 6.2 A maximum of degree two

Let g_ε(z) = (z²−1)exp((½+ε)z²+z⁴), 0 ≤ ε ≤ ½, U_ε = U_{g_ε} = log|z²−1| + (½+ε)Re z² + Re z⁴ − ½|z|², X_ε = −∇U_ε = X¹+iX². U_ε is even in x and in y, so both axes are invariant.

*Real axis.* For 0 < x < 1, X¹(x,0) = 2x[1/(1−x²) − ε − 2x²] > 0, because 1/v + 2v ≥ 2√2 with v = 1−x² gives 1/(1−x²) − 2x² ≥ 2√2−2 > ½ ≥ ε. So the segment (0,1) is a trajectory that ends at the simple zero 1.

*Imaginary axis.* With Y = y², U_ε(iy) = log(1+Y) − (1+ε)Y + Y² and dU_ε/dY = F(Y) := 1/(1+Y) − (1+ε) + 2Y = [2Y²+(1−ε)Y−ε]/(1+Y). For 0 < ε ≤ ½ F has exactly one positive zero Y_0, F < 0 on [0,Y_0), F > 0 beyond, and Y_0 < 2ε, since 8ε²+2ε(1−ε)−ε = ε+6ε² > 0. Let y_0 = √Y_0 and s_± = ±iy_0. So U_ε(iy) decreases on (0,y_0) and increases for y > y_0.

*The critical points 0, s_+, s_−, for 0 < ε ≤ ½.* Near 0, U_ε = const − (1−ε)x² − εy² + O(|z|⁴): **m = 0 is a nondegenerate maximum**. At s_±: U_xy = 0 by symmetry, U_yy = 4Y_0F′(Y_0) > 0 because F′(Y) = 2−(1+Y)^{−2} > 0, and U_xx = −2−U_yy < 0. So s_± are nondegenerate saddles with vertical ascending direction. The segments from 0 to s_± are trajectories from m that converge to s_±.

**Claim.** *For all small ε > 0, every trajectory from m that is not on the imaginary axis ends at 1 or −1, and so do the descending separatrices of s_±.*

*Proof.* By symmetry consider x > 0. For |z| < 1, g_ε′/g_ε = −(1−2ε)z + 2z³ − 2z⁵ − 2z⁷ − …, so with functions A_ε, B_ε that are smooth in (x,y,ε)
 X¹ = xA_ε, A_ε = 2−2ε+O(|z|²); X² = yB_ε, B_ε = 2ε+6x²−2y²+O(|z|⁴).
Choose δ ∈ (0,1) such that on Q = [0,δ]×[−δ,δ], for all ε ∈ [0,½]: A_ε ≥ ½ and |B_ε−(2ε+6x²−2y²)| ≤ x²+y². In particular B_0 ≤ 7x²−y² on Q.

(A) *If the whole backward X_0-trajectory (x(τ),y(τ)), τ ≤ 0, of a point of Q lies in Q, then y(0) = 0.* We have x(τ) ≤ δe^{τ/2} for τ ≤ 0. If y(0) ≠ 0, then
 log|y(τ)| = log|y(0)| − ∫_τ^0B_0dτ′ ≥ log|y(0)| − 7∫_τ^0x²dτ′ + ∫_τ^0y²dτ′ ≥ log|y(0)| − 7δ² + ∫_τ^0y²dτ′.
So |y| ≥ c := |y(0)|e^{−7δ²} on (−∞,0], hence ∫_τ^0y² ≥ c²|τ| → ∞ and |y(τ)| → ∞. Contradiction.

(B) Let Γ be a trajectory of X_ε, ε small, that starts (τ → −∞) at 0 or at s_± and lies in x > 0. It starts in the interior of Q relative to x ≥ 0. In Q, dx/dτ ≥ x/2, so Γ leaves Q; let q_ε(Γ) be the first exit point. It lies on {x = δ}∪{|y| = δ}, and the backward trajectory of q_ε(Γ) lies in Q. If ε_j → 0 and q_{ε_j}(Γ_j) → q, then by continuous dependence on the initial point and on ε the backward X_0-trajectory of q lies in Q. By (A) q = (δ,0). So q_ε(Γ) → (δ,0) as ε → 0, uniformly in Γ.

(C) The X_0-trajectory of (δ,0) runs along the real axis to the simple zero 1. As g_ε → g_0 locally uniformly, Lemma 3 shows that for ε small all trajectories Γ of (B) end at 1. ∎

Fix such an ε. By the Claim, exactly two trajectories from m = 0 converge to saddles, namely to s_+ and s_−, and all others end at ±1. So Lemma 8 applies with k = 2.

### 6.3 Conclusion

With R, ε′ from Lemma 8 for g = g_ε, the event {sup_{|z|≤R}|f−g| < ε′} has positive probability, and on it (with (A1)–(A3)) K has a vertex of degree exactly two in D(0,1). By Lemma 7, almost surely sup_{|z|≤R}|T_wf−g| < ε′ for infinitely many w = 3Rk; since U_f(·+w) = U_{T_wf}, each of them gives a vertex of degree two of K in D(w,1). So there are infinitely many. ∎

---

## 7. Question 12.5 and the literature

**Is Theorem 2(b) a restriction in the sense of the question?** Yes. By a finite part of the skeleton one has to understand a finite plane graph together with the information which of its vertices are shown with all their edges (otherwise a vertex of a finite subgraph can have any small degree for trivial reasons). The restrictions that hold for soft reasons are: K is a connected plane graph, and every face is simply connected and contains exactly one zero. A plane graph with a vertex of degree one inside a face, for instance a loop with one pendant edge inside, respects all of them. By Theorem 2(b) such a finite part almost surely never occurs. The restriction is not soft: it uses that the source −ΔU = 2 is constant. For a non-constant positive density the corresponding Neumann problem can have an interior maximum (§1.6), and then this argument no longer excludes vertices of degree one.

**What Theorems 3 and 4 add.** They show where the restriction stops. Isthmuses occur, so K is not 2-edge-connected. What Theorem 2 excludes is an isthmus whose bounded side is a tree (see the remark at the end of §4), while bounded sides with exactly n zeros do occur for every n ≥ n_0. Vertices of degree two occur, so the bound "degree ≥ 2" cannot be improved. They do not give a list of all restrictions, and I do not claim that Theorem 2 is the only one. In particular I do not know the smallest number of zeros in a bulb.

**In print?**
* The question is Question 12.5 of Nazarov–Sodin–Volberg (GAFA 17 (2007), arXiv:math/0510654). It is repeated as unanswered in the survey of Nazarov and Sodin, *Random complex zeroes and random nodal lines* (ICM 2010, arXiv:1003.4237, §2.2.3).
* Theorem 1 (constant source, point sink on the boundary): I found no paper that states it. Close relatives: (1) the formula for the mean first passage time to a boundary arc in a simply connected domain by conformal mapping (D. Grebenkov, Phys. Rev. Lett. 117 (2016) 260201, arXiv:1612.05889) — a representation formula, with no statement on critical points; (2) the narrow escape problem for the disc (Singer–Schuss–Holcman, J. Stat. Phys. 122 (2006), arXiv:math-ph/0412050); (3) very recent preprints which prove that first Neumann eigenfunctions of simply connected planar domains have no interior critical points (arXiv:2611.29324, 2611.41035, 2611.38451 and the preprint of September 2026 quoted there). I did not check their proofs; (4) the problem Δv = −2 with Dirichlet data, where critical points in the interior exist and are counted (Lundberg–Ramachandran, Complex Anal. Synerg. 7 (2021), arXiv:1907.08376). Formally, Theorem 1 is a limit case of (3): attach a very large room to D at s_0 through a very thin channel; on D the first eigenfunction is then const·(1+½μV+o(μ)). I found the point-sink problem in none of these papers. Identity (I) is much more elementary than the methods of (3).
* Theorems 2 and 3: I found nothing in print.
* Theorem 4: a preprint of 9 December 2026 (doi:10.5281/zenodo.25026503), on the mean number of neighbours of a basin, uses by its abstract the function (w²−A)e^{w⁴/4}, A > 2 close to 2, to get two saddles joined to the same pair of zeros. This is the same pitchfork as in §6.2, so the mechanism of Theorem 4 is in that preprint, although its abstract does not speak of vertices of degree two. I read the abstract only.

---

## 8. Numerical checks (`code_blind_A/`)

* `fd_corridors.py` — run before the proof was written. Five-point scheme with mirror boundary for ΔV = −2 and one sink in a boundary cell; critical cells are found with the piecewise-linear index. 22 simply connected cases (corridor 10×1, spiral corridor, two and four rooms joined by thin necks, comb, cross; sinks at ends, corners, in necks, in dead ends) and 60 random polyominoes: **no interior critical cell**, and min|∇V|/dist(z,∂D) ≥ 1.43, consistent with (1.7). Controls in which interior critical points must and do appear: annular corridor with a neck, two sinks in a square, two bumps as source.
* `identity_check.py` — (I) for 200 random polynomials Φ (in general not injective), with v computed independently from the boundary condition: relative error ≤ 2·10⁻¹⁵ at 0 and ≤ 2·10⁻¹⁴ at random points ζ_0; the weak form (1.2) by quadrature: error < 10⁻¹².
* `loop_and_degree_two.py` — the examples of §5.2 and §6.2. On the circle |U_r| < 10⁻⁸; with the free distance d = R−ρ ∈ (0,1) instead of ½ the family of §5.2 works for all n with 18 ≤ n ≤ 399. A variant with n = 80 keeps its loop saddle around 80 zeros under random perturbations of relative size up to 10⁻⁵. For g_ε the degree of m is 2 for ε = 0.01 and 0.003, also after perturbation; for ε = 0.1 four further saddles are joined to m and the degree is 6, so "ε small" in the Claim is really needed.
* `gef_skeleton.py` — the skeleton of random samples of f. All zeros and critical points in |z| < 9 are found by Newton's method, the number of them is compared with the argument principle, and the separatrices are followed numerically. 650 samples (31 of them rejected by the count) gave in |z| < 5: 15433 zeros, 20670 saddles, 5203 local maxima (per zero 1.339 and 0.337; the known means are 4/3 and 1/3). Degrees of the maxima: mean 7.92 (expected 8), **minimum 2**, maximum 26; **no maximum of degree 0 or 1**, as Theorem 2(b) says; exactly one of degree 2. No loop saddle was met, so loops are rare; Theorem 3 does not rest on this run.
* `degree_two_sample.py` — the maximum of degree 2 in sample 617, recomputed with steps five times finer: two saddles, both joined to the same two zeros, and all of 3600 trajectories from the maximum end at these two zeros. The maximum is nearly degenerate and one saddle is at distance 0.03, i.e. the picture of §6.2.
* `skeleton_tools.py` — common routines. `logs.txt` — the output of all runs.

---

## Appendix. A proof of (A2)

*Almost surely no trajectory of −∇U joins two saddles.* (Not needed: (A2) may be used as a black box. This is an independent proof.)

Let f satisfy (A1), and let Z(τ), τ ∈ ℝ, be a trajectory from a saddle s_1 to a saddle s_2, Γ̄ its closure, ξ = Z′ = X_f(Z). For a polynomial h let f_t = f+th, t ∈ ℝ. As log|f_t| = log|f| + tRe(h/f) + O(t²) near Γ̄, ∂_tX_{f_t}|_{t=0} = Y := −∇Re(h/f). Let Σ be a short segment that crosses Γ̄ at Z(0) at a right angle. For small t the branches of W^u(s_1(t)) and W^s(s_2(t)) near Γ̄ cross Σ at points κ_u(t), κ_s(t), C¹ in t by (T4). Write a∧b = Im(āb) and Δ_u(τ) = ξ(τ)∧∂_tZ_u(τ,t)|_{t=0}, where Z_u(·,t) is the trajectory on W^u(s_1(t)) through κ_u(t) at τ = 0. Since div X_f = 2, Δ_u′ = 2Δ_u + ξ∧Y(Z). The unstable eigenvalue λ_1 of X_f at s_1 is > 2 (the eigenvalues have sum 2 and opposite signs), so ξ = O(e^{λ_1τ}) and e^{−2τ}Δ_u(τ) → 0 as τ → −∞. So Δ_u(0) = ∫_{−∞}^0e^{−2τ}ξ∧Y dτ; in the same way Δ_s(0) = −∫_0^∞e^{−2τ}ξ∧Y dτ. Hence
 ±|ξ(0)|·(d/dt)(κ_u−κ_s)|_{t=0} = M_f(h) := ∫_{−∞}^∞e^{−2τ}ξ∧Y(Z(τ))dτ (κ measured by arclength on Σ).

*M_f(h) ≠ 0 for some polynomial h with coefficients in ℚ+iℚ.* The integral is a continuous linear functional of (h/f)′ in the supremum norm on Γ̄, because ∫e^{−2τ}|ξ|dτ < ∞, and it does not vanish on C(Γ̄). Γ̄ is an arc without zeros of f, so its complement is connected, and by Mergelyan's theorem polynomials P are dense in C(Γ̄). Let P be a polynomial on which the functional does not vanish, and φ a primitive of P. The Taylor polynomials h of the entire function φf satisfy (h/f)′ → φ′ = P uniformly on Γ̄. Finally approximate the coefficients of h by numbers in ℚ+iℚ.

*Null set.* For h in this countable set let 𝒞_h be the set of f with (A1) that have a connection with M_f(h) ≠ 0. Fix f and let S = {t ∈ ℝ : f+th ∈ 𝒞_h}. Each t_* ∈ S has a neighbourhood I with rational end points on which κ_u−κ_s is defined and strictly monotone, for a segment Σ with rational end points, saddles s_1(t), s_2(t) that are the only critical points in two discs with rational data, and a choice of branches. For given data at most one t ∈ I is a zero of κ_u−κ_s. The data are countable, so S is countable and has Lebesgue measure 0. (𝒞_h is a Borel set: for given data it is described by open conditions and one equation.) By Fubini P(f+th ∈ 𝒞_h) = 0 for almost every t. The law of f+th is equivalent to the law of f (finitely many Gaussian coefficients are shifted by constants), so P(f ∈ 𝒞_h) = 0. Sum over h. ∎
