Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): the upper tail of the number of nodal components at the speed of the volume

Statements: `blind_statements_A.md`, md5 `1d9688302affafd93623a846baf9f532`. Up to the time noted below only this file was read. Not opened: every other file of this folder, the folders and papers `natural-upper-tail-*` and `nodal-upper-tail-*`, the sheet N095, git history. The level-2 hints had not been opened when this version was saved.

**Status: first version, work in progress (05:42 PT).**

| Claim | Verdict | Remark |
|---|---|---|
| A (core estimate on ℝ^m) | open | reduced to Lemma X in Section 3 |
| B (core estimate for the ensembles) | open | same reduction |
| C, lower bound | VALID, complete proof | Section 2 |
| C, upper bound | open | follows from the one-cube version of Lemma X |
| D | follows from A, B by (R1), (R2) | — |
| E (i) | open | Lemma X for strip fields |
| E (ii) | VALID given E(i) for F and its restrictions to coordinate planes | Section 4, complete reduction |
| F | open | Lemma X for band-limited fields; (ii) from (i) by (R1) |

## 1. Tools

Notation: u = F − ℓ; for a cube Q = a + [0,1]^m, Q_r is the set of all z ∈ ℂ^m with dist(Re z, Q) ≤ r and |Im z| ≤ r (componentwise), and T_Q = sup_{Q_1}|u|. c, C are positive constants depending only on m, ℓ and the constants of the field.

**Lemma 1 (polynomial approximation).** Let v be holomorphic on Q_1 with |v| ≤ T there. For every D ≥ 1 there is a polynomial P of degree ≤ mD with |v − P| ≤ C T ϱ₀^{−D} on Q, where ϱ₀ > 1 depends only on m.
*Proof.* Expand v in the tensor Chebyshev polynomials of the cube. The coordinate functions of v extend to the polyellipse with semi-axes determined by the strip |Im z| ≤ 1 around [0,1]; so the coefficients are at most 2^mTϱ₀^{−(k₁+…+k_m)}, and truncation to k_i ≤ D gives the claim. ∎

**Lemma 2 (deep components, Bézout).** Let Q be a closed cube of dimension k ≤ m, v ∈ C(Q), P a polynomial of degree ≤ N with |v − P| ≤ δ on Q. Let V₁, …, V_n be different components of Q ∖ {v = 0} such that sup_{V_i}|v| > 2δ and V̄_i ∩ ∂Q ⊂ {v = 0}. Then n ≤ (N+1)^k.
*Proof.* Choose y_i ∈ V_i with |v(y_i)| > 2δ. Then |P(y_i)| > δ. A path in Q from y_i to a point outside V_i meets ∂V_i ⊂ {v = 0}, where |P| ≤ δ. So the y_i are in different components of the compact set {x ∈ Q: |P(x)| ≥ δ′}, for some δ′ ∈ (δ, min_i|P(y_i)|), and the same holds for P̃ = P + sL with a generic linear form L and small s (with δ′ slightly changed). On each of these components K_i the function |P̃| has a constant sign of P̃ and attains its maximum at a point z_i that is a local maximum of |P̃| on Q; so z_i is a critical point of P̃ restricted to the open face of Q that contains it. For generic L all critical points of P̃ on all faces are non-degenerate (Sard's theorem for the gradient map), and by Bézout's theorem there are at most (N−1)^j of them on a face of dimension j. There are binom(k,j)2^{k−j} such faces; so n ≤ Σ_j binom(k,j)2^{k−j}(N−1)^j = (N+1)^k. ∎

**Lemma 3 (peaks).** For every ε > 0, the number of peaks p of F in Q with |u(p)| > 2ε is at most C(1 + log^+(T_Q/ε))^m. Consequently, if the peaks in Q are p_1, …, p_n with |u(p_1)| ≥ … ≥ |u(p_n)|, then |u(p_i)| ≤ C T_Q exp(−c i^{1/m}).
*Proof.* Peaks p in Q belong to different components Ω_Γ of ℝ^m ∖ {F = ℓ}; the component of Q ∖ {u = 0} that contains p may touch ∂Q, but it is contained in Ω_Γ, and different p belong to different such components V. So a path in Q from p to a point outside V meets {u = 0}, and Lemma 2 applies with P from Lemma 1, degree ≤ mD with Cϱ₀^{−D}T_Q ≤ ε. ∎
(Note that the proof uses only paths inside Q, so V̄ ∩ ∂Q ⊂ {u = 0} is not needed for peaks.)

[Check of the last remark: in Lemma 2 the separation of the y_i in {|P| ≥ δ′} ∩ Q uses only that a path in Q from y_i to y_j meets {v = 0}. For peaks this holds because p_i, p_j lie in different components of ℝ^m ∖ {F = ℓ}. ✓]

**Lemma 4 (local norms).** (a) Σ_{a∈ℤ^m} sup_{(a+[0,1]^m)_1}|h|² ≤ C‖h‖²_H for h in the Cameron–Martin space H of F. (b) For every finite 𝒞 ⊂ ℤ^m and K ≥ K₀, P{Σ_{a∈𝒞} T_a² ≥ K|𝒞|} ≤ e^{−cK|𝒞|}, where T_a = T_{a+[0,1]^m}.
*Proof.* (a) h = ∫e^{iξ·x}φ(ξ)ϱ(ξ)dξ with ‖h‖²_H = ∫|φ|²ϱ. For |y| ≤ 2, h(x+iy) is the inverse Fourier transform of φϱe^{−ξ·y}, and ϱ(ξ)e^{2|ξ|·2} ≤ C, so ‖h(·+iy)‖²_{L²(ℝ^m)} ≤ C∫|φ|²ϱ = C‖h‖²_H. By the mean value property of |h|² on polydiscs, sup_{Q_1}|h|² ≤ C∫_{Q_2}|h|². Sum over the cubes and integrate over y. (b) By (a) the map F ↦ (Σ_{a∈𝒞}T_a²)^{1/2} is Lipschitz with respect to the Cameron–Martin norm with a constant C. By the isoperimetric inequality it exceeds its median by s with probability at most e^{−s²/(2C²)}, and the median is at most (2 E Σ T_a²)^{1/2} ≤ C|𝒞|^{1/2}, since E T_a² ≤ C (Fernique). ∎

## 2. Claim C, lower bound (complete)

**Proposition L.** Let F be the field of Section 1 or a field as in Claim E, ℓ ∈ ℝ, U ≠ ∅ open. There is C such that ℙ{N(F−ℓ;U) ≥ κ} ≥ exp(−Cκ^{1+1/m}log κ) for all integers κ ≥ 2. (For the fields of Claim E the proof even gives exp(−Cκ^{1+1/m}).)

By stationarity U ⊃ Q₀ := r₁[−1,1]^m for some r₁ ∈ (0,1]. For a function g, b_α(g) = ∂^αg(0)/α!; b_α = b_α(F).

**Step 1: a robust pattern.** Let p: [−1,1] → [−1,1] be continuous and n ≥ 3 an integer such that {t : |p(t)| > ½} is a union of disjoint intervals I_0, …, I_n, where I_1, …, I_{n−1} are open, are contained in (−1,1), have |p| = ½ at their ends and contain a point t_i with p(t_i) = (−1)^i. We use p = T_n (Chebyshev polynomial; t_i = cos(πi/n)) and p(t) = cos(πnt/2) with n even (t_i = (2i−n)/n). Let q(x) = Π_{i=1}^m p(x_i/r₁) − 3/4. For j ∈ {1,…,n−1}^m let I_j = r₁ΠI_{j_i} and x_j = r₁(t_{j_i})_i. The product Πp(x_i/r₁) is (−1)^{Σj_i} at x_j and at most ½ in modulus on ∂I_j. So for h ∈ C¹(Q₀) with |h| ≤ 1/8 we have q + h ≤ −1/8 on ∂I_j and, if Σj_i is even, q + h ≥ 1/8 at x_j. If 0 is a regular value of q + h, then the component V_j of {q+h > 0} ∩ I_j that contains x_j is a bounded domain, ∂V_j ⊂ {q+h = 0} ∩ int I_j is smooth, and its outer part is a component of {q+h=0} in int I_j. Different j give different components, and at least ½((n−1)^m − 1) of the j have an even sum. Hence
(1) N(q+h; int Q₀) ≥ ½((n−1)^m − 1) whenever h ∈ C¹(Q₀), |h| ≤ 1/8, 0 a regular value of q+h.
For given κ choose n with ½((n−1)^m−1) ≥ κ and put D = mn, so D ≤ Cκ^{1/m}. For p = T_n, q is a polynomial of degree D with coefficients |q̂_α| ≤ (C/r₁)^D. For the cosine, q is entire and |q(x)| ≤ (C/r₁)^D if |Im x| ≤ b/2 (b from Claim E).

**Step 2: the event.** Fix D₁ > D, ε ∈ (0,1) and numbers η_α > 0 with Σ_{|α|≤D₁}η_αr₁^{|α|} ≤ ε/32 and Σ_{|α|>D₁}|q̂_α|r₁^{|α|} ≤ 1/32 (q̂_α are the Taylor coefficients of q at 0; for the Chebyshev pattern the second sum is 0 if D₁ ≥ D), and let 𝓔 be the event
(2) |b_α − ℓ1_{α=0} − εq̂_α| ≤ η_α (|α| ≤ D₁), (3) Σ_{|α|>D₁}|b_α|r₁^{|α|} ≤ ε/16.
On 𝓔, |F − ℓ − εq| ≤ ε/8 on Q₀. Almost surely ℓ is a regular value of F, i.e. 0 is a regular value of ε^{−1}(F−ℓ) = q + h, so by (1) N(F−ℓ;U) ≥ κ. It remains to bound ℙ(𝓔) from below by exp(−CD^{m+1}log D) (resp. exp(−CD^{m+1})) for D ≥ D₀; since D ≤ Cκ^{1/m}, this proves the claim for κ ≥ κ₀, and for κ < κ₀ we use ℙ{N ≥ κ} ≥ ℙ{N ≥ κ₀} > 0 and enlarge C.

**Step 3: general bound for the density.** Let b = (b_α)_{|α|≤D₁}, Σ = Cov b, n = #{|α|≤D₁} ≤ (D₁+1)^m, V_α = Var b_α. By Hadamard's inequality det Σ ≤ ΠV_α. So the density of b at b is at least Π(2πV_α)^{−1/2}exp(−b^TΣ^{−1}b/2). If W is a non-negative quadratic form with b^TΣ^{−1}b ≤ W(b), and W(b*) ≤ A, W(δ) ≤ A for b* = (ℓ1_0 + εq̂_α)_α and all |δ_α| ≤ η_α, then W(b*+δ) ≤ 4A, and
(4) ℙ{(2)} ≥ e^{−2A}Π_{|α|≤D₁}min(1, 2η_α/(2πV_α)^{1/2}).
Moreover, given b, the variables b_γ (|γ| > D₁) have conditional means at most (V_γ)^{1/2}(b^TΣ^{−1}b)^{1/2} and conditional variances at most V_γ; so by Markov's inequality
(5) ℙ{(3) | b} ≥ ½ for all b satisfying (2), if (1+2A^{1/2})Σ_{|γ|>D₁}V_γ^{1/2}r₁^{|γ|} ≤ ε/32.

**Step 4: the field of Section 1.** Write α₀ for the constant α of the hypothesis. V_α = ∫ϱ|ξ^α|²dξ/(α!)² ≤ C^{|α|}/α!. For the field F_* with spectral density e^{−α₀|ξ|²}, Σ ≥ c_ϱΣ_*. With s = (2α₀)^{1/2} and K₀ = (π/α₀)^{m/2}, F_*(x) has the law of K₀^{1/2}G(x/s), G(y) = e^{−|y|²/2}Σ_βζ_βy^β/(β!)^{1/2}, ζ_β independent standard Gaussian (its covariance is e^{−|y−y′|²/2}). Multiplication by e^{−|y|²/2} is lower triangular on coefficients, with inverse multiplication by e^{|y|²/2}; so for a polynomial b(x) = Σ_{|α|≤D₁}b_αx^α
(6) b^TΣ_*^{−1}b = K₀^{−1}Σ_{|β|≤D₁}β!·|[e^{|y|²/2}b(sy)]_β|², and we take W(b) = (c_ϱK₀)^{−1}Σ_{|β|≤D₁}β!|[e^{|y|²/2}b(sy)]_β|².
Let D₁ = 3D, ε = (D!)^{−1/2}e^{−C₂D}, η_α = e^{−C₃D}min(ε, (α!)^{−1/2}). For a monomial x^α, [e^{|y|²/2}(sy)^α]_β is s^{|α|}/(γ!2^{|γ|}) if β = α+2γ, and 0 otherwise, and
β!/(γ!²4^{|γ|}) = (β!/(α!(2γ)!))·((2γ)!/(γ!²4^{|γ|}))·α! ≤ 2^{|β|}α!.
Hence: for the constant ℓ, Σ_ββ!|[·]_β|² ≤ ℓ²(D₁+1)^m; for εq, by Cauchy–Schwarz over α and since α! ≤ D! for |α| ≤ D, at most ε²D!·C^{D₁} = e^{−2C₂D}C^{3D} ≤ 1 for C₂ large (depending on r₁ and s); for |δ_α| ≤ e^{−C₃D}(α!)^{−1/2}, at most e^{−2C₃D}C^{D₁} ≤ 1 for C₃ large. So (4) holds with A = C D^m. The factors in (4) are at least c e^{−C₃D}C^{−|α|}min(1, ε(α!)^{1/2}) ≥ exp(−C D log D) (as ε(α!)^{1/2} ≥ ε), and there are at most (D₁+1)^m of them. So ℙ{(2)} ≥ exp(−CD^{m+1}log D). For (5): Σ_{|γ|=N}(C^N/γ!)^{1/2} ≤ (N+1)^{m−1}(C/N)^{N/2}, so the sum in (5) is at most C(C/D₁)^{D₁/2} = e^{−(3D/2)log(3D/C)}, which is smaller than εD^{−m−1} for D ≥ D₀. This proves the claim for the field of Section 1.

**Step 5: the fields of Claim E.** Take the cosine pattern. By a shift of the contour |q̂(ξ)| ≤ Ce^{−τ′|ξ|} for the kernel q of F and τ′ < τ; so the spectral density ϱ of F satisfies ϱ ≤ Ce^{−2τ′|ξ|}, and V_α ≤ C(2|α|)!/((α!)²(2τ′)^{2|α|}) ≤ C₅^{|α|}. For P_c(ξ) = Σc_α(iξ)^α/α!, the Cauchy–Schwarz inequality and the hypothesis on |q̂|^{−2} give (∫|P_c|e^{−b|ξ|/2}dξ)² ≤ C Var(Σc_αb_α). If Φ(x) = ∫e^{iξ·x}ψ(ξ)dξ is analytic near 0 with b_α(Φ) = b_α for |α| ≤ D₁, then Σc_αb_α = ∫P_cψdξ, so b^TΣ^{−1}b ≤ C sup_ξ|ψ(ξ)|²e^{b|ξ|}, and if Φ is holomorphic in |Im x| < b, shifting the contour bounds this by
(7) W(Φ) := C sup_{|y|≤b/2}(∫_{ℝ^m}|Φ(x+iy)|dx)².
Let g(x) = e^{−|x|²/2}, χ = 1−(1−g)^{D₁+1}, χ_s(x) = 1−(1−g(x/s))^{D₁+1} with s = D₁^{1/2}. Both are 1+O(|x|^{2D₁+2}) at 0. On |Im x| ≤ b/2, |χ| ≤ C^{D₁}e^{−|Re x|²/2}; and |1−g(x/s)| ≤ 1+C/D₁, so |χ_s| ≤ C, and |χ_s(x)| ≤ C D₁e^{−|Re x|²/(2D₁)}, so ∫|χ_s(x+iy)|dx ≤ C(D₁log D₁)^{m/2}.
For the target take Φ = (ℓ + εq)χ_s. Then W(Φ) ≤ C(D₁log D₁)^m(ℓ² + ε²(C/r₁)^{2D}). For a deviation δ(x) = Σ_{|α|≤D₁}δ_αx^α take Φ = δχ: W ≤ C^{D₁}(Σ|δ_α|(|α|!)^{1/2})². So with η_α = c(D₁!)^{−1/2}C^{−D₁}ε we have W(δ) ≤ 1.
Parameters: first r₁ < min(b/8, 1/(8C₅)); then C₂ = C₂(r₁) with ε = e^{−C₂D} and ε(C/r₁)^D ≤ 1; then K = K(r₁, C₂) with D₁ = KD such that (C₅^{1/2}r₁)^{D₁}D₁^{2m} ≤ ε/C and (C/r₁)^D(2r₁/b)^{D₁}D₁^m ≤ 1/32 (Cauchy's estimate for q̂_α on |Im x| ≤ b/2). Then the conditions of Step 2 on η_α and q̂_α hold, (4) holds with A = C(D log D)^m ≤ CD^{m+1}log D, the factors in (4) are at least c e^{−CD log D}, and (5) holds for D ≥ D₀, because Σ_{|γ|>D₁}V_γ^{1/2}r₁^{|γ|} ≤ C D₁^m(C₅^{1/2}r₁)^{D₁} ≤ ε/(C D₁^m). So ℙ(𝓔) ≥ exp(−CD^{m+1}log D). ∎

## 3. The core estimate: what is proved, what is missing

By Lemma 3, for every cube Q_a and every k: if κ_a ≥ k, then T_a ≥ e^{ck^{1/m}}, or at least k/2 of the peaks in Q_a have depth |F(p)−ℓ| ≤ e^{−ck^{1/m}}. The first alternative is controlled by Lemma 4(b): Σ_a(log^+T_a)^m1{T_a ≥ e^{cM^{1/m}}} ≤ η|𝒞| outside an event of probability e^{−c|𝒞|}, for M large. So Claim A (and Claim C, upper bound, with |𝒞| = 1) follows from

**Lemma X (missing).** There are D₀, k₀, p, c, C such that for every D₀-separated finite S ⊂ ℤ^m and all k_a ≥ k₀ (a ∈ S), the outer probability that for all a ∈ S the cube Q_a contains at least k_a peaks of F with depth ≤ exp(−ck_a^{1/m}) is at most Π_{a∈S}C exp(−c k_a^{1+1/m}/(log k_a)^p).
(Then 𝔼*Π_a exp(λκ_a1{κ_a ≥ M, T_a ≤ e^{cM^{1/m}}}) ≤ (1+δ_M)^{|S|} with δ_M → 0, and Chebyshev's inequality gives Claim A, after a division of 𝒞 into D₀-separated families.)

### 3.1 Route found for the core estimate before the hints (22 December 2026, 05:50 PT)

*Decomposition.* F = G + H, G Bargmann–Fock-type (spectral density c_ϱe^{−α₀|ξ|²}), H independent, spectral density in [0, C_ϱe^{−β|ξ|²}].
*Stages and blocks.* N_i = 2^iN₀, blocks of side L_i ≈ N_i^{1/2} with centres b. On a block B of stage i, F is approximated by its Taylor polynomial P_i^B of degree K_i = C₀N_i at b with an error ε_i = e^{−cN_i}·(local norm) (on |x−b| ≤ CN_i^{1/2} the monomials of degree ≥ C₀N_i are ≤ e^{−2N_i}). For a unit cube Q_a: N(F;Q_a) ≤ N(P_0;Q_a) + Σ_iX_i^a, where X_i^a is the increase of the number of components in Q_a on the straight path from P_{i−1}^{B'} to P_i^B (Q_a ⊂ B' ⊂ B); X_i^a is at most the number of critical points of the path at the level ℓ ("events"), and by Bézout Σ_{Q_a⊂B}X_i^a ≤ N(P_i^B;B) ≤ CK_i^m. (Only the count per block, not per unit cube, is ≤ CN_i^m; this is what makes the argument work for m ≥ 3.)
*Noise.* On B, the independent part g_B of G (coefficients of degree ≤ c₀N_i at b) is, up to e^{−cN_i}, equal to G on B; it is present in the path functions for all values of the path parameter, has size O(1) and dimension ~N_i^m. Blocks at mutual distance ≥ C·N_i^{1/2} have nearly independent noise; so a bounded number of classes of blocks suffices at every stage.
*Aim (Lemma X_i).* Conditionally on everything except g_B, 𝔼exp(λ_iΣ_{Q_a⊂B}X_i^a) ≤ 1 + s_i with λ_i ≥ cN_i/(log N_i)^m and Σ_is_i small. Then ℙ{Σ_{a∈𝒞}X_i^a ≥ η_i|𝒞|} ≤ e^{−(λ_iη_i−s_i)|𝒞|} with η_i = η/(Ci²), and the sum over i is ≤ Ce^{−c|𝒞|}. This gives Claim A.
*Reason for Lemma X_i.* An event at (s,x) is a point where the path function is critical at the level ℓ; the path direction is ≤ ε_{i−1} = e^{−cN_{i−1}}, so each event costs a factor ~e^{−cN_i}, and at most CN_i^m of them are possible in B, which is the dimension of the noise: P(#events in B ≥ j) ≤ (poly(N_i)e^{−cN_i})^{min(j,c₁N_i^m)}. *Missing:* the joint density of the 1-jets of g_B at clustered points degenerates; one has to show that a cluster of q near-critical points at the level ℓ within a small ball costs ≥ e^{−cqN_i}, e.g. through the order k at which the Taylor expansion at a critical point is first non-small (then at most (Ck)^m events near it, and ~k^m conditions on the noise).

*What is clear.* (a) Single near-critical points are harmless: the joint density of the 1-jets of F at separated points is bounded (from the lower bound for ϱ). (b) The difficulty is many shallow peaks in one cube. They need not lie near different non-degenerate critical points of a polynomial approximation: for F − ℓ = x₁² − δ + ε cos(Nx₂), δ,ε ≤ e^{−cN}, there are ~N components along the line x₁ = 0, although F−ℓ is close to the quadratic x₁². Such a "valley" costs about exp(−cN²) (in the plane), more than exp(−cN^{3/2}), so Lemma X is plausible; but its cost is spread over the whole line and is not visible in finitely many jets.

## 4. Claim E, implication (i) ⇒ (ii) (complete, given (i) for F and for its restrictions)

**Conventions.** F as in Claim E; the *strata* are the open unit cubes a+(0,1)^m, a ∈ ℤ^m, and the relatively open faces of all dimensions 0 ≤ k ≤ m−1 of these cubes. For a stratum σ, F_σ is the restriction of F to σ̄. For a cube Q_a = a+[0,1]^m let κ_a be the number of peaks of F in a+[0,1)^m and φ_a the sum over all proper faces σ of Q_a of the number of components of {F_σ = ℓ} in σ̄ (for vertices: 0 almost surely). Put κ̃_a = κ_a + φ_a.

**(E1) Components through a cube.** If Γ is a component of {F=ℓ} that meets Q_a, then either Γ ⊂ int Q_a, and then its peak is in int Q_a, or Γ meets ∂Q_a, and then Γ ∩ σ̄ contains a component of {F_σ=ℓ} for some proper face σ. Hence at most κ̃_a components of {F=ℓ} meet Q_a. The same argument, applied in σ̄, shows: the number of components of {F_σ=ℓ} in σ̄ is at most the number of peaks of F|_{Π_σ} in σ plus the corresponding numbers for the faces of σ (Π_σ = the plane of σ); for dim σ = 1 it is the number of zeros of F−ℓ on σ̄.

**(E2) Input.** We assume Claim A for F and for the restrictions of F to the coordinate planes of dimensions 2, …, m−1 through points of ℤ^m, and Lemma Z below for the coordinate lines. (The restriction of F to such a plane is F restricted to that plane; all its local norms and all jets in the directions of the plane are among those of F. So if the proof of Claim A uses only Lemma 4 and lower bounds for the covariance of jets of F at separated points, it applies to the restrictions.) By (E1), for every η > 0 there are M, c, C with
(8) ℙ*{Σ_{a∈𝒞}κ̃_a1{κ̃_a ≥ M} ≥ η|𝒞|} ≤ Ce^{−c|𝒞|} for every finite 𝒞 ⊂ ℤ^m.

**Lemma Z.** For a unit segment σ with midpoint x_σ let Z_σ be the number of zeros of F−ℓ on σ̄. For every η > 0 there are M, c, C such that ℙ{Σ_{σ∈𝒮}Z_σ1{Z_σ ≥ M} ≥ η|𝒮|} ≤ Ce^{−c|𝒮|} for every finite set 𝒮 of unit segments with integral end points.
*Proof.* Let τ₁ < τ. Divide each σ into N₀ = N₀(τ₁) equal parts of length ≤ τ₁/2 with midpoints x_σ^k, and let T_σ be the supremum of |F−ℓ| over the complex τ₁-neighbourhood of σ. By Jensen's formula on the discs of radius τ₁ about x_σ^k in the complexified line, Z_σ ≤ CΣ_k(1 + log^+T_σ + log^+|v_σ^k|^{−1}), v_σ^k = F(x_σ^k)−ℓ. So for M ≥ M₀
Z_σ1{Z_σ≥M} ≤ C log^+T_σ1{T_σ ≥ e^{cM}} + CΣ_k log^+|v_σ^k|^{−1}1{|v_σ^k| ≤ e^{−cM}}.
*First term.* Lemma 4 holds for segments and for the fields of Claim E: for h = q*g and |Im y| ≤ τ₁, |h(x+iy)| ≤ ∫A(1+|x−z|)^{−γ}|g(z)|dz with γ > m, so Σ_σ sup|h|² ≤ C‖g‖². Hence Σ_σT_σ² ≤ K|𝒮| outside an event of probability e^{−cK|𝒮|}, and then Σ_σ log^+T_σ1{T_σ≥A} ≤ K|𝒮|(log A)/A².
*Second term.* Fix k. It suffices to consider sub-families S of 𝒮 whose points x_σ^k have mutual distances ≥ D₀: 𝒮 is a union of C D₀^m of them, and if the sum over 𝒮 is ≥ η′|𝒮|, then the sum over one of them is ≥ η′|𝒮|/(CD₀^m); since |S| ≤ |𝒮|, this is what is estimated below. For D₀ large, Cov(v_σ^k)_{σ∈S} ≥ c I: let g₀ ∈ C_c^∞ with (q*g₀)(0) = 1, κ₀ = q*g₀, |κ₀(x)| ≤ C(1+|x|)^{−γ}. For c ∈ ℝ^S let d = K^{−1}c, K_{ij} = κ₀(x_i−x_j); as ‖K−I‖ ≤ ½ for D₀ large, |d| ≤ 2|c|. The function h = Σd_jκ₀(·−x_j) satisfies h(x_i) = c_i and ‖h‖_H ≤ |d|‖g₀‖_{L²} ≤ C|c|, so |c|² = Σc_ih(x_i) ≤ (Var Σc_iF(x_i))^{1/2}·C|c|. Hence every sub-vector (v_σ^k)_{σ∈S′} has a density at most C^{|S′|}, and for δ ≤ 1
𝔼Π_{σ∈S}exp(½log^+|v_σ^k|^{−1}1{|v_σ^k|≤δ}) ≤ Σ_{S′⊂S}C^{|S′|}(∫_{|v|≤δ}|v|^{−1/2}dv)^{|S′|} = (1+Cδ^{1/2})^{|S|}.
By Chebyshev's inequality ℙ{Σ_{σ∈S}log^+|v_σ^k|^{−1}1{|v_σ^k|≤δ} ≥ s|𝒮|} ≤ exp(−s|𝒮|/2 + Cδ^{1/2}|𝒮|). With s = η/(CD₀^mN₀) and then δ = e^{−cM} small, this is ≤ e^{−c|𝒮|}. ∎

**(E3) The mean.** Let S be as in Claim D(i), Λ_R the interior of the union of the cubes Q_a ⊂ RS, ∂𝒜 the set of a ∈ ℤ^m with Q_a ∩ RS ≠ ∅ and Q_a ⊄ RS, together with their neighbours; |∂𝒜| ≤ CR^{m−1}. For t ∈ ℕ divide ℝ^m into the cubes K of side t with corners in tℤ^m. A component of {F=ℓ} in RS is contained in the interior of one K or meets a unit face of a grid cube contained in some ∂K; the mean number of components of {F_σ=ℓ} in σ̄ is finite for every unit face σ of dimension 1, …, m−1 (R4 and Rice's formula), so 𝔼N(F−ℓ;RS) ≤ (vol(RS)/t^m + C(R/t)^{m−1})ν(ℓ)t^m + C R^m/t. Dividing by vol(RS), letting R → ∞ and then t → ∞ we get limsup 𝔼N(F−ℓ;RS)/vol(RS) ≤ ν(ℓ). So for R ≥ R₀, by Markov's inequality,
(9) ℙ{N(F−ℓ;RS) ≤ (ν(ℓ)+ε/4)vol(RS)} ≥ 2p₀, p₀ = p₀(ε) > 0.

**(E4) Robust events.** For τ > 0 let D_a(τ;F) be the event that for some stratum σ there is x ∈ σ̄ ∩ (a+[−1,2]^m) with |F_σ(x)−ℓ| ≤ τ and |∇_σF(x)| ≤ τ (for vertices only |F(x)−ℓ| ≤ τ). As τ ↓ 0 these events decrease to the event that some F_σ has a critical point at the level ℓ in a+[−1,2]^m, which has probability 0 by (R4). By stationarity under ℤ^m, ℙ(D_a(τ)) = p(τ) → 0. Let 𝒜_R^+ be the set of a with (a+[−1,2]^m) ∩ RS ≠ ∅ and let A be the event that (9)'s event holds, #{a ∈ 𝒜_R^+ : D_a(τ;F)} ≤ θR^m, and ℓ is a regular value of all F_σ. For given θ choose τ with Cp(τ)/θ ≤ p₀; then ℙ(A) ≥ p₀.

**(E5) Isoperimetry.** Let r = c₀R^{m/2}. By the Gaussian isoperimetric inequality ℙ{F ∈ A + rK_H} ≥ 1 − e^{−r²/8} for R ≥ R₀ (K_H the unit ball of the Cameron–Martin space). Let F = F₀ + h with F₀ ∈ A, ‖h‖_H ≤ r. By (R4), Σ_u sup_{u+[0,1]^m}(|h|+|∇h|)² ≤ Cc₀²R^m. Let 𝓑 be the set of a with D_a(τ;F₀) or sup_{a+[−1,2]^m}(|h|+|∇h|) > τ/10. For c₀ = c₀(θ,τ) small, |𝓑 ∩ 𝒜_R^+| ≤ 2θR^m. Let B = ∪_{a∈𝓑}Q_a, χ ∈ C¹ with χ = 0 on B, χ = 1 outside the ½-neighbourhood B′ of B (maximum norm), 0 ≤ χ ≤ 1, |∇χ| ≤ 4, and F₁ = F₀ + χh.
*(a) N(F₁−ℓ;Λ_R) = N(F₀−ℓ;Λ_R).* For F_s = F₀ + sχh, s ∈ [0,1], suppose F_s(x) = ℓ and ∇_σF_s(x) = 0 for a stratum σ and x ∈ σ. If x ∈ B, then F_s = F₀ near x, so F₀ has a critical point at the level ℓ on σ, contradicting F₀ ∈ A. If x ∉ B, x lies in a cube Q_a with a ∉ 𝓑, and |sχh(x)| ≤ τ/10, |∇_σ(sχh)(x)| ≤ τ/10 + 4τ/10 ≤ τ/2, so D_a(τ;F₀) holds, a contradiction. So for all s, {F_s=ℓ} is transversal to all strata of Λ̄_R, and by Thom's first isotopy lemma the number of components contained in Λ_R does not depend on s.
*(b) N(F−ℓ;Λ_R) ≤ N(F₁−ℓ;Λ_R) + Σ_{a∈𝓑′}κ̃_a(F)*, where 𝓑′ is the set of a with Q_a ∩ B′ ≠ ∅, |𝓑′| ≤ 3^m|𝓑|. Indeed F₁ = F outside B′; so a component of {F=ℓ} in Λ_R that does not meet the closure of B′ is a component of {F₁=ℓ}, and those that meet it are counted by (E1).
*(c)* A component of {F=ℓ} in RS that is not in Λ_R meets a cube Q_a with a ∈ ∂𝒜.
Altogether N(F−ℓ;RS) ≤ (ν(ℓ)+ε/4)vol(RS) + Σ_{a∈(𝓑′∪∂𝒜)∩𝒜_R^{++}}κ̃_a(F), where 𝒜_R^{++} (cubes near RS) has at most CR^m elements. By (8) with 𝒞 = 𝒜_R^{++}, outside an event of probability Ce^{−cR^m} the last sum is at most M·(3^m·2θR^m + CR^{m−1}) + ηR^m ≤ (ε/4)vol(RS), if first η, then M = M(η), then θ, then τ, c₀ are chosen small and R ≥ R₀. Together with (E5) this gives Claim D(i) for F with probability ≥ 1 − Ce^{−cR^m}. ∎

(The same argument with ν(0), S = (0,1)^m proves Claim F(ii) from F(i), and Claim D(i) from Claim A; these are the recorded reductions (R1).)
