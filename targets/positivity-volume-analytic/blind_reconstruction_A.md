Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `positivity-volume-analytic` (N084, N227)

Input used: the statements-only brief, `targets/ROLES.md`, the problem sheets N084, N227, N081. The proofs of §§1–8 were written and saved before the
preprint arXiv:2609.11444 was opened (it was opened only for §10); afterwards only the naming of constants in Lemmas 1 and 5 was corrected and the paragraph on the order of the constants was added.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| **P2** harmonic functions, bound c_n(log(3+β))^{1−n} | **VALID** (complete proof, every n ≥ 2) | Theorem L (§1), §§2–6, §7.1 |
| **P1** real-analytic closed manifolds, bound a(log λ)^{1−n} | **VALID** (complete proof) | Theorem L, §7.2 |
| **P3** harmonic polynomials, two-sided order (log N)^{1−n} | **VALID** (complete proof of both bounds) | §7.3, §8.1 |
| **P4** optimality on round spheres | **VALID** (complete proof) | §8.2 |
| **P5** literature | **VALID** as of 21 Dec 2026, within the searches listed: P1 and P4 (n ≥ 3) not found in print or on arXiv; P2 with its sharpness is claimed in the preprint (v2, Thm 1.6, Prop. 6.6) | §10 |

No correction of the statements P1–P4 is needed. (Small remarks: N ≥ 2 is needed in P3 because log 1 = 0; in P2 the bound is also optimal in β.)

**Idea.** A tube of length 1 and width δ = c/log β has volume ~ δ^{n−1}; this is the extremal picture. For the lower bound the doubling exponent
at the outer radius cannot double in more than a quarter of the ~1/δ annuli of width δ. In a good annulus the rescaled function
F = Q^{−1}log|u|, Q ~ (frequency)·δ ≫ log(1/δ), is plurisubharmonic, bounded above by 1 on a complex ball of radius ~δ, F(x_0) = 0 at a point x_0
where |u| is maximal, and F ≤ −a slightly deeper inside. If {u>0} had very small proportion in the ball B(x_0,cδ), then u < 0 at most points,
and at most points the mean value property gives |∇F| ≤ η (η small). But a (pluri)subharmonic function cannot change on a set of tiny measure
only: its trace on a real segment is then almost constant (Lemma 7). Contradiction. So each good annulus contains volume ≥ cδ^n of {u>0}, and
together they give cδ^{n−1}.

**Imported results.** Everything below is proved from textbook facts (Harnack, Poisson and Riesz formulas, elliptic regularity C^∞, Sobolev
embedding, the strong maximum principle, Montel). The two results which the brief allows me to quote (Donnelly–Fefferman doubling, quantitative
analyticity) are re-proved in the form needed (Lemma 1 and Lemma 10), so nothing depends on their exact form in the literature.

---

## 1. The local theorem

n ≥ 2 is fixed. B_r = {x ∈ ℝ^n : |x|<r}, B_r^ℂ = {z ∈ ℂ^n : |z|<r}, |E| = Lebesgue measure. c, C > 0 depend on n only and may change.

**Class 𝒜(κ), 0<κ≤1/2.** Pairs (g,μ): 0 ≤ μ ≤ κ; g = (g_ij) is a symmetric matrix of holomorphic functions in B_4^ℂ, real at real points,
‖g(z) − I‖ ≤ κ in B_4^ℂ, and Σ_j g_ij(x)x_j = x_i for real x (x are normal coordinates of g at 0). We study
(1.1)  Δ_g u + μ²u = 0,  Δ_g u = |g|^{−1/2}∂_i(|g|^{1/2}g^{ij}∂_j u).
If (g,μ) ∈ 𝒜(κ) and 0<R≤1, then (g(R·),Rμ) ∈ 𝒜(κ) and u(R·) solves the corresponding equation. The Euclidean case is g = I, μ = 0.

> **Theorem L.** For every n ≥ 2 there are κ = κ(n) > 0 and c = c(n) > 0 such that: if (g,μ) ∈ 𝒜(κ), u ≢ 0 is a real solution of (1.1) in B_2,
> continuous on the closed ball B̄_2, u(0) = 0 and β = log(max_{B̄_2}|u| / max_{B̄_1}|u|), then |{u>0} ∩ B_1| ≥ c (log(3+β))^{1−n}.

P2 is the case g = I, μ = 0 applied to u(x/2).

---

## 2. Standard facts for (1.1)

**Lemma 1 (quantitative analyticity).** There are κ_1, c_A ∈ (0,1/2), C_A ≥ 1 depending on n only such that the following holds. Let g be holomorphic
in B_4^ℂ, real on ℝ^n, ‖g−I‖ ≤ κ_1, 0 ≤ μ ≤ κ_1, B(x,δ) ⊂ B_2, δ ≤ 1, and let u ∈ L² solve (1.1) in B(x,δ). Then u extends holomorphically to
{z ∈ ℂ^n: |z−x|<c_Aδ} and there |u(z)| ≤ C_A(δ^{−n}∫_{B(x,δ)}u²)^{1/2}; all derivatives of order k at x are ≤ C_k δ^{−k}(δ^{−n}∫_{B(x,δ)}u²)^{1/2}.
The same holds (with other constants depending on n) for solutions h(x,t) of (Δ_g+∂_t²)h = 0 in balls of ℝ^{n+1}.

*Proof.* Put ũ(y) = u(x+δy), |y|<1. It solves Pũ = 0, P = a^{ij}∂_ij + b^j∂_j + δ²μ², where by Cauchy's estimates the functions φ = a^{ij}−δ_ij, b^j satisfy
|∂^γφ| ≤ κ_1L_0^{|γ|+1}γ! in B_1 for all γ (L_0 = L_0(n)) (a^{ij}(y) = g^{ij}(x+δy) is holomorphic in the complex unit neighbourhood of B_1). ũ ∈ C^∞(B_1).
(a) For 0<ε<r≤1 and v ∈ C^∞(B̄_r):
ε²‖D²v‖_{L²(B_{r−ε})} ≤ C(ε²‖Pv‖_{L²(B_r)} + ε‖Dv‖_{L²(B_r)} + ‖v‖_{L²(B_r)}).
Indeed for w = χv, χ ∈ C_c^∞(B_r), χ = 1 on B_{r−ε}, |D^jχ| ≤ Cε^{−j}: ‖D²w‖ = ‖Δw‖ ≤ ‖Pw‖ + Cκ_1(‖D²w‖+‖Dw‖+‖w‖); absorb the first
term (Cκ_1 ≤ 1/2) and use |Pw| ≤ |Pv| + C(ε^{−1}|Dv|+ε^{−2}|v|).
(b) Let M = ‖ũ‖_{L²(B_1)}. There is B = B(n) with ε^m‖∂^αũ‖_{L²(B_{1−mε})} ≤ B^mM whenever |α| = m and mε<1. For m = 0 trivial, for m = 1 this is Caccioppoli's inequality.
Let m ≥ 2, α = γ+e_i+e_j, and assume it for smaller orders (same ε). Apply (a) to v = ∂^γũ, r = 1−(m−1)ε. The last two terms contribute at most C(B^{m−1}+B^{m−2})M.
Since Pũ = 0, P∂^γũ = −[∂^γ,P]ũ is a sum over 0≠σ≤γ of binom(γ,σ)(∂^σ coefficient)·∂^{γ−σ}(D²ũ or Dũ), and binom(γ,σ)σ! ≤ m^{|σ|}; hence
ε^m‖P∂^γũ‖ ≤ C Σ_{σ≠0}(L_0mε)^{|σ|}B^{m−|σ|}M ≤ C B^mM Σ_{k≥1}(k+1)^n(L_0/B)^k ≤ (C/B)B^mM, because mε<1. For B large the sum of all terms is ≤ B^mM.
(c) For |α| = k take ε = 1/(2(k+n)) in (b) for the orders ≤ k+n and use Sobolev's inequality: sup_{B_{1/2}}|∂^αũ| ≤ C(2(k+n)B)^{k+n}M ≤ C_1^{k+1}k!M.
So ũ is the sum of its Taylor series at 0 in |z|<1/(2√n C_1), with the bound CM. The operator Δ_g+∂_t² is of the same type in ℝ^{n+1}. ∎

**Lemma 2 (almost monotone frequency).** There are C_*, κ_2 depending on n only such that for (g,μ) as in 𝒜(κ), κ ≤ κ_2 (in (i),(ii) any μ ≥ 0 is allowed), the following holds. Let
u ≢ 0 solve (1.1) in B_ϱ, ϱ ≤ 2, u(0) = 0, and h(x,t) = u(x)e^{μt}. For X = (x,t) ∈ ℝ^{n+1} let 𝔹_r = {|X|<r}, S_r = ∂𝔹_r, G = g⊕dt²; volumes,
gradients and surface measures are those of G. For 0<r<ϱ put
D(r) = ∫_{𝔹_r}|∇h|², H(r) = ∫_{S_r}h², N(r) = rD(r)/H(r), ψ(r) = ½log(r^{−n}H(r)).
(i) D, H>0 and N^*(r) := e^{C_*κr}N(r) is nondecreasing. (ii) |ψ'(r) − N(r)/r| ≤ C_*κ.
(iii) If 0<α<r<ϱ, α ≤ 1, then max_{|x|≤r−α}|u| ≤ C(r/α)^{(n+1)/2}e^{ψ(r)}; and there is X ∈ S_r with |h(X)| ≥ c e^{ψ(r)}.
N is invariant under u → u(R·).

*Proof.* Δ_Gh = 0. From G(X)X = X we get G^{-1}X = X, so the radial field 𝐗 = ΣX_i∂_i is the gradient of |X|²/2, |𝐗|_G = |X|, ν = 𝐗/r is the outer unit normal of S_r and
|∇|X|| = 1. Applying G(sY)Y = Y and s→0, G(0) = I; with |∂G| ≤ Cκ on 𝔹_2 (Cauchy) we get div𝐗 = n+1+O(κ|X|) and
(∇𝐗)(ξ,ξ) = Hess(|X|²/2)(ξ,ξ) = Σξ_i² − Γ_{ij}^kX_kξ_iξ_j = (1+O(κ|X|))|ξ|_G². Because Δ_Gh = 0,
div(|∇h|²𝐗 − 2(𝐗h)∇h) = |∇h|²div𝐗 − 2(∇𝐗)(∇h,∇h) = (n−1+O(κ|X|))|∇h|².
Integrating over 𝔹_r and using the coarea formula (D' = ∫_{S_r}|∇h|²): D' = 2∫_{S_r}h_ν² + ((n−1)/r+O(κ))D.
Further D = ∫_{S_r}hh_ν, and differentiating rH(r) = ∫_{𝔹_r}div(h²𝐗) = ∫_{𝔹_r}(2h𝐗h+h²div𝐗) gives (rH)' = 2rD+(n+1+O(κr))H, i.e. H' = 2D+(n/r+O(κ))H. This is (ii). Moreover
N'/N = 1/r+D'/D−H'/H = (2/(DH))(∫_{S_r}h_ν²∫_{S_r}h² − (∫_{S_r}hh_ν)²)+O(κ) ≥ −C_*κ. If H(r) = 0 then D(r) = ∫hh_ν = 0 and h = 0 in 𝔹_r; if D(r) = 0 then
h = h(0) = 0 in 𝔹_r (if μ>0, a constant h is 0 anyway); both contradict u ≢ 0 (analyticity). (iii): Lemma 1 for h in the ball of radius α about (x,0) gives
|u(x)| = |h(x,0)| ≤ Cα^{−(n+1)/2}(∫_{𝔹_r}h²)^{1/2}, and ∫_{𝔹_r}h² = ∫_0^rs^ne^{2ψ(s)}ds ≤ Cr^{n+1}e^{2ψ(r)}, since ψ' ≥ −C_*κ. The second statement: H(r) ≤ Cr^n max_{S_r}h². ∎

From now on κ is so small that 2C_*κ ≤ log 2 and C_*κ ≤ 1/4. So for r<r'<ϱ:
(2.1) N(r) ≤ 2N(r'), N ≤ N^* ≤ 2N, |ψ'−N/r| ≤ 1/4.
In the Euclidean case N^* = N; all this is then classical. Since 0≤μ≤κ, e^{−1}|u(x)| ≤ |h(x,t)| ≤ e|u(x)| for |t| ≤ 2.

**Lemma 3 (mostly negative solutions have a small logarithmic gradient).** For every A ≥ 1 there are κ_3, ς ∈ (0,1) depending on n and A such that: let g, μ be as in Lemma 1 with κ_3 in place of
κ_1, B(x,s) ⊂ B_2, s ≤ 1, u a real solution of (1.1) in B(x,s), u(x)<0, |u| ≤ A|u(x)| in B(x,s) and |{u>0}∩B(x,s)| ≤ ς|B(x,s)|. Then |∇u(x)| ≤ ((n+1)/s)|u(x)|.

*Proof.* Otherwise there are such data with κ_3 = ς = 1/k and |∇u_k(x_k)| > ((n+1)/s_k)|u_k(x_k)|. The functions v_k(ξ) = u_k(x_k+s_kξ)/|u_k(x_k)| solve equations with
coefficients tending to those of the Laplacian (with all derivatives), |v_k| ≤ A in B_1, v_k(0) = −1. By Lemma 1 a subsequence converges in C²_loc(B_1) to a harmonic v with v(0) = −1. If v(ξ)>0 somewhere, then
v_k>c>0 in a fixed ball for large k, contrary to |{v_k>0}|→0. So −v ≥ 0 is harmonic in B_1 and |∇v(0)| ≤ n|v(0)| = n, contrary to |∇v_k(0)|>n+1. ∎

(For harmonic u no compactness is needed: ⨍_{B(x,s)}|u| = −⨍u+2⨍u^+ ≤ (1+2Aς)|u(x)| and |∇u(x)| ≤ (C/s)⨍_{B(x,s)}|u|.)

**Lemma 4 (bounded frequency).** For every Λ ≥ 1 there is c(n,Λ)>0: if (g,μ) ∈ 𝒜(κ), u ≢ 0 solves (1.1) in B_2, u(0) = 0 and N(1) ≤ Λ, then |{u>0}∩B_1| ≥ c(n,Λ).

*Proof.* By (2.1) ψ(1)−ψ(1/8) ≤ 5Λ+1, so by Lemma 2(iii) max_{B̄_{3/4}}|u| ≤ C(Λ)max_{B̄_{1/8}}|u|. If the lemma fails, there are u_k with max_{B̄_{1/8}}|u_k| = 1, |u_k| ≤ C(Λ) in
B_{3/4}, |{u_k>0}∩B_1|→0. By Montel and Lemma 1 a subsequence of (g_k,μ_k,u_k) converges (u_k in C²_loc(B_{3/4})); the limit satisfies Δ_gu+μ²u = 0, u ≤ 0, u(0) = 0, max_{B̄_{1/8}}|u| = 1.
Then Δ_gu = −μ²u ≥ 0 and u has an interior maximum at 0, so u ≡ 0 by the strong maximum principle: contradiction. ∎

---

## 3. Three lemmas in one variable

𝔻 = {|ζ|<1} ⊂ ℂ, ζ = x+iy. In this section all constants are absolute.

**Class 𝒮:** functions F: 𝔻 → [−∞,∞) with: F subharmonic, e^F continuous, F(ζ̄) = F(ζ); F ≤ 1; F(t_0) ≥ −1 for some real t_0 ∈ [−1/4,1/4].

Let Ω = {|ζ|<1/2, y>0}.

**Lemma 5.** Let F ∈ 𝒮. There is F_1, harmonic in {|ζ|<3/4, y>0}, continuous (with values in [−∞,∞)) up to (−3/4,3/4), F_1 = F on (−3/4,3/4), such that with absolute constants 1 ≤ C_0 ≤ C_1 and
p = ∂_yF_1+C_0, q = ∂_xF_1, w = p+iq:
(i) w is holomorphic in Ω and p ≥ 1 in Ω; (ii) ∫_{x: x+iy∈Ω}p(x+iy)dx ≤ C_1 for 0<y<1/2; (iii) |w| ≤ C_1 and F_1 ≥ −C_1 on Ω∩{y ≥ 1/16}. Moreover F>−∞ a.e. on (−1/2,1/2).

*Proof.* Let F_1(z) = ∫F dω_z, ω_z the harmonic measure of T = {|ζ|<3/4, y>0}. Since F is subharmonic near T̄ and bounded above, F ≤ F_1 ≤ 1 in T; F ≢ −∞ in T (F ∈ L¹_loc(𝔻)), so F_1 is a finite harmonic
function and F is ω_z-integrable. As F is continuous with values in [−∞,∞), F_1(z)→F(t) for z→t ∈ (−3/4,3/4). Extend F_1 by F_1(ζ̄) = F_1(ζ). By the symmetry of F, F ≤ F_1 in |ζ|<3/4, and at real t:
F_1(t) = F(t) ≤ mean of F over small circles about t ≤ mean of F_1. So F_1 is subharmonic in |ζ|<3/4, and its Riesz measure ν = ΔF_1/2π is carried by the real axis. Let R = 5/8. By the Poisson–Jensen formula
F_1(z) = h(z) − ∫_{(−R,R)}G_R(z,t)dν(t) for |z|<R, h = Poisson integral of F_1 on |ζ| = R, G_R(z,t) = log(|R²−zt|/(R|z−t|)) = ½log(1+(R²−|z|²)(R²−t²)/(R²|z−t|²)).
1−h ≥ 0 is harmonic and (1−h)(t_0) ≤ 1−F(t_0) ≤ 2; Harnack: |h| ≤ C and |∇h| ≤ C in |ζ| ≤ 1/2. Next ∫G_R(t_0,t)dν(t) = h(t_0)−F_1(t_0) ≤ 2 and G_R(t_0,t) ≥ c(R−|t|), so
(3.1) ∫(R−|t|)dν(t) ≤ C, in particular ν([−9/16,9/16]) ≤ C.
For z ∈ Ω: −∂_yG_R(z,t) = y/|z−t|² − y/|z−R²/t|². If |t| ≤ 9/16 the second term is ≤ C. If 9/16<|t|<R the difference is ≤ C(R−|t|), because s ↦ y/|z−s|² is Lipschitz on |s| ≥ 9/16 (|z| ≤ 1/2) and |t−R²/t| ≤ C(R−|t|). With (3.1):
(3.2) ∂_yF_1(z) = ∫_{|t|≤9/16} y/|z−t|² dν(t) + e(z), |e| ≤ C in Ω.
This gives (i) with C_0 = C+1 (w = C_0+i(∂_xF_1−i∂_yF_1) is holomorphic) and (ii), because ∫_ℝ y/|x+iy−t|²dx = π. For (iii): for y ≥ 1/16, |∇_zG_R(z,t)| and G_R(z,t) are ≤ C for |t| ≤ 9/16 and ≤ C(R−|t|) for |t|>9/16. ∎

**Lemma 6.** There is an absolute C_2 such that for F ∈ 𝒮, 0<s ≤ 1/16, ℓ ≥ 1:
(i) F(t) ≤ F_1(t+is)+C_1s for |t| ≤ 3/8;
(ii) |{t ∈ [−1/4,1/4]: F(t)<−ℓ}| ≤ C_2/ℓ;
(iii) max_{|t'−t|≤s}F(t') ≤ F(t)+C_2ℓs for all t ∈ [−1/4,1/4] outside a set of measure ≤ C_2/ℓ.

*Proof.* Let P_s(t) = ∫_0^sp(t+iy)dy ≥ 0. If |t| ≤ 3/8 and F(t)>−∞, then F_1(t+is)−F(t) = P_s(t)−C_0s. This gives (i). By Lemma 5(ii), ∫_{−3/8}^{3/8}P_s ≤ C_1s, so |{P_s>ℓs}| ≤ C_1/ℓ. (3.3)
(ii) With s = 1/16: F(t) ≥ −C_1−P_{1/16}(t); for ℓ ≥ 2C_1, F(t)<−ℓ forces P_{1/16}(t)>ℓ/2. For ℓ<2C_1 take C_2 ≥ C_1.
(iii) *Weak type bound:* |{|t| ≤ 1/4: |w(t+is)| ≥ ℓ}| ≤ C/ℓ. Let φ = w/(w+ℓ). As Re w>0: Re φ>0 and Re φ = (|w|²+ℓp)/(|w|²+2ℓp+ℓ²) ≥ 1/2 iff |w| ≥ ℓ; also |φ(i/4)| ≤ |w(i/4)|/ℓ ≤ C_1/ℓ. The closure of the half disc
{|z−is|<3/8, y>s} lies in Ω, contains i/4 well inside, and its harmonic measure at i/4 has density ≥ c on {t+is: |t| ≤ 1/4}. Hence C_1/ℓ ≥ Re φ(i/4) ≥ (c/2)|{|t| ≤ 1/4: |w(t+is)| ≥ ℓ}|.
*Harnack:* let |x−t| ≤ s, |t| ≤ 1/4. p>0 is harmonic in the discs of radius s about the points of the segment [t+is,x+is] (they lie in Ω); so p ≤ 9p(t+is) and |∇q| = |∇p| ≤ (2/s)·9p(t+is) on the segment, hence |q(x+is)| ≤ 19|w(t+is)|.
So for |t'−t| ≤ s, by (i), F(t') ≤ F_1(t'+is)+C_1s ≤ F_1(t+is)+19s|w(t+is)|+C_1s ≤ F(t)+P_s(t)+19s|w(t+is)|+C_1s. Use (3.3) and the weak type bound. ∎

**Lemma 7 (flatness).** There is an absolute C_3 with the following property. Let F ∈ 𝒮 be real-analytic on (−1/2,1/2) off a finite set Z where F = −∞. Let E ⊂ (−1/2,1/2) be measurable, η>0, |F'(t)| ≤ η for
t ∈ (−1/2,1/2)∖(E∪Z), and suppose σ := max(η,|E|^{1/2}) ≤ 1/16. Then there is F_* ∈ ℝ with
F(t) ≤ F_*+C_3σ for all |t| ≤ 1/4, and F(t) ≥ F_*−C_3σ^{1/2} for all t ∈ [−1/4,1/4] outside a set of measure ≤ C_3σ^{1/2}.

*Proof.* Near t ∈ (−1/2,1/2)∖Z the boundary values F of F_1 are real-analytic, so F_1 extends harmonically across the axis near t (subtract the real part of the holomorphic extension of F|_ℝ and reflect). So w is continuous up to
(−1/2,1/2)∖Z, with p ≥ 1 and q = F' there. Consider α = arg w = Im log w ∈ (−π/2,π/2), a bounded harmonic function in Ω. On (−1/2,1/2)∖(E∪Z): |α| = |arctan(q/p)| ≤ η. By the Poisson formula in Ω, for |x| ≤ 3/8, 0<y ≤ 1/8,
(3.4) |α(x+iy)| ≤ η+(π/2)ω_z(E)+(π/2)ω_z(arc) ≤ C(η+|E|/y+y),
since ω_z(E) ≤ |E|/(πy) (comparison with the half-plane) and ω_z(arc) = (2/π)(arctan(y/(½+x))+arctan(y/(½−x))) ≤ Cy.
The gradient estimate in the disc of radius y/2 gives |(log w)'| = |∇α| ≤ C(η/y+|E|/y²+1) ≤ 3C for |x| ≤ 5/16, σ ≤ y ≤ 1/16. Since |w(i/16)| ≤ C_1, moving first vertically, then horizontally, |w(x+iσ)| ≤ C for |x| ≤ 5/16.
Hence |∂_xF_1(x+iσ)| = |w||sin α| ≤ C(η+|E|/σ+σ) ≤ Cσ. With F_* := F_1(iσ): |F_1(x+iσ)−F_*| ≤ Cσ for |x| ≤ 5/16. Now Lemma 6(i) gives the upper bound for F(t), and F(t) ≥ F_1(t+iσ)−P_σ(t), where by (3.3) P_σ ≤ σ^{1/2}
outside a set of measure C_1σ^{1/2}. ∎

(Lemma 7 is a quantitative form of the fact that the Hilbert transform of a singular positive measure is large on a set of substantial measure. A "devil's staircase" is not the trace of a subharmonic function.)

---

## 4. The key proposition

**Proposition 8.** Let n ≥ 2 and a ∈ (0,1]. There are A = A(n,a), Q_0 = Q_0(n,a) and, for every ς ∈ (0,1), c_1 = c_1(n,a,ς)>0 such that the following holds. Let Q ≥ Q_0, e ∈ ℝ^n a unit vector, U holomorphic in B_1^ℂ, real on ℝ^n, and
(a) |U(0)| = 1; (b) |U| ≤ e^Q in B_1^ℂ; (c) |U(y)| ≤ e^{−aQ} for y ∈ B_{1/4} with y·e ≤ −1/128;
(d) if x ∈ B_{1/2}, 0<s ≤ 1/4, U(x)<0, |U| ≤ A|U(x)| in B(x,s) and |{U>0}∩B(x,s)| ≤ ς|B(x,s)|, then |∇U(x)| ≤ ((n+1)/s)|U(x)|.
Then |{U>0}∩B_1| ≥ c_1.

*Proof.* *Parameters* (depending on n, a only until the last line): σ_* = min{1/16,(a/(4C_3))²,(1/(16C_3))²}; K = (n+1)/σ_*; ε>0 with C_4ε^{1/n} ≤ σ_*²; ℓ ≥ 1 with nC_5/ℓ ≤ ε/3; A = exp(2nC_2ℓ²K); Q_0 = 32√n K; where C_4, C_5 depend on n
and appear below. Finally c_1 = ςε/3. Suppose |{U>0}∩B_1|<c_1. Let s = K/Q, so 2s ≤ 1/16 and √n s ≤ 1/32. Let F = Q^{−1}log|U|; on complex lines it is subharmonic or ≡ −∞, F ≤ 1, F(0) = 0, F(z̄) = F(z).

*Step 1. The set Z_1 = {y ∈ B_{1/8}: F(y)<−ℓ} has measure ≤ C/ℓ.* For a unit vector θ the function ζ ↦ F(ζθ/2) is in 𝒮 (t_0 = 0). Apply Lemma 6(ii) and integrate in polar coordinates.

*Step 2. Bounded doubling at scale s at most points.* Put V_0 = |U| and V_j(z) = max_{|τ|≤s}V_{j−1}(z+τe_j) (τ real), j = 1,…,n. Claim: V_j ≤ exp(2C_2ℓ²K)V_{j−1} on B_{1/16} outside a set of measure ≤ C_5/ℓ. Fix j, and for y' ∈ e_j^⊥, |y'|<1/16, let
F^{y'}(ζ) = Q^{−1}log V_{j−1}(y'+ζe_j/2), ζ ∈ 𝔻. (The points used have norm ≤ 1/16+√n s+1/2<1.) It is a maximum over a compact set of parameters of functions that are jointly continuous into [−∞,∞) and subharmonic in ζ; so e^{F^{y'}} is continuous, F^{y'} is subharmonic, symmetric, ≤ 1 ≤ ℓ.
If the segment {y'+te_j: |t|<1/16} is not contained in Z_1, then F^{y'}(t_0) ≥ F(y'+t_0e_j/2) ≥ −ℓ for some |t_0| ≤ 1/8, so F^{y'}/ℓ ∈ 𝒮. The (n−1)-dimensional measure of the exceptional y' is at most 8|Z_1| ≤ C/ℓ.
For the other y' Lemma 6(iii), applied to F^{y'}/ℓ with 2s in place of s, gives max_{|ζ'−ζ|≤2s}F^{y'}(ζ') ≤ F^{y'}(ζ)+2C_2ℓ²s for |ζ| ≤ 1/4 off a set of measure C_2/ℓ. Since x = y'+(ζ/2)e_j, this is V_j(x) ≤ e^{2C_2ℓ²sQ}V_{j−1}(x), and sQ = K. Integrate over y'.
Consequently |U| ≤ A|U(x)| on B(x,s) for all x ∈ B_{1/16} outside a set of measure ≤ nC_5/ℓ ≤ ε/3.

*Step 3. Small gradient at most points.* ∫_{B_{1/16}}|{U>0}∩B(x,s)|dx ≤ |B_s||{U>0}∩B_1| < c_1|B_s|, so |{U>0}∩B(x,s)| ≤ ς|B_s| for all x ∈ B_{1/16} off a set of measure ≤ c_1/ς = ε/3. Also U<0 on B_{1/16} off a set of measure ≤ c_1 ≤ ε/3
(the zero set is null). So there is X ⊂ B_{1/16}, |B_{1/16}∖X| ≤ ε, at whose points U<0 and (d) applies: |∇F(x)| = |∇U(x)|/(Q|U(x)|) ≤ (n+1)/(sQ) = (n+1)/K = σ_*.

*Step 4. Contradiction on a line.* Let 𝒞 = {θ ∈ S^{n−1}: θ·e<−1/2}. With ρ = ε^{1/n}, ∫_𝒞|{t: ρ ≤ |t|<1/16, tθ ∉ X}|dθ ≤ 2ρ^{1−n}|B_{1/16}∖X| ≤ 2ε^{1/n}. So for some θ ∈ 𝒞 the set {|t|<1/16: tθ ∉ X} has measure ≤ Cε^{1/n}. Consider
F_θ(ζ) = F(ζθ/8), ζ ∈ 𝔻. It belongs to 𝒮 (F_θ(0) = 0), is real-analytic on (−1/2,1/2) off the finitely many zeros of U(ζθ/8), and |F_θ'| ≤ σ_*/8 on (−1/2,1/2)∖E, E = {ζ: ζθ/8 ∉ X}, |E| ≤ C_4ε^{1/n} ≤ σ_*². Lemma 7 applies with E and some η ≤ σ_* (we may take η = σ_*, σ = σ_*):
0 = F_θ(0) ≤ F_*+C_3σ_*, hence F_θ ≥ −C_3σ_*−C_3σ_*^{1/2} ≥ −2C_3σ_*^{1/2} ≥ −a/2 on [−1/4,1/4] off a set of measure ≤ C_3σ_*^{1/2} ≤ 1/16. But for ζ ∈ (1/8,1/4) the point y = ζθ/8 has y·e<−ζ/16<−1/128, so F_θ(ζ) ≤ −a by (c), on a set of measure 1/8. Contradiction. ∎

---

**Order of the choices in §§4–6 (no circularity).** n → c_A (Lemma 1) → c', τ, a (Prop. 9) → σ_*, K, ε, ℓ, A, Q_0 (Prop. 8) → κ_3, ς (Lemma 3 for this A) → κ, c_1 → Λ_*.
In P1 the manifold enters only through ρ_M (which puts the rescaled metric into 𝒜(κ(n))), the doubling constant and the density of the nodal set.

---

## 5. One scale

**Proposition 9.** There are κ = κ(n), Λ_* = Λ_*(n) ≥ e, c_2 = c_2(n)>0 such that: let (g,μ) ∈ 𝒜(κ), u ≢ 0 a solution of (1.1) in B_2, u(0) = 0, N its frequency (Lemma 2). If Λ ≥ Λ_*, N(1) ≤ Λ and N(1/2) ≥ (log Λ)³, then |{u>0}∩B_1| ≥ c_2(log Λ)^{1−n}.

*Proof.* Constants: c' = c_A/4, τ = c'/256, a = τ/48; A = A(n,a) from Proposition 8; κ_3, ς from Lemma 3 for this A; κ = min(κ_1,κ_2,κ_3) (and as before (2.1)). All depend on n only.

*Good annuli.* Let q = ⌈log_2(2Λ)⌉, δ = 1/(8q), ρ_j = 1/2+jδ, 0 ≤ j ≤ 4q, I_j = [ρ_{j−1},ρ_j] ⊂ [1/2,1]. N^* is nondecreasing, N^*(1) ≤ 2Λ and N^*(1/2) ≥ 1, so N^*(ρ_j)>2N^*(ρ_{j−1}) for at most log_2(2Λ) ≤ q indices. At least 3q indices are good: N^*(ρ_j) ≤ 2N^*(ρ_{j−1}).
Fix a good j; N_j := N^*(ρ_{j−1}) ≥ (log Λ)³. On I_j we have N_j/2 ≤ N ≤ 2N_j, so by (2.1) and I_j ⊂ [1/2,1], N_j/4 ≤ ψ' ≤ 5N_j. Note δ ≥ c/log Λ and N_jδ ≥ c(log Λ)²; therefore, for Λ ≥ Λ_*, any fixed power of 1/δ (times a constant depending on n) is at most e^{N_jτδ/16}. (5.1)

*A maximum point.* r_j = midpoint of I_j. By Lemma 2(iii) there is X_j = (x_j,t_j) ∈ S_{r_j} with |h(X_j)| ≥ ce^{ψ(r_j)}; so |x_j| ≤ r_j, |u(x_j)| ≥ ce^{ψ(r_j)}.
*Inside:* for |x| ≤ r_j−τδ Lemma 2(iii) (r = r_j−τδ/2, α = τδ/2) and ψ(r_j−τδ/2) ≤ ψ(r_j)−N_jτδ/8 give, with (5.1), |u(x)| ≤ C(τδ)^{−(n+1)/2}e^{−N_jτδ/8}e^{ψ(r_j)} ≤ e^{−N_jτδ/16}|u(x_j)|. In particular r_j−τδ<|x_j| ≤ r_j.
*Near x_j:* for |x| ≤ r_j+δ/4 = ρ_j−δ/4: |u(x)| ≤ Cδ^{−(n+1)/2}e^{ψ(ρ_j)} ≤ Cδ^{−(n+1)/2}e^{5N_jδ/2}e^{ψ(r_j)}. By Lemma 1 in B(x_j,δ/4), u extends holomorphically to |z−x_j|<c'δ and |u| ≤ e^{3N_jδ}|u(x_j)| there (again (5.1)).

*Application of Proposition 8.* U(y) = u(x_j+c'δy)/|u(x_j)|, Q = 3N_jδ, e = x_j/|x_j|. Q ≥ Q_0 for Λ ≥ Λ_*. (a), (b) hold. (c): if |y|<1/4 and y·e ≤ −1/128, then
|x_j+c'δy| ≤ |x_j|+c'δ y·e+(c'δ)²|y|²/(2|x_j|) ≤ r_j−c'δ/128+(c'δ)²/8 ≤ r_j−c'δ/256 = r_j−τδ (as |x_j| ≥ 3/8 and c'δ ≤ 1/32), so |U(y)| ≤ e^{−N_jτδ/16} = e^{−aQ}. (d) is Lemma 3 for u in the balls B(x_j+c'δx,c'δs).
Hence |{u>0}∩B(x_j,c'δ)| ≥ c_1(c'δ)^n with c_1 = c_1(n). The balls B(x_j,c'δ) lie in {ρ_{j−1}<|x|<ρ_j} (c'+τ<1/2), so for different good j they are disjoint, and
|{u>0}∩B_1| ≥ 3q·c_1(c')^n(8q)^{−n} ≥ cq^{1−n} ≥ c_2(log Λ)^{1−n}. ∎

---

## 6. Proof of Theorem L

*Frequency and β.* For 5/4<r<2, N(r) ≥ N(1)/2, so by (2.1) ψ(r')−ψ(5/4) ≥ ½N(1)log(4r'/5)−1/4 for r' ∈ (5/4,2). As r'→2: ψ(r') ≤ log max_{B̄_2}|u|+C, while max_{B̄_1}|u| ≤ Ce^{ψ(5/4)}. Therefore N(1) ≤ C_6(1+β).

*Iteration.* Increase Λ_* so that (log Λ)³ ≤ Λ^{1/16} for Λ ≥ Λ_*. Put Λ_0 = max(C_6(1+β),Λ_*) and Λ_{k+1} = (log Λ_k)³ as long as Λ_k ≥ Λ_*. Let k ≥ 0 be the first index for which
(A) Λ_k ≥ Λ_* and N(2^{−k−1}) ≥ (log Λ_k)³, or (B) Λ_k<Λ_*.
For i<k: Λ_i ≥ Λ_*, N(2^{−i−1})<Λ_{i+1} and log Λ_{i+1} ≤ (1/16)log Λ_i. So k is finite, N(2^{−k}) ≤ Λ_k and log Λ_k ≤ 16^{−k}log Λ_0.
Case (A): Proposition 9 for u(2^{−k}·) and Λ = Λ_k gives |{u>0}∩B_{2^{−k}}| ≥ 2^{−kn}c_2(log Λ_k)^{1−n} ≥ c_2 2^{−kn}16^{k(n−1)}(log Λ_0)^{1−n} ≥ c_2(log Λ_0)^{1−n}, since n ≤ 4(n−1).
Case (B): k ≥ 1, Lemma 4 for u(2^{−k}·) gives |{u>0}∩B_{2^{−k}}| ≥ c(n,Λ_*)2^{−kn}; and 1 ≤ log Λ_{k−1} ≤ 16^{−(k−1)}log Λ_0, so 2^{−kn} ≥ 2^{−n}(log Λ_0)^{−n/4} ≥ 2^{−n}(log Λ_0)^{1−n}.
In both cases |{u>0}∩B_1| ≥ c(log Λ_0)^{1−n} ≥ c(log(3+β))^{1−n}. ∎

---

## 7. Lower bounds in P2, P1, P3

### 7.1. P2
v(x) = u(x/2), g = I, μ = 0. Theorem L for v is exactly P2, because {v>0}∩B_1 = 2({u>0}∩½𝔹) and β is the same number. ∎

### 7.2. P1
*Normal coordinates.* (p,x) ↦ exp_p(x) is real-analytic; using local analytic orthonormal frames and compactness of M there are r_0 ∈ (0,min(1,inj M)) and C_M such that for each p ∈ M the metric in normal coordinates at p extends holomorphically
to B_{r_0}^ℂ with ‖g(z)−I‖ ≤ C_M|z|, and g(x)x = x (Gauss lemma). Let κ = κ(n) be as in Theorem L and ρ_M = min(r_0/4,κ/(4C_M),κ). For λ ≥ 3 and 0<ρ ≤ ρ_M/√λ put u(x) = f(exp_p(ρx)), g^ρ(x) = g(ρx). Then Δ_{g^ρ}u+λρ²u = 0 and (g^ρ,ρ√λ) ∈ 𝒜(κ).

**Lemma 10 (Donnelly–Fefferman doubling; proof included).** There is C_M' = C_M'(M,g) such that for all eigenfunctions f with eigenvalue λ ≥ 3, all p ∈ M and 0<r ≤ ρ_M: max_{B̄(p,2r)}|f| ≤ e^{C_M'√λ}max_{B̄(p,r)}|f|.

*Proof.* Lemma 2(i),(ii) hold for h_p(x,t) = f(exp_p(ρ_Mx))e^{ρ_M√λt} (any μ ≥ 0; the condition u(0) = 0 was used only to exclude D(r) = 0, which is impossible when μ>0 and u ≢ 0). Let N_p, ψ_p be its frequency and ψ, let max_M|f| = 1 and m(p) = −log max_{B̄(p,ρ_M/2)}|f| ≥ 0. On |X| ≤ 2 the factor
e^{ρ_M√λt} lies in [e^{−2√λ},e^{2√λ}], and Lemma 1 for h_p (its operator Δ_g+∂_t² does not contain λ) gives Lemma 2(iii) for h_p. As in §6: N_p(1) ≤ C(ψ_p(2^-)−ψ_p(1)+1) ≤ C(√λ+m(p)), and since N_p(r) ≤ 2N_p(1) for r ≤ 1, for all 0<r ≤ ρ_M/2 the doubling exponent of f between B̄(p,r) and B̄(p,r/2) is
≤ ψ_p(2r/ρ_M)−ψ_p(r/(2ρ_M))+2√λ+C ≤ C(N_p(1)+√λ) ≤ C(√λ+m(p)) (Lemma 2(iii) twice, then (2.1)). If d(p,p') ≤ ρ_M/4, then B̄(p',ρ_M/2) ⊃ B̄(p,ρ_M/4), so m(p') ≤ C(√λ+m(p)). A chain of at most J_M such steps joins a point where |f| = 1 (m = 0) to any p. So m ≤ C_M√λ on M, which gives the claim for r ≤ ρ_M/4; for r ∈ [ρ_M/4,ρ_M] the claim follows from m ≤ C_M√λ. ∎

*Local bound.* If f(p) = 0, 0<ρ ≤ ρ_M/√λ, then β ≤ C_M'√λ for u and Theorem L gives (volume densities are comparable to 1)
(7.1) Vol({f>0}∩B(p,ρ)) ≥ c_M(log λ)^{1−n}ρ^n for every zero p of f and all 0<ρ ≤ ρ_M/√λ (λ ≥ 3).

*Zeros are dense at scale λ^{−1/2}.* If f has no zero in B(x,r), r ≤ r_0, then r ≤ C_Z/√λ, C_Z = C_Z(M,g). Indeed, let f>0 there, r'<r, φ = min(1,2(1−d(·,x)/r'))_+. Testing the equation with φ²/f,
λ∫φ² = ∫(2φ⟨∇f,∇φ⟩/f−φ²|∇f|²/f²) ≤ ∫|∇φ|² ≤ (4/r'²)Vol(B(x,r')), so λ ≤ C_M/r'².

*Conclusion.* Let D = B(x_0,R), R<inj M, {f>0}∩½D ≠ ∅. Vol(D) ≤ C_MR^n. Let C_7 = max(8(C_Z+ρ_M), 2C_Z inj(M)/r_0).
Case 1: R√λ ≥ C_7. Let d = (C_Z+ρ_M)·2/√λ ≤ R/4 and {y_i} a maximal d-separated subset of ½D; it has ≥ c_M(R√λ)^n elements. Each closed ball B̄(y_i,C_Z/√λ) contains a zero p_i (enlarge C_Z slightly; C_Z/√λ ≤ r_0), and the balls B(p_i,ρ_M/√λ) ⊂ B(y_i,d/2) are disjoint and lie in D. By (7.1) the volume of {f>0}∩D is
≥ c_M(R√λ)^n(log λ)^{1−n}λ^{−n/2} = c_M(log λ)^{1−n}R^n.
Case 2: R√λ<C_7. Let ρ = min(ρ_M/√λ,R/4) ≥ c_MR. If f has a zero p in B̄(x_0,3R/4), then B(p,ρ) ⊂ D and (7.1) gives the bound. If not, f has constant sign on the connected set B(x_0,3R/4), which contains a point of {f>0}; so f>0 there and the ratio is ≥ c_M. As log λ ≥ log 3>1, the bound follows. ∎

### 7.3. P3, lower bound
Let P be harmonic of degree N ≥ 2, P(0)>0. If P>0 on B_{1/4} the volume is ≥ |B_{1/4}|. Otherwise P(p) = 0 for some |p|<1/4. Let v(x) = P(p+x/4), x ∈ B̄_2. On each line through 0 v is a polynomial of degree ≤ N, so max_{B̄_2}|v| ≤ T_N(2)max_{B̄_1}|v| ≤ (2+√3)^Nmax_{B̄_1}|v| (T_N the Chebyshev polynomial), i.e. β ≤ 1.4N.
Theorem L (g = I) gives |{P>0}∩𝔹| ≥ 4^{−n}c(log(3+1.4N))^{1−n} ≥ c_n(log N)^{1−n}. ∎ This answers the question N227 affirmatively for every d>0 (n = 3).

---

## 8. Sharpness: P3 (upper bound) and P4

### 8.1. Harmonic polynomials with a thin positivity set (n ≥ 3)
**Proposition 11.** For every N ≥ 2 there is a harmonic polynomial P_N of degree N in ℝ^n with P_N(0)>0 and |{P_N>0}∩B_1| ≤ C_n(log N)^{1−n}.

*Proof (pole pushing).* Let 0<δ<1/20, p_j = (2δ+jδ/4)e_1, j = 0,1,…,J := ⌈16/δ⌉, so |p_J| ≥ 4. Let ℳ_j(m) be the space of functions Σ_{k≤m}|x−p_j|^{2−n−2k}Y_k(x−p_j), Y_k homogeneous harmonic polynomials of degree k. Start with w_0(x) = (4δ/|x−p_0|)^{n−2} ∈ ℳ_0(0). Two facts:
(F1) If w ∈ ℳ_j(m) and |w| ≤ T on |x−p_j| ≥ δ, then |w| ≤ C8^mT on |x−p_j| ≥ δ/4. (The k-th component of w on |x−p_j| = δ is a projection to spherical harmonics of degree k, hence ≤ C(k+1)^{n−2}T; for |x−p_j| ≥ δ/4 it is at most 4^{n−2+k} times larger. Sum over k ≤ m.)
(F2) If w ∈ ℳ_j(m), |w| ≤ S on |x−p_j| ≥ δ/4, then for each m' there is w' ∈ ℳ_{j+1}(m') with |w−w'| ≤ CS(3/4)^{m'} on |x−p_{j+1}| ≥ δ. (w is harmonic for |x−p_{j+1}|>δ/4 = |p_{j+1}−p_j| and vanishes at ∞, so it has an expansion in exterior harmonics about p_{j+1} there. On |x−p_{j+1}| = δ/2 we have |w| ≤ S, so the k-th term is ≤ C(k+1)^{n−2}S there and ≤ C(k+1)^{n−2}S2^{−k} for |x−p_{j+1}| ≥ δ. Cut at k = m'.)
Let m_0 = 0, m_j = L^j (j ≥ 1), L = L(n) a large integer, and let w_{j+1} ∈ ℳ_{j+1}(m_{j+1}) be obtained from w_j by (F2). Let T_j = sup{|w_j(x)|: |x−p_j| ≥ δ}; T_0 = 4^{n−2}. By (F1) |w_j| ≤ S_j := C8^{m_j}T_j on |x−p_j| ≥ δ/4 ⊃ {|x−p_{j+1}| ≥ δ/2}; so T_{j+1} ≤ (1+C)S_j,
T_j ≤ C^{j+1}8^{m_0+…+m_{j−1}} ≤ C^{j+1}8^{L^j}, and the error is
e_j = sup_{|x−p_{j+1}|≥δ}|w_j−w_{j+1}| ≤ C^{j+2}8^{2L^j}(3/4)^{L^{j+1}} ≤ 2^{−j−4} for all j ≥ 0, if L is large enough.
Finally w_J is harmonic in |x|<4 and |w_J| ≤ T_J for |x| ≤ 2; its expansion in homogeneous harmonic polynomials cut at degree m_{J+1} = L^{J+1} gives a harmonic polynomial W with |W−w_J| ≤ CT_J(3/4)^{L^{J+1}} ≤ 2^{−J−4} on B̄_1. So P := −1+W, of degree ≤ L^{J+1} ≤ L^{16/δ+2}, satisfies
|P−(−1+w_0)| ≤ 1/8 on B̄_1∖∪_{j≤J}B(p_j,δ).
At 0: |p_j| ≥ 2δ for all j and w_0(0) = 2^{n−2} ≥ 2, so P(0) ≥ 7/8. If |x−p_0| ≥ 8δ and x ∉ ∪B(p_j,δ), then w_0(x) ≤ 2^{2−n} ≤ 1/2 and P(x) ≤ −3/8. Hence {P>0}∩B_1 ⊂ B(p_0,8δ)∪{x ∈ B_1: dist(x,ℝe_1)<δ}, whose volume is ≤ C_nδ^{n−1}.
Given N > N(n), let δ = 32log L/log N (<1/20); then deg P ≤ N^{1/2}L²<N, and P_N = P+(1/8)Re(x_1+ix_2)^N has degree N, P_N(0) ≥ 7/8 and P_N<0 where P ≤ −3/8. So |{P_N>0}∩B_1| ≤ C_nδ^{n−1} = C_n(log N)^{1−n}. For 2 ≤ N ≤ N(n) any P_N works if C_n is large. ∎

With §7.3 this proves P3; for n = 3 the minimum has the exact order (log N)^{−2}.
*P2 is sharp too:* for large N P_N has a zero p ∈ B_{1/4} (otherwise the volume is ≥ |B_{1/4}|), and P̂(y) = P_N(p+y/2), y ∈ 𝔹, satisfies P̂(0) = 0, β ≤ 1.4N, |{P̂>0}∩𝔹| ≤ 2^n|{P_N>0}∩𝔹| ≤ C_n(log N)^{1−n}.

### 8.2. P4: round spheres
Let P̂ = Σ_{j=1}^NQ_j be the polynomial just constructed (Q_j homogeneous harmonic of degree j on ℝ^n, no constant term since P̂(0) = 0). For j ≤ N there is a homogeneous harmonic polynomial of degree N on ℝ^{n+1} ∋ (x,x_{n+1}) of the form
F_j = Q_j(x)Σ_ic_{j,i}|x|^{2i}x_{n+1}^{N−j−2i}, c_{j,0} = 1:
since Δ(|x|^{2i}Q_j) = 2i(2i+2j+n−2)|x|^{2i−2}Q_j, harmonicity is the recursion 2(i+1)(2i+2j+n)c_{j,i+1} = −(N−j−2i)(N−j−2i−1)c_{j,i}, which determines c_{j,i} and stops. On 𝕊^n near the north pole, x_{n+1} = (1−|x|²)^{1/2} and F_j = Q_j(x)(1+O_N(|x|²)).
Hence f_ε = Σ_jε^{−j}F_j|_{𝕊^n} is a spherical harmonic of degree N, eigenvalue λ_N = N(N+n−1), f_ε(pole) = 0, and f_ε(εy) → P̂(y) uniformly for |y| ≤ 1 as ε→0. In the coordinates x the geodesic ball D_ε of radius ε about the pole is {|x|<sin ε} and the volume density is 1+O(ε²).
Since |{P̂ = 0}| = 0, Vol({f_ε>0}∩D_ε)/Vol(D_ε) → |{P̂>0}∩𝔹|/|𝔹| ≤ C_n(log N)^{1−n} ≤ C_n(log λ_N)^{1−n}. Take ε = ε_N small. So P4 holds, with D_i centred at a zero of f_i; f_i takes both signs near that zero (it is a non-constant eigenfunction vanishing there, small balls), so
{f_i>0}∩½D_i ≠ ∅ and P1 applies to D_i. So the order in P1 is optimal in the class of real-analytic manifolds. ∎

---

## 9. Checks

* Linear u: β = log 2, half of the ball. Homogeneous harmonic polynomials of degree N: β = Nlog 2, all annuli are good for a fixed δ, and the proof gives volume ≥ c_n without a logarithm (consistent with the known quasi-symmetry at fixed scale).
* n = 2: Theorem L gives c/log(3+β), the sharp order of Nazarov–Polterovich–Sodin. n ≥ 3: the example of §8.1 is a tube; the bound cannot be improved.
* The claims are not vacuous or trivial: without u(0) = 0 (resp. {f>0}∩½D ≠ ∅) they fail (negative functions, discs inside a negative nodal domain).
* The threshold (log Λ)³ in Proposition 9 is needed because the passage from L² to L^∞ costs powers of 1/δ; the iteration of §6 removes it.
* Lemma 7 is where the one-variable structure is used. For real-analytic coefficients everything lives in a complex neighbourhood; for C^∞ metrics the function F is not available and the proof does not apply.
* Weakest points to audit first: Lemma 7 (the only non-standard lemma), Step 2 of Proposition 8 (the coordinate-by-coordinate doubling), and the iteration in §6.

## 10. Literature (P5)

**Verdict: VALID (21 December 2026).** Read in full text (relevant parts), with the numbering of the versions named:

1. *Nazarov–Polterovich–Sodin*, arXiv:math/0402412v2 (Amer. J. Math. 127 (2005)). Theorems 1.4 and 1.5 are for surfaces and 𝕊² only; Theorems 2.2 and 6.1 are planar. For n ≥ 3, §7.4 has only Vol({u>0}) ≥ c β^{1−n} for harmonic u, "very far from being sharp".
2. *Mangoubi*, arXiv:math/0703663v4 (Comm. PDE 33 (2008)), Theorem 1.2: (M^n,g) closed smooth, B a geodesic ball with {φ_λ = 0}∩½B ≠ ∅: Vol({φ_λ>0}∩B)/Vol(B) ≥ C_gλ^{−(n−1)/2}. This is the best bound in print for {f>0} on balls of all scales for n ≥ 3 that I found, also for
   real-analytic metrics. (At a fixed radius, Donnelly–Fefferman give a constant for real-analytic metrics; that is a different, non-uniform statement.)
3. *Logunov–Malinnikova*, review, arXiv:1908.01639, §3.5: states the question for harmonic functions in ℝ^n and records an answer for n = 2 only. *Muirhead–Wigman*, arXiv:2604.22567v2, §1.1: small-scale asymmetry quoted for d = 2 only.
4. One nodal domain, not the whole set {f>0}: *Chanillo–Logunov–Malinnikova–Mangoubi*, arXiv:2008.00677v1, Theorem 1.2 (volume of a component in B_{2r} meeting B_r: ≥ c min(λ^{−n/2}, r^n(√λ log λ)^{1−n})); *Charron–Mangoubi*, arXiv:2306.00159v2, Theorem 1.1, and *Charron*, arXiv:2608.01345v1 (inner radius near a maximum point).
   None of them gives a logarithmic bound for {f>0}∩D for all balls D.
5. *Wang*, arXiv:2609.11444 (unrefereed). v1 (10 Sep 2026) treats nodal volume only. v2 (22 Sep 2026) adds Theorem 1.6: n ≥ 3, u harmonic in a unit ball B, u(p) = 0 ⇒ ℋ^n({u>0}∩½B) ≥ c_n(log(1+𝒩))^{1−n}, i.e. P2, and Proposition 6.6 (entire harmonic functions showing that the order is sharp).
   No v3 today; no citing works (OpenAlex). It says: "No result for general variable-coefficient equations is asserted here"; eigenfunctions and spheres are not treated.

*What the preprint implies.* If correct: P2; the lower bound of P3 (reduction to a zero, as in the problem sheet N227) and its upper bound (cut the Taylor series of the functions of Prop. 6.6), neither stated there; P4 by the transplantation of [NPS, §6.2] (not stated). It does **not** imply P1: the only immediate reduction, the
harmonic function f(x)e^{√λt} in one more variable, is Euclidean only for flat metrics (for spheres use the homogeneous extension) and gives the weaker exponent −n. So the novelty of P4 is modest, that of P1 is real.
*Comparison of proofs* (looked at after §§1–8 were fixed; introduction and beginning of §6 only): the preprint uses zeros, fractional moments of the logarithmic gradient, the small-cube estimate of Donnelly–Fefferman and frequency layers. The proof above uses none of the first two; the two proofs are independent.

*Searches (21 Dec 2026).* (a) arXiv, submitted 1 Sep – 21 Dec 2026, complete lists: abstract contains "nodal" (math.AP: 65, math.SP: 18), "doubling index" (8), "positivity set" (26), "eigenfunctions" (math.SP: 78), "harmonic functions" (math.AP: 55); 218 different papers, titles and abstracts filtered for signs, positivity, asymmetry, nodal
sets and doubling, the remaining titles read. (b) arXiv without date limit: "local asymmetry", "quasi-symmetry", "sign distribution", "positivity set", each with "eigenfunctions"; "inner radius" with "nodal domain". (c) Complete lists of works citing NPS (57), Mangoubi 2008 (41), Charron–Mangoubi (6) and the preprint (0) in OpenAlex, titles read. (d) A web search.
(e) Text search for the same terms in arXiv:2608.15650, 2611.25952, 2611.29500, 2611.37097, 2612.11442. Nothing on P1 or P4 was found; "not found" is as strong as these searches.

*Reference versions of the two facts re-proved here:* the growth bound of Donnelly–Fefferman (Invent. Math. 93 (1988)) as stated in arXiv:2306.00159v2, Theorem 2.3: (M,g) closed Riemannian, −Δ_gu = λu, B = B(x,r), 2r<inj(M) ⇒ log_2(sup_{2B}|u|/sup_B|u|) ≤ C(M,g)√λ. Lemma 10 is this statement for
r ≤ ρ_M, which is all that is used. Holomorphic extension with estimates for fixed analytic coefficients: arXiv:1908.01639, §4.1 (Cauchy estimates with constants depending on the operator); Lemma 1 gives the uniformity over the class of metrics and over scales that is needed here.

## 11. Numerics (evidence only)

`code_blind_A/lp_tube.py`: n = 3, axisymmetric harmonic polynomials P of degree ≤ N with P(0) = 1 and P ≤ −1 on 𝔹 outside the tube T_w = {x_1>−w, |x'|<w}. w(N) = smallest half-width found by linear programming (double precision, cutting planes, bisection).
The last three columns are for the polynomial found for the slightly wider tube of half-width 1.03w(N) with maximal margin (≤ 3), re-evaluated with 60 digits off the tube; v = |{P>0}∩𝔹|.

| N | w(N) | w(N) log N | max of P off the tube | v | v (log N)² |
|---|---|---|---|---|---|
| 4 | 0.725 | 1.00 | −3.00 | 0.919 | 1.77 |
| 6 | 0.568 | 1.02 | −3.00 | 0.645 | 2.07 |
| 8 | 0.464 | 0.97 | −3.00 | 0.548 | 2.37 |
| 12 | 0.348 | 0.86 | −2.99 | 0.329 | 2.03 |
| 16 | 0.311 | 0.86 | −3.00 | 0.257 | 1.98 |
| 24 | 0.286 | 0.91 | −3.00 | 0.199 | 2.01 |
| 32 | 0.277 | 0.96 | −2.99 | 0.174 | 2.09 |
| 40 | 0.272 | 1.00 | −2.99 | 0.161 | 2.20 |

Consistent with Proposition 11 (v ≍ (log N)^{−2}). Limits: the range of log N is short (1.4 to 3.7), so this does not single out the rate; for the larger N, w(N) is only an upper bound for the best half-width, because near the threshold the coefficients become too large for double precision.
A first version of the program used a grid that was too coarse where the tube leaves the ball; the 60-digit check exposed this (P reached +40 between grid points), and the graded grid with cutting planes repaired it.
