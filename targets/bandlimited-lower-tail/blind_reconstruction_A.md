Curated by Paata Ivanisvili

# Blind reconstruction A — target `bandlimited-lower-tail` (N095(b), N092(i)), claims W1–W8

**Level 1** (statements only, from `blind_statements_A.md`; no level-2 lemma statements requested or used).
Started 2026-12-21 09:00 PT.

## 0. Verdicts

| claim | verdict | main route | where |
|---|---|---|---|
| W1 | **VALID** | Theorem A (ℓ = 0, bands): lower-deviation argument on the coefficient space ℝ^{D_T}: ≍ T^m disjoint exponential-map cells of size ρ/T, stable sublevel counts (persistence, lower semicontinuity, recovery: [TB] Lemmas 2–5), uniform local convergence in law in C¹ (Hörmander's local Weyl law + interior elliptic estimates), a Plancherel–Pólya inequality on M, reverse Markov, Gaussian isoperimetry | §3, §4 |
| W2 | **VALID** | same proof; c is η-free because the Plancherel–Pólya constant and the local choices (ρ, M, μ, fixed by F_1) are; only Hörmander's O(T^{m−1}) remainder is needed, so every η → ∞, η = o(T) works; D_T ≍ ηT^{m−1} (K1) | §4 |
| W3 | **VALID** | positive simple ground state φ_0 (in J_T for α = 0) with independent coefficient ξ_0; Royen's Gaussian correlation inequality over ≍ T^m events {sup of the rest over a 1/T-ball ≤ a s_T}, each of probability ≥ 1/2 | §5 |
| W4 | **VALID** | Theorem A at level ℓ; ν_α(ℓ) = lim = sup by superadditivity; finite because #components ≤ #critical points (Jordan–Brouwer) and Kac–Rice | §4, §6 |
| W5 | **VALID** | NS16 Theorem 3, tameness checked on every chart, local limit F_α∘B_x, density ν_α·vol_g (lower half also from Theorem A); the constant of SW (1.4) is ν_αVol(M) by uniqueness of limits in probability (remark on SW's e(·) notation in §7) | §7 |
| W6 | **VALID** (with the reading N(F;R) → N(Φ_L) of a misprint in BMW Def. 1.7, for the normalized ensemble f_T/s_T) | domains = components + 1 − r with 0 ≤ r ≤ b_1(M; ℤ/2) (Mayer–Vietoris); c_NS(ρ̂_α) = ν_α; rate e^{−cD_T} = o(T^{−d}); BMW's §5 argument redone | §8 |
| W7 | **VALID** | Theorems A and C with m = 2, Vol = 4π, D_T = 2ηT − η² + O(T) ≥ ηT; a = 4πν_1 by NS16 Theorem 3 for spherical harmonics (Mehler–Heine) plus NS09; T² versus n(n+1) is immaterial | §9 |
| W8 | **VALID as far as a search can tell** (absence cannot be proved; scan of BMW's citers incomplete) | published manifold results are for eigenspace ensembles only: round sphere (NS09; Lakshmi Priya on balls) and flat tori (Rozenshein; Lakshmi Priya on balls); NS16 §1.6.3 and BMW §2.1.3 state the band-limited case as open | §10 |

Common caveat (§12, item 1): for V ≠ 0 the proofs use Hörmander's local Weyl law for P + c in its general-operator form, quoted
from memory (the 1968 paper could not be opened; the CH restatements cover V = 0). Nothing found contradicts any claim.

## 0.1 Reading record

Read: the brief, `targets/ROLES.md`, the sheets `problems/N095-*/problem.tex`, `problems/N092-*/problem.tex`,
`problems/N094-*/problem.tex`, and from the allowed verified material `targets/trig-lower-tail/AUDIT.md` and
`targets/trig-lower-tail/blind_reconstruction_A.md` (cited below as [TB]). No file of `targets/kostlan-lower-tail/` was needed
and none was opened. No forbidden file was opened; no git history was looked at.

Literature (downloaded to a private directory under /tmp only): NS16 = arXiv:1507.02017; SW = arXiv:1510.08500; BMW =
arXiv:1901.09000; CH15 = arXiv:1411.0658; CH16 = arXiv:1602.00730; LP = arXiv:2012.10302; NS09 = arXiv:0706.2409;
LM = arXiv:1512.08776 (see §10 for the search log). Hörmander's 1968 paper itself could not be downloaded; I use it through the
restatements in CH15 (display (15) and the display after it) and CH16 (displays (4)–(5)). This is flagged in §12.

---

## 1. Setting, notation, normalizations

(M, g), m ≥ 2, P = −Δ_g + V, (λ_j, φ_j), J_T, f_T, D_T, N, N_ℓ, s_T² = D_T/Vol(M), F_α, k_α, ν_α, ν_α(ℓ) are as in the
brief. Further notation:

- W_T := span{φ_j : j ∈ J_T}; K_T(x, y) := Σ_{j∈J_T} φ_j(x)φ_j(y) = E f_T(x)f_T(y). Then ∫_M K_T(x,x) dvol = D_T, so s_T² is
  the average of K_T(x,x). For a coefficient vector ζ ∈ ℝ^{J_T} ≅ ℝ^{D_T} put f[ζ] := Σ_j ζ_jφ_j; ‖f[ζ]‖_{L²(M)} = |ζ|.
  So f_T = f[ξ] with ξ ~ γ_{D_T}, the standard Gaussian measure.
- Spectral functions of P in the frequency variable μ > 0: E_μ(x,y) := Σ_{λ_j ≤ μ²} φ_j(x)φ_j(y) and
  E⁻_μ(x,y) := Σ_{λ_j < μ²} φ_j(x)φ_j(y). Hence K_T = E_T (α = 0), K_T = E_T − E⁻_{αT} (bands, α ∈ (0,1)),
  K_T = E_T − E⁻_{T−η} (windows, η = η(T)).
- inj > 0 is the injectivity radius. For x ∈ M and a linear isometry ι : ℝ^m → T_xM put E_{x,ι}(u) := exp_x(ιu). I fix
  r_c ∈ (0, inj/4) such that, uniformly in (x, ι) (the orthonormal frame bundle is compact and normal coordinates depend
  smoothly on it), for |a|, |b| ≤ r_c:
  (G1) the metric in the coordinates w ↦ E_{x,ι}(w) is g_{ij}(w) = δ_{ij} + O(|w|²), with all derivatives bounded;
  (G2) d(E_{x,ι}(a), E_{x,ι}(b)) = |a − b|(1 + O(|a|² + |b|²));
  (G3) dvol = θ_x(w) dw with |θ_x(w) − 1| ≤ C|w|².
- Scaled fields: Y_{x,ι,T}(u) := f_T(E_{x,ι}(u/T))/s_T for |u| < r_c T, with covariance
  κ_{x,ι,T}(u, v) := K_T(E_{x,ι}(u/T), E_{x,ι}(v/T))/s_T².
- Limit fields. ρ̂_α is the normalized Lebesgue measure on A_α := {α ≤ |ξ| ≤ 1} (α ∈ [0,1)), ρ̂_1 the normalized surface
  measure on S^{m−1}; k_α(w) = ∫ e^{i⟨w,ξ⟩} dρ̂_α(ξ), radial. In the convention of NS16 (k(x) = ∫ e^{2πi⟨λ,x⟩} dρ(λ)) the
  spectral measure of F_α is the image ρ_α of ρ̂_α under ξ ↦ ξ/2π (the annulus or sphere of radii α/2π, 1/2π). Since k_α is
  even, E F_α(0)∇F_α(0) = 0, and E ∂_iF_α(0)∂_jF_α(0) = σ_αδ_{ij} with σ_α = (1/m)∫|ξ|² dρ̂_α > 0. So
  (F_α(0), ∇F_α(0)) ~ N(0, diag(1, σ_α I_m)), whose density is bounded by p_* = (2π)^{−(m+1)/2}σ_α^{−m/2}.
  Because ρ̂_α has compact support, all spectral moments are finite and F_α has a C^∞ version (standard sample-path regularity,
  e.g. Adler–Taylor, *Random Fields and Geometry*, §1.4); I fix it. Ĩ(s) := ∫_{|ζ|<1} e^{isζ_1} dζ (ζ ∈ ℝ^m).
- Q_ρ := (−ρ/2, ρ/2)^m ⊂ ℝ^m. For a set q ⊂ M, N_q(h) is the number of components of h^{−1}(0) ⊂ M contained in q.
- "Cells": sets q = Ψ(Q_ρ) with Ψ = E_{x,ι}(·/T) and ρ√m/T < r_c. Then Ψ is a diffeomorphism of the ball {|u| < 2ρ√m}
  onto an open subset of M (for T large), Ψ(Q̄_ρ) = q̄, and for a function G on M I define the stable count of G in q through the
  chart: S^μ_q(G) := S^μ_{Q_ρ}(G∘Ψ) (S^μ_Q is the stable sublevel count of [TB, §2], recalled in I9 below).

---

## 2. Imported results (exact statements, hypotheses checked)

**I1 (Hörmander's local Weyl law; Hörmander 1968, Theorem 4.4).** As restated in CH15 (display (15) and the next display) and
CH16 (displays (4)–(5)), for the Laplacian (Δ_gφ_j = λ_j²φ_j in their convention, E_λ = Σ_{λ_j ≤ λ}): there is ε > 0 with
  E_λ(x, y) = (2π)^{−n} ∫_{|ξ|_{g_y} < λ} e^{i⟨exp_y^{−1}(x), ξ⟩} dξ/√|g_y| + R(x, y, λ),  sup_{d(x,y)<ε} |R(x,y,λ)| = O(λ^{n−1}),
and, Taylor-expanding Hörmander's adapted phase (CH15), for every r_0 > 0,
  sup_{d(x,y) < r_0/λ} | E_λ(x, y) − (2π)^{−n}λ^n ∫_{|ξ|_{g_y}<1} e^{iλ⟨exp_y^{−1}(x), ξ⟩_{g_y}} dξ/√|g_y| | = O(λ^{n−1}).
- *Normalization.* λ is the frequency (eigenvalue λ²); the integral is over the unit ball of the cotangent fibre with the
  Riemannian measure. In an orthonormal coframe the main term equals (2π)^{−n}λ^n Ĩ(λ d(x,y)), a function of λd(x,y) only.
- *Uniformity.* The O is uniform over all pairs (x, y) with d(x,y) < r_0/λ, hence uniform in the base point.
- *Derivatives.* Not used: all derivative information below comes from K1 (on the diagonal) and interior elliptic estimates (K3).
- *Restriction on η.* None: the remainder is O(λ^{m−1}) at every λ, and windows only need O(T^{m−1}) = o(ηT^{m−1}), i.e. η → ∞.
  (SW, §2.1, assume η = T^β with 0 < β < 1/2; that restriction is not needed here.)
- *V ≠ 0.* Hörmander's theorem is stated for a positive elliptic self-adjoint (pseudo)differential operator A of order k on a
  compact manifold, with spectral function e(x, y, μ) = Σ_{eigenvalues ≤ μ}, the main term (2π)^{−n}∫_{a(y,ξ)<μ} e^{iψ}dξ for the
  principal symbol a and an adapted phase ψ, and remainder O(μ^{(n−1)/k}). I apply it to A = P + c with c := 1 − λ_0 (A ≥ 1,
  order 2, principal symbol |ξ|²_g, same eigenfunctions, eigenvalues λ_j + c). Then E_T = e_A(·,·,T² + c), and the main term at
  frequency (T² + c)^{1/2} = T + O(1/T) differs from the one at frequency T by O(T^{m−2}) for d(x,y) ≤ r_0/T, because
  |∂_λ(λ^mĨ(λd))| ≤ Cλ^{m−1}(1 + r_0) there. So the displayed form holds for P, with λ = T. **Caveat:** the general-operator
  form is quoted from my knowledge of Hörmander's paper, which I could not open; CH state only the case of Δ_g. For V = 0 (which
  is all that W5's SW part and W6 need) the CH restatement suffices.
- E⁻_μ = lim_{μ'↑μ} E_{μ'} pointwise (finitely many terms change), so the same expansion with the same uniform O holds for E⁻_μ.

**I2 (interior elliptic estimates; Gilbarg–Trudinger, Theorems 8.8 and 8.10).** If u ∈ W^{1,2}(Ω) is a weak solution of
Lu = f in Ω ⊂ ℝ^m, L = −D_i(a^{ij}D_j ·) + (lower order) strictly elliptic with constant λ_e and coefficients bounded in C^{k,1}(Ω̄)
by K, f ∈ W^{k,2}(Ω), then for Ω' ⋐ Ω: ‖u‖_{W^{k+2,2}(Ω')} ≤ C(‖u‖_{W^{1,2}(Ω)} + ‖f‖_{W^{k,2}(Ω)}), C = C(m, k, λ_e, K, dist(Ω',∂Ω)),
and ‖u‖_{W^{1,2}(Ω')} ≤ C(‖u‖_{L²(Ω)} + ‖f‖_{L²(Ω)}) (Caccioppoli). Iterating over nested balls B_{R_1} ⊂ … ⊂ B_{R_2} gives, for
smooth v,
  (IE) ‖v‖_{H^{2k}(B_{R_1})} ≤ C Σ_{i=0}^{k} ‖L^i v‖_{L²(B_{R_2})}.
*Application.* For (x, ι) and T with R_2/T < r_c let L = L_{x,ι,T} be defined by (L v)(u) := T^{−2}(P w)(E_{x,ι}(u/T)) for
v = w∘E_{x,ι}(·/T). Multiplying by θ_T(u) = √det g_T(u) puts it in divergence form −∂_i(θ_T g_T^{ij}∂_j v) + θ_T T^{−2}V(E(u/T)) v,
where g_T(u) := g(u/T) in the normal coordinates of (G1). By (G1) the ellipticity constant is ≥ 1/2 and every C^{k,1}(B̄_{R_2})
norm of the coefficients is bounded uniformly in (x, ι) and T ≥ T_*(R_2) (each u-derivative brings a factor 1/T). Hence the
constant in (IE) is uniform in (x, ι, T ≥ T_*).

**I3 (Sobolev).** For R' < R and s > m/2 + k: sup_{B̄_{R'}} |∂^βv| ≤ C‖v‖_{H^s(B_R)} for |β| ≤ k.

**I4 (NS16, Theorem 1; §1.1.1, §1.1.2, §1.1.4, Appendix C).** Theorem 1: if the spectral measure ρ of a continuous Gaussian
translation-invariant F satisfies (ρ1) ∫|λ|⁴dρ < ∞, (ρ2) ρ has no atoms, (ρ3) ρ is not supported on a linear hyperplane, then
there is ν ≥ 0 such that for every bounded open convex S ∋ 0, N_S(R;F)/vol S(R) → ν a.s. and in L¹ (N_S(R;F) = number of
components of Z(F) contained in S(R) = RS); ν > 0 if (ρ4) there are a finite compactly supported Hermitian measure μ with
spt μ ⊂ spt ρ and a bounded domain D with Fμ|_{∂D} < 0 and Fμ(u_0) > 0 for some u_0 ∈ D. §1.1.4: ν(F(T·)) = |det T| ν(F)
for a linear bijection T (components of F∘T in S(R) correspond to components of F in T(S(R))).
*Check for ρ_α, α ∈ [0, 1].* (ρ1): compact support. (ρ2): ρ_α is absolutely continuous (α < 1) or the surface measure of a
sphere (α = 1, m ≥ 2): no atoms. (ρ3): the support has nonempty interior or is a sphere. (ρ4): take r_0 ∈ [α, 1]/2π and μ the
normalized surface measure of the sphere {|λ| = r_0} ⊂ spt ρ_α (real and symmetric, hence Hermitian). Then
Fμ(x) = Γ(ν+1)(πr_0|x|)^{−ν}J_ν(2πr_0|x|), ν = (m−2)/2, is radial with Fμ(0) = 1; J_ν changes sign at its first positive zero
j_{ν,1} (zeros are simple), so for 2πr_0R_* ∈ (j_{ν,1}, j_{ν,2}) the ball D = B(0, R_*) has Fμ|_{∂D} < 0 < Fμ(0). (This is the
remark of NS16 §1.1.2.) Hence **ν_α > 0 for every α ∈ [0, 1]**. For α = 0, Appendix C.2 (0 ∈ spt ρ) also applies.

**I5 (NS16, Theorem 3, with Definitions 1–6).** A parametric Gaussian ensemble is a family (f_L) of continuous Gaussian
functions indexed by a countable set of L ≥ 1 accumulating only at +∞ (Def. 1); all ensembles are normalized,
E f_L(x)² = 1 (§1.2.1; a non-degenerate f is replaced by f/√K(x,x), which does not change Z(f)). On an open U ⊂ ℝ^m:
K_{x,L}(u,v) = K_L(x + u/L, x + v/L); a translation-invariant limit at x means K_{x,L}(u,v) → k_x(u − v) pointwise (Def. 2);
locally uniformly non-degenerate (Def. 3): K_L ∈ C^{1,1} and, for compact Q ⊂ U, liminf_L inf_{x∈Q} det C_{x,L} > 0,
C_{x,L}(i,j) = L^{−2}∂_{x_i}∂_{y_j}K_L(x,y)|_{y=x}; locally uniformly controllable (Def. 4): in addition
limsup_L ‖K_L‖_{L,Q,2} < ∞, ‖g‖_{L,Q,k} = max_{|a|,|b|≤k} max_{x,y∈Q} L^{−|a|−|b|}|∂_x^a∂_y^b g(x,y)| (multi-indices a, b);
tame (Def. 5): controllable,
and on a full-measure U' ⊂ U the scaled kernels have translation-invariant limits whose spectral measures have no atoms. On a
C²-manifold X (countably many charts), (f_L) is tame if (f_L∘π) is tame on U for every chart π : U → X (Def. 6).
Theorem 3: if (f_L) is tame on X, then (i) there is a locally finite Borel measure n_∞ with
lim_L E*|L^{−m}∫ϕ dn_L − ∫ϕ dn_∞| = 0 for every choice of connected component counting measures n_L and every ϕ ∈ C_0(X);
(ii) on π(U), n_∞ = π_*(ν̄_π vol) where ν̄_π(x) = ν(F_x) is the point intensity of (f_L∘π); (iii) for a volume vol_X compatible
with the smooth structure, dn_∞ = n dvol_X with n(x) = ν̄_π(π^{−1}x)·(dπ_*vol/dvol_X)(x) for a.e. x. For compact X, ϕ ≡ 1 gives
the total count (§1.5.2).

**I6 (Gaussian isoperimetry; Borell 1975, Sudakov–Tsirelson 1974).** For Borel A ⊂ ℝ^D and r ≥ 0,
γ_D(A + rB̄^D) ≥ Φ_N(Φ_N^{−1}(γ_D(A)) + r), Φ_N the standard normal distribution function. Only hypothesis: γ_D standard Gaussian.

**I7 (Gaussian correlation inequality; Royen 2014, arXiv:1408.1028; Latała–Matlak, arXiv:1512.08776, Theorem 1).** For every
centred Gaussian measure μ on ℝ^n and all closed convex symmetric sets K, L ⊂ ℝ^n: μ(K ∩ L) ≥ μ(K)μ(L). By induction (an
intersection of closed convex symmetric sets is closed convex symmetric) μ(∩_{i≤N}K_i) ≥ Π_i μ(K_i).

**I8 (Kac–Rice for critical points; Azaïs–Wschebor, *Level Sets and Extrema of Random Processes and Fields* (2009),
Theorem 6.2 and Proposition 6.5; quoted from memory).** Let X : U → ℝ^d (U ⊂ ℝ^d open) be a Gaussian random field with a.s.
C¹ paths such that X(t) has a non-degenerate distribution for each t, and P{∃t ∈ U : X(t) = u, det X'(t) = 0} = 0. Then for
Borel B ⊂ U, E #{t ∈ B : X(t) = u} = ∫_B E[|det X'(t)| | X(t) = u] p_{X(t)}(u) dt. Proposition 6.5: the last hypothesis holds
if the paths are C² and the densities p_{X(t)} are bounded near u, locally uniformly in t.

**I9 (statements taken from [TB] = `targets/trig-lower-tail/blind_reconstruction_A.md`, verified there).** All are about a
fixed open cube Q ⊂ ℝ^m (the case Ω = ℝ^m of [TB, §2]); here Q = Q_ρ always, and they are applied to pull-backs G∘Ψ to the
cube, which are C^∞ on a neighbourhood of Q̄_ρ.
- [TB, §2, "Stable sublevel components"] For g ∈ C¹(Q̄) and μ > 0, 𝒰^μ_Q(g) is the set of components U of {x ∈ Q : |g| < μ}
  with (a) Ū ⊂ Q, (b) U ∩ Z(g) ≠ ∅, (c) ∇g ≠ 0 on Ū; S^μ_Q(g) := #𝒰^μ_Q(g).
- [TB, Lemma 2 (persistence)], parts (i)–(ii): for U ∈ 𝒰^μ_Q(g) and h continuous on Ū with |h| < μ on ∂U, g + h ≠ 0 on ∂U and
  g + h has a zero in U. Hypotheses: only g ∈ C¹(Q̄). (Its "consequence" is stated for Ω = ℝ^m or 𝕋_L; the manifold version is
  proved in K6 below.)
- [TB, Lemma 3 (lower semicontinuity)]: g_n → g in C¹(Q̄) implies liminf S^μ_Q(g_n) ≥ S^μ_Q(g); so min(S^μ_Q, M) is lower
  semicontinuous and Borel on C¹(Q̄). Hypotheses: none beyond C¹(Q̄).
- [TB, Lemma 4 (recovery)]: if g ∈ C¹ near Q̄ and ∇g ≠ 0 on Z(g) ∩ Q̄, then N_Q(g) < ∞ and S^μ_Q(g) = N_Q(g) for all small
  μ > 0. Its proof uses g only on a neighbourhood of Q̄, so it applies to pull-backs and to g = F_α − ℓ.
- [TB, Lemma 5 (Bulinskaya)]: P{∃x ∈ K : F(x) = 0, ∇F(x) = 0} = 0 for compact K. Its proof uses only F ∈ C^{1+a} with
  a > m/(m+1) and a bound on the density of (F(x), ∇F(x)). Both hold for F = F_α − ℓ (any α ∈ [0,1], ℓ ∈ ℝ): F_α is C^∞, and
  the density of (F_α(x) − ℓ, ∇F_α(x)) is a translate of the density in §1, bounded by p_*.
- [TB, Lemma 6/8, the measure-theoretic part]: the Borel σ-algebra of C¹(Q̄) is generated by point evaluations, so a law on
  C¹(Q̄) is determined by its finite-dimensional distributions; and if X_n → X in law in C¹(Q̄) and φ : C¹(Q̄) → [0, M] is lower
  semicontinuous then liminf E φ(X_n) ≥ E φ(X) (portmanteau for the open sets {φ > s} and Fatou). Hypotheses: none.

---

## 3. Kernel and analytic lemmas on M

Throughout, "uniformly" means uniformly in x ∈ M and in linear isometries ι : ℝ^m → T_xM. A "band" has α ∈ [0, 1); "windows"
use α := 1 in the notation F_1, k_1, σ_1.

### K1 (diagonal; size of D_T)
Uniformly in x, K_T(x,x) = (2π)^{−m}ω_m(T^m − (αT)^m) + O(T^{m−1}) for bands and
K_T(x,x) = (2π)^{−m}ω_m(T^m − (T−η)^m) + O(T^{m−1}) for windows (ω_m = volume of the unit ball). Consequently
D_T = Vol(M)(2π)^{−m}|A_α|T^m(1 + o(1)) ≍ T^m (bands), D_T = Vol(M)(2π)^{−m}mω_m ηT^{m−1}(1 + o(1)) ≍ ηT^{m−1} (windows),
and sup_x |K_T(x,x)/s_T² − 1| → 0.

*Proof.* I1 at x = y (Ĩ(0) = ω_m): E_T(x,x) = (2π)^{−m}ω_mT^m + O(T^{m−1}) and the same for E⁻_{αT}, E⁻_{T−η}. Subtract. For
windows T^m − (T−η)^m = mηT^{m−1}(1 + O(η/T)), and O(T^{m−1}) = o(ηT^{m−1}) because η → ∞. Integrate over M for D_T. ∎

### K2 (scaled covariance)
For every r > 0, sup_{|u|,|v|≤r} |κ_{x,ι,T}(u, v) − k_α(u − v)| → 0 uniformly (bands: k_α; windows: k_1).

*Proof.* Let x' = E_{x,ι}(u/T), y' = E_{x,ι}(v/T), d = d(x',y'), s = |u − v|. By (G2), Td = s + O(r³/T²). By I1 (with r_0 = 3r)
E_λ(x',y') = (2π)^{−m}λ^mĨ(λd) + O(λ^{m−1}) for λ ∈ {T, αT, T − η}, and λ^mĨ(λd) − μ^mĨ(μd) = ∫_{μ≤|ζ|≤λ} e^{idζ_1}dζ.
Bands: K_T(x',y') = (2π)^{−m}T^m∫_{A_α} e^{iTdζ_1}dζ + O(T^{m−1}) = (2π)^{−m}T^m|A_α|(k_α(s) + O(T^{−2})) + O(T^{m−1}) (k_α is
Lipschitz). Divide by s_T² (K1). Windows: with the shell A^T := {1 − η/T ≤ |ζ| ≤ 1},
K_T(x',y') = (2π)^{−m}T^m∫_{A^T} e^{isζ_1}dζ + O(T^m|A^T|·T^{−2}) + O(T^{m−1}), and
|A^T|^{−1}∫_{A^T} e^{isζ_1}dζ = ∫ k_1(ts) dπ_T(t) for a probability measure π_T on [1 − η/T, 1]; this tends to k_1(s) uniformly in
s ≤ 2r since k_1 is Lipschitz and η/T → 0. Since s_T² = (2π)^{−m}T^m|A^T|(1 + o(1)) with T^m|A^T| ≍ ηT^{m−1}, the errors are
O(T^{−2}) + O(1/η) → 0. ∎

### K3 (derivative bounds)
For every r > 0 and k ≥ 0 there are C and T_* with, for T ≥ T_*, uniformly, all |u| ≤ r and |β| ≤ k:
  Σ_{j∈J_T} |∂_u^β[φ_j(E_{x,ι}(u/T))]|² ≤ C s_T², i.e. E|∂^βY_{x,ι,T}(u)|² ≤ C.

*Proof.* Let h ∈ W_T, ‖h‖ = 1, and v(u) := h(E_{x,ι}(u/T)). Choose an integer p with 2p > m/2 + k. I3 then I2 (IE) with
R_1 = r + 1, R_2 = r + 2: sup_{|u|≤r}|∂^βv(u)|² ≤ C Σ_{i≤p} ‖L^i v‖²_{L²(B_{r+2})}. Now L^i v = T^{−2i}(P^i h)∘E_{x,ι}(·/T),
P^ih ∈ W_T and ‖P^ih‖ ≤ Λ_T^i with Λ_T := max_{j∈J_T}|λ_j| ≤ max(T², |λ_0|). For w ∈ W_T, Cauchy–Schwarz in the basis gives
|w(y)|² ≤ K_T(y,y)‖w‖² ≤ 2s_T²‖w‖² (K1, T large). Hence ‖L^iv‖²_{L²(B_{r+2})} ≤ |B_{r+2}| T^{−4i}·2s_T²Λ_T^{2i} ≤ C s_T². Finally
Σ_j |∂^β(φ_j∘E(·/T))(u)|² = sup{|∂^βv_h(u)|² : h ∈ W_T, ‖h‖ = 1}. ∎

(For bands the cruder bound K_T(y,y) ≤ CT^m ≍ s_T² would do; for windows the sharp diagonal asymptotics K1 are essential, since
the eigenvalues are ≍ T² while s_T² ≍ ηT^{m−1} ≪ T^m.)

### K4 (uniform C^{1,1} convergence of scaled kernels)
For every r > 0, sup_{|u|,|v|≤r} |∂_u^a∂_v^b κ_{x,ι,T}(u,v) − ∂_u^a∂_v^b k_α(u − v)| → 0 uniformly, for |a|, |b| ≤ 1.

*Proof.* By K3 and Cauchy–Schwarz (∂_u^a∂_v^bκ = E ∂^aY(u)∂^bY(v)), the κ_{x,ι,T} are bounded in C^{2,2}(B̄_r × B̄_r) for
T ≥ T_*. If the claim failed, there would be (x_n, ι_n, T_n → ∞) with distance ≥ ε; by Arzelà–Ascoli a subsequence converges in
C^{1,1}(B̄_r × B̄_r), and by K2 its limit is k_α(u − v); contradiction. ∎

### K5 (Plancherel–Pólya inequality on M)
There are C_PP and T_PP, depending only on (M, g, V), such that for T ≥ T_PP, every h ∈ span{φ_j : λ_j ≤ T²} and every finite
family of pairwise disjoint cells q_i = E_{x_i,ι_i}(T^{−1}Q_ρ) with ρ ≥ 1 and ρ√m/T < r_c/4:
  Σ_i sup_{q̄_i} |h|² ≤ C_PP T^m ‖h‖²_{L²(M)}.

*Proof.* (a) One ball. For y ∈ M, with v(u) = h(E_{y,ι}(u/T)) and 2p > m/2: by I3 and (IE) (R_1 = 3/2, R_2 = 2),
sup_{B(y,1/T)}|h|² = sup_{|u|≤1}|v|² ≤ C Σ_{i≤p} ‖L^iv‖²_{L²(B_2)} = C Σ_{i≤p} T^{−4i}∫_{|u|<2}|(P^ih)(E(u/T))|² du
≤ C T^m Σ_{i≤p} T^{−4i}‖P^ih‖²_{L²(B(y,2/T))}, by the substitution w = u/T and (G3).
(b) Covering. Let Y_i be a maximal (1/T)-separated subset of q̄_i; the balls B(y, 1/T), y ∈ Y_i, cover q̄_i, so
sup_{q̄_i}|h|² ≤ Σ_{y∈Y_i} sup_{B(y,1/T)}|h|². (c) Overlap. Fix z ∈ M. A cell with a point y ∈ Y_i within 2/T of z lies in
B(z, (2 + ρ√m)/T) (its diameter is ≤ ρ√m(1 + o(1))/T by (G2)); the cells are disjoint and each has volume ≥ (ρ/T)^m/2 by (G3),
so there are at most C(m)((2 + ρ√m)/ρ)^m ≤ C'(m) of them (ρ ≥ 1); and each Y_i has at most C''(m) points in B(z, 2/T)
((1/T)-separation and (G3)). So every z lies in at most C'C'' of the balls B(y, 2/T), (i, y) ∈ ⊔_iY_i. Summing (a),
Σ_i sup_{q̄_i}|h|² ≤ C T^m Σ_{i≤p} T^{−4i}‖P^ih‖² ≤ C T^m Σ_{i≤p} T^{−4i}max(T², |λ_0|)^{2i}‖h‖² ≤ C_PP T^m‖h‖². ∎

Note that C_PP does not depend on ρ ≥ 1, on α, or on η.

### K6 (persistence on M)
Let q = Ψ(Q_ρ) be a cell, G ∈ C^1(M), H ∈ C(M) with sup_{q̄}|H| < μ. Then N_q(G + H) ≥ S^μ_q(G).

*Proof.* For U ∈ 𝒰^μ_{Q_ρ}(G∘Ψ), [TB, Lemma 2(ii)] gives a zero of (G + H)∘Ψ in U; let C_U be the component of (G + H)^{−1}(0)
⊂ M through its image. Ψ is a homeomorphism of a neighbourhood of Q̄_ρ onto an open subset of M and Ū ⊂ Q_ρ is compact, so
Ψ(U) is open in M with boundary Ψ(∂U), on which G + H ≠ 0 ([TB, Lemma 2(i)]). C_U is connected, meets Ψ(U) and misses its
boundary, so C_U ⊂ Ψ(U) ⊂ q. The sets Ψ(U) are pairwise disjoint, so the C_U are distinct. ∎

### K7 (cells)
Fix ρ ≥ 1 and θ ∈ (0, 1). There is T_cell(M, g, ρ, θ) such that for T ≥ T_cell there are pairwise disjoint cells
q_i = E_{x_i,ι_i}(T^{−1}Q_ρ), i = 1, …, n, with nρ^m ≥ (1 − θ)Vol(M)T^m (and nρ^m ≤ 2Vol(M)T^m by disjointness and (G3)).

*Proof.* Take finitely many charts κ_k : U_k → ℝ^m and compact P_k ⊂ U_k covering M with pairwise disjoint interiors and
Lebesgue-null boundaries in coordinates (e.g. P_k = B_k ∖ ∪_{l<k} int B_l for small closed geodesic balls B_k). Let G_k(z) be
the metric matrix. For ε_0 > 0 let 𝒞 be the closed grid cubes C of side ε_0 contained in int κ_k(P_k); since the P_k are
Jordan-measurable, Σ_{k,C} vol_g(κ_k^{−1}C) → Vol(M) as ε_0 → 0. For each C with centre z_C let A_C = G_k(z_C)^{1/2} and tile
ℝ^m in the variable w = A_Cz by open cubes τ of side ρ(1 + θ_1)/T; keep the tiles with A_C^{−1}τ̄ ⊂ int C. For a kept tile with
centre w_τ put z_τ = A_C^{−1}w_τ, x_τ = κ_k^{−1}(z_τ), ι_τ(u) = Dκ_k^{−1}(z_τ)G_k(z_τ)^{−1/2}u (an isometry onto T_{x_τ}M).
In the chart, t ↦ κ_k(exp_{x_τ}(tι_τu)) solves the geodesic equation with initial velocity G_k(z_τ)^{−1/2}u, so
|κ_k(E_{x_τ,ι_τ}(u/T)) − z_τ − G_k(z_τ)^{−1/2}u/T| ≤ C|u|²/T² for |u| ≤ ρ√m. In the w-variable the cell is therefore within
sup-distance (ρ/2T)(1 + m·‖A_CG_k(z_τ)^{−1/2} − I‖) + Cρ²/T² of w_τ, and ‖A_CG_k(z_τ)^{−1/2} − I‖ ≤ ω(ε_0) → 0 (continuity of G_k^{1/2},
|z_τ − z_C| ≤ √mε_0). With ε_0 small and T large this is < ρ(1 + θ_1)/2T, so each cell lies in κ_k^{−1}(A_C^{−1}τ); hence the
cells are pairwise disjoint (disjoint tiles, cubes with disjoint interiors, P_k with disjoint interiors). Counting: the kept
tiles in C number ≥ det(A_C)ε_0^mT^m/(ρ(1 + θ_1))^m − O_{ε_0}(T^{m−1}), and vol_g(κ_k^{−1}C) ≤ det(A_C)ε_0^m(1 + ω'(ε_0)). Summing,
nρ^m/T^m ≥ (1 + θ_1)^{−m}(1 + ω'(ε_0))^{−1}(Vol(M) − o_{ε_0}(1)) − o_T(1) ≥ (1 − θ)Vol(M) after choosing θ_1, then ε_0, then T. ∎

### K8 (uniform local convergence in law)
Fix ρ > 0. For every sequence (x_n, ι_n, T_n) with T_n → ∞, the law of Y_n := Y_{x_n,ι_n,T_n}|_{Q̄_ρ} on C¹(Q̄_ρ) converges to the law
of F_α|_{Q̄_ρ} (F_1 for windows). Consequently, if φ : C¹(Q̄_ρ) → [0, M] is lower semicontinuous, then
liminf_{T→∞} inf_{x,ι} E φ(Y_{x,ι,T}|_{Q̄_ρ}) ≥ E φ(F_α|_{Q̄_ρ}).

*Proof.* Tightness: with 2p > m/2 + 2, I3 gives sup_{Q̄_ρ}|∂^βY| ≤ C‖Y‖_{H^{2p}(B_{ρ√m+1})} for |β| ≤ 2, and
E‖Y_n‖²_{H^{2p}} = Σ_{|γ|≤2p}∫ E|∂^γY_n|² ≤ C by K3 (Tonelli). Bounded sets of C²(Q̄_ρ) are relatively compact in C¹(Q̄_ρ)
(Arzelà–Ascoli), so Chebyshev gives tightness. Finite-dimensional distributions are centred Gaussian with covariances
κ_n(u,v) → k_α(u − v) (K2). By I9 (last item) every subsequential limit is the law of F_α|_{Q̄_ρ}; by Prokhorov the whole
sequence converges. The second statement follows from I9 (portmanteau + Fatou) along a sequence realizing the liminf of the
infimum (choose near-minimizers (x_n, ι_n)). ∎

---

## 4. The lower tail: W1, W2, and the level version in W4

**Theorem A.** Let ℓ ∈ ℝ and ε > 0.
(bands) For α ∈ [0, 1) there are c > 0 and T_0, depending only on ε, ℓ, M, g, V, α, with
  P*{N_ℓ(f_T) < (ν_α(ℓ)Vol(M) − ε)T^m} ≤ exp(−c D_T)  for T ≥ T_0.
(windows) For η → ∞, η = o(T) the same holds with ν_1(ℓ), with c depending only on ε, ℓ, M, g, V (not on η) and T_0 depending
also on η(·). Here P* is the outer probability (N_ℓ(f_T) is in fact measurable for large T, but this is not needed).
With ℓ = 0 and ν_α(0) = ν_α (§6) this is W1 and W2; with general ℓ it is the lower-tail half of W4. D_T ≍ T^m for bands and
D_T ≍ ηT^{m−1} for windows by K1, as asserted in W2.

*Proof.* Write F := F_α (bands) or F_1 (windows), ν := ν_α(ℓ) resp. ν_1(ℓ), finite by §6, and V_M := Vol(M). Note
N_ℓ(f[ζ]) = N(G_ζ) with G_ζ := f[ζ]/s_T − ℓ.

*Step 0.* If νV_M ≤ ε the event is empty. Otherwise put δ := ε/(7V_M), so ν > 7δ.

*Step 1 (local choices; [TB, Lemma 7] for F − ℓ).* There are ρ ≥ 1, M_t ∈ ℕ and μ ∈ (0, 1], depending only on F, ℓ and δ, with
  e := E min(S^μ_{Q_ρ}(F − ℓ), M_t) ≥ (ν − 3δ)ρ^m.
Indeed, by I9 (Lemmas 4, 5 applied to F − ℓ), a.s. N_Q(F − ℓ) = lim_k S^{1/k}_Q(F − ℓ) for every cube Q, a limit of Borel
functionals of F|_{Q̄} (I9, Lemma 3), so it is a random variable. By stationarity E N_{Q_ρ}(F − ℓ) = E N(F − ℓ; (0,ρ)^m), which
is (ν + o(1))ρ^m by the definition of ν (existence: §6). Choose ρ ≥ 1 with E N_{Q_ρ}(F − ℓ) ≥ (ν − δ)ρ^m; then M_t with
E min(N_{Q_ρ}(F − ℓ), M_t) ≥ (ν − 2δ)ρ^m (monotone convergence); then μ by bounded convergence, since
min(S^μ_{Q_ρ}(F − ℓ), M_t) → min(N_{Q_ρ}(F − ℓ), M_t) a.s. as μ ↓ 0.

*Step 2 (cells).* With θ := δ/ν, K7 gives, for T ≥ T_cell(M, g, ρ, θ), pairwise disjoint cells q_i = Ψ_i(Q_ρ),
Ψ_i = E_{x_i,ι_i}(·/T), i = 1, …, n, with nρ^m ≥ (1 − θ)V_MT^m.

*Step 3 (the functional).* Φ(ζ) := Σ_i min(S^μ_{q_i}(G_ζ), M_t) for ζ ∈ ℝ^{D_T}. Since ζ ↦ G_ζ∘Ψ_i|_{Q̄_ρ} is affine and continuous
into C¹(Q̄_ρ), Φ is lower semicontinuous (I9, Lemma 3), integer-valued, and 0 ≤ Φ ≤ nM_t.

*Step 4 (its mean).* G_ξ∘Ψ_i = Y_{x_i,ι_i,T} − ℓ on Q̄_ρ, and φ(g) := min(S^μ_{Q_ρ}(g − ℓ), M_t) is lower semicontinuous on
C¹(Q̄_ρ) with values in [0, M_t]. By K8 there is T_2 (depending on F, ρ, μ, M_t, ℓ, δ and on the ensemble, i.e. on α or on
η(·)) such that inf_{x,ι} E φ(Y_{x,ι,T}) ≥ e − δρ^m for T ≥ T_2. Hence E Φ(ξ) ≥ n(ν − 4δ)ρ^m.

*Step 5 (the good set).* A := {ζ : Φ(ζ) ≥ n(ν − 5δ)ρ^m} is open (Φ is integer-valued and lower semicontinuous). Reverse Markov:
E Φ ≤ n(ν − 5δ)ρ^m + nM_tγ_{D_T}(A), hence **γ_{D_T}(A) ≥ p_0 := δρ^m/M_t**, independent of T.

*Step 6 (deterministic step).* Put t := (δμ²/(C_PP M_t))^{1/2} with C_PP from K5. Let a ∈ A and ζ ∈ ℝ^{D_T} with
|ζ − a| ≤ t√D_T, and h := f[ζ − a]/s_T = G_ζ − G_a, an element of span{φ_j : λ_j ≤ T²} with ‖h‖ = |ζ − a|/s_T. By K5,
  Σ_i sup_{q̄_i}|h|² ≤ C_PP T^m|ζ − a|²V_M/D_T ≤ C_PP t²V_MT^m,
so the set I_bad := {i : sup_{q̄_i}|h| ≥ μ} has #I_bad ≤ C_PP t²V_MT^m/μ² = δV_MT^m/M_t. For i ∉ I_bad, K6 (G = G_a, H = h)
gives N_{q_i}(G_ζ) ≥ S^μ_{q_i}(G_a) ≥ min(S^μ_{q_i}(G_a), M_t). Components contained in disjoint cells are distinct, so
  N_ℓ(f[ζ]) ≥ Σ_i N_{q_i}(G_ζ) ≥ Φ(a) − M_t·#I_bad ≥ (ν − 5δ)nρ^m − δV_MT^m ≥ [(ν − 5δ)(1 − δ/ν) − δ]V_MT^m ≥ (ν − 7δ)V_MT^m,
which is (νV_M − ε)T^m. Hence, with r := t√D_T,
  {ζ : N_ℓ(f[ζ]) < (νV_M − ε)T^m} ⊂ ℝ^{D_T} ∖ (A + rB̄^{D_T}).

*Step 7 (isoperimetry, I6).* With a_0 := max(0, −Φ_N^{−1}(p_0)) and r ≥ 2a_0:
γ_{D_T}(ℝ^{D_T} ∖ (A + rB̄)) ≤ 1 − Φ_N(r − a_0) ≤ 1 − Φ_N(r/2) ≤ e^{−r²/8}. So for T ≥ T_0 := max(T_cell, T_PP, T_2, T_3), where
T_3 is such that t²D_T ≥ 4a_0² and all lemmas of §3 apply for T ≥ T_3,
  P*{N_ℓ(f_T) < (νV_M − ε)T^m} ≤ exp(−c D_T),  c := t²/8.

*Dependence of the constants.* δ, ρ, M_t, μ, p_0, a_0 depend only on ε, V_M, ℓ and the limit field F (i.e. on α; for windows
on nothing more, F_1 being fixed); C_PP depends only on (M, g, V) (K5). So c = t²/8 depends only on ε, ℓ, M, g, V, α, and for
windows **not on η**. T_0 depends in addition on the ensemble through T_2 (rate in K2, which for windows involves η/T and 1/η)
and T_3 (size of D_T). ∎

*Remarks.* (1) Taking h = 0 in Step 6: N_ℓ(f_T) ≥ Φ(ξ), so E N_ℓ(f_T) ≥ (ν − 6δ)V_MT^m for T ≥ T_0, i.e.
**liminf E N_ℓ(f_T)/T^m ≥ ν_α(ℓ)Vol(M)** — the lower half of W5, independently of NS16 Theorem 3.
(2) No decay of k_α is used (k_α decays only like |w|^{−(m+1)/2} for α < 1 and |w|^{−(m−1)/2} for α = 1).
(3) The speed is D_T, the dimension of the coefficient space, because the perturbation h is controlled in sup norm on cells
through its L² norm (K5), whose Gaussian concentration happens at scale √D_T.

---

## 5. W3 (optimality at α = 0)

**Theorem B.** For α = 0 there are C and T_0 with P{N(f_T) = 0} ≥ exp(−C D_T) for T ≥ T_0 (more precisely, a Borel event of
at least this probability is contained in {N(f_T) = 0}).

*Proof.* (a) *Ground state.* λ_0 is simple and φ_0 can be chosen > 0 on M: |φ_0| has the same Rayleigh quotient
∫(|∇u|² + Vu²)/∫u² as φ_0, so it is a minimizer, hence an eigenfunction for λ_0, and (−Δ + (V − λ_0))|φ_0| = 0 with
|φ_0| ≥ 0, |φ_0| ≢ 0; by the Harnack inequality (Gilbarg–Trudinger Theorem 8.20, bounded coefficients, applied in charts on the
connected M) |φ_0| > 0 everywhere, so φ_0 has a constant sign; simplicity follows (two orthogonal positive functions do not
exist). Let m_0 := min_M φ_0 > 0. For T² ≥ λ_0, 0 ∈ J_T.
(b) *Decomposition.* f_T = ξ_0φ_0 + R_T, R_T := Σ_{j∈J_T∖{0}} ξ_jφ_j, independent of ξ_0.
(c) *Cover.* Let y_1, …, y_{n_T} be a maximal (1/T)-separated set in M; the closed balls B̄_i := B̄(y_i, 1/T) cover M and
n_T ≤ C_M T^m (disjoint balls B(y_i, 1/2T), volume ≥ c(2T)^{−m}).
(d) *Each ball.* With v(u) := R_T(E_{y_i,ι}(u/T)) and 2p > m/2: sup_{B̄_i}|R_T|² = sup_{|u|≤1}|v|² ≤ C‖v‖²_{H^{2p}(B_2)} (I3),
and E‖v‖²_{H^{2p}(B_2)} = Σ_{|β|≤2p}∫_{B_2} Σ_{j∈J_T∖{0}} |∂^β(φ_j∘E(·/T))|² du ≤ C s_T² by K3 (dropping j = 0 only decreases
the sum). So E sup_{B̄_i}|R_T|² ≤ C_1s_T² with C_1 independent of i and T ≥ T_*. Let a := (2C_1)^{1/2} and
𝒦_i := {ζ' ∈ ℝ^{J_T∖{0}} : sup_{x∈B̄_i}|Σ_{j≠0} ζ'_jφ_j(x)| ≤ a s_T}. By Chebyshev, P{ξ' ∈ 𝒦_i} ≥ 1/2.
(e) *Royen (I7).* Each 𝒦_i is an intersection of closed symmetric slabs {|⟨ζ', (φ_j(x))_j⟩| ≤ as_T}, x ∈ B̄_i, hence closed, convex
and symmetric; the law of ξ' is a centred Gaussian measure. So P{ξ' ∈ ∩_i 𝒦_i} ≥ Π_i P{ξ' ∈ 𝒦_i} ≥ 2^{−n_T} ≥ e^{−C_MT^m}.
(f) *Constant mode.* P{ξ_0 ≥ 2as_T/m_0} ≥ e^{−C's_T²} for T large (Gaussian tail: P{Z ≥ x} ≥ e^{−x²} for x ≥ 1).
(g) On the intersection of the two independent events, f_T ≥ ξ_0m_0 − sup_M|R_T| ≥ 2as_T − as_T > 0 on M, so f_T^{−1}(0) = ∅ and
N(f_T) = 0. Hence P{N(f_T) = 0} ≥ exp(−C_MT^m − C's_T²) ≥ exp(−CD_T), since D_T ≍ T^m and s_T² ≍ T^m for α = 0 (K1). ∎

*Remark.* Together with W1 (α = 0) this shows that the speed D_T in W1 is optimal up to the constant for α = 0. For α > 0 or
windows the constant mode is absent and this argument does not apply; W3 claims nothing there.

---

## 6. W4: ν_α(ℓ) exists and is finite; ν_α(0) = ν_α

Fix F = F_α (α ∈ [0, 1]) and ℓ ∈ ℝ; write N_R := N(F − ℓ; (0,R)^m), a random variable by Step 1 of §4.

*Existence.* (i) Monotone: R ≤ R' ⇒ N_R ≤ N_{R'} (a component contained in (0,R)^m is contained in (0,R')^m). (ii) Superadditive
on dyadic-type subdivisions: for an integer k ≥ 1, (0,kR)^m contains the k^m disjoint open cubes Rj + (0,R)^m,
j ∈ {0,…,k−1}^m; components contained in distinct subcubes are distinct, so N_{kR} ≥ Σ_j N(F − ℓ; Rj + (0,R)^m), and by
stationarity E N_{kR} ≥ k^mE N_R. Let a(R) := E N_R/R^m ∈ [0, ∞] and R' ≥ R, k := ⌊R'/R⌋ ≥ 1: then
a(R') ≥ E N_{kR}/R'^m ≥ (kR/R')^m a(R) ≥ (1 − R/R')^m a(R). Letting R' → ∞: liminf a ≥ a(R) for every R, so
lim_{R→∞} a(R) exists and equals sup_R a(R) ∈ [0, ∞]. This is ν_α(ℓ).

*Finiteness.* a.s. (I9, Lemma 5 for F − ℓ) ∇F ≠ 0 on {F = ℓ}, so {F = ℓ} is a smooth hypersurface. Let Γ be a component
contained in Q = (0,R)^m: a compact connected smooth hypersurface. By the Jordan–Brouwer separation theorem ℝ^m ∖ Γ has exactly
two components, a bounded one Ω_Γ and an unbounded one, and Γ is the boundary of each. ℝ^m ∖ Q is connected (m ≥ 2),
unbounded and disjoint from Γ, so Ω̄_Γ ⊂ Q. Let D_Γ be the component of Ω_Γ ∖ {F = ℓ} adjacent to Γ from inside (the inner
collar of Γ is connected and lies in one such component). F − ℓ has a constant sign on D_Γ and vanishes on ∂D_Γ ⊂ {F = ℓ}, so
|F − ℓ| attains an interior maximum on the compact D̄_Γ at a point of D_Γ, a critical point of F. The map Γ ↦ D_Γ is injective:
if D_Γ = D_{Γ'} with Γ ≠ Γ', then Γ' ⊂ ∂D_Γ ⊂ Ω̄_Γ, so Γ' ⊂ Ω_Γ, and symmetrically Γ ⊂ Ω_{Γ'}; but Γ ∪ ext(Γ) is connected,
unbounded and disjoint from Γ' ⊂ Ω_Γ, hence contained in ext(Γ'), contradicting Γ ⊂ Ω_{Γ'}. Distinct D_Γ are disjoint (they are
components of ℝ^m ∖ {F = ℓ}), so N_R ≤ #{critical points of F in Q}.
Kac–Rice (I8) for X = ∇F on U ⊃ Q̄, u = 0: X is Gaussian with C^∞ paths; X(t) ~ N(0, σ_αI) is non-degenerate with bounded
density, so Proposition 6.5 applies; ∇F(t) and ∇²F(t) are independent (third derivatives of the even function k_α vanish at 0),
so E[|det ∇²F(t)| | ∇F(t) = 0] = E|det ∇²F(0)| < ∞. Hence E #crit(F; Q) = R^m(2πσ_α)^{−m/2}E|det ∇²F(0)| and
**ν_α(ℓ) ≤ (2πσ_α)^{−m/2}E|det ∇²F_α(0)| < ∞** for every ℓ.

*ν_α(0) = ν_α.* NS16 Theorem 1 (I4) with S = (−1/2, 1/2)^m gives E N(F; (−R/2,R/2)^m)/R^m → ν_α; by stationarity this is a(R).
So the brief's ν_α(ℓ) at ℓ = 0 is the Nazarov–Sodin constant ν_α, and Theorem A with ℓ = 0 is W1/W2.

*Conclusion for W4.* Theorem A gives W1 and W2 at every level ℓ with ν_α(ℓ), constants depending also on ℓ; ν_α(ℓ) exists in
[0, ∞) by the above. (Positivity of ν_α(ℓ) for ℓ ≠ 0 is not claimed and not needed: if ν_α(ℓ)Vol(M) ≤ ε the event is empty.)

---

## 7. W5 (the mean) and the constant of SW (1.4)

**Theorem C.** For bands (α ∈ [0, 1)) and windows (α := 1), E|N(f_T)/T^m − ν_αVol(M)| → 0 as T → ∞ (outer expectation; N(f_T)
is a random variable for large T, see Lemma D2 below, so this is an ordinary expectation).

*Proof.* Let T_* be such that K1–K4 hold for T ≥ T_* and K_T(x,x) ≥ s_T²/2 > 0. Put f̃_T := f_T/√K_T(x,x): a normalized
continuous Gaussian function with Z(f̃_T) = Z(f_T). Fix any sequence T_n ↑ ∞ with T_1 ≥ max(1, T_*); (f̃_{T_n}) is a parametric
Gaussian ensemble on the C^∞ (hence C²) manifold M with L = T_n (I5, Def. 1). I check tameness on **every** C² chart
π : U → M (Def. 6 directly; the atlas reduction of NS16 §1.4.1 is not needed). Fix a compact Q ⊂ U.
For x ∈ U let y = π(x), let ι_x be the Gram–Schmidt isometry of the frame Dπ(x)e_1, …, Dπ(x)e_m (continuous in x), and
τ_x := E_{y,ι_x}^{−1}∘π near x. Then τ_x(x) = 0, Dτ_x(x) = ι_x^{−1}Dπ(x) =: B_x with B_x^TB_x = G_π(x) (the metric matrix in the
chart), and the C²-norms of τ_x on a fixed neighbourhood are bounded uniformly in x ∈ Q. With Y := Y_{y,ι_x,T} and
κ := κ_{y,ι_x,T}, put Z(u) := Y(u)κ(u,u)^{−1/2}, so f̃_T(π(x')) = Z(Tτ_x(x')) and the covariance of Z is
κ̃(u,v) = κ(u,v)/√(κ(u,u)κ(v,v)). By K1, K3, K4: E|∂^γZ(u)|² ≤ C for |γ| ≤ 2, |u| ≤ r, and κ̃ → k_α(u − v) in C^{1,1} on
compacts, uniformly in (y, ι).
(a) *Controllability.* By Cauchy–Schwarz, ‖K̃_T∘(π×π)‖_{T,Q,2} ≤ max_{|β|≤2} sup_{x∈Q} T^{−2|β|}E|∂^β(f̃_T∘π)(x)|². By the chain
rule ∂^β_{x'}[Z(Tτ_x(x'))] at x' = x is a sum of terms T^{|γ|}(∂^γZ)(0)·(products of derivatives of τ_x), |γ| ≤ |β|, so the
right side is bounded for T ≥ T_*. (Kernels are C^∞, so K̃_T∘(π×π) ∈ C^{2,2}.)
(b) *Non-degeneracy.* C_{x,T} = T^{−2}Cov(∇(f̃_T∘π)(x)) = B_x^T Cov(∇Z(0)) B_x, and Cov(∇Z(0)) is a continuous function of the
values at (0,0) of κ̃ and its derivatives of order ≤ (1,1), which converge uniformly to those of k_α(u − v), i.e. Cov(∇Z(0)) →
σ_αI uniformly. So C_{x,T} → σ_αG_π(x) uniformly on Q and liminf_T inf_Q det C_{x,T} ≥ σ_α^m inf_Q det G_π > 0.
(c) *Local limits at every x ∈ U.* π(x + u/T) = E_{y,ι_x}((B_xu + ε_T(u))/T) with |ε_T(u)| ≤ C|u|²/T, so
K̃_{x,T}(u,v) = κ̃(B_xu + ε_T(u), B_xv + ε_T(v)) → k_α(B_x(u − v)) (uniform convergence and equicontinuity of κ̃). This is the
covariance of F_α∘B_x, a stationary continuous Gaussian field whose spectral measure is the image of that of F_α under a linear
bijection: no atoms.
So (f̃_{T_n}∘π) is tame on U (Def. 5 with U' = U) for every chart. By NS16 Theorem 3(ii)–(iii) and §1.1.4 (I4):
ν̄_π(x) = ν(F_α∘B_x) = |det B_x|ν_α = √det G_π(x)·ν_α, and dπ_*Leb/dvol_g = 1/√det G_π at π(x), so n ≡ ν_α and
n_∞ = ν_α·vol_g, n_∞(M) = ν_αVol(M). Theorem 3(i) with ϕ ≡ 1 ∈ C_0(M) and n_T := Σ_Γ δ_{p_Γ} (one point p_Γ on each component)
gives E*|N(f_{T_n})/T_n^m − ν_αVol(M)| → 0. As the sequence was arbitrary, the limit holds as T → ∞. ∎

(Remark 1 after Theorem A gives the lower half liminf E N(f_T)/T^m ≥ ν_αVol(M) without NS16 Theorem 3; the upper half is where
Theorem 3 is used.)

**The constant of [SW, (1.4)].** SW (1.1)–(1.3): Δφ_j + t_j²φ_j = 0 and f = Σ_{αT≤t_j≤T} c_jφ_j (α < 1), resp. Σ_{T−η(T)≤t_j≤T}
(α = 1, with η → ∞, η = o(T); in §2.1 SW assume η = T^β, 0 < β < 1/2). This is our f_T with V = 0, λ_j = t_j². SW (1.4): with
probability tending to 1, |C(f)| ∼ β_{n,α}(ω_n/(2π)^n)Vol(M)T^n, i.e. |C(f)|/T^n → c_SW := β_{n,α}ω_n(2π)^{−n}Vol(M) in
probability (|C(f)| = N(f)). Theorem C gives N(f_T)/T^n → ν_αVol(M) in L¹, hence in probability; limits in probability are
unique, so **c_SW = ν_αVol(M)**, i.e. β_{n,α}ω_n(2π)^{−n} = ν_α. This uses nothing about how SW define β_{n,α}, and Theorem C
also shows that (1.4) holds (in mean, hence with probability → 1), for windows without SW's restriction η = T^β, β < 1/2.
*Cross-check with SW's own identification and a notational caveat.* SW §4 (Theorem 4.2(2) and the sentence after it, "part (2)
is equivalent to Σ_{H} c_{C;F}(H) = β_{n,α}ω_n(2π)^{−n}") identify β_{n,α}ω_n(2π)^{−n} with the total density of components of
the scale-invariant model g_{n,α}, whose covariance is B_{n,α}(w) = |A_α|^{−1}∫_{A_α} e(⟨w,ξ⟩)dξ (1.13). With e(z) = e^{iz},
g_{n,α} = F_α and this is ν_α, consistent with the above. In §5 SW state "the notation e(y) = e^{2πiy}"; if that convention were
used in (1.13), g_{n,α} would be F_α(2π·), whose density is (2π)^nν_α, and then (1.12), K̃_α(T;x,y) = B_{n,α}(T·d(x,y)) + O(1/T),
would be false (K2 shows that the scaled kernel converges to k_α, i.e. e(z) = e^{iz}). So the only consistent reading of
(1.12)–(1.13) is e(z) = e^{iz}, and in any case the constant in (1.4) is ν_αVol(M).

---

## 8. W6 (BMW)

**What BMW require (quoted from arXiv:1901.09000).** Setting (§1.4): M a smooth compact Riemannian d-manifold, {Φ_L}_{L∈𝓛}
Gaussian fields on M, 𝓛 ⊆ ℝ a discrete index set; for x ∈ M, T_xM ≡ ℝ^d and Φ_{x;L}(u) := Φ_L(exp_x(u/L)) (1.14), with
covariance r_{x;L}(u,v) (1.15).
- *Definition 1.6.* "We say that {Φ_L}_{L∈𝓛} possesses a translation invariant local limit as L → ∞, if, for almost all x ∈ M,
  there exists a continuous covariance kernel K_x : ℝ^d → ℝ of a stationary Gaussian field on ℝ^d, so that for all R > 0,
  lim_{L→∞} sup_{|u|,|v|<R} |r_{x;L}(u,v) − K_x(u − v)| = 0." (1.16)
- *Axioms (Definition 1.2)* on the spectral measure ρ (a probability measure): (ρ1) no atoms; (ρ2) ∫‖λ‖^p dρ < ∞ for some p > 6;
  (ρ3) spt ρ not contained in a hyperplane; (ρ4) c_NS(ρ) > 0, where E N(F;R) = c_NS(ρ)Vol B(R) + o(R^d) and N(F;R) is the number
  of **nodal domains** of F lying entirely in B(R). (BMW's numbering differs from NS16's.)
- *(1.17)*, attributed to Nazarov–Sodin: E|N(Φ_L)/(L^dVol(M)) − c_NS(ρ)| → 0, N(Φ_L) the total number of nodal domains.
- *Definition 1.7.* "Let {Φ_L} be an ensemble of Gaussian fields possessing a translation invariant local limit as L → ∞ that
  is independent of x. Assume further that the spectral measure ρ of the Gaussian field F corresponding to the limit covariance K
  satisfies (ρ1)–(ρ4). We say that {Φ_L} satisfies the nodal lower concentration property if, for every ε > 0,
  Pr{N(F;R)/(L^dVol(M)) < c_NS(ρ) − ε} = o_{L→∞}(1/L^d)."
  *Reading remark:* as printed the event contains "N(F;R)"; since it is normalized by L^dVol(M) and the definition is about the
  ensemble, the intended quantity is N(Φ_L), the total number of nodal domains of Φ_L; this is how it is used in the proof of
  Theorem 1.8 (§5: "replace (1.4) with its manifold version (1.17), and the nodal lower concentration property in Definition
  (1.4) with its manifold version in Definition 1.7"). I use this reading.
- *Theorem 1.8.* "Let {Φ_L} be a Gaussian ensemble on M possessing a translation invariant local limit K as L → ∞ that is
  independent of x. Assume further that the spectral measure ρ of the Gaussian field F corresponding to the limit covariance K
  satisfies (ρ1)–(ρ4), and also that {Φ_L} satisfies the nodal lower concentration property in Definition 1.7. Then
  L^dVol(M)/N(Φ_L) → 1/c_NS(ρ) in mean." (1.20). Its proof (§5) uses only (1.17), Definition 1.7 and N(Φ_L) ≥ 1.
- *§2.1.3.* BMW's band-limited ensemble (2.3) is f_T with V = 0 (windows: T − η(T) ≤ √λ_j ≤ T, η = o(T), η → ∞), and they state
  that it has a translation-invariant local limit with the annulus (sphere) spectral measure; for the nodal lower concentration
  property they write that it is not known and conjecture it for all α ∈ [0,1], d ≥ 2.

**The ensemble.** V = 0, Φ_T := f_T/s_T (the unnormalized f_T cannot satisfy (1.16), its variance being ≍ s_T² → ∞; dividing by
√K_T(x,x) instead changes nothing below), indexed by any discrete sequence T_n ↑ ∞; T_xM ≡ ℝ^d through a linear isometry.

**Lemma D1 (c_NS(ρ̂_α) = ν_α).** For F = F_α, α ∈ [0,1]: a.s. #{components of Z(F) contained in B(R)} ≤ #{nodal domains contained
in B(R)} ≤ #{components contained in B(R+1)}; hence c_NS(ρ̂_α) = ν_α (NS16 Theorem 1 with S the unit ball).
*Proof.* a.s. Z := Z(F) is a smooth hypersurface (I9, Lemma 5). First inequality: Γ ↦ D_Γ (the domain adjacent to Γ from inside)
is injective (§6), and D_Γ ⊂ Ω_Γ ⊂ B(R) (ℝ^d ∖ B(R) is connected). Second: for a domain D ⊂ B(R) let W be the unbounded component
of ℝ^d ∖ D̄; then ∅ ≠ ∂W ⊂ ∂D ⊂ Z. Take q ∈ ∂W and Γ_D the component of Z through q; Γ_D ⊂ ∂D (the points of a component of Z
lying in ∂D form an open and closed subset of it). Near q, Z cuts a small ball into two half-balls H_1 ⊂ D and H_2; W meets the
ball and misses D̄ ⊃ H̄_1, so W meets H_2. W is connected, unbounded and disjoint from Γ_D ⊂ D̄, so W ⊂ ext(Γ_D); hence
H_2 ⊂ ext(Γ_D), H_1 lies on the other side, D ⊂ Ω_{Γ_D}, and D is the domain adjacent to Γ_D from inside: D = D_{Γ_D}. So D ↦ Γ_D
is injective, with Γ_D ⊂ D̄ ⊂ B̄(R) ⊂ B(R+1). ∎

**Lemma D2 (domains versus components on M).** If 0 is a regular value of h ∈ C^∞(M) (M closed, connected), N = number of
components of h^{−1}(0) and D = number of components of M ∖ h^{−1}(0), then N + 1 − b_1(M; ℤ/2) ≤ D ≤ N + 1. Moreover, for
T ≥ T_*, 0 is a.s. a regular value of f_T.
*Proof.* Z = h^{−1}(0) is two-sided (normal ∇h), so it has a tubular neighbourhood W ≅ Z × (−1,1); with U = M ∖ Z,
U ∩ W ≅ Z × ((−1,0) ⊔ (0,1)) has 2N components. Mayer–Vietoris with ℤ/2 coefficients,
H_1(M) → H_0(U∩W) → H_0(U) ⊕ H_0(W) → H_0(M) → 0, gives 2N − r = D + N − 1 with r = rank(H_1(M) → H_0(U∩W)) ∈ [0, b_1].
Regularity: by K1 and K4 the covariance of (Y(0), ∇Y(0)) tends to diag(1, σ_αI) uniformly in (x, ι), so the density of
(f_T(x), ∇f_T(x)) (in normal coordinates) is bounded on M for T ≥ T_*; the proof of [TB, Lemma 5] in finitely many charts (f_T is
C^∞) gives P{∃x : f_T(x) = 0, ∇f_T(x) = 0} = 0. Then N(f_T) = lim_k Σ (stable counts) is measurable as in §4, Step 1. ∎

**Verification of the hypotheses of Theorem 1.8 (V = 0; α ∈ [0,1) and windows).**
1. *Definition 1.6.* r_{x;T}(u,v) = κ_{x,ι,T}(u,v) → k_α(u − v) uniformly on |u|,|v| < R, for **every** x (K2; for T > R/r_c the
   scaled field is defined on |u| < R). K_x = k_α is continuous, the covariance of the stationary F_α, independent of x (and of
   ι, by isotropy).
2. *Axioms.* ρ = ρ̂_α (or its 2π-rescaling; the axioms are invariant): (ρ1) no atoms (I4); (ρ2) compact support, every moment;
   (ρ3) not in a hyperplane (I4); (ρ4) c_NS(ρ̂_α) = ν_α > 0 (Lemma D1 and I4).
3. *Definition 1.7.* Let ε > 0. By Lemma D2, a.s. N_dom(Φ_T) ≥ N(f_T) + 1 − b_1. So
   {N_dom(Φ_T)/(T^dVol(M)) < ν_α − ε} ⊂ {N(f_T) < (ν_αVol(M) − εVol(M)/2)T^d} for T large, which by Theorem A has probability
   ≤ exp(−cD_T) ≤ exp(−c'T^{d−1}) = o(T^{−d}) (D_T ≳ T^{d−1} in all cases, d ≥ 2).
4. *(1.17).* By Theorem C and |N_dom(Φ_T) − N(f_T) − 1| ≤ b_1 a.s.: E|N_dom(Φ_T)/(T^dVol(M)) − ν_α| → 0.
**Conclusion (1.20), re-proved.** Let X_T := N_dom(Φ_T)/(T^dVol(M)), c := ν_α, ε ∈ (0, c/2). N_dom ≥ 1 (Z(Φ_T) has empty
interior), so 1/X_T ≤ T^dVol(M). Then
E|1/X_T − 1/c| ≤ E|X_T − c|/(c(c − ε)) + (T^dVol(M) + 1/c)·P{X_T < c − ε} → 0 by items 4 and 3.
So the ensembles satisfy Definition 1.7 and the conclusion of Theorem 1.8 holds for them. ∎

---

## 9. W7 (N092, window reading)

**Normalization of a.** NS09 (and NS16 §1.6.3): for the random spherical harmonic f_n of degree n on the round unit sphere 𝕊²
(area 4π, −Δf_n = n(n+1)f_n), P{|N(f_n)/n² − a| > ε} ≤ C(ε)e^{−c(ε)n}; the N092 sheet writes N(f_n)/n² → a and N ≈ aλ with
λ = n(n+1) (equivalent, n²/(n(n+1)) → 1).
*Claim: a = 4πν_1*, ν_1 the Nazarov–Sodin constant of the planar monochromatic wave F_1 (spectral measure uniform on the unit
circle, covariance J_0(|w|)). Proof: apply NS16 Theorem 3 to f_n/√K_n(x,x), K_n(x,y) = ((2n+1)/4π)P_n(cos d(x,y)) (addition
theorem), with L = n. (i) Local limit: n·d(E_x(u/n), E_x(v/n)) = |u − v|(1 + O(r²/n²)) and P_n(cos(z/n)) → J_0(z) locally
uniformly (Mehler–Heine), so the scaled kernel tends to J_0(|u − v|) = ∫e^{i⟨u−v,ω⟩}dσ(ω)/2π uniformly on compacts, at every x.
(ii) Derivative bounds: the proof of K3 applies verbatim to the space H_n (eigenvalue n(n+1) ≤ 2n², K_n(y,y) = (2n+1)/4π
exactly), hence K4 and the tameness verification of §7 go through unchanged. So E|N(f_n)/n² − ν_1·4π| → 0, and comparing with
NS09 (limits in probability are unique) a = 4πν_1.

**W7.** Take M = 𝕊² with any smooth metric g of area 4π, any V, windows with η → ∞, η = o(T). Then:
- N(f_T)/T² → ν_1·Vol(M) = 4πν_1 = a in mean, by Theorem C (m = 2, F_1, Vol = 4π). No curvature condition on g is needed: only
  Hörmander's O(T^{m−1}) remainder, valid on every closed manifold, enters.
- D_T = (Vol(M)/4π)(T² − (T−η)²) + O(T) = 2ηT − η² + O(T) ≥ ηT for T ≥ T_0 (K1 with m = 2, ω_2 = π; this is Weyl's law
  #{λ_j ≤ λ} = λ + O(√λ) for area 4π). So Theorem A (windows, ℓ = 0) gives P{N(f_T) < (a − ε)T²} ≤ exp(−cD_T) ≤ exp(−cηT) for
  T ≥ T_0, with c depending on ε, g, V but not on η.
*Normalization checks.* (1) λ = T² versus n(n+1): every eigenvalue in the window lies in [(T−η)², T²] = T²(1 + O(η/T)), so
normalizing by T², by any λ_j in the window, or by n(n+1) on the round sphere gives the same limit. (2) Area: the limit is
ν_1·Area, so a appears exactly because the area is 4π; for area A it would be aA/4π. (3) The constant is metric-independent.

---

## 10. W8 (literature check)

**Searches done** (arXiv API, 21 Dec 2026; query strings verbatim): `all:"band-limited" AND all:nodal`;
`all:"band limited" AND all:nodal`; `abs:"band-limited" AND abs:"nodal"`; `abs:nodal AND abs:components AND abs:concentration`;
`abs:"lower concentration" AND abs:nodal`; `abs:"exponential concentration" AND abs:nodal`; `abs:nodal AND abs:"large deviation"`;
`abs:nodal AND abs:deviations AND abs:"connected components"`; `abs:"Nazarov-Sodin" AND abs:concentration`;
`abs:"monochromatic random waves" AND abs:concentration`; `abs:"random waves" AND abs:"nodal domains" AND abs:manifold`;
`abs:"Riemannian manifold" AND abs:"nodal components" AND abs:random`; `abs:"nodal" AND abs:"lower tail"`;
`abs:"number of nodal domains" AND abs:"concentration"`; `abs:"random spherical harmonics" AND abs:concentration`;
`abs:Kostlan AND abs:nodal AND abs:concentration`; `abs:"arithmetic random waves" AND abs:"nodal components"`;
`abs:"Gaussian Laplace eigenfunctions"`; `abs:"random waves" AND abs:"nodal" AND abs:"concentration"`;
`abs:"band-limited" AND abs:"Gaussian" AND abs:"manifold" AND abs:"components"`; `abs:"nodal domains" AND abs:"fluctuations" AND
abs:"manifold"`; `abs:"zero set" AND abs:"connected components" AND abs:"Gaussian" AND abs:"concentration"`;
`abs:"excursion sets" AND abs:"concentration" AND abs:"number of components"`; `abs:"Riemannian random waves"`;
`abs:"random band-limited"`. Citation scans (a public scholarly citation-index API) of all works citing SW (103) and NS16 (178),
filtered by title keywords (concentrat, deviation, lower tail, fluctuat, exponential). The same scan for BMW, and a scan in a
second open citation index, were rate-limited (HTTP 429) and could not be completed. Abstracts/texts read for the relevant hits.

**What is known (with rate), by setting.**
- *Round sphere 𝕊²:* NS09 (arXiv:0706.2409): exponential concentration of N(f_n)/n² for random spherical harmonics of a single
  degree n (an eigenspace, not a band or a window with η → ∞). Lakshmi Priya (arXiv:2012.10302): exponential concentration for
  random spherical harmonics on geodesic balls slightly larger than the wavelength scale (a 2026 journal version titled
  "Concentration for the nodal component count of Gaussian Laplace eigenfunctions" appeared among the citers; presumably the same
  paper, not checked separately). Nazarov–Sodin arXiv:2006.07730 is a variance lower bound, not a concentration bound. For the
  Kostlan ensemble on spheres BMW cite a lower-concentration result ([BMR18] in BMW); Kostlan is not a band/window ensemble.
- *Flat tori:* Rozenshein (arXiv:1604.00638): exponential concentration of N_L/L^d for arithmetic random waves (single
  eigenspaces) on 𝕋^d, d ≥ 2, around medians/means, and around ν when the limit exists. Lakshmi Priya: arithmetic random waves on
  geodesic balls in 𝕋². (Inside this repository, N095 item (13) — verified, [TB] — proves an exponential lower tail for
  trigonometric polynomials on flat tori, which for the ball cutoff is the α = 0 band on a flat torus; I found no publication of it.)
- *Euclidean space (not manifold ensembles):* Lakshmi Priya: monochromatic waves on growing balls of ℝ² (exponential);
  Rivera–Vanneuville (arXiv:1711.05009, Theorem 1.4): planar stationary fields with |κ(x)| ≤ C|x|^{−α}, α > 4 (polynomial rate)
  or Gaussian decay (exponential rate) — this excludes F_α, whose covariance decays like |x|^{−(m+1)/2} or |x|^{−(m−1)/2} and
  changes sign; McAuley (arXiv:2601.04002, 2026): concentration bounds under covariance-decay assumptions on ℝ^d; its survey
  paragraph lists exactly the sphere (NS09), the Euclidean/torus eigenfunction results, and the decay-based Euclidean results.
- *Explicit statements that the band-limited case was open:* NS16 §1.6.3: "We were unable to prove the exponential concentration
  for other ensembles considered here. The difficulty is caused by the small components, which do not exist when f_L is an
  eigenfunction of the Laplacian." BMW §2.1.3 (2021): for band-limited functions it is "not known … whether the nodal lower
  concentration property (1.11) holds", and they "believe that the nodal lower concentration property should hold for both F and
  {Φ_T}_T for all α ∈ [0, 1], in all dimensions d ≥ 2".

**Verdict on W8:** supported. No hit gives a lower-concentration bound with a rate for band-limited (α < 1) or window (η → ∞)
ensembles on a general closed manifold; the published manifold results are for eigenspace ensembles on the round sphere (NS09,
Lakshmi Priya) and on flat tori (Rozenshein, Lakshmi Priya). Absence cannot be proved by a search; the scan of BMW's citers was
not completed.

---

## 11. Numerics (evidence only, not used in any proof)

`code_blind_A/sphere_windows.py` (1 core, `nice -n 10`; output in `code_blind_A/sphere_windows_output.txt`): window ensembles on
the round unit sphere (area 4π, V = 0), J_T = {l : (T − η)² ≤ l(l+1) ≤ T²} with all 2l + 1 real orthonormal spherical
harmonics of each such degree; synthesis by orthonormal Legendre recursion + FFT in φ on a grid with ≥ 10 points per wavelength;
N(f_T) = (number of nodal domains) − 1 (Lemma D2 with b_1(𝕊²) = 0), domains counted with periodic φ and explicit pole nodes.
Self-test: cos θ, 3cos²θ − 1 and xy − 0.1 give 1, 2, 2 components; the addition theorem holds to 3·10^{−15}.

| T | η | samples | D_T (2ηT − η²) | mean N/T² | sd | min | mean N/λ̄ | fraction with N/T² < 0.9·mean |
|---|---|---|---|---|---|---|---|---|
| 30 | 5 | 400 | 275 (275) | 0.0524 | 0.0067 | 0.0311 | 0.0619 | 0.203 |
| 60 | 8 | 400 | 896 (896) | 0.0529 | 0.0035 | 0.0428 | 0.0604 | 0.060 |
| 90 | 10 | 200 | 1700 (1700) | 0.0546 | 0.0024 | 0.0480 | 0.0610 | 0.010 |
| 120 | 12 | 100 | 2736 (2736) | 0.0552 | 0.0019 | 0.0506 | 0.0609 | 0.000 |

(λ̄ = mean eigenvalue of the window.) Reading: (i) D_T = 2ηT − η² exactly here, as in §9; (ii) N/λ̄ ≈ 0.060–0.062, the size of
the NS09 constant a (Bogomolny–Schmit's percolation prediction is (3√3 − 5)/π ≈ 0.0624; reported numerical values are slightly
below), while N/T² approaches it from below at the rate T²/λ̄ = 1 + O(η/T), consistent with W7's normalization by T² only in the
limit η/T → 0; (iii) the spread shrinks roughly like D_T^{−1/2} and the lower-deviation frequency drops quickly, consistent with
W2. Nothing here tests a non-round metric or V ≠ 0.

---

## 12. Weak points and remarks (nothing found contradicts W1–W8)

1. **Hörmander for V ≠ 0** (I1): CH15/CH16 restate Hörmander's Theorem 4.4 only for Δ_g. For P = −Δ + V I use the theorem in its
   general form (positive elliptic self-adjoint operator, applied to P + c), quoted from memory because the 1968 paper could not
   be downloaded. W1–W5 and W7 with V ≠ 0 rest on this; the V = 0 cases (SW constant, W6, the round-sphere identification of a)
   rest only on the CH restatements. Only the undifferentiated near-diagonal statement with O(λ^{m−1}) remainder is used.
2. **Quoted from memory, standard:** Gilbarg–Trudinger Theorems 8.8, 8.10, 8.20; Azaïs–Wschebor Theorem 6.2 and Proposition 6.5
   (used only for the finiteness of ν_α(ℓ) in W4); Mehler–Heine (W7, identification of a); C^∞ version of F_α.
3. **BMW, two reading remarks** (W6): Definition 1.6 can only hold for a normalized ensemble (I use f_T/s_T, as the brief says
   "normalized ensembles"); in Definition 1.7 the printed "N(F;R)" must be N(Φ_L) (the proof in BMW §5 uses it so).
4. **SW notation** (W5): SW §5 declares e(y) = e^{2πiy}; read literally in (1.13) this would contradict (1.12). The identification
   of the constant in (1.4) does not depend on this (uniqueness of limits in probability).
5. **SW's window restriction** η = T^β, 0 < β < 1/2 (SW §2.1) is not needed: Theorem A and Theorem C hold for every η → ∞,
   η = o(T), because Hörmander's remainder is O(T^{m−1}) = o(ηT^{m−1}).
6. **K7 (cells)** is a routine packing argument written tersely; only disjointness and nρ^m ≥ (1 − θ)Vol(M)T^m are used.
7. **Constants** are not tracked (owner directive). The constant c of W2 is η-independent for the structural reason in §4:
   C_PP (K5) and the local choices (ρ, M_t, μ, from the fixed limit field F_1) do not involve η.

## Progress log (PT)
- 09:00 skeleton written; brief, ROLES.md, sheets N095/N092/N094 and the allowed `targets/trig-lower-tail/` files read.
- 09:15 §0.1–§3 written (reading record, setting, imported results I1–I9, kernel/analytic lemmas K1–K8).
- 09:20 W8 searches run (arXiv API; citation-index scans of the citers of SW and NS16; BMW scan rate-limited); Latała–Matlak
  checked.
- 09:24 §4 (Theorem A: W1, W2, W4 lower tail), §5 (W3), §6 (ν_α(ℓ)) written.
- 09:26 §7 (W5, SW constant), §8 (W6), §9 (W7), §10 (W8) written.
- 09:28 numerics on the round sphere run (§11); §12 written.
- 09:31 verdict table (§0) filled; full proofread (notation fix in I5; neutral naming of citation services in §10); hygiene
  checks (first line, no names, no caches, small code files). Finished: W1–W7 VALID, W8 VALID as far as the search goes.
