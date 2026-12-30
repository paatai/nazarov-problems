Curated by Paata Ivanisvili

# N162: level 2 input for a blind reconstruction (construction and statements of the lemmas, no proofs)

Everything below is to be PROVED by you. The construction (Sections 1 to 3) is given with all definitions; every assertion in it, also those inside the definitions (for instance "w has exactly N simple zeros"), needs your own proof. If a statement is false or you cannot prove it, say so; you may change constants and repair the construction, but report every change.

## 0. Statement

A Leja sequence of a compact set K ⊂ ℂ is a sequence x_0, x_1, … ∈ K, x_0 arbitrary, with |w_t(x_t)| = max_K|w_t| for t ≥ 1, w_t(z) := ∏_{l<t}(z−x_l). K is uniformly perfect with constant κ ∈ (0,1) if for all z ∈ K, 0 < r ≤ diam K there is z′ ∈ K with κr ≤ |z−z′| ≤ r. Λ_n is the Lebesgue constant of x_0, …, x_{n−1} on K.

> **Theorem 12.** There is a uniformly perfect compact set K ⊂ ℂ such that for *every* Leja sequence of K and every A > 0 there are infinitely many n with
>  min_{0≤k<n}|w_n′(x_k)| ≤ n^{−A}‖w_n‖_K, and hence Λ_n ≥ n^A/diam K.
> The constant of uniform perfectness is bounded below by an absolute constant for a suitable K of this kind.

## 1. Layers with a corridor

B(z,r) is an open disc. Constants c, C, c_3 are absolute.

**Lemma 1.** Let R ⊂ ℂ be finite, d_c > 0 (c ∈ R) with |c−c′| ≥ max(d_c,d_{c′}) for c ≠ c′. Let v(z) = ∏_{c∈R}(z−c), a := min_{c∈R}d_c|v′(c)|. Then |v(z)| ≥ a/12 for all z outside the discs B(c,d_c/4), c ∈ R.

**Lemma 2.** Let in addition R ⊂ {|z| = 1} and d_c ≤ d for all c ∈ R. If |ω| = 1 and d ≤ t ≤ 1, then |v((1+t)ω)| ≥ (a/12)(t/d)^{c_3}, c_3 ∈ (0,1) absolute.

**The nodes of a layer.** Let p be even, 0 < α < 1, b := cos(α/2), ϑ_r := π(r+½)/p, and let t_r ∈ (α,2π−α) be given by cos(t_r/2) = b·cosϑ_r (0 ≤ r < p). Λ := {e^{it_r}}, P(z) := ∏_r(z−e^{it_r}). All points of Λ lie on the arc {e^{it}: α < t < 2π−α}.

**Lemma 3.** (a) |P(e^{it})| = 2b^p|T_p(cos(t/2)/b)|, T_p the Chebyshev polynomial. (b) |P′(e^{it_r})| = pb^{p−1}sin(t_r/2)/sinϑ_r. (c) With d_r := sinϑ_r/(p·sin(t_r/2)) one has d_r ≤ 1/p, d_r|P′(e^{it_r})| = b^{p−1}, and |e^{it_r}−e^{it_l}| ≥ max(d_r,d_l) for r ≠ l, if b ≥ 3/4.

**Lemma 4 (gain of a layer).** For every g ≥ 1 there is an absolute constant P_0 = P_0(g) with the following property. Let pα² ≤ 4, S ⊊ Λ, R := Λ∖S, u_S(z) := ∏_{c∈S}(z−c), v_S(z) := ∏_{c∈R}(z−c) = P/u_S. Then for |ω| = 1 and X ≥ 1+P_0/p:
 (1.1) max_{c∈R}|u_S(c)|·|v_S(Xω)| ≥ e^g; in particular |P(Xω)| ≥ e^g (S = ∅).
Moreover, for c ∈ S and u_S^{(c)}(z) := u_S(z)/(z−c):
 (1.2) d_c|u_S^{(c)}(c)| ≤ 12·max_{c′∈R}|u_S(c′)|.

## 2. Sites, clusters, levels

**Constants.** ε_0, θ ∈ (0,1/100) are small and g ≥ 10 is large; they are absolute and are fixed later in the order ε_0, θ, g. P_0 := P_0(g). p is a large even number, α := 2p^{−1/2}, X := 1+P_0/p. G = G(p) is a large integer. M is a large integer and tends to ∞ at the end. C, c > 0: constants that may depend on ε_0, θ, g, p, G and on the family 𝓘_out below, but not on M. C(p): constants that depend only on p and the absolute constants. C_a: absolute constants, which do not depend on θ, g, p, G, M, 𝓘_out (they may depend on ε_0).

**Main sites.** r_λ := X^{λ−M} and Λ_λ := r_λΛ for 0 ≤ λ < M ("layer λ"). For c = r_λe^{it_r} put d(c) := r_λd_r; so r_λ/p² ≤ d(c) ≤ r_λ/p, and |c−c′| ≥ max(d(c),d(c′)) for different sites. P_λ(z) := ∏_{c∈Λ_λ}(1−z/c).

**Clusters.** 𝒯 := {Σ_{i=1}^G8^{−i}η_i: η_i ∈ {0,1}} ⊂ [0,1/7]. Two different points of 𝒯 whose first different digit is the i-th one have a distance in [(6/7)8^{−i},(8/7)8^{−i}]. The clusters I are: (i) for every main site c and every τ ∈ 𝒯 the cluster with centre c_I := c+d(c)τ/10 and radius s_I := ε_08^{−G}d(c)/10; the one with τ = 0 is the *main cluster* I_c; (ii) the *central cluster* I_0 with centre 0 and radius s_{I_0} := ε_0r_0; (iii) a finite family 𝓘_out (possibly empty, fixed before M → ∞) of *outer clusters*, |c_I| ≥ 2, s_I ≤ 1/(100p), such that (2.1) holds for all pairs of clusters and
 (2.0) Σ_{I′∈𝓘_out, I′≠I}s_{I′}/|c_I−c_{I′}| ≤ 1 for every cluster I.
λ(I) is the number of the layer to which I belongs, λ(I_0) := −1, λ(I) := M for I ∈ 𝓘_out. There are ≤ CM clusters; those of the kinds (i), (ii) lie in |z| < 1. For I ≠ I′
 (2.1) |c_I−c_{I′}| ≥ (3/4)max(s_I,s_{I′})/ε_0 (clear for the kinds (i), (ii)).
With R_I := s_I/(4ε_0) this gives |c_I−c_{I′}| ≥ 3max(R_I,R_{I′}): the discs B(c_I,R_I) are disjoint, and B(c_I,2R_I) does not meet B(c_{I′},R_{I′}).

**States.** A state is a pair (λ,S), 0 ≤ λ < M, S ⊊ Λ_λ. (Meaning: the main clusters of all sites in 𝒱 = 𝒱(λ,S) := Λ_0∪…∪Λ_{λ−1}∪S have got their second node.) Put u_S(z) := ∏_{c∈S}(1−z/c), v_S := P_λ/u_S,
 Π(z) := Σ_{c∈𝒱}log|1−z/c|, Π^{(c)} := Π without the term of c ∈ 𝒱, y(λ,S) := −2λ−max_{c∈Λ_λ∖S}log|u_S(c)|.
**Levels.** For c ∈ Λ_λ: β_{I_c} := −2λ+Σ_{λ′<λ}log|P_{λ′}(c)|. For the other clusters I: β_I := g_I+max{y(λ,S)+Π_{(λ,S)}(c_I)+|λ−λ(I)|}, the maximum over all states (λ,S). Here g_I := g for I ≠ I_0, and g_{I_0} := g+C_1(p), C_1(p) := sup{|Π_{(λ,S)}(z)|: |z| ≤ 2s_{I_0}, all states} ≤ Σ_λ4pε_0X^{−λ} ≤ 8p²ε_0 (the radius of the central cluster is not small compared with r_0/p, therefore Π is not nearly constant on it).
For a state (λ,S) and a cluster I put
 Υ_I := β_I−Π(c_I)−y(λ,S), if I is not a main cluster I_c with c ∈ 𝒱; Υ_{I_c} := β_{I_c}+log(|c|/(3s_{I_c}))−Π^{(c)}(c)−y(λ,S) for c ∈ 𝒱.

**Lemma 5.** Let G ≥ G_0(p). (The constants C may depend on max{|c_I|: I ∈ 𝓘_out}.) For every state (λ,S), k := λ(I)−λ:
 (a) Υ_{I_c} = max_{Λ_λ∖S}log|u_S|−log|u_S(c)| ≥ 0 for c ∈ Λ_λ∖S, with equality for at least one c. All other clusters I satisfy Υ_I ≥ g/2−1+|k|.
 (b) Υ_I ≤ C(1+|k|)². If k ≥ 0, then Υ_I ≥ ck²−C(1+k), and Υ_{I′} ≤ Υ_I+C(1+k)(1+(λ(I′)−λ(I))^+)² for every cluster I′ with λ(I′) ≥ λ−1.
 (c) |β_I| ≤ CM²; β_{I_0} ≤ C; y(λ,S) = −2λ+O(C).

## 3. The polynomial w and the set K

B_I := closed disc with centre c_I and radius s_I, 𝒟 := ⋃B_I, 𝔤 := Green function of ℂ∖𝒟 with pole ∞, ω_I := harmonic measure of ∂B_I from ∞. N_0 := M⁴/min_Iω_I, D_I := ⌈N_0ω_I⌉ ≥ M⁴, N := ΣD_I ≤ 2N_0. In a neighbourhood of B_I we use ζ := (z−c_I)/s_I and Λ_1 := 1/(2ε_0) = 2R_I/s_I. By reflection 𝔤 is harmonic for Λ_1^{−1} < |ζ| < Λ_1, and
 𝔤 = ω_Ilog|ζ|+Σ_{k≥1}Re(a_kζ^k−ā_kζ^{−k}).
On |ζ| = r ∈ (1,Λ_1) 𝔤 ≥ 0 has mean ω_Ilog r; hence |a_k|(r^k−r^{−k}) ≤ 2ω_Ilog r and
 (3.1) |a_k| ≤ 4ω_I(logΛ_1)Λ_1^{−k}; |𝔤/ω_I−log|ζ|| ≤ ε_1 for 3/4 ≤ |ζ| ≤ 2, ε_1 := C_aε_0log(1/ε_0); 𝔤 ≥ ω_I for Λ_1/32 ≤ |ζ| ≤ Λ_1/16

**Lemma 6.** For large M there is a polynomial Q of degree N which has D_I zeros on each circle |z−c_I| = s_I/2 and no other zeros, and a number E ∈ [1,CM²] with N_0𝔤−3E ≤ log|Q| ≤ N_0𝔤−E on {|z| ≤ R_out: |z−c_I| ≥ 3s_I/4 for all I}, R_out := 2+max|c_I|.

**The polynomial w.** In B(c_I,R_I) we prescribe the zero-free analytic function
 h_I(z) := e^{−β_I}∏_{λ′<λ(I)}P_{λ′}(c_I)/P_{λ′}(z), |log|h_I|| ≤ CM².
Let Γ_I be one of the circles |ζ| = Λ_1/32, |ζ| = Λ_1/16; on them |Q| ≥ exp(N_0ω_I−3E) ≥ e^{M⁴/2}, and B(c_I,R_I) contains no zeros of Q outside |ζ| ≤ ½. Put
 L_I(z) := (1/2πi)∮_{Γ_I}h_I(ξ)(Q(ξ)−Q(z))/(Q(ξ)(ξ−z))dξ, w := Q−Σ_IL_I.
L_I is a polynomial of degree ≤ N−1 and does not depend on the choice of Γ_I. With K_I(z) := (1/2πi)∮_{Γ_I}h_I(ξ)dξ/(Q(ξ)(ξ−z)) we have L_I = h_I−QK_I inside Γ_I and L_I = −QK_I outside Γ_I. For a given z choose the circles Γ_I such that dist(z,Γ_I) ≥ Λ_1s_I/64; then 𝒦 := ΣK_I satisfies |𝒦(z)| ≤ e^{−M³}. So
 (3.2) w = (1+𝒦)Q outside all Γ_I, w = (1+𝒦)Q−h_I inside Γ_I.
For |ζ| ≤ 3/4 we have log|Q| ≤ N_0ω_I(log(3/4)+ε_1) ≤ −M⁴/5 (maximum principle), so w ≠ 0 there; and w ≠ 0 if |z−c_I| ≥ Λ_1s_I/32 for all I, because |Q| ≥ e^{M⁴/2} there. In the annulus ½ < |ζ| < R_I/s_I Q has a D_I-th root, Q = Φ_I^{D_I}, Φ_I analytic with winding number 1. With Ξ_I := ((1+𝒦)/h_I)^{1/D_I}Φ_I
 (3.3) w = h_I·(Ξ_I^{D_I}−1) for 3/4 < |ζ| < Λ_1/32.
By Lemma 6, (3.1) and D_I ≥ M⁴, |log|Ξ_I/ζ|| ≤ 2ε_1 for 3/4 ≤ |ζ| ≤ 2. So the analytic function log(Ξ_I/ζ) has a derivative ≤ C_aε_1 in 0.8 ≤ |ζ| ≤ 1.9, and
 (3.4) |Ξ_I(z)−Ξ_I(z′)| = (1+O(C_aε_1))|z−z′|/s_I for 0.8 ≤ |ζ|, |ζ′| ≤ 1.9; Ξ_I is univalent there and its image contains {0.9 ≤ |ξ| ≤ 1.7}.
Therefore w has exactly the N simple zeros x_{I,l} := Ξ_I^{−1}(e^{2πil/D_I}), 0 ≤ l < D_I.

**The set K.** E_{I,l} := Ξ_I^{−1}({re^{2πil/D_I}: |r−1| ≤ θ/D_I}) ("leaves"; small analytic arcs containing x_{I,l}), K := ⋃E_{I,l}. We write i = (I,l), x_i, E_i, i ∈ I. δ_I := s_I/D_I. By (3.4) diam E_i ∈ [1.9θδ_I,2.1θδ_I], |x_i−x_{i′}| ≥ 3.9δ_I·|l−l′| (cyclic distance |l−l′| ≤ D_I/2) for two leaves of I.

**Level functions.** For a state (λ,S) and a cluster I let
 ℓ_I(z) := −log|h_I(z)|−Π(z) = β_I+Σ_{λ′<λ(I)}(log|P_{λ′}(z)|−log|P_{λ′}(c_I)|)−Π(z) (z ∈ B(c_I,R_I)),
and for I = I_c, c ∈ 𝒱, let ℓ_I be the same expression with Π^{(c)} instead of Π, plus log(|c|/(3s_I)). In all cases ℓ_I(c_I) = y(λ,S)+Υ_I. ℓ_I is harmonic in B(c_I,R_I), because no site different from c_I lies in B(c_I,2R_I). With k := λ(I)−λ:
 (3.5) |ℓ_I(z)−ℓ_I(c_I)| ≤ C(1+k^+) in B(c_I,R_I/2); |ℓ_I(z)−ℓ_I(c_I)| ≤ C_a+k^+/8 for |z−c_I| ≤ 2s_I, if I ≠ I_0 and G ≥ G_1(p); ℓ_{I_0}(z) ≥ y(λ,S)+g+|k| for |z| ≤ 2s_{I_0}.

**Lemma 7.** Let G ≥ G_1(p). Let x_i′ ∈ E_i be arbitrary for all leaves i, let (λ,S) be a state, and for every site c ∈ 𝒱(λ,S) let y_c be a point of a leaf of the main cluster I_c. Put
 F(z) := −log|w(z)|+Σ_ilog(|z−x_i|/|z−x_i′|)+Σ_{c∈𝒱}log(|c|/|z−y_c|).
There are numbers τ_I with |τ_I−τ_{I′}| ≤ C_a+|λ(I)−λ(I′)|/4 such that for i ∈ I, z ∈ B(x_i,δ_I):
 (a) |F(z)+log|z−x_i′|−(ℓ_I(z)+log δ_I+τ_I)| ≤ C_a, if I ≠ I_c for all c ∈ 𝒱;
 (b) F(z)+log|z−x_i′| ≥ ℓ_I(z)+log δ_I+τ_I−C_a, if I = I_c, c ∈ 𝒱.

## 4. The Leja sequence of K (to be proved under the bound N ≤ e^{M/4}, which follows from Section 5 for p ≥ p_0)

ϱ_μ := r_μX^{1/2} (−1 ≤ μ ≤ M−1, r_{−1} := r_0/X), so {|z| = ϱ_μ} separates the layers μ and μ+1; ϱ_M := ∞. By Harnack chains: a positive harmonic function outside the discs B(c_I,R_I/2) in a region ϱ_μX^{−j} < |z| < ϱ_μX^j changes at most by a factor C_j between points with distance ≥ cϱ_μ from the boundary circles of the region and outside the discs B(c_I,R_I/2) or on their boundaries (h > 0 being harmonic up to B(c_I,2s_I)).

Let (x_t)_{t≥0} be an arbitrary Leja sequence of K (x_0 ∈ K arbitrary). A visit x_t is a *first visit* if the leaf of x_t contains none of x_0, …, x_{t−1}.

**Proposition 8.** Let M ≥ M_0. The first pM visits that are not first visits take place in the main clusters, exactly one in each of them, layer after layer (λ = 0, 1, …, M−1). When a second visit takes place in the layer λ, all leaves of all clusters I with λ(I) ≤ λ+1 have already been visited.

## 5. The number of nodes and the depth

(ω_I: Section 3; C_a, P_0 as in Section 2.)

**Lemma 9.** min_Iω_I ≥ c·exp(−C_aP_0M/√p). Hence N ≤ exp(C_aP_0M/√p+5log M) for large M.

**Proposition 10.** Let p ≥ p_0 (absolute) and M ≥ M_0. Let (x_t) be an arbitrary Leja sequence of K, and let x_n be the visit number pM among the visits which are not first visits. Then n = N+pM−1, log n ≤ C_aP_0M/√p+6log M, all leaves have been visited before the time n, and for every leaf i of the central cluster and the first node x_k ∈ E_i (k < n)
 |w_n′(x_k)| ≤ e^{−M}‖w_n‖_K.

## 6. Uniform perfectness

**Lemma 11.** Let 𝓘_out = ∅. Then the set K of Section 3 is uniformly perfect with an absolute constant κ_a > 0 (depending on ε_0, θ only).

## 7. One uniformly perfect set for all exponents: proof of Theorem 12

**Lemma 13 (one step).** Let K′ be a finite union of pairwise disjoint (non-degenerate) analytic arcs, uniformly perfect with constant κ′; let A ≥ 1, and let η > 0 be sufficiently small (depending on K′). There are a set K″ which is again a finite union of disjoint analytic arcs and a number n ≥ A such that
 (i) the Hausdorff distance of K′ and K″ is ≤ η;
 (ii) every Leja sequence of K″ satisfies min_{k<n}|w_n′(x_k)| ≤ n^{−A}‖w_n‖_{K″};
 (iii) for z ∈ K″ and 0 < r ≤ diam K″ there is z′ ∈ K″ with κr ≤ |z−z′| ≤ r, where κ = (1−η)κ′ for r ≥ η and κ = κ_a > 0 is absolute for r ≤ η.

**Construction.** K^{(0)} := [0,1]. Given K^{(j)} (and for j ≥ 1 the number n_j of (ii) with A = j), choose η_{j+1} ≤ min(2^{−j−4},η_j/4) so small that Lemma 13 can be applied to K^{(j)} and, for j ≥ 1, that the following holds:
 (7.1) if K̃ is compact with Hausdorff distance ≤ 2η_{j+1} from K^{(j)}, then every Leja sequence of K̃ satisfies min_{k<n_j}|w̃_{n_j}′(x̃_k)| ≤ 2n_j^{−j}‖w̃_{n_j}‖_{K̃}.
(To be proved: such a number exists.) Now let K^{(j+1)} be the set of Lemma 13 for K^{(j)}, η_{j+1}, A = j+1.

To be proved: K^{(j)} converges in the Hausdorff metric to a compact set K, which is uniformly perfect and has the property of Theorem 12.
