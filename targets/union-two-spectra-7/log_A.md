Curated by Paata Ivanisvili

# Log, constructor A, target union-two-spectra-5 (problem N132)

Started 29 December 2026, 21:28 PT.

## Step 1 (29 December, 21:51 PT): state of the problem in one formula
Setting (sheet (xviii), my reconstruction of 29 December): γ_1,…,γ_N orthonormal in L²_{Λ_1∪Λ_2}, α_i = P_1γ_i, β_i = P_2γ_i, g = N^{-1}Σα_i·conj β_i, |g| ≤ ½+o(1), ∫g = 0. Bad family ⟺ g = −½+o(1) on E, N → ∞. To prove or refute: impossible for R fixed, μ(E) = m.
*Normal form of a counterexample* [proved, easy]: by generic translations of the pairs (spec α_l, spec β_l) it is enough to have, for every N, one function w with |w| ≤ 1, w = −1 on E, and N pairs α_l ≈ wβ_l whose difference sets A_l−A_l (and B_l−B_l) are disjoint outside 0, each A_l, B_l with R ≤ R.
*Torsion* [proved]: on F_p³ the family of Section 11 of my reconstruction has α_l·conj β_l = ω(−XY/Z) for ALL l, unimodular. So there |g| = ½, but g is equidistributed on the circle |z| = ½; the set {g ≈ −½} has measure ~ δ at accuracy δ. This gives only C(E,Λ) ≥ c·μ(E)^{-3}: no counterexample. Needed: w = −1 on a fixed measure.

## Lines to try
(L1) Analytic continuation: with α^{(r)} = Σ α̂(a)r^a e_a, β^{(1/r)}: g(z) = Σ D_k z^k satisfies |2g(e^{s+ix})| ≤ e^{Q(s)}, Q(s) = ½log(4p_1(e^s)p_2(e^{-s})), convex, Q(0) = 0, equality on E at s = 0. This uses that ℤ has no torsion.
(L2) Counterexample: factorizations w = α_l/β_l with sparse spectra (Riesz products, blocks, chirps).
(L3) T5 (Theorem LF, duality lemma): needs a dimension bound first; the dimension bound is the whole question.

## Step 2 (29 December, 22:00 PT): the extremal case μ(E) = ½ is impossible in ℤ [heuristic → to be proved]; idea for a threshold below ½
v_a = (γ̂_i(a))_i/√N ∈ ℂ^N, ρ(a,b) = ⟨v_a,v_b⟩. ‖g‖² = ΣΣ ρ(a,b)·conj ρ(a′,b′) over a−a′ = b−b′. R ≤ 1 gives ‖g‖² ≤ ¼, and g = −½ on E forces ‖g‖² ≥ m/(4(1−m)) − o(1), so = ¼ for m = ½.
Near equality: a measure preserving correspondence (a,a′) ↔ (b,b′) with a−a′ = b−b′ =: and v_a ∥ v_b, v_{a′} ∥ v_{b′}. In the class model (v_a ∥ e_c): k = X_c−Y_c for every class c, X_c ∈ A_c, Y_c ∈ B_c, X_c independent of Y_c, and pairwise independence over different c.
*Contradiction for ≥ 3 classes in a torsion-free group:* for a homomorphism θ to ℝ, x_c = θ(X_c)−E, y_c = θ(Y_c)−E, u = θ(k)−E = x_c−y_c. Then Cov(x_c,u) = Var x_c, but the x_c are uncorrelated for different c, so the mean over c of Var x_c is ≤ (Var u)/N; the same for y_c; and Var u = Var x_c+Var y_c. So Var u ≤ 2Var u/N, u constant, κ a point mass, g a monomial: contradiction.
On F_p³ there is no θ: this is where torsion enters (compare S7: order argument; this one is robust).
Heavy tails (κ(k) ~ k^{-2} for jumps of w): at a tail level s, |u| > s forces |x_c| > s/2 or |y_c| > s/2 for EVERY c; the second moment method for the pairwise independent events gives P(|u|>s)^{1/2} ≤ 4P(|u|>s/4)+o(1): impossible at a regular small level.
**Target 1:** C(E,Λ_1∪Λ_2) bounded for μ(E) ≥ ½−η_0 (first bound below ½ for all pairs).

## Step 3 (29 December, 22:06 PT): equivalent form (Q*) and an energy argument
**(Q*)** [proof idea complete, to be written]. Bad families for E (N → ∞, ε → 0) exist iff there are probability vectors p on Λ_1, q on Λ_2 with max p, max q ≤ 1/N such that the density matrices on L²(E)
ρ_1 = m^{-1}Σ_a p_a|1_E e_a⟩⟨1_E e_a|, ρ_2 = m^{-1}Σ_b q_b|1_E e_b⟩⟨1_E e_b| satisfy ‖ρ_1−ρ_2‖_{S_1} → 0. In kernels: p̂(x−y) = q̂(x−y) on E×E.
Reason: a state with diagonal (p,q)/2 and off-diagonal D_p^{1/2}CD_q^{1/2}/2, ‖C‖ ≤ 1, has norm ≤ max(p,q); min over densities ν on E of max over C of −Re∫gν = ½‖X*Y‖_{S_1}, X = ν^{1/2}P_1*D_p^{1/2}, Y = ν^{1/2}P_2*D_q^{1/2}; and 1−½‖XX*−YY*‖_1 ≤ ‖X*Y‖_1 ≤ (1−¼‖XX*−YY*‖_1²)^{1/2}.
Consequence: Λ_1 (3.1) makes {m^{-1/2}1_E e_a} an orthonormal system up to a Hilbert–Schmidt error; so (Q*) says that U = m^{-1}(χ̂_E(a−b))_{a∈Λ_1,b∈Λ_2} has many singular values close to 1.
**Energy argument for μ(E) = ½** [heuristic, exact case complete]: α_i = wβ_i, w = ±1. N^{-1}Σ|β_i|² = const, N^{-1}Σβ_i·conj ∂β_i = const (by (3.1)). So mean energy(α) = mean energy(β)+∫|∂w|² and, since β_i = wα_i, also mean energy(β) = mean energy(α)+∫|∂w|². Hence ∂w = 0. No class structure needed.
*Obstacle:* w jumps, so ∫|∂w|² is infinite or lives on a small set, where "const up to o(1) in L²" says nothing. Remedy: use high-frequency parts: N^{-1}Σ|P_Iα_i|² is constant in x for every frequency interval I with relative error (R/(Nρ(I)))^{1/2}. The energy at the scale of the jumps cannot be concentrated near the jumps.

## Step 4 (29 December, 22:11 PT): correction of Step 3, and "type I" families are impossible
**Correction.** (Q*) is sufficient for a bad family, NOT necessary: for the class families (F_p³) the matrix D_p^{-1/2}ρ_{12}D_q^{-1/2} is not a contraction. So there are two types. Type I: e_b restricted to E is (nearly) a unitary combination of the e_a restricted to E, for most b ∈ Λ_2 (one function f_b per element b). Type II: each function f_c uses many b's and many a's.
**Proposition I** [proof complete, to be written]. Type I is impossible for every m > 0, uniformly in R.
*Proof.* f_b = e_b−Σ_aU_ab e_a ≈ 0 on E, U_ab ≈ m^{-1}χ̂_E(b−a) (outside finite rank, because {m^{-1/2}χ_E e_a} is orthonormal up to Hilbert–Schmidt). So F_b := P_{S_b}χ_E ≈ m on E, S_b = Λ_1−b (up to reflection), ‖F_b‖² ≈ m². For b ≠ b′ |S_b∩S_b′| ≤ R by (3.1).
Split at |χ̂_E(k)| ≥ τ. The small parts are nearly orthogonal: |⟨F_b^{sm},F_b′^{sm}⟩| ≤ Rτ², so their mean over n elements b has norm² ≤ Rτ²+m/n → 0. The mean of the big parts is Σ_kθ_kχ̂_E(k)e_k, k in a finite set, Σθ_k ≤ 1+o(1) (two different k for one b happen for boundedly many b).
So this mean is ≈ m on E, and pairing with χ_E gives m² ≈ Σθ_k|χ̂_E(k)|² ≤ (sin πm/π)² < m². Contradiction. ∎
**Energy argument revisited** [fails as a proof for μ(E) = ½]: a slowly varying w = ±1 and very oscillating α_c, β_c = wα_c satisfy all "stationarity" conditions; the energy sits in the jumps. The contradiction must use the arithmetic of A_c, B_c.
**So the real problem is type II.** Known example: F_p³ (torsion), w = ω(−XY/Z).

## Step 5 (29 December, 22:19 PT): a gap argument for class systems with |w| = 1 (robust, no moments)
Setting: k = a_c(k)−b_c(k), c = 1..N, k ~ κ = |ŵ|²; a_c, b_c independent for each c, all of a_1,b_1,a_2,b_2,… pairwise independent (injective class systems with ‖g‖² = ¼; F_p³ is one).
**Lemma G** [proved]. For t ∈ 𝕋 let h = |E e(tk)|. Then h = 1 or h ≤ 1/(2N−1).
*Proof.* ζ = e(tk) = ξ_c·conj η_c, ξ_c = e(ta_c), η_c = e(tb_c); |Eξ_c||Eη_c| = h. E[ζ|a_c] = ξ_c·conj Eη_c, E[ζ|b_c] = conj η_c·Eξ_c. The centred conditional expectations for different variables are orthogonal, so Σ_c(|Eη_c|²−h²)+(|Eξ_c|²−h²) ≤ 1−h². Since |Eξ_c|²+|Eη_c|² ≥ 2h: 2Nh(1−h) ≤ 1−h². ∎
h(t) is continuous, h(0) = 1, 𝕋 is connected: h ≡ 1, κ is a point mass. With errors ε in total variation the same proof works if ε is below an absolute constant and N ≥ N_0. So F_p³ cannot be imitated in ℤ^d with density close to 1 (S6 has density ≥ 1/8).
Remark: ultraproducts of F_p³ are torsion free, so no finite configuration can give a contradiction; connectedness of 𝕋 (or a sum–product phenomenon) has to enter.
**What is not covered** (even for μ(E) = ½): "slow w": the system decorrelates at a scale much finer than the scale of w (= of E). Then within one class typical differences a−a′ are also differences b−b′ (|α_c|² = |β_c|² with large fluctuations), a_c and b_c are dependent. Cutting the frequencies into blocks of length T·(scale of w) costs an error 1/T and leaves T pairs (a,b) per k.

## Step 6 (29 December, 22:25 PT): what is left at μ(E) = ½, and an honest state of target 1
(a) Type I is trivial after all: Λ_1∪{b} has R ≤ R+2, so C(E,Λ_1∪{b}) is bounded by the theorem for one spectrum. Each function of a bad family must use many a's AND many b's.
(b) Sharper form of (xviii)(b) at m = ½ [proved]: if w = ±1, V = span of N functions with ‖wβ−α‖² ≤ δ on V, D_t = shift by t, s(t) = measure where w(x+t) ≠ w(x), then √s(t)·N^{-1}‖P_VD_tP_V‖_1 ≤ C(√δ+(R/N)^{1/2}). So s(t) ≤ C′δ as long as D_t almost preserves V.
Let N(δ) = number of singular values of P_1wP_2 that are ≥ 1−δ. D_t maps V^{(δ)} almost into V^{(δ+4s(t))}. So, by continuity of s: **a bad family at m = ½ needs N(C_3δ) ≥ 2N(δ) for all small δ** (otherwise s(t) would jump from C′δ to 2C′δ). [proved, C_3 absolute]
So F_p³-like families (all singular values 0 or 1) are excluded, "continuous spectrum near 1" is not.
(c) Slow w, infinite version [proved]: if A, B are infinite and stationary, η_k = density of {a ∈ A : a−k ∈ B} = |ŵ(k)|, then these sets are disjoint up to R points, so Σ|ŵ(k)| ≤ 1, while Σ|ŵ(k)|² = 1: contradiction. Finite version: one class can extend coherently over at most ~R·d blocks (d = number of partners of a).
**State:** target 1 (threshold below ½) is NOT proved. Missing: exclusion of families whose singular values accumulate at 1 like a power law.
**Certain so far:** Lemma G and its approximate form (no near-exact copy of the F_p³ mechanism in a torsion-free group).

## Step 7 (29 December, 22:58 PT): corrections to Step 6; an abstract model that obeys all trace identities
**Corrections to Step 6.**
- (b): the left side must contain min{s(t),1−s(t)} instead of s(t). The doubling reads N(C_3δ) ≥ 1.9·N(δ), and only for R/N(δ) ≤ δ ≤ δ_0. Proof: with σ̄ = N^{-1}‖P_VD_tP_V‖_1 and h = N^{-1}Σ_j D_tv_j·conj(u_j) (singular vectors), h = σ̄ + O_2(κ) by (3.1) for Λ_2, and w·w_t·h = const + O_2(√δ+κ) off a set of measure ≤ Cκ², by (3.1) for Λ_1; so σ̄²·4s(1−s) ≤ C(δ+κ²).
- (c): proved only for flat coefficients |α̂| = |β̂| = const, and "η_k = |ŵ(k)|" is not needed: Σ_k|ŵ(k)|η_k ≥ 1 and Ση_k ≤ 1 already contradict sup|ŵ| < 1.
**Growth [proved].** s(t) = |{w_t ≠ w}| is a translation invariant metric on a connected group, so vol{s ≤ 2u} ≥ 2vol{s ≤ u}. Averaging the projections D_tP_VD_t* over {s ≤ δ} gives N(Cδ) ≥ c(δ/δ')N(δ')/log(2δ/δ'), if R/N(δ') ≤ δ'.
**Abstract model [proved].** X = compact group, G → X connected group of shifts, H = L²(X)⊗L²(G), D_t = T_t⊗λ_t, φ = M_φ⊗1 for φ ∈ L^∞(X), P_2 = projection to {h(g)}, P_1 = projection to {w(x−g)h(g)}, ∫w = 0, |w| = 1. Then P_iφP_i = (∫φ)P_i, P_1P_2 = 0, both commute with all D_t, and P_2w̄P_1wP_2 is multiplication by (1−2s(g))² (w real). So singular values accumulate at 1 and N(δ) = vol{s ≤ δ}.
Same thing in probability: β_l independent white noises on ℝ, w a stationary ±1 process, α_l = wβ_l.
**Consequence.** No proof can use only: (3.1) in the form P_iφP_i ≈ (∫φ)P_i, shifts, connectedness. What the model violates: e_kP_2ē_k and P_1 must commute (both are diagonal in the frequencies). A proof must use this, and a counterexample must realize the model by characters.

## Step 8 (29 December, 23:07 PT): incidence structure at μ(E) = ½; singular vectors; quadratic constructions
Notation: α̂(a), β̂(b) ∈ ℂ^N (N functions), p(a) = |α̂(a)|²/N, q(b) = |β̂(b)|²/N, w = N^{-1}Σα_l·conj β_l.
**(IS) [proved].** N^{-2}Σ_{l,l'}‖α_l ᾱ_l' − β_l β̄_l'‖_2² = 2(1−‖w‖_2²)+O(κ). So if |w| ≈ 1 (μ(E) = ½), then, for R = 1, for most pairs (a,a') (law p⊗p) there is exactly one k with b = a−k, b' = a'−k ∈ Λ_2 and α̂(a)⊗α̂(a')* ≈ β̂(b)⊗β̂(b')*. Points a, lines T_k = {a : a−k ∈ Λ_2, α̂(a) ∥ β̂(a−k)}: most pairs of points lie on exactly one line, p(T_k) = |ŵ(k)|.
In particular Λ_1 and Λ_2 are approximately homometric Sidon sets. Exactly homometric Sidon sets with ≥ 7 points in ℤ are equal up to ± and translation (Bekir–Golomb, "no further counterexamples to Piccard's theorem"; cited from memory, to be checked). Needed: a stable version. False in F_p³.
**Weak independence.** For each fixed ψ(k): Σ_c (n_c/d_c)·‖E[ψ(k)|b ∈ B_c] − κ(ψ)‖² ≤ ‖ψ‖² (classes c, n_c points, degree d_c). [proved for exact systems]
**Lemma G' [proved for exact systems].** S_c = (|ŵ(a−b)|)_{A_c×B_c} is doubly stochastic, ‖S_c‖²_HS = n_c/d_c, and for most c the vector (e(at))_{a∈A_c} is an approximate singular vector with singular value |κ̂(t)|, for every t. By continuity |κ̂(t)| takes all values between 0 and 1, so S_c has ≥ c/ε singular values in [½,1] (ε = error), hence n_c/d_c ≥ c/ε. This excludes all exact systems with bounded n_c/d_c, not only Lemma G (n_c = d_c). What remains is again the marginal case n_c/d_c ~ 1/ε.
**Quadratic constructions.** A_c = {(s,cs,cs²)}, B_c = {(−t,ct,ct²)}, s,t ∈ ℤ[ζ_M] with Gaussian weights, c ∈ μ_M: the weights are perfectly coherent at all archimedean places (|s+t|²+|c(s−t)|² = 2|s|²+2|t|²), the loss is only at the prime 2. No choice of lattices removes it: orthogonal projections π_c, π_c' that are integral satisfy N((π_c−π_c')²) ∈ ℤ with all conjugates in [0,1], so π_c = π_c' or π_cπ_c' = 0. [proved] So quadratic systems have overlap bounded away from 1.

## Step 9 (29 December, 23:21 PT): derived spectra — a positive theorem for ALL E of positive measure (proof to be written out)
For Λ ⊂ ℤ, T ≥ 1 put M_Λ(r) = #{(λ,λ') ∈ Λ² : λ−λ' = r} and ∂_TΛ = {0} ∪ {r ≠ 0 : M_Λ(r) > T}. So (3.1) with constant T means ∂_TΛ = {0}.
Call Λ *uniform* if for every m > 0 there is c(m) > 0 with ∫_E|f|² ≥ c(m)‖f‖² for all f ∈ L²_Λ and all E with μ(E) ≥ m.
**Claim D.** If ∂_TΛ is uniform for some T, then Λ is uniform (bound depends only on T and the function c of ∂_TΛ).
Idea: γ_1..γ_N orthonormal in L²_Λ, small on E. ϱ = N^{-1}Σ|γ_i|² = Σ_r C_r e_r, C_0 = 1, and Σ_{r ∉ ∂_TΛ}|C_r|² ≤ T/N (Cauchy–Schwarz over the ≤ T pairs, Hilbert–Schmidt norm of the projection /N is N^{-1/2}). So F = 1+Σ_{r∈∂_TΛ, r≠0}C_re_r ∈ L²_{∂_TΛ} is small on E although F̂(0) = 1: contradiction for N ≥ N_0. Then the reduction from one function to N functions.
**For two spectra**: if {k : M(k) > T} (both signs, any number of dyadic intervals) has bounded multiplicity of differences, then C(E,Λ) is bounded for all E with μ(E) > 0. Iteration: enough that ∂_{T_s}…∂_{T_1}Λ = {0} for some s.
Contains: one spectrum (Nazarov), finitely many translates (∂_TΛ finite, Turán–Nazarov).
**To check:** (1) the reduction lemma for general Λ, uniform in E; (2) what the sheet already has.
**Necessary for a counterexample:** all iterated derived sets of Λ_1 ∪ Λ_2 are nontrivial, for all T.
Side remark [heuristic]: Λ_1 ∪ Λ_2 inside sums of ≤ m terms of an independent sequence: vanishing self-contractions force vanishing mixed contractions (as in the fourth moment theorem), so ‖g‖ → 0 and there are no bad families.

## Step 10 (29 December, 23:25 PT): one-sided version (plan of a proof; would contain (xvi)(a) for lacunary-type sets and Claim D)
The sheet has the function H = ½+g (g without small multiplicities) and uses Jensen + two constants, for ≤ D dyadic intervals. Claim D (apply a *uniqueness theorem to H itself*) is not on the sheet. The reduction lemma needed is Lemma 1 of n132_blind_reconstruction.md (for families closed under subsets; (i) for measure near 1 to be supplied).
**Claim E (plan).** Let 𝓝 ⊂ (−∞,0) be uniform. If F = h_+ + h_−, spec h_+ ⊂ ℕ_0, spec h_− ⊂ 𝓝, ‖F‖ ≤ B, |F̂(0)| ≥ c_0, then ∫_E|F|² ≥ c(m,B,c_0,𝓝) > 0 for μ(E) ≥ m.
**Consequence.** C(E,Λ_1∪Λ_2) is bounded for all E, μ(E) > 0, if {k < 0 : M(k) > T} is uniform (e.g. has bounded R), with NO condition on k > 0.
Proof idea: E_j = points where E has density ≥ 1−η at scale 2^{-j}; j_0 = first j with μ(E_j) ≥ m/2.
(1) Near points of E_{j_0} F is small in L²; localize with a band-limited bump: positive frequencies cannot cancel frequencies < −C2^{j_0}. So h_−^{high} (frequencies < −C2^{j_0}) is small on E_{j_0}, and by uniformity of 𝓝 small in L²(𝕋).
(2) What remains has negative frequencies ≥ −C2^{j_0}. Two constants at scale ρ = 2^{-j_0+1}: a smooth mean F^{(1)} of F at scale ρ is small on {density of E at scale ρ ≥ η'}. Since μ(E_{j_0−1}) < m/2, this set has measure ≥ m(1+η/4).
(3) F̂^{(1)}(0) = F̂(0), norm ≤ C·B, negative spectrum still in 𝓝. Iterate until the measure is close to 1: contradiction with |F̂(0)| ≥ c_0.
Why this does not solve the whole problem: for general pairs the negative part of g is not known to be uniform; for E rough at all scales the high part of g may live outside E_j.

## Step 11 (29 December, 23:36 PT): the one-sided claim E — what is proved, where the first plan fails
Notation: K_ν = Σ_{|j|<ν}(1−|j|/ν)e_j (real ν ≥ 1; positive kernel), D_ν = 1_E∗K_ν, U = K_ν∗(1_E|F|²), V = K_ν∗|F|², F = h_+ + h_−, δ² = ∫_E|F|².
**(1') [proved].** For k ≥ ν the function h_{−,k} = Σ_{|j|<ν}(1−|j|/ν)ĥ_−(−k+j)e_{−k+j} satisfies |h_{−,k}| ≤ (1−D_ν)^{1/2}V^{1/2}+U^{1/2} pointwise: the window has no positive frequencies. Its spectrum lies in 𝓝. So, if μ{D_ν ≥ 1−η} ≥ m/2, each window of length ν of h_− below −ν has energy ≤ (2ηB²+2δ²)/u(m/2). With the weak type (1,1) bound also the whole part below −3ν: ≤ C_1(m,B,u)(η+δ²).
**(2) [proved].** If G has frequencies ≥ −Qν and r = e^{−1/ν}: ∫_{D_ν ≥ η'}|G_r|² ≤ 2e^{2Q}(∫_E|G|²)^{η'/18}‖G‖^{2−η'/9} (Jensen, Hölder, K_ν ≤ 18P_r).
**Gap.** To gain measure one needs (C_1η)^{η'/18} ≪ 1 and η' ≪ η at the same scale: circular. [fails: constants]
Needed instead **(1'')**: if μ{D_ν ≥ 1−c_2} ≥ m/2, then ‖h_−^{(<−3ν)}‖² ≤ Cδ^c (a power of δ, not of η). Then the plan works.
**Diffusion model [computation correct, transfer heuristic].** dX = A dZ+B dZ̄, τ = remaining energy of the B-part. For every control A: drift of log(|X|²+2τ) ≥ −½·d log(1/τ). So survival at 0 has probability ≤ ½+o(1), which gives (1'') in the model. For vector valued X with B spread over many dimensions log(|X|²+τ) is a submartingale: no loss.
So claim E is plausible but not proved. Claim D (two-sided) does not need any of this.

## Step 12 (29 December, 23:44 PT): a Volterra tool for one-sided problems; decision to write Theorem D first
**Volterra lemma [proved].** 𝓝 ⊂ (−∞,0), R(𝓝) ≤ R', F = h_+ + h_−, spec h_+ ⊂ ℕ_0, spec h_− ⊂ 𝓝, φ outer, |φ| ≤ 1. Then P_𝓝(φF) = P_𝓝(φh_−) = (φ̂(0)+Q)h_−, Q strictly triangular in the order of 𝓝, ‖Q‖²_HS ≤ R'(‖φ‖²−|φ̂(0)|²). Carleman's inequality ‖(1−Q)^{-1}‖ ≤ exp(½(1+‖Q‖²_HS)) for quasinilpotent Q gives
 ‖φF‖ ≥ |φ̂(0)|·exp(−½−½R'(|φ̂(0)|^{-2}−1))·‖h_−‖.
With |φ| = 1 on E, e^{-λ} off E, μ(E^c) = η, λ = K/η: ‖h_−‖ ≤ e^{K+½+½R'e^{2K}}(‖F‖_{L²(E)} + e^{-K/η}‖F‖). So sets of measure close to 1 give log(1/‖h_−‖²) ≳ η^{-1}log(1/(R'η)): much better than (1') of Step 11.
**Translates [proved].** If t_1..t_n satisfy Σ|E∖(E−t_j)| ≤ m/2 and the translates D_{t_j}h_− are spread (Gram matrix/n of norm ≤ θ_0(m,B,R',‖h_−‖)), then F is not small on E. No constants grow, because one averages over translates of the one function F instead of taking linear combinations.
**Still missing for claim E:** the sum of the losses over infinitely many scales (in the model it diverges only like log log(1/δ)). Potential log max(|F_ν|,√τ(ν)): I can show a gain where |F_ν| ≤ M√τ(ν), not where |F_ν| ≫ √τ(ν). [open]
**First decision:** a complete proof is in sight of Theorem D (derived spectra, two-sided, all E with μ(E) > 0) with corollaries. NOT in sight: the full question (all pairs), a counterexample, or target 1. Next: write constructor_A.md with Theorem D.

## Step 13 (30 December, 00:05 PT): Theorem 1 written in constructor_A.md; claim E reduced to one extremal problem
**Theorem 1 (transfer) and Corollaries 2–6: complete proofs in constructor_A.md.** Reduction lemma now without the separate hypothesis for μ(E) near 1.
**Claim E, exact form [proved].** H ∈ H², H(0) = 0 ("noise" = conj H), σ > 0. For EVERY analytic G (any G(0)):
 ∫_𝕋 log(|G+conj H|²+σ)dμ ≥ log s²(H,σ), s²(H,σ) = inf{‖P_{<0}(Φ·conj H)‖²+σ‖Φ‖² : Φ ∈ H², Φ(0) = 1}.
Proof: the matrix function Q with ⟨Q(G,1),(G,1)⟩ = |G+conj H|²+σ has det Q = σ; outer spectral factorization Q = M*M (Wiener–Masani), log‖M(z)(G(z),1)‖² is subharmonic, and ⟨M(0)*M(0)ξ,ξ⟩ is the infimum in Szegő's problem.
So a function F = G+conj H can be ≤ σ^{1/2} off a set of measure p only if p·log(‖F‖²/(pσ)) ≥ log(s²(H,σ)/σ)−O(1).
**Values of s² [proved].** (a) one frequency, H = βz^n: s² = σ+β². (b) Independent scales (lexicographic order on 𝕋^∞, noise β_j·conj z_j): one step costs exactly half: E log(|F_j|²+σ_j) ≥ log(|F_{j−1}|²+σ_{j−1})−½log(σ_{j−1}/σ_j), σ_{j−1} = (σ_j+β_j²)²/σ_j (Schwarz–Pick in the ball). So in this model claim E is TRUE.
(c) R(spec H) ≤ R': the Volterra lemma gives only s²/σ ≥ c·log(‖H‖²/σ)/R'.
**What decides claim E:** is s²(H,σ) ≥ σ(‖H‖²/σ)^c for all H with R(spec H) ≤ R', or can (c) be sharp for dense B_2-sets inside one dyadic block? In the second case the losses at the scales u, 2u, 4u, … would be summable and claim E would be FALSE for such sets. Open; not claimed.

## Step 14 (30 December, 00:16 PT): claim E = a statement on Hankel matrices; numerics; a second closure property
**Reformulation [proved].** Let 𝐇 = (conj H_{i+j})_{i≥1,j≥0}. Then σ/s²(H,σ) = ⟨σ(𝐇*𝐇+σ)^{-1}e_0,e_0⟩. So claim E needs: the spectral measure of 𝐇*𝐇 at e_0 has mass ≤ C(σ/‖H‖²)^c on [0,σ], for all H with R(spec H) ≤ R'. Equivalent: dist(H,K_θ) ≥ c|θ(0)|^C‖H‖ for all inner θ (K_θ = H²⊖θH²).
Known: only ≤ CR'/log(‖H‖²/σ) (Volterra).
**[numerical]** (/tmp, 1 core, double precision, σ/‖H‖² from 1 to 1e-16.) Lacunary symbols with ratios 2 and 3; B_2-sets {2pk+(k² mod p)}, p = 11, 17, 23, 29 (dimension ≤ 1625), coefficients: equal with random phases, all ones, Gaussian, geometrically decaying. In all cases the value decays like a power: about σ^1 for coefficients of equal size, about σ^{1/2} to σ^{0.7} for geometric decay. No sign of 1/log. So claim E is plausible. No proof.
**Clusters [proved, short].** Let 𝓜 be uniform and Λ = ⊔_α C_α, any number of clusters, each C_α in a translate of a member of 𝓜, such that every r ≠ 0 has at most K representations λ−λ' with λ, λ' in different clusters. Then Λ is uniform (constants from K and c_𝓜). Proof: N^{-1}Σ|γ_l|² = N^{-1}Σ_lΣ_α|P_αγ_l|² + (L²-norm ≤ (K/N)^{1/2}), and ∫_E of the first term is ≥ c_𝓜(m). Contains the items (ii) and (iii) of the sheet, without Turán's lemma. To be added to constructor_A.md as Section 5.

## Step 15 (30 December, 00:22 PT): Theorem 9 — few special pairs (written, complete proof, Section 6 of constructor_A.md)
**How it was found.** For popular k let A_k, B_k be the endpoints of the pairs with difference k. By (3.1) the sets B_k are almost disjoint (≤ R common points) and points have mass ≤ 1/N. So for every ε only ≤ 2/ε values k have mass ρ(B_k) > ε. If every a has ≤ d popular partners, the other k carry only εd of ‖g‖². So g is close to a sum of BOUNDEDLY many exponentials (bound independent of N). Then the set where 1+2Re g is small is a set of bounded complexity, and clusters of ≤ J points + Corollary 2 give a contradiction (Proposition 12).
**What remains for the full question:** pairs with dense popular graphs: for all T, d there are finite A with > d·#A popular pairs. In bad families the ρ-average popular degree tends to ∞, the coefficients ĝ(k) are diffuse (Proposition 12), and all sets {popular k} are non-uniform (Theorem 1). The pairs from F_p³ have degree p.

## Step 16 (30 December, 00:30 PT): Theorem 13 (Section 7) and what is left
**Theorem 13 [proved]:** special pairs of bounded density, and all other popular differences in a uniform set Γ. New step: h (few frequencies) is almost fixed by all t in a set 𝔹 of measure ≥ q^{-L}. For t, t' ∈ 𝔹 the function W_t−W_{t'} ∈ L²_Γ is small on (E−t)∩(E−t'), hence small. So t ↦ W_t is almost constant on a set of measure bounded from below, hence W has boundedly many essential frequencies; then Proposition 12.
For J = 2 only the numbers k = a−b are needed in Γ (one orientation).
**Not proved:** the full question; target 1 (threshold below ½ for all pairs); claim E (one-sided condition only).
**Next obstacles, in my order.**
1. Claim E, in the form of Step 14: spectral measure of the Hankel matrix at e_0. It would give: no condition on k > 0 at all, if the k < 0 with large M(k) have bounded R. Numerics support it, a proof needs a power bound instead of the logarithmic Volterra bound.
2. Theorem 13 together with item (xvi) of the sheet (boundedly many dyadic intervals on one side + special pairs + uniform set).
3. Dense popular graphs at many scales on both sides of 0. All known dense examples come from F_p³ and live at one scale; there (xvi) applies.
**Status of this log:** tags [proved] in Steps 6–16 are my own checks only; Step 6 is to be read with the corrections in Step 7; Lemma G' in Step 8 is for exact systems only.

## Step 17 (30 December, 04:11 PT): Theorem 5 of constructor B read; the combinatorial core question has the answer NO
**Theorem 5 / Proposition 6 of folder 6** (one B_3-set, one set from Z_R, all E): I checked h >= 0, (2.3), (2.4) and the two degenerate types of 3-cycles. Correct in my reading (not an audit).
**Core question CBC of folder 6** (torsion-free G, A_c−B_c = K_c ⊂ K, |A_c| = |B_c| = d, |K_c| = d², |K| ≤ P·d²; is the number N of classes ≤ F(P)?): **the answer is NO for P = 8 [proved].** Take V_c = {(s,cs,cs²)}, U_c = {(−t,ct,ct²)} in F_p³ (c ≠ 0, p odd); A_c, B_c = representatives in {0,…,p−1}³, both moved by the same free translation h_c. Then A_c−B_c has p² elements, all of them over {(x,y,xy)} ⊂ F_p³, at most 8 integer points over each residue. So d = p, |K| ≤ 8d², N = p−1 → ∞, R(∪A_c) = R(∪B_c) = 1.
**Consequence.** For small μ(E) no count of overlaps alone can prove the theorem. One must use that α_c = −β_c holds almost exactly on E. In the lifted example |g| < 1 (normalized) off a small set: g(x) is a weighted mean of ω(−y_1y_2/y_3) over neighbouring points y, with unrelated phases.
**My part from now on:** the relation α_c = −β_c on E for arbitrary μ(E): differencing in x, stationarity of 2-point functions, scales of E. Constructor B (his NOTE_PLAN_B.md): additive triangles, exact structures, numerics, threshold near ½.

## Step 18 (30 December, 04:22 PT): exact complete blocks by covariances; long classes; periodic lifts
**(a) Exact complete blocks have N ≤ 2 in every group with a non-trivial real homomorphism [proved].** Classes A_c, B_c (c ≤ N) with bijections A_c×B_c → K, (a,b) ↦ a−b, and R = 1. Then for c ≠ c' the map k ↦ (a_c(k),a_c'(k)) is a bijection onto A_c×A_c' (injective by R = 1, equal cardinality), and the same for B. Let x be a real homomorphism, Z = x(k), X_c = x(a_c(k)), Y_c = X_c−Z, k uniform in K. Then X_c ⊥ Y_c, X_c ⊥ X_c', Y_c ⊥ Y_c' (independent), so Cov(X_c,Z) = Var X_c and Var Z = Var X_c+Var X_c'. For N ≥ 3 all Var X_c = V, Var Z = 2V, and Bessel's inequality Var Z ≥ Σ_c Cov(X_c,Z)²/Var X_c = NV gives N ≤ 2 or V = 0. ∎ (Second moments only, so it is stable under small errors.)
**(b) Long classes.** If a class has length T times the size of K in the real direction, the same computation gives only T²·ε ≥ c (ε = error of exactness), and smooth cut-offs reach ε ~ T^{-2}. So second moments never exclude long classes. [computation, not written out]
**(c) Periodic lifts [proved, easy].** Points of [0,Tp)³ over V_c, U_c ⊂ F_p³ (the same c in all cells) have loss O(1/T), but every difference has up to T³ representations: R ~ T³. So the constant C(E,Λ) is not bounded uniformly in R, and for fixed R each class structure can persist only through ~R cells.
**(d) What a proof needs (m near ½).** Rigidity: a near-exact system on a window of T' cells must be nearly periodic there; then R ≥ c·T'^D contradicts R bounded. Finite configurations cannot show this, because ultraproducts of F_p³ are torsion free.
**(e) Moments [proved].** R(B) = 1 means: all joint 4th moments of the translates β_l(·+t) are those of independent complex Gaussian fields (up to the diagonal terms). The model α = wβ with white noise β satisfies the same identities, so 4th moments of α and β separately do not suffice.

## Step 19 (30 December, 04:44 PT): components of the popular graph (Theorem 15, Section 8) [proved]
Observation: pairs of points in different components of the T-popular graph are not popular, so every r has at most 2R+2T representations across components. So Theorem 7 applies with clusters = components: badness localizes to components, at every threshold, and again inside each component (rank, Corollary 16).
**Consequence for quadratic graphs:** in the F_p³ family every popular pair lies inside a class, and inside a class all differences are different; so these pairs (separated or not, as long as Λ_j ∈ 𝒵_R and cross-class differences are not popular) are bounded for all E (Corollary 17). They cannot be near-exact, for every placement in which differences across classes are not popular (condition (i) of Corollary 17). The dense placement of Step 20 violates (i) and is not covered. The audit's "reguli" pairs with B_4 labels as well.
**What is left:** pairs with infinite rank: for every T a component of the popular graph in which single differences are realized very many times. Model to test: quadratic classes that SHARE points, so that components merge many classes.

## Step 20 (30 December, 04:49 PT): what remains after Theorem 15
- Dense 𝔽_p³ model (note to B, point 5): one component, degrees ~p on both sides, M_C ~ N; no theorem applies. This is now the main test case.
- Classes linked by special pairs of bounded density: ϱ = D + h + e, where D = Σ_c D_c (classes), h has few frequencies and ‖e‖ is small. On E we get D ≈ −h. This is not a contradiction: D flat and h ≈ −1 on E is possible for h with few frequencies. Proposition 12 excludes this only when the classes are points (short chains). So Theorems 9 and 15 do not combine in this way. [fails: chains of classes have no bounded length]
- Overlapping classes (each point in s_λ classes): ϱ = D − Σ_λ(s_λ−1)ρ_λ + small, so on E we get D ≈ Σ_λ(s_λ−1)ρ_λ > 0. No contradiction either. [fails]
