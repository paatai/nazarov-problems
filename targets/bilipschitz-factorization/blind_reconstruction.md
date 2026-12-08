# Blind reconstruction — N082 = P034-Q2, statements H1–H5

**Role:** blind reconstructor. **Level 1** (only the original hypotheses and the claimed conclusions were given; no lemma
statements and no proofs). **Date:** Dec 8, 2026.

**Material read:** `targets/ROLES.md`; `NOTE.md` sections 0–3 only; the source `data/src/P034/main.tex` (Section 3, Lemmas 3.3–3.4,
Section 7.1); published literature from memory (cited below). **Not read:** `NOTE.md` §4–6, `constructor_A.md`, `audit_hostile.md`,
`code_A/`. Consequently the step "compare with the written proof" of the protocol is **not** done here; it is left to the
coordinator.

Scratch code (evidence only, never proof): `code_blind/check_h2_h3_h4.py` and `code_blind/check_identities.py` (output
summarized in §7).

## Verdicts

| Statement | Verdict | Key idea |
|---|---|---|
| H1 forced phase | **VALID** (as stated; needs the implicit hypothesis "u nonconstant"). It is a tautology. The reading "κ real" is **false** (counterexample in §1.3). | Put κ := μ_h u_z / conj(u_z) on {u_z ≠ 0}; that set has full measure because the critical points of u are isolated (Bers–Vekua similarity principle). |
| H2 one critical point | **VALID** | h^n = z^n + b z̄^n gives h_z = (z/h)^{n−1} and h_z̄ = b(z̄/h)^{n−1}, and (1−\|b\|)\|z\|^n ≤ \|h\|^n ≤ (1+\|b\|)\|z\|^n. |
| H3 plane waves | **VALID** | Explicit solution h = z + λ^{−1} Log(1 + b(λ/λ̄)e^{−2i Im(λz)}), with h_z = 1/(1 + b(λ/λ̄)e^{−2i Im λz}). |
| H4 ring with a gap | **VALID** | Stokes plus residues: B_E(conj G/G)(z_0) = Σ_{G(ζ)=0} conj(𝒢(ζ)) Res_ζ [1/(G(w)(w−z_0)^2)] with 𝒢' = G, 𝒢(z_0) = 0. The boundary term on ∂E vanishes for every disc E. Roots-of-unity sums then give 1 − H_N and 1/N − 1/(N−1). |
| H5 NPS map not uniformly bi-Lipschitz | **VALID** (independent soft proof using standard qc facts; it does not use H4) | Blow-up at a point z_1 with m(z_1) ≠ 0 along explicit Bessel-type solutions turns a uniform bound into a uniform bound for f^{b conj(P')/P'} over all polynomials P. Runge polynomials P'_N → 1/(1−w) off the ray [1,∞) give coefficients converging a.e. to b(1−w)/(1−w̄). The limit map is the radial stretch 1 + (w−1)\|w−1\|^{2b/(1−b)}, which is not bi-Lipschitz. |

## Conventions

∂ = ∂_z = ½(∂_x − i∂_y), ∂̄ = ∂_z̄ = ½(∂_x + i∂_y), dA = Lebesgue measure. For a real function u, u_z̄ = conj(u_z). For a map h that is
differentiable at a point, ‖Dh‖ = |h_z| + |h_z̄| and ℓ(Dh) = min_{|e|=1}|Dh·e| = ||h_z| − |h_z̄||. A homeomorphism h of a domain is
K-quasiconformal (K-qc), K ≥ 1, iff h ∈ W^{1,2}_loc and |h_z̄| ≤ k|h_z| a.e. with k = (K−1)/(K+1) (analytic definition, equivalent to
the geometric one: Lehto–Virtanen [LV, Ch. IV §1–2], Ahlfors [A, Ch. II]). Then J_h = |h_z|² − |h_z̄|² > 0 a.e., so h_z ≠ 0 a.e., and
μ_h := h_z̄/h_z is defined a.e. with |μ_h| ≤ k. For an orientation-reversing homeomorphism this fails, which is why H1 assumes
orientation preserving.

References. [A] L. V. Ahlfors, *Lectures on Quasiconformal Mappings*, 2nd ed., AMS University Lecture Series 38, 2006.
[AB] L. V. Ahlfors, L. Bers, Riemann's mapping theorem for variable metrics, Ann. of Math. 72 (1960) 385–404.
[LV] O. Lehto, K. I. Virtanen, *Quasiconformal Mappings in the Plane*, 2nd ed., Springer 1973.
[AIM] K. Astala, T. Iwaniec, G. Martin, *Elliptic Partial Differential Equations and Quasiconformal Mappings in the Plane*,
Princeton 2009. [V] I. N. Vekua, *Generalized Analytic Functions*, Pergamon 1962 (similarity principle; also L. Bers,
*Theory of Pseudo-Analytic Functions*, 1953). [R] W. Rudin, *Real and Complex Analysis*, 3rd ed., Thm 13.9 (Runge).

---

## 1. H1 (forced phase)

**Statement.** Let (φ, U, h) be an admissible factorization of F (so φ > 0 solves Δφ + qφ = 0, U is harmonic in h(𝔻), h is a
homeomorphism of 𝔻 onto a domain, and F = φ·(U∘h)). Assume h is an orientation-preserving K-qc homeomorphism, and put u := F/φ. Then
μ_h = κ·conj(u_z)/u_z a.e. for some measurable κ with |κ| ≤ (K−1)/(K+1).

### 1.1 Lemma (critical points of u are isolated)
u = F/φ ∈ C^∞(𝔻): elliptic regularity gives F, φ ∈ C^∞ because q ∈ C^∞, and φ > 0. A direct computation gives
div(φ²∇u) = φΔF − FΔφ = φ(−qF) − F(−qφ) = 0. Put a := φ² and f := a·u_z. For real u one computes
Re(f_z̄) = ¼ div(a∇u) = 0 and Im(f_z̄) = ¼(a_y u_x − a_x u_y). Substituting u_x = (f + f̄)/a and u_y = i(f − f̄)/a gives

  f_z̄ = (a_z̄/(2a))·f − (a_z/(2a))·f̄ =: A f + B f̄,  A, B ∈ C^∞(𝔻).

By the similarity principle (Bers; Vekua [V, Ch. III]), on every disc D' ⋐ 𝔻 one has f = e^{s}·Φ with s continuous (even Hölder)
and Φ holomorphic. Hence either f ≡ 0 on D', or the zeros of f in D' are isolated. 𝔻 is connected, so either u_z ≡ 0 (u constant)
or the critical set {u_z = 0} is discrete in 𝔻, in particular a null set. (This is the sentence "its critical points are isolated"
in the proof of Lemma 3.4 of the source.)

### 1.2 Proof of H1
Assume u is nonconstant, which is necessary for the statement to make sense (see Remark (a)). Since h is K-qc and orientation
preserving, μ_h is defined a.e. with |μ_h| ≤ k := (K−1)/(K+1) a.e. Define

  κ := μ_h · u_z / conj(u_z) on {u_z ≠ 0},  κ := 0 on {u_z = 0}.

κ is measurable, because μ_h is measurable and u_z is continuous. Moreover |κ| = |μ_h| ≤ k a.e., and κ·conj(u_z)/u_z = μ_h on
{u_z ≠ 0}, which has full measure by 1.1. ∎

Note that the admissibility of the factorization was used only through "u nonconstant". The chain rule is not needed.

### 1.3 Remarks
(a) **Degenerate case.** If F = cφ, then u ≡ c and conj(u_z)/u_z is undefined everywhere. In that case (φ, U ≡ c, h) is admissible for
*every* homeomorphism h, so no statement about μ_h is possible. H1 therefore needs the (implicit) hypothesis that F is not a constant
multiple of φ.

(b) **The phase is not forced in the sense "κ real". This reading is FALSE.** Counterexample: take q ≡ 0, φ ≡ 1, F(z) = x = Re z
(so u = x, u_z = ½ and conj(u_z)/u_z = 1), and h(x+iy) = x + i(y + ε sin x) with 0 < ε < 1. Then h is a homeomorphism of ℂ, with
inverse (ξ, η) ↦ (ξ, η − ε sin ξ), and Jacobian 1. Take U(ξ+iη) = ξ, which is harmonic, so that U∘h = x = F. Hence (1, U, h) is
admissible. Here h_z = (2 + iε cos x)/2 and h_z̄ = iε cos x/2, so μ_h = iε cos x/(2 + iε cos x) and h is K-qc with
(K−1)/(K+1) ≤ ε/2. But κ = μ_h is not real on 𝔻, where cos x > 0. The same can be done for every q and every F with u
nonconstant: write U = Re W locally and post-compose h with W^{-1}∘S∘W, where S(ξ+iη) = ξ + i(η + εψ(ξ,η)) and ψ is a bump supported
in a small disc on which W is injective. This map preserves U, because Re∘S = Re, so admissibility is kept. For suitable ψ it makes
κ non-real on a set of positive measure (as in the explicit example, by the composition formula for Beltrami coefficients).

(c) **What admissibility really constrains.** Since h(𝔻) is simply connected, U = Re W with W holomorphic. Then w := W∘h = u + iv
(v real) satisfies w_z̄ = μ_h w_z, i.e. μ_h = (conj u_z + i conj v_z)/(u_z + i v_z). Writing v_z = ρ u_z gives
κ = (1 + i ρ̄)/(1 + iρ). This has |κ| < 1 iff Im ρ < 0, and then κ is real iff Re ρ = 0. ρ is subject to the integrability
condition that Re(ρ u_z dz) = ½dv be exact. The NPS choice is ρ = −iφ², which gives κ = m = (1−φ²)/(1+φ²). H1 records only |κ| ≤ k and carries no
information beyond the definition of K-qc.

---

## 2. H2 (one critical point, uniform in the order)

**Statement.** k ≥ 0, n = k+1, |b| < 1 (b ∈ ℂ). h(z) = z(1 + b(z̄/z)^n)^{1/n} (principal branch), h(0) = 0. Then h is a
homeomorphism of ℂ, μ_h = b(z̄/z)^k a.e., and h is L-bi-Lipschitz on ℂ with L = (1+|b|)/(1−|b|).

**Proof.** For z ≠ 0 we have |b(z̄/z)^n| = |b| < 1, so 1 + b(z̄/z)^n lies in the disc D(1,|b|), which is contained in the right
half-plane. Therefore the principal power is well defined and h ∈ C^∞(ℂ∖{0}). With z = re^{iθ},

  h(re^{iθ}) = r·Ψ(θ),  Ψ(θ) = e^{iθ}(1 + b e^{−2inθ})^{1/n},

and |Ψ(θ)|^n = |1 + be^{−2inθ}| ∈ [1−|b|, 1+|b|]. So |h(z)| ≤ (1+|b|)^{1/n}|z|, and h is continuous at 0.

*Algebraic identity.* Since ((1+x)^{1/n})^n = 1 + x for the principal power, h^n = z^n + b z̄^n on ℂ∖{0}. Applying ∂ and ∂̄
(h ≠ 0 off 0):

  n h^{n−1} h_z = n z^{n−1},  n h^{n−1} h_z̄ = n b z̄^{n−1},

so h_z = (z/h)^{n−1}, h_z̄ = b(z̄/h)^{n−1}, and μ_h = h_z̄/h_z = b(z̄/z)^{n−1} = b(z̄/z)^k on ℂ∖{0}.

*Homeomorphism.* We have arg Ψ(θ) = θ + (1/n)Arg(1 + be^{−2inθ}), where Arg takes values in (−π/2, π/2) and is continuous and
2π-periodic in θ. Hence arg Ψ increases by exactly 2π over a period. Writing β = be^{−2inθ},

  d/dθ arg Ψ = 1 + (1/n) Im[(−2in)β/(1+β)] = 1 − 2 Re[β/(1+β)] ≥ 1 − 2|b|/(1+|b|) = (1−|b|)/(1+|b|) > 0.

Here Re[β/(1+β)] = 1 − Re[1/(1+β)] ≤ 1 − 1/(1+|b|), because 1/(1+β) ranges over the disc with diameter [1/(1+|b|), 1/(1−|b|)].
So θ ↦ arg Ψ(θ) is an increasing homeomorphism of ℝ/2πℤ. Then h maps the ray of direction θ bijectively and increasingly
(r ↦ r|Ψ(θ)|) onto the ray of direction arg Ψ(θ), and h(0) = 0. Thus h is a bijection of ℂ. Its inverse
ρe^{iω} ↦ (ρ/|Ψ(θ(ω))|)e^{iθ(ω)}, with θ(ω) = (arg Ψ)^{−1}(ω), is continuous. So h is a homeomorphism of ℂ, and it is smooth off 0.

*Bi-Lipschitz.* From (1−|b|)|z|^n ≤ |h|^n ≤ (1+|b|)|z|^n we get |z/h| ∈ [(1+|b|)^{−1/n}, (1−|b|)^{−1/n}]. Hence on ℂ∖{0}:

  ‖Dh‖ = (1+|b|)|z/h|^{n−1} ≤ (1+|b|)(1−|b|)^{−(n−1)/n} ≤ (1+|b|)/(1−|b|) = L,
  ℓ(Dh) = (1−|b|)|z/h|^{n−1} ≥ (1−|b|)(1+|b|)^{−(n−1)/n} ≥ (1−|b|)/(1+|b|) = 1/L.

h is continuous on ℂ and C^1 off 0 with ‖Dh‖ ≤ L. Integrating along segments (perturb a segment through 0 and pass to the limit)
gives |h(z_1) − h(z_2)| ≤ L|z_1 − z_2|. Likewise h^{−1} is C^1 off 0 with ‖Dh^{−1}‖ = 1/ℓ(Dh)∘h^{−1} ≤ L, so h^{−1} is L-Lipschitz.
L does not depend on k. (h is Lipschitz, so h ∈ W^{1,∞}_loc and h is K-qc with K = L.) ∎

Remark. In fact h = Φ^{−1}∘(Φ + bΦ̄) with Φ(z) = z^n, Φ' = n z^k. This is the general recipe of §3: for μ = b·conj(Φ')/Φ', a
local solution is Φ^{−1}∘(Φ + bΦ̄).

---

## 3. H3 (plane waves)

**Statement.** λ ∈ ℂ∖{0}, |b| < 1. The equation h_z̄ = b e^{−2i Im(λz)} h_z has a homeomorphic solution h of ℂ which is
(1+|b|)/(1−|b|)-bi-Lipschitz, for every λ.

**Proof.** Put E(z) := e^{−2i Im(λz)}. Since −2i Im(λz) = −(λz − λ̄z̄), we have E = e^{λ̄z̄ − λz}, E_z = −λE and E_z̄ = λ̄E. Let
b' := bλ/λ̄ (so |b'| = |b|) and define

  h(z) := z + λ^{−1} Log(1 + b'E(z)).

The principal Log is smooth because |b'E| = |b| < 1. Then

  h_z = 1 + λ^{−1}·(−λb'E)/(1+b'E) = 1/(1+b'E),  h_z̄ = λ^{−1}·λ̄b'E/(1+b'E) = bE/(1+b'E),

so h_z̄ = bE·h_z, as required. Moreover |h_z| ∈ [1/(1+|b|), 1/(1−|b|)] and |h_z̄| = |b||h_z|, hence

  ‖Dh‖ = (1+|b|)|h_z| ≤ (1+|b|)/(1−|b|) = L,  ℓ(Dh) = (1−|b|)|h_z| ≥ (1−|b|)/(1+|b|) = 1/L.

*Homeomorphism.* h ∈ C^∞(ℂ) and J_h = (1−|b|²)|h_z|² > 0, so h is a local diffeomorphism. Also
|h(z) − z| ≤ |λ|^{−1} sup|Log(1 + b'E)| < ∞, so h is proper. A proper local homeomorphism ℂ → ℂ is a covering map, and since ℂ is
simply connected it is a homeomorphism. Since ℂ is convex, ‖Dh‖ ≤ L gives the upper Lipschitz bound, and ‖Dh^{−1}‖ ≤ L gives the
lower one. L does not depend on λ. ∎

Remark. E = conj(G)/G with G = e^{λz}. With Φ = e^{λz}/λ (so Φ' = G), h = Φ^{−1}∘(Φ + bΦ̄), where the branch of the logarithm
is chosen so that h(z) − z is bounded; this is the recipe of §2. E is the phase conj(u_z)/u_z of u = 2 Re Φ (u_z = e^{λz}).

---

## 4. H4 (ring with a gap)

Notation: B_Eν(z_0) := −(1/π) lim_{ε→0} ∬_{E∖D(z_0,ε)} ν(w)(w − z_0)^{−2} dA(w).

### 4.1 Lemma (residue formula; independence of E)
Let G be a polynomial, G ≢ 0, of degree d ≥ 0, with zero set Z, and ν := conj(G)/G (defined off Z, |ν| = 1). Let z_0 ∉ Z and let E
be an open disc with Z ∪ {z_0} ⊂ E. Let 𝒢 be the primitive of G with 𝒢(z_0) = 0, and put R(w) := 1/(G(w)(w − z_0)²). Then the limit
defining B_Eν(z_0) exists, and

  **B_Eν(z_0) = Σ_{ζ ∈ Z (distinct)} conj(𝒢(ζ)) · Res_{w=ζ} R(w).**

In particular B_Eν(z_0) does not depend on E.

*Proof.* Put Ψ := conj(𝒢)·R. Ψ is C^∞ on ℂ∖(Z ∪ {z_0}), and there ∂̄Ψ = conj(G)·R = ν(w)(w − z_0)^{−2}, because R is
holomorphic there. Fix small ε, δ > 0 and Ω := E ∖ (D̄(z_0, ε) ∪ ⋃_{ζ∈Z} D̄(ζ, δ)). Stokes (∬_Ω ∂̄Ψ dA = (1/2i)∮_{∂Ω} Ψ dw,
with circles oriented counterclockwise) gives

  ∬_Ω ν(w)(w−z_0)^{−2} dA = (1/2i)[∮_{∂E} − ∮_{|w−z_0|=ε} − Σ_ζ ∮_{|w−ζ|=δ}] Ψ dw.

(i) *∂E term = 0, for every such disc.* Let E = D(c, ρ). On ∂E, w̄ = c̄ + ρ²/(w − c), so Ψ(w) = 𝒢^*(c̄ + ρ²/(w−c))·R(w) =: M(w),
where 𝒢^*(t) := conj(𝒢(t̄)) is the polynomial with conjugated coefficients. M is rational, with poles only at c, at Z and at z_0,
all inside E. As w → ∞, M(w) = O(1)·O(|w|^{−d−2}) = O(|w|^{−2}). Hence ∮_{∂E} M dw = ∮_{|w|=T} M dw → 0 as T → ∞, so it is 0.

(ii) *Zeros.* Near ζ ∈ Z of multiplicity p we have 𝒢(w) = 𝒢(ζ) + O(|w−ζ|^{p+1}), because 𝒢' = G vanishes to order p, and
R = O(|w−ζ|^{−p}). So ∮_{|w−ζ|=δ} Ψ dw = 2πi conj(𝒢(ζ)) Res_ζ R + O(δ²).

(iii) *z_0.* On |w − z_0| = ε we have conj(𝒢(w)) = conj(G(z_0))(w̄ − z̄_0) + O(ε²) and R = (w−z_0)^{−2}(1/G(z_0) + O(ε)), so
Ψ = (conj G(z_0)/G(z_0))·ε²(w − z_0)^{−3} + O(1). The first term has zero integral, so ∮_{|w−z_0|=ε} Ψ dw = O(ε).

The integrand ν(w)(w − z_0)^{−2} is bounded near Z. Letting δ → 0 and then ε → 0 gives
∬_{E∖D(z_0,ε)} ν(w)(w−z_0)^{−2} dA → −π Σ_ζ conj(𝒢(ζ)) Res_ζ R. Multiplying by −1/π gives the formula. The right-hand side
does not involve E. (Changing the normalization of 𝒢 by a constant c adds c̄·Σ_{all poles} Res R = c̄·(−Res_∞ R) = 0, once the pole
at z_0 is included; so the general form is Σ_{p ∈ Z∪{z_0}} conj(𝒢(p)) Res_p R for any primitive 𝒢.) If E is a closed disc
with some zeros on ∂E, the same value results, by dominated convergence from slightly larger discs, because the integrand is
bounded near Z. ∎

Sanity check of the lemma: for G(w) = w, z_0 ≠ 0 the formula gives B(w̄/w)(z_0) = conj(−z_0²/2)·z_0^{−2} = −½(z̄_0/z_0)². This agrees
with the classical computation C(w̄/w) = z̄²/(2z), B = ∂C = −½(z̄/z)², where C is the Cauchy transform −(1/π)∬ν(w)(w−z)^{−1}dA.
(Splitting the disc at |w − a| = |a| and averaging angularly gives a wrong value: the principal value at z_0 does not commute with
that splitting.)

### 4.2 Roots-of-unity sums
Let ζ_j = e^{2πij/N}, 1 ≤ j ≤ N−1 (the zeros of G_N, all simple), and T(a) := Σ_{j=1}^{N−1} ζ_j^a/(1 − ζ_j), a ∈ ℤ, which is
N-periodic in a. Then:
- T(0) = (N−1)/2, since 1/(1−ζ) + 1/(1−ζ̄) = 1 for |ζ| = 1, ζ ≠ 1, and j ↦ N−j conjugates.
- T(a) − T(a+1) = Σ_j ζ_j^a = N·𝟙[N | a] − 1.

Hence T(1) = −(N−1)/2 and T(a+1) = T(a) + 1 for 1 ≤ a ≤ N−1, i.e. **T(a) = a − (N+1)/2 for 1 ≤ a ≤ N**.

### 4.3 z_0 = 1
R(w) = 1/(G_N(w)(w−1)²) = 1/((w^N − 1)(w − 1)), so Res_{ζ_j} R = 1/(Nζ_j^{N−1}(ζ_j − 1)) = ζ_j/(N(ζ_j − 1)).
𝒢(w) = Σ_{m=1}^N (w^m − 1)/m (𝒢' = G_N, 𝒢(1) = 0), so conj(𝒢(ζ_j)) = Σ_{m=1}^N ζ_j^{−m}/m − H_N. Then

  Bν_N(1) = (1/N) Σ_{m=1}^N (1/m) Σ_j ζ_j^{1−m}/(ζ_j − 1) − (H_N/N) Σ_j ζ_j/(ζ_j − 1).

By periodicity and 4.2, Σ_j ζ_j^{1−m}/(ζ_j−1) = −T(N+1−m) = m − (N+1)/2 for 1 ≤ m ≤ N, and Σ_j ζ_j/(ζ_j−1) = −T(1) = (N−1)/2. So

  Bν_N(1) = (1/N)[N − (N+1)H_N/2] − (N−1)H_N/(2N) = **1 − H_N**.

### 4.4 z_0 = 0
R(w) = (w − 1)/((w^N − 1)w²), so Res_{ζ_j} R = (ζ_j − 1)/(Nζ_j^{N+1}) = (1 − ζ_j^{−1})/N. 𝒢(w) = Σ_{m=1}^N w^m/m (𝒢(0) = 0). Then

  Bν_N(0) = (1/N) Σ_{m=1}^N (1/m) Σ_j (ζ_j^{−m} − ζ_j^{−m−1}) = Σ_{m=1}^N (1/m)(𝟙[N|m] − 𝟙[N|m+1]) = **1/N − 1/(N−1)** (N ≥ 2).

### 4.5 Conclusion
B_Eν_N(z_0) is independent of E by 4.1, Bν_N(1) = 1 − H_N and Bν_N(0) = 1/N − 1/(N−1). Since |1 − H_N| ≥ log(N+1) − 1 → ∞,
sup_{G, z_0} |B(conj G/G)(z_0)| = ∞ (B understood as B_E for a disc E containing the zeros and z_0). Numerically confirmed for
N = 2, 3, 5, 8 by direct quadrature on two different discs, and for N up to 200 via the residue formula (§7). ∎

Remark (relation with H5). Formally (in L^p), B_Eν is the first variation in b of ∂_z f^{bνχ_E}:
∂_z f^{bνχ_E} = 1 + b·B(νχ_E) + O(b²). The value ≈ −log N at the "gap" point 1
reflects the fact that, inside the unit disc, G_N(w) = (1 − w^N)/(1 − w) → 1/(1 − w). So ν_N ≈ (1 − w)/(1 − w̄) there, which is
the phase of a *radial stretch centred at 1*, integrated over a half-annulus 1/N ≲ |w − 1| ≲ 1. This gives
(1/π)∬_{half-annulus}|w−1|^{−2} dA ≈ log N. §5 turns this heuristic into a proof without any first-order expansion. The pole of
1/(1 − w) is produced, in the limit, by Runge polynomials instead of G_N.

---

## 5. H5 (the NPS map is not uniformly bi-Lipschitz)

### 5.0 Setting and the statement proved
λ ∈ ℝ∖{0}, q ≡ λ, and φ > 0 is a fixed solution of Δφ + λφ = 0 in 𝔻. Examples: φ = J_0(√λ|z|) for 0 < λ < j_{0,1}², and
φ = I_0(√(−λ)|z|) for λ < 0. Smallness of λ is used only to have such a φ. Put m := (1−φ²)/(1+φ²) ∈ C^∞(𝔻), with |m| < 1.
For a real solution F of ΔF + λF = 0 in 𝔻 with u := F/φ nonconstant, put μ_F := m·conj(u_z)/u_z (defined a.e. by 1.1). An
**NPS map for F** is any homeomorphism h of 𝔻 onto a domain (in particular onto 𝔻, with any normalization) with h ∈ W^{1,2}_loc(𝔻)
and h_z̄ = μ_F h_z a.e. in 𝔻.

**Theorem 5 (H5, slightly stronger).** For every L < ∞ there is a real solution F of ΔF + λF = 0 in 𝔻 (even in ℂ), with F/φ
nonconstant, such that no NPS map for F is L-bi-Lipschitz on ½𝔻. More precisely, for every L and every disc D(z_1, s) ⊂ ½𝔻 with
φ(z_1) ≠ 1, there is such an F (depending on L, z_1, s) for which no NPS map is L-bi-Lipschitz even on D(z_1, s).

### 5.1 Standard facts used (with references)
- **(Q1) Measurable Riemann mapping theorem** [AB], [A, Ch. V], [LV, Ch. V]. For measurable μ on ℂ with ‖μ‖_∞ < 1 there is a
  unique qc homeomorphism f^μ of ℂ with f_z̄ = μ f_z a.e., f(0) = 0 and f(1) = 1.
- **(Q2) Uniqueness up to conformal maps** (see e.g. [LV, Ch. IV], [A, Ch. II, V], [AIM, Ch. 5]). If f, g are qc homeomorphisms of a domain Ω onto
  domains with μ_f = μ_g a.e., then g∘f^{−1} is conformal on f(Ω). The composition formula makes g∘f^{−1} 1-qc, and 1-qc maps are
  conformal (Weyl's lemma).
- **(Q3) Continuity under a.e. convergence** (see e.g. [A, Ch. V], [LV, Ch. IV–V], [AIM, Ch. 5]). If ‖μ_j‖_∞ ≤ k < 1 and μ_j → μ a.e. on ℂ, then
  f^{μ_j} → f^μ locally uniformly on ℂ, and also (f^{μ_j})^{−1} → (f^μ)^{−1} locally uniformly.
  - Inverses: the normalized K-qc maps of ℂ form a normal family whose limits are K-qc [LV, Ch. II §5]. Any subsequential limit g
    of f_j^{−1} satisfies g∘f^μ = id, by equicontinuity and f_j^{−1}∘f_j = id.
  - Sketch of the main part: subsequential limits g of f^{μ_j} exist by normality and are qc. On a disc Δ write
    f^{μ_j} = Φ_j∘S_j, where S_j = z + C(ω_j) is the principal solution for μ_jχ_Δ, ω_j = (I − μ_jχ_Δ𝔅)^{−1}(μ_jχ_Δ), 𝔅 is the
    Beurling transform, and Φ_j is conformal on S_j(Δ) by (Q2). For p > 2 with k‖𝔅‖_{L^p→L^p} < 1, dominated convergence gives
    ω_j → ω in L^p, so S_j converges locally uniformly to the principal solution S for μχ_Δ. Then g = (conformal)∘S on Δ, hence
    μ_g = μ on Δ, and g = f^μ by (Q1).
- **(Q4)** By the analytic definition (Conventions), a homeomorphism h ∈ W^{1,2}_loc with |h_z̄| ≤ k|h_z| a.e. (k < 1) is qc, and
  bi-Lipschitz maps are in W^{1,∞}_loc. Further:
  - Locally uniform limits of L-bi-Lipschitz maps are L-bi-Lipschitz.
  - An L-bi-Lipschitz map ℂ → ℂ is onto, since its image is closed and open.
  - Arzelà–Ascoli.
- **(Q5) Radial stretch.** For real α > −1, g_α(z) = z|z|^α = z(zz̄)^{α/2} is a homeomorphism of ℂ, C^∞ off 0, in W^{1,2}_loc, with
  (g_α)_z = (1+α/2)|z|^α and (g_α)_z̄ = (α/2)|z|^α·z/z̄. So μ = (α/(2+α))·z/z̄, with |μ| < 1 iff α > −1. Hence g_α is qc, and
  |g_α(z)| = |z|^{1+α}.
- **(R) Runge's theorem** [R, Thm 13.9]. If K ⊂ ℂ is compact, ℂ∖K is connected, and f is holomorphic on a neighbourhood of K, then f
  is a uniform limit on K of polynomials.

### 5.2 Lemma A (explicit solutions with prescribed blow-up)
For z_1 ∈ ℂ and n ≥ 0 let

  Φ_n(z) := (z − z_1)^n g_n(|z − z_1|²),  g_n(t) := Σ_{j≥0} n!(−λt/4)^j / (j!(n+j)!).

Then ΔΦ_n + λΦ_n = 0 on ℂ. Up to constant factors, Φ_n is J_n(√λ|z−z_1|)e^{in·arg(z−z_1)} for λ > 0 (I_n for λ < 0).

*Proof.* For Φ = ζ^n g(|ζ|²), ζ = z − z_1, t = |ζ|²: ∂̄Φ = ζ^{n+1}g'(t) and ∂∂̄Φ = ζ^n[(n+1)g' + tg'']. So
ΔΦ + λΦ = ζ^n[4((n+1)g' + tg'') + λg]. With g = Σc_j t^j the bracket vanishes iff 4c_{j+1}(j+1)(n+j+1) = −λc_j, which holds for the
coefficients above. The series is entire in t, so Φ_n is real-analytic on ℂ. ∎

Uniform bounds (n!/(n+j)! ≤ 1): for 0 ≤ t ≤ T, |g_n(t) − 1| ≤ (|λ|T/4)e^{|λ|T/4} and |g_n'(t)| ≤ (|λ|/4)e^{|λ|T/4}.

Let P(ζ) = Σ_{n=0}^d p_n ζ^n be a nonconstant complex polynomial and, for 0 < r ≤ 1,

  **F_r(z) := Re Σ_{n=0}^d p_n r^{d−n} Φ_n(z).**

F_r is a real solution of ΔF + λF = 0 on ℂ (λ real). Since Φ_n(z_1 + rζ) = r^n ζ^n g_n(r²|ζ|²),

  r^{−d}F_r(z_1 + rζ) = Re P(ζ) + E_r(ζ),  E_r(ζ) := Re Σ_n p_n ζ^n (g_n(r²|ζ|²) − 1).

For |ζ| ≤ S we have |E_r| + |∂_ζE_r| ≤ C(P,S,λ)r², because ∂_ζ[ζ^n(g_n − 1)] = nζ^{n−1}(g_n − 1) + r²ζ^nζ̄ g_n' = O(r²), and
likewise for ∂_ζ̄.

**Lemma A.** Let z_1 ∈ 𝔻 and u_r := F_r/φ. Uniformly for |ζ| ≤ S, as r → 0,

  r^{1−d}·∂_z u_r(z_1 + rζ) = P'(ζ)/(2φ(z_1)) + O(r).

Hence u_r is nonconstant for small r, and μ_{F_r}(z_1 + rζ) → m(z_1)·conj(P'(ζ))/P'(ζ) for every ζ with P'(ζ) ≠ 0.

*Proof.* ∂_z u_r = ∂_zF_r/φ − F_r∂_zφ/φ². At z = z_1 + rζ: ∂_zF_r(z) = r^{−1}∂_ζ[F_r(z_1 + rζ)] = r^{d−1}(P'(ζ)/2 + ∂_ζE_r(ζ)),
since ∂_ζ Re P = P'/2. Also F_r(z) = O(r^d), φ is C^∞ near z_1 with φ(z_1) > 0, 1/φ(z) = 1/φ(z_1) + O(r) and ∂_zφ = O(1). If
P'(ζ) ≠ 0 the leading term is nonzero, so conj(∂_zu_r)/∂_zu_r → conj(P')/P' at z_1 + rζ (φ(z_1) is real), while
m(z_1 + rζ) → m(z_1). ∎

### 5.3 Lemma B (blow-up: a uniform bound passes to polynomial phases)
Assume

> **(A_L)** every real solution F of ΔF + λF = 0 in 𝔻 with F/φ nonconstant has an NPS map that is L-bi-Lipschitz on ½𝔻.

Let |z_1| < ½ and b := m(z_1). Then for every nonconstant polynomial P, the normalized map f^{b·conj(P')/P'} of (Q1) is
L²-bi-Lipschitz on ℂ.

*Proof.* Take r_j ↓ 0 and F_j := F_{r_j} from Lemma A (this P, this z_1). By (A_L), F_j has an NPS map h_j that is L-bi-Lipschitz on
½𝔻. Put ρ_j := (½ − |z_1|)/r_j → ∞ and

  H_j(ζ) := (h_j(z_1 + r_jζ) − h_j(z_1)) / r_j,  |ζ| < ρ_j.

Since D(z_1, r_jρ_j) ⊂ ½𝔻, H_j is an L-bi-Lipschitz homeomorphism of D(0, ρ_j) onto its image, with H_j(0) = 0. Its Beltrami
coefficient is μ_{H_j}(ζ) = μ_{F_j}(z_1 + r_jζ) a.e., with |μ_{H_j}| ≤ k_0 := max_{|z|≤1/2}|m| < 1, so H_j is qc on D(0,ρ_j) by (Q4).

*Limit of H_j.* By Arzelà–Ascoli and a diagonal argument, a subsequence (not relabeled) converges locally uniformly on ℂ to some
H_∞. H_∞ is L-bi-Lipschitz on ℂ with H_∞(0) = 0, hence a homeomorphism of ℂ onto ℂ (Q4).

*Coefficients.* Let μ_∞ := b·conj(P')/P', defined off the finite set Z(P'). Let μ̃_j := μ_{H_j} on D(0,ρ_j) and 0 outside. For
each j the identity μ_{H_j}(ζ) = m(z_1+r_jζ)·conj(∂u_{r_j})/∂u_{r_j}(z_1 + r_jζ) holds off a null set N_j. Off the null set
⋃_j N_j ∪ Z(P'), Lemma A gives μ̃_j(ζ) → μ_∞(ζ). So μ̃_j → μ_∞ a.e. on ℂ, with ‖μ̃_j‖_∞ ≤ k_0.

*Identification of the limit.* Let f_j := f^{μ̃_j} and f_∞ := f^{μ_∞}. By (Q3), f_j → f_∞ and f_j^{−1} → f_∞^{−1} locally
uniformly. By (Q2), G_j := H_j∘f_j^{−1} is conformal on f_j(D(0,ρ_j)). Fix T > 0 and put S := 1 + max_{|w|≤T}|f_∞^{−1}(w)|. For
large j, f_j^{−1}(D̄(0,T)) ⊂ D̄(0,S) ⊂ D(0,ρ_j), so G_j is holomorphic on D(0,T) and

  sup_{|w|≤T} |G_j(w) − H_∞(f_∞^{−1}(w))| ≤ sup_{|ζ|≤S}|H_j − H_∞| + L·sup_{|w|≤T}|f_j^{−1}(w) − f_∞^{−1}(w)| → 0.

Hence G_∞ := H_∞∘f_∞^{−1} is entire and injective (a composition of homeomorphisms), so G_∞(w) = αw + β with α ≠ 0: an injective
entire function is a polynomial (Casorati–Weierstrass at ∞), and injectivity forces degree 1. G_∞(0) = H_∞(0) = 0 gives β = 0, so
H_∞ = α f_∞. Since f_∞(0) = 0 and f_∞(1) = 1, |α| = |H_∞(1) − H_∞(0)| ∈ [L^{−1}, L]. Therefore, for all z, z',

  L^{−2}|z − z'| ≤ |α|^{−1}L^{−1}|z − z'| ≤ |f_∞(z) − f_∞(z')| = |α|^{−1}|H_∞(z) − H_∞(z')| ≤ |α|^{−1}L|z − z'| ≤ L²|z − z'|. ∎

(Replacing ½𝔻 by a disc D(z_1, s) in (A_L), and ρ_j by s/r_j, gives the local version stated in Theorem 5.)

### 5.4 Lemma C (no uniform bound over polynomial phases; nonlinear version of H4)
Let b ∈ ℝ with 0 < |b| < 1. For every M < ∞ there is a nonconstant polynomial Q such that f^{b·conj(Q)/Q} is not M-bi-Lipschitz
on ℂ.

*Proof.* For N ≥ 2 let K_N := {|w| ≤ N} ∖ {w : dist(w, [1,∞)) < 1/N}.
- K_N is compact.
- ℂ∖K_N is connected: a point with |w| > N lies outside the disc, and a point of the open strip around [1,∞) is joined inside the
  strip to points with |w| > N.
- w ↦ 1/(1−w) is holomorphic on ℂ∖{1}, which is a neighbourhood of K_N.

By (R) there are polynomials Q_N with |Q_N − 1/(1−w)| < 1/N on K_N. They are nonconstant for large N, since K_N ⊃ D̄(0,½). Each
w ∉ [1,∞) lies in K_N for all large N, so Q_N(w) → 1/(1−w) ≠ 0 and

  ν_N(w) := conj(Q_N(w))/Q_N(w) → (1 − w)/(1 − w̄) =: ν_∞(w)  for every w ∈ ℂ∖[1,∞), i.e. a.e. on ℂ

(ν_N is arbitrary, unimodular, on the finite zero set of Q_N).

Suppose every f^{bν_N} were M-bi-Lipschitz. By (Q3) (|bν_N| = |b| < 1), f^{bν_N} → f^{bν_∞} locally uniformly, so f^{bν_∞} would be
M-bi-Lipschitz. Now let α := 2b/(1−b). Since b is real, α ∈ (−1, ∞) and α ≠ 0. Put f(w) := 1 + (w−1)|w−1|^α = 1 + g_α(w − 1). By
(Q5), f is a qc homeomorphism of ℂ with f(0) = 1 − 1 = 0, f(1) = 1, and

  μ_f(w) = (α/(2+α))·(w−1)/(w̄−1) = b·(1−w)/(1−w̄) = bν_∞(w),

because α/(2+α) = b. By uniqueness in (Q1), f^{bν_∞} = f. But |f(w) − f(1)| = |w − 1|^{1+α} with α ≠ 0, so
|f(w) − f(1)|/|w − 1| → 0 (if α > 0) or → ∞ (if α < 0) as w → 1, and f is not bi-Lipschitz. This contradiction shows that
f^{bν_N} is not M-bi-Lipschitz for some N; applying the same argument to subsequences, this holds for all large N. Take Q = Q_N. ∎

*Remark (complex b).* For complex b the proof works iff Re b ≠ |b|². If Re b = |b|², then α = 2b/(1−b) is purely imaginary, and
z|z|^α is a logarithmic spiral, which **is** bi-Lipschitz. This case does not occur in H5, where b = m(z_1) is real.

### 5.5 Proof of Theorem 5 (H5)
φ cannot be ≡ 1 on an open subset of ½𝔻, since there 0 = Δφ = −λφ = −λ ≠ 0. So there is z_1 with |z_1| < ½ and φ(z_1) ≠ 1,
i.e. b := m(z_1) ∈ (−1,1)∖{0}. Fix L < ∞ and suppose (A_L) holds. Lemma C with M = L² gives a nonconstant polynomial Q such that
f^{b·conj(Q)/Q} is not L²-bi-Lipschitz. Let P be a primitive of Q. Lemma B says f^{b·conj(P')/P'} = f^{b·conj(Q)/Q} is
L²-bi-Lipschitz, a contradiction. Hence (A_L) fails.

(A_L) was applied only to the explicit solutions F_r of Lemma A. So for this P, some F = F_r (r small) has F/φ nonconstant and no NPS
map for F is L-bi-Lipschitz on ½𝔻. This covers every normalization of the NPS homeomorphism 𝔻 → 𝔻, since all of them are NPS maps in
the sense of 5.0. ∎

### 5.6 Scope of the H5 argument (what it does and does not show)
1. **Non-quantitative.** The proof is by compactness. The F's are explicit finite Fourier–Bessel sums centred at z_1, but the degree
   and the scale r are not effective. A quantitative version would start from the H4 first variation b·(1 − H_N) ≈ −b log N and
   control the nonlinear terms. That was not attempted, and it is not needed for H5.
2. **What is used about NPS.** Only that μ_F = κ·conj(u_z)/u_z with κ = m a *fixed continuous function, independent of F*, and
   m(z_1) real and nonzero at one point of ½𝔻. The same proof kills any rule F ↦ h_F of this form with κ continuous, independent of
   F, and κ(z_1) ∉ {β : Re β = |β|²} for some z_1 ∈ ½𝔻.
3. **It does not bear on the main statement (Q2-int).** There φ may depend on F (any positive solution with |φ − 1| ≤ C‖q‖), and h
   ranges over all admissible maps, whose κ need not be real (H1, Remark (b)–(c)). For instance, for the solutions F_r concentrated
   at z_1, the choice φ_F := φ/φ(z_1) gives m_F(z_1) = 0, and the blow-up limit at z_1 is conformal. So the argument refutes only
   the variant (Q2-NPS) with φ fixed in advance, as claimed in H5.
4. Smallness of λ is not used beyond the existence of φ. Neither is the specific structure of G_N: H4 explains the mechanism, and
   Lemma C replaces it by Runge polynomials. These converge a.e. on ℂ (not just in the unit disc) to the pole 1/(1−w), which makes
   the limit map explicit.

---

## 6. Comparison with the written proof
Not performed: the blindness rules forbid reading `constructor_A.md` and `NOTE.md` §4–6. Points the coordinator should compare:
- **H1.** Whether κ is meant to be complex (then H1 is a tautology, VALID) or real (then FALSE, §1.3(b)).
- **H4.** Whether the written proof establishes independence of E for **non-concentric** discs. Concentric annuli are easy by angular
  averaging; general discs need the boundary-residue argument of 4.1(i). Also how it handles the principal value at z_0: a naive
  angular-averaging split through z_0 gives wrong values, see the sanity check after 4.1.
- **H5.** If the written proof goes through first-order expansion in b (Ahlfors–Bers analytic dependence + H4) at a *fixed* b = m,
  it needs a nonlinear step that is uniform in N. The proof here avoids it entirely (blow-up + Runge + continuity under a.e.
  convergence + radial stretch). If the written proof uses G_N directly in a limit, note that ν_N = conj G_N/G_N does **not**
  converge a.e. outside the unit disc, where it oscillates like (w̄/w)^N. The Runge polynomials avoid this.

## 7. Numerical sanity checks (evidence only)
`code_blind/check_h2_h3_h4.py` (numpy; finite differences and quadrature; run at nice 10 with 2 threads, about 1 minute).
- **H2.** For b ∈ {0.3, −0.7+0.2i, 0.9i, 0.95} and n ∈ {1, 2, 3, 7, 20}: |μ_h − b(z̄/z)^k| ≤ 1.1e−7 (finite-difference error), and
  max ‖Dh‖ ≤ L, min ℓ(Dh) ≥ 1/L in all cases. As n grows the extremes approach L and 1/L (e.g. b = 0.95, n = 20: max ‖Dh‖ = 33.5
  against L = 39), consistent with the sharp bounds (1+|b|)(1−|b|)^{−(n−1)/n} and (1−|b|)(1+|b|)^{−(n−1)/n}. arg h is increasing on
  the unit circle with winding number 1.
- **H3.** For λ ∈ {0.3, 2−i, 17i, 0.01+0.02i} and two values of b: μ error ≤ 1.2e−8, and ‖Dh‖ ≤ L, ℓ(Dh) ≥ 1/L (attained, up to
  sampling).
- **H4.** Direct quadrature of B_Eν_N(z_0) (polar coordinates about z_0, angular integral first) on two different discs:
  E = D(1, 2.5) and D(0.2+0.3i, 2) for z_0 = 1; E = D(0, 2) and D(0.5−0.4i, 2) for z_0 = 0.

  | N | quad z_0=1 (E1, E2) | 1 − H_N | quad z_0=0 (E1, E2) | 1/N − 1/(N−1) |
  |---|---|---|---|---|
  | 2 | −0.50000, −0.50000 | −0.5 | −0.50000, −0.50000 | −0.5 |
  | 3 | −0.83333, −0.83333 | −0.833333 | −0.16667, −0.16667 | −0.166667 |
  | 5 | −1.28333, −1.28333 | −1.283333 | −0.05000, −0.05000 | −0.05 |
  | 8 | −1.71786, −1.71786 | −1.717857 | −0.01786, −0.01786 | −0.017857 |

  The residue formula of 4.1 reproduces 1 − H_N and 1/N − 1/(N−1) to ~1e−14 for N = 10, 50, 200.

## 8. Final verdicts (level 1)
- **H1: VALID.** The statement is a tautology once one notes that {u_z = 0} is a null set (isolated critical points, Bers–Vekua).
  It needs the implicit hypothesis that F is not a constant multiple of φ. The stronger reading "κ real" is INVALID (shear
  counterexample, §1.3(b)).
- **H2: VALID** (explicit; the constants are even slightly better than claimed for finite k).
- **H3: VALID** (explicit solution; proper local diffeomorphism ⇒ homeomorphism).
- **H4: VALID** (residue formula; independence of E for arbitrary discs; exact values 1 − H_N and 1/N − 1/(N−1)).
- **H5: VALID**, proved independently via blow-up + Runge + radial stretch, using only the standard facts (Q1)–(Q5), (R). Not
  quantitative. Refutes (Q2-NPS) with φ fixed in advance; it says nothing about (Q2-int).
