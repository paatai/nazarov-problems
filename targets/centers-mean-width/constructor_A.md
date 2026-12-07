# Constructor A — centers of a convex body and natural sizes (target centers-mean-width, P139-Q3)

Mechanism: (i) for the mean width, monotonicity of support functions reduces the problem to the diameter bound; (ii) for the
Steiner point, an exact cross-section formula (a layer-cake over normal angles in the 2-planes containing the width direction)
bounds ⟨s(K),u⟩ by the largest "peak time" T of the widths of the cross-sections; (iii) a Minkowski-combination volume lemma
shows that the cross-sectional volume decays at most like (T − t)^{d−2} before T, which places the centroid at relative
position ≥ T/d. Steps (ii) and (iii) are tight simultaneously on one explicit family (wedges). Notation as in NOTE.md §2.
Tags: [proved] (full proof below, audit pending), [conditional on X], [numerical] (evidence only), [open]. "New" means: not found
in NRY, MRTY, MTY or the openness block; no separate literature search was done by this constructor.

## 0. Summary of claims
| id | statement | tag | new? |
|---|---|---|---|
| A1 | w̄(K) ≥ γ_d diam K | [proved] | classical-type, elementary |
| A2 | M_d = D_d/γ_d; M_2 = π/12, M_3 = 2 − (2/3)√6 ≈ 0.3670068 | [proved] lower bound; upper bound [conditional on MRTY Thm 1.1] (unconditional for d = 2) | new as a statement (immediate corollary) |
| A3 | (1/6)/γ_d ≤ M_d ≤ (d/(d+1))/γ_d, so M_d ≍ √d; M_d/√d → D_∞√(π/2) ≈ 0.252692 | [proved]; limit [conditional on MRTY and on D_d → D_∞ (MTY)] | new (immediate) |
| A4 | circumradius 2D_d; L^p-mean widths D_d/γ_{d,p} (p > −1); no bound for w_min, inradius, V_k (k≥2), area, volume, p ≤ −1 | [proved] lower bounds / no-bound; upper bounds [conditional on MRTY] | partly in openness block |
| A5 | exact limits of |c−c_∂|/w̄ in ℝ³: thin cone 1/6, thin double cone |2β−1|/6, thin tetrahedron 1/3, MRTY bodies 2D_3 | [proved] | new (elementary) |
| B1 | Steiner cross-section formula (NOTE C5) and the antipodal-pairing bound | [proved] | new as far as we know |
| B2 | d = 2: |⟨s−c,u⟩| < w(u)/2 and |⟨s−c_∂,u⟩| < w(u)/2, both sharp: S_2 = B_2 = 1/2 | [proved] | new as far as we know |
| B3 | d ≥ 3, wedges: S_d ≥ (d−1)/d and B_d ≥ (2d−3)/(2d−2) | [proved] | new as far as we know |
| B4 | bodies of revolution about an axis parallel to u: sup |⟨s−c,u⟩|/w_K(u) = 1/2 in every dimension | [proved] | new as far as we know |
| B5 | volume lemma: w_L(ω) ≥ w_K(ω) for one ω ⟹ vol((1−λ)K+λL) ≥ (1−λ)^{n−1} vol K | [proved] | elementary; not searched |
| B6 | **S_d = (d−1)/d for every d ≥ 2**, not attained; refined: ⟨s,u⟩ ≤ (1+T)/2, ⟨c,u⟩ ≥ T/d (relative positions) | [proved] | new as far as we know |
| B7 | B_d < (d−1)/d + D_d (B_3 < 0.8502); unconditionally B_d ≤ 1 | [conditional on MRTY Thm 1.1, width form] | immediate |
| B8 | B_d = (2d−3)/(2d−2) would follow from lemma MLB (c_∂ at relative position ≥ T/(2(d−1))); reduction proved, MLB open | [proved] reduction; MLB [open], [numerical] | — |

## 1. Verification of the known results used
1.1 [numerical, re-computed] D_n by direct maximization over ℓ(t) = (1−t) + bt (code_A/constants.py, 30 digits):
D_2 = 1/6, D_3 = 0.183503419072274 = 1 − √(2/3) (maximizer b* = (√3−√2)/(2√2−√3) = 0.2898979…), D_4 = 0.189345672,
D_5 = 0.192332375, D_10 = 0.197425636, D_50 = 0.200840348, D_100 = 0.201233238; limit (weight e^{λt}, λ* = −2.35332)
D_∞ = 0.201619274. These agree with MTY/MRTY and with the openness block.
D_3 exactly: for ℓ = (1−t) + bt, I_0 = (1+b)/2, I_1 = (1+2b)/6, I_2 = (1+3b)/12, so
F(b) = (1+3b)/(2(1+2b)) − (1+2b)/(3(1+b)), F'(b) = 1/(2(1+2b)²) − 1/(3(1+b)²) = 0 ⟺ √3(1+b) = √2(1+2b); F(b*) = 1 − √(2/3)
(direct substitution); F(0) = 1/6, F(∞) = 1/12.

1.2 MRTY sharpness family (re-derived). For n ≥ 3, K_ε = {(t,y,z) ∈ ℝ×ℝ^{n−2}×ℝ : 0 ≤ t ≤ 1, ‖y‖_∞ ≤ εℓ(t), 0 ≤ z ≤ ε²t}.
Volume density along t is (2εℓ(t))^{n−2}ε²t, so ⟨c(K_ε),e_1⟩ = I_2/I_1 exactly. Bottom face z = 0 and top face z = ε²t have
areas (2ε)^{n−2}I_0 and √(1+ε⁴)(2ε)^{n−2}I_0, both with e_1-centroid I_1/I_0; the 2(n−2) faces |y_i| = εℓ(t) have total area
O(ε^{n−1}); the face t = 1 has area O(ε^n). Hence ⟨c(∂K_ε),e_1⟩ = I_1/I_0 + O(ε). By the symmetry y ↦ −y the y-coordinates of
both centroids vanish; their z-coordinates lie in [0, ε²]. So |c(K_ε) − c(∂K_ε)| → I_2/I_1 − I_1/I_0, which is D_n for a maximizing ℓ.
Moreover [0,e_1] ⊂ K_ε ⊂ [0,e_1] + C_ℓ ε B^n, so diam K_ε → 1 and ‖h_{K_ε} − h_{[0,e_1]}‖_∞ ≤ C_ℓ ε. [proved]
[numerical] For n = 3, ε = 10^{-3}: |c−c_∂|/w(u) = 0.1834032 (D_3 = 0.1835034), code_A/families3.py.

1.3 MRTY upper bound (Thm 1.1), unrefereed. Read in full: chord identities (their (3.1), (3.5)) by Fubini and the area formula;
Prop. 2.1 by the identity A(m) − A(hm)/A(h) = (V(a) − V(b))/(2A(h)) (checked) and KLS localization in ℝ^{n−1} (needle weights
ℓ^{n−2}); Prop. 4.5 via the convex functional J = V + 2D_nA and the hinge lemmas 4.2–4.4. I found no error, but I did not check
the exact hypotheses of the cited KLS Corollary 2.4 against the original (lower semicontinuity / domain issues for functions on an
open convex set). [numerical] 4000 random anisotropic polytopes in ℝ³: max |⟨c−c_∂,u⟩|/w(u) = 0.1271 < D_3 and
max |c−c_∂|/w̄ = 0.2286 < 2D_3 (code_A/families3.py). Everything in §2 marked "conditional on MRTY" uses only the diameter bound
|c(∂K) − c(K)| ≤ D_n diam K of MRTY Thm 1.1; B7 uses its width form.

## 2. Mean width and other sizes (Q1, Q2)
**Lemma A1 [proved].** For every convex body K ⊂ ℝ^d: w̄(K) ≥ γ_d diam K, where γ_d = ∫|u_1|dσ = Γ(d/2)/(√πΓ((d+1)/2)).
*Proof.* If K ⊂ L then h_K ≤ h_L, so w̄ is monotone. K contains a segment [p, p + De] with D = diam K, |e| = 1 (K compact).
For this segment w(u) = D|⟨u,e⟩|, so w̄ = Dγ_d by rotation invariance of σ. The closed form: u_1 has density
c(1−s²)^{(d−3)/2} on [−1,1], which gives ∫|u_1|dσ = Γ(d/2)/(√πΓ((d+1)/2)); γ_2 = 2/π, γ_3 = 1/2 (u_1 is uniform on [−1,1] for
d = 3). ∎

**Theorem A2.** Let M_d = sup_K |c(K) − c(∂K)|/w̄(K).
(i) [proved, unconditional] M_d ≥ D_d/γ_d for d ≥ 2.
(ii) [conditional on MRTY Thm 1.1; unconditional for d = 2 by NRY] M_d ≤ D_d/γ_d. Hence M_d = D_d/γ_d, the supremum is not
attained, M_2 = (1/6)/(2/π) = π/12 = 0.2617994, M_3 = 2D_3 = 2 − (2/3)√6 = 0.3670068, M_4 = 0.4461352, M_10 = 0.7631748.
*Proof.* (ii) |c − c_∂| ≤ D_d diam K ≤ (D_d/γ_d) w̄(K) by MRTY and Lemma A1. For d = 2 the diameter bound is NRY's theorem. If the
supremum were attained by K, equality in Lemma A1 would force K to be a segment, which is not a body.
(i) For d = 2 take NRY's triangles (§2 of NRY): |c − c_∂| → 1/6 and the triangles converge to a unit segment, whose mean width is
2/π; by the continuity of w̄ in the Hausdorff metric (|w̄(K) − w̄(L)| ≤ 2 d_H(K,L)) the ratio tends to π/12 = D_2/γ_2. For d ≥ 3 take
the MRTY bodies K_ε with a maximizing ℓ (§1.2): |c − c_∂| → D_d and |w̄(K_ε) − γ_d| ≤ 2C_ℓε, so the ratio tends to D_d/γ_d. ∎
[numerical] K_ε in ℝ³: ratio 0.3037607 (ε = 0.1), 0.3603100 (0.01), 0.3663335 (0.001), limit 0.3670068 (code_A/families3.py,
mean width by the exact edge formula w̄ = (4π)^{-1}Σ_e ℓ_e·(exterior dihedral angle)).

**Proposition A3 [proved].** (1/6)/γ_d ≤ M_d ≤ (d/(d+1))/γ_d for all d ≥ 2; hence c_1√d ≤ M_d ≤ c_2√d.
[conditional on MRTY and on D_d → D_∞ (MTY)] M_d/√d → D_∞√(π/2) = 0.2526923 (numerically M_100/10 = 0.25158).
*Proof.* Lower: D_d ≥ 1/6 (take ℓ ≡ 1: I_2/I_1 − I_1/I_0 = 2/3 − 1/2) and Theorem A2(i). Upper: put K ⊂ {0 ≤ ⟨x,u⟩ ≤ w},
w = w_K(u), touching both planes. By Minkowski–Radon, w/(d+1) ≤ ⟨c(K),u⟩ ≤ dw/(d+1); trivially 0 ≤ ⟨c(∂K),u⟩ ≤ w. So
|⟨c − c_∂,u⟩| ≤ dw/(d+1). With u the direction of c − c_∂ and Lemma A1: |c − c_∂| ≤ (d/(d+1)) diam K ≤ (d/(d+1)) w̄/γ_d.
Finally γ_d√d → √(2/π) (Γ(d/2)/Γ((d+1)/2) ~ (d/2)^{−1/2}). ∎

**Proposition A4 (other sizes).**
(a) [lower bound proved; upper bound conditional on MRTY] sup |c−c_∂|/R(K) = 2D_d (R = circumradius): diam ≤ 2R gives ≤; the
MRTY bodies satisfy R(K_ε) → R([0,e_1]) = 1/2 (R is 1-Lipschitz in d_H).
(b) [same tags] For p ∈ (−1,∞) \ {0} let w_p(K) = (∫ w_K(u)^p dσ)^{1/p} (p = 0: exp∫log w_K dσ). Then the constant is D_d/γ_{d,p},
γ_{d,p} = w_p([0,e_1]) = (∫|u_1|^p dσ)^{1/p} ∈ (0,∞). Proof: w_p is monotone in K for every p, so w_p(K) ≥ γ_{d,p} diam K; for the
MRTY bodies |u_1| ≤ w_{K_ε}(u) ≤ |u_1| + 2C_ℓε, and |u_1|^p is σ-integrable for p > −1 (and log|u_1| for p = 0), so dominated
convergence gives w_p(K_ε) → γ_{d,p}. (p = 1 is Theorem A2; p = ∞ is the diameter.)
(c) [proved] No finite constant exists for: w_p with p ≤ −1; the minimal width; the inradius; the intrinsic volumes
V_k^{1/k}, 2 ≤ k ≤ d (in particular surface area^{1/(d−1)} and volume^{1/d}). Witness: the thin right circular cone
C_ε = conv({0} ∪ ({e_1} + εB^{d−1})). Volume density along x_1 is ∝ x^{d−1}, so ⟨c,e_1⟩ = d/(d+1); the lateral surface has
density √(1+ε²)|S^{d−2}|(εx)^{d−2} and the base has area O(ε^{d−1}), so ⟨c(∂C_ε),e_1⟩ → (d−1)/d. Hence
|c − c_∂| → 1/(d(d+1)) > 0, while w_min, inradius ≤ 2ε, V_k(C_ε) → V_k(segment) = 0 for k ≥ 2 (continuity of V_k), and for
p ≤ −1: w_{C_ε}(u) ≤ |u_1| + 2ε and ∫(|u_1| + 2ε)^p dσ → ∫|u_1|^p dσ = ∞ (monotone convergence), so w_p(C_ε) → 0. ∎

**Proposition A5 (explicit families in ℝ³; limits of |c − c_∂|/w̄, where w̄ → 1/2 in each case) [proved].**
- thin cone (d = 3 case of A4(c)): |c−c_∂| → 1/12, ratio → 1/6;
- thin double cone with apexes 0, e_1 and rim at x_1 = β: volume density ∝ (x/β)² on [0,β], ((1−x)/(1−β))² on [β,1], giving
  ⟨c,e_1⟩ = (2β+1)/4; lateral density ∝ x/β, (1−x)/(1−β), giving ⟨c_∂,e_1⟩ → (β+1)/3; ratio → |2β−1|/6 ≤ 1/6;
- bodies symmetric about a point (cylinders, boxes, ellipsoids): c = c_∂, ratio 0;
- thin tetrahedron T_ε = conv{(0,±ε,0), (1,0,0), (1,0,ε²)}: its section at x_1 = t is [−ε(1−t), ε(1−t)] × [0, ε²t], so T_ε is the
  MRTY body with ℓ(t) = 1 − t; I_2/I_1 − I_1/I_0 = 1/2 − 1/3 = 1/6, ratio → 1/3. [numerical] 0.2716431, 0.3267167, 0.3326672,
  0.3332667 for ε = 10^{−1}, …, 10^{−4} (code_A/tetra_check.py); random tetrahedra reach only 0.2823 (code_A/families3.py);
- MRTY bodies with ℓ(t) = (1 − t) + b*t, b* = (√3 − √2)/(2√2 − √3): ratio → 2D_3 = 0.3670068 = M_3 (Theorem A2).
So, contrary to the suggested angle, cones and double cones are far from extremal; the extremal sequences are doubly degenerate
("flat needles": thickness ε, flatness ε²) and are the same as for the diameter problem.

## 3. The Steiner point through cross-sections (B1)
Let K ⊂ ℝ^d be a convex body with {x_1 : x ∈ K} = [0,1]. For t ∈ [0,1] let K_t = {z ∈ e_1^⊥ : te_1 + z ∈ K} and, for ω in the unit
sphere S^{d−2} of e_1^⊥, G_ω(t) := h_{K_t}(ω). Since K_{(1−λ)t+λt'} ⊇ (1−λ)K_t + λK_{t'}, G_ω is concave on [0,1], hence
differentiable at all but countably many t. Let W(θ) = ∫_0^θ sin^{d−2}φ dφ and Φ_d(a) = W(π/2 + arctan a)/W(π) (a ∈ ℝ). Φ_d is
continuous, strictly increasing from 0 to 1, Φ_d(0) = 1/2, Φ_d(−a) = 1 − Φ_d(a); Φ_2(a) = 1/2 + arctan(a)/π,
Φ_3(a) = (1 + a/√(1+a²))/2.

**Theorem B1 [proved].** ⟨s(K), e_1⟩ = ∫_{S^{d−2}} ∫_0^1 Φ_d(G_ω'(t)) dt dσ_{d−2}(ω).
(For d = 2, S^0 = {±e_2} with mass 1/2 each.)

*Proof.* Step 1: s(K) = ∫ x_K(v) dσ(v), where x_K(v) = ∇h_K(v) is the unique point of the support set F(K,v) for σ-a.e. v.
Indeed h = h_K is convex, 1-homogeneous and Lipschitz, ∇h exists a.e., is 0-homogeneous, and ∇h(v) = x_K(v) where h is
differentiable (Schneider, Convex Bodies, Cor. 1.7.3). The divergence theorem on B^d (valid for Lipschitz functions) gives
∫_{B^d} ∂_i h dx = ∫_{S^{d−1}} h(u)u_i dH^{d−1}; by homogeneity the left side is (1/d)∫_{S^{d−1}} ∂_i h dH^{d−1}. Dividing by
|S^{d−1}|: ∫ ∇h dσ = d∫ h(u)u dσ(u) = s(K).
Step 2 (coordinates). Every v ∈ S^{d−1} \ {±e_1} is uniquely v = cos ψ e_1 + sin ψ ω with ψ ∈ (0,π), ω ∈ S^{d−2}, and
dσ(v) = sin^{d−2}ψ dψ dσ_{d−2}(ω)/W(π).
Step 3 (one plane). Fix ω and ψ ∈ (0,π), v = cos ψ e_1 + sin ψ ω. For x ∈ K with x_1 = s we have ⟨x,ω⟩ ≤ G_ω(s), with equality
attained, so h_K(v) = max_{s∈[0,1]} φ(s), φ(s) := s cos ψ + G_ω(s) sin ψ, and every x ∈ F(K,v) has x_1 ∈ argmax φ (since
h_K(v) = ⟨x,v⟩ ≤ φ(x_1) ≤ max φ). φ is concave. Let t ∈ (0,1) be a point of differentiability of G_ω and
θ_t := π/2 + arctan G_ω'(t) ∈ (0,π); then cot θ_t = −G_ω'(t) and φ'(t) = sin ψ (cot ψ − cot θ_t). If ψ < θ_t then φ'(t) > 0, and
concavity gives φ(s) ≤ φ(t) + φ'(t)(s−t) < φ(t) for s < t, so argmax φ ⊂ [t,1]; if ψ > θ_t, symmetrically argmax φ ⊂ [0,t].
Step 4 (layer cake). Let N ⊂ S^{d−1} be the σ-null set where F(K,v) is not a singleton and X(v) := (x_K(v))_1 ∈ [0,1] off N. By
Step 3, for v ∉ N and a.e. t: 1{ψ < θ_t} ≤ 1{X(v) ≥ t} and 1{X(v) > t} ≤ 1{ψ ≤ θ_t}. Since X = ∫_0^1 1{X ≥ t}dt = ∫_0^1 1{X > t}dt,
∫_0^1 1{ψ < θ_t} dt ≤ X(v) ≤ ∫_0^1 1{ψ ≤ θ_t} dt.
Integrate in ψ against sin^{d−2}ψ dψ/W(π) (for σ_{d−2}-a.e. ω the set of ψ with v ∈ N is null, by Fubini); by Tonelli and since
{ψ = θ_t} is a single point, both bounds give ∫_0^1 W(θ_t)/W(π) dt = ∫_0^1 Φ_d(G_ω'(t)) dt. Integrating over ω and using Steps 1–2
gives the theorem. (Measurability: t ↦ G_ω'(t) is a pointwise limit of difference quotients, jointly measurable in (t, ω).) ∎

[numerical] For 5 random polytopes in ℝ³ the right side (computed slab by slab, code_A/poly3.py) agrees with the Steiner point
computed from external angles (solid angles of normal cones) to 9 digits; for the wedges of §5 to 10 digits.

**Corollary B1' [proved] (planar formula).** If d = 2 and K = {(x,y): 0 ≤ x ≤ 1, g(x) ≤ y ≤ G(x)} (G concave, g convex), then
⟨s(K),e_1⟩ = 1/2 + (1/2π)∫_0^1 (arctan G'(x) − arctan g'(x)) dx.
*Proof.* G_{e_2} = G and G_{−e_2} = −g in Theorem B1; Φ_2(a) + Φ_2(−b) = 1 + (arctan a − arctan b)/π. ∎

**Lemma B1'' [proved] (antipodal pairing).** For every K as above, with w_t(ω) := w_{K_t}(ω) = G_ω(t) + G_{−ω}(t),
⟨s(K),e_1⟩ = ∫∫ ½(Φ_d(G_ω'(t)) + Φ_d(G_{−ω}'(t))) dt dσ_{d−2}(ω), and the integrand is ≤ 1/2 where ∂_t w_t(ω) ≤ 0 and < 1
everywhere. Hence ⟨s(K),e_1⟩ ≤ 1/2 + (1/2)·(σ_{d−2} ⊗ dt)({(ω,t) : ∂_t w_t(ω) > 0}).
*Proof.* Average Theorem B1 over ω and −ω (σ_{d−2} is invariant under ω ↦ −ω). If a + b ≤ 0 then Φ_d(a) + Φ_d(b) ≤
Φ_d(a) + Φ_d(−a) = 1; always Φ_d(a) + Φ_d(b) < 2. Apply with a = G_ω'(t), b = G_{−ω}'(t), a + b = ∂_t w_t(ω). ∎

## 4. The plane: S_2 = B_2 = 1/2 (B2)
**Theorem B2 [proved].** For every planar convex body K and unit vector u,
|⟨s(K) − c(K), u⟩| < w_K(u)/2 and |⟨s(K) − c(∂K), u⟩| < w_K(u)/2. The constant 1/2 is best possible in both inequalities.

*Proof.* All three points are equivariant under similarities, so we may assume u = e_1 and that K projects onto [0,1]; replacing
u by −u gives the absolute values. Write K = {0 ≤ x ≤ 1, g ≤ y ≤ G} with G concave, g convex, f = G − g concave, continuous on
[0,1] (G and g are continuous on the closed interval: upper/lower semicontinuity from closedness plus concavity/convexity), f > 0
on (0,1). Let f'_+ be the right derivative (nonincreasing on (0,1)) and x_0 := sup{t ∈ (0,1) : f'_+(t) > 0} (sup ∅ = 0). Then f is
nondecreasing on [0, x_0] and nonincreasing on [x_0, 1], and f(x_0) = max f.

Step 1 (Steiner point). For a.e. t < x_0: G' − g' = f' > 0, and arctan G' − arctan g' < π always. For a.e. t > x_0: G' ≤ g',
so arctan G' − arctan g' ≤ 0. By Corollary B1', s_x := ⟨s(K),e_1⟩ ≤ 1/2 + (1/2π)·π x_0 = (1 + x_0)/2, strictly if x_0 > 0.

Step 2 (centroid). c_x := ⟨c(K),e_1⟩ = ∫tf/∫f. Now ∫_{x_0}^1 (t − x_0/2) f dt ≥ 0, and since f is nondecreasing on [0, x_0],
∫_0^{x_0} (t − x_0/2) f dt = ∫_0^{x_0} (t − x_0/2)(f(t) − f(x_0/2)) dt ≥ 0 (the factors have the same sign). Hence c_x ≥ x_0/2.

Step 3 (boundary centroid): c_∂x := ⟨c(∂K),e_1⟩ ≥ x_0/2. If x_0 = 0 this is trivial. Let x_0 > 0, E := K ∩ {x = x_0} (a vertical
segment of length f(x_0) > 0) and K⁻ := K ∩ {x ≤ x_0}. The part ∂K ∩ {x ≥ x_0} contains an arc of ∂K joining the two endpoints of E
(if x_0 = 1 it is E itself), of length ≥ f(x_0), on which x − x_0/2 ≥ x_0/2 > 0. Hence
∫_{∂K}(x − x_0/2) dH¹ ≥ ∫_{∂K∩{x<x_0}}(x − x_0/2) dH¹ + (x_0/2) f(x_0) = ∫_{∂K⁻}(x − x_0/2) dH¹,
because ∂K⁻ is the union of the closure of ∂K ∩ {x < x_0} and E. It remains to prove:
(★) if Q is a planar convex body projecting onto [0,b] whose chord-length function is nondecreasing, then ∫_{∂Q}(x − b/2)dH¹ ≥ 0.
The similarity (x,y) ↦ (x,y)/b preserves the hypothesis and multiplies the integral by b^{−2}, so we may assume b = 1. Let
Q = {0 ≤ x ≤ 1, g ≤ y ≤ G}, f = G − g nondecreasing, ρ := √(1+G'²) + √(1+g'²) (right derivatives). The
boundary consists of the vertical sides of lengths f(0), f(1) and the two graphs, so
T := ∫_{∂Q}(x − 1/2) dH¹ = (f(1) − f(0))/2 + ∫_0^1 (t − 1/2) ρ(t) dt.
Since a ↦ √(1+a²) is 1-Lipschitz, G' is nonincreasing and g' nondecreasing: for s < t,
√(1+G'(t)²) − √(1+G'(s)²) ≥ G'(t) − G'(s) and √(1+g'(t)²) − √(1+g'(s)²) ≥ −(g'(t) − g'(s)).
So ρ − f' is nondecreasing on (0,1). With Λ(t) = t(1−t)/2 ≥ 0 (Λ' = 1/2 − t), integration by parts on [ε, 1−ε]
(Stieltjes; ρ and f' are of bounded variation there) gives
∫_ε^{1−ε}(t − 1/2)ρ dt = −[Λρ]_ε^{1−ε} + ∫ Λ dρ ≥ −[Λρ]_ε^{1−ε} + ∫ Λ df' = −[Λ(ρ − f')]_ε^{1−ε} + ∫_ε^{1−ε}(t − 1/2) f' dt.
The boundary terms vanish as ε → 0: ρ ≤ 2 + |G'| + |g'|, and ε|G'(ε)| → 0 because G' is monotone near 0, bounded on one side, and
|∫_0^ε G'| = |G(ε) − G(0)| → 0 (similarly for g' and at 1). Since f is continuous and nondecreasing with f' ≥ 0 a.e.,
f(1) − f(0) = ∫_0^1 f'. Therefore T ≥ (1/2)∫_0^1 f' + ∫_0^1 (t − 1/2) f' = ∫_0^1 t f'(t) dt ≥ 0. This proves (★) and Step 3.

Step 4 (conclusion). s_x − c_x ≤ (1+x_0)/2 − x_0/2 = 1/2 and s_x − c_∂x ≤ 1/2, strictly: if x_0 > 0 by Step 1; if x_0 = 0 then
s_x ≤ 1/2 while c_x > 0 and c_∂x > 0 (K has interior points, ∂K ⊄ {x = 0}).

Step 5 (sharpness). T_{H,δ} = conv{(0,±H), (1,±H(1+δ))}. Here G' = Hδ = −g', so s_x = 1/2 + arctan(Hδ)/π;
c_x = (1/2 + δ/3)/(1 + δ/2); c_∂x = (2H(1+δ) + √(1+H²δ²))/(2H(2+δ) + 2√(1+H²δ²)). With H = δ^{−2}, δ → 0: s_x → 1,
c_x → 1/2, c_∂x → 1/2. ∎

[numerical] 3000 random polygons: max(s_x − (1+x_0)/2) = −0.0006, max(x_0/2 − c_x) = −0.035, max(x_0/2 − c_∂x) = −0.0045,
max|s_x − c_x| = 0.285, max|s_x − c_∂x| = 0.216; Nelder–Mead over hexagons (40 starts) reaches 0.4857 and 0.4841; trapezoids
T_{H,δ}: 0.499960 and 0.499943 at (H,δ) = (10^8, 10^{-4}) (code_A/planar.py).

Remarks. (1) Consequently |s(K) − c(K)| < diam K/2 and |s(K) − c(∂K)| < diam K/2 in the plane (probably not sharp: the
extremal sequences above have diam → ∞ relative to the width). (2) Together with NRY (1/6 for (c, c_∂)), all three pairs of the
centers c(K), c(∂K), s(K) of planar bodies now have sharp width constants: 1/6, 1/2, 1/2.

## 5. Dimensions d ≥ 3: lower bounds and a restricted class (B3, B4)
**Wedges.** W(L,a,τ) = {x ∈ ℝ^d : 0 ≤ x_1 ≤ 1, |x_2| ≤ L + a x_1, |x_j| ≤ τ(1 − x_1) (3 ≤ j ≤ d)}, width 1 in direction e_1.
Its sections are K_t = [−(L+at), L+at] × [−τ(1−t), τ(1−t)]^{d−2}, so G_ω(t) = (L+at)|ω_2| + τ(1−t)Σ_{j≥3}|ω_j| and
G_ω' ≡ a|ω_2| − τΣ_{j≥3}|ω_j| =: g(ω). W(L,a,τ) = conv(P_0 × {0} ∪ P_1 × {1}) with P_0 the box [−L,L] × [−τ,τ]^{d−2} and P_1
the segment [−(L+a), L+a] × {0}.

**Proposition B3 [proved].** S_d ≥ (d−1)/d and B_d ≥ (2d−3)/(2d−2) for d ≥ 3.
*Proof.* By Theorem B1, s_x = ∫Φ_d(g(ω))dσ_{d−2}. If a → ∞ and a/τ → ∞ then g(ω) → +∞ for every ω with ω_2 ≠ 0 (σ-a.e.),
so s_x → 1 by dominated convergence.
Centroid: A(t) = 2(L+at)(2τ(1−t))^{d−2}, so c_x = ∫t(L+at)(1−t)^{d−2}dt / ∫(L+at)(1−t)^{d−2}dt → ∫t(1−t)^{d−2}/∫(1−t)^{d−2}
= 1/d as a/L → 0. With τ = 1, a = k, L = k², k → ∞: s_x − c_x → 1 − 1/d.
Boundary centroid: the facets are the back facet x_1 = 0 (area 2L(2τ)^{d−2}, x_1 = 0); the 2(d−2) facets x_j = ±τ(1−x_1), each of
area √(1+τ²)∫_0^1 2(L+at)(2τ(1−t))^{d−3}dt with x_1-centroid → ∫t(1−t)^{d−3}/∫(1−t)^{d−3} = 1/(d−1) as a/L → 0; the two facets
x_2 = ±(L + ax_1), each of area √(1+a²)(2τ)^{d−2}/(d−1); the set x_1 = 1 is (d−2)-dimensional. As τ → ∞ and a/L → 0 the total
area of the 2(d−2) slanted facets is 2L(2τ)^{d−2}(1 + o(1)) (equal to the back facet), and the facets x_2 = ±(L + ax_1) are
o(L τ^{d−2}). So c_∂x → (1/2)·0 + (1/2)·1/(d−1). With τ = k, a = k², L = k³: s_x − c_∂x → 1 − 1/(2(d−1)). ∎
[numerical] d = 3, exact closed forms (checked against the polytope code to 10 digits): s_x − c_x = 0.585, 0.6584, 0.66584,
0.666584, 0.6666616 for k = 10,…,10^6 (τ = 1, a = k, L = k²); s_x − c_∂x = 0.6739, 0.74238, 0.749239, 0.749924, 0.7499924 for
k = 10,…,10^5 (τ = k, a = k², L = k³) (code_A/steiner3.py). Random multi-scale prismatoids conv(P_0×{0}, P_1×{1}) (6000) reach
only 0.519 and 0.498: the near-extremal bodies are three-scale degenerate. Differential evolution over prismatoids with
rotated rectangles P_0, P_1 (8 parameters) reaches max(s_x − c_x) = 0.664626 < 2/3 at a wedge-like configuration; over pairs of
triangles 0.624511 (code_A/prism_test.py).

**Proposition B4 [proved] (bodies of revolution).** If K ⊂ ℝ^d projects onto [0,1] along e_1 and every section K_t is a
(d−1)-ball centred on the x_1-axis, then |s_x − c_x| < 1/2, and 1/2 is sharp in this class for every d ≥ 2.
*Proof.* Sections B(0, r(t)), r concave; G_ω = r for all ω. With x_0 = sup{r'_+ > 0}: Φ_d(r') < 1 on (0,x_0) and ≤ 1/2 on
(x_0,1), so s_x ≤ (1+x_0)/2 (strict if x_0 > 0); A = c r^{d−1} is nondecreasing on [0,x_0], so c_x ≥ x_0/2 as in Theorem B2, Step 2;
if x_0 = 0, s_x ≤ 1/2 < 1/2 + c_x. Sharpness: r(t) = R(1+δt) with Rδ → ∞, δ → 0 gives s_x = Φ_d(Rδ) → 1, c_x → 1/2. The
reverse inequality follows by the reflection t ↦ 1 − t. ∎
(An earlier version of this section treated bodies with axis-parallel box sections; that case is contained in Theorem B6.)

## 6. The sharp constant S_d = (d−1)/d (B5, B6)
**Lemma B5 [proved] (volume of a Minkowski combination).** Let K, L ⊂ ℝ^n (n ≥ 1) be compact convex sets and suppose
w_L(ω) ≥ w_K(ω) for some unit vector ω. Then vol_n((1−λ)K + λL) ≥ (1−λ)^{n−1} vol_n(K) for every λ ∈ [0,1].
*Proof.* If vol_n K = 0 there is nothing to prove. Otherwise w_K(ω) > 0, so w_L(ω) > 0 and there are y, x ∈ L with
⟨x − y, ω⟩ = w_L(ω). Put v = (x − y)/|x − y|; then ⟨v, ω⟩ > 0 and |x − y| = w_L(ω)/⟨v,ω⟩. Let ℓ_K(v) be the length of a longest
chord of K parallel to v (it exists by compactness), say q − p = ℓ_K(v)v with p, q ∈ K. Then w_K(ω) ≥ ⟨q − p, ω⟩ = ℓ_K(v)⟨v,ω⟩,
hence |x − y| ≥ w_K(ω)/⟨v,ω⟩ ≥ ℓ_K(v). By Fubini over the projection K|v^⊥ (each fibre is a chord of length ≤ ℓ_K(v)),
vol_n K ≤ ℓ_K(v) vol_{n−1}(K|v^⊥) ≤ |x − y| vol_{n−1}(K|v^⊥).
Now (1−λ)K + λL ⊇ (1−λ)K + λ[y,x] = λy + ((1−λ)K + [0, λ(x−y)]). For a compact convex M and a vector z,
vol_n(M + [0,z]) = vol_n M + |z| vol_{n−1}(M|z^⊥) (each fibre of M in direction z is an interval and is lengthened by |z|).
With M = (1−λ)K and z = λ(x − y):
vol_n((1−λ)K + λL) ≥ (1−λ)^n vol_n K + λ(1−λ)^{n−1}|x − y| vol_{n−1}(K|v^⊥) ≥ (1−λ)^n vol_n K + λ(1−λ)^{n−1} vol_n K
= (1−λ)^{n−1} vol_n K. ∎
Equality holds for all λ when K is the unit cube and L = [0, e_1]. For n = 2, expanding
A((1−λ)K + λL) = (1−λ)²A(K) + 2λ(1−λ)V(K,L) + λ²A(L), the lemma is equivalent to the mixed-area inequality
V(K,L) ≥ A(K)/2 whenever some width of L is at least the corresponding width of K.
[numerical] Worst cases (L rescaled so that max_ω w_L(ω)/w_K(ω) = 1 on a dense sample of directions; random K, L including
segments and triangles): min vol((1−λ)K + λL)/((1−λ)^{n−1}vol K) = 1.0033 for n = 2 (3000 pairs) and 1.0616 for n = 3 (600 pairs),
λ ∈ {0.1, …, 0.99} (code_A/peak_test.py).

**Peak times.** Let K be as in §3 (projection [0,1] along e_1) and w_t(ω) = w_{K_t}(ω), ω ∈ S^{d−2}. For each ω the function
t ↦ w_t(ω) is concave and continuous on [0,1] (G_{±ω} are concave, and upper semicontinuous by closedness of K, hence continuous
on the closed interval). Let τ(ω) ∈ [0,1] be its smallest maximizer and T := sup_ω τ(ω) ∈ [0,1] (the largest peak time). Two
facts about a concave continuous function with smallest maximizer τ: it is strictly increasing on [0, τ], and every derivative
that exists at a point t > τ is ≤ 0 (the left derivative at t is ≤ (w_t − w_τ)/(t − τ) ≤ 0). Consequently:
(P1) for every ω and every t > T at which ∂_t w_t(ω) exists, ∂_t w_t(ω) ≤ 0;
(P2) for 0 ≤ s < r < T there is ω with w_r(ω) > w_s(ω) (take ω with τ(ω) > r).

**Theorem B6 [proved].** For every convex body K ⊂ ℝ^d, d ≥ 2, and every unit vector u,
|⟨s(K) − c(K), u⟩| < ((d−1)/d) w_K(u).
With Proposition B3 (d ≥ 3) and Theorem B2 (d = 2): **S_d = (d−1)/d for every d ≥ 2**, and the supremum is not attained.
More precisely, if u = e_1 and K projects onto [0,1], then s_x ≤ (1+T)/2 (strictly if T > 0) and c_x ≥ T/d.

*Proof.* Both points are equivariant under similarities, so we may assume u = e_1 and that K projects onto [0,1]; replacing
u by −u gives the absolute value.
Step 1 (Steiner point): s_x ≤ (1 + T)/2, strictly if T > 0. By (P1) the set {(ω,t) : ∂_t w_t(ω) > 0} is contained in
S^{d−2} × [0,T], so Lemma B1'' gives s_x ≤ 1/2 + T/2. If T > 0 and that set is null, Lemma B1'' gives s_x ≤ 1/2 < (1+T)/2; if it
has positive measure, the strict pointwise bound (integrand < 1 there) makes the inequality strict.
Step 2 (volume profile): A(t) := vol_{d−1}(K_t) satisfies A(t) ≥ ((T − t)/(T − s))^{d−2} A(s) for 0 ≤ s < t < T; that is,
A(t)/(T − t)^{d−2} is nondecreasing on [0,T). Indeed, for r ∈ (t,T) put λ = (t − s)/(r − s). By convexity of K,
K_t ⊇ (1−λ)K_s + λK_r; by (P2) some width of K_r exceeds the corresponding width of K_s, so Lemma B5 in e_1^⊥ (n = d − 1) gives
A(t) ≥ (1−λ)^{d−2}A(s) = ((r − t)/(r − s))^{d−2}A(s). Let r ↑ T.
Step 3 (centroid): c_x ≥ T/d. This is trivial if T = 0. If T > 0, write A(t) = (T − t)^{d−2}m(t) on [0,T) with m nondecreasing
(Step 2). Chebyshev's integral inequality (for a probability measure μ and nondecreasing f, g: ∫fg dμ ≥ ∫f dμ ∫g dμ), applied with
μ ∝ (T − t)^{d−2}dt on [0,T], f(t) = t and g = min(m, M), and then M → ∞ by monotone convergence, gives
∫_0^T tA dt ≥ (∫_0^T t(T−t)^{d−2}dt / ∫_0^T (T−t)^{d−2}dt) ∫_0^T A dt = (T/d)∫_0^T A dt.
Moreover ∫_T^1 tA dt ≥ T∫_T^1 A dt ≥ (T/d)∫_T^1 A dt. Adding, c_x = ∫_0^1 tA / ∫_0^1 A ≥ T/d.
Step 4 (conclusion). s_x − c_x ≤ (1+T)/2 − T/d = 1/2 + (d−2)T/(2d) ≤ (d−1)/d. The inequality is strict: if T > 0 by Step 1; if
T = 0 then s_x ≤ 1/2 and c_x > 0 (c(K) is an interior point), so s_x − c_x < 1/2 ≤ (d−1)/d. ∎

Remarks. (1) For d = 2, T is the point x_0 of Theorem B2 (the smallest maximizer of the chord length), and Steps 1–3 reduce to
Theorem B2, Steps 1–2. (2) The wedges of §5 satisfy T = 1, s_x → 1 and c_x → 1/d: both steps are asymptotically tight on the same
sequence, and Lemma B5 is asymptotically an equality there (box versus segment parallel to an edge). (3) The centroid bound
c_x ≥ max(T/d, 1/(d+1)) is a one-sided strengthening of the Minkowski–Radon bound for bodies whose sections grow in some direction
up to time T; the planar bound c_x ≥ x_0/2 does not extend to c_x ≥ T/2 when d ≥ 3 (wedges). (4) The bound of Step 1 uses only
the set of growing directions, but the theorem needs the volume information of Step 2 as well; neither half alone gives (d−1)/d.
[numerical] 150 random multi-scale polytopes in ℝ³ (5–11 vertices, coordinate scales e^{±3}; T computed exactly at the vertex
levels, 4000 directions): min(c_x − T/3) = 0.109, min((1+T)/2 − s_x) = 0.050, A(t)/(T − t) nondecreasing on a 400-point grid,
max(s_x − c_x − 1/2 − T/6) = −0.262 (code_A/peak_test.py). For prismatoids conv(P_0 × {0} ∪ P_1 × {1}) in ℝ³ the bound
c_x ≥ p/2 − 1/6, p = σ_1{ω : w_{P_1}(ω) > w_{P_0}(ω)}, which is what Lemma B1'' needs, has minimal slack 0.00175 under differential
evolution over rotated rectangles (0.0478 over triangle pairs, 0.0439 over triangle/segment pairs), approached at wedge-like
configurations (code_A/ml_adversarial.py).

## 7. What remains open: the pair (Steiner point, boundary centroid) for d ≥ 3 (B7, B8)
**Proposition B7 [conditional on MRTY Thm 1.1, width form].** B_d < (d−1)/d + D_d; in particular B_3 < 2/3 + 0.18351 = 0.85017.
*Proof.* |⟨s − c_∂, u⟩| ≤ |⟨s − c, u⟩| + |⟨c − c_∂, u⟩| < ((d−1)/d) w_K(u) + D_d w_K(u) by Theorem B6 and MRTY. ∎
Unconditionally B_d ≤ 1 (s and c_∂ lie in the slab of width w_K(u)). Together with Proposition B3:
(2d−3)/(2d−2) ≤ B_d ≤ min(1, (d−1)/d + D_d), e.g. 0.75 ≤ B_3 ≤ 0.8502.

**Lemma B8 [proved] (reduction).** Let K project onto [0,1] along e_1, with largest peak time T > 0, and let 0 ≤ β ≤ T. Then
∫_{∂K}(x_1 − β) dH^{d−1} ≥ ∫_{∂Q}(x_1 − β) dH^{d−1}, where Q := K ∩ {x_1 ≤ T}. The body Q has the same sections as K over [0,T]
and, after the similarity x ↦ x/T, largest peak time 1.
*Proof.* Orthogonal projection along e_1 onto {x_1 = T} is 1-Lipschitz and maps ∂K ∩ {x_1 ≥ T} onto a set containing K_T (the
ray from a point of K_T in direction e_1 leaves K at a point of ∂K with x_1 ≥ T). So H^{d−1}(∂K ∩ {x_1 ≥ T}) ≥ vol_{d−1}(K_T), and
x_1 − β ≥ T − β ≥ 0 there. Hence ∫_{∂K ∩ {x_1 ≥ T}}(x_1 − β) ≥ (T − β)vol_{d−1}(K_T) = ∫_{K_T}(x_1 − β). Since ∂Q is the union of
the closure of ∂K ∩ {x_1 < T} and the facet K_T (if T = 1, Q = K), the inequality follows. The sections of Q over [0,T] are those
of K, so the peak times of Q are those of K (all ≤ T), and (P2) holds on [0,T). ∎

**Missing lemma MLB [open].** If K ⊂ ℝ^d projects onto [0,1] along e_1 and for all 0 ≤ s < r < 1 some width of K_r exceeds the
corresponding width of K_s (equivalently, T = 1), then ⟨c(∂K), e_1⟩ ≥ 1/(2(d−1)).
By Lemma B8 with β = T/(2(d−1)) and scaling, MLB gives c_∂x ≥ T/(2(d−1)) for every K; with Step 1 of Theorem B6,
s_x − c_∂x < (1+T)/2 − T/(2(d−1)) ≤ (2d−3)/(2d−2), i.e. B_d = (2d−3)/(2d−2) (B_3 = 3/4) by Proposition B3.
Evidence. (a) d = 2: MLB is (★) in Theorem B2, Step 3 (T = 1 means that the chord length is nondecreasing). (b) MLB is tight:
the wedges have T = 1 and c_∂x → 1/(2(d−1)). (c) [numerical] d = 3: 150 random polytopes give min(c_∂x − T/4) = 0.1515; differential
evolution over prismatoids with rotated rectangles or segments and some dominating width gives min(c_∂x − 1/4) = 0.000066, at a
wedge-like configuration (code_A/bc_test.py). (d) The disk-to-segment prismatoids conv(D_R × {0} ∪ [−κR, κR]e_2 × {1}) have T = 1
for κ > 1; as R → ∞ and then κ ↓ 1, c_∂x → (π + 2)/(6π) ≈ 0.27277 (lateral density ≈ R²[(2π − 4)(1 − t) + 4t], back facet πR²;
[numerical] 0.272882 for κ = 1.001, R = 10^4, D_R replaced by a regular 400-gon). So the constant 1/4 is not approached by round
cross-sections.
Obstruction. The lateral area density is λ(t) = ∫√(1 + (∂_t h_{K_t}(ν))²) dS_{K_t}(ν) (S_{K_t} the surface area measure of K_t in
e_1^⊥), while Step 2 of Theorem B6 controls only the volume profile. For d = 2 the proof of (★) used that λ − ∂_t(chord length)
is nondecreasing; for d ≥ 3 the analogous quantity ∫(√(1+v²) − v) dS_{K_t} has a nondecreasing integrand (v = ∂_t h_{K_t} is
nonincreasing in t), but the measure S_{K_t} moves with t, and no monotonicity is available.

Not attacked: Q4 of NOTE.md (diameter and mean-width normalizations of the Steiner pairs; centroid versus circumcenter in ℝ^d).
