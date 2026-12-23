Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `local-asymmetry-sharp` (N081 and N083(a))

**Independence statement.** I did not list or open any file of `targets/local-asymmetry-sharp/` other than the brief
`blind_statements_A.md` (and the files I created myself), I did not open any other target folder except the allowed
`targets/quasisymmetry-scale/`, I did not open `STATE.md`, `PROGRESS.md` or planning notes, and I did not use the git history.
What I read: the brief, `targets/ROLES.md`, the problem sheets N081, N082, N083, `targets/quasisymmetry-scale/NOTE.md`, and
the literature quoted below (sources kept in /tmp; /tmp also contains files of other runs, which I did not open). Directory listings were
made only of the repository root, the three problem folders, `targets/quasisymmetry-scale/` and `paper/quasisymmetry-scale/`. Level: 1 (statements only).

## Verdict table

| claim | verdict | where |
|---|---|---|
| A1 (Schrödinger form, no double logarithm) | **VALID** (own complete proof) | §1–§4 |
| A2 (N081: ratio ≥ a/log λ) | **VALID** (own complete proof, given the Donnelly–Fefferman doubling estimate) | §5 |
| A3 (larger discs, gain 1 + log min(R√λ, log λ)) | **VALID** (own complete proof, same input) | §6 |
| A4 (N083(a)) | **VALID** (own proof; the "if" half of (ii) uses item (D) of the N083 sheet, as allowed) | §7 |
| A5 (literature) | **VALID** as far as I can tell: no source found that implies A1–A4 | §8 |

**Route in one paragraph.** Write F = φu with φ > 0 a solution close to 1, and w = u + iv the associated quasiregular map (as in
NPS). Do *not* transport areas by the quasiconformal map. Measure complexity by the **valence**
𝒩(G) = sup_{c∈ℝ} #{z ∈ G : w(z) = ic}, which is monotone in G and conformally natural. Two soft facts (Jensen's formula averaged
over c, in the spirit of Cartan's identity) say that valence and logarithmic growth control each other linearly. The key lemma says: if the
valence does not double between radius r and r + 5ρ, then {u > 0} has area ≥ c₀ρ² in the annulus of width 2ρ around |z| = r. Its proof
is a length–area argument in the "Gross stars" of the inverse of w at its zeros: ν zeros give ν disjoint K-quasiconformal
half-strips inside {u > 0}, each of which crosses the annulus while log|w| changes by at most Cν, so each has area ≥ cρ²/ν. Only the
constant depends on K, so nothing is lost for quasiregular maps. Summing over ~1/ρ annuli with ρ ≈ C·Area gives A1.

---

## 0. Conventions and imported facts

𝔻(a,r) = {|z−a| < r}, D_r = 𝔻(0,r), 𝔻 = D_1; |G| is Lebesgue measure. C, c > 0 are absolute constants that may change from line to
line; C_τ depends only on τ; C_g, c_g depend only on (S,g). A map w ∈ C(Ω) ∩ W^{1,2}_loc(Ω) is K-quasiregular if |w_{\bar z}| ≤ k|w_z| a.e.,
k = (K−1)/(K+1); it is K-quasiconformal if it is also injective. **Throughout K ≤ 2.**

**(Q1) Factorization** (Ahlfors, *Lectures on quasiconformal mappings*, Ch. V; Astala–Iwaniec–Martin, *Elliptic PDE and quasiconformal
mappings in the plane*, §5.5, Stoilow factorization). If w is K-quasiregular and nonconstant in 𝔻(a,R) and z₁ ∈ 𝔻(a,R), then w = W∘h with h a K-quasiconformal
homeomorphism of 𝔻(a,R) onto 𝔻, h(z₁) = 0, and W analytic and nonconstant in 𝔻. (Extend μ = w_{\bar z}/w_z by 0, solve the Beltrami equation in ℂ,
compose with a Riemann map.)

**(Q2) Mori's theorem** (Ahlfors, Ch. III.C; this is (3.7) of NPS). If h: 𝔻 → 𝔻 is a K-quasiconformal homeomorphism onto 𝔻 and h(0) = 0, then
|h(z)−h(z')| ≤ 16|z−z'|^{1/K}; h extends to a homeomorphism of the closed discs, and the same holds for h^{-1}. Since K ≤ 2 this gives

 (0.1) |h(z)−h(z')| ≥ (|z−z'|/16)², (0.2) 1−|h(z)| ≥ ((1−|z|)/16)².

((0.2): take the point of ∂𝔻 closest to h(z) and its preimage z' ∈ ∂𝔻, and use |z−z'| ≥ 1−|z|.)

**(0.3)** *Let 0 < τ ≤ 1/4, |z₁| ≤ 1−2τ, and let h: 𝔻 → 𝔻 be K-quasiconformal, onto, h(z₁) = 0. Then h(\bar D_{1−τ}) ⊂ \bar D_b with b = b(τ) < 1, and
h(𝔻(z₁,τ)) ⊃ D_a with a = a(τ) > 0.* Proof: let T(z) = (z+z₁)/(1+\bar z₁z), so h∘T fixes 0. The pseudohyperbolic distance of two points of
\bar D_{1−τ} is at most s = s(τ) < 1, so T^{-1}(\bar D_{1−τ}) ⊂ \bar D_s and (0.2) for h∘T gives b. Also |T(z)−z₁| = |z|(1−|z₁|²)/|1+\bar z₁z| ≤ 2|z|, so
T(D_{τ/2}) ⊂ 𝔻(z₁,τ), and (0.1) for h∘T gives |h∘T(z)| ≥ (τ/32)² on |z| = τ/2, so a = (τ/32)² works. ∎

**(Q3)** A K-quasiconformal Λ: Σ → Λ(Σ) (Σ ⊂ ℂ open) is absolutely continuous on compact subintervals of Σ of almost every horizontal line,
|∂_σΛ|² ≤ K·J_Λ a.e., and ∫_G J_Λ ≤ |Λ(G)| for Borel G ⊂ Σ. Compositions with conformal maps and inverses of K-quasiconformal maps are K-quasiconformal.

**(Q4)** Classical one-variable facts: Jensen's formula, Harnack's inequality, the Borel–Carathéodory inequality in the form "g analytic in 𝔻, g(0) = 0,
|Re g| ≤ M ⟹ |g(ζ)| ≤ 2M|ζ|/(1−|ζ|)", and Chebyshev's theorem: a monic real polynomial of degree l satisfies max_I|P| ≥ 2(d/4)^l on every interval I of length d.

## 1. From the Schrödinger equation to a quasiregular map

**Lemma 1.1.** *Let q ∈ L^∞(𝔻(a,R)) be real, R²‖q‖_∞ ≤ 1/8, F ∈ C¹(𝔻(a,R)) real, ΔF + qF = 0 in 𝒟'. There are φ, v ∈ C¹(𝔻(a,R)) with
30/31 ≤ φ ≤ 32/31 such that, with u = F/φ, the map w = u + iv is K-quasiregular with K ≤ (31/30)² < 2. If F ≢ 0 has a zero in 𝔻(a,R), then w is nonconstant.*

*Proof.* Scale to a = 0, R = 1. Let 𝒢 be the Green operator of 𝔻 (−Δ𝒢f = f, 𝒢f = 0 on ∂𝔻). Since 𝒢1 = (1−|z|²)/4 and 𝒢 has a positive kernel,
‖𝒢f‖_∞ ≤ ‖f‖_∞/4. Hence f ↦ 𝒢(qf) has norm ≤ 1/32 on L^∞ and φ = Σ_{i≥0}(𝒢q)^i 1 solves φ = 1 + 𝒢(qφ), Δφ + qφ = 0, |φ−1| ≤ (1/32)/(1−1/32) = 1/31.
As Δφ, ΔF ∈ L^∞_loc, both φ and F are in W^{2,p}_loc for all p < ∞. So X := φ²∇u = φ∇F − F∇φ is continuous, in W^{1,p}_loc, and
div X = φΔF − FΔφ = 0. The continuous form −X₂dx + X₁dy is closed in 𝒟', so it is dv with v ∈ C¹: v_x = −φ²u_y, v_y = φ²u_x. Then
w_{\bar z} = ½[(u_x−v_y) + i(v_x+u_y)] = (1−φ²)u_{\bar z}, w_z = ½[(u_x+v_y) + i(v_x−u_y)] = (1+φ²)u_z, and |u_{\bar z}| = |u_z|; so
K ≤ sup max(φ²,φ^{-2}) ≤ (31/30)². If w is constant then so is u, and if F vanishes somewhere then u ≡ 0, F ≡ 0. ∎

Note {F > 0} = {u > 0}, {F = 0} = {u = 0}.

**Valence.** Let w = u + iv be a nonconstant K-quasiregular map in a disc B, E = {u > 0}. For open G ⊂ B and c ∈ ℝ let n(G,c) be the number of solutions
z ∈ G of w(z) = ic, counted with multiplicity (the order of the zero of W−ic at h(z), i.e. the local degree of w at z, which does not depend on the
factorization), and

 𝒩(G) := sup_{c∈ℝ} n(G,c) ∈ {0,1,2,…,∞}.

Trivial facts: 𝒩 is monotone in G; u, E, 𝒩 do not change if an imaginary constant is added to w; if u has a zero in G then 𝒩(G) ≥ 1; everything is invariant
under z ↦ a + Rz. By Lemma 2.3 below, 𝒩(𝔻(a,r)) < ∞ if \bar 𝔻(a,r) ⊂ B.

## 2. Valence and growth control each other

**Lemma 2.1.** *Let 0 < a < b < 1. There is C(a,b) such that: if W is analytic and nonconstant in 𝔻 and, for some integer p ≥ 1, takes every value ic, c ∈ ℝ, at
most p times in 𝔻 (with multiplicity), then for every c₀ ∈ ℝ, max_{\bar D_b}|W−ic₀| ≤ e^{C(a,b)p} max_{\bar D_a}|W−ic₀|.*

*Proof.* Subtract ic₀ and divide by a positive number (both preserve the hypothesis): c₀ = 0 and max_{\bar D_a}|W| = 1. Put b' = (1+b)/2 and let n(t,c) be the
number of zeros of W−ic in D_t. Jensen's formula on |ζ| = b' and on |ζ| = a gives, for every c ∈ ℝ,

 (1/2π)∫log|W(b'e^{iθ})−ic|dθ − (1/2π)∫log|W(ae^{iθ})−ic|dθ = ∫_a^{b'} n(t,c) dt/t ≤ p log(1/a).

Average over c ∈ [−1,1]. With L(ω) = ½∫_{−1}^{1} log|ω−ic| dc we have L(ω) ≤ log 2 for |ω| ≤ 1, and L(ω) ≥ log⁺|ω| − 2 for all ω ∈ ℂ: if |ω| ≥ 2 then
|ω−ic| ≥ |ω|/2; if |ω| < 2 then L(ω) ≥ ½∫_{−1}^1 log|Im ω − c|dc ≥ ½∫_{−1}^1 log|c|dc = −1 ≥ log 2 − 2. (Fubini is allowed: the negative part of
log|ω−ic| has c-integral over [−1,1] at most 2.) Hence (1/2π)∫log⁺|W(b'e^{iθ})|dθ ≤ 2 + log 2 + p log(1/a) ≤ (3+log(1/a))p. As log⁺|W| is subharmonic,
log⁺|W| ≤ \frac{b'+b}{b'−b}(3+log(1/a))p on \bar D_b. ∎

**Lemma 2.2 (growth ≤ valence).** *Let 0 < τ ≤ 1/4. Let w be K-quasiregular, nonconstant in 𝔻(z₀,R), 𝒩(𝔻(z₀,R)) ≤ p with an integer p ≥ 1, and |z₁−z₀| ≤ (1−2τ)R.
Then for every c ∈ ℝ: max_{\bar𝔻(z₀,(1−τ)R)}|w−ic| ≤ e^{C_τ p} sup_{𝔻(z₁,τR)}|w−ic|.*

*Proof.* Scale to z₀ = 0, R = 1, factor w = W∘h with h(z₁) = 0, and use (0.3) and Lemma 2.1. ∎

**Lemma 2.3 (valence ≤ growth).** *Let 0 < τ ≤ 1/4, let w = u+iv be K-quasiregular, nonconstant in 𝔻(z₀,R), and |z₁−z₀| ≤ (1−2τ)R. Then*

 𝒩(𝔻(z₀,(1−τ)R)) ≤ C_τ (1 + log( sup_{𝔻(z₀,R)}|u| / sup_{𝔻(z₁,τR)}|u| )).

*Proof.* Let M, m be the two suprema; M < ∞ without loss of generality, and m > 0 because u = (Re W)∘h with Re W harmonic and nonconstant. Scale to z₀ = 0, R = 1, and let
w = W∘h, h(z₁) = 0, b = b(τ) as in (0.3). Let c be a real number for which w = ic has a solution in D_{1−τ}, and W_c = W−ic. W_c has a zero ζ₀ ∈ \bar D_b and
|Re W_c| ≤ M in 𝔻. Applying Borel–Carathéodory to W_c∘T, T an automorphism of 𝔻 with T(0) = ζ₀, we get |W_c| ≤ C_τM on \bar D_{b'}, for the number b' = b'(b) < 1
fixed below. Since 𝔻(z₁,τ) ⊂ D_{1−τ}, there is ζ₁ ∈ \bar D_b with |W_c(ζ₁)| ≥ |Re W(ζ₁)| ≥ m/2. Let T₁ be the automorphism with T₁(0) = ζ₁. Zeros of W_c in \bar D_b
correspond to zeros of W_c∘T₁ in \bar D_{b₁}, b₁ = 2b/(1+b²) < 1. Put b₂ = (1+b₁)/2 and b' = (b+b₂)/(1+bb₂), so that T₁(\bar D_{b₂}) ⊂ \bar D_{b'}. Jensen's formula gives
n(D_{1−τ},c)·log(b₂/b₁) ≤ log( max_{\bar D_{b'}}|W_c| / |W_c(ζ₁)| ) ≤ log(2C_τM/m). ∎

**Lemma 2.4 (conjugate function).** *If w = u+iv is K-quasiregular in 𝔻(z₀,R) and |u| ≤ m there, then |w(z)−iv(z₀)| ≤ Cm for |z−z₀| ≤ R/2.*

*Proof.* Scale; factor with h(z₀) = 0 (if w is constant there is nothing to prove); g = W−W(0) has g(0) = 0, |Re g| ≤ 2m, and h(\bar D_{1/2}) ⊂ \bar D_b, b = 1−2^{−10}, by (0.2). So
|w−w(z₀)| ≤ 4m/(1−b), and |w(z₀)−iv(z₀)| = |u(z₀)| ≤ m. ∎

**Lemma 2.5 (minimum modulus on continua).** *There is an absolute C₃ ≥ 1 such that: if w is K-quasiregular, nonconstant in 𝔻(z₀,R), 𝒩(𝔻(z₀,R)) ≤ p with an integer p ≥ 1, c ∈ ℝ, and
Y ⊂ \bar𝔻(z₀,R/4) is compact and connected with diam Y ≥ R/8, then max_Y|w−ic| ≥ e^{−C₃p} max_{\bar𝔻(z₀,R/2)}|w−ic|.*

*Proof.* Scale to z₀ = 0, R = 1; c = 0; w = W∘h, h(0) = 0. By (0.2), h(\bar D_{1/2}) ⊂ \bar D_b with b = 1−2^{−10}. By (0.1), Y' = h(Y) ⊂ \bar D_b is compact, connected, and contains two
points at distance ≥ d₀ := (1/128)² = 2^{−14}. Choose b' ∈ [(1+b)/2,(3+b)/4] such that W has no zero on |ζ| = b', and let ζ₁,…,ζ_l be the zeros of W in D_{b'}; l ≤ p.
Put M' = max_{\bar D_{b'}}|W|, M_b = max_{\bar D_b}|W|. By Lemma 2.1, M' ≤ e^{Cp}M_b. Let 𝔅(ζ) = ∏_j b'(ζ−ζ_j)/(b'²−\bar ζ_jζ). Then |𝔅| ≤ 1 in D_{b'}, |𝔅| = 1 on its boundary, and
G = W/𝔅 is zero-free with |W| ≤ |G| ≤ M' in D_{b'}. The function log(M'/|G|) is harmonic and ≥ 0 in D_{b'}, and it is ≤ Cp at a point of \bar D_b where |W| = M_b; by Harnack it is
≤ C'p on \bar D_b. So |G| ≥ e^{−C'p}M_b on \bar D_b. Moreover each factor of 𝔅 is at least |ζ−ζ_j|/2 in modulus. Let π be the orthogonal projection onto the line through the
two points of Y' at distance ≥ d₀. Then π(Y') contains an interval I of length d₀ and |ζ−ζ_j| ≥ |π(ζ)−π(ζ_j)|; by Chebyshev there is ζ ∈ Y' with ∏|ζ−ζ_j| ≥ (d₀/4)^l.
Hence |W(ζ)| ≥ (d₀/8)^l e^{−C'p}M_b ≥ e^{−C₃p} max_{\bar D_{1/2}}|w|. ∎

## 3. The key lemma

**Lemma 3.1.** *There is an absolute c₀ ∈ (0,1] such that: let w = u+iv be K-quasiregular (K ≤ 2), nonconstant in 𝔻(z₀,R₀), 0 < ρ ≤ r, r+5ρ < R₀, and
ν := 𝒩(𝔻(z₀,r)) ≥ 1. If 𝒩(𝔻(z₀,r+5ρ)) ≤ 2ν, then with A = {r−ρ ≤ |z−z₀| ≤ r+ρ} and E = {u > 0}: |E ∩ A| ≥ c₀ρ².*

*Proof.* Let w = W∘h, h: 𝔻(z₀,R₀) → 𝔻, and Ω = h(𝔻(z₀,r)). By Lemma 2.3, ν < ∞.

*Step 1 (generic level).* Let c₁ ∈ ℝ with n(𝔻(z₀,r),c₁) = ν. By Rouché's theorem in small discs around the zeros of W−ic₁ in Ω, for real c close to c₁ the function W−ic has at least
ν, hence exactly ν, zeros in Ω. The critical points of W are countable, so we can choose such a c with ic not a critical value of W. Replace w by w−ic. Now W has exactly ν zeros
ζ₁,…,ζ_ν in Ω, they are distinct, and all zeros of W in 𝔻 are simple.

*Step 2 (stars).* For 1 ≤ i ≤ ν and |t| < π/2 consider curves γ: [0,X] → 𝔻 with γ(0) = ζ_i, W(γ(x)) = xe^{it}, W'(γ(x)) ≠ 0 on [0,X]. For given X there is at most one (W is a local
homeomorphism where W' ≠ 0), and there is one for small X. Let X_i(t) ∈ (0,∞] be the supremum of such X, γ_i^t: [0,X_i(t)) → 𝔻 the resulting curve, and

 S_i = {xe^{it} : |t| < π/2, 0 < x < X_i(t)}, G_i(xe^{it}) = γ_i^t(x).

S_i is open and G_i is analytic with W∘G_i = id: if x₁e^{it₁} ∈ S_i, then W is injective on the compact arc γ_i^{t₁}([0,x₁]) and locally injective at its points, hence injective in a neighbourhood V
of it; (W|_V)^{-1} is defined in a convex neighbourhood of the segment [0,x₁e^{it₁}], and on the segments [0,xe^{it}] contained in it, it gives the curves γ_i^t. In particular G_i is injective.

*Step 3 (disjointness).* If G_i(ω) = G_j(ω'), then ω = W(G_i(ω)) = ω' = xe^{it} and γ_i^t(x) = γ_j^t(x); by uniqueness of lifts, going back from x to 0, γ_i^t = γ_j^t on [0,x], so ζ_i = ζ_j, i = j.
So G_1(S_1),…,G_ν(S_ν) are pairwise disjoint open sets. On them Re W > 0, so h^{-1}(G_i(S_i)) ⊂ E.

*Step 4 (almost all rays escape).* Let Θ be the set of t ∈ (−π/2,π/2) such that the ray {xe^{it}: x > 0} contains no critical value of W; its complement is countable. Let t ∈ Θ. Then
γ_i^t(x) leaves every compact subset of 𝔻 as x ↑ X_i(t). Otherwise γ_i^t(x_k) → ζ_* ∈ 𝔻 for some x_k ↑ X_i(t). Then X_i(t) = lim|W(γ_i^t(x_k))| = |W(ζ_*)| < ∞ and W(ζ_*) = X_i(t)e^{it}, so
W'(ζ_*) ≠ 0, W is a homeomorphism from a neighbourhood of ζ_* onto a disc around X_i(t)e^{it}, and γ_i^t extends beyond X_i(t) without meeting critical points: contradiction.

*Step 5 (logarithmic coordinates).* Σ_i = {σ+it : |t| < π/2, σ < log X_i(t)} is open and Λ_i = h^{-1}∘G_i∘exp : Σ_i → E is injective and K-quasiconformal onto its image, and

 (3.1) w(Λ_i(σ+it)) = e^{σ+it}, in particular |w(Λ_i(σ+it))| = e^σ.

*Step 6 (a short piece of each ray).* Let t ∈ Θ be such that Γ(σ) = Λ_i(σ+it) is locally absolutely continuous on (−∞, log X_i(t)); by (Q3) almost every t is of this kind. As σ → −∞,
Γ(σ) → z_i := h^{-1}(ζ_i) ∈ 𝔻(z₀,r), and as σ ↑ log X_i(t), Γ leaves every compact subset of 𝔻(z₀,R₀). Let σ₁ be the first σ with |Γ(σ)−z₀| = r and Q = Γ(σ₁). As \bar𝔻(Q,ρ) is
compact in 𝔻(z₀,R₀), there are a first σ₃ > σ₁ with |Γ(σ₃)−Q| = ρ and a first σ₂' ∈ (σ₁,σ₃) with |Γ(σ₂')−Q| = ρ/2. The set Y = Γ([σ₁,σ₂']) is compact and connected, Y ⊂ \bar𝔻(Q,ρ), diam Y ≥ ρ/2.
Apply Lemma 2.5 in 𝔻(Q,4ρ) (R = 4ρ, c = 0) with p = 2ν; this is allowed since 𝒩(𝔻(Q,4ρ)) ≤ 𝒩(𝔻(z₀,r+5ρ)) ≤ 2ν. It gives σ₂ ∈ [σ₁,σ₂'] with

 e^{σ₂} = |w(Γ(σ₂))| ≥ e^{−2C₃ν} max_{\bar𝔻(Q,2ρ)}|w| ≥ e^{−2C₃ν}|w(Γ(σ₃))| = e^{−2C₃ν}e^{σ₃}.

So 0 < σ₃−σ₂ ≤ 2C₃ν. On [σ₂,σ₃] the curve Γ stays in \bar𝔻(Q,ρ) ⊂ A and goes from \bar𝔻(Q,ρ/2) to ∂𝔻(Q,ρ). Hence, by Cauchy–Schwarz,

 ρ²/4 ≤ ( ∫_{σ₂}^{σ₃}|Γ'|dσ )² ≤ 2C₃ν ∫_{σ : Λ_i(σ+it) ∈ A} |∂_σΛ_i(σ+it)|² dσ.

*Step 7 (area).* Integrate over t ∈ (−π/2,π/2) and use (Q3), K ≤ 2:
πρ²/4 ≤ 2C₃ν·K∬_{Λ_i^{-1}(A)}J_{Λ_i} ≤ 4C₃ν|A ∩ Λ_i(Σ_i)|. So |A ∩ Λ_i(Σ_i)| ≥ πρ²/(16C₃ν) for each i = 1,…,ν. The sets Λ_i(Σ_i) are disjoint subsets of E, so
|E ∩ A| ≥ πρ²/(16C₃) =: c₀ρ². (No measurable choice of σ₁, σ₂, σ₃ is needed: the last integral in Step 6 does not contain them.) ∎

(The factor ν cancels: ν channels, each of area ≥ cρ²/ν. The dilatation enters only as the factor K in Step 7 and in the constants of §2. Heuristically the order ρ²/ν per channel is right: for W ≈ exp(e^{z/ρ})
in a half-strip of width πρ, the building block of the extremal examples of NPS §6, where W oscillates with frequency ≍ ν per length ρ, the components of {Re W > 0} in a ρ-window have area ≍ ρ²/ν.)

## 4. Iteration and proof of A1

**Lemma 4.1.** *There is an absolute c₁ ∈ (0,1) such that: let w be K-quasiregular, nonconstant in 𝔻(z₀,R₀), 0 < l ≤ r, r+l < R₀, 𝒩(𝔻(z₀,r)) ≥ 1, ε := |{u > 0} ∩ 𝔻(z₀,r+l)|. Then ε > 0 and*

 𝒩(𝔻(z₀,r+l)) ≥ 2^{c₁l²/ε − 1} 𝒩(𝔻(z₀,r)).

*Proof.* u = U∘h has a zero in 𝔻(z₀,r), U harmonic and nonconstant, so u > 0 somewhere there and ε > 0. Put C₂ = 20/c₀, ρ = C₂ε/l, c₁ = 1/(20C₂). If ρ > l/20 then c₁l²/ε < 1 and
the claim is monotonicity of 𝒩. Let ρ ≤ l/20, m = ⌊l/(5ρ)⌋ ≥ 4, r_k = r+5kρ (0 ≤ k ≤ m), so r_m ≤ r+l. The annuli A_k = {r_k−ρ ≤ |z−z₀| ≤ r_k+ρ}, 0 ≤ k ≤ m−1, are disjoint and contained in 𝔻(z₀,r+l), and
ρ ≤ r_k. By Lemma 3.1, |{u>0} ∩ A_k| ≥ c₀ρ² for every k ≤ m−1 with 𝒩(𝔻(z₀,r_{k+1})) ≤ 2𝒩(𝔻(z₀,r_k)); so there are at most ε/(c₀ρ²) = l/(20ρ) such k. As m ≥ l/(5ρ)−1 ≥ l/(10ρ), for at least
l/(20ρ) indices k the valence more than doubles from r_k to r_{k+1}. By monotonicity 𝒩(𝔻(z₀,r+l)) ≥ 2^{l/(20ρ)}𝒩(𝔻(z₀,r)), and l/(20ρ) = c₁l²/ε. ∎

**Theorem 4.2.** *Let w = u+iv be nonconstant and K-quasiregular in 𝔻, K ≤ 2, u(0) = 0. Then |{|z| < 1/4, u > 0}| ≥ c/log(3+β_u), β_u = log( sup_{D_{3/4}}|u| / sup_{D_{1/8}}|u| ).*

*Proof.* Let ε be the area. Since u(0) = 0, 𝒩(D_{1/8}) ≥ 1. Lemma 4.1 with r = l = 1/8 gives 𝒩(D_{1/4}) ≥ 2^{c₁/(64ε)−1}. Lemma 2.3 with z₀ = z₁ = 0, R = 3/4, τ = 1/6 gives
𝒩(D_{1/4}) ≤ 𝒩(D_{5/8}) ≤ C(1+β_u). So c₁/(64ε) ≤ 1+log₂(C(1+β_u)) ≤ C' log(3+β_u). ∎

(With constants depending on K the same proof works for every K; so the bound holds for all solutions, vanishing at 0, of div(A∇u) = 0 in the disc with bounded measurable, uniformly elliptic
A, since such u are real parts of quasiregular maps. No bi-Lipschitz factorization, i.e. no answer to N082, is needed.)

**Proof of A1.** F(0) = 0 and F ≢ 0, so Lemma 1.1 with R = 1 gives a nonconstant quasiregular w = u+iv in 𝔻 with u = F/φ, {u>0} = {F>0}, u(0) = 0. Since 30/31 ≤ φ ≤ 32/31,
β_u ≤ β + log((31/30)(32/31)) ≤ β+1, and log(4+β) ≤ 2log(3+β). Theorem 4.2 gives the claim. (β is finite and M_F(1/8) > 0, because u = (Re W)∘h is not identically 0 on any open set.)

*"In particular".* Using the discs D_{3/4}, D_{3/8}, D_{3/16}: M_F(3/4) ≤ e^{3β(F)}M_F(3/32) ≤ e^{3β(F)}M_F(1/8). So β ≤ 3β*(F), 3+β ≤ 4β*(F), and log(4β*(F)) ≤ 3log β*(F) as β*(F) ≥ 3.
Hence Area{F>0} ≥ c/log β*(F). ∎ **A1 is VALID.**

## 5. Proof of A2

**(5.0) Charts.** There is r₀ = r₀(g) ∈ (0,1), 4r₀ < inj(S), such that for every x ∈ S there is a conformal embedding ψ_x: {|z| < 8r₀} → S, ψ_x(0) = x, ψ_x^*g = e^{2ω}|dz|², ½ ≤ e^ω ≤ 2 (isothermal
coordinates with uniform bounds; NPS §4.2 use them in the same way: conformal factor pinched between two positive constants, with bounded C¹ norm, uniformly in x; rescale so that the factor is
1 at 0 and shrink the disc). Consequences:

 (5.1) for |z₁|,|z₂| ≤ r₀: ½|z₁−z₂| ≤ d_g(ψ_x(z₁),ψ_x(z₂)) ≤ 2|z₁−z₂|.

(Upper bound: the segment. Lower bound: a path that stays in the chart has g-length ≥ ½|z₁−z₂|; a path that leaves it has g-length ≥ ½·7r₀ > r₀ ≥ ½|z₁−z₂|.) In the same way, for |z₁| ≤ r₀ and s ≤ r₀,
B(ψ_x(z₁),s/2) ⊂ ψ_x(𝔻(z₁,s)) ⊂ B(ψ_x(z₁),2s). In the chart F = f∘ψ_x solves ΔF + λe^{2ω}F = 0, with λ/4 ≤ λe^{2ω} ≤ 4λ.

**(5.2) Density of zeros.** *If 5λ^{−1/2} ≤ r₀ and |z₁| ≤ 2r₀, then F has a zero in \bar𝔻(z₁,5λ^{−1/2}).* Proof: put s = 5λ^{−1/2} and suppose F > 0 on \bar𝔻(z₁,s) (else use −f). Let
η(z) = J₀(j|z−z₁|/s), j = j_{0,1} = 2.4048…; η > 0 inside, η = 0 and ∂_nη < 0 on the circle, Δη = −(j²/s²)η. Green's formula gives
∫(λe^{2ω}−j²/s²)Fη = ∫(FΔη−ηΔF) = ∫_{∂}F∂_nη < 0, but λe^{2ω} ≥ λ/4 > j²λ/25 = j²/s² (j² = 5.783… < 6.25): contradiction. ∎

**(5.3) Doubling estimate** (Donnelly–Fefferman, Invent. Math. 93 (1988); formula (1.6) and, with a proof for surfaces, Theorem 4.1 of NPS, arXiv v2, p. 16). *Let S be a compact connected surface with a C^∞ metric g.
There is a₁ = a₁(g) such that for every eigenfunction f with eigenvalue λ and every metric disc D ⊂ S (radius below inj(S)), log(max_D|f|/max_{½D}|f|) ≤ a₁√λ.* The hypotheses are exactly those of A2
(the proof in NPS is given for λ ≥ 2; we have λ ≥ 3).

**(5.4) Small discs at zeros.** *There is c_g > 0 such that for λ ≥ 3, f(y) = 0 and 0 < s ≤ min(r₀, λ^{−1/2}/6): Area_g({f>0} ∩ B(y,s/2)) ≥ c_g s²/log λ.*

*Proof.* F̃(z) = f(ψ_y(sz)), |z| < 1, is smooth, F̃(0) = 0, F̃ ≢ 0 (unique continuation), ΔF̃ + q̃F̃ = 0 with |q̃| ≤ 4λs² ≤ 1/9 < 1/8. The discs {|z| ≤ 3/4} and {|z| ≤ 1/8} correspond to sets contained
in \bar B(y,3s/2), respectively containing \bar B(y,s/17); since 2^5·s/17 > 3s/2, five applications of (5.3), with discs of radius < 2s < inj(S), give log(M_{F̃}(3/4)/M_{F̃}(1/8)) ≤ 5a₁√λ. By A1,
|{|z|<1/4, F̃>0}| ≥ c/log(3+5a₁√λ) ≥ c_g/log λ. The g-area of the corresponding subset of ψ_y({|z|<s/4}) ⊂ B(y,s/2) is at least (s²/4)c_g/log λ. ∎

**Proof of A2.** Let D = B(x₀,R), R < inj(S), p ∈ ½D = B(x₀,R/2), f(p) > 0. By compactness c_gR² ≤ Area(B(x,R')) for R/16 ≤ R' ≤ R, and Area(D) ≤ C_gR². Put C_* = max(200, 5·inj(S)/r₀).

(a) *R ≤ C_*λ^{−1/2}.* If f > 0 on B(p,R/8) ⊂ D, then ratio(f,D) ≥ c_g. Otherwise there is y ∈ B(p,R/8) with f(y) = 0. Let s = min(R/4, r₀, λ^{−1/2}/6). Then s ≥ c_gR, B(y,s/2) ⊂ B(x₀,3R/4) ⊂ D, and
(5.4) gives ratio(f,D) ≥ c_gs²/(C_gR² log λ) ≥ c_g/log λ.

(b) *R > C_*λ^{−1/2}.* Then λ^{−1/2} < inj(S)/C_* ≤ r₀/5, so (5.2) applies. Take a maximal set x₁,…,x_J in B(x₀,R/2) with mutual distances ≥ 30λ^{−1/2}. The balls B(x_j,30λ^{−1/2}) cover B(x₀,R/2), so
J ≥ c_gR²λ. By (5.2) and (5.1) there are zeros y_j of f with d_g(x_j,y_j) ≤ 10λ^{−1/2}. With s = λ^{−1/2}/6 the balls B(y_j,s/2) are disjoint and contained in D (since 11λ^{−1/2} < R/2). By (5.4)
Area({f>0} ∩ D) ≥ J·c_gs²/log λ ≥ c_gR²/log λ.

In both cases ratio(f,D) ≥ a/log λ with a = a(g) > 0. ∎ **A2 is VALID** (the conjecture of NPS on the N081 sheet). In case (b) the hypothesis {f>0} ∩ ½D ≠ ∅ is not used.

## 6. Proof of A3

**6.0 Rescaling.** Fix κ = 1/100 and H = 500. For x ∈ S put F(z) = f(ψ_x(κλ^{−1/2}z)), |z| < 8r₀κ^{−1}λ^{1/2}. Then ΔF + qF = 0 with |q| ≤ 4κ², and 16²·4κ² = 0.1024 < 1/8; so
Lemma 1.1 applies on every disc of radius ≤ 16 contained in the domain. If 5λ^{−1/2} ≤ r₀, then by (5.2) every closed disc of radius H = 5/κ centred in {|z| ≤ 2r₀κ^{−1}λ^{1/2}} contains
a zero of F.

**Proposition 6.1.** *There are absolute constants 𝓛₀, b₁ > 0 and a number λ₁ = λ₁(g) such that for λ ≥ λ₁, x ∈ S and 𝓛₀ ≤ 𝓛 ≤ log λ:*

 |{|z| < 𝓛 : F(z) > 0}| ≥ b₁ 𝓛² · log 𝓛/log λ.

λ₁ is chosen so that for λ ≥ λ₁: κλ^{−1/2}log λ ≤ r₀/2, 10λ^{−1/2} ≤ r₀, 4a₁√λ ≤ λ (a₁ from (5.3)), log λ ≥ 𝓛₀. Then all points used below, including the centre z₀ of Step 1
(|κλ^{−1/2}z₀| ≤ κλ^{−1/2}(𝓛/2+H) ≤ r₀/4 + r₀/2), correspond to chart points of modulus < r₀, where (5.0)–(5.2) apply, and all discs below lie in the chart.

*Proof.* E = {F > 0}, δ := |E ∩ D_𝓛|/(π𝓛²). Then δ > 0: F has a zero in D_𝓛 if 𝓛 > H, and F ≤ 0 near a zero is impossible (ΔF = −qF ≥ 0 where F ≤ 0, strong maximum principle and unique continuation).
Order of the constants: C₄, C₅, c₂, then c₃, c₅, then δ₀ small, then 𝓛₀ large, b₁ = min(δ₀, c₅/4); all absolute. Let δ₀ be a small absolute constant, fixed below. If δ ≥ δ₀ there is nothing to prove (log 𝓛 ≤ log λ, b₁ ≤ δ₀). Let δ < δ₀.

*Step 1 (a good centre).* Let P be the set of z ∈ D_{𝓛/2} with |E ∩ D_𝓛 ∩ 𝔻(z,r)| > 100δπr² for some r > 0. P is open. By the Vitali covering lemma (finite version, constant 3, applied to
compact subsets of P) |P| ≤ 9|E ∩ D_𝓛|/(100δ) = 0.09π𝓛² < |D_{𝓛/2}| = 0.25π𝓛².
Take z₀' ∈ D_{𝓛/2}∖P and a zero z₀ of F with |z₀−z₀'| ≤ H. If 𝓛 > 4H and 0 < r ≤ 𝓛/4, then 𝔻(z₀,r) ⊂ D_𝓛 ∩ 𝔻(z₀',r+H), so |E ∩ 𝔻(z₀,r)| ≤ 100πδ(r+H)². Translate the coordinate so that z₀ = 0.
From now on D_r is centred at this zero: F(0) = 0 and

 (6.1) |E ∩ D_r| ≤ C₄δ(1+r)² for 0 < r ≤ 𝓛/4, C₄ = 100πH².

*Step 2 (growth increments).* Let r_k = 2k, M(r) = max_{\bar D_r}|F| (> 0 for r > 0 by unique continuation), and

 B_k = log( M(r_{k+1})/M(r_k) ) ≥ 0, ε_k = |E ∩ {r_k−16 < |z| < r_k+16}|, k ≥ 1.

**Lemma 6.2.** *There is an absolute C₅ ≥ 1 such that if k ≥ 1, 2k+20 ≤ 𝓛/4 and B_k ≥ C₅, then ε_k > 0 and there is j ∈ {k+1,…,k+7} with log B_j ≥ log B_k + 1/(C₅ε_k) − C₅.*

*Proof.* Since B_k > 0 there is z₁ with r_k < |z₁| ≤ r_{k+1} and |F(z₁)| = M(r_{k+1}). Let z₂ = (r_k−1)z₁/|z₁|. Then 𝔻(z₂,1) ⊂ D_{r_k} and |z₁−z₂| ≤ 3. Let φ, u = F/φ, w = u+iv be as in Lemma 1.1 on 𝔻(z₁,16).

(α) *𝒩(𝔻(z₁,8)) ≥ cB_k.* If C₅ is large then |u(z₁)| ≥ (31/32)M(r_{k+1}) > (31/30)M(r_k) ≥ sup_{𝔻(z₂,1)}|u|; so w is not constant. By Lemma 2.4 in 𝔻(z₂,1), |w−iv(z₂)| ≤ CM(r_k) on \bar𝔻(z₂,1/2). Let
p = max(1,𝒩(𝔻(z₁,8))). By Lemma 2.2 (disc 𝔻(z₁,8), small disc 𝔻(z₂,1/2), τ = 1/16, level c = v(z₂)), (31/32)M(r_{k+1}) ≤ |u(z₁)| ≤ |w(z₁)−iv(z₂)| ≤ e^{Cp}·CM(r_k). So B_k ≤ C'p. If C₅ ≥ 2C' then p ≥ 2,
hence p = 𝒩(𝔻(z₁,8)) ≥ B_k/C'.

(β) *Growth of the valence.* 𝔻(z₁,12) ⊂ {r_k−16 < |z| < r_k+16}. Lemma 4.1 (centre z₁, R₀ = 16, r = 8, l = 4) gives ε_k > 0 and 𝒩(𝔻(z₁,12)) ≥ 2^{16c₁/ε_k − 1}𝒩(𝔻(z₁,8)) ≥ c·2^{16c₁/ε_k}B_k.

(γ) *Back to growth.* Lemma 2.3 (centre z₁, R = 14, small disc 𝔻(z₁,1), τ = 1/14), with sup_{𝔻(z₁,1)}|u| ≥ |u(z₁)| ≥ (31/32)M(r_{k+1}) and sup_{𝔻(z₁,14)}|u| ≤ (31/30)M(r_{k+1}+14), r_{k+1}+14 = r_{k+8}, gives
𝒩(𝔻(z₁,12)) ≤ C(2 + log(M(r_{k+8})/M(r_{k+1}))) = C(2 + B_{k+1}+…+B_{k+7}).

So B_{k+1}+…+B_{k+7} ≥ X−2 with X = c·2^{16c₁/ε_k}B_k, and X ≥ 4 if C₅ is large; the largest of the seven terms is ≥ X/14. Take logarithms. ∎

*Step 3 (start).* Let w be the map of Lemma 1.1 on D_{16}; it is nonconstant as F(0) = 0, and 𝒩(D_1) ≥ 1. Lemma 4.1 (r = l = 1) and (6.1) give 𝒩(D_2) ≥ 2^{c₁/(9C₄δ)−1}; Lemma 2.3 (R = 8, τ = 1/4, z₁ = z₀ = 0) gives
𝒩(D_2) ≤ 𝒩(D_6) ≤ C(2+log(M(8)/M(2))) = C(2+B₁+B₂+B₃). So if δ₀ is small, there is k₀ ∈ {1,2,3} with log B_{k₀} ≥ c₂/δ, c₂ > 0 absolute.

*Step 4 (chain).* Let c₃ = c₂/(2C₅) and I = ⌊min(𝓛/200, c₃/δ)⌋; I ≥ 1 if 𝓛₀ ≥ 200 and δ₀ ≤ c₃. Applying Lemma 6.2 repeatedly we get k₀ < k₁ < … < k_I with k_i ≤ 3+7i and

 (6.2) log B_{k_i} ≥ c₂/δ − C₅i + Σ_{i'<i} 1/(C₅ε_{k_{i'}}), 0 ≤ i ≤ I.

Indeed, for i ≤ I the right side is ≥ c₂/δ − C₅c₃/δ = c₂/(2δ) ≥ log C₅ if δ₀ is small, and for i < I we have 2k_i+20 ≤ 26+14𝓛/200 ≤ 𝓛/4 if 𝓛₀ ≥ 200; so the lemma can be applied to k_i for every i < I.

*Step 5 (the logarithmic gain).* Let s ≥ 0 be an integer with 2^{s+1} ≤ I and 𝒥_s = {i : 2^s ≤ i < 2^{s+1}}. For i ∈ 𝒥_s, r_{k_i}+16 ≤ 2(3+14·2^s)+16 ≤ 50·2^s ≤ 25I ≤ 𝓛/8. The k_i are distinct and a point z lies in at most 17 of the
annuli {r_k−16 < |z| < r_k+16}, r_k = 2k. So by (6.1) Σ_{i∈𝒥_s}ε_{k_i} ≤ 17|E ∩ D_{50·2^s}| ≤ Cδ4^s, and by Cauchy–Schwarz Σ_{i∈𝒥_s}1/ε_{k_i} ≥ (2^s)²/(Cδ4^s) = c/δ. There are ⌊log₂I⌋ such s. With (6.2),

 (6.3) log B_{k_I} ≥ c₂/(2δ) + (c/δ)⌊log₂I⌋ ≥ (c₅/δ)(1+log I), c₅ > 0 absolute.

*Step 6 (upper bound).* Let k = k_I; r_{k+1} ≤ 2r_k. Let y₀ ∈ S be the point with coordinate z₀. By (5.0), M(r_{k+1}) ≤ max|f| over \bar B(y₀, 2κλ^{−1/2}r_{k+1}) and M(r_k) ≥ max|f| over \bar B(y₀, κλ^{−1/2}r_k/3); the quotient of the radii is ≤ 12 < 2⁴, so
(5.3) gives B_k ≤ 4a₁√λ ≤ λ (all radii are < r₀ < inj(S)). With (6.3): δ ≥ c₅(1+log I)/log λ.

*Step 7 (conclusion).* If δ ≥ (log λ)^{−1/2}, then δ ≥ (log λ)^{1/2}/log λ ≥ log log λ/log λ ≥ log 𝓛/log λ. If δ < (log λ)^{−1/2}, then c₃/δ ≥ c₃(log λ)^{1/2} ≥ c₃𝓛^{1/2}, so I ≥ c𝓛^{1/2} and
1+log I ≥ ½log 𝓛 − C ≥ ¼log 𝓛 if 𝓛₀ is large. In both cases δ ≥ b₁log 𝓛/log λ. ∎

**Proof of A3.** Let λ ≥ λ₀ := max(λ₁,3), D = B(x₀,R), λ^{−1/2} ≤ R < inj(S), L = R√λ ≥ 1, {f>0} ∩ ½D ≠ ∅.

(a) *L ≤ 𝓛₀.* By A2 ratio(f,D) ≥ a/log λ ≥ \frac{a}{1+log 𝓛₀}·\frac{1+log min(L,log λ)}{log λ}.

(b) *L > 𝓛₀.* Let 𝓛 = min(L,log λ) ≥ 𝓛₀ and R' = 2κ𝓛λ^{−1/2} ≤ R/50. By (5.0), ψ_x({|z| < κλ^{−1/2}𝓛}) ⊂ B(x,R'), so Proposition 6.1 gives for every x ∈ S
Area_g({f>0} ∩ B(x,R')) ≥ ¼κ²λ^{−1}·b₁𝓛² log 𝓛/log λ = (b₁/16)R'² log 𝓛/log λ. Take a maximal set of points of B(x₀,R/2) with mutual distances ≥ 2R'; it has at least c_g(R/R')² elements and the balls of radius R' around them are disjoint and
contained in D. Summing, ratio(f,D) ≥ c_g log 𝓛/log λ ≥ (b/log λ)(1+log min(L,log λ)), because 𝓛 ≥ 𝓛₀ ≥ e. ∎ **A3 is VALID.** (In case (b) the hypothesis {f>0} ∩ ½D ≠ ∅ is automatic and not used.)

*Remark (why the gain is only logarithmic, and where the two scales come from).* The chain gains 1/ε_k per step, and ε_k ≈ δk; Σ_{k≤L}1/(δk) = (log L)/δ. Each step loses a constant, L in total, which is harmless exactly while L ≲ log λ; this is the reason for
min(R√λ, log λ). The density of zeros at the wavelength scale is used twice: to choose a centre at which *all* concentric discs have small positivity ratio, and to have F = 0 there. For harmonic functions there is no such gain (one half-strip of width δL in a disc of radius L).

## 7. Proof of A4

**(i)** Let f_i(x_i) = 0, D_i = B(x_i,r_i), r_i < inj(S). First, {f_i > 0} ∩ ½D_i ≠ ∅: otherwise F = f_i∘ψ_{x_i} ≤ 0 near 0, ΔF = −λ_ie^{2ω}F ≥ 0 and F(0) = 0, so F ≡ 0 near 0 by the strong maximum principle and f_i ≡ 0 by unique continuation, which is
excluded. Suppose r_i√λ_i is unbounded; pass to a subsequence with r_i√λ_i → ∞ (and λ_i ≥ λ₀, r_i√λ_i ≥ 1). A3 gives C/log λ_i ≥ (b/log λ_i)(1+log min(r_i√λ_i, log λ_i)), i.e. min(r_i√λ_i, log λ_i) ≤ e^{C/b−1}. The left side tends to ∞: contradiction. ∎

**(ii)** On the round sphere inj(𝕊²) = π, so radii r_i ∈ (0,π) are allowed in (i). *Only if:* this is (i). *If:* let λ_i = n_i(n_i+1), n_i ≥ 1, n_i → ∞, and sup_i r_i√λ_i < c < ∞ with c ≥ 1. Then r_i < c/n_i. What I use from the N083 sheet is item (D), verbatim:
"Let k ≥ 1 and 0 < c < j_{k,1}. There is n₀(k,c) such that for every n ≥ n₀(k,c) and every r ∈ (0,c/n] there is u ∈ ℋ_n, depending on n and r, with u ≢ 0, u(𝐧) = 0 and ratio(u,B(𝐧,r)) ≤ 4.04k/log n ≤ 8.1k/log λ_n". Choose k with j_{k,1} > c (possible
since j_{k,1} → ∞). For n_i ≥ n₀(k,c) let f_i be the u of (D) for n = n_i, r = r_i; D_i = B(𝐧,r_i). For the finitely many i with n_i < n₀(k,c) let f_i ∈ ℋ_{n_i} be any nonzero harmonic with f_i(𝐧) = 0 (dim ℋ_n = 2n+1 ≥ 2); then ratio ≤ 1. With
C = max(8.1k, max{log λ_i : n_i < n₀(k,c)}) we get ratio(f_i,D_i) ≤ C/log λ_i for all i. ∎ **A4 is VALID** (the "if" part is conditional only on the verified item (D), which the brief allows).

So the answer to N083(a) is: the slowest admissible decay is r_i ≍ λ_i^{−1/2}, in the precise sense "admissible ⟺ sup r_i√λ_i < ∞". (Condition n_i ≥ 1 is needed because ℋ_0 has no nonzero function with a zero.)

## 8. A5: literature check (Dec 21, 2026)

**Verdict: no source was found that implies A1 (beyond harmonic functions), A2, A3 or A4. New as far as I can tell.**

*Read directly.*
- **NPS**, arXiv:math/0402412v2 (numbering of v2). Theorem 1.4: ratio ≥ a/(log λ·√(log log λ)); footnote 2 (p. 3): a/log λ only for radii < (λ log log λ)^{−1/2}; Theorem 1.5: sharpness of the order 1/log λ; Theorem 2.2: Area{u>0} ≥ c₀/log β*(𝔻,u) for harmonic u;
 Theorem 3.2: the Schrödinger form with the extra factor (log log β*)^{−1/2}. §7.1 states that a bi-Lipschitz factorization would remove the double logarithm, §7.2 asks N083. So NPS contain A1 for q ≡ 0 (up to the localization) and A2 on microscopic scales, and nothing of A3–A4.
- **Logunov–Malinnikova**, arXiv:1908.01639, §1 and §3.7: the result of NPS is quoted in the weaker form H²({φ_λ>0}∩B_r(x))/H²({φ_λ<0}∩B_r(x)) < C log λ log log λ, with the comment "The extra factor of log log λ is the price payed for using quasiconformal mappings." No improvement.
- **Muirhead–Wigman**, arXiv:2604.22567 (v2, May 2026), §1.1, (1.4): the NPS bound is quoted and called "sharp up to the factor √(log log λ_j)"; so the authors regard the removal as open. They also quote unpublished work of Logunov and Nazarov ("to appear") on quasi-symmetry at a *fixed* radius on smooth closed surfaces;
 that is stronger than A3 at fixed radius but says nothing at radii tending to 0. Their Proposition 5.4 (sign barriers) concerns a fixed amount of asymmetry, not 1/log λ, and is compatible with A3–A4.
- **Z. Wang**, arXiv:2609.11444v2 (Sept 2026, unrefereed): |{u>0} ∩ ½B| ≥ c_n(log(1+N))^{1−n} for harmonic functions in ℝⁿ, n ≥ 3 (question of NPS §7.4). The paper says "No result for general variable-coefficient equations is asserted here." It does not imply A1 or A2; even for constant q > 0, the lift F(x)cosh(√q t)
 to ℝ³ gives only (log N)^{−2}.
- **Donnelly–Fefferman** (Invent. Math. 93 (1988)) is used only through the doubling estimate (5.3), in the form (1.6)/Theorem 4.1 of NPS.

*Citing works.* A citation index lists 62 records citing NPS (duplicates included; the OpenAlex record shows 57 citing works, but its list could not be downloaded today because of rate limits). I went through all titles and searched the texts of the ones that could be relevant:
math/0703663, 0806.3327, 1408.7101, 1510.02376, 1602.07110, 1608.05344, 2006.11644, 2008.00677, 2103.11633, 2109.00710, 2109.06531, 2205.14493, 2507.04928, 2604.22567, 2606.17097, 2609.11444, 2611.25952, 2611.37608. None improves Theorem 1.4 or 3.2 or treats §7.2.
Closest in topic: Mangoubi, *Local asymmetry and the inner radius of nodal domains* (Comm. PDE 33 (2008)) — dimension n ≥ 3, power loss; Chanillo–Logunov–Malinnikova–Mangoubi (arXiv:2008.00677) — single components, power loss.
*Searches.* 18 arXiv queries (local asymmetry / quasi-symmetry / positivity set / sign distribution / doubling index / quasiregular, combined with eigenfunctions or nodal; author queries) and 5 web searches: nothing further. This is a one-hour search; a longer one is advisable before any claim of priority.

*Which ingredients are known.*
- Known: the factorization F = φ·(U∘h) and w = u+iv (NPS Lemmas 3.3, 3.4, after Nadirashvili); Mori's theorem; the doubling estimate; density of nodal sets (Brüning; (5.2) is the standard argument); reduction of large discs to small ones (NPS §5); item (D) of the N083 sheet.
- Known in substance: Lemma 2.1 (averaged Jensen formula = the idea of Cartan's identity; growth of p-valent functions, cf. Hayman, *Multivalent functions*), Lemmas 2.3–2.5; analytic continuation of inverse branches along rays (Gross' star theorem); the length–area method.
- The plan "complexity doubles between consecutive radii unless {u>0} has area ≳ (step)² in the annulus" is that of NPS Theorem 2.3/Lemma 2.6 for harmonic functions, where complexity is the maximal increment of arg f over arcs and the area bound comes from a *pointwise* bound for |∇arg f|. That pointwise bound is not available for
 quasiregular maps in the original coordinates.
- New as far as I can tell: (1) valence on the imaginary axis as the monotone, conformally natural complexity; (2) the channel argument of Lemma 3.1 (ν disjoint stars, each crossing the annulus with variation of log|w| at most Cν), which replaces the pointwise bound and works for quasiregular maps with no loss in the order; hence Theorem 4.2 for all planar
 divergence-form equations; (3) the chain of growth increments with the gain Σ1/ε_k and the resulting factor log(R√λ) in A3; (4) A4.

## 9. Corrections and remarks on the statements

1. **No correction to A1–A4 is needed**; I proved them as stated. In A1, the hypothesis ‖q‖_∞ ≤ 1/8 is used only to get φ with ½ < φ² < 2, so any bound that gives a positive solution bounded above and below would do.
2. A3 holds with λ₀ = 3 after decreasing b: for 3 ≤ λ < λ₀, A2 gives it, because 0 ≤ log min(R√λ, log λ) ≤ log log λ₀.
3. In A4(ii) one needs n_i ≥ 1, and item (D) covers all but finitely many i; the rest is absorbed in C.
4. A3 is not claimed to be sharp in R. At radius c/n on 𝕊² the available upper bound is 8.1k(c)/log λ with k(c) ≍ c (item (D)), the lower bound of A3 is ≍ (1+log c)/log λ. The gap between log c and c does not affect A4.
5. N082 (bi-Lipschitz factorization) is not needed for N081.
6. Dependence on unrefereed or project-internal material: only item (D) of the N083 sheet, and only for the "if" half of A4(ii). A1–A3 and A4(i) use published classical results only: (Q1)–(Q4), isothermal coordinates, unique continuation, (5.3).
7. Comparison with the original written proof: not made (its files are forbidden to me).

## 10. Numerics (evidence only, not used in the proofs)

Code in `code_blind_A/` (one core, about one minute).
- `star_channels.py`: random polynomials W of degree 6, 12, 24; the channels of Lemma 3.1 are the basins of the Newton flow z' = −W/W' (along it arg W is constant and |W| decreases) of the zeros in B_r, r = 1/2, intersected with {Re W>0}. In 96 random cases the smallest value of area(g_i ∩ A)·p/ρ² over all zeros, p = valence
 in B_{r+5ρ}, was 10.1 (medians 31–102); so no sign of a channel thinner than cρ²/p. These cases are generic, not extremal. Basins are computed in the whole plane, so they contain the channels of the proof.
- `growth_valence.py`: max over real c₀ of log(max_{|z|≤3/4}|W−ic₀|/max_{|z|≤1/4}|W−ic₀|), divided by the valence in 𝔻, for five families of polynomials of degree 3–40: at most 1.47 (it equals log 3 ≈ 1.10 for monomials plus constants), in agreement with Lemma 2.1.
