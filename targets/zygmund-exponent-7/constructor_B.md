Curated by Paata Ivanisvili

# N133, constructor B: is β* < 2? Decision in a model, then transfer

Started: Tuesday 29 December 2026, 4:13 PM PT. **Status (8:04 PM PT, 29 December): COMPLETE. Answer: β* = 1.** (Independent check pending.)

> **Main result.** For every ε>0 there is C(ε) with log C(E,Λ) ≤ C(ε)·(R(Λ)/μ(E))^{1+ε} for all Λ⊂ℤ with 1 ≤ R(Λ)<∞ and all measurable E⊂𝕋, μ(E)>0. Hence β* = 1 (and log^s(1+1/|f|) is uniformly summable for every s<1; for s>1 it is not).
> Proof = Theorem LF1 (file `theorem_LF1_B.md`, complete) + Theorem R (file `part1_reduction_A.md` of constructor A, complete; I read it line by line and found no error).
> **Way to it:** first decision (model): losses at different scales are summable, Theorem M1 (Section 3); then separated scales on 𝕋, Theorem T (Section 5); then neighbouring scales for exponential sums, Section 6 and `theorem_LF1_B.md`.

## 0. Setting and notation

Λ ⊂ ℤ with R(Λ) = sup_{r≠0} #{(λ,λ') : λ−λ' = r} ≤ R. C(E,Λ) best constant in ‖f‖² ≤ C ∫_E|f|² for spec f ⊂ Λ.
Known: 1 ≤ β* ≤ 2, and log C ≤ C (R/μ) min{log 2K, R/μ} for unions of K arcs.

Model: compact abelian group G (dyadic group 𝔽_2^L, products of cyclic groups, 𝕋 itself), Λ ⊂ Ĝ with R(Λ) ≤ R, E a union of cylinders.

## 1. Ledger of statements

| statement | where | status |
|---|---|---|
| Theorem M1: multi-scale product model, log C ≤ C(R/φ+L)log(C/(ηφ)) | Section 3 | [proved] |
| Lemma 3.4: examples in 𝕋^L are examples in 𝕋 | Section 3.4 | [proved] |
| Theorem E: μ(E) ≥ 1/2 ⇒ log C ≤ C(1+R²μ(E^c)²) | Section 4.2 | [proved] |
| Theorem T: separated scales on 𝕋, arbitrary active arcs: log C ≤ C(R/μ_1+L log(2/μ_1)) | Section 5 | [proved] |
| Theorem S: many almost-periods | note 2.4 | [proved] |
| Lemma 2 of `theorem_LF1_B.md`: linear Remez inequality for solid exceptional sets | separate file | [proved] |
| **Theorem LF1**: n frequencies, |p| ≤ 1 on I off a set of density ρ ≤ 1/100 ⇒ log sup_{I/5}|p| ≤ C_ε n^ε(nρ+1) | separate file | [proved; independent check pending] |
| **β* = 1** | LF1 + Theorem R (constructor A) | [proved; independent check pending] |
| scheme of Section 6.0–6.1 (doubling) | Section 6 | superseded by the separate file, not used |

## 2. Log of ideas

### 2.1 (first notes) What the model has to contain [heuristic]
* A finite group such as 𝔽_2^L alone is useless: there trigonometric polynomials vanish on sets of positive measure, so C(E,Λ)=∞ already for a subgroup E and two characters that agree on it. The connectedness of 𝕋 (Turán) must stay. Right model: 𝕋^L (L independent scales, x ↦ (x,Qx,Q²x,…), Q→∞), Λ ⊂ ℤ^L with R(Λ) ≤ n, E ⊂ 𝕋^L a union of boxes of "polynomial" size. For fixed Λ, E and Q→∞ the constant in 𝕋^L is the limit of constants on 𝕋, so every example in 𝕋^L is an example on 𝕋.
* Normalisation: μ(E) ≥ 1/2, R(Λ) ≤ n (n plays the role of R/μ). Known: log C ≤ C·min{n·log K, n²}.
* "Irregular dust": L scales, in each cell of scale j a hole of relative size ρ, but only with probability p (active cells), pρ=1/n, L=n. The two known methods give exponents n^{1+a} (dust theorem) and n^{2−a} (median step) for p=n^{−a}; worst case p=ρ=n^{−1/2}, exponent n^{3/2}. This is the first set for which nothing better than 3/2 is known to me; both sides should be tested on it.
* A product f=∏f_j(x_j) over scales multiplies the losses, but R(Λ_1×Λ_2) ≥ |Λ_1|R(Λ_2): with R ≤ n only log n scales fit. An additive superposition Σκ_jf_j(x_j) does not multiply losses, because f_j is not small enough outside its own holes. So a counterexample needs a function that is "locally a product" with a spectrum of small multiplicity (many more than n frequencies).
### 2.2  Structured sets in 𝕋^L are harmless: exponent n·log(n·I(E)) [proof sketch, looks complete]
Let E ⊂ 𝕋^L, μ(E) ≥ 1/2, R(Λ) ≤ n, Λ ⊂ ℤ^L, f ∈ L²_Λ, ‖f‖_E = κ. If all shifts s ∈ [0,δ]^L satisfy |E∖(E−s)| ≤ 1/(8n) (say), then for every such s, by the exceptional subspace, Σ_{k≤4n'}a_k(s)f(x+ks) = O(nκ) in L²(𝕋^L), i.e. |q_s(e(λ·s))||c_λ| = O(nκ) (in ℓ²). For λ≠λ' and random s, P(|(λ−λ')·s| ≤ e^{−u}) ≤ e^{−u}/δ. Hence with u ~ log(n/δ) at most n coefficients c_λ exceed κe^{Cnu}; Turán for these n frequencies on E gives log C(E,Λ) ≤ C n log(n/δ), **independently of L**. For δ one can take 1/(n·I(E)), I(E) = total ℓ¹-influence of E. So a bad set must have total influence ≥ exp(n^ε): it has to look like a parity function/random set at many scales, but it must still have large Fourier coefficients on Λ−Λ (otherwise there is no exceptional subspace).
* Fully random irregular dust (active cells chosen independently): by the L⁴-type/random-matrix heuristics no Λ with R ≤ n has an exceptional subspace on it, so it is *not* bad [heuristic].
### 2.3 Normal form for small holes ("P∞") [heuristic]
Take |E^c| = |H| = K/n with K fixed, n → ∞. Then dim(exceptional) ≤ CK, and Nazarov's iteration gives A(K) ≤ CK² for the logarithmic loss. Question P∞: is A(K) ~ K or ~ K²? For Λ of measure one (Λ = Σ ⊂ ℝ, |Σ| = 1) Nazarov's |S||Σ|-theorem gives A(K) ≤ CK. Any example with A(K) ≥ K^{1+c}, all n, gives β* ≥ 1+c (put K = n/2).
### 2.4  Theorem S (large set of almost-periods) [proved; corrected at 8:04 PM PT: the first version had the wrong set S_E]
Let μ=μ(E), n=R/μ, m=⌈8n⌉+1, S_E := {t ∈ 𝕋 : |∩_{0≤k≤m}(E−kt)| ≥ μ/2}. Then log C(E,Λ) ≤ C n log(Cn/(μ|S_E|)) for every E with |S_E|>0 and every Λ with R(Λ) ≤ R. (For instance S_E contains all t with |E∖(E−t)| ≤ cμ/n², because k-fold shifts lose at most k times as much.)
*Proof.* Let ‖f‖=1, κ²=∫_E|f|², c_λ=f^(λ), u=log(4(m+1)²/|S_E|). For t∈S_E and E'=∩(E−kt) the exceptional subspace has dimension ≤ 4R/|E'| ≤ 8n < m+1. So there is a unit vector a∈ℂ^{m+1} with ‖Σa_kf(·+kt)‖² ≤ (2/|E'|)∫_{E'}|Σa_kf(x+kt)|² ≤ (4/μ)(m+1)κ², that is
Σ|c_λ|²|q_t(e(λt))|² ≤ (4/μ)(m+1)κ², q_t(z)=Σa_kz^k. By Cartan's lemma (zeros of modulus >2 are harmless) |q_t| ≥ e^{−m(u+C)} on 𝕋 outside of at most m arcs of total length ≤ e^{−u}. So with Λ_t={λ: e(λt) in one of these arcs}: Σ_{λ∉Λ_t}|c_λ|² ≤ ε:=C(n/μ)κ²e^{2m(u+C)}.
For m+1 different integers the set of the t for which two of the numbers e(λ_it) lie in an arc of length e^{−u} has measure ≤ (m+1)²e^{−u} ≤ |S_E|/4; for the other t∈S_E they are not all in Λ_t. Order the |c_λ| decreasingly. If |c_λ|²>ε for m+1 frequencies, they would be in Λ_t for all t∈S_E: impossible. So all but m frequencies
have |c_λ|² ≤ ε. Let θ be the total mass of these others. If θ>8(m+1)²ε, choose λ_0,…,λ_m independently with the probabilities |c_λ|²/θ: they are different with probability ≥7/8, and for every t∈S_E they are all in Λ_t with probability ≥7/8. By Fubini's theorem some tuple of different frequencies lies in Λ_t for at least
half of the t∈S_E: impossible. So θ ≤ 8(m+1)²ε, and Turán's lemma for the m large coefficients on E gives 1 ≤ (C/μ)^{2m}(κ²+θ)+θ. ∎
(Contains: K arcs, periodic Swiss cheese, all "smooth" E ⊂ 𝕋^L in the lacunary model, uniformly in L.)
### 2.5 Rank bookkeeping for the critical set p = 1/n, ρ = 1/2, L ~ n scales [heuristic, promising]
Let r_i = dimension (up to the current error) of span{f(·+s): 0≤s≤δ_i}. Shifts s_k may be chosen tree-like; if N_i is the number of different level-i cells met by the s_k, the loss of measure in ∩(E−s_k) is Σ_i N_i|H_i|, so relations hold at the *finest* error as long as Σ_iN_i|H_i| ≤ 1/10. If r_i ≥ C(i−j), the levels j…i can be treated in one step (cost e^{Cn}); if r_i is small, one level costs only e^{Cr_i log n}. Balance r ~ √n: total exponent n^{3/2} instead of n². This suggests β* ≤ 3/2 at least for this class; whether tree bookkeeping gives 1+ε is the question.
### 2.6 (5:04 PM) KEY OBSERVATION for one level: the price n is NOT paid at every level [proved in the level model, see below]
Model: X×Y, X = coarser variables, Y = finer variables (𝕋 or 𝕋^l); f(x,y)=Σ_b g_b(x)e(b·y), g_b ∈ L²_{Λ_b}(X), Λ_b = slices of Λ, and Σ_b R_r(Λ_b) ≤ n for every r≠0. Level set: E' = (E*×Y)∖H', |H'_x| ≤ c/n for x ∈ E*, |E*| ≥ 1/2.
 (i) Σ_b dim V_b ≤ Cn, V_b = exceptional space of Λ_b on E* (additivity over the slices!).
 (ii) Let B_0 = {b : C(E*,Λ_b) ≥ C_2}. If |B_0| ≤ n/1000 there is **no loss**: ∫_{E*×Y}|f|² ≤ (4/3)∫_{E'}|f|². (B_0-part: for each x only n/1000 frequencies in y, so |H'_x| ≤ c/n is invisible; rest: ‖P_ΛH'P_Λ‖ ≤ C(n|H'|)^{1/2} and ‖g_b‖² ≤ C_2∫_{E*}|g_b|².)
 (iii) If active cells D have |D| ≤ 1/2 and holes are D×I, |I| ≤ 1/2: g_b is small on E*∖D for every b; b's with C(E*∖D,Λ_b) ≥ e^{k} are few, the others cost e^{k}; Turán in y for the few. If "dim V_b ≤ d ⇒ log C ≤ d^β" were available, one level would cost only n^{β/(1+β)} instead of n, total n^{(2β+1)/(β+1)} for n levels; fixed point β = (1+√5)/2.
Weak point: C(E*,Λ_b) is controlled by R(Λ_b)=sup_r R_r(Λ_b), which is not additive in b (only R_r for fixed r and dim V for a fixed set are).
### 2.7 (5:06 PM) DECISION IN THE MODEL: losses are SUMMABLE, exponent 1. Potential = number of exceptional eigenvalues [proof below, to be checked line by line]
Level model: 𝕋^L ∋ x=(x_1,…,x_L), x_1 coarsest. Holes H_i = {x : x'=(x_1..x_{i−1}) ∈ D_i, x_i ∈ I_i(x')}, D_i ⊂ 𝕋^{i−1} **arbitrary**, |I_i(x')| ≤ 1/2, E_i = 𝕋^i ∖ ∪_{j≤i}H_j, E=E_L. R(Λ) ≤ n, Λ ⊂ ℤ^L.
Potential: N(F,Λ';θ) = number of eigenvalues ≤ θ of P_{Λ'}χ_F P_{Λ'}. Facts: (N1) N(F,Λ;1/8) ≤ Cn if |F| ≥ 1/4. (N2) F ⊂ F₁×𝕋 ⇒ N(F,Λ;θ) ≥ N(F₁×𝕋,Λ;θ) = Σ_b N(F₁,Λ_b;θ) (slices Λ_b={λ':(λ',b)∈Λ}).
One level (i): let F_{i−1} ⊂ E_{i−1}∖D_i, f=Σ_b g_b(x')e(bx_i) ∈ L²(𝕋^i), κ²=∫_{E_i}|f|². Call b good if N(F_{i−1},Λ_b;θ)=0. On F_{i−1}×𝕋 ⊂ E_i the y-frequencies are orthogonal, so Σ_{b good}‖g_b‖² ≤ θ^{-1}κ²: the good part is filled for free (factor C). The bad part has B_i frequencies in x_i: Turán for every x' ∈ E_{i−1} costs C^{B_i}. So ∫_{E_{i−1}×𝕋}|f|² ≤ C·C^{B_i}κ².
Going down the tree of slices (Λ→Λ_b→Λ_{b,b'}→…), N drops by at least B_i−1 at level i (N2). Hence Σ_i (B_i−1) ≤ Cn along every branch and **log C(E,Λ) ≤ C(n+L)** if F_i can be chosen with |F_L| ≥ 1/4, F_i ⊂ F_{i−1}×𝕋, i.e. if Σ_i|D_i| ≤ 1/4: no structure of D_i is used.
Small relative holes (|I_i| ≤ ρ_i, |D_i| = p_i, Σp_iρ_i ≤ C log n but Σp_i large): Turán costs only C^{B_iρ_i log n}; treat each dyadic type (p,ρ) separately, group its levels into blocks with Σp_i ≤ 1/8, restart the potential in each block: total n·log^C n when p_iρ_i ≥ 1/n.
Conclusion: in the model the answer is β*=1; the n² of Nazarov's iteration is an artefact (it pays for all n directions at every level, while a direction can be used only once per block). NEXT: (a) L ≫ n tiny levels, (b) transfer to arbitrary E ⊂ 𝕋.
### 2.8 (5:11 PM) Model theorem M1 re-checked line by line [proved]
Checked: slices satisfy Σ_bR_r(Λ_b) ≤ R_r(Λ); N(F₁×𝕋,Λ;θ)=Σ_bN(F₁,Λ_b;θ); F_i := {x ∈ 𝕋^i : (x_1..x_{j−1}) ∉ D_j for all j ≤ i+1} satisfies F_i ⊂ F_{i−1}×𝕋, F_{i−1} ⊂ E_{i−1}∖D_i, |F_L| ≥ 1−Σ|D_j|; Turán (L² form) in the single variable x_i for the B_i bad frequencies. Result: **Σ|D_j| ≤ 3/4, |I_j| ≤ 1/2 ⇒ log C(E,Λ) ≤ C(n+L)**, all Λ ⊂ ℤ^L with R(Λ) ≤ n, D_j arbitrary measurable.
### 2.9 Transfer to 𝕋: the difficulties [heuristic]
(T1) windows of frequencies J_b=[b,b+1)/δ replace slices; separation of windows on an interval of length Kδ is exact up to e^{−K^{1−ε}}; so on {x : [x−Kδ,x+Kδ] ⊂ E_i}, K=n^3, there is no leakage problem (a priori ‖f‖ ≤ e^{Cn²}κ).
(T2) scales that are NOT separated: B bad windows of length 1/δ are B-dimensional only on intervals shorter than C^{−B}δ. Amortised cost: a range of log-length ~B costs C^B, i.e. O(1) per dyadic scale plus the increments of B.
(T3) scales that are separated by huge ratios: potential argument of 2.7, path by path.
(T4) Simple remark: Turán with a removed set of relative size ρ costs only e^{Cρlog(1/ρ)·m}; so a block of scales with total active measure ≤ 1/8 and relative hole size ρ is filled in one step with cost nρ log n, gain ~ρ if all scales have the same type. What remains is the *mixture* of types (dust p=1, ρ=1/n interlaced with p=1/n, ρ=1/2): there the potential is really needed.
### 2.10 (5:18 PM) Why one level is cheap: use steps LONGER than the active cell [proved for one hole set; heuristic as a scheme]
If H = E^c near y has density ≤ c/n in the window [y−r,y+r] and relations hold for all progressions ks, 0≤k≤n, s ≤ r/n, then for most s the points y+ks (k≠0) are in E, and the relation solved for the largest coefficient a_{k0} gives |f(y)| ≤ n^C κ. So holes of total density ≤ c/n cost only n^C, whatever their local density at finer scales (p=1/n, ρ=1/2 is as cheap as dust!). Expensive are only "boundary type" extensions: a clean interval J (density of H ≤ c/n inside) next to a region where H has density θ ≫ 1/n at the scale |J|.
Dichotomy for a step (E = union of clean intervals, clean radius r(z)): 
 – two clean windows of comparable length r at distance ≤ C₂r, with |H|=θr between them: cost n^{C(θn+1)}, gain θr (inequality (fill) of the sheet): balanced, gives n^{1+o(1)};
 – neighbours with θ ≥ n^{−1+ε}: cost C^n, gain ≥ n^{−1+ε}: gives n^{2−ε};
 – remaining case: hierarchical sets, each clean interval has only much shorter (or much longer) clean neighbours; needs the local statement (LF'): f = n-term exponential sum on a window, |f| ≤ 1 off a set of density ρ ⇒ |f| ≤ exp(n^{o(1)}(ρn+1)) in the middle; any bound exp(n^{1−c'}) for ρ ≤ n^{−1+c} already gives β* < 2.
(LF' was isolated independently by constructor A.)
### 2.11 (5:24 PM) PLAN FOR 𝕋: β* ≤ 3/2 by a one-scale lemma + level sets [scheme complete on paper, details to be written]
Level sets: E={|f| ≤ κ}, ℓ=log(|f|/κ), H={ℓ>0}, A_g={0<ℓ≤g}. Suppose the step fails: (Γ) |A_g| ≤ g|E|/(Γn) for all g ∈ [K, C₁n]. Typical z ∈ E: density of A_g at every scale around z is ≤ λg/(Γn), λ=C log n.
(a) Relations for n shifts hold in a range r_0 (median of the clean radius r(z)). By Turán (heights ≤ C₂n when the density of H is ≤ 1/2) the density of H around typical z cannot reach [2C₁λ/Γ, 1/2]; so it is ≤ θ_0 = 2C₁λ/Γ at all scales ≤ r_0.
(b) ONE-SCALE LEMMA (OS). Let L=c/θ, q=C n/L, and let blocks of length d placed at random at scale r_0 (around y and around most z ∈ E) meet the non-negligible part of H with probability ≤ θ. Then gaps of length ≤ d/C with clean sides have height ≤ C(nθ+log n).
 *Proof idea (exchangeability of fresh dimensions):* K_t = covariance of {f(·+t+js): j ≤ 2q}; for random t_1..t_{L+1}, Σ_l tr[(ΣK_{t_i}+λ)^{-1}K_{t_l}] ≤ (number of exceptional directions) ≤ Cn, so a new location t brings on average only Cn/L ≤ q/4 fresh directions: there is a relation Σ_j a_j f(·+t+js) = (combination with ℓ²-norm ≤ 2 of the values at the locations t_1..t_L) + O(κ). So near y the function satisfies a recurrence of order q ≪ n with a small right-hand side.
(c) Let d' = smallest length of a gap (near typical z) which has height > g_0 = C nθ_0. Then (OS) with d ~ Cd' gives height ≤ g_0: contradiction, provided the low part (heights ≤ g_0, density ≤ λg_0/(Γn) ~ λ²/Γ²) is negligible for n-point configurations: λ²/Γ² ≪ 1/n. So Γ ~ √n·polylog is allowed: every step has cost/gain ≤ n^{3/2+o(1)}, i.e. **β* ≤ 3/2**.
Improvement to 1 needs the multi-scale version (heights added scale by scale with the local density of that scale), = line of constructor A.
### 2.12 Key lemma of the plan [proved, short]: fresh directions
Blocks b=(b_0..b_m) ∈ 𝕋^{m+1}, A_b a = Σ_j a_j f(·+b_j). Let b¹,…,b^{L+1} be i.i.d. blocks, P=(L+1)(m+1), Σ=Σ_l A_{b^l}A_{b^l}^*. If E'={z : z+b^l_j ∈ E ∀ l,j} has |E'| ≥ μ/8 and |f| ≤ κ on E, then Σ has at most n=32R/μ eigenvalues > λ_0=16Pκ²/μ; with λ=Pλ_0: tr[(Σ+λ)^{-1}Σ] ≤ n+1. By symmetry the new block b=b^{L+1} has E tr[(Σ+λ)^{-1}A_bA_b^*; good] ≤ (n+1)/(L+1). If m+1 ≥ 32(n+1)/(L+1), then with probability ≥ 1/2 there is a unit vector a with
 Σ_j a_j f(z+b_j) = Σ_{l≤L,j} c_{l,j} f(z+b^l_j) + √λ e(z), |c| ≤ 1, ‖e‖_{L²(𝕋)} ≤ 1.
So at a new location f satisfies a relation of order m ~ Cn/L ≪ n whose right-hand side only contains values at the other L locations.
### 2.13 The point that needed care: many scales, each used on a tiny part of 𝕋 [idea, looks fine]
The error √λe is small only in L²(𝕋); on a class of places of measure < e^{−g} it may be useless. Remedy: the fresh rank r(s) of a block of diameter s is nondecreasing in s and ≤ q=Cn/L. On an interval [s_a,s_b] of scales where r is constant, f(y) can be extrapolated from y−s+σ_k (σ_k ∈ [0,s_a] a max-volume basis) with ONE distribution of s ∈ [0,s_b] for all scales in between, so the errors of all these classes add up to ≤ one L² norm: heights there are ≤ n^C. There are only ≤ q jumps; a jump scale carries measure ≥ e^{−g_0/4} or is negligible.

## 3. The model theorem [proved]
### 3.1 Model
Points x=(x_1,…,x_L) ∈ 𝕋^L, x_1 coarsest. Top set: an arc J⊂𝕋, |J|=μ_1 (J=𝕋 allowed). For 2≤i≤L let D_i ⊂ J×𝕋^{i−2} be measurable ("active cells at level i") and for x'∈D_i let I_i(x') ⊂ 𝕋, |I_i(x')| ≤ 1−η (jointly measurable, 0<η≤1/2). Holes H_i={x : (x_1..x_{i−1})∈D_i, x_i∈I_i(x_1..x_{i−1})}; E_i={x∈𝕋^i : x_1∈J, x∉H_j ∀ 2≤j≤i}; E=E_L, E_1=J. Nothing is assumed about D_i, I_i except measurability (irregular dust, clustered or not, any positions).
Coarse sets: F_i={x∈𝕋^i : x_1∈J, (x_1..x_{j−1})∉D_j ∀ 2≤j≤min(i+1,L)}. Then F_i⊂F_{i−1}×𝕋 and F_{i−1}×𝕋⊂E_i (no prefix of a point of F_{i−1}×𝕋 lies in D_j, j≤i). φ:=|F_L| ≥ μ_1−Σ_i|D_i|.
Λ⊂ℤ^L with R(Λ)≤R (R≥1). For Λ'⊂ℤ^i, b∈ℤ: Λ'_b={λ'∈ℤ^{i−1}:(λ',b)∈Λ'}; R(Λ'_b)≤R(Λ').
**Theorem M1.** If φ>0: log C(E,Λ) ≤ C(R/φ + L)·log(C/(ηφ)). In particular, if Σ_i|D_i| ≤ μ_1/2 and all |I_i|≤1/2, then log C(E,Λ) ≤ C(R/μ(E) + L)·log(C/μ(E)) (note φ ≤ μ(E) ≤ μ_1 ≤ 2φ), and for J=𝕋: log C(E,Λ) ≤ C(R+L).
So in the model the exponent of 1/μ is 1 (up to a logarithm), and the losses of the L levels ADD: O(1) per level plus a total of O(R/μ).
### 3.2 Potential
For F⊂𝕋^i, Λ'⊂ℤ^i, θ>0: N(F,Λ';θ):=sup{dim W : W⊂L²_{Λ'}, ∫_F|g|²≤θ‖g‖² for all g∈W} (= dim of the spectral subspace of T=P_{Λ'}χ_FP_{Λ'} for [0,θ]).
(N1) θ≤|F|/2 ⇒ N(F,Λ';θ) ≤ 4R(Λ')/|F|. [In the basis of exponentials T=|F|·1+T_0 with ‖T_0‖²_{HS}=Σ_{λ≠λ'}|χ̂_F(λ−λ')|² ≤ R(Λ')Σ_{r≠0}|χ̂_F(r)|² ≤ R(Λ')|F|; T_0 is compact and has at most ‖T_0‖²_{HS}/(|F|/2)² eigenvalues ≤ −|F|/2.]
(N2) F⊂F' ⇒ N(F,Λ';θ) ≥ N(F',Λ';θ) (same W). For G⊂𝕋^{i−1}: N(G×𝕋,Λ';θ) ≥ Σ_bN(G,Λ'_b;θ): take W=⊕_bW_b⊗e(bx_i); the summands are orthogonal in L²(𝕋^i) and in L²(G×𝕋). Hence, as F_i⊂F_{i−1}×𝕋,
 (*) Σ_b N(F_{i−1},Λ'_b;θ) ≤ N(F_i,Λ';θ).
(N3) L² Turán: if q has m real frequencies, G⊂S (interval), |G|≥η|S|, then ∫_S|q|² ≤ (A/η)^{2m}∫_G|q|² (Nazarov 1993, Thm 1.5, applied to {|q|²≤(2/|G|)∫_G|q|²}).
(N4) One arc: log C(J,Λ') ≤ C·max(1,R(Λ'))/|J| (Mandelbrojt; sheet, theorem on unions of arcs with K=1); so a(1,Λ') ≤ exp(CR/μ_1) for R≥1.
### 3.3 Proof
Let θ=φ/2, K=8/θ, a(i,Λ')=C(E_i,Λ') for Λ'⊂ℤ^i with R(Λ')≤R, a_1=exp(CR/μ_1). Claim: a(i,Λ') ≤ a_1K^{i−1}(A/η)^{2(N(F_i,Λ';θ)+i−1)}. i=1: (N4).
Step i≥2. Let g∈L²_{Λ'}(𝕋^i), κ²=∫_{E_i}|g|², g=Σ_bg_b(x')e(bx_i), g_b∈L²_{Λ'_b}. Call b good if N(F_{i−1},Λ'_b;θ)=0, else bad; B=#bad ≤ N(F_i,Λ';θ) < ∞ by (*), (N1) and |F_i|≥|F_L|=φ.
(1) F_{i−1}×𝕋⊂E_i and orthogonality in x_i give Σ_b∫_{F_{i−1}}|g_b|² ≤ κ²; for good b with g_b≠0, ∫_{F_{i−1}}|g_b|²>θ‖g_b‖². So h:=Σ_{good}g_be(bx_i) satisfies ‖h‖² ≤ κ²/θ: *the good slices are filled for free*.
(2) q:=g−h=Σ_{bad}g_be(bx_i). For x'∈E_{i−1} the fibre {t:(x',t)∈E_i} has measure ≥η (it is 𝕋, or 𝕋∖I_i(x') if x'∈D_i). By (N3) for the B-term sum q(x',·): ∫_𝕋|q(x',t)|²dt ≤ 2(A/η)^{2B}(∫_{fibre}|g|²dt+∫_𝕋|h|²dt); integrate over E_{i−1}: ∫_{E_{i−1}×𝕋}|q|² ≤ 2(A/η)^{2B}(1+1/θ)κ² ≤ (4/θ)(A/η)^{2B}κ².
(3) ‖q‖²=Σ_{bad}‖g_b‖² ≤ max_{bad}a(i−1,Λ'_b)·Σ_{bad}∫_{E_{i−1}}|g_b|² ≤ max_{bad}a(i−1,Λ'_b)·∫_{E_{i−1}×𝕋}|q|².
Since a≥1 for nonempty spectra, a(i,Λ') ≤ (8/θ)(A/η)^{2B}max_{bad}a(i−1,Λ'_b) if B≥1, and a(i,Λ') ≤ 1/θ if B=0. By (*), for a bad b: N(F_{i−1},Λ'_b;θ) ≤ N(F_i,Λ';θ)−(B−1), because each of the other B−1 bad slices contributes at least 1. Inserting the induction hypothesis, the exponents B and −(B−1) cancel up to 1, and the claim follows. For i=L, (N1) gives N(F_L,Λ;φ/2) ≤ 4R/φ. ∎
*Remark.* The price of a level is C^{B_i}, B_i = number of frequency slices with exceptional directions on the coarse set F_{i−1}; the other slices are filled for free. Along a branch ΣB_i ≤ (number of exceptional eigenvalues of the final coarse set) + L: a direction is paid for once, at the level where it is used, not at every level.

### 3.4 From the model to 𝕋: lower bounds [proved]
**Lemma 3.4.** Let Λ⊂ℤ^L be finite and E⊂𝕋^L with null boundary. Put π_Q(λ)=Σ_iλ_iQ^{i−1}, Λ_Q=π_Q(Λ), E_Q={x∈𝕋 : (x,Qx,…,Q^{L−1}x)∈E}. Then for Q≥Q(Λ,E): R(Λ_Q)=R(Λ), and as Q→∞ μ(E_Q)→μ(E), C(E_Q,Λ_Q)→C(E,Λ).
*Proof.* If Q>4max{|r|_∞ : r∈Λ−Λ}, base-Q digits are unique, so π_Q is injective on Λ−Λ; hence R(Λ_Q)=R(Λ) and f_Q(x):=f(x,Qx,…)=Σc_λe(π_Q(λ)x) has ‖f_Q‖=‖f‖. For every trigonometric polynomial G on 𝕋^L, ∫_𝕋G(x,Qx,…)dx=∫G for Q large (π_Q(k)≠0 for the finitely many k≠0 in spec G); by sandwiching this limit holds for Riemann integrable G, in particular for χ_E|f|², uniformly for c in the unit sphere of ℂ^Λ (finite-dimensional, |f|² equicontinuous in c). So min_{|c|=1}∫_{E_Q}|f_Q|² → min_{|c|=1}∫_E|f|². ∎
**Consequence.** Every lower bound in the model is a lower bound on 𝕋. By M1 no set with separated scales of the type of 3.1 (arbitrary irregular active cells, L ≤ R/μ levels, total active measure ≤ μ_1/2, holes of relative size ≤ 1/2) can give an exponent > 1 (up to log). A counterexample to β*=1 must use structures at *neighbouring* (non-separated) scales, or fibres that are active almost everywhere (dust; there the dust theorem of the sheet applies on 𝕋).

## FIRST DECISION (6:05 PM PT, 29 December)
In the model the losses at different scales are **summable** and the right exponent is 1. Reason: a potential, the number N(F,Λ;θ) of exceptional eigenvalues of the coarse set, which is (i) ≤ CR/μ, (ii) monotone in the set, (iii) additive over the frequency slices at the current scale; each slice with exceptional directions costs a factor C once and then uses up its share of the potential. Nazarov's n² comes from charging all n directions at every step. So the counterexample side is closed for separated scales; my line is now the transfer of the potential argument to 𝕋 (separated scales first, then general sets), aiming at least at β* < 2.

## 4. Work after the first decision
### 4.1 Numerical check of the local statement (LF') of constructor A [numerical]
`code_B/lf_test.py` (n=32 real frequencies, W'=[−½,½], 5W'; maximise ∫_{W'}|f|²/∫_{5W'∖H}|f|² over f and over H with density ρ, alternating maximisation): log-ratio/(nρ) for nρ=3.2: periodic set 1.8, tight cluster (polynomial-like) 3.1, two scales 0.45, three scales 0.17, five scales 2^5: −0.09, random frequencies 0.02–0.5, squares −0.16. So the worst case is ONE scale (gain ≈ e^{c·nρ}); spreading the frequencies over several scales makes the gain smaller, not larger. This agrees with the model theorem and gives no sign of a counterexample to β*=1 at the local level. *Limits of the test:* one value n=32, one random sample, 3 starting positions, and alternating maximisation only finds local maxima, so the numbers are lower bounds for the true extremal ratios: evidence, not proof.

### 4.2 Sets of nearly full measure: exponent (R|E^c|)² [proved]
**Theorem E.** There is an absolute C such that for all Λ⊂ℤ with R(Λ)≤R, R≥1, and all measurable E⊂𝕋 with |E|≥1/2: log C(E,Λ) ≤ C(1 + R²|E^c|²).
(The power-2 theorem of the sheet, (eq. two), gives only CR² here. For |E^c| ≤ 1/(64R) the constant is ≤ 2.)
*Proof.* Notation of the sheet: ω_F(s)=|F∖(F−s)|=|(F^c−s)∖F^c|. Exceptional directions: for |F|≥1/4, T=P_Λχ_FP_Λ=|F|+T_0 with ‖T_0‖²_{HS} ≤ RΣ_{r≠0}|χ̂_F(r)|² ≤ R|F||F^c|, so
 (a) the spectral space V_F={eigenvalues ≤|F|/2} has dim V_F ≤ 4R|F^c|/|F| ≤ 16R|F^c|.
If |E^c| ≤ 1/(64R): ∫_{E^c}|g|² ≤ (|E^c|+(R|E^c|)^{1/2})‖g‖² ≤ ¼‖g‖², so C(E,Λ) ≤ 4/3.
Otherwise iterate. Let F⊃E, σ=|F^c| ∈ (1/(64R), 1/2], n=⌈32Rσ⌉ (≥1), I=∫_F|f|². Let δ∈(0,1] be the largest number with ω_F ≤ σ/(8(n+1)) on [0,δ]; then ω_F ≤ σ/(2(n+1)) on [0,4δ]. For s_0..s_n∈[0,4δ], F'=∩_k(F−s_k) has |F'^c| ≤ σ+Σ_kω_F(s_k) ≤ (3/2)σ, hence |F'| ≥ 1/4 and dim V_{F'} ≤ 24Rσ ≤ n by (a). So there is a unit a∈ℂ^{n+1} with g=Σa_kf(·+s_k) ⊥ V_{F'} and ‖g‖² ≤ (2/|F'|)∫_{F'}|g|² ≤ 8(n+1)I=:κ². This is the hypothesis of Step 1 of the sheet (local estimate (eq. local)), which gives ∫_U|f|² ≤ C^n(I+κ²) for U=union of all arcs of length ≤δ that lie at least half in F. If δ=1, ∫_0^1ω_F=|F||F^c| ≥ σ/2 contradicts ω_F ≤ σ/16; so δ<1, ω_F(δ)=σ/(8(n+1)), and the covering argument of Step 2 of the sheet gives |U∖F| ≥ ω_F(δ)/21 ≥ σ/(168(n+1)). Replace F by F∪U: σ decreases by a factor 1−c/(n+1), I grows by a factor ≤ C^{n+1}. While σ∈(2^{−j−1}|E^c|, 2^{−j}|E^c|] there are ≤ C(n_j+1) steps, n_j ≤ C(1+R2^{−j}|E^c|), costing C^{C(n_j+1)²} in total; the sum over j of (n_j+1)² is ≤ C(1+R²|E^c|²) (for the j with R2^{−j}|E^c| ≤ 1 there are O(log(2+R|E^c|)) terms, each O(1)). The iteration stops when σ ≤ 1/(64R). ∎
*Use.* It is the global version of the local bound exp(polylog·(nρ+1)²) on which a bound β*≤3/2 can be based (density ρ of holes, n=R/μ frequencies); the point that remains there is localisation to windows with clusters of frequencies.

### 4.3 (6:35 PM) TRANSFER OF THE MODEL TO 𝕋 FOR SEPARATED SCALES: Theorem T [proof complete on paper; written out in Section 5]
Class: arc J, |J|=μ_1; scales s_1>…>s_L, s_{i+1} ≤ s_i/Q, s_1 ≤ μ_1/Q; active sets D_i⊂J = unions of arcs of length ≥Qs_i (arbitrary positions, any clustering), Σ|D_i| ≤ μ_1/2; holes H_i⊂D_i with |H_i∩I| ≤ |I|/4 for every arc I⊂D_i of length s_i; for i<L, H_i is a union of arcs of length ≥Qs_{i+1} (H_L arbitrary measurable). E=J∖∪H_i.
**Theorem T.** If Q ≥ exp(C(R/μ_1)²), then log C(E,Λ) ≤ C(R/μ(E) + L·log(C/μ(E))) for all Λ with R(Λ)≤R.
So for L ≤ R/μ levels (the critical irregular block dust: active measure ~μ/L at each of L~R/μ levels, holes of relative size ≤1/4) the exponent of 1/μ is 1 up to a logarithm; the known results give only (R/μ)² for this class.
Proof idea = model theorem: slices → smooth frequency windows of width 1/r_i, r_i=Q^{1/3}s_i; coarse sets F_i = points of J far from D_1..D_{i+1}; good windows are controlled on F_{i−1} (localised almost orthogonality, Gevrey tails absorbed by the a priori bound e^{C(R/μ)²}); the B bad windows give relations of ORDER B between shifts ≤4s_i (the windows are frozen on these shifts up to Q^{−1/3}), so Step 1 of the sheet fills H_i at cost C^B; then recursion into each bad window separately; the potential N(F_i,·;θ) drops by ≥ (B−3)/2.

## 5. Theorem T: separated scales on 𝕋 [proved]
### 5.1 Statement
R≥1; J⊂𝕋 a closed arc, |J|=μ_1 (J=𝕋 allowed, then ∂J=∅); L≥1, Q≥2; scales s_1>…>s_L>0, Qs_1≤μ_1, Qs_{i+1}≤s_i. For 1≤i≤L: D_i⊂J is a finite union of disjoint closed arcs ("blocks") of length ≥Qs_i, and H_i⊂D_i is measurable with
(H1) |H_i∩I| ≤ |I|/4 for every arc I⊂D_i of length s_i; (H2) if i<L, H_i is a finite union of disjoint arcs of length ≥Qs_{i+1}; (H3) Σ_i|D_i| ≤ μ_1/2.
E:=J∖∪_iH_i (so μ_1/2 ≤ |E| ≤ μ_1). Nothing is assumed on the positions of the blocks and holes.
**Theorem T.** There is an absolute constant C_0 such that, if Q ≥ exp(C_0(R/μ_1)²), then log C(E,Λ) ≤ C_0(R/μ_1 + L·log(2/μ_1)) for all Λ⊂ℤ with R(Λ)≤R.
Used from the sheet: (S1) log C(F,Λ) ≤ CR²/|F|² for all F; (S2) log C(F,Λ) ≤ CR/|F| if F is an arc; (S3) Step 1, the local estimate: *if every family of m+1 shifts s_0..s_m∈[0,4δ] admits a unit a with ‖Σa_kf(·+s_k)‖≤κ', and arcs I_l, |I_l|≤δ, |I_l∩F|≥½|I_l|, cover almost no point more than twice, then ∫_{∪I_l}|f|² ≤ C^m(∫_F|f|²+κ'²)* (m≥1 arbitrary: the cost is the order of the relations).
Put n=R/μ_1 (≥1, and μ_1≥1/n), r_i=Q^{1/3}s_i. C, c>0 are absolute; C_0 is chosen last. If L ≥ C_1n² (C_1 from 5.4) the theorem follows from (S1); so let L ≤ C_1n².
### 5.2 Two lemmas
S^{(a)} denotes the closed a-neighbourhood of S. Fix Φ:ℝ→[0,1] in the Gevrey class of order 3/2, supp Φ⊂[−2/3,2/3], Σ_{b∈ℤ}Φ(t−b)=1, so |Φ^∨(u)| ≤ Ce^{−2c|u|^{1/2}}; and k=|γ^|²/∫|γ^|² with 0≤γ≠0 of the same class, supp γ⊂[−½,½]: k≥0, ∫k=1, supp k^⊂[−1,1], k(x) ≤ Ce^{−2c|x|^{1/2}}. For r>0 and g∈L²(𝕋) let g_b=Σ_λΦ(rλ−b)ĝ(λ)e_λ. Then g=Σ_bg_b; as at most two Φ(rλ−b) are ≠0, ‖Σ_{b∈𝔅}g_b‖² ≤ 2Σ_{b∈𝔅}‖g_b‖².
**Lemma 5.1.** For S⊂𝕋 measurable and T≥1: Σ_b∫_S|g_b|² ≤ C∫_{S^{(rT)}}|g|² + Ce^{−cT^{1/2}}‖g‖².
*Proof.* g_b(x)=∫_ℝg(x−ru)Φ^∨(u)e(bu)du. By Parseval for the 1-periodisation in u and Cauchy–Schwarz, Σ_b|g_b(x)|² = ∫_0^1|Σ_mg(x−r(u+m))Φ^∨(u+m)|²du ≤ C∫_ℝ|g(x−ru)|²e^{−2c|u|^{1/2}}du. Integrate over S and split at |u|=T. ∎
**Lemma 5.2.** Let F^{(a)}⊂F', and let Λ_1,…,Λ_M⊂Λ' have mutual distances ≥2/(3r). Then Σ_pN(F',Λ_p;θ) ≤ N(F,Λ';(θ+τ)/(1−τ)), where τ=∫_{|u|>a/(4r)}k ≤ Ce^{−c(a/r)^{1/2}} (assume τ<1).
*Proof.* ψ:=χ_{F^{(a/2)}}∗k_{2r}, k_ρ(x)=ρ^{−1}k(x/ρ). Then 0≤ψ≤1, ψ≥1−τ on F, ψ≤τ off F', and ψ^ lives on |ξ|≤1/(2r)<2/(3r). For w=Σw_p, w_p in witness spaces W_p⊂L²_{Λ_p} of N(F',Λ_p;θ), all cross terms ∫ψw_pw̄_q vanish, so (1−τ)∫_F|w|² ≤ Σ_p∫ψ|w_p|² ≤ Σ_p(∫_{F'}|w_p|²+τ‖w_p‖²) ≤ (θ+τ)‖w‖². So ⊕W_p is a witness space for F. ∎
### 5.3 The sets
ε_i=Q^{2/3}s_{i+1} (0≤i<L), ε_L=0. For 0≤i<L: E_i={x∈J : dist(x,H_j)≥ε_i (1≤j≤i), dist(x,∂J)≥ε_i}; E_L=E. So E_0 is an arc, |E_0|≥μ_1/2.
For 0≤i≤L, with c_{i,j}=2−2^{−(i+1−j)}∈[1,2): F_i={x∈J : dist(x,D_j)≥c_{i,j}Q^{1/2}s_j for 1≤j≤min(i+1,L), dist(x,∂J)≥c_{i,1}Q^{1/2}s_1}. All constants below hold for C_0 large.
(a) *F_i^{(a_i)}⊂F_{i−1}, a_i=½Q^{1/2}s_i (i≥1)*: for j≤i, (c_{i,j}−c_{i−1,j})Q^{1/2}s_j = 2^{−(i+1−j)}Q^{1/2}s_j ≥ ½(Q/2)^{i−j}Q^{1/2}s_i ≥ a_i.
(b) *F_{i−1}^{(t)}⊂E_i for t≤½Q^{1/2}s_i*: points of F_{i−1} have distance ≥Q^{1/2}s_i from D_j⊃H_j (j≤i) and from ∂J, and ε_i≤Q^{−1/3}s_i.
(c) *|F_L| ≥ μ_1/4*: the blocks of D_j are ≤|D_j|/(Qs_j) in number, so |J∖F_L| ≤ Σ|D_j|+4Q^{−1/2}Σ|D_j|+4Q^{1/2}s_1 ≤ μ_1/2+6Q^{−1/2}μ_1. Hence |F_i|, |E_i| ≥ μ_1/4 for all i (F_L⊂F_{i−1}⊂E_i), and by (S1) *a priori*: ‖g‖² ≤ e^{C_1n²}∫_{E_i}|g|² for g∈L²_Λ.
Let τ=Ce^{−cQ^{1/12}} bound the τ of Lemma 5.2 for r=r_i, a=a_i (a_i/r_i=½Q^{1/6}). Put θ_0=μ_1/32, θ_i=(θ_{i−1}+τ)/(1−τ). As L≤C_1n² and μ_1≥1/n, Lτ≤μ_1/200, so θ_0≤θ_i≤μ_1/8≤|F_i|/2 for all i. Potential: N_i(Λ')=N(F_i,Λ';θ_i) for Λ'⊂Λ; by (N1), N_i(Λ') ≤ 4R/|F_i| ≤ 16n.
### 5.4 One level
Let 1≤i≤L, Λ'⊂Λ, g∈L²_{Λ'}, κ²=∫_{E_i}|g|², windows with r=r_i, Λ'_b={λ∈Λ':Φ(r_iλ−b)≠0}. b is *good* if N_{i−1}(Λ'_b)=0, else *bad*; 𝔅 the set of bad b, B=#𝔅. T:=C_2n⁴ with cT^{1/2}≥C_1n², so every term e^{−cT^{1/2}}‖g‖² is ≤κ²; also r_iT≤½Q^{1/2}s_i.
(1) *Potential.* For every b: N_{i−1}(Λ'_b) ≤ N_i(Λ')−(B−3)/2, and B≤2N_i(Λ')<∞. For |b−b'|≥2 the sets Λ'_b,Λ'_{b'} have distance ≥2/(3r_i). Apply Lemma 5.2 with F_i⊂F_{i−1} to Λ'_b and the Λ'_{b'}, b'∈𝔅, |b'−b|≥2, b' of one parity; one parity contains ≥(B−3)/2 of them, each contributing ≥1. (For the second claim take only the bad b' of one parity.)
(2) *Good windows are free.* h:=Σ_{good}g_b. For good b, ‖g_b‖² ≤ θ_0^{−1}∫_{F_{i−1}}|g_b|². So by Lemma 5.1 and (b): ‖h‖² ≤ (2/θ_0)Σ_b∫_{F_{i−1}}|g_b|² ≤ (C/θ_0)κ². If B=0, g=h and ‖g‖²≤(C/θ_0)κ². Let B≥1, q=g−h=Σ_{b∈𝔅}g_b.
(3) *Relations of order B.* Let s_0,…,s_B∈[0,4s_i] and choose a unit a∈ℂ^{B+1} with Σ_ka_ke(bs_k/r_i)=0 for all b∈𝔅. For λ∈Λ'_b, |e(λs_k)−e(bs_k/r_i)| ≤ 2π·(2/(3r_i))·4s_i ≤ 17Q^{−1/3}; since ΣΦ=1, ‖Σ_ka_kg(·+s_k)‖ ≤ (B+1)^{1/2}(‖h‖+17Q^{−1/3}‖g‖) ≤ C(B+1)^{1/2}θ_0^{−1/2}κ, because 17Q^{−1/3}e^{C_1n²/2}≤1.
(4) *Filling H_i at the cost C^B.* Let P_i={x∈J∖E_i : dist(x,H_j)≥4s_i (j<i), dist(x,∂J)≥4s_i}. *Up to finitely many points every x∈P_i is interior to an arc I of length s_i with |I∩E_i|≥½|I|*: x∉E_i forces dist(x,H_i)<ε_i (x∈H_L if i=L), so there is an arc I'⊂D_i of length s_i at distance ≤ε_i from x, and an arc I∋x of length s_i with |I∖I'|≤2ε_i. By (H1) |I∩H_i|≤s_i/4+2ε_i. A point of I∖H_i outside E_i has distance <ε_i from H_i (the other holes and ∂J are ≥3s_i away); by (H2) at most (s_i+2ε_i)/(Qs_{i+1})+2 components of H_i are that close to I, so these points have measure ≤2ε_i(3s_i/(Qs_{i+1})+2) ≤ 10Q^{−1/3}s_i. Altogether |I∖E_i| ≤ s_i/4+14Q^{−1/3}s_i ≤ s_i/2. Exhausting P_i by compact sets covered by such arcs with multiplicity ≤2, (S3) with m=B, δ=s_i, F=E_i and (3) give ∫_{P_i}|g|² ≤ (C^{B+1}/θ_0)κ².
(5) *Recursion.* By (4)-type distances, E_{i−1}^{(r_iT)}⊂E_i∪P_i (distances to H_j, j<i, and ∂J stay ≥½Q^{2/3}s_i≥4s_i). So by Lemma 5.1, Σ_b∫_{E_{i−1}}|g_b|² ≤ C∫_{E_i∪P_i}|g|²+Cκ² ≤ (C^{B+1}/θ_0)κ².
### 5.5 End of the proof
a_i(Λ'):=sup{‖g‖²/∫_{E_i}|g|² : 0≠g∈L²_{Λ'}} (≥1; :=1 if Λ'=∅). By (2) and (5), ‖g‖² ≤ 2‖h‖²+4Σ_{b∈𝔅}‖g_b‖² ≤ (C/θ_0)κ²+4max_{b∈𝔅}a_{i−1}(Λ'_b)·Σ_b∫_{E_{i−1}}|g_b|², hence
 a_i(Λ') ≤ (C_3^{B+1}/θ_0)·max_{b∈𝔅}a_{i−1}(Λ'_b) if B≥1, a_i(Λ') ≤ C_3/θ_0 if B=0.
Let α_0=sup_{Λ''⊂Λ}a_0(Λ'') ≤ e^{Cn} (S2). By induction a_i(Λ') ≤ α_0(C_3⁴/θ_0)^iC_3^{2N_i(Λ')}: by (1), B+1 ≤ 2(N_i(Λ')−N_{i−1}(Λ'_b))+4, so the exponents telescope. For i=L, Λ'=Λ: log C(E,Λ) ≤ Cn+L·log(C/μ_1)+C·16n. ∎
**What it covers.** Irregular block dust with L~R/μ levels, active measure ~μ/L per level, holes of relative size 1/4 at arbitrary places: exponent 1 (up to one logarithm). The separation e^{C(R/μ)²} enters only through the a priori bound used to absorb the Gevrey tails and the freezing error Q^{−1/3}.

## 6. NEIGHBOURING SCALES: a scheme for (LF') with exponent one [heuristic, all steps look provable; to be written out]
(LF'): f=Σ_{j≤n}c_je(λ_jx), |f|≤1 on a window W_0 off H, density ρ, a=nρ. Claim: log mean_{W_0}|f|² ≤ n^{o(1)}(a+1).
*Language.* At a scale w the frequencies form clusters c (resolution n^C/w), f=Σ_cP_c(x)e(λ_cx), P_c almost constant on windows of size w; m_c=#frequencies of c. 𝒞_w(τ)={c : sup_{W_0}|P_c|≥e^τ}.
(i) TRACE. If T(W)=½log mean_W|f|² ≥ C log n on a window W of size w with density d(W) of H, then at least c/d(W) clusters are relevant on W (amplitude ≥n^{−2}e^{T(W)}).
(ii) DOUBLING. Let M=#𝒞 for a family 𝒞 of clusters with sup-amplitude ≥e^τ and n_𝒞 frequencies in total. Take c_0∈𝒞 with m_{c_0} ≤ n_𝒞/M. The windows with density ≥c/(2M) are a portion v≤2Mρ/c of W_0. Remez for the m_{c_0}-term sum P_{c_0} costs m_{c_0}·v ≤ 2n_𝒞ρ/c. So there is a window with d<c/(2M) and amplitude ≥exp(τ−n^{o(1)}(n_𝒞ρ+1)), and by (i) at least 2M relevant clusters there: *the number of clusters doubles at a price ρ·(number of frequencies involved)*. After ≤log n doublings one is on a window of density ≤2ρ with ≥c/ρ relevant clusters.
(iii) ONE-SCALE LEMMA. P=n'-term sum on W', gaps ≥n^C/|W'|, |P|≤1 off a union 𝓑 of intervals of length ≥n^{−C}|W'|, |𝓑|=v|W'|. Then log‖P‖ ≤ C(n'v+1)log n. [exceptional space of dimension ≤Cn'v by the trace, relations of order m=Cn'v+1 for tiny steps, at most m large coefficients as in Theorem S, Turán for m terms.]
(iv) CRITICAL SCALE. Going down in w, let w_b be the first scale with #𝒞_{w_b}(τ)<2n^ε (almost all relevant clusters have merged). On a window W' of size w_a=n^Cw_b with density ≤2ρ, (iii) applied to the merged cluster (n' = number of clusters that merge) gives, at the price n^{2ε}(n'ρ+1), a window of size w_b with d<c n^{−ε}/4, hence ≥2n^ε NEW clusters outside the merged ones; (ii) for the new clusters (their sizes are ≤n^{1−ε}: induction on n) gives ≥c/ρ new clusters at the price n^{o(1)}(n_newρ+1).
(v) BOOKKEEPING. The merged clusters are swallowed, the new ones are disjoint from them; so Σn_new≤n, Σn'≤2n, and the number of repetitions is ≤ n/(c/ρ)=Ca. Total price n^{o(1)}(a+1). At the finest scale there is one cluster: contradiction with (i) unless T ≤ price. ∎(scheme)
So the potential is the number of frequencies not yet swallowed; every loss is charged with the factor ρ to frequencies that are used once.
### 6.1 Tools for the scheme, checked on paper [proved unless marked; to be written out]
(A) *One-scale lemma for arbitrary real frequencies (OSL').* P=q-term sum on a window W, 𝓑⊂W a union of grid intervals of length β|W|, |𝓑|=v|W|, |P|≤1 off 𝓑 ⇒ log|P| ≤ C(qv+1)·log n·log(1/β) inside W. Proof: (1) the space V of the q exponentials has kernel K_V(x,x) ≤ Cq/dist(x,∂W), so at most m−1~Cqv log n directions of V live on 𝓑'=𝓑^{(β|W|/10)}; (2) hence for every step s≤β|W|/(10m) a relation Q_s(S_s)P=g_s of order ≤m, ‖a‖=1, with ‖g_s‖_{L²(W)}≤Cm|W|^{1/2}; (3) *two-sided extension:* if Q(S)u=g on [0,D], |u|≤1 on the first and the last 10m points, then |u| ≤ (CD/m)^{Cm}(1+Σ|g|) [split Q=Q_−Q_+ into roots inside/outside the unit disc, M(Q)≤1≤2^mM(Q); solve Q_− forward, Q_+ backward]. No gap condition on the frequencies is needed.
(B) *Uncertainty on a window with few resolved frequencies.* By the theorem of Nazarov on ℝ (‖g‖² ≤ Ce^{C|S||Σ|}(∫_{S^c}|g|²+∫_{Σ^c}|ĝ|²)) applied to fη: if the frequencies have ≤N points at mutual distance 1/w, the window W of size w has H-density d, and N ≤ n^{−3ε}/d, then log sup_{W/4}|f| ≤ C log n + n^{−ε}G, G=log(sup_{n²W}|f|/sup_{W/4}|f|). (The leakage costs a factor (X+G)^{1+ε} in |Σ|, which is absorbed because N·d is small.)
(C) Covering numbers on the line: N(r/2) ≤ 3N(r): the number of resolved frequencies cannot jump in one dyadic step.
(D) *Removal of blocks.* Cut the frequency axis by a smooth partition into blocks; a block with m frequencies which is ≤e^b on half of the windows of size w is ≤e^{b+Cm} everywhere (Turán). If one always removes a popular size class, the price Cm is ≤ n^{Cε}·ρ·(number of removed frequencies): linear bookkeeping.
(E) What is still open in the scheme: *steep* ranges of scales, where the typical value of log sup_{B(x,w)}|f| grows by more than n^{Cε} per unit of log w. There the leakage is large and (D) must be replaced by (A); expected bound: slope ≤ n^{Cε}ρ·(number of directions that become visible per unit of log-scale), which again sums to n^{Cε}nρ [heuristic].
### 6.2 Bookkeeping at one typical point (alternative to the doubling scheme) [heuristic; exact obstruction located]
Fix a point x_0 which is typical for H (density ≤Cρ at all scales) and for all blocks of the frequency tree (|f_b(x_0)| ≥ e^{−Cm_b log n}sup_{W_0}|f_b|: exceptional measure n^{−C}, and it is enough to require this at the top scale because sup_{B(x_0,r)} is monotone in r). τ(r)=log sup_{B(x_0,r)}|f|. Going up in r: clusters that are isolated at resolution n²/r are ≤e^{τ(r)}n^C (leakage harmless because of the a priori growth e^{Cn log n}); those that stay constant can be subtracted; the rest f_1 has Q_r "active dimensions" and |f_1| ≤ n^Ce^{τ(r)} off H on the next window. So a range of scales with Q_r ≤ c/ρ costs only C log n (random translates), whatever its length, and ΣQ_r ≤ n·polylog (each frequency is resolved once; the growth of a block with m frequencies at a typical point is ≤Cm log n in total). There are ≤ n^{ε}a such ranges.
*Obstruction:* ranges of scales with ≫1/ρ active dimensions per unit of log r. There one needs exp(n^ερQ) for a sum of M groups Σ_γp_γ(x)e(λ_γx) with Σdim=Q, and the constancy of the p_γ on fine windows is needed with accuracy e^{−(cost)}, not n^{−C}.
### 6.3 Two remarks for polynomials / Chebyshev systems [proved for polynomials]
If p has degree <n, |p|≤1 on I∖H, |H|=ρ|I| arbitrary measurable, and T=log sup|p| in the middle, then T ≤ C(nρ+1)log n *without any multi-scale argument*: with k=cT/log n zeros z_1..z_k of p, the (k+1)-dimensional space {pq/Π(x−z_i) : deg q≤k} consists of polynomials of degree <n that still live on H up to small neighbourhoods of the z_i, so k+1 ≤ C(nρ+1) by the trace bound. (If p has fewer than k zeros, multiply only.) For exponential sums with real frequencies the space is not stable under division by zeros; a substitute for this operation would prove (LF') with exponent one.
### 6.4 THE D-LEMMA: long ranges of scales + recursion in the number of frequencies [idea complete on paper, every step to be checked]
Range of scales [e^{-2X},1], X ≥ n^δ; f ∈ E_n, |f| ≤ 1 off H, density of H is ρ, growth D (sup_{B(x,1)}|f| = e^D, x typical, |f| ≤ 1 near x at scale e^{-2X}). Claim: D ≤ n^{small}(ρQ+X), Q = active dimension of the range.
 1. Choose X among X_0, 2X_0, ..., 2^{1/δ_1}X_0 with M(X) ≤ n^{δ_1}M(2X); M(Y) = number of clusters at resolution e^Y.
 2. On windows I of length s = e^{-2X} f is, up to an error O(1), an exponential polynomial of order q = M(X)·CD/X: the clusters at resolution e^X are Taylor polynomials of degree CD/X there (accuracy e^{-D} is reached because the
    window is e^{-X} times smaller than the scale of the cluster). As relevant clusters have m ≥ D/(C log n) frequencies, q ≤ Q·C log n/X ≤ n^{1-δ/2}: the order has DECREASED. Use (LF') for q < n as a black box (constant A(q)):
    log|f| ≤ D/8 on I unless the density of H in I is ≥ d* = cX/(M(X)A(q)). The bad windows form a set V of portion v ≤ CρM(X)A(q)/X — a gain of the factor X.
 3. The clusters at resolution e^{2X} are resolved on windows of length s, so each P_Γ is ≤ e^{D/4} off V, and V consists of intervals of length s. One-scale lemma OSL' for the single cluster (m_Γ frequencies): growth
    ≤ C(m_Γ v+1)·X·log^C n ≤ log^C n·( ρ m_Γ M(X) A(q) + X ): the loss log(1/s) = 2X of OSL' is compensated by the gain X in step 2. With m_Γ M(2X) ≤ Q (popular size) this is ≤ log^C n( n^{δ_1}A(q)ρQ + X ).
 So A(n) ≤ log^C n · max( n^δ, n^{δ_1}A(n^{1-δ/2}) ); with δ_1 << δ² the recursion gives A(n) ≤ n^{3δ}. That would be (LF') with exponent one, hence β* = 1.
### 6.5 The whole scheme on one page [complete on paper; to be verified step by step and written out]
**OSL' (linear one-scale lemma), short proof.** P ∈ E_q on W=[0,1], |P| ≤ 1 off a union 𝓑 of β-grid intervals, |𝓑| ≤ v. Let W' ⊂ W have typical end points: ∫_{𝓑'}K_{W'}(x,x)dx ≤ Cqv log(eq), 𝓑'=𝓑+[-β,β] (K ≤ min(Cq², Cq/dist)). So codim ≤ k = Cqv log(eq) for the space V_1 of the g with
∫_{W'}|g|² ≤ 2∫_{W'∖𝓑'}|g|². Some combination G = Σ_{i≤k}b_iP(·+iτ), τ=β/(2k+2), Σ|b_i|=1, is in V_1, hence |G| ≤ C√q inside W'. So P solves a difference equation of order k with bounded right side; on a component of 𝓑 (free grid interval on both sides) factor the
characteristic polynomial: roots |z| ≤ 1 are propagated from the left, |z| > 1 from the right, each costs a factor ≤ 2·(number of points): log|P| ≤ C k log(Cq/β) + C log(eq). #
**Descent at one typical point x.** u(r)=log sup_{B(x,r)}|p|, T=u(1), u(0+) ≤ 0; for every block γ of the frequency tree |P_γ(x)| ≥ e^{-Cm_γ log n}sup_{B(x,2)}|P_γ|. Let q ≤ n^{1-δ'/2}, A=A(q). At the current scale r:
 (β1) if ≥ N_*=n^{-2δ_1}/(ρA) resolved clusters are relevant: take a popular size 2^j; descend until all of them sit in containers of size ≥ 2^{j+1}; cost ≤ C2^j log n, charge ≥ N_*2^j/log n frequencies, each frequency is charged once per size class: total ≤ n^{3δ_1}Aρn.
 (β2) otherwise a range of log-length X ∈ [X_0, C_{δ_1}X_0], X_0=n^{δ'}, costs ≤ log^C n·(n^{δ_1}AρQ + X) (6.4); a long range with ≤ 1/ρ splittings costs the same with ρQ=1 (S-lemma: most of the growth D happens in the top part of log-length Dn^{-δ_1}).
 Number of ranges ≤ C_{δ_1}(1+ρn). So A(n) ≤ C log^C n·(n^{3δ_1}A(n^{1-δ'/2}) + n^{δ'}) and A(n) ≤ n^{3δ'} for δ_1 << δ'².
### 6.6 Corrected scheme for unequal cluster sizes [complete on paper; this is the version to be written out in Section 7]
Let A(q) = best constant in log sup_{I/5}|g| ≤ A(q)(q|H|/|I|+1) (g ∈ E_q, |g| ≤ 1 on I∖H, |H| ≤ |I|/100). Fix δ' small, δ_1 << δ'^2, X_0 = max(n^{δ'}, A(n^{1-δ'/2})). Typical point x; steps of log-length X_0: r_i = r_0e^{-iX_0}, D_i = u(r_i)-u_+(r_{i+1}).
**One step.** U=u(r), D = U-u_+(re^{-X_0}), D^{up} = growth from r to re^{X_0}. Levels σ_j = e^{Z_j}/r, Z_j = 2^{j+1}X_0 (0 ≤ j ≤ J+1, J ≈ 1/δ_1), σ_{-1} = e^{-X_0/2}/r. G_0 = blocks γ of level 0 with sup_{B(2r)}|P_γ| ≥ e^{U-D/4}; they have m_γ ≥ D/(CL) (T2).
Ch = number of λ whose container at least doubles from level -1 to level J+1 (all other λ of a block Γ of level J+1 lie in ONE block of level -1, the trunk). Sum of Ch over all steps ≤ C_J n log n.
N = number of blocks of level J+1 which contain a block of G_0; N_* = n^{-C_2δ_1}/(ρX_0).
 (β1) N ≥ N_*: jump (popular size), total cost ≤ n^{C δ_1}X_0ρn.   (β2) N < N_*: then D ≤ n^{C_3δ_1}X_0(ρCh+1) + n^{-δ_1}D^{up}.
 Proof of (β2) by stages: G_0 ⊃ G_1 ⊃ ...; M_j(G) = number of blocks of level j with G-content, ≤ N + Ch·CL/D ≤ 2N_*. Choose j with M_j(G_k) ≤ n^{δ_1}M_{j+1}(G_k). Windows of length n^6r e^{-Z_{j+1}}: level-j blocks are Taylor polynomials of degree
 κ ≈ n^{2δ_1}D/Z_j; order q = κM_j ≤ n^{1-δ'/2}; A(q) as a black box gives the bad set V, v ≤ Cρ(1+qA(q)/D) ; level-(j+1) blocks Γ are resolved: OSL' with order a_Γ ≤ κ_0+ch_Γ and log(1/β) ≤ C_JX_0 bounds all Γ with ch_Γ ≤ n^{δ_1}Ch/M_{j+1}; remove them:
 M_{j+1} drops by the factor n^{-δ_1}. After ≤ C/δ_1² stages nothing is left; total loss ≤ D/8: contradiction.
**Long sparse ranges** (Ch ≤ c_0/ρ): (β2) gives D_i ≤ 2n^{C_3δ_1}X_0 for each step after the first few; if the total growth D_tot over the range were > n^{C_7δ_1}X_0, the S-lemma on B(re^{-Y}), Y = n^{-C_4δ_1}D_tot, would give growth ≥ D_tot/5 in the top part of log-length Y, i.e. rate ≥ n^{C_4δ_1}/5: contradiction (C_4 > C_3).
**Sum.** T ≤ n^{Cδ_1}X_0(1+ρn), so A(n) ≤ n^{Cδ_1}max(n^{δ'}, A(n^{1-δ'/2})), hence A(n) ≤ C_ε n^ε: (LF') with exponent one.
### 6.7 (8:00 PM PT) FULL PROOF WRITTEN: `theorem_LF1_B.md` [proved; own second reading in progress]
Theorem LF1: A(n) ≤ C_ε n^ε, i.e. (LF') holds with F(n,ρ) = C_ε n^ε(nρ+1). With Theorem R of `part1_reduction_A.md` (read line by line by me, 7:59 PM PT: no error found) this gives **β* = 1**: log C(E,Λ) ≤ C(ε)(R(Λ)/μ(E))^{1+ε}.
Sections of that file: 1 tools (Lemma 2 = linear Remez inequality for solid exceptional sets), 2 isolated groups and Taylor polynomials, 3 typical point, 4 levels, charges, jump lemma, 5 one step, 6 long ranges with few charges, 7 summation.

## 7. How the result bears on the question of the sheet
* "Determine β*; in particular, is β*=1?" — Yes: β* = 1 (Theorem LF1 + Theorem R), in the uniform form log C(E,Λ) ≤ C(ε)(R(Λ)/μ(E))^{1+ε} with C(ε) independent of Λ, R and E. The lower bound β* ≥ 1 is Mandelbrojt's (sheet).
* "What is the optimal power s in the uniform log^s(1+1/|f|)-summability?" — every s<1 is admissible with a bound that depends only on s and R(Λ); no s>1 is (remark in Section 8 of `theorem_LF1_B.md`). The end point s=1 is not decided, and neither is N128 (log-integrability).
* Not claimed: a bound C·R/μ(E), or a power of a logarithm in place of (R/μ)^ε.
* By-product: a local form of Nazarov's periodic theorem ‖p‖_{L²(𝕋)} ≤ e^{A(n−1)|𝕋∖E|}‖p‖_{L²(E)}: for arbitrary real frequencies on an interval, in the interior, with the exponent C_εn^ε(n|I∖E|/|I|+1). (The source of N234 says about this: "I have no idea how to get the good estimate for arbitrary exponential polynomials and sets E close to the whole interval I".) It does not
  improve the function B(x) of N234, which has to be independent of n.
## 8. Literature and credit
* Searched (29 December 2026, 8:05 PM PT): Turán–Nazarov inequality with small exceptional set, Remez inequalities for exponential sums, quantitative Zygmund theorem. Found: Nazarov 1993 (exponent 2+ε), Kovrizhkin 2000/2003 (N² log), Nazarov 1995/2000 (periodic theorem, integer frequencies on the full circle), Borwein–Erdélyi 2000 (real exponents, interior,
  exp(cns)), Halász 1983 (gaps), Brudnyi–Yomdin 2016 (norming sets). None has a linear exponent for real frequencies and measurable sets on an interval, and none has β* < 2. Verdict for LF1, for Lemma 2 of the separate file and for β*=1: NEW AS FAR AS WE CAN TELL.
* Credit: the exceptional subspace, small shifts and Turán's lemma are Nazarov's; the reduction to exponential sums (Theorem R) is constructor A's; following the suprema on nested windows around one typical point was found independently by constructor A (Part II, β* ≤ 19/10) and here; random relations with small coefficients (leverage argument) as in Lemma A of Part I;
  the polynomial Q_1 in Lemma 1(c) is of the type used by Halász for Turán's first main theorem.
## 9. What an auditor should attack hardest
`theorem_LF1_B.md`: (5.4)–(5.5) use of A(q) with q ≤ n^{1−δ/2}; (5.7) order of a block at the top of the range; (5.8) the product (order × measure × log-length); Lemma 2 step (4); Proposition 10; the marking argument (7.1). Theorem R: Lemma B (determinantal selection) and Step 5.
## 10. Proposed sheet text (LaTeX)
```latex
\begin{theorem*}[$\beta^*=1$]
For every $\varepsilon>0$ there is $C(\varepsilon)$ such that $C(E,\Lambda)\le\exp\{C(\varepsilon)(R(\Lambda)/\mu(E))^{1+\varepsilon}\}$ for all $\Lambda\subset\Z$ with $1\le R(\Lambda)<\infty$ and all measurable $E\subset\mathbb T$, $\mu(E)>0$.
Hence $\beta^*=1$, and $\int_{\mathbb T}\log^s(1+1/|f|)\,d\mu\le C(s,R(\Lambda))$ for $s<1$, $\operatorname{spec}f\subset\Lambda$, $\|f\|_2=1$; for $s>1$ there is no such bound.
\end{theorem*}
\begin{theorem*}[local statement]
For every $\varepsilon>0$ there is $C_\varepsilon$: if $p$ is an exponential sum with $n$ real frequencies, $I$ an interval, $H\subset I$, $|H|=\rho|I|$, $\rho\le\frac1{100}$, and $|p|\le1$ on $I\setminus H$, then $\log|p|\le C_\varepsilon n^\varepsilon(n\rho+1)$ on the middle fifth of $I$.
\end{theorem*}
\noindent\emph{Proof in brief.} (1) \emph{Reduction.} With $n=R/\mu(E)$, a median argument for the largest scale at which the complement of $E$ has density $\le c/n$ shows that near half of $E$ the function $f$ is, up to polynomial factors, an exponential sum with $Cn$ terms on windows in which the complement has a density $\rho\in[c/n,\frac1{500}]$;
the local statement then enlarges the level set by the factor $1+c\rho$ at the price $n^{\varepsilon}(n\rho+1)$, that is, $n^{1+\varepsilon}$ per unit of $\log\mu$. (2) \emph{Local statement.} Fix one typical point $x$ and follow $\log\sup_{[x-r,x+r]}|p|$ from $r\approx1$ to $r=0$ in steps of log-length $X\approx n^{\delta}+A(n^{1-\delta/2})$, where $A(\cdot)$ is the
constant of the same inequality for fewer frequencies. If the growth in a step is $D$, only blocks of $\ge cD/\log n$ frequencies matter; on windows shorter by the factor $e^{-2Z}$, $Z\asymp X$, the blocks at resolution $e^Z$ are polynomials of degree $\approx D/Z$, so $p$ has order at most $n^{1-\delta/2}$ there, and the inequality for smaller
order leaves only an exceptional set of small measure which is a union of such windows. For such sets there is a Remez inequality with an exponent linear in (order)$\times$(measure) times $\log(1/\text{window})$. The result is that a step costs $X(1+\rho\cdot\#\{\text{frequencies whose block doubles}\})$, and the sum over all steps is $\le n^{\varepsilon}(n\rho+1)$.
```
