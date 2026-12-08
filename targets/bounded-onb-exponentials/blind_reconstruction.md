# Blind reconstruction — target `bounded-onb-exponentials` (N187 = P054-Q1)

**Role:** blind reconstructor. **Level: 1** (only the hypotheses and the claimed conclusions were given; no key lemmas).
**Status of this file:** complete (verdict table in §7).

**Read:** `targets/ROLES.md`; `NOTE.md` §§1–3 only; `data/src/P054/main.tex` (introduction and §2, lines ~130–300);
standard literature (cited where used). **Not read:** `NOTE.md` §§4–6, `constructor_A.md`, `audit_hostile.md`, `code_A/`,
`code_hostile/`. Consequently the step "compare with the written proof" of the protocol is *not* done here: the only
comparison possible is with the claimed constants quoted in the task message.

Scratch numerics (evidence only, never used as proof) are in `code_blind/`.

## 0. Notation and three elementary tools

I = [0,1], 3I = [−1,2], e_ξ(x) = e^{iξx}. For a multiset ξ = (ξ_1,…,ξ_N), H(ξ) = span{x^m e^{iηx} : η ∈ ξ, m < mult(η)};
dim H(ξ) = N. A weight w is C-admissible if C^{-1}1_I ≤ w ≤ C 1_{3I} a.e.; a C-good pair is (w,(u_j)_{j≤N}) with w
C-admissible, (u_j) an orthonormal basis (ONB) of H in L²(w), and sup_I |u_j| ≤ C. Inner product ⟨f,g⟩_w = ∫ f ḡ w.

**(T1) Modulation.** Multiplication by e^{iηx} is a unitary map H(ξ) → H(ξ+η) in every L²(w) and preserves |u_j|. So the
base point (ξ_0, η, …) can always be dropped.

**(T2) Rescaling the weight.** Suppose w ≥ 0 is supported in 3I, w ≤ M on 3I, w ≥ m > 0 on I, and (u_j) is an L²(w)-ONB
of H with sup_I |u_j| ≤ S. Put λ = (Mm)^{-1/2}. Then (λw, (λ^{-1/2}u_j)) is a C-good pair with
  C = max( (M/m)^{1/2} , S (Mm)^{1/4} ).
Proof: λw ≤ λM = (M/m)^{1/2} on 3I, λw = 0 off 3I, λw ≥ λm = (m/M)^{1/2} on I; (λ^{-1/2}u_j) is an ONB of L²(λw);
sup_I λ^{-1/2}|u_j| ≤ S λ^{-1/2} = S (Mm)^{1/4}. ∎

**(T3) ℓ¹-controlled Gram perturbation.** Let f_1,…,f_N be a basis of H, w a weight with ⟨·,·⟩_w positive definite on H,
G_{kj} = ⟨f_j, f_k⟩_w, and suppose G = I + E with ‖E‖_{1→1} := max_j Σ_k |E_{kj}| ≤ ε < 1. Put
u_j = Σ_k (G^{-1/2})_{kj} f_k (G^{-1/2} the positive square root of G^{-1}). Then (u_j) is an L²(w)-ONB of H and for
every x
  |u_j(x)| ≤ (1−ε)^{-1/2} max_k |f_k(x)|.
Proof. ⟨u_j,u_l⟩_w = Σ_{k,m} (G^{-1/2})_{kj} \overline{(G^{-1/2})_{ml}} G_{mk} = (G^{-1/2} G G^{-1/2})_{lj} = δ_{lj}
(G^{-1/2} is Hermitian). E is Hermitian, so ‖E‖_{∞→∞} = ‖E‖_{1→1} and ‖E‖_{2→2} ≤ (‖E‖_{1→1}‖E‖_{∞→∞})^{1/2} ≤ ε < 1;
hence σ(E) ⊂ (−1,1) and G^{-1/2} = Σ_{n≥0} binom(−1/2,n) E^n (functional calculus; the series converges absolutely in
the submultiplicative norm ‖·‖_{1→1}). Since (−1)^n binom(−1/2,n) > 0,
‖G^{-1/2}‖_{1→1} ≤ Σ_n |binom(−1/2,n)| ε^n = (1−ε)^{-1/2}. Finally |u_j(x)| ≤ Σ_k |(G^{-1/2})_{kj}| max_k |f_k(x)|
≤ ‖G^{-1/2}‖_{1→1} max_k |f_k(x)|. ∎

## 1. H3 (coarse lattices): VALID, constant 1

**Claim.** If δ ≥ 2π/3 and Ξ ⊂ ξ_0 + δℤ is finite, then Ξ has a 1-good pair.

**Proof.** By (T1) take ξ_0 = 0, Ξ = {k δ : k ∈ K}, K ⊂ ℤ finite, |K| = N. Let T = 2π/δ ∈ (0,3] (the common period of all
e^{ikδx}), m = ⌈1/T⌉ ≥ 1 and L = mT. Then 1 ≤ L ≤ 3: if T ≥ 1 then m = 1 and L = T ≤ 3; if T < 1 then
L < 1 + T < 2. Put a = −(L−1)/2 and J = [a, a+L]. Since 1 ≤ L ≤ 3 we have −1 ≤ a ≤ 0 and 1 ≤ a+L = (L+1)/2 ≤ 2, so
I ⊂ J ⊂ 3I and w := 1_J satisfies 1_I ≤ w ≤ 1_{3I}, i.e. w is 1-admissible.
For k ≠ k' in K, e^{i(k−k')δx} has period T/|k−k'|, which divides L = mT, so ⟨e_{kδ}, e_{k'δ}⟩_w = ∫_a^{a+L} e^{i(k−k')δx}dx = 0;
and ‖e_{kδ}‖²_w = L. Hence u_k := L^{-1/2} e_{kδ} (k ∈ K) is an L²(w)-ONB of H(Ξ) (N orthonormal vectors in an
N-dimensional space), and |u_k(x)| = L^{-1/2} ≤ 1 for every real x. ∎

Remarks. (i) The bound holds on all of ℝ, not only on I. (ii) Nothing about the gaps is used: only Ξ − Ξ ⊂ δℤ and
2π/δ ≤ 3, i.e. that one full period (or an integer number of periods ≥ 1) fits in 3I around I.

## 2. H2 (separated frequencies): VALID, γ_0 = π(32/27)^{1/2} ≈ 3.4201, C = (3/2)^{1/2} ≈ 1.2247

**Claim.** If ξ_1 < … < ξ_N and ξ_{j+1} − ξ_j ≥ γ_0 := π(32/27)^{1/2} for all j, then Ξ has a (3/2)^{1/2}-good pair.
(The same proof works for every γ_0 ≥ 3.031 with the same C; see the remark.)

**Weight.** Let w_0(x) = (2/3)(1 − |2x−1|/3)_+, the triangle on 3I = [−1,2] with apex 2/3 at x = 1/2. Then
∫ w_0 = 1, 0 ≤ w_0 ≤ 2/3, w_0 = 0 off 3I, and on I (|x − 1/2| ≤ 1/2) w_0 ≥ (2/3)(1 − 1/3) = 4/9. Its Fourier transform is
  ŵ_0(ζ) := ∫ w_0(x) e^{−iζx} dx = e^{−iζ/2} ( sin(3ζ/4) / (3ζ/4) )²,
(the triangle (1 − |y|/L)_+ has transform L (sin(Lζ/2)/(Lζ/2))²; here L = 3/2 and height 2/3), so
|ŵ_0(ζ)| ≤ min(1, (4/(3|ζ|))²).

**Gram matrix.** With f_j = e_{ξ_j}: G_{kj} = ⟨f_j, f_k⟩_{w_0} = ŵ_0(ξ_k − ξ_j), G_{jj} = 1. Since the ξ's are increasing
with gaps ≥ γ_0, |ξ_k − ξ_j| ≥ |k−j|γ_0, and ζ ↦ (4/(3ζ))² is decreasing, so for each j
  Σ_{k≠j} |G_{kj}| ≤ 2 Σ_{m≥1} 16/(9 m² γ_0²) = (32/(9γ_0²))(π²/6) = 16π²/(27γ_0²) =: ε.
For γ_0² = 32π²/27, ε = 1/2. (G is positive definite: distinct exponentials are linearly independent on I and w_0 > 0 there.)

**Basis.** By (T3), u_j = Σ_k (G^{-1/2})_{kj} f_k is an L²(w_0)-ONB of H with |u_j(x)| ≤ (1−ε)^{-1/2} = √2 for all x.

**Constant.** Apply (T2) with M = 2/3, m = 4/9, S = √2: λ = (Mm)^{-1/2} = (27/8)^{1/2},
(M/m)^{1/2} = (3/2)^{1/2}, S(Mm)^{1/4} = √2 (8/27)^{1/4} ≈ 1.0434 < (3/2)^{1/2}. Hence (λw_0, λ^{-1/2}u_j) is a
(3/2)^{1/2}-good pair. ∎

Remark (slack in γ_0). The binding constraint is S(Mm)^{1/4} ≤ (3/2)^{1/2}, i.e. (1−ε)^{-1} ≤ (3/2)(27/8)^{1/2} ≈ 2.7557,
i.e. ε ≤ 0.6371, i.e. γ_0 ≥ (16π²/(27·0.6371))^{1/2} ≈ 3.030. So γ_0 = 3.031 also works with C = (3/2)^{1/2}.
The claimed pair (γ_0, C) = (π(32/27)^{1/2}, (3/2)^{1/2}) is reproduced exactly (ε = 1/2).
Numerics (`code_blind/h2_check.py`, 300 random sets, N ≤ 120, all gaps ≥ γ_0, half of them equally spaced): the actual
ε ≤ 0.222 and the resulting constant is exactly (3/2)^{1/2} (limited by the weight, not by the sup term ≤ 1.0434).

## 3. H1 (arithmetic progressions): VALID, C = (9/8)^{1/4} ≈ 1.0299, weight independent of N

**Claim.** For every N ≥ 1, ξ_0 ∈ ℝ, δ > 0, Ξ = {ξ_0 + jδ : 0 ≤ j < N} has a (9/8)^{1/4}-good pair, with a weight
depending only on δ. (This is *better* than the claimed (π/√3)^{1/2} ≈ 1.347.)

By (T1) take ξ_0 = 0. If δ ≥ 2π/3, §1 (H3) gives a 1-good pair (weight 1_J independent of N). From now on 0 < δ < 2π/3.

### 3.1 Cited facts on orthogonal polynomials on the unit circle (B. Simon, *OPUC*, Part 1, AMS 2005)
For a nontrivial probability measure μ on ∂𝔻 let Φ_n be the monic orthogonal polynomials, Φ_n^*(z) = z^n \overline{Φ_n(1/z̄)}.
- (F1) Szegő recursion and norm formula (§1.5): Φ_{n+1}(z) = zΦ_n(z) − ᾱ_n Φ_n^*(z) with α_n ∈ 𝔻 (the Verblunsky
  coefficients), and ‖Φ_n‖_{L²(μ)} = Π_{k<n} (1−|α_k|²)^{1/2}.
- (F2) Verblunsky's theorem (§1.7): every sequence in 𝔻^ℕ is the coefficient sequence of exactly one μ.
- (F3) Geronimus' theorem (§3.1) + Schur's theorem (§1.3): with F_μ(z) = ∫ (e^{iθ}+z)/(e^{iθ}−z) dμ(θ) and the Schur
  function f_μ(z) = z^{-1}(F_μ−1)/(F_μ+1), the Schur parameters of f_μ (γ_0 = f(0), f_{k+1} = (f_k − γ_k)/(z(1 − γ̄_k f_k)),
  γ_k = f_k(0)) are exactly α_k; a Schur function that is not a finite Blaschke product is determined by its Schur
  parameters.
- (F4) (Fatou/Herglotz) μ(∂𝔻) = F_μ(0) and the absolutely continuous part of μ is Re F_μ(e^{iθ}) dθ/2π (radial limits).

### 3.2 Lemma G (Geronimus measure with α_n ≡ −a). Let 0 < a < 1, ρ = (1−a²)^{1/2}, θ_a = 2 arcsin a ∈ (0,π).
The measure μ_a with all Verblunsky coefficients equal to −a is
  dμ_a = W_a(θ) dθ/2π on the arc Γ_a = {e^{iθ} : θ_a ≤ θ ≤ 2π−θ_a},  W_a(θ) = (sin²(θ/2) − a²)^{1/2} / ((1−a) sin(θ/2)),
with no mass elsewhere.

*Proof.* Let R(z) be the branch of ((1−z)² + 4a²z)^{1/2} with R(0) = 1; the radicand z² − 2(1−2a²)z + 1 vanishes only at
e^{±iθ_a} ∈ ∂𝔻, so R is analytic in 𝔻 and continuous on the closed disc. Put f_a(z) = ((1−z) − R(z))/(2az) (removable
singularity at 0, f_a(0) = −a since R(z) = 1 + (2a²−1)z + O(z²)). It solves a z f² − (1−z) f − a = 0, which is exactly the
statement that the Schur iterate (f_a + a)/(z(1 + a f_a)) equals f_a: all Schur parameters of f_a are −a.
Boundary values. For z = e^{iθ}, 1 − z = −2i e^{iθ/2} sin(θ/2) and R² = −4 e^{iθ}(sin²(θ/2) − a²).
On the open band B_a = {θ_a < θ < 2π−θ_a} (where s := sin(θ/2) > a), R = −2i e^{iθ/2} S with S := (s² − a²)^{1/2}: the two
continuous square roots are ±2i e^{iθ/2}S, and the sign is fixed at θ = π, where R(−1) = 2ρ > 0 (R is real and positive on
[−1,0] because (1+r)² − 4a²r > 0). Hence z f_a = −i e^{iθ/2} D/a with D = s − S = a²/(s+S), so |z f_a| = a/(s+S) < 1 on B_a.
On the complementary open arc (s < a), R = ±2e^{iθ/2}(a²−s²)^{1/2} and |z f_a| = (s² + a² − s²)^{1/2}/a = 1.
By the maximum principle |z f_a| ≤ 1 in 𝔻, so by Schwarz' lemma |f_a| ≤ 1: f_a is a Schur function, and not a finite
Blaschke product (|f_a| < 1 on B_a). By (F2) let μ be the measure with α_n ≡ −a; by (F3) f_μ = f_a, so
F_μ = (1 + z f_a)/(1 − z f_a). On B_a, with ζ = i e^{iθ/2} D: F_μ = (a − ζ)/(a + ζ), so
  Re F_μ = (a² − D²)/|a + ζ|²,  a² − D² = 2SD,  |a+ζ|² = a² + D² − 2aDs = 2Ds − 2aDs = 2Ds(1−a)
(using a² + D² = 2sD), i.e. Re F_μ = S/((1−a)s) = W_a(θ). By (F4) μ ≥ W_a 1_{B_a} dθ/2π. Total mass:
  ∫_{B_a} W_a dθ/2π = (1/(π(1−a))) J(a),  J(a) := ∫_{φ_a}^{π−φ_a} (sin²φ − a²)^{1/2}/sin φ dφ  (φ_a = arcsin a),
and J(0) = π, J'(a) = −a ∫_{φ_a}^{π−φ_a} dφ/(sin φ (sin²φ − a²)^{1/2}) = −a ∫_{−π/2}^{π/2} dt/(1 − (1−a²) sin² t) = −π
(substitute cos φ = (1−a²)^{1/2} sin t), so J(a) = π(1−a) and the a.c. part already has mass 1 = μ(∂𝔻) = F_μ(0).
Hence μ = μ_a. ∎
(Numerical check, `code_blind/geronimus_check.py`: total mass 1 to 1e-25; the recursion polynomials below are
orthonormal in L²(μ_a) to 3e-13 for a ∈ {0.1, 0.5, 0.9, 0.99, 0.999}.)

### 3.3 Lemma P (explicit orthonormal polynomials and a uniform bound). With μ_a as above, κ = ((1−a)/(1+a))^{1/2}, and
for θ ∈ B_a, s = sin(θ/2), ψ ∈ (0,π) defined by cos ψ = cos(θ/2)/ρ (possible since |cos(θ/2)| < ρ ⟺ s > a):
  φ_n(e^{iθ}) = e^{inθ/2} [ cos nψ + (sin nψ / sin ψ)(a cos ψ + iκ s) ],    n ≥ 0,
are the orthonormal polynomials of μ_a, and for every n ≥ 0
  |φ_n(e^{iθ})|² ≤ (1−a) s / (s − a).
*Proof.* By (F1) with α_n = −a, (Φ_{n+1}, Φ_{n+1}^*)ᵀ = T (Φ_n, Φ_n^*)ᵀ, T = [[z, a],[az, 1]], Φ_0 = Φ_0^* = 1, and
φ_n = Φ_n/ρ^n. For z = e^{iθ}, T = ρ e^{iθ/2} B with B = ρ^{-1}[[e^{iθ/2}, a e^{−iθ/2}],[a e^{iθ/2}, e^{−iθ/2}]],
det B = 1, tr B = 2cos(θ/2)/ρ = 2cos ψ. Cayley–Hamilton (B² = 2cosψ B − I) gives by induction
B^n = U_{n−1}(cos ψ) B − U_{n−2}(cos ψ) I with U_k(cos ψ) = sin((k+1)ψ)/sin ψ. So
φ_n e^{−inθ/2} = [B^n(1,1)ᵀ]_1 = (sin nψ · q − sin(n−1)ψ)/sin ψ with q = (e^{iθ/2} + a e^{−iθ/2})/ρ = (1+a)cos ψ + iκ s;
inserting sin(n−1)ψ = sin nψ cos ψ − cos nψ sin ψ gives the formula. Writing p = a cot ψ, r = κ s / sin ψ,
|φ_n|² = (cos nψ + p sin nψ)² + r² sin² nψ = vᵀQv, v = (cos nψ, sin nψ), Q = [[1, p],[p, p²+r²]], so
|φ_n|² ≤ λ_max(Q) = (τ + (τ² − 4r²)^{1/2})/2 with τ = 1 + p² + r². Using sin²ψ = (s²−a²)/ρ², cos²ψ = (1−s²)/ρ²:
p² = a²(1−s²)/(s²−a²), r² = (1−a)² s²/(s²−a²), τ = 2(1−a)s²/(s²−a²), τ² − 4r² = 4(1−a)²a²s²/(s²−a²)², hence
λ_max = (1−a)s(s+a)/(s²−a²) = (1−a)s/(s−a). ∎
(Numerically the bound is attained in the limit over n; checked for n < 3000, ratio ≤ 1 + 3e-11.)

### 3.4 The construction for 0 < δ < 2π/3
Let a = cos(3δ/4) ∈ (0,1); then θ_a = 2 arcsin(cos(3δ/4)) = π − 3δ/2. Let θ(x) = π + δ(x − 1/2): it maps 3I bijectively onto
[θ_a, 2π−θ_a] and I onto [π−δ/2, π+δ/2]. Since e^{ijδx} = e^{ij(δ/2−π)} e^{ijθ(x)},
H = {P(e^{iθ(x)}) : deg P ≤ N−1}. Define
  w(x) = (δ/2π) W_a(θ(x)) for x ∈ 3I, w = 0 otherwise;   u_n(x) = φ_n(e^{iθ(x)}), 0 ≤ n < N.
Change of variables θ = θ(x) gives ∫ F(e^{iθ(x)}) w(x) dx = ∫ F dμ_a for every continuous F, so (u_n)_{n<N} is an
L²(w)-ONB of H (orthonormal by Lemma P, N vectors, dim H = N).
Bounds. Put y = x − 1/2, so s = sin(θ(x)/2) = cos(δy/2) and w = (δ/(2π(1−a))) (1 − a²/s²)^{1/2}, increasing in s.
- On 3I: s ≤ 1, so w ≤ M := (δ/2π) ρ/(1−a) = (δ/2π) cot(3δ/8).
- On I: |y| ≤ 1/2, s ≥ c := cos(δ/4) > a, so w ≥ m := (δ/(2π(1−a))) (1 − a²/c²)^{1/2}, and by Lemma P
  (s ↦ s/(s−a) decreasing) sup_I |u_n|² ≤ S² := (1−a)c/(c−a), for all n.
- Ratio: (M/m)² = (1−a²)c²/(c²−a²). With u = c² ∈ (3/4,1) and a = cos(3δ/4) = c(4c²−3), i.e. a² = u(4u−3)²:
  1 − a² = (1−u)(4u−1)² and c² − a² = u(1 − (4u−3)²) = 8u(1−u)(2u−1), so (M/m)² = (4u−1)²/(8(2u−1)). Its derivative has
  the sign of (4u−1)(4u−3) > 0, hence (M/m)² < 9/8 (the value at u = 1, i.e. δ → 0).
- Sup term: S²(Mm)^{1/2} ≤ S² M = (δ/2π) ρ c/(c−a) ≤ (δ/2π)(3δ/4)/(2 sin(δ/2) sin(δ/4)) ≤ π/(3√3) ≈ 0.6046, using
  ρ = sin(3δ/4) ≤ 3δ/4, c ≤ 1, c − a = 2 sin(δ/2) sin(δ/4), and (concavity of sin) sin(δ/2) ≥ (3√3/2π)(δ/2) for δ/2 ≤ π/3,
  sin(δ/4) ≥ (3/π)(δ/4) for δ/4 ≤ π/6.
By (T2), (λw, λ^{-1/2}u_n) with λ = (Mm)^{-1/2} is a C(δ)-good pair, C(δ) = max((M/m)^{1/2}, S(Mm)^{1/4})
≤ max((9/8)^{1/4}, (π/(3√3))^{1/2}) = (9/8)^{1/4}. The weight depends on δ only. ∎

Consistency checks. As δ → 0 the construction converges (after the affine change t = (2x−1)/3) to the semicircle weight
(4/(3π))(1−t²)^{1/2} on 3I with the Chebyshev polynomials U_n(t) (|U_n(cos φ)| ≤ 1/sin φ ≤ 3/√8 on I), which is the
polynomial case; at δ = 2π/3, a = 0, w ≡ 1/3 on 3I and u_n = e^{inθ}, matching H3. Numerically
(`code_blind/h1_check.py`, 26 values of δ, n < 1500): the closed forms for M, m, S² are attained, the u_n are orthonormal to
1e-11, sup_δ C(δ) = 1.029884 = (9/8)^{1/4} (approached as δ → 0), and S(Mm)^{1/4} ≤ 0.681.

## 4. H4 (closure under limits): VALID; polynomials: VALID with C = 1

**Claim.** Let ξ^{(k)}, ξ be multisets of N real points (with multiplicity), ξ^{(k)} → ξ as sorted vectors in ℝ^N. If
every H(ξ^{(k)}) has a C-good pair, then H(ξ) has a C-good pair (same C).

**Proof.** *Step 1 (a common parametrization).* For a multiset η let p_η(λ) = Π_j (λ − iη_j) = λ^N + Σ_{r<N} c_r(η)λ^r;
c(η) ∈ ℂ^N is a continuous function of η (elementary symmetric functions of the roots). By the classical theory of linear
ODEs with constant coefficients, H(η) is exactly the solution space of p_η(d/dx) f = 0 (roots iη_j of multiplicity m give
x^s e^{iη_j x}, s < m). Let A(c) be the companion matrix, so that F = (f, f', …, f^{(N−1)})ᵀ solves F' = A(c)F, and put
  Φ_η : ℂ^N → H(η),  Φ_η(v)(x) = [exp((x − 1/2) A(c(η))) v]_1.
By existence and uniqueness for the initial value problem at x = 1/2, Φ_η is a linear bijection. Since c ↦ exp(tA(c)) is
continuous uniformly in |t| ≤ 3/2,
  (∗) sup_{x∈3I} |Φ_η(v)(x) − Φ_{η'}(v')(x)| ≤ ‖e^{tA(c(η))} − e^{tA(c(η'))}‖_{sup_{|t|≤3/2}} |v| + K|v − v'|
(K a bound for ‖e^{tA(c(η'))}‖ on a compact set of η'), so (η, v) ↦ Φ_η(v)|_{3I} is jointly continuous into C(3I).
*Step 2 (uniform coercivity).* Let 𝒦 = {ξ} ∪ {ξ^{(k)}: k ≥ 1}, compact. The map (η, v) ↦ ‖Φ_η(v)‖_{L²(I)} is continuous on
𝒦 × {|v| = 1} (compact) and positive there (a nonzero element of H(η) is real-analytic, so it does not vanish a.e. on I).
So ‖Φ_η(v)‖_{L²(I)} ≥ c_0|v| for all η ∈ 𝒦, v ∈ ℂ^N, with c_0 > 0.
*Step 3 (compactness).* Let (w_k, (u_j^{(k)})_{j≤N}) be C-good pairs for H(ξ^{(k)}) and write u_j^{(k)} = Φ_{ξ^{(k)}}(v_j^{(k)}).
As |u_j^{(k)}| ≤ C on I, ‖u_j^{(k)}‖_{L²(I)} ≤ C, so |v_j^{(k)}| ≤ C/c_0. The restrictions w_k|_{3I} lie in
𝒜 = {w ∈ L²(3I) : C^{-1}1_I ≤ w ≤ C a.e.}, a bounded, closed, convex — hence weakly compact — subset of the Hilbert space
L²(3I). Passing to a subsequence, w_k ⇀ w ∈ 𝒜 weakly in L²(3I) and v_j^{(k)} → v_j for every j. Extended by 0 off 3I, w is
C-admissible (w_k = 0 a.e. off 3I for every k).
*Step 4 (limit).* Put u_j = Φ_ξ(v_j) ∈ H(ξ). By (∗), u_j^{(k)} → u_j uniformly on 3I; hence sup_I |u_j| ≤ C and
  |⟨u_j^{(k)}, u_l^{(k)}⟩_{w_k} − ⟨u_j, u_l⟩_w| ≤ 3C sup_{3I}|u_j^{(k)} \overline{u_l^{(k)}} − u_j ū_l| + |∫_{3I} u_j ū_l (w_k − w)| → 0
(the last term by weak convergence, u_j ū_l ∈ L²(3I)). So ⟨u_j, u_l⟩_w = δ_{jl}; N orthonormal vectors in the N-dimensional
space H(ξ) form an ONB, and (w, (u_j)) is a C-good pair. ∎
Remark. The same proof shows that, for a *fixed* weight w_0, the property "H has an L²(w_0)-ONB bounded by C on I" is closed
under limits (skip the weight extraction).

**Polynomials, two proofs.** e^{iηx}P_{N−1} = H(η, …, η); by (T1) take η = 0.
(a) Via H4 + H1: the progressions (jδ_k)_{j<N}, δ_k ↓ 0, converge to (0,…,0) and have (9/8)^{1/4}-good pairs (§3); by H4,
P_{N−1} has a (9/8)^{1/4}-good pair.
(b) **Directly with C = 1 (and the fixed weight w = 1_{3I}).** w = 1_{3I} is 1-admissible. With t = (2x−1)/3,
q_n(x) = ((2n+1)/3)^{1/2} P_n(t), n < N, is an L²(3I)-ONB of P_{N−1} (∫_{−1}^{2} P_nP_m(t) dx = (3/2)·2δ_{nm}/(2n+1)).
For x ∈ I, t = cos θ with |t| ≤ 1/3, so sin θ ≥ (8/9)^{1/2}. The Bernstein–Szegő inequality (Szegő, *Orthogonal
Polynomials*, Thm 7.3.3): (sin θ)^{1/2}|P_n(cos θ)| < (2/(πn))^{1/2} for n ≥ 1, 0 ≤ θ ≤ π, gives for n ≥ 1
  |q_n(x)|² < ((2n+1)/3)(2/(πn))(9/8)^{1/2} = (2n+1)/(√2 π n) ≤ 3/(√2π) < 0.676,
and |q_0| = 3^{−1/2}. Hence sup_I |q_n| < 0.83 < 1 for all n: (1_{3I}, (q_n)) is a 1-good pair for every N. ∎
(Numerically, `code_blind/legendre_check.py`: max_{n ≤ 20000} sup_I |q_n| = 0.6709.) So the claimed C = 1 is reproduced;
note it does not come out of H4 + H1 (which only gives (9/8)^{1/4}) but from the Legendre bound.

## 5. H5 (polynomial clusters with large gaps): VALID, g ≥ 8 n_*² (self-contained) or g ≥ 7 n_*^{9/4} (Landau), C = (9/8)^{1/4}

**Claim.** Let η_1 < … < η_K, n_i ≥ 1, n_* = max n_i, H = ⊕_i e^{iη_i x} P_{n_i−1} (= H of the multiset with η_i of
multiplicity n_i; N = Σ n_i). If η_{i+1} − η_i ≥ g for all i, where g ≥ 8 n_*² (or g ≥ 7 n_*^{9/4}), then H has a
(9/8)^{1/4}-good pair.

**Weight and block basis.** t = (2x−1)/3, w(x) = (4/(3π))(1−t²)^{1/2} on 3I, 0 elsewhere; f_{i,k}(x) = e^{iη_i x} U_k(t),
0 ≤ k < n_i (U_k Chebyshev of the 2nd kind, U_k(cos φ) = sin((k+1)φ)/sin φ). The f_{i,k} span H, and N = dim H.
- Within a block: ⟨f_{i,l}, f_{i,k}⟩_w = (4/(3π))(3/2)∫_{−1}^{1} U_kU_l(1−t²)^{1/2}dt = δ_{kl}.
- Across blocks (i ≠ i', D = η_{i'} − η_i, Λ = 3D/2, using x = (3t+1)/2):
  ⟨f_{i',l}, f_{i,k}⟩_w = e^{iD/2}(2/π) I_{kl}(Λ),  I_{kl}(Λ) := ∫_{−1}^{1} U_k(t)U_l(t)(1−t²)^{1/2} e^{iΛt} dt.
- On I: |t| ≤ 1/3, so |f_{i,k}| = |U_k(t)| ≤ (1−t²)^{−1/2} ≤ (9/8)^{1/2}.
- w ≤ M := 4/(3π) on 3I and w ≥ m := (4/(3π))(8/9)^{1/2} on I, so (M/m)^{1/2} = (9/8)^{1/4}.

**Lemma U (exact cross terms).** With m_j = |k−l| + 2j,
  I_{kl}(Λ) = (π/Λ) Σ_{j=0}^{min(k,l)} i^{m_j} (m_j+1) J_{m_j+1}(Λ),   and Σ_{j=0}^{min(k,l)} (m_j+1) = (k+1)(l+1).
*Proof.* With t = cos φ, I_{kl} = ∫_0^π sin((k+1)φ) sin((l+1)φ) e^{iΛcos φ} dφ = (1/2)∫_0^π [cos((k−l)φ) − cos((k+l+2)φ)]
e^{iΛ cos φ} dφ. By Jacobi–Anger, ∫_0^π cos(mφ) e^{iΛ cos φ} dφ = π i^m J_m(Λ) (m ≥ 0 integer). Hence
I_{kl} = (π/2)[i^{m_0}J_{m_0} − i^{k+l+2}J_{k+l+2}], which telescopes over m = m_0, m_0+2, …, k+l:
i^m J_m − i^{m+2}J_{m+2} = i^m (J_m + J_{m+2}) = i^m (2(m+1)/Λ) J_{m+1} (recurrence J_{ν−1} + J_{ν+1} = (2ν/Λ)J_ν).
The sum identity is Σ_{j=0}^{μ}(|k−l| + 2j + 1) = (μ+1)(|k−l| + μ + 1) = (min+1)(max+1). ∎
(The factor 1/Λ is what produces the decay |Λ|^{−3/2}; no delicate cancellation is needed. Numerically checked against
quadrature to 3e-13, `code_blind/h5_check.py`.)

**Lemma B (uniform Bessel bound, self-contained).** For integers ν ≥ 0 and Λ > 0 with ν + 2^{1/4}Λ^{1/2} ≤ Λ/√2:
|J_ν(Λ)| ≤ (2^{11/4}/π) Λ^{−1/2} =: B Λ^{−1/2}, B ≈ 2.1413.
*Proof.* Bessel's integral J_ν(Λ) = (1/π)∫_0^π cos(νφ − Λ sin φ)dφ, so |J_ν(Λ)| ≤ π^{−1}|∫_0^π e^{if}|, f(φ) = νφ − Λ sin φ,
f'(φ) = ν − Λ cos φ strictly increasing on [0,π]. Let μ = 2^{1/4}Λ^{1/2} and E = {φ : |f'(φ)| < μ}, an interval on which
cos φ ∈ ((ν−μ)/Λ, (ν+μ)/Λ) ⊂ [−1/√2, 1/√2] (hypothesis), so E ⊂ [π/4, 3π/4] where |d cos φ/dφ| ≥ 1/√2; hence
|E| ≤ √2·2μ/Λ. [0,π]∖E is at most two intervals on which f' is monotone of constant sign with |f'| ≥ μ; on each,
integration by parts gives |∫ e^{if}| ≤ 1/|f'(a)| + 1/|f'(b)| + |1/f'(a) − 1/f'(b)| ≤ 2/μ. Total
|∫_0^π e^{if}| ≤ 2√2 μ/Λ + 4/μ = (2^{7/4} + 2^{7/4})Λ^{−1/2} = 2^{11/4}Λ^{−1/2}. ∎
(Numerically the true sup of |J_ν(Λ)|Λ^{1/2} over this range, ν ≤ 60, Λ ≤ 4000, is 0.887; Lemma B is crude but enough.)

**Off-diagonal bound.** Let i ≠ i'. Then |Λ| = (3/2)|η_i − η_{i'}| ≥ (3/2)|i−i'| g ≥ 12 n_*² (g ≥ 8n_*²), and the orders
ν = m_j + 1 ≤ k + l + 1 ≤ 2n_* − 1. Lemma B applies (J_ν(−Λ) = (−1)^ν J_ν(Λ)): Λ ↦ Λ/√2 − 2^{1/4}Λ^{1/2} is increasing for
Λ ≥ 1 and at Λ = 12n² equals 8.485n² − 4.120n ≥ 2n − 1 for all n ≥ 1. By Lemma U,
  |⟨f_{i',l}, f_{i,k}⟩_w| ≤ (2/π)(π/|Λ|)(k+1)(l+1) B|Λ|^{−1/2} = 2B (k+1)(l+1) |Λ|^{−3/2}.
For a fixed column (i,k) (k+1 ≤ n_*, Σ_{l<n_{i'}}(l+1) ≤ n_*(n_*+1)/2):
  Σ_{(i',l): i'≠i} |G_{(i',l),(i,k)}| ≤ B n_*²(n_*+1) Σ_{i'≠i} ((3/2)|i−i'|g)^{−3/2} ≤ κ_0 n_*²(n_*+1) g^{−3/2},
  κ_0 = 2ζ(3/2)(2/3)^{3/2} B ≈ 6.0899.
With g ≥ 8n_*² and n_*+1 ≤ 2n_*: ε := ‖G − I‖_{1→1} ≤ 2κ_0/8^{3/2} ≈ 0.5383.

**Conclusion.** By (T3) the u = G^{−1/2}-transform of (f_{i,k}) is an L²(w)-ONB of H with
sup_I |u| ≤ (1−ε)^{−1/2}(9/8)^{1/2} =: S. By (T2), C = max((9/8)^{1/4}, S(Mm)^{1/4}), and
S(Mm)^{1/4} = (1−ε)^{−1/2}·(9/8)^{1/2}(4/(3π))^{1/2}(8/9)^{1/8} = (1−ε)^{−1/2}·0.68089 ≤ 0.68089/(0.4617)^{1/2} ≈ 1.0021
< (9/8)^{1/4} ≈ 1.0299. (The sup term stays below (9/8)^{1/4} as long as ε ≤ 0.5629.) Hence a (9/8)^{1/4}-good pair. ∎

**Variant reproducing the claimed threshold g ≥ 7 n_*^{9/4}.** Replace Lemma B by Landau's bound
|J_ν(x)| ≤ c_L x^{−1/3}, c_L = 0.785746…, valid for all ν > 0, x > 0 (L. J. Landau, *Bessel functions: monotonicity and
bounds*, J. London Math. Soc. (2) 61 (2000) 197–215; numerically sup_x |J_0(x)|x^{1/3} = 0.78575, attained near x ≈ 0.8).
Then |⟨f_{i',l}, f_{i,k}⟩_w| ≤ 2c_L (k+1)(l+1)|Λ|^{−4/3} and
ε ≤ 2c_L ζ(4/3)(2/3)^{4/3} n_*²(n_*+1) g^{−4/3} ≈ 3.2956 n_*²(n_*+1) g^{−4/3}. For g ≥ 7n_*^{9/4}, g^{4/3} ≥ 7^{4/3}n_*³ ≈ 13.39 n_*³,
so ε ≤ 3.2956·2/13.39 ≈ 0.4922 ≤ 0.5629, and again C = (9/8)^{1/4}. So the claimed statement (g ≥ 7n_*^{9/4}, C ≈ 1.03) is
reproduced exactly. The self-contained Lemma B gives the better exponent 2: the hypothesis g ≥ 8n_*² is implied by
g ≥ 7n_*^{9/4} whenever n_* ≥ 2 (7n^{1/4} ≥ 8.32), so for n_* ≥ 2 the claim follows without Landau's bound; only the case
n_* = 1 with 7 ≤ g < 8 uses it (Lemma B alone gives n_* = 1 for g ≥ 7.76).

Numerics (`code_blind/h5_check.py`, `h5_convention_check.py`; Gram entries from Lemma U, verified against quadrature to
4e-13, and the resulting basis verified orthonormal): for n_* ∈ {1,2,3,5,8}, K ∈ {2,5,9} equal-size clusters and
g = 8n_*², the actual ε ≤ 0.111 (bound 0.30–0.54) and the final constant is (9/8)^{1/4} in every case; even at g = 2n_*²
(outside the proven range) the construction still gives (9/8)^{1/4} in all tested cases (ε ≤ 0.82).

## 6. External results relied upon, and caveats for the auditors

Every proof above is complete modulo the following classical results (hypotheses checked where used):
1. (H1) OPUC theory, Simon, *OPUC* Part 1: Szegő recursion and ‖Φ_n‖ = Π(1−|α_k|²)^{1/2}; Verblunsky's theorem; Geronimus'
   theorem (Schur parameters of f_μ = Verblunsky coefficients of μ) and uniqueness of a Schur function with given Schur
   parameters; Fatou/Herglotz (a.c. part = boundary values of Re F_μ, total mass = F_μ(0)). Only the identification of
   μ_a (Lemma G) uses them; Lemma P and §3.4 are then explicit computations. Lemma G is moreover confirmed numerically
   (orthonormality of the recursion polynomials in L²(μ_a) to 3e-13, which also excludes any singular part), and its
   support arc {|sin(θ/2)| ≥ |α|} is the one of the textbook "Geronimus polynomials" example. The absence of a point mass
   is proved here directly (total mass of the a.c. part = 1), not taken from the literature.
2. (H4(b)) Bernstein–Szegő inequality for Legendre polynomials, Szegő, *Orthogonal Polynomials*, Thm 7.3.3. There is
   slack (0.83 < 1), but a weaker form like |P_n(cos θ)| ≤ (π/(2n))^{1/2}/sin θ from the Laplace integral would NOT
   suffice (it gives ≈ 1.085 for large n); the sharp-constant form is needed for C = 1.
3. (H5) Bessel's integral and Jacobi–Anger (standard); Landau's bound only for the variant g ≥ 7n_*^{9/4} at n_* = 1.
4. Elementary: Fourier transform of a triangle (H2), the binomial series (T3), weak compactness in L² and continuous
   dependence for linear ODEs (H4).

Caveats / remarks.
- No statement was found false or ill-posed. All quantifiers are as stated: the constants are absolute, the H1 weight
  depends on δ only (not on N, ξ_0), the H2/H5 weights are fixed (triangle, semicircle), and the H3/H4(b) weights are
  indicators of intervals.
- H1 is obtained with a *better* constant than claimed: (9/8)^{1/4} ≈ 1.0299 versus (π/√3)^{1/2} ≈ 1.347. Since I did not
  read the written proof I cannot say where the claimed constant comes from; note that (π/(3√3))^{1/2} appears as my bound
  for the sup term in §3.4, so the claimed constant may be an unoptimized version of the same Geronimus construction (an
  inference, not checked). A better constant than claimed is not an error in the claim.
- H5: my self-contained threshold has exponent 2 (better than the claimed 9/4); the claimed threshold itself is reproduced
  exactly via Landau's Bessel bound.
- Side observation (relevant to "Problem A(w_0)"): for polynomials the *fixed* weight w_0 = 1_{3I} works with C = 1 (§4(b));
  for H2/H5 the fixed triangle/semicircle weights work. For APs my weight depends on δ.

## 7. Verdicts (level 1, blind; written proof NOT compared — not read, per instructions)

| Statement | Verdict | Constant obtained here | Claimed | Key idea |
|---|---|---|---|---|
| H1 (APs) | VALID | C = (9/8)^{1/4} ≈ 1.0299 (δ < 2π/3); C = 1 (δ ≥ 2π/3); weight depends only on δ | (π/√3)^{1/2} ≈ 1.347 | z = e^{iδx} maps 3I onto an arc; take the Geronimus measure (α_n ≡ −a, a = cos(3δ/4)) whose support is exactly that arc; its OPUC are explicit and uniformly bounded on the middle third; rescale the weight |
| H2 (separated) | VALID | γ_0 = π(32/27)^{1/2} ≈ 3.4201 (also γ_0 = 3.031), C = (3/2)^{1/2} | same | triangle weight, ŵ = O(ζ^{-2}); ℓ¹-Gram perturbation: ‖G^{-1/2}‖_{1→1} ≤ (1−ε)^{-1/2}, ε = 1/2 |
| H3 (coarse lattices) | VALID | C = 1 | 1 | w = 1_J with J ⊃ I an interval of length (integer) × period 2π/δ ≤ 3; normalized exponentials are orthonormal |
| H4 (limits) | VALID | same C | — | ODE (initial-data) parametrization of H(ξ) continuous in ξ, uniform coercivity, weak compactness of admissible weights |
| H4, polynomials | VALID | C = 1 (w = 1_{3I}) | 1 | orthonormal Legendre on 3I + Bernstein–Szegő inequality: sup_I < 0.83 |
| H5 (clusters) | VALID | g ≥ 8n_*² (self-contained) or g ≥ 7n_*^{9/4} (Landau), C = (9/8)^{1/4} ≈ 1.0299 | g ≥ 7n_*^{9/4}, C = 1.03 | semicircle weight, Chebyshev-U blocks; exact cross terms (π/Λ)Σ i^m(m+1)J_{m+1}(Λ); van der Corput bound \|J_ν(Λ)\| ≤ 2.14Λ^{-1/2}; ℓ¹-Gram perturbation |

Level: 1 throughout (no lemma statements were needed).

