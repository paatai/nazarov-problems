Curated by Paata Ivanisvili

# N017, Part B3: one Riesz transform, p = 2, two ARBITRARY measures: the tests on 1_R and (y_i−c)1_R suffice

Constructor A. Started Wednesday 30 December 2026. *Second version:* constructor_B3.md (md5 ba96cab1…) with the corrections of the hostile audit (F1: the sums over the nested good cubes J in 6.3, 7.1(c), 7.4; F2: where positivity is used; F3, F4: constants, text for the sheet). [S] = `targets/two-weight-general-kernels/constructor_S.md` (frozen, audited; used: Lemmas 1-3 for matrix measures and the final averaging argument of Section 6), [A] = `constructor_A.md` (frozen; the scheme of its Section 5 is used, all changes are written out), [B] = `constructor_B.md` (frozen; used: proof of Theorem B1(ii)).

## B3.0. Claims

n ≥ 1, N = n+1; σ, w locally finite positive Borel measures on ℝⁿ, common point masses allowed. Cubes as in [A]. By a rotation of the names of the coordinates i = 1.

**Kernels.** k(x,y) = (x₁−y₁)K(x,y), K: {x ≠ y} → (0,∞),
  0 < K(x,y) ≤ C₀₀|x−y|^{−N}, |D_x^iD_y^jK(x,y)| ≤ C_{ij}K(x,y)|x−y|^{−i−j} for all i, j ≥ 0. (K)
Examples: K = |x−y|^{−n−1} (then k is the kernel of the Riesz transform R₁), K = Ω′((x−y)/|x−y|)|x−y|^{−n−1} with 0 < Ω′ ∈ C^∞(S^{n−1}).

> **Theorem B8.** Let k(x,y) = (x₁−y₁)K(x,y) with (K) and K(x,y) ≥ c₀|x−y|^{−n−1}. For all pairs σ, w the smooth truncations T_{a,b} (Part A, Section 0) are bounded from L²(σ) to L²(w) uniformly in a, b if and only if, uniformly in a, b, for all cubes R and α, β ∈ ℂ
>   ‖T_{a,b}(1_R(α+βy₁))‖_{L²(w)} ≤ C‖1_R(α+βy₁)‖_{L²(σ)}, ‖T*_{a,b}(1_R(α+βx₁))‖_{L²(σ)} ≤ C‖1_R(α+βx₁)‖_{L²(w)}. (T)
> The norms and the best constants in (T) are comparable (constants depend on n, c₀, C_{ij}).

So for one Riesz transform it is enough to test, for every cube, the two functions 1_R and (y₁−c_R)1_R, c_R the mean of y₁ on R (they are orthogonal, see [B2], B2.3). Polynomials of higher degree ([B], Corollary B2) are not needed.

> **Theorem B9 (the estimate behind it).** Let k = (x₁−y₁)K with (K), K bounded, K(x,y) = O(|x−y|^{−A₁}) for |x−y| → ∞ with some A₁ > N+n. Let 𝒜 be the constant of [B] for P = x₁−y₁,
>   𝒜² = sup_R∫_R∫(x₁−y₁)²(ℓ(R)+|y−c_R|)^{−2N}dσ(y)dw(x)+sup_R∫_R∫(x₁−y₁)²(ℓ(R)+|x−c_R|)^{−2N}dw(x)dσ(y),
> and let 𝒯, 𝒯* be the best constants in (T) for this k. Then ‖T‖_{L²(σ)→L²(w)} ≤ C(𝒜+𝒯+𝒯*), C = C(n,C_{ij}). (No lower bound for K is used, only K > 0 and (K).)

*Where positivity of K enters:* (1) through (K), which has K itself on the right side: log K is Lipschitz on the scale |x−y|. This is used in (6.3) (|D^eK| ≤ CK|x−y|^{−|e|}, K(x_Q,y) ≤ CK(x,y)), in (6.6) and in (7.8). (2) The sign of (x₁−y₁)K is the sign of x₁−y₁: definition of E^±_R, 7.1(a), (7.4)–(7.6). (3) (7.7), where an inequality is multiplied by K(z,y) > 0. All this concerns the monomials with e₁ = 0, which exist only for n ≥ 2. Without positivity Lemma 7.1 is false (example in the audit). By Proposition B7 of [B2] some such information is needed. The functions (y₁−c_R)1_R cannot be omitted (`constructor_B4.md`, Proposition B11).

**Theorem B9 ⟹ Theorem B8.** Necessity is trivial. Let (T) hold with the constant K₃ for all T_{a,b}. By [B], proof of Theorem B1(ii) (only functions 1_S(α+βy₁), 1_S(α+βx₁) are tested there) 𝒜 ≤ CK₃. Let A₀ = N+1 and
  φ(r) = (r²/(r²+a²))^{A₀}(b²/(r²+b²))^{A₀}, K_{(a,b)}(x,y) = φ(|x−y|)K(x,y).
K_{(a,b)} satisfies (K) with constants that do not depend on a, b, since r^jφ^{(j)}(r)/φ(r) is bounded. Let T_{(a,b)} be the operator with the kernel (x₁−y₁)K_{(a,b)}. The kernel of T_{a,b}−T_{(a,b)} is at most C|x₁−y₁|r^{−N}θ(r), r = |x−y|, θ(r) = min(r/a,a/r)+min(r/b,b/r). For ρ > 0 the operator with the kernel |x₁−y₁|r^{−N}1_{ρ≤r<2ρ} has the norm ≤ C𝒜: divide ℝⁿ into cubes of side ρ; for two of them at distance ≤ 2ρ the Hilbert-Schmidt norm is ≤ Cρ^{−N}(∫∫(x₁−y₁)²dσdw)^{1/2} ≤ C𝒜, and each has at most C partners. Sum over ρ = 2^ja, 2^jb: ‖T_{a,b}−T_{(a,b)}‖ ≤ C𝒜 ≤ CK₃. So (T) holds for T_{(a,b)} with CK₃, and Theorem B9 gives ‖T_{(a,b)}‖ ≤ CK₃, ‖T_{a,b}‖ ≤ CK₃. ∎

## B3.1. Normalization, notation, elementary facts

**1.1. Normalization.** Replacing σ by cσ multiplies ‖T‖, 𝒜, 𝒯, 𝒯* by c^{1/2}. So we assume 𝒜+𝒯+𝒯* ≤ 1 and show ‖T‖ ≤ C. *‖T‖ < ∞:* for two cubes I, I′ of side 1 at distance D the Hilbert-Schmidt norm of 1_IT1_{I′} is ≤ C_K(1+D)^{−A₁}(∫_I∫_{I′}(x₁−y₁)²dσdw)^{1/2} ≤ C_K(1+D)^{−A₁+N}𝒜, and Σ_{I′}(1+D)^{−A₁+N} < ∞ (Schur). K_{(a,b)} is bounded, because 2A₀ ≥ N, and A₁ = N+2A₀. We use (A): *for every cube G* ∫_G∫_G(x₁−y₁)²dσ(y)dw(x) ≤ Cℓ(G)^{2N}.
All kernels are real; T* has the kernel k(x,y) = −(y₁−x₁)K(x,y) as a function of (y,x), which is of the same kind. So all statements on T hold for T* with σ, w exchanged (and −k).

**1.2. Functions 𝒴, 𝒳, matrix averages.** b(y) = (1,y₁)^T, 𝒴 = {b^Tc : c ∈ ℂ²}, 𝒳 = {α+βx₁}. Σ(E) = ∫_Ebb^Tdσ, a positive 2×2 matrix; Σ(E)[c] = ⟨Σ(E)c,c⟩ = ‖1_Eb^Tc‖²_σ. For η ∈ ℂ² let L_η(x) = η₁x₁−η₂ ∈ 𝒳; so L_{b(y)}(x) = x₁−y₁. For P ∈ 𝒟 (a dyadic grid) and f ∈ L²(σ) let Π_Pf = 1_Pb^Tf_P be the orthogonal projection of 1_Pf onto 1_P𝒴 (f_P ∈ ℂ², one choice is fixed), Δ_P = Σ_{C∈ch(P)}Π_C−Π_P; the Δ_P are mutually orthogonal projections. The same for w, 𝒳 and a second grid 𝒟′: Π′_J, Δ′_J; Δ′_J annihilates 1_J𝒳.
(1.1) *Maximal function.* Let 𝒮 ⊂ 𝒟 be finite and F(y) = max_{P∈𝒮,P∋y}|b(y)^Tf_P|. Then ‖F‖_σ ≤ C‖f‖_σ.
*Proof* (Culiuc and Treil). Let P(y) be a cube where the maximum is attained, Λ_P = ∫_{{y∈P:P(y)=P}}bb^Tdσ, L_S = Σ_{P⊆S}Λ_P ≤ Σ(S). For 0 < s ≤ 1 let V(P) = min_c(‖1_P(f−b^Tc)‖²+sL_P[c]), attained at c_P(s) = (Σ(P)+sL_P)^{−1}Σ(P)f_P (inverse on ran Σ(P)). With c = c_P(s) in V(C), C ∈ ch(P): Σ_CV(C) ≤ V(P)−sΛ_P[c_P(s)]. So sΣ_PΛ_P[c_P(s)] ≤ ‖f‖² for every s, and Λ_P[f_P] ≤ C∫₀¹sΛ_P[c_P(s)]ds by [S], (3.5). Hence ‖F‖² = ΣΛ_P[f_P] ≤ C‖f‖². ∎
(1.2) *Scalar Carleson embedding.* If c_P ≥ 0 and Σ_{P⊆S}c_P ≤ Aσ(S) for all S in a finite tree of cubes, then Σc_P⟨F⟩_P² ≤ 4A‖F‖_σ², ⟨F⟩_P the average with respect to σ.

**1.3. Constants and parameters.** N₀ = N+2 (degree of the Taylor polynomials), ε = 1/100, ε₀ = 1/2, ϑ = 1/(16(N₀+1)), θ = 2ϑ, B = n+8N+8N₀+16; then ε₁ > 0, γ′ > 0, γ > 0 are chosen small, in this order, each depending on the preceding numbers, with
  ε₁ ≤ 1/1000, γ′(N+N₀+2) ≤ ε₁/8, γ ≤ ε₀γ′/(8N₀+8), (B+4N+4N₀+C₉)γ/ε ≤ ε₁/8, (1.3)
C₉ = C₉(n,C_{ij}) the constant in (6.6).
N₁ = N₀+1−γ′(N+N₀+3) ≥ N+2. C depends only on n and the C_{ij}; C_κ also on κ (see 1.4). Constants C(K) depend on the constant K of the class in B3.3; no confusion with the kernel K(x,y) will arise.

**1.4. Grids.** As in [S], 2.1-2.3, in ℝⁿ: K₀ = [−L/4,L/4)ⁿ; f, g vanish off K₀; random dyadic grids 𝒟 (for σ, top Q₀) and 𝒟′ (for w, top Q₀′); boundaries are null sets; κ ≥ 4 an integer, U = 2^{−κ/2}. A cube J ∈ 𝒟′_{j+κ}, j ≥ 0, that meets K₀ is *good* if for 1 ≤ i ≤ j its distance to the boundaries of the cubes of 𝒟_i is ≥ U2^{−γ(j−i)}2^{−i}L. Then J lies in a unique Q(J) ∈ 𝒟_j, ℓ(Q(J)) = 2^κℓ(J), and the probability that J is not good is ≤ δ_κ → 0 ([S], (2.3)). For cubes S ⊆ P of 𝒟: ℓ(P) = 2^{d(S,P)}ℓ(S); d(J,P) := d(Q(J),P). P[S] is the child of P that contains S ⊊ P. *If J is good and Q(J) ⊊ P, then*
  dist(J, ℝⁿ∖P[J]) ≥ c_κ2^{−γd(J,P)}ℓ(P), c_κ = U/4; and this is ≥ 2√nℓ(J) (κ large). (1.4)
𝒥 = the set of the good J ∈ 𝒟′_{j+κ}, 0 ≤ j ≤ M, that meet K₀ (M fixed, all constants are independent of M).

## B3.2. Reduction to the main sum

Π_j = Σ_{I∈𝒟_j}Π_I; f = 0 off Q₀.

> **Proposition 2.1.** Σ_{j=0}^MΣ_{J∈𝒥∩𝒟′_{j+κ}}‖Δ′_JTΠ_jf‖_w² ≤ C_κ‖f‖_σ² for all f ∈ L²(σ), M ≥ 0.

**2.1. A cancellation estimate.** Let J ∈ 𝒟′, E ⊂ {y : |y−c_J| ≥ 2√nℓ(J)}, u ∈ L²(σ). For x ∈ J the function x ↦ ∫_E(x₁−y₁)K(c_J,y)u(y)dσ(y) belongs to 𝒳, so Δ′_J annihilates it, and by (K)
  ‖Δ′_JT(1_Eu)‖_w² ≤ C∫_J(ℓ(J)∫_E|x₁−y₁||y−c_J|^{−N−1}|u(y)|dσ(y))²dw(x). (2.1)

**2.2. Proposition 2.1 implies Theorem B9.** This is [S], Section 6, with 𝒫 replaced by 𝒴 (for σ, f) and by 𝒳 (for w, g). We go through the steps. *Bad cubes:* unchanged; they cost 2δ_κ^{1/2}‖T‖. *Top cubes:* ‖TΠ₀f‖ ≤ 𝒯, ‖T*Π′₀g‖ ≤ 𝒯*. *Good cubes,* ⟨TΔ_If,Δ′_Jg⟩ with I ∈ 𝒟_i, J ∈ 𝒟′_{i′}:
(I) |i−i′| ≤ κ. Let s = max(ℓ(I),ℓ(J)), D = |c_I−c_J|. If D ≤ 8√n s, then Δ_If = 1_Cq_C, q_C ∈ 𝒴, on each child C of I, and the tests give |⟨TΔ_If,Δ′_Jg⟩| ≤ 2^{n/2}‖Δ_If‖‖Δ′_Jg‖; each I has at most C_κ such partners. Let 2^{q}·8√n s < D ≤ 2^{q+1}·8√n s, q ≥ 0, and f_i = Σ_{I∈𝒟_i}Δ_If. Divide ℝⁿ into cubes G of side 2^qs; if c_J ∈ G, then J and all these I lie in the concentric cube G* of side C2^qs. By (2.1), the Cauchy-Schwarz inequality and (A), the sum of ‖Δ′_JT(Σ_IΔ_If)‖² over the J with c_J ∈ G is at most
  C(ℓ(J)(2^qs)^{−N−1})²∫_{G*}∫_{G*}(x₁−y₁)²dσdw ‖1_{G*}f_i‖² ≤ C2^{−2q}‖1_{G*}f_i‖²,
and the G* have bounded overlap. So these pairs contribute ≤ C2^{−q}‖f_i‖‖Σ_{J∈𝒟′_{i′}}Δ′_Jg‖; sum over q, i and i−i′.
(II) i′ > i+κ: by Proposition 2.1 applied to Σ_{I good}Δ_If, as in [S]. (III) i > i′+κ: by Proposition 2.1 for T*. So E|⟨TΠ_Mf,Π′_Mg⟩| ≤ C_κ+2δ_κ^{1/2}‖T‖, M → ∞, and with κ = κ(n,γ) so large that 2δ_κ^{1/2} ≤ ½ we get ‖T‖ ≤ 2C_κ. ∎ (κ is fixed from now on only through this choice; all C_κ are then constants C.)

**2.3. Far terms.** Let J ∈ 𝒥∩𝒟′_{j+κ}, P_k ∈ 𝒟_k the cube that contains Q(J), k ≤ j, d₀ = Π₀f, d_k = (Π_k−Π_{k−1})f. Then
  Δ′_JTΠ_jf = Σ_{k=0}^jΔ′_JT(1_{P_k}d_k)+Σ_{k=1}^jΔ′_JT(1_{Q₀∖P_k}d_k). (2.2)
For E = Q₀∖P_k we have |y−c_J| ≥ R := c_κ2^{−γ(j−k)}2^{−k}L on E. Split E into the parts 2^qR ≤ |y−c_J| < 2^{q+1}R, q ≥ 0. As in (I) (cubes G of side 2^qR) the q-th part contributes to (Σ_J‖…‖²)^{1/2} at most C(ℓ(J)/(2^qR))‖d_k‖. So for fixed j, k the second terms have (Σ_J‖·‖²)^{1/2} ≤ C(ℓ(J)/R)‖d_k‖ ≤ C_κ2^{−(1−γ)(j−k)}‖d_k‖, and by the triangle inequality for fixed j−k their total contribution to the root of the sum in Proposition 2.1 is ≤ C_κΣ_{i≥0}2^{−i/2}(Σ_k‖d_k‖²)^{1/2} ≤ C_κ‖f‖.
On P = P_k we have d_k = b^T(f_P−f_{P̂}) (f_{P̂} := 0 for P = Q₀). So it remains to show
  Σ_{J∈𝒥}‖Σ_{S∈𝒟,S⊇Q(J)}Δ′_JT(1_Sb^Tδ_S)‖_w² ≤ C_κ‖f‖_σ², δ_S = f_S−f_{Ŝ}. (2.3)

## B3.3. The class of operators

**3.1. Base points.** For S ∈ 𝒟 and L ∈ 𝒳 let W_S[L] = Σ_{J∈𝒥,Q(J)⊆S}2^{−ε₀d(J,S)}∫_J|L|²dw, |S|_* = W_S[1], w_S[L] = ∫_S|L|²dw. A point lies in at most one J ∈ 𝒥 of each generation; so W_S ≤ Σ_{d≥0}2^{−ε₀d}w_S ≤ 4w_S. Moreover Σ_{S∈ch_d(P)}W_S ≤ 2^{ε₀d}W_P, ch_d(P) = {S ⊆ P : d(S,P) = d}. Let t_S = |S|_*^{−1}Σ_{Q(J)⊆S}2^{−ε₀d(J,S)}∫_Jx₁dw, x_S = (t_S,(c_S)₂,…,(c_S)_n) (x_S = c_S if |S|_* = 0). x_S lies in the closed cube S, and by orthogonality
  W_S[L] = |S|_*|L(x_S)|²+|L′|²W_S[x₁−t_S], L′ = ∂₁L. (3.1)

**3.2. Functionals.** All polynomials below belong to 𝒫 = span{L·x^h : L ∈ 𝒳, |h| ≤ N₀}; this space is invariant under translations. Write h₁ for the first component of a multi-index h and 𝟏 = (1,0,…,0), so x^𝟏 = x₁. Let k₁, …, k_D be the multi-indices k ≠ 𝟏 with 1 ≤ |k| ≤ N₀, or with |k| = N₀+1 and first component ≥ 1, ordered so that |k_i| does not decrease; 1, x₁ and the x^{k_i} are a basis of 𝒫. 𝒬*_m is the space of the linear functionals v on 𝒫 with v(1) = v(x₁) = 0 and v(x^{k_i}) = 0 for i ≤ m; 𝒬*_D = {0}. *If v ∈ 𝒬*_m and e = k_{m+1}, then v((x−c)^e) = v(x^e) for all c, and if e₁ ≥ 1, then also v((x₁−s)(x−c)^{e−𝟏}) = v(x^e) for all s, c* (the other monomials that occur have a smaller degree or are 1, x₁). (3.2)

**3.3. Taylor polynomials.** S ⊊ P in 𝒟 are *inside* if dist(S,P∖P[S]) ≥ 2^{−γ′d(S,P)}ℓ(P). If S₁ ⊂ S and (S,P) is inside, then so is (S₁,P). For inside pairs let 𝒯_S(x,y) = Σ_{|h|≤N₀}(x−x_S)^hD_x^hK(x_S,y)/h!, y ∈ P∖P[S], and for c ∈ ℂ²
  p_{P,S}[c](x) = ∫_{P∖P[S]}(x₁−y₁)𝒯_S(x,y)b(y)^Tc dσ(y); p_{P,S} := 0 if (S,P) is not inside.

**3.4. Definition.** A *stopped tree* 𝒮 ⊂ 𝒟 with top T: all cubes S ⊆ T of 𝒟 that are not strictly contained in one of certain disjoint cubes; finite. Let 0 ≤ m ≤ D, K ≥ 1. 𝒞_m(K,𝒮) is the set of the following data: a finite set of *leaves* ℓ, each with a location Q(ℓ) ∈ 𝒮, a mass r_ℓ > 0, v_ℓ ∈ 𝒬*_m, κ_ℓ ∈ (ℂ²)*, and for P ∈ 𝒮, P ⊋ Q(ℓ), a Borel function ξ_ℓ^P: P → ℂ² with ξ_ℓ^P = 0 on P[Q(ℓ)]. We write ℓ ∈ S for Q(ℓ) ⊆ S, d(ℓ,S) = d(Q(ℓ),S), and for c ∈ ℂ²
  X^r_ℓ(P)c = ∫_Pξ_ℓ^P(y)·b(y) b(y)^Tc dσ(y), X_ℓ(P)c = v_ℓ(p_{P,Q(ℓ)}[c])+X^r_ℓ(P)c, y^S_ℓ = κ_ℓ+Σ_{S⊇P⊋Q(ℓ)}X_ℓ(P).
Conditions, for all S ∈ 𝒮, L ∈ 𝒳, 1 ≤ |h| ≤ N₀, c ∈ ℂ²:
 (K1) Σ_{ℓ∈S}2^{d(ℓ,S)}r_ℓ|v_ℓ(L·(x−x_S)^h)|² ≤ Kℓ(S)^{2|h|}W_S[L];
 (K2) there are quadratic forms τ_ℓ^P ≥ 0 on ℂ² with |ξ_ℓ^P(y)·η|² ≤ τ_ℓ^P[η], |(ξ_ℓ^P(y)−ξ_ℓ^P(y′))·η|² ≤ (|y−y′|/ℓ(P))τ_ℓ^P[η] for all η ∈ ℂ², y, y′ in the same child of P, and for S ⊊ P ∈ 𝒮, i ≥ d(S,P)
   Σ_{ℓ∈S,d(ℓ,P)=i}r_ℓτ_ℓ^P[η] ≤ K2^{−2N₁i}ℓ(P)^{−2N}w_S[L_η];
 (K3) Σ_{ℓ∈S}r_ℓ|y^S_ℓc|² ≤ KΣ(S)[c].
The operator is Vf(ℓ) = κ_ℓf_{Q(ℓ)}+Σ_{P⊋Q(ℓ)}X_ℓ(P)f_P = Σ_{S⊇Q(ℓ)}y^S_ℓδ_S, δ_S = f_S−f_{Ŝ}, δ_T = f_T.
(By (K3) and X_ℓ(P) = y^P_ℓ−y^{P[Q]}_ℓ all these functionals vanish on the c with b^Tc = 0 σ-a.e. on the cube in question; so the choice of f_P does not matter.)

> **Theorem 3.1 (core).** Under the standing assumptions of B3.1 (𝒜+𝒯 ≤ 1; the tests are those of the operator T with the kernel (x₁−y₁)K): (Σ_ℓr_ℓ|Vf(ℓ)|²)^{1/2} ≤ C_κ(K)‖f1_T‖_σ for all data in 𝒞_m(K,𝒮), 0 ≤ m ≤ D, all stopped trees 𝒮.

**3.5. The given operator.** *(2.3) follows from Theorem 3.1.* For J ∈ 𝒥 let h_ℓ, ℓ = (J,i), i ≤ C, be a (real) orthonormal basis of ran Δ′_J in L²(w); h_ℓ ⊥ 1_J𝒳. Let 𝒮 = 𝒟₀∪…∪𝒟_M, Q(ℓ) = Q(J), r_ℓ = 1, v_ℓ(φ) = ∫φh_ℓdw, y^S_ℓc = ∫h_ℓT(1_Sb^Tc)dw, κ_ℓ = y^{Q(J)}_ℓ, X_ℓ(P)c = y^P_ℓc−y^{P[Q]}_ℓc = ∫h_ℓ(x)∫_{P∖P[Q]}(x₁−y₁)K(x,y)b(y)^Tc dσ(y)dw(x), Q = Q(J). Then Vf(ℓ) is the coefficient of h_ℓ in the vector in (2.3). *The data belong to 𝒞₀(C_κ,𝒮):* (K3): Bessel's inequality and the test, Σ_{ℓ∈S}|y^S_ℓc|² ≤ ‖T(1_Sb^Tc)‖² ≤ Σ(S)[c]. (K1): L(x)(c_J−x_S)^h ∈ 𝒳, so for fixed J Σ_i|v_ℓ(L(x−x_S)^h)|² ≤ ∫_J|L|²|(x−x_S)^h−(c_J−x_S)^h|²dw ≤ C2^{−2d(J,S)}ℓ(S)^{2|h|}∫_J|L|²dw; multiply by 2^{d(J,S)}, sum over J, use 2^{−d} ≤ 2^{−ε₀d}. (K2): if (Q,P) is inside, i = d(Q,P), then by Taylor's formula and (K) for x ∈ Q, y ∈ P∖P[Q]
  |K(x,y)−𝒯_Q(x,y)| ≤ Cℓ(Q)^{N₀+1}(2^{−γ′i}ℓ(P))^{−N−N₀−1} ≤ Cℓ(P)^{−N}2^{−(N₁+γ′)i},
and the y-derivative of the difference is ≤ Cℓ(P)^{−N−1}2^{−N₁i} on the segments in the children of P other than P[Q]. X^r_ℓ(P) has the density ξ_ℓ^P(y)·η = ∫_JL_η(x)[K(x,y)−𝒯_Q(x,y)]h_ℓ(x)dw(x), and (K2) holds with τ_ℓ^P[η] = C2^{−2N₁i}ℓ(P)^{−2N}∫_J|L_η|²dw. If (Q,P) is not inside, then i ≤ C_κ, because by (1.4) dist(Q,P∖P[Q]) ≥ (c_κ2^{−γi}−√n2^{−i})ℓ(P) and γ < γ′ < 1; then p_{P,Q} = 0, ξ_ℓ^P(y)·η = ∫_JL_η[K(x,y)−K(c_J,y)]h_ℓdw, and the same bound holds with C_κ. ∎

## B3.4. The base case m = D

Now v_ℓ = 0, X_ℓ(P) = X^r_ℓ(P). Put w^{(2)}(E)[η] = w_E[L_η] = ∫_E|L_η|²dw, a quadratic form (2×2 matrix) in η. For matrices tr(w^{(2)}(E)Σ(E′)) = ∫_E∫_{E′}(x₁−y₁)²dσdw.

**4.1. Facts from [S].** For P ∈ 𝒟 let m̂_P = Σ_{A∈𝒟,A⊇P}2^{−2Nd(P,A)}Σ(A). Let S₀ ∈ 𝒟, φ ∈ L²(σ), φ = 0 off S₀, φ_P (P ⊆ S₀) as in 1.2,
  g_P = m̂_P^{−1}Σ_{P⊆A⊆S₀}2^{−2Nd(P,A)}Σ(A)φ_A, g_{Ŝ₀} := 0, ε_P = g_P−g_{P̂}, y_P = φ_P−g_P;
then m̂_Pε_P = Σ(P)(φ_P−g_{P̂}). (Inverses on ran Σ(Q₀).)
(F1) Σ_{P⊆S₀}m̂_P[ε_P] ≤ ‖φ‖².
(F2) Λ_P ≥ 0 (finitely many ≠ 0), Σ_{P⊆S}Λ_P ≤ A′Σ_{A⊇S}2^{−(2N+1)d(S,A)}Σ(A) for all S ⊆ S₀ ⟹ ΣΛ_P[g_P] ≤ CA′‖φ‖².
(F3) Let Λ_P ≥ 0 vanish on ker Σ(P), and for S ⊆ S₀, z ∈ ℂ² let y_P^{S,z} (P ⊆ S) be the vectors y_P formed with S in place of S₀, φ = 1_Sb^Tz and φ_P = z for all P ⊆ S. If Σ_{P⊆S}Λ_P[y_P^{S,z}] ≤ A′Σ(S)[z] for all S, z, then Σ_{P⊆S₀}Λ_P[y_P] ≤ CA′‖φ‖².
These are Lemmas 1, 2, 3 (with (3.7)) of [S] for the matrix measure bb^Tdσ. There the functions 1_Pp, p a polynomial, are used only through 1_Pp = Σ_{C∈ch(P)}1_Cp; here the space of these p is replaced by the constants c ∈ ℂ² (p_c = b^Tc). The weights 4^{−n} are replaced by 4^{−N}; the number 2^{−n} = 2^n4^{−n} in the proofs becomes 2^n4^{−N} ≤ 1. In Lemma 3 the top cube Q₀ may be any S₀.
(4.1) tr(w^{(2)}(P)m̂_P) = Σ_{A⊇P}2^{−2Nd(P,A)}∫_P∫_A(x₁−y₁)²dσdw ≤ Cℓ(P)^{2N}, because Σ_{A⊇P,A∋y}ℓ(A)^{−2N} ≤ C(ℓ(P)+|y−c_P|)^{−2N}.

**Lemma 4.1.** *Let i, i′ ≥ 1, and for P ⊆ S₀, d(ℓ,P) = i, C ∈ ch_{i′}(P) let ϑ_{ℓ,C} ∈ ℂ² with |ϑ_{ℓ,C}·η|² ≤ τ_ℓ^P[η]. Then* Σ_{P⊆S₀}Σ_{d(ℓ,P)=i}r_ℓ|Σ_Cϑ_{ℓ,C}·Σ(C)y_P|² ≤ CK2^{−2N₁i}(i′+1)²‖φ‖².
*Proof.* Let N_C ≥ 0 be matrices with ΣN_C ≤ 3m̂_P and x_C vectors. By the Cauchy-Schwarz inequality |Σ_Cϑ_{ℓ,C}·N_Cx_C|² ≤ (ΣN_C[x_C])(ΣN_C[\bar ϑ_{ℓ,C}]) ≤ (ΣN_C[x_C])·3tr(m̂_P𝖳_ℓ), 𝖳_ℓ the matrix of τ_ℓ^P (since \bar ϑϑ^T ≤ 𝖳_ℓ). By (K2) for the children of P and (4.1), Σ_{d(ℓ,P)=i}r_ℓtr(m̂_P𝖳_ℓ) ≤ K2^{−2N₁i}ℓ(P)^{−2N}tr(m̂_Pw^{(2)}(P)) ≤ CK2^{−2N₁i}. So
  Σ_{d(ℓ,P)=i}r_ℓ|Σ_Cϑ_{ℓ,C}·N_Cx_C|² ≤ CK2^{−2N₁i}Σ_CN_C[x_C]. (4.2)
Let P = C₀ ⊃ C₁ ⊃ … ⊃ C_{i′} = C. From y_P = (φ_C−g_{C_{i′−1}})−(φ_C−φ_P)+Σ_{t=1}^{i′−1}ε_{C_t} we get Σ(C)y_P = m̂_Cε_C−Σ(C)(φ_C−φ_P)+Σ_{t=1}^{i′−1}Σ(C)ε_{C_t}. Use (4.2) for each term. First: N_C = m̂_C = Σ_{t=1}^{i′}2^{−2N(i′−t)}Σ(C_t)+2^{−2Ni′}m̂_P; as C_t contains 2^{n(i′−t)} cubes C, ΣN_C ≤ 3m̂_P; the sum over P of Σm̂_C[ε_C] is ≤ ‖φ‖² by (F1). Second: N_C = Σ(C), Σ_PΣ_CΣ(C)[φ_C−φ_P] = Σ_j‖(Π_{j+i′}−Π_j)φ‖² ≤ i′‖φ‖². The others: N_C = Σ(C), Σ_CΣ(C)[ε_{C_t}] ≤ Σ_{A∈ch_t(P)}m̂_A[ε_A], (F1). Add the square roots. ∎

**4.2. Proof of Theorem 3.1 for m = D.** Let S₀ ∈ 𝒮, φ as in 4.1; P runs through 𝒮.
(a) Σ_{P⊆S₀}Σ_{d(ℓ,P)=i}r_ℓ|X_ℓ(P)y_P|² ≤ CK2^{−2N₁i}‖φ‖², i ≥ 1. (4.3)
Choose y_C ∈ C for C ∈ ch_{i′}(P) and A_{i′}ξ = Σ_{C∈ch_{i′}(P)}ξ_ℓ^P(y_C)1_C. By (K2) |A₁ξ·η|² ≤ τ_ℓ^P[η], |(A_{i′+1}ξ−A_{i′}ξ)·η|² ≤ C2^{−i′}τ_ℓ^P[η] and A_{i′}ξ → ξ_ℓ^P uniformly. As ∫_Cϑ·b b^Ty_Pdσ = ϑ·Σ(C)y_P for constant ϑ, Lemma 4.1 bounds the root of the left side of (4.3) by CK^{1/2}2^{−N₁i}‖φ‖Σ_{i′}2^{−i′/2}(i′+2).
(b) For S ⊊ P, i ≥ d(S,P): Σ_{ℓ∈S,d(ℓ,P)=i}r_ℓ|X_ℓ(P)c|² ≤ CK2^{−2N₁i}Σ(P)[c], since |X_ℓ(P)c|² ≤ ∫_Pτ_ℓ^P[b(y)]dσ(y)·Σ(P)[c] and Σr_ℓτ_ℓ^P[b(y)] ≤ K2^{−2N₁i}ℓ(P)^{−2N}∫_S(x₁−y₁)²dw(x); use (A). For e_{S,ℓ} = Σ_{S⊊P⊆S₀}X_ℓ(P) (ℓ ∈ S ⊆ S₀) the Cauchy-Schwarz inequality with the weights 2^{−d(S,P)} and 2N₁−1 ≥ 2N+1 give
  Σ_{ℓ∈S,d(ℓ,S)=i}r_ℓ|e_{S,ℓ}c|² ≤ CK2^{−2N₁i}Σ_{P⊋S}2^{−(2N+1)d(S,P)}Σ(P)[c]. (4.4)
(c) *Claim:* Σ_{ℓ∈S₀}r_ℓ|κ_ℓφ_Q+Σ_{Q⊊P⊆S₀}X_ℓ(P)φ_P−κ_ℓy_Q|² ≤ C(K)‖φ‖², Q = Q(ℓ). (4.5)
With φ_P = g_P+y_P the expression is Σ_{P⊋Q}X_ℓ(P)y_P+[κ_ℓg_Q+Σ_{P⊋Q}X_ℓ(P)g_P]. The first sum is bounded by (a) (sum over i). As g_P = g_Q−Σ_{Q⊆S⊊P}ε_S, the bracket is y^{S₀}_ℓg_Q−Σ_{Q⊆S⊊S₀}e_{S,ℓ}ε_S. By (4.4), Σ_{P⊋S}2^{−(2N+1)d}Σ(P) ≤ m̂_S and (F1) the last sum has the norm ≤ CK^{1/2}Σ_i2^{−N₁i}‖φ‖. For y^{S₀}_ℓg_Q use (F2) with Λ_Q[c] = Σ_{Q(ℓ)=Q}r_ℓ|y^{S₀}_ℓc|²: for S ⊆ S₀, y^{S₀}_ℓ = y^S_ℓ+e_{S,ℓ}, so by (K3) and (4.4) Σ_{Q⊆S}Λ_Q ≤ C(K)Σ_{A⊇S}2^{−(2N+1)d(S,A)}Σ(A).
(d) Let S₀ = T, φ = f1_T, Λ_Q[c] = Σ_{Q(ℓ)=Q}r_ℓ|κ_ℓc|². For S ∈ 𝒮 and z apply (4.5) with S₀ = S, φ = 1_Sb^Tz, φ_P = z: then κ_ℓφ_Q+ΣX_ℓ(P)φ_P = y^S_ℓz, and with (K3) Σ_{Q⊆S}Λ_Q[y_Q^{S,z}] ≤ 2Σ_{ℓ∈S}r_ℓ|y^S_ℓz|²+C(K)Σ(S)[z] ≤ C(K)Σ(S)[z]. So (F3) gives Σ_ℓr_ℓ|κ_ℓy_Q|² ≤ C(K)‖f1_T‖². Together with (4.5) for S₀ = T, φ_P = f_P this is Theorem 3.1. ∎

## B3.5. The induction step

Let m < D, e = k_{m+1}, and suppose that Theorem 3.1 holds for m+1 and all K. (In e! and ∂^e we use e as a multi-index.) A subset of the leaves satisfies (K1)-(K3) again; the leaves with v_ℓ(x^e) = 0 belong to 𝒞_{m+1}(K,𝒮). So let g_ℓ := v_ℓ(x^e) ≠ 0 for all ℓ; a_ℓ = r_ℓ|g_ℓ|², a(S) = Σ_{ℓ∈S}a_ℓ.

**Lemma 5.1 (recentering).** *Let v′_ℓ be functionals with v′_ℓ(1) = v′_ℓ(x₁) = 0 that satisfy (K1) with the constant K. Let S₁ ⊊ P in 𝒮, i = d(S₁,P). For ℓ ∈ S₁ the functional c ↦ v′_ℓ(p_{P,Q(ℓ)}[c]−p_{P,S₁}[c]) has the form ∫_Pξ_ℓ(y)·b(y)b(y)^Tc dσ(y), ξ_ℓ = 0 on P[S₁], with quadratic forms τ_ℓ as in the first line of (K2) and* Σ_{ℓ∈S₁}r_ℓτ_ℓ[η] ≤ C_κK2^{−2N₁i}ℓ(P)^{−2N}w_{S₁}[L_η].
*Proof.* (i) (S₁,P) inside. Then all (Q,P), Q ⊆ S₁, are inside, and ξ_ℓ(y)·η = v′_ℓ(L_η[𝒯_Q(·,y)−𝒯_{S₁}(·,y)]), Q = Q(ℓ). On S₁ both Taylor polynomials differ from K(·,y) by at most Cℓ(S₁)^{N₀+1}(2^{−γ′i}ℓ(P))^{−N−N₀−1} ≤ E₀ := Cℓ(P)^{−N}2^{−(N₁+γ′)i}. So the coefficients of the difference in powers of x−x_{S₁} are ≤ Cℓ(S₁)^{−|h|}E₀; those of its y-derivative are ≤ Cℓ(S₁)^{−|h|}E₀2^{γ′i}/ℓ(P). The power h = 0 gives L_η ∈ 𝒳, which v′_ℓ annihilates. Take τ_ℓ[η] = C(2^{γ′i}E₀)²Σ_{1≤|h|≤N₀}ℓ(S₁)^{−2|h|}|v′_ℓ(L_η(x−x_{S₁})^h)|² and use (K1) for S₁, W_{S₁} ≤ w_{S₁}.
(ii) (S₁,P) not inside. Then p_{P,S₁} = 0, and we need only the ℓ for which (Q,P), Q = Q(ℓ), is inside; let i′ = d(Q,P) ≥ i. Now ξ_ℓ(y)·η = Σ_{1≤|h|≤N₀}(D_x^hK(x_Q,y)/h!)v′_ℓ(L_η(x−x_Q)^h), and |D_x^hK(x_Q,y)|+ℓ(P)|D_yD_x^hK(x_Q,y)| ≤ C2^{γ′(N+N₀+1)i′}ℓ(P)^{−N−|h|}. Take τ_ℓ[η] = C2^{2γ′(N+N₀+1)i′}ℓ(P)^{−2N}Σ_hℓ(P)^{−2|h|}|v′_ℓ(L_η(x−x_Q)^h)|². By (K1) for Q, Σ_{Q(ℓ)=Q}r_ℓτ_ℓ[η] ≤ CKℓ(P)^{−2N}2^{−i′}W_Q[L_η]. If J ∈ 𝒥, Q(J) ⊆ Q, then dist(J,P∖P[S₁]) ≤ C2^{−γ′i}ℓ(P), so by (1.4) d(J,P) ≥ (γ′/γ)i−C_κ and d(J,Q) ≥ (γ′/γ)i−i′−C_κ. Hence W_Q ≤ C_κ2^{−ε₀max(0,(γ′/γ)i−i′)}w_Q. Sum over the Q ⊆ S₁: Σ_{ℓ∈S₁}r_ℓτ_ℓ[η] ≤ C_κKℓ(P)^{−2N}w_{S₁}[L_η]Σ_{i′≥i}2^{−i′−ε₀max(0,(γ′/γ)i−i′)} ≤ C_κK2^{−ε₀(γ′/2γ)i}ℓ(P)^{−2N}w_{S₁}[L_η], and ε₀γ′/(2γ) ≥ 4N₀+4 ≥ 2N₁ by (1.3). ∎

**5.2. The blocks.** For P ⊋ Q = Q(ℓ) let m_P(ℓ) ∈ (ℂ²)*, m_P(ℓ)c = ∂^ep_{P,Q}[c](x_Q)/e! (the coefficient of (x−x_Q)^e).

> **Proposition 5.2.** There are numbers ρ_P ≥ 0 (P ∈ 𝒮) and C₂ = C₂(K) ≥ 1 with
>   Σ_{P∈𝒮,P⊆S}a(P)ρ_P ≤ C₂a(S) for all S ∈ 𝒮, (5.1)
> and with the following property. Let ℛ ⊂ 𝒮 be a set of cubes with a largest element S₀ such that P ∈ ℛ, P ⊆ P′ ⊆ S₀ imply P′ ∈ ℛ, and Σ_{P∈ℛ,P∋y}ρ_P ≤ 3C₂ for all y. Then for all f ∈ L²(σ)
>   Σ_{ℓ∈S₀}a_ℓ(Σ_{P∈ℛ,P⊋Q(ℓ)}|m_P(ℓ)f_P|)² ≤ C_κ(K)‖f1_{S₀}‖_σ². (5.2)

This is proved in Sections B3.6, B3.7. We first finish the induction.

**5.3. Stopping cubes.** For T ∈ 𝒮 let st(T) be the set of the maximal S ∈ 𝒮, S ⊊ T, with Σ_{T⊇P⊋S}ρ_P > 2C₂. By (5.1) Σ_{S∈st(T)}a(S) ≤ a(T)/2. Reg(T) is the set of the S ∈ 𝒮, S ⊆ T, that lie in no cube of st(T), and 𝒮_T = Reg(T)∪st(T), a stopped tree. As ρ_P ≤ C₂ (by (5.1) for S = P, if a(P) > 0; otherwise put ρ_P = 0), the sum of the ρ_P over every chain in Reg(T) is ≤ 3C₂. For ℓ ∈ T let Q″(ℓ) be the smallest cube of 𝒮_T that contains Q(ℓ). For P ∈ Reg(T) the conditions P ⊋ Q(ℓ) and P ⊋ Q″(ℓ) are equivalent. Let
  V_Tf(ℓ) = Σ_{S∈𝒮_T,S⊇Q″(ℓ)}y^S_ℓ(f_S−f_{Ŝ}) = y^{Q″}_ℓf_{Q″}+Σ_{T⊇P⊋Q″}X_ℓ(P)f_P (f_{T̂} := 0). (5.3)
*Claim:* ‖V_Tf‖_{ℓ²(r)} ≤ C_κ(K)‖f1_T‖_σ for all f ∈ L²(σ). (5.4)
*Proof.* Let E_Tf(ℓ) = g_ℓΣ_{P∈Reg(T),P⊋Q(ℓ)}m_P(ℓ)f_P. By (5.2) with ℛ = Reg(T), ‖E_Tf‖_{ℓ²(r)} ≤ C_κ(K)‖f1_T‖. By (5.2) with ℛ = {P ∈ Reg(T) : P ⊆ S} and f = 1_Sb^Tc (f_P = c)
  Σ_{ℓ∈S}r_ℓ|g_ℓΣ_{P∈Reg(T),S⊇P⊋Q(ℓ)}m_P(ℓ)c|² ≤ C_κ(K)Σ(S)[c], S ∈ 𝒮_T (5.5)
(empty sum for S ∈ st(T)). Let v′_ℓ(q) = v_ℓ(q)−g_ℓ∂^eq(x_{Q(ℓ)})/e!. Since |e| ≥ 1, e ≠ 𝟏 and |k_i| ≤ |e| for i ≤ m, v′_ℓ ∈ 𝒬*_{m+1}. *v′_ℓ satisfies (K1) with CK:* With L = L(x_Q)+L′(x₁−t_Q), Q = Q(ℓ) ⊆ S, Leibniz' rule gives
  |∂^e(L(x−x_S)^h)(x_Q)| ≤ C|L(x_Q)|ℓ(S)^{|h|−|e|}+C1_{e₁≥1}|L′|ℓ(S)^{|h|−|e|+1}.
By (3.2) and (K1) for the cube Q (with L = 1, h = e, if e₁ = 0; with L = x₁−t_Q, h = e−𝟏, if e₁ ≥ 1) Σ_{Q(ℓ)=Q}a_ℓ ≤ CKℓ(Q)^{2|e|}|Q|_*; and |Q|_*|L(x_Q)|² ≤ W_Q[L] by (3.1). So Σ_{ℓ∈S}2^{d(ℓ,S)}a_ℓ|L(x_{Q(ℓ)})|² ≤ CKℓ(S)^{2|e|}Σ_d2^{d−2|e|d+ε₀d}W_S[L] ≤ CKℓ(S)^{2|e|}W_S[L]. If e₁ ≥ 1, then by (3.2), (K1) for S (L = x₁−t_S, h = e−𝟏) and (3.1) Σ_{ℓ∈S}2^{d(ℓ,S)}a_ℓ|L′|² ≤ Kℓ(S)^{2|e|−2}|L′|²W_S[x₁−t_S] ≤ Kℓ(S)^{2|e|−2}W_S[L]. This proves (K1) for v′_ℓ.
We have X_ℓ(P)−g_ℓm_P(ℓ) = v′_ℓ(p_{P,Q(ℓ)})+X^r_ℓ(P). So V_T−E_T is the operator of the data on 𝒮_T: location Q″(ℓ), mass r_ℓ, functional v′_ℓ, κ = y^{Q″}_ℓ, and the remainder X^r_ℓ(P)+[v′_ℓ(p_{P,Q(ℓ)})−v′_ℓ(p_{P,Q″(ℓ)})]. *They belong to 𝒞_{m+1}(C_κ(K),𝒮_T).* (K1): d(Q″(ℓ),S) ≤ d(ℓ,S). (K2): for the first part sum (K2) over the old depths i′ ≥ i; for the second part apply Lemma 5.1 to the cubes S₁ = Q″(ℓ) ⊆ S with d(S₁,P) = i, which are disjoint. (K3): the new functionals are y^S_ℓ−g_ℓΣ_{S⊇P⊋Q″(ℓ)}m_P(ℓ); use (K3) and (5.5). By the induction hypothesis V_T−E_T is bounded; this proves (5.4). ∎

**5.4. Step A: the dual test with g.** Let β_S = Σ_{ℓ∈S}r_ℓ\bar g_ℓy^S_ℓ ∈ (ℂ²)*. By (K3) |β_Sc|² ≤ KΣ(S)[c]a(S). *For S₀ ∈ 𝒮 and f ∈ L²(σ)*
  |Σ_{S∈𝒮,S⊊S₀}β_Sδ_S| ≤ C_κ(K)‖f‖_σa(S₀)^{1/2}. (5.6)
*Proof.* Let 𝒯 = {S₀}∪st(S₀)∪⋃_{T∈st(S₀)}st(T)∪…; Σ_{T∈𝒯}a(T) ≤ 2a(S₀), and every S ∈ 𝒮, S ⊊ S₀, belongs to exactly one 𝒮_T∖{T}, T ∈ 𝒯. Let f^{(T)} = ΣΔ_Pf over the P ∈ Reg(T) that have children in 𝒮. Then (f^{(T)})_S = f_S−f_T on S for S ∈ 𝒮_T (as elements of 𝒴 on S), so the left side of (5.6) is |Σ_{T∈𝒯}Σ_{ℓ∈T}r_ℓ\bar g_ℓV_Tf^{(T)}(ℓ)| ≤ C_κ(K)Σ_T‖f^{(T)}‖a(T)^{1/2} ≤ C_κ(K)(Σ_T‖f^{(T)}‖²)^{1/2}(2a(S₀))^{1/2}, and Σ_T‖f^{(T)}‖² ≤ Σ_P‖Δ_Pf‖² ≤ ‖f‖². ∎

**5.5. Step B: change of the base.** For a set c of leaves and a function (or functional) φ let a(c) = Σ_{ℓ∈c}a_ℓ, ⟨φ⟩_c = a(c)^{−1}Σ_{ℓ∈c}a_ℓφ_ℓ; S also denotes {ℓ : ℓ ∈ S}. Let n_S = ⟨y^S/g⟩_S = β_S/a(S), V = V₁+V₂,
  V₁f(ℓ) = g_ℓΣ_{S∋ℓ}n_Sδ_S, V₂f(ℓ) = Σ_{S∋ℓ}(y^S_ℓ−g_ℓn_S)δ_S.
*V₂.* For S₁ ∈ 𝒮, a(S₁) > 0, the *parts* c of S₁ are the sets {ℓ ∈ C}, C ∈ ch(S₁)∩𝒮, a(C) > 0, and {ℓ}, Q(ℓ) = S₁. For ℓ ∈ S the functional y^S_ℓ/g_ℓ−n_S is the sum of ⟨y^S/g⟩_c−⟨y^S/g⟩_{S₁} over all S₁ ⊆ S and all parts c ∋ ℓ of S₁. So V₂f(ℓ) = g_ℓΣ_{c∋ℓ}V^♮f(c), V^♮f(c) = Σ_{S⊇S₁}(⟨y^S/g⟩_c−⟨y^S/g⟩_{S₁})δ_S, and by orthogonality in ℓ²(a) ‖V₂f‖²_{ℓ²(r)} = Σ_ca(c)|V^♮f(c)|². V^♮ is the operator of the data: leaves = the parts c; the part c of S₁ has the location S₁, the mass a(c), v_c = ⟨v/g⟩_c−⟨v/g⟩_{S₁}, κ_c = ⟨y^{S₁}/g⟩_c−⟨y^{S₁}/g⟩_{S₁}, X_c(P) = ⟨X(P)/g⟩_c−⟨X(P)/g⟩_{S₁} = v_c(p_{P,S₁})+X^r_c(P), where X^r_c(P) is the same difference for X^r_ℓ(P)+[v_ℓ(p_{P,Q(ℓ)})−v_ℓ(p_{P,S₁})] (ℓ ∈ S₁). *These data belong to 𝒞_{m+1}(C_κ(K),𝒮):* v_c kills 1, x₁, x^{k_i}, i ≤ m, and v_c(x^e) = 1−1 = 0. For numbers φ_ℓ ≥ 0
  Σ_{c part of S₁}a(c)(⟨φ/|g|⟩_c+⟨φ/|g|⟩_{S₁})² ≤ 4Σ_{ℓ∈S₁}r_ℓφ_ℓ². (5.7)
(K1): by (5.7) with φ_ℓ = |v_ℓ(L(x−x_S)^h)| the parts c with d(S₁,S) = i contribute at most 4Σ_{ℓ∈S,d(ℓ,S)≥i}r_ℓφ_ℓ²; multiply by 2^i, sum over i. (K2): let ξ_ℓ, τ_ℓ belong to X^r_ℓ(P)+[…] (by (K2) and Lemma 5.1 with v′ = v). Then |ξ_c(y)·η| ≤ ⟨τ_ℓ[η]^{1/2}/|g|⟩_c+⟨τ_ℓ[η]^{1/2}/|g|⟩_{S₁}, so we may take τ_c[η] = 2⟨τ[η]/|g|²⟩_c+2⟨τ[η]/|g|²⟩_{S₁}, a quadratic form, with Σ_ca(c)τ_c ≤ 4Σ_{ℓ∈S₁}r_ℓτ_ℓ; the same for differences in y; sum (K2) over i′ ≥ i = d(S₁,P). (K3): Σ_{c, location ⊆ S}a(c)|y^S_cz|² = Σ_{ℓ∈S}r_ℓ|(y^S_ℓ−g_ℓn_S)z|² ≤ KΣ(S)[z]. By the induction hypothesis V₂ is bounded.
*V₁.* For φ ∈ ℓ²(a), φ_S = ⟨φ⟩_S (φ_S := φ_{Ŝ} if a(S) = 0), Σ_ℓr_ℓV₁f(ℓ)\overline{φ_ℓg_ℓ} = Σ_Sβ_Sδ_S\bar φ_S. For S = T: |β_Tf_Tφ_T| ≤ K^{1/2}‖f1_T‖a(T)^{1/2}|φ_T|. The other terms are Σ_PΣ_{S∈ch(P)}β_Sδ_S(\bar φ_S−\bar φ_P)+Σ_P\bar φ_PB_P(f), B_P(f) = Σ_{S∈ch(P)∩𝒮}β_Sδ_S. The first sum is at most K^{1/2}(Σ_{S≠T}Σ(S)[δ_S])^{1/2}(Σ_{S≠T}a(S)|φ_S−φ_{Ŝ}|²)^{1/2} ≤ K^{1/2}‖f1_T‖‖φ‖_{ℓ²(a)}, since Σ_{S∈ch(P)}Σ(S)[δ_S] = ‖Δ_Pf‖². B_P(f) depends only on Δ_Pf; let θ_P be its norm as a functional on ran Δ_P and h_P ∈ ran Δ_P with ‖h_P‖ = 1, B_P(h_P) = θ_P. For S₀ ∈ 𝒮 and f = Σ_{P⊆S₀}θ_Ph_P (5.6) gives Σ_{P⊆S₀}θ_P² = Σ_{S⊊S₀}β_Sδ_S ≤ C_κ(K)(Σ_{P⊆S₀}θ_P²)^{1/2}a(S₀)^{1/2}. So Σ_{P⊆S₀}θ_P² ≤ C_κ(K)a(S₀), and by the Carleson embedding theorem for the measure a, |Σ_P\bar φ_PB_P(f)| ≤ (Σ_P|φ_P|²θ_P²)^{1/2}(Σ_P‖Δ_Pf‖²)^{1/2} ≤ C_κ(K)‖φ‖_{ℓ²(a)}‖f1_T‖. This proves Theorem 3.1 for m, given Proposition 5.2. ∎

## B3.6. Proof of Proposition 5.2, first part

𝔼_P = the mean over the leaves ℓ ∈ P with the weights a_ℓ (if a(P) > 0). For P ⊋ Q = Q(ℓ) with (Q,P) inside, d = d(Q,P), Leibniz' rule gives
  m_P(ℓ)c = ∫_{P∖P[Q]}[(t_Q−y₁)D_x^eK(x_Q,y)/e!+1_{e₁≥1}D_x^{e−𝟏}K(x_Q,y)/(e−𝟏)!]b(y)^Tc dσ(y) (6.1)
(the first term is absent if |e| = N₀+1); m_P(ℓ) = 0 if (Q,P) is not inside.

**6.1. The case e₁ ≥ 1.** By (6.1) and (K) |m_P(ℓ)c|² ≤ C2^{d(ℓ,P)/2}ℓ(P)^{−2N−2|e|+2}σ(P)Σ(P)[c]. Let ρ_P² = ℓ(P)^{−2N−2|e|+2}σ(P)Σ_{ℓ∈P}2^{d(ℓ,P)/2}a_ℓ. By (3.2) and (K1) (L = x₁−t_P, h = e−𝟏) Σ_{ℓ∈P}2^{d(ℓ,P)}a_ℓ ≤ Kℓ(P)^{2|e|−2}W_P[x₁−t_P], and σ(P)W_P[x₁−t_P] ≤ ∫_PW_P[x₁−y₁]dσ(y) ≤ Cℓ(P)^{2N} by (A). So ρ_P² ≤ CK𝔼_P2^{d/2}/𝔼_P2^d ≤ CK(𝔼_P2^d)^{−1/2} ≤ CK(𝔼_P2^{−d/4})² (Cauchy-Schwarz, Jensen), that is a(P)ρ_P ≤ (CK)^{1/2}Σ_{ℓ∈P}2^{−d(ℓ,P)/4}a_ℓ; summation over P gives (5.1). For (5.2) use the Cauchy-Schwarz inequality with the weights ρ_P and Σ_{P∈ℛ,P∋y}ρ_P ≤ 3C₂:
  Σ_ℓa_ℓ(Σ_P|m_P(ℓ)f_P|)² ≤ 3C₂Σ_{P∈ℛ}ρ_P^{−1}Σ_{ℓ∈P,Q(ℓ)≠P}a_ℓ|m_P(ℓ)f_P|² ≤ C·C₂Σ_{P∈ℛ}ρ_PΣ(P)[f_P] ≤ C·C₂∫_{S₀}|f|²Σ_{P∈ℛ,P∋y}ρ_Pdσ(y) ≤ C(K)‖f1_{S₀}‖². ∎

**6.2. The case e₁ = 0: the numbers ρ_P.** Let μ = |e|, 1 ≤ μ ≤ N₀, a_Q = Σ_{Q(ℓ)=Q}a_ℓ. By (K1) (L = 1, h = e) for Q ∈ 𝒮
  Σ_{ℓ∈Q}2^{d(ℓ,Q)}a_ℓ ≤ Kℓ(Q)^{2μ}|Q|_*. (6.2)
Let η_P² = (ℓ(P)^{2μ}w(P))^{−1}Σ_{ℓ∈P}2^{ε₁d(ℓ,P)}a_ℓ and ρ_P = η_P^θ+a_P/(ℓ(P)^{2μ}|P|_*) (0 if |P|_* = 0; then a(P) = 0 by (6.2)). As |P|_* ≤ 4w(P), η_P² ≤ 4K𝔼_P2^{ε₁d}/𝔼_P2^d ≤ 4K(𝔼_P2^d)^{−1/2}, so η_P^θ ≤ 4K(𝔼_P2^d)^{−θ/4} ≤ 4K𝔼_P2^{−θd/4} (Jensen), and a(P)a_P/(ℓ(P)^{2μ}|P|_*) ≤ Ka_P by (6.2). Hence a(P)ρ_P ≤ KΣ_{ℓ∈P}2^{−θd(ℓ,P)/4}a_ℓ+Ka_P, and (5.1) follows.

**6.3. Passage to points x.** Let ℛ, S₀, f be as in Proposition 5.2, f = f1_{S₀}, and F(y) = max_{P∈ℛ,P∋y}|b(y)^Tf_P|; ‖F‖_σ ≤ C‖f‖_σ by (1.1). For a leaf ℓ ∈ S₀ for which the sum in (5.2) is not empty, let P_min be the smallest P ∈ ℛ with P ⊋ Q(ℓ) and B(ℓ) = P_min[Q(ℓ)]. By the property of ℛ the P in (5.2) are exactly all P with B(ℓ) ⊊ P ⊆ S₀. The set ℬ of these cubes B consists of ℬ₁ = ℬ∩ℛ (then B(ℓ) = Q(ℓ)) and ℬ₂ = ℬ∖ℛ, which is a family of disjoint cubes. *Below x stands for a pair (J,x), x ∈ J ∈ 𝒥, J(x) := J, and ∫_Bφdw := Σ_{J∈𝒥,Q(J)⊆B}∫_Jφ(J,x)dw(x). The J of one generation are disjoint, those of different generations may be nested. So for fixed B (or P) and fixed d(J,B) (or d(J,P)) this is an integral over a subset of B (or P).* For B ∈ ℬ, x ∈ B let
  α_B(x) = ℓ(B)^{−2μ}Σ_Q2^{ε₁d(Q,B)}a_Q|Q|_*^{−1}2^{−ε₀d(J,Q)}, Q(J) ⊆ Q ⊆ B, Q = Q(ℓ) for some ℓ with B(ℓ) = B (a_Q > 0 implies |Q|_* > 0 by (6.2)).
By (6.2)
  α_B(x) ≤ CK2^{−ε₀d(J,B)}; α_B(x) ≤ 2^{−ε₀d(J,B)}ρ_B if B ∈ ℬ₁; (6.3)
and since Σ_J2^{−ε₀d(J,Q)}w(J) = |Q|_*, for every R ∈ ℛ and δ ≥ 1
  Σ_{B∈ℬ,B⊂R,d(B,R)=δ}∫_Bα_Bdw ≤ Σ_{ℓ∈R}2^{ε₁d(ℓ,R)}a_ℓ(2^{−δ}ℓ(R))^{−2μ} = 2^{2μδ}η_R²w(R). (6.4)
For B ⊊ P, x ∈ B and G ≥ 0 let 𝒵_PG(x) = ∫_{P∖P[J]}|x₁−y₁|K(x,y)G(y)dσ(y), Z_P(x) = 𝒵_P1(x). Let (Q,P) be inside, J ⊆ Q, y ∈ P∖P[Q]. By (K) K(x_Q,y) ≤ CK(x,y) for x ∈ J (integrate |∇log K| along the segment in Q), and |t_Q−y₁| ≤ |Q|_*^{−1}Σ_{Q(J)⊆Q}2^{−ε₀d(J,Q)}∫_J|x₁−y₁|dw. So by (6.1), (K) and the Cauchy-Schwarz inequality
  |m_P(ℓ)f_P|² ≤ C2^{2γ′μd(Q,P)}ℓ(P)^{−2μ}|Q|_*^{−1}Σ_{Q(J)⊆Q}2^{−ε₀d(J,Q)}∫_J(𝒵_PF)²dw, Q = Q(ℓ).
With (Σ_P|m_P(ℓ)f_P|)² ≤ CΣ_P2^{ε₁d(Q,P)/4}|m_P(ℓ)f_P|² and 2γ′μ ≤ ε₁/4 the left side of (5.2) is at most
  CΣ_{B∈ℬ}Σ_{B⊊P⊆S₀}2^{−(2μ−ε₁)d(B,P)}∫_Bα_B(𝒵_PF)²dw. (6.5)

**6.4. Reduction to F = 1.** Let x ∈ B ⊊ P, A = P∖P[J], P′ = P[J], κ_P(x) = sup_{y∈A}K(x,y). By (1.4) and (K)
  κ_P(x) ≤ C_κ2^{γNd(J,P)}ℓ(P)^{−N}, κ_P(x) ≤ C_κ2^{C₉γd(J,P)}inf_{y∈A}K(x,y); (6.6)
for the second claim join two points of A with the sphere |z−x| = 2√nℓ(P) along rays from x, and with each other on the sphere (n = 1: A lies on one side of x), and integrate |∇_y log K| ≤ C/|x−y|. Let τ = τ_{P,P′} be the mean of y₁ on A with respect to σ, 𝔢(P) = min_c∫_P(y₁−c)²dσ. By (A) w(P)𝔢(P) ≤ Cℓ(P)^{2N}. By the Cauchy-Schwarz inequality
  𝒵_PF(x) ≤ κ_P(x)|x₁−τ|∫_AF dσ+κ_P(x)𝔢(P)^{1/2}(∫_PF²dσ)^{1/2}. (6.7)
*Second term.* By (6.6) its contribution to (6.5) is at most C_κΣ_{P∈ℛ}(∫_PF²dσ)w(P)^{−1}Σ_{B⊊P}2^{−(2μ−ε₁)d(B,P)}∫_Bα_B2^{2γNd(J,P)}dw. The part of the inner sum with d(B,P) = d₁, d(J,B) = j is, by (6.3) and (6.4), at most 2^{−(2μ−ε₁)d₁+2γN(d₁+j)}min(CK2^{−ε₀j}, 2^{2μd₁}η_P²)w(P). With min(s,t) ≤ s^{1−ϑ}t^ϑ the sum over d₁, j is ≤ C(K)η_P^{2ϑ}w(P) ≤ C(K)ρ_Pw(P). So we get ≤ C_κ(K)∫F²Σ_{P∈ℛ,P∋y}ρ_Pdσ ≤ C_κ(K)‖F‖².
*First term.* Its contribution is ≤ CΣ_{P∈ℛ}Σ_{P′∈ch(P)}c_{P,P′}⟨F⟩²_{P∖P′}, where
  c_{P,P′} = σ(P∖P′)²Σ_{B∈ℬ,B⊆P′}2^{−(2μ−ε₁)d(B,P)}∫_Bα_Bκ_P²|x₁−τ_{P,P′}|²dw.
As |x₁−τ|²σ(A) ≤ ∫_A(x₁−y₁)²dσ, (6.3), (6.6) and (A) give c_{P,P′} ≤ C_κ(K)σ(P∖P′). By the second claim in (6.6), κ_P(x)|x₁−τ|σ(A) ≤ C_κ2^{C₉γd(J,P)}Z_P(x). So, for S ∈ ℛ, Σ_{P∈ℛ,P⊆S}Σ_{P′}c_{P,P′} ≤ C_κ𝒬(S),
  𝒬(S) = Σ_{B∈ℬ}Σ_{B⊊P⊆S}2^{−ωd(B,P)}∫_Bα⁺_BZ_P²dw, ω = 2μ−2ε₁, α⁺_B(x) = 2^{ε₁d(J,B)}α_B(x).

> **Key estimate.** 𝒬(S) ≤ C_κ(K)σ(S) for all S ∈ ℛ. (6.8)

*(6.8) implies (5.2).* ⟨F⟩²_{P∖P′} ≤ Σ_{P″∈ch(P),P″≠P′}(σ(P″)/σ(P∖P′))⟨F⟩²_{P″}. So the first term is ≤ CΣ_{P″}c″_{P″}⟨F⟩²_{P″}, where c″_{P″} = Σ_{P′≠P″}c_{P,P′}σ(P″)/σ(P∖P′) for the children P″ of P ∈ ℛ. We have c″_{P″} ≤ C_κ(K)σ(P″), and for S ∈ ℛ Σ_{P″⊊S}c″_{P″} ≤ Σ_{P⊆S}Σ_{P′}c_{P,P′} ≤ C_κ(K)σ(S). So (1.2) applies, and (6.5) ≤ C_κ(K)‖F‖² ≤ C_κ(K)‖f‖². ∎

## B3.7. Proof of the key estimate

Fix S ∈ ℛ. *R, P always denote cubes of ℛ contained in S.* For x ∈ B ∈ ℬ, J = J(x), all cubes R with B ⊊ R ⊆ S belong to ℛ. For these R let A_R = R∖R[J] and
  E^±_R(x) = ∫_{A_R∩{±(x₁−y₁)>0}}|x₁−y₁|K(x,y)dσ(y), Z_R = E^+_R+E^−_R, E_R = E^+_R−E^−_R, T_R(x) = T1_R(x) (also for R = B).
Then T_R(x)−T_{R[J]}(x) = E_R(x). The tests give ∫|T1_R|²dw ≤ σ(R). Put
  n_R² = w(R)^{−1}(σ(R)+∫_R|T1_S|²dw).
By (1.4) and (K), as in (6.6), E^±_R(x) ≤ C_κ2^{γNd(J,R)}ℓ(R)^{−N}∫_{A_R∩{±(x₁−y₁)>0}}|x₁−y₁|dσ. (7.1)

**7.1. Three simple facts.** (a) *Spread.* Let X_±(R;x) = ∫_{R∩{±(x₁−y₁)>0}}|x₁−y₁|dσ. Then X_+X_− ≤ Cℓ(R)^{2N}σ(R)/w(R). Indeed σ(R)𝔢(R) = ½∫_R∫_R(y₁−y₁′)²dσ(y)dσ(y′); the pairs with y₁, y₁′ on different sides of x₁ give at least ∫_{y₁<x₁}∫_{y₁′>x₁}(|x₁−y₁|+|x₁−y₁′|)²dσdσ ≥ 4X_+X_−; and w(R)𝔢(R) ≤ Cℓ(R)^{2N} by (A).
(b) For fixed j ≥ 0: ∫_{x∈P, d(J,P)=j}Z_P(x)²dw ≤ C_κ2^{2γNj}σ(P), by (7.1), the Cauchy-Schwarz inequality and (A).
(c) By (6.3), (6.4): α⁺_B ≤ CK2^{−(ε₀/2)d(J,B)}; α⁺_B ≤ 2^{−(ε₀/2)d(J,B)}ρ_B for B ∈ ℬ₁. Hence for every point x and every B ∈ ℬ, x ∈ B,
  Σ_{J∈𝒥,J∋x,Q(J)⊆B}α⁺_B(J,x) ≤ Cρ_B if B ∈ ℬ₁, and ≤ CK if B ∈ ℬ₂; (7.2′)
and
  Σ_{B∈ℬ,B⊂R,d(B,R)=δ}∫_{B∩{d(J,B)=j}}α⁺_Bdw ≤ 2^{ε₁j+2μδ}η_R²w(R). (7.2)

**7.2. Peaks.** For x ∈ B let cost_P(x) = 2^{−ωd(B,P)}α⁺_B(x)Z_P(x)². Call P ⊋ B a *peak* for x if Z_R(x) ≤ C₃2^{−(1−ε)d(R,P)}Z_P(x) for all B ⊊ R ⊊ P. If P is not a peak, there is R with Z_P < C₃^{−1}2^{(1−ε)d(R,P)}Z_R, so cost_P(x) ≤ C₃^{−2}2^{(2−2ε−ω)d(R,P)}cost_R(x) ≤ C₃^{−2}2^{−εd(R,P)}cost_R(x), because ω ≥ 2−2ε₁ and ε₁ ≤ ε/2. Choose C₃ with C₃^{−2}Σ_{d≥1}2^{−εd} ≤ ½. Iterating P ↦ R we arrive at a peak, so Σ_Pcost_P(x) ≤ 2Σ_{P peak}cost_P(x). Choose s with Σ_{d≥s}C₃2^{−(1−3ε)d} ≤ 1/200 (C₃ ≥ 1), and δ₁ = 1/(16(s+2)).

**7.3. The chain.** For a large constant C₀ = C₀(κ) let C₀(R) = C₀+⌈(γ/ε)d(J,R)⌉. P^{(i)} is the ancestor of P with d(P,P^{(i)}) = i.

> **Lemma 7.1.** Let x ∈ B ⊊ P, P a peak for x, e₀ = Z_P(x) > 0. Then (V) |T_B(x)| ≥ e₀/8, or (U) |T_S(x)| ≥ e₀/16, or
> (N) there are L ≥ 0, cubes P = P₀ ⊊ P₁ ⊊ … ⊊ P_L ⊆ R ⊆ S and integers I₀, …, I_L ≥ 0, D₀, …, D_{L−1} ≥ C₀, I′ ≥ 0 with d(P_l,P_{l+1}) = I_l+D_l, d(P_L,R) = I_L+I′, I′ ≤ C₀(P_L^{(I_L)}), such that
>   (N1) σ(P_l) ≤ 2^{−BI_l}σ(P_l^{(I_l)}), 0 ≤ l ≤ L; (N2) Z_{P_{l+1}}(x) ≥ 2^{(1−4ε)D_l}Z_{P_l}(x), 0 ≤ l < L;
>   (N3) Z_{P_L}(x)² ≤ C_κ2^{2NI_L+(ε₁/2)d(J,R)}n_R².

*Proof.* Assume that (V), (U) are false. We construct P_l, e_l = Z_{P_l}(x), with
  Σ_{B⊊R⊊P_l,d(R,P_l)≥s}Z_R(x) ≤ e_l/64, Σ_{B⊊R⊊P_l}Z_R(x) ≤ C₄e_l, e_l ≥ e₀. (7.3)
For l = 0 this holds because P is a peak. Let P_l be given. The reflection x₁ → −x₁ (for x and y) changes the sign of k and keeps (K); so we may assume E^+_{P_l}(x) ≥ E^−_{P_l}(x).
*Step 1.* If E^−_R(x) ≥ δ₁e_l for some R, B ⊊ R ⊆ P_l, d(R,P_l) < s, then by (7.1) and 7.1(a) for the cube P_l
  ½δ₁e_l² ≤ E^+_{P_l}E^−_R ≤ C_κ2^{2γNd(J,P_l)}2^{Ns}ℓ(P_l)^{−2N}X_+(P_l;x)X_−(P_l;x) ≤ C_κ2^{2γNd(J,P_l)}σ(P_l)/w(P_l).
So (N) holds with L = l, R = P_l, I_l = I′ = 0. Otherwise E^+_{P_l} ≥ (1−δ₁)e_l, and as T_{P_l} = T_B+Σ_{B⊊R⊆P_l}E_R,
  T_{P_l}(x) ≥ −e₀/8−e_l/64−sδ₁e_l+(1−2δ₁)e_l ≥ ¾e_l. (7.4)
*Step 2.* Let R_i = P_l^{(i)}, 0 ≤ i ≤ h, R_h = S, 𝒫_i = e_l+Σ_{0<i′≤i}E^+_{R_{i′}}(x), 𝒩_i = Σ_{0<i′≤i}E^−_{R_{i′}}(x). As long as 𝒩_i ≤ 𝒫_i/8, (7.4) gives
  T_{R_i}(x) ≥ ¾e_l+(𝒫_i−e_l)−𝒩_i ≥ ½𝒫_i. (7.5)
Since T_S(x) < e₀/16 ≤ e_l/16, there is a first index I_* ∈ [1,h] with 𝒩_{I_*} > 𝒫_{I_*}/8 ≥ e_l/8 (otherwise (7.4), if h = 0, or (7.5) for i = h would give T_S(x) ≥ ½e_l). By (7.1), where ℓ(R_{i′}) ≥ ℓ(P_l), and 7.1(a)
  e_l²/16 ≤ E^+_{P_l}𝒩_{I_*} ≤ C_κ2^{2γNd(J,R_{I_*})}ℓ(P_l)^{−2N}X_+X_−(R_{I_*};x) ≤ C_κ2^{2γNd(J,R_{I_*})+2NI_*}σ(R_{I_*})/w(R_{I_*}). (7.6)
*Step 3 (light steps).* Start with I = 0. Suppose that I < I_* has been reached and σ(P_l) ≤ 2^{−BI}σ(R_I). Let I″ = I+C₀(R_I). If I″ ≥ I_*, then (N) holds with L = l, I_l = I, R = R_{I_*}, I′ = I_*−I: (N3) follows from (7.6), I_* ≤ I+C₀(R_I), and (1.3). Let I″ < I_*, and let
  Err = Σ_{I″<i≤h}2^{−(1−2ε)(i−I)}Z_{R_i}(x).
*Case 1: Err ≤ c₁𝒫_{I″}* (c₁ = c₁(κ) > 0 small, see (7.9)). By (7.5) and the negation of (U), T_S(x)−T_{R_{I″}}(x) ≤ e_l/16−½𝒫_{I″} ≤ −¼𝒫_{I″}. Let z ∈ R_I be any point with z₁ ≤ x₁. For y ∈ S∖R_{I″} we have K(z,y) > 0 and z₁−y₁ ≤ x₁−y₁. Hence
  T_S(z)−T_{R_{I″}}(z) = ∫_{S∖R_{I″}}(z₁−y₁)K(z,y)dσ(y) ≤ ∫_{S∖R_{I″}}(x₁−y₁)K(z,y)dσ(y)
   ≤ T_S(x)−T_{R_{I″}}(x)+∫_{S∖R_{I″}}|x₁−y₁||K(z,y)−K(x,y)|dσ(y). (7.7)
Let y ∈ A_{R_i}, i > I″. By (1.4) |x−y| ≥ c_κ2^{−γd(J,R_i)}ℓ(R_i), and d(J,R_i) = d(J,R_I)+(i−I), γd(J,R_I) ≤ ε(i−I) by the choice of C₀(R_I). So
  |z−x| ≤ √nℓ(R_I) ≤ C_κ2^{−(1−2ε)(i−I)}|x−y| ≤ ½|x−y| (C₀ large), |K(z,y)−K(x,y)| ≤ C_κ2^{−(1−2ε)(i−I)}K(x,y), (7.8)
by (K) on the segment [x,z]. So the last integral in (7.7) is ≤ C_κErr ≤ C_κc₁𝒫_{I″} ≤ ⅛𝒫_{I″} for a suitable c₁, and
  T_{R_{I″}}(z)−T_S(z) ≥ ⅛𝒫_{I″} ≥ ⅛e_l for all z ∈ R_I with z₁ ≤ x₁. (7.9)
– If w{z ∈ R_I : z₁ ≤ x₁} ≥ ½w(R_I), then by (7.9) and the tests w(R_I)e_l² ≤ C(∫|T1_{R_{I″}}|²dw+∫_{R_I}|T1_S|²dw) ≤ C(σ(R_{I″})+∫_{R_I}|T1_S|²dw). If σ(R_{I″}) ≤ 2^{BC₀(R_I)}σ(R_I), then e_l² ≤ C2^{BC₀(R_I)}n²_{R_I}, and (N) holds with L = l, I_l = I, R = R_I, I′ = 0 (use (1.3)). If σ(R_{I″}) > 2^{BC₀(R_I)}σ(R_I) (*light step*), then σ(P_l) ≤ 2^{−BI″}σ(R_{I″}); go on with I″ in place of I.
– If w{z ∈ R_I : z₁ > x₁} ≥ ½w(R_I): for these z and the y ∈ A_{P_l} with y₁ < x₁ we have z₁−y₁ > x₁−y₁ > 0, so ∫_{R_I}(z₁−y₁)²dσ(y) ≥ X²/σ(P_l), X = ∫_{A_{P_l}∩{y₁<x₁}}(x₁−y₁)dσ ≥ c_κ2^{−γNd(J,P_l)}ℓ(P_l)^Ne_l by (7.1). Integrate over z and use (A): w(R_I)e_l² ≤ C_κ2^{2NI+2γNd(J,P_l)}σ(P_l) ≤ C_κ2^{2NI+2γNd(J,P_l)}σ(R_I). So (N) holds with L = l, I_l = I, R = R_I, I′ = 0.
*Case 2: Err > c₁𝒫_{I″}.* Then for some i > I″ Z_{R_i}(x) ≥ c_κ2^{(1−3ε)(i−I)}𝒫_{I″}. Choose i ∈ (I″,h] such that Z_{R_i}(x)2^{−(1−3ε)i} is maximal, and put I_l = I, D_l = i−I > C₀(R_I) ≥ C₀, P_{l+1} = R_i, e_{l+1} = Z_{R_i}(x). Then e_{l+1} ≥ c_κ2^{(1−3ε)D_l}𝒫_{I″} ≥ 2^{(1−4ε)D_l}e_l (C₀ large); this is (N2), and (N1) holds for l. *(7.3) for l+1:* for I″ < i′ < i Z_{R_{i′}}(x) ≤ 2^{−(1−3ε)(i−i′)}e_{l+1}; the sum over i−i′ ≥ s is ≤ e_{l+1}/200. For 0 < i′ ≤ I″ ΣZ_{R_{i′}} ≤ 𝒫_{I″}+𝒩_{I″} ≤ 2𝒫_{I″}, and Z_{P_l}+Σ_{B⊊R⊊P_l}Z_R ≤ (1+C₄)e_l ≤ (1+C₄)𝒫_{I″}; since 𝒫_{I″} ≤ c_κ^{−1}2^{−(1−3ε)C₀}e_{l+1}, these terms are together ≤ e_{l+1}/200 for C₀ large. So (7.3) holds with C₄ = C₄(ε,C₃). Go to Step 1 with l+1.
The cubes grow and are contained in S; so the procedure ends, with (N). ∎
(The constants are chosen in the order C₃, s, δ₁, C₄, c₁(κ), C₀(κ).)

**7.4. Summation.** *(V).* These terms contribute to 2ΣΣ∫cost_P at most CΣ_{B∈ℬ,B⊊S}Σ_{P⊋B}2^{−ωd(B,P)}∫_Bα⁺_B|T1_B|²dw ≤ CΣ_{B∈ℬ₁,B⊂S}ρ_Bσ(B)+C(K)Σ_{B∈ℬ₂,B⊂S}σ(B) ≤ C(K)σ(S), by (7.2′), the path condition in Proposition 5.2, and because the B ∈ ℬ₂ are disjoint.
*(U).* At most CΣ_BΣ_P2^{−ωd(B,P)}∫_Bα⁺_B|T1_S|²dw ≤ C∫_S|T1_S(x)|²(Σ_{B∈ℬ,B∋x}Σ_{J∋x,Q(J)⊆B}α⁺_B(J,x))dw(x). By (7.2′) the double sum is ≤ CΣ_{B∈ℬ₁,B∋x}ρ_B+CK ≤ C(K), because ℬ₁ ⊂ ℛ, Σ_{B∈ℛ,B∋x}ρ_B ≤ 3C₂, and the B ∈ ℬ₂ are disjoint. So (U) contributes ≤ C(K)∫_S|T1_S|²dw ≤ C(K)σ(S).
*(N).* Fix R and a *pattern*: the numbers j = d(J,B), d₁ = d(B,P), L, I_l, D_l, I′. Let 𝓘 = ΣI_l, 𝓓 = ΣD_l, and let 𝒳 be the sum of ∫cost_P over all x, B, P with these data. We have d(J,R) = j+d₁+𝓘+𝓓+I′ and I′ ≤ C₀+1+(γ/ε)d(J,R), so 2^{2μI′} ≤ C_κ2^{(ε₁/4)(j+d₁+𝓘+𝓓)}. Three estimates:
(i) By (N2), (N3) Z_P(x)² ≤ 2^{−2(1−4ε)𝓓}C_κ2^{2N𝓘+(ε₁/2)d(J,R)}n_R²; so by (7.2) with δ = d(B,R) = d₁+𝓘+𝓓+I′ and ω = 2μ−2ε₁
  𝒳 ≤ C_κ2^{4ε₁(j+d₁)+(2μ−2+8ε+2ε₁)𝓓+(2N+2μ+2ε₁)𝓘}η_R²w(R)n_R².
(ii) By 7.1(b), (c) for fixed P the integral is ≤ C_κK2^{−ωd₁−(ε₀/2)j+2γN(j+d₁)}σ(P); by (N1) and because P_l^{(I_l)} ⊂ P_{l+1} contains 2^{nI_l} cubes of the size of P_l, the sum over P ⊂ R is ≤ 2^{−(B−n)𝓘}σ(R):
  𝒳 ≤ C_κK2^{−ωd₁−(ε₀/2)j+2γN(j+d₁)−(B−n)𝓘}σ(R).
(iii) By (N2) Z_P(x)² ≤ 2^{−2(1−4ε)𝓓}Z_{P_L}(x)², and 7.1(b) for the cubes P_L ⊆ R gives
  𝒳 ≤ C_κK2^{−ωd₁−(ε₀/2)j+2γN(j+d₁+𝓘+𝓓)−2(1−4ε)𝓓}σ(R).
Now 𝒳 ≤ (i)^ϑ(ii)^{(1−ϑ)/2}(iii)^{(1−ϑ)/2}. With ϑ = 1/(16(N₀+1)), 1 ≤ μ ≤ N₀, B−n = 8N+8N₀+16 the exponents are: of 𝓓: ≤ ϑ(2μ+1)−(1−ϑ)(1−4ε)+γN ≤ −½; of 𝓘: ≤ ϑ(2N+2μ+1)−½(1−ϑ)(B−n)+γN ≤ −1; of d₁: ≤ 4ε₁ϑ−(1−ϑ)ω+2γN ≤ −½; of j: ≤ 4ε₁ϑ−(1−ϑ)ε₀/2+2γN ≤ −ε₀/8. As σ(R) ≤ w(R)n_R² and 2ϑ = θ,
  𝒳 ≤ C_κ(K)2^{−(ε₀/8)j−½(d₁+𝓘+𝓓)}η_R^θw(R)n_R².
For given j, d₁ and Λ = 𝓘+𝓓 we have L ≤ Λ/C₀, so the number of the sequences (I_l), (D_l) is at most C2^{Λ/8} (C₀ large), and I′ takes at most C_κ2^{(j+d₁+Λ)/100} values. Hence the sum over all patterns is ≤ C_κ(K)η_R^θw(R)n_R², and
  Σ_{R∈ℛ,R⊆S}η_R^θw(R)n_R² ≤ ∫_S(Σ_{R∈ℛ,R∋y}ρ_R)(dσ(y)+|T1_S(y)|²dw(y)) ≤ 3C₂(σ(S)+∫_S|T1_S|²dw) ≤ 6C₂σ(S).
This proves (6.8), Proposition 5.2, Theorem 3.1, Proposition 2.1 and Theorems B9, B8. ∎

## B3.8. Ledger, sources, points to attack

| Claim | Status | Rests on |
|---|---|---|
| Theorem B9 (all kernels (x₁−y₁)K, K > 0 with (K), all pairs of measures, p = 2) | proved | [S], Lemmas 1-3 and Section 6; the rest is written out here |
| Theorem B8 (one Riesz transform: tests on 1_R(α+βx_i) characterize boundedness) | proved | Theorem B9; [B], proof of Theorem B1(ii) |
| the same for kernels P(x,y)K(x,y), P another polynomial (Riesz transforms of higher order); p ≠ 2; local tests | NOT claimed | – |

*Numerical sanity check* (no proof value): n = 2, R₁, hill climbing over the positions and masses of N+N points, N = 3, 4, 6, 8, 10: the largest value found of ‖T‖² divided by the larger of the two affine test constants (squares spanned by pairs of points) was 1.67, 1.62, 1.77, 1.67, 1.66.

*What is new compared with Part A.* In Part A the tails have the natural size separately in every monomial. Here 𝒜 gives the size only in total, and by [B2], Proposition B7, this is not enough. For the monomials with e₁ ≥ 1 the argument of Part A works. For the monomials x^e with e₁ = 0 the block is absolutely bounded between the stopping cubes (Proposition 5.2), because all Taylor coefficients of the tails are dominated by the field of zeroth order, |D^eK| ≤ CK|x−y|^{−|e|}, and this field is controlled by the tests in L²(w): if it is large at a point x on the scale P, then it is (N) balanced, or compensated on a larger scale R, and then the spread of y₁ on R or the typical points of R (7.7)-(7.9) bound it by n_R; or (U) not compensated, and then ∫|T1_S|² pays; or (V) already present in the cube B.

*Quoted without proof:* [S], Lemmas 1-3, device (3.5), averaging over random grids; [B], Theorem B1(ii); the scalar Carleson embedding theorem. No unrefereed result is used.

*Points to attack.* (1) (7.7): here an inequality is multiplied by K(z,y) > 0; z is an arbitrary point of R_I, no goodness of z is needed, because y ∉ R_{I″} and (1.4) holds for x. (2) Case 1, second alternative (typical points on the other side of x₁). (3) Case 2: the choice of i by the maximum gives (7.3). (4) 7.4: every loss 2^{CI} is paid by the light steps (N1), every loss 2^{(2μ−2)D} by the interpolation between (i) and (iii). (5) The path condition Σρ_P ≤ 3C₂ holds for every y, so it may be integrated against dσ and |T1_S|²dw. (6) (K1) contains the measure W_S (good cubes J only, weights 2^{−ε₀d}); this replaces the exponent λ(S) of Part A in Lemma 5.1(ii). (7) 6.4: averages over P∖P′ are replaced by averages over the children P″. (8) 4.1: Lemmas 1-3 of [S] with constants c ∈ ℂ² for the matrix measure bb^Tdσ and the exponent N ≥ n. (9) (1.1): the maximal function of the matrix averages.

## B3.9. Proposed text for the sheet N017 (LaTeX)

```latex
\begin{theorem}[one Riesz transform, $p=2$, arbitrary measures]\label{t:oneR}
Let $\sigma,w$ be any positive locally finite measures on $\R^n$; common point masses are allowed. Let $1\le i\le n$ and $k(x,y)=(x_i-y_i)\,\Omega'(\frac{x-y}{|x-y|})\,|x-y|^{-n-1}$ with $\Omega'\in C^\infty(S^{n-1})$, $\Omega'>0$; for $\Omega'=1$ this is the kernel of the $i$-th Riesz transform. Then $N$ is comparable with the least constant $C$ such that for all $0<a<b<\infty$, all cubes $Q$ and all $q(x)=\alpha+\beta x_i$, $\alpha,\beta\in\R$,
\[
\|T_{a,b}(q\mathbf 1_Q)\|_{L^2(w)}\le C\|q\mathbf 1_Q\|_{L^2(\sigma)}\quad\text{and}\quad \|T'_{a,b}(q\mathbf 1_Q)\|_{L^2(\sigma)}\le C\|q\mathbf 1_Q\|_{L^2(w)} .
\]
So two test functions for each cube are enough: $\mathbf 1_Q$ and $(x_i-c)\mathbf 1_Q$, where $c$ is the mean of $x_i$ on $Q$ with respect to $\sigma$ (for $T_{a,b}$) or $w$ (for $T'_{a,b}$). For $n\ge2$ the functions $\mathbf 1_Q$ alone are not enough, and the $A_2$ conditions are not necessary (Theorem~\ref{t:uncond}(iii)); the following condition and its dual are necessary and take their place:
\[
\sup_Q\int_Q\int_{\R^n}\frac{(x_i-y_i)^2}{(\ell(Q)+|y-c_Q|)^{2n+2}}\,d\sigma(y)\,dw(x)\le CN^2 .
\]
\end{theorem}
```
