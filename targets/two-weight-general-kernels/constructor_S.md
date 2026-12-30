Curated by Paata Ivanisvili

# N017, p = 2: tests on polynomials bound every smooth Calderón-Zygmund operator with two measures (unconditional)

Constructor S. Started Tuesday 29 December 2026, 9:05 PM PT. Complete and re-read by the author before MAIN_READY.txt was written.

## 0. Claims

**Measures.** An r×r *matrix measure* σ on ℝⁿ is a countably additive map from the bounded Borel sets to the positive semidefinite complex r×r matrices; ‖f‖_σ² = ∫⟨dσ f,f⟩. For r = 1 these are the locally finite positive measures. Cubes have sides parallel to the axes; ℓ(Q), c_Q are side length and centre.

**Kernels.** 𝒦(C₀): all k: {x ≠ y} → ℂ whose derivatives in x and in y up to order n+1 are continuous and satisfy |D_x^jk(x,y)|+|D_y^jk(x,y)| ≤ C₀|x−y|^{−n−j}, 0 ≤ j ≤ n+1; k(x,x) := 0. (Vector kernels: apply the theorem to the components.) No mixed derivatives are assumed. Let k be bounded and k(x,y) = 0 for |x−y| ≥ b, for some b < ∞. Put
  Tf(x) = ∫k(x,y)dσ(y)f(y), T*g(y) = ∫k̄(x,y)dw(x)g(x).

**Constants.** 𝒫 is the space of the ℂʳ-valued polynomials on ℝⁿ of degree ≤ n.
  𝒜² = sup_Q tr(w(Q)∫dσ(y)/(ℓ(Q)+|y−c_Q|)^{2n})+sup_Q tr(σ(Q)∫dw(x)/(ℓ(Q)+|x−c_Q|)^{2n}) (integrals over ℝⁿ, no hole),
  𝓑 = sup‖T(1_Qp)‖_w/‖1_Qp‖_σ, 𝓑* = sup‖T*(1_Qp)‖_σ/‖1_Qp‖_w over cubes Q and p ∈ 𝒫 (nonzero denominators).

> **Theorem 1.** ‖T‖_{L²(σ)→L²(w)} ≤ C(𝒜+𝓑+𝓑*) with C = C(n,r,C₀). In particular C does not depend on b or on sup|k|.

> **Corollary 2 (r = 1).** Hypothesis (H) of the sheet N017 is true for all pairs σ, w without common point masses, that is, with σ({t})w({t}) = 0 for all t ∈ ℝⁿ; there 𝒜 may be defined with holes (integrals over ℝⁿ∖Q). Hence for these pairs, unconditionally: (a) if k is non-degenerate, then N ~ 𝓑_n; (b) if n = 1 and k is non-degenerate, then N ~ 𝒯; (c) for doubling measures the whole of Theorem (c) of the sheet holds (doubling measures have no point masses). This contains all weights u, v.

*Not claimed:* pairs with common point masses (Theorem 1 does not apply, 𝒜 = ∞ for r = 1); p ≠ 2; degenerate kernels beyond Theorem 1. The statement (H) itself, also with common point masses, is Theorem 3.1 of the unrefereed preprint arXiv:2612.32079 of Li, Shen, Volberg and Wick; that paper is not used here. The proof is the one of `targets/almost-intertwiners-testing/constructor_S.md` (N013), written for ℝⁿ and general kernels; all details are repeated.

**Finiteness.** ‖T‖ < ∞ if 𝒜 < ∞: divide ℝⁿ into cubes of side b. For two such cubes I, I′ at distance < b the square of the Hilbert-Schmidt norm of 1_IT1_{I′} is at most sup|k|²tr(w(I)σ(I′)) ≤ C sup|k|²b^{2n}𝒜², and each I has at most C partners I′.

## 1. Consequences of A₂, and the kernel

C denotes constants that depend only on n, r, C₀. For a positive semidefinite M and a vector c, M[c] = ⟨Mc,c⟩. We assume 𝒜+𝓑+𝓑* < ∞. If 0 ≤ X ≤ X′, 0 ≤ Y ≤ Y′, then tr(XY) ≤ tr(X′Y′).

(1.1) *If S, S′ lie in a cube G, then tr(w(S)σ(S′)) ≤ C𝒜²ℓ(G)^{2n}*, because |y−c_G| ≤ √nℓ(G) on G.

(1.2) *Vectors.* Write dw = W d|w|, |w| = tr w, tr W = 1. Let J, E be bounded Borel sets, u ∈ L²(σ), ψ a Borel function on J×E with |ψ| ≤ β, and v(x) = ∫_Eψ(x,y)dσ(y)u(y). Then
  ‖1_Jv‖_w² = ∫_J|W^{1/2}v|²d|w| ≤ β²tr(w(J)σ(E))‖1_Eu‖_σ².
Indeed |⟨v(x),e⟩| ≤ β‖1_Eu‖_σσ(E)[e]^{1/2} for e ∈ ℂʳ, so v(x) = σ(E)^{1/2}v′(x) with |v′(x)| ≤ β‖1_Eu‖_σ, and |W^{1/2}v|² ≤ tr(Wσ(E))|v′|².

**1.3. The remainder.** Let J be a cube. For x ∈ J and |y−c_J| ≥ 2√nℓ(J) put
  ρ_J(x,y) = k(x,y)−Σ_{|α|≤n}(x−c_J)^αD_x^αk(c_J,y)/α!.
For x′ ∈ J, |x′−c_J| ≤ √nℓ(J)/2 ≤ |y−c_J|/4, so by Taylor's formula
  |ρ_J(x,y)| ≤ Cℓ(J)^{n+1}|y−c_J|^{−2n−1}.  (1.3)
*Regularity in y.* Let R ≥ 4√nℓ(J), |y−c_J| ≥ R, |y′−c_J| ≥ R, |y−y′| ≤ R/8, and η = 1/(2(n+1)²). Then for x ∈ J
  |ρ_J(x,y)−ρ_J(x,y′)| ≤ CR^{−n}(ℓ(J)/R)^{n+1/2}(|y−y′|/R)^η.  (1.4)
*Proof.* Let t = |y−y′|/R > 0, B = B(c_J,R/4) and F = k(·,y)−k(·,y′) on B. The points of the segment [y,y′] have distance ≥ 5R/8 from B's points, so |F| ≤ CtR^{−n} and |D^{n+1}F| ≤ CR^{−2n−1} on B. For 0 < h ≤ R/4 and 0 ≤ i ≤ n, |D^iF(c_J)| ≤ C(h^{−i}sup_B|F|+h^{n+1−i}sup_B|D^{n+1}F|) (compare F on B(c_J,h) with its Taylor polynomial of degree n, and use that all norms on the polynomials of degree ≤ n are equivalent). With h = ¼Rt^{1/(n+1)} this is ≤ CR^{−n−i}t^{1−i/(n+1)} ≤ CR^{−n−i}t^{1/(n+1)}. Since J ⊂ B, ρ_J(x,y)−ρ_J(x,y′) = F(x)−Σ_{|α|≤n}(x−c_J)^αD^αF(c_J)/α! is at most CR^{−n}t^{1/(n+1)}. By (1.3) it is also at most CR^{−n}(ℓ(J)/R)^{n+1}. Now min(a,b) ≤ a^θb^{1−θ} with θ = 1/(2(n+1)). ∎

## 2. Grids, projections, good cubes

**2.1. Grids.** Since ‖T‖ < ∞, it is enough to bound ⟨Tf,g⟩_w for f ∈ L²(σ), g ∈ L²(w) of norm 1 that vanish off a cube K₀ = [−L/4,L/4)ⁿ, with a constant that does not depend on L; we take L = 2^{M₀}. For ω ∈ [0,L/8)ⁿ let Q₀ = ω+[−L/2,L/2)ⁿ, 𝒟₀ = {Q₀}, and let 𝒟_j be the set of the 2^{jn} half-open dyadic subcubes of Q₀ of side 2^{−j}L; 𝒟 = 𝒟^ω = ⋃𝒟_j. Let 𝒟′ = 𝒟^{ω′} be a second grid with top cube Q₀′. 𝒟 is used for σ, 𝒟′ for w. The distance between K₀ and the complement of Q₀ is at least L/8. P̂ is the parent of P ≠ Q₀, ch_i(P) the set of the 2^{in} cubes of 𝒟 in P of side 2^{−i}ℓ(P). For almost all ω, ω′ the boundaries of all these cubes are null sets for σ and w; only such ω, ω′ are used. So it does not matter whether the tests are made on closed or on half-open cubes.

**2.2. Projections.** For I ∈ 𝒟 let Π_If be the orthogonal projection in L²(σ) of 1_If onto {1_Ip : p ∈ 𝒫}, Π_j = Σ_{I∈𝒟_j}Π_I, Δ_I = Σ_{C∈ch_1(I)}Π_C−Π_I; in the same way Π′_J, Π′_j, Δ′_J for J ∈ 𝒟′ in L²(w). As 1_Ip = Σ_C1_Cp, the Δ_I are orthogonal projections, mutually orthogonal and orthogonal to ran Π₀; Δ_If is of the form 1_Cp, p ∈ 𝒫, on each child C of I, and
  Δ_I(1_Ip) = 0, Δ′_J(1_Jp) = 0 for p ∈ 𝒫.  (2.1)
If f = 0 off K₀, then Π_jf → f in L²(σ) as j → ∞, uniformly in ω: for continuous f compare with f(c_I) on I; these f are dense.
From (2.1): *if J ∈ 𝒟′, u ∈ L²(σ), and E is a bounded subset of {|y−c_J| ≥ 2√nℓ(J)}, then*
  ‖Δ′_JT(1_Eu)‖_w ≤ ‖1_J∫_Eρ_J(·,y)dσ(y)u(y)‖_w,  (2.2)
because on J the difference T(1_Eu)−∫_Eρ_Jdσu is a polynomial in 𝒫.

**2.3. Good cubes.** Let γ = 1/(4n+2), κ ≥ 4 an integer that will depend only on n, and U = 2^{−κ/2}. A cube J ∈ 𝒟′_{j+κ}, j ≥ 0, that meets K₀ lies in Q₀ (its side is ≤ L/16). It is *good* if for all 1 ≤ i ≤ j its distance to the boundaries of the cubes of 𝒟_i is at least U2^{−γj−(1−γ)i}L. Then J lies in exactly one P_i(J) ∈ 𝒟_i, 0 ≤ i ≤ j; Q(J) := P_j(J), so ℓ(Q(J)) = 2^κℓ(J). All cubes of 𝒟′_i with i < κ are called good. The good cubes of 𝒟 are defined in the same way with respect to 𝒟′.
Let ω be uniformly distributed in [0,L/8)ⁿ and J fixed. For given i ≥ 1 and D > 0 the probability that a hyperplane {y_m = ω_m+L/2+2^{−i}Lz}, z ∈ ℤ, is at distance < D from J is at most 8·2^iL^{−1}(ℓ(J)+2D). Hence
  P(J is not good) ≤ 8n Σ_{i=1}^j2^i(2^{−j−κ}+2U2^{−γj−(1−γ)i}) ≤ 8n(2·2^{−κ}+2U/(1−2^{−γ})) =: δ_κ → 0 (κ → ∞).  (2.3)

## 3. Poisson averages and embedding lemmas

**3.1. Coordinates.** For c = (c_α)_{|α|≤n} ∈ ℂ^D, c_α ∈ ℂʳ, D = r·binom(2n,n), let p_c(y) = Σ_αy^αc_α = V(y)c, and σ̂(E) = ∫_EV*dσV for bounded Borel sets E, a positive semidefinite D×D matrix. Let ιe be the coefficient vector of the constant polynomial e ∈ ℂʳ. Since V(y)ι = 1,
  σ̂(E)[c] = ‖1_Ep_c‖_σ², ∫_Edσp_c = ι*σ̂(E)c, ι*σ̂(E)ι = σ(E).  (3.1)
Let 𝔛 = ran σ̂(Q₀). As σ̂(E) ≤ σ̂(Q₀) for E ⊆ Q₀, these matrices are operators on 𝔛, and all coefficient vectors are taken in 𝔛 (every p_c coincides σ-a.e. on Q₀ with one p_{c′}, c′ ∈ 𝔛). For P ∈ 𝒟 put
  m̂_P = Σ_{A∈𝒟,A⊇P}(ℓ(P)/ℓ(A))^{2n}σ̂(A), and m̂_P := 0 for P = Q̂₀.
Then m̂_P is invertible on 𝔛, m̂_P = σ̂(P)+4^{−n}m̂_{P̂}, and we put Y_P = 1−m̂_P^{−1}σ̂(P) = 4^{−n}m̂_P^{−1}m̂_{P̂}. Moreover
  tr(w(P)ι*m̂_Pι) = ℓ(P)^{2n}tr(w(P)Σ_{A⊇P}ℓ(A)^{−2n}σ(A)) ≤ C𝒜²ℓ(P)^{2n},  (3.2)
because Σ_{A⊇P, A∋y}ℓ(A)^{−2n} ≤ 2ℓ(A(y))^{−2n} for the smallest such cube A(y), and ℓ(P)+|y−c_P| ≤ Cℓ(A(y)).

**3.2. Averages.** Fix P₀ ∈ 𝒟 and φ ∈ L²(σ) with φ = 0 off P₀. P, S, Q, A are now cubes of 𝒟 in P₀, unless we say A ⊇ P₀. Let φ_P ∈ 𝔛 with Π_Pφ = 1_Pp_{φ_P} (one choice is fixed). For c ∈ 𝔛
  ‖1_P(φ−p_c)‖_σ² = ‖1_P(φ−p_{φ_P})‖_σ²+σ̂(P)[φ_P−c].  (3.3)
Let J_P(c) = Σ_{P⊆A⊆P₀}(ℓ(P)/ℓ(A))^{2n}‖1_A(φ−p_c)‖_σ²+(ℓ(P)/ℓ(P̂₀))^{2n}m̂_{P̂₀}[c] (no last term if P₀ = Q₀). Its leading part is m̂_P[c]; its minimizer is g_P = m̂_P^{−1}Σ_{P⊆A⊆P₀}(ℓ(P)/ℓ(A))^{2n}σ̂(A)φ_A. Put g_{P̂₀} = 0, δ_P = g_P−g_{P̂}, y_P = φ_P−g_P. From m̂_Pg_P = σ̂(P)φ_P+4^{−n}m̂_{P̂}g_{P̂} we get
  m̂_Pδ_P = σ̂(P)(φ_P−g_{P̂}), y_P = Y_P(φ_P−g_{P̂}).  (3.4)

**Lemma 1.** Σ_{P⊆P₀}m̂_P[δ_P] ≤ ‖φ‖_σ².

*Proof.* Let V(P) = min J_P, so J_P(c) = V(P)+m̂_P[c−g_P]. For a child C of P, J_C(c) = ‖1_C(φ−p_c)‖²+4^{−n}J_P(c). Take c = g_P and sum over the 2ⁿ children: ΣV(C)+Σm̂_C[δ_C] = ‖1_P(φ−p_{g_P})‖²+2^{−n}V(P). Also V(P) = ‖1_P(φ−p_{g_P})‖²+Z(P) with Z(P) = 4^{−n}J_{P̂}(g_P) for P ≠ P₀ and Z(P₀) = 4^{−n}m̂_{P̂₀}[g_{P₀}] ≥ 0. Let 𝒱_j, 𝒵_j, 𝒮_j be the sums of V(P), Z(P), m̂_P[δ_P] over ch_j(P₀). Then 𝒮_{j+1} = 𝒱_j−𝒱_{j+1}+(2^{−n}𝒱_j−𝒵_j), and 𝒵_{j+1} ≥ 2^n4^{−n}𝒱_j = 2^{−n}𝒱_j. So 𝒮_{j+1} ≤ (𝒱_j−𝒱_{j+1})+(𝒵_{j+1}−𝒵_j), and Σ_{j=1}^M𝒮_j ≤ 𝒱₀−𝒱_M+𝒵_M−𝒵₀ ≤ 𝒱₀, since 𝒵_M ≤ 𝒱_M. Finally 𝒮₀ = m̂_{P₀}[g_{P₀}] = J_{P₀}(0)−V(P₀) = ‖φ‖²−𝒱₀. ∎

**3.3.** *Let 𝔜 be a space, dim 𝔜 ≤ D, 0 ≤ X₁ ≤ X₀ operators on 𝔜, X₀ invertible, u ∈ 𝔜, c(s) = (X₀+sX₁)^{−1}u, and R: 𝔜 → 𝓗 linear into a Hilbert space. Then*
  ‖Rc(0)‖² ≤ C∫₀¹s‖Rc(s)‖²ds.  (3.5)
With D₀ = X₀^{−1/2}X₁X₀^{−1/2}, 0 ≤ D₀ ≤ 1, Cramer's rule shows that G(s) = det(1+sD₀)Rc(s) is a polynomial of degree ≤ D−1; 1 ≤ det(1+sD₀) ≤ 2^D; and ‖G(0)‖² ≤ C∫₀¹s‖G(s)‖²ds for polynomials of bounded degree. (Device of Culiuc and Treil.)

**Lemma 2.** *Let M ≥ 0, 𝒫_M = ⋃_{j≤M}ch_j(P₀), Λ_P (P ∈ 𝒫_M) positive semidefinite on 𝔛, B > 0, and for all S ∈ 𝒫_M*
  L_S := Σ_{P∈𝒫_M,P⊆S}Λ_P ≤ BΣ_{A∈𝒟,A⊇S}(ℓ(S)/ℓ(A))^{2n+1}σ̂(A).
*Then Σ_{𝒫_M}Λ_P[g_P] ≤ CB‖φ‖_σ².*

*Proof.* Let B = ½. For 𝓛_P = Σ_{P⊆A⊆P₀}(ℓ(P)/ℓ(A))^{2n}L_A we have, since (ℓ(P)/ℓ(A))^{2n}(ℓ(A)/ℓ(A′))^{2n+1} = (ℓ(P)/ℓ(A′))^{2n}ℓ(A)/ℓ(A′) and Σ_{A⊆A′}ℓ(A)/ℓ(A′) ≤ 2 on a chain, 𝓛_P ≤ m̂_P. Let 0 < s ≤ 1, L_C := 0 for C ∈ ch_{M+1}(P₀), and for P ∈ 𝒫_{M+1}
  J_P^s(c) = Σ_{P⊆A⊆P₀}(ℓ(P)/ℓ(A))^{2n}(‖1_A(φ−p_c)‖²+sL_A[c])+(ℓ(P)/ℓ(P̂₀))^{2n}m̂_{P̂₀}[c],
with minimum V(P), attained at c_P(s) = (m̂_P+s𝓛_P)^{−1}m̂_Pg_P. For P ∈ 𝒫_M and its children C, J_C^s(c) = ‖1_C(φ−p_c)‖²+sL_C[c]+4^{−n}J_P^s(c) and ΣL_C = L_P−Λ_P. With c = c_P(s),
  Σ_CV(C) ≤ (1+2^{−n})V(P)−Z(P)−sΛ_P[c_P(s)], Z(P) = 4^{−n}J_{P̂}^s(c_P(s)) (P ≠ P₀), Z(P₀) = 4^{−n}m̂_{P̂₀}[c_{P₀}(s)] ≥ 0.
As in Lemma 1 (𝒵_{j+1} ≥ 2^{−n}𝒱_j for j ≤ M), adding over the generations 0,…,M gives sΣ_{𝒫_M}Λ_P[c_P(s)] ≤ 𝒱₀−𝒱_{M+1}+𝒵_{M+1}−𝒵₀ ≤ 𝒱₀ ≤ J_{P₀}^s(0) = ‖φ‖². Now apply (3.5) with X₀ = m̂_P, X₁ = 𝓛_P, u = m̂_Pg_P, R = Λ_P^{1/2}; c_P(0) = g_P. ∎

**Lemma 3.** *Let P₀ = Q₀, φ ∈ L²(σ), φ = 0 off Q₀, M ≥ 0, 𝒫_M = ⋃_{j≤M}𝒟_j, Λ_P (P ∈ 𝒫_M) positive semidefinite on 𝔛 with Λ_P[c] = 0 for c ∈ ker σ̂(P). For P ∈ 𝒫_M, z ∈ 𝔛 let*
  𝕃_P[z] = Σ_{Q∈𝒫_M,Q⊆P}Λ_Q[Y_QY_{Q̂}⋯Y_Pz] (product over the cubes of 𝒟 between Q and P).
*If 𝕃_P ≤ Bσ̂(P) for all P ∈ 𝒫_M, then Σ_{𝒫_M}Λ_P[y_P] ≤ CB‖φ‖_σ².*

*Proof.* Let B = 1 and 𝕃_C = 0 for C ∈ 𝒟_{M+1}. By definition 𝕃_P[z] = Λ_P[Y_Pz]+Σ_{C∈ch_1(P)}𝕃_C[Y_Pz] for P ∈ 𝒫_M. For P ∈ 𝒫_{M+1} put u_P = φ_P−g_{P̂} and φ^P = 1_P(φ−p_{g_{P̂}}). Then Π_Pφ^P = 1_Pp_{u_P}, and by (3.4) δ_P = (1−Y_P)u_P, y_P = Y_Pu_P, and φ^C = 1_C(φ^P−p_{δ_P}) for a child C of P. For 0 < s ≤ 1 let
  𝒬_P = min_{z∈𝔛}{‖1_P(φ^P−p_z)‖_σ²+s𝕃_P[z]}, P ∈ 𝒫_{M+1},
and let z_P = z_P(s) be a minimizer for P ∈ 𝒫_M. Use Y_Pz_P as a test vector for 𝒬_C. As φ^C−p_{Y_Pz_P} = φ^P−p_{δ_P+Y_Pz_P} on C,
  Σ_C𝒬_C ≤ ‖1_P(φ^P−p_{δ_P+Y_Pz_P})‖²+sΣ_C𝕃_C[Y_Pz_P].
Here u_P−(δ_P+Y_Pz_P) = Y_P(u_P−z_P), so by (3.3) for φ^P the first term is ‖1_P(φ^P−p_{u_P})‖²+σ̂(P)[Y_P(u_P−z_P)]. Now
  σ̂(P)[Y_Px] ≤ σ̂(P)[x], x ∈ 𝔛:  (3.6)
with K = m̂_P^{−1/2}σ̂(P)m̂_P^{−1/2} ∈ [0,1] and v = m̂_P^{1/2}x, the left side is ⟨K(1−K)²v,v⟩ ≤ ⟨Kv,v⟩ = σ̂(P)[x]. So the first term is at most ‖1_P(φ^P−p_{z_P})‖², and
  Σ_C𝒬_C ≤ ‖1_P(φ^P−p_{z_P})‖²+s𝕃_P[z_P]−sΛ_P[Y_Pz_P] = 𝒬_P−sΛ_P[Y_Pz_P].
Summation over 𝒫_M gives sΣ_{𝒫_M}Λ_P[Y_Pz_P(s)] ≤ 𝒬_{Q₀} ≤ ‖φ‖_σ². Fix P ∈ 𝒫_M and let 𝔜 = ran σ̂(P), 𝔜^⊥ = ker σ̂(P) in 𝔛. Since Λ_P[Y_Pz] ≤ 𝕃_P[z] ≤ σ̂(P)[z], the forms z ↦ Λ_P[Y_Pz] and 𝕃_P depend only on the component of z in 𝔜. That of z_P(s) is (σ̂(P)+s𝕃_P)^{−1}σ̂(P)u_P (inverse on 𝔜), for s = 0 it is that of u_P. By (3.5) with X₀ = σ̂(P)|_𝔜, X₁ = 𝕃_P|_𝔜, R = Λ_P^{1/2}Y_P|_𝔜, Λ_P[y_P] = Λ_P[Y_Pu_P] ≤ C∫₀¹sΛ_P[Y_Pz_P(s)]ds. Sum over P. ∎

*Remark.* For φ = 1_{P₀}p_z in 3.2 (any P₀) take φ_P = z for all P ⊆ P₀. By (3.4), y_{P₀} = Y_{P₀}z and y_P = Y_Py_{P̂} for P ⊊ P₀. So
  𝕃_{P₀}[z] = Σ_{Q∈𝒫_M,Q⊆P₀}Λ_Q[y_Q] for φ = 1_{P₀}p_z, the y_Q being formed with P₀.  (3.7)

**Lemma 4.** *Let P₀, φ, y_P be as in 3.2, i ≥ 1, and for P ⊆ P₀, C ∈ ch_i(P) let θ_{P,C} be Borel functions on P with |θ_{P,C}| ≤ 1. Then*
  Σ_{P⊆P₀}ℓ(P)^{−2n}‖1_P Σ_{C∈ch_i(P)}θ_{P,C}∫_Cdσp_{y_P}‖_w² ≤ C𝒜²(i+1)²‖φ‖_σ².

*Proof.* (a) Let N_C (C ∈ ch_i(P)) be positive semidefinite on 𝔛 with ΣN_C ≤ 3m̂_P, x_C ∈ 𝔛, z(x) = Σ_Cθ_{P,C}(x)N_Cx_C. Then |⟨z(x),e⟩| ≤ ΣN_C[x_C]^{1/2}N_C[e]^{1/2} ≤ (ΣN_C[x_C])^{1/2}(ΣN_C)[e]^{1/2}, so |W^{1/2}ι*z(x)|² ≤ tr(W(x)ι*(ΣN_C)ι)ΣN_C[x_C]. Integrate over P with respect to |w| and use (3.2):
  ℓ(P)^{−2n}‖1_Pι*z‖_w² ≤ 3ℓ(P)^{−2n}tr(w(P)ι*m̂_Pι)ΣN_C[x_C] ≤ C𝒜²Σ_{C∈ch_i(P)}N_C[x_C].  (3.8)
(b) By (3.1), Σθ_{P,C}∫_Cdσp_{y_P} = ι*Σθ_{P,C}σ̂(C)y_P. Let P = C₀ ⊃ C₁ ⊃ … ⊃ C_i = C be the cubes of 𝒟 between P and C. Then y_P = (φ_C−g_{C_{i−1}})−(φ_C−φ_P)+Σ_{t=1}^{i−1}δ_{C_t}, and by (3.4)
  σ̂(C)y_P = m̂_Cδ_C−σ̂(C)(φ_C−φ_P)+Σ_{t=1}^{i−1}σ̂(C)δ_{C_t}.
Apply (3.8) to each of the i+1 terms. *First:* N_C = m̂_C = Σ_{t=1}^i4^{−n(i−t)}σ̂(C_t)+4^{−ni}m̂_P; a cube of ch_t(P) contains 2^{n(i−t)} cubes C, so Σm̂_C ≤ Σ_t2^{−n(i−t)}σ̂(P)+2^{−ni}m̂_P ≤ 3m̂_P; by Lemma 1 the sum over P of Σm̂_C[δ_C] is ≤ ‖φ‖². *Second:* N_C = σ̂(C), and Σ_PΣ_Cσ̂(C)[φ_C−φ_P] = Σ_j‖(Π_{j+i}−Π_j)φ‖² ≤ i‖φ‖² (sum over the generations j of the cubes P ⊆ P₀). *The others:* N_C = σ̂(C), Σ_Cσ̂(C)[δ_{C_t}] = Σ_{A∈ch_t(P)}σ̂(A)[δ_A] ≤ Σ_Am̂_A[δ_A]; by Lemma 1 the sum over P is ≤ ‖φ‖². The triangle inequality gives the root of the left side ≤ C𝒜(1+√i+i)‖φ‖. ∎

## 4. Coefficient operators

**4.1.** For Q ∈ 𝒟_j let B[Q] = Σ{Δ′_J : J ∈ 𝒟′_{j+κ} good, J∩K₀ ≠ ∅, Q(J) = Q}. The B[Q] are mutually orthogonal projections in L²(w), and B[Q]v = B[Q](1_Qv). For cubes Q ⊆ S and Q ⊊ P of 𝒟 and c ∈ 𝔛 put
  b_{S,Q}c = B[Q]T(1_Sp_c), a_{Q,Q} = b_{Q,Q}, a_{P,Q}c = B[Q]T(1_{P∖P[Q]}p_c), where P[Q] is the child of P that contains Q.
Then b_{S,Q} = Σ_{Q⊆P⊆S}a_{P,Q}, and
  Σ_{Q⊆S}‖b_{S,Q}c‖² ≤ ‖T(1_Sp_c)‖_w² ≤ 𝓑²σ̂(S)[c].  (4.1)

**4.2. Separation.** Let Q ∈ 𝒟_j, P ∈ 𝒟_{j−m}, m ≥ 1, Q ⊂ P, Q(J) = Q, E = P∖P[Q]. As P[Q] = P_{j−m+1}(J) and J is good, |y−c_J| ≥ R := U2^{−γj−(1−γ)(j−m+1)}L for y ∈ E. So
  R/ℓ(P) = U2^{−γm−(1−γ)}, ℓ(J)/R = 2^{−κ/2}2^{−(1−γ)(m−1)}.  (4.2)
From now on 2^{κ/2} ≥ 4√n; so R ≥ 4√nℓ(J). For β ∈ {n+1, n+½} we get R^{−n}(ℓ(J)/R)^β ≤ Cℓ(P)^{−n}2^{(n−β)κ/2}2^{−m(β(1−γ)−nγ)}. For β = n+1 the exponent is n+1−(2n+1)γ = n+½; for β = n+½ it is n+½−(2n+½)γ ≥ n. Hence
  R^{−n}(ℓ(J)/R)^{n+1} ≤ Cℓ(P)^{−n}2^{−(n+1/2)m}, R^{−n}(ℓ(J)/R)^{n+1/2} ≤ Cℓ(P)^{−n}2^{−nm}.  (4.3)

**Lemma 5.** *Let S ⊆ P₀ be cubes of 𝒟 and e_{S,Q} = Σ_{S⊊P⊆P₀}a_{P,Q} for Q ⊆ S. For all m ≥ 0, c ∈ 𝔛*
  Σ_{Q∈ch_m(S)}‖e_{S,Q}c‖² ≤ C𝒜²2^{−(2n+1)m}Σ_{A∈𝒟,A⊋S}(ℓ(S)/ℓ(A))^{2n+1}σ̂(A)[c].

*Proof.* Let Q ∈ ch_m(S), P ⊋ S, J, E, R as in 4.2 for the pair (P,Q). By (2.2), (1.3), (1.2) and (4.3)
  ‖Δ′_JT(1_Ep_c)‖_w ≤ CR^{−n}(ℓ(J)/R)^{n+1}tr(w(J)σ(P))^{1/2}σ̂(P)[c]^{1/2} ≤ Cℓ(P)^{−n}(ℓ(Q)/ℓ(P))^{n+1/2}tr(w(J)σ(P))^{1/2}σ̂(P)[c]^{1/2}.
Square and sum over the J with Q(J) = Q, which are disjoint subsets of Q: ‖a_{P,Q}c‖ ≤ Cℓ(P)^{−n}(ℓ(Q)/ℓ(P))^{n+1/2}tr(w(Q)σ(P))^{1/2}σ̂(P)[c]^{1/2}. By the Cauchy-Schwarz inequality
  ‖e_{S,Q}c‖² ≤ C(Σ_{P⊋S}ℓ(P)^{−2n}tr(w(Q)σ(P)))(Σ_{P⊋S}(ℓ(Q)/ℓ(P))^{2n+1}σ̂(P)[c]).
Sum over Q ∈ ch_m(S), use Σw(Q) = w(S) and (3.2) for S. ∎

**Lemma 6.** *Let P₀, φ, y_P be as in 3.2. For every m ≥ 1*
  Σ_{P⊆P₀}Σ_{Q∈ch_m(P)}‖a_{P,Q}y_P‖² ≤ C𝒜²(κ+m)²2^{−2m}‖φ‖_σ².

*Proof.* Let P ∈ 𝒟_k, Q ∈ ch_m(P), Q(J) = Q, and let E = E_J, R be as in 4.2. By (2.2) it is enough to estimate 1_J∫_Eρ_J(·,y)dσ(y)p_{y_P}(y). Let i₀ be the smallest integer ≥ 1 with √n2^{−i₀}ℓ(P) ≤ R/8. By (4.2) i₀ depends only on n, κ, m, and i₀ ≤ C(κ+m). For i ≥ 1 the set E is a union of cubes C ∈ ch_i(P); their centres lie in E, so |c_C−c_J| ≥ R. For x ∈ J, y ∈ E let
  A_iρ_J(x,y) = Σ_{C∈ch_i(P),C⊂E}ρ_J(x,c_C)1_C(y).
By (1.4), A_iρ_J → ρ_J uniformly on J×E. For i > i₀ the centre of C and that of its parent have distance ≤ √n2^{−i}ℓ(P) ≤ 2^{−(i−i₀)}R/8, so by (1.4) and (4.3) |A_iρ_J−A_{i−1}ρ_J| ≤ Cℓ(P)^{−n}2^{−nm}2^{−η(i−i₀)}; by (1.3) and (4.3) |A_{i₀}ρ_J| ≤ Cℓ(P)^{−n}2^{−nm}. Therefore for x ∈ J
  ∫_Eρ_J(x,y)dσ(y)p_{y_P}(y) = Cℓ(P)^{−n}2^{−nm}Σ_{i≥i₀}2^{−η(i−i₀)}Σ_{C∈ch_i(P)}θ^{(i)}_{P,C}(x)∫_Cdσp_{y_P}, |θ^{(i)}_{P,C}(x)| ≤ 1.
For fixed P and m the cubes J with Q(J) ∈ ch_m(P) are disjoint subsets of P; so θ^{(i)}_{P,C} is a well-defined Borel function on P (put θ = 0 off these J). By Lemma 4 and the triangle inequality in ℓ²(L²(w)),
  (Σ_PΣ_{Q∈ch_m(P)}‖a_{P,Q}y_P‖²)^{1/2} ≤ C2^{−nm}Σ_{i≥i₀}2^{−η(i−i₀)}C𝒜(i+1)‖φ‖ ≤ C𝒜2^{−nm}(i₀+1)‖φ‖. ∎

## 5. The main sum

**Proposition 7.** *For f ∈ L²(σ), f = 0 off Q₀, M ≥ 0, and f_P as in 3.2 (P₀ = Q₀, φ = f),*
  Σ_{Q∈𝒟_0∪…∪𝒟_M}‖Σ_{P∈𝒟,P⊇Q}a_{P,Q}f_P‖_w² ≤ C(κ+1)²(𝒜²+𝓑²)‖f‖_σ².

*Proof.* Let H = (κ+1)²(𝒜²+𝓑²). Q always runs through cubes of generation ≤ M. a_{P,Q} and b_{S,Q} vanish on c if p_c = 0 σ-a.e. on P, respectively on S.
*Step 1.* Let P₀ ∈ 𝒟 and φ = 1_{P₀}φ be as in 3.2. We claim
  Σ_{Q⊆P₀}‖Σ_{Q⊆P⊆P₀}a_{P,Q}φ_P−a_{Q,Q}y_Q‖² ≤ CH‖φ‖_σ².  (5.1)
As φ_P = g_P+y_P, the vector is Σ_{Q⊆P⊆P₀}a_{P,Q}g_P+Σ_{Q⊊P⊆P₀}a_{P,Q}y_P. By Lemma 6 and the triangle inequality the second sum contributes at most C𝒜²(Σ_{m≥1}(κ+m)2^{−m})²‖φ‖² ≤ CH‖φ‖². With g_P = g_Q−Σ_{Q⊆S⊊P}δ_S the first sum is
  Σ_{Q⊆P⊆P₀}a_{P,Q}g_P = b_{P₀,Q}g_Q−Σ_{Q⊆S⊊P₀}e_{S,Q}δ_S.  (5.2)
By Lemma 5, Σ_{A⊋S}(ℓ(S)/ℓ(A))^{2n+1}σ̂(A) ≤ m̂_S and Lemma 1,
  (Σ_Q‖Σ_Se_{S,Q}δ_S‖²)^{1/2} ≤ Σ_{m≥0}(Σ_SΣ_{Q∈ch_m(S)}‖e_{S,Q}δ_S‖²)^{1/2} ≤ C𝒜Σ_m2^{−(n+1/2)m}(Σ_Sm̂_S[δ_S])^{1/2} ≤ C𝒜‖φ‖.
For b_{P₀,Q}g_Q use Lemma 2 with Λ_Q[c] = ‖b_{P₀,Q}c‖². For Q ⊆ S ⊆ P₀, b_{P₀,Q} = b_{S,Q}+e_{S,Q}; so by (4.1) and Lemma 5
  Σ_{Q⊆S}‖b_{P₀,Q}c‖² ≤ 2𝓑²σ̂(S)[c]+C𝒜²Σ_{A⊋S}(ℓ(S)/ℓ(A))^{2n+1}σ̂(A)[c] ≤ CHΣ_{A⊇S}(ℓ(S)/ℓ(A))^{2n+1}σ̂(A)[c].
Hence Σ_Q‖b_{P₀,Q}g_Q‖² ≤ CH‖φ‖², and (5.1) follows.
*Step 2.* Let P₀ = Q₀, φ = f, Λ_Q[c] = ‖a_{Q,Q}c‖². We verify the hypothesis of Lemma 3. Let S have generation ≤ M and z ∈ 𝔛. Apply (5.1) with P₀ = S, φ = 1_Sp_z, φ_P = z for all P ⊆ S. Then Σ_{Q⊆P⊆S}a_{P,Q}φ_P = b_{S,Q}z, and by (3.7) 𝕃_S[z] = Σ_{Q⊆S}‖a_{Q,Q}y_Q‖² for the y_Q that belong to this φ. By (4.1) and (5.1), 𝕃_S[z] ≤ 2Σ_{Q⊆S}‖b_{S,Q}z‖²+2CH‖1_Sp_z‖_σ² ≤ CHσ̂(S)[z]. So Lemma 3 gives Σ_Q‖a_{Q,Q}y_Q‖² ≤ CH‖f‖_σ² for the y_Q that belong to f. Add (5.1) for P₀ = Q₀, φ = f. ∎

**Proposition 8.** *For f ∈ L²(σ), f = 0 off Q₀, and M ≥ 0*
  Σ_{j=0}^MΣ_{J∈𝒟′_{j+κ} good, J∩K₀≠∅}‖Δ′_JTΠ_jf‖_w² ≤ C(κ+1)²(𝒜²+𝓑²)‖f‖_σ².

*Proof.* Let d₀ = Π₀f, d_k = (Π_k−Π_{k−1})f for k ≥ 1; Π_jf = Σ_{k≤j}d_k and Σ‖d_k‖² ≤ ‖f‖². For J as in the sum
  Δ′_JTΠ_jf = Σ_{k=0}^jΔ′_JT(1_{P_k(J)}d_k)+Σ_{k=1}^jΔ′_JT(1_{Q₀∖P_k(J)}d_k).
*First sum.* On P = P_k(J), d_k = p_{f_P}−p_{f_{P̂}} σ-a.e. (f_{P̂} := 0 for P = Q₀). Adding over all J with Q(J) = Q we get Σ_{P⊇Q}b_{P,Q}(f_P−f_{P̂}) = Σ_{P⊇Q}a_{P,Q}f_P, because b_{P,Q} = Σ_{Q⊆P′⊆P}a_{P′,Q}. Use Proposition 7.
*Second sum.* Let V_{j,k} = Σ_JΔ′_JT(1_{Q₀∖P_k(J)}d_k), 1 ≤ k ≤ j. We show
  ‖V_{j,k}‖_w ≤ C𝒜2^{−(j−k)}‖d_k‖_σ.  (5.3)
For fixed j−k the V_{j,k} are mutually orthogonal, so (5.3) bounds the ℓ²-norm of the second sums by Σ_{i≥0}C𝒜2^{−i}(Σ_k‖d_k‖²)^{1/2} ≤ C𝒜‖f‖. Let E = Q₀∖P_k(J). As J is good, |y−c_J| ≥ R := U2^{−γj−(1−γ)k}L on E, and ℓ(J)/R = 2^{−κ/2}2^{−(1−γ)(j−k)}. With B_{J,q} = B(c_J,2^{q+1}R), (2.2), (1.3) and (1.2) on the sets {y ∈ E : 2^qR ≤ |y−c_J| < 2^{q+1}R} give
  ‖Δ′_JT(1_Ed_k)‖_w ≤ CΣ_{q≥0}ℓ(J)^{n+1}(2^qR)^{−2n−1}tr(w(J)σ(B_{J,q}))^{1/2}‖1_{B_{J,q}}d_k‖_σ.
Fix q and divide ℝⁿ into half-open cubes G of side 2^qR; let G* be the concentric cube of side 8·2^qR. If c_J ∈ G, then J∪B_{J,q} ⊂ G*. By (1.1), Σ_{J:c_J∈G}tr(w(J)σ(G*)) ≤ tr(w(G*)σ(G*)) ≤ C𝒜²(2^qR)^{2n}, and every point lies in at most C of the cubes G*. So Σ_Jtr(w(J)σ(B_{J,q}))‖1_{B_{J,q}}d_k‖² ≤ C𝒜²(2^qR)^{2n}‖d_k‖², and ‖V_{j,k}‖ ≤ C𝒜Σ_qℓ(J)^{n+1}(2^qR)^{−n−1}‖d_k‖ ≤ C𝒜(ℓ(J)/R)^{n+1}‖d_k‖. As (n+1)(1−γ) ≥ 1, (5.3) follows. ∎

**5.1. The adjoint.** T* has the kernel k̄(x,y); the class 𝒦(C₀) and 𝒜 are symmetric in the two variables and measures. So Sections 2-5 hold with (σ,𝒟,Π,T,𝓑) and (w,𝒟′,Π′,T*,𝓑*) interchanged.

## 6. Proof of Theorem 1

Let N = ‖T‖ < ∞, f, g as in 2.1, ω, ω′ independent and uniformly distributed in [0,L/8)ⁿ, E the expectation, M > κ an integer. Put f^{good} = Σ{Δ_If : I ∈ 𝒟, ℓ(I) > 2^{−M}L, I good}, f^{bad} = Σ{Δ_If : ℓ(I) > 2^{−M}L, I not good}, so Π_Mf = Π₀f+f^{good}+f^{bad}; the same for g with Δ′_J. If I∩K₀ = ∅, then Δ_If = 0; so only cubes that meet K₀ occur.

*Bad cubes.* For fixed ω, whether I ∈ 𝒟^ω is good depends only on ω′. By (2.3) and orthogonality E‖f^{bad}‖² ≤ δ_κ, E‖g^{bad}‖² ≤ δ_κ. Hence
  E|⟨TΠ_Mf,Π′_Mg⟩_w−⟨T(Π₀f+f^{good}),Π′₀g+g^{good}⟩_w| ≤ 2δ_κ^{1/2}N.  (6.1)
*Top cubes.* Π₀f = 1_{Q₀}p with p ∈ 𝒫, so ‖TΠ₀f‖_w ≤ 𝓑, and ‖T*Π′₀g‖_σ ≤ 𝓑*. So
  |⟨T(Π₀f+f^{good}),Π′₀g+g^{good}⟩−⟨Tf^{good},g^{good}⟩| ≤ 𝓑+𝓑*.  (6.2)
*Good cubes.* ⟨Tf^{good},g^{good}⟩ = Σ⟨TΔ_If,Δ′_Jg⟩ over good I ∈ 𝒟_i, J ∈ 𝒟′_{i′}, i, i′ < M.

(I) *|i−i′| ≤ κ.* Let s = max(ℓ(I),ℓ(J)), D = |c_I−c_J|. If D ≤ 8√n s, use that Δ_If is of the form 1_Cp, p ∈ 𝒫, on each child C of I: |⟨TΔ_If,Δ′_Jg⟩| ≤ Σ_C𝓑‖1_CΔ_If‖‖Δ′_Jg‖ ≤ 2^{n/2}𝓑‖Δ_If‖‖Δ′_Jg‖. For fixed i, i′ each I has at most C_κ such partners J and conversely, so by the Cauchy-Schwarz inequality (first for fixed i, i′, then over i for fixed i−i′) these pairs contribute at most C_κ𝓑. If D > 8√n s, then |y−c_J| ≥ D/2 ≥ 4√nℓ(J) for y ∈ I, and I, J lie in a cube of side ≤ 2D. By (2.2), (1.3), (1.2), (1.1)
  ‖Δ′_JTΔ_If‖_w ≤ Cℓ(J)^{n+1}D^{−2n−1}tr(w(J)σ(I))^{1/2}‖Δ_If‖ ≤ C𝒜(s/D)^{n+1}‖Δ_If‖.
For fixed i, i′ and q ≥ 0 each I has at most C_κ2^{nq} partners J with 2^qs < D ≤ 2^{q+1}s, and conversely; so these pairs contribute at most C_κ𝒜2^{−(n+1)q}2^{nq}‖Σ_{I∈𝒟_i}Δ_If‖‖Σ_{J∈𝒟′_{i′}}Δ′_Jg‖. Sum over q, over i for fixed i−i′, and over the 2κ+1 values of i−i′: at most C_κ𝒜.

(II) *i′ > i+κ.* Let i′ = j+κ, so 0 ≤ i < j, and let J ∈ 𝒟′_{j+κ} be good with J∩K₀ ≠ ∅. Since Π₀f^{good} = 0, Σ_{i<j}Σ_{I∈𝒟_i}Δ_If^{good} = Π_jf^{good}, where Δ_If^{good} = Δ_If for good I and 0 otherwise. So the sum of these pairs is Σ_jΣ_J⟨Δ′_JTΠ_jf^{good},g^{good}⟩, and by the Cauchy-Schwarz inequality, the orthogonality of the Δ′_J and Proposition 8 for f^{good} it is at most C(κ+1)(𝒜+𝓑).

(III) *i > i′+κ.* By 5.1 in the same way: at most C(κ+1)(𝒜+𝓑*).

*End.* Together, E|⟨TΠ_Mf,Π′_Mg⟩| ≤ C_κ(𝒜+𝓑+𝓑*)+2δ_κ^{1/2}N. As M → ∞, TΠ_Mf → Tf and Π′_Mg → g uniformly in (ω,ω′) by 2.2. So |⟨Tf,g⟩_w| ≤ C_κ(𝒜+𝓑+𝓑*)+2δ_κ^{1/2}N, and by 2.1 N has the same bound. Choose κ, depending only on n, with 2^{κ/2} ≥ 4√n and 2δ_κ^{1/2} ≤ ½. Since N < ∞, N ≤ 2C_κ(𝒜+𝓑+𝓑*). ∎

*Order of the constants:* γ = 1/(4n+2), η = 1/(2(n+1)²), κ = κ(n); then C(n,r,C₀). Nothing depends on L, M, b, sup|k|, the measures or the grids.

## 7. Proof of Corollary 2

Let r = 1 and σ({t})w({t}) = 0 for all t. Let 𝒜_h be defined as 𝒜, but with integrals over ℝⁿ∖Q. *Then 𝒜 ≤ C𝒜_h.* Divide a half-open cube Q into its dyadic subcubes. If x ≠ y in Q, let P be the smallest of them that contains both; then x ∈ P₁, y ∈ P₂ with different children P₁, P₂ of P. The half-open cube P₁ is the union of an increasing sequence of closed cubes F of side ≥ ½ℓ(P₁), and P₂ ⊂ ℝⁿ∖F, so w(F)σ(P₂) ≤ C𝒜_h²ℓ(P)^{2n}, hence w(P₁)σ(P₂) ≤ C𝒜_h²ℓ(P)^{2n}. There are 2^{jn} cubes P of side 2^{−j}ℓ(Q), so
  (w×σ){(x,y) ∈ Q×Q : x ≠ y} ≤ C𝒜_h²ℓ(Q)^{2n}Σ_j2^{jn}2^{−2jn} ≤ C𝒜_h²ℓ(Q)^{2n}.
The diagonal has measure Σ_tσ({t})w({t}) = 0. So w(Q)σ(Q) ≤ C𝒜_h²ℓ(Q)^{2n}, and 𝒜² ≤ C𝒜_h². ∎

*(H).* For k ∈ 𝒦(C₀) (components of a vector kernel) the kernel k_{a,b} of the sheet is bounded, vanishes for |x−y| ≥ b, and belongs to 𝒦(C) with C = C(n,C₀,χ), uniformly in a, b. Theorem 1 gives ‖T_{a,b}‖ ≤ C(𝒜_h+𝓑_n), with the tests for the same a, b only. This is (H) for all pairs without common point masses.

*(a), (b), (c).* On the sheet these three statements are deduced from (H) and from Theorem (uncond), (i), (ii), and (for Stein elliptic k in (c)) Theorem (locA)(iii), which do not depend on (H); (H) is used only for the given pair σ, w. So they hold unconditionally for all pairs without common point masses. A doubling measure σ ≠ 0 has no point masses. Indeed let Q(x,s) be the closed cube with centre x and side s, and x_j = t+3·8^{−j}e₁. Since t ∈ Q(x_j,8·8^{−j}), doubling gives σ(Q(x_j,8^{−j})) ≥ C_d^{−3}σ({t}); for j = 1, 2, … these cubes are disjoint subsets of a bounded set, which has finite measure, so σ({t}) = 0. So (c) holds for all doubling pairs.

## 8. Claim ledger, sources, points to attack

| Claim | Status | Where |
|---|---|---|
| Theorem 1 (matrix measures, all k ∈ 𝒦(C₀) bounded with bounded range) | proved | Sections 1-6 |
| (H) for pairs without common point masses | proved | Section 7 |
| (a), (b), (c) of the sheet for such pairs; (c) for all doubling pairs | proved, given the unconditional theorems of the sheet | Section 7 |
| (H) with common point masses; p ≠ 2; tests on indicators for n ≥ 2 | NOT claimed | – |

*Used without proof:* the spectral calculus of matrices, Taylor's formula, equivalence of norms on finite-dimensional spaces, Cramer's rule; in Section 7 the audited unconditional theorems of the sheet N017. No unrefereed result is used.
*Sources of ideas.* (H) as a statement, tests on polynomials and cancellation against them: Li, Shen, Volberg and Wick (arXiv:2612.32079, unrefereed), after Rahm, Sawyer and Wick. Random grids and good cubes: Nazarov, Treil and Volberg. The device 3.3: Culiuc and Treil. *New:* the Poisson averages g_P and Lemmas 1-4 in place of stopping cubes; matrix measures; the proof of (H) that does not depend on the preprint. No separate literature search was made for matrix measures in ℝⁿ.
*Points to attack.* (1) (1.4): only separate derivatives in x and y are assumed. (2) (3.2) uses 𝒜 without hole; this is where common point masses are excluded. (3) The exponent 2n+1 > 2n in Lemmas 2 and 5; it needs γ < 1/(2n+1) and tests up to degree n. (4) Lemma 1: the direction of the telescoping, 𝒵_{j+1} ≥ 2^{−n}𝒱_j. (5) Lemma 3: the test vector Y_Pz_P, (3.6), and s → 0 for singular σ̂(P). (6) Lemma 4: θ may depend on x. (7) Step 2 of Proposition 7: (5.1) with P₀ = S but the global m̂_P. (8) 2.1/2.3: every cube of 𝒟′ that meets K₀ and has generation ≥ κ lies in Q₀.

## 9. Proposed text for the sheet N017 (LaTeX)

```latex
\begin{theorem}[unconditional; $p=2$]\label{t:H}
Let $\sigma,w$ have no common point masses, that is, $\sigma(\{t\})\,w(\{t\})=0$ for all $t\in\R^n$; this holds for all weights. Then the estimate in \textup{(H)} is true for all $k\in\mathcal K(C_0)$ and $0<a<b<\infty$. Hence for these pairs \textup{(a)}, \textup{(b)} and \textup{(c)} of Theorem~\ref{t:cond} hold unconditionally; in \textup{(c)} this covers all doubling measures.
\end{theorem}
\noindent The statement (H) is due to Li, Shen, Volberg and Wick \cite{LSVW}; the proof given here (this project, December 2026) does not use their preprint. It replaces their stopping cubes by the averages $g_P$ that minimize $c\mapsto\sum_{A\supseteq P}(\ell(P)/\ell(A))^{2n}\int_A|f-p_c|^2\,d\sigma$, where $p_c$ is the polynomial with coefficients $c$, and it holds for matrix-valued measures as well. For pairs with common point masses Theorem~\ref{t:cond} remains conditional on (H).
```
