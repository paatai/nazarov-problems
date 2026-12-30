Curated by Paata Ivanisvili

# N082, third folder (constructor B): blind reconstruction

Level 1: only the statements file and `problems/N082-*/problem.tex` were read (no Level 2 request). Skeleton saved 29 Dec 2026 18:58 PT.

| Statement | Status |
|---|---|
| 1 | PROVED (Sections 1–5) |
| 1' | PROVED (Sections 1–5) |
| 2 | PROVED (Sections 10–13) |
| 2' | PROVED (Sections 10–13) |
| 3 | PROVED (Section 6) |
| 4 | PROVED (Section 9) |
| 5 | PROVED (Section 7) |
| 6 | PROVED (Section 8) |

**Answer to the questions of the statements file.** All eight statements are correct as formulated; no further hypothesis is needed. Proof ideas (complete proofs below):
- **1, 1'** (Sections 1–5). u is prescribed near a Jordan domain G by a holomorphic "stopped walk" g (many frequencies): in the conformal coordinate of G, 2∂u = f̂₀e^g with the angle θ̂ of ∇u close to ±π/2 at most boundary points, and log|Ψ′| = ±M(angle − θ₀) for the conformal map Ψ onto G. If u∘h^{−1} is harmonic, the maximum principle for ±θ₁ ± M^{−1}log|∇U| in the conformal coordinate of h(G) needs only ONE of the two Lipschitz bounds and quasiconformality. For M → ∞: in the limit ∇U is not turned against ∇u₀ in the wrong direction, so the flux of ∇U is ≤ the flux of ∇u₀ < 0; but it is 0.
- **2, 2'** (Sections 10–13). First-order dual version with M = c′log(1/|λ|), quadratic errors O(|λ|^{1+s}); a C¹ quadratic spline sums the one-sided bounds of finitely many triangles; F ≈ 1 on another disc gives |∇log φ| = O(κ) there without any assumption on φ.
- **3** (Section 6). Baire category from 1' and compactness.
- **4** (Section 9). Infinitely many hyperbolic scales, square function estimate for φ/φ₀, copies of 1' in all Whitney boxes, boundary quasisymmetry of h.
- **5** (Section 7). Blow-up at the scale 1/N; a harmonic function whose zero set is one bi-Lipschitz line is linear.
- **6** (Section 8). F close to log|z−p| and to arg(z−p) in slit discs; then h_φ is close to a radial stretch.

*Relation to (A1), (A3).* (A1) is contained in Proposition 5 (Section 5, last remark); Statements 1, 1' are not contained in (A1) (one bound only). Statement 2 contains (A3) for constants 1+M|λ| with M fixed and |λ| small (for q = λ, and for all φ); it is not contained in (A3). Statement 3(b) would follow from (A1) only with "|Dh| or |D(h^{−1})| unbounded" instead of "both unbounded". Statements 4, 5, 6 are not contained in (A1), (A3).

*Order of the constants.* Section 4: K, L, φ, u₀ → M → (compact arcs, C_M, τ, arcs I_i, ε′, δ₁, N′) → n(M); then M → ∞. Sections 10–13: q₀ → z₁, 𝐰, ρ₁*, ρ₀ → spline, triangles → C₇ → c′ → C₈, C₉, C₁₀ → c → λ₀.

*Quoted theorems:* compactness, quasisymmetry and good approximation of qc maps (Lehto–Virtanen, Ch. II, IV), Teichmüller–Wittich–Belinskii (ib., V.6), Becker's and Nehari's univalence criteria, Lax–Malgrange approximation, L^p-theory of elliptic equations and of the Beurling transform (‖B‖_{L^p} ≤ Cp), Harnack, Fatou, Janiszewski.

*Numerical checks (only of algebra):* the pointwise identity behind (12.1), the cancellation (11.1)–(11.2), the spline identity of Section 13 (exact rational arithmetic) — all confirmed. Programs: `n082_B_blind_code/check_identities.py`, `n082_B_blind_code/check_spline.py`.

---

## 0. Conventions and standard facts

(0.1) *Orientation.* If V is harmonic, so is z ↦ V(z̄). So h may be replaced by h̄ (complex conjugate) and **all quasiconformal (qc) maps below are orientation preserving**. With u = F/φ the equation is div(φ²∇u) = 0, i.e. Δu = −2∇log φ·∇u, and conversely F = φu solves ΔF+qF = 0. For real u: 2∂_z u = u_x − iu_y.

(0.2) *Compactness.* Let Ω be a domain, a ≠ b in Ω. The K-qc embeddings h: Ω → ℂ with h(a) = 0, |h(b)| = 1 form a sequentially compact family (locally uniform convergence), and h_n → h implies h_n^{−1} → h^{−1} locally uniformly on h(Ω) (every compact E ⊂ h(Ω) lies in h_n(Ω) for large n) [Lehto–Virtanen, Ch. II.5]. The same holds for K-qc maps of 𝔻 onto 𝔻 with h(0) = 0, and for those that fix three given points of 𝕋 = ∂𝔻; these are equicontinuous on 𝔻̄ together with their inverses, and η-quasisymmetric on 𝔻̄ with η = η_K.

(0.3) *One-sided bounds pass to limits.* If |Dh_n| ≤ L a.e. in an open set D, then h_n is L-Lipschitz on each disc in D, hence so is lim h_n, and |Dh| ≤ L a.e. in D. If |D(h_n^{−1})| ≤ L a.e. in h_n(D), then for each disc B ⋐ h(D) h_n^{−1} is L-Lipschitz on B for large n; so |D(h^{−1})| ≤ L a.e. in h(D). If u_n → u locally uniformly in an open set G and u_n∘h_n^{−1} is harmonic in h_n(G), then u∘h^{−1} is harmonic in h(G).

(0.4) *Gradients.* Let u ∈ C¹(G), U = u∘h^{−1} ∈ C¹(h(G)), h qc. At a.e. point ∇u = (Dh)^T(∇U)∘h. By continuity: |Dh| ≤ L a.e. in G ⟹ |∇u| ≤ L|∇U|∘h everywhere in G; |D(h^{−1})| ≤ L a.e. in h(G) ⟹ |∇U|∘h ≤ L|∇u| everywhere in G.

(0.5) *Approximation* (Lax 1956, Malgrange 1956; q ∈ C^∞(𝔻) is enough). If 𝖪 ⊂ 𝔻 is compact and 𝔻∖𝖪 is connected, every solution of ΔF+qF = 0 in a neighbourhood of 𝖪 is a uniform limit on 𝖪 (with all derivatives on compact subsets of the interior) of solutions in 𝔻. (Proof: a distribution ν with support in 𝖪 that annihilates all solutions in 𝔻 is ν = Δw+qw with w ∈ 𝓔′(𝔻); by unique continuation w = 0 in 𝔻∖𝖪; so ⟨ν,F⟩ = ⟨w,ΔF+qF⟩ = 0.) The same is true with any disc instead of 𝔻, and in ℂ.

(0.6) *Becker's criterion.* If b is holomorphic in 𝔻 and (1−|w|²)|b′(w)| ≤ k < 1, then Ψ(w) = ∫_0^w e^b is univalent in 𝔻 and has a ((1+k)/(1−k))-qc extension to ℂ.

---

## 1. Lemma 1: a holomorphic function that stops near the boundary of a convex set

Notation: |E| = length of E ⊂ 𝕋; for an arc J ⊂ 𝕋, J^s = {te^{iθ}: e^{iθ} ∈ J, 1−s ≤ t ≤ 1}. Fix three points ζ_−, ζ_+, ζ_0 ∈ 𝕋; 𝓕_K = the K-qc homeomorphisms of 𝔻 onto 𝔻 (extended to 𝔻̄) that fix them. By (0.2) there is c = c(K) ∈ (0,1) with |Φ(P′)| ≥ c|Φ(P)| for Φ ∈ 𝓕_K and all arcs P′ ⊂ P ⊂ 𝕋 with |P′| ≥ |P|/32.

**Lemma 1.** Let K ≥ 1, ε′ > 0, δ₁ ∈ (0,1). There is N′ = N′(K,ε′,δ₁) ∈ ℕ with the following property. Let W ∋ 0 be an open convex set contained in a horizontal strip of height π, 0 < τ ≤ dist(0,∂W)/10, ε′ ≤ τ/2, and I ⊂ 𝕋 an open arc. For all δ₂ ∈ (0,1), k₀ ∈ ℕ there are g ∈ C^∞(𝔻̄), holomorphic in 𝔻, and a finite family 𝒥 of closed arcs J ⊂ I with disjoint interiors such that
- (i) g(𝔻̄) ⊂ W, dist(g,∂W) ≥ τ on 𝔻̄, |g| ≤ N′ε′+1, g(w) = O(w^{k₀}) at 0; |g(w)| ≤ δ₂ if |w| ≤ 1−δ₂ or w/|w| ∉ I; |∂_θ g| ≤ δ₂ on 𝕋∖I;
- (ii) (1−|w|²)|g′(w)| ≤ 2ε′ in 𝔻;
- (iii) for J ∈ 𝒥 there is g_J ∈ W with dist(g_J,∂W) ≤ 2τ and |g−g_J| ≤ δ₂ on J^{|J|};
- (iv) |Φ(I∖⋃𝒥)| ≤ δ₁ for every Φ ∈ 𝓕_K.

*Proof.* **Blocks.** For χ ∈ C^∞(𝕋;[0,1]) with Fourier coefficients χ̂(l) and even ω ∈ ℕ let P_ω[χ](w) = Σ_{l ≥ −ω/2} χ̂(l)w^{l+ω}. For w = te^{iθ}, 0 < t ≤ 1,
 |χ(e^{iθ})w^ω − P_ω[χ](w)| ≤ t^ω(Σ_{l<−ω/2}|χ̂(l)| + Σ_{l≥−ω/2}|χ̂(l)||1−t^l|) ≤ C_χ/ω, C_χ = 4Σ|l||χ̂(l)|, (1.1)
because t^ω(1−t^l) ≤ l t^ω(1−t) ≤ l/ω for l ≥ 0, and t^ω(t^{−|l|}−1) ≤ |l|t^{ω/2}(1−t) ≤ 2|l|/ω for −ω/2 ≤ l < 0. On 𝕋 the θ-derivative of χe^{iωθ}−P_ω[χ] is at most (6/ω)Σl²|χ̂(l)|. So these errors are as small as we like if ω is large, depending on χ.

**Construction.** Let m₀ = ⌊2π/ε′⌋+1, c₂ = c(K)², N′ = m₀n′ with 2π(1−c₂^{m₀})^{n′} ≤ δ₁/2. Let I′ ⊂ I be a closed arc with |Φ(I∖I′)| ≤ δ₁/2 for all Φ ∈ 𝓕_K (equicontinuity). Let η_k > 0, Ση_k ≤ min(δ₂,ε′,1)/100. Start: g₀ = 0, 𝒥₀ = ∅, 𝒟₀ = {I′}, ℓ₀ = |I′|. For k = 1,…,N′ choose successively:
- (a) χ_k ∈ C_c^∞(int I′;[0,1]), χ_k = 0 on ⋃𝒥_{k−1}, χ_k = 1 at the points of I′ whose distance to ⋃𝒥_{k−1} ∪ (𝕋∖I′) is ≥ ℓ_{k−1}/4;
- (b) an even ω_k so large that the errors in (1.1) and the errors of the derivative are ≤ η_k for χ_k; 2π/ω_k ≤ ℓ_{k−1}/100; 2ω_k^{−1/2}max|g′_{k−1}| ≤ η_k; (1−½ω_k^{−1/2})^{ω_k} ≤ η_k; ω_k ≥ 2k₀; (1−δ₂)^{ω_k} ≤ η_k; put g_k = g_{k−1}+ε′P_{ω_k}[χ_k];
- (c) a partition 𝒟_k of I′, refining 𝒟_{k−1}, into closed arcs of equal length ℓ_k, with 4ℓ_k max_{𝔻̄}|g′_k| ≤ η_k and ℓ_kω_k ≤ 2π/32;
- (d) 𝒥_k = 𝒥_{k−1} ∪ {J ∈ 𝒟_k: J ⊄ ⋃𝒥_{k−1}, dist(g_k(x),∂W) < 2τ for some x ∈ J} ("stopped arcs"); 𝒜_k = {J ∈ 𝒟_k: J ⊄ ⋃𝒥_k} ("active arcs").

Put g = g_{N′}, 𝒥 = 𝒥_{N′}. By refinement every J ∈ 𝒟_k lies in an arc of 𝒥_k or is active, and active arcs have interiors disjoint from ⋃𝒥_k.

**Distance to ∂W.** *Claim: dist(g_k(x),∂W) ≥ 2τ−ε′−2Σ_jη_j ≥ τ and g_k(x) ∈ W for all x ∈ 𝕋, k ≤ N′.* If x ∉ I′, all χ_j vanish at x and |g_k(x)| ≤ Ση_j. Let x ∈ I′. As long as x lies in an active arc of time k−1, g_{k−1}(x) ∈ W has distance ≥ 2τ from ∂W and |g_k(x)−g_{k−1}(x)| ≤ ε′+η_k. If x lies in an arc of 𝒥_{k−1}, then χ_k(x) = 0 and |g_k(x)−g_{k−1}(x)| ≤ η_k; so after the stopping time the value changes by at most Ση_j. ∎(Claim)

(i) {v ∈ W: dist(v,∂W) ≥ τ} is closed and convex; by the claim and Poisson's formula g(𝔻̄) lies in it. |g| ≤ Σ(ε′+η_k) ≤ N′ε′+1. The lowest power of w in P_{ω_k} is ω_k/2 ≥ k₀. If |w| ≤ 1−δ₂, then |P_{ω_k}[χ_k](w)| ≤ (1−δ₂)^{ω_k}+η_k ≤ 2η_k; if w/|w| ∉ I it is ≤ η_k; the same for the derivative on 𝕋∖I. Sum over k.

(ii) Let t = 1−|w|. If t ≥ ω_k^{−1/2}, then |P_{ω_k}[χ_k]| ≤ (1−t/2)^{ω_k}+η_k ≤ 2η_k on the disc B(w,t/2), so (1−|w|²)|P_{ω_k}[χ_k]′(w)| ≤ 2t·2η_k/(t/2) = 8η_k. Let k be the largest index with t < ω_k^{−1/2} (if there is none, all terms are of the first kind). Then (1−|w|²)|g′_{k−1}(w)| ≤ 2t max|g′_{k−1}| ≤ η_k; (1−|w|²)|P_{ω_k}[χ_k]′(w)| ≤ 1+η_k by Schwarz–Pick, since |P_{ω_k}[χ_k]| ≤ 1+η_k; the terms j > k give ≤ 8η_j. Altogether ≤ η_k+ε′(1+η_k)+8ε′Σ_jη_j ≤ 2ε′ (recall Ση_j ≤ ε′/100 and ε′ ≤ τ/2 ≤ π/40).

(iii) Let J ∈ 𝒥_j∖𝒥_{j−1}, x ∈ J with dist(g_j(x),∂W) < 2τ, g_J := g_j(x). By (c) |g_j−g_J| ≤ η_j on J^{|J|}. For k > j, χ_k = 0 on J, so |g_k−g_{k−1}| ≤ η_k on J^{1} by (1.1). Hence |g−g_J| ≤ Ση_k ≤ δ₂ on J^{|J|}.

(iv) Let Φ ∈ 𝓕_K, ν(E) = |Φ(E)|. *Claim: ν(⋃𝒜_{j+m₀}) ≤ (1−c₂^{m₀})ν(⋃𝒜_j).* Let J₀ ∈ 𝒜_j, 𝒢_j = {J₀}. For l = j,…,j+m₀−1 let 𝒢_{l+1} consist of the stopped arcs of 𝒢_l (those in 𝒥_l) and of all J′ ∈ 𝒟_{l+1} that lie in the middle half of an active J ∈ 𝒢_l and satisfy |ω_{l+1}θ−π/2| ≤ π/4 (mod 2π) for all e^{iθ} ∈ J′. In the middle half of J the full periods P of e^{iω_{l+1}θ} fill an arc of length ≥ |J|/4 (by 2π/ω_{l+1} ≤ ℓ_l/100), which has ν-measure ≥ cν(J); in each period P the admissible J′ fill an arc of length ≥ |P|/4−2ℓ_{l+1} ≥ |P|/8, of ν-measure ≥ cν(P). So ν(⋃𝒢_{l+1}) ≥ c²ν(⋃𝒢_l), and ν(⋃𝒢_{j+m₀}) ≥ c₂^{m₀}ν(J₀). On such a J′ we have χ_{l+1} = 1 (the middle half of the active arc J has distance ≥ ℓ_l/4 from ⋃𝒥_l ∪ (𝕋∖I′)), hence Im g_{l+1} ≥ Im g_l+ε′/√2−η_{l+1} ≥ Im g_l+ε′/2 there. If an arc of 𝒢_{j+m₀} were active, then at its points Im g_{j+m₀} ≥ Im g_j+m₀ε′/2 > Im g_j+π, which is impossible because both values lie in W. So 𝒢_{j+m₀} ⊂ 𝒥_{j+m₀}, i.e. ν(J₀∩⋃𝒜_{j+m₀}) ≤ (1−c₂^{m₀})ν(J₀). Sum over J₀ (end points have ν-measure 0). ∎(Claim)

Since I′ ∈ 𝒜₀ (0 has distance ≥ 10τ from ∂W), ν(⋃𝒜_{N′}) ≤ (1−c₂^{m₀})^{n′}2π ≤ δ₁/2, and I∖⋃𝒥 ⊂ (I∖I′) ∪ ⋃𝒜_{N′}. ∎

---

## 2. Two more lemmas

**Lemma 2 (the function that prescribes log|Ψ′|).** Let C ≥ 4, c ∈ (−π/2,π/2), W_{C,c} = {v ∈ ℂ: Re v < C, |Im v+c| < π/2}. There are an absolute constant C₀ and a holomorphic B_{C,c} on W_{C,c}, continuous on the closure, with Q = Re B_{C,c}: |B′| ≤ C₀; −π/2 ≤ Q+c ≤ π/2; Q+c = π/2 at all boundary points v with Im v+c > −π/2; 0 ≤ Q(0) ≤ 13e^{−C/2}.

*Proof.* Let σ ∈ C^∞(ℝ;[0,1]) be nondecreasing, σ = 0 on (−∞,0], σ = 1 on [1,∞). Let Q be the bounded harmonic function in W_{C,c} with boundary values π/2−c on the upper and on the right side and −π/2−c+πσ(Re v−C+2) on the lower side. Q−(π/2−c) vanishes on the right side; by odd reflection it extends to a bounded harmonic function in the strip |Im v+c| < π/2, whose boundary values are 0 on the upper line and a fixed smooth function (up to translation) with bounded derivatives on the lower line. So |∇Q| ≤ C₀, C₀ absolute, and B = Q+iQ̃ exists (W_{C,c} is simply connected). Q−Im v has boundary values 0 on the horizontal sides for Re v ≤ C−2 and values in [0,π] elsewhere. The harmonic function E(v) = √2π e^{(Re v−C+2)/2}cos((Im v+c)/2) is ≥ 0 on the closure and ≥ π for Re v ≥ C−2. So 0 ≤ Q−Im v ≤ E; at v = 0 this is the last claim. ∎

**Lemma 3 (rigidity where u is nearly constant along the boundary).** Let K ≥ 1, τ′ ∈ (0,1). There is τ₀ = τ₀(K,τ′) > 0 such that: if Φ ∈ 𝓕_K, û ∈ C¹(𝔻̄) is real, Û = û∘Φ^{−1} is harmonic in 𝔻, x ∈ 𝕋, a > 0, s₀ > 0 and
 |iw·2∂_wû(w)+ia| ≤ τ₀a for w ∈ 𝔻̄, |w−x| ≤ s₀, (2.1)
then there is s₁ ∈ (0,s₀) such that for ξ = Φ((1−s)x), 0 < s ≤ s₁, we have ∂_wÛ(ξ) ≠ 0 and arg(iξ·2∂_wÛ(ξ)) is within τ′ of −π/2+2πℤ.

*Proof.* Otherwise for every n there are Φ_n, û_n, x_n, a_n, s_{0,n} with (2.1) for τ₀ = 1/n and s_n ≤ min(s_{0,n},1)/n for which the conclusion fails at ξ_n = Φ_n((1−s_n)x_n). By rotations we may assume x_n = Φ_n(x_n) = 1. Let 𝔪(ζ) = (i−ζ)/(i+ζ), a conformal map of the upper half plane ℍ onto 𝔻 with 𝔪(0) = 1, 𝔪(∞) = −1, 𝔪′/𝔪 = 2i/(1+ζ²). With t_n = s_n/(2−s_n), 𝔪(it_n) = 1−s_n. Put λ_n = |𝔪^{−1}(ξ_n)|, Φ̃_n = λ_n^{−1}𝔪^{−1}∘Φ_n∘𝔪(t_n·): ℍ → ℍ. Then Φ̃_n(0) = 0, |Φ̃_n(i)| = 1, λ_n → 0 and Φ̃_n(∞) = λ_n^{−1}𝔪^{−1}(Φ_n(−1)) → ∞ by equicontinuity of Φ_n and Φ_n^{−1}. After reflection in ℝ, a subsequence converges uniformly on the sphere to a K-qc map Φ̃ with Φ̃(0) = 0, Φ̃(∞) = ∞, Φ̃(ℍ) = ℍ. Let û*_n(ζ) = (û_n(𝔪(t_nζ))−û_n(1))/(2a_nt_n). With w = 𝔪(t_nζ), dw/w = 2it_ndζ/(1+t_n²ζ²) and (2.1), dû*_n = Re[(−i+O(1/n))dζ/(1+t_n²ζ²)] for |ζ| ≤ n/3; so û*_n → Im ζ locally uniformly on ℍ̄. Hence Û*_n := û*_n∘Φ̃_n^{−1} → Im Φ̃^{−1} locally uniformly on ℍ̄. The limit is harmonic and positive in ℍ and vanishes on ℝ, so it is c Im ζ with c > 0. Therefore 2∂_ζÛ*_n(Φ̃_n(i)) → −ic. But Û*_n(ζ) = (Û_n(𝔪(λ_nζ))−const)/(2a_nt_n), so 2∂_ζÛ*_n(ζ) = [iξ·2∂_wÛ_n(ξ)]·λ_n/(a_nt_n(1+λ_n²ζ²)) with ξ = 𝔪(λ_nζ); at ζ = Φ̃_n(i), ξ = ξ_n, the argument of the bracket tends to −π/2 (mod 2π), a contradiction. ∎

---

## 3. Lemma 4: domains G_n and solutions u_n with prescribed boundary oscillation

**Macroscopic model.** Let φ > 0 be a smooth solution near B̄(z₀,2r), u₀ a solution of div(φ²∇u₀) = 0 in B(z₀,2r), û₀(w) = u₀(z₀+rw), φ₀(w) = φ(z₀+rw) for |w| < 2, f̂₀ = 2∂_wû₀ (all smooth near 𝔻̄). Assume
 (M) ∇û₀ ≠ 0 on 𝔻̄; ∂_θû₀ > 0 on the open arc 𝒜₊ ⊂ 𝕋 from ζ_− to ζ_+ (counterclockwise), ∂_θû₀ < 0 on 𝒜₋ = 𝕋∖(𝒜₊∪{ζ_±}); ∮_𝕋 ∂_ρû₀ dθ < 0.
Let κ_S be the conformal map of 𝔻 onto S = {0 < Im ζ < 1} with ζ_± ↦ ±∞ and 𝒜₊ ↦ ℝ, 𝒜₋ ↦ ℝ+i. Then iwκ_S′ > 0 on 𝒜₊, < 0 on 𝒜₋. For a real C¹ function v put θ_v = arg(2∂_wv/κ_S′) (argument of ∂_xv−i∂_yv in the coordinate x+iy = κ_S(w)). Since iw·2∂_w v = ∂_θv+iρ∂_ρv, on 𝒜₊∪𝒜₋ we have ±∂_θv = |∇v|cos θ_v (+ on 𝒜₊). Put θ₀ := θ_{û₀} ∈ (−π/2,π/2) on 𝒜₊∪𝒜₋.

**Lemma 4.** Let g_n, b_n ∈ C^∞(𝔻̄) be holomorphic in 𝔻, |g_n|,|b_n| ≤ 𝒩, g_n → 0 and b_n → 0 locally uniformly in 𝔻, g_n = O(w^n), (1−|w|²)|b_n′| ≤ ½. Let E ⊂ 𝒜₊∪𝒜₋ be a finite union of closed arcs, ‖g_n‖_{C¹(𝕋∖E)} → 0, and cos(θ₀+Im g_n) ≥ c_* > 0 on E. Put Ψ_n(w) = z₀+r∫_0^w e^{b_n}, G_n = Ψ_n(𝔻). Then for n ≥ n₀: Ψ_n is univalent, Ψ_n → z₀+rw uniformly on 𝔻̄, G_n ⊂ B(z₀,3r/2), and there is a solution u_n of div(φ²∇u_n) = 0 in G_n such that û_n = u_n∘Ψ_n ∈ C^∞(𝔻̄), ∂_θû_n > 0 on 𝒜₊, ∂_θû_n < 0 on 𝒜₋, û_n → û₀ uniformly on 𝔻̄, ∇û_n → ∇û₀ locally uniformly in 𝔻, and sup_{𝔻̄}|2∂_wû_n − f̂₀e^{g_n}| → 0.

*Proof.* (1) By (0.6) Ψ_n extends to a 3-qc map of ℂ; Ψ_n(0) = z₀ and Ψ_n′ → r locally uniformly in 𝔻. By (0.2) subsequences converge locally uniformly in ℂ to 3-qc maps equal to z₀+rw on 𝔻, hence on 𝔻̄.

(2) *Boundary values.* F̂₀(w) := iwf̂₀(w) is smooth; Re F̂₀ = ∂_θû₀ on 𝕋, and Re(F̂₀e^{g_n}) = ±|F̂₀|e^{Re g_n}cos(θ₀+Im g_n) (+ on 𝒜₊). Let X_n = F̂₀(e^{g_n}−1), h_n = Re X_n on 𝕋; ϖ ∈ C_c^∞(𝒜₊∪𝒜₋;[0,1]), ϖ = 1 near E; 0 ≤ ϖ₂ ∈ C_c^∞(𝒜₊), ∫ϖ₂dθ = 1; m_n = ∫_𝕋ϖh_n dθ. Let β_n(ζ_−) = û₀(ζ_−), ∂_θβ_n = ∂_θû₀+ϖh_n−m_nϖ₂. The coefficients c_k of e^{g_n}−1 vanish for k < n and have ℓ²-norm ≤ e^𝒩+1; |F̂₀^(l)| ≤ C(1+|l|)^{−3} (Fourier coefficients on 𝕋). So the coefficient of X_n at −j, j ≥ 0, is ≤ C Σ_{k≥n}|c_k|(j+k)^{−3} ≤ C′(j+n)^{−2}, and
 Σ_{j≥0}|X̂_n(−j)| → 0. (3.1)
Since ‖(1−ϖ)h_n‖_{C¹} → 0, we get m_n = 2πRe X̂_n(0)−∫(1−ϖ)h_n → 0. The primitives Σc_ke^{ikθ}/(ik) of e^{g_n}−1 tend to 0 uniformly; by partial integration β_n → û₀ uniformly. For large n: on E, ±∂_θβ_n ≥ c_*e^{−𝒩}min_E|F̂₀|−C|m_n| > 0; on (supp ϖ∪supp ϖ₂)∖E, |∂_θβ_n−∂_θû₀| → 0 uniformly; elsewhere ∂_θβ_n = ∂_θû₀. So β_n is monotone as claimed for û_n.

(3) *The harmonic correction.* Let 𝓌_n be harmonic in 𝔻 with 𝓌_n = β_n−û₀ on 𝕋, and H_n = 2iw∂_w𝓌_n: holomorphic, H_n(0) = 0, Re H_n = ϖh_n−m_nϖ₂ on 𝕋. *Claim: sup_{𝔻̄}|H_n − F̂₀(e^{g_n}−1)| → 0.* Let Y_n be the holomorphic function whose Taylor coefficients of index j ≥ 1 are X̂_n(j), Y_n(0) = 0. By (3.1) Y_n−X_n → 0 uniformly on 𝕋. The function H_n−Y_n is holomorphic, vanishes at 0 and has real part −(1−ϖ)h_n−m_nϖ₂+Re Σ_{j≥0}X̂_n(−j)e^{−ijθ} on 𝕋. A real v ∈ C¹(𝕋) satisfies Σ|v̂(j)| ≤ |v̂(0)|+2‖v′‖_{L²}; with (3.1) the sum of the moduli of all Fourier coefficients of this real part tends to 0, hence H_n−Y_n → 0 uniformly on 𝔻̄. It remains to compare Y_n with F̂₀(e^{g_n}−1) in 𝔻. Let e₀ > 0, l₀ with Σ_{|l|>l₀}|F̂₀^(l)| ≤ e₀, p(w) = Σ_{|l|≤l₀}F̂₀^(l)w^l. For n > l₀, p·(e^{g_n}−1) is holomorphic in 𝔻 and on 𝕋 it differs from Y_n by ≤ e₀(e^𝒩+1)+o(1); so the same holds in 𝔻. There is δ′ > 0 with |p−F̂₀| ≤ 2e₀ on 1−δ′ ≤ |w| ≤ 1. On |w| ≤ 1−δ′ both F̂₀(e^{g_n}−1) and p(e^{g_n}−1) tend to 0 uniformly (for the second: w^{−l₀}(e^{g_n}−1) is holomorphic; use the maximum principle and g_n → 0 on |w| = 1−δ′). As e₀ is arbitrary, the claim follows.

(4) *The solution.* φ_n := φ∘Ψ_n → φ₀ uniformly on 𝔻̄ and locally in C¹(𝔻); |∇log φ_n| ≤ Cre^𝒩. Let û_n ∈ C^∞(𝔻̄) be the solution of Δû_n+2∇log φ_n·∇û_n = 0 in 𝔻, û_n = β_n on 𝕋, and u_n = û_n∘Ψ_n^{−1}, a solution of div(φ²∇u_n) = 0 in G_n (conformal invariance). R_n := û_n−û₀−𝓌_n vanishes on 𝕋 and
 ΔR_n+2∇log φ_n·∇R_n = −2∇(log φ_n−log φ₀)·∇û₀−2∇log φ_n·∇𝓌_n =: ρ_n.
|∇𝓌_n| = |H_n/w| is bounded (maximum principle) and tends to 0 locally uniformly by the claim. So ρ_n is bounded and tends to 0 locally uniformly, hence in L⁴(𝔻). The L⁴-theory with bounded drift (Gilbarg–Trudinger, Thms 9.1 and 9.13; the constant depends only on the bound of the drift) gives ‖R_n‖_{W^{2,4}} ≤ C‖ρ_n‖_{L⁴} → 0, so ‖R_n‖_{C¹(𝔻̄)} → 0. Therefore 2∂_wû_n = f̂₀+H_n/(iw)+o(1) = f̂₀e^{g_n}+o(1) uniformly for ½ ≤ |w| ≤ 1; for |w| ≤ ½, H_n/w → 0 and g_n → 0 uniformly. Finally |û_n−û₀| ≤ max|β_n−û₀|+|R_n| → 0, and ∇û_n → ∇û₀ locally uniformly. ∎

---

## 4. Proposition 5: open sets G without good maps

**Proposition 5.** Let (M) of Section 3 hold, K ≥ 1, L < ∞. Let 𝓗 be a family of K-qc embeddings of B(z₀,2r) into ℂ such that every sequence in 𝓗 has a subsequence converging locally uniformly to a K-qc embedding. For each t ∈ {a,b} there are a Jordan domain G with Ḡ ⊂ B(z₀,2r) and a solution u of div(φ²∇u) = 0 in G such that no h ∈ 𝓗 satisfies: u∘h^{−1} is harmonic in h(G), and [t = a: |Dh| ≤ L a.e. in G; t = b: |D(h^{−1})| ≤ L a.e. in h(G)].

*Proof.* Put ι = +1 for t = b, ι = −1 for t = a. We construct (G_M,u_M) for all large M ∈ ℕ and show that one of them has the property. 

**Step 1: parameters for given M** (chosen in this order; s = +1 for arcs in 𝒜₊, s = −1 for arcs in 𝒜₋; 𝒜_{±1} := 𝒜_±).
1. Compact arcs 𝒜_±^M ⊂ 𝒜_± with |Φ(𝕋∖(𝒜₊^M∪𝒜₋^M))| ≤ 1/M for all Φ ∈ 𝓕_K (equicontinuity).
2. C_M = 6log M+4; τ₀ = τ₀(K,1/M) from Lemma 3; τ = τ_M ≤ min(1/M, τ₀/100, 1/20·min_{𝒜_±^M}(π/2−|θ₀|)).
3. Open arcs I_1,…,I_m with disjoint closures in 𝒜₊^M∪𝒜₋^M, osc_{I_i}θ₀ ≤ τ/4, |Φ((𝒜₊^M∪𝒜₋^M)∖⋃I_i)| ≤ 1/M for all Φ ∈ 𝓕_K; c_i ∈ θ₀(I_i); s_i = the sign of I_i. Sets W_i = {ιRe v < C_M, |Im v+c_i| < π/2}. By Lemma 2, composed with v ↦ −v̄ (if ι = −1) and v ↦ v̄ (if s_i = −1, with c replaced by −c_i) and conjugation of the values, there are holomorphic B_i on W_i, Q_i = Re B_i, with |B_i′| ≤ C₀ and
 −π/2 ≤ Q_i+s_ic_i ≤ π/2; Q_i+s_ic_i = π/2 at v ∈ ∂W_i with s_i(Im v+c_i) > −π/2; 0 ≤ Q_i(0) ≤ 13e^{−C_M/2} ≤ 2M^{−3}. (4.1)
4. ε′ = min(τ/2, 1/(40C₀M)), δ₁ = 1/(mM), N′ = N′(K,ε′,δ₁) from Lemma 1.
5. For n ∈ ℕ: g^{(i)}, 𝒥^{(i)} from Lemma 1 with W_i, τ, I_i, δ₂ = 1/n, k₀ = n (dist(0,∂W_i) ≥ 10τ by 2.); g_n = Σ_ig^{(i)}, b_n = ιMΣ_i(B_i(g^{(i)})−B_i(0)).

*The hypotheses of Lemma 4 hold for large n*, E = ⋃Ī_i, 𝒩 = MC₀(N′ε′+2)+1: at each w at most one of the g^{(i)}(w) has modulus > 1/n. On I_i, dist(g^{(i)},∂W_i) ≥ τ gives |θ₀+Im g_n| ≤ π/2−τ+τ/4+m/n ≤ π/2−τ/2, so cos(θ₀+Im g_n) ≥ sin(τ/2). For the bound of b_n′: let d₀ be the smallest distance of the arcs, t = 1−|w|. If t ≥ d₀/8 or w/|w| has distance ≥ d₀/4 from I_i, then |g^{(i)}| ≤ 1/n on B(w,min(t/2,d₀/16)) for large n, so (1−|w|²)|g^{(i)}′(w)| ≤ C(d₀)/n. For t < d₀/8 the direction w/|w| is d₀/4-close to at most one I_i, and there (ii) of Lemma 1 applies. So (1−|w|²)|b_n′| ≤ MC₀(2ε′+mC(d₀)/n) ≤ ½.

6. n = n(M) so large that, with G_M = G_n, u_M = u_n, û = û_M, Ψ = Ψ_n, g = g_n, b = b_n from Lemma 4: m/n ≤ τ/M; |Ψ−z₀−rw| ≤ 1/M and |û−û₀| ≤ 1/M on 𝔻̄; G_M ⊂ B(z₀,3r/2); 2∂_wû = f̂₀e^{g+e(w)} with |e(w)| ≤ τ on 𝔻̄ (possible because |f̂₀e^{g_n}| is bounded below, uniformly in n).

Suppose now that for every large M there is h_M ∈ 𝓗 with the property excluded in the Proposition for (G_M,u_M). We derive a contradiction.

**Step 2: the image side.** Fix M; h = h_M, G = G_M, etc.; U = u∘h^{−1} is harmonic in the Jordan domain h(G). Let Ψ₁: 𝔻 → h(G) be the conformal map for which Φ := Ψ₁^{−1}∘h∘Ψ: 𝔻 → 𝔻 fixes ζ_−, ζ_+, ζ_0. So Φ ∈ 𝓕_K. Û := U∘Ψ₁ = û∘Φ^{−1} is harmonic in 𝔻, continuous on 𝔻̄, strictly increasing along 𝒜₊ and strictly decreasing along 𝒜₋ (counterclockwise). The bounded harmonic function V_S = Û∘κ_S^{−1} on S satisfies V_S(·+σ)−V_S > 0 on ∂S for σ > 0, hence in S; so ∂_xV_S > 0 in S (strong maximum principle). Consequently
 θ₁ := θ_Û = arg(2∂_wÛ/κ_S′) ∈ (−π/2,π/2) is a harmonic function in 𝔻, (4.2)
∇U ≠ 0 in h(G), and A := log|∇U|∘Ψ₁ = log|2∂_zU|∘Ψ₁ is harmonic in 𝔻. For s = ±1 put V_s = sθ₁+ιA/M (harmonic).

**Step 3: boundary inequality.** By (0.4), ιA∘Φ ≤ log L+ι log|∇u|∘Ψ in 𝔻. Here |∇u|∘Ψ = |2∂_wû|/|Ψ′|, log|2∂_wû| = log|f̂₀|+Re g+Re e, log|Ψ′| = log r+Re b and ιRe b = MΣ_i(Q_i(g^{(i)})−Q_i(0)). Since ιRe g ≤ C_M+1, with C_* = log L+max_{𝔻̄}|log(|f̂₀|/r)|+3,
 V_s∘Φ ≤ sθ₁∘Φ+(C_*+C_M)/M−Σ_i(Q_i(g^{(i)})−Q_i(0)) in 𝔻. (4.3)
|Q_i(v)−Q_i(0)| ≤ min(π,C₀|v|) and at most one |g^{(i)}(w)| exceeds 1/n (the others contribute ≤ C₀m/n ≤ C₀/M in all); so V_s ≤ 7 in 𝔻 for large M.

*Claim. Let s_i = s, J ∈ 𝒥^{(i)}, x ∈ int J. Then limsup_{ς→0}V_s(Φ((1−ς)x)) ≤ sθ₀(x)+e_M, e_M := (C_*+C_M)/M+2M^{−3}+(4C₀+4)/M → 0.*
For w = (1−ς)x, ς ≤ |J|, |Q_i(g^{(i)}(w))−Q_i(g_J)| ≤ C₀/n, so by (4.3) and |sθ₀(x)−sc_i| ≤ τ it is enough to show
 limsup_{ς→0}sθ₁(Φ((1−ς)x)) ≤ Q_i(g_J)+sc_i+2C₀τ+2/M. (4.4)
Let v* ∈ ∂W_i, |v*−g_J| ≤ 2τ. If s(Im v*+c_i) > −π/2, then Q_i(g_J)+sc_i ≥ π/2−2C₀τ by (4.1), and (4.4) is trivial. Otherwise s(Im v*+c_i) = −π/2. For w ∈ J^{|J|} near x,
 iw·2∂_wû = [iwκ_S′(w)]·[(f̂₀/κ_S′)(w)]·e^{g(w)+e(w)},
where arg[iwκ_S′(w)] → 0 (s = 1) or π (s = −1), arg[(f̂₀/κ_S′)(w)] → θ₀(x), |θ₀(x)−c_i| ≤ τ/4, |g(w)−g_J| ≤ m/n ≤ τ, |e| ≤ τ, |s(Im g_J+c_i)+π/2| ≤ 2τ. So with a = |f̂₀(x)|e^{Re g_J}: |iw·2∂_wû(w)+ia| ≤ 20τa ≤ τ₀a near x (for s = −1 the argument is near π+π/2 ≡ −π/2). By Lemma 3 with τ′ = 1/M, arg(iξ·2∂_wÛ(ξ)) is within 1/M of −π/2 (mod 2π) at ξ = Φ((1−ς)x), ς small. As ς → 0, ξ → Φ(x) ∈ 𝒜_s and arg(iξκ_S′(ξ)) → 0 (s = 1) or π (s = −1). So sθ₁(ξ) is within 2/M of −π/2 (mod 2π); as |θ₁| < π/2, sθ₁(ξ) ≤ −π/2+2/M ≤ Q_i(g_J)+sc_i+2/M by (4.1). ∎(Claim)

7−V_s is a nonnegative harmonic function. By Fatou's theorem V_s has nontangential limits V_s* a.e. on 𝕋 and V_s(p) ≤ ∫_𝕋V_s* dω_p (ω_p = harmonic measure). The curve Φ((1−ς)x) ends nontangentially at Φ(x): for y ∈ 𝕋 and w = (1−ς)x, |w−x| ≤ |w−y|, so |Φ(w)−Φ(x)| ≤ η_K(1)dist(Φ(w),𝕋). Hence V_s* ≤ sθ₀∘Φ^{−1}+e_M a.e. on Φ(⋃_{s_i=s}⋃𝒥^{(i)}). The rest of 𝒜_s has measure ≤ 1/M+1/M+m/(mM) = 3/M (items 1, 3, 4 and Lemma 1(iv)). Thus for every p ∈ 𝔻
 V_s(p) ≤ ∫_{𝒜_s}sθ₀∘Φ^{−1}dω_p+7ω_p(𝕋∖𝒜_s)+e_M(p), e_M(p) → 0 as M → ∞ (p fixed). (4.5)

**Step 4: M → ∞.** For a subsequence h_M → h, a K-qc embedding of B(z₀,2r); Φ_M → Φ ∈ 𝓕_K and Φ_M^{−1} → Φ^{−1} uniformly on 𝔻̄. Since û_M → û₀ uniformly, Û_M → Û := û₀∘Φ^{−1} uniformly on 𝔻̄. So Û is harmonic in 𝔻, continuous on 𝔻̄, strictly monotone on 𝒜₊ and on 𝒜₋; as in Step 2, θ₁ := θ_Û ∈ (−π/2,π/2), and θ_{Û_M} → θ₁ in 𝔻. For fixed p ∈ 𝔻, A_M(p)/M → 0: indeed A_M = log|2∂_wÛ_M|−log|(Ψ₁^M)′|, ∂_wÛ_M(p) → ∂_wÛ(p) ≠ 0, and Ψ₁^M = h_M∘Ψ_M∘Φ_M^{−1} converges locally uniformly in 𝔻 to the injective map h∘(z₀+r·)∘Φ^{−1}, so (Ψ₁^M)′(p) has a finite limit ≠ 0. By (4.5) and dominated convergence sθ₁(p) ≤ ∫_{𝒜_s}sθ₀∘Φ^{−1}dω_p+7ω_p(𝕋∖𝒜_s), hence, θ₀∘Φ^{−1} being continuous on 𝒜_s,
 limsup_{p→ξ} sθ₁(p) ≤ sθ₀(Φ^{−1}(ξ)) for every ξ ∈ 𝒜_s, s = ±1. (4.6)

**Step 5: flux.** Let V_S = Û∘κ_S^{−1}, f₁ = ∂_xV_S−i∂_yV_S = |f₁|e^{iθ₁} (holomorphic in S, Re f₁ = ∂_xV_S > 0), t₀ = θ₀∘Φ^{−1}∘κ_S^{−1} on ∂S. Let A < B, 0 < y₀ < ½. The imaginary part of ∮f₁dζ = 0 over the boundary of [A,B]×[y₀,1−y₀] gives
 ∫_A^B Im f₁(x+iy₀)dx − ∫_A^B Im f₁(x+i(1−y₀))dx ≥ −ϵ(B), ϵ(B) := ∫_0^1∂_xV_S(B+iy)dy. (4.7)
Since V_S is bounded and increasing in x, ∫_0^∞ϵ(B)dB < ∞; so ϵ(B_j) → 0 for some B_j → ∞. Let e > 0 be small. By (4.6), compactness and the continuity of t₀, for all small y₀ and x ∈ [A,B]: θ₁(x+iy₀) ≤ t₀(x)+e < π/2 and θ₁(x+i(1−y₀)) ≥ t₀(x+i)−e > −π/2. As Im f₁ = tan θ₁·∂_xV_S, the left side of (4.7) is at most
 ∫_A^B tan(t₀(x)+e)∂_xV_S(x+iy₀)dx − ∫_A^B tan(t₀(x+i)−e)∂_xV_S(x+i(1−y₀))dx.
V_S is continuous on S̄ and increasing on both lines; so for y₀ → 0 and then e → 0
 −ϵ(B) ≤ ∫_A^B tan t₀(x)dV_S(x) − ∫_A^B tan t₀(x+i)dV_S(x+i).
Substitute x = κ_S(Φ(y)), V_S(κ_S(Φ(y))) = û₀(y). Because ∂_θû₀+i∂_ρû₀ = iw·2∂_wû₀ = ±|∇û₀|e^{iθ₀} on 𝒜_±, we have tan θ₀·∂_θû₀ = ∂_ρû₀ on both arcs; on 𝒜₋ the direction of increasing x is clockwise. So the right side equals ∫_{Φ^{−1}(κ_S^{−1}([A,B]∪([A,B]+i)))}∂_ρû₀ dθ. With A = −B_j, B = B_j → ∞ we get 0 ≤ ∮_𝕋∂_ρû₀dθ, which contradicts (M). ∎

*Remark.* The proof uses only the bound for t in G and K-quasiconformality; L enters through C_* only.

---

## 5. Proofs of Statements 1' and 1

**The model exists.** Let φ > 0 be a solution in 𝔻 that is not constant in the disc D, D̄ ⊂ 𝔻. Since φ is smooth, there are infinitely many z₀ ∈ D with ∇φ(z₀) ≠ 0. Fix one; let e = ∇φ(z₀)/|∇φ(z₀)|, and for small r let û₀(w), |w| < 2, be the solution of Δû₀+2∇log φ₀·∇û₀ = 0, û₀ = e·w on |w| = 2, where φ₀(w) = φ(z₀+rw). As r → 0, ∇log φ₀(w) = r∇log φ(z₀)+O(r²), so û₀ → e·w in C²(|w| ≤ 3/2). So for small r: ∇û₀ ≠ 0 on 𝔻̄, û₀|_𝕋 has exactly two critical points ζ_± (maximum and minimum), and
 ∮_𝕋∂_ρû₀dθ = ∫_𝔻Δû₀ = −2∫_𝔻∇log φ₀·∇û₀ = −2πr|∇log φ(z₀)|(1+o(1)) < 0.
So (M) holds with u₀(z) = û₀((z−z₀)/r), and B̄(z₀,2r) ⊂ D for small r.

**Statement 1' and a stable form.** Let D, K, L be as in Statement 1', and let 𝓗₀ be the (compact, (0.2)) family of all K-qc homeomorphisms h of 𝔻 onto plane domains with h(0) = 0, |h(½)| = 1. Choose z_a ≠ z_b in D with ∇φ(z_t) ≠ 0 and radii such that the model exists at z_t, t ∈ {a,b}, and the discs B̄(z_t,2r_t) ⊂ D are disjoint. Let (G_t,u_t) be given by Proposition 5 for 𝓗 = {h|_{B(z_t,2r_t)}: h ∈ 𝓗₀}. Let G_{t,j} ↑ G_t be Jordan domains with Ḡ_{t,j} ⊂ G_t (images of the discs |w| < 1−1/j).
For some j there is no h ∈ 𝓗₀ with u_t∘h^{−1} harmonic in h(G_{t,j}) and the bound of type t in D (a: |Dh| ≤ L a.e. in D; b: |D(h^{−1})| ≤ L a.e. in h(D)). Otherwise there are such h_j for all j; a subsequence tends to some h ∈ 𝓗₀, and by (0.3) u_t∘h^{−1} is harmonic in h(G_t) and h has the bound of type t in D ⊃ G_t, contrary to Proposition 5. With this j put 𝖪_t = Ḡ_{t,j}, 𝖪 = 𝖪_a ∪ 𝖪_b, F_𝖪 = φu_t near 𝖪_t. 𝖪 is a union of two disjoint closed Jordan regions, so 𝔻∖𝖪 is connected; F_𝖪 solves the equation near 𝖪. If h ∈ 𝓗₀ and (F_𝖪/φ)∘h^{−1} is harmonic in the interior of h(𝖪), then neither bound can hold. **This proves Statement 1'.** 

(5.1) *Stable form.* There is δ = δ(φ,D,K,L,𝖪,F_𝖪) > 0 such that for every continuous v on 𝖪 with |v−F_𝖪/φ| ≤ δ and every h ∈ 𝓗₀ for which v∘h^{−1} is harmonic in the interior of h(𝖪): ess sup_D|Dh| > L and ess sup_{h(D)}|D(h^{−1})| > L. (Otherwise take δ = 1/j and pass to the limit by (0.2), (0.3).) By translation and scaling the same holds if 𝔻, 0, ½ are replaced by a disc B(p,R) with D̄ ⊂ B(p,R), p, p+R/2, and the normalization h(p) = 0, |h(p+R/2)| = 1.

**Statement 1.** φ is not constant in some disc D with D̄ ⊂ ½𝔻. Let c_K ∈ (0,1) be a lower bound of |h(½)| for the K-qc homeomorphisms h of 𝔻 onto 𝔻 with h(0) = 0 (compactness). Take 𝖪, F_𝖪, δ from Statement 1' and (5.1) for D, K and L/c_K, and by (0.5) a solution F in 𝔻 with |F−F_𝖪| ≤ δ min_𝖪φ on 𝖪. If h is as in Statement 1, then h̃ = h/|h(½)| ∈ 𝓗₀ and (F/φ)∘h̃^{−1} is harmonic. If (a) failed, |Dh̃| ≤ L/c_K a.e. in D; if (b) failed, |D(h̃^{−1})| ≤ |h(½)|L ≤ L a.e. in h̃(D). Both contradict (5.1). So (a) and (b) hold. ∎

*Relation to (A1).* An L-bi-Lipschitz homeomorphism of ½𝔻 is L²-qc and satisfies both bounds. So Proposition 5 (with B(z₀,2r) ⊂ ½𝔻), the exhaustion argument and (0.5) contain (A1). Conversely (A1) does not contain Statements 1, 1': there only one of the two bounds is assumed.

---

## 6. Statement 3 (category)

Sol is a closed subspace of C(𝔻), so it is a separable complete metrizable space. 𝒫 is convex and compact: in the first case by Harnack's inequality (C_ρ^{−1} ≤ φ ≤ C_ρ on ρ𝔻 if φ > 0, φ(0) = 1) and elliptic estimates, in the second case by elliptic estimates. For N ∈ ℕ let 𝓗_N be the compact family of the N-qc homeomorphisms h of 𝔻 onto plane domains with h(0) = 0, |h(½)| = 1, and
 𝒢_N = {(F,φ) ∈ Sol×𝒫: there is no h ∈ 𝓗_N such that (F/φ)∘h^{−1} is harmonic and [|Dh| ≤ N a.e. or |D(h^{−1})| ≤ N a.e.]}.

(6.1) *𝒢_N is open*: by (0.2), (0.3) its complement is closed.

(6.2) *(F,φ) ∈ 𝒢 := ⋂𝒢_N if and only if ess sup_𝔻|Dh| = ∞ = ess sup_{h(𝔻)}|D(h^{−1})| for every qc homeomorphism h of 𝔻 onto a plane domain with (F/φ)∘h^{−1} harmonic.* "If" is clear. "Only if": let h be K-qc, R = |h(½)−h(0)|, h̃ = (h−h(0))/R. If |Dh| ≤ L a.e., then h̃ ∈ 𝓗_N and |Dh̃| ≤ N for N ≥ max(K,L/R); if |D(h^{−1})| ≤ L a.e., then |D(h̃^{−1})| ≤ RL ≤ N for N ≥ max(K,RL). Both are excluded by (F,φ) ∈ 𝒢_N.

**Proof of (b).** Let φ ∈ 𝒫 be not constant in any annulus {1−ϵ < |z| < 1}. {F: (F,φ) ∈ 𝒢_N} is open. It is dense: let F₀ ∈ Sol, ρ < 1, e > 0. As φ is not constant in {ρ < |z| < 1}, there is a disc D, D̄ ⊂ {ρ < |z| < 1}, in which φ is not constant. Let 𝖪 ⊂ D, F_𝖪, δ be as in Statement 1' and (5.1) for K = L = N. The complement of ρ𝔻̄ ∪ 𝖪 in 𝔻 is connected, so by (0.5) there is F ∈ Sol with |F−F₀| ≤ e on ρ𝔻̄ and |F−F_𝖪| ≤ δmin_𝖪φ on 𝖪. By (5.1), every h ∈ 𝓗_N with (F/φ)∘h^{−1} harmonic has ess sup_D|Dh| > N and ess sup_{h(D)}|D(h^{−1})| > N; so (F,φ) ∈ 𝒢_N. By Baire's theorem {F: (F,φ) ∈ 𝒢} is a dense G_δ. With (6.2) this is (b).

**Proof of (a).** Let 𝒫₀ be the set of the φ ∈ 𝒫 that are not constant in any annulus {1−ϵ < |z| < 1}. 

*Claim: 𝒫₀ is dense in 𝒫.* Let φ₁ ∈ 𝒫∖𝒫₀, so φ₁ = a = const > 0 near 𝕋, φ₁ extends continuously to 𝔻̄ and min φ₁ > 0. Let G = φ₁v, where div(φ₁²∇v) = 0 in 𝔻, v = Re z on 𝕋. G is a bounded solution, not constant in any annulus at 𝕋. First case: (φ₁+ηG)/(1+ηG(0)) ∈ 𝒫 for small η ≠ 0; it is not constant near 𝕋, and it tends to φ₁. Second case: let φ₂ ∈ 𝒫, φ₂ ≠ φ₁. If φ₂ ∈ 𝒫₀, then (1−t)φ₁+tφ₂ ∈ 𝒫₀ for 0 < t < 1 and tends to φ₁ as t → 0. If φ₂ = b near 𝕋, then bφ₁−aφ₂ = 0 near 𝕋, so φ₂ = (b/a)φ₁ by unique continuation, b ≠ a. For t strictly between 1 and b/a we have C^{−1} < min tφ₁ ≤ max tφ₁ < C on 𝔻̄, so tφ₁+ηG ∈ 𝒫₀ for small η ≠ 0; let t → 1, η → 0. ∎(Claim)

By the claim and the density part of (b), each 𝒢_N is dense in Sol×𝒫; it is open by (6.1). Let V₁,V₂,… be a basis of 𝒫 (nonempty open sets). 𝒮_{N,k} = {F ∈ Sol: (F,φ) ∈ 𝒢_N for some φ ∈ V_k} is open and dense; 𝒮 = ⋂_{N,k}𝒮_{N,k} is a dense G_δ. For F ∈ 𝒮 the sections {φ ∈ 𝒫: (F,φ) ∈ 𝒢_N} are open and dense in the compact space 𝒫, so 𝒫(F) = {φ: (F,φ) ∈ 𝒢} is a dense G_δ. By (6.2) this is (a). ∎

*Remark.* "More than one element" is needed only to exclude that 𝒫 = {φ₁} with φ₁ constant near 𝕋; in the first case 𝒫 = {φ₁} is possible (q = first Dirichlet eigenvalue) and is covered.

---

## 7. Statement 5 (large potentials)

Suppose the statement is false for some L. Then there are N_j → ∞, positive solutions φ_j of Δφ_j = N_j²φ_j in 𝔻 and L-bi-Lipschitz homeomorphisms h_j of ½𝔻 onto plane domains such that (sinh(N_jx)/φ_j)∘h_j^{−1} is harmonic. Put ψ_j(z) = φ_j(z/N_j)/φ_j(0) for |z| < N_j and H_j(z) = N_j(h_j(z/N_j)−h_j(0)) for |z| < N_j/2. Then Δψ_j = ψ_j, ψ_j > 0, ψ_j(0) = 1; H_j is L-bi-Lipschitz, H_j(0) = 0, and (sinh x/ψ_j)∘H_j^{−1} is harmonic. By Harnack's inequality, elliptic estimates and Arzelà–Ascoli a subsequence satisfies ψ_j → ψ > 0 in C²_loc(ℂ), Δψ = ψ, H_j → H locally uniformly, H an L-bi-Lipschitz homeomorphism of ℂ onto ℂ, H(0) = 0 (we may assume that H preserves the orientation), and
 V := (sinh x/ψ)∘H^{−1} is harmonic in ℂ.

*V is linear.* V > 0 in Ω₊ = H({x > 0}), V < 0 in Ω₋ = H({x < 0}), V = 0 on Γ = H(iℝ). Ω_± are Jordan domains on the sphere with ∞ on the boundary. Let P: ℍ → Ω₊ be a conformal map with P(∞) = ∞. V∘P is a positive harmonic function in ℍ with continuous boundary values 0 on ℝ, so V∘P = c Im ζ, c > 0. Let V = Re f, f entire. Then f∘P = −icζ+const, so f is injective on Ω₊ and f(Ω₊) = {Re > 0}; likewise f is injective on Ω₋ and f(Ω₋) = {Re < 0}. So f is injective on ℂ∖Γ, and, being open and Γ having no interior, it is injective on ℂ (if f(a) = f(b), a ≠ b, then small neighbourhoods of a and b have images with a common open set O, and a point of O outside the null set f(Γ) has two preimages in ℂ∖Γ). Hence f(w) = αw+β, α ≠ 0, and V(w) = Re(αw).

*Contradiction.* Γ is the line {V = 0}, and |V(w)| = |α|dist(w,Γ). As H is L-bi-Lipschitz and dist(z,iℝ) = |x|, we get |α|L^{−1}|x| ≤ |sinh x|/ψ(z) ≤ |α|L|x|, i.e.
 C₁^{−1}(sinh|x|)/|x| ≤ ψ(x+iy) ≤ C₁(sinh|x|)/|x| for all x ≠ 0, y ∈ ℝ, C₁ = L max(|α|,|α|^{−1}). (7.1)
The means ψ_T(x+iy) = (1/2T)∫_{−T}^Tψ(x+i(y+t))dt satisfy Δψ_T = ψ_T and (7.1), and |∂_yψ_T| ≤ T^{−1}sup_yψ(x+iy) → 0. A limit ψ_∞ of ψ_T (T → ∞ along a sequence) depends only on x, ψ_∞″ = ψ_∞ and ψ_∞ satisfies (7.1). So ψ_∞ = αe^x+βe^{−x} (new constants α, β). By the upper bound in (7.1), xψ_∞(x)e^{−|x|} is bounded; so α = 0 (x → +∞) and β = 0 (x → −∞), and ψ_∞ = 0, contrary to the lower bound. ∎

---

## 8. Statement 6 (the map of the source)

Let 𝒫_C = {φ: Δφ+qφ = 0, C^{−1} ≤ φ ≤ C in 𝔻}, compact in C^∞_loc(𝔻); if it is empty there is nothing to prove. |μ_φ| ≤ (C²−1)/(C²+1) < 1, so h_φ is C²-qc, unique up to a rotation.

**Choice of points.** No φ ∈ 𝒫_C is ≡ 1 in ½𝔻, because q ≢ 0 there. By compactness there are finitely many points p₁,…,p_m ∈ ½𝔻 and η > 0 such that each φ ∈ 𝒫_C has |φ(p_j)−1| ≥ η for some j. By equicontinuity of 𝒫_C we find points p_j^1, p_j^2 near p_j and ρ > 0 such that the 2m discs B̄(p_j^i,ρ) ⊂ ½𝔻 are disjoint and for each φ ∈ 𝒫_C there is a j such that |φ−1| ≥ η/2 and φ−1 has the same constant sign on B(p_j^1,ρ) and on B(p_j^2,ρ). Let also ρ²max|q| < 5 (< the first Dirichlet eigenvalue of 𝔻).

**Local models.** Let p = p_j^i, B = B(p,ρ). For i = 1 let E = log|z−p|+w₁, for i = 2 let E = arg(z−p)+w₂ with arg ∈ (0,2π) on B∖(p+[0,ρ)), where w_i = 0 on ∂B and Δw_i+qw_i = −q log|z−p|, resp. −q arg(z−p), in B. The right sides are in L^4(B), so w_i ∈ W^{2,4}(B) ⊂ C¹(B̄). So E solves the equation in B∖{p}, resp. in the slit disc, and
 ∂_zE = ε_i/(2(z−p))+O(1), ε₁ = 1, ε₂ = −i; |E| ≤ C′(1+log⁺(1/|z−p|)). (8.1)

**Choice of F.** Let 𝖪_n be the union over i,j of the sectors {p+te^{iϑ}: ρ/n ≤ t ≤ ρ(1−1/n), 1/n ≤ ϑ ≤ 2π−1/n}, p = p_j^i. 𝖪_n is compact with connected complement in 𝔻. By (0.5) (applied to 𝖪_{2n}) there are solutions F_n in 𝔻 with |F_n−E|+|∇(F_n−E)| ≤ 1/n on 𝖪_n, where E is the model of the respective disc. *Claim: F = F_n has the property of Statement 6 if n is large.* (F_n/φ is not constant for φ ∈ 𝒫_C and large n: on the sectors with i = 1, |F_n| takes values ≤ C″ and arbitrarily large values, while φ ∈ [C^{−1},C].)

Suppose the claim is false. Then for infinitely many n there are φ_n ∈ 𝒫_C such that h_n = h_{φ_n} (for F_n) satisfies |Dh_n| ≤ L a.e. in ½𝔻, or |D(h_n^{−1})| ≤ L a.e. in h_n(½𝔻); passing to a subsequence we have the same alternative and the same j (from the choice of points) for all n, φ_n → φ ∈ 𝒫_C in C¹ on ½𝔻̄, h_n → h, a C²-qc homeomorphism of 𝔻 onto 𝔻. By (0.3) h has the same one-sided bound in ½𝔻. Let i ∈ {1,2}, p = p_j^i, u = E/φ in B(p,ρ). Then ∂_z(F_n/φ_n) → ∂_zu pointwise in B(p,ρ) minus the slit. By (8.1)
 ∂_zu = φ^{−1}(∂_zE−Eφ^{−1}∂_zφ) = φ(z)^{−1}(ε_i/(2(z−p)))(1+O(|z−p|log(1/|z−p|))) as z → p.
So near p, ∂_zu ≠ 0 and μ_{φ_n} → μ a.e. with
 μ(z) = α (z−p)/conj(z−p)+O(|z−p|^{1/2}), α = m·conj(ε_i)/ε_i = ±m (+ for i = 1, − for i = 2), m = (1−φ(p)²)/(1+φ(p)²) ≠ 0.
By the theorem on good approximation (Lehto–Virtanen, IV.5.6) μ is the Beltrami coefficient of h near p.

Let β = (1+α)/(1−α) ∈ (0,∞) and χ(ζ) = ζ|ζ|^{β−1}; its Beltrami coefficient is α ζ/ζ̄. Near p write h(z) = g(χ(z−p)). Then g is qc near 0 and |μ_g(χ(ζ))| ≤ C|ζ|^{1/2}, i.e. |μ_g(w)| ≤ C|w|^{1/(2β)}, so ∫|μ_g(w)||w|^{−2}dA < ∞ near 0. By the theorem of Teichmüller, Wittich and Belinskii (Lehto–Virtanen, V.6.1) g is conformal at 0: g(w) = g(0)+g′(0)w+o(|w|), g′(0) ≠ 0. Hence
 |h(z)−h(p)| = (|g′(0)|+o(1))|z−p|^β as z → p. (8.2)
φ−1 has the same sign at p_j^1 and p_j^2; so α has different signs for i = 1 and i = 2, and one of the two points has β < 1, the other one β > 1. At the point with β < 1, (8.2) shows that h is not Lipschitz near p, so |Dh| ≤ L a.e. in ½𝔻 is false. At the point with β > 1, h^{−1} is not Lipschitz near h(p), so |D(h^{−1})| ≤ L a.e. in h(½𝔻) is false. This is a contradiction. ∎

*Remark.* Statement 6 is not contained in (A1), (A3): one F serves all φ, but only one map per φ is considered. The proof gives more: for F_n and all φ ∈ 𝒫_C both quantities are ≥ L_n → ∞.

---

## 9. Statement 4 (one F against all φ, scale-invariant smallness)

**Coordinates.** z = e^{iζ}, ζ = x+iy ∈ ℍ, y = log(1/|z|). Functions on 𝔻 become 2π-periodic functions of ζ, and Δ_zv+qv = 0 becomes Δ_ζṽ+|z|²q ṽ = 0. Fix η ∈ C_c^∞((1,2);[0,1]), η ≢ 0. For numbers ε_k ≥ 0 (k ≥ 1) put
 φ₀(z) = 1+Σ_{k≥1}ε_kη(2^ky), q := −Δφ₀/φ₀.
The supports of the terms are disjoint. For 1 < 2^ky < 2 (so y < 1) (1−|z|²)²|q| = 4sinh²y·ε_k4^k|η″(2^ky)|/φ₀ ≤ C_ηε_k. So if ε_k ≤ ε/(1+C_η), then q is real, radial, in C^∞(𝔻), sup(1−|z|²)²|q| ≤ ε, |φ₀−1| ≤ ε; if ε_k → 0, then (1−|z|²)²q → 0; if only finitely many ε_k are ≠ 0, then q ∈ C_c^∞(𝔻).

**Boxes.** B* = B(3i/2,5/4), D* = B(3i/2,½) ⊂ {1 < Im ζ < 2}, p* = 3i/2, b* = p*+5/8. For k ≥ 1, 0 ≤ j < 2^k let E_{k,j}(ζ) = exp(i(2^{−k}ζ+2πj2^{−k})). For fixed k the sets E_{k,j}(B*) are disjoint; E_{k,j} is injective on B*, |E′_{k,j}| = 2^{−k}|E_{k,j}| ∈ [2^{−k}/4,2^{−k}] on B* (there y ≤ 2^{−k}·11/4 ≤ 11/8). Put z_{k,j} = E_{k,j}(p*), D_{k,j} = E_{k,j}(D*). On D*: φ₀∘E_{k,j} = φ^{(ε_k)}, where φ^{(e)}(ζ) = 1+eη(Im ζ) solves Δφ^{(e)}+q^{(e)}φ^{(e)} = 0, q^{(e)} = −eη″/φ^{(e)}.

**Local configurations.** For e ∈ (0,¼), m ∈ ℕ, φ^{(e)} is not constant in D*. By Statement 1' and (5.1) (with B*, p*, b* instead of 𝔻, 0, ½, K = L = m) there are a compact 𝖪^{(e,m)} ⊂ D* with connected complement, a solution F^{(e,m)} of ΔF+q^{(e)}F = 0 near 𝖪^{(e,m)} and δ(e,m) ∈ (0,1) such that
 (9.1) if v ∈ C(𝖪^{(e,m)}), |v−F^{(e,m)}/φ^{(e)}| ≤ δ(e,m), H is an m-qc embedding of B* with H(p*) = 0, |H(b*)| = 1, and v∘H^{−1} is harmonic in the interior of H(𝖪^{(e,m)}), then ess sup_{D*}|DH| > m and ess sup_{H(D*)}|D(H^{−1})| > m.
Put γ(e,m) = δ(e,m)/(4max|F^{(e,m)}|+8) ≤ 1.

**The solution F.** Let e_k = ε_k and let numbers m_k ∈ ℕ be given for the k with ε_k > 0. 𝖪_{k,j} = E_{k,j}(𝖪^{(ε_k,m_k)}), F_{k,j} = F^{(ε_k,m_k)}∘E_{k,j}^{−1}, a solution of ΔF+qF = 0 near 𝖪_{k,j}. *There is a solution F in 𝔻 with |F−F_{k,j}| ≤ δ_k := δ(ε_k,m_k)/4 on 𝖪_{k,j} for all these k and all j.* Indeed let A_k = {y ≥ 2^{1−k}} (a closed disc), F^{(0)} = 0. The set A_k ∪ ⋃_j𝖪_{k,j} has connected complement; by (0.5) (valid for q ∈ C^∞(𝔻)) there are inductively solutions F^{(k)} in 𝔻 with |F^{(k)}−F^{(k−1)}| ≤ 2^{−k−1}min(1,δ_1,…,δ_{k−1}) on A_k and |F^{(k)}−F_{k,j}| ≤ δ_k/2 on 𝖪_{k,j} (no second condition if ε_k = 0). As 𝖪_{k,j} ⊂ A_{k+1} ⊂ A_{k+2} ⊂ …, F = lim F^{(k)} has the property.

**Most boxes are good.** Let φ be a solution with c₀ ≤ φ ≤ C₁ in 𝔻, 0 < c₀ ≤ 1 ≤ C₁, and ϑ = φ/φ₀; so div(φ₀²∇ϑ) = 0 and (4/5)c₀ ≤ ϑ ≤ (4/3)C₁. In the coordinate ζ let w(y) = ∫_0^yφ₀(t)^{−2}dt ≥ y/2, so (φ₀²w′)′ = 0. Since div(φ₀²∇ϑ²) = 2φ₀²|∇ϑ|², for 0 < y₁ < Y, over {0 ≤ x ≤ 2π, y₁ ≤ y ≤ Y}:
 2∬(w−w(y₁))φ₀²|∇ϑ|² = ∫_0^{2π}(w(Y)−w(y₁))φ₀²∂_y(ϑ²)(x+iY)dx − ∫_0^{2π}ϑ²(x+iY)dx + ∫_0^{2π}ϑ²(x+iy₁)dx.
As Y → ∞ (z → 0) the first term is O(Ye^{−Y}) → 0. Letting y₁ → 0 we get ∬_{0≤x≤2π,y>0} y|∇ϑ|²dxdy ≤ C₂C₁² (C₂, C₃,… absolute constants). The sets {x+iy: e^{i(x+iy)} ∈ E_{k,j}(B*)} lie in {2^{−k}/4 < y < 2^{−k}·11/4}; these strips overlap at most 4 times. By interior estimates for div(φ₀²∘E_{k,j}∇·) = 0 in B* (coefficients with uniform C¹ bounds) and the conformal invariance of the Dirichlet integral, a_{k,j} := sup_{D_{k,j}}|ϑ−ϑ(z_{k,j})| satisfies a_{k,j}² ≤ C₃∫_{E_{k,j}(B*)}|∇ϑ|². Hence
 Σ_{k≥1}2^{−k}Σ_{j<2^k}a_{k,j}² ≤ C₄C₁². (9.2)
Call (k,j) (with ε_k > 0) *good* for φ if |ϑ(z_{k,j})/ϑ−1| ≤ γ(ε_k,m_k) on D_{k,j}, otherwise *bad*. In a bad box a_{k,j} ≥ (4/5)c₀γ(ε_k,m_k). By (9.2), if 𝒦 is a finite set of n indices k with the same (ε_k,m_k) = (e,m), then there is k ∈ 𝒦 with
 2^{−k}#{j: (k,j) bad} ≤ 2C₄C₁²/(n c₀²γ(e,m)²). (9.3)

(9.4) *If (k,j) is good, (ε_k,m_k) = (e,m), H is an m-qc embedding of B* with H(p*) = 0, |H(b*)| = 1, and (F/φ)∘(H∘E_{k,j}^{−1})^{−1} is harmonic in H(B*), then ess sup_{D*}|DH| > m and ess sup_{H(D*)}|D(H^{−1})| > m.* Indeed let v = ϑ(z_{k,j})(F/φ)∘E_{k,j}. On 𝖪^{(e,m)}, |v−F^{(e,m)}/φ^{(e)}| ≤ |F∘E_{k,j}|φ₀^{−1}|ϑ(z_{k,j})/ϑ−1|+φ₀^{−1}|F∘E_{k,j}−F^{(e,m)}| ≤ (4/3)[(max|F^{(e,m)}|+1)γ(e,m)+δ(e,m)/4] ≤ δ(e,m); apply (9.1).

**Geometry of h.** Let h: 𝔻 → 𝔻 be K-qc, onto, h(0) = 0, (F/φ)∘h^{−1} harmonic. Put σ_{k,j} = |h(E_{k,j}(b*))−h(z_{k,j})| and I_{k,j} = {e^{ix}: |x−2πj2^{−k}| ≤ π2^{−k}}. These 2^k arcs cover 𝕋 without overlap. As h is η_K-quasisymmetric on 𝔻̄ and the points z_{k,j}, E_{k,j}(b*), the end points of I_{k,j} have mutual distances comparable to 2^{−k}, there is C_K ≥ 1 with C_K^{−1}σ_{k,j} ≤ |h(I_{k,j})| ≤ C_Kσ_{k,j}. Hence
 2π/C_K ≤ Σ_{j<2^k}σ_{k,j} ≤ 2πC_K for every k. (9.5)
H_{k,j} := (h∘E_{k,j}−h(z_{k,j}))/σ_{k,j} is a K-qc embedding of B* with H_{k,j}(p*) = 0, |H_{k,j}(b*)| = 1.
 (α) If |Dh| ≤ L a.e. in 𝔻, then |DH_{k,j}| ≤ L2^{−k}/σ_{k,j} a.e., so by (9.4) σ_{k,j} < L2^{−k}/m in every good box with m_k = m ≥ K; and σ_{k,j} ≤ L2^{−k} in every box. With (9.5): 2π/C_K ≤ L/m+L·2^{−k}#{j: (k,j) bad}.
 (β) If |D(h^{−1})| ≤ L a.e. in 𝔻, then |D(H_{k,j}^{−1})| ≤ 4L2^kσ_{k,j} a.e. in H_{k,j}(D*), so σ_{k,j} > m2^{−k}/(4L) in every good box with m_k = m ≥ K. With (9.5): (m/(4L))·2^{−k}#{j: (k,j) good} ≤ 2πC_K.

**Proof of (b).** Let K, L, C be given; put c₀ = 1/C, C₁ = C. Choose e = ε/(1+C_η) and m ≥ K with L/m ≤ π/(2C_K) and m > 16πLC_K; then n so large that 2C₄C₁²/(n c₀²γ(e,m)²) ≤ min(½, π/(2C_KL)). Let ε_k = e, m_k = m for k ∈ 𝒦 = {1,…,n}, ε_k = 0 otherwise, and take φ₀, q ∈ C_c^∞(𝔻), F as above. Let φ, h be as in (b); by (0.1) h preserves the orientation. By (9.3) there is k ∈ 𝒦 with 2^{−k}#{bad} ≤ min(½,π/(2C_KL)). If ess sup_𝔻|Dh| ≤ L, (α) gives 2π/C_K ≤ π/(2C_K)+π/(2C_K), impossible. If ess sup_𝔻|D(h^{−1})| ≤ L, (β) gives m/(8L) ≤ 2πC_K, impossible. ∎(b)

**Proof of (a).** For m = 1,2,… let e_m = ε/((1+C_η)m), n_m = ⌈m/γ(e_m,m)²⌉, and let 𝒦_1, 𝒦_2, … be consecutive blocks of integers covering ℕ, #𝒦_m = n_m. Put ε_k = e_m, m_k = m for k ∈ 𝒦_m. Then ε_k → 0; take φ₀, q, F as above. 

Let φ be a solution with 0 < inf φ ≤ sup φ < ∞, c₀ = min(1,inf φ), C₁ = max(1,sup φ), and let h be a K-qc homeomorphism of 𝔻 onto 𝔻 with (F/φ)∘h^{−1} harmonic. Suppose that |Dh| ≤ L < ∞ a.e. or |D(h^{−1})| ≤ L < ∞ a.e. in 𝔻. Composing h with a Möbius automorphism of 𝔻 (which is bi-Lipschitz on 𝔻̄ and preserves harmonicity) we may assume h(0) = 0, with another finite L. By (9.3) for every m there is k ∈ 𝒦_m with 2^{−k}#{bad} ≤ 2C₄C₁²/(c₀²m) =: b_m → 0. For m ≥ K, (α) gives 2π/C_K ≤ L/m+Lb_m, resp. (β) gives (1−b_m)m/(4L) ≤ 2πC_K. Both are false for large m. So ess sup_𝔻|Dh| = ∞ = ess sup_𝔻|D(h^{−1})|.

*The last sentence of (a).* Let h be an L-bi-Lipschitz homeomorphism of 𝔻 onto a plane domain with (F/φ)∘h^{−1} harmonic; it is L²-qc. For m ≥ L² with b_m < 1 there are k ∈ 𝒦_m and j such that (k,j) is good. With σ_{k,j} and H_{k,j} as above, σ_{k,j} ≥ L^{−1}|E_{k,j}(b*)−z_{k,j}| ≥ L^{−1}2^{−k}/8, so |DH_{k,j}| ≤ L2^{−k}/σ_{k,j} ≤ 8L² a.e. in B*. By (9.4) 8L² > m. For large m this is false. ∎

*Remarks.* (1) In (a) and (b) the condition that h maps onto 𝔻 is used in (9.5). (2) In (b) "h(0) = 0" is only a normalization. (3) Not contained in (A1), (A3): one F against all bounded φ, and no smallness of the constants; the price is that q is not bounded near 𝕋 (a), resp. depends on K, L, C (b).

---

## 10. Statements 2 and 2': plan and an efficient version of Lemma 1

*Plan.* First-order (dual) version of Sections 3, 4 with M = c′log(1/|λ|). On a small triangle T (in a suitable conformal coordinate, in which F ≈ x) one constructs a harmonic F_* and test functions Π ≈ 1_T, Θ with ∫|2∂_zF_*∂_zΠ−∂_z²Θ| ≤ C/M, ∫|ΔΘ| ≤ C/M and all other norms ≤ e^{CM} = |λ|^{−Cc′} (Lemma 7). For a (1+κ)-qc map h with a one-sided Lipschitz bound this gives a one-sided bound of ∫_T∂_x log φ with the error Cκ/M (Section 12). Finitely many triangles, on which a compactly supported C¹ quadratic spline v₁ has constant Laplacian, give ∫∂_x log φ·Δv₁ = −λ∫∂_x q̃ v₁+…, a quantity of size |λ|. So κ ≥ cM|λ|. No bound for φ is needed, because F ≈ 1 on another small disc forces |∇log φ| ≤ Cκ there.

**Lemma 6.** Let α₀ < π/2. There are M₀, C₆ (depending on α₀) such that for |α′| ≤ α₀ and M ≥ M₀ there is a polynomial g with g(0) = 0 and
- (i) g(𝔻̄) ⊂ W := {|Re v| < M, |Im v+α′| < π/2};
- (ii) (1−|w|²)|g′(w)| ≤ 1/(60M) in 𝔻;
- (iii) (1/2π)∫_0^{2π}cos(α′+Im g(e^{iθ}))dθ ≤ C₆/M;
- (iv) |g′| ≤ exp(e^{C₆M}) on 𝔻̄.

*Proof.* Let τ = 1/M, ε′ = 1/(200M), m₀ = ⌊2π/ε′⌋+1 ≤ 1300M, c₂ = 2^{−10}, N′ = m₀n′ with n′ minimal such that 2π(1−c₂^{m₀})^{n′} ≤ 1/M; so N′ ≤ e^{CM}. Let η̄ = 1/(1000MN′). For D ∈ ℕ let J_D ≥ 0 be the Jackson kernel: a trigonometric polynomial of degree ≤ D, ∫J_D = 1, ∫|θ|J_D ≤ C_J/D. Let R′, R₁ ∈ ℕ be large (fixed below), L_k = R₁^k, ℓ_k = 2π/L_k, 𝒟_k = the partition of 𝕋 into L_k arcs of length ℓ_k (refining 𝒟_{k−1}), ω_k = 2R′L_{k−1} (k ≥ 1). Start: g₀ = 0, 𝒥₀ = ∅. For k = 1,…,N′:
 χ_k⁰(x) = min(1,(4/ℓ_{k−1})dist(x,⋃𝒥_{k−1})) (= 1 if 𝒥_{k−1} = ∅), χ_k = χ_k⁰∗J_{ω_k/2}, G_k(w) = Σ_{|l|≤ω_k/2}χ̂_k(l)w^{l+ω_k}, g_k = g_{k−1}+ε′G_k,
 𝒥_k = 𝒥_{k−1} ∪ {J ∈ 𝒟_k: J ⊄ ⋃𝒥_{k−1}, dist(g_k(x),∂W) < 2τ for some x ∈ J}, 𝒜_k = {J ∈ 𝒟_k: J ⊄ ⋃𝒥_k}.
Then G_k = χ_ke^{iω_kθ} on 𝕋, 0 ≤ χ_k ≤ 1, |G_k(w)| ≤ |w|^{ω_k/2}, |G_k′| ≤ (3/2)ω_k (Bernstein), and |χ_k−χ_k⁰| ≤ 4C_J/(ℓ_{k−1}ω_k/2) = 2C_J/(πR′) ≤ η̄ if R′ ≥ C_J/η̄. Choose R₁ ≥ 100R′/η̄; then the oscillation of g_k on each arc of 𝒟_k is ≤ ℓ_k·2ε′ω_k ≤ η̄, ℓ_k ≤ (2π/ω_k)/32, and 2π/ω_k ≤ ℓ_{k−1}/100. log R₁ ≤ CM.

*Values.* As in Lemma 1: at a point of an active arc of time k−1 (𝒜₀ = {𝕋}) dist(g_{k−1},∂W) ≥ 2τ, and the step has length ≤ ε′; on ⋃𝒥_{k−1}, |g_k−g_{k−1}| ≤ ε′η̄. (dist(0,∂W) ≥ 10τ for M ≥ M₀.) So g_k(𝕋) stays at distance ≥ τ from ∂W in W, and (i) holds for g := g_{N′} by convexity.

*Stopping.* The argument for (iv) of Lemma 1 with ν = length (all ratios of lengths used there are ≥ 1/32) gives |⋃𝒜_{j+m₀}| ≤ (1−c₂^{m₀})|⋃𝒜_j|: in the middle half of an active arc of time l, χ⁰_{l+1} = 1, χ_{l+1} ≥ 1−η̄, so at the points with |ω_{l+1}θ−π/2| ≤ π/4 the step raises Im g by ≥ ε′/2. Hence |⋃𝒜_{N′}| ≤ 1/M.

(ii) Let t = 1−|w|. Schwarz–Pick: (1−|w|²)|G_j′(w)| ≤ 1. Bernstein: ≤ 2t(3/2)ω_j = 3tω_j. On B(w,t/2), |G_j| ≤ (1−t/2)^{ω_j/2} ≤ e^{−tω_j/4}, so (1−|w|²)|G_j′(w)| ≤ 4e^{−tω_j/4}. As ω_{j+1} = R₁ω_j with R₁ large, Σ_j min(1,3tω_j,4e^{−tω_j/4}) ≤ 3. So (1−|w|²)|g′| ≤ 3ε′ ≤ 1/(60M).

(iii) R(v) = cos(Im v+α′)cosh(Re v) is harmonic and positive on W, so (1/2π)∫R(g(e^{iθ}))dθ = R(g(0)) = cos α′ ≤ 1. If x lies in a stopped arc J ∈ 𝒟_k, then g(x) differs by ≤ η̄+N′ε′η̄ ≤ τ from a value at distance ≤ 2τ from ∂W; so either cos(α′+Im g(x)) ≤ 3τ, or |Re g(x)| ≥ M−3τ and cos(α′+Im g(x)) ≤ 2e^{3−M}R(g(x)). The active arcs have total length ≤ 1/M. Altogether the mean in (iii) is ≤ 3τ+2e^{3−M}+1/M.

(iv) |g′| ≤ 2ε′ω_{N′} ≤ 4R′R₁^{N′}, log R₁ ≤ CM, N′ ≤ e^{CM}. ∎

---

## 11. Lemma 7: a wild triangle

Coordinates z = x+iy (later: the conformal coordinate z̃). D² = Hessian.

**Lemma 7.** Let T be a closed triangle without a side parallel to iℝ. There is C₇ = C₇(T), the same for all triangles T′ similar to T with parallel sides and ratio in [½,1], such that for every c′ ∈ (0,1] there is ϵ₁ = ϵ₁(T,c′) > 0 with the following property. Let 0 < ϵ ≤ ϵ₁, M = c′log(1/ϵ), ι ∈ {1,−1}. There are a compact set 𝖪 ⊂ {dist(z,T) ≤ ϵ²} with ℂ∖𝖪 connected, a harmonic function F_* in a neighbourhood of 𝖪, f_* := 2∂_zF_*, and Π, Θ ∈ C_c^∞(int 𝖪) real with
- (a) |F_*−x| ≤ ϵ on 𝖪; Π ≥ 0; ∫|f_*Π−1_T|dA ≤ C₇ϵ^{2/5};
- (b) ∫(1+|f_*|)(|Π|+|∇Π|) ≤ e^{C₇M}, ∫|D²Θ| ≤ e^{C₇M}, ‖D²Θ‖_{L²} ≤ exp(e^{C₇M});
- (c) ∫|f_*∂_zΠ−∂_z²Θ| ≤ C₇/M;
- (d) ΔΘ = σ₁+σ₂ with −ισ₁ ≥ 0, ∫|σ₁| ≤ C₇/M, ‖σ₁‖_{L²} ≤ exp(e^{C₇M}), ‖σ₂‖_{L^{4/3}} ≤ C₇/M.

*Proof.* C denotes constants that depend on T only; "tiny" means ≤ e^{−M²/8} for small ϵ (depending on c′). Put n = ⌈ϵ^{−20}⌉, ρ₁ = ϵ^{1/5}, η_* = M²/n. (n = e^{O(M/c′)}, so n^{10}e^{CM−M²/2} is tiny.)

**One side.** Number the sides k = 1,2,3 counterclockwise; z = p_k+e^{iα_k}z′ with T ⊂ {Im z′ ≥ 0}, side k = {z′ ∈ [0,l_k]}. cos α_k ≠ 0. Let α_k′ ∈ (−π/2,π/2), α_k′ ≡ α_k mod π, g_k the polynomial of Lemma 6 for α_k′, 𝔤_k(ζ) = g_k(e^{inζ}) for ζ = ξ+iη, η ≥ 0;
 M_k = ιM sgn(cos α_k), b_k = −iM_k𝔤_k, Ψ_k(ζ) = ζ−∫_ζ^{i∞}(e^{b_k}−1)dζ′, δF_k(Ψ_k(ζ)) = Re[e^{iα_k}∫_{i∞}^ζ(e^{𝔤_k}−e^{b_k})dζ′].
|𝔤_k(ζ)| ≤ (M+π)e^{−nη} by Schwarz' lemma; |Re 𝔤_k| ≤ M, |Re b_k| ≤ πM. So all the integrals converge, the functions are 2π/n-periodic, and |Ψ_k(ζ)−ζ|, |δF_k| ≤ C e^{(π+1)M}M/n ≤ ϵ^{10}, if ϵ is small. By (ii), and since sinh s ≥ s, η|𝔤_k′| = nη|w||g_k′(w)| ≤ ½(1−|w|²)|g_k′(w)| ≤ 1/(120M) with w = e^{inζ}. So η|b_k′| ≤ 1/120, by Cauchy η²|b_k″| ≤ 1/30, and the Schwarzian S = b_k″−½b_k′² of Ψ_k satisfies |S| ≤ 1/(2η²). By Nehari's theorem Ψ_k is univalent in {η > 0}. For η ≥ η_*, 𝔤_k, b_k, Ψ_k−ζ, δF_k∘Ψ_k and their derivatives up to order 3 are tiny.

**F_* and 𝖪.** 𝒟_k := p_k+e^{iα_k}Ψ_k(ℍ), ζ_k(z) := Ψ_k^{−1}(e^{−iα_k}(z−p_k)), η_k := Im ζ_k on 𝒟_k. δF_k is regarded as a harmonic function on 𝒟_k. Put F_* = x+Σ_kδF_k on ⋂𝒟_k. Then f_* = 1+Σ_kδf_k with δf_k = 2∂_zδF_k = e^{𝔤_k−b_k}∘ζ_k−1. Let y₁ > 0 be so small that y₁n max|g_k′| ≤ 1/M; by Lemma 6(iv) we can take y₁ ≥ exp(−e^{CM}). 𝖪 := ⋂_k p_k+e^{iα_k}Ψ_k({η ≥ y₁/2}). As |Ψ_k−ζ| ≤ ϵ^{10}, 𝖪 is compact and lies in {dist(z,T) ≤ ϵ²}. ℂ∖𝖪 is the union of the three sets E_k = ℂ∖(p_k+e^{iα_k}Ψ_k({η ≥ y₁/2})); each E_k is a complementary component of a Jordan curve through ∞, hence connected, and any two of them intersect. So ℂ∖𝖪 is connected.

**Test functions.** r(z) = distance to the nearest corner. H ∈ C^∞(ℝ) nondecreasing, H = 0 on (−∞,1], H = 1 on [2,∞); χ_∘ = H(r/ρ₁); 𝖧(η) = ∫_0^ηH(s/y₁)ds (convex). Cut-off functions κ_k (away from the corners, near T): near a corner κ_k depends only on the angle, κ_k = 1 near side k and κ_k = 0 near the other side (κ_k = 0 near the corner opposite to side k); away from the corners κ_k = 1 near side k, = 0 outside a larger neighbourhood of side k; so |∇^jκ_k| ≤ C_jr^{−j}, and on {κ_k ≠ 0} the distance to the other sides is ≥ r/C, on {∇κ_k ≠ 0} the distance to all sides is ≥ r/C. With
 𝗉_k = e^{−Re 𝔤_k}cos(α_k′+Im 𝔤_k)/cos α_k′ = Re(e^{−iα_k−𝔤_k})/cos α_k ∈ (0,Ce^M], A_k = 1/(M_kcos α_k) = ι/(M|cos α_k|),
put (𝗉_k at ζ_k(z))
 Π = χ_∘·[1+Σ_kκ_k(𝗉_kH(η_k/y₁)−1)], Θ = −χ_∘Σ_kA_kκ_k𝖧(η_k).
If r ≥ ρ₁ and η_k is small compared with r, then κ_k = 1 and the other κ's vanish; so Π, Θ ∈ C_c^∞(int 𝖪) and Π ≥ 0.

**The layers.** Let 𝖫_k = {η_k ≤ η_*, r ≥ ρ₁}, near side k. There f_* = e^{𝔤_k−b_k}+tiny, because the other δf's are tiny (η_{k′} ≥ ρ₁/C ≥ η_*). Put f̂ = e^{iα_k+𝔤_k} = e^{iα_k}Ψ_k′e^{𝔤_k−b_k}; so |f̂𝗉_k| = cos(α_k′+Im 𝔤_k)/cos α_k′. For functions p(ζ_k), ϑ(ζ_k) of z:
 (e^{𝔤_k−b_k})∂_zp−∂_z²ϑ = e^{−2iα_k}Ψ_k′^{−2}[f̂∂_ζp−∂_ζ²ϑ+b_k′∂_ζϑ], dA_z = |Ψ_k′|²dA_ζ. (11.1)
Let p = 𝗉_kH(η/y₁), ϑ = −A_k𝖧(η). Since 𝗉_k = Re(1/f̂)/cos α_k, f̂∂_ζ𝗉_k = −𝔤_k′/(2cos α_k); and ∂_ζϑ = (i/2)A_kH, b_k′∂_ζϑ = ½M_kA_k𝔤_k′H = 𝔤_k′H/(2cos α_k). These two terms cancel, and the bracket in (11.1) is
 −(i/2)f̂𝗉_kH′(η/y₁)/y₁−¼A_kH′(η/y₁)/y₁. (11.2)
By the choice of y₁ and Lemma 6(iii) (l_kn ≥ 1 periods), ∫_0^{l_k}|f̂𝗉_k|(ξ+iη)dξ ≤ C/M for η ≤ 2y₁; so the L¹(dA_ζ)-norm of (11.2) is ≤ C/M. Moreover Δ_zϑ dA_z = Δ_ζϑ dA_ζ = −A_kH′(η/y₁)/y₁ dA_ζ.

Bounds in the layers: |Ψ_k′|^{±1} ≤ e^{πM}, area_ζ(𝖫_k) ≤ Cη_*, |f̂𝗉_k| ≤ C, 𝗉_k ≤ Ce^M, |δf_k| ≤ e^{5M}. With y₂ = 1/(n max|g_k′|) ≥ exp(−e^{CM}): |𝔤_k′| ≤ 1/(120Mη) and |𝔤_k′| ≤ 1/y₂, so
 ∫_{𝖫_k}|𝔤_k′|dA_ζ ≤ C(1+log(η_*/y₂)) ≤ e^{CM}. (11.3)

**Outside the layers** (η_k ≥ η_* for all k): f_* = 1+tiny, 𝗉_k = 1+tiny, 𝖧(η_k) = d_k(z)−c₀y₁+tiny, where d_k(z) = Im z′ is the distance to the line of side k and c₀ = ∫_0^2(1−H); also for the derivatives up to order 2. Hence, up to tiny terms, Π = χ_∘ and Θ = −χ_∘Σ_kA_kκ_k(d_k−c₀y₁) there. Since d_k is linear and d_k ≤ Cr where ∇κ_k ≠ 0,
 |∇Π| ≤ (C/ρ₁)1_{r≤2ρ₁}+tiny, |D²Θ| ≤ (C/(Mr))1_{r≥ρ₁}+tiny. (11.4)

*(a)* |F_*−x| ≤ 3ϵ^{10}. Outside the layers and for r ≥ 2ρ₁, f_*Π−1 is tiny; the part r ≤ 2ρ₁ outside the layers contributes ≤ Cρ₁² = Cϵ^{2/5}; in the layers ∫(|f_*Π|+1)dA_z ≤ ∫(|f̂𝗉_k||Ψ_k′|+|Ψ_k′|²+tiny)dA_ζ ≤ Ce^{2πM}η_* ≤ ϵ^{10}; the area of T∆𝖪 is ≤ Cϵ².
*(b)* The layers contribute to ∫(1+|f_*|)|Π| at most Ce^{(2π+6)M}η_*, the rest is O(1). By (11.1)–(11.3) and |∂_ζ𝗉_k| ≤ C|𝔤_k′|e^{M}: ∫_{𝖫_k}(1+|f_*|)|∇Π|dA_z ≤ C∫(|f̂∂_ζp|+|Ψ_k′||∂_ζp|)dA_ζ+tiny ≤ e^{CM} (for χ_∘ see (c)). ∫_{𝖫_k}|∂_z²Θ|dA_z ≤ ∫|∂_ζ²ϑ−b_k′∂_ζϑ|dA_ζ+… ≤ C/M+C∫|𝔤_k′| ≤ e^{CM}, and |D²Θ| ≤ 4|∂_z²Θ|+|ΔΘ|. Finally sup_{𝖫_k}|D²Θ| ≤ e^{CM}(1/y₁+n max|g_k′|+ρ₁^{−2}) ≤ exp(e^{CM}).
*(c)* In 𝖫_k, by (11.1), (11.2) the main part contributes ≤ C/M. The derivatives of χ_∘ live in ρ₁ ≤ r ≤ 2ρ₁ and contribute in 𝖫_k at most C∫[ρ₁^{−1}(|f̂𝗉_k|+|A_k|)|Ψ_k′|+ρ₁^{−2}|A_k|η_*|Ψ_k′|²]dA_ζ ≤ Ce^{2πM}ρ₁^{−2}η_*, which is ≤ ϵ^{10}; the tiny part of f_* contributes tiny·e^{CM}. Outside the layers use (11.4): ≤ C/ρ₁·ρ₁²+(C/M)∫_{r≤C}r^{−1}dA+tiny ≤ C/M.
*(d)* σ₁ := −χ_∘Σ_kA_kκ_k|Ψ_k′|^{−2}H′(η_k/y₁)/y₁ (at ζ_k(z)). Since A_k has the sign of ι and H′ ≥ 0, −ισ₁ ≥ 0, and ∫|σ₁| ≤ Σ|A_k|(l_k+1) ≤ C/M; ‖σ₁‖_{L²} ≤ (∫|σ₁|·sup|σ₁|)^{1/2} ≤ exp(e^{CM}). σ₂ = ΔΘ−σ₁ is, outside the layers, bounded by (11.4), and ‖(Mr)^{−1}‖_{L^{4/3}(r≤C)} ≤ C/M; in the layers it consists of the terms with derivatives of χ_∘, |σ₂| ≤ C(ρ₁^{−1}|A_k|/|Ψ_k′|+ρ₁^{−2}|A_k|η_*), with L^{4/3}-norm ≤ ϵ^{5}.
All constants depend only on the lengths of the sides and on min|cos α_k|. ∎

---

## 12. Three lemmas on φ, h and one triangle

**(12.1) Identity.** Let Ω be open, h: Ω → ℂ an (orientation preserving) qc embedding with Beltrami coefficient μ, u ∈ C²(Ω), u∘h^{−1} harmonic, ξ ∈ C_c^∞(Ω) real, f_u = 2∂_zu. Then
 −∫Δu ξ dA = ∫∇u·∇ξ dA = ∫[4Re(μf_u∂_zξ)−2|μ|²∇u·∇ξ]/(1−|μ|²) dA.
*Proof.* U = u∘h^{−1}, X = ξ∘h^{−1}: 0 = ∫∇U·∇X. With a₁ = (2∂_wU)∘h·h_z, a₂ = (2∂_wX)∘h·h_z the chain rule gives f_u = a₁+μ̄ā₁, so a₁ = (f_u−μ̄f̄_u)/(1−|μ|²), similarly for ξ, and (∇U·∇X)∘h·J_h = (1−|μ|²)Re(a₁ā₂) = [(1+|μ|²)∇u·∇ξ−4Re(μf_u∂_zξ)]/(1−|μ|²). ∎

**Constants.** Let q₀ be as in Statement 2, z₁ ∈ ½𝔻 with q₀(z₁) ≠ 0. Choose τ₁ ∈ {0,1} with ∂_xq₀(z₁)−2τ₁q₀(z₁) ≠ 0 and let 𝐰(z) = z−z₁ (τ₁ = 0) or 𝐰(z) = e^{z−z₁}−1 (τ₁ = 1). Fix ρ₁* > 0 such that B(z₁,4ρ₁*) ⊂ ½𝔻, 𝐰 is injective there with ½ ≤ |𝐰′| ≤ 2, and q̃ := (q₀/|𝐰′|²)∘𝐰^{−1} has ∂_{x̃}q̃ of constant sign and |∂_{x̃}q̃| ≥ c_q > 0 on 𝐰(B(z₁,4ρ₁*)) (z̃ = x̃+iỹ = 𝐰(z); at z₁, ∂_{x̃}q̃ = ∂_xq₀−2τ₁q₀). Put ρ₀ = 4^{−9}ρ₁*, B₀ = B(z₁,ρ₀), B₂ = B(z₁,4ρ₀). All constants C, C₈,… below depend on q₀ and these choices only.

**Lemma 8 (h is nearly a rotation).** There is C₈ such that for 0 < κ ≤ 1/C₈ and every h that is (α) a (1+κ)-bi-Lipschitz homeomorphism of ½𝔻 onto a plane domain, or (β) a (1+κ)-qc homeomorphism of 𝔻 onto 𝔻 with h(0) = 0: |μ_h| ≤ κ a.e. in ½𝔻, and in B(z₁,ρ₁*)
 h(z) = h(z₁)+R(z−z₁+V(z)), |R| = 1, |V| ≤ C₈κ, ∂_{z̄}V = μ_h(1+∂_zV), ‖∂_zV‖_{L^p(B(z₁,ρ₁*))} ≤ C₈pκ for 2 ≤ p ≤ 1/(C₈κ).
*Proof.* (α): the singular values of Dh lie in [1/(1+κ),1+κ], so |μ_h| ≤ ((1+κ)²−1)/((1+κ)²+1) ≤ κ. (β): |μ_h| ≤ κ/(2+κ). Let Ω = ½𝔻, resp. 𝔻, μ = μ_h1_Ω, and let h₁ = z+𝒞ω be the principal solution, ω = μ(1+Bω) (𝒞 Cauchy, B Beurling transform, ‖B‖_{L^p} ≤ Cp for p ≥ 2). For pκ ≤ 1/C: ‖ω‖_{L^p} ≤ Cκ, ‖Bω‖_{L^p} ≤ Cpκ, |𝒞ω| ≤ C(‖ω‖_{L³}+‖ω‖_{L^{3/2}}) ≤ Cκ. h = g∘h₁ with g conformal on h₁(Ω). *Claim: g′ = R(1+O(κ)) on h₁(B(z₁,ρ₁*)), |R| = 1.* Given the claim, put V = R̄(h−h(z₁))−(z−z₁); then |V| ≤ |𝒞ω−𝒞ω(z₁)|+Cκ ≤ Cκ, 1+∂_zV = R̄h_z = R̄g′(h₁)(1+Bω), so |∂_zV| ≤ C(κ+|Bω|); and ∂_{z̄}V = R̄μ_hh_z.
Claim in case (β): {|w| < 1−Cκ} ⊂ h₁(𝔻) ⊂ {|w| < 1+Cκ}, w₀ := h₁(0) = O(κ), and log|g(w)/(w−w₀)| is harmonic in h₁(𝔻) with boundary values −log|w−w₀| = O(κ). So it is O(κ) everywhere, and its conjugate function is constant up to O(κ) on |w| ≤ 4/5: g(w) = R(w−w₀)(1+O(κ)), and g′ = R(1+O(κ)) on |w| ≤ ¾ by Cauchy's estimate.
Case (α): |log|h_z|| ≤ κ a.e. g is univalent on h₁(B(z₁,4ρ₁*)), and |g(w)−g(w′)| is comparable to |w−w′| if |w−w′| is comparable to ρ₁* (h is bi-Lipschitz, h₁ = z+O(κ)). By Koebe's distortion theorem C^{−1} ≤ |g′| ≤ C on D′ = h₁(B(z₁,3ρ₁*)). So |1+Bω| = |h_z|/|g′∘h₁| ≥ C^{−1} and |log|1+Bω|| ≤ C|Bω| a.e. in B(z₁,3ρ₁*). Hence ∫_{D′}|log|g′||dA ≤ ∫(κ+C|Bω|)J_{h₁}dA ≤ Cκ (J_{h₁} ≤ |1+Bω|² is bounded in L²). By the mean value property log|g′| = O(κ) on h₁(B(z₁,2ρ₁*)), and its conjugate is constant up to O(κ) on h₁(B(z₁,ρ₁*)). ∎

**Lemma 9 (F ≈ 1 on B₀ forces φ ≈ const).** There is C₉ such that: let 0 < ϵ = |λ| ≤ κ ≤ 1/C₉, φ > 0 a solution of Δφ+λq₀φ = 0 in 𝔻 with φ(z₁) = 1, ψ = log φ; F a solution in 𝔻 with |F−1|+|∇F| ≤ C′ϵ on B₀ (C′ fixed), h as in Lemma 8, (F/φ)∘h^{−1} harmonic in h(B₀). Then |ψ|+|∇ψ| ≤ S := C₉κ^{4/5} on B₂.
*Proof.* By Harnack's inequality and elliptic estimates C^{−1} ≤ φ ≤ C, |∇ψ| ≤ C on B(z₁,3ρ₁*). u = Fe^{−ψ}, ∇u = e^{−ψ}(∇F−F∇ψ), Δu = −2∇ψ·∇u. Let χ ∈ C_c^∞(B₀), χ = 1 on B(z₁,ρ₀/2). (12.1) with ξ = χ² and |μ_h| ≤ κ gives |∫∇ψ·∇u χ²| ≤ Cκ∫|∇u|χ|∇χ|. Since −∇ψ·∇u = e^{−ψ}(F|∇ψ|²−∇ψ·∇F) and F ≥ ½,
 ∫|∇ψ|²χ² ≤ Cϵ∫|∇ψ|χ²+Cκ∫(ϵ+|∇ψ|)χ|∇χ| ≤ ½∫|∇ψ|²χ²+Cκ²,
so ‖∇φ‖_{L²(B(z₁,ρ₀/2))} ≤ Cκ. As ∂_{z̄}(2∂_zφ) = −λq₀φ/2, we have 2∂_zφ = P+O(ϵ) on B(z₁,3ρ₁*) with P holomorphic, |P| ≤ C there and |P| ≤ Cκ on B(z₁,ρ₀/4). Hadamard's three circles theorem for the radii ρ₀/4 < 4ρ₀ < ρ₁* gives |P| ≤ Cκ^θ on B₂ with θ = log(ρ₁*/(4ρ₀))/log(4ρ₁*/ρ₀) = 8/10. So |∇φ| ≤ Cκ^{4/5}, and ψ(z₁) = 0. ∎

**Lemma 10 (one triangle).** Let T be a closed triangle in 𝐰(B₂∖B̄(z₁,2ρ₀)) (coordinate z̃) without a side parallel to iℝ. There are C₁₀ = C₁₀(T) (the same for T′ as in Lemma 7) and c′₀ = c′₀(T) ∈ (0,1] such that for 0 < c′ ≤ c′₀ and 0 < ϵ ≤ ϵ₂(T,c′) the following holds. Let M = c′log(1/ϵ), ι ∈ {1,−1}, let 𝖪, F_*, Π, Θ be as in Lemma 7. Let |λ| = ϵ ≤ κ ≤ ϵlog(1/ϵ); φ, ψ, h, S as in Lemma 9 with |ψ|+|∇ψ| ≤ S on B₂; F a solution in 𝔻 with |F−F_*∘𝐰|+|∇(F−F_*∘𝐰)| ≤ C′ϵ on 𝐰^{−1}(𝖪); (F/φ)∘h^{−1} harmonic. Put ς = 1 if |Dh| ≤ 1+κ a.e. in ½𝔻, ς = −1 if |D(h^{−1})| ≤ 1+κ a.e. in h(½𝔻) (one of the two is assumed). Then
 ςι∫_T∂_{x̃}ψ dA ≥ −C₁₀κ/M−ϵ^{11/10}. (12.2)
*Proof.* All integrals are in the coordinate z̃; z = z(z̃) = 𝐰^{−1}(z̃), z′ = dz/dz̃; ψ, u, F are regarded as functions of z̃; the relation Δu = −2∇ψ·∇u and (12.1), for h̃ = h∘𝐰^{−1} with coefficient μ̃, |μ̃| ≤ κ, hold in this coordinate. With ξ = Π:
 2∫∇ψ·∇uΠ = ∫[4Re(μ̃f_u∂Π)−2|μ̃|²∇u·∇Π]/(1−|μ̃|²), ∂ = ∂_{z̃}. (12.3)
*Left side.* ∇u = e^{−ψ}(∇F−F∇ψ) = ∇F_*+O(S(1+|f_*|)) on 𝖪 (ϵ ≤ κ ≤ S). By Lemma 7(a),(b) the left side is 2∫_T∂_{x̃}ψ+O(S²e^{C₇M}+Sϵ^{2/5}).
*Right side.* f_u = f_*+O(S(1+|f_*|)), so by Lemma 7(b),(c) it is
 4Re∫μ̃f_*∂Π+O(κSe^{C₇M}) = 4Re∫μ̃∂²Θ+O(κ/M)+O(κSe^{C₇M}).
Let V be as in Lemma 8, Ṽ = V∘z(·), V₁ = Ṽ/z′. From h̃ = h(z₁)+R(z(z̃)−z₁+Ṽ): ∂̄V₁ = μ̃(1+V_z), where V_z = (∂_zV)∘z(·); and ∂V₁ = V_z−Ṽz″/z′² = V_z+O(κ). Let p = max(4,e^{C₇M}); p ≤ 1/(C₈κ) if C₇c′ ≤ 1/5 and ϵ is small. By interpolation ‖D²Θ‖_{L^{p/(p−1)}} ≤ (1+‖D²Θ‖_{L¹})·max(1,‖D²Θ‖_{L²})^{2/p} ≤ Ce^{C₇M}, so |∫μ̃V_z∂²Θ| ≤ κ·Cpκ·Ce^{C₇M} ≤ Cκ²e^{2C₇M}. Hence
 4Re∫μ̃∂²Θ = 4Re∫∂̄V₁∂²Θ+O(κ²e^{2C₇M}) = ∫Re(∂V₁)ΔΘ+O(κ²e^{2C₇M}) = ∫Re V_zΔΘ+O(κ/M+κ²e^{2C₇M}),
since ∫|ΔΘ| ≤ C/M. Also |∫Re V_zσ₂| ≤ ‖V_z‖_{L⁴}‖σ₂‖_{L^{4/3}} ≤ Cκ/M. So
 2∫_T∂_{x̃}ψ = ∫Re V_zσ₁+O(κ/M)+O(E), E = (S²+κS)e^{C₇M}+κ²e^{2C₇M}+Sϵ^{2/5}. (12.4)
*One-sided bounds.* Recall −ισ₁ ≥ 0, ∫|σ₁| ≤ C/M. If ς = 1, then |1+V_z| = |h_z| ≤ |Dh| ≤ 1+κ, so Re V_z ≤ κ a.e., and ι∫Re V_zσ₁ = −∫Re V_z|σ₁| ≥ −κ∫|σ₁|. If ς = −1, then |1+V_z| = |h_z| ≥ (smallest singular value of Dh) ≥ 1/(1+κ), so Re V_z ≥ −κ−½|V_z|² a.e., and −ι∫Re V_zσ₁ = ∫Re V_z|σ₁| ≥ −κ∫|σ₁|−½∫|V_z|²|σ₁|, where ∫|V_z|²|σ₁| ≤ ‖V_z‖²_{L^{2p}}‖σ₁‖_{L^{p/(p−1)}} ≤ C(pκ)². In both cases ςι∫Re V_zσ₁ ≥ −Cκ/M−Cκ²e^{2C₇M}. With (12.4) we get (12.2), because for C₇c′ ≤ 1/5, κ ≤ ϵlog(1/ϵ), S = C₉κ^{4/5}, e^{C₇M} ≤ ϵ^{−1/5}, all the terms of E (and Cκ²e^{2C₇M}) are ≤ ϵ^{23/20} for small ϵ. ∎

---

## 13. Proof of Statements 2 and 2'

**A spline.** For a ∈ ℂ∖{0} let δ_a be the image of the measure dt on [0,1] under t ↦ ta; ∂_aδ_a = δ_{\{0\}}−δ_{\{a\}} (unit masses, ∂_a = directional derivative). v₀ := δ_1∗δ_i∗δ_{1+i}∗δ_{1−i} is a nonnegative, compactly supported Lipschitz function ≢ 0. As ∂_1 = ½(∂_{1+i}+∂_{1−i}), ∂_i = ½(∂_{1+i}−∂_{1−i}), we have Δv₀ = ½∂_1(∂_{1+i}+∂_{1−i})v₀+½∂_i(∂_{1+i}−∂_{1−i})v₀; here e.g. ∂_1∂_{1+i}v₀ = (δ_{\{0\}}−δ_{\{1\}})∗(δ_{\{0\}}−δ_{\{1+i\}})∗(δ_i∗δ_{1−i}), and δ_i∗δ_{1−i} is the indicator function of the parallelogram spanned by i and 1−i. So Δv₀ is a linear combination of indicator functions of parallelograms with vertices in ℤ[i] and sides parallel to 1, i, 1±i; hence it is a.e. constant on each triangle of the mesh formed by the lines x ∈ ℤ, y ∈ ℤ, x±y ∈ ℤ. Let v(z̃) = v₀(e^{−iπ/8}(z̃−p)/t), t > 0: Δv = Σ_{j}𝒵_j1_{T_j} a.e. with finitely many triangles T_j with disjoint interiors, 𝒵_j ≠ 0, whose sides have the directions π/8, 5π/8, 3π/8, −π/8; none is vertical.

**Choice of the constants and of F.** Choose p^↑, p^↓ and t such that the supports of the corresponding splines v^↑, v^↓ lie in disjoint discs in 𝐰(B₂∖B̄(z₁,2ρ₀)) (z̃-plane). Let T_j, 𝒵_j, j ∈ 𝔍 = 𝔍^↑ ∪ 𝔍^↓, be the triangles of both. Let ε_q be the sign of ∂_{x̃}q̃ and c_v = min over ↑,↓ of ∫|∂_{x̃}q̃|v dA > 0. Let C₁₀ be the maximum of the constants C₁₀(T_j), c′ the minimum of the c′₀(T_j), 
 c := min(1, c′c_v/(4C₁₀Σ_j|𝒵_j|)).
Let λ be real, ϵ = |λ| > 0 small, M = c′log(1/ϵ), κ = cϵlog(1/ϵ). For ϵ ≤ λ₀(q₀) we have ϵ ≤ κ ≤ ϵlog(1/ϵ), and κ is as small as needed in Lemmas 8–10. Put s_λ = −sgn(λ)ε_q, ς_j = 1 for j ∈ 𝔍^↑, ς_j = −1 for j ∈ 𝔍^↓, and
 ι_j = −ς_js_λ sgn(𝒵_j). (13.1)
Let T_j^- ⊂ T_j be the homothetic triangle whose sides have distance ϵ from those of T_j, and let 𝖪_j, F_{*,j}, Π_j, Θ_j be given by Lemma 7 for T_j^-, ϵ, c′, ι_j. As 𝖪_j ⊂ {dist(·,T_j^-) ≤ ϵ²}, the sets 𝖪_j are disjoint.
*There is a solution F of ΔF+λq₀F = 0 in 𝔻 with |F−1|+|∇F| ≤ C′ϵ on B₀ and |F−F_{*,j}∘𝐰|+|∇(F−F_{*,j}∘𝐰)| ≤ C′ϵ on 𝐰^{−1}(𝖪_j), j ∈ 𝔍.*
Indeed, let 𝖪_j′ ⊃ 𝖪_j be defined as 𝖪_j, but with y₁/4 instead of y₁/2; it has the same properties, and 𝖪_j ⊂ int 𝖪_j′. The compact sets B̄(z₁,3ρ₀/2) and 𝐰^{−1}(𝖪_j′) are disjoint and none of them separates the plane, so their union does not separate the plane (Janiszewski). Let 𝒩_j be small disjoint neighbourhoods of 𝐰^{−1}(𝖪_j′), disjoint from B(z₁,7ρ₀/4), in which F_{*,j}∘𝐰 is harmonic and bounded by C, and let r₀ = 0 on ∂B(z₁,5ρ₀),
 Δr₀+λq₀r₀ = −λq₀[1_{B(z₁,7ρ₀/4)}+Σ_j1_{𝒩_j}F_{*,j}∘𝐰] in B(z₁,5ρ₀).
Then |r₀|+|∇r₀| ≤ Cϵ, and 1+r₀ near B̄(z₁,3ρ₀/2), F_{*,j}∘𝐰+r₀ near 𝐰^{−1}(𝖪_j′) solve ΔF+λq₀F = 0. Apply (0.5) (with an error so small that the gradients on the smaller sets are also approximated up to ϵ).

**Conclusion.** Let φ > 0 be a solution in 𝔻 and h as in Statement 2 or 2' with (F/φ)∘h^{−1} harmonic; we may assume φ(z₁) = 1 and that h preserves the orientation. Suppose that the assertion of the statement fails, i.e. h is (1+κ)-bi-Lipschitz on ½𝔻 (Statement 2; then |Dh| ≤ 1+κ a.e. in ½𝔻), or h is (1+κ)-qc of 𝔻 onto 𝔻, h(0) = 0, and |Dh| ≤ 1+κ a.e. in ½𝔻 or |D(h^{−1})| ≤ 1+κ a.e. in h(½𝔻) (Statement 2'). In the case of a bound for |Dh| let v = v^↑, 𝔍′ = 𝔍^↑, in the case of a bound for |D(h^{−1})| let v = v^↓, 𝔍′ = 𝔍^↓. By Lemma 9, |ψ|+|∇ψ| ≤ S on B₂ (also in the coordinate z̃, with another C₉). By Lemma 10 for T_j^- and (13.1), for j ∈ 𝔍′
 s_λ𝒵_j∫_{T_j^-}∂_{x̃}ψ dA ≤ |𝒵_j|(C₁₀κ/M+ϵ^{11/10}),
and |∫_{T_j∖T_j^-}∂_{x̃}ψ| ≤ CSϵ. On the other hand, Δ_{z̃}ψ = −λq̃−|∇ψ|² (from Δφ+λq₀φ = 0), so by partial integration
 Σ_{j∈𝔍′}𝒵_j∫_{T_j}∂_{x̃}ψ = ∫∂_{x̃}ψ Δv = ∫∂_{x̃}(Δψ)v = −λ∫∂_{x̃}q̃ v+∫|∇ψ|²∂_{x̃}v = s_λϵ∫|∂_{x̃}q̃|v+O(S²).
Multiply by s_λ:
 ϵc_v−CS² ≤ Σ_j|𝒵_j|(C₁₀κ/M+ϵ^{11/10}+CSϵ) ≤ ¼c_vϵ+C(ϵ^{11/10}+Sϵ),
because κ/M = (c/c′)ϵ and by the choice of c. As S² = C₉²κ^{8/5} ≤ ϵ^{3/2} for small ϵ, this is false for 0 < ϵ ≤ λ₀, λ₀ depending on q₀ only. ∎ **Statements 2 and 2' are proved** (with the same F, c and λ₀).

*Remarks.* (1) The factor log(1/|λ|) comes from M: all norms of the test functions are ≤ e^{CM}, and they may be as large as a small power of 1/|λ|. (2) For q₀ ≡ 1 and |φ−1| ≤ C₀|λ| this contains (A3), with the larger constants 1+c|λ|log(1/|λ|); (A3) does not contain Statement 2 (there φ is close to 1 and the constant is 1+M|λ|).

---

## 14. Points that decide the validity (for the comparison with other proofs)

1. *One bound only (Statements 1, 1').* The single place where a Lipschitz bound enters is (4.3), i.e. ιlog|∇U|∘h ≤ log L+ιlog|∇u|. For |D(h^{−1})| ≤ L the walk has to satisfy Re g ≤ C_M, for |Dh| ≤ L it has to satisfy Re g ≥ −C_M; accordingly log|Ψ′| = ±M(Q−Q(0)). The value Q = π/2−… on the vertical side of W (Lemma 2) covers the places where the walk leaves W through that side; under a quasisymmetric change of the boundary measure this may happen on most of the boundary, so this correction cannot be omitted.
2. *Quasiconformality* enters in three places: compactness; Lemma 1(iv) (the walk is stopped on most of the boundary for every doubling measure |Φ(·)|, because every active arc contains a definite proportion of points that are stopped after m₀ steps); Lemma 3.
3. *Order of the limits:* n → ∞ for fixed M (Lemma 4 needs the bound 𝒩 of g_n, b_n to be independent of n; it is, because N′ does not depend on δ₂, k₀); then M → ∞.
4. *Flux:* both arcs are needed, with opposite signs (s = ±1), since ∂_nU = tan θ₁·∂_tU changes its monotonicity with the sign of ∂_tU.
5. *Statements 2, 2': the size of M.* The number of scales in Lemma 6 is exponentially large in M, and the smallest scale is exp(−e^{CM}). This is harmless: the smallest scale enters only through log(1/scale) ≤ e^{CM} (integral (11.3), and the exponent p in the L^p bound ‖∂_zV‖_{L^p} ≤ Cpκ). What limits M to c′log(1/|λ|) are the factors |Ψ_k′|^{±1} ≤ e^{πM}.
6. *No bound for φ (Statement 2):* Lemma 9; it uses that F ≈ 1 on B₀ and Δ(1/φ) = 2|∇φ|²/φ³+O(|λ|). The exponent 4/5 > 1/2 makes |∇log φ|² = o(|λ|); this is why the triangles lie in 4ρ₀ > |z−z₁| > 2ρ₀ with ρ₀ = 4^{−9}ρ₁*.
7. *Statement 4:* only the harmonic structure of 1' in single Whitney boxes, (9.2) and (9.5) are used; "onto 𝔻" is used in (9.5) and nowhere else.

*Not checked beyond the usual care:* the exact numbering in the quoted books. (A3) is stated with F in ℝ²; for constant q₀ our F can also be taken in ℝ², by (0.5) in ℂ.

End of the report: 29 Dec 2026 19:59 (Pacific time). Level 1.
