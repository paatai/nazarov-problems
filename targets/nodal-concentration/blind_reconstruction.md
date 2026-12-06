# Blind reconstruction — nodal-concentration (level 2: statements + key lemma statements, no proofs)

Reconstructor: blind reconstructor (fresh agent). Date: 2026-12-06.
Level: **2** (given: the claims (C), (V), (A) and the statements of (L2), (L3), (L7), (L8), (P11); no proofs).
Files read: `targets/ROLES.md`; `targets/nodal-concentration/NOTE.md` §§1–3 only; `catalog/papers/P040.md`;
`problems/N087-*/problem.tex`; NS 2009 source `data/src/P040/main.tex` (all of it).
Files NOT read: `constructor_A.md`, `audit_hostile.md`, `AUDIT.md`, `code_A/`, NOTE.md §§4–6.
Since the written proof was not available to me, "agreement" below means agreement with the claimed statements and with
the lemma statements supplied in the task (exponents, log powers, parameter ranges).

Status: COMPLETE. Lemmas §2, stability lemma §3, proofs of (C), (A), (V) §§4–6, bookkeeping §7, numerics §8, verdicts §9.
Verdict summary: (C) VALID WITH FIXES (minor: (L8) needs n ≥ n_0(m)); (V) VALID given (C); (A) VALID.
(L7) was taken on trust (sketch only); (C) and (V) depend on it, (A) does not.

## 0. Claims under reconstruction
- (C) For every m ≥ 3 there are c_m > 0, C'_m with, for all n ≥ 1, ε ∈ (0,1):
  P{|N(f)/n² − a_n| > ε} ≤ C'_m exp(−c_m ε^{3+6/m} n / log⁵(e/ε)); hence c(ε) = c_γ ε^{3+γ} for every γ > 0.
- (V) Var N(f_n) ≤ C_γ n^{10/3+γ} for every γ > 0.
- (A) c(ε) ≳ ε⁹/log²(e/ε) (absolute constants, around the median).

## 1. Conventions and standard facts

σ = area measure with σ(S²)=1, ‖·‖ = L²(σ), d = geodesic distance, D(x,r) = geodesic disk, K_{+r} = r-neighbourhood.
For u ∈ H_n put s_u(x) := max(|u(x)|, |∇u(x)|/n). L := log(e/ε) ≥ 1.

**Cells.** Fix a maximal (1/n)-separated set {z_Q} ⊂ S² and its Voronoi cells Q. Then Q ⊂ D(z_Q,1/n), the cells cover S²,
#cells ≤ C_0 n², and for every fixed r ≥ 1 each point lies in at most C r² of the disks D(z_Q, r/n). Put Q* := Q_{+1/n} ⊂ D(z_Q,2/n).
A component of Z(u) meeting Q is within distance < 2/n of z_Q.

Standard facts (all from NS 2009 §2 unless stated):
- (F1) [NS Claim 2.2] For u ∈ H_n, x ∈ S²: |u(x)|² + n⁻²|∇u(x)|² + n⁻⁴|∇∇u(x)|² ≤ C n² ∫_{D(x,1/n)} u² dσ.
  Consequence (F1'): for fixed r ≥ 1, Σ_Q sup_{D(z_Q,r/n)} s_u² ≤ C_r n² ‖u‖², hence
  #{Q : sup_{D(z_Q,r/n)} s_u ≥ λ} ≤ C_r n² ‖u‖²/λ² (bounded overlap of the disks D(z_Q,(r+1)/n)).
- (F2) [Claim 2.3] length Z(u) ≤ C n for 0 ≠ u ∈ H_n.
- (F3) [Claim 2.4, Faber–Krahn] every nodal domain has area ≥ c n⁻². Consequence: for nonsingular u and a disk D of radius
  r < π, #{components of Z(u) contained in D} ≤ C r² n² (each such component Γ bounds a unique disk Δ(Γ) ⊂ D; the nodal
  domain adjacent to Γ from inside Δ(Γ) determines Γ, since two disjoint Jordan curves are nested or disjoint; so the map
  Γ ↦ that domain is injective into the set of nodal domains contained in D). Also N(u) ≤ C n².
- (F4) [Claim 2.8] P{‖f‖ > 2} ≤ e^{−cn}.
- (F5) [Claim 2.9, Lévy / Sudakov–Tsirelson–Borell] if F ⊂ H_n and P(F_{+ρ}) < 3/4 (L²-neighbourhood) then P(F) ≤ 2e^{−cρ²n}.
  (Check: f = (2n+1)^{−1/2} Σ g_k Y_k with g standard in R^{2n+1}, so L²-distance ρ = Euclidean distance ρ√(2n+1); Gaussian
  isoperimetry gives P(F) ≤ Φ̄(ρ√(2n+1) − Φ⁻¹(3/4)) ≤ 2e^{−cρ²n}.)
- (F6) [Claim 2.10] f(x) ~ N(0,1) is independent of ∇f(x), which is isotropic Gaussian with E|∇f(x)|² = n(n+1). Hence
  P{|f(x)| < a, |∇f(x)| < bn} ≤ C a b².
- (F7) f is a.s. nonsingular (Bulinskaya: (f,∇f) is a C¹ field with bounded density of (f(x),∇f(x)) ∈ R³ on a 2-manifold).
- (F8) P{n⁻² sup_{D(z,3/n)} |∇∇f| > M} ≤ C e^{−cM²} (by (F1), M² ≲ Y := n² ∫_{D(z,4/n)} f² dσ; Y is a Gaussian quadratic form
  with trace ≤ C and operator norm ≤ n² σ(D(z,4/n)) ≤ C, since sup|u|² ≤ (2n+1)‖u‖² on H_n; Laurent–Massart gives the tail).

## 2. The supplied lemmas: reconstruction

### 2.1 (L2) Local stability — [proved here]
Statement: F ∈ C^∞(S²), G ∈ C(S²), μ, ν > 0. If Γ is a component of Z(F) such that on W_Γ = {d(x,Γ) < μ/ν} one has
(|F| > μ or |∇F| > ν) pointwise, and sup_{W_Γ}|G| < μ, then Γ "survives": there is a component Γ̃ of Z(F+G) with
Γ̃ ⊂ W_Γ, and distinct surviving Γ give distinct Γ̃. Hence N(F+G) ≥ #{surviving Γ}.

Proof. On Γ, |F| = 0 < μ, so |∇F| > ν; Γ is a smooth closed curve. Let V = ∇F/|∇F|² where ∇F ≠ 0 (F increases at unit
rate along V). For y ∈ Γ let τ ↦ Ψ(y,τ) be the integral curve of V from y. As long as it exists and stays in W_Γ, |F| = |τ| < μ
on it, so |∇F| > ν and |V| < 1/ν; its length up to time τ is < |τ|/ν < μ/ν, so it stays in D(y,|τ|/ν) ⊂ W_Γ. By ODE
continuation Ψ is defined on Γ × (−μ,μ) with values in W_Γ and F(Ψ(y,τ)) = τ. Ψ is injective (equal points have equal
τ = F-value; flowing back by −τ gives the same y) and a local diffeomorphism (V transversal to Γ), hence an open embedding of
the annulus Γ × (−μ,μ). Pick s with sup_{W_Γ}|G| < s < μ and A_s = Ψ(Γ × [−s,s]); its boundary in S² is Ψ(Γ×{±s}),
where F + G > 0 (at τ = s) resp. < 0 (at τ = −s). So Z(F+G) ∩ ∂A_s = ∅ and Z(F+G) ∩ A_s ≠ ∅ (intermediate value theorem
along τ); any component of Z(F+G) meeting A_s lies in int A_s ⊂ W_Γ. Disjointness: if x ∈ Ψ_1(Γ_1×(−μ,μ)) ∩ Ψ_2(Γ_2×(−μ,μ))
then x = Ψ_1(y_1,τ) = Ψ_2(y_2,τ) with τ = F(x), and both curves are the integral curve of V through x (uniqueness, V smooth
near them), so y_1 = y_2, contradicting Γ_1 ∩ Γ_2 = ∅. The same argument works verbatim with component-dependent (μ_Γ, ν_Γ). ∎

Remark. NS Claim 3.3 is the disk version (condition on a whole disk 𝔇, dist(Γ,∂𝔇) > μ/ν); (L2) is the strictly local
version. My reconstruction only uses it with the fixed pair (μ,ν) = (t', t'n), so μ/ν = 1/n and W_Γ = Γ_{+1/n}.

### 2.2 (L3) Counting near m points — [proved here]
Statement: u ∈ H_n nonsingular, P a set of m points: #{Γ : d(Γ,P) < 2/n} ≤ C m^{1/3} n^{4/3}.

Proof. If m ≥ n², use N(u) ≤ C n² ≤ C m^{1/3} n^{4/3}. Let m ≤ n² and d := (mn)^{−1/3} ∈ (0,1]. A closed curve of diameter ≥ d
has length ≥ 2d, so by (F2) #{Γ : diam Γ ≥ d} ≤ Cn/d = C m^{1/3} n^{4/3}. A component with diam < d and d(Γ,z) < 2/n lies in
D(z, 2/n + d) (radius < π), so by (F3) there are ≤ C(2 + dn)² of them per z ∈ P; since dn = n^{2/3} m^{−1/3} ≥ 1, the total is
≤ 9C m (dn)² = 9C m^{1/3} n^{4/3}. ∎  (Only (F2), (F3) are used: length + Faber–Krahn; d is the optimal diameter cut.)

### 2.3 (L7) Local Bezout bound — [taken on trust; sketch only]
Statement: K_0(u;z) := #{Γ : d(Γ,z) < 2/n} ≤ C_10 + C_11 log( sup_{D(z,36/n)}|u| / max_{∂D(z,r)}|u| ) for every r ∈ [2/n,3/n].
Taking r maximizing max_{∂D(z,r)}|u| gives K_0 ≤ C_10 + C_11 log(M_36(z)/s_A(u;z)), where
s_A(u;z) := max{|u(x)| : 2/n ≤ d(x,z) ≤ 3/n} and M_36(z) := sup_{D(z,36/n)}|u|.
Sketch (not checked in detail; the radius 36 not verified): components inside D(z,r) are ≤ C by (F3); the others cross the
circle ∂D(z,r), so they are ≤ #zeros of v(φ) = u(point of ∂D(z,r) at angle φ). v is a trigonometric polynomial; on a strip
|Im φ| < h the complexified point is at imaginary distance ≲ h/n from S², and Cauchy estimates for the harmonic homogeneous
extension U (|∂^k U| ≤ (Ck/ρ)^k sup_{B(x,ρ)}|U|, ρ ≍ 1/n, (1+O(1/n))^n = O(1)) give |v| ≤ C sup_{D(z,C'/n)}|u| on the strip for h
small absolute. The Green-function zero count (log|v(w_0)| ≤ log sup|v| − Σ_{zeros a in K} g_{Ω'}(w_0,a), g ≥ c(K,Ω') on K)
bounds the real zeros by C log(sup_strip|v| / max_circle|v|). This is a standard "Bernstein index" estimate; I believe (L7) with
some absolute radius in place of 36 (any fixed radius is equally good below).

### 2.4 (L8) Small ball on the annulus — [proved here for n ≥ n_0(m); FALSE as stated for 2n+1 < m]
Statement used: for each m there are n_0(m), C_m such that for n ≥ n_0(m), z ∈ S², η > 0: P{s_A(f;z) ≤ η} ≤ C_m η^m.

Proof. Fix m distinct points w_j in the planar annulus 2 < |w| < 3 and put x_j = exp_z(w_j/n). Then
d(x_i,x_j) = |w_i − w_j| n⁻¹ (1 + O(n⁻²)) and, by Hilb/Mehler–Heine (NS Claim 2.7), Cov(f(x_i),f(x_j)) = P_n(cos d(x_i,x_j))
→ J_0(|w_i − w_j|) uniformly. The limit matrix is strictly positive definite: Σ c_j c̄_k J_0(|w_j−w_k|) = (2π)⁻¹∫|Σ c_j e^{i⟨w_j,ω(θ)⟩}|² dθ,
and Σ c_j e^{i⟨w_j,ω(θ)⟩} ≢ 0 for c ≠ 0 (continue θ = θ'+iT, T → ∞: the modulus of the j-th term is e^{sinh T ⟨w_j,(sin θ',−cos θ')⟩},
and for generic θ' the largest exponent is attained by one j only). So det Σ_n ≥ ½ det Σ_∞ > 0 for n ≥ n_0(m), and
P{s_A ≤ η} ≤ P{max_j |f(x_j)| ≤ η} ≤ (2η)^m (2π)^{−m/2} (det Σ_n)^{−1/2} ≤ C_m η^m. By rotation invariance this is uniform in z. ∎
Discrepancy: for fixed n with 2n+1 < m, s_A(f;z) ≤ C_n|g| (g the standard coefficient vector), so P{s_A ≤ η} ≥ c_n η^{2n+1},
which is not O(η^m). So (L8) needs n ≥ n_0(m). This is harmless: in (P11) and (C) the finitely many n < n_0(m) are absorbed by
shrinking c_m (P11) / enlarging C'_m (C).

### 2.5 Lemma U (unstable cells) — [proved here]
Φ_t(f) := #{Q : inf_{Q*} s_f < t}. There are absolute C_E, A, c such that for 0 < t ≤ 1/2:
(i) E Φ_t ≤ C_E t log(e/t) n²;  (ii) P{Φ_t > A t log(e/t) n²} ≤ 2 exp(−c t³ log(e/t) n).

Proof. (i) Fix Q, z = z_Q, M := n⁻² sup_{D(z,3/n)}|∇∇f|. If s_f(x) < t for some x ∈ Q* ⊂ D(z,2/n) and M ≤ M_0, then for
r = t/(n max(1,M_0)) and y ∈ D(x,r): |∇f(y)| < tn + M n² r ≤ 2tn and |f(y)| < t + 2tn·r ≤ 3t; so
σ{y ∈ D(z,3/n): |f(y)| < 3t, |∇f(y)| < 2tn} ≥ c t² n⁻² max(1,M_0)⁻². The expectation of that area is ≤ σ(D(z,3/n))·C t³ ≤ C t³ n⁻²
by (F6). Markov: P{Q unstable, M ≤ M_0} ≤ C t max(1,M_0)². With (F8) and M_0² = C' log(e/t): P{Q unstable} ≤ C t log(e/t).
Sum over ≤ C_0 n² cells.
(ii) Let F = {Φ_t > K}, ρ'² := t³ log(e/t). If h = f + g, f ∈ F, ‖g‖ < ρ', then for every Q with inf_{Q*} s_f < t and
sup_{Q*} s_g < t we get inf_{Q*} s_h < 2t; by (F1') at most C ρ'² n²/t² = C t log(e/t) n² cells have sup_{Q*} s_g ≥ t.
So F_{+ρ'} ⊂ {Φ_{2t} > K − C t log(e/t) n²}. With K = A t log(e/t) n², A = C + 8C_E, Markov and (i) (log(e/2t) ≤ log(e/t))
give P(F_{+ρ'}) ≤ 1/4, and (F5) gives P(F) ≤ 2e^{−cρ'²n}. ∎

### 2.6 Lemma D (doubling cells) — [proved here, from (L8)]
N_η(f) := #{Q : s_A(f;z_Q) < η}. For n ≥ n_0(m), η ∈ (0,1]: P{N_η > K_m η^m n²} ≤ 2 exp(−c η^{m+2} n).

Proof. Same scheme: if h = f + g, ‖g‖ < ρ', then s_A(h;z) ≤ s_A(f;z) + sup_{A(z)}|g|, and by (F1') at most C ρ'² n²/η² cells have
sup_{A(z_Q)}|g| ≥ η. With ρ'² = η^{m+2} this is C η^m n², so {N_η > K}_{+ρ'} ⊂ {N_{2η} > K − Cη^m n²}; E N_{2η} ≤ C_0 C_m 2^m η^m n²
by (L8); take K = (C + 4C_0C_m2^m) η^m n² =: K_m η^m n², Markov ≤ 1/4, then (F5). ∎
(The cost η^{m+2} = small-ball exponent m plus 2 from the Chebyshev count of perturbed cells.)

### 2.7 (P11) Multiplicity lemma — [proved here from (L3), (L7), (L8)]
Statement: for m ≥ 1, θ ∈ (0,1], outside an event E_P(θ) with P(E_P(θ)) ≤ 3 exp(−c_m θ^{3+6/m} n), every set S of ≤ θn² cells
meets at most C_m θ log(e/θ) n² components of Z(f).

Proof. Put η_min := θ^{3/m}, η_1 := θ^{1/m}, η_j := 2^{−j}η_1 (j = 0..J, J minimal with η_J ≤ η_min). Let G_θ be the event
{‖f‖ ≤ 2} ∩ {f nonsingular} ∩ ⋂_{j≤J} {N_{η_j} ≤ K_m η_j^m n²}. By (F4), (F7), Lemma D and η_J ≥ η_min/2,
P(G_θ^c) ≤ e^{−cn} + 2Σ_{j≤J} exp(−c η_j^{m+2} n) ≤ 3 exp(−c_m θ^{3+6/m} n) (the dyadic sum is geometric once
x = c η_J^{m+2} n ≥ 1; for x < 1 the right side exceeds 1 after shrinking c_m; also absorb n < n_0(m) by c_m n_0(m) ≤ log 3).
On G_θ fix S with |S| ≤ θn² and let B := {Q : s_A(f;z_Q) < η_J}, |B| ≤ K_m η_min^m n² = K_m θ³ n².
- Components meeting ∪B: by (L3) with P = {z_Q : Q ∈ B}: ≤ C (K_m θ³ n²)^{1/3} n^{4/3} = C K_m^{1/3} θ n².
- Components meeting ∪(S∖B): ≤ Σ_{Q∈S∖B} K_0(f;z_Q) ≤ Σ_{Q∈S∖B} [C_10 + C_11 log₊M_36(z_Q) + C_11 log₊(1/s_A(z_Q))] by (L7).
  · Σ_{Q∈S} log₊M_36 ≤ (|S|/2) log(1 + Σ_Q M_36²/|S|) (Jensen) and Σ_Q M_36² ≤ C n²‖f‖² ≤ 4C n² (F1'); k ↦ k log(1 + a/k) is
    increasing, so this is ≤ C θ log(e/θ) n².
  · For Q ∉ B, s_A ≥ η_J; if s_A ∈ [η_j, η_{j−1}) then log(1/s_A) ≤ log(1/η_1) + j log 2. Hence
    Σ_{Q∈S∖B} log₊(1/s_A) ≤ θn² (1/m)log(1/θ) + Σ_{j≥1} j log2 · N_{η_{j−1}} ≤ θn² log(1/θ)/m + C K_m θ n² Σ_j j 2^{−(j−1)m}.
  Total ≤ C_m θ log(e/θ) n². ∎

**Where 3 + 6/m comes from.** (L3) turns |B| cells into ≲ |B|^{1/3} n^{4/3} components, so B must have ≲ θ³n² cells; by (L8) the
cells with s_A < η number ≈ η^m n², so η_min = θ^{3/m}; Lemma D at level η costs e^{−cη^{m+2}n}. Hence
θ^{(3/m)(m+2)} = θ^{3+6/m}. This is exactly the exponent in (P11) and, with θ ≍ ε/L, in (C).

## 3. One-sided stability lemma (the replacement of NS Lemma 3.1) — [proved here, given (P11)]

Let C_S be the constant in (F1'): #{Q : sup_{Q*}|g| ≥ λ} ≤ C_S n²‖g‖²/λ². Let A, C_E be as in Lemma U, C_m as in (P11).

**Lemma S.** Let m ≥ 3, ε ∈ (0,1), n ≥ n_0(m). Choose κ = κ_m ∈ (0,1) with 2C_m κ(2 + log(1/κ)) ≤ 1, then A' = A'_m with
A' ≥ A(3 + log(A'/κ)), and put
  θ := κε/L,  t := κε/(A'L²),  ρ² := θt²/(4C_S) = κ³ε³/(4C_S A'² L⁵).
Let E := {f singular} ∪ {Φ_t > A t log(e/t) n²} ∪ E_P(θ). Then P(E) ≤ 5 exp(−c'_m ε^{3+6/m} n / L⁵), and for every f ∉ E and
every g ∈ H_n with ‖g‖ ≤ ρ:  N(f+g) ≥ N(f) − εn².

Proof. (1) Parameter checks. log(e/t) = L + 2log L + log(A'/κ) ≤ L(3 + log(A'/κ)), so A t log(e/t) ≤ κε/L = θ by the choice of A'.
log(e/θ) = L + log L + log(1/κ) ≤ L(2 + log(1/κ)), so 2C_m θ log(e/θ) ≤ 2C_m κ(2+log(1/κ)) ε ≤ ε. Also t ≤ κ/A' < 1/2 (as
Lemma U requires) and t ≤ ε, so log(e/t) ≥ L.
(2) Deterministic step. Fix f ∉ E, ‖g‖ ≤ ρ. Put S' := {Q : inf_{Q*} s_f < t} (so |S'| = Φ_t ≤ θn²) and
S_g := {Q : sup_{Q*}|g| ≥ t/2} (so |S_g| ≤ 4C_S ρ² n²/t² = θn²). For a component Γ of Z(f):
 (a) if inf_{Γ_{+1/n}} s_f < t: pick x with d(x,Γ) < 1/n, s_f(x) < t, and y ∈ Γ nearest to x; the cell Q ∋ y has x ∈ Q*,
     so Q ∈ S' and Γ meets ∪S';
 (b) if inf_{Γ_{+1/n}} s_f ≥ t: with μ := 3t/4, ν := μn we have μ/ν = 1/n, W_Γ = Γ_{+1/n}, and on W_Γ, |f| > μ or |∇f| > ν.
     By (L2), Γ survives in Z(f+g) unless sup_{W_Γ}|g| ≥ 3t/4 > t/2; in that case (as in (a)) Γ meets a cell of S_g.
 Hence N(f+g) ≥ N(f) − #{Γ meets ∪S'} − #{Γ meets ∪S_g} ≥ N(f) − 2C_m θ log(e/θ) n² ≥ N(f) − εn², using (P11) for S', S_g
 (both of size ≤ θn²; the (P11) event is uniform in S, so data-dependent S', S_g are allowed). No cut-off of large components
 (NS's R ≍ 1/ε) is needed, because W_Γ is a 1/n-neighbourhood of Γ, not a disk.
(3) Probability. P{f singular} = 0 (F7). Lemma U(ii) with log(e/t) ≥ L: ≤ 2exp(−c t³ L n) = 2exp(−c κ³ ε³ n/(A'³L⁵)).
(P11): ≤ 3exp(−c_m (κε/L)^{3+6/m} n) ≤ 3exp(−c_m κ⁵ ε^{3+6/m} n/L⁵), using κ < 1, L ≥ 1 and 3 + 6/m ≤ 5 **(this is where m ≥ 3
is used)**. Since ε³ ≥ ε^{3+6/m}, P(E) ≤ 5exp(−c'_m ε^{3+6/m} n/L⁵). ∎

## 4. Proof of (C): concentration around the median — [proved here, given Lemma S]

X := N(f)/n², a_n a median: P{X > a_n} ≤ 1/2, P{X < a_n} ≤ 1/2 (only these two inequalities are used; any median works).
- Upper tail. F := {X > a_n + ε}. If h ∈ (F∖E)_{+ρ}, h = f + g with f ∈ F∖E, ‖g‖ < ρ, Lemma S gives N(h) ≥ N(f) − εn² > a_n n².
  So (F∖E)_{+ρ} ⊂ {X > a_n}, of probability ≤ 1/2 < 3/4, and (F5) gives P(F) ≤ 2e^{−cρ²n} + P(E). Note that E is removed
  *before* taking the neighbourhood, so no smallness of P(E) is needed here.
- Lower tail. G := {X < a_n − ε}. If h ∈ G_{+ρ}∖E, h = f' − g' with f' ∈ G, ‖g'‖ < ρ; Lemma S applied to (h, f' − h) gives
  N(f') ≥ N(h) − εn², so X(h) < a_n. Thus G_{+ρ} ⊂ {X < a_n} ∪ E, and if P(E) < 1/4 then P(G_{+ρ}) < 3/4 and P(G) ≤ 2e^{−cρ²n}.
  (This is exactly NS §3.1, whose display "N(f) < a_n²" is a typo for N(f) < a_n n².)
- Assembly. cρ²n = cκ³ε³n/(4C_SA'²L⁵) ≥ c''_m ε^{3+6/m} n/L⁵. If P(E) < 1/4: P{|X − a_n| > ε} ≤ 4e^{−cρ²n} + P(E)
  ≤ 9exp(−c_m ε^{3+6/m} n/L⁵). If P(E) ≥ 1/4, then 20exp(−c'_m ε^{3+6/m}n/L⁵) ≥ 1 and the bound is trivial with C'_m ≥ 20.
  For n < n_0(m) (where (L8) is not available) the bound is trivial once C'_m ≥ e^{c_m n_0(m)}.
So (C) holds for all n ≥ 1, ε ∈ (0,1), with c_m = min(c'_m, c''_m) and C'_m = max(20, e^{c_m n_0(m)}).
"Hence c(ε) = c_γ ε^{3+γ}": for γ > 0 take m ≥ 3 with 6/m ≤ γ/2; ε^{3+6/m}/L⁵ ≥ c_γ ε^{3+γ} on (0,1). Around a instead of a_n:
a_n → a (NS §4), so |a_n − a| ≤ ε/2 for n ≥ n_1(ε) and smaller n go into C(ε), as allowed in NOTE §2.

## 5. Proof of (A): c(ε) ≳ ε⁹/log²(e/ε) with absolute constants — [proved here; uses only (L2), (L3), Lemma U, (F1)–(F7)]

Replace (P11) by the deterministic (L3): every set S of ≤ θn² cells meets ≤ C_3 θ^{1/3} n² components (P = centres of S).
Parameters: θ_A := κε³ with 2C_3κ^{1/3} ≤ 1; t := κε³/(A'L) with A' ≥ A(4 + log(A'/κ)) (then log(e/t) ≤ L(4 + log(A'/κ)) and
A t log(e/t) ≤ θ_A); ρ² := θ_A t²/(4C_S) = κ³ε⁹/(4C_S A'² L²). E_A := {f singular} ∪ {Φ_t > A t log(e/t) n²}.
Step (2) of Lemma S verbatim gives N(f+g) ≥ N(f) − 2C_3 θ_A^{1/3} n² ≥ N(f) − εn² for f ∉ E_A, ‖g‖ ≤ ρ.
P(E_A) ≤ 2exp(−c t³ log(e/t) n) ≤ 2exp(−c t³ L n) = 2exp(−cκ³ε⁹n/(A'³L²)); Lévy costs e^{−cρ²n} = exp(−c ε⁹ n/L²).
§4 then gives P{|N/n² − a_n| > ε} ≤ C exp(−c ε⁹ n / log²(e/ε)) for all n ≥ 1, ε ∈ (0,1), with absolute C, c (no n_0 needed:
Lemma U and (L3) hold for every n). (A) is reproduced exactly, including the power log².

## 6. Proof of (V) from (C) — [proved here]

X := N/n² − a_n satisfies |X| ≤ C (N ≤ Cn² by (F3); 0 ≤ a_n ≤ C). Var N ≤ E(N − a_n n²)² = n⁴ ∫_0^C 2ε P{|X| > ε} dε.
Fix γ > 0; pick m ≥ 3 and δ > 0 with x := 6/m + δ ≤ 9γ/2, and p := 3 + 6/m. On (0,1), ε^p/L⁵ ≥ c_δ ε^{p+δ}, so
∫_0^1 2ε min(1, C'_m e^{−c ε^{p+δ} n}) dε ≤ C n^{−2/(p+δ)} (substitute u = ε n^{1/(p+δ)}); on [1,C], P{|X| > ε} ≤ P{|X| > 1/2}
≤ C'_m exp(−c_m 2^{−p} n / log⁵(2e)) (monotonicity in ε), negligible. Hence Var N ≤ C n^{4 − 2/(3+x)}, and
4 − 2/(3+x) = 10/3 + 2x/(3(3+x)) ≤ 10/3 + 2x/9 ≤ 10/3 + γ. So Var N(f_n) ≤ C_γ n^{10/3+γ}. ∎
(For comparison, NOTE §3: any exponent p gives Var N ≲ n^{4−2/p}; p = 3+ gives 10/3+ < 7/2.)

## 7. Exponent bookkeeping (where every power of ε and of L comes from)

| ingredient | (C) cost in the exponent | (A) cost |
|---|---|---|
| Lévy for N, radius ρ² ≍ θ t² | ε³/L⁵ | ε⁹/L² |
| unstable-cell count (Lemma U), t³ log(e/t) | ε³/L⁵ | ε⁹/L² |
| clustering (P11 at θ ≍ ε/L) | (ε/L)^{3+6/m} ≥ ε^{3+6/m}/L⁵ iff m ≥ 3 | not used ((L3) deterministic) |
| ‖f‖ ≤ 2, nonsingularity | e^{−cn}, 0 | same |

- ε³ (the "natural limit" of one-sided stability + Lévy): the adversary g with ‖g‖ = ρ can only reach components whose
  stability level is ≲ t, in ≲ ρ²n²/t² cells; the cells with level < t are ≲ t n² (Lemma U). Balancing θ ≍ ρ²/t² ≍ t ≍ ε gives
  ρ² ≍ ε³.
- The logs: one L from θ log(e/θ) in (P11) (θ ≍ ε/L), one more L from E Φ_t ≲ t log(e/t)n² (t ≍ θ/L ≍ ε/L²), so
  ρ² ≍ θt² ≍ ε³/L⁵; in (A), (L3) has no log, θ ≍ ε³, t ≍ ε³/L, ρ² ≍ ε⁹/L². Both claimed log powers (L⁵, L²) are reproduced
  exactly. (A Kac–Rice bound E Φ_t ≲ tn² would remove one L in each; not needed.)
- Comparison with NS ε^{15}: NS need disks of radius R/n with R ≍ 1/ε (to discard large components and to fit the
  disk-version of the stability claim), δR² ≪ ε for unstable disks with ≤ CR² components each, and a crude Taylor bound for the
  exceptional set; (L2) with W_Γ = Γ_{+1/n} removes R, Lemma U replaces the Taylor/γ argument, (L3)/(P11) replace CR² per disk.

## 8. Numerical sanity check of (L8) — [numerical; evidence only]
Script `/tmp/l8_check.py` (not saved in the repo): m points in the planar annulus 2 < |w| < 3 (radii 2.3/2.7 alternating).
Smallest eigenvalue of the J_0(|w_i − w_j|) Gram matrix: 2.6e-1 (m=3), 7.0e-3 (m=5), 1.2e-3 (m=8), 2.0e-7 (m=12), 6.4e-9 (m=16):
positive, but very ill-conditioned for large m, so C_m (≈ det^{−1/2}, about e^{35} at m=16) and hence c_m in (C) deteriorate
fast as m grows; this is allowed. The Legendre covariance P_n(cos d(x_i,x_j)) converges to it (max entry error ≈ 0.9/n).
At n = 3 (2n+1 = 7) and m ≥ 8 the covariance is singular (smallest eigenvalue ~1e-16), confirming that (L8) needs n ≥ n_0(m).

## 9. Verdicts and discrepancies

**(C) — VALID WITH FIXES (one minor, fully specified fix).** The level-2 reconstruction succeeded: (L2), (L3), (L8)
(for n ≥ n_0(m)), Lemma U, Lemma D and (P11) are proved above, (L7) is taken on trust (sketch in §2.3), and Lemma S + §4 give
exactly P{|N/n² − a_n| > ε} ≤ C'_m exp(−c_m ε^{3+6/m} n / log⁵(e/ε)) for all n ≥ 1, ε ∈ (0,1), including the restriction m ≥ 3 and
the power log⁵. The exponent 3+6/m = (3/m)(m+2) comes from (P11): the cube root in (L3) forces the "doubling" cells
(s_A < η) to be ≤ θ³n², i.e. η = θ^{3/m} by (L8), and Lemma D at level η costs e^{−cη^{m+2}n}; then θ ≍ ε/log(e/ε).
The bare ε³ comes from one-sided stability + Lévy (ρ² ≍ θt², θ ≍ t ≍ ε). The median is handled as in NS §3.1 (removing E before
taking the ρ-neighbourhood for the upper tail; P(E) < 1/4 for the lower tail; the remaining cases go into C'_m).
Fix: (L8) holds only for n ≥ n_0(m) (it is false for 2n+1 < m); with this restriction (P11) holds after shrinking c_m
(c_m n_0(m) ≤ log 3) and (C) after enlarging C'_m (C'_m ≥ e^{c_m n_0(m)}).

**(V) — VALID (given (C)).** Var N ≤ n⁴ ∫ 2ε P{|N/n² − a_n| > ε} dε ≤ C n^{4 − 2/(3+6/m+δ)}, and
4 − 2/(3+x) ≤ 10/3 + 2x/9; letting m → ∞, δ → 0 gives C_γ n^{10/3+γ}. Same dependence on (L7) as (C).

**(A) — VALID.** Fully reconstructed with absolute constants, using only (L2), (L3), Lemma U and the NS facts (F1)–(F7); it does
not use (L7), (L8) or (P11). Parameters θ ≍ ε³, t ≍ ε³/L, ρ² ≍ ε⁹/L² give exactly ε⁹/log²(e/ε).

Discrepancies / remarks (between the supplied statements and my reconstruction; the written proof was not seen):
1. (L8) as supplied has no restriction on n; it is false for 2n+1 < m (covariance of m point values has rank ≤ 2n+1;
   confirmed numerically). Needs n ≥ n_0(m). Harmless (fix above).
2. (L7) was not independently proved: taken on trust with a Green-function ("Bernstein index") + complexification sketch;
   the specific radius 36/n is unverified (any fixed radius works in (P11)). (C), (V) and (P11) depend on (L7); (A) does not.
3. (L2) is used only with one fixed pair (μ,ν) = (3t/4, 3tn/4), so W_Γ = Γ_{+1/n}; the flow proof also covers
   component-dependent pairs (disjoint annuli by uniqueness of integral curves). No cut-off of large components is needed.
4. The log powers (log⁵ in (C), log² in (A)) are exactly what the crude bound E Φ_t ≲ t log(e/t) n² in Lemma U produces;
   a Kac–Rice bound would save one log in each. This is not an error.
5. m ≥ 3 is used only to bound log^{3+6/m}(e/ε) ≤ log⁵(e/ε). The constant 3 in (P11) is cosmetic.
6. The constants c_m decay very fast in m (C_m in (L8) behaves like det^{−1/2} of an ill-conditioned Bessel Gram matrix). This is
   allowed by the statements.
7. NS 2009 typos (no effect): §3.1 "N(f) < a_n²" should read N(f) < a_n n²; Claim 3.3 "|∇f(x)| > ν" should read |∇F(x)| > ν.
