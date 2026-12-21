Curated by Paata Ivanisvili

# bandlimited-lower-tail — Constructor A

Target: N095(b) for the band-limited and window ensembles of Sarnak–Wigman on a closed manifold (also the metric
reading of N092(i)). Tenth pass, rank 3. Role: Constructor A (`targets/ROLES.md`).

Started 2026-12-21 08:17 PST. Saved after each section:
- §§0–12 by 08:27;
- §§13–14 at 08:36;
- §§15–17 at 08:42;
- the exact quotation of [Hö68, Theorem 5.1] (replacing an unverified reading of Theorem 4.4) at 08:46;
- complete version at the end of the file.

**STATUS: PROVED.** Theorem 3(a) and (a′) are proved for every closed (M, g), every V, and every window with
η → ∞, η = o(T). Also proved: (b) at α = 0, (c), Proposition I, and the BMW and N092 corollaries. Not obtained: bounded
windows (C11) and optimality of the speed for α > 0 and for windows (C12).

---

## 0. Claim ledger

Notation is fixed in §1. "Proved" means proved here from the cited theorems, whose exact statements and hypotheses are
in §2. The only external inputs that are not elementary are:
- Hörmander's pointwise Weyl law for elliptic differential operators ([Hö68, Theorem 5.1], quoted from the paper);
- interior elliptic regularity and Sobolev embedding;
- NS16 Theorems 1 and 3;
- the Borell–Sudakov–Tsirelson isoperimetric inequality;
- for (b) only, Royen's Gaussian correlation inequality.

| # | Claim | Tag |
|---|-------|-----|
| C1 | **Lemma W.** Uniformly for d(x,y) ≤ r_0/T, the band kernel is (2π)^{−m}T^m Ψ_α(T d(x,y)) + O(T^{m−1}) (α ∈ [0,1)), and the window kernel is (2π)^{−m}ηT^{m−1}J(T d(x,y)) + O(T^{m−1} + η²T^{m−2}); for any V ∈ C^∞. Only the zeroth-order kernel is used anywhere in this file. | [proved] from [Hö68, Theorem 5.1] applied to P + C_V, whose principal symbol does not see V (§2, H; text of the theorem checked), and Lemma D |
| C2 | **Lemma E / Lemma PP.** Rescaled interior elliptic estimate; Plancherel–Pólya on E_T = 1_{(−∞,T²]}(P)L²(M): Σ_cells sup_cell\|h\|² ≤ C_PP T^m ‖h‖²_{L²(M)} for cells of side R/T (R ∈ ℕ), with C_PP independent of T and R. | [proved] (from interior elliptic regularity and Sobolev embedding) |
| C3 | **Lemma CL.** Uniform local convergence in law in C¹ of the rescaled fields to F_α∘G(x)^{1/2} (chart coordinates), for bands and for windows with η → ∞, η = o(T). No derivative version of the local Weyl law is needed (tightness comes from Lemma E). | [proved] |
| C4 | **Theorem 3(a)** (α ∈ [0,1), every closed (M,g), every V): P{N(f_T) < (ν_α Vol(M) − ε)T^m} ≤ exp(−c D_T), T ≥ T_0. | [proved] |
| C5 | **Theorem 3(a′)** (windows, every η with η(T) → ∞ and η(T)/T → 0, not only η = T^β with β < 1/2): the same bound with ν_1, speed D_T ≍ ηT^{m−1}; c does not depend on η(·), only T_0 does. | [proved] |
| C6 | **Theorem 3(b)** (α = 0, band {λ_j ≤ T²}): P{N(f_T) = 0} ≥ exp(−C D_T); so the speed D_T in (a) is optimal at α = 0. | [proved] (uses [Ro14]) |
| C7 | **Theorem 3(c)** (levels): (a), (a′) for N_ℓ(f_T) = #components of {f_T = ℓ s_T}, with ν_α(ℓ) := lim_R R^{−m}E N(F_α − ℓ; (0,R)^m) = sup_R (·). | [proved] |
| C8 | **Proposition I.** E\|N(f_T)/T^m − ν_α Vol(M)\| → 0 (bands and windows; NS16 Theorem 3, tameness checked here without derivative local Weyl laws). Hence the constant in [SW, (1.4)] is β_{m,α}ω_m(2π)^{−m} = ν_α; the value β_{1,α} = √((1+α+α²)/3) quoted by [SW] confirms this reading. | [proved] (NS16 Theorem 3 cited) |
| C9 | **Corollary BMW.** For V = 0 and α ∈ [0,1), and for windows with η → ∞, η = o(T), the normalized ensemble Φ_T = f_T/s_T satisfies the nodal lower concentration property of [BMW, Definition 1.7] (with the typo 𝒩(F;R) read as 𝒩(Φ_L)), at exponential speed; all hypotheses of [BMW, Theorem 1.8] hold, so T^m Vol(M)/𝒩(Φ_T) → 1/c_NS(ρ_α) in mean. This settles the question left open in [BMW, §2.1.3] for these ensembles (windows only for η → ∞). | [proved] (the conclusion of [BMW, Thm 1.8] is also rederived directly in §12, in three lines) |
| C10 | **Corollary N092.** On (S², g), any smooth metric of area 4π, any V: for windows of width η(T) → ∞, η = o(T) in frequency, N(f_T)/T² → a in mean and P{N(f_T) < (a − ε)T²} ≤ exp(−cηT), where a = 4πν_1 is the constant of NS09. | [proved] (identification a = 4πν_1 via NS16 Theorem 3 for spherical harmonics, §12) |
| C11 | Windows of bounded width (η = O(1), e.g. single clusters, CH15's (T, T+1]) are **not** reached: the route needs a local limit, which there requires non-self-focal hypotheses (CH15), and fails on the round sphere for single clusters. | [failed] (outside the route; not attempted further) |
| C12 | Optimality of the speed for α ∈ (0,1) and for windows (a lower bound exp(−C D_T) for some event N ≤ (ν − ε')Vol T^m). | [failed] (not obtained; the ground-state shift of (b) needs λ_0 in the band) |
| C13 | Literature: no lower-concentration bound (exponential or o(T^{−m})) for band-limited or window ensembles on a general closed manifold was found; see §13 for the searches. | NEW AS FAR AS WE CAN TELL |
| C14 | Numerical sanity check of Lemma W for windows on the round S² (Legendre sums vs J_0), including η = T^β with β ≥ 1/2. | [numerical] (§14) |

---

## 1. Setting, conventions and statements

### 1.1 Operator and spectrum
(M, g) is a closed (compact, no boundary) connected Riemannian manifold of dimension m ≥ 2, dvol its Riemannian measure,
V ∈ C^∞(M; ℝ), and P = −Δ_g + V (Δ_g ≤ 0). P is essentially self-adjoint on C^∞(M), with discrete spectrum
λ_0 < λ_1 ≤ λ_2 ≤ … → ∞ (λ_0 simple, §2.G) and a real orthonormal eigenbasis (φ_j) of L²(M), φ_j ∈ C^∞(M). Finitely many
λ_j may be negative; put t_j := sgn(λ_j)|λ_j|^{1/2}, so Pφ_j = t_j²φ_j whenever λ_j ≥ 0 (the brief's notation).
For T > 0 let E_T := span{φ_j : λ_j ≤ T²} = 1_{(−∞,T²]}(P)L²(M).

### 1.2 The ensembles
Fix α ∈ [0,1), or "windows" (α = 1) with a function η: [1,∞) → (0,∞) such that **η(T) → ∞ and η(T)/T → 0**. Index sets:
- α ∈ (0,1): J_T = {j : α²T² ≤ λ_j ≤ T²} (i.e. αT ≤ t_j ≤ T);
- α = 0: J_T = {j : λ_j ≤ T²} (all eigenvalues up to T², including the finitely many negative ones; for V ≥ 0 this is
  0 ≤ t_j ≤ T). This convention matters only for (b);
- windows: J_T = {j : (T − η)² ≤ λ_j ≤ T²} (T − η ≤ t_j ≤ T), for T with η(T) ≤ T/2.

f_T := Σ_{j∈J_T} ξ_j φ_j with ξ_j i.i.d. N(0,1). D_T := #J_T, s_T := (D_T/Vol(M))^{1/2}, and
B_T(x,y) := Σ_{j∈J_T} φ_j(x)φ_j(y) = E f_T(x)f_T(y). The law of f_T does not depend on the choice of the orthonormal
basis of span{φ_j : j ∈ J_T}. N(f) is the number of connected components of Z(f) = f^{−1}(0) ⊂ M, and for an open
O ⊂ M, N(f; O) is the number of those contained in O. Components contained in pairwise disjoint open sets are distinct,
so N(f) ≥ Σ_i N(f; O_i) for pairwise disjoint open O_i.

By Lemma W (§3): D_T = (2π)^{−m}ω_m(1 − α^m)Vol(M)T^m(1 + O(1/T)) for α ∈ [0,1), and
D_T = (2π)^{−m}mω_m Vol(M) ηT^{m−1}(1 + O(1/η + η/T)) for windows (ω_m = volume of the unit ball of ℝ^m).

### 1.3 Limit fields and constants
A_α := {ξ ∈ ℝ^m : α ≤ |ξ| ≤ 1} for α ∈ [0,1), with ρ̂_α := Lebesgue measure on A_α divided by |A_α| = ω_m(1 − α^m);
for α = 1, ρ̂_1 := surface measure on S^{m−1} divided by |S^{m−1}| = mω_m. Put
  k_α(w) := ∫ e^{i⟨w,ξ⟩} dρ̂_α(ξ),  w ∈ ℝ^m,
a real, even, radial, positive definite function with k_α(0) = 1. F_α is the centred stationary Gaussian field on ℝ^m with
covariance k_α (C^∞ version: ρ̂_α has compact support). In the e^{2πi⟨x,λ⟩} convention of NS16, the spectral measure of
F_α is ρ_α := image of ρ̂_α under ξ ↦ ξ/2π. It has no atoms, compact support, is not carried by a hyperplane, and its
support contains the sphere {|λ| = 1/2π}; so NS16 Theorem 1 applies, including (ρ4) (§2.N), and
  **ν_α := ν(ρ_α) > 0**, the Nazarov–Sodin constant of F_α (components per unit volume).
For an invertible matrix A, ν(F_α∘A) = |det A| ν_α (count components of F_α in the convex sets A(S(R))).

### 1.4 Statements

**Theorem 3.** Let (M,g), V be as in §1.1.

(a) Let α ∈ [0,1). For every ε > 0 there are c > 0 and T_0, depending only on ε, M, g, V, α, such that
  P{N(f_T) < (ν_α Vol(M) − ε)T^m} ≤ exp(−c D_T)  for all T ≥ T_0.

(a′) Windows, η(T) → ∞, η(T)/T → 0. For every ε > 0 there is c > 0 depending only on ε, M, g, V (not on η), and T_0
depending also on η(·), such that P{N(f_T) < (ν_1 Vol(M) − ε)T^m} ≤ exp(−c D_T) for T ≥ T_0. Here D_T ≍ ηT^{m−1}.

(b) α = 0 (band {λ_j ≤ T²}). There are C and T_0 with P{N(f_T) = 0} ≥ exp(−C D_T) for T ≥ T_0. Hence the speed D_T in
(a) cannot be improved at α = 0 (for 0 < ε < ν_0 Vol(M)).

(c) Levels. For ℓ ∈ ℝ let N_ℓ(f) be the number of components of {f = ℓ s_T} and
ν_α(ℓ) := lim_{R→∞} R^{−m} E N(F_α − ℓ; (0,R)^m), which exists, equals the supremum over R ≥ 1, and is finite. Then (a)
and (a′) hold with N, ν_α replaced by N_ℓ, ν_α(ℓ), with c, T_0 depending also on ℓ.

The events in (a), (a′), (c) are contained in Borel sets with the stated probabilities, so the bounds hold for outer
probabilities; measurability of N(f_T) is not needed (it holds anyway).

**Proposition I** (identification). For α ∈ [0,1) and for windows, E|N(f_T)/T^m − ν_α Vol(M)| → 0. In particular
N(f_T)/T^m → ν_α Vol(M) in probability, which is [SW, (1.4)] with β_{m,α}ω_m(2π)^{−m} = ν_α.

Consequences (§12): [BMW, Definition 1.7] holds for these ensembles, hence [BMW, Theorem 1.8]; and, for m = 2,
M = (S², g) of area 4π, the exponential lower tail for the window reading of N092(i).

**Remarks on the setting.** (1) The relation to the brief: the brief's ν_α Vol(M) is the constant of [SW, (1.4)];
Proposition I proves that it equals ν_α Vol(M) with ν_α defined directly from the local limit as above. [SW, §2.1]
writes the kernels with e(⟨w,ξ⟩) and without the factor (2π)^{−n}; taken literally with e(y) = e^{2πiy} this is not
consistent with Weyl's law, while (1.4) itself is consistent with ν_α (check at n = 1 in §11). Nothing below depends on
[SW, §2.1]; the kernel asymptotics are rederived in §3 from [Hö68, Theorem 5.1].
(2) The window range η → ∞, η = o(T) is exactly the range of [SW, (1.3)]; the extra restriction η = T^β, β < 1/2,
mentioned in [SW, §2.1] is not needed here, because only the zeroth-order kernel enters (Lemma W(b)).
(3) The plan's input "P(good set) ≥ 1/3 from [SW, (1.4)] and NS16" is replaced by a reverse Markov bound from the mean
of the stable counts (§8), which needs only the lower bound for the mean. The plan's localized-kernel Plancherel–Pólya
inequality is replaced by a proof via interior elliptic regularity (§4), which also covers V ≠ 0.

---
## 2. Cited theorems (exact statements, hypotheses, and how they are used)

**H (Hörmander's pointwise Weyl law).** [Hö68, §5, (5.1) and Theorem 5.1], quoted from the text of the paper (a copy
was read in /tmp).
- *Setting* ([Hö68, §1 and §5]). P is an elliptic differential operator of order m with C^∞ coefficients on a
  paracompact manifold Ω of dimension n. It is formally positive: (Pu, u) ≥ c(u, u) for u ∈ C_0^∞(Ω), with c > 0 and
  (u, v) = ∫u v̄ dx for a fixed positive C^∞ density dx. P̂ is a positive self-adjoint extension, with spectral resolution
  {E_λ}, and e(x, y, λ) is the kernel of E_λ.
- *Adapted phase.* In a local coordinate patch ω in which Lebesgue measure agrees with dx, choose ψ(x, y, ξ),
  homogeneous of degree 1 in ξ ∈ ℝ^n, with
    p(x, grad_x ψ) = p(y, ξ),  ψ(x, y, ξ) = ⟨x − y, ξ⟩ + O(|x − y|²|ξ|) as x → y,   (5.1)
  where p is the principal symbol of P.
- *Theorem 5.1.* "For x and y in a compact subset of ω and sufficiently close we have uniformly
    |e(x, y, λ) − (2π)^{−n} ∫_{p(y,ξ)<λ} e^{iψ(x,y,ξ)} dξ| ≤ C(1 + |λ|)^{(n−1)/m}   (5.2)
  if ψ is homogeneous in ξ of degree 1 and satisfies (5.1)."

Hörmander proves this through P̂^{1/m} (Seeley [Se67]) and his Theorem 4.4 for first-order operators. No assumption on
the geodesic flow is made.

The copy read is a text extraction of the paper. In it, (5.1) and the surrounding text are legible, but the display
(5.2) is garbled. It was read as above, which is consistent with the diagonal case (5.3) printed right after it,
"|e(x,x,λ) − (2π)^{−n}∫_{p(x,ξ)<λ}dξ| ≤ C(1 + |λ|)^{(n−1)/m} uniformly in compact subsets of Ω", and with the
restatement of [Hö68, Thm 4.4] in [CH15, (1.11)].

*Use.* We apply it on Ω = M, with dx = dvol_g, m = 2 and P_V := P + C_V, where C_V := 1 + max(0, −min V). Then P_V is
formally positive with c = 1, its self-adjoint extension is unique, and its eigenfunctions are the φ_j, with eigenvalues
λ_j + C_V. The principal symbol is p(y, ξ) = g^{ij}(y)ξ_iξ_j: **the potential does not enter the main term of (5.2)**.
Coordinates in which Lebesgue measure equals dvol_g (i.e. det(g_ij) ≡ 1) exist near every point, for instance by
rescaling one coordinate of any chart.

For V = 0 the normal-coordinate form of the same estimate, uniform for d(x, y) < r_0/μ, is stated in
[CH15, (1.11)–(1.12)] and [CH18, (4)–(5)]. We do not use it: Lemma W below derives the form we need directly from (5.2)
and Lemma D.

**Ev (interior elliptic regularity).** [Ev10, §6.3.1, Theorems 1 and 2]. Let U ⊂ ℝ^m be bounded and open,
L u = −Σ_{i,j}(a^{ij}u_{x_j})_{x_i} + Σ_i b^iu_{x_i} + cu with a^{ij} = a^{ji}, θ|ξ|² ≤ a^{ij}(x)ξ_iξ_j (θ > 0), and
a^{ij}, b^i, c ∈ C^{k+1}(Ū), k ≥ 0. If u ∈ H¹(U) is a weak solution of Lu = f with f ∈ H^k(U), then for every open
W ⊂⊂ U, ‖u‖_{H^{k+2}(W)} ≤ C(‖f‖_{H^k(U)} + ‖u‖_{L²(U)}), with C depending only on k, U, W and the coefficients of L —
by inspection of the proof, only through θ and the C^{k+1}(Ū) norms of a^{ij}, b^i, c. We use it for smooth u, uniformly
over a family of operators with common θ and common coefficient bounds.

**Sob (Sobolev embedding).** [Ev10, §5.6.3, Theorem 6]: for a ball B ⊂ ℝ^m and s > m/2 + 2,
‖u‖_{C²(B̄)} ≤ C(m, s, B)‖u‖_{H^s(B)}.

**N1 (NS16, Theorem 1; quoted).** Let F be a continuous stationary Gaussian field on ℝ^m with spectral measure ρ
(k(x) = ∫e^{2πi⟨x,λ⟩}dρ(λ)) satisfying (ρ1) ∫|λ|⁴dρ < ∞, (ρ2) ρ has no atoms, (ρ3) ρ is not supported on a linear
hyperplane. Then there is ν = ν(ρ) ≥ 0 such that for every bounded open convex S ∋ 0, N_S(R;F)/vol S(R) → ν almost
surely and in L¹ (N_S(R;F) = number of components of Z(F) contained in S(R) = RS). Furthermore ν > 0 provided (ρ4):
there are a finite compactly supported Hermitian measure μ with spt μ ⊂ spt ρ and a bounded domain D with
(𝓕μ)|_{∂D} < 0 and (𝓕μ)(u_0) > 0 for some u_0 ∈ D.
*Check for ρ_α:* (ρ1)–(ρ3) are clear. For (ρ4) take μ = normalized surface measure on {|λ| = 1/2π} ⊂ spt ρ_α; then
𝓕μ(x) = k_1(x) = Γ(m/2)(2/|x|)^{(m−2)/2}J_{(m−2)/2}(|x|) is radial, equals 1 at 0 and is negative on a sphere
|x| = r_1 (e.g. just beyond the first zero of J_{(m−2)/2}); take D = B(0, r_1).

**N3 (NS16, Theorem 3, manifold version; quoted in substance).** Let X be an m-manifold without boundary with a volume
compatible with the smooth structure, and (f_L) a *tame* parametric Gaussian ensemble on X (L ranging over a countable
set accumulating only at +∞). Then there is a locally finite measure n_∞ such that for every choice of connected
component counting measures n_L of f_L and every φ ∈ C_0(X), E^*|L^{−m}∫φ dn_L − ∫φ dn_∞| → 0; on each chart π,
n_∞ = π_*(ν̄_π dvol_Leb), ν̄_π(p) = ν(F_p^π) the Nazarov–Sodin constant of the local limit at p, and
dn_∞ = 𝔫 dvol_X with 𝔫(x) = ν̄_π(π^{−1}x)·(dπ_*vol_Leb/dvol_X)(x).
*Tameness* [NS16, Definitions 1–5]: the f_L are normalized (E f_L(x)² = 1), and for every chart π: U → X, the ensemble
f_L∘π on U satisfies: (i) local uniform controllability: for every compact Q ⊂ U, limsup_L ‖K_L‖_{L,Q,2} < ∞, where
‖K‖_{L,Q,2} = max_{|β|≤2} max_{x∈Q} L^{−2|β|}|∂_x^β∂_y^β K(x,y)|_{y=x}|, and liminf_L inf_{x∈Q} det C_{x,L} > 0, where
C_{x,L}(i,j) = L^{−2}∂_{x_i}∂_{y_j}K_L(x,y)|_{y=x}; and, for a.e. x ∈ U, (ii) for each u, v ∈ ℝ^m,
K_L(x + u/L, x + v/L) → k_x(u − v) for a continuous k_x; (iii) the spectral measure of k_x has no atoms.

**I (Gaussian isoperimetry).** [Bo75], [ST74]. γ_D standard Gaussian measure on ℝ^D, Φ_N the standard normal
distribution function. For Borel A ⊂ ℝ^D and r ≥ 0, γ_D(A + rB̄_2^D) ≥ Φ_N(Φ_N^{−1}(γ_D(A)) + r).

**GCI (Gaussian correlation inequality).** [Ro14]; exposition [LM17]. For every centred Gaussian measure γ on ℝ^n and
all closed convex sets K, L ⊂ ℝ^n symmetric about the origin, γ(K ∩ L) ≥ γ(K)γ(L). By induction, γ(∩_{k≤N}K_k) ≥
Π_k γ(K_k) for closed convex symmetric K_1, …, K_N.

**G (positive ground state).** On a closed connected (M,g), the lowest eigenvalue λ_0 of P = −Δ_g + V is simple and has
an eigenfunction φ_0 > 0 on M.
*Proof.* λ_0 = min of Q(u) = ∫(|∇u|² + Vu²)dvol over ‖u‖ = 1, u ∈ H¹. If φ is a real minimizer, so is |φ| (|∇|φ|| = |∇φ|
a.e.), hence |φ| is an eigenfunction, smooth by elliptic regularity. w := |φ| ≥ 0 satisfies −Δ_g w + (V − λ_0)^+ w =
(V − λ_0)^− w ≥ 0. By Hopf's strong maximum principle [GT, Theorem 3.5] for the operator Δ_g − c, c = (V − λ_0)^+ ≥ 0,
in coordinate balls: if w attains its minimum 0 at an interior point of a connected open set, w ≡ 0 there. Since M is
connected and w ≢ 0, the set {w = 0} is open and closed, hence empty: w > 0. So every eigenfunction for λ_0 has no zeros,
hence constant sign; two orthogonal ones cannot both have constant sign, so λ_0 is simple. ∎

**S (stable sublevel counts; repository, verified).** Lemmas 2, 3, 4, 5 of
`targets/trig-lower-tail/blind_reconstruction_A.md` (§2–§3 there; verified in `targets/trig-lower-tail/AUDIT.md`).
They are statements about C¹ functions on Euclidean cubes and are restated in §6 in the form used here.

**BMW (quoted).** [BMW, Definition 1.6]: an ensemble Φ_L on a compact Riemannian d-manifold possesses a translation
invariant local limit if for a.e. x there is a continuous covariance kernel K_x of a stationary field on ℝ^d with
lim_L sup_{|u|,|v|<R}|r_{x;L}(u,v) − K_x(u − v)| = 0 for all R, where r_{x;L}(u,v) = E Φ_L(exp_x(u/L))Φ_L(exp_x(v/L)).
[BMW, Definition 1.7]: if the limit K is independent of x and its spectral measure ρ satisfies (ρ1)–(ρ4) of [BMW,
Definition 1.2] (no atoms; a moment condition; not supported on a hyperplane; c_NS(ρ) > 0), the ensemble satisfies the
nodal lower concentration property if for every ε > 0,
  Pr(𝒩(F;R)/(L^d Vol(𝓜)) < c_NS(ρ) − ε) = o_{L→∞}(L^{−d}),
where, as the context ((1.17)–(1.20)) makes clear, 𝒩(F;R) is a misprint for 𝒩(Φ_L), the number of nodal domains of
Φ_L. [BMW, Theorem 1.8]: under Definition 1.6 with K independent of x, (ρ1)–(ρ4), and Definition 1.7,
L^d Vol(𝓜)/𝒩(Φ_L) → 1/c_NS(ρ) in mean. Its proof ([BMW, §5], "almost identical" to that of their Theorem 1.5(b))
uses in addition the law of large numbers in mean (1.17), E|𝒩(Φ_L)/(L^dVol(𝓜)) − c_NS(ρ)| → 0, which [BMW] attribute to
[Sod12, NS16]; we verify (1.17) for our ensembles in §11 (Proposition I and Lemma 12.1).
[BMW, §2.1.3] on band-limited ensembles: "it is not known whether ... the nodal lower concentration property (1.11)
holds. We believe that the nodal lower concentration property should hold for both F and {Φ_T}_T for all α ∈ [0,1], in
all dimensions d ≥ 2".

---
## 3. Kernel asymptotics at scale 1/T

Put Ψ_α(r) := ∫_{A_α} e^{irξ_1}dξ (α ∈ [0,1)) and J(r) := ∫_{S^{m−1}} e^{irθ_1}dσ(θ). Both are even, real, and Lipschitz
with constants ≤ |A_α| and ≤ mω_m; |Ψ_α| ≤ |A_α| = Ψ_α(0), |J| ≤ mω_m = J(0). Write κ_α(r) := Ψ_α(r)/Ψ_α(0) and
κ_1(r) := J(r)/J(0); by rotation invariance k_α(w) = κ_α(|w|) for all α ∈ [0,1].

### Lemma W (zeroth-order kernel asymptotics)
Fix r_0 > 0. Uniformly in x, y ∈ M with d(x,y) ≤ r_0/T, as T → ∞:
(a) α ∈ [0,1): B_T(x,y) = (2π)^{−m}T^m Ψ_α(T d(x,y)) + O(T^{m−1});
(b) windows (η ≤ T/2): B_T(x,y) = (2π)^{−m}ηT^{m−1} J(T d(x,y)) + O(T^{m−1} + η²T^{m−2}).
The O-constants depend on r_0, M, g, V, α only.

*Proof.* *Step 0: from [Hö68, (5.2)] to the scaled form.* Let μ_j := (λ_j + C_V)^{1/2} and
  e(x,y,μ) := Σ_{μ_j≤μ}φ_j(x)φ_j(y),  e^−(x,y,μ) := Σ_{μ_j<μ}φ_j(x)φ_j(y),
the kernels of 1_{(−∞,μ²]}(P_V) and 1_{(−∞,μ²)}(P_V). Hörmander's E_λ (λ = μ²) is one of the two, and each is a
one-sided limit in μ of the other. *Claim:* for every r_1 > 0 there is C with
  |e(x,y,μ) − (2π)^{−m}μ^mΨ_0(μd)| + |e^−(x,y,μ) − (2π)^{−m}μ^mΨ_0(μd)| ≤ Cμ^{m−1}  for μ ≥ 1, d = d(x,y) ≤ r_1/μ.

Setup:
- Cover M by finitely many coordinate patches ω_l in which Lebesgue measure equals dvol_g, with compact K_l ⊂ ω_l whose
  interiors cover M. Each K_l lies in a chart of the form of Lemma D.
- Fix ψ_l satisfying (5.1) on ω_l. It exists: [Hö68, §3, (3.5)″–(3.6)″] solve the eikonal Cauchy problem, and §5 uses
  it.
- Let ε_l be the closeness threshold of Theorem 5.1 on K_l, and δ_1 > 0 a Lebesgue number of {int K_l}.

For μ ≥ μ_1 and d(x,y) ≤ 2r_1/μ, x and y lie in one K_l with |x − y| < ε_l, the coordinates being bi-Lipschitz on K_l.
There, with G := (g_ij(y)) and det G = 1:
- By (5.1) and homogeneity, |ψ_l(x,y,ξ) − ⟨x − y, ξ⟩| ≤ C|x − y|²|ξ| ≤ C′/μ for g^{ij}(y)ξ_iξ_j < μ². So replacing ψ_l
  by ⟨x − y, ξ⟩ in (5.2) changes the main term by at most (2π)^{−m}·vol{ξ : g^{ij}(y)ξ_iξ_j < μ²}·C′/μ = O(μ^{m−1}).
- The substitution ξ = G^{1/2}ζ gives ∫_{g^{ij}(y)ξ_iξ_j<μ²} e^{i⟨x−y,ξ⟩}dξ = (det G)^{1/2}μ^mΨ_0(μ|G^{1/2}(x − y)|)
  = μ^mΨ_0(μ|x − y|_G).
- By Lemma D (applied with the roles of x and y exchanged; its proof does not use this lemma),
  |d(x,y) − |x − y|_G| ≤ C|x − y|² ≤ C″/μ², so μ^m|Ψ_0(μd) − Ψ_0(μ|x − y|_G)| ≤ ω_mC″μ^{m−1}.

With λ = μ² in (5.2), where C(1 + μ²)^{(m−1)/2} = O(μ^{m−1}), this gives the claim, for d ≤ 2r_1/μ, for whichever of e,
e^− is Hörmander's E_λ. The other kernel is a one-sided limit in μ′ → μ of the first. The main term is continuous in μ,
and d ≤ r_1/μ implies d ≤ 2r_1/μ′ for μ′ ∈ [μ/2, 2μ]. So the claim holds for both kernels. For 1 ≤ μ ≤ μ_1 both
sides are bounded, and enlarging C covers that range.
For s ≥ 1 put K_s := Σ_{λ_j≤s²}φ_j⊗φ_j = e(·,·,μ_s) and K_s^− := Σ_{λ_j<s²}φ_j⊗φ_j = e^−(·,·,μ_s), μ_s := (s² + C_V)^{1/2}.
Let cT ≤ s ≤ T, where c := 1/2 for windows, c := α for α ∈ (0,1), and only s = T is used for α = 0; let d ≤ r_0/T.
For T ≥ T(C_V), μ_s ≤ 2T, so d < r_1/μ_s with r_1 := 2r_0; and 0 ≤ μ_s − s ≤ C_V/(2s). Hence
  |μ_s^mΨ_0(μ_s d) − s^mΨ_0(sd)| ≤ |μ_s^m − s^m|ω_m + s^m ω_m(μ_s − s)d ≤ C s^{m−2} + C s^{m−1}·r_0/T = O(T^{m−2}),
so K_s and K_s^− both equal (2π)^{−m}s^mΨ_0(s d) + O(T^{m−1}), uniformly in s in that range.
(a) For α = 0, B_T = K_T. For α ∈ (0,1), B_T = K_T − K^−_{αT}, and T^mΨ_0(Td) − (αT)^mΨ_0(αTd) = ∫_{αT≤|ζ|≤T}e^{idζ_1}dζ
= T^mΨ_α(Td).
(b) B_T = K_T − K^−_{T−η}, with T − η ≥ T/2. The difference of the main terms is (2π)^{−m}∫_{T−η≤|ζ|≤T}e^{idζ_1}dζ
= (2π)^{−m}∫_{T−η}^T ρ^{m−1}J(ρd)dρ. For ρ ∈ [T − η, T], |J(ρd) − J(Td)| ≤ mω_m ηd ≤ mω_m ηr_0/T, and
∫_{T−η}^T ρ^{m−1}dρ = ηT^{m−1} + O(η²T^{m−2}). So the difference is (2π)^{−m}ηT^{m−1}J(Td) + O(η²T^{m−2}). ∎

**Corollary W′.** Let σ_T² := (2π)^{−m}|A_α|T^m (α < 1) or (2π)^{−m}mω_m ηT^{m−1} (windows). Then
sup_x|B_T(x,x) − σ_T²| = O(T^{m−1}) (bands), O(T^{m−1} + η²T^{m−2}) (windows), i.e. o(σ_T²) in both cases (for windows
(T^{m−1} + η²T^{m−2})/(ηT^{m−1}) = 1/η + η/T → 0). Integrating, D_T = σ_T²Vol(M)(1 + o(1)), hence s_T² = σ_T²(1 + o(1)),
and for every r_0:
  sup_{d(x,y)≤r_0/T} |B_T(x,y)/s_T² − κ_α(T d(x,y))| → 0  (bands: rate O(1/T); windows: O(1/η + η/T)).

This is the only input from the local Weyl law used below. In particular, **no derivative version** of [SW, (2.2)–(2.3)]
is used: derivative bounds come from elliptic regularity (§4), and convergence of derivatives in law from tightness
(Lemma CL).

### Lemma D (Riemannian distance in a chart)
Let κ: B(0,4r) → M be a chart (a diffeomorphism onto an open subset) and G(p) = (g_ij(p)) its metric matrix; write
|v|_{G(p)} := ⟨G(p)v,v⟩^{1/2}, and let 0 < λ_G ≤ Λ_G bound the eigenvalues of G on B̄(0,3r). There are C, r′ > 0 with
  |d(κ(p),κ(q)) − |p − q|_{G(p)}| ≤ C|p − q|²  for p, q ∈ B̄(0,2r), |p − q| ≤ r′.
Consequently, for R ≥ 1, uniformly in x_0 ∈ B̄(0,r) and |z|, |w| ≤ R, for T ≥ T(R):
  T·d(κ(x_0 + z/T), κ(x_0 + w/T)) = |z − w|_{G(x_0)} + O(R²/T),  and  d(κ(x_0 + z/T), κ(x_0 + w/T)) ≤ 2Λ_G^{1/2}R/T.

*Proof.* Upper bound: the coordinate segment from p to q has length ∫_0^1|q − p|_{G(p+t(q−p))}dt ≤ |q − p|_{G(p)} + C|q−p|²,
since ||v|_{G(x)} − |v|_{G(p)}| ≤ ‖G(x)^{1/2} − G(p)^{1/2}‖|v| ≤ C|x − p||v| on B̄(0,3r). Lower bound: let γ be a
piecewise C¹ curve from κ(p) to κ(q) of length ℓ ≤ 2Λ_G^{1/2}|p − q| (curves of nearly minimal length qualify, by the
upper bound). If γ leaves κ(B(0,3r)), then ℓ ≥ δ_0 := d(κ(B̄(0,2r)), M ∖ κ(B(0,3r))) > 0, impossible when
|p − q| ≤ r′ := δ_0/(4Λ_G^{1/2}). Otherwise its coordinate curve γ̃ stays within Euclidean distance λ_G^{−1/2}ℓ ≤ C|p − q|
of p, and ℓ = ∫|γ̃′|_{G(γ̃)} ≥ ∫|γ̃′|_{G(p)} − C|p − q|∫|γ̃′| ≥ |q − p|_{G(p)} − C′|p − q|², because |·|_{G(p)} is a norm.
For the consequence take p = x_0 + z/T, q = x_0 + w/T, and note ||z − w|_{G(p)} − |z − w|_{G(x_0)}| ≤ C(R/T)|z − w|. ∎

### Lemma L (rescaled covariances)
For a chart κ as in Lemma D, x_0 ∈ B̄(0,r), put u_{x_0,T}(z) := f_T(κ(x_0 + z/T))/s_T (|z| < 2rT). For every R ≥ 1,
  sup_{x_0∈B̄(0,r)} sup_{|z|,|w|≤R} |E u_{x_0,T}(z)u_{x_0,T}(w) − k_α(G(x_0)^{1/2}(z − w))| → 0  (T → ∞),
for bands and for windows.

*Proof.* By Lemma D the points are at distance ≤ r_0/T with r_0 = 2Λ_G^{1/2}R, so Corollary W′ applies; then
κ_α(T d) = κ_α(|z − w|_{G(x_0)}) + o(1) uniformly, by Lemma D and the uniform continuity of κ_α; and
κ_α(|z − w|_{G(x_0)}) = κ_α(|G(x_0)^{1/2}(z − w)|) = k_α(G(x_0)^{1/2}(z − w)). ∎

---
## 4. Elliptic estimates and the Plancherel–Pólya inequality

Throughout, K := ⌊m/4⌋ + 2, so that 2K > m/2 + 2; Q_1 := [0,1]^m ⊂ B̄(0,√m); B_* := B(0, 2√m).

### Lemma E (rescaled interior estimate)
Let κ: B(0,4r) → M be a chart. There are C_E, T_E, depending only on κ, g, V, such that for T ≥ T_E, x_0 ∈ B̄(0,2r)
and u ∈ C^∞(M), with u_j(z) := ((T^{−2}P)^j u)(κ(x_0 + z/T)) for z ∈ B_*, j = 0, …, K:
  max_{|β|≤2} sup_{z∈Q_1} |∂_z^β u_0(z)|² ≤ C_E Σ_{j=0}^{K} ∫_{B_*}|u_j(z)|² dz.

*Proof.* Take T_E ≥ 2√m/r, so that x_0 + B_*/T ⊂ B(0,3r). In the chart, P = −|g|^{−1/2}∂_i(|g|^{1/2}g^{ij}∂_j·) + V.
For v ∈ C^∞(M) and ṽ(z) := v(κ(x_0 + z/T)), the chain rule (∂_x = T∂_z) gives
  w_T(z)·((T^{−2}Pv)(κ(x_0 + z/T))) = L_T ṽ(z),  L_T := −∂_{z_i}(a_T^{ij}∂_{z_j}·) + c_T,
with w_T(z) = |g|^{1/2}(x_0 + z/T), a_T^{ij}(z) = (|g|^{1/2}g^{ij})(x_0 + z/T), c_T(z) = T^{−2}(|g|^{1/2}V)(x_0 + z/T).
For T ≥ 1 the C^{2K}(B̄_*) norms of a_T^{ij}, c_T, w_T are bounded by the C^{2K}(B̄(0,3r)) norms of |g|^{1/2}g^{ij},
|g|^{1/2}V, |g|^{1/2} (each z-derivative brings a factor T^{−1}), and L_T is uniformly elliptic with the constant
θ := min_{B̄(0,3r)} (least eigenvalue of |g|^{1/2}g^{ij}) > 0. With v = (T^{−2}P)^j u we have L_T u_j = w_T u_{j+1}.
Let ρ_k := √m(1 + k/K), k = 0, …, K. By §2.Ev (with W = B(0,ρ_j), U = B(0,ρ_{j+1}), k = 2(K−j−1)), uniformly in
T ≥ T_E and x_0,
  ‖u_j‖_{H^{2(K−j)}(B(0,ρ_j))} ≤ C(‖w_T u_{j+1}‖_{H^{2(K−j−1)}(B(0,ρ_{j+1}))} + ‖u_j‖_{L²(B_*)})
                                ≤ C′(‖u_{j+1}‖_{H^{2(K−j−1)}(B(0,ρ_{j+1}))} + ‖u_j‖_{L²(B_*)}),  j = 0, …, K − 1.
Chaining these K inequalities, ‖u_0‖_{H^{2K}(B(0,√m))} ≤ C″Σ_{j=0}^K ‖u_j‖_{L²(B_*)}. Conclude with §2.Sob on
B(0,√m) ⊃ Q_1 and Cauchy–Schwarz. ∎

### Lemma Mo (spectral bounds)
Let T² ≥ |λ_0|. (i) For h ∈ E_T and j ≥ 0, ‖(T^{−2}P)^j h‖_{L²(M)} ≤ ‖h‖_{L²(M)}. (ii) For y ∈ M and j ≥ 0,
E|((T^{−2}P)^j f_T)(y)|² ≤ B_T(y,y), and B_T(y,y) ≤ 2s_T² for T ≥ T_Mo (Corollary W′). The same holds for any
f = Σ_{i∈J}ξ_iφ_i with J ⊂ {i : λ_i ≤ T²}: E|((T^{−2}P)^j f)(y)|² ≤ Σ_{i∈J}φ_i(y)².

*Proof.* (T^{−2}P)^j Σ_i c_iφ_i = Σ_i (λ_i/T²)^j c_iφ_i and |λ_i|/T² ≤ 1 for λ_0 ≤ λ_i ≤ T². ∎

### Lemma PP (Plancherel–Pólya on E_T)
Let κ_i: B(0,4r_i) → M, i = 1, …, I, be charts. For T > 0 and R ∈ ℕ let 𝒬_i be any family of distinct closed cubes
Q = (R/T)(j + [0,1]^m), j ∈ ℤ^m, with Q ⊂ B̄(0,2r_i). There are C_PP and T_PP, depending only on the charts, g and V
(not on T, R or the families), such that for T ≥ T_PP and every h ∈ E_T,
  Σ_{i=1}^I Σ_{Q∈𝒬_i} sup_{κ_i(Q)} |h|² ≤ C_PP T^m ‖h‖²_{L²(M)}.

*Proof.* Fix i. Each Q ∈ 𝒬_i is the union of the R^m tiles p + T^{−1}Q_1 with p ∈ T^{−1}ℤ^m ∩ (R/T)(j + [0,1)^m), and
distinct cubes have distinct tiles. Hence Σ_{Q}sup_{κ_i(Q)}|h|² ≤ Σ_p sup_{κ_i(p+T^{−1}Q_1)}|h|² over a set of distinct
p ∈ T^{−1}ℤ^m ∩ B̄(0,2r_i). By Lemma E (x_0 = p, u = h) and the change of variables x = p + z/T,
  sup_{κ_i(p+T^{−1}Q_1)}|h|² ≤ C_E T^m Σ_{j=0}^K ∫_{B(p,2√m/T)} |((T^{−2}P)^j h)∘κ_i|² dx.
The balls B(p, 2√m/T), p ∈ T^{−1}ℤ^m, cover each point at most N_m := #{q ∈ ℤ^m : |q| < 3√m} times (a ball of radius
2√m centred anywhere lies in a ball of radius 2√m + √m/2 centred at a lattice point) and lie in
B(0,3r_i); there dx ≤ θ_i^{−1}·|g|^{1/2}dx = θ_i^{−1}dvol with θ_i := min_{B̄(0,3r_i)}|g|^{1/2} > 0. So the sum over p is
≤ C_E N_m θ_i^{−1} T^m Σ_{j≤K}‖(T^{−2}P)^j h‖²_{L²(M)} ≤ C_E N_m θ_i^{−1}(K+1) T^m ‖h‖² by Lemma Mo(i). Sum over i. ∎

*Remarks.* (1) C_PP does not depend on R: the tiles of all cells are globally separated, so enlarging the cells costs
nothing. This is what makes the number of bad cells O(t²T^m) below, for bands and windows alike.
(2) Inequalities of this type for spectral spaces of the Laplace–Beltrami operator (Plancherel–Pólya,
Marcinkiewicz–Zygmund, Carleson-measure and Nikolskii inequalities) are in the literature: Filbir–Mhaskar [FM10],
Ortega-Cerdà–Pridhnani [OCP13], Kerkyacharian–Petrushev [KP15], Pesenson, usually for V = 0 or under heat-kernel
hypotheses. They are not used here; I have not checked their exact statements, and the brief's request for exact
hypotheses of a localized-kernel version is answered by replacing it with Lemma PP, whose only inputs are §2.Ev and
§2.Sob.

---

## 5. Atlas and cells

Let θ ∈ (0, 1/2]. For each p ∈ M fix a chart κ_p: B(0,4r_p) → M with κ_p(0) = p and G_p(0) = I (normal coordinates, say),
with r_p so small that ‖G_p(z) − I‖ ≤ θ for |z| ≤ 3r_p (operator norm). By compactness choose p_1, …, p_I such that
U_i := κ_i(B(0,r_i)) cover M (κ_i := κ_{p_i}, r_i := r_{p_i}). Since θ ≤ 1/2, the eigenvalues of G_i lie in [1/2, 3/2] on
B̄(0,3r_i), and ‖G_i(z)^{1/2} − I‖ ≤ ‖G_i(z) − I‖ ≤ θ there (|√λ − 1| ≤ |λ − 1|).

Put M_1 := U_1, M_i := U_i ∖ ∪_{k<i}U_k (a Borel partition of M) and Z := ∪_k ∂U_k, a finite union of compact smooth
hypersurfaces κ_k(∂B(0,r_k)); so vol(Z) = 0 and vol{x : d(x,Z) ≤ τ} → 0 as τ ↓ 0.

For T > 0 and R ∈ ℕ, the **cells** of chart i are the sets κ_i(Q), where Q = (R/T)(j + [0,1]^m) (j ∈ ℤ^m) satisfies
Q ⊂ B̄(0,2r_i) and κ_i(Q) ⊂ M_i ∖ Z. Write 𝒞 = 𝒞(T,R) for the set of all cells (of all charts), c = (i,Q), x_c := (R/T)j
the lower corner of Q, and n_T := #𝒞.

(i) *The open cells κ_i(int Q) are pairwise disjoint.* Cells of different charts lie in disjoint sets M_i; distinct
cubes of one lattice have disjoint interiors and κ_i is injective.

(ii) *Coverage.* M_i ∖ Z = U_i ∖ (Z ∪ ∪_{k<i}Ū_k) is open (∂U_k ⊂ Z). Let x ∈ M with d(x,Z) > 2√mR/T, and T so large that
√mR/T < r_min := min_i r_i. Then x ∈ M_i for one i, x = κ_i(p) with p ∈ B(0,r_i), and a lattice cube Q ∋ p satisfies
Q ⊂ B̄(0,2r_i); κ_i(Q) is connected, contains x, and has diameter ≤ (3/2)^{1/2}√mR/T < d(x,Z) (lengths of coordinate
segments), so it misses Z. A connected set that meets an open set O and misses ∂O lies in O; apply this to O = U_i and
to O = M ∖ Ū_k (k < i), whose boundaries lie in Z: κ_i(Q) ⊂ M_i ∖ Z. So every such x lies in a cell, and
  Σ_{c∈𝒞} vol(c) ≥ Vol(M) − vol{d(·,Z) ≤ 2√mR/T} = Vol(M) − o(1)  (R fixed, T → ∞).
(iii) *Counting.* vol(κ_i(Q)) = ∫_Q (det G_i)^{1/2} ∈ [(1−θ)^{m/2}, (1+θ)^{m/2}](R/T)^m. Hence
  (1+θ)^{−m/2}(Vol(M) − o(1))(T/R)^m ≤ n_T ≤ (1−θ)^{−m/2}Vol(M)(T/R)^m.
(iv) Since κ_i(Q) ⊂ U_i and κ_i is injective, Q ⊂ B(0,r_i), so x_c ∈ B̄(0,r_i) for every cell.

---
## 6. Stable sublevel counts on cells

For an open cube Q ⊂ ℝ^m, g ∈ C¹(Q̄) and μ > 0, S^μ_Q(g) is the number of connected components U of {x ∈ Q : |g(x)| < μ}
with (a) Ū ⊂ Q, (b) U ∩ Z(g) ≠ ∅, (c) ∇g ≠ 0 on Ū (definition of §2.S). For g ∈ C¹(M) and a cell c = (i,Q) put
  S_c^μ(g) := S^μ_{int Q}(g∘κ_i) = S^μ_{(0,R)^m}(z ↦ g(κ_i(x_c + z/T))),
the second equality because (a)–(c) and the component structure are transported by the affine bijection
z ↦ x_c + z/T, which maps (0,R)^m onto int Q.

**Lemma 6.1 (persistence on M).** Let g ∈ C¹(M), h ∈ C(M), c = (i,Q) a cell, and sup_{κ_i(Q)}|h| < μ. Then
N(g + h; κ_i(int Q)) ≥ S_c^μ(g). The same holds with g replaced by g − ℓ for any constant ℓ.

*Proof.* For each U counted by S^μ_{int Q}(g∘κ_i), §2.S Lemma 2(i)–(ii) gives a zero z_U ∈ U of (g + h)∘κ_i with
(g + h)∘κ_i ≠ 0 on ∂U. Since κ_i is a homeomorphism of B(0,4r_i) onto an open set and Ū ⊂ int Q is compact, κ_i(U) is
open in M with boundary κ_i(∂U). The component C_U of Z(g + h) ⊂ M through κ_i(z_U) is connected, meets κ_i(U) and
misses κ_i(∂U), so C_U ⊂ κ_i(U) ⊂ κ_i(int Q). Distinct U are disjoint, so the C_U are distinct. ∎

**Lemma 6.2 (lower semicontinuity).** S^μ_Q: C¹(Q̄) → {0, 1, …, ∞} is lower semicontinuous; so is min(S^μ_Q, M_0).
(§2.S Lemma 3.)

**Lemma 6.3 (recovery).** If g ∈ C¹(ℝ^m), Q is a bounded open cube, ℓ ∈ ℝ, and ∇g ≠ 0 on {g = ℓ} ∩ Q̄, then
N(g − ℓ; Q) < ∞ and S^μ_Q(g − ℓ) = N(g − ℓ; Q) for all small μ > 0. (§2.S Lemma 4 applied to g − ℓ.)

**Lemma 6.4 (no critical points on a level).** For every compact K ⊂ ℝ^m, invertible matrix A and ℓ ∈ ℝ,
P{∃x ∈ K : F_α(Ax) = ℓ, ∇F_α(Ax) = 0} = 0.

*Proof.* As §2.S Lemma 5, with Y := (F_α − ℓ, ∇F_α) on the compact A(K). F_α is C² (indeed C^∞), and Y(x) is Gaussian with
mean (−ℓ, 0) and covariance diag(1, σ_α²I_m), σ_α² := ∫ξ_1²dρ̂_α(ξ) > 0 (isotropy: E F_α∂_iF_α = 0,
E ∂_iF_α∂_jF_α = −∂_i∂_jk_α(0) = σ_α²δ_ij); so the density of Y(x) is bounded by p_* = (2π)^{−(m+1)/2}σ_α^{−m}, uniformly
in x and ℓ. The covering argument of §2.S Lemma 5 (with any Hölder exponent in (m/(m+1), 1)) applies verbatim. ∎

---

## 7. Local limits and the mean of the stable counts

Fix α ∈ [0,1] (α = 1: windows) and ℓ ∈ ℝ (ℓ = 0 for (a), (a′)). Write g_T := f_T/s_T and, for a chart κ: B(0,4r) → M and
x_0 ∈ B̄(0,r), u_{x_0,T}(z) := g_T(κ(x_0 + z/T)) as in Lemma L.

### Lemma CL (uniform local convergence in law)
Let κ: B(0,4r) → M be a chart, R ∈ ℕ, T_k → ∞ and x_k ∈ B̄(0,r) with x_k → x_*. Then the laws of
u_k := u_{x_k,T_k}|_{[0,R]^m} on C¹([0,R]^m) converge weakly to the law of F_α∘G(x_*)^{1/2}|_{[0,R]^m}.

*Proof.* *Tightness.* Cover [0,R]^m by the tiles q + Q_1, q ∈ {0, …, R−1}^m. For T_k ≥ √mR/r, the points x_k + q/T_k lie
in B̄(0,2r), and Lemma E (applied to u = f_{T_k}, divided by s_{T_k}²) and Lemma Mo(ii) give
  E max_{|β|≤2} sup_{q+Q_1}|∂^β u_k|² ≤ C_E Σ_{j≤K} ∫_{B_*} E|((T_k^{−2}P)^j f_{T_k})(·)|²/s_{T_k}² dz ≤ 2C_E(K+1)|B_*|.
Summing over the R^m tiles, sup_k E‖u_k‖²_{C²([0,R]^m)} < ∞. By Arzelà–Ascoli the sets {‖v‖_{C²([0,R]^m)} ≤ a} are
relatively compact in C¹([0,R]^m), so Chebyshev's inequality gives tightness.
*Finite-dimensional distributions.* By Lemma L and the continuity of G and k_α,
E u_k(z)u_k(w) → k_α(G(x_*)^{1/2}(z − w)) for all z, w; centred Gaussian vectors with converging covariances converge in law.
*Identification.* Every subsequential limit is a law on C¹([0,R]^m) with the finite-dimensional distributions of
F_α∘G(x_*)^{1/2}; a law on the separable space C¹([0,R]^m) is determined by its finite-dimensional distributions (the
Borel σ-algebra is generated by point evaluations; §2.S, proof of Lemma 6). By Prokhorov's theorem the whole sequence
converges. ∎

### Lemma M1 (the limit field)
Let δ > 0. There are R ∈ ℕ, M_0 ∈ ℕ and μ ∈ (0,1], depending only on m, α, ℓ, δ, with
  E min(S^μ_{(0,R)^m}(F_α − ℓ), M_0) ≥ (ν_α(ℓ) − 3δ)R^m,
where ν_α(0) = ν_α, and for general ℓ, ν_α(ℓ) is the constant of Theorem 3(c) (§10; if ν_α(ℓ) = ∞ read ν_α(ℓ) − 3δ as any
prescribed number).

*Proof.* By Lemmas 6.3, 6.4 (A = I, K = closed cube), a.s. N(F_α − ℓ; Q) = lim_{k→∞} S^{1/k}_Q(F_α − ℓ) for every
cube Q, a limit of Borel functions of F_α|_{Q̄} (Lemma 6.2); so N(F_α − ℓ; Q) is a random variable whose law depends
only on the law of F_α|_{Q̄}. For ℓ = 0, by stationarity E N(F_α; (0,R)^m) = E N(F_α; (−R/2,R/2)^m), which is
(ν_α + o(1))R^m by §2.N1 with S = (−1/2,1/2)^m. For general ℓ use the definition of ν_α(ℓ) (§10). Choose R with
E N(F_α − ℓ; (0,R)^m) ≥ (ν_α(ℓ) − δ)R^m; then M_0 with E min(N, M_0) ≥ (ν_α(ℓ) − 2δ)R^m (monotone convergence); then μ
with E min(S^μ, M_0) ≥ (ν_α(ℓ) − 3δ)R^m (bounded convergence, as min(S^μ, M_0) → min(N, M_0) a.s. when μ ↓ 0). ∎

### Lemma M2 (robustness under near-identity linear maps)
With R, M_0, μ from Lemma M1 there is θ_1 ∈ (0, 1/2], depending only on m, α, ℓ, δ, such that
  E min(S^μ_{(0,R)^m}(F_α∘A − ℓ), M_0) ≥ (ν_α(ℓ) − 4δ)R^m  for every m×m matrix A with ‖A − I‖ ≤ θ_1.

*Proof.* φ := min(S^μ_{(0,R)^m}(·), M_0) is lower semicontinuous on C¹([0,R]^m) with values in [0,M_0] (Lemma 6.2).
If A_n → I then, for every sample, F_α∘A_n → F_α in C¹([0,R]^m) (F_α ∈ C², so F_α and ∇F_α are uniformly continuous on
compacts, and ∇(F_α∘A_n)(z) = A_n^T∇F_α(A_nz)). Hence liminf_n φ(F_α∘A_n − ℓ) ≥ φ(F_α − ℓ) pointwise and, by Fatou,
liminf_n E φ(F_α∘A_n − ℓ) ≥ E φ(F_α − ℓ) ≥ (ν_α(ℓ) − 3δ)R^m. If no θ_1 worked, some A_n → I would violate this. ∎

### Lemma M3 (uniform lower bound for the means on the cells)
Build the atlas of §5 with θ := θ_1 from Lemma M2. There is T_3 such that for T ≥ T_3 and every cell c ∈ 𝒞(T,R),
  E min(S_c^μ(g_T − ℓ), M_0) ≥ (ν_α(ℓ) − 5δ)R^m.

*Proof.* By §6, S_c^μ(g_T − ℓ) = S^μ_{(0,R)^m}(u_{x_c,T} − ℓ) with x_c ∈ B̄(0,r_i) (§5(iv)). It suffices to show, for each
chart i, liminf_{T→∞} inf_{x_0∈B̄(0,r_i)} E φ(u_{x_0,T} − ℓ) ≥ (ν_α(ℓ) − 4δ)R^m. If not, there are T_k → ∞ and
x_k ∈ B̄(0,r_i) with E φ(u_{x_k,T_k} − ℓ) ≤ (ν_α(ℓ) − 4δ)R^m − ε_1; pass to a subsequence with x_k → x_*. By Lemma CL,
u_{x_k,T_k} − ℓ → F_α∘G_i(x_*)^{1/2} − ℓ in law on C¹([0,R]^m). For a lower semicontinuous φ with values in [0,M_0],
convergence in law X_k → X gives liminf E φ(X_k) ≥ E φ(X) (write E φ = ∫_0^{M_0}P{φ > s}ds, apply the portmanteau
inequality to the open sets {φ > s}, and Fatou). So liminf_k E φ(u_{x_k,T_k} − ℓ) ≥ E φ(F_α∘G_i(x_*)^{1/2} − ℓ)
≥ (ν_α(ℓ) − 4δ)R^m by Lemma M2, since ‖G_i(x_*)^{1/2} − I‖ ≤ θ_1 (§5). Contradiction. ∎

---
## 8. Proof of Theorem 3(a) and (a′)

The two cases are proved together; "windows" means α = 1 with η(T) → ∞, η(T)/T → 0. Let ℓ = 0 and ν := ν_α. If
ε ≥ ν Vol(M) the event is empty. Let 0 < ε < νVol(M) and δ := ε/(9Vol(M)), so 9δ < ν.

*Choice of parameters (all independent of T, and independent of η for windows).*
- R, M_0, μ from Lemma M1 (for F_α, which for windows is F_1); θ_1 from Lemma M2, decreased if necessary so that
  (1 + θ_1)^{−m/2} ≥ 1 − δ/(ν + 1);
- the atlas κ_1, …, κ_I of §5 with θ = θ_1, the cells 𝒞(T,R), and C_PP, T_PP from Lemma PP for this atlas;
- p_0 := δ(1 − θ_1)^{m/2}R^m/M_0 and t := (δμ²/(M_0C_PP))^{1/2}.
Since M_0 ≥ E min(S^μ, M_0) ≥ (ν − 3δ)R^m > 6δR^m, we have p_0 < 1/6; put a_0 := −Φ_N^{−1}(p_0) > 0.
Let T_0 be so large that for T ≥ T_0: T ≥ max(T_3, T_PP, T_E, T_Mo) (Lemmas M3, PP, E, Mo), the coverage error of §5(ii)
satisfies Vol(M) − o(1) ≥ (1 − δ/(ν+1))Vol(M), and t²D_T ≥ 4a_0².

*Coordinates.* Index J_T as {1, …, D} (D = D_T) and write, for ζ ∈ ℝ^D, f[ζ] := Σ_k ζ_kφ_{j_k}, g[ζ] := f[ζ]/s_T. Then
f_T = f[ξ] with ξ ~ γ_D, and ‖f[ζ]‖_{L²(M)} = |ζ|.

*The functional.* Φ(ζ) := Σ_{c∈𝒞} min(S_c^μ(g[ζ]), M_0). For each c, ζ ↦ g[ζ]∘κ_i|_Q ∈ C¹(Q) is linear, so Φ is lower
semicontinuous (Lemma 6.2), integer-valued, and 0 ≤ Φ ≤ M_0 n_T.

*Its mean.* By Lemma M3 and §5(iii),
  E Φ(ξ) ≥ n_T(ν − 5δ)R^m ≥ (ν − 5δ)(1 + θ_1)^{−m/2}(1 − δ/(ν+1))Vol(M)T^m ≥ (ν − 7δ)Vol(M)T^m,
using (ν − 5δ)(1 − δ/(ν+1))² ≥ ν − 5δ − 2δ.

*The good set.* A := {ζ : Φ(ζ) ≥ (ν − 8δ)Vol(M)T^m}, open since Φ is integer-valued and lower semicontinuous. Reverse
Markov: E Φ ≤ (ν − 8δ)Vol(M)T^m + M_0 n_T γ_D(A), so with §5(iii),
  γ_D(A) ≥ δVol(M)T^m/(M_0 n_T) ≥ δ(1 − θ_1)^{m/2}R^m/M_0 = p_0.

*Deterministic step.* Let a ∈ A, ζ ∈ ℝ^D with |ζ − a| ≤ r := t√D_T, and h := g[ζ] − g[a] = f[ζ − a]/s_T ∈ E_T. By
Lemma PP, Σ_c sup_c|h|² ≤ C_PP T^m|ζ − a|²/s_T² ≤ C_PP t² Vol(M) T^m (as s_T² = D_T/Vol(M)), so the set of bad cells
𝒞_bad := {c : sup_c|h| ≥ μ} has #𝒞_bad ≤ C_PP t²Vol(M)T^m/μ² = δVol(M)T^m/M_0. For c ∉ 𝒞_bad, Lemma 6.1 gives
N(g[ζ]; open cell c) = N(g[a] + h; open cell c) ≥ S_c^μ(g[a]) ≥ min(S_c^μ(g[a]), M_0). The open cells are pairwise
disjoint (§5(i)), and Z(f[ζ]) = Z(g[ζ]), so
  N(f[ζ]) ≥ Σ_{c∉𝒞_bad} N(g[ζ]; open cell c) ≥ Φ(a) − M_0#𝒞_bad ≥ (ν − 9δ)Vol(M)T^m = (νVol(M) − ε)T^m.
Hence {ζ : N(f[ζ]) < (νVol(M) − ε)T^m} ⊂ ℝ^D ∖ (A + rB̄_2^D), a Borel (indeed closed) set.

*Isoperimetry.* By §2.I, γ_D(A + rB̄) ≥ Φ_N(r − a_0), and r ≥ 2a_0 for T ≥ T_0, so
  P{N(f_T) < (νVol(M) − ε)T^m} ≤ 1 − Φ_N(r − a_0) ≤ 1 − Φ_N(r/2) ≤ e^{−r²/8} = exp(−(t²/8)D_T).
So (a) and (a′) hold with **c := t²/8**, which depends only on ε, M, g, V, α (through δ, R, M_0, μ, θ_1, C_PP), and in
particular not on η for windows; η enters only through T_0 (via Lemma M3, i.e. Corollary W′, whose window error is
O(1/η + η/T)). ∎

*Remarks.* (1) No upper bound on N, no variance bound and no decay of k_α is used (k_α ∉ L¹ for every α, like the
trigonometric case; §2.S Remark (2)). (2) With h = 0 the proof gives E N(f_T) ≥ E Φ(ξ) ≥ (ν_α − 7δ)Vol(M)T^m, i.e.
liminf E N(f_T)/T^m ≥ ν_αVol(M) — the lower half of Proposition I, independently of NS16 Theorem 3. (3) The speed is
D_T because the coefficient space has dimension D_T while the bad-cell count is controlled through
‖h‖²_{L²} = |ζ − a|²; the window ensemble has the same number ≍ T^m of cells as the bands but only D_T ≍ ηT^{m−1}
Gaussian degrees of freedom, and this is reflected in the speed.

---

## 9. Proof of Theorem 3(b) (α = 0)

Here J_T = {j : λ_j ≤ T²} ∋ 0, and by §2.G we may take φ_0 > 0 on M (the law of f_T does not depend on the orthonormal
basis); let m_0 := min_M φ_0 > 0. Write f_T = ξ_0φ_0 + R_T with R_T := Σ_{j∈J_T∖{0}}ξ_jφ_j, independent of ξ_0.

*Tiles.* With the atlas of §5 (any θ ≤ 1/2), let 𝒯 be the set of tiles κ_i(p + T^{−1}Q_1), i ≤ I, p ∈ T^{−1}ℤ^m, with
(p + T^{−1}Q_1) ∩ B̄(0,r_i) ≠ ∅. They cover M (the U_i do), and #𝒯 ≤ C_𝒯T^m.

*Each tile.* By Lemma E (x_0 = p ∈ B̄(0,2r_i) for T large) and Lemma Mo(ii) applied to R_T (a sum over a subset of J_T):
E sup_{tile}|R_T|² ≤ C_E Σ_{j≤K}∫_{B_*}B_T(·,·)dz ≤ 2C_E(K+1)|B_*| s_T² =: a_1² s_T²/2. Chebyshev:
P{sup_tile|R_T| ≤ a_1s_T} ≥ 1/2.

*Correlation.* In the coordinates ζ′ = (ξ_j)_{j∈J_T∖{0}} ∈ ℝ^{D−1} (standard Gaussian), each event
{sup_tile|R_T| ≤ a_1s_T} is a closed convex set symmetric about 0. By §2.GCI,
  P{sup_M|R_T| ≤ a_1s_T} = P{∩_{tiles}{sup_tile|R_T| ≤ a_1s_T}} ≥ 2^{−#𝒯} ≥ exp(−C_𝒯T^m log 2).

*Shift along the ground state.* On {ξ_0 ≥ 2a_1s_T/m_0} ∩ {sup_M|R_T| ≤ a_1s_T}, f_T ≥ 2a_1s_T − a_1s_T > 0 on M, so
N(f_T) = 0. By independence and P{ξ_0 ≥ x} ≥ e^{−x²} for x ≥ 2,
  P{N(f_T) = 0} ≥ exp(−4a_1²s_T²/m_0²)·exp(−C_𝒯T^m log 2) ≥ exp(−C D_T),
since s_T² = D_T/Vol(M) and D_T ≥ c′T^m for α = 0 (§1.2). ∎

*Remarks.* (1) This is the Y3 mechanism of `targets/trig-lower-tail/blind_reconstruction_A.md` §5 (shift by the
constant mode plus the correlation inequality), with the constant replaced by the ground state and the Bernstein
inequality replaced by Lemma E. (2) It needs φ_0 in the band; for α ∈ (0,1) and for windows every band function is
orthogonal to φ_0 > 0, hence changes sign, and the matching lower bound for those ensembles is left open (C12).

---
## 10. Proof of Theorem 3(c) (levels)

*The constant.* Fix ℓ ∈ ℝ and put a(R) := E N(F_α − ℓ; (0,R)^m) ∈ [0,∞] (a random variable by the argument of Lemma M1).
For R′ ≥ R ≥ 1, (0,R′)^m contains ⌊R′/R⌋^m pairwise disjoint translates of (0,R)^m, components contained in disjoint
open sets are distinct, and F_α is stationary; so a(R′) ≥ ⌊R′/R⌋^m a(R). Letting R′ → ∞, liminf_{R′} a(R′)/R′^m ≥
a(R)/R^m for every R ≥ 1; hence lim_{R→∞} a(R)/R^m exists in [0,∞] and equals sup_{R≥1} a(R)/R^m =: ν_α(ℓ). For ℓ = 0 it
equals ν_α (§2.N1 with S a cube).
*Finiteness.* Let g ∈ C²(ℝ^m), Q an open cube, ∇g ≠ 0 on {g = ℓ} ∩ Q̄. Each component Γ of {g = ℓ} contained in Q is a
compact connected smooth hypersurface; it bounds a bounded domain int Γ (Jordan–Brouwer), and int Γ ⊂ Q because
ℝ^m ∖ Q is connected, unbounded and disjoint from Γ. The points of int Γ near Γ form a connected one-sided collar, which lies
in one component D_Γ of (int Γ) ∖ {g = ℓ}; g − ℓ has a constant sign on D_Γ and vanishes on ∂D_Γ, so |g − ℓ| has an interior
maximum in D_Γ: a critical point of g in Q. If D_Γ = D_Γ′ with Γ ≠ Γ′, then Γ′ ⊂ D̄_Γ ⊂ int Γ ∪ Γ and symmetrically,
so Γ′ ⊂ int Γ and Γ ⊂ int Γ′ ⊂ int Γ, which is absurd. Hence N(g − ℓ; Q) ≤ #{critical points of g in Q}. Applied to F_α
(Lemma 6.4 gives the hypothesis a.s.) and with the Kac–Rice upper bound for the zeros of the smooth field ∇F_α, whose
one-point law N(0, σ_α²I) is nondegenerate (the Rice formula of [AW09, Ch. 6]; only the inequality "≤" is needed, and it
also follows from the area formula and Fatou's lemma as in Lemma KR of `targets/trig-lower-tail/constructor_A.md`):
E#{crit of F_α in (0,R)^m} ≤ R^m·E[|det ∇²F_α(0)| | ∇F_α(0) = 0]·p_{∇F_α(0)}(0) < ∞ (stationarity). So ν_α(ℓ) < ∞.

*The tail bound.* Repeat §8 with g[ζ] replaced by g[ζ] − ℓ throughout: Φ_ℓ(ζ) := Σ_c min(S_c^μ(g[ζ] − ℓ), M_0); its mean
is bounded below by Lemma M3 (which was stated for general ℓ); Lemma 6.1 applies to g − ℓ; and
{f[ζ] = ℓs_T} = Z(g[ζ] − ℓ). Everything else is unchanged, so
  P{N_ℓ(f_T) < (ν_α(ℓ)Vol(M) − ε)T^m} ≤ exp(−c D_T),  T ≥ T_0(ε, ℓ, …). ∎

*Remark.* If one prefers the level set {f_T = ℓ B_T(x,x)^{1/2}} (the level of the normalized field f_T/√B_T(x,x)), the
same proof applies: the difference ℓ(B_T(x,x)^{1/2}/s_T − 1) is a deterministic function whose sup tends to 0
(Corollary W′), so it can be absorbed in the persistence margin (run the proof with μ/2 and T so large that this sup is
< μ/2).

---
## 11. Identification of the constant (Proposition I) and the normalization of [SW, (1.4)]

**Proposition I.** For α ∈ [0,1) and for windows (η → ∞, η = o(T)), E|N(f_T)/T^m − ν_αVol(M)| → 0.

*Proof.* Fix T_k → ∞ and put L := T_k, f̃_k := f_{T_k}/σ_k with σ_k(x) := B_{T_k}(x,x)^{1/2} (> 0 for large k by
Corollary W′). Z(f̃_k) = Z(f_{T_k}), and f̃_k is normalized. We check that (f̃_k) is tame in the sense of §2.N3.
Let π: U → M be any chart and Q ⊂ U compact. Cover Q by finitely many balls B(y_l, r_l) with B(y_l, 4r_l) ⊂ U; Lemmas
E, CL, L apply to the charts κ_l := π(y_l + ·) on B(0,4r_l). For x_0 ∈ Q write ũ(z) := f_T(π(x_0 + z/T))/s_T and
σ̃(z)² := E ũ(z)² = σ_T(π(x_0 + z/T))²/s_T², so that T^{−|β|}∂_x^β f̃(x_0) = ∂_z^β(ũ/σ̃)(0).

(i) *Uniform smoothness.* By Lemmas E and Mo, E sup_{z∈Q_1}|∂^βũ(z)|² ≤ C for |β| ≤ 2, uniformly in x_0 ∈ Q and large T.
By Cauchy–Schwarz, |∂^β(σ̃²)| ≤ C′ on Q_1 for |β| ≤ 2, and σ̃² ≥ 1/2 (Corollary W′); so σ̃^{−1} has bounded derivatives of
order ≤ 2 and E|∂^β(ũ/σ̃)(0)|² ≤ C″. Since ∂_x^β∂_y^βK̃(x,y)|_{y=x} = E|∂^βf̃(x)|², limsup_k ‖K̃_k‖_{T_k,Q,2} < ∞.
*Non-degeneracy.* C_{x_0,T} = Cov(∇_z(ũ/σ̃)(0)). If liminf_k inf_{x∈Q} det C_{x,T_k} = 0, pick x_k ∈ Q with
det C_{x_k,T_k} → 0 along a subsequence and x_k → x_* ∈ Q. By Lemma CL, ũ_k → F_α∘G(x_*)^{1/2} in law in C¹([0,1]^m),
so the centred Gaussian vectors (ũ_k(0), ∇ũ_k(0)) converge in law, hence their covariance matrices converge, to those of
(F_α(0), G(x_*)^{1/2}∇F_α(0)), i.e. to diag(1, σ_α²G(x_*)). Thus σ̃_k(0) → 1, ∇(σ̃_k²)(0) = 2E ũ_k(0)∇ũ_k(0) → 0, and
C_{x_k,T_k} → σ_α²G(x_*), whose determinant is positive — a contradiction.
(ii) *Translation-invariant limits at every point.* By Lemma L and σ̃ → 1 uniformly,
K̃_{x_0,T}(u,v) → k_α(G(x_0)^{1/2}(u − v)) for all u, v (all x_0 ∈ U, not only a.e.).
(iii) The spectral measure of k_α∘G(x_0)^{1/2} is a linear image of ρ_α, without atoms.
So §2.N3 applies. Take φ ≡ 1 ∈ C_0(M) and a component counting measure n_k (unit mass on each component), so that
∫φ dn_k = N(f_{T_k}). In a chart π the local limit at p is F_α∘G(p)^{1/2}, whose Nazarov–Sodin constant is
(det G(p))^{1/2}ν_α (§1.3), while dπ_*vol_Leb/dvol_g = (det G(p))^{−1/2}; so 𝔫 ≡ ν_α and n_∞(M) = ν_αVol(M). Hence
E^*|N(f_{T_k})/T_k^m − ν_αVol(M)| → 0, and the sequence was arbitrary. ∎

*Normalization of [SW, (1.4)].* [SW, (1.4)] states that |𝒞(f)| ~ β_{n,α}(ω_n/(2π)^n)Vol(M)T^n with probability → 1.
By Proposition I the in-probability limit of N(f_T)/T^m is ν_αVol(M); hence **β_{m,α}ω_m(2π)^{−m} = ν_α**, i.e. β_{m,α} is
the number of components per Weyl degree of freedom ((2π)^{−m}ω_mVol(M)T^m is the Weyl count of {t_j ≤ T}). Check at
m = 1 with the value quoted in [SW]: for the stationary process with spectral measure ρ̂_α on ℝ (uniform on
α ≤ |ξ| ≤ 1), Kac–Rice gives π^{−1}(∫ξ²dρ̂_α)^{1/2} = π^{−1}((1 + α + α²)/3)^{1/2} zeros per unit length, and
β_{1,α}ω_1/(2π) = 3^{−1/2}(1 + α + α²)^{1/2}·2/(2π) is the same number. So (1.4) is consistent with the e^{i⟨w,ξ⟩}
convention used here; the e(·), missing (2π)^{−n} issue in [SW, §2.1] (Remark (1) of §1.4) does not affect (1.4).

---

## 12. Consequences

### Lemma 12.1 (nodal domains versus components)
(a) There is T_* such that for T ≥ T_*, almost surely 0 is a regular value of f_T, and then
  N(f_T) + 1 − b_1(M; 𝔽_2) ≤ 𝒩(f_T) ≤ N(f_T) + 1,
where 𝒩(f) is the number of nodal domains (components of M ∖ Z(f)) and b_1(M;𝔽_2) = dim H_1(M;𝔽_2).
(b) For a.e. sample of F_α and every R > 0, #{nodal domains Ω of F_α with Ω̄ ⊂ B(R)} = N(F_α; B(R)). Consequently the
constant c_NS(ρ_α) of [BMW] (nodal domains per unit volume) equals ν_α.

*Proof.* (a) *Regular value.* By the argument of Proposition I(i), uniformly in x ∈ M the covariance of
(f_T(x), ∇f_T(x)) (in charts, rescaled) converges to diag(1, σ_α²G(x)); so for T ≥ T_* and every x the linear map
ζ ↦ (f[ζ](x), d_xf[ζ]) from ℝ^D onto ℝ × T_x^*M is surjective. Then Σ := {(x,ζ) : f[ζ](x) = 0, d_xf[ζ] = 0} is a smooth
submanifold of M × ℝ^D of dimension D − 1 (zero set of a submersion, in local trivializations), and its projection to
ℝ^D has Lebesgue measure 0. So for γ_D-a.e. ζ, f[ζ] has no critical zero; Z(f) is then a compact smooth hypersurface
with finitely many components c_1, …, c_N, each two-sided, with f of opposite signs on its two sides.
*Graph.* Let G be the graph whose vertices are the nodal domains and whose edges are the c_k, joining the two domains
adjacent to c_k (distinct, by the sign change). G is connected because M is (a path between two domains, transverse to Z,
gives an edge path), so 𝒩 = #vertices ≤ #edges + 1 = N + 1. For a cycle z ∈ Z_1(G;𝔽_2), realized as a closed edge path, let
γ_z be a loop in M crossing c_k transversally once per traversal of edge k and otherwise avoiding Z. The mod-2
intersection number with the closed hypersurface c_k is a linear functional ι_k on H_1(M;𝔽_2), and ι_k([γ_z]) = z_k. If
z^1, …, z^d is a basis of Z_1(G;𝔽_2), then ι = (ι_k)_k maps [γ_{z^i}] to z^i, so the classes [γ_{z^i}] are linearly
independent and d ≤ b_1(M;𝔽_2). As d = N − 𝒩 + 1, 𝒩 ≥ N + 1 − b_1.
(b) For a.e. F_α, Z(F_α) is a smooth hypersurface (Lemma 6.4, ℓ = 0). For a component Γ ⊂ B(R), let D_Γ be the domain
adjacent to Γ from inside (§10, *Finiteness*); D̄_Γ ⊂ int Γ ∪ Γ ⊂ B(R), and Γ ↦ D_Γ is injective (§10). Conversely, if
Ω̄ ⊂ B(R) then ∂Ω is a finite union of components of Z(F_α) in B(R); Ω lies inside at least one of them (else Ω would be
unbounded), and inside exactly one, o(Ω), adjacent to Ω (two such would each lie inside the other, as in §10); then
Ω = D_{o(Ω)}. So the counts agree. With either convention for "domains in B(R)" (Ω ⊂ B(R) or Ω̄ ⊂ B(R)) the BMW count
lies between N(F_α; B(R)) and N(F_α; B(R + 1)), and both, divided by vol B(R), tend to ν_α (§2.N1). ∎

### Corollary 12.2 (BMW nodal lower concentration; [BMW, Theorem 1.8])
Let V = 0 (the setting of [BMW, §2.1.3]; the statement holds verbatim for any V) and α ∈ [0,1), or windows with
η(T) → ∞, η = o(T). Let Φ_T := f_T/s_T. Then:
(1) [BMW, Definition 1.6] holds with K = k_α independent of x: by Corollary W′ and Lemma D in normal coordinates at x
(uniform over x ∈ M by compactness), sup_{|u|,|v|<R}|E Φ_T(exp_x(u/T))Φ_T(exp_x(v/T)) − k_α(u − v)| → 0 for every x.
(2) The spectral measure of k_α satisfies [BMW, (ρ1)–(ρ4)]: no atoms; all moments finite (compact support); not on a
hyperplane; c_NS(ρ_α) = ν_α > 0 (Lemma 12.1(b), §1.3).
(3) [BMW, Definition 1.7] (with 𝒩(Φ_L)) holds, at exponential speed: for every ε > 0, by Lemma 12.1(a) and Theorem 3(a),
(a′) with ε′ := εVol(M)/2 and T ≥ T_0,
  Pr(𝒩(Φ_T)/(T^mVol(M)) < ν_α − ε) ≤ Pr(N(f_T) < (ν_αVol(M) − εVol(M))T^m + b_1) ≤ exp(−c D_T) = o(T^{−m}),
since D_T ≥ c′T^{m−1}η → ∞ faster than log T.
(4) The law of large numbers (1.17) used in the proof of [BMW, Theorem 1.8] holds: by Proposition I and
|𝒩(f_T) − N(f_T)| ≤ max(1, b_1(M;𝔽_2)) a.s. (Lemma 12.1(a)), E|𝒩(Φ_T)/(T^mVol(M)) − ν_α| → 0.
Hence [BMW, Theorem 1.8] gives **T^mVol(M)/𝒩(Φ_T) → 1/c_NS(ρ_α) = 1/ν_α in mean**: the empirical mean volume of the nodal
domains converges in mean. This conclusion also follows directly from (3) and (4), without the proof in [BMW, §5]. Put
X_T := 𝒩(Φ_T)/(T^mVol(M)) and c := ν_α. Since 𝒩 ≥ 1, 1/X_T ≤ T^mVol(M). For 0 < ε < c/2,
  E|1/X_T − 1/c| ≤ (2/c²)E|X_T − c| + (T^mVol(M) + 1/c)·P{X_T < c − ε} → 0. By [BMW, (1.18)] (their Theorem 1.5 applied to F_α) and [BW18], this identifies the limit with
(1 − 𝒫)^{−1}∫_0^∞(1 − Ψ(t))dt, so the "escape of mass" question of [BMW] for these ensembles reduces to whether the
percolation probability 𝒫 of F_α vanishes (which we do not address). [BMW, (2.3)] allows windows with η = o(T) and
√T·η → ∞; those with η bounded, or η → 0, are not covered (C11).

### Corollary 12.3 (N092(i), window reading)
Let M = S² with any smooth metric g of area 4π, any V ∈ C^∞(S²), and windows {T − η ≤ t_j ≤ T} with η(T) → ∞, η = o(T);
λ := T² (Weyl's law reads #{λ_j ≤ λ} ~ λ, as in the sheet). Then D_T = 2ηT(1 + o(1)), N(f_T)/λ → 4πν_1 in mean
(Proposition I), and for every ε > 0, P{N(f_T) < (4πν_1 − ε)λ} ≤ exp(−cηT) for T ≥ T_0 (Theorem 3(a′)).
*Identification 4πν_1 = a* (the constant of NS09, "Theorem 5.7" on the N092 sheet). For random spherical harmonics f_n of
degree n on the round S², the normalized kernel is P_n(cos d(x,y)). Write P_n(cos(z/n)) = Q_n(z²) and J_0(z) = Q(z²)
with Q_n, Q entire (both sides are even entire functions of z). By Mehler–Heine [Sz75, Theorem 8.1.1], which holds
uniformly on compact subsets of ℂ, Q_n → Q uniformly on compacts, hence with all derivatives (Cauchy). Since
n²d(exp_x(u/n), exp_x(v/n))² → |u − v|² in C^∞ on compacts (d² is smooth near the diagonal), the rescaled kernels
Q_n(n²d²) → J_0(|u − v|) = k_1(u − v) in C^∞ on compacts, which gives (i)–(iii) of §2.N3 (non-degeneracy from the limit
σ_1²I). So NS16 Theorem 3 gives E|N(f_n)/n² − 4πν_1| → 0, while NS09 gives N(f_n)/n² → a in probability; hence
a = 4πν_1. The same identification is implicit in the sheet's remark that the constant is determined by the random
plane wave. Windows of bounded width η = O(1), which include the clusters of a perturbed round sphere, are not covered
(C11).
*What is already in print here.* The in-probability law N(f_T)/λ → 4πν_1 for these windows is [SW, (1.4)] (stated
there for η → ∞, η = o(T), on any (M, g)), resting on NS16 Theorem 3 and a local Weyl law with derivatives; Proposition I
gives it in mean with only the zeroth-order law. New here are the exponential lower tail and the explicit identification
of the constant with the constant a of NS09.

---

## 13. Literature (C13)

**Verdict: NEW AS FAR AS WE CAN TELL** for the manifold ensembles. We found no lower-concentration bound, exponential or
of the weaker form o(T^{−m}) of [BMW, Definition 1.7], for band-limited ensembles (α ∈ [0,1)) or window ensembles on a
closed manifold, except in the following cases: random spherical harmonics on the round S² [NS09]; arithmetic random
waves on the flat T² [Roz17] (and [Pri26] on balls); Kostlan's ensemble (N095 sheet, item (8)); and the trigonometric
ensembles on the flat torus T^m (N095 sheet, item (13)). The ball case of item (13) is Theorem 3(a) at α = 0 for the
flat torus ℝ^m/2πℤ^m, where the band {λ_j ≤ T²} is {k ∈ ℤ^m : |k| ≤ T}; item (13)'s optimality statement corresponds to
Theorem 3(b). The credit for the Euclidean form of the NS09 lower route is being checked separately. The claim here
concerns only the statements for the manifold ensembles. No new method is claimed (as for item (13), trig-lower-tail
AUDIT F1): the proof is the lower-deviation step of [NS09].

**Searches done (2026-12-21).**
1. arXiv API, abstract searches:
   - "band-limited" + nodal; "band limited" + nodal; "random band-limited"; band-limited + Gaussian + manifold;
     band-limited + sphere + nodal; Sarnak + Wigman + band;
   - "lower concentration"; "lower concentration" + nodal domains; "lower tail" + nodal; nodal + exponential concentration;
     nodal domains + exponential + concentration; nodal + concentration + band; nodal + concentration + manifold;
     nodal + Gaussian ensembles + concentration;
   - number of nodal domains + deviation; nodal components + large deviation; excursion sets + compact manifold +
     concentration; Kostlan + concentration + components;
   - random waves + nodal + concentration; random waves + manifold + nodal domains; monochromatic random waves + nodal;
     "Riemannian random waves"; local Weyl law + nodal; nodal + compact Riemannian + random; Nazarov + Sodin +
     concentration; Rivera + Gaussian free field.
2. OpenAlex: the titles of all 99 works citing [SW] and of the 28 works citing [BW18]. The record of [BMW] lists 2
   citing works; that listing and two keyword searches were refused (rate limit). One further keyword search
   ("band-limited random functions nodal", since 2022) found nothing relevant.
3. Read: [SW, §§1–2]; [BMW, §§1–2]; the introduction of [Pri26]; the concentration passages of Wigman's survey [Wig23];
   §1 of [McA26] (its summary of the known concentration bounds); the state-of-the-art review in arXiv:2607.09946
   (variance of the nodal volume of Riemannian random waves). Abstracts only: [MW26], [Gas20], [Gay22], [Riv16], [BMM24],
   arXiv:1910.10784 (direction distribution of nodal components of band-limited functions on surfaces), arXiv:2505.22350
   (chaos decomposition of nodal volumes) and arXiv:2610.37113 (central limit theorems for Fourier functionals of
   stationary fields).

**Findings.**
- [BMW, §2.1.3] (quoted in §2) state that nodal lower concentration is not known for the band-limited ensembles, and
  conjecture it. The N095 sheet already records this (novelty paragraph of item (13)).
- [McA26, §1] (Jan. 2026) lists the known concentration bounds for component counts:
  - [NS09] (sphere, exponential);
  - [Pri26] (eigenfunction ensembles on ℝ², S², T²);
  - [RV19] and [BMR20] (lower concentration on ℝ^d at polynomial rate under polynomial covariance decay, and at speed
    R^{dα/(d+α)} under decay O(e^{−c|x|^α})).
  Its own super-polynomial bounds are on ℝ^d, for covariances decaying faster than |x|^{−β} with β > d. None of these
  results concerns a non-eigenfunction ensemble on a compact manifold.
- [Pri26] proves exponential concentration on balls slightly larger than the wavelength, for the monochromatic waves on
  ℝ², the arithmetic waves on T² and the spherical harmonics on S²: eigenfunction ensembles only.
- [MW26] treats the giant component of supercritical excursion sets (existence, uniqueness, volume concentration) for
  Kostlan's ensemble, band-limited ensembles and spherical harmonics on S². It does not treat the component count.
- [Gas20] gives almost sure asymptotics of the nodal volume for Riemannian random waves, and arXiv:2607.09946 the variance
  of the nodal volume. Neither concerns the component count; the latter's review says that random waves on general
  manifolds are scarcely explored.
- [BW18] proves convergence in probability of the volume distribution of nodal domains, with no rate. [Gay22] computes
  expected counts at high levels. [BMM24] proves a central limit theorem on ℝ^d under integrable covariance decay.
- [Riv16] gives hole probabilities (positivity on a fixed open set) for the cut-off Gaussian free field on surfaces. This
  is a weighted ensemble, and the event is not a lower deviation of the count.
- Wigman's survey [Wig23] is about local quantities, mainly nodal volumes, and records concentration for the nodal length
  of spherical harmonics. It mentions the component count only for its semi-locality [NS09, NS16].

**Why the decay-based results do not apply.** The covariance of the limit field decays slowly:
k_α(w) = O(|w|^{−(m+1)/2}) for α < 1 (the Fourier transform of the indicator of a ball or annulus), and
k_1(w) = O(|w|^{−(m−1)/2}) (Bessel asymptotics). Neither is integrable on ℝ^m. So [RV19, BMR20, McA26] do not apply even
to F_α, and the fields f_T on M are not stationary. NS09's argument needs no decay, only Gaussian isoperimetry in the
coefficient space ℝ^{D_T}. This is why it transfers.

---

## 14. Numerical sanity check (C14)

`code_A/window_kernel_s2.py` (numpy/scipy, run with `nice -n 10` on one core, under 1 s; output
`code_A/window_kernel_s2.txt`, 2 KB) takes the round unit sphere (area 4π, V = 0, t_n = √(n(n+1)), multiplicity 2n + 1).
It compares the normalized window kernel Σ_{T−η ≤ t_n ≤ T}(2n+1)P_n(cos θ)/D_T with J_0(Tθ) = k_1 (Corollary W′, m = 2)
on 0 ≤ Tθ ≤ 10, for η = T^β. It also compares the band kernel at α = 1/2 with
κ_{1/2}(r) = 2(J_1(r)/r − α²J_1(αr)/(αr))/(1 − α²).

Maximal error over 0 ≤ Tθ ≤ 10:

| T | β = 0.3 | β = 0.5 | β = 0.7 | β = 0.9 |
|---|---|---|---|---|
| 200 | 0.029 | 0.082 | 0.225 | 0.386 |
| 800 | 0.010 | 0.041 | 0.156 | 0.377 |
| 3200 | 0.0040 | 0.021 | 0.104 | 0.355 |
| 12800 | 0.0016 | 0.010 | 0.069 | 0.327 |

- **Windows.** The error decreases in T for every β, including β ≥ 1/2, which is outside the range η = T^β, β < 1/2, of
  [SW, §2.1]. The decay is consistent with O(1/η + η/T): for β = 0.7 and 0.9 the error tracks η/T = T^{β−1}. D_T equals
  2ηT(1 − η/2T) up to O(T), as it must.
- **Band α = 1/2.** The kernel matches κ_{1/2} to within 3·10^{−5} at T = 200. At these T, D_T = 3T²/4 = (2π)^{−2}|A_{1/2}|·4πT²
  exactly.

This checks Lemma W and Corollary W′ on one manifold. It proves nothing, and says nothing about V ≠ 0 or general metrics.

---

## 15. Steps an auditor should attack hardest

1. **§2.H and Step 0 of Lemma W.** [Hö68] was read from a text extraction in which the display (5.2) is garbled (§2.H).
   - Check the quotation of Theorem 5.1 against a clean copy. Check its hypotheses for P + C_V: a formally positive
     elliptic differential operator; coordinates in which Lebesgue measure equals the density; ψ homogeneous and adapted
     as in (5.1).
   - Check the reduction in Step 0: the finite cover by volume-normalized patches, the substitution ξ = G^{1/2}ζ with
     det G = 1, Lemma D with the roles of x and y exchanged, and the one-sided limits between e and e^−.
   - V enters only through the remainder, never the main term (the principal symbol is g^{ij}ξ_iξ_j).
   - As a cross-check for V = 0: [CH15, (1.11)–(1.12)] and [CH18, (4)–(5)] state the same estimate in normal
     coordinates.
2. **Lemma E: uniformity.** Evans' interior constants must depend on the operator only through the ellipticity constant
   and the C^{k+1} norms of the coefficients, uniformly over the rescaled family (x_0, T). Check the indices of the K-step
   chain and the Sobolev threshold 2K > m/2 + 2.
3. **Lemma PP.** Check the overlap count N_m, that distinct cells have distinct tiles, and the measure comparison in charts.
   The independence of C_PP from R is what makes the bad-cell count δVol(M)T^m/M_0 (§8).
4. **Order of quantifiers in §8.** The order is δ → (R, M_0, μ) [Lemma M1] → θ_1 [Lemma M2] → atlas → C_PP, t, p_0 → T_0.
   The atlas depends on θ_1, but R, M_0 and μ do not depend on the atlas. C_PP depends on the atlas, not on R. For windows,
   none of R, M_0, μ, θ_1, C_PP, t depends on η.
5. **Lemma CL and Lemma M3.**
   - Tightness in C¹ from second-moment C² bounds.
   - Identification of the subsequential limits by finite-dimensional distributions on C¹([0,R]^m).
   - The contradiction argument for the uniform lower bound over x_0 ∈ B̄(0, r_i).
   - The portmanteau step for lower semicontinuous bounded functionals.
6. **§5, the cells.**
   - Disjointness across charts via the partition M_i.
   - Coverage of M up to the neighbourhood {d(·, Z) ≤ 2√mR/T}.
   - The volume bounds with θ_1.
7. **Lemma 6.1 on M.** Persistence of components under the chart map: a component of Z(g + h) ⊂ M through a point of
   κ_i(U) stays in κ_i(U).
8. **§9 (b).**
   - The GCI is applied in ℝ^{D−1} to the sets {sup_tile |R_T| ≤ a_1s_T}: closed, convex, symmetric.
   - Lemma E applied to R_T, which is a sub-sum of the band.
   - φ_0 > 0 lies in the band (for α = 0 the band includes the negative eigenvalues).
9. **§10 (c).**
   - Finiteness of ν_α(ℓ) via "components ≤ critical points" (the Jordan–Brouwer argument).
   - The Kac–Rice upper bound for the critical points of F_α.
10. **Proposition I (§11).**
    - The tameness definitions of [NS16]: normalization by B_T(x,x)^{1/2}, the C^{2,2} bound in every chart, and
      non-degeneracy uniformly on compacts.
    - The density computation 𝔫 ≡ ν_α.
    - That NS16 Theorem 3 indeed gives convergence in mean of the total count on a closed manifold (φ ≡ 1).
11. **Lemma 12.1.**
    - The regular-value argument (surjectivity of ζ ↦ (f[ζ](x), d_xf[ζ]) for all x once T ≥ T_*).
    - The bound 𝒩 ≥ N + 1 − b_1(M; 𝔽_2) through the cycle space of the adjacency graph and mod-2 intersection numbers.
12. **Corollary 12.2.**
    - The reading of the misprint in [BMW, Definition 1.7].
    - That [BMW, Definition 1.6] (convergence uniform on |u|, |v| < R for each x) follows from Corollary W′ in normal
      coordinates uniformly in x.
    - The direct three-line derivation of the conclusion of [BMW, Theorem 1.8].
13. **Corollary 12.3.**
    - Mehler–Heine with derivatives (via Q_n(z²)).
    - Tameness of the spherical harmonics.
    - The normalization λ = T² versus the sheet's λ = n(n+1) and N/n² → a.
    - The claim that [SW, (1.4)] already gives the in-probability law for windows.

---

## 16. Proposed sheet text

### For the N095 sheet, section "Our progress" (new item; number left as (N))

```latex
\item[(N)] \emph{Part (b): the lower tail for band-limited ensembles on closed manifolds.} Let $(M,g)$ be a closed
connected Riemannian manifold of dimension $m\ge2$, $V\in C^\infty(M)$, and $(\varphi_j)$ a real orthonormal eigenbasis of
$-\Delta_g+V$ with eigenvalues $\lambda_j$. For $0\le\alpha<1$ let $f_T=\sum\xi_j\varphi_j$, the sum over
$\alpha^2T^2\le\lambda_j\le T^2$ (over all $\lambda_j\le T^2$ if $\alpha=0$); for windows let the sum run over
$(T-\eta)^2\le\lambda_j\le T^2$, where $\eta=\eta(T)\to\infty$ and $\eta=o(T)$, and put $\alpha:=1$. The $\xi_j$ are
i.i.d.\ $N(0,1)$ and $D_T$ is the number of terms, so $D_T\asymp T^m$ for $\alpha<1$ and $D_T\asymp\eta T^{m-1}$ for
windows. Let $\nu_\alpha$ be the Nazarov--Sodin constant (components per unit volume) of the stationary field on $\R^m$
with covariance $\int e^{i\langle x,\xi\rangle}d\hat\rho_\alpha(\xi)$, where $\hat\rho_\alpha$ is the normalized
Lebesgue measure on $\{\alpha\le|\xi|\le1\}$ (the normalized surface measure on $\{|\xi|=1\}$ if $\alpha=1$). Then
$\E|N(f_T)/T^m-\nu_\alpha\operatorname{Vol}(M)|\to0$, and for every $\varepsilon>0$ there are $c>0$ (for windows
independent of $\eta$) and $T_0$ with
\[
\P\{N(f_T)<(\nu_\alpha\operatorname{Vol}(M)-\varepsilon)T^m\}\le e^{-cD_T}\qquad(T\ge T_0).
\]
The same holds for the components of $\{f_T=\ell(D_T/\operatorname{Vol}(M))^{1/2}\}$, $\ell\in\R$, with the level-$\ell$
constant of the limit field. For $\alpha=0$ the speed is optimal: $\P\{N(f_T)=0\}\ge e^{-CD_T}$. For $V=0$ these
ensembles therefore have the nodal lower concentration property of \cite[Definition~1.7]{BMW19}, and
$T^m\operatorname{Vol}(M)/\mathcal N(f_T)\to1/\nu_\alpha$ in mean, where $\mathcal N$ is the number of nodal domains
\cite[Theorem~1.8]{BMW19}. The constant in \cite[(1.4)]{SW19} is $\beta_{m,\alpha}=(2\pi)^m\nu_\alpha/\omega_m$.
```

Novelty paragraph (to go with those of the other items):

```latex
(N) is new as far as we can tell. \cite[\S2.1.3]{BMW19} state that even the much weaker nodal lower concentration
property is not known for the band-limited ensembles, and conjecture it. No lower-tail bound at any speed was found for
band-limited or window ensembles on a closed manifold, apart from the round sphere's eigenspaces \cite{NS09}, the flat
torus \cite{Roz,Pri26} and items (8) and (13). The decay-based results on $\R^m$ \cite{RV19,BMR20,McA26} do not apply:
the covariance of the limit field decays only like $|x|^{-(m+1)/2}$ (like $|x|^{-(m-1)/2}$ for windows). No new method
is claimed: the proof is the lower-deviation step of \cite{NS09}, as in (13). The inputs on the manifold are:
\begin{itemize}
\item H\"ormander's pointwise Weyl law with remainder $O(T^{m-1})$ \cite[Theorem~5.1]{Hor68}, used only at order zero;
\item a Plancherel--P\'olya inequality for the spectral spaces of $-\Delta_g+V$, proved by interior elliptic estimates at
scale $1/T$;
\item local convergence in law, with tightness from the same estimates.
\end{itemize}
So no derivative version of the local Weyl law is needed, and every window width $\eta\to\infty$, $\eta=o(T)$, is
allowed. The optimality for $\alpha=0$ uses the positive ground state and the Gaussian correlation inequality
\cite{Roy14,LM17}, as in (13).
```

Additions to "Still open":

```latex
for band-limited ensembles on closed manifolds: the upper tail, the optimality of the speed $D_T$ in (N) for
$0<\alpha<1$ and for windows, and windows of bounded width $\eta=O(1)$ (single clusters), where even a local limit needs
hypotheses on the geodesic flow \cite{CH15};
```

The proof-disclosure line required by `targets/ROLES.md` is already on the sheet and stays as it is.
Audit record: "item (N): \texttt{targets/bandlimited-lower-tail/AUDIT.md}". New bibliography entries:
- `Hor68`: L. Hörmander, *The spectral function of an elliptic operator*, Acta Math. 121 (1968), 193–218.
- `SW19`: P. Sarnak, I. Wigman, *Topologies of nodal sets of random band limited functions*, Comm. Pure Appl. Math. 72
  (2019); arXiv:1510.08500.
- `CH15`: Y. Canzani, B. Hanin, *Scaling limit for the kernel of the spectral projector and remainder estimates in the
  pointwise Weyl law*, Anal. PDE 8 (2015), no. 7, 1707–1731; arXiv:1411.0658.

The N095 sheet cites Rozenshein as `Roz`; use that key.

### For the N092 sheet, section "Our progress" (one sentence)

```latex
Reading (i) holds, with a one-sided exponential bound, for windows wider than single clusters: for every smooth metric
$g$ on $\mathbb S^2$ of area $4\pi$ and every $V\in C^\infty(\mathbb S^2)$, if $f=\sum\xi_j\varphi_j$ over
$(\sqrt\lambda-\eta)^2\le\lambda_j\le\lambda$ with $\eta\to\infty$, $\eta=o(\sqrt\lambda)$, then $N(f)/\lambda\to a$ in
mean and $\P\{N(f)<(a-\varepsilon)\lambda\}\le e^{-c\eta\sqrt\lambda}$, with $a$ the constant of Theorem~5.7 (N095,
item (N)); the convergence in probability was already implicit in \cite[(1.4)]{SW19}, and windows of bounded width
(single clusters) and the upper tail remain open.
```
(Add `SW19`, as above, to the N092 bibliography. The identification of the limit with the constant a of Theorem 5.7 is
Corollary 12.3 here.)

---

## 17. References

- [AW09] J.-M. Azaïs, M. Wschebor, *Level Sets and Extrema of Random Processes and Fields*, 2009.
- [BMM24] D. Beliaev, M. McAuley, S. Muirhead, *A central limit theorem for the number of excursion set components of
  Gaussian fields*, Ann. Probab. 52 (2024); arXiv:2205.09085.
- [BMR20] D. Beliaev, S. Muirhead, A. Rivera, *A covariance formula for topological events of smooth Gaussian fields*,
  Ann. Probab. 48 (2020); arXiv:1811.08169.
- [BMW] D. Beliaev, S. Muirhead, I. Wigman, *Mean conservation of nodal volume and connectivity measures for Gaussian
  ensembles*, Adv. Math. (2020), 107521; arXiv:1901.09000.
- [BW18] D. Beliaev, I. Wigman, *Volume distribution of nodal domains of random band-limited functions*, Probab. Theory
  Related Fields (2018); arXiv:1606.05766.
- [Bo75] C. Borell, *The Brunn–Minkowski inequality in Gauss space*, Invent. Math. 30 (1975), 207–216.
- [CH15] Y. Canzani, B. Hanin, *Scaling limit for the kernel of the spectral projector and remainder estimates in the
  pointwise Weyl law*, Anal. PDE 8 (2015), no. 7, 1707–1731; arXiv:1411.0658.
- [CH18] Y. Canzani, B. Hanin, *C^∞ scaling asymptotics for the spectral projector of the Laplacian*, J. Geom. Anal. 28
  (2018).
- [Ev10] L. C. Evans, *Partial Differential Equations*, 2nd ed., Amer. Math. Soc., 2010.
- [FM10] F. Filbir, H. N. Mhaskar, *A quadrature formula for diffusion polynomials corresponding to a generalized heat
  kernel*, J. Fourier Anal. Appl. 16 (2010).
- [Gas20] L. Gass, *Almost sure asymptotics for Riemannian random waves*, arXiv:2005.06389.
- [Gay22] D. Gayet, *Asymptotic topology of excursion and nodal sets of Gaussian random fields*, J. Reine Angew. Math.
  (2022); arXiv:2104.05276.
- [GT] D. Gilbarg, N. S. Trudinger, *Elliptic Partial Differential Equations of Second Order*, 2nd ed., 2001 reprint.
- [Hö68] L. Hörmander, *The spectral function of an elliptic operator*, Acta Math. 121 (1968), 193–218.
- [KP15] G. Kerkyacharian, P. Petrushev, *Heat kernel based decomposition of spaces of distributions in the framework of
  Dirichlet spaces*, Trans. Amer. Math. Soc. 367 (2015).
- [LM17] R. Latała, D. Matlak, *Royen's proof of the Gaussian correlation inequality*, in: Geometric Aspects of
  Functional Analysis, Lecture Notes in Math. 2169, 2017, 265–275; arXiv:1512.08776.
- [McA26] M. McAuley, *Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association*,
  arXiv:2601.04002.
- [MW26] S. Muirhead, I. Wigman, *The giant component of excursion sets of spherical Gaussian ensembles: existence,
  uniqueness, and volume concentration*, Probab. Theory Related Fields 194 (2026); arXiv:2406.09659.
- [NS09] F. Nazarov, M. Sodin, *On the number of nodal domains of random spherical harmonics*, Amer. J. Math. 131
  (2009), 1337–1357.
- [NS16] F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of
  zero sets of Gaussian random functions*, J. Math. Phys. Anal. Geom. 12 (2016), no. 3, 205–278; arXiv:1507.02017.
- [OCP13] J. Ortega-Cerdà, B. Pridhnani, *Carleson measures and Logvinenko–Sereda sets on compact manifolds*, Forum
  Math. 25 (2013).
- [Pri26] M. E. Lakshmi Priya, *Concentration for the nodal component count of Gaussian Laplace eigenfunctions*, Ann.
  Inst. Henri Poincaré Probab. Stat. (2026); arXiv:2012.10302.
- [Riv16] A. Rivera, *Hole probability for nodal sets of the cut-off Gaussian free field*, arXiv:1602.08324.
- [Ro14] T. Royen, *A simple proof of the Gaussian correlation conjecture extended to some multivariate gamma
  distributions*, Far East J. Theor. Stat. 48 (2014), 139–145; arXiv:1408.1028.
- [Roz17] Y. Rozenshein, *The number of nodal components of arithmetic random waves*, arXiv:1604.00638.
- [RV19] A. Rivera, H. Vanneuville, *Quasi-independence for nodal lines*, Ann. Inst. Henri Poincaré Probab. Stat. 55
  (2019); arXiv:1711.05009.
- [Se67] R. T. Seeley, *Complex powers of an elliptic operator*, Proc. Sympos. Pure Math. 10 (1967), 288–307.
- [Sod12] M. Sodin, *Lectures on random nodal portraits*, lecture notes (2012), in: Probability and Statistical Physics
  in St. Petersburg, Proc. Sympos. Pure Math. 91, Amer. Math. Soc., 2016.
- [ST74] V. N. Sudakov, B. S. Tsirelson, *Extremal properties of half-spaces for spherically invariant measures*, Zap.
  Nauchn. Sem. LOMI 41 (1974), 14–24.
- [SW] P. Sarnak, I. Wigman, *Topologies of nodal sets of random band limited functions*, Comm. Pure Appl. Math. 72
  (2019); arXiv:1510.08500.
- [Sz75] G. Szegő, *Orthogonal Polynomials*, 4th ed., Amer. Math. Soc. Colloq. Publ. 23, 1975.
- [Wig23] I. Wigman, *On the nodal structures of random fields: a decade of results*, J. Appl. Comput. Topol. (2023).

Repository inputs (read-only): `targets/trig-lower-tail/` (constructor_A.md, blind_reconstruction_A.md, AUDIT.md),
`targets/TENTH_PASS_CANDIDATES.md` §3, the N095 and N092 sheets. Third-party sources were kept in /tmp.

---

**Complete version: 2026-12-21 08:48 PST.** Status: PROVED.
