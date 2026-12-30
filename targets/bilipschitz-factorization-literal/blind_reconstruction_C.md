Curated by Paata Ivanisvili

# N082, literal question: blind reconstruction (Statements 1 and 1')

Level: 1 (only `blind_statements_C.md` read). Started: see `n082_lit_blind_started.txt`.

## Status table

| Claim | Verdict |
|---|---|
| Statement 1 | PROVED as formulated (level 1), Sections 1–9 |
| Statement 1' | PROVED (corollary of Statement 1), with L = 1+C‖q‖ |

## Main idea (found on level 1; full proof written below lemma by lemma)

Claim: Statement 1 is TRUE. Plan of my proof.
1. Nodal domains Ω of F are simply connected (a global positive solution φ₀ exists). Let R be the conformal
 radius of Ω. Then |∇R| ≤ 4 and Δ log R = −4/R², so R^{1/8} is a strict positive supersolution:
 Δ R^{1/8} ≤ −(1/4) R^{1/8−2}. This is the only place where the topology enters.
2. Do NOT use one global multiplier φ₀. In each nodal domain use a multiplier 1+ψ with ψ = 0 on ∂Ω:
 P = (1+ψ)F, ΔP = div(βψ∇F), i.e.
 Δψ + (2−β)∇log F·∇ψ − [∇β·∇log F + (1−β)q]ψ = q in Ω, ψ = 0 on ∂Ω.
 If β ≡ 2 this is Δψ+qψ = q, i.e. φ = 1−ψ solves the equation in Ω with φ = 1 on ∂Ω. The cutoff β (0 near the
 critical points of F inside Ω, 2 where |∇F| ≥ δ₀F/R, logarithmic transition) makes all lower order
 coefficients scale-invariantly small, so R^{1/8} is still a barrier: |ψ| ≤ C‖q‖R^{1/8}.
3. P and E = βψ∇F are continuous across the nodal set (ψ = 0 there), so P + i P̃ is quasiregular in 𝔻
 with Beltrami coefficient μ, |μ| ≤ C‖q‖R^{1/8}, and μ is Hölder continuous with ‖μ‖_{C^{1/8}(ℂ)} ≤ C‖q‖
 (it vanishes on the nodal set and on ∂𝔻). Hence h ∈ C^{1,1/8}, ‖Dh−I‖ ≤ C‖q‖, F = (1+ψ)^{-1} Re(W∘h).

## 0. Notation, order of constants, quoted facts

ε := ‖q‖ ≤ ε₀. C, C₁, … are absolute constants. f_z = ½(f_x − i f_y), |∇f| = 2|f_z| for real f. α := 1/8.
Γ := {z∈𝔻 : F(z)=0}. "Nodal domain" = connected component of 𝔻∖Γ.
Order of constants: first ε₁ (Lemmas 1, 2, 5 hold for ε ≤ ε₁, with absolute C, C₁), then δ₀ = 1/100, then
δ₁ ∈ (0,δ₀) (depends only on C₁), then ε₀ ≤ min(ε₁, δ₁) (depends only on δ₁, the previous constants and the
smallness constant η₀(1/8) of Lemma 10, which does not depend on anything else).

Quoted facts. [GT] = Gilbarg–Trudinger, *Elliptic PDE of second order*, 2nd ed.: Thm 8.20 (Harnack),
Thm 8.33/8.34 (global C^{1,α} estimate and solvability, divergence form), Thm 9.1 (maximum principle for W^{2,n}
solutions, zero order coefficient ≤ 0), Thm 9.11 (interior W^{2,p} estimate), Thm 9.15 (W^{2,p} Dirichlet problem,
zero order coefficient ≤ 0). [P] = Pommerenke, *Boundary behaviour of conformal maps*, Prop. 1.2:
|(1−|ζ|²)Φ''/Φ' − 2ζ̄| ≤ 4 for univalent Φ in 𝔻, and Cor. 1.4 (Koebe ¼ theorem). The boundedness of the Beurling
transform on compactly supported C^α functions (Vekua, *Generalized analytic functions*, Ch. I §8; it is also the C^{2,α}
estimate for the logarithmic potential, [GT, Lemma 4.4], since 𝓑ν = 4∂_z²(N∗ν), N = (1/2π)log|z|).

## 1. The global multiplier φ₀ and the holomorphic function g

**Lemma 1.** For ε ≤ ε₁ there is φ₀ ∈ W^{2,p}(𝔻) (all p<∞), φ₀ ∈ C¹(closed disc), with Δφ₀+qφ₀ = 0 in 𝔻,
|φ₀−1| ≤ Cε, |∇φ₀| ≤ Cε in 𝔻; in particular ½ ≤ φ₀ ≤ 2.
*Proof.* Let 𝒢p be the solution of Δv = −p in 𝔻, v = 0 on ∂𝔻. ‖𝒢p‖_{C¹} ≤ C_p‖𝒢p‖_{W^{2,4}} ≤ C‖p‖_∞.
So φ₀ = Σ_{k≥0} (𝒢q)^k 1 converges in C¹ if Cε₁ ≤ ½, and φ₀ = 1+𝒢(qφ₀). ∎

Put f := F/φ₀ ∈ W^{2,p}_loc. Then div(φ₀²∇f) = div(φ₀∇F − F∇φ₀) = −qφ₀F + qFφ₀ = 0. (1.1)

**Lemma 2.** There are s ∈ C(closed disc), |s| ≤ Cε, and a holomorphic g in 𝔻 with φ₀ f_z = e^{s} g. If Γ ≠ ∅ then
g ≢ 0.
*Proof.* Φ := φ₀f_z ∈ W^{1,p}_loc. (1.1) says φ₀Δf+2∇φ₀·∇f = 0, i.e. φ₀f_{z z̄} = −(φ₀)_z f_{z̄} − (φ₀)_{z̄} f_z. Hence
Φ_{z̄} = (φ₀)_{z̄}f_z + φ₀f_{z z̄} = −(φ₀)_z f_{z̄} = −((φ₀)_z/φ₀)·conj(Φ) (f is real). Let a := −((φ₀)_z/φ₀)·conj(Φ)/Φ where
Φ ≠ 0, a := 0 elsewhere; |a| ≤ Cε and Φ_{z̄} = aΦ a.e. Let s be the Cauchy transform of a·1_𝔻; it is continuous,
s_{z̄} = a in 𝔻, |s| ≤ 2‖a‖_∞. Then (e^{−s}Φ)_{z̄} = 0, so g := e^{−s}Φ is holomorphic (Weyl). If g ≡ 0 then f is
constant, and Γ ≠ ∅ would give F ≡ 0, which is excluded. ∎

Consequence: |∇f| = 2|f_z| = 2e^{Re s}|g|/φ₀, so |g| ≤ |∇f| ≤ 3|g| for ε ≤ ε₁. (1.2)


## 2. The nodal set and the nodal domains

**Lemma 3.** (a) Every nodal domain Ω is simply connected. (b) Γ has area 0 and for every compact K ⊂ 𝔻 the length
H¹(Γ∩K) is finite.
*Proof.* (a) Otherwise there is a Jordan polygon γ ⊂ Ω whose interior D' (D' ⊂ 𝔻) contains a point z₁ ∉ Ω. Let F > 0 on
Ω (else replace F by −F). f = F/φ₀ solves the uniformly elliptic equation (1.1) near the closure of D', so by the
minimum principle f ≥ min_γ f > 0 in D'. Hence closure(D') is a connected subset of 𝔻∖Γ which meets Ω, so it lies in
Ω. This contradicts z₁ ∉ Ω.
(b) Let z₀ ∈ Γ. By Lemma 2, g ≢ 0, so g(z) = (z−z₀)^{n−1}g₁(z) with n ≥ 1, g₁(z₀) ≠ 0, and with A := e^{s(z₀)}g₁(z₀)/φ₀(z₀) ≠ 0
 f_z(z) = A(z−z₀)^{n−1} + o(|z−z₀|^{n−1}), f(z) = 2Re∫_{z₀}^z f_z dz = Re((2A/n)(z−z₀)^n) + o(|z−z₀|^n).
Write z = z₀+re^{iθ}, A = |A|e^{iθ₀}. Then, uniformly in θ as r → 0,
 r^{−n}f = (2|A|/n)cos(nθ+θ₀) + o(1), r^{−n}∂_θ f = −2|A|sin(nθ+θ₀) + o(1), r^{1−n}∂_r f = 2|A|cos(nθ+θ₀) + o(1).
So for 0 < r < r₀(z₀) the function f has exactly 2n zeros on |z−z₀| = r, each is simple in θ and lies o(1)-close to one
of the 2n fixed directions. By the implicit function theorem Γ∩{0<|z−z₀|<r₀} is the union of 2n C¹ curves θ = θ_j(r)
with rθ_j'(r) = −r∂_r f/∂_θ f = o(1). Their length is ∫√(1+(rθ_j')²)dr < ∞. A compactness argument gives (b). ∎

## 3. The barrier

For a nodal domain Ω let Φ: 𝔻 → Ω be a Riemann map, R(Φ(ζ)) := |Φ'(ζ)|(1−|ζ|²) the conformal radius (independent of the
choice of Φ), d(z) := dist(z,∂Ω). (∂Ω is the boundary in ℂ, so d(z) ≤ 1−|z|.)

**Lemma 4.** R ∈ C^∞(Ω), d ≤ R ≤ 4d, R ≤ 1, |∇R| ≤ 4, Δlog R = −4/R², and with α = 1/8
 |∇R^α| ≤ ½R^{α−1}, ΔR^α ≤ −¼R^{α−2} in Ω.
*Proof.* d ≤ R ≤ 4d is Koebe's ¼ theorem and Schwarz' lemma; by Schwarz' lemma also R(z) ≤ R_𝔻(z) = 1−|z|² ≤ 1.
log R∘Φ = log|Φ'| + log(1−|ζ|²), the first term is harmonic and Δlog(1−|ζ|²) = −4/(1−|ζ|²)². Since
Δ(u∘Φ) = |Φ'|²(Δu)∘Φ, we get Δlog R = −4/R². Next,
 |Φ'|·|∇log R|∘Φ = 2|∂_ζ(log R∘Φ)| = |Φ''/Φ' − 2ζ̄/(1−|ζ|²)| ≤ 4/(1−|ζ|²) by [P, Prop. 1.2],
so |∇log R| ≤ 4/R, |∇R| ≤ 4 and |∇R^α| = αR^{α−1}|∇R| ≤ ½R^{α−1}. Finally
 ΔR^α = R^α(αΔlog R + α²|∇log R|²) ≤ R^{α−2}(−4α+16α²) = −¼R^{α−2}. ∎

## 4. Interior estimates and the cutoff β

Fix a nodal domain Ω. The construction below is unchanged if F is replaced by −F, so let F > 0, f > 0 in Ω.

**Lemma 5.** Let z ∈ Ω, d = d(z), A = f(z). Then for ε ≤ ε₁
 C^{-1}A ≤ f ≤ CA and |g| ≤ CA/d on D(z,d/2); |g'| ≤ CA/d² on D(z,d/4);
 |∇F| ≤ CA/d on D(z,d/2) and |∇F(ζ)−∇F(ζ')| ≤ C(A/d)(|ζ−ζ'|/d)^{1/2} for ζ,ζ' ∈ D(z,d/2).
*Proof.* f is a positive solution of (1.1) in D(z,d). Harnack's inequality [GT 8.20] on a chain of discs gives
C^{-1}A ≤ f ≤ CA on D(z,7d/8). Caccioppoli's inequality gives ∫_{D(z,3d/4)}|∇f|² ≤ Cd^{-2}∫_{D(z,7d/8)}f² ≤ CA². |g|² is subharmonic and
|g| ≤ |∇f|, so for ζ ∈ D(z,5d/8): |g(ζ)|² ≤ (C/d²)∫_{D(ζ,d/8)}|g|² ≤ CA²/d². Cauchy's estimate gives the bound for g'.
F = φ₀f satisfies 0 < F ≤ CA on D(z,7d/8) and |ΔF| = |qF| ≤ CA; the scaled interior W^{2,4} estimate [GT 9.11] and
W^{2,4} ⊂ C^{1,1/2} give the last two bounds (d ≤ 1). ∎

**Definition of β.** On Ω let T := R|g|/f (the scale-invariant size of ∇log f, up to factors 1…3). By Lemmas 4, 5 (used
at every point z with d ≤ R ≤ 4d) T is locally Lipschitz, T ≤ C and
 |∇T| ≤ |∇R||g|/f + R|g'|/f + R|g||∇f|/f² ≤ C₁/R a.e. (4.1)
For 0 < δ₁ < δ₀ = 1/100 let β := 2 min{1, max{0, log(T/δ₁)/log(δ₀/δ₁)}} (β := 0 where T = 0).
So β = 0 where T ≤ δ₁ (in particular near the critical points of f in Ω), β = 2 where T ≥ δ₀.

**Lemma 6.** Let b := (2−β)∇log F, c := ∇β·∇log F + (1−β)q, Lη := Δη + b·∇η − cη. One can choose δ₁ and then ε₀
(absolute) such that for ε ≤ ε₀: β is locally Lipschitz, |∇β| ≤ C/R, |b| ≤ C/R, |c| ≤ C/R², and
 L(R^α) ≤ −⅛R^{α−2} in Ω.
*Proof.* ∇log F = ∇log f + ∇log φ₀, so by (1.2) and Lemma 1
 |∇log F| ≤ 3T/R + Cε. (4.2)
b ≠ 0 only where T < δ₀; there |b| ≤ 2(3δ₀/R + Cε) ≤ (6δ₀+2Cε)/R (R ≤ 1).
∇β = 0 a.e. outside {δ₁<T<δ₀}; on this set |∇β| = 2|∇T|/(T log(δ₀/δ₁)) ≤ 2C₁/(RT log(δ₀/δ₁)), and by (4.2), if
Cε₀ ≤ δ₁, |∇log F| ≤ (3T+δ₁)/R ≤ 4T/R. The factor T cancels:
 |∇β·∇log F| ≤ 8C₁/(R² log(δ₀/δ₁)). (4.3)
Also |(1−β)q| ≤ ε ≤ ε/R². Hence, by Lemma 4,
 L(R^α) ≤ R^{α−2}[ −¼ + ½R|b| + R²|c| ] ≤ R^{α−2}[ −¼ + 3δ₀ + Cε + 8C₁/log(δ₀/δ₁) + ε ].
3δ₀ < 1/32. Choose δ₁ with 8C₁/log(δ₀/δ₁) ≤ 1/32 and then ε₀ with (C+1)ε₀ ≤ 1/32. The bracket is < −1/8. ∎

*Remark.* (4.3) is the reason for the logarithmic cutoff: near a critical point z₁ of f in Ω the set {δ₁<T<δ₀} is not
thin on the scale R in a pointwise sense, but |∇β||∇log F| is small because |∇T| ≤ C₁/R and |∇log F| ≈ T/R. No bound for
the number of critical points of F in a disc D(z,R(z)) is needed.

## 5. The multiplier in one nodal domain

**Lemma 7.** Let ε ≤ ε₀. There is ψ ∈ W^{2,p}_loc(Ω) (all p<∞) with Lψ = q a.e. in Ω and
 (5.1) |ψ| ≤ 8εR^α, (5.2) |∇ψ| ≤ CεR^{α−1},
 (5.3) |∇ψ(ζ)−∇ψ(ζ')| ≤ CεR(z)^{α−1}(|ζ−ζ'|/R(z))^{1/2} for z ∈ Ω and ζ,ζ' ∈ D(z,d(z)/4).
Moreover, with P := (1+ψ)F and E := βψ∇F we have ΔP = div E in Ω. (5.4)
*Proof.* Let Ω_n := Φ({|ζ|<1−1/n}); these are smooth domains, Ω_n ⋐ Ω, Ω_n ↑ Ω. On Ω_n put
 L̃η := R^{−α}L(R^αη) = Δη + (2α∇log R + b)·∇η + c̃η, c̃ := R^{−α}L(R^α) ≤ −⅛R^{−2} < 0 (Lemma 6).
The coefficients are bounded on Ω_n, so by [GT 9.15] there is η_n ∈ W^{2,p}(Ω_n)∩W^{1,p}_0(Ω_n) with L̃η_n = qR^{−α}.
For the constant K = 8ε: L̃(±η_n−K) = ±qR^{−α} − Kc̃ ≥ −εR^{−α} + εR^{−2} ≥ 0 because R ≤ 1. Since ±η_n−K ≤ 0 on ∂Ω_n and
c̃ ≤ 0, the maximum principle [GT 9.1] gives |η_n| ≤ 8ε. So ψ_n := R^αη_n solves Lψ_n = q in Ω_n, |ψ_n| ≤ 8εR^α.
Fix z ∈ Ω and n with D(z,d/2) ⊂ Ω_n, d = d(z). On D(z,d/2) all values of R are comparable to R(z) and d ≤ R ≤ 4d. The
rescaled function ψ̂(ξ) = ψ_n(z+dξ/2), |ξ|<1, solves Δψ̂ + b̂·∇ψ̂ − ĉψ̂ = d²q̂/4 with |b̂|,|ĉ| ≤ C (Lemma 6), so by [GT 9.11]
 ‖ψ̂‖_{C^{1,1/2}(|ξ|≤1/2)} ≤ C‖ψ̂‖_{W^{2,4}(|ξ|≤1/2)} ≤ C(sup|ψ̂| + d²ε) ≤ CεR(z)^α.
This gives (5.2), (5.3) for ψ_n with C independent of n, and local W^{2,p} bounds for every p. A subsequence converges
in C¹_loc(Ω) and weakly in W^{2,p}_loc(Ω) to a solution ψ with the same bounds.
(5.4): βψ∇F ∈ W^{1,p}_loc, and with ΔF = −qF, a.e. in Ω,
 ΔP − div E = −q(1+ψ)F + 2∇ψ·∇F + FΔψ − ψ∇β·∇F − β∇ψ·∇F + βψqF
 = F·[ Δψ + (2−β)∇log F·∇ψ − (∇β·∇log F + (1−β)q)ψ − q ] = F·(Lψ − q) = 0. ∎

*Remark.* If β ≡ 2, then L = Δ+q and φ = 1−ψ is the solution of Δφ+qφ = 0 in Ω with φ = 1 on ∂Ω.

## 6. Gluing across the nodal set

Define R, d, β, ψ in every nodal domain as above; put ψ := 0 and E := 0 on Γ, E := βψ∇F in 𝔻∖Γ, v := ψF, P := (1+ψ)F = F+v.

**Lemma 8.** ψ, E ∈ C(𝔻), v ∈ C¹(𝔻), v = 0 and ∇v = 0 on Γ, and ΔP = div E in 𝔻 in the sense of distributions.
*Proof.* Let z₀ ∈ Γ, z ∈ Ω (a nodal domain), |z−z₀| < ¼(1−|z₀|), B := sup of |∇F| over D(z₀,½(1−|z₀|)). The segment [z,z₀]
meets ∂Ω, so d(z) ≤ |z−z₀|. Let z' ∈ ∂Ω with |z−z'| = d(z). Then |z'−z₀| ≤ 2|z−z₀| < 1−|z₀|, so z' ∈ 𝔻, hence z' ∈ Γ, F(z') = 0 and
|F(z)| ≤ B d(z) ≤ B R(z). By (5.1), (5.2) and R(z) ≤ 4d(z) ≤ 4|z−z₀|:
 |ψ(z)| + |E(z)| ≤ Cε(1+B)|z−z₀|^α, |v(z)| ≤ CεB|z−z₀|^{1+α}, |∇v(z)| ≤ |ψ||∇F| + |F||∇ψ| ≤ CεB R(z)^α ≤ CεB|z−z₀|^α.
Hence ψ, E are continuous at z₀, v is differentiable at z₀ with ∇v(z₀) = 0, and ∇v is continuous at z₀.
Let Y := ∇v − E ∈ C(𝔻). Y = 0 on Γ, and div Y = ΔP − ΔF − div E = qF in 𝔻∖Γ by (5.4). Claim: div Y = qF in 𝔻.
Let χ ∈ C_c^∞(𝔻), K = supp χ, H := H¹(Γ∩K)+1 (finite, Lemma 3). For small δ > 0 cover the compact set Γ∩K by finitely
many open discs D_j = D(z_j,r_j), z_j ∈ Γ∩K, r_j ≤ δ, Σr_j ≤ H. Let η := min_j min{1, max{0, |z−z_j|/r_j − 1}}. η is Lipschitz, η = 0 on ∪D_j,
η = 1 off ∪2D_j, |∇η| ≤ Σ_j r_j^{-1}1_{2D_j}, so ∫|∇η| ≤ 4πH, and area{η<1} ≤ 4πHδ. ηχ is an admissible test function in 𝔻∖Γ:
 ∫ηY·∇χ = −∫qFηχ − ∫χY·∇η, |∫χY·∇η| ≤ 4πH sup|χ|·sup{|Y(z)| : dist(z,Γ∩K) ≤ 2δ} → 0 (δ → 0),
because Y is uniformly continuous near K and Y = 0 on Γ. So ∫Y·∇χ = −∫qFχ, the claim. Therefore
ΔP − div E = ΔF + div Y = −qF+qF = 0 in 𝔻. ∎

*Remark (the point of the construction).* ∇ψ may jump, even blow up, at Γ, but only the products F∇ψ and ψ∇F enter, and
both vanish on Γ. So the nodal domains decouple, and each one can use its own multiplier with boundary value 1.

## 7. The Beltrami coefficient is globally Hölder continuous

From here on C may depend on δ₀, δ₁ (absolute). Put d := 0 on Γ∪(ℂ∖𝔻).

**Lemma 9.** (ε₀ small, depending on δ₁.) There are w = P+iP̃ ∈ C¹(𝔻) and μ: ℂ → ℂ with w_{z̄} = μw_z in 𝔻, μ = 0 on Γ∪(ℂ∖𝔻),
 |μ| ≤ Cε d^α and |μ(z)−μ(z')| ≤ Cε|z−z'|^α for all z,z' ∈ ℂ.
*Proof.* X := ∇P − E is continuous and divergence-free in 𝔻 (Lemma 8), so there is P̃ ∈ C¹(𝔻) with P̃_x = −X₂, P̃_y = X₁. Then
 w_{z̄} = ½(E₁+iE₂) = βψ·conj(F_z), w_z = 2P_z − ½(E₁−iE₂) = M := (2+(2−β)ψ)F_z + 2Fψ_z (on 𝔻∖Γ).
*Lower bound.* Let T(z) > δ₁/2 in a nodal domain (F>0, say). F_z = e^s g + f(φ₀)_z, |s|+|(φ₀)_z| ≤ Cε and f = R|g|/T ≤ 2|g|/δ₁; so for small ε₀
 |F_z| ≥ ½|g| = ½Tf/R ≥ (δ₁/8)F/R. (7.1)
By (5.2) |2Fψ_z| ≤ CεR^{α−1}F ≤ (Cε/δ₁)|F_z|, so for small ε₀ |M| ≥ |F_z| > 0. (7.2)
*Definition.* μ := βψ·conj(F_z)/M where β > 0 (there T > δ₁), μ := 0 elsewhere in ℂ. Where βψ = 0 and on Γ we have w_{z̄} = 0;
so w_{z̄} = μw_z in 𝔻. Moreover |μ| ≤ β|ψ| ≤ 16εR^α ≤ Cεd^α. (7.3)
*Hölder bound.* Let κ₀ := min{1/8, δ₁/(4C₁)}. Case 1: |z−z'| ≤ κ₀d(z), z ∈ Ω. Then z' ∈ Ω and, by (4.1), |T(z)−T(z')| ≤ 2C₁κ₀ ≤ δ₁/2.
If β(z) = β(z') = 0, then μ(z) = μ(z') = 0. Otherwise T > δ₁/2 at both points and μ = N/M at both points, N := βψ·conj(F_z).
Let R = R(z), A = F(z), τ = |z−z'|/R ≤ 1. By Lemmas 5, 6, 7 the quantities β, ψ, F, F_z, ψ_z are at both points bounded by
C, CεR^α, CA, CA/R, CεR^{α−1}, and their differences by the same bounds times τ^{1/2}. Hence
 |N| ≤ CεR^αA/R, |N(z)−N(z')| ≤ CεR^α(A/R)τ^{1/2}, |M(z)−M(z')| ≤ C(A/R)τ^{1/2}, |M(z)|,|M(z')| ≥ cA/R,
so |μ(z)−μ(z')| ≤ CεR^ατ^{1/2} ≤ CεR^ατ^α = Cε|z−z'|^α. The case |z−z'| ≤ κ₀d(z') is the same.
Case 2: d(z), d(z') < |z−z'|/κ₀. By (7.3) |μ(z)|+|μ(z')| ≤ Cε(d(z)^α+d(z')^α) ≤ Cε|z−z'|^α. ∎

## 8. A C¹ solution of the Beltrami equation on the disc

**Lemma 10.** Let μ ∈ C^α(ℂ), μ = 0 off 𝔻, η := sup|μ| + [μ]_α. If η ≤ η₀(α), there is a C¹ diffeomorphism h of the closed
disc onto itself with h(𝔻) = 𝔻, h(0) = 0, h_{z̄} = μh_z, ‖Dh−I‖ ≤ C_αη in 𝔻.
*Proof.* (i) Let 𝒞ν(z) = (1/π)∫ν(ζ)(z−ζ)^{-1}dA(ζ), 𝓑ν = ∂_z𝒞ν, and X = {ν∈C^α(ℂ): ν = 0 off 𝔻}. For ν ∈ X: 𝒞ν ∈ C^{1,α}(ℂ),
∂_{z̄}𝒞ν = ν, ‖𝓑ν‖_{C^α(ℂ)} ≤ C‖ν‖_{C^α} (classical). For small η₀ the map ν ↦ μ(1+𝓑ν) is a contraction of X; its fixed point has
‖ν‖_{C^α} ≤ Cη. h₁ := z+𝒞ν satisfies (h₁)_{z̄} = ν = μ(h₁)_z and ‖Dh₁−I‖_{C^α} ≤ Cη. So |h₁(z)−h₁(z')−(z−z')| ≤ Cη|z−z'| and h₁
is a C¹ diffeomorphism of ℂ onto ℂ.
(ii) Let D₁ = h₁(𝔻), a = h₁(0), e(z) := h₁(z)−a−z, ‖e‖_{C^{1,α}(closure 𝔻)} ≤ Cη. Let 𝒜 := det(Dh₁)(Dh₁)^{-1}(Dh₁)^{-T}, ‖𝒜−I‖_{C^α} ≤ Cη.
On |z| = 1: −log|h₁(z)−a| = −log|1+e(z)/z|, which is the restriction of a function ℓ with ‖ℓ‖_{C^{1,α}(closure 𝔻)} ≤ Cη. By [GT 8.33, 8.34]
the problem div(𝒜∇v) = 0 in 𝔻, v = ℓ on ∂𝔻 has a solution with ‖v‖_{C^{1,α}(closure 𝔻)} ≤ C(sup|v|+‖ℓ‖_{C^{1,α}}) ≤ Cη. Then
u := v∘h₁^{-1} is harmonic in D₁, u = −log|ω−a| on ∂D₁, |u|+|∇u| ≤ Cη. Let ũ be its harmonic conjugate with ũ(a) = 0.
|∇ũ| = |∇u| ≤ Cη and every point of D₁ is joined to a by a curve h₁([0,z]) of length ≤ 2, so |ũ| ≤ Cη.
Ψ(ω) := (ω−a)exp(u+iũ) is holomorphic in D₁, continuous on the closure, |Ψ| = 1 on ∂D₁, and has exactly one zero, a simple
one. By the argument principle Ψ: D₁ → 𝔻 is a conformal bijection. |Ψ'−1| = |e^{u+iũ}(1+(ω−a)(u+iũ)')−1| ≤ Cη.
h := Ψ∘h₁ has all properties: h_{z̄} = Ψ'(h₁)(h₁)_{z̄} = μh_z, Dh = Ψ'(h₁)·Dh₁. ∎

## 9. Conclusion

**Theorem (= Statement 1).** There are absolute ε₀, C such that for ‖q‖ ≤ ε₀ and every solution F ≢ 0 there are U, h, φ as in
Statement 1: F = φ·(U∘h), |φ−1| ≤ C‖q‖, ‖Dh−I‖ ≤ C‖q‖ in 𝔻, h(0) = 0, h(𝔻) = 𝔻.
*Proof.* Take w, μ from Lemma 9 (C ε₀ ≤ η₀(1/8)) and h from Lemma 10 for this μ. W := w∘h^{-1} ∈ C¹(𝔻), and by the chain rule
 0 = w_{z̄} − μw_z = (W_{ζ̄}∘h)·(conj(h_z) − μ·conj(h_{z̄})) = (W_{ζ̄}∘h)·conj(h_z)·(1−|μ|²),
and h_z ≠ 0, |μ| < 1. So W is holomorphic, U := Re W is harmonic in 𝔻 and (1+ψ)F = P = Re w = U∘h. Put φ := 1/(1+ψ): it is
continuous (Lemma 8), and |φ−1| ≤ 2|ψ| ≤ 16ε by (5.1). ∎

**Corollary (= Statement 1').** Holds with L = 1+C‖q‖ ≤ 2 (𝔻 is convex, so ‖Dh−I‖ ≤ Cε gives |h(z)−h(z')−(z−z')| ≤ Cε|z−z'|).

## 10. Answers to the questions of the statements file

1. *Is Statement 1 correct as formulated?* Yes (Theorem above), hence also Statement 1'. The proof gives slightly more:
 φ = 1 on the nodal set, |φ−1| ≤ C‖q‖ dist(z, Γ∪∂𝔻)^{1/8}, and h ∈ C^{1,1/8}(closed disc) with ‖h−id‖_{C^{1,1/8}} ≤ C‖q‖
 (in Lemma 10 both Dh₁ and Ψ' are C^{1/8} up to the boundary). No assumption on growth or number of zeros of F is used.
2. *Does it answer the printed question?* I read Section 7.1 of arXiv:math/0402412. The question there: F = φ·(U∘h) with U harmonic,
 "a positive function φ", h a quasiconformal homeomorphism of 𝔻; can h be chosen C¹-smooth (or Lipschitz) with
 ‖dh‖, ‖dh^{-1}‖ ≤ C(‖q‖)? Statement 1 answers this with yes, under the smallness assumption ‖q‖ ≤ ε₀ that the source makes in
 its Section 3, and with the normalizations of the source (h(0)=0, φ = 1+O(‖q‖)). One difference has to be said openly: in
 Lemma 2 (Section 3) of the source φ is one fixed positive solution of the equation, independent of F. Here φ depends on F and is not a
 solution. The printed question asks only for a positive function φ. The variant with φ a fixed solution is NOT treated here.
3. *Consequence announced in the source.* For F(0) = 0: area{F>0} = area h^{-1}{U>0} ≥ ¼ area{U>0} ≥ c/log β*(U,𝔻) (harmonic area theorem of
 the source, Section 2), and β*(U,𝔻) ≤ Cβ*(F) by the argument in the proof of Lemma 3 of the source. So the double logarithm in
 its Theorem on ΔF+qF = 0 (Section 3) can be removed: area{F>0} ≥ c/log β*(F).

## 11. Self-audit

| Step | What could fail | Checked |
|---|---|---|
| L3 | closed nodal lines | excluded by the minimum principle for F/φ₀; this is where ‖q‖ small is used first |
| L4 | constant in \|∇R\| ≤ 4 | sharp for ℂ∖(−∞,0], R = 4r cos(θ/2); identity Δlog R = −4/R² checked symbolically there; α = 1/8 < 1/4 |
| L5 | many critical points of f in one disc D(z,d) | allowed: only bounds from above for g, g' are used |
| L6 | zero order term ∇β·∇log F | small only because of the logarithmic cutoff, see (4.3); needs a pointwise bound for ∇T, which is why T is defined with the holomorphic g and not with D²F (q is only L^∞) |
| L6/7 | sign of the zero order term of L | handled by dividing by the barrier R^α before the maximum principle is used |
| L7 | identity (5.4) | checked by hand and symbolically |
| L8 | singular part of ΔP−div E on Γ | none: Y = ∇v−E is continuous, Y = 0 on Γ, H¹(Γ∩K) < ∞ |
| L9 | Hölder bound across Γ, across ∂𝔻, near critical points in Ω | Case 1/Case 2; μ = 0 where T ≤ δ₁ |
| L10 | h(𝔻) = 𝔻 | correction by a conformal map that is C¹-close to the identity |
| all | F without zeros; F = const·φ₀ (g ≡ 0) | covered: Ω = 𝔻, T = 0, β = 0, E = 0, h = id |
| constants | circularity | order ε₁ → C₁ → δ₀ = 1/100 → δ₁ → ε₀; C in Sections 5–9 depends on δ₀, δ₁ only |

## 12. Record

Level 1 throughout: of the project files only OWN_VM_RULES.md, CHECK_BRIEF.md and blind_statements_C.md were read; the hints file was not opened.
Source text read: arXiv:math/0402412 (TeX), Sections 3 and 7.1 and the statement of the harmonic area theorem in Section 2.
Not checked: page/theorem numbers of [GT], [P], Vekua were quoted from memory, not looked up in the books. No numerical experiment was made.
Started Tue Dec 29 07:25:55 PM PST 2026; finished Tue Dec 29 08:25:26 PM PST 2026.
