Curated by Paata Ivanisvili

# Blind reconstruction A: claims A1–A3, B1, C1, C2 (statements in `blind_statements_A.md`)

Started: Tue Dec 29, 11:45 AM PT. Input read: `targets/ROLES.md` (role "Blind reconstructor"), `blind_statements_A.md`, and the sections "Statement" and "Previous results" of the sheets N121, N100, N084 (nothing from
these sections is used in the proofs). No section "Our progress", proof file, audit file or catalog recheck file was opened. The starting ideas named in the task (one line per claim) were known.

Status table (updated at the end):

| claim | verdict | level |
|---|---|---|
| A1 | PROVED | 1 |
| A2 | PROVED | 1 |
| A3 | PROVED (last step: interval-arithmetic certificate, 14123 boxes) | 1 |
| B1 | PROVED | 1 |
| C1 | PROVED | 1 |
| C2 | PROVED, with (log λ)^{−n} | 1 |

No hint was requested. No correction to the statements is necessary; in C2 the exponent of the logarithm can be specified as n.

(Sections follow in the order A1, B1, C1, A2, A3, C2.)

---

## A1. |s(K)−c(K)| < C_d·w̄(K), C_d = (d−1)/(2(d+1)γ_d), sharp — PROVED (level 1)

**Notation.** σ = normalized surface measure on S^{d−1}; h = h_K support function; w(u) = h(u)+h(−u); w̄(K) = ∫w dσ; s(K) = d∫h(u)u dσ(u)
(the usual formula, since ∫u⊗u dσ = I/d); γ_d = ∫|u_1|dσ. G = (G_1,G′) is a standard Gaussian vector in ℝ^d. If φ is positively homogeneous of degree 1,
then by polar coordinates (|G| and G/|G| are independent, E|G|² = d)

  E φ(G) = E|G|·∫φ dσ,  E[φ(G)|G_1|] = d∫φ(u)|u_1|dσ(u). (1)

In particular E|G_1| = E|G|·γ_d. Both sides of the claim are translation invariant (s, c are translation covariant), so let c(K) = 0.

**Step 1 (Minkowski–Radon inequality).** h(−u) ≤ d·h(u) for all u ∈ S^{d−1}. *Proof.* Let α = −h(−u), β = h(u), L = β−α > 0, f(t) = Vol_{d−1}(K∩{x·u = α+t}),
0 ≤ t ≤ L. By Brunn–Minkowski g = f^{1/(d−1)} is concave and ≥ 0 on [0,L], hence g(t)/t is non-increasing on (0,L] and so is ρ(t) = f(t)/t^{d−1}. By Chebyshev's
inequality for one increasing and one non-increasing function, for the measure t^{d−1}dt on [0,L],

  −α = c(K)·u−α = ∫tρ t^{d−1}dt / ∫ρ t^{d−1}dt ≤ ∫_0^L t^d dt/∫_0^L t^{d−1}dt = dL/(d+1).

So h(−u) ≤ (d/(d+1))(h(u)+h(−u)), which is h(−u) ≤ d h(u). ∎ Applied to u and −u: with a = h(u), b = h(−u) (both > 0, because 0 is an interior point), a ≤ db
gives (a−b)/(a+b) ≤ (d−1)/(d+1). Hence

  h(u)−h(−u) ≤ ((d−1)/(d+1)) w(u) for all u. (2)

**Step 2.** Let s(K) ≠ 0 (otherwise nothing to prove, as w̄ > 0) and choose coordinates with s(K) = |s(K)|e_1. By (2)

  |s(K)| = d∫h(u)u_1 dσ = d∫_{u_1>0}(h(u)−h(−u))u_1 dσ ≤ ((d−1)/(d+1)) d∫_{u_1>0}w(u)u_1 dσ = ((d−1)/(2(d+1)))·d∫w(u)|u_1|dσ. (3)

**Step 3 (Claim: d∫w(u)|u_1|dσ < w̄(K)/γ_d).** By (1) this is the inequality

  E[w(G)|G_1|]·E|G_1| < E w(G) (4)

(multiply by E|G|γ_d = E|G_1|). w is an even convex function on ℝ^d, homogeneous of degree 1 and positive outside 0. Put φ(t) = E w(t,G′), b = w(e_1) > 0. Then:
(i) φ is convex, and even, since w(−t,G′) = w(t,−G′) and −G′ has the law of G′; (ii) φ(t) ≥ w(t,0) = b|t| by Jensen, and (iii) φ(t) ≤ b|t|+φ(0).
Let ψ(t) = φ(t)−b|t| on [0,∞). ψ is convex, 0 ≤ ψ ≤ φ(0); a bounded convex function on [0,∞) is non-increasing. As ψ(|G_1|) is a non-increasing and |G_1| an increasing
function of |G_1|, Chebyshev's inequality gives E[ψ(|G_1|)|G_1|] ≤ Eψ(|G_1|)·E|G_1|. With κ = E|G_1| = (2/π)^{1/2} and E G_1² = 1,

  κE[w(G)|G_1|] = κ(b+E[ψ|G_1|]) ≤ κb+κ²Eψ,  E w(G) = κb+Eψ.

κ² = 2/π < 1, and Eψ(|G_1|) > 0, because ψ is continuous and ψ(0) = φ(0) = E w(0,G′) > 0 (d ≥ 2). This is (4). ∎
(3) and (4) give |s(K)−c(K)| < ((d−1)/(2(d+1)))·w̄(K)/γ_d = C_d w̄(K).

**Step 4 (sharpness).** K_ε = {(x′,z) ∈ ℝ^{d−1}×ℝ: 0 ≤ z ≤ 1, |x′| ≤ εz}. The centroid has height ∫z^d/∫z^{d−1} = d/(d+1) for every ε > 0. As ε → 0, K_ε → [0,e_d] in the Hausdorff
metric, h_{K_ε} converges uniformly on S^{d−1}, so s(K_ε) → s([0,e_d]) = e_d/2 and w̄(K_ε) → γ_d. Hence |s−c|/w̄ → (d/(d+1)−1/2)/γ_d = C_d. So C_d cannot be replaced by a
smaller constant (and it is not attained). ∎

*Correction to the statement:* none. (Radon's inequality is proved here, not quoted.)

*Numerical test* (`code_blind_A/check_A1.py`, evidence only): 3000 random polytopes in each of d = 2, 3: largest ratio |s−c|/(C_d w̄) = 0.992 (d=2), 0.917 (d=3); thin cones
(half-opening 0.3, 0.1, 0.03, 0.01): 0.330, 0.733, 0.915, 0.971 (d=2) and 0.273, 0.686, 0.897, 0.965 (d=3), tending to 1.

---

## B1. Boundary uniqueness in domains of revolution — PROVED (level 1)

**Conventions.** For P = (ρ,z) ∈ (0,∞)×ℝ and ω ∈ S^{d−2} put [P,ω] = (ρω,z). Then |[Q,ω]−[P,ω]| = |Q−P|, and min_{ω′}|[Q,ω]−[P,ω′]| = |Q−P|; so for Q near Γ,
dist([Q,ω],∂Ω) = dist(Q,∂G) =: δ(Q). Surface measure on U is c_dρ^{d−2}ds(P)dω, dω normalized on S^{d−2}. Ω is connected, because G is connected and d−2 ≥ 1. E may be
replaced by the Borel set of all x ∈ U where the nontangential limit of ∇h exists and is 0; so E is Borel and σ(E) > 0. M = sup|h|.

**Step 0 (localization; continuity up to U).** Choose P_0 = (ρ_0,z_0) ∈ Γ such that E has positive measure over Γ∩B(P_0,r) for every r > 0 (such a point exists by
Lindelöf). Choose r_0 with 5r_0 ≤ ρ_0/2, ∂G∩B(P_0,5r_0) ⊂ Γ, and such that in orthonormal coordinates (s,t) of the plane with origin P_0, G∩B(P_0,5r_0) = {t > φ(s)}∩B(P_0,5r_0) with φ
Lipschitz (constant L). *h is continuous on Ω∪U with h = 0 on U.* This is assumed in the second version of the hypothesis. In the first version: near x_0 = [P_1,ω_0], P_1 ∈ Γ,
Ω is a Lipschitz graph domain in ℝ^d in the direction e = (aω_0,b), (a,b) = the t-direction (moving in a direction close to e, the point (|x′|,z) moves in a direction close to (a,b), so the uniform cone
condition of G passes to Ω and to its complement). Let 𝒞 be a small closed graph cylinder at x_0. For small ε > 0, h_ε(x) = h(x+εe) is continuous on 𝒞̄ and
harmonic, h_ε(x) = ∫_{∂𝒞}h_ε dω^x. As ε → 0, h_ε → h on ∂𝒞∩Ω and h_ε → 0 at the points of ∂𝒞∩U where the nontangential limit is 0. If this is every point, or σ-almost every point (then
ω^x-almost every point by Dahlberg, Arch. Rational Mech. Anal. 65 (1977), Theorem 1: σ and harmonic measure of a Lipschitz domain are mutually absolutely continuous), dominated convergence gives
|h(x)| ≤ M ω^x(∂𝒞∖U), which tends to 0 at x_0, since x_0 is a regular boundary point (exterior cone).

**Step 1 (exponential decay in the degree, up to the boundary).** Let Y_{kj}, 1 ≤ j ≤ N_k, be a real orthonormal basis in L²(S^{d−2},dω) of the spherical harmonics of degree k; ΣY_{kj}² = N_k, so
|Y_{kj}| ≤ N_k^{1/2}, and N_k grows polynomially. Put h_{kj}(P) = ∫h([P,ω])Y_{kj}(ω)dω. As Δ = ∂_ρ²+∂_z²+((d−2)/ρ)∂_ρ+ρ^{−2}Δ_{S^{d−2}},

  L_kh_{kj} = 0 in G, L_k = ∂_ρ²+∂_z²+((d−2)/ρ)∂_ρ−μ_kρ^{−2}, μ_k = k(k+d−3) ≥ k²; (1)

H_{kj}([P,ω]) = h_{kj}(P)Y_{kj}(ω) is harmonic in Ω; |h_{kj}| ≤ M; h_{kj} is continuous up to Γ and vanishes there. *Claim:* with some c_1 > 0,

  |h_{kj}| ≤ M e^{−c_1k} on G∩B(P_0,2r_0) for all k, j. (2)

Let b(P) = exp(ck(|P−P_0|²−16r_0²)), k ≥ 1. In B(P_0,4r_0) one has ρ_0/2 ≤ ρ ≤ 3ρ_0/2, |ρ−ρ_0|/ρ ≤ 1, hence

  L_kb = b[4ck+4c²k²|P−P_0|²+2ck(d−2)(ρ−ρ_0)/ρ−μ_k/ρ²] ≤ bk²[2dc+64c²r_0²−4/(9ρ_0²)] ≤ 0

if c = c(d,ρ_0,r_0) > 0 is small. On the boundary of D_4 = G∩B(P_0,4r_0): h_{kj} = 0 on Γ, and |h_{kj}| ≤ M = Mb on the circle. The zero-order coefficient of L_k is ≤ 0, so the maximum
principle for ±h_{kj}−Mb gives |h_{kj}| ≤ Mb in D_4. In B(P_0,2r_0), b ≤ exp(−12ckr_0²): this is (2) with c_1 = 12cr_0² (k = 0 is trivial).

**Step 2 (a comparison function with finite "slope" almost everywhere).** Let D_2 = G∩B(P_0,2r_0), Ω_2 = {[P,ω]: P ∈ D_2}, U_2 = the part of U over B(P_0,2r_0), F_2 = ∂Ω_2∖U_2 (closed), and let
Θ(x) = ω^x_{Ω_2}(F_2) (harmonic measure). Then 0 ≤ Θ ≤ 1, Θ is harmonic, invariant under rotations, Θ([P,ω]) = θ(P), and Θ → 0 at every point of U_2 (regular points). H_{kj} is
continuous on Ω̄_2, vanishes on U_2 and is ≤ N_k^{1/2}Me^{−c_1k} in modulus on F_2 by (2); writing it as the integral of its boundary values against harmonic measure,

  |H_{kj}| ≤ N_k^{1/2}M e^{−c_1k}Θ in Ω_2. (3)

*Claim.* For σ-almost every x ∈ U_2 and every κ < ∞: limsup Θ(y)/δ(y) < ∞ as y → x, y ∈ Ω_2, |y−x| < κδ(y). *Proof.* Let V = {[P,ω]: P ∈ B(P_0,2r_0)} (open) and extend Θ by 0 to V∖Ω_2. The
extension Θ̃ is continuous, ≥ 0 and subharmonic in V, so μ = ΔΘ̃ is a positive Radon measure on V, carried by U_2. Let x ∈ U_2, |y−x| < κδ(y), r = δ(y) so small that
B̄ ⊂ V for B = B(x,2(κ+1)r). In B the Riesz decomposition reads Θ̃ = g−∫_BG_B(·,ξ)dμ(ξ) with g the harmonic function with boundary values Θ̃|_{∂B} ≥ 0, so g ≥ 0, and
0 ≤ G_B(η,ξ) ≤ c_d|η−ξ|^{2−d}. By the Lipschitz property there is x* ∈ B(x,r) with dist(x*,Ω̄) ≥ c_2r. There Θ̃(x*) = 0, so g(x*) = ∫_BG_B(x*,ξ)dμ(ξ) ≤ c_d(c_2r)^{2−d}μ(B). By Harnack's
inequality in B, Θ(y) ≤ g(y) ≤ Cg(x*) ≤ C′r^{2−d}μ(B), and since σ(U∩B) ≤ Cr^{d−1},

  Θ(y)/δ(y) ≤ C″ μ(B)/σ(U∩B), B = B(x,2(κ+1)δ(y)).

By the differentiation theorem for Radon measures in ℝ^d (Mattila, Geometry of Sets and Measures, Thm 2.12) limsup_{R→0}μ(B(x,R))/σ(U∩B(x,R)) < ∞ for σ-a.e. x. ∎
By rotation invariance the exceptional set has the form {[P,ω]: P ∈ Z}, Z ⊂ Γ of length 0.

**Step 3 (gradients).** Let Q ∈ D_1 = G∩B(P_0,r_0). Then δ(Q) < r_0 and B([Q,ω],δ(Q)) ⊂ Ω_2. The gradient estimate for harmonic functions in B([Q,ω],δ/2), (3) and Harnack give |∇H_{kj}([Q,ω])| ≤
C N_k^{1/2}Me^{−c_1k}θ(Q)/δ(Q). Put a_{kj} = ∂_ρh_{kj}−i∂_zh_{kj}. There is ω with |Y_{kj}(ω)| ≥ 1, and |a_{kj}(Q)||Y_{kj}(ω)| ≤ |∇H_{kj}([Q,ω])|. Hence

  |a_{kj}(Q)| ≤ C N_k^{1/2}M e^{−c_1k}θ(Q)/δ(Q), Q ∈ D_1. (4)

The a_{kj}(Q) are the coefficients of the smooth function a(Q,ω) := (∂_ρh−i∂_zh)([Q,ω]) of ω, so a(Q,ω) = Σ_{k,j}a_{kj}(Q)Y_{kj}(ω), uniformly convergent by (4).

**Step 4 (analyticity on the orbits).** Let P ∈ Γ∩B(P_0,r_0)∖Z be such that E_P = {ω: [P,ω] ∈ E} has positive measure. *Claim:* a_{kj}(Q) → 0 as Q → P nontangentially, for every k, j.
*Proof.* Let Q_n → P, |Q_n−P| < κδ(Q_n). By Step 2 and (4), |a_{kj}(Q_n)| ≤ C(P)N_k^{1/2}e^{−c_1k} for all k, j and large n. Let m = d−1 ≥ 2; Y_{kj} is the restriction to S^{m−1} of a
homogeneous harmonic polynomial p_{kj} on ℝ^m, |p_{kj}(x)| ≤ N_k^{1/2}|x|^k. For ξ ∈ ℝ^m, ½ < |ξ| < 1+R, and |η| < R/(2em²), the bounds |∂^αp(ξ)| ≤ (m|α|/R)^{|α|}sup_{B(ξ,R)}|p|
(Gilbarg–Trudinger, Thm 2.10) and Σ_{|α|=l}1/α! = m^l/l! give

  |p_{kj}(ξ+iη)| ≤ Σ_l |η|^l(m^l/l!)(ml/R)^l N_k^{1/2}(1+2R)^k ≤ Σ_l(em²|η|/R)^l N_k^{1/2}(1+2R)^k ≤ 2N_k^{1/2}(1+2R)^k.

Take 1+2R = e^{c_1/2}. Then the holomorphic functions A_n(ζ) = Σa_{kj}(Q_n)p_{kj}(ζ) are bounded by 2C(P)Σ_kN_k²e^{−c_1k/2} on the open set 𝒩 = {ξ+iη} just described, uniformly in n. By Montel's
theorem a subsequence converges locally uniformly in 𝒩 to a holomorphic A. On S^{m−1}, A_n(ω) = a(Q_n,ω). For ω ∈ E_P, [Q_n,ω] → [P,ω] nontangentially, so A(ω) = 0. A is real analytic on the
connected real-analytic manifold S^{m−1} and vanishes on a set of positive measure, so A = 0 on S^{m−1}. Thus a(Q_n,·) → 0 uniformly on S^{m−1} along the subsequence, and a_{kj}(Q_n) =
∫a(Q_n,ω)Y_{kj}(ω)dω → 0. Every subsequence of (Q_n) has such a further subsequence; the claim follows. ∎
Let Γ_E be the set of these P. By Fubini and the choice of P_0, Γ_E∩B(P_0,r) has positive length for every r > 0.

**Step 5 (one component: a planar generalized analytic function).** Fix k, j and put v = ρ^{−k}h_{kj} in D_1. A direct computation with (1) (k(k−1)+(d−2)k−μ_k = 0) gives

  v_{ρρ}+v_{zz}+((2k+d−2)/ρ)v_ρ = 0. (5)

Let ζ = ρ+iz, ∂̄ = ½(∂_ρ+i∂_z), w = v_ρ−iv_z. Then ∂̄w = ½(v_{ρρ}+v_{zz}) = −((2k+d−2)/(4ρ))(w+w̄). Let A = −((2k+d−2)/(4ρ))(1+w̄/w) where w ≠ 0 and A = 0 where w = 0: a bounded
measurable function on D_1 with ∂̄w = Aw. Its Cauchy transform S(ζ) = (1/π)∫_{D_1}A(ξ)(ζ−ξ)^{−1}dξ_1dξ_2 is bounded and continuous, with ∂̄S = A. So F = we^{−S} satisfies ∂̄F = 0 in the
sense of distributions, F is holomorphic in D_1, and |F| ≤ C|w|. Since w = ρ^{−k}(a_{kj}−(k/ρ)h_{kj}) and h_{kj} → 0 at Γ, Step 4 shows that F has nontangential limit 0 at every P ∈ Γ_E.

*F = 0 (Lusin–Privalov, for one fixed aperture).* Use the coordinates (s,t) of Step 0 and fix L′ > L. For P = (s_P,φ(s_P)) ∈ Γ let C_P = {(s,t): t−φ(s_P) > L′|s−s_P|}; near P it is a
nontangential region of G. By Egorov's theorem there is a compact set X ⊂ Γ_E∩B(P_0,r_1), r_1 small, of positive length, such that F(Q) → 0 uniformly as Q → P, Q ∈ C_P, P ∈ X. Let
φ_X(s) = min_{P∈X}(φ(s_P)+L′|s−s_P|). This is Lipschitz, φ_X = φ on the projection X_1 of X, and φ_X > φ elsewhere (L′ > L). For suitable small a, b the set
D_X = {|s| < a, φ_X(s) < t < b} is a Jordan domain with rectifiable boundary, contained in D_1, D̄_X∩∂G = X, and every point of D_X near X lies in some C_P with P ∈ X near. So F extends
continuously to D̄_X with F = 0 on X. Let ψ: 𝔻 → D_X be a conformal map; it extends to a homeomorphism of the closures (Carathéodory), and since ∂D_X is rectifiable, ψ′ ∈ H¹ and ψ is
absolutely continuous on ∂𝔻 (F. and M. Riesz; Pommerenke, Boundary Behaviour of Conformal Maps, Thm 6.8). So ψ^{−1}(X) has positive measure. F∘ψ is holomorphic in 𝔻, continuous on 𝔻̄ and
zero on a set of positive measure of ∂𝔻, hence F∘ψ = 0 (F. and M. Riesz uniqueness theorem). So F = 0 in D_X and, by connectedness, near Γ in D_1.

**Conclusion.** So w = 0, v is constant in D_X, and v = 0 on X; hence h_{kj} = 0 in D_X. The harmonic function H_{kj} vanishes on a non-empty open subset of the connected set Ω, so H_{kj} = 0 in Ω and
h_{kj} = 0 in G, for all k and j. For every Q ∈ G the continuous function h([Q,·]) has all its spherical harmonic coefficients equal to 0, so h = 0. ∎

*Remarks.* (a) No bound on the Lipschitz constant is used. (b) The key point is that E need not be rotation invariant: by (2) and Step 2 the boundary values of ∇h are real analytic along almost
every orbit, so vanishing on a part of positive measure of the orbit implies vanishing on the orbit. (c) d ≥ 3 is used for the connectedness of the orbits; for d = 2 the domain Ω would consist of two
pieces, and the classical planar theorem applies to each. (d) The nontangential limit is needed only for one fixed aperture κ, large enough for the cones C_P (any L′ > L).
*Weakest point:* none that I see; the only quoted facts are classical (Riesz decomposition, differentiation of measures, Montel, F. and M. Riesz, and Dahlberg's theorem only if "h = 0 on U" is assumed
almost everywhere instead of everywhere). *Correction to the statement:* none.

---

## C1. Vol({f_λ>0}∩D) ≥ aλ^{−(3n−4)/8}Vol(D) — PROVED (level 1)

f = f_λ ≢ 0; c, C, C_i > 0 depend only on (M,g). Doubling (Donnelly–Fefferman): sup_{B(x,2r)}|f| ≤ e^{C_0√λ}sup_{B(x,r)}|f| for r ≤ R_0.

**Step 1 (reduction to small balls).** There is ε_0 = ε_0(M,g) ∈ (0,1) such that

  (∗) if f(y) ≥ 0 and 0 < r ≤ ε_0λ^{−1/2}, then Vol({f>0}∩B(y,r)) ≥ aλ^{−(3n−4)/8}r^n.

*(∗) implies C1.* Let D = B(x_0,R), R ≤ diam M, p ∈ ½D, f(p) > 0. There is C_1 ≥ 1 such that every ball of radius C_1λ^{−1/2} contains a zero of f (if f > 0 or f < 0 on B(x,ρ), Green's formula with
the first Dirichlet eigenfunction gives λ ≤ λ_1(B(x,ρ)) ≤ Cρ^{−2}). (i) R ≤ 2ε_0λ^{−1/2}: use (∗) with y = p, r = R/2; B(p,R/2) ⊂ D. (ii) 2ε_0λ^{−1/2} < R < 8C_1λ^{−1/2}: use
(∗) with y = p, r = ε_0λ^{−1/2} ≥ (ε_0/8C_1)R. (iii) R ≥ 8C_1λ^{−1/2}: take a maximal set of points x_i ∈ ½D with mutual distances ≥ 4C_1λ^{−1/2}; there are at least c(R√λ)^n of them. Let y_i be a zero of f in
B(x_i,C_1λ^{−1/2}). The balls B(y_i,ε_0λ^{−1/2}) are disjoint and contained in D. Add up (∗) for them. In all cases the ratio is ≥ a′λ^{−(3n−4)/8}. ∎

**Step 2 (scaling).** Let y, r be as in (∗) and F(X) = f(exp_y(rX)) on the unit ball 𝔹 ⊂ ℝ^n, with the metric g_r = r^{−2}(exp_y(r·))^*g, (g_r)_{ij}(X) = g_{ij}(rX) in normal coordinates. These metrics
are bounded in C^∞(𝔹̄) and within Cε_0² of the Euclidean metric in every C^k (C = C_k). Then Δ_{g_r}F+κF = 0, κ = λr² ≤ ε_0², F(0) ≥ 0. By Gauss' lemma g_r = ds²+s²γ_s in polar
coordinates X = sθ, θ ∈ S = S^{n−1}, γ_s a smooth family of metrics close to the round one. dV = J(s,θ)dsdθ, J = s^{n−1}j, j = (det g_r(sθ))^{1/2}, dθ the standard measure. B_s = {|X| < s}, Σ_s = ∂B_s with the
measure J(s,θ)dθ. ‖·‖, ⟨·,·⟩: L²(S,dθ). ‖u‖_{1/2}² = ⟨(1−Δ_S)^{1/2}u,u⟩. In all that follows ¼ ≤ s ≤ 1.

**Step 3 (Dirichlet-to-Neumann operator).** ε_0 small: κ is below half of the first Dirichlet eigenvalue of B_s. For φ on S let v_φ solve Δ_{g_r}v+κv = 0 in B_s, v(sθ) = φ(θ); Λ_sφ = ∂_sv_φ|_{Σ_s}. It
minimizes the form ∫_{B_s}(|∇v|²−κv²)dV for the boundary values φ, and the minimum is E_s(φ) = ∫_SφΛ_sφ J dθ. Conjugate: for u on S,

  A_s = J^{1/2}Λ_sJ^{−1/2}+½∂_s log J, Q_s(u) = ⟨A_su,u⟩ = E_s(J^{−1/2}u)+½∫(∂_s log J)u²dθ.

**Lemma 1.** (a) c‖u‖²_{1/2}−C‖u‖² ≤ Q_s(u) ≤ C‖u‖²_{1/2}. (b) s ↦ Q_s(u) is C¹ and |(∂_sQ_s)(u)| ≤ C‖u‖²_{1/2}.
*Proof.* Substitute v(X) = V(X/s), V = W/m_s, m_s(X) = s^{(n−1)/2}(det g_r(sX))^{1/4}, which is smooth in (s,X) and equal to J^{1/2} for |X| = 1. So E_s(J^{−1/2}u) = min{𝒬_s(W): W ∈ H¹(𝔹), W|_S = u}, where
𝒬_s(W) = ∫_𝔹(a_s∇V·∇V−κb_sV²)dX has coefficients smooth in (s,X) and a_s uniformly elliptic. From ∫_𝔹V² ≤ C∫_SV²+C∫_𝔹|∇V|² and κ ≤ ε_0² small,
𝒬_s(W) ≥ c∫_𝔹|∇V|²−C‖u‖² ≥ c′‖W‖²_{H¹(𝔹)}−C′‖u‖². With the trace theorem ‖u‖_{1/2} ≤ C‖W‖_{H¹} and a bounded extension operator this is (a), and the minimizer W_s satisfies ‖W_s‖²_{H¹} ≤
C‖u‖²_{1/2} and depends continuously on s in H¹. Since min 𝒬_{s′}−min 𝒬_s lies between (𝒬_{s′}−𝒬_s)(W_{s′}) and (𝒬_{s′}−𝒬_s)(W_s), the minimum is C¹ in s with derivative (∂_s𝒬_s)(W_s), which is ≤ C‖W_s‖²_{H¹}
in modulus. The term ½∫(∂_s log J)u² is harmless. ∎ Consequently, with a constant C_3,

  |(∂_sQ_s)(u)| ≤ C_3(Q_s(u)+C_3‖u‖²), Q_s(u)+C_3‖u‖² ≥ 0; |(∂_sQ_s)(u,v)| ≤ C‖u‖_{1/2}‖v‖_{1/2} for the bilinear form. (1)

**Step 4 (frequency function).** Let u_s(θ) = J(s,θ)^{1/2}F(sθ), H(s) = ‖u_s‖² = ∫_{Σ_s}F². H(s) > 0 (if F = 0 on Σ_s, then F = 0 in B_s, hence f ≡ 0). As ∂_sF|_{Σ_s} = Λ_s(F|_{Σ_s}), we have
u_s′ = A_su_s. Put N(s) = Q_s(u_s)/H(s) = ½(log H)′ and Var(s) = ‖(A_s−N(s))u_s‖²/‖u_s‖². Then (Q_s(u_s))′ = (∂_sQ_s)(u_s)+2‖A_su_s‖², hence

  N′ = (∂_sQ_s)(u_s)/H+2‖A_su_s‖²/H−2N² = (∂_sQ_s)(u_s)/H+2Var(s) ≥ 2Var(s)−C_3(N+C_3).

With N̂ = N+C_3 ≥ 0: (e^{C_3s}N̂)′ ≥ 2e^{C_3s}Var(s) ≥ 0. (2)
So e^{C_3s}N̂ is increasing, and for ¼ ≤ s ≤ ½, N̂(s) ≤ 2e^{C_3}∫_{1/2}^1N̂ = e^{C_3}(log(H(1)/H(½))+C_3). Now H(1) ≤ C sup_𝔹F² and sup_{B_{1/4}}F² ≤ CH(½) (Poisson kernel of B_{1/2}), so by
two doublings log(H(1)/H(½)) ≤ 4C_0√λ+C. Hence there is 𝒩 = C√λ ≥ 1 with

  N̂(s) ≤ 𝒩 on [¼,½], and by (2) 2∫_{1/4}^{1/2}Var(s)ds ≤ C𝒩. (3)

So 𝒮 = {s ∈ [¼,½]: Var(s) ≤ C𝒩} has measure ≥ 1/8 for a suitable C. *For s ∈ 𝒮 the function u_s is concentrated, with respect to A_s, in a band of width √𝒩 around N(s).*

**Step 5 (comparison of A_s with the round sphere).** Let P_0 = (−Δ_S)^{1/2} on the *round* unit sphere S (eigenvalues (k(k+n−2))^{1/2}). *Since r² ≤ ε_0²λ^{−1}, the metric is g_r = δ+O(λ^{−1}) in every C^k*, so j = 1+O(λ^{−1}) and
γ_s = γ_0+O(λ^{−1}), with all derivatives. Let ‖·‖_{H^a} be the Sobolev norms on S.
**Lemma 2.** ‖A_su−s^{−1}P_0u‖ ≤ C(‖u‖+λ^{−1}‖u‖_{H¹}) for u ∈ H¹(S).
*Proof.* Let u ∈ C^∞(S), v the solution in B_s with boundary values J^{−1/2}u, and w(σ) = J(σ,·)^{1/2}v(σ·), σ ≤ s; w′ = A_σw. With ℓ = ∂_σ log J and 𝔓_σ = J^{1/2}(−Δ_{Σ_σ})J^{−1/2} the equation
∂_σ²v+ℓ∂_σv+Δ_{Σ_σ}v+κv = 0 becomes w″ = 𝔓_σw+qw, q = ¼ℓ²+½ℓ′−κ (bounded). On the other hand, for a fixed ψ ∈ C^∞(S), ⟨w″,ψ⟩ = (d/dσ)Q_σ(w,ψ) = (∂_σQ_σ)(w,ψ)+⟨A_σw,A_σψ⟩. At σ = s, by (1),

  |⟨A_su,A_sψ⟩−⟨𝔓_su,ψ⟩| = |⟨qu,ψ⟩−(∂_sQ_s)(u,ψ)| ≤ C‖u‖_{1/2}‖ψ‖_{1/2}. (4)

With ψ = u and ‖u‖²_{1/2} ≤ η‖u‖²_{H¹}+C_η‖u‖² this gives ‖A_su‖²+‖u‖² ≍ ‖u‖²_{H¹} for smooth u. By elliptic regularity for the boundary condition A_su+Ku = h (h smooth ⇒ u smooth), C^∞(S) is a core, and the domain of
A_s is H¹(S). Moreover 𝔓_s = s^{−2}P_0²+E, where E is a second-order differential operator on S whose coefficients are O(λ^{−1}) with all derivatives; so |⟨Eu,ψ⟩| ≤ Cλ^{−1}‖u‖_{H^{3/2}}‖ψ‖_{1/2}. Choose K so large that 𝐀 = A_s+K and
𝐏 = s^{−1}P_0+K are ≥ 1 and ⟨𝐀u,u⟩ ≍ ⟨𝐏u,u⟩ ≍ ‖u‖²_{1/2} (Lemma 1 (a)). Then ℛ(u,ψ) := ⟨𝐀u,𝐀ψ⟩−⟨𝐏u,𝐏ψ⟩ satisfies

  |ℛ(u,ψ)| ≤ C(‖u‖_{1/2}+λ^{−1}‖u‖_{H^{3/2}})‖ψ‖_{1/2}, u ∈ C^∞(S), ψ ∈ H¹(S)

(the terms with one factor K are bounded forms on H^{1/2}). Let U_t = e^{−t𝐏}u, Ψ_t = e^{−t𝐀}ψ. Then

  (d/dt)⟨(𝐀−𝐏)U_t,Ψ_t⟩ = −⟨𝐏U_t,(𝐀−𝐏)Ψ_t⟩−⟨(𝐀−𝐏)U_t,𝐀Ψ_t⟩ = −ℛ(U_t,Ψ_t).

∫_0^∞‖Ψ_t‖²_{1/2}dt ≤ C∫_0^∞⟨𝐀e^{−2t𝐀}ψ,ψ⟩dt = (C/2)‖ψ‖², and, since 𝐏 is a function of P_0, ∫_0^∞‖U_t‖²_{1/2}dt ≤ C‖u‖² and ∫_0^∞‖U_t‖²_{H^{3/2}}dt ≤ C‖u‖²_{H¹}. By Cauchy–Schwarz
|⟨(𝐀−𝐏)u,ψ⟩| = |∫_0^∞ℛ(U_t,Ψ_t)dt| ≤ C(‖u‖+λ^{−1}‖u‖_{H¹})‖ψ‖. ∎
Let s ∈ 𝒮. Then ‖A_su_s‖ ≤ (|N(s)|+C𝒩^{1/2})‖u_s‖ ≤ C𝒩‖u_s‖, so ‖u_s‖_{H¹} ≤ C𝒩‖u_s‖ and λ^{−1}‖u_s‖_{H¹} ≤ Cλ^{−1/2}‖u_s‖. With Lemma 2 and (3), for φ := u_s and the number ν_0 := s·N(s) ∈ [−C,𝒩],

  ‖(P_0−ν_0)φ‖ ≤ C𝒩^{1/2}‖φ‖ in L²(S,dθ). (5)

**Step 6 (Sogge's bound for a band of width √𝒩).** Now everything is on the round sphere S = S^{n−1}, of dimension m = n−1 ≥ 2. Let p = 2(m+1)/(m−1) = 2n/(n−2), σ = (m−1)/(2(m+1)) = (n−2)/(2n), and let χ_ν be the spectral
projector of P_0 for [ν−1,ν), ν = 1, 2, …. Sogge (J. Funct. Anal. 77 (1988), Theorem 2.2, at the critical exponent 2(m+1)/(m+3), and duality; hypotheses: a second-order elliptic operator, here −Δ_S, with smooth coefficients, self-adjoint for a smooth
density on a connected compact manifold of dimension ≥ 2): ‖χ_νφ‖_{L^p} ≤ Cν^σ‖χ_νφ‖_{L²}, C = C(n). Let W = 𝒩^{1/2} ≥ 1. By Cauchy–Schwarz

  ‖φ‖_p ≤ CΣ_νν^σ‖χ_νφ‖_2 ≤ C(Σ_ν ν^{2σ}/(W²+(ν−ν_0)²))^{1/2}·(Σ_ν(W²+(ν−ν_0)²)‖χ_νφ‖_2²)^{1/2}.

On the range of χ_ν, (ν−ν_0)² ≤ 2(P_0−ν_0)²+2, so by (5) the last factor is ≤ CW‖φ‖_2. In the first factor the terms ν ≤ 2𝒩+1 give at most C𝒩^{2σ}/W, and those with ν > 2𝒩+1 (where ν−ν_0 ≥ ν/2) at
most CΣν^{2σ−2} ≤ C𝒩^{2σ−1} ≤ C𝒩^{2σ}/W, as 2σ < 1. Hence

  ‖φ‖_p ≤ C𝒩^σW^{1/2}‖φ‖_2 = C𝒩^{σ+1/4}‖φ‖_2. (6)

**Step 7 (Hölder).** 1/2 = ϑ+(1−ϑ)/p with ϑ = 2/(n+2), (1−ϑ)/ϑ = n/2. From ‖φ‖_2 ≤ ‖φ‖_1^ϑ‖φ‖_p^{1−ϑ} and (6),

  ‖φ‖_2 ≤ ‖φ‖_1(‖φ‖_p/‖φ‖_2)^{n/2} ≤ C𝒩^{(σ+1/4)n/2}‖φ‖_1 = C𝒩^{(n−2)/4+n/8}‖φ‖_1 = C𝒩^{(3n−4)/8}‖φ‖_1. (7)

**Step 8 (positivity).** F(0) = ∫_SF(sθ)K_s(θ)J(s,θ)dθ, where K_s is the Poisson kernel at the point 0 of Δ_{g_r}+κ in B_s. For ε_0 small it is as close as we like to its Euclidean value 1/|Σ_s| (C^{1,α}
estimates up to the boundary for the Green function), so c ≤ K_s ≤ C for ¼ ≤ s ≤ ½. F(s·) = J^{−1/2}φ has the sign of φ, and J^{1/2} is between two positive constants. As F(0) ≥ 0, ∫φ_+K_sJ^{1/2} ≥ ∫φ_−K_sJ^{1/2}, so ‖φ_+‖_1 ≥ c‖φ‖_1. By Cauchy–Schwarz ‖φ_+‖_1 ≤ |{φ>0}|^{1/2}‖φ‖_2, and with (7)

  |{F>0}∩Σ_s| ≥ c(‖φ‖_1/‖φ‖_2)² ≥ c𝒩^{−(3n−4)/4}, s ∈ 𝒮.

Integrate over s ∈ 𝒮, |𝒮| ≥ 1/8, and use 𝒩 = C√λ: Vol_{g_r}({F>0}∩𝔹) ≥ cλ^{−(3n−4)/8}. Scaling back (factor r^n) gives (∗). ∎

*Remarks.* (a) Why √𝒩: along concentric spheres the variance of the "degree" is the derivative of the frequency, 2Var = N′+O(N), and N ≤ C√λ. If one could find a sphere (or surface) with band width W instead of
√𝒩, the same Steps 6–8 give |{F>0}∩Σ| ≥ c𝒩^{−(n−2)/2}W^{−n/2}. (b) In (∗) any n ≥ 3 is allowed; for n = 2, Σ_s is a circle and Sogge's bound is replaced by Bernstein's inequality (exponent W^{−1}).
(c) Sogge's theorem is used only for the round sphere, so no uniformity of its constant in the metric is needed; this is possible because r² ≤ λ^{−1} and 𝒩 ≤ C√λ. *Weakest point:* none that I see. *Correction to the statement:* none; the constant
a depends only on (M,g), and D may be any ball of radius ≤ diam M (for larger radii D = M).

---

## A2. Steiner point and circumcentre in the plane — PROVED (level 1)

**Setting.** By similarity R(K) = 1, o(K) = 0. u(θ) = (cosθ,sinθ), S¹ = ℝ/2πℤ, points of the unit circle are denoted by their angles. K ⊂ 𝔻̄ has circumscribed disc 𝔻̄ if and only if 0 ∈ conv(K∩S¹). Let 𝒦 be
the class of compact convex K ⊂ 𝔻̄ with 0 ∈ conv(K∩S¹); it is compact in the Hausdorff metric. s(K) = (1/π)∫h_Ku dθ, w̄(K) = (1/π)∫h_K dθ. After a rotation s(K) = |s(K)|e_2, so we must maximize ϱ(K) =
∫h_K sinθ dθ/∫h_K dθ over 𝒦. Let C* = max_𝒦 ϱ and J(K) = ∫h_K(θ)(C*−sinθ)dθ. Then J ≥ 0 on 𝒦, J(K) = 0 exactly for the maximizers. The body K_α = conv({0,π}∪[α,π−α]) (angles) has perimeter ∫h =
2+π−2α+4sin(α/2) and ∫h sinθ dθ = ½∫y(θ)dθ = cosα+(α/2)sinα (y(θ) = ordinate of the boundary point with normal u(θ); ∫h sin = ½∫y because y = h sinθ+h′cosθ). So ϱ(K_α) = q(α) and C* ≥ C.

**Step 1 (C* ≤ ½sin2 < 0.4547).** Let L = ∫h_K = perimeter. L ≥ 4: K contains a diameter (perimeter ≥ 4) or an inscribed acute triangle, whose perimeter 2ΣsinA_i is a concave function on {ΣA_i = π, 0 ≤ A_i ≤ π/2},
hence ≥ its value 4 at the vertices (π/2,π/2,0). Let w(θ) = h(θ)+h(θ+π). As 0 ≤ h ≤ 1, h(θ)−h(θ+π) ≤ min(w,2−w) ≤ 1−η, η = (w−1)^+ ∈ [0,1], ∫_0^πη ≥ L−π. So ∫h sinθ = ∫_0^π(h(θ)−h(θ+π))sinθ dθ ≤
2−∫_0^πη sinθ dθ ≤ 2cos((L−π)/2) (the last integral is smallest if η = 1 near 0 and π). Hence C* ≤ max_{L≥4}2cos((L−π)/2)/L = ½cos(2−π/2) = ½sin2. Put θ_* = arcsin C* < 0.473.

**Step 2 (extreme minimizers are hulls of subsets of the circle).** Let J(K) = 0, K ∈ 𝒦. Choose T_0 ⊂ K∩S¹, |T_0| ≤ 3, 0 ∈ conv T_0. The class 𝒦_{T_0} = {L convex: T_0 ⊂ L ⊂ 𝔻̄} ⊂ 𝒦 is convex (for the addition of support
functions) and compact, J is linear and continuous on it, so ℳ = {L ∈ 𝒦_{T_0}: J(L) = 0} is a compact convex face, the closed convex hull of its extreme points, and these are extreme points of 𝒦_{T_0}. *Claim: an
extreme point L of ℳ is conv(T), T = L∩S¹.* Let h = h_L, ρ = h″+h ≥ 0 (measure), and let I = (φ_1,φ_2) be a component of {h < 1}; φ_1, φ_2 ∈ T, |I| ≤ π as 0 ∈ conv T_0.
(i) supp ρ∩I has at most two points. Otherwise take disjoint small intervals N_1,N_2,N_3 ⊂ I with ρ(N_i) > 0 and (c_i) ≠ 0 with Σc_i∫_{N_i}u dρ = 0 (three vectors in ℝ²). For κ = Σc_iρ|_{N_i} the equation
η″+η = κ has a solution η ≢ 0 with compact support in I (η(θ) = ∫_{t<θ}sin(θ−t)dκ(t)). For small ε, h±εη are support functions of bodies in 𝒦_{T_0} (h±εη ≤ 1, = h off I, (h±εη)″+(h±εη) ≥ 0), so L is not extreme.
(ii) ρ(I) > 0 (otherwise h = cos(θ−φ_1) on I, which is < 1 at φ_2). If ρ has one atom in I, then h = cos(θ−φ_1) before and cos(θ−φ_2) after it, i.e. ∂L contains the edge between two points of T. If there are two atoms
t_1 < t_2, L has a vertex v with normal cone [t_1,t_2], t_2−t_1 < π, and |v| < 1 (for |v| = 1 the angle of v would be in [t_1,t_2] ⊂ I, but h < 1 on I). Moving v slightly gives bodies in 𝒦_{T_0}, and the derivative of J in v is ∫_{t_1}^{t_2}u(θ)(C*−sinθ)dθ, which must vanish. This is impossible: let k = C*−sinθ. If k has no sign change in (t_1,t_2), test
with cos(θ−m), m = (t_1+t_2)/2; if it has exactly one, at t_0, test with sin(θ−t_0). If it has two, then [θ_*,π−θ_*] ⊂ (t_1,t_2) (the set k > 0 has length > π); with l = (t_2−t_1)/2 ≤ π/2 we get
|m−π/2| ≤ θ_*, l ≥ π/2−θ_*, and ∫k cos(θ−m)dθ = 2C* sin l−sin m(l+½sin2l) ≤ 2C*−(1−C*²)^{1/2}(π/2−arcsin C*) ≤ 0.9094−0.978 < 0. ∎

**Step 3 (structure of T).** Let conv T, T ⊂ S¹ closed, 0 ∈ conv T, be a minimizer of J. h_{conv T}(θ) = cos(dist(θ,T)). All gaps of T are ≤ π.
(F1) *If φ′ < φ″ are in T, φ″−φ′ < π and sin < C* on (φ′,φ″), then T∩(φ′,φ″) = ∅.* Otherwise remove T∩(φ′,φ″): h does not change outside (φ′,φ″) and decreases strictly somewhere inside, so J decreases;
0 stays in the hull, since an open half circle containing φ′, φ″ contains the short arc between them. So the points φ ∈ T with sinφ < C* are isolated points of T.
(F2) *T∩[θ_*,π−θ_*] is empty, a point or a closed interval.* If φ′ < φ″ belong to it, adding (φ′,φ″) to T increases h only where C*−sinθ < 0.
(F3) Let φ ∈ T be isolated, with neighbours φ−2p, φ+2q in T (0 < p,q ≤ π/2). Replace φ by ψ near φ and let F(ψ) be the new value of J. Then F′(ψ) = ∫_a^b sin(θ−ψ)(C*−sinθ)dθ, where a, b are the midpoints of the gaps
(a′ = b′ = ½), and by an elementary computation

  F″(φ) = ½(p+q)sinφ−½C*(sin p+sin q). (1)

If 0 remains in the hull for ψ near φ, then F′(φ) = 0 and F″(φ) ≥ 0; in particular sinφ > 0.

(F4) *T contains an antipodal pair {ψ,ψ+π} and T ⊂ [ψ,ψ+π].* If 0 is an interior point of conv T, some φ ∈ T has sinφ < 0; it is isolated by (F1), 0 stays in the hull when φ moves slightly, and
(1) gives F″(φ) < 0, a contradiction. So 0 ∈ ∂conv T; let ℓ be a supporting line at 0. Then 0 ∈ conv(T∩ℓ), so T contains both points of ℓ∩S¹, and T lies in one of the closed half circles bounded by them.
(F5) *Every τ ∈ T_1 := T∖{ψ,ψ+π} satisfies sinτ ≥ C*.* Suppose sinτ < C*. Then τ is isolated and 0 stays in the hull whatever happens to τ, so F′(τ) = 0 ≤ F″(τ); hence sinτ > 0. By the reflection θ → π−θ (which preserves J) let
0 < τ < θ_*. Put E = (p+q)−½(sin2p+sin2q) > 0, Δ = cos p−cos q. F′(τ) = ∫_{−p}^q sin t(C*−sin(τ+t))dt = 0 reads

  ½E cosτ = Δ[C*−½ sinτ(cos p+cos q)]. (2)

The bracket is ≥ C*−sinτ > 0, so Δ > 0. F″(τ) ≥ 0 gives sinτ ≥ C*(sin p+sin q)/(p+q), so the bracket is ≤ C*[1−(sin p+sin q)(cos p+cos q)/(2(p+q))]. Now (sin p+sin q)(cos p+cos q) =
½(sin2p+sin2q)+sin(p+q) and E = (p+q)−sin(p+q)cos(p−q) ≥ (p+q)−sin(p+q); so 2(p+q)−(sin p+sin q)(cos p+cos q) = E+(p+q)−sin(p+q) ≤ 2E and the bracket is ≤ C*E/(p+q). With
Δ = 2sin((p+q)/2)sin((q−p)/2) ≤ (p+q)(q−p)/2, (2) yields cosτ ≤ C*(q−p) ≤ C*π/2 < 0.715, whereas cosτ > (1−C*²)^{1/2} > 0.89. Contradiction.
By (F2), (F4), (F5): T = {ψ,ψ+π}∪[α_1,α_2] with ψ ≤ α_1 ≤ α_2 ≤ ψ+π (T = {ψ,ψ+π} is impossible: then ∫h sinθ = 0 and J = 4C* > 0).

**Step 4 (the remaining family).** Write α_1 = ψ+2p_1, α_2 = ψ+π−2p_2, p_1, p_2 ≥ 0, p_1+p_2 ≤ π/2. The perimeter is l(p_1)+l(p_2), l(p) = 1+π/2−2p+2sin p. The vertices ψ, α_1, α_2, ψ+π have exterior angles
π/2+p_1, p_1, p_2, π/2+p_2, so ½∫y dθ gives

  2∫h sinθ dθ = (A_1+A_2)cosψ+(B_1−B_2)sinψ, A(p) = cos2p+p sin2p, B(p) = p(1+cos2p)−sin2p, A_i = A(p_i), B_i = B(p_i). (3)

For ψ = 0, p_1 = p_2 = α/2 this is ϱ = q(α) = A(α/2)/(2l(α/2)). *Claim: with C = max q,*

  X cosψ+Y sinψ ≤ 2C(l(p_1)+l(p_2)), X = A_1+A_2, Y = B_1−B_2, with equality only for p_1 = p_2 = α_0/2, ψ = 0. (4)

*The function D(p) = 2Cl(p)−A(p) on [0,π/2].* D′(p) = 4(1−cos p)(κ(p)−C), κ = n/d, n = sin2p−2p cos2p, d = 4(1−cos p). n(0) = d(0) = 0 and n′/d′ = 2p cos p increases on [0,0.86], so κ increases there from 0 (monotone form
of l'Hôpital's rule); on [0.86,π/2], n is increasing (n′ = 4p sin2p) and κ ≥ n(0.86)/4 > 0.31 > C (C ≤ 1/(2l(π/4)) < 0.21, as A ≤ 1 and l decreases). So there is exactly one p_0 with κ(p_0) = C, D decreases on [0,p_0] and increases on [p_0,π/2]. As C = max_{p ≤ π/4}A/(2l),
D ≥ 0 on [0,π/4] with a zero there; hence p_0 is the only zero of D, D ≥ 0 on [0,π/2], α_0 = 2p_0 is the unique maximum point of q. Numerically α_0 = 0.2937715, C = 0.1945121; below only 0.1945 ≤ C ≤ 0.1946 is used.

*The function B.* B(p) = −2cos p(sin p−p cos p) ≤ 0, B′(p) = −2sin p(2p cos p−sin p), which is < 0 for 0 < p ≤ 1.1 (tan p < 2p). From p cos p ≥ sin p cos p: |B| ≤ 2sin p cos p(1−cos p) ≤ ½.
A is decreasing (A′ = −n), so X ≥ A(p_1)+A(π/2−p_1) = (π/2)sin2p_1 ≥ 0 (as p_2 ≤ π/2−p_1).

*Proof of (4).* The right side of (4) is X+D(p_1)+D(p_2), and the maximum over ψ of the left side is (X²+Y²)^{1/2}. So we need (X²+Y²)^{1/2}−X < D(p_1)+D(p_2) unless p_1 = p_2 = p_0.
Case 1: some p_i ≥ 1.1. Then (X²+Y²)^{1/2}−X ≤ |Y| ≤ ½ < 0.53 < D(1.1) ≤ D(p_i).
Case 2: p_1, p_2 ≤ 1.1. Then X ≥ (π/2)sin2.2 > 1.26: if p_1 ≥ π/2−1.1 use X ≥ (π/2)sin2p_1 with 2p_1 ∈ [π−2.2,2.2]; if p_1 < π/2−1.1, X ≥ A(π/2−1.1)+A(1.1) = (π/2)sin2.2. Let b(p) = B(p)−B(p_0).
We show b² ≤ D on [0,1.1]; then (X²+Y²)^{1/2}−X ≤ Y²/(2X) ≤ (b(p_1)²+b(p_2)²)/X ≤ (D(p_1)+D(p_2))/1.26, which is < D(p_1)+D(p_2) unless both D's vanish.
(a) p ∈ [0,½], p ≠ p_0. By Cauchy's mean value theorem, twice, b(p)²/D(p) = 2b(ξ)B′(ξ)/D′(ξ) and b(ξ) = (κ(ξ)−C)B′(ζ)/κ′(ζ) with ξ, ζ ∈ (0,½). So

  b(p)²/D(p) = 2·[B′(ζ)/κ′(ζ)]·[B′(ξ)/(4(1−cosξ))].

|B′(ξ)| ≤ 2ξ sinξ cosξ (as sinξ ≥ ξcosξ) and ξ sinξ/(1−cosξ) = ξcot(ξ/2) ≤ 2, so the last bracket is ≤ 1 in modulus. Next, κ(x) = ∫_0^x r(t)sin t dt/(1−cos x) with r(t) = 2t cos t; hence
κ′(x) = cot(x/2)(r(x)−κ(x)), r(x)−κ(x) = ∫_0^x r′(t)(1−cos t)dt/(1−cos x) ≥ r′(x)(x−sin x)/(1−cos x), because r′(t) = 2cos t−2t sin t decreases. So κ′(x) ≥ g(x)(2cos x−2x sin x), g(x) = (x−sin x)sin x/(1−cos x)².
From the Taylor bounds x−sin x ≥ (x³/6)(1−x²/20), sin x ≥ x(1−x²/6), 1−cos x ≤ (x²/2)(1−x²/12+x⁴/360) one gets g ≥ 0.65 on (0,½]. So κ′ ≥ 1.3(cos½−½sin½) > 0.82 on (0,½], while |B′| = 2p sin2p−2sin²p is
increasing on (0,π/4) (derivative 4p cos2p) and |B′(½)| < 0.382. So |B′(ζ)/κ′(ζ)| < ½ and b² < D.
(b) p ∈ [½,1.1]. Here B decreases and D increases, B ≤ B(p_0) ≤ 0, so b² ≤ B², and it suffices to compare on three intervals: B(0.65)² < 0.0196 < 0.0229 < D(0.5); B(0.85)² < 0.0632 < 0.0713 < D(0.65);
B(1.1)² < 0.1267 < 0.209 < D(0.85). So b² < D on [½,1.1]. ∎ (4)

**Step 5 (conclusion).** By Steps 2–4 and (4) every extreme point L of ℳ satisfies C* = ϱ(L) ≤ C, so C* = C, and equality in (4) shows L = K_{α_0}. So ℳ has the single extreme point K_{α_0}, ℳ = {K_{α_0}} and
K = K_{α_0}. This proves |s(K)−o(K)| ≤ C w̄(K) for all planar convex bodies, with equality exactly for the bodies similar to conv({(±1,0)}∪{(cosθ,sinθ): α_0 ≤ θ ≤ π−α_0}). ∎

*Tests* (`check_A2.py`, `check_A2b.py`, evidence only): formula (1) by finite differences, error 10⁻⁷; linear program for min J with contacts (0,π), grid N = 720, 1440, 2880, 5760: −6.13/N, −6.14/N, −6.14/N, −6.15/N (tends to 0; the
contact arc starts at 0.2934 for N = 5760); 60 random triples of contact points: min J ≥ 0.24; other antipodal pairs: min J > 0; max of b²/D on [0,1.1] is 0.297; max|B| = 0.3623, D(1.1) = 0.5368.
*Weakest point:* none that I see; the numbers in (a), (b) are values of elementary functions with comfortable margins. *Correction to the statement:* none.

---

## A3. |s(K)−c(K)| < (1/6)diam K, |s(K)−c(K)| < R(K)/3 — PROVED (level 1; the last step is an interval-arithmetic certificate in four variables)

**Sharpness and the second claim.** diam K ≤ 2R(K), so the first inequality gives the second. For the triangle with vertices (0,±ε), (1,0): c = (1/3,0), and s = Σ(exterior angle/2π)·vertex = (½−α/2π,0) with the apex
angle α → 0. So |s−c| → 1/6, diam → 1, R → ½, and both constants are best possible.

**Step 1 (formula).** Let s ≠ c, e_1 = (s−c)/|s−c|, and scale so that K has width 1 in the direction e_1: K = {0 ≤ x ≤ 1, g_−(x) ≤ y ≤ g_+(x)}, g_+ concave, g_− convex. Let D = diam K ≥ 1,
ℓ = g_+−g_− (concave, continuous), T = 2∫_0^1ℓ dx = 2|K|. The normals at boundary points with abscissa ≤ x fill an arc of length π−(arctan g_+′(x)−arctan g_−′(x)) (a.e. x). Since s = (1/2π)∫_0^{2π}x_K(θ)dθ, x_K(θ) the
boundary point with normal u(θ), s_1 = ½+(1/2π)∫_0^1(arctan g_+′−arctan g_−′)dx. Also c_1−1/3 = (2/(3T))∫(3x−1)ℓ dx. So

  2π(1/6−(s_1−c_1)) = (4π/(3T))∫_0^1(3x−1)ℓ dx−∫_0^1(arctan g_+′−arctan g_−′)dx, (1)

and we must show that (1) plus (π/3)(D−1) is > 0.

**Step 2 (D ≥ 3/2).** Write ℓ = ∫_{[0,1]}T_m dν(m), ν ≥ 0, T_m(x) = min(x/m,(1−x)/(1−m)) (ν = ℓ(0)δ_0+ℓ(1)δ_1+m(1−m)(−ℓ″)). As ∫T_m = ½, ∫xT_m = (1+m)/6, ν has mass T and the first term of (1) is (2π/(3T))∫m dν =
(4π/(3T))∫_0^1xP̃ dx with P̃(x) = ∫_{m>x}dν(m)/m ≥ ℓ′(x). For a ≥ b, arctan a−arctan b ≤ 2arctan((a−b)/2), and it is ≤ 0 for a ≤ b; so the second integral in (1) is ≤ ∫_0^12arctan(P̃/2)dx. Pointwise,
2arctan(P/2)−(x/X)P ≤ 2arccos√(x/X)−2√((x/X)(1−x/X)) for x < X := 3T/(4π), and ≤ 0 for x ≥ X; the integral of the bound is ≤ πX/4 = 3T/16. Hence s_1−c_1 ≤ 1/6+3T/(32π). Next, |K| ≤ |(K−K)/2| (Brunn–Minkowski), and (K−K)/2 lies in
{|x| ≤ ½}∩{|z| ≤ D/2}; so T ≤ V(D) := √(D²−1)+D²arcsin(1/D). V′ = 2D arcsin(1/D) ≤ π and (9/(16π))V(3/2) = 0.4942 < ½, so (9/(16π))V(D) < D−1 for D ≥ 3/2, i.e. s_1−c_1 < D/6. *From now on D < 3/2.*

**Step 3 (longest chord and tilt).** Let M = max ℓ = ℓ(x_0). As 0 is a supergradient of g_++(−g_−) at x_0, there is σ with g_+(x) ≤ g_+(x_0)+σ(x−x_0) and g_−(x) ≥ g_−(x_0)+σ(x−x_0) on [0,1]; by reflection σ ≥ 0.
For x < x_0 the integrand of the last integral in (1) is ≤ 2arctan(ℓ′/2). For x > x_0 we have g_+′ ≤ σ ≤ g_−′, and w = −ℓ′ = g_−′−g_+′ ≥ 0; ∫_α^{α+w}dt/(1+t²) depends only on |α+w/2| and decreases in it, so among all intervals of
length w containing σ it is smallest for [σ,σ+w]. With c_σ(w) = arctan(σ+w)−arctanσ (concave, increasing, c_σ(0) = 0):

  2π(1/6−(s_1−c_1)) ≥ (4π/(3T))∫_0^1(3x−1)ℓ dx−∫_0^{x_0}2arctan(ℓ′/2)dx+∫_{x_0}^1c_σ(−ℓ′)dx. (2)

*Diameter.* Let a_± = (x_0,g_±(x_0)), p = (0,y_0) ∈ K, q = (1,y_1) ∈ K. Then y_1 ≥ g_−(x_0)+σ(1−x_0), y_0 ≤ g_+(x_0)−σx_0, so |q−a_−| ≥ (1−x_0)√(1+σ²), |p−a_+| ≥ x_0√(1+σ²), y_1−y_0 ≥ σ−M, and

  D ≥ D_0 := max{1, M, (1−x_0)√(1+σ²), x_0√(1+σ²), √(1+((σ−M)_+)²)}. (3)

**Step 4 (reduction of the right part to one kink).** On (x_0,1) w = −ℓ′ is nondecreasing, ≥ 0, and ∫w = M−ℓ(1). So there is a probability measure π on [x_0,1] with ℓ = M∫Δ_m dπ(m) on [x_0,1], Δ_m(x) = 1 for x ≤ m and
(1−x)/(1−m) for x ≥ m (Δ_1 = 1; π({1}) = ℓ(1)/M), and w = M∫(1−m)^{−1}1_{(m,1)}dπ(m). Let m̂ = ∫m dπ ∈ [x_0,1]. By Jensen (c_σ concave) and c_σ(M/(1−m)) ≥ c_σ(M),

  ∫_{x_0}^1c_σ(w)dx ≥ ∫(1−m)c_σ(M/(1−m))dπ(m) ≥ (1−m̂)c_σ(M).

From ∫_0^1(3x−1)ℓ = ℓ(1)/2+∫_0^1b(x)ℓ′dx, b(x) = x−(3/2)x², and ∫_0^xb = (x²−x³)/2 one gets, with P = ℓ′ on (0,x_0) (nonincreasing, ≥ 0, ∫P ≤ M),

  ∫_0^1(3x−1)ℓ dx = (M/2)∫m²dπ+∫_0^{x_0}bP dx ≥ Mm̂²/2+∫_0^{x_0}bP dx, and T ≤ 2M(x_0+∫((m−x_0)+(1−m)/2)dπ) = (1+m̂)M.

∫_0^{x_0}bP ≥ 0, because P is nonincreasing and ∫_0^xb ≥ 0. So the lower bound for (2) decreases in T and we may put T = (1+m̂)M:

  2π(1/6−(s_1−c_1))+(π/3)(D−1) ≥ Λ := (2π/3)m̂²/(1+m̂)+(1−m̂)c_σ(M)−I((1+m̂)M,x_0,M)+(π/3)(D_0−1), (4)

  I(T,x_0,M) := sup{∫_0^{x_0}[2arctan(P/2)−(4π/(3T))bP]dx: P ≥ 0 nonincreasing, ∫P ≤ M}. I is nondecreasing in T, x_0 and M.

**Step 5 (upper bounds for I).** (i) I ≤ 2x_0arctan(M/(2x_0)) ≤ M (Jensen). (ii) Let b̂ = b on [0,x_0] if x_0 ≤ 1/3; if x_0 > 1/3 let b̂ = b on [0,y_2], b̂ = b(y_2) on [y_2,x_0], y_2 = (1−x_0)/2. Then ∫_0^y(b−b̂) ≥ 0 for y ≤ x_0 (b−b(y_2) is
first ≥ 0, then ≤ 0 on [y_2,x_0], and its integral over [y_2,x_0] is 0 by the choice of y_2), so ∫bP ≥ ∫b̂P for nonincreasing P ≥ 0. With γ(β) = sup_{P≥0}(arctanP−βP) = arctan√(1/β−1)−√(β(1−β)) for β < 1, γ = 0 for β ≥ 1:

  I(T,x_0,M) ≤ λM+2∫_0^{x_0}γ((4π/(3T))b̂(y)+λ)dy for every λ ≥ 0. (5)

γ is convex and decreasing and b̂ is concave and nondecreasing, so the integrand is convex in y and the trapezoidal rule gives an upper bound. Also ∫_0^1γ = π/8.

**Step 6 (Λ > 0).** Parameters: M > 0, 0 ≤ x_0 ≤ m̂ ≤ 1, σ ≥ 0, D_0 < 3/2; so M < 3/2, and σ < 2√2 because max(x_0,1−x_0) ≥ ½.
(a) *M ≤ 0.3.* If m̂ ≥ 0.55, Λ ≥ (2π/3)(0.55²/1.55)−M > 0.1. Let m̂ < 0.55. T ≤ 0.465, 3T/(4π) ≤ 0.1111, (4π/(3T))b ≥ 1 on [y_1,0.525] with y_1 < 0.1410, and for x_0 > 1/3, b(y_2) = (1−x_0)(1+3x_0)/8 > 0.14. So in (5), λ = 0, only [0,y_1]
contributes, where b(y) ≥ 0.788y, and I ≤ 2(π/8)(3T/(4π))/0.788 < 0.238(1+m̂)M. If σ ≤ 1: c_σ(M) ≥ M/(1+1.3²) > 0.371M, and
Λ ≥ 1.351m̂²+M(0.133−0.609m̂) ≥ M(0.133−0.0687M) > 0. If σ > 1: D_0 ≥ √(1+0.7²) > 1.22, (π/3)(D_0−1) > 0.23 and I < 0.111, so Λ > 0.
(b) *0.3 ≤ M ≤ 1.5: certificate.* Each term of Λ is monotone in each of M, x_0, m̂, σ, so corners give a lower bound of Λ on a box. `code_blind_A/certify_A3.py` (bisection, (5) with λ ∈ {0,.05,.12,.25,.5}, 48 trapezoids)
covers [0.3,1.5]×{0 ≤ x_0 ≤ m̂ ≤ 1}×[0,2√2] by 14123 boxes, on each of which D_0 ≥ 3/2 or Λ > 10⁻⁶; `certify_A3_iv.py` re-verifies every one of these boxes in outward-rounded interval arithmetic: 0 failures. (Numerically min Λ ≈ 0.03,
near M = 1, x_0 = m̂ = 0.35, σ = 1.15.)
So s_1−c_1 = |s−c| < D/6. ∎

*Tests* (`check_A3_reduction.py`, evidence only): for 59998 random polygons, (4) without the D-term, (3) and T ≤ (1+m̂)M hold (smallest slack 4·10⁻⁵, resp. 10⁻⁸ in (3)); the largest |s−c|/diam found is 0.1657 < 1/6. A separate search
(`explore_A3.py`) suggests more: 1/6−|s−c|/diam ≥ 0.2·|K|/diam² (not proved). *Weakest point:* the computer certificate in Step 6 (b); it is small (1.4·10⁴ boxes). *Correction to the statement:* none.

---

## C2. Vol({f_λ>0}∩D) ≥ a(log λ)^{−n}λ^{−(n−2)/4}Vol(D) — PROVED (level 1; the constant C of the statement can be taken = n)

**Idea.** β := N^{−(3n−4)/4} is the bound of C1 on one sphere. Use all spheres of one radius r with centres z near y. If many centres "see" the same positivity point x, the growth of f confines f, on suitable spheres through x, to
the polar body of the set of directions of these centres; so x lies in few such incidences. Double counting gives β²N^{n−1} (up to logarithms) instead of β, and β²N^{n−1} = N^{−(n−2)/2}, N ≤ C√λ.

**Step 0 (reduction, notation).** As in C1, Step 1, it suffices to prove for f(y) ≥ 0, 0 < R ≤ ε_0λ^{−1/2}: Vol({f>0}∩B(y,R)) ≥ a(log λ)^{−n}λ^{−(n−2)/4}R^n. Let F(X) = f(exp_y(RX)), |X| < 1, g = g_R; Δ_gF+κF = 0,
κ ≤ ε_0², F(0) ≥ 0. *Now it is important that* g_{ij}(X) = δ_{ij}+O(R²|X|²) with all derivatives, and R² ≤ λ^{−1}. For |z| < ½ and 0 < s ≤ ½ use geodesic polar coordinates of g at z and define H(z,s) = ∫_{S_s(z)}F²dS,
T(z,s) = ½log H(z,s), N(z,s) = ∂_sT, M(z,s) = sN(z,s), and A_{z,s}, Q_{z,s}, Var(z,s) as in C1, Steps 3–4. "Sphere" S_s(z), "ball" B_s(z): geodesic with respect to g. Constants c, C > 0 depend only on (M,g).

**Step 1 (monotonicity at all scales).** *M(z,s) ≥ c, and (e^{Cs²}M(z,s))′ ≥ 2s Var(z,s) ≥ 0 for 0 < s ≤ ½.* Proof. Pull B_s(z) back to 𝔹 by X ↦ sX. With J = s^{n−1}j, j = 1+O(s²), ∂_s log j = O(s),
Q_s(u) = s^{−1}[ℰ_s(u)+½(n−1)‖u‖²+O(s²)‖u‖²], where ℰ_s(u) is the minimum of ∫_𝔹(𝔞_s∇V·∇V−κs²𝔟_sV²) over V|_S = j^{−1/2}u; 𝔞_s = 1+O(ε_0²s²), ∂_s𝔞_s = O(s), similarly 𝔟_s, j. In the Euclidean case with κ = 0 the bracket is
⟨(k+(n−1)/2)u,u⟩ (k = degree of spherical harmonics) ≥ c‖u‖²_{1/2}. So for small ε_0, Q_s(u) ≥ cs^{−1}‖u‖²_{1/2}, and as in Lemma 1 of C1, |∂_sQ_s+Q_s/s| ≤ Cs^{−1}·s‖u‖²_{1/2} ≤ CsQ_s. Therefore M = sN ≥ c and
N′ = (∂_sQ_s)(u_s)/H+2Var ≥ 2Var−N/s−CsN, i.e. M′ ≥ 2sVar−CsM. ∎ In particular M(z,s′) ≤ CM(z,s) for s′ ≤ s, T(z,·) is increasing, and T(z,s_2)−T(z,s_1) = ∫_{s_1}^{s_2}M(z,σ)dσ/σ. We also use:
sup_{B_{s/2}(z)}|F| ≤ Ce^{T(z,s)} and e^{T(z,s)} ≤ C sup_{S_s(z)}|F| for s ≍ 1, and their rescaled versions (Poisson kernel). By the doubling estimate, M(0,½) ≤ N_* := C√λ.

**Step 2 (choice of the scale).** Let b = 2^{−6}, A = b^{−2n/(n−2)}, s_i = ½b^i, m_i = M(0,s_i), and C_7 a large constant. Let i ≥ 0 be the first index with m_i ≤ C_7 or m_{i+1} ≥ m_i/A. It exists, as m_i ≥ c. Then m_i ≤ A^{−i}N_*. Put
N = m_i and replace F by F(s_iX) (defined for |X| < 2; the metric is still 1+O(λ^{−1})). So now

  M(0,1) = N, and either (I) N > C_7, M(0,b) ≥ N/A, or (II) N ≤ C_7; N ≤ C√λ. (1)

*Claim:* |{F>0}∩𝔹| ≥ cN^{−(n−2)/2}(log N)^{−n} in case (I), ≥ c in case (II). *This suffices:* in the original scale the volume is ≥ cs_i^n·(…); s_i^n = 2^{−n}b^{in} and in case (I) N^{−(n−2)/2} ≥ A^{i(n−2)/2}N_*^{−(n−2)/2} =
b^{−in}N_*^{−(n−2)/2}; in case (II), if i ≥ 1, C_7 < m_{i−1} ≤ A^{1−i}N_*, so b^{in} = A^{−i(n−2)/2} ≥ cN_*^{−(n−2)/2}. Both give ≥ c(log λ)^{−n}λ^{−(n−2)/4}. Case (II) is C1, Steps 4–8, with 𝒩 ≤ C. *From now on case (I);*
L = log N; C_7 is as large as we need.

**Step 3 (growth around all nearby centres).** *For |z| ≤ ρ_0 := 2^{−8}:* c_1N ≤ M(z,s) ≤ C_1N *for* ¼ ≤ s ≤ 5/8. Upper bound: M(z,5/8) ≤ C(T(z,¾)−T(z,5/8)) ≤ C(log sup_{B_{7/8}(0)}|F|−log sup_{B_{1/4}(0)}|F|)+C ≤
C(T(0,1)−T(0,¼))+C ≤ CN. Lower bound: M(z,¼) ≥ c(T(z,¼)−T(z,2^{−8})), T(z,¼) ≥ log sup_{B_{1/16}(0)}|F|−C ≥ T(0,2^{−4})−C and T(z,2^{−8}) ≤ log sup_{B(0,2^{−7})}|F|+C ≤ T(0,2^{−6})+C, so
M(z,¼) ≥ c∫_b^{4b}M(0,σ)dσ/σ−C ≥ cN/A−C ≥ c_1N for C_7 large; then use Step 1.

**Step 4 (one sphere).** By Step 1, ∫_{3/8}^{1/2}Var(z,s)ds ≤ CN for |z| ≤ ρ_0. So for a large C_8 the set {(z,s): |z| ≤ ρ_0, 3/8 ≤ s ≤ ½, Var(z,s) ≤ C_8N} has at least half of the full measure, and by Fubini there is r ∈ [3/8,½] such that
𝒢 = {z: |z| ≤ ρ_0, Var(z,r) ≤ C_8N} has |𝒢| ≥ c. *Fix r.* For z ∈ 𝒢, C1, Steps 5–8 apply to φ = F|_{S_r(z)}, since the metric is 1+O(λ^{−1}) and N ≤ C√λ (the Poisson kernel of B_r(z) at the point 0 is between c and C, since |z| ≤ 2^{−8}, r ≥ 3/8; F(0) ≥ 0): ‖φ_+‖_1 ≥ c‖φ‖_1 and
‖φ‖_2 ≤ CN^{(3n−4)/8}‖φ‖_1. Let E_z = {x ∈ S_r(z): F(x) ≥ c_2‖φ‖_1}. For c_2 small ∫_{E_z}F ≥ (c/2)‖φ‖_1, so by Cauchy–Schwarz

  |E_z| ≥ c_3β, β := N^{−(3n−4)/4}; F(x) ≥ N^{−C_3}e^{T(z,r)} for x ∈ E_z. (2)

**Step 5 (decay on other spheres through x).** For x with F(x) > 0 let F_x = {z ∈ 𝒢: d_g(x,z) = r, x ∈ E_z} and Θ_x = {(x−z)/|x−z|: z ∈ F_x} ⊂ S^{n−1} (Euclidean, in the coordinates X). For κ ∈ ℝ^n, ½ ≤ |κ| ≤ 1, let
Σ(x,κ) be the Euclidean sphere with centre x−rκ through x: Σ(x,κ) = {x+Y: |Y|²+2rY·κ = 0}. *Claim: let y′ = x+Y ∈ Σ(x,κ), |Y| ≤ 1/20, and sup_{θ′∈Θ_x}Y·(κ−θ′) > 0 (i.e. y′ is inside one of the balls B_r(z′)). Then*

  |F(y′)| ≤ N^{C_4}F(x)exp(−c_1N sup_{θ′∈Θ_x}Y·(κ−θ′)). (3)

*Proof.* Let θ′ ∈ Θ_x come from z′ ∈ F_x and a = Y·(κ−θ′) > 0. |y′−(x−rθ′)|² = r²+|Y|²+2rY·θ′ = r²−2ra ≤ (r−a)². As g = δ+O(λ^{−1}) = δ+O(N^{−2}), d_g and the Euclidean distance differ by O(N^{−2}); so z′ = x−rθ′+O(N^{−2}) and
d_g(z′,y′) ≤ r−a+CN^{−2}. By the local L²–L^∞ estimate on balls of radius 1/(2N), |F(y′)| ≤ CN^{n/2}e^{T(z′,s)} with s = d_g(z′,y′)+1/N (T(z′,·) is increasing). By Step 3, T(z′,s) ≤ T(z′,r)+C−c_1Na (a ≤ 1/10), and T(z′,r) ≤
log F(x)+C_3L by (2). ∎ (The identity for |y′−(x−rθ′)|² is exact and linear in κ−θ′; this is why spheres of radius r|κ| slightly smaller than r are used.)

**Step 6 (convex geometry).** m = n−1. *Lemma 4.* Let Θ ⊂ S^{n−1} be compact, V = σ(Θ) > 0 (surface measure), d = diamΘ ≤ 1/50, 𝒦 = conv Θ, c_𝒦 the centroid of 𝒦, 𝒟 = c_𝒦+½(𝒦−c_𝒦). Then
(a) |𝒦| ≥ (d²/8n)V, |𝒟| = 2^{−n}|𝒦|, and 1−d²/2 ≤ |κ|² ≤ 1 for κ ∈ 𝒦;
(b) for κ ∈ 𝒟 and ε > 0 the set Π = {Y: |Y|²+2rY·κ = 0, |Y| ≤ 1/20, sup_{θ′∈Θ}Y·(κ−θ′) ≤ ε} has m-dimensional measure ≤ Cε^m/V.
*Proof.* (a) Let |θ_1−θ_2| = d, q = ½(θ_1+θ_2) ∈ 𝒦; |q|² = 1−d²/4, so |q| ≤ 1−d²/8. 𝒦 contains all segments [q,θ], θ ∈ Θ; their union has volume (1/n)∫_Θ(θ−q)·θ dσ ≥ (1/n)(1−|q|)V. For κ = Σλ_iθ_i, |κ|² = 1−½Σλ_iλ_j|θ_i−θ_j|².
(b) κ = c_𝒦+½(k_1−c_𝒦) with k_1 ∈ 𝒦, so 𝒦−κ ⊃ ½(𝒦−c_𝒦) (take ½(k_1+k_2)), and 𝒦−c_𝒦 ⊃ −(1/n)(𝒦−c_𝒦) (A1, Step 1). For Y ∈ Π, Y·v ≥ −ε for v ∈ 𝒦−κ, hence |Y·w| ≤ 2nε for all w ∈ 𝒦−c_𝒦, i.e. Y ∈ 𝒬 := {|Y·w| ≤ 2nε ∀w ∈ 𝒦−c_𝒦}.
By the Blaschke–Santaló inequality for the symmetric body conv(±(𝒦−c_𝒦)), |𝒬| ≤ Cε^n/|𝒦|. Let p = κ/|κ| and ω = max_{w∈𝒦−c_𝒦}|p·w|. For θ ∈ Θ, |θ−p| ≤ |θ−κ|+1−|κ| ≤ d+d²/2 ≤ 2d, so p·θ = 1−½|θ−p|² ∈ [1−2d²,1], hence ω ≤ 2d².
If |t| ≤ 2nε/ω then tp ∈ 𝒬, so Y+tp ∈ 2𝒬 for Y ∈ Π. Π lies in a small cap of the sphere |Y+rκ| = r|κ| ≥ 1/3 around Y = 0, whose normal makes an angle < 60° with p, so (Y,t) ↦ Y+tp is injective with Jacobian ≥ ½:
(2nε/ω)|Π| ≤ |2𝒬| ≤ Cε^n/|𝒦|, i.e. |Π| ≤ Cε^mω/|𝒦| ≤ Cε^m·2d²·8n/(d²V). ∎

**Step 7 (double counting).** Cover S^{n−1} by finitely many closed caps U_1,…,U_K of diameter ≤ 1/50. For x ∈ Z := {F>0}∩𝔹 let i(x) be the first index maximizing σ(Θ_x∩U_i), Θ′_x = Θ_x∩U_{i(x)}, V_x = σ(Θ′_x) ≥ σ(Θ_x)/K. If V_x > 0 let d_x, 𝒦_x, 𝒟_x be
the objects of Lemma 4 for Θ′_x. (Everything is Borel in x: {(z,x): z ∈ 𝒢, x ∈ E_z} is compact, so Θ_x is compact and upper semicontinuous in x.) For V, d > 0 let Z_{V,d} = {x ∈ Z: V ≤ V_x < 2V, d ≤ d_x < 2d}. *Claim:*

  V·|Z_{V,d}| ≤ C(L/N)^m/V. (4)

*Proof.* For z ∈ ℝ^n, s > 0 let X_{z,s} = {x ∈ Z_{V,d}: |x−z| = s, (x−z)/r ∈ 𝒟_x} (Euclidean distances). If x ∈ X_{z,s} and κ = (x−z)/r, then |κ| = s/r and Σ(x,κ) is the sphere with centre z and radius s. Divide this sphere into a bounded number of
pieces of diameter ≤ 1/20 and let X′ be the part of X_{z,s} in one piece. F is bounded below by a positive constant on X′ (by (2) and compactness of 𝒢), so there is x_* ∈ X′ with F(x_*) ≤ 2F(x′) for all x′ ∈ X′. Let κ_* = (x_*−z)/r ∈ 𝒟_{x_*}. By (3)
for x_*, every x′ ∈ X′ with S(x′) := sup_{θ′∈Θ′_{x_*}}(x′−x_*)·(κ_*−θ′) > 0 satisfies ½F(x_*) ≤ F(x′) ≤ N^{C_4}F(x_*)exp(−c_1N S(x′)). So S(x′) ≤ ε := C_9L/N for all x′ ∈ X′, and Lemma 4 (b) gives |X′|_m ≤ Cε^m/V. Hence |X_{z,s}|_m ≤ C(L/N)^m/V for all z, s.
Now integrate over {(x,κ): x ∈ Z_{V,d}, κ ∈ 𝒟_x}, with z = x−rκ (dz = r^ndκ) and polar coordinates for x around z. By Lemma 4 (a), s = r|κ| lies in an interval of length ≤ 2rd² (since |κ|² ≥ 1−(2d)²/2), and z is in a bounded set:

  2^{−n}(d²/8n)V·|Z_{V,d}| ≤ ∫_{Z_{V,d}}|𝒟_x|dx = r^{−n}∫dz∫ds|X_{z,s}|_m ≤ C·d²·(L/N)^m/V.

The factors d² cancel. ∎

**Step 8 (conclusion).** By (2), ∫_𝒢|E_z|dz ≥ cβ. The measures dz dS_{S_r(z)}(x) and dx dS_{S_r(x)}(z) on {d_g(z,x) = r} coincide (coarea formula; Riemannian volumes), and x ∈ 𝔹 for x ∈ E_z. Hence with σ(Θ_x) ≤ KV_x

  cβ ≤ C∫_Zσ(Θ_x)dx ≤ C∫_ZV_xdx.

Let V_0 ≥ N^{−C}. The part V_x < V_0 of the last integral is ≤ V_0|Z|. For the rest use dyadic values V = 2^jV_0, j ≥ 0, and dyadic d; since V_x ≤ Cd_x^m, only O(L) values of d occur. By (4) the rest is ≤
Σ_jCL(L/N)^m/(2^jV_0) ≤ CL^{m+1}N^{−m}/V_0. So c′β ≤ V_0|Z|+C′L^nN^{−(n−1)}/V_0. With V_0 = 2C′L^nN^{−(n−1)}/(c′β),

  |Z| ≥ c′β/(2V_0) = c″β²N^{n−1}L^{−n} = c″N^{−(3n−4)/2+(n−1)}L^{−n} = c″N^{−(n−2)/2}(log N)^{−n}.

This is the claim of Step 2 in case (I). ∎

*Remarks.* (a) Only two inputs depend on the equation: the one-sphere bound β of C1 and the two-sided bound M ≍ N for all centres near 0. Any better one-sphere bound β improves the result to β²N^{n−1}. (b) The closeness of the metric to the Euclidean one is used at the precision
O(N^{−2}) ≪ 1/N; it comes from R² ≤ λ^{−1} and N ≤ C√λ, so no analyticity of g is needed. (c) *Most delicate point:* Step 5, where the lower bound for the growth must hold for all centres z′ ∈ F_x (it does, by
Step 3). *Correction to the statement:* none; the exponent C of the logarithm may be taken equal to n.

*Test* (`check_C2_lemma4.py`, evidence only): Lemma 4 for n = 3 and six very different sets Θ of diameter ≈ 0.02 (cap, thin ring, thin strip, thin arc, two patches, cloud of small discs), eight κ ∈ 𝒟 and three ε for each: |𝒦|/((d²/8n)V)
between 1.45 and 19.8, |Π|V/ε² between 1.2 and 42 (bounded, as claimed). *Consistency:* for F ≈ Re e^{N(x_1+ix_2)}, V_x ≈ N^{−m/2} up to logarithms, |Z| ≈ 1, and both sides of (4) are ≈ N^{−m/2}: (4) is sharp up to logarithms.

---

Finished: Tue Dec 29, 2:32 PM PT. All six claims were obtained at level 1 (hypotheses and conclusions only); no level-2 hint was requested.
