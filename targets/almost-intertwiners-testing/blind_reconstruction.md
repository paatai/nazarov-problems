Curated by Paata Ivanisvili

# N013 – blind reconstruction of Theorems 1 and 2 (testing theorem for commutators of finite rank)

Started: see n013_blind_started.txt. Level 1 (no hints read). Files read: briefs/OWN_VM_RULES.md, briefs/CHECK_BRIEF.md, blind_inputs/n013_blind_statements.md, problem sheet of N013 (setting), and the preprint arXiv:2612.32079 (for ideas only; nothing from it is used as a black box).

## Status table (final)

| Claim | Status | Level |
|---|---|---|
| Theorem 2, (a) ⇒ (b), 𝒜 + sup 𝔗 + sup 𝔗* ≤ 6m | PROVED (Part A), same constant 6 | 1 |
| Theorem 2, (b) ⇒ (a), m ≤ C(r)(𝒜 + sup 𝔗 + sup 𝔗*) | PROVED (Part A + Theorem 1) | 1 |
| Theorem 1, exactly as stated (tests on 1_I times polynomials of degree 1, first power) | PROVED (Part B), with C(r) = Cr^{5/2}, C absolute | 1 |

Main steps of Part B: Lemma 1 (what A₂ gives for the tails, with cancellation against 1 and ξ); Lemma 2 (averages z_Q with respect to the tail matrices M_Q: square function and Carleson embedding); Lemma 3 (error terms f_P − z_P are summable); Lemma 4 (matrix Carleson embedding in which vectors are transported to the children by contractions); Proposition 1 (sum over the larger arcs, tests on indicators only); lift of polynomials of degree 1 to constants (σ ↦ a 2r×2r measure); random grids. No results on weighted inequalities are used as black boxes.

Conventions. Scalar products are linear in the first variable; ⟨x,y⟩ on ℂᵈ is the standard one, ⟨f,g⟩_σ = ∫⟨dσ f, g⟩. For positive semidefinite (psd) matrices, A ≤ B is the order of quadratic forms. |·| is the Euclidean norm on ℂᵈ.

---

# Part A. Theorem 2

Notation: K = BA*, σ = M_A, w = M_B.

**A0. The isometries.** For bounded Borel f: 𝕋 → ℂʳ put 𝖠f = ∫ d1(U₁)(ζ) A f(ζ) (for f = Σ 1_{E_i} e_i this is Σ 1_{E_i}(U₁) A e_i). Then ‖𝖠f‖² = ∫⟨dσ f, f⟩, so 𝖠 extends to an isometry L²(σ) → H₁ with 𝖠(ζf) = U₁𝖠f, and its range is the smallest U₁-reducing subspace that contains ran A. In the same way 𝖡: L²(w) → H₂. Moreover A*𝖠f = ∫ dσ f and B*𝖡g = ∫ dw g.

**A1. The operators X_ρ.** For 0 < ρ < 1 let X_ρ = Σ_{k≥0} ρᵏ U₂^{-k-1} K U₁ᵏ (norm convergent). For f ∈ L²(σ), g ∈ L²(w)
 ⟨X_ρ𝖠f, 𝖡g⟩ = Σ_k ρᵏ ⟨A*U₁ᵏ𝖠f, B*U₂^{k+1}𝖡g⟩ = Σ_k ρᵏ ∬ ζᵏ ξ̄^{k+1} ⟨dσ(ζ)f(ζ), dw(ξ)g(ξ)⟩ = ∬ ⟨dσ(ζ)f(ζ), dw(ξ)g(ξ)⟩/(ξ − ρζ) = ⟨T_ρ f, g⟩_w,
because ξ̄/(1 − ρζξ̄) = 1/(ξ − ρζ). So T_ρ = 𝖡*X_ρ𝖠. If h ⊥ ran 𝖠, then A*U₁ᵏh = 0 for all k, so X_ρ h = 0; and ran X_ρ ⊂ ran 𝖡. Hence X_ρ = 𝖡T_ρ𝖠* and
 (A1) ‖X_ρ‖ = ‖T_ρ‖_{L²(σ)→L²(w)}.

**A2. (a) ⇒ (b).** Let X be bounded with XU₁ − U₂X = K. With a_k = U₂^{-k}XU₁ᵏ we have U₂^{-k-1}KU₁ᵏ = a_{k+1} − a_k, so
 X_ρ = Σ_{k≥0} ρᵏ(a_{k+1} − a_k) = −X + (1−ρ) Σ_{k≥1} ρ^{k-1} a_k,
and ‖X_ρ‖ ≤ 2‖X‖. By (A1), ‖T_ρ‖ ≤ 2‖X‖; hence 𝔗_ρ ≤ 2‖X‖ and 𝔗_ρ* ≤ ‖T_ρ*‖ ≤ 2‖X‖ for all ρ.
For 𝒜 let |z| < 1 and V_i = (I − z̄U_i)(U_i − z)^{-1}; V_i is unitary (it is the function (1−z̄ζ)/(ζ−z) of U_i, which is unimodular on 𝕋), and V_i = (1−|z|²)(U_i − z)^{-1} − z̄. From K = X(U₁−z) − (U₂−z)X we get
 (1−|z|²)(U₂−z)^{-1}K(U₁−z)^{-1} = (1−|z|²)[(U₂−z)^{-1}X − X(U₁−z)^{-1}] = V₂X − XV₁,
whose norm is ≤ 2‖X‖. The left side is βα* with β = (1−|z|²)^{1/2}(U₂−z)^{-1}B and α = (1−|z|²)^{1/2}(U₁*−z̄)^{-1}A. Here β*β = P_z[w], α*α = P_z[σ], and ‖βα*‖ = ‖(β*β)^{1/2}(α*α)^{1/2}‖ (polar decompositions). So ‖P_z[σ]^{1/2}P_z[w]^{1/2}‖ ≤ 2‖X‖, i.e. 𝒜 ≤ 2‖X‖. Taking for X a solution of least norm (it exists: the set of solutions is convex and closed in the weak operator topology, and balls are compact) we get
 𝒜 + sup_ρ 𝔗_ρ + sup_ρ 𝔗_ρ* ≤ 6m, and (b).

**A3. (b) ⇒ (a), given Theorem 1.** Let M = C(r)(𝒜 + sup_ρ𝔗_ρ + sup_ρ𝔗_ρ*) < ∞. By Theorem 1 and (A1), ‖X_ρ‖ ≤ M for all ρ. From the series, U₂X_ρ = K + ρX_ρU₁. Let X′ be a limit point of X_ρ in the weak operator topology as ρ → 1. Then ‖X′‖ ≤ M and U₂X′ = K + X′U₁, so X = −X′ satisfies XU₁ − U₂X = K, and m ≤ M. ∎ (Theorem 2, given Theorem 1)

---

# Part B. Theorem 1

**Idea.** One uses differences of projections onto "polynomials of degree 1" (tests of the statement), so that the tails of the kernel are controlled by 𝒜 alone. The sum over the large arcs of one grid is a matrix problem. In the scalar case (cf. arXiv:2612.32079) one separates arcs on which σ is large or small compared with its own tail; for matrices this depends on the direction and the separation is not possible. Here it is replaced by two linear devices: averages z_Q with respect to the *tail matrix* M_Q = Σ_{P⊇Q}4^{-d(P,Q)}σ(P) (Lemma 2), and a matrix Carleson embedding theorem in which the vectors are transported from Q to its children by *contractions* J_Q instead of being kept constant (Lemma 4). Both use the trick of Culiuc and Treil (The Carleson embedding theorem with matrix weights, arXiv:1508.01716): a parameter λ > 0, a determinant, and a lemma on polynomials (Lemma 0). It costs a power of the dimension.

C denotes absolute constants; they may change from line to line. γ := 1/8. (Notation: d is the dimension of the matrices, d(x,y) a distance on 𝕋, d(P,Q) a difference of generations, d_i a martingale difference; no confusion is possible.)

## B0. Preliminaries

**Densities.** A matrix measure σ has the form σ = σ̇ μ, μ = tr σ, σ̇ Borel, psd. For σ, w (both d×d), f ∈ L²(σ), g ∈ L²(w) and a bounded Borel function κ on 𝕋² put ∬κ(x,y)⟨dσ(y)f(y), dw(x)g(x)⟩ := ∬κ ⟨σ̇f, ẇg⟩ dμ_σ(y)dμ_w(x).

(1.1) *For Borel sets E, F: |∬_{x∈F, y∈E} κ⟨dσ f, dw g⟩| ≤ sup_{F×E}|κ| · (tr σ(E)w(F))^{1/2} ‖1_E f‖_σ ‖1_F g‖_w.*
Indeed |⟨σ̇f, ẇg⟩| ≤ |σ̇^{1/2}f| ‖σ̇(y)^{1/2}ẇ(x)^{1/2}‖ |ẇ^{1/2}g| and ‖σ̇^{1/2}ẇ^{1/2}‖² ≤ tr(σ̇(y)ẇ(x)); use the Cauchy–Schwarz inequality in L²(μ_σ×μ_w).

(1.2) *For a psd matrix G and Φ = ∫_F κ(x) dw(x) g(x): |G^{1/2}Φ| ≤ sup_F|κ| · (tr G w(F))^{1/2} ‖1_F g‖_w.*
Indeed, for |e| = 1, |⟨Φ, G^{1/2}e⟩| ≤ sup|κ| ∫_F |ẇ^{1/2}g| |ẇ^{1/2}G^{1/2}e| dμ_w ≤ sup|κ| ‖1_F g‖_w ⟨w(F)G^{1/2}e, G^{1/2}e⟩^{1/2}.

**Distances.** d(x,y) ∈ [0,1/2] is the normalized arc distance: d(e^{2πis}, e^{2πit}) = min_n|s−t−n|. So 4d(x,y) ≤ |x−y| ≤ 2πd(x,y), and since |x−y| ≤ |x−ρy| + (1−ρ) ≤ 2|x−ρy|,
(1.3) |x−ρy| ≥ 2d(x,y) (0 < ρ < 1, x,y ∈ 𝕋).

**Dyadic grids.** For a ∈ [0,1) let 𝒟 = 𝒟ᵃ be the set of the arcs {e^{2πit}: a+k2^{-j} ≤ t < a+(k+1)2^{-j}}, 0 ≤ k < 2ʲ, j ≥ 0; 𝒟_j are those with |Q| = 2^{-j} (generation j). For Q ⊆ P in 𝒟 let d(P,Q) = log₂(|P|/|Q|); Q̂ is the parent of Q ≠ 𝕋, ch(Q) the set of its two children, and for Q ⊊ P let P[Q] be the child of P that contains Q. For a matrix measure σ put
 M_Q = M_Q[σ] = Σ_{P∈𝒟, P⊇Q} 4^{-d(P,Q)} σ(P). So M_𝕋 = σ(𝕋), and M_C = σ(C) + ¼M_Q for C ∈ ch(Q).

**The A₂ constant.** Let 𝒜₀ = 𝒜₀(σ,w) be the least number with tr(σ(I)w(I)) ≤ 𝒜₀²|I|² for all arcs I and tr(M_Q[σ]w(Q)) ≤ 𝒜₀²|Q|² for all Q in all grids 𝒟ᵃ.

(1.4) *For r×r matrix measures, 𝒜₀(σ,w) ≤ 63 r^{1/2} 𝒜 and 𝒜₀(w,σ) ≤ 63 r^{1/2}𝒜.*
Proof. Let I be an arc with centre c, z = (1−|I|)c. Then 1−|z|² ≥ |I| and |ζ−z| ≤ |I| + 2πd(ζ,c). If ζ lies in an arc P ⊇ I, then d(ζ,c) ≤ |P| and so (1−|z|²)/|ζ−z|² ≥ |I|/((1+2π)²|P|²) ≥ |I|/(54|P|²). Hence w(I) ≤ 54|I| P_z[w], σ(I) ≤ 54|I|P_z[σ]. For I = Q ∈ 𝒟 and ζ ∈ 𝕋 let A(ζ) be the smallest arc of 𝒟 that contains Q and ζ. Then M_Q = ∫ Σ_{P⊇A(ζ)} |Q|²|P|^{-2} dσ(ζ) ≤ (4/3)∫|Q|²|A(ζ)|^{-2}dσ(ζ) ≤ 72|Q|P_z[σ]. If 0 ≤ G ≤ G′ and 0 ≤ H ≤ H′ then tr GH ≤ tr G′H′; and tr(P_z[σ]P_z[w]) ≤ r‖P_z[σ]^{1/2}P_z[w]^{1/2}‖² ≤ r𝒜². This gives 𝒜₀² ≤ 72·54·r𝒜² ≤ (63)² r𝒜². 𝒜 is symmetric in σ, w. ∎

(1.5) *If |κ(x,y)| ≤ s^{-1}1_{d(x,y)<2s} with 0 < s ≤ 1/2, then |∬κ⟨dσ f, dw g⟩| ≤ 28𝒜₀‖f‖_σ‖g‖_w. If |κ(x,y)| ≤ τ d(x,y)^{-2} 1_{d(x,y)≥R}, R > 0, then |∬κ⟨dσ f, dw g⟩| ≤ 56𝒜₀(τ/R)‖f‖_σ‖g‖_w.*
Proof. Divide 𝕋 into N = ⌈1/s⌉ consecutive arcs A_p of length 1/N ∈ [2s/3, s]. If x ∈ A_p, y ∈ A_q, d(x,y) < 2s ≤ 3/N, then the cyclic distance of p, q is at most 3, and A_p ∪ A_q lies in an arc I with |I| ≤ min(1, 4s). By (1.1) the integral over A_p×A_q is at most s^{-1}·𝒜₀|I|·‖1_{A_q}f‖‖1_{A_p}g‖ ≤ 4𝒜₀‖1_{A_q}f‖‖1_{A_p}g‖. For each p there are at most 7 indices q and vice versa; sum with the Cauchy–Schwarz inequality. For the second claim split κ into the parts 2ˡR ≤ d(x,y) < 2^{l+1}R, l ≥ 0 (only 2ˡR ≤ 1/2 occur); there |κ| ≤ (τ/(2ˡR))·(2ˡR)^{-1}. Sum over l. ∎

**Lemma 0.** *Let p be a polynomial, n ∈ ℕ, B ≥ 0, and |p(λ)| ≤ Bλ^{-1}(1+λ)ⁿ for all λ > 0. Then |p(0)| ≤ 2n²B.*
Proof. Let B = 1 and R(φ) := s²p(s²)(1+s²)^{-n} with s = tan(φ/2). By hypothesis |R| ≤ 1. In particular s²p(s²) is a polynomial of degree ≤ 2n in s, and s^k(1+s²)^{-n} = sin^k(φ/2)cos^{2n−k}(φ/2), 0 ≤ k ≤ 2n, is a trigonometric polynomial in φ of degree ≤ n. By Bernstein's inequality |R″(0)| ≤ n². But R(φ) = (φ²/4)p(0)+O(φ³) at φ = 0, so R″(0) = p(0)/2. ∎ (This is Lemma 2.2 of Culiuc and Treil with another proof.)

## B1. The main proposition (sum over the larger arcs of one grid)

**Kernels.** k(x,y) (x output, y input) is one of the two kernels
 k(x,y) = 1/(x − ρy) with φ(x) = x (this is T_ρ), k(x,y) = 1/(ȳ − ρx̄) with φ(x) = x̄ (this is T_ρ*).
Let J be an arc with centre x_J. For x ∈ J and y with d(J,y) := inf_{x∈J}d(x,y) > 0
 (K1) |k(x,y) − k(x_J,y)| ≤ C|J| d(J,y)^{-2};
 (K2) k(x,y) = α_J(y) + β_J(y)φ(x) + k̃_J(x,y), |k̃_J(x,y)| ≤ C|J|² d(J,y)^{-3}, and |k̃_J(x,y) − k̃_J(x,y′)| ≤ C|J|²R^{-4}d(y,y′) if y,y′ lie in an arc L with |L| ≤ 1/2 and d(J,·) ≥ R on L.
Proof. For the first kernel put a = x_J − ρy, t = x − x_J, for the second a = ȳ − ρx̄_J, t = −ρ(x̄ − x̄_J). Then k = 1/(a+t) = 1/a − t/a² + t²/(a²(a+t)), |t| ≤ 2πd(x,x_J) ≤ π|J|, and |a|, |a+t| ≥ 2d(J,y) by (1.3). This gives (K1) and the first part of (K2) with k̃_J = t²/(a²(a+t)); the derivative of k̃_J in the arc length parameter of y is ≤ C|t|²(min(|a|,|a+t|))^{-4} ≤ C|J|²R^{-4} on L, and L contains the shorter arc between y and y′. ∎
Also |k| ≤ (1−ρ)^{-1}, so by (1.1) the operator Tf(x) = ∫k(x,y)dσ(y)f(y), i.e. ⟨Tf,g⟩_w = ∬k⟨dσ f, dw g⟩, is bounded from L²(σ) to L²(w); all sums and interchanges below are therefore legitimate. No bound below depends on ρ.

**Setting.** σ, w are d×d matrix measures on 𝕋, 𝒟 is a dyadic grid, h ≥ 1 and m ≥ 0 are integers. For Q ∈ 𝒟_j, 0 ≤ j ≤ m, let 𝒥(Q) be a finite (possibly empty) family of disjoint arcs J ⊂ Q, |J| = 2^{-h}|Q|, such that
 (2.1) d(J,y) ≥ |J|^γ|P|^{1−γ} for all P ∈ 𝒟 with Q ⊆ P ≠ 𝕋 and all y ∉ P.
For J ∈ 𝒥(Q) let B_J be an orthogonal projection in L²(w) whose range consists of functions vanishing outside J, with
 (2.2) B_J(1_J(e₀ + φe₁)) = 0 for all e₀,e₁ ∈ ℂᵈ,
and let the ranges of all these B_J (all Q, all J) be mutually orthogonal. B[Q] := Σ_{J∈𝒥(Q)}B_J. For generations > m put B[Q] = 0. For f ∈ L²(σ) let E_jf be the orthogonal projection of f in L²(σ) onto the functions that are constant on every Q ∈ 𝒟_j. Let
 𝔱 = sup{‖T(1_S e)‖_w : S ∈ 𝒟, e ∈ ℂᵈ, ⟨σ(S)e,e⟩ ≤ 1}.

> **Proposition 1.** Σ_{j=0}^m Σ_{Q∈𝒟_j} ‖B[Q] T E_j f‖_w² ≤ C d⁴(𝒜₀(σ,w) + 𝔱)² ‖f‖_σ² for all f ∈ L²(σ).

**Averages, kernels of matrices.** Let μ_Q = ∫_Q dσ f. If σ(Q)e = 0, then 1_Qe = 0 in L²(σ), so ⟨μ_Q,e⟩ = 0; hence μ_Q ∈ ran σ(Q), and with f_Q := σ(Q)^†μ_Q (pseudo-inverse) we have σ(Q)f_Q = μ_Q and E_jf = f_Q on Q ∈ 𝒟_j. Changing f_Q by a vector of ker σ(Q) does not change 1_Qf_Q ∈ L²(σ). Let 𝔼 = ran σ(𝕋). Since σ(E) ≤ σ(𝕋), all σ(E) vanish on 𝔼^⊥ and map into 𝔼; since M_Q ≥ 4^{-j}σ(𝕋) for Q ∈ 𝒟_j, M_Q is invertible on 𝔼. *M_Q^{-1}, M_Q^{-1/2} mean the inverses on 𝔼, extended by 0 to 𝔼^⊥.* We use repeatedly: if 0 ≤ G ≤ H, H invertible on 𝔼, G = 0 on 𝔼^⊥, then GH^{-1}G ≤ G (because ‖G^{1/2}H^{-1/2}‖ ≤ 1).

**Tail operators.** For Q ⊊ P, v ∈ ℂᵈ: a_{P,Q}v := B[Q]T(1_{P∖P[Q]}v). For Q ⊆ S: e_{S,Q}v := B[Q]T(1_{𝕋∖S}v) = Σ_{P⊋S}a_{P,Q}v.

## B2. Lemma 1 (what follows from A₂ alone)

Let θ := 2^{-13/4} < 1/4, M_S^θ := Σ_{P⊇S}θ^{d(P,S)}σ(P) (so σ(S) ≤ M_S^θ ≤ M_S), and
 q_l(P;v) := Σ_{W∈𝒟, W⊆P, d(P,W)=l} |M_P^{-1/2}σ(W)v|², 𝒬_P(v) := Σ_{l≥1}2^{-l/2}q_l(P;v).

> **Lemma 1.** (i) Σ_{Q⊂P, d(P,Q)=k}‖a_{P,Q}v‖² ≤ C𝒜₀²2^{-3k}𝒬_P(v), k ≥ 1. (ii) Σ_{Q⊆S, d(S,Q)=k}‖e_{S,Q}v‖² ≤ C𝒜₀²2^{-3k}⟨M_S^θv,v⟩, k ≥ 0.

Proof. Let Q ⊊ P, P′ := P∖P[Q] (an arc of 𝒟, |P′| = |P|/2 ≤ 1/2), g ∈ L²(w), g_J = B_Jg. The functions α_J(y)+β_J(y)φ(x) of (K2) do not contribute to ⟨T(1_{P′}v), g_J⟩_w: with u₀ = ∫_{P′}α_Jdσ v, u₁ = ∫_{P′}β_Jdσ v the contribution is ⟨1_J(u₀+φu₁), g_J⟩_w = 0 by (2.2). Hence
 (2.3) ⟨a_{P,Q}v, g⟩_w = Σ_{J∈𝒥(Q)}∬_{x∈J,y∈P′} k̃_J(x,y)⟨dσ(y)v, dw(x)g_J(x)⟩ = ∫_{P′}⟨dσ(y)v, F(y)⟩, F(y) = Σ_J∫_J \overline{k̃_J(x,y)} dw(x)g_J(x).
By (2.1) for P[Q], d(J,y) ≥ R := |J|^γ|P[Q]|^{1−γ} ≥ ½|J|^γ|P|^{1−γ} for y ∈ P′.
(i) By (1.2) with G = M_P and (K2), for y,y′ ∈ P′,
 |M_P^{1/2}F(y)| ≤ N, |M_P^{1/2}(F(y)−F(y′))| ≤ N d(y,y′)/|P|, N := C|J|²|P|R^{-4}(tr M_Pw(Q))^{1/2}‖B[Q]g‖_w.
For W ∈ 𝒟, W ⊆ P′, choose a point c_W ∈ W. For y ∈ P′ telescope F(y) = F(c_{P′}) + Σ_{l≥1}[F(c_{W_{l+1}(y)}) − F(c_{W_l(y)})], where W_l(y) ∋ y is the arc of 𝒟 with d(P,W_l(y)) = l; the series converges uniformly. So
 ⟨a_{P,Q}v,g⟩_w = ⟨σ(P′)v,F(c_{P′})⟩ + Σ_{l≥1}Σ_{W⊂P′,d(P,W)=l+1}⟨σ(W)v, F(c_W)−F(c_{Ŵ})⟩.
Here |⟨σ(W)v,F(c_W)−F(c_Ŵ)⟩| ≤ |M_P^{-1/2}σ(W)v|·2^{-l}N, and there are 2ˡ arcs W for given l. By Cauchy–Schwarz
 |⟨a_{P,Q}v,g⟩_w| ≤ N(q₁(P;v)^{1/2} + Σ_{l≥1}2^{-l/2}q_{l+1}(P;v)^{1/2}) ≤ CN𝒬_P(v)^{1/2}.
Since γ = 1/8, |J|²|P|R^{-4} ≤ 16|J|^{3/2}|P|^{-5/2} = 16|P|^{-1}2^{-3(k+h)/2} for k = d(P,Q). As a_{P,Q}v ∈ ran B[Q], we get ‖a_{P,Q}v‖² ≤ C|P|^{-2}2^{-3k}tr(M_Pw(Q))𝒬_P(v). Sum over Q: Σ_Q tr(M_Pw(Q)) ≤ tr(M_Pw(P)) ≤ 𝒜₀²|P|².
(ii) By (2.3), (1.1) and (K2), ‖a_{P,Q}v‖ ≤ C|J|²R^{-3}(tr σ(P)w(Q))^{1/2}⟨σ(P)v,v⟩^{1/2}, and |J|²R^{-3} ≤ 8|J|^{13/8}|P|^{-21/8} = 8|P|^{-1}2^{-13(d(P,Q)+h)/8}. Let P_i be the ancestor of S with d(P_i,S) = i ≥ 1; then |P_i| = 2ⁱ|S|, d(P_i,Q) = k+i and
 ‖e_{S,Q}v‖ ≤ C|S|^{-1}2^{-13k/8} Σ_{i≥1} 2^{-i}(tr σ(P_i)w(Q))^{1/2} · 2^{-13i/8}⟨σ(P_i)v,v⟩^{1/2} ≤ C|S|^{-1}2^{-13k/8}(tr M_Sw(Q))^{1/2}⟨M_S^θv,v⟩^{1/2}.
Square, sum over Q ⊆ S with d(S,Q) = k and use tr(M_Sw(S)) ≤ 𝒜₀²|S|². ∎

## B3. Lemma 2 (averages with respect to the tail matrices)

Fix S ∈ 𝒟 and f ∈ L²(σ). For Q ∈ 𝒟, Q ⊆ S, let
 u_Q := Σ_{Q⊆P⊆S}4^{-d(P,Q)}μ_P, z_Q := M_Q^{-1}u_Q ∈ 𝔼, z_Ŝ := 0, δ_Q := z_Q − z_Q̂.
(We call z_Q the *S-averages* of f. For S = 𝕋 the symbol 𝕋̂ is formal, M_𝕋̂ := 0. M_Q contains the terms σ(P) with P ⊋ S, u_Q does not contain μ_P with P ⊋ S.) Thus, with u_Ŝ := 0, u_Q = μ_Q + ¼u_Q̂, M_Q = σ(Q) + ¼M_Q̂, u_Q = M_Qz_Q for all Q ⊆ S, and u_Q̂ = M_Q̂z_Q̂. Consequently
 (3.1) μ_Q − σ(Q)z_Q = ¼M_Q̂(z_Q − z_Q̂) = ¼M_Q̂δ_Q, Q ⊆ S.

> **Lemma 2.** (i) Σ_{Q⊆S}⟨M_Qδ_Q,δ_Q⟩ ≤ ‖1_Sf‖_σ².
> (ii) Let ℋ_Q be Hilbert spaces and L_Q: ℂᵈ → ℋ_Q (Q ⊆ S) linear maps, only finitely many ≠ 0, with Σ_{R⊆Q}‖L_Re‖² ≤ ⟨M_Q^θe,e⟩ for all Q ⊆ S, e ∈ ℂᵈ. Then Σ_{Q⊆S}‖L_Qz_Q‖² ≤ 16d²‖1_Sf‖_σ².

Proof. We prove a common generalization. In (ii) let S_Q := Σ_{R⊆Q}L_R*L_R; so S_Q ≤ M_Q^θ and Σ_{C∈ch(Q)}S_C = S_Q − L_Q*L_Q. For λ ≥ 0 put
 σ_λ(Q) := σ(Q)+λS_Q, N_Q := Σ_{Q⊆P⊆S}4^{-d(P,Q)}S_P, M_Q(λ) := M_Q+λN_Q (Q ⊆ S), M_Ŝ(λ) := M_Ŝ.
Then M_Q(λ) = σ_λ(Q)+¼M_Q̂(λ) for Q ⊆ S. (For (i) take L_Q = 0.) Moreover
 N_Q ≤ Σ_{P⊇Q}4^{-d(P,Q)}Σ_{P′⊇P}θ^{d(P′,P)}σ(P′) = Σ_{P′⊇Q}4^{-d(P′,Q)}σ(P′)Σ_{i=0}^{d(P′,Q)}(4θ)^i ≤ K₁M_Q, K₁ := (1−4θ)^{-1} < 2.
Let z_Q(λ) := M_Q(λ)^{-1}u_Q, z_Ŝ(λ) := 0, F_Q(λ) := ⟨u_Q,z_Q(λ)⟩ ≥ 0, G_Q(λ) := F_Q(λ) − ¼F_Q̂(λ), δ_Q(λ) := z_Q(λ)−z_Q̂(λ). For every z ∈ 𝔼
 F_Q(λ) = 2Re⟨u_Q,z⟩ − ⟨M_Q(λ)z,z⟩ + ⟨M_Q(λ)(z_Q(λ)−z), z_Q(λ)−z⟩. (3.2)
Insert u_Q = μ_Q+¼u_Q̂ and M_Q(λ) = σ_λ(Q)+¼M_Q̂(λ) in (3.2) for Q. With z = z_Q̂(λ), and with z = z_Q(λ) together with (3.2) for Q̂ (whose last term is ≥ 0), we get for Q ⊆ S
 G_Q(λ) = 2Re⟨μ_Q,z_Q̂(λ)⟩ − ⟨σ_λ(Q)z_Q̂(λ),z_Q̂(λ)⟩ + ⟨M_Q(λ)δ_Q(λ),δ_Q(λ)⟩, (3.3)
 G_Q(λ) ≤ 2Re⟨μ_Q,z_Q(λ)⟩ − ⟨σ_λ(Q)z_Q(λ),z_Q(λ)⟩ ≤ ‖1_Qf‖_σ². (3.4)
(The last step: the middle term is ≤ ‖1_Qf‖² − ‖1_Q(f−z_Q(λ))‖².) Sum (3.3) over the children of Q, use μ_Q = Σμ_C, Σ_Cσ_λ(C) = σ_λ(Q) − λL_Q*L_Q, and then (3.4) for Q:
 Σ_{C∈ch(Q)}G_C(λ) ≥ G_Q(λ) + λ‖L_Qz_Q(λ)‖² + Σ_{C∈ch(Q)}⟨M_C(λ)δ_C(λ),δ_C(λ)⟩. (3.5)
By (3.3) for Q = S, G_S(λ) = ⟨M_S(λ)δ_S(λ),δ_S(λ)⟩. Iterate (3.5) from S down to generation n and use (3.4) there; as n → ∞,
 λΣ_{Q⊆S}‖L_Qz_Q(λ)‖² + Σ_{Q⊆S}⟨M_Q(λ)δ_Q(λ),δ_Q(λ)⟩ ≤ ‖1_Sf‖_σ². (3.6)
λ = 0 gives (i). For (ii) we have to go from λ > 0 to λ = 0. Work on 𝔼 (dim 𝔼 ≤ d; S_Q, N_Q vanish on 𝔼^⊥ because S_Q ≤ M_Q^θ). Let D_Q = M_Q^{-1/2}N_QM_Q^{-1/2}, 0 ≤ D_Q ≤ K₁. Then z_Q(λ) = M_Q^{-1/2}(I+λD_Q)^{-1}M_Q^{-1/2}u_Q, so det(I+λD_Q)L_Qz_Q(λ) is a polynomial in λ with coefficients in ℋ_Q (cofactors), and 1 ≤ det(I+λD_Q) ≤ (1+K₁λ)ᵈ for λ ≥ 0. Hence p(λ) := Σ_{Q⊆S}det(I+λD_Q)²‖L_Qz_Q(λ)‖² (λ real; a finite sum) is a polynomial, and by (3.6) 0 ≤ p(λ) ≤ λ^{-1}(1+K₁λ)^{2d}‖1_Sf‖_σ² for λ > 0. Lemma 0 for p(λ/K₁), n = 2d, gives Σ_Q‖L_Qz_Q‖² = p(0) ≤ 8d²K₁‖1_Sf‖_σ² ≤ 16d²‖1_Sf‖_σ². ∎

## B4. Lemma 3 (the error terms are summable)

> **Lemma 3.** Let S ∈ 𝒟, f ∈ L²(σ), z_Q the S-averages of f, f_Q = σ(Q)^†μ_Q. Then Σ_{P⊆S}𝒬_P(f_P − z_P) ≤ C‖1_Sf‖_σ².

Proof. Let l ≥ 1, P ⊆ S, W ⊂ P with d(P,W) = l. Write
 σ(W)(f_P−z_P) = σ(W)(f_P−f_W) + (μ_W−σ(W)z_W) + σ(W)(z_W−z_P).
*First term.* As σ(W) ≤ M_P, |M_P^{-1/2}σ(W)v|² ≤ ⟨σ(W)v,v⟩. If P ∈ 𝒟_j then Σ_W⟨σ(W)(f_P−f_W),f_P−f_W⟩ = ‖1_P(E_{j+l}f−E_jf)‖_σ² = Σ_{i=1}^l‖1_Pd_{j+i}‖_σ², where d_n = E_nf−E_{n−1}f. Summing over P ⊆ S we get ≤ l‖1_Sf‖_σ², since the functions 1_Sd_n, n > gen(S), are orthogonal projections of 1_Sf onto mutually orthogonal spaces.
*Second term.* By (3.1) it is ¼M_Ŵδ_W, and Ŵ ⊆ P. Splitting the sum for M_Ŵ at P, M_Ŵ ≤ (4/3)σ(P) + M_P ≤ (7/3)M_P. Hence |M_P^{-1/2}·¼M_Ŵδ_W|² ≤ (7/48)⟨M_Ŵδ_W,δ_W⟩ ≤ (7/12)⟨M_Wδ_W,δ_W⟩ (M_Ŵ ≤ 4M_W). For given l each W occurs for one P only; by Lemma 2(i) the sum over P, W is ≤ ‖1_Sf‖_σ².
*Third term.* z_W−z_P = Σ_{W⊆R⊊P}δ_R has l summands, so Σ_W|M_P^{-1/2}σ(W)(z_W−z_P)|² ≤ Σ_W⟨σ(W)(z_W−z_P),z_W−z_P⟩ ≤ lΣ_{R⊊P,d(P,R)≤l}⟨σ(R)δ_R,δ_R⟩. In the sum over P ⊆ S each R occurs at most l times; so we get ≤ l²Σ_{R⊆S}⟨M_Rδ_R,δ_R⟩ ≤ l²‖1_Sf‖_σ².
Together Σ_{P⊆S}q_l(P;f_P−z_P) ≤ 3(l+1+l²)‖1_Sf‖_σ². Multiply by 2^{-l/2} and sum over l ≥ 1. ∎

## B5. Lemma 4 (matrix Carleson embedding with contractive transport)

For Q ∈ 𝒟 let J_Q := I − M_Q^{-1}σ(Q) on 𝔼. Since M_Q = σ(Q)+¼M_Q̂, also J_Q = ¼M_Q^{-1}M_Q̂; J_𝕋 = 0; J_Qv = v for v ∈ ker σ(Q). For R ⊆ S let J_{R,S} := J_R̂ ⋯ J_S (the product over the arcs P with R ⊊ P ⊆ S, the largest arc acts first), J_{S,S} := I. So J_{R,S} = J_{R,C}J_S for R ⊆ C ∈ ch(S). With ϱ = M_Q^{-1/2}σ(Q)M_Q^{-1/2}, 0 ≤ ϱ ≤ I,
 J_Q*σ(Q)J_Q = M_Q^{1/2}(I−ϱ)ϱ(I−ϱ)M_Q^{1/2} ≤ M_Q^{1/2}ϱM_Q^{1/2} = σ(Q), (5.1)
i.e. J_Q is a contraction from (𝔼, ⟨σ(Q)·,·⟩) to ⊕_{C∈ch(Q)}(𝔼, ⟨σ(C)·,·⟩).

> **Lemma 4.** Let f ∈ L²(σ), z_Q the 𝕋-averages of f (Lemma 2 with S = 𝕋), v_Q := f_Q − z_Q̂ (so v_𝕋 = f_𝕋). Let 𝒞_Q: 𝔼 → ℋ_Q be linear, 𝒞_Q = 0 on ker σ(Q), only finitely many ≠ 0, and suppose
> (5.2) Σ_{R⊆S}‖𝒞_R J_{R,S}v‖² ≤ ⟨σ(S)v,v⟩ for all S ∈ 𝒟, v ∈ 𝔼.
> Then Σ_{Q∈𝒟}‖𝒞_Qv_Q‖² ≤ 8d²‖f‖_σ².

Proof. *The recursion for v_Q.* By (3.1), M_Qz_Q = σ(Q)f_Q+¼M_Q̂z_Q̂, hence M_Q(f_Q−z_Q) = ¼M_Q̂(f_Q−z_Q̂), i.e. f_Q − z_Q = J_Qv_Q. So for C ∈ ch(Q)
 v_C = J_Qv_Q + (f_C−f_Q), Σ_{C∈ch(Q)}σ(C)(f_C−f_Q) = μ_Q−σ(Q)f_Q = 0. (5.3)
*The functional.* Let ⟨S_Qv,v⟩ := Σ_{R⊆Q}‖𝒞_RJ_{R,Q}v‖². Then S_Q ≤ σ(Q) by (5.2) and
 S_Q = 𝒞_Q*𝒞_Q + J_Q*(Σ_{C∈ch(Q)}S_C)J_Q. (5.4)
For λ ≥ 0 let F_Q(λ) := max_{y∈𝔼}{2Re⟨σ(Q)v_Q,y⟩ − ⟨(σ(Q)+λS_Q)y,y⟩}. The maximum is attained at
 y_Q(λ) := σ(Q)^{†1/2}(I+λD_Q)^{-1}σ(Q)^{1/2}v_Q, D_Q := σ(Q)^{†1/2}S_Qσ(Q)^{†1/2}, 0 ≤ D_Q ≤ I
(note that S_Q = σ(Q)^{1/2}D_Qσ(Q)^{1/2} because S_Q ≤ σ(Q)), and 0 ≤ F_Q(λ) ≤ F_Q(0) = ⟨σ(Q)v_Q,v_Q⟩. Let y = y_Q(λ), Δ_Q := σ(Q)−J_Q*σ(Q)J_Q ≥ 0. Insert the vector J_Qy into the definition of F_C(λ) for both children C and use (5.3), (5.4):
 Σ_CF_C(λ) ≥ 2Re⟨σ(Q)J_Qv_Q,J_Qy⟩ − ⟨σ(Q)J_Qy,J_Qy⟩ − λ⟨S_Qy,y⟩ + λ‖𝒞_Qy‖²
 = F_Q(λ) + λ‖𝒞_Qy‖² − {2Re⟨Δ_Qv_Q,y⟩−⟨Δ_Qy,y⟩} ≥ F_Q(λ)+λ‖𝒞_Qy_Q(λ)‖² − ⟨Δ_Qv_Q,v_Q⟩. (5.5)
On the other hand by (5.3), as the mixed terms vanish,
 Σ_C⟨σ(C)v_C,v_C⟩ = ⟨σ(Q)v_Q,v_Q⟩ − ⟨Δ_Qv_Q,v_Q⟩ + Σ_C⟨σ(C)(f_C−f_Q),f_C−f_Q⟩. (5.6)
Sum (5.5) and (5.6) over all Q of generation < n. With d_i = E_if−E_{i−1}f,
 λΣ_{gen Q<n}‖𝒞_Qy_Q(λ)‖² ≤ Σ_{gen Q=n}F_Q(λ) − F_𝕋(λ) + Σ_{gen Q<n}⟨Δ_Qv_Q,v_Q⟩
 ≤ Σ_{gen Q=n}⟨σ(Q)v_Q,v_Q⟩ + Σ_{gen Q<n}⟨Δ_Qv_Q,v_Q⟩ = ⟨σ(𝕋)f_𝕋,f_𝕋⟩ + Σ_{i=1}^n‖d_i‖_σ² ≤ ‖f‖_σ².
So λΣ_Q‖𝒞_Qy_Q(λ)‖² ≤ ‖f‖_σ² for all λ > 0. *From λ > 0 to λ = 0.* det(I+λD_Q)𝒞_Qy_Q(λ) is a polynomial in λ, and 1 ≤ det(I+λD_Q) ≤ (1+λ)ᵈ. So p(λ) := Σ_Qdet(I+λD_Q)²‖𝒞_Qy_Q(λ)‖² is a polynomial with 0 ≤ p(λ) ≤ λ^{-1}(1+λ)^{2d}‖f‖_σ² for λ > 0, and Lemma 0 gives Σ_Q‖𝒞_Qy_Q(0)‖² = p(0) ≤ 8d²‖f‖_σ². Finally y_Q(0) is the orthogonal projection of v_Q onto ran σ(Q), so 𝒞_Qy_Q(0) = 𝒞_Qv_Q. ∎

*Remark.* If M_Q̂ is replaced by ∞ (i.e. J_Q = I), Lemma 4 is the matrix Carleson embedding theorem of Culiuc and Treil, with their proof. The new point is that orthogonal increments and contractive transport suffice.

## B6. Proof of Proposition 1

**Step 1 (replace E_jf by the averages on the ancestors).** Let d₀ = E₀f, d_i = E_if−E_{i−1}f. For Q ∈ 𝒟_j let P_i(Q) be the ancestor of Q in 𝒟_i, i ≤ j. On P_i(Q) the function d_i equals f_{P_i}−f_{P_{i−1}} (and d₀ = f_{P_0}), and by Abel summation Σ_{i=0}^j1_{P_i}d_i = 1_Qf_Q+Σ_{i<j}1_{P_i∖P_{i+1}}f_{P_i}. So with
 X_Q := B[Q]T(1_Qf_Q) + Σ_{P⊋Q}a_{P,Q}f_P
we have B[Q]TE_jf = X_Q+Σ_{i=1}^jB[Q]T(1_{𝕋∖P_i(Q)}d_i). (6.1)
Let V_{j,i} := Σ_{Q∈𝒟_j}B[Q]T(1_{𝕋∖P_i(Q)}d_i), 1 ≤ i ≤ j. For g ∈ L²(w), since ∫dw B_Jg = 0 by (2.2), ⟨V_{j,i},g⟩_w = ∬κ⟨dσ d_i, dw Σ_JB_Jg⟩ with κ(x,y) = k(x,y)−k(x_J,y) for x ∈ J ∈ 𝒥(Q), Q ∈ 𝒟_j, y ∉ P_i(Q), and κ = 0 otherwise. By (2.1), d(J,y) ≥ R_{ji} := |J|^γ2^{-i(1−γ)} ≥ |J| there, so d(x,y) ≤ d(J,y)+|J| ≤ 2d(J,y), and (K1) gives |κ| ≤ C|J|d(x,y)^{-2}1_{d(x,y)≥R_{ji}}. By (1.5), with |J| = 2^{-j-h},
 ‖V_{j,i}‖_w ≤ C𝒜₀|J|/R_{ji}‖d_i‖_σ ≤ C𝒜₀2^{-(1−γ)(j−i)}‖d_i‖_σ.
For fixed j−i = n the vectors V_{i+n,i} are mutually orthogonal, so by Minkowski's inequality
 ‖Σ_{j≤m}Σ_{i=1}^jV_{j,i}‖_w ≤ Σ_{n≥0}(Σ_i‖V_{i+n,i}‖²)^{1/2} ≤ C𝒜₀‖f‖_σ.
Since the ranges of the B[Q] are orthogonal, it remains to prove Σ_Q‖X_Q‖_w² ≤ Cd⁴(𝒜₀+𝔱)²‖f‖_σ².

**Step 2 (indicator tests with tails).** For Q ∈ 𝒟, e ∈ ℂᵈ,
 Σ_{R⊊Q}‖B[R]T(1_𝕋e)‖_w² ≤ C(𝒜₀+𝔱)²⟨M_Q^θe,e⟩. (6.2)
Indeed B[R]T(1_𝕋e) = B[R]T(1_Qe)+e_{Q,R}e. As the ranges of the B[R] are orthogonal, Σ_{R⊆Q}‖B[R]T(1_Qe)‖² ≤ ‖T(1_Qe)‖_w² ≤ 𝔱²⟨σ(Q)e,e⟩ ≤ 𝔱²⟨M_Q^θe,e⟩; and Σ_{R⊊Q}‖e_{Q,R}e‖² ≤ C𝒜₀²⟨M_Q^θe,e⟩ by Lemma 1(ii) (sum over k ≥ 1).

**Step 3 (the maps 𝒞_Q := B[Q]T1_Q satisfy (5.2) up to a constant).** Let 𝒞_Qe := B[Q]T(1_Qe), e ∈ 𝔼. If σ(Q)e = 0 then 1_Qe = 0 in L²(σ) and 𝒞_Qe = 0. *Claim:*
 Σ_{R⊆S}‖𝒞_RJ_{R,S}v‖_w² ≤ Cd²(𝒜₀+𝔱)²⟨σ(S)v,v⟩, S ∈ 𝒟, v ∈ 𝔼. (6.3)
Let f := 1_Sv and let ζ_Q (Q ⊆ S) be the S-averages of this f (Lemma 2), ζ_Ŝ = 0. Here μ_Q = σ(Q)v for Q ⊆ S. By (3.1), M_Qζ_Q = σ(Q)v+¼M_Q̂ζ_Q̂, so v−ζ_Q = J_Q(v−ζ_Q̂) for Q ⊆ S, and by induction
 J_{R,S}v = v − ζ_R̂, R ⊆ S. (6.4)
Next, B[R]T(1_Rv) = B[R]T(1_Sv) − Σ_{R⊊P⊆S}a_{P,R}v and B[R]T(1_Rζ_R̂) = B[R]T(1_𝕋ζ_R̂) − Σ_{P⊋R}a_{P,R}ζ_R̂. Subtract:
 𝒞_RJ_{R,S}v = B[R]T(1_Sv) − B[R]T(1_𝕋ζ_R̂) − Σ_{R⊊P⊆S}a_{P,R}(v−ζ_P) + Σ_{P⊋R}a_{P,R}(ζ_R̂−ζ′_P),
where ζ′_P := ζ_P for P ⊆ S and ζ′_P := 0 = ζ_Ŝ for P ⊋ S. Since ζ_R̂−ζ′_P = Σδ_{R′}, the sum over the R′ with R̂ ⊆ R′ ⊆ S and R′ ⊊ P, the last sum equals Σ_{R̂⊆R′⊆S}Σ_{P⊋R′}a_{P,R}δ_{R′} = Σ_{R̂⊆R′⊆S}e_{R′,R}δ_{R′}. So
 𝒞_RJ_{R,S}v = B[R]T(1_Sv) − B[R]T(1_𝕋ζ_R̂) − Σ_{R⊊P⊆S}a_{P,R}(v−ζ_P) + Σ_{R̂⊆R′⊆S}e_{R′,R}δ_{R′}. (6.5)
(For R = S only the first term is present.) We sum the squares over R ⊆ S.
 *Term 1:* ≤ ‖T(1_Sv)‖_w² ≤ 𝔱²⟨σ(S)v,v⟩.
 *Term 2:* put L_Qe := (B[R]T(1_𝕋e))_{R∈ch(Q)} for Q ⊆ S. Then Σ_{Q′⊆Q}‖L_{Q′}e‖² = Σ_{R⊊Q}‖B[R]T(1_𝕋e)‖², and by (6.2) and Lemma 2(ii), Σ_{R⊊S}‖B[R]T(1_𝕋ζ_R̂)‖² = Σ_{Q⊆S}‖L_Qζ_Q‖² ≤ Cd²(𝒜₀+𝔱)²‖1_Sv‖_σ².
 *Term 3:* for fixed k = d(P,R) ≥ 1 there is at most one P for each R. By Lemma 1(i) and Lemma 3 (for f = 1_Sv; f_P−v ∈ ker σ(P), and neither a_{P,R} nor 𝒬_P sees ker σ(P)), Σ_{P⊆S}Σ_{d(P,R)=k}‖a_{P,R}(v−ζ_P)‖² ≤ C𝒜₀²2^{-3k}Σ_{P⊆S}𝒬_P(v−ζ_P) ≤ C𝒜₀²2^{-3k}‖1_Sv‖_σ². By Minkowski's inequality in k, the sum over R of the squared norms of term 3 is ≤ C𝒜₀²⟨σ(S)v,v⟩.
 *Term 4:* for fixed k = d(R′,R) ≥ 1, by Lemma 1(ii), M^θ ≤ M and Lemma 2(i), Σ_{R′⊆S}Σ_{d(R′,R)=k}‖e_{R′,R}δ_{R′}‖² ≤ C𝒜₀²2^{-3k}Σ_{R′⊆S}⟨M_{R′}δ_{R′},δ_{R′}⟩ ≤ C𝒜₀²2^{-3k}⟨σ(S)v,v⟩; Minkowski in k again.
This proves (6.3).

**Step 4 (end of the proof).** Now let f ∈ L²(σ) be arbitrary, z_Q its 𝕋-averages, δ_Q = z_Q−z_Q̂, v_Q = f_Q−z_Q̂. In the same way as (6.5) (write B[Q]T(1_Qz_Q̂) = B[Q]T(1_𝕋z_Q̂)−Σ_{P⊋Q}a_{P,Q}z_Q̂ and z_Q̂−z_P = Σ_{Q̂⊆R′⊊P}δ_{R′})
 X_Q = 𝒞_Qv_Q + B[Q]T(1_𝕋z_Q̂) + Σ_{P⊋Q}a_{P,Q}(f_P−z_P) − Σ_{Q̂⊆R′⊊𝕋}e_{R′,Q}δ_{R′}. (6.6)
(For Q = 𝕋: X_𝕋 = 𝒞_𝕋f_𝕋.) The sums over Q of the squared norms of the four terms are ≤ Cd⁴(𝒜₀+𝔱)²‖f‖_σ²:
 the first by (6.3) and Lemma 4; the second by (6.2) and Lemma 2(ii) with S = 𝕋 (same L_Q as in term 2); the third by Lemma 1(i), Lemma 3 with S = 𝕋 and Minkowski's inequality in k = d(P,Q) ≥ 1; the fourth by Lemma 1(ii), Lemma 2(i) with S = 𝕋 and Minkowski in k = d(R′,Q) ≥ 1. ∎ (Proposition 1)

*Only the A₂ constant and the tests on indicators 1_Se were used. The polynomials of degree 1 enter through (2.2), i.e. through the choice of the B_J, and – on the source side – through the lift in B7.*

## B7. The lift: polynomials of degree 1 as constants

Now σ, w are r×r and T = T_ρ. Let V(ζ) := (I_r, ζ̄I_r) (an r×2r matrix) and E: ℂʳ → ℂ^{2r}, Ee := (e,0); so V(ζ)E = I_r. Put
 σ̂(E₀) := ∫_{E₀}V*dσV, w̌(E₀) := E w(E₀) E* (2r×2r matrix measures).
- f̂ ↦ Vf̂ is a unitary map L²(σ̂) → L²(σ): it is isometric by definition, and (f,0) ↦ f shows that it is onto. It maps the constant vector 1_Qc, c = (e₀,e₁), to 1_Q(e₀+ζ̄e₁).
- ǧ ↦ E*ǧ is a unitary map L²(w̌) → L²(w); it maps 1_J(c₀+ξc₁), c_i ∈ ℂ^{2r}, to 1_J(E*c₀+ξE*c₁).
- For the kernel k = 1/(ξ−ρζ) and f = Vf̂, g = E*ǧ: ∬k⟨dσ̂ f̂, dw̌ ǧ⟩ = ∬k⟨E*V*dσVf̂, dw E*ǧ⟩ = ∬k⟨dσ f, dw g⟩. So the operator with the kernel k for the pair (σ̂,w̌) is unitarily equivalent to T_ρ.
- E*σ̂(I)E = σ(I). Hence tr(σ̂(I)w̌(I)) = tr(σ(I)w(I)), tr(M_Q[σ̂]w̌(Q)) = tr(M_Q[σ]w(Q)), and 𝒜₀(σ̂,w̌) = 𝒜₀(σ,w).
- The constant 𝔱 of Proposition 1 for (σ̂,w̌) is the supremum of ‖T_ρ(1_S(e₀+ζ̄e₁))‖_w/‖1_S(e₀+ζ̄e₁)‖_σ over S ∈ 𝒟, so 𝔱 ≤ 𝔗_ρ.
Let Π_j be the orthogonal projection of L²(σ) onto the functions which on every Q ∈ 𝒟_j have the form e₀+ζ̄e₁. It corresponds to the averaging E_j in L²(σ̂). So Proposition 1 with d = 2r and φ(x) = x reads:

> **Proposition 2.** Let 𝒥(Q), B_J, B[Q] be as in B1 for L²(w) (w is r×r), with B_J(1_J(e₀+ξe₁)) = 0 for e₀,e₁ ∈ ℂʳ. Then Σ_{j≤m}Σ_{Q∈𝒟_j}‖B[Q]T_ρΠ_jf‖_w² ≤ Cr⁴(𝒜₀(σ,w)+𝔗_ρ)²‖f‖_σ², f ∈ L²(σ).

In the same way, for T_ρ* with the kernel 1/(ξ̄−ρζ̄) (output ζ, input ξ), φ(ζ) = ζ̄, V(ξ) = (I_r, ξI_r), and with the roles of σ and w exchanged:

> **Proposition 2*.** If B_I are projections as in B1 in L²(σ), with B_I(1_I(e₀+ζ̄e₁)) = 0, and Π_j^w is the orthogonal projection of L²(w) onto the functions which on every Q ∈ 𝒟_j have the form e₀+ξe₁, then Σ_jΣ_{Q∈𝒟_j}‖B[Q]T_ρ*Π_j^wg‖_σ² ≤ Cr⁴(𝒜₀(w,σ)+𝔗_ρ*)²‖g‖_w².

## B8. Proof of Theorem 1

We may assume 𝒜 + 𝔗_ρ + 𝔗_ρ* < ∞. T = T_ρ is bounded; let 𝒩 := ‖T‖ < ∞. Let 𝒟 = 𝒟ᵃ (for σ) and 𝒟ʹ = 𝒟ᵇ (for w). Π_j is defined with 𝒟ᵃ, Π_j^w with 𝒟ᵇ. For I ∈ 𝒟_i let Δ_I := 1_I(Π_{i+1}−Π_i), and Δ_i := Π_{i+1}−Π_i = Σ_{I∈𝒟_i}Δ_I; for J ∈ 𝒟ʹ_j let Δ_J^w := 1_J(Π^w_{j+1}−Π^w_j), Δ_j^w = Σ_{J∈𝒟ʹ_j}Δ_J^w. These are orthogonal projections with mutually orthogonal ranges (Π_i ≤ Π_{i+1}). If f is continuous and s_j := f(c_Q) on Q ∈ 𝒟_j, c_Q ∈ Q, then ‖f−Π_jf‖_σ ≤ ‖f−s_j‖_σ → 0, since s_j → f uniformly; continuous functions are dense in L²(σ), so Π_jf → f for all f ∈ L²(σ). So f = Π₀f+Σ_IΔ_If, g = Π₀^wg+Σ_JΔ_J^wg.
Δ_J^w annihilates 1_J(e₀+ξe₁), and Δ_I annihilates 1_I(e₀+ζ̄e₁). On each child I′ of I, Δ_If has the form e₀+ζ̄e₁.

**Good and bad arcs.** Let h ∈ ℕ (an absolute constant, chosen below). J ∈ 𝒟ʹ is *good* if d(J,∂P) ≥ |J|^γ|P|^{1−γ} for all P ∈ 𝒟 with 2ʰ|J| ≤ |P| ≤ 1/2 (∂P = the two end points of P; d(J,∂P) the distance of the sets); otherwise it is bad. Good I ∈ 𝒟 are defined in the same way with respect to 𝒟ʹ.
Let a, b be independent and uniformly distributed on [0,1). Fix b and J ∈ 𝒟ʹ. If 2^{-i} ≥ 2ʰ|J|, i ≥ 1, the end points of the arcs of 𝒟_i are a+2^{-i}ℤ (mod 1), and the probability that one of them has distance < t := |J|^γ2^{-i(1−γ)} from J is at most 2ⁱ(|J|+2t) ≤ 3(2ⁱ|J|)^γ. Sum over i: P(J bad) ≤ 3Σ_{s≥h}2^{-γs} =: ε(h), and ε(h) → 0 as h → ∞. The same holds for I ∈ 𝒟 and fixed a.
Let f_good := Π₀f+Σ_{I good}Δ_If, f_bad := f−f_good, and similarly g_good, g_bad. As Δ_J^wg does not depend on a, E‖g_bad‖² = E_bΣ_J P_a(J bad)‖Δ_J^wg‖² ≤ ε(h)‖g‖²; similarly E‖f_bad‖² ≤ ε(h)‖f‖². [Measurability: Π_jf on an arc is a Borel function of the entries of the matrices ∫_IV*dσV and of the vectors ∫_IV*dσf, which are Borel functions of a; all functions of (a,b) below are limits of sums of products of such functions and of functions (a,b) ↦ ν((I₀+a)×(J₀+b)) with complex measures ν on 𝕋², which are Borel by Fubini's theorem.]
From ⟨Tf,g⟩ = ⟨Tf_good,g_good⟩+⟨Tf_bad,g_good⟩+⟨Tf,g_bad⟩ we get
 |⟨Tf,g⟩| ≤ sup_{a,b}|⟨Tf_good,g_good⟩| + 2ε(h)^{1/2}𝒩‖f‖‖g‖. (8.1)
We fix h with ε(h) ≤ 1/16. If we show, for all a, b,
 |⟨Tf_good,g_good⟩| ≤ K‖f‖_σ‖g‖_w, K = Cr^{5/2}(𝒜+𝔗_ρ+𝔗_ρ*), (8.2)
then 𝒩 ≤ K+𝒩/2, i.e. 𝒩 ≤ 2K (here 𝒩 < ∞ is used), and Theorem 1 is proved.

**Proof of (8.2).** Fix a, b and write f, g for f_good, g_good; so Δ_If = 0 for bad I and Δ_J^wg = 0 for bad J, and the norms did not increase. Let f° = f−Π₀f, g° = g−Π₀^wg. Then
 ⟨Tf,g⟩ = ⟨TΠ₀f,g⟩ + ⟨f°,T*Π₀^wg⟩ + ⟨Tf°,g°⟩.
Π₀f = 1_𝕋(e₀+ζ̄e₁) is a test function, so the first term is ≤ 𝔗_ρ‖f‖‖g‖; in the same way the second is ≤ 𝔗_ρ*‖f‖‖g‖. As Π_mf → f, Π_m^wg → g and T is bounded, the third is the limit for m → ∞ of
 Σ_{0≤i,j<m}⟨TΔ_if,Δ_j^wg⟩ = (I)+(II)+(III), (I): j ≥ i+h+1, (II): i ≥ j+h+1, (III): |i−j| ≤ h.

*(I).* Since Σ_{i=0}^{j−h−1}Δ_if = Π_{j−h}f°, (I) = Σ_{n=1}^{m−1−h}⟨TΠ_nf°,Δ^w_{n+h}g⟩. Let J ∈ 𝒟ʹ_{n+h} be good, n ≥ 1, and let P ∈ 𝒟_i, 1 ≤ i ≤ n. Then 2ʰ|J| ≤ |P| ≤ 1/2, so d(J,∂P) ≥ |J|^γ|P|^{1−γ} > 0; as J is connected, either J ⊂ P or J∩P = ∅. Hence J lies in exactly one Q ∈ 𝒟_n and in the ancestors of Q, |J| = 2^{-h}|Q|, and for Q ⊆ P ≠ 𝕋, y ∉ P we have d(J,y) ≥ d(J,∂P) ≥ |J|^γ|P|^{1−γ}, which is (2.1). So with 𝒥(Q) := {J ∈ 𝒟ʹ_{n+h} good, J ⊂ Q} for Q ∈ 𝒟_n, 1 ≤ n ≤ m−1−h, and 𝒥(Q) := ∅ for the other Q, and B_J := Δ_J^w, the hypotheses of Proposition 2 hold, and Δ^w_{n+h}g = Σ_{Q∈𝒟_n}B[Q]g. By Cauchy–Schwarz
 |(I)| ≤ (Σ_{n}Σ_{Q∈𝒟_n}‖B[Q]TΠ_nf°‖_w²)^{1/2}‖g‖_w ≤ Cr²(𝒜₀(σ,w)+𝔗_ρ)‖f‖_σ‖g‖_w.

*(II).* (II) = Σ_{n=1}^{m−1−h}⟨Δ_{n+h}f, T*Π_n^wg°⟩, and Proposition 2* (with the grid 𝒟ʹ, and B_I = Δ_I for good I) gives |(II)| ≤ Cr²(𝒜₀(w,σ)+𝔗_ρ*)‖f‖_σ‖g‖_w.

*(III).* Fix s = j−i ∈ [−h,h] and i, and let τ = max(2^{-i},2^{-j}). Call I ∈ 𝒟_i, J ∈ 𝒟ʹ_j near if d(I,J) < τ, and far otherwise. For each I there are at most 5·2ʰ near J, and vice versa. Δ_If = Σ_{I′∈ch(I)}1_{I′}Δ_If is a sum of two test functions; so ‖TΔ_If‖_w ≤ √2𝔗_ρ‖Δ_If‖_σ, and
 Σ_{near}|⟨TΔ_If,Δ_J^wg⟩| ≤ √2𝔗_ρΣ_{near}‖Δ_If‖‖Δ_J^wg‖ ≤ 5√2·2ʰ𝔗_ρ‖Δ_if‖_σ‖Δ_j^wg‖_w.
For far pairs use ∫dwΔ_J^wg = 0: Σ_{far}⟨TΔ_If,Δ_J^wg⟩ = ∬κ⟨dσΔ_if,dwΔ_j^wg⟩ with κ(ξ,ζ) = k(ξ,ζ)−k(ξ_J,ζ) for ξ ∈ J, ζ ∈ I, (I,J) far, and κ = 0 otherwise. Here d(J,ζ) ≥ τ ≥ |J|, d(ξ,ζ) ≤ 2d(J,ζ), and by (K1) |κ| ≤ Cτd(ξ,ζ)^{-2}1_{d(ξ,ζ)≥τ}. By (1.5) the sum is ≤ C𝒜₀‖Δ_if‖_σ‖Δ_j^wg‖_w. Summing over i (Cauchy–Schwarz) and over the 2h+1 values of s we get |(III)| ≤ C_h(𝒜₀(σ,w)+𝔗_ρ)‖f‖_σ‖g‖_w; h is an absolute constant.

Together with (1.4), i.e. 𝒜₀(σ,w), 𝒜₀(w,σ) ≤ 63r^{1/2}𝒜, this is (8.2). ∎ (Theorem 1, with C(r) = Cr^{5/2}, C absolute; more precisely ‖T_ρ‖ ≤ Cr²(r^{1/2}𝒜+𝔗_ρ+𝔗_ρ*).)

## B9. Remarks

1. *Level and differences.* Theorem 1 is proved as stated: tests on 1_I times polynomials of degree 1, first power of 𝒜+𝔗_ρ+𝔗_ρ*, with C(r) = Cr^{5/2}. No theorem on weighted inequalities, refereed or not, is used as a black box (only Bernstein's inequality for trigonometric polynomials). Random grids are due to Nazarov, Treil and Volberg, the trick with λ and the determinant to Culiuc and Treil, the use of cancellation against affine functions to Li, Shen, Volberg and Wick (arXiv:2612.32079).
2. The tests are only needed for the arcs of dyadic grids, and in Proposition 1 only for indicators.
3. For r = 1 this is a proof of the two-weight theorem for the Cauchy transform with tests of degree 1, without energy and without the distinction of regular arcs.

## B10. Checks made

- Numerical tests with random discrete matrix measures (d ≤ 4, very different sizes of the atoms): the identities (3.1), (5.3), (6.5), (6.6) hold up to rounding errors ((6.5) and (6.6) with true projections B_J in L²(w) for a shifted grid; since identities do not need it, with a weaker goodness condition), and (3.6) for several λ ∈ [0,20], Lemma 2 and the inequality λΣ‖𝒞_Qy_Q(λ)‖² ≤ ‖f‖² (λ = 0.1, 0.5, 1) of Lemma 4 were never violated. Lemma 1(i) was tested as a generalized eigenvalue problem over all v (d ≤ 3, J at the smallest distance allowed by (2.1), nearly degenerate directions, ρ up to 1−10^{-9}): the quotient of the two sides stays bounded (it is far below 1 with the constant C = 1). The tests decide nothing in the proof.
- Order of the constants: γ = 1/8, θ = 2^{-13/4} are fixed first; then h (absolute, ε(h) ≤ 1/16); the bounds of Lemmas 1–4 and of Propositions 1, 2 do not depend on h, m, ρ, a, b; only the comparable part (III) depends on h. The finiteness of ‖T_ρ‖ for fixed ρ is used once, to absorb the bad arcs.
- Degenerate cases: σ(Q) singular or 0 (pseudo-inverses; all maps vanish on ker σ(Q)), σ(𝕋) singular (reduction to 𝔼), atoms and common atoms (half-open arcs, no condition on boundaries; 𝒜 < ∞ forces σ({z})w({z}) = 0), S = 𝕋 (formal parent with M = 0).
