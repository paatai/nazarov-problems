Curated by Paata Ivanisvili

# Blind reconstruction A — target `algebraic-variance-limit` (N094), **level 1**

Role: BLIND RECONSTRUCTOR at **level 1** (hypotheses and claimed conclusions only; no lemma statements were given), brief
`targets/algebraic-variance-limit/blind_statements_A.md`, claims P1–P6. Started 2026-12-21 10:13 PT.

## Verdicts

| Claim | Verdict | Main route of my proof |
|---|---|---|
| P1 (Kostlan on ℝP^m, all n) | **VALID** | Theorem G (§8) for X = ℂP^m and F = N_d = N'_n (weight a = 1); vol_g(ℝP^m) = ½\|𝕊^m\| (§9.1) |
| P2 (self-antipodal components) | **VALID** | Theorem G for X = ℂP^m and F = N_conn (weight a = 0); N_conn = N_self because X̃ = 𝕊^m and f̃_n = f_n (§9.2); then N = 2N' − N_self and Cauchy–Schwarz; for ℝP^m ∖ Z, 0 ≤ Ω' − N' ≤ 1 by mod-2 duality (§9.4) |
| P3 (every real projective manifold) | **VALID** | Theorem G for F = N_d (weight 1) |
| P4 (nodal domains) | **VALID** | deterministic b_0(ℝX) − b_1(ℝX; 𝔽₂) ≤ Ω_d − N_d ≤ b_0(ℝX) (mod-2 Lefschetz duality, §9.4), then P3 |
| P5 (the double cover) | **VALID** | Theorem G for F = Ñ_d (weight 2) and F = N_conn (weight 0) |
| P6 (novelty) | **VALID as far as the searches show** (literature claim) | arXiv and OpenAlex searches (§10): no published limit for m ≥ 2; m = 1 known (Letendre–Puchol, Ancona, Dalmao, Ancona–Letendre); closest m ≥ 2 result is a lower bound of polynomial order on 𝕊² (Nazarov–Sodin 2020), not a limit |

**Theorem G.** Let (X, c_X, L, c_L, h) be as in the brief (m ≥ 2, ℝX ≠ ∅). For F ∈ {N_d, Ñ_d, N_conn}, with weights
a_F = 1, 2, 0 respectively,
$$\lim_{d\to\infty}d^{-m/2}\operatorname{Var}F=a_F^2\,\operatorname{vol}_g(\mathbb RX)\,\sigma^2_{BF}(m).$$
Here N_conn is the number of components of Z(s_d) ∩ ℝX whose preimage in X̃ is connected, and Ñ_d = 2N_d − N_conn.

Nothing I found contradicts P1–P5. The Kostlan case of Theorem G with F = Ñ_d reproduces N094 item (6) (2|𝕊^m|σ²_BF, §9.3), and with F = N_d
it gives P1; the constants agree through vol_g(ℝP^m) = ½|𝕊^m|.

**Route in one paragraph.** The weight a_F is the number of lifts to X̃ of a singular point that a jump of F "sees": a regular crossing of
the discriminant is one Morse surgery at one point p ∈ ℝX, i.e. two surgeries at the two lifts of p in X̃. On a good event (at most one
component through the surgery ball reaches distance R in the scale d^{−1/2}), the jump of F equals a_F times a local jump computed in that
ball; for N_conn it is 0, because the deck involution of X̃ commutes with the identifications that make the jump local. The rest is the
architecture of the verified N094 item (6), transplanted from 𝕊^m to ℝX with the verified Bergman inputs of item (5): the finite-dimensional
pivotal identity (valid for every bounded F that is locally constant off the discriminant), a signed two-point Kac–Rice formula with an
integrable majorant uniform in d, convergence of the conditioned (Palm) local fields to conditioned Bargmann–Fock fields, and the verified
fact that a conditioned Bargmann–Fock field has at most one unbounded nodal component.

## Reading record
- Opened: `targets/ROLES.md`; `targets/algebraic-variance-limit/blind_statements_A.md`; `problems/N094-*/problem.tex`;
  `targets/kostlan-variance-limit/AUDIT.md`; `targets/kostlan-variance-limit/constructor_A.md` (lines 1–566);
  `targets/algebraic-variance/AUDIT.md`; `targets/algebraic-variance/constructor_A.md` (lines 93–590);
  `targets/kostlan-variance/AUDIT.md` (md5 lines only); `targets/kostlan-variance/constructor_A.md` (lines 41–340); directory listings of
  these three folders.
- Not opened: any other file of `targets/algebraic-variance-limit/` (I only created my two outputs), the in-flight folders
  `algebraic-upper-tail`, `longrange-variance-order`, `fiid-o2`, any `*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, the git history of the
  target. The problem sheets N095 and N096 were not needed. No git command was run.
- Third-party sources, saved under `/tmp` only: arXiv API listings and abstracts, OpenAlex listings (§10), the full texts of [Let19]
  (arXiv:1608.05658v5, for the normalisations in §2.1) and of arXiv:2512.17076 (skimmed for P6).

---

## 1. Setting and notation

- (X, c_X), (L, c_L), h, m ≥ 2, ℝX ≠ ∅ as in the brief. ω := (i/2)R^L, g := ω(·, J·), restricted to ℝX; dV_X = ω^m/m!. ρ_g, dV_g are the
  distance and volume of (ℝX, g) (ρ_g = ∞ across components of ℝX); d_X is the distance of (X, g).
- g_d := d·g, ρ_d = √d ρ_g, dV_d = d^{m/2} dV_g. c_d := (d/π)^{m/2}.
- ℝH⁰(X, L^d) ≅ ℝ^D with an orthonormal basis S_1, …, S_D for ⟨s, t⟩ = ∫_X h^d(s, t) dV_X; s_ξ := Σ ξ_j S_j, s_d := s_X with
  X ~ N(0, I_D) (the letter X is overloaded as in the verified files; it never causes ambiguity). X̃ := independent copy;
  X^t := tX + √(1−t²) X̃; γ_t the density of (X, X^t).
- π : X̃ → ℝX the double cover by h-unit vectors of ℝL, ι : e ↦ −e its deck involution. For ξ ∈ ℝ^D, f̃_ξ(e) := h^d(s_ξ(π e), e^{⊗d}).
  Since ℝL^d_x is a real line containing s_ξ(x) and e^{⊗d} ≠ 0, Z(f̃_ξ) = π^{−1}(Z(s_ξ) ∩ ℝX), and f̃_ξ ∘ ι = (−1)^d f̃_ξ.
- Discriminant (as in [AV] §6): C_0(ξ) := {x ∈ ℝX : s_ξ(x) = 0, ∇s_ξ(x) = 0}, Δ := {C_0 ≠ ∅}, Δ_reg := {C_0(ξ) = {p}, Hessian at p
  non-degenerate}, Δ_sing := Δ ∖ Δ_reg. For ξ ∉ Δ:
  - N(ξ) := b_0(Z(s_ξ) ∩ ℝX), Ñ(ξ) := b_0(Z(f̃_ξ)), N_conn(ξ) := #{components C of Z(s_ξ) ∩ ℝX with π^{−1}(C) connected};
  - on Δ (Lebesgue-null and closed) put all three equal to 0. Then N_d = N(X), Ñ_d = Ñ(X), and N_conn of the brief is N_conn(X), a.s.
- Chart fields ([AV] §1): for x ∈ ℝX, E_x(u) := exp_x(u/√d) (the g_d-exponential map at x in a g_d-orthonormal basis), ζ_x the real normal
  frame of L^d at x (I2), and for a real section s, [s]_x(u) := c_d^{−1}⟨s(E_x u), ζ_x(E_x u)⟩_{h^d}. F_x := [s_d]_x has covariance
  k_{d,x}(u, v) := c_d^{−2}E_d(u/√d, v/√d) in the trivialization ζ_x. Y(x) := (⟨S_j(x), ζ⁰_x⟩)_j for a real unit ζ⁰_x ∈ ℝL^d_x,
  Ŷ := Y/|Y|, K̂(x, y) := |⟨Ŷ(x), Ŷ(y)⟩|.
- One-/two-point objects ([AV] §1, §6): U_ξ(x) = (f_ξ, e_1f_ξ, …, e_mf_ξ)(x) with f_ξ = c_d^{−1}⟨s_ξ, ζ⟩ and a g_d-orthonormal frame;
  A_x = Cov U_X(x); B, C, Ŝ = I − CᵀC with eigenvalues 0 ≤ σ̂_1 ≤ … ≤ σ̂_{m+1} ≤ 1; Θ(x) := det Cov(∇f_X(x) | f_X(x)); H_ξ(x) the g_d-Hessian;
  L_x := {ξ : x ∈ C_0(ξ)}.
- Bargmann–Fock (BF): F on ℝ^m with 𝔼F(x)F(y) = e^{−|x−y|²/2}; σ²_BF(m) as in the brief and [KVL] §1.

Cited files (all verified, versions as recorded in their `AUDIT.md`):
- **[AV]** `targets/algebraic-variance/constructor_A.md`, version 2.1, md5 f971948f…, 978 lines (N094 item (5)).
- **[KVL]** `targets/kostlan-variance-limit/constructor_A.md`, version 2.1, md5 bb7a445a…, 820 lines (N094 item (6)).
- **[KV]** `targets/kostlan-variance/constructor_A.md`, md5 6030a210…, 682 lines (N094 items (1)–(2)).

---

## 2. Imported results, with hypotheses, and the check of the hypotheses

### 2.1 Bergman-kernel inputs (as stated in [AV] §2; checked against the sources by the hostile audit of `algebraic-variance`, audit §2)
Standing hypotheses: X compact Kähler (projective), L positive with real structure, h real; ω = (i/2)R^L (Letendre's convention).
- **(I1)** [Let19, Prop. 2.6]: 𝔼[s_d(x) ⊗ s_d(y)*] = E_d(x, y) := Σ_j S_j(x) ⊗ S_j(y)*, for every d.
- **(I2)** [Let19, §3.1]: fix R_X > 0 with 2R_X below the injectivity radius of (X, g). For x ∈ ℝX, exp_x maps B_{T_xℝX}(0, 2R_X)
  diffeomorphically onto B_{ℝX}(x, 2R_X), and parallel transport of a unit ζ⁰ ∈ ℝL^d_x along radial geodesics gives a unitary frame ζ_x on
  B_X(x, 2R_X) that is real on ℝX.
- **(I3) Near-diagonal expansion** [DLM06, Thm 4.18′] in the form [Let19, Thm 3.5]: there is C' > 0 and for every p a C_p such that for
  k ≤ p, d ≥ 1, x ∈ ℝX, z, w ∈ B_{T_xX}(0, R_X), in the trivialization ζ_x,
  ‖D^k(E_d(z, w) − (d/π)^m exp(−(d/2)(‖z‖² + ‖w‖² − 2⟨z, w⟩))/√(ϰ(z)ϰ(w)))‖ ≤ C_p d^{m+p/2−1}(1 + √d(‖z‖ + ‖w‖))^{2m+6+p} e^{−C'√d‖z−w‖} + O(d^{−∞}),
  with ϰ the density of dV_X in the chart, ϰ(z) = 1 + O(‖z‖²) uniformly. **Normalisation:** after division by c_d² = (d/π)^m and the
  substitution z = u/√d, w = v/√d with u, v real, the leading term is exactly e^{−|u−v|²/2}, the BF covariance of the brief.
- **(I4) Off-diagonal decay** [MM15, Thm 0.1, holomorphic case = Thm 3.1 of arXiv:1310.3776], in the form of [Let19, Thm 3.9] with the
  distance d_X of X ([AV] fix F3): ‖E_d(x, y)‖_{C^k} ≤ C_k d^{m+k/2} e^{−C'√d d_X(x, y)} for d ≥ d_MM, x, y ∈ ℝX (hypotheses of [MM15]:
  complete, bounded geometry, iR^L(·, J·) > εg; all hold for compact Kähler X with g = ω(·, J·)).
- Distances ([AV] (DX1)–(DX3), (2.1)): with ρ̂_d(x, y) := ρ_d(x, y) on one component of ℝX and √d δ_0 across components (δ_0 > 0),
  e^{−C'√d d_X(x,y)} ≤ e^{−c_* ρ̂_d(x, y)}.

*Check.* Our data satisfy the standing hypotheses verbatim (they are the brief's). I use (I1)–(I4) only through the [AV] lemmas below. I
re-read the statements in [Let19] (arXiv:1608.05658v5, copy in `/tmp` only): §2.1 defines the Kähler form by ω|_Ω = (1/2i)∂∂̄ ln h_L(ζ, ζ)
for a local holomorphic frame ζ, i.e. ω = (i/2)R^L, and g = ω(·, i·); Prop. 2.6 is (I1); Thm 3.5 is (I3) exactly as written above (with
n = m); Thm 3.9 is stated there with the geodesic distance of the real locus, while [MM15] gives the bound with the distance of X, which is
weaker; (I4) above is the d_X version, as corrected in the `algebraic-variance` audit (fix F3), and only this version is used, through
(2.1). I did not re-derive (I3)–(I4) from [DLM06], [MM15]. I re-checked the normalisation independently in the Kostlan case (§9.1), which is
where the constant is tested.

### 2.2 From [AV] (verified, N094 item (5)); all statements for d ≥ d_1 unless said otherwise
- **[AV] Lemma 3.1 (charts).** For every k, R_1 there are C_{k,R_1}, d_{k,R_1} with, for d ≥ d_{k,R_1} and every x ∈ ℝX:
  (a) ‖k_{d,x} − k_BF‖_{C^k(B̄(0,R_1)²)} ≤ C_{k,R_1}/d; (b) E_x^*g_d = δ + ε with ‖ε‖_{C^k(B̄(0,R_1))} ≤ C_{k,R_1}/d, ρ_d(x, E_x u) = |u|, and
  the density of dV_d in the chart is 1 + O(1/d).
- **[AV] Lemma 4.1.** For every d, M_d := sup_ξ N(ξ) < ∞.
- **[AV] Lemma 5.3 (BF).** For v ≠ 0 the law of (F, ∇F)(0), (F, ∇F)(v) is non-degenerate; the 2-jet (F, ∇F, ∇²F)(0) is non-degenerate.
- **[AV] Prop. 5.1.** For d ≥ d_1 and x ≠ y in ℝX, ρ := ρ_d(x, y) ∈ (0, ∞]: (a) ‖A_x − I‖ ≤ C_1/d ≤ 1/(2m), Θ(x) ∈ [½, 2];
  (b) ‖B‖ + ‖C‖ + K̂(x, y) ≤ C_1 e^{−c_*ρ̂_d(x,y)}; (c) σ̂_2(x, y) ≥ c_1 min(ρ, 1)²; (d) det Ŝ ≥ c_1 min(ρ, 1)^{2m+6}, so the pair of 1-jets
  at x ≠ y is non-degenerate.
- **[AV] §6 + Lemmas 6.1–6.4.** Local frames ζ_α on O_α; Δ closed and Lebesgue-null; at ξ_0 ∈ Δ_reg with C_0(ξ_0) = {p_0}: a box
  𝒰 = Ψ((−ε, ε) × W), a smooth p(ξ), c(ξ) = f_ξ(p(ξ)), ∇c(ξ) = c_d^{−1}Y(p(ξ)), Δ ∩ 𝒰 = {c = 0} ⊂ Δ_reg, unit normal ν(ξ) = Ŷ(p(ξ)),
  𝒰_± = {±c > 0} ∩ 𝒰 connected (Lemma 6.1). Area formula (★) (Lemma 6.2):
  ∫ Σ_{p∈C_0(ξ)} g(p, ξ) dH^{D−1}(ξ) = ∫_{ℝX}∫_{L_p} g(p, ξ)|det H_ξ(p)|Θ(p)^{−1/2} dH^{D−m−1}(ξ) dV_d(p) for Borel g ≥ 0.
  Cor. 6.2′(a): H^{D−1}(Δ ∩ B_R) ≤ C_d R^{D−1}. Lemma 6.3: H^{D−1}(Δ_sing) = 0. Lemma 6.4: N locally constant off Δ; at ξ_0 ∈ Δ_reg,
  N ≡ N_± on 𝒰_± and |N_+ − N_−| ≤ 1; its proof (Steps 1–4) is [KV] Lemma 3.5′ with one Morse ball E_+ = φ^{−1}(B̄_δ) ⊂ ℝX.
- **[AV] Lemma 6.5 and Theorem P.** For N: BV structure DN = Jν H^{D−1}⌊Δ_reg and Φ'(t) = ∬_{Δ_reg²} J(ξ)J(η)⟨ν(ξ), ν(η)⟩γ_t,
  Var N_d = ∫_0^1 Φ'. **Scope (stated in [AV], and re-checked below in Prop. 3.3):** the proofs use only that N is Borel and bounded, locally
  constant off the closed Lebesgue-null Δ, constant on 𝒰_±, with bounded jump, Δ_sing closed and H^{D−1}-null, and Cor. 6.2′(a).
- **[AV] Lemma 7.1** (Gaussian disintegration): for W ~ N(0, Γ), Γ > 0, T onto, φ ≥ 0 Borel,
  ∫_{ker T} φ γ_W dH = √(det TT*) p_{TW}(0) 𝔼[φ(W) | TW = 0] (regression version).
- **[AV] Prop. 7.2** (two-point formula, unsigned) with p_t(p, q) := (2π)^{−(m+1)}(Θ(p)Θ(q))^{−1/2}∏_i(1 − t² + t²σ̂_i)^{−1/2}
  𝔼[|det H_X(p)||det H_{X^t}(q)| | U_X(p) = 0, U_{X^t}(q) = 0], and in its proof √(det TT*) p_{TW}(0) = (2π)^{−(m+1)}∏_i(1 − t² + t²σ̂_i)^{−1/2}
  for T = M(p) ⊕ M(q), W = (X, X^t).
- **[AV] Lemma 7.3** (Hessian factor ≤ c^H_m; every Hessian entry has variance ≤ 4); **Lemma 7.4** (∫_0^1∏_i(1 − t² + t²σ̂_i)^{−1/2}dt ≤
  C^{(1)}_m σ̂_2^{−(m−1)/2}); **proof of Theorem A:** sup_{p, d≥d_1} ∫_{ℝX} K̂(p, q) min(ρ_d(p, q), 1)^{1−m} dV_d(q) < ∞, by dyadic shells
  near p, unit shells with K̂ ≤ C_1e^{−c_*ρ_d} on the component of p, and K̂ ≤ C_1e^{−c_*δ_0√d} on the other components.

*Check.* [AV] assumes X connected in §§6–8. Theorem G for disconnected X follows from the connected case: the components X_i of X are
permuted by c_X; real sections on a pair of swapped components do not meet ℝX; the restrictions of s_d to distinct c_X-invariant components
are independent standard Gaussians (the L² product is orthogonal across components), and N_d, Ñ_d, N_conn and vol_g(ℝX) are sums over
these components. So **from now on X is connected**, as in [AV].

### 2.3 From [KV] (verified)
- **Lemma 3.5′.E** (Ehresmann with boundary): a proper smooth π : 𝒵 → (−κ_0, κ_0) with π and π|∂𝒵 submersions has a flow Φ_s moving fibres to
  fibres at unit speed and preserving ∂𝒵 and int 𝒵; hence 𝒵 ≅ π^{−1}(0) × (−κ_0, κ_0) over the interval.
- **Lemma 3.5′.G** (gluing) and the Morse-ball model facts (M1)–(M3) and the case analysis (α)–(δ) of Step 4 ("switching the inner part of
  one Morse ball changes b_0 of an incidence graph by at most 1", valid for any fixed rest-of-graph 𝒢⁰).

### 2.4 From [KVL] (verified, N094 item (6)); statements about functions on ℝ^m and the BF field only
- **Def. 4.1, Lemma 4.0** (gluing, general form), **Lemma 4.2** (local graphs Γ(h; R) stable along R-admissible C³ paths), **Def. 4.3**
  (R-regular g ∈ C³(B̄_{R+1}): g(0) = 0, ∇g(0) = 0, D²g(0) invertible; (g, ∇g) ≠ 0 on B̄_{R+1} ∖ {0}; 0 a regular value of g|∂B_{r_1} and
  g|∂B_R; parameter triples (δ, M_2, μ); the convex set 𝒫_R(g; δ, M_2, μ)), **Lemma 4.4** (Γ(g ± p; R) independent of p ∈ 𝒫_R),
  **Def. 4.5** (Γ^±(g; R), a^±, c^±, 𝗷_R(g) := a^+ − a^−, Good_R(g) := {c^+ ≤ 1, c^− ≤ 1}), **Lemma 4.6** (if g is R-regular and g_k → g in
  C²(B̄_{R+1}), g_k ∈ C³, g_k(0) = 0, ∇g_k(0) = 0, then for large k: g_k is R-regular, 𝗷_R(g_k) = 𝗷_R(g), Good_R(g_k) = Good_R(g); 𝗷_R and
  𝟏_{Good_R} are Borel). The radii r_1 ∈ [½, 1] and R_k ∈ [k, k+1] are those fixed in [KVL] §4.
- **Lemma 5.3** (BF): if g ∈ C³(ℝ^m) has a non-degenerate critical point at x at level 0 and no other, lies in Morse_x(Λ_L) for all large L,
  and g(x + ·)|B̄_{R+1} is R-regular, then Good_R ⇒ d_xΦ_∞(g) = 𝗷_R(g(x + ·)); and |d_xΦ_∞| ≤ 3 [McA26, Lemma 3.9].
- **BF Palm pair and Lemma 6.2.** For u ≠ 0, t ∈ [0, 1): F, F̃ independent BF, F^t = tF + t̄F̃, V := (F(0), ∇F(0), F^t(u), ∇F^t(u)) with
  covariance Σ^{BF}_t(u) ≥ (1 − t)I; (G, G^t) the regression of (F, F^t) on V; h := G^t(u + ·); W := |det D²G(0)||det D²G^t(u)|. A.s.
  G|B̄_{R_k+1} and h|B̄_{R_k+1} are R_k-regular for all k, and the hypotheses of Lemma 5.3 hold at 0 for G and at u for G^t.
- **Prop. 7.4.** A.s. Good_{R_k}(G) and Good_{R_k}(h) hold for all large k. (Severo's uniqueness of the unbounded component, transferred to the
  Palm fields by Cameron–Martin and a flow argument; [KVL] §7.)
- **§9.1 notation and §9.3 identification.** μ^t_{0,u}(d_0Φ_∞ d^t_uΦ_∞) = (2π)^{−(m+1)}(det Σ^{BF}_t(u))^{−1/2} 𝔼[d_0Φ_∞(G) d_uΦ_∞(G^t) W]
  and ∫_{ℝ^m} e^{−|u|²/2}∫_0^1 μ^t_{0,u}(d_0Φ_∞ d^t_uΦ_∞) dt du = σ²_BF(m), by [McA26, Theorem 2.3(1)] (arXiv v2 numbering; BF satisfies its
  assumptions Basic and CovDecay-Int) and the symmetry (F, F^t) =_d (F^t, F); σ²_BF(m) is also the constant of [BMM24, Thm 1.2].

*Check.* I read §§4–7 and §9 of [KVL]: none of these statements involves n or the sphere, except that the radii avoid the countable set
𝒵 = ∪_n Z_n, which is empty ([KVL] §2.1); the radii are just fixed numbers for us. The published inputs behind them were checked against the
sources in the `kostlan-variance-limit` audit.

### 2.5 Standard tools
Bulinskaya's lemma [AT07, Lemma 11.2.10] (if T is a compact subset of a d'-dimensional C¹ manifold and f : T → ℝ^{d'+1} is a random field with
a.s. C¹ paths whose one-point densities are bounded uniformly on T, then a.s. f has no zero on T); Gaussian regression and the "t̄-trick" ([KVL] §2.5: if W is independent of (Y_1, Y_2), Cov W > 0 and t̄ > 0, then
rank Cov(Y_1, tY_2 + t̄W) = rank Cov Y_1 + dim W); Skorokhod's representation; Sobolev embedding and Arzelà–Ascoli; continuous dependence of
solutions of ODEs and of their derivatives in the initial data on C^k coefficients (e.g. Hartman, *Ordinary Differential Equations*, Ch. V);
Lefschetz duality with 𝔽₂ coefficients for compact manifolds with boundary.

---

## 3. The three counts and the pivotal identity for general F

**Lemma 3.1 (deterministic facts).** Let d ≥ 1.
- (a) For ξ ∉ Δ: Ñ(ξ) = 2N(ξ) − N_conn(ξ), and 0 ≤ N_conn ≤ N ≤ M_d, Ñ ≤ 2M_d.
- (b) N, Ñ and N_conn are locally constant on ℝ^D ∖ Δ, hence Borel.

*Proof.* (a) Z̃ := Z(f̃_ξ) = π^{−1}(Z), Z := Z(s_ξ) ∩ ℝX. For a component C of Z, π^{−1}(C) is open and closed in Z̃ (the components of Z are
open and closed in Z), and it is a double cover of C, so it has one component (ι-invariant) or two (swapped by ι, each mapped onto C). Every
component of Z̃ lies in one π^{−1}(C). Summing, Ñ = Σ_C b_0(π^{−1}C) = 2N − N_conn. The bounds follow from [AV] Lemma 4.1.
(b) Let B ⊂ ℝ^D ∖ Δ be a ball. As in the proof of [AV] Lemma 6.4(a), 𝒵_B := {(x, ξ) ∈ ℝX × B : s_ξ(x) = 0} is a smooth manifold and its
projection to B is a proper submersion (in a local frame, ∇_x f_ξ(x) ≠ 0 at every zero because ξ ∉ Δ; ℝX is compact), hence a trivial
fibration (Ehresmann). 𝒵̃_B := (π × id)^{−1}(𝒵_B) = {(e, ξ) : f̃_ξ(e) = 0} is a smooth manifold (π × id is a
two-sheeted covering), and its projection to B is a proper submersion (composition of a finite covering and a proper submersion), hence also
trivial. For a trivial fibration over a connected base, the inclusion of a fibre induces a bijection on π_0. So N(ξ) = b_0(𝒵_B) and
Ñ(ξ) = b_0(𝒵̃_B) are constant on B, and so is N_conn = 2N − Ñ. A function locally constant on an open set and 0 on the closed complement is
Borel. □

**Lemma 3.2 (jumps).** Let d ≥ d_1 and ξ_0 ∈ Δ_reg, with 𝒰_± as in [AV] Lemma 6.1(b). Each F ∈ {N, Ñ, N_conn} is constant on 𝒰_±, with
values F_±, and J_F(ξ_0) := F_+ − F_− satisfies |J_N| ≤ 1, |J_Ñ| ≤ 2, |J_conn| ≤ 4. Set c_N := 1, c_Ñ := 2, c_conn := 4.

*Proof.* Constancy: 𝒰_± are connected subsets of ℝ^D ∖ Δ (Lemma 3.1(b)). |J_N| ≤ 1 is [AV] Lemma 6.4(b). For Ñ, lift the proof of [AV]
Lemma 6.4(b) to X̃. Its Morse ball E_+ ⊂ ℝX (a closed coordinate ball around p_0) is contractible, so π^{−1}(E_+) = Ẽ_1 ⊔ Ẽ_2 with
ι(Ẽ_1) = Ẽ_2 and π : Ẽ_i → E_+ a diffeomorphism. On Ẽ_i, f̃_κ = ε_i⟨f_κ, ζ⟩ ∘ π with a constant sign ε_i (two real unit sections of ℝL^d on a
connected set differ by a constant sign), so Z̃ ∩ Ẽ_i is the lift of the model zero set {Q = −κ} ∩ B̄_δ of [AV] Step 1, including the
port trivialization (M2). Outside, M̃' := π^{−1}(ℝX ∖ int E_+) carries the total space (π × id)^{−1}(𝒵) of [AV] Step 2: a manifold with boundary
(local diffeomorphism), with proper projection to (−κ_0, κ_0) which is a submersion on it and on its boundary. [KV] Lemma 3.5′.E gives the
flow, and the labelling argument of [KV] Step 2 (each boundary component of the total space is the trivialized family of one lifted model port)
applies verbatim. By [KV] Lemma 3.5′.G, Ñ(f̃_κ) = b_0(𝒢̃_κ) with a κ-independent M̃'-side and two ball sides given by the model with c = −κ.
Switching Ẽ_1 and then Ẽ_2 changes b_0 by at most 1 each ([KV] Step 4, cases (α)–(δ), which hold for any rest-of-graph). So |J_Ñ| ≤ 2. Finally
J_conn = 2J_N − J_Ñ by Lemma 3.1(a). □

**Proposition 3.3 (pivotal identity for general F).** Let d ≥ d_1 and let F : ℝ^D → ℝ be bounded and Borel, locally constant on ℝ^D ∖ Δ, with
|J_F| ≤ c_F at every point of Δ_reg (J_F as in Lemma 3.2, in the direction ν). Then F ∈ BV_loc with DF = J_F ν H^{D−1}⌊Δ_reg (and J_Fν does
not depend on the frame), Φ_F(t) := 𝔼[F(X)F(X^t)] lies in C([0, 1]) ∩ C¹((0, 1)), and
$$\Phi_F'(t)=\iint_{\Delta_{reg}^2}J_F(\xi)J_F(\eta)\langle\nu(\xi),\nu(\eta)\rangle\gamma_t(\xi,\eta)\,dH^{D-1}dH^{D-1},\qquad
\operatorname{Var}F(X)=\int_0^1\Phi_F'(t)\,dt .$$
This applies to F = N, Ñ, N_conn, by Lemmas 3.1–3.2.

*Proof.* This is [AV] Lemma 6.5 + Theorem P with F in place of N; [AV] states that those proofs use only the properties assumed here. I
re-checked the three steps, written out briefly.
- *BV.* For ψ ∈ C¹_c(ℝ^D; ℝ^D) supported in a box 𝒰 at ξ_0 ∈ Δ_reg: F = F_± on 𝒰_±, and Gauss–Green on the two sides of the hypersurface
  {c = 0} ∩ 𝒰 (where ν = ∇c/|∇c| points into 𝒰_+) gives ∫F div ψ = −∫_{Δ∩𝒰} J_F⟨ψ, ν⟩ dH^{D−1}. For ψ supported in ℝ^D ∖ Δ, ∫F div ψ = 0
  (F is constant near each point). By a partition of unity the formula holds for every ψ supported off the closed set Δ_sing. For general ψ,
  cover the compact H^{D−1}-null set Δ_sing ∩ supp ψ by finitely many balls B(x_i, r_i) of radii < δ with Σ r_i^{D−1} < δ, and let
  φ_δ ∈ C^∞_c, 0 ≤ φ_δ ≤ 1, equal to 1 near Δ_sing ∩ supp ψ, supported in ∪B(x_i, 2r_i), with ∫|∇φ_δ| ≤ C_D δ. Apply the formula to
  (1 − φ_δ)ψ; the remainder ∫F div(φ_δψ) is at most ‖F‖_∞(‖div ψ‖_∞|supp φ_δ| + ‖ψ‖_∞C_Dδ) → 0, and ∫J_Fφ_δ⟨ψ, ν⟩dH → 0 by dominated
  convergence (|J_F| ≤ c_F, H^{D−1}(Δ ∩ supp ψ) < ∞ by Cor. 6.2′(a), φ_δ → 0 pointwise on Δ_reg). Hence DF = J_Fν H^{D−1}⌊Δ_reg and
  |DF|(B_R) ≤ c_F C_d R^{D−1}.
- *Heat identity.* γ_t(x, y) = ∏_i g_t(x_i, y_i), with g_t the density of (Z, tZ + t̄Z'), and ∂_t g_t = ∂_a∂_b g_t (Mehler kernel), so
  ∂_tγ_t = Σ_i ∂_{x_i}∂_{y_i}γ_t with Gaussian bounds C(1 + |x| + |y|)⁴e^{−(|x|²+|y|²)/4} for t in compacts of (0, 1). Differentiation under the
  integral (|F| bounded) and two integrations by parts against DF (allowed: γ_t is smooth with Gaussian decay and |DF|(B_R) grows
  polynomially) give the formula for Φ_F'. Continuity of Φ_F on [0, 1]: X^{t_0} avoids the closed null set Δ a.s. and F is locally constant
  off Δ and bounded.
- *Variance.* By the Wiener chaos expansion, Φ_F(t) = Σ_k t^k‖Π_kF‖², so Φ_F(1) − Φ_F(0) = 𝔼F² − (𝔼F)² = Var F, Φ_F' ≥ 0, and
  Var F = ∫_0^1Φ_F'. □

---

## 4. Localisation of the jumps (ℝX and X̃)

For p ∈ ℝX fix a real unit ζ⁰_p ∈ ℝL^d_p and put ν_p := Ŷ(p) (built with ζ⁰_p). For F as in Prop. 3.3 and ξ ∈ L_p define
$$j^F_p(\xi):=\mathbf 1_{\Delta_{reg}}(\xi)\lim_{\kappa\downarrow0}\big[F(\xi+\kappa\nu_p)-F(\xi-\kappa\nu_p)\big].$$
If ξ ∈ Δ_reg and C_0(ξ) = {p}, take the frame ζ near p with ζ(p) = ζ⁰_p in [AV] Lemma 6.1(b): then p(ξ) = p, ν(ξ) = ν_p and
c(ξ ± κν_p) = ±c_d^{−1}|Y(p)|κ + o(κ), so ξ ± κν_p ∈ 𝒰_± for small κ > 0, the limit is attained, and **j^F_p(ξ) = J_F(ξ)**. Replacing ζ⁰_p
by −ζ⁰_p changes ν_p and j^F_p into their negatives. (p, ξ) ↦ j^F_p(ξ) is Borel once ζ⁰_p is chosen Borel in p (e.g. ζ⁰_p := ζ_α(p) on a
Borel partition subordinate to the frame domains O_α).

**Lemma 4.1 (localisation).** Let d ≥ d_1, R ∈ {R_k} with R + 1 < R_X√d, ξ ∈ Δ_reg with C_0(ξ) = {p}, ζ_p the real normal frame at p with
ζ_p(p) = ζ⁰_p, and g := [s_ξ]_p on B̄_{R+1}. If 0 is a regular value of g|∂B_{r_1} and of g|∂B_R, then g is R-regular, and
$$\mathsf{Good}_R(g)\ \Longrightarrow\ j^N_p(\xi)=\mathsf j_R(g),\qquad j^{\tilde N}_p(\xi)=2\,\mathsf j_R(g),\qquad j^{conn}_p(\xi)=0 .$$
So a_N = 1, a_Ñ = 2, a_conn = 0.

*Proof.* Since R + 1 < R_X√d, E_p is a diffeomorphism of B̄_{R+1} onto the closed geodesic ball of g_d-radius R + 1 (I2), which lies in the
domain of ζ_p and is contractible.
- *R-regularity.* g(0) = 0, ∇g(0) = 0 (ξ ∈ L_p); D²g(0) = H_ξ(p) in normal coordinates, invertible; (g, ∇g) ≠ 0 on B̄_{R+1} ∖ {0} because
  C_0(ξ) = {p} and E_p is injective; (iii) is the hypothesis.
- *Set-up.* b := [s_{ν_p}]_p, so b(0) = c_d^{−1}⟨Ŷ(p), Y(p)⟩ = c_d^{−1}|Y(p)| > 0, and f_s := s_{ξ+sν_p} = s_ξ + s·s_{ν_p} has chart function g + sb.
  For any parameter triple of g, κb ∈ 𝒫_R(g; δ, M_2, μ) for all small κ > 0: ‖D²(κb)‖ ≤ λ_0/8 on B_δ, ‖κb‖_{C¹} < μ/2, and
  κb(0) > (2M_2/λ_0²)κ²|∇b(0)|² (linear against quadratic in κ; ∇b(0) need not vanish). By Lemma 4.4 of [KVL], the local graph of f_{±κ} in
  E := E_p(B̄_R), built from I := E_p(B̄_{r_1}), A := E ∖ int I and ∂I, with marks "meets ∂E", is Γ(g ± κb; R) = Γ^±(g; R). And
  j^F_p(ξ) = F(f_κ) − F(f_{−κ}) for small κ > 0 (writing F(f) for F of the coefficient vector).
- *Step 1 (outside, ℝX).* O := ℝX ∖ int E. f_0 has no level-0 critical point on A ∪ O, and Z(f_0) is transverse to ∂I and ∂E; these conditions
  are open, so they hold for |s| ≤ κ_1. [KV] Lemma 3.5′.E applied on A and on O separately, and the trivial fibrations of the zero sets on the
  two spheres, give bijections between π_0(Z(f_s) ∩ A), π_0(Z(f_s) ∩ O), π_0(Z(f_s) ∩ ∂I), π_0(Z(f_s) ∩ ∂E) for s = −κ and s = κ, compatible
  with all incidences. Each bijection is *canonical*: it sends a component of the fibre at s = −κ to the unique component of the fibre at s = κ
  lying in the same component of the total space (the flow identifies each total space with fibre × interval).
- *Steps 2–4 (ℝX).* Exactly [KVL] Lemma 5.2, Steps 3–4, with the single ball E (there is no second ball): by Lemma 4.0 of [KVL],
  N(f_{±κ}) = b_0(𝒢^±) = a^± + b_0(𝒬^±), where a^± counts the unmarked components of the local graph (whole components of 𝒢^±), and 𝒬^± is
  obtained by deleting them and contracting each marked local component to a vertex. On Good_R, 𝒬^± is the following sign-independent graph:
  vertices the O-vertices, the marked outer vertices without ∂I-edges, and (if the set T of marked outer vertices carrying a ∂I-edge is
  non-empty) one vertex v_*; edges the ∂E-edges. So j^N_p(ξ) = a^+ − a^− = 𝗷_R(g).
- *X̃.* π^{−1}(E) = Ẽ_1 ⊔ Ẽ_2 with ι(Ẽ_1) = Ẽ_2 and π|Ẽ_i a diffeomorphism onto E; likewise Ĩ_i, Ã_i; Õ := π^{−1}(O). On Ẽ_i,
  f̃_s = ε_i c_d (g + sb) ∘ E_p^{−1} ∘ π with a constant sign ε_i (e^{⊗d} = ±ζ_p(πe) on the connected set Ẽ_i), so the local graph of
  f̃_{±κ} at Ẽ_i is Γ^±(g; R) for both i. The total spaces
  over Ã_i, Õ and the four spheres are preimages of those of Step 1 under the covering π × id, so [KV] Lemma 3.5′.E applies to them, and the
  canonical bijections (same component of the total space) are **ι-equivariant**, because ι × id permutes the components of these total
  spaces and preserves the fibres. Lemma 4.0 of [KVL] with the pieces Z̃ ∩ Ĩ_i, Z̃ ∩ Ã_i, Z̃ ∩ Õ gives Ñ(f̃_{±κ}) = b_0(𝒢̃^±) = 2a^± + b_0(𝒬̃^±),
  with 2a^± unmarked local components (a^± in each Ẽ_i). On Good_R, Step 4 at each of Ẽ_1, Ẽ_2 identifies 𝒬̃^+ and 𝒬̃^− with one
  sign-independent graph 𝒬̃ (O-vertices, isolated marked outer vertices of both balls, v_*^{(1)}, v_*^{(2)}, the ∂Ẽ_i-edges). ι maps pieces to
  pieces, hence acts on 𝒢̃^± by graph automorphisms, compatibly with the bijection π_0(𝒢̃^±) ↔ π_0(Z̃(f̃_{±κ})) of Lemma 4.0. By
  equivariance of the canonical bijections, ι maps T_1 to T_2 and v_*^{(1)} to v_*^{(2)} for both signs, so the actions of ι on 𝒬̃^+ and 𝒬̃^−
  are the same action on 𝒬̃. Hence:
  - j^Ñ_p(ξ) = 2a^+ − 2a^− = 2𝗷_R(g);
  - the unmarked local components lie in Ẽ_1 or Ẽ_2, which are disjoint and swapped by ι, so none is ι-invariant; the ι-invariant components of
    𝒢̃^± are those of 𝒬̃, the same for both signs. Since N_conn(f) is the number of ι-invariant components of Z̃(f̃) (proof of Lemma 3.1(a)),
    j^conn_p(ξ) = 0. □

*Remark.* For X = ℂP^m, X̃ = 𝕊^m and ι is the antipodal map (§9.2), and the X̃-part of this proof is [KVL] Lemma 5.2 plus the equivariance
of the identifications; it shows directly that the number N_self of self-antipodal components does not jump on the good event.

---

## 5. Signed two-point formula and an integrable majorant

**Proposition 5.1.** Let d ≥ d_1, 0 < t < 1, and F, c_F as in Prop. 3.3. Then
$$\Phi_F'(t)=\iint_{\mathbb RX^2}\langle\nu_p,\nu_q\rangle\,\varpi^F_t(p,q)\,dV_d(p)\,dV_d(q),$$
$$\varpi^F_t(p,q):=\frac{(2\pi)^{-(m+1)}}{\sqrt{\Theta(p)\Theta(q)}}\prod_{i=1}^{m+1}\big(1-t^2+t^2\hat\sigma_i(p,q)\big)^{-1/2}
\mathbb E\Big[j^F_p(X)\,j^F_q(X^t)\,|\det H_X(p)|\,|\det H_{X^t}(q)|\ \Big|\ U_X(p)=0,\ U_{X^t}(q)=0\Big]\quad(p\ne q),$$
with arbitrary g_d-orthonormal frames at p and q (for U and H) and arbitrary ζ⁰_p, ζ⁰_q; the product ⟨ν_p, ν_q⟩ϖ^F_t(p, q) does not depend on
these choices, |⟨ν_p, ν_q⟩| = K̂(p, q), and |⟨ν_p, ν_q⟩ϖ^F_t| ≤ c_F² K̂ p_t.

*Proof.* Independence of choices: a change of the orthonormal tangent frames, or of the local frame of L used to define U (with the same value
at the point up to sign), replaces V = (U_X(p), U_{X^t}(q)) by MV with M invertible and block-diagonal; the event {V = 0}, the regression
conditional law given V = 0, |det H| at a critical point, Θ and the canonical correlations (hence the σ̂_i) are unchanged; a sign change of
ζ⁰_p changes ν_p and j^F_p together. For ξ, η ∈ Δ_reg with C_0(ξ) = {p}, C_0(η) = {q},
J_F(ξ)J_F(η)⟨ν(ξ), ν(η)⟩ = j^F_p(ξ)j^F_q(η)⟨ν_p, ν_q⟩ (§4). Insert this into Prop. 3.3, where Δ_sing is null (Lemma 6.3) and C_0 is a single
point on Δ_reg, so the integrand is ∬_{Δ²}Σ_{p∈C_0(ξ)}Σ_{q∈C_0(η)}(…). Split 𝒢 := j^F_p(ξ)j^F_q(η)⟨ν_p, ν_q⟩γ_t into positive and negative
parts and apply (★) in ξ, then in η (Tonelli). Both integrals are finite: they are at most c_F² times ∬_{Δ_reg²}K̂γ_t ≤ ∬_{Δ²}γ_t < ∞
(γ_t ≤ C_te^{−(|ξ|²+|η|²)/4} and Cor. 6.2′(a)). Then [AV] Lemma 7.1 with W = (X, X^t), T = M(p) ⊕ M(q) (onto by Prop. 5.1(a)), applied to each
part, and the computation of √(det TT*) p_{TW}(0) in [AV] Prop. 7.2, give the formula; subtract. The bound uses |j^F| ≤ c_F. The diagonal of
ℝX² is null. □

**Corollary 5.2 (majorant; reduction to one point).** There is C_G (depending only on the data) such that for d ≥ d_1 and p ≠ q,
$$\Psi^F_d(p,q):=\int_0^1\langle\nu_p,\nu_q\rangle\varpi^F_t(p,q)\,dt\quad\text{satisfies}\quad|\Psi^F_d(p,q)|\le C_Gc_F^2\min(\rho_d(p,q),1)^{1-m}e^{-c_*\hat\rho_d(p,q)},$$
and sup_{p, d≥d_1}∫_{ℝX}min(ρ_d(p, q), 1)^{1−m}e^{−c_*ρ̂_d(p,q)}dV_d(q) < ∞. Consequently
$$d^{-m/2}\operatorname{Var}F=\int_{\mathbb RX}I^F_d(p)\,dV_g(p),\qquad I^F_d(p):=\int_{\mathbb RX}\Psi^F_d(p,q)\,dV_d(q),\qquad \sup_{p,\,d\ge d_1}|I^F_d(p)|<\infty .$$

*Proof.* |⟨ν, ν⟩ϖ^F_t| ≤ c_F²K̂p_t; Θ ≥ ½ (Prop. 5.1(a) of [AV]); the Hessian factor is ≤ c^H_m ([AV] Lemma 7.3); ∫_0^1∏(…)^{−1/2}dt ≤
C^{(1)}_mσ̂_2^{−(m−1)/2} ([AV] Lemma 7.4); σ̂_2 ≥ c_1min(ρ, 1)² and K̂ ≤ min(1, C_1e^{−c_*ρ̂}) ([AV] Prop. 5.1(b)–(c)). The integral bound is
the computation in [AV]'s proof of Theorem A (with K̂ replaced by its bound min(1, C_1e^{−c_*ρ̂})). Then Var F = ∫_0^1Φ_F' = ∬Ψ^F_d dV_d dV_d
by Fubini–Tonelli, justified by the majorant, and dV_d = d^{m/2}dV_g. □

---

## 6. Palm regularity on ℝX

Fix p ≠ q in ℝX, t ∈ [0, 1), frames, and let (X^c, X^{t,c}) be the regression version of (X, X^t) given V := (U_X(p), U_{X^t}(q)) = 0. Its
covariance Σ_t = (A_p, tB; tBᵀ, A_q) is positive definite for t < 1, since A_p, A_q > 0 and ‖C‖ ≤ 1. Let d_J ≥ d_1 be such that the 2-jet
(U_X(x), H_X(x)) is non-degenerate for every x ∈ ℝX when d ≥ d_J (its covariance is, in the chart E_x, the matrix of derivatives of order ≤ 2
in each variable of k_{d,x} at (0, 0); it is within C/d of the BF 2-jet covariance, which is non-degenerate by [AV] Lemma 5.3(iii); [AV]
Lemma 3.1(a)).

**Lemma 6.1.** Let d ≥ d_J. Almost surely: (i) X^c ∈ Δ_reg and C_0(X^c) = {p}; (ii) X^{t,c} ∈ Δ_reg and C_0(X^{t,c}) = {q}; (iii) for each
fixed r ∈ (0, R_X√d), Z(s_{X^c}) is transverse to ∂B_{g_d}(p, r) and Z(s_{X^{t,c}}) is transverse to ∂B_{g_d}(q, r).

*Proof.* (i) U_{X^c}(p) = 0 by construction.
- *Hessian.* By the t̄-trick with Y_1 = (H_X(p), U_X(p)), Y_2 = U_X(q), W = U_{X̃}(q) (Cov W = A_q > 0): rank Cov(H_X(p), U_X(p), U_{X^t}(q)) =
  dim H + 2(m + 1). So the conditional covariance of H_X(p) given V has full rank, H_{X^c}(p) is a non-degenerate Gaussian matrix, and
  det H_{X^c}(p) ≠ 0 a.s.
- *No other level-0 critical point.* For q' ≠ p, the t̄-trick with Y_1 = (U_X(q'), U_X(p)) gives rank Cov(U_X(q'), U_X(p), U_{X^t}(q)) =
  rank Cov(U_X(q'), U_X(p)) + (m + 1) = 3(m + 1), by [AV] Prop. 5.1(d) (also when q' = q). So the conditional covariance of U_X(q') given V,
  which is the covariance of the centred Gaussian vector U_{X^c}(q'), is non-degenerate for every q' ≠ p, and it is continuous in q'. On each
  of countably many compact sets covering ℝX ∖ {p}, each inside a frame domain, U_{X^c} is a smooth ℝ^{m+1}-valued field on an m-manifold with
  densities bounded by (2π)^{−(m+1)/2}(min det)^{−1/2}; Bulinskaya gives no zero there, a.s.

(ii) is (i) with the roles of X and X^t exchanged ((X, X^t) =_d (X^t, X)). (iii) For r < R_X√d, ∂B_{g_d}(p, r) = E_p(∂B_r) is a compact
embedded (m − 1)-sphere not containing p. The ℝ^m-valued field (f, ∇_tan f) of X^c on it (local frames) is a linear image, onto ℝ^m, of the
non-degenerate U_{X^c}(q'); Bulinskaya (dimension m − 1, values in ℝ^m) gives transversality a.s. The same at q. □

---

## 7. Local convergence of the Palm fields

**Lemma 7.1 (chart transition).** Fix p ∈ ℝX, u ∈ ℝ^m and A > 0. For d large put q := E_p(u), give T_qℝX the g_d-parallel transport of the
fixed frame at p along the g_d-geodesic s ↦ E_p(su), s ∈ [0, 1], and let E_q be the chart of §1 at q in this frame. Then
τ_d := E_p^{−1} ∘ E_q is defined on B̄_{A+1} for d large, and τ_d(w) → u + w in C^k(B̄_{A+1}) for every k.

*Proof.* Let R_1 := |u| + A + 3. In the chart E_p the metric is G_d = δ + ε_d with ‖ε_d‖_{C^{k+1}(B̄_{R_1})} ≤ C/d ([AV] Lemma 3.1(b)), so the
Christoffel symbols Γ_d tend to 0 in C^k(B̄_{R_1}). The radial segment s ↦ su is the G_d-geodesic from 0 to u (normal chart). The transported
frame solves ė + Γ_d(su)(u, e) = 0 with e(0) the standard frame, so e(1) → standard frame (Gronwall). E_q(w) = E_p(γ_w(1)), where γ_w solves
γ̈ + Γ_d(γ)(γ̇, γ̇) = 0, γ(0) = u, γ̇(0) = Σ_i w_ie_i(1); |γ̇| stays bounded (G_d is uniformly equivalent to δ), so γ stays in B(0, R_1) for
|w| ≤ A + 1 and d large. By continuous dependence of solutions and of their w-derivatives up to order k on the C^k coefficients and the initial
data, γ_w(1) → u + w in C^k(B̄_{A+1}) (the limit equation is γ̈ = 0). □

**Lemma 7.2 (Palm local fields).** Fix p ∈ ℝX, u ≠ 0, t ∈ [0, 1), A ≥ 1. With q, frames and E_q as in Lemma 7.1, choose ζ⁰_q := ζ_p(q), and let
g_d := [s_{X^c}]_p|_{B̄_A}, h_d := [s_{X^{t,c}}]_q|_{B̄_A}, where (X^c, X^{t,c}) is the regression version of (X, X^t) given
V_d := (U_X(p), U_{X^t}(q)) = 0 in these frames. Then, as d → ∞:
- (a) (g_d, h_d) → (G, h) in law in C³(B̄_A)², with (G, h) the BF Palm pair of [KVL] at u;
- (b) Σ^{(d)}_t := Cov V_d → Σ^{BF}_t(u); A_p, A_q → I; Θ(p), Θ(q) → 1; ⟨ν_p, ν_q⟩ → e^{−|u|²/2};
  ∏_i(1 − t² + t²σ̂_i(p, q))^{−1/2} → (det Σ^{BF}_t(u))^{−1/2};
- (c) W_d := |det D²g_d(0)||det D²h_d(0)| = |det H_{X^c}(p)||det H_{X^{t,c}}(q)| satisfies sup_d 𝔼W_d² < ∞.

*Proof.* Frames: ζ_q (real normal frame at q) and ζ_p are real unit sections of ℝL^d on the connected set E_q(B̄_{A+1}) ⊂ ℝX (for d large it lies
in the domain of ζ_p), so they differ by a constant sign there ([AV] §1, "real unit frames are parallel along ℝX"); they agree at q, so
ζ_q = ζ_p there and [s]_q = [s]_p ∘ τ_d on B̄_{A+1} for every real section s. Hence, with F_p := [s_d]_p built from X and F^t_p from X^t:
- Cov(F_p(v), F_p(v')) = k_{d,p}(v, v'); Cov(F_p(v), F^t_p(τ_d w)) = t·k_{d,p}(v, τ_d(w)); Cov(F^t_p(τ_d w), F^t_p(τ_d w')) =
  k_{d,p}(τ_d w, τ_d w').

By [AV] Lemma 3.1(a) (on B̄(0, R_1)) and Lemma 7.1, these kernels converge in every C^k on B̄_A² to e^{−|v−v'|²/2}, t e^{−|v−u−w|²/2},
e^{−|w−w'|²/2}: the kernels of (F, F^t(u + ·)). At the centres of the normal charts E_p and E_q, coordinate gradients and Hessians are the
g_d-Riemannian ones in the chosen frames, so V_d = ((F_p, ∇F_p)(0), (F^t_p∘τ_d, ∇(F^t_p∘τ_d))(0)) and Σ^{(d)}_t → Σ^{BF}_t(u), which is invertible.
The regression coefficients converge, so the covariance kernels of (g_d, h_d) converge in C^{2j} (j := 4 + ⌈m/2⌉) to those of (G, h). Tightness in
C³(B̄_A)² follows from the bounded W^{j,2}(B_{A+1}) moments and Sobolev/Arzelà–Ascoli, and the finite-dimensional laws converge (Gaussian vectors
with converging covariances); this is the proof of [KVL] Lemma 8.2 verbatim. (b): A_p = Cov(F_p, ∇F_p)(0) → I, likewise A_q, Θ → 1, and
⟨ν_p, ν_q⟩ = k_{d,p}(0, u)/(k_{d,p}(0, 0)k_{d,p}(u, u))^{1/2} → e^{−|u|²/2} (by (I1), with ζ⁰_q = ζ_p(q)); the product equals
(det A_p det A_q/det Σ^{(d)}_t)^{1/2}, which converges. (c): every entry of H_X(x) has variance ≤ 4 ([AV] Lemma 7.3, uniformly in x); regression
does not increase variances; so 𝔼|det H|⁴ ≤ C_m for both determinants (expand the determinant, Hölder, Gaussian moments) and 𝔼W_d² ≤ C_m. □

---

## 8. Proof of Theorem G

Fix F ∈ {N, Ñ, N_conn} with (a_F, c_F) = (1, 1), (2, 2), (0, 4). By Cor. 5.2 and dominated convergence on the finite measure space (ℝX, dV_g),
it suffices to prove, for every fixed p ∈ ℝX,
$$I^F_d(p)\longrightarrow a_F^2\,\sigma^2_{BF}(m)\qquad(d\to\infty).\tag{8.1}$$

*Far part.* If q ∉ E_p(B(0, R_X√d)), then ρ̂_d(p, q) ≥ min(R_X, δ_0)√d and min(ρ_d, 1) = 1, so by Cor. 5.2 these q contribute at most
C c_F² e^{−c_*min(R_X,δ_0)√d}Vol_{g_d}(ℝX) = C'd^{m/2}e^{−c√d} → 0.

*Near part.* For |u| < R_X√d put q = E_p(u); then ρ_d(p, q) = |u| and dV_d(q) = ϑ_{d,p}(u)du with ϑ_{d,p}(u) = ϑ_p(u/√d), ϑ_p the density of
dV_g in g-normal coordinates at p, bounded by C_ϑ on B(0, R_X) and continuous with ϑ_p(0) = 1. So the near part is
∫_{|u|<R_X√d}Ψ^F_d(p, E_pu)ϑ_{d,p}(u)du, with the d-independent integrable majorant C_Gc_F²C_ϑ min(|u|, 1)^{1−m}e^{−c_*|u|} (Cor. 5.2).
Ψ^F_d(p, E_pu) does not depend on the frames (Prop. 5.1), so I may use, for each u, the frames of Lemma 7.2. By dominated convergence in u,
(8.1) follows from the pointwise limit, for each u ≠ 0,
$$\Psi^F_d(p,E_pu)\longrightarrow a_F^2\,\Psi_\infty(u),\qquad \Psi_\infty(u):=e^{-|u|^2/2}\int_0^1\mu^t_{0,u}\big(d_0\Phi_\infty\,d^t_u\Phi_\infty\big)dt,\tag{8.2}$$
together with ∫_{ℝ^m}Ψ_∞ = σ²_BF(m) ([KVL] §9.3, §2.4 above).

*Domination in t.* For |u| fixed and d ≥ d_1: |⟨ν, ν⟩ϖ^F_t| ≤ c_F²·2(2π)^{−(m+1)}c^H_m∏_i(1 − t² + t²σ̂_i)^{−1/2} ≤ C c_F² D_u(t), where
D_u(t) := (4/3)^{(m+1)/2}𝟏_{t<1/2} + (1 − t²)^{−1/2}(c_1min(|u|, 1)²/4)^{−m/2}𝟏_{t≥1/2} (use σ̂_1 ≥ 0, σ̂_i ≥ σ̂_2 ≥ c_1min(|u|, 1)² for i ≥ 2). D_u
is integrable on [0, 1) and independent of d. So (8.2) follows from the pointwise limit in t ∈ (0, 1):
$$\langle\nu_p,\nu_q\rangle\varpi^F_t(p,q)\longrightarrow a_F^2\,e^{-|u|^2/2}\mu^t_{0,u}\big(d_0\Phi_\infty d^t_u\Phi_\infty\big),\qquad q=E_pu.\tag{8.3}$$

*Proof of (8.3).* By Lemma 7.2(b), the prefactors of ϖ^F_t converge to (2π)^{−(m+1)}(det Σ^{BF}_t(u))^{−1/2} and ⟨ν_p, ν_q⟩ → e^{−|u|²/2}.
It remains to show 𝓔_d := 𝔼[j^F_p(X^c)j^F_q(X^{t,c})W_d] → a_F²𝓔_∞, 𝓔_∞ := 𝔼[d_0Φ_∞(G)d_uΦ_∞(G^t)W]. Fix R = R_k and A := R + 1, and let d be
so large that R + 1 + |u| + 2 < R_X√d. Put Good_d := Good_R(g_d) ∩ Good_R(h_d) and Good := Good_R(G) ∩ Good_R(h).
- By Lemma 6.1, a.s. X^c ∈ Δ_reg with C_0 = {p}, and Z(s_{X^c}) is transverse to ∂B_{g_d}(p, r_1) and ∂B_{g_d}(p, R), i.e. 0 is a regular value of
  g_d on ∂B_{r_1} and ∂B_R; the same for X^{t,c} at q in the chart E_q (where ζ_q is the real normal frame at q with ζ_q(q) = ζ⁰_q, as Lemma 4.1
  requires). By Lemma 4.1 at p and at q, a.s. on Good_d: j^F_p(X^c)j^F_q(X^{t,c}) = a_F²𝗷_R(g_d)𝗷_R(h_d). Moreover, on Good_R(g_d),
  |𝗷_R(g_d)| = |j^N_p(X^c)| ≤ 1 (Lemma 4.1 with F = N), and the same for h_d. Since |j^F| ≤ c_F everywhere,
  |𝓔_d − a_F²𝔼[𝗷_R(g_d)𝗷_R(h_d)W_d𝟏_{Good_d}]| ≤ c_F²𝔼[W_d𝟏_{Good_d^c}].
- By [KVL] Lemma 6.2 and Lemma 5.3, a.s. on Good: d_0Φ_∞(G)d_uΦ_∞(G^t) = 𝗷_R(G)𝗷_R(h), and |dΦ_∞| ≤ 3; so
  |𝓔_∞ − 𝔼[𝗷_R(G)𝗷_R(h)W𝟏_{Good}]| ≤ 9𝔼[W𝟏_{Good^c}].
- These expectations are expectations of Borel functionals of (g_d, h_d), resp. (G, h), on C³(B̄_{R+1})² ([KVL] Lemma 4.6; W_d and W are
  continuous functions of the 2-jets at 0). By Lemma 7.2(a) and Skorokhod, realise them with (g_d, h_d) → (G, h) a.s. in C³(B̄_{R+1})²; then
  g_d(0) = 0, ∇g_d(0) = 0 and the same for h_d (properties of the laws), and G, h are R-regular a.s. ([KVL] Lemma 6.2). By [KVL] Lemma 4.6, a.s. for
  large d: 𝗷_R(g_d) = 𝗷_R(G), 𝗷_R(h_d) = 𝗷_R(h), 𝟏_{Good_d} = 𝟏_{Good}; and W_d → W. With |𝗷_R| ≤ 1 on the good events and the uniform
  integrability of W_d (Lemma 7.2(c)): 𝔼[𝗷_R𝗷_RW_d𝟏_{Good_d}] → 𝔼[𝗷_R𝗷_RW𝟏_{Good}] and 𝔼[W_d𝟏_{Good_d^c}] → 𝔼[W𝟏_{Good^c}].

Hence limsup_d|𝓔_d − a_F²𝓔_∞| ≤ (c_F² + 9a_F²)𝔼[W𝟏_{Good_{R_k}^c}] for every k. By [KVL] Prop. 7.4 and dominated convergence (W ∈ L¹), the
right side tends to 0 as k → ∞. This proves (8.3), hence (8.2), (8.1) and Theorem G. ∎

*Remarks on the proof.*
- The case a_F = 0 gives Var N_conn = o(d^{m/2}) without any information on the law of N_conn itself: the jumps of N_conn are supported on the
  bad events, whose Palm probability tends to 0 as R → ∞.
- No step needs a lower bound on the variance, and no finite-range approximation is used. The only global input on the BF field is
  [KVL] Prop. 7.4 (at most one unbounded nodal component for the conditioned BF field).

---

## 9. Proofs of P1–P5 and the normalisation checks

### 9.1 Normalisation of g for (ℂP^m, 𝒪(1), h_FS)
In the affine chart w = z/z_0, the frame e of 𝒪(1) given by z_0 has |e|²_{h_FS} = |z_0|²/|z|² = (1 + |w|²)^{−1}. The Chern curvature is
R^L = ∂̄∂ log|e|² = ∂∂̄ log(1 + |w|²), so ω = (i/2)R^L = (i/2)∂∂̄ log(1 + |w|²), which at w = 0 is (i/2)Σdw_j∧dw̄_j = Σdx_j∧dy_j. So g at w = 0 is
the Euclidean metric Σ(dx_j² + dy_j²), and on ℝP^m (y = 0) it is Σdx_j², which is the round metric of 𝕊^m at e_0 pulled back by
x ↦ (1, x)/|(1, x)|. Both metrics are O(m + 1)-invariant (h_FS is U(m + 1)-invariant, and O(m + 1) commutes with the conjugation), and O(m + 1)
is transitive on ℝP^m, so g is the quotient of the round metric everywhere and vol_g(ℝP^m) = ½|𝕊^m|. Cross-check with the kernel: for Kostlan,
𝔼f_n(x)f_n(y) = (x·y)^n = cos^n θ, θ the round angle, and cos^n(|u|/√n) → e^{−|u|²/2}, which is the BF normalisation of (I3) in the metric
n·g. (This agrees with [AV] §1, "Kostlan check", and [Let19, §1].)

*The ensemble.* For X = ℂP^m, H⁰(𝒪(n)) is the space of homogeneous polynomials of degree n, h^n(P, Q)([z]) = P(z)Q̄(z)/|z|^{2n}, and the FS
volume is the push-forward of the measure of 𝕊^{2m+1} up to a constant. So the monomials z^α are orthogonal with ‖z^α‖² = c_{n,m}α!, the real
structure gives real coefficients, and s_n = C_{n,m}Σ_αξ_α(n!/α!)^{1/2}x^α = C_{n,m}f_n with f_n Kostlan's ensemble: the same zero sets.

### 9.2 The double cover for ℂP^m
ℝ𝒪(1)_{[x]} is the space of real linear forms on the line ℝx; its h-unit elements are e_y : λy ↦ λ for y = ±x/|x|, and e_{−y} = −e_y. So
X̃ ≅ 𝕊^m with ι the antipodal map. A section P ∈ H⁰(𝒪(n)) is, at [y], the form λy ↦ P(λy) = λ^nP(y), i.e. s([y]) = P(y)e_y^{⊗n} for |y| = 1, and
f̃_n(e_y) = h^n(s, e_y^{⊗n}) = P(y). Hence, for s_n = C f_n: Ñ_n = N(f_n), N_conn = N_self(f_n) (a component C of Z(f_n)/± has connected preimage
iff the preimage is one self-antipodal component), and N_d = N'_n.

### 9.3 Consistency of the constants
Theorem G for X = ℂP^m: F = N_d gives n^{−m/2}Var N'_n → ½|𝕊^m|σ²_BF (P1); F = Ñ_d gives n^{−m/2}Var N(f_n) → 4·½|𝕊^m|σ²_BF = 2|𝕊^m|σ²_BF,
which is N094 item (6) ([KVL] Theorem A). So the Kostlan case of P3 agrees with P1 and with item (6), and Theorem G gives a second, independent
proof of item (6) (through ℝP^m rather than 𝕊^m).

### 9.4 Nodal domains: a mod-2 duality bound
**Lemma 9.1.** Let M be a closed m-manifold (possibly disconnected or non-orientable) and Z ⊂ M a closed smooth hypersurface with N components.
Then the number Ω of components of M ∖ Z satisfies b_0(M) − b_1(M; 𝔽₂) ≤ Ω − N ≤ b_0(M).

*Proof.* Let W := M ∖ int T, T a closed tubular neighbourhood of Z; W is a compact manifold with boundary and a deformation retract of M ∖ Z.
With 𝔽₂ coefficients, Lefschetz duality and excision give Ω = dim H_0(W) = dim H^m(W, ∂W) = dim H^m(M, T) = dim H^m(M, Z). The exact sequence
H^{m−1}(M) → H^{m−1}(Z) → H^m(M, Z) → H^m(M) → H^m(Z) = 0 gives Ω = b_0(M) + N − rank(H^{m−1}(M) → H^{m−1}(Z)), since dim H^m(M; 𝔽₂) = b_0(M)
and dim H^{m−1}(Z; 𝔽₂) = N. The rank is between 0 and dim H^{m−1}(M; 𝔽₂) = b_1(M; 𝔽₂) (Poincaré duality mod 2). □

### 9.5 The claims
- **P3.** Theorem G with F = N_d. ∎
- **P4.** By Lemma 9.1 with M = ℝX and Z = Z(s_d) ∩ ℝX (a smooth hypersurface a.s.), Ω_d = N_d + B_d with |B_d − b_0(ℝX)| ≤ b_1(ℝX; 𝔽₂). So
  |Var Ω_d − Var N_d| ≤ 2(Var N_d Var B_d)^{1/2} + Var B_d = O(d^{m/4}) by P3 (or by [AV] Theorem A), and d^{−m/2}Var Ω_d has the limit of P3. ∎
- **P5.** Theorem G with F = Ñ_d gives d^{−m/2}Var Ñ_d → 4vol_g(ℝX)σ²_BF; with F = N_conn, d^{−m/2}Var N_conn → 0. ∎
- **P1.** Theorem G with X = ℂP^m (which satisfies the hypotheses: standard conjugation, 𝒪(1) ample, h_FS real with positive curvature) and
  F = N_d = N'_n (§9.2), with vol_g(ℝP^m) = ½|𝕊^m| (§9.1); every n, so even n is included for m ≥ 3. ∎
- **P2.** By §9.2, N_self(f_n) = N_conn for X = ℂP^m, so n^{−m/2}Var N_self → 0 by Theorem G (a = 0). Since N(f_n) = 2N'_n − N_self (Lemma 3.1(a)),
  Var N(f_n) − 4Var N'_n = Var N_self − 4Cov(N'_n, N_self), and |Cov| ≤ (Var N'_n Var N_self)^{1/2} = O(n^{m/4})·o(n^{m/4}) by P1. So
  n^{−m/2}|Var N(f_n) − 4Var N'_n| → 0. For Ω'_n, the number of components of ℝP^m ∖ Z(f_n), Lemma 9.1 with M = ℝP^m (b_0 = 1,
  b_1(ℝP^m; 𝔽₂) = 1) gives 0 ≤ Ω'_n − N'_n ≤ 1, so n^{−m/2}Var Ω'_n has the limit of P1, as in P4. ∎

*Remarks.* (1) For m = 2, and for odd n, N_self is deterministic (N_self = 𝟏{n odd}, [KVL] Prop. C(b)), so P2 is trivial there; the content
of P2 is m ≥ 3 with n even, where N_self is genuinely random ([KVL] Prop. C(c): N_self ≥ 2 with positive probability for even n ≥ 4). (2) The same argument gives, for every integer
combination F = αN_d + βÑ_d, d^{−m/2}Var F → (α + 2β)²vol_g(ℝX)σ²_BF, i.e. N_d and Ñ_d are asymptotically perfectly correlated
(Cov(N_d, Ñ_d) ~ 2Var N_d).

---

## 10. P6: literature check

**Verdict: I agree with P6, as far as the searches below can tell.** I found no published limit of d^{−m/2}Var N_d (or of the variance of
any Betti number of Z(s_d) ∩ ℝX) for m ≥ 2 on any real projective manifold, Kostlan included; N094 item (6) is itself a result of this
project, not a publication. For m = 1, N_d is the number of real zeros, and its variance asymptotics are published. One related result: a
**lower bound** of polynomial order for the variance of the nodal component count on 𝕊² (Nazarov–Sodin 2020, below). It is not a limit, so it
does not contradict P6.

**Searches done** (2026-12-21, 10:33–10:37 PT; script `code_blind_A/p6_search.py`, raw outputs in `/tmp/p6/` only):
- arXiv API, abstract searches: "connected components" + variance + "real algebraic" (0 hits); "Betti numbers" + variance + "real algebraic"
  (0); "Betti numbers" + variance + random + hypersurfaces (0); "nodal domains" + variance + Kostlan (0); Kostlan + variance (7); "connected
  components" + variance + "Gaussian field" (1); "number of connected components" + variance (10); "Bargmann-Fock" + variance + components
  (1); "random real algebraic" + variance (1); "real algebraic" + "Bergman kernel" + variance (0); "Betti numbers" + "random real algebraic"
  (0); "nodal components" + variance (1); "number of nodal domains" + variance (1); Kostlan + components (10); Kostlan + Betti (5);
  "Betti numbers" + fluctuations (8); "Betti numbers" + "central limit theorem" + Gaussian (8); "excursion sets" + variance + sphere (5);
  "spherical harmonics" + "nodal domains" + variance (0); "random algebraic" + components + variance (0); nodal + variance + Betti (0); and
  the author lists of Gayet–Welschinger, Beliaev–Muirhead, Wigman (+ components). Author-only queries for common surnames returned mostly
  namesakes and were screened by title.
- OpenAlex relevance searches (top 25 each): "variance number of connected components random real algebraic hypersurfaces"; "variance Betti
  numbers random real algebraic submanifolds"; "variance nodal components Kostlan polynomials"; "fluctuations number of nodal components
  Gaussian fields variance asymptotics".
- Abstracts read for every hit that could be relevant; one full text skimmed (arXiv:2512.17076).

**What exists (relevant hits).**
- *Volume and linear statistics on real projective manifolds:* T. Letendre, Trans. AMS 371 (2019) (arXiv:1608.05658), variance of the volume
  of Z(s_d) in codimension r < m, order d^{r−m/2}; T. Letendre–M. Puchol, Indiana Univ. Math. J. 68 (2019) (arXiv:1707.09771), Thm 1.6
  (any complex dimension n ≥ 1, codimension r ∈ {1, …, n}) and Thm 1.8 (positive constant): for n = r = 1 this is the number of real zeros of
  a random real section on a real algebraic curve, with variance ~ C·d^{1/2} (I read the statements in the arXiv full text, `/tmp` copy). For curves also M. Ancona, IMRN (online 2019,
  doi 10.1093/imrn/rnz051, arXiv:1806.10481, "Random sections of line bundles over real Riemann surfaces": asymptotics of all moments of
  the number of real zeros); for Kostlan: F. Dalmao (arXiv:1504.05355), M. Ancona–T. Letendre,
  Ann. H. Lebesgue (2021). **These give the m = 1 case of P6** (components are points). They are local functionals; for m ≥ 2 they say
  nothing about component counts.
- *Expected topology:* Gayet–Welschinger (2011–2016, expected Betti numbers of random real algebraic hypersurfaces, upper/lower bounds);
  Nazarov–Sodin (2016, laws of large numbers for the number of components on manifolds); Fyodorov–Lerario–Lundberg (2015, Kostlan);
  Wigman (Anal. PDE 2021, expected Betti numbers); Gayet (Crelle 2022). Means only.
- *Variance of component counts for stationary fields on ℝ^m:* Beliaev–McAuley–Muirhead, Prob. Math. Phys. 3 (2022) (lower bounds,
  planar); Ann. Probab. (2024) (CLT, volume order, e.g. BF); Ann. IHP (2025) (covariance formula and the leading constant σ²); McAuley
  (arXiv:2601.04002, 2026, limit theorems on growing domains). These are the source of σ²_BF; none treats a compact manifold or the Bergman
  scaling.
- *Variance of component counts on the sphere:* F. Nazarov–M. Sodin, J. Math. Phys. 61 (2020) (arXiv:2006.07730): for random spherical
  harmonics on 𝕊², and any sufficiently regular isometry-invariant Gaussian ensemble on 𝕊², the variance of the number of nodal components
  grows at least like a positive power of the degree. A lower bound, not a limit.
- *Other sphere results:* Muirhead–Wigman (arXiv:2406.09659): existence/uniqueness of a giant component of supercritical excursion sets
  (Kostlan included), not component-count variance; Gass–Marinucci–Peccati–Pistolato–Stecconi (arXiv:2512.17076): norm-constrained random
  waves, cancellation phenomena and variance lower bounds; Stecconi–Todino (arXiv:2607.09946): nodal *volume* variance on Riemannian
  manifolds; Kişisel–Bayraktar (arXiv:2604.18350): large components and nests of Kostlan curves (means).

**Limits of the check.** Keyword searches can miss a result stated inside a paper on another topic, and arXiv's API searches abstracts, not
full texts. I did not search MathSciNet/zbMATH (no access from here).

## 11. Numerics (evidence only)

No step of §§1–9 uses these numbers. All runs: 2 threads, `nice -n 10`; scripts and raw output in `code_blind_A/`.

**(a) P3/P4 off the sphere: ℝP¹ × ℝP¹** (`torus_p3.py`, output `torus_p3_out.txt`). X = ℂP¹ × ℂP¹ with the product conjugation,
L = 𝒪(1, a) with the product FS metric, a ∈ {1, 2}; ℝX = ℝP¹ × ℝP¹, g = g_FS ⊕ a·g_FS (§9.1 for each factor), vol_g(ℝX) = π·π√a. A standard
Gaussian real section of L^d = 𝒪(d, ad) is the product-Kostlan field f(θ, φ) = Σ_{i,j} ξ_{ij} C(d, i)^{1/2} C(ad, j)^{1/2} cos^iθ sin^{d−i}θ
cos^jφ sin^{ad−j}φ (𝔼ff' = cos^d(θ − θ')cos^{ad}(φ − φ')); for even d it is π-periodic in θ and φ. Grid step h in units of g_d; nodal domains
Ω_d by 4-connectivity of positive and 8-connectivity of negative pixels (periodic); components N_d by marching squares with the saddles
resolved consistently with that rule. Theorem G and P4 predict Var N_d/d → π²√a σ²_BF(2) and the same limit for Ω_d. With σ²_BF(2) ≈ 0.0150–0.0161
([KVL] §9.4: 0.0149–0.0151 from planar BF; its Kostlan 𝕊² values at grid step 0.05 imply ≈ 0.016), the predicted limits are **0.148–0.159 (a = 1)** and
**0.209–0.225 (a = 2)**.

| L | d | grid | samples | mean N/d | Var N/d ± se | Var Ω/d |
|---|---|---|---|---|---|---|
| 𝒪(1,1) | 36 | 251² | 2000 | 0.2015 | 0.149 ± 0.005 | 0.144 |
| 𝒪(1,1) | 100 | 419² | 2000 | 0.1799 | 0.146 ± 0.005 | 0.145 |
| 𝒪(1,1) | 196 | 586² | 2000 | 0.1759 | 0.142 ± 0.005 | 0.141 |
| 𝒪(1,1) | 324 | 754² | 1000 | 0.1748 | 0.147 ± 0.007 | 0.146 |
| 𝒪(1,2) | 36 | 251 × 355 | 2000 | 0.2707 | 0.194 ± 0.006 | 0.195 |
| 𝒪(1,2) | 100 | 419 × 592 | 2000 | 0.2517 | 0.223 ± 0.007 | 0.221 |
| 𝒪(1,2) | 196 | 586 × 829 | 2000 | 0.2458 | 0.211 ± 0.007 | 0.210 |
| 𝒪(1,2) | 324 | 754 × 1066 | 1000 | 0.2442 | 0.212 ± 0.010 | 0.212 |

(h = 0.075; se = Var·(2/(S − 1))^{1/2}, the Gaussian approximation.) For d ≥ 100 every value is within 2 se of the predicted band, the
ratio of the variances for a = 2 and a = 1 is 1.53, 1.49, 1.44 (d = 100, 196, 324; √2 ≈ 1.41, se ≈ 0.07–0.09 each), and the ratio of the
means is 1.399, 1.397, 1.397 (the means should also scale with vol_g, by the Nazarov–Sodin law of large numbers). Var Ω_d and Var N_d agree to about 1% at every d, and Ω_d − N_d
was in [−1, 1] in every sample, as Lemma 9.1 requires on the torus (b_0 = 1, b_1(T²; 𝔽₂) = 2). Grid check (a = 1, d = 100, the same 2000
samples): Var N/d = 0.1480 at h = 0.1 and 0.1482 at h = 0.05 (Var Ω/d = 0.1465, 0.1468), so the discretisation error is far below the
statistical one. Runs with the same seed at different d share parts of the random stream, so I did not pool them.

**(b) P2 for Kostlan on 𝕊³, even n** (`kostlan_s3_self.py`, output `kostlan_s3_self_out.txt`). Point cloud of 100 000 uniform points of 𝕊³ and
their antipodes, symmetric 12-nearest-neighbour graph, nodal domains = clusters of same-sign neighbours. For even n the nodal domains and
components of Z(f_n) form a tree on which the antipodal map acts without inverting edges (the two sides of a component have opposite
signs, and the map preserves signs), so N = Ω − 1, N_self = Ω_self − 1 (Ω_self = number of antipodally invariant domains) and
N' = (N + N_self)/2. 500 samples per n.

| n | mean N | Var N | mean N' | Var N' | mean N_self | Var N_self | P(N_self ≥ 2) | Var N/(4 Var N') |
|---|---|---|---|---|---|---|---|---|
| 4 | 1.43 | 0.79 | 1.16 | 0.16 ± 0.02 | 0.890 | 0.098 | 0 | 1.230 ± 0.049 |
| 8 | 1.52 | 1.08 | 1.25 | 0.27 ± 0.03 | 0.988 | 0.012 | 0 | 1.015 ± 0.010 |
| 12 | 1.64 | 1.43 | 1.32 | 0.36 ± 0.04 | 0.996 | 0.004 | 0 | 1.005 ± 0.005 |

(bootstrap se.) N_self concentrates at 1 (one large self-antipodal component) and Var N_self falls while Var N' grows, so
Var N/(4 Var N') → 1, as P2 says. This is a small-n experiment with a coarse point cloud (spacing ≈ 0.16 in units of g_n at n = 12): it does
not test the constant, and it does not see the event N_self ≥ 2, which has positive probability for even n ≥ 4 ([KVL] Prop. C(c)).

## 12. Points an auditor should check
1. Lemma 4.1, the X̃ part: the equivariance of the canonical Ehresmann bijections and the identification of the involution on 𝒬̃^±. This
   is the only genuinely new deterministic step; the rest of Lemma 4.1 is [KVL] Lemma 5.2 with one ball.
2. Lemma 3.2 (|J_Ñ| ≤ 2) lifts the Morse-ball argument of [AV] Lemma 6.4 to X̃; the labelling of ports uses that the Morse ball is contractible.
3. Prop. 3.3: the scope of [AV] Theorem P (general bounded F locally constant off Δ). I wrote the three steps out; they use nothing about N.
4. Lemma 7.1/7.2: the second chart E_q with the transported frame, and ζ_q = ζ_p on E_q(B̄_{A+1}). This replaces the rotation R_u of [KVL]
   Lemma 8.1.
5. §8: the bound |𝗷_R| ≤ 1 on the good events is taken from Lemma 4.1 with F = N, and the error constant (c_F² + 9a_F²) uses |j^F| ≤ c_F.

## 13. Progress log (PT, from `TZ=America/Los_Angeles date`)
- 2026-12-21 10:13 PT — started; read the brief and `targets/ROLES.md`.
- 2026-12-21 10:15 PT — read the N094 sheet and the audit records of items (5) and (6); skeleton written.
- 2026-12-21 10:25 PT — read the statements and key proofs of [KVL] §§1–10, [AV] §§1–7, [KV] §§1–4; route fixed (Theorem G with weights
  a_F; X̃ and the deck involution for N_conn).
- 2026-12-21 10:32 PT — §§1–9 written (Theorem G, its proof, P1–P5, normalisation checks); re-checked the [KVL] §9.1 conventions for μ^t_{0,u}.
- 2026-12-21 10:37 PT — P6 searches run (arXiv API, OpenAlex; raw output in /tmp only) and §10 written.
- 2026-12-21 10:42 PT — numerics launched (2 threads, `nice -n 10`): product-Kostlan torus ℝP¹×ℝP¹ for L = O(1,1), O(1,2), and Kostlan on
  𝕊³ for N_self; proofreading of §§1–9 (added the factor c_d in Lemma 4.1, the hypotheses of Bulinskaya's lemma, the frame-independence
  argument in Prop. 5.1).
- 2026-12-21 10:46 PT — checked the normalisations of (I1), (I3), (I4) against [Let19] §2.1, Prop. 2.6, Thms 3.5, 3.9 (§2.1).
- 2026-12-21 10:50 PT — P6, case m = 1: read Thms 1.6, 1.8 of Letendre–Puchol (n ≥ 1, so curves are covered) and Ancona's abstract; §10
  updated.
- 2026-12-21 11:05 PT — numerics finished (torus 𝒪(1,1), 𝒪(1,2) up to d = 324, grid check; Kostlan 𝕊³, n = 4, 8, 12); §11 written.
