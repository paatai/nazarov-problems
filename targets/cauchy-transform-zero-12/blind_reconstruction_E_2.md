Curated by Paata Ivanisvili

# N054, two isolated ends (Theorems E1, E2, Proposition 11 (a)): blind reconstruction 2

Started: 30 December 2026, 08:08 PM PT. Input: EX/blind_inputs/N054_two_isolated_ends_blind_L1.md (md5 856679ed2aec20bcffa5c3780fe3a190), my own earlier reports n054_B1_blind_reconstruction.md and n054_C2a_blind_reconstruction.md, and the definitions of ends, branch and (N) that I know from file 2a (n054_C2_2a.md). *The version of the sheet in my checkout does not contain the Theorem 2 that the input file refers to (I searched it for its key words only); so I used the definitions in the input file and in file 2a.* None of the excluded files was opened.

**Verdict: Theorem E1, Theorem E2 and Proposition 11 (a) are PROVED as stated, level 1 (no hints).** No gap is known to me. The facts that are only quoted are listed in Section 7.

| Claim | Status | Level |
|---|---|---|
| Theorem E2 | PROVED (Section 1, uses E1) | 1 |
| Theorem E1 (a)–(d) | PROVED (Sections 2–5) | 1 |
| Proposition 11 (a) | PROVED (Section 6) | 1 |


## 0. Tests on simple surfaces and plan

**Tests (numerical, before the proofs).** X = sphere minus K, x_1 = 0, x_2 = ∞, q = the coordinate Z_0 of the plane (the flows play no role for E1). K = disc (3 cases), K = straight slit (3 cases). P, Q were computed as slit maps of the double cover.
1. p-p' is real, and p-p' = (1/2π)∫|(P-Q)_φ|² (8 digits). Example K = {|z-1| <= 1/2}: p = 0.16667, p' = -0.17864, c_* = 0.01197, R = 0.34531.
2. For all tried univalent maps f of X (the exterior map of K followed by w+t/w, |t| <= 1) c = f''(0)/2 lies in the disc. On a grid of 7200 values t with |t| = 1 the circle is reached only where f(K) is a slit on a ray from 0. This agrees with (c): the holes of P_θ are straight in the coordinate Z^{-1/2}.
3. With a = (P+Q)/2, b = (P-Q)/2: |b(x)-b(x')| <= |a(x)-a(x')| for all 8·10^6 pairs that were tried. The holes of a+λb have the area (π/2)R(1-|λ|²).
4. ∫U Δx_θ dA = 2πRe(κe^{-iθ}) for U = Re(e^{-iθ}/τ)+Re(κτ) (used for (v)).

(The test programs are not stored in the shared folder, because only this file may be written.)

**Plan.** 
- *E2 from E1:* C(ν_Z)(0) = -m c(Z). So (i) says that 0 is in the disc of E1; (ii)–(iv) are the same inequality; the supremum in (v) is 2πRe(e^{-2iθ}p_θ).
- *E1, existence of P, Q:* Dirichlet principle in OO; the conjugate function exists because the divergence free field can be pushed to the plane by one embedding.
- *E1, P is an embedding:* the natural boundary condition for w = f∘P says that the image measure P_*(|P_φ|²) is invariant under horizontal translations; near ∞ it is dA, so it is dA everywhere.
- *E1, a+λb for |λ| < 1:* this follows from |Δb| <= |Δa|. If this fails for some pairs, then along orbits |Δb/Δa| crosses 1, so P_θ(x) = P_θ(x') for some θ; the integral over all pairs of the number of such coincidences is 0, because every P_θ is injective.
- *E1, the disc:* area inequality (Grötzsch) for Re(e^{-iθ}Z^{-1/2}).
- *Prop. 11 (a):* a computation with L(z) = z/(1+c_1z).

## 1. Theorem E2, with E1 assumed (E1 is proved in Sections 2–5)

**Notation.** ' = derivative along φ. P_θ = ½(P+Q)+½e^{2iθ}(P-Q) = 1/τ+p_θτ+O(τ³), p_θ = ½(p+p')+½e^{2iθ}(p-p'). For Z ∈ EMB: h := Z^{-1/2} = 1/τ+a_1τ+O(τ³) on X^; from Z = h^{-2} = τ²-2a_1τ⁴+… we get **c(Z) = -2a_1**. V_+ is chosen such that ε = 1 on V_+, m = the residue there. Two elements of EMB that differ by a Möbius map are equal (the map fixes 0 and ∞ and has the derivative 1 at 0).

**Lemma 1.1 (balance at an isolated end).** *Let Z be an embedding, Z = z_1+α(q+cq²+O(q³)) at x_1, z_1 ∈ ℂ, α ≠ 0. Then C(ν_Z)(z_1) = -mc/α.*
*Proof.* On V_+ q' = q/m, so Z' = (α/m)q(1+2cq+O(q²)) and 𝒞ν_Z(Z) = 1/Z' = (m/αq)(1-2cq+O(q²)). With z = Z, z-z_1 = αq(1+cq+…), this is
 𝒞ν_Z(z) = m/(z-z_1)·(1-cq+O(q²)) = m/(z-z_1)-mc/α+O(|z-z_1|) for a.e. z near z_1.
On the other hand z_1 is an isolated point of supp ν_Z with the mass m, so near z_1 𝒞ν_Z(z) = m/(z-z_1)+∫_{w≠z_1}dν_Z(w)/(z-w), and the last integral is holomorphic near z_1 with the value C(ν_Z)(z_1) at z_1. ∎
So for Z ∈ EMB: **C(ν_Z)(0) = -m c(Z)**.

**1.2. (i) ⇔ (ii) ⇔ (iii) ⇔ (iv).** *(i) ⇔ 0 ∈ {|c-c_*| <= R}.* Let ν be as in (i), Y its embedding. The atoms of ν are the end points in ℂ; so Y(x_1) ∈ ℂ and Y(x_2) = ∞. Y = z_1+αZ with Z ∈ EMB, and by Lemma 1.1 C(ν)(z_1) = 0 means c(Z) = 0. By E1(a) 0 lies in the disc. Conversely, if 0 lies in the disc, E1(a) gives Z ∈ EMB with c(Z) = 0. ν_Z has the only atom 0, it satisfies C(ν_Z) = 0 off its atoms, and C(ν_Z)(0) = 0. So it is a solution, and ν_Z(ℂ) = -(residue of x_2) ≠ 0.
*(ii):* 0 lies in the disc iff |c_*| <= R, and c_* = -(p+p'), R = p-p'.
*(iii):* as p-p' is real and >= 0, (ii) means |p+p'|² <= |p-p'|², that is 4Re(p·conj(p')) <= 0.
*(iv):* C(ν_Z)(0)/m = -c(Z) lies in the disc with the centre c_*-c(Z) and the radius R iff |c_*| <= R; this does not depend on Z. If f = Z̃∘Z^{-1}, Z̃ ∈ EMB, then Z̃ = Z+f_2Z²+… with f_2 = f''(0)/2, so f_2 = c(Z̃)-c(Z). By E1(a) these numbers fill the disc with the centre c_*-c(Z) and the radius R.

**1.3. (ii) ⇔ (v).** On the disc around x_1 an odd w has the mean 0 on circles |τ| = const, so ∫w²dA(τ) <= CD(w) there. OO with D(w)^{1/2} is a Hilbert space (Lemma 2.1). So there is exactly one w_θ ∈ OO with ∫_{X^}grad w_θ·grad w = ∫wΔ_θdA(τ) for all w ∈ OO, and
 sup_w{2∫wΔ_θdA-D(w)} = D(w_θ) = ∫w_θΔ_θdA.
Hence (v) says: ∫(x_θ+w_θ)Δ_θdA >= 0 for all θ. Put U_θ := x_θ+w_θ. For w ∈ OO that vanish near x_1, ∫grad x_θ·grad w = -∫wΔ_θdA, so ∫grad U_θ·grad w = 0. By the uniqueness in E1(b) (see 2.4) U_θ = Re(e^{-iθ}P_θ), because Re(e^{-iθ}P_θ) = cosθ Re P+sinθ Im Q has the same property and the same singular part Re(e^{-iθ}/τ). So w_θ = Re(e^{-iθ}p_θτ)+O(|τ|³) near x_1. Green's formula on {r < |τ|} (U_θ is harmonic there, x_θ has compact support) and r → 0 give
(1.1) ∫U_θΔ_θdA = -∮_{|τ|=r}(w_θ∂_rx_θ-x_θ∂_rw_θ)r dα = 2∮Re(e^{-iθ}p_θe^{iα})Re(e^{-iθ}e^{-iα})dα+o(1) = 2πRe(e^{-2iθ}p_θ) = π{Re(e^{-2iθ}(p+p'))+(p-p')}.
This is >= 0 for all θ ∈ [0,π) if and only if |p+p'| <= p-p'. ∎

**1.4. The number of balanced embeddings.** Every balanced embedding with x_2 at ∞ is equivalent (by an affine map) to exactly one Z ∈ EMB, and c(Z) = 0 (1.2).
*Equality in (ii):* |0-c_*| = R, so by E1(c) (for R = 0 by E1(d)) there is exactly one Z ∈ EMB with c(Z) = 0. So the balanced embedding is unique up to equivalence.
*Strict inequality:* R > 0, and c_*-λ_0R = 0 for some |λ_0| < 1. By E1(c) h_0 := P_{(λ_0)} := ½(P+Q)+½λ_0(P-Q) gives h_0^{-2} ∈ EMB with c = 0. The set E := ℂ∖h_0(X^) is symmetric, E = -E, and by (4.3) below **|E| = ½πR(1-|λ_0|²) > 0**; E is bounded, because h_0 maps a neighbourhood of x_1 onto a neighbourhood of ∞.
*Quasiconformal deformations.* Let κ be a bounded measurable function, κ = 0 off E, κ(-z) = κ(z), ‖κ‖_∞ < 1, and let f_κ be the homeomorphic solution of f_{z̄} = κf_z on ℂ with f_κ(z) = z+o(1) at ∞ (measurable Riemann mapping theorem). By uniqueness f_κ is odd, and near ∞
 f_κ(z) = z+A_1(κ)/z+A_3(κ)/z³+…, A_1 = (1/π)∫(f_κ)_{z̄}dA, A_3 = (1/π)∫z²(f_κ)_{z̄}dA.
*(1) h := f_κ∘h_0 gives h^{-2} ∈ EMB.* f_κ ∈ W^{1,2}_loc is a uniform and W^{1,2}_loc limit of smooth functions f_n; by (E2) for h_0 the derivatives of f_n∘h_0 converge in L² on sets on which h_0 is bounded. So h is absolutely continuous along a.e. orbit with h' = (f_κ)_z(h_0)h_0'+(f_κ)_{z̄}(h_0)conj(h_0') = (f_κ)_z(h_0)h_0', since (f_κ)_{z̄} = 0 a.e. on h_0(X^); in the same way h_ψ = ih'. Further ∫g(h)|h'|²dm <= ∫_{h_0(X^)}g(f_κ)|(f_κ)_z|²dA = ∫_{h_0(X^)}g(f_κ)J_{f_κ}dA <= ∫g dA for g >= 0, and {h = z} = {h_0 = f_κ^{-1}(z)} is a null set. h → f_κ(0) = 0 at x_2, and h = 1/τ+(a_1(h_0)+A_1(κ))τ+O(τ³). (See 2.2 for the passage from h to h^{-2}.)
*(2) Many κ with A_1(κ) = 0.* As ‖κ‖_∞ → 0, (f_κ)_z → 1 in L²_loc, so A_1(κ) = (1/π)∫κdA+O(‖κ‖²), A_3(κ) = (1/π)∫z²κdA+O(‖κ‖²). There are even bounded κ_1, κ_2, supported in E, for which the matrix (∫κ_jdA, ∫z²κ_jdA)_{j=1,2} is invertible; otherwise u+vz² = 0 a.e. on E for some (u,v) ≠ 0, which is false because |E| > 0. The map s ↦ (A_1,A_3)(s_1κ_1+s_2κ_2), s ∈ ℂ² near 0, is continuous, vanishes at 0 and has an invertible derivative at 0. By Brouwer's theorem its image contains a neighbourhood of 0. So for every small η ∈ ℂ there is κ with A_1(κ) = 0, A_3(κ) = η.
For these κ, f_κ∘h_0 = h_0+η/h_0³+O(τ⁵) = h_0+ητ³+O(τ⁵). So different η give different elements of EMB, all with c = 0, and they are inequivalent. There are uncountably many. **Theorem E2 is proved, given E1.** ∎

## 2. Preliminaries for E1, and P, Q (E1(b))

**2.1. Conventions.** m = lifted measure on X^ (so ∫_{X^}G dm = 2∫_XG for functions G on X), σ(x,t) = (x,-t). "Near x_1" = {|τ| < r}, X_r := X^∖{|τ| < r}. V^ = the disc around x_1. For holomorphic g and real w
(2.1) grad Re g·grad w = Re(g'(w_φ+iw_ψ)), grad Im g·grad w = Im(g'(w_φ+iw_ψ)), and (f∘g)_φ+i(f∘g)_ψ = 2f_{z̄}(g)conj(g') for f ∈ C¹(ℂ); hence grad Re g·grad(f∘g) = f_x(g)|g'|².
*Quoted facts on embeddings* (sheet; [L1] in my earlier work on file 2a): if Z is an embedding, then Z' ≠ 0 a.e., Z is injective on X∖(null set), and ∫_XG|Z'|² = ∫_{Z(X)}G∘Z^{-1}dA for G >= 0. 

**X^ is connected:** let S ⊂ X^ be invariant under the lifted flows. S∩σS and S∪σS come from invariant sets of X, so each of them is null or has a null complement. In the connected open disc V^ = σV^, S is null or full. If it is full, S∩σS is not null, so it is full. If it is null, S∪σS is not full, so it is null. ∎

**Lemma 2.1.** *OO with the scalar product ∫grad w·grad w̃ dm is a Hilbert space.*
*Proof.* D(w) = 0: w is constant on V^ and odd, so w = 0 on V^; {w = 0} is invariant, so w = 0. *Completeness:* let (w_n) be a Cauchy sequence. On V^, ∫w²dA(τ) <= CD(w) (mean 0 on circles), so w_n converges in L²(V^,dA(τ)). If w_n converges in measure on a set K of finite measure, then also on φ_sK and ψ_sK, because ∫_K|(w_n-w_k)(φ_sx)-(w_n-w_k)(x)|²dm <= s²D(w_n-w_k). So the largest set (a countable union of such K, up to null sets) is invariant and contains V^; it is X^. A subsequence converges a.e. to an odd w, the derivatives converge in L², and w(φ_sx)-w(x) = ∫_0^s lim(w_n)_φ(φ_ax)da for a.e. (x,s), the same for ψ. ∎

**Lemma 2.2 (from h to Z).** *(a) Let h be odd and holomorphic on X^, h = 1/τ+a_1τ+O(τ³) at x_1, and suppose*
(2.2) ∫_{X^}g(h)|h'|²dm <= ∫_ℂg dA for g >= 0, *and* m{h = z} = 0 for all z.
*Then Z = h^{-2} ∈ EMB, c(Z) = -2a_1. (b) Conversely h = Z^{-1/2} has these properties for Z ∈ EMB. In both cases h' ≠ 0 a.e., h is injective on X^∖(null set), and*
(2.3) ∫_{X^}k|h'|²dm = ∫_{h(X^)}k∘h^{-1}dA for k >= 0.
*Proof.* Put g_s(y) = g(y)+g(-y) and G(z) = g_s(z^{-1/2})/(4|z|³). As |Z'|² = 4|Z|³|h'|², ∫_{X^}g(h)|h'|²dm = ∫_Xg_s(h)|h'|² = ∫_XG(Z)|Z'|², and the substitution z = y^{-2} gives ∫_ℂG dA = ∫_ℂg dA. So (2.2) is (E2) for Z and conversely; (2.3) follows in the same way from the quoted facts (Z is injective, and h(x,-t) = -h(x,t) ≠ 0). It remains to show in (a) that Z(x_2) = ∞. Z is an embedding with Z(x_1) = 0; let z_2 be its end point at x_2. z_2 ≠ 0, since the end points of two ends are different. Let Z_0 ∈ EMB (it exists: move an embedding by a Möbius map). By my report 2a, 2.4, there are loops c(x) of the end x_2 that Z_0 and Z map to Jordan curves in arbitrarily small caps around ∞ and z_2, with these points inside. So Z_0 winds once around 0 along c(x), and the lift of c(x) to X^ leads from (x,t) to (x,-t). If z_2 ≠ ∞, then on this lift h² = 1/Z stays near 1/z_2 ≠ 0, so h stays near one of its two roots; but h changes its sign between the ends of the lift, a contradiction. ∎
By (2.2) and since h maps {|τ| < r} onto a neighbourhood of ∞, *h has a finite Dirichlet integral on X_r for every r > 0.*

**Lemma 2.3 (conjugate function).** *Let u be real and odd on X^, absolutely continuous along a.e. orbit, with finite Dirichlet integral on every X_r, and let ∫grad u·grad w dm = 0 for all w ∈ OO that vanish near x_1. Then there is an odd v with v_φ = -u_ψ, v_ψ = u_φ; so u+iv is holomorphic.*
*Proof.* Fix Z_0 ∈ EMB, h_0 = Z_0^{-1/2}. By (2.3) Φ(h_0(x)) := (u_φ-iu_ψ)(x)/h_0'(x), Φ := 0 off h_0(X^), is well defined a.e. in ℂ, and ∫_B|Φ|²dA = ∫_{h_0∈B}|grad u|²dm < ∞ for bounded B. Let f ∈ C_c^∞(ℂ) be real, w = f∘h_0; w vanishes near x_1. If f is odd, w ∈ OO and ∫grad u·grad w = 0; if f is even, this holds by symmetry under σ. By (2.1), (2.3)
 0 = ∫Re{(u_φ-iu_ψ)(w_φ+iw_ψ)}dm = ∫Re{Φ(h_0)·2f_{z̄}(h_0)}|h_0'|²dm = 2Re∫_ℂf_{z̄}Φ dA.
So Re ∂_{z̄}Φ = 0 as a distribution. This says that the real field (α,β) with α-iβ = -iΦ has curl 0. Hence there is a real ṽ ∈ W^{1,2}_loc(ℂ) with ṽ_x-iṽ_y = -iΦ. Φ is even, so we may take ṽ odd. Let ṽ_n → ṽ be smooth, in W^{1,2}_loc and a.e. By (2.1), (2.3) the derivatives (ṽ_n∘h_0)_φ+i(ṽ_n∘h_0)_ψ converge in L² on every set {h_0 ∈ B}, to (ṽ_x+iṽ_y)(h_0)conj(h_0') = conj(-i(u_φ-iu_ψ)) = -u_ψ+iu_φ. So v := ṽ∘h_0 is absolutely continuous along a.e. orbit, with v_φ = -u_ψ, v_ψ = u_φ. ∎
*(This is the only place where the planarity of X^ enters, through Z_0.)*

**2.4. The functions P_θ, P, Q.** Let θ ∈ ℝ, x_θ, Δ_θ as in (v). w ↦ ∫wΔ_θdA(τ) is a bounded functional on OO, so there is w_θ ∈ OO with ∫grad w_θ·grad w dm = ∫wΔ_θdA for all w ∈ OO. U_θ := x_θ+w_θ satisfies
(N) ∫grad U_θ·grad w dm = 0 for all w ∈ OO that vanish near x_1,
and by Weyl's lemma U_θ is harmonic in V^∖{x_1}, w_θ is harmonic near x_1. By Lemma 2.3 there is an odd holomorphic function e^{-iθ}P_θ with the real part U_θ; near x_1, P_θ = 1/τ+p_θτ+O(τ³) with some p_θ ∈ ℂ. It has a finite Dirichlet integral on every X_r. *Uniqueness:* let g be the difference of two odd holomorphic functions with these properties. w = Re(e^{-iθ}g) ∈ OO is O(|τ|) at x_1 and satisfies (N); insert w(1-χ(τ/r)) and let r → 0: D(w) = 0, so w = 0, g' = 0, and g = 0, since g is odd.
Put P := P_0, Q := P_{π/2} (Re(e^{-iπ/2}Q) = Im Q). As Re(e^{-iθ}{½(P+Q)+½e^{2iθ}(P-Q)}) = cosθ Re P+sinθ Im Q satisfies (N), the uniqueness gives **P_θ = ½(P+Q)+½e^{2iθ}(P-Q)**, p_θ = ½(p+p')+½e^{2iθ}(p-p').

**2.5. p-p' = (1/2π)∫|(P-Q)'|²dm.** Let w ∈ OO, w = Re(ητ)+O(|τ|³) at x_1. By (N) for a function that is w on X_r and vanishes near x_1, and Green's formula in {|τ| < r},
(2.4) ∫_{X_r}grad U_θ·grad w dm = -∮_{|τ|=r}w∂_rU_θ r dα = πRe(e^{-iθ}η)+O(r²).
Let g = P-Q = δτ+O(τ³), δ = p-p'; Re g has η = δ, Im g has η = -iδ. For θ = 0 and θ = π/2 (2.4) gives, up to O(r²),
 ∫_{X_r}grad Re P·grad Re g = πRe δ, ∫_{X_r}grad Re P·grad Im g = πIm δ, ∫_{X_r}grad Im Q·grad Re g = πIm δ, ∫_{X_r}grad Im Q·grad Im g = -πRe δ.
For holomorphic f_1, f_2: grad Re f_1·grad Re f_2 = grad Im f_1·grad Im f_2 and grad Re f_1·grad Im f_1 = 0. So the sum of the second and the third integral is 0: Im δ = 0. And ∫_{X_r}|g'|² = ∫grad Re P·grad Re g-∫grad Im Q·grad Im g = 2πRe δ+O(r²). For r → 0: p-p' is real and >= 0, and
(2.5) ∫_{X^}|(P-Q)'|²dm = 2π(p-p') = 2πR. **This proves E1(b)**, except for the relation to EMB (Sections 3, 4). ∎

## 3. E1(c) for |λ| = 1: P_θ gives an embedding

**Proposition 3.1.** *For every θ and every Borel g >= 0: ∫_{X^}g(P_θ)|P_θ'|²dm = ∫_ℂg dA. Moreover P_θ^{-2} ∈ EMB, with c = -2p_θ = c_*-Re^{2iθ}, where c_* = -(p+p'), R = p-p'.*
*Proof.* Let g_θ := e^{-iθ}P_θ = U_θ+iV_θ and let n be the image of the measure |g_θ'|²dm under g_θ, a locally finite measure on ℂ. Let f ∈ C_c^∞(ℂ) be real and odd. Then w = f∘g_θ is odd, vanishes near x_1, and D(w) = ∫|∇f|²(g_θ)|g_θ'|²dm < ∞. So (N) and (2.1) give
(3.1) 0 = ∫grad Re g_θ·grad(f∘g_θ)dm = ∫f_x(g_θ)|g_θ'|²dm = ∫_ℂf_x dn.
For even f, f_x is odd and (3.1) holds because n(-B) = n(B). So ∂_xn = 0 as a distribution: n is invariant under horizontal translations, n = dx⊗n_2(dy).
For a small r_0, g_θ maps {0 < |τ| < r_0} injectively onto a set that contains {|z| > R_0}, and |g_θ'|²dm to dA there. The rest n' of n, the image of |g_θ'|²1_{X_{r_0}}dm, has a finite mass. So for bounded intervals J, n_2(J) = n([x,x+1]×J) = |J|+n'([x,x+1]×J) → |J| for x → ∞. Hence n = dA. This is the first claim.
*Level sets.* Let B = {P_θ = z_0} and f_δ(z) = min{1, log⁺(1/|z-z_0|)/log(1/δ)}. By the first claim ∫|grad(f_δ∘P_θ)|²dm = ∫|∇f_δ|²dA = C/log(1/δ) → 0, while f_δ∘P_θ → 1_B boundedly. So 1_B is invariant under the flows. B is not of full measure, because P_θ is not constant near x_1; so B is a null set. Now Lemma 2.2(a) applies. ∎
*(So the slit maps cover almost every point of the plane exactly once.)* In particular P_θ' ≠ 0 a.e., P_θ is injective off a null set, and (2.3) holds for P_θ, for every θ.

## 4. E1(c) for |λ| < 1

Put a := ½(P+Q), b := ½(P-Q); so P_θ = a+e^{2iθ}b. For x, x' ∈ X^: Δa = a(x)-a(x'), Δb = b(x)-b(x'). As a'+e^{2iθ}b' = P_θ' ≠ 0 a.e. for each θ, (a',b') ≠ (0,0) a.e.

**Proposition 4.1.** *There is a null set N_* with |b(x)-b(x')| <= |a(x)-a(x')| for all x, x' ∈ X^∖N_*.*

*Step 1. The set 𝒵 = {(x,x') : |Δa| = |Δb|} is a null set for m⊗m.* Let x' be typical, 𝒵_{x'} its section. If Δa = Δb = 0, then P(x) = P(x'), which for a.e. x is false. Otherwise D := Δb/Δa is defined near x, is absolutely continuous along the orbits of x, and D_ψ = iD_φ. At a.e. point x of 𝒵_{x'} (a density point of 𝒵_{x'} on both orbits) the derivatives of |D|² vanish: Re(conj(D)D_φ) = 0 = Re(i conj(D)D_φ). So D_φ = 0, i.e. b'(x)Δa = a'(x)Δb. Hence a'(x) ≠ 0 and β(x) := b'(x)/a'(x) = Δb/Δa. The right side is symmetric in x, x'. By Fubini's theorem β(x) = Δb/Δa = β(x') for a.e. (x,x') ∈ 𝒵. So for a.e. x' the set 𝒵_{x'} lies, up to a null set, in {x : β(x) = β(x')} with |β(x')| = 1. Write β(x') = -e^{-2iθ}. On this set P_θ' = a'+e^{2iθ}b' = 0, so it is a null set. ∎

*Step 2. No crossing.* Let N(x,x') := |Δa|-|Δb|. *For s > 0 the set of the pairs (y,x') with |a'(x')| ≠ |b'(x')| and N(y,x')·N(φ_sy,x') < 0 is a null set. The same holds for ψ.*
*Proof.* Let κ, Λ > 0, K = {x' : ||a'(x')|-|b'(x')|| >= κ, |a(x')|+|b(x')| <= Λ}, and let Y be a set of finite measure such that |a|+|b| <= Λ on {φ_uy : 0 <= u <= s} for y ∈ Y. It is enough to show m⊗m(𝒫) = 0 for the set 𝒫 of the pairs in Y×K with N(y,x')N(φ_sy,x') < 0. For such a pair put, for u ∈ [0,s], θ ∈ ℝ/πℤ,
 F(u,θ) = P_θ(φ_uy)-P_θ(x') = Δa(u)+e^{2iθ}Δb(u), Δa(u) = a(φ_uy)-a(x'), Δb(u) = b(φ_uy)-b(x').
F is continuous, absolutely continuous in u and smooth in θ. The curve θ ↦ F(u,θ) has the winding number 0 around 0 if N > 0 and 1 if N < 0. So for u = 0 and u = s these numbers are different, also around all points w with |w| < ε_0(y,x'). Let h ∈ C_c(B(0,1)), h >= 0, ∫h = 1, h_ε = ε^{-2}h(·/ε). The degree formula ∫∫h_ε(F)J_Fdudθ = ±∫h_ε(w){ind(F(s,·),w)-ind(F(0,·),w)}dA(w) (approximate Δa, Δb in W^{1,1}(0,s) by smooth functions) gives for ε < ε_0
(4.1) ∫_0^s∫_0^πh_ε(F)|J_F|dθdu >= 1, |J_F| <= |F_u||F_θ| = 2|P_θ'(φ_uy)||Δb(u)|.
By Fatou's lemma m⊗m(𝒫) <= liminf_{ε→0}I_ε, where I_ε is the integral of 2h_ε(F)|P_θ'(φ_uy)||Δb(u)| over θ ∈ (0,π), u ∈ (0,s), y ∈ Y, x' ∈ K. Substitute x = φ_uy (φ_u preserves m):
 I_ε <= ∫_0^πdθ∫_0^sdu∫_{φ_uY}2|P_θ'(x)|ω_ε^θ(x)dm(x), ω_ε^θ(x) = ∫_Kh_ε(P_θ(x)-P_θ(x'))|b(x)-b(x')|dm(x').
On K |P_θ'| >= ||a'|-|b'|| >= κ. So by (2.3) for P_θ, with b_θ := b∘P_θ^{-1},
 ω_ε^θ(x) <= κ^{-2}∫_ℂh_ε(P_θ(x)-z)|b(x)-b_θ(z)|1_{|b_θ(z)|<=Λ}dA(z) <= 2Λκ^{-2},
and this tends to 0 for ε → 0 for a.e. x ∈ {|b| <= Λ}, namely whenever P_θ(x) is a Lebesgue point of b_θ1_{|b_θ|<=Λ} with the value b(x) (null sets of X^ and of ℂ correspond under P_θ). Since |P_θ| <= Λ on φ_uY, ∫_{φ_uY}|P_θ'|dm <= m(Y)^{1/2}(πΛ²)^{1/2}. By dominated convergence I_ε → 0. So m⊗m(𝒫) = 0. ∎

*Step 3. For a.e. x' with |a'(x')| ≠ |b'(x')|: |Δb| <= |Δa| for a.e. x.* By Steps 1, 2 the set S = {x : N(x,x') < 0} satisfies φ_sS = S = ψ_sS up to null sets for all rational s, hence for all s. So S is null or full. Near x_1 a → ∞ and b → 0, so N > 0 there and S is not full. ∎

*Step 4. All pairs.* Let G := a-conj(b), G^* := a+conj(b). For the real scalar product ⟨z,w⟩ = Re(z·conj(w)), ⟨ΔG,ΔG^*⟩ = |Δa|²-|Δb|². Let X_+ = {|a'| ≠ |b'|}.
*G(X_+) is dense in the strong sense: m{x ∈ X_+ : G(x) ∈ B} > 0 for every open B ≠ ∅.* We have Re G = Re Q, Im G = Im P. For f ∈ C_c^∞(ℂ) real, w = f∘G, (N) for Re P and for Im Q gives (for even f by symmetry)
 0 = ∫grad Re P·grad w = ∫f_x(G)J dm, 0 = ∫grad Im Q·grad w = ∫f_y(G)J dm, J := grad Re P·grad Re Q = Re(P'conj(Q')) = |a'|²-|b'|²,
because grad Re P·grad Im P = 0 = grad Im Q·grad Re Q and grad Im Q·grad Im P = J. So the signed measure G_*(J m) is invariant under all translations. Near x_1, G is a diffeomorphism onto a neighbourhood of ∞ with the Jacobian density J, and ∫_{X_r}|J|dm < ∞; as in Section 3, G_*(J m) = dA. Since J = 0 off X_+, the claim follows.
*Conclusion.* Let x'_1, x'_2, … be independent random points of X_+, with a law equivalent to m on X_+. By Step 3 almost surely N(x'_i,x'_j) >= 0 for all i, j, and N(x,x'_i) >= 0 for all i and all x outside of a null set N_*; and {G(x'_i)} is dense in ℂ. Fix such a sequence. Let x, x̃ ∉ N_*, and put g = G(x), v = G^*(x), g̃ = G(x̃), ṽ = G^*(x̃); suppose g ≠ g̃. Choose i_n with g_n := G(x'_{i_n}) → ½(g+g̃), v_n := G^*(x'_{i_n}). *(v_n) is bounded:* take three points x'_{j_k} such that ½(g+g̃) is an inner point of the triangle of the G_k := G(x'_{j_k}); from ⟨g_n-G_k,v_n-G^*(x'_{j_k})⟩ >= 0 we get ⟨G_k-g_n,v_n⟩ <= C for k = 1, 2, 3, and the vectors G_k-g_n span the plane positively. Let v_n → v_∞. From ⟨g_n-g,v_n-v⟩ >= 0 and ⟨g_n-g̃,v_n-ṽ⟩ >= 0 we get ⟨g̃-g,v_∞-v⟩ >= 0 and ⟨g-g̃,v_∞-ṽ⟩ >= 0. The sum is ⟨g̃-g,ṽ-v⟩ >= 0, i.e. |Δb| <= |Δa| for the pair (x,x̃). For g = g̃ ⟨ΔG,ΔG^*⟩ = 0. **Proposition 4.1 is proved.** ∎

**4.2. Proof of E1(c) for |λ| < 1.** Let P_(λ) := a+λb = ½(P+Q)+½λ(P-Q). It is odd and holomorphic, P_(λ) = 1/τ+½{p+p'+λ(p-p')}τ+O(τ³). We enlarge N_* such that P is injective on X^∖N_*. By Proposition 4.1, for x, x' ∉ N_*
 |P_(λ)(x)-P_(λ)(x')| >= |Δa|-|λ||Δb| >= (1-|λ|)|Δa| >= ½(1-|λ|)|P(x)-P(x')|,
since P = a+b. So P_(λ) is injective on X^∖N_*, and there is a Lipschitz map k: ℂ → ℂ with k(P_(λ)(x)) = P(x) for x ∉ N_*. Let B_k be the null set where k is not differentiable. {x ∉ N_* : P_(λ)(x) ∈ B_k} is mapped by P into the null set k(B_k), so it is a null set by (2.3) for P. For a.e. x the orbits of x lie outside of N_* for a.e. time, so k(P_(λ)(φ_ux)) = P(φ_ux) for all u by continuity, and the same for ψ. If P_(λ)(φ_·x), P_(λ)(ψ_·x) are differentiable at 0 and k is differentiable at P_(λ)(x), the chain rule gives Dk[P_(λ)'(x)] = P'(x), Dk[iP_(λ)'(x)] = iP'(x). As P' ≠ 0 a.e., P_(λ)' ≠ 0 and the Jacobian is J_k(P_(λ)(x)) = |P'(x)|²/|P_(λ)'(x)|² > 0 for a.e. x.
Let g >= 0 be a Borel function on ℂ, g_1 := g/J_k where k is differentiable and J_k > 0, g_1 := 0 elsewhere, and S := P_(λ)(X^∖N_*). By (2.3) for P and the area formula for the Lipschitz map k, which is injective on S,
 ∫_{X^}g(P_(λ))|P_(λ)'|²dm = ∫_{X^}g_1(P_(λ))|P'|²dm = ∫_{k(S)}g_1∘(k|_S)^{-1}dA = ∫_Sg_1J_kdA <= ∫_ℂg dA.
This is (2.2). The set {P_(λ) = z} has at most one point outside of N_*, so it is a null set. By Lemma 2.2(a) **P_(λ)^{-2} ∈ EMB, with c = -(p+p')-λ(p-p') = c_*-λR.** ∎

**4.3. The area of the complement** (used in 1.4). *|ℂ∖P_(λ)(X^)| = ½πR(1-|λ|²) for |λ| <= 1.* The curve P_(λ)(|τ| = r) encloses the area π/r²+O(r²). By (2.3) |P_(λ)(X_r)| = ∫_{X_r}|a'|²+|λ|²∫_{X_r}|b'|²+2Re(λ∫_{X_r}conj(a')b'). For all λ with |λ| = 1 this is π/r²+O(r²) by Proposition 3.1; so ∫_{X_r}(|a'|²+|b'|²) = π/r²+O(r²) and ∫_{X_r}conj(a')b' = O(r²). For |λ| <= 1 the difference of the two areas is therefore (1-|λ|²)∫_{X_r}|b'|²dm+O(r²) → (1-|λ|²)·¼·2πR, by (2.5). ∎ *(This agrees with test 3.)*

## 5. E1(a), (d), and the uniqueness in (c)

**5.1. The area inequality.** *Let Z ∈ EMB, h = Z^{-1/2} = 1/τ+a_1τ+O(τ³), θ ∈ ℝ, w := Re(e^{-iθ}h)-U_θ. Then w ∈ OO and*
(5.1) 2πRe(e^{-2iθ}(p_θ-a_1)) = D(w)+|ℂ∖h(X^)|.
*Proof.* w is odd, has a finite Dirichlet integral on every X_r (Lemma 2.2, 2.4), and w = Re(ητ)+O(|τ|³) at x_1 with η = e^{-iθ}(a_1-p_θ); so w ∈ OO. By (2.3) ∫_{X_r}|h'|²dm = |h(X_r)| = π/r²-|ℂ∖h(X^)|+O(r²), because the curve h(|τ| = r) encloses the area π/r²+O(r²). In the same way, by Proposition 3.1, ∫_{X_r}|grad U_θ|²dm = ∫_{X_r}|P_θ'|²dm = π/r²+O(r²). With (2.4)
 ∫_{X_r}|h'|² = ∫_{X_r}|grad(U_θ+w)|² = π/r²+2πRe(e^{-iθ}η)+∫_{X_r}|grad w|²+O(r²). Let r → 0. ∎

**5.2. E1(a).** Since p-p' = R is real, Re(e^{-2iθ}p_θ) = Re(e^{-2iθ}½(p+p'))+½R. So (5.1) gives Re(e^{-2iθ}(a_1-½(p+p'))) <= ½R for all θ, i.e. |a_1-½(p+p')| <= ½R. As c(Z) = -2a_1 and c_* = -(p+p'): |c(Z)-c_*| <= R. Conversely every number c_*-λR, |λ| <= 1, is c(Z) for Z = P_(λ)^{-2} ∈ EMB (Section 3 for |λ| = 1, 4.2 for |λ| < 1). So the numbers c(Z) fill the closed disc. ∎

**5.3. Uniqueness on the circle.** Let c(Z) = c_*-Re^{2iθ}. Then a_1 = p_θ, and (5.1) gives D(w) = 0, so w = 0, Re(e^{-iθ}h) = U_θ, and h = P_θ (2.4), Z = P_θ^{-2}. *(If R = 0, this holds for every Z ∈ EMB and every θ.)* So to every c with |c-c_*| = R belongs exactly one Z ∈ EMB. This completes E1(c). ∎

**5.4. E1(d).** By (2.5) R = 0 iff (P-Q)' = 0 a.e., iff P-Q is constant along orbits, hence constant and, being odd, 0. If R = 0, EMB has exactly one element (5.3). Every embedding Y of (M,ι) has Y(x_1) ≠ Y(x_2) and is injective and holomorphic near x_1; so L∘Y ∈ EMB for a Möbius map L. Hence all embeddings are equivalent. Conversely, let all embeddings be equivalent. Then P^{-2} and Q^{-2} ∈ EMB differ by a Möbius map that fixes 0, ∞ and has the derivative 1 at 0; so P^{-2} = Q^{-2}, P = ±Q, and P = Q because of the poles at x_1. **Theorem E1 is proved.** ∎

## 6. Proposition 11 (a)

Let Z ∈ EMB, Z = q_1+c_1q_1²+O(q_1³) at x_1 and 1/Z = κ(q_2+c_2q_2²+O(q_2³)) at x_2; κ ≠ 0, because 1/Z is injective near x_2. A Möbius map L with L(0), L(∞) ∈ ℂ has the form L = A∘L_e, L_e(z) = z/(1-ez), with an affine map A and e ≠ 0 (L_e(∞) = -1/e; for e = 0 the image of ∞ is ∞).
*What has to be checked.* Let Y = L∘Z. It is an embedding with the two end points L(0) ≠ L(∞) in ℂ. By the facts on ν_Y, ν_Y has exactly these two atoms (the residues are not 0), ν_Y(ℂ) = 0, and C(ν_Y) = 0 at |ν_Y|-a.e. point without mass. So ν_Y is a solution if and only if C(ν_Y) = 0 at both atoms. ε is constant near both ends and both are isolated, so by Lemma 1.1 this means: *the second coefficient of Y in q_1 at x_1 and that in q_2 at x_2 are 0.* An affine map A does not matter.
*At x_1:* L_e(Z) = Z+eZ²+O(Z³) = q_1+(c_1+e)q_1²+O(q_1³).
*At x_2:* with ζ = 1/Z, L_e(Z) = 1/(ζ-e) = -1/e-(1/e²)(ζ+ζ²/e+O(ζ³)) = -1/e-(κ/e²)(q_2+(c_2+κ/e)q_2²+O(q_2³)).
So ν_Y is a solution iff e = -c_1 and c_2+κ/e = 0. If such an e ≠ 0 exists, then c_1c_2 = -ec_2 = κ. Conversely, if c_1c_2 = κ, then c_1 ≠ 0, and e = -c_1 satisfies both equations: **L(z) = z/(1+c_1z)**, with the atoms 0 and 1/c_1. ∎
*(Test: for ν = m(δ_0-δ_1) the surface is the sphere, q_2 = 1/q_1, Z = q_1, c_1 = c_2 = 0, κ = 1: there is no solution, and indeed C(ν)(0) = m. Here Z = z has c = -1, as Lemma 1.1 says.)*

## 7. Self-check

**Quoted.** (a) The facts of the sheet: existence of embeddings; different ends have different end points; ν_Z and its properties. (b) Local facts on an embedding ([L1] in my work on file 2a): Z' ≠ 0 a.e., injectivity off a null set, and the area formula (2.1). (c) My report on file 2a, 2.4: loops of an end are mapped to small Jordan curves around the end point; used once, in Lemma 2.2. If no branch is given (E1), take there the function that is 1 on the end set A and -1 on ιA. (d) Measurable Riemann mapping theorem (only in 1.4), area formula and a.e. differentiability of Lipschitz maps, Brouwer's theorem, Weyl's lemma.

**What is new compared with the classical proofs.** X^ has no topology, so the argument principle is not available. It is replaced by: translation invariance of the image measure (Prop. 3.1), and the count of coincidences over all θ together with the monotone pair (G,G^*) (Prop. 4.1).

**Order of the choices.** 4.1, Step 2: s, κ, Λ, Y, K fixed, then ε → 0, then Y, K exhaust everything; no uniformity in κ is needed. Step 4 covers the points with |a'| = |b'|, which Step 2 does not reach.

**Where the hypotheses enter.** Planarity: Lemma 2.3 (through one embedding Z_0) and nowhere else. Connectedness: Lemma 2.1, level sets in 3.1, Step 3. x_1 isolated: the disc V^ (Hilbert space, expansions, normalization). x_2 may be any end. ε constant on V_+: Lemma 1.1.

**Points to attack.** Lemma 2.2(a), last part (Z(x_2) = ∞); 3.1 (w = f∘g_θ ∈ OO, even f by symmetry); 4.1, Step 2 (Fatou, dominated convergence, Lebesgue points of b_θ) and Step 4; 4.2 (chain rule for k); 1.4 (2). So far only I have checked the text.

**Finished:** 30 December 2026, 08:27 PM PT (started 08:08 PM PT).

