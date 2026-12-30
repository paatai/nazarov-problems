Curated by Paata Ivanisvili

# N082, one F against a well-chosen positive solution φ: constructor A (positive side)

Started: Tuesday 29 December 2026, 16:15 PT.
Status: WORKING (skeleton). Tags: [proved] / [heuristic] / [fails: why].

## 0. Plan
1. Linear theorem for f = e^g without zeros, |Re g| ≤ Λ.
2. Linear theorem with zeros.
3. Choice of φ after F.
4. Nonlinear continuation.

## Log

### Step 1 (16:40). Reformulations [proved, elementary]
(a) *Whole disc, f = e^g, |Re g| ≤ Λ in the whole disc: trivially true.* Let w be the Green potential, Δw = ρ, w = 0 on the circle; |w| ≤ C e^Λ(1−|z|), |∇w| ≤ C e^Λ, |g'| ≤ CΛ/(1−|z|). V = w/f has V_zbar = w_zbar/f and V_z = w_z/f − w g'/f, so strain ≤ C(1+Λ)e^{2Λ}. The content of the problem is therefore only (i) the dependence on Λ and (ii) subdomains / many scales where |f| is not comparable with a constant.
(b) *Metric form.* μ = V_zbar, R = Re V_z: the problem (LIN) is: find bounded real R and complex μ with ΔR = 4 Re μ_zz (linearized flatness) and 4 Re ∂_z(μ f) = ρ (u is harmonic for the new metric).
(c) *In a domain G = ϕ(H), ϕ' = e^b, F = (f∘ϕ)ϕ' = F_0 e^g.* Put V_z = ϕ'Y, V_zbar = ϕ'X (z = coordinate of H). Then Y_zbar = X_z + b'X, Re ∂_z(XF) = ρ-term, |X| ≤ C, |Re Y| ≤ C.

### Step 2 (16:40). The stochastic control model (SC) [heuristic derivation, second order expansion for small Bloch norms]
B = complex Brownian motion (dB dB̄ = 2dt), running from inside G to ∂G. The adversary gives F = F_0 e^g, dg = γ dB, db = β dB. The vector field V is, in the limit of small steps,
a real martingale m (flux mismatch), dm = Re(n̄ dB), and a complex process E (V_x = ϕ'E), with
 |m| ≤ C|F|, |Re E| ≤ C, dE = (2i/F) dm + dℓ − (2i/F) n β dt, dℓ = any holomorphic martingale differential.
So the condition is: there is a martingale m with |m| ≤ C|F| for which A_t = ∫_0^t 2 Im(nβ/F) ds + (any real martingale) stays bounded.
Check: for b = −iMg one gets d(m Re(1/F)) = dA/(2M) + martingale, that is, exactly the obstruction of (A1)/(A4).

### Step 3 (17:10). Consequences of the model [heuristic, model (SC)]
- Dual of (SC): dΨ = 2K Im((β/F)dB) + dr; cost E[|F_TΨ_T| + ∫|F||dr| + ∫|dK|]; the adversary wins if cost ≪ |Ψ_0||F_0|. (K = 1/(2M), Ψ = Re(1/F) in (A1).)
- θ = g − b = log f. If |Re θ| ≤ Λ on the whole path then E∫|θ'|²dt ≤ CΛ², and E[F_TΨ_T] = F_0Ψ_0 + O(K)·E∫|γβ|dt shows that the adversary cannot win with K ≪ 1/Λ². So the model agrees with Step 1(a).
- If only plateaus are excluded (Re θ ≥ −Λ), anti-plateaus |f| ≥ e^Λ are harmless: there m/|F| ~ e^{−Λ}, and a loss CΛ in the next layer is compensated.
- WARNING: genericity of φ in the sense of area ("relative area of {|f| ≤ r} is ≤ r²d^{-3}") does NOT exclude the counterexample: the plateaus in (A1) live at scales e^{−M²}, near ∂G, so their area is much smaller than e^{−2M}; but their harmonic measure from inside G is ≈ 1/2. What is needed is genericity in the sense of harmonic measure of the domain G, and G depends on φ.
- Planar picture: f_a = m − a (m = (∇F)/F at small scales, a = ∇log φ). m(B_t) is a planar Brownian motion. In (A1) G_a = {Im ζ_a > 0}, ζ_a = ∫ f_a^{1−1/(1+iM)}dz, and for the Green function: G_{G_a}(z_0,z) ≈ δ(z)|m(z) − a| for all z ∈ G_a. This must hold for all a simultaneously for a universal F.

### Step 4 (17:25). A counting argument AGAINST a universal F of the (A1)-type [heuristic, but close to a proof]
Suppose for (almost) every a in the unit disc there is G_a as in (A1) for f_a = m − a (depth M of the plateaus). Then 𝒢_a(z) ≈ δ(z)|m(z)−a| in G_a (𝒢_a Green function with pole z_0, δ(z) = scale on which m changes; |ϕ_a'| ≈ 1/|f_a|).
Let Γ_k(a) = {|m−a| = 2^{-k}}, covered by discs D_i of radius δ_i. P(Brownian path hits D_i before leaving G_a) ≈ 𝒢_a(z_i) ≈ 2^{-k}δ_i. The path hits Γ_k(a) with probability ≥ c, so Σδ_i ≥ c2^k: the level line {|m−a| = 2^{-k}} has length ≥ c2^k, for every a.
On the other hand, for z ∈ Γ_k(a) and a' with |a−a'| ~ 1 we have 𝒢_{a'}(z) ≈ δ(z), so the expected number of the D_i hit before leaving G_{a'} is ≥ c2^k. But m(B_t) is a planar Brownian motion, and before leaving {e^{-M} < |m−a'| < e^M} it visits the disc D(a,2^{-k}) only O(M²) times (recurrence is only logarithmic). So 2^k ≤ CM² for all k ≤ cM: a contradiction for large M.
Integrated version: ∫_{|a|<1} length{|m−a| = r} da = 2πr∫|m'|dA; needed ≥ c/r, but ∫_{|m|≤2}|m'|dA ≈ ∫_{|m|≤2}|m'|²δ dA ≤ C·(Green function of the image) ≤ CM.
CONCLUSION: a typical a is good with respect to this family of obstructions. This supports (P) with genericity in the sense "E Σ over visits is finite" and not in the sense of area.

### Step 5 (18:05). The model problem is solvable for generic a: explicit strategy [proved in the model (SC); the model itself is heuristic]
(5.1) *Equivalent drifts.* Since |𝔫/F| ≤ C, d(𝔫/F) = mart − n g'/F dt, so Im(n g'/F)dt is a bounded drift; hence modulo (martingale + bounded)
 2 Im(n b'/F) dt ≡ −2 Im(n θ'/F) dt,  θ = log f, g = θ + b.
(5.2) *Strategy.* 𝔫_t = 𝔫_0 |F_t| exp(−½∫_0^t|g'|²) (a positive martingale!). Then q = 𝔫/|F| = exp(−½∫|g'|²) DEcreases: E|F_t| grows like exp(½∫|g'|²), the flux mismatch has more and more room. Here n = q|F| ḡ', so the drift is ≤ 2q|g'||θ'| (or 2q|g'||b'|).
 If |θ'| ≤ C_1|g'| always, total drift ≤ 2C_1∫ e^{−τ/2}dτ = 4C_1: solvable. The only obstruction is a long period with |g'| ≪ |θ'|, i.e. b' ≈ −θ' (exactly the structure of (A1): b = −iMg).
(5.3) *Generic a.* θ_a = log(m−a), θ_a' = m'/(m−a). For given t, b'_t ≈ −θ_a' up to a factor η means that a lies in the disc of radius Cη|m_t−a_t*| around a_t* = m_t + m'_t/b'_t. So
 ∫da |θ_a'|² 1{|g_a'| ≤ η|θ_a'|} ≤ Cη²|m'_t|², and ∫da E∫|θ_a'|²1{|g_a'| ≤ η|θ_a'|}dt ≤ Cη² E∫|m'|²dt = (occupation time of m) < ∞.
 So for a.e. a the total cost ≤ 2/η + η K_a, K_a < ∞ for a.e. a. No structure b can be bad for a set of a of positive measure with large K_a.
(5.4) To do: conditional costs (sup over starting points), passage from the model to exact statements (large steps, zeros of f).
This strongly suggests: the answer to the open version (φ chosen after F) is POSITIVE.

### Step 6 (17:15). Translation to the plane without the domain D [heuristic + small proved remarks]
(6.1) [proved] j = V_zbar f is the "flow of the mismatch": 4Re ∂_z j = ρ. Given ANY flow j with |j| ≤ C|f| and div-condition, V = Cauchy transform of j/f is admissible iff Re B(j/f) is bounded (B = Beurling transform). No orthogonality to harmonic functions is needed. If j = Σ_Q j_Q, supp j_Q ⊂ D(z_Q, Cδ_Q), |j_Q| ≤ q_Q|f|, j_Q/f regular at scale δ_Q, then Re B(j/f)(z) ≤ C Σ_Q q_Q (1+|z−z_Q|/δ_Q)^{-2}. So geometric decay of q along the generations is enough.
(6.2) Decay is possible as soon as the capacity Σ|f_Q|δ_Q grows from generation to generation; (A1) is exactly the case of no growth and coherent phases.
(6.3) Dual form of the strategy (model): for |Ψ||F| use d(|F||Ψ|) ≥ ½|F||Ψ||g'|²dt − K|g'||b'|dt: the first term absorbs the second one where |b'| ≤ C|g'| and |F||Ψ| ≥ CK; the rest costs K∫|g'||θ'|1{|g'|≤η|θ'|}dt, which is finite for a.e. a.
(6.4) Order of business for a rigorous proof: (i) level-1 lemma: move the mismatch from a place where |f| ~ 1 at scale 1 to places where it is relatively small, with a constant C_1(a) whose tail in a is small; (ii) iterate over places and scales (initial relative size of the mismatch at scale δ is δ, so losses (log 1/δ)^C are allowed).

### Step 7 (17:30). Exact version of the model: an explicit V [to be re-checked symbolically]
Setting: ϕ: H → D conformal, ϕ' = e^b, f = e^θ in D (pull-back also denoted f), F = fϕ' = e^g. N real harmonic in H, 𝐍 = N + iÑ holomorphic, 𝒩' = 𝐍. (H upper half plane, y = Im z.)
(7.1) V := (i\bar𝒩 + 2iyÑ)/f + G, G holomorphic. Then V_{\bar z} = (iN − y\bar{𝐍'})/f, so V_{\bar z}f = j with Re ∂_z j = 0, and the flux mismatch through horizontal lines is N. In D: |V_{\barζ}| ≤ (|N| + y|𝐍'|)/|F|.
(7.2) V_z/ϕ' = (1/F)[Ñ + y𝐍' − θ'(i\bar𝒩 + 2iyÑ)] + G'/ϕ' =: 𝒦 + O(y|𝐍'|/|F|) + G'/ϕ'. Modulo bounded functions (−2yθ'N/F, iN/F) one has 𝒦_{z\bar z} ≡ (\bar{𝐍'}/F)[−iθ' + 2y(θ'' − g'θ')].
(7.3) Consequence. If |N| ≤ C|F|, y|θ'| ≤ C and the potential ∫𝒢(z,ζ)|𝐍'||θ'|/|F| dA(ζ) (and the same with yθ'') is ≤ C, then G can be chosen such that the strain of V is ≤ C'. NO smallness of Bloch norms is needed.
(7.4) Good N: stopping times T_k: |g − g(T_{k-1})| = 1; N_{T_{k+1}} = N_{T_k}|F_{T_{k+1}}|/E[|F_{T_{k+1}}| | T_k]; since |F| is subharmonic with E ≥ (1+c)|F|, N ≤ C(1+c)^{-k}|F| after T_k: geometric decay. Cost ≤ CΣ_k (1+c)^{-k}(E∫_{T_k}^{T_{k+1}}|θ'|²)^{1/2}. So the linear problem in D (no zeros of f) is solvable with constant C·sup_z (E_z∫_0^{T_1(z)}|θ'|²dt)^{1/2}. In (A1) this is M, sharp.

### Step 8 (17:35). Checks and obstacles for the global linear problem [notes]
- (7.1),(7.2) re-derived by hand: correct. [proved]
- Exponential tail in a: K_a(z_0) = E∫|θ_a'|²1{|g_a'|≤η|θ_a'|}dt = Σ_r (average over D(a,Cr)) of measures ν^{(r)} with Σ_rν^{(r)} ≤ CM·area (occupation measure of planar BM in |m|<e^M); by duality with the maximal function ∫exp(cK_a/M)da ≤ C. So K_a(z) ≤ C log(1/δ(z)) for all places simultaneously, for a.e. a. [proved in the model]
- V on one domain D must be extended beyond ∂D (thin channels of {|f| ≥ e^M}): V = Cauchy transform of 1_D j/f does this; one needs L²-type (square function) bounds for Re B(1_D j/f) in the small-Bloch regime; and flows from many sources at many scales accumulate. Technical, not an obstruction in the two-sided model (N^+ and N^- can be chosen independently; they determine E = R + iω).
- The nonlinear continuation needs the linear theorem for mismatches j_0 that are only bounded flows (no gain δ at scale δ), because h_t is only bi-Lipschitz.
### New line (17:35): the source allows ANY positive function φ with C^{-1} ≤ φ ≤ C (v1 of the source, p. 31). Then φ := F/(U∘h) is a definition, and only |U∘h| ≈ |F| with equal signs is needed. This is much weaker. Investigate this first.

### Step 9 (17:50). The literal question of the source: φ ANY positive function with C^{-1} ≤ φ ≤ C [ideas, heuristic]
- Then φ := F/(U∘h); needed: U harmonic, h bi-Lipschitz, U∘h ≈ F (equal signs, comparable size). The motivation in the source (area of {F>0}) needs only this.
- Linearized: Δ(ψH + V·∇H) = ρ with ψ bounded (arbitrary) and V of bounded strain. Dual: ∫|ρΨ| ≤ C[∫|H||ΔΨ| + ∫|ΔΘ| + ∫|fΨ_z − Θ_zz|]. The (A1) obstruction disappears: plateaus with u ≠ 0 are free for V, but cost |H||∂_nΨ| in the dual. So only the nodal set matters.
- One-step scheme: find w with Δw = ΔF = −qF and |w| ≤ C‖q‖S, S(z) = sup of |F| over D(z,δ(z)), δ(z) = local scale; then U := F − w is harmonic and |U − F| ≤ C‖q‖S: no nonlinear continuation is needed; h = id + O(‖q‖δ) near regular nodal points.
- On a nodal domain Ω: the solution w_Ω with zero boundary values satisfies |w_Ω| ≤ C‖q‖ Area(Ω)|F| (lifetime of conditioned Brownian motion, Cranston–McConnell). The jump of ∂_n w on the nodal set remains.
- Difficulty: critical zeros of F (U must have critical zeros at h(z_j)): these must be moved by V, not only locally.

### Step 10 (18:20). Path method: the nonlinear step is free [proved, simple]
(10.1) *Any positive φ (literal question).* Let F_1 = F, ΔF_1 + qF_1 = 0. Suppose that for every t ∈ [0,1] and every solution F_t of ΔF_t + tqF_t = 0 there are ψ_t, V_t with |ψ_t| ≤ A, strain(V_t) ≤ A and (Δ + tq)(ψ_tF_t + V_t·∇F_t) = −qF_t. Solve backwards the transport equation dF_t/dt = ψ_tF_t + V_t·∇F_t, F_1 = F. Then F_t solves ΔF_t + tqF_t = 0 for all t, and F = Ψ·(F_0∘g), F_0 =: U harmonic, e^{-A} ≤ Ψ ≤ e^A, g = flow of V_t, e^{A}-bi-Lipschitz (strain ≤ A in the flow gives d|z_1−z_2|/dt ≤ A|z_1−z_2|). So the literal question follows from a LINEAR statement for solutions F_t of a smooth equation, with the smooth right-hand side −qF_t. [Regularity in t: approximate by piecewise constant steps + compactness.]
(10.2) *φ a solution.* Same with u_t, div(φ_t²∇u_t) = 0, du_t/dt = V_t·∇u_t: right-hand side −2φ_t²∇(φ_t'/φ_t)·∇u_t, again smooth.
(10.3) *Exact elementary solution (any holomorphic f, zeros allowed).* For a curve γ from ζ_0 to ∂D and real m: V(z) = (m/2π)∫_γ dζ/(f(ζ)(ζ−z)) is holomorphic off γ, Vf jumps by an imaginary constant, so w = Re(Vf) is harmonic off ζ_0 and Δw = ±mδ_{ζ_0}. Averaging over curves gives V = C(j/f). If |f|δ grows geometrically along γ then the strain is ≤ C m/(|f|δ)(ζ_0). Only plateau regions (cells shrinking towards {|f| huge} while |f|δ does not grow) are an obstacle; for the literal question they can be crossed with ψF (potential theory, harmonic measure).

### Step 11 (18:10). Literal question: reduction to a weighted estimate for the Laplacian [heuristic; key remarks proved]
Cells: δ(z) = largest r ≤ dist/4 with doubling index of F on D(z,r) ≤ N_0; S(z) = sup_{D(z,δ(z))}|F|.
(HR) For |ρ| ≤ S/δ (we need only |ρ| ≤ |F|) there is w with Δw = ρ, |w| ≤ CS. Dual: ∫S|Ψ| ≤ C∫S|ΔΨ|, Ψ ∈ C_c^∞(D).
(11.1) [proved] {S < c}: by the maximum principle no component of the complement is compact, so the components are simply connected. This is essential: for multiply connected configurations (two half discs with H = x joined by many small gaps on x = 0) (HR) fails by the reflection principle; for a simply connected D_1 one can take w = const·H beyond each gap.
(11.2) [proved, Koebe] In a component D_1 of {S < Λ} with conformal map ϕ: S∘ϕ ≍ |H∘ϕ| + (1−|ξ|²)|∇(H∘ϕ)|: level one of (HR) is conformally invariant: a problem for a bounded harmonic function H on the disc: find w, Δw = δ_0, |w| ≤ C(|H| + (1−|ξ|)|∇H|).
(11.3) Bilinear form: for harmonic H, Ψ in a sawtooth domain R ∋ 0: is S_H(0)S_Ψ(0) ≤ C∫_{∂R} S_H S_Ψ y^{-1} ds? True for H = P[h], Ψ = P[p] with h, p ≥ 0 supported on complementary sets.
(11.4) After (HR) there remain local corrections: the critical points of U near the nodal set must have the same signs as those of F (moving critical points, V not local).

### Step 12 (18:40). Literal question: why it should be true [heuristic]
- Phase picture: w = 2Re∫fK, K_{\bar z} = ρ/(4f), K may have simple poles at zeros of f (moving critical points). K real is harmless (w ≈ 2K_1F), Im K rotates phases. Near zeros of f the charge of ρ/(4f) can be cancelled by poles; in zero-free regions K is almost holomorphic.
- Homogenized boundary condition at ∂D_1 (dense alternation of plateaus of level 0 and bumps): ψ = w/H satisfies div(H²∇ψ) = source, ∇H·∇ψ = 0 on ∂D_1, an oblique derivative problem whose index is 2 + 2·#(critical points of H) ≥ 2: always solvable. For the strong problem ((A1), φ fixed) the corresponding index can be negative. This is the topological reason for a positive answer to the literal question.
- Slack: the source −qF has relative size δ² at scale δ and harmonic measure of cells of size δ is ≤ Cδ^{1/2}; only top-level cells need O(1) bounds.

### Step 13 (18:50). An isoperimetric inequality with decay [proved]; what it gives and what it does not give
Read B's Part IV: agrees with the picture (B: lower bound 1 + c|λ|log(1/|λ|) for one F against all solutions φ; category theorem on the whole disc).
(13.1) [proved] Let F be harmonic (or any function with |F| subharmonic), R ⊂ D a finite union of cells, S(x) ≥ sup of |F| on the boundary cell x of size δ_x. Then
 ∫_R|F|dA ≤ C Σ_{x∈∂R} S(x)δ_x^{1/2}.
Proof: fill the holes of R; |F(z)| ≤ Σ_x S(x)ω_z(x) and ω_z(D(x,δ_x)) ≤ C(δ_x/|x−z|)^{1/2} (Beurling); integrate in z.
(13.2) By max-flow–min-cut there is a flow j, div j = ρ, |ρ| ≤ |F|, with |j| ≤ C S δ^{-1/2}, i.e. of relative strength |j|δ/S ≤ Cδ^{1/2}: geometric decay in the scale. So for the literal question the mismatch can always be transported to ∂D with summable relative strength.
(13.3) [obstacle] A flow through a cell with |∇F| ≪ S/δ (plateau of level c ≠ 0) is not realized by (ψ,V) unless it is a potential flow there (orthogonality to harmonic functions). So one needs flows that are gradients of potentials in plateau regions and arbitrary only where |∇F| ~ S/δ.

### Step 14 (19:00 PT) MAIN PLAN: positive answer to the literal question (φ any positive function with two-sided bounds) [plan with all steps; to be written in detail]
**Target Theorem.** There are absolute ε_0, C: if ‖q‖ ≤ ε_0 and ΔF + qF = 0 in D, then F = φ·(U∘h) with U harmonic, h (1+C‖q‖)-bi-Lipschitz homeomorphism of D (onto D or a domain), 1−C‖q‖ ≤ φ ≤ 1+C‖q‖ (φ positive function, not a solution in general).
(1) *Path.* F_1 = F, dF_t/dt = ψ_tF_t + V_t·∇F_t, ΔF_t = −Q_tF_t, dQ_t/dt = V_t·∇Q_t + E_t, E_t = Q_t/t (Q_t = t·q∘flow). Using [Δ,V·∇]F = 4Re∂_z(V_zbar f) − 2(Re V_z)QF, f = 2F_z, the linear problem is
 (WL') Δ(ψF) + QψF + 4Re ∂_z(V_zbar f) = eF, e bounded measurable; wanted |ψ|+|V_zbar|+|Re V_z| ≤ C sup|e|. No derivative of q occurs.
(2) *Cells.* δ(z) = scale where the doubling index of F is N_0; S(z) = local sup.
(3) *One step.* A unit relative mass at a cell Q (mass S_Q) is moved to other cells x with masses p_xS_Q such that Σ_x e_xΦ_x ≤ ½Φ_Q, e_x = p_xS_Q/S(x), Φ_x(z) = (δ_x/(δ_x+|z−x|))², at a cost C(N_0,r_0)Φ_Q. Take the region T around Q of the cells with r_0δ_Q ≤ δ ≤ R_0δ_Q, S < ΛS_Q, distance ≤ R_0δ_Q, and Brownian motion from Q stopped at ∂T, harmonic measure ω_x.
 Case 1: osc_T F ≤ S_Q/2: F has no zero in T, use ψF = −(Green function of T): p_x = ω_x, e_x ≤ 2ω_x.
 Case 2: osc_T F > S_Q/2: T has bounded complexity, |∇F| ≥ c outside small discs; ANY flow j in T is realized by V = C(j/f). Take p_x = ω_x|F(x)|/E|F|: then e_x ≤ ω_x and e_x ≤ S_Q/S(x).
 In both cases the e_x are small in the sense above: ω(D(z,s)) is small for small s, {S ≥ ΛS_Q} is connected to ∂D and close to Q (Beurling).
(4) *Summation.* Neumann series; initial strengths ≤ C|e|δ_Q², Σ_Qδ_Q²Φ_Q ≤ C.

### Step 15 (18:45 PT, times corrected) Cells for the literal question [proved]
ΔF = −QF in D, |Q| ≤ ε small; M(z,r) = sup_{D(z,r)}|F|; A ≥ 2 a large constant.
δ_0(z) = sup{0 < r ≤ (1−|z|)/8 : M(z,4r) ≤ A·M(z,r)} (0 if the set is empty: only at isolated zeros of high order); δ(z) = inf_{z'}(δ_0(z') + |z−z'|/4).
(C1) δ is ¼-Lipschitz, 0 ≤ δ ≤ δ_0 ≤ (1−|z|)/8.
(C2) M(z,4r) ≤ B·M(z,r) for all r ≤ δ(z), B = CA^4 (three circles theorem for G = e^sH, F = Re G).
(C3) Either δ(z) ≥ (1−|z|)/136, or there is x with |x−z| ≤ 72δ(z), |F(x)| ≥ A·M(z,δ(z)).
 [z' almost minimal: δ_0(z') ≤ 2δ(z), |z−z'| ≤ 8δ(z); r = 16δ(z) > δ_0(z'), so M(z',64δ(z)) > A M(z',16δ(z)) ≥ A M(z,δ(z)).]
(C4) If |F(x)| ≥ 2λ then the component of {|F| > λ} that contains x is not relatively compact in D (ε small).
Consequence: every cell Q has at distance ≤ 72δ_Q a connected set on which |F| ≥ (A/2)S_Q and which goes to ∂D (or ∂D itself is at distance ≤ 136δ_Q). This gives the Beurling estimate for the absorbed Brownian motion.

### Step 16 (19:00 PT) One-step lemma: bookkeeping checked [proved modulo Case 2 details]
Normalize z_Q = 0, δ_Q = 1, M(0,1) = |F(0*)| = 1. κ = 1/4, Φ_x(z) = (δ_x/(δ_x+|z−x|))^κ (small exponent on purpose!). T = component of {δ > r_0, |F| < Λ := A/2, |z| < R_0} containing 0*; ω = harmonic measure of T from 0*. Exit types: (i) δ = r_0; (ii) |F| = Λ; (iii) |x| = R_0.
 ω(iii) ≤ C R_0^{-1/2} (Beurling, (C3),(C4)); order of constants: R_0 absolute; then A (so Λ^{-1}R_0^κ small); then r_0 (ω(D(z,ρ)) ≤ C/log(1/ρ)).
 If e(dx) ≤ 4ω(dx) and e(type ii) ≤ C/Λ in total then ∫Φ_x(z)e(dx) ≤ ½Φ_0(z) for ALL z. [checked: |z| ≤ 2R_0 and |z| > 2R_0 separately; type (iii) needs κ < 1/2.]
 Case 1: |F| ≥ 1/4 on T: w = −G_T = ψF, |ψ| ≤ 4G_T; masses ω, e ≤ 4ω.
 Case 2: |F| < 1/4 somewhere on T: V-moves, masses |F|ω/∫|F|dω; e ≤ 2ω, e ≤ (mass)/S.
### Step 17 (19:10) Exact local formula (★) [proved]
If Δg = e, then with ψ = −g and V_zbar = 2g_{zbar}F/f: Δ(ψF)+QψF+4Re∂_z(V_zbar f) = eF. So near the nodal set (|F| ≤ Cδ|f|, critical zeros included) the source eF is solved locally, |V_zbar| ≤ C‖e‖δ. More generally V_zbar = 2GF/f, G = −ψ_zbar + ir·conj(f), r real, gives F[Δψ+8Re G_z]+4Re[(ψ_zbar+G)f].

### Step 18 (19:15 PT) SIMPLIFICATION: plateau discs instead of doubling cells; complete scheme for the literal question [every step checked by hand once; full text follows]
Notation: L(ψ,V) = Δ(ψF)+QψF+4Re∂_z(V_zbar f), f = 2F_z, ΔF = −QF, |Q| ≤ ε. Cost = |ψ|+|V_zbar|+|Re V_z|.
**Plateau radius** s(z) = sup{s ≤ dist(z,∂D)/4 : |F−F(z)| ≤ ½|F(z)| on D(z,s)}, F(z) ≠ 0. A *source* at x: density ρ supported in D(x,s(x)/4), |ρ| ≤ K_0m/s(x)², strength e = m/|F(x)|. Φ_x(z) = (s(x)/(s(x)+|z−x|))^κ, κ = 1/8.
**One-step lemma.** A source of strength e at x can be replaced by finitely many sources (x_i,e_i) with Σe_iΦ_{x_i}(z) ≤ ¾eΦ_x(z) for all z, at a cost ≤ C_1eΦ_x(z).
Proof scheme (x = 0, s = 1, F(0) = 1; R_0 large, Λ = R_0^{10}, R_1 = R_0², then r_0 small):
 TAME: dist(0,∂D) > 2R_0, |F| ≤ Λ on D(0,2R_0): there is x_1 in D(0,R_0) with |F(x_1)| ≥ cR_0 (Schwarz lemma, osc_{D(0,1)}F = ½). One V-move 0 → x_1. e_1 ≤ Ce/R_0.
 WILD: a connected set K ⊂ {|F| ≥ Λ/2} ∪ D^c joins D(0,2R_0) to infinity. T' = component of {F < Λ/2, s > r_0, |z| < R_1} (union of small squares), inside ONE nodal domain; ω' = harmonic measure.
  Case 1: F ≥ ¼ on T': P-move ψF = −G_{T'}ρ, e_i = ω'_i/F(x_i).
  Case 2: F < ¼ somewhere: then |f| ≥ c off small discs in T' (Harnack for log(C/|f|)); V-move with masses F(x_i)ω'_i/∫F dω', e_i ≤ 2ω'_i.
  Exits: s = r_0 (small because ω'(D(z,ρ)) ≤ C/log(1/ρ)); F = Λ/2 (total ≤ C/Λ); |z| = R_1 (total ≤ C(R_0/R_1)^{1/2}).
**Linear theorem.** Initial sources: eF on Whitney discs of s: strengths C‖e‖s_i², Σs_i²Φ_i(z) ≤ C. Neumann series. Residual masses on compact sets: m_i ≤ C_K e_is_i → 0. So |ψ|+|V_zbar|+|Re V_z| ≤ C‖e‖, V tangential on ∂D (reflection formula).
**Nonlinear.** For F with 0 a regular value: steps of length τ(F): F_{k+1} = exact solution with potential Q_{k+1} = (1−τ/t)Q_k∘g_k; then compactness for general F.
Result: h: D → D, (1+C‖q‖)-bi-Lipschitz, |φ−1| ≤ C‖q‖.

### Step 19 (19:20 PT) Nonlinear step fixed [checked]
- Boundary: linear theorem on r𝔻 (½ ≤ r ≤ 1) with V = 𝒱μ defined on 𝔻, tangential to ∂𝔻, V(0) = 0 (reflection formula + a − āz²).
- s = 1−t: ∂_sF = ψF + V·∇F, ∂_sQ = V·∇Q − Q/(1−s). For ANY F put R = ΔF + QF. Then exactly ∂_sR = div(RV) + [L(ψ,V) − (E + 2Re V_z Q)F], E = Q/(1−s). So R is transported and only the error of the linear problem enters: no exact solutions are needed along the path, smooth (mollified) fields suffice.
- Mollification: ψ_ηF → ψF and V_ηzbar f → V_zbar f in W^{1,4}, L^4 (commutator argument), so L(ψ_η,V_η) → L(ψ,V) in W^{-1,4}.
- Approximate linear theorem by compactness (with uniform C³ bounds), time steps, then limit. No regular values, no critical zeros enter.

### Step 20 (19:40 PT) Improvements found while writing [checked]
- Lemma 3.1(c) bounds the whole of ∂_z𝒱μ, not only its real part; so V is Lipschitz, |DV| ≤ C‖e‖, and h − id is C‖q‖-Lipschitz (stronger than bi-Lipschitz).
- Truncated process (only sources with s(x) ≥ δ_* and generation < n_*): finite sums, Hölder norms depend on δ_*, n_* only; the residual sources have a Green potential ≤ C_*·sup|G|·(δ_*^{c'}+(3/4)^{n_*}) on the WHOLE disc, uniformly in G. [m = e|G(x)| ≤ Ce·M·s/(1−|x|).]
- Nonlinear step without compactness: one time step τ from an exact solution G of (Δ+(1−s)E)G = 0 to an exact solution G' of (Δ+(1−s−τ)E∘g)G' = 0 with |G' − ϕ·G∘g| ≤ γτ on 𝔻, τ ≤ τ_0(γ, sup|G|, Lip E). Near ∂𝔻 the flow is conformal, so no boundary regularity of G is needed. After 1/τ steps the potential is exactly 0. Then γ → 0.

### Step 21 (19:15 PT) Upgrade: C^{1,α} instead of Lipschitz [checked]
All sources with s(x) < δ contribute at every z at most Cδ^{2α} (same argument as for the truncation), and the fields of a source at scale s are Hölder at scale s. So ψ, μ, ∂_z𝒱μ are in C^α(closed disc) with norms ≤ C‖e‖, absolute α > 0. Hence h ∈ C^{1,α} up to the boundary, ‖h−id‖_{C^{1,α}} ≤ C‖q‖, and φ ∈ C^α, ‖φ−1‖_{C^α} ≤ C‖q‖. This answers "C¹-smooth (or Lipschitz)" completely; the limit arguments become simpler (uniform convergence of φ).

### Step 22 (19:25 PT) Final text merged [done]
Sections 0–9 are in `constructor_A.md` (the part files were merged and removed); statements in `blind_statements_A.md`; md5 in `MAIN_READY_A.txt`. Sections 1–6 were re-derived once line by line after the change to C^{1,α}.
