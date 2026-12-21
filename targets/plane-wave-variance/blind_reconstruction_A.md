# Blind reconstruction A — target `plane-wave-variance` (N225, Q2)

Curated by Paata Ivanisvili.

Role: blind reconstructor (level 1: statements only, brief `blind_statements_A.md`).
Started: Sun Dec 20 2026, 23:36 PST.

Reading log: `blind_statements_A.md`, `targets/ROLES.md`, `problems/N225-*/problem.tex`,
`paper/nodal-concentration/main.tex` (N087, used as published input), `targets/nodal-concentration/NOTE.md`
and `AUDIT.md`. No other file of `targets/plane-wave-variance/` was opened (only the directory listing was seen).
Literature sources (arXiv TeX, kept in /tmp only): Priya arXiv:2012.10302, Beliaev–McAuley–Muirhead arXiv:2303.07823,
McAuley arXiv:2601.04002; abstracts and landing pages for the other items of §7.

Citation convention: "N087 Lemma 3.1" etc. refers to the numbering of `paper/nodal-concentration/main.tex`
(amsart, counter shared within sections): Lemma 3.1 = local stability, Lemma 4.1 = FK disc count, Lemma 4.2 =
count near m points, Lemma 4.3 = bad cells of a perturbation, Proposition 5.1 = exceptional set, Lemma 6.1 =
concentration, Lemma 6.2 = stability, Lemma 7.1 = two constants, Lemma 7.2 = zeros in a period, Lemma 7.3 =
Cauchy, Lemma 7.4 = local count, Lemma 7.6 = small ball, Lemmas 7.8/7.9 = E_small/E_big, Proposition 7.10 =
multiplicity.

Status: complete (verdicts in §9; finished Mon Dec 21 2026, 00:47 PST). Sections were appended as they were written.

## 0. Plan

1. Plane set-up: the probability space (C(R²) or C^1 with the Fréchet topology), the Cameron–Martin space
   H_CM = {ĥ dσ-transforms of L²(S¹)} = Paley–Wiener functions with spectrum on the unit circle,
   Gaussian isoperimetry in abstract Wiener space form, measurability of N(R).
2. Replacements for the S² facts (MV), (Len), (FK), (Iso), (GC), finite-dimensionality, compactness.
3. W3, W4 (deterministic nodal-length bound replaced by a high-probability grid count / Crofton).
4. W5(a) (deterministic count with W3) and W5(b) (multiplicity via complexified circles + small ball).
5. W6 (exceptional set, Gaussian concentration for local L² amplitude).
6. W1 (stability + isoperimetry), W2 (variance from W1).
7. Exponent without W5(b); what beats R^{7/2}; literature check.

---

## 1. The probability space, the Cameron–Martin space, isoperimetry, measurability
(written Sun Dec 20 2026, 23:55 PST)

Notation. x = (ρ cos ψ, ρ sin ψ); D(x,r) open disc, D̄ closed disc; d(·,·) Euclidean distance; ν = normalized
arc length on S¹; Φ = standard normal distribution function. For u ∈ C(ℝ²): H^{(r)}_u(x) := (∫_{D(x,r)} u²)^{1/2},
H_u := H^{(1)}_u. "Helmholtz function" = real C^∞ function on ℝ² with Δu + u = 0.

### 1.1 A concrete model of F
Index set K = {0} ∪ {(n,κ): n ≥ 1, κ ∈ {c,s}}, order n(k). Put e_0 = J_0(ρ), e_{n,c} = √2 J_n(ρ) cos nψ,
e_{n,s} = √2 J_n(ρ) sin nψ. Writing J_n(ρ) = ρ^n j_n(ρ²) with the entire function
j_n(w) = Σ_{l≥0} (−w/4)^l /(2^n l!(n+l)!), we have e_{n,c} = 2^{-1/2}[(x_1+ix_2)^n + (x_1−ix_2)^n] j_n(x_1²+x_2²) and
similarly for e_{n,s}, so every e_k is (the restriction of) an entire function on ℂ², and for x ∈ ℂ² with
|x_1|,|x_2| ≤ a:

  (B1) |e_k(x)| ≤ √2 a^{n(k)} e^{a²/2} / n(k)!     (|x_1 ± i x_2| ≤ 2a, |x_1²+x_2²| ≤ 2a²).

Each e_k is a Helmholtz function (separation of variables).

(B2) Jacobi–Anger, e^{i r cos θ} = Σ_{n∈ℤ} i^n J_n(r) e^{inθ} (DLMF 10.12.1), and Parseval in θ give, for x,y ∈ ℝ²,
J_0(|x−y|) = ∫ e^{i⟨x−y,ω⟩} dν(ω) = Σ_{n∈ℤ} J_n(ρ)J_n(ρ') e^{in(ψ−ψ')} = Σ_k e_k(x) e_k(y).

Let γ be the standard Gaussian product measure on ℝ^K (coordinates ζ_k), and
Ω_0 := {ζ : sup_k |ζ_k|/(1+n(k)) < ∞}. Ω_0 is Borel, γ(Ω_0) = 1 (Borel–Cantelli), and Ω_0 + ℓ² = Ω_0.
For ζ ∈ Ω_0, by (B1) the series T(ζ) := Σ_k ζ_k e_k converges absolutely and locally uniformly on ℂ²; the sum is
entire on ℂ², real on ℝ², and a Helmholtz function (all derivatives converge locally uniformly). Put T(ζ) := 0 off Ω_0.
Under γ, (T(ζ)(x))_x is centred Gaussian with covariance Σ_k e_k(x)e_k(y) = J_0(|x−y|) by (B2). Hence
F := T(ζ) is the random plane wave (its law on C(ℝ²) is determined by the finite-dimensional distributions).
**Everything below is done on (ℝ^K, γ), and every random variable is a Borel function of ζ.**
Also, for ζ ∈ Ω_0 and complex x = a + iy ∈ ℂ²: E|F(a+iy)|² = Σ_k |e_k(a+iy)|² = J_0(√((2iy)·(2iy))) = I_0(2|y|) ≤ e^{2|y|}
(the identity Σ_k e_k(x)e_k(x') = J_0(√((x−x')·(x−x'))) extends from ℝ⁴ to ℂ⁴ by analytic continuation, both sides
being entire by (B1); take x' = x̄ and note e_k(x̄) = conj e_k(x)).

### 1.2 The Cameron–Martin space
H := T(ℓ²) = {Σ_k h_k e_k : h ∈ ℓ²}, ‖Th‖_H := ‖h‖_{ℓ²}.

**Claim 1.1.** (a) T is injective on ℓ². (b) H is the Cameron–Martin space of the law μ of F on the Fréchet space
C(ℝ²) (topology of locally uniform convergence), with its norm. (c) Herglotz form: H is the set of functions
h_φ(x) = ∫_{S¹} e^{i⟨x,ω⟩} φ(ω) dν(ω), φ ∈ L²(ν), φ(−ω) = conj φ(ω), and ‖h_φ‖_H = ‖φ‖_{L²(ν)}. (d) Translations
h ↦ h(·+x_0) are isometries of H onto H.

*Proof.* (a) For h ∈ ℓ², (1/π)∫_0^{2π} Th(ρe^{iψ}) cos nψ dψ = √2 h_{n,c} J_n(ρ) (n ≥ 1; similarly for sin, and
for n = 0); if Th ≡ 0 then h_{n,κ}J_n(ρ) = 0 for all ρ, so h = 0.
(b) By definition (Bogachev, *Gaussian Measures*, §2.2–§3.2), the CM space of the Radon Gaussian measure μ is
{x ↦ E[F(x)ξ] : ξ ∈ X*_μ} with norm ‖ξ‖_{L²}, where X*_μ is the L²(μ)-closure of the dual of C(ℝ²); the dual consists
of compactly supported signed Radon measures m, and ∫F dm is an L²-limit of Riemann sums Σ c_j F(x_j), so
X*_μ = G := closed span{F(x)} in L²(P). Since F(x) = Σ_k e_k(x)ζ_k in L², G ⊂ closed span{ζ_k}; conversely
ζ_{n,c} = (√2 π J_n(ρ_n))^{-1} ∫_0^{2π} F(ρ_n e^{iψ}) cos nψ dψ for any ρ_n with J_n(ρ_n) ≠ 0, an L²-limit of Riemann sums,
so ζ_k ∈ G. Thus G = {Σ h_k ζ_k : h ∈ ℓ²}, E[F(x) Σ h_k ζ_k] = Th(x), ‖Σ h_kζ_k‖_{L²} = ‖h‖.
(c) By Jacobi–Anger, h_φ(x) = Σ_{n∈ℤ} i^n φ̂(n) J_n(ρ) e^{inψ}, with Σ|φ̂(n)|² = ‖φ‖²; the symmetry of φ is equivalent to
h_φ being real, and regrouping n, −n (J_{−n} = (−1)^n J_n) gives h_φ = Σ_k h_k e_k with Σ h_k² = Σ_n |φ̂(n)|².
(d) h_φ(·+x_0) = h_{φ e^{i⟨x_0,·⟩}}. ∎

**Claim 1.2.** For h ∈ H: (H1) |h(x)| ≤ ‖h‖_H and |∇h(x)| ≤ ‖h‖_H; (H2) (Agmon–Hörmander) there is an absolute C_AH with
∫_{D(x_0,ρ)} h² ≤ C_AH ρ ‖h‖_H² for all x_0 ∈ ℝ², ρ ≥ 1; (H3) h is a Helmholtz function.

*Proof.* (H1), (H3): differentiate under the integral in (c); |e^{i⟨x,ω⟩}| = |ω| = 1 and ∫|φ| dν ≤ ‖φ‖.
(H2) By (d) take x_0 = 0. Let χ ∈ C_c^∞(D(0,1/2)) be even, χ ≥ 0, ∫χ = 1, and w(x) := (∫ χ(ξ) cos⟨x,ξ⟩ dξ)² ≥ 0.
For |x| ≤ π/2 we have |⟨x,ξ⟩| ≤ π/4 on supp χ, so w ≥ 1/2 on D(0,π/2); and w(x) = ∫ (χ∗χ)(η) e^{i⟨x,η⟩} dη with
0 ≤ χ∗χ ∈ C_c(D(0,1)). Put w_ρ(x) := 2w(πx/(2ρ)) ≥ 1_{D(0,ρ)}. Fubini (w is Schwartz, φ ∈ L¹(ν)) gives
∫ |h_φ|² w_ρ = ∫∫ φ(ω) conj φ(ω') k_ρ(ω,ω') dν dν', k_ρ(ω,ω') = 2(2ρ/π)²(2π)² (χ∗χ)(2ρ(ω'−ω)/π) ≥ 0,
which vanishes unless |ω−ω'| ≤ π/(2ρ) and is ≤ 32ρ²‖χ∗χ‖_∞. An arc {ω' : |ω'−ω| ≤ t} has ν-measure ≤ t/2, so
sup_ω ∫ k_ρ(ω,ω') dν(ω') ≤ 32ρ²‖χ∗χ‖_∞ · π/(4ρ) = 8πρ‖χ∗χ‖_∞, and Schur's test (k_ρ symmetric) gives
∫_{D(0,ρ)} h² ≤ ∫ h² w_ρ ≤ C_AH ρ ‖φ‖² with C_AH = 8π‖χ∗χ‖_∞. ∎

(The same estimate, with T² ω_ν(1/T) in place of Cρ, is Priya's Lemma "lemnorm" in arXiv:2012.10302.)

### 1.3 Gaussian isoperimetry and concentration on (ℝ^K, γ)
B := closed unit ball of ℓ², a compact subset of ℝ^K in the product topology (closed in [−1,1]^K).

**Proposition 1.3 (isoperimetry).** For every Borel A ⊂ ℝ^K and r ≥ 0, A + rB contains a compact set of
γ-measure ≥ Φ(Φ^{-1}(γ(A)) + r) − η for every η > 0 (so γ_*(A + rB) ≥ Φ(Φ^{-1}(γ(A)) + r)).

*Proof.* Input: the finite-dimensional Gaussian isoperimetric inequality (Sudakov–Tsirelson 1974, Borell 1975):
for the standard Gaussian γ_d on ℝ^d, a compact A_d ⊂ ℝ^d and the Euclidean ball B_d,
γ_d(A_d + rB_d) ≥ Φ(Φ^{-1}(γ_d(A_d)) + r). Hypotheses: γ_d standard Gaussian, A_d Borel (here compact, so A_d + rB_d
is compact). Now let A be Borel. ℝ^K is Polish, so γ is inner regular: pick compact Kc ⊂ A with γ(Kc) ≥ γ(A) − η.
Let π_d be the projection on the first d coordinates (any enumeration of K), K_d := π_d(Kc) (compact) and
S_d := π_d^{-1}(K_d + rB_d) (closed). (i) S_{d+1} ⊂ S_d: if π_{d+1}x = k' + rb' then π_d x = π_d k' + r π_d b'.
(ii) ∩_d S_d = Kc + rB: if x ∈ ∩S_d, choose k^{(d)} ∈ Kc with |π_d(x − k^{(d)})| ≤ r; a subsequence converges to
k ∈ Kc, and letting d → ∞ along it, |π_{d'}(x − k)| ≤ r for every d', i.e. x − k ∈ rB. (iii) γ(S_d) =
γ_d(K_d + rB_d) ≥ Φ(Φ^{-1}(γ_d(K_d)) + r) ≥ Φ(Φ^{-1}(γ(Kc)) + r), since γ_d(K_d) ≥ γ(Kc). Hence the compact set
Kc + rB ⊂ A + rB has measure lim γ(S_d) ≥ Φ(Φ^{-1}(γ(A) − η) + r). Let η ↓ 0. ∎

(This is the special case of Borell's theorem for Radon Gaussian measures on locally convex spaces,
Bogachev Thm 4.3.3, which Priya quotes in the same setting; the proof above makes the hypotheses explicit.)

**Corollary 1.4 (Iso, plane form).** Let 𝔉, 𝔊 ⊂ ℝ^K be Borel, r > 0, 𝔉 + rB ⊂ 𝔊 and γ(𝔊) < 3/4. Then
γ(𝔉) ≤ 2e^{−r²/4}.

*Proof.* A := 𝔊^c has γ(A) > 1/4. If f = a + rb with f ∈ 𝔉, a ∈ A, b ∈ B then a = f − rb ∈ 𝔉 + rB ⊂ 𝔊: impossible.
So 𝔉 ∩ (A + rB) = ∅ and γ(𝔉) ≤ 1 − Φ(r − q_0), q_0 = Φ^{-1}(3/4) < 0.675, which is ≤ 2e^{−r²/4} (elementary; checked
in N087 §2.3). ∎

Note that 𝔉 + rB is a Minkowski sum, so no "distance not attained" issue arises (N087 needed radius 2τ for that).

**Corollary 1.5 (concentration).** Let Ψ: ℝ^K → [0,∞) be Borel, L > 0, Ψ(ζ+h) ≤ Ψ(ζ) + L‖h‖ for ζ ∈ Ω_0, h ∈ ℓ².
Let M_* := √2 (EΨ²)^{1/2}. Then γ{Ψ > M_* + t} ≤ e^{−t²/(2L²)} for t ≥ 0.

*Proof.* γ{Ψ ≤ M_*} ≥ 1/2 by Markov. A := {Ψ ≤ M_*} ∩ Ω_0 satisfies A + (t/L)B ⊂ {Ψ ≤ M_* + t}, so by Prop. 1.3
γ{Ψ ≤ M_* + t} ≥ Φ(t/L), and 1 − Φ(s) ≤ e^{−s²/2}. ∎

### 1.4 Regularity, locality, measurability of N(R)
For continuous u: ℝ² → ℝ let N(u;R) ∈ {0,1,...,∞} be the number of components of Z(u) contained in D(R).
(F(c), ∇F(c)) is Gaussian with F(c) ~ N(0,1) independent of ∇F(c) ~ N(0, I/2) (J_0(r) = 1 − r²/4 + O(r⁴)), so

  (SV) P(|F(c)| ≤ a) ≤ a,  P(|∇F(c)| ≤ b) = 1 − e^{−b²} ≤ b²   (|∇F(c)|² ~ Exp(1)).

**Lemma 1.6 (no singular zeros).** A.s. there is no x ∈ ℝ² with F(x) = 0 = |∇F(x)|.
*Proof.* Fix a, M ≥ 1 and the event 𝒜_M = {‖F‖_{C²(D̄(a+1))} ≤ M}. Cover D̄(a) by ≤ (2aN+2)² squares of side 1/N.
If a singular zero lies in a square with centre c, then on 𝒜_M: |F(c)| ≤ M/N², |∇F(c)| ≤ M/N. By (SV) and
independence, P(𝒜_M ∩ {singular zero in D̄(a)}) ≤ (2aN+2)² M³ N^{−4} → 0 (N → ∞). Let M, a → ∞. ∎

**Lemma 1.7 (locality).** For continuous u, N(u;R) is the number of components of the compact set
Z(u) ∩ D̄(R+1) that are contained in D(R); in particular it depends only on u|_{D̄(R+1)}.
*Proof.* A component of Z(u) contained in D(R) is a connected subset of Z(u)∩D̄(R+1), hence a component of it.
Conversely let Γ' ⊂ D(R) be a component of the compact set Y = Z(u)∩D̄(R+1). In a compact Hausdorff space components
are intersections of clopen sets; since Y ∩ {|x| ≥ R+1/2} is compact and disjoint from Γ', there is a clopen V ⊂ Y
with Γ' ⊂ V ⊂ D(R+1/2). Then V is compact and open in Z(u) (V = Y ∩ W ∩ D(R+1/2) for an open W), so V contains the
component of Z(u) through Γ', which is therefore Γ'. ∎

**Lemma 1.8 (flow box; plane form of N087 Lemma 3.1).** Let u ∈ C²(ℝ²), g ∈ C(ℝ²), μ,ν > 0, and Γ a *compact*
component of Z(u). Put W_Γ = {x : d(x,Γ) < μ/ν} and assume (a) every x ∈ W_Γ has |u(x)| > μ or |∇u(x)| > ν;
(b) sup_{W_Γ}|g| < μ. Let A_Γ be the component of {|u| < μ} containing Γ. Then A_Γ ⊂ W_Γ, A_Γ contains a
component of Z(u+g), and every component of Z(u+g) meeting A_Γ lies in A_Γ. If Γ' ≠ Γ is another compact component
satisfying (a), then A_Γ ∩ A_{Γ'} = ∅.
*Proof.* N087's proof of Lemma 3.1 applies verbatim: it is local, uses only that X = ∇u/|∇u|² is C¹ on
V = W_Γ∩{|u|<μ} (unique integral curves), completeness of the ambient space (Step 1), and compactness of Γ (Step 2,
which also shows A_Γ = Ψ(Γ×(−μ,μ)) ⊂ V ⊂ W_Γ). Disjointness uses only (a): A_Γ = A_{Γ'} would give
Γ = A_Γ ∩ Z(u) = Γ'. ∎

**Lemma 1.9 (lower semicontinuity and measurability).** Let K_R = D̄(R+1).
(i) If u ∈ C²(ℝ²) has no singular zero in K_R, then N(u;R) < ∞ and there is μ(u) > 0 with N(v;R) ≥ N(u;R)
for every continuous v with sup_{K_R}|v−u| < μ(u).
(ii) Ω_reg := {ζ ∈ Ω_0 : T(ζ) has no singular zero in K_R} is Borel with γ(Ω_reg) = 1, and ζ ↦ N(T(ζ);R) is Borel
on Ω_reg. So N(R) is a random variable (put N := 0 off Ω_reg).
*Proof.* (i) If infinitely many components Γ_j ⊂ D(R) existed, points x_j ∈ Γ_j would accumulate at some
x ∈ Z(u) ∩ D̄(R); since ∇u(x) ≠ 0, near x the set Z(u) is one arc, so Γ_j ∋ x_j would coincide for large j.
Let μ_0 := min_{K_R} max(|u|,|∇u|) > 0, d_0 := min_j d(Γ_j, ∂D(R)) > 0, ν := μ_0/2, μ := min(μ_0/2, νd_0/2).
Lemma 1.8 with g = v − u applies to each Γ_j (W_{Γ_j} ⊂ D(R)) and gives pairwise distinct components of Z(v)
inside D(R).
(ii) Θ: ζ ↦ T(ζ)|_{K_R} is Borel from Ω_0 into C¹(K_R) (pointwise limit of continuous partial sums), the singular
set is closed in C¹(K_R), so Ω_reg is Borel; γ(Ω_reg) = 1 by Lemma 1.6. For j ∈ ℕ let
U_j := ∪{ {w ∈ C(K_R): ‖w − T(ζ')‖_{K_R} < μ(T(ζ'))} : ζ' ∈ Ω_reg, N(T(ζ');R) ≥ j } (open in C(K_R)).
By (i), {ζ ∈ Ω_reg : N(T(ζ);R) ≥ j} = Ω_reg ∩ Θ^{-1}(U_j), a Borel set. ∎

### 1.5 Deterministic tools in the plane
**(MV) Helmholtz mean-value inequality.** There is an absolute C_0 with |u(x)| + |∇u(x)| + ‖∇²u(x)‖ ≤ C_0 H_u(x)
for every Helmholtz function u and x ∈ ℝ².
*Proof.* The circular mean M(r) = (2π)^{-1}∫u(x+re^{iψ})dψ satisfies M'' + M'/r + M = 0, M(0) = u(x), M bounded,
so M(r) = u(x)J_0(r). Let w(y) = c_w β(|y|²) with 0 ≤ β ∈ C_c^∞([0,1)), β = 1 on [0,1/4], and c_w chosen so that
2π c_w ∫_0^1 β(r²) J_0(r) r dr = 1 (possible: J_0 > 0 on [0,1]). Then u(x') = ∫ u(y) w(y−x') dy for all x', and
∂^α u(x) = (−1)^{|α|} ∫ u(y)(∂^α w)(y − x) dy, so |∂^α u(x)| ≤ ‖∂^α w‖_{L²} H_u(x). ∎
On S² this is N087 (MV); in the plane the constant is exact and translation invariant.

**Cells.** {z_i}_{i∈I} maximal 1-separated in D̄(R+40), D_i = D̄(z_i,1). The D_i cover D̄(R+40); the discs
D(z_i,1/2) are disjoint, so M(r) := sup_x #{i : |x−z_i| < r} ≤ (2r+1)² and |I| ≤ 4(R+40.5)² ≤ C_I R² (R ≥ 1).
For every u: Σ_i H^{(r)}_u(z_i)² ≤ M(r) ∫_{D(R+40+r)} u². For u = Th ∈ H, by (H2):

  (Σ) Σ_i H^{(r)}_{Th}(z_i)² ≤ M(r) C_AH (R+40+r) ‖h‖² ≤ C_r R ‖h‖²   (R ≥ 1).

**Lemma 1.10 (bad cells of a perturbation; plane form of N087 Lemma 4.3).** For h ∈ ℓ² and α > 0,
#{i : max_{D_i}|Th| ≥ α} ≤ C_0² M(2) C_AH (R+42) ‖h‖²/α² ≤ C_g R‖h‖²/α².
*Proof.* |Th(y)| ≤ C_0 H_{Th}(y) ≤ C_0 H^{(2)}_{Th}(z_i) for y ∈ D_i, then (Σ). ∎

---

## 2. Faber–Krahn counting, W3 (grid zeros), W4 (boundary layer), W5(a)
(written Sun Dec 20 2026, 23:58 PST)

### 2.1 Faber–Krahn and counting by area
**Lemma 2.1 (FK in the plane).** If u is a Helmholtz function and Ω a bounded component of {u ≠ 0}, then
|Ω| ≥ π j_{0,1}² (j_{0,1} ≈ 2.405, π j_{0,1}² ≈ 18.17).
*Proof.* ∂Ω ⊂ Z(u) (Ω is a component of an open set). u_t := sign(u)(|u| − t)_+ restricted to Ω is Lipschitz with
compact support in Ω, hence in H¹_0(Ω), and u_t → u|_Ω in H¹(Ω) as t ↓ 0; so u|_Ω ∈ H¹_0(Ω). Green's formula gives
∫∇u·∇φ = ∫uφ for φ ∈ C_c^∞(Ω), hence for φ ∈ H¹_0(Ω); with φ = u, λ_1(Ω) ≤ 1. Faber–Krahn for bounded open sets
(Faber 1923, Krahn 1925; Pólya–Szegő 1951; Henrot, *Extremum problems for eigenvalues*, Thm 3.2.1):
λ_1(Ω) ≥ π j_{0,1}²/|Ω|. ∎

**Lemma 2.2 (counting by area).** Let u be a Helmholtz function, G ⊂ ℝ² Borel, and 𝒞 a family of compact components
Γ of Z(u) with ∇u ≠ 0 on Γ and conv(Γ) ⊂ G. Then #𝒞 ≤ |G|/(π j_{0,1}²).
*Proof.* Each Γ ∈ 𝒞 is a C¹ Jordan curve; let I(Γ), O(Γ) be its bounded and unbounded complementary components.
ℝ²∖conv Γ is connected, unbounded and misses Γ, so I(Γ) ⊂ conv Γ ⊂ G. As in Lemma 1.8 (flow of ∇u/|∇u|²), a thin
neighbourhood U_Γ of Γ satisfies U_Γ ∩ Z(u) = Γ and U_Γ∖Γ has two connected sides; since every point of Γ is a
boundary point of I(Γ), one side lies in I(Γ). Let Ω(Γ) be the nodal domain containing it; it is connected, misses Γ
and meets I(Γ), so Ω(Γ) ⊂ I(Γ) ⊂ G, it is bounded, and Γ ⊂ closure Ω(Γ). Injectivity: if Ω(Γ_1) = Ω(Γ_2) = Ω with
Γ_1 ≠ Γ_2, then Γ_2 ⊂ Ω̄ ⊂ I(Γ_1) ∪ Γ_1, so Γ_2 ⊂ I(Γ_1); the connected unbounded set O(Γ_1) ∪ Γ_1 misses Γ_2, so it lies
in O(Γ_2), whence Γ_1 ⊂ O(Γ_2), contradicting Γ_1 ⊂ Ω̄ ⊂ I(Γ_2) ∪ Γ_2. The Ω(Γ) are disjoint subsets of G of area
≥ π j_{0,1}² (Lemma 2.1). ∎

(On S² this is N087 Lemma 4.1, which used the connectedness of S²∖D; in the plane the convex hull does the job, and
no disc structure is needed — this is what makes the boundary-layer count W4 possible.)

**Corollary 2.3.** If the Helmholtz function u has no singular zero in D̄(R+1), then (a) N(u;R) ≤ R²/j_{0,1}²;
(b) for every z and t > 0, at most t²/j_{0,1}² of the components of Z(u) contained in D(R) are contained in D(z,t).

### 2.2 W3: zeros on the grid lines
Let Z_grid(u;R) be the number of zeros of u on the segments {x_1 = k} ∩ D(R) and {x_2 = k} ∩ D(R), k ∈ ℤ, |k| < R
(a zero on two segments is counted twice; this only helps). Let M_k^{(1)} := max_{t∈ℂ, |t| ≤ eR}|F(k,t)| and
M_k^{(2)} := max_{|t| ≤ eR}|F(t,k)| (complexified field of §1.1), and

  G_R := ∩_{|k|<R} { |F(k,0)| > e^{−2R}, |F(0,k)| > e^{−2R}, M_k^{(1)} ≤ e^{4R}, M_k^{(2)} ≤ e^{4R} }   (a Borel event).

**Proposition 2.4 (W3).** On G_R, Z_grid(F;R) ≤ 36R² (R ≥ 1). There is an absolute R_0 with P(G_R^c) ≤ e^{−R} for
R ≥ R_0. Hence **W3 is VALID** (C = 36).
*Proof.* Fix k and g(t) := F(k,t), an entire function of t ∈ ℂ. Jensen's formula on |t| ≤ eR gives, with n(s) the
number of zeros in |t| ≤ s, n(R) ≤ ∫_R^{eR} n(s) ds/s ≤ log(M_k^{(1)}/|g(0)|) ≤ 6R on G_R. The zeros of F on
{x_1 = k} ∩ D(R) are real zeros of g in (−R,R). There are ≤ 2R+1 values of k and two directions:
Z_grid ≤ 2(2R+1)·6R ≤ 36R².
Probability: P(|F(k,0)| ≤ e^{−2R}) ≤ e^{−2R} by (SV). |g|² is subharmonic, so M_k^{(1)2} ≤ π^{-1} ∫_{|s| < eR+1}|g(s)|² dA(s),
and E|g(s)|² = I_0(2|Im s|) ≤ e^{2(eR+1)} (§1.1). Thus E M_k^{(1)2} ≤ (eR+1)² e^{2eR+2} and
P(M_k^{(1)} > e^{4R}) ≤ (eR+1)² e² e^{(2e−8)R} ≤ e^{−2R} for R ≥ R_0 (2e − 8 < −2.5). The same holds for the
horizontal lines. A union bound over ≤ 4(2R+1) events: P(G_R^c) ≤ 4(2R+1)e^{−2R} ≤ e^{−R} for R ≥ R_0. ∎

Expected value, for comparison: by Rice's formula F restricted to a line has (1/π)(1/2)^{1/2} ≈ 0.225 zeros per unit
length, and the grid inside D(R) has length ≈ 2πR², so E Z_grid ≈ 1.41 R² (numerics in §8).

**Lemma 2.5 (large components; the plane replacement of (Len)).** If u is a Helmholtz function with no singular zero
in D̄(R+1) and s ≥ √2, then #{Γ ⊂ D(R) component of Z(u) : diam Γ ≥ s} ≤ Z_grid(u;R)/⌊s/√2⌋.
*Proof.* If diam Γ = d, one coordinate projection of the compact connected set Γ ⊂ D(R) is an interval of length
≥ d/√2 contained in (−R,R); it contains ≥ ⌊d/√2⌋ integers k, |k| < R, and Γ meets each line {x_j = k} inside D(R),
at zeros of u. Distinct components are disjoint. ∎

### 2.3 W4 and W5(a)
**Proposition 2.6 (W4).** For R ≥ R_0 (R_0 ≥ 8), on G_R ∩ Ω_reg (no singular zero in D̄(R+1)):
N(R) − N(R−1) ≤ C_4 R^{3/2}. Hence P(N(R) − N(R−1) > C_4R^{3/2}) ≤ e^{−R}: **W4 is VALID.**
*Proof.* N(R) − N(R−1) counts the components Γ ⊂ D(R) with a point p, |p| ≥ R−1. Let s = √R. Those with diam ≥ s
number ≤ 36R²/⌊√(R/2)⌋ (Lemma 2.5). Those with diam < s satisfy conv Γ ⊂ D(R) ∩ D̄(p,s) ⊂ A_s := {R−1−s ≤ |x| < R},
|A_s| ≤ 2πR(1+s), so by Lemma 2.2 they number ≤ 2R(1+s)/j_{0,1}². Total ≤ C_4R^{3/2}. ∎

**Proposition 2.7 (W5(a)).** For R ≥ R_0, on G_R ∩ Ω_reg, simultaneously for every finite P ⊂ ℝ² with #P = m ≥ 1:
#{Γ ⊂ D(R) : d(Γ,P) < 2} ≤ C_5 m^{1/3} R^{4/3}. Hence **W5(a) is VALID** (probability ≥ 1 − e^{−R}).
*Proof.* If m ≥ R²/27, the count is ≤ N(R) ≤ R²/j_{0,1}² ≤ 3m^{1/3}R^{4/3}/j_{0,1}² (Cor. 2.3). Otherwise
s := (R²/m)^{1/3} ≥ 3. Components of diameter ≥ s: ≤ 36R²/⌊s/√2⌋ ≤ 36R²/(0.37 s) ≤ 98 m^{1/3}R^{4/3} (Lemma 2.5,
s/√2 − 1 ≥ 0.37s). A component of diameter < s at distance < 2 from z ∈ P lies in D(z, s+2), so its convex hull does;
Cor. 2.3(b) gives ≤ (s+2)²/j_{0,1}² ≤ (25/9)s²/j_{0,1}² per point, in total ≤ (25/9) m s²/j_{0,1}² = (25/9)m^{1/3}R^{4/3}/j_{0,1}². ∎

This is the plane form of N087 Lemma 4.2 (there the deterministic nodal-length bound C_1 n is used);
here the length bound is replaced by the grid count, which is random but fails only with probability e^{−R}.

---

## 3. Local multiplicity: W5(b)
(written Mon Dec 21 2026, 00:05 PST)

Notation. Ω_ns := {ζ ∈ Ω_0 : T(ζ) has no singular zero in ℝ²} = ∩_{a∈ℕ}{no singular zero in D̄(a)} is Borel (each
set is the preimage of an open subset of C¹(D̄(a)) under the Borel map Θ_a of Lemma 1.9(ii)) and γ(Ω_ns) = 1 (Lemma 1.6);
Ω_ns ⊂ Ω_reg. For a Helmholtz u and z ∈ ℝ²: Ann(z) := {x : 2 ≤ |x − z| ≤ 3},
K_0(u;z) := #{Γ component of Z(u) : d(Γ,z) < 2}, s_A(u;z) := max_{Ann(z)}|u|.

### 3.1 The complexified circle
**Lemma 3.1.** Let ζ ∈ Ω_0, u = Tζ with entire extension u^ℂ to ℂ² (§1.1), z ∈ ℝ², r ∈ [2,3]. For φ ∈ ℂ put
χ(φ) := z + r(cos φ, sin φ) ∈ ℂ² and g(φ) := u^ℂ(χ(φ)). Then g is entire, 2π-periodic, g(t) = u(z + r(cos t, sin t))
for real t, and with β = 3/2, κ = 57/2, q = 9e sinh β/(2κ) ≈ 0.9139 < 1, C_M := e^κ/(1 − q):

  sup_{|Im φ| ≤ β} |g(φ)| ≤ C_M sup_{D̄(z,36)} |u|.

*Proof.* For φ = t + iy: cos φ = cos t cosh y − i sin t sinh y, sin φ = sin t cosh y + i cos t sinh y, so χ(φ) = X + iY
with X = z + r cosh y (cos t, sin t), Y = r sinh y (−sin t, cos t); |Y| ≤ 3 sinh β, |X − z| ≤ 3 cosh β. If Y = 0,
g(φ) = u(X). Otherwise let e = Y/|Y| ∈ S¹. w ↦ u^ℂ(X + we) is entire on ℂ with Taylor coefficients ∂_e^k u(X)/k!, so
g(φ) = Σ_k (i|Y|)^k ∂_e^k u(X)/k!. The function P(x,x_3) := u(x)e^{x_3} is harmonic on ℝ³ (Δ_3P = (Δu + u)e^{x_3}).
Cauchy estimate (N087 Lemma 7.3, elementary: mean value property for ∂_eP on a ball, divergence theorem,
∫_{∂B(x,t)}|e·ν| dS = 2πt², iterated k times with radius t/k): |∂_e^k P(x)| ≤ (3k/(2t))^k max_{B̄(x,t)}|P|. With
x = (X,0), t = κ, ∂_e^k P(X,0) = ∂_e^k u(X) (e horizontal), max_{B̄((X,0),κ)}|P| ≤ e^κ max_{D̄(X,κ)}|u| and k^k/k! ≤ e^k:
|g(φ)| ≤ e^κ max_{D̄(X,κ)}|u| Σ_k (3e|Y|/(2κ))^k ≤ C_M max_{D̄(X,κ)}|u|. Finally D̄(X,κ) ⊂ D̄(z, 3cosh(3/2) + 28.5) and
3 cosh(3/2) + 28.5 ≈ 35.56 < 36. ∎

This replaces N087 (Hom) + Step 3 of Lemma 7.4: there the homogeneous harmonic polynomial P_u on ℝ³ and the factor
|p'|^n ≤ e^{κ+...} play the roles of u e^{x_3} and e^κ; the numbers β, κ, q, the radius 36 coincide. (The same bound can be
obtained from the Fourier–Bessel expansion: on the complexified circle (x_1 − z_1)² + (x_2 − z_2)² = r² stays fixed and
e_{n,c} ∘ χ = √2 J_n(r) cos nφ, so g is the analytic continuation of the Fourier series of u on the circle.)

### 3.2 Counting lines near a point
**Lemma 3.2 (plane form of N087 Lemma 7.4).** Let ζ ∈ Ω_ns, u = Tζ, z ∈ ℝ², r ∈ [2,3] with m_r := max_{∂D(z,r)}|u| > 0.
With C_J the constant of N087 Lemma 7.2 for β = 3/2, ℓ = π/9, p = 4 (C_J ≈ 1.053·10⁴) and C_B := 9/j_{0,1}² + C_J log C_M:

  K_0(u;z) ≤ C_B + C_J log( sup_{D̄(z,36)}|u| / m_r ).

Moreover s_A(u;z) > 0 and K_0(u;z) ≤ C_B + C_J log(sup_{D̄(z,36)}|u| / s_A(u;z)).
*Proof.* A component Γ with d(Γ,z) < 2 ≤ r meets D(z,r). Either Γ ⊂ D(z,r) (type (a)) or, Γ being connected with
points at distance < r and ≥ r from z, Γ meets ∂D(z,r) (type (b)); unbounded components are of type (b).
Type (a): Γ is compact, ∇u ≠ 0 on Γ, conv Γ ⊂ D(z,r): at most r²/j_{0,1}² ≤ 9/j_{0,1}² of them (Lemma 2.2).
Type (b): with g of Lemma 3.1, μ := max_ℝ|g| = m_r > 0 is attained at some φ_0 ∈ ℝ, g ≢ 0, and M_s := sup_{S_β}|g| < ∞
(periodic and continuous). Distinct type-(b) components are disjoint and each contains χ(φ) for some
φ ∈ [φ_0 − π, φ_0 + π) with g(φ) = 0. N087 Lemma 7.2 (one-variable complex analysis: two-constants lemma 7.1 in a strip
via the harmonic measure of a segment + Phragmén–Lindelöf, then Jensen on discs of radius β centred on the real
axis; I re-checked both proofs, they use nothing about S²) gives at most C_J log(M_s/μ) such zeros; Lemma 3.1 gives
M_s ≤ C_M sup_{D̄(z,36)}|u|. Second claim: s_A(u;z) = |u(x*)| with r* = |x* − z| ∈ [2,3], m_{r*} = s_A; if s_A = 0 then u
vanishes on an open set, so u ≡ 0 (analyticity) and every zero is singular, impossible for ζ ∈ Ω_ns. ∎

### 3.3 Small-ball estimate with the exact covariance
**Lemma 3.3 (plane form of N087 Lemma 7.6).** For every m ≥ 1, z ∈ ℝ² and η > 0: P(s_A(F;z) ≤ η) ≤ C_m η^m, with
C_m := 2^m (2π)^{−m/2} (det Σ_m)^{−1/2}, Σ_m := (J_0(|w_j − w_k|))_{j,k=1}^m, w_j := (5/2)e^{2πij/m}.
*Proof.* x_j := z + w_j ∈ Ann(z). By stationarity (F(x_1),…,F(x_m)) is centred Gaussian with covariance exactly Σ_m
(no Mehler–Heine limit and no threshold n_m are needed). Σ_m is positive definite: by J_0(|w|) = (2π)^{-1}∫e^{i⟨w,ω(φ)⟩}dφ,
Jacobi–Anger and Parseval, Σ_{j,k} c_j c̄_k J_0(|w_j − w_k|) = Σ_{l∈ℤ} J_l(5/2)² |Σ_j c_j e^{−ilψ_j}|², ψ_j = 2πj/m;
J_l(5/2) > 0 for l ≥ 1 (alternating series with decreasing terms, ratio ≤ 25/32), so vanishing forces
Σ_j c_j ζ_j^l = 0 (l = 1..m, ζ_j = e^{−iψ_j} distinct, nonzero), hence c = 0 (Vandermonde). The density of the vector is
≤ (2π)^{−m/2}(det Σ_m)^{−1/2}, and {s_A ≤ η} ⊂ {max_j |F(x_j)| ≤ η}. ∎

### 3.4 Two rare events
Recall |I| ≤ C_I R², M(r) ≤ (2r+1)², (Σ) and (MV) from §1.5.

**Lemma 3.4 (E_small).** For θ' ∈ (0,1] let η = η(θ') := ½(θ'/(4C_I C_m))^{1/m} and
𝔈_small(θ') := {ζ ∈ Ω_0 : #{i ∈ I : s_A(Tζ; z_i) ≤ η} ≥ θ'R²}. Then 𝔈_small is Borel and, with
C_s := 45 C_0² M(4) C_AH, γ(𝔈_small(θ')) ≤ 2 exp(−θ'η²R/(8C_s)) for R ≥ 1.
*Proof.* Borel: s_A(Tζ;z_i) is a continuous function of Tζ|_{D̄(R+43)}. Let U := {ζ ∈ Ω_0 : #{i : s_A(Tζ;z_i) ≤ 2η} ≥ θ'R²/2}.
By Lemma 3.3, E#{i : s_A(F;z_i) ≤ 2η} ≤ C_I R² C_m (2η)^m = θ'R²/4, so γ(U) ≤ ½ (Markov). Let ζ ∈ 𝔈_small, h ∈ ℓ²,
‖h‖ ≤ τ_s, τ_s² := θ'η²R/(2C_s). For y ∈ D̄(z_i,3): |Th(y)| ≤ C_0 H_{Th}(y) ≤ C_0 H^{(4)}_{Th}(z_i), so by (Σ) (r = 4,
R + 44 ≤ 45R) #{i : max_{D̄(z_i,3)}|Th| ≥ η} ≤ C_s R τ_s²/η² = θ'R²/2. The other ≥ θ'R²/2 indices with
s_A(Tζ;z_i) ≤ η have s_A(T(ζ+h);z_i) < 2η. Hence 𝔈_small + τ_s B ⊂ U, and Cor. 1.4 gives γ(𝔈_small) ≤ 2e^{−τ_s²/4}. ∎

**Lemma 3.5 (E_big).** Let L_H := (38 C_AH)^{1/2}, M_H := √2·38√π, L_Ψ² := 80π·38² C_AH, K_* := max(2M_H, 1008 L_H),
K_3(θ') := K_* + 4L_H (log(1/θ'))^{1/2}, B_big(u) := {i : sup_{D̄(z_i,36)}|u| ≥ C_0K_3(θ')} and
𝔈_big(θ') := {ζ ∈ Ω_0 : #B_big(Tζ) ≥ θ'R²}. Then γ(𝔈_big(θ')) ≤ exp(−c_b θ'R) for R ≥ 1, c_b := πK_*²/(288 L_Ψ²).
*Proof.* Write K = K_3(θ'), H_x(ζ) := H^{(38)}_{Tζ}(x). For fixed x: E H_x² = π·38², and by Minkowski and (H2) (ρ = 38)
|H_x(ζ+h) − H_x(ζ)| ≤ H^{(38)}_{Th}(x) ≤ L_H‖h‖; Cor. 1.5 gives P(H_x > M_H + t) ≤ e^{−t²/(2L_H²)}. With
a := K/2 − M_H ≥ 2L_H(log(1/θ'))^{1/2}:
E(H_x − K/2)_+² = ∫_0^∞ 2s P(H_x > K/2 + s) ds ≤ ∫_0^∞ 2s e^{−(a+s)²/(2L_H²)} ds ≤ 2L_H² e^{−a²/(2L_H²)} ≤ 2L_H² θ'².
Let Ψ(ζ) := (∫_{D(R+41)} (H_x(ζ) − K/2)_+² dx)^{1/2} ((ζ,x) ↦ H_x(ζ) is jointly Borel). By |a_+ − b_+| ≤ |a − b|, Minkowski,
Fubini and (H2): |Ψ(ζ+h) − Ψ(ζ)| ≤ (π·38² ∫_{D(R+79)}(Th)²)^{1/2} ≤ L_Ψ R^{1/2}‖h‖. By stationarity
EΨ² ≤ π(R+41)²·2L_H²θ'² ≤ 2π·42² L_H² θ'² R², so M_Ψ := √2(EΨ²)^{1/2} ≤ 2√π·42 L_H θ' R.
If ζ ∈ 𝔈_big and i ∈ B_big(Tζ), some y ∈ D̄(z_i,36) has H_{Tζ}(y) ≥ K by (MV), hence H_x ≥ K on D(z_i,1) (D(y,1) ⊂ D(x,38)).
These discs lie in D(R+41) and overlap at most M(1) ≤ 9 times, so Ψ(ζ)² ≥ (K²/4)·π·θ'R²/9, Ψ(ζ) ≥ K R (πθ')^{1/2}/6.
Since K ≥ 1008 L_H ≥ 1008 L_H θ'^{1/2}, this is ≥ M_Ψ + t with t := K R (πθ')^{1/2}/12. Cor. 1.5 (Lipschitz constant
L_Ψ R^{1/2}): γ(𝔈_big) ≤ exp(−t²/(2L_Ψ²R)) = exp(−πK²θ'R/(288L_Ψ²)) ≤ exp(−c_bθ'R). ∎

Note K_3(θ³) ≤ C√(log(e/θ)).

### 3.5 The multiplicity bound
**Proposition 3.6 (W5(b)).** Let m ≥ 1, θ ∈ (0,1/2], R ≥ R_0 (R_0 of Prop. 2.4), η := η(θ³) (Lemma 3.4), and
𝔈_ML(θ) := 𝔈_small(θ³) ∪ 𝔈_big(θ³) ∪ G_R^c ∪ (ℝ^K ∖ Ω_ns). Then
(i) γ(𝔈_ML(θ)) ≤ 2exp(−θ³η²R/(8C_s)) + exp(−c_bθ³R) + e^{−R} ≤ 4exp(−c_m θ^{3+6/m} R), with
    c_m := min(1, c_b, (4C_I C_m)^{−2/m}/(32C_s));
(ii) for ζ ∉ 𝔈_ML(θ), u = Tζ, and every S ⊂ I with |S| ≤ θR²:
    #{Γ ⊂ D(R) component of Z(u) : d(Γ, z_i) < 2 for some i ∈ S} ≤ C^{ML}_m θ log(e/θ) R²,
with C^{ML}_m depending only on m. Hence **W5(b) is VALID** (prefactor 4).
*Proof.* (i) θ³η² = θ^{3+6/m}(4C_I C_m)^{−2/m}/4; Lemmas 3.4, 3.5 and Prop. 2.4; θ^{3+6/m} ≤ θ³ ≤ 1.
(ii) Bad := {i : s_A(u;z_i) ≤ η} ∪ B_big(u); |Bad| < 2θ³R². For i ∈ S ∖ Bad: s_A(u;z_i) > η and
sup_{D̄(z_i,36)}|u| < C_0K_3(θ³), so Lemma 3.2 gives K_0(u;z_i) ≤ k_* := C_B + C_J log(C_0K_3(θ³)/η). Since
log(C_0K_3(θ³)) ≤ C + log(e/θ) and log(1/η) = log 2 + m^{-1}log(4C_I C_m) + (3/m)log(1/θ), k_* ≤ C''_m log(e/θ).
So ≤ k_* θR² components come within 2 of {z_i}_{i∈S∖Bad}. For the at most 2θ³R² points {z_i}_{i∈S∩Bad}, Prop. 2.7
(valid on G_R ∩ Ω_ns for all finite P at once) gives ≤ C_5(2θ³R²)^{1/3}R^{4/3} = 2^{1/3}C_5 θR².
C^{ML}_m := C''_m + 2^{1/3}C_5. ∎

Remarks. (1) In N087 the event E_ML carried the threshold n ≥ max(100, n_m) from Mehler–Heine; here there is none, and
the only threshold is R_0 from W3/W5(a). (2) The isoperimetric step for E_small is where the infinite dimension enters:
it uses Cor. 1.4 on (ℝ^K, γ) with the Cameron–Martin ball, and the L² control of a CM perturbation on R² cells costs
only a factor R (Agmon–Hörmander (H2)), which is what makes the exponent linear in R.

---

## 4. The exceptional set: W6
(written Mon Dec 21 2026, 00:06 PST)

For α > 0, δ ∈ (0,1/2]: 𝔈_nd(α,δ) := {ζ ∈ Ω_0 : #{i ∈ I : D_i contains an α-critical point of Tζ} ≥ δR²}. It is Borel:
"D_i contains an α-critical point of w" is a closed condition on w ∈ C¹(D_i) (D_i compact), and ζ ↦ Tζ|_{D_i} ∈ C¹(D_i)
is Borel on Ω_0.

Constants (all absolute; L_2 := (2C_AH)^{1/2} and M_2 := √2(4π)^{1/2} are the Lipschitz constant and the "√2·L²-mean" of
H^{(2)}_F(x), by (H2) with ρ = 2 and E H^{(2)}_F(x)² = 4π; L_A² := 184π C_AH):
  c_2 := 1/M(9) (M(9) ≤ 361), δ' := c_2δ/4, K_** := max(8, 2M_2, 352 L_2), K_2 := K_** + 4L_2 (log(e/δ'))^{1/2},
  K := C_0K_2, c_3 := c_2/(2·43²), λ := (c_3δ/(18K))^{1/2}, s_0 := λ/K, α_*(δ) := η := λ²/(6K) = c_3δ/(108K²),
  η_0 := η/C_0, τ² := c_2 δ η_0² R/(176 C_AH).
Since K_2² ≤ C log(e/δ): α_*(δ) ≥ c_4 δ/log(e/δ) and τ² ≥ c_4' δ³R/log²(e/δ).

**Proposition 4.1 (W6).** For R ≥ 1, δ ∈ (0,1/2] and 0 < α ≤ α_*(δ):
γ(𝔈_nd(α,δ)) ≤ 2e^{−τ²/4} + e^{−c_A δR} ≤ 3 exp(−c_5 δ³R/log²(e/δ)), with c_A := πK_**²c_2/(128L_A²).
Hence **W6 is VALID** (with c = c_4, and for all R ≥ 1).

*Proof.* Step 1 (the local amplitude is rarely large on many separated points). k_0 := ⌈δ'R²⌉ and
𝔈_A := {ζ ∈ Ω_0 : ∃ y_1..y_{k_0} ∈ D̄(R+42), pairwise ≥ 2 apart, H_{Tζ}(y_j) ≥ K_2}. 𝔈_A is Borel (the set of
w ∈ C(D̄(R+43)) admitting such points is closed, by compactness of D̄(R+42)^{k_0}). Let
Ψ_A(ζ) := (∫_{D(R+43)} (H^{(2)}_{Tζ}(x) − K_2/2)_+² dx)^{1/2}; as in Lemma 3.5, Ψ_A is L_A R^{1/2}-Lipschitz along ℓ²
(∫_{D(R+43)} H^{(2)}_{Th}(x)²dx ≤ 4π C_AH(R+45)‖h‖² ≤ L_A² R‖h‖²). On 𝔈_A, H^{(2)}_{Tζ} ≥ K_2 on the disjoint discs
D(y_j,1) ⊂ D(R+43), so Ψ_A ≥ K_2 R(πδ')^{1/2}/2. As in Lemma 3.5 (Cor. 1.5 for H^{(2)}_F(x), a := K_2/2 − M_2 ≥
2L_2(log(e/δ'))^{1/2}), E(H^{(2)}_F(x) − K_2/2)_+² ≤ 2L_2²δ'², so √2(EΨ_A²)^{1/2} ≤ 2√π·44 L_2 δ' R ≤ K_2R(πδ')^{1/2}/4
(K_2 ≥ 352L_2). Cor. 1.5 with t = K_2R(πδ')^{1/2}/4 gives γ(𝔈_A) ≤ exp(−πK_2²δ'R/(32L_A²)) ≤ e^{−c_AδR}.

Step 2 (separated α-critical points). Let ζ ∈ 𝔈_nd(α,δ) ∖ 𝔈_A, u = Tζ. Select bad cells greedily, discarding after each
choice the ≤ M(9) bad cells with centres at distance < 9: this gives k ≥ c_2δR² bad cells with centres pairwise ≥ 9
apart and α-critical points x_1..x_k ∈ D̄(R+41), pairwise ≥ 7 apart. J_1 := {j : max_{D̄(x_j,1)}H_u ≥ K_2}; the maximizers
lie in D̄(R+42) and are pairwise ≥ 5 apart, so ζ ∉ 𝔈_A forces |J_1| < δ'R² = c_2δR²/4. For j ∉ J_1, (MV) gives
‖∇²u‖ ≤ C_0K_2 = K on D̄(x_j,1).

Step 3 (the perturbation). Let h ∈ ℓ², ‖h‖ ≤ τ. J_2 := {j : H^{(2)}_{Th}(x_j) ≥ η_0}. The discs D(x_j,2) are disjoint and
lie in D(R+43), so Σ_j H^{(2)}_{Th}(x_j)² ≤ C_AH(R+43)τ² ≤ 44C_AH Rτ², and |J_2| ≤ 44C_AH Rτ²/η_0² = c_2δR²/4. For j ∉ J_2
and y ∈ D̄(x_j,1): |Th(y)| + |∇Th(y)| ≤ C_0H_{Th}(y) ≤ C_0H^{(2)}_{Th}(x_j) < η. J_3 := {1..k} ∖ (J_1 ∪ J_2) has ≥ c_2δR²/2
elements.

Step 4 (Taylor, flat). For j ∈ J_3 and |y − x_j| ≤ s_0 (≤ 1): |u(y)| ≤ α + αs_0 + Ks_0²/2 and |∇u(y)| ≤ α + Ks_0, so
v := T(ζ+h) = u + Th satisfies |v(y)| ≤ A := α(1+s_0) + Ks_0²/2 + η, |∇v(y)| ≤ B := α + Ks_0 + η. The discs D(x_j,s_0)
are disjoint and lie in D(R+42): |{x ∈ D(R+42) : |v(x)| ≤ A, |∇v(x)| ≤ B}| ≥ (c_2δR²/2)·πs_0².

Step 5 (isoperimetry). U := {ζ' ∈ Ω_0 : |{x ∈ D(R+42) : |Tζ'(x)| ≤ A, |∇Tζ'(x)| ≤ B}| ≥ πc_2δR²s_0²/2} (Borel by
Fubini). By Steps 2–4, (𝔈_nd(α,δ) ∖ 𝔈_A) + τB ⊂ U. By Fubini, independence of F(x) and ∇F(x), and (SV):
γ(U) ≤ π(R+42)²AB²/(πc_2δR²s_0²/2) ≤ AB²/(c_3δs_0²). As in N087: λ ≤ 1 ≤ K, so s_0 ≤ 1 and 2η ≤ λ; α ≤ η gives
B ≤ 2λ and A ≤ 3η + λ²/(2K) = λ²/K; hence AB²/(c_3δs_0²) ≤ 4λ⁴K/(c_3δλ²) = 2/9 < 3/4. Cor. 1.4 (radius τ):
γ(𝔈_nd ∖ 𝔈_A) ≤ 2e^{−τ²/4}. Finally δ ≥ δ³/log²(e/δ). ∎

What changed relative to N087 Prop. 5.1: (i) 𝔈_A is defined with points in a fixed compact disc (on S² compactness of
(S²)^{k_0} was automatic); (ii) the Gaussian concentration of H^{(2)}_F(x) is done on (ℝ^K, γ) via Cor. 1.5 instead of
(GC) on ℝ^{2n+1}, with Lipschitz constant from (H2) instead of the Hilbert–Schmidt bound; (iii) Ψ_A integrates over a
disc of area ≍ R² instead of S², which is what produces the factor R in the exponent; (iv) Taylor needs no parallel
transport; (v) the Minkowski-sum form of isoperimetry removes the "2τ" step.

---

## 5. Stability, concentration, variance: W1 and W2
(written Mon Dec 21 2026, 00:06 PST)

Write N(ζ) := N(Tζ;R) for ζ ∈ Ω_ns (Borel by Lemma 1.9).

**Lemma 5.1 (concentration; plane form of N087 Lemma 6.1).** Let ε > 0, ρ > 0 and 𝔈 ⊂ Ω_0 Borel. Suppose
N(ζ+h) ≥ N(ζ) − εR² whenever ζ ∈ Ω_ns ∖ 𝔈, h ∈ ℓ², ‖h‖ ≤ ρ, ζ + h ∈ Ω_ns. Then for every median m_R,
P(|N(R) − m_R| > εR²) ≤ 4e^{−ρ²/4} + 4γ(𝔈).
*Proof.* F_± := {ζ ∈ Ω_ns : ±(N(ζ) − m_R) > εR²}, Borel. (a) (F_+ ∖ 𝔈) + ρB ⊂ 𝔊 := {ζ ∈ Ω_ns : N(ζ) > m_R} ∪ (Ω_0 ∖ Ω_ns):
for ζ' = ζ + h ∈ Ω_ns the hypothesis gives N(ζ') ≥ N(ζ) − εR² > m_R; and Ω_0 + ℓ² = Ω_0. γ(𝔊) ≤ ½, so
γ(F_+ ∖ 𝔈) ≤ 2e^{−ρ²/4} (Cor. 1.4). (b) F_− + ρB ⊂ {ζ ∈ Ω_ns : N(ζ) < m_R} ∪ 𝔈 ∪ (Ω_0 ∖ Ω_ns): if ζ' = w + h ∈ Ω_ns ∖ 𝔈
with w ∈ F_−, the hypothesis applied to ζ' and −h gives N(w) ≥ N(ζ') − εR², so N(ζ') < m_R. If γ(𝔈) < ¼ this set has
measure < ¾ and γ(F_−) ≤ 2e^{−ρ²/4}; then the probability is ≤ γ(F_+∖𝔈) + γ(𝔈) + γ(F_−). If γ(𝔈) ≥ ¼ the bound is trivial. ∎

**Lemma 5.2 (stability; plane form of N087 Lemma 6.2, with a boundary term).** Let θ ∈ (0,1], α > 0,
ρ := α(θR/(2C_g))^{1/2} (C_g of Lemma 1.10). Let ζ ∈ Ω_ns ∖ 𝔈_nd(α,θ/2), u = Tζ, h ∈ ℓ², ‖h‖ ≤ ρ, v = T(ζ+h). There is
B ⊂ I with |B| < θR² such that
  N(v;R) ≥ N(u;R) − [N(u;R) − N(u;R−1)] − #{Γ ⊂ D(R) component of Z(u) : d(Γ,z_i) < 2 for some i ∈ B}.
*Proof.* B_u := {i : D_i contains an α-critical point of u}, |B_u| < θR²/2; B_g := {i : max_{D_i}|Th| ≥ α},
|B_g| ≤ C_gRρ²/α² = θR²/2 (Lemma 1.10); B := B_u ∪ B_g. Let Γ ⊂ D(R−1) be a component of Z(u) with d(Γ,z_i) ≥ 2 for
all i ∈ B, and W_Γ := {d(·,Γ) < 1} ⊂ D(R) ⊂ ∪_i D_i. If x ∈ W_Γ ∩ D_i then d(Γ,z_i) < 2, so i ∉ B: x is not α-critical
for u and |Th(x)| < α; as I is finite, sup_{W_Γ}|Th| < α. Lemma 1.8 (μ = ν = α, μ/ν = 1, g = Th) gives a component
C_Γ ⊂ A_Γ ⊂ W_Γ ⊂ D(R) of Z(v), compact (closed and inside the compact set K_Γ of N087's Step 3), with the A_Γ pairwise
disjoint. So N(v;R) ≥ #{such Γ} ≥ N(u;R−1) − #{Γ ⊂ D(R) : d(Γ,z_i) < 2 for some i ∈ B}. ∎

The bracket is the only new loss in the plane: a surviving line may leave D(R) when Γ is within distance 1 of ∂D(R).
On S² there is no boundary. W4 bounds it by C_4R^{3/2}.

**Theorem 5.3 (W1).** For every γ > 0 there are c_γ > 0, C_γ < ∞ with P(|N(R) − m_R| > εR²) ≤ C_γ exp(−c_γ ε^{3+γ}R)
for all R ≥ 1, ε ∈ (0,1) and every median m_R. **W1 is VALID.**
*Proof.* Fix m ≥ 3 with 6/m < γ, and A = A(m) ≥ 2 with C^{ML}_m(2 + log A)/A ≤ ½. Let L := log(e/ε),
θ := ε/(AL) (≤ ½), δ := θ/2, α := α_*(δ), ρ := α(θR/(2C_g))^{1/2}, 𝔈 := 𝔈_nd(α,δ) ∪ 𝔈_ML(θ).
(i) Suppose R ≥ R_0 and C_4R^{3/2} ≤ εR²/2. Let ζ ∈ Ω_ns ∖ 𝔈, ‖h‖ ≤ ρ. Lemma 5.2 gives B, |B| < θR². Since ζ ∉ G_R^c,
Prop. 2.6 gives N(u;R) − N(u;R−1) ≤ C_4R^{3/2} ≤ εR²/2, and Prop. 3.6(ii) with S = B gives at most
C^{ML}_m θ log(e/θ)R² ≤ C^{ML}_m (2 + log A)εR²/A ≤ εR²/2 lines near B (log(e/θ) = L + log A + log L ≤ (2 + log A)L).
So N(T(ζ+h);R) ≥ N(Tζ;R) − εR², and Lemma 5.1 gives
P(|N(R) − m_R| > εR²) ≤ 4e^{−ρ²/4} + 4γ(𝔈_nd(α,δ)) + 4γ(𝔈_ML(θ)).
With log(e/δ) ≤ (3 + log A)L: α ≥ c ε/L², ρ² ≥ c ε³R/L⁵; Prop. 4.1: γ(𝔈_nd) ≤ 3exp(−c ε³R/L⁵);
Prop. 3.6(i): γ(𝔈_ML) ≤ 4exp(−c_m θ^{3+6/m}R) ≤ 4exp(−c_m ε^{3+6/m}R/(AL)⁵). Altogether ≤ 32 exp(−c'_m ε^{3+6/m}R/L⁵),
and ε^{3+6/m}/L⁵ ≥ c''_γ ε^{3+γ} on (0,1).
(ii) Otherwise R < R_0 or ε < 2C_4R^{−1/2}; then ε^{3+γ}R ≤ max(R_0, 4C_4²), and the bound holds with
C_γ ≥ exp(c_γ max(R_0, 4C_4²)). ∎

So the boundary layer forces nothing worse than the restriction ε ≳ R^{−1/2}, which is invisible after the choice of C_γ.

**Corollary 5.4 (W2).** For every γ > 0, Var N(R) ≤ C_γ R^{10/3+γ} (R ≥ 1). **W2 is VALID.**
*Proof.* Apply W1 with γ_1 := 9γ/2 in place of γ and put p := 3 + γ_1. X := N(R)/R², a := m_R/R²; by
Cor. 2.3(a) 0 ≤ X, a ≤ 1/j_{0,1}² < 0.18, so |X − a| < 1 and, by W1 with exponent p,
Var N(R) ≤ R⁴ E(X − a)² = R⁴ ∫_0^1 2ε P(|X − a| > ε) dε ≤ R⁴ ∫_0^∞ 2ε C e^{−cε^pR} dε = C' R^{4 − 2/p},
and 4 − 2/p = 10/3 + 2(p − 3)/(3p) ≤ 10/3 + 2γ_1/9 ≤ 10/3 + γ. ∎
(Variance about the mean ≤ second moment about the median.)

---

## 6. Where N087 uses finite dimension or compactness; what beats R^{7/2}; the exponent without W5(b)
(written Mon Dec 21 2026, 00:10 PST)

### 6.1 Finite dimension in N087, and the plane replacement
| N087 place | use of dim H_n = 2n+1 | replacement here |
|---|---|---|
| §2.3 (Iso) | isoperimetry on ℝ^{2n+1} through Λ, ‖Λζ‖ = (2n+1)^{−1/2}|ζ| | Prop. 1.3 / Cor. 1.4 on (ℝ^K, γ) with the CM ball (ℓ² ball), proved from finite-dimensional isoperimetry + inner regularity; Minkowski-sum form |
| §2.3 (GC) | Lipschitz concentration on ℝ^{2n+1} | Cor. 1.5 (from Prop. 1.3), second-moment centring |
| (Cov), (2.4)–(2.6) | L²(S²) norm = CM norm/(2n+1); Σ_i H^{(r)}_u(z_i)² ≤ M(r)n²‖u‖² | Agmon–Hörmander (H2): ∫_{D(x_0,ρ)}h² ≤ C_AH ρ‖h‖²_H, giving (Σ) with a factor R; this is why all exponents are linear in R |
| Lemma 2.1(a) | P(E_sing) = 0 by a submersion and a Lebesgue-null image in ℝ^{2n+1} | Lemma 1.6 (covering + (SV), Bulinskaya type) |
| Cor. 3.2 | N locally constant: a neighbourhood in H_n controls sup|v−u| and sup|∇v−∇u| | Lemma 1.9: only lower semicontinuity under C⁰-small perturbations on D̄(R+1) (no gradient control) ⇒ N(R) Borel; Lemma 5.1 is arranged to need only Borel sets |
| Prop. 5.1 Step 1 | H = ‖Tζ‖ with ‖T‖_op ≤ ‖T‖_HS ≤ 1 on ℝ^{2n+1} | Lipschitz constant of H^{(r)}_F(x) from (H2); Cor. 1.5 |
| Lemma 7.4 (Hom) | u = restriction of a degree-n polynomial: exact finite Taylor sum | entire extension through the Fourier–Bessel series (B1); lift u e^{x_3} to a harmonic function on ℝ³; convergent Taylor series (Lemma 3.1) |
| Lemma 7.6, Rem. 7.7 | Mehler–Heine limit, threshold n_m ≥ (m−1)/2 | exact covariance J_0(|x−y|): no limit, no threshold (Lemma 3.3) |

### 6.2 Compactness of S² in N087, and the plane replacement
| N087 place | use of compactness | replacement here |
|---|---|---|
| (Len) [NS09 Claim 2.3] | nodal length ≤ C_1 n, deterministic | W3: grid zeros ≤ 36R² outside an event of probability e^{−R} (Jensen on complexified grid lines), put into the exceptional set; large components are counted by grid zeros (Lemma 2.5) |
| (FK), Lemma 2.1(b), Lemma 4.1 | finite total count, S²∖D connected | Euclidean Faber–Krahn π j_{0,1}² (Lemma 2.1) and the convex-hull argument (Lemma 2.2) |
| global count N(u) on S² | no boundary | N(R) has a boundary: surviving lines may leave D(R) ⇒ bracket in Lemma 5.2, controlled by W4 (C_4R^{3/2}, from W3 + Faber–Krahn on an annulus of width √R) |
| closedness of E_sing, E_nd, E_A, E_small, E_big | compact S², (S²)^{k_0} | Borel sets on ℝ^K defined through compact discs D̄(R+42), D̄(R+43); only Borel measurability is needed (Cor. 1.4 is for Borel sets) |
| (Iso) with F_{+ρ} | distance to F not attained ⇒ radius 2τ | Minkowski sums 𝔉 + rB (no loss) |
| rotation invariance + Fubini on S² | E Ψ² = E(H − K/2)_+² | stationarity + Fubini over a disc of area ≍ R² |
| Lemma 6.3 | median → NS limit via NS09 | not needed: W1 is stated for the median |

### 6.3 Which ingredient beats R^{7/2}
A tail bound C exp(−c ε^p R) with a prefactor independent of ε gives Var N(R) ≲ R^{4−2/p} (Cor. 5.4); this beats
BMM's R^{7/2} iff p < 4. Bookkeeping in the plane (same as N087 Table 1, with n replaced by R):
- W5(a) + W6 (no multiplicity bound): θ ≍ ε³ (the W5(a) loss is C_5θ^{1/3}R²), α ≍ ε³/L, ρ² ≍ ε⁹R/L², 𝔈_nd costs
  δ³/log² ≍ ε⁹/L² ⇒ P ≤ C exp(−c ε⁹R/log²(e/ε)) (proved exactly as Theorem 5.3 with Prop. 2.7 in place of Prop. 3.6,
  and 𝔈 = 𝔈_nd ∪ G_R^c). Then **Var N(R) ≲ R^{34/9}(log R)^{4/9}** (34/9 ≈ 3.78 > 7/2): worse than BMM.
- W5(b) + an NS09-type exceptional set (Hessian controlled only by an L² count, α ≍ δ²): p ≍ 5, Var ≲ R^{18/5}
  (bookkeeping only, not proved here).
- W5(b) + W6: p = 3 + γ, Var ≲ R^{10/3+γ}.
So the ingredient that is responsible for beating R^{7/2} is the multiplicity bound W5(b) (complexified-circle count of
lines near a cell, exact small-ball estimate on an annulus, and isoperimetry for the small-ball event): it lowers the
number of lines near θR² bad cells from θ^{1/3}R² to θ log(e/θ)R², allowing θ ≍ ε/L instead of ε³. It needs W6 (the
√log Hessian control that allows α ≍ δ/log(e/δ)) to be effective; neither ingredient alone gives p < 4.
The boundary layer W4 costs nothing in the exponent (it only forces ε ≳ R^{−1/2}, where the claimed bound is trivial).

### 6.4 The missing deterministic nodal-length bound
In the plane there is no deterministic bound on the nodal length of Helmholtz functions in D(R): u_n = J_n(ρ) cos nψ
is a Helmholtz function (in H) whose zero set contains 2n rays, of total length 2nR in D(R), for every n. N087 uses
(Len) only in Lemma 4.2 (via the count of large components). Here Lemma 2.5 counts large
components by grid zeros, and W3 makes the grid count O(R²) outside G_R^c; G_R^c (probability ≤ e^{−R}) is put into
every exceptional set (𝔈_ML, hence 𝔈). Since e^{−R} ≤ e^{−c ε^{3+γ} R}, this costs nothing. The perturbed function
T(ζ+h) never needs a length bound: Lemma 5.2 counts only lines of u = Tζ.

---

## 7. Literature check
(written Mon Dec 21 2026, 00:12 PST)

Question: is any concentration exponent better than Priya's ε^{16}, or any variance bound below R^{7/2}, already in print
for the nodal component count of the random plane wave? **Answer: I found none.**

What is in print (sources read: arXiv TeX of Priya and of BMM, abstracts/landing pages of the rest):
- Nazarov–Sodin, Amer. J. Math. 131 (2009): random spherical harmonics on S², c(ε) ≳ ε^{15} (their Remark 1.2 asks to
  reduce 15). Not the plane.
- Rozenshein, IMRN 2017 (22): arithmetic random waves on T^d, ε^{(d+2)²−1} (= ε^{15} for d = 2).
- L. Priya M.E., arXiv:2012.10302 (v1 only, Dec 2020); AIHP 62 (2026) no. 3, 1926–1968, doi 10.1214/25-AIHP1574: for
  monochromatic waves on ℝ² (spectral measure on S¹ without atoms, which includes the RPW),
  P(|N_R/(πR²) − c_NS(ν)| > ε) ≤ A exp(−a_ν ε^{16}/ω_ν(1/R)), with ω_ν(1/R) ≍ 1/R for the RPW; the same power 16 for
  geodesic balls on S² and T². This gives Var ≲ R^{4−1/8} (as recorded by BMM). The AIHP abstract (via OpenAlex) does
  not state the power; I rely on arXiv v1, which is consistent with BMM's citation of R^{4−1/8}.
- Beliaev–McAuley–Muirhead, arXiv:2303.07823, AIHP 61 (2025), doi 10.1214/23-AIHP1430: Var N_⋆(R) ≤ c R^{(3d+1)/2}
  for monochromatic random waves at every level (Corollary 2(2) / "c:vf2"), i.e. R^{7/2} for the RPW; they state that
  this "improves the previously best-known bound cR^{4−1/8}" of Priya.
- Beliaev–McAuley–Muirhead, PMP 3 (2022) 105–144 (arXiv:1908.10708): Var ≥ cR³ for the RPW at certain non-zero levels
  (not at the nodal level ℓ = 0).
- Nazarov–Sodin, J. Math. Phys. 61 (2020) (arXiv:2006.07730): Var ≥ n^σ on S²; records the upper bound n^{4−2/15}.
- McAuley, arXiv:2601.04002 (2026): concentration, quantitative CLT, LIL for component counts, but under Assumption
  "Basic"(4) (spectral measure contains an open set), which excludes the RPW.
- Gass–Marinucci–Peccati–Pistolato–Stecconi, arXiv:2512.17076: uniform (norm-constrained) random waves; no bound of
  this type for the RPW nodal count.
- Hegde, arXiv:2612.12353 (Dec 2026): critical-point holes; for the RPW, −log P(no critical point in D(R)) = R^{1+o(1)}
  (at least e^{−CR log R}); it notes that Priya's estimate gives P(N(R) = 0) ≤ e^{−cR}. Consequence for us: the
  linear-in-R rate in W1 cannot be improved beyond logarithmic factors (P(N(R) = 0) ≥ e^{−CR log R}).
- N087 (this repository, S² only) is not in print as far as I know.

Searches performed (Dec 21 2026): OpenAlex works citing Priya AIHP (5 results: BMM22, BMM24, BMM25, a zero-overcrowding
paper, Hegde 2026), citing BMM25 (5 results: three CLTs for the unbounded component; McAuley 2026; GFF sign clusters;
nodal volumes as differentiable functionals; Malliavin differentiability), citing BMM24 (18 results, none on RPW nodal
variance upper bounds); two web searches ("random plane wave nodal number of components variance bound 2026";
"Nazarov Sodin concentration exponent improved ... 2025 2026"). This is not an exhaustive search; it covers the
citation graph of the two benchmark papers.

---

## 8. Numerics (evidence only; no proof above uses them)
(written Mon Dec 21 2026, 00:24 PST)

Code in `code_blind_A/`, run with `nice -n 10` and at most 2 threads: `constants.py` (output `constants.out`) and
`rpw_sim.py` (output `rpw_sim.out`).

### 8.1 Constants (`constants.out`)
- Lemma 3.1 (β = 3/2, κ = 57/2): q = 0.9139 < 1, log C_M = 30.95, radius 3 cosh(3/2) + 28.5 = 35.56 < 36.
- Lemma 3.2 (N087 Lemma 7.2 with ℓ = π/9, p = 4): (2p+1)ℓ = π, β/(2ℓ) = 2.149 > 1, C_J ≈ 1.05·10⁴, C_B ≈ 3.26·10⁵.
  Finite and far from optimal, as expected (constants are not chased).
- Faber–Krahn: j_{0,1} = 2.4048, π j_{0,1}² = 18.17, so Cor. 2.3(a) gives N(R)/R² ≤ 1/j_{0,1}² = 0.1729.
- Lemma 3.3: Σ_m is positive definite for m ≤ 12 (smallest eigenvalues 1, 0.82, 0.29, 0.053, 0.016, 0.014, 0.016,
  0.019, 0.021, 0.0076, 0.0044, 0.00043) and log C_m = −0.23, −0.44, −0.36, 0.17, 0.51, 0.46, 0.60, 1.23, 2.33, 4.13,
  6.47, 9.69 for m = 1, …, 12. log C_m grows faster than linearly in m (the m points crowd on a fixed circle, det Σ_m
  decays fast), so c_m in W5(b), hence c_γ in W1, degenerates quickly as γ → 0.
- (H2): the restriction H → L²(D(0,ρ)) is diagonal in the basis e_k (angular orthogonality), so the sharp constant in
  (H2) is sup_{n,ρ} (2π/ρ)∫_0^ρ J_n(r)² r dr. Numerically (n ≤ 120, 1 ≤ ρ ≤ 150) it is ≈ 2.705, attained at n = 0,
  ρ ≈ 1.4; as ρ → ∞ the ratio tends to 2 (2.0002, 1.9999, 1.9915, 1.8923 for n = 0, 1, 10, 50 at ρ = 150). So (H2) holds
  with an absolute constant and the factor ρ cannot be removed.

### 8.2 Simulation of the random plane wave (`rpw_sim.out`)
F is sampled from the Fourier–Bessel model of §1.1, truncated at ⌈1.3L + 25⌉ terms (L = R + 2; the omitted terms are
< 10⁻¹⁴ on D(L)), on the square grid of mesh 1/8 in [−L, L]². N(R) is approximated by the number of nodal domains
(components of {F > 0}, 8-connected, and of {F ≤ 0}, 4-connected) all of whose pixels lie in D(R): for regular F,
Γ ↦ Ω(Γ) (Lemma 2.2) is a bijection from the components of Z(F) contained in D(R) onto the nodal domains with closure
in D(R) (the inverse takes the outer boundary component). Z_grid counts sign changes along the lines x_1 = k, x_2 = k
(|k| < R) inside D(R). Seed 20261221.

| R | samples | N(R)/R²: mean (sd) | (N(R) − N(R−1))/R^{3/2}: mean (max) | Z_grid/R²: mean (sd) |
|---|---|---|---|---|
| 10 | 40 | 0.0063 (0.0070) | 0.004 (0.032) | 1.390 (0.056) |
| 20 | 20 | 0.0088 (0.0046) | 0.007 (0.034) | 1.409 (0.032) |
| 40 | 10 | 0.0100 (0.0026) | 0.004 (0.008) | 1.408 (0.008) |
| 80 | 4 | 0.0118 (0.0007) | 0.002 (0.004) | 1.416 (0.004) |

(The R = 80 row was added at 00:46 PST, when that run finished.)

Observations.
- W3: Z_grid/R² ≈ 1.39–1.42, as predicted by Rice's formula (√2 ≈ 1.414, §2.2), far below the proved bound 36; the
  fluctuations decrease with R.
- N(R)/R² increases with R (a component is counted only if it fits into D(R), and nodal domains of the RPW are large)
  and stays far below the Faber–Krahn bound 0.173. For orientation only (heuristic, not used): the Bogomolny–Schmit
  percolation model predicts ((3√3 − 5)/π)·|A|/(4π) nodal domains in a region of area |A| at wave number 1, i.e.
  N(R)/R² → (3√3 − 5)/(4π) ≈ 0.016.
- W4: the boundary layer N(R) − N(R−1) averages about 0.13, 0.6, 1.0 and 1.25–1.5 at R = 10, 20, 40, 80 (read off
  the rounded table; at most 3 in any sample at R = 80), far below C_4R^{3/2}. The
  data are consistent with a layer of size O(R); the R^{3/2} of Prop. 2.6 is an artefact of the proof (Faber–Krahn in
  an annulus of width √R plus the grid count), and it costs nothing in W1 (§5).

Caveats: pixel resolution 1/8 (nodal lines passing within a pixel of a saddle point can be merged or split), small
samples, one seed. Evidence only.

---

## 9. Verdicts
(written Mon Dec 21 2026, 00:24 PST)

| claim | verdict | where |
|---|---|---|
| W1 | **VALID** | Theorem 5.3 (all R ≥ 1, ε ∈ (0,1), every median) |
| W2 | **VALID** | Corollary 5.4 |
| W3 | **VALID** | Proposition 2.4 (C = 36, R_0 absolute) |
| W4 | **VALID** | Proposition 2.6 |
| W5(a) | **VALID** | Proposition 2.7 (one event, G_R ∩ Ω_reg, for all P at once) |
| W5(b) | **VALID** | Proposition 3.6 (prefactor 4) |
| W6 | **VALID** | Proposition 4.1 (in fact for all R ≥ 1) |

Route: the one of the brief (W3 ⇒ W4, W5(a); W5(b) and W6 ⇒ stability + isoperimetry ⇒ W1 ⇒ W2), transplanted from
N087 with the replacements of §6.

Answers to the questions of the brief, in one place:
- Isoperimetry and CM space: §1.2–1.3. The CM space of the law of F on C(ℝ²) is T(ℓ²), the real Herglotz waves with
  L²(ν) densities, with ‖h_φ‖ = ‖φ‖_{L²(ν)} (Claim 1.1); isoperimetry on (ℝ^K, γ) with the ℓ² ball is proved from the
  finite-dimensional Sudakov–Tsirelson–Borell inequality and inner regularity (Prop. 1.3), in Minkowski-sum form for
  Borel sets; every set that is measured is Borel.
- Measurability: N(R) is Borel by lower semicontinuity under C⁰-small perturbations (Lemma 1.9); the exceptional sets
  are Borel by their definitions through compact discs (§2.2, §3.4, §4).
- No deterministic nodal-length bound: §6.4 (Lemma 2.5 counts large components by grid zeros; W3 bounds the grid count
  outside G_R^c, which has probability ≤ e^{−R} and is put into every exceptional set).
- Finite dimension and compactness in N087, and their plane replacements: §6.1–6.2.
- What beats R^{7/2}: the multiplicity bound W5(b), used together with W6 (§6.3). With W5(a) instead of W5(b) the same
  proof gives P(|N(R) − m_R| > εR²) ≤ C exp(−c ε⁹R/log²(e/ε)) and Var N(R) ≲ R^{34/9}(log R)^{4/9}: better than Priya's
  R^{4−1/8}, worse than BMM's R^{7/2}.
- Literature: I found no concentration exponent better than ε^{16} and no variance bound below R^{7/2} in print for the
  nodal component count of the RPW (§7).

Weakest points of my own proofs:
1. Imported lemmas. The flow-box Lemma 1.8 (= N087 Lemma 3.1) and N087 Lemmas 7.1–7.2 (two constants; zeros in a
   period), used in Lemma 3.2, are taken over on the grounds that their proofs are local and dimension-free. I re-checked
   them but did not re-write them here. The most delicate step is topological: the existence, for a merely continuous
   perturbation g, of a component of Z(u+g) inside A_Γ. The measurability of N(R) (Lemma 1.9) and the stability
   Lemma 5.2 both rest on it.
2. Quoted planar facts: Faber–Krahn for arbitrary bounded open sets (Lemma 2.1), and the two-sidedness of a C¹ Jordan
   nodal curve with the injectivity of Γ ↦ Ω(Γ) (Lemma 2.2), are standard but only sketched.
3. Constants: C_0, C_AH, C_m, C_J, C_M, R_0 are finite but not optimized (C_J ≈ 10⁴, log C_M ≈ 31). c_m (W5(b)) and
   hence c_γ (W1) degenerate quickly as m → ∞, γ → 0; the proof gives exp(−c ε^{3+6/m}R/log⁵(e/ε)) for each fixed m, so
   W1 and W2 are not obtained at γ = 0.
4. The exponent without W5(b) (ε⁹ up to logs, Var ≲ R^{34/9}(log R)^{4/9}) is obtained by rerunning Theorem 5.3 with
   Prop. 2.7 in place of Prop. 3.6; it is written as bookkeeping in §6.3, not as a separate theorem. The "p ≈ 5" remark
   there is bookkeeping only.
5. W4 is proved only with R^{3/2} (the numerics suggest O(R)); this is harmless for W1, where it only forces
   ε ≳ R^{−1/2}.
6. Literature search: not exhaustive (citation graph of Priya and BMM plus two web searches); Priya's power 16 is read
   off arXiv v1, since the AIHP abstract does not state it.
7. Numerics: pixel-based, few samples, evidence only.
