Curated by Paata Ivanisvili

# Blind reconstruction A — target `potential-clusters` (N092(i), N095(b)), claims P1–P7

**Level: 1** (statements only; brief `targets/potential-clusters/blind_statements_A.md`; no level-2 lemma statements were
requested or used). Started 2026-12-21 08:59 PT.

## Verdicts

| Claim | Verdict | Main route (section) |
|---|---|---|
| P1 clusters | **VALID** | min-max: \|μ_j − λ_j\| ≤ ‖V‖_∞ (§1) |
| P2 local limit | **VALID** | Riesz projections, ‖Q − P‖ ≤ v_∞/(n − v_∞); C^r bound on H_n^V minus its degree-n part (expansion in spherical harmonics); kernel comparison O(n^{a+b}) against n^{1+a+b}; Mehler–Heine in C^r (§2) |
| P3 law of large numbers | **VALID** | tameness of the normalized ensemble in every C² chart, then NS16 Theorem 3; a = 4πν_RPW via NS09 (§3) |
| P4 exponential lower tail | **VALID** | truncated stable counts on a tiling by geodesic squares of side T/n; mean from the local limit; local L²→sup lemma; reverse Markov; Gaussian isoperimetry in ℝ^{2n+1} (§4) |
| P5 nodal domains | **VALID** | Sard (parametric transversality) and Alexander duality: #domains = N + 1 (§5) |
| P6 degree windows | **VALID** | proof of P4 with dimension D_{n,w}; the kernel is a convex combination of Mehler–Heine kernels (§6) |
| P7 novelty | **VALID as far as searched, with a caveat** | nothing found for V ≢ 0, nor P4 for non-round metrics; but P3 for non-round Zoll metrics follows directly from Canzani–Galkowski–Keeler (JST 2025) plus NS16 Theorem 3 (§7) |
| Upper tail (optional) | not claimed, not proved | NS09 Claims 2.3 (length) and 2.4 (Faber–Krahn) are eigenfunction facts that fail on H_n^V; a reduction via the coupling and the missing step are stated (§8) |

Nothing found contradicts any claim P1–P7. Numerics (§9) agree with P1, P2 and P3.

## Reading record
Repository files opened: `targets/ROLES.md`; the brief `targets/potential-clusters/blind_statements_A.md`;
`problems/N092-nodal-components-of-high-energy-eigenfunctions-o/problem.tex`;
`problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex`; `targets/trig-lower-tail/blind_reconstruction_A.md`
(allowed verified material; the lemmas imported from it are listed in §4.0). Directory listings only: `targets/trig-lower-tail/`,
`targets/kostlan-lower-tail/` (file names). **Not opened:** any other file of `targets/potential-clusters/` (I created only
`code_blind_A/` and this file), any forbidden folder or file, any git history. Hence no comparison with the constructor's
written proof was made (level 1); my routes are listed in the verdict table.
Literature (copies in `/tmp/blindA_pc/`, none in the repository): see §7.

---

## 0. Setting and notation

S² ⊂ ℝ³ is the round unit sphere, dA its area measure (area 4π), ‖·‖ the norm of L²(S², dA), ∇^r the r-th covariant
derivative and |·| the norm of tensors. V ∈ C^∞(S²) is real, v_∞ = ‖V‖_∞, P_V = −Δ + V (self-adjoint on H²(S²), bounded
below, compact resolvent).

- λ̄ = λ̄_n = n(n+1), D = D_n = 2n + 1, σ_n² = D/(4π).
- H_k = spherical harmonics of degree k (dim 2k+1), P_k the orthogonal projector onto H_k, **P := P_n**. The reproducing
  kernel of H_k is Z_k(x,y) = ((2k+1)/4π)·P_k(x·y) (addition theorem), P_k the Legendre polynomial.
- **Q** := the orthogonal projector onto H_n^V, (ψ_j)_{j=1}^{D} an orthonormal eigenbasis of H_n^V (D = 2n+1 by P1),
  Π^V(x,y) = Σ_j ψ_j(x)ψ_j(y) = E f_n^V(x)f_n^V(y), and Π^0 = Z_n. K^V(x,y) = Π^V(x,y)/√(Π^V(x,x)Π^V(y,y)) is the
  normalized kernel.
- For x ∈ S² and an orthonormal frame e = (e_1,e_2) of T_xS², E_{x,e}(u) = exp_x(u_1e_1 + u_2e_2) =
  x cos|u| + (u_1e_1 + u_2e_2) sin|u|/|u| (normal coordinates). For g ∈ SO(3), E_{gx,ge} = g∘E_{x,e}.
- Sobolev scale: for integers s ≥ 0, ‖w‖_{H^{2s}} := ‖(1−Δ)^s w‖ = (Σ_k (1+k(k+1))^{2s}‖P_kw‖²)^{1/2}.

**Standard facts used** (compact manifold without boundary, smooth coefficients; e.g. M. Taylor, *PDE I*, Ch. 4–5):
(S1) for r ≤ 2s, ‖∇^r w‖ ≤ B_{r,s}‖w‖_{H^{2s}} (the H^{2s}-norm defined by (1−Δ)^s is equivalent to Σ_{r≤2s}‖∇^r w‖);
(S2) ‖Vw‖_{H^{2s}} ≤ C_{s,V}‖w‖_{H^{2s}} (Leibniz rule in the equivalent norm);
(S3) (charts) for every r there is A'_r with |∂^α_u (f∘E_{x,e})(u)| ≤ A'_r Σ_{a≤|α|}|∇^a f|(E_{x,e}(u)) for |u| ≤ 1,
|α| ≤ r, all f ∈ C^∞(S²) and all (x,e) — for one (x,e) this is the chain rule in a smooth chart on a compact set, and the
constant is the same for all (x,e) because E_{gx,ge} = g∘E_{x,e} and covariant derivatives commute with isometries. The
same holds for functions of (x,y) ∈ S² × S² in the product charts.

**Fact Y (spherical harmonics).** For Y ∈ H_k, r ≥ 0 and x ∈ S²: |∇^rY(x)| ≤ A_r (k+1)^r √((2k+1)/4π) ‖Y‖; more
precisely, for an orthonormal basis (Y_m) of H_k, s_{r,k}(x) := Σ_m |∇^rY_m(x)|² ≤ A_r²(k+1)^{2r}(2k+1)/(4π).
*Proof.* s_{r,k}(x) does not depend on the basis, and H_k is invariant under the isometries g ∈ SO(3), so s_{r,k}(gx) =
s_{r,k}(x): it is constant, = (4π)^{−1}Σ_m‖∇^rY_m‖² ≤ (4π)^{−1}(2k+1)B_{r,r}²(1+k(k+1))^r by (S1) (with s = r). For
Y = Σ_m c_mY_m, Cauchy–Schwarz in each tensor component gives |∇^rY(x)|² ≤ |c|² s_{r,k}(x). ∎

**Tensor Cauchy–Schwarz (TCS).** For vectors u_1,…,u_d in a Euclidean space E, w_1,…,w_d in E′ and a real d×d matrix b,
|Σ_{m,m′} b_{mm′} u_m ⊗ w_{m′}| ≤ ‖b‖_op (Σ|u_m|²)^{1/2}(Σ|w_m|²)^{1/2}. (The tensor is U b Wᵀ with U e_m = u_m,
W e_m = w_m; ‖UbWᵀ‖_HS ≤ ‖U‖_HS‖b‖_op‖W‖_HS.)

---

## 1. P1 (clusters) — **VALID**

**Theorem P1.** Let n > v_∞. Then I_n = [λ̄ − n, λ̄ + n] contains exactly 2n + 1 eigenvalues of P_V (with multiplicity),
and each of them lies in [λ̄ − v_∞, λ̄ + v_∞].

*Proof.* Let λ_1 ≤ λ_2 ≤ … and μ_1 ≤ μ_2 ≤ … be the eigenvalues of −Δ and of P_V with multiplicity. *Imported:* the
Courant–Fischer min-max principle (Reed–Simon IV, Thm XIII.1/XIII.2; hypotheses: a self-adjoint operator bounded below
with compact resolvent — true for −Δ and for P_V = −Δ + V, V bounded, on the closed manifold S²): with the common form
domain H¹(S²),
  μ_j = min_{W⊂H¹, dim W = j} max_{w∈W∖0} (‖∇w‖² + ⟨Vw,w⟩)/‖w‖²,
and the same without V for λ_j. Since |⟨Vw,w⟩| ≤ v_∞‖w‖², |μ_j − λ_j| ≤ v_∞ for all j. The eigenvalue k(k+1) of −Δ has
multiplicity 2k+1, so λ_j = k(k+1) for k² < j ≤ (k+1)². Hence:
- n² < j ≤ (n+1)²: μ_j ∈ [λ̄ − v_∞, λ̄ + v_∞] ⊂ I_n (as v_∞ < n); there are 2n + 1 such j;
- j ≤ n²: μ_j ≤ λ_j + v_∞ ≤ (n−1)n + v_∞ = λ̄ − 2n + v_∞ < λ̄ − n;
- j > (n+1)²: μ_j ≥ (n+1)(n+2) − v_∞ = λ̄ + 2n + 2 − v_∞ > λ̄ + n. ∎

By elliptic regularity every eigenfunction is C^∞, so H_n^V ⊂ C^∞(S²), dim H_n^V = 2n + 1. Below, "for n ≥ n_0" always
includes n ≥ 2v_∞ + 2.

---

## 2. P2 (local limit) — **VALID**

### Lemma 2.1 (Riesz projections; the cluster projector in operator norm)
For n > v_∞, with Γ the circle |z − λ̄| = n (counterclockwise),
  Q = (2πi)^{−1}∮_Γ (z − P_V)^{−1}dz,  P = (2πi)^{−1}∮_Γ (z + Δ)^{−1}dz,  and  ‖Q − P‖_{L²→L²} ≤ δ_n := v_∞/(n − v_∞).

*Proof.* By P1 (and its proof), spec P_V ⊂ ∪_k [k(k+1) − v_∞, k(k+1) + v_∞], and the only part of it inside Γ is the
cluster of P1; for −Δ it is {λ̄}. So both integrals are the spectral projectors onto the eigenvalues inside Γ (Riesz),
i.e. Q and P. On Γ: dist(z, spec(−Δ)) ≥ n (the neighbours λ̄ − 2n and λ̄ + 2n + 2 are at distance ≥ n from Γ) and
dist(z, spec P_V) ≥ n − v_∞. By the resolvent identity (z − P_V)^{−1} − (z + Δ)^{−1} = (z − P_V)^{−1}V(z + Δ)^{−1},
  ‖Q − P‖ ≤ (2π)^{−1}·2πn·(n − v_∞)^{−1}·v_∞·n^{−1} = δ_n. ∎

### Lemma 2.2 (functions in H_n^V are C^r-close to their degree-n part)
There are n_0(V) and constants C_s, C′_r depending only on V, s, r such that for n ≥ n_0 and every h ∈ H_n^V:
(a) ‖h‖_{H^{2s}} ≤ C_s n^{2s}‖h‖ (s ≥ 0);
(b) ‖h − Ph‖ ≤ δ_n‖h‖;
(c) sup_{S²}|∇^r(h − Ph)| ≤ C′_r n^{r−1/2}‖h‖ (r ≥ 0).

*Proof.* (a) H_n^V is invariant under P_V, and P_V ≤ λ̄ + n on it, so ‖(1 + P_V)w‖ ≤ (λ̄ + n + 1)‖w‖ and (1+P_V)w ∈ H_n^V for
w ∈ H_n^V. Since 1 − Δ = 1 + P_V − V and (1−Δ)^{s−1} commutes with 1 − Δ,
  ‖w‖_{H^{2s}} = ‖(1 + P_V − V)w‖_{H^{2s−2}} ≤ ‖(1+P_V)w‖_{H^{2s−2}} + C_{s−1,V}‖w‖_{H^{2s−2}}   (S2).
With M_s := sup{‖w‖_{H^{2s}} : w ∈ H_n^V, ‖w‖ = 1}, this gives M_s ≤ (λ̄ + n + 1 + C_{s−1,V})M_{s−1}, M_0 = 1, so
M_s ≤ C_s n^{2s}.
(b) h − Ph = (1 − P)Qh = (Q − P)h; Lemma 2.1.
(c) Put g := (−Δ − λ̄)h = (P_V − λ̄)h − Vh. As h is a combination of eigenfunctions with eigenvalues within v_∞ of λ̄ (P1),
‖(P_V − λ̄)h‖ ≤ v_∞‖h‖, so ‖g‖ ≤ 2v_∞‖h‖; and by (a) (applied to h and to (P_V − λ̄)h ∈ H_n^V) and (S2),
‖g‖_{H^{2s}} ≤ C″_s n^{2s}‖h‖. Since −Δ is self-adjoint and P_k its spectral projector, (k(k+1) − λ̄)P_kh = P_kg, so for
k ≠ n, with |k(k+1) − λ̄| = |k − n|(k + n + 1),
  ‖P_kh‖ ≤ ‖P_kg‖/(|k − n|(k + n + 1)).
h is smooth, so h − Ph = Σ_{k≠n} P_kh with convergence in every C^r. By Fact Y,
  sup|∇^r(h − Ph)| ≤ A_r(4π)^{−1/2} Σ_{k≠n} (k+1)^r √(2k+1) ‖P_kg‖/(|k−n|(k+n+1)).
*k ≤ 2n:* (k+1)^r ≤ (2n+1)^r and √(2k+1)/(k+n+1) ≤ √2/√(n+1); with Cauchy–Schwarz and Σ_{k≠n}|k−n|^{−2} ≤ π²/3, this
part is ≤ C n^{r−1/2}‖g‖ ≤ C n^{r−1/2}v_∞‖h‖.
*k > 2n:* |k − n| ≥ k/2 and k + n + 1 ≥ k, so the term is ≤ C k^{r−3/2}‖P_kg‖; with Cauchy–Schwarz against the weights
(1+k(k+1))^{2r} (i.e. s = r),
  Σ_{k>2n} k^{r−3/2}‖P_kg‖ ≤ ‖g‖_{H^{2r}}(Σ_{k>2n}k^{2r−3}(1+k(k+1))^{−2r})^{1/2} ≤ C n^{2r}‖h‖·C n^{−r−1} = C n^{r−1}‖h‖. ∎

### Lemma 2.3 (kernel comparison, with derivatives)
For n ≥ n_0 and a, b ≥ 0: sup_{x,y∈S²}|∇^a_x∇^b_y(Π^V − Π^0)(x,y)| ≤ C_{a,b}(V) n^{a+b}.
In particular Π^V(x,x) = σ_n² + O(1) uniformly in x (σ_n² = (2n+1)/4π), so Π^V(x,x) > 0 for n ≥ n_0.

*Proof.* Write ψ_j = φ_j + e_j, φ_j = Pψ_j, e_j = (1 − P)ψ_j. Then
Π^V(x,y) = Σφ_j(x)φ_j(y) + Σφ_j(x)e_j(y) + Σe_j(x)φ_j(y) + Σe_j(x)e_j(y).
(I) Σ_j φ_j ⊗ φ_j = P(Σ_jψ_j⊗ψ_j)P is the kernel of PQP, and PQP − P = −P(1−Q)P = −((P−Q)P)*((P−Q)P), of norm
≤ δ_n² ≤ 4v_∞²n^{−2}. Its kernel is Σ b_{mm′}Y_m(x)Y_{m′}(y) in an orthonormal basis (Y_m) of H_n with ‖b‖_op ≤ δ_n²; by TCS
and Fact Y, |∇^a_x∇^b_y(PQP − P)(x,y)| ≤ δ_n² s_{a,n}^{1/2}s_{b,n}^{1/2} ≤ C n^{a+b−1}.
(II) For fixed x, the map c ↦ ∇^a(PΣc_jψ_j)(x) from ℝ^D is the composition of c ↦ PΣc_jψ_j (norm ≤ 1) with
Y ↦ ∇^aY(x) on H_n (Hilbert–Schmidt norm s_{a,n}(x)^{1/2}), so Σ_j|∇^aφ_j(x)|² ≤ s_{a,n} ≤ C n^{2a+1}. The map
c ↦ ∇^b((1−P)Σc_jψ_j)(y) has operator norm ≤ C′_b n^{b−1/2} by Lemma 2.2(c), hence Σ_j|∇^b e_j(y)|² ≤ 2^b C′_b² n^{2b−1}
(HS norm ≤ √(dim)·operator norm; the tensor space has dimension 2^b). By TCS with b = identity, the two cross terms are
≤ C n^{a+1/2}n^{b−1/2} = C n^{a+b}, and (III) the last term is ≤ C n^{a+b−1}. ∎

### Lemma 2.4 (Mehler–Heine in C^r)
Let 𝒥(s) = Σ_{i≥0}(−s/4)^i/(i!)² (entire, 𝒥(t²) = J_0(t)). Then Φ_k(s) := P_k(1 − s/(2k²)) → 𝒥(s) uniformly on compact
subsets of ℂ as k → ∞; hence all derivatives Φ_k^{(i)} → 𝒥^{(i)} uniformly on compact sets.

*Proof.* *Imported:* Mehler–Heine (Szegő, *Orthogonal Polynomials*, Thm 8.1.1, case α = β = 0): P_k(cos(z/k)) → J_0(z)
uniformly on every bounded region of the complex z-plane. Near τ = 0, θ = arccos(1 − τ) satisfies 2 sin²(θ/2) = τ, so
θ² = 2τ q(τ) with q analytic in |τ| < 2 (the next critical point of 1 − cos is θ = π, τ = 2), q(0) = 1. For |s| ≤ R and
k² ≥ R put z_k² := s q(s/2k²); then cos(z_k/k) = 1 − s/(2k²) (cos is even, so the branch of z_k is irrelevant),
z_k² → s uniformly and the z_k stay in a bounded set. So Φ_k(s) − J_0(z_k) → 0 and J_0(z_k) = 𝒥(z_k²) → 𝒥(s), uniformly
for |s| ≤ R. Derivatives: Weierstrass (Cauchy estimates). ∎

### Lemma 2.5 (rescaled normal coordinates)
w_n(u,v) := n²|E_{x,e}(u/n) − E_{x,e}(v/n)|²_{ℝ³} = 2n²(1 − E_{x,e}(u/n)·E_{x,e}(v/n)) does not depend on (x,e), and
w_n → |u − v|² in C^r(B̄_ρ × B̄_ρ) for every ρ and r.

*Proof.* Independence: E_{gx,ge} = g∘E_{x,e}. F(u) := E_{x,e}(u) − x is smooth with F(0) = 0 and dF(0)u = u_1e_1 + u_2e_2
(an isometry ℝ² → T_xS²). F_n(u) := nF(u/n) has ∂^αF_n(u) = n^{1−|α|}(∂^αF)(u/n), so F_n → dF(0) in C^r(B̄_ρ), and
w_n = |F_n(u) − F_n(v)|² → |u − v|² in C^r. ∎

### Theorem P2
For every ρ > 0 and r ≥ 0, uniformly in x ∈ S² and in the frame e,
(i) 𝒦^σ_{n,x,e}(u,v) := σ_n^{−2}Π^V(E_{x,e}(u/n), E_{x,e}(v/n)) = J_0(|u − v|) + o(1) in C^r(B̄_ρ × B̄_ρ);
(ii) 𝒦_{n,x,e}(u,v) := K^V(E_{x,e}(u/n), E_{x,e}(v/n)) → J_0(|u − v|) in C^r(B̄_ρ × B̄_ρ).
More precisely, 𝒦^σ − P_n(1 − w_n/(2n²)) = O(1/n) in C^r(B̄_ρ²), uniformly in (x,e).

*Proof.* Π^0(E(u/n),E(v/n)) = σ_n²P_n(E(u/n)·E(v/n)) = σ_n²Φ_n(w_n(u,v)). By Lemmas 2.4–2.5 (w_n takes values in a
compact real interval and converges in C^r; Faà di Bruno), Φ_n∘w_n → 𝒥(|u−v|²) = J_0(|u − v|) in C^r(B̄_ρ²).
The remainder R = Π^V − Π^0: by (S3) for the product chart and the chain rule (u ↦ E(u/n) contributes a factor n^{−1}
per derivative), |∂^α_u∂^β_v R(E(u/n),E(v/n))| ≤ C Σ_{a≤|α|, b≤|β|} n^{−|α|−|β|}·sup|∇^a_x∇^b_yR| ≤ C by Lemma 2.3, for
|u|,|v| ≤ ρ and n ≥ ρ. Dividing by σ_n² ≍ n gives (i) with the O(1/n). (ii): 𝒦 = 𝒦^σ(u,v)/√(𝒦^σ(u,u)𝒦^σ(v,v)), and
𝒦^σ(u,u) → J_0(0) = 1 in C^r; the map (k, d_1, d_2) ↦ k(d_1d_2)^{−1/2} is smooth near d_1 = d_2 = 1. ∎

*Answer to the brief's question "how is the cluster projector of P_V compared with that of −Δ, and in which norms":*
(1) in operator norm on L², ‖Q − P‖ ≤ v_∞/(n − v_∞) (Riesz projections, Lemma 2.1); (2) on the range of Q, uniformly
with r derivatives, sup|∇^r(h − Ph)| ≤ C_r n^{r−1/2}‖h‖ (Lemma 2.2(c): expansion in spherical harmonics, the identity
(k(k+1) − λ̄)P_kh = P_k[(P_V − λ̄)h − Vh] and Fact Y); (3) for the kernels, |∇^a_x∇^b_y(Π^V − Π^0)| ≤ C n^{a+b}, against
|∇^a_x∇^b_yΠ^0| ≍ n^{1+a+b} (Lemma 2.3): relative error O(1/n) in every C^{a,b}.

**A coupling (used in §8).** Let U_0 = P|_{H_n^V} : H_n^V → H_n. By (b), ‖(1 − P)h‖ ≤ δ_n‖h‖ < ‖h‖, so U_0 is injective,
hence bijective (equal dimensions), with singular values in [(1 − δ_n²)^{1/2}, 1]. With the polar decomposition
U_0 = W|U_0| (W : H_n^V → H_n unitary), f_n := Wf_n^V is a standard Gaussian spherical harmonic of degree n, and
f_n^V − f_n = W(|U_0| − 1)f_n^V + (1 − P)f_n^V, where ‖|U_0| − 1‖ ≤ δ_n² and (1 − P)f_n^V has pointwise variance
Σ_j e_j(x)² ≤ C n^{−1} (Lemma 2.2(c), r = 0), against Var f_n(x) = σ_n² ≍ n.

---

## 3. P3 (law of large numbers) — **VALID** (via NS16 Theorem 3; hypotheses checked below)

**Imported: NS16 Theorem 3 with Definitions 1–6** (arXiv:1507.02017v1, §1.2–1.4), stated with its exact hypotheses.
X is an m-dimensional C²-manifold without boundary covered by countably many C² charts. A *parametric Gaussian
ensemble* (f_L) is a family of continuous Gaussian functions on X indexed by a countable set of numbers L ≥ 1
accumulating only at +∞, always assumed *normalized*: K_L(x,x) = E f_L(x)² = 1 (§1.2.1: a non-degenerate f may be replaced
by f/√K(x,x) without changing Z(f)). For a chart π: U → X (U ⊂ ℝ^m open) write K_L also for the covariance of f_L∘π and
K_{x,L}(u,v) = K_L(x + u/L, x + v/L). (f_L∘π) is *tame on U* (Def. 5) if
- (i) it is *locally uniformly controllable* (Def. 4): K_L ∈ C^{2,2}(U × U) with limsup_{L} ‖K_L‖_{L,Q,2} < ∞ for every compact
  Q ⊂ U, where ‖g‖_{L,Q,k} = max_{|α|,|β|≤k} max_{x,y∈Q} L^{−|α|−|β|}|∂^α_x∂^β_y g(x,y)|; and *locally uniformly
  non-degenerate* (Def. 3): liminf_{L→∞} inf_{x∈Q} det C_{x,L} > 0 for every compact Q, C_{x,L}(i,j) =
  L^{−2}∂_{x_i}∂_{y_j}K_L(x,y)|_{y=x};
- and for all x in a Borel set U′ ⊂ U of full measure: (ii) K_{x,L}(u,v) → k_x(u − v) for each u, v, with k_x continuous
  (Def. 2); (iii) the spectral measure ρ_x of k_x (k_x(w) = ∫e^{2πi w·λ}dρ_x) has no atoms.

(f_L) is tame on X (Def. 6) if (f_L∘π) is tame on U for **every** chart π. **Theorem 3.** If (f_L) is tame on X, then
(i) there is a locally finite Borel measure n_∞ ≥ 0 on X such that for every choice of connected component counting
measures n_L of f_L (Borel measures supported on Z(f_L) giving mass 1 to each component) and every ϕ ∈ C_0(X),
lim_{L→∞} E*|L^{−m}∫ϕ dn_L − ∫ϕ dn_∞| = 0 (E* = upper expectation); (iii) if vol_X is a volume compatible with the
smooth structure, then dn_∞ = n dvol_X, and for vol_X-a.e. x, n(x) = ν̄_π(π^{−1}x)·(dπ_*vol/dvol_X)(x) for any chart π
with x ∈ π(U), where ν̄_π(u) = ν(F_u) is the NS16-Theorem-1 constant of the local limit F_u at u. (§1.5.2: for compact X
take ϕ ≡ 1, so ∫1 dn_L = N(f_L).)

**Theorem P3.** E*|N(f_n^V)/n² − a| → 0 as n → ∞. Hence N(f_n^V)/n² → a and N(f_n^V)/λ → a in probability,
λ = n(n+1). Moreover a = 4πν_RPW, where ν_RPW is the NS16-Theorem-1 constant of the random plane wave F on ℝ²
(covariance J_0(|u − v|)). (N(f_n^V) is in fact measurable, see the end of this section, so E* = E.)

*Proof.* Take X = S², L = n ∈ {n_0, n_0 + 1, …}, and the normalized ensemble f̃_n = f_n^V/√Π^V(x,x) (Π^V(x,x) > 0 for
n ≥ n_0 by Lemma 2.3; Z(f̃_n) = Z(f_n^V)); its covariance is K^V. Fix an arbitrary C² chart π: U → S².

*Kernel bounds on S².* By Fact Y and TCS, |∇^a_x∇^b_yΠ^0| ≤ s_{a,n}^{1/2}s_{b,n}^{1/2} ≤ C n^{1+a+b}; with Lemma 2.3 the
same holds for Π^V. As Π^V(x,x) ≥ σ_n²/2 and |∇^a[Π^V(x,x)]| ≤ C n^{1+a} (a sum of ∇^{a′}_x∇^{a″}_yΠ^V at (x,x)), we get
|∇^a[Π^V(x,x)^{−1/2}]| ≤ C n^{a−1/2} and **|∇^a_x∇^b_yK^V(x,y)| ≤ C_{a,b} n^{a+b}** for all x, y.

(i) For |α|, |β| ≤ 2, ∂^α_x∂^β_y[K^V(πx, πy)] is a sum of contractions of (∇^a_x∇^b_yK^V)(πx, πy), a ≤ |α|, b ≤ |β|, with
products of derivatives of π of order ≤ 2, which are bounded on a compact Q (π ∈ C²). Hence on Q × Q,
n^{−|α|−|β|}|∂^α_x∂^β_y[K^V(πx, πy)]| ≤ C_Q Σ_{a≤|α|, b≤|β|} n^{a+b−|α|−|β|} ≤ C′_Q, i.e. ‖K_n‖_{n,Q,2} ≤ C′_Q
uniformly in n. *Non-degeneracy:* C_{x,n} is the covariance of n^{−1}∇(f̃_n∘π)(x) =
dπ(x)ᵀ·n^{−1}∇f̃_n(p), p = π(x), with dπ(x) written in an orthonormal frame e of T_pS². The covariance matrix of
n^{−1}∇f̃_n(p) in that frame is ∂_{u_i}∂_{v_j}𝒦_{n,p,e}(0,0) → −∂_i∂_j[J_0(|w|)]_{w=0} = δ_{ij}/2, uniformly in (p,e), by
Theorem P2(ii) with r = 2 (J_0(t) = 1 − t²/4 + …). Hence C_{x,n} → ½G(x), G = dπᵀdπ the metric matrix, uniformly on Q,
and liminf_n inf_Q det C_{x,n} ≥ ¼ min_Q det G > 0.

(ii) at **every** x ∈ U: let p = π(x), e a frame at p, A the matrix of dπ(x) in e, and w_n(u) := n E_{p,e}^{−1}(π(x + u/n))
(defined for large n). Since E_{p,e}^{−1}∘π is differentiable at x with value 0 and derivative A, w_n(u) → Au, and the
w_n(u), |u| ≤ ρ, stay in a bounded set. K_{x,n}(u,v) = 𝒦_{n,p,e}(w_n(u), w_n(v)) = J_0(|w_n(u) − w_n(v)|) + o(1) (Theorem
P2(ii), uniform on bounded sets) → J_0(|A(u − v)|) =: k_x(u − v).

(iii) J_0(|Aw|) = (2π)^{−1}∫_0^{2π}e^{iAw·(cos t, sin t)}dt, so ρ_x is the image of the normalized arc length on the unit
circle under θ ↦ Aᵀθ/2π (A invertible): a measure on an ellipse without atoms. (Also (ρ1)–(ρ3) hold for ρ_x: compact
support, no atoms, not on a line.)

So (f̃_n∘π) is tame on U with U′ = U, for every C² chart π: (f̃_n) is tame on S². Theorem 3(i) with ϕ ≡ 1 gives
E*|N(f_n^V)/n² − n_∞(S²)| → 0. By Theorem 3(iii) with vol_X = dA, for a.e. x we may compute n(x) in the normal chart
π = E_{x,e}|_{|u|<π/2} at u = 0: there A = I, so F_0 is the random plane wave, ν̄_π(0) = ν_RPW, and dπ_*vol/dA = 1 at x
(the Jacobian of E_{x,e} at 0 is 1). So n ≡ ν_RPW a.e. and n_∞(S²) = 4πν_RPW.
For V = 0 this gives N(f_n)/n² → 4πν_RPW in outer L¹, hence in outer probability; **NS09 Theorem 1.1** (imported: there is
a > 0 with P{|N(f_n)/n² − a| > ε} ≤ C(ε)e^{−c(ε)n}, f_n the Gaussian spherical harmonic of degree n, no further
hypotheses) gives N(f_n)/n² → a in probability. Limits in probability are unique, so **a = 4πν_RPW**, and the statement
for general V follows. Finally n²/λ → 1. ∎

*Measurability of N.* Let 𝒢 = {c ∈ ℝ^D : 0 is a regular value of f_c := Σc_jψ_j}. 𝒢 is open (by compactness,
min(|f_c| + |∇f_c|) > 0 persists under small changes of c) and of full measure (§5). On 𝒢 the projection
{(c, x) ∈ 𝒢 × S² : f_c(x) = 0} → 𝒢 is a proper submersion, hence a locally trivial fibration over each component of its
(open and closed in 𝒢) image (Ehresmann), so c ↦ N(f_c) is locally constant on 𝒢, hence Borel on 𝒢. So N(f_n^V) is a
random variable (up to a null set).

*Remark.* No condition on V beyond smoothness is used; in particular V need not be small or generic. The only inputs
are P2 (uniform C^r local limit), the kernel bounds above, NS16 Theorem 3 and, for the value of the constant, NS09.

---

## 4. P4 (exponential lower tail) — **VALID**

### 4.0 What is imported from `targets/trig-lower-tail/blind_reconstruction_A.md` (verified material)
All of it is stated there for ℝ^m (any m ≥ 1) and cubes; I use m = 2 and squares. Q denotes a bounded open square in ℝ²,
C^1(Q̄) the separable Banach space of functions that are C^1 on Q with g, ∇g extending continuously to Q̄.
- **Stable count.** For g ∈ C^1(Q̄), μ > 0: 𝒰^μ_Q(g) is the set of connected components U of {x ∈ Q : |g(x)| < μ} with
  (a) Ū ⊂ Q, (b) U ∩ Z(g) ≠ ∅, (c) ∇g ≠ 0 on Ū; S^μ_Q(g) := #𝒰^μ_Q(g). (Fact 0: ∂U ⊂ {|g| = μ} and Ū is connected.)
- **Lemma 2 (persistence)** — re-proved on S² in Lemma 4.1 below (the proof is the same).
- **Lemma 3 (lower semicontinuity).** If g_k → g in C^1(Q̄) then liminf S^μ_Q(g_k) ≥ S^μ_Q(g); so min(S^μ_Q, M) is lower
  semicontinuous (hence Borel) on C^1(Q̄). Hypotheses: only g_k, g ∈ C^1(Q̄). Used as stated.
- **Lemma 4** (if g ∈ C^1(ℝ²) and ∇g ≠ 0 on Z(g) ∩ Q̄, then N_Q(g) < ∞ and S^μ_Q(g) = N_Q(g) for small μ) and **Lemma 5**
  (no critical zeros of F) — used only through Lemma 7, for the random plane wave F on ℝ².
- **Lemma 7 (choice of T, M, μ).** Let F be a stationary Gaussian field on ℝ^m whose spectral measure satisfies (ρ1)–(ρ3),
  with (F(x), ∇F(x)) non-degenerate (density bounded by some p_*), and ν its NS16-Theorem-1 constant. For every δ > 0
  there are T ≥ 1, M ∈ ℕ, μ ∈ (0,1] with E min(S^μ_{(0,T)^m}(F), M) ≥ (ν − 3δ)T^m.
  *Hypotheses for the random plane wave F (covariance J_0(|u − v|)):* its NS16 spectral measure is the normalized arc
  length on the circle of radius 1/2π: (ρ1) compact support, (ρ2) no atoms, (ρ3) not in a line; (F, ∇F)(x) ~
  N(0, diag(1, ½, ½)) (since −∂_i∂_jJ_0(|w|)|_0 = δ_ij/2 and E F∂_jF = 0), density ≤ (2π)^{−3/2}·2. The proof of Lemma 5
  needs F ∈ C^{1+α}, α > 2/3: true, F is even C^∞ (compact spectral support). By stationarity the same bound holds for
  the centred square Q_T := (−T/2, T/2)², which I use from now on.
- The **portmanteau–Fatou step** of their Lemma 8 (if X_k → X in law on C^1(Q̄) and φ is lower semicontinuous with values
  in [0, M], then liminf E φ(X_k) ≥ E φ(X)), and the **Gaussian isoperimetric step** of their §4 (below).

### Lemma 4.1 (persistence on S²; diffeomorphism invariance)
Let G ⊂ S² be open with compact closure in the image of a chart, and define 𝒰^μ_G(g), S^μ_G(g) for g ∈ C^1(S²) as above
(components U of {x ∈ G : |g| < μ} with Ū ⊂ G, U ∩ Z(g) ≠ ∅, ∇g ≠ 0 on Ū). (a) If h ∈ C(S²) and sup_{Ḡ}|h| < μ, then
N_G(g + h) ≥ S^μ_G(g), where N_G counts the components of Z(g + h) ⊂ S² contained in G. (b) If χ is a C^1
diffeomorphism from an open set O ⊃ Q̄ onto an open subset of S² with χ(Q) = G, then S^μ_G(g) = S^μ_Q(g∘χ).

*Proof.* (a) Let U ∈ 𝒰^μ_G(g). On ∂U, |g| = μ > |h|, so g + h ≠ 0 on ∂U. If g + h had no zero in U, it would have a
constant sign on the connected set Ū, say > 0; then g = +μ on ∂U, and g has a zero in U, so min_Ū g ≤ 0 < μ is attained
at an interior point, where ∇g = 0, contradicting (c). So g + h has a zero z_U ∈ U; the component C_U of Z(g + h) through
z_U is connected, meets U and misses ∂U, so C_U ⊂ U ⊂ G; distinct U give distinct C_U (the U are disjoint).
(b) Components, closures, zero sets and the condition ∇g ≠ 0 are preserved by χ. ∎

### Lemma 4.2 (local sup norms are controlled by the global L² norm)
Fix T ≥ 1. There are C_1 = C_1(T, V) and n_3 such that for n ≥ n_3, every family of pairwise disjoint geodesic squares
G_j = E_{x_j,e_j}(Q_T/n) and every h ∈ H_n^V: Σ_j sup_{G_j}|h|² ≤ C_1 n²‖h‖². The same holds, with C_1 = C_1(T), for
h ∈ H_{n,w} := ⊕_{k=n}^{n+w}H_k, 0 ≤ w ≤ n.

*Proof.* (Sob) For y ∈ S², s ≥ 1, n ≥ 2s and w ∈ C^∞(S²): sup_{B(y,s/n)}|w|² ≤ C_s n²∫_{B(y,2s/n)}(|w|² + n^{−2}|∇w|² +
n^{−4}|∇²w|²)dA. Indeed, w̃(u) = w(E_{y,e}(u/n)) satisfies sup_{|u|<2s}|w̃|² ≤ C_s Σ_{|α|≤2}∫_{|u|<2s}|∂^αw̃|²du (Sobolev
embedding W^{2,2} ⊂ C^0 on a disc in ℝ²); by (S3) |∂^αw̃(u)| ≤ A′_2 n^{−|α|}Σ_{a≤|α|}|∇^aw|(E(u/n)); and du = n²du′ with
du′ ≤ 1.2 dA on |u′| ≤ 1 (the Jacobian of E is sin|u′|/|u′| ≥ sin 1); E_{y,e} maps the disc of radius 2s/n onto
B(y, 2s/n).
*Overlap.* B(x_j, T/2n) ⊂ G_j ⊂ B(x_j, T/n) (the disc of radius T/2 lies in Q_T, whose half-diagonal is T/√2 < T). If
z ∈ B(x_j, 2T/n) for j ∈ J_z, the disjoint balls B(x_j, T/2n) lie in B(z, 5T/2n); as area B(r) = 2π(1 − cos r) and
1 − cos(5r) ≤ 25(1 − cos r), #J_z ≤ 25 (for 5T/2n ≤ π).
*Sum.* With (Sob), s = T: Σ_j sup_{G_j}|h|² ≤ 25C_Tn²∫_{S²}(|h|² + n^{−2}|∇h|² + n^{−4}|∇²h|²)dA ≤ C_1n²‖h‖², by (S1) and
‖h‖_{H²} ≤ Cn²‖h‖ (Lemma 2.2(a), s = 1; for H_{n,w}: ‖(1−Δ)h‖ ≤ (1 + (2n)(2n+1))‖h‖). ∎

### Lemma 4.3 (uniform convergence in law of the rescaled fields)
For (x, e) and n let F_{n,x,e}(u) := σ_n^{−1}f_n^V(E_{x,e}(u/n)). For T ≥ 1 and any sequences n_k → ∞, (x_k, e_k), the
C^1(Q̄_T)-valued random variables F_k := F_{n_k,x_k,e_k} converge in law to F|_{Q̄_T}, F the random plane wave.

*Proof.* Tightness: with Q′ = (−T, T)², E‖F_k‖²_{W^{4,2}(Q′)} = Σ_{|α|≤4}∫_{Q′}∂^α_u∂^α_v𝒦^σ_k(u,v)|_{v=u}du ≤ C, uniformly
in k, by Theorem P2(i) (r = 8, ρ = √2T). Sobolev (W^{2,2}(Q′) ⊂ C^0(Q̄′) in dimension 2, applied to ∂^αw, |α| ≤ 2) gives
E‖F_k‖²_{C²(Q̄_T)} ≤ C′; balls of C²(Q̄_T) are relatively compact in C^1(Q̄_T) (Arzelà–Ascoli), so Chebyshev gives
tightness. Finite-dimensional distributions: centred Gaussian with covariances 𝒦^σ_k(u,v) → J_0(|u − v|) (Theorem P2(i)).
A law on the separable Banach space C^1(Q̄_T) is determined by its finite-dimensional distributions (its Borel σ-algebra
is generated by point evaluations), so every subsequential limit is the law of F|_{Q̄_T}; Prokhorov. ∎

### Lemma 4.4 (uniform lower bound for the means of truncated stable counts)
Let δ > 0 and T, M, μ as in Lemma 7 (for the random plane wave, square Q_T). There is n_4 such that for n ≥ n_4 and all
(x, e): E min(S^μ_{Q_T}(F_{n,x,e}), M) ≥ (ν_RPW − 4δ)T².

*Proof.* Otherwise there are n_k → ∞ and (x_k,e_k) violating it. φ = min(S^μ_{Q_T}(·), M) is lower semicontinuous with
values in [0, M] (Lemma 3); by Lemma 4.3 and the portmanteau–Fatou step, liminf_k E φ(F_k) ≥ E φ(F) ≥ (ν_RPW − 3δ)T²
(Lemma 7). Contradiction. ∎

### Lemma 4.5 (tiling the sphere by geodesic squares)
For T ≥ 1 and δ′ ∈ (0,1) there is n_5 such that for every n ≥ n_5 there are K_n points x_j with orthonormal frames e_j
whose geodesic squares G_j = E_{x_j,e_j}(Q_T/n) are pairwise disjoint, and (1 − δ′)4πn² ≤ K_nT² ≤ (1 + δ′)4πn².

*Proof.* Upper bound: area(G_j) = ∫_{Q_T/n}(sin|u|/|u|)du ≥ (T/n)²(1 − T²/n²), and the G_j are disjoint.
Lower bound: use (θ, φ) ∈ (0, π) × ℝ/2πℤ, metric dθ² + sin²θ dφ². Fix θ_0 ∈ (0, π/4) and η ∈ (0,1) with
cos θ_0/(1 + η)² ≥ 1 − δ′/2, and put h = (1 + η)T/n. For i = 0,…,I−1, I = ⌊(π − 2θ_0)/h⌋: θ_i = θ_0 + (i + ½)h,
s_i = sin θ_i ≥ sin θ_0; for l = 0,…,J_i − 1, J_i = ⌊2πs_i/h⌋: φ_{il} = (l + ½)h/s_i, x_{il} = (θ_i, φ_{il}),
e_{il} = (∂_θ, s_i^{−1}∂_φ). The open bricks B_{il} = {|θ − θ_i| < h/2, |φ − φ_{il}| < h/(2s_i)} are pairwise disjoint.
*G_{il} ⊂ B_{il}:* the map (c, w) ↦ (θ, φ)(E_{c,e(c)}(w)) − (θ, φ)(c), for c in the compact set {θ_0 ≤ θ ≤ π − θ_0} (frame
e(c) = (∂_θ, (sin θ)^{−1}∂_φ), smooth there) and |w| ≤ θ_0/2, is smooth, vanishes at w = 0, and has w-derivative
diag(1, 1/sin θ(c)) at w = 0 (d exp_c(0) = id). By Taylor's theorem its deviation from (w_1, w_2/sin θ(c)) is ≤ C_0|w|².
For w ∈ Q_T/n and n > C_0T/η: |Δθ| < T/2n + C_0T²/2n² < h/2 and |Δφ| < T/(2ns_i) + C_0T²/2n² < h/(2s_i) (s_i ≤ 1).
*Count:* K_n = Σ_iJ_i ≥ (2π/h²)Σ_i h sin θ_i − I, and by the midpoint rule Σ_i h sin θ_i ≥ ∫_{θ_0}^{π−θ_0}sin θ dθ − h −
πh²/24 = 2cos θ_0 − O(h). So K_nT² ≥ 4πn²·cos θ_0(1 + η)^{−2}(1 − O(h)) ≥ (1 − δ′)4πn² for large n. ∎

### Theorem P4
For every ε > 0 there are c = c(ε, V) > 0 and n_1 = n_1(ε, V) with P{N(f_n^V) < (a − ε)n²} ≤ e^{−cn} for n ≥ n_1.
(The event is contained in a Borel set of this probability; no measurability of N is needed.)

*Proof.* If ε ≥ a the event is empty. Let 0 < ε < a, ν := ν_RPW = a/4π (Theorem P3), δ := ε/(28π), A_n := 4πn². Take
T, M, μ from Lemma 7, δ′ := δ/ν, and n ≥ max(n_0, n_3, n_4, n_5); let G_j = χ_j(Q_T), χ_j(u) = E_{x_j,e_j}(u/n),
j = 1,…,K_n, be the squares of Lemma 4.5. For ζ ∈ ℝ^D put g[ζ] = σ_n^{−1}Σ_iζ_iψ_i (so f_n^V = σ_ng[ξ], ξ ~ γ_D, and
Z(f_n^V) = Z(g[ξ])) and
  Φ(ζ) := Σ_{j≤K_n} min(S^μ_{Q_T}(g[ζ]∘χ_j), M).
ζ ↦ g[ζ]∘χ_j ∈ C^1(Q̄_T) is linear, so Φ is lower semicontinuous (Lemma 3), integer valued, 0 ≤ Φ ≤ MK_n ≤
2MA_n/T².
*Mean.* g[ξ]∘χ_j = F_{n,x_j,e_j}, so by Lemmas 4.4–4.5, E Φ(ξ) ≥ K_n(ν − 4δ)T² ≥ (1 − δ/ν)(ν − 4δ)A_n ≥ (ν − 5δ)A_n.
*Good set.* A := {Φ ≥ (ν − 6δ)A_n} is open (Φ is l.s.c. and integer valued), and E Φ ≤ (ν − 6δ)A_n + 2MA_nT^{−2}γ_D(A)
gives **γ_D(A) ≥ p_0 := δT²/(2M)**, independent of n.
*Deterministic step.* Let t := (δμ²/(MC_1))^{1/2} (C_1 from Lemma 4.2), a′ ∈ A and |ζ − a′| ≤ t√D. Then
h := g[ζ − a′] = g[ζ] − g[a′] ∈ H_n^V has ‖h‖² = |ζ − a′|²/σ_n² ≤ 4πt², so by Lemma 4.2 Σ_j sup_{G_j}|h|² ≤ C_1t²A_n and
J_bad := {j : sup_{G_j}|h| ≥ μ} has #J_bad ≤ C_1t²A_n/μ² = δA_n/M. For j ∉ J_bad, sup_{Ḡ_j}|h| < μ, so by Lemma 4.1,
N_{G_j}(g[ζ]) ≥ S^μ_{G_j}(g[a′]) = S^μ_{Q_T}(g[a′]∘χ_j). Components contained in disjoint G_j are distinct, hence
  N(g[ζ]) ≥ Σ_j N_{G_j}(g[ζ]) ≥ Φ(a′) − M·#J_bad ≥ (ν − 7δ)A_n = (a − ε)n².
So {ζ : N(g[ζ]) < (a − ε)n²} ⊂ ℝ^D ∖ A_r, r := t√D, A_r = A + rB̄.
*Imported: Gaussian isoperimetry* (Borell 1975; Sudakov–Tsirelson 1974): for Borel A ⊂ ℝ^D and r ≥ 0,
γ_D(A_r) ≥ Φ_N(Φ_N^{−1}(γ_D(A)) + r) (Φ_N the standard normal distribution function); hypotheses: A Borel (here open).
With a_0 := −Φ_N^{−1}(p_0) and r ≥ 2a_0: γ_D(ℝ^D ∖ A_r) ≤ 1 − Φ_N(r/2) ≤ e^{−r²/8} = e^{−t²(2n+1)/8}. Hence for
n ≥ n_1 := max(n_0, n_3, n_4, n_5, 2a_0²/t²): P{N(f_n^V) < (a − ε)n²} ≤ e^{−t²n/4}. ∎

*What of NS09 is reused, read for perturbations of spherical harmonics.* Only the mechanism of the lower-deviation step
of NS09 (§4.1: Lévy concentration, Claim 2.11; persistence of components under sup-small perturbations, Corollary 4.3).
NS09 combine it with eigenfunction facts that fail for H_n^V (length of Z(f) ≤ Cn, Claim 2.3; at most CR² components per
disc, Claim 2.4 via Faber–Krahn; Claim 2.12, rotation invariance). Here they are replaced by: truncation at M per square;
the stable count (a)–(c), which needs no non-degeneracy outside the counted components; Lemma 4.2, which uses only
‖h‖_{H²} ≤ Cn²‖h‖ on H_n^V; the reverse Markov bound for γ_D(A), which needs only the mean; and the mean bound from the
local limit (Lemma 4.4). The exceptional set of NS09 (unstable discs) is not needed for the lower tail. No property of
f_n^V as an eigenfunction, no rotation invariance and no decay of correlations is used. Note D = 2n + 1, so the speed n
is the dimension, as in NS09 (where it is optimal for V = 0, NS09 Remark 1.2).

---

## 5. P5 (nodal domains) — **VALID**

**Theorem P5.** For n ≥ n_0, almost surely 0 is a regular value of f_n^V, Z(f_n^V) is a finite disjoint union of
N(f_n^V) smooth simple closed curves, and S² ∖ Z(f_n^V) has exactly N(f_n^V) + 1 components (nodal domains). Hence
P3 and P4 hold for the number N_dom of nodal domains.

*Proof.* Let Ψ: ℝ^D × S² → ℝ, Ψ(c, x) = Σc_jψ_j(x). For n ≥ n_0, Σ_jψ_j(x)² = Π^V(x,x) > 0 (Lemma 2.3), so ∂_cΨ(c,x) =
(ψ_j(x))_j ≠ 0 and Ψ is a submersion; W := Ψ^{−1}(0) is a smooth hypersurface of ℝ^D × S², and 0 is a regular value of
Ψ(c, ·) iff c is a regular value of the projection W → ℝ^D. *Imported: Sard's theorem* (smooth maps between manifolds;
the set of critical values has measure zero; hypotheses: C^∞). So for a.e. c, 0 is a regular value of f_c (the parametric
transversality theorem). Then Z(f_c) is a compact 1-manifold: finitely many disjoint smooth circles Γ_1,…,Γ_N.
*Imported: Alexander duality* on S²: H̃_0(S² ∖ K) ≅ Ȟ^1(K) for compact K ⊂ S²; for K = ⊔_{i≤N}Γ_i, Ȟ^1(K) ≅ ℤ^N, so
S² ∖ Z(f_c) has N + 1 components. Then N_dom = N + 1: P{N_dom < (a−ε)n²} ≤ P{N < (a−ε)n²} and
E|N_dom/n² − a| ≤ E|N/n² − a| + n^{−2}. ∎

(For n ≥ n_0 we need only Π^V(x,x) > 0 for all x, which holds by Lemma 2.3; whether it holds for every n > v_∞ is not
needed.)

---

## 6. P6 (degree windows, V = 0) — **VALID**

**Theorem P6.** Let w = w(n) ∈ ℤ_{≥0} with w(n)/n → 0, H_{n,w} = ⊕_{k=n}^{n+w}H_k,
D_{n,w} = dim H_{n,w} = Σ_{k=n}^{n+w}(2k+1) = (w+1)(2n+w+1), and f the standard Gaussian vector of H_{n,w}. For every
ε > 0 there are c = c(ε) > 0, not depending on the sequence w(·), and n_1 (depending on ε and on the sequence) with
  P{N(f) < (a − ε)n²} ≤ e^{−cD_{n,w}}  for n ≥ n_1.

*Proof.* The proof of P4 runs verbatim with H_n^V replaced by H_{n,w}, D by D_{n,w}, σ_n² by σ² = D_{n,w}/4π, and the
following two inputs.
(1) *Local limit.* The covariance is K_{n,w} = Σ_{k=n}^{n+w}Z_k, so with Lemma 2.5
  σ^{−2}K_{n,w}(E(u/n), E(v/n)) = Σ_k ((2k+1)/D_{n,w})·Φ_k((k/n)²w_n(u,v)),
a convex combination. Since max_{n≤k≤n+w(n)}|(k/n)² − 1| → 0, Φ_k → 𝒥 with all derivatives uniformly on compact sets
(Lemma 2.4) and w_n → |u − v|² in C^r (Lemma 2.5), each Φ_k((k/n)²w_n) → J_0(|u − v|) in C^r(B̄_ρ²), uniformly in
k ∈ [n, n + w(n)] and in (x, e); so does the convex combination. This replaces Theorem P2(i) in Lemmas 4.3–4.4.
(2) *Lemma 4.2* holds on H_{n,w} for w ≤ n (proved there).
The mean bound (Lemma 4.4) then holds for n ≥ n_4 (which now depends on the sequence w(·) through the rate in (1)),
the tiling is the same (scale 1/n, K_n ≈ 4πn²/T²), and in the deterministic step h = g[ζ − a′] ∈ H_{n,w} has
‖h‖² = |ζ − a′|²/σ² ≤ 4πt², so the bad-square count is again ≤ δA_n/M. Gaussian isoperimetry in ℝ^{D_{n,w}} with
r = t√D_{n,w} gives P ≤ e^{−t²D_{n,w}/8} once r ≥ 2a_0, i.e. for n large; t, p_0, a_0 depend only on ε (through T, M, μ of
the random plane wave and the constant C_1 of Lemma 4.2, which is uniform for w ≤ n). ∎

*Remarks.* (i) For w ≥ 1 the speed D_{n,w} ≍ (w+1)n is larger than n; nothing in the argument limits it. (ii) The upper
bound E N(f)/n² → a (needed if one wants P6 to be a statement about concentration around the mean) also holds, by the
proof of P3: the same tameness check, with (1) and Fact Y for the kernel bounds, applies to this ensemble. (iii) The
same proof gives the analogous statement for the Gaussian combination of the P_V-eigenfunctions with eigenvalues in
∪_{k=n}^{n+w}I_k (for n > v_∞), using Lemma 2.2-type bounds on each cluster; I did not write it out, and it is not
claimed.

## 7. P7 (literature) — **VALID as far as these searches go, with one caveat (metrics, P3 only)**

Claim (brief): *neither P3 nor P4 was published for any potential V ≢ 0 (or any non-round metric) on S² for a single
cluster.*

**Searches done (2026-12-21, 09:17–09:26 PT).**
1. The four allowed papers, read in the relevant sections (copies in `/tmp/blindA_pc/`):
   - Zelditch, arXiv:0803.4334 (*Real and complex zeros of Riemannian random waves*): Prop. 2.3 gives the on-diagonal
     1- and 2-jets of the cluster projector for **Zoll metrics** with a cluster decomposition, Thm 1 the expected
     distribution of the zero set (nodal volume, an integral statistic). No component counts, no potentials.
   - Canzani–Hanin, arXiv:1411.0658, §1.3: they *conjecture* the scaling asymptotics for projectors onto Zoll clusters and
     note that perturbing the round metric creates partially self-focal points. No nodal component counts.
   - Canzani–Hanin, arXiv:1610.09438, §1.2: translation-invariant local limits at non-self-focal points (windows of width
     1, not clusters), with a remark that the NS16 component theory then applies. Not the sphere, no potentials.
   - Canzani–Galkowski–Keeler, arXiv:2211.09644 = J. Spectr. Theory 15 (2025) 995–1044. Theorem 2 and Corollary 1.2:
     for a Zoll manifold and x_0 satisfying (1.13), the projector onto [ν_ℓ − w, ν_ℓ + w] (0 < w < 2π/T) has the universal
     scaling asymptotics with all derivatives, locally uniformly near x_0; for SC_T manifolds (1.13) holds with N = 1 at
     every point, and every Zoll metric on S² is SC_T (Gromoll–Grove 1982, quoted there). After (1.17) they write that,
     in the language of NS16, these asymptotics give translation-invariant local limits, for which NS16 and others prove
     results on "the number of connected components". **No theorem on component counts is stated**, and only metrics
     are treated (they explicitly avoid the −Δ_g + Q structure).
2. arXiv API (export.arxiv.org, `abs:` field queries), 13 queries: `nodal AND potential AND sphere`; `"nodal domains" AND
   Schrodinger AND random`; `"eigenvalue clusters" AND random`; `"spectral cluster" AND nodal`; `Zoll AND nodal`;
   `Zoll AND "random waves"`; `"connected components" AND "random waves" AND potential`; `"random spherical harmonics"
   AND potential`; `"random waves" AND Schrodinger`; `nodal AND "Schrodinger operator" AND random`; `"nodal components"
   AND "elliptic operator"`; `"random eigenfunctions" AND Zoll`; `"Nazarov" AND "Sodin" AND potential`; plus
   `"monochromatic random waves" AND Zoll`, `"random waves" AND "cluster"`. Hits were either off-topic (physics,
   nonlinear Schrödinger) or are listed below; none states P3 or P4 for V ≢ 0 or for a non-round metric.
3. An open bibliographic index (citation graph of NS09/NS16): HTTP 429 (rate-limited) — **not done**. zbMATH Open API:
   5 of 6 queries failed (HTTP 502); `Nazarov Sodin cluster` returned one off-topic item.
4. General web search, 7 queries (nodal domains of random −Δ+V eigenfunctions on the sphere / clusters; nodal
   components on Zoll manifolds; exponential concentration on perturbed spheres; recent 2025–2026 work; Zoll +
   Nazarov–Sodin; random Schrödinger eigenfunctions; Gayet–Welschinger). Relevant hits, all checked at abstract level:
   - Gayet–Welschinger, *Universal components of random nodal sets*, CMP 2016 (arXiv:1503.01582), and *Betti numbers of
     random nodal sets of elliptic pseudo-differential operators* (arXiv:1406.0934): elliptic self-adjoint ΨDOs (so
     −Δ + V is covered), but **long windows** (all eigenvalues ≤ L) and only **bounds on expectations** (lower bounds of
     order L^{n/m}, resp. upper bounds). Neither P3 nor P4, and not a single cluster.
   - arXiv:2012.10302 (exponential concentration of nodal component counts): random plane waves on growing balls,
     random spherical harmonics on geodesic balls, arithmetic waves; round sphere only.
   - arXiv:2208.04208 (universality of the NS constant for non-Gaussian coefficients): round sphere.
   - arXiv:2507.04928 (nodal domains of −Δ_{g_t} + V_t under perturbation, "branch-free on spectral clusters"):
     deterministic eigenfunctions, no random ensembles.
   - arXiv:1310.4532 (random eigenfunctions of the isotropic harmonic oscillator): nodal volume on ℝ^d, not S².
   - arXiv:2607.09946 (variance of nodal volume of Riemannian random waves): nodal volume, not components.
   - A thesis on nodal sets of Schrödinger eigenfunctions on S² (DOI 10.82308/22192): deterministic perturbation results.
5. Weinstein (Duke 1977), Guillemin (Adv. Math. 1978; 1981), Uribe (Adv. Math. 1985): bibliographic data and the
   abstract or zbMATH review (Uribe) checked; full texts are paywalled and were not read. These concern the
   distribution of eigenvalues inside the clusters of −Δ + V on S^n (averages of V over great circles), band invariants and
   closed orbits. Nothing on eigenfunctions' nodal sets or random waves.
6. The N092 sheet (allowed) records the same picture: long-window results (Sarnak–Wigman; Canzani–Hanin), no LLN for
   −Δ + V clusters, GW16 lower bounds only.

**Verdict.** I found no publication that states P3 or P4 for a potential V ≢ 0 on S² and a single cluster, nor P4 (an
exponential lower tail) for any non-round metric. **Caveat (the parenthesis "or any non-round metric", for P3):** on a
non-round Zoll sphere (the natural setting for "a single cluster" of a metric Laplacian), the analogue of P3 follows in a
few lines from published results. CGK Theorem 2 with N = 1 at every point, plus compactness, gives the C^r local limit
uniformly on S². The off-diagonal bounds |∂^α_x∂^β_yΠ| ≤ C ν^{1+|α|+|β|} follow by Cauchy–Schwarz from the diagonal. Then
NS16 Theorem 3 applies exactly as in §3, and CGK point to this consequence in words. So the novelty of P3 should be
claimed for potentials (and, there, the input is the elementary comparison of §2 rather than wave-trace methods). For P4,
and for P3 with V ≢ 0, the claim stands as far as these searches go. Limitation: the citation-graph search could not be
run, and surveys (e.g. Canzani's and Wigman's) were not read in full.

## 8. Upper tail (optional) — **not claimed, not proved**

*How NS09 get the upper tail.* Their Theorem 1.1 is two-sided. Both tails come from Lemma 4.1: for f outside an
exceptional set E with P(E) ≤ C(ε)e^{−c(ε)n} and g ∈ H_n with ‖g‖ ≤ ρ, N(f + g) ≥ N(f) − εn². This is combined with
Lévy concentration around the median (§4.1). For the upper tail Lemma 4.1 is applied to f in {N > (a_n + ε)n²}, so it
must control **all** components of f up to εn², not a truncated stable count. Its proof (§4.3) discards three kinds of
components:
- the long ones (diameter > R/n), at most Cn²/R by **Claim 2.3** (total nodal length ≤ Cn: Crofton plus Bezout for the
  restrictions of a degree-n polynomial to great circles);
- the small ones in unstable discs, at most CR² per disc by **Claim 2.4** (area of every nodal domain ≥ c/n², from
  Faber–Krahn and −Δf = λf), times at most δn² unstable discs off E;
- the rest, which persist (Claim 4.2, Corollary 4.3).

*What transplants to H_n^V.* The exceptional-set estimate of NS09 §4.2 does transplant, with two replacements. Σ_j M_j² ≤
Cn⁶‖f‖² follows from a local-to-global bound of the type of Lemma 4.2 applied to second derivatives. The density bound
P{|h(x)| ≤ A, |∇h(x)| ≤ Bn} ≤ C·AB², uniform in x for n ≥ n_0, follows because the covariance of (h(x), n^{−1}∇h(x)) tends
to diag(1, ½, ½) uniformly (Theorem P2). Claim 4.2 and Corollary 4.3 are deterministic and hold for any C¹ function.

*What does not transplant.* Claims 2.3 and 2.4 are statements about exact eigenfunctions and fail, or are unknown, on
H_n^V.
- (i) Length. For f ∈ H_n^V the restriction to a great circle is not a trigonometric polynomial. I know no deterministic
  bound length Z(f) ≤ Cn for smooth V. For real-analytic V, bounds of Donnelly–Fefferman/Jerison–Lebeau type for sums of
  eigenfunctions may give it; this was not checked.
- (ii) Area. If Ω is a nodal domain of f ∈ H_n^V, then −Δf = λ̄f + R on Ω with R = (P_V − λ̄)f − Vf. R is not small where
  f is small, so Faber–Krahn only gives max_Ω|f| ≤ C·sup|R|·|Ω| for |Ω| ≤ c/λ̄: small domains are not excluded, they
  only carry tiny values. A local count suggests they occur. Near x_0 with f(x_0) = m > 0 small, ∇f(x_0) = 0 and
  R(x_0) > 0, the zero set contains a circle of radius ≈ 2(m/R(x_0))^{1/2}. These are six linear conditions on f, not
  forced to be inconsistent when V is not constant. So the number of components per unstable disc has no deterministic
  bound.

*A possible route (not carried out).* Use the coupling of §2: f_n^V = f_n + E, f_n = Wf_n^V a Gaussian spherical harmonic.
On {|ξ| ≤ 2√D} (complement of probability ≤ e^{−cn}), sup|∇^rE| ≤ C n^{r}, against σ_n n^r ≍ n^{r+1/2} for f_n: a
deterministic relative C² perturbation of size O(n^{−1/2}). Persistence of stable components (Lemma 4.1 with the roles
of f_n and f_n^V exchanged, on the tiling of Lemma 4.5) gives N(f_n^V) ≤ N(f_n) + U, μ ≍ σ_n n^{−1/2}. Here U counts
the components of f_n^V that the stable count of the tiling misses: those that are not μ-stable and those that meet the
boundary of a square. Given the NS09 upper tail for f_n, the upper tail for f_n^V would follow from P{U > εn²} ≤ e^{−cn}.
The missing step is this exponential bound. It needs two exponentially likely bounds: on the number of zeros of f_n^V on
the square boundaries, and on the number of critical points of f_n^V where f_n is near-degenerate. Bezout gives both
deterministically for f_n (restrictions to circles are trigonometric polynomials of degree ≤ n), but not for f_n + E.
I do not claim it.

## 9. Numerics (evidence only, never proof)

Script `code_blind_A/clusters_check.py`, output `code_blind_A/results.txt`, run with 2 threads and `nice -n 10` (52 s).
V = x_3 + x_1x_2, v_∞ = 1. On S², with s² = x_1² + x_2², |V| ≤ √(1 − s²) + s²/2 ≤ 1, with equality at the poles. P_V is
assembled exactly in the complex basis Y_l^m, l ≤ L = 40: multiplication by x_3 and x_1 ± ix_2 uses the three-term
relations, which agree with quadrature to 3·10^{−14}. Truncation is checked against L = 52: the cluster eigenvalues
differ by ≤ 2·10^{−12}.

| n | eigenvalues in [λ̄−n, λ̄+n] | max\|μ − λ̄\| | ‖Q − P‖ | v_∞/(n − v_∞) | max_x\|Π^V(x,x) − (2n+1)/4π\| | sup\|K^V − J_0\| | sup\|K^0 − J_0\| | sup\|K^V − K^0\| |
|---|---|---|---|---|---|---|---|---|
| 8 | 17 = 2n+1 | 0.2145 | 0.0420 | 0.1429 | 4.3·10^{−5} | 0.131 | 0.117 | 0.0145 |
| 16 | 33 = 2n+1 | 0.2303 | 0.0216 | 0.0667 | 5.7·10^{−6} | 0.062 | 0.058 | 0.0035 |
| 24 | 49 = 2n+1 | 0.2364 | 0.0145 | 0.0435 | 1.8·10^{−6} | 0.041 | 0.039 | 0.0019 |

(K^V = σ_n^{−2}Π^V(x, E_{x,e}(u/n)), K^0 the same for V = 0, |u| ≤ 6, 60 random (x, e); 400 random x for the diagonal.)
- P1: exactly 2n + 1 eigenvalues in the window, all within v_∞ = 1 of λ̄. The largest shift approaches 1/4, the largest
  great-circle average of V: the average of x_3 over a great circle is 0, and that of x_1x_2 over the circle with normal ν
  is −ν_1ν_2/2 ∈ [−1/4, 1/4]. This matches Weinstein's description of the cluster eigenvalue distribution.
- Lemma 2.1: ‖Q − P‖ ≈ 0.34/n, below the bound 1/(n − 1).
- Lemma 2.3: the diagonal deviation is far below the O(1) bound. For this V the first-order correction cancels to
  leading order, so the check confirms the bound but does not test its sharpness.
- Theorem P2: sup|K^V − J_0| decays like 1/n and is essentially the Mehler–Heine error of V = 0; sup|K^V − K^0| decays
  at least like 1/n.

Nodal domains (grid count on a 10n × 20n (θ, φ) grid, φ periodic, joined through the poles; real part of a complex
Gaussian combination, which has the law of f/√2; 40 samples each):

| n | mean N_dom/n², cluster field (sd) | mean N_dom/n², degree-n field (sd) |
|---|---|---|
| 16 | 0.0768 (0.0193) | 0.0773 (0.0194) |
| 24 | 0.0731 (0.0140) | 0.0691 (0.0153) |

The standard errors are ≈ 0.002–0.003, so no difference between the two fields is detectable. At these n both are still
far from the limit (finite-n corrections), so this says nothing about the value of a.

## 10. Progress log (PT)

- 08:59 — started; read `targets/ROLES.md`, the brief, both problem sheets.
- 09:05 — read `targets/trig-lower-tail/blind_reconstruction_A.md` (verified lower-tail scheme to be transplanted).
- 09:10 — NS16 (arXiv:1507.02017v1, §1.1–1.5) and NS09 (arXiv:0706.2409, Thm 1.1, §4) read from /tmp copies.
- 09:13 — file created with §0–§2 (P1, P2 proved). (An earlier version of this line carried the wrong stamp 09:30; the
  file's creation time is 09:13.)
- 09:17 — §3–§6 written (P3–P6).
- 09:26 — literature searches for P7 done (arXiv API, web search; citation index rate-limited, zbMATH API failing).
- 09:28 — §7 (P7) and §8 (upper tail, not claimed) written.
- 09:33 — numerics run (`code_blind_A/clusters_check.py`, 2 threads, nice 10); §9 written; verdict table filled.
- 09:35 — re-read §4 (constants, imports, tiling); final checks (first line, no company names, md5, line count).
