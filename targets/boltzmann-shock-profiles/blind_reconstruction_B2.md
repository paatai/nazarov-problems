Curated by Paata Ivanisvili

# Blind reconstruction B2 of `targets/boltzmann-shock-profiles` (problem N183), Theorem 5, level 1

Statements file: `blind_statements_A2.md`, md5 c364fdaca58e62d7a8b304ddf9fa529f. Tuesday 22 December 2026, start 05:08 PT, first version 07:44 PT, final version 08:02 PT. Of this folder I opened only that file. **Level 1**: the hints file was not opened. Programs (evidence only): `code_blind_B2/`.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| S1 (energy bound) | **VALID**, complete proof | Section 2 |
| S2 (weak limits) | **VALID**, complete proof | Section 3 |
| Truncated existence: orbit from the supersonic to the subsonic equilibrium at every Mach number, entropy production bounded uniformly in the truncation | **VALID**, complete proof for a finite velocity model of my choice | Sections 4, 5, 8 |
| Theorem 5 (a) | **VALID** | Sections 7, 9 |
| Theorem 5 (b) | **VALID** | Sections 6, 7, 9 |
| Theorem 5 (c) | **VALID** | Sections 7, 9 |

No correction to the statements is needed. Imported: the four standard properties (C1)–(C4) of the Conley index (Section 5.1). Everything else is proved here.

*Route.* For axisymmetric f a collision conserves only the ξ-momentum and the energy, and in the variables ξ, q = |v_⊥|² its outcome has a two-dimensional density. So there is a finite velocity model on the lattice ξ ∈ h(ℤ+½), q ∈ h²ℤ_{≥0} with exact conservation laws, an exact H-theorem, discrete Maxwellians as the only equilibria, and *all* lattice points of a two-dimensional region as outcomes (no arithmetic of spheres). It is a system of ODEs with ξ ≠ 0. If the energy flux E is raised at fixed j, P beyond (25/16)P²/j, there is no equilibrium any more; so the Conley index of the set of all bounded orbits is trivial. The two equilibria at the given fluxes are hyperbolic, with unstable dimensions k and k−1; hence there must be an orbit between them. S1 and a fourth moment bound hold uniformly for these models. The limit is taken for fixed s: the velocity averages are Lipschitz in s, and for almost every s the entropy production and the inequality jE > P² exclude concentration.

---

## 1. Conventions

*Scaling.* If ξ∂_sf = ρ^{-1}Q(f,f), then A f(s,v/U) solves the same equation; the fluxes become AU⁴j, AU⁵P, AU⁶E. So we may assume j = P = 1. Then E = e := jE/P², and with θ = T_-/u_-², e = (1+5θ)/(1+θ)² ; for 0 < θ < 3/5 this increases from 1 to 25/16. So the hypothesis is exactly **1 < e < 25/16**. Maxwellians with ρ, T > 0 and fluxes (1,1,e'), e' > 1: u+T/u = 1, u²+5T = e', i.e. T = u(1−u), 4u²−5u+e' = 0. For 1 < e' < 25/16 there are exactly two, u_∓ = (5±√(25−16e'))/8, ¼ < u_+ < 5/8 < u_- < 1; for e' > 25/16 there is none. c² = 5T/3 < u² iff u > 5/8, so u_- is supersonic, u_+ subsonic; T_+−T_- = (u_+−u_-)(1−u_+−u_-) = (u_-−u_+)/4 > 0.

*Direction of the shock.* For a Maxwellian M = exp(α+βξ+γ|v|²), γ = −1/(2T), with fluxes λ = (1,1,e'), put H(M) = ∫ξM log M dv = (α,β,γ)·λ, and ∫ξM dv = 1. Along the branch M_±(e') we get dH = (α,β,γ)·dλ+λ·d(α,β,γ), and λ·d(α,β,γ) = d∫ξM = 0; so dH/de' = γ = −1/(2T_±). At e' = 25/16 both branches meet. As T_- < T_+: **H(M_-) > H(M_+)** for 1 < e' < 25/16.

*Reduced variables.* z = (ξ,q) ∈ Z = ℝ×[0,∞), q = |v_⊥|², |v|² = ξ²+q; dv = π dξdq for axisymmetric integrands. An axisymmetric measure on ℝ³ is identified with a measure on Z. For z, z_* let ⟨·⟩ be the mean over the angle θ between v_⊥ and v_{*⊥} and over σ ∈ S², and let m_{z,z_*} be the *outcome measure*

∫F dm_{z,z_*} = ⟨|v−v_*| F(z',z_*')⟩, total mass r(z,z_*) = ⟨|v−v_*|⟩.

For axisymmetric f, φ (f a finite measure with finite second moment, φ bounded, say)

(1.1) ∫Q(f,f)φ dv = ½∬f(dz)f(dz_*)∫(φ(z')+φ(z_*')−φ(z)−φ(z_*))dm_{z,z_*}.

We write w = v−v_*, V = (v+v_*)/2, W = ∫|v_⊥|²f dv = ∫q f, m_k = ∫|v|^kf dv.

**Lemma 1.** Let a(dt;q,q_*) be the law of t = |v_⊥+v_{*⊥}|² = q+q_*+2√(qq_*)cos θ, and S(r) = q+q_*+(ξ−ξ_*)²/2−2r². Then

(1.2) ∫F dm_{z,z_*} = ∫dr∫a(dt;q,q_*)1[0≤t<2S(r)] (1/π)∫_0^πdφ F((V_1+r,q'),(V_1−r,S(r)−q')), q' = S(r)/2+½√(t(2S(r)−t))cos φ.

In particular the law of ξ' under m_{z,z_*} has a density ≤ 1. If (q,q_*) ≠ (0,0), the law of z' has the density κ(z,z_*,z') = 2∫a(t;q,q_*)a(t;q',q_*')dt (with q_*' = S(ξ'−V_1)−q' ≥ 0), where a(t;·,·) is the density of a (for q = 0 or q_* = 0 the first factor is the unit mass at t = q+q_*).

*Proof.* r = |w|σ_1/2 is uniform on [−|w|/2,|w|/2] and |w|dσ gives dr; |w|² = (ξ−ξ_*)²+2(q+q_*)−t, so |r| < |w|/2 iff t < 2S(r). |V_⊥| = √t/2, and |w_⊥'|²/4 = |w|²/4−r² = (2S(r)−t)/4; hence |v_⊥'|² = t/4+(2S−t)/4+½√(t(2S−t))cos φ with a uniform angle φ. For fixed S = q'+q_*' the density of q' is 2/(π√(t(2S−t)−(2q'−S)²)), and t(2S−t)−(2q'−S)² = 4q'(S−q')−(t−S)²; the density of a(dt;q',S−q') is 1/(π√(4q'(S−q')−(t−S)²)). So the density of q' is 2a(t;q',S−q'). ∎

---

## 2. S1

**Proof of S1** for f as in the statement (positive, smooth, rapidly decreasing uniformly in s; ∫ξ²f = P for all s). All integrals below may be differentiated in s.

*Step 1: averages.* For φ = |ξ| we have |∫ξφf| ≤ P. For fixed v, v_*, ⟨|V_1+|w|σ_1/2|⟩_σ ≥ (|w|/2)⟨|σ_1|⟩ = |w|/4 (by the symmetry σ → −σ and convexity), so ⟨|ξ'|+|ξ_*'|⟩_σ ≥ |w|/2, and |w|(|ξ|+|ξ_*|) ≤ |w|²/4+(|ξ|+|ξ_*|)². Hence

(2.1) d/ds∫ξ|ξ|f = (2ρ)^{-1}∬|w|ff_*⟨|ξ'|+|ξ_*'|−|ξ|−|ξ_*|⟩ ≥ (2ρ)^{-1}∬ff_*(|w|²/4−2ξ²−2ξ_*²) ≥ W/4−2P,

because ∬ff_*|w_⊥|² = 2ρW by axisymmetry. Integration over [s,s+1] gives ∫_s^{s+1}W ≤ 16P for all s.

*Step 2: Duhamel.* ν(f)(v)/ρ ≥ |v_⊥|: the average of v_⊥−v_{*⊥} with respect to f_*/ρ is v_⊥. As f is bounded, for ξ > 0

f(s_0,v) = ∫_0^∞(ρ^{-1}Q^+(f,f))(s_0−τ,v)ξ^{-1}exp(−ξ^{-1}∫_{s_0−τ}^{s_0}ν/ρ)dτ,

and for ξ < 0 the same with s_0+τ and |ξ|. With g_τ(z) = (q/|ξ|)exp(−τ√q/|ξ|) therefore

(2.2) W(s_0) ≤ Σ_±∫_0^∞dτ ρ^{-1}∬ff_*(s_0±τ)∫g_τ(z')dm_{z,z_*}.

*Step 3: the kernel.* Let 𝓔 = |v|²+|v_*|². Then |ξ'|² ≤ 𝓔, q' ≤ 𝓔, and the law of ξ' has density ≤ 1. For fixed ξ', with y = √q'/|ξ'|, g_τ = |ξ'|y²e^{−τy} ≤ |ξ'|/τ² (as y²e^{−y} < 1), and g_τ ≤ 𝓔/|ξ'|. So

(2.3) ∫g_τ(z')dm_{z,z_*} ≤ 2∫_0^{√𝓔}min(𝓔/x,x/τ²)dx ≤ C𝓔ℓ(τ), ℓ(τ) = 1+log(1/τ) for τ ≤ 1, τ^{-2} for τ ≥ 1.

(For τ ≤ 1 split at x = τ√𝓔.) As ρ^{-1}∬ff_*𝓔 = 2(W+P), (2.2) gives W(s_0) ≤ CΣ_±∫_0^∞ℓ(τ)(W+P)(s_0±τ)dτ. Let M = sup W, finite by hypothesis. For 0 < δ < 1 the part τ ≤ δ is ≤ C(∫_0^δℓ)(M+P), the part τ > δ is ≤ CΣ_{k≥0}ℓ(δ+k)·17P by Step 1. Choose δ (absolute) with 2C∫_0^δℓ ≤ ½: M ≤ C_0'P, and ∫|v|²f = P+W ≤ C_0P. ∎

---

## 3. S2

**Lemma 2.** x ≤ Ky+Φ(x,y)/log K for x, y ≥ 0, K > 1, where Φ(x,y) = (x−y)log(x/y) (Φ(x,0) = ∞ for x > 0, Φ(0,0) = 0). (If x > Ky, then Φ ≥ (x−y)log K.) ∎

**Proof of S2.** Let D̂(g) = ∭|w|Φ(g'g_*',gg_*), D̂(g_k) ≤ C_*. For a bounded measurable F ≥ 0 on ℝ⁶ let 𝒜F(v,v_*) = |w|∫F(v',v_*')dσ. By Lemma 2 and the invariance of |w|dσdvdv_* under (v,v_*) ↔ (v',v_*'), for F ∈ C_c(ℝ⁶), F ≥ 0,

∬|w|F g_kg_{k*} ≤ K∬g_kg_{k*}𝒜F+C_*‖F‖_∞/log K.

|w|F and 𝒜F are continuous with compact support ((v,v_*) and (v',v_*') have the same energy). So with g_k⊗g_k → μ⊗μ narrowly the inequality holds for μ⊗μ, first for F ∈ C_c, then (monotone limits) for F = 1_O, O open. Let A ⊂ ℝ⁶ be a Borel set with Π(A) := ∬μ(dv)μ(dv_*)𝒜1_A = 0. The measure Π is locally finite, so for every y there are open O_i ⊃ A_y := A∩{|v|+|v_*| < y} with Π(O_i) → 0; we get ∬_{A_y}|w|μμ ≤ C_*/log K for every K and y, hence

(3.1) Π(A) = 0 ⟹ ∬_A|w|dμdμ_* = 0.

Let μ be no Dirac mass. Then ν(v) = ∫|v−v_*|dμ_* ∈ (0,∞] for every v. Let B be a Lebesgue null set in ℝ³. (3.1) for A = B×ℝ³ gives: μ(B) = 0 as soon as ∬dμdμ_*|w|𝐬_{v,v_*}(B) = 0, where 𝐬_{v,v_*} is the uniform probability on the sphere with diameter [v,v_*]. Let b(v) = ∫μ(dv_*)|v−v_*|𝐬_{v,v_*}(B) (Borel, with values in [0,∞]). We must show ∫b dμ = 0, i.e. μ{b > 0} = 0. Again by (3.1), it suffices that ∬dp dp_*|p−p_*|𝐬_{p,p_*}({b > 0}) = 0 for μ⊗μ, and this follows if for all p ≠ p_* and all v_*

(3.2) ∫𝐬_{p,p_*}(dv)|v−v_*|𝐬_{v,v_*}(B) = 0.

The map (v,σ) ↦ y = (v+v_*)/2+|v−v_*|σ/2 is real analytic on the connected manifold (S(p,p_*)∖{v_*})×S², where S(p,p_*) is the sphere with diameter [p,p_*]. Its differential has rank 3 somewhere: moving σ gives the two directions orthogonal to σ, and moving v by a tangent vector η gives a component ½(σ+ŵ)·η in the direction σ, ŵ = (v−v_*)/|v−v_*|; this is ≠ 0 for suitable σ and η, as S(p,p_*) has positive radius. So the rank is 3 off a proper analytic subset, a null set, and the image of the smooth measure is absolutely continuous. This is (3.2). So μ(B) = 0. ∎

*Remark.* The proof uses only (3.1). In Section 7 it is applied to axisymmetric μ and axisymmetric A, B; then all functions above are axisymmetric, and (3.1) for axisymmetric sets is enough.

---
## 4. The finite velocity model

### 4.1 Definition
Parameters: 0 < ε ≤ 1/20, R ≥ 10, δ > 0, h > 0 (h small depending on ε, R). *Domain* 𝒱 = {(ξ,q): ε ≤ |ξ| ≤ 2R, 0 ≤ q ≤ R²}. *Lattice* 𝒵 = {(ξ,q) ∈ 𝒱: ξ ∈ h(ℤ+½), q ∈ h²ℤ}, N = #𝒵.

*Collisions.* 𝒬 is the set of all (z,z_*,z',z_*') ∈ 𝒵⁴ with ξ+ξ_* = ξ'+ξ_*' and |v|²+|v_*|² = |v'|²+|v_*'|². If z, z_*, z' are given in the lattice and ξ_*', q_*' are computed from the conservation laws, then ξ_*' ∈ h(ℤ+½) and q_*' ∈ h²ℤ, because (h(k+½))² = h²(k²+k+¼). So the only restriction for an outcome z' ∈ 𝒵 is z_*' ∈ 𝒱.

*Kernel.* Let p_δ(t,t') = (4πδ)^{-1/2}(e^{−(t−t')²/4δ}+e^{−(t+t')²/4δ}) (heat kernel on [0,∞) with reflection: symmetric, ∫p_δ(t,t')dt' = 1), and

κ_δ(z,z_*,z',z_*') = 2∬a(dt;q,q_*)p_δ(t,t')a(dt';q',q_*').

It is bounded, continuous on [0,∞)⁴ as a function of the four q's (the laws a depend weakly continuously on q, q_*), **positive**, and invariant under z ↔ z_*, z' ↔ z_*' and (z,z_*) ↔ (z',z_*').

*Equation* for G: 𝒵 → ℝ, with ρ = h³ΣG_z:

(4.1) ξ_z dG_z/ds = ρ^{-1}h⁶Σκ_δ(G_{z'}G_{z_*'}−G_zG_{z_*}), sum over all (z_*,z',z_*') with (z,z_*,z',z_*') ∈ 𝒬.

We identify G with the measure f = h³ΣG_zδ_z and put m^{mod}_{z,z_*} = h³Σ_{z'}κ_δδ_{(z',z_*')} (sum over the outcomes of (z,z_*)). By the symmetries of κ_δ, for every φ: 𝒵 → ℝ

(4.2) d/ds∫ξφf = (2ρ)^{-1}∬ff_*∫(φ(z')+φ(z_*')−φ(z)−φ(z_*))dm^{mod}_{z,z_*},

(4.3) for G > 0: d/ds H(G) = −D(G), H(G) = h³Σξ_zG_zlog G_z, D(G) = (4ρ)^{-1}h⁹Σ_𝒬κ_δΦ(G_{z'}G_{z_*'},G_zG_{z_*}) ≥ 0.

So the *fluxes* h³Σξψ(z)G, ψ = (1,ξ,|v|²), are constant. As |ξ| ≥ ε, fluxes (1,1,e') imply for G ≥ 0

(4.4) 1 ≤ ρ ≤ ε^{-2} (1 = (∫ξf)² ≤ ρ∫ξ²f = ρ).

**Lemma 3 (comparison with hard spheres).** Fix ε, R. For a compact set 𝔉 of continuous functions on 𝒱×𝒱 (or of continuous functions F(z,z_*;z',z_*') on 𝒱⁴), extended by 0 for (z',z_*') ∉ 𝒱²,

lim_{δ→0}limsup_{h→0} sup_{F∈𝔉} sup_{z,z_*∈𝒵}|∫F dm^{mod}_{z,z_*}−∫F1_{𝒱²}(z',z_*')dm_{z,z_*}| = 0.

*Proof.* (i) h → 0, δ fixed. ∫F dm^{mod} is the Riemann sum (cells h×h²) of z' ↦ κ_δF1_{𝒱²}. If the sums did not converge uniformly to the integral, there would be h_k → 0, (z_k,z_{*k}) → (z,z_*), F_k → F violating it; the step functions belonging to the sums are bounded and converge for almost every z', namely if z', z_*' ∉ ∂𝒱 for the limit pair (the exceptional z' lie on finitely many curves); dominated convergence is a contradiction. (ii) δ → 0. As 2a(dt';q',S−q')dq' is dt'1[t'<2S] times the law of q' in (1.2), ∫κ_δF1_{𝒱²}dz' is given by (1.2) with t replaced by t', where t' has the law p_δ(t,·) given t. Let δ_k → 0, (z_k,z_{*k}) → (z,z_*), F_k → F. Then t'_k → t in law, and we may assume almost surely. For almost every r we have t ≠ 2S(r) almost surely, and (z',z_*') ∉ ∂(𝒱²)∖{q'q_*' = 0} almost surely: the ξ-conditions exclude finitely many r; the conditions q' = R², q_*' = R² have probability 0 in φ if 0 < t < 2S, and t = 0 has positive probability only for q = q_* = 0, where q' = q_*' = S(r)/2, which excludes finitely many r. So the integrands converge almost everywhere; dominated convergence. ∎

### 4.2 Closed sets
A set A ⊂ 𝒵, A ≠ ∅, is *closed* if z, z_* ∈ A and (z,z_*,z',z_*') ∈ 𝒬 imply z', z_*' ∈ A. If G ≥ 0 and D(G) < ∞, the support of G is closed (κ_δ > 0 and Φ(0,x) = ∞).

**Lemma 4.** Let e_1 > 1. There is h_1(ε,R,e_1) > 0 such that for h ≤ h_1: if G ≥ 0 has fluxes (1,1,e'), e' ≥ e_1, and closed support A, then A = 𝒵.

*Proof.* (The condition on the fluxes is needed: the set of all points with ξ = b_h, for example, is closed.) Let Ξ^+ = {ε_h,ε_h+h,…,b_h} be the positive values of ξ in 𝒵, Ξ = Ξ^+∪(−Ξ^+), and q_m the largest q; h is so small that q_m ≥ R²/2, ε_h ≤ 2ε. A contains a point z_0 = (ξ_0,q_0) with |ξ_0| ≤ 1; otherwise ∫ξ²f > ∫|ξ|f ≥ 1 = ∫ξ²f. Note that elastic exchanges (ξ_1,q_1),(ξ_2,q_2) → (ξ_1,q_1'),(ξ_2,q_2') with q_1+q_2 = q_1'+q_2' belong to 𝒬.

*Case 1: A contains a point (ξ_2,q_2) with q_2 > 0.* (a) *(ξ_0,q) ∈ A for some 0 < q < q_m.* If q_0+q_2 < 2q_m, exchange q with z_0: q' = h² or q' = q_0+q_2−q_m. If q_0 = q_2 = q_m: collide (ξ_0,q_m) with itself, ξ' = ξ_0+r, ξ_*' = ξ_0−r with r = h, or r = 2ε_h if ξ_0 = ±ε_h (so that one of ξ_0±r is ∓ε_h); q'+q_*' = 2q_m−2r², and we may take q' = q_m−h² for the particle at ξ_0+r. Then an exchange with (ξ_0,q_m) gives (ξ_0,q_m−h²). (b) *(ξ_0,q) ∈ A for all lattice q ∈ [0,q_m]:* from (ξ_0,q) twice we get (ξ_0,q±h²), and if an interval [q_1,q_2] of length ≥ h² is reached, (q_1,q_1) → (q_1−h²,q_1+h²) and (q_2,q_2) → (q_2−h²,q_2+h²) enlarge it. (c) By exchange with (ξ_0,·) and (b), every ξ that occurs in A occurs with all q; let A_* be the set of these ξ. (d) If ξ_1, ξ_2 ∈ A_*, ξ', ξ_*' ∈ Ξ, ξ'+ξ_*' = ξ_1+ξ_2 and |ξ_1−ξ_2|, |ξ'−ξ_*'| ≤ R, then ξ', ξ_*' ∈ A_*: q'+q_*' = q_1+q_2+d with d = (ξ_1−ξ_2)²/2−(ξ'−ξ_*')²/2 ∈ [−R²/2,R²/2]∩h²ℤ, and q_1+q_2 may be any lattice number in [0,2q_m]; as q_m ≥ R²/2, we can choose q'+q_*' = q_m and q' = h², and then use (c). (e) A_* = Ξ: by symmetry ξ_0 > 0. If ξ_0 is not an end of Ξ^+, (d) gives ξ_0±h, and an interval {x,…,y} ⊂ A_*∩Ξ^+ of length ≥ 2h is enlarged by (x,x+h) → (x−h,x+2h), (y,y−h) → (y+h,y−2h). If ξ_0 = ε_h: (ε_h,ε_h) → (3ε_h,−ε_h), and 3ε_h is not an end. (ξ_0 = b_h > 1 is excluded.) So Ξ^+ ⊂ A_*. (3ε_h,ε_h) → (4ε_h+x,−x) for x ∈ Ξ^+, x ≤ R/2−2ε_h, gives negative values, and the same enlargement gives −Ξ^+. So A = 𝒵.

*Case 2: q = 0 on A.* If (ξ_1,0), (ξ_2,0) ∈ A have the same sign and ξ_1−ξ_2 ≥ 2h, then ξ' = ξ_1−h, ξ_*' = ξ_2+h, q'+q_*' = 2h(ξ_1−ξ_2)−2h² ≥ 2h² is allowed; contradiction. So A∩{ξ>0} ⊂ {x_1,x_1+h}, A∩{ξ<0} ⊂ {−x_2,−x_2−h}. If both are non-empty and contain points y_1 > ε_h and −y_2 < −ε_h, then (y_1,−y_2) → (y_1−h,−y_2+h), q'+q_*' > 0, is a contradiction. So, up to displacements ≤ h, f is a mass α at x_1 and a mass β at −ε, or a mass α at ε and a mass β at −x_2 (α, β ≥ 0). In the first case j = αx_1−βε, P = αx_1²+βε², E = αx_1³−βε³ up to errors ≤ C(R)hρ, so

jE−P² = −αβx_1ε(x_1+ε)²+O(C(R)hε^{-4}) ≤ C(R)hε^{-4},

and the second case is the same with x_1 ↔ ε. For small h this contradicts jE−P² = e'−1 ≥ e_1−1. ∎

**Lemma 5 (equilibria).** Let h ≤ h_1. G > 0 satisfies D(G) = 0 iff G = 𝓔_a := exp(a·ψ(z)), a = (α,β,γ) ∈ ℝ³.

*Proof.* D(G) = 0 means φ(z)+φ(z_*) = φ(z')+φ(z_*') on 𝒬, φ = log G. Exchanges show that φ(ξ,·) is affine with a slope γ that does not depend on ξ. Put b(ξ) = φ(ξ,0)−γξ². By step (d) above, b(ξ_1)+b(ξ_2) = b(ξ')+b(ξ_*') if ξ_1+ξ_2 = ξ'+ξ_*' and the differences are ≤ R. So b is affine on Ξ^+ and on −Ξ^+, b = α_±+β_±ξ, and (3ε_h,ε_h) → (4ε_h+x,−x) for two values of x gives α_+−β_+x = α_-−β_-x twice, so α_+ = α_-, β_+ = β_-. ∎

---

## 5. Orbits of the finite model

In this section ε, R, δ, h ≤ h_1 are fixed; C may depend on them. Fix 1 < e < 25/16, e_0 = 2, Λ = {(1,1,e'): e ≤ e' ≤ e_0}. *Orbit* means a solution of (4.1) on all of ℝ.

**Lemma 6.** (i) The set of all a ∈ ℝ³ such that 𝓔_a has fluxes in Λ is compact. (ii) There are 0 < c_0 < C_0 such that every orbit with fluxes in Λ and inf_{s,z}G > 0, sup G < ∞ satisfies 2c_0 ≤ G_z(s) ≤ C_0/2 for all s, z.

*Proof.* (i) Closedness is clear. Let |a_k| → ∞. By (4.4) the 𝓔_{a_k} are bounded, so for a subsequence they converge to some G ≥ 0, G ≠ 0, with fluxes in Λ and G_{z'}G_{z_*'} = G_zG_{z_*} on 𝒬. Its support is closed; by Lemma 4 G > 0, so a_k·ψ(z) converges for every z ∈ 𝒵, and a_k converges; contradiction. (ii) The upper bound is (4.4). The α- and ω-limit sets of such an orbit are non-empty compact invariant sets in {G > 0}, on which H is constant; so they consist of equilibria 𝓔_a, and ∫_ℝD ds ≤ 2max|H(𝓔_a)| ≤ C by (i). If the lower bound fails, there are such orbits G^k and z_0 with G^k_{z_0}(0) → 0. The right-hand side of (4.1) is smooth for ρ ≥ 1, so a subsequence converges locally uniformly to an orbit G ≥ 0 with fluxes in Λ, and ∫D(G)ds ≤ C (Fatou; D is lower semicontinuous with values in [0,∞]). So D(G(s)) < ∞ for almost every s, the support of G(s) is closed, and G(s) > 0 by Lemma 4. But the loss term in (4.1) is ≤ CG_z, so ξ_zdG_z/ds ≥ −CG_z: if ξ_{z_0} > 0, G_{z_0}(0) ≥ e^{−C|s|}G_{z_0}(s) for s < 0; if ξ_{z_0} < 0, the same for s > 0. As G_{z_0}(0) = 0, G_{z_0} vanishes on a half-line; contradiction. ∎

**Lemma 7 (hyperbolicity).** Let 𝓔 = 𝓔_a, 𝒥(a) = h³Σξψψ^T𝓔_a (a symmetric 3×3 matrix), det 𝒥(a) ≠ 0. Let X = {Y ∈ ℝ^𝒵: h³Σξψ(z)Y_z = 0}. Then 𝓔 is a hyperbolic rest point of (4.1) in the invariant affine space 𝓔+X, and its unstable space has the dimension k−n_-(𝒥(a)), where k = #{z ∈ 𝒵: ξ_z < 0} and n_- is the number of negative eigenvalues.

*Proof.* As the collision term vanishes at 𝓔, the linearization is ξdY/ds = ρ^{-1}LY; with Y = 𝓔g, (LY)_z = h⁶Σκ_δ𝓔_z𝓔_{z_*}(g'+g_*'−g−g_*). Put ⟨Y,Ỹ⟩ = h³ΣYỸ/𝓔 and B(Y,Ỹ) = ⟨ξY,Ỹ⟩. L is symmetric for ⟨·,·⟩, ⟨LY,Y⟩ = −¼h⁹Σκ_δ𝓔𝓔_*(g'+g_*'−g−g_*)² ≤ 0, with equality iff Y ∈ 𝒩 := span{𝓔ψ_i} (Lemma 5 for φ = g). B has signature (N−k,k); X is the B-orthogonal complement of 𝒩, and B restricted to 𝒩 has the matrix 𝒥(a), which is nondegenerate. So ℝ^𝒵 = 𝒩⊕X, B|_X is nondegenerate with exactly k−n_-(𝒥) negative directions, and X∩𝒩 = 0. If iτ, τ ∈ ℝ, is an eigenvalue on X, ρ^{-1}LY = iτξY, 0 ≠ Y ∈ X⊗ℂ, then ρ^{-1}⟨LY,Ȳ⟩ = iτB(Y,Ȳ) is real and imaginary, so ⟨LY,Ȳ⟩ = 0 and Y ∈ 𝒩⊗ℂ; contradiction. So 𝓔 is hyperbolic. Along solutions of the linear equation d/ds B(Y,Y) = 2ρ^{-1}⟨LY,Y⟩ < 0 for Y ∈ X∖0. If Y(s) → 0 for s → −∞, then B(Y(0),Y(0)) < 0; if Y(s) → 0 for s → +∞, then B(Y(0),Y(0)) > 0. So B is negative on the unstable, positive on the stable space; these spaces span X, so the dimension of the unstable one is the number of negative directions of B|_X. ∎

### 5.1 The Conley index
For a continuous flow on a locally compact metric space a compact set N is *isolating* if its maximal invariant subset Inv(N) lies in the interior of N. To S = Inv(N) belongs a homotopy type h(S) of pointed spaces, the index. Imported facts, with the numbers in D. Salamon, *Connected simple systems and the Conley index of isolated invariant sets*, Trans. Amer. Math. Soc. 291 (1985), 1–41 (checked there; originally C. Conley, CBMS Regional Conf. 38, 1978):
- (C1) h(S) depends only on S and the flow near S (Definition 4.9, Theorem 4.10); h(∅) is the type 0̄ of a point.
- (C2) h(S_1∪S_2) = h(S_1)∨h(S_2) for disjoint isolated invariant sets with S_1∪S_2 = S (Theorem 5.8).
- (C3) h of a hyperbolic rest point with unstable dimension m is the pointed sphere Σ^m (index pair (B^m×B^{d−m},S^{m−1}×B^{d−m}) for the linear flow, and the theorem of Hartman–Grobman).
- (C4) If φ_τ, τ ∈ [τ_1,τ_2], is a continuous family of flows and N is isolating for every φ_τ, then h(Inv(N,φ_τ)) does not depend on τ (Theorem 6.7 and the remark after its proof; the parameter space there is a compact, connected, locally contractible metric space).

**Theorem A.** Suppose that (E0) no 𝓔_a has the fluxes (1,1,e_0); (E1) exactly two, 𝓔_-, 𝓔_+, have the fluxes (1,1,e), and 𝒥 is positive definite at 𝓔_- and has the signature (2,1) at 𝓔_+; H(𝓔_-) > H(𝓔_+). Then there is an orbit G > 0 with fluxes (1,1,e), G(s) → 𝓔_∓ for s → ∓∞, and ∫_ℝD(G)ds = H(𝓔_-)−H(𝓔_+).

*Proof.* The three functionals h³Σξψ_iG are linearly independent; let G^{e'} be affine in e' with fluxes (1,1,e'). In the fixed space X consider for e' ∈ [e,e_0] the equation for Y = G−G^{e'}, multiplied by a cut-off function which is 1 near the compact set of all Y with c_0 ≤ G^{e'}+Y ≤ C_0 for some e' (there ρ > 0) and 0 far away; this is a continuous family of global flows. Let N_{e'} = {Y ∈ X: c_0 ≤ G^{e'}+Y ≤ C_0}. An orbit in N_{e'} is an orbit of (4.1), bounded and bounded below, so by Lemma 6 2c_0 ≤ G ≤ C_0/2, and it lies in the interior: N_{e'} is isolating. If e'' is close to e', an orbit of the flow e'' in N_{e'} has G ≥ c_0/2, so again 2c_0 ≤ G ≤ C_0/2; hence N_{e'} is isolating also for e'', with the same maximal invariant set as N_{e''}. By (C4) and compactness the index h(e') of Inv(N_{e'}) does not depend on e' ∈ [e,e_0]. For e' = e_0 the invariant set is empty: a non-empty one would contain an ω-limit set, and this consists of equilibria because H is strictly decreasing off the equilibria. So h(e) = 0̄. For e' = e, 𝓔_-, 𝓔_+ ∈ Inv(N_e) by Lemma 6. If there were nothing else, then h(e) = Σ^k∨Σ^{k−1} by Lemma 7, (C2), (C3), and this has a non-zero reduced homology; contradiction. So Inv(N_e) contains a nonconstant orbit. Its α- and ω-limit sets are connected and consist of equilibria, so they are points, and H decreases strictly: it goes from 𝓔_- to 𝓔_+. The last statement is (4.3). ∎

---
## 6. Estimates which are uniform in the truncation

Now ε = ε_n → 0, R = R_n → ∞. For each n we choose δ_n and then h_n so small that Lemma 4 holds for ε_n, R_n (with e_1 = e) and that in Lemma 3 the error is ≤ η_n := (ε_n/R_n)^{20} for the following functions: 1; |ξ'|+|ξ_*'|; |v'|³+|v_*'|³; g_τ(z') and g_τ(z_*') for τ ∈ [0,∞], where g_τ(z) = (q/|ξ|)exp(−c_4τ√q/|ξ|), g_∞ = 0, c_4 from Lemma 9 (this family is continuous on [0,∞]×𝒱: g_τ ≤ q/ε near q = 0); and the first n elements of a sequence that is dense in {F ∈ C_c(Z²)} (in the sense: supports in a common compact set, uniform convergence). We write m^{(n)} for m^{mod}. *f_n* denotes any orbit of the n-th model with G > 0, sup G < ∞, and fluxes (1,1,e_n'), e ≤ e_n' ≤ 2; equilibria are allowed. C, c > 0 are absolute constants, n is large.

**Lemma 8 (geometry).** There are absolute c_1 ∈ (0,1), C_1 such that for all z, z_* ∈ 𝒱
(a) ∫(|ξ'|+|ξ_*'|)1_{𝒱²}dm_{z,z_*} ≥ c_1(q+q_*)−C_1(ξ²+ξ_*²);
(b) ∫1_{𝒱²}dm_{z,z_*} ≥ √q/160 if q ≥ 64ε², ξ² ≤ c_1q, |ξ_*| ≤ c_1R;
(c) ∫(|v'|³+|v_*'|³−|v|³−|v_*|³)1_{𝒱²}dm_{z,z_*} ≤ −c_1(|v|⁴+|v_*|⁴)+C_1(|v|³|v_*|+|v||v_*|³+ε⁴).

*Proof.* Let S = q+q_* ≤ 2R². (a) First let ξ²+ξ_*² ≤ 10^{-4}S and √S ≥ 5ε. Consider the event cos θ ≤ 0, |σ_1| ∈ [½,¾], |cos φ| ≤ 0.08 (φ the angle between V_⊥ and σ_⊥); its probability is ≥ ½·¼·0.05 = 1/160. On it |w_⊥|² ∈ [S,2S], |w|² ∈ [S,2.001S], |V_1| ≤ 10^{-2}√S, so |ξ'|, |ξ_*'| ∈ [0.24√S,0.55√S] ⊂ [ε,2R]. Further ½(q'+q_*') = ½(S+ξ²+ξ_*²−ξ'²−ξ_*'²) ≤ 0.4425S, |V_⊥| ≤ ½√S, and |q'−q_*'|/2 = |V_⊥||w||σ_⊥||cos φ| ≤ 0.08·0.7075S; so q', q_*' ≤ 0.4991S < R². So

(6.1) ∫1_{𝒱²}dm ≥ √S/160, ∫(|ξ'|+|ξ_*'|)1_{𝒱²}dm ≥ 0.003S in this case.

In the other cases S ≤ C(ξ²+ξ_*²), because ξ², ξ_*² ≥ ε², and (a) is trivial. (b) If S ≥ R²/16, then ξ²+ξ_*² ≤ (c_1+16c_1²)S, and (6.1) applies for small c_1. If S < R²/16, all |v'|, |v_*'| ≤ R/2, only the conditions |ξ'|, |ξ_*'| ≥ ε can fail, and by Lemma 1 they fail on a set of measure ≤ 4ε. And r(z,z_*) ≥ ⟨|w_⊥|⟩ ≥ √q (Jensen, mean over the direction of v_{*⊥}). So the integral is ≥ √q−4ε ≥ ½√q. (c) Let 𝓔 = |v|²+|v_*|², x = |v'|²/𝓔, x_0 = |v|²/𝓔, χ(x) = x^{3/2}+(1−x)^{3/2} ≤ 1 (convex, symmetric). The integrand is 𝓔^{3/2}(χ(x)−χ(x_0)). As χ(x)−χ(x_0) ≤ 1−χ(x_0) ≤ (3/2)min(x_0,1−x_0) and r ≤ |v|+|v_*|, the positive part contributes ≤ C(|v|³|v_*|+|v||v_*|³). If |v|, |v_*| are comparable, nothing else is needed. Let |v_*| ≤ ς|v| with a small absolute ς. If |v| ≤ C_7ε, the term ε⁴ suffices. It remains to show

(6.2) m_{z,z_*}((z',z_*') ∈ 𝒱², x ∈ [0.02,0.98]) ≥ c|v| for |v| ≥ C_7ε, |v_*| ≤ ς|v|;

then the integral is ≤ −c|v|𝓔^{3/2}(χ(x_0)−χ(0.98))+C|v|³|v_*| ≤ −c'|v|⁴+C|v|³|v_*| for small ς. Let first v_* = 0, ξ ≥ 0, |v| = 1 (scaling; the conditions except |ξ'|, |ξ_*'| ≥ ε are certainly satisfied if |ξ'|, |ξ_*'| ≤ max(ξ,2√q) and q', q_*' ≤ max(q,ξ²/4) =: μ_0). In (1.2) t = q, ξ' = ξ/2+r, ξ_*' = ξ/2−r. If ξ ≥ ¼, take r = ξ/2−a, a ∈ [ξ/20,ξ/10]: S(r) = q+2aξ−2a², S/2 ≤ q/2+ξ²/10 ≤ 0.9μ_0, |ξ'|, |ξ_*'| ≤ 0.95ξ; for |cos φ| ≤ c, q', q_*' ≤ 0.95μ_0; and 1−x = (a²+q_*')/1, which is between 0.03 and 0.7 for small c (S/2 ≥ q/2+0.045ξ²). If ξ < ¼ (q > 15/16), take |r| ≤ 1/8, |cos φ| ≤ c: S/2 ∈ [0.45,0.52], q', q_*' ≤ 0.6 < q, |ξ'|, |ξ_*'| ≤ ¼ < 2√q, x ∈ [0.4,0.7]. In both cases this is a set of measure ≥ c, and all inequalities hold with a margin. As m_{z,z_*} depends weakly continuously on (z,z_*) and {|v| = 1} is compact, (6.2) without the conditions |ξ'|, |ξ_*'| ≥ ε holds for |v_*| ≤ ς|v|. These conditions cost ≤ 4ε ≤ (c/2)|v| for |v| ≥ C_7ε. ∎

(Sampling, `code_blind_B2/check_kernel.py`: the probability in (a) is ≥ 0.24, the rate in (6.2) is ≥ 0.05|v|.)

**Lemma 9 (uniform bounds).** For large n and all f_n:
(i) 1 ≤ ρ ≤ ε_n^{-2}, ∫ξ²f_n = 1; (ii) ∫_s^{s+1}W ds ≤ C for all s; (iii) sup_sW(s) ≤ C_0', hence ∫|v|²f_n ≤ C_0; (iv) ∫_s^{s+1}∫|v|⁴f_n ds ≤ C for all s.

*Proof.* (i) is (4.4). (ii) (4.2) with φ = |ξ|, Lemma 3 and Lemma 8(a): d/ds∫ξ|ξ|f_n ≥ (2ρ)^{-1}∬ff_*[c_1(q+q_*)−C_1(ξ²+ξ_*²)−(r+η_n)(|ξ|+|ξ_*|)−η_n]. As r ≤ |ξ|+|ξ_*|+√(q+q_*), r(|ξ|+|ξ_*|) ≤ ½c_1(q+q_*)+C(ξ²+ξ_*²). With ∬ff_*(q+q_*) = 2ρW and ρη_nR_n ≤ 1 we get d/ds∫ξ|ξ|f_n ≥ ½c_1W−C, and |∫ξ|ξ|f_n| ≤ 1.

(iii) Let 𝒢 = {z ∈ 𝒱: q ≥ 64ε², ξ² ≤ c_1q}. Off 𝒢, ∫q f_n ≤ 64ε²ρ+c_1^{-1} ≤ C. In (4.1) the loss is ν_zG_z, ν_z = ρ^{-1}∫f_n(dz_*)m^{(n)}_{z,z_*}(1). The mass of {|ξ_*| > c_1R} is ≤ (c_1R)^{-2} ≤ ½ ≤ ρ/2; so by Lemma 8(b) ν_z ≥ ½(√q/160−η_n) ≥ c_4√q on 𝒢, c_4 = 1/400. As in Section 2, since G is bounded, for z ∈ 𝒢

G_z(s_0) ≤ |ξ|^{-1}∫_0^∞(gain)_z(s_0∓τ)exp(−c_4τ√q/|ξ|)dτ (∓ = −sgn ξ),

and with h³Σ_z(gain)_zg(z) = ρ^{-1}∬ff_*∫g(z')dm^{(n)}:

∫_𝒢q f_n(s_0) ≤ Σ_±∫_0^∞dτ ρ^{-1}∬ff_*(s_0±τ)∫g_τ1_𝒢(z')dm^{(n)}.

For τ ≤ T_n := C log(R_n/ε_n) the inner integral is ≤ ∫g_τ(z')1_{𝒱²}dm_{z,z_*}+η_n ≤ C𝓔ℓ(τ)+η_n as in (2.3). For τ ≥ T_n it is ≤ (R²/ε)e^{−c_4τ/√c_1}·(m^{(n)}(1) ≤ 10R), because √q/|ξ| ≥ c_1^{-1/2} on 𝒢; the integral over τ ≥ T_n is ≤ ε_n³ if C is large. The errors contribute ≤ ρ(T_nη_n+ε_n³) ≤ 1. So W(s_0) ≤ C+CΣ_±∫_0^∞ℓ(τ)(W+1)(s_0±τ)dτ, sup W ≤ R²ρ < ∞, and with (ii) the end of the proof in Section 2 applies.

(iv) (4.2) with φ = |v|³, Lemma 3 (error ≤ Cη_nR³) and Lemma 8(c): d/ds∫ξ|v|³f_n ≤ −c_1m_4+Cρ^{-1}m_3m_1+Cρε⁴+Cρη_nR³. m_1 ≤ (ρm_2)^{1/2}, m_3 ≤ (m_2m_4)^{1/2}, m_2 ≤ C_0, ρ ≥ 1, so ρ^{-1}m_3m_1 ≤ Cm_4^{1/2} and d/ds∫ξ|v|³f_n ≤ −2c m_4+C. Let y = m_4, a bounded function, and Y(T) = ∫_{s_0−T}^{s_0+T}y. As |∫ξ|v|³f_n| ≤ y, integration gives Y'(T) = y(s_0+T)+y(s_0−T) ≥ 2cY(T)−2CT. The function Z = Y−(C/c)T−C/(2c²) satisfies Z' ≥ 2cZ. If Z(1) > 0, then Z grows exponentially, but Y(T) ≤ 2T sup y; contradiction. So Y(1) ≤ C/c+C/(2c²). ∎

---

## 7. Compactness

𝔐 = set of the Radon measures μ on Z^• = {z ∈ Z: ξ ≠ 0} with ∫|v|²dμ ≤ C_0, with the vague topology: a compact metrizable space (mass on compact sets of Z^• is bounded, since |v| ≥ |ξ| ≥ c there); 𝐝 a metric. M_∓ ∈ 𝔐.

**Theorem B.** Let f_n be orbits as in Section 6, e_n' → e' ∈ [e,2], sup_n∫_ℝD_n(f_n)ds ≤ C_*. For a subsequence f_n(s) → f(s) in 𝔐, locally uniformly in s ∈ ℝ, where f: ℝ → 𝔐 is continuous, and:
(1) for almost every s, f(s) is absolutely continuous with ρ(s) = ∫f(s) < ∞, fluxes (1,1,e'), ∫|v|²f(s) ≤ C_0, and ∫_s^{s+1}∫|v|⁴f ≤ C;
(2) for ψ ∈ C_c(Z^•), s_1 < s_2: ∫ψf(s_2)−∫ψf(s_1) = ∫_{s_1}^{s_2}ρ^{-1}∫Q(f,f)(ψ/ξ)dvds, and ρ^{-1}Q^±(f,f) ∈ L¹([s_1,s_2]×K) for compact K ⊂ {ξ ≠ 0};
(3) ∫_JD(f)ds ≤ liminf∫_JD_n(f_n)ds for every interval J, D(f) = (4ρ)^{-1}∭|w|Φ(f'f_*',ff_*)dσdvdv_*;
(4) f(s,v) > 0 for almost every (s,v).

*Proof.* **Step 1 (equicontinuity).** Let ψ ∈ C_c(Z^•), supp ψ ⊂ {|v| ≥ c_ψ}, ψ̃ = ψ/ξ. By (4.2), d/ds∫ψf_n = ρ^{-1}∬ff_*∫(ψ̃(z')−ψ̃(z))dm^{(n)}. The inner integral is ≤ C_ψ(|v|+|v_*|+η_n)(1[|v| ≥ c_ψ/2]+1[|v_*| ≥ c_ψ/2]) in modulus, because |v'| ≥ c_ψ implies 𝓔 ≥ c_ψ². So

|d/ds∫ψf_n| ≤ C_ψρ^{-1}∬_{|v|≥c_ψ/2}(|v|+|v_*|+η_n)ff_* ≤ C_ψ'(C_0+ρ^{-1}C_0(ρC_0)^{1/2}) ≤ C_ψ''.

By Arzelà–Ascoli a subsequence converges in 𝔐, locally uniformly in s, to a continuous f.

**Step 2 (good times).** By Fatou, for almost every s there is K with s ∈ A_{n,K} := {D_n(f_n(s))+m_4(f_n(s)) ≤ K} for infinitely many n. *Claim: if s_n → s and D_n(f_n(s_n))+m_4(f_n(s_n)) ≤ K for all n in an infinite set 𝒩, then along 𝒩 ρ_n(s_n) → ρ̄ < ∞ and f_n(s_n) → f̄ narrowly on Z, f̄ is absolutely continuous, f̄ = f(s) on Z^•, and f̄ has the fluxes (1,1,e').* It suffices to consider subsequences; let ρ_n(s_n) → ρ̄ ∈ [1,∞].

By Lemma 2 and the symmetry of κ_δ, for F ≥ 0 in C_c(Z²) and K' > 1

(7.1) ρ_n^{-1}∬f_nf_{n*}m^{(n)}_{z,z_*}(1)F(z,z_*) ≤ K'ρ_n^{-1}∬f_nf_{n*}∫F(z',z_*')dm^{(n)}_{z,z_*}+4K‖F‖_∞/log K'.

By Lemma 3 and the choice of δ_n, h_n: ∫F(z,z_*;z',z_*')dm^{(n)}_{z,z_*} → ∫F dm_{z,z_*} uniformly for (z,z_*) in compact sets, for every F ∈ C_c(Z⁴) (approximate the compact family {F(z,z_*;·)} by finitely many elements of the dense sequence; the gap |ξ'| < ε_n has measure ≤ 2ε_n); also m^{(n)}_{z,z_*}(1) → r(z,z_*).

*ρ̄ = ∞ is impossible.* Then f_n/ρ_n → δ_0 narrowly (second moments ≤ C_0/ρ_n), and for a subsequence f_n(s_n) → f_1 vaguely on Z∖{0}. As ∫ξ|v|²f_n ≥ 1, the part |v| ≤ x of this integral is ≤ xC_0 and the part |v| ≥ y is ≤ K/y, f_1 ≠ 0. On Z²∖{(0,0)}, ρ_n^{-1}f_n⊗f_n → δ_0⊗f_1+f_1⊗δ_0 vaguely. Let χ ∈ C_c(Z∖{0}), 0 ≤ χ ≤ 1, supp χ ⊂ {x ≤ |v| ≤ y}, ω_η ∈ C_c(Z), ω_η = 1 for |v| ≤ η, 0 for |v| ≥ 2η, 2η < x, and F = χ(z)ω_η(z_*). F(z',z_*') ≠ 0 implies x² ≤ 𝓔 ≤ y²+4η². (7.1) gives in the limit

∫χ|v|df_1 ≤ 2K'∫_{x≤|v|≤2y}f_1(dz)m_{z,0}(|v_*'| ≤ 2η or |v'| ≤ 2η)+4K/log K'.

For v_* = 0 the points v', v_*' run uniformly through the sphere with diameter [0,v]; |v'|² is uniform on [0,|v|²]. So the integrand is ≤ |v|·8η²/|v|². Let η → 0, then K' → ∞: ∫χ|v|df_1 = 0 for all χ, so f_1 = 0; contradiction.

*ρ̄ < ∞.* The f_n(s_n) are tight, so they converge narrowly to some f̄ of mass ρ̄ for a subsequence, with fluxes (1,1,e') because m_4 ≤ K. (7.1) in the limit: ∬f̄f̄_*r F ≤ K'∬f̄f̄_*∫F(z',z_*')dm+4Kρ̄‖F‖_∞/log K'. So (3.1) holds for μ = f̄ (as an axisymmetric measure on ℝ³) and axisymmetric sets, and by Section 3 (Remark) f̄ is a Dirac mass or absolutely continuous. An axisymmetric Dirac mass sits at (u,0,0) and has (∫ξf̄)(∫ξ|v|²f̄) = (∫ξ²f̄)², that is e' = 1; contradiction. So f̄ is absolutely continuous; it does not charge {ξ = 0}, and on Z^• it is f(s) by Step 1. So the limit does not depend on the subsequence. This proves the claim.

(1) follows from the claim, from Lemma 9 and Fatou. So the measure f(s,dv)ds on ℝ×ℝ³ is absolutely continuous; f(s,v) denotes a jointly measurable density.

**Step 3 (the equation).** Let h_n(s) = d/ds∫ψf_n, bounded by C_ψ''. For good s let h(s) = ρ^{-1}∬ff_*∫(ψ̃(z')−ψ̃(z))dm_{z,z_*} = ρ^{-1}∫Q(f,f)ψ̃dv; the bound of Step 1 holds for h, and separately for the gain and the loss part, also with |ψ̃|; this is the last statement of (2). For every s, 1_{A_{n,K}}(s)|h_n(s)−h(s)| → 0 for n → ∞: along the n with s ∈ A_{n,K} the claim gives f_n(s) → f(s) narrowly, ρ_n(s) → ρ(s), and the kernels converge uniformly on compact sets and grow at most linearly, while the second moments are bounded. By dominated convergence ∫_{s_1}^{s_2}1_{A_{n,K}}|h_n−h| → 0; and |[s_1,s_2]∖A_{n,K}| ≤ C(s_1,s_2)/K. With K → ∞ we get (2).

**Step 4 (entropy production).** Φ is convex, lower semicontinuous and 1-homogeneous on [0,∞)², Φ(x,y) = sup{αx+βy: (α,β) ∈ 𝒦} with a closed convex set 𝒦 ∋ (0,0). For α, β ∈ C_c(Z⁴), (α,β) ∈ 𝒦 pointwise, by the symmetry of κ_δ

D_n(f_n(s)) ≥ (4ρ_n)^{-1}∬f_nf_{n*}∫[α(z',z_*',z,z_*)+β(z,z_*,z',z_*')]dm^{(n)}_{z,z_*}(z',z_*').

(Here α, β are evaluated at (z,z_*,z',z_*'), and in the first term the two pairs are exchanged.) Along n with s ∈ A_{n,K} the right-hand side converges to (4ρ)^{-1}∭|w|(αf'f_*'+βff_*)dσdvdv_*, and the supremum over (α,β) is D(f(s)) (choose bounded measurable maximizing (α,β), and approximate them by Lusin's theorem with respect to the finite measures |w|(f'f_*'+ff_*)dσdvdv_* on bounded sets). So D(f(s)) ≤ liminf_nD_n(f_n(s)) for every s for which this lower limit, together with that of m_4 along the same n, is finite; to have both for almost every s, apply the argument to D_n+ϑm_4, ϑ > 0, use Fatou, and let ϑ → 0. This is (3).

**Step 5 (positivity).** For almost every s, D(f(s)) < ∞ and f(s) ≠ 0 is a function. Let A = {f(s) > 0} ⊂ ℝ³. For almost all (v,v_*) ∈ A², σ ∈ S²: v' ∈ A; that is ∫_{A^c}Q^+(1_{A'},1_{A'})dv = 0 for every bounded A' ⊂ A. With Carleman's representation Q^+(g,g)(v) = c∫da|a|^{-1}g(v+a)∫_{b⊥a}g(v+b)db, and by the inequality of Cauchy–Schwarz in the direction a/|a|,

sup_{|v|≤x}Q^+(g_1,g_2)(v) ≤ C(x,y)‖g_1‖_{L²}‖g_2‖_{L⁴} for g_i supported in |v| ≤ y;

so Q^+(1_{A'},1_{A'}) is continuous (approximate by continuous functions). It is not 0. So A contains, up to a null set, a non-empty open set, hence a ball B(v_0,x). If A ⊃ B(v_0,x), then Q^+(1_{B(v_0,x)},1_{B(v_0,x)}) > 0 on B(v_0,√2x) (for |p| < √2x take v_*' = v_0, v = v_0+x_1, v_* = v_0+x_2 with x_1+x_2 = p, x_1 ⊥ x_2, |x_1| = |x_2| = |p|/√2 < x; then v' = v_0+p, and this is stable under small changes), so A ⊃ B(v_0,√2x) up to a null set; iterate. So A = ℝ³ up to a null set. ∎

**Lemma 10.** Let g ∈ L¹(ℝ³), g ≥ 0, g ≠ 0, ∫|v|²g < ∞, g'g_*' = gg_* for almost all v, v_*, σ. Then g is a Maxwellian.

*Proof.* Averaging over σ: gg_* depends only on v+v_* and |v−v_*|. So for the Fourier transform ĝ ∈ C², ĝ(a)ĝ(b) depends only on a+b and |a−b|. Near 0, ĝ ≠ 0; φ = log ĝ ∈ C² satisfies ∇φ(a)−∇φ(b) ∥ a−b (complex multiple); a → b: D²φ(b)y ∥ y for all y, so D²φ(b) = c(b)I, and c is constant (from the symmetry of the third derivatives in the sense of distributions). So φ is a quadratic polynomial, ĝ = ĝ(0)exp(−i u·a−T|a|²/2) near 0. For p ⊥ p', |p| = |p'|, ĝ(p+p')ĝ(0) = ĝ(p)ĝ(p') (same sum, same distance), so the formula extends from |a| < x to |a| < √2x, hence to all a. As g is a function, T > 0. ∎

**Theorem B'.** Theorem B holds also for f_n(s) := f(s+y_n), where f is a limit obtained in Theorem B and y_n ∈ ℝ, with D and m instead of D_n and m^{(n)}. The proof is the same: it uses only the equation in the integrated form (2), the bounds of Lemma 9 (which f has by (1)), the fluxes for almost every s, and ∫D(f)ds ≤ C_*.

---
## 8. Truncated existence

A Maxwellian M on ℝ³ corresponds to the density πM on Z.

**Proposition 11.** For all large n the n-th model satisfies (E0) and (E1). Hence (Theorem A) there is an orbit f_n > 0 with fluxes (1,1,e), f_n(s) → 𝓔^n_∓ for s → ∓∞, where 𝓔^n_∓ → M_∓ narrowly, and

∫_ℝD_n(f_n)ds = H_n(𝓔^n_-)−H_n(𝓔^n_+) → H(M_-)−H(M_+) > 0.

*Proof.* Equilibria are constant orbits with D_n = 0, so Lemma 9 and Theorem B apply to them. If for infinitely many n there are equilibria 𝓔^n = exp(a_n·ψ) with fluxes (1,1,e_n'), e_n' → e', then a subsequence converges narrowly (claim in Step 2; D_n+m_4 ≤ C) to an absolutely continuous f with D(f) = 0 and fluxes (1,1,e'). By Lemma 10 it is a Maxwellian, with mean velocity (u,0,0) by axisymmetry. By Section 1 this is impossible for e' = 2; this is (E0). For e' = e it is M_- or M_+; let exp(a_∓·ψ) = πM_∓. Then a_n → a_∓: if |a_n| → ∞ and a_n/|a_n| → ω, the non-zero polynomial ω·ψ is > c or < −c on some box in Z, so the mass of 𝓔^n in this box tends to ∞ or to 0, but M_∓ has a positive finite mass there; if a_n is bounded, every limit point is a_∓. Now let Φ_n(a) = h_n³Σξexp(a·ψ(z)). ∇Φ_n(a) are the fluxes of 𝓔_a, D²Φ_n = 𝒥_n(a). For a in a compact neighbourhood of a_∓ (γ < 0) these are Riemann sums with uniformly small tails, so Φ_n → Φ(a) = ∫_Zξexp(a·ψ)dz in C³. D²Φ(a_∓) is the matrix of the form ∫ξ(b·ψ)²M_∓dv; in the L²(M)-orthogonal basis 1, ξ−u, |v−ue_1|²−3T of span ψ, normalized, multiplication by ξ has the matrix u·I+𝖡, 𝖡_{12} = √T, 𝖡_{23} = √(2T/3), other entries of 𝖡 above the diagonal 0; its eigenvalues are u, u±√(5T/3). So D²Φ is positive definite at a_- (u_- > c_-) and has the signature (2,1) at a_+ (0 < u_+ < c_+). By the inverse function theorem, for large n there is exactly one solution of ∇Φ_n(a) = (1,1,e) near a_- and one near a_+, with the same signatures; by what was shown there are no others. H_n(𝓔^n_∓) = a^n_∓·(1,1,e) → a_∓·(1,1,e) = H(M_∓)+log π, and H(M_-) > H(M_+) by Section 1. ∎

So for every Mach number > 1 the truncated model has a nonconstant orbit from the supersonic to the subsonic equilibrium; no smallness is used, and the total entropy production is bounded uniformly in n (it converges to H(M_-)−H(M_+)).

---

## 9. Choice of the limit, and the proof of Theorem 5

Let f_n be the orbits of Proposition 11. *Limit orbit* means a limit of translates f_n(·+s_n) as in Theorem B (e' = e).

**Lemma 12.** For every limit orbit f, f(s) converges in 𝔐 for s → +∞ and for s → −∞, and the limits are in {M_-,M_+}.

*Proof.* Let |y_k| → ∞. By Theorem B' a subsequence of f(·+y_k) converges to some g, and ∫_JD(g)ds ≤ liminf∫_{J+y_k}D(f)ds = 0 for bounded J. So for almost every s, g(s) is a Maxwellian with fluxes (1,1,e) (Lemma 10), i.e. M_- or M_+; g is continuous, so it is constant. So all limit points of f(s) for s → +∞ are in {M_-,M_+}. The set of limit points of a continuous path in a compact metric space is connected. ∎

**Theorem C.** There is a limit orbit f with f(s) → M_- for s → −∞ and f(s) → M_+ for s → +∞.

*Proof.* Let 0 < η < 𝐝(M_-,M_+)/4 and let U_∓ be the closed η-balls in 𝔐 around M_∓. For large n, 𝓔^n_∓ is in the interior of U_∓; so f_n(s) ∈ U_- for s near −∞ and f_n(s) ∈ U_+ for s near +∞. An *up-transition* of f_n is an interval [a,b] with f_n(a) ∈ U_-, f_n(b) ∈ U_+, f_n(s) ∉ U_-∪U_+ for a < s < b; for a *down-transition* exchange U_- and U_+. As f_n is uniformly continuous in 𝔐, there are finitely many transitions; they alternate, and the first and the last one are up-transitions.

*(α) There are ℓ, d_* > 0 such that for large n every transition [a,b] of f_n has b−a ≤ ℓ and ∫_a^bD_n(f_n)ds ≥ d_*.* Otherwise there are transitions [a_n,b_n] (infinitely many n, say up-transitions) with b_n−a_n → ∞, or with b_n−a_n bounded and ∫_{a_n}^{b_n}D_n → 0. Let f be a limit of f_n(·+a_n). In the first case 𝐝(f(s),M_∓) ≥ η for all s > 0, against Lemma 12. In the second case let b_n−a_n → ℓ_0; f(0) ∈ U_-, f(ℓ_0) ∈ U_+, so ℓ_0 > 0, and D(f(s)) = 0 for almost every s ∈ (0,ℓ_0) by Theorem B (3); so f(s) ∈ {M_-,M_+} there, and f is constant on [0,ℓ_0]; contradiction.

So the number of transitions is bounded. Pass to a subsequence with a constant (odd) number of transitions, such that the gaps between consecutive transitions converge in [0,∞]. Transitions are in the same *cluster* if the gaps between them stay finite. As the total number is odd, there is a cluster with an odd number of transitions; take the first one. The number of transitions before it is even, so it begins with an up-transition, and, its number being odd, it ends with an up-transition. Let a_n be the beginning of the cluster and f a limit of f_n(·+a_n). Between the preceding transition (a down-transition, which ends in U_-; or s = −∞) and a_n the path does not meet U_+, otherwise there would be an up-transition in between; the length of this gap tends to ∞. So 𝐝(f(s),M_+) ≥ η for all s < 0, and f(−∞) = M_- by Lemma 12. In the same way, after the end of the cluster (at a bounded distance from a_n) the path does not meet U_- for a time tending to ∞; so f(+∞) = M_+. ∎

**Lemma 13 (strong convergence).** Let f be as in Theorem C and ϑ > 0. Then |{s ∈ [y,y+1]: ‖f(s)−M_±‖_{L¹(ℝ³)} > ϑ}| → 0 for y → ±∞.

*Proof.* Let y → +∞, M = M_+. Otherwise, since ∫_y^{y+1}D(f) → 0 and ∫_y^{y+1}m_4(f) ≤ C, there are s_k → ∞ with D(f(s_k)) → 0, m_4(f(s_k)) ≤ C, ‖f(s_k)−M‖_{L¹} > ϑ. Write f_k = f(s_k). By Theorem C and the claim in Step 2 of Theorem B (for translates), f_k → M narrowly. *Gain terms.* On Z the function Q^+(f_k,f_k) is, up to a factor, ∬f_k(dz)f_k(dz_*)κ(z,z_*,·). The map (z,z_*) ↦ κ(z,z_*,·) ∈ L¹(dz') is continuous on {q+q_* > 0}: if (z^i,z_*^i) → (z,z_*), then for almost every z' the singularities of t ↦ a(t;q,q_*) (the ends of an interval, or the atom q+q_* if qq_* = 0) are different from the ends (√q'±√q_*')² of the interval belonging to (q',q_*'), and then κ(z^i,z_*^i,z') → κ(z,z_*,z'); the integrals r(z^i,z_*^i) converge too, so there is convergence in L¹ (Scheffé). ‖κ(z,z_*,·)‖_{L¹} = r ≤ |v|+|v_*|, the second moments are bounded, and M⊗M does not charge {q+q_* = 0}. So Q^+(f_k,f_k) → Q^+(M,M) in L¹. *Entropy production.* As (√x−√y)² ≤ ¼Φ(x,y), ∫|Q^+(f_k,f_k)−ν(f_k)f_k|dv ≤ ∭|w||f'f_*'−ff_*| ≤ (ρ_kD(f_k))^{1/2}(4∬|w|f_kf_{k*})^{1/2} → 0. So ν(f_k)f_k → Q^+(M,M) = ν(M)M in L¹. ν(f_k) → ν(M) locally uniformly, and ν(M) ≥ c > 0; so f_k → M in L¹_loc, and by tightness in L¹; contradiction. ∎

**Proof of Theorem 5.** By Section 1 let j = P = 1, E = e. Take f from Theorem C.

*Change of variables.* x(s) = ∫_0^sds'/ρ(s'). By Theorem B (1), 1 ≤ ρ < ∞ almost everywhere, so x is Lipschitz, strictly increasing, with x' > 0 almost everywhere. By Lemma 13, for large |y| ρ(s) ≤ 2ρ_± on at least half of [y,y+1], so ∫_y^{y+1}ds/ρ ≥ 1/(4ρ_±), and x maps ℝ onto ℝ. The inverse function s(x) is locally absolutely continuous (x' > 0 almost everywhere), s'(x) = ρ(s(x)); null sets correspond to null sets. Put f(x,v) := f(s(x),v).

*Mild solution.* By Theorem B (2) ∂_sf = (ξρ)^{-1}Q(f,f) in the sense of distributions on ℝ×{ξ ≠ 0} (it is enough to test with axisymmetric functions), and ρ^{-1}Q^±(f,f) ∈ L¹([s_1,s_2]×K), K ⊂ {ξ ≠ 0} compact. So for almost every v, after a change on a null set, f(·,v) is locally absolutely continuous in s, with this derivative; and ∫_{x_1}^{x_2}Q^±(f,f)(x,v)dx = ∫_{s_1}^{s_2}ρ^{-1}Q^±(f,f)(s,v)ds < ∞. Composition with the monotone absolutely continuous function s(x) gives a locally absolutely continuous function of x with ξ∂_xf = Q(f,f) almost everywhere. f > 0 almost everywhere by Theorem B (4).

*(a)* f is axisymmetric by construction; the fluxes are those of Theorem B (1), for almost every s, i.e. almost every x.

*(b)* ∫|v|²f ≤ C_0 (= C_0P), ρ ≥ 1 (= j²/P), ρ < ∞ almost everywhere, ∫_{x_1}^{x_2}ρdx = s(x_2)−s(x_1) < ∞, and

∫dx∭|w|(f'f_*'−ff_*)log(f'f_*'/(ff_*))dσdvdv_* = ∫4ρD(f)dx = 4∫_ℝD(f)ds ≤ 4(H(M_-)−H(M_+)) < ∞.

*(c)* For continuous ψ with compact support in {ξ ≠ 0} (average over the rotations about the ξ-axis first) ∫ψf(x,v)dv → ∫ψM_∓dv for x → ∓∞ by Theorem C. For the second statement let x → +∞ and J = [s(y),s(y+1)]. As ∫_Jds/ρ = 1 and ∫_{y'}^{y'+1}ds/ρ ≥ 1/(4ρ_+) for large y', |J| ≤ 4ρ_++2 for large y. The measure of {x ∈ [y,y+1]: ‖f(x,·)−M_+‖ > ϑ} is ∫ds/ρ over the corresponding part of J, hence ≤ |{s ∈ J: ‖f(s)−M_+‖ > ϑ}| → 0 by Lemma 13. The same for −∞. ∎

---

## 10. Remarks and checks

1. *Where the hypotheses enter.* u_-² > (5/3)T_- means e < 25/16 (two equilibria, nondegenerate); T_- > 0 means e > 1, and exactly this excludes the Dirac masses in Section 7 and the degenerate closed sets in Lemma 4. For M → 1 or M → ∞ nothing in the proof is uniform except C_0 and the absolute constants of Lemma 9.
2. *Why the reduced variables.* In ℝ³ the outcomes on a lattice are the lattice points of a sphere. In the variables (ξ,q) the perpendicular momentum is not visible, the outcomes fill a two-dimensional region, and the kernel κ_δ (heat kernel in the variable t = |v_⊥+v_{*⊥}|²) is positive on all pairs with the same ξ-momentum and energy; this gives Lemma 4 and Lemma 5. The solutions of the model are axisymmetric by construction, as (a) requires.
3. *Is the statement trivially true?* Constant solutions do not satisfy (c), since M_- ≠ M_+. The limit is not constant by Theorem C. The Conley index is needed: the sum of the local degrees of the two equilibria is (−1)^k+(−1)^{k−1} = 0, so a count of degrees alone gives no orbit.
4. *What the proof does not give:* uniqueness, monotonicity of ρ, u, T, rates of convergence, equality in the entropy balance, pointwise bounds for f, or continuity of ρ(x).
5. *Special cases of S1 and S2.* S1: a Maxwellian with u = 0 is a constant solution, W = 2P; for u ≠ 0, W = 2ρT ≤ 2P. S2: for μ = ½(δ_p+δ_{p_*}) the measure Π is carried by one sphere, and (3.1) fails for A = {p}×ℝ³; so such a μ is excluded already by one application; for a general singular μ the proof uses (3.1) twice. The alternative "Dirac mass" is necessary: Maxwellians with T → 0.
6. *Numerics* (`code_blind_B2/check_kernel.py`, `check_kernel.txt`): formula (1.2) against direct sampling of v', v_*' (agreement to 3·10^{-4}); the probabilities in Lemma 8. `check_model.py` (156 velocities, 805 908 quadruples, h = 0.4): conservation laws up to 10^{-16}; every tested closed set is all of 𝒵 or of a kind that occurs in the proof of Lemma 4; for e = 1.2, 1.3, 1.4 the two equilibria are hyperbolic on the 153-dimensional space X, with unstable dimensions 78 = k (supersonic) and 77 = k−1 (subsonic). `orbit.py`: the connecting orbit of this model for e = 1.3 (Mach number about 1.8), found by Newton's method as a boundary value problem on |s| ≤ 14 (residual 10^{-15}); it is positive, H is strictly decreasing, ρ goes from 1.187 to 2.340. All this is evidence only and is not used.

---

## 11. Literature (searched after the proofs were written down, 07:58–08:00 PT; not a complete search)

Known existence theorems are for weak shocks: R. Caflisch and B. Nicolaenko (Comm. Math. Phys. 86 (1982), 161–194), G. Métivier and K. Zumbrun (Kinet. Relat. Models 2 (2009), 667–705), A. Pogan and K. Zumbrun (J. Differential Equations 264 (2018), 6752–6808), and recent papers on the Landau equation (arXiv:2402.01581), the non-cutoff equation (arXiv:2411.00971) and mixtures (arXiv:2608.23056), all for small amplitude. For discrete velocity models: A. Bose, R. Illner and S. Ukai (1998), N. Bernhoff and A. Bobylev (2007), weak shocks only. The question for hard spheres and every Mach number is on a public list of open problems (AIM, Open Applied Problems, entry 378, October 2026) in a stronger form: continuity in x and convergence at ±∞ in L¹((1+|v|²)dv). Theorem 5 does not claim this; it gives weak convergence and convergence in L¹ in measure. I found no existence theorem for strong shocks. New as far as I can tell. The use of the Conley index for shock structure in systems of ODEs is classical (Conley and Smoller).
