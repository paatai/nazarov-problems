# Blind reconstruction — target boundary-doubling-lipschitz (N099 = P132-Q1) — **level 1**

Role: blind reconstructor, level 1 (only hypotheses + claimed conclusions were given). Date: 2026-12-08.

Read: `targets/ROLES.md`; `NOTE.md` §§1–3 only (source quotations, definitions of (H_L), Lip(τ), H_h, N_h, S(h), known
results); the source paper `data/src/P132/DnodalArxiv.tex` (LMNN), §§2–3.4 (Definition 1, Remarks 1–2, Lemma 3
(star-shapedness), the subharmonicity remark (eq. (subh)), the Kukavica–Nyström lemma, Lemma 4 and its smoothing
argument). **Not read:** `NOTE.md` §§4–6, `constructor_A.md`, `audit_hostile.md`, `code_A/`, `code_hostile/`.
Scratch code: `code_blind/h4_constant.py` (evaluates the constant of H4; evidence for the constant only).

Verdicts (details in §7): **H1 VALID, H2 VALID, H3 VALID, H4 VALID (constant C = 32; sharp value of my method
29.44), H5 VALID.** H1 uses standard plane quasiconformal theory, which I cite (Carathéodory, Schwarz reflection,
quasiconformal maps of the plane are quasisymmetric). H4 uses the Kukavica–Nyström convexity for smooth star-shaped
domains, and I re-derive it in §4.2. Everything else is proved here from the hypotheses.

---------------------------------------------------------------------------------------------------------------------

## 0. Conventions and four common lemmas

Notation. For an open set D ⊂ ℝ^d, a function v ∈ C(D̄), y ∈ ℝ^d, s > 0: H_v(y,s) = ∫_{B(y,s)∩D} v²,
N_v(y,s) = log(H_v(y,2s)/H_v(y,s)), and M_v(y,s) = sup_{B(y,s)∩D}|v|. The domain D is always clear from context
(for the original problem D = Ω). In (H_L) we use the coordinates of the definition: x = 0, the isometry is the
identity, and Ω ∩ B = {y ∈ B : y_d > f(y')} with f L-Lipschitz on B^{d−1}(0,R), f(0) = 0. We extend f to an
L-Lipschitz function on ℝ^{d−1} (McShane extension) and write G_f = {y_d > f(y')}. Then Ω ∩ U = G_f ∩ U and
∂Ω ∩ U = graph(f) ∩ U for every open U ⊂ B. **Scale invariance:** if v_λ(y) = v(q + λy) on D_λ = (D − q)/λ, then
N_{v_λ}((y−q)/λ, s/λ) = N_v(y, s).

**Lemma 0.1 (subharmonic extension; sup vs. L²).** Let D be open, U ⊂ ℝ^d open, v ∈ C(D̄) harmonic in D, and v = 0
on ∂D ∩ U. Put w = v² on D ∩ U and w = 0 on U \ D. Then w is continuous and subharmonic in U. Consequently, if
B(y,2s) ⊂ U then (a) M_v(y,s)² ≤ H_v(y,2s)/|B(0,s)|, and (b) H_v(y,s) ≤ |B(0,s)| M_v(y,s)².

*Proof.* The function v₊ (= max(v,0) on D ∩ U and 0 on U \ D) is continuous on U, because v = 0 on ∂D ∩ U. It
satisfies the local sub-mean-value property. Where v₊ > 0 we are in D, and v₊ ≥ v with v harmonic. Where v₊ = 0
the property is trivial. So v₊ is subharmonic, and the same holds for v₋. Hence w = v₊² + v₋² is subharmonic,
because the square of a nonnegative subharmonic function is subharmonic. For z ∈ B(y,s) ∩ D,
v(z)² = w(z) ≤ |B(z,s)|⁻¹∫_{B(z,s)} w ≤ |B(0,s)|⁻¹ H_v(y,2s). This proves (a); (b) is trivial. ∎

**Lemma 0.2 (positivity, continuity, reduction to small radii).** Let (H_L) hold. Then 0 < H_h(y,s) < ∞ for
y ∈ Ω̄ and s > 0. The map (y,s) ↦ N_h(y,s) is continuous on Ω̄ × (0,∞) and N_h ≥ 0. Hence, with
K := ∂Ω ∩ B̄(0,R/4), which is a compact subset of B: S(h) < ∞ as soon as there is r_* > 0 with
sup{N_h(y,r) : y ∈ ∂Ω ∩ ¼B, 0 < r < r_*} < ∞. The same holds for any compact subset in place of K, and in
the cone settings below.

*Proof.* B(y,s) ∩ Ω is a nonempty open subset of the connected set Ω, and h ≢ 0 is real-analytic there, so
H_h(y,s) > 0. Also h is bounded on the compact set Ω̄ ∩ B̄(y,s), so H_h(y,s) < ∞. For (y,s) and (y',s') near
each other, |H_h(y,s) − H_h(y',s')| ≤ ‖h‖²_{L^∞(Ω∩B(y,s+1))} |B(y,s) Δ B(y',s')| → 0. Monotonicity of H in s gives
N ≥ 0. N_h is continuous, hence bounded, on the compact set K × [r_*, R/16] (note that B(y,R/8) ⊂ B for y ∈ K). ∎

**Lemma 0.3 (change of centre).** For any open D, v as above, and points z, w with |z − w| ≤ r/4:
N_v(z,r) ≤ N_v(w,r/2) + N_v(w,r) + N_v(w,2r).

*Proof.* B(z,2r) ⊂ B(w,4r) and B(z,r) ⊃ B(w,r/2), so
N_v(z,r) ≤ log(H_v(w,4r)/H_v(w,r/2)), which is the telescoping sum of the three terms. ∎

**Lemma 0.4 (soft compactness in a fixed cone).** Let T ⊂ ℝ^d be an open cone (λT = T for all λ > 0) that is
connected. Let 𝒦 ⊂ T̄ × (0,∞) be compact with B(z,2r) ⊂ B(0,24) for (z,r) ∈ 𝒦. For A ≥ 0 let 𝒢_A be the class of
g ∈ C(T̄ ∩ B(0,32)) that are harmonic in T ∩ B(0,32), satisfy g = 0 on ∂T ∩ B(0,32) and g ≢ 0, and satisfy
N_g(0,s) ≤ A for s ∈ {1,2,4,8,16}. Here N_g is computed in D = T ∩ B(0,32). Then
Ψ_{T,𝒦}(A) := sup{N_g(z,r) : g ∈ 𝒢_A, (z,r) ∈ 𝒦} < ∞, and Ψ_{T,𝒦} is nondecreasing in A.

*Proof.* Monotonicity in A is clear (𝒢_A increases). Suppose the supremum were infinite for some A. Then there are
g_n ∈ 𝒢_A and (z_n,r_n) ∈ 𝒦 with N_{g_n}(z_n,r_n) → ∞. Normalize H_{g_n}(0,1) = 1; N is invariant under this. Then
H_{g_n}(0,32) ≤ e^{5A}. By the sub-mean-value inequality for w of Lemma 0.1 (U = B(0,32)),
g_n(z)² ≤ |B(z,8)|⁻¹∫_{B(z,8)} w ≤ e^{5A}/|B(0,8)| for z ∈ T ∩ B(0,24). Interior
derivative estimates and Arzelà–Ascoli give a subsequence converging locally uniformly in T ∩ B(0,24) to a harmonic
g_∞, with (z_n,r_n) → (z_∞,r_∞) ∈ 𝒦 and r_∞ > 0. By dominated convergence (the indicators 1_{B(z_n,r_n)} converge
off the null set ∂B(z_∞,r_∞)), H_{g_n}(z_n,ρ r_n) → H_{g_∞}(z_∞,ρ r_∞) for ρ ∈ {1,2}, and H_{g_∞}(0,1) = 1. So
g_∞ ≢ 0. Since T ∩ B(0,24) is connected (T is a connected cone, hence T ∩ S^{d−1} is connected), g_∞ vanishes on
no nonempty open subset of it. So H_{g_∞}(z_∞,r_∞) > 0, and N_{g_n}(z_n,r_n) → N_{g_∞}(z_∞,r_∞) < ∞, a
contradiction. ∎
(Only interior convergence is used. The boundary condition enters only through the L^∞ bound of Lemma 0.1.)

**Lemma 0.5 (Lipschitz-graph cones).** Let T be an open cone with T ∩ B(0,ρ) = G_g ∩ B(0,ρ) for some ρ > 0 and some
Lipschitz g with g(0) = 0. Then g(λy') = λg(y') for |y'| small and λ ∈ (0,1]. The homogeneous extension ĝ is
Lipschitz with the same constant, and T = G_ĝ. In particular T is connected, 0 ∈ ∂T, ℝ^d \ T̄ ≠ ∅, and
Σ := T ∩ S^{d−1} is connected with S^{d−1} \ Σ̄ ≠ ∅. Hence λ₁(Σ) > 0.

*Proof.* Homogeneity follows from λ(T ∩ B(0,ρ)) = T ∩ B(0,λρ). A supergraph of a continuous function is connected,
and radial projection maps T onto Σ. For λ₁: if u ∈ H¹₀(Σ) had ‖u‖₂ = 1 and ∇u = 0, then u would be constant on the
connected sphere and 0 on the open set S^{d−1} \ Σ̄, which is impossible. Rellich compactness on S^{d−1} then
gives λ₁(Σ) = inf ‖∇u‖²/‖u‖² > 0. ∎

---------------------------------------------------------------------------------------------------------------------

## 1. H2 (exact cones): log H_h(0,e^t) is convex — **VALID**

Hypotheses: Σ ⊂ S^{d−1} open with λ₁(Σ) > 0, T = {tω : t > 0, ω ∈ Σ}, h ∈ C(T̄ ∩ B(0,R)) harmonic in
T ∩ B(0,R), h = 0 on ∂T ∩ B(0,R), h ≢ 0. (Σ need not be connected, and no regularity of ∂Σ is assumed.)

**Step 1 (local finite energy up to ∂T; Caccioppoli).** Let η ∈ C_c^∞(B(0,R)) and ε > 0, and put v_ε = (h − ε)₊.
The set {x ∈ T̄ ∩ supp η : h(x) ≥ ε} is compact and disjoint from ∂T, so it is a compact subset of T ∩ B(0,R).
Hence η²v_ε is Lipschitz with compact support in T ∩ B(0,R), and ∫∇h·∇(η²v_ε) = 0. Since ∇v_ε = 1_{h>ε}∇h, we get
∫η²|∇v_ε|² = −2∫ηv_ε∇v_ε·∇η ≤ 2(∫η²|∇v_ε|²)^{1/2}(∫v_ε²|∇η|²)^{1/2}, hence ∫η²|∇v_ε|² ≤ 4∫h²|∇η|². Letting
ε ↓ 0 (monotone convergence), doing the same for h₋, and noting that {h = 0, ∇h ≠ 0} is a null set, we obtain
∫_T η²|∇h|² ≤ 4∫_T h²|∇η|² < ∞.
Moreover χh ∈ H¹₀(T ∩ B(0,R)) for every χ ∈ C_c^∞(B(0,R)). Indeed, χ·sgn(h)(|h| − ε)₊ is Lipschitz with compact
support in T ∩ B(0,R), and it converges to χh in H¹ as ε ↓ 0: the difference is bounded by ε|χ|, and its gradient
is −χ1_{|h|≤ε}∇h + O(ε), which tends to 0 in L² by dominated convergence.

**Step 2 (spectral decomposition on Σ).** H¹₀(Σ) ⊂ H¹(S^{d−1}) embeds compactly in L²(Σ) (Rellich on the compact
sphere). So the Dirichlet Laplacian of Σ (Friedrichs) has an L²(Σ)-orthonormal eigenbasis φ_k ∈ H¹₀(Σ), with
∫_Σ ∇_ωφ_k·∇_ωw = λ_k∫_Σ φ_k w for w ∈ H¹₀(Σ), and 0 < λ₁ ≤ λ₂ ≤ … → ∞. Put a_k(s) = ∫_Σ h(sω)φ_k(ω)dω for
0 < s < R. The function a_k is continuous: h(s·) → h(s₀·) pointwise on Σ and h is bounded on compacta of
T̄ ∩ B(0,R). Parseval gives ∫_Σ h(sω)²dω = Σ_k a_k(s)² for every s.
By Step 1, ∂_s h ∈ L² on every annulus. Fubini plus integration by parts along rays (s ↦ h(sω) is smooth on (0,R)
for ω ∈ Σ) give the weak derivative a_k'(s) = ∫_Σ ∂_s h(sω)φ_k(ω)dω ∈ L²_loc(0,R).

**Step 3 (the ODE).** Fix ψ ∈ C_c^∞((0,R)) and put Ψ(sω) = ψ(s)φ_k(ω). Then Ψ ∈ H¹₀(T ∩ B(0,R)) and its support
lies in an annulus 𝒜. To see this, take w_j ∈ C_c^∞(Σ) with w_j → φ_k in H¹(Σ); then ψ(s)w_j(ω) → Ψ in H¹. By
Step 1, ∇h ∈ L²(T ∩ 𝒜), so the identity ∫∇h·∇Φ = 0 (valid for Φ ∈ C_c^∞(T ∩ B(0,R))) passes to Φ = Ψ. In polar
coordinates, ∇h·∇Ψ = ∂_s h ψ'φ_k + s^{−2}ψ ∇_ω h·∇_ωφ_k.
For the angular term, take χ ∈ C_c^∞(B(0,R)) with χ = 1 on 𝒜, and C_c^∞(T ∩ B(0,R)) ∋ u_j → χh in H¹ (Step 1).
Each u_j(s·) lies in C_c^∞(Σ), so
∫ψ(s)s^{d−3}∫_Σ ∇_ωu_j(s·)·∇_ωφ_k dω ds = λ_k ∫ψ(s)s^{d−3}∫_Σ u_j(s·)φ_k dω ds.
Letting j → ∞ (H¹ convergence on 𝒜) gives ∫ψ s^{d−3}∫_Σ ∇_ωh·∇_ωφ_k = λ_k∫ψ s^{d−3}a_k. Therefore
  0 = ∫_0^R [ s^{d−1}ψ'(s)a_k'(s) + λ_k s^{d−3}ψ(s)a_k(s) ] ds   for all ψ ∈ C_c^∞(0,R),
that is, (s^{d−1}a_k')' = λ_k s^{d−3}a_k in 𝒟'(0,R). The right side is continuous, so s^{d−1}a_k' agrees a.e. with
a C¹ function. Hence a_k ∈ C¹, then a_k ∈ C², and a_k'' + (d−1)s^{−1}a_k' − λ_k s^{−2}a_k = 0 classically. This is
an Euler equation whose indicial roots, of α² + (d−2)α − λ_k = 0, are
α_k = (−(d−2) + √((d−2)² + 4λ_k))/2 > 0 and β_k = −(d−2) − α_k < 0. They are distinct because λ_k > 0. So
a_k = A_k s^{α_k} + B_k s^{β_k}.
Since |a_k(s)| ≤ |Σ|^{1/2} sup_{T∩B(0,R/2)}|h| < ∞ for s < R/2, while s^{β_k} → ∞, we get B_k = 0.

**Step 4 (convexity).** By Tonelli and Step 3,
  H_h(0,r) = ∫_0^r s^{d−1} Σ_k A_k² s^{2α_k} ds = Σ_k c_k r^{μ_k},  with c_k = A_k²/(2α_k + d) ≥ 0, μ_k = 2α_k + d > 0.
This is finite for r < R, because h is bounded on T̄ ∩ B̄(0,r). It is > 0 because h ≢ 0 forces some A_k ≠ 0. With
F(t) := H_h(0,e^t) = Σ_k c_k e^{μ_k t}, Hölder's inequality gives, for θ ∈ (0,1),
F(θt₁ + (1−θ)t₂) = Σ (c_k e^{μ_k t₁})^θ (c_k e^{μ_k t₂})^{1−θ} ≤ F(t₁)^θ F(t₂)^{1−θ}.
So log F is convex on (−∞, log R). For a convex φ the increment t ↦ φ(t + log 2) − φ(t) is nondecreasing.
Therefore N_h(0,r) = log F(log r + log 2) − log F(log r) is nondecreasing on (0, R/2). ∎

*Remarks.* (i) λ₁ > 0 is used only to separate the indicial roots. For Σ = S^{d−1} the same argument (with the root
pair 0, −(d−2), or 1, log s when d = 2) gives the classical interior monotonicity: B(y,2ρ) ⊂ D implies
N_v(y,r) ≤ N_v(y,ρ) for r < ρ (LMNN eq. (4)), which is used in H1. (ii) Applied at a vertex q, the statement only
needs D ∩ B(q,ρ) = (q + T) ∩ B(q,ρ) for one ρ. N_h(q,·) is then nondecreasing on (0,ρ/2). This is how H2 enters
H3 and H5.

---------------------------------------------------------------------------------------------------------------------

## 2. H1 (d = 2, any L < ∞): S(h) < ∞ — **VALID**

Coordinates as in §0: B = B(0,R), Ω ∩ B = G_f ∩ B, ∂Ω ∩ B = graph(f) ∩ B, and f: ℝ → ℝ is L-Lipschitz. (For L ≥ 1,
Ω ∩ B and ∂Ω ∩ B may be disconnected; this plays no role.) Write ℍ for the upper half-plane and c(w) = w̄.

**Step 1 (a quasisymmetric uniformization of G_f).**
(a) G_f is simply connected and ≠ ℂ: it is homeomorphic to ℍ via (y₁,y₂) ↦ (y₁, y₂ − f(y₁)). Its boundary in the
sphere, graph(f) ∪ {∞}, is a Jordan curve. By the Riemann mapping theorem and Carathéodory's theorem (applied after a
Möbius map sending a point of ℂ \ Ḡ_f to ∞, which makes the domain a bounded Jordan domain), there is a conformal
F: ℍ → G_f that extends to a homeomorphism of the closures in the sphere. After an automorphism of ℍ we may assume
F(∞) = ∞, so F: ℍ̄ → Ḡ_f is a homeomorphism with F(ℝ) = graph(f).
(b) Let R(y₁,y₂) = (y₁, 2f(y₁) − y₂). It is an involution, fixes graph(f) pointwise, maps G_f onto {y₂ < f(y₁)},
and is bi-Lipschitz. A.e. DR = [[1,0],[2f'(y₁),−1]], with det DR = −1 and
‖DR‖²/|det DR| = (|f'| + √(1+f'²))² ≤ K_L := (L + √(1+L²))².
(c) Define F̃ = F on ℍ̄ and F̃ = R∘F∘c on {Im w < 0}. On ℝ both formulas agree, since F(ℝ) ⊂ graph(f) = Fix(R).
So F̃ is a continuous bijection ℂ → ℂ. It is proper (F(w) → ∞ as w → ∞), hence a homeomorphism. It is conformal
on ℍ. On {Im w < 0} it is locally Lipschitz, orientation-preserving (two orientation reversals), and satisfies
|DF̃|² ≤ K_L J_{F̃} a.e., by the chain rule (F∘c is a diffeomorphism and R is differentiable a.e.).
*Removability of ℝ:* for every square Q, ∫_{Q\ℝ}|DF̃|² ≤ K_L∫_Q J_{F̃} ≤ K_L|F̃(Q)| < ∞. On a.e. vertical line, F̃
is absolutely continuous on each side of ℝ, continuous across it, and has integrable derivative, hence absolutely
continuous on compact segments. Horizontal lines other than ℝ do not meet ℝ. So F̃ is ACL with L² partials, i.e.
F̃ ∈ W^{1,2}_loc(ℂ), with |DF̃|² ≤ K_L J_{F̃} a.e. Hence **F̃ is a K_L-quasiconformal homeomorphism of ℂ onto ℂ**,
and so is g := F̃^{−1}.
(d) *Cited theorem* (Gehring–Väisälä; see e.g. Astala–Iwaniec–Martin, *Elliptic PDE and quasiconformal mappings in
the plane*, Princeton 2009, Ch. 3, or Heinonen, *Lectures on analysis on metric spaces*, Springer 2001, Ch. 11): a
K-quasiconformal homeomorphism of ℂ onto ℂ is η-quasisymmetric with η = η_K depending only on K, i.e.
|g(z) − g(y)| ≤ η(|z−y|/|z'−y|)·|g(z') − g(y)| for all distinct y, z, z'. Fix η = η_{K_L}.

**Step 2 (reflection).** W₊ := g(Ω ∩ B) = g(G_f ∩ B) ⊂ ℍ is open, and u := h∘F̃ is harmonic in W₊. Let
E := g(∂Ω ∩ B) ⊂ ℝ; it is relatively open, because ∂Ω ∩ B is open in graph(f) = g^{−1}(ℝ). Then u is continuous on
W₊ ∪ E (h ∈ C(Ω̄)), and u = 0 on E. For t ∈ E we have F̃(t) ∈ B, so some disc B(t,ε) satisfies F̃(B(t,ε)) ⊂ B,
i.e. B(t,ε) ∩ ℍ ⊂ W₊ and B(t,ε) ∩ ℝ ⊂ E. By the Schwarz reflection principle for harmonic functions,
ũ := u on W₊, 0 on E, −u∘c on c(W₊) is harmonic on the open set W := W₊ ∪ E ∪ c(W₊). By oddness,
sup_{B(t,s)}|ũ| = sup_{B(t,s)∩ℍ}|u| for t ∈ ℝ and B(t,s) ⊂ W.

**Step 3 (bounded sup-doubling of ũ).** I := g(K), with K = ∂Ω ∩ B̄(0,R/4), is a compact subset of E. Choose
s₁ > 0 with B̄(t,2s₁) ⊂ W for all t ∈ I. For t ∈ I and s > 0, ũ ≢ 0 on B(t,s); otherwise h would vanish on a
nonempty open subset of Ω. Interior monotonicity (§1, Remark (i)) gives N_ũ(t,s) ≤ N_ũ(t,s₁) for s < s₁, and
N₁ := max_{t∈I} N_ũ(t,s₁) < ∞ by continuity (Lemma 0.2). For t ∈ I and s < s₁/2, Lemma 0.1 (for the subharmonic
ũ²) gives
M_ũ(t,2s)² ≤ H_ũ(t,4s)/|B(0,2s)| = e^{N_ũ(t,s)+N_ũ(t,2s)}H_ũ(t,s)/(4πs²) ≤ e^{2N₁}πs²M_ũ(t,s)²/(4πs²).
So M_ũ(t,2s) ≤ e^{N₁}M_ũ(t,s), and by iteration M_ũ(t,2^j s) ≤ e^{jN₁}M_ũ(t,s) whenever 2^j s < s₁.

**Step 4 (transfer through g).** Let y ∈ ∂Ω ∩ ¼B, t = g(y) ∈ I, and r < R/16. Put a(r) = min_{|z−y|=r}|g(z) − t| and
b(r) = max_{|z−y|=r}|g(z) − t|. Since g is a homeomorphism, B(t,a(r)) ⊂ g(B(y,r)) ⊂ B̄(t,b(r)). The first inclusion
holds because g(∂B(y,r)) = ∂g(B(y,r)) misses B(t,a(r)). The second holds because a compact set whose boundary lies in
a closed disc lies in that disc. Quasisymmetry, with |z−y| = 4r and |z'−y| = r, gives b(4r) ≤ η(4)a(r). Let
j := ⌈log₂(2η(4))⌉. By uniform continuity of g on compacta, there is r₂ ∈ (0,R/16] with 2^j b(r) < s₁ for all
y ∈ K and r ≤ r₂. Since B(y,4r) ⊂ B, we have Ω ∩ B(y,4r) = G_f ∩ B(y,4r) and h = u∘g there. Hence, for r ≤ r₂,
  M_h(y,4r) = sup_{g(B(y,4r))∩ℍ}|u| ≤ M_ũ(t,2b(4r)) ≤ M_ũ(t,2^j a(r)) ≤ e^{jN₁}M_ũ(t,a(r)) ≤ e^{jN₁}M_h(y,r).
Finally, by Lemma 0.1 in U = B, H_h(y,2r) ≤ |B(0,2r)|M_h(y,2r)² and H_h(y,r) ≥ |B(0,r/2)|M_h(y,r/2)². So for
r ≤ r₂ (apply the display with r/2 in place of r):
  N_h(y,r) ≤ log 16 + 2 log(M_h(y,2r)/M_h(y,r/2)) ≤ log 16 + 2jN₁.
Lemma 0.2 (with r_* = r₂) gives S(h) < ∞. ∎

*What is cited:* Riemann mapping; Carathéodory's extension theorem; Schwarz reflection for harmonic functions;
quasiconformal ⇒ quasisymmetric on ℂ (Step 1(d)); interior monotonicity of the doubling index (classical; also §1).
The removability of ℝ and the dilatation bound are proved in place. The bound depends on h through N₁ (and on L
through η). It is not of the (Q-quant) form, and I do not claim that.

---------------------------------------------------------------------------------------------------------------------

## 3. H3 (polyhedral, any d, any L): S(h) < ∞ — **VALID**

Idea: near every boundary point the domain is exactly a polyhedral cone. At the vertex, H2 gives monotonicity. Points
near the vertex but off its spine are handled by rescaling (the cone is dilation-invariant). Each rescaled point
sees a cone with fewer hyperplanes, so we induct. The bounded transition zone between scales is handled by the soft
compactness Lemma 0.4.

**3.1 Cone-structure lemma (CS).** Let D ⊂ ℝ^d be open, ζ ∈ ∂D, and ρ ∈ (0,∞]. Assume (a) D ∩ B(ζ,ρ) =
G_g ∩ B(ζ,ρ) for a continuous g (in suitable orthonormal coordinates), and (b) ∂D ∩ B(ζ,ρ) ⊂ ∪_{i≤m}(ζ + H_i) with
H_i linear hyperplanes. Then D ∩ B(ζ,ρ) = (ζ + C) ∩ B(ζ,ρ) for an open cone C with ∂C ⊂ ∪H_i, and
C = int cl(∪_{j∈J} Q_j) for a set J of chambers Q_j (connected components of ℝ^d \ ∪H_i).
*Proof.* Take ζ = 0. Each chamber Q_j is an open convex cone, so Q_j ∩ B(0,ρ) is connected. It misses ∂D, so it lies
in D or in ℝ^d \ D̄. Let J = {j : Q_j ∩ B(0,ρ) ⊂ D} and C := int cl(∪_J Q_j); C is an open cone.
(⊂) If y ∈ D ∩ B(0,ρ), a ball B(y,ε) ⊂ D ∩ B(0,ρ). Its points off the nowhere-dense set ∪H_i lie in chambers of J,
so B(y,ε) ⊂ cl(∪_J Q_j) and y ∈ C.
(⊃) Let y ∈ C ∩ B(0,ρ) with y ∉ D. If y ∈ ℝ^d \ D̄, a ball B(y,ε) ⊂ (ℝ^d \ D̄) ∩ C ∩ B(0,ρ) ⊂ cl(∪_J Q_j). Being
open, it meets some Q_j ∩ B(0,ρ) ⊂ D (j ∈ J), a contradiction. If y ∈ ∂D, then y_d = g(y'), and by continuity of g
the points y − te (e the vertical unit vector, t > 0 small) lie in (ℝ^d \ D̄) ∩ C ∩ B(0,ρ). This reduces to the previous case.
Finally ∂C ∩ B(0,ρ) = ∂D ∩ B(0,ρ) ⊂ ∪H_i, and dilation invariance gives ∂C ⊂ ∪H_i. ∎

**3.2 Polyhedral cones.** A *polyhedral cone* is a pair (T,𝒜): 𝒜 is a finite nonempty set of linear hyperplanes, T is
a Lipschitz-graph cone (as in Lemma 0.5), and ∂T ⊂ ∪𝒜. Put V := ∩𝒜.
(i) T + V = T and V ⊂ ∂T. By (CS) with ρ = ∞ and ζ = 0, T = int cl(∪_J Q_j). Every chamber is defined by strict
sign conditions on linear forms vanishing on V, hence is V-invariant. Then 0 ∈ ∂T gives V ⊂ ∂T.
(ii) For ζ ∈ ∂T let 𝒜_ζ := {H ∈ 𝒜 : ζ ∈ H} (nonempty, since ∂T ⊂ ∪𝒜) and ρ(ζ) := dist(ζ, ∪(𝒜 \ 𝒜_ζ)) ∈ (0,∞].
Then ∂T ∩ B(ζ,ρ(ζ)) ⊂ ∪_{H∈𝒜_ζ}(ζ + H). By (CS) and Lemma 0.5, T ∩ B(ζ,ρ(ζ)) = (ζ + T_ζ) ∩ B(ζ,ρ(ζ)) with
(T_ζ,𝒜_ζ) a polyhedral cone. If ζ ∉ V then |𝒜_ζ| < |𝒜|.

**3.3 Proposition P.** For every polyhedral cone (T,𝒜) there is a nondecreasing Φ_T: [0,∞) → [0,∞) with the
following property. Let h ∈ C(T̄ ∩ B(0,1)) be harmonic in T ∩ B(0,1), with h = 0 on ∂T ∩ B(0,1) and h ≢ 0, and
compute N in D = T ∩ B(0,1). Then
  N_h(z,r) ≤ Φ_T(N_h(0,1/4))   for all z ∈ ∂T ∩ B(0,1/128) and 0 < r < 1/128.
*Proof.* Induction on k = |𝒜| ≥ 1. Assume P holds for all polyhedral cones with fewer than k hyperplanes (vacuous for
k = 1). Let |𝒜| = k and M := N_h(0,1/4). By H2 at the vertex 0 (§1, Remark (ii)), N_h(0,·) is nondecreasing on
(0,1/2).
*Step 1 (spine points).* Let q ∈ V ∩ B(0,1/32) and 0 < r ≤ 1/8. Since T ∩ B(q,31/32) = (q + T) ∩ B(q,31/32),
N_h(q,·) is nondecreasing on (0,31/64) by H2. If r ≥ 4|q|, Lemma 0.3 with w = 0 gives
N_h(q,r) ≤ N_h(0,r/2) + N_h(0,r) + N_h(0,2r) ≤ 3M. If r < 4|q|, then N_h(q,r) ≤ N_h(q,4|q|) ≤ 3M. **So N_h ≤ 3M on
(V ∩ B(0,1/32)) × (0,1/8].**
*Step 2 (off-spine points).* Let z ∈ ∂T ∩ B(0,1/128) \ V, δ := dist(z,V) < 1/128, and z₀ := proj_V z. Then |z₀| ≤ |z|,
z − z₀ ⊥ V, and |z − z₀| = δ.
(2a) For 4δ ≤ r < 1/128, Lemma 0.3 with w = z₀ and Step 1 give N_h(z,r) ≤ 9M.
(2b) Now let r < 4δ. Put h̃(y) := h(z₀ + δy). Since T − z₀ = T = T/δ, h̃ is admissible on T ∩ B(0,32) (indeed on
T ∩ B(0,127)). Also N_h̃(0,s) = N_h(z₀,δs) ≤ 3M for s ≤ 16 by Step 1, so h̃ ∈ 𝒢_{3M} of Lemma 0.4. Moreover
z̃ := (z − z₀)/δ lies in the compact set Z := ∂T ∩ V^⊥ ∩ S^{d−1}, and N_h(z,r) = N_h̃(z̃,r/δ) with r/δ ∈ (0,4).
For each ζ ∈ Z we have ζ ∉ V, so (T_ζ,𝒜_ζ) has < k hyperplanes. Put ρ_ζ := min(1,ρ(ζ)). Take a finite subcover
B(ζ_l,ρ_l/128), l ≤ m, of Z, let s₀ := min_l ρ_l/128, and 𝒦 := (Z × [s₀,4]) ∪ {(ζ_l,ρ_l/4) : l ≤ m}. 𝒦 is
compact and satisfies B(z',2r') ⊂ B(0,9) for (z',r') ∈ 𝒦. Write Ψ := Ψ_{T,𝒦} from Lemma 0.4.
• If s := r/δ ∈ [s₀,4): N_h̃(z̃,s) ≤ Ψ(3M).
• If s < s₀: pick l with z̃ ∈ B(ζ_l,ρ_l/128). Apply the induction hypothesis to y ↦ h̃(ζ_l + ρ_l y) on
  T_{ζ_l} ∩ B(0,1), which is admissible because ζ_l + ρ_l(T_{ζ_l} ∩ B(0,1)) = T ∩ B(ζ_l,ρ_l). By scale invariance,
  and since all balls used lie in B(ζ_l,ρ_l),
  N_h̃(z̃,s) ≤ Φ_{T_{ζ_l}}(N_h̃(ζ_l,ρ_l/4)) ≤ Φ_{T_{ζ_l}}(Ψ(3M)).
Hence P holds with Φ_T(M) := max{9M, Ψ(3M), max_l Φ_{T_{ζ_l}}(Ψ(3M))}. This is nondecreasing and depends only on
(T,𝒜). For k = 1, ∂T ⊂ V, so Step 2 is vacuous. ∎

**3.4 Proof of H3.** Let P₁,…,P_m be affine hyperplanes with ∂Ω ∩ B ⊂ ∪P_i, and let K := ∂Ω ∩ B̄(0,R/4). For z ∈ K
let ρ(z) := min{R/2, dist(z, ∪{P_i : z ∉ P_i})} > 0. Then B(z,ρ(z)) ⊂ B, Ω ∩ B(z,ρ(z)) = G_f ∩ B(z,ρ(z)), and
∂Ω ∩ B(z,ρ(z)) ⊂ ∪_{z∈P_i}(z + H_i) with H_i := P_i − z linear. By (CS) and Lemma 0.5,
Ω ∩ B(z,ρ(z)) = (z + T_z) ∩ B(z,ρ(z)) with (T_z,{H_i : z ∈ P_i}) a polyhedral cone. Proposition P, applied to
y ↦ h(z + ρ(z)y), gives N_h(w,r) ≤ Φ_{T_z}(N_h(z,ρ(z)/4)) < ∞ for w ∈ ∂Ω ∩ B(z,ρ(z)/128) and
r < ρ(z)/128. Cover K by finitely many such balls B(z_l,ρ(z_l)/128). Then Lemma 0.2 with r_* := min_l ρ(z_l)/128
gives S(h) < ∞. ∎

---------------------------------------------------------------------------------------------------------------------

## 4. H4 (one-scale almost monotonicity, and the Dini consequence) — **VALID, with C = 32**

**Result obtained.** Under the H4 hypotheses (τ := τ_D(p,ρ) < 1/64):
  N_u(p,ρ) ≤ Λ(a(τ))·N_u(p,2ρ),  where Λ(a) := log((2+a)/(1−a)) / log((4−a)/(2+a)) and a(τ) := 8τ/(1+2τ).
Moreover **Λ(a(τ)) ≤ 1 + 32τ** for 0 ≤ τ < 1/64. The sharp value of my method is
sup_{τ<1/64}(Λ(a(τ)) − 1)/τ = 29.444…, attained as τ → 1/64 (`code_blind/h4_constant.py`). If the star-shapedness
centre is instead placed at height 17τρ, i.e. the lemma below is used in the whole ball B(p,17ρ), one gets a = 17τ and
the constant 80.28…. The claimed C = 84 is therefore true (weaker than what is proved here).

**4.1 Lemma S (star-shapedness; LMNN Lemma 3 in a slightly sharper form).** Let f be τ-Lipschitz on B^{d−1}(0,r'),
and U := {y ∈ B(0,r') : y_d > f(y')}. Let x₁ and σ > 0 satisfy B̄(x₁,σ) ⊂ B(0,r') and x_{1,d} − f(x₁') =: κ > 2τσ.
Then for every x₂ ∈ Ū ∩ B(x₁,σ) the segment [x₁,x₂) lies in U. In particular U ∩ B(x₁,σ) is star-shaped with
respect to x₁.
*Proof.* Let x₃ = θx₁ + (1−θ)x₂ with θ ∈ (0,1]. Then x₃ ∈ B(x₁,σ), and |x₁' − x₂'| < σ. We have
x_{3,d} ≥ θ(f(x₁') + κ) + (1−θ)f(x₂'), f(x₁') ≥ f(x₂') − τσ, and f(x₃') ≤ f(x₂') + τθσ. Hence
x_{3,d} − f(x₃') ≥ θ(κ − 2τσ) > 0. ∎

**4.2 Lemma KN (log-convexity in smooth star-shaped pieces; Kukavica–Nyström, as quoted in LMNN §3.2).** Let f_n be a
C^∞ τ-Lipschitz function, and let U_n, x₁, σ be as in Lemma S for f_n. Let Γ_n := {y ∈ B(0,r') : y_d = f_n(y')}.
Let v ∈ C(Ū_n) be harmonic in U_n, with v = 0 on Γ_n and v ≢ 0 on U_n ∩ B(x₁,σ). Then
t ↦ log ∫_{B(x₁,e^t)∩U_n} v² is convex on (−∞, log σ).
*Proof (the standard frequency argument, written out).* Translate x₁ to 0, and write B_s = B(0,s) and W = U_n ∩ B_σ.
By boundary Schauder theory (zero data on the smooth Γ_n, e.g. Gilbarg–Trudinger Lemma 6.18), v ∈ C²(U_n ∪ Γ_n), and
in particular v is C² up to Γ_n on B̄_σ. Put H_s(s) := ∫_{∂B_s∩U_n} v², D(s) := ∫_{B_s∩U_n} |∇v|², and
H(s) := ∫_{B_s∩U_n} v² = ∫_0^s H_s.
(a) H_s > 0 on (0,σ). If v vanished on ∂B_s ∩ U_n, the maximum principle in B_s ∩ U_n (v = 0 on all of its
boundary) would give v ≡ 0 there, hence on the connected star-shaped set W.
(b) w := v²1_{U_n} is C¹ in B_σ (since v = 0 and v ∈ C¹ up to Γ_n). So H_s'(s) = (d−1)H_s(s)/s + 2∫_{∂B_s∩U_n} v∂_r v.
For a.e. s, ∂B_s is transversal to Γ_n (Sard). For such s, Green's identity gives D(s) = ∫_{∂B_s∩U_n} v∂_r v, and
D'(s) = ∫_{∂B_s∩U_n}|∇v|².
(c) Rellich: div(x|∇v|² − 2(x·∇v)∇v) = (d−2)|∇v|². On Γ_n, ∇v = (∂_ν v)ν, so the boundary flux there is
−(x·ν)(∂_ν v)². Hence s D'(s) = (d−2)D(s) + 2s∫_{∂B_s∩U_n}(∂_r v)² + ∫_{Γ_n∩B_s}(x·ν)(∂_ν v)². By Lemma S
(segments from 0 to points of Γ_n ∩ B_σ lie in U_n except for the endpoint), x·ν ≥ 0 on Γ_n ∩ B_σ.
(d) Frequency: 𝒩(s) := sD/H_s is locally absolutely continuous (D is an integral and H_s is C¹ and positive). A.e.,
H_s²𝒩' = (D + sD')H_s − sDH_s' ≥ ((d−1)D + 2s∫(∂_r v)²)H_s − (d−1)DH_s − 2sD∫v∂_r v
= 2s(∫(∂_r v)²∫v² − (∫v∂_r v)²) ≥ 0, using (b), (c) and D = ∫v∂_r v; all integrals are over ∂B_s ∩ U_n. So 𝒩 is
nondecreasing, and 𝒩 ≥ 0.
(e) By (b), (log H_s(s))' = (d−1)/s + 2𝒩(s)/s. With s = e^u, H(e^t) = ∫_{−∞}^t e^{β(u)}du where
β(u) := log H_s(e^u) + u satisfies β' = d + 2𝒩(e^u). So β' is nondecreasing and ≥ d. Thus β is convex and
F(t) := ∫_{−∞}^t e^β ≥ ∫_{−∞}^t e^{β(t)+β'(t)(u−t)}du = e^{β(t)}/β'(t). The locally Lipschitz function
(log F)' = e^β/F has a.e. derivative e^β(β'F − e^β)/F² ≥ 0, so it is nondecreasing. Hence log H(e^t) = log F(t) is
convex. ∎

**4.3 Proof of the one-scale inequality.** The set of admissible τ' in the definition of τ_D(p,ρ) is an up-interval
in (0,1), because a τ'-Lipschitz function is τ''-Lipschitz for τ'' > τ'. So fix τ' ∈ (τ,1/64) with
∂D ∩ B(p,17ρ) ∈ Lip(τ'). Choose coordinates with p = 0, D ∩ B(0,17ρ) = {y_d > f(y')} ∩ B(0,17ρ), f τ'-Lipschitz,
and f(0) = 0. Fix a ∈ (a(τ'), 1/8). Since a > a(τ') ⇔ a > 2τ'(4 − a), we can choose σ with
(4−a)ρ < σ < min(4ρ, aρ/(2τ')). Put x₁ := aρe_d, so that x_{1,d} − f(0) = aρ > 2τ'σ, and B̄(x₁,σ) ⊂ B(0,5ρ).
*Smoothing (LMNN, proof of Lemma 4).* Let ε_n ↓ 0 and f_n := f∗φ_{ε_n} + τ'ε_n on B^{d−1}(0,16ρ). Then f_n is C^∞,
τ'-Lipschitz, and f ≤ f_n ≤ f + 2τ'ε_n. Let U_n := {y ∈ B(0,16ρ) : y_d > f_n(y')} ⊂ D ∩ B(0,17ρ). Every y ∈ Γ_n
lies in D̄ within distance 2τ'ε_n of (y',f(y')) ∈ ∂D ∩ B(0,17ρ), where u = 0. Hence δ_n := sup_{Γ_n}|u| → 0, by
uniform continuity of u on the compact set D̄ ∩ B̄(0,17ρ).
U_n is bounded and satisfies the exterior cone condition, hence is Dirichlet-regular. Let u_n be the solution of the
Dirichlet problem with data sgn(u)(|u| − δ_n)₊ on ∂U_n (⊂ D̄); this data vanishes on Γ_n. By the maximum principle,
|u − u_n| ≤ δ_n on Ū_n and |u_n| ≤ M₀ := max_{D̄∩B̄(0,17ρ)}|u|. For every ball B(y,s) ⊂ B(0,16ρ),
|∫_{B(y,s)∩U_n}u_n² − H_u(y,s)| ≤ 2M₀δ_n|B(y,s)| + M₀²|{f < y_d ≤ f_n} ∩ B(0,16ρ)| → 0.
For large n, x_{1,d} − f_n(0) ≥ aρ − 2τ'ε_n > 2τ'σ. Lemma S applies to f_n, and Lemma KN applies to v = u_n (which is
≢ 0 on B(x₁,σ) for large n, by the convergence just shown and u ≢ 0 on the domain D).
With r₁ = (1−a)ρ < r₂ = (2+a)ρ < r₃ = (4−a)ρ < σ, convexity gives, for u_n and then in the limit n → ∞ (all limits
are positive, as in Lemma 0.2, since D is connected and u ≢ 0):
  log(H_u(x₁,r₂)/H_u(x₁,r₁)) ≤ Λ(a)·log(H_u(x₁,r₃)/H_u(x₁,r₂)),  with Λ(a) = log(r₂/r₁)/log(r₃/r₂).
Using B(x₁,r₁) ⊂ B(0,ρ), B(0,2ρ) ⊂ B(x₁,r₂), and B(x₁,r₃) ⊂ B(0,4ρ):
  N_u(p,ρ) ≤ log(H_u(x₁,r₂)/H_u(x₁,r₁)) ≤ Λ(a)·log(H_u(x₁,r₃)/H_u(x₁,r₂)) ≤ Λ(a)·N_u(p,2ρ).
Let a ↓ a(τ') and τ' ↓ τ (Λ is continuous) to get N_u(p,ρ) ≤ Λ(a(τ))N_u(p,2ρ).
*Constant.* For 0 ≤ a ≤ a(1/64) = 0.1212…, the inequalities log(1+x) ≤ x and −log(1−x) ≤ x/(1−x) give
log((2+a)/(1−a)) ≤ log 2 + (1/2 + 1/(1−a))a ≤ log 2 + 1.6381a and
log((4−a)/(2+a)) ≥ log 2 − (1/2 + (1/4)/(1−a/4))a ≥ log 2 − 0.7579a ≥ 0.6012. Hence Λ(a) − 1 ≤ 2.396a/0.6012 ≤ 3.99a.
With a(τ) ≤ 8τ this gives Λ(a(τ)) ≤ 1 + 31.92τ ≤ 1 + 32τ. ∎

**4.4 The consequence.** Assume (H_L) and τ_Ω(x₀,t) ≤ τ̄(t) < 1/64 for x₀ ∈ ∂Ω ∩ ¼B and t ≤ ρ₀ ≤ R/100, with
I := ∫_0^{ρ₀}τ̄(t)dt/t < ∞. *No monotonicity of τ̄ is needed.*
(a) t ↦ τ_Ω(x₀,t) is nondecreasing, because restricting f to B^{d−1}(0,17t) shows Lip(τ) in B(x₀,17t') implies
Lip(τ) in B(x₀,17t) for t < t'. Hence τ_Ω(x₀,t) ≤ τ̂(t) := inf_{t≤t'≤ρ₀} τ̄(t'). τ̂ is nondecreasing (so measurable),
τ̂ ≤ τ̄ < 1/64, and ∫_0^{ρ₀}τ̂ dt/t ≤ I.
(b) For x₀ ∈ ∂Ω ∩ ¼B and t ≤ ρ₀ we have B(x₀,17t) ⊂ B(0,0.42R) ⊂ B, so h = 0 on ∂Ω ∩ B(x₀,17t). By 4.3,
N_h(x₀,t) ≤ (1 + 32τ̂(t))N_h(x₀,2t).
(c) For r ≤ ρ₀/2 let m ≥ 1 with 2^m r ∈ (ρ₀/2,ρ₀]. Monotonicity of τ̂ gives
τ̂(2^i r) ≤ (log 2)^{−1}∫_{2^i r}^{2^{i+1}r} τ̂(t)dt/t. Hence
  N_h(x₀,r) ≤ ∏_{i<m}(1 + 32τ̂(2^i r))·N_h(x₀,2^m r) ≤ e^{32I/log 2}·sup{N_h(y,s) : y ∈ K, s ∈ [ρ₀/2,ρ₀]},
which is finite by Lemma 0.2. Lemma 0.2 (r_* = ρ₀/2) gives S(h) < ∞. ∎

---------------------------------------------------------------------------------------------------------------------

## 5. H5 (Lipschitz-graph cones, Dini-flat off the spine): S(h) < ∞ — **VALID**

Setting: x = 0 is the centre of B = B(0,R), and Ω ∩ B = T ∩ B with T a Lipschitz-graph cone, so Lemma 0.5 applies:
T is connected, λ₁(T ∩ S^{d−1}) > 0, and 0 ∈ ∂T. V := S(T) is the spine; T + V = T, so V ⊂ ∂T. Let c₁ and ω̄ be as
in the hypothesis, and put J := ∫_0^{c₁}ω̄(u)du/u < ∞ and K := ∂Ω ∩ B̄(0,R/4).

**Step 1 (spine).** For q ∈ V with |q| ≤ R/4: Ω ∩ B(q,3R/4) = T ∩ B(q,3R/4) = (q + T) ∩ B(q,3R/4). By H2,
N_h(q,·) is nondecreasing on (0,3R/8). Put M_V := sup{N_h(q,R/8) : q ∈ V ∩ B̄(0,R/4)} < ∞ (Lemma 0.2). Then
N_h(q,s) ≤ M_V for all such q and all 0 < s ≤ R/8.

**Step 2 (below the flatness scale: H4 iterated).** Let p ∈ ∂Ω ∩ ¼B \ V and δ := dist(p,V) ∈ (0,R/4). For
t ≤ c₁δ ≤ δ/32 we have B(p,17t) ⊂ B(0,R/4 + 17R/128) ⊂ B. Hence Ω ∩ B(p,17t) = T ∩ B(p,17t), h = 0 on
∂Ω ∩ B(p,17t), and τ_Ω(p,t) = τ_T(p,t) ≤ ω̄(t/δ) < 1/64. By 4.3, N_h(p,t) ≤ (1 + 32ω̄(t/δ))N_h(p,2t). For
r ≤ c₁δ/2 take m ≥ 1 with 2^m r ∈ (c₁δ/2, c₁δ]. Since ω̄ is nondecreasing,
ω̄(2^i r/δ) ≤ (log 2)^{−1}∫_{2^i r/δ}^{2^{i+1}r/δ} ω̄(u)du/u, so
  (∗)  N_h(p,r) ≤ K₁·sup{N_h(p,s) : c₁δ/2 ≤ s ≤ c₁δ},  with K₁ := exp(32J/log 2), for all r ≤ c₁δ/2.

**Step 3 (points far from the spine, δ ≥ δ₀ := R/1000).** Let
M₁ := sup{N_h(y,s) : y ∈ K, c₁δ₀/2 ≤ s ≤ R/16} < ∞ (Lemma 0.2). Since [c₁δ/2, c₁δ] ⊂ [c₁δ₀/2, R/16], (∗) gives
N_h(p,r) ≤ K₁M₁ for r ≤ c₁δ/2, and N_h(p,r) ≤ M₁ for c₁δ/2 < r < R/16.

**Step 4 (points near the spine, δ < δ₀).** Let p₀ := proj_V p. Then |p₀| ≤ |p| < R/4, |p − p₀| = δ, and p − p₀ ⊥ V.
(4a) For 4δ ≤ r < R/16, Lemma 0.3 (w = p₀) and Step 1 (2r ≤ R/8) give N_h(p,r) ≤ 3M_V.
(4b) Let h̃(y) := h(p₀ + δy). Since T − p₀ = T = T/δ and B(p₀,750δ) ⊂ B, h̃ is admissible on T ∩ B(0,750). Also
N_h̃(0,s) = N_h(p₀,δs) ≤ M_V for s ≤ 16 (δs ≤ R/8), so h̃|_{T∩B(0,32)} ∈ 𝒢_{M_V}. Moreover
p̃ := (p − p₀)/δ ∈ Z := ∂T ∩ V^⊥ ∩ S^{d−1}, which is compact. Lemma 0.4 with 𝒦 := Z × [c₁/2, 4] gives
N_h(p,r) = N_h̃(p̃,r/δ) ≤ Ψ_{T,𝒦}(M_V) for c₁δ/2 ≤ r ≤ 4δ. By (∗), N_h(p,r) ≤ K₁Ψ_{T,𝒦}(M_V) for r < c₁δ/2.

**Conclusion.** For every p ∈ ∂Ω ∩ ¼B and r < R/16 (spine points by Step 1):
N_h(p,r) ≤ max{3M_V, Ψ_{T,𝒦}(M_V), K₁Ψ_{T,𝒦}(M_V), K₁M₁, M₁} < ∞. ∎

*Remarks.* (i) Only the summability Σ_i ω̄(2^i r/δ) ≤ J/log 2 is used. It needs ω̄ nondecreasing, which is assumed.
For a general ω̄ one can use the trick of 4.4(a), since τ_T(p,·) is itself nondecreasing. (ii) The mechanism is the
same as in H3. Exact monotonicity holds at the spine (H2). Off the spine, at scales below c₁·dist, the one-scale
defects are summable (H4); above 4·dist one recentres at the spine (Lemma 0.3). The bounded log-width transition
zone is handled by the dilation-invariant compactness Lemma 0.4. (iii) The bound depends on h through M_V and M₁, so
the result is qualitative, not of the (Q-quant) form.

---------------------------------------------------------------------------------------------------------------------

## 6. Observations for the coordinator (independent of any comparison)

1. **H4 constant.** My method gives C = 32 rigorously (sharp value of the method 29.444). It comes from putting the
   star-shapedness centre at height a(τ)ρ with a(τ) = 8τ/(1+2τ), which is the minimal height compatible with
   star-shapedness on a ball of radius just above (4 − a)ρ. Only B(p,5ρ) of the Lipschitz ball B(p,17ρ) is used. With
   the centre at height 17τρ the same computation gives 80.28 ≤ 84. So the claimed C = 84 is correct but not optimal.
2. **H4 consequence.** The hypothesis "∫τ̄ dt/t < ∞" suffices *without* monotonicity of τ̄, because t ↦ τ_Ω(x₀,t) is
   automatically nondecreasing (4.4(a)). If τ̄ were not measurable, read the integral as an upper integral.
3. **H2** needs neither connectedness of Σ nor any regularity of ∂Σ. Finite energy up to ∂T comes from Caccioppoli
   applied to (h − ε)₊ (Step 1). λ₁(Σ) > 0 only separates the indicial roots. Continuity of h at the vertex
   (h ∈ C(T̄ ∩ B(0,R))) is what kills the singular branch s^{β_k}.
4. **H3** needs no smallness of L. The graph property enters only through the cone-structure lemma (CS), where it
   excludes boundary points inside the selected union of chambers. The induction is on the number of hyperplanes
   through the vertex.
5. **Lemma 0.4** (soft compactness for dilation-invariant geometries) is the device that handles the bounded
   transition zones in H3 and H5. It gives no explicit dependence on N.
6. **H1** depends on plane quasiconformal theory, which is cited, not reproved: qc ⇒ quasisymmetric on ℂ. The
   reflection extension and its dilatation K_L = (L + √(1+L²))² are proved in place. The method is intrinsically
   two-dimensional.
7. None of H1–H5 answers (Q_L) for d ≥ 3 with general Lipschitz boundary, and nothing here claims it.

## 7. Verdicts (level 1)

| Statement | Verdict | Key idea | External results used |
|---|---|---|---|
| H1 (d = 2, any L) | **VALID** | Riemann map of ℍ onto the supergraph G_f, quasiconformally extended by the reflection (y₁,y₂) ↦ (y₁,2f(y₁)−y₂). It is quasisymmetric, so images of discs are comparable discs. Odd Schwarz reflection of h∘F plus interior monotonicity bounds the sup-doubling at the real line. Transfer via quasisymmetry and sup/L² comparison (Lemma 0.1), then compactness. | Riemann mapping, Carathéodory, Schwarz reflection, qc ⇒ η_K-quasisymmetric (Gehring–Väisälä), interior monotonicity |
| H2 (exact cones) | **VALID** | Caccioppoli gives h ∈ H¹_loc up to ∂T and χh ∈ H¹₀. Expanding in Dirichlet eigenfunctions of Σ, the coefficients solve an Euler ODE; boundedness at the vertex gives a_k = A_k s^{α_k}. Then H(0,r) = Σc_k r^{μ_k}, which is log-convex in log r by Hölder. | Rellich compactness on S^{d−1}, spectral theorem |
| H3 (polyhedral) | **VALID** | Cone-structure lemma: locally Ω is exactly a polyhedral cone. Induction on the number of hyperplanes: H2 at spine points; Lemma 0.3 above 4·dist(spine); rescaling to the unit sphere of V^⊥, a finite cover by lower cones (induction hypothesis), and compactness Lemma 0.4 in between. | none beyond §0–§1 |
| H4 (one scale + Dini consequence) | **VALID, C = 32** | Star-shapedness of D ∩ B(x₁,σ) about x₁ = p + a(τ)ρe_d (Lemma S). Kukavica–Nyström log-convexity for smoothed domains (re-derived via Almgren frequency and Rellich), LMNN smoothing/limit, ball inclusions; Λ(a(τ)) ≤ 1 + 32τ. Consequence: product of (1 + 32τ̂(2^i r)) bounded via ∫τ̂ dt/t, with τ̂ the monotone envelope. | Boundary Schauder regularity, exterior-cone Dirichlet regularity, Sard |
| H5 (Dini-flat cones) | **VALID** | H2 at spine points; off the spine, H4 iterated for scales ≤ c₁·dist with summable defects; Lemma 0.3 above 4·dist; the transition zone [c₁/2,4]·dist by rescaling about the spine projection and compactness Lemma 0.4. | as for H2 and H4 |

Level recorded: **1** (no lemma statements were supplied; no file of the other roles was read).
