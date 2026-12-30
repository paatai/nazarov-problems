Curated by Paata Ivanisvili

# N162 (Leja points on polygons, constructor B, folder leja-general-3): blind reconstruction

Started: Wed Dec 30 01:08:38 AM PST 2026. Finished: Wed Dec 30 02:26:00 AM PST 2026. **All three claims PROVED, level 1** (table in Section D).
Input: `blind_inputs/n162_B3_blind_statements.md`, md5 9021795b37d8712e4d9dd372aee270fd (the only file of the project opened on this problem; I saw the names of other files in a directory listing, not their contents).
Disclosure: I have not seen any text of the project on N162. Published literature that I use is cited with exact statements.

| Claim | Verdict |
|---|---|
| 1 (polynomial Lebesgue constants) | PROVED (Section C), level 1 |
| 2 (operator A) | PROVED (Section B), level 1, for all p as stated |
| 3 (max|w_n| <= exp(C log^2 n) cap^n) | PROVED (Section A), level 1 |

## Plan (written first)
1. Natural operator: trace on Gamma of the planar Brownian motion. Its generator A_1 f = sum of the normal derivatives (both sides of Gamma) of the bounded harmonic extension of f. For f_X = log|.-X|, X in Gamma, the extension is log|w-X| - g(w), so A_1 f_X = -2 pi omega' off X (omega = equilibrium measure of Gamma). Claim 2 should follow by a modification of A_1 at the scale d(z).
2. Claim 1: superharmonicity of the later nodes along the process, together with the Leja property of x_k. Find the potential function that keeps the total loss O(log n).
3. Claim 3: energy identity for sum of log|w_m(x_m)|.
4. Literature read for the plan: V. Andrievskii, F. Nazarov, arXiv:2111.04607 (real line; base point x_k fixed, backward in time, two reference points and their harmonic measure). My plan for Claim 1 is the same scheme with a jump diffusion on Gamma in place of the exit from an interval, and a set R of reference nodes that is controlled by a packing argument.

## A. Claim 3: PROVED (level 1)
Only the Hölder continuity g_K(z) ≤ H dist(z,K)^β (β>0, dist ≤ 1) is used; it is known for uniformly perfect K (capacity density condition, Pommerenke 1979). Notation: V = log cap K, ω = equilibrium measure, U(z) = ∫log|z−t|dω(t) = V+g_K(z), M_m = max_K log|w_m|, ε_m = M_m − mV. Since g_K = 0 on K: ∫log|w_m|dω = Σ_{j<m}U(x_j) = mV, so ε_m ≥ 0; ε_0 = 0.

**(E) Energy bound.** For N ≥ 1 points y_1,…,y_N ∈ K: Σ_{i<j}log|y_i−y_j| ≤ N²V/2 + C_1 N log(N+1).
*Proof.* σ_i = normalized arclength on |z−y_i| = δ, σ = Σσ_i. ∫log|z−t|dσ_i(z) = log max(|y_i−t|,δ), so log|y_i−y_j| ≤ ∬log|z−t|dσ_idσ_j for i≠j, and the double integral is log δ for i = j. σ−Nω has total mass 0 and finite energy, so ∬log|z−t|d(σ−Nω)d(σ−Nω) ≤ 0, that is ∬log|z−t|dσdσ ≤ 2N∫U dσ − N²V ≤ N²V + 2N²Hδ^β. Hence Σ_{i≠j}log|y_i−y_j| ≤ N²V + 2N²Hδ^β + N log(1/δ). Take δ = N^{−1/β}. ∎

**(I) Identity for a block.** For m ≥ 0, N ≥ 1: Σ_{j=m}^{m+N−1} log|w_j(x_j)| = Σ_{j=m}^{m+N−1} log|w_m(x_j)| + Σ_{m≤i<j<m+N} log|x_i−x_j|. The first sum on the right is ≤ N M_m, on the left log|w_j(x_j)| ≥ M_j − log(1/τ). With (E) and Σ_j jV = NmV+N(N−1)V/2:
 Σ_{j=m}^{m+N−1}(ε_j − ε_m) ≤ C_2 N log(N+1).  (∗)

**End.** Let n ≥ 2. m_1 := 0; then ε_j ≥ ε_{m_1} for m_1 ≤ j ≤ n−1. Suppose m_i ≤ n−1 is given with ε_j ≥ ε_{m_i} for m_i ≤ j ≤ n−1, and N_i := n−m_i ≥ 2. Let J_i be the last ⌊N_i/2⌋ integers of [m_i,n−1] and m_{i+1} ∈ J_i a minimum point of ε on J_i. All terms in (∗) with m = m_i, N = N_i are ≥ 0, so ε_{m_{i+1}} ≤ ε_{m_i} + C_2N_i log(N_i+1)/⌊N_i/2⌋ ≤ ε_{m_i} + 3C_2 log(n+1). Again ε_j ≥ ε_{m_{i+1}} for m_{i+1} ≤ j ≤ n−1, and N_{i+1} ≤ N_i/2. After at most log_2 n steps m_i = n−1. So ε_{n−1} ≤ 3C_2 log(n+1) log_2 n, and ε_n ≤ ε_{n−1} + log diam K − V. ∎

## B. Claim 2: the operator A
**B0. Notation.** Constants C, c depend on Γ and p only. For z ∈ Γ∖V: S = its side, e = unit vector along S, d = d(z), v = a nearest vertex. There is c_1 ∈ (0,¼) with Γ∩B(z,c_1d(z)) ⊂ S for all z (no cusps). Ω = unbounded component of ℂ∖Γ, ω_Γ = harmonic measure of Γ from ∞, g_Γ = Green function. For a compact set E ⊂ Γ that is a finite union of segments: ω_ζ^E = harmonic measure from ζ (law of planar Brownian motion at the hitting time of E), g_E = Green function with pole ∞ (0 outside the unbounded component), G_E(ζ,X) = Green function of ℂ∖E (0 if ζ, X are not in one component, or X ∈ E). f_X = log|·−X|.

(B1) ∫f_X dω_ζ^E = log|ζ−X| + G_E(ζ,X) − g_E(ζ) for ζ ∉ E, X ∈ ℂ.
*Proof.* For X ∉ E both sides are bounded harmonic functions of ζ ∈ ℂ∖E (also near ∞) with the boundary values f_X. For X ∈ E let X_j → X, X_j ∉ E; ω_ζ^E has a density in L^q(ds), q > 1, so the integrals converge, and G_E(ζ,X_j) → 0. ∎

**B1. Gaps around z.** For 0 < ϱ ≤ ϱ_* (ϱ_* ≤ c_1/100 small, fixed later) let E_ϱ = Γ∖B(z,ϱd) (open disc), and for functions u near z: 𝓛u = u(z) − a(ϱd)²∂_e²u(z), 1 ≤ a ≤ 1.1. The point z lies in the unbounded component of ℂ∖E_ϱ, since z ∈ ∂Ω. Let m_ϱ = 𝓛(ω_·^{E_ϱ}), a signed measure on E_ϱ of total mass 1. Applying 𝓛 to (B1): for all X ∈ Γ∖{z}
(B2) aϱ²d² f_X''(z) + ∫(f_X(w)−f_X(z))dm_ϱ(w) = 𝓛G_ϱ(·,X) − 𝓛g_ϱ, where G_ϱ(·,X) = 0 if |X−z| ≥ ϱd.

**B2. Harmonic functions near a gap.** Units: z = 0, e = 1, ϱd = 1, so Γ∩B(0,R) = (−R,R), R = c_1/ϱ, and E_ϱ∩B(0,R) = 𝒮_R := {x ∈ ℝ: 1 ≤ |x| < R}. The map ζ = sin θ, θ = θ_1+iθ_2, maps {|θ_1| < π/2} onto the slit plane P = ℂ∖{x ∈ ℝ: |x| ≥ 1}; |ζ| ≤ cosh θ_2; the gap (−1,1) is θ_2 = 0. Put q(x) = √(1−x²) = cos θ_1. In every use R ≥ R_0 (absolute).
*Lemma S.* Let u be harmonic in B_R∖𝒮_R with boundary values 0 on 𝒮_R.
(S1) If |u| ≤ H, then |u(x)| ≤ (C/R)H q(x) for |x| < 1, and |u(0)|+|u''(0)| ≤ (C/R)H.
(S2) If u ≥ 0, then u''(0) ≤ 0 and |u''(0)| ≤ 2u(0). Hence u(0) ≤ 𝓛u ≤ 4u(0).
*Proof.* Let cosh L = R/2. On |θ_2| ≤ L: u(sin θ) = Σ_{n≥1}(A_n cosh nθ_2 + B_n sinh nθ_2)s_n(θ_1), s_n(θ_1) = sin(n(θ_1+π/2)). By orthogonality A_n cosh nL ± B_n sinh nL = (2/π)∫u(sin(θ_1±iL))s_n dθ_1. We use |s_n| ≤ n s_1 = n q, and s_n''(0) = −n²s_n(0) also for the derivative in x = sin θ_1 at x = 0. (S1): |A_n| ≤ 2H/cosh nL; sum over n. (S2): |A_n| ≤ n(cosh L/cosh nL)A_1, A_1 ≥ 0, s_1(0) = 1, s_2(0) = 0; so u(0) = A_1(1+O(e^{−2L})), u''(0) = −A_1(1+O(e^{−2L})). ∎

*Explicit functions in P.* For ζ, x ∈ (−1,1), |y| > 1:
G_P(ζ,x) = log|(1−ζx+√(1−ζ²)√(1−x²))/(ζ−x)|, ω_ζ^P(dy) = (1/π)√(1−ζ²)dy/(√(y²−1)|y−ζ|).
At ζ = 0: G_P = artanh q, ∂_ζ²G_P = q/x² (q = q(x)); ω_0^P(dy) = dy/(π|y|√(y²−1)), ∂_ζ²ω_ζ^P(dy) = (2/y²−1)ω_0^P(dy). (Checked also by computer: (B2) in P holds to 8 digits.)

**B3. X in the gap.** Let 0 < x = |X−z|/(ϱd) < 1. Then
(B3) 𝓛G_ϱ(·,X) ≤ (1−a)q − (a−⅓)q³/x² + C_10(ϱ/c_1)² q, q = q(x).
*Proof.* h := G_ϱ(·,X)−G_P(·,X) is harmonic in B_R∖𝒮_R (the poles cancel) and 0 on 𝒮_R. For |ζ| = R/2 both G_ϱ(X',ζ) and G_P(X',ζ) are ≤ C for |X'| ≤ R/4, since ℂ∖E_ϱ and P are contained in ℂ∖[R/8,R/4] and the Green function is scale invariant. By (S1) in the variable X' (radius R/4) they are ≤ Cq(x)/R at X' = X. So |h| ≤ Cq/R on B_{R/2}, and (S1) gives |𝓛h| ≤ C_10 q/R². Finally artanh q − a q/x² = Σ_{k≥0}(1/(2k+1)−a)q^{2k+1} ≤ (1−a)q − (a−⅓)q³/(1−q²), as x² = 1−q². ∎
We fix a := 1+C_10(ϱ_*/c_1)² ≤ 1.1. Then 𝓛G_ϱ(·,X) ≤ −⅔q³/x² for all ϱ ≤ ϱ_*, and 𝓛g_ϱ ≥ 0 by (S2).

**B4. The kernel J_A.** Let J_A(z,·) := (1/(dϱ_*))∫_0^{ϱ_*} m_ϱ dϱ (total mass 1/d) and ε := aϱ_*²/3.
*Claim.* If ϱ_* ≤ ϱ_0(Γ), then with c_13 = c_13(Γ) > 0: J_A has a density ≥ (c/(ϱ_*d²))min(1,(ϱ_*d/|w−z|)²) for |w−z| ≤ c_13d, and J_A(F) ≥ (1/2d)ω_z^{E}(F), E := E_{ϱ_*/2}, for F ⊂ Γ∖B(z,c_13d). In particular J_A ≥ 0.
*Proof.* (i) F ⊂ Γ∖B(z,c_13d): u_F(ζ) = ω_ζ^{E_ϱ}(F) is ≥ 0 and vanishes on the slits up to the distance c_13d ≥ R_0ϱd. By (S2) m_ϱ(F) = 𝓛u_F ≥ ω_z^{E_ϱ}(F), and this increases with ϱ (a smaller set E_ϱ). Integrate over ϱ ∈ (ϱ_*/2,ϱ_*).
(ii) |w−z| = τd, τ ≤ c_13 ≤ c_1/8, ϱ < τ; units of B2, y = ±τ/ϱ, |y| ≤ R/8. Densities at y: let v(ζ) = ω_ζ^{E_ϱ}(dy)/dy − ω_ζ^P(dy)/dy; it is harmonic in B_R∖𝒮_R and 0 on 𝒮_R (the singularities at y cancel). For |ζ| = R/2 both densities are (1/2π)·(sum of the two normal derivatives at y of the Green function with pole ζ). This Green function is ≤ C in B_{R/4}; with the series of B2 (|A_n|,|B_n| ≤ C e^{−nL}), at y = ±cosh θ_2, |dζ/dθ| = |sinh θ_2| = √(y²−1): the densities are ≤ Σ_n Cn e^{n(|θ_2|−L)}/√(y²−1) ≤ C|y|/(R√(y²−1)). So |v| ≤ C|y|/(R√(y²−1)) on B_{R/2}, and by (S1) |𝓛v| ≤ C|y|/(R²√(y²−1)) = C_11(y²/R²)·ω_0^P(dy)/dy. Hence the density of m_ϱ at y is ≥ (1/(π|y|√(y²−1)))[1+a−2a/y²−C_11y²/R²], where y²/R² = τ²/c_1².
Sum over ϱ (with x = ϱ/τ, x_1 = min(1,ϱ_*/τ)): density of J_A at w ≥ (1/(πϱ_*d²))∫_0^{x_1} x(1−x²)^{−1/2}[1+a−C_11c_13²/c_1² − 2ax²]dx. Choose c_13 with C_11c_13²/c_1² ≤ 0.1; as 1 ≤ a ≤ 1.1, the bracket is ≥ 1.9−2.2x². For x_1 ≤ 0.9 it is ≥ 0.1, so the integral is ≥ cx_1². The integral of x(1−x²)^{−1/2}(1.9−2.2x²) over (0,1) is 1.9−2.2·⅔ > 0.4, and this function is first positive, then negative; so for x_1 ∈ (0.9,1] the integral is ≥ c. ∎

**B5. First half of the claim.** Let A_Af(z) = εd f''(z)+∫(f(w)−f(z))J_A(z,dw). Averaging (B2), and by B3: for all X ∈ Γ∖{z}
(B4) d·A_Af_X(z) ≤ −(1/ϱ_*)∫_{0<ϱ≤ϱ_*, ϱd>|X−z|} ⅔q³x^{−2}dϱ ≤ −c_8(ϱ_*d/|X−z|)²·1{|X−z| ≤ 0.9ϱ_*d} ≤ 0.
(For the last step use ϱ ∈ [0.95ϱ_*,ϱ_*].) So A_A has every property except the strict inequality for the X that are not close to z.

**B6. Sectors.** ϱ_* is now fixed; constants may depend on it. Let r_1 = r_1(Γ) be such that for each vertex v the disc B(v,8r_1) meets only the sides at v. Then B(v,8r_1)∖Γ is a union of one or two sectors with angles α ∈ 𝒜(v) (α = 2π at an end point); r = |ζ−v|, ϑ ∈ (0,α) the angle, s_α = sin(πϑ/α). κ(v) := min π/α ∈ [½,1], p_0(v) := max π/α < p. By the map ζ^{π/α} and Harnack's inequality in the half disc, for positive harmonic u vanishing on the two sides:
(V1) in {r < ρ}, u ≤ H: u ≤ CH(r/ρ)^{π/α}s_α for r ≤ ρ/2. (V2) in {r < ρ}, u ≥ h at r = ρ/2, ϑ = α/2: u ≥ ch(r/ρ)^{π/α}s_α for r ≤ ρ/2. (V3) in {ρ < r < 8r_1}, u ≥ h at r = 2ρ, ϑ = α/2: u ≥ ch(ρ/r)^{π/α}s_α for 2ρ ≤ r ≤ 4r_1.
(For V3: u ≥ chs_α on r = 2ρ; compare with ch[(2ρ/r)^{π/α}−(2ρ/8r_1)^{π/α}(r/8r_1)^{π/α}]s_α, which is 0 on r = 8r_1.)

Let d = d(z) ≤ r_1/4, v the nearest vertex, G := G_E(·,z), E = E_{ϱ_*/2}(z). z is a boundary point of every sector at v, so G ≥ c at r = d/2 and r = 2d, ϑ = α/2, in each sector. By V2, V3, B4 the density j of d·J_A satisfies, with κ = κ(v),
(B5) j ≥ (c/r)(r/d)^κ for r ≤ d/2; j ≥ c/d for d/2 ≤ r ≤ 2d; j ≥ (c/r)(d/r)^κ for 2d ≤ r ≤ 3r_1; and j ≥ (1/4π)Σ_±∂_nG for |w−z| ≥ c_13d.

**B7. Test functions.** For a function φ on Γ, smooth along the sides and constant near the vertices, let Hφ be its bounded harmonic extension and Nφ = Σ_±∂_nHφ (both sides, normals pointing away from Γ). Then
(B6) if ∫φdω_Γ = 0 and η := (1/2π)Nφ ds, then η(Γ) = 0 and ∫f_X dη = φ(X) for X ∈ Γ.
*Proof.* |∇Hφ| ≤ Cr^{κ−1} at vertices, so the distributional Laplacian of Hφ is Nφ ds, without point masses. Hφ−∫log|·−w|dη(w) is harmonic in ℂ; Hφ is bounded, so η(Γ) = 0 and the difference is the constant Hφ(∞) = ∫φdω_Γ. ∎
Let χ: [0,∞) → [0,1] be smooth, 1 on [0,1], 0 on [2,∞); χ_ρ(X) := χ(|X−v|/ρ) for 2d ≤ ρ ≤ r_1; b(X) := χ(3|X−z|/(ϱ_*d)) on S, 0 on Γ∖S.
(B7) |Nχ_ρ| ≤ C(ρ/d)^{p_0}j and |Nb| ≤ Cj.
*Proof.* r ≤ ρ/2: 0 ≤ 1−Hχ_ρ ≤ C(r/ρ)^{π/α}s_α by V1, so |Nχ_ρ| ≤ (C/r)(r/ρ)^κ; compare with (B5): the quotient is ≤ C for r ≤ 2d, and ≤ C(r²/(dρ))^κ ≤ C(ρ/d)^κ for 2d ≤ r ≤ ρ/2. ρ/2 ≤ r ≤ 3ρ: |Nχ_ρ| ≤ C/ρ ≤ C(ρ/d)^κj. |w−v| ≥ 3ρ: on r = 5ρ/2 we have Hχ_ρ ≤ Cs_α and G ≥ c(d/ρ)^{π/α}s_α, and on Γ∖B(v,5ρ/2) both are 0. Both are bounded near ∞. So Hχ_ρ ≤ C(ρ/d)^{p_0}G outside B(v,5ρ/2) by the maximum principle, and the normal derivatives satisfy the same inequality. For b: |Nb| ≤ C/d ≤ Cj if |w−z| ≤ c_13d; and Hb ≤ CG outside B(z,0.9ϱ_*d), because on this circle Hb ≤ C dist(ζ,S)/d and G ≥ c dist(ζ,S)/d. ∎

**B8. End of the proof of Claim 2.** Let d ≤ r_1/4, ρ_i = 2^id for 1 ≤ i ≤ I, where ρ_I ≤ r_1 < 2ρ_I. Put
φ := −Σ_{i=1}^I 2^{−pi}χ_{ρ_i} − d^p + h b, with h > 0 such that ∫φdω_Γ = 0; for d > r_1/4 put φ := −1+hb.
*h ≤ C.* Let 𝒜_Ω(v) ≠ ∅ be the set of the angles of the sectors at v that lie in Ω. By V1, V2 for g_Γ: ω_Γ(B(v,2ρ)) ≤ CΣ_{𝒜_Ω}ρ^{π/α} and ∫b dω_Γ ≥ cΣ_{𝒜_Ω}d^{π/α}. So ∫χ_ρdω_Γ ≤ C(ρ/d)^{p_0}∫b dω_Γ and 1 ≤ Cd^{−p_0}∫b dω_Γ, and h ≤ C(Σ_i2^{(p_0−p)i}+d^{p−p_0}) ≤ C, because p > p_0.
Let η = (1/2π)Nφ ds. As N1 = 0, (B7) gives |η| ≤ C_15 j ds, again because Σ2^{(p_0−p)i} < ∞. Let
**J(z,·) := J_A(z,·)+(c_16/d)η**, 0 < c_16 ≤ 1/(2C_15). Then J ≥ ½J_A ≥ 0, J is absolutely continuous, and its total mass is 1/d. By (B6) d·Af_X(z) = d·A_Af_X(z)+c_16φ(X) for X ∈ Γ∖{z}.
(i) |X−z| ≥ ⅔ϱ_*d. Then b(X) = 0, and φ(X) ≤ −c·min(1,(d/|X−z|)^p): if |X−v| ≤ ρ_1, then χ_{ρ_1}(X) = 1; if ρ_{i−1} < |X−v| ≤ ρ_i, then χ_{ρ_i}(X) = 1 and d/|X−z| ≤ C2^{−i}; for the other X use the term d^p. With (B4): d·Af_X(z) ≤ −c·min(1,(d/|X−z|)^p).
(ii) |X−z| < ⅔ϱ_*d. By (B4) d·Af_X(z) ≤ −c_8(ϱ_*d/|X−z|)²+c_16h ≤ −½c_8(ϱ_*d/|X−z|)², if c_16h ≤ c_8, which we may assume.
So Af_X(z) ≤ −(c/d)min((d/|X−z|)²,(d/|X−z|)^p) for all z ∈ Γ∖V, X ∈ Γ∖{z}. This is Claim 2. ∎ **Claim 2: PROVED**, for every p > max(2, π/α).

**B9. Upper bounds for J (used in Section C).** J ≤ (3/2)J_A. For F ⊂ Γ∖B(z,c_13d), m_ϱ(F) = 𝓛u_F ≤ 4ω_z^{E_ϱ}(F) by (S2). Hence, with κ_0 := min_vκ(v) ≥ ½:
(B8) J has density ≤ C/d² on B(z,c_13d), and J(z,F) ≤ (6/d)ω_z^{E_{ϱ_*}}(F) for F ⊂ Γ∖B(z,c_13d);
(B9) J(z,{|w−z| ≥ Md}) ≤ (C/d)M^{−κ_0} for M ≥ 1.
*Proof of (B9).* We may assume 4 ≤ M and Md ≤ r_1/4. If the Brownian motion from z hits Γ∖B(z,Md) first, it reaches the circle |ζ−v| = Md/2 without hitting E_{ϱ_*}. Inside a sector the probability of this from r = 2d is ≤ C(2d/(Md/2))^{π/α}, and the number of passages between the sectors through the gap at z before E_{ϱ_*} is hit has a geometric tail. ∎

## C. Claim 1
**C0. Reductions.** C, c depend on K, Γ, τ; g_K ≤ H dist(·,K)^β. Fix n ≥ 2, 0 ≤ k < n.
(1) *Separation.* |x_i−x_j| ≥ δ_n := c_0n^{−1/β} for 0 ≤ i < j ≤ n. (Andrievskii–Nazarov, arXiv:2111.04607, Lemma 1; the proof uses only the Bernstein–Walsh inequality |w_j| ≤ e^{jg_K}max_K|w_j| and Cauchy's estimate, so it is valid for K ⊂ ℂ.)
(2) *The first inequality follows from the second.* Λ_n ≤ Σ_k max_K|l_k|, l_k(y) = w_n(y)/((y−x_k)w_n'(x_k)). For y ∈ K, |y−x_k| ≥ δ_n: |l_k(y)| ≤ δ_n^{−1}n^C. For |y−x_k| < δ_n use the maximum principle on |ζ−x_k| = δ_n, where |w_n| ≤ e^{nHδ_n^β}max_K|w_n| ≤ C max_K|w_n|.
(3) *The second inequality.* As |w_n(x_n)| ≥ τ max_K|w_n|, it is enough to show
(C1) log|w_n(x_n)| − log|w_n'(x_k)| ≤ C log n.
Let z_0 := x_k, 𝒩 := {x_j : k < j ≤ n} ⊂ Γ∩K, and for k < m ≤ n, y ∈ {x_j: m ≤ j ≤ n}
D(m,y) := Σ_{j<m, j≠k} log(|y−x_j|/|z_0−x_j|).
Then log|w_n(x_n)|−log|w_n'(x_k)| = D(n,x_n)+log|x_n−x_k| ≤ D(n,x_n)+C, and D(k+1,y) = log|w_k(y)/w_k(x_k)| ≤ log(1/τ).

**C1. The process Z.** *Small scales.* Let ς_1 = n^{−a_1} ≤ δ_n/100. If a node x_j (j ≤ n) has distance < ς_1 from a vertex v, replace it by v (at most one node for each v). This changes |x_i−x_j| by a factor 1+O(ς_1/δ_n), so all D(m,y), log|w_m(y)| (y a node) change by ≤ Cnς_1/δ_n ≤ 1/n if a_1 is large; the Leja inequalities at the nodes hold with log(1/τ)+1. *From now on the nodes are these new points.* So every node X ≠ v satisfies |X−v| ≥ ς_1. Let ϱ° := ς_1/n, and ς = n^{−a_2} ≤ ϱ°/n, a_2 large (chosen last), 𝒪_v = {w ∈ Γ: 0 < |w−v| < ς}. State space Γ' = Γ∖∪𝒪_v; all nodes are in Γ'.
*Motion.* At z ∈ Γ'∖V: diffusion with generator εd(z)∂² along the side, killed at rate 1/d(z) (the mass of J(z,·)); at the killing time jump to w with law d(z)J(z,·). If the diffusion reaches a point at distance ς from a vertex v, or the jump leads into 𝒪_v, Z moves to v. At v: exponential waiting time, then jump with law μ_v := ω_v^{Γ∖B(v,ϱ°)} (points of 𝒪_{v'} again replaced by v'). This is a strong Markov process with finitely many jumps in bounded time.
*Why it is useful.* Let X be a node. Af_X ≤ 0 on Γ∖V (Claim 2); and ∫f_X dμ_v ≤ f_X(v) for X ≠ v by (B1), because X ∈ Γ∖B(v,ϱ°). Moving a point of 𝒪_{v'} to v' changes f_X by ≤ 2ς/|X−v'| ≤ 4ς/ς_1 if X ≠ v'.

**C2. Elementary moves.** For z ∈ Γ'∖V, d = d(z), v the nearest vertex, by B4, B5, B8, B9:
(M1) if d ≤ r_1/4: with probability ≥ c the first jump occurs before the diffusion leaves B(z,d/4), and its law has a density ≥ c/d on {w: d/8 ≤ |w−v| ≤ 8d}; if d > r_1/4: the same with density ≥ c on {w ∈ Γ: d(w) ≥ c_60}, c_60 any fixed number (Γ is in the outer boundary, so harmonic densities are positive there).
(M2) if X is on the side of z and |z−X| ≤ c_61d: Z hits X before it jumps or leaves B(X,2|z−X|) with probability ≥ ¼. (Brownian motion with a time change; expected time ≤ C|z−X|²/d, jump rate ≤ 2/d.)
(M3) near a vertex v, κ = κ(v), d ≤ r_1/4: d·J(z,{|w−v| ≥ s}) ≍ (d/s)^κ for 2d ≤ s ≤ r_1/4, and ≤ C(d/s)^κ for all s ≥ 2d; d·J(z,{|w−v| ≤ s}) ≍ (s/d)^κ for ς ≤ s ≤ d/2, also for the part {s/2 ≤ |w−v| ≤ s}. Likewise μ_v({|w−v| ≥ s}) ≍ (ϱ°/s)^κ for 2ϱ° ≤ s ≤ r_1/4.
(M4) σ ∈ (0,σ_0]: the function |w−v|^σ satisfies A(|·−v|^σ)(z) ≤ −cσd^{σ−1} for |z−v| = d ≤ r_1/4.
*Proof of (M4).* Let L(w) = log(|w−v|/d). e^{σL}−1 ≤ σL+σ²L²(1+e^{σL}). By Claim 2 with X = v, Af_v(z) ≤ −c/d; by (M3) ∫L²(1+e^{σL})J dw ≤ C/d for σ ≤ κ_0/2; the diffusion part of |·−v|^σ is εd·σ(σ−1)d^{σ−2} = d^σ(σ·εd f_v''(z)+σ²ε/d). Add. ∎

**C3. Hitting estimates.** T_X = hitting time of X. X is a node below.
**Lemma 1.** There are Λ ≥ 2, p_0 > 0 (depending on Γ) with P_z(Z hits X before it leaves B(X,Λ|z−X|)) ≥ p_0 for all z ∈ Γ', z ≠ X.
*Proof.* Let ρ = |z−X|, v the nearest vertex of X, t = |X−v|. If z is on the side of X and ρ ≤ c_61d(z), use (M2). Otherwise let first ρ ≤ c_62r_1; for these ρ we find a constant Λ_1 in place of Λ, and then c_62 = c_62(Λ_1) is chosen so small that everything takes place in B(v,r_1/4). We have t ≤ Cρ and |z−v| ≤ Cρ, since there are no cusps.
(a) t = 0. By (M4) (landing in 𝒪_v and moving to v only decreases the function; a move to another v' changes it by ≤ Cς, which is absorbed) |Z−v|^σ is a supermartingale up to T_v and the exit from B(v,Λ_1ρ); so the exit happens first with probability ≤ Λ_1^{−σ} ≤ ½.
(b) t > 0, |z−v| > 2t. By (M4) Z reaches {|w−v| ≤ 2t} before it leaves B(v,M|z−v|) with probability ≥ 1−M^{−σ}. It enters at |w−v| = 2t or by a jump, and then by (M3) with probability ≥ c in W := {t/2 ≤ |w−v| ≤ 2t}.
(c) t > 0, |z−v| < t/2 (also z = v). Z leaves {|w−v| < t/2} almost surely. It leaves at |w−v| = t/2, or by a jump from some z' ∈ Γ'∖V or from v; as ϱ° ≤ t/2, (M3) shows that it lands in W with probability ≥ c.
(d) From W: by (M1) Z jumps into B(X,½c_61t) with probability ≥ c, and then hits X by (M2) with probability ≥ ¼, all this in B(X,Ct).
If ρ > c_62r_1: let Λ := max(Λ_1, 2diam(Γ)/(c_62r_1)); then there is no exit. Z reaches almost surely a point w with d(w) ≥ c_60, or hits X before (all moves from smaller scales upwards have probabilities bounded below for fixed n). From there (M1) leads with probability ≥ c to a point at distance ≤ c_62r_1/2 from X, and the first part applies. ∎

**Lemma 2.** There are C, σ_1 > 0 such that for all z ∈ Γ', ρ' > 0: P_z(sup_{s<T_X}|Z_s−X| ≥ ρ') ≤ C(|z−X|/ρ')^{σ_1}.
*Proof.* Let ρ_0 = |z−X|, τ the exit time from B(X,Λρ_0). *Overshoot:* P_z(τ < T_X, |Z_τ−X| ≥ Mρ_0) ≤ CM^{−κ_0} for M > Λ. If d(X) ≥ 4Λρ_0, a jump before τ∧T_X has probability ≤ C(ρ_0/d(X))², and it leads to a distance ≥ Mρ_0 with conditional probability ≤ C min(1,(d(X)/(Mρ_0))^{κ_0}); the product is ≤ CM^{−κ_0}. If d(X) < 4Λρ_0, then every z' ∈ B(X,Λρ_0) has d(z') ≤ 5Λρ_0, and by (M3) the conditional probability to jump to a distance ≥ Mρ_0, given that the jump leads out of B(X,Λρ_0), is ≤ CM^{−κ_0}, also from z' = v (for ρ_0 ≥ cr_1 this is trivial). So with Lemma 1: E_z[(|Z_τ−X|/ρ_0)^{σ_1}; τ < T_X] ≤ 1−p_0+Cσ_1 ≤ 1−p_0/2 for small σ_1. Iterate: if ρ_i is the distance at the start of the i-th stage, ΣE[ρ_i^{σ_1}; stage i is reached] ≤ Cρ_0^{σ_1}, and before the end of stage i the distance is ≤ Λρ_i. ∎

**Corollary.** For nonempty R ⊂ {nodes}: T_R < ∞ a.s. For a node X, ρ_X := dist(X,R), Y_R := Z_{T_R}:
(C2) a_R(z) := E_z log|Y_R−X| ≤ log(|z−X|+ρ_X)+C_22 for X ∉ R, z ∈ Γ'.
*Proof.* Let Y_1 ∈ R, |Y_1−X| = ρ_X. By Lemma 2 for Y_1, P_z(|Y_R−Y_1| ≥ M(|z−X|+ρ_X)) ≤ CM^{−σ_1}. ∎
**Arrivals at V, superharmonicity.** From v ∈ V the process hits R before it returns to V with probability ≥ n^{−a_3}, a_3 = Ca_1: go up from the scale ϱ° by jumps (M1) that double the scale, then down to the scale of a point of R, and use (M2) (or (a) in Lemma 1); these are ≤ C log n moves. So the expected number of arrivals at V before T_R is ≤ 2n^{a_3} from every starting point; a_3 does not depend on a_2. For a node X let σ ≤ T_R be a stopping time such that Z stays outside an open neighbourhood of X before σ. By Dynkin's formula, Claim 2 and C1, if a_2 is large,
(C3) E_z f_X(Z_σ) ≤ f_X(z) − E_z∫_0^σ(−Af_X)(Z_s)1{Z_s ∉ V}ds + n^{−3}.
(Each move of a point of 𝒪_{v'} to v' costs ≤ 4ς/ς_1, and 2n^{a_3}·4ς/ς_1 ≤ n^{−3}. At v: ∫f_X dμ_v ≤ f_X(v).)

**C4. The scheme.** (Fixed base point and backward time as in Andrievskii–Nazarov; the set R of reference points is new.) Let Z_0 = z_0 = x_k, 𝒩 = {x_j : k < j ≤ n}. For X ∈ 𝒩∖R put r_X := |X−z_0|, ρ_X := dist(X,R),
u_X(R) := E_{z_0} log|Y_R−X| − log r_X.
R_n := {x_n}. For m = n−1, …, k+1 and X = x_m: **R_m := R_{m+1}∪{X} if u_X(R_{m+1}) > n^{−2}, and R_m := R_{m+1} otherwise.** Let 𝓔_m := E_{z_0}D(m,Y_{R_m}). Then 𝓔_n = D(n,x_n) and 𝓔_{k+1} ≤ log(1/τ)+1.
*X not added:* D(m+1,y) = D(m,y)+log|y−X|−log r_X, so 𝓔_{m+1} = 𝓔_m+u_X(R_{m+1}) ≤ 𝓔_m+n^{−2}.
*X added:* let R = R_{m+1}, Y = Y_R, Y' = Y_{R∪{X}}. On {T_R < T_X}: Y' = Y, and D(m+1,Y) = D(m,Y')+log(|Y−X|/r_X). On {T_X < T_R}: Y' = X; the Leja property log|w_m(X)| ≥ log|w_m(Y)|−log(1/τ)−1 means D(m,Y) ≤ D(m,X)+log(r_X/|Y−z_0|)+log(1/τ)+1, so D(m+1,Y) ≤ D(m,Y')+log(|Y−X|/|Y−z_0|)+log(1/τ)+1. Hence 𝓔_{m+1} ≤ 𝓔_m+cost(X), where
(C4) cost(X) := E[log(|Y−X|/r_X); T_R < T_X] + E[log(|Y−X|/|Y−z_0|); T_X < T_R] + C_τP(T_X < T_R)
 = u_X(R) + E[log(r_X/|Y−z_0|); T_X < T_R] + C_τP(T_X < T_R), C_τ = log(1/τ)+1.
So (C1) follows from
(C5) Σ cost(X) over all added X is ≤ C log n.

**Lemma 3.** cost(X) ≤ C for every added X.
*Proof.* First term: by Lemma 2 for the target X, P(sup_{s<T_X}|Z_s−X| ≥ Mr_X) ≤ CM^{−σ_1}. Second term: |Y−X|/|Y−z_0| ≤ 1+r_X/t_0 with t_0 := dist(z_0,R) = |Y_0−z_0|, Y_0 ∈ R. If t_0 > r_X/8, it is ≤ log 9. If t_0 ≤ r_X/8, then on {T_X < T_R} Z has the distance ≥ r_X/2 from Y_0 before T_{Y_0}, and P(T_X < T_R) ≤ C(t_0/r_X)^{σ_1} by Lemma 2 for the target Y_0; so the term is ≤ C(t_0/r_X)^{σ_1}log(1+r_X/t_0) ≤ C. ∎

**Three types of added nodes.** Let λ ∈ (0,1) be a small constant (chosen in C5).
(α) ρ_X > λr_X. Two such nodes with r_X, r_{X'} ∈ [2^i,2^{i+1}) have distance > λ2^i (the later one is far from the earlier one, which is in R). So there are ≤ C for each i, and ≤ C log n in total.
(β) ρ_X > λd(X). For each v ∈ V and each i there are ≤ C such nodes with nearest vertex v and d(X) ∈ [2^i,2^{i+1}), by the same reason; moreover d(X) = 0 or d(X) ≥ ς_1. Again ≤ C log n in total.
(γ) ρ_X ≤ λ min(r_X,d(X)).
By Lemma 3 the types (α), (β) contribute ≤ C log n to (C5). It remains to treat (γ).

**C5. Gaps.** Let X ∈ 𝒩∖R be of type (γ), d = d(X), ρ = ρ_X ≤ λmin(r_X,d), S its side. The nearest point Y_1 of R lies on S. Use the coordinate w ∈ ℝ on S near X with X = 0 and Y_1 = −ρ; let s_X ∈ (0,∞] be the distance from X to the next point of R on the other side of X (in S).
(L3) *Landing density.* If I ∋ X is an interval of S, |I| ≤ λ_1d (λ_1 small), and Z jumps from a point z ∉ I (or from z ∈ V) into I, then the density h of the landing point, given that it is in I, satisfies 1/(C_70|I|) ≤ h ≤ C_70/|I|.
*Proof.* J is between ½J_A and (3/2)J_A. For |z−X| ≤ ½c_13d(z) the density of J_A on I is between c/d(z)² and C/d(z)² by B4, B9. Otherwise dist(z,I) ≥ cd, J_A(F) is an average of m_ϱ(F) ∈ [ω_z^{E_ϱ}(F),4ω_z^{E_ϱ}(F)] by (S2), and the density of ω_z^{E_ϱ} is the normal derivative of a positive harmonic function that vanishes on S∩B(X,cd); so it varies on I by a bounded factor. The same for μ_v. ∎

**Lemma 4 (unbalanced gaps).** There is λ' ∈ (0,1) such that, if λ ≤ λ'λ_1, then s_X ≥ ρ/λ' implies u_X(R) ≤ n^{−3}. So such X are not added.
*Proof.* Let s := ρ/(2λ'). Then 2s ≤ min(s_X,λ_1d,r_X). So (−ρ,2s) contains neither z_0 nor points of R. Let σ be the first time when Z is in I' := (−ρ,s]. Z enters I' at s, or by a jump, but not through −ρ = Y_1 ∈ R. By (C3) and the strong Markov property, with u(w) := a_R(w)−log|w|,
u_X(R) ≤ E[u(Z_σ); σ < T_R]+n^{−3}.
*Bound for u on I'.* From w ∈ I' the diffusion reaches 2s before −ρ with probability (w+ρ)/(2s+ρ), and Z jumps before it leaves (−ρ,2s) with probability ≤ C(w+ρ)s/d² (expected exit time (w+ρ)(2s−w)/(2εd), jump rate ≤ 2/d). By (C2) a_R(2s) ≤ log s+C, and the mean of a_R after a jump is ≤ log d+C by (B9). Let 𝓛_0 := log(s/ρ) = log(1/2λ'). As s/d ≤ λ_1 is small and (s/d)²log(d/s) ≤ 1:
a_R(w) ≤ log ρ + 0.55·((w+ρ)/s)𝓛_0 + C (w ∈ I').
For w = xs this gives u(w) ≤ −(1−0.55x)𝓛_0 − log x + C (we use (ρ/s)𝓛_0 ≤ 1). Hence u(s) ≤ −¼𝓛_0+C; u(w) ≤ −½𝓛_0+C for s/8 ≤ w ≤ s/4; and u(w) ≤ C+log⁺(ρ/|w|) on I': for |w| ≤ ρ this is clear; for w ≥ ρ and x ≥ e^{−𝓛_0/4} we have −(1−0.55x)𝓛_0−log x ≤ 0; for w ≥ ρ and x < e^{−𝓛_0/4} we have x𝓛_0 ≤ C and u(w) ≤ −log(w/ρ)+C ≤ C.
If Z enters at s, u(Z_σ) < 0 for small λ'. If it enters by a jump, (L3) gives for the conditional mean of u(Z_σ) the bound C_70·C−(1/(16C_70))(½𝓛_0−C) < 0 for small λ'. So E[u(Z_σ);σ<T_R] ≤ 0. ∎

λ' is now fixed, and λ is chosen with λ ≤ λ'λ_1/8. So an added X of type (γ) is *balanced*: s_X < ρ/λ'. Its gap I_X := (Y_1,Y_2), Y_2 the next point of R, has length |I_X| ≤ 2ρ/λ' ≤ λ_1d/4, and z_0 ∉ I_X because r_X ≥ ρ/λ > |I_X|. Put η_X := |I_X|/d(X) ≤ 1.

**Lemma 5 (balanced gaps).** Let X ∈ 𝒩∖R be balanced of type (γ), B⁺ := B(X,c_1d(X)) (so B⁺∩Γ ⊂ S, and I_X ⊂ B⁺ if λ_1 ≤ c_1), σ⁺ := time of the first jump of Z into B⁺, π_X := P(σ⁺ < T_R), and let σ be the entrance time into I_X. Then
(C6) u_X(R) ≤ C π_Xη_X − E∫_0^{σ⁺∧T_R}(−Af_X)(Z_s)1{Z_s∉V}ds + n^{−3}, and cost(X) ≤ C π_X^{1/2}η_X + n^{−3}.
*Proof.* Z enters I_X only by a jump, since the ends of I_X are in R and z_0 ∉ I_X; so σ ≥ σ⁺. Let q := P(σ < T_R).
*q ≤ Cπ_Xη_X.* Let N⁺ be the number of jumps into B⁺ before T_R. From a point of B⁺ the process makes with probability ≥ c at most one further jump into B⁺ before it hits Y_1 (by (M1), (M2); |Y_1−X| ≤ λd). So E N⁺ ≤ Cπ_X. A jump into B⁺ leads into I_X with conditional probability ≤ Cη_X: J(z,I_X) ≤ Cη_XJ(z,B⁺) follows as in the proof of (L3) (if |z−X| ≤ ½c_13d(z), then J(z,I_X) ≤ C|I_X|/d(z)² and J(z,B⁺) ≥ c/d(z); otherwise compare I_X with an interval of length λ_1d(X) around X), and the same for μ_v. Hence q ≤ E N⁺·Cη_X.
*First inequality.* For w ∈ I_X, u(w) := a_R(w)−log|w−X| ≤ C+log⁺(ρ/|w−X|) by (C2), and by (L3) the conditional mean of u(Z_σ) is ≤ C. With (C3): u_X(R) ≤ Cq − E∫_0^{σ∧T_R}(−Af_X)1{∉V}ds+n^{−3}.
*Second inequality.* {T_X < T_R} ⊂ {σ < T_R}. So by (C4) cost(X) ≤ Cq+n^{−3}+q·log⁺(r_X/t_0), t_0 = dist(z_0,R) = |z_0−Y_0|. If t_0 ≤ r_X/8, then π_X ≤ C(t_0/r_X)^{σ_1}: for r_X ≥ ½d(X) a jump into B⁺ leads to a distance ≥ r_X/2 from z_0, and Lemma 2 for the target Y_0 applies; for r_X < ½d(X) we have d(z_0) ≍ d(X), and the first jump, if it occurs before T_{Y_0}, leads with probability ≥ c to a distance ≥ cd(X) ≥ cr_X from Y_0, so again P(a jump occurs before T_{Y_0}) ≤ C(t_0/d(X))^{σ_1}. Hence π_X^{1/2}log⁺(r_X/t_0) ≤ C, and q·log⁺(r_X/t_0) ≤ Cπ_X^{1/2}η_X. ∎

**C6. Gain and visits.** For X as in Lemma 5 let gain⁺ := E∫_0^{σ⁺∧T_R}(−Af_X)(Z_s)1{Z_s∉V}ds, and ζ(z) := min(1,d(z)/|z−X|).
**Lemma 6.** There are c' > 0, C, depending on Γ and p, with π_X ≤ Cθ^{−p}gain⁺+Cθ^{c'}+Cn^{−c'} for all θ ∈ (0,1].
*Proof.* We may assume θ ≤ θ_0 (small). For v' ∈ V let t' = |X−v'| ≥ ς_1, κ' = κ(v'), T' := c·min(t',r_1) ≍ t'.
*(i) A subharmonic function.* For s' < κ' close to κ' let ψ(w) := min(1,|w−v'|/T')^{s'}. There is c_50 > 0 such that for z ∈ Γ'∖V, |z−v'| = d ≤ H := c_50T', the generator of Z satisfies 𝒜ψ(z) ≥ (c/d)(d/T')^{s'}. Indeed, by the lower density bound (B5) the jumps to {2d ≤ |w−v'| ≤ T'} contribute at least
T'^{−s'}(c/d)∫_{2d}^{T'}(r^{s'}−d^{s'})(d/r)^{κ'}dr/r ≥ (d/T')^{s'}(1/d)[c/(κ'−s')−C],
if (d/T')^{κ'−s'} ≤ ¼; all other jumps and the diffusion contribute at least −C(1/d)(d/T')^{s'}. Choose first s', then c_50. At v': ∫ψdμ_{v'} ≥ c(ϱ°/T')^{s'} by (M3), and the moves from distance ς to v' cost only (ς/T')^{s'}, which is much smaller. As 0 ≤ ψ ≤ 1, we get for the time and the arrivals at v' until Z leaves {|w−v'| ≤ H}:
(C7) E[∫(1/d)(d/T')^{s'}ds + #{arrivals at v'}·(ϱ°/T')^{s'}] ≤ C from every starting point.
*(ii) Number of excursions.* From every w ∈ Γ' with |w−v'| ≥ H, Z jumps into B⁺ before it enters {|·−v'| ≤ H/2} with probability ≥ c. This follows from the moves in the proof of Lemma 1: a bounded number of jumps (M1), a descent by (M4) from larger scales to the scale d(X) at the nearest vertex of X, where Z lands in {½d(X) ≤ |·−v| ≤ 2d(X)} with probability ≥ c by (M3), and a jump (M1) into B⁺. (If v' is the nearest vertex of X, then H ≤ c_50 d(X); otherwise |X−v'| ≥ c and these moves stay away from v'.) So the expected number of passages from {|·−v'| ≤ H/2} to {|·−v'| > H} before σ⁺ is ≤ C, and (C7) holds with another C for the total time spent in {|·−v'| ≤ H/2} before σ⁺.
*(iii) End.* By definition π_X ≤ E∫_0^{σ⁺∧T_R}J(Z_s,B⁺)1{∉V}ds+Σ_{v'}E#{arrivals at v' before σ⁺}μ_{v'}(B⁺).
If ζ(z) > θ: J(z,B⁺) ≤ 1/d(z) ≤ θ^{−p}ζ^p/d(z) ≤ −Cθ^{−p}Af_X(z) by Claim 2.
If ζ(z) ≤ θ, then for the nearest vertex v' of z: d = d(z) ≤ 2θt' ≤ H/2, and by (M3) J(z,B⁺) ≤ (C/d)(d/t')^{κ'} ≤ Cθ^{κ'−s'}(1/d)(d/T')^{s'}.
At v': μ_{v'}(B⁺) ≤ C(ϱ°/t')^{κ'} ≤ C(ϱ°/ς_1)^{κ'−s'}(ϱ°/T')^{s'} = Cn^{−(κ'−s')}(ϱ°/T')^{s'}.
With (C7) and (ii) the lemma follows, c' := min_{v'}(κ'−s'). ∎

**C7. End of the proof of Claim 1.** Let X be added and of type (γ). By Lemma 4 it is balanced. As u_X(R) > n^{−2}, (C6) gives gain⁺ ≤ Cπ_Xη_X. Insert this in Lemma 6 with θ := (Kη_X)^{1/p}, K a large constant (if Kη_X ≥ 1, use π_X ≤ 1): the first term is ≤ ½π_X, so
(C8) π_X ≤ C(η_X^{c'/p}+n^{−c'}), cost(X) ≤ Cη_X(η_X^{c_2}+n^{−c_2})+n^{−3}, c_2 := c'/(2p).
*Counting.* Fix a side S, one of its end points v, and integers l, i. Let 𝒳 be the set of the added X of type (γ) on S with nearest vertex v, d(X) ∈ [2^l,2^{l+1}), η_X ∈ (2^{−i−1},2^{−i}]. When X is added, I_X is a component of S∖R, and X divides it into two parts of length ≤ (1−λ'/2)|I_X|, since ρ_X ≥ ½λ'|I_X|. So for X, X' ∈ 𝒳, X' added later, I_{X'} is disjoint from I_X or contained in one of these parts. All |I_X|, X ∈ 𝒳, agree up to a factor 4; hence every point lies in ≤ C of these gaps, Σ_{𝒳}|I_X| ≤ C2^l and Σ_{𝒳}η_X ≤ C. By (C8) the cost of 𝒳 is ≤ C(2^{−c_2i}+n^{−c_2})+n^{−3}#𝒳.
Here ς_1 ≤ d(X), so there are ≤ C log n values of l, and |I_X| ≥ δ_n/2, so i ≤ C log n. The sum over i, l, S, v is ≤ C log n·(C+C log n·n^{−c_2})+n^{−2} ≤ C log n. With C4 this proves (C5), so (C1), and Claim 1. ∎ **Claim 1: PROVED** (level 1).

**Order of the constants.** Γ, p → r_1, c_1, κ(v) → ϱ_* (B4), a, ε, c_16 (B8) → Λ, p_0, σ_1 (C3) → λ_1, then λ', then λ (C5) → s', c_50, c' (C6). None of them depends on n, k, K, τ. K and τ enter only through the separation δ_n = c_0n^{−1/β}, C_τ and the reduction C0(2). For given n: a_1 (from δ_n), then a_3, then a_2.

**Where the hypotheses are used.** Every point of Γ lies on ∂Ω: the gap at z opens to Ω (B1), 𝒜_Ω(v) ≠ ∅ (B8), positive jump densities on all of Γ (M1). No cusps: c_1 > 0, sectors with α ∈ (0,2π] (B6), Lemma 1. K may be any compact set with Hölder continuous g_K; only x_j ∈ K∩Γ is needed, not K ⊂ Γ.

## D. Result
| Claim | Verdict | Level |
|---|---|---|
| 1: Λ_n ≤ Cn^C, \|w_n'(x_k)\| ≥ n^{−C}max_K\|w_n\| for τ-Leja sequences in Γ | PROVED (Section C) | 1 |
| 2: the operator A, for every p > max(2, π/α) | PROVED (Section B), statement unchanged; the total mass is even exactly 1/d(z) | 1 |
| 3: max_K\|w_n\| ≤ exp(C log²n)cap(K)^n | PROVED (Section A), for every K with Hölder continuous g_K | 1 |

No statement was changed, no level 2 information was used. The constants are not explicit.

**Main ideas.** Claim 2: exact formula (B2) for a gap in Γ around z, averaged over the size of the gap; then a small signed perturbation, built from cut-off functions, moves a part of the gain near z to the far X. Claim 1: base point x_k fixed, backward in time, a set R of reference nodes and the jump diffusion generated by A, stopped on R; a node is added to R only if it would cost something. The number of added nodes is not O(log n), but their total cost is.

**What a second reader should check first.** (1) B4: positivity of J_A near z (a > 1 is needed in B3, the average over ϱ in B4). (2) B8: h ≤ C and Σ2^{(p_0−p)i} < ∞; this is where p > π/α for all angles is used. (3) C4: a node X that is added changes 𝓔 by cost(X) only. (4) Lemma 4: unbalanced gaps cost nothing. (5) Lemma 6 with C7: a direct jump from a small scale at a vertex into a fine net gives a loss without gain; (C8) shows that this is rare enough. (6) C1: order a_1, a_3, a_2.

**Not checked by a second method.** Numerical tests are only sanity checks: (B2) in the slit plane (8 digits), and Claim 1 for the boundary of an L-shaped hexagon, n ≤ 400, τ = 1, 0.5, 0.1: log(max_K|w_n|/min_k|w_n'(x_k)|)/log n stays below 1.
**Quoted.** Andrievskii–Nazarov, arXiv:2111.04607, Lemma 1 (separation); Pommerenke 1979 (capacity density of uniformly perfect sets; the Hölder continuity of g_K follows by the usual iteration over scales); standard facts on planar Brownian motion, harmonic measure in sectors, one-dimensional diffusions.
