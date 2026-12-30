Curated by Paata Ivanisvili

# N054, blind file 2c (the balance at the atoms): blind reconstruction of (c), (d) and examination of [D]

Plan saved: 2026-12-30 12:50 PST. Only input: blind_inputs/n054_C2_2c.md (md5 ef0c57e4d8a37d793938e7b0359dce3e, checked). Nothing else on this subject was opened, except my own earlier report n054_B2_blind_reconstruction.md (not needed here).

## Verdict table (final)

| claim | verdict | level | where |
|---|---|---|---|
| (c) transformation rule a_j(L o Z) = L(a_j(Z)) | PROVED | 1 | sections 1, 2 |
| (c) necessity of (0.4), converse, number of points a | PROVED | 1 | section 3 |
| black box [D] | TRUE, PROVED (N^+, N^- round discs, any mass 0 < m < 1) | 1 | section 4 |
| (d) | PROVED | 1 | section 5 |

Plan.
(c): the measure nu^ = nu - nu(C) del_oo on S^2 has total mass 0 and is simply pushed forward by L; 1/(L(x)-L(w)) is an affine function of 1/(x-w); the means in (0.3) absorb the difference between discs and their images.
[D]: explicit surface: a half-cylinder of circumference 2 pi, a second one of circumference 2 pi m glued to two arcs of its boundary circle, the two remaining arcs folded gap by gap along a Cantor set of length 0 and positive capacity. The two "points" that remain are conformally discs.
(d): second embedding f(Z) with the explicit map f(z) = z + tau/(z-zeta_0), zeta_0 in the hole N^+.

---
## 1. The measure ν^ is pushed forward

Let Z be an embedding as in (a), x_j ∈ S², j ∈ J, its end points. Put ν^ = ν_c+Σ_{j∈J}m_jδ_{x_j}, a measure on S². By (a), ν = ν^ on C, ν^ = ν−ν(C)δ_∞, **ν^(S²) = 0**. (1.1)
m_j ≠ 0, since Re m_j = ∓t_0/2π, t_0 > 0. Convention: 1/(x−∞) = 0 for x ∈ C.

**Lemma 1.** Let f : S² → S² be a homeomorphism which is conformal (orientation preserving) on an open set G, and let K ⊂ G be closed, Z ∈ K a.e. (For a Möbius map: G = K = S².) Then f∘Z, with the same (M,ι,ε), is an embedding as in (a) with the same ends and residues, its end points are f(x_j), and ν^_{f∘Z} = f_*ν^.
Proof. For a.e. x, Z(φ_sx) ∈ K for a.e. s, hence by continuity for all s; the same for ψ. As f is smooth near K, f∘Z is absolutely continuous along a.e. orbit, (f∘Z)_φ = df(Z_φ), (f∘Z)_ψ = df(iZ_φ) = i df(Z_φ): (E1). By (E2) for Z with the function 1_G·(h∘f)|f'|² and the injectivity of f, ∫_Mh(f∘Z)|(f∘Z)_φ|²dμ ≤ 2∫_G(h∘f)|f'|²dA = 2∫_{f(G)}h dA: (E2). (E3) is clear. The ends and their residues are defined by (M,ι,ε) alone, and Z(φ_sx) → x_j gives f(Z(φ_sx)) → f(x_j). In (N_e) keep A^k and C_j and take f(V_{k,j}); the diameters tend to 0, because f is uniformly continuous. So (a) applies to f∘Z. For g ∈ C(S²),
 ∫g d(ν_{f∘Z})_c = (1/2π)(D_φ+iD_ψ)1_{M_+}(g∘f∘Z) = ∫g∘f dν_c;
so (ν_{f∘Z})_c = f_*ν_c on S² (neither side charges points), and the claim follows. ∎

## 2. The transformation rule in (c) (PROVED)

Let x = x_j ≠ ∞, L a Möbius map with L(x) ≠ ∞, a = L^{−1}(∞) ≠ x, λ = |L'(x)|. For all w ∈ S²∖{x}
 1/(L(x)−L(w)) = (1/L'(x))·[1/(x−w)−1/(x−a)]. (2.1)
Indeed both sides are rational functions of w with a single simple pole at x and the same principal part, so they differ by a constant, and both vanish at w = a.
For ρ > 0 let S_ρ = {w ∈ S² : |w−x| > ρ}, S'_ρ = {w ∈ S² : |L(w)−L(x)| > λρ},
 T_ρ = ∫_{|w−x|>ρ}dν(w)/(x−w) = ∫_{S_ρ}dν^(w)/(x−w), T'_ρ = ∫_{|w'−L(x)|>λρ}dν_{L∘Z}(w')/(L(x)−w') = ∫_{S'_ρ}dν^(w)/(L(x)−L(w)),
the last equality by Lemma 1. By (2.1), T'_ρ = (1/L'(x))[∫_{S'_ρ}dν^(w)/(x−w)−ν^(S'_ρ)/(x−a)], and ν^(S'_ρ) → ν^(S²∖{x}) = −m_j by (1.1).
*Discs and their images.* Since |L(w)−L(x)| = λ|w−x|(1+O(|w−x|)) near x, there are C, ρ_0 with Cρ_0 ≤ 1/2 such that for ρ < ρ_0 the symmetric difference of S_ρ and S'_ρ lies in {||w−x|−ρ| ≤ Cρ²}, where |x−w| ≥ ρ/2. So
 R_ρ := |∫_{S'_ρ}dν^(w)/(x−w)−T_ρ| ≤ (2/ρ)|ν|({||w−x|−ρ| ≤ Cρ²}), and for 2r < ρ_0 by Fubini
 (1/r)∫_r^{2r}R_ρdρ ≤ (2/r²)∫_{0<|w−x|<3r}|{ρ ∈ (r,2r) : ||w−x|−ρ| ≤ 4Cr²}|d|ν|(w) ≤ 16C|ν|(B(x,3r)∖{x}) → 0. (2.2)
(For single radii R_ρ need not tend to 0; this is why means are used in (0.3).) Hence, with (1/λr)∫_{λr}^{2λr}(…)dρ' = (1/r)∫_r^{2r}(…)dρ for ρ' = λρ: **the limit c_j(L∘Z) exists if and only if c_j(Z) exists, and**
 c_j(L∘Z) = (1/L'(x))·[c_j(Z)+m_j/(x−a)]. (2.3)
The definition a_j = x_j+m_j/c_j means: a_j is the point of S²∖{x_j} with
 1/(x_j−a_j) = −c_j/m_j. (2.4)
Put w = a_j(Z) in (2.1) and use (2.4), (2.3): 1/(L(x)−L(a_j(Z))) = (1/L'(x))[−c_j(Z)/m_j−1/(x−a)] = −c_j(L∘Z)/m_j. By (2.4) for L∘Z this says **a_j(L∘Z) = L(a_j(Z))** (also when one of the points is ∞).
*x_j = ∞.* Define a_j(Z) = L^{−1}(a_j(L∘Z)) for a Möbius map L with L(∞) ≠ ∞. If L_1, L_2 are two such maps, the rule for the embedding L_1∘Z and the map L_2∘L_1^{−1} gives a_j(L_2∘Z) = L_2L_1^{−1}(a_j(L_1∘Z)); so the definition does not depend on L, and the rule holds for all L and all ends. Always a_j(Z) ≠ x_j. (2.5) ∎

## 3. The rest of (c) (PROVED)

**3.1 Necessity of (0.4).** Let L∘Z give a solution, a = L^{−1}(∞), and x_j ≠ a. Then L(x_j) ≠ ∞, and by (0.2) for L∘Z the truncated integrals at L(x_j) tend to 0. So do their means: c_j(L∘Z) = 0, a_j(L∘Z) = ∞, and by Section 2 a_j(Z) exists and equals L^{−1}(∞) = a.
**3.2 Converse.** Let a satisfy (0.4) (this includes the existence of a_j(Z) for all x_j ≠ a), L(a) = ∞. If L(x_j) ≠ ∞, then x_j ≠ a, a_j(L∘Z) = L(a) = ∞, i.e. c_j(L∘Z) = 0. If the limit in (0.2) exists at L(x_j), it is equal to the limit of the means, so it is 0. By (a), L∘Z gives a solution. Two Möbius maps with L(a) = ∞ differ by an affine map z ↦ αz+β.
*The example.* Let |ν|(B(x_j,r)∖{x_j}) = o(r) (for x_j = ∞ read |ν|({|w| > 1/r}) = o(r)). L is bi-Lipschitz near x_j in local charts, so |ν_{L∘Z}|(B(y,r)∖{y}) = o(r) at y = L(x_j) ≠ ∞. The truncated integrals for radii in [r,2r] differ by at most |ν_{L∘Z}|(B(y,2r)∖{y})/r → 0, so the limit in (0.2) exists as soon as the limit of the means does. ∎
**3.3 The number of points a.** Let a ≠ b both satisfy (0.4). An end with x_j ∉ {a,b} would have a_j(Z) = a and a_j(Z) = b. So all end points lie in {a,b}, and as different ends have different end points, there are at most two ends. *Three or more ends: at most one a.*
*One end.* a = x_1: (0.4) is void; L∘Z has no finite end point, so ν_{L∘Z} has no atoms, it is a solution, and ν_{L∘Z}(C) = −m_1. a ≠ x_1: (0.4) means that a_1(Z) exists and a = a_1(Z) (which is ≠ x_1 by (2.5)); then ν_{L∘Z} has one atom, of mass m_1, and total mass 0; it is a solution if the limit (0.2) exists.
*No ends.* (0.4) is void for every a, and ν_{L∘Z} has no atoms, so it is a solution. ∎
*Two ends (not in the claim).* A point a ∉ {x_1,x_2} satisfies (0.4) iff a_1(Z) = a_2(Z) = a, and then it is the only one; a = x_1 satisfies (0.4) iff a_2(Z) = x_1; a = x_2 iff a_1(Z) = x_2. So there are at most two such points. (3.1)

**Verdict on (c): PROVED as stated.** Two points of reading: (0.4) contains the existence of the limits a_j(Z), and for x_j = ∞ the o(r)-condition has to be read in the chart 1/w. Used: (a), Definition 5, (E1)-(E3).

---
## 4. Black box [D] is true (PROVED), for every mass m ∈ (0,1) of the atom, with round discs N^±

**4.1 The surface.** Let 0 < m < 1, κ = π(1−m), and let Λ ⊂ [0,κ] be κ times the middle-thirds Cantor set: compact, 0,κ ∈ Λ, |Λ| = 0, and Λ has positive logarithmic capacity. Let I_j = (c_j−l_j,c_j+l_j) be the components of [0,κ]∖Λ. On the circle R/2πZ let K_+ = [0,κ], J_− = (κ,π), K_− = [π,π+κ], J_+ = (π+κ,2π), Λ_+ = Λ, Λ_− = Λ+π, and I_j^+ = I_j, I_j^− = I_j+π ("gaps"). Take two closed half-cylinders with the coordinate W = p+iθ:
 C̄_∞ : p ≥ 0, θ ∈ R/2πZ; C̄_0 : p ≤ 0, θ ∈ R/2πmZ; P_+ = 0 and P_− = iπm on ∂C_0.
X is obtained from C̄_∞∖i(Λ_+∪Λ_−) and C̄_0∖{P_+,P_−} by the identifications
 (G1) i(c+t) ~ i(c−t), 0 ≤ t < l, for every gap with midpoint c and half-length l (the gap is folded);
 (G2) iθ ~ i(θ−κ) ∈ ∂C_0 for θ ∈ J_−; iθ ~ i(θ−2κ) ∈ ∂C_0 for θ ∈ J_+ (J_− and J_+ go to the arcs (0,πm), (πm,2πm)).
Charts: W, also across J_±; near a folded point W on one side and 2ic−W on the other side; (W−ic)² at a midpoint. So X is a connected Riemann surface. Add the point ∞ with the chart e^{−W} (p → +∞) and the point 0 with the chart e^{W/m} (p → −∞): 𝒟 = X∪{0,∞}. The map σ : W ↦ W+iπ on C̄_∞, W ↦ W+iπm on C̄_0 respects (G1), (G2) (because π−κ = πm). It is a conformal involution of 𝒟 with exactly two fixed points, 0 and ∞.

**4.2 𝒟 is conformally an annulus {r_1 < |ζ| < r_2}.** For small η > 0 let U_η^± be the set of points of X at distance < η from Λ_± (in C̄_∞) or from P_± (in C̄_0). This is well defined on X, since i(c±t) have the same distance l−|t| from Λ_±, and the distances agree on J_± near the end points. 𝒟_η = 𝒟∖(U_η^+∪U_η^−) is compact, increases to 𝒟 as η → 0, and σ(U_η^+) = U_η^−. Let η ≠ l_j for all j.
D = ({∞}∪C̄_∞)∖(U_η^+∪U_η^−) = {∞}∪{p ≥ G(θ)}, G(θ) = max{((η²−|θ−λ|²)^+)^{1/2} : λ ∈ Λ_+∪Λ_−}, G continuous; so D is a closed disc. Its boundary circle consists of the closed segments J_−^η, J_+^η, the finitely many segments [c−(l−η),c+(l−η)] in the gaps with l > η, and curved arcs. Folding a boundary segment of a closed disc gives a closed disc (model: V ↦ V² on the half-disc |V| ≤ 1, Re V ≥ 0), and the rest of the boundary closes up. After all foldings we have a closed disc D' with boundary arcs B_+, J_−^η, B_−, J_+^η in this cyclic order, B_± coming from ∂U_η^±. In the same way ({0}∪C̄_0)∖(U_η^+∪U_η^−) is a closed disc D_0 with boundary arcs b_+, J_−^η, b_−, J_+^η. 𝒟_η is D' glued to D_0 along the two disjoint arcs J_±^η, and it is orientable; so it is a closed annulus with the boundary circles B_+∪b_+ and B_−∪b_−.
Let γ be a simple closed curve that crosses J_− and J_+ once each and runs otherwise in C_∞ (above K_−) and in C_0. For small η it separates the boundary circles of 𝒟_η and generates π_1(𝒟_η) = Z. So π_1(𝒟) = Z, and by the uniformization theorem 𝒟 ≅ {r_1 < |ζ| < r_2}, 0 ≤ r_1 < r_2 ≤ ∞. U_η^+ and U_η^− lie on different, fixed sides of γ for all small η (all arcs b_± lie in small half-discs of C_0 at P_±, which γ avoids), and they leave every compact subset of 𝒟 as η → 0; so after ζ ↦ 1/ζ, if necessary, |ζ| → r_2 on U_η^+ and |ζ| → r_1 on U_η^−, uniformly as η → 0. (4.1)
σ is an automorphism that exchanges the two ends. So σ(ζ) = c/ζ, and either 0 < r_1 < r_2 < ∞, or r_1 = 0 and r_2 = ∞ (a punctured disc has no such automorphism).

**4.3 r_2 < ∞ (the two missing points are not points conformally).** Suppose r_1 = 0, r_2 = ∞. Let u_n = min(1,max(0,n^{−1}log|ζ|−1)): u_n = 0 for |ζ| ≤ e^n, u_n = 1 for |ζ| ≥ e^{2n}, with Dirichlet integral 2π/n. Let v_n be u_n as a function of W ∈ C̄_∞, v_n = 1 on Λ_+, v_n = 0 on Λ_−. By (4.1) v_n = 1 in a neighbourhood of Λ_+ in C̄_∞, and for given η, v_n = 0 outside U_η^+ if n is large. So v_n is continuous on C̄_∞, and ∫_{C_∞}|∇v_n|² ≤ 2π/n by conformal invariance. Extended to p < 0 by v_n(−p+iθ) = v_n(p+iθ), it is a W^{1,2} function with support in a fixed small neighbourhood of Λ_+, equal to 1 near Λ_+, with Dirichlet integral ≤ 4π/n → 0. So Λ has capacity 0, a contradiction. ∎

**4.4 The embedding.** Scale and rotate ζ so that r_2 = ϱ = 1/r_1, 1 < ϱ < ∞, and σ(ζ) = 1/ζ. The fixed points ±1 of σ are the points 0, ∞ of 𝒟; after ζ ↦ −ζ the point 0 ∈ 𝒟 is ζ = 1 and ∞ ∈ 𝒟 is ζ = −1. Let z = Z := (ζ−1)/(ζ+1). Then Z : 𝒟 → S² is conformal and injective, Z(0) = 0, Z(∞) = ∞, Z∘σ = −Z, and S²∖Z(𝒟) = N^+∪N^−, where
 N^+ = image of {|ζ| ≥ ϱ} = the closed round disc with diameter [(ϱ−1)/(ϱ+1),(ϱ+1)/(ϱ−1)], N^− = image of {|ζ| ≤ 1/ϱ} = −N^+.
So N^± are disjoint, compact, with analytic boundary, and 0 ∉ N^±.

**4.5 The measure and its Cauchy transform.** Let ν_0 = mδ_0+(1/2π)Z_*(dθ restricted to the union of all gaps I_j^±). It is positive; the gaps have total length 2κ (|Λ| = 0), so ν_0(C) = m+κ/π = 1. As Z∘σ = −Z, ν_0 is invariant under z ↦ −z. Let F = dW/dz on Z(C_∞∪J_+∪J_−∪C_0)∖{0,∞} (W is a coordinate there up to additive constants) and F = 0 on N^+∪N^−; the rest, the union of the arcs Z(I_j^±), has area 0. *Claim: F = Cc ν_0 a.e.*
Since e^{W/m} and e^{−W} are charts at 0 and ∞, F = m/z+O(1) near 0 and F = 1/z+O(1/z²) near ∞. (4.2) On the image of a set A ⊂ C_∞∪C_0, ∫|F|²dxdy is the area of A in the coordinate W. So F ∈ L¹_loc(C).
Let f ∈ C_c^∞(C), g = f∘Z on C_∞∪C_0. As F = 1/Z_W, F∂_z̄f dxdy = ∂_W̄g dpdθ. g is bounded, continuous up to p = 0 except at i(Λ_+∪Λ_−), P_±, vanishes for large p, and ∫|∇g|²dpdθ ≤ ∫_C|∇f|²dxdy < ∞ (conformal invariance). So for a.e. θ the function g(·,θ) is absolutely continuous up to p = 0 with the boundary value g(0,θ), and ∫∂_θg dθ = 0 for every p ≠ 0. Therefore
 ∫_CF∂_z̄f dxdy = ½∫_{C_∞}∂_pg dpdθ+½∫_{C_0}∂_pg dpdθ = −½∫_0^{2π}g(0,θ)dθ+½∫_0^{2πm}(g(0,θ)−f(0))dθ
 = −½∫_{∪I_j^±}f(Z(iθ))dθ−πm f(0) = −π∫f dν_0:
the integrals over J_± cancel by (G2), and |Λ_±| = 0. (On C_0: g → f(0), ∇g = O(e^{p/m}) as p → −∞.) So ∂̄F = πν_0. **There is no mass on ∂N^±.** The support of ν_0 is compact, because the set {p = 0} stays away from the points 0 and ∞ of 𝒟. So F−Cc ν_0 is an entire function which tends to 0 at ∞ by (4.2); it is 0. Hence Cc ν_0 = 0 a.e. on N^+∪N^−, and Cc ν_0 = dW/dz ≠ 0 a.e. elsewhere.

**4.6 ν_0 is a solution.** Let z = Z(i(c+t)) with 0 < |t| < l. In the chart V of 4.1 (V = W on one side, V = 2ic−W on the other side) the set Z(I_j^±) is near z the analytic arc {Re V = 0}, it carries ν_0 = (1/π)|dV|, and Cc ν_0 = dV/dz on the side Re V > 0, Cc ν_0 = −dV/dz on the side Re V < 0. By Plemelj's formula C(ν_0)(z) is the mean of the two boundary values, so C(ν_0)(z) = 0. The countably many midpoints have no mass. At 0: ∫_{|w|>r}dν_0(w)/(0−w) = 0 for every r > 0 by the symmetry w ↦ −w. So C(ν_0) = 0 ν_0-a.e. The atom at 0 is isolated (support of ν_0−mδ_0 ⊂ closure of Z({p = 0})), and there are no other atoms, since Z is at most two-to-one on the gaps. ∎

**Verdict on [D]: TRUE, proved.** Used: a compact set of length 0 and positive capacity, the uniformization theorem, Weyl's lemma, Plemelj's formula. Meaning: ν_0−mδ_0 lives on countably many analytic hairs that accumulate at the discs N^±; in the domain Z(C_∞) the discs N^± have harmonic measure 0 seen from ∞ (the length of Λ_±), but they are not points (the capacity of Λ). Every m ∈ (0,1) is possible. With Λ ⊂ R/2πZ and without C_0 the same construction gives a positive solution without atoms and with one round hole.

---
## 5. Claim (d) (PROVED)

**5.1 The surface and the first embedding.** Let ν_0, m, N^± be as in Section 4. By (b), for some θ, ν = e^{iθ}ν_0 is given as in (a) by an item (M,ι,ε,Z) with (S), (P), (N_e). Its end points are the atoms of ν^ = e^{iθ}(ν_0−δ_∞): two ends, x_1 = 0 with m_1 = e^{iθ}m and x_2 = ∞ with m_2 = −e^{iθ}. Z gives the solution ν. By (0.1) and [L1] Cc ν = ε/Z_φ is finite and ≠ 0 a.e. on Z(M) and 0 a.e. off Z(M); so Z(M) = C∖(N^+∪N^−) up to area 0.

**5.2 The second embedding.** Let the closed disc B̄(ζ_0,r_0) lie in the interior of N^+, and let 0 < |τ| < min(r_0², r_0|ζ_0|, |ζ_0|²/2). Put
 f(z) = z+τ/(z−ζ_0)+τ/ζ_0 for |z−ζ_0| ≥ r_0, f(∞) = ∞; f(z) = z+(τ/r_0²)·conj(z−ζ_0)+τ/ζ_0 for |z−ζ_0| ≤ r_0.
The two formulas agree on |z−ζ_0| = r_0. Outside of the disc f(z)−f(z') = (z−z')(1−τ/((z−ζ_0)(z'−ζ_0))) ≠ 0 for z ≠ z'; inside f is affine and injective, as |τ| < r_0². So f is a homeomorphism of S², conformal on G = S²∖B̄(ζ_0,r_0). As Z ∈ K := S²∖int(N^+∪N^−) ⊂ G a.e., Lemma 1 applies: **f∘Z is an embedding of the same (M,ι,ε)**, with the end points f(0) = 0, f(∞) = ∞, the same residues, and ν^_{f∘Z} = f_*ν^.

**5.3 The balance points of f∘Z.** Let ν* = ν_0−mδ_0; its support is a compact subset of C∖{0}, disjoint from int N^±. Facts:
 (i) ν*(C) = 1−m; (ii) ∫w dν*(w) = 0 (symmetry); (iii) ∫w^{−1}dν*(w) = 0 (ν_0 is a solution, atom at 0); (iv) Cc ν*(ζ) = −m/ζ for ζ ∈ int N^+,
because Cc ν_0 is holomorphic in int N^+ and 0 a.e. there. Both 0 and ∞ are isolated atoms of ν^_{f∘Z}, so the limits (0.3) exist trivially.
*At 0:* c_1(f∘Z) = ∫_{w≠0}dν(w)/(0−f(w)) = −e^{iθ}I_2, I_2 = ∫dν*/f, and a_1(f∘Z) = 0+m_1/c_1 = −m/I_2.
*At ∞:* with L(z) = 1/z the end point of L∘f∘Z is 0, c_2(L∘f∘Z) = ∫_{w≠0}dν(w)/(0−1/f(w)) = −e^{iθ}I_1, I_1 = ∫f dν*, a_2(L∘f∘Z) = m_2/c_2 = 1/I_1, so a_2(f∘Z) = I_1.
By (i), (ii), (iv): I_1 = ∫[w+τ/(w−ζ_0)+τ/ζ_0]dν*(w) = −τCc ν*(ζ_0)+τ(1−m)/ζ_0 = τ/ζ_0.
Let ζ_1 = ζ_0−τ/ζ_0; ζ_1 ∈ B(ζ_0,r_0) ⊂ int N^+. Then f(w) = w(w−ζ_1)/(w−ζ_0) and 1/f(w) = (ζ_0/ζ_1)/w+(1−ζ_0/ζ_1)/(w−ζ_1). By (iii), (iv): I_2 = −(1−ζ_0/ζ_1)Cc ν*(ζ_1) = m(ζ_1−ζ_0)/ζ_1² = −mτ/(ζ_0ζ_1²). Hence
 **a_1(f∘Z) = ζ_0ζ_1²/τ, a_2(f∘Z) = τ/ζ_0.** (5.1)

**5.4 No Möbius map turns f∘Z into a solution.** By 3.1 it suffices that no a ∈ S² satisfies (0.4) for f∘Z, whose end points are 0 and ∞.
a = 0 would require a_2(f∘Z) = 0, but τ ≠ 0. a = ∞ would require a_1(f∘Z) = ∞, but (5.1) is finite. (So f∘Z itself is not a solution.) a ∉ {0,∞} would require a_1 = a_2 = a, i.e. ζ_0²ζ_1² = τ², ζ_0ζ_1 = ±τ. As ζ_0ζ_1 = ζ_0²−τ, this means ζ_0² = 2τ or ζ_0² = 0, which is excluded by 0 < |τ| < |ζ_0|²/2. ∎
(For τ → 0: a_1 → ∞, a_2 → 0. The first embedding Z has a_1(Z) = ∞ = x_2 and a_2(Z) = 0 = x_1, so both a = ∞ and a = 0 satisfy (0.4); this is the case of two points in (3.1).)

**Verdict on (d): PROVED.** Used: (a), (b), [L1], Section 4 in place of [D]. With [D] as a black box only the compactness of the support of ν_0 has to be added; it holds in Section 4.

**5.5 Remark (the item of 5.1 written down; so (b) is not essential).** Let cos θ ≠ 0 ≠ sin θ. M = two copies (W,+), (W,−) of C_∞∪J_+∪J_−∪C_0, joined along the gaps by (i(c+t),+) ~ (i(c−t),−), 0 < |t| < l; ι(W,±) = (W,∓), ε = ±1, μ = area; the flows are φ_s : W ↦ W±se^{−iθ}, ψ_t : W ↦ W±ite^{−iθ} on the two copies. Along every orbit p is monotone on each copy, so an orbit crosses {p = 0} exactly once; the orbits that hit Λ_±, P_± or a midpoint form a null set, because these sets have length 0. So the flows are complete, a compact piece of a.e. orbit has a flat rectangle as a neighbourhood (S), almost no orbit is closed and X lies in the sphere (P), and the sets {|p| < k} show (N_e). With Z from 4.4, 1/Z_φ = ±e^{iθ}dW/dz, i.e. (0.1) for ν = e^{iθ}ν_0.

---
## 6. Summary

(c): PROVED as stated (level 1). (d): PROVED (level 1), with explicit data: residues e^{iθ}m, −e^{iθ}; second embedding f∘Z, f(z) = z+τ/(z−ζ_0)+τ/ζ_0, ζ_0 in the hole N^+; balance points ζ_0ζ_1²/τ and τ/ζ_0. [D]: TRUE, proved, with round discs N^± and any 0 < m < 1.

Points a second reader should check first: 4.2-4.3 (topology and capacity), 4.5 (no mass on ∂N^±), (2.2) (means), 5.3.
Small numerical checks of the algebra only: the rule of Section 2 for discrete measures, and (5.1).
Finished: 2026-12-30 12:56 PST. Level 1 throughout: no hints were requested or received.
