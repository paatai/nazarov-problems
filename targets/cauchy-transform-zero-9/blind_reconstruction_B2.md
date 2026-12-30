Curated by Paata Ivanisvili

# N054, target cauchy-transform-zero-9, Theorem B2: blind reconstruction

Skeleton saved: 2026-12-30 12:28 PST. Only input: blind_inputs/n054_B2_blind_statements.md (md5 ebe6188debc6120b50a584b0350f6477, checked). Nothing else on this subject was opened.

## Verdict table (final)

| claim | verdict | level | where |
|---|---|---|---|
| (d) for one embedding => (b) | PROVED | 1 | section 2 |
| (b) => (c) | PROVED | 1 | section 2 |
| (c) => (d) for EVERY embedding | PROVED | 1 | section 3 |
| (d) for every embedding => (a) | PROVED | 1 | section 4 |
| (a) => area of S^2 minus Z(M) is 0 | PROVED | 1 | section 5 |
| (a) => (d) | PROVED | 1 | sections 6, 7 |
| (a)-(d) false => uncountably many inequivalent embeddings | PROVED | 1 | sections 5, 8 |

Plan: (d) => (b) => (c) => (d) for all Z => (a) => (d). The main step is (a) => (d): from a given embedding Z a second one, F = Z+g, is constructed by an extremal problem in the Dirichlet space (a parallel slit map, with the pole in a disc where the holes are filled in), and the area formula (E2) for F is proved by a translation argument. Black boxes needed: (BB1), (BB2), (BB4); not (BB3), not the proof of (BB1).

---
## 1. Conventions and tools

μ(M) > 0. Functions are identified if they agree a.e.; functions on X are functions f on M with f∘ι = f. S² = C∪{∞} (stereographic projection, i = multiplication by i in the chart), |·|_{S²} = 2|·|/(1+|z|²), dA = 4dxdy/(1+|z|²)². Dirichlet integrals and ∫dV∧dW are conformally invariant, and (E2), (BB2) hold also with the planar |Z_φ| and dxdy (replace h by h times the conformal factor). If Z is an embedding and L a Möbius map, L∘Z is an embedding.
For v,w ∈ WW: ⟨v,w⟩ = ∫_X(v_φw_φ+v_ψw_ψ), ‖w‖² = ⟨w,w⟩; |[v,w]| ≤ ‖v‖‖w‖. The same letters are used for the complex bilinear extensions.

**(T1) Calculus.** If f is absolutely continuous (AC) along φ, then for a.e. x the function s ↦ f(φ_sx) is a.e. equal to a locally absolutely continuous function with value f(x) at s = 0 and derivative f_φ(φ_sx). So sums, products of bounded AC functions, k∘f for k ∈ C¹ with bounded gradient (f may be vector valued), and truncations are AC with the usual derivatives. If p ∈ L²(M), then ∫_M∫_{−l}^l|p(φ_ax)|²da dμ = 2l‖p‖₂² < ∞. Consequence: if f_j are AC, f_j → f a.e. and (f_j)_φ → p in L²(M), then f is AC with f_φ = p (take a subsequence with ∫_{−l}^l|(f_j)_φ−p|(φ_ax)da → 0 for a.e. x and all l). The same for ψ. If w∘ι = w, then w_φ∘ι = −w_φ, w_ψ∘ι = −w_ψ.

**(T2)** If w ∈ WW, w_φ = w_ψ = 0, then w is constant. Indeed w∘φ_s = w a.e. for a.e. s; these s form a subgroup of R of full measure, so for all s; the same for ψ. The sets {w > c} are invariant, hence null or co-null.

**(T3) WW/R with ‖·‖ is complete; more precisely, if (w_n) is Cauchy, there are constants c_n and w ∈ WW with ‖w_n−w‖ → 0 and w_n−c_n → w a.e. along a subsequence.** Proof. Take a subsequence with Σ‖w_{n+1}−w_n‖ < ∞, w_n Borel. Then Σ_n|(w_{n+1}−w_n)_φ| ∈ L²(M), so for a.e. (x,s) lim_n(w_n(φ_sx)−w_n(x)) = lim∫_0^s(w_n)_φ(φ_ax)da exists; the same for ψ. Let C_x = {y : lim(w_n(y)−w_n(x)) exists in R}; these are the classes of a Borel equivalence relation. For a.e. x: φ_sx ∈ C_x for a.e. s, ψ_tx ∈ C_x for a.e. t, ιx ∈ C_x. (1.1)
C_x is invariant: for a.e. y ∈ C_x, φ_sy ∈ C_y = C_x for a.e. s, so by Fubini φ_s(C_x) ⊂ C_x up to a null set for a.e. s, hence (semigroup of full measure) for all s ∈ R; the same for ψ, ι. By (1.1) and Fubini, for a.e. x, ψ_tφ_sx ∈ C_x for a.e. (s,t). By (S2) (the length of I depends only on x and l, and |(−l,l)∖Σ| ≤ ωr; take r so small that |I∩Σ| > 0) the map (s,t) ↦ ψ_tφ_sx on (I∩Σ)×(−r,r) is injective and measure preserving, so μ(C_x) ≥ 2r|I∩Σ| > 0. As M is connected, C_x is null or co-null for every x, so some C_{x_0} is co-null. Put c_n = w_n(x_0), w = lim(w_n−c_n) and use (T1). ∎
(This is the only place where condition (S) is used, and only (S2).)

**(T4) Transport to the sphere.** Let Z be an embedding, Ω = Z(M), E = S²∖Ω. By (BB2) Z : X → Ω is, after removing null sets, a Borel isomorphism, it carries |Z_φ|²dμ_X to dA|_Ω, and null sets correspond to null sets, because Z_φ ≠ 0 a.e. For w ∈ WW let G_w be the 1-form on Ω with G_w(Z_φ) = w_φ, G_w(Z_ψ) = w_ψ (well defined on X, since all these derivatives are odd). As Z_φ, Z_ψ = iZ_φ is an orthogonal frame with equal lengths,
 ∫_Ω|G_w|²dA = ‖w‖², ∫_ΩG_v∧G_w = [v,w]. (1.2)
Write G_w = G_w^{1,0}dz+G_w^{0,1}dz̄. Then w_φ+iw_ψ = 2G_w^{0,1}(Z)·conj(Z_φ). (1.3)
So for g = a+ib with a,b ∈ WW: g_ψ = ig_φ ⇔ g_φ+ig_ψ = 0 ⇔ G_g^{0,1} = 0 a.e. on Ω.
If U ∈ W^{1,2}(S²), then U∘Z ∈ WW and G_{U∘Z} = dU a.e. on Ω. For U ∈ C^∞(S²) this is (T1). In general let U_j ∈ C^∞(S²), U_j → U in W^{1,2}; by (E2) ∫_M|d(U_j−U_k)|²(Z)|Z_φ|²dμ ≤ 2∫_{S²}|d(U_j−U_k)|²dA → 0 and ∫_M|U_j−U|²(Z)|Z_φ|²dμ → 0, so (T1) applies to a subsequence.

**(T5) (E3) is automatic.** Let F : M → S², F∘ι = F, satisfy (E1), (E2), and let F be not a.e. constant. Then μ{F = p} = 0 for every p ∈ S². Proof. Let ϱ(y) be the distance from y to p and k_ϵ(y) = min(1, log⁺(1/ϱ(y))/log(1/ϵ)), 0 < ϵ < 1. k_ϵ is Lipschitz, |dk_ϵ| ≤ 1/(ϱ log(1/ϵ)) for ϵ < ϱ < 1 and 0 otherwise. By (E1), (E2), ∫_M(|(k_ϵ∘F)_φ|²+|(k_ϵ∘F)_ψ|²)dμ ≤ 4∫_{S²}|dk_ϵ|²dA ≤ C/log(1/ϵ) → 0, and k_ϵ∘F → 1_{F=p} everywhere as ϵ → 0. By (T1) and (T2) 1_{F=p} is constant. It is not 1, so it is 0. ∎

---
## 2. (d) for one embedding ⇒ (b) ⇒ (c) (PROVED)

**(d) ⇒ (b).** Let Z be as in (d), v = V∘Z, w = W∘Z, V,W ∈ W^{1,2}(S²). By (1.2) and (T4), [v,w] = ∫_{Z(M)}dV∧dW = ∫_{S²}dV∧dW, as |S²∖Z(M)| = 0. The last integral is 0 for smooth V,W (Stokes) and in general by density. ∎
**(b) ⇒ (c).** Let g = a+ib be a holomorphic Dirichlet function: a_ψ = −b_φ, b_ψ = a_φ. By (b), 0 = [a,b] = ∫_X(a_φb_ψ−a_ψb_φ) = ∫_X(a_φ²+a_ψ²). So a_φ = a_ψ = 0, then b_φ = b_ψ = 0, and g is constant by (T2). ∎

---
## 3. (c) ⇒ (d) for every embedding (PROVED)

Let (c) hold, let Z be any embedding, E = S²∖Z(M).
**3.1 |E| = 0.** Suppose |E| > 0. After a rotation of S² the set E_1 = E∩{|z| < 1} has positive area. For a Borel function κ with |κ| ≤ 1_{E_1} let U_κ(z) = π^{−1}∫κ(ζ)(z−ζ)^{−1}dA(ζ) (planar area). U_κ is continuous, holomorphic near ∞, ∂̄U_κ = κ, ∂U_κ ∈ L²(C). So U_κ ∈ W^{1,2}(S²;C), u = U_κ∘Z has real and imaginary part in WW, and G_u^{0,1} = κ = 0 a.e. on Z(M). By (T4) u is a holomorphic Dirichlet function, so it is constant by (c). Use this for κ = 1_{E_1∩Q}, Q running through the squares with rational vertices: there is a co-null set M_0 ⊂ M such that U_κ(Z(x)) = U_κ(Z(y)) for all x,y ∈ M_0 and all these κ. By (E3) there are x,y ∈ M_0 with finite Z(x) ≠ Z(y). Then ∫_{E_1∩Q}[(Z(x)−ζ)^{−1}−(Z(y)−ζ)^{−1}]dA(ζ) = 0 for all Q, so (Z(x)−ζ)^{−1} = (Z(y)−ζ)^{−1} for a.e. ζ ∈ E_1, i.e. Z(x) = Z(y), a contradiction.
**3.2 WW = W^{1,2}(S²)∘Z.** "⊃" is (T4). Let w ∈ WW and H = G_w^{0,1} on Z(M), H = 0 on E; H ∈ L²(C) by (1.2). There is U ∈ W^{1,2}(S²;C) with ∂̄U = H in C: for H ∈ C_c^∞(C) take the Cauchy transform, for which ‖∂U‖_{L²(C)} = ‖∂̄U‖_{L²(C)}; for general H take H_j → H in L²(C), H_j ∈ C_c^∞(C), subtract the means of the U_j on S² and use Poincaré's inequality on S². By (T4) g = w−U∘Z satisfies G_g^{0,1} = H−∂̄U = 0 a.e. on Z(M), so g is a holomorphic Dirichlet function and constant by (c). Taking real parts, w = (Re U+c)∘Z. ∎
(3.1 and 3.2 use only (E1)-(E3), (BB2) and connectedness.)

---
## 4. (d) for every embedding ⇒ (a) (PROVED)

**Lemma 1.** Let Z_1, Z_2 be embeddings, |S²∖Z_1(M)| = 0, and let the three coordinates of Z_2 : M → S² ⊂ R³ be of the form W_j∘Z_1 with W_j ∈ W^{1,2}(S²). Then Z_2 = T∘Z_1 a.e. with a Möbius map T.

*(d) for every embedding ⇒ (a):* let Z_1, Z_2 be embeddings. The coordinates of Z_2 are ι-invariant and AC, and ∫_M|Z_{2φ}|²dμ ≤ 8π by (E2) with h = 1; so they belong to WW. By (d) for Z_1 they are of the form W_j∘Z_1, and |S²∖Z_1(M)| = 0. Lemma 1 applies. ∎

*Proof of Lemma 1.* Let T = (W_1,W_2,W_3) ∈ W^{1,2}(S²;R³); so T∘Z_1 = Z_2 a.e. and |T| = 1 a.e. By (T4), dT_{Z_1}(Z_{1φ}) = Z_{2φ} and dT_{Z_1}(iZ_{1φ}) = Z_{2ψ} = iZ_{2φ}. So for a.e. z the map dT_z : T_zS² → T_{T(z)}S² is complex linear, |dT_z(ξ)| = τ(z)|ξ|, τ(Z_1) = |Z_{2φ}|/|Z_{1φ}|. By (BB2) for Z_1 and (E2) for Z_2,
 2∫_{S²}h(T)τ²dA = ∫_Mh(Z_2)|Z_{2φ}|²dμ ≤ 2∫_{S²}h dA for all Borel h ≥ 0. (4.1)
By (BB2) for Z_1, Z_2 there is a co-null Borel set S_0 ⊂ S² on which T is injective. If S ⊂ S_0 is Borel and |S| > 0, then T(S) is Borel and |T(S)| > 0, because 2|T(S)∩Z_2(M)| = ∫_{Z_2 ∈ T(S)}|Z_{2φ}|²dμ ≥ ∫_{Z_1 ∈ S}|Z_{2φ}|²dμ > 0.
*Choice of a point.* Let D ⊂ S² be an open disc whose complement has interior points, and ν = T_*(dA|_D). The finite measure ν is concentrated on T(D∩S_0), which is disjoint from T(S_0∖D), and |T(S_0∖D)| > 0. By the theorem on the differentiation of measures ν(B(p,ϵ)) = o(ϵ²), ϵ → 0, for a.e. p ∈ T(S_0∖D). Fix such a p, let L be a rotation of S² with L(p) = ∞ and F = L∘T : D → C∪{∞}. Then
 |{z ∈ D : |F(z)| > Λ}| = o(Λ^{−2}), Λ → ∞. (4.2)
In particular F is finite a.e. and F ∈ L¹(D).
*F is holomorphic in D.* Use a planar coordinate z on D. Let χ_0 ∈ C_c^∞([0,2)), 0 ≤ χ_0 ≤ 1, χ_0 = 1 on [0,1], θ_Λ(ζ) = ζχ_0(|ζ|/Λ) ∈ C_c^∞(C) ⊂ C^∞(S²). Then θ_Λ∘F = (θ_Λ∘L)∘T ∈ W^{1,2}(D), |∂_ζ̄θ_Λ| ≤ C1_{Λ≤|ζ|≤2Λ} with C independent of Λ, and since dF is complex linear a.e., ∂_z̄(θ_Λ∘F) = (∂_ζ̄θ_Λ)(F)·conj(F_z). By Cauchy-Schwarz, (4.2) and the planar form of (4.1),
 ‖∂_z̄(θ_Λ∘F)‖_{L¹(D)} ≤ C|{z ∈ D : |F| ≥ Λ}|^{1/2}(∫_{D∩{Λ≤|F|≤2Λ}}|F_z|²dxdy)^{1/2} ≤ o(Λ^{−1})·(4πΛ²)^{1/2} → 0.
As θ_Λ∘F → F in L¹(D) (dominated by |F|·sup χ_0), ∂_z̄F = 0 in the sense of distributions, and by Weyl's lemma F is a.e. equal to a holomorphic function.
*End.* So T is a.e. equal to a holomorphic map into S² on each such disc D. These maps agree on overlaps, so T is a.e. equal to a holomorphic map S² → S², a rational function. It is not constant (Z_2 is not constant by (E3)), and its degree is 1: if the degree were ≥ 2, there would be disjoint discs U_1,U_2 mapped bijectively onto the same disc V, and then T could not be injective on S_0, as V∖(T(U_1∖S_0)∪T(U_2∖S_0)) ≠ ∅. So T is a Möbius map. ∎

---
## 5. An embedding with |S²∖Z(M)| > 0 has uncountably many inequivalent companions (PROVED)

**Lemma 2.** Let Z be an embedding, |E| > 0, E = S²∖Z(M). Then there are embeddings Z_t, 0 < t < t_0, no two of which are equivalent. In particular (a) implies |S²∖Z(M)| = 0 for every embedding Z.
Proof. After a rotation E_1 = E∩{|z| < 1} has positive area. Since |Z(M)| > 0 (BB2), the closed support of 1_{Z(M)}dA is infinite; let z_1,…,z_4 ∈ C be four different points of it. Put
 Φ(ζ) = ((z_1−ζ)^{−1}−(z_2−ζ)^{−1})((z_3−ζ)^{−1}−(z_4−ζ)^{−1}), κ = 1_{E_1}·conj(Φ)/|Φ|.
Φ has no zeros and is locally integrable; |κ| ≤ 1. For real t, |t| < 1, let f_t be the quasiconformal homeomorphism of S² with ∂̄f_t = tκ∂f_t, f_t(z) = z+O(1/z) at ∞ (BB4).
*Z_t = f_t∘Z is an embedding.* f_t ∈ W^{1,2}(S²;R³) as a map into S² ⊂ R³, so by (T4) Z_t is AC with (Z_t)_φ = df_t(Z_φ), (Z_t)_ψ = df_t(iZ_φ). As κ = 0 a.e. on Z(M), df_t is complex linear at Z(x) for a.e. x. This gives (E1). By (BB2) for Z and the change of variables for quasiconformal maps, with the Jacobian J of f_t,
 ∫_Mh(Z_t)|(Z_t)_φ|²dμ = ∫_Mh(f_t(Z))J(Z)|Z_φ|²dμ = 2∫_{Z(M)}h(f_t)J dA ≤ 2∫_{S²}h dA.
(E3) holds because f_t is injective.
*No two are equivalent for small t.* If Z_t = L∘Z_{t'} a.e. with a Möbius map L, then f_t = L∘f_{t'} a.e. on Z(M), hence by continuity at z_1,…,z_4. So c(t) = c(t') for the cross ratio
 c(t) = (f_t(z_1)−f_t(z_3))(f_t(z_2)−f_t(z_4))/((f_t(z_1)−f_t(z_4))(f_t(z_2)−f_t(z_3))).
By the Neumann series of the principal solution (Ahlfors, Lectures on quasiconformal mappings, Ch. V), t ↦ f_t(z_j) is real analytic near 0 and f_t(z_j) = z_j+tU(z_j)+O(t²), U(z) = π^{−1}∫κ(ζ)(z−ζ)^{−1}dA(ζ). Since (U(z_j)−U(z_k))/(z_j−z_k) = −π^{−1}∫κ(ζ)(z_j−ζ)^{−1}(z_k−ζ)^{−1}dA(ζ),
 c'(0)/c(0) = −π^{−1}∫κ[(z_1−ζ)^{−1}(z_3−ζ)^{−1}+(z_2−ζ)^{−1}(z_4−ζ)^{−1}−(z_1−ζ)^{−1}(z_4−ζ)^{−1}−(z_2−ζ)^{−1}(z_3−ζ)^{−1}]dA = −π^{−1}∫κΦ dA = −π^{−1}∫_{E_1}|Φ|dA ≠ 0.
So c is injective on some interval (0,t_0). ∎

---
## 6. The extremal embedding (main step; PROVED)

In this section Z is an embedding with |S²∖Z(M)| = 0, R > 0, B = {|z| > R}∪{∞}. Let
 WW_R = {w ∈ WW : there is W ∈ W^{1,2}(B) with w = W∘Z a.e. on Z^{−1}(B)}.
(In B the "holes" are filled in; an embedding for this smaller space is an embedding of M as well. This removes all difficulties with the pole.) By (T4), W^{1,2}(S²)∘Z ⊂ WW_R. **WW_R/R is complete:** if (w_n) ⊂ WW_R is Cauchy, take c_n, w from (T3). As |S²∖Z(M)| = 0, ∫_B|dW_n−dW_k|²dA ≤ ‖w_n−w_k‖², so with the means c_n' of W_n over B, W_n−c_n' converges in W^{1,2}(B) (Poincaré). Along a subsequence W_n−c_n and W_n−c_n' converge a.e. on B, so c_n−c_n' converges, and w = W∘Z on Z^{−1}(B) with W ∈ W^{1,2}(B).

**6.1 The extremal function.** Let χ ∈ C^∞([0,∞)), χ = 1 on [0,2R], χ = 0 on [3R,∞), b(z) = χ(|z|)Im z ∈ C^∞(S²). By the Riesz theorem there is w_0 ∈ WW_R, unique up to constants, with
 ⟨w_0,w⟩ = [b∘Z,w] for all w ∈ WW_R. (6.1)
Put θ_φ = (b∘Z)_φ−(w_0)_ψ, θ_ψ = (b∘Z)_ψ+(w_0)_φ ∈ L²(M). For w ∈ WW_R, by (6.1),
 ∫_X(w_φθ_ψ−w_ψθ_φ) = −[b∘Z,w]+⟨w_0,w⟩ = 0. (6.2)
Let Θ be the 1-form on S² with Θ(Z_φ) = θ_φ, Θ(Z_ψ) = θ_ψ; Θ ∈ L²(S²). (6.2) with w = V∘Z, V ∈ C^∞(S²), says ∫_{S²}dV∧Θ = 0. So Θ is closed in the sense of distributions, and Θ = dv with v ∈ W^{1,2}(S²). Let v_0 = v∘Z−b∘Z ∈ WW_R. Then (v_0)_φ = −(w_0)_ψ, (v_0)_ψ = (w_0)_φ, i.e. g := w_0+iv_0 satisfies g_ψ = ig_φ: **g is a holomorphic Dirichlet function.** (6.3)
On Z^{−1}(B), g = 𝔤∘Z with 𝔤 ∈ W^{1,2}(B;C), ∂̄𝔤 = 0 a.e. by (1.3); so 𝔤 is holomorphic in B, also at ∞ (Weyl). Put
 F := Z+g : M → C∪{∞}; F = f∘Z on Z^{−1}(B), f(z) = z+𝔤(z), (6.4)
f is meromorphic in B with a single pole, a simple one at ∞.

**Proposition 3.** F is an embedding, and |S²∖F(M)| = 0. Moreover
 [w,Im F] = 0 for all w ∈ WW_R that vanish a.e. on {|Z| > R'} for some R' < ∞. (6.5)
(The integral in (6.5) is over {|Z| ≤ R'}, where F_φ ∈ L².)

**6.2 Proof of (6.5).** Im F = v∘Z+e∘Z with e(z) = (1−χ(|z|))Im z, e = 0 for |z| ≤ 2R. By (6.2), [w,v∘Z] = 0. Let w = W∘Z on Z^{−1}(B), R' > 2R. Choose η,η' ∈ C^∞(S²), η = 1 for |z| ≥ 2R, η = 0 for |z| ≤ 3R/2, η' = 1 for |z| ≤ R', η' = 0 near ∞. Then ηW, η'e belong to W^{1,2}(S²), and dW∧de = d(ηW)∧d(η'e) a.e. on {|z| > 2R}, while d(η'e) = 0 for |z| < 2R. So [w,e∘Z] = ∫_{|z|>2R}dW∧de = ∫_{S²}d(ηW)∧d(η'e) = 0. ∎

**6.3 Proof of (E1).** F∘ι = F. Let η_1 ∈ C_c^∞(C), η_1 = 1 for |z| ≤ 2R, η_1 = 0 for |z| ≥ 4R, η_2 ∈ C_c^∞(C), η_2 = 1 for |z| ≤ 4R, and let P be a coordinate function of R³ on S² = C∪{∞}. Then P(F) = η_1(Z)·P(η_2(Z)Z+g)+((1−η_1)·P∘f)(Z). In the first term P is a bounded smooth function on C with bounded gradient, applied to the AC function η_2(Z)Z+g; in the second term (1−η_1)·P∘f ∈ C^∞(S²). So F is AC along φ and ψ. Its derivatives are Z_φ+g_φ and Z_ψ+g_ψ = i(Z_φ+g_φ) in the chart C, so F_ψ = iF_φ. ∎

**6.4 Proof of (E2), with equality.** Let m be the Borel measure on C with ∫h dm = ∫_Xh(F)|F_φ|² (planar |F_φ| = |Z_φ+g_φ|), h ≥ 0 Borel. *m is locally finite:* the part of X with |Z| ≤ ϱ contributes at most ∫_{|Z| ≤ ϱ}2(|Z_φ|²+|g_φ|²) < ∞, for every ϱ < ∞. For ϱ > R, on {|Z| > ϱ} we have F = f∘Z, and the set {|z| ≥ ϱ, |f(z)| ≤ Λ} is compact in B∖{∞}, so its contribution ∫|f'|²dxdy is finite.
*m is invariant under horizontal translations.* Let k ∈ C_c^∞(C) be real, ζ = ξ+iη, w := k∘F. As f(z) → ∞ for z → ∞, w = 0 for |Z| > R' with some R'. As in 6.3, w is AC; |w_φ|, |w_ψ| ≤ C|F_φ|1_{|Z| ≤ R'} ∈ L²; and w = (k∘f)∘Z on Z^{−1}(B) with k∘f ∈ W^{1,2}(B), because |d(k∘f)| ≤ C(1+|d𝔤|)1_{|z| ≤ R'}. So w ∈ WW_R and (6.5) applies. Write F = a_1+ia_2. By F_ψ = iF_φ, (a_1)_ψ = −(a_2)_φ and (a_2)_ψ = (a_1)_φ, so
 w_φ(a_2)_ψ−w_ψ(a_2)_φ = k_ξ(F)[(a_1)_φ(a_2)_ψ−(a_1)_ψ(a_2)_φ] = k_ξ(F)|F_φ|².
So (6.5) says ∫_Ck_ξ dm = 0 for all k ∈ C_c^∞(C), i.e. m(Q+τ) = m(Q) for all τ ∈ R and all bounded Borel sets Q.
*m is Lebesgue measure.* Since f has a simple pole at ∞, there is ϱ > 2R such that f is injective on {|z| > ϱ}, and f({|z| > ϱ}) ⊃ {|ζ| > Λ_0} for some Λ_0. Split m = m_1+m_2, m_1 from {|Z| > ϱ}, m_2 from {|Z| ≤ ϱ}. As |S²∖Z(M)| = 0 and f is injective, m_1 is Lebesgue measure on {|ζ| > Λ_0}. m_2 is a finite measure. Let Q be a bounded Borel set and j → ∞ through the integers: for large j, Q+j ⊂ {|ζ| > Λ_0} and
 m(Q) = m(Q+j) = |Q|+m_2(Q+j) → |Q|,
since every point belongs to at most C_Q of the sets Q+j, so that Σ_jm_2(Q+j) ≤ C_Qm_2(C) < ∞. Hence m = dξdη, i.e. ∫_Mh(F)|F_φ|²dμ = 2∫_Ch dξdη for all Borel h ≥ 0. In spherical terms this is (E2) with equality. ∎
**6.5 End of the proof of Proposition 3.** By 6.4 F is not a.e. constant, so (E3) follows from (T5). F is an embedding, and (BB2) for F together with the equality in 6.4 gives |S²∖F(M)| = 0. ∎
Remark. 6.4 is the classical fact that parallel slit maps are univalent and fill the plane up to area 0; the argument uses no topology, only (6.5): F_*(da_1∧da_2) has a density independent of ξ, and it is 1 near the pole up to a finite measure.

---
## 7. (a) ⇒ (d) (PROVED)

Let (a) hold and let Z be an embedding (it exists by (BB1)). By Lemma 2, |S²∖Z(M)| = 0. Let R > 0, a_0(z) = χ(|z|)Re z, b_0(z) = χ(|z|)Im z with χ from 6.1.
**7.1** [b_0∘Z,w] = [a_0∘Z,w] = 0 for all w ∈ WW_R. (7.1)
Proof. By Proposition 3 and (a), F = Z+g = L∘Z with a Möbius map L. So f = L a.e. in B, hence everywhere in B. As f(z) = z+O(1) at ∞, L(z) = z+c. So g = c, w_0 is constant, and (6.1) gives [b_0∘Z,w] = 0. The embedding iZ has the same B, WW_R, and χ(|iz|)Im(iz) = a_0(z); this gives the second equality.
**7.2** Let w ∈ WW be bounded, W = w∘Z^{−1} ∈ L^∞(C), k ∈ C_c^∞(C) real. Choose R with supp k ⊂ {|z| < R}. Then w·(k∘Z) ∈ WW (T1), and it vanishes on Z^{−1}(B), so it belongs to WW_R. On its support a_0+ib_0 = z. By (7.1), (1.2) and the product rule,
 0 = [(a_0+ib_0)∘Z,w·(k∘Z)] = ∫_Cdz∧(kG_w+W dk) = ∫_C(kG_w^{0,1}+W∂_z̄k)dz∧dz̄. (7.2)
So ∂_z̄W = G_w^{0,1} in the sense of distributions on C; since W and G_w are real, also ∂_zW = G_w^{1,0}. So the distributional gradient of W ∈ L^∞(C) is G_w ∈ L²(C), W ∈ W^{1,2}(S²) (points have capacity 0), and w = W∘Z.
**7.3** Let w ∈ WW be arbitrary, w_n = max(−n,min(n,w)) = W_n∘Z, W_n ∈ W^{1,2}(S²) by 7.2, dW_n = 1_{|W| < n}G_w → G_w in L²(S²). By Poincaré's inequality W_n−c_n converges in W^{1,2}(S²), c_n the mean of W_n; as W_n → W a.e. and W is finite a.e., c_n converges. So W ∈ W^{1,2}(S²), w = W∘Z. With (T4), WW = W^{1,2}(S²)∘Z: (d) holds for Z. ∎

---
## 8. If the statements do not hold: uncountably many inequivalent embeddings (PROVED)

If some embedding has |S²∖Z(M)| > 0, use Lemma 2. Otherwise let Z be any embedding; |S²∖Z(M)| = 0. For R > 0 let g_b be the function g of 6.1 for Z, and −g_a the one for the embedding −iZ (same B, WW_R; there b is replaced by χ(|z|)Im(−iz) = −a_0). Thus g_a, g_b are holomorphic Dirichlet functions whose real parts w_a, w_b ∈ WW_R satisfy ⟨w_a,·⟩ = [a_0∘Z,·], ⟨w_b,·⟩ = [b_0∘Z,·] on WW_R. If g_a and g_b were constant for every R, (7.1) would hold for every R, and 7.2, 7.3 (which use only (7.1) and |S²∖Z(M)| = 0) would give (d). So fix R such that g_a or g_b is not constant.
For real θ the embedding e^{−iθ}Z has the same B and WW_R, and χ(|z|)Im(e^{−iθ}z) = cos θ b_0−sin θ a_0. The problem (6.1) is linear in b; so by Proposition 3, e^{−iθ}Z+cos θ g_b−sin θ g_a is an embedding (for a suitable choice of the additive constants, which do not matter), and so is
 F_θ = Z+e^{iθ}(cos θ g_b−sin θ g_a) = P+e^{2iθ}Q, P = Z+½(g_b−ig_a), Q = ½(g_b+ig_a). (8.1)
On Z^{−1}(B), F_θ = f_θ∘Z with f_θ meromorphic in B, f_θ(z) = z+O(1) at ∞. (8.2)

**8.1 Q is not constant.** Suppose it is. Then F_θ−F_0 is constant for each θ. Let Y = F_0. (6.5) for Z and for −iZ (extremal function −iF_{π/2}, Im(−iF_{π/2}) = −Re F_{π/2}) gives
 [w,Y] = 0 for all w ∈ WW_R that vanish on {|Z| > R'} for some R'. (8.3)
Let w_j = P_j∘Z, j = 1,2,3, P_j the coordinate functions on S² ⊂ R³; w_j ∈ WW_R is bounded. For real k ∈ C_c^∞(C), w_j·(k∘Y) ∈ WW_R (on Z^{−1}(B) it is (P_j·(k∘f_0))∘Z), and it vanishes for large |Z|. Transport by the EMBEDDING Y, |S²∖Y(M)| = 0: with W_j = w_j∘Y^{−1} ∈ L^∞ and G_j the transported form, (8.3) reads ∫_C(kG_j+W_jdk)∧dζ = 0 for all k, and as in 7.2 it follows that dW_j = G_j ∈ L²(C), W_j ∈ W^{1,2}(S²). So the coordinates of Z are W_j∘Y, and Lemma 1 (with Z_1 = Y, Z_2 = Z) gives Z = T∘Y with a Möbius map T. In B this means z = T(f_0(z)), so by (8.2) T(ζ) = ζ+c. So g_b = Y−Z is constant, and g_a = −i(2Q−g_b) is constant, too: contradiction.
**8.2 The embeddings F_θ, 0 ≤ θ < π, are pairwise inequivalent.** If F_{θ'} = L∘F_θ a.e., then f_{θ'} = L∘f_θ in B and by (8.2) L(ζ) = ζ+c. So (e^{2iθ'}−e^{2iθ})Q = c, and Q is constant unless θ' = θ. ∎

---
## 9. Summary

(d) for one Z ⇒ (b) ⇒ (c) [2] ⇒ (d) for every Z [3] ⇒ (a) [4] ⇒ (d) [5, 6, 7]. So (a)-(d) are equivalent, and if they hold, (d) is true for every embedding. If they do not hold, there are uncountably many pairwise inequivalent embeddings [5, 8]. **Theorem B2 is proved as stated.**
What was used: (BB1) only for the existence of one embedding; (BB2); (BB4) with the analytic dependence on the parameter, in Lemma 2; (S2) and connectedness in (T3). Not used: (BB3), the rest of (S), (P) except through (BB1), and the proof of (BB1). In particular no embedding with zero and pole at prescribed typical points is needed.
Check of signs on the classical example: Z = (ξ−1/ξ)/2 maps |ξ| > 1 onto the complement of the segment [−i,i]. On |ξ| = 1, ξ = e^{iϑ}: b∘Z = sin ϑ, so [b∘Z,w] = −∮sin ϑ dw = ∮w cos ϑ dϑ = ⟨Re(1/ξ),w⟩. So g = 1/ξ and F = (ξ+1/ξ)/2, the horizontal slit map, and F_θ = (ξ+e^{2iθ}/ξ)/2, P = ξ/2, Q = 1/(2ξ), as it must be.

The three points that decide the validity, for a second reader: the space WW_R and its use in 6.1-6.2; the translation argument 6.4; (T5).
Finished: 2026-12-30 12:32 PST. Level 1 throughout: no hints were requested or received. No numerical tests were made.
